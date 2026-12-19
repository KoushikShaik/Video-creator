import json
T=json.load(open('timings.json',encoding='utf-8'))
h=open('template.html',encoding='utf-8').read().replace('__TIMINGS__',json.dumps(T,ensure_ascii=False)).replace('__TOTAL__',str(T['total']))
open('hyperframes/index.html','w',encoding='utf-8').write(h)
