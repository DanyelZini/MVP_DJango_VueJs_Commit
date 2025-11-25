from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Room, RoomHistory
from .serializers import RoomSerializer, RoomHistorySerializer


class RoomCreateView(generics.CreateAPIView):
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        room = serializer.save(owner=self.request.user)
        room.participants.add(self.request.user)


class RoomListView(generics.ListAPIView):
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Room.objects.all()


class RoomJoinView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        try:
            room = Room.objects.get(pk=pk)
        except Room.DoesNotExist:
            return Response(
                {"detail": "Sala não encontrada"},
                status=status.HTTP_404_NOT_FOUND,
            )

        if not room.can_join():
            return Response(
                {"detail": "Sala cheia (máx 4)"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        room.participants.add(request.user)
        serializer = RoomSerializer(room)
        return Response(serializer.data, status=status.HTTP_200_OK)


class RoomHistoryListView(generics.ListAPIView):
    serializer_class = RoomHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        room_id = self.kwargs["room_id"]
        return RoomHistory.objects.filter(room_id=room_id)
