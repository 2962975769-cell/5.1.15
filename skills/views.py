from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import F
from .models import SkillCategory, Skill, Booking
from .serializers import (
    SkillCategorySerializer,
    SkillSerializer,
    SkillCreateSerializer,
    BookingSerializer,
    BookingUpdateSerializer
)


class SkillCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SkillCategory.objects.all()
    serializer_class = SkillCategorySerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ['name', 'name_zh', 'description']
    filterset_fields = ['parent']
    
    @action(detail=True, methods=['get'])
    def subcategories(self, request, pk=None):
        category = self.get_object()
        subcategories = category.subcategories.all()
        serializer = self.get_serializer(subcategories, many=True)
        return Response(serializer.data)


class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skill.objects.select_related('owner', 'category').all()
    serializer_class = SkillSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter, DjangoFilterBackend]
    search_fields = ['title', 'description', 'tags']
    ordering_fields = ['created_at', 'hourly_rate', 'average_rating', 'review_count']
    filterset_fields = ['type', 'status', 'category', 'owner']
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return super().get_permissions()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return SkillCreateSerializer
        return SkillSerializer
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def my_skills(self, request):
        skills = Skill.objects.filter(owner=request.user)
        page = self.paginate_queryset(skills)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(skills, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def pause(self, request, pk=None):
        skill = self.get_object()
        if skill.owner != request.user:
            return Response(
                {'error': 'You are not authorized to pause this skill.'},
                status=status.HTTP_403_FORBIDDEN
            )
        skill.status = 'paused'
        skill.save()
        serializer = self.get_serializer(skill)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def activate(self, request, pk=None):
        skill = self.get_object()
        if skill.owner != request.user:
            return Response(
                {'error': 'You are not authorized to activate this skill.'},
                status=status.HTTP_403_FORBIDDEN
            )
        skill.status = 'active'
        skill.save()
        serializer = self.get_serializer(skill)
        return Response(serializer.data)


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related('skill', 'requester', 'provider').all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter, DjangoFilterBackend]
    ordering_fields = ['created_at', 'scheduled_time']
    filterset_fields = ['status', 'skill', 'requester', 'provider']
    
    def get_queryset(self):
        user = self.request.user
        return Booking.objects.filter(
            models.Q(requester=user) | models.Q(provider=user)
        )
    
    def get_serializer_class(self):
        if self.action in ['update', 'partial_update']:
            return BookingUpdateSerializer
        return BookingSerializer
    
    @action(detail=False, methods=['get'])
    def my_bookings(self, request):
        bookings = self.get_queryset()
        page = self.paginate_queryset(bookings)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def as_requester(self, request):
        bookings = Booking.objects.filter(requester=request.user)
        page = self.paginate_queryset(bookings)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def as_provider(self, request):
        bookings = Booking.objects.filter(provider=request.user)
        page = self.paginate_queryset(bookings)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        booking = self.get_object()
        if booking.provider != request.user:
            return Response(
                {'error': 'Only provider can confirm the booking.'},
                status=status.HTTP_403_FORBIDDEN
            )
        if booking.status != 'pending':
            return Response(
                {'error': 'Booking cannot be confirmed in current status.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        booking.status = 'confirmed'
        booking.save()
        serializer = self.get_serializer(booking)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def start(self, request, pk=None):
        from django.utils import timezone
        
        booking = self.get_object()
        if booking.provider != request.user:
            return Response(
                {'error': 'Only provider can start the service.'},
                status=status.HTTP_403_FORBIDDEN
            )
        if booking.status != 'confirmed':
            return Response(
                {'error': 'Booking must be confirmed before starting.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        booking.status = 'in_progress'
        booking.actual_start_time = timezone.now()
        booking.save()
        serializer = self.get_serializer(booking)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        from django.utils import timezone
        
        booking = self.get_object()
        if booking.provider != request.user:
            return Response(
                {'error': 'Only provider can complete the service.'},
                status=status.HTTP_403_FORBIDDEN
            )
        if booking.status != 'in_progress':
            return Response(
                {'error': 'Booking must be in progress before completing.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        booking.status = 'completed'
        booking.actual_end_time = timezone.now()
        booking.save()
        
        skill = booking.skill
        skill.total_bookings = F('total_bookings') + 1
        skill.save()
        
        serializer = self.get_serializer(booking)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        booking = self.get_object()
        if booking.requester != request.user and booking.provider != request.user:
            return Response(
                {'error': 'You are not authorized to cancel this booking.'},
                status=status.HTTP_403_FORBIDDEN
            )
        if booking.status in ['completed', 'cancelled']:
            return Response(
                {'error': 'Booking cannot be cancelled in current status.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        booking.status = 'cancelled'
        booking.save()
        serializer = self.get_serializer(booking)
        return Response(serializer.data)


import django.db.models as models
