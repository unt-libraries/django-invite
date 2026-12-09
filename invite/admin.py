from django.contrib import admin

from .models import Invitation


class InvitationAdmin(admin.ModelAdmin):
        """Admin view to manually manage Invitations."""
        list_display = ('username', 'first_name', 'last_name', 'email',
                        'date_invited', 'is_super_user',)
        list_display_links = ('username',)
        list_filter = ('is_super_user', 'date_invited',)
        search_fields = ('username', 'first_name', 'last_name', 'email',
                        'activation_code')
        ordering = ('-date_invited',)

admin.site.register(Invitation, InvitationAdmin)