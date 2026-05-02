import request from '@/utils/axios'

const chatApi = {
  getRooms(params) {
    return request.get('/chat/rooms/', { params })
  },
  
  getRoomById(id) {
    return request.get(`/chat/rooms/${id}/`)
  },
  
  createRoom(roomData) {
    return request.post('/chat/rooms/', roomData)
  },
  
  getOrCreateRoom(userIds, bookingId = null) {
    const data = { user_ids: userIds }
    if (bookingId) {
      data.booking_id = bookingId
    }
    return request.post('/chat/rooms/get_or_create/', data)
  },
  
  getMessages(roomId, params) {
    return request.get(`/chat/rooms/${roomId}/messages/`, { params })
  },
  
  createMessage(messageData) {
    return request.post('/chat/messages/', messageData)
  },
  
  markRoomRead(roomId) {
    return request.post(`/chat/rooms/${roomId}/mark_read/`)
  },
  
  getUnreadMessages() {
    return request.get('/chat/messages/unread/')
  },
  
  markMultipleRead(messageIds) {
    return request.post('/chat/messages/mark_multiple_read/', { message_ids: messageIds })
  }
}

export default chatApi
