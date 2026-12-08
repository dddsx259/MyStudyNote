@echo off
setlocal enabledelayedexpansion

:: 设置源目录和目标目录
set SRC_DIR=.\61b-textbook
set DEST_DIR=.\61b-textbook-pdf

:: 创建目标目录（如果不存在）
if not exist "%DEST_DIR%" mkdir "%DEST_DIR%"

:: 遍历源目录中的所有 .md 文件
for /r "%SRC_DIR%" %%f in (*.md) do (
    :: 获取相对路径
    set "rel_path=%%~pf"
    set "rel_path=!rel_path:%SRC_DIR%\=!"
    
    :: 创建对应的输出目录结构
    set "output_dir=%DEST_DIR%\!rel_path!"
    if not exist "!output_dir!" mkdir "!output_dir!"
    
    :: 输出文件名
    set "output_file=!output_dir!\%%~nf.pdf"
    
    :: 使用 pandoc 转换
    pandoc "%%f" -o "!output_file!"
)

endlocal
pause