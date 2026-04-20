#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import shutil
from datetime import datetime
from typing import List, Dict, Any, Optional
from jinja2 import Environment, FileSystemLoader, select_autoescape

from config import Config
from markdown_parser import MarkdownParser


class PageGenerator:
    """页面生成器类"""
    
    def __init__(self):
        self.config = Config()
        self.parser = MarkdownParser()
        
        # 初始化Jinja2环境
        theme_dir = os.path.join(self.config.get_themes_dir(), self.config.DEFAULT_THEME)
        template_dir = os.path.join(theme_dir, 'templates')
        
        self.env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(['html', 'xml'])
        )
        
        # 确保输出目录存在
        output_dir = self.config.get_output_dir()
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def generate_site(self):
        """生成整个静态网站"""
        print("开始生成静态网站...")
        
        # 1. 解析所有文章
        posts = self.parser.parse_directory(self.config.get_posts_dir())
        print(f"解析到 {len(posts)} 篇文章")
        
        # 2. 复制静态资源
        self._copy_static_resources()
        
        # 3. 生成各种页面
        self._generate_index_pages(posts)
        self._generate_post_pages(posts)
        self._generate_tags_page(posts)
        self._generate_archive_page(posts)
        
        print("网站生成完成！")
        print(f"输出目录: {self.config.get_output_dir()}")
    
    def _copy_static_resources(self):
        """复制静态资源到输出目录"""
        print("复制静态资源...")
        
        # 复制主题静态资源
        theme_static_dir = os.path.join(
            self.config.get_themes_dir(),
            self.config.DEFAULT_THEME,
            'static'
        )
        
        output_static_dir = os.path.join(self.config.get_output_dir(), 'static')
        
        if os.path.exists(theme_static_dir):
            if os.path.exists(output_static_dir):
                shutil.rmtree(output_static_dir)
            shutil.copytree(theme_static_dir, output_static_dir)
            print(f"  已复制主题静态资源")
        
        # 复制项目根目录的静态资源
        project_static_dir = self.config.get_static_dir()
        if os.path.exists(project_static_dir):
            for item in os.listdir(project_static_dir):
                source = os.path.join(project_static_dir, item)
                destination = os.path.join(output_static_dir, item)
                
                if os.path.isdir(source):
                    if os.path.exists(destination):
                        shutil.rmtree(destination)
                    shutil.copytree(source, destination)
                else:
                    shutil.copy2(source, destination)
            print(f"  已复制项目静态资源")
    
    def _get_common_context(self) -> Dict[str, Any]:
        """获取通用的模板上下文"""
        return {
            'site_title': self.config.SITE_TITLE,
            'site_description': self.config.SITE_DESCRIPTION,
            'site_author': self.config.SITE_AUTHOR,
            'site_url': '.',  # 相对路径，便于本地预览
            'static_url': './static',
            'current_year': datetime.now().year,
            # 个人元素配置
            'site_logo': getattr(self.config, 'SITE_LOGO', ''),
            'site_avatar': getattr(self.config, 'SITE_AVATAR', ''),
            'site_tagline': getattr(self.config, 'SITE_TAGLINE', ''),
            'site_github': getattr(self.config, 'SITE_GITHUB', ''),
            'site_twitter': getattr(self.config, 'SITE_TWITTER', ''),
            'site_email': getattr(self.config, 'SITE_EMAIL', '')
        }
    
    def _generate_index_pages(self, posts: List[Dict[str, Any]]):
        """生成首页（文章列表页）"""
        print("生成首页...")
        
        posts_per_page = self.config.POSTS_PER_PAGE
        total_posts = len(posts)
        total_pages = (total_posts + posts_per_page - 1) // posts_per_page if total_posts > 0 else 1
        
        for page_num in range(1, total_pages + 1):
            # 计算当前页的文章
            start_idx = (page_num - 1) * posts_per_page
            end_idx = start_idx + posts_per_page
            current_posts = posts[start_idx:end_idx]
            
            # 准备上下文
            context = self._get_common_context()
            context.update({
                'page_type': 'home',
                'posts': current_posts,
                'pagination': {
                    'current_page': page_num,
                    'total_pages': total_pages,
                    'prev_page': page_num - 1 if page_num > 1 else None,
                    'next_page': page_num + 1 if page_num < total_pages else None,
                    'total_posts': total_posts
                }
            })
            
            # 渲染模板
            template = self.env.get_template('index.html')
            html_content = template.render(context)
            
            # 写入文件
            if page_num == 1:
                output_path = os.path.join(self.config.get_output_dir(), 'index.html')
            else:
                page_dir = os.path.join(self.config.get_output_dir())
                if not os.path.exists(page_dir):
                    os.makedirs(page_dir)
                output_path = os.path.join(page_dir, f'page{page_num}.html')
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print(f"  已生成第 {page_num}/{total_pages} 页")
    
    def _generate_post_pages(self, posts: List[Dict[str, Any]]):
        """生成文章详情页"""
        print("生成文章详情页...")
        
        # 创建posts目录
        posts_output_dir = os.path.join(self.config.get_output_dir(), 'posts')
        if not os.path.exists(posts_output_dir):
            os.makedirs(posts_output_dir)
        
        for i, post in enumerate(posts):
            # 准备上下文
            context = self._get_common_context()
            context.update({
                'page_type': 'post',
                'post': post,
                'prev_post': posts[i+1] if i < len(posts)-1 else None,
                'next_post': posts[i-1] if i > 0 else None
            })
            
            # 渲染模板
            template = self.env.get_template('post.html')
            html_content = template.render(context)
            
            # 写入文件
            output_path = os.path.join(posts_output_dir, f'{post["slug"]}.html')
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print(f"  已生成: {post['title']}")
    
    def _generate_tags_page(self, posts: List[Dict[str, Any]]):
        """生成标签页"""
        print("生成标签页...")
        
        # 按标签聚合文章
        tags_dict = {}
        for post in posts:
            for tag in post['tags']:
                if tag not in tags_dict:
                    tags_dict[tag] = []
                tags_dict[tag].append(post)
        
        # 对标签进行排序（按文章数量降序）
        sorted_tags = dict(sorted(tags_dict.items(), key=lambda x: len(x[1]), reverse=True))
        
        # 准备上下文
        context = self._get_common_context()
        context.update({
            'page_type': 'tags',
            'tags': sorted_tags
        })
        
        # 渲染模板
        template = self.env.get_template('tags.html')
        html_content = template.render(context)
        
        # 写入文件
        output_path = os.path.join(self.config.get_output_dir(), 'tags.html')
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"  已生成标签页，共 {len(sorted_tags)} 个标签")
    
    def _generate_archive_page(self, posts: List[Dict[str, Any]]):
        """生成归档页（按月聚合）"""
        print("生成归档页...")
        
        # 按年-月聚合文章
        archives = {}
        for post in posts:
            year = post['date'].year
            month = post['date'].month
            
            if year not in archives:
                archives[year] = {}
            if month not in archives[year]:
                archives[year][month] = []
            
            archives[year][month].append(post)
        
        # 对归档进行排序（按年份降序，月份降序）
        sorted_archives = {}
        for year in sorted(archives.keys(), reverse=True):
            sorted_archives[year] = {}
            for month in sorted(archives[year].keys(), reverse=True):
                sorted_archives[year][month] = archives[year][month]
        
        # 准备上下文
        context = self._get_common_context()
        context.update({
            'page_type': 'archive',
            'archives': sorted_archives,
            'total_posts': len(posts)
        })
        
        # 渲染模板
        template = self.env.get_template('archive.html')
        html_content = template.render(context)
        
        # 写入文件
        output_path = os.path.join(self.config.get_output_dir(), 'archive.html')
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"  已生成归档页，共 {len(posts)} 篇文章")
