#!/bin/bash
# TrunkStrap launcher — окно всегда на 4-м воркспейсе
for pid in $(pgrep -f trunkstrap.py); do
  exe=$(readlink /proc/$pid/exe 2>/dev/null)
  case "$exe" in *python*) kill $pid 2>/dev/null;; esac
done
sleep 0.5
setsid python3 ~/factory/trunkstrap/trunkstrap.py > /tmp/trunkstrap.log 2>&1 < /dev/null &
sleep 4
hyprctl dispatch movetoworkspacesilent 4,class:com.trunkist.trunkstrap >/dev/null 2>&1
