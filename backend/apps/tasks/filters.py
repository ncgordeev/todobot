from django_filters import rest_framework as filters

from .models import Task


class TaskFilter(filters.FilterSet):
    """
    Фильтры для задач.
    """

    status = filters.MultipleChoiceFilter(choices=Task.Status.choices)
    priority = filters.MultipleChoiceFilter(choices=Task.Priority.choices)
    category = filters.NumberFilter(field_name="categories__id")
    due_date_from = filters.DateTimeFilter(field_name="due_date", lookup_expr="gte")
    due_date_to = filters.DateTimeFilter(field_name="due_date", lookup_expr="lte")

    class Meta:
        model = Task
        fields = ["status", "priority", "category", "due_date_from", "due_date_to"]
