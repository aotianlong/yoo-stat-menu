# -*- coding: utf-8 -*-
"""
Yoo Stat Menu - Windows任务栏系统监控工具
参考 iStat Menus 功能，在Windows任务栏显示系统统计信息
"""

import pystray
from PIL import Image
import threading
import time
import sys
from system_monitor import SystemMonitor
from icon_generator import IconGenerator
import config


class SystemTrayApp:
    """系统托盘应用主类"""
    
    def __init__(self):
        """初始化应用"""
        self.monitor = SystemMonitor()
        self.icon_generator = IconGenerator(size=config.ICON_SIZE)
        
        # 托盘图标列表
        self.tray_icons = {
            'cpu': None,
            'memory': None,
            'disk': None,
            'network': None
        }
        
        # 运行标志
        self.running = True
        
        # 当前显示模式
        self.display_mode = 'cpu'  # 'cpu', 'memory', 'disk', 'network', 'combined'
        
    def create_menu(self):
        """创建右键菜单"""
        return pystray.Menu(
            pystray.MenuItem(
                "显示模式",
                pystray.Menu(
                    pystray.MenuItem(
                        "CPU使用率",
                        lambda: self.change_display_mode('cpu'),
                        checked=lambda item: self.display_mode == 'cpu'
                    ),
                    pystray.MenuItem(
                        "内存使用率",
                        lambda: self.change_display_mode('memory'),
                        checked=lambda item: self.display_mode == 'memory'
                    ),
                    pystray.MenuItem(
                        "磁盘IO速率",
                        lambda: self.change_display_mode('disk'),
                        checked=lambda item: self.display_mode == 'disk'
                    ),
                    pystray.MenuItem(
                        "网络速率",
                        lambda: self.change_display_mode('network'),
                        checked=lambda item: self.display_mode == 'network'
                    ),
                    pystray.MenuItem(
                        "组合显示",
                        lambda: self.change_display_mode('combined'),
                        checked=lambda item: self.display_mode == 'combined'
                    )
                )
            ),
            pystray.MenuItem("系统信息", self.show_system_info),
            pystray.MenuItem("刷新", self.force_refresh),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("退出", self.quit_app)
        )
    
    def change_display_mode(self, mode: str):
        """
        切换显示模式
        
        Args:
            mode: 显示模式
        """
        self.display_mode = mode
        self.force_refresh()
        
    def show_system_info(self):
        """显示系统信息对话框"""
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
        if stats['memory']['swap_total'] > 0:
            info_text += f"  交换分区: {stats['memory']['swap_percent']:.1f}% "
            info_text += f"({self.monitor.format_bytes_static(stats['memory']['swap_used'])} / "
            info_text += f"{self.monitor.format_bytes_static(stats['memory']['swap_total'])})\n"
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
        info_text += "\n"
        
        # 磁盘使用情况
        if stats['disk_usage']:
            info_text += f"【磁盘使用】\n"
            for disk in stats['disk_usage']:
                info_text += f"  {disk['device']} ({disk['mountpoint']})\n"
                info_text += f"    使用率: {disk['percent']:.1f}%\n"
                info_text += f"    总容量: {self.monitor.format_bytes_static(disk['total'])}\n"
                info_text += f"    已使用: {self.monitor.format_bytes_static(disk['used'])}\n"
                info_text += f"    可用: {self.monitor.format_bytes_static(disk['free'])}\n"
        
        print(info_text)
        
        # 在Windows上可以使用消息框显示
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, info_text, "系统信息", 0x40 | 0x0)
        except:
            # 如果失败，只在控制台打印
            pass
    
    def force_refresh(self):
        """强制刷新图标"""
        if hasattr(self, 'icon') and self.icon:
            self.update_icon()
    
    def quit_app(self):
        """退出应用"""
        self.running = False
        if hasattr(self, 'icon') and self.icon:
            self.icon.stop()
        sys.exit(0)
    
    def update_icon(self):
        """更新托盘图标"""
        try:
            stats = self.monitor.get_all_stats()
            
            # 根据显示模式生成图标
            if self.display_mode == 'cpu':
                icon_image = self.icon_generator.create_cpu_icon(stats['cpu']['usage'])
            elif self.display_mode == 'memory':
                icon_image = self.icon_generator.create_memory_icon(stats['memory']['percent'])
            elif self.display_mode == 'disk':
                icon_image = self.icon_generator.create_disk_icon(
                    stats['disk_io']['read_speed'],
                    stats['disk_io']['write_speed']
                )
            elif self.display_mode == 'network':
                icon_image = self.icon_generator.create_network_icon(
                    stats['network']['upload_speed'],
                    stats['network']['download_speed']
                )
            elif self.display_mode == 'combined':
                icon_image = self.icon_generator.create_combined_icon(
                    stats['cpu']['usage'],
                    stats['memory']['percent'],
                    (stats['disk_io']['read_speed'], stats['disk_io']['write_speed']),
                    (stats['network']['upload_speed'], stats['network']['download_speed'])
                )
            else:
                # 默认显示CPU
                icon_image = self.icon_generator.create_cpu_icon(stats['cpu']['usage'])
            
            # 更新图标
            if hasattr(self, 'icon') and self.icon:
                self.icon.icon = icon_image
                
                # 更新提示文本
                tooltip = self.generate_tooltip(stats)
                self.icon.title = tooltip
                
        except Exception as e:
            print(f"更新图标时出错: {e}")
    
    def generate_tooltip(self, stats: dict) -> str:
        """
        生成提示文本
        
        Args:
            stats: 系统统计信息
            
        Returns:
            str: 提示文本
        """
        tooltip = "Yoo Stat Menu\n"
        tooltip += f"CPU: {stats['cpu']['usage']:.1f}%\n"
        tooltip += f"内存: {stats['memory']['percent']:.1f}%\n"
        tooltip += f"磁盘: ↓{stats['disk_io']['read_speed_str']} ↑{stats['disk_io']['write_speed_str']}\n"
        tooltip += f"网络: ↓{stats['network']['download_speed_str']} ↑{stats['network']['upload_speed_str']}"
        return tooltip
    
    def monitor_loop(self):
        """监控循环（在后台线程运行）"""
        while self.running:
            try:
                self.update_icon()
                time.sleep(config.UPDATE_INTERVAL)
            except Exception as e:
                print(f"监控循环出错: {e}")
                time.sleep(config.UPDATE_INTERVAL)
    
    def run(self):
        """运行应用"""
        # 创建初始图标
        initial_image = self.icon_generator.create_icon_with_text(
            "YSM",
            config.BG_COLOR_CPU
        )
        
        # 创建托盘图标
        self.icon = pystray.Icon(
            "yoo_stat_menu",
            initial_image,
            "Yoo Stat Menu - 正在启动...",
            menu=self.create_menu()
        )
        
        # 启动监控线程
        monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        monitor_thread.start()
        
        # 运行托盘图标（阻塞）
        self.icon.run()


def main():
    """主函数"""
    print("=" * 50)
    print("Yoo Stat Menu - Windows任务栏系统监控工具")
    print("=" * 50)
    print("正在启动...")
    print(f"更新间隔: {config.UPDATE_INTERVAL} 秒")
    print("右键点击托盘图标查看菜单")
    print("=" * 50)
    
    app = SystemTrayApp()
    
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
