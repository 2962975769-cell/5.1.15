from django.contrib import admin
from .models import ChatRoom, Message


class MessageInline(admin.TabularInline):
    model = Message
    extra = 0
    readonly_fields = ['created_at']
    fields = ['sender', 'type', 'content', 'is_read', 'created_at']


class ChatRoomAdmin(admin.ModelAdmin):
    inlines = [MessageInline]
    
    list_display = ('id', 'name', 'type', 'booking', 'created_at', 'updated_at')
    list_filter = ('type',)
    search_fields = ('name', 'participants__username')
    readonly_fields = ['id', 'created_at', 'updated_at']
    ordering = ['-updated_at']
    
    filter_horizontal = ('participants',)
    
    fieldsets = (
        (None, {'fields': ('id', 'name', 'type')}),
        ('Participants', {'fields': ('participants',)}),
        ('Related', {'fields': ('booking',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'room', 'sender', 'type', 'content', 'is_read', 'created_at')
    list_filter = ('type', 'is_read')
    search_fields = ('content', 'sender__username', 'room__name')
    readonly_fields = ['id', 'created_at', 'read_at']
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('id', 'room', 'sender')}),
        ('Content', {'fields': ('type', 'content', 'file', 'file_name', 'file_size')}),
        ('Status', {'fields': ('is_read', 'read_at', 'reply_to')}),
        ('Timestamp', {'fields': ('created_at',)}),
    )


admin.site.register(ChatRoom, ChatRoomAdmin)
admin.site.register(Message, MessageAdmin)
