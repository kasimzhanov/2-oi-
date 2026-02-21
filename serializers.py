from rest_framework import serializers
from .models import Project, Task
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "title", "created_at"]

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "is_done", "priority", "created_at"]
class ProjectDetailSerializer(serializers.ModelSerializer):
    tasks_count = serializers.IntegerField(source="tasks.count", read_only=True)
    done_tasks_count = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ["id", "title", "created_at", "tasks_count", "done_tasks_count"]

    def get_done_tasks_count(self, obj):
        return obj.tasks.filter(is_done=True).count()
    

class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = "__all__"

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Минимум 3 символа")
        return value

    def validate_priority(self, value):
        if value not in range(1, 6):
            raise serializers.ValidationError("Priority 1..5")
        return value

    def validate(self, data):
        if data.get("is_done") and not data.get("description"):
            raise serializers.ValidationError(
                "Нельзя завершить задачу без description"
            )
        return data