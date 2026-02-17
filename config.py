# -*- coding: utf-8 -*-
"""
配置文件
"""

# 更新间隔（秒）
UPDATE_INTERVAL = 2.0

# 图标尺寸
ICON_SIZE = 64

# 字体设置
FONT_SIZE = 12
FONT_COLOR = (255, 255, 255)

# 背景颜色
BG_COLOR_CPU = (52, 152, 219)      # 蓝色 - CPU
BG_COLOR_DISK = (155, 89, 182)     # 紫色 - 磁盘
BG_COLOR_NETWORK = (46, 204, 113)  # 绿色 - 网络
BG_COLOR_MEMORY = (231, 76, 60)    # 红色 - 内存

# 警告阈值（百分比）
WARNING_THRESHOLD_CPU = 80
WARNING_THRESHOLD_MEMORY = 85
WARNING_THRESHOLD_DISK = 90

# 网络速率单位
NETWORK_UNITS = ['B/s', 'KB/s', 'MB/s', 'GB/s']

# 磁盘IO单位
DISK_UNITS = ['B/s', 'KB/s', 'MB/s', 'GB/s']

# 显示模式
DISPLAY_MODE = 'percentage'  # 'percentage', 'graph', 'text'

# 监控的网络接口（None表示所有接口）
NETWORK_INTERFACE = None

# 监控的磁盘（None表示所有磁盘）
DISK_DEVICE = None
