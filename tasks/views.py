from django.contrib.auth.models import User
from rest_framework import generics, permissions, serializers as drf_serializers, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Board, TaskItem
from .serializers import BoardSerializer, TaskItemSerializer


class RegisterSerializer(drf_serializers.ModelSerializer):
    password = drf_serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        return User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class BoardListCreateView(generics.ListCreateAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Board.objects.all().order_by('-created_at')

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(owner=self.request.user)
        else:
            serializer.save()


class BoardDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.AllowAny]
    queryset = Board.objects.all()


class TaskItemListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskItemSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        qs = TaskItem.objects.all().order_by('-created_at')
        board_id = self.request.query_params.get('board')
        completed = self.request.query_params.get('completed')
        recurring = self.request.query_params.get('recurring')

        if board_id:
            qs = qs.filter(board_id=board_id)
        if completed in ['true', 'false']:
            qs = qs.filter(completed=(completed == 'true'))
        if recurring in ['true', 'false']:
            qs = qs.filter(is_recurring=(recurring == 'true'))
        return qs


class TaskItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskItemSerializer
    permission_classes = [permissions.AllowAny]
    queryset = TaskItem.objects.all()


class ResetDailyTasksView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request, board_id):
        try:
            board = Board.objects.get(pk=board_id)
        except Board.DoesNotExist:
            return Response({"detail": "Board not found."}, status=status.HTTP_404_NOT_FOUND)

        updated_count = TaskItem.objects.filter(
            board=board,
            is_recurring=True,
            completed=True
        ).update(completed=False)

        return Response({
            "message": "Recurring tasks reset for the new day.",
            "reset_count": updated_count
        }, status=status.HTTP_200_OK)
from django.shortcuts import render

def dashboard_view(request):
    return render(request, "index.html")