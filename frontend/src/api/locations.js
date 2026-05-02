import request from '@/utils/axios'
import { getDefaultRadius } from '@/config'

const locationsApi = {
  calculateDistance(from, to) {
    return request.post('/locations/calculate_distance/', { from, to })
  },
  
  getBoundingBox(latitude, longitude, radius_km = null) {
    const actualRadius = radius_km !== null ? radius_km : getDefaultRadius()
    return request.post('/locations/get_bounding_box/', {
      latitude,
      longitude,
      radius_km: actualRadius
    })
  },
  
  searchSkills(searchData) {
    return request.post('/locations/search_skills/', searchData)
  },
  
  searchUsers(searchData) {
    return request.post('/locations/search_users/', searchData)
  },
  
  updateMyLocation(locationData) {
    return request.post('/locations/update_my_location/', locationData)
  },
  
  getMyLocation() {
    return request.get('/locations/my_location/')
  },
  
  getNearbySkills() {
    return request.post('/locations/nearby_skills/')
  },
  
  getNearbyUsers() {
    return request.post('/locations/nearby_users/')
  },
  
  getCurrentPosition() {
    return new Promise((resolve, reject) => {
      if (!navigator.geolocation) {
        reject(new Error('浏览器不支持地理位置服务'))
        return
      }
      
      navigator.geolocation.getCurrentPosition(
        position => {
          resolve({
            latitude: position.coords.latitude,
            longitude: position.coords.longitude,
            accuracy: position.coords.accuracy
          })
        },
        error => {
          let errorMessage = '获取位置失败'
          switch (error.code) {
            case error.PERMISSION_DENIED:
              errorMessage = '用户拒绝了地理位置请求'
              break
            case error.POSITION_UNAVAILABLE:
              errorMessage = '位置信息不可用'
              break
            case error.TIMEOUT:
              errorMessage = '获取位置超时'
              break
          }
          reject(new Error(errorMessage))
        },
        {
          enableHighAccuracy: true,
          timeout: 10000,
          maximumAge: 0
        }
      )
    })
  }
}

export default locationsApi
