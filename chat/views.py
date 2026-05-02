from django.db import transaction
from django.db.models import F, Q
from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import ChatRoom, Message
from .serializers import (
    ChatRoomSerializer,
    ChatRoomCreateSerializer,
    MessageSerializer,
    MessageCreateSerializer
)
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()


class ChatRoomViewSet(viewsets.ModelViewSet):
    queryset = ChatRoom.objects.prefetch_related(
        'participants', 'messages', 'messages__sender'
    ).all()
    serializer_class = ChatRoomSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter, DjangoFilterBackend]
    ordering_fields = ['updated_at', 'created_at']
    filterset_fields = ['type', 'booking']
    
    def get_queryset(self):
        user = self.request.user
        return ChatRoom.objects.filter(
            participants=user
        ).prefetch_related(
            'participants', 'messages', 'messages__sender'
        )
    
    def get_serializer_class(self):
        if self.action == 'create':
            return ChatRoomCreateSerializer
        return ChatRoomSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    @action(detail=False, methods=['get'])
    def my_rooms(self, request):
        rooms = self.get_queryset()
        page = self.paginate_queryset(rooms)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(rooms, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def get_or_create(self, request):
        user_ids = request.data.get('user_ids', [])
        booking_id = request.data.get('booking_id')
        
        current_user = request.user
        if current_user.id not in user_ids:
            user_ids.append(current_user.id)
        
        user_ids = sorted(list(set(user_ids)))
        
        if len(user_ids) < 2:
            return Response(
                {'error': 'At least two participants are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        rooms = ChatRoom.objects.filter(
            type='direct',
            participants__id__in=user_ids
        ).distinct()
        
        for room in rooms:
            room_participants = sorted(list(room.participants.values_list('id', flat=True)))
            if room_participants == user_ids:
                serializer = self.get_serializer(room)
                return Response(serializer.data)
        
        participants = User.objects.filter(id__in=user_ids)
        room = ChatRoom.objects.create(
            type='direct'
        )
        room.participants.add(*participants)
        
        if booking_id:
            from skills.models import Booking
            try:
                booking = Booking.objects.get(id=booking_id)
                room.booking = booking
                room.type = 'booking'
                room.save()
            except Booking.DoesNotExist:
                pass
        
        serializer = self.get_serializer(room)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['get'])
    def messages(self, request, pk=None):
        room = self.get_object()
        
        if not room.participants.filter(id=request.user.id).exists():
            return Response(
                {'error': 'You are not a participant of this chat room.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        messages = room.messages.select_related('sender').all().order_by('-created_at')
        
        before_id = request.query_params.get('before')
        if before_id:
            try:
                before_message = Message.objects.get(id=before_id)
                messages = messages.filter(created_at__lt=before_message.created_at)
            except Message.DoesNotExist:
                pass
        
        page = self.paginate_queryset(messages)
        if page is not None:
            serializer = MessageSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)
        
        serializer = MessageSerializer(messages, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def mark_read(self, request, pk=None):
        room = self.get_object()
        user = request.user
        
        if not room.participants.filter(id=user.id).exists():
            return Response(
                {'error': 'You are not a participant of this chat room.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        Message.objects.filter(
            room=room,
            is_read=False
        ).exclude(sender=user).update(
            is_read=True,
            read_at=timezone.now()
        )
        
        return Response({'success': True})


class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.select_related(
        'room', 'sender', 'reply_to'
    ).all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter, DjangoFilterBackend]
    ordering_fields = ['created_at']
    filterset_fields = ['room', 'sender', 'type', 'is_read']
    
    def get_queryset(self):
        user = self.request.user
        return Message.objects.filter(
            room__participants=user
        ).select_related(
            'room', 'sender', 'reply_to'
        )
    
    def get_serializer_class(self):
        if self.action == 'create':
            return MessageCreateSerializer
        return MessageSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    def perform_create(self, serializer):
        with transaction.atomic():
            message = serializer.save()
            message.room.updated_at = timezone.now()
            message.room.save()
    
    @action(detail=False, methods=['get'])
    def unread(self, request):
        user = request.user
        unread_messages = Message.objects.filter(
            room__participants=user,
            is_read=False
        ).exclude(sender=user).select_related(
            'room', 'sender'
        )
        
        page = self.paginate_queryset(unread_messages)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(unread_messages, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def mark_multiple_read(self, request):
        message_ids = request.data.get('message_ids', [])
        user = request.user
        
        if not message_ids:
            return Response(
                {'error': 'No message IDs provided.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        updated = Message.objects.filter(
            id__in=message_ids,
            room__participants=user,
            is_read=False
        ).exclude(sender=user).update(
            is_read=True,
            read_at=timezone.now()
        )
        
        return Response({'updated_count': updated})
