"""Second Luminous round: layered, independently drawn Google, social and AL icons."""

def design_v3(key, rect, circle, path, stroke, text, inherited):
    W='#ffffff'; ink='#20324a'; blue='#4285f4'; green='#34a853'; red='#ea4335'; gold='#fbbc05'
    sky=('#68d0ff','#276cd7'); mint=('#99e9cb','#169b77'); vio=('#c5aaff','#6652d8'); warm=('#ffc49b','#ed6352'); pale=('#f9fdff','#b9d5e9'); dark=('#46566e','#152035'); orange=('#ffd28c','#ee8a30')
    def disk(col='url(#ivory)',shadow='#2860a1'):
        return circle(64,68,44,shadow)+circle(64,62,44,col)
    def panel(col='url(#ivory)',shadow='#2860a1'):
        return rect(20,29,88,83,20,shadow)+rect(20,21,88,83,20,col)
    def document(color,fold,lines):
        return path('M35 20 H76 L99 43 V108 H35 Q28 108 28 101 V27 Q28 20 35 20Z','#225c7d')+path('M31 15 H74 L95 36 V101 H31 Q24 101 24 94 V22 Q24 15 31 15Z',color)+path('M74 15 V36 H95Z',fold)+lines
    if key=='whatsapp_business':
        return mint,disk('url(#ivory)','#0b8154')+path('M29 85 L23 105 L49 95Z',W)+circle(64,62,35,'url(#jade)')+text('B',64,82,53,W,700)
    if key=='messenger':
        return vio, path('M22 61 Q22 25 64 25 Q106 25 106 61 Q106 97 64 99 H50 L29 111 V91 Q22 77 22 61Z','#5546b8')+path('M20 53 Q20 17 64 17 Q108 17 108 53 Q108 91 64 93 H48 L27 105 V84 Q20 72 20 53Z','url(#ivory)')+path('M32 70 L57 40 L73 55 L97 38 L73 72 L57 56Z','#6858e8')
    if key=='signal':
        mark=disk('url(#aqua)','#174ba6')+circle(64,62,34,W)+circle(64,62,29,'#2378d7')+path('M43 82 L37 96 L57 88Z',W)
        mark+= ''.join(circle(x,y,2.4,W) for x,y in [(64,20),(43,25),(28,40),(22,61),(28,82),(86,25),(101,40),(106,61),(101,82),(86,98),(64,103)])
        return sky,mark
    if key=='facebook_lite':
        return pale,panel('url(#ivory)','#9bb9d5')+path('M71 99 H54 V67 H43 V52 H54 V41 Q54 24 74 24 H85 V39 H76 Q71 39 71 46 V52 H84 L81 67 H71Z','#2677df')
    if key=='x':
        return dark,disk('#161c27','#10151c')+stroke('M39 36 L89 88 M86 35 L40 89',W,8)+path('M35 31 H53 L94 94 H76Z','#dce8f4')+path('M44 37 H50 L85 88 H79Z','#161c27')
    if key=='discord':
        return vio,panel('#6c62df','#4535a5')+path('M32 43 Q43 34 53 34 L56 40 Q64 38 72 40 L75 34 Q86 34 96 43 Q108 66 101 83 Q89 94 78 94 L73 85 Q64 88 55 85 L50 94 Q37 92 27 83 Q20 66 32 43Z','url(#ivory)')+circle(48,66,8,'#6254d7')+circle(80,66,8,'#6254d7')
    if key=='linkedin':
        return sky,panel('url(#ivory)','#205eb1')+circle(42,43,8,'#1874bd')+rect(35,57,14,34,3,'#1874bd')+path('M58 57 H71 V63 Q78 53 88 56 Q98 59 98 73 V91 H84 V73 Q84 66 78 66 Q72 66 72 74 V91 H58Z','#1874bd')
    if key=='zoom':
        return sky,disk('url(#ivory)','#185bc2')+rect(28,42,49,42,10,'url(#aqua)')+path('M81 53 L101 43 V83 L81 73Z','#2c87f1')
    if key=='meet':
        return pale,panel('url(#ivory)','#94b4c5')+rect(30,42,55,47,9,green)+path('M30 42 H59 V55 H43 V76 H59 V89 H39 Q30 89 30 80Z',blue)+path('M59 42 H76 Q85 42 85 51 V63 H59Z',gold)+path('M85 54 L102 43 V88 L85 76Z',green)
    if key=='spotify':
        return mint,disk('#153c37','#107452')+''.join(stroke(d,'#74f7a3',w) for d,w in [('M31 50 Q65 39 97 57',8),('M37 64 Q65 55 91 69',7),('M43 78 Q65 72 84 82',6)])
    if key=='reddit':
        return warm,disk('#fb6840','#bb3b2b')+stroke('M64 50 L73 28 L91 33',W,4)+circle(94,34,6,W)+circle(31,62,9,W)+circle(97,62,9,W)+rect(30,48,68,39,20,'url(#ivory)')+circle(49,62,5,'#ee6748')+circle(79,62,5,'#ee6748')+stroke('M48 74 Q64 85 80 74','#ee6748',4)
    if key=='google':
        return pale,disk('url(#ivory)','#99b1cc')+stroke('M86 39 A31 31 0 0 0 43 38',red,13)+stroke('M43 38 A31 31 0 0 0 35 65',gold,13)+stroke('M35 65 A31 31 0 0 0 81 88',green,13)+stroke('M81 88 Q99 79 96 60 H66',blue,13)
    if key in ('docs','sheets','slides'):
        color={'docs':blue,'sheets':green,'slides':gold}[key]; fold={'docs':'#a8d6ff','sheets':'#b2f2c9','slides':'#fff3a8'}[key]
        lines=stroke('M39 51 H80 M39 64 H80 M39 77 H70',W,5) if key=='docs' else (rect(39,49,41,33,3,'none').replace('/>',' stroke="#ffffff" stroke-width="4"/>')+stroke('M39 60 H80 M39 71 H80 M53 49 V82 M67 49 V82',W,2.5) if key=='sheets' else rect(39,49,41,31,3,W)+rect(44,54,31,21,1,'#f7c64c'))
        return {'docs':sky,'sheets':mint,'slides':orange}[key],document(color,fold,lines)
    if key=='translate':
        return sky,rect(48,44,59,60,10,'#1455a3')+rect(45,38,59,60,10,'url(#ivory)')+text('A',77,81,32,blue,700)+rect(19,20,60,59,10,'#1763be')+rect(17,15,60,59,10,'url(#aqua)')+stroke('M29 33 H65 M47 27 V33 M34 42 Q43 59 64 64 M60 34 Q55 51 29 64',W,4)
    if key=='lens':
        return pale,disk('url(#ivory)','#99b1cc')+stroke('M31 49 V35 H49',blue,10)+stroke('M79 35 H97 V49',red,10)+stroke('M31 75 V89 H49',gold,10)+stroke('M97 75 V89 H79',green,10)+circle(64,62,18,'#b8daf9')+circle(64,62,12,blue)
    if key=='authenticator':
        return dark,disk('url(#metal)','#142339')+circle(64,62,32,'#37485f')+stroke('M49 62 V49 Q49 34 64 34 Q79 34 79 49 V62','#e6f4ff',6)+rect(43,55,42,34,9,'url(#aqua)')+circle(64,68,5,W)+rect(62,71,4,9,2,W)
    if key=='wallet':
        return pale,panel('url(#ivory)','#9bb9d5')+rect(31,33,67,46,10,red)+rect(31,42,67,46,10,gold)+rect(31,51,67,46,10,green)+rect(27,60,74,35,10,blue)+rect(74,69,31,17,5,'#75b4f9')+circle(84,77,3,W)
    if key=='home':
        return mint,path('M16 60 L64 18 L112 60 V105 H16Z','#168d83')+path('M18 55 L64 13 L110 55 L99 67 L64 36 L29 67Z',blue)+path('M29 58 L64 35 L99 58 V98 H29Z','url(#ivory)')+rect(50,68,28,30,7,green)+path('M29 58 L64 35 L78 44 L43 75Z',gold)+path('M80 28 L99 46 L99 59 L80 43Z',red)
    if key=='fit':
        return pale,disk('url(#ivory)','#98b8d0')+stroke('M64 90 L35 61 Q21 40 42 34 Q56 29 64 45',blue,10)+stroke('M64 45 Q80 23 95 42 Q107 57 91 72',red,10)+stroke('M91 72 L64 90',green,10)+stroke('M40 66 H51 L57 54 L68 77 L76 66 H87',gold,5)
    if key=='earth':
        return sky,disk('url(#aqua)','#1758b6')+path('M23 46 Q50 30 79 43 Q96 50 104 44 L106 61 Q83 74 56 60 Q32 48 22 62Z','#d8efff')+path('M23 72 Q49 60 75 77 Q91 85 102 73 L97 91 Q74 105 50 90 Q34 80 27 87Z','#86c5f8')
    if key=='news':
        return sky,rect(24,26,78,82,12,'#1854a4')+rect(20,19,78,82,12,'url(#ivory)')+rect(29,29,59,19,5,blue)+rect(30,55,25,24,4,red)+stroke('M63 56 H87 M63 67 H87 M30 88 H87', '#587aa7',4)+rect(83,31,25,66,7,'#d3e7ff')+stroke('M89 43 H101 M89 54 H101 M89 65 H101',green,3)
    if key=='one':
        return pale,disk('url(#ivory)','#9bb7c8')+stroke('M47 48 L64 31',blue,13)+stroke('M64 31 V60',red,13)+stroke('M64 60 V80',gold,13)+stroke('M64 80 V95',green,13)
    if key=='play_games':
        return mint,panel('url(#jade)','#0e825d')+path('M34 43 Q39 36 49 38 H79 Q91 36 95 45 L105 76 Q108 94 93 93 L78 80 H50 L35 93 Q20 94 23 76Z','url(#ivory)')+stroke('M37 59 H55 M46 50 V68','#268b62',5)+circle(80,55,5,'#41b87e')+circle(91,66,5,'#41b87e')
    if key=='classroom':
        return orange,rect(19,30,90,76,13,'#ad6c22')+rect(18,24,92,72,12,'#ffd363')+rect(25,31,78,55,6,'#268c66')+circle(64,48,9,W)+path('M46 73 Q46 59 64 59 Q82 59 82 73Z',W)+circle(37,51,6,'#b5e9ca')+circle(91,51,6,'#b5e9ca')+stroke('M84 90 H101',W,4)
    if key=='arts':
        return vio,panel('url(#ivory)','#6453b8')+path('M29 48 L64 29 L99 48Z','#6658d7')+rect(30,82,68,9,3,'#6658d7')+''.join(rect(x,53,9,25,2,c) for x,c in [(35,blue),(51,red),(67,gold),(83,green)])
    if key=='tasks':
        return sky,disk('url(#ivory)','#1768bc')+circle(64,62,32,'url(#aqua)')+stroke('M45 62 L59 76 L84 47',W,9)+circle(88,39,8,'#b2e5ff')
    if key=='find_hub':
        return mint,disk('url(#ivory)','#248c78')+circle(64,62,32,'#b9ebd5')+circle(64,62,23,'#6acbb2')+circle(64,62,12,'#167d9b')+path('M64 62 L64 30 A32 32 0 0 1 96 62Z','#218cd5')+circle(64,62,5,W)
    if key=='aliexpress':
        return warm,stroke('M44 39 V33 Q44 18 64 18 Q84 18 84 33 V39','#ffc7a5',7)+rect(23,41,82,65,15,'#b74939')+rect(22,34,84,64,15,'url(#ivory)')+stroke('M41 62 Q64 86 88 62','#ec6945',7)+circle(40,57,4,'#ec6945')+circle(89,57,4,'#ec6945')
    if key=='gemini':
        return vio,disk('#e7f2ff','#6854c3')+path('M64 20 Q70 54 108 62 Q71 70 64 104 Q56 70 20 62 Q57 54 64 20Z','url(#aqua)')+path('M64 20 Q70 54 108 62 Q80 55 64 68 Q55 48 64 20Z','#9275f5')
    if key=='assistant':
        return pale,disk('url(#ivory)','#a4bcd0')+circle(46,50,20,blue)+circle(81,44,11,red)+circle(81,74,16,gold)+circle(46,83,9,green)
    if key=='uai_glass':
        return vio,path('M20 49 L64 26 L108 49 L64 74Z','#aaa1f7')+path('M20 64 L64 88 L108 64 V77 L64 101 L20 77Z','#8174dc')+path('M20 49 L64 74 L108 49 V63 L64 88 L20 63Z','url(#aqua)')+path('M20 42 L64 19 L108 42 L64 66Z','url(#ivory)')
    if key=='uai_sentinela':
        return dark,path('M64 17 L105 33 V67 Q105 95 64 112 Q23 95 23 67 V33Z','#101d2f')+path('M64 13 L102 29 V62 Q102 90 64 106 Q26 90 26 62 V29Z','url(#jade)')+path('M64 27 L89 38 V62 Q89 82 64 92 Q39 82 39 62 V38Z','#166a69')+path('M43 61 Q64 41 85 61 Q64 81 43 61Z',W)+circle(64,61,8,'#159d82')
    if key=='uai_teclado':
        return sky,panel('url(#ivory)','#1d61b2')+''.join(rect(x,y,12,12,3,'#76b7f2') for y in (37,53,69) for x in (28,43,58,73,88))+rect(44,86,40,8,3,'#347cd1')
    if key=='uai_cicloviagem':
        return mint,circle(92,35,14,'url(#amber)')+path('M12 88 L48 39 L72 72 L90 50 L116 88Z','#236a80')+circle(37,82,19,'none').replace('/>',' stroke="#ffffff" stroke-width="5"/>')+circle(91,82,19,'none').replace('/>',' stroke="#ffffff" stroke-width="5"/>')+stroke('M37 82 L52 56 L72 82 H37 M72 82 L85 50 H95 M52 56 H69',W,5)
    if key=='tatica_manager':
        return mint,rect(23,22,82,88,13,'#157259')+rect(21,16,82,88,13,'#238b65')+rect(29,25,66,70,5,'none').replace('/>',' stroke="#d9fbea" stroke-width="3"/>')+stroke('M29 60 H95 M53 25 V37 H71 V25 M53 95 V83 H71 V95',W,3)+circle(62,60,13,'none').replace('/>',' stroke="#ffffff" stroke-width="3"/>')+circle(43,44,6,'#ffcf6a')+circle(80,77,6,'#ffcf6a')+stroke('M46 47 L76 73','#ffcf6a',3)
    if key=='uai_music':
        return vio,disk('#322967','#4934a6')+circle(64,62,32,'#5344a2')+circle(64,62,21,'#7561c7')+path('M58 38 L86 31 V73 Q86 86 73 87 Q62 87 62 77 Q62 68 77 67 V47 L67 50 V81 Q67 95 54 96 Q42 96 42 85 Q42 75 58 75Z','url(#ivory)')
    if key=='business_suite':
        return sky,disk('url(#ivory)','#1c5da5')+stroke('M32 81 C39 42 53 31 64 59 C75 89 91 92 97 64 C104 30 84 25 67 49 L42 82','#2478e8',10)+stroke('M32 81 Q45 95 60 72','#31c6ef',10)
    if key=='meta_ai':
        return vio,disk('#eef6ff','#6550b6')+''.join(stroke(d,c,12) for d,c in [('M64 29 A33 33 0 0 1 97 62','#3487f5'),('M97 62 A33 33 0 0 1 64 95','#775df3'),('M64 95 A33 33 0 0 1 31 62','#b86ce7'),('M31 62 A33 33 0 0 1 64 29','#45c5ed')])+circle(64,62,8,'#d0e6ff')
    return None
