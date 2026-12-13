"""Esporta il catalogo AIFA di Armadietto (catalog.sqlite) in file JSON statici
per il catalogo consultabile (index.html).

Sorgente: armadietto-ios/App/Resources/Catalog/catalog.sqlite, generato da
armadietto-ios/tools/aifa-catalog/build_catalog.py dal CSV AIFA
confezioni_fornitura.csv. Tabelle: products, packages, ingredients, meta.

Uscita (in prototipo-dashboard-farmacia/catalogo/, la usa la voce
«Strumenti › Catalogo farmaci» del Banco digitale):
  index.json      un elemento per farmaco, per la ricerca e i filtri
  p/NNN.json      200 blocchi con tutti i dati di farmaci e confezioni
  meta.json       data del dataset e conteggi

Uso: python3 build.py [percorso di catalog.sqlite] [cartella di uscita]
"""
import json, sqlite3, sys, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent / 'armadietto-ios/App/Resources/Catalog/catalog.sqlite'
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent / 'prototipo-dashboard-farmacia/catalogo'
SHARDS = 200

def shard(cod):
    return zlib.crc32(cod.encode()) % SHARDS

def main():
    db = sqlite3.connect(f'file:{SRC}?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    (OUT / 'p').mkdir(parents=True, exist_ok=True)
    meta = {r['key']: r['value'] for r in db.execute('select key, value from meta')}
    ingr = {}
    for r in db.execute('select cod_farmaco, name from ingredients order by cod_farmaco, sort_order'):
        ingr.setdefault(r['cod_farmaco'], []).append(r['name'])
    pk = {}
    for r in db.execute('select * from packages order by codice_aic'):
        d = {k: r[k] for k in r.keys() if k != 'cod_farmaco' and r[k] not in (None, '')}
        pk.setdefault(r['cod_farmaco'], []).append(d)
    index, blocks = [], [dict() for _ in range(SHARDS)]
    for r in db.execute('select * from products order by denominazione, cod_farmaco'):
        p = {k: r[k] for k in r.keys() if r[k] not in (None, '')}
        for k in ('codice_atc_all', 'forme_distinte'):
            p[k] = json.loads(p.get(k) or '[]')
        cod = p['cod_farmaco']
        p['ingredients'] = ingr.get(cod, [])
        # le confezioni tengono solo i campi diversi dal farmaco (la pagina li ricompone)
        same = {'denominazione': p['denominazione'], 'forma': p.get('forma_prevalente'), 'codice_atc': p.get('codice_atc'),
                'pa_associati': p.get('pa_prevalente'), 'stato_amministrativo': p.get('stato_amministrativo'),
                'tipo_procedura': p.get('tipo_procedura'), 'fornitura_code': p.get('fornitura_code'),
                'requires_prescription': p.get('requires_prescription')}
        p['packages'] = [{k: v for k, v in x.items() if not (k in same and same[k] == v) and k != 'cod_confezione'} for x in pk.get(cod, [])]
        blocks[shard(cod)][cod] = p
        stati = sorted({x.get('stato_amministrativo', '') for x in p['packages']} - {''})
        # c, nome, principi attivi, ATC, ditta, forma, fornitura, ricetta, n. confezioni, stati, omeopatico
        index.append([cod, p['denominazione'], ' / '.join(p['ingredients']) or p.get('pa_prevalente', ''), p.get('codice_atc', ''),
                      p.get('ragione_sociale', ''), p.get('forma_prevalente', ''), p.get('fornitura_code', ''),
                      p.get('requires_prescription', 0), len(p['packages']), stati, p.get('is_homeopathic', 0)])
    for i, b in enumerate(blocks):
        (OUT / 'p' / f'{i:03d}.json').write_text(json.dumps(b, ensure_ascii=False, separators=(',', ':')))
    (OUT / 'index.json').write_text(json.dumps(index, ensure_ascii=False, separators=(',', ':')))
    meta.update({'shards': SHARDS, 'source': 'confezioni_fornitura.csv (AIFA), via armadietto-ios catalog.sqlite'})
    (OUT / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1))
    print(len(index), 'farmaci,', sum(len(v) for v in pk.values()), 'confezioni')

if __name__ == '__main__':
    main()
