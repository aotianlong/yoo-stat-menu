@echo off
chcp 65001 >nul
cls
echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║          Yoo Stat Menu - 启动选择器                       ║
echo ╚════════════════════════════════════════════════════════════╝
echo.
echo 请选择要运行的版本：
echo.
echo   [1] 任务栏窗口版本 ⭐ 推荐
echo       → 在任务栏左侧直接显示系统信息
echo       → 窗口标题实时更新
echo       → 可最小化到任务栏
echo.
echo   [2] 悬浮覆盖版本
echo       → 屏幕左下角显示半透明悬浮条
echo       → 可拖动到任意位置
echo       → 信息始终可见
echo.
echo   [3] 多托盘图标版本 ⭐ 像 iStat Menus
echo       → 任务栏显示4个独立图标
echo       → CPU、内存、网络、磁盘各一个
echo       → 每个图标实时显示数据
echo.
echo   [4] 系统托盘版本（单图标）
echo       → 显示在系统托盘（右下角）
echo       → 单个彩色图标
echo       → 鼠标悬停查看详情
echo.
echo   [0] 退出
echo.
echo ════════════════════════════════════════════════════════════
echo.

set /p choice="请输入选项 (0-4): "

if "%choice%"=="1" (
    echo.
    echo 正在启动任务栏窗口版本...
    echo.
    python main_taskbar.py
    goto end
)

if "%choice%"=="2" (
    echo.
    echo 正在启动悬浮覆盖版本...
    echo.
    python main_overlay.py
    goto end
)

if "%choice%"=="3" (
    echo.
    echo 正在启动多托盘图标版本...
    echo 请查看任务栏右下角，会有4个图标
    echo.
    python main_multi_tray.py
    goto end
)

if "%choice%"=="4" (
    echo.
    echo 正在启动系统托盘版本（单图标）...
    echo.
    python main.py
    goto end
)

if "%choice%"=="0" (
    echo.
    echo 再见！
    timeout /t 1 >nul
    exit
)

echo.
echo 无效的选项！
pause
goto :eof

:end
if errorlevel 1 (
    echo.
    echo ════════════════════════════════════════════════════════════
    echo 程序运行出错！
    echo.
    echo 可能的原因：
    echo   1. 未安装依赖包
    echo   2. Python版本不兼容
    echo.
    echo 解决方法：
    echo   运行 install.bat 安装依赖
    echo ════════════════════════════════════════════════════════════
    echo.
    pause
)
