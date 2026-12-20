import asyncio, glob, os, json, collections
from playwright.async_api import async_playwright
os.chdir('/home/claude/site')
ps=[p for p in glob.glob('**/index.html',recursive=True) if not p.startswith(('_src','node_modules'))]
txt=lambda p: open(p).read()[:3000]
pages=sorted({'/'+os.path.dirname(p)+'/' if os.path.dirname(p) else '/' for p in ps if 'location.replace' not in txt(p) and 'http-equiv="refresh"' not in txt(p)})
AXE=open('/tmp/qa/node_modules/axe-core/axe.min.js').read()
async def m():
  agg=collections.defaultdict(lambda:{'n':0,'pages':set(),'imp':'','ex':[]})
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for nom,vp,mob in (('d',{'width':1440,'height':900},False),('m',{'width':390,'height':844},True)):
      ctx=await b.new_context(viewport=vp,is_mobile=mob,has_touch=mob,reduced_motion='reduce',bypass_csp=True)
      await ctx.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
      for u in pages:
        pg=await ctx.new_page()
        try:
          await pg.goto('http://localhost:8772'+u,timeout=25000); await pg.wait_for_timeout(1200)
          await pg.add_script_tag(content=AXE)
          r=await pg.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']},resultTypes:['violations']}).then(r=>r.violations.map(v=>({id:v.id,imp:v.impact,help:v.help,n:v.nodes.length,ex:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' :: '+(n.failureSummary||'').split('\\n').slice(1,2).join(''))})))")
          for v in r:
            a=agg[(nom,v['id'])]; a['n']+=v['n']; a['pages'].add(u); a['imp']=v['imp']; a['help']=v['help']
            if len(a['ex'])<4: a['ex']+= [u+' '+e for e in v['ex'][:2]]
        except Exception as e: print('err',u,str(e)[:80])
        await pg.close()
      await ctx.close()
    await b.close()
  for (nom,i),a in sorted(agg.items(),key=lambda x:-x[1]['n']):
    print(f"{nom} {i} [{a['imp']}] {a['n']} noeuds sur {len(a['pages'])} pages : {a['help']}")
    for e in a['ex'][:4]: print('    ',e[:260])
asyncio.run(m())
