from rest_framework import serializers

from .models import Category, Task


class CategorySerializer(serializers.ModelSerializer):
    """
    Сериализатор для категорий.
    """

    class Meta:
        model = Category
        fields = ["id", "name", "color", "description", "created_at", "updated_at"]
        read_only_fields = ["id", "created_at", "updated_at"]


class TaskListSerializer(serializers.ModelSerializer):
    """
    Используется когда бот запрашивает все задачи пользователя.
    """

    categories = CategorySerializer(many=True, read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    priority_display = serializers.CharField(source="get_priority_display", read_only=True)

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "status",
            "status_display",
            "priority",
            "priority_display",
            "due_date",
            "categories",
            "notification_sent",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class TaskDetailSerializer(serializers.ModelSerializer):
    """
    Детальный сериализатор для ОДНОЙ задачи.
    """

    categories = CategorySerializer(many=True, read_only=True)
    category_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        write_only=True,
        queryset=Category.objects.all(),
        source="categories",
    )
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "status",
            "priority",
            "due_date",
            "completed_at",
            "user",
            "categories",
            "category_ids",
            "notification_sent",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "user", "created_at", "updated_at"]


class TaskCreateSerializer(serializers.ModelSerializer):
    """
    Сериализатор для создания задачи из бота.
    """

    category_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Category.objects.all(),
        source="categories",
        required=False,
    )

    class Meta:
        model = Task
        fields = ["id", "title", "description", "priority", "due_date", "category_ids"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        categories = validated_data.pop("categories", [])
        validated_data["user"] = self.context["request"].user
        task = Task.objects.create(**validated_data)
        if categories:
            task.categories.set(categories)

        return task
