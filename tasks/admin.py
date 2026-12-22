from django.contrib import admin
from .models import Board, TaskItem


@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "role_type")
    list_filter = ("role_type",)
    search_fields = ("name",)


@admin.register(TaskItem)
class TaskItemAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "board", "column", "completed")
    list_filter = ("completed", "column", "board")
    search_fields = ("title",)