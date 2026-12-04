# /// script
# requires-python = ">=3.12"
# dependencies = ["pymupdf>=1.24", "Pillow>=10"]
# ///
"""Check report pages, coverage, layout bounds and create visual review sheets."""
import argparse
import json
from pathlib import Path

import pymupdf
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--preview',action='store_true');args=parser.parse_args()
suffix='-preview' if args.preview else ''
target=ROOT/'tmp'/('final-preview' if args.preview else 'final')
reports={}
for name,folder in [('validation','validation'),('response-letter','response')]:
    source=ROOT/f'{name}{suffix}.pdf'
    document=pymupdf.open(source)
    pages=[];outside=[];thumbs=[];alltext=''
    for index,page in enumerate(document,1):
        text=page.get_text();alltext+=text+'\n'
        images=page.get_image_info()
        assert text.strip() or images,(name,index,'Blank page')
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines',[]):
                for span in line.get('spans',[]):
                    x0,y0,x1,y1=span['bbox']
                    if x0 < -1 or y0 < -1 or x1 > page.rect.width+1 or y1 > page.rect.height+1:
                        outside.append({'page':index,'text':span['text'],'bounds':span['bbox']})
        assert '\ufffd' not in text,(name,index,'Replacement glyph')
        if args.preview:assert 'REVIEW DRAFT' in text,(name,index,'Missing draft footer')
        pages.append({'page':index,'characters':len(text),'images':len(images),'start':text[:90]})
        file=target/folder/f'page-{index:02}.png'
        im=Image.open(file).convert('RGB');im.thumbnail((153,198));thumbs.append(im)
    assert not outside,(name,'Text outside pages',outside[:4])
    if not args.preview:
        assert 'REVIEW DRAFT' not in alltext and 'Recording pending' not in alltext,(name,'Stale preview content')
    sheet=Image.new('RGB',(153*8,218*((len(thumbs)+7)//8)),'#cccccc')
    draw=ImageDraw.Draw(sheet)
    for i,im in enumerate(thumbs):
        sheet.paste(im,((i%8)*153,(i//8)*218))
        draw.text(((i%8)*153+3,(i//8)*218+198),str(i+1),fill='black')
    sheet.save(target/f'{name}-contact.png')
    if name=='validation':
        for person in ('Alex Rivera','Sophia Chen','Jordan Ellis','Priya Nair','Maya Patel'):
            assert person in alltext,('Missing case',person)
        assert len(document)>=20 and sum(x['images'] for x in pages)>=14
    else:
        for item in ('R1.1','R1.2','R2.1','R2.2','R3.1','R4.1','R4.2','R4.3','R5.1','R5.2','R5.3','R6.1','R7.1','R8.1','R9.1','R10.1','R11.1',*[f'O{i}' for i in range(1,8)]):
            assert item in alltext,('Missing feedback point',item)
    reports[source.name]={'pages':len(document),'images':sum(x['images'] for x in pages),'text_outside_pages':outside,'page_index':pages}
(ROOT/'evidence/final-integration'/('preview-pdf-check.json' if args.preview else 'final-pdf-check.json')).write_text(json.dumps(reports,indent=2),encoding='utf-8')
print(json.dumps({k:{f:v[f] for f in ('pages','images','text_outside_pages')} for k,v in reports.items()},indent=2))
