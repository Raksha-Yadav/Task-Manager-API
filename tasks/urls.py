from django.urls import path
from .views import (
    BoardListCreateView,
    BoardDetailView,
    TaskItemListCreateView,
    TaskItemDetailView,
    ResetDailyTasksView,
    RegisterView,
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('boards/', BoardListCreateView.as_view(), name='board-list-create'),
    path('boards/<int:pk>/', BoardDetailView.as_view(), name='board-detail'),
    path('boards/<int:board_id>/reset-daily/', ResetDailyTasksView.as_view(), name='board-reset-daily'),
    path('items/', TaskItemListCreateView.as_view(), name='taskitem-list-create'),
    path('items/<int:pk>/', TaskItemDetailView.as_view(), name='taskitem-detail'),
]