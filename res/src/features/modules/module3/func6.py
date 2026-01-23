from src.init_utils import *


SCRIPT_FILE_NAME = f"script:{__name__}"

def main():
    mode = wait_for_device(mode="any")
    if mode == "adb":
        run_command("adb reboot edl")
        wait_for_device(mode="edl")
    wait_for_device(mode="edl")
    md(f"{BACKUP_PATH}\\bootlog_bak\\{get_saving_name()}")
    console.print(info_color+"抓取xtcdata和bootlog...")
    extract_partition(port=between(run_command("lsusb", show_output=False),"(",")"),
                    mode=("by_name", "bootlog"),
                    output_file=f"{BACKUP_PATH}\\bootlog_bak\\{get_saving_name()}\\bootlog.bin",
                    show_info=True,
                    show_progress=True
                    )
    extract_partition(port=between(run_command("lsusb", show_output=False),"(",")"),
                        mode=("by_name", "xtcdata"),
                        output_file=f"{BACKUP_PATH}\\bootlog_bak\\{get_saving_name()}\\xtcdata.bin",
                        show_info=True,
                        show_progress=True

                        )

    pause(success_color + f"完成！（文件存储在{BACKUP_PATH}\\bootlog_bak\\{get_saving_name()}，按任意键继续）")