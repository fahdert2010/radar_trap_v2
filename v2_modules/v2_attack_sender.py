#!/usr/bin/env python3
import subprocess
import os
import sys
import time

BASE_DIR = "/home/kali/534C_v2"
QUEUE_FILE = os.path.join(BASE_DIR, "HYB534", "attack_queue.sh")

def start_military_injector(ssh_exec):
    """
    [🔷 موديول 7 منفصل تماماً - النسخة الصخرية المنقاة]: 
    حلقة استماع فائقة الحصانة لقضم خزان الأكواد وقذفه بالـ SSH الموازي دون انقطاع
    """
    G_SOFT = "\033[38;5;150m"; R_SOFT = "\033[38;5;167m"; D_GRAY = "\033[38;5;244m"; RESET = "\033[0m"
    
    print(G_SOFT + "🚀 [ محرك القذف المعزول المستقل للإصدار الثاني V2.0 - حي ومنضبط ]" + RESET)
    print(D_GRAY + f" [*] الالتزام بالاستماع الصامت للملف الحركي: {QUEUE_FILE}" + RESET)
    print(D_GRAY + "━"*75 + RESET)
    
    executed_commands_lines = set()
    
    # حلقة حماية ذكية لانتظار تشييد الملف من طرف المحلل الرئيسي
    while not os.path.exists(QUEUE_FILE):
        sys.stdout.write(f"\r{D_GRAY} ⚙️  بانتظار قيام موديول الحارس بحقن أول طلقة بالملف... \033[0m")
        sys.stdout.flush()
        time.sleep(1)
    print(G_SOFT + "\n [✔️] تم رصد ولادة السكربت الموازن! محرك الإطلاق يقفل على الأهداف حياً...\n" + RESET)

    try:
        while True:
            if os.path.exists(QUEUE_FILE):
                try:
                    with open(QUEUE_FILE, "r", encoding="utf-8", errors="ignore") as f:
                        for line in f:
                            line = line.strip()
                            if not line or line.startswith("#") or line.startswith("!"): continue
                            
                            if line not in executed_commands_lines:
                                executed_commands_lines.add(line)
                                
                                # تجريد الأوامر الصافية عن التعليقات النصية
                                clean_cmd = line.split("#")[0].strip()
                                ssid_note = line.split("#")[1].strip() if "#" in line else "[Unknown SSID]"
                                
                                print(f"{G_SOFT} [🎯 طلقة حية قذفت للأكسس]: {ssid_note} {RESET}")
                                print(f"{D_GRAY}      └──> [قذف SSH موازي للخلفية]: {clean_cmd}{RESET}")
                                
                                # حقن معالج الأكسس بالـ Popen المعزول والصامد للأبد (بدون -r وبحروف كبيرة)
                                subprocess.Popen(f"{ssh_exec} \"{clean_cmd}\"", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
                except:
                    pass
            time.sleep(0.2)
    except KeyboardInterrupt:
        print(R_SOFT + "\n[💡] تم إيقاف محرك القذف المستقل بسلام." + RESET)

if __name__ == "__main__":
    import sqlite3, base64
    db_p = "/home/kali/534C/routers_system.db"
    if not os.path.exists(db_p): print("[-] قاعدة البيانات مفقودة."); sys.exit(1)
    conn = sqlite3.connect(db_p); cur = conn.cursor()
    cur.execute("SELECT username, password, ip FROM routers WHERE id=1"); row = cur.fetchone(); conn.close()
    
    if row:
        user, enc_pass, ip = row
        password = base64.b64decode(enc_pass.encode()).decode()
        ssh = f"sshpass -p {password} ssh -o StrictHostKeyChecking=no -o WarnWeakCrypto=no {user}@{ip}"
        start_military_injector(ssh)
