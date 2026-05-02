import math
from geopy.distance import geodesic
from django.conf import settings


def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371.0
    
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    dlon = lon2_rad - lon1_rad
    dlat = lat2_rad - lat1_rad
    
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    distance = R * c
    return distance


def geopy_distance(lat1, lon1, lat2, lon2):
    try:
        point1 = (lat1, lon1)
        point2 = (lat2, lon2)
        return geodesic(point1, point2).kilometers
    except Exception:
        return haversine_distance(lat1, lon1, lat2, lon2)


def calculate_distance(lat1, lon1, lat2, lon2, method='haversine'):
    if None in [lat1, lon1, lat2, lon2]:
        return None
    
    if method == 'geopy':
        return geopy_distance(lat1, lon1, lat2, lon2)
    
    return haversine_distance(lat1, lon1, lat2, lon2)


def get_bounding_box(lat, lon, radius_km):
    if None in [lat, lon] or radius_km <= 0:
        return None
    
    R = 6371.0
    
    lat_rad = math.radians(lat)
    
    delta_lat = radius_km / R
    delta_lon = radius_km / (R * math.cos(lat_rad))
    
    min_lat = lat - math.degrees(delta_lat)
    max_lat = lat + math.degrees(delta_lat)
    min_lon = lon - math.degrees(delta_lon)
    max_lon = lon + math.degrees(delta_lon)
    
    return {
        'min_lat': min_lat,
        'max_lat': max_lat,
        'min_lon': min_lon,
        'max_lon': max_lon
    }


def filter_by_location(queryset, lat, lon, radius_km=None, location_field=None):
    if None in [lat, lon]:
        return queryset
    
    if radius_km is None:
        radius_km = settings.LOCATION_CONFIG.get('DEFAULT_RADIUS_KM', 10)
    
    max_radius = settings.LOCATION_CONFIG.get('MAX_RADIUS_KM', 100)
    radius_km = min(radius_km, max_radius)
    
    bbox = get_bounding_box(lat, lon, radius_km)
    if not bbox:
        return queryset
    
    if location_field:
        lat_field = f'{location_field}_latitude'
        lon_field = f'{location_field}_longitude'
    else:
        lat_field = 'latitude'
        lon_field = 'longitude'
    
    queryset = queryset.filter(**{
        f'{lat_field}__gte': bbox['min_lat'],
        f'{lat_field}__lte': bbox['max_lat'],
        f'{lon_field}__gte': bbox['min_lon'],
        f'{lon_field}__lte': bbox['max_lon']
    })
    
    return queryset


def add_distance_annotation(queryset, user_lat, user_lon, 
                              lat_field='latitude', lon_field='longitude'):
    from django.db import models
    
    if None in [user_lat, user_lon]:
        return queryset
    
    R = 6371.0
    
    lat_rad = models.Func(
        models.F(lat_field),
        function='RADIANS'
    )
    lon_rad = models.Func(
        models.F(lon_field),
        function='RADIANS'
    )
    
    user_lat_rad = math.radians(user_lat)
    user_lon_rad = math.radians(user_lon)
    
    dlon = models.Func(
        models.Value(user_lon_rad) - lon_rad,
        function='COS'
    )
    
    dlat = models.Func(
        (models.Value(user_lat_rad) - lat_rad) / 2,
        function='SIN'
    )
    
    cos_lat = models.Func(lat_rad, function='COS')
    cos_user_lat = math.cos(user_lat_rad)
    
    a = dlat * dlat + cos_lat * cos_user_lat * dlon * dlon
    
    c = models.Func(
        models.Func(a, function='SQRT'),
        models.Func(1 - a, function='SQRT'),
        function='ATAN2'
    )
    
    distance = models.ExpressionWrapper(
        c * R,
        output_field=models.FloatField()
    )
    
    return queryset.annotate(distance=distance)


def sort_by_distance(queryset, user_lat, user_lon, ascending=True):
    from django.db import models
    
    queryset = add_distance_annotation(queryset, user_lat, user_lon)
    
    if ascending:
        return queryset.order_by('distance')
    else:
        return queryset.order_by('-distance')
