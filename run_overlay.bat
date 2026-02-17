@echo off
chcp 65001 >nul
echo ================================================
echo Yoo Stat Menu - 任务栏覆盖版本
echo ================================================
echo.
echo 正在启动程序...
echo 窗口会显示在屏幕左下角，任务栏上方
echo 左键拖动移动位置，右键查看菜单
echo.

python main_overlay.py

if errorlevel 1 (
    echo.
    echo 程序运行出错！
    echo 请确保已安装所有依赖：pip install -r requirements.txt
    echo.
    pause
)
