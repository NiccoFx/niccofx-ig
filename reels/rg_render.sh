# usage: bash rg_render.sh <seg 0-3>   (renders quarter of spec_rg to w_rg/seg_N.mp4)
R=/home/user/niccofx-ig/reels; cd $R
N=$(SPEC=spec_rg python3 -c "import spec_rg as s;print(int(s.DUR*30))"); Q=$(( (N+3)/4 )); A=$(( $1*Q )); B=$(( A+Q ))
SPEC=spec_rg python3 eng2.py w_rg/seg_$1.mp4 --range $A $B && echo SEGDONE $1
