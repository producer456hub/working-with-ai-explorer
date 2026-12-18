import csv, json, sys
ms_csv, an_csv, tpl, out = sys.argv[1:5]
ms = {r['SOC Code']: r for r in csv.DictReader(open(ms_csv, encoding='utf-8'))}
an = {r['occ_code']: r for r in csv.DictReader(open(an_csv, encoding='utf-8'))}
rows = [[k, ms[k]['title'], round(float(ms[k]['ai_applicability_score']), 4), round(float(an[k]['observed_exposure']), 4)] for k in ms if k in an]
data = json.dumps({'rows': rows, 'missing': len(ms) - len(rows)}, separators=(',', ':'), ensure_ascii=False)
html = open(tpl, encoding='utf-8').read()
assert '/*DATA*/' in html
open(out, 'w', encoding='utf-8', newline='\n').write(html.replace('/*DATA*/', data))
print(len(rows), len(ms) - len(rows), len(an) - len(rows))
