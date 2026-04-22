from rest_framework.permissions import BasePermission

class IsAdminOrFaculty(BasePermission):
    """Allow access to Admin or Faculty group members."""
    def has_permission(self, request, view):
        return request.user.groups.filter(name__in=['Admin', 'Faculty']).exists()

class IsStudentOwner(BasePermission):
    """Allow students to only view their own record."""
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user