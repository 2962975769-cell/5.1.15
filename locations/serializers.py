from rest_framework import serializers
from django.contrib.auth import get_user_model
from skills.serializers import SkillSerializer

User = get_user_model()


class LocationSerializer(serializers.Serializer):
    latitude = serializers.FloatField(required=True)
    longitude = serializers.FloatField(required=True)
    location_name = serializers.CharField(required=False, allow_blank=True)


class LocationSearchSerializer(serializers.Serializer):
    latitude = serializers.FloatField(required=True)
    longitude = serializers.FloatField(required=True)
    radius_km = serializers.FloatField(required=False, default=10, min_value=1, max_value=100)
    keyword = serializers.CharField(required=False, allow_blank=True)
    category_id = serializers.IntegerField(required=False, allow_null=True)
    skill_type = serializers.ChoiceField(
        choices=['offer', 'request'], 
        required=False, 
        allow_null=True
    )
    min_rating = serializers.FloatField(required=False, default=0, min_value=0, max_value=5)


class DistanceResultSerializer(serializers.Serializer):
    distance_km = serializers.FloatField()
    from_location = LocationSerializer()
    to_location = LocationSerializer()


class SkillWithDistanceSerializer(SkillSerializer):
    distance = serializers.FloatField(required=False, allow_null=True)
    
    class Meta(SkillSerializer.Meta):
        fields = SkillSerializer.Meta.fields + ['distance']


class UserWithDistanceSerializer(serializers.ModelSerializer):
    distance = serializers.FloatField(required=False, allow_null=True)
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = [
            'id', 'username', 'full_name', 'avatar', 'bio',
            'location_name', 'credit_score', 'total_reviews',
            'distance'
        ]
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class BoundingBoxSerializer(serializers.Serializer):
    min_lat = serializers.FloatField()
    max_lat = serializers.FloatField()
    min_lon = serializers.FloatField()
    max_lon = serializers.FloatField()
    center_lat = serializers.FloatField()
    center_lon = serializers.FloatField()
    radius_km = serializers.FloatField()
