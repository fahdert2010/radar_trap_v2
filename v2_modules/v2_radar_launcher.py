#!/usr/bin/env python3
import subprocess
import os

def launch_permanent_radar_windows(ip, target_port, output_prefix, ssh_exec, alias, mode):
    """
    [🔷 موديول 5 منفصل - نسخة الأتمتة الصخرية المطلقة V2.0]:
    إجبار تيرمنال الأيردومب على الانبثاق والولادة حياً بصفر صلاحيات sudo وبأعلى استقرار شبكي لضمان تشييد الـ CSV
    """
    target_dir = os.path.dirname(output_prefix)
    os.makedirs(target_dir, exist_ok=True)
    
    # [✔️] التلقيم المباشر النقي: الغاء الـ sudo الصادم لمنع انغلاق التابات أوتوماتيكياً رغماً عن البيئة
    airodump_direct_cmd = f"airodump-ng {ip}:{target_port} --write {output_prefix} --output-format csv"
    
    full_cmd = (
        f"terminator --title='📡 رادار القراءة والأهداف V2.0 - الجهاز: {alias} ({mode})' "
        f"-e 'bash -c \"{airodump_direct_cmd}; exec zsh\"' "
        f"--new-tab -e 'bash -c \"watch -n1 {ssh_exec} \\\"ps | grep aireplay | grep -v grep\\\"\"' &"
    )
    subprocess.run(full_cmd, shell=True)
