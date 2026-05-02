export const DEFAULT_CONFIG = {
  time_currency: {
    initial_balance: 10,
    daily_limit: 50,
    min_transfer_amount: 1,
    max_transfer_amount: 100
  },
  location: {
    default_radius_km: 10.0,
    max_radius_km: 100.0,
    min_radius_km: 0.1
  },
  recommendation: {
    default_count: 10,
    max_count: 50,
    similar_user_count: 5
  },
  ui: {
    popular_skills_count: 6,
    homepage_feature_count: 6,
    max_tags_display: 3,
    description_truncate_length: 80
  },
  api: {
    default_page_size: 10,
    max_page_size: 100
  }
}

export function getConfigValue(path, defaultValue = undefined) {
  const keys = path.split('.')
  let value = window.APP_CONFIG || DEFAULT_CONFIG
  
  for (const key of keys) {
    if (value && typeof value === 'object' && key in value) {
      value = value[key]
    } else {
      return defaultValue
    }
  }
  
  return value !== undefined ? value : defaultValue
}

export function formatInitialBalanceText() {
  const balance = getConfigValue('time_currency.initial_balance', 10)
  return `${balance}时间币`
}

export function formatInitialBalanceRewardText() {
  const balance = getConfigValue('time_currency.initial_balance', 10)
  return `获得 ${balance} 时间币初始奖励`
}

export function getDefaultRadius() {
  return getConfigValue('location.default_radius_km', 10.0)
}

export function getPopularSkillsCount() {
  return getConfigValue('ui.popular_skills_count', 6)
}

export function getDescriptionTruncateLength() {
  return getConfigValue('ui.description_truncate_length', 80)
}

export function getMaxTagsDisplay() {
  return getConfigValue('ui.max_tags_display', 3)
}

export function getDefaultRecommendationCount() {
  return getConfigValue('recommendation.default_count', 10)
}

export function getDefaultSimilarSkillsLimit() {
  return getConfigValue('recommendation.default_count', 10)
}
