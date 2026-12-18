#!/usr/bin/env bash
# Rebuild assets/footage.mp4 from the original shop upload:
#  - removes the "ShopeeVideo @shop" watermark (delogo + feathered blur patch, tools/wm_mask.png)
#  - crops the letterboxed first 9 s to full 9:16
#  - upscales 480x854 -> 1080x1920, light sharpen + grade, drops audio
# Usage: tools/clean_footage.sh original.mp4
set -euo pipefail
cd "$(dirname "$0")/.."
ffmpeg -v error -y -i "$1" -loop 1 -i tools/wm_mask.png -filter_complex "
[0:v]delogo=x=1:y=383:w=156:h=68,split[base][p];
[p]crop=190:100:0:367,gblur=sigma=10[pb];[1:v]format=gray[m];[pb][m]alphamerge[pm];
[base][pm]overlay=0:367:shortest=1,split=2[a][b];
[a]trim=0:9.05,setpts=PTS-STARTPTS,crop=359:638:121:108,scale=1080:1920:flags=lanczos,setsar=1[va];
[b]trim=9.05:60,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1[vb];
[va][vb]concat=n=2:v=1:a=0,unsharp=5:5:0.6,eq=contrast=1.05:saturation=1.12,fps=25[v]" \
  -map "[v]" -an -c:v libx264 -crf 15 -preset slow -pix_fmt yuv420p assets/footage.mp4
echo "wrote assets/footage.mp4"
