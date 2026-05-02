import request from '@/utils/axios'

const bookingsApi = {
  getBookings(params) {
    return request.get('/skills/bookings/', { params })
  },
  
  getBookingById(id) {
    return request.get(`/skills/bookings/${id}/`)
  },
  
  createBooking(bookingData) {
    return request.post('/skills/bookings/', bookingData)
  },
  
  updateBooking(id, bookingData) {
    return request.put(`/skills/bookings/${id}/`, bookingData)
  },
  
  partialUpdateBooking(id, bookingData) {
    return request.patch(`/skills/bookings/${id}/`, bookingData)
  },
  
  getMyBookings(params) {
    return request.get('/skills/bookings/my_bookings/', { params })
  },
  
  getAsRequester(params) {
    return request.get('/skills/bookings/as_requester/', { params })
  },
  
  getAsProvider(params) {
    return request.get('/skills/bookings/as_provider/', { params })
  },
  
  confirmBooking(id) {
    return request.post(`/skills/bookings/${id}/confirm/`)
  },
  
  startBooking(id) {
    return request.post(`/skills/bookings/${id}/start/`)
  },
  
  completeBooking(id) {
    return request.post(`/skills/bookings/${id}/complete/`)
  },
  
  cancelBooking(id) {
    return request.post(`/skills/bookings/${id}/cancel/`)
  }
}

export default bookingsApi
