@echo off
chcp 65001 >nul
echo ================================================
echo Yoo Stat Menu - 安装脚本
echo ================================================
echo.

echo [1/3] 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到Python！
    echo 请先安装Python 3.7或更高版本
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

python --version
echo Python环境检查通过！
echo.

echo [2/3] 安装依赖包...
pip install -r requirements.txt
if errorlevel 1 (
    echo 错误：依赖包安装失败！
    pause
    exit /b 1
)
echo.

echo [3/3] 测试系统监控模块...
python system_monitor.py
if errorlevel 1 (
    echo 警告：系统监控模块测试失败
    echo 但您仍然可以尝试运行主程序
)
echo.

echo ================================================
echo 安装完成！
echo ================================================
echo.
echo 使用方法：
echo   1. 双击 run.bat 启动程序
echo   2. 或者运行命令：python main.py
echo.
echo 程序将在任务栏显示系统监控图标
echo 右键点击图标可以查看更多选项
echo.
pause
