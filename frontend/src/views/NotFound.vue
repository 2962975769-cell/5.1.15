<template>
  <div class="not-found-page">
    <NavBar />
    
    <main class="main-content">
      <div class="container">
        <div class="not-found-content">
          <div class="not-found-icon">
            <i class="el-icon-warning-outline"></i>
          </div>
          <h1 class="not-found-title">404</h1>
          <h2 class="not-found-subtitle">页面不存在</h2>
          <p class="not-found-description">
            抱歉，您访问的页面不存在或已被移除。
            请检查您输入的网址是否正确，或返回首页继续浏览。
          </p>
          
          <div class="not-found-actions">
            <router-link to="/" class="btn btn-primary btn-lg">
              <i class="el-icon-home"></i>
              返回首页
            </router-link>
            <router-link to="/skills" class="btn btn-default btn-lg">
              <i class="el-icon-collection-tag"></i>
              浏览技能
            </router-link>
          </div>
          
          <div class="not-found-search" v-if="isAuthenticated">
            <p>或者尝试搜索您需要的技能：</p>
            <el-input
              v-model="searchKeyword"
              placeholder="搜索技能..."
              size="large"
              clearable
              @keyup.enter="handleSearch"
              style="max-width: 400px;"
            >
              <el-button slot="append" @click="handleSearch">
                <i class="el-icon-search"></i>
              </el-button>
            </el-input>
          </div>
        </div>
      </div>
    </main>
    
    <Footer />
  </div>
</template>

<script>
import NavBar from '@/components/layout/NavBar.vue'
import Footer from '@/components/layout/Footer.vue'
import { mapGetters } from 'vuex'

export default {
  name: 'NotFound',
  components: {
    NavBar,
    Footer
  },
  data() {
    return {
      searchKeyword: ''
    }
  },
  computed: {
    ...mapGetters({
      isAuthenticated: 'auth/isAuthenticated'
    })
  },
  methods: {
    handleSearch() {
      if (this.searchKeyword.trim()) {
        this.$router.push({
          name: 'Search',
          query: { keyword: this.searchKeyword.trim() }
        })
      }
    }
  }
}
</script>

<style scoped lang="scss">
@import '@/styles/variables.scss';

.not-found-page {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.main-content {
  flex: 1;
  display: flex;
  align-items: center;
  padding: $spacing-xl 0;
}

.not-found-content {
  text-align: center;
  max-width: 600px;
  margin: 0 auto;
  
  .not-found-icon {
    font-size: 80px;
    color: $primary-color;
    margin-bottom: $spacing-base;
  }
  
  .not-found-title {
    font-size: 120px;
    font-weight: 700;
    margin: 0;
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1;
  }
  
  .not-found-subtitle {
    font-size: $font-size-xxl;
    font-weight: 600;
    color: $text-primary;
    margin: $spacing-sm 0 $spacing-base;
  }
  
  .not-found-description {
    font-size: $font-size-base;
    color: $text-secondary;
    line-height: 1.8;
    margin: 0 0 $spacing-large;
  }
  
  .not-found-actions {
    display: flex;
    justify-content: center;
    gap: $spacing-base;
    margin-bottom: $spacing-large;
    
    .btn {
      height: 50px;
      padding: 0 $spacing-large;
      font-size: $font-size-base;
      font-weight: 500;
      display: inline-flex;
      align-items: center;
      gap: $spacing-xs;
      
      &.btn-primary {
        background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
        border: none;
        color: white;
        
        &:hover {
          opacity: 0.9;
        }
      }
    }
  }
  
  .not-found-search {
    p {
      color: $text-secondary;
      margin-bottom: $spacing-base;
    }
  }
}
</style>
