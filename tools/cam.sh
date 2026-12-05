#!/bin/bash
# $1 in, $2 out: constant gentle camera motion (push + sway). Keeps first 0.1s cover still.
set -e
ffmpeg -v error -y -i "$1" -filter_complex "[0:v]split[a][b];[a]trim=0:0.1,setpts=PTS-STARTPTS,setsar=1[c];[b]trim=start=0.1,setpts=PTS-STARTPTS,scale=w='trunc(1080*(1.03+0.022*sin(t*1.1)+0.003*t)/2)*2':h=-2:eval=frame,crop=1080:1920:x='(iw-1080)/2+9*sin(t*0.7)':y='(ih-1920)/2+8*cos(t*0.9)',setsar=1[m];[c][m]concat=n=2:v=1:a=0,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 19 -c:a copy "$2"
