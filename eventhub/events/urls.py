from django.urls import path
from . import views

urlpatterns = [
    # Events
    path('events/',                              views.EventListView.as_view(),          name='event-list'),
    path('events/<int:pk>/',                     views.EventDetailView.as_view(),        name='event-detail'),
    path('events/<int:pk>/status/',              views.EventDetailView.as_view(),        name='event-status'),   # PATCH via detail view
    path('events/<int:pk>/upcoming/',            views.EventDetailView.as_view(),        name='event-upcoming'), # filtered via list
    path('events/<int:pk>/venue/',               views.EventDetailView.as_view(),        name='event-venue'),

    # Reservations
    path('reservations/',                        views.ReservationListView.as_view(),    name='reservation-list'),
    path('reservations/<int:pk>/',               views.ReservationDetailView.as_view(),  name='reservation-detail'),
    path('reservations/<int:pk>/cancel/',        views.CancelReservationView.as_view(),  name='reservation-cancel'),
]
