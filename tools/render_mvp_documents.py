# /// script
# requires-python = ">=3.12"
# dependencies = ["reportlab>=4", "Markdown>=3", "Pillow>=10", "pymupdf>=1.24"]
# ///
"""Optional documentation exporter; not an application dependency.

From repository root, for example:
uv run tools/render_mvp_documents.py --source validation.md --output validation.pdf --render-dir tmp/pdfs/validation
Renders every output page for mandatory visual review. It does not create screenshots.
"""
import argparse
from pathlib import Path
import re,html,xml.etree.ElementTree as ET
from PIL import Image
import markdown,pymupdf
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image as RLImage,Table,TableStyle,KeepTogether,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors

def build(args):
    repo=Path(__file__).resolve().parents[1]
    source=repo/args.source
    s=source.read_text(encoding='utf-8')
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Memo',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=8,splitLongWords=True,allowWidows=0,allowOrphans=0))
    styles.add(ParagraphStyle(name='Cap',fontName='Helvetica-Oblique',fontSize=9,leading=12,spaceAfter=12))
    styles.add(ParagraphStyle(name='Cell',fontName='Helvetica',fontSize=8.5,leading=11.5,spaceAfter=0,splitLongWords=True))
    styles.add(ParagraphStyle(name='CodeMVP',fontName='Courier',fontSize=8.2,leading=11,spaceAfter=0,splitLongWords=True))
    for key,size,leading in [('Heading1',19,23),('Heading2',15,19),('Heading3',12,16),('Heading4',11,15),('Heading5',10.5,14),('Heading6',10,14)]:
     styles[key].fontSize=size;styles[key].leading=leading;styles[key].keepWithNext=True
    W=504
    baseurl='https://github.com/yanfei7777/dso576-pbj-staffing-project/blob/mvp/integration-20261103/'
    def clean(x):return x.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('—','-').replace('–','-').replace('→',' to ').replace('×',' x ').replace('−','-').replace('√','sqrt').replace('‑','-').replace('≤','<=').replace('≥','>=')
    def inline(e):
     st=html.escape(clean(e.text or ''))
     for c in e:
      v=inline(c)
      if c.tag=='strong':v='<b>'+v+'</b>'
      elif c.tag=='em':v='<i>'+v+'</i>'
      elif c.tag=='code':v='<font name="Courier" size="8.2">'+v+'</font>'
      elif c.tag=='a':
       href=c.attrib.get('href','');href=href if href.startswith(('https:','http:','#')) else baseurl+(source.parent/ href).resolve().relative_to(repo).as_posix()
       v='<a href="'+html.escape(href,quote=True)+'" color="#175c78">'+v+'</a>'
      elif c.tag=='br':v='<br/>'
      st+=v+html.escape(clean(c.tail or ''))
     return st
    root=ET.fromstring('<root>'+markdown.markdown(s,extensions=['tables','fenced_code'])+'</root>')
    kids=list(root);story=[];i=0
    while i<len(kids):
     e=kids[i]
     if e.tag in ('h1','h2','h3','h4','h5','h6'):
      story.append(Paragraph(inline(e),styles['Heading'+e.tag[1:]]))
     elif e.tag=='p' and e.find('img') is not None:
      first=e.find('img')
      if first.attrib['src'].endswith('-controls.png') and i+1<len(kids) and kids[i+1].find('img') is not None:
       second=kids[i+1].find('img')
       if second.attrib['src'].endswith('-detail.png'):
        pics=[]
        for el,limit in [(first,160),(second,332)]:
         path=source.parent/el.attrib['src'];iw,ih=Image.open(path).size
         scale=min(limit/iw,580/ih)
         pics.append(RLImage(str(path),width=iw*scale,height=ih*scale))
        pair=Table([pics],colWidths=[166,338],hAlign='LEFT')
        pair.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),4)]))
        story.extend([pair,Spacer(1,8)]);i+=2;continue
      im=e.find('img');p=source.parent/im.attrib['src'];iw,ih=Image.open(p).size
      width=355 if 'alex-napa-labor' in p.name else 360 if 'coverage' in p.name else 480 if 'facilities-values' in p.name else W
      scale=min(width/iw,(650 if 'priya-submitted' in p.name else 570 if 'paired-print' in p.name else 310 if 'jordan-filters' in p.name else 420 if 'sophia' in p.name and 'labor-supply' in p.name else 470)/ih);pic=RLImage(str(p),width=iw*scale,height=ih*scale);pic.hAlign='LEFT';group=[pic,Spacer(1,6)]
      if (e.text or '').strip() or any(c.tag!='img' for c in e):group.insert(0,Paragraph(inline(e),styles['Memo']))
      if i+1<len(kids) and kids[i+1].tag=='p' and kids[i+1].find('em') is not None:
       i+=1;group.append(Paragraph(inline(kids[i]),styles['Cap']))

      if 'priya-submitted' in p.name:
       story.append(PageBreak())
       group=group[:1]

      if story and isinstance(story[-1],Paragraph) and story[-1].style.name.startswith('Heading'):
       group.insert(0,story.pop())
      story.append(KeepTogether(group))
     elif e.tag=='blockquote':
      for q in e:
       para=Paragraph(inline(q),styles['Memo']);para.keepWithNext=''.join(q.itertext()).strip().startswith('Step ');story.append(para)
     elif e.tag=='p':
      p=Paragraph(inline(e),styles['Memo'])
      if i+1<len(kids) and kids[i+1].tag in ('table','pre'):p.keepWithNext=True
      if len(e)==1 and e[0].tag=='strong' and ''.join(e.itertext()).strip().startswith('Step '):p.keepWithNext=True
      story.append(p)
     elif e.tag in ('ol','ul'):
      for n,li in enumerate(e,1):
       group=[Paragraph((str(n)+'. ' if e.tag=='ol' else '- ')+inline(li),styles['Memo'])]
       if n==1 and story and isinstance(story[-1],Paragraph) and (story[-1].style.name.startswith('Heading') or getattr(story[-1],'keepWithNext',False)):group.insert(0,story.pop())
       story.append(KeepTogether(group))
     elif e.tag=='table':
      trs=list(e.iter('tr'));headers=[''.join(c.itertext()) for c in trs[0]]
      data=[[Paragraph(inline(c),styles['Cell']) for c in tr] for tr in trs]
      if headers[0]=='Measure' and len(headers)==3:widths=[240,132,132]
      elif headers[0]=='Condition':widths=[140,260,104]
      elif headers[0]=='Feature':widths=[100,250,154]
      elif headers[0].startswith('Contributor'):widths=[115,150,239]
      elif headers[:2]==['Period','Provider']:widths=[70,60,65,125,100,84]
      elif headers[0]=='Period' and len(headers)==6:widths=[80,80,90,90,75,89]
      elif headers[0].startswith('County'):widths=[110,75,80,80,95,64]
      elif headers[0]=='Fixture FIPS':widths=[85,75,105,105,134]
      elif headers[0]=='Protection':widths=[125,225,154]
      else:widths=[W/len(headers)]*len(headers)
      t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT')
      t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8f0f3')),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#a5b7bf')),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
      story.extend([t,Spacer(1,12)])
     elif e.tag=='pre':
      lines=''.join(e.itertext()).strip('\n').splitlines(); data=[[Paragraph(html.escape(clean(x)).replace(' ','&#160;') or '&#160;',styles['CodeMVP'])] for x in lines]
      t=Table(data,colWidths=[W]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#f1f4f6')),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),.5),('BOTTOMPADDING',(0,0),(-1,-1),.5)]));story.append(KeepTogether([t,Spacer(1,12)]))
     i+=1

    def foot(c,d):
     c.setStrokeColor(colors.HexColor('#b5c2c8'));c.line(54,42,558,42);c.setFillColor(colors.HexColor('#53636a'));c.setFont('Helvetica',8)
     c.drawString(54,30,args.footer)
     c.drawRightString(558,30,str(d.page))
    pdf=repo/args.output;pdf.parent.mkdir(parents=True,exist_ok=True);doc=SimpleDocTemplate(str(pdf),pagesize=(612,792),leftMargin=54,rightMargin=54,topMargin=48,bottomMargin=56,title=source.stem.replace('-',' '))
    doc.build(story,onFirstPage=foot,onLaterPages=foot)
    d=pymupdf.open(pdf);out=Path(args.render_dir);out.mkdir(parents=True,exist_ok=True)
    for n,p in enumerate(d,1):p.get_pixmap(matrix=pymupdf.Matrix(1.25,1.25)).save(out/f'page-{n:02}.png')
    print('PDF:',pdf);print('Pages:',len(d));print('Images:',sum(len(p.get_image_info()) for p in d));print('Links:',sum(len(p.get_links()) for p in d));print('Missing markers:',s.count('MISSING'))

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--render-dir',required=True)
    parser.add_argument('--footer',default='TEAM MVP | Nurse Market Explorer | Live evidence and acceptance limits disclosed')
    args=parser.parse_args()
    build(args)
