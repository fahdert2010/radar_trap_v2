import subprocess

def verify_monitors(ssh_exec, mon_listen, mon_attack):
    """دالة منفصلة تماماً في ملف مخصص: التحقق من قيام كروت المراقبة بعملها الفعلي بالنواة"""
    res = subprocess.run(f"{ssh_exec} \"iw dev 2>/dev/null\"", shell=True, stdout=subprocess.PIPE, text=True)
    if (mon_listen in res.stdout) and (mon_attack in res.stdout):
        return True
    return False
