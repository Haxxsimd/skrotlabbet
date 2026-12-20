---
id: b75-hemmaserver
namn: Hemmaserver av delarna i låda E01
status: ide
behover:
  - tagg: pc/moderkort-lga1155
  - tagg: cpu/lga1155
    notering: läs modellen – i5/i7 med VT-d är bäst för Proxmox
  - tagg: minne/ddr3-dimm
    antal: 2
    notering: Dominator kan vara 1,65 V – kolla
  - tagg: kylning/cpu-intel-115x
  - tagg: lagring/sata-ssd
    notering: systemdisk
  - tagg: lagring/hdd-35
    notering: backupdisk
  - tagg: strom/atx-nataggregat
    annars: kop
  - tagg: pc/chassi
    annars: kop
    notering: eller bygg en öppen bänk/hylla
---

Nästan en hel dator ligger redan i E01. Rimliga användningar bredvid X79-maskinen i homelabbet:

- **Proxmox Backup Server** – backup av X79:ans virtuella maskiner till WD-disken.
- **Liten NAS** (TrueNAS/OpenMediaVault) eller en andra Proxmox-nod för tester.

Strömförbrukning i vila: runt 25–35 W utan grafikkort. Sälj HD 6950 – kortet behövs inte om
processorn har inbyggd grafik (alla i3/i5/i7 till LGA1155 utom "F"-varianter, som inte finns där).
