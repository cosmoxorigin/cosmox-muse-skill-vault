cd /workspace/VideoProductionStudio/projects/hollywood-legends-2026
while ! grep -q POSTDONE work/post.log 2>/dev/null; do sleep 20; done
cd work/seg && printf "file '%s'\n" g0.mp4 g1.mp4 g2.mp4 g3.mp4 g4.mp4 g5.mp4 > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i ../../assets/audio/final_mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart /tmp/hl_master.mp4
mkdir -p /workspace/VideoProductionStudio/renders/final
cp /tmp/hl_master.mp4 /workspace/VideoProductionStudio/renders/final/hollywood-legends-2026.mp4
ffmpeg -v error -y -i /tmp/hl_master.mp4 -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 160k -movflags +faststart /tmp/hl_share.mp4
cp /tmp/hl_share.mp4 /workspace/VideoProductionStudio/renders/final/hollywood-legends-2026-share.mp4
echo FINISHED $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 /tmp/hl_share.mp4)
