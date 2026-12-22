from django.contrib.auth.models import User
from django.db import models


class Board(models.Model):
    ROLE_CHOICES = [
        ('student', 'Student'),
        ('employer', 'Employer'),
        ('custom', 'Custom'),
    ]

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='boards',
        null=True,
        blank=True,
    )
    name = models.CharField(max_length=120)
    role_type = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    columns = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.columns:
            if self.role_type == 'student':
                self.columns = ['To Do', 'Studying / Coding', 'Revision', 'Done']
            elif self.role_type == 'employer':
                self.columns = ['Backlog', 'In Progress', 'Review', 'Completed']
            else:
                self.columns = ['To Do', 'In Progress', 'Done']
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.role_type})"


class TaskItem(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=200)
    column = models.CharField(max_length=80, default='To Do')
    details = models.JSONField(default=dict, blank=True)
    is_recurring = models.BooleanField(default=False)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title