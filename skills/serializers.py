from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import SkillCategory, Skill, SkillImage, Booking

User = get_user_model()


class UserMinimalSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'full_name', 'avatar', 'credit_score']
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class SkillCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillCategory
        fields = ['id', 'name', 'name_zh', 'description', 'parent', 'icon', 'sort_order']


class SkillImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SkillImage
        fields = ['id', 'image', 'caption', 'sort_order']


class SkillSerializer(serializers.ModelSerializer):
    owner = UserMinimalSerializer(read_only=True)
    category_name = serializers.CharField(source='category.name_zh', read_only=True)
    images = SkillImageSerializer(many=True, read_only=True)
    tags_list = serializers.SerializerMethodField()
    
    class Meta:
        model = Skill
        fields = [
            'id', 'owner', 'category', 'category_name', 'title', 'description',
            'type', 'hourly_rate', 'min_hours', 'max_hours',
            'latitude', 'longitude', 'location_name',
            'tags', 'tags_list', 'images',
            'status', 'total_bookings', 'average_rating', 'review_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'owner', 'status', 'total_bookings', 'average_rating', 
            'review_count', 'created_at', 'updated_at'
        ]
    
    def get_tags_list(self, obj):
        return obj.get_tags_list()


class SkillCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = [
            'category', 'title', 'description', 'type',
            'hourly_rate', 'min_hours', 'max_hours',
            'latitude', 'longitude', 'location_name', 'tags'
        ]
    
    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)


class BookingSerializer(serializers.ModelSerializer):
    skill = SkillSerializer(read_only=True)
    requester = UserMinimalSerializer(read_only=True)
    provider = UserMinimalSerializer(read_only=True)
    skill_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Booking
        fields = [
            'id', 'skill', 'skill_id', 'requester', 'provider',
            'hours', 'total_coins', 'scheduled_time',
            'actual_start_time', 'actual_end_time',
            'status', 'requester_notes', 'provider_notes',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'requester', 'provider', 'total_coins',
            'actual_start_time', 'actual_end_time', 'status',
            'created_at', 'updated_at'
        ]
    
    def validate(self, data):
        from skills.models import Skill
        
        skill = Skill.objects.get(id=data['skill_id'])
        if skill.status != 'active':
            raise serializers.ValidationError({'skill_id': 'This skill is not currently available.'})
        
        hours = data.get('hours', 0)
        if skill.min_hours and hours < skill.min_hours:
            raise serializers.ValidationError({
                'hours': f'Minimum hours required: {skill.min_hours}'
            })
        if skill.max_hours and hours > skill.max_hours:
            raise serializers.ValidationError({
                'hours': f'Maximum hours allowed: {skill.max_hours}'
            })
        
        return data
    
    def create(self, validated_data):
        skill = Skill.objects.get(id=validated_data['skill_id'])
        
        requester = self.context['request'].user
        if skill.type == 'offer':
            provider = skill.owner
        else:
            provider = skill.owner
        
        validated_data['skill'] = skill
        validated_data['requester'] = requester
        validated_data['provider'] = provider
        validated_data['total_coins'] = validated_data['hours'] * skill.hourly_rate
        validated_data.pop('skill_id', None)
        
        return super().create(validated_data)


class BookingUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            'hours', 'scheduled_time', 'requester_notes', 
            'provider_notes'
        ]
