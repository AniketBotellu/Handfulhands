from .models import Service, ServiceProvider, Booking
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import ServiceProvider, Booking


def service_list(request):
    providers = ServiceProvider.objects.filter(
        is_available=True,
        is_approved=True
    )
    return render(request, 'services/service_list.html', {'providers': providers})


@login_required
def book_service(request, provider_id):
    provider = get_object_or_404(
        ServiceProvider,
        id=provider_id,
        is_approved=True,
        is_available=True
    )

    if request.method == "POST":
        Booking.objects.create(
            provider=provider,
            customer=request.user,
            status='pending'
        )
        return redirect('booking_success')

    return render(request, 'services/book_service.html', {'provider': provider})


@login_required
def booking_success(request):
    return render(request, 'services/booking_success.html')


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(customer=request.user)
    return render(request, 'services/my_bookings.html', {'bookings': bookings})


@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, customer=request.user)

    if request.method == "POST" and booking.status in ['pending', 'accepted']:
        booking.status = 'cancelled'
        booking.save()

    return redirect('my_bookings')


@login_required
def provider_dashboard(request):
    try:
        provider = request.user.service_provider
    except ServiceProvider.DoesNotExist:
        return HttpResponseForbidden("You are not a service provider.")

    bookings = provider.bookings.all()

    context = {
        'provider': provider,
        'bookings': bookings,
        'total_count': bookings.count(),
        'pending_count': bookings.filter(status='pending').count(),
        'active_count': bookings.filter(status__in=['accepted', 'in_progress']).count(),
        'completed_count': bookings.filter(status='completed').count(),
    }

    return render(request, 'services/provider_dashboard.html', context)


@login_required
def accept_booking(request, booking_id):
    try:
        provider = request.user.service_provider
    except ServiceProvider.DoesNotExist:
        return HttpResponseForbidden("You are not a service provider.")

    booking = get_object_or_404(Booking, id=booking_id, provider=provider)

    if request.method == "POST" and booking.status == 'pending':
        booking.status = 'accepted'
        booking.save()

    return redirect('provider_dashboard')


@login_required
def reject_booking(request, booking_id):
    try:
        provider = request.user.service_provider
    except ServiceProvider.DoesNotExist:
        return HttpResponseForbidden("You are not a service provider.")

    booking = get_object_or_404(Booking, id=booking_id, provider=provider)

    if request.method == "POST" and booking.status == 'pending':
        booking.status = 'rejected'
        booking.save()

    return redirect('provider_dashboard')


@login_required
def start_booking(request, booking_id):
    try:
        provider = request.user.service_provider
    except ServiceProvider.DoesNotExist:
        return HttpResponseForbidden("You are not a service provider.")

    booking = get_object_or_404(Booking, id=booking_id, provider=provider)

    if request.method == "POST" and booking.status == 'accepted':
        booking.status = 'in_progress'
        booking.save()

    return redirect('provider_dashboard')


@login_required
def complete_booking(request, booking_id):
    try:
        provider = request.user.service_provider
    except ServiceProvider.DoesNotExist:
        return HttpResponseForbidden("You are not a service provider.")

    booking = get_object_or_404(Booking, id=booking_id, provider=provider)

    if request.method == "POST" and booking.status == 'in_progress':
        booking.status = 'completed'
        booking.save()

    return redirect('provider_dashboard')