from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .filters import TaskFilter
from .models import Category, Task
from .serializers import CategorySerializer, TaskCreateSerializer, TaskDetailSerializer, TaskListSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    API для управления задачами.
    """

    filter_backends = [DjangoFilterBackend]
    filterset_class = TaskFilter

    def get_queryset(self):
        """
        Задачи конкретного пользователя.
        """
        return Task.objects.filter(user=self.request.user).prefetch_related("categories")

    def get_serializer_class(self):
        """
        Получаем нужный сериалайзер.
        """
        if self.action == "list":
            return TaskListSerializer
        if self.action == "create":
            return TaskCreateSerializer
        return TaskDetailSerializer

    @action(detail=True, methods=["post"])
    def mark_done(self, request, pk=None):
        """
        Помечает задачу как выполненую.
        """
        task = self.get_object()
        task.status = Task.Status.DONE
        task.completed_at = timezone.now()
        task.save()
        return Response(TaskDetailSerializer(task).data)

    @action(detail=False, methods=["get"])
    def overdue(self, request):
        """
        Возвращает просроченные задачи.
        """
        now = timezone.now()
        overdue_tasks = self.get_queryset().filter(
            due_date__lt=now,
            status__in=(
                Task.Status.TODO,
                Task.Status.IN_PROGRESS,
            ),
        )
        serializer = TaskListSerializer(overdue_tasks, many=True)
        return Response(serializer.data)


class CategoryViewSet(viewsets.ModelViewSet):
    """
    API для управления категориями.
    """

    queryset = Category.objects.all()
    serializer_class = CategorySerializer
