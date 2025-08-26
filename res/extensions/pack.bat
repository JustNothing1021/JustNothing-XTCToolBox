@echo off
chcp 936
set /p current_directory= < data\current_directory
chcp 65001
cls
echo 切换路径：%current_directory%
cd %current_directory%
echo 生成spec......
pyi-makespec -F -w -i script_icon.ico main.py