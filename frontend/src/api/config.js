import request from '@/utils/axios'

const configApi = {
  getPublicConfig() {
    return request.get('/config/public/public/')
  },
  
  getInitialBalance() {
    return request.get('/config/public/initial_balance/')
  },
  
  getDefaultRadius() {
    return request.get('/config/public/default_radius/')
  },
  
  getAppConfigs(category) {
    const params = category ? { category } : {}
    return request.get('/config/app/', { params })
  },
  
  getRecommendationConfigs() {
    return request.get('/config/recommendation/all_configs/')
  },
  
  checkFeatureFlag(key) {
    return request.get('/config/feature-flags/check/', { params: { key } })
  }
}

export default configApi
