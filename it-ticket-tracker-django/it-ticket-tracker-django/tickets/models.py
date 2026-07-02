from django.db import models
from django.utils import timezone

class Ticket(models.Model):
    CATEGORY_CHOICES = [
        ("Hardware", "Hardware"),
        ("Software", "Software"),
        ("Network", "Network"),
        ("Account Access", "Account Access"),
        ("Security", "Security"),
        ("Other", "Other"),
    ]
    PRIORITY_CHOICES = [
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
        ("Critical", "Critical"),
    ]
    STATUS_CHOICES = [
        ("Open", "Open"),
        ("In Progress", "In Progress"),
        ("Resolved", "Resolved"),
        ("Closed", "Closed"),
    ]
    title = models.CharField(max_length=150)
    description = models.TextField()
    requester_name = models.CharField(max_length=100)
    requester_email = models.EmailField(blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default="Other")
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="Medium")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Open")
    assignee = models.CharField(max_length=100, blank=True)
    resolution_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if self.status in ["Resolved", "Closed"] and self.resolved_at is None:
            self.resolved_at = timezone.now()
        if self.status in ["Open", "In Progress"]:
            self.resolved_at = None
        super().save(*args, **kwargs)

    def __str__(self):
        return f"#{self.id} - {self.title}"
