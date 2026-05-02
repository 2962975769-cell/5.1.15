# 邻里技能圈 (Neighbor Skill Circle)

邻里技能圈是一个创新的技能交换平台，引入"时间货币"概念，允许用户通过发布技能（如编程教学、宠物照看、乐器指导）来赚取时间币，并消耗时间币换取他人的帮助，从而在虚拟社区中建立真实的互助关系。

## 🌟 核心特性

### 🕐 时间货币系统
- 每小时服务价值1时间币
- 赚取、消耗、转账等完整的货币管理
- 初始注册赠送10时间币
- 每日转账限额保护

### 🤝 技能发布与交换
- 发布技能服务（offer）或寻求帮助（request）
- 技能分类管理
- 灵活的定价机制（每小时时间币）
- 地理位置关联

### 🎯 智能推荐匹配
- 基于内存的协同过滤推荐算法
- 用户行为分析（浏览、搜索、收藏、预订、评价）
- 用户相似度计算
- 技能相似度匹配
- 混合推荐策略

### 💬 即时通讯
- Django Channels WebSocket 实时聊天
- 文字消息、图片、文件传输
- 消息已读回执
- 聊天房间管理
- 预订关联聊天

### ⭐ 信用评价体系
- 服务完成后双方互评
- 多维度评分（沟通、准时、质量）
- 综合信用评分计算
- 评价有用性投票
- 评价回复功能

### 📍 地理位置服务
- 基于地理位置的技能筛选
- 距离计算（Haversine公式 + geopy）
- 边界框查询优化
- 附近技能/用户搜索
- 地图集成支持

## 🛠 技术栈

### 后端
- **框架**: Django 4.2 LTS
- **API**: Django REST Framework
- **认证**: JWT (djangorestframework-simplejwt)
- **实时通讯**: Django Channels 4.x
- **数据库**: PostgreSQL
- **缓存/消息队列**: Redis
- **推荐算法**: NumPy, scikit-learn (协同过滤)
- **地理位置**: geopy

### 前端
- **框架**: Vue.js 2.7 (LTS版本)
- **路由**: Vue Router 3.x
- **状态管理**: Vuex 3.x
- **UI框架**: Element UI 2.x
- **HTTP客户端**: Axios
- **WebSocket**: 原生WebSocket + socket.io-client
- **日期处理**: dayjs

## 📁 项目结构

```
neighbor-skill-circle/
├── manage.py                    # Django 管理脚本
├── requirements.txt             # Python 依赖
├── .env.example                 # 环境变量模板
│
├── neighbor_skill_circle/       # Django 项目配置
│   ├── __init__.py
│   ├── settings.py             # 项目设置
│   ├── urls.py                 # 主URL路由
│   ├── wsgi.py                 # WSGI入口
│   └── asgi.py                 # ASGI入口 (WebSocket)
│
├── users/                      # 用户模块
│   ├── models.py               # 用户模型、技能标签
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   ├── urls.py                 # URL配置
│   └── admin.py                # 后台管理
│
├── skills/                     # 技能模块
│   ├── models.py               # 技能分类、技能、预订
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   ├── urls.py                 # URL配置
│   └── admin.py                # 后台管理
│
├── time_currency/              # 时间货币模块
│   ├── models.py               # 账户、交易、日限额
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   ├── urls.py                 # URL配置
│   └── admin.py                # 后台管理
│
├── recommendations/            # 推荐系统模块
│   ├── models.py               # 用户行为、收藏、推荐日志
│   ├── services.py             # 协同过滤推荐算法
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   ├── urls.py                 # URL配置
│   └── admin.py                # 后台管理
│
├── chat/                       # 即时通讯模块
│   ├── models.py               # 聊天房间、消息
│   ├── consumers.py            # WebSocket消费者
│   ├── routing.py              # WebSocket路由
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   ├── urls.py                 # URL配置
│   └── admin.py                # 后台管理
│
├── reviews/                    # 评价模块
│   ├── models.py               # 评价、回复、有用投票
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   ├── urls.py                 # URL配置
│   └── admin.py                # 后台管理
│
├── locations/                  # 地理位置模块
│   ├── services.py             # 距离计算、位置筛选
│   ├── serializers.py          # 序列化器
│   ├── views.py                # 视图集
│   └── urls.py                 # URL配置
│
├── frontend/                   # Vue.js 前端项目
│   ├── package.json            # npm依赖
│   ├── vue.config.js           # Vue配置
│   ├── babel.config.js         # Babel配置
│   │
│   └── src/
│       ├── main.js             # 入口文件
│       ├── App.vue             # 根组件
│       │
│       ├── router/             # 路由配置
│       │   └── index.js
│       │
│       ├── store/              # Vuex状态管理
│       │   ├── index.js
│       │   └── modules/
│       │       ├── auth.js     # 认证状态
│       │       ├── user.js     # 用户状态
│       │       └── chat.js     # 聊天状态
│       │
│       ├── api/                # API服务层
│       │   ├── auth.js         # 认证API
│       │   ├── skills.js       # 技能API
│       │   ├── bookings.js     # 预订API
│       │   ├── timeCurrency.js # 时间货币API
│       │   ├── chat.js         # 聊天API
│       │   ├── reviews.js      # 评价API
│       │   ├── recommendations.js # 推荐API
│       │   └── locations.js    # 地理位置API
│       │
│       ├── utils/              # 工具函数
│       │   └── axios.js        # Axios配置
│       │
│       ├── styles/             # 样式文件
│       │   ├── variables.scss  # 样式变量
│       │   └── main.scss       # 全局样式
│       │
│       ├── components/         # 组件
│       │   └── layout/         # 布局组件
│       │       ├── NavBar.vue  # 导航栏
│       │       └── Footer.vue  # 页脚
│       │
│       └── views/              # 页面组件
│           ├── Home.vue        # 首页
│           ├── auth/           # 认证页面
│           │   ├── Login.vue   # 登录
│           │   └── Register.vue # 注册
│           ├── About.vue       # 关于页面
│           └── NotFound.vue    # 404页面
│
├── templates/                  # Django模板
│   └── index.html              # Vue入口模板
│
├── static/                     # 静态文件目录
├── media/                      # 媒体文件目录
└── staticfiles/                # 收集后的静态文件
```

## 🚀 快速开始

### 环境要求
- Python 3.8+
- Node.js 14+
- PostgreSQL 12+
- Redis 6+

### 后端安装

1. **克隆项目**
```bash
cd "c:\Users\张宇航\Desktop\5.1.15\5.1.15"
```

2. **创建虚拟环境**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# 或
source venv/bin/activate  # Linux/Mac
```

3. **安装依赖**
```bash
pip install -r requirements.txt
```

4. **配置环境变量**
```bash
copy .env.example .env
# 编辑 .env 文件，配置数据库和Redis连接
```

5. **创建数据库**
```sql
-- 在PostgreSQL中执行
CREATE DATABASE neighbor_skill_circle;
CREATE USER postgres WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE neighbor_skill_circle TO postgres;
```

6. **数据库迁移**
```bash
python manage.py makemigrations
python manage.py migrate
```

7. **创建管理员**
```bash
python manage.py createsuperuser
```

8. **启动Redis服务**
```bash
# Windows (确保Redis已安装)
redis-server
# 或使用Docker
docker run -p 6379:6379 redis
```

9. **启动Django开发服务器**
```bash
python manage.py runserver
```

### 前端安装

1. **进入前端目录**
```bash
cd frontend
```

2. **安装依赖**
```bash
npm install
```

3. **开发模式运行**
```bash
npm run serve
```

4. **生产构建**
```bash
npm run build
```

## 📚 API文档

### 认证API
- `POST /api/token/` - 登录获取JWT token
- `POST /api/token/refresh/` - 刷新token
- `POST /api/token/verify/` - 验证token
- `POST /api/users/register/` - 用户注册
- `GET /api/users/me/` - 获取当前用户信息
- `PUT /api/users/me/` - 更新用户信息
- `POST /api/users/change_password/` - 修改密码

### 技能API
- `GET /api/skills/` - 获取技能列表
- `POST /api/skills/` - 创建技能
- `GET /api/skills/<id>/` - 获取技能详情
- `PUT /api/skills/<id>/` - 更新技能
- `DELETE /api/skills/<id>/` - 删除技能
- `GET /api/skills/my_skills/` - 获取我的技能
- `POST /api/skills/<id>/pause/` - 暂停技能
- `POST /api/skills/<id>/activate/` - 激活技能

### 预订API
- `GET /api/skills/bookings/` - 获取预订列表
- `POST /api/skills/bookings/` - 创建预订
- `GET /api/skills/bookings/<id>/` - 获取预订详情
- `POST /api/skills/bookings/<id>/confirm/` - 确认预订
- `POST /api/skills/bookings/<id>/start/` - 开始服务
- `POST /api/skills/bookings/<id>/complete/` - 完成服务
- `POST /api/skills/bookings/<id>/cancel/` - 取消预订

### 时间货币API
- `GET /api/time-currency/accounts/my_account/` - 获取我的账户
- `GET /api/time-currency/accounts/balance/` - 获取余额
- `GET /api/time-currency/transactions/` - 获取交易记录
- `POST /api/time-currency/transactions/transfer/` - 转账
- `GET /api/time-currency/transactions/stats/` - 获取统计信息

### 推荐API
- `GET /api/recommendations/for_me/` - 获取为我的推荐
- `GET /api/recommendations/popular/` - 获取热门技能
- `GET /api/recommendations/similar_skills/` - 获取相似技能
- `GET /api/recommendations/my_interests/` - 获取我的兴趣
- `POST /api/recommendations/record_behavior/` - 记录用户行为
- `GET /api/recommendations/favorites/` - 获取收藏列表
- `POST /api/recommendations/favorites/toggle/` - 切换收藏

### 聊天API
- `GET /api/chat/rooms/` - 获取聊天房间列表
- `POST /api/chat/rooms/` - 创建聊天房间
- `POST /api/chat/rooms/get_or_create/` - 获取或创建房间
- `GET /api/chat/rooms/<id>/messages/` - 获取房间消息
- `POST /api/chat/messages/` - 发送消息
- `POST /api/chat/rooms/<id>/mark_read/` - 标记消息已读

### 评价API
- `GET /api/reviews/` - 获取评价列表
- `POST /api/reviews/` - 创建评价
- `GET /api/reviews/<id>/` - 获取评价详情
- `GET /api/reviews/my_reviews/` - 获取我的评价
- `GET /api/reviews/about_me/` - 获取关于我的评价
- `POST /api/reviews/<id>/mark_helpful/` - 标记有用
- `POST /api/reviews/pending/` - 获取待评价预订

### 地理位置API
- `POST /api/locations/calculate_distance/` - 计算两点距离
- `POST /api/locations/get_bounding_box/` - 获取边界框
- `POST /api/locations/search_skills/` - 搜索附近技能
- `POST /api/locations/search_users/` - 搜索附近用户
- `POST /api/locations/update_my_location/` - 更新我的位置
- `GET /api/locations/my_location/` - 获取我的位置

### WebSocket端点
- `ws://localhost:8000/ws/chat/<room_id>/` - 聊天房间连接
- `ws://localhost:8000/ws/notifications/` - 通知连接

## 🧠 推荐算法说明

### 基于内存的协同过滤

#### 用户协同过滤 (User-based CF)
1. **用户-物品矩阵构建**：基于用户行为（浏览、搜索、收藏、预订、评价）
2. **行为权重分配**：
   - 浏览: 1.0
   - 搜索: 1.5
   - 消息: 2.0
   - 收藏: 3.0
   - 预订: 4.0
   - 评价: 5.0 (评分*2)
3. **余弦相似度计算**：计算用户之间的相似度
4. **Top-N相似用户**：选取最相似的N个用户
5. **推荐生成**：基于相似用户的喜好生成推荐

#### 物品协同过滤 (Item-based CF)
1. **物品相似度计算**：基于物品的共现和用户评分
2. **用户历史偏好**：获取用户历史交互的物品
3. **相似物品查找**：为每个历史物品查找相似物品
4. **加权评分**：结合相似度和用户偏好计算推荐分数

#### 混合推荐 (Hybrid)
- 用户协同过滤推荐（权重0.5）
- 物品协同过滤推荐（权重0.5）
- 合并去重，按综合分数排序

## 🔒 安全特性

- JWT认证，支持Token刷新
- 密码加密存储（Django默认PBKDF2）
- CORS跨域保护
- CSRF防护
- 用户输入验证
- 敏感操作权限检查
- 消息收发权限验证

## 📊 数据库设计

### 核心表
- **users** - 用户表（扩展Django User）
- **user_skill_tags** - 用户技能标签
- **skill_categories** - 技能分类
- **skills** - 技能表
- **skill_images** - 技能图片
- **bookings** - 预订表
- **time_coin_accounts** - 时间币账户
- **transactions** - 交易记录
- **daily_limits** - 日限额
- **chat_rooms** - 聊天房间
- **messages** - 消息表
- **reviews** - 评价表
- **review_replies** - 评价回复
- **review_helpful** - 评价有用投票
- **user_behaviors** - 用户行为记录
- **user_favorites** - 用户收藏
- **recommendation_logs** - 推荐日志

## 📝 开发指南

### 添加新的API端点
1. 在对应应用的 `serializers.py` 中创建序列化器
2. 在 `views.py` 中创建视图集或视图
3. 在 `urls.py` 中配置URL路由

### 添加新的前端页面
1. 在 `src/views/` 下创建Vue组件
2. 在 `src/router/index.js` 中配置路由
3. 在导航栏（如需）添加入口

### 推荐算法调优
修改 `recommendations/services.py` 中的参数：
- `behavior_weights` - 行为权重配置
- `n_recommendations` - 推荐数量
- `n_similar_users` - 相似用户数量

## 🤝 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：
- 创建 Issue
- 发送邮件至项目维护者

---

**邻里技能圈** - 连接邻里，分享技能，共建互助社区 🌟
