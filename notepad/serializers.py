from rest_framework import serializers
from .models import Notepad

class NoteSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()

    class Meta:
        model = Notepad
        fields = ["id", "title", "content", "like_count", "is_active", "is_pinned"]

    def get_like_count(self, obj):
        return obj.note_like.count()
