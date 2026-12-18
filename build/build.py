import csv, json, sys
src, tpl, out = sys.argv[1], sys.argv[2], sys.argv[3]
def f(x, n=4):
    return None if x in ('', None) else round(float(x), n)
sc = {r['SOC Code']: r for r in csv.DictReader(open(src + '/ai_applicability_scores.csv', encoding='utf-8'))}
occ = []
for r in csv.DictReader(open(src + '/soc_metrics.csv', encoding='utf-8')):
    s = sc[r['SOC Code']]
    occ.append([r['SOC Code'], r['title'], f(s['ai_applicability_score']),
                f(r['coverage_user']), f(r['coverage_ai']), f(r['completion_user']), f(r['completion_ai']),
                f(r['impact_scope_user']), f(r['impact_scope_ai']),
                f(r['ai_applicability_score_user']), f(r['ai_applicability_score_ai_nonphysical'])])
assert len(occ) == len(sc) == 785
act = []
for r in csv.DictReader(open(src + '/iwa_metrics.csv', encoding='utf-8')):
    act.append([r['title'].rstrip('.'), f(r['share_user'], 5), f(r['share_ai'], 5), f(r['completion_user']), f(r['completion_ai']),
                f(r['impact_scope_user']), f(r['impact_scope_ai']),
                f(r['feedback_positive_fraction_user']), f(r['feedback_positive_fraction_ai'])])
data = json.dumps({'occ': occ, 'act': act}, separators=(',', ':'), ensure_ascii=False)
html = open(tpl, encoding='utf-8').read()
assert '/*DATA*/' in html
open(out, 'w', encoding='utf-8', newline='\n').write(html.replace('/*DATA*/', data))
print(len(occ), len(act), len(data))
