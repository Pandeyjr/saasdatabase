from django.contrib import admin
from .models import Company


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    """
    Admin interface for Company model with enhanced functionality
    for managing multi-tenant companies.
    """
    list_display = ('name', 'contact_email', 'database_name', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'contact_email', 'database_name')
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Company Information', {
            'fields': ('name', 'contact_email')
        }),
        ('Database Configuration', {
            'fields': ('database_name',),
            'description': 'Database identifier for this tenant (lowercase, no spaces)'
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def get_readonly_fields(self, request, obj=None):
        """
        Make database_name readonly after creation to prevent
        accidental changes that could break tenant databases.
        """
        if obj:  # Editing an existing object
            return self.readonly_fields + ('database_name',)
        return self.readonly_fields