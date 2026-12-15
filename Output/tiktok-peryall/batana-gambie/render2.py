import subprocess
CARD=2.5; XF=0.25
JOBS={'12':dict(cut=12.30,zoom_from=11.27)}
for k,j in JOBS.items():
    src=f'lot2/batana_{k}.mp4'; c=j['cut']; T=c+CARD-XF
    if j['zoom_from']:
        z=j['zoom_from']
        base=(f"[0:v]split[a][b];[a]trim=0:{z},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[p1];"
              f"[b]trim={z}:{c},setpts=PTS-STARTPTS,crop=iw*0.72:ih*0.72:iw*0.04:ih*0.03,scale=1080:1920:flags=lanczos,fps=30,setsar=1[p2];"
              f"[p1][p2]concat=n=2:v=1:a=0,fps=30,settb=1/30,format=yuv420p[v0];")
    else:
        base=f"[0:v]trim=0:{c},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,setsar=1[v0];"
    fc=(base+
        "[1:v]format=rgba,fade=in:st=0:d=0.15:alpha=1,fade=out:st=2.35:d=0.2:alpha=1[h];"
        "[v0][h]overlay=0:0:eof_action=pass,format=yuv420p,setsar=1[vh];"
        "[2:v]zoompan=z='min(1+0.0010*in,1.08)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p,setsar=1[cd];"
        f"[vh]settb=1/30[vh1];[cd]settb=1/30[cd1];[vh1][cd1]xfade=transition=fade:duration={XF}:offset={c-XF:.3f}[v];"
        f"[3:a]atrim=0:{T:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={T-0.8:.3f}:d=0.8[a]")
    cmd=['ffmpeg','-v','error','-y','-i',src,'-loop','1','-framerate','30','-t','2.6','-i',f'prod/hook_{k}.png',
         '-loop','1','-framerate','30','-t',str(CARD),'-i','prod/card.png','-stream_loop','-1','-i',src,
         '-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{T:.3f}','-c:v','libx264','-preset','medium','-crf','19','-r','30',
         '-c:a','aac','-b:a','192k','-movflags','+faststart',f'prod/peryal_batana_{k}.mp4']
    r=subprocess.run(cmd,capture_output=True,text=True); print(k,'OK' if r.returncode==0 else r.stderr[-800:],f'{T:.1f}s')
