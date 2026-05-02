from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
import uuid


class ChatRoom(models.Model):
    ROOM_TYPES = [
        ('direct', _('Direct Message')),
        ('group', _('Group Chat')),
        ('booking', _('Booking Related')),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(_('room name'), max_length=100, blank=True)
    type = models.CharField(_('room type'), max_length=20, choices=ROOM_TYPES, default='direct')
    
    participants = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='chat_rooms'
    )
    
    booking = models.ForeignKey(
        'skills.Booking',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='chat_rooms'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'chat_rooms'
        verbose_name = _('chat room')
        verbose_name_plural = _('chat rooms')
        ordering = ['-updated_at']
    
    def __str__(self):
        if self.name:
            return self.name
        participants = list(self.participants.all()[:2])
        if len(participants) == 2:
            return f"Chat: {participants[0].username} & {participants[1].username}"
        return f"Chat Room: {self.id}"
    
    def get_room_name(self, user):
        if self.name:
            return self.name
        other_users = self.participants.exclude(id=user.id)
        if other_users.count() == 1:
            return other_users.first().get_full_name()
        return ', '.join([u.get_full_name() for u in other_users[:3]])


class Message(models.Model):
    MESSAGE_TYPES = [
        ('text', _('Text')),
        ('image', _('Image')),
        ('file', _('File')),
        ('system', _('System')),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    room = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE,
        related_name='messages'
    )
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='sent_messages'
    )
    
    type = models.CharField(_('message type'), max_length=20, choices=MESSAGE_TYPES, default='text')
    content = models.TextField(_('content'), max_length=2000, blank=True)
    
    file = models.FileField(upload_to='chat_files/', null=True, blank=True)
    file_name = models.CharField(_('file name'), max_length=255, blank=True)
    file_size = models.IntegerField(_('file size'), null=True, blank=True)
    
    is_read = models.BooleanField(_('is read'), default=False)
    read_at = models.DateTimeField(_('read at'), null=True, blank=True)
    
    reply_to = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='replies'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'messages'
        verbose_name = _('message')
        verbose_name_plural = _('messages')
        ordering = ['created_at']
    
    def __str__(self):
        return f"Message from {self.sender.username} at {self.created_at}"
