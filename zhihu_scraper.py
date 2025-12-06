#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎用户动态爬虫
功能：爬取指定知乎用户的所有动态（文章、回答、想法等）
"""

import requests
import json
import time
import os
from datetime import datetime
from typing import Dict, List, Optional
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('zhihu_scraper.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class ZhihuScraper:
    """知乎爬虫类"""
    
    def __init__(self, cookie: Optional[str] = None):
        """
        初始化爬虫
        
        Args:
            cookie: 知乎登录后的cookie（可选，建议提供以获取更多数据）
        """
        self.session = requests.Session()
        self.base_url = "https://www.zhihu.com"
        self.api_base = "https://www.zhihu.com/api/v4"
        
        # 设置请求头，模拟浏览器访问
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Referer': 'https://www.zhihu.com/',
            'Origin': 'https://www.zhihu.com',
            'Connection': 'keep-alive',
            'x-requested-with': 'fetch',
        }
        
        if cookie:
            self.headers['Cookie'] = cookie
        
        self.session.headers.update(self.headers)
        
    def get_user_info(self, user_url_token: str) -> Dict:
        """
        获取用户基本信息
        
        Args:
            user_url_token: 用户的URL标识符
            
        Returns:
            用户信息字典
        """
        url = f"{self.api_base}/members/{user_url_token}"
        params = {
            'include': 'allow_message,is_followed,is_following,is_org,is_blocking,employments,answer_count,follower_count,articles_count,gender,badge[?(type=best_answerer)].topics'
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            user_info = response.json()
            
            logger.info(f"获取用户信息成功: {user_info.get('name', 'Unknown')}")
            return user_info
        except Exception as e:
            logger.error(f"获取用户信息失败: {e}")
            return {}
    
    def get_user_activities(self, user_url_token: str, limit: int = 20, after_id: Optional[str] = None) -> Dict:
        """
        获取用户动态
        
        Args:
            user_url_token: 用户的URL标识符
            limit: 每次获取的数量
            after_id: 分页参数，获取after_id之后的动态
            
        Returns:
            动态数据字典
        """
        url = f"{self.api_base}/members/{user_url_token}/activities"
        params = {
            'limit': limit,
            'desktop': 'true',
        }
        
        if after_id:
            params['after_id'] = after_id
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"获取用户动态失败: {e}")
            return {}
    
    def get_user_answers(self, user_url_token: str, limit: int = 20, offset: int = 0) -> Dict:
        """
        获取用户回答列表
        
        Args:
            user_url_token: 用户的URL标识符
            limit: 每次获取的数量
            offset: 偏移量
            
        Returns:
            回答列表数据
        """
        url = f"{self.api_base}/members/{user_url_token}/answers"
        params = {
            'include': 'data[*].is_normal,admin_closed_comment,reward_info,is_collapsed,annotation_action,annotation_detail,collapse_reason,is_sticky,collapsed_by,suggest_edit,comment_count,can_comment,content,editable_content,attachment,voteup_count,reshipment_settings,comment_permission,created_time,updated_time,review_info,relevant_info,question,excerpt,is_labeled,paid_info,paid_info_content,relationship.is_authorized,is_author,voting,is_thanked,is_nothelp,is_recognized;data[*].mark_infos[*].url;data[*].author.follower_count,vip_info,badge[*].topics;data[*].settings.table_of_content.enabled',
            'offset': offset,
            'limit': limit,
            'sort_by': 'created'
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"获取用户回答失败: {e}")
            return {}
    
    def get_user_articles(self, user_url_token: str, limit: int = 20, offset: int = 0) -> Dict:
        """
        获取用户文章列表
        
        Args:
            user_url_token: 用户的URL标识符
            limit: 每次获取的数量
            offset: 偏移量
            
        Returns:
            文章列表数据
        """
        url = f"{self.api_base}/members/{user_url_token}/articles"
        params = {
            'include': 'data[*].comment_count,suggest_edit,is_normal,thumbnail_extra_info,thumbnail,can_comment,comment_permission,admin_closed_comment,content,voteup_count,created,updated,upvoted_followees,voting,review_info,is_labeled,label_info;data[*].author.badge[?(type=best_answerer)].topics',
            'offset': offset,
            'limit': limit,
            'sort_by': 'created'
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"获取用户文章失败: {e}")
            return {}
    
    def get_user_pins(self, user_url_token: str, limit: int = 20, offset: int = 0) -> Dict:
        """
        获取用户想法（Pin）列表
        
        Args:
            user_url_token: 用户的URL标识符
            limit: 每次获取的数量
            offset: 偏移量
            
        Returns:
            想法列表数据
        """
        url = f"{self.api_base}/members/{user_url_token}/pins"
        params = {
            'offset': offset,
            'limit': limit,
            'includes': 'data[*].created,content,comment_count,like_count,is_liked'
        }
        
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"获取用户想法失败: {e}")
            return {}
    
    def scrape_all_activities(self, user_url_token: str, max_pages: int = 10) -> List[Dict]:
        """
        爬取用户所有动态（分页）
        
        Args:
            user_url_token: 用户的URL标识符
            max_pages: 最大爬取页数
            
        Returns:
            所有动态列表
        """
        all_activities = []
        after_id = None
        page = 0
        
        logger.info(f"开始爬取用户 {user_url_token} 的动态...")
        
        while page < max_pages:
            logger.info(f"正在爬取第 {page + 1} 页...")
            
            result = self.get_user_activities(user_url_token, limit=20, after_id=after_id)
            
            if not result or 'data' not in result:
                logger.warning("没有更多数据或请求失败")
                break
            
            data = result.get('data', [])
            if not data:
                logger.info("已获取所有动态")
                break
            
            all_activities.extend(data)
            
            # 获取下一页的分页参数
            paging = result.get('paging', {})
            if not paging.get('is_end', True):
                # 从next参数中提取after_id
                next_url = paging.get('next', '')
                if 'after_id=' in next_url:
                    after_id = next_url.split('after_id=')[1].split('&')[0]
                else:
                    break
            else:
                logger.info("已到达最后一页")
                break
            
            page += 1
            # 添加延迟，避免请求过快被封禁
            time.sleep(1)
        
        logger.info(f"共爬取 {len(all_activities)} 条动态")
        return all_activities
    
    def scrape_all_answers(self, user_url_token: str, max_count: int = 200) -> List[Dict]:
        """
        爬取用户所有回答
        
        Args:
            user_url_token: 用户的URL标识符
            max_count: 最大爬取数量
            
        Returns:
            所有回答列表
        """
        all_answers = []
        offset = 0
        limit = 20
        
        logger.info(f"开始爬取用户 {user_url_token} 的回答...")
        
        while len(all_answers) < max_count:
            logger.info(f"正在爬取回答，当前数量: {len(all_answers)}")
            
            result = self.get_user_answers(user_url_token, limit=limit, offset=offset)
            
            if not result or 'data' not in result:
                logger.warning("没有更多数据或请求失败")
                break
            
            data = result.get('data', [])
            if not data:
                logger.info("已获取所有回答")
                break
            
            all_answers.extend(data)
            
            # 检查是否还有更多数据
            paging = result.get('paging', {})
            if paging.get('is_end', True):
                logger.info("已到达最后一页")
                break
            
            offset += limit
            time.sleep(1)
        
        logger.info(f"共爬取 {len(all_answers)} 个回答")
        return all_answers
    
    def scrape_all_articles(self, user_url_token: str, max_count: int = 200) -> List[Dict]:
        """
        爬取用户所有文章
        
        Args:
            user_url_token: 用户的URL标识符
            max_count: 最大爬取数量
            
        Returns:
            所有文章列表
        """
        all_articles = []
        offset = 0
        limit = 20
        
        logger.info(f"开始爬取用户 {user_url_token} 的文章...")
        
        while len(all_articles) < max_count:
            logger.info(f"正在爬取文章，当前数量: {len(all_articles)}")
            
            result = self.get_user_articles(user_url_token, limit=limit, offset=offset)
            
            if not result or 'data' not in result:
                logger.warning("没有更多数据或请求失败")
                break
            
            data = result.get('data', [])
            if not data:
                logger.info("已获取所有文章")
                break
            
            all_articles.extend(data)
            
            # 检查是否还有更多数据
            paging = result.get('paging', {})
            if paging.get('is_end', True):
                logger.info("已到达最后一页")
                break
            
            offset += limit
            time.sleep(1)
        
        logger.info(f"共爬取 {len(all_articles)} 篇文章")
        return all_articles
    
    def scrape_all_pins(self, user_url_token: str, max_count: int = 200) -> List[Dict]:
        """
        爬取用户所有想法
        
        Args:
            user_url_token: 用户的URL标识符
            max_count: 最大爬取数量
            
        Returns:
            所有想法列表
        """
        all_pins = []
        offset = 0
        limit = 20
        
        logger.info(f"开始爬取用户 {user_url_token} 的想法...")
        
        while len(all_pins) < max_count:
            logger.info(f"正在爬取想法，当前数量: {len(all_pins)}")
            
            result = self.get_user_pins(user_url_token, limit=limit, offset=offset)
            
            if not result or 'data' not in result:
                logger.warning("没有更多数据或请求失败")
                break
            
            data = result.get('data', [])
            if not data:
                logger.info("已获取所有想法")
                break
            
            all_pins.extend(data)
            
            # 检查是否还有更多数据
            paging = result.get('paging', {})
            if paging.get('is_end', True):
                logger.info("已到达最后一页")
                break
            
            offset += limit
            time.sleep(1)
        
        logger.info(f"共爬取 {len(all_pins)} 条想法")
        return all_pins
    
    def save_to_json(self, data: Dict, filename: str):
        """
        保存数据到JSON文件
        
        Args:
            data: 要保存的数据
            filename: 文件名
        """
        # 创建data目录
        os.makedirs('data', exist_ok=True)
        
        filepath = os.path.join('data', filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"数据已保存到: {filepath}")
        except Exception as e:
            logger.error(f"保存数据失败: {e}")
    
    def scrape_user_all_data(self, user_url_token: str):
        """
        爬取用户的所有数据（用户信息、动态、回答、文章、想法）
        
        Args:
            user_url_token: 用户的URL标识符
        """
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # 1. 获取用户基本信息
        user_info = self.get_user_info(user_url_token)
        if user_info:
            self.save_to_json(user_info, f'{user_url_token}_info_{timestamp}.json')
        
        # 2. 获取用户动态
        activities = self.scrape_all_activities(user_url_token, max_pages=10)
        if activities:
            self.save_to_json(activities, f'{user_url_token}_activities_{timestamp}.json')
        
        # 3. 获取用户回答
        answers = self.scrape_all_answers(user_url_token, max_count=200)
        if answers:
            self.save_to_json(answers, f'{user_url_token}_answers_{timestamp}.json')
        
        # 4. 获取用户文章
        articles = self.scrape_all_articles(user_url_token, max_count=200)
        if articles:
            self.save_to_json(articles, f'{user_url_token}_articles_{timestamp}.json')
        
        # 5. 获取用户想法
        pins = self.scrape_all_pins(user_url_token, max_count=200)
        if pins:
            self.save_to_json(pins, f'{user_url_token}_pins_{timestamp}.json')
        
        logger.info("=" * 50)
        logger.info("爬取完成！")
        logger.info(f"用户信息: {user_info.get('name', 'Unknown')}")
        logger.info(f"动态数量: {len(activities)}")
        logger.info(f"回答数量: {len(answers)}")
        logger.info(f"文章数量: {len(articles)}")
        logger.info(f"想法数量: {len(pins)}")
        logger.info("=" * 50)


def main():
    """主函数"""
    print("=" * 60)
    print("知乎用户动态爬虫")
    print("=" * 60)
    print()
    
    # 输入用户URL Token
    print("请输入知乎用户的URL标识符（url_token）")
    print("示例: https://www.zhihu.com/people/excited-vczh 中的 'excited-vczh'")
    print()
    user_url_token = input("用户URL Token: ").strip()
    
    if not user_url_token:
        print("错误: 用户URL Token不能为空")
        return
    
    # 可选：输入Cookie
    print()
    print("是否提供Cookie？（可选，建议提供以获取更多数据）")
    print("Cookie获取方法：")
    print("1. 在浏览器登录知乎")
    print("2. 打开开发者工具(F12) -> Network -> 刷新页面")
    print("3. 找到任意请求，复制请求头中的Cookie")
    print()
    use_cookie = input("是否提供Cookie? (y/n): ").strip().lower()
    
    cookie = None
    if use_cookie == 'y':
        print()
        cookie = input("请粘贴Cookie: ").strip()
    
    # 创建爬虫实例
    scraper = ZhihuScraper(cookie=cookie)
    
    # 开始爬取
    print()
    print("开始爬取数据...")
    print()
    
    try:
        scraper.scrape_user_all_data(user_url_token)
        print()
        print("爬取完成！数据已保存到 data/ 目录")
    except Exception as e:
        logger.error(f"爬取过程中出现错误: {e}")
        print(f"错误: {e}")


if __name__ == '__main__':
    main()
