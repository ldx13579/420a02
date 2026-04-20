#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
静态博客生成器 - 主程序入口
将Markdown文章转换为静态HTML网站
"""

import argparse
import sys
import os

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import Config
from generator import PageGenerator


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description='静态博客生成器 - 将Markdown文章转换为静态HTML网站',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
使用示例:
  python main.py              # 生成静态网站
  python main.py --clean      # 清理输出目录后重新生成
  python main.py --config     # 显示当前配置
        '''
    )
    
    parser.add_argument(
        '--clean', '-c',
        action='store_true',
        help='生成前清理输出目录'
    )
    
    parser.add_argument(
        '--config',
        action='store_true',
        help='显示当前配置信息'
    )
    
    parser.add_argument(
        '--posts-dir',
        type=str,
        help='指定文章目录路径'
    )
    
    parser.add_argument(
        '--output-dir',
        type=str,
        help='指定输出目录路径'
    )
    
    parser.add_argument(
        '--theme',
        type=str,
        help='指定主题名称'
    )
    
    return parser.parse_args()


def show_config():
    """显示当前配置信息"""
    print("=" * 50)
    print("静态博客生成器配置")
    print("=" * 50)
    print(f"网站标题: {Config.SITE_TITLE}")
    print(f"网站描述: {Config.SITE_DESCRIPTION}")
    print(f"网站作者: {Config.SITE_AUTHOR}")
    print(f"网站URL: {Config.SITE_URL}")
    print(f"文章目录: {Config.get_posts_dir()}")
    print(f"输出目录: {Config.get_output_dir()}")
    print(f"主题目录: {Config.get_themes_dir()}")
    print(f"默认主题: {Config.DEFAULT_THEME}")
    print(f"每页文章数: {Config.POSTS_PER_PAGE}")
    print(f"日期格式: {Config.DATE_FORMAT}")
    print("=" * 50)


def clean_output_dir():
    """清理输出目录"""
    import shutil
    output_dir = Config.get_output_dir()
    
    if os.path.exists(output_dir):
        print(f"正在清理输出目录: {output_dir}")
        shutil.rmtree(output_dir)
        print("清理完成")
    else:
        print(f"输出目录不存在: {output_dir}")


def main():
    """主函数"""
    args = parse_arguments()
    
    # 处理配置参数
    if args.posts_dir:
        Config.POSTS_DIR = args.posts_dir
    
    if args.output_dir:
        Config.OUTPUT_DIR = args.output_dir
    
    if args.theme:
        Config.DEFAULT_THEME = args.theme
    
    # 显示配置
    if args.config:
        show_config()
        return
    
    # 清理输出目录
    if args.clean:
        clean_output_dir()
    
    # 检查文章目录是否存在
    posts_dir = Config.get_posts_dir()
    if not os.path.exists(posts_dir):
        print(f"错误: 文章目录不存在: {posts_dir}")
        print("请创建posts目录并添加Markdown文章")
        sys.exit(1)
    
    # 检查是否有文章
    md_files = [f for f in os.listdir(posts_dir) if f.endswith('.md') or f.endswith('.markdown')]
    if not md_files:
        print(f"警告: 文章目录中没有找到Markdown文件: {posts_dir}")
        print("请添加一些Markdown文章后再次运行")
    
    # 生成网站
    print("=" * 50)
    print("静态博客生成器")
    print("=" * 50)
    
    try:
        generator = PageGenerator()
        generator.generate_site()
        
        print("\n" + "=" * 50)
        print("生成成功!")
        print("=" * 50)
        print(f"输出目录: {Config.get_output_dir()}")
        print(f"可以直接在浏览器中打开 output/index.html 预览网站")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n错误: 生成网站时发生异常 - {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
