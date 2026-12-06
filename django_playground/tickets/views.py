"""
Views for Tickets API.
"""
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Ticket, User, TicketAuditLog
from .serializers import TicketSerializer, TicketAuditLogSerializer

class TicketViewSet(viewsets.ModelViewSet):
    """
    CRUD ViewSet for Tickets.
    """
    queryset = Ticket.objects.all().order_by('-created_at')
    serializer_class = TicketSerializer
    permission_classes = [permissions.IsAuthenticated]

    # NOTE: You will need to customize permissions, validation,
    # or methods here to satisfy the test assertions!

    @action(detail=True, methods=['post'])
    def assign(self, request, pk=None):
        """
        Assign an agent to a ticket: { "agent_id": <int> }
        """
        ticket = self.get_object()
        agent_id = request.data.get('agent_id')
        if not agent_id:
            return Response({'error': 'agent_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            agent = User.objects.get(id=agent_id)
        except User.DoesNotExist:
            return Response({'error': 'Agent not found'}, status=status.HTTP_404_NOT_FOUND)

        # Basic naive assignment without validations or audit logs:
        ticket.assigned_to = agent
        ticket.save()
        return Response(TicketSerializer(ticket).data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['get'])
    def audit_logs(self, request, pk=None):
        """
        Retrieve all audit logs for a specific ticket.
        """
        ticket = self.get_object()
        logs = ticket.audit_logs.all().order_by('-timestamp')
        return Response(TicketAuditLogSerializer(logs, many=True).data, status=status.HTTP_200_OK)
