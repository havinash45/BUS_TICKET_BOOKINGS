from django.urls import path

from .views import (
    register_view,
    login_view,
    bus_list_create_view,
    bus_detail_view,
    booking_view,
    user_booking_view,
)

urlpatterns = [
    path('buses/', bus_list_create_view, name='buslist'),
    path('buses/<int:pk>/', bus_detail_view, name='bus-detail'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('user/<int:user_id>/bookings/', user_booking_view, name='user-bookings'),
    path('booking/', booking_view, name='booking'),
]
