# _locals为当前本地变量，_globals为当前全局变量

def exec_speed_test(testtimes:int=100, sendoutput:bool=True):
    "执行命令的速度测试，可以指定执行次数和是否输出，返回执行一次命令的毫秒数"
    starttime=time.time()
    write_log(SCRIPT_FILE_NAME,pid,0,"execspeedtest:开始测试，时间戳为%s"%(starttime))
    for __count in range(testtimes):
        run_command("adb devices")
        nowtime=get_time()
        if sendoutput==True:print("帧时间",nowtime)
    exectime=time.time()-starttime
    commandtime=round(exectime/testtimes,8)
    write_log(SCRIPT_FILE_NAME,pid,0,"execspeedtest:完成测试，共用时%s秒（%s秒/次）"%(exectime,commandtime))
    if sendoutput==True:console.print(f"{info_color}执行",testtimes,"次耗费的时间：",exectime,"秒")
    if sendoutput==True:console.print(f"{info_color}平均速度：",commandtime,"秒/次")
    return commandtime*1000
