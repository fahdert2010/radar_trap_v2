#!/usr/bin/env python3
import subprocess
import os
import sys
import time

BASE_DIR = "/home/kali/534C_v2"

def start_v3_injector_engine(alias, ssh_exec):
    """
    [🔷 موديول دالة قذف V3 المحدث ديناميكياً]: ملاحقة وقضم ملف طابور الأوامر 
    التابع للجهاز الحالي حصرًا وبأعلى سرعة تزامن (0.05 ثانية) بالـ SSH الموازي
    """
    G_SOFT = "\033[38;5;150m"; R_SOFT = "\033[38;5;167m"; D_GRAY = "\033[38;5;244m"; RESET = "\033[0m"
    clean_alias = str(alias).strip().replace(" ", "_")
    
    # [✔️] التوطين الحركي الصارم: مطابقة المسار تلقائياً مع المجلد الفعلي للجهاز المختار حالياً من قاعدة البيانات
    strike_file = os.path.join(BASE_DIR, clean_alias, "v3_strike_list.sh")
    
    print(G_SOFT + f"🚀 [ محرك قاذف الإصدار الثالث V3.0.0 - نشط وديناميكي بالكامل ]" + RESET)
    print(D_GRAY + f" [*] الملاحقة والقضم الصامت لملف القذائف الحية: {strike_file}" + RESET)
    print(D_GRAY + "━"*85 + RESET)
    
    executed_lines = set()
    
    # حلقة انتظار ذكية ومرنة لولادة الملف بداخل المجلد الصحيح
    while not os.path.exists(strike_file):
        sys.stdout.write(f"\r{D_GRAY} ⚙️  بانتظار قيام موديول الحاصد بضخ أول ذخيرة جراحية بملف الهجوم الحالي... \033[0m")
        sys.stdout.flush()
        time.sleep(1)
        
    print(G_SOFT + f"\n\n [✔️] تم اقتناص السكربت الموازن للأكسس [ {alias} ] بنجاح! بدء القذف الصاعق حياً...\n" + RESET)

    try:
        while True:
            if os.path.exists(strike_file):
                try:
                    with open(strike_file, "r", encoding="utf-8", errors="ignore") as f:
                        for line in f:
                            line = line.strip()
                            if not line or line.startswith("#") or line.startswith("!"): continue
                            
                            if line not in executed_lines:
                                executed_lines.add(line)
                                
                                # تجريد الأوامر الصافية بالـ upper لمطابقة ميكرو-كود معالج جهازك حتماً
                                clean_cmd = line.split("#").strip()
                                ssid_note = line.split("#").strip() if "#" in line else "[Target Station]"
                                
                                print(f"{G_SOFT} [🎯 قذيفة فصل جراحية انطلقت]: {ssid_note} {RESET}")
                                print(f"{D_GRAY}      └──> [حقن SSH عتادي موازي]: {clean_cmd}{RESET}")
                                
                                # القذف الموازي المستقل بالـ Popen المعزول وبصيغتك القياسية الصافية الناجحة 100% عتادياً
                                subprocess.Popen(f"{ssh_exec} \"{clean_cmd}\"", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True)
                except:
                    pass
            # معدل قضم خاطف فوري (كل 0.05 ثانية) لامتصاص وحقن العمليات فوراً بالـ ps
            time.sleep(0.05)
    except KeyboardInterrupt:
        print(R_SOFT + "\n[💡] تم إيقاف محرك قاذف الإصدار الثالث بسلام." + RESET)

if __name__ == "__main__":
    db_p = "/home/kali/534C/routers_system.db"
    if not os.path.exists(db_p): print("[-] قاعدة البيانات مفقودة."); sys.exit(1)
    
    # استعراض وتأكيد المزامنة مع قاعدة البيانات الحية
    conn = sqlite3.connect(db_p); cur = conn.cursor()
    cur.execute("SELECT id, alias, ip, username, password FROM routers"); rows = cur.fetchall(); conn.close()
    
    print("="*85)
    for r in rows:
        print(f" [{r}] جهاز: {r:<15} | الآيبي: {r:<15}")
    print("="*85)
    
    rid = input("\033[38;5;150m 🔢 أدخل نفس ID الجهاز المختار في اللوحة المركزية لتوجيه القاذف إليه ديناميكياً: \033[0m").strip()
    target_row = None
    for r in rows:
        if str(r) == rid:
            target_row = r; break
            
    if not target_row: print("[-] جهاز غير موجود."); sys.exit(1)
    
    r_id, alias, ip, user, enc_pass = target_row
    password = base64.b64decode(enc_pass.encode()).decode()
    
    # بناء سطر الـ SSH الملقم بالـ Control Multiplexing المشترك لمزامنة القذف والفتح المتوازي بصفر تأخير
    ssh_base = f"sshpass -p '{password}' ssh -o StrictHostKeyChecking=no -o WarnWeakCrypto=no"
    ssh = f"{ssh_base} -o ControlMaster=auto -o ControlPath=/tmp/ssh_mux_%h_%p_%r -o ControlPersist=10m {user}@{ip}"
    
    start_v3_injector_engine(alias, ssh)
