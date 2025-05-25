from rest_framework import serializers
from .models import Policy


class PolicySerializer(serializers.ModelSerializer):
    schoolCd = serializers.StringRelatedField()
    jobCd = serializers.StringRelatedField()
    mrgSttsCd = serializers.StringRelatedField()
    regions = serializers.StringRelatedField(many=True)

    class Meta:
        model = Policy
        fields = '__all__'
