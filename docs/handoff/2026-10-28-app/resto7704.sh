#!/bin/bash
cd /tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/w7704/pruebas
export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome MOTORES=chromium MOTOR=chromium
L=/tmp/claude-0/-home-user-Homecoming/8f4071d8-dc8b-59b7-85e0-6756f5ff21e9/scratchpad/m7704; mkdir -p $L
carril(){ for t in "$@"; do n=$(echo $t | tr '/' '_'); s=$(date +%s); timeout 2400 python3 $t.py > $L/$n.log 2>&1; echo "$n exit=$? $(( $(date +%s)-s ))s" >> $L/resumen.txt; done; }
angosta(){ for t in "$@"; do s=$(date +%s); FONTCONFIG_FILE=$PWD/letra-angosta.conf timeout 2400 python3 $t.py > $L/$t-angosta.log 2>&1; echo "$t-angosta exit=$? $(( $(date +%s)-s ))s" >> $L/resumen.txt; done; }
case "$1" in
 j1) carril tourtest v725test v751test cazatest rtest v7602test v760test; angosta rtest botonestest margenestest v710 tuitest letratest v7703test;;
 j2) carril v760b v761test v764test v765test; angosta v7662test achtest etiquetadtest;;
 j3) carril v7661test v766test w23test zoomtest v7703test v7702test v7701test v770test v7662test invariantes journey onbtest wiztest v710 achtest mathcheck stktest nametest hoytest v727test v729test v734test;;
 j4) carril synctest v740test presupuestocheck presupuestotest syncfix seguridadtest botonestest margenestest campostest letratest v762test v762/tournudge v762/abc762 v763test v763/t11 v763/t14 v763/t14b v763/t15b v763/t16 v763/t17 v764/q24 anillotest;;
 j5) carril cambiartest cuotastest ejemplotest flechatest iniciotest listatest ntest etiquetadtest;;
 j6) carril paso3test primerusotest qtest ttxttest v758test v759test v7601test tuitest v7704test; angosta v7704test;;
esac
echo "FIN-$1" >> $L/resumen.txt
