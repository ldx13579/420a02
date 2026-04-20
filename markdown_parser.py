#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import markdown
from datetime import datetime
from typing import List, Dict, Any

class MarkdownParser:
    """Markdown文件解析器"""
    
    def __init__(self):
        self.md = markdown.Markdown(extensions=[
            'markdown.extensions.extra',
            'markdown.extensions.codehilite',
            'markdown.extensions.toc',
            'markdown.extensions.meta'
        ])
    
    def parse_file(self, file_path: str) -> Dict[str, Any]:
        """
        解析单个Markdown文件
        
        Args:
            file_path: Markdown文件路径
            
        Returns:
            包含文章元数据和内容的字典
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 解析前置元数据
        metadata, markdown_content = self._parse_frontmatter(content)
        
        # 转换Markdown为HTML
        html_content = self.md.convert(markdown_content)
        
        # 处理元数据
        post_data = {
            'title': metadata.get('title', os.path.splitext(os.path.basename(file_path))[0]),
            'date': self._parse_date(metadata.get('date')),
            'tags': self._parse_tags(metadata.get('tags', [])),
            'author': metadata.get('author', '匿名'),
            'slug': metadata.get('slug', self._generate_slug(metadata.get('title', ''))),
            'excerpt': metadata.get('excerpt', self._generate_excerpt(html_content)),
            'content': html_content,
            'raw_content': markdown_content,
            'file_path': file_path,
            'file_name': os.path.basename(file_path)
        }
        
        return post_data
    
    def parse_directory(self, directory_path: str) -> List[Dict[str, Any]]:
        """
        解析目录下的所有Markdown文件
        
        Args:
            directory_path: 目录路径
            
        Returns:
            文章列表，按日期降序排列
        """
        if not os.path.isdir(directory_path):
            raise NotADirectoryError(f"目录不存在: {directory_path}")
        
        posts = []
        for filename in os.listdir(directory_path):
            if filename.endswith('.md') or filename.endswith('.markdown'):
                file_path = os.path.join(directory_path, filename)
                try:
                    post = self.parse_file(file_path)
                    posts.append(post)
                except Exception as e:
                    print(f"解析文件 {filename} 时出错: {e}")
        
        # 按日期降序排列
        posts.sort(key=lambda x: x['date'], reverse=True)
        
        return posts
    
    def _parse_frontmatter(self, content: str) -> tuple:
        """
        解析Markdown文件的前置元数据
        
        Args:
            content: 文件内容
            
        Returns:
            (元数据字典, Markdown内容)
        """
        # 匹配YAML风格的前置元数据
        frontmatter_pattern = r'^---\s*\n(.*?)\n---\s*\n'
        match = re.match(frontmatter_pattern, content, re.DOTALL)
        
        if match:
            frontmatter_content = match.group(1)
            markdown_content = content[match.end():]
            metadata = self._parse_yaml_frontmatter(frontmatter_content)
            return metadata, markdown_content
        else:
            # 尝试解析Markdown扩展的元数据格式
            lines = content.split('\n')
            metadata = {}
            markdown_lines = []
            in_metadata = True
            
            for line in lines:
                if in_metadata and ':' in line:
                    key, value = line.split(':', 1)
                    key = key.strip().lower()
                    value = value.strip()
                    if value.startswith('[') and value.endswith(']'):
                        # 解析列表格式
                        value = [item.strip() for item in value[1:-1].split(',')]
                    metadata[key] = value
                else:
                    in_metadata = False
                    markdown_lines.append(line)
            
            markdown_content = '\n'.join(markdown_lines)
            return metadata, markdown_content
    
    def _parse_yaml_frontmatter(self, content: str) -> Dict[str, Any]:
        """
        解析YAML格式的前置元数据
        
        Args:
            content: YAML格式的元数据内容
            
        Returns:
            元数据字典
        """
        metadata = {}
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip().lower()
                value = value.strip()
                
                # 处理列表格式
                if value.startswith('-'):
                    # 简单的列表解析
                    items = []
                    for item_line in lines[lines.index(line)+1:]:
                        item_line = item_line.strip()
                        if item_line.startswith('-'):
                            items.append(item_line[1:].strip())
                        elif item_line and ':' in item_line:
                            break
                    metadata[key] = items
                elif value.startswith('[') and value.endswith(']'):
                    # 内联列表
                    metadata[key] = [item.strip() for item in value[1:-1].split(',') if item.strip()]
                else:
                    metadata[key] = value
        
        return metadata
    
    def _parse_date(self, date_str: str) -> datetime:
        """
        解析日期字符串
        
        Args:
            date_str: 日期字符串
            
        Returns:
            datetime对象
        """
        if not date_str:
            return datetime.now()
        
        # 尝试多种日期格式
        formats = [
            "%Y-%m-%d",
            "%Y/%m/%d",
            "%Y-%m-%d %H:%M:%S",
            "%Y/%m/%d %H:%M:%S",
            "%d-%m-%Y",
            "%d/%m/%Y"
        ]
        
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt)
            except ValueError:
                continue
        
        return datetime.now()
    
    def _parse_tags(self, tags_data) -> List[str]:
        """
        解析标签数据
        
        Args:
            tags_data: 标签数据（可能是字符串或列表）
            
        Returns:
            标签列表
        """
        if isinstance(tags_data, list):
            return [tag.strip() for tag in tags_data if tag.strip()]
        elif isinstance(tags_data, str):
            # 支持逗号分隔的标签字符串
            return [tag.strip() for tag in tags_data.split(',') if tag.strip()]
        else:
            return []
    
    def _generate_slug(self, title: str) -> str:
        """
        从标题生成URL友好的slug
        
        Args:
            title: 文章标题
            
        Returns:
            URL友好的slug
        """
        # 移除特殊字符，替换为连字符
        slug = re.sub(r'[^\w\s-]', '', title).strip().lower()
        slug = re.sub(r'[-\s]+', '-', slug)
        return slug
    
    def _generate_excerpt(self, html_content: str, max_length: int = 200) -> str:
        """
        从HTML内容生成摘要
        
        Args:
            html_content: HTML内容
            max_length: 摘要最大长度
            
        Returns:
            文章摘要
        """
        # 移除HTML标签
        text = re.sub(r'<[^>]+>', '', html_content)
        # 移除多余空白
        text = re.sub(r'\s+', ' ', text).strip()
        
        if len(text) <= max_length:
            return text
        
        # 在最近的单词边界处截断
        excerpt = text[:max_length]
        last_space = excerpt.rfind(' ')
        if last_space > 0:
            excerpt = excerpt[:last_space]
        
        return excerpt + '...'
