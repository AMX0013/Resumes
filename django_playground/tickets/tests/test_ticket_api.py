"""
Challenge Test Suite: IncidentDesk Ticket Lifecycle API
DO NOT MODIFY THIS FILE.
This file serves as the specification. Run the test suite and fix the
application code in `tickets/views.py`, `tickets/serializers.py`, and `tickets/models.py`
until all tests pass!
"""
from datetime import timedelta
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase
from tickets.models import User, Ticket, TicketAuditLog

class TicketAPILifecycleTests(APITestCase):
    def setUp(self):
        # 1. Create Users with different roles and departments
        self.customer_alice = User.objects.create_user(
            username='alice',
            password='password123',
            role=User.Role.CUSTOMER,
            department=User.Department.GENERAL,
        )
        self.customer_bob = User.objects.create_user(
            username='bob',
            password='password123',
            role=User.Role.CUSTOMER,
            department=User.Department.GENERAL,
        )
        self.agent_billing = User.objects.create_user(
            username='agent_carol',
            password='password123',
            role=User.Role.SUPPORT_AGENT,
            department=User.Department.BILLING,
        )
        self.agent_security = User.objects.create_user(
            username='agent_dave',
            password='password123',
            role=User.Role.SUPPORT_AGENT,
            department=User.Department.SECURITY,
        )
        self.admin_eve = User.objects.create_user(
            username='admin_eve',
            password='password123',
            role=User.Role.ADMIN,
            department=User.Department.GENERAL,
        )

    # -------------------------------------------------------------
    # 1. Creation & Role Permissions
    # -------------------------------------------------------------
    def test_01_customer_cannot_create_high_or_critical_priority_ticket(self):
        """
        CLUE: Customers should only be allowed to file LOW or MEDIUM tickets.
        If a customer submits HIGH or CRITICAL priority, the API must reject
        with HTTP 400 Bad Request.
        """
        self.client.force_authenticate(user=self.customer_alice)
        payload = {
            'title': 'System is down!',
            'description': 'Cannot access account.',
            'category': Ticket.Category.TECHNICAL,
            'priority': Ticket.Priority.CRITICAL,
        }
        response = self.client.post('/api/tickets/', payload)
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            f"Expected 400 Bad Request when customer sets CRITICAL priority, but got {response.status_code}: {response.data}"
        )

    # -------------------------------------------------------------
    # 2. Dynamic SLA Deadline Calculation
    # -------------------------------------------------------------
    def test_02_sla_due_at_calculated_automatically_on_creation(self):
        """
        CLUE: sla_due_at MUST NOT be null when a ticket is created.
        It must be computed based on priority:
          - LOW: +72 hours
          - MEDIUM: +24 hours
          - HIGH: +8 hours
          - CRITICAL: +2 hours
        """
        self.client.force_authenticate(user=self.customer_alice)
        payload = {
            'title': 'Invoice clarification needed',
            'description': 'Dispute regarding charge #999',
            'category': Ticket.Category.BILLING,
            'priority': Ticket.Priority.MEDIUM,
        }
        before_time = timezone.now()
        response = self.client.post('/api/tickets/', payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        
        ticket_id = response.data['id']
        ticket = Ticket.objects.get(id=ticket_id)
        
        self.assertIsNotNone(
            ticket.sla_due_at,
            "Ticket sla_due_at must not be None! It should be automatically computed."
        )
        expected_due = ticket.created_at + timedelta(hours=24)
        time_difference_seconds = abs((ticket.sla_due_at - expected_due).total_seconds())
        self.assertLess(
            time_difference_seconds, 10,
            f"sla_due_at for MEDIUM priority should be created_at + 24 hours. Expected ~{expected_due}, got {ticket.sla_due_at}"
        )

    # -------------------------------------------------------------
    # 3. Object-Level Ownership Permissions
    # -------------------------------------------------------------
    def test_03_customer_cannot_modify_another_customers_ticket(self):
        """
        CLUE: A customer cannot edit another customer's ticket.
        Bob attempting to PATCH Alice's ticket should return HTTP 403 Forbidden.
        """
        ticket = Ticket.objects.create(
            title="Alice's Private Bug",
            description="Confidential billing issue",
            category=Ticket.Category.BILLING,
            priority=Ticket.Priority.LOW,
            status=Ticket.Status.OPEN,
            created_by=self.customer_alice,
        )
        self.client.force_authenticate(user=self.customer_bob)
        response = self.client.patch(f'/api/tickets/{ticket.id}/', {'title': 'Hacked Title'})
        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN,
            f"Expected 403 Forbidden when customer edits another customer's ticket, but got {response.status_code}: {response.data}"
        )

    # -------------------------------------------------------------
    # 4. Department Alignment on Assignment
    # -------------------------------------------------------------
    def test_04_agent_assignment_department_mismatch_rejected(self):
        """
        CLUE: An agent can only be assigned to a ticket matching their department!
        Assigning a SECURITY ticket to a BILLING agent must fail with HTTP 400 Bad Request.
        """
        ticket = Ticket.objects.create(
            title="Suspected credential leak",
            description="Tokens found in public repo",
            category=Ticket.Category.SECURITY,
            priority=Ticket.Priority.HIGH,
            status=Ticket.Status.OPEN,
            created_by=self.admin_eve,
        )
        self.client.force_authenticate(user=self.admin_eve)
        response = self.client.post(f'/api/tickets/{ticket.id}/assign/', {'agent_id': self.agent_billing.id})
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            f"Expected 400 Bad Request when assigning SECURITY ticket to BILLING agent, but got {response.status_code}: {response.data}"
        )

    # -------------------------------------------------------------
    # 5. Workload Capacity Cap
    # -------------------------------------------------------------
    def test_05_agent_workload_capacity_cap(self):
        """
        CLUE: An agent cannot have more than 3 active (IN_PROGRESS) tickets!
        If agent_security already has 3 IN_PROGRESS tickets, attempting to assign
        a 4th ticket to them must fail with HTTP 400 Bad Request.
        """
        # Create 3 tickets already IN_PROGRESS for agent_security
        for i in range(3):
            Ticket.objects.create(
                title=f"Security issue #{i+1}",
                description="Active investigation",
                category=Ticket.Category.SECURITY,
                priority=Ticket.Priority.HIGH,
                status=Ticket.Status.IN_PROGRESS,
                created_by=self.admin_eve,
                assigned_to=self.agent_security,
            )

        new_ticket = Ticket.objects.create(
            title="4th Security issue",
            description="Pending assignment",
            category=Ticket.Category.SECURITY,
            priority=Ticket.Priority.HIGH,
            status=Ticket.Status.OPEN,
            created_by=self.admin_eve,
        )

        self.client.force_authenticate(user=self.admin_eve)
        response = self.client.post(f'/api/tickets/{new_ticket.id}/assign/', {'agent_id': self.agent_security.id})
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            f"Expected 400 Bad Request when assigning to an agent with >= 3 IN_PROGRESS tickets, but got {response.status_code}: {response.data}"
        )

    # -------------------------------------------------------------
    # 6. FSM: OPEN -> IN_PROGRESS Requires Assigned Agent
    # -------------------------------------------------------------
    def test_06_transition_to_in_progress_requires_assigned_agent(self):
        """
        CLUE: A ticket cannot transition to IN_PROGRESS unless it has an assigned_to agent.
        Attempting to PATCH status="IN_PROGRESS" on an unassigned ticket must return 400.
        """
        ticket = Ticket.objects.create(
            title="Unassigned ticket",
            description="Nobody owns this yet",
            category=Ticket.Category.SECURITY,
            priority=Ticket.Priority.MEDIUM,
            status=Ticket.Status.OPEN,
            created_by=self.customer_alice,
            assigned_to=None,
        )
        self.client.force_authenticate(user=self.agent_security)
        response = self.client.patch(f'/api/tickets/{ticket.id}/', {'status': Ticket.Status.IN_PROGRESS})
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            f"Expected 400 Bad Request when setting IN_PROGRESS without assigned agent, got {response.status_code}: {response.data}"
        )

    # -------------------------------------------------------------
    # 7. FSM: IN_PROGRESS -> RESOLVED Requires Detailed Resolution Summary
    # -------------------------------------------------------------
    def test_07_transition_to_resolved_requires_resolution_summary(self):
        """
        CLUE: Moving to RESOLVED requires resolution_summary with at least 20 characters!
        Short or empty resolution summaries must be rejected with HTTP 400.
        """
        ticket = Ticket.objects.create(
            title="Server certificate expired",
            description="HTTPS broken",
            category=Ticket.Category.SECURITY,
            priority=Ticket.Priority.HIGH,
            status=Ticket.Status.IN_PROGRESS,
            created_by=self.customer_alice,
            assigned_to=self.agent_security,
        )
        self.client.force_authenticate(user=self.agent_security)
        
        # Test empty resolution
        response_empty = self.client.patch(
            f'/api/tickets/{ticket.id}/',
            {'status': Ticket.Status.RESOLVED, 'resolution_summary': ''}
        )
        self.assertEqual(
            response_empty.status_code,
            status.HTTP_400_BAD_REQUEST,
            "Expected 400 Bad Request when resolving ticket with empty resolution_summary"
        )

        # Test too short resolution (< 20 chars)
        response_short = self.client.patch(
            f'/api/tickets/{ticket.id}/',
            {'status': Ticket.Status.RESOLVED, 'resolution_summary': 'Fixed it now.'}
        )
        self.assertEqual(
            response_short.status_code,
            status.HTTP_400_BAD_REQUEST,
            "Expected 400 Bad Request when resolving ticket with < 20 chars resolution_summary"
        )

    # -------------------------------------------------------------
    # 8. FSM: RESOLVED -> CLOSED Permissions
    # -------------------------------------------------------------
    def test_08_only_ticket_creator_or_admin_can_close_ticket(self):
        """
        CLUE: An agent cannot close a ticket! Only the customer who opened it or an Admin
        has authority to accept the resolution and mark it CLOSED.
        Agent attempting to close should receive HTTP 403 Forbidden.
        """
        ticket = Ticket.objects.create(
            title="Billing discrepancy $50",
            description="Overcharged on invoice",
            category=Ticket.Category.BILLING,
            priority=Ticket.Priority.MEDIUM,
            status=Ticket.Status.RESOLVED,
            resolution_summary="Processed $50 refund to credit card.",
            created_by=self.customer_alice,
            assigned_to=self.agent_billing,
        )
        # Agent tries to close
        self.client.force_authenticate(user=self.agent_billing)
        agent_resp = self.client.patch(f'/api/tickets/{ticket.id}/', {'status': Ticket.Status.CLOSED})
        self.assertEqual(
            agent_resp.status_code,
            status.HTTP_403_FORBIDDEN,
            f"Expected 403 Forbidden when agent attempts to close ticket, got {agent_resp.status_code}"
        )

        # Alice (creator) closes
        self.client.force_authenticate(user=self.customer_alice)
        alice_resp = self.client.patch(f'/api/tickets/{ticket.id}/', {'status': Ticket.Status.CLOSED})
        self.assertEqual(
            alice_resp.status_code,
            status.HTTP_200_OK,
            f"Expected 200 OK when ticket creator closes ticket, got {alice_resp.status_code}"
        )

    # -------------------------------------------------------------
    # 9. FSM: CLOSED is an Immutable Terminal State
    # -------------------------------------------------------------
    def test_09_closed_ticket_is_terminal_and_immutable(self):
        """
        CLUE: Once CLOSED, a ticket cannot transition to any other status.
        Any attempt to reopen or modify a CLOSED ticket must return HTTP 400 Bad Request.
        """
        ticket = Ticket.objects.create(
            title="Archived old issue",
            description="Already done and dusted",
            category=Ticket.Category.BILLING,
            priority=Ticket.Priority.LOW,
            status=Ticket.Status.CLOSED,
            created_by=self.customer_alice,
        )
        self.client.force_authenticate(user=self.admin_eve)
        response = self.client.patch(f'/api/tickets/{ticket.id}/', {'status': Ticket.Status.OPEN})
        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST,
            f"Expected 400 Bad Request when trying to reopen CLOSED ticket, got {response.status_code}: {response.data}"
        )

    # -------------------------------------------------------------
    # 10. Audit Logging on State Changes
    # -------------------------------------------------------------
    def test_10_audit_log_created_on_status_and_assignment_changes(self):
        """
        CLUE: Whenever a ticket's status or assigned_to changes, a TicketAuditLog
        entry MUST be recorded containing:
          - field_name ('status' or 'assigned_to')
          - old_value
          - new_value
          - actor
        """
        ticket = Ticket.objects.create(
            title="Audit test ticket",
            description="Tracking changes",
            category=Ticket.Category.SECURITY,
            priority=Ticket.Priority.MEDIUM,
            status=Ticket.Status.OPEN,
            created_by=self.customer_alice,
        )
        self.client.force_authenticate(user=self.admin_eve)

        # 1. Assign ticket
        assign_resp = self.client.post(f'/api/tickets/{ticket.id}/assign/', {'agent_id': self.agent_security.id})
        self.assertEqual(assign_resp.status_code, status.HTTP_200_OK, assign_resp.data)

        # 2. Update status to IN_PROGRESS
        status_resp = self.client.patch(f'/api/tickets/{ticket.id}/', {'status': Ticket.Status.IN_PROGRESS})
        self.assertEqual(status_resp.status_code, status.HTTP_200_OK, status_resp.data)

        # Check audit logs via API endpoint
        logs_resp = self.client.get(f'/api/tickets/{ticket.id}/audit_logs/')
        self.assertEqual(logs_resp.status_code, status.HTTP_200_OK)
        
        logged_fields = [entry['field_name'] for entry in logs_resp.data]
        self.assertIn(
            'assigned_to', logged_fields,
            f"Expected audit log entry for 'assigned_to', but found logs for: {logged_fields}"
        )
        self.assertIn(
            'status', logged_fields,
            f"Expected audit log entry for 'status', but found logs for: {logged_fields}"
        )
