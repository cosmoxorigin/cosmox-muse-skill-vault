cd /workspace/VideoProductionStudio/projects/hollywood-legends-2026
GR="eq=contrast=1.04:saturation=0.85,colorbalance=rs=0.035:gs=0.012:bs=-0.035:rh=0.015:bh=-0.015,noise=c0s=6:c0f=t+u,vignette=angle=PI/7"
for k in ${SEGS:-0 1 2 3 4 5}; do
  while ! grep -q "seg $k done" work/render.log; do sleep 10; done
  echo "grade $k start $(date +%T)"
  ffmpeg -v error -y -i work/seg/seg$k.mp4 -vf "$GR" -c:v libx264 -preset veryfast -crf 18 -g 60 -pix_fmt yuv420p -r 30 -an work/seg/g$k.mp4 && echo "grade $k done $(date +%T) $(ffprobe -v error -show_entries format=duration -of csv=p=0 work/seg/g$k.mp4)"
done
echo POSTDONE
