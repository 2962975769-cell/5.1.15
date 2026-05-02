import request from '@/utils/axios'

const timeCurrencyApi = {
  getMyAccount() {
    return request.get('/time-currency/accounts/my_account/')
  },
  
  getBalance() {
    return request.get('/time-currency/accounts/balance/')
  },
  
  getTransactions(params) {
    return request.get('/time-currency/transactions/', { params })
  },
  
  getTransactionById(id) {
    return request.get(`/time-currency/transactions/${id}/`)
  },
  
  getTransactionTypes() {
    return request.get('/time-currency/transactions/types/')
  },
  
  transfer(transferData) {
    return request.post('/time-currency/transactions/transfer/', transferData)
  },
  
  getStats() {
    return request.get('/time-currency/transactions/stats/')
  }
}

export default timeCurrencyApi
