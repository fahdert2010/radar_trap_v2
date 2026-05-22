import subprocess
import os

def check_local_clients(ip, user, password, target_radio, mode):
    """دالة منفصلة تماماً في ملف مخصص: فحص وجود زبائن على شبكتك؛ تعود بـ True كأمر سماح إذا كانت نظيفة"""
    ssh_base = f"sshpass -p '{password}' ssh -o StrictHostKeyChecking=no -o WarnWeakCrypto=no {user}@{ip}"
    try:
        cmd = "for iface in $(iw dev | grep Interface | cut -d' ' -f2); do echo \"Interface: $iface\"; iw dev $iface station dump 2>/dev/null | grep Station; done"
        res = subprocess.run(f"{ssh_base} \"{cmd}\"", shell=True, stdout=subprocess.PIPE, text=True, timeout=10)
        
        my_clients_count = 0
        current_iface = ""
        for line in res.stdout.splitlines():
            if "Interface:" in line:
                current_iface = line.split()[-1].strip()
            if "Station" in line and ":" in line:
                if mode == "2G" and ("wlan0" in current_iface or "wl0" in current_iface or "phy0" in current_iface):
                    my_clients_count += 1
                elif mode == "5G" and ("wlan1" in current_iface or "wl1" in current_iface or "phy1" in current_iface):
                    my_clients_count += 1
        return True if my_clients_count == 0 else False
    except:
        return True
