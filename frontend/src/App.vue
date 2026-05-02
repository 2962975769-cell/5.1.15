<template>
  <div id="app">
    <router-view v-if="$route.meta.layout !== 'auth'" />
    <router-view v-else class="auth-layout" />
  </div>
</template>

<script>
export default {
  name: 'App',
  created() {
    this.initializeApp()
  },
  methods: {
    async initializeApp() {
      const token = this.$store.getters['auth/accessToken']
      if (token) {
        try {
          await this.$store.dispatch('auth/fetchCurrentUser')
        } catch (error) {
          console.error('Failed to fetch current user:', error)
          this.$store.dispatch('auth/logout')
        }
      }
    }
  }
}
</script>

<style>
#app {
  font-family: 'PingFang SC', 'Microsoft YaHei', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #333;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.auth-layout {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

* {
  box-sizing: border-box;
}

a {
  text-decoration: none;
  color: inherit;
}

::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}

::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: #c1c1c1;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: #a8a8a8;
}
</style>
