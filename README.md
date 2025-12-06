# 知乎用户动态爬虫

一个功能完整的知乎用户数据爬虫工具，可以爬取指定用户的所有动态、回答、文章、想法等内容。

## ✨ 功能特性

- 🎯 **用户信息获取**：获取用户基本信息（昵称、简介、粉丝数等）
- 📝 **动态爬取**：爬取用户所有动态时间线
- 💬 **回答爬取**：爬取用户所有回答
- 📄 **文章爬取**：爬取用户所有发表的文章
- 💡 **想法爬取**：爬取用户所有想法（Pin）
- 💾 **多格式存储**：支持JSON和CSV格式导出
- 🔐 **Cookie支持**：可选Cookie登录以获取更多数据
- 📊 **详细日志**：完整的日志记录，方便追踪爬取过程
- ⚡ **智能限速**：自动延迟请求，避免被封禁

## 📋 系统要求

- Python 3.7+
- requests库

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行爬虫

```bash
python zhihu_scraper.py
```

### 3. 按提示输入信息

程序会提示你输入：
- **用户URL Token**：知乎用户的唯一标识符
- **Cookie**（可选）：登录后的Cookie，可获取更多数据

#### 如何获取用户URL Token？

打开知乎用户主页，URL格式为：
```
https://www.zhihu.com/people/excited-vczh
```

其中 `excited-vczh` 就是该用户的URL Token。

#### 如何获取Cookie？

1. 在浏览器登录知乎
2. 打开开发者工具（按F12）
3. 切换到Network标签
4. 刷新页面
5. 点击任意请求，在请求头中找到Cookie
6. 复制完整的Cookie字符串

## 📂 输出文件说明

爬取的数据会保存在 `data/` 目录下，包括：

### JSON格式（完整数据）
- `{user_token}_info_{timestamp}.json` - 用户基本信息
- `{user_token}_activities_{timestamp}.json` - 用户动态
- `{user_token}_answers_{timestamp}.json` - 用户回答
- `{user_token}_articles_{timestamp}.json` - 用户文章
- `{user_token}_pins_{timestamp}.json` - 用户想法

## 🔧 高级用法

### 作为Python模块使用

```python
from zhihu_scraper import ZhihuScraper

# 创建爬虫实例
scraper = ZhihuScraper(cookie='your_cookie_here')

# 获取用户信息
user_info = scraper.get_user_info('excited-vczh')
print(user_info)

# 爬取用户所有动态
activities = scraper.scrape_all_activities('excited-vczh', max_pages=5)

# 爬取用户所有回答
answers = scraper.scrape_all_answers('excited-vczh', max_count=100)

# 爬取用户所有文章
articles = scraper.scrape_all_articles('excited-vczh', max_count=50)

# 爬取用户所有想法
pins = scraper.scrape_all_pins('excited-vczh', max_count=100)

# 保存数据
scraper.save_to_json(user_info, 'user_info.json')
```

### 使用数据存储模块

```python
from data_storage import DataStorage

# 创建存储实例
storage = DataStorage()

# 保存JSON
storage.save_json(data, 'output.json')

# 将动态转换为CSV
storage.extract_activities_to_csv(activities, 'activities.csv')

# 将回答转换为CSV
storage.extract_answers_to_csv(answers, 'answers.csv')

# 将文章转换为CSV
storage.extract_articles_to_csv(articles, 'articles.csv')

# 将想法转换为CSV
storage.extract_pins_to_csv(pins, 'pins.csv')
```

## ⚙️ 配置说明

你可以在 `config.py` 中修改以下配置：

```python
# 爬虫配置
SCRAPER_CONFIG = {
    'request_timeout': 10,  # 请求超时时间（秒）
    'request_delay': 1,     # 请求间隔时间（秒）
    'max_retry': 3,         # 最大重试次数
    'page_limit': 20,       # 每页数据量
}

# Cookie配置
ZHIHU_COOKIE = 'your_cookie_here'
```

## 📝 数据结构说明

### 用户信息
```json
{
  "id": "用户ID",
  "name": "用户昵称",
  "headline": "一句话介绍",
  "avatar_url": "头像URL",
  "follower_count": "粉丝数",
  "answer_count": "回答数",
  "articles_count": "文章数",
  "gender": "性别"
}
```

### 动态数据
```json
{
  "id": "动态ID",
  "type": "动态类型",
  "verb": "动作类型",
  "created_time": "创建时间戳",
  "target": {
    "type": "目标类型（answer/article/pin）",
    "title": "标题",
    "voteup_count": "赞同数",
    "comment_count": "评论数"
  }
}
```

## ⚠️ 注意事项

1. **遵守robots.txt**：请遵守知乎的robots.txt规则
2. **合理使用**：请勿过于频繁地请求，建议设置适当的延迟时间
3. **数据使用**：爬取的数据仅供个人学习研究使用，请勿用于商业用途
4. **Cookie安全**：请妥善保管你的Cookie，不要泄露给他人
5. **反爬机制**：知乎有反爬虫机制，如遇到403错误，建议：
   - 增加请求延迟
   - 使用有效的Cookie
   - 减少并发请求

## 🐛 常见问题

### Q1: 请求返回403错误？
**A:** 可能触发了反爬机制，建议：
- 提供有效的Cookie
- 增加请求间隔时间
- 检查请求头是否正确

### Q2: 部分数据爬取失败？
**A:** 可能是：
- 用户隐私设置
- 内容已被删除
- 需要登录才能查看（需提供Cookie）

### Q3: 如何爬取更多数据？
**A:** 修改以下参数：
```python
# 在代码中增加max_pages或max_count参数
scraper.scrape_all_activities(user_token, max_pages=20)
scraper.scrape_all_answers(user_token, max_count=500)
```

### Q4: 数据格式如何选择？
**A:** 
- **JSON**：保留完整数据结构，适合后续处理分析
- **CSV**：便于用Excel打开查看，适合简单统计

## 📊 数据分析示例

爬取数据后，你可以进行各种分析：

```python
import json
from datetime import datetime

# 读取数据
with open('data/user_answers.json', 'r', encoding='utf-8') as f:
    answers = json.load(f)

# 统计总赞同数
total_voteup = sum(a.get('voteup_count', 0) for a in answers)
print(f"总赞同数: {total_voteup}")

# 找出最受欢迎的回答
top_answer = max(answers, key=lambda x: x.get('voteup_count', 0))
print(f"最高赞回答: {top_answer['question']['title']}")

# 按年份统计
from collections import defaultdict
by_year = defaultdict(int)
for answer in answers:
    year = datetime.fromtimestamp(answer['created_time']).year
    by_year[year] += 1

for year, count in sorted(by_year.items()):
    print(f"{year}年: {count}个回答")
```

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

本项目仅供学习研究使用。

## 🔗 相关链接

- [知乎官网](https://www.zhihu.com)
- [Python Requests文档](https://requests.readthedocs.io/)

## 📮 联系方式

如有问题或建议，欢迎提Issue讨论。

---

**免责声明**：本工具仅供学习交流使用，使用者应遵守知乎的使用条款和相关法律法规。作者不对使用本工具造成的任何后果负责。
