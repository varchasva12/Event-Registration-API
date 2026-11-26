from rest_framework import serializers
from .models import Event, Registration


class EventSerializer(serializers.ModelSerializer):

    organizer_name = serializers.CharField(
        source="organizer.username",
        read_only=True
    )

    registered_count = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = [
            'id',
            'title',
            'description',
            'location',
            'date',
            'capacity',
            'organizer_name',
            'registered_count'
        ]

    def get_registered_count(self, obj):
        return obj.registrations.count()


class RegistrationSerializer(serializers.ModelSerializer):

    event_title = serializers.CharField(
        source="event.title",
        read_only=True
    )

    class Meta:
        model = Registration
        fields = [
            'id',
            'event',
            'event_title',
            'registered_at'
        ]

        read_only_fields = ['registered_at']