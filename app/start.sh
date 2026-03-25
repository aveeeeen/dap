#!/bin/bash

if ! pgrep -f "mpd" > /dev/null; then
  echo "starting mpd"
  mpd ./mpd.conf
else
  echo "rebooting mpd"
  pgrep -f mpd | xargs kill -9
  mpd ./mpd.conf
fi

rm /tmp/.X1-lock 
vncserver :1 -geometry 320x480 -depth 24 
# Start noVNC websocket proxy only if it's not already running
if ! pgrep -f "websockify -D --web=/usr/share/novnc/ 8080 localhost:5901" > /dev/null; then
  websockify -D --web=/usr/share/novnc/ 8080 localhost:5901
else
  echo "websockify already running"
fi
echo $DISPLAY
export DISPLAY=:1
source env/bin/activate
python3 $1
