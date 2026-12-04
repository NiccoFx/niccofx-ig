R=/home/user/niccofx-ig/reels; cd $R/w_rg
printf "file 'seg_0.mp4'\nfile 'seg_1.mp4'\nfile 'seg_2.mp4'\nfile 'seg_3.mp4'\n" > list.txt
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy silent.mp4
cd $R && KIT=$R/w_rg/kit/ SPEC=spec_rg python3 mix.py $R/w_rg
DUR=$(SPEC=spec_rg python3 -c "import spec_rg as s;print(s.DUR)")
ffmpeg -v error -y -i w_rg/silent.mp4 -i w_rg/vo.wav -i w_rg/sfx.wav -filter_complex "[2]volume=0.42[s];[1][s]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -t $DUR -movflags +faststart w_rg/final.mp4 && echo FINAL OK
