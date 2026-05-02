import request from '@/utils/axios'

const reviewsApi = {
  getReviews(params) {
    return request.get('/reviews/', { params })
  },
  
  getReviewById(id) {
    return request.get(`/reviews/${id}/`)
  },
  
  createReview(reviewData) {
    return request.post('/reviews/', reviewData)
  },
  
  updateReview(id, reviewData) {
    return request.put(`/reviews/${id}/`, reviewData)
  },
  
  partialUpdateReview(id, reviewData) {
    return request.patch(`/reviews/${id}/`, reviewData)
  },
  
  deleteReview(id) {
    return request.delete(`/reviews/${id}/`)
  },
  
  getMyReviews(params) {
    return request.get('/reviews/my_reviews/', { params })
  },
  
  getAboutMe(params) {
    return request.get('/reviews/about_me/', { params })
  },
  
  markHelpful(id) {
    return request.post(`/reviews/${id}/mark_helpful/`)
  },
  
  unmarkHelpful(id) {
    return request.post(`/reviews/${id}/unmark_helpful/`)
  },
  
  getPendingReviews() {
    return request.get('/reviews/pending/')
  },
  
  createReply(reviewId, replyData) {
    return request.post(`/reviews/${reviewId}/replies/reply/`, replyData)
  }
}

export default reviewsApi
