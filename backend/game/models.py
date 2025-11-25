from django.db import models
from django.contrib.auth.models import User

class Room(models.Model):
    name = models.CharField(max_length=50, unique=True)
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="owned_rooms"
    )
    participants = models.ManyToManyField(
        User, related_name="rooms", blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def can_join(self):
        return self.participants.count() < 4

    def __str__(self):
        return self.name


class RoomHistory(models.Model):
    room = models.ForeignKey(
        Room, on_delete=models.CASCADE, related_name="history"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    participants = models.ManyToManyField(
        User, related_name="room_histories"
    )

    def __str__(self):
        return f"Histórico da sala {self.room_id} em {self.created_at}"
