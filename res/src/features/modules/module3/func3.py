from src.init_utils import *
from src.features.modules.module4.func6 import to_human_readable_size
class Partition(NamedTuple):
    name:str
    startLBA:int
    sizeInLBA:int


def get_gpt(port:str="COM3") -> List[Partition]:
    status, output = run_command(f"emmcdl -p {port} -f {COMMON_MBN_PATH} -gpt",return_type="statusoutput",show_output=False,encoding="utf-8")
    if status:
        console.print(err_color+"获取分区表失败...")
        try:
            console.print(err_color+output.strip().splitlines()[-1])
        except:
            pass
        return []
    return_list = []
    try:
        for line in output.splitlines():
            if "Partition Name:" in line:
                l_new = line.split("Partition Name: ")[1].strip()
                name = l_new.split(" ")[0]
                l_new = l_new.split("Start LBA: ")[1].strip()
                start = int(l_new.split(" ")[0])
                l_new = l_new.split("Size in LBA: ")[1].strip()
                size = int(l_new.split(" ")[0])

                return_list.append(
                    Partition(
                        # 举例： 5. Partition Name: sbl1bak Start LBA: 394264 Size in LBA: 1024
                        name=name,
                        startLBA=start,
                        sizeInLBA=size
                    )
                )
    except:
        console.print(err_color+"获取分区表失败...")
        return []

    return return_list

def extract(list:List[Partition],
            save_path:StrOrBytesPath,
            port:str,
            max_retry:int=3,
            skip_userdata=True) -> int:
    progress.start()
    total_lba = sum([s.sizeInLBA for s in list])
    t = progress.add_task(f"备份分区中...{str(0).rjust(2)}/{len(list)}",total=total_lba)
    processed_partition = 0
    succeed = 0
    retry = 1
    for partition in list:
        processed_partition += 1
        while retry <= 3:
            if partition.name == "userdata" and skip_userdata:
                console.print(tip_color+"由于时间过长设备会重启，将跳过userdata分区的备份")
                break
            console.print(info_color+ \
                          f"备份{value_color}{partition.name}{tip_color} [{to_human_readable_size(partition.sizeInLBA * 512)}]{close_tag*2}" + \
                          (f"{tip_color} (尝试次数 {retry}/{max_retry}){close_tag}") +"...")
            write_bytesfile(save_path+"\\rawprogram0.xml",
                            f"""\t<program  SECTOR_SIZE_IN_BYTES="512" file_sector_offset="0" filename="{partition.name}.img" label="{partition.name}" num_partition_sectors="{partition.sizeInLBA}" physical_partition_number="0" sparse="false" start_sector="{partition.startLBA}"/>\n""".encode("utf-8"),
                            False)
            stat = extract_partition(port,mode=("by_name", partition.name),
                                     output_file=f"{save_path}\\{partition.name}.img",
                                     reset=False,show_progress=True)
            if stat:
                console.print(err_color+f"备份{partition.name}失败...")
                retry += 1
            else:
                succeed += 1
                retry = 1
                break
        if retry >= 3:
            console.print(err_color+"备份失败！")
            return succeed
        
        progress.update(t,
                        description=f"备份分区中...{str(processed_partition).rjust(2)}/{len(list)}",
                        advance=partition.sizeInLBA)
    progress.remove_task(t)
    progress.stop()
    return succeed



def main():
    extract_mode = list_prompt("请选择提取模式: ", [Choice("只提取userdata", 1), Choice("提取除了userdata以外的所有分区", 2), Choice("提取所有分区", 3)]).data
    mode = wait_for_device(mode="any")
    if mode == "adb":
        save_path = input_prompt("请输入保存的路径: ",default_text=F"{BACKUP_PATH}\\partitions_bak\\{getprop('ro.product.model')}_{get_saving_name()}\\")
        console.print(info_color+"重启至edl...")
        run_command("adb reboot edl")
        wait_for_device(mode="edl")
    elif mode == "edl":
        save_path = input_prompt("请输入保存的路径: ",default_text=F"{BACKUP_PATH}\\partitions_bak\\edldev_{get_saving_name()}\\")
    else:
        console.print(err_color+"请重启到edl/正常模式再使用此功能...")
        pause()
        return
    if not exist(save_path):md(save_path)
    
    console.print(tip_color+"当前连接设备：",end="")
    port = between(run_command("lsusb"),"(",")",not_found=None)
    if port is None:
        console.print(err_color+"获取端口失败...")
        return
    console.print(info_color+"端口："+value_color+port)
    console.print(info_color+"获取分区表...")
    gpt = get_gpt(port)
    if gpt == []:
        console.print(warn_color+"获取分区表失败/分区表长度为0？")
        pause()
        return

    # console.print(info_color+"为防止中途重启，先提取一个rpm再刷回去")
    # console.print(info_color+"提取rpm...")
    # extract_partition(port, mode=("by_name", "rpm"), output_file=CACHE_PATH + "\\rpm.mbn", reset=False)
    # console.print(info_color+"刷入rpm...")
    # res = [[114514]]
    # while all(res[0]):  # 如果没有一个成功的就接着刷
    #     flash_partition(port, mode=[("rpm", CACHE_PATH + "\\rpm.mbn")], reset=False)

    if (extract_mode == 1):
        extract(["userdata"], save_path, port, skip_userdata=False)
    elif (extract_mode == 2):
        extract([pt for pt in gpt if pt != "userdata"], save_path, port, skip_userdata=False)
    elif (extract_mode == 3):
        extract(gpt, save_path, port, skip_userdata=False)
    else:
        console.print(err_color+"请输入正确的模式...")
        pause()
    write_bytesfile(save_path+"\\rawprogram0.xml","</data>\n".encode("utf-8"),False)
    
    console.print(info_color+"重启设备...")
    run_command(rf"fh_loader --port=\\.\{port} --noprompt --reset",encoding="gbk",show_output=False)
    console.print(success_color+"执行完成！")
    progress.stop()
    pause()
