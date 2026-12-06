"""
Serializers for Tickets API.
"""
from rest_framework import serializers
from .models import Ticket, User, TicketAuditLog

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'role', 'department']


class TicketAuditLogSerializer(serializers.ModelSerializer):
    actor_username = serializers.CharField(source='actor.username', read_only=True)

    class Meta:
        model = TicketAuditLog
        fields = ['id', 'field_name', 'old_value', 'new_value', 'actor_username', 'timestamp']


class TicketSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    assigned_to_username = serializers.CharField(source='assigned_to.username', read_only=True, allow_null=True)

    class Meta:
        model = Ticket
        fields = [
            'id',
            'title',
            'description',
            'category',
            'priority',
            'status',
            'created_by',
            'created_by_username',
            'assigned_to',
            'assigned_to_username',
            'resolution_summary',
            'sla_due_at',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at']

    def create(self, validated_data):
        # NOTE: Initial skeleton implementation.
        # Intentionally missing:
        # - SLA due at calculation
        # - Priority restrictions for CUSTOMER role
        request = self.context.get('request')
        validated_data['created_by'] = request.user
        return super().create(validated_data)

    def update(self, instance, validated_data):
        # NOTE: Initial skeleton implementation.
        # Intentionally missing:
        # - State machine transition validations
        # - Workload capacity check for assigned agent
        # - Department / Category alignment check
        # - TicketAuditLog generation
        return super().update(instance, validated_data)
