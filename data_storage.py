#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据存储模块
支持多种格式存储：JSON、CSV、数据库等
"""

import json
import csv
import os
from datetime import datetime
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)


class DataStorage:
    """数据存储类"""
    
    def __init__(self, base_dir: str = 'data'):
        """
        初始化数据存储
        
        Args:
            base_dir: 数据存储基础目录
        """
        self.base_dir = base_dir
        self._ensure_dir_exists()
    
    def _ensure_dir_exists(self):
        """确保数据目录存在"""
        os.makedirs(self.base_dir, exist_ok=True)
    
    def save_json(self, data: Any, filename: str) -> bool:
        """
        保存数据为JSON格式
        
        Args:
            data: 要保存的数据
            filename: 文件名
            
        Returns:
            是否保存成功
        """
        filepath = os.path.join(self.base_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"JSON数据已保存: {filepath}")
            return True
        except Exception as e:
            logger.error(f"保存JSON失败: {e}")
            return False
    
    def load_json(self, filename: str) -> Any:
        """
        从JSON文件加载数据
        
        Args:
            filename: 文件名
            
        Returns:
            加载的数据
        """
        filepath = os.path.join(self.base_dir, filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            logger.info(f"JSON数据已加载: {filepath}")
            return data
        except Exception as e:
            logger.error(f"加载JSON失败: {e}")
            return None
    
    def save_csv(self, data: List[Dict], filename: str, fieldnames: List[str] = None) -> bool:
        """
        保存数据为CSV格式
        
        Args:
            data: 要保存的数据列表（字典列表）
            filename: 文件名
            fieldnames: CSV列名列表（可选，默认使用第一个数据的键）
            
        Returns:
            是否保存成功
        """
        if not data:
            logger.warning("数据为空，无法保存CSV")
            return False
        
        filepath = os.path.join(self.base_dir, filename)
        
        # 如果未指定fieldnames，使用第一个数据的键
        if fieldnames is None:
            fieldnames = list(data[0].keys()) if data else []
        
        try:
            with open(filepath, 'w', encoding='utf-8-sig', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
                writer.writeheader()
                writer.writerows(data)
            logger.info(f"CSV数据已保存: {filepath}")
            return True
        except Exception as e:
            logger.error(f"保存CSV失败: {e}")
            return False
    
    def extract_activities_to_csv(self, activities: List[Dict], filename: str) -> bool:
        """
        将动态数据提取并保存为CSV格式
        
        Args:
            activities: 动态数据列表
            filename: 文件名
            
        Returns:
            是否保存成功
        """
        extracted_data = []
        
        for activity in activities:
            try:
                # 提取关键字段
                item = {
                    'id': activity.get('id', ''),
                    'type': activity.get('type', ''),
                    'verb': activity.get('verb', ''),
                    'created_time': datetime.fromtimestamp(activity.get('created_time', 0)).strftime('%Y-%m-%d %H:%M:%S') if activity.get('created_time') else '',
                    'target_type': '',
                    'title': '',
                    'url': '',
                    'voteup_count': 0,
                    'comment_count': 0,
                }
                
                # 根据target类型提取不同字段
                target = activity.get('target', {})
                if target:
                    target_type = target.get('type', '')
                    item['target_type'] = target_type
                    
                    if target_type == 'answer':
                        question = target.get('question', {})
                        item['title'] = question.get('title', '')
                        item['url'] = f"https://www.zhihu.com/question/{question.get('id', '')}/answer/{target.get('id', '')}"
                        item['voteup_count'] = target.get('voteup_count', 0)
                        item['comment_count'] = target.get('comment_count', 0)
                    
                    elif target_type == 'article':
                        item['title'] = target.get('title', '')
                        item['url'] = target.get('url', '')
                        item['voteup_count'] = target.get('voteup_count', 0)
                        item['comment_count'] = target.get('comment_count', 0)
                    
                    elif target_type == 'pin':
                        content = target.get('content', [])
                        if isinstance(content, list) and content:
                            item['title'] = content[0].get('content', '')[:50] + '...'
                        item['url'] = f"https://www.zhihu.com/pin/{target.get('id', '')}"
                        item['voteup_count'] = target.get('like_count', 0)
                        item['comment_count'] = target.get('comment_count', 0)
                
                extracted_data.append(item)
            except Exception as e:
                logger.warning(f"提取活动数据失败: {e}")
                continue
        
        # 定义CSV列
        fieldnames = ['id', 'type', 'verb', 'created_time', 'target_type', 
                     'title', 'url', 'voteup_count', 'comment_count']
        
        return self.save_csv(extracted_data, filename, fieldnames)
    
    def extract_answers_to_csv(self, answers: List[Dict], filename: str) -> bool:
        """
        将回答数据提取并保存为CSV格式
        
        Args:
            answers: 回答数据列表
            filename: 文件名
            
        Returns:
            是否保存成功
        """
        extracted_data = []
        
        for answer in answers:
            try:
                question = answer.get('question', {})
                item = {
                    'id': answer.get('id', ''),
                    'question_id': question.get('id', ''),
                    'question_title': question.get('title', ''),
                    'url': f"https://www.zhihu.com/question/{question.get('id', '')}/answer/{answer.get('id', '')}",
                    'created_time': datetime.fromtimestamp(answer.get('created_time', 0)).strftime('%Y-%m-%d %H:%M:%S') if answer.get('created_time') else '',
                    'updated_time': datetime.fromtimestamp(answer.get('updated_time', 0)).strftime('%Y-%m-%d %H:%M:%S') if answer.get('updated_time') else '',
                    'voteup_count': answer.get('voteup_count', 0),
                    'comment_count': answer.get('comment_count', 0),
                    'excerpt': answer.get('excerpt', ''),
                }
                extracted_data.append(item)
            except Exception as e:
                logger.warning(f"提取回答数据失败: {e}")
                continue
        
        fieldnames = ['id', 'question_id', 'question_title', 'url', 
                     'created_time', 'updated_time', 'voteup_count', 
                     'comment_count', 'excerpt']
        
        return self.save_csv(extracted_data, filename, fieldnames)
    
    def extract_articles_to_csv(self, articles: List[Dict], filename: str) -> bool:
        """
        将文章数据提取并保存为CSV格式
        
        Args:
            articles: 文章数据列表
            filename: 文件名
            
        Returns:
            是否保存成功
        """
        extracted_data = []
        
        for article in articles:
            try:
                item = {
                    'id': article.get('id', ''),
                    'title': article.get('title', ''),
                    'url': article.get('url', ''),
                    'created': datetime.fromtimestamp(article.get('created', 0)).strftime('%Y-%m-%d %H:%M:%S') if article.get('created') else '',
                    'updated': datetime.fromtimestamp(article.get('updated', 0)).strftime('%Y-%m-%d %H:%M:%S') if article.get('updated') else '',
                    'voteup_count': article.get('voteup_count', 0),
                    'comment_count': article.get('comment_count', 0),
                    'excerpt': article.get('excerpt', ''),
                }
                extracted_data.append(item)
            except Exception as e:
                logger.warning(f"提取文章数据失败: {e}")
                continue
        
        fieldnames = ['id', 'title', 'url', 'created', 'updated', 
                     'voteup_count', 'comment_count', 'excerpt']
        
        return self.save_csv(extracted_data, filename, fieldnames)
    
    def extract_pins_to_csv(self, pins: List[Dict], filename: str) -> bool:
        """
        将想法数据提取并保存为CSV格式
        
        Args:
            pins: 想法数据列表
            filename: 文件名
            
        Returns:
            是否保存成功
        """
        extracted_data = []
        
        for pin in pins:
            try:
                # 提取内容文本
                content = pin.get('content', [])
                content_text = ''
                if isinstance(content, list) and content:
                    content_text = content[0].get('content', '')
                
                item = {
                    'id': pin.get('id', ''),
                    'url': f"https://www.zhihu.com/pin/{pin.get('id', '')}",
                    'created': datetime.fromtimestamp(pin.get('created', 0)).strftime('%Y-%m-%d %H:%M:%S') if pin.get('created') else '',
                    'updated': datetime.fromtimestamp(pin.get('updated', 0)).strftime('%Y-%m-%d %H:%M:%S') if pin.get('updated') else '',
                    'like_count': pin.get('like_count', 0),
                    'comment_count': pin.get('comment_count', 0),
                    'content': content_text,
                }
                extracted_data.append(item)
            except Exception as e:
                logger.warning(f"提取想法数据失败: {e}")
                continue
        
        fieldnames = ['id', 'url', 'created', 'updated', 
                     'like_count', 'comment_count', 'content']
        
        return self.save_csv(extracted_data, filename, fieldnames)


# 使用示例
if __name__ == '__main__':
    # 创建存储实例
    storage = DataStorage()
    
    # 示例数据
    test_data = [
        {'name': '张三', 'age': 25, 'city': '北京'},
        {'name': '李四', 'age': 30, 'city': '上海'},
    ]
    
    # 保存JSON
    storage.save_json(test_data, 'test.json')
    
    # 保存CSV
    storage.save_csv(test_data, 'test.csv')
    
    print("测试完成")
