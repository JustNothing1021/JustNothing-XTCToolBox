@echo off
chcp 65001
cls
adb wait-for-device push test.sh /data/local/tmp/ >nul 2>&1
adb shell chmod 0775 /data/local/tmp/test.sh
adb shell sh /data/local/tmp/test.sh 
adb shell rm /data/local/tmp/test.sh 
echo 程序退出（按任意键继续）
pause >nul 