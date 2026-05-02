import request from '@/utils/axios'

const authApi = {
  login(credentials) {
    return request.post('/token/', credentials)
  },
  
  register(userData) {
    return request.post('/users/register/', userData)
  },
  
  logout() {
    return request.post('/token/blacklist/', {})
  },
  
  getCurrentUser() {
    return request.get('/users/me/')
  },
  
  updateProfile(userData) {
    return request.put('/users/me/', userData)
  },
  
  partialUpdateProfile(userData) {
    return request.patch('/users/me/', userData)
  },
  
  changePassword(passwordData) {
    return request.post('/users/change_password/', passwordData)
  },
  
  verifyToken(token) {
    return request.post('/token/verify/', { token })
  },
  
  refreshToken(refreshToken) {
    return request.post('/token/refresh/', { refresh: refreshToken })
  },
  
  getSkillTags() {
    return request.get('/users/tags/')
  },
  
  createSkillTag(tagData) {
    return request.post('/users/tags/', tagData)
  },
  
  updateSkillTag(tagId, tagData) {
    return request.put(`/users/tags/${tagId}/`, tagData)
  },
  
  deleteSkillTag(tagId) {
    return request.delete(`/users/tags/${tagId}/`)
  }
}

export default authApi
