from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from django.conf import settings
from .services import (
    calculate_distance,
    get_bounding_box,
    filter_by_location,
    sort_by_distance,
    add_distance_annotation
)
from .serializers import (
    LocationSerializer,
    LocationSearchSerializer,
    DistanceResultSerializer,
    SkillWithDistanceSerializer,
    UserWithDistanceSerializer,
    BoundingBoxSerializer
)
from skills.models import Skill, SkillCategory
from django.contrib.auth import get_user_model

User = get_user_model()


class LocationViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    
    @action(detail=False, methods=['post'])
    def calculate_distance(self, request):
        from_loc = request.data.get('from')
        to_loc = request.data.get('to')
        
        if not from_loc or not to_loc:
            return Response(
                {'error': 'Both from and to locations are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer_from = LocationSerializer(data=from_loc)
        serializer_to = LocationSerializer(data=to_loc)
        
        if not serializer_from.is_valid() or not serializer_to.is_valid():
            errors = {}
            if not serializer_from.is_valid():
                errors['from'] = serializer_from.errors
            if not serializer_to.is_valid():
                errors['to'] = serializer_to.errors
            return Response(errors, status=status.HTTP_400_BAD_REQUEST)
        
        lat1 = serializer_from.validated_data['latitude']
        lon1 = serializer_from.validated_data['longitude']
        lat2 = serializer_to.validated_data['latitude']
        lon2 = serializer_to.validated_data['longitude']
        
        distance = calculate_distance(lat1, lon1, lat2, lon2, method='geopy')
        
        if distance is None:
            return Response(
                {'error': 'Failed to calculate distance'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        result = {
            'distance_km': distance,
            'distance_m': distance * 1000,
            'from_location': serializer_from.validated_data,
            'to_location': serializer_to.validated_data
        }
        
        return Response(result)
    
    @action(detail=False, methods=['post'])
    def get_bounding_box(self, request):
        latitude = request.data.get('latitude')
        longitude = request.data.get('longitude')
        radius_km = request.data.get('radius_km', settings.LOCATION_CONFIG.get('DEFAULT_RADIUS_KM', 10))
        
        if None in [latitude, longitude]:
            return Response(
                {'error': 'latitude and longitude are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        bbox = get_bounding_box(latitude, longitude, radius_km)
        
        if not bbox:
            return Response(
                {'error': 'Failed to calculate bounding box'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        result = {
            **bbox,
            'center_lat': latitude,
            'center_lon': longitude,
            'radius_km': radius_km
        }
        
        serializer = BoundingBoxSerializer(result)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def search_skills(self, request):
        serializer = LocationSearchSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        data = serializer.validated_data
        
        latitude = data['latitude']
        longitude = data['longitude']
        radius_km = data.get('radius_km', settings.LOCATION_CONFIG.get('DEFAULT_RADIUS_KM', 10))
        keyword = data.get('keyword', '')
        category_id = data.get('category_id')
        skill_type = data.get('skill_type')
        min_rating = data.get('min_rating', 0)
        
        skills = Skill.objects.filter(status='active')
        
        skills = filter_by_location(skills, latitude, longitude, radius_km)
        
        if keyword:
            skills = skills.filter(
                Q(title__icontains=keyword) |
                Q(description__icontains=keyword) |
                Q(tags__icontains=keyword)
            )
        
        if category_id:
            try:
                category = SkillCategory.objects.get(id=category_id)
                subcategories = category.subcategories.values_list('id', flat=True)
                skills = skills.filter(
                    Q(category=category) | Q(category_id__in=subcategories)
                )
            except SkillCategory.DoesNotExist:
                pass
        
        if skill_type:
            skills = skills.filter(type=skill_type)
        
        if min_rating > 0:
            skills = skills.filter(average_rating__gte=min_rating)
        
        skills = sort_by_distance(skills, latitude, longitude, ascending=True)
        
        page = self.paginate_queryset(skills) if hasattr(self, 'paginate_queryset') else None
        
        if page is not None:
            serializer_skills = SkillWithDistanceSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer_skills.data)
        
        serializer_skills = SkillWithDistanceSerializer(skills, many=True, context={'request': request})
        return Response(serializer_skills.data)
    
    @action(detail=False, methods=['post'])
    def search_users(self, request):
        latitude = request.data.get('latitude')
        longitude = request.data.get('longitude')
        radius_km = request.data.get('radius_km', settings.LOCATION_CONFIG.get('DEFAULT_RADIUS_KM', 10))
        keyword = request.data.get('keyword', '')
        min_rating = request.data.get('min_rating', 0)
        
        if None in [latitude, longitude]:
            return Response(
                {'error': 'latitude and longitude are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        users = User.objects.filter(is_active=True)
        
        users = users.exclude(latitude__isnull=True).exclude(longitude__isnull=True)
        
        users = filter_by_location(users, latitude, longitude, radius_km)
        
        if keyword:
            users = users.filter(
                Q(username__icontains=keyword) |
                Q(first_name__icontains=keyword) |
                Q(last_name__icontains=keyword) |
                Q(bio__icontains=keyword)
            )
        
        if min_rating > 0:
            users = users.filter(credit_score__gte=min_rating)
        
        users = sort_by_distance(users, latitude, longitude, ascending=True)
        
        page = self.paginate_queryset(users) if hasattr(self, 'paginate_queryset') else None
        
        if page is not None:
            serializer_users = UserWithDistanceSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer_users.data)
        
        serializer_users = UserWithDistanceSerializer(users, many=True, context={'request': request})
        return Response(serializer_users.data)
    
    @action(detail=False, methods=['post'])
    def update_my_location(self, request):
        serializer = LocationSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        user = request.user
        user.latitude = serializer.validated_data['latitude']
        user.longitude = serializer.validated_data['longitude']
        
        if 'location_name' in serializer.validated_data:
            user.location_name = serializer.validated_data['location_name']
        
        user.save()
        
        return Response({
            'success': True,
            'latitude': user.latitude,
            'longitude': user.longitude,
            'location_name': user.location_name
        })
    
    @action(detail=False, methods=['get'])
    def my_location(self, request):
        user = request.user
        
        return Response({
            'latitude': user.latitude,
            'longitude': user.longitude,
            'location_name': user.location_name
        })
    
    @action(detail=False, methods=['post'])
    def nearby_skills(self, request):
        user = request.user
        
        if None in [user.latitude, user.longitude]:
            return Response(
                {'error': 'User location not set. Please update your location first.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        request.data['latitude'] = user.latitude
        request.data['longitude'] = user.longitude
        
        return self.search_skills(request)
    
    @action(detail=False, methods=['post'])
    def nearby_users(self, request):
        user = request.user
        
        if None in [user.latitude, user.longitude]:
            return Response(
                {'error': 'User location not set. Please update your location first.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        request.data['latitude'] = user.latitude
        request.data['longitude'] = user.longitude
        
        return self.search_users(request)
