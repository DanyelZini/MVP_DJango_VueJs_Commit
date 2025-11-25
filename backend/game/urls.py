from django.urls import path
from .views import (
    RoomCreateView,
    RoomListView,
    RoomJoinView,
    RoomHistoryListView,
)

urlpatterns = [
    path("rooms/", RoomListView.as_view(), name="room-list"),
    path("rooms/create/", RoomCreateView.as_view(), name="room-create"),
    path("rooms/<int:pk>/join/", RoomJoinView.as_view(), name="room-join"),
    path("rooms/<int:room_id>/history/", RoomHistoryListView.as_view(), name="room-history"),
]
