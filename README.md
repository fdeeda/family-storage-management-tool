

# 家庭存储管理工具 (Family Storage Management Tool)

一个基于Flask的Web应用程序，用于家庭物品存储管理。该系统提供了完整的用户认证、物品管理、用户管理和邮件通知功能，帮助家庭成员更好地管理和追踪家庭物品。

## 功能特性

### 🔐 用户认证系统
- **用户注册**：支持新用户注册账户
- **用户登录**：安全的用户登录功能
- **账户确认**：通过邮件确认账户有效性
- **用户注销**：安全的会话退出机制
- **用户信息管理**：用户可以查看和编辑个人信息

### 📦 物品管理
- **添加物品**：支持添加新物品，包括物品名称、编号、分类等信息
- **编辑物品**：可以修改已有物品的详细信息
- **删除物品**：支持删除不再需要的物品
- **物品详情查看**：查看物品的完整信息
- **物品列表查看**：查看所有物品列表
- **物品搜索**：快速搜索特定物品

### 📊 统计与展示
- **物品统计**：查看物品分类统计信息
- **二维码生成**：为物品生成专属二维码
- **分类展示**：按分类展示物品信息

### 👥 用户管理
- **用户列表**：管理员可以查看所有注册用户
- **用户详情**：查看特定用户的详细信息

### 📧 邮件通知
- **邮件发送**：支持向用户发送邮件通知
- **账户确认邮件**：发送账户确认链接

## 技术栈

- **后端框架**：Python Flask
- **数据库**：SQLite + SQLAlchemy ORM
- **用户认证**：Flask-Login
- **表单处理**：Flask-WTF
- **前端模板**：Jinja2 HTML模板
- **二维码生成**：qrcode + segno库
- **其他依赖**：Flask-Mail等

## 项目结构

```
family-storage-management-tool/
├── app.py                 # 主应用文件，包含所有路由和视图函数
├── forms.py               # Flask-WTF表单定义
├── code_generate.py       # 二维码生成模块
├── requirements.txt       # 项目依赖列表
├── LICENSE               # MIT许可证
├── README.md             # 中文说明文档
├── README.en.md          # 英文说明文档
└── templates/            # 前端HTML模板
    ├── base.html         # 基础模板
    ├── index.html        # 首页模板
    ├── toppage.html      # 顶部页面模板
    ├── register.html     # 注册页面
    ├── login.html        # 登录页面
    ├── addcodepage.html  # 添加物品页面
    ├── editpage.html     # 编辑物品页面
    ├── detail.html       # 物品详情页面
    ├── detail_a.html     # 物品详情页面(备用)
    ├── allitems.html     # 所有物品列表
    ├── allusers.html     # 所有用户列表
    ├── detail_u.html     # 用户详情页面
    ├── myinfo.html       # 我的信息页面
    ├── email.html        # 发送邮件页面
    └── statistics.html   # 统计页面
```

## 快速开始

### 环境要求

- Python 3.6+
- pip 包管理器

### 安装依赖

```bash
# 克隆项目
git clone https://gitee.com/wang-xiahua/family-storage-management-tool.git
cd family-storage-management-tool

# 安装项目依赖
pip install -r requirements.txt
```

### 核心依赖包

```
flask>=2.0.0
flask-sqlalchemy>=2.5.0
flask-login>=0.6.0
flask-wtf>=1.0.0
flask-mail>=0.9.0
qrcode>=7.0.0
segno>=1.5.0
email-validator>=1.1.0
```

### 运行项目

```bash
python app.py
```

启动后，在浏览器中访问：`http://127.0.0.1:5000/`

## 页面功能说明

| 路由 | 功能 | 权限要求 |
|------|------|----------|
| `/` | 主页，展示物品信息 | 公开 |
| `/toppage` | 顶部页面 | 公开 |
| `/register` | 用户注册 | 公开 |
| `/login` | 用户登录 | 公开 |
| `/logout` | 用户注销 | 需登录 |
| `/myinfo` | 用户信息管理 | 需登录 |
| `/addcode` | 添加新物品 | 需登录 |
| `/allitems` | 查看所有物品 | 公开 |
| `/detail/<code_number>` | 查看物品详情 | 公开 |
| `/detail_a/<code_number>` | 查看物品详情(备用) | 公开 |
| `/edit/<code_number>` | 编辑物品信息 | 需登录 |
| `/delete/<code_number>` | 删除物品 | 需登录 |
| `/generate` | 生成物品二维码 | 需登录 |
| `/allusers` | 查看所有用户 | 需登录 |
| `/detail_u/<user_id>` | 查看用户详情 | 需登录 |
| `/email` | 发送邮件通知 | 需登录 |
| `/statistics` | 物品统计 | 公开 |
| `/query` | 搜索物品 | 公开 |
| `/confirm/<token>` | 账户确认 | 需登录 |
| `/cleanpage` | 清理页面 | 需登录 |

## 配置说明

### 数据库配置

项目默认使用SQLite数据库，配置在`app.py`的`Config`类中：

```python
class Config:
    SECRET_KEY = 'your-secret-key'  # 请修改为安全的密钥
    SQLALCHEMY_DATABASE_URI = 'sqlite:///family_storage.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # 邮件服务器配置
    MAIL_SERVER = 'smtp.example.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = 'your-email@example.com'
    MAIL_PASSWORD = 'your-email-password'
```

### 二维码生成

使用`code_generate.py`模块可以生成物品二维码：

```python
from code_generate import generate

# 生成二维码
generate()
```

## 贡献指南

欢迎社区贡献者参与项目开发！您可以：

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建一个 Pull Request

## 许可证

本项目采用 MIT 许可证开源，详情请参阅 [LICENSE](LICENSE) 文件。

## 开发者信息

- **项目地址**：https://gitee.com/wang-xiahua/family-storage-management-tool
- **问题反馈**：如有问题请在项目 Issues 页面提交

## 更新日志

### v1.0.0 (初始版本)
- ✨ 基础用户认证功能
- ✨ 完整的物品CRUD操作
- ✨ 二维码生成功能
- ✨ 用户管理功能
- ✨ 邮件通知功能
- ✨ 数据统计功能

---

希望这个家庭存储管理工具能帮助您更好地管理家庭物品！如有任何问题或建议，欢迎提出宝贵的反馈意见。