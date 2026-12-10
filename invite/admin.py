from django.contrib import admin

from .models import Invitation


class InvitationAdmin(admin.ModelAdmin):
        """Admin view to read and delete Invitations."""
        list_display = ('username', 'first_name', 'last_name', 'email',
                        'date_invited', 'is_super_user',)
        list_display_links = None
        search_fields = ('username', 'first_name', 'last_name', 'email',)
        ordering = ('-date_invited',)
        
        def has_add_permission(self, request):
            return False
    
        def has_change_permission(self, request, obj=None):
            return False

admin.site.register(Invitation, InvitationAdmin)