@echo off
chcp 65001 >nul
echo ================================================
echo Yoo Stat Menu - Windows任务栏系统监控工具
echo ================================================
echo.
echo 正在启动程序...
echo.

python main.py

if errorlevel 1 (
    echo.
    echo 程序运行出错！
    echo 请确保已安装所有依赖：pip install -r requirements.txt
    echo.
    pause
)
