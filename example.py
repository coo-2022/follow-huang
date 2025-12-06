#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎爬虫使用示例
演示各种使用方法
"""

from zhihu_scraper import ZhihuScraper
from data_storage import DataStorage
import json


def example_basic_usage():
    """基础使用示例"""
    print("=" * 60)
    print("示例1: 基础使用 - 爬取用户所有数据")
    print("=" * 60)
    
    # 创建爬虫实例（不使用Cookie）
    scraper = ZhihuScraper()
    
    # 指定要爬取的用户
    user_token = 'excited-vczh'  # 轮子哥的URL Token
    
    # 爬取所有数据
    scraper.scrape_user_all_data(user_token)
    
    print("\n数据已保存到 data/ 目录\n")


def example_with_cookie():
    """使用Cookie的示例"""
    print("=" * 60)
    print("示例2: 使用Cookie - 获取更多数据")
    print("=" * 60)
    
    # 替换为你自己的Cookie
    cookie = "在这里填入你的Cookie"
    
    # 创建爬虫实例（使用Cookie）
    scraper = ZhihuScraper(cookie=cookie)
    
    user_token = 'excited-vczh'
    
    # 获取用户信息
    user_info = scraper.get_user_info(user_token)
    print(f"\n用户名: {user_info.get('name', 'Unknown')}")
    print(f"粉丝数: {user_info.get('follower_count', 0)}")
    print(f"回答数: {user_info.get('answer_count', 0)}")
    print(f"文章数: {user_info.get('articles_count', 0)}\n")


def example_selective_scraping():
    """选择性爬取示例"""
    print("=" * 60)
    print("示例3: 选择性爬取 - 只爬取特定类型数据")
    print("=" * 60)
    
    scraper = ZhihuScraper()
    user_token = 'excited-vczh'
    
    # 只爬取回答（前50个）
    print("\n正在爬取回答...")
    answers = scraper.scrape_all_answers(user_token, max_count=50)
    print(f"爬取了 {len(answers)} 个回答")
    
    # 只爬取文章（前30篇）
    print("\n正在爬取文章...")
    articles = scraper.scrape_all_articles(user_token, max_count=30)
    print(f"爬取了 {len(articles)} 篇文章")
    
    # 保存数据
    scraper.save_to_json(answers, f'{user_token}_answers_sample.json')
    scraper.save_to_json(articles, f'{user_token}_articles_sample.json')
    print("\n数据已保存\n")


def example_data_conversion():
    """数据格式转换示例"""
    print("=" * 60)
    print("示例4: 数据格式转换 - JSON转CSV")
    print("=" * 60)
    
    scraper = ZhihuScraper()
    storage = DataStorage()
    
    user_token = 'excited-vczh'
    
    # 爬取数据
    print("\n正在爬取回答...")
    answers = scraper.scrape_all_answers(user_token, max_count=20)
    
    # 保存为JSON
    print("保存JSON格式...")
    storage.save_json(answers, f'{user_token}_answers.json')
    
    # 转换为CSV
    print("转换为CSV格式...")
    storage.extract_answers_to_csv(answers, f'{user_token}_answers.csv')
    
    print("\n两种格式都已保存\n")


def example_data_analysis():
    """数据分析示例"""
    print("=" * 60)
    print("示例5: 数据分析 - 统计用户数据")
    print("=" * 60)
    
    scraper = ZhihuScraper()
    user_token = 'excited-vczh'
    
    # 爬取回答
    print("\n正在爬取数据...")
    answers = scraper.scrape_all_answers(user_token, max_count=100)
    
    if not answers:
        print("没有获取到数据")
        return
    
    # 统计分析
    print("\n" + "=" * 40)
    print("数据统计")
    print("=" * 40)
    
    # 总赞同数
    total_voteup = sum(a.get('voteup_count', 0) for a in answers)
    print(f"总回答数: {len(answers)}")
    print(f"总赞同数: {total_voteup:,}")
    print(f"平均赞同数: {total_voteup / len(answers):.1f}")
    
    # 找出最高赞回答
    if answers:
        top_answer = max(answers, key=lambda x: x.get('voteup_count', 0))
        question = top_answer.get('question', {})
        print(f"\n最高赞回答:")
        print(f"  问题: {question.get('title', 'Unknown')[:50]}...")
        print(f"  赞同数: {top_answer.get('voteup_count', 0):,}")
        print(f"  评论数: {top_answer.get('comment_count', 0):,}")
    
    # 按年份统计
    from datetime import datetime
    from collections import defaultdict
    
    by_year = defaultdict(int)
    for answer in answers:
        created_time = answer.get('created_time', 0)
        if created_time:
            year = datetime.fromtimestamp(created_time).year
            by_year[year] += 1
    
    print(f"\n按年份统计:")
    for year in sorted(by_year.keys()):
        print(f"  {year}年: {by_year[year]} 个回答")
    
    print()


def example_batch_users():
    """批量爬取多个用户示例"""
    print("=" * 60)
    print("示例6: 批量爬取 - 多个用户")
    print("=" * 60)
    
    scraper = ZhihuScraper()
    
    # 要爬取的用户列表
    users = [
        'excited-vczh',      # 轮子哥
        'zhang-jia-wei',     # 张佳玮
        # 添加更多用户...
    ]
    
    for user_token in users:
        print(f"\n正在爬取用户: {user_token}")
        try:
            # 获取用户信息
            user_info = scraper.get_user_info(user_token)
            print(f"  用户名: {user_info.get('name', 'Unknown')}")
            
            # 爬取部分数据（避免时间太长）
            answers = scraper.scrape_all_answers(user_token, max_count=50)
            articles = scraper.scrape_all_articles(user_token, max_count=20)
            
            print(f"  回答数: {len(answers)}")
            print(f"  文章数: {len(articles)}")
            
            # 保存数据
            scraper.save_to_json(user_info, f'{user_token}_info.json')
            scraper.save_to_json(answers, f'{user_token}_answers.json')
            scraper.save_to_json(articles, f'{user_token}_articles.json')
            
        except Exception as e:
            print(f"  爬取失败: {e}")
            continue
    
    print("\n批量爬取完成\n")


def main():
    """主函数 - 运行所有示例"""
    print("\n知乎爬虫使用示例\n")
    print("请选择要运行的示例:")
    print("1. 基础使用 - 爬取用户所有数据")
    print("2. 使用Cookie - 获取更多数据")
    print("3. 选择性爬取 - 只爬取特定类型数据")
    print("4. 数据格式转换 - JSON转CSV")
    print("5. 数据分析 - 统计用户数据")
    print("6. 批量爬取 - 多个用户")
    print("0. 退出")
    print()
    
    choice = input("请输入选项 (0-6): ").strip()
    
    examples = {
        '1': example_basic_usage,
        '2': example_with_cookie,
        '3': example_selective_scraping,
        '4': example_data_conversion,
        '5': example_data_analysis,
        '6': example_batch_users,
    }
    
    if choice in examples:
        print()
        examples[choice]()
    elif choice == '0':
        print("再见！")
    else:
        print("无效的选项")


if __name__ == '__main__':
    main()
