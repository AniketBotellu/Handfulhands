from django.db import models
from django.contrib.auth.models import User


class Service(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class ServiceProvider(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='service_provider'
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='providers'
    )

    phone = models.CharField(max_length=15)
    address = models.TextField()
    experience = models.PositiveIntegerField(help_text="Experience in years")
    price = models.PositiveIntegerField(help_text="Price per service")
    is_available = models.BooleanField(default=True)
    is_approved = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.service.name}"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('rejected', 'Rejected'),
    ]

    provider = models.ForeignKey(
        ServiceProvider,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    booked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    class Meta:
        ordering = ['-booked_at']

    def __str__(self):
        return f"{self.customer.username} → {self.provider.user.username} ({self.status})"