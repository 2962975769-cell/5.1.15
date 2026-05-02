import request from '@/utils/axios'
import qs from 'qs'
import { getDefaultSimilarSkillsLimit } from '@/config'

const skillsApi = {
  getCategories() {
    return request.get('/skills/categories/')
  },
  
  getSkills(params) {
    return request.get('/skills/', {
      params,
      paramsSerializer: params => qs.stringify(params, { arrayFormat: 'repeat' })
    })
  },
  
  getSkillById(id) {
    return request.get(`/skills/${id}/`)
  },
  
  createSkill(skillData) {
    return request.post('/skills/', skillData)
  },
  
  updateSkill(id, skillData) {
    return request.put(`/skills/${id}/`, skillData)
  },
  
  partialUpdateSkill(id, skillData) {
    return request.patch(`/skills/${id}/`, skillData)
  },
  
  deleteSkill(id) {
    return request.delete(`/skills/${id}/`)
  },
  
  getMySkills(params) {
    return request.get('/skills/my_skills/', { params })
  },
  
  pauseSkill(id) {
    return request.post(`/skills/${id}/pause/`)
  },
  
  activateSkill(id) {
    return request.post(`/skills/${id}/activate/`)
  },
  
  getSimilarSkills(skillId, limit = null) {
    const actualLimit = limit !== null ? limit : getDefaultSimilarSkillsLimit()
    return request.get('/skills/', {
      params: {
        id: skillId,
        limit: actualLimit
      }
    })
  }
}

export default skillsApi
