import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from .models import ChatRoom, Message
import uuid
from django.utils import timezone

User = get_user_model()


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'chat_{self.room_id}'
        self.user = self.scope['user']
        
        if not self.user.is_authenticated:
            await self.close()
            return
        
        is_participant = await self.check_user_in_room(self.room_id, self.user.id)
        if not is_participant:
            await self.close()
            return
        
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        
        await self.accept()
        
        await self.mark_room_messages_as_read(self.room_id, self.user.id)
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get('type', 'chat_message')
            
            if message_type == 'chat_message':
                await self.handle_chat_message(data)
            elif message_type == 'typing':
                await self.handle_typing(data)
            elif message_type == 'read_receipt':
                await self.handle_read_receipt(data)
                
        except json.JSONDecodeError:
            pass
    
    async def handle_chat_message(self, data):
        content = data.get('content', '')
        message_type = data.get('message_type', 'text')
        reply_to_id = data.get('reply_to_id')
        
        if not content and message_type == 'text':
            return
        
        message = await self.create_message(
            room_id=self.room_id,
            user_id=self.user.id,
            content=content,
            message_type=message_type,
            reply_to_id=reply_to_id
        )
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': {
                    'id': str(message.id),
                    'room_id': str(message.room_id),
                    'sender_id': message.sender_id,
                    'sender_username': message.sender_username,
                    'type': message.type,
                    'content': message.content,
                    'is_read': message.is_read,
                    'reply_to_id': str(message.reply_to_id) if message.reply_to_id else None,
                    'created_at': message.created_at.isoformat() if message.created_at else None
                }
            }
        )
        
        participants = await self.get_room_participants(self.room_id)
        for participant_id in participants:
            if participant_id != self.user.id:
                await self.send_notification_to_user(
                    user_id=participant_id,
                    notification_type='new_message',
                    data={
                        'room_id': self.room_id,
                        'message_id': str(message.id),
                        'sender_id': self.user.id,
                        'content': content[:50]
                    }
                )
    
    async def handle_typing(self, data):
        is_typing = data.get('is_typing', False)
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'typing',
                'user_id': self.user.id,
                'username': self.user.username,
                'is_typing': is_typing
            }
        )
    
    async def handle_read_receipt(self, data):
        message_ids = data.get('message_ids', [])
        
        if message_ids:
            await self.mark_messages_as_read(message_ids, self.user.id)
        
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'read_receipt',
                'user_id': self.user.id,
                'message_ids': message_ids
            }
        )
    
    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'chat_message',
            'message': event['message']
        }))
    
    async def typing(self, event):
        await self.send(text_data=json.dumps({
            'type': 'typing',
            'user_id': event['user_id'],
            'username': event['username'],
            'is_typing': event['is_typing']
        }))
    
    async def read_receipt(self, event):
        await self.send(text_data=json.dumps({
            'type': 'read_receipt',
            'user_id': event['user_id'],
            'message_ids': event['message_ids']
        }))
    
    @database_sync_to_async
    def check_user_in_room(self, room_id, user_id):
        try:
            room = ChatRoom.objects.get(id=room_id)
            return room.participants.filter(id=user_id).exists()
        except ChatRoom.DoesNotExist:
            return False
    
    @database_sync_to_async
    def create_message(self, room_id, user_id, content, message_type='text', reply_to_id=None):
        try:
            room = ChatRoom.objects.get(id=room_id)
            user = User.objects.get(id=user_id)
            
            reply_to = None
            if reply_to_id:
                try:
                    reply_to = Message.objects.get(id=reply_to_id)
                except Message.DoesNotExist:
                    pass
            
            message = Message.objects.create(
                room=room,
                sender=user,
                type=message_type,
                content=content,
                reply_to=reply_to
            )
            
            room.updated_at = timezone.now()
            room.save()
            
            message.sender_username = user.username
            message.sender_id = user.id
            message.room_id = room.id
            return message
            
        except Exception:
            return None
    
    @database_sync_to_async
    def mark_room_messages_as_read(self, room_id, user_id):
        Message.objects.filter(
            room_id=room_id,
            is_read=False
        ).exclude(sender_id=user_id).update(
            is_read=True,
            read_at=timezone.now()
        )
    
    @database_sync_to_async
    def mark_messages_as_read(self, message_ids, user_id):
        Message.objects.filter(
            id__in=message_ids,
            is_read=False
        ).exclude(sender_id=user_id).update(
            is_read=True,
            read_at=timezone.now()
        )
    
    @database_sync_to_async
    def get_room_participants(self, room_id):
        try:
            room = ChatRoom.objects.get(id=room_id)
            return list(room.participants.values_list('id', flat=True))
        except ChatRoom.DoesNotExist:
            return []
    
    async def send_notification_to_user(self, user_id, notification_type, data):
        pass


class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope['user']
        
        if not self.user.is_authenticated:
            await self.close()
            return
        
        self.user_group_name = f'notifications_{self.user.id}'
        
        await self.channel_layer.group_add(
            self.user_group_name,
            self.channel_name
        )
        
        await self.accept()
    
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.user_group_name,
            self.channel_name
        )
    
    async def receive(self, text_data):
        pass
    
    async def send_notification(self, event):
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'notification_type': event.get('notification_type'),
            'data': event.get('data')
        }))
