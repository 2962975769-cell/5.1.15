<template>
  <el-header class="navbar">
    <div class="container flex-between">
      <div class="navbar-left flex-center">
        <router-link to="/" class="logo">
          <span class="logo-icon">
            <i class="el-icon-connection"></i>
          </span>
          <span class="logo-text">邻里技能圈</span>
        </router-link>
        
        <el-menu
          :default-active="activeMenu"
          mode="horizontal"
          background-color="transparent"
          text-color="#333"
          active-text-color="#667eea"
          router
          class="nav-menu"
        >
          <el-menu-item index="/">
            <i class="el-icon-home"></i>
            <span>首页</span>
          </el-menu-item>
          <el-menu-item index="/skills">
            <i class="el-icon-collection-tag"></i>
            <span>技能市场</span>
          </el-menu-item>
          <el-menu-item index="/recommendations">
            <i class="el-icon-star-on"></i>
            <span>推荐</span>
          </el-menu-item>
          <el-menu-item index="/search">
            <i class="el-icon-search"></i>
            <span>搜索</span>
          </el-menu-item>
        </el-menu>
      </div>
      
      <div class="navbar-right flex-center">
        <el-input
          v-if="isAuthenticated"
          class="search-input"
          placeholder="搜索技能..."
          size="small"
          clearable
          @keyup.enter="handleSearch"
          @clear="handleSearch"
          v-model="searchKeyword"
        >
          <i slot="prefix" class="el-input__icon el-icon-search"></i>
        </el-input>
        
        <div class="nav-actions flex-center">
          <template v-if="isAuthenticated">
            <router-link to="/chat" class="nav-icon-btn">
              <i class="el-icon-chat-dot-round"></i>
              <el-badge v-if="unreadCount > 0" :value="unreadCount" :max="99" class="message-badge" />
            </router-link>
            
            <router-link to="/time-currency" class="nav-icon-btn">
              <i class="el-icon-wallet"></i>
              <span class="coin-badge">{{ currentUser?.time_coin_account?.balance || 0 }}</span>
            </router-link>
            
            <el-dropdown @command="handleCommand">
              <div class="user-dropdown flex-center">
                <el-avatar :size="32" :src="currentUser?.avatar">
                  {{ currentUser?.username?.charAt(0)?.toUpperCase() }}
                </el-avatar>
                <span class="username">{{ currentUser?.username }}</span>
                <i class="el-icon-arrow-down"></i>
              </div>
              <el-dropdown-menu slot="dropdown">
                <el-dropdown-item command="profile">
                  <i class="el-icon-user"></i>
                  个人中心
                </el-dropdown-item>
                <el-dropdown-item command="my-skills">
                  <i class="el-icon-collection-tag"></i>
                  我的技能
                </el-dropdown-item>
                <el-dropdown-item command="bookings">
                  <i class="el-icon-document"></i>
                  我的预约
                </el-dropdown-item>
                <el-dropdown-item command="favorites">
                  <i class="el-icon-star-off"></i>
                  我的收藏
                </el-dropdown-item>
                <el-dropdown-item divided command="logout">
                  <i class="el-icon-switch-button"></i>
                  退出登录
                </el-dropdown-item>
              </el-dropdown-menu>
            </el-dropdown>
          </template>
          
          <template v-else>
            <router-link to="/login" class="nav-link">登录</router-link>
            <router-link to="/register" class="nav-link btn-primary">注册</router-link>
          </template>
        </div>
      </div>
    </div>
  </el-header>
</template>

<script>
import { mapGetters } from 'vuex'

export default {
  name: 'NavBar',
  data() {
    return {
      searchKeyword: ''
    }
  },
  computed: {
    ...mapGetters({
      currentUser: 'auth/currentUser',
      isAuthenticated: 'auth/isAuthenticated',
      unreadCount: 'chat/unreadCount'
    }),
    activeMenu() {
      return this.$route.path
    }
  },
  methods: {
    handleSearch() {
      if (this.searchKeyword.trim()) {
        this.$router.push({
          name: 'Search',
          query: { keyword: this.searchKeyword.trim() }
        })
      } else {
        this.$router.push({ name: 'Search' })
      }
    },
    handleCommand(command) {
      switch (command) {
        case 'profile':
          this.$router.push({ name: 'Profile' })
          break
        case 'my-skills':
          this.$router.push({ name: 'MySkills' })
          break
        case 'bookings':
          this.$router.push({ name: 'Bookings' })
          break
        case 'favorites':
          this.$router.push({ name: 'Favorites' })
          break
        case 'logout':
          this.handleLogout()
          break
      }
    },
    async handleLogout() {
      try {
        await this.$store.dispatch('auth/logout')
        this.$router.push({ name: 'Home' })
      } catch (error) {
        console.error('Logout error:', error)
      }
    }
  }
}
</script>

<style scoped lang="scss">
@import '@/styles/variables.scss';

.navbar {
  background: $background-color-white;
  box-shadow: $shadow-sm;
  position: sticky;
  top: 0;
  z-index: $z-index-dropdown;
  height: 60px;
  padding: 0;
}

.navbar-left {
  gap: $spacing-large;
}

.logo {
  display: flex;
  align-items: center;
  gap: $spacing-sm;
  font-size: $font-size-xl;
  font-weight: 600;
  color: $text-primary;
  text-decoration: none;
  
  .logo-icon {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 36px;
    height: 36px;
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    border-radius: $border-radius-base;
    color: white;
    font-size: $font-size-large;
  }
  
  .logo-text {
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  
  &:hover {
    text-decoration: none;
  }
}

.nav-menu {
  border: none;
  
  .el-menu-item {
    height: 60px;
    line-height: 60px;
    padding: 0 $spacing-base;
    border-bottom: 2px solid transparent;
    
    &.is-active {
      border-bottom-color: $primary-color;
    }
    
    i {
      margin-right: $spacing-xs;
    }
  }
}

.navbar-right {
  gap: $spacing-base;
}

.search-input {
  width: 240px;
}

.nav-actions {
  gap: $spacing-sm;
}

.nav-icon-btn {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border-radius: $border-radius-round;
  color: $text-regular;
  font-size: $font-size-xl;
  transition: $transition-fast;
  
  &:hover {
    background-color: $border-color-extra-light;
    color: $primary-color;
  }
  
  .coin-badge {
    position: absolute;
    top: 2px;
    right: 2px;
    font-size: $font-size-xs;
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    color: white;
    padding: 0 $spacing-xs;
    border-radius: 10px;
    min-width: 20px;
    text-align: center;
    font-weight: 500;
  }
}

.message-badge {
  position: absolute;
  top: 2px;
  right: 2px;
}

.user-dropdown {
  cursor: pointer;
  padding: $spacing-sm $spacing-base;
  border-radius: $border-radius-base;
  transition: $transition-fast;
  
  &:hover {
    background-color: $border-color-extra-light;
  }
  
  .username {
    margin: 0 $spacing-sm;
    font-size: $font-size-base;
    color: $text-primary;
    max-width: 100px;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }
  
  .el-icon-arrow-down {
    font-size: $font-size-xs;
    color: $text-secondary;
  }
}

.nav-link {
  padding: $spacing-sm $spacing-base;
  color: $text-primary;
  text-decoration: none;
  transition: $transition-fast;
  
  &:hover {
    color: $primary-color;
  }
  
  &.btn-primary {
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    color: white;
    border-radius: $border-radius-base;
    
    &:hover {
      opacity: 0.9;
    }
  }
}

@media (max-width: 768px) {
  .nav-menu,
  .search-input {
    display: none;
  }
}
</style>
