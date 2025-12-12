@echo off
cd /d "%~dp0"
title Tối Ưu Hiệu Suất Windows Pro (Tiếng Việt)
color 0A

net session >nul 2>&1
if %errorLevel% neq 0 (
    echo [LỖI] Vui lòng chạy với quyền Administrator!
    echo Chuột phải vào file này và chọn "Run as Administrator"
    pause
    exit /b 1
)

echo Đang khởi động Tối Ưu Hiệu Suất Windows Pro (Tiếng Việt)...
python main.py --vi

if %errorLevel% neq 0 (
    echo [LỖI] Không thể khởi động! Chạy cai_dat.bat trước.
    pause
)
