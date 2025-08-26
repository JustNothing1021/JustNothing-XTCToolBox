# -*- coding: UTF-8 -*- 

# 。。没什么别的要求，格式写好看点就行
# 最好避免使用from ... import ... 一类的东西，可能会出现找不到文件的情况（指在编译成exe的时候）

# 因为我是一边编写一边学的，所以前后的水平断层会有点大，就比如说后面有的用的是函数但前面就单纯是用手敲的代码
# 况且我现在c++刚学完，Java还在学，所以只能用这种优化不怎么好但比较简单的语言了
# 就是很简单的运行命令，也没必要用什么高大上的东西吧。。

# （编译器有的时候如果变量没写类型声明就不会有提示，所以有些变量会写莫名其妙的声明，因为我有强迫症）



""" 
啥也不是的工具箱的基层脚本。 \n
"""

import math, cmath, sysconfig, os, subprocess as subp, winsound, time, tkinter as tk, random, socket, traceback

import http, ftplib, sys, shutil, re, typing


# 这里是默认配置

global options, logpath, inputmsg, logging, windowcharwidth, debugmode, showeditor, showskillcontent
global showstartcompletedpercent, firststart, lastupdate, versionname, preloadtips, enablecoloredtext
global startwithadmin, adbserverport, BASE_OPTIONS, menuloadanimation

options = BASE_OPTIONS =   {'debugmode': False,
                            'showskillcontent': True,
                            'logging': True, 
                            'firststart': True, 
                            'lastupdate': '2024/05/20_13:25:12', 
                            'versionname': '1.1.5', 
                            'showstartcompletedpercent': True, 
                            'showeditor': True, 
                            'preloadtips': False, 
                            'furtherstartinformation': True, 
                            'startwithadmin': False, 
                            'menuloadanimation': False,
                            'checkfiles': False,
                            'adbseverport': 5037}


debugmode = False                     # debug模式，基本废置了
showskillcontent = False              # debug模式的一个附属项，没什么用
logging = True                        # 记录日志
firststart = True                     # 首次启动
lastupdate = "2024/05/20_13:25:12"    # 最近更新时间
versionname = "1.1.5"                 # 版本号
showstartcompletedpercent = True      # 显示加载动画
showeditor = True                     # 显示你知道吗的作者
preloadtips = False                   # 在启动时加载提示文本
startwithadmin = False                # 带管理员启动
enablecoloredtext = True              # 自动开启带色文字
menuloadanimation = True              # 是否在加载窗口时进行动画
adbserverport = 5037                  # ADB服务所在的端口号
windowcharwidth = 70                  # 窗口宽度（单位为字符数量）


# 需要用户设置的配置

global defaultcolor, noflashlight

defaultcolor = "07"
noflashlight = True

# 这是工具箱的配置（不要乱改哈）
 
global options_file_name, adb_port, B_in_1KB, KB_in_1MB, MB_in_1GB, script_filename
global on_running_code_page, default_code_page, encoding_name, extension_path, data_path, data_setting_path
global cache_path, menu_anim_delay, loglevel_filepath, startedtimes



script_filename = sys.argv[0].split("\\")[-1]                   # 工具箱的文件的名字
options_file_name = "options_python.ini"                        # 工具箱配置文件的名字
cache_path = "cache"                                            # 缓存文件夹的位置
data_path = "data"                                              # 数据文件夹的位置
data_setting_path = "%s\\defaultsettings_pyversion"%data_path   # 默认设置的配置文件夹的位置
extension_path = "extensions"                                   # 拓展包文件夹的位置
adb_port = 5555                                                 # 工具箱默认重启手表无线连接的端口号
startedtimes = 1.00                                             # 启动次数
B_in_1KB  = 1024                                                # 1KB等于多少B
KB_in_1MB = 1024                                                # 1MB等于多少KB
MB_in_1GB = 1024                                                # 1GB等于多少MB
menu_anim_delay = 0                                             # 加载动画的延迟
on_running_code_page = 936                                      # 代码页
default_code_page = 936                                         # 默认的代码页
encoding_name = {936: "gbk",65001: "utf-8"}                     # 代码页的解码名称
inputmsg:str                                                    # 存储输入内容的变量

loglevel_filepath = f"{data_setting_path}\\logging\\logging_level.txt"




# 这里是特殊配置

global cecho_not_exist, cant_use_install_edxposed, loadedspecialtips, adb_features_broken, fh_features_broken, tips
global basic_features_broken, running_on_win11, special_events, checkfiles, number_of_skills, tip_file_missed, loaded_tips
global checkfiles_nextstart

cecho_not_exist = False            # cecho(一个输出有色文字的命令拓展)不存在时为True
tips = {}                          # 存储提示文本的字典
checkfiles = True                  # 本次启动需要检查文件  
cant_use_install_edxposed = False  # 无法使用一键安装xposed
loadedspecialtips = False          # 加载了特殊提示
adb_features_broken   = False      # adb功能损坏
fh_features_broken    = False      # 刷机功能损坏
basic_features_broken = False      # 基础功能损坏
running_on_win11 = False           # 在WIN11上运行（自动识别）
special_events:list = []           # 此次启动的特殊事件
number_of_skills = 0               # 小提示的数量
tip_file_missed = False            # 小提示文件丢失了
loaded_tips = False                # 已经加载过了提示文本   
checkfiles_nextstart = False       # 下次启动会检查文件


# 这些是在执行命令时要特别加的前/后缀

global adb_desired_device_sn, cmd_environment_variables

adb_desired_device_sn = ""            # 如果指定了连接某一个设备就会更改，比如 -s 127.0.0.1:1145
cmd_environment_variables:dict = {}   # cmd的环境变量



# 这些是需要读取的配置

global script_PID, current_directory, output

script_PID = os.getpid()
current_directory = subp.getoutput("echo %cd%") # 用系统命令判断当前路径
output = ""                                     # 记录输出用的

# 这些我需要用到的东西（反正可能用不着）

global support_error_desc


# 在程序爆炸时使用的


support_error_desc:dict =  {"KeyError":"没有寻找到指定的键（说白了就是key，不知道怎么翻译才合理）",
                            "TabError":"脚本编写时缩进错误（？", 
                            "NameError":"未寻找到指定名称的目标",
                            "TypeError":"参数的类型对应不正确", 
                            "ValueError":"参数的值/类型不正确",
                            "IndexError":"某个请求超出了所请求的序列的范围", 
                            "BufferError":"缓冲器出现错误", 
                            "EOFError":"在读取文件时遇到异常终止",
                            "ImportError":"导入模块时出现错误（？？？",
                            "MemoryError":"内存不够了", 
                            "SyntaxError":"语法错误（？？", 
                            "SystemError":"Python的解释器出错了（建议把traceback扔给官方）", 
                            "RuntimeError":"未知的运行错误",
                            "KeyboardInterrupt":"脚本被crtl+c强制终止了",
                            "%s.script.exceptions.functions.OptionModificationError"%__name__:"脚本内部修改配置文档的函数出了点问题（traceback扔给我看看）",
                            "%s.script.exceptions.functions.NotRunningAsMainError"%__name__:"脚本的运行环境出了点问题",
                            "%s.script.exceptions.functions.DeviceTimeOutError"%__name__:"设备在指定时间内没有连接"}


# 没写完的
"""
TimeoutError, OverflowError, AssertionError, 
AttributeError, RecursionError, BrokenPipeError, ConnectionError, PermissionError, IndentationError, 
InterruptedError, ChildProcessError, FileNotFoundError, IsADirectoryError, UnboundLocalError, ZeroDivisionError, 
FloatingPointError, NotADirectoryError, ProcessLookupError, UnicodeDecodeError, UnicodeEncodeError, ModuleNotFoundError, 
NotImplementedError, ConnectionResetError, UnicodeTranslateError, ConnectionAbortedError, ConnectionRefusedError
"""


# 下面是导入的其他的py文件

sys.path.append("%s\\data\\debugging\\bin"%current_directory)



# 下面是函数

def exist(filepath:str): # 提前写了
    "用系统命令判定文件存不存在，存在就输出True，不然就是False"
    if ":\\" in filepath:
        result = subp.run("""if exist "{}" (echo exist) else (echo notexist)""".format(filepath), \
            encoding=encoding_name[on_running_code_page],capture_output=True,shell=True,text=True)
    else:
        result = subp.run("""if exist "%cd%\\{}" (echo exist) else (echo notexist)""".format(filepath), \
            encoding=encoding_name[on_running_code_page],capture_output=True,shell=True,text=True)
    if result.stdout=="exist\n":
        return True
    else:
        return False


# 获取当前时间，直接print(get_time())就行，不举例了
def get_time() -> str:
    "获取时间"
    local_time = time.localtime()
    time_float = str(int((time.time()%1)*1000))

    return f"{local_time.tm_year}/{str(local_time.tm_mon).zfill(2)}/{str(local_time.tm_mday).zfill(2)}_{str(local_time.tm_hour).zfill(2)}:{str(local_time.tm_min).zfill(2)}:{str(local_time.tm_sec).zfill(2)}.{str(time_float).zfill(3)}"

starttime = time.time()
starttime_str = get_time()

# 这个和gettime()差不多，但是返回的时间是用下划线和数字组成的，用来保存文件
def get_saving_name():
    "也是获取时间，但是是作为所记录的日志名的"
    looptime=0        
    timestr=""
    for timenum in time.localtime():
        timenum=str(timenum)
        if (len(timenum)<2):timenum="0%s"%timenum   # 补齐位数（
        looptime+=1
        if looptime>=1 and looptime<=2:timestr="%s%s_"%(timestr,timenum)
        if looptime==3:timestr="%s%s_"%(timestr,timenum)
        if looptime>=4 and looptime<=5:timestr="%s%s_"%(timestr,timenum)
        if looptime==6:timestr="%s%s"%(timestr,timenum)
    return(timestr)                              # 把值丢给函数调用者


# 执行速度测试，testtimes是循环次数，sendoutput是是否输出
# 返回值是每执行一次命令的时间（估计是个科学计数法的东西）
# 举例：execspeedtest(1000,True) -> 进行一千次gettime()函数的调用再算出速度，会有输出
def exec_speed_test(testtimes:int=100, sendoutput:bool=True):
    "执行命令的速度测试，可以指定执行次数和是否输出，返回执行一次命令的毫秒数"
    starttime=time.time()
    write_log(script_filename,script_PID,0,"execspeedtest:开始测试，时间戳为%s"%(starttime))
    for __count in range(testtimes):
        nowtime=get_time()
        if sendoutput==True:print("帧时间",nowtime)
    exectime=time.time()-starttime
    commandtime=round(exectime/testtimes,8)
    write_log(script_filename,script_PID,0,"execspeedtest:完成测试，共用时%s秒（%s秒/次）"%(exectime,commandtime))
    if sendoutput==True:print("执行",testtimes,"次耗费的时间：",exectime,"秒")
    if sendoutput==True:print("平均速度：",commandtime,"秒/次")
    return commandtime*1000


# 这个函数啊，就是闲的，弹钢琴（bushi）用的
# beepfreq1是八度，beepfreq2是音，duration是时长（ms）
# beepfreq2的定义是0是C，1是C#，依此类推
# 举例：playbeepsound(6,9,1000) -> 发出音调为6A的尖锐爆鸣声
def play_note(beepfreq1:int=3, beepfreq2:int=9, duration:int=1000):
    "用Windows的命令发出指定频率的响声，第一个是八度，第二个是音高（半音），第三个是长度（毫秒）"
    freq = int((440 * (2**(beepfreq1-3)) * (1.059463094**(beepfreq2-9))))
    if freq >= 32767:freq=32767
    if freq <= 37:freq=37
    write_log(script_filename,script_PID,-2,"playbeepsound:发出频率为%d的尖锐爆鸣声，时长%s毫秒"%(freq,duration))
    winsound.Beep(freq,duration)


    
    
# 读取一个写满了（变量名）=（值）的文本文件，编码是ANSI，比如example=True
# filepath是目录(str)，showpercent是展示进度(bool)，stagename是显示的阶段名称
# startstagepercent是加载开始的百分比数（int），endstagepercent就是加载结束的百分比数（也是int）
# 比如start是40，end是60，如果加载动画的话动画就会从40加载到60
# removespace是允许字符的中间和末尾出现空格，options.ini用yes，其他提示文本用no
# 返回的是一个字典，您自己解析去吧（研究了半天不想改了）
# 举个例子：options = readvariablefile("options.ini",True,"读取options.ini",20,80,True) -> 读取options.ini，加载从20到80的动画，移除项的空格然后
# 把读取的东西传给options
def read_variable_file(filepath:str=options_file_name, showpercent:bool=True, stagename:str="null", startstagepercent:int=0, \
    endstagepercent:int=100, removespace:bool=True,writeinlog:bool=True):              # 布尔值一定要大写谢谢，不然会炸
    "读取一个配置文件，写满了<变量名>=<值>的文本文件，编码是ANSI，然后返回一个字典（转到定义可以看注释）"
    if writeinlog:write_log(script_filename,script_PID,0,"readvariablefile:开始读取......")

    if showpercent == False and stagename != "null":print(stagename)
    if exist(filepath):                                           # 前面定义过了（注释要写疯了啊喂）
        if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:打开文件：%s......"%filepath)
        reading_file = open(filepath,encoding=encoding_name[on_running_code_page],mode="r")    # 读取文件，解码ANSI
        if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:读取文件......")
        content = reading_file.readlines()                        # 设置内容
        currentpercent = startstagepercent
        if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:重置进度......")
        if len(content) == 0:
            if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:这，这不对吧？读取的文件返回的长度为0？？可能是空文件，将会返回-1")
            return -1
        percentperline = (endstagepercent-startstagepercent)/len(content) # 计算每行的进度
        if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:设置每行的占比：%s"%(percentperline))
        lines = 0                                                 # 重置已经读取的行数
        output = {}
        for i in range(len(content)):                             # 遍历每一行
            currentpercent += percentperline                      # 增加进度
            lines += 1                                            # 当前的行数+1
            line_setting = content[i]                             # 设置正在读取的行的内容
            line_setting = str(line_setting)
            line_setting = line_setting.split("=",2)              # 同理，按照"="分割
            if showstartcompletedpercent and showpercent:                                # 加载动画，True就执行
                percentage_ui(currentpercent,stagename,lines,len(content)) # 加载动画
            if len(line_setting) >= 2:                         # 正常的在分割之后应该有两截
                prop = str(line_setting[0])                       # 属性名
                value = line_setting[1]
                value = value.split("\n",1)                       
                value = value[0]                                 # 值
            else:
                if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:该行[第%s行]格式不正确，跳过"%(i+1))
                continue                                          # 不完整的应该就是注释，直接跳过
            if removespace == True:
                value = value.split(" ",1)[0] # 总之就是一堆乱七八糟的操作把换行符号和空格搞没了

            if value in ("false","False"):value = False
            if value in ("True","true"):value = True # 如果值是true或false（没大写）就帮他把首字母大写了（我人多好）
            output [prop] = value
            if writeinlog:write_log(script_filename,script_PID,0,"readvariablefile:设置字典中的项目：%s:%s"%(prop,value))
        if writeinlog:write_log(script_filename,script_PID,-2,"readvariablefile:关闭文件......")
        reading_file.close()
        if writeinlog:write_log(script_filename,script_PID,0,"readvariablefile:顺利完成！")
        return(output)
    else:
        if writeinlog:write_log(script_filename,script_PID,3,"readvariablefile:啊这，指定的文件[%s]不存在......"%(filepath))
        return -1                                                          # 文件不存在就返回-1

        
# 加载动画，第一个参数是当前百分比，然后是阶段名，当前阶段已执行的步数，当前阶段总共的步数
# 很明显，就不举例子了
def percentage_ui(percent:float=0,stage:str="unknown",stagecurrent:any=0,stagetotal:any=0) -> None:
        "加载动画，可以自定义进度和阶段名（转到定义可以看注释）"
        os.system("cls")
        print("		启动进度    ")
        print("------------------------------------------") 
        print(" ",end="")
        if running_on_win11:
            for __count in range((round(percent/2.5))):print("■",end="")       # win11要输出两个
        else:
            for __count in range((round(percent/5))):print("■",end="")
        print()
        print("------------------------------------------")
        print("启动阶段：%s(%s/%s)"%(stage,stagecurrent,stagetotal))
        print("启动进度：%s%s"%(round(percent+0.0001,1),"%"))       # 不加一点小数他就不显示小数（气死我了）


# 给定一个配置字典，把配置信息输出到一个文件里（变量名=变量的形式）
# 参数：（配置信息字典，开头的文字（可输入null留空），输出的文件）
# 举个例子：writevariablefiles(options,"null",options.ini) -> 直接把options配置写进options.ini
def write_variable_file(optionsict:dict,defaultstarttext:str="null",outputfile:str=options_file_name):
    "给定一个字典，将字典中的内容以<属性名>=<值>写到指定文件里面，返回值是配置文档的长度"
    writing_file = open(outputfile,mode="w+",encoding=encoding_name[on_running_code_page])
    if defaultstarttext == "null":                   # 没有给定开头的参数时留空列表
        writelist = []
    else:
        writelist = ['%s\n'%defaultstarttext]               # 给了的话就把输入的东西作为列表的第一项
    looptime = 0
    for i in optionsict.keys():
            prop = str(i)
            value = str(optionsict[i])
            content = str("%s=%s\n"%(prop,value))
            writelist.append(str(content))
            looptime+=1
    writing_file.writelines(writelist)
    writing_file.close()
    return looptime                                    # 返回行数


# 在指定的文件里面写入文字，参数：（文件名，文本，编码方式，覆盖原文本），返回值为写入的字数
# 举个例子：writetextintofile("test.txt","唯独你没懂","ANSI",True) -> 在test.txt里面写入唯独你没懂，编码为ANSI，覆盖原文本
def write_textfile(targetfile:str,text:str="",encodingtype:str="gbk",cover:bool=True,turnnumeric:bool=False):
    "在指定的文件里写入文字，可选择编码和覆盖方式"
    if not exist(targetfile):
        writing_file = open(targetfile,mode="a+",encoding=encodingtype)
        writing_file.close()
    os.chmod(targetfile,0o777)
    if turnnumeric:
        text = str(text)
        if text.count(".") == 1:
            trans0 = text.maketrans("","",".") 
            transstr = text.translate(trans0)
            if transstr.isdigit():
                text = float(text)
            if text%1 == 0:
                text = int(text)
    if cover == True:
        writing_file = open(targetfile,mode="w+",encoding=encodingtype)
    else:
        writing_file = open(targetfile,mode="a+",encoding=encodingtype)
    returncode = writing_file.write(str(text))
    writing_file.close()
    return returncode
    
# 更新配置用的，只会更新options.ini里面的东西
# 参数：（配置字典，操作（add-增加或修改/remove移除），更新的属性名，更新属性的值，更新文件的路径）
# 举个例子：updateoption(options,"add","newobject","wdnmd",options.int,"wdnmd") -> 在字典options中添加newobject为wdnmd，第一行增加"wdnmd"这行文本
# 并将现在的options写进options.ini
def update_options(optionsdict:dict, modification:str, prop:str, value, updatefilepath:str=options_file_name, textinfront:str="//最好不要动这里面的东西，不然可能会炸"):
    "指定一个配置字典，更新配置，增加，修改(modification=add)或者删除(modification=remove)项目,增加和移除项目返回值是当前配置信息的长度，删除返回的是原来所删除项目的值，输入错误返回-1"
    if modification == "add":
        optionsdict[prop] = value
        write_variable_file(optionsdict,textinfront,updatefilepath)      
        return len(optionsdict)
    elif modification == "remove":
        if prop in optionsdict.keys():
            returnvalue = optionsdict.pop(prop)
        else:
            returnvalue = -1
        write_variable_file(optionsdict,textinfront,updatefilepath)
        return returnvalue
    else:
        raise script.exceptions.functions.OptionModificationError("update_options:请求的修改方式不正确。")

# 读取一个文件的内容然后直接返回
# 举例：readtextinfile("text.txt","ANSI") -> 读取text.txt中的所有内容，编码为ANSI
def text_file_readlines(filepath:str,encodingtype:str="ANSI"):
    "读取文件的内容，返回的是一个列表"
    reading_file = open(filepath,mode="r",encoding=encodingtype)
    file_content = reading_file.readlines()
    reading_file.close
    return file_content

# 这个函数貌似没什么用
def line_list(inputlist:list,line:int=0):
    "指定一个读取的列表，可选返回指定行的字符或列表，line<=0即为返回所有行的列表"
    reading_line = 0
    return_list = []
    if line <= 0:   
        for reading_line in range(len(inputlist)):    
            return_list.append(inputlist[reading_line])
        return return_list
    else:
        for reading_line in range(len(inputlist)):
            if reading_line == line - 1:
                    return str(inputlist[reading_line])

    
def remove_space(string:str):
    "把文本结尾的空格和换行符删掉(在读取文件时很有用)"
    string = str(string)
    while True:
        if string.endswith(" "):
            string = string[0:-1]
        if string.endswith("\n"):         # 冷知识：换行符是一个字符
            string = string[0:-1]
        if not ((string.endswith(" ") or string.endswith("\n")) and (len(string)>0)):return str(string)



def read_text_file(filepath:str,encodingtype:str="UTF-8"):
    "读取文件的内容，但返回的是一个字符串"
    if not exist(filepath): show_fatalerror("\tscript -> readtextinfile","来自函数readfiletotext：\n\t请求读取的文件不存在......这要我怎么搞？再运行就要炸了啊\n\t获取到的路径：%s"%(filepath))
    reading_file = open(filepath,mode="r",encoding=encodingtype)
    file_content = reading_file.read()
    reading_file.close
    return file_content


def read_file_to_variables(path:str):
    "一键读取指定文件的文本并返回值，去除所有空格和换行符并直接返回值，读取单个文件专用（说白了就是懒得写）"
    content = text_file_readlines(path)
    content = line_list(content,1)
    content = remove_space(content)
    content = str(content)
    transstr = content
    if content.count(".") == 1:
        trans0 = content.maketrans("","",".") 
        transstr = content.translate(trans0)
    if transstr.isnumeric():
        content = float(content)
    else:
        pass                # 以后可能有用，别弄掉了
    return content

    
    
# ----------------------------------------------------------------------------------------
# ------------------------------------ 读取日志的配置 -------------------------------------
# ----------------------------------------------------------------------------------------
# logging:是否记录日志
# logname:日志保存的名字，当为"[default]"的时候直接以时间为名字
# logpath:日志记录的路径
# loglevel:日志记录等级，数字越多日志记录越详细
loglevel = read_file_to_variables(loglevel_filepath) # 日志记录等级，数字越大记录越详细
logname = read_file_to_variables("%s\\logging\\log_name.txt"%data_setting_path)
if logname == "[default]":
    logpath = str(get_saving_name()) # 先定义日志名
    logpath = "data\\log\\log_PV_%s.log"%logpath   # 日志路径
else:
    logpath = "data\\log\\log_PV_%s.log"%logname  # 日志路径
    
if exist("%s\\logging\\logging_sign"%data_setting_path):      # 查看是否日志记录标志
    logging = True
    
if not exist("%s\\logging\\logging_sign"%data_setting_path): 
    logging = False
    
loglevel = read_file_to_variables(loglevel_filepath)
# ----------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------

#写入取日志的函数，参数：（写入者，PID，信息类别，文本）
def write_log(writer:str=script_filename,writer_pid:int=-1,msgtype:any=1,text:str="默认文本，没什么可看的"):
    """在data\\log中写入名称为当前时间的日志，转到定义看注释\n
    关于msgtype参数所代表的信息类型：\n
    -2 -> 超级调试    ->loglevel大于等于3（超级超级详细的）\n
    -1 -> 详细调试    ->loglevel大于等于2（比较详细）\n
    0  -> 正常调试    ->loglevel大于等于1（相对于详细）\n
    1  -> 普通信息    ->loglevel大于等于0（正常）\n
    2  -> 警告信息    ->loglevel大于等于-1（只显示警告和更高级错误）\n
    3  -> 错误信息    ->loglevel大于等于-2（只显示错误和更高级错误）\n
    4  -> 致命错误    ->loglevel大于等于-3（只显示和更高级错误）\n
    其他->自定义文本  ->loglevel没有要求（不管怎么样都会显示）
    """
    if logging:
        if writer_pid == -1:
            writer_pid = "未知"
        if not exist(logpath):
            write_textfile(logpath,"日志是Python记录的，比Bat好用的多\n","UTF-8")
            write_textfile(logpath,"格式：[时间]                            类型    记录者                      [PID]   信息\n","UTF-8",False)
            subp.run("if not exist data\\log md data\\log", shell=True,text=False,capture_output=False)
            # subp.run("echo 现在把信息类型都改成英文了，别问，问就是被排版逼的 >> {}".format(logpath), shell=True,text=False,capture_output=False)
            # 别想了，又改回去了
        writer_and_pid = "%s[%s]"%(writer,writer_pid)
        if len(writer_and_pid) > 28:
            writerlen = 28 - 2 - len(str(writer_pid))
            writer = "%s..."%writer[0:writerlen]
            writer_and_pid = "%s[%s]"%(writer,writer_pid)

        writer_and_pid = writer_and_pid.ljust(32," ")
        for line in text.splitlines():
            if msgtype == 1:
                if loglevel >=  0:write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"信息",writer_and_pid,line),"UTF-8",False)
            elif msgtype == 2:
                if loglevel >= -1:write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"警告",writer_and_pid,line),"UTF-8",False)
            elif msgtype == 3:
                if loglevel >= -2:write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"错误",writer_and_pid,line),"UTF-8",False)
            elif msgtype == 4:
                if loglevel >= -3:write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"严重",writer_and_pid,line),"UTF-8",False)
            elif msgtype == 0:
                if loglevel >= 1 :write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"调试",writer_and_pid,line),"UTF-8",False)
            elif msgtype == -1:
                if loglevel >= 2 :write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"详细",writer_and_pid,line),"UTF-8",False)
            elif msgtype == -2:
                if loglevel >= 3 :write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),"极详",writer_and_pid,line),"UTF-8",False)
            else:
                write_textfile(logpath,"[%s]   %s   %s%s\n"%(get_time(),msgtype,writer_and_pid,line),"UTF-8",False)

write_log(script_filename,script_PID,1,"日志模块已被加载。")            

# 写入速度测试，testtimes是循环次数，sendoutput是是否输出
# 返回值是每执行一次命令的时间（估计是个科学计数法的东西）
# 和execspeedtest没啥区别
# 举例：writespeedtest(1000,True) -> 进行一千次日志的写入再算出速度，会有输出
def write_speedtest(testtimes:int=100, sendoutput:bool=True):
    "写入文件的速度测试，可以指定执行次数和是否输出，返回执行一次命令的毫秒数，和execspeedtest差不多"
    starttime=time.time()
    for testedtimes in range(testtimes):
        nowtime=get_time()
        if sendoutput == True:print("帧时间",nowtime)
        write_log(script_filename,script_PID,1,"writespeedtest:执行测试：次数%d/%d"%(testedtimes,testtimes))
    exectime=time.time()-starttime
    if sendoutput == True:print("执行",testtimes,"次耗费的时间：",exectime,"秒")
    write_log(script_filename,script_PID,1,"writespeedtest:完成，耗费时间：%s秒"%exectime)
    commandtime=round(exectime/testtimes,8)*1000
    if sendoutput == True:print("平均速度：",commandtime,"毫秒/次")
    write_log(script_filename,script_PID,1,"writespeedtest:平均速度：%sms/次"%commandtime)
    return commandtime


def title(title:str) -> int:
    "切换窗口标题"
    return os.system(f"title {title}")

# 就是加载主界面的功能界面的函数
# 参数：(标题，欢迎信息，功能列表（要是一个字典，形如{1:"功能1",2:"功能2"}），提示文本）
def load_mainmemu(title:str="主界面",welcometext:str="欢迎来到真的啥也不是啊的工具箱！", 
                 features:dict={1:"如果你在看这个，说明这代码又出特性了"},              
                 tiptext:str="如果你在看这一段文本，说明代码又出问题了"):
    
    "加载主界面菜单，返回的是输入的值"
    chcp(default_code_page)
    current_connected_devices = []
    output = run_command("adb devices",adbcommandfocusondevice=False,silentmode=True)
    if len(output.splitlines()) > 1:
        for device in output.splitlines()[1::1]:
            device = device.split("\t")[0]
            if device != "":
                current_connected_devices.append(device)

    nowtime=get_time()
    write_log(script_filename,script_PID,-1,"loadmainmemu:加载菜单，数据：加载时间：%s，最近更新：%s，版本号%s，启动次数：%d，"%\
        (nowtime,lastupdate,versionname,startedtimes))
    write_log(script_filename,script_PID,-1,"loadmainmemu:连接设备：%s,特殊事件：%s"%(current_connected_devices,special_events))
    cls()
    fixlinewidth = round((windowcharwidth-len(title))/2)     # 标题文本左右两边的横杠的长度
    title = title.rjust(fixlinewidth + len(title),"-")
    title = title.ljust(windowcharwidth,"-")
    nowtime=nowtime[0:-4]
    print(title,"\n%s"%(welcometext),"\n加载时间：%s (这是第%d次启动了)"%(nowtime,startedtimes), \
        "\n最近更新：%s，版本号%s"%(lastupdate,versionname))
    if len(current_connected_devices) == 0:
        print("当前暂未连接设备，",end="")
    elif len(current_connected_devices) == 1:
        print("当前连接设备的序列号：%s，"%current_connected_devices[0],end="")
    else:
        print("当前连接了%s等%d个设备，"%(current_connected_devices[0],len(current_connected_devices)),end="")
    special_event_mainmenudisplay = "祝你破解顺利！"
    if "Nonecoldwind_birthday" in special_events:
        special_event_mainmenudisplay = "今天是十三怀旧的生日！"
    if "SB1.0_birthday" in special_events:
        special_event_mainmenudisplay = "今天是SB1.0的生日！"
    if "Justnothing_birthday" in special_events:
        special_event_mainmenudisplay = "今天是啥也不是的生日！"
    if "new_year" in special_events:
        special_event_mainmenudisplay = "今天是元旦节！"
    if "lunar_new_year" in special_events:
        special_event_mainmenudisplay = "今天是大年初一！"
    if "lantern_festival" in special_events:
        special_event_mainmenudisplay = "今天是元宵节！"
    if "tree_planting_day" in special_events:
        special_event_mainmenudisplay = "今天是植树节！"
    if "check_files_nextstart" in special_events:
        special_event_mainmenudisplay = "下次启动会检查文件。"
    print(special_event_mainmenudisplay)
    for __count in range(windowcharwidth):print("-",end="")
    print()
    print("当前已经开放的功能：")
    menu_display = ""
    for featurenum in features.keys():
        if enablecoloredtext:
            if menuloadanimation:
                cecho("%s.%s{\\n}"%(featurenum,features[featurenum]))
            else:
                menu_display += "%s.%s{\\n}"%(featurenum,features[featurenum])
        else:
            if menuloadanimation:
                print("%s.%s"%(featurenum,features[featurenum]))
                if menu_anim_delay != 0:time.sleep(menu_anim_delay)
            else:
                menu_display += "%s.%s\n"%(featurenum,features[featurenum])
    if enablecoloredtext and not menuloadanimation:
        cecho(menu_display)
    elif not enablecoloredtext and not menuloadanimation:
        print(menu_display)
    print("注：输入0可以退出")
    for __count in range(windowcharwidth):print("-",end="")
    print("\n一个小提示:",tiptext)
    for __count in range(windowcharwidth):print("-",end="")
    print()
    write_log(script_filename,script_PID,1,"loadmainmemu:战术性延迟0.2秒......")
    time.sleep(0.2)
    inputtext = input("你的选项：")
    return inputtext
    
    
# 就是加载除了主界面以外的功能界面的函数
# 参数：(标题，功能描述，询问信息，功能列表（要是一个字典，形如{1:"功能1",2:"功能2"}的类型，提示文本（默认是返回上级的提示））
def load_functionmenu(title:str="子功能界面", description:str="这个功能还没有给定描述文本......",  \
        question:str="需要进行什么操作？", functions:dict={1:"如果你在看这个，说明这代码又出特性了"},  \
        tiptext:str="注：输入0可返回上一级"):
    
    "加载正常功能的菜单，不是主界面（两者要区分开）"
    cls()
    fixlinewidth = round((windowcharwidth-len(title))/2)
    title = title.rjust(fixlinewidth + len(title),"-")
    title = title.ljust(windowcharwidth,"-")
    print("%s\n%s\n%s"%(title,description,question))
    menu_display = ""
    for functionnum in functions.keys():
        if enablecoloredtext:
            if menuloadanimation:
                cecho("%s.%s{\\n}"%(functionnum,functions[functionnum]))
            else:
                menu_display += "%s.%s{\\n}"%(functionnum,functions[functionnum])
        else:
            if menuloadanimation:
                print("%s.%s"%(functionnum,functions[functionnum]))
                if menu_anim_delay != 0:time.sleep(menu_anim_delay)
            else:
                print("%s.%s"%(functionnum,functions[functionnum]))
    if enablecoloredtext and not menuloadanimation:
        cecho(menu_display)

    print(tiptext)

def show_msgbox(title:str="信息", msg:str="好的非常棒，文本丢掉了", clearscreen:bool=True, showandexit:bool=False, \
        exitcode:int=0):
    "展示一个文本框，可选择是否清屏和是否在展示后退出，如果showandexit为True的话就需要指定exitcode"
    if clearscreen==True:os.system("cls")
    fixlinewidth = round((windowcharwidth-len(title))/2)
    title = title.rjust(fixlinewidth + len(title),"-")
    title = title.ljust(windowcharwidth,"-")
    print("%s\n%s"%(title,msg))
    if showandexit == True:
        for __count in range(windowcharwidth):print("-",end="")
        print("\n（按任意键退出）")
        os.system("pause > nul")
        exit(exitcode)
    
        
def pause(showtext:any=True):
    "暂停，可以选择有没有文本提示或者自定义文本提示（因为真的不想打一大串指令了）"
    if showtext == True:
        print("（按任意键继续）")
    elif showtext != False:
        print(showtext)
    os.system("pause > nul")


def chcp(codepage:int=65001) -> int:
    "切换代码页"
    global on_running_code_page
    on_running_code_page = codepage
    return os.system("chcp %d >nul 2>&1"%codepage)
    

def show_fatalerror(errorsender:str,errorreason:str,showandexit=True):
    "致命错误，展示这个框后直接退出"
    os.system("cls")
    title = "emmm...出错了！"
    fixlinewidth = round((windowcharwidth-len(title))/2)-4
    title = title.rjust(fixlinewidth + len(title),"-")
    title = title.ljust(windowcharwidth-4,"-")
    print(title)
    print("出错的部分：")
    print("\t%s"%(errorsender))
    print("\n错误原因：")
    for __count in range(windowcharwidth):print("-",end="")
    print("\n%s"%(errorreason))
    for __count in range(windowcharwidth):print("-",end="")
    write_log(script_filename,script_PID,4,"由于以下错误，脚本无法继续运行了......")
    write_log(script_filename,script_PID,4,"出错部分：%s"%errorsender)
    write_log(script_filename,script_PID,4,"详细：")
    for errorreason_line in errorreason.splitlines(keepends=False):
        write_log(script_filename,script_PID,4,"\t%s"%errorreason_line)
    print("\n\n可以试着查看日志，它已经记录在了以下路径，说不定能找到问题\n[%s]"%(logpath))
    if showandexit:
        pause("（按任意键退出）")
        exit(1)
    

def cecho(text:str):
    "输出带颜色的文字，语法看cecho /?的提示就行"
    if not exist("cecho.exe"):
        global cecho_not_exist
        if cecho_not_exist == False:
            show_msgbox("警告","cecho.exe不存在，可能已经被移动或者删除了，将不会展示带特殊颜色的文字")
            write_log(script_filename,script_PID,2,"cecho:cecho.exe不见了......将不会展示有色文字")
            pause(showtext=True)
            cecho_not_exist = True
        print(text)
    else:
        subp.run("cecho %s"%(text),shell=True)

# text就是文本了，msgtype是信息类型，var是变量更改，cmd是执行命令，file是修改文件，err是错误
def debugtext(text:str="如果你在看这个，就代表sadbee作者又忘记填写文本了",msgtype:str="err"):
    if debugmode == True:
        if msgtype == "var":
            cecho("'{'90'}'%s'"%text)
        elif msgtype == "cmd":
            cecho("'{'A0'}'%s'"%text)
        elif msgtype == "file":
            cecho("'{'E0'}'%s'"%text)
        elif msgtype == "err":
            cecho("'{'C0'}'%s'"%text)

        
def cls():
    "清屏，简洁明了"
    os.system("cls")  
    
def choose(choices:list=["yes", "no"]) -> int:
    "让用户选择选项，返回项目的序号，如果都不符合就返回0，如果列表为空则返回-1"  
    if len(choices) == 0:
          write_log(script_filename,script_PID,2,"choose:给定的选择项目为空......将会直接返回-1")
          return -1
    else:
        write_log(script_filename,script_PID,-2,"choose:请求用户输入......")
        inputmsg = input("你的选项：")
        write_log(script_filename,script_PID,-2,"choose:用户输入了[%s]"%(inputmsg))
        choicenum = 0
        for choice in choices:
            choice = str(choice)
            choicenum += 1
            if  inputmsg.upper() == choice.upper():
                write_log(script_filename,script_PID,-2,"choose:寻找到了符合要求的项目,将会返回%d"%(choicenum))
                return choicenum
        write_log(script_filename,script_PID,-2,"choose:没有符合要求的项目，将会返回0")
        return 0
    
def charinstr(inputstr:str,chars:str):
    "在inputstr里面只存在chars里面的字符的话返回True，不然就是False"
    if len(inputstr) == 0:
        return False
    for strchar in inputstr:
        if chars.find(strchar) == -1:
            return False
    return True

def random_string_generator(strpool:str="1234567890abcdef",strlen:int=8):
    "生成一串从strpool里面随机抽取并排列成一段strlen长度的随机字符（可能会重复）"
    returnstr = ""
    for __count in range(strlen):
        returnstr = str("%s%s"%(returnstr,strpool[random.choice(range(len(strpool)))]))
    return returnstr

def exit(exitcode:int=0):
    "直接退出，可以指定返回码（私人SystemExit）"
    os._exit(exitcode)
    


def run_command(args:str="adb.exe start-server",encodingtype="UTF-8",showoutput=True,adbcommandfocusondevice:bool=True,
               returnexitcode:bool=False,writeinlog:bool=True,silentmode:bool=False,cmd_environment_var:dict=cmd_environment_variables):
        """运行命令，返回输出或者返回码，可以选择是否展示输出\n
    adb shell命令需要特殊处理，尽量不要用其他选项，比如-a -s之类的"""
        if silentmode:
            writeinlog = False
            showoutput = False
        if cmd_environment_var != {}:
            setvar_command = ""
            for key in cmd_environment_var.keys():
                setvar_command += f"set {key}={cmd_environment_var[key]}&"
        else:
            setvar_command = ""
                
        processid = -1
        command_exec_fail_times = command_exec_fail_nodevice_times = 0
        global adb_desired_device_sn
        command_name = args.split(" ")[0]
        if not exist(command_name) and not exist("%s.exe"%(command_name)) and not exist("%s.bat"%(command_name)):   # 运行的就是一个Windows命令
                completedprocess = subp.run(f"{setvar_command}{args}",encoding=encodingtype,capture_output=True,shell=True)
                commandoutput = "%s%s"%(completedprocess.stdout,completedprocess.stderr)
                commandoutput = remove_space(commandoutput)
                commandexitcode = completedprocess.returncode
                if writeinlog:
                    if writeinlog:write_log(script_filename,script_PID,"输出","runcommand:运行一般windows命令[%s]......"%(args))
                    if writeinlog:write_log(script_filename,script_PID,"输出","runcommand:输出")
                    if writeinlog:write_log(command_name,script_PID,"输出","runcommand:-----------------------------------------")
                    if commandoutput != "":
                        commandoutput_lines = commandoutput.splitlines()
                        for commandoutput_line in commandoutput_lines:
                            if writeinlog:write_log(command_name,-1,"输出","\t%s"%(commandoutput_line))
                            if showoutput == True:print(commandoutput_line)
                    else:
                        if writeinlog:write_log(script_filename,script_PID,"输出","\t(无输出)")
                    if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")

        else:
            while True:
                if command_exec_fail_times >= 1:
                    print("重试中......")
                if exist("%s.exe"%(command_name)):
                    command_name = "%s.exe"%(command_name)
                elif exist("%s.bat"%(command_name)):
                    command_name = "%s.bat"%(command_name)
                if writeinlog:
                        processid = get_processid(command_name)
                        if processid == -1:
                            processid = get_processid("%s.exe"%command_name)
                        if processid == -1:
                            processid = get_processid("%s.bat"%command_name)
                        if type(processid) == "list":
                            processid = processid[0]
                        if "[" in str(processid):
                            processid = str(processid).split(",")[0][1:]


                args_split = args.split(" ")
                argnum = 0
                args_deleted_adb = ""
                adb_shell_args = ""
                running_adb_shell_command = False
                for arg in args_split:
                    if argnum != 0:
                        args_deleted_adb =  "%s %s"%(args_deleted_adb,arg)
                    if running_adb_shell_command:
                        adb_shell_args = "%s %s"%(adb_shell_args,arg)
                    if ((argnum == 1) or (argnum == 2)) and (arg == "shell"):      # 运行的是adb shell命令
                        running_adb_shell_command = True
                    argnum += 1

                if command_name == "adb.exe" and adbcommandfocusondevice == True and adb_desired_device_sn != "":   # 是强制指向的adb命令
                    if running_adb_shell_command:
                        if writeinlog:write_log(command_name,processid,0,"runcommand:开始运行，类型为adb shell命令（已选择设备）。")
                        write_textfile("%s\\running_shell_command.txt"%cache_path,adb_shell_args,encodingtype)
                        if writeinlog:write_log(command_name,processid,0,"runcommand:运行的shell命令:[%s]，写入[%s]"%(adb_shell_args,
                            "%s\\running_shell_command.txt"%cache_path))
                        if writeinlog:write_log(command_name,processid,0,"runcommand:运行命令:[%sadb %s shell < %s\\running_shell_command.txt > %s\\command_output.txt 2>&1]"%\
                            (setvar_command,adb_desired_device_sn,cache_path,cache_path))
                        completedprocess = subp.run("%sadb %s shell < %s\\running_shell_command.txt > %s\\command_output.txt 2>&1"%\
                            (setvar_command,adb_desired_device_sn,cache_path,cache_path)
                            ,encoding=encodingtype,capture_output=True,shell=True) # 指向设备的adb shell命令
                        
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:输出:")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                        commandoutput = "%s%s"%(completedprocess.stdout,completedprocess.stderr)
                        if commandoutput == "" or commandoutput.isspace():
                            commandoutput_read = str(read_text_file("%s\\command_output.txt"%cache_path))
                            commandoutput = commandoutput_read
                        commandexitcode = 0
                        if commandoutput != "":
                            commandoutput_lines = commandoutput.splitlines()
                            for commandoutput_line in commandoutput_lines:
                                if writeinlog:write_log(command_name,processid,"输出","\t%s"%commandoutput_line)
                                if showoutput == True:print(commandoutput_line)
                        else:
                            if writeinlog:write_log(command_name,processid,"输出","\t(无输出)")
                            if writeinlog:write_log(command_name,processid,2,"runcommand:运行shell命令时没有检测到输出")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")

                    else:
                        if writeinlog:write_log(command_name,processid,0,"runcommand:开始运行，类型为一般adb命令（已选择设备）。")  
                        if writeinlog:write_log(command_name,processid,0,"runcommand:运行命令:[%sadb %s%s]"%(setvar_command,adb_desired_device_sn,args_deleted_adb))         
                        completedprocess = subp.run("%sadb %s%s"%(setvar_command,adb_desired_device_sn,args_deleted_adb),  # 指向设备的一般adb命令
                            encoding=encodingtype,capture_output=True,shell=True)
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:输出:")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                        commandoutput = "%s%s"%(completedprocess.stdout,completedprocess.stderr)
                        commandoutput = remove_space(commandoutput)
                        commandexitcode = completedprocess.returncode
                        if commandoutput != "":
                            commandoutput_lines = commandoutput.splitlines()
                            for commandoutput_line in commandoutput_lines:
                                if writeinlog:write_log(command_name,processid,"输出","\t%s"%commandoutput_line)
                                if showoutput == True:print(commandoutput_line)
                        else:
                            if writeinlog:write_log(command_name,processid,"输出","\t(无输出)")
                    if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                else:
                    if running_adb_shell_command and command_name == "adb.exe":
                        if writeinlog:write_log(command_name,processid,0,"runcommand:开始运行，类型为adb shell命令（未选择设备）。")
                        write_textfile("%s\\running_shell_command.txt"%cache_path,adb_shell_args,encodingtype)
                        if writeinlog:write_log(command_name,processid,0,"runcommand:运行的shell命令:[%s]，写入[%s]"%(adb_shell_args,
                            "%s\\running_shell_command.txt"%cache_path))
                        if writeinlog:write_log(command_name,processid,0,"runcommand:运行命令:[%sadb shell < %s\\running_shell_command.txt > %s\\command_output.txt 2>&1]"%\
                            (setvar_command,cache_path,cache_path))
                        completedprocess = subp.run("%sadb shell < %s\\running_shell_command.txt > %s\\command_output.txt 2>&1"%\
                            (setvar_command,cache_path,cache_path),encoding=encodingtype,capture_output=True,shell=True)      # 没选择设备的shell命令
                        commandoutput = "%s%s"%(completedprocess.stdout,completedprocess.stderr)
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:输出:")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                        if commandoutput == "" or commandoutput.isspace():
                            commandoutput_read = str(read_text_file("%s\\command_output.txt"%cache_path))
                            commandoutput = commandoutput_read
                        commandexitcode = 0
                        if commandoutput != "":
                            commandoutput_lines = commandoutput.splitlines()
                            for commandoutput_line in commandoutput_lines:
                                if writeinlog:write_log(command_name,processid,"输出","\t%s"%commandoutput_line)
                                if showoutput == True:print(commandoutput_line)
                        else:
                            if writeinlog:write_log(command_name,processid,"输出","\t(无输出)")
                            write_log(command_name,processid,2,"runcommand:运行shell命令时没有检测到输出")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                    else:
                        if writeinlog:write_log(command_name,processid,0,"runcommand:开始运行，类型为adb命令/一般命令拓展（未选择设备）。")
                        if writeinlog:write_log(command_name,processid,0,"runcommand:运行命令:[%s%s]"%(setvar_command,args))  
                        completedprocess = subp.run(f"{setvar_command}{args}",encoding=encodingtype,capture_output=True,shell=True)  # 一般命令/一般ADB命令
                        commandoutput = "%s%s"%(completedprocess.stdout,completedprocess.stderr)
                        commandoutput = remove_space(commandoutput)
                        commandexitcode = completedprocess.returncode
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:输出：")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                        if commandoutput != "":
                            commandoutput_lines = commandoutput.splitlines()
                            for commandoutput_line in commandoutput_lines:
                                if writeinlog:write_log(command_name,processid,"输出","\t%s"%commandoutput_line)
                                if showoutput == True:print(commandoutput_line)
                        else:
                            if writeinlog:write_log(command_name,processid,"输出","\t(无输出)")
                        if writeinlog:write_log(command_name,processid,"输出","runcommand:-----------------------------------------")
                        
                if command_exec_fail_times == 5:print("这有点难搞啊，失误的次数有点多了")
                if command_exec_fail_times == 10:print("我知道你很急，但你先别急")
                if command_exec_fail_times == 20:print("这么多次了，是不是数据线或者驱动出问题了？")
                if command_exec_fail_times == 25:print("试着重启工具箱一下？说不定是adb服务卡住了")
                if command_exec_fail_times == 30:
                    print("emmmmmmmmm......可能出现了很离谱的问题，下面是上次执行命令的输出：")
                    print(commandoutput)
                if "more than one device/emulator" in commandoutput:
                        while True:
                            command_exec_fail_times += 1
                            show_msgbox("警告","你现在连接了超过一个设备......需要指定要进行操作的设备才能继续",False)
                            if writeinlog:write_log(script_filename,script_PID,2,"runcommand:当前有超过一个连接，将会让用户进行操作（连接设备）")
                            print("\n检测当前连接......")
                            if writeinlog:write_log(script_filename,script_PID,1,"runcommand:检测当前连接......")
                            output = run_command("adb devices","UTF-8",False,False)
                            output = output.splitlines()
                            print("\n当前连接的设备：")
                            if len(output) == 2:
                                if writeinlog:write_log(script_filename,script_PID,1,"runcommand:只有一个ADB设备，可能是刚刚拔掉了？")
                                print("当前只连接了一个设备......刚刚断开连接了？")
                                if writeinlog:write_log(script_filename,script_PID,1,"当前的ADB设备：%s"%output[1])
                                print("当前连接的设备：%s"%output[1])
                                break

                            elif len(output) > 2:
                                if writeinlog:write_log(script_filename,script_PID,1,"runcommand:设备多于一个，将会进入选择界面。")
                                print("检测到了多个设备连接，下面是列表：")
                                if writeinlog:write_log(script_filename,script_PID,1,"runcommand:当前连接的设备列表：")
                                devlist_dict = {}
                                for devicenum in range(1,len(output)):
                                    if writeinlog:write_log(script_filename,script_PID,1,"%d.%s"%(devicenum,output[devicenum]))
                                    print("%d.%s"%(devicenum,output[devicenum]))
                                    exec('global choose_num_%s'%devicenum)
                                    exec('choose_num_%s = output[devicenum]'%devicenum)
                                    devlist_dict["choose_num_%d"%devicenum] = output[devicenum]
                                print("reset.重置选择的设备（就是取消当前强制指向的设备）")
                                if not (adb_desired_device_sn == "" or adb_desired_device_sn.isspace()):
                                    print("当前选择的设备：%s"%adb_desired_device_sn.split(" ")[1])
                                print("\n那么你想要操作的是哪一个设备？（输入代码就行）")
                                if writeinlog:write_log(script_filename,script_PID,1,"runcommand:请求用户选择设备代号......")
                                choose_device_num = input("你的选项：")
                                if not choose_device_num.isdigit():
                                    if choose_device_num.upper() == "RESET":
                                        print("正在重置......")
                                        adb_desired_device_sn = ""
                                        print("设置完成！")

                                        break
                                    else:
                                        if writeinlog:write_log(script_filename,script_PID,1,"runcommand:输入不正确，重新输入......")
                                        print("你输入的内容不正确......请求重新输入")
                                else:
                                    if "choose_num_%s"%choose_device_num in devlist_dict: # 判断这东西存不存在
                                        choosed_device_desc = devlist_dict["choose_num_%s"%choose_device_num]
                                    if choosed_device_desc == "" or choosed_device_desc == None:
                                        if writeinlog:write_log(script_filename,script_PID,1,"runcommand:他输入的设备代号不存在，重新输入......")
                                        print("当前输入的设备代号不存在......请求重新输入")
                                    else:
                                        choosed_device_sn = str(output[int(choose_device_num)]).split("\t")[0]
                                        if writeinlog:write_log(script_filename,script_PID,1,"runcommand:选择的设备：%s"%choosed_device_sn)
                                        print("选择的设备：%s"%choosed_device_sn)
                                        adb_desired_device_sn = "-s %s"%choosed_device_sn
                                        print("设置完成！")
                                        del choosed_device_desc
                                        pause()
                                        print("将会继续执行命令......")
                                        print("---------------------------------")
                                        break

                            else:
                                print("（暂无）\n")
                                if writeinlog:write_log(script_filename,script_PID,1,"当前暂未连接设备......")
                                print("\n当前暂无设备连接......你把设备都断开了？")
                                pause()
                                print("将会继续执行命令......")
                                print("---------------------------------")
                                break
                elif "no devices/emulators found" in commandoutput:
                    if writeinlog:write_log(script_filename,script_PID,2,"runcommand:执行命令时断开连接......将会在按任意键后重新开始")
                    command_exec_fail_nodevice_times += 1
                    command_exec_fail_times += 1
                    if command_exec_fail_nodevice_times == 1:
                        print("设备断开连接了......在连接设备后按任意键继续")
                    else:
                        print("设备还是没连上......在连接设备后按任意键重新尝试")
                    pause(False)

                elif "device offline" in commandoutput:
                    if writeinlog:write_log(script_filename,script_PID,2,"runcommand:执行命令时离线......将会在按任意键后重新开始")
                    command_exec_fail_times += 1
                    print("设备离线了......在重新连接设备按任意键继续")
                    pause(False)

                elif "error: closed" in commandoutput:
                    if writeinlog:write_log(script_filename,script_PID,2,"runcommand:执行命令时端口关闭......将会在按任意键后重新开始")
                    command_exec_fail_times += 1
                    print("设备关闭了......在重新连接设备按任意键继续")
                    pause(False)

                elif "device" in commandoutput and "not found" in commandoutput:
                    if writeinlog:write_log(script_filename,script_PID,2,"runcommand:当前选择的设备断开了......将会在按任意键后重新开始")
                    command_exec_fail_times += 1
                    print("当前选择的设备断开了......在重新连接设备按任意键继续")
                    pause(False)

                elif "device still authorizing" in commandoutput:
                    if writeinlog:write_log(script_filename,script_PID,2,"runcommand:执行命令时设备仍在授权中......将会在按任意键后重新开始")
                    command_exec_fail_times += 1
                    print("设备还在授权......将会在0.5秒后重试")
                    time.sleep(0.5)

                elif "failed to start daemon" in commandoutput:
                    if writeinlog:write_log(script_filename,script_PID,3,"runcommand:ADB服务启动失败......")
                    command_exec_fail_times += 1
                    print("ADB服务启动失败......请重启脚本后用功能7-2-6尝试修复")
                    pause(False)

                else:
                    break
        if returnexitcode:
            return commandexitcode
        else:
            return remove_space(commandoutput)





def run_sync_command(args:str,redirect_path:str=f"{cache_path}\\command_output.txt",return_output:bool=True,return_encoding:str="UTF-8") -> str:
    "在同步显示命令输出的同时返回命令输出（中文大概率乱码）"
    os.system(f'{args} | linux\\usr\\local\\wbin\\tee.exe {cache_path}\\command_output.txt')
    if redirect_path != f"{cache_path}\\command_output.txt":
        os.system(f"copy {cache_path}\\command_output.txt {redirect_path} >nul 2>&1")
    if return_output:
        text = read_text_file(f"{redirect_path}",return_encoding)
        return text

    


def get_processid(imagename:str="svchost.exe",fi:str=""):
    """获得一个固定imagename的进程的PID（如果有多个会返回一串列表）,fi可以指定其他的筛选条件，比如/fi "imagename ne wininit.exe"之类的，如果没有这个进程就返回-1 """
    getprocessoutput = subp.run("""tasklist /fi "imagename eq %s" /nh %s"""%(imagename,fi),capture_output=True,text=True,shell=True)
    getprocessoutput = "%s%s"%(getprocessoutput.stdout,getprocessoutput.stderr)
    getprocessoutput = getprocessoutput.splitlines()
    if len(getprocessoutput) > 0:
        output_list = []
        for output_line in getprocessoutput:
            output_line_list = output_line.split(" ")
            for text in output_line_list:
                if text.isdigit():
                    output_pid = int(text)
                    output_list.append(output_pid)
                    break
        if len(output_list) == 0:
            return -1
        elif len(output_list) == 1:
            return output_list[0]
        else:
            return output_list
    else:
        return -1

def isIpv4address(ipaddr:str="127.0.0.1:5555"):
    "判断输入的东西是不是一个ipv4地址(虽然没什么很大的用)"
    try:
        ipaddr = ipaddr.split(":")
        if len(ipaddr) > 2:return False
        ip = ipaddr[0]
        if len(ipaddr) == 2:
            port = ipaddr[1]
            if not port.isdigit():
                return False
            else:
                if not (int(port) >= 0 and int(port) <= 65535):
                    return False
                
        ip_split = ip.split(".")    
        if len(ip_split) != 4: 
            if ip.upper() == "LOCALHOST":return True
            return False
        for ip_num in ip_split:
            if not ip_num.isdigit():
                return False
            else:
                ip_num = int(ip_num)
                if not(ip_num >= 0 and ip_num <= 255):
                    return False
            return True
        return False
    except:
        return False

def isLocalVariable(__variablename:str):
    "判断变量名有没有在本地被定义，执行可能需要挺长时间，不建议用太多"
    if __variablename in locals().keys():
        return True
    else:
        return False
    
def isGlobalVariable(__variablename:str):
    "判断变量名有没有在全局被定义，执行可能需要挺长时间，不建议用太多"
    if __variablename in globals().keys():
        return True
    else:
        return False

def wait_for_device(showtext:bool=True,showerrormode:bool=True,mode:str="adb",timeout:int=0):
    "等待直到设备连接，不建议乱用（不然整个脚本就会卡住）"
    if mode.upper() == "ADB":
        if timeout <= 0:
            write_log(script_filename,script_PID,0,"waitfordevice:等待ADB设备连接......")
            if showtext == True:print("等待设备连接......")
            if showerrormode:
                while True:
                    commandoutput = run_command("adb devices")
                    if "offline" in commandoutput:
                        print("设备离线了......试着重新连接一次？（按任意键继续）")
                        write_log(script_filename,script_PID,0,"waitfordevice:设备离线，等待重新连接......")
                        pause(False)


                    elif "unauthorized" in commandoutput:
                        print("设备没授权......试着把设备重启一下？（按任意键继续）")
                        write_log(script_filename,script_PID,0,"waitfordevice:设备未授权，等待重新连接......")
                        pause(False)


                    elif len(commandoutput.splitlines()) == 1:
                        print("设备没连接......请将设备连接到电脑上（按任意键继续）")
                        write_log(script_filename,script_PID,0,"waitfordevice:设备未连接，等待连接......")
                        pause(False)


                    elif "authorizing" in commandoutput:
                        write_log(script_filename,script_PID,0,"waitfordevice:执行命令时设备仍在授权中，将会在按任意键后重新链接......")
                        print("设备还在授权......稍微等待一小会吧（按任意键继续）")
                        pause(False)


                    elif len(commandoutput.split("List of devices attached\n")[1]) > 0:
                        break

            else:
                os.system("adb wait-for-device devices >nul 2>&1")
            write_log(script_filename,script_PID,0,"waitfordevice:已找到设备，开始执行......")
            if showtext:print("已找到设备，开始执行......")

        else:
            waited_sec = 0
            if showtext == True:print("等待ADB设备连接（%d秒）......"%timeout)
            if showerrormode:print(str(timeout)+"......")
            while True:
                commandoutput = run_command("adb devices")
                if len(commandoutput.split("List of devices attached\n")[1]) > 0:
                        if showtext:print("已找到设备，开始执行......")
                        break
                else:
                    waited_sec += 1
                    if showerrormode:print(str(timeout-waited_sec)+"......")
                    if waited_sec >= timeout:
                        raise script.exceptions.functions.DeviceTimeOutError("设备在%d秒内未连接。"%timeout)
                    else:
                        time.sleep(1)
                    

def remove_in_list(inputlist:list,removestr:str="") -> list:
    "移除inputlist中所有为removestr的项目"
    return_list = []
    for string in inputlist:
            if string != removestr:
                return_list.append(string)
    return return_list

def getprop(attrname:str="ro.build.type") -> str:
    "用ADB命令获取build.prop的属性的值"
    return run_command("adb shell getprop %s"%attrname,"UTF-8",writeinlog=False,showoutput=False)

def detect_adb_push_error(pushoutput:str):
    "检测adb push输出所表示的错误"
    if  "0 skipped" not in pushoutput:
        print("出错了！")
        if "couldn't read from device" in pushoutput:
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的原因：没有解开push锁")
            print("你貌似没有解开push锁......在功能6-4可以获得更多信息")

        elif "building file list..." in pushoutput:
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的原因：在传输时断开了连接")
            print("设备貌似在创建文件目录的时候就断开连接了......")

        elif "failed to get feature set: " in pushoutput:
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的错误类别：获取功能集（？）失败")
            print("检测到的错误类别：获取功能集失败")

        elif pushoutput[0:1] == "[":
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的错误类别：在传输时断开连接")
            print("貌似在传输的时候断开连接了......")
            print("当前完成的进度：%s%s"%(pushoutput[1:].split("]")[0],"%"))
        
        elif "Illegal byte sequence" in pushoutput:
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的原因：文件/文件夹名字可能是中文")
            print("有字符编码错误了......试着把传输目录的文件夹名字重命名成中文？")

        elif "remote open failed: Permission denied" in pushoutput:
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的原因：远程操作拒绝访问")
            print("具体错误原因：拷贝%s到%s失败"%(pushoutput.split(" ")[5],pushoutput.split(" ")[7]))
            print("访问被拒绝了......可能是手表系统不在运行？")

        elif "cannot create file/directory" in pushoutput:
            write_log(script_filename,script_PID,1,"detectadbpusherror:目前解析的原因：创建文件/目录失败")
            print("创建文件/目录失败......可能是保存的目录有问题？") 

    else:
        print("执行完成！")

# 这上面的是一些基本的函数，下面是功能性的
        

def installapk(apkpath:str,apknamedisplay:str="null",showoutput:bool=True,writeinlog:bool=True) -> str:
                        """在当前的设备上尝试安装一个apk,返回的是结果"""
                        if apknamedisplay == "null":apknamedisplay = "软件"
                        if not exist(apkpath) and showoutput:
                                print("installapk:警告：当前指定的apk路径[%s]可能不存在。"%apkpath)
                        if showoutput:print("以pm install安装%s......"%apknamedisplay)
                        if writeinlog:write_log(script_filename,script_PID,1,"用一般pm法安装%s......"%apknamedisplay)
                        pm_install_tries = 0
                        pm_install_success = False
                        while pm_install_tries < 3:
                            pm_install_tries += 1
                            if writeinlog:write_log(script_filename,script_PID,1,"进行%d/3次尝试......"%pm_install_tries)
                            if showoutput:print("\n进行%d/3次尝试......"%pm_install_tries)
                            if showoutput:print("--------------------输出--------------------")
                            output = run_command("adb shell pm install %s"%apkpath)
                            if showoutput:print("--------------------------------------------")
                            if "Success" not in output:
                                if writeinlog:write_log(script_filename,script_PID,2,"安装失败......再次尝试")
                                if showoutput:print("貌似没有成功......将会再次尝试")

                            else:
                                pm_install_success = True
                                if writeinlog:write_log(script_filename,script_PID,1,"安装成功！")
                                if showoutput:print("安装成功！")
                        if not pm_install_success:
                            if showoutput:print("""\npm install失败了，将会尝试以"三步法"安装Magisk......""")
                            if writeinlog:write_log(script_filename,script_PID,1,"pm install失败，将会尝试以三步法安装Magisk......")
                        inputmsg = apkpath
                        general_install_tries = 0
                        while general_install_tries <= 3:
                            general_install_tries += 1
                            if showoutput:print("\n进行%d/3次尝试......"%general_install_tries)
                            if writeinlog:write_log(script_filename,script_PID,1,"进行%d/3次尝试......"%general_install_tries)
                            if writeinlog:write_log(script_filename,script_PID,1,"复制文件到%s\\current_installation.apk......"%cache_path)
                            returncode = run_command("copy %s %s\\current_installation.apk"%(inputmsg,cache_path),"ANSI",True,True,True)
                            if returncode != 0:
                                if returncode == 4:
                                    if showoutput:print("写文件时出现了错误......盘满了？ ")
                                    if writeinlog:write_log(script_filename,script_PID,1,"写文件时出现了错误......")
                                if returncode == 3:
                                    if showoutput:print("预置的错误终止了操作......")
                                    if writeinlog:write_log(script_filename,script_PID,1,"预置错误终止了操作.....")
                                if returncode == 2:
                                    if showoutput:print("你通过ctrl+c终止了操作......")
                                    if writeinlog:write_log(script_filename,script_PID,1,"通过ctrl+c终止了操作......（脚本怎么还活着？？？）")
                                if returncode == 1:
                                    if showoutput:print("未找到此文件......")
                                    if writeinlog:write_log(script_filename,script_PID,1,"未找到此文件......")
                                if writeinlog:write_log(script_filename,script_PID,1,"重新执行......")

                                continue
                            if showoutput:print("步骤4（1/5）已完成。")
                            if writeinlog:write_log(script_filename,script_PID,1,"步骤4（1/5）已完成。")
                            if showoutput:print("\n传输文件到手表里......")
                            if writeinlog:write_log(script_filename,script_PID,1,"将文件传输进手表......")
                            wait_for_device(True)
                            output = run_command("adb push %s\\current_installation.apk /sdcard/current_installation.apk"%cache_path)
                            if "error" in output:
                                if writeinlog:write_log(script_filename,script_PID,1,"传输貌似失败了......")
                                if showoutput:print("传输貌似失败了......")
                                if "failed to read copy response" in output == -1:
                                    if writeinlog:write_log(script_filename,script_PID,1,"可能是因为中途断开连接，将会通知用户。")
                                    if showoutput:print("可能是传输中途断开连接了......")
                                if "read from device" in output == -1:
                                    if writeinlog:write_log(script_filename,script_PID,1,"啊？push锁没解？")
                                    if showoutput:print("push锁没解？不对吧，将会重试")
                                continue
                            else:
                                if showoutput:print("传输成功！步骤4（2/5）")
                                if writeinlog:write_log(script_filename,script_PID,1,"传输完成！")

                            
                            if writeinlog:write_log(script_filename,script_PID,1,"步骤4（2/5）已完成。")

                            create_install_session_tries = 0

                            while create_install_session_tries < 3:
                                if writeinlog:write_log(script_filename,script_PID,1,"创建安装进程......")
                                if showoutput:print("\n创建安装进程......")

                                output = run_command("adb shell pm install-create")
                                if "Success" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"进程创建成功，获取进程编号......")
                                    if showoutput:print("进程创建成功，获取进程编号......")
                                    install_session_id = output.split("[")[1]
                                    install_session_id = install_session_id.split("]")[0]
                                    if install_session_id.isdigit():
                                        install_session_id = int(install_session_id)
                                        break
                                    else:
                                        create_install_session_tries += 1
                                        if writeinlog:write_log(script_filename,script_PID,2,"进程编号读取失败......将会进行第%d/3次重试"%create_install_session_tries)
                                        if showoutput:print("进程编号读取失败......将会进行第%d/3次重试"%create_install_session_tries)


                                else:
                                    create_install_session_tries += 1
                                    if writeinlog:write_log(script_filename,script_PID,2,"进程创建失败或者没有获取到正确的输出......将会进行第%d/3次重试"%create_install_session_tries)
                                    if showoutput:print("进程创建失败或者没有获取到正确的输出......将会进行第%d/3次重试"%create_install_session_tries)


                            if create_install_session_tries >= 3:
                                pause("获取进程ID失败......试着打开手表的串口？（按任意键继续）")
                                if writeinlog:write_log(script_filename,script_PID,3,"进程创建失败......安装失败！")

                            if showoutput:print("获取到的进程ID:%d"%install_session_id)
                            if writeinlog:write_log(script_filename,script_PID,1,"进程创建完成！")
                            if showoutput:print("步骤4（3/5）已完成。")
                            if writeinlog:write_log(script_filename,script_PID,1,"步骤4（3/5）已完成。")
                            if showoutput:print("\n写入安装包......")
                            if writeinlog:write_log(script_filename,script_PID,1,"写入安装包......")

                            output = run_command("adb shell pm install-write %d com.justnothing /sdcard/current_installation.apk"%install_session_id)
                            if "No such file or directory" in output:
                                if writeinlog:write_log(script_filename,script_PID,3,"读取和写入安装包时未找到文件......安装失败！")
                                pause("在手表内没有找到刚刚传输的文件......可能是adb push出问题了，\n传输文件到手表的那个操作的输出中可能会有问题的描述\n（按任意键继续）")
                                continue
                            elif "Failed to write" in output:
                                if writeinlog:write_log(script_filename,script_PID,3,"读取和写入安装包时内存不足......安装失败！")
                                pause("写入失败了......是不是手表内存满了？\n（按任意键继续）")
                                continue

                            if str(output.split(" ")[2]).isdigit():
                                if writeinlog:write_log(script_filename,script_PID,1,"完成，本次写入了%s字节。"%output.split(" ")[2])
                                if showoutput:print("完成，本次写入了%s字节。"%output.split(" ")[2],end="")
                                streamed_bytes = int(output.split(" ")[2])
                                if streamed_bytes in range(B_in_1KB,B_in_1KB*KB_in_1MB):
                                    if showoutput:print("（%sKB）"%round(streamed_bytes/B_in_1KB,2))
                                elif streamed_bytes in range(B_in_1KB*KB_in_1MB,B_in_1KB*KB_in_1MB*MB_in_1GB):
                                    if showoutput:print("（%sMB）"%round(streamed_bytes/B_in_1KB/KB_in_1MB,2))
                                elif streamed_bytes > B_in_1KB*KB_in_1MB/MB_in_1GB:
                                    if showoutput:print("（%sGB）"%round(streamed_bytes/B_in_1KB/KB_in_1MB/MB_in_1GB,2))
                                else:
                                    if showoutput:print()

                                if streamed_bytes < 10000:
                                    if writeinlog:write_log(script_filename,script_PID,2,"安装包小得有点过分......可能会出现未知问题")
                                    if showoutput:print("这安装包有点小啊......是认真的吗？")
                            else:
                                if showoutput:print("没有获取到正确的写入字节数......可能出错了，但还是会继续")
                            if writeinlog:write_log(script_filename,script_PID,1,"步骤4（4/5）已完成。")
                            if showoutput:print("步骤4（4/5）已完成。")
                            if showoutput:print("\n最后一步：确认安装")
                            if writeinlog:write_log(script_filename,script_PID,1,"最后一步：确认安装")
                            output = run_command("adb shell pm install-commit %s"%install_session_id,showoutput=False)
                            if exist("cache\\current_installation.apk"):os.remove("cache\\current_installation.apk")
                            run_command("adb shell rm /sdcard/current_installation.apk",showoutput=False)
                            if "Success" in output:
                                for __count in range(windowcharwidth):
                                    if showoutput:print("-",end="")
                                if showoutput:print()
                                if showoutput:print("安装成功！".rjust(round((windowcharwidth/2)+1)," "))
                                for __count in range(windowcharwidth):
                                    if showoutput:print("-",end="")
                                if showoutput:print()
                                if writeinlog:write_log(script_filename,script_PID,1,"安装成功！")
                                if showoutput:print("步骤4（5/5）已完成。")
                                break

                            else:
                                for __count in range(windowcharwidth):
                                    if showoutput:print("-",end="")
                                if showoutput:print()
                                if showoutput:print("安装失败！".rjust((round(windowcharwidth/2)+1)," "))
                                for __count in range(windowcharwidth):
                                    if showoutput:print("-",end="")
                                if writeinlog:write_log(script_filename,script_PID,2,"安装失败！")
                                if showoutput:print()
                                if showoutput:print("错误信息：%s"%output)
                                if showoutput:print("\t",end="")
                                if "INSTALL_FAILED_ALREADY_EXISTS" in output:
                                    general_install_tries -= 1
                                    package_name = str(output).split("Attempt to re-install ")[1].split(" without first uninstalling.")[0]
                                    if showoutput:print("%s已经安装，将会卸载后重试"%apknamedisplay)
                                    run_command("adb shell pm uninstall --user 0 %s"%package_name)
                                    continue
                                elif "INSTALL_FAILED_INVALID_APK" in output:
                                    if showoutput:print("这个apk文件无效......")
                                elif "INSTALL_FAILED_INSUFFICIENT_STORAGE" in output:
                                    if showoutput:print("手表的空间不足......试着清理手表的空间？")
                                    pause()
                                elif "INSTALL_FAILED_INVALID_URI" in output:
                                    if showoutput:print("安装过程中apk名无效......试着把错误信息复制给开发者？")
                                elif "INSTALL_FAILED_NO_SHARED_USER" in output:
                                    if showoutput:print("软件所请求的共享用户不存在......可能是手表不兼容，试着在Androidmanifest.xml里面把sharedUserId一行删掉？说不定真有用")
                                elif "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in output:
                                    if showoutput:print("软件安装升级失败......可能是已经安装过了或者卸载了但数据没清干净并且签名对不上")
                                elif "INSTALL_FAILED_SHARED_USER_INCOMPATIBLE" in output:
                                    if showoutput:print("请求共享用户时签名不一致......可能是手表不兼容？\n\t还有，覆盖安装系统应用估计是行不通的")
                                elif "INSTALL_FAILED_MISSING_SHARED_LIBRARY" in output:
                                    if showoutput:print("设备缺少软件需要的共享库......可能是手表不兼容？	")
                                elif "INSTALL_FAILED_REPLACE_COULDNT_DELETE" in output:
                                    if showoutput:print("替换文件时无法删除......可能是系统出问题了，再试一次？")
                                elif "INSTALL_FAILED_DEXOPT" in output:
                                    if showoutput:print("dex验证失败......可能是软件有问题或者空间不够了？")
                                elif "INSTALL_FAILED_OLDER_SDK" in output:
                                    if showoutput:print("软件所要求的系统版本太低了......在这里装不了")
                                elif "INSTALL_FAILED_NEWER_SDK" in output:
                                    if showoutput:print("软件所要求的系统版本太高了......在这里装不了")
                                elif "INSTALL_PARSE_FAILED_UNEXPECTED_EXCEPTION" in output:
                                    if showoutput:print("解析包时遇到了未知问题......可能是软件不兼容或者你丢进来的不是个apk文件？")
                                elif "INSTALL_FAILED_CONFLICTING_PROVIDER" in output:
                                    if showoutput:print("这个软件里使用了设备里已经存在的内容提供器（ContentProvider），安装不了")
                                elif "INSTALL_FAILED_TEST_ONLY" in output:
                                    if showoutput:print("这个应用仅供测试，不用正经的install安装不了（可以试着自己用install命令,记得加-t参数）")
                                elif "INSTALL_FAILED_CPU_ABI_INCOMPATIBLE" in output:
                                    if showoutput:print("这个应用与CPU不兼容......安装不了（？？？）")
                                elif "INSTALL_FAILED_MISSING_FEATURE" in output:
                                    if showoutput:print("应用使用了设备不可用的功能......")
                                elif "INSTALL_FAILED_CONTAINER_ERROR" in output:
                                    if showoutput:print("文件传输（应该是）时出现了错误......可能是签名有问题，重新给安装包签名？")
                                elif "INSTALL_FAILED_INVALID_INSTALL_LOCATION" in output:
                                    if showoutput:print("软件不能被安装到此位置......\n\t（不对啊，为什么会出现这奇葩错误）")
                                elif "INSTALL_FAILED_MEDIA_UNAVAILABLE" in output:
                                    if showoutput:print("软件安装位置不可用......\n\t这又是什么新奇的错误，从没见过手表会有其他设备的）")
                                elif "INSTALL_FAILED_VERIFICATION_TIMEOUT" in output:
                                    if showoutput:print("验证安装包超时......")
                                elif "INSTALL_FAILED_VERIFICATION_FAILURE" in output:
                                    if showoutput:print("验证安装包失败......")
                                elif "INSTALL_FAILED_PACKAGE_CHANGED" in output:
                                    if showoutput:print("软件包被替换了......可能是软件包在安装过程中被修改了？（我也不确定）")
                                elif "INSTALL_FAILED_UID_CHANGED" in output:
                                    if showoutput:print("以前安装该应用时与分配的UID与本次不一致......试着清除以前安装过的残留文件？")
                                elif "INSTALL_FAILED_VERSION_DOWNGRADE" in output:
                                    if showoutput:print("已经安装过更高的版本了......")
                                elif "INSTALL_FAILED_PERMISSION_MODEL_DOWNGRADE" in output:
                                    if showoutput:print("已安装 target SDK 支持运行时权限的同名应用，要安装的版本不支持运行时权限（网上搜的，听起来很高级）")
                                elif "INSTALL_PARSE_FAILED_NOT_APK" in output:
                                    if showoutput:print("这个文件不是apk......（啊？？？？）")
                                elif "INSTALL_PARSE_FAILED_BAD_MANIFEST" in output:
                                    if showoutput:print("无法解析软件包中的AndroidManifest.xml文件......")
                                elif "INSTALL_PARSE_FAILED_NO_CERTIFICATES" in output:
                                    if showoutput:print("安装包没有签名......给它签一个名？")
                                elif "INSTALL_PARSE_FAILED_INCONSISTENT_CERTIFICATES" in output:
                                    if showoutput:print("应用的签名与已安装过的不一致......卸载以前的版本试试？")
                                elif "INSTALL_PARSE_FAILED_CERTIFICATE_ENCODING" in output:
                                    if showoutput:print("Certificate（证书？）解码失败......")
                                elif "INSTALL_PARSE_FAILED_BAD_PACKAGE_NAME" in output:
                                    if showoutput:print("安装包中的AndroidManifest.xml里没有或者使用了无效的包名......（软件的锅）")
                                elif "INSTALL_PARSE_FAILED_BAD_SHARED_USER_ID" in output:
                                    if showoutput:print("安装包中的AndroidManifest.xml里指定了无效的共享用户ID......")
                                elif "INSTALL_PARSE_FAILED_MANIFEST_MALFORMED" in output:
                                    if showoutput:print("解析 manifest 文件时遇到结构性错误（网上搜的，也是软件的锅）")
                                elif "INSTALL_PARSE_FAILED_MANIFEST_EMPTY" in output:
                                    if showoutput:print("在 manifest 文件里找不到找可操作标签（instrumentation 或 application）（这也是网上搜的，也是软件的锅）")
                                elif "INSTALL_FAILED_INTERNAL_ERROR" in output:
                                    if showoutput:print("系统出错了......")
                                elif "INSTALL_FAILED_USER_RESTRICTED" in output:
                                    if showoutput:print("此用户被限制安装应用了......(?)")
                                elif "INSTALL_FAILED_DUPLICATE_PERMISSION" in output:
                                    if showoutput:print("应用定义的权限已经存在了......")
                                elif "INSTALL_FAILED_NO_MATCHING_ABIS" in output:
                                    if showoutput:print("这个软件和设备的CPU不兼容......")
                                elif "INSTALL_CANCELED_BY_USER" in output:
                                    if showoutput:print("安装被用户取消了......（？？？？？？）")
                                elif "INSTALL_FAILED_ACWF_INCOMPATIBLE" in output:
                                    if showoutput:print("应用与设备不兼容........")
                                elif "is the system running?" in output:
                                    if showoutput:print("设备的系统还不在运行，将会在10秒后再次重新安装......")
                                else:
                                    if showoutput:print("没见过的新奇错误，发给开发者看看？")

                                if "INSTALL_FAILED_ALREADY_EXISTS" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"Magisk已经安装，跳过")
                                    break
                                elif "INSTALL_FAILED_INVALID_APK" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：这个apk文件无效......")
                                elif "INSTALL_FAILED_INSUFFICIENT_STORAGE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：手表的空间不足......试着清理手表的空间？")
                                elif "INSTALL_FAILED_INVALID_URI" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：安装过程中apk名无效......试着把错误信息复制给开发者？")
                                elif "INSTALL_FAILED_NO_SHARED_USER" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所请求的共享用户不存在......可能是手表不兼容，试着在Androidmanifest.xml里面把sharedUserId一行删掉？说不定真有用")
                                elif "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件安装升级失败......可能是已经安装过了或者卸载了但数据没清干净并且签名对不上")
                                elif "INSTALL_FAILED_SHARED_USER_INCOMPATIBLE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：请求共享用户时签名不一致......可能是手表不兼容？\n\t还有，覆盖安装系统应用估计是行不通的")
                                elif "INSTALL_FAILED_MISSING_SHARED_LIBRARY" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：设备缺少软件需要的共享库......可能是手表不兼容？	")
                                elif "INSTALL_FAILED_REPLACE_COULDNT_DELETE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：替换文件时无法删除......可能是系统出问题了，再试一次？")
                                elif "INSTALL_FAILED_DEXOPT" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：dex验证失败......可能是软件有问题或者空间不够了？")
                                elif "INSTALL_FAILED_OLDER_SDK" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所要求的系统版本太低了......在这里装不了")
                                elif "INSTALL_FAILED_NEWER_SDK" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所要求的系统版本太高了......在这里装不了")
                                elif "INSTALL_PARSE_FAILED_UNEXPECTED_EXCEPTION" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：解析包时遇到了未知问题......可能是软件不兼容或者你丢进来的不是个apk文件？")
                                elif "INSTALL_FAILED_CONFLICTING_PROVIDER" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件里使用了设备里已经存在的内容提供器（ContentProvider），安装不了")
                                elif "INSTALL_FAILED_TEST_ONLY" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：这个应用仅供测试，不用正经的install安装不了（可以试着自己用install命令,记得加-t参数）")
                                elif "INSTALL_FAILED_CPU_ABI_INCOMPATIBLE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：这个应用与CPU不兼容......安装不了")
                                elif "INSTALL_FAILED_MISSING_FEATURE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：应用使用了设备不可用的功能......")
                                elif "INSTALL_FAILED_CONTAINER_ERROR" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：文件传输（应该是）时出现了错误......可能是签名有问题，重新给安装包签名？")
                                elif "INSTALL_FAILED_INVALID_INSTALL_LOCATION" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件不能被安装到此位置......\n\t（不对啊，为什么会出现这奇葩错误）")
                                elif "INSTALL_FAILED_MEDIA_UNAVAILABLE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件安装位置不可用......\n\t这又是什么新奇的错误，从没见过手表会有其他设备的）")
                                elif "INSTALL_FAILED_VERIFICATION_TIMEOUT" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：验证安装包超时......")
                                elif "INSTALL_FAILED_VERIFICATION_FAILURE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：验证安装包失败......")
                                elif "INSTALL_FAILED_PACKAGE_CHANGED" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：软件包被替换了......可能是软件包在安装过程中被修改了？（我也不确定）")
                                elif "INSTALL_FAILED_UID_CHANGED" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：以前安装该应用时与分配的UID与本次不一致......试着清除以前安装过的残留文件？")
                                elif "INSTALL_FAILED_VERSION_DOWNGRADE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：已经安装过更高的版本了......")
                                elif "INSTALL_FAILED_PERMISSION_MODEL_DOWNGRADE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：已安装 target SDK 支持运行时权限的同名应用，要安装的版本不支持运行时权限（网上搜的，听起来很高级）")
                                elif "INSTALL_PARSE_FAILED_NOT_APK" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：这个文件不是apk......（啊？？？？）")
                                elif "INSTALL_PARSE_FAILED_BAD_MANIFEST" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：无法解析软件包中的AndroidManifest.xml文件......")
                                elif "INSTALL_PARSE_FAILED_NO_CERTIFICATES" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包没有签名......给它签一个名？")
                                elif "INSTALL_PARSE_FAILED_INCONSISTENT_CERTIFICATES" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：应用的签名与已安装过的不一致......卸载以前的版本试试？")
                                elif "INSTALL_PARSE_FAILED_CERTIFICATE_ENCODING" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：Certificate（证书？）解码失败......")
                                elif "INSTALL_PARSE_FAILED_BAD_PACKAGE_NAME" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包中的AndroidManifest.xml里没有或者使用了无效的包名......（软件的锅）")
                                elif "INSTALL_PARSE_FAILED_BAD_SHARED_USER_ID" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包中的AndroidManifest.xml里指定了无效的共享用户ID......")
                                elif "INSTALL_PARSE_FAILED_MANIFEST_MALFORMED" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：解析 manifest 文件时遇到结构性错误（网上搜的，也是软件的锅）")
                                elif "INSTALL_PARSE_FAILED_MANIFEST_EMPTY" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：在 manifest 文件里找不到找可操作标签（instrumentation 或 application）（这也是网上搜的，也是软件的锅）")
                                elif "INSTALL_FAILED_INTERNAL_ERROR" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：系统出错了......")
                                elif "INSTALL_FAILED_USER_RESTRICTED" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：此用户被限制安装应用了......(?)")
                                elif "INSTALL_FAILED_DUPLICATE_PERMISSION" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：应用定义的权限已经存在了......")
                                elif "INSTALL_FAILED_NO_MATCHING_ABIS" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件和设备的CPU不兼容......")
                                elif "INSTALL_CANCELED_BY_USER" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：安装被用户取消了......（？？？？？？）")
                                elif "INSTALL_FAILED_ACWF_INCOMPATIBLE" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：应用与设备不兼容........")
                                elif "is the system running?" in output:
                                    if writeinlog:write_log(script_filename,script_PID,1,"系统还未运行，将会等待十秒后尝试重新安装......")
                                    general_install_tries -= 1
                                    time.sleep(10.0)
                                else:
                                    if writeinlog:write_log(script_filename,script_PID,1,"错误原因和解决方案：没见过的新奇错误，发给开发者看看？")
                            if showoutput:print("将会重试......")

                        return output



def tee(command:str,redirect_path:str):
    "就是tee命令而已"
    os.system(f"{command} | linux\\usr\\local\\wbin\\tee.exe {redirect_path}")


def recode(path:str) -> int:
    "利用系统的type来给一个文件重新编码，防止出现DecodeError（烦死了"
    if ":" in path:
        os.system(f"type {path} > {current_directory}\\cache\\typed.txt")
        os.remove(f"{path}")
        os.rename("cache\\typed.txt",path)
    else:   
        os.system(f"type {current_directory}\\{path} > {current_directory}\\cache\\typed.txt")
        os.remove(f"{current_directory}\\{path}")
        os.rename("cache\\typed.txt",path)

def remove(path:str):
    "删除一个文件。"
    try:
        if ":" in path:
            os.remove(f"{path}")
        else:   
            os.remove(f"{current_directory}\\{path}")
    except Exception as error_desc:
        print(f"警告：删除目录[{path}]遇到错误：{error_desc}")
        write_log(script_filename,script_PID,2,f"警告：删除目录[{path}]遇到错误：{error_desc}")



def mkdir(path:str,permission_mode:int=0o777):
    "创建一个目录。"
    try:
        if ":" in path:
            os.makedirs(f"{path}",mode=permission_mode)
            os.chmod(path,permission_mode)
        else:   
            os.makedirs(f"{current_directory}\\{path}",mode=permission_mode)
            os.chmod(f"{current_directory}\\{path}",permission_mode)
    except Exception as error_desc:
        print(f"警告：创建目录[{path}]遇到错误：{error_desc}")
        write_log(script_filename,script_PID,2,f"警告：创建目录[{path}]遇到错误：{error_desc}")
    

def md(path:str,permission_mode:int=0o777):
    "创建一个目录。"
    try:
        if ":" in path:
            os.makedirs(f"{path}",mode=permission_mode)
            os.chmod(path,permission_mode)
        else:   
            os.makedirs(f"{current_directory}\\{path}",mode=permission_mode)
            os.chmod(f"{current_directory}\\{path}",permission_mode)
    except Exception as error_desc:
        print(f"警告：创建目录[{path}]遇到错误：{error_desc}")
        write_log(script_filename,script_PID,2,f"警告：创建目录[{path}]遇到错误：{error_desc}")

def rmdir(path:str):
    "删除一个目录。"
    try:
        if ":" in path:
            shutil.rmtree(f"{path}")
        else:   
            shutil.rmtree(f"{current_directory}\\{path}")
    except Exception as error_desc:
        print(f"警告：删除目录[{path}]遇到错误：{error_desc}")
        write_log(script_filename,script_PID,2,f"警告：删除目录[{path}]遇到错误：{error_desc}")

def rd(path:str):
    "删除一个目录。"
    try:
        if ":" in path:
            shutil.rmtree(f"{path}")
        else:   
            shutil.rmtree(f"{current_directory}\\{path}")
    except Exception as error_desc:
        print(f"警告：删除目录[{path}]遇到错误：{error_desc}")
        write_log(script_filename,script_PID,2,f"警告：删除目录[{path}]遇到错误：{error_desc}")


def rename(source_path:str,destination_path:str):
    "重命名或者移动一个文件。"
    try:
        os.rename(source_path,destination_path)
    except Exception as error_desc:
        print(f"警告：重命名[{source_path}]到[{destination_path}]遇到错误：{error_desc}")
        write_log(script_filename,script_PID,2,f"警告：重命名[{source_path}]到[{destination_path}]遇到错误：{error_desc}")


def change_adb_server_port(port,restart=True) -> str:
    "更改ADB服务当前所在的端口号"
    global adbserverport
    adbserverport = port
    update_options(options,"add","adbserverport",port)
    cmd_environment_variables["ANDROID_ADB_SERVER_PORT"] = port
    if restart:
        run_command("adb kill-server",silentmode=True)
        run_command("adb start-server",silentmode=True)



def generate_adb_code(input_str:str) -> int:       # 从别的地方搬过来的，没什么用
    wc = watch_check_code_decode(input_str)
    tc = tools_check_code_encode(wc)
    return tc

def generate_selftest_code(input_str:str):
    dtc = decode_watch_check_code(input_str)
    gtc = generate_tools_check_code(dtc)
    return gtc

def watch_check_code_decode(input_str):
    input_str = str(input_str)
    if len(input_str) == 0 or len(input_str) < 9:
        return
    try:
        int(input_str)
    except ValueError:
        print("输入的数字有误")
        return
    i = int(input_str[0:2])
    i2 = int(input_str[2:4])
    i3 = int(input_str[4:6])
    i4 = int(input_str[6:8])
    i5 = int(input_str[8:])
    i6 = i5 ^ (i3 + i4)
    i7 = i4 ^ i6
    i8 = i3 ^ i6
    i9 = i ^ i6
    i10 = i2 ^ i6
    result = str(i9).zfill(2) + str(i10).zfill(2) + str(i8).zfill(2) + str(i7).zfill(2) + str(i6)
    return result

def tools_check_code_encode(input_str):
    input_str = str(input_str)
    if len(input_str) == 0 or len(input_str) < 9:
        return
    try:
        int(input_str)
    except ValueError:
        print("输入的数字有误")
        return
    i = int(input_str[0:2])
    i2 = int(input_str[2:4])
    i3 = int(input_str[4:6])
    i4 = int(input_str[6:8])
    i5 = int(input_str[8:])
    i6 = i4 ^ i3
    i7 = i5 ^ i3
    i8 = i3 ^ (i6 + i7)
    i9 = i ^ i7
    i10 = i2 ^ i7
    result = str(i9).zfill(2) + str(i10).zfill(2) + str(i6).zfill(2) + str(i7).zfill(2) + str(i8)
    return result

def decode_watch_check_code(input_str):
    input_str = str(input_str)
    if len(input_str) == 0 or len(input_str) < 5:
        return
    i = int(input_str[0:2])
    i2 = int(input_str[2:4])
    i3 = int(input_str[4:])
    i5 = i3 ^ (i + i2)
    i6 = i ^ i5
    i4 = i2 ^ i5
    result = str(i6).zfill(2) + str(i4).zfill(2) + str(i5)
    return result

def generate_tools_check_code(input_str):
    input_str = str(input_str)
    if len(input_str) == 0 or len(input_str) < 5:
        return
    i = int(input_str[0:2])
    i2 = int(input_str[2:4])
    i3 = int(input_str[4:])
    i5 = i2 ^ i
    i6 = i3 ^ i
    i4 = i ^ (i5 + i6)
    result = str(i5).zfill(2) + str(i6).zfill(2) + str(i4)
    return result

def zip(src:str,dst:str="file.zip",include_systemfile:bool=True,silent=False) -> int:
    "把文件/目录打包为zip文件。"
    if include_systemfile:
        if silent:
            return os.system(f"zip -r -S -q {dst} {src}")
        else:
            return os.system(f"zip -r -S {dst} {src}")
    else:
        if silent:
            return os.system(f"zip -r -q {dst} {src}")
        else:
            return os.system(f"zip -r {dst} {src}")



class script():
    "脚本的基层结构体。"

    class flag():
        "标志文件的结构。"
        def __init__(self,name,path):
            self.name:str=name
            self.path:str=path

        def get_status(self) -> bool:
            "获取标志状态。"
            return(exist(self.path))
                
        def change(self,stat:bool=None):
            "更改标志状态。"
            if stat == True:
                write_textfile(self.path,f"修改时间：{time.time()} ({get_time()})")
                write_log(script_filename,script_PID,0,"标志更改：%s (%s)更改为是（强制更改）"%(self.name,self))
            elif stat == False:
                if exist(self.path):remove(self.path)
                write_log(script_filename,script_PID,0,"标志更改：%s (%s)更改为否（强制更改）"%(self.name,self))
            elif stat == None:
                if exist(self.path):remove(self.path)
                write_log(script_filename,script_PID,0,"标志更改：%s (%s)更改为否（自动更改）"%(self.name,self))
            else:
                write_textfile(self.path,f"修改时间：{time.time()} ({get_time()})")
                write_log(script_filename,script_PID,0,"标志更改：%s (%s)更改为是（自动更改）"%(self.name,self))

    class exceptions():
        "没关系，意外总是来得猝不及防（我早习惯了）"

        class functions():
            "函数中的错误"
            class DeviceTimeOutError(ConnectionError):"设备超时未连接。"
            class OptionModificationError(TypeError):"请求的修改方式不正确。"
            class NotRunningAsMainError(RuntimeError):"运行模式不正确。"

        class features():
            "功能中的错误"
            class WirelessConnectionPortError(ConnectionError):"额......无线连接的端口不太对？"
            class ExtensionPackNotFoundError(LookupError):"所请求的拓展包不存在。"

    class items():
        "一些物件的集合。"

        class extension_pack():
            "拓展包。"
            def __init__(self,nameid:str,num:int,path:str):
                "初始化结构体"
                self.nameid:str=nameid
                self.num:int=num
                self.path:str=path
                def get_data():
                    try:
                        data = {}
                        raw_data = read_text_file(f"{extension_path}\\data\\{self.nameid}.txt","gbk")
                        for line in raw_data.splitlines():
                            if "=" in line:
                                line_split = line.split("=",2)
                                data[line_split[0]] = line_split[1]
                        return data
                    except BaseException as err_info:
                        err_type = str(type(sys.exc_info()[1])).split("'")[1]
                        print(f"警告：读取拓展包{nameid}的配置文档失败：[{err_type}]{err_info}")
                        write_log(script_filename,script_PID,2,f"警告：读取拓展包{nameid}的配置文档失败：[{err_type}]{err_info}")
                        if "UnicodeDecodeError" in err_type:
                            return -2
                        else:
                            return -1

                self.data=get_data()

                if self.data == -1:
                    print(f"警告：无法读取拓展包{nameid}的信息，疑似配置文档丢失/无法访问")
                    self.name:str="未知[配置文档无法访问]"
                    self.author:str="未知"
                    self.version_name:str="未知"
                    self.description:str="（配置文档的编码不正确）"
                    self.start_mode:int=0

                elif self.data == -2:
                    print(f"警告：无法读取拓展包{nameid}的信息，配置文档编码错误")
                    self.name:str="未知[配置文档编码不正确]"
                    self.author:str="未知"
                    self.version_name:str="未知"
                    self.description:str="（配置文档的编码不正确）"
                    self.start_mode:int=0

                else:

                    try:
                        self.name:str=self.data["name"]
                        self.author:str=self.data["author"]
                        self.version_name:str=self.data["version"]
                        self.description:str=self.data["description"]
                        if "force_start_mode" in self.data.keys(): 
                            self.start_mode:int=int(self.data["force_start_mode"])

                    except Exception as err_info:
                        err_type = str(type(sys.exc_info()[1])).split("'")[1]
                        print(f"警告：无法读取拓展包{nameid}的信息：[{err_type}]{err_info}")
                        write_log(script_filename,script_PID,2,f"警告：无法读取拓展包{nameid}的信息：[{err_type}]{err_info}")
                        self.name:str="未知"
                        self.author:str="未知"
                        self.version_name:str="未知"
                        self.description:str="（数据解析出错）"
                        self.start_mode:int=0

            def exec_inwindow(self):
                "在窗口内执行。"
                write_log(script_filename,script_PID,1,f"尝试在窗口内执行拓展包{self.nameid}......")
                try:
                    fixed_data = {}
                    for data_name in self.data.keys():
                        fixed_data[f"extension.{self.nameid}.{data_name}"] = self.data[data_name]
                    setvar_command = ""
                    for key in fixed_data.keys():
                        setvar_command += f"set {key}={fixed_data[key]}&"
                    write_log(script_filename,script_PID,1,f"命令：{setvar_command}{self.path}")
                    os.system(f"{setvar_command}{self.path}")

                except Exception as err_info:
                        err_type = str(type(sys.exc_info()[1])).split("'")[1]
                        print(f"错误：无法执行拓展包{self.nameid}：[{err_type}]{err_info}")
                        write_log(script_filename,script_PID,3,f"错误：无法执行拓展包{self.nameid}：[{err_type}]{err_info}")

            def exec_outwindow(self):
                "在窗口外执行。"
                write_log(script_filename,script_PID,1,f"尝试在窗口内执行拓展包{self.nameid}......")
                try:
                    fixed_data = {}
                    for data_name in self.data.keys():
                        fixed_data[f"extension.{self.nameid}.{data_name}"] = self.data[data_name]
                    run_command(f"start {self.path}",cmd_environment_var=fixed_data,encodingtype="gbk")

                except Exception as err_info:
                        err_type = str(type(sys.exc_info()[1])).split("'")[1]
                        print(f"错误：无法执行拓展包{self.nameid}：[{err_type}]{err_info}")
                        write_log(script_filename,script_PID,3,f"错误：无法执行拓展包{self.nameid}：[{err_type}]{err_info}")
            






first_start_flag:script.flag = script.flag("first_start",f"{data_setting_path}\\first_start_sign")
show_percent_flag:script.flag = script.flag("show_percent",f"{data_setting_path}\\show_loaded_percent_sign")
pre_load_tips_flag:script.flag = script.flag("pre-load_tips",f"{data_setting_path}\\pre-load_tip_text_sign")
check_file_flag:script.flag = script.flag("check_files",f"{data_setting_path}\\check_file_sign")
write_log_flag:script.flag = script.flag("write_log",f"{data_setting_path}\\logging\\logging_sign")


def test_started() -> None:
    "在主程序开始执行时额外执行的命令，可修改，可以用于测试traceback等"




#######################################################################################################
######################################一条不怎么好看的分割线#############################################
#######################################################################################################

def main():
    "工具箱，启动---------------！"
    try:

        while True:

            test_started()
            
            os.chmod(current_directory,0o777)

            if len(sys.argv) == 0:
                write_log(script_filename,script_PID,1,"未获取到命令行参数")
            else:
                write_log(script_filename,script_PID,1,f"获取到的命令行参数：本身路径（{sys.argv[0]}），其他参数：{sys.argv[1::1]}（共计{len(sys.argv)-1}个）")

                
            print("-----------------启动中-----------------")
            print("启动中，请稍等......")
            
            os.system("title 真的啥也不是啊的工具箱-正在启动")
            write_log(script_filename,script_PID,1,"工具箱，启动！(时间为%s,%s)"%(starttime,starttime_str))


            # 将已经启动的次数增加1
            startedtimes = read_file_to_variables("%s\\started_times.txt"%data_setting_path)
            write_log(script_filename,script_PID,1,"读取%s\\started_times.txt作为启动次数......"%data_setting_path)
            startedtimes_str = str(startedtimes)
            trans0 = str(startedtimes_str).maketrans("","",".")
            transstr = startedtimes_str.translate(trans0)
            if transstr.isnumeric() == False:          # 文件没了/空了就重置启动次数为1
                write_log(script_filename,script_PID,3,"启动次数记录文本中的内容无效......将会重置启动次数为1.0")
                show_msgbox("错误","记录启动次数的文本文档损坏了......将会重置为第一次启动（按任意键继续）")
                os.system("pause > nul")
                startedtimes = 1.0
            else:
                startedtimes += 1.0
            write_log(script_filename,script_PID,1,"这是第%d次启动了，加油，不要爆炸"%(startedtimes))
            write_textfile("%s\\started_times.txt"%data_setting_path,startedtimes) # 保存数据
            if (startedtimes + 1) % 10 == 0:
                write_log(script_filename,script_PID,1,"下次启动将会检查文件。")
                checkfiles_nextstart = True

            showstartcompletedpercent = script.flag.get_status(show_percent_flag) 
            # 其实也可以直接 show_percent_flag.get_status() 的，但是编译器不显示（我有强迫症）
            checkfiles = script.flag.get_status(check_file_flag)
            firststart = script.flag.get_status(first_start_flag)
            preloadtips = script.flag.get_status(pre_load_tips_flag)
            if script.flag.get_status(write_log_flag) == False:
                write_log(script_filename,script_PID,1,"日志记录标志文件不存在，将会关闭日志记录......")
                logging = False
            else:
                write_log(script_filename,script_PID,1,"日志记录标志文件存在，将继续日志记录......")
                logging = True



            write_log(script_filename,script_PID,1,"切换代码页到%s......"%default_code_page)
            result = chcp(default_code_page)
            if result == 1:
                show_msgbox("警告","代码页切换失败......可能会出现未知问题")
                print("(按任意键继续)")
                os.system("pause > nul")
                write_log(script_filename,script_PID,2,"代码页切换失败，可能会出现未知问题......")
            else:
                write_log(script_filename,script_PID,1,"代码页切换完成。")
            # 如果系统信息未知就获取一下系统版本
            if not exist("%s\\not_running_on_WIN11"%data_setting_path) and not exist("%s\\running_on_WIN11"%data_setting_path):
                write_log(script_filename,script_PID,1,"获取当前运行的windows版本......")
                if showstartcompletedpercent:
                    percentage_ui(0.0,"获取系统信息",1,1)
                else:
                    print("获取系统信息......")
                windows_system_info = subp.getoutput("systeminfo /FO CSV")
                windows_version = str(windows_system_info).splitlines()[1].split(",")[1]
                if windows_version.find("Windows 11") == -1:
                    write_log(script_filename,script_PID,1,"当前运行的不是win11，写入%s\\not_running_on_WIN11......"%data_setting_path)
                    write_textfile("%s\\not_running_on_WIN11"%data_setting_path,"别看了，你很正常\nWIN11的加载进度显示不好，方块也是半角（只占一个字符大小）")
                else:
                    write_log(script_filename,script_PID,1,"当前运行的是win11，写入%s\\running_on_WIN11......"%data_setting_path)
                    write_textfile("%s\\running_on_WIN11"%data_setting_path,"WIN11的加载进度显示不好，方块也是半角（只占一个字符大小）,所以只能和别的区分开了")

            if exist("%s\\running_on_WIN11"%data_setting_path):
                write_log(script_filename,script_PID,1,"%s\\running_on_WIN11存在，设置为在win11上运行......"%data_setting_path)
                running_on_win11 = True
            else:
                write_log(script_filename,script_PID,1,"%s\\running_on_WIN11不存在，设置为不在win11上运行......"%data_setting_path)
                running_on_win11 = False

            # 同步当前路径到指定文件
            write_log(script_filename,script_PID,1,"同步当前路径(%s)至文件extensions\\data\\current_directory(1/2)......"%(current_directory))
            if showstartcompletedpercent:
                percentage_ui(0.0,"同步路径",1,2)
            else:
                print("同步路径......")
            write_textfile("extensions\\data\\current_directory",current_directory,"ANSI",cover=True)
            write_log(script_filename,script_PID,1,"同步路径至文件modules\\current_directory(2/2)......")
            if showstartcompletedpercent:
                percentage_ui(0.1,"同步路径",2,2)
            write_textfile("modules\\current_directory",current_directory,"ANSI",cover=True)


            checkfiles = False

            write_log(script_filename,script_PID,1,"开始读取%s......"%options_file_name)

            # 寻找预加载提示文本的标志文件
            if showstartcompletedpercent:
                percentage_ui(0.2,"预读文件",1,1)
            else:
                print("查看文件......")
                        
            if preloadtips:  
                write_log(script_filename,script_PID,1,"此次需要读取提示文本。")
                if checkfiles:
                    write_log(script_filename,script_PID,1,"此次启动会检查文件。")
                    tips_num = read_file_to_variables("%s\\number_of_skills.txt"%data_setting_path)     # tips_in_script.txt中文本行数的总和
                    write_log(script_filename,script_PID,-1,"tips_in_script.txt中的项目数：%d"%(tips_num)) 
                    options_num = read_file_to_variables("%s\\number_of_props.txt"%data_setting_path)   # 配置文档中文本行数的总和
                    write_log(script_filename,script_PID,-1,"%s中的项目数：%d"%(options_file_name%options_num))
                    file_num = read_file_to_variables("%s\\number_of_files.txt"%data_setting_path)     # file_list.txt中文本行数的总和
                    write_log(script_filename,script_PID,-1,"file_list.txt中的项目数：%d"%(file_num)) 
                    file_percent = file_num + 3
                    tips_percent = round((100 - file_percent) * tips_num / (options_num + tips_num))
                    options_percent = 100 - tips_percent - file_percent         
                    write_log(script_filename,script_PID,-1,"%s,file_list.txt,tips_in_script.txt的占比：%d:%d:%d"%(options_file_name,options_percent,file_percent,tips_percent)) 
                else:
                    write_log(script_filename,script_PID,1,"此次启动不会检查文件。")
                    tips_num = read_file_to_variables("%s\\number_of_skills.txt"%data_setting_path)     # tips_in_script.txt中文本行数的总和
                    write_log(script_filename,script_PID,-1,"tips_in_script.txt中的项目数：%d"%(tips_num)) 
                    options_num = read_file_to_variables("%s\\number_of_props.txt"%data_setting_path)   # 配置文档中文本行数的总和
                    write_log(script_filename,script_PID,-1,"%s中的项目数：%d"%(options_file_name,options_num))
                    tips_percent = round(100*tips_num/(options_num+tips_num))
                    options_percent = 100 - tips_percent       
                    write_log(script_filename,script_PID,-1,"%s,tips_in_script.txt的占比：%d:%d"%(options_file_name,options_percent,tips_percent)) 
            else:
                write_log(script_filename,script_PID,1,"此次启动不需要读取提示文本。")
                if checkfiles:
                    write_log(script_filename,script_PID,1,"此次启动会检查文件。")
                    loaded_tips = False
                    file_num = read_file_to_variables("%s\\number_of_files.txt"%data_setting_path)     # file_list.txt中文本行数的总和
                    file_percent = file_num + 3
                    options_percent = 100 - file_percent
                else:
                    write_log(script_filename,script_PID,1,"此次启动不会检查文件。")
                    options_num = read_file_to_variables("%s\\number_of_props.txt"%data_setting_path)
                    write_log(script_filename,script_PID,-1,"%s中的项目数：%d（占比100）"%(options_file_name,options_num))
                    options_percent = 100 
                    
            # 设置主界面的小提示文本
            write_log(script_filename,script_PID,1,"设置提示文本......")
            a_little_tip_main_1 = "其实这些选项只需要输入数字回车就行"
            a_little_tip_main_2 = "在主界面输入某些特殊内容可能触发彩蛋（比如开发者的生日）"
            a_little_tip_main_3 = "功能号代码的格式为主功能号-次功能号-...，依此类推"
            a_little_tip_main_4 = "用功能7-11-2关闭日志能提升速度，但建议打开（我可以修bug，日志在data\\log里面）"
            a_little_tip_main_5 = "真的啥也不是啊是个fvv（说实话在你知道吗里也提到过）"
            a_little_tip_main_6 = "手表无法开机时可以用超级恢复救砖，教程网上有"
            a_little_tip_main_7 = "有些时候不一定要找别人问问题，可以自己上网搜索"
            a_little_tip_main_8 = f"这个工具箱已经存在了{(time.localtime().tm_mon-10)+(time.localtime().tm_year-2023)*12}个月了"
            a_little_tip_main_9 = "只按一次ctrl+c是不能终止脚本的（因为会触发崩溃挽救系统）"

            # 可以自己加项目，但是项目的总和要写在下面
            numberoftips = 9

            # 设置特殊的小提示文本
            a_little_tip_christmas_special =             "今天是圣诞节！Merry Christmas！"
            a_little_tip_new_year_special =              "今天是元旦节！元旦节快乐！"
            a_little_tip_lunar_new_year_special =        "今天是大年初一！祝全家春节快乐团圆，迎接新的一年！"
            a_little_tip_stay_up_late_special =          "熬夜可不是个好习惯哦，早点睡吧！"
            a_little_tip_lantern_festival_special =      "今天是元宵节，不打算吃点汤圆什么的吗？（我南方人，不知道北方吃什么）"
            a_little_tip_tree_planting_day_special=      "今天是植树节，但就算不去植树也可以保护环境，比如随手关灯之类的"
            a_little_tip_fools_day_special =             "愚人节快乐！"
            a_little_tip_tomb_sweeping_day_special=      "是清明节，该探望一下祖先了吧"
            a_little_tip_labour_day_special =            "今天是劳动节，但不管在哪一天都不能忽略劳动者们的贡献"
            a_little_tip_teenager_day_special =          "今天是青年节 - 属于我们的节日！"
            a_little_tip_mothers_day_special =           "今天是母亲节，不去给她点祝福什么的吗？"
            a_little_tip_childrens_day_special =         "儿童节！如果你还在12岁或者以下的话，儿童节快乐！"
            a_little_tip_dragon_boat_festival_special=   "端午安康！（我总不能说快乐吧）"
            a_little_tip_weather_cooling_special =       "最近天气将会变冷，注意一下保暖，小心着凉了！"
            a_little_tip_fathers_day_special =           "今天是父亲节，去给他一个祝福吧！"
            a_little_tip_partys_day_special =            "今天是建党节，如果平时有兴趣可以去博物馆或者在网络上了解党的历史"
            a_little_tip_weather_heating_special =       "最近天气将会变热，注意一下穿着和避暑，身体最重要！"







            
            
            # 读取配置文档
            if showstartcompletedpercent:
                percentage_ui(0.4,"读取%s"%options_file_name,0,0)
            else:
                print("读取%s......"%options_file_name)
            nowtime = time.time()
            write_log(script_filename,script_PID,1,"开始读取%s，时间戳:%s"%(options_file_name,nowtime))
            options = read_variable_file(options_file_name,True,"读取%s"%options_file_name,0,options_percent,True)
            if options == -1:                               # 配置文档不存在时
                write_log(script_filename,script_PID,3,"聪明，%s不见了，将会询问用户是否修复"%options_file_name)
                show_msgbox("出错了！","文件夹中的%s（配置文件）不见了......\n需要修复它来重新启动，但是所有数据将会重置。"%options_file_name)
                print("需要继续吗？（输入yes继续，其他取消）")
                inputmsg = str(input("你的选项："))
                if inputmsg.upper() == "YES":
                    write_log(script_filename,script_PID,1,"开始修复%s......"%options_file_name)
                    update_options(BASE_OPTIONS,"add","firststart",True,options_file_name,"//这东西先前炸过一次（鬼晓得什么原因）\n//修复时间：%s(%s)"%(time.time(),get_time()))
                    write_log(script_filename,script_PID,1,"重置标志状态......")
                    show_percent_flag.change(True)
                    pre_load_tips_flag.change(False)
                    check_file_flag.change(False)
                    write_log(script_filename,script_PID,1,"修复完成！")
                    print("修复完成，按任意键重新启动应该就可以了（大概吧）")
                    os.system("pause > nul")
                    continue
                else:
                    print("行吧，那么按任意键退出")
                    pause()
                    exit(0)
            else:                 
                if showstartcompletedpercent:
                    percentage_ui(options_percent,"解析数据",1,1)         
                else:
                    print("解析数据......")                
                for i in options.keys():                
                        prop = str(i)
                        value = options[i] 
                        if value == True or value == False:
                            command = str("%s=%s"%(prop,value))         
                        else:
                            value = str(value)
                            command = str("%s='%s'"%(prop,value))
                        exec(command)
                        
            readoptionstime = time.time() - nowtime         # 计算时间
            readoptionspeed = len(options)/readoptionstime  # 计算读取速度
            write_log(script_filename,script_PID,1,"读取%s完毕，%s秒内读取了%s条（%s条/秒）"% \
                (options_file_name,readoptionstime,len(options),readoptionspeed))


            # 修改标志文件和options.ini不同步的情况

            # 检查文件的配置
            if checkfiles == True and (not exist("%s\\check_file_sign"%data_setting_path)):
                write_log(script_filename,script_PID,1,"检查到%s中检查文件的设置为True但是没有出现标志文件，将会添加......"%options_file_name)
                write_textfile("%s\\check_file_sign"%data_setting_path,"根据%s中的设置临时改动，时间：%s(%s)"%(options_file_name,time.time(),get_time()))
                
            elif checkfiles == False and exist("%s\\check_file_sign"%data_setting_path):
                write_log(script_filename,script_PID,1,"检查到%s中检查文件的设置为False但是出现了标志文件，将会移除......"%options_file_name)
                if exist("%s\\check_file_sign"%data_setting_path):os.remove("%s\\check_file_sign"%data_setting_path)

            # 预读取提示文本的配置
            if preloadtips == True and (not exist("%s\\pre-load_tip_text_sign"%data_setting_path)):
                write_log(script_filename,script_PID,1,"检查到%s中读取文本提示的设置为True但是没出现标志文件，将会添加......"%options_file_name)
                write_textfile("%s\\pre-load_tip_text_sign"%data_setting_path,"根据%s中的设置临时改动，时间：%s(%s)"%(options_file_name,time.time(),get_time()))
                
            elif preloadtips == False and exist("%s\\pre-load_tip_text_sign"%data_setting_path):
                write_log(script_filename,script_PID,1,"检查到o%s中读取文本提示的设置为False但是出现了标志文件，将会移除......"%options_file_name)
                if exist("%s\\pre-load_tip_text_sign"%data_setting_path):os.remove("%s\\pre-load_tip_text_sign"%data_setting_path)
                
                
                
            # 重新更新启动进度的计算
            if showstartcompletedpercent:
                percentage_ui(options_percent,"更新启动进度",1,1)
            if preloadtips == True: 
                write_log(script_filename,script_PID,1,"更新配置，此次需要读取提示文本......")
                if checkfiles == True:
                    write_log(script_filename,script_PID,1,"更新配置，此次启动将会检查文件......")
                    tips_num = read_file_to_variables("%s\\number_of_skills.txt"%data_setting_path)     # tips_in_script.txt中文本行数的总和
                    write_log(script_filename,script_PID,-1,"tips_in_script.txt中的项目数：%d"%(tips_num)) 
                    options_num = read_file_to_variables("%s\\number_of_props.txt"%data_setting_path)   # 配置文件中文本行数的总和
                    write_log(script_filename,script_PID,-1,"%s中的项目数：%d"%(options_file_name,options_num))
                    file_num = read_file_to_variables("%s\\number_of_files.txt"%data_setting_path)     # file_list.txt中文本行数的总和
                    write_log(script_filename,script_PID,-1,"file_list.txt中的项目数：%d"%(file_num)) 
                    file_percent = file_num + 3
                    tips_percent = round((100 - file_percent) * tips_num / (options_num + tips_num))
                    options_percent = 100 - tips_percent - file_percent         
                    write_log(script_filename,script_PID,-1,"%s,file_list.txt,tips_in_script.txt的占比：%d:%d:%d"%(options_file_name,options_percent,file_percent,tips_percent)) 
                else:
                    write_log(script_filename,script_PID,1,"更新配置，此次启动不会检查文件......")
                    tips_num = read_file_to_variables("%s\\number_of_skills.txt"%data_setting_path)     # tips_in_script.txt中文本行数的总和
                    write_log(script_filename,script_PID,-1,"tips_in_script.txt中的项目数：%d"%(tips_num)) 
                    options_num = read_file_to_variables("%s\\number_of_props.txt"%data_setting_path)   # 配置文件中文本行数的总和
                    write_log(script_filename,script_PID,-1,"%s中的项目数：%d"%(options_file_name,options_num))
                    tips_percent = round(100*tips_num/(options_num+tips_num))
                    options_percent = 100 - tips_percent       
                    write_log(script_filename,script_PID,-1,"%s,tips_in_script.txt的占比：%d:%d"%(options_file_name,options_percent,tips_percent)) 
            else:
                write_log(script_filename,script_PID,1,"更新配置，此次启动不需要读取提示文本......")
                if checkfiles == True:
                    write_log(script_filename,script_PID,1,"更新配置，此次启动会检查文件......")
                    loaded_tips = False
                    file_num = read_file_to_variables("%s\\number_of_files.txt"%data_setting_path)     # file_list.txt中文本行数的总和
                    file_percent = file_num + 3
                    options_percent = 100 - file_percent
                else:
                    write_log(script_filename,script_PID,1,"更新配置，此次启动不会检查文件......")
                    options_num = read_file_to_variables("%s\\number_of_props.txt"%data_setting_path)
                    write_log(script_filename,script_PID,-1,"%s中的项目数：%d（占比100）"%(options_file_name,options_num))
                    options_percent = 100     


            if checkfiles == True:
                nowtime = time.time()
                write_log(script_filename,script_PID,1,"开始校验文件，当前时间：%s(%s)"%(time.time(),get_time()))
                print("校验文件......")
                if showstartcompletedpercent:
                    percentage_ui(options_percent,"校验文件(单文件夹)",1,7)
                print("校验文件夹：%s\\"%data_path)
                write_log(script_filename,script_PID,-1,"校验文件：%s\\"%data_path)
                # 当data文件夹不存在时
                if not exist("%s\\"%data_path):
                    write_log(script_filename,script_PID,4,"%s文件夹不见了，脚本将会无法运行，退出......"%data_path)    
                    show_msgbox("出错了！","%s文件夹不见了.....\n无法继续启动，可以从原下载地址下载一次补全文件再来启动"%data_path,True,True,1)

                if showstartcompletedpercent:percentage_ui(options_percent+0.5,"校验文件(单文件夹)",2,7)
                print("校验文件夹：%s\\"%cache_path)
                write_log(script_filename,script_PID,-1,"校验文件：%s\\"%cache_path)
                # 当cache文件夹不存在时
                if not exist("%s\\"%cache_path):
                    write_log(script_filename,script_PID,2,"cache文件夹不见了，将会重新创建，但可能会出现未知问题......")    
                    show_msgbox("警告","%s文件夹不见了.....\n这可能会使脚本出现未知问题，已经重新创建原来的目录（按任意键继续启动）"%data_path)
                    os.mkdir("cache")
                    write_textfile("%s\\fixed"%cache_path,"最近修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                    os.system("pause > nul")

                if showstartcompletedpercent:percentage_ui(options_percent+1,"校验文件(单文件夹)",3,7)
                print("校验文件：backups\\")  
                write_log(script_filename,script_PID,-1,"校验文件：backups\\")
                # 当backups文件夹不存在时
                if not exist("backups\\"):
                    write_log(script_filename,script_PID,3,"backups文件夹不见了，将会重新创建，所有备份文件可能已经丢失......")   
                    os.mkdir("backups")
                    write_textfile("backups\\fixed","最近修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                    show_msgbox("警告","backups文件夹不见了.....\n所有备份文件已经丢失，已经重新创建原来的目录（按任意键继续启动）")
                    os.system("pause > nul")

                if showstartcompletedpercent:percentage_ui(options_percent+1.5,"校验文件(单文件夹)",4,7)
                print("校验文件：edxposed\\")
                write_log(script_filename,script_PID,-1,"校验文件：edxposed\\")
                # 当edxposed文件夹不存在时
                if not exist("edxposed\\"):
                    write_log(script_filename,script_PID,3,"edxopsed文件夹不见了，将会无法使用一键安装edxposed功能......")   
                    show_msgbox("警告","edxposed文件夹不见了.....\n一键安装edxposed功能将不可用（按任意键继续启动）")
                    cant_use_install_edxposed = True            # 设置一键安装edxposed不可用
                    os.system("pause > nul")

                if showstartcompletedpercent:percentage_ui(options_percent+2,"校验文件(单文件夹)",5,7)
                write_log(script_filename,script_PID,-1,"校验文件：extensions\\")
                print("校验文件：extensions\\")
                # 当extensions文件夹不存在时
                if not exist("extensions\\"):
                    write_log(script_filename,script_PID,3,"extensions文件夹不见了，所有拓展包可能已经丢失.....")
                    os.mkdir("extensions")
                    write_textfile("extensions\\fixed","最近修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                    show_msgbox("警告","extensions文件夹不见了......\n已经重新创建目录，但是所有拓展包已经丢失（按任意键继续启动）")
                    os.system("pause > nul")
                    
                if showstartcompletedpercent:percentage_ui(options_percent+2.5,"校验文件(单文件夹)",6,7)
                print("校验文件：systrace\\")  
                write_log(script_filename,script_PID,-1,"校验文件：systrace\\")
                # 当systrace文件夹不存在时
                if not exist("systrace\\"):
                    write_log(script_filename,script_PID,3,"systrace文件夹不见了，可能会出现未知问题.....")
                    os.mkdir("systrace")
                    write_textfile("systrace\\fixed","最近修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                    show_msgbox("警告","systrace文件夹不见了......\n已经重新创建目录，问题不是很大，但以后更新可能会出现未知问题（按任意键继续启动）")
                    os.system("pause > nul")  

                if showstartcompletedpercent:percentage_ui(options_percent+3,"校验文件(单文件夹)",7,7)
                print("校验文件：saves\\")
                write_log(script_filename,script_PID,-1,"校验文件：saves\\")
                # 当saves文件夹不存在时
                if not exist("saves\\"):
                    write_log(script_filename,script_PID,3,"saves文件夹不见了，所有保存数据已经丢失......")
                    os.mkdir("saves")
                    write_textfile("saves\\fixed","最近修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                    show_msgbox("警告","saves文件夹不见了......\n已经重新创建了目录，所有保存的数据可能已经丢失（按任意键继续启动）")
                    os.system("pause > nul")  
                    
                # 校验其他文件
                file_list = text_file_readlines("data\\file_list.txt","ANSI")
                write_textfile("%s\\number_of_files.txt"%data_setting_path,str(len(file_list)))
                add_file_percent = (file_percent-3) / len(file_list)
                bootpercent = options_percent + 3
                checked_file_num = 0
                missed_file_num = 0
                missed_file = {}
                for reading_file_num in range(len(line_list(file_list))):
                    bootpercent += add_file_percent
                    checked_file_num += 1
                    checking_file = str(line_list(file_list,reading_file_num+1))
                    checking_file = checking_file.split(";",4)                      # 在里面按照分号分割（可以自己去看看那个文本文档） 
                    checking_file_name = checking_file[0]                           # 文件名
                    if showstartcompletedpercent:percentage_ui(bootpercent,"校验文件(单文件)",checked_file_num,len(file_list)) # 加载动画
                    print("校验文件：%s"%(checking_file_name))                       # 输出校验的文件名
                    write_log(script_filename,script_PID,-1,"校验文件：%s"%(checking_file_name))
                    checking_file_desc = checking_file[1]                           # 文件描述（description，懒得写了）
                    checking_file_dangernum = checking_file[2]                      # 文件丢失的风险指数
                    checking_file_disabledfunc = checking_file[3]                   # 损坏的功能代号，刷机=1，adb=2，基本功能=4，可以叠加的
                    checking_file_disabledfunc = checking_file_disabledfunc[0]      # 因为损坏功能代号只有一位数，所以只取第一位就好
                    if not exist(checking_file_name):
                        write_log(script_filename,script_PID,2,"检查到文件丢失：%s"%checking_file_name) 
                        missed_file_num += 1
                        missed_file[checking_file_name] = "%s,%s,%s"%(checking_file_desc,checking_file_dangernum,checking_file_disabledfunc)
                        # 上面那一行就是在丢失文件的字典中丢失文件名的项的的值为(描述，风险值，损坏功能号)
                total_danger_num = 0
                file_name_display = ""
                if missed_file_num >= 1:
                    for file_name in missed_file.keys():    # 遍历所有丢失文件列表的项目
                        file_settings = str(missed_file[file_name]).split(",",3)
                        file_desc = file_settings[0]
                        file_dangernum = file_settings[1]
                        total_danger_num += int(file_dangernum)
                        file_disabledfunc = int(file_settings[2])
                        file_disabledfunc_text = ""
                        if file_disabledfunc == 0:file_disabledfunc_text = "对整体功能影响不大\n"
                        while file_disabledfunc >= 1:
                            if file_disabledfunc >= 4:
                                file_disabledfunc_text = "%s可能影响工具箱基本功能\n"%file_disabledfunc_text
                                file_disabledfunc -= 4
                                basic_features_broken = True
                            if file_disabledfunc >= 2:
                                file_disabledfunc_text = "%s可能影响使用adb的功能\n"%file_disabledfunc_text
                                file_disabledfunc -= 2
                                adb_features_broken = True
                            if file_disabledfunc >= 1:
                                file_disabledfunc_text = "%s可能影响使用刷机的功能\n"%file_disabledfunc_text
                                file_disabledfunc -= 1
                                fh_features_broken = True
                        if file_name_display != "null":
                            file_name_display = str("\n%s-------------------------------------\n文件名：%s\n描述：%s\n危险系数：%s\n%s"    \
                                %(file_name_display,file_name,file_desc,file_dangernum,file_disabledfunc_text))
                    write_log(script_filename,script_PID,2,"经分析后得到文件丢失的总共风险值为%d"%total_danger_num) 
                else:
                    write_log(script_filename,script_PID,1,"经检查，在根目录无文件丢失")
                checkfiletime = time.time() - nowtime
                write_log(script_filename,script_PID,1,"文件检查完成，总共时间：%s"%checkfiletime)
                checkfilespeed = len(file_list) / checkfiletime
                write_log(script_filename,script_PID,1,"校验文件完毕，%s秒内读取了%s条（%s条/秒）"% \
                    (checkfiletime,len(file_list),checkfilespeed))
                

            # 调整日志记录开关的状态
            if logging == True:
                write_log_flag.change(True)
            else:
                write_log_flag.change(False)

            if first_start_flag.get_status(): # 首次启动标志
                firststart = True
                write_log(script_filename,script_PID,1,"first_start_sign存在，此次为第一次启动。")
            else:
                if firststart == True:
                    first_start_flag.change(True)
                    write_log(script_filename,script_PID,1,"first_start_sign不存在，但在%s中firststart为True，所以此次可能为第一次启动。"%options_file_name)
                else:
                    write_log(script_filename,script_PID,1,"first_start_sign不存在，%s中firststart也为False，所以此次不为第一次启动。"%options_file_name)

            write_textfile("%s\\number_of_props.txt"%data_setting_path,str(len(options)))

            if firststart == True:write_log(script_filename,script_PID,1,"首次启动，跳过读取提示文本")
            if preloadtips == True and firststart == False:
                nowtime = time.time()
                print("读取tips_in_script.txt......")
                write_log(script_filename,script_PID,1,"开始读取tips_in_script.txt，时间戳:%s"%(nowtime))
                tips = read_variable_file("data\\tips_in_script.txt",True,"读取tips_in_script.txt",100-tips_percent,100,False)
                if tips == -1:                               # 提示文本不存在时
                    write_log(script_filename,script_PID,2,"没有检测到tips_in_script.txt，将会通知用户")
                    show_msgbox("警告","data\\tips_in_script.txt不见了......\n可能会出现某些未知问题（懒得去探索那些bug）")
                    os.system("pause>nul")
                else:                 
                    number_of_skills = 0   
                    loaded_tips = True                       
                    for i in tips.keys():
                            prop = str(i)
                            value = tips[i] 
                            if "a_little_skill_" in prop:
                                number_of_skills += 1
                            if value == True or value == False:
                                command = str("%s=%s"%(prop,value))         
                            else:
                                value = str(value)
                                command = str("%s='%s'"%(prop,value))
                            exec(command)
                readtipstime = time.time() - nowtime         # 计算时间
                readtipspeed = len(tips)/readtipstime  # 计算读取速度
                write_log(script_filename,script_PID,1,f"共计{number_of_skills}条小技巧，写入{data_setting_path}\\number_of_skills.txt")
                write_textfile(f"{data_setting_path}\\number_of_skills.txt",number_of_skills)
                write_log(script_filename,script_PID,1,"读取tips_in_script.txt完毕，%s秒内读取了%s条（%s条/秒）"% \
                    (readtipstime,len(tips),readtipspeed))
            else:
                write_log(script_filename,script_PID,1,"preloadtips=False，将会移除pre-load_tip_text_sign")
                if exist("%s\\pre-load_tip_text_sign"%data_setting_path):os.remove("%s\\pre-load_tip_text_sign"%data_setting_path)

            if checkfiles == True and missed_file_num >= 1:
                show_msgbox("警告","检测到当前在脚本所在根目录有以下文件丢失:\n%s-------------------------------------\n文件数量总计：%d\n风险系数总计：%d\n试着将丢失的文件下载回来，\n问题可能会得到解决。\n（按任意键继续启动）"%(file_name_display,missed_file_num,total_danger_num))
                write_log(script_filename,script_PID,1,"已经向用户展示丢失文件列表")
                write_log(script_filename,script_PID,1,"重置检查文件为否")
                update_options(options,"add","checkfiles",False)
                checkfiles = False
            boottotaltime = time.time() - starttime
            if checkfiles == True and missed_file_num >= 1:pause(showtext=False)

            if firststart == True:  # 第一次启动时
                write_log(script_filename,script_PID,1,"首次启动，重置用户设置......")
                write_log(script_filename,script_PID,1,"重置启动次数......")
                startedtimes = 0.0
                write_textfile("%s\\started_times.txt"%data_setting_path,"0.0")
                write_log(script_filename,script_PID,1,"重置运行系统版本的设置......")
                if exist("%s\\running_on_WIN11"%data_setting_path):os.remove("%s\\running_on_WIN11"%data_setting_path)
                if exist("%s\\not_running_on_WIN11"%data_setting_path):os.remove("%s\\not_running_on_WIN11"%data_setting_path)
                write_log(script_filename,script_PID,1,"重置无线连接记录......")
                write_textfile("%s\\wireless_adb_ip.txt"%data_setting_path,"unknown")
                write_log(script_filename,script_PID,1,"重置关闭日志记录的提示设置为始终显示......")
                write_textfile("%s\\turn_off_logging_tip.txt"%data_setting_path,"show")
                write_log(script_filename,script_PID,1,"重置缺失文件的提示设置为始终显示......")
                write_textfile("%s\\file_missing_tip.txt"%data_setting_path,"show")


                # 使用前的设置

                write_log(script_filename,script_PID,1,"进入设置和用前须知")
                write_log(script_filename,script_PID,1,"展示前言......")
                cls()
                notice = text_file_readlines("data\\notice.txt")
                print("--------------------前言--------------------")
                for text in notice:
                    print(text,end="")
                pause(showtext=True)
                print("--------------------初入--------------------")

                print("在开始使用以前，需要了解一些关于你的信息\nemmm......你是否有光敏性癫痫病史？（输入yes为是，no为否，默认为是，不分大小写）\
    \n小提示：输入文本的时候需要在输入完以后按一下回车（Enter）键脚本才会继续运行\n如果发现按了按键却没有显示输入内容可以试着点击一次\
    命令窗口后再输入")
                write_log(script_filename,script_PID,1,"调查用户偏好：有没有光敏性癫痫？？")
                choosenum = choose(["yes","no"])    
                if choosenum != 2:
                    write_log(script_filename,script_PID,1,"好吧看来他有。。。将变量noflashlight设置为True......")
                    print("了解了，接下来这个程序不会有高频的彩色闪烁\n我真的不想摊上事，谢谢你的理解")  
                    noflashlight = True  
                    update_options(options,"add","noflashlight",True)
                    update_options(options,"add","firststart",False)
                    first_start_flag.change(False) 
                else:
                    write_log(script_filename,script_PID,1,"并没有，将变量noflashlight设置为False......")
                    print("了解了，接下来这个程序将会在需要强调的地方适当闪烁\n我怕某些人没有注意到那些需要强调的地方\n\
    所以，谢谢你的理解") 
                    noflashlight = False
                    update_options(options,"add","noflashlight",False)
                    update_options(options,"add","firststart",False)
                    first_start_flag.change(False)
                pause(showtext=True)
                print("""--------------------------------------------
    请设置工具箱显示的颜色（设置的好看着舒服点）
    输入的值应当为两个数字/字母，第一个对应背景，第二个对应前景（文字的颜色）
    以下是可以输入的数字，例如黑底白字输入07(字母可以是小写)
            0 = 黑色       8 = 灰色
            1 = 蓝色       9 = 淡蓝色
            2 = 绿色       A = 淡绿色
            3 = 浅绿色     B = 淡浅绿色
            4 = 红色       C = 淡红色
            5 = 紫色       D = 淡紫色
            6 = 黄色       E = 淡黄色
            7 = 白色       F = 亮白色
    如果不输入或者输入错误的值将会在启动前恢复黑底白字
    --------------------------------------------""")
                while True:
                    inputmsg = str(input("你的选项："))
                    if charinstr(inputmsg.upper(),"1234567890ABCDEF") == False:
                        print("输入的字符不正确，将会重新输入......")
                        continue
                    if len(inputmsg) != 2:
                        print("输入的不是一个两位数.......请求重新输入")
                        continue
                    if charinstr(inputmsg.upper(),"1234567890ABCDEF") == True:
                        update_options(options,"add","defaultcolor",inputmsg)
                        defaultcolor = inputmsg
                        print("设置成功！")
                        break
                    else:
                        print("输入的字符不正确，将会重新输入......")
                print("将会在3秒后重新读取......")
                time.sleep(3.0)
                continue # 跳出整个大循环再来一次 


            # 启动adb服务
            
            if showstartcompletedpercent:percentage_ui(100,"启动ADB服务",1,1)
            else:print("启动ADB服务......")
            if not (adbserverport == 5037 or adbserverport == "5037"):
                cmd_environment_variables["ANDROID_ADB_SERVER_PORT"] = adbserverport
                print("(端口号已更改为%s)"%adbserverport)
                change_adb_server_port(adbserverport)
            output = run_command("adb devices","UTF-8",False)
            if "* daemon started successfully" not in output and output != ""  and "List" not in output:
                write_log(script_filename,script_PID,2,"adb服务可能没有正常启动......")
                print("adb服务可能没有正常启动......（按任意键继续）")
                pause(False)
            elif "failed to start daemon" in output:
                write_log(script_filename,script_PID,3,"adb服务启动失败......")
                print("adb服务启动失败......请尝试用功能7-2-6修复")
                pause(False)


            # 读取完成
            if showstartcompletedpercent:percentage_ui(100,"启动完毕",1,1)
            print("完成！")
            write_log(script_filename,script_PID,1,"启动完成！")
            print("-----------------启动速度-----------------")
            print("启动花费时间：%s秒"%(round(boottotaltime,5)))
            print("读取%s的速度：%s条/秒"%(options_file_name,round(readoptionspeed,4)))
            if preloadtips == True : print("读取tips_in_script.txt的速度：%s条/秒"%(round(readtipspeed,4)))
            if checkfiles == True : print("校验文件的速度：%s条/秒"%(round(checkfilespeed,4)))
            write_log(script_filename,script_PID,1,"读取%s的速度：%s条/秒"%(options_file_name,round(readoptionspeed,4)))
            if preloadtips == True: write_log(script_filename,script_PID,1,"读取tips_in_script.txt的速度：%s条/秒"%(round(readtipspeed,4)))
            if checkfiles ==  True: write_log(script_filename,script_PID,1,"校验文件的速度：%s条/秒"%(round(checkfilespeed,4)))
            if preloadtips == True: 
                readfileavgspeed = (readoptionspeed + readtipspeed) / 2
            else:
                readfileavgspeed = readoptionspeed

            if readfileavgspeed >=200:
                print("这速度是真的离谱")
                write_log(script_filename,script_PID,1,"这速度高的离谱的有点过分")
            elif readfileavgspeed >= 100 and readfileavgspeed <200:
                print("这速度已经非常快了")
                write_log(script_filename,script_PID,1,"这速度非常非常高了")
            elif readfileavgspeed >= 50 and readfileavgspeed <100:
                print("这速度已经很快了")
                write_log(script_filename,script_PID,1,"这速度已经算很高很高的了")
            elif readfileavgspeed >= 20 and readfileavgspeed <50:
                print("这速度已经相当快了")
                write_log(script_filename,script_PID,1,"这速度是相当的高")
            elif readfileavgspeed >= 10 and readfileavgspeed <20:
                print("这速度算比较快的")
                write_log(script_filename,script_PID,1,"这速度算快的了")
            elif readfileavgspeed >= 5 and readfileavgspeed <10:
                print("这速度算正常")
                write_log(script_filename,script_PID,1,"这速度算中等偏上的")
            elif readfileavgspeed >= 3 and readfileavgspeed <5:
                print("这速度有一些慢")
                write_log(script_filename,script_PID,1,"这速度和我家电脑差不多，应该算慢的")
            elif readfileavgspeed >= 2 and readfileavgspeed <3:
                print("这速度相当慢了")
                write_log(script_filename,script_PID,1,"这速度是相当慢")
            elif readfileavgspeed >= 1 and readfileavgspeed <2:
                print("这速度非常慢了")    
                write_log(script_filename,script_PID,1,"这速度非常慢了")
            elif readfileavgspeed <1:
                print("这速度还不是一般的慢")
                write_log(script_filename,script_PID,1,"这速度慢得离谱")
            print("------------------------------------------")
            if read_file_to_variables("%s\\turn_off_logging_tip.txt"%data_setting_path) != "never_show":  # 如果这里面是never_show就不再展示了
                if readfileavgspeed <= 5 and logging == True:
                    write_log(script_filename,script_PID,1,"这启动速度有点慢，将会询问用户是否调整日志设置")
                    print("当前的启动速度有些慢，是否需要关闭日志或者降低日志等级来提升速度？\n(输入off关闭，level更改记录等级，ignore忽略且不再显示，其他取消)")
                    inputmsg = "null"
                    inputmsg = str(input("你的选项："))
                    if inputmsg.upper() == "OFF":
                        write_log(script_filename,script_PID,1,"用户意在关闭日志记录，将会关闭日志记录......")
                        update_options(options,"add","logging",False,options_file_name)
                        logging = False
                        print("已经成功关闭日志记录，在功能7-11-3可以重新打开！")
                    elif inputmsg.upper() == "LEVEL":
                        while True:
                            show_msgbox("更改loglevel","更改这个选项可以适当平衡日志记录和运行速度。")
                            print("想要将日志记录等级更新为什么？（当前的loglevel:%d）"%loglevel)
                            # 飞出天际的文本描述 ->
                            print("""loglevel大于等于3：超级详细的日志记录，记录到超级调试\nloglevel大于等于2：详细，记录到详细调试\nloglevel大于等于1：相对于详细，记录到调试\nloglevel等于0：正常，记录到信息\nloglevel等于-1：只显示警告和更高级错误\nloglevel等于-2：只显示错误和更高级错误\nloglevel等于-3：只显示致命错误，最快，但出错就基本没救了\nloglevel为更小：算了，直接不记录了""")
                            inputmsg = "null"
                            try:
                                inputmsg = str(input("你的选项："))

                            except ValueError:
                                print("你没有给定一个正经的数字......按任意键重试")
                                pause(showtext=False)

                            else:
                                loglevel = int(inputmsg)
                                write_textfile(loglevel_filepath,inputmsg)
                                print("更改完成！")
                                break

                    elif inputmsg.upper() == "IGNORE":
                        print("将不再显示此提示，在功能7-11中可以更改这些设置选项！")
                        write_textfile("%s\\turn_off_logging_tip.txt"%data_setting_path,"never_show")
                    else:
                        print("你没有输入正确的文本......将会跳过这一步，下一次启动如果仍然缓慢的话将会提示你")
                    
            if startedtimes == 10:        # 第10次启动时
                write_log(script_filename,script_PID,1,"这是工具箱第十次启动了，记录一下")
                print("这是你第十次启动了，有什么问题或者发现什么bug都可以跟我说哦（按任意键继续）")
                pause(showtext=False)
            if startedtimes == 50:
                write_log(script_filename,script_PID,1,"这是工具箱第五十次启动了，记录一下")
                print("这是你第五十次启动了，看来也算是个忠实的用户了（按任意键继续）")
                pause(showtext=False)
            if startedtimes == 100:
                write_log(script_filename,script_PID,1,"这是工具箱第一百次启动了，但是真的有人会触发这一条吗")
                print("这是你第一百次启动了，说实话我从来不觉得这个提示能被触发，但是如果你真的触发了......谢谢你的支持（按任意键继续）")
                pause(showtext=False)
            if startedtimes >= 100:
                write_log(script_filename,script_PID,1,"这是工具箱大于第100次启动了")
                print("老忠实用户了，对吧")
                
            

            if showstartcompletedpercent:
                show_percent_flag.change(True)
            else:
                show_percent_flag.change(False)

            if checkfiles_nextstart:
                update_options(options,"add","checkfiles",True)
                checkfiles = True
                special_events.append("check_files_nextstart")

            if checkfiles:
                check_file_flag.change(True)
            else:
                check_file_flag.change(False)


            
            localtime:time.struct_time = time.localtime()        # 特殊提示
            if (localtime.tm_year,localtime.tm_mon,localtime.tm_mday) == (2024,2,10):   # 这就是2024年2月10号（正式版本里面我设置的2月11号。。。炸了）
                write_log(script_filename,script_PID,1,"今天是大年初一，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("lunar_new_year")
                a_littel_tip_special = a_little_tip_lunar_new_year_special # 大年初一的特殊提示

            if (localtime.tm_year,localtime.tm_mon,localtime.tm_mday) == (2025,1,29):
                write_log(script_filename,script_PID,1,"今天是大年初一，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("lunar_new_year")
                a_littel_tip_special = a_little_tip_lunar_new_year_special # 大年初一的特殊提示

            if (localtime.tm_year,localtime.tm_mon,localtime.tm_mday) == (2026,2,17):   # 我工具箱应该活不到那个时候
                write_log(script_filename,script_PID,1,"今天是大年初一，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("lunar_new_year")
                a_littel_tip_special = a_little_tip_lunar_new_year_special # 大年初一的特殊提示
                
            if (localtime.tm_mon,localtime.tm_mday) == (1,1):
                write_log(script_filename,script_PID,1,"今天是元旦节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("new_year")
                a_littel_tip_special = a_little_tip_new_year_special   # 元旦节的特殊提示

            if (localtime.tm_mon,localtime.tm_mday) == (2,24):
                write_log(script_filename,script_PID,1,"今天是元宵节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("lantern_festival")
                a_littel_tip_special = a_little_tip_lantern_festival_special   # 元宵节的特殊提示
            
            if (localtime.tm_mon,localtime.tm_mday) == (12,25):
                write_log(script_filename,script_PID,1,"今天是圣诞节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("christmas")
                special_events.append(a_little_tip_christmas_special) # 圣诞节的特殊提示
            
            if (localtime.tm_mon,localtime.tm_mday) == (9,11):
                write_log(script_filename,script_PID,1,"今天是我的生日（我就是啥也不是，在写脚本的这个人），设置特殊提示......")
                loadedspecialtips = True
                a_little_tip_special_type = "Justnothing_birthday"
                a_littel_tip_special = a_little_tip_christmas_special # 啥也不是的特殊提示（没错就这个意思）
                
            if (localtime.tm_mon,localtime.tm_mday) == (1,16):
                write_log(script_filename,script_PID,1,"今天是十三怀旧的生日，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("Nonecoldwind_birthday")
                a_littel_tip_special = a_little_tip_christmas_special # 十三怀旧生日的特殊提示
                
            if (localtime.tm_mon,localtime.tm_mday) == (8,18):
                write_log(script_filename,script_PID,1,"今天是SB1.0的生日，设置特殊提示......")
                loadedspecialtips = True
                a_little_tip_special_type = "SB1.0_birthday"
                a_littel_tip_special = a_little_tip_christmas_special # SB1.0生日的特殊提示

                
            if localtime.tm_hour >= 1 and localtime.tm_hour <= 4:       # 凌晨一点到四点（应该不会有人这时候还醒着吧，反正我不是人）
                write_log(script_filename,script_PID,1,"这么晚了还不睡？已经%d点%d分了，赶紧去睡吧"%(localtime.tm_hour,localtime.tm_min))
                print("这么晚了还不睡？已经%d点%d分了，赶紧去睡吧"%(localtime.tm_hour,localtime.tm_min))
                loadedspecialtips = True
                special_events.append("stay_up_late")
                a_littel_tip_special = a_little_tip_lunar_new_year_special # 熬夜的特殊提示

            if (localtime.tm_mon,localtime.tm_mday) == (2,24):  # 后面就不写了，要累死了
                write_log(script_filename,script_PID,1,"今天是元宵节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("lantern_festval")
                a_littel_tip_special = a_little_tip_lantern_festival_special

            if (localtime.tm_mon,localtime.tm_mday) == (3,12):
                write_log(script_filename,script_PID,1,"今天是植树节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("tree_planting_day")
                a_littel_tip_special = a_little_tip_tree_planting_day_special

            if (localtime.tm_mon,localtime.tm_mday) == (4,4):
                write_log(script_filename,script_PID,1,"今天是清明节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("tomb_sweeping_day")
                a_littel_tip_special = a_little_tip_tomb_sweeping_day_special

            if (localtime.tm_mon,localtime.tm_mday) == (4,1):
                write_log(script_filename,script_PID,1,"今天是愚人节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("fools_day")
                a_littel_tip_special = a_little_tip_fools_day_special

            if (localtime.tm_mon,localtime.tm_mday) == (5,1):
                write_log(script_filename,script_PID,1,"今天是劳动节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("labour_day")
                a_littel_tip_special = a_little_tip_labour_day_special

            if (localtime.tm_mon,localtime.tm_mday) == (5,4):
                write_log(script_filename,script_PID,1,"今天是青年节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("teenager_day")
                a_littel_tip_special = a_little_tip_teenager_day_special

            if (localtime.tm_mon,localtime.tm_mday) == (5,12):
                write_log(script_filename,script_PID,1,"今天是母亲节，设置特殊提示......")
                loadedspecialtips = True
                special_events.append("mothers_day")
                a_littel_tip_special = a_little_tip_mothers_day_special


            # 后面的以后再补上吧
            
                
            
            # 如果是第一次启动就进入引导
            
            if startedtimes == 1:
                write_log(script_filename,script_PID,1,"首次启动，进入引导......")
                os.system("title 真的啥也不是啊的工具箱-引导")
                print("3秒后进入引导......")
                time.sleep(3.0)
                cls()
                print("-----------------------引导--------------------------")
                print("欢迎来到真的啥也不是啊的工具箱%s！"%(versionname))
                time.sleep(2.0)
                print("-----------------------------------------------------")
                print("本次更新的内容如下：")
                for whats_new_text in text_file_readlines("data\\whats_new.txt"):
                    if whats_new_text[0:7] == "[pause]":
                        write_log(script_filename,script_PID,-1,"暂停......")
                        pause(True)
                    elif whats_new_text[0:7] == "[sleep:":
                        write_log(script_filename,script_PID,-1,"延迟%s秒......"%float(remove_space(whats_new_text)[8:-1]))
                        time.sleep(float(remove_space(whats_new_text)[8:-1]))
                    else:
                        if not whats_new_text.isspace() and whats_new_text != " ":cecho("%s"%whats_new_text)
                        print()
                write_log(script_filename,script_PID,1,"更新文本展示完成！")
                print("那么最近更新的就是这些了，在使用之前，需要先尝试连接设备吗？\n输入yes(不分大小写)将会进入连接教程，其他将会跳过")
                print("输入完之后需要按下回车（Enter）按键才算是输入完，不然我怎么知道你输没输完啊")
                print("如果输入不了可以点一下这个窗口，因为可能是这个窗口不在最上层，输入的东西跑到别的地方去了")
                write_log(script_filename,script_PID,1,"询问用户是否查看连接教程......")
                if choose(["yes","no"]) == 1:
                    write_log(script_filename,script_PID,1,"将会进入连接设备教程......")
                    write_log(script_filename,script_PID,1,"展示第1页文本......")
                    print("""那么将会进入连接设备教程......

    首先，想要破解手表，需要一根四点线
    可以在各大购物平台上搜索"小天才四点线"找到对应型号的线
    但是新版本的几个机型（Z7A,Z9等）的数据触点藏在SIM卡槽里面
    所以个别型号需要自四点线，可以在网上搜索教程
    如果你已经拥有了四点线，按任意键继续""")
                    pause(False)
                    print()
                    write_log(script_filename,script_PID,1,"展示第2页文本......")
                    print("""使用工具箱时，建议把版本降到2022-2023年发布的，效果最好
    因为新版本的各种限制，工具箱不能在新版本发挥最大作用
    所以在可能的情况下（新手建议在大佬指导下降级）
    尽量把版本降低一点（比如Z6癫疯（巅峰）版的2.3.0，1.4.2也行但有些过于古老）
    降级文件（小天才超级系统恢复）可以在各种小天才破解群的群文件里找到，
    可以在各个平台搜索，说不定能找到
    注：如果你是新手要进这些群的话不建议在里面问问题
    最好是拿了东西就走，不要在群里当死人（bushi）
                        
    但是值得注意的是，如果直接降级的话，会导致数据丢失
    这会直接导致使用不了小天才的服务
    所以在开始降级之前，先看一下板块1-4的信息
    千万不要盲目降级！！！！！！
                        
    按任意键继续""")
                    pause(False)
                    write_log(script_filename,script_PID,1,"展示第3页文本......")
                    print()
                    print("""在连接以前，需要在拨号内输入*#0769651#*打开ADB
    但是新版本打开adb需要算adb验证码（这个我也不会，别问我了）
    如果验证码是8位建议找大佬来算，不是8位可以用功能2-9
    用到电脑破解，需要用四点线把电脑和手表连接起来
    提示：Z6癫疯版的四点线连接时线头是朝左边，不是右边
    如果需要刷机，务必保持数据线的稳定
    在连接好之后，按任意键继续（没连接好也没事）""")
                    pause(False)
                    write_log(script_filename,script_PID,1,"展示第4页文本......")
                    print()
                    print("""在使用ADB（Android Debug Bridge的缩写，安卓调试桥）破解前
    需要先安装ADB驱动，接下来会自动打开安装界面
    看到中间那几栏（没有设备连接/设备没打开adb就是空的）有设备以后按Install就可以安装了
    可以先适应一下操作然后关掉，在引导走完之后找大佬把adb开了
    打开adb之后在工具箱主界面->设置与其他->拓展包->安装安卓ADB驱动就可以再次打开安装界面了
    5秒钟之后会打开，看完之后回到这个窗口按任意键继续""")
                    write_log(script_filename,script_PID,1,"延迟5秒......")
                    time.sleep(5.0)
                    write_log(script_filename,script_PID,1,"启动ADB驱动安装程序......")
                    if not exist(f"{extension_path}\\ADBDriverInstaller.exe"):
                        write_log(script_filename,script_PID,1,"ADB驱动文件丢失......将会无法启动")
                        pause("文件丢失......将会无法启动（按任意键继续）")
                    else:
                        subp.run(f"start {extension_path}\\ADBDriverInstaller.exe",shell=True)
                    pause(False)
                    print()
                    write_log(script_filename,script_PID,1,"展示第5页文本......")
                    print("""如果需要刷机，则需要用到高通的驱动
    接下来也同样会打开安装界面，但操作会相对复杂
    但是这个不需要设备连接，可以选择先安装这个
    在弹出的窗口中，首先点击Next，再点一次Next
    接着在协议界面点击左边的I accept...选项，点击Next
    最后点击Install，在安装驱动的询问窗口全部点击安装就行了
    安装完以后，回到这个窗口按任意键继续（5秒后打开）""")
                    write_log(script_filename,script_PID,1,"延迟5秒......")
                    time.sleep(5.0)
                    write_log(script_filename,script_PID,1,"启动高通驱动安装程序......")
                    if not exist(f"{extension_path}\\QualcommUSBDriversForWindows.exe"):
                        write_log(script_filename,script_PID,1,"高通驱动文件丢失......将会无法启动")
                        pause("文件丢失......将会无法启动（按任意键继续）")
                    else:
                        subp.run(f"start {extension_path}\\QualcommUSBDriversForWindows.exe",shell=True)
                    pause(False)
                    print()
                    write_log(script_filename,script_PID,1,"展示第6页文本......")
                    print("""如果一切就绪后，可以在工具箱中的功能2-6（连接与检测设备->检测设备连接状态）检测设备连接
    那么接下来将会进入工具箱（按任意键继续）""")
                    pause(False)
                else:
                    write_log(script_filename,script_PID,1,"将会跳过教程......")
                    print("那么将会跳过教程")
                write_log(script_filename,script_PID,1,"教程展示完成！")

            print("在3秒后进入主菜单......")
            write_log(script_filename,script_PID,1,"在3秒后进入主菜单......")
            time.sleep(3.0)    
                
            input_error_times = 0
            while True:
                title("真的啥也不是啊的工具箱-主界面")
                if loadedspecialtips == False:
                    display_tip_name = "a_little_tip_main_%d"%random.choice(range(1,numberoftips+1))
                else:
                    display_tip_name = "a_littel_tip_special"
                main_tip_display = "" 
                exec("main_tip_display = %s"%display_tip_name) 
                if input_error_times >= 50: main_tip_display = "其实你已经浪费了相当长的一段时间了"
                localtime:time.struct_time = time.localtime()
                inputmsg = load_mainmemu("主界面","欢迎来到真的啥也不是啊的工具箱！",
                                        {1: "关于基础的一些知识和准备工作",
                                        2: "连接设备/检测设备是否连接",
                                        3: "安装第三方应用（CaremeOS1.0以下和其部分版本）",
                                        4: "刷机工具箱（有比较大的风险，不建议初学者使用）",
                                        5: "导入或者导出手表中的文件",
                                        6: "适用于小棺材手表部分优化和自定义命令",
                                        7: "工具箱的设置和其他"},
                                        main_tip_display)

                
                write_log(script_filename,script_PID,0,"用户输入了[%s]"%(inputmsg))
                
                if inputmsg == "0":
                    if input_error_times <= 20:
                        print("感谢使用！（按任意键退出）")
                    else:
                        print("但是你看起来真的很无聊（按任意键退出）")
                    pause(False)
                    exit(0)
                
                elif inputmsg == "1":
                    chcp(936)
                    write_log(script_filename,script_PID,1,"转向基础知识板块......")
                    while True:
                        write_log(script_filename,script_PID,1,"进入了基础知识板块（1）。")
                        cls()
                        load_functionmenu("基础知识","在开始破解以前学习一些基础知识，从某种意义上来说也是一种明智的选择吧\n\
    但是再怎么说，我不是神，只是个萌新，难免会有错误的地方，所以这里的文本参考一下就好","想要了解些什么？",
                        {1:"关于连接设备", 
                        2:"关于安装第三方软件",
                        3:"关于root", 
                        4:"关于最近降级和恢复数据",
                        5:"关于更多来自SB1.0的帮助"})
                        inputmsg = input("你的选项：")

                        if inputmsg == "0":
                            write_log(script_filename,script_PID,1,"返回上一级......")
                            break

                        elif inputmsg == "1":
                            os.system("title 真的啥也不是啊的工具箱-基础知识")
                            write_log(script_filename,script_PID,1,"进入了基础知识板块（1）中的关于连接设备（1）。")
                            write_log(script_filename,script_PID,1,"展示第1页文本......")
                            print(""" ----------------------------关于连接设备------------------------------
    如果想用ADB来调试你的手表，最最最基本的事就是先把ADB打开                                              
    在特定版本打开拨号，输入*#0769651#*，在出现的页面勾选打开ADB就行                 
    如果想把你的设备连接到电脑上，那就会用到一条数据线
    关于数据线，可以在网购平台上搜索“小天才四点线”之类的词条，一般都会有
    买到对应机型的四点线后，就可以用你的手表连接到电脑上了
    但是有的机型（比如Z7A）这一类数据触点只有两个是外露的，其他的在SIM卡槽里面
    这时候就需要自制一根四点线了（可以搜索教程）
    但是要想把你的设备用四点线成功连接到电脑上，不仅需要手，还需要安装驱动
    在破解过程中会用到ADB驱动和9008驱动，可以选择在工具箱里安装（见功能7-12）
    成功安装驱动后，把你的手表连接到电脑上，一般电脑就可以识别出来了
    右键“此电脑”，点击“管理”，在窗口左上角一栏的下面点击“设备管理器”
    展开“通用串行总线控制器”，一般来说里面有显示一个叫做
    Qualcomm USB Composite Device 90B8或者
    在最外层有一个ADB interface device之类的东西就算成功了
    那么到底要怎么样才算真正能连接成功呢
    在ADB工具箱里面输入adb devices并按下回车，如果在输出List of devices attached
    下面有输出别的，例如43cc9b8 device，就算是连上了
    （按任意键查看下一页）
    ----------------------------页码 1/2----------------------------------""")
                            pause(False)
                            write_log(script_filename,script_PID,1,"展示第2页文本......")
                            print("""再进一步讲，要怎么样才能真正使用ADB呢？
    一般来说，在下面输出的那一行会有别的情况，下面会一一列举解决方法
    （设备名） offline：设备离线，可以把手表的数据线拔了重插
    （设备名） authorizing：设备还正在授权，可以再稍等一会或者拔掉重插
    （设备名） unauthorized：设备还没授权，可以试着重启一次手表
    其他的情况这里没列举，如果后面的单词不是device就都有问题
    可以多拔掉再重新插几次，也许会有用
    在adb工具箱中输入adb reboot edl可以重启到9008
    只要在给设备重启指令后几秒听到设备插入的音效并且驱动安装成功了那么
    只要没有在进行刷机操作的时候突然断开连接就基本不会有问题
    祝你好运！
    ----------------------------页码 2/2----------------------------------""")
                            pause(True)
                            continue

                        elif inputmsg == "2":
                            write_log(script_filename,script_PID,1,"进入了基础知识板块（1）中的关于安装第三方（2）。")
                            write_log(script_filename,script_PID,1,"展示第1页文本......")
                            print("""-----------------------------关于安装第三方---------------------------
    这里的文案是给没有root的用户看的
    首先，我们应该知道什么才是第三方软件
    第三方软件并不是小天才开发的，而是其他开发者
    适用安卓系统的安装包的文件后缀是apk（不是exe！！！！）
    那么如果你现在手上有一个安装包了，就可以开始操作了
    在手表上安装安装第三方，首先要了解到一条ADB指令:
    adb push <电脑上的路径> <手表上的路径>
    注：引号不要输进去
    这个指令可以把电脑上的文件用ADB传输到手表里
    既然要在手表上安装第三方，就当然要把安装包传输到手表里了
    但是小天才肯定不会直接让你用这条指令的，所以我们应该先解开push锁
    方法如下：
    确定手表不是最新版本（如果是，可以下载降级文件降级）；
    将手表连接至电脑后，在adb工具箱中以下命令：
    adb shell am start com.qualcomm.qti.qmmi/.framework.MainActivity
    输入完按下回车，手表上会出现一个灰色页面，那个是自检软件
    按下右下角的重启 按钮，往下划屏幕找到 重启到QMMI （不要点别的，别问我怎么知道的）
    勾选后再往下翻，按确定；手表会重启一次回到这个页面；
    同样按右下角的 重启按钮，往下划屏幕找到重启至正常模式，勾选后再往下翻，按确定；
    重启完后，就可以正常使用adb push指令了
    （按任意键查看下一页）
    ---------------------------页码 1/4-----------------------------------""")
                            pause(False)
                            write_log(script_filename,script_PID,1,"展示第2页文本")
                            print("""解开push锁后我们就应该把APK文件传输进手表里
    把要安装的APK文件重命名为数字或字母（不要有汉字）并记下来
    用前面学到的adb push指令把它传进手表的内部存储根目录：/sdcard里
    这里的指令示例是C盘中的1.apk
    adb push C:\\1.apk /sdcard
    在输入安装包在电脑上的路径时可以拖载，会自动识别目录
    如果输出是这样的（只是示例，数字和名称会变化）：
    C:\\1.apk : 1 file pushed, 0 skipped. 1.4 MB/s (1919810 bytes in 1.145s)
    就算成功了
    如果遇到别的输出，比如以couldn't read from device结尾就是没解push锁
    如果已经解过了就可能是版本太高了，可以试着重启或者降级
    或者illegal byte sequence或者Is a directory就是要把文件
    命名成中文
    其他的方法，一样，重启或者降级都可以
    总之，如果成功了，就可以进行下一步——安装了
    （按任意键查看下一页）
    ---------------------------页码 2/4-----------------------------------""")
                            pause(False)
                            write_log(script_filename,script_PID,1,"展示第3页文本......")
                            print("""安装的方法有一点点难以理解，但只要愿意学就还是能学会的
    第一步：在ADB工具箱里面输入adb shell并回车打开设备终端
    一般来说，输出大概是这样的
    D:\\编程\\小天才破解\\工具箱\\ADB工具包>adb shell
    msm8937_32go_i25:/ $（在root之后也可能是#）
    接下来不要断开手表的连接，输入下一行指令:
    pm install-create
    这条指令的作用是创建一个安装进程
    没问题的话输出大概会是这个：
    Success: created install session [1194908162]"（友情提示：方括号里的数字会变）
    如果输出了一大堆不知道什么东西，就是要降级了
    如果没问题的话，记下方括号里的数字就能开始下一步了
    再输入一条指令：
    pm install-write <方括号里的数字> <随便输的软件包名> <安装包在手表里的路径>
    这里的示例承接上一页的指令，输出一般是:
    msm8937_32go_i25:/ # pm install-write 1194908162 com.sb /sdcard/1.apk
    Success: streamed 1919810 bytes
    如果出现的是
    Error: failed to write; /sdcard/1.apk (No such file or directory)
    之类的就是文件不存在，再重新把安装包塞进手表里一次就行
    如果到了这里还没有问题，那就可以进行最后一步了
    （按任意键查看下一页）
    ---------------------------页码 3/4-----------------------------------""")
                            pause(False)
                            write_log(script_filename,script_PID,1,"展示第4页文本......")
                            print("""最后一步，输入指令:
    pm install-commit <方括号里面的数字>
    如果输出Failure，有两种可能:
    1.软件不支持在手表上下载
    2.以Flies still open结尾，文件还正在被占用，可以再试一次安装的步骤
    那么如果输出Success呢？恭喜你，你成功了
    但是现在安装在手表上的软件还不能直接打开，会提示非法安装
    要用同样的方法下载一个小天才启动器
    可以在网络上搜索，进阶玩家可以修改软件包名为com.xtc.healthcode.gd，就不会有这个提示了
    祝你好运！
    ---------------------------页码 4/4-----------------------------------""")
                            write_log(script_filename,script_PID,1,"完成，将会在按下按键后返回主菜单。")
                            pause(True)
                            continue
                        elif inputmsg == "3":
                            write_log(script_filename,script_PID,1,"进入了基础知识板块（1）中的关于root（3）。")
                            write_log(script_filename,script_PID,1,"询问用户是否查看关于救砖的介绍......")
                            print("""关于root......可能需要一定的知识基础，如果没有的话不建议root
    root有一定的风险，如果你没听说过变砖和救砖的话，这里就粗略地介绍一下吧
    需要再介绍一次吗？（yes为是，其他都为否）""")
                            choosenum = choose(["yes","no"])
                            if choosenum == 1:
                                write_log(script_filename,script_PID,1,"加载关于救砖的介绍......")
                                print("""那么就大概介绍一下吧
    ---------------------------变砖和救砖---------------------------------
    首先，“变砖”讲的简单一点就是无法正常开机（例如黑屏和反复重启）
    这种情况下我们是没法正常操作手表的，所以想让手表能正常开机，就需要救砖
    救砖一般会用到镊子一类能短接的导体
    在手表的sim（为什么我输入法的第一个待选项是司马）卡槽里面有两个金属短接触点
    有的型号有很多触点，具体是哪两个可以在网上搜索或者求助
    一般使用镊子连接两个短接触点就可以让设备能被识别为9008设备
    但有时需要在开机过程中短接才能被识别，所以如果不能识别出来的话可以试着一直按着电源键
    这时就需要打开降级用的程序并点击开始按钮，等待开始降级
    降级完成后，手表就能正常使用了
    救砖后一般会清除所有数据，所以经常刷机的话建议定期备份数据
    （按任意键继续）
    ---------------------------页码 1/1-----------------------------------""")
                                pause(False)
                            else:
                                write_log(script_filename,script_PID,1,"将会跳过......")
                                print("将会跳过这一步......")

                            print("那么不废话了，开始教学")
                            print("但是要注意！")
                            cecho("这个方法只适用于%sZ6巅峰版及以上的机型!!!{%s}(反正我在Z5试了就变成砖头了)"%("{7C}",defaultcolor))
                            print("\n还要继续吗？（yes继续，其他取消）")
                            write_log(script_filename,script_PID,1,"询问用户是否继续（总之我家里已经有4块砖头，高兴）")
                            choosenum = choose(["yes","no"])
                            if choosenum == 1:
                                write_log(script_filename,script_PID,1,"他选择了继续？将会展示关于root的文本")
                                write_log(script_filename,script_PID,1,"展示第1页文本")
                                print("""那么，现在开始教学......
    首先，需要下载的文件如下:
    高通的刷机工具：QFIL（全称Qualcomm Flash Image Loader）
    和高版本的分区文件（后缀为MBN，在firmware文件夹里，可以不下载）
    下载后打开QFIL，并在确保驱动已经安装和数据线绝对稳定的情况下开始操作
    第一步:提取boot分区
    在ADB工具包中输入adb reboot edl，等待手表重启到9008；
    在qfil窗口左上角的Select Build Type处勾选Flat Build,
    并点击Select Programmer一栏右侧的Browse按钮，
    选择分区表文件，点击窗口顶上一栏的Tools，点击Partition Manager；
    在弹出的窗口点击ok，稍微等待几秒便会弹出另一个窗口；
    在列表里往下翻，找到boot，左键点击他所在的格子（一定要左键点击一次！！！）
    接着再右键点击一次，点击manage partition；
    点击弹出窗口中的read data，等待读取完成后在status窗口可以看到读取的文件的路径；
    找到那个文件（后缀应该是bin），记录下路径后面会要用到
    记录下路径后点击close，在上级窗口再点击一次close，手表将会开机；
    （按任意键查看下一页）
    ---------------------------页码 1/4-----------------------------------""")
                                pause(False)
                                write_log(script_filename,script_PID,1,"展示第2页文本......")
                                print("""在手表上安装Magisk（一个root管理器）和MT管理器（一个文件管理器）
    将读取到的bin文件传入手表，打开Magisk，点击“安装”；
    进入新窗口后点击“下一步”，不要点保留AVB；
    点击“选择并修补一个文件”，在接下来的页面点击使用选择完成操作；
    选择刚刚传输进手表里的文件；
    会进入一个新窗口，等待修补完成（出现Done即可）；
    修补完成后，将修补好的img文件（路径在输出框里）传输到电脑上；
    将img文件改名为boot.img，方便以后使用；
    创建一个文本文档，改名为misc.bin，其中的内容为：
    boot-recovery
    编码为UTF-8；
    将boot.img和misc.bin准备好后，就可以准备开始刷入了
    （按任意键查看下一页）
    ---------------------------页码 2/4-----------------------------------""")
                                pause(False)
                                write_log(script_filename,script_PID,1,"展示第3页文本......")
                                print("""将手表重启到9008；
    在qfil窗口左上角的Select Build Type处勾选Flat Build,
    并点击Select Programmer一栏右侧的Browse按钮，
    选择分区表文件，点击窗口顶上一栏的Tools，点击Partition Manager；
    在弹出的窗口点击ok，稍微等待几秒便会弹出另一个窗口；
    在列表里往下翻，找到recovery，左键点击他所在的格子；
    接着再右键点击一次，点击manage partition；
    点击弹出窗口中的load image，选择之前的boot.img，等待刷入完成；
    刷入完成后点击close，在原来的列表中找到misc；
    左键点击他所在的格子，接着再右键点击一次，点击manage partition；
    点击弹出窗口中的load image，选择之前的misc.bin，等待刷入完成；
    再点击一次close，在列表中点击close，手表就会重启；
    重启完成如果能正常开机，打开Magisk，就可以管理你的root权限了
    （按任意键查看下一页）
    ---------------------------页码 3/4-----------------------------------""")
                                pause(False)
                                write_log(script_filename,script_PID,1,"展示第4页文本......")
                                print("""那么接下来就是常见的问题了
    在Magisk里面界面显示不正常?更改分辨率或者DPI就可以了
    手表开不了机？超级恢复一次再重新试试
    怎么解除root？用页码3同样的方法，把原来的镜像分别刷回去
    为什么桌面反复重启？高版本不能改DPI，可以尝试恢复后改分辨率
    为什么微聊收不到消息？回复出厂版本后再重新升级可能有用
    那么就这些了，祝你好运！
    ---------------------------页码 4/4-----------------------------------""")
                                write_log(script_filename,script_PID,1,"完成，将会在暂停后返回菜单。")
                                pause(True)
                                continue
                            else:
                                write_log(script_filename,script_PID,1,"已经取消，将会在暂停后返回菜单......")
                                print("那么，按任意键返回菜单......")
                                pause(False)
                                continue

                        elif inputmsg == "4":
                            write_log(script_filename,script_PID,1,"进入了基础知识板块（1）中的关于降级和恢复数据（4）。")
                            write_log(script_filename,script_PID,1,"展示第1页文本")
                            print("""---------------------------关于降级和恢复数据-----------------------------------
    最近高版本不要盲目降级，可能会丢失一些数据导致服务异常
    建议先备份一下数据（详情见功能6-11），或者提取xtcinfo分区防止数据丢失
    降级之后要把数据恢复了，这样就不会出问题
    下面是来自新破解群聊的详细信息：
                                
    ［简述］最好尽快备份selfRsaKey防止出现验证异常难恢复
    ［备份方法］执行命令adb shell content query --uri content://com.xtc.initservice/item
    然后将输出内容复制保存下来（若selfRsaPublicKey=NULL代表你账号没有验证，=空代表你表可能已验证异常或其他原因，数据库不存在key的数据）
    ［手表出现验证异常时恢复方法］下载群文件"[工具] SelfRsaKey解密_xtcdecrypter.zip" 并进行解密后执行命令导入：adb shell am broadcast -a com.xtc.watch.KEY_MODIFY --es NewKey <解密后key>
    （若无法导入可以联系huanli233 前提是你解密成功）
    ［注］请不要刷写xtcinfo分区，但是你可以备份（提取）xtcinfo分区，在丢失key时也可以尝试刷入xtcinfo
    ［备份Chipid和bindnumber教程］
    adb shell getprop ro.boot.xtc.chipid
    adb shell getprop ro.boot. bindnumber

    （按任意键继续）
    ---------------------------页码 1/1-----------------------------------""")
                            pause(False)
                            continue

                        elif inputmsg == "5":
                            write_log(script_filename,script_PID,1,"进入了基础知识板块（1）中的SB1.0工具箱（5）。")
                            write_log(script_filename,script_PID,1,"询问用户的启动方式.......")
                            print("需要在窗口内执行还是窗口外执行？\n1.窗口内启动\n2.窗口外启动\n注：输入0可以取消/返回上一级")
                            inputmsg = input("你的选项：")
                            write_log(script_filename,script_PID,1,"用户输入了[%s]。"%inputmsg)
                            if inputmsg == "0":
                                continue
                            if inputmsg == "1":
                                write_log(script_filename,script_PID,1,"在窗口内启动......")
                                print("启动中......")
                                if exist("SB1.0-ADB_introduction.bat"):
                                    subp.run("SB1.0-ADB_introduction.bat")
                                else:
                                    write_log(script_filename,script_PID,1,"工具箱不存在，将无法启动......")
                                    print("工具箱不见了......将无法启动")
                                print("命令执行完成！（按任意键返回菜单）")
                                pause(False)
                                continue
                            elif inputmsg == "2":
                                write_log(script_filename,script_PID,1,"在窗口外启动......")
                                print("启动中......")
                                if exist("SB1.0-ADB_introduction.bat"):
                                    subp.run("start SB1.0-ADB_introduction.bat",shell=True)
                                    print("命令执行完成！（按任意键返回菜单）")
                                else:
                                    write_log(script_filename,script_PID,1,"工具箱不存在，将无法启动......")
                                    print("工具箱不见了......将会无法启动（按任意键返回菜单）")
                                pause(False)
                                continue
                            else:
                                print("你貌似输错了......按任意键返回菜单")
                                pause(False)
                                continue

                        else:
                            print("你貌似输错了......按任意键返回菜单")
                            pause(False)
                            continue

                elif inputmsg == "2":
                    chcp(65001)
                    title("真的啥也不是啊的工具箱-连接设备")
                    write_log(script_filename,script_PID,1,"转向连接设备......")
                    while True:
                        write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）。")
                        cls()
                        load_functionmenu("连接设备","第一步，也是最最最最基本的一步，就是连接设备了","想干些什么？",{1:"进行有线连接", 
                    2:"进行无线连接", 3:"选择要操作的设备（如有多个设备连接）", 4:"查看当前连接的设备的在局域网中的ip地址", 
                    5:"有线转无线连接（电脑和手表在同一局域网）", 6:"断开所有连接", 7:"检测设备连接状态", 8:"查看被连接设备的状态",
                    9:"计算ADB校验码（很不靠谱，适用老版本）"},"如果是新版本校验码（8位）建议找大佬帮忙算一下")
                        inputmsg = input("你的选项：")
                        if inputmsg == "0":
                            write_log(script_filename,script_PID,1,"返回上一级......")
                            break


                        elif inputmsg == "1":
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的进行有线连接（1）。")
                            write_log(script_filename,script_PID,1,"按任意键后开始连接......")
                            if adb_desired_device_sn != "":
                                adb_desired_device_sn = ""
                                write_log(script_filename,script_PID,1,"设备指向已取消。")
                                print("已经取消了当前强制指向的设备！")
                            print("请将手表连接电脑，然后按任意键继续")
                            pause(False)
                            print("\n重启adb服务......")
                            write_log(script_filename,script_PID,1,"开始重启adb服务。")
                            write_log(script_filename,script_PID,1,"关闭adb服务......")
                            output = run_command("adb kill-server","UTF-8")
                            if output != "":
                                write_log(script_filename,script_PID,2,"检查到了异常的输出，最好不要有事情（这才刚开始啊喂）")
                                print("貌似出错了......不过可能是因为首次启动adb服务，没关系的，将会继续")
                            write_log(script_filename,script_PID,1,"开启adb服务......")
                            output = run_command("adb start-server","UTF-8")
                            if output.find("* daemon started successfully") == -1:
                                write_log(script_filename,script_PID,2,"没有检查到正常的输出，不知道会不会出问题，将会在按任意键后继续")
                                print("这次可能真的有问题了，没有发现进程启动成功的信息")
                                print("将会在按任意键后继续操作，说不定只是因为特殊原因")
                                pause(False)
                            print("\n断开所有连接......")
                            write_log(script_filename,script_PID,1,"断开所有连接......")
                            output = run_command("adb disconnect","UTF-8")
                            if output.find("disconnected everything") == -1:
                                write_log(script_filename,script_PID,2,"断开连接的操作没有成功，可能出现了未知问题......炸了")
                                print("断开连接的操作没有成功，可能出现了未知问题")
                                pause(False)
                            print("\n检测当前连接......")
                            write_log(script_filename,script_PID,1,"检测当前连接......")
                            output = run_command("adb devices -l","UTF-8",False)
                            output = output.splitlines()
                            print("\n当前连接的设备：")
                            if len(output) > 1:
                                write_log(script_filename,script_PID,1,"当前的设备列表：")
                                for devicenum in range(1,len(output)):
                                    write_log(script_filename,script_PID,1,"[%d] %s"%(devicenum,output[devicenum]))
                                    print("[%d] %s"%(devicenum,output[devicenum]))
                                if len(output) > 2:
                                    write_log(script_filename,script_PID,1,"设备多于一个，将会提示用户。")
                                    print("当前有多个设备，建议同时只连接一个设备，或者在选择设备一栏中选择要操作的设备\n")
                            else:
                                print("（暂无）\n")
                                write_log(script_filename,script_PID,1,"当前暂未连接设备。")
                            write_log(script_filename,script_PID,1,"全部完成，暂停。")
                            pause()
                            write_log(script_filename,script_PID,1,"返回上一级......")
                            continue

                        
                        elif inputmsg == "2":
                            os.system("title 真的啥也不是啊的工具箱-连接设备")
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的进行无线连接（2）。")
                            if adb_desired_device_sn != "":
                                adb_desired_device_sn = ""
                                write_log(script_filename,script_PID,1,"设备指向已取消。")
                                print("已经取消了当前强制指向的设备！")
                            write_log(script_filename,script_PID,1,"读取上一次使用的adb的ip......")
                            if not exist("%s\\lastest_wireless_connection_ip.txt"%data_setting_path):
                                write_textfile("%s\\lastest_wireless_connection_ip.txt"%data_setting_path,"unknown")
                            lastest_adb_connection_ip = read_file_to_variables("%s\\lastest_wireless_connection_ip.txt"%data_setting_path)
                            write_log(script_filename,script_PID,1,"读取的内容：[%s]"%lastest_adb_connection_ip)
                            if lastest_adb_connection_ip == "unknown" or not isIpv4address(lastest_adb_connection_ip):
                                if lastest_adb_connection_ip == "unknown":write_log(script_filename,script_PID,1,
                                    "这貌似是第一次使用这个功能，没有读取到上一次的ip")
                                elif not isIpv4address(lastest_adb_connection_ip):write_log(script_filename,script_PID,1,
                                    "上一次输入的ip不正确，将会忽略")
                                print("请输入手表无线adb开启的ip和端口（如127.0.0.1:5555）")
                                print("注意：冒号必须是英文的")
                                print("（不想要输入了就输入0返回上一级，不论在哪里都一样）")
                                current_adb_connection_ip = "127.0.0.1:5555"
                                while True:
                                    current_adb_connection_ip = input("你的选项：")
                                    write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(current_adb_connection_ip))
                                    if current_adb_connection_ip == "":
                                        write_log(script_filename,script_PID,1,"用户没有输入，将会重新调起输入......")
                                        print("你没有输入......将会重新请求输入")
                                    elif current_adb_connection_ip == "0":
                                        write_log(script_filename,script_PID,1,"将会返回上一级......")
                                        break
                                    elif not isIpv4address(current_adb_connection_ip):
                                        write_log(script_filename,script_PID,1,"用户的输入不正确，将会重新调起输入......")
                                        print("""你输入的地址不正确......一个正常的地址应当包含以下要求:
        地址（冒号前面的）：用"."分割四个数字，每一个都是在0-255之间的数字;
        端口（冒号后面的）：一个从0-65535的数字。
        随便输入是没用的，需要在打开无线调试之后查看地址和端口（可以用连接设备的功能4，5，6来了解更多）
    将会请求重新输入......\n""")
                                    else:
                                        break
                            else:
                                print("上一次输入的ip地址和端口：[%s]"%lastest_adb_connection_ip)
                                print("如果要连接到这个端口的话这里留空（直接按回车不输入任何东西）")
                                print("如果要换一个地址的话直接在这里输入就好,退出的话输入0")
                                current_adb_connection_ip = "127.0.0.1:5555"
                                while True:
                                    current_adb_connection_ip = input("你的选项：")
                                    print()
                                    write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(current_adb_connection_ip))
                                    if current_adb_connection_ip == "":
                                        write_log(script_filename,script_PID,1,"用户没有输入，将会将本次ip设为上一次的ip......")
                                        current_adb_connection_ip = lastest_adb_connection_ip
                                        break
                                    elif current_adb_connection_ip == "0":
                                        write_log(script_filename,script_PID,1,"将会返回上一级......")
                                        break
                                    elif not isIpv4address(current_adb_connection_ip):
                                        write_log(script_filename,script_PID,1,"用户的输入不正确，将会重新调起输入......")
                                        print("""你输入的地址不正确......一个正常的地址应当包含以下要求:
    地址（冒号前面的）：用"."分割四个数字，每一个都是在0-255之间的数字;
    端口（冒号后面的）：一个从0-65535的数字。
    随便输入是没用的，需要在打开无线调试之后查看地址和端口（可以用连接设备的功能4，5，6来了解更多）
    将会请求重新输入......\n""")
                                    else:
                                        break

                            if current_adb_connection_ip == "0":
                                continue
                            write_textfile("%s\\lastest_wireless_connection_ip.txt"%data_setting_path,current_adb_connection_ip)
                            write_log(script_filename,script_PID,1,"开始连接到%s......"%current_adb_connection_ip)
                            print("连接到%s......"%current_adb_connection_ip)
                            output = run_command("adb connect %s"%(current_adb_connection_ip))
                            if "failed to authenticate" in output:
                                write_log(script_filename,script_PID,1,"应该是授权失败了，再连接一次应该就行了")
                                print("认证失败了，在连接一次或许会有用？")

                            elif "already connected to" in output:
                                write_log(script_filename,script_PID,1,"应该是已经连接好了")
                                print("已经连接到这个设备了，快去试试吧！")

                            elif "connected to" in output:
                                write_log(script_filename,script_PID,1,"连接成功！")
                                print("连接成功！")
                            else:
                                write_log(script_filename,script_PID,1,"连接失败.....是不是输错了？")
                                print("连接失败......")
                            print("（按任意键返回上一级）")
                            pause(showtext=False)
                            continue
        

                        elif inputmsg == "3":
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的选择设备（3）。")
                            print("\n检测当前连接......")
                            write_log(script_filename,script_PID,1,"检测当前连接......")
                            output = run_command("adb devices","UTF-8",False,False)
                            output = output.splitlines()
                            print("\n当前连接的设备：")
                            if len(output) == 2:
                                write_log(script_filename,script_PID,1,"只有一个ADB设备，不需要操作")
                                print("当前只连接了一个设备，其实不需要选择设备的......")
                                write_log(script_filename,script_PID,1,"当前的ADB设备：%s"%output[1])
                                print("当前连接的设备：%s"%output[1])

                            elif len(output) > 2:
                                devlist_dict = {}
                                write_log(script_filename,script_PID,1,"设备多于一个，将会进入选择界面。")
                                print("检测到了多个设备连接，下面是列表：")
                                write_log(script_filename,script_PID,1,"当前连接的设备列表：")
                                for devicenum in range(1,len(output)):
                                    write_log(script_filename,script_PID,1,"%d.%s"%(devicenum,output[devicenum]))
                                    print("%d.%s"%(devicenum,output[devicenum]))
                                    device_sn = output[devicenum].split()
                                    exec('choose_num_%s = output[devicenum]'%devicenum)
                                    devlist_dict["choose_num_%s"%(devicenum)] = output[devicenum]
                                print("reset.重置选择的设备（就是取消当前强制指向的的设备）")
                                if not (adb_desired_device_sn == "" or adb_desired_device_sn.isspace()):
                                    print("当前选择的设备：%s"%adb_desired_device_sn.split(" ")[1])
                                print("\n那么你想要操作的是哪一个设备？（输入代码就行）")
                                write_log(script_filename,script_PID,1,"请求用户选择设备代号......")
                                choose_device_num = input("你的选项：")
                                if not choose_device_num.isdigit():
                                    if choose_device_num.upper() == "RESET":
                                        print("正在重置......")
                                        adb_desired_device_sn = ""
                                        print("设置完成！")
                                    elif choose_device_num == "":
                                        write_log(script_filename,script_PID,1,"他留空了，将会跳过")
                                        print("你输入的内容不正确......将会跳过")
                                    else:
                                        write_log(script_filename,script_PID,1,"他怎么输入了不是数字的东西。。。将会跳过")
                                        print("你输入的内容不正确......将会跳过")
                                else:
                                    choosed_device_desc = ""
                                    if "choose_num_%s"%(choose_device_num) in devlist_dict.keys(): # 判断变量有没有被定义
                                        choosed_device_sn = devlist_dict["choose_num_%s"%(choose_device_num)]
                                        choosed_device_sn = str(choosed_device_sn).split("\t")[0]
                                        write_log(script_filename,script_PID,1,"选择的设备：%s"%choosed_device_sn)
                                        print("选择的设备：%s"%choosed_device_sn)
                                        adb_desired_device_sn = "-s %s"%choosed_device_sn
                                        print("设置完成！")
                                    else:
                                        write_log(script_filename,script_PID,1,"他输入的设备代号不存在，将会跳过")
                                        print("当前输入的设备代号不存在......")
                            else:
                                print("（暂无）\n")
                                write_log(script_filename,script_PID,1,"当前暂未连接设备......那他来这里干嘛？")
                                print("\n当前暂无设备连接......等有设备之后再来吧？")
                            pause()

                        elif inputmsg == "4":
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的查看ip地址（4）。")
                            write_log(script_filename,script_PID,1,"等待设备连接......")
                            wait_for_device(True)
                            print("详细输出：")
                            print("---------------------------------")
                            output = run_command("adb shell ifconfig wlan0")
                            print("---------------------------------")
                            if len(output.splitlines()) <= 6:
                                write_log(script_filename,script_PID,1,"当前设备貌似没有连接到局域网......将在按任意键后返回上一级")
                                print("当前设备貌似没有连接到局域网......（按任意键返回菜单）")
                            else:
                                deviceip = "null"
                                if "inet addr" in output:
                                    deviceip = str(output[output.find("inet addr:")+len("inet addr:"):]).split(" ")[0] # 从inet addr:开始到出现空格的字符
                                if isIpv4address(deviceip):
                                    write_log(script_filename,script_PID,1,"读取成功，ip为[%s]。将在按任意键后返回上一级......"%deviceip)
                                    print("当前设备在局域网的ip：[%s]"%deviceip)
                                    print("完成！（按任意键返回菜单）")
                                else:
                                    write_log(script_filename,script_PID,1,"读取失败......将在按任意键后返回上一级")
                                    print("读取失败......试着自己找一项叫做inet addr的项目？（按任意键返回菜单）")
                            pause(False)
                            continue

                        elif inputmsg == "5":
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的有线转无线连接（5）。")
                            print("这个东西不一定会成功，有些版本不允许使用tcpip指令（看运气吧）")
                            print("获取当前设备在局域网中的ip......")
                            write_log(script_filename,script_PID,1,"读取设备ip......")
                            wait_for_device(True)
                            print("---------------------------------")
                            output = run_command("adb shell ifconfig wlan0")
                            print("---------------------------------")
                            if len(output.splitlines()) <= 6:
                                print("当前设备貌似没有连接到局域网......（按任意键返回菜单）")
                                pause(False)
                                continue
                            else:
                                deviceip = "null"
                                if "inet addr" in output:
                                    deviceip = str(output[output.find("inet addr:")+len("inet addr:"):]).split(" ")[0] # 从inet addr:开始到出现空格的字符
                                if isIpv4address(deviceip):
                                    write_log(script_filename,script_PID,1,"ip读取成功，为[%s]。"%(deviceip))
                                    print("当前设备在局域网的ip：[%s]"%deviceip)
                                    print("完成！")
                                else:
                                    write_log(script_filename,script_PID,2,"ip读取失败......")
                                    print("读取失败......试着自己手动连接？（也可能没有连接到局域网，按任意键返回菜单）")
                                    pause(False)
                                    continue
                            write_log(script_filename,script_PID,1,"重启adb到端口%d......"%(adb_port))
                            print("\n让设备在端口%d监听TCP/IP连接......（说的这么高级就是adb tcpip %d）"%(adb_port,adb_port))
                            if str(adb_port).isdigit():
                                if not(int(adb_port) >= 0 and int(adb_port) <= 65535):
                                    show_fatalerror("script -> main -> connect/check_connection","连接/检查连接设备：\n\t端口怎么超出范围了......你是不是乱动文件了？\n\t\
    如果你知道怎么改，记得把它改回0-65535的数字（建议是5555）\n\t获取到的端口:%s"%adb_port)
                            else:
                                show_fatalerror("script -> main -> connect/check_connection","连接/检查连接设备：\n\t端口怎么不是一个数字......你是不是乱动文件了？\n\t\
    如果你知道怎么改，记得把它改回0-65535的数字（建议是5555）\n\t获取到的端口:%s"%adb_port)
                            output = run_command("adb tcpip 5555")
                            if "USER-VERSION" in output.upper():
                                write_log(script_filename,script_PID,1,"当前版本用不了tcpip指令，连接失败......")
                                print("当前版本貌似用不了tcpip指令......（按任意键返回菜单）")
                                pause(False)
                                continue
                            write_log(script_filename,script_PID,1,"连接到%s:%d......"%(deviceip,adb_port))
                            print("\n连接到%s:%d......"%(deviceip,adb_port))
                            output = run_command("adb connect %s:%d"%(deviceip,adb_port))
                            if "failed to authenticate" in output:
                                write_log(script_filename,script_PID,1,"应该是授权失败了，再连接一次应该就行了")
                                print("\n认证失败了，再连接一次或许会有用？")

                            elif "already connected to" in output:
                                write_log(script_filename,script_PID,1,"应该是已经连接好了")
                                print("\n已经连接到这个设备了......")

                            elif "connected to" in output:
                                write_log(script_filename,script_PID,1,"连接成功！")
                                print("\n连接成功！")
                            else:
                                write_log(script_filename,script_PID,1,"连接失败.....出错了？")
                                print("\n连接失败......看看输出说不定能找到问题？")
                            write_log(script_filename,script_PID,1,"将在按任意键后返回菜单......")
                            print("（按任意键返回上一级）")
                            pause(showtext=False)


                        elif inputmsg == "6":
                            if adb_desired_device_sn != "":
                                adb_desired_device_sn = ""
                                write_log(script_filename,script_PID,1,"设备强制指向已取消。")
                                print("已经取消了当前强制指向的的设备！")
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的断开所有连接（6）。")
                            write_log(script_filename,script_PID,1,"断开所有连接......")
                            print("断开所有连接......")
                            output = run_command("adb disconnect")
                            if output.find("disconnected everything") == -1:
                                print("不知道是不是出错了，没有看到正确的输出")
                                write_log(script_filename,script_PID,2,"断开连接貌似失败了......")
                            else:
                                print("完成！（按任意键返回菜单）")
                            write_log(script_filename,script_PID,1,"将在按任意键后返回菜单......")
                            pause(False)

                        elif inputmsg == "7":
                            exist_offlined_device = False
                            exist_unauthorized_device = False
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的检测当前连接（7）。")
                            write_log(script_filename,script_PID,1,"在2秒后检测ADB设备......")
                            if adb_desired_device_sn != "":
                                show_msgbox("检测设备","已经取消强制指向设备！\n将在2秒后检测设备......")
                                adb_desired_device_sn = ""
                                write_log(script_filename,script_PID,1,"设备强制指向已取消。")
                            else:
                                show_msgbox("检测设备","将在2秒后检测设备......")
                            time.sleep(2.0)
                            print("\n检测ADB设备连接......")
                            output = run_command("adb devices",adbcommandfocusondevice=False,silentmode=True)
                            print("当前连接的设备：\n")
                            device_count = 0
                            output = output.splitlines()
                            if len(output) > 1:
                                for device in range(1,len(output)):
                                    if len(output[device].split("\t")) == 2:
                                        device_count += 1
                                        device = output[device]
                                        print("%s  ->   "%device.split("\t")[0],end="")
                                        if "offline" in str(device).split("\t")[1]:
                                            print("已离线")
                                            write_log(script_filename,script_PID,1,"检测到设备%s，状态：离线"%device.split("\t")[0])
                                            exist_offlined_device = True 
                                        elif "unauthorized" in str(device).split("\t")[1]:
                                            print("未授权")
                                            write_log(script_filename,script_PID,1,"检测到设备%s，状态：未授权"%device.split("\t")[0])
                                            exist_unauthorized_device = True
                                        elif "device" in str(device).split("\t")[1]:
                                            write_log(script_filename,script_PID,1,"检测到设备%s，状态：已连接"%device.split("\t")[0])
                                            print("已连接")
                            else:
                                device_count = 0
                            if device_count == 0:
                                print("（暂无设备）")
                                write_log(script_filename,script_PID,1,"暂未检测到设备......")
                                print("\n可能是驱动没安装好，手表adb没打开或者数据线没接好")
                            if exist_offlined_device:
                                write_log(script_filename,script_PID,1,"有离线的设备，将会提示用户......")
                                print("\n检测到了离线的设备，可以试着把设备拔了重新连接一下")
                            if exist_unauthorized_device:
                                write_log(script_filename,script_PID,1,"有未授权的设备，将会提示用户......")
                                print("\n检测到了未授权的设备，可以试着设备重启一下")
                            if (not exist_offlined_device) and (not exist_unauthorized_device) and len(output) > 1 and device_count > 0:
                                write_log(script_filename,script_PID,1,"连接正常！")
                                print("\n 一切正常！")
                            del exist_offlined_device,exist_unauthorized_device
                            pause(True)
                            print("--------------------------------")
                            write_log(script_filename,script_PID,1,"检测高通设备连接......")
                            print("检测高通的设备连接......")
                            output = run_command("lsusb",showoutput=False)
                            print("当前连接的设备：\n")
                            if output == "":
                                write_log(script_filename,script_PID,1,"暂未检测到设备")
                                print("（暂无设备）")
                                print("\n可能是驱动没安装好或者数据线没接好")
                            else:
                                write_log(script_filename,script_PID,1,"检测到的设备：%s"%output)
                                print(output)
                                if "9008" in output:
                                    print("\n检测到了在9008（刷机模式）的设备，应该是没问题了")
                                    write_log(script_filename,script_PID,1,"检测到在9008的设备")
                                if "90B8" in output:
                                    write_log(script_filename,script_PID,1,"检测到在90B8的设备")
                                    print("\n检测到了在90B8（正常模式）的设备，应该是没问题了")
                                if "900E" in output:
                                    write_log(script_filename,script_PID,1,"检测了砖头（900E）设备")
                                    print("\n检测到了在900E（砖头模式）的设备，驱动没问题了，恭喜你有了一个砖头（开个玩笑，赶紧去救砖吧）")
                            write_log(script_filename,script_PID,1,"将在按任意键后返回菜单......")
                            pause(True)
                            continue

                        elif inputmsg == "8":
                            write_log(script_filename,script_PID,1,"进入了连接与检测设备板块（2）中的查看设备信息（8）。")
                            write_log(script_filename,script_PID,1,"获取设备基本信息......")
                            print("获取设备信息......")
                            wait_for_device(True,False)
                            device_model = run_command("adb shell getprop ro.product.model","UTF-8",False)
                            device_brand = run_command("adb shell getprop ro.product.brand","UTF-8",False)
                            device_system_version = run_command("adb shell getprop ro.product.current.softversion","UTF-8",False)
                            device_android_version = run_command("adb shell getprop ro.build.version.release","UTF-8",False)
                            device_android_sdk = run_command("adb shell getprop ro.build.version.sdk","UTF-8",False)
                            write_log(script_filename,script_PID,1,"当前获取的设备基本信息：设备型号：[%s],设备厂商：[%s],系统版本：[%s],安卓版本：[%s],安卓SDK：[%s]"%\
                                    (device_model,device_brand,device_system_version,device_android_version,device_android_sdk))
                            print("\n当前连接设备的信息：")
                            print("--------------基本信息------------")
                            print("设备型号：%s"%device_model)
                            print("设备厂商：%s"%device_brand)
                            print("系统版本：%s"%device_system_version,end="")
                            if device_system_version == "11.45.14":
                                write_log(script_filename,script_PID,1,"版本号不错，和我的一样（bushi")
                                print("  这就是我的手表系统版本（我改的就是这个）")
                            else:
                                print()
                            print("Android版本：%s（SDK为%s）"%(device_android_version,device_android_sdk))
                            pause(True)
                            
                            print("--------------CPU信息------------")
                            write_log(script_filename,script_PID,1,"获取CPU信息......")
                            output = run_command("adb shell cat /proc/cpuinfo","UTF-8",False)
                            if "Hardware\t: " in output:
                                device_cpu_name = output[output.find("Hardware\t: "):].split("\n")[0].split(":")[1]
                                print("CPU名称/厂商：%s"%device_cpu_name)
                            else:
                                device_cpu_name = "未知"
                                print("CPU名称/厂商：%s"%"我不到啊")
                            device_cpu_processor_num = str(output).count("processor\t")
                            device_cpu_abi_list = run_command("adb shell getprop ro.product.cpu.abilist","UTF-8",False)
                            device_cpu_usage = str(run_command("adb shell dumpsys cpuinfo","UTF-8",False).splitlines()[-1]).split(" ")[0]
                            print("CPU核心数：%s"%device_cpu_processor_num)
                            print("CPU使用量：%s"%device_cpu_usage)
                            print("CPU支持的ABI：%s"%device_cpu_abi_list)
                            pause(True)
                            write_log(script_filename,script_PID,1,"当前获取的信息：CPU名称/厂商：[%s],CPU核心数：[%s],CPU使用量：[%s],CPU支持的ABI：[%s]"%\
                                    (device_cpu_name, device_cpu_processor_num,device_cpu_abi_list,device_cpu_usage))
                            print("-----------------------内存信息---------------------")
                            write_log(script_filename,script_PID,1,"获取内存信息......")
                            output = run_command("adb shell cat /proc/meminfo","UTF-8",False)
                            device_mem_total_KB = output[output.find("MemTotal:"):].split("\n")[0].split(" ")[-2]         # 总共的运存
                            device_mem_available_KB = output[output.find("MemAvailable:"):].split("\n")[0].split(" ")[-2] # 可用的运存
                            # 已用的运存在后面

                            device_swap_total_KB = output[output.find("SwapTotal:"):].split("\n")[0].split(" ")[-2]       # 同理，这是交换空间
                            device_swap_available_KB = output[output.find("SwapFree:"):].split("\n")[0].split(" ")[-2]

                            output = run_command("adb shell df /","UTF-8",False)                                           # 这是根目录
                            output_split = output.splitlines()[1].split(" ")
                            device_rootdir_total_KB = remove_in_list(output_split)[1]
                            device_rootdir_used_KB = remove_in_list(output_split)[2]
                            device_rootdir_available_KB = remove_in_list(output_split)[3]

                            output = run_command("adb shell df /sdcard","UTF-8",False)                                     # 这是sdcard
                            output_split = output.splitlines()[1].split(" ")
                            device_sdcard_total_KB = remove_in_list(output_split)[1]
                            device_sdcard_used_KB = remove_in_list(output_split)[2]
                            device_sdcard_available_KB = remove_in_list(output_split)[3]

                            if device_mem_available_KB.isdigit():
                                device_mem_available_KB = int(device_mem_available_KB)
                            else:
                                device_mem_available_KB = -1

                            if device_mem_total_KB.isdigit():
                                device_mem_total_KB = int(device_mem_total_KB)
                            else:
                                device_mem_total_KB = -1

                            if device_swap_total_KB.isdigit():
                                device_swap_total_KB = int(device_swap_total_KB)
                            else:
                                device_swap_total_KB = -1

                            if device_swap_available_KB.isdigit():
                                device_swap_available_KB = int(device_swap_available_KB)
                            else:
                                device_swap_available_KB = -1

                            if str(device_rootdir_total_KB).isdigit():
                                device_rootdir_total_KB = int(device_rootdir_total_KB)
                            else:
                                device_rootdir_total_KB = -1

                            if str(device_rootdir_available_KB).isdigit():
                                device_rootdir_available_KB = int(device_rootdir_available_KB)
                            else:
                                device_rootdir_available_KB = -1

                            if str(device_rootdir_used_KB).isdigit():
                                device_rootdir_used_KB = int(device_rootdir_used_KB)
                            else:
                                device_rootdir_used_KB = -1

                            if str(device_sdcard_used_KB).isdigit():
                                device_sdcard_used_KB = int(device_sdcard_used_KB)
                            else:
                                device_sdcard_used_KB = -1

                            if str(device_sdcard_total_KB).isdigit():
                                device_sdcard_total_KB = int(device_sdcard_total_KB)
                            else:
                                device_sdcard_total_KB = -1

                            if str(device_sdcard_available_KB).isdigit():
                                device_sdcard_available_KB = int(device_sdcard_available_KB)
                            else:
                                device_sdcard_available_KB = -1

                            device_swap_used_KB = device_swap_total_KB - device_swap_available_KB   # 计算已用
                            device_mem_used_KB = device_mem_total_KB - device_mem_available_KB

                            device_mem_available_percent = 100 * device_mem_available_KB / device_mem_total_KB          # 计算使用量
                            device_sdcard_available_percent = 100 * device_sdcard_available_KB / device_sdcard_total_KB 
                            device_rootdir_available_percent = 100 * device_rootdir_available_KB / device_rootdir_total_KB
                            if device_swap_total_KB == 0:device_swap_total_KB = 1
                            device_swap_available_percent = 100 * device_swap_available_KB / device_swap_total_KB    



                            write_log(script_filename,script_PID,1,"当前获取的内存信息：")
                            write_log(script_filename,script_PID,1,"运行内存：已用%sMB/可用%sMB/总共%sMB(剩余%s%s)"%(round(device_mem_used_KB/KB_in_1MB,2),
                                round(device_mem_available_KB/KB_in_1MB,2),round(device_mem_total_KB/KB_in_1MB,2),round(device_mem_available_percent,2),"%"))
                            write_log(script_filename,script_PID,1,"交换空间：已用%sMB/可用%sMB/总共%sMB(剩余%s%s)"%(round(device_swap_used_KB/KB_in_1MB,2),
                                round(device_swap_available_KB/KB_in_1MB,2),round(device_swap_total_KB/KB_in_1MB,2),round(device_swap_available_percent,2),"%"))
                            write_log(script_filename,script_PID,1,"根目录：已用%sMB/可用%sMB/总共%sMB(剩余%s%s)"%(round(device_rootdir_used_KB/KB_in_1MB,2),
                                round(device_rootdir_available_KB/KB_in_1MB,2),round(device_rootdir_total_KB/KB_in_1MB,2),round(device_rootdir_available_percent,2),"%"))
                            write_log(script_filename,script_PID,1,"存储空间：已用%sMB/可用%sMB/总共%sMB(剩余%s%s)"%(round(device_sdcard_used_KB/KB_in_1MB,2),
                                round(device_sdcard_available_KB/KB_in_1MB,2),round(device_sdcard_total_KB/KB_in_1MB,2),round(device_sdcard_available_percent,2),"%"))
                            print()
                            memory_usage_display = ""
                            print("------------------运行内存----------------") 
                            if running_on_win11:
                                for __count in range((round((100-device_mem_available_percent)/2.5))):# 显示内存
                                    memory_usage_display = "%s■"%memory_usage_display
                            else:
                                for __count in range((round((100-device_mem_available_percent)/5))):
                                    memory_usage_display = "%s■"%memory_usage_display
                            memory_usage_display = memory_usage_display.ljust(40," ")
                            print(memory_usage_display,"%s%s"%(round(device_mem_available_percent,2),"%剩余"))
                            print("------------------------------------------") 
                            print("[已用%sMB/可用%sMB/总共%sMB]"%(round(device_mem_used_KB/KB_in_1MB,2),
                                round(device_mem_available_KB/KB_in_1MB,2),round(device_mem_total_KB/KB_in_1MB,2)))

                            print()
                            memory_usage_display = ""        
                            print("------------------存储内存----------------") 
                            if running_on_win11:
                                for __count in range((round((100-device_sdcard_available_percent)/2.5))):# 显示储存
                                    memory_usage_display = "%s■"%memory_usage_display
                            else:
                                for __count in range((round((100-device_sdcard_available_percent)/5))):
                                    memory_usage_display = "%s■"%memory_usage_display
                            memory_usage_display = memory_usage_display.ljust(40," ")
                            print(memory_usage_display,"%s%s"%(round(device_sdcard_available_percent,2),"%剩余"))
                            print("------------------------------------------") 
                            print("[已用%sGB/可用%sGB/总共%sGB]"%(round(device_sdcard_used_KB/KB_in_1MB/MB_in_1GB,2),
                                round(device_sdcard_available_KB/KB_in_1MB/MB_in_1GB,2),round(device_sdcard_total_KB/KB_in_1MB/MB_in_1GB,2)))

                            print()
                            memory_usage_display = ""
                            print("-----------------根目录内存---------------") 
                            if running_on_win11:
                                for __count in range((round((100-device_rootdir_available_percent)/2.5))):# 显示运存
                                    memory_usage_display = "%s■"%memory_usage_display
                            else:
                                for __count in range((round((100-device_rootdir_available_percent)/5))):
                                    memory_usage_display = "%s■"%memory_usage_display
                            memory_usage_display = memory_usage_display.ljust(40," ")
                            print(memory_usage_display,"%s%s"%(round(device_rootdir_available_percent,2),"%剩余"))
                            print("------------------------------------------") 
                            print("[已用%sMB/可用%sMB/总共%sMB]"%(round(device_rootdir_used_KB/KB_in_1MB,2),
                                round(device_rootdir_available_KB/KB_in_1MB,2),round(device_rootdir_total_KB/KB_in_1MB,2)))

                            print()
                            memory_usage_display = ""
                            print("------------------交换空间----------------") 
                            if running_on_win11:
                                for __count in range((round((100-device_swap_available_percent)/2.5))):# 显示储存
                                    memory_usage_display = "%s■"%memory_usage_display
                            else:
                                for __count in range((round((100-device_swap_available_percent)/5))):
                                    memory_usage_display = "%s■"%memory_usage_display
                            memory_usage_display = memory_usage_display.ljust(40," ")
                            print(memory_usage_display,"%s%s"%(round(device_swap_available_percent,2),"%剩余"))
                            print("------------------------------------------") 
                            print("[已用%sMB/可用%sMB/总共%sMB]"%(round(device_swap_used_KB/KB_in_1MB,2),
                                round(device_swap_available_KB/KB_in_1MB,2),round(device_swap_total_KB/KB_in_1MB,2)))   
                            pause(True)             

                            print("\n--------------电池信息-------------")
                            output = run_command("adb shell dumpsys battery","UTF-8",False)
                            write_log(script_filename,script_PID,1,"获电池取信息......")
                            device_ac_powered = False
                            device_dc_powered = False
                            device_wireless_powered = False
                            if "AC powered: " in output:       # 交流充电
                                device_ac_powered = output[output.find("AC powered: "):].split("\n")[0].split(":")[1]
                                if "true" in device_ac_powered:
                                    device_ac_powered = True
                                else:
                                    device_ac_powered = False
                            
                            if "USB powered:" in output:      # 直流充电
                                device_dc_powered = output[output.find("USB powered:"):].split("\n")[0].split(":")[1]
                                if "true" in device_dc_powered:
                                    device_dc_powered = True
                                else:
                                    device_ac_powered = False

                            if "Wireless powered: " in output: # 无线充电
                                device_wireless_powered = output[output.find("Wireless powered: "):].split("\n")[0].split(":")[1]
                                if "true" in device_wireless_powered:
                                    device_wireless_powered = True
                                else:
                                    device_wireless_powered = False

                            if "level: " in output:
                                device_current_battery_level = int(output[output.find("level: "):].split("\n")[0].split(":")[1][1:])
                            else:
                                device_current_battery_level = "未知"
                            
                            if "health: " in output:
                                device_battery_health_status = int(output[output.find("health: "):].split("\n")[0].split(":")[1][1:])
                            else:
                                device_battery_health_status = -1

                            if "scale: " in output:
                                device_battery_toplevel = int(output[output.find("scale: "):].split("\n")[0].split(":")[1][1:])
                            else:
                                device_battery_toplevel = 100

                            if "temperature: " in output:
                                device_battery_temperature = int(output[output.find("temperature: "):].split("\n")[0].split(":")[1][1:])
                            else:
                                device_battery_temperature = "未知"
                            
                            if "voltage: " in output:
                                device_battery_voltage = int(output[output.find("  voltage: "):].split("\n")[0].split(":")[1][1:])
                                # 这里要寻找后面有两个空格的，因为还有一项叫做Max charging voltage（最大充电电压）也包含这个
                            else:
                                device_battery_voltage = "未知"
                            
                            if device_ac_powered:
                                print("充电状态：交流充电")
                                write_log(script_filename,script_PID,1,"电池正在进行交流充电。")
                            elif device_dc_powered:
                                print("充电状态：直流充电")
                                write_log(script_filename,script_PID,1,"电池正在进行直流充电。")
                            elif device_wireless_powered:
                                print("充电状态：无线充电")
                                write_log(script_filename,script_PID,1,"电池正在进行无线充电。")
                            else:
                                print("充电状态：不在充电")
                                write_log(script_filename,script_PID,1,"电池不在充电。")

                            print("当前电量：%s/%s"%(device_current_battery_level,device_battery_toplevel))
                            write_log(script_filename,script_PID,1,"电池当前的电量：%s/%s"%(device_current_battery_level,device_battery_toplevel))
                            
                            if device_battery_health_status == 2:
                                print("电池健康状态：良好")
                                write_log(script_filename,script_PID,1,"电池的状态良好。")
                            elif device_battery_health_status == -1:
                                write_log(script_filename,script_PID,1,"电池的状态暂时未知。")
                                print("电池健康状态：未知")
                            else:
                                write_log(script_filename,script_PID,1,"电池的状态较差。")
                                print("电池健康状态：较差")
                            device_battery_voltage /= 1000
                            device_battery_temperature /= 10
                            write_log(script_filename,script_PID,1,"电池当前温度为%s摄氏度。"%device_battery_temperature)
                            print("电池温度：%s摄氏度"%device_battery_temperature)
                            write_log(script_filename,script_PID,1,"电池当前的电压为%sV。"%device_battery_voltage)
                            print("电池电压：%sV"%device_battery_voltage)
                            print("\n完成！（按任意键返回菜单）")
                            pause(False)

                        elif inputmsg == "9":
                            print("\n请输入adb校验码（8位数的算不了，可以找大佬）......")
                            inputmsg = input("输入：")
                            if len(inputmsg) <= 8:
                                print("8位数的校验码这里没法算，但是如果直接输入原来的校验么有一点点概率可以卡成功")
                                print("建议找一些大佬，让他们帮你算")
                                pause()
                                continue
                            else:
                                print("计算中......")
                                adb_code = generate_adb_code(inputmsg)
                                if adb_code != None:
                                    print(f"校验码：{adb_code}")
                                else:
                                    print("计算失败......")
                                pause()
                                continue

                        
                        else:
                            print("你貌似输错了......按任意键返回菜单")
                            pause(False)
                            continue

                elif inputmsg == "3":
                    chcp(936)
                    title("真的啥也不是啊的工具箱-安装应用")
                    while True:
                        write_log(script_filename,script_PID,1,"进入了安装应用板块（3）。")
                        show_msgbox("安装应用","请确定你已经解开了push锁（详情见功能6-4）！\n接下来这个脚本会循环执行，除非输入数字0\n请输入安装包所在的路径或者把安装包拖进这个窗口\n输入完路径或者拖入窗口后按一下回车开始安装")
                        write_log(script_filename,script_PID,1,"请求用户输入路径......")
                        inputmsg = input("安装包路径：")
                        write_log(script_filename,script_PID,1,"获得的路径：%s"%inputmsg)
                        if inputmsg == "0":
                            break
                        print("\n将文件复制到此文件夹......")
                        if inputmsg[0:1] == "'" and inputmsg.endswith("'"):
                            inputmsg = inputmsg[1:]
                            inputmsg = inputmsg[0:-1]
                            inputmsg = "\"%s\""%inputmsg
                        write_log(script_filename,script_PID,1,"复制文件到%s\\current_installation.apk......"%cache_path)
                        returncode = run_command("copy %s %s\\current_installation.apk"%(inputmsg,cache_path),"ANSI",True,True,True)
                        if  returncode != 0:
                            if returncode == 4:
                                print("写文件时出现了错误......盘满了？ ")
                                write_log(script_filename,script_PID,1,"写文件时出现了错误......")
                            if returncode == 3:
                                print("预置的错误终止了操作......")
                                write_log(script_filename,script_PID,1,"预置错误终止了操作.....")
                            if returncode == 2:
                                print("你通过ctrl+c终止了操作......")
                                write_log(script_filename,script_PID,1,"通过ctrl+c终止了操作......（脚本怎么还活着？？？）")
                            if returncode == 1:
                                print("未找到此文件......")
                                write_log(script_filename,script_PID,1,"未找到此文件......")
                            write_log(script_filename,script_PID,1,"按任意键后重新执行......")
                            pause(True)
                            continue
                        print("完成！（步骤1/5）")
                        write_log(script_filename,script_PID,1,"步骤1/5已完成。")
                        print("\n传输文件到手表里......")
                        write_log(script_filename,script_PID,1,"将文件传输进手表......")
                        wait_for_device(True)
                        output = run_command("adb push %s\\current_installation.apk /sdcard/current_installation.apk"%cache_path)
                        if "error" in output:
                            write_log(script_filename,script_PID,1,"传输貌似失败了......")
                            print("传输貌似失败了......")
                            if "failed to read copy response" in output == -1:
                                write_log(script_filename,script_PID,1,"可能是因为中途断开连接，将会通知用户。")
                                print("可能是传输中途断开连接了......")
                            if "read from device" in output == -1:
                                write_log(script_filename,script_PID,1,"先解开Push锁再来吧......")
                                print("先解开Push锁再来吧......（详情见功能6-4）")
                            pause(True)
                            continue
                        else:
                            print("传输成功！（步骤2/5）")
                            write_log(script_filename,script_PID,1,"传输完成！")

                        
                        write_log(script_filename,script_PID,1,"步骤2/5已完成。")

                        create_install_session_tries = 0

                        while create_install_session_tries <= 3:
                            write_log(script_filename,script_PID,1,"创建安装进程......")
                            print("\n创建安装进程......")

                            output = run_command("adb shell pm install-create")
                            if "Success" in output:
                                write_log(script_filename,script_PID,1,"进程创建成功，获取进程编号......")
                                print("进程创建成功，获取进程编号......")
                                install_session_id = output.split("[")[1]
                                install_session_id = install_session_id.split("]")[0]
                                if install_session_id.isdigit():
                                    install_session_id = int(install_session_id)
                                    break
                                else:
                                    create_install_session_tries += 1
                                    write_log(script_filename,script_PID,2,"进程编号读取失败......将会进行第%d/3次重试"%create_install_session_tries)
                                    print("进程编号读取失败......将会进行第%d/3次重试"%create_install_session_tries)
                                    continue

                            else:
                                create_install_session_tries += 1
                                write_log(script_filename,script_PID,2,"进程创建失败或者没有获取到正确的输出......将会进行第%d/3次重试"%create_install_session_tries)
                                print("进程创建失败或者没有获取到正确的输出......将会进行第%d/3次重试"%create_install_session_tries)
                                continue

                        if create_install_session_tries >= 3:
                            pause("获取进程ID失败......试着打开手表的串口？（按任意键继续）")
                            write_log(script_filename,script_PID,3,"进程创建失败......安装失败！")

                        print("获取到的进程ID:%d"%install_session_id)
                        write_log(script_filename,script_PID,1,"进程创建完成！")
                        print("完成！（步骤3/5）")
                        write_log(script_filename,script_PID,1,"步骤3/5已完成。")
                        print("\n写入安装包......")
                        write_log(script_filename,script_PID,1,"写入安装包......")

                        output = run_command("adb shell pm install-write %d com.justnothing /sdcard/current_installation.apk"%install_session_id)
                        if "No such file or directory" in output:
                            write_log(script_filename,script_PID,3,"读取和写入安装包时未找到文件......安装失败！")
                            pause("在手表内没有找到刚刚传输的文件......可能是adb push出问题了，\n传输文件到手表的那个操作的输出中可能会有问题的描述\n（按任意键继续）")
                            continue
                        elif "Failed to write" in output:
                            write_log(script_filename,script_PID,3,"读取和写入安装包时内存不足......安装失败！")
                            pause("写入失败了......是不是手表内存满了？\n（按任意键继续）")
                            continue

                        if str(output.split(" ")[2]).isdigit():
                            write_log(script_filename,script_PID,1,"完成，本次写入了%s字节。"%output.split(" ")[2])
                            print("完成，本次写入了%s字节。"%output.split(" ")[2],end="")
                            streamed_bytes = int(output.split(" ")[2])
                            if streamed_bytes in range(B_in_1KB,B_in_1KB*KB_in_1MB):
                                print("（%sKB）"%round(streamed_bytes/B_in_1KB,2))
                            elif streamed_bytes in range(B_in_1KB*KB_in_1MB,B_in_1KB*KB_in_1MB*MB_in_1GB):
                                print("（%sMB）"%round(streamed_bytes/B_in_1KB/KB_in_1MB,2))
                            elif streamed_bytes > B_in_1KB*KB_in_1MB/MB_in_1GB:
                                print("（%sGB）"%round(streamed_bytes/B_in_1KB/KB_in_1MB/MB_in_1GB,2))
                            else:
                                print()

                            if streamed_bytes < 10000:
                                write_log(script_filename,script_PID,2,"安装包小得有点过分......可能会出现未知问题")
                                print("这安装包有点小啊......是认真的吗？")
                        else:
                            print("没有获取到正确的写入字节数......可能出错了，但还是会继续")
                        write_log(script_filename,script_PID,1,"步骤4/5已完成。")
                        print("完成！（步骤4/5）")
                        print("\n最后一步：确认安装")
                        write_log(script_filename,script_PID,1,"最后一步：确认安装")
                        output = run_command("adb shell pm install-commit %s"%install_session_id,showoutput=False)
                        if exist("cache\\current_installation.apk"):os.remove("cache\\current_installation.apk")
                        run_command("adb shell rm /sdcard/current_installation.apk",showoutput=False)
                        if "Success" in output:
                            for __count in range(windowcharwidth):print("-",end="")
                            print()
                            print("安装成功！".rjust(round((windowcharwidth/2)+1)," "))
                            for __count in range(windowcharwidth):print("-",end="")
                            print()
                            write_log(script_filename,script_PID,1,"安装成功！")
                        else:
                            for __count in range(windowcharwidth):print("-",end="")
                            print()
                            print("安装失败！".rjust((round(windowcharwidth/2)+1)," "))
                            for __count in range(windowcharwidth):print("-",end="")
                            write_log(script_filename,script_PID,1,"安装失败！")
                            print()
                            print("错误信息：%s"%output)
                            print("\t",end="")
                            if "INSTALL_FAILED_ALREADY_EXISTS" in output:
                                print("这个软件已经安装过了......")
                            elif "INSTALL_FAILED_INVALID_APK" in output:
                                print("这个apk文件无效......")
                            elif "INSTALL_FAILED_INSUFFICIENT_STORAGE" in output:
                                print("手表的空间不足......试着清理手表的空间？")
                            elif "INSTALL_FAILED_INVALID_URI" in output:
                                print("安装过程中apk名无效......试着把错误信息复制给开发者？")
                            elif "INSTALL_FAILED_NO_SHARED_USER" in output:
                                print("软件所请求的共享用户不存在......可能是手表不兼容，试着在Androidmanifest.xml里面把sharedUserId一行删掉？说不定真有用")
                            elif "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in output:
                                print("软件安装升级失败......可能是已经安装过了或者卸载了但数据没清干净并且签名对不上，试着重新卸载或者清理数据？")
                            elif "INSTALL_FAILED_SHARED_USER_INCOMPATIBLE" in output:
                                print("请求共享用户时签名不一致......可能是手表不兼容？\n\t还有，覆盖安装系统应用估计是行不通的")
                            elif "INSTALL_FAILED_MISSING_SHARED_LIBRARY" in output:
                                print("设备缺少软件需要的共享库......可能是手表不兼容？	")
                            elif "INSTALL_FAILED_REPLACE_COULDNT_DELETE" in output:
                                print("替换文件时无法删除......可能是系统出问题了，再试一次？")
                            elif "INSTALL_FAILED_DEXOPT" in output:
                                print("dex验证失败......可能是软件有问题或者空间不够了？")
                            elif "INSTALL_FAILED_OLDER_SDK" in output:
                                print("软件所要求的系统版本太低了......在这里装不了")
                            elif "INSTALL_FAILED_NEWER_SDK" in output:
                                print("软件所要求的系统版本太高了......在这里装不了")
                            elif "INSTALL_PARSE_FAILED_UNEXPECTED_EXCEPTION" in output:
                                print("解析包时遇到了未知问题......可能是软件不兼容或者你丢进来的不是个apk文件？")
                            elif "INSTALL_FAILED_CONFLICTING_PROVIDER" in output:
                                print("这个软件里使用了设备里已经存在的内容提供器（ContentProvider），安装不了")
                            elif "INSTALL_FAILED_TEST_ONLY" in output:
                                print("这个应用仅供测试，不用正经的install安装不了（可以试着自己用install命令,记得加-t参数）")
                            elif "INSTALL_FAILED_CPU_ABI_INCOMPATIBLE" in output:
                                print("这个应用与CPU不兼容......安装不了")
                            elif "INSTALL_FAILED_MISSING_FEATURE" in output:
                                print("应用使用了设备不可用的功能......")
                            elif "INSTALL_FAILED_CONTAINER_ERROR" in output:
                                print("文件传输（应该是）时出现了错误......可能是签名有问题，重新给安装包签名？")
                            elif "INSTALL_FAILED_INVALID_INSTALL_LOCATION" in output:
                                print("软件不能被安装到此位置......\n\t（不对啊，为什么会出现这奇葩错误）")
                            elif "INSTALL_FAILED_MEDIA_UNAVAILABLE" in output:
                                print("软件安装位置不可用......\n\t这又是什么新奇的错误，从没见过手表会有其他设备的）")
                            elif "INSTALL_FAILED_VERIFICATION_TIMEOUT" in output:
                                print("验证安装包超时......")
                            elif "INSTALL_FAILED_VERIFICATION_FAILURE" in output:
                                print("验证安装包失败......")
                            elif "INSTALL_FAILED_PACKAGE_CHANGED" in output:
                                print("软件包被替换了......可能是软件包在安装过程中被修改了？（我也不确定）")
                            elif "INSTALL_FAILED_UID_CHANGED" in output:
                                print("以前安装该应用时与分配的UID与本次不一致......试着清除以前安装过的残留文件？")
                            elif "INSTALL_FAILED_VERSION_DOWNGRADE" in output:
                                print("已经安装过更高的版本了......试着把它卸载了？")
                            elif "INSTALL_FAILED_PERMISSION_MODEL_DOWNGRADE" in output:
                                print("已安装 target SDK 支持运行时权限的同名应用，要安装的版本不支持运行时权限（网上搜的，听起来很高级）")
                            elif "INSTALL_PARSE_FAILED_NOT_APK" in output:
                                print("这个文件不是apk......（啊？？？？）")
                            elif "INSTALL_PARSE_FAILED_BAD_MANIFEST" in output:
                                print("无法解析软件包中的AndroidManifest.xml文件......")
                            elif "INSTALL_PARSE_FAILED_NO_CERTIFICATES" in output:
                                print("安装包没有签名......给它签一个名？")
                            elif "INSTALL_PARSE_FAILED_INCONSISTENT_CERTIFICATES" in output:
                                print("应用的签名与已安装过的不一致......卸载以前的版本试试？")
                            elif "INSTALL_PARSE_FAILED_CERTIFICATE_ENCODING" in output:
                                print("Certificate（证书？）解码失败......")
                            elif "INSTALL_PARSE_FAILED_BAD_PACKAGE_NAME" in output:
                                print("安装包中的AndroidManifest.xml里没有或者使用了无效的包名......（软件的锅）")
                            elif "INSTALL_PARSE_FAILED_BAD_SHARED_USER_ID" in output:
                                print("安装包中的AndroidManifest.xml里指定了无效的共享用户ID......")
                            elif "INSTALL_PARSE_FAILED_MANIFEST_MALFORMED" in output:
                                print("解析 manifest 文件时遇到结构性错误（网上搜的，也是软件的锅）")
                            elif "INSTALL_PARSE_FAILED_MANIFEST_EMPTY" in output:
                                print("在 manifest 文件里找不到找可操作标签（instrumentation 或 application）（这也是网上搜的，也是软件的锅）")
                            elif "INSTALL_FAILED_INTERNAL_ERROR" in output:
                                print("系统出错了......")
                            elif "INSTALL_FAILED_USER_RESTRICTED" in output:
                                print("此用户被限制安装应用了......(?)")
                            elif "INSTALL_FAILED_DUPLICATE_PERMISSION" in output:
                                print("应用定义的权限已经存在了......")
                            elif "INSTALL_FAILED_NO_MATCHING_ABIS" in output:
                                print("这个软件和设备的CPU不兼容......")
                            elif "INSTALL_CANCELED_BY_USER" in output:
                                print("安装被用户取消了......（？？？？？？）")
                            elif "INSTALL_FAILED_ACWF_INCOMPATIBLE" in output:
                                print("应用与设备不兼容........")
                            elif "is the system running?" in output:
                                print("系统还未运行，请稍后再试试......")
                            else:
                                print("没见过的新奇错误，发给开发者看看？")

                            if "INSTALL_FAILED_ALREADY_EXISTS" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件已经安装过了......将会跳过.")
                            elif "INSTALL_FAILED_INVALID_APK" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个apk文件无效......")
                            elif "INSTALL_FAILED_INSUFFICIENT_STORAGE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：手表的空间不足......试着清理手表的空间？")
                            elif "INSTALL_FAILED_INVALID_URI" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：安装过程中apk名无效......试着把错误信息复制给开发者？")
                            elif "INSTALL_FAILED_NO_SHARED_USER" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所请求的共享用户不存在......可能是手表不兼容，试着在Androidmanifest.xml里面把sharedUserId一行删掉？说不定真有用")
                            elif "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件安装升级失败......可能是已经安装过了或者卸载了但数据没清干净并且签名对不上，试着重新卸载或者清理数据？")
                            elif "INSTALL_FAILED_SHARED_USER_INCOMPATIBLE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：请求共享用户时签名不一致......可能是手表不兼容？\n\t还有，覆盖安装系统应用估计是行不通的")
                            elif "INSTALL_FAILED_MISSING_SHARED_LIBRARY" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：设备缺少软件需要的共享库......可能是手表不兼容？	")
                            elif "INSTALL_FAILED_REPLACE_COULDNT_DELETE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：替换文件时无法删除......可能是系统出问题了，再试一次？")
                            elif "INSTALL_FAILED_DEXOPT" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：dex验证失败......可能是软件有问题或者空间不够了？")
                            elif "INSTALL_FAILED_OLDER_SDK" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所要求的系统版本太低了......在这里装不了")
                            elif "INSTALL_FAILED_NEWER_SDK" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所要求的系统版本太高了......在这里装不了")
                            elif "INSTALL_PARSE_FAILED_UNEXPECTED_EXCEPTION" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：解析包时遇到了未知问题......可能是软件不兼容或者你丢进来的不是个apk文件？")
                            elif "INSTALL_FAILED_CONFLICTING_PROVIDER" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件里使用了设备里已经存在的内容提供器（ContentProvider），安装不了")
                            elif "INSTALL_FAILED_TEST_ONLY" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个应用仅供测试，不用正经的install安装不了（可以试着自己用install命令,记得加-t参数）")
                            elif "INSTALL_FAILED_CPU_ABI_INCOMPATIBLE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个应用与CPU不兼容......安装不了")
                            elif "INSTALL_FAILED_MISSING_FEATURE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：应用使用了设备不可用的功能......")
                            elif "INSTALL_FAILED_CONTAINER_ERROR" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：文件传输（应该是）时出现了错误......可能是签名有问题，重新给安装包签名？")
                            elif "INSTALL_FAILED_INVALID_INSTALL_LOCATION" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件不能被安装到此位置......\n\t（不对啊，为什么会出现这奇葩错误）")
                            elif "INSTALL_FAILED_MEDIA_UNAVAILABLE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件安装位置不可用......\n\t这又是什么新奇的错误，从没见过手表会有其他设备的）")
                            elif "INSTALL_FAILED_VERIFICATION_TIMEOUT" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：验证安装包超时......")
                            elif "INSTALL_FAILED_VERIFICATION_FAILURE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：验证安装包失败......")
                            elif "INSTALL_FAILED_PACKAGE_CHANGED" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：软件包被替换了......可能是软件包在安装过程中被修改了？（我也不确定）")
                            elif "INSTALL_FAILED_UID_CHANGED" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：以前安装该应用时与分配的UID与本次不一致......试着清除以前安装过的残留文件？")
                            elif "INSTALL_FAILED_VERSION_DOWNGRADE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：已经安装过更高的版本了......试着把当前的版本卸载了？")
                            elif "INSTALL_FAILED_PERMISSION_MODEL_DOWNGRADE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：已安装 target SDK 支持运行时权限的同名应用，要安装的版本不支持运行时权限（网上搜的，听起来很高级）")
                            elif "INSTALL_PARSE_FAILED_NOT_APK" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个文件不是apk......（啊？？？？）")
                            elif "INSTALL_PARSE_FAILED_BAD_MANIFEST" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：无法解析软件包中的AndroidManifest.xml文件......")
                            elif "INSTALL_PARSE_FAILED_NO_CERTIFICATES" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包没有签名......给它签一个名？")
                            elif "INSTALL_PARSE_FAILED_INCONSISTENT_CERTIFICATES" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：应用的签名与已安装过的不一致......卸载以前的版本试试？")
                            elif "INSTALL_PARSE_FAILED_CERTIFICATE_ENCODING" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：Certificate（证书？）解码失败......")
                            elif "INSTALL_PARSE_FAILED_BAD_PACKAGE_NAME" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包中的AndroidManifest.xml里没有或者使用了无效的包名......（软件的锅）")
                            elif "INSTALL_PARSE_FAILED_BAD_SHARED_USER_ID" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包中的AndroidManifest.xml里指定了无效的共享用户ID......")
                            elif "INSTALL_PARSE_FAILED_MANIFEST_MALFORMED" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：解析 manifest 文件时遇到结构性错误（网上搜的，也是软件的锅）")
                            elif "INSTALL_PARSE_FAILED_MANIFEST_EMPTY" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：在 manifest 文件里找不到找可操作标签（instrumentation 或 application）（这也是网上搜的，也是软件的锅）")
                            elif "INSTALL_FAILED_INTERNAL_ERROR" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：系统出错了......")
                            elif "INSTALL_FAILED_USER_RESTRICTED" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：此用户被限制安装应用了......(?)")
                            elif "INSTALL_FAILED_DUPLICATE_PERMISSION" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：应用定义的权限已经存在了......")
                            elif "INSTALL_FAILED_NO_MATCHING_ABIS" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件和设备的CPU不兼容......")
                            elif "INSTALL_CANCELED_BY_USER" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：安装被用户取消了......（？？？？？？）")
                            elif "INSTALL_FAILED_ACWF_INCOMPATIBLE" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：应用与设备不兼容........")
                            elif "is the system running?" in output:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：系统还未运行，请稍后再试试")
                            else:
                                write_log(script_filename,script_PID,1,"错误原因和解决方案：没见过的新奇错误，发给开发者看看？")
                        pause()

                elif inputmsg == "4":
                    chcp(936)
                    os.system("title 真的啥也不是啊的工具箱-刷机工具箱")
                    while True:
                        cls()
                        write_log(script_filename,script_PID,1,"进入了一键刷机工具箱板块（4）。")
                        cls
                        load_functionmenu("刷机工具箱", "这个板块是整个工具箱里面最不靠谱的一个板块（我主攻adb的）\n所以这个板块除了一键root和读取分区的功能建议都不要用（等我测试好再说吧）",
                            "想要先逝逝哪个功能？", {1:"提取指定的分区（暂未完工）", 2:"进行一键root（部分开放）", 3:"尝试使用备份救砖（暂未开放）"},
                            "注：在刷机中不要断开连接，不然就得救砖了（方法在1-3，较粗略，建议询问大佬）")
                        os.system("title 真的啥也不是啊的工具箱-进行root")
                        inputmsg = input("你的选项：")
                        
                        if inputmsg == "0":
                            break

                        elif inputmsg == "1":
                            pause("还暂未完工......再等等？（按任意键返回菜单）")
                            continue

                        elif inputmsg == "2":
                            chcp(936)
                            while True:
                                write_log(script_filename,script_PID,1,"进入了刷机工具箱板块（4）中的一键root功能（2）。")
                                show_msgbox("进行root","等待设备连接......")
                                wait_for_device(False,False)
                                if len(run_command("adb devices",showoutput=False).splitlines()) > 2:
                                    write_log(script_filename,script_PID,1,"连接了多个设备，将会提示用户......")
                                    print("请确保只连接一个设备！")
                                    pause(True)
                                write_log(script_filename,script_PID,1,"获取型号和版本号......")
                                device_system_version = getprop("ro.product.current.softversion")
                                device_model = getprop("ro.product.model")
                                write_log(script_filename,script_PID,1,"当前连接的设备：%s-%s"%(device_model,device_system_version))
                                print("当前连接的设备：%s-%s"%(device_model,device_system_version))
                                print("但是，注意！")
                                write_log(script_filename,script_PID,1,"完成，显示警告信息......")
                                if not noflashlight: 
                                    write_log(script_filename,script_PID,1,"闪烁......")
                                    for __count in range(4):
                                        time.sleep(0.15)
                                        os.system("color 7C")
                                        time.sleep(0.15)
                                        os.system("color C7")
                                    os.system("color %s"%defaultcolor)
                                cecho("{FC}请确保你的手表的处于以下版本！！！{07}{\\n}\
    低版本：{\\n}\
    {\\t}暂未开放{\\n}\
    高版本：{\\n}\
    {\\t}Z6巅峰版:{\\t}{A0}1.4.2{07}或{A0}2.3.0{07}{\\n}\
    {\\t}Z7：{\\t}{\\t}{A0}1.7.2{07}或{A0}2.0.0{07}{\\n}\
    {\\t}Z7A：{\\t}{\\t}{E0}1.4.0{07}{\\n}\
    {\\t}Z8：{\\t}{\\t}{A0}2.2.1{07}{\\n}\
    {\\t}Z8少年版:{\\t}{A0}2.2.1{07}{\\n}\
    {\\n}除了已经通过测试的几个版本，其他的我真的没把握完全成功\
    {\\n}（......别看我，这我真不负责的）{\\n}\
    ")
                                print("显示为绿色的为已通过测试，黄色为未测试，红色为未通过测试")
                                print("手表最好是刚降完级并且没有插卡，处于未绑定状态的，不然很难搞")
                                print("如果看到型号和版本号没加载出来或者有问题不要开始！！（不然会炸）")
                                print("当前连接的设备：%s-%s"%(device_model,device_system_version))
                                if (device_model,device_system_version) == ("Z6_DFB","1.4.2"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，已经开放......")
                                    cecho("虽然说当前版本已经经过了测试，但还是不敢保证{7c}一定（在外界干扰下）会成功{%s}{\\n}"%defaultcolor)
                                elif (device_model,device_system_version) == ("Z6_DFB","2.3.0"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，已经开放......")
                                    cecho("虽然说当前版本已经经过了测试，但还是不敢保证{7c}一定（在外界干扰下）会成功{%s}{\\n}"%defaultcolor)
                                elif (device_model,device_system_version) == ("Z7","2.0.0"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，已经开放......")
                                    cecho("虽然说当前版本已经经过了测试，但还是不敢保证{7c}一定（在外界干扰下）会成功{%s}{\\n}"%defaultcolor)
                                elif (device_model,device_system_version) == ("Z8","2.2.1"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，已经开放......")
                                    cecho("虽然说当前版本已经经过了测试，但还是不敢保证{7c}一定（在外界干扰下）会成功{%s}{\\n}"%defaultcolor)
                                elif (device_model,device_system_version) == ("Z8_SNB","2.2.1"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，已经开放......")
                                    cecho("虽然说当前版本已经经过了测试，但还是不敢保证{7c}一定（在外界干扰下）会成功{%s}{\\n}"%defaultcolor)
                                elif (device_model,device_system_version) == ("Z7","1.7.2"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，仍在测试......")
                                    cecho("当前版本还{7c}暂未经过测试{%s}，不敢保证一定会成功{\n}"%defaultcolor)
                                elif (device_model,device_system_version) == ("Z7A","1.4.0"):
                                    write_log(script_filename,script_PID,1,"当前为高版本，仍在测试......")
                                    cecho("当前版本还{7c}暂未经过测试{%s}，不敢保证一定会成功{\n}"%defaultcolor)    
                                else:
                                    write_log(script_filename,script_PID,1,"当前版本号不正常......")
                                    print("当前版本号貌似不对......要重新检测吗？（yes为是，其他取消）")
                                    write_log(script_filename,script_PID,1,"询问用户是否重新检测......")
                                    if choose(["yes","no"]) == 1:
                                        write_log(script_filename,script_PID,1,"重新检测......")
                                        continue 
                                    else:
                                        write_log(script_filename,script_PID,1,"返回上级......")
                                        pause("那么，按任意键返回菜单......")
                                        break
                                write_log(script_filename,script_PID,1,"询问用户是否继续......")
                                print("要继续吗？（yes为是，其他为否）")
                                if choose(["yes","no"]) != 1:
                                    write_log(script_filename,script_PID,1,"用户拒绝继续，将会在按任意键后返回上级......")
                                    pause("那么，按任意键返回菜单......")
                                    break
                                write_log(script_filename,script_PID,1,"那么将会开始......")
                                print("那么，开始吧！")
                                cecho("记住，在整个操作过程中，除了要求操作的部分，{04}千万不要让手表与电脑断开连接！！！{%s}{\n}"%defaultcolor)
                                print("\n将设备重启到9008......")
                                write_log(script_filename,script_PID,1,"将设备重启到9008......")
                                output = run_command("adb reboot edl")
                                while True:
                                    print("\n等待3秒后检测设备......")
                                    write_log(script_filename,script_PID,1,"等待3秒后检测设备......")
                                    time.sleep(3.0)
                                    output = run_command("lsusb")
                                    if output == "" or output.isspace():
                                        print("暂未检测到设备......将会重试")
                                        write_log(script_filename,script_PID,2,"暂未检测到设备......将会重试")
                                        continue
                                    elif "QDLoader 9008" in output:
                                        print("已找到设备，读取端口号......")
                                        write_log(script_filename,script_PID,1,"已找到设备，读取端口号......")
                                        device_qdloader_portnum = str(output.split("COM")[1]).split(")")[0]
                                        write_log(script_filename,script_PID,1,"当前寻找到的端口号：COM%s。"%device_qdloader_portnum)
                                        print("当前寻找到的端口号：COM%s。"%device_qdloader_portnum)
                                        if not device_qdloader_portnum.isdigit():
                                            print("端口号读取失败......将会重试")
                                            write_log(script_filename,script_PID,2,"端口号读取失败......将会重试")
                                            continue
                                        else:
                                            device_qdloader_portnum = int(device_qdloader_portnum)
                                            print("完成！（步骤1/7）")
                                            write_log(script_filename,script_PID,1,"步骤1/7已完成。")
                                            break
                                    elif "90B8" in output:
                                        print("找到了，但还处于正常模式\n将会重启它到9008......")
                                        write_log(script_filename,script_PID,1,"目前该设备还未重启到9008，将会试着重新重启......")
                                        run_command("adb reboot edl")
                                        write_log(script_filename,script_PID,1,"完成，重新检测设备......")
                                        print("完成，重新检测设备......")
                                time.sleep(2.0)
                                abandon_root = False
                                while True:
                                    write_log(script_filename,script_PID,1,"发送分区表文件:firmware\\prog_emmc_firehose_8937_ddr_hisen.mbn......")
                                    print("\n发送分区表文件:firmware\\prog_emmc_firehose_8937_ddr_hisen.mbn......")
                                    print("--------------------输出（乱码就忍了吧）--------------------")
                                    output = run_sync_command("QSaharaServer -s 13:firmware\\prog_emmc_firehose_8937_ddr_hisen.mbn -p \\\\.\\COM%d"%\
                                        device_qdloader_portnum,return_encoding="ANSI")
                                    print("--------------------------------------------")
                                    if "Error" in output or "ERROR" in output:
                                        write_log(script_filename,script_PID,2,"检测到了异常的输出：")
                                        print("貌似出错了......下面是可能的出错原因")
                                        for output_line in str(output).splitlines():
                                            if "ERROR" in output_line.upper():
                                                write_log(script_filename,script_PID,2,output_line)
                                                print(output_line)
                                        print("将输出发给开发者说不定能解决这个问题......")
                                        print("要重新尝试吗？（yes为是，其他为否）")
                                        write_log(script_filename,script_PID,1,"询问用户是否重试......")
                                        abandon_root = False
                                        choosenum = choose()
                                        if choosenum == 1:
                                            write_log(script_filename,script_PID,1,"重试......")
                                            continue
                                        else:
                                            abandon_root = True
                                            write_log(script_filename,script_PID,1,"按任意键后返回菜单......")
                                            pause("那么，按任意键返回菜单......")
                                            break
                                    else:
                                        write_log(script_filename,script_PID,1,"步骤2/7已完成。")
                                        print("完成！（步骤2/7）")
                                        break
                                if abandon_root:break
                                time.sleep(2.0)
                                write_log(script_filename,script_PID,1,"刷入镜像:firmware\\%s_%s.xml......"%(device_model,device_system_version))
                                print("\n刷入镜像:firmware\\%s_%s.xml......"%(device_model,device_system_version))
                                while True:
                                    print("--------------------输出（乱码就忍了吧）--------------------") # noprompt是不询问，showpercentage是展示百分比，setact..是设置活动分区（应该吧）
                                    output = run_sync_command("fh_loader --port=\\\\.\\COM%s --sendxml=%s_%s.xml --search_path=firmware\
                --noprompt --showpercentagecomplete --memoryname=eMMC --setactivepartition=0 --reset"%(device_qdloader_portnum,device_model,device_system_version),
                                    return_encoding="ANSI")
                                    print("--------------------------------------------")
                                    if "Error" in output or "ERROR" in output:
                                        print("貌似出错了......下面是可能的出错原因")
                                        write_log(script_filename,script_PID,2,"检测到了异常的输出：")
                                        for output_line in str(output).splitlines():
                                            if "ERROR" in output_line.upper():
                                                print(output_line)
                                                write_log(script_filename,script_PID,2,output_line)
                                        print("将输出发给开发者说不定能解决这个问题......")
                                        print("要重新尝试吗？（yes为是，其他为否）")
                                        write_log(script_filename,script_PID,1,"询问用户是否重试......")
                                        abandon_root = False
                                        choosenum = choose()
                                        if choosenum == 1:
                                            write_log(script_filename,script_PID,1,"重试......")
                                            continue
                                        else:
                                            abandon_root = True
                                            write_log(script_filename,script_PID,1,"按任意键后返回菜单......")
                                            pause("那么，按任意键返回菜单......")
                                            break
                                    else:
                                        print("完成！（步骤3/7）")
                                        write_log(script_filename,script_PID,1,"步骤3/7已完成。")
                                        break
                                if abandon_root:break
                                time.sleep(2)
                                write_log(script_filename,script_PID,1,"等待设备启动......")
                                print("\n等待设备启动......")
                                wait_for_device(False,False)
                                write_log(script_filename,script_PID,1,"获取magisk版本......")
                                magisk_version = run_command("adb shell magisk -v",showoutput=False)
                                if magisk_version == "23.0:MAGISK":
                                    print("Magisk 23.0 安装成功！")
                                    write_log(script_filename,script_PID,1,"Magisk 23.0 安装成功！")
                                else:
                                    write_log(script_filename,script_PID,1,"Magisk 23.0 安装失败......")
                                    pause("Magisk貌似没有安装成功......试着把全部输出或者日志发给开发者？（日志在文件夹的data\\log里面）\n（按任意键返回菜单）")
                                    continue
                                print("等待设备启动（45秒）......")
                                write_log(script_filename,script_PID,1,"等待设备启动（45秒）......")
                                print("如果发现设备已经完全开机（亮屏）可以按任意键继续")
                                os.system("timeout 45")
                                print("以pm install安装Magisk（一个root管理器）......")
                                write_log(script_filename,script_PID,1,"用一般pm法安装magisk......")
                                root_pm_install_tries = 0
                                root_pm_install_success = False
                                while root_pm_install_tries < 3:
                                    root_pm_install_tries += 1
                                    write_log(script_filename,script_PID,1,"进行%d/3次尝试......"%root_pm_install_tries)
                                    print("\n进行%d/3次尝试......"%root_pm_install_tries)
                                    print("--------------------输出--------------------")
                                    output = run_command("adb shell pm install magisk.apk")
                                    print("--------------------------------------------")
                                    if "Success" not in output:
                                        write_log(script_filename,script_PID,2,"安装失败......再次尝试")
                                        print("貌似没有成功......将会再次尝试")
                                        continue
                                    else:
                                        root_pm_install_success = True
                                        write_log(script_filename,script_PID,1,"安装成功！")
                                        print("安装成功！")
                                if not root_pm_install_success:
                                    print("""\npm install失败了，将会尝试以"三步法"安装Magisk......""")
                                    write_log(script_filename,script_PID,1,"pm install失败，将会尝试以三步法安装Magisk......")
                                inputmsg = "magisk.apk"
                                root_general_install_tries = 0
                                root_general_install_success = True
                                while root_general_install_tries <= 3:
                                    root_general_install_tries += 1
                                    print("\n进行%d/3次尝试......"%root_general_install_tries)
                                    write_log(script_filename,script_PID,1,"进行%d/3次尝试......"%root_general_install_tries)
                                    write_log(script_filename,script_PID,1,"复制Magisk到%s\\current_installation.apk......"%cache_path)
                                    returncode = run_command("copy %s %s\\current_installation.apk"%(inputmsg,cache_path),"ANSI",True,True,True)
                                    if returncode != 0:
                                        if returncode == 4:
                                            print("写文件时出现了错误......盘满了？ ")
                                            write_log(script_filename,script_PID,1,"写文件时出现了错误......")
                                        if returncode == 3:
                                            print("预置的错误终止了操作......")
                                            write_log(script_filename,script_PID,1,"预置错误终止了操作.....")
                                        if returncode == 2:
                                            print("你通过ctrl+c终止了操作......")
                                            write_log(script_filename,script_PID,1,"通过ctrl+c终止了操作......（脚本怎么还活着？？？）")
                                        if returncode == 1:
                                            print("未找到此文件......")
                                            write_log(script_filename,script_PID,1,"未找到此文件......")
                                        write_log(script_filename,script_PID,1,"重新执行......")

                                        continue
                                    print("步骤4（1/5）已完成。")
                                    write_log(script_filename,script_PID,1,"步骤4（1/5）已完成。")
                                    print("\n传输文件到手表里......")
                                    write_log(script_filename,script_PID,1,"将文件传输进手表......")
                                    wait_for_device(True)
                                    output = run_command("adb push %s\\current_installation.apk /sdcard/current_installation.apk"%cache_path)
                                    if "error" in output:
                                        write_log(script_filename,script_PID,1,"传输貌似失败了......")
                                        print("传输貌似失败了......")
                                        if "failed to read copy response" in output == -1:
                                            write_log(script_filename,script_PID,1,"可能是因为中途断开连接，将会通知用户。")
                                            print("可能是传输中途断开连接了......")
                                        if "read from device" in output == -1:
                                            write_log(script_filename,script_PID,1,"啊？push锁没解？")
                                            print("push锁没解？不对吧，将会重试")
                                        continue
                                    else:
                                        print("传输成功！步骤4（2/5）")
                                        write_log(script_filename,script_PID,1,"传输完成！")

                                    
                                    write_log(script_filename,script_PID,1,"步骤4（2/5）已完成。")

                                    create_install_session_tries = 0

                                    while create_install_session_tries < 3:
                                        write_log(script_filename,script_PID,1,"创建安装进程......")
                                        print("\n创建安装进程......")

                                        output = run_command("adb shell pm install-create")
                                        if "Success" in output:
                                            write_log(script_filename,script_PID,1,"进程创建成功，获取进程编号......")
                                            print("进程创建成功，获取进程编号......")
                                            install_session_id = output.split("[")[1]
                                            install_session_id = install_session_id.split("]")[0]
                                            if install_session_id.isdigit():
                                                install_session_id = int(install_session_id)
                                                break
                                            else:
                                                create_install_session_tries += 1
                                                write_log(script_filename,script_PID,2,"进程编号读取失败......将会进行第%d/3次重试"%create_install_session_tries)
                                                print("进程编号读取失败......将会进行第%d/3次重试"%create_install_session_tries)
                                                continue

                                        else:
                                            create_install_session_tries += 1
                                            write_log(script_filename,script_PID,2,"进程创建失败或者没有获取到正确的输出......将会进行第%d/3次重试"%create_install_session_tries)
                                            print("进程创建失败或者没有获取到正确的输出......将会进行第%d/3次重试"%create_install_session_tries)
                                            continue

                                    if create_install_session_tries >= 3:
                                        pause("获取进程ID失败......试着打开手表的串口？（按任意键继续）")
                                        write_log(script_filename,script_PID,3,"进程创建失败......安装失败！")

                                    print("获取到的进程ID:%d"%install_session_id)
                                    write_log(script_filename,script_PID,1,"进程创建完成！")
                                    print("步骤4（3/5）已完成。")
                                    write_log(script_filename,script_PID,1,"步骤4（3/5）已完成。")
                                    print("\n写入安装包......")
                                    write_log(script_filename,script_PID,1,"写入安装包......")

                                    output = run_command("adb shell pm install-write %d com.justnothing /sdcard/current_installation.apk"%install_session_id)
                                    if "No such file or directory" in output:
                                        write_log(script_filename,script_PID,3,"读取和写入安装包时未找到文件......安装失败！")
                                        pause("在手表内没有找到刚刚传输的文件......可能是adb push出问题了，\n传输文件到手表的那个操作的输出中可能会有问题的描述\n（按任意键继续）")
                                        continue
                                    elif "Failed to write" in output:
                                        write_log(script_filename,script_PID,3,"读取和写入安装包时内存不足......安装失败！")
                                        pause("写入失败了......是不是手表内存满了？\n（按任意键继续）")
                                        continue

                                    if str(output.split(" ")[2]).isdigit():
                                        write_log(script_filename,script_PID,1,"完成，本次写入了%s字节。"%output.split(" ")[2])
                                        print("完成，本次写入了%s字节。"%output.split(" ")[2],end="")
                                        streamed_bytes = int(output.split(" ")[2])
                                        if streamed_bytes in range(B_in_1KB,B_in_1KB*KB_in_1MB):
                                            print("（%sKB）"%round(streamed_bytes/B_in_1KB,2))
                                        elif streamed_bytes in range(B_in_1KB*KB_in_1MB,B_in_1KB*KB_in_1MB*MB_in_1GB):
                                            print("（%sMB）"%round(streamed_bytes/B_in_1KB/KB_in_1MB,2))
                                        elif streamed_bytes > B_in_1KB*KB_in_1MB/MB_in_1GB:
                                            print("（%sGB）"%round(streamed_bytes/B_in_1KB/KB_in_1MB/MB_in_1GB,2))
                                        else:
                                            print()

                                        if streamed_bytes < 10000:
                                            write_log(script_filename,script_PID,2,"安装包小得有点过分......可能会出现未知问题")
                                            print("这安装包有点小啊......是认真的吗？")
                                    else:
                                        print("没有获取到正确的写入字节数......可能出错了，但还是会继续")
                                    write_log(script_filename,script_PID,1,"步骤4（4/5）已完成。")
                                    print("步骤4（4/5）已完成。")
                                    print("\n最后一步：确认安装")
                                    write_log(script_filename,script_PID,1,"最后一步：确认安装")
                                    output = run_command("adb shell pm install-commit %s"%install_session_id,showoutput=False)
                                    if exist("cache\\current_installation.apk"):os.remove("cache\\current_installation.apk")
                                    run_command("adb shell rm /sdcard/current_installation.apk",showoutput=False)
                                    if "Success" in output:
                                        for __count in range(windowcharwidth):print("-",end="")
                                        print()
                                        print("安装成功！".rjust(round((windowcharwidth/2)+1)," "))
                                        for __count in range(windowcharwidth):print("-",end="")
                                        print()
                                        write_log(script_filename,script_PID,1,"安装成功！")
                                        root_general_install_success = True
                                        print("步骤4（5/5）已完成。")
                                        break

                                    else:
                                        for __count in range(windowcharwidth):print("-",end="")
                                        print()
                                        print("安装失败！".rjust((round(windowcharwidth/2)+1)," "))
                                        for __count in range(windowcharwidth):print("-",end="")
                                        write_log(script_filename,script_PID,2,"安装失败！")
                                        print()
                                        print("错误信息：%s"%output)
                                        print("\t",end="")
                                        if "INSTALL_FAILED_ALREADY_EXISTS" in output:
                                            root_general_install_tries -= 1
                                            root_general_install_success = True
                                            print("magisk已经安装，跳过。")
                                        elif "INSTALL_FAILED_INVALID_APK" in output:
                                            print("这个apk文件无效......")
                                        elif "INSTALL_FAILED_INSUFFICIENT_STORAGE" in output:
                                            print("手表的空间不足......试着清理手表的空间？")
                                            pause()
                                        elif "INSTALL_FAILED_INVALID_URI" in output:
                                            print("安装过程中apk名无效......试着把错误信息复制给开发者？")
                                        elif "INSTALL_FAILED_NO_SHARED_USER" in output:
                                            print("软件所请求的共享用户不存在......可能是手表不兼容，试着在Androidmanifest.xml里面把sharedUserId一行删掉？说不定真有用")
                                        elif "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in output:
                                            print("软件安装升级失败......可能是已经安装过了或者卸载了但数据没清干净并且签名对不上，将会试着试着重新卸载或者清理数据......")
                                            root_general_install_tries -= 1
                                            run_command("adb shell pm uninstall --user 0 com.topjohnwu.magisk")
                                        elif "INSTALL_FAILED_SHARED_USER_INCOMPATIBLE" in output:
                                            print("请求共享用户时签名不一致......可能是手表不兼容？\n\t还有，覆盖安装系统应用估计是行不通的")
                                        elif "INSTALL_FAILED_MISSING_SHARED_LIBRARY" in output:
                                            print("设备缺少软件需要的共享库......可能是手表不兼容？	")
                                        elif "INSTALL_FAILED_REPLACE_COULDNT_DELETE" in output:
                                            print("替换文件时无法删除......可能是系统出问题了，再试一次？")
                                        elif "INSTALL_FAILED_DEXOPT" in output:
                                            print("dex验证失败......可能是软件有问题或者空间不够了？")
                                        elif "INSTALL_FAILED_OLDER_SDK" in output:
                                            print("软件所要求的系统版本太低了......在这里装不了")
                                        elif "INSTALL_FAILED_NEWER_SDK" in output:
                                            print("软件所要求的系统版本太高了......在这里装不了")
                                        elif "INSTALL_PARSE_FAILED_UNEXPECTED_EXCEPTION" in output:
                                            print("解析包时遇到了未知问题......可能是软件不兼容或者你丢进来的不是个apk文件？")
                                        elif "INSTALL_FAILED_CONFLICTING_PROVIDER" in output:
                                            print("这个软件里使用了设备里已经存在的内容提供器（ContentProvider），安装不了")
                                        elif "INSTALL_FAILED_TEST_ONLY" in output:
                                            print("这个应用仅供测试，不用正经的install安装不了（可以试着自己用install命令,记得加-t参数）")
                                        elif "INSTALL_FAILED_CPU_ABI_INCOMPATIBLE" in output:
                                            print("这个应用与CPU不兼容......安装不了（？？？）")
                                        elif "INSTALL_FAILED_MISSING_FEATURE" in output:
                                            print("应用使用了设备不可用的功能......")
                                        elif "INSTALL_FAILED_CONTAINER_ERROR" in output:
                                            print("文件传输（应该是）时出现了错误......可能是签名有问题，重新给安装包签名？")
                                        elif "INSTALL_FAILED_INVALID_INSTALL_LOCATION" in output:
                                            print("软件不能被安装到此位置......\n\t（不对啊，为什么会出现这奇葩错误）")
                                        elif "INSTALL_FAILED_MEDIA_UNAVAILABLE" in output:
                                            print("软件安装位置不可用......\n\t这又是什么新奇的错误，从没见过手表会有其他设备的）")
                                        elif "INSTALL_FAILED_VERIFICATION_TIMEOUT" in output:
                                            print("验证安装包超时......")
                                        elif "INSTALL_FAILED_VERIFICATION_FAILURE" in output:
                                            print("验证安装包失败......")
                                        elif "INSTALL_FAILED_PACKAGE_CHANGED" in output:
                                            print("软件包被替换了......可能是软件包在安装过程中被修改了？（我也不确定）")
                                        elif "INSTALL_FAILED_UID_CHANGED" in output:
                                            print("以前安装该应用时与分配的UID与本次不一致......试着清除以前安装过的残留文件？")
                                        elif "INSTALL_FAILED_VERSION_DOWNGRADE" in output:
                                            print("已经安装过更高的版本了......将会尝试卸载当前的版本后重试")
                                            root_general_install_tries -= 1
                                            run_command("adb shell pm uninstall --user 0 com.topjohnwu.magisk")
                                        elif "INSTALL_FAILED_PERMISSION_MODEL_DOWNGRADE" in output:
                                            print("已安装 target SDK 支持运行时权限的同名应用，要安装的版本不支持运行时权限（网上搜的，听起来很高级）")
                                        elif "INSTALL_PARSE_FAILED_NOT_APK" in output:
                                            print("这个文件不是apk......（啊？？？？）")
                                        elif "INSTALL_PARSE_FAILED_BAD_MANIFEST" in output:
                                            print("无法解析软件包中的AndroidManifest.xml文件......")
                                        elif "INSTALL_PARSE_FAILED_NO_CERTIFICATES" in output:
                                            print("安装包没有签名......给它签一个名？")
                                        elif "INSTALL_PARSE_FAILED_INCONSISTENT_CERTIFICATES" in output:
                                            print("应用的签名与已安装过的不一致......卸载以前的版本试试？")
                                        elif "INSTALL_PARSE_FAILED_CERTIFICATE_ENCODING" in output:
                                            print("Certificate（证书？）解码失败......")
                                        elif "INSTALL_PARSE_FAILED_BAD_PACKAGE_NAME" in output:
                                            print("安装包中的AndroidManifest.xml里没有或者使用了无效的包名......（软件的锅）")
                                        elif "INSTALL_PARSE_FAILED_BAD_SHARED_USER_ID" in output:
                                            print("安装包中的AndroidManifest.xml里指定了无效的共享用户ID......")
                                        elif "INSTALL_PARSE_FAILED_MANIFEST_MALFORMED" in output:
                                            print("解析 manifest 文件时遇到结构性错误（网上搜的，也是软件的锅）")
                                        elif "INSTALL_PARSE_FAILED_MANIFEST_EMPTY" in output:
                                            print("在 manifest 文件里找不到找可操作标签（instrumentation 或 application）（这也是网上搜的，也是软件的锅）")
                                        elif "INSTALL_FAILED_INTERNAL_ERROR" in output:
                                            print("系统出错了......")
                                        elif "INSTALL_FAILED_USER_RESTRICTED" in output:
                                            print("此用户被限制安装应用了......(?)")
                                        elif "INSTALL_FAILED_DUPLICATE_PERMISSION" in output:
                                            print("应用定义的权限已经存在了......")
                                        elif "INSTALL_FAILED_NO_MATCHING_ABIS" in output:
                                            print("这个软件和设备的CPU不兼容......")
                                        elif "INSTALL_CANCELED_BY_USER" in output:
                                            print("安装被用户取消了......（？？？？？？）")
                                        elif "INSTALL_FAILED_ACWF_INCOMPATIBLE" in output:
                                            print("应用与设备不兼容........")
                                        elif "is the system running?" in output:
                                            print("设备的系统还不在运行，将会在10秒后再次重新安装......")
                                        else:
                                            print("没见过的新奇错误，发给开发者看看？")

                                        if "INSTALL_FAILED_ALREADY_EXISTS" in output:
                                            write_log(script_filename,script_PID,1,"Magisk已经安装，跳过")
                                            break
                                        elif "INSTALL_FAILED_INVALID_APK" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：这个apk文件无效......")
                                        elif "INSTALL_FAILED_INSUFFICIENT_STORAGE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：手表的空间不足......试着清理手表的空间？")
                                        elif "INSTALL_FAILED_INVALID_URI" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：安装过程中apk名无效......试着把错误信息复制给开发者？")
                                        elif "INSTALL_FAILED_NO_SHARED_USER" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所请求的共享用户不存在......可能是手表不兼容，试着在Androidmanifest.xml里面把sharedUserId一行删掉？说不定真有用")
                                        elif "INSTALL_FAILED_UPDATE_INCOMPATIBLE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件安装升级失败......可能是已经安装过了或者卸载了但数据没清干净并且签名对不上，将会试着重新卸载或者清理数据......")
                                            continue    
                                        elif "INSTALL_FAILED_SHARED_USER_INCOMPATIBLE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：请求共享用户时签名不一致......可能是手表不兼容？\n\t还有，覆盖安装系统应用估计是行不通的")
                                        elif "INSTALL_FAILED_MISSING_SHARED_LIBRARY" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：设备缺少软件需要的共享库......可能是手表不兼容？	")
                                        elif "INSTALL_FAILED_REPLACE_COULDNT_DELETE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：替换文件时无法删除......可能是系统出问题了，再试一次？")
                                        elif "INSTALL_FAILED_DEXOPT" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：dex验证失败......可能是软件有问题或者空间不够了？")
                                        elif "INSTALL_FAILED_OLDER_SDK" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所要求的系统版本太低了......在这里装不了")
                                        elif "INSTALL_FAILED_NEWER_SDK" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件所要求的系统版本太高了......在这里装不了")
                                        elif "INSTALL_PARSE_FAILED_UNEXPECTED_EXCEPTION" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：解析包时遇到了未知问题......可能是软件不兼容或者你丢进来的不是个apk文件？")
                                        elif "INSTALL_FAILED_CONFLICTING_PROVIDER" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件里使用了设备里已经存在的内容提供器（ContentProvider），安装不了")
                                        elif "INSTALL_FAILED_TEST_ONLY" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：这个应用仅供测试，不用正经的install安装不了（可以试着自己用install命令,记得加-t参数）")
                                        elif "INSTALL_FAILED_CPU_ABI_INCOMPATIBLE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：这个应用与CPU不兼容......安装不了")
                                        elif "INSTALL_FAILED_MISSING_FEATURE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：应用使用了设备不可用的功能......")
                                        elif "INSTALL_FAILED_CONTAINER_ERROR" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：文件传输（应该是）时出现了错误......可能是签名有问题，重新给安装包签名？")
                                        elif "INSTALL_FAILED_INVALID_INSTALL_LOCATION" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件不能被安装到此位置......\n\t（不对啊，为什么会出现这奇葩错误）")
                                        elif "INSTALL_FAILED_MEDIA_UNAVAILABLE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件安装位置不可用......\n\t这又是什么新奇的错误，从没见过手表会有其他设备的）")
                                        elif "INSTALL_FAILED_VERIFICATION_TIMEOUT" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：验证安装包超时......")
                                        elif "INSTALL_FAILED_VERIFICATION_FAILURE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：验证安装包失败......")
                                        elif "INSTALL_FAILED_PACKAGE_CHANGED" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：软件包被替换了......可能是软件包在安装过程中被修改了？（我也不确定）")
                                        elif "INSTALL_FAILED_UID_CHANGED" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：以前安装该应用时与分配的UID与本次不一致......试着清除以前安装过的残留文件？")
                                        elif "INSTALL_FAILED_VERSION_DOWNGRADE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：已经安装过更高的版本，卸载并重试......")
                                            continue
                                        elif "INSTALL_FAILED_PERMISSION_MODEL_DOWNGRADE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：已安装 target SDK 支持运行时权限的同名应用，要安装的版本不支持运行时权限（网上搜的，听起来很高级）")
                                        elif "INSTALL_PARSE_FAILED_NOT_APK" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：这个文件不是apk......（啊？？？？）")
                                        elif "INSTALL_PARSE_FAILED_BAD_MANIFEST" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：无法解析软件包中的AndroidManifest.xml文件......")
                                        elif "INSTALL_PARSE_FAILED_NO_CERTIFICATES" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包没有签名......给它签一个名？")
                                        elif "INSTALL_PARSE_FAILED_INCONSISTENT_CERTIFICATES" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：应用的签名与已安装过的不一致......卸载以前的版本试试？")
                                        elif "INSTALL_PARSE_FAILED_CERTIFICATE_ENCODING" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：Certificate（证书？）解码失败......")
                                        elif "INSTALL_PARSE_FAILED_BAD_PACKAGE_NAME" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包中的AndroidManifest.xml里没有或者使用了无效的包名......（软件的锅）")
                                        elif "INSTALL_PARSE_FAILED_BAD_SHARED_USER_ID" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：安装包中的AndroidManifest.xml里指定了无效的共享用户ID......")
                                        elif "INSTALL_PARSE_FAILED_MANIFEST_MALFORMED" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：解析 manifest 文件时遇到结构性错误（网上搜的，也是软件的锅）")
                                        elif "INSTALL_PARSE_FAILED_MANIFEST_EMPTY" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：在 manifest 文件里找不到找可操作标签（instrumentation 或 application）（这也是网上搜的，也是软件的锅）")
                                        elif "INSTALL_FAILED_INTERNAL_ERROR" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：系统出错了......")
                                        elif "INSTALL_FAILED_USER_RESTRICTED" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：此用户被限制安装应用了......(?)")
                                        elif "INSTALL_FAILED_DUPLICATE_PERMISSION" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：应用定义的权限已经存在了......")
                                        elif "INSTALL_FAILED_NO_MATCHING_ABIS" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：这个软件和设备的CPU不兼容......")
                                        elif "INSTALL_CANCELED_BY_USER" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：安装被用户取消了......（？？？？？？）")
                                        elif "INSTALL_FAILED_ACWF_INCOMPATIBLE" in output:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：应用与设备不兼容........")
                                        elif "is the system running?" in output:
                                            write_log(script_filename,script_PID,1,"系统还未运行，将会等待十秒后尝试重新安装......")
                                            root_general_install_tries -= 1
                                            time.sleep(10.0)
                                        else:
                                            write_log(script_filename,script_PID,1,"错误原因和解决方案：没见过的新奇错误，发给开发者看看？")
                                    print("将会重试......")
                                    continue
                                
                                if not root_general_install_success or root_pm_install_success:
                                    write_log(script_filename,script_PID,3,"Magisk安装失败......按任意键后返回菜单")
                                    print("Magisk貌似没有安装成功......将输出发给开发者？")
                                    pause()
                                    break

                                print("完成！（步骤4/7）")
                                write_log(script_filename,script_PID,1,"步骤4/7已完成。")

                                print("\n设置屏幕密度为160......")
                                write_log(script_filename,script_PID,1,"设置屏幕密度为160......")
                                output = run_command("adb shell wm density 160")
                                write_log(script_filename,script_PID,1,"将改版本号模块传输进手表......")
                                print("将改版本号模块传输进手表......")
                                while True:
                                    output = run_command("adb push module.zip /sdcard/")
                                    if "0 skipped" not in output:
                                        write_log(script_filename,script_PID,1,"传输失败，重试......")
                                        print("传输貌似失败了......将会重试")
                                        continue
                                    else:
                                        break
                                print("将Magisk目录传输进手表......")
                                while True:
                                    output = run_command("adb push magisk\\ /sdcard/")
                                    if "0 skipped" not in output:
                                        print("传输貌似失败了......将会重试")
                                        write_log(script_filename,script_PID,1,"传输失败，重试......")
                                        continue
                                    else:
                                        break
                                print("完成！（步骤5/7）\n")
                                write_log(script_filename,script_PID,1,"步骤5/7已完成。")
                                write_log(script_filename,script_PID,1,"请求用户操作......")
                                print("""在进行接下来的操作以前，需要你帮忙操作一下
    打开magisk，点击右上角的的齿轮来打开设置界面
    往下翻，找到自动响应，设置为允许后把手表连接到电脑按任意键继续""")
                                pause(False)
                                print("重置分辨率......")
                                write_log(script_filename,script_PID,1,"重置分辨率......")
                                output = run_command("adb shell wm density reset")
                                print("修补Magisk目录......")
                                write_log(script_filename,script_PID,1,"修补Magisk目录......")
                                while True:
                                    output = run_command("adb shell su -c cp -R /sdcard/magisk /data/adb/")
                                    write_log(script_filename,script_PID,0,"复制/sdcard/magisk到/data/adb/......")
                                    if "Permission denied"  in output:
                                        write_log(script_filename,script_PID,2,"访问被拒绝......请求用户允许")
                                        print("你没有设置成功......如果已经设置了，点击在magisk的底边栏的盾牌按钮允许Shell使用超级用户权限就行")
                                        pause()
                                        continue
                                    write_log(script_filename,script_PID,0,"设置/data/adb/magisk/和其所有文件权限为744（rwxr--r--）......")
                                    run_command("adb shell su -c chmod 744 -R /data/adb/magisk/")
                                    run_command("adb shell su -c chmod 744 -R /data/adb/magisk/*")
                                    write_log(script_filename,script_PID,0,"移除原来的/data/adb/......")
                                    run_command("adb shell su -c rm /sdcard/magisk/*")
                                    break
                                write_log(script_filename,script_PID,1,"重启设备......")
                                print("重启设备......")
                                run_command("adb reboot")
                                print("完成！（步骤6/7）")
                                write_log(script_filename,script_PID,1,"步骤6/7已完成。")
                                time.sleep(2.0)
                                write_log(script_filename,script_PID,1,"等待设备重启完毕（60秒）......")
                                print("\n等待设备重启完毕（60秒）......")
                                os.system("timeout 60")
                                print("安装改版本号模块......")
                                write_log(script_filename,script_PID,1,"安装改版本号模块......")
                                root_install_module_tries = 0
                                root_install_module_success = False
                                while root_install_module_tries < 3:
                                    root_install_module_tries += 1
                                    print("\n进行%d/3次尝试......"%root_install_module_tries)
                                    write_log(script_filename,script_PID,1,"进行%d/3次尝试......"%root_install_module_tries)
                                    print("--------------------输出--------------------")
                                    output = run_command("adb shell su -c magisk --install-module /sdcard/module.zip")
                                    print("--------------------------------------------")
                                    if "Done" in output:
                                        print("安装成功！")
                                        write_log(script_filename,script_PID,1,"安装成功！")
                                        root_install_module_success = True
                                        break
                                    else:
                                        write_log(script_filename,script_PID,2,"安装失败......将会重试")
                                        print("安装失败......将会重试")
                                
                                if not root_install_module_success:
                                    write_log(script_filename,script_PID,3,"在安装改版本号模块时失败......")
                                    print("在安装改版本号模块时失败......把输出发给开发者？")
                                    pause()
                                    break
                                print("重启设备......")
                                write_log(script_filename,script_PID,1,"重启设备......")
                                run_command("adb reboot")

                                print("完成！（步骤7/7）")
                                write_log(script_filename,script_PID,1,"步骤7/7已完成。")
                                write_log(script_filename,script_PID,1,"全部执行完成，将会在按任意键后返回菜单......")
                                pause("\n全部执行完成！（按任意键返回菜单）")
                                break

                        elif inputmsg == "3":
                            pause("还暂未开放......等到我真正会刷机之后再说吧（按任意键返回菜单）")
                            continue

                        else:
                            pause("你貌似输错了......按任意键返回菜单")
                            continue

                elif inputmsg == "5":
                    while True:
                        write_log(script_filename,script_PID,1,"进入了文件管理板块（5）。")
                        title("真的啥也不是啊的工具箱-文件管理")
                        cls()
                        load_functionmenu("文件管理","这个功能所有的功能都要解push锁，如果还没解的话去6-46看看吧","需要进行什么操作？",
                            {1:"导入图片/视频到相册里",
                            2:"导入文件到自定义目录",
                            3:"导出相册备份",
                            4:"导出整个内部存储根目录（不建议）",
                            5:"导出自定义目录"},
                            "注：一般来说，如果手表里有中文名的文件夹会导出失败")
                        write_log(script_filename,script_PID,1,"请求用户输入......")
                        inputmsg = input("你的选项：")
                        write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(inputmsg))

                        if inputmsg == "0":
                            write_log(script_filename,script_PID,1,"返回上一级......")
                            break

                        elif (inputmsg not in ["0","1","2","3","4","5"]) :
                                write_log(script_filename,script_PID,1,"输入错误......")
                                pause("你貌似输错了......按任意键返回菜单")
                                continue
                        
                        elif inputmsg == "1":
                            write_log(script_filename,script_PID,1,"进入了文件管理板块（5）中的导入图片或视频（1）。")
                            write_log(script_filename,script_PID,1,"询问导入类型......")
                            print("\n想要导入的是图片还是视频？")
                            print("1.图片")
                            print("2.视频")
                            inputmsg = input("你的选项：")

                            if inputmsg == "0":
                                continue


                            elif inputmsg == "1":
                                print("将会将导入相册的路径设置为/sdcard/DCIM/Camera。")
                                write_log(script_filename,script_PID,1,"需要导入的是图片。")
                                print("\n请输入要导入的图片的路径（每次只输入一个）")
                                write_log(script_filename,script_PID,1,"请求输入路径......")
                                inputmsg = input("路径：")
                                print("\n将[%s]导入到/sdcard/DCIM/Camera......"%(inputmsg))
                                write_log(script_filename,script_PID,1,"开始[%s]导入到/sdcard/DCIM/Camera......"%(inputmsg))
                                wait_for_device(True,False)
                                output = run_command("adb push %s /sdcard/DCIM/Camera"%(inputmsg))

                            elif inputmsg == "2":
                                print("将会将导入相册的路径设置为/sdcard/DCIM/Video。")
                                write_log(script_filename,script_PID,1,"需要导入的是视频。")
                                print("\n请输入要导入的视频的路径（每次只输入一个）")
                                write_log(script_filename,script_PID,1,"请求输入路径......")
                                inputmsg = input("路径：")
                                print("\n将[%s]导入到/sdcard/DCIM/Camera......"%(inputmsg))
                                write_log(script_filename,script_PID,1,"开始[%s]导入到/sdcard/DCIM/Video......"%(inputmsg))
                                wait_for_device(True,False)
                                output = run_command("adb push %s /sdcard/DCIM/Video"%(inputmsg))
                            
                            else:
                                pause("你貌似输错了......按任意键返回菜单")
                                continue

                            if "0 skipped" not in output:
                                write_log(script_filename,script_PID,2,"传输失败，检测错误......")
                                detect_adb_push_error(output)
                            else:
                                write_log(script_filename,script_PID,1,"导入完成！")
                                print("导入完成！")
                            pause(True)
                            continue

                        elif inputmsg == "2":
                            write_log(script_filename,script_PID,1,"进入了文件管理板块（5）中的自定义目录（2）。")
                            print("\n请输入需要导入的文件在电脑上的目录......")
                            write_log(script_filename,script_PID,1,"请求输入源文件路径......")
                            filepath_oncomputer = input("路径：")
                            print("\n请输入需要导入的文件在当前连接设备上的目录......")
                            write_log(script_filename,script_PID,1,"请求输入导入路径......")
                            filepath_ondevice = input("路径：")
                            write_log(script_filename,script_PID,1,"将会把电脑上的将[%s]导入到设备上的[%s]。"%\
                                (filepath_oncomputer,filepath_ondevice))
                            print("将会把电脑上的将[%s]导入到设备上的[%s]。"%(filepath_oncomputer,filepath_ondevice))
                            wait_for_device(True,False)
                            output = run_command("adb push %s %s"%(filepath_oncomputer,filepath_ondevice))
                            if "0 skipped" not in output:
                                write_log(script_filename,script_PID,2,"传输失败，检测错误......")
                                detect_adb_push_error(output)
                                pause(True)
                                continue
                            else:
                                write_log(script_filename,script_PID,1,"导入完成！")
                                print("导入完成！")
                                pause(True)
                                continue
            
                        
                        elif inputmsg == "3":
                            write_log(script_filename,script_PID,1,"进入了文件管理板块（5）中的导出相册（3）。")
                            write_log(script_filename,script_PID,1,"请求输入导出路径......")
                            print("\n请输入要导出相册的路径......")
                            inputmsg = input("路径：")
                            print("\n将/sdcard/DCIM导出到[%s]......"%(inputmsg))
                            write_log(script_filename,script_PID,1,"将/sdcard/DCIM导出到[%s]......"%(inputmsg))
                            wait_for_device(True,False)
                            output = run_command("adb pull /sdcard/DCIM %s"%(inputmsg))

                        elif inputmsg == "4":
                            write_log(script_filename,script_PID,1,"进入了文件管理板块（5）中的导出内部存储（4）。")
                            write_log(script_filename,script_PID,1,"请求输入导出路径......")
                            print("\n请输入要导出相册的路径......")
                            inputmsg = input("路径：")
                            write_log(script_filename,script_PID,1,"将/sdcard导出到[%s]......"%(inputmsg))
                            print("\n将/sdcard导出到[%s]......"%(inputmsg))
                            wait_for_device(True,False)
                            output = run_command("adb pull /sdcard %s"%(inputmsg))

                        elif inputmsg == "5":
                            write_log(script_filename,script_PID,1,"进入了文件管理板块（5）中的自定义导出（5）。")
                            print("\n请输入需要导出的文件在设备上的目录......")
                            write_log(script_filename,script_PID,1,"请求输入导出源文件路径......")
                            filepath_ondevice = input("路径：")
                            print("\n请输入需要导入的文件在电脑上的目录......")
                            write_log(script_filename,script_PID,1,"请求输入导出文件路径......")
                            filepath_oncomputer = input("路径：")
                            print("\n将会把设备上的[%s]导出到电脑上的[%s]。"%(filepath_ondevice,filepath_oncomputer))
                            write_log(script_filename,script_PID,1,"将会把设备上的[%s]导出到电脑上的[%s]。"%(filepath_ondevice,filepath_oncomputer))
                            wait_for_device(True,False)
                            output = run_command("adb pull %s %s"%(filepath_ondevice,filepath_oncomputer))
                            if "0 skipped" not in output:
                                write_log(script_filename,script_PID,2,"传输失败，检测错误......")
                                detect_adb_push_error(output)
                                pause(True)
                                continue
                            else:
                                write_log(script_filename,script_PID,1,"导出完成！")
                                print("导出完成！")
                                pause(True)
                                continue
                    
                        if "0 skipped" not in output:
                            write_log(script_filename,script_PID,2,"传输失败，检测错误......")
                            detect_adb_push_error(output)
                            pause(True)
                            continue
                        else:
                            write_log(script_filename,script_PID,1,"导出完成！")
                            print("导出完成！")
                            pause(True)
                            continue
                    pause

                elif inputmsg == "6":
                    chcp(65001)
                    while True:
                        cls()
                        title("真的啥也不是啊的工具箱-优化系统")
                        write_log(script_filename,script_PID,1,"进入了优化系统板块（6）。")
                        load_functionmenu("优化系统","就小棺材这破手表......难以评价","想要进行什么操作？",
                            {1:"更改屏幕分辨率/DPI（屏幕密度）",
                            2:"卸载系统更新",
                            3:"管理软件包",
                            4:"解开push锁",
                            5:"使用Scrcpy投屏（要解开push锁）",
                            6:"查看设备信息",
                            7:"控制设备",
                            8:"打开设备终端",
                            9:"自定义命令",
                            10:"打开小天才自检功能",
                            11:"备份或者恢复RSAKey",
                            12:"其他拓展功能"},
                            "注：输入0可以返回上一级")
                        write_log(script_filename,script_PID,0,"请求用户输入......")
                        inputmsg = input("你的选项：")
                        write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))
                        
                        if inputmsg == "0":
                            write_log(script_filename,script_PID,1,"返回上一级......")
                            break

                        elif inputmsg == "1":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的修改分辨率/DPI（1）。")
                            write_log(script_filename,script_PID,1,"请求用户选择修改分辨率或DPI......")
                            print("\n想要修改分辨率还是DPI？")
                            print("1.分辨率")
                            print("2.DPI")
                            write_log(script_filename,script_PID,1,"请求用户输入......")
                            inputmsg = input("你的选项：")
                            write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(inputmsg))

                            if inputmsg == "0":
                                continue

                            elif inputmsg == "1":
                                print("\n当前连接的设备的分辨率：")
                                write_log(script_filename,script_PID,1,"检测当前的分辨率......")
                                output = run_command("adb shell wm size",showoutput=False)
                                if "Physical size: " in output:
                                    write_log(script_filename,script_PID,1,"分析中......")
                                    device_physical_size = str(output.split("Physical size: ")[1]).split("\n")[0]
                                    if len(device_physical_size.split("x")) != 2:
                                        print("\n原分辨率： \t%s"%device_physical_size)
                                        write_log(script_filename,script_PID,1,"原分辨率： \t%s"%device_physical_size)
                                    else:
                                        print("\n原分辨率： \t宽%s像素，高%s像素"%(device_physical_size.split("x")[0],
                                            device_physical_size.split("x")[1]))
                                        write_log(script_filename,script_PID,1,"原分辨率： \t宽%s像素，高%s像素"%(device_physical_size.split("x")[0],
                                            device_physical_size.split("x")[1]))
                                    if "Override size: " in output:
                                        write_log(script_filename,script_PID,0,"分辨率被修改过，将会尝试分析修改后的分辨率......")
                                        device_override_size = str(output.split("Override size: ")[1]).split("\n")[0]
                                        if len(device_override_size.split("x")) != 2:
                                            print("当前分辨率： \t%s"%device_physical_size)
                                            write_log(script_filename,script_PID,1,"当前分辨率： \t%s"%device_physical_size)
                                        else:
                                            print("当前分辨率： \t宽%s像素，高%s像素"%(device_override_size.split("x")[0],
                                                device_override_size.split("x")[1]))
                                            write_log(script_filename,script_PID,1,"当前分辨率： \t宽%s像素，高%s像素"%(device_override_size.split("x")[0],
                                                device_override_size.split("x")[1]))
                                else:
                                    print("（获取失败）")
                                    write_log(script_filename,script_PID,2,"分辨率获取失败......")
                                print("\n那么，现在你想要将它修改为什么呢？")
                                print("注:小天才高版本屏幕的宽比高=8:9")
                                print("（两项都留空将会恢复默认）")
                                device_adjusting_width = device_adjusting_height = "null"
                                write_log(script_filename,script_PID,1,"请求用户输入宽度......")
                                while True:
                                    device_adjusting_width = input("\n宽度：")
                                    write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(device_adjusting_width))
                                    if not device_adjusting_width.isdigit() and device_adjusting_width != "":
                                        print("你输入的文本不正确......将会重新输入")
                                        write_log(script_filename,script_PID,2,"输入错误，将会重新输入......")
                                        continue
                                    else:
                                        break

                                if device_adjusting_width == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    continue
                                write_log(script_filename,script_PID,1,"请求用户输入高度......")
                                while True:
                                    device_adjusting_height = input("\n高度：")
                                    write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(device_adjusting_height))
                                    if not device_adjusting_height.isdigit() and device_adjusting_height != "":
                                        print("你输入的文本不正确......将会重新输入")
                                        write_log(script_filename,script_PID,2,"输入错误，将会重新输入......")
                                        continue
                                    else:
                                        break
                                    
                                if device_adjusting_height == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    continue
                                
                                if device_adjusting_height == device_adjusting_width == "":
                                    write_log(script_filename,script_PID,1,"将分辨率恢复为默认......")
                                    print("\n将会把分辨率恢复为默认。")
                                    wait_for_device(True,False)
                                    output = run_command("adb shell wm size reset")
                                    if output != "":
                                        write_log(script_filename,script_PID,1,"疑似出错了......?")
                                        print("貌似出错了......")
                                    else:
                                        print("完成！")

                                else:
                                    print("\n将会把分辨率修改为%sx%s。"%(device_adjusting_width,device_adjusting_height))
                                    write_log(script_filename,script_PID,1,"将分辨率更改为%sx%s......"%(device_adjusting_width,device_adjusting_height))
                                    wait_for_device(True,False)
                                    output = run_command("adb shell wm size %sx%s"%(device_adjusting_width,device_adjusting_height))
                                    if output != "":
                                        write_log(script_filename,script_PID,1,"疑似出错了......?")
                                        print("貌似出错了......")
                                    else:
                                        print("完成！")

                                pause()
                                continue

                            elif inputmsg == "2":
                                print("\n当前连接的设备的DPI：")
                                write_log(script_filename,script_PID,1,"获取设备DPI......")
                                output = run_command("adb shell wm density",showoutput=False)
                                if "Physical density: " in output:
                                    write_log(script_filename,script_PID,1,"分析中......")
                                    device_physical_density = str(output.split("Physical density: ")[1]).split("\n")[0]
                                    print("原DPI： \t%s"%device_physical_density)
                                    write_log(script_filename,script_PID,1,"原DPI： \t%s"%device_physical_density)
                                    if "Override density: " in output:
                                        write_log(script_filename,script_PID,1,"DPI被修改过，尝试分析当前DPI......")
                                        device_override_density = str(output.split("Override density: ")[1]).split("\n")[0]
                                        print("当前DPI： \t%s"%device_override_density)
                                        write_log(script_filename,script_PID,1,"当前DPI： \t%s"%device_override_density)
                                else:
                                    write_log(script_filename,script_PID,2,"获取失败......")
                                    print("（获取失败）")
                                print("\n那么，现在你想要将它修改为什么呢？")
                                print("注:数字越小手表上的界面越小，而且数字必须大于等于72")
                                print("如默认为320，设置为160会使界面缩小为原来的160/320=0.5倍")
                                print("这个和把分辨率修改为原来的2倍从大体上来说是一样的")
                                print("高版本桌面修改DPI会反复重启，建议修改分辨率")
                                print("留空将会恢复默认")
                                write_log(script_filename,script_PID,1,"请求用户输入......")
                                device_adjusting_density = "null"
                                while True:
                                    device_adjusting_density = input("\nDPI：")
                                    write_log(script_filename,script_PID,1,"用户输入了[%s]。"%(device_adjusting_density))
                                    if not device_adjusting_density.isdigit() and device_adjusting_density != "":
                                        write_log(script_filename,script_PID,2,"输入错误，将会重新输入......")
                                        print("你输入的文本不正确......将会重新输入")
                                        continue
                                    else:
                                        break

                                if device_adjusting_density == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    continue

                                if device_adjusting_density == "":
                                    print("\n将会把DPI恢复为默认。")
                                    wait_for_device(True,False)
                                    output = run_command("adb shell wm density reset")
                                    if output != "":
                                        write_log(script_filename,script_PID,1,"疑似出错了......?")
                                        print("貌似出错了......")
                                    else:
                                        write_log(script_filename,script_PID,1,"修改成功！")
                                        print("完成！")
                                else:
                                    print("\n将会把DPI更改为%s。"%(device_adjusting_density))
                                    wait_for_device(True,False)
                                    output = run_command("adb shell wm density %s"%device_adjusting_density)
                                    if output != "":
                                        write_log(script_filename,script_PID,1,"疑似出错了......?")
                                        print("貌似出错了......")
                                    else:
                                        print("完成！")
                                pause()
                                continue

                            else:
                                pause("你貌似输错了......按任意键返回菜单")

                        elif inputmsg == "2":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的卸载系统更新（2）。")
                            print("\n这个功能将会卸载负责系统更新的应用。")
                            print("确定吗？（输入yes确定，其他取消）")
                            write_log(script_filename,script_PID,1,"询问用户是否继续......")
                            choosenum = choose(["yes","no"])
                            if choosenum == 1:
                                write_log(script_filename,script_PID,1,"将会在按任意键后继续......")
                                pause("按任意键继续卸载......")
                                write_log(script_filename,script_PID,1,"开始卸载......")
                                print("等待设备连接......")
                                wait_for_device()
                                output = run_command("adb shell pm uninstall --user 0 com.xtc.systemupdate_i11")
                                if "Success" not in output:
                                    print("卸载失败了......")
                                    write_log(script_filename,script_PID,1,"卸载失败了......")
                                    if "installed for" in output:
                                        write_log(script_filename,script_PID,1,"应该是已经卸载过了")
                                        print("已经卸载过了，不用再卸载了")
                                else:
                                    write_log(script_filename,script_PID,1,"完成！")
                                    print("完成！")
                                pause()
                                continue

                        elif inputmsg == "3":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的管理软件包（3）。")
                            while True:
                                load_functionmenu("管理软件包","这里可以管理几乎所有的软件（但是看着头疼）","想进行什么操作？",
                                                {1:"所有软件",
                                                2:"所有第三方软件",
                                                3:"所有系统软件",
                                                4:"按照软件包名搜索"})
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)

                                if inputmsg == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    break

                                elif inputmsg not in ("0","1","2","3","4"):
                                    write_log(script_filename,script_PID,1,"输入错误......")
                                    pause("你貌似输错了......按任意键返回菜单")
                                    continue

                                elif inputmsg == "1":
                                    write_log(script_filename,script_PID,1,"获取所有软件列表......")
                                    print("\n等待设备连接......")
                                    wait_for_device(False,False)
                                    print("获取设备软件包列表......")
                                    package_search_range_desc = "任何软件"
                                    output = run_command("adb shell pm list packages",showoutput=False)
                                    device_package_num = 0
                                    device_packages = {}
                                    for package in str(output).splitlines():
                                        device_package_num += 1
                                        device_packages[str(device_package_num)] = str(package)[8:]

                                elif inputmsg == "2":
                                    write_log(script_filename,script_PID,1,"获取所有第三方软件列表......")
                                    print("\n等待设备连接......")
                                    wait_for_device(False,False)
                                    print("获取第三方软件包列表......")
                                    package_search_range_desc = "第三方软件"
                                    output = run_command("adb shell pm list packages -3",showoutput=False)
                                    device_package_num = 0
                                    device_packages = {}
                                    for package in str(output).splitlines():
                                        device_package_num += 1
                                        device_packages[str(device_package_num)] = str(package)[8:]

                                elif inputmsg == "3":
                                    write_log(script_filename,script_PID,1,"获取所有系统软件列表......")
                                    print("\n等待设备连接......")
                                    wait_for_device(False,False)
                                    print("获取系统软件包列表......")
                                    package_search_range_desc = "系统软件"
                                    output = run_command("adb shell pm list packages -s",showoutput=False)
                                    device_package_num = 0
                                    device_packages = {}
                                    for package in str(output).splitlines():
                                        device_package_num += 1
                                        device_packages[str(device_package_num)] = str(package)[8:]

                                elif inputmsg == "4":
                                    write_log(script_filename,script_PID,1,"请求输入自定义字符串......")
                                    print("\n请输入需要过滤的字符串......")
                                    inputmsg = input("你的选项：")
                                    print("\n等待设备连接......")
                                    wait_for_device(False,False)
                                    print("获取软件包列表......")
                                    write_log(script_filename,script_PID,1,"获取包含字符串[%s]的软件列表......")
                                    package_search_range_desc = "包含字符串[%s]的软件"%inputmsg
                                    output = run_command("adb shell pm list packages",showoutput=False)
                                    device_package_num = 0
                                    device_packages = {}
                                    for package in str(output).splitlines():
                                        device_package_num += 1
                                        if inputmsg in package:
                                            device_packages[str(device_package_num)] = str(package)[8:]
                                
                                write_log(script_filename,script_PID,1,"获取到的列表：%s"%str(device_packages))
                                while True:
                                    if device_packages == {}:
                                        load_functionmenu("管理所有软件包","当前搜索范围：%s"%package_search_range_desc,"检测到的所有软件包：\n",{},
                                        "没有搜索到%s或它们者已经被卸载了......"%package_search_range_desc)
                                        write_log(script_filename,script_PID,1,"寻找到的软件列表为空......将会返回上级")
                                        pause()
                                        break
                                    write_log(script_filename,script_PID,0,"加载菜单......")
                                    load_functionmenu("管理所有软件包","当前搜索范围：%s"%package_search_range_desc,"检测到的所有软件包：",device_packages,
                                        "要对哪一个进行操作？\n注：输入0可返回上一级")
                                    write_log(script_filename,script_PID,0,"请求用户输入......")
                                    inputmsg = input("你的选项：")
                                    write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)

                                    if inputmsg == "0":
                                        write_log(script_filename,script_PID,1,"返回上一级......")
                                        break
                                
                                    elif inputmsg not in device_packages.keys():
                                        write_log(script_filename,script_PID,1,"未找到代号为[%s]的软件包......"%inputmsg)
                                        pause("没有找到代号为[%s]的软件包......（按任意键返回菜单）"%inputmsg)
                                        continue

                                        
                                    else:
                                        selected_package_name = device_packages[inputmsg]
                                        selected_package_num = inputmsg
                                        write_log(script_filename,script_PID,1,"选中软件包：[%s:%s]"%(selected_package_num,selected_package_name))
                                        app_labels = {}
                                        if exist("%s\\app_labels.txt"%data_path):
                                            app_labels = read_variable_file("%s\\app_labels.txt"%data_path,False,"读取中",writeinlog=False)
                                        while True:
                                            if selected_package_name not in app_labels.keys():
                                                selected_app_label = "未读取，需解析（使用功能3）"
                                            else:
                                                selected_app_label = app_labels[selected_package_name]
                                            load_functionmenu("管理应用","""当前选中的软件包：[%s]（代号%s）\n软件名称：%s"""%(selected_package_name,selected_package_num,selected_app_label),
                                                    "要进行什么操作吗？",
                                                {1:"获取关于它的信息",
                                                2:"将它的安装包提取出来",
                                                3:"将安装包提取出来并解析（不会保存安装包）",
                                                4:"启用这个应用",
                                                5:"禁用这个应用（藏起来但不卸载，但也打不开）",
                                                6:"清除这个软件的所有数据",
                                                7:"卸载它（不建议卸载系统应用）"})
                                            write_log(script_filename,script_PID,0,"请求用户输入......")
                                            inputmsg = input("你的选项：")
                                            write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)

                                            if inputmsg == "0":
                                                write_log(script_filename,script_PID,1,"返回上一级......")
                                                break

                                            elif inputmsg == "1":
                                                write_log(script_filename,script_PID,1,"获取软件在dumpsys中的信息......")
                                                print("\n等待设备连接......")
                                                wait_for_device(False,False)
                                                print("获取软件信息......")
                                                write_log(script_filename,script_PID,1,"开始获取......")
                                                output = run_command("adb shell dumpsys package %s"%selected_package_name)
                                                if not exist("saves\\package_info\\dumpsys"):
                                                    os.mkdir("saves\\package_info\\dumpsys")
                                                    write_textfile("saves\\package_info\\dumpsys\\fixed",
                                                        "由于未知原因修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                                                save_file_name = "saves\\package_info\\dumpsys\\package_info_%s_%s.txt"%\
                                                    (selected_package_name,get_saving_name())
                                                write_textfile(save_file_name,output)
                                                write_log(script_filename,script_PID,1,"完成，已经显示在屏幕上并保存在了%s。"%save_file_name)
                                                print("（保存在%s）"%save_file_name)
                                                pause("以后会提供翻译的，因为我实在懒得写一大堆权限的中文说明（也是以后了，按任意键返回菜单）")
                                                continue

                                            elif inputmsg == "2":
                                                write_log(script_filename,script_PID,1,"提取软件的安装包......")
                                                print("\n请确定你已经解开了push锁！")
                                                print("等待设备连接......")
                                                wait_for_device(False,False)
                                                write_log(script_filename,script_PID,1,"获取安装包目录......")
                                                print("获取软件安装包在系统中的目录......")
                                                package_path_in_device = run_command("adb shell pm path %s"%selected_package_name,showoutput=False)
                                                package_path_in_device = package_path_in_device[8:]
                                                write_log(script_filename,script_PID,1,"安装包目录为[%s]。"%package_path_in_device)
                                                print("软件包在设备中的路径：%s"%package_path_in_device)
                                                print("要把它提取到什么地方？")
                                                write_log(script_filename,script_PID,1,"请求输入路径......")
                                                save_file_path = "saves\\extracted_packages\\%s\\%s"%\
                                                    (selected_package_name,get_saving_name())
                                                print("（如果留空则提取到默认目录[%s]内）"%save_file_path)
                                                inputmsg = input("你的选项：")
                                                if inputmsg == "":
                                                    print("将会把文件保存到[%s]......"%save_file_path)
                                                    if not exist(save_file_path):os.system("md %s"%save_file_path)
                                                else:
                                                    save_file_path = inputmsg
                                                    print("将会把文件保存到[%s]......"%save_file_path)
                                                    if not exist(str(save_file_path).capitalize()) and ":\\" in save_file_path: # 是绝对路径，有盘符
                                                        pass
                                                write_log(script_filename,script_PID,1,"将会保存在[%s]。"%(save_file_path))
                                                output = run_command("adb pull %s %s"%(package_path_in_device,save_file_path))
                                                if "0 skipped" not in output:
                                                    write_log(script_filename,script_PID,2,"安装包提取失败......")
                                                    pause("提取失败......可能是因没有解开push锁或者别的问题（按任意键继续）")
                                                else:
                                                    write_log(script_filename,script_PID,1,"提取成功！")
                                                    pause("提取成功！（按任意键继续）")
                                                continue

                                            elif inputmsg == "3":
                                                write_log(script_filename,script_PID,1,"临时提取安装包并分析......")
                                                print("\n请确定你已经解开了push锁！")
                                                print("等待设备连接......")
                                                wait_for_device(False,False)
                                                write_log(script_filename,script_PID,1,"获取安装包目录......")
                                                print("获取软件安装包在系统中的目录......")
                                                package_path_in_device = run_command("adb shell pm path %s"%selected_package_name,showoutput=False)
                                                package_path_in_device = package_path_in_device[8:]
                                                write_log(script_filename,script_PID,1,"安装包目录为[%s]。"%package_path_in_device)
                                                print("软件包在设备中的路径：%s"%package_path_in_device)
                                                write_log(script_filename,script_PID,1,"将会保存到缓存目录......")
                                                print("把文件保存到缓存目录......")
                                                os.system("del cache\\*.apk >nul 2>&1")
                                                output = run_command("adb pull %s %s"%(package_path_in_device,"cache\\"))
                                                if "0 skipped" not in output:
                                                    write_log(script_filename,script_PID,2,"在尝试分析安装包时提取文件失败......")
                                                    print("出错了......按任意键返回菜单")
                                                    continue
                                                write_log(script_filename,script_PID,0,"重命名......")
                                                os.system("ren cache\\*.apk test.apk")
                                                print("完成！")
                                                save_file_path = "saves\\package_info\\aapt\\%s\\%s"%(selected_package_name,get_saving_name())
                                                write_log(script_filename,script_PID,1,"开始分析......")
                                                if not exist("saves\\package_info\\aapt"):
                                                    md("saves\\package_info\\aapt")
                                                    write_textfile("saves\\package_info\\aapt\\fixed",
                                                        "由于未知原因修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                                                md(save_file_path)
                                                print("\n软件的信息如下：")
                                                print("-------------------------------------------------------\n基本信息：")
                                                write_log(script_filename,script_PID,1,"分析badging......")
                                                output = run_command("aapt dump badging cache\\test.apk",writeinlog=False)
                                                write_textfile("%s\\badging.txt"%save_file_path,output,"UTF-8")
                                                if "application-label-zh-CN" in output:
                                                    selected_app_label = str(output[str(output).find("application-label-zh-CN"):]).splitlines()[0].split(":'")[1][0:-1]
                                                elif "application-label" not in output:
                                                    selected_app_label = "未知"
                                                else:
                                                    selected_app_label = str(output[str(output).find("application-label"):]).splitlines()[0].split(":'")[1][0:-1]
                                                pause()
                                                print("-------------------------------------------------------\n权限：")
                                                write_log(script_filename,script_PID,1,"分析permissions......")
                                                output = run_command("aapt dump permissions cache\\test.apk",writeinlog=False)
                                                write_textfile("%s\\permissions.txt"%save_file_path,output,"UTF-8")
                                                pause()
                                                print("-------------------------------------------------------\n文本配置：")
                                                write_log(script_filename,script_PID,1,"分析configurations......")
                                                output = run_command("aapt dump configurations cache\\test.apk",writeinlog=False)
                                                write_textfile("%s\\configurations.txt"%save_file_path,output,"UTF-8")
                                                pause()
                                                print("-------------------------------------------------------\n资源信息（估计有很多）：")
                                                write_log(script_filename,script_PID,1,"分析resources......")
                                                output = run_command("aapt dump resources cache\\test.apk",writeinlog=False)
                                                write_textfile("%s\\resources.txt"%save_file_path,output,"UTF-8")
                                                pause()
                                                print("-------------------------------------------------------\n字符常量池（估计也挺多）：")
                                                write_log(script_filename,script_PID,1,"分析strings......")
                                                output = run_command("aapt dump strings cache\\test.apk",writeinlog=False,encodingtype="UTF-8")
                                                write_textfile("%s\\strings.txt"%save_file_path,output,"UTF-8")
                                                write_log(script_filename,script_PID,0,"移除临时文件......")
                                                os.remove("cache\\test.apk")
                                                update_options(app_labels,"add",selected_package_name,selected_app_label,"%s\\app_labels.txt"%data_path,
                                                    "//用来记录解析过的软件名的，不要删了")
                                                write_log(script_filename,script_PID,1,"完成，保存在了[%s]。"%save_file_path)
                                                print("-------------------------------------------------------\n都已经保存在[%s]中了，可以去看看。"%\
                                                    (save_file_path))
                                                pause()
                                                continue

                                            elif inputmsg == "4":
                                                print("\n等待设备连接......")
                                                wait_for_device(False,False)
                                                print("启用中......")
                                                write_log(script_filename,script_PID,1,"启用应用......")
                                                output = run_command("adb shell pm enable %s"%selected_package_name)
                                                if "new state: enabled" not in output:
                                                    write_log(script_filename,script_PID,2,"启用应用可能失败了......")
                                                    print("可能出错了......")
                                                else:
                                                    write_log(script_filename,script_PID,1,"完成！")
                                                    print("完成！")
                                                pause()
                                                continue

                                            elif inputmsg == "5":
                                                print("\n等待设备连接......")
                                                wait_for_device(False,False)
                                                print("禁用中......")
                                                write_log(script_filename,script_PID,1,"禁用应用......")
                                                output = run_command("adb shell pm disable-user --user 0 %s"%selected_package_name)
                                                if "new state: disabled-user" not in output:
                                                    write_log(script_filename,script_PID,2,"禁用应用可能失败了......")
                                                    print("可能出错了......")
                                                else:
                                                    write_log(script_filename,script_PID,1,"完成！")
                                                    print("完成！")
                                                pause()
                                                continue

                                            elif inputmsg == "6":
                                                write_log(script_filename,script_PID,1,"询问是否继续清理应用数据......")
                                                print("""\n----------------------------警告------------------------------
    接下来的操作将会清除该应用的所有数据。
    要继续吗？（输入yes直接继续，其他取消）""")
                                                choosenum = choose()
                                                if choosenum == 1:
                                                    print("\n等待设备连接......")
                                                    wait_for_device(False,False)
                                                    write_log(script_filename,script_PID,1,"清理应用数据......")
                                                    print("清除数据中......")
                                                    output = run_command("adb shell pm clear %s"%selected_package_name)
                                                    if "Success" not in output:
                                                        write_log(script_filename,script_PID,2,"清理应用数据可能失败了......")
                                                        print("可能出错了......")
                                                    else:
                                                        write_log(script_filename,script_PID,1,"完成！")
                                                        print("完成！")
                                                    pause()
                                                else:
                                                    write_log(script_filename,script_PID,1,"取消......")
                                                    pause("已取消......（按任意键继续）")
                                                    continue

                                            elif inputmsg == "7":
                                                write_log(script_filename,script_PID,1,"询问是否继续卸载应用......")
                                                print("""\n----------------------------警告------------------------------
    接下来的操作将会卸载该应用。
    要继续或者备份一下安装包吗？
    （输入yes直接继续，backup备份后继续，其他取消）""")
                                                choosenum = choose(["yes","backup","no"])

                                                if choosenum == 1:
                                                    write_log(script_filename,script_PID,1,"将不做其他操作，按任意键后卸载......")
                                                    pause("按任意键继续卸载......")
                                                    print("等待设备连接......")
                                                    wait_for_device(False,False)
                                                    print("卸载中......")
                                                    output = run_command("adb shell pm uninstall --user 0 %s"%selected_package_name)
                                                    if "Success" not in output:
                                                        write_log(script_filename,script_PID,2,"卸载应用失败......")
                                                        print("可能出错了......")
                                                    else:
                                                        write_log(script_filename,script_PID,1,"完成！")
                                                        print("完成！")
                                                    pause()
                                                    write_log(script_filename,script_PID,1,"在列表中移除代号为%s的软件......"%selected_package_num)
                                                    device_packages.pop(selected_package_num)
                                                    break

                                                elif choosenum == 2:
                                                    write_log(script_filename,script_PID,1,"将在备份后卸载......")
                                                    print("\n请确定你已经解开了push锁！")
                                                    print("等待设备连接......")
                                                    wait_for_device(False,False)
                                                    write_log(script_filename,script_PID,1,"获取安装包目录......")
                                                    print("获取软件安装包在系统中的目录......")
                                                    package_path_in_device = run_command("adb shell pm path %s"%selected_package_name,showoutput=False)
                                                    package_path_in_device = package_path_in_device[8:]
                                                    write_log(script_filename,script_PID,1,"安装包目录为[%s]。"%package_path_in_device)
                                                    print("软件包在设备中的路径：%s"%package_path_in_device)
                                                    print("把文件保存到备份目录......")
                                                    save_file_path = "backups\\packages\\%s-%s"%(selected_package_name,get_saving_name())
                                                    write_log(script_filename,script_PID,1,"把文件保存到备份目录：%s......"%save_file_path)
                                                    if not exist(save_file_path):os.system("md %s"%save_file_path)
                                                    output = run_command("adb pull %s %s"%(package_path_in_device,save_file_path))
                                                    if "0 skipped" not in output:
                                                        write_log(script_filename,script_PID,2,"在卸载应用前备份时出错......")
                                                        print("出错了......按任意键返回菜单")
                                                        continue
                                                    write_log(script_filename,script_PID,1,"完成，按任意键后将会卸载......")
                                                    print("完成！")
                                                    print("把备份文件保存到了[%s]。"%save_file_path)
                                                    write_log(script_filename,script_PID,2,"把备份文件保存到了[%s]，请检查备份是否成功！"%save_file_path)
                                                    pause("备份命令执行完成，请检查备份是否成功后再继续执行！！（按任意键继续卸载）")
                                                    print("\n卸载中......")
                                                    output = run_command("adb shell pm uninstall --user 0 %s"%selected_package_name)
                                                    if "Success" not in output:
                                                        write_log(script_filename,script_PID,2,"卸载应用失败......")
                                                        print("可能出错了......")
                                                    else:
                                                        write_log(script_filename,script_PID,1,"完成！")
                                                        print("完成！")
                                                    pause()
                                                    write_log(script_filename,script_PID,1,"在列表中移除代号为%s的软件......"%selected_package_num)
                                                    device_packages.pop(selected_package_num)
                                                    break

                                                else:
                                                    pause("已取消......（按任意键继续）")
                                                    continue

                                            else:
                                                pause("你貌似输错了......按任意键返回菜单")
                                                continue
                                    


                                continue

                        elif inputmsg == "4":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的解开push锁（4）。")
                            wait_for_device()
                            write_log(script_filename,script_PID,1,"启动Activity......")
                            output = run_command("adb shell am start com.qualcomm.qti.qmmi/.framework.MainActivity")
                            print("启动完成！\n")
                            pause("""接下来将会有用手操作手表的要求
    刚刚已经打开了一个界面，请检查手表上有没有出现一个灰色的界面
    如果有，按任意键继续，并按接下来的步骤操作""")
                            pause("""按下右下角的重启按钮，往下划屏幕找到重启到QMMI （不要点别的，别问我怎么知道的）
    勾选后再往下翻，按确定；手表会重启一次回到这个页面；
    同样按右下角的重启按钮，往下划屏幕找到重启至正常模式，勾选后再往下翻，按确定；
    (按任意键继续)
    """)        
                            pause("完成！（按任意键返回菜单）")
                            continue

                        elif inputmsg == "5":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的Scrcpy投屏（5）。")
                            print("\n请确定你已经解开了push锁！")
                            wait_for_device()
                            if not exist("scrcpy.exe"):
                                write_log(script_filename,script_PID,3,"scrcpy.exe不见了，将无法使用投屏功能......")
                                pause("scrcpy.exe不见了......（按任意键返回菜单）")
                                continue
                            write_log(script_filename,script_PID,1,"开始投屏......")
                            print("--------------------输出--------------------")
                            output = run_sync_command("scrcpy")
                            print("--------------------------------------------")
                            write_log(script_filename,script_PID,1,"已退出，返回值为%s"%(subp.getoutput("echo %errorlevel%").splitlines()[0]))
                            write_log(script_filename,script_PID,"输出","输出：")
                            for line in output.splitlines():
                                write_log(script_filename,script_PID,"输出",f"\t{line}")
                            print("(返回值：%s）"%subp.getoutput("echo %errorlevel%").splitlines()[0])
                            if subp.getoutput("echo %errorlevel%").splitlines()[0] == "0":
                                print("完成！")
                                write_log(script_filename,script_PID,1,"完成！")
                            else:
                                write_log(script_filename,script_PID,2,"scrcpy投屏退出返回值异常：%s"%subp.getoutput("echo %errorlevel%").splitlines()[0])
                                print("返回值不为0，可能出现了一些小问题（比如手表没连上或者断连了）")
                            pause()
                            continue

                        elif inputmsg == "6":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的查看设备信息（6）。")
                            wait_for_device(showerrormode=False)
                            write_log(script_filename,script_PID,1,"获取设备基本信息......")
                            device_model = getprop("ro.product.model")
                            device_system_version = getprop("ro.product.current.softversion")
                            print("当前连接的设备：%s-%s"%(device_model,device_system_version))
                            print("这个输出会有点长，建议慢慢看")
                            pause()
                            print("--------------------------------------------")
                            write_log(script_filename,script_PID,1,"获取设备的build.prop......")
                            print("build.prop:")
                            output = run_command("adb shell getprop",writeinlog=False)
                            if not exist("saves\\prop_config"):
                                os.mkdir("saves\\prop_config")
                                write_textfile("saves\\prop_config\\fixed",
                                    "由于未知原因修复过一次，时间：%s(%s)"%(time.time(),get_time()))
                            save_file_name = "saves\\prop_config\\config_%s-%s_%s.txt"%\
                                (device_model,device_system_version,get_saving_name())
                            write_textfile(save_file_name,output,"UTF-8")
                            write_log(script_filename,script_PID,1,"已经保存到了[%s]......"%save_file_name)
                            print("已经把输出保存到了[%s]。"%save_file_name)
                            print("--------------------------------------------")
                            write_log(script_filename,script_PID,1,"获取设备网络信息......")
                            print("网络信息：")
                            output = run_command("adb shell ifconfig")
                            print("--------------------------------------------")
                            write_log(script_filename,script_PID,1,"完成！")
                            pause("完成！（按任意键返回菜单）")

                        elif inputmsg == "7":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的操作设备（7）。")
                            print("\n想干些什么？\n1.重启至其他模式\n2.对设备进行操作")
                            write_log(script_filename,script_PID,0,"请求用户输入......")
                            inputmsg = input("你的选项：")
                            write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)
                            if inputmsg == "0":
                                write_log(script_filename,script_PID,1,"返回上级......")
                                break

                            elif inputmsg == "1":
                                write_log(script_filename,script_PID,1,"用户选择了重启到其他模式（1）。")
                                print("""------------------------------------
    想重启到什么模式？
    1.正常模式
    2.Fastboot模式（bootloader）
    3.Recovery模式
    4.edl模式（9008）
    注：输入0可以返回上一级""")
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)

                                if inputmsg == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    break
                                
                                elif inputmsg not in ("0","1","2","3","4"):
                                    write_log(script_filename,script_PID,1,"输入错误......")
                                    pause("你貌似输错了......按任意键返回菜单")
                                    continue

                                else:
                                    write_log(script_filename,script_PID,1,"等待设备连接......")
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    print("下达重启命令中......")

                                    if inputmsg == "1":
                                        write_log(script_filename,script_PID,1,"下达重启到正常模式的命令......")
                                        run_command("adb reboot")

                                    elif inputmsg == "2":
                                        write_log(script_filename,script_PID,1,"下达重启到fastboot模式的命令......")
                                        run_command("adb reboot bootloader")

                                    elif inputmsg == "3":
                                        write_log(script_filename,script_PID,1,"下达重启到recovery模式的命令......")
                                        run_command("adb reboot recovery")

                                    elif inputmsg == "4":
                                        write_log(script_filename,script_PID,1,"下达重启到edl模式的命令......")
                                        run_command("adb reboot edl")
                                    write_log(script_filename,script_PID,1,"执行完成！")
                                    print("完成！")
                                    pause()
                                    continue


                            elif inputmsg == "2":
                                write_log(script_filename,script_PID,1,"用户选择了进行实际操作（2）。")
                                print("""\n------------------------------------
    想进行什么操作？
    1.按下电源键
    2.按下返回键
    3.按下回车键
    4.按下删除键
    5.按下音量加键
    6.按下音量减键
    7.输入自定义文本
    8.点击指定坐标
    9.自定义划动屏幕
    注：输入0可以返回上一级""")
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)

                                if inputmsg == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    break
                                
                                elif inputmsg not in ("1","2","3","4","5","6","7","8","9"):
                                    write_log(script_filename,script_PID,1,"输入错误......")
                                    pause("你貌似输错了......按任意键返回菜单")
                                    continue

                                elif inputmsg == "1":
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    write_log(script_filename,script_PID,1,"向设备发送按键信息26.....")
                                    print("向设备发送按键信息，按键代号为26......")
                                    run_command("adb shell input keyevent 26")

                                elif inputmsg == "2":
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    print("向设备发送按键信息，按键代号为4......")
                                    write_log(script_filename,script_PID,1,"向设备发送按键信息4.....")
                                    run_command("adb shell input keyevent 4")

                                elif inputmsg == "3":
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    print("向设备发送按键信息，按键代号为66......")
                                    write_log(script_filename,script_PID,1,"向设备发送按键信息66.....")
                                    run_command("adb shell input keyevent 66")

                                elif inputmsg == "4":
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    print("向设备发送按键信息，按键代号为67......")
                                    write_log(script_filename,script_PID,1,"向设备发送按键信息67.....")
                                    run_command("adb shell input keyevent 67")

                                elif inputmsg == "5":
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    print("向设备发送按键信息，按键代号为24......")
                                    write_log(script_filename,script_PID,1,"向设备发送按键信息24.....")
                                    run_command("adb shell input keyevent 24")

                                elif inputmsg == "6":
                                    print("等待设备连接......")
                                    wait_for_device(False,False)
                                    print("向设备发送按键信息，按键代号为25......")
                                    write_log(script_filename,script_PID,1,"向设备发送按键信息26.....")
                                    run_command("adb shell input keyevent 25")

                                elif inputmsg == "7":
                                    write_log(script_filename,script_PID,1,"进入了输入自定义文本（7）。")
                                    while True:
                                        load_functionmenu("自定义输入","这个脚本将会循环执行，输入以下文本即可退出（方括号不要输进去）\n[mcctlmkmcctlmck]",
                                            "应该不会有人输入这么奇怪的东西的，所以就定为退出的文本了",{},"请在底下的对话框输入需要代替输入的内容")
                                        inputmsg = input("文本：")
                                        if inputmsg == "mcctlmkmcctlmck":
                                            break
                                        elif inputmsg == "":
                                            pause("输入为空......（按任意键继续）")
                                            continue
                                        print("等待设备连接......")
                                        write_log(script_filename,script_PID,1,"代替输入文本：[%s]"%inputmsg)
                                        wait_for_device(False,False)
                                        print("代替输入中......")
                                        output = run_command("adb shell input text %s"%inputmsg)
                                        if output != "":
                                            print("好像出错了......")
                                        else:
                                            print("完成！")
                                        pause()
                                        continue

                                elif inputmsg == "8":
                                    write_log(script_filename,script_PID,1,"用户选择了点击屏幕（8）。")
                                    print("\n请输入点击点在屏幕上的坐标（左上角为原点）")
                                    input_tap_posx = input("X坐标：")
                                    if not str(input_tap_posx).isdigit():
                                        pause("输入的不是一个数字......（按任意键返回菜单）")
                                        continue
                                    input_tap_posy = input("Y坐标：")
                                    if not str(input_tap_posy).isdigit():
                                        pause("输入的不是一个数字......（按任意键返回菜单）")
                                        continue
                                    print("等待设备连接......")
                                    write_log(script_filename,script_PID,1,"发送点击屏幕上(%s,%s)的请求......"%(input_tap_posx,input_tap_posy))
                                    wait_for_device(False,False)
                                    print("发送点击屏幕上(%s,%s)的请求......"%(input_tap_posx,input_tap_posy))
                                    output = run_command("adb shell input tap %s %s"%(input_tap_posx,input_tap_posy))
                                    if output != "":
                                            print("好像出错了......")
                                    else:
                                        print("完成！")
                                    pause()
                                    continue

                                elif inputmsg == "9":
                                    write_log(script_filename,script_PID,1,"用户选择了划动屏幕（9）。")
                                    write_log(script_filename,script_PID,1,"请求用户输入信息......")
                                    print("\n请输入划动的起始点在屏幕上的坐标（左上角为原点）")
                                    input_swipe_start_posx = input("X坐标：")
                                    if not str(input_swipe_start_posx).isdigit():
                                        pause("输入的不是一个数字......（按任意键返回菜单）")
                                        continue
                                    input_swipe_start_posy = input("Y坐标：")
                                    if not str(input_swipe_start_posy).isdigit():
                                        pause("输入的不是一个数字......（按任意键返回菜单）")
                                        continue
                                    print("\n请输入划动的结束点在屏幕上的坐标（同样是左上角为原点）")
                                    input_swipe_end_posx = input("X坐标：")
                                    if not str(input_swipe_end_posx).isdigit():
                                        pause("输入的不是一个数字......（按任意键返回菜单）")
                                        continue
                                    input_swipe_end_posy = input("Y坐标：")
                                    if not str(input_swipe_end_posy).isdigit():
                                        pause("输入的不是一个数字......（按任意键返回菜单）")
                                        continue
                                    print("\n请输入整个划动动作的持续时间（单位为毫秒，可以留空）")
                                    input_swipe_duration = input("持续时间：")
                                    print("等待设备连接......")
                                    write_log(script_filename,script_PID,1,"发送在屏幕上于%s毫秒由(%s,%s)划动到(%s,%s)的请求......"%
                                        (input_swipe_duration,input_swipe_start_posx,input_swipe_start_posy,input_swipe_end_posx,input_swipe_end_posy))
                                    wait_for_device(False,False)
                                    print("发送在屏幕上于%s毫秒由(%s,%s)划动到(%s,%s)的请求......"%
                                        (input_swipe_duration,input_swipe_start_posx,input_swipe_start_posy,input_swipe_end_posx,input_swipe_end_posy))
                                    output = run_command("adb shell input swipe %s %s %s %s %s"%(input_swipe_start_posx,input_swipe_start_posy,input_swipe_end_posx,input_swipe_end_posy,input_swipe_duration))
                                    if output != "":
                                            print("好像出错了......")
                                            write_log(script_filename,script_PID,2,"执行貌似出错了......")
                                    else:
                                        print("完成！")
                                        write_log(script_filename,script_PID,1,"完成！")
                                    pause()
                                    continue

                        elif inputmsg == "8":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的设备终端（8）。")
                            os.system("title 真的啥也不是啊的工具箱-设备终端")
                            show_msgbox("设备终端","将会打开设备的终端，输入exit可以退出\n等待设备连接......")
                            write_log(script_filename,script_PID,1,"等待设备连接......")
                            os.system("adb wait-for-device devices > nul 2>&1")
                            write_log(script_filename,script_PID,1,"进入终端......")
                            print("--------------------终端--------------------")
                            output = run_sync_command("adb wait-for-device shell")
                            print("\n--------------------------------------------")
                            write_log(script_filename,script_PID,"输出","退出终端，使用过的命令和输出：\n%s"%output)
                            write_log(script_filename,script_PID,1,"已退出，返回值为%s"%subp.getoutput("echo %errorlevel%").splitlines()[0])
                            print("(返回值：%s）"%subp.getoutput("echo %errorlevel%").splitlines()[0])
                            print("完成！")
                            pause()
                            continue

                        elif inputmsg == "9":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的自定义命令（9）。")
                            os.system("title 真的啥也不是啊的工具箱-自定义命令")
                            show_msgbox("自定义命令","这里可以随意地使用任何指令\n接下来就是你自己的天地了！（将打开cmd）\n输入exit就可以返回工具箱了")
                            os.system("cmd")
                            print("\n完成！")
                            pause()
                            continue

                        elif inputmsg == "10":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的打开自检功能（10）。")
                            while True:
                                load_functionmenu("自检界面","这里可以打开小天才的自检页面，相信你会需要的，可以调很多实用的设置","需要干些啥？",
                                    {1:"打开自检主程序",
                                    2:"打开adb界面（但是没打开adb就不能用这个，有啥用啊）",
                                    3:"打开调试设置界面",
                                    4:"打开网络设置界面"})
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)
                                if inputmsg == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    break

                                elif inputmsg == "1":
                                    print("等待设备连接......")
                                    write_log(script_filename,script_PID,1,"等待设备连接......")
                                    wait_for_device(False,False)
                                    write_log(script_filename,script_PID,1,"打开指定的activity......")
                                    print("打开指定的activity......")
                                    output = run_command("adb wait-for-device shell am start com.xtc.selftest/.MainActivity")
                                    if output == "":
                                        print("完成！")
                                        write_log(script_filename,script_PID,1,"完成！")
                                    else:
                                        print("好像出错了......")
                                        write_log(script_filename,script_PID,2,"执行貌似出错了......")
                                    pause()
                                    continue

                                elif inputmsg == "2":
                                    print("等待设备连接......")
                                    write_log(script_filename,script_PID,1,"等待设备连接......")
                                    wait_for_device(False,False)
                                    write_log(script_filename,script_PID,1,"打开指定的activity......")
                                    print("打开指定的activity......")
                                    output = run_command("adb wait-for-device shell am start com.xtc.selftest/.ui.DebugActivity")
                                    if "Error" not in output:
                                        print("完成！")
                                        write_log(script_filename,script_PID,1,"完成！")
                                    else:
                                        print("好像出错了......")
                                        write_log(script_filename,script_PID,2,"执行貌似出错了......")
                                    pause()
                                    continue

                                elif inputmsg == "3":
                                    print("等待设备连接......")
                                    write_log(script_filename,script_PID,1,"等待设备连接......")
                                    wait_for_device(False,False)
                                    write_log(script_filename,script_PID,1,"打开指定的activity......")
                                    print("打开指定的activity......")
                                    output = run_command("adb wait-for-device shell am start com.xtc.selftest/.ui.ControllerActivity")
                                    if "Error" not in output:
                                        print("完成！")
                                        write_log(script_filename,script_PID,1,"完成！")
                                    else:
                                        print("好像出错了......")
                                        write_log(script_filename,script_PID,2,"执行貌似出错了......")
                                    pause()
                                    continue

                                elif inputmsg == "4":
                                    print("等待设备连接......")
                                    write_log(script_filename,script_PID,1,"等待设备连接......")
                                    wait_for_device(False,False)
                                    write_log(script_filename,script_PID,1,"打开指定的activity......")
                                    print("打开指定的activity......")
                                    output = run_command("adb wait-for-device shell am start com.xtc.selftest/.ui.NetworkSettingsActivity")
                                    if "Error" not in output:
                                        print("完成！")
                                        write_log(script_filename,script_PID,1,"完成！")
                                    else:
                                        print("好像出错了......")
                                        write_log(script_filename,script_PID,2,"执行貌似出错了......")
                                    pause()
                                    continue

                                else:
                                    pause("你貌似输错了......按任意键返回菜单")
                                    continue

                        elif inputmsg == "11":
                            print()
                            print("需要备份还是恢复数据？")
                            print("1.备份")
                            print("2.恢复")
                            print("注：输入0可以返回上一级")
                            write_log(script_filename,script_PID,0,"请求用户输入......")
                            inputmsg = input("你的选项：")
                            write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)
                            if inputmsg == "0":
                                break

                            elif inputmsg == "1":
                                pause("请将设备连接到电脑后按任意键继续......")
                                wait_for_device(showerrormode=False)
                                print("开始备份......")
                                print()
                                device_model = getprop("ro.product.model")
                                write_log(script_filename,script_PID,1,"当前连接的设备：%s"%device_model)
                                print("当前连接的设备：%s"%device_model)
                                device_chipid = getprop("ro.boot.xtc.chipid")
                                write_log(script_filename,script_PID,1,f"chipid:{device_chipid}")
                                print(f"chipid:{device_chipid}")
                                device_bindnumber = getprop("ro.boot.bindnumber")
                                write_log(script_filename,script_PID,1,f"bindnumber:{device_bindnumber}")
                                print(f"bindnumber:{device_bindnumber}")
                                print("items数据：\t",end="")
                                device_selfrsakey_rawdata:str = run_command("adb shell content query --uri content://com.xtc.initservice/item")
                                try:
                                    device_selfrsakey = device_selfrsakey_rawdata.split("selfRsaPublicKey=")[1].split(",")[0]
                                except:
                                    write_log(script_filename,script_PID,2,"selfRsaPublicKey获取失败!")
                                    print("selfRsaPublicKey获取失败......")
                                    device_selfrsakey = "未知"
                                else:
                                    write_log(script_filename,script_PID,1,f"selfRsaPublicKey:{device_selfrsakey}")
                                    print(f"selfRsaPublicKey:{device_selfrsakey}")
                                    if device_selfrsakey == "":
                                        print("你的账号目前可能验证失败了")
                                    elif device_selfrsakey == "NULL":
                                        print("你的账号目前还没有验证")
                                save_file_name = f"backups\\backup_data\\data_{get_saving_name()}.txt"
                                if not exist("backups\\backup_data\\"):
                                    md("backups\\backup_data\\")
                                    write_log(script_filename,script_PID,2,"备份数据的文件夹丢失了......")
                                    write_textfile("backups\\backup_data\\fixed",f"在{time.time()} ({get_time()}) 修复过一次")
                                write_textfile(save_file_name,f"在{get_time()} ({time.time()}) 于 {device_model} 上备份的数据：\nbindnumber:{device_bindnumber}\nchipid:{device_chipid}\nselfRsaPublicKey:{device_selfrsakey}\n原始数据：\n{device_selfrsakey_rawdata}")
                                write_log(script_filename,script_PID,1,"备份完成！")
                                pause(f"已经保存到了[{save_file_name}]，记得检查一下！（按任意键继续）")
                                continue

                            elif inputmsg == "2":
                                print("注：输入0可以取消操作")
                                device_bindnumber = input("请输入bindnumber：")
                                if device_bindnumber == "0":continue
                                device_chipid = input("请输入chipid：")
                                if device_chipid == "0":continue
                                device_selfrsakey = input("请输入selfRsaPublicKey:")
                                if device_selfrsakey == "0":continue
                                print("解密key......")
                                device_selfrsakey_decrypted = run_command(f"xtcdecrypter\\xtcdecrypter.exe {device_selfrsakey}").splitlines()[2]
                                print(f"解密后的key:{device_selfrsakey_decrypted}")
                                print("开始恢复......")
                                run_command(f"adb shell su -c setprop ro.boot.bindnumber {device_bindnumber}")
                                run_command(f"adb shell su -c setprop ro.boot.xtc.chipid {device_chipid}")
                                run_command(f"adb shell am broadcast -a com.xtc.watch.KEY_MODIFY --es NewKey {device_selfrsakey_decrypted}")
                                print("完成！（按任意键继续）")
                                continue



                        elif inputmsg == "12":
                            write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的其他拓展功能（11）。")
                            while True:
                                load_functionmenu("其他拓展功能","给进阶的玩家们用的，萌新不建议使用","需要干些啥？",
                                    {1:"安装Magisk模块",
                                    2:"安装Edxposed系统框架",
                                    3:"查看和记录安卓日志"})
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)

                                if inputmsg == "0":
                                    write_log(script_filename,script_PID,1,"返回上级......")
                                    break

                                if inputmsg == "1":
                                    while True:
                                        write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的其他拓展功能（11）里面的安装模块板块（1）。")
                                        show_msgbox("安装Magisk模块","请确定你已经解开了push锁（详情见功能6-4）！\n接下来这个脚本会循环执行，除非输入数字0\n提示：没有用magisk管理root是不能装模块的\n请输入模块所在的路径或者把它拖进这个窗口")
                                        write_log(script_filename,script_PID,0,"请求用户输入路径......")
                                        inputmsg = input("模块路径：")
                                        write_log(script_filename,script_PID,0,"获得的路径：%s"%inputmsg)
                                        if inputmsg == "0":
                                            break
                                        print("\n将文件复制到此文件夹......")
                                        if inputmsg[0:1] == "'" and inputmsg.endswith("'"):
                                            inputmsg = inputmsg[1:]
                                            inputmsg = inputmsg[0:-1]
                                            inputmsg = "\"%s\""%inputmsg
                                        write_log(script_filename,script_PID,1,"复制文件到%s\\current_module_installation.zip......"%cache_path)
                                        returncode = run_command("copy %s %s\\current_module_installation.zip"%(inputmsg,cache_path),"ANSI",True,True,True)
                                        if returncode != 0:
                                            if returncode == 4:
                                                print("写文件时出现了错误......盘满了？ ")
                                                write_log(script_filename,script_PID,1,"写文件时出现了错误......")
                                            if returncode == 3:
                                                print("预置的错误终止了操作......")
                                                write_log(script_filename,script_PID,1,"预置错误终止了操作.....")
                                            if returncode == 2:
                                                print("你通过ctrl+c终止了操作......")
                                                write_log(script_filename,script_PID,1,"通过ctrl+c终止了操作......（脚本怎么还活着？？？）")
                                            if returncode == 1:
                                                print("未找到此文件......")
                                                write_log(script_filename,script_PID,1,"未找到此文件......")
                                            write_log(script_filename,script_PID,1,"按任意键后重新执行......")
                                            pause(True)
                                            continue
                                        print("完成！（步骤1/3）")
                                        write_log(script_filename,script_PID,1,"步骤1/3已完成。")
                                        print("\n传输文件到手表里......")
                                        write_log(script_filename,script_PID,1,"将文件传输进手表......")
                                        wait_for_device(True)
                                        output = run_command("adb push %s\\current_module_installation.zip /sdcard/current_module_installation.zip"%cache_path)
                                        if "error" in output:
                                            write_log(script_filename,script_PID,1,"传输貌似失败了......")
                                            print("传输貌似失败了......")
                                            if "failed to read copy response" in output == -1:
                                                write_log(script_filename,script_PID,1,"可能是因为中途断开连接，将会通知用户。")
                                                print("可能是传输中途断开连接了......")
                                            if "read from device" in output == -1:
                                                write_log(script_filename,script_PID,1,"Push锁还没解开......")
                                                print("先解开Push锁再来吧......（详情见功能6-4）")
                                            pause(True)
                                            continue
                                        else:
                                            print("传输成功！（步骤2/3）")
                                            write_log(script_filename,script_PID,1,"传输完成！")
                                            write_log(script_filename,script_PID,1,"步骤2/3已完成。")
                                        print("\n安装模块......")
                                        write_log(script_filename,script_PID,1,"安装模块......")
                                        print("--------------------输出--------------------")
                                        output = run_command("""adb shell su -c magisk --install-module /sdcard/current_module_installation.zip """)
                                        print("------------------------------------------")
                                        if "Done" in output:
                                            print("安装成功！")
                                            write_log(script_filename,script_PID,1,"成功！")
                                        else:
                                            print("安装可能失败了......")
                                            write_log(script_filename,script_PID,2,"模块安装可能失败了......")
                                        run_command("""adb shell su -c rm -r /sdcard/current_module_installation.zip """)
                                        print("执行完成！")
                                        write_log(script_filename,script_PID,1,"执行完成！步骤3/3已完成。")
                                        print("\n安装执行完毕了，要重启吗？（输入yes重启，其他取消）")
                                        choosenum = choose(["yes","no"])
                                        if choosenum == 1:
                                            print("重启中......")
                                            run_command("adb reboot")
                                        else:
                                            print("那么设备将不会重启")
                                        pause("全部执行完成！（按任意键返回）")
                                        continue
                                        
                                elif inputmsg == "2":
                                    write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的其他拓展功能（11）里面的安装Edxposed模块（2）。")
                                    print("""\n-----------------安装Edxposed（转载自热铁）---------------------\n请确认你安装了Magisk，没有安装别的Edxposed并且解开了push锁！\n要继续吗？（输入yes继续，其他为取消）""")
                                    choosenum = choose(["yes","no"])
                                    if choosenum == 1:
                                        print("\n把文件夹传输进手表......\n等待设备连接......")
                                        output = run_command("adb wait-for-device push edxposed\ /sdcard")
                                        if "0 skipped" not in output:
                                            pause("可能出错了......（按任意键返回菜单）")
                                            continue
                                        print("完成！（1/5）\n等待两秒喘口气......")
                                        time.sleep(2.0)
                                        print("\n安装模块：riru-core......")
                                        output = run_command("adb shell su -c magisk --install-module /sdcard/edxposed/riru-core.zip")
                                        if "Done" not in output:
                                            pause("可能出错了......（按任意键返回菜单）")
                                            continue
                                        print("完成！（2/5）\n等待两秒喘口气......")
                                        time.sleep(2.0)
                                        print("\n安装模块：Edxposed......")
                                        output = run_command("adb shell su -c magisk --install-module /sdcard/edxposed/Edxposed.zip")
                                        if "Done" not in output:
                                            pause("可能出错了......（按任意键返回菜单）")
                                            continue
                                        print("完成！（3/5）\n等待两秒喘口气......")
                                        time.sleep(2.0)
                                        print("开始安装应用：Edxposed Manager.....")
                                        output = installapk("Edxposed_manager.apk","Edxposed Manager")
                                        if "Success" not in output:
                                            pause("可能出错了......（按任意键返回菜单）")
                                            continue
                                        print("完成！（4/5）")
                                        print("\n安装执行完毕了，要重启吗？（输入yes重启，其他取消）")
                                        choosenum = choose(["yes","no"])
                                        if choosenum == 1:
                                            print("重启中......")
                                            run_command("adb reboot")
                                        else:
                                            print("那么设备将不会重启")
                                        pause("全部执行完成！（5/5，按任意键返回）")
                                        continue

                                        
                                    else:
                                        continue
                                    pause("全部执行完成！（按任意键返回）")
                                    continue

                                elif inputmsg == "3":
                                    write_log(script_filename,script_PID,1,"进入了优化系统板块（6）中的其他拓展功能（11）里面的记录日志模块（3）。")
                                    print("将会把安卓日志显示到屏幕上并保存\n请输入要记录的行数，若无限制则留空")
                                    write_log(script_filename,script_PID,0,"请求用户输入......")
                                    while True:
                                        try:
                                            inputmsg = input("你的选项：")
                                            write_log(script_filename,script_PID,0,"用户输入了[%s]。"%inputmsg)
                                            if inputmsg == "":
                                                log_line_count = "nolimit"
                                            else:
                                                log_line_count = int(inputmsg)
                                        except (TypeError, ValueError):
                                            print("输入错误，请求重新输入......")
                                        else:
                                            break
                                    if log_line_count == 0:
                                        break
                                    elif log_line_count == "nolimit":
                                        print("将会输出所有记录的日志，直到数据线拔出......")
                                        save_path = f"saves\\android_logs\\log_{get_saving_name()}"
                                        md(f"{current_directory}\\{save_path}",777)
                                        write_log(script_filename,script_PID,1,"将会记录所有日志，保存到%s"%save_path)
                                        print(f"将会把日志同步保存到[{save_path}]中。")
                                        wait_for_device(mode="adb",showerrormode=False)
                                        time.sleep(1.5)
                                        write_log(script_filename,script_PID,1,"开始记录......")
                                        print()
                                        output = run_sync_command(f"adb {adb_desired_device_sn} shell logcat",return_output=False,redirect_path=save_path)
                                        print("-----------------------------")
                                        rename(f"{save_path}\\command_output.txt",f"{save_path}\\log.txt")
                                        write_log(script_filename,script_PID,1,"完成！")
                                        pause("完成！（按任意键返回上级）")
                                    else:
                                        print("将会输出所有记录的日志，总共输出%d行......"%log_line_count)
                                        save_path = f"saves\\android_logs\\log_{get_saving_name()}"
                                        md(f"{current_directory}\\{save_path}",777)
                                        write_log(script_filename,script_PID,1,"将会记录%d行日志，保存到%s"%(log_line_count,save_path))
                                        print(f"将会把日志同步保存到[{save_path}]中。")
                                        wait_for_device(mode="adb",showerrormode=False)
                                        time.sleep(1.5)
                                        write_log(script_filename,script_PID,1,"开始记录......")
                                        print()
                                        output = run_sync_command(f"adb {adb_desired_device_sn} logcat -t {log_line_count}",return_output=False,redirect_path=save_path)
                                        print("-----------------------------")
                                        rename(f"{save_path}\\command_output.txt",f"{save_path}\\log.txt")
                                        write_log(script_filename,script_PID,1,"完成！")
                                        pause("完成！（按任意键返回上级）")


                        else:
                            pause("你貌似输错了......按任意键返回菜单")
                            continue


                    else:
                        pause("你貌似输错了......按任意键返回菜单")
                        continue

                                            

                        
                        
                        
                elif inputmsg == "7":
                    chcp(936)
                    while True:
                        write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）。")
                        title("真的啥也不是啊的工具箱-设置与其他")
                        load_functionmenu("设置与其他","这里原来的功能就是标题上的东西，但现在可能不仅仅是这个了（是啥我不说）","需要干些啥？",
                            {1:"一般设置",
                            2:"检测问题和校验文件",
                            3:"恢复为初始状态",
                            4:"关于这个脚本",
                            5:"更新日志",
                            6:"查看“你知道吗”？",
                            7:"给其他人定制的功能",
                            8:"精神状态炸裂",
                            9:"去你（make过去式）msgbox",
                            10:"原地蓝屏",
                            11:"开发者选项",
                            12:"拓展包",
                            13:"其他Windows命令",
                            "{0C}14":"千万别点{07}"})
                        write_log(script_filename,script_PID,0,"请求用户输入......")
                        inputmsg = input("你的选项：")
                        write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))

                        if inputmsg == "0":
                            break

                        elif inputmsg == "1":
                            while True:
                                write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的一般设置（1）。")
                                show_msgbox("一般设置","当前设置状态（输入数字进行更改）:")
                                print("1.启动时显示加载进度：     ",end="")
                                if showstartcompletedpercent:
                                    cecho("%s{\\t}开启{%s}{\\n}"%("{A7}",defaultcolor))
                                else:
                                    cecho("%s{\\t}关闭{%s}{\\n}"%("{C7}",defaultcolor))
                                print("""2.在"你知道吗？"中显示作者：""",end="")
                                if showeditor:
                                    cecho("%s{\\t}开启{%s}{\\n}"%("{A7}",defaultcolor))
                                else:
                                    cecho("%s{\\t}关闭{%s}{\\n}"%("{C7}",defaultcolor))
                                print("3.预加载提示文本配置：     ",end="")
                                if preloadtips:
                                    cecho("%s{\\t}开启{%s}{\\n}"%("{A7}",defaultcolor))
                                else:
                                    cecho("%s{\\t}关闭{%s}{\\n}"%("{C7}",defaultcolor))
                                print("4.在启动时获取管理员：     ",end="")
                                if startwithadmin:
                                    cecho("%s{\\t}开启{%s}{\\n}"%("{A7}",defaultcolor))
                                else:
                                    cecho("%s{\\t}关闭{%s}{\\n}"%("{C7}",defaultcolor))
                                print("5.在加载菜单时显示动画：     ",end="")
                                if menuloadanimation:
                                    cecho("%s{\\t}开启{%s}{\\n}"%("{A7}",defaultcolor))
                                else:
                                    cecho("%s{\\t}关闭{%s}{\\n}"%("{C7}",defaultcolor))
                                print("注：输入0可以返回上一级")
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))
                                if inputmsg == "1":
                                    pause("""
    描述：

    在启动时显示/隐藏启动进度。
    打开可以使你对启动的进度有一个了解，关闭可以加快启动速度。

    （按任意键更改）
                                        
    """)
                                    if showstartcompletedpercent:
                                        showstartcompletedpercent = False
                                        update_options(options,"add","showstartcompletedpercent",False)
                                        script.flag.change(show_percent_flag,False)
                                    else:
                                        showstartcompletedpercent = True
                                        update_options(options,"add","showstartcompletedpercent",True)
                                        script.flag.change(show_percent_flag,True)
                                    continue

                                elif inputmsg == "2":
                                    pause("""
    描述：

    在功能"你知道吗？"（7-5）中打开/关闭作者显示。
    关闭它将会在存在自定义"你知道吗？"内容时起到一点帮助。

    （按任意键更改）
                                        
    """)
                                    if showeditor:
                                        showeditor = False
                                        update_options(options,"add","showeditor",False)
                                    else:
                                        showeditor = True
                                        update_options(options,"add","showeditor",True)
                                    continue

                                elif inputmsg == "3":
                                    pause("""
    描述：

    在启动时加载提示文字（比如小提示和"你知道吗？"中的文本）。
    开启将会在启动时加载所有文本，关闭则不会加载，大幅提升启动速度。

    （按任意键更改）
                                        
    """)
                                    if preloadtips:
                                        preloadtips = False
                                        update_options(options,"add","preloadtips",False)
                                        pre_load_tips_flag.change(False)
                                    else:
                                        preloadtips = True
                                        update_options(options,"add","preloadtips",True)
                                        pre_load_tips_flag.change(True)
                                    continue

                                elif inputmsg == "4":
                                    pause("""
    描述：

    在启动时会尝试获取管理员权限。
    如果手动开启管理员权限，可能会解决某些未知问题，但拖载将不可用。

    （按任意键更改）
                                        
    """)
                                    if startwithadmin:
                                        startwithadmin = False
                                        update_options(options,"add","startwithadmin",False)
                                    else:
                                        startwithadmin = True
                                        update_options(options,"add","startwithadmin",True)
                                    continue

                                elif inputmsg == "5":
                                    pause("""
    描述：

    在菜单加载时展示一个没什么用的动画，防止误输入。
    额......除了浪费时间貌似没什么用。。

    （按任意键更改）
                                        
    """)
                                    if menuloadanimation:
                                        menuloadanimation = False
                                        update_options(options,"add","menuloadanimation",False)
                                    else:
                                        menuloadanimation = True
                                        update_options(options,"add","menuloadanimation",True)
                                    continue


                                if inputmsg == "0":
                                    break

                        elif inputmsg == "2":
                            while True:
                                write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的检测问题（2）。")
                                load_functionmenu("检测问题","有些问题说不定可以在这里解决","你有遇到什么问题吗？",
                                {1:"总是报错说文件不存在",
                                    2:"突然报找不到dll无法继续运行",
                                    3:"在一键root的时候安装模块失败导致无法绑定",
                                    4:"脚本里面出现了一些奇奇怪怪描述不了的问题",
                                    5:"脚本中一些文本存在错误",
                                    6:"运行一次ADB命令都会卡很久而且好像没起到作用",
                                    7:"其他错误（可以反馈一下"})
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))
                                print()

                                if inputmsg == "0":
                                    break

                                elif inputmsg in ('1','2'):
                                    print("遇到了这种问题，很可能是缺失了文件，将会检查文件夹中的所有文件......")
                                    write_log(script_filename,script_PID,1,"即将进行深度检查文件......")
                                    time.sleep(2)
                                    write_log(script_filename,script_PID,1,"开始检查......")
                                    print("开始检查......")
                                    missed_files = 0
                                    print("---------------------------------")
                                    print("缺失的文件：")
                                    if exist("data\\file_list_full.txt"):
                                        for file in read_text_file("data\\file_list_full.txt","gbk").splitlines():
                                            if not exist(file):
                                                missed_files += 1
                                                print("\t"+str(file))
                                                write_log(script_filename,script_PID,2,f"检查到文件丢失：{file}")
                                        if missed_files == 0:
                                            print("\t暂无")
                                            print("---------------------------------")
                                            print("可能出现别的问题了？试着排查一下")
                                            write_log(script_filename,script_PID,1,"暂时没有检查到文件丢失。")
                                        else:
                                            write_log(script_filename,script_PID,2,f"总共检查到{missed_files}个文件丢失")
                                            print(f"（共计{missed_files}个文件）")
                                            print("---------------------------------")
                                            print("把丢失的文件下载回来，问题或许会得到解决。")
                                    else:
                                        write_log(script_filename,script_PID,3,"文件列表不见了。。。。肯定出问题了")
                                        print("好好好，文件列表都不见了，肯定是文件丢失了")
                                        print("把丢失的文件下载回来，问题或许会得到解决（标准结局？）")
                                    pause()
                                    continue

                                elif inputmsg == "3":
                                    write_log(script_filename,script_PID,1,"将会尝试使用模块备份文件......")
                                    print("出现这种情况可能是因为修改版本号的模块出问题了，将会使用备份......")
                                    result = os.system("copy data\\others\\module.backup module.zip")
                                    if result != 0:
                                        print("复制失败......")
                                    else:
                                        print("完成！")
                                    pause()
                                    continue

                                elif inputmsg == "4":
                                    write_log(script_filename,script_PID,1,"将会打开日志目录......")
                                    print("如果出现这种情况，可能是脚本内部出了点问题")
                                    print("如果看一看记录的日志，可能会找到问题")
                                    print("接下来将会打开日志存放的文件夹，最下面的是最近记录的日志")
                                    print("另外，BV指的是bat版本，PV指的是Python版本")
                                    pause()
                                    if not exist("\data\\log"):
                                        write_log(script_filename,script_PID,3,"日志文件夹消失了，将会重新创建......")
                                        mkdir("data\\log")
                                        print("日志文件夹貌似不见了......已经重新创建，但日志已丢失。")
                                    else:
                                        os.system("start data\\log")
                                    pause("完成！（按任意键返回上级）")
                                    continue

                                elif inputmsg in ('5','7'):
                                    pause("""有什么问题的话，都可以找真的啥也不是啊
    只要不是太离谱的要求我都可以的
    联系方式：QQ（3106974502）
                                        
    （按任意键继续）""")
                                    continue

                                elif inputmsg == '6':
                                    print("出现这种情况很可能是因为ADB服务卡住或者5037端口被占用了")
                                    print("将会尝试重启ADB服务")
                                    
                                    write_log(script_filename,script_PID,1,"尝试重启ADB服务......")
                                    run_command("adb kill-server")
                                    output = run_command("adb start-server")
                                    if "* daemon started successfully" not in output:
                                        print("还是没有作用啊......将会尝试检测%s端口是否占用"%adbserverport)
                                        write_log(script_filename,script_PID,1,"貌似没有作用，尝试检测端口%s是否被占用......"%adbserverport)
                                    else:
                                        pause("修复成功！（按任意键继续）")
                                        continue
                                    print("检测占用%s端口的应用......"%adbserverport)
                                    output = run_command(f"netstat -a -n -o | findstr {adbserverport}","gbk",False).split(" ")
                                    try:
                                        blocking_process_PID = int(remove_in_list(output)[4])
                                    except:
                                        print("检测失败......将会尝试更改ADB服务所在的端口（备选方案）")
                                        adb_server_port = random.randint(10000,60000)
                                        print("将会把端口号更改到%s（随机生成）......"%adb_server_port)
                                        write_log(script_filename,script_PID,1,"检测失败，尝试将ADB端口更改到%s"%adb_server_port)
                                        update_options(options,"add","adbserverport",adb_server_port)
                                        change_adb_server_port(adb_server_port,True)
                                        write_log(script_filename,script_PID,1,"完成！")
                                        print("现在去试试？说不定修复好了")
                                        pause()
                                        continue
                                    else:
                                        blocking_process_IMG = run_command(f"""tasklist /FI " PID eq {blocking_process_PID}" | findstr {blocking_process_PID}""","gbk",False).split(" ")[0]
                                        print(f"检测完成，目前占用该端口的是{blocking_process_IMG}（进程编号{blocking_process_PID}）")
                                        write_log(script_filename,script_PID,1,f"目前占用该端口的是{blocking_process_IMG}（进程编号{blocking_process_PID}）")
                                        print("尝试杀死该进程......")
                                        result = run_command(f"taskkill /PID {blocking_process_PID} -f",returnexitcode=True)
                                        if result != 0:
                                            print("进程杀死失败......")
                                            pause("接下来会尝试更改ADB服务的端口号来修复（按任意继续）")
                                            adb_server_port = random.randint(10000,60000)
                                            print("将会把端口号更改到%s（随机生成）......"%adb_server_port)
                                            write_log(script_filename,script_PID,1,"进程杀死失败，尝试将ADB端口更改到%s"%adb_server_port)
                                            update_options(options,"add","adbserverport",adb_server_port)
                                            change_adb_server_port(adb_server_port,True)
                                            write_log(script_filename,script_PID,1,"端口更改完成。")
                                            pause("完成！（按任意键继续）")
                                            continue
                                        else:
                                            write_log(script_filename,script_PID,1,"修复完成，进程已终止。")
                                            pause("完成！（按任意键继续）")
                                            continue
                

                                else:
                                    pause("你貌似输错了......按任意键返回菜单")
                                    continue

                        elif inputmsg == "3":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的重置设置（3）。")
                            print("将会重置工具箱的设置。确定吗？（yes为是，其他为否）")
                            if choose() == 1:
                                write_log(script_filename,script_PID,1,"即将开始重置......")
                                print("将会重置工具箱的所有配置后退出......")
                                time.sleep(1)
                                print("开始重置......")
                                write_log(script_filename,script_PID,1,"重置%s......"%options_file_name)
                                update_options(BASE_OPTIONS,"add","firststart",True,options_file_name,"//最近恢复了一次原始设置\n//重置时间：%s(%s)"%(time.time(),get_time()))
                                write_log(script_filename,script_PID,1,"重置标志状态......")
                                show_percent_flag.change(True)
                                pre_load_tips_flag.change(False)
                                check_file_flag.change(False)
                                first_start_flag.change(True)
                                write_log_flag.change(True)
                                write_log(script_filename,script_PID,1,"重置启动次数......")
                                startedtimes = 0
                                write_textfile("%s\\started_times.txt"%data_setting_path,"0")
                                write_log(script_filename,script_PID,1,"重置运行系统版本的设置......")
                                if exist("%s\\running_on_WIN11"%data_setting_path):os.remove("%s\\running_on_WIN11"%data_setting_path)
                                if exist("%s\\not_running_on_WIN11"%data_setting_path):os.remove("%s\\not_running_on_WIN11"%data_setting_path)
                                write_log(script_filename,script_PID,1,"重置无线连接记录......")
                                write_textfile("%s\\wireless_adb_ip.txt"%data_setting_path,"unknown")
                                write_log(script_filename,script_PID,1,"重置关闭日志记录的提示设置为始终显示......")
                                write_textfile("%s\\turn_off_logging_tip.txt"%data_setting_path,"show")
                                write_log(script_filename,script_PID,1,"重置缺失文件的提示设置为始终显示......")
                                write_textfile("%s\\file_missing_tip.txt"%data_setting_path,"show")
                                write_log(script_filename,script_PID,1,"重置日志记录等级为1......")
                                write_textfile(loglevel_filepath,"1")
                                write_log(script_filename,script_PID,1,"重置日志记录名为默认名称......")
                                write_textfile("%s\\logging\\log_name.txt"%data_setting_path,"[default]")
                                write_log(script_filename,script_PID,1,"重置完成！")
                                pause("完成！（按任意键退出）")
                                exit(0)

                            else:
                                continue

                        elif inputmsg == "4":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的关于脚本（4）。")
                            pause("""---------------------关于脚本----------------------
    这个脚本啥也不是，就是借鉴（？）了一些别人的然后整合一下
    其实也有我自己的东西，比如整个功能2，功能3，功能5，功能6和功能7
    但是我为了编这个真的尽力了（炸裂）
    我第一次有这个想法的时候是在23年11月1日的时候
    当时是为了帮助一些萌新（我太懒了，虽然现在也是）
    不管怎么样，有什么事好好说，反正这个只是做着玩玩的，不要较真
    （按任意键继续）""")


                            pause("""---------------------关于开发者--------------------
    主编者：
    真的啥也不是啊
    是的，如同他的名字，真的啥也不是
    是一个初中牲，没什么实力
    我甚至不知道该写什么所以就只好只写这些了
    （按任意键继续）
    --------------------------------------------------""")
                            pause("""特别鸣谢：
                                
    十三怀旧（帮助提供思路和“你知道吗？”的内容，制作拓展包）
    SB1.0（提供“你知道吗？”的内容）
    你哪个省的（提供“你知道吗？”的内容）
    白杳（提供了很多的文件和思路）
    还有一堆在乱七八糟的地方搞来的文件的作者
                                
    总之，谢谢你们愿意支持我
    （按任意键返回菜单）
    --------------------------------------------------
    """)
                            continue

                        elif inputmsg == "5":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的更新日志（5）。")
                            write_log(script_filename,script_PID,1,"读取更新日志......")
                            update_log = read_text_file("data\\update_log.txt","gbk")
                            write_log(script_filename,script_PID,1,"完成，输出......")
                            print(update_log)
                            print()
                            pause()
                            continue



                        elif inputmsg == "6":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的你知道吗（6）。")
                            if tip_file_missed:
                                write_log(script_filename,script_PID,3,"tips_in_script.txt丢失......将无法使用该功能")
                                pause("提示文本丢失，无法使用该功能......")
                                continue
                            if not loaded_tips:
                                print("加载资源包中，请稍后......")
                                write_log(script_filename,script_PID,1,"读取tips_in_script.txt......")
                                tips = read_variable_file("data\\tips_in_script.txt",False,removespace=False)
                                if tips == -1:                  
                                    write_log(script_filename,script_PID,3,"没有检测到tips_in_script.txt......将无法使用该功能")
                                    tip_file_missed = True
                                    print("没有检测到tips_in_script.txt......将无法使用该功能")
                                    pause()
                                else:              
                                    number_of_skills = 0                             
                                    for i in tips.keys():
                                            prop = str(i)
                                            value = tips[i] 
                                            if "a_little_skill_" in prop:
                                                number_of_skills += 1
                                            if value == True or value == False:
                                                command = str("%s='%s'"%(prop,value))         
                                            else:
                                                value = str(value)
                                                command = str("%s='%s'"%(prop,value))
                                            exec(command)
                                readtipstime = time.time() - nowtime
                                readtipspeed = len(tips)/readtipstime 
                                write_log(script_filename,script_PID,1,f"共计{number_of_skills}条小技巧，写入{data_setting_path}\\number_of_skills.txt")
                                write_textfile(f"{data_setting_path}\\number_of_skills.txt",number_of_skills)
                                write_log(script_filename,script_PID,1,"读取tips_in_script.txt完毕，%s秒内读取了%s条（%s条/秒）"% \
                                    (readtipstime,len(tips),readtipspeed))
                                loaded_tips = True
                            skill_display_num = random.randint(1,number_of_skills)
                            write_log(script_filename,script_PID,1,f"当前随机到的小提示是第{skill_display_num}条。")
                            tip_display = ""
                            print("---------------------------------------------------")
                            print("你知道吗？")
                            exec(f"tip_display = a_little_skill_{skill_display_num}")
                            try:
                                cecho(tips[f"a_little_skill_{skill_display_num}"])
                            except:
                                cecho("其实刚刚出错了，现在这段文本只是为了防止尴尬的崩溃而设置的")
                                print(f"（出现错误：在提示文本中，项目[a_little_skill_{skill_display_num}]并不存在......）")
                            if skill_display_num == 8:
                                print(f"""注：
    连续3次的概率：{round(1/(number_of_skills**2)*100,10)}%
    连续4次的概率：{round(1/(number_of_skills**3)*100,10)}%
    连续5次的概率：{round(1/(number_of_skills**4)*100,10)}%
    连续6次的概率：{round(1/(number_of_skills**5)*100,10)}%""")

                            print()
                            print()
                            if skill_display_num in range(19,31+1):
                                print("\t\t\t\t————十三怀旧")
                                write_log(script_filename,script_PID,1,"当前的编号在19-31之间，判定作者：十三怀旧")
                            elif skill_display_num in range(40,48+1):
                                print("\t\t\t\t————SB1.0")
                                write_log(script_filename,script_PID,1,"当前的编号在40-48之间，判定作者：SB1.0")
                            elif skill_display_num in range(53,57+1):
                                print("\t\t\t\t————你哪个省的")
                                write_log(script_filename,script_PID,1,"当前的编号在53-57之间，判定作者：你哪个省的")
                            else:
                                print("\t\t\t\t————真的啥也不是啊")
                                write_log(script_filename,script_PID,1,"当前的编号不在特殊范围，判定作者：真的啥也不是啊")
                            print(f"（第{skill_display_num}/{number_of_skills}条）")
                            print("---------------------------------------------------")
                            pause()
                            continue

                        elif inputmsg == "7":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的定制功能（7）。")
                            write_log(script_filename,script_PID,1,"这是一个最没有用的功能，不是吗")
                            print("废置了，反正好像也没什么用（因为我那个同学终于会导入视频了）")
                            pause()
                            continue
                        
                        elif inputmsg == "8":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的精神状态炸裂（1）。")
                            print()
                            write_log(script_filename,script_PID,1,"好的，开始发疯了")
                            print("又一次回到了这个熟悉的板块\n")
                            time.sleep(1)
                            print("现在的我精神状态非常的正常\n")
                            time.sleep(1)
                            print("因为我做到这个功能的时候已经快要把脚本写完了\n")
                            time.sleep(1)
                            print("现在没什么想吐槽的\n")
                            time.sleep(1)
                            print("所以这个板块以后再做吧，有什么很无语的事件再写进来\n")
                            time.sleep(1)
                            pause()
                            print("\n相信如果你用过这个功能，就会知道你被骗了\n")
                            time.sleep(2)
                            print("好吧，这一次也照例，不骗你了\n")
                            pause()
                            time.sleep(10)
                            print("\n没错，是你卡了\n")
                            time.sleep(10)
                            print("竟然没上当？好吧，这次真不骗你了\n")
                            pause()
                            continue

                        elif inputmsg == "9":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的杀死msgbox（9）。")
                            print("尝试杀死所有名为wscript.exe的进程......")
                            write_log(script_filename,script_PID,1,"尝试杀死所有wscript.exe的进程......")
                            run_command("taskkill /IM wcript.exe","gbk")
                            pause("完成！（按任意键继续）")
                            continue

                        elif inputmsg == "10":
                            write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的尝试蓝屏（10）。")
                            print("将会尝试让电脑蓝屏。要继续吗？")
                            if choose() == 1:
                                pause("按任意键继续......")
                                run_command("taskkill /IM svchost.exe -f")
                                run_command("powershell wininit")
                                write_textfile(f"{cache_path}\\memory_boom.bat","%0 | %0")
                                run_command(f"start {cache_path}\\memory_boom.bat")
                                time.sleep(100)
                                run_command("taskkill /IM cmd.exe -f")
                                print("还活着吗？你电脑真厉害，我也没办法了")
                                pause()
                                continue
                            else:
                                pause("已取消......（按任意键继续）")
                                
                        elif inputmsg == "11":
                            chcp(936)
                            while True:
                                write_log(script_filename,script_PID,1,"进入了设置与其他板块（7）中的开发者选项（11）。")
                                load_functionmenu("开发者选项","其实也没什么用......就是调整一些基本设置而已","想干些啥？",
                                    {1:"更改日志记录状态",
                                    2:"列举所有变量",
                                    3:"清空saves文件夹",
                                    4:"清空backups文件夹",
                                    5:"清空缓存（慎重考虑）",
                                    6:"更新长文件列表"})
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))
                                if inputmsg == "0":
                                    break

                                elif inputmsg == "1":
                                    if logging == True:
                                        update_options(options,"add","logging",False)
                                        write_log(script_filename,script_PID,1,"日志记录即将关闭......")
                                        logging = False
                                        pause("日志记录已经关闭（按任意键继续）")
                                    else:
                                        update_options(options,"add","logging",True)
                                        logging = False
                                        write_log(script_filename,script_PID,1,"日志记录已开启。")
                                        pause("日志记录已经开启（按任意键继续）")

                                elif inputmsg == "2":
                                    print("在3秒钟后列举所有变量.....")
                                    write_log(script_filename,script_PID,1,"列举所有变量......")
                                    time.sleep(3)
                                    variables:dict = {}
                                    for key in dict(globals()).keys():
                                        variables[key] = dict(globals())[key]
                                    for key in locals().keys():
                                        variables[key] = dict(locals())[key]
                                    save_path = "saves\\variables"
                                    save_name = f"{save_path}\\variables_{get_saving_name()}.txt"
                                    if not exist(save_path):
                                        mkdir(save_path)
                                    for key in dict(variables).keys():
                                        key_type = str(str(type(variables[key])).split("'")[1])
                                        print(f"[{key}]=({key_type})[{variables[key]}]")
                                        write_textfile(save_name,f"[{key}]=({key_type})[{variables[key]}]\n","gbk",False)
                                    print(f"（保存在[{save_name}]）")
                                    pause()

                                elif inputmsg == "3":
                                    print("接下来将会清除saves文件夹里面的所有文件。")
                                    print("要继续吗？（输入yes继续，其他取消）")
                                    if choose() == 1:
                                        write_log(script_filename,script_PID,2,"清除saves文件夹的所有文件......")
                                        print("删除文件夹......")
                                        rmdir("saves\\")
                                        print("重新创建文件夹......")
                                        mkdir("saves\\",0o777)            
                                        write_textfile("saves\\removed",f"在{time.time()} ({get_time()}) 在开发者选项中清除过一次")                                
                                        pause("完成！（按任意键继续）")
                                    else:
                                        pause("已取消......（按任意键继续）")

                                elif inputmsg == "4":
                                    print("接下来将会清除backup文件夹里面的所有文件。")
                                    print("要继续吗？（输入yes继续，其他取消）")
                                    if choose() == 1:
                                        write_log(script_filename,script_PID,2,"清除backups文件夹的所有文件......")
                                        print("删除文件夹......")
                                        rmdir("backups\\")
                                        print("重新创建文件夹......")
                                        mkdir("backups\\",0o777)      
                                        write_textfile("backups\\removed",f"在{time.time()} ({get_time()}) 在开发者选项中清除过一次")                                      
                                        pause("完成！（按任意键继续）")
                                    else:
                                        pause("已取消......（按任意键继续）")
                                
                                elif inputmsg == "5":
                                    print("接下来将会清除cache文件夹里面的所有文件。")
                                    print("这可能会导致另一个正在运行的工具箱进程导致未知错误。")
                                    print("要继续吗？（输入yes继续，其他取消）")
                                    if choose() == 1:
                                        write_log(script_filename,script_PID,2,"清除cache文件夹的所有文件......")
                                        print("删除文件夹......")
                                        rmdir(f"{cache_path}\\")
                                        print("重新创建文件夹......")
                                        mkdir(f"{cache_path}\\",0o777)               
                                        write_textfile(f"{cache_path}\\removed",f"在{time.time()} ({get_time()}) 在开发者选项中清除过一次")                     
                                        pause("完成！（按任意键继续）")
                                    else:
                                        pause("已取消......（按任意键继续）")

                                elif inputmsg == "6":
                                    show_msgbox("警告","""此功能比较危险，如果在不能确定文件齐全的情况下更新文件列表会导致无法校验文件。
    要继续吗？（输入yes继续，其他返回上级）""",clearscreen=False)
                                    if choose() == 1:
                                        full_file_list:list = []
                                        cwd_len = len(current_directory)
                                        print("更新中......")
                                        write_log(script_filename,script_PID,2,"开始更新长文件列表......")
                                        time.sleep(0.4)
                                        def update_fullfilelist(path:str):
                                            return_list = []
                                            print(f"更新列表：{path}")
                                            output:str = run_command(f"dir {path} /s /b",encodingtype="gbk",silentmode=True)
                                            for file in output.splitlines():
                                                file = file[cwd_len+1:]
                                                return_list.append(file)
                                            return return_list

                                        full_file_list += update_fullfilelist(f"{data_path}\\*.txt")
                                        full_file_list += update_fullfilelist(f"{data_path}\\others\\*")
                                        full_file_list += update_fullfilelist(f"{data_setting_path}\\*.txt")
                                        full_file_list += update_fullfilelist(f"{data_path}\\defaultsettings_batversion\\*.txt")
                                        full_file_list += update_fullfilelist("systrace\\*")
                                        full_file_list += update_fullfilelist("magisk\\*")
                                        full_file_list += update_fullfilelist("firmware\*")
                                        full_file_list += update_fullfilelist("edxposed\\*")
                                        full_file_list += update_fullfilelist("xtcdecrypter\\*")
                                        print("更新列表：*")
                                        full_file_list += run_command("@echo off&for %i in (*) do echo %i","gbk",silentmode=True).splitlines()
                                        full_file_list_str = ""
                                        for file in full_file_list:
                                            full_file_list_str += f"{file}\n"
                                        os.remove(f"{data_path}\\file_list_full.txt")
                                        write_textfile(f"{data_path}\\file_list_full.txt",full_file_list_str,"gbk")
                                        pause("完成！（按任意键继续）")
                                        continue

                                    else:
                                        pause("已取消......（按任意键继续）")
                                        


                        elif inputmsg == "12":
                            print("读取拓展包列表......")
                            write_log(script_filename,script_PID,1,"读取拓展包列表......")
                            extensions = {}
                            extension_count = 0
                            extension_file_list:list = []
                            extension_file_list += run_command(f"@echo off&for %i in ({extension_path}\\*) do echo %i","gbk",silentmode=True).splitlines()
                            write_log(script_filename,script_PID,1,f"拓展包列表：\n{extension_file_list}")
                            for extension_filename in extension_file_list:
                                extension_count += 1
                                extension_id = ""
                                if len(str(extension_filename).split(".")) == 1:
                                    extension_id = extension_filename[len(extension_path)+1:]
                                else:
                                    loop = 0
                                    for extension_name_split in str(extension_filename).split("."):
                                        loop += 1
                                        if loop != len(str(extension_filename).split(".")):
                                            extension_id += extension_name_split
                                    extension_id = extension_id[len(extension_path)+1:]
                                
                                extensions[extension_count] = script.items.extension_pack(extension_id,extension_count,f"{extension_filename}")
                            while True:
                                extension_names:dict = {}
                                extension_name_count = 0
                                for extension in dict(extensions).values():
                                    extension_name_count += 1
                                    extension_names[extension_name_count] = extension.name

                                load_functionmenu("拓展包","这些是已经正确安装的拓展包","要对哪一个进行操作？",extension_names)
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))
                                if inputmsg == "0":
                                    break
                                try:
                                    selected_extension:script.items.extension_pack = extensions[int(inputmsg)]
                                except:
                                    pause(f"没有找到代号为[{inputmsg}]的拓展包......（按任意键继续）")
                                    continue
                                print("-------------------------")
                                write_log(script_filename,script_PID,1,f"选择的拓展包：{selected_extension.name}")
                                print(f"已选择的拓展包：{selected_extension.name}")
                                print("要对它做什么吗？")
                                try:
                                    if selected_extension.start_mode not in (1,2,3):
                                        selected_extension.start_mode = 0
                                except:
                                    selected_extension.start_mode = 0
                                if selected_extension.start_mode != 3:
                                    if selected_extension.start_mode != 1:
                                        print("1.在当前窗口中执行")
                                    else:
                                        print("（本拓展包禁止在窗口内启动）")
                                    if selected_extension.start_mode != 2:
                                        print("2.在新窗口中执行")
                                    else:
                                        print("（本拓展包禁止在新窗口中启动）")
                                else:
                                    print("（本拓展包禁止被启动）")
                                print("3.查看该拓展包的信息")
                                print("注：输入0可以返回上一级")
                                write_log(script_filename,script_PID,0,"请求用户输入......")
                                inputmsg = input("你的选项：")
                                write_log(script_filename,script_PID,0,"用户输入了[%s]。"%(inputmsg))

                                if inputmsg == "0":
                                    break
                                
                                elif inputmsg == "1" and selected_extension.start_mode != 1:
                                    selected_extension.exec_inwindow()
                                    pause("完成！（按任意键继续）")

                                elif inputmsg == "2" and selected_extension.start_mode != 2:
                                    selected_extension.exec_outwindow()
                                    pause("完成！（按任意键继续）")
                                
                                elif inputmsg == "3":
                                    print("---------------------------------")
                                    print(f"拓展包名称：{selected_extension.name}")
                                    print(f"对应文件名：{selected_extension.path}")
                                    print(f"作者：{selected_extension.author}")
                                    print(f"版本：{selected_extension.version_name}")
                                    if selected_extension.start_mode == 1:print("拓展包禁止在窗口内启动")
                                    if selected_extension.start_mode == 2:print("拓展包禁止在窗口外启动")
                                    if selected_extension.start_mode == 3:print("拓展包禁止被启动（装饰品？）")
                                    print(f"描述：\n\t{selected_extension.description}")
                                    print()
                                    print_data:dict = selected_extension.data
                                    try:
                                        del print_data["name"]
                                        del print_data["author"]
                                        del print_data["version"]
                                        del print_data["description"]
                                        del print_data["force_start_mode"]
                                    except:
                                        pass
                                    if print_data == {}:print_data = "无"
                                    print(f"其他附带数据：\n\t{print_data}")
                                    print("---------------------------------")
                                    pause()
                                    continue

                                else:
                                    pause("你貌似输错了......按任意键返回菜单")
                                    continue


                        elif inputmsg == "13":
                            pause("懒得做了，反正也没有人用（按任意键继续）")
                            continue

                        elif inputmsg == "14":
                            crazy_style = random.randint(1,4)
                            
                            if crazy_style == 1:
                                os.system("start https://www.bilibili.com/video/BV1GJ411x7h7/?spm_id_from=333.337.search-card.all.click")
                                exit(114514)
                            
                            elif crazy_style == 2:
                                write_textfile(f"{cache_path}\\msgbox_crazy.vbs","msgbox \"唯独你没懂\",32,\"wdnmd\"")
                                for __count in range(random.randint(15,25)):
                                    os.system(f"start {cache_path}\\msgbox_crazy.vbs")
                            
                            elif crazy_style == 3:
                                for __count in range(random.randint(1919,8100)):
                                    print(random_string_generator(strlen=40))
                                exit(114514)
                                
                            elif crazy_style == 4:
                                    play_note(6,1,500)
                                    play_note(6,-2,200)
                                    play_note(5,-2,200)
                                    play_note(5,1,500)

                            exit(1919810)

                        else:
                            pause("你貌似输错了......按任意键返回菜单")
                            continue


                
                elif inputmsg == "8":
                    write_log(script_filename,script_PID,1,"但是我没做功能8")
                    print("不错的想法，但我还没打算做功能8（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "0116":
                    write_log(script_filename,script_PID,1,"十三怀旧的生日！")
                    print("十三怀旧的生日欸（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "116":
                    write_log(script_filename,script_PID,1,"十三怀旧的生日！")
                    print("十三怀旧的生日欸（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "0818":
                    write_log(script_filename,script_PID,1,"SB1.0的生日！")
                    print("SB1.0的生日欸（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "818":
                    write_log(script_filename,script_PID,1,"SB1.0的生日！")
                    print("SB1.0的生日欸（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "0911":
                    write_log(script_filename,script_PID,1,"真的啥也不是啊的生日！")
                    print("真的啥也不是啊的生日欸（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "911":
                    write_log(script_filename,script_PID,1,"真的啥也不是啊的生日！")
                    print("真的啥也不是啊的生日欸（按任意键返回菜单）")
                    pause(False)
                
                elif inputmsg == "114":
                    write_log(script_filename,script_PID,1,"恶臭的数字")
                    print("恶臭的数字（按任意键返回菜单）")
                    pause(False)
                            
                elif inputmsg == "1145":
                    write_log(script_filename,script_PID,1,"恶臭的数字")
                    print("恶臭的数字（按任意键返回菜单）")
                    pause(False)
                    
                
                elif inputmsg == "11451":
                    write_log(script_filename,script_PID,1,"恶臭的数字")
                    print("恶臭的数字（按任意键返回菜单）")
                    pause(False)
                    
                
                elif inputmsg == "114514":
                    write_log(script_filename,script_PID,1,"恶臭的数字")
                    print("恶臭的数字（按任意键返回菜单）")
                    pause(False)
                    
                
                elif inputmsg == "1919810":
                    write_log(script_filename,script_PID,1,"恶臭的数字")
                    print("恶臭的数字（按任意键返回菜单）")
                    pause(False)
                    
                
                elif inputmsg == "1145141919810":
                    write_log(script_filename,script_PID,1,"恶臭的数字")
                    print("恶臭的数字（按任意键返回菜单）")
                    pause(False)
                    
                
                elif inputmsg == "15074880378":
                    write_log(script_filename,script_PID,1,"坤哥的电话！")
                    print("LL坤Gie的电话（按任意键返回菜单）")
                    pause(False)
                    
                elif inputmsg.upper() == "TODAY":
                    write_log(script_filename,script_PID,1,"展示今天的日期")
                    print("今天是%d月%d日，"%(localtime.tm_mon,localtime.tm_mday),end="")
                    if (localtime.tm_mon,localtime.tm_mday) == (1,16):
                        write_log(script_filename,script_PID,1,"今天是十三怀旧的生日！")
                        print("是十三怀旧的生日！",end="")
                    elif (localtime.tm_mon,localtime.tm_mday) == (8,18):
                        write_log(script_filename,script_PID,1,"今天是SB1.0的生日！")
                        print("是SB1.0的生日！",end="")
                    elif (localtime.tm_mon,localtime.tm_mday) == (9,11):
                        write_log(script_filename,script_PID,1,"今天是真的啥也不是啊的生日！")
                        print("是真的啥也不是啊的生日！",end="")
                    else:
                        write_log(script_filename,script_PID,1,"今天一如既往地美好？")
                        print("祝你今天过得开心！",end="")
                    
                    pause(True)
                    
                
                elif inputmsg.upper() == "WJJ":
                    print("我们亲爱的语文老师（按任意键爆炸）")
                    if noflashlight == False: print("将会有费眼睛的闪光，建议按按键之后立刻背过身去（bushi)")
                    pause(showtext=False)
                    write_log(script_filename,script_PID,4,"由于某种不可抗因素（亲爱的王老师），程序爆炸了......")
                    print("你停下来看到了这段文字，这使我充满了决心")
                    for __count in range(100):
                        time.sleep(0.01)
                        if noflashlight == False:subp.run("color %s"%random_string_generator(strlen=2),shell=True)
                        print(random_string_generator(strlen=windowcharwidth))
                    exit(11451)
                        
                else:
                        input_error_times += 1
                        write_log(script_filename,script_PID,1,"用户输入错误，将输入错误的次数+1（当前为%d）"%input_error_times)
                        if input_error_times <= 20:
                            print("你貌似输错了......按任意键返回菜单")
                        else:
                            print("你没事吧......你已经连续输错%d次了"%(input_error_times))
                        pause(showtext=False)
                        continue
                    
                input_error_times = 0  
                write_log(script_filename,script_PID,1,"将输入错误的次数重置为0")


    except: # 当程序爆炸时：

        try:
            write_log(script_filename,script_PID,3,"程序爆炸了！")
            exception_full_traceback = ""
            if str(type(sys.exc_info()[1])).split("'")[1] in support_error_desc.keys():
                exception_display_short_type = str(type(sys.exc_info()[1])).split("'")[1]+"\n   "+support_error_desc[str(type(sys.exc_info()[1])).split("'")[1]]
            else:
                exception_display_short_type = "未知错误："+str(type(sys.exc_info()[1])).split("'")[1]
            if str(sys.exc_info()[1]).isspace() or str(sys.exc_info()[1]) == "":
                exception_display_short_info = "（暂无详细信息）"      
            else:
                exception_display_short_info = str(sys.exc_info()[1])

            for line in traceback.format_exc().splitlines():
                exception_full_traceback += "  %s\n"%line
            show_fatalerror("script","脚本内部发生了亿点点错误：\n  %s:\n     %s\n详细：\n%s"%
                            (exception_display_short_type,
                            exception_display_short_info,exception_full_traceback[0:-1]),False)
            
            time.sleep(1)
            pause("（按任意键退出）")

        
        except:

            try:
                write_log(script_filename,script_PID,3,"程序又一次爆炸了！")
                show_msgbox("","跟你讲个很抽象的事情，在显示错误的时候又出现错误了",clearscreen=False)
                exception_full_traceback = ""
                if str(type(sys.exc_info()[1])).split("'")[1] in support_error_desc.keys():
                    exception_display_short_type = str(type(sys.exc_info()[1])).split("'")[1]+"\n   "+support_error_desc[str(type(sys.exc_info()[1])).split("'")[1]]
                else:
                    exception_display_short_type = "未知错误："+str(type(sys.exc_info()[1])).split("'")[1]
                if str(sys.exc_info()[1]).isspace() or str(sys.exc_info()[1]) == "":
                    exception_display_short_info = "（暂无详细信息）"      
                else:
                    exception_display_short_info = str(sys.exc_info()[1])

                for line in traceback.format_exc().splitlines():
                    exception_full_traceback += "  %s\n"%line
                print("脚本内部又一次发生了错误：\n  %s:\n     %s"%
                                (exception_display_short_type,
                                exception_display_short_info))
                time.sleep(1)
                pause("（按任意键退出）")

                
            except KeyboardInterrupt:
                try:
                    write_log(script_filename,script_PID,1,"用户又一次按下了ctrl+c")
                    print("你别按ctrl+c了，马上就退了（3秒）")
                    time.sleep(3)

                except KeyboardInterrupt:
                    write_log(script_filename,script_PID,1,"用户又x2一次按下了ctrl+c")
                    try:
                        for __count in range(10):
                            print("。",end="")
                            time.sleep(0.2)
                        print()
                        print("溜了")
                        time.sleep(1)

                    except KeyboardInterrupt:
                        write_log(script_filename,script_PID,1,"用户又x3一次按下了ctrl+c")
                        pause("获得成就：批处理终结战神（按任意键退出）")
        finally:
            write_log(script_filename,script_PID,3,"我先润了，晚安玛卡巴卡")
            raise

