#!/bin/bash
clear
G_SOFT="\033[38;5;150m"; R_SOFT="\033[38;5;167m"; D_GRAY="\033[38;5;244m"; RESET="\033[0m"

echo -e "${G_SOFT}🧪 [ لوحة الاختبار والفرز العتادي للموديولات المنفصلة - الإصدار الثاني V2.0 المحدثة ]${RESET}"
echo -e "${D_GRAY}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
echo -e " اختبار [موديول 1]: فحص زبائن شبكتك المحلية (v2_client_check.py)"
echo -e " اختبار [موديول 2]: إخماد البث وبناء كروت المراقبة (v2_interface_builder.py)"
echo -e " اختبار [موديول 3]: التحقق الصارم من ثبات الكروت (v2_verify_status.py)"
echo -e " اختبار [موديول 4]: فتح نفق خادم البث البعيد 666/777 (v2_tunnel_manager.py)"
echo -e " اختبار [موديول 5]: إطلاق نافذة الأيردومب المرئية (v2_radar_launcher.py)"
echo -e " الخروج من واجهة الفرز اللحظي"
echo -e "${D_GRAY}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${RESET}"
read -p "🔢 اختر الموديول المراد استجوابه واختباره حياً: " opt

# إعداد معطيات الأكسس SIM404 افتراضياً للاختبار السريع بنصوص محمية ومجردة
IP="10.0.4.151"
USER="root"
PASS="fahd733"
RADIO="radio0"
CHANNEL="1"
PORT=666
MODE="2G"
MON_LISTEN="phy0-mon0"
MON_ATTACK="phy0-mon1"

# تصدير المتغير للبيئة لتسهيل قراءته داخل بايثون صامتاً وبدون تداخل اقتباسات
export T_SSH_EXEC="sshpass -p ${PASS} ssh -o StrictHostKeyChecking=no -o WarnWeakCrypto=no ${USER}@${IP}"

case $opt in
    1)
        echo -e "\n${D_GRAY}[*] جاري استدعاء موديول فحص الزبائن استباقياً...${RESET}"
        python3 -c "
import sys
sys.path.append('/home/kali/534C_v2/v2_modules')
import v2_client_check
res = v2_client_check.check_local_clients('$IP', '$USER', '$PASS', '$RADIO', '$MODE')
print('🟢 نتيجة الفحص الصافي (السماح بالتشغيل):', res)
"
        ;;
    2)
        echo -e "\n${D_GRAY}[*] جاري استدعاء موديول إخماد البث وتشييد كروت المراقبة بالـ UCI...${RESET}"
        python3 -c "
import sys, os
sys.path.append('/home/kali/534C_v2/v2_modules')
import v2_interface_builder
v2_interface_builder.build_monitor_interfaces(os.environ['T_SSH_EXEC'], '$RADIO', '$CHANNEL', '$MON_LISTEN', '$MON_ATTACK')
print('🟢 تم إرسال أوامر البناء بنجاح وبدون تداخل اقتباسات.')
"
        ;;
    3)
        echo -e "\n${D_GRAY}[*] جاري استدعاء موديول التحقق الصارم من استقرار الكروت...${RESET}"
        python3 -c "
import sys, os
sys.path.append('/home/kali/534C_v2/v2_modules')
import v2_verify_status
res = v2_verify_status.verify_monitors(os.environ['T_SSH_EXEC'], '$MON_LISTEN', '$MON_ATTACK')
print('🟢 حالة استقرار كروت المراقبة بالنواة حياً:', res)
"
        ;;
    4)
        echo -e "\n${D_GRAY}[*] جاري استدعاء موديول فتح النفق البعيد وصدم المنفذ $PORT...${RESET}"
        python3 -c "
import sys, os
sys.path.append('/home/kali/534C_v2/v2_core')
import v2_tunnel_manager
v2_tunnel_manager.open_airserv_tunnel(os.environ['T_SSH_EXEC'], '$CHANNEL', '$MON_LISTEN', $PORT)
print('🟢 تم إرسال أمر تشغيل خادم البث البعيد بالخلفية.')
"
        ;;
    5)
        echo -e "\n${D_GRAY}[*] جاري استدعاء موديول إطلاق تابات الأيردومب المرئية...${RESET}"
        python3 -c "
import sys, os
sys.path.append('/home/kali/534C_v2/v2_modules')
import v2_radar_launcher
v2_radar_launcher.launch_permanent_radar_windows('$IP', $PORT, '/home/kali/534C_v2/Fahd_Debug/test', os.environ['T_SSH_EXEC'], 'TEST_AP', '$MODE')
print('🟢 تم إرسال أمر تشغيل نافذة الأيردومب للـ Terminator.')
"
        ;;
    *)
        echo "[-] خروج."
        ;;
esac
