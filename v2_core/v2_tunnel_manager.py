#!/usr/bin/env python3
import subprocess
import time

def open_airserv_tunnel(ssh_exec, target_channel, mon_listen, target_port):
    """
    [🔷 موديول 4 منفصل - نسخة الأتمتة الصخرية المطلقة V2.0]:
    إطلاق مباشر فوري لخادم البث البعيد لامتصاص قفل القنوات، مع حلقة تحقق مرنة لمنع الرسائل الخادعة
    """
    print("  [*] جاري مسح ذاكرة الكاش وتطهير البفر المؤقت لمعالج الأكسس...")
    subprocess.run(f"{ssh_exec} \"sync; echo 3 > /proc/sys/vm/drop_caches\"", shell=True, stdout=subprocess.DEVNULL)
    
    print(f"  [*] جاري قفل الإنعاش وتفعيل خادم البث القياسي على منفذ [{target_port}]...")
    subprocess.run(f"{ssh_exec} \"killall airserv-ng 2>/dev/null; pkill -f airserv_loop 2>/dev/null\"", shell=True, stdout=subprocess.DEVNULL)
    time.sleep(1)
    
    # [✔️] الإنعاش الاستباقي المباشر: قذف السيرفر فوراً في وجه النواة دون انتظار حلقات الـ sleep
    direct_airserv = f"nohup airserv-ng -p {target_port} -c {target_channel} -d {mon_listen} >/dev/null 2>&1 &"
    subprocess.run(f"{ssh_exec} \"{direct_airserv}\"", shell=True, stdout=subprocess.DEVNULL)
    time.sleep(2)
    
    # زرع حارس الـ Loop بالخلفية ليتولى الحراسة المستدامة للأبد بعد النهوض
    loop_airserv_cmd = (
        f"nohup bash -c 'while true; do "
        f"if ! pgrep -x airserv-ng >/dev/null; then "
        f"airserv-ng -p {target_port} -c {target_channel} -d {mon_listen} >/dev/null 2>&1; "
        f"fi; sleep 3; done' >/dev/null 2>&1 &"
    )
    subprocess.run(f"{ssh_exec} \"{loop_airserv_cmd}\"", shell=True, stdout=subprocess.DEVNULL)
    
    # [✔️] حلقة التحقق الذكية: فحص الذاكرة 5 مرات متتالية مع مهلة تزامنية لتأكيد النهوض الفعلي عتادياً
    is_running = False
    for check_lap in range(5):
        time.sleep(1)
        res_verify = subprocess.run(f"{ssh_exec} \"pgrep -x airserv-ng\"", shell=True, stdout=subprocess.PIPE, text=True)
        if len(res_verify.stdout.strip()) > 0:
            is_running = True; break
            
    if is_running:
        print(f"  └── \033[38;5;150m[✔️] تأكيد عسكري حركي: خادم البث البعيد نشط ومستقر عتادياً بالذاكرة على بورت {target_port}.\033[0m")
    else:
        print(f"  └── \033[38;5;167m[❌] فشل عتادي: تأكد من تفعيل كرت المراقبة ومطابقة المعلمات يدوياً!\033[0m")
