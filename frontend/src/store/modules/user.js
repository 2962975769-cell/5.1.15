const state = {
  profile: null,
  skillTags: [],
  location: null
}

const getters = {
  profile: state => state.profile,
  skillTags: state => state.skillTags,
  location: state => state.location
}

const mutations = {
  SET_PROFILE(state, profile) {
    state.profile = profile
  },
  SET_SKILL_TAGS(state, tags) {
    state.skillTags = tags
  },
  SET_LOCATION(state, location) {
    state.location = location
  },
  CLEAR_USER(state) {
    state.profile = null
    state.skillTags = []
    state.location = null
  }
}

const actions = {
  setProfile({ commit }, profile) {
    commit('SET_PROFILE', profile)
  },
  
  setSkillTags({ commit }, tags) {
    commit('SET_SKILL_TAGS', tags)
  },
  
  setLocation({ commit }, location) {
    commit('SET_LOCATION', location)
  },
  
  clearUser({ commit }) {
    commit('CLEAR_USER')
  }
}

export default {
  namespaced: true,
  state,
  getters,
  mutations,
  actions
}
