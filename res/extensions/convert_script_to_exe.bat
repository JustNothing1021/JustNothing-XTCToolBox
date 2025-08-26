@echo off
chcp 936
set /p current_directory= < data\current_directory
chcp 65001
cls
echo 切换路径：%current_directory%
cd %current_directory%
set script_name=script_pyversion.py 
set /p script_name=请输入需要编译的脚本（不要输入.py）：
if "%script_name%"==".py" (
	echo 神金
	pause
)
pyinstaller -F %script_name%.py -i script_icon.ico
copy dist\%script_name%.exe %script_name%.exe 
pause