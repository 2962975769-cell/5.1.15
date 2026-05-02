from django.db import transaction
from django.db.models import F, Avg
from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Review, ReviewReply, ReviewHelpful
from .serializers import (
    ReviewSerializer,
    ReviewCreateSerializer,
    ReviewReplySerializer,
    ReviewReplyCreateSerializer
)
from skills.models import Booking


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.select_related(
        'reviewer', 'reviewee', 'skill', 'booking'
    ).prefetch_related('replies', 'replies__user').all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [filters.OrderingFilter, DjangoFilterBackend]
    ordering_fields = ['created_at', 'rating', 'helpful_count']
    filterset_fields = ['skill', 'reviewee', 'reviewer', 'rating', 'status']
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return super().get_permissions()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return ReviewCreateSerializer
        return ReviewSerializer
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    def perform_create(self, serializer):
        with transaction.atomic():
            review = serializer.save()
            
            reviewee = review.reviewee
            total_reviews = reviewee.total_reviews + 1
            avg_rating = (reviewee.credit_score * reviewee.total_reviews + review.rating) / total_reviews
            
            reviewee.credit_score = round(avg_rating, 1)
            reviewee.total_reviews = total_reviews
            reviewee.save()
            
            skill = review.skill
            skill_reviews = skill.review_count + 1
            skill_avg = (skill.average_rating * skill.review_count + review.rating) / skill_reviews
            
            skill.average_rating = round(skill_avg, 1)
            skill.review_count = skill_reviews
            skill.save()
    
    @action(detail=False, methods=['get'])
    def my_reviews(self, request):
        reviews = Review.objects.filter(reviewer=request.user)
        page = self.paginate_queryset(reviews)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(reviews, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def about_me(self, request):
        reviews = Review.objects.filter(reviewee=request.user)
        page = self.paginate_queryset(reviews)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(reviews, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def mark_helpful(self, request, pk=None):
        review = self.get_object()
        user = request.user
        
        if review.reviewer == user:
            return Response(
                {'error': 'You cannot mark your own review as helpful.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        vote, created = ReviewHelpful.objects.get_or_create(review=review, user=user)
        
        if created:
            review.helpful_count = F('helpful_count') + 1
            review.save()
            review.refresh_from_db()
        
        serializer = self.get_serializer(review)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def unmark_helpful(self, request, pk=None):
        review = self.get_object()
        user = request.user
        
        try:
            vote = ReviewHelpful.objects.get(review=review, user=user)
            vote.delete()
            
            review.helpful_count = F('helpful_count') - 1
            review.save()
            review.refresh_from_db()
        except ReviewHelpful.DoesNotExist:
            pass
        
        serializer = self.get_serializer(review)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def pending(self, request):
        user = request.user
        
        completed_bookings = Booking.objects.filter(
            status='completed'
        ).filter(
            models.Q(requester=user) | models.Q(provider=user)
        )
        
        reviewed_booking_ids = Review.objects.filter(
            reviewer=user
        ).values_list('booking_id', flat=True)
        
        pending_bookings = completed_bookings.exclude(id__in=reviewed_booking_ids)
        
        result = []
        for booking in pending_bookings:
            if user == booking.requester:
                reviewee = booking.provider
            else:
                reviewee = booking.requester
            
            result.append({
                'booking_id': booking.id,
                'skill_id': booking.skill.id,
                'skill_title': booking.skill.title,
                'reviewee_id': reviewee.id,
                'reviewee_name': reviewee.get_full_name(),
                'hours': booking.hours,
                'total_coins': booking.total_coins,
                'completed_at': booking.actual_end_time,
            })
        
        return Response(result)


import django.db.models as models


class ReviewReplyViewSet(viewsets.ModelViewSet):
    queryset = ReviewReply.objects.select_related('user', 'review').all()
    serializer_class = ReviewReplySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return ReviewReplyCreateSerializer
        return ReviewReplySerializer
    
    def perform_create(self, serializer):
        review_id = self.kwargs.get('review_pk')
        review = Review.objects.get(id=review_id)
        serializer.save(user=self.request.user, review=review)
    
    @action(detail=True, methods=['post'])
    def reply(self, request, pk=None):
        review = Review.objects.get(id=pk)
        
        if request.user != review.reviewee:
            return Response(
                {'error': 'Only the reviewee can reply to this review.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        if ReviewReply.objects.filter(review=review, user=request.user).exists():
            return Response(
                {'error': 'You have already replied to this review.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = ReviewReplyCreateSerializer(data=request.data)
        if serializer.is_valid():
            reply = serializer.save(user=request.user, review=review)
            return Response(
                ReviewReplySerializer(reply).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
