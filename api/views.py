from rest_framework import viewsets, permissions, filters
from accounts.decorators import scope_queryset_for_user
from accounts.models import User
from customers.models import Customer
from leads.models import Lead
from opportunities.models import Opportunity
from tasks.models import Task

from .serializers import (
    UserSerializer,
    CustomerSerializer,
    LeadSerializer,
    OpportunitySerializer,
    TaskSerializer
)


class IsManagerForDelete(permissions.BasePermission):
    """Allow authenticated users for read/create/update, but restrict DELETE to Managers/Admins."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method == 'DELETE':
            return request.user.is_manager()
        return True


class RoleScopedModelViewSet(viewsets.ModelViewSet):
    """Base ViewSet that scopes records to assigned_to for Sales Reps and blocks reassignment/deletion."""
    permission_classes = [IsManagerForDelete]

    def get_queryset(self):
        return scope_queryset_for_user(super().get_queryset(), self.request.user)

    def perform_create(self, serializer):
        if not self.request.user.is_manager():
            serializer.save(assigned_to=self.request.user)
        else:
            assigned_to = serializer.validated_data.get('assigned_to') or self.request.user
            serializer.save(assigned_to=assigned_to)

    def perform_update(self, serializer):
        if not self.request.user.is_manager():
            serializer.save(assigned_to=self.request.user)
        else:
            serializer.save()


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint to view user profiles."""
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['username', 'email', 'first_name', 'last_name']


class CustomerViewSet(RoleScopedModelViewSet):
    """API endpoint for Customer CRUD operations."""
    queryset = Customer.objects.select_related('assigned_to').prefetch_related('contacts').all()
    serializer_class = CustomerSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'email', 'company', 'phone']


class LeadViewSet(RoleScopedModelViewSet):
    """API endpoint for Lead CRUD operations."""
    queryset = Lead.objects.select_related('assigned_to').all()
    serializer_class = LeadSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'first_name', 'last_name', 'company', 'email']


class OpportunityViewSet(RoleScopedModelViewSet):
    """API endpoint for Sales Opportunities CRUD operations."""
    queryset = Opportunity.objects.select_related('customer', 'assigned_to').all()
    serializer_class = OpportunitySerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'customer__name']


class TaskViewSet(RoleScopedModelViewSet):
    """API endpoint for Task and Activity CRUD operations."""
    queryset = Task.objects.select_related('assigned_to', 'customer', 'lead', 'opportunity').all()
    serializer_class = TaskSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'description']
