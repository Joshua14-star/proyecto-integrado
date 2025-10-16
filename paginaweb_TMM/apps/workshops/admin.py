# apps/workshops/admin.py
from django.contrib import admin
from .models import Workshop, Enrollment

@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'price_clp', 'capacity', 'published')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('published', 'date')
    search_fields = ('title', 'summary', 'description')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'workshop', 'status', 'created_at')
    list_filter = ('status', 'workshop')
    search_fields = ('name', 'email')
    readonly_fields = ('created_at',)

