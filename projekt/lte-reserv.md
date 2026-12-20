---
id: lte-reserv
namn: LTE-reservlina för homelabbet
status: ide
behover:
  - tagg: natverk/lte-usb
  - tagg: natverk/data-sim
    annars: kop
    notering: billigt data-SIM (kontantkort) räcker
---

Huawei E3276 i en Linux-burk eller router (OpenWrt) som failover när bredbandet går ner.
Samma typ av pyssel som ZTE-routern: kolla operatörslås och firmware-läge (HiLink eller stick)
först. `usb_modeswitch` och ModemManager sköter resten på Linux.
