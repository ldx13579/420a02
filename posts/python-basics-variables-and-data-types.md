---
title: Python基础教程：变量与数据类型
date: 2026-04-18
author: 技术写作者
tags: [Python, 编程基础, 数据类型]
slug: python-basics-variables-and-data-types
excerpt: 本文将介绍Python编程中的基础概念：变量和数据类型。了解这些基础知识是学习任何编程语言的第一步。
---

# Python基础教程：变量与数据类型

Python是一种简单易学但功能强大的编程语言。在开始编写复杂的Python程序之前，我们需要先了解一些基础概念。

## 变量

在Python中，变量是用来存储数据的容器。与其他编程语言不同，Python不需要显式声明变量的类型。

### 变量命名规则

Python的变量命名需要遵循以下规则：

1. 变量名只能包含字母、数字和下划线
2. 变量名不能以数字开头
3. 变量名不能是Python的关键字
4. 变量名区分大小写

### 变量赋值

在Python中，使用等号（=）来给变量赋值：

```python
# 基本变量赋值
name = "张三"
age = 25
height = 1.75
is_student = True

# 多变量赋值
a, b, c = 1, 2, 3
x = y = z = 10

# 交换变量值
a, b = b, a
```

## 数据类型

Python支持多种数据类型，主要可以分为以下几类：

### 1. 数字类型

Python支持三种不同的数字类型：

```python
# 整数（int）
integer_num = 42
negative_num = -10
large_num = 1000000

# 浮点数（float）
float_num = 3.14
scientific_num = 2.5e3  # 2500.0

# 复数（complex）
complex_num = 3 + 4j
```

### 2. 字符串类型

字符串是Python中最常用的数据类型之一：

```python
# 单引号字符串
single_quote = 'Hello, World!'

# 双引号字符串
double_quote = "Python is great!"

# 三引号字符串（多行）
multi_line = '''这是一个
多行字符串
示例'''

# 字符串常用操作
text = "Hello, Python!"
print(len(text))           # 获取长度
print(text.upper())        # 转为大写
print(text.lower())        # 转为小写
print(text.replace("Python", "World"))  # 替换子串
print(text.split(","))     # 分割字符串
```

### 3. 列表类型

列表是Python中最灵活的数据结构之一：

```python
# 创建列表
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# 访问列表元素
print(fruits[0])      # 第一个元素
print(fruits[-1])     # 最后一个元素
print(fruits[1:3])    # 切片

# 修改列表
fruits.append("date")        # 添加元素
fruits.insert(1, "blueberry") # 插入元素
fruits.remove("banana")      # 移除元素
fruits.sort()                 # 排序
```

### 4. 元组类型

元组与列表类似，但元组是不可变的：

```python
# 创建元组
coordinates = (10, 20)
person = ("张三", 25, "北京")

# 访问元组元素
print(coordinates[0])
print(person[1:])

# 元组解包
x, y = coordinates
name, age, city = person
```

### 5. 字典类型

字典是键值对的集合：

```python
# 创建字典
person = {
    "name": "张三",
    "age": 25,
    "city": "北京"
}

# 访问字典值
print(person["name"])
print(person.get("age"))

# 修改字典
person["email"] = "zhangsan@example.com"  # 添加键值对
person["age"] = 26                          # 修改值
del person["city"]                           # 删除键值对

# 遍历字典
for key, value in person.items():
    print(f"{key}: {value}")
```

### 6. 集合类型

集合是无序且不重复的元素集合：

```python
# 创建集合
fruits = {"apple", "banana", "cherry"}
numbers = {1, 2, 3, 4, 5}

# 集合操作
fruits.add("date")           # 添加元素
fruits.remove("banana")      # 移除元素

# 集合运算
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1 | set2)  # 并集
print(set1 & set2)  # 交集
print(set1 - set2)  # 差集
print(set1 ^ set2)  # 对称差集
```

## 类型转换

Python提供了多种类型转换函数：

```python
# 基本类型转换
num_str = "123"
num_int = int(num_str)
num_float = float(num_int)
num_str = str(num_float)

# 集合类型转换
my_list = [1, 2, 3]
my_tuple = tuple(my_list)
my_set = set(my_list)

# 字符串与列表转换
text = "hello,world"
text_list = text.split(",")
text_joined = ",".join(text_list)
```

## 总结

理解变量和数据类型是学习Python编程的基础。本文介绍了：

1. **变量**：如何声明、命名和赋值变量
2. **基本数据类型**：数字、字符串、列表、元组、字典、集合
3. **类型转换**：如何在不同数据类型之间进行转换

掌握这些基础知识后，你就可以开始编写更复杂的Python程序了。
