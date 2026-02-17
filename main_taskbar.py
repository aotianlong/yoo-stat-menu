# -*- coding: utf-8 -*-
"""
Yoo Stat Menu - 任务栏版本
在Windows任务栏左侧直接显示系统统计信息
"""

import tkinter as tk
from tkinter import ttk, Menu
import threading
import time
import sys
from system_monitor import SystemMonitor
import config


class TaskbarStatsApp:
    """任务栏统计应用"""
    
    def __init__(self):
        """初始化应用"""
        self.monitor = SystemMonitor()
        self.running = True
        self.display_mode = 'all'  # 'cpu', 'memory', 'disk', 'network', 'all'
        
        # 创建主窗口
        self.root = tk.Tk()
        self.setup_window()
        self.create_widgets()
        self.create_context_menu()
        
    def setup_window(self):
        """设置窗口属性"""
        # 窗口标题（会显示在任务栏）
        self.root.title("CPU:0% MEM:0% NET:0KB/s")
        
        # 设置窗口大小和位置
        window_width = 300
        window_height = 80
        
        # 获取屏幕尺寸
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # 计算窗口位置（屏幕底部中央）
        x = (screen_width - window_width) // 2
        y = screen_height - window_height - 50  # 距离底部50像素
        
        self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
        
        # 窗口属性
        self.root.attributes('-topmost', True)  # 置顶
        self.root.resizable(False, False)  # 不可调整大小
        
        # 设置窗口样式
        self.root.configure(bg='#2c3e50')
        
        # 绑定关闭事件
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
    def create_widgets(self):
        """创建界面组件"""
        # 主框架
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # CPU标签
        self.cpu_label = tk.Label(
            main_frame,
            text="CPU: 0.0%",
            font=("Segoe UI", 11, "bold"),
            fg="#3498db",
            bg="#2c3e50"
        )
        self.cpu_label.grid(row=0, column=0, sticky="w", padx=5)
        
        # 内存标签
        self.mem_label = tk.Label(
            main_frame,
            text="MEM: 0.0%",
            font=("Segoe UI", 11, "bold"),
            fg="#e74c3c",
            bg="#2c3e50"
        )
        self.mem_label.grid(row=0, column=1, sticky="w", padx=5)
        
        # 磁盘IO标签
        self.disk_label = tk.Label(
            main_frame,
            text="DISK: ↓0B/s ↑0B/s",
            font=("Segoe UI", 9),
            fg="#9b59b6",
            bg="#2c3e50"
        )
        self.disk_label.grid(row=1, column=0, columnspan=2, sticky="w", padx=5)
        
        # 网络标签
        self.net_label = tk.Label(
            main_frame,
            text="NET: ↓0B/s ↑0B/s",
            font=("Segoe UI", 9),
            fg="#2ecc71",
            bg="#2c3e50"
        )
        self.net_label.grid(row=2, column=0, columnspan=2, sticky="w", padx=5)
        
        # 绑定右键菜单
        self.root.bind("<Button-3>", self.show_context_menu)
        
    def create_context_menu(self):
        """创建右键菜单"""
        self.context_menu = Menu(self.root, tearoff=0)
        
        # 显示模式子菜单
        display_menu = Menu(self.context_menu, tearoff=0)
        display_menu.add_command(label="全部显示", command=lambda: self.change_display_mode('all'))
        display_menu.add_command(label="仅CPU", command=lambda: self.change_display_mode('cpu'))
        display_menu.add_command(label="仅内存", command=lambda: self.change_display_mode('memory'))
        display_menu.add_command(label="仅网络", command=lambda: self.change_display_mode('network'))
        
        self.context_menu.add_cascade(label="显示模式", menu=display_menu)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="系统信息", command=self.show_system_info)
        self.context_menu.add_command(label="刷新", command=self.force_refresh)
        self.context_menu.add_separator()
        
        # 窗口选项
        window_menu = Menu(self.context_menu, tearoff=0)
        window_menu.add_command(label="最小化", command=self.minimize_window)
        window_menu.add_command(label="置顶", command=self.toggle_topmost)
        
        self.context_menu.add_cascade(label="窗口", menu=window_menu)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="退出", command=self.quit_app)
        
    def show_context_menu(self, event):
        """显示右键菜单"""
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()
            
    def change_display_mode(self, mode):
        """切换显示模式"""
        self.display_mode = mode
        self.update_display()
        
    def minimize_window(self):
        """最小化窗口"""
        self.root.iconify()
        
    def toggle_topmost(self):
        """切换置顶状态"""
        current = self.root.attributes('-topmost')
        self.root.attributes('-topmost', not current)
        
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
        
        # 显示消息框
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
        
    def on_closing(self):
        """窗口关闭事件"""
        self.minimize_window()  # 最小化而不是关闭
        
    def update_display(self):
        """更新显示"""
        try:
            stats = self.monitor.get_all_stats()
            
            cpu_percent = stats['cpu']['usage']
            mem_percent = stats['memory']['percent']
            disk_read = stats['disk_io']['read_speed_str']
            disk_write = stats['disk_io']['write_speed_str']
            net_down = stats['network']['download_speed_str']
            net_up = stats['network']['upload_speed_str']
            
            # 更新标签
            self.cpu_label.config(text=f"CPU: {cpu_percent:.1f}%")
            self.mem_label.config(text=f"MEM: {mem_percent:.1f}%")
            self.disk_label.config(text=f"DISK: ↓{disk_read} ↑{disk_write}")
            self.net_label.config(text=f"NET: ↓{net_down} ↑{net_up}")
            
            # 更新窗口标题（显示在任务栏）
            if self.display_mode == 'all':
                title = f"CPU:{cpu_percent:.0f}% MEM:{mem_percent:.0f}% NET:↓{net_down}"
            elif self.display_mode == 'cpu':
                title = f"CPU: {cpu_percent:.1f}%"
            elif self.display_mode == 'memory':
                title = f"MEM: {mem_percent:.1f}%"
            elif self.display_mode == 'network':
                title = f"NET: ↓{net_down} ↑{net_up}"
            else:
                title = f"CPU:{cpu_percent:.0f}% MEM:{mem_percent:.0f}%"
                
            self.root.title(title)
            
            # 根据使用率改变颜色
            if cpu_percent >= config.WARNING_THRESHOLD_CPU:
                self.cpu_label.config(fg="#e74c3c")  # 红色警告
            else:
                self.cpu_label.config(fg="#3498db")  # 蓝色正常
                
            if mem_percent >= config.WARNING_THRESHOLD_MEMORY:
                self.mem_label.config(fg="#c0392b")  # 深红色警告
            else:
                self.mem_label.config(fg="#e74c3c")  # 红色正常
                
        except Exception as e:
            print(f"更新显示时出错: {e}")
            
    def monitor_loop(self):
        """监控循环（在后台线程运行）"""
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
    print("=" * 50)
    print("Yoo Stat Menu - 任务栏版本")
    print("=" * 50)
    print("正在启动...")
    print(f"更新间隔: {config.UPDATE_INTERVAL} 秒")
    print("窗口会显示在屏幕底部")
    print("右键点击窗口查看菜单")
    print("关闭窗口会最小化到任务栏")
    print("=" * 50)
    
    app = TaskbarStatsApp()
    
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
