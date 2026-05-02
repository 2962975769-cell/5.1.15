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
        <h1>创建账户</h1>
        <p>加入我们，开启技能交换新时代</p>
      </div>
      
      <el-form
        ref="registerForm"
        :model="form"
        :rules="rules"
        class="auth-form"
        @submit.native.prevent="handleRegister"
      >
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item prop="username">
              <el-input
                v-model="form.username"
                placeholder="用户名"
                size="large"
                prefix-icon="el-icon-user"
                clearable
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item prop="email">
              <el-input
                v-model="form.email"
                placeholder="邮箱"
                size="large"
                prefix-icon="el-icon-message"
                clearable
              />
            </el-form-item>
          </el-col>
        </el-row>
        
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item prop="firstName">
              <el-input
                v-model="form.first_name"
                placeholder="名字"
                size="large"
                prefix-icon="el-icon-edit"
                clearable
              />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item prop="lastName">
              <el-input
                v-model="form.last_name"
                placeholder="姓氏"
                size="large"
                prefix-icon="el-icon-edit"
                clearable
              />
            </el-form-item>
          </el-col>
        </el-row>
        
        <el-form-item prop="phone">
          <el-input
            v-model="form.phone"
            placeholder="手机号（选填）"
            size="large"
            prefix-icon="el-icon-phone"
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
          />
        </el-form-item>
        
        <el-form-item prop="password_confirm">
          <el-input
            v-model="form.password_confirm"
            type="password"
            placeholder="确认密码"
            size="large"
            prefix-icon="el-icon-lock"
            show-password
            @keyup.enter="handleRegister"
          />
        </el-form-item>
        
        <el-form-item prop="agreement">
          <el-checkbox v-model="form.agreement">
            我已阅读并同意
            <a href="#" class="link">用户协议</a>
            和
            <a href="#" class="link">隐私政策</a>
          </el-checkbox>
        </el-form-item>
        
        <el-form-item>
          <el-button
            type="primary"
            size="large"
            :loading="loading"
            class="submit-btn"
            @click="handleRegister"
          >
            注册
          </el-button>
        </el-form-item>
      </el-form>
      
      <div class="auth-footer">
        <p>
          已有账户？
          <router-link to="/login" class="link">立即登录</router-link>
        </p>
      </div>
      
      <div class="benefits">
        <div class="benefit-item">
          <i class="el-icon-time"></i>
          <span>{{ initialBalanceRewardText }}</span>
        </div>
        <div class="benefit-item">
          <i class="el-icon-bell"></i>
          <span>获取技能推荐通知</span>
        </div>
        <div class="benefit-item">
          <i class="el-icon-service"></i>
          <span>与邻里建立互助关系</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import { formatInitialBalanceRewardText } from '@/config'

export default {
  name: 'Register',
  data() {
    const validateConfirmPassword = (rule, value, callback) => {
      if (value !== this.form.password) {
        callback(new Error('两次输入的密码不一致'))
      } else {
        callback()
      }
    }
    
    const validateAgreement = (rule, value, callback) => {
      if (!value) {
        callback(new Error('请阅读并同意用户协议'))
      } else {
        callback()
      }
    }
    
    return {
      loading: false,
      form: {
        username: '',
        email: '',
        first_name: '',
        last_name: '',
        phone: '',
        password: '',
        password_confirm: '',
        agreement: false
      },
      rules: {
        username: [
          { required: true, message: '请输入用户名', trigger: 'blur' },
          { min: 3, max: 20, message: '用户名长度为 3-20 个字符', trigger: 'blur' }
        ],
        email: [
          { required: true, message: '请输入邮箱', trigger: 'blur' },
          { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
        ],
        password: [
          { required: true, message: '请输入密码', trigger: 'blur' },
          { min: 6, message: '密码长度至少 6 位', trigger: 'blur' }
        ],
        password_confirm: [
          { required: true, message: '请确认密码', trigger: 'blur' },
          { validator: validateConfirmPassword, trigger: 'blur' }
        ],
        agreement: [
          { validator: validateAgreement, trigger: 'change' }
        ]
      }
    }
  },
  computed: {
    ...mapGetters({
      initialBalance: 'config/initialBalance'
    }),
    initialBalanceRewardText() {
      return formatInitialBalanceRewardText()
    }
  },
  methods: {
    async handleRegister() {
      try {
        await this.$refs.registerForm.validate()
        this.loading = true
        
        const userData = {
          username: this.form.username,
          email: this.form.email,
          password: this.form.password,
          password_confirm: this.form.password_confirm,
          first_name: this.form.first_name,
          last_name: this.form.last_name,
          phone: this.form.phone
        }
        
        await this.$store.dispatch('auth/register', userData)
        
        this.$router.push('/')
        
      } catch (error) {
        console.error('Registration error:', error)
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
  max-width: 520px;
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
      height: 44px;
      line-height: 44px;
      border-radius: $border-radius-base;
    }
  }
  
  .link {
    color: $primary-color;
    text-decoration: none;
    
    &:hover {
      text-decoration: underline;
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

.benefits {
  margin-top: $spacing-large;
  padding-top: $spacing-base;
  border-top: 1px solid $border-color-lighter;
  
  .benefit-item {
    display: flex;
    align-items: center;
    gap: $spacing-sm;
    margin-bottom: $spacing-sm;
    font-size: $font-size-sm;
    color: $text-secondary;
    
    i {
      color: $primary-color;
      font-size: $font-size-base;
    }
    
    &:last-child {
      margin-bottom: 0;
    }
  }
}
</style>
