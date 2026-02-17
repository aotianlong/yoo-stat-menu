# -*- coding: utf-8 -*-
"""
Yoo Stat Menu - 任务栏覆盖版本
在Windows任务栏上方显示透明悬浮窗，直接显示系统统计信息
"""

import tkinter as tk
from tkinter import Menu
import threading
import time
import sys
from system_monitor import SystemMonitor
import config


class TaskbarOverlayApp:
    """任务栏覆盖应用"""
    
    def __init__(self):
        """初始化应用"""
        self.monitor = SystemMonitor()
        self.running = True
        self.display_items = ['cpu', 'memory', 'network', 'disk']  # 显示项目
        
        # 创建主窗口
        self.root = tk.Tk()
        self.setup_window()
        self.create_widgets()
        self.create_context_menu()
        
    def setup_window(self):
        """设置窗口属性"""
        self.root.title("Yoo Stat Menu")
        
        # 窗口大小
        window_width = 400
        window_height = 40
        
        # 获取屏幕尺寸
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # 计算窗口位置（屏幕底部，任务栏上方）
        taskbar_height = 40  # Windows任务栏默认高度
        x = 10  # 距离左边10像素
        y = screen_height - taskbar_height - window_height - 5
        
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # 窗口属性
        self.root.attributes('-topmost', True)  # 置顶
        self.root.attributes('-alpha', 0.9)  # 半透明
        self.root.overrideredirect(True)  # 无边框
        
        # 设置窗口背景
        self.root.configure(bg='#2c3e50')
        
        # 绑定拖动事件
        self.root.bind('<Button-1>', self.start_move)
        self.root.bind('<B1-Motion>', self.on_move)
        self.root.bind('<Button-3>', self.show_context_menu)
        
        # 拖动相关变量
        self.x = 0
        self.y = 0
        
    def start_move(self, event):
        """开始拖动"""
        self.x = event.x
        self.y = event.y
        
    def on_move(self, event):
        """拖动窗口"""
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")
        
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        self.main_frame = tk.Frame(self.root, bg='#2c3e50')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        
        # 统计信息标签（横向排列）
        self.stats_label = tk.Label(
            self.main_frame,
            text="CPU: 0% | MEM: 0% | NET: ↓0B/s ↑0B/s | DISK: ↓0B/s ↑0B/s",
            font=("Segoe UI", 10, "bold"),
            fg="#ecf0f1",
            bg="#2c3e50",
            anchor="w"
        )
        self.stats_label.pack(fill=tk.BOTH, expand=True)
        
    def create_context_menu(self):
        """创建右键菜单"""
        self.context_menu = Menu(self.root, tearoff=0)
        
        # 显示项目子菜单
        display_menu = Menu(self.context_menu, tearoff=0)
        display_menu.add_checkbutton(label="CPU", command=lambda: self.toggle_display('cpu'))
        display_menu.add_checkbutton(label="内存", command=lambda: self.toggle_display('memory'))
        display_menu.add_checkbutton(label="网络", command=lambda: self.toggle_display('network'))
        display_menu.add_checkbutton(label="磁盘", command=lambda: self.toggle_display('disk'))
        
        self.context_menu.add_cascade(label="显示项目", menu=display_menu)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="系统信息", command=self.show_system_info)
        self.context_menu.add_command(label="刷新", command=self.force_refresh)
        self.context_menu.add_separator()
        
        # 外观选项
        appearance_menu = Menu(self.context_menu, tearoff=0)
        appearance_menu.add_command(label="增加透明度", command=lambda: self.adjust_alpha(0.1))
        appearance_menu.add_command(label="减少透明度", command=lambda: self.adjust_alpha(-0.1))
        appearance_menu.add_separator()
        appearance_menu.add_command(label="锁定位置", command=self.toggle_lock)
        
        self.context_menu.add_cascade(label="外观", menu=appearance_menu)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="退出", command=self.quit_app)
        
    def show_context_menu(self, event):
        """显示右键菜单"""
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()
            
    def toggle_display(self, item):
        """切换显示项目"""
        if item in self.display_items:
            self.display_items.remove(item)
        else:
            self.display_items.append(item)
        self.update_display()
        
    def adjust_alpha(self, delta):
        """调整透明度"""
        current = self.root.attributes('-alpha')
        new_alpha = max(0.3, min(1.0, current + delta))
        self.root.attributes('-alpha', new_alpha)
        
    def toggle_lock(self):
        """切换锁定状态"""
        # 这里可以添加锁定位置的功能
        pass
        
    def show_system_info(self):
        """显示系统信息"""
        stats = self.monitor.get_all_stats()
        
        info_text = "=" * 50 + "\n"
        info_text += "系统信息\n"
        info_text += "=" * 50 + "\n\n"
        
        info_text += f"【CPU】\n"
        info_text += f"  使用率: {stats['cpu']['usage']:.1f}%\n"
        info_text += f"  核心数: {stats['cpu']['cores']} 核心 / {stats['cpu']['threads']} 线程\n"
        if stats['cpu']['frequency'] > 0:
            info_text += f"  频率: {stats['cpu']['frequency']:.0f} MHz\n"
        info_text += "\n"
        
        info_text += f"【内存】\n"
        info_text += f"  使用率: {stats['memory']['percent']:.1f}%\n"
        info_text += f"  总容量: {self.monitor.format_bytes_static(stats['memory']['total'])}\n"
        info_text += f"  已使用: {self.monitor.format_bytes_static(stats['memory']['used'])}\n"
        info_text += "\n"
        
        info_text += f"【磁盘IO】\n"
        info_text += f"  读取: {stats['disk_io']['read_speed_str']}\n"
        info_text += f"  写入: {stats['disk_io']['write_speed_str']}\n"
        info_text += "\n"
        
        info_text += f"【网络】\n"
        info_text += f"  下载: {stats['network']['download_speed_str']}\n"
        info_text += f"  上传: {stats['network']['upload_speed_str']}\n"
        
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, info_text, "系统信息", 0x40 | 0x0)
        except:
            print(info_text)
            
    def force_refresh(self):
        """强制刷新"""
        self.update_display()
        
    def quit_app(self):
        """退出应用"""
        self.running = False
        self.root.quit()
        sys.exit(0)
        
    def update_display(self):
        """更新显示"""
        try:
            stats = self.monitor.get_all_stats()
            
            # 构建显示文本
            parts = []
            
            if 'cpu' in self.display_items:
                cpu_percent = stats['cpu']['usage']
                color_code = ""
                if cpu_percent >= config.WARNING_THRESHOLD_CPU:
                    color_code = "⚠️"
                parts.append(f"CPU: {cpu_percent:.0f}%{color_code}")
                
            if 'memory' in self.display_items:
                mem_percent = stats['memory']['percent']
                color_code = ""
                if mem_percent >= config.WARNING_THRESHOLD_MEMORY:
                    color_code = "⚠️"
                parts.append(f"MEM: {mem_percent:.0f}%{color_code}")
                
            if 'network' in self.display_items:
                net_down = stats['network']['download_speed_str']
                net_up = stats['network']['upload_speed_str']
                parts.append(f"NET: ↓{net_down} ↑{net_up}")
                
            if 'disk' in self.display_items:
                disk_read = stats['disk_io']['read_speed_str']
                disk_write = stats['disk_io']['write_speed_str']
                parts.append(f"DISK: ↓{disk_read} ↑{disk_write}")
            
            # 更新标签
            display_text = " | ".join(parts) if parts else "无显示项目"
            self.stats_label.config(text=display_text)
            
        except Exception as e:
            print(f"更新显示时出错: {e}")
            
    def monitor_loop(self):
        """监控循环"""
        while self.running:
            try:
                self.update_display()
                time.sleep(config.UPDATE_INTERVAL)
            except Exception as e:
                print(f"监控循环出错: {e}")
                time.sleep(config.UPDATE_INTERVAL)
                
    def run(self):
        """运行应用"""
        # 启动监控线程
        monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        monitor_thread.start()
        
        # 运行主循环
        self.root.mainloop()


def main():
    """主函数"""
    print("=" * 60)
    print("Yoo Stat Menu - 任务栏覆盖版本")
    print("=" * 60)
    print("正在启动...")
    print(f"更新间隔: {config.UPDATE_INTERVAL} 秒")
    print("")
    print("使用说明：")
    print("  - 窗口会显示在屏幕左下角，任务栏上方")
    print("  - 左键拖动可以移动窗口位置")
    print("  - 右键点击查看菜单选项")
    print("  - 可以自定义显示项目和透明度")
    print("=" * 60)
    
    app = TaskbarOverlayApp()
    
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
