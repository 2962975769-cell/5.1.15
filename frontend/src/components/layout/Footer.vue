<template>
  <el-footer class="footer">
    <div class="container">
      <div class="footer-content flex-between">
        <div class="footer-section">
          <div class="footer-logo flex-center">
            <span class="logo-icon">
              <i class="el-icon-connection"></i>
            </span>
            <span class="logo-text">邻里技能圈</span>
          </div>
          <p class="footer-description">
            连接邻里，分享技能，共建互助社区
          </p>
          <div class="social-links flex-center">
            <a href="#" class="social-link">
              <i class="el-icon-share"></i>
            </a>
            <a href="#" class="social-link">
              <i class="el-icon-message"></i>
            </a>
            <a href="#" class="social-link">
              <i class="el-icon-phone"></i>
            </a>
          </div>
        </div>
        
        <div class="footer-section">
          <h4 class="footer-title">快速链接</h4>
          <ul class="footer-links">
            <li>
              <router-link to="/skills">技能市场</router-link>
            </li>
            <li>
              <router-link to="/recommendations">推荐技能</router-link>
            </li>
            <li>
              <router-link to="/search">搜索</router-link>
            </li>
            <li>
              <router-link to="/about">关于我们</router-link>
            </li>
          </ul>
        </div>
        
        <div class="footer-section">
          <h4 class="footer-title">帮助中心</h4>
          <ul class="footer-links">
            <li><a href="#">使用指南</a></li>
            <li><a href="#">常见问题</a></li>
            <li><a href="#">用户协议</a></li>
            <li><a href="#">隐私政策</a></li>
          </ul>
        </div>
        
        <div class="footer-section">
          <h4 class="footer-title">联系我们</h4>
          <ul class="footer-contact">
            <li>
              <i class="el-icon-location"></i>
              <span>中国，上海</span>
            </li>
            <li>
              <i class="el-icon-phone"></i>
              <span>400-123-4567</span>
            </li>
            <li>
              <i class="el-icon-message"></i>
              <span>contact@neighbor-skill.com</span>
            </li>
          </ul>
        </div>
      </div>
      
      <div class="footer-bottom">
        <div class="footer-copyright">
          <p>&copy; 2024 邻里技能圈. 保留所有权利.</p>
        </div>
        <div class="footer-coin-info">
          <p>
            <i class="el-icon-coin"></i>
            时间币：1小时 = 1时间币
          </p>
        </div>
      </div>
    </div>
  </el-footer>
</template>

<script>
export default {
  name: 'Footer'
}
</script>

<style scoped lang="scss">
@import '@/styles/variables.scss';

.footer {
  background-color: $background-color-dark;
  color: white;
  padding: $spacing-large 0 $spacing-base;
  margin-top: auto;
}

.footer-content {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.5fr;
  gap: $spacing-large;
  margin-bottom: $spacing-large;
}

.footer-section {
  .footer-logo {
    gap: $spacing-sm;
    margin-bottom: $spacing-base;
    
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
      font-size: $font-size-xl;
      font-weight: 600;
      color: white;
    }
  }
  
  .footer-description {
    color: rgba(255, 255, 255, 0.7);
    font-size: $font-size-sm;
    line-height: 1.6;
    margin-bottom: $spacing-base;
    max-width: 280px;
  }
  
  .social-links {
    gap: $spacing-sm;
    
    .social-link {
      display: flex;
      align-items: center;
      justify-content: center;
      width: 36px;
      height: 36px;
      background-color: rgba(255, 255, 255, 0.1);
      border-radius: $border-radius-round;
      color: white;
      font-size: $font-size-base;
      transition: $transition-fast;
      
      &:hover {
        background-color: $primary-color;
      }
    }
  }
  
  .footer-title {
    font-size: $font-size-base;
    font-weight: 600;
    margin: 0 0 $spacing-base;
    color: white;
  }
  
  .footer-links {
    list-style: none;
    padding: 0;
    margin: 0;
    
    li {
      margin-bottom: $spacing-sm;
      
      a,
      router-link {
        color: rgba(255, 255, 255, 0.7);
        font-size: $font-size-sm;
        text-decoration: none;
        transition: $transition-fast;
        
        &:hover {
          color: white;
        }
      }
    }
  }
  
  .footer-contact {
    list-style: none;
    padding: 0;
    margin: 0;
    
    li {
      display: flex;
      align-items: center;
      gap: $spacing-sm;
      margin-bottom: $spacing-sm;
      color: rgba(255, 255, 255, 0.7);
      font-size: $font-size-sm;
      
      i {
        font-size: $font-size-base;
      }
    }
  }
}

.footer-bottom {
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: $spacing-base;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: $spacing-base;
  
  .footer-copyright p {
    color: rgba(255, 255, 255, 0.5);
    font-size: $font-size-sm;
    margin: 0;
  }
  
  .footer-coin-info p {
    color: rgba(255, 255, 255, 0.5);
    font-size: $font-size-sm;
    margin: 0;
    display: flex;
    align-items: center;
    gap: $spacing-xs;
    
    i {
      color: $warning-color;
    }
  }
}

@media (max-width: 768px) {
  .footer-content {
    grid-template-columns: 1fr;
    gap: $spacing-large;
  }
  
  .footer-bottom {
    flex-direction: column;
    text-align: center;
  }
}
</style>
