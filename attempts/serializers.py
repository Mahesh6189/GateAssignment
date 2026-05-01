from rest_framework import serializers
from .models import Attempt

class AttemptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attempt
        fields = ['id', 'question', 'selected_option']

    def create(self, validated_data):
        user = self.context['request'].user
        return Attempt.objects.create(user=user, **validated_data)