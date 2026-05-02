import Vue from 'vue'
import App from './App.vue'
import router from './router'
import store from './store'
import ElementUI from 'element-ui'
import 'element-ui/lib/theme-chalk/index.css'
import './styles/main.scss'
import dayjs from 'dayjs'
import 'dayjs/locale/zh-cn'
import { DEFAULT_CONFIG } from './config'

dayjs.locale('zh-cn')

Vue.prototype.$dayjs = dayjs

Vue.use(ElementUI, { size: 'medium', zIndex: 3000 })

Vue.config.productionTip = false

window.APP_CONFIG = DEFAULT_CONFIG

async function initApp() {
  try {
    await store.dispatch('config/loadConfig')
  } catch (error) {
    console.warn('Failed to load initial config:', error)
  }
  
  new Vue({
    router,
    store,
    render: h => h(App)
  }).$mount('#app')
}

initApp()
