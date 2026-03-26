from rest_framework import serializers
from .models import Schedule

class ScheduleSerializer(serializers.ModelSerializer):
    title = serializers.SerializerMethodField()
    start = serializers.SerializerMethodField()
    end = serializers.SerializerMethodField()

    class Meta:
        model = Schedule
        fields = ['title', 'start', 'end']

    def get_title(self, obj):
        return f"{obj.teacher.name} - {obj.course.name} - {obj.room} xona"

    def get_start(self, obj):
        return f"{obj.date}T{obj.start_time}"

    def get_end(self, obj):
        return f"{obj.date}T{obj.end_time}"