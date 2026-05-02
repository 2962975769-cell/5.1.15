<template>
  <div class="auth-page">
    <div class="auth-card">
      <div class="auth-header">
        <router-link to="/" class="logo">
          <span class="logo-icon">
            <i class="el-icon-connection"></i>
          </span>
          <span class="logo-text">邻里技能圈</span>
        </router-link>
        <h1>欢迎回来</h1>
        <p>登录您的账户，开始技能交换之旅</p>
      </div>
      
      <el-form
        ref="loginForm"
        :model="form"
        :rules="rules"
        class="auth-form"
        @submit.native.prevent="handleLogin"
      >
        <el-form-item prop="username">
          <el-input
            v-model="form.username"
            placeholder="用户名或邮箱"
            size="large"
            prefix-icon="el-icon-user"
            clearable
          />
        </el-form-item>
        
        <el-form-item prop="password">
          <el-input
            v-model="form.password"
            type="password"
            placeholder="密码"
            size="large"
            prefix-icon="el-icon-lock"
            show-password
            @keyup.enter="handleLogin"
          />
        </el-form-item>
        
        <el-form-item>
          <div class="form-options flex-between">
            <el-checkbox v-model="form.remember">记住我</el-checkbox>
            <router-link to="/forgot-password" class="forgot-link">忘记密码？</router-link>
          </div>
        </el-form-item>
        
        <el-form-item>
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            class="submit-btn"
            @click="handleLogin"
          >
            登录
          </el-button>
        </el-form-item>
      </el-form>
      
      <div class="auth-footer">
        <p>
          还没有账户？
          <router-link to="/register" class="link">立即注册</router-link>
        </p>
      </div>
      
      <div class="divider">
        <span>或者</span>
      </div>
      
      <div class="social-login flex-center">
        <el-button type="text" size="medium" class="social-btn">
          <i class="el-icon-phone"></i>
          手机号登录
        </el-button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Login',
  data() {
    return {
      loading: false,
      form: {
        username: '',
        password: '',
        remember: false
      },
      rules: {
        username: [
          { required: true, message: '请输入用户名或邮箱', trigger: 'blur' }
        ],
        password: [
          { required: true, message: '请输入密码', trigger: 'blur' },
          { min: 6, message: '密码长度至少6位', trigger: 'blur' }
        ]
      }
    }
  },
  methods: {
    async handleLogin() {
      try {
        await this.$refs.loginForm.validate()
        this.loading = true
        
        const credentials = {
          username: this.form.username,
          password: this.form.password
        }
        
        await this.$store.dispatch('auth/login', credentials)
        
        const redirect = this.$route.query.redirect || '/'
        this.$router.push(redirect)
        
      } catch (error) {
        console.error('Login error:', error)
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped lang="scss">
@import '@/styles/variables.scss';

.auth-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: $spacing-base;
}

.auth-card {
  width: 100%;
  max-width: 420px;
  background-color: $background-color-white;
  border-radius: $border-radius-large;
  box-shadow: $shadow-large;
  padding: $spacing-xl;
}

.auth-header {
  text-align: center;
  margin-bottom: $spacing-large;
  
  .logo {
    display: inline-flex;
    align-items: center;
    gap: $spacing-sm;
    margin-bottom: $spacing-base;
    text-decoration: none;
    
    .logo-icon {
      display: flex;
      align-items: center;
      justify-content: center;
      width: 48px;
      height: 48px;
      background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
      border-radius: $border-radius-base;
      color: white;
      font-size: $font-size-xxl;
    }
    
    .logo-text {
      font-size: $font-size-xxl;
      font-weight: 600;
      background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }
  }
  
  h1 {
    font-size: $font-size-xxl;
    font-weight: 600;
    color: $text-primary;
    margin: 0 0 $spacing-xs;
  }
  
  p {
    font-size: $font-size-base;
    color: $text-secondary;
    margin: 0;
  }
}

.auth-form {
  .el-form-item {
    margin-bottom: $spacing-base;
  }
  
  .el-input--large {
    ::v-deep .el-input__inner {
      height: 50px;
      line-height: 50px;
      border-radius: $border-radius-base;
    }
  }
  
  .form-options {
    width: 100%;
    
    .forgot-link {
      color: $primary-color;
      text-decoration: none;
      font-size: $font-size-sm;
      
      &:hover {
        text-decoration: underline;
      }
    }
  }
  
  .submit-btn {
    width: 100%;
    height: 50px;
    font-size: $font-size-base;
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    border: none;
    
    &:hover {
      opacity: 0.9;
    }
  }
}

.auth-footer {
  text-align: center;
  margin-top: $spacing-base;
  
  p {
    font-size: $font-size-base;
    color: $text-secondary;
    margin: 0;
    
    .link {
      color: $primary-color;
      text-decoration: none;
      font-weight: 500;
      
      &:hover {
        text-decoration: underline;
      }
    }
  }
}

.divider {
  position: relative;
  text-align: center;
  margin: $spacing-large 0;
  
  &::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 0;
    right: 0;
    height: 1px;
    background-color: $border-color;
  }
  
  span {
    position: relative;
    background-color: $background-color-white;
    padding: 0 $spacing-base;
    color: $text-secondary;
    font-size: $font-size-sm;
  }
}

.social-login {
  gap: $spacing-base;
  
  .social-btn {
    display: flex;
    align-items: center;
    gap: $spacing-sm;
    color: $text-primary;
    padding: $spacing-sm $spacing-base;
    border: 1px solid $border-color;
    border-radius: $border-radius-base;
    transition: $transition-fast;
    
    &:hover {
      border-color: $primary-color;
      color: $primary-color;
    }
    
    i {
      font-size: $font-size-large;
    }
  }
}
</style>
