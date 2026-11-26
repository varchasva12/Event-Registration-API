from django.shortcuts import get_object_or_404
from django.utils import timezone

from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, AllowAny

from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer


# GET: List all upcoming events
class EventListView(generics.ListAPIView):

    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Event.objects.filter(
            date__gte=timezone.now()
        ).order_by('date')


# GET: Event details
class EventDetailView(generics.RetrieveAPIView):

    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [AllowAny]


# POST: Register for an event
class RegisterEventView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, event_id):

        event = get_object_or_404(Event, id=event_id)

        # Check if event has already started
        if event.date <= timezone.now():
            return Response(
                {"error": "This event has already started."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Prevent duplicate registration
        if Registration.objects.filter(
            user=request.user,
            event=event
            ).exists():

            return Response(
                {"error": "You are already registered for this event."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Check event capacity
        if event.registrations.count() >= event.capacity:

            return Response(
                {"error": "This event is full."},
                status=status.HTTP_400_BAD_REQUEST
            )

        registration = Registration.objects.create(
            user=request.user,
            event=event
        )

        serializer = RegistrationSerializer(registration)

        return Response(
            {
                "message": "Registration successful!",
                "registration": serializer.data
            },
            status=status.HTTP_201_CREATED
        )


# GET: View user's registrations
class MyRegistrationsView(generics.ListAPIView):

    serializer_class = RegistrationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(
            user=self.request.user
        ).select_related('event').order_by('-registered_at')


# DELETE: Cancel registration
class CancelRegistrationView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, registration_id):

        registration = get_object_or_404(
            Registration,
            id=registration_id,
            user=request.user
        )

        registration.delete()

        return Response(
            {"message": "Registration cancelled successfully."},
            status=status.HTTP_200_OK
        )