import subprocess
import time

def build_monitor_interfaces(ssh_exec, target_radio, target_channel, mon_listen, mon_attack):
    """دالة منفصلة تماماً في ملف مخصص: إخماد بث الـ AP وبناء الواجهات المزدوجة في لقطة UCI واحدة"""
    cmd_get_sections = "uci show wireless | grep '=wifi-iface' | cut -d'.' -f2 | cut -d'=' -f1"
    res = subprocess.run(f"{ssh_exec} \"{cmd_get_sections}\"", shell=True, stdout=subprocess.PIPE, text=True)
    
    uci_cleanup_cmds = []
    for iface in res.stdout.splitlines():
        iface = iface.strip()
        if not iface: continue
        chk = subprocess.run(f"{ssh_exec} \"uci get wireless.{iface}.device 2>/dev/null; uci get wireless.{iface}.mode 2>/dev/null\"", shell=True, stdout=subprocess.PIPE, text=True)
        chk_lines = chk.stdout.splitlines()
        if len(chk_lines) >= 2 and chk_lines[0] == target_radio:
            if chk_lines[1] in ["ap", ""]: uci_cleanup_cmds.append(f"uci set wireless.{iface}.disabled='1'")
            elif chk_lines[1] == "monitor": uci_cleanup_cmds.append(f"uci delete wireless.{iface}")

    build_cmd = (
        "; ".join(uci_cleanup_cmds) + "; "
        f"uci add wireless wifi-iface; uci set wireless.@wifi-iface[-1].device='{target_radio}'; uci set wireless.@wifi-iface[-1].mode='monitor'; uci set wireless.@wifi-iface[-1].ifname='{mon_listen}'; uci set wireless.@wifi-iface[-1].disabled='0'; "
        f"uci add wireless wifi-iface; uci set wireless.@wifi-iface[-1].device='{target_radio}'; uci set wireless.@wifi-iface[-1].mode='monitor'; uci set wireless.@wifi-iface[-1].ifname='{mon_attack}'; uci set wireless.@wifi-iface[-1].disabled='0'; "
        f"uci set wireless.{target_radio}.channel='{target_channel}'; uci commit wireless; wifi reload"
    )
    subprocess.run(f"{ssh_exec} \"{build_cmd}\"", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(6)
