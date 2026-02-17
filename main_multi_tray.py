# -*- coding: utf-8 -*-
"""
Yoo Stat Menu - 多托盘图标版本
模仿 iStat Menus，在任务栏显示多个独立的统计图标
每个指标（CPU、内存、网络、磁盘）都有自己的托盘图标
"""

import pystray
from PIL import Image, ImageDraw, ImageFont
import threading
import time
import sys
from system_monitor import SystemMonitor
from icon_generator import IconGenerator
import config


class MultiTrayApp:
    """多托盘图标应用"""
    
    def __init__(self):
        """初始化应用"""
        self.monitor = SystemMonitor()
        self.icon_generator = IconGenerator(size=config.ICON_SIZE)
        
        # 托盘图标字典
        self.icons = {}
        
        # 运行标志
        self.running = True
        
        # 显示开关
        self.show_cpu = True
        self.show_memory = True
        self.show_network = True
        self.show_disk = True
        
    def create_small_icon_with_text(self, text: str, bg_color: tuple, size=64) -> Image.Image:
        """
        创建小图标
        
        Args:
            text: 显示文字
            bg_color: 背景颜色
            size: 图标尺寸
            
        Returns:
            PIL.Image: 图标
        """
        image = Image.new('RGB', (size, size), bg_color)
        draw = ImageDraw.Draw(image)
        
        # 使用更小的字体
        try:
            font = ImageFont.truetype("arial.ttf", 10)
        except:
            try:
                font = ImageFont.truetype("segoeui.ttf", 10)
            except:
                font = ImageFont.load_default()
        
        # 计算文字位置（居中）
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        position = (
            (size - text_width) // 2,
            (size - text_height) // 2
        )
        
        # 绘制文字
        draw.text(position, text, fill=(255, 255, 255), font=font)
        
        return image
    
    def create_cpu_menu(self):
        """创建CPU菜单"""
        return pystray.Menu(
            pystray.MenuItem("CPU监控", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("系统信息", self.show_system_info),
            pystray.MenuItem("刷新", self.force_refresh),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("隐藏此图标", lambda: self.toggle_icon('cpu')),
            pystray.MenuItem("退出所有", self.quit_app)
        )
    
    def create_memory_menu(self):
        """创建内存菜单"""
        return pystray.Menu(
            pystray.MenuItem("内存监控", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("系统信息", self.show_system_info),
            pystray.MenuItem("刷新", self.force_refresh),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("隐藏此图标", lambda: self.toggle_icon('memory')),
            pystray.MenuItem("退出所有", self.quit_app)
        )
    
    def create_network_menu(self):
        """创建网络菜单"""
        return pystray.Menu(
            pystray.MenuItem("网络监控", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("系统信息", self.show_system_info),
            pystray.MenuItem("刷新", self.force_refresh),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("隐藏此图标", lambda: self.toggle_icon('network')),
            pystray.MenuItem("退出所有", self.quit_app)
        )
    
    def create_disk_menu(self):
        """创建磁盘菜单"""
        return pystray.Menu(
            pystray.MenuItem("磁盘IO监控", None, enabled=False),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("系统信息", self.show_system_info),
            pystray.MenuItem("刷新", self.force_refresh),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("隐藏此图标", lambda: self.toggle_icon('disk')),
            pystray.MenuItem("退出所有", self.quit_app)
        )
    
    def toggle_icon(self, icon_name):
        """切换图标显示"""
        if icon_name == 'cpu':
            self.show_cpu = not self.show_cpu
            if not self.show_cpu and 'cpu' in self.icons:
                self.icons['cpu'].stop()
        elif icon_name == 'memory':
            self.show_memory = not self.show_memory
            if not self.show_memory and 'memory' in self.icons:
                self.icons['memory'].stop()
        elif icon_name == 'network':
            self.show_network = not self.show_network
            if not self.show_network and 'network' in self.icons:
                self.icons['network'].stop()
        elif icon_name == 'disk':
            self.show_disk = not self.show_disk
            if not self.show_disk and 'disk' in self.icons:
                self.icons['disk'].stop()
    
    def show_system_info(self):
        """显示系统信息"""
        stats = self.monitor.get_all_stats()
        
        info_text = "=" * 50 + "\n"
        info_text += "系统信息\n"
        info_text += "=" * 50 + "\n\n"
        
        # CPU信息
        info_text += f"【CPU】\n"
        info_text += f"  使用率: {stats['cpu']['usage']:.1f}%\n"
        info_text += f"  核心数: {stats['cpu']['cores']} 核心 / {stats['cpu']['threads']} 线程\n"
        if stats['cpu']['frequency'] > 0:
            info_text += f"  频率: {stats['cpu']['frequency']:.0f} MHz\n"
        info_text += "\n"
        
        # 内存信息
        info_text += f"【内存】\n"
        info_text += f"  使用率: {stats['memory']['percent']:.1f}%\n"
        info_text += f"  总容量: {self.monitor.format_bytes_static(stats['memory']['total'])}\n"
        info_text += f"  已使用: {self.monitor.format_bytes_static(stats['memory']['used'])}\n"
        info_text += f"  可用: {self.monitor.format_bytes_static(stats['memory']['available'])}\n"
        info_text += "\n"
        
        # 磁盘IO信息
        info_text += f"【磁盘IO】\n"
        info_text += f"  读取速度: {stats['disk_io']['read_speed_str']}\n"
        info_text += f"  写入速度: {stats['disk_io']['write_speed_str']}\n"
        info_text += "\n"
        
        # 网络信息
        info_text += f"【网络】\n"
        info_text += f"  下载速度: {stats['network']['download_speed_str']}\n"
        info_text += f"  上传速度: {stats['network']['upload_speed_str']}\n"
        
        print(info_text)
        
        # 显示消息框
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, info_text, "系统信息", 0x40 | 0x0)
        except:
            pass
    
    def force_refresh(self):
        """强制刷新"""
        self.update_icons()
    
    def quit_app(self):
        """退出应用"""
        self.running = False
        
        # 停止所有图标
        for icon in self.icons.values():
            try:
                icon.stop()
            except:
                pass
        
        sys.exit(0)
    
    def update_icons(self):
        """更新所有图标"""
        try:
            stats = self.monitor.get_all_stats()
            
            # 更新CPU图标
            if self.show_cpu and 'cpu' in self.icons:
                cpu_percent = stats['cpu']['usage']
                cpu_text = f"{int(cpu_percent)}%"
                
                if cpu_percent >= config.WARNING_THRESHOLD_CPU:
                    bg_color = (231, 76, 60)  # 红色警告
                else:
                    bg_color = config.BG_COLOR_CPU
                
                cpu_icon = self.create_small_icon_with_text(cpu_text, bg_color)
                self.icons['cpu'].icon = cpu_icon
                self.icons['cpu'].title = f"CPU: {cpu_percent:.1f}%"
            
            # 更新内存图标
            if self.show_memory and 'memory' in self.icons:
                mem_percent = stats['memory']['percent']
                mem_text = f"{int(mem_percent)}%"
                
                if mem_percent >= config.WARNING_THRESHOLD_MEMORY:
                    bg_color = (192, 57, 43)  # 深红色警告
                else:
                    bg_color = config.BG_COLOR_MEMORY
                
                mem_icon = self.create_small_icon_with_text(mem_text, bg_color)
                self.icons['memory'].icon = mem_icon
                self.icons['memory'].title = f"内存: {mem_percent:.1f}%"
            
            # 更新网络图标
            if self.show_network and 'network' in self.icons:
                net_down = stats['network']['download_speed']
                net_up = stats['network']['upload_speed']
                
                # 显示总速度
                total_speed = net_down + net_up
                if total_speed < 1024:
                    net_text = f"{int(total_speed)}B"
                elif total_speed < 1024 * 1024:
                    net_text = f"{total_speed/1024:.0f}K"
                elif total_speed < 1024 * 1024 * 1024:
                    net_text = f"{total_speed/1024/1024:.1f}M"
                else:
                    net_text = f"{total_speed/1024/1024/1024:.1f}G"
                
                net_icon = self.create_small_icon_with_text(net_text, config.BG_COLOR_NETWORK)
                self.icons['network'].icon = net_icon
                self.icons['network'].title = f"网络: ↓{stats['network']['download_speed_str']} ↑{stats['network']['upload_speed_str']}"
            
            # 更新磁盘图标
            if self.show_disk and 'disk' in self.icons:
                disk_read = stats['disk_io']['read_speed']
                disk_write = stats['disk_io']['write_speed']
                
                # 显示总IO速度
                total_io = disk_read + disk_write
                if total_io < 1024:
                    disk_text = f"{int(total_io)}B"
                elif total_io < 1024 * 1024:
                    disk_text = f"{total_io/1024:.0f}K"
                elif total_io < 1024 * 1024 * 1024:
                    disk_text = f"{total_io/1024/1024:.1f}M"
                else:
                    disk_text = f"{total_io/1024/1024/1024:.1f}G"
                
                disk_icon = self.create_small_icon_with_text(disk_text, config.BG_COLOR_DISK)
                self.icons['disk'].icon = disk_icon
                self.icons['disk'].title = f"磁盘: ↓{stats['disk_io']['read_speed_str']} ↑{stats['disk_io']['write_speed_str']}"
                
        except Exception as e:
            print(f"更新图标时出错: {e}")
    
    def monitor_loop(self):
        """监控循环"""
        while self.running:
            try:
                self.update_icons()
                time.sleep(config.UPDATE_INTERVAL)
            except Exception as e:
                print(f"监控循环出错: {e}")
                time.sleep(config.UPDATE_INTERVAL)
    
    def run_icon(self, icon_name, icon_obj, menu):
        """运行单个图标"""
        icon_obj.run()
    
    def run(self):
        """运行应用"""
        print("正在创建托盘图标...")
        
        # 创建初始图标
        initial_cpu = self.create_small_icon_with_text("CPU", config.BG_COLOR_CPU)
        initial_mem = self.create_small_icon_with_text("MEM", config.BG_COLOR_MEMORY)
        initial_net = self.create_small_icon_with_text("NET", config.BG_COLOR_NETWORK)
        initial_disk = self.create_small_icon_with_text("DSK", config.BG_COLOR_DISK)
        
        # 创建CPU图标
        if self.show_cpu:
            self.icons['cpu'] = pystray.Icon(
                "yoo_stat_cpu",
                initial_cpu,
                "CPU监控",
                menu=self.create_cpu_menu()
            )
        
        # 创建内存图标
        if self.show_memory:
            self.icons['memory'] = pystray.Icon(
                "yoo_stat_memory",
                initial_mem,
                "内存监控",
                menu=self.create_memory_menu()
            )
        
        # 创建网络图标
        if self.show_network:
            self.icons['network'] = pystray.Icon(
                "yoo_stat_network",
                initial_net,
                "网络监控",
                menu=self.create_network_menu()
            )
        
        # 创建磁盘图标
        if self.show_disk:
            self.icons['disk'] = pystray.Icon(
                "yoo_stat_disk",
                initial_disk,
                "磁盘IO监控",
                menu=self.create_disk_menu()
            )
        
        print(f"已创建 {len(self.icons)} 个托盘图标")
        
        # 启动监控线程
        monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        monitor_thread.start()
        print("监控线程已启动")
        
        # 为每个图标创建独立线程
        icon_threads = []
        for name, icon in self.icons.items():
            thread = threading.Thread(
                target=self.run_icon,
                args=(name, icon, None),
                daemon=True
            )
            thread.start()
            icon_threads.append(thread)
            print(f"图标 {name} 已启动")
        
        print("所有图标已启动！")
        print("查看任务栏右下角，应该有4个图标")
        
        # 保持主线程运行
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n正在退出...")
            self.quit_app()


def main():
    """主函数"""
    print("=" * 60)
    print("Yoo Stat Menu - 多托盘图标版本")
    print("=" * 60)
    print("正在启动...")
    print(f"更新间隔: {config.UPDATE_INTERVAL} 秒")
    print("")
    print("特点：")
    print("  - 模仿 iStat Menus 设计")
    print("  - 在任务栏显示4个独立图标")
    print("  - CPU、内存、网络、磁盘各一个图标")
    print("  - 每个图标独立显示实时数据")
    print("  - 右键点击任意图标查看菜单")
    print("=" * 60)
    print("")
    
    app = MultiTrayApp()
    
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n正在退出...")
        app.quit_app()
    except Exception as e:
        print(f"程序运行出错: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
