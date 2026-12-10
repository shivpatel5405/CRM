from functools import wraps
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.exceptions import PermissionDenied
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import get_object_or_404


def admin_required(function=None):
    """Decorator for views that checks if the user is an Admin or Superuser."""
    actual_decorator = user_passes_test(
        lambda u: u.is_authenticated and (u.is_admin() or u.is_superuser),
        login_url='login'
    )
    if function:
        return actual_decorator(function)
    return actual_decorator


def manager_required(view_func):
    """Decorator for views that requires a Manager or Admin (raises 403 for Sales Reps)."""
    @wraps(view_func)
    @login_required
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_manager():
            raise PermissionDenied("Manager or Admin role required.")
        return view_func(request, *args, **kwargs)
    return _wrapped


def scope_queryset_for_user(queryset, user, field='assigned_to'):
    """Return all records for Managers/Admins, or only assigned records for Sales Reps."""
    if user.is_manager():
        return queryset
    return queryset.filter(**{field: user})


def get_scoped_object_or_403(queryset_or_model, user, field='assigned_to', **lookup):
    """Fetch object by lookup; raise PermissionDenied if a Sales Rep is not the assignee."""
    obj = get_object_or_404(queryset_or_model, **lookup)
    if not user.is_manager() and getattr(obj, f"{field}_id", None) != user.id:
        raise PermissionDenied("You do not have permission to access this record.")
    return obj


class RoleRequiredMixin(UserPassesTestMixin):
    """CBV Mixin to restrict access based on allowed roles."""
    allowed_roles = []

    def test_func(self):
        if not self.request.user.is_authenticated:
            return False
        if self.request.user.is_superuser:
            return True
        return self.request.user.role in self.allowed_roles
