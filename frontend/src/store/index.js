import Vue from 'vue'
import Vuex from 'vuex'
import auth from './modules/auth'
import user from './modules/user'
import chat from './modules/chat'
import config from './modules/config'

Vue.use(Vuex)

export default new Vuex.Store({
  state: {
    loading: false,
    snackbar: {
      show: false,
      message: '',
      type: 'info'
    }
  },
  getters: {
    isLoading: state => state.loading,
    snackbar: state => state.snackbar
  },
  mutations: {
    SET_LOADING(state, status) {
      state.loading = status
    },
    SET_SNACKBAR(state, { show, message, type }) {
      state.snackbar = {
        show,
        message,
        type: type || 'info'
      }
    },
    HIDE_SNACKBAR(state) {
      state.snackbar.show = false
    }
  },
  actions: {
    showLoading({ commit }) {
      commit('SET_LOADING', true)
    },
    hideLoading({ commit }) {
      commit('SET_LOADING', false)
    },
    showSuccess({ commit }, message) {
      commit('SET_SNACKBAR', {
        show: true,
        message,
        type: 'success'
      })
      setTimeout(() => {
        commit('HIDE_SNACKBAR')
      }, 3000)
    },
    showError({ commit }, message) {
      commit('SET_SNACKBAR', {
        show: true,
        message,
        type: 'error'
      })
      setTimeout(() => {
        commit('HIDE_SNACKBAR')
      }, 3000)
    },
    showWarning({ commit }, message) {
      commit('SET_SNACKBAR', {
        show: true,
        message,
        type: 'warning'
      })
      setTimeout(() => {
        commit('HIDE_SNACKBAR')
      }, 3000)
    },
    showInfo({ commit }, message) {
      commit('SET_SNACKBAR', {
        show: true,
        message,
        type: 'info'
      })
      setTimeout(() => {
        commit('HIDE_SNACKBAR')
      }, 3000)
    }
  },
  modules: {
    auth,
    user,
    chat,
    config
  }
})
