exec(open('/home/claude/slemani_shop_tools/tests/t20.py').read())
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon
KX,KY=111320*math.cos(math.radians(35.56)),110950
base={n['id']:(n['lat'],n['lon']) for n in osm if n['type']=='node'}
def audit(x,tag):
    r=ET.fromstring(x); nd=dict(base); new=0
    for n in r.findall('create/node'): nd[int(n.get('id'))]=(float(n.get('lat')),float(n.get('lon'))); new+=1
    W=[(w,[int(q.get('ref')) for q in w.findall('nd')],{t.get('k'):t.get('v') for t in w.findall('tag')}) for w in r.findall('create/way')+r.findall('modify/way')]; P=[]
    for w,ref,t in W:
        assert ref[0]==ref[-1] and len(ref)==len(set(ref))+1,ref; p=Polygon([(nd[i][1]*KX,nd[i][0]*KY) for i in ref]); assert p.is_valid; P.append(p)
    ov=[(i,j,round(P[i].intersection(P[j]).area,3)) for i in range(len(P)) for j in range(i) if P[i].intersection(P[j]).area>.05]
    use={}; [use.setdefault(i,set()).add(k) for k,(w,ref,t) in enumerate(W) for i in ref]; print(tag,'ways',len(W),'new nodes',new,'shared',sum(len(v)>1 for v in use.values()),'unused new',[i for i in nd if i<0 and i not in use],'overlap',ov,'areas',round(min(p.area for p in P)),round(max(p.area for p in P)),'deleted',len(r.findall('delete/node')))
    # corners lying on a neighbour's wall without being its node
    from shapely.geometry import Point
    print('   loose corners',sum(1 for k,(w,ref,t) in enumerate(W) for i in ref for j,p in enumerate(P) if j!=k and i not in W[j][1] and p.exterior.distance(Point(nd[i][1]*KX,nd[i][0]*KY))<.1)); return W
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    for name,vp,side in (('pad',{'width':1194,'height':834},''),('phone',{'width':390,'height':844},'south')):
        sent.clear(); c=b.new_context(viewport=vp,device_scale_factor=1.5,has_touch=True); c.route('**/*',route2); c.add_init_script("localStorage.getItem('ssm_osm_token')||localStorage.setItem('ssm_osm_token','\"fake\"');localStorage.setItem('ssm_bhelp','1')"); side and c.add_init_script("localStorage.setItem('ssm_side','\"south\"')")
        pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text)); g=lambda q:pg.locator(q).inner_text()
        pg.goto('http://127.0.0.1:8767/buildings.html'); pg.wait_for_timeout(1500); k='4' if not side else '3'; pg.select_option('#blk',k); pg.wait_for_timeout(500)
        pg.locator('.n').nth(1).click(); pg.wait_for_timeout(900); info=lambda: pg.evaluate("({w:D.runs[sel.k].w.slice(0,6),d:sel.d,v:sel.v,r:sel.r,x:[wx(sel.k,sel.w[0]),wx(sel.k,sel.w[1])]})"); print('before',info())
        def drag(loc,dx,dy): q=loc.bounding_box(); x,y=q['x']+q['width']/2,q['y']+q['height']/2; pg.mouse.move(x,y); pg.mouse.down(); pg.mouse.move(x+dx,y+dy,steps=6); pg.mouse.up(); pg.wait_for_timeout(250)
        H=pg.locator('.h'); drag(H.nth(3),6,-18 if not side else 18); print('back   ',info()); drag(H.nth(2),0,10); print('front  ',info()); drag(H.nth(1),14,3); print('wall   ',info()); drag(pg.locator('.hs').nth(0),12,0); print('strip  ',info())
        pg.click('#undo'); print('undo   ',info()); pg.click('#cut'); pg.wait_for_timeout(300); print('split',pg.evaluate("inBlock().length"),g('#toast')); pg.click('#join'); print('join',pg.evaluate("inBlock().length"),info()); [pg.click('#undo') for _ in range(9) if not pg.is_disabled('#undo')]; print('after undos',info(), pg.is_disabled('#undo'))
        pg.click('#fl [data-n="3"]'); pg.click('#yes'); pg.wait_for_timeout(400); print('next is',g('#card h1'),'|',g('#bUp'))
        pg.evaluate("document.querySelector('#map').click()"); pg.evaluate("sel=null;draw(true)"); pg.locator('#all').count() and pg.click('#all'); print(g('#toast')); n=0
        while pg.evaluate("inBlock().some(open)") and n<30: pg.evaluate("sel||next()"); pg.wait_for_timeout(150); pg.click('#yes'); n+=1
        print('looked at',n,'|',g('#bUp'),'|',g('#card h1')); pg.click('#bUp'); pg.wait_for_timeout(1200); pg.screenshot(path=f'/tmp/w/{name}4.png'); print(g('#dlg h2'),'|',pg.locator('#dlg p').first.inner_text()); pg.click('[data-ok]'); pg.wait_for_timeout(1500); print(g('#toast')); print(sent[0][:500]); W=audit(sent[1],name); print(ET.tostring(W[1][0]).decode()[:400]); print([t for _,_,t in W][-2:])
        pg.reload(); pg.wait_for_timeout(1500); print('after reload',pg.evaluate("[D.b.filter(b=>b.st==='up').length,bi]"),pg.locator('#blk option').all_inner_texts()[4]); pg.screenshot(path=f'/tmp/w/{name}5.png')
        # everything else on this side at once
        pg.evaluate("D.b.forEach(b=>{if(open(b))b.st='q'});save();draw()"); print(g('#bUp')); pg.click('#bUp'); pg.wait_for_timeout(1500); print(g('#dlg h2'),pg.locator('#dlg p').first.inner_text(),pg.evaluate("D.b.filter(b=>b.why).map(b=>b.n+': '+b.why)")); pg.click('[data-ok]'); pg.wait_for_timeout(1500); audit(sent[-1],name+' rest'); print(re.findall(r'<modify>.*?</modify>',sent[-1])[:1] and re.findall(r'<modify>.*?</modify>',sent[-1])[0][:900]); c.close()
    print('errors',errs)
