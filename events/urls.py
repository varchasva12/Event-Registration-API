from django.urls import path
from .views import (
    EventListView,
    EventDetailView,
    RegisterEventView,
    MyRegistrationsView,
    CancelRegistrationView
)

urlpatterns = [

    # Events
    path('events/', EventListView.as_view(), name='event-list'),

    path(
        'events/<int:pk>/',
        EventDetailView.as_view(),
        name='event-detail'
    ),

    # Register
    path(
        'events/<int:event_id>/register/',
        RegisterEventView.as_view(),
        name='event-register'
    ),

    # User registrations
    path(
        'my-registrations/',
        MyRegistrationsView.as_view(),
        name='my-registrations'
    ),

    # Cancel registration
    path(
        'registrations/<int:registration_id>/cancel/',
        CancelRegistrationView.as_view(),
        name='cancel-registration'
    ),
]