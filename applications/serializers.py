from .models import JobApplication
from rest_framework import serializers

class JobApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        fields = '__all__'
        model = JobApplication
