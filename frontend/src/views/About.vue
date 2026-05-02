<template>
  <div class="about-page">
    <NavBar />
    
    <main class="main-content">
      <section class="about-hero">
        <div class="container">
          <div class="about-hero-content text-center">
            <h1 class="about-hero-title">关于邻里技能圈</h1>
            <p class="about-hero-subtitle">
              连接邻里，分享技能，共建互助社区
            </p>
          </div>
        </div>
      </section>
      
      <section class="about-section">
        <div class="container">
          <div class="section-content">
            <div class="section-text">
              <h2 class="section-title">我们的愿景</h2>
              <p class="section-paragraph">
                邻里技能圈的愿景是建立一个基于信任和互助的社区生态系统。
                我们相信，每个人都有独特的技能和知识可以分享，同时每个人也都有需要帮助的时候。
              </p>
              <p class="section-paragraph">
                通过创新的"时间货币"概念，我们希望打破传统的金钱交易模式，
                让技能交换变得更加公平、更加人性化。每小时的服务价值1时间币，
                无论是编程教学、宠物照看还是乐器指导，都应该得到平等的尊重和回报。
              </p>
            </div>
            
            <div class="section-image">
              <div class="image-placeholder">
                <i class="el-icon-connection"></i>
              </div>
            </div>
          </div>
        </div>
      </section>
      
      <section class="about-section bg-light">
        <div class="container">
          <div class="section-content reverse">
            <div class="section-text">
              <h2 class="section-title">时间货币的价值</h2>
              <p class="section-paragraph">
                时间货币是一种基于时间的交换媒介。与传统货币不同，时间货币的价值不随市场波动，
                而是基于每个人的时间投入。每小时的服务，无论是专业技能还是日常帮助，
                都价值1时间币。
              </p>
              <p class="section-paragraph">
                这种机制鼓励人们：
              </p>
              <ul class="feature-list">
                <li>
                  <i class="el-icon-circle-check"></i>
                  <span>分享自己擅长的技能，获得时间币回报</span>
                </li>
                <li>
                  <i class="el-icon-circle-check"></i>
                  <span>使用时间币获取自己需要的帮助</span>
                </li>
                <li>
                  <i class="el-icon-circle-check"></i>
                  <span>建立邻里之间的信任关系</span>
                </li>
                <li>
                  <i class="el-icon-circle-check"></i>
                  <span>让社区资源得到更高效的利用</span>
                </li>
              </ul>
            </div>
            
            <div class="section-image">
              <div class="image-placeholder icon-time">
                <i class="el-icon-time"></i>
              </div>
            </div>
          </div>
        </div>
      </section>
      
      <section class="about-section">
        <div class="container">
          <div class="section-header text-center">
            <h2 class="section-title">核心功能</h2>
            <p class="section-subtitle">邻里技能圈提供全方位的技能交换体验</p>
          </div>
          
          <div class="features-grid">
            <div class="feature-item">
              <div class="feature-icon">
                <i class="el-icon-collection-tag"></i>
              </div>
              <h3 class="feature-title">技能发布与搜索</h3>
              <p class="feature-desc">
                发布您擅长的技能服务，或搜索需要的帮助。
                支持按类别、地理位置、价格等多维度筛选。
              </p>
            </div>
            
            <div class="feature-item">
              <div class="feature-icon">
                <i class="el-icon-time"></i>
              </div>
              <h3 class="feature-title">时间币系统</h3>
              <p class="feature-desc">
                每小时服务价值1时间币。赚取、消耗、转账，
                完整的时间货币管理体系，让交换更加便捷。
              </p>
            </div>
            
            <div class="feature-item">
              <div class="feature-icon">
                <i class="el-icon-star-on"></i>
              </div>
              <h3 class="feature-title">智能推荐</h3>
              <p class="feature-desc">
                基于协同过滤算法，分析用户行为数据，
                精准推荐您可能感兴趣的技能和服务。
              </p>
            </div>
            
            <div class="feature-item">
              <div class="feature-icon">
                <i class="el-icon-chat-dot-round"></i>
              </div>
              <h3 class="feature-title">即时通讯</h3>
              <p class="feature-desc">
                基于WebSocket的实时聊天，支持文字、图片、文件传输。
                预约前充分沟通，确保服务顺利进行。
              </p>
            </div>
            
            <div class="feature-item">
              <div class="feature-icon">
                <i class="el-icon-star-off"></i>
              </div>
              <h3 class="feature-title">信用评价</h3>
              <p class="feature-desc">
                服务完成后双方互评，从沟通、准时、质量等多维度评分。
                建立透明的信用体系，保障服务质量。
              </p>
            </div>
            
            <div class="feature-item">
              <div class="feature-icon">
                <i class="el-icon-location"></i>
              </div>
              <h3 class="feature-title">地理位置服务</h3>
              <p class="feature-desc">
                基于地理位置筛选附近的技能提供者，
                真正实现邻里互助，让服务更加便捷。
              </p>
            </div>
          </div>
        </div>
      </section>
      
      <section class="about-cta">
        <div class="container">
          <div class="cta-content text-center">
            <h2 class="cta-title">准备好加入我们了吗？</h2>
            <p class="cta-subtitle">
              注册成为会员，立即获得10时间币初始奖励，开始您的技能交换之旅
            </p>
            <div class="cta-actions">
              <router-link
                v-if="!isAuthenticated"
                to="/register"
                class="btn btn-primary btn-lg"
              >
                免费注册
              </router-link>
              <router-link
                v-else
                to="/skills"
                class="btn btn-primary btn-lg"
              >
                浏览技能
              </router-link>
            </div>
          </div>
        </div>
      </section>
    </main>
    
    <Footer />
  </div>
</template>

<script>
import NavBar from '@/components/layout/NavBar.vue'
import Footer from '@/components/layout/Footer.vue'
import { mapGetters } from 'vuex'

export default {
  name: 'About',
  components: {
    NavBar,
    Footer
  },
  computed: {
    ...mapGetters({
      isAuthenticated: 'auth/isAuthenticated'
    })
  }
}
</script>

<style scoped lang="scss">
@import '@/styles/variables.scss';

.about-page {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.main-content {
  flex: 1;
}

.about-hero {
  background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
  padding: $spacing-xl 0;
  color: white;
  
  .about-hero-title {
    font-size: 42px;
    font-weight: 700;
    margin: 0 0 $spacing-sm;
  }
  
  .about-hero-subtitle {
    font-size: $font-size-xl;
    opacity: 0.9;
    margin: 0;
  }
}

.about-section {
  padding: $spacing-xl 0;
  
  &.bg-light {
    background: $background-color;
  }
}

.section-content {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: $spacing-xl;
  align-items: center;
  
  &.reverse {
    direction: rtl;
    
    .section-text,
    .section-image {
      direction: ltr;
    }
  }
}

.section-text {
  .section-title {
    font-size: $font-size-xxl;
    font-weight: 700;
    color: $text-primary;
    margin: 0 0 $spacing-base;
  }
  
  .section-paragraph {
    font-size: $font-size-base;
    color: $text-secondary;
    line-height: 1.8;
    margin: 0 0 $spacing-base;
    
    &:last-child {
      margin-bottom: 0;
    }
  }
  
  .feature-list {
    list-style: none;
    padding: 0;
    margin: 0;
    
    li {
      display: flex;
      align-items: flex-start;
      gap: $spacing-sm;
      margin-bottom: $spacing-sm;
      color: $text-secondary;
      
      i {
        color: $success-color;
        font-size: $font-size-large;
        flex-shrink: 0;
        margin-top: 2px;
      }
    }
  }
}

.section-image {
  .image-placeholder {
    width: 100%;
    height: 300px;
    background: linear-gradient(135deg, rgba($primary-color, 0.1) 0%, rgba($secondary-color, 0.1) 100%);
    border-radius: $border-radius-large;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 80px;
    color: $primary-color;
    
    &.icon-time {
      color: $success-color;
      background: linear-gradient(135deg, rgba($success-color, 0.1) 0%, rgba($success-color, 0.05) 100%);
    }
  }
}

.section-header {
  margin-bottom: $spacing-large;
  
  .section-title {
    font-size: $font-size-xxl;
    font-weight: 700;
    color: $text-primary;
    margin: 0 0 $spacing-sm;
  }
  
  .section-subtitle {
    font-size: $font-size-base;
    color: $text-secondary;
    margin: 0;
  }
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: $spacing-large;
}

.feature-item {
  background: white;
  padding: $spacing-large;
  border-radius: $border-radius-base;
  box-shadow: $shadow-sm;
  text-align: center;
  transition: $transition-base;
  
  &:hover {
    transform: translateY(-4px);
    box-shadow: $shadow-large;
  }
  
  .feature-icon {
    width: 70px;
    height: 70px;
    border-radius: $border-radius-round;
    background: linear-gradient(135deg, rgba($primary-color, 0.1) 0%, rgba($secondary-color, 0.1) 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto $spacing-base;
    font-size: $font-size-xxl;
    color: $primary-color;
  }
  
  .feature-title {
    font-size: $font-size-large;
    font-weight: 600;
    color: $text-primary;
    margin: 0 0 $spacing-sm;
  }
  
  .feature-desc {
    font-size: $font-size-sm;
    color: $text-secondary;
    line-height: 1.7;
    margin: 0;
  }
}

.about-cta {
  padding: $spacing-xl 0;
  background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
}

.cta-content {
  color: white;
  
  .cta-title {
    font-size: 36px;
    font-weight: 700;
    margin: 0 0 $spacing-sm;
  }
  
  .cta-subtitle {
    font-size: $font-size-large;
    opacity: 0.9;
    margin: 0 0 $spacing-large;
  }
  
  .cta-actions {
    .btn {
      height: 50px;
      padding: 0 $spacing-xl;
      font-size: $font-size-base;
      font-weight: 500;
      background: white;
      color: $primary-color;
      border: none;
      
      &:hover {
        background: rgba(255, 255, 255, 0.9);
      }
    }
  }
}

.text-center {
  text-align: center;
}

@media (max-width: 768px) {
  .section-content {
    grid-template-columns: 1fr;
    
    &.reverse {
      direction: ltr;
    }
  }
  
  .features-grid {
    grid-template-columns: 1fr;
  }
}
</style>
