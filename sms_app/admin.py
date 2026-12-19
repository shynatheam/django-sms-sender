from django.contrib import admin
from .models import SMSHistory


@admin.register(SMSHistory)
class SMSHistoryAdmin(admin.ModelAdmin):

    list_display = (
        'phone_number',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'phone_number',
        'message',
    )

    readonly_fields = ('created_at',)

    ordering = ('-created_at',)
