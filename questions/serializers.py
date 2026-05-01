from rest_framework import serializers
from .models import Question

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = [
            'id',
            'subject',
            'topic',
            'text',
            'difficulty',
            'year',
            'option_a',
            'option_b',
            'option_c',
            'option_d',
        ]