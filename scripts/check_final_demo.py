"""Check the recorded video and extract frames for visual review."""
import json
import hashlib
from pathlib import Path
import re
import subprocess
import imageio_ffmpeg
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'tmp/final/video'
OUT.mkdir(parents=True,exist_ok=True)
video=ROOT/'demo.mp4'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
info=subprocess.run([ffmpeg,'-hide_banner','-i',str(video)],capture_output=True,text=True).stderr
match=re.search(r'Duration: (\d+):(\d+):(\d+(?:\.\d+)?)',info)
assert match,info
duration=sum(float(x)*factor for x,factor in zip(match.groups(),[3600,60,1]))
assert 240<=duration<=420,duration
assert 'Audio: aac' in info and 'Video: h264' in info
assert video.stat().st_size<100_000_000
timeline=json.loads((ROOT/'evidence/final-integration/final-demo/timeline.json').read_text())
assert len(timeline['segments'])==10
sheet=Image.new('RGB',(960,630),'#dddddd');draw=ImageDraw.Draw(sheet)
for i,fraction in enumerate([.01,.15,.28,.40,.52,.64,.75,.85,.96]):
    seconds=duration*fraction
    frame=OUT/f'frame-{i+1:02}.png'
    subprocess.run([ffmpeg,'-y','-ss',str(seconds),'-i',str(video),'-frames:v','1',str(frame)],check=True,capture_output=True)
    im=Image.open(frame).convert('RGB');im.thumbnail((320,185))
    x=(i%3)*320;y=(i//3)*210
    sheet.paste(im,(x,y));draw.text((x+4,y+185),f'{seconds:.1f} s',fill='black')
sheet.save(OUT/'contact.png')
# Sample every second to inspect for unintended tab/window changes throughout.
continuous=OUT/'continuous-review'
continuous.mkdir(exist_ok=True)
subprocess.run([ffmpeg,'-y','-i',str(video),'-vf','fps=1,scale=320:-1',str(continuous/'second-%04d.png')],check=True,capture_output=True)
sampled=sorted(continuous.glob('second-*.png'))
for start in range(0,len(sampled),64):
    contact=Image.new('RGB',(2560,8*200),'#dddddd');labels=ImageDraw.Draw(contact)
    for position,frame in enumerate(sampled[start:start+64]):
        im=Image.open(frame).convert('RGB');im.thumbnail((320,180))
        x=(position%8)*320;y=(position//8)*200
        contact.paste(im,(x,y));labels.text((x+3,y+180),str(start+position+1)+' s',fill='black')
    contact.save(OUT/f'continuity-{start//64+1:02}.png')
audio=subprocess.run([ffmpeg,'-hide_banner','-i',str(video),'-vn','-af','volumedetect','-f','null','-'],capture_output=True,text=True)
assert audio.returncode==0
mean=re.search(r'mean_volume: ([\-\d.]+) dB',audio.stderr)
assert mean and float(mean.group(1))>-45,'Audio missing or too quiet'
receipt={'duration_seconds':duration,'bytes':video.stat().st_size,'sha256':hashlib.sha256(video.read_bytes()).hexdigest(),'video':'h264','audio':'aac','one_second_review_frames':len(sampled),
    'mean_audio_db':float(mean.group(1)),'url':timeline['url'],'publication':timeline['publication'],
    'segments':timeline['segments'],'recording':'Continuous actual public-app browser capture with genuine address bar; synthesized narration mixed at recorded offsets.'}
(ROOT/'evidence/final-integration/final-demo-check.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))
