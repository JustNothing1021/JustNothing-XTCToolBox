import sys
import os
logging = True     # 这个预加载的别删了
# 写给别的开发人员们

# 首先，亻尔 亻门女子
# 整个脚本用的是固定的结构，可能比较死板，但是也不算整个都卡死

# 如果运行过主程序就可以看出那些功能都是从src文件夹里import出来的
# 这个import并不是一般的import，而是用exec函数执行的
# 每一个主界面上显示的我们称之为模块（module），模块中显示的我们称之为功能（function）
# 那么就很简单了，src（source缩写，资源）文件夹里的features（功能）里面的modules文件夹存放的就是模块和功能
# 里面有module1（模块1），里面的__init__.py就是module1的脚本了
# 里面的func1（功能1）就是我们最终执行的了
# 这些东西都是通过exec指令完成的，每一个func都是一个class（Script.Function）
# 定义了之后只需要用已经做好的method: execute() 就可以了

# 那我怎么知道import什么，执行什么呢？
# 看到src\features\modules\__init__.py, 里面有一个常量module_list，存放每个模块/功能的信息
# 截取部分作为例子：

# module_list = {

#     "module1": {                                       # 对应文件夹src\features\modules\module1（对应文件module1下的__init__.py）
#         "namespace": "src.features.modules.module1",                      # 命名空间
#         "imports": "src.features.modules.module1",                        # 需要调用的模块
#         "executes": "src.features.modules.module1.load_menu_prompt()",    # 加载菜单执行的函数
#         "name": "连接/检测设备",                                           # 名字（标题上显示的）
#         "menu_display": "连接和检测设备/备份和恢复",                        # 名字（主界面显示的）
#         "desc": "第一步，也是最最最最基本的一步，就是连接设备了",             # 描述
#         "prompt": "想干些什么？",                                          # 询问内容
#         "tip": "注：这里的校验码不知道靠不靠谱，建议找大佬算",                # 备注
#         "data": 1,                                                         # 标识符，主界面的序号
#         "codepage": 936,                                                   # 切换到此处的代码页
#         "functions": {                                                        # 所有的功能列表
#             "func1": {                                                        # 功能1，对应文件src\features\modules\module1\func1.py
#                 "name": "进行有线连接",                                        # 名称，在菜单上显示
#                 "data": 1,                                                    # 标识符/序号
#                 "desc": "将设备通过数据线与电脑连接",                           # 描述，在说明上会显示
#                 "imports": "src.features.modules.module1.func1",              # 所调用的模块
#                 "executes": "src.features.modules.module1.func1.main()"       # 所执行的函数
#             },
#
#             "func2": {                                                         # 同理，功能2，对应文件src\features\modules\module1\func2.py
#               ...
#             },
#       
#         ...
#         }
#
#     ...
# }

# 就这么简单了
    
# 另外，因为作用域问题，所有真正的全局变量都存在sys.modules["__main__"].__dict__内

try:
    os.chdir(os.path.dirname(os.path.abspath(sys.argv[0])))
except Exception as e:
    print(f"警告：切换工作目录失败：[{type(sys.exc_info()[1]).__name__}]{e}")
    os.system("pause")

import src
import src.boot
import src.features
import src.features.get_started
import src.features.modules
from src.init_utils import *
from src.features.modules import get_module_attr

SCRIPT_FILE_NAME = f"script:{__name__}"

def handle_exception(err_diaplay:str="工具箱出错了！",
                     err_msg:str="作者忘记填写错误信息了！",
                     report_path:str=f"{DATA_PATH}\\crash_report\\crash_{__name__}_{get_saving_name()}.zip"):
    err = False
    try:
        console.print_exception()
    except:
        err = True
    exception_type = type(sys.exc_info()[1]).__name__
    exception_desc = str(sys.exc_info()[1])
    if exception_type in support_error_desc.keys():
        exception_display_short = exception_type+"\n  [#20d010]"+support_error_desc[exception_type]
    else:
        exception_display_short = "（未知错误）"
    if exception_desc == "":
        exception_display_short_info = "（暂无详细信息）"      
    else:
        exception_display_short_info = exception_desc
    console.print("[#c0c010]  错误："+exception_display_short)
    console.print("[#0040c0]  "+exception_display_short_info)
    console.print(err_color+err_diaplay)
    if err:print(err_color+"显示详细信息出错！")
    console.print(info_color+"生成错误报告中...")
    generate_err_report(report_path,
                            SCRIPT_FILE_NAME,
                            description=err_msg)
    pause(f"错误报告生成在了\[{report_path}]，按任意键退出")
    exit(0)


try:
    load_data = src.boot.main()
    set_variables_from_dict(load_data)
except:
    handle_exception("工具箱启动失败了！上面是错误信息","工具箱在启动时失败："+traceback.format_exc())


    

if startedtimes > 1:
    firststart = False
    update_options(options,"add","firststart",False)


try:
    if firststart or startedtimes == 1:
        console.print(info_color+"3秒后进入引导...")
        time.sleep(3)
        src.features.get_started.guide()
except:
    handle_exception("工具箱在进入引导时出现了错误！上面是错误信息","工具箱进行引导时失败："+traceback.format_exc())

try:
    console.print(info_color+"进入主菜单...")
    time.sleep(1.5)
    choice_list = []
    find_module = {}
    for module in src.features.modules.module_list.keys():
        find_module[get_module_attr(module,"data")] = module
        choice_list.append(Choice(str(get_module_attr(module,"data")) + 
                                "." +
                                str(get_module_attr(module,"menu_display")),
                                get_module_attr(module,"data")))
    choice_list.append(Choice("0.退出",0))
    while True:   
        if loadedspecialtips == False:
            display_tip_name = f"a_little_tipmain_{random.randint(1, numberoftips)}"
        else:
            display_tip_name = "a_littel_tip_special"
        main_tip_display = tips[display_tip_name]
        localtime:time.struct_time = time.localtime()
        on_load_mainmenu(_globals=globals(),_locals=locals())
        result = load_mainmemu(features=choice_list,
                    tiptext=main_tip_display,
                    startedtimes=startedtimes)
        if result == 0:
                pause("感谢使用！（按任意键退出）")
                exit(0)
        selected_module = find_module[result]
        try:
            exec(f"import {get_module_attr(selected_module,'imports')}")
            exec(get_module_attr(selected_module,"executes"))
        except:
            console.print(err_color+f"\n错误：执行\"{get_module_attr(selected_module,'name')}\"失败：\n{traceback.format_exc()}")
            pause("出错了！（按任意键继续）")
except:
    handle_exception("工具箱执行失败了！上面是错误信息","工具箱在执行时出错："+traceback.format_exc())