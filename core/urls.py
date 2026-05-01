from django.contrib import admin
from django.urls import path, include

from questions.views import QuestionListView
from attempts.views import AttemptCreateView

from subjects.views import SubjectListCreateView, TopicListCreateView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Questions API
    path('api/questions/', QuestionListView.as_view()),

    # Attempts API
    path('api/attempts/', AttemptCreateView.as_view()),

    # Subjects API
    path('api/subjects/', SubjectListCreateView.as_view()),

    # Topics API
    path('api/topics/', TopicListCreateView.as_view()),
]