:: 请求管理员权限
>nul 2>&1 "%SYSTEMROOT%\system32\cacls.exe" "%SYSTEMROOT%\system32\config\system"
if '%errorlevel%' NEQ '0' (
    echo 正在请求管理员权限...
    goto UACPrompt
) else ( goto gotAdmin )

:UACPrompt
echo Set UAC = CreateObject^("Shell.Application"^) > "%temp%\getadmin.vbs"
echo UAC.ShellExecute "%~s0", "", "", "runas", 1 >> "%temp%\getadmin.vbs"
"%temp%\getadmin.vbs"
exit /B

:gotAdmin
if exist "%temp%\getadmin.vbs" ( del "%temp%\getadmin.vbs" )
pushd "%CD%"
CD /D "%~dp0"

@echo off
REM ==================================
REM 启动顺序：1. Nginx → 2. Waitress
REM 需根据实际路径修改 NGINX_PATH
REM ==================================

REM 配置区域（需手动修改）
set "NGINX_PATH=D:\DevEnv\nginx-1.25.4"  REM 修改为你的 Nginx 安装路径
set "PORT=8000"            REM Waitress 监听端口（需与 Nginx 配置一致）

REM 启动 Nginx（后台运行）
echo 正在启动 Nginx...
start "" "%NGINX_PATH%\nginx.exe"

REM 等待 Nginx 初始化（可选，根据实际情况调整时间）
timeout /t 5 /nobreak > nul

REM 验证 Nginx 是否运行（可选检查）
tasklist /fi "imagename eq nginx.exe" | findstr /i "nginx.exe" > nul
if %errorlevel% neq 0 (
    echo 错误：Nginx 启动失败！
    pause
    exit /b 1
)

REM 自定义窗口标题
title res.hytems.com服务 (Port 8000)

REM 激活虚拟环境（如果使用）
call "D:\DevEnv\nginx-1.25.4\html\DjangoFileManagementSystem\.venv\Scripts\activate.bat"

REM 启动 Waitress 服务器
echo 正在启动 Waitress 服务器（端口 %PORT%）...
waitress-serve --threads=100 --port=%PORT% fileserver.wsgi:application

REM 将输出重定向到日志文件
waitress-serve --threads=100 --port=8000 fileserver.wsgi:application > waitress.log 2>&1

REM 保持窗口打开（调试用，生产环境可删除）
pause