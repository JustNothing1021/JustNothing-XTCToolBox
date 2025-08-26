curl -o output.txt https://worldtimeapi.org/api/timezone/utc/ -s
for /f %%i in ('busybox cut -d """ output.txt -f 23') do set utc=%%i
set utc=%utc:~0,-1%
set utc=%utc:~1,114514%
echo %utc%
