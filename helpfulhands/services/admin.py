from django.contrib import admin
from .models import Service, ServiceProvider, Booking


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'service',
        'phone',
        'experience',
        'price',
        'is_available',
        'is_approved',
    )
    list_filter = ('service', 'is_available', 'is_approved')
    search_fields = ('user__username', 'phone')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'provider', 'status', 'booked_at')
    list_filter = ('status', 'booked_at', 'provider__service')
    search_fields = ('customer__username', 'provider__user__username')
    ordering = ('-booked_at',)

    actions = [
        'mark_accepted',
        'mark_in_progress',
        'mark_completed',
        'mark_cancelled',
        'mark_rejected',
    ]

    @admin.action(description="Mark selected bookings as Accepted")
    def mark_accepted(self, request, queryset):
        queryset.update(status='accepted')

    @admin.action(description="Mark selected bookings as In Progress")
    def mark_in_progress(self, request, queryset):
        queryset.update(status='in_progress')

    @admin.action(description="Mark selected bookings as Completed")
    def mark_completed(self, request, queryset):
        queryset.update(status='completed')

    @admin.action(description="Mark selected bookings as Cancelled")
    def mark_cancelled(self, request, queryset):
        queryset.update(status='cancelled')

    @admin.action(description="Mark selected bookings as Rejected")
    def mark_rejected(self, request, queryset):
        queryset.update(status='rejected')