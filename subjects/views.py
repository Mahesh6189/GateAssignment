from rest_framework import generics
from .models import Subject, Topic
from .serializers import SubjectSerializer, TopicSerializer

# Subjects API
class SubjectListCreateView(generics.ListCreateAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer


# Topics API
class TopicListCreateView(generics.ListCreateAPIView):
    queryset = Topic.objects.all()
    serializer_class = TopicSerializer