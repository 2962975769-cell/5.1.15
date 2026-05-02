import authApi from '@/api/auth'

const state = {
  user: null,
  accessToken: localStorage.getItem('access_token') || null,
  refreshToken: localStorage.getItem('refresh_token') || null
}

const getters = {
  currentUser: state => state.user,
  isAuthenticated: state => !!state.accessToken,
  accessToken: state => state.accessToken,
  refreshToken: state => state.refreshToken
}

const mutations = {
  SET_USER(state, user) {
    state.user = user
  },
  SET_ACCESS_TOKEN(state, token) {
    state.accessToken = token
    if (token) {
      localStorage.setItem('access_token', token)
    } else {
      localStorage.removeItem('access_token')
    }
  },
  SET_REFRESH_TOKEN(state, token) {
    state.refreshToken = token
    if (token) {
      localStorage.setItem('refresh_token', token)
    } else {
      localStorage.removeItem('refresh_token')
    }
  },
  CLEAR_AUTH(state) {
    state.user = null
    state.accessToken = null
    state.refreshToken = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }
}

const actions = {
  async login({ commit, dispatch }, credentials) {
    try {
      dispatch('showLoading')
      const response = await authApi.login(credentials)
      const { access, refresh, user } = response.data
      
      commit('SET_ACCESS_TOKEN', access)
      commit('SET_REFRESH_TOKEN', refresh)
      
      if (user) {
        commit('SET_USER', user)
      } else {
        await dispatch('fetchCurrentUser')
      }
      
      dispatch('showSuccess', '登录成功')
      return response.data
    } catch (error) {
      dispatch('showError', error.response?.data?.detail || '登录失败')
      throw error
    } finally {
      dispatch('hideLoading')
    }
  },
  
  async register({ commit, dispatch }, userData) {
    try {
      dispatch('showLoading')
      const response = await authApi.register(userData)
      const { access, refresh, user } = response.data
      
      commit('SET_ACCESS_TOKEN', access)
      commit('SET_REFRESH_TOKEN', refresh)
      commit('SET_USER', user)
      
      dispatch('showSuccess', '注册成功')
      return response.data
    } catch (error) {
      const errors = error.response?.data
      if (errors) {
        const errorMessages = Object.entries(errors)
          .map(([key, value]) => `${key}: ${value}`)
          .join('\n')
        dispatch('showError', errorMessages || '注册失败')
      } else {
        dispatch('showError', '注册失败')
      }
      throw error
    } finally {
      dispatch('hideLoading')
    }
  },
  
  async logout({ commit, dispatch }) {
    try {
      await authApi.logout()
    } catch (error) {
      console.error('Logout error:', error)
    } finally {
      commit('CLEAR_AUTH')
      commit('chat/CLEAR_CHAT', null, { root: true })
      dispatch('showSuccess', '已退出登录')
    }
  },
  
  async fetchCurrentUser({ commit, dispatch, getters }) {
    if (!getters.accessToken) {
      return null
    }
    
    try {
      const response = await authApi.getCurrentUser()
      commit('SET_USER', response.data)
      return response.data
    } catch (error) {
      if (error.response?.status === 401) {
        try {
          const refreshed = await dispatch('refreshToken')
          if (refreshed) {
            const response = await authApi.getCurrentUser()
            commit('SET_USER', response.data)
            return response.data
          }
        } catch (refreshError) {
          commit('CLEAR_AUTH')
        }
      }
      throw error
    }
  },
  
  async refreshToken({ commit, dispatch, getters }) {
    if (!getters.refreshToken) {
      commit('CLEAR_AUTH')
      return false
    }
    
    try {
      const response = await authApi.refreshToken(getters.refreshToken)
      const { access } = response.data
      commit('SET_ACCESS_TOKEN', access)
      return true
    } catch (error) {
      commit('CLEAR_AUTH')
      return false
    }
  },
  
  async updateProfile({ commit, dispatch }, userData) {
    try {
      dispatch('showLoading')
      const response = await authApi.updateProfile(userData)
      commit('SET_USER', response.data)
      dispatch('showSuccess', '资料更新成功')
      return response.data
    } catch (error) {
      dispatch('showError', error.response?.data?.detail || '更新失败')
      throw error
    } finally {
      dispatch('hideLoading')
    }
  },
  
  async changePassword({ dispatch }, passwordData) {
    try {
      dispatch('showLoading')
      await authApi.changePassword(passwordData)
      dispatch('showSuccess', '密码修改成功')
    } catch (error) {
      dispatch('showError', error.response?.data?.detail || '密码修改失败')
      throw error
    } finally {
      dispatch('hideLoading')
    }
  }
}

export default {
  namespaced: true,
  state,
  getters,
  mutations,
  actions
}
