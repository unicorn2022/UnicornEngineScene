@echo off
setlocal
chcp 65001 >nul
title UnicornEngine - Unpack Large Scenes

cd /d "%~dp0"
python "%~dp0tools\manage_large_scenes.py" unpack %*
set "EXIT_CODE=%ERRORLEVEL%"

if "%~1"=="" pause
exit /b %EXIT_CODE%
