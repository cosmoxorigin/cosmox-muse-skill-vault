cd /workspace/VideoProductionStudio/projects/hollywood-legends-2026
source ../../env.sh
B=(0 85 170 255 340 425 509.5)
for k in 0 1 2 3 4 5; do
  [ -n "$ONLY" ] && [[ " $ONLY " != *" $k "* ]] && continue
  s=${B[$k]}; e=${B[$((k+1))]}
  echo "seg $k $s-$e start $(date +%T)"
  npx hyperframes render --start $s --end $e -o /tmp/seg$k.mp4 > work/seg/seg$k.log 2>&1
  cp /tmp/seg$k.mp4 work/seg/seg$k.mp4 && echo "seg $k done $(date +%T) $(ffprobe -v error -show_entries format=duration -of csv=p=0 work/seg/seg$k.mp4)"
done
echo ALLDONE
