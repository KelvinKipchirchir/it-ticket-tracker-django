from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "requester_name", "category", "priority", "status", "assignee", "created_at")
    list_filter = ("status", "priority", "category", "created_at")
    search_fields = ("title", "description", "requester_name", "requester_email", "assignee")
