from django.urls import path
from . import views

urlpatterns = [
    path('', views.service_list, name='service_list'),
    path('book/<int:provider_id>/', views.book_service, name='book_service'),
    path('booking-success/', views.booking_success, name='booking_success'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),

    path('provider/dashboard/', views.provider_dashboard, name='provider_dashboard'),
    path('provider/booking/<int:booking_id>/accept/', views.accept_booking, name='accept_booking'),
    path('provider/booking/<int:booking_id>/reject/', views.reject_booking, name='reject_booking'),
    path('provider/booking/<int:booking_id>/start/', views.start_booking, name='start_booking'),
    path('provider/booking/<int:booking_id>/complete/', views.complete_booking, name='complete_booking'),
]