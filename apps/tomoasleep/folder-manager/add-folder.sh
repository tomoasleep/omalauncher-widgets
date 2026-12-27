#!/bin/bash
# Add a new empty simple-folder widget by copying the base widget file.
# The launcher persists each widget's own title and apps per file name, so the new one starts empty.
set -u
WIDGETS=/root/.config/omalauncher/widgets
BASE=market-gagelov-simple-folder.owl
cd "$WIDGETS" || { echo "widgets folder not found"; exit 1; }
if [ ! -f "$BASE" ]; then echo "base widget missing"; exit 1; fi
n=2
while [ -e "market-gagelov-simple-folder-$n.owl" ]; do n=$((n+1)); done
dst=market-gagelov-simple-folder-$n.owl
key=$(basename "$dst" .owl)
tmp=$dst.tmp
sed '1s|^widget ".*"|widget "simple-folder-'"$n"'"|' "$BASE" \
  | sed 's|^\([[:space:]]*\)let folderKey = ".*"|\1let folderKey = "'"$key"'"|' \
  | sed "s|^\([[:space:]]*\)order: .*|\1order: $((20+n))|" > "$tmp" \
  && chmod 600 "$tmp" && mv "$tmp" "$dst"
if [ ! -f "$dst" ]; then echo "could not create folder"; exit 1; fi
name="${1-}"
if [ -n "$name" ]; then
  jsontitle=$(jq -Rn --arg t "$name" '$t')
  i=0
  while [ $i -lt 20 ]; do
    if owl-send "$dst" set title "$jsontitle" 2>/dev/null; then break; fi
    sleep 0.3
    i=$((i+1))
  done
fi
echo "created $dst"
