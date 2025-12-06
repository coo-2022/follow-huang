#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件
"""

# 知乎API配置
ZHIHU_API_BASE = "https://www.zhihu.com/api/v4"
ZHIHU_BASE_URL = "https://www.zhihu.com"

# 请求头配置
DEFAULT_HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Accept-Encoding': 'gzip, deflate, br',
    'Referer': 'https://www.zhihu.com/',
    'Origin': 'https://www.zhihu.com',
    'Connection': 'keep-alive',
    'x-requested-with': 'fetch',
}

# 爬虫配置
SCRAPER_CONFIG = {
    'request_timeout': 10,  # 请求超时时间（秒）
    'request_delay': 1,     # 请求间隔时间（秒）
    'max_retry': 3,         # 最大重试次数
    'page_limit': 20,       # 每页数据量
}

# 数据存储配置
DATA_DIR = 'data'  # 数据存储目录
LOG_DIR = 'logs'   # 日志存储目录

# Cookie配置（可选）
# 在浏览器登录知乎后，从开发者工具中复制Cookie
# 格式：'_zap=xxx; d_c0=xxx; z_c0=xxx; ...'
ZHIHU_COOKIE = ''  # 留空或填入你的Cookie
