from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import ChatRoom, Message
import uuid

User = get_user_model()


class UserMinimalSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'full_name', 'avatar', 'credit_score']
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class MessageSerializer(serializers.ModelSerializer):
    sender = UserMinimalSerializer(read_only=True)
    reply_to = serializers.SerializerMethodField()
    
    class Meta:
        model = Message
        fields = [
            'id', 'room', 'sender', 'type', 'content',
            'file', 'file_name', 'file_size',
            'is_read', 'read_at', 'reply_to', 'created_at'
        ]
        read_only_fields = [
            'id', 'sender', 'is_read', 'read_at', 'created_at'
        ]
    
    def get_reply_to(self, obj):
        if obj.reply_to:
            return MessageSerializer(obj.reply_to, context=self.context).data
        return None


class MessageCreateSerializer(serializers.ModelSerializer):
    reply_to_id = serializers.UUIDField(required=False, allow_null=True)
    
    class Meta:
        model = Message
        fields = ['room', 'type', 'content', 'file', 'file_name', 'file_size', 'reply_to_id']
    
    def validate(self, data):
        room = data.get('room')
        user = self.context['request'].user
        
        if not room.participants.filter(id=user.id).exists():
            raise serializers.ValidationError('You are not a participant of this chat room.')
        
        message_type = data.get('type', 'text')
        if message_type == 'text' and not data.get('content'):
            raise serializers.ValidationError('Content is required for text messages.')
        
        if message_type in ['image', 'file'] and not data.get('file'):
            raise serializers.ValidationError('File is required for image/file messages.')
        
        return data
    
    def create(self, validated_data):
        reply_to_id = validated_data.pop('reply_to_id', None)
        if reply_to_id:
            try:
                validated_data['reply_to'] = Message.objects.get(id=reply_to_id)
            except Message.DoesNotExist:
                pass
        
        validated_data['sender'] = self.context['request'].user
        return super().create(validated_data)


class ChatRoomSerializer(serializers.ModelSerializer):
    participants = UserMinimalSerializer(many=True, read_only=True)
    last_message = serializers.SerializerMethodField()
    unread_count = serializers.SerializerMethodField()
    room_name = serializers.SerializerMethodField()
    
    class Meta:
        model = ChatRoom
        fields = [
            'id', 'name', 'type', 'participants', 'booking',
            'last_message', 'unread_count', 'room_name',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'participants', 'created_at', 'updated_at']
    
    def get_last_message(self, obj):
        last_message = obj.messages.order_by('-created_at').first()
        if last_message:
            return MessageSerializer(last_message, context=self.context).data
        return None
    
    def get_unread_count(self, obj):
        user = self.context.get('request').user if self.context.get('request') else None
        if user:
            return obj.messages.filter(sender=user, is_read=False).count()
        return 0
    
    def get_room_name(self, obj):
        user = self.context.get('request').user if self.context.get('request') else None
        if user:
            return obj.get_room_name(user)
        return obj.name or str(obj.id)


class ChatRoomCreateSerializer(serializers.ModelSerializer):
    participant_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True
    )
    
    class Meta:
        model = ChatRoom
        fields = ['name', 'type', 'booking', 'participant_ids']
    
    def validate_participant_ids(self, value):
        if not value:
            raise serializers.ValidationError('At least one participant is required.')
        
        current_user = self.context['request'].user
        if current_user.id not in value:
            value.append(current_user.id)
        
        existing_users = list(User.objects.filter(id__in=value).values_list('id', flat=True))
        if len(existing_users) != len(set(value)):
            raise serializers.ValidationError('Some user IDs are invalid.')
        
        return value
    
    def create(self, validated_data):
        participant_ids = validated_data.pop('participant_ids')
        room = super().create(validated_data)
        room.participants.add(*participant_ids)
        return room
