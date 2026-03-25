from django.contrib import admin

from .models import Attachment, Comment, Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "priority", "status", "created_by", "assigned_to", "created_at")
    list_filter = ("priority", "status", "created_at")
    search_fields = ("title", "description", "created_by__username", "assigned_to__username")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "ticket", "author", "is_internal", "created_at")
    list_filter = ("is_internal", "created_at")
    search_fields = ("body", "author__username")


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ("id", "ticket", "uploaded_by", "uploaded_at")
    search_fields = ("ticket__title", "uploaded_by__username")
