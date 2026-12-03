from rest_framework import viewsets, permissions, generics
from django.contrib.auth.models import User
from .models import Expense, Task
from .serializers import UserSerializer, ExpenseSerializer, TaskSerializer

# নতুন ইউজার রেজিস্ট্রেশনের জন্য API
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = UserSerializer


# খরচের তালিকা (Expense CRUD) API
class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user).order_by('-date')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


# কাজের তালিকা (To-Do / Task CRUD) API
class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)