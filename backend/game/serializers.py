from rest_framework import serializers
from .models import Room, RoomHistory

class RoomSerializer(serializers.ModelSerializer):
    participants = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    owner = serializers.ReadOnlyField(source="owner.id")

    class Meta:
        model = Room
        fields = ["id", "name", "owner", "participants", "created_at"]
        read_only_fields = ["owner", "participants", "created_at"]


class RoomHistorySerializer(serializers.ModelSerializer):
    participants = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    room = serializers.ReadOnlyField(source="room.id")

    class Meta:
        model = RoomHistory
        fields = ["id", "room", "participants", "created_at"]
