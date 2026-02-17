@echo off
chcp 65001 >nul
echo ════════════════════════════════════════════════════════════
echo Yoo Stat Menu - 多托盘图标版本
echo ════════════════════════════════════════════════════════════
echo.
echo 正在启动程序...
echo.
echo 特点：
echo   ✓ 模仿 iStat Menus 设计
echo   ✓ 任务栏显示 4 个独立图标
echo   ✓ CPU、内存、网络、磁盘各一个
echo   ✓ 每个图标实时更新数据
echo.
echo 请查看任务栏右下角（系统托盘）
echo 应该会看到 4 个彩色图标
echo.
echo ════════════════════════════════════════════════════════════
echo.

python main_multi_tray.py

if errorlevel 1 (
    echo.
    echo 程序运行出错！
    echo 请确保已安装所有依赖：pip install -r requirements.txt
    echo.
    pause
)
