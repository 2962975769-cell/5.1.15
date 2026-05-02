import configApi from '@/api/config'
import { DEFAULT_CONFIG } from '@/config'

const state = {
  config: null,
  loading: false,
  loaded: false
}

const getters = {
  config: state => state.config || DEFAULT_CONFIG,
  loaded: state => state.loaded,
  loading: state => state.loading,
  
  initialBalance: (state, getters) => {
    return getters.config?.time_currency?.initial_balance || DEFAULT_CONFIG.time_currency.initial_balance
  },
  
  dailyLimit: (state, getters) => {
    return getters.config?.time_currency?.daily_limit || DEFAULT_CONFIG.time_currency.daily_limit
  },
  
  defaultRadius: (state, getters) => {
    return getters.config?.location?.default_radius_km || DEFAULT_CONFIG.location.default_radius_km
  },
  
  defaultRecommendationCount: (state, getters) => {
    return getters.config?.recommendation?.default_count || DEFAULT_CONFIG.recommendation.default_count
  },
  
  popularSkillsCount: (state, getters) => {
    return getters.config?.ui?.popular_skills_count || DEFAULT_CONFIG.ui.popular_skills_count
  }
}

const mutations = {
  SET_CONFIG(state, config) {
    state.config = config
    state.loaded = true
    window.APP_CONFIG = config
  },
  
  SET_LOADING(state, loading) {
    state.loading = loading
  },
  
  UPDATE_CONFIG_VALUE(state, { path, value }) {
    const keys = path.split('.')
    let config = { ...state.config }
    let current = config
    
    for (let i = 0; i < keys.length - 1; i++) {
      if (current[keys[i]] === undefined) {
        current[keys[i]] = {}
      }
      current = current[keys[i]]
    }
    
    current[keys[keys.length - 1]] = value
    state.config = config
    window.APP_CONFIG = config
  }
}

const actions = {
  async loadConfig({ commit, state }) {
    if (state.loaded) {
      return state.config
    }
    
    commit('SET_LOADING', true)
    
    try {
      const response = await configApi.getPublicConfig()
      commit('SET_CONFIG', response.data)
      return response.data
    } catch (error) {
      console.warn('Failed to load config from server, using defaults:', error)
      commit('SET_CONFIG', DEFAULT_CONFIG)
      return DEFAULT_CONFIG
    } finally {
      commit('SET_LOADING', false)
    }
  },
  
  async refreshConfig({ commit }) {
    commit('SET_LOADING', true)
    
    try {
      const response = await configApi.getPublicConfig()
      commit('SET_CONFIG', response.data)
      return response.data
    } catch (error) {
      console.warn('Failed to refresh config:', error)
      throw error
    } finally {
      commit('SET_LOADING', false)
    }
  },
  
  clearConfig({ commit }) {
    commit('SET_CONFIG', null)
    window.APP_CONFIG = null
  }
}

export default {
  namespaced: true,
  state,
  getters,
  mutations,
  actions
}
