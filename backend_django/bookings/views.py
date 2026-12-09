from django.contrib.auth import authenticate
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Bus, Seat, Booking
from .serializers import UserRegisterSerializer, BusSerializer, BookingSerializer


@api_view(['POST'])
def register_view(request):
    serializer = UserRegisterSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key}, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)

    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response(
            {'token': token.key, 'user_id': user.id},
            status=status.HTTP_200_OK
        )

    return Response(
        {'error': 'Invalid Credentials'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['GET', 'POST'])
def bus_list_create_view(request):
    if request.method == 'GET':
        buses = Bus.objects.all()
        serializer = BusSerializer(buses, many=True)
        return Response(serializer.data)

    serializer = BusSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def bus_detail_view(request, pk):
    bus = get_object_or_404(Bus, pk=pk)

    if request.method == 'GET':
        serializer = BusSerializer(bus)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        serializer = BusSerializer(
            bus,
            data=request.data,
            partial=(request.method == 'PATCH')
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    bus.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def booking_view(request):
    seat_id = request.data.get('seat')

    try:
        seat = Seat.objects.get(id=seat_id)
        if seat.is_booked:
            return Response(
                {'error': 'Seat already booked'},
                status=status.HTTP_400_BAD_REQUEST
            )

        seat.is_booked = True
        seat.save()
        booking = Booking.objects.create(
            user=request.user,
            bus=seat.bus,
            seat=seat
        )
        serializer = BookingSerializer(booking)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    except Seat.DoesNotExist:
        return Response(
            {'error': 'Invalid Seat ID'},
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_booking_view(request, user_id):
    if request.user.id != user_id:
        return Response(
            {'error': 'Unauthorized'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    bookings = Booking.objects.filter(user_id=user_id)
    serializer = BookingSerializer(bookings, many=True)
    return Response(serializer.data)
