#!/bin/bash
# renders everything the site needs, one heavy job at a time; every step skips what is done
cd "$(dirname "$0")"; mkdir -p ring pano doll look
while pgrep -f "[r]ing.py ../ring" >/dev/null; do sleep 5; done; sleep 3
while pgrep -f "[r]ing.py ../ring" >/dev/null; do sleep 5; done
cd render; for m in day dusk; do python3 ring.py ../ring 1600 1000 12 $m >> ../look/ring_$m.log 2>&1; done
python3 ring.py ../ring 480 300 1 depth > ../look/ring_z.log 2>&1
cd ../home
python3 pano.py ../pano 1280 14 living:day kitchen:day courtyard:day bedroom:day bath:day study:day > ../look/pano1.log 2>&1
for v in 1:0 0:0 1:1 0:1; do python3 doll.py ../doll 1920 1200 14 full $v:day,dusk,lid >> ../look/doll.log 2>&1; done
python3 pano.py ../pano 1280 14 arrival:day roof:day arrival:dusk roof:dusk > ../look/pano2.log 2>&1
python3 pano.py ../pano 1280 14 living:dusk kitchen:dusk courtyard:dusk bedroom:dusk bath:dusk study:dusk > ../look/pano3.log 2>&1
echo finished > look/queue.done; echo finished > ../look/queue.done
# the drone flights: fourteen views to each of the twenty floors, day and dusk, about four hours more
cd ../render; J(){ for f in $@; do echo -n "$f:1,2,3,4,5,6,7,7c,8,9,10,11,12,13,up "; done; }
python3 fly.py ../fly 1040 650 6 day,dusk $(J $(seq 0 19)) > ../look/fly.log 2>&1
cd ..; python3 depth.py; python3 encode.py; python3 fly_encode.py; python3 ring_pack.py; python3 fly_pack.py
