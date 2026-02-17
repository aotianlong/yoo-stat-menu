# Yoo Stat Menu

一个用于Windows任务栏的系统监控工具，参考 iStat Menus 设计，实时显示系统统计信息。

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 功能特性

✨ **实时监控**
- 🖥️ CPU使用率 - 实时显示处理器使用情况
- 💾 内存使用率 - 监控RAM和交换分区使用情况
- 💿 磁盘IO速率 - 显示磁盘读写速度
- 🌐 网络速率 - 监控上传/下载速度
- 📊 多种显示模式 - 单项显示或组合显示

✨ **用户友好**
- 🎨 彩色图标 - 不同指标使用不同颜色
- ⚠️ 智能警告 - 高负载时自动变色提醒
- 📋 详细信息 - 右键查看完整系统信息
- ⚙️ 可配置 - 自定义更新间隔和显示选项

## 截图

（任务栏图标会实时显示系统统计信息）

## 系统要求

- Windows 10/11
- Python 3.7 或更高版本

## 安装步骤

### 1. 克隆或下载项目

```bash
git clone https://github.com/yourusername/yoo-stat-menu.git
cd yoo-stat-menu
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

依赖包说明：
- `psutil` - 系统和进程工具库，用于获取系统信息
- `pystray` - 系统托盘图标库
- `Pillow` - Python图像处理库，用于生成图标

### 3. 运行程序

```bash
python main.py
```

## 使用说明

### 启动程序

运行 `main.py` 后，程序会在Windows任务栏系统托盘区域显示一个图标。

### 切换显示模式

右键点击托盘图标，选择"显示模式"，可以切换不同的显示内容：

- **CPU使用率** - 显示CPU使用百分比
- **内存使用率** - 显示内存使用百分比
- **磁盘IO速率** - 显示磁盘读写速度
- **网络速率** - 显示网络上传/下载速度
- **组合显示** - 在一个图标中显示所有信息

### 查看详细信息

右键点击托盘图标，选择"系统信息"，会弹出窗口显示详细的系统统计信息，包括：

- CPU详细信息（核心数、频率、使用率等）
- 内存详细信息（总容量、已使用、可用等）
- 磁盘IO详细信息（读写速度、操作次数等）
- 网络详细信息（上传/下载速度、数据包统计等）
- 所有磁盘分区的使用情况

### 鼠标悬停提示

将鼠标悬停在托盘图标上，会显示简要的系统信息提示。

## 配置选项

编辑 `config.py` 文件可以自定义以下选项：

```python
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
```

## 项目结构

```
yoo-stat-menu/
│
├── main.py              # 主程序入口
├── system_monitor.py    # 系统监控模块
├── icon_generator.py    # 图标生成模块
├── config.py           # 配置文件
├── requirements.txt    # Python依赖
└── README.md          # 项目说明
```

## 模块说明

### main.py
主程序文件，包含系统托盘应用的核心逻辑：
- 创建和管理系统托盘图标
- 处理用户交互（右键菜单）
- 定时更新图标显示
- 显示系统信息对话框

### system_monitor.py
系统监控模块，负责收集系统信息：
- CPU使用率和详细信息
- 内存使用情况
- 磁盘IO速率
- 网络上传/下载速度
- 磁盘分区使用情况

### icon_generator.py
图标生成模块，动态创建托盘图标：
- 生成带文字的彩色图标
- 根据系统负载调整颜色
- 支持多种显示模式
- 格式化速率显示

### config.py
配置文件，包含所有可自定义的选项：
- 更新间隔
- 图标样式
- 颜色方案
- 警告阈值

## 开发和测试

### 测试系统监控模块

```bash
python system_monitor.py
```

### 测试图标生成模块

```bash
python icon_generator.py
```

这会生成测试图标文件到当前目录。

## 开机自启动（可选）

### 方法1：添加到启动文件夹

1. 按 `Win + R`，输入 `shell:startup`
2. 创建 `main.py` 的快捷方式到此文件夹
3. 修改快捷方式属性，设置"运行方式"为"最小化"

### 方法2：使用任务计划程序

1. 打开"任务计划程序"
2. 创建基本任务
3. 设置触发器为"登录时"
4. 操作选择"启动程序"，浏览到 `python.exe` 和 `main.py`

### 方法3：创建Windows服务（高级）

可以使用 `pywin32` 或 `nssm` 将程序注册为Windows服务。

## 性能优化

- 默认更新间隔为2秒，可根据需要调整
- 使用后台线程进行监控，不阻塞主界面
- 图标生成经过优化，CPU占用极低
- 内存占用通常在20-30MB之间

## 故障排除

### 图标不显示
- 检查是否安装了所有依赖：`pip install -r requirements.txt`
- 确保Python版本 >= 3.7

### 权限错误
- 某些系统信息需要管理员权限
- 尝试以管理员身份运行

### 字体显示问题
- 程序会自动尝试使用系统字体（Arial、Segoe UI）
- 如果都不可用，会使用默认字体

### 高DPI显示问题
- 如果图标显示模糊，可以在 `config.py` 中增加 `ICON_SIZE`

## 未来计划

- [ ] 支持更多系统指标（GPU、温度等）
- [ ] 添加历史数据图表
- [ ] 支持自定义主题
- [ ] 添加通知功能
- [ ] 支持导出统计数据
- [ ] 多语言支持

## 贡献

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 致谢

本项目受 [iStat Menus](https://bjango.com/mac/istatmenus/) 启发。

## 联系方式

如有问题或建议，请提交Issue。

---

**享受实时系统监控！** 🚀
