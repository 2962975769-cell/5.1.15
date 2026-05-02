from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Review, ReviewReply, ReviewHelpful

User = get_user_model()


class UserMinimalSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'full_name', 'avatar', 'credit_score']
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class ReviewReplySerializer(serializers.ModelSerializer):
    user = UserMinimalSerializer(read_only=True)
    
    class Meta:
        model = ReviewReply
        fields = ['id', 'user', 'comment', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']


class ReviewSerializer(serializers.ModelSerializer):
    reviewer = UserMinimalSerializer(read_only=True)
    reviewee = UserMinimalSerializer(read_only=True)
    replies = ReviewReplySerializer(many=True, read_only=True)
    is_helpful = serializers.SerializerMethodField()
    
    class Meta:
        model = Review
        fields = [
            'id', 'booking', 'skill', 'reviewer', 'reviewee',
            'rating', 'comment', 'communication_rating', 'punctuality_rating', 'quality_rating',
            'is_anonymous', 'status', 'helpful_count', 'is_helpful',
            'replies', 'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'reviewer', 'reviewee', 'status', 'helpful_count',
            'created_at', 'updated_at'
        ]
    
    def get_is_helpful(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return ReviewHelpful.objects.filter(review=obj, user=request.user).exists()
        return False
    
    def validate(self, data):
        rating_fields = ['rating', 'communication_rating', 'punctuality_rating', 'quality_rating']
        has_any_rating = any(data.get(field) for field in rating_fields)
        if not has_any_rating:
            raise serializers.ValidationError('At least one rating must be provided.')
        return data


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = [
            'booking', 'rating', 'comment',
            'communication_rating', 'punctuality_rating', 'quality_rating',
            'is_anonymous'
        ]
    
    def validate_booking(self, value):
        from skills.models import Booking
        user = self.context['request'].user
        
        try:
            booking = Booking.objects.get(id=value.id)
        except Booking.DoesNotExist:
            raise serializers.ValidationError('Booking not found.')
        
        if booking.status != 'completed':
            raise serializers.ValidationError('Only completed bookings can be reviewed.')
        
        if booking.requester != user and booking.provider != user:
            raise serializers.ValidationError('You are not authorized to review this booking.')
        
        if Review.objects.filter(booking=booking, reviewer=user).exists():
            raise serializers.ValidationError('You have already reviewed this booking.')
        
        return value
    
    def create(self, validated_data):
        booking = validated_data['booking']
        user = self.context['request'].user
        
        if user == booking.requester:
            reviewee = booking.provider
        else:
            reviewee = booking.requester
        
        validated_data['reviewer'] = user
        validated_data['reviewee'] = reviewee
        validated_data['skill'] = booking.skill
        
        return super().create(validated_data)


class ReviewReplyCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewReply
        fields = ['comment']
    
    def validate_review(self, value):
        review = value
        user = self.context['request'].user
        
        if user != review.reviewee:
            raise serializers.ValidationError('Only the reviewee can reply to this review.')
        
        if ReviewReply.objects.filter(review=review, user=user).exists():
            raise serializers.ValidationError('You have already replied to this review.')
        
        return value
