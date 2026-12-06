#!/bin/bash
# movimiento suave sin recortar lo importante: zoom 1.00-1.02 (máx. 11 px por lado), sin balanceo
set -e
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]split[a][b];[a]trim=0:0.1,setpts=PTS-STARTPTS,setsar=1[c];[b]trim=start=0.1,setpts=PTS-STARTPTS,scale=w='trunc(1080*(1.01+0.01*sin(t*1.3))/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1[m];[c][m]concat=n=2:v=1:a=0,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 19 -c:a copy "$2"
