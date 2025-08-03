from django.contrib import admin
from .models import ChatRoom, UserProfile, Message, InvitationCode, RoomMembership

@admin.register(ChatRoom)
class ChatRoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at', 'is_active', 'is_private', 'get_member_count')
    list_filter = ('is_active', 'is_private', 'created_at')
    search_fields = ('name',)
    
    def get_member_count(self, obj):
        return obj.get_member_count()
    get_member_count.short_description = 'Members'

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'reputation_score', 'total_messages', 'created_at')
    list_filter = ('reputation_score', 'created_at')
    search_fields = ('user__username', 'user__email')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'content', 'timestamp', 'toxicity_score', 'sentiment_score')
    list_filter = ('timestamp', 'toxicity_score', 'sentiment_score')
    search_fields = ('content', 'user__username', 'room__name')
    readonly_fields = ('toxicity_score', 'sentiment_score')

@admin.register(InvitationCode)
class InvitationCodeAdmin(admin.ModelAdmin):
    list_display = ('room', 'code', 'created_by', 'created_at', 'used_count', 'max_uses', 'is_active')
    list_filter = ('is_active', 'created_at')
    search_fields = ('code', 'room__name', 'created_by__username')

@admin.register(RoomMembership)
class RoomMembershipAdmin(admin.ModelAdmin):
    list_display = ('user', 'room', 'joined_at', 'is_admin')
    list_filter = ('is_admin', 'joined_at')
    search_fields = ('user__username', 'room__name') 