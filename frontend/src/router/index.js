import Vue from 'vue'
import VueRouter from 'vue-router'
import store from '@/store'

Vue.use(VueRouter)

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('@/views/Home.vue'),
    meta: { title: '首页', requiresAuth: false }
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/auth/Login.vue'),
    meta: { title: '登录', layout: 'auth', requiresAuth: false }
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/auth/Register.vue'),
    meta: { title: '注册', layout: 'auth', requiresAuth: false }
  },
  {
    path: '/skills',
    name: 'Skills',
    component: () => import('@/views/skills/SkillList.vue'),
    meta: { title: '技能市场', requiresAuth: false }
  },
  {
    path: '/skills/create',
    name: 'SkillCreate',
    component: () => import('@/views/skills/SkillCreate.vue'),
    meta: { title: '发布技能', requiresAuth: true }
  },
  {
    path: '/skills/:id',
    name: 'SkillDetail',
    component: () => import('@/views/skills/SkillDetail.vue'),
    meta: { title: '技能详情', requiresAuth: false }
  },
  {
    path: '/skills/edit/:id',
    name: 'SkillEdit',
    component: () => import('@/views/skills/SkillEdit.vue'),
    meta: { title: '编辑技能', requiresAuth: true }
  },
  {
    path: '/my-skills',
    name: 'MySkills',
    component: () => import('@/views/skills/MySkills.vue'),
    meta: { title: '我的技能', requiresAuth: true }
  },
  {
    path: '/bookings',
    name: 'Bookings',
    component: () => import('@/views/bookings/BookingList.vue'),
    meta: { title: '我的预约', requiresAuth: true }
  },
  {
    path: '/bookings/:id',
    name: 'BookingDetail',
    component: () => import('@/views/bookings/BookingDetail.vue'),
    meta: { title: '预约详情', requiresAuth: true }
  },
  {
    path: '/time-currency',
    name: 'TimeCurrency',
    component: () => import('@/views/time-currency/Wallet.vue'),
    meta: { title: '时间钱包', requiresAuth: true }
  },
  {
    path: '/time-currency/transactions',
    name: 'Transactions',
    component: () => import('@/views/time-currency/TransactionList.vue'),
    meta: { title: '交易记录', requiresAuth: true }
  },
  {
    path: '/time-currency/transfer',
    name: 'Transfer',
    component: () => import('@/views/time-currency/Transfer.vue'),
    meta: { title: '转账', requiresAuth: true }
  },
  {
    path: '/chat',
    name: 'ChatList',
    component: () => import('@/views/chat/ChatList.vue'),
    meta: { title: '消息', requiresAuth: true }
  },
  {
    path: '/chat/:roomId',
    name: 'ChatRoom',
    component: () => import('@/views/chat/ChatRoom.vue'),
    meta: { title: '聊天', requiresAuth: true }
  },
  {
    path: '/recommendations',
    name: 'Recommendations',
    component: () => import('@/views/recommendations/Recommendations.vue'),
    meta: { title: '推荐', requiresAuth: true }
  },
  {
    path: '/favorites',
    name: 'Favorites',
    component: () => import('@/views/favorites/Favorites.vue'),
    meta: { title: '收藏', requiresAuth: true }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/profile/Profile.vue'),
    meta: { title: '个人中心', requiresAuth: true }
  },
  {
    path: '/profile/edit',
    name: 'ProfileEdit',
    component: () => import('@/views/profile/ProfileEdit.vue'),
    meta: { title: '编辑资料', requiresAuth: true }
  },
  {
    path: '/profile/reviews',
    name: 'MyReviews',
    component: () => import('@/views/profile/MyReviews.vue'),
    meta: { title: '我的评价', requiresAuth: true }
  },
  {
    path: '/users/:id',
    name: 'UserProfile',
    component: () => import('@/views/users/UserProfile.vue'),
    meta: { title: '用户资料', requiresAuth: false }
  },
  {
    path: '/search',
    name: 'Search',
    component: () => import('@/views/search/Search.vue'),
    meta: { title: '搜索', requiresAuth: false }
  },
  {
    path: '/about',
    name: 'About',
    component: () => import('@/views/About.vue'),
    meta: { title: '关于我们', requiresAuth: false }
  },
  {
    path: '/404',
    name: 'NotFound',
    component: () => import('@/views/NotFound.vue'),
    meta: { title: '页面不存在', requiresAuth: false }
  },
  {
    path: '*',
    redirect: '/404'
  }
]

const router = new VueRouter({
  mode: 'history',
  base: process.env.BASE_URL,
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) {
      return savedPosition
    } else {
      return { x: 0, y: 0 }
    }
  }
})

router.beforeEach((to, from, next) => {
  document.title = to.meta.title ? `${to.meta.title} - 邻里技能圈` : '邻里技能圈'
  
  const requiresAuth = to.meta.requiresAuth
  const isAuthenticated = store.getters['auth/isAuthenticated']
  
  if (requiresAuth && !isAuthenticated) {
    next({
      name: 'Login',
      query: { redirect: to.fullPath }
    })
  } else {
    next()
  }
})

export default router
