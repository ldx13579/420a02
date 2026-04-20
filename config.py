#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os

class Config:
    """博客生成器配置类"""
    
    # 基础配置
    SITE_TITLE = "我的技术博客"
    SITE_DESCRIPTION = "分享技术知识与编程经验"
    SITE_AUTHOR = "作者"
    SITE_URL = "https://example.com"
    
    # 目录配置
    POSTS_DIR = "posts"
    OUTPUT_DIR = "output"
    THEMES_DIR = "themes"
    DEFAULT_THEME = "default"
    STATIC_DIR = "static"
    
    # 分页配置
    POSTS_PER_PAGE = 10
    
    # 日期格式
    DATE_FORMAT = "%Y-%m-%d"
    
    @classmethod
    def get_posts_dir(cls):
        return os.path.abspath(cls.POSTS_DIR)
    
    @classmethod
    def get_output_dir(cls):
        return os.path.abspath(cls.OUTPUT_DIR)
    
    @classmethod
    def get_themes_dir(cls):
        return os.path.abspath(cls.THEMES_DIR)
    
    @classmethod
    def get_static_dir(cls):
        return os.path.abspath(cls.STATIC_DIR)
