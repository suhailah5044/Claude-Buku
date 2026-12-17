#!/bin/bash
# Bina + render satu varian: bash pipeline/run_variant.sh N [snap]   (N = 2..5)
# Perlu dalam $SRC: clean_vox.mp4 (decap + suara sahaja, muzik dibuang Demucs htdemucs_ft), a16.wav; model mediapipe dalam $MODEL.
set -e
N=$1; P=$(cd "$(dirname "$0")/.." && pwd)
SRC=${SRC:-/tmp/claude-0/s/068210415519/scratchpad/pksk}; MODEL=${MODEL:-/tmp/claude-0/s/068210415519/scratchpad/models/selfie_multiclass_256x256.tflite}
export PKSK_V=$N
cd $P
python3 pipeline/cutlist.py $SRC/a16.wav | cut -c1-60
python3 pipeline/aroll.py $SRC/clean_vox.mp4 && mv assets/aroll_v$N.mp4 $SRC/aroll_base_v$N.mp4
read LAB BIG END < <(python3 -c "import sys;sys.path.insert(0,'pipeline');from variants import CFG as c;print(c['wall'][0].replace(' ','_'),c['wall'][1].replace(' ','_'),c['end_wall'])")
node pipeline/behind_text.cjs _v$N "${LAB//_/ }" "${BIG//_/ }" "$END"
python3 pipeline/behind.py $SRC/aroll_base_v$N.mp4 $MODEL 2>&1 | grep frames
python3 pipeline/build.py
npx --yes hyperframes@0.9.6 check --json 2>/dev/null | python3 -c "import json,sys;t=sys.stdin.read();d=json.loads(t[t.index('{'):]);print('lint err',d['lint']['errorCount'])"
[ "$2" = snap ] && exit 0
npx --yes hyperframes@0.9.6 render --quality delivery -o $SRC/render/hf_v$N.mp4 > $SRC/render/r_v$N.log 2>&1
python3 pipeline/mux.py $SRC/render/hf_v$N.mp4 final/pksk-2027-v$N.mp4
ffmpeg -v error -i final/pksk-2027-v$N.mp4 -f null - && echo decode-ok
ffmpeg -i final/pksk-2027-v$N.mp4 -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1
