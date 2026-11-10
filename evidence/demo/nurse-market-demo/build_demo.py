from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess,json,csv,wave,array,textwrap
P=Path(__file__).parent
W,H=1920,1080
BG='#0d1b2a'; FG='#f4f7fb'; MUT='#aabbd0'; GOLD='#f2ba60'; CYAN='#65d9d0'
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
def lines(d,text,xy,size=30,width=43,color=FG,bold=False,spacing=13):
 x,y=xy
 for line in textwrap.wrap(text,width=width):d.text((x,y),line,font=f(size,bold),fill=color);y+=size+spacing
 return y

def base(n,title,kicker):
 im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im)
 d.rounded_rectangle((72,55,128,104),12,fill=GOLD);d.text((84,64),f'{n:02}',font=f(25,True),fill=BG)
 d.text((151,65),'NURSE MARKET EXPLORER',font=f(25,True),fill=MUT)
 d.text((72,136),title,font=f(52,True),fill=FG)
 d.text((75,213),kicker,font=f(24),fill=CYAN)
 d.line((72,978,1848,978),fill='#304457',width=2)
 d.text((72,1000),'Edited walkthrough • live captures + labeled analysis • AI narration',font=f(20),fill=MUT)
 d.text((72,1036),'dso576-pbj-staffing-project-mjfyfbgdbrcajngmyuwg7l.streamlit.app',font=f(19),fill=MUT)
 return im,d

def shot(im,name,box,dest):
 s=Image.open(P/name).convert('RGB').crop(box)
 x,y,w,h=dest;scale=min(w/s.width,h/s.height);s=s.resize((round(s.width*scale),round(s.height*scale)),Image.Resampling.LANCZOS)
 im.paste(s,(int(x+(w-s.width)/2),int(y+(h-s.height)/2)))

def bullet(d,txt,y):
 d.ellipse((77,y+11,90,y+24),fill=GOLD)
 return lines(d,txt,(109,y),29,36)+20

cards=[]
im,d=base(1,'Where should we investigate next?','A bounded staffing research decision')
y=320
for t in ['Historical contract use + workforce context','One county, one decision: Napa, California','Inspect the evidence before committing resources']:y=bullet(d,t,y)
shot(im,'01-opening.png',(360,65,1290,445),(850,300,990,540))
d.text((880,876),'Live app capture • source periods and limitations',font=f(22),fill=MUT)
cards.append(im)

im,d=base(2,'Set the territory. Keep the rule visible.','California • HPRD minimum 0.00 • minimum reporting homes 5')
y=320
for t in ['Five reporting homes in each quarter','Positive contract use in each quarter','Evidence reconciles and is interpretable','Occupational supply inputs are available']:y=bullet(d,t,y)
d.text((77,875),'Constructed case rule—not an industry standard',font=f(23),fill=CYAN)
shot(im,'02-ca-table.png',(0,80,302,610),(875,290,350,650))
shot(im,'02-ca-table.png',(375,76,946,525),(1235,310,610,580))
cards.append(im)

im,d=base(3,'Napa passes the initial demand gate','Live county evidence • Napa, CA · 06055')
y=328
for t in ['Six reporting homes in both quarters','Contract HPRD: 0.394 → 0.513','Score: 37.8 / 100','Historical intensity—not open jobs, placements or profit']:y=bullet(d,t,y)
shot(im,'03-napa-totals.png',(1000,75,1280,715),(1040,270,710,680))
cards.append(im)

im,d=base(4,'A usable score. An unanswered pay question.','RN wage remains unavailable; it is not replaced by zero')
y=330
for t in ['RN, LPN and CNA supply inputs are available','Employment means jobs already held across industries','It does not measure nurses available to recruit','Current RN compensation still needs research']:y=bullet(d,t,y)
shot(im,'04-rn-wage.png',(1000,284,1280,930),(1040,273,710,680))
cards.append(im)

im,d=base(5,'Challenge the county headline','Recomputed from facility export • not an app feature')
d.text((78,305),'Provider 555095',font=f(38,True),fill=FG)
d.text((78,380),'71.1% → 77.9%',font=f(60,True),fill=GOLD)
lines(d,'Share of county contract hours, earlier quarter → later quarter',(80,468),28,43,color=MUT)
lines(d,'Six reporting homes does not mean six equally active buyers.',(80,653),35,35,bold=True)
shot(im,'05-facilities.png',(10,44,912,291),(860,312,990,350))
d.text((900,716),'Live facility evidence • both provider rows retained',font=f(22),fill=MUT)
lines(d,'12,211.13 / 17,175.46 = 71.1%\n17,725.64 / 22,744.63 = 77.9%',(900,778),26,55,color=CYAN)
cards.append(im)

im,d=base(6,'Advance to a small research step','Constructed case decision • up to two hours')
y=328
for t in ['Check current RN compensation','Ask facilities about present staffing interest','No calls have happened yet','Require current commercial evidence before a campaign']:y=bullet(d,t,y)
shot(im,'06-shortlist.png',(375,449,1280,835),(865,330,980,525))
d.text((900,884),'Live shortlist • Napa only • eligibility retained',font=f(22),fill=MUT)
cards.append(im)

im,d=base(7,'Carry the evidence forward','Both files downloaded from the live app and inspected')
y=320
for t in ['CSV: county measures, settings and missing values','JSON: source periods, provenance and quality context','Keep the files together','Import identifiers as Text to preserve leading zeros']:y=bullet(d,t,y)
d.rounded_rectangle((895,303,1835,889),24,fill='#183045')
d.text((935,345),'VERIFIED DOWNLOAD CONTENTS',font=f(26,True),fill=CYAN)
for y,a,b in [(420,'County','Napa · 06055'),(490,'Labor area','34900'),(560,'RN median wage','Empty / unavailable'),(630,'Active states','CA'),(700,'Filters','HPRD 0.00 · homes 5'),(770,'Periods','PBJ 2025Q1 / 2026Q1')]:
 d.text((935,y),a,font=f(25),fill=MUT);d.text((1260,y),b,font=f(25,True),fill=FG)
d.text((936,838),'Editorial summary of actual CSV + JSON; not app UI',font=f(20),fill=MUT)
cards.append(im)

im,d=base(8,'Choose where to look—and what to ask','Decision: advance Napa to bounded research')
y=330
for t in ['Use historical evidence to prioritize investigation','Resolve current compensation and facility interest','Bring commercial judgment to the next decision']:y=bullet(d,t,y)
shot(im,'04-rn-wage.png',(1000,493,1280,672),(990,300,750,480))
lines(d,'Research shortlist ≠ campaign approval',(992,825),34,36,color=GOLD,bold=True)
cards.append(im)
for i,im in enumerate(cards,1):im.save(P/f'card-{i:02}.png')
# Timing boundaries fall in pauses in the supplied narration. Audio is otherwise unchanged.
bounds=[0,23.92,55.13,80.51,111.45,140.55,164.98,194.41,228.04898]
durs=[30,35,40,35,35,35,54,36]
subprocess.run(['ffmpeg','-y','-v','error','-i',str(P.parent/'upload/content.mp3'),'-ar','44100','-ac','1',str(P/'source.wav')],check=True)
with wave.open(str(P/'source.wav'),'rb') as w:rate=w.getframerate();audio=w.readframes(w.getnframes())
with wave.open(str(P/'timed-narration.wav'),'wb') as w:
 w.setnchannels(1);w.setsampwidth(2);w.setframerate(rate)
 for i,dur in enumerate(durs):
  a,b=bounds[i:i+2];clip=audio[round(a*rate)*2:round(b*rate)*2]
  lead=2.;tail=dur-lead-len(clip)/2/rate
  assert tail>=0
  w.writeframes(b'\0'*round(lead*rate)*2+clip+b'\0'*round(tail*rate)*2)
concat=''
for i,dur in enumerate(durs,1):concat+=f"file 'card-{i:02}.png'\nduration {dur}\n"
concat+="file 'card-08.png'\n"
(P/'frames.txt').write_text(concat)
(P/'production-notes.md').write_text('''# Demo production notes

This is an edited narrated walkthrough made from genuine live-browser screenshots, not a continuous screen recording. Screenshots are cropped and combined with clearly labeled editorial analysis. No UI values, clicks, cursor motions, or map rendering have been fabricated. The blank cloud-browser map is omitted from the crop; ranked-table selection was used.

Voice: user-approved Annika, ElevenLabs. Source audio preserved; chapter pauses added. Final length 5:00. No YouTube upload has been made.

Actual CSV and JSON downloaded through their live app buttons; browser download completion paths returned by the browser API, and bytes copied without modifying contents. CSV contains exactly one Napa06055 row, area34900, empty RN median wage, current eligibilityTrue, CA-only/HPRD0/homes5. JSON identifies06055 and settingsCA/0/5. Exports demonstrate prepared-evidence handoff, not independent raw-CMS validation.

The source screenshots, original exports, production script and narration are preserved. Video review does not close incognito, keyboard, map-linkage or performance gaps. Check the course rubric before treating this edited format as a substitute for a required continuous interaction recording.
''')
print('Built 8 chapter cards and timed narration, 300 seconds')
