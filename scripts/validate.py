from pathlib import Path
import json,struct,xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[1]/'app/src/main'
entries=json.loads((base/'assets/catalog.json').read_text())
names={e['drawable'] for e in entries}
assert len(names)==len(entries) and names
for name in names:
    data=(base/'res/drawable-nodpi'/f'{name}.png').read_bytes()
    assert data[:8]==b'\x89PNG\r\n\x1a\n'
    assert struct.unpack('>II',data[16:24])==(512,512)
    assert data[25]==6, name
for f in ('appfilter','drawable'):
    content=(base/f'assets/{f}.xml').read_bytes()
    assert content==(base/f'res/xml/{f}.xml').read_bytes()
    tree=ET.fromstring(content)
    assert all(x.get('drawable') in names for x in tree.findall('item'))
    if f=='drawable': assert {x.get('drawable') for x in tree.findall('item')}==names
    if f=='appfilter':
        components=[x.get('component') for x in tree.findall('item')]
        assert len(components)==len(set(components))
        expected={('ComponentInfo{'+c+'}',e['drawable']) for e in entries for c in e['components']}
        assert expected=={(x.get('component'),x.get('drawable')) for x in tree.findall('item')}
        print(f'{len(components)} associações candidatas')
for f in base.rglob('*.xml'): ET.parse(f)
print(f'{len(names)} ícones PNG RGBA 512×512; XML e catálogo consistentes.')

# Atributo introduzido na API 27 não pode estar em tema base para minSdk 23.
base_styles=ET.parse(base/'res/values/styles.xml').getroot()
modern_styles=ET.parse(base/'res/values-v27/styles.xml').getroot()
assert not any(i.get('name')=='android:windowLightNavigationBar' for i in base_styles.iter('item'))
assert any(i.get('name')=='android:windowLightNavigationBar' and i.text=='true' for i in modern_styles.iter('item'))
assert modern_styles.find('style').get('parent')=='BaseAppTheme'
print('Temas de navegação separados por API 27; tema base preservado.')

# Dynamic calendars must cover all 31 dates, with a matching static fallback.
calendar_entries=[e for e in entries if e.get('calendarPrefix')]
assert calendar_entries
expected_calendars={("ComponentInfo{"+c+"}",e['calendarPrefix']) for e in calendar_entries for c in e['components']}
root=ET.parse(base/'assets/appfilter.xml').getroot()
assert expected_calendars=={(x.get('component'),x.get('prefix')) for x in root.findall('calendar')}
for e in calendar_entries:
    variants=[]
    for day in range(1,32):
        name=e['calendarPrefix']+str(day)
        assert name not in names
        data=(base/'res/drawable-nodpi'/f'{name}.png').read_bytes()
        assert data[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',data[16:24])==(512,512) and data[25]==6
        variants.append(data)
    assert len(set(variants))==31
assert {x.text for x in ET.parse(base/'res/values/icon_pack.xml').find('string-array')}==names
print(f'{len(expected_calendars)} associações de calendário dinâmico; 31 variantes únicas por calendário.')

# The active SVG masters must not reintroduce the external white rim.
root_dir=base.parents[2]
masters={p.stem:p for p in (root_dir/'artwork/flow').glob('flow_*.svg')}
expected=names|{e['calendarPrefix']+str(d) for e in calendar_entries for d in range(1,32)}
assert set(masters)==expected
for name,path in masters.items():
    assert 'stroke="url(#rim)"' not in path.read_text(), name
    ET.parse(path)
assert {p.stem for p in (base/'res/drawable-nodpi').glob('*.png')}==expected|{'ic_launcher'}
assert (base/'res/drawable-nodpi/ic_launcher.png').read_bytes()==(base/'res/drawable-nodpi/flow_uai_flow.png').read_bytes()
assert len(json.loads((root_dir/'reference/glass_catalog.json').read_text()))==373
assert len(list((root_dir/'reference/svg').glob('*.svg')))==404
print(f'{len(masters)} fontes Flow sem contorno externo; biblioteca Glass preservada fora do APK.')
gradle=(root_dir/'app/build.gradle').read_text()
assert "applicationId 'alsistemas.uaiflow'" in gradle and "namespace 'alsistemas.uaiflow'" in gradle
assert 'compileSdk 36' in gradle
assert (base/'java/alsistemas/uaiflow/MainActivity.java').exists()
assert (base/'java/alsistemas/uaiflow/UpdateCenter.java').exists()
assert 'alsistemas.uaiflow' in (root_dir/'scripts/release_metadata.py').read_text()
assert 'UaiFlow-' in (root_dir/'scripts/sign-apk.sh').read_text()
assert 'UaiFlow-' in (root_dir/'scripts/publish-release.sh').read_text()
assert 'Uai Flow' in (base/'AndroidManifest.xml').read_text()
assert all(e['drawable'].startswith('flow_') for e in entries)
print('Identidade, recursos, pacote e nomes de release independentes do Glass.')

# Regressão: componentes reais fornecidos pelo usuário no diagnóstico 1.0.4.
fixture=json.loads((root_dir/'reference/diagnostic_1_0_4_pending.json').read_text())
component_map={c:e['drawable'] for e in entries for c in e['components']}
assert len(fixture['pending'])==37
assert all(component_map.get(x['component'])==x['drawable'] for x in fixture['pending'])
assert len({x['component'] for x in fixture['pending']})==37
print('37/37 componentes pendentes do diagnóstico associados exatamente.')

# Biblioteca de referência completamente convertida.
reference_entries=json.loads((root_dir/'reference/glass_catalog.json').read_text())
reference_names={e['drawable'].replace('glass_', 'flow_', 1) for e in reference_entries}
assert reference_names <= names
assert len(names-reference_names)>=12
print(f'{len(reference_names)}/{len(reference_entries)} referências Glass convertidas; {len(names-reference_names)} ícones adicionais no Flow.')

# Fase de diferenciação Luminous: verificar recursos, dimensões e referências.
phase=json.loads((root_dir/'reference/round_1_0_8.json').read_text())
assert len(set(phase['redesigned']))==40 and set(phase['redesigned'])<=names
for name in phase['redesigned']+[f'flow_calendar_day_{day}' for day in range(1,32)]:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
assert '>31</text>' not in masters['flow_calendar'].read_text()
print('40 ícones Luminous + 31 datas; calendário estático sem dia fixo.')

phase2=json.loads((root_dir/'reference/round_1_0_9.json').read_text())
assert len(set(phase2['redesigned']))==40 and set(phase2['redesigned'])<=names
assert not set(phase2['redesigned'])&set(phase['redesigned'])
for name in phase2['redesigned']:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
print('80 ícones revisados em duas rodadas Luminous.')

phase3=json.loads((root_dir/'reference/round_1_0_10.json').read_text())
assert len(set(phase3['redesigned']))==40 and set(phase3['redesigned'])<=names
assert not set(phase3['redesigned']) & (set(phase['redesigned'])|set(phase2['redesigned']))
for name in phase3['redesigned']:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art

print('120 ícones revisados em três rodadas Luminous.')

phase4=json.loads((root_dir/'reference/round_1_0_11.json').read_text())
assert len(set(phase4['redesigned']))==40 and set(phase4['redesigned'])<=names
assert not set(phase4['redesigned']) & (set(phase['redesigned'])|set(phase2['redesigned'])|set(phase3['redesigned']))
for name in phase4['redesigned']:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art

print('160 ícones revisados em quatro rodadas Luminous.')

phase5=json.loads((root_dir/'reference/round_1_0_12.json').read_text())
prior=set().union(*(set(x['redesigned']) for x in (phase,phase2,phase3,phase4)))
assert len(prior)==160
assert len(set(phase5['redesigned']))==40 and set(phase5['redesigned'])<=names
assert not set(phase5['redesigned']) & prior
assert set(phase5['redesigned'])=={e['drawable'] for e in entries if e['category'] in ('Jogos e plataformas','Aplicativos brasileiros')}
for name in phase5['redesigned']:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
assert "versionCode 18; versionName '1.0.17'" in gradle
print('200 ícones revisados em cinco rodadas Luminous.')

phase6=json.loads((root_dir/'reference/round_1_0_13.json').read_text())
prior |= set(phase5['redesigned'])
assert len(prior)==200
assert len(set(phase6['redesigned']))==40 and set(phase6['redesigned'])<=names
assert not set(phase6['redesigned']) & prior
assert set(phase6['redesigned']) == (set(json.loads((root_dir/'reference/round_1_0_5.json').read_text()))-prior)|{'flow_dimo','flow_podcasts'}
for name in phase6['redesigned']:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
print('240 ícones revisados em seis rodadas Luminous.')

phase7=json.loads((root_dir/'reference/round_1_0_14.json').read_text())
prior |= set(phase6['redesigned'])
assert len(prior)==240
new=set(phase7['redesigned'])
assert len(new)==40 and new<=names and not new & prior
assert new==set(json.loads((root_dir/'reference/round_1_0_6.json').read_text()))
for name in new:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
print('280 ícones revisados em sete rodadas Luminous.')

phase8=json.loads((root_dir/'reference/round_1_0_15.json').read_text())
prior |= set(phase7['redesigned'])
new=set(phase8['redesigned'])
assert len(prior)==280 and len(new)==40 and new<=names and not new & prior
for name in new:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
print('320 ícones revisados em oito rodadas Luminous.')

phase9=json.loads((root_dir/'reference/round_1_0_16.json').read_text())
prior |= set(phase8['redesigned'])
new=set(phase9['redesigned'])
assert len(prior)==320 and len(new)==40 and new<=names and not new & prior
assert phase9['revisited']==['flow_chatgpt'] and 'flow_chatgpt' in prior
for name in new|set(phase9['revisited']):
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
print('360 ícones revisados em nove rodadas Luminous; ChatGPT revisitado sem dupla contagem.')

phase10=json.loads((root_dir/'reference/round_1_0_17.json').read_text())
prior |= set(phase9['redesigned'])
new=set(phase10['redesigned'])
assert len(prior)==360 and len(new)==25 and not new & prior and prior|new==names
for name in new:
    art=masters[name].read_text()
    assert 'id="light"' in art and 'fill="url(#light)"' in art
    assert 'stroke="url(#rim)"' not in art
print('385/385 ícones distintos revisados em dez rodadas Luminous.')
