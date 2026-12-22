from rest_framework import serializers
from .models import Board, TaskItem


class BoardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Board
        fields = ['id', 'owner', 'name', 'role_type', 'columns', 'created_at']

class TaskItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskItem
        fields = ['id', 'board', 'title', 'details', 'completed', 'is_recurring', 'created_at']

    def validate_details(self, value):
        if not isinstance(value, dict):
            raise serializers.ValidationError("details must be a JSON object.")

        board = self.initial_data.get('board') or getattr(self.instance, 'board_id', None)
        if board:
            try:
                board_obj = Board.objects.get(pk=board)
                allowed_cols = set(board_obj.columns or [])
                if allowed_cols:
                    extra_keys = set(value.keys()) - allowed_cols
                    if extra_keys:
                        raise serializers.ValidationError(
                            f"Unexpected fields for this board: {sorted(extra_keys)}. Allowed: {sorted(allowed_cols)}"
                        )
            except Board.DoesNotExist:
                pass

        return value