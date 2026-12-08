"""Luminous round 3: financial and media apps, with independent layered compositions."""
def design_v4(key, rect, circle, path, stroke, text, inherited):
    W='#ffffff'; ink='#16253b'; sky=('#92dbff','#2879d9'); mint=('#a1ecc4','#179a72'); purple=('#c5a1f5','#6333bb'); red=('#ff9c91','#d52749'); orange=('#ffd19a','#ed7428'); dark=('#53627a','#141d2e'); pale=('#f8fdff','#b8d1e5'); gold=('#fff1a2','#eac035')
    def disk(color, shadow):
        return circle(64,68,43,shadow)+circle(64,61,43,color)
    def panel(color, shadow):
        return rect(18,25,92,86,21,shadow)+rect(18,18,92,86,21,color)
    def shifted(mark,scale=.78,y=1):
        return f'<g transform="translate({64*(1-scale)} {64*(1-scale)+y}) scale({scale})">{mark}</g>'
    def word(value,size,color, y=73):return text(value,64,y,size,color,700)
    if key=='nubank':
        return purple,disk('#7621bc','#50258f')+stroke('M27 82 V54 Q27 39 41 39 Q55 39 55 54 V74 Q55 88 69 88 Q83 88 83 74 V42 M83 43 Q101 34 101 54 V81','url(#ivory)',9)
    if key=='mercado_pago':
        return sky,panel('url(#ivory)','#2163a2')+path('M24 57 L44 40 L59 47 L73 40 L105 65 L87 84 L73 91 L46 82 L24 68Z','#bdeaff')+stroke('M24 57 L44 40 L59 47 L73 40 L105 65 L87 84 L73 91 L46 82 L24 68 M42 62 L57 48 L75 64 M52 72 L73 89 M65 65 L85 82','#1673b7',4)
    if key=='inter':
        return orange,panel('#f57423','#bf4b1f')+word('inter',30,'url(#ivory)',69)+stroke('M36 83 Q64 93 92 82','#ffc78c',4)
    if key=='itau':
        return orange,panel('#19478e','#a54b1c')+word('itaú',34,'#ffe78a',76)+rect(33,86,62,3,1.5,'#6d9ada')
    if key=='bradesco':
        return red,disk('#ca1948','#a32140')+stroke('M28 54 Q53 23 81 43 Q94 51 100 64 M65 36 V91 M47 62 V91 M28 91 H100','url(#ivory)',7)
    if key=='bb':
        return gold,panel('#ffdf48','#b99518')+stroke('M30 51 L52 29 L96 73 L74 95 L45 66 M98 80 L75 102 L30 57 L53 34 L83 65','#1749a2',8)
    if key=='caixa':
        return sky,panel('#1975c9','#17599b')+path('M30 29 H49 L99 98 H80Z','url(#ivory)')+path('M80 29 H99 L49 98 H30 L55 64Z','url(#amber)')
    if key=='caixa_tem':
        return sky,path('M28 39 Q28 25 42 25 H94 Q107 25 107 39 V85 Q107 98 94 98 H52 L28 111 L34 98 Q20 96 20 83 V40Z','#1657a2')+path('M27 32 Q27 20 39 20 H93 Q105 20 105 32 V78 Q105 90 93 90 H51 L27 103 L34 90 Q20 88 20 77 V33Z','url(#ivory)')+word('tem',31,'#186ab7',68)+circle(99,25,8,'url(#amber)')
    if key=='santander':
        return red,disk('#e12639','#a91d36')+path('M64 25 C82 46 71 48 78 61 C92 65 100 76 100 85 C100 97 83 101 64 101 C45 101 28 97 28 85 C28 75 40 65 50 61 C46 51 51 43 57 37 C54 50 59 57 64 61 C72 48 72 37 64 25Z','url(#ivory)')
    if key=='picpay':
        return mint,panel('#129c61','#0d7950')+stroke('M39 91 V30 H65 Q86 30 86 51 Q86 72 65 72 H51','url(#ivory)',10)+rect(73,78,20,20,4,W)+rect(79,84,8,8,1,'#129c61')
    if key=='pagbank':
        return mint,disk('url(#amber)','#18895b')+stroke('M43 89 V35 H66 Q87 35 87 54 Q87 74 66 74 H54','#126e50',10)
    if key=='c6':return dark,panel('#1a2332','#111927')+word('C6',46,'url(#ivory)')+rect(45,89,38,4,2,'#8a99a9')
    if key=='neon':return ('#83f1ec','#168ba9'),disk('#137d99','#116778')+stroke('M38 86 V36 L90 86 V36','url(#ivory)',11)
    if key=='pan':return sky,panel('#1968bf','#184e90')+word('PAN',33,'url(#ivory)')
    if key=='next':return ('#c1fa88','#49bd68'),panel('#d7ff9b','#218e5b')+word('next',32,'#143f32')
    if key=='sicredi':
        return mint,disk('#238c49','#19713d')+''.join(f'<g transform="rotate({i*60} 64 61)">'+path('M65 24 Q94 30 82 50 L64 61Z', 'url(#ivory)' if i%2==0 else '#b4f69b')+'</g>' for i in range(6))
    if key=='sicoob':return mint,disk('#176d62','#166451')+path('M64 23 L104 94 H24Z','url(#ivory)')+path('M64 46 L83 80 H45Z','#176d62')+path('M45 80 L64 46 V80Z','#d4ec65')
    if key=='paypal':return pale,disk('url(#ivory)','#8faec9')+path('M39 30 H73 Q96 30 91 49 Q87 68 65 68 H56 L50 96 H32Z','#153c80')+path('M58 47 H83 Q103 47 98 65 Q94 82 75 82 H68 L63 100 H46Z','#2796d7')
    if key=='wise':return ('#d8fa9b','#6dc355'),panel('#d1f883','#429b47')+stroke('M28 41 H57 L43 62 H65 L51 85 M76 41 L86 84 L103 41','#194a30',9)
    if key=='recargapay':return purple,disk('url(#ivory)','#55249c')+path('M68 25 L38 68 H60 L54 97 L90 51 H67Z','#7436bd')
    if key=='youtube_music':return red,disk('#d81e38','#a7223b')+circle(64,61,34,'url(#ivory)')+circle(64,61,29,'#e8314c')+path('M54 44 L81 61 L54 78Z',W)
    if key=='apple_music':return ('#ffafac','#e24c79'),disk('#d93968','#ad3460')+path('M51 39 L91 29 V75 Q91 90 76 91 Q62 89 66 79 Q70 71 82 72 V46 L60 51 V88 Q60 101 47 102 Q32 101 34 90 Q37 79 51 80Z','url(#ivory)')
    if key=='deezer':return purple,disk('#57369f','#43287e')+path('M64 95 L33 68 Q16 46 36 34 Q51 25 64 44 Q77 25 92 34 Q112 46 95 68Z','url(#ivory)')+stroke('M33 52 H95 M43 64 H85 M54 76 H74','#a96bf1',4)
    if key=='amazon_music':return ('#94e8ea','#127eab'),panel('#127eaa','#176a8b')+word('music',25,'url(#ivory)',59)+stroke('M31 73 Q64 94 97 73 M86 71 L98 73 L94 85','#acf5ef',5)
    if key=='soundcloud':
        return orange,panel('#e97425','#b44a16')+''.join(rect(24+i*6,82-h,3.5,h,1.7,'url(#ivory)') for i,h in enumerate([15,26,37,28,42,35]))+circle(76,57,24,'url(#ivory)')+circle(96,69,14,'url(#ivory)')+rect(55,65,42,18,8,'url(#ivory)')
    if key=='tidal':return dark,disk('#131d2b','#0d1421')+''.join(path(f'M{x} {y-10} L{x+10} {y} L{x} {y+10} L{x-10} {y}Z','url(#ivory)') for x,y in [(42,43),(64,43),(86,43),(64,65),(64,87)])
    if key=='shazam':return sky,disk('url(#ivory)','#2164a8')+stroke('M44 66 L65 46 Q77 36 87 48 Q96 59 82 73 L74 81 M84 56 L63 76 Q51 86 41 74 Q32 63 45 50 L53 42','#197bdd',8)
    if key=='musixmatch':return red,panel('#e64650','#ad2941')+stroke('M34 84 V40 L49 58 L64 45 L79 58 L94 40 V84','url(#ivory)',8)+stroke('M49 76 L64 91 L79 76','#ffbd9f',5)
    if key=='poweramp':return dark,disk('url(#deep_lens)','#101a2b')+circle(64,61,34,'#132c43')+stroke('M31 61 H41 L49 47 L57 78 L64 35 L73 85 L81 49 L89 61 H98','#85e8ff',4)
    if key=='netflix':return dark,panel('#171b26','#0c1119')+path('M39 24 H55 V99 H39Z','#a70e27')+path('M73 24 H89 V99 H73Z','#b51329')+path('M39 24 H55 L89 99 H73Z','url(#coral)')
    if key=='prime_video':return sky,panel('#146bb3','#17518e')+word('prime',25,'url(#ivory)',59)+stroke('M30 74 Q64 94 98 74 M87 72 L99 74 L95 85','#b9edff',5)
    if key=='disney_plus':return dark,panel('#173962','#111e35')+stroke('M25 51 Q64 18 103 51','#86e2ff',4)+word('Disney+',20,'url(#ivory)',76)
    if key=='hbo_max':return ('#b5a2ff','#423ca4'),panel('#38318b','#2c2576')+word('HBO',24,'url(#ivory)',52)+word('max',32,'#dacbff',83)
    if key=='globoplay':return red,disk('url(#coral)','#a82446')+circle(64,61,31,'url(#ivory)')+path('M54 43 L81 61 L54 79Z','#e8374d')
    if key=='paramount_plus':
        _,mark=inherited(key);return sky,disk('url(#ivory)','#2165ac')+shifted(mark,.83,-3)
    if key=='crunchyroll':return orange,disk('url(#ivory)','#bd5318')+path('M96 41 A34 34 0 1 0 93 84 A28 28 0 1 1 96 41Z','#ef7928')+circle(76,54,12,'#ffae65')
    if key=='twitch':return purple,panel('#6344bd','#49349a')+path('M31 29 H97 V70 L76 91 H61 L46 103 V91 H31Z','url(#ivory)')+path('M40 38 H88 V66 L71 83 H55 L47 91 V80 H40Z','#6443be')+stroke('M57 48 V65 M74 48 V65',W,5)
    if key=='pluto_tv':return dark,panel('#222936','#101620')+word('pluto',28,'url(#ivory)',57)+rect(40,69,48,23,11,'url(#amber)')+word('tv',16,ink,86)
    if key=='vlc':return orange,panel('#f38737','#bc531d')+path('M55 23 Q64 17 73 23 L91 89 H37Z','url(#ivory)')+path('M50 42 H78 L83 58 H45Z','#e66e22')+path('M41 73 H87 L91 89 H37Z','#e66e22')+rect(26,90,76,9,4,'url(#ivory)')
    if key=='binance':
        _,mark=inherited(key);return dark,disk('#172333','#101827')+shifted(mark,.86,-3)
    return None
