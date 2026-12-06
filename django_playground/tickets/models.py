"""
Database models for the Tickets app.
"""
from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    class Role(models.TextChoices):
        CUSTOMER = 'CUSTOMER', 'Customer'
        SUPPORT_AGENT = 'SUPPORT_AGENT', 'Support Agent'
        ADMIN = 'ADMIN', 'Admin'

    class Department(models.TextChoices):
        GENERAL = 'GENERAL', 'General'
        BILLING = 'BILLING', 'Billing'
        TECHNICAL = 'TECHNICAL', 'Technical'
        SECURITY = 'SECURITY', 'Security'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
    )
    department = models.CharField(
        max_length=20,
        choices=Department.choices,
        default=Department.GENERAL,
    )

    def __str__(self):
        return f"{self.username} ({self.role} - {self.department})"


class Ticket(models.Model):
    class Category(models.TextChoices):
        GENERAL = 'GENERAL', 'General'
        BILLING = 'BILLING', 'Billing'
        TECHNICAL = 'TECHNICAL', 'Technical'
        SECURITY = 'SECURITY', 'Security'

    class Priority(models.TextChoices):
        LOW = 'LOW', 'Low'
        MEDIUM = 'MEDIUM', 'Medium'
        HIGH = 'HIGH', 'High'
        CRITICAL = 'CRITICAL', 'Critical'

    class Status(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        RESOLVED = 'RESOLVED', 'Resolved'
        CLOSED = 'CLOSED', 'Closed'

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.GENERAL,
    )
    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.MEDIUM,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.OPEN,
    )
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_tickets',
    )
    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_tickets',
    )
    resolution_summary = models.TextField(blank=True, default='')
    sla_due_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"[{self.get_priority_display()}] {self.title} ({self.get_status_display()})"


class TicketAuditLog(models.Model):
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name='audit_logs',
    )
    actor = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
    )
    field_name = models.CharField(max_length=50)
    old_value = models.CharField(max_length=255, null=True, blank=True)
    new_value = models.CharField(max_length=255, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket #{self.ticket_id} {self.field_name}: {self.old_value} -> {self.new_value} by {self.actor}"
