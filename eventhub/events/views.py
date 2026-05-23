from rest_framework import generics, status
from rest_framework.response import Response
from .models import Event, Reservation
from .serializers import EventSerializer, ReservationSerializer


# ── Event Views ──────────────────────────────────────────────────────────────

class EventListView(generics.ListCreateAPIView):
    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = Event.objects.all()

        status_param = self.request.query_params.get('status')
        venue_param  = self.request.query_params.get('venue')

        if status_param == 'upcoming':
            queryset = queryset.filter(status__in=['upcoming', 'ongoing'])
        elif status_param:
            queryset = queryset.filter(status=status_param)

        if venue_param:
            queryset = queryset.filter(venue__icontains=venue_param)

        return queryset


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset         = Event.objects.all()
    serializer_class = EventSerializer


# ── Reservation Views ─────────────────────────────────────────────────────────

class ReservationListView(generics.ListCreateAPIView):
    serializer_class = ReservationSerializer

    def get_queryset(self):
        queryset = Reservation.objects.all()
        event_id = self.request.query_params.get('event_id')
        if event_id:
            queryset = queryset.filter(event_id=event_id)
        return queryset


class ReservationDetailView(generics.RetrieveAPIView):
    queryset         = Reservation.objects.all()
    serializer_class = ReservationSerializer


class CancelReservationView(generics.GenericAPIView):
    queryset         = Reservation.objects.all()
    serializer_class = ReservationSerializer

    def post(self, request, pk):
        reservation = self.get_object()

        if reservation.status == 'cancelled':
            return Response(
                {'detail': 'Reservation is already cancelled.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Restore seats to the event
        reservation.event.available_seats += reservation.seats_reserved
        reservation.event.save()

        reservation.status = 'cancelled'
        reservation.save()

        return Response(
            self.get_serializer(reservation).data,
            status=status.HTTP_200_OK
        )
