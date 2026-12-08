"""Distinct Flow art direction: original layered system symbols, brand-aware tiles.
No firmware assets. Coordinates use the shared 128-unit viewport.
"""

import math

def design_v2(key, rect, circle, path, stroke, text, inherited):
    W='#ffffff'; ink='#26354a'; blue='#1678e8'; green='#16ab68'; red='#f33b55'; pale=('#ffffff','#e6eef4'); sky=('#4bd5ff','#146ce5'); lime=('#67e87e','#09a955'); orange=('#ffcc68','#f17b24'); violet=('#b7a3ff','#6155d9'); dark=('#414f65','#141e30')
    if key=='calendar' or key.startswith('calendar_day_'):
        day=key.rsplit('_',1)[-1] if key!='calendar' else None
        mark=rect(21,24,86,86,14,'#b9c9da')+rect(20,19,86,86,14,W)+path('M20 33 Q20 19 34 19 H92 Q106 19 106 33 V43 H20Z','url(#coral)')+rect(39,14,7,19,3,'#f5dce0')+rect(82,14,7,19,3,'#f5dce0')
        if day: mark+=text(day,63,88,45,ink,600)
        else: mark+=''.join(rect(x,y,11,11,3,'#8b9db5') for y in (56,72,88) for x in (38,58,78))
        return (('#ffd4d8','#f6858f'),mark)
    if key=='phone':
        return lime, path('M30 32 Q36 22 44 28 L58 42 Q63 48 57 54 L49 61 Q58 77 73 84 L81 75 Q87 69 93 75 L105 88 Q111 94 102 102 Q91 114 73 106 Q34 90 22 55 Q18 43 30 32Z','#087d4b')+path('M30 26 Q36 20 43 26 L56 40 Q61 46 55 51 L47 58 Q56 75 72 81 L80 73 Q85 68 91 73 L104 86 Q110 92 102 99 Q91 109 75 102 Q35 85 23 50 Q19 37 30 26Z','url(#ivory)')+stroke('M73 25 Q95 28 102 51','#d2ffdf',5)+stroke('M76 39 Q87 41 90 52','#d2ffdf',4)
    if key=='messages':
        return sky, rect(39,47,70,53,20,'#0e64c7')+path('M32 26 H84 Q104 26 104 45 V69 Q104 89 84 89 H56 L30 103 L36 87 Q21 84 21 67 V46 Q21 26 32 26Z','url(#ivory)')+''.join(circle(x,58,5,'#268fd7') for x in (44,62,80))
    if key=='contacts':
        return (('#f9cb75','#f18c36'),rect(28,20,72,88,16,'#bf682a')+rect(22,16,78,88,14,'url(#ivory)')+rect(91,33,15,13,4,'#ff7a60')+rect(91,53,15,13,4,'#ffd356')+rect(91,73,15,13,4,'#69c4f1')+circle(58,46,16,'#ff9e48')+path('M34 84 Q34 62 58 62 Q82 62 82 84 V89 H34Z','url(#amber)'))
    if key=='camera':
        return (('#738297','#202b3a'),rect(18,38,92,63,15,'#131c2a')+path('M37 37 L46 26 H82 L91 37Z','#d9e8f6')+rect(18,32,92,62,15,'url(#metal)')+circle(65,63,32,'#677e9b')+circle(65,63,27,'#182637')+circle(65,63,21,'url(#deep_lens)')+circle(57,54,8,'#77b8ff')+circle(75,75,5,'#765cba')+circle(96,43,4,'#fff4cb'))
    if key=='gallery' or key=='gallery_go':
        return (('#fff8ed','#f3dfec'),rect(21,25,85,79,17,'#d6bed1')+rect(18,19,87,80,17,'url(#ivory)')+circle(77,40,13,'url(#amber)')+path('M23 82 L49 49 Q53 44 58 49 L77 73 L86 62 Q90 58 96 65 L100 70 V92 H23Z','url(#jade)')+path('M23 83 L48 64 L66 91 H23Z','#43b5f5')+(circle(99,96,12,'#298ef2')+path('M94 90 L105 96 L94 102Z',W) if key=='gallery_go' else ''))
    if key=='browser':
        return sky,circle(64,65,45,'#1463c9')+circle(64,60,43,'url(#aqua)')+stroke('M29 45 Q64 67 99 45 M29 76 Q64 55 99 76 M64 19 Q30 60 64 103 Q98 60 64 19','#b4edff',3)+path('M85 34 L73 70 L40 87 L54 52Z',W)+path('M85 34 L73 70 L54 52Z','#ff6b58')
    if key=='email' or key=='gmail':
        mark=rect(17,37,94,64,14,'#a7c4db')+rect(17,29,94,64,14,'url(#ivory)')+path('M18 82 L48 55 L64 65 L80 55 L110 82 V87 Q110 93 103 93 H25 Q18 93 18 87Z','#d9e8f6')
        if key=='gmail': mark+=stroke('M23 41 L64 69 L105 41','#e84648',9)+stroke('M23 41 V81','#4285ef',8)+stroke('M105 41 V81','#31a853',8)+stroke('M91 51 L105 41','#f5bc35',8)
        else: mark+=path('M17 40 Q17 29 29 29 H99 Q111 29 111 40 L64 72Z','url(#aqua)')+stroke('M25 43 L64 68 L103 43',W,3)
        return sky if key=='email' else ('#ffb49a','#ee6368'),mark
    if key=='clock':
        return dark,circle(64,67,46,'#111925')+circle(64,60,45,'url(#ivory)')+''.join(stroke(f'M{64+36*math.sin(i*math.pi/6):.2f} {60-36*math.cos(i*math.pi/6):.2f} L{64+31*math.sin(i*math.pi/6):.2f} {60-31*math.cos(i*math.pi/6):.2f}',ink,2.5) for i in range(12))+stroke('M64 60 L46 45 M64 60 L80 36',ink,5)+stroke('M64 60 L75 87','#f65b50',2.5)+circle(64,60,4,'#f65b50')
    if key=='maps':
        return (('#77dfcc','#2eab9d'),path('M17 36 L46 24 L79 36 L111 24 V94 L79 106 L46 94 L17 106Z','#147c7f')+path('M17 30 L46 18 L79 30 L111 18 V88 L79 100 L46 88 L17 100Z','#c7f0e1')+path('M46 18 V88 L79 100 V30Z','#a0d8e9')+stroke('M23 79 L50 53 L74 65 L104 41',W,9)+path('M64 25 A22 22 0 0 1 86 47 Q86 62 64 84 Q42 62 42 47 A22 22 0 0 1 64 25Z','url(#coral)')+circle(64,47,8,W))
    if key=='weather':
        return sky,circle(79,43,25,'url(#amber)')+path('M24 86 A18 18 0 0 1 35 53 A26 26 0 0 1 84 60 A18 18 0 1 1 91 96 H37 Q23 96 24 86Z','#237cd7')+path('M23 80 A18 18 0 0 1 35 47 A26 26 0 0 1 84 54 A18 18 0 1 1 91 90 H37 Q22 90 23 80Z','url(#ivory)')
    if key=='music':
        return (('#ff9493','#d93b78'),circle(64,65,43,'#b73561')+circle(64,60,42,'url(#ivory)')+path('M58 39 L85 32 V70 Q85 83 73 84 Q62 85 62 76 Q62 66 76 65 V47 L66 50 V79 Q66 91 54 92 Q42 92 42 83 Q42 72 58 72Z','url(#coral)'))
    if key=='videos' or key=='youtube' or key=='youtube_studio':
        col=('#ff987b','#eb324d') if key!='videos' else orange
        if key=='youtube_studio':
            gear=''.join(rect(56,16,16,18,4,'#c82745').replace('/>',f' transform="rotate({i*45} 64 64)"/>') for i in range(8))
            return col,gear+circle(64,64,40,'#bf2243')+circle(64,60,36,'url(#ivory)')+path('M54 39 L85 60 L54 81Z','url(#coral)')
        return col,rect(17,40,94,58,19,'#b63c42')+rect(17,32,94,58,19,'url(#ivory)')+path('M52 45 Q50 44 50 49 V74 Q50 79 55 76 L81 63 Q85 61 81 58Z','url(#coral)' if key=='youtube' else 'url(#amber)')
    if key=='notes':
        return orange,rect(28,22,76,86,12,'#bf8328')+rect(23,17,77,86,12,'url(#ivory)')+rect(23,17,77,25,10,'url(#amber)')+stroke('M37 54 H86 M37 68 H86 M37 82 H69','#e3b45d',3)+path('M64 91 L71 75 L99 47 L109 57 L81 85Z','#f8a339')+path('M64 91 L71 75 L81 85Z','#805a40')
    if key=='calculator':
        return dark,rect(25,18,79,93,15,'#101c2e')+rect(21,14,79,93,15,'url(#metal)')+rect(30,23,61,24,6,'#405a67')+text('0',78,42,20,'#e4fff1')+''.join(rect(x,y,15,13,4,'#ffb64c' if x==76 else '#f5f8fc') for y in (56,74,92) for x in (32,54,76))
    if key in ('files','file_manager_plus','github_manager'):
        col=orange if key!='github_manager' else violet
        mark=path('M16 40 Q16 30 26 30 H49 L60 42 H101 Q111 42 111 52 V98 H16Z','#a97731' if key!='github_manager' else '#5848be')+path('M16 35 Q16 25 26 25 H49 L60 37 H101 Q111 37 111 47 V91 H16Z','url(#amber)' if key!='github_manager' else '#b4a5ff')+rect(19,47,90,47,10,'url(#ivory)')
        if key=='file_manager_plus':mark+=stroke('M64 57 V83 M51 70 H77','#dc9331',6)
        elif key=='github_manager':mark+=stroke('M45 57 V79 Q45 83 52 83 H83 M45 58 Q45 71 67 71 H83','#6651d9',5)+''.join(circle(x,y,6,'#6651d9') for x,y in [(45,57),(45,82),(83,71),(83,83)])
        else:mark+=stroke('M43 62 H85 M43 76 H72','#e8ae50',4)
        return col,mark
    if key=='settings':
        gear=''.join(rect(56,17,16,21,5,'#9baec4').replace('/>',f' transform="rotate({i*45} 64 64)"/>') for i in range(8))
        return (('#aab8cc','#536781'),gear+circle(64,66,39,'#72869e')+circle(64,60,38,'url(#ivory)')+circle(64,60,25,'#4f637c')+circle(64,60,17,'url(#metal)')+circle(64,60,8,'#66809b'))
    if key=='store' or key=='shopee':
        bg=sky if key=='store' else orange; hue='#2187e5' if key=='store' else '#ef742b'
        return bg,stroke('M47 39 V32 Q47 16 64 16 Q81 16 81 32 V39','#b6d5ed' if key=='store' else '#ffe3b1',7)+rect(22,36,84,72,15,'#1767b8' if key=='store' else '#c45a21')+rect(22,30,84,72,15,'url(#ivory)')+(path('M48 48 L86 66 L48 85Z',hue) if key=='store' else text('S',64,85,49,hue,700))
    if key=='security':
        return lime,path('M64 20 L104 35 V64 Q104 94 64 111 Q24 94 24 64 V35Z','#078b58')+path('M64 15 L102 30 V60 Q102 89 64 105 Q26 89 26 60 V30Z','url(#ivory)')+path('M64 28 L90 39 V61 Q90 81 64 92 Q38 81 38 61 V39Z','url(#jade)')+stroke('M49 60 L60 72 L81 49',W,7)
    if key=='tools':
        return violet,''.join(rect(x,y,40,40,10,'#7367cf')+rect(x,y-4,40,40,10,'url(#ivory)') for x,y in [(20,24),(68,24),(20,72),(68,72)])+stroke('M30 42 H50 M40 32 V52 M78 42 H98 M30 90 L50 78 M78 82 H98 M78 91 H98','#6556ce',5)
    if key in ('whatsapp','telegram','facebook','instagram','tiktok','chatgpt','chrome','kwai','clapper','alstudio','flow','uai_flow','drive'):
        # Keep brand marks legible; new composition and inner light treatment, not a copied icon tile.
        if key=='chrome':
            mark=circle(64,66,43,'#b3c3d0')+circle(64,60,43,'#ec4641')+path('M64 60 H107 A43 43 0 0 1 42 97Z','#f8c445')+path('M64 60 L42 97 A43 43 0 0 1 27 39 L43 24Z','#36ae68')+circle(64,60,22,W)+circle(64,60,18,'url(#aqua)')
            return ('#e0f6ff','#83b3e8'),mark
        if key=='drive':
            mark=path('M49 23 H78 L111 82 L96 106 H31 L17 82Z','#b1c5d9')+path('M50 18 H77 L45 75 H18Z','#2aa85f')+path('M77 18 L110 75 H80 L48 18Z','#f8c747')+path('M18 75 H110 L95 101 H32Z','#4388ea')+path('M64 43 L45 75 H82Z','#f1f7ff')
            return ('#d0f3f5','#7cb9ee'),mark
        if key in ('alstudio','clapper','kwai'):
            bg=sky if key=='alstudio' else orange
            if key=='kwai':return bg,circle(42,40,18,'url(#ivory)')+circle(77,39,22,'url(#ivory)')+circle(42,40,7,'#ed892e')+circle(77,39,9,'#ed892e')+rect(20,54,77,49,15,'url(#ivory)')+path('M92 65 L112 54 V101 L92 88Z','#ffe7aa')+path('M48 66 L74 79 L48 92Z','#ed892e')
            return bg,rect(19,47,90,60,14,'#135ca8' if key=='alstudio' else '#c76129')+rect(19,42,90,59,14,'url(#ivory)')+path('M19 41 L103 15 L108 32 L24 58Z','#e8f1ff')+''.join(path(f'M{x} {y} l11 -3 l11 14 l-11 3Z','#2f8fea' if key=='alstudio' else '#f48b36') for x,y in [(28,38),(52,30),(76,23)])+path('M52 58 L82 73 L52 88Z','#2685e6' if key=='alstudio' else '#f27a32')
        if key=='flow':return dark,path('M22 42 L101 60 L101 79 L22 99Z','#102239')+path('M21 31 L99 53 V76 L21 97Z','url(#ivory)')+path('M21 31 L99 53 L21 42Z','#70e1e5')+path('M21 87 L99 76 L21 97Z','#ffc778')+path('M99 53 L109 45 V85 L99 76Z','#92e2f2')
        if key=='uai_flow':return ('#69d9cc','#2464d9'),path('M15 81 C35 27 70 14 111 39 C82 29 66 51 54 81 Q41 111 15 81Z','url(#ivory)')+path('M18 88 C50 100 74 68 88 45 Q109 24 110 54 C112 88 69 115 18 88Z','url(#aqua)')
        if key=='whatsapp':return lime,circle(64,64,43,'#0d8b54')+circle(64,59,42,'url(#ivory)')+path('M33 82 L24 101 L47 92Z',W)+circle(64,59,34,'#23bf69')+path('M45 39 Q49 35 53 41 L60 52 L54 58 Q61 70 72 74 L79 67 L90 76 Q93 81 85 87 Q71 94 52 75 Q34 57 40 45Z',W)
        if key=='telegram':return sky,circle(64,65,43,'#0871b7')+circle(64,59,43,'url(#ivory)')+path('M28 58 L97 32 L82 88 L64 71 L53 85 L51 67Z','url(#aqua)')+path('M51 67 L84 43 L64 71 L53 85Z','#2d80c8')
        if key=='facebook':return sky,circle(64,66,43,'#1263c3')+circle(64,60,43,'url(#aqua)')+path('M71 98 H55 V65 H43 V50 H55 V40 Q55 22 76 22 H86 V37 H77 Q71 37 71 45 V50 H85 L83 65 H71Z',W)
        if key=='instagram':return ('#f8b56b','#b14de6'),rect(19,23,90,90,23,'#b04491')+rect(19,16,90,90,23,'url(#social)')+stroke('M48 31 H80 Q93 31 93 44 V78 Q93 91 80 91 H48 Q35 91 35 78 V44 Q35 31 48 31Z',W,6)+circle(64,61,19,W)+circle(64,61,13,'#e26a9a')+circle(85,40,4,W)
        # TikTok and ChatGPT: preserve inherited marks to protect recognizability.
        _,mark=inherited(key)
        return (dark if key=='tiktok' else ('#87d6c5','#2f8f81')),circle(64,65,43,'#101927' if key=='tiktok' else '#2b786c')+circle(64,60,43,'#253248' if key=='tiktok' else 'url(#ivory)')+f'<g transform="translate(6.4 3.4) scale(.9)">{mark}</g>'
    return None
