@echo off
chcp 65001 >nul
echo ================================================
echo Yoo Stat Menu - 任务栏窗口版本
echo ================================================
echo.
echo 正在启动程序...
echo 窗口标题会显示在任务栏
echo 右键点击窗口查看菜单
echo.

python main_taskbar.py

if errorlevel 1 (
    echo.
    echo 程序运行出错！
    echo 请确保已安装所有依赖：pip install -r requirements.txt
    echo.
    pause
)
