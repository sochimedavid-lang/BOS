import subprocess
CARD=2.5; XF=0.25
GAIN={'T1':'0','T2':'10'}
JOBS={'T1':('tur/pick/7663745684453051678.mp4',[(0,4.15),(7.38,16.25),(21.14,31.58)]),
      'T2':('tur/pick/7657186284099751190.mp4',[(0,22.62)])}
for k,(src,segs) in JOBS.items():
    n=len(segs); L=sum(b-a for a,b in segs); T=L+CARD-XF
    fc=''
    for i,(a,b) in enumerate(segs):
        fc+=(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1[v{i}];"
             f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.04:.3f}:d=0.04[a{i}];")
    fc+=''.join(f'[v{i}][a{i}]' for i in range(n))+f"concat=n={n}:v=1:a=1[vc][ac];"
    fc+=("[vc]settb=1/30,format=yuv420p[v0];"
         "[1:v]format=rgba,fade=in:st=0:d=0.15:alpha=1,fade=out:st=2.35:d=0.2:alpha=1[h];"
         "[v0][h]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1,settb=1/30[vh];"
         "[2:v]zoompan=z='min(1+0.0010*in,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p,setsar=1,settb=1/30[cd];"
         f"[vh][cd]xfade=transition=fade:duration={XF}:offset={L-XF:.3f}[v];"
         f"[ac]volume={GAIN[k]}dB,alimiter=limit=0.95,afade=t=out:st={L-0.35:.3f}:d=0.35,apad,atrim=0:{T:.3f}[a]")
    cmd=['ffmpeg','-v','error','-y','-i',src,'-loop','1','-framerate','30','-t','2.6','-i',f'prod/hook_{k}.png',
         '-loop','1','-framerate','30','-t',str(CARD),'-i','prod/card_tur.png',
         '-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{T:.3f}','-c:v','libx264','-preset','medium','-crf','19','-r','30',
         '-c:a','aac','-b:a','192k','-movflags','+faststart',f'prod/peryal_turmeric_0{k[1]}.mp4']
    r=subprocess.run(cmd,capture_output=True,text=True); print(k,'OK' if r.returncode==0 else r.stderr[-900:],f'{T:.1f}s')
