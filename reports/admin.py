from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display  = ('reference', 'category', 'status', 'created_at')
    list_filter   = ('status', 'category')
    search_fields = ('reference', 'description')
    list_editable = ('status',) 