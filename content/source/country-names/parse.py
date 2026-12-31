import re,json,sys,html,os
raw=sys.argv[1]; out=sys.argv[2]
data={}
for f in sorted(os.listdir(raw)):
    c,s=f[:-5].split('-')
    h=open(os.path.join(raw,f),encoding='utf-8').read()
    lds=[json.loads(m) for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,flags=re.S)]
    ds=[x for x in lds if x.get('@type')=='Dataset'][0]
    il=[x for x in lds if x.get('@type')=='ItemList'][0]
    # table rows
    tb=re.search(r'<tbody.*?</tbody>',h,flags=re.S)
    rows=[]
    if tb:
        for tr in re.findall(r'<tr.*?</tr>',tb.group(0),flags=re.S):
            cells=[html.unescape(re.sub(r'<[^>]+>','',td)).strip() for td in re.findall(r'<td.*?</td>',tr,flags=re.S)]
            rows.append(cells)
    ths=[html.unescape(re.sub(r'<[^>]+>','',t)).strip() for t in re.findall(r'<th.*?</th>',h,flags=re.S)]
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t)))
    note=re.search(r'(babies born in[^.]*\.|[^.]*\d{4}\s*\.) ?Source: [^R]*?(?= Rank)',t)
    data.setdefault(c,{})[s]={'title':ds['name'],'source':ds['creator']['name'],'sourceUrl':ds.get('isBasedOn'),'year':ds.get('temporalCoverage'),'place':ds['spatialCoverage']['name'],'n':il['numberOfItems'],'names':[e['name'] for e in il['itemListElement']],'headers':ths[:4],'rows':rows,'note':note.group(0) if note else None}
json.dump(data,open(out,'w'),ensure_ascii=False,indent=1)
for c,v in data.items():
    for s,d in v.items():
        print(c,s,d['year'],d['n'],len(d['rows']),d['headers'],'|',d['source'],'|',d['note'],'|',d['rows'][:3])
