from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Attempt
from .serializers import AttemptSerializer


# ✅ CREATE ATTEMPT
class AttemptCreateView(generics.CreateAPIView):
    queryset = Attempt.objects.all()
    serializer_class = AttemptSerializer


# ✅ RESULT API
class ResultView(APIView):
    def get(self, request):
        user = request.user

        attempts = Attempt.objects.filter(user=user)

        total = attempts.count()
        correct = attempts.filter(is_correct=True).count()
        wrong = total - correct

        score = (correct / total * 100) if total > 0 else 0

        return Response({
            "total_attempts": total,
            "correct": correct,
            "wrong": wrong,
            "score_percent": round(score, 2)
        })