# -*- coding: utf-8 -*-
"""
图标生成模块 - 动态生成系统托盘图标
"""

from PIL import Image, ImageDraw, ImageFont
import io
import config


class IconGenerator:
    """图标生成器类"""
    
    def __init__(self, size=64):
        """
        初始化图标生成器
        
        Args:
            size: 图标尺寸
        """
        self.size = size
        
    def create_icon_with_text(self, text: str, bg_color: tuple, text_color: tuple = None) -> Image.Image:
        """
        创建带文字的图标
        
        Args:
            text: 要显示的文字
            bg_color: 背景颜色 (R, G, B)
            text_color: 文字颜色 (R, G, B)
            
        Returns:
            PIL.Image: 生成的图标
        """
        if text_color is None:
            text_color = config.FONT_COLOR
            
        # 创建图像
        image = Image.new('RGB', (self.size, self.size), bg_color)
        draw = ImageDraw.Draw(image)
        
        # 尝试使用系统字体
        try:
            # Windows系统字体
            font = ImageFont.truetype("arial.ttf", config.FONT_SIZE)
        except:
            try:
                font = ImageFont.truetype("segoeui.ttf", config.FONT_SIZE)
            except:
                # 使用默认字体
                font = ImageFont.load_default()
        
        # 计算文字位置（居中）
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        position = (
            (self.size - text_width) // 2,
            (self.size - text_height) // 2
        )
        
        # 绘制文字
        draw.text(position, text, fill=text_color, font=font)
        
        return image
    
    def create_cpu_icon(self, cpu_percent: float) -> Image.Image:
        """
        创建CPU使用率图标
        
        Args:
            cpu_percent: CPU使用率百分比
            
        Returns:
            PIL.Image: CPU图标
        """
        text = f"{int(cpu_percent)}%"
        
        # 根据使用率改变颜色
        if cpu_percent >= config.WARNING_THRESHOLD_CPU:
            bg_color = (231, 76, 60)  # 红色警告
        else:
            bg_color = config.BG_COLOR_CPU
            
        return self.create_icon_with_text(text, bg_color)
    
    def create_memory_icon(self, memory_percent: float) -> Image.Image:
        """
        创建内存使用率图标
        
        Args:
            memory_percent: 内存使用率百分比
            
        Returns:
            PIL.Image: 内存图标
        """
        text = f"{int(memory_percent)}%"
        
        # 根据使用率改变颜色
        if memory_percent >= config.WARNING_THRESHOLD_MEMORY:
            bg_color = (192, 57, 43)  # 深红色警告
        else:
            bg_color = config.BG_COLOR_MEMORY
            
        return self.create_icon_with_text(text, bg_color)
    
    def create_disk_icon(self, read_speed: float, write_speed: float) -> Image.Image:
        """
        创建磁盘IO图标
        
        Args:
            read_speed: 读取速度（字节/秒）
            write_speed: 写入速度（字节/秒）
            
        Returns:
            PIL.Image: 磁盘IO图标
        """
        # 显示总IO速度
        total_speed = read_speed + write_speed
        text = self._format_speed(total_speed)
        
        return self.create_icon_with_text(text, config.BG_COLOR_DISK)
    
    def create_network_icon(self, upload_speed: float, download_speed: float) -> Image.Image:
        """
        创建网络速率图标
        
        Args:
            upload_speed: 上传速度（字节/秒）
            download_speed: 下载速度（字节/秒）
            
        Returns:
            PIL.Image: 网络图标
        """
        # 显示总网络速度
        total_speed = upload_speed + download_speed
        text = self._format_speed(total_speed)
        
        return self.create_icon_with_text(text, config.BG_COLOR_NETWORK)
    
    def create_combined_icon(self, cpu: float, memory: float, disk_io: tuple, network: tuple) -> Image.Image:
        """
        创建组合图标（显示多个指标）
        
        Args:
            cpu: CPU使用率
            memory: 内存使用率
            disk_io: (读取速度, 写入速度)
            network: (上传速度, 下载速度)
            
        Returns:
            PIL.Image: 组合图标
        """
        # 创建更大的图像来容纳多个指标
        image = Image.new('RGB', (self.size, self.size), (44, 62, 80))
        draw = ImageDraw.Draw(image)
        
        try:
            font = ImageFont.truetype("arial.ttf", 10)
        except:
            font = ImageFont.load_default()
        
        # 绘制各项指标
        y_offset = 5
        line_height = 14
        
        # CPU
        cpu_text = f"CPU: {int(cpu)}%"
        draw.text((5, y_offset), cpu_text, fill=(52, 152, 219), font=font)
        y_offset += line_height
        
        # 内存
        mem_text = f"MEM: {int(memory)}%"
        draw.text((5, y_offset), mem_text, fill=(231, 76, 60), font=font)
        y_offset += line_height
        
        # 磁盘
        disk_text = f"DSK: {self._format_speed(disk_io[0] + disk_io[1])}"
        draw.text((5, y_offset), disk_text, fill=(155, 89, 182), font=font)
        y_offset += line_height
        
        # 网络
        net_text = f"NET: {self._format_speed(network[0] + network[1])}"
        draw.text((5, y_offset), net_text, fill=(46, 204, 113), font=font)
        
        return image
    
    @staticmethod
    def _format_speed(bytes_per_sec: float) -> str:
        """
        格式化速度显示
        
        Args:
            bytes_per_sec: 字节/秒
            
        Returns:
            str: 格式化后的速度字符串
        """
        if bytes_per_sec < 1024:
            return f"{int(bytes_per_sec)}B"
        elif bytes_per_sec < 1024 * 1024:
            return f"{bytes_per_sec/1024:.0f}K"
        elif bytes_per_sec < 1024 * 1024 * 1024:
            return f"{bytes_per_sec/1024/1024:.1f}M"
        else:
            return f"{bytes_per_sec/1024/1024/1024:.1f}G"


if __name__ == '__main__':
    # 测试代码
    generator = IconGenerator()
    
    # 测试CPU图标
    cpu_icon = generator.create_cpu_icon(75.5)
    cpu_icon.save('test_cpu_icon.png')
    print("CPU图标已保存为 test_cpu_icon.png")
    
    # 测试内存图标
    mem_icon = generator.create_memory_icon(60.2)
    mem_icon.save('test_mem_icon.png')
    print("内存图标已保存为 test_mem_icon.png")
    
    # 测试磁盘图标
    disk_icon = generator.create_disk_icon(1024*1024*50, 1024*1024*30)
    disk_icon.save('test_disk_icon.png')
    print("磁盘图标已保存为 test_disk_icon.png")
    
    # 测试网络图标
    net_icon = generator.create_network_icon(1024*500, 1024*1024*2)
    net_icon.save('test_net_icon.png')
    print("网络图标已保存为 test_net_icon.png")
