<template>
  <div class="home-page">
    <NavBar />
    
    <main class="main-content">
      <section class="hero-section">
        <div class="container">
          <div class="hero-content">
            <div class="hero-text">
              <h1 class="hero-title">
                <span class="highlight">邻里技能圈</span>
              </h1>
              <h2 class="hero-subtitle">
                用时间币连接邻里，共享技能，共建互助社区
              </h2>
              <p class="hero-description">
                发布技能赚取时间币，消耗时间币换取帮助。在虚拟社区中建立真实的邻里关系，
                让每个人的技能都能发光发热。
              </p>
              
              <div class="hero-features">
                <div class="hero-feature">
                  <span class="feature-icon">
                    <i class="el-icon-time"></i>
                  </span>
                  <span class="feature-text">时间货币</span>
                </div>
                <div class="hero-feature">
                  <span class="feature-icon">
                    <i class="el-icon-collection-tag"></i>
                  </span>
                  <span class="feature-text">技能交换</span>
                </div>
                <div class="hero-feature">
                  <span class="feature-icon">
                    <i class="el-icon-chat-dot-round"></i>
                  </span>
                  <span class="feature-text">即时沟通</span>
                </div>
                <div class="hero-feature">
                  <span class="feature-icon">
                    <i class="el-icon-location"></i>
                  </span>
                  <span class="feature-text">邻里互助</span>
                </div>
              </div>
              
              <div class="hero-actions">
                <router-link
                  v-if="!isAuthenticated"
                  to="/register"
                  class="btn btn-primary btn-lg"
                >
                  立即加入
                </router-link>
                <router-link
                  v-else
                  to="/skills"
                  class="btn btn-primary btn-lg"
                >
                  浏览技能
                </router-link>
                <router-link to="/skills" class="btn btn-default btn-lg">
                  了解更多
                </router-link>
              </div>
            </div>
            
            <div class="hero-visual">
              <div class="visual-card">
                <div class="visual-header">
                  <span class="visual-title">时间币</span>
                  <span class="visual-balance">{{ initialBalance }}</span>
                </div>
                <div class="visual-transactions">
                  <div class="transaction-item">
                    <span class="transaction-type earn">+3</span>
                    <span class="transaction-desc">编程教学</span>
                  </div>
                  <div class="transaction-item">
                    <span class="transaction-type spend">-2</span>
                    <span class="transaction-desc">宠物照看</span>
                  </div>
                  <div class="transaction-item">
                    <span class="transaction-type earn">+5</span>
                    <span class="transaction-desc">乐器指导</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
      
      <section class="features-section">
        <div class="container">
          <div class="section-header text-center">
            <h2 class="section-title">核心功能</h2>
            <p class="section-subtitle">创新的时间货币机制，让技能交换变得简单而有价值</p>
          </div>
          
          <div class="features-grid">
            <div class="feature-card">
              <div class="feature-icon-wrapper icon-time">
                <i class="el-icon-time"></i>
              </div>
              <h3 class="feature-title">时间货币系统</h3>
              <p class="feature-desc">
                每小时服务价值1时间币，公平合理。通过发布技能赚取时间币，
                消耗时间币获取他人帮助，建立可持续的互助生态。
              </p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon-wrapper icon-skill">
                <i class="el-icon-collection-tag"></i>
              </div>
              <h3 class="feature-title">技能发布与交换</h3>
              <p class="feature-desc">
                无论是编程教学、宠物照看还是乐器指导，都可以发布为技能服务。
                系统支持技能类型选择、定价设置和地理位置定位。
              </p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon-wrapper icon-recommend">
                <i class="el-icon-star-on"></i>
              </div>
              <h3 class="feature-title">智能推荐匹配</h3>
              <p class="feature-desc">
                基于协同过滤推荐算法，分析用户行为数据，精准匹配供需双方。
                让需要帮助的人找到合适的技能提供者。
              </p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon-wrapper icon-chat">
                <i class="el-icon-chat-dot-round"></i>
              </div>
              <h3 class="feature-title">即时通讯</h3>
              <p class="feature-desc">
                基于WebSocket的实时聊天功能，支持文字消息、文件共享。
                预约前充分沟通，确保服务顺利进行。
              </p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon-wrapper icon-review">
                <i class="el-icon-star-off"></i>
              </div>
              <h3 class="feature-title">信用评价体系</h3>
              <p class="feature-desc">
                服务完成后双方互评，建立用户信用档案。
                从沟通、准时、质量等多维度评价，确保服务质量。
              </p>
            </div>
            
            <div class="feature-card">
              <div class="feature-icon-wrapper icon-location">
                <i class="el-icon-location"></i>
              </div>
              <h3 class="feature-title">地理位置服务</h3>
              <p class="feature-desc">
                基于地理位置筛选附近的技能提供者，真正实现邻里互助。
                支持距离计算和位置分享，让服务更便捷。
              </p>
            </div>
          </div>
        </div>
      </section>
      
      <section class="how-it-works-section">
        <div class="container">
          <div class="section-header text-center">
            <h2 class="section-title">如何使用</h2>
            <p class="section-subtitle">简单四步，开启技能交换之旅</p>
          </div>
          
          <div class="steps">
            <div class="step">
              <div class="step-number">1</div>
              <div class="step-content">
                <h3>注册账户</h3>
                <p>注册成为邻里技能圈会员，获得{{ initialBalance }}时间币初始奖励</p>
              </div>
            </div>
            
            <div class="step">
              <div class="step-number">2</div>
              <div class="step-content">
                <h3>发布技能</h3>
                <p>发布您擅长的技能服务，设定每小时时间币价格</p>
              </div>
            </div>
            
            <div class="step">
              <div class="step-number">3</div>
              <div class="step-content">
                <h3>预约服务</h3>
                <p>浏览技能市场，找到需要的帮助，预约并确认时间</p>
              </div>
            </div>
            
            <div class="step">
              <div class="step-number">4</div>
              <div class="step-content">
                <h3>完成交易</h3>
                <p>服务完成后，时间币自动划转，双方互评</p>
              </div>
            </div>
          </div>
        </div>
      </section>
      
      <section class="popular-skills-section">
        <div class="container">
          <div class="section-header flex-between">
            <div>
              <h2 class="section-title">热门技能</h2>
              <p class="section-subtitle">发现邻里们提供的优质服务</p>
            </div>
            <router-link to="/skills" class="view-all">
              查看全部 <i class="el-icon-arrow-right"></i>
            </router-link>
          </div>
          
          <div class="skills-grid" v-if="popularSkills.length > 0">
            <div
              v-for="skill in popularSkills"
              :key="skill.id"
              class="skill-card"
              @click="goToSkill(skill.id)"
            >
              <div class="skill-image">
                <img :src="skill.images?.[0]?.image || getDefaultImage(skill.type)" :alt="skill.title" />
                <div class="skill-type-badge" :class="skill.type">
                  {{ skill.type === 'offer' ? '提供服务' : '寻求帮助' }}
                </div>
              </div>
              <div class="skill-content">
                <h3 class="skill-title">{{ skill.title }}</h3>
                <p class="skill-desc">{{ skill.description?.substring(0, descriptionTruncateLength) }}...</p>
                
                <div class="skill-meta">
                  <div class="skill-rate">
                    <i class="el-icon-time"></i>
                    <span>{{ skill.hourly_rate }} 时间币/小时</span>
                  </div>
                  <div class="skill-rating" v-if="skill.average_rating > 0">
                    <i class="el-icon-star-on"></i>
                    <span>{{ skill.average_rating }}</span>
                    <span class="review-count">({{ skill.review_count }})</span>
                  </div>
                </div>
                
                <div class="skill-tags" v-if="skill.tags_list?.length > 0">
                  <span
                    v-for="tag in skill.tags_list.slice(0, maxTagsDisplay)"
                    :key="tag"
                    class="skill-tag"
                  >
                    {{ tag }}
                  </span>
                </div>
              </div>
            </div>
          </div>
          
          <div v-else class="loading-state">
            <el-icon class="el-icon-loading"></el-icon>
            <span>加载中...</span>
          </div>
        </div>
      </section>
      
      <section class="cta-section">
        <div class="container">
          <div class="cta-content text-center">
            <h2 class="cta-title">准备好加入邻里技能圈了吗？</h2>
            <p class="cta-subtitle">
              注册成为会员，立即获得{{ initialBalance }}时间币初始奖励，开始您的技能交换之旅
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
                to="/skills/create"
                class="btn btn-primary btn-lg"
              >
                发布技能
              </router-link>
              <router-link to="/about" class="btn btn-default btn-lg">
                了解更多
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
import skillsApi from '@/api/skills'
import recommendationsApi from '@/api/recommendations'
import { getPopularSkillsCount, getDescriptionTruncateLength, getMaxTagsDisplay } from '@/config'

export default {
  name: 'Home',
  components: {
    NavBar,
    Footer
  },
  data() {
    return {
      popularSkills: [],
      loading: true
    }
  },
  computed: {
    ...mapGetters({
      isAuthenticated: 'auth/isAuthenticated',
      initialBalance: 'config/initialBalance'
    }),
    descriptionTruncateLength() {
      return getDescriptionTruncateLength()
    },
    maxTagsDisplay() {
      return getMaxTagsDisplay()
    }
  },
  async mounted() {
    await this.loadPopularSkills()
  },
  methods: {
    async loadPopularSkills() {
      try {
        const limit = getPopularSkillsCount()
        const response = await recommendationsApi.getPopular({ limit })
        this.popularSkills = response.data
      } catch (error) {
        console.error('Failed to load popular skills:', error)
      } finally {
        this.loading = false
      }
    },
    
    goToSkill(skillId) {
      this.$router.push({ name: 'SkillDetail', params: { id: skillId } })
    },
    
    getDefaultImage(type) {
      return type === 'offer' 
        ? 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=professional%20skill%20service%20icon&image_size=square'
        : 'https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=request%20help%20service%20icon&image_size=square'
    }
  }
}
</script>

<style scoped lang="scss">
@import '@/styles/variables.scss';

.home-page {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.main-content {
  flex: 1;
}

.hero-section {
  background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
  padding: $spacing-xl 0;
  overflow: hidden;
  
  .hero-content {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: $spacing-xl;
    align-items: center;
  }
  
  .hero-text {
    color: white;
    
    .hero-title {
      font-size: 48px;
      font-weight: 700;
      margin: 0 0 $spacing-sm;
      
      .highlight {
        display: inline-block;
      }
    }
    
    .hero-subtitle {
      font-size: $font-size-xl;
      font-weight: 500;
      margin: 0 0 $spacing-base;
      opacity: 0.9;
    }
    
    .hero-description {
      font-size: $font-size-base;
      line-height: 1.8;
      margin: 0 0 $spacing-large;
      opacity: 0.85;
      max-width: 500px;
    }
  }
  
  .hero-features {
    display: flex;
    flex-wrap: wrap;
    gap: $spacing-base;
    margin-bottom: $spacing-large;
    
    .hero-feature {
      display: flex;
      align-items: center;
      gap: $spacing-xs;
      padding: $spacing-sm $spacing-base;
      background: rgba(255, 255, 255, 0.15);
      border-radius: $border-radius-base;
      backdrop-filter: blur(10px);
      
      .feature-icon {
        font-size: $font-size-large;
      }
      
      .feature-text {
        font-size: $font-size-sm;
        font-weight: 500;
      }
    }
  }
  
  .hero-actions {
    display: flex;
    gap: $spacing-base;
    
    .btn {
      height: 50px;
      padding: 0 $spacing-large;
      font-size: $font-size-base;
      font-weight: 500;
      
      &.btn-primary {
        background: white;
        color: $primary-color;
        border: none;
        
        &:hover {
          background: rgba(255, 255, 255, 0.9);
        }
      }
      
      &.btn-default {
        background: transparent;
        color: white;
        border: 2px solid rgba(255, 255, 255, 0.5);
        
        &:hover {
          background: rgba(255, 255, 255, 0.1);
          border-color: white;
        }
      }
    }
  }
  
  .hero-visual {
    display: flex;
    justify-content: center;
    align-items: center;
    
    .visual-card {
      background: white;
      border-radius: $border-radius-large;
      box-shadow: $shadow-large;
      padding: $spacing-large;
      width: 100%;
      max-width: 360px;
      
      .visual-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: $spacing-base;
        padding-bottom: $spacing-base;
        border-bottom: 1px solid $border-color-lighter;
        
        .visual-title {
          font-size: $font-size-large;
          font-weight: 600;
          color: $text-primary;
        }
        
        .visual-balance {
          font-size: $font-size-xxl;
          font-weight: 700;
          background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
        }
      }
      
      .visual-transactions {
        .transaction-item {
          display: flex;
          justify-content: space-between;
          align-items: center;
          padding: $spacing-sm 0;
          border-bottom: 1px solid $border-color-extra-light;
          
          &:last-child {
            border-bottom: none;
          }
          
          .transaction-type {
            font-weight: 600;
            
            &.earn {
              color: $success-color;
            }
            
            &.spend {
              color: $danger-color;
            }
          }
          
          .transaction-desc {
            color: $text-secondary;
            font-size: $font-size-sm;
          }
        }
      }
    }
  }
}

.features-section {
  padding: $spacing-xl 0;
  background: $background-color;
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
  
  .view-all {
    display: flex;
    align-items: center;
    gap: $spacing-xs;
    color: $primary-color;
    text-decoration: none;
    font-weight: 500;
    
    &:hover {
      text-decoration: underline;
    }
  }
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: $spacing-large;
}

.feature-card {
  background: white;
  border-radius: $border-radius-base;
  padding: $spacing-large;
  box-shadow: $shadow-sm;
  transition: $transition-base;
  
  &:hover {
    transform: translateY(-4px);
    box-shadow: $shadow-large;
  }
  
  .feature-icon-wrapper {
    width: 60px;
    height: 60px;
    border-radius: $border-radius-base;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: $spacing-base;
    font-size: $font-size-xxl;
    
    &.icon-time {
      background: rgba($success-color, 0.1);
      color: $success-color;
    }
    
    &.icon-skill {
      background: rgba($primary-color, 0.1);
      color: $primary-color;
    }
    
    &.icon-recommend {
      background: rgba($warning-color, 0.1);
      color: $warning-color;
    }
    
    &.icon-chat {
      background: rgba($secondary-color, 0.1);
      color: $secondary-color;
    }
    
    &.icon-review {
      background: rgba($danger-color, 0.1);
      color: $danger-color;
    }
    
    &.icon-location {
      background: rgba($info-color, 0.1);
      color: $info-color;
    }
  }
  
  .feature-title {
    font-size: $font-size-large;
    font-weight: 600;
    color: $text-primary;
    margin: 0 0 $spacing-sm;
  }
  
  .feature-desc {
    font-size: $font-size-base;
    color: $text-secondary;
    line-height: 1.7;
    margin: 0;
  }
}

.how-it-works-section {
  padding: $spacing-xl 0;
  background: white;
}

.steps {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: $spacing-large;
}

.step {
  text-align: center;
  position: relative;
  
  &::after {
    content: '';
    position: absolute;
    top: 30px;
    left: 60%;
    width: calc(100% - 20%);
    height: 2px;
    background: linear-gradient(90deg, $primary-color, $secondary-color);
  }
  
  &:last-child::after {
    display: none;
  }
  
  .step-number {
    width: 60px;
    height: 60px;
    border-radius: $border-radius-round;
    background: linear-gradient(135deg, $primary-color 0%, $secondary-color 100%);
    color: white;
    font-size: $font-size-xxl;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto $spacing-base;
    position: relative;
    z-index: 1;
  }
  
  .step-content {
    h3 {
      font-size: $font-size-large;
      font-weight: 600;
      color: $text-primary;
      margin: 0 0 $spacing-sm;
    }
    
    p {
      font-size: $font-size-sm;
      color: $text-secondary;
      margin: 0;
      line-height: 1.6;
    }
  }
}

.popular-skills-section {
  padding: $spacing-xl 0;
  background: $background-color;
}

.skills-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: $spacing-large;
}

.skill-card {
  background: white;
  border-radius: $border-radius-base;
  overflow: hidden;
  box-shadow: $shadow-sm;
  transition: $transition-base;
  cursor: pointer;
  
  &:hover {
    transform: translateY(-4px);
    box-shadow: $shadow-large;
  }
  
  .skill-image {
    position: relative;
    height: 180px;
    overflow: hidden;
    
    img {
      width: 100%;
      height: 100%;
      object-fit: cover;
    }
    
    .skill-type-badge {
      position: absolute;
      top: $spacing-sm;
      right: $spacing-sm;
      padding: 4px 12px;
      border-radius: $border-radius-sm;
      font-size: $font-size-xs;
      font-weight: 500;
      
      &.offer {
        background: rgba($success-color, 0.1);
        color: $success-color;
      }
      
      &.request {
        background: rgba($warning-color, 0.1);
        color: $warning-color;
      }
    }
  }
  
  .skill-content {
    padding: $spacing-base;
    
    .skill-title {
      font-size: $font-size-base;
      font-weight: 600;
      color: $text-primary;
      margin: 0 0 $spacing-xs;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    
    .skill-desc {
      font-size: $font-size-sm;
      color: $text-secondary;
      margin: 0 0 $spacing-base;
      line-height: 1.5;
    }
    
    .skill-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: $spacing-sm;
      
      .skill-rate {
        display: flex;
        align-items: center;
        gap: $spacing-xs;
        font-size: $font-size-sm;
        font-weight: 600;
        color: $primary-color;
        
        i {
          font-size: $font-size-base;
        }
      }
      
      .skill-rating {
        display: flex;
        align-items: center;
        gap: $spacing-xs;
        font-size: $font-size-sm;
        color: $text-secondary;
        
        i {
          color: $warning-color;
        }
        
        .review-count {
          color: $text-secondary;
        }
      }
    }
    
    .skill-tags {
      display: flex;
      flex-wrap: wrap;
      gap: $spacing-xs;
      
      .skill-tag {
        padding: 2px 8px;
        background: $border-color-extra-light;
        color: $text-secondary;
        font-size: $font-size-xs;
        border-radius: $border-radius-sm;
      }
    }
  }
}

.loading-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: $spacing-xl;
  color: $text-secondary;
  
  .el-icon-loading {
    font-size: $font-size-xxl;
    margin-bottom: $spacing-base;
  }
}

.cta-section {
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
    display: flex;
    justify-content: center;
    gap: $spacing-base;
    
    .btn {
      height: 50px;
      padding: 0 $spacing-large;
      font-size: $font-size-base;
      font-weight: 500;
      
      &.btn-primary {
        background: white;
        color: $primary-color;
        border: none;
        
        &:hover {
          background: rgba(255, 255, 255, 0.9);
        }
      }
      
      &.btn-default {
        background: transparent;
        color: white;
        border: 2px solid rgba(255, 255, 255, 0.5);
        
        &:hover {
          background: rgba(255, 255, 255, 0.1);
          border-color: white;
        }
      }
    }
  }
}

.text-center {
  text-align: center;
}

.flex-between {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

@media (max-width: 768px) {
  .hero-section {
    .hero-content {
      grid-template-columns: 1fr;
    }
    
    .hero-text {
      .hero-title {
        font-size: 32px;
      }
    }
    
    .hero-visual {
      display: none;
    }
  }
  
  .features-grid {
    grid-template-columns: 1fr;
  }
  
  .steps {
    grid-template-columns: 1fr;
    
    .step::after {
      display: none;
    }
  }
  
  .skills-grid {
    grid-template-columns: 1fr;
  }
}
</style>
