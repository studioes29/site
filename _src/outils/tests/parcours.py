import asyncio, json
from playwright.async_api import async_playwright
B='http://localhost:8772'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); rapport=[]
    for nom,(w,h,t) in {'o':(1440,900,False),'m':(390,844,True)}.items():
      ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=t,has_touch=t)
      await ctx.route('**/*', lambda r: r.abort() if 'localhost' not in r.request.url else r.continue_())
      envois=[]
      async def faux(route): envois.append(route.request.post_data); await route.fulfill(status=200,content_type='application/json',body='{}')
      await ctx.route('**/functions/v1/formulaire', faux)
      pg=await ctx.new_page(); err=[]
      pg.on('pageerror',lambda e: err.append(pg.url+' JS '+str(e)[:150]))
      # 1. devis depuis chaque module de prix
      for u in ['/metiers/photographie/','/metiers/culture/','/metiers/sites/','/metiers/outils/','/audit/','/tarifs/']:
        await pg.goto(B+u); await pg.wait_for_timeout(900)
        cibles=await pg.evaluate("""(()=>{const l=[];document.querySelectorAll('.fo-c .bt, [data-est]').forEach((b,i)=>{if(b.offsetParent)l.push(b.textContent.trim().slice(0,30))});return l})()""")
        if not cibles: rapport.append(f'{nom} {u} aucun bouton devis visible'); continue
        for k in range(len(cibles)):
          pass
        bt=pg.locator('.fo-c .bt, [data-est]').locator('visible=true').first
        await bt.scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
        lib=(await bt.text_content()).strip()[:30]
        await bt.click(); await pg.wait_for_timeout(900)
        vis=[[0,'',lib]]
        ouvert=await pg.evaluate("(()=>{const m=document.querySelector('#shM');return m?[getComputedStyle(m).visibility, m.className, (document.querySelector('#ecrire [name=message]')||{}).value]:null})()")
        if not ouvert or ouvert[0]!='visible':
          rapport.append(f'{nom} {u} bouton «{vis[0][2]}» -> {pg.url} {ouvert}'); continue
        n0=len(envois)
        await pg.fill('#ecrire [name=nom]','Test'); await pg.fill('#ecrire [name=email]','test@exemple.fr')
        if not await pg.input_value('#ecrire [name=message]'): await pg.fill('#ecrire [name=message]','Bonjour')
        await pg.click('#ecrire button[type=submit]'); await pg.wait_for_timeout(1200)
        ferme=await pg.evaluate("getComputedStyle(document.querySelector('#shM')).visibility")
        msg=json.loads(envois[-1]).get('Message','')[:60].replace('\n',' | ') if len(envois)>n0 else 'AUCUN ENVOI'
        rapport.append(f'{nom} {u} «{vis[0][2]}» envoyé={len(envois)>n0} fenêtre={ferme} message: {msg}')
      # 2. Saison : défilement au doigt, sélection, total
      await pg.goto(B+'/metiers/culture/'); await pg.wait_for_timeout(800)
      await pg.evaluate("document.querySelector('.cz').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(700)
      if t:
        cdp=await ctx.new_cdp_session(pg)
        bx=await pg.evaluate("(()=>{const r=document.querySelector('.cz-c').getBoundingClientRect();return [r.left+r.width*.8,r.top+r.height*.4]})()")
        await cdp.send('Input.synthesizeScrollGesture',{'x':bx[0],'y':bx[1],'xDistance':-300,'yDistance':0,'gestureSourceType':'touch','speed':800})
        await pg.wait_for_timeout(800)
        rapport.append(f"{nom} Saison défilement au doigt : scrollLeft={await pg.evaluate('document.querySelector(\".cz-c\").scrollLeft')}")
      t0=await pg.evaluate("document.querySelector('[data-tot]').textContent")
      await pg.evaluate("document.querySelector('[data-b=dec]').scrollIntoView({block:'center',inline:'center'})"); await pg.wait_for_timeout(500)
      await pg.locator('label[for]').filter(has=pg.locator('xx')).count()
      await pg.evaluate("document.querySelector('[data-b=dec]').click()"); await pg.wait_for_timeout(500)
      await pg.evaluate("document.querySelector('.cz [data-d=\"1\"]').click()"); await pg.wait_for_timeout(500)
      t1=await pg.evaluate("document.querySelector('[data-tot]').textContent")
      rapport.append(f'{nom} Saison total {t0} -> {t1}')
      # 3. Voir tout
      await pg.goto(B+'/metiers/sites/'); await pg.wait_for_timeout(900)
      vt=pg.locator('.vt:visible').first
      if await vt.count():
        await vt.scroll_into_view_if_needed(); await vt.click(); await pg.wait_for_timeout(500)
        rapport.append(f"{nom} Voir tout -> {await vt.text_content()} grille={await pg.evaluate('!!document.querySelector(\".rail.sx-tout\")')}")
      # 4. galerie : visionneuse
      await pg.goto(B+'/bekar/'); await pg.wait_for_timeout(900)
      await pg.click('.rp-g a >> nth=1'); await pg.wait_for_timeout(900)
      v=await pg.evaluate("(()=>{const d=[...document.querySelectorAll('dialog[open], .lb.on, .vw.on, [role=dialog]')].filter(x=>getComputedStyle(x).visibility!=='hidden'&&x.offsetParent!==null||x.open);return d.map(x=>x.className||x.id)})()")
      await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(400); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
      rapport.append(f'{nom} visionneuse ouverte : {v} url={pg.url}')
      # 5. menu et liens du menu
      await pg.goto(B+'/'); await pg.wait_for_timeout(1500)
      await pg.click('.burger'); await pg.wait_for_timeout(900)
      liens=await pg.evaluate("[...document.querySelectorAll('nav a, .mnu a, #mnu a')].filter(a=>a.offsetParent).map(a=>a.getAttribute('href'))")
      rapport.append(f'{nom} menu : {liens[:14]}')
      await ctx.close()
      rapport.extend(err)
    print('\n'.join(rapport)); await b.close()
asyncio.run(main())
