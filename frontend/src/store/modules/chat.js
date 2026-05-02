const state = {
  rooms: [],
  currentRoom: null,
  messages: [],
  unreadCount: 0,
  connected: false,
  wsInstance: null
}

const getters = {
  rooms: state => state.rooms,
  currentRoom: state => state.currentRoom,
  messages: state => state.messages,
  unreadCount: state => state.unreadCount,
  isConnected: state => state.connected
}

const mutations = {
  SET_ROOMS(state, rooms) {
    state.rooms = rooms
  },
  
  ADD_ROOM(state, room) {
    const exists = state.rooms.find(r => r.id === room.id)
    if (!exists) {
      state.rooms.unshift(room)
    } else {
      Object.assign(exists, room)
    }
  },
  
  SET_CURRENT_ROOM(state, room) {
    state.currentRoom = room
  },
  
  SET_MESSAGES(state, messages) {
    state.messages = messages
  },
  
  ADD_MESSAGE(state, message) {
    const exists = state.messages.find(m => m.id === message.id)
    if (!exists) {
      state.messages.push(message)
    }
  },
  
  SET_UNREAD_COUNT(state, count) {
    state.unreadCount = count
  },
  
  INCREMENT_UNREAD_COUNT(state) {
    state.unreadCount++
  },
  
  DECREMENT_UNREAD_COUNT(state, count) {
    state.unreadCount = Math.max(0, state.unreadCount - count)
  },
  
  SET_CONNECTED(state, connected) {
    state.connected = connected
  },
  
  SET_WS_INSTANCE(state, ws) {
    state.wsInstance = ws
  },
  
  CLEAR_CHAT(state) {
    state.rooms = []
    state.currentRoom = null
    state.messages = []
    state.unreadCount = 0
    state.connected = false
    if (state.wsInstance) {
      state.wsInstance.close()
    }
    state.wsInstance = null
  },
  
  MARK_MESSAGES_READ(state, messageIds) {
    state.messages.forEach(msg => {
      if (messageIds.includes(msg.id)) {
        msg.is_read = true
      }
    })
  },
  
  UPDATE_ROOM_TIMESTAMP(state, { roomId, timestamp }) {
    const room = state.rooms.find(r => r.id === roomId)
    if (room) {
      room.updated_at = timestamp
      state.rooms.sort((a, b) => new Date(b.updated_at) - new Date(a.updated_at))
    }
  }
}

const actions = {
  setRooms({ commit }, rooms) {
    commit('SET_ROOMS', rooms)
  },
  
  addRoom({ commit }, room) {
    commit('ADD_ROOM', room)
  },
  
  setCurrentRoom({ commit }, room) {
    commit('SET_CURRENT_ROOM', room)
  },
  
  setMessages({ commit }, messages) {
    commit('SET_MESSAGES', messages)
  },
  
  addMessage({ commit, state }, message) {
    commit('ADD_MESSAGE', message)
    
    if (state.currentRoom?.id !== message.room_id) {
      commit('INCREMENT_UNREAD_COUNT')
    }
  },
  
  setUnreadCount({ commit }, count) {
    commit('SET_UNREAD_COUNT', count)
  },
  
  decrementUnreadCount({ commit }, count) {
    commit('DECREMENT_UNREAD_COUNT', count)
  },
  
  setConnected({ commit }, connected) {
    commit('SET_CONNECTED', connected)
  },
  
  setWsInstance({ commit }, ws) {
    commit('SET_WS_INSTANCE', ws)
  },
  
  clearChat({ commit }) {
    commit('CLEAR_CHAT')
  },
  
  markMessagesRead({ commit }, messageIds) {
    commit('MARK_MESSAGES_READ', messageIds)
  },
  
  updateRoomTimestamp({ commit }, { roomId, timestamp }) {
    commit('UPDATE_ROOM_TIMESTAMP', { roomId, timestamp })
  }
}

export default {
  namespaced: true,
  state,
  getters,
  mutations,
  actions
}
