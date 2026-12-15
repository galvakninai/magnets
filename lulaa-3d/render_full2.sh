#!/bin/zsh
# v3 (15/12, continuous camera) Full-quality stairs sequence: phone 1080x1350 then desktop 1920x1080, 64 samples, transparent PNG. Skips frames that exist.
cd /Users/galvaknin/Projects/vaknin-magnets/lulaa-3d
echo "start $(date)" >> render_full2.log
/opt/homebrew/bin/blender -b -P loopseq.py -- $PWD/full2/m stairs 90 64 1080 1350 alpha >> render_full2.log 2>&1
echo "phone done $(date)" >> render_full2.log
/opt/homebrew/bin/blender -b -P loopseq.py -- $PWD/full2/d stairs 90 64 1920 1080 alpha >> render_full2.log 2>&1
echo "desktop done $(date)" >> render_full2.log
