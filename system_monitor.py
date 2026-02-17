# -*- coding: utf-8 -*-
"""
系统监控模块 - 获取CPU、内存、磁盘IO、网络速率等信息
"""

import psutil
import time
from typing import Dict, Tuple
import config


class SystemMonitor:
    """系统监控类"""
    
    def __init__(self):
        """初始化监控器"""
        self.last_net_io = psutil.net_io_counters()
        self.last_disk_io = psutil.disk_io_counters()
        self.last_time = time.time()
        
    def get_cpu_usage(self) -> float:
        """
        获取CPU使用率
        
        Returns:
            float: CPU使用率百分比 (0-100)
        """
        return psutil.cpu_percent(interval=0.1)
    
    def get_cpu_details(self) -> Dict:
        """
        获取CPU详细信息
        
        Returns:
            dict: CPU详细信息
        """
        cpu_freq = psutil.cpu_freq()
        cpu_count = psutil.cpu_count()
        cpu_count_logical = psutil.cpu_count(logical=True)
        per_cpu = psutil.cpu_percent(interval=0.1, percpu=True)
        
        return {
            'usage': psutil.cpu_percent(interval=0.1),
            'frequency': cpu_freq.current if cpu_freq else 0,
            'frequency_max': cpu_freq.max if cpu_freq else 0,
            'cores': cpu_count,
            'threads': cpu_count_logical,
            'per_cpu': per_cpu
        }
    
    def get_memory_usage(self) -> Dict:
        """
        获取内存使用信息
        
        Returns:
            dict: 内存使用信息
        """
        mem = psutil.virtual_memory()
        swap = psutil.swap_memory()
        
        return {
            'percent': mem.percent,
            'total': mem.total,
            'available': mem.available,
            'used': mem.used,
            'free': mem.free,
            'swap_percent': swap.percent,
            'swap_total': swap.total,
            'swap_used': swap.used,
            'swap_free': swap.free
        }
    
    def get_disk_io(self) -> Dict:
        """
        获取磁盘IO速率
        
        Returns:
            dict: 磁盘IO信息（读写速率）
        """
        current_time = time.time()
        current_disk_io = psutil.disk_io_counters()
        
        if current_disk_io is None:
            return {
                'read_speed': 0,
                'write_speed': 0,
                'read_speed_str': '0 B/s',
                'write_speed_str': '0 B/s'
            }
        
        time_delta = current_time - self.last_time
        
        if time_delta > 0:
            read_speed = (current_disk_io.read_bytes - self.last_disk_io.read_bytes) / time_delta
            write_speed = (current_disk_io.write_bytes - self.last_disk_io.write_bytes) / time_delta
        else:
            read_speed = 0
            write_speed = 0
        
        self.last_disk_io = current_disk_io
        self.last_time = current_time
        
        return {
            'read_speed': read_speed,
            'write_speed': write_speed,
            'read_speed_str': self._format_bytes(read_speed),
            'write_speed_str': self._format_bytes(write_speed),
            'read_count': current_disk_io.read_count,
            'write_count': current_disk_io.write_count
        }
    
    def get_network_speed(self) -> Dict:
        """
        获取网络速率
        
        Returns:
            dict: 网络速率信息（上传/下载）
        """
        current_time = time.time()
        current_net_io = psutil.net_io_counters()
        
        time_delta = current_time - self.last_time
        
        if time_delta > 0:
            upload_speed = (current_net_io.bytes_sent - self.last_net_io.bytes_sent) / time_delta
            download_speed = (current_net_io.bytes_recv - self.last_net_io.bytes_recv) / time_delta
        else:
            upload_speed = 0
            download_speed = 0
        
        self.last_net_io = current_net_io
        self.last_time = current_time
        
        return {
            'upload_speed': upload_speed,
            'download_speed': download_speed,
            'upload_speed_str': self._format_bytes(upload_speed),
            'download_speed_str': self._format_bytes(download_speed),
            'packets_sent': current_net_io.packets_sent,
            'packets_recv': current_net_io.packets_recv
        }
    
    def get_disk_usage(self) -> Dict:
        """
        获取磁盘使用情况
        
        Returns:
            dict: 磁盘使用信息
        """
        partitions = psutil.disk_partitions()
        disk_info = []
        
        for partition in partitions:
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disk_info.append({
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'fstype': partition.fstype,
                    'total': usage.total,
                    'used': usage.used,
                    'free': usage.free,
                    'percent': usage.percent
                })
            except PermissionError:
                continue
        
        return disk_info
    
    def get_all_stats(self) -> Dict:
        """
        获取所有系统统计信息
        
        Returns:
            dict: 所有系统信息
        """
        return {
            'cpu': self.get_cpu_details(),
            'memory': self.get_memory_usage(),
            'disk_io': self.get_disk_io(),
            'network': self.get_network_speed(),
            'disk_usage': self.get_disk_usage()
        }
    
    @staticmethod
    def _format_bytes(bytes_value: float) -> str:
        """
        格式化字节数为可读字符串
        
        Args:
            bytes_value: 字节数
            
        Returns:
            str: 格式化后的字符串
        """
        for unit in ['B/s', 'KB/s', 'MB/s', 'GB/s', 'TB/s']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB/s"
    
    @staticmethod
    def format_bytes_static(bytes_value: float) -> str:
        """
        静态方法：格式化字节数
        
        Args:
            bytes_value: 字节数
            
        Returns:
            str: 格式化后的字符串
        """
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if bytes_value < 1024.0:
                return f"{bytes_value:.2f} {unit}"
            bytes_value /= 1024.0
        return f"{bytes_value:.2f} PB"


if __name__ == '__main__':
    # 测试代码
    monitor = SystemMonitor()
    
    print("系统监控测试")
    print("=" * 50)
    
    for i in range(3):
        stats = monitor.get_all_stats()
        
        print(f"\n第 {i+1} 次采样:")
        print(f"CPU使用率: {stats['cpu']['usage']:.1f}%")
        print(f"内存使用率: {stats['memory']['percent']:.1f}%")
        print(f"磁盘读取: {stats['disk_io']['read_speed_str']}")
        print(f"磁盘写入: {stats['disk_io']['write_speed_str']}")
        print(f"网络上传: {stats['network']['upload_speed_str']}")
        print(f"网络下载: {stats['network']['download_speed_str']}")
        
        time.sleep(2)
