import axios from 'axios'
import store from '@/store'
import router from '@/router'

const service = axios.create({
  baseURL: process.env.VUE_APP_API_BASE_URL || '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

service.interceptors.request.use(
  config => {
    const token = store.getters['auth/accessToken']
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    
    store.commit('SET_LOADING', true)
    
    return config
  },
  error => {
    store.commit('SET_LOADING', false)
    return Promise.reject(error)
  }
)

service.interceptors.response.use(
  response => {
    store.commit('SET_LOADING', false)
    return response
  },
  async error => {
    store.commit('SET_LOADING', false)
    
    const originalRequest = error.config
    
    if (error.response) {
      if (error.response.status === 401 && !originalRequest._retry) {
        originalRequest._retry = true
        
        try {
          const refreshToken = store.getters['auth/refreshToken']
          if (refreshToken) {
            const response = await axios.post('/api/token/refresh/', {
              refresh: refreshToken
            })
            const { access } = response.data
            store.commit('auth/SET_ACCESS_TOKEN', access)
            
            originalRequest.headers.Authorization = `Bearer ${access}`
            return service(originalRequest)
          }
        } catch (refreshError) {
          store.commit('auth/CLEAR_AUTH')
          if (router.currentRoute.meta.requiresAuth) {
            router.push({
              name: 'Login',
              query: { redirect: router.currentRoute.fullPath }
            })
          }
          return Promise.reject(refreshError)
        }
        
        store.commit('auth/CLEAR_AUTH')
        if (router.currentRoute.meta.requiresAuth) {
          router.push({
            name: 'Login',
            query: { redirect: router.currentRoute.fullPath }
          })
        }
      }
      
      if (error.response.status === 403) {
        store.dispatch('showError', '权限不足')
      } else if (error.response.status === 404) {
        store.dispatch('showError', '资源不存在')
      } else if (error.response.status === 500) {
        store.dispatch('showError', '服务器错误')
      }
    } else if (error.code === 'ECONNABORTED') {
      store.dispatch('showError', '请求超时')
    } else {
      store.dispatch('showError', '网络错误')
    }
    
    return Promise.reject(error)
  }
)

export default service
