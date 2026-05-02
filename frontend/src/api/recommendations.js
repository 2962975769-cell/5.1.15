import request from '@/utils/axios'
import { getDefaultSimilarSkillsLimit } from '@/config'

const recommendationsApi = {
  getRecommendations(params) {
    return request.get('/recommendations/for_me/', { params })
  },
  
  getPopular(params) {
    return request.get('/recommendations/popular/', { params })
  },
  
  getSimilarSkills(skillId, limit = null) {
    const actualLimit = limit !== null ? limit : getDefaultSimilarSkillsLimit()
    return request.get('/recommendations/similar_skills/', {
      params: { skill_id: skillId, limit: actualLimit }
    })
  },
  
  getMyInterests() {
    return request.get('/recommendations/my_interests/')
  },
  
  recordBehavior(behaviorData) {
    return request.post('/recommendations/record_behavior/', behaviorData)
  },
  
  markClicked(data) {
    return request.post('/recommendations/mark_clicked/', data)
  },
  
  getFavorites(params) {
    return request.get('/recommendations/favorites/', { params })
  },
  
  createFavorite(skillId) {
    return request.post('/recommendations/favorites/', { skill: skillId })
  },
  
  toggleFavorite(skillId) {
    return request.post('/recommendations/favorites/toggle/', { skill_id: skillId })
  },
  
  checkFavorite(skillId) {
    return request.get('/recommendations/favorites/check/', {
      params: { skill_id: skillId }
    })
  },
  
  deleteFavorite(id) {
    return request.delete(`/recommendations/favorites/${id}/`)
  }
}

export default recommendationsApi
