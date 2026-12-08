#!/usr/bin/env python3
"""Original ColorOS-inspired vectors, using Uai Glass masters as a reusable symbol library."""
from pathlib import Path
import json, io, re, math, xml.etree.ElementTree as ET
import cairosvg
from flow_luminous import design_v2
from flow_luminous_round2 import design_v3
from flow_luminous_round3 import design_v4
from flow_luminous_round4 import design_v5
from flow_luminous_round5 import design_v6
from flow_luminous_round6 import design_v7
from flow_luminous_round7 import design_v8
from flow_luminous_round8 import design_v9
from flow_luminous_round9 import design_v10
from flow_luminous_round10 import design_v11
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]; BASE=ROOT/'app/src/main'; OUT=BASE/'res/drawable-nodpi'; SVG=ROOT/'artwork/flow'
WHITE='#ffffff'; DARK='#25303e'; SKY=('#75baff','#2879ec'); GREEN=('#8ce66b','#34bd41'); LIGHT=('#ffffff','#edf0f3'); BLACK=('#50535c','#282b34'); ORANGE=('#ffac66','#f8793b'); GOLD=('#ffe48b','#f5b72c'); PURPLE=('#a68cfc','#6651db')
def rect(x,y,w,h,rx,fill):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>'
def circle(x,y,r,fill):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'
def path(d,fill):return f'<path d="{d}" fill="{fill}"/>'
def stroke(d,col,w):return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def text(value,x,y,size,col,weight=600):return f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="middle" fill="{col}">{value}</text>'
# Local gradient fills, with no external highlight or rim.
def lg(id,a,b):return f'<linearGradient id="{id}" x1="0%" y1="0%" x2="75%" y2="100%"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
DEFS=''.join([lg('cream','#fffdf0','#e3e8db'),lg('paper','#ffffff','#d5e7fb'),lg('ocean','#7dd9ff','#2474d9'),lg('sun','#ffeb8a','#ffc229'),lg('mount','#e1f6ff','#87b7f1'),lg('lens','#43526d','#151923'),lg('mint','#f7ffed','#b5ef99')])
def source(key):
 p=ROOT/'reference/svg'/('glass_'+key+'.svg'); xml=p.read_text(); m=re.search(r'<linearGradient id="bg".*?<stop stop-color="([^"]+)".*?<stop offset="1" stop-color="([^"]+)"',xml); assert m,key
 match=re.search(r'<rect width="128" height="128" fill="url\(#glow\)"/>(.*)</g></svg>',xml,re.S); assert match,key
 mark=match.group(1); return (m[1],m[2]),mark

def inherited(key):
 colors,mark=source(key)
 # Make base gradient less severe without sacrificing brand colors.
 def soften(a,b):
  if not re.fullmatch(r'#[0-9a-fA-F]{6}',a) or not re.fullmatch(r'#[0-9a-fA-F]{6}',b):return a,b
  a1=[int(a[i:i+2],16) for i in (1,3,5)]; b1=[int(b[i:i+2],16) for i in (1,3,5)]
  mix=lambda x,y,t:'#'+''.join(f'{round(v*(1-t)+w*t):02x}' for v,w in zip(x,y))
  return mix(a1,b1,.12),mix(b1,a1,.23)
 return soften(*colors),mark

LUMINOUS_DEFS=''.join([lg('ivory','#ffffff','#dce6ee'),lg('coral','#ff967b','#e83254'),lg('amber','#ffe5a1','#ed9e2d'),lg('aqua','#9cecff','#1680e4'),lg('jade','#9ef2b6','#19ac72'),lg('metal','#f2f7ff','#8ca2ba'),lg('deep_lens','#526caa','#0a1427'),lg('social','#ffbf6e','#bd42d0')])+'<radialGradient id="light" cx="25%" cy="0%" r="90%"><stop stop-color="#ffffff" stop-opacity=".22"/><stop offset="1" stop-color="#ffffff" stop-opacity="0"/></radialGradient>'
def design(key):
 revised=design_v11(key,rect,circle,path,stroke,text,inherited) or design_v10(key,rect,circle,path,stroke,text,inherited) or design_v9(key,rect,circle,path,stroke,text,inherited) or design_v8(key,rect,circle,path,stroke,text,inherited) or design_v7(key,rect,circle,path,stroke,text,inherited) or design_v6(key,rect,circle,path,stroke,text,inherited) or design_v5(key,rect,circle,path,stroke,text,inherited) or design_v4(key,rect,circle,path,stroke,text,inherited) or design_v3(key,rect,circle,path,stroke,text,inherited) or design_v2(key,rect,circle,path,stroke,text,inherited)
 if revised is not None:return revised
 if key.startswith('calendar_day_') or key=='calendar':
  day=key.rsplit('_',1)[-1] if key!='calendar' else '31'
  return LIGHT, text('AGENDA',64,38,13,'#e85f59',700)+text(day,64,91,58,'#26323e',500)
 if key=='phone':
  _,m=source(key);return GREEN,m.replace('#ffffff','url(#mint)')
 if key=='messages':return GREEN,rect(31,34,61,49,13,'#9de782')+path('M29 42 Q29 29 42 29 H80 Q93 29 93 42 V67 Q93 80 80 80 H52 L35 91 V80 Q29 79 29 66Z','url(#mint)')+path('M68 82 H86 L99 91 V61 Q99 54 94 50 V67 Q94 81 80 82Z','#82cf64')
 if key=='contacts':return GREEN,circle(64,44,19,'url(#mint)')+path('M29 94 Q29 69 64 69 Q99 69 99 94 Q99 100 92 100 H36 Q29 100 29 94Z','url(#mint)')
 if key=='camera':return LIGHT,rect(20,25,88,78,23,'#262b35')+circle(64,64,32,'#515865')+circle(64,64,26,'#171c26')+circle(64,64,20,'url(#lens)')+circle(58,57,9,'#465574')+circle(55,53,4,'#8e8db9')+circle(94,39,3,'#d9dce0')
 if key=='gallery':return SKY,circle(34,34,12,'url(#sun)')+path('M9 92 L57 61 Q65 54 73 63 L119 94 V119 H9Z','url(#mount)')+path('M9 92 L65 62 L119 94 V120 H9Z','#b7dbfa')+path('M64 62 L82 79 L119 94 V120 L66 98Z','#88b7ee')
 if key=='browser':return LIGHT,circle(64,64,42,'url(#ocean)')+path('M29 91 Q14 72 40 44 Q68 13 99 35 Q108 45 98 59 L43 99 Q34 98 29 91Z','#7dc8f6')+path('M27 95 Q50 70 102 38 L106 43 Q80 72 32 103Z','#b9e8ff')
 if key=='chrome':return LIGHT,circle(64,64,44,'#e6453b')+path('M64 64 L108 64 A44 44 0 0 1 42 102Z','#f6c442')+path('M64 64 L42 102 A44 44 0 0 1 25 44 L42 30Z','#35a95a')+circle(64,64,22,'#fff')+circle(64,64,18,'#4285e8')
 if key=='weather':return SKY,circle(82,45,22,'url(#sun)')+path('M29 88 A19 19 0 0 1 30 50 A26 26 0 0 1 77 56 A17 17 0 1 1 90 88Z','url(#paper)')
 if key=='notes':return GOLD,stroke('M25 40 H99 M25 59 H99 M25 78 H83 M25 97 H71','#e8aa2d',1.6)+path('M38 89 L46 70 L87 29 Q95 23 101 29 Q107 35 100 42 L58 83Z','url(#cream)')+path('M38 89 L43 76 L51 84Z','#bb7f2a')
 if key=='files':return LIGHT,path('M24 43 Q24 34 34 34 H52 L64 44 H96 Q105 44 105 54 V95 H24Z','#559cf0')+rect(24,50,81,48,8,'url(#ocean)')+path('M29 49 H100 L96 44 H35Z','#a7d6fc')
 if key=='settings':
  gear=''.join(rect(58,18,12,19,2,'#d3d7df').replace('/>',f' transform="rotate({i*30} 64 64)"/>') for i in range(12))
  return BLACK,gear+circle(64,64,39,'#d3d7df')+circle(64,64,28,'#424752')+circle(64,64,9,'#cbd0d9')+''.join(stroke('M64 55 L64 39','#cbd0d9',6).replace('/>',f' transform="rotate({i*120} 64 64)"/>') for i in range(3))
 if key=='store':return GREEN,stroke('M36 34 Q64 58 92 34','url(#mint)',5)+''.join(circle(x,y,10,'url(#mint)') for x,y in [(51,65),(77,65),(51,90),(77,90)])
 if key=='videos':return ORANGE,path('M45 34 Q39 31 39 39 V89 Q39 98 47 94 L94 69 Q101 64 94 59Z','url(#cream)')
 if key=='music':return ('#ff8790','#e94a61'),path('M52 33 L94 25 V78 Q94 92 78 94 Q62 95 63 83 Q65 70 83 70 V45 L63 49 V89 Q63 102 48 104 Q33 106 33 94 Q34 80 52 80Z','url(#cream)')
 if key=='email':return SKY,rect(22,36,84,58,11,'url(#paper)')+path('M22 43 L64 73 L106 43 L99 36 H29Z','#fff')+stroke('M23 85 L49 63 M105 85 L79 63','#a8c5e8',2)
 if key=='calculator':
  return BLACK,rect(27,23,74,24,6,'#858b94')+''.join(circle(x,y,10,'#f3a74a' if x==88 else '#b5bdc6') for y in [61,87,110] for x in [40,64,88])
 if key=='uai_flow':return ('#8edcd4','#2188d5'),path('M24 74 C48 25 76 23 105 40 C79 38 60 57 51 84 C42 102 26 99 24 74Z','url(#paper)')+path('M23 84 C48 91 68 71 82 53 C99 35 110 44 105 64 C95 93 57 108 23 84Z','#a3f1df')
 # Dedicated pictograms for components supplied by the local diagnostic.
 if key=='bilibili':return ('#ff90bd','#ed5394'),stroke('M43 27 L54 38 M85 27 L74 38',WHITE,5)+rect(25,38,78,57,12,WHITE)+rect(31,44,66,45,8,'#e85599')+stroke('M44 61 L54 57 M74 57 L84 61 M58 77 Q64 83 70 77',WHITE,4)
 if key=='business_suite':return LIGHT,stroke('M64 30 C43 30 28 47 29 66 C30 92 51 102 69 96 C94 87 103 69 94 49 C87 34 74 31 64 42 L40 75','#1666df',16)+stroke('M46 49 L77 83','#02b8db',13)
 if key=='dragons':return ('#5b374e','#241d2c'),path('M19 92 L34 53 L52 58 L44 33 L72 44 L91 22 L92 45 L109 52 L98 70 L77 72 L86 90 L61 104 L42 92Z','#ffc56e')+path('M34 53 L56 78 L42 92 L19 92Z','#de793c')+path('M75 53 L91 49 L82 61Z','#292333')
 if key=='elevenlabs':return LIGHT,rect(43,30,12,68,3,'#16181a')+rect(73,30,12,68,3,'#16181a')
 if key=='flightaware':return ('#358de0','#145aab'),circle(64,64,40,'#1b6ec2')+stroke('M28 64 H100 M64 24 V104 M36 39 Q64 52 92 39 M36 89 Q64 76 92 89', '#77b9f2',2)+path('M55 21 Q64 16 68 25 L71 48 L105 67 V75 L71 66 L70 87 L82 96 V102 L64 96 L46 102 V96 L58 87 L57 66 L23 75 V67 L55 48Z',WHITE)
 if key=='kwai_lite':return ORANGE,rect(26,53,59,42,10,WHITE)+circle(40,43,14,WHITE)+circle(70,39,17,WHITE)+circle(40,43,6,'#f8793b')+circle(70,39,7,'#f8793b')+path('M85 64 L104 53 V93 L85 81Z',WHITE)+path('M51 62 L51 85 L70 73Z','#ff9a4e')+rect(76,86,35,16,7,'#ffffff')+text('LITE',93,98,9,'#d66b28',700)
 if key=='meta_ai':return LIGHT,''.join(stroke(d,c,12) for d,c in [('M64 29 A35 35 0 0 1 99 64','#1676f1'),('M99 64 A35 35 0 0 1 64 99','#8767f5'),('M64 99 A35 35 0 0 1 29 64','#ad55eb'),('M29 64 A35 35 0 0 1 64 29','#20b7e8')])
 if key in ('nova_launcher','nova_prime'):
  mark=path('M64 19 L104 43 V85 L64 109 L24 85 V43Z','#ffffff')+path('M64 33 L91 49 V79 L64 95 L37 79 V49Z','#33465e')+path('M48 81 V47 L80 81 V47', 'none')+stroke('M48 81 V47 L80 81 V47','#ffffff',8)
  if key=='nova_prime':mark+=circle(98,96,17,'#f5b932')+path('M98 83 L102 91 L111 92 L105 99 L106 108 L98 104 L90 108 L91 99 L85 92 L94 91Z','#ffffff')
  return ('#f79a62','#d94b3f') if key=='nova_launcher' else ('#ffdb75','#e59731'),mark
 if key=='yoosee':return SKY,rect(23,33,82,62,16,WHITE)+circle(64,64,25,'#447cbd')+circle(64,64,19,'url(#lens)')+circle(58,58,7,'#79c3f2')+circle(91,45,4,'#43c67a')
 return inherited(key)

def render(name):
 key=name.removeprefix('flow_'); (a,b),mark=design(key)
 # Soft rounded-square silhouette, reduced margin, no external stroke.
 revised=(design_v11(key,rect,circle,path,stroke,text,inherited) or design_v10(key,rect,circle,path,stroke,text,inherited) or design_v9(key,rect,circle,path,stroke,text,inherited) or design_v8(key,rect,circle,path,stroke,text,inherited) or design_v7(key,rect,circle,path,stroke,text,inherited) or design_v6(key,rect,circle,path,stroke,text,inherited) or design_v5(key,rect,circle,path,stroke,text,inherited) or design_v4(key,rect,circle,path,stroke,text,inherited) or design_v3(key,rect,circle,path,stroke,text,inherited) or design_v2(key,rect,circle,path,stroke,text,inherited)) is not None
 extra=LUMINOUS_DEFS if revised else ""
 light='<rect x="5" y="5" width="118" height="118" rx="27" fill="url(#light)"/>' if revised else ""
 xml=f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 128 128"><defs>{lg("bg",a,b)}{DEFS}{extra}<clipPath id="mask"><rect x="5" y="5" width="118" height="118" rx="27"/></clipPath></defs><g clip-path="url(#mask)"><rect x="5" y="5" width="118" height="118" rx="27" fill="url(#bg)"/>{light}{mark}</g></svg>'
 ET.fromstring(xml);(SVG/(name+'.svg')).write_text(xml+'\n')
 raw=cairosvg.svg2png(bytestring=xml.encode(),output_width=1024,output_height=1024)
 master=Image.open(io.BytesIO(raw)).convert('RGBA'); image=master.resize((512,512),Image.Resampling.LANCZOS);alpha=master.getchannel('A').resize((512,512),Image.Resampling.BOX);image.putalpha(alpha);clean=Image.new('RGBA',image.size);clean.paste(image,mask=alpha.point(lambda x:255 if x else 0));clean.save(OUT/(name+'.png'))
if __name__=='__main__':
 entries=json.loads((BASE/'assets/catalog.json').read_text()); names=[e['drawable'] for e in entries]+[e['calendarPrefix']+str(d) for e in entries if e.get('calendarPrefix') for d in range(1,32)]
 for name in names:render(name)
 (OUT/'ic_launcher.png').write_bytes((OUT/'flow_uai_flow.png').read_bytes())
 print(f'{len(names)} recursos renderizados')
