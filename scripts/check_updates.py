import json, datetime, urllib.request, urllib.robotparser, urllib.parse, pathlib
base=pathlib.Path(__file__).resolve().parents[1]/'data'
old=json.loads((base/'source-status.json').read_text())
prev={x['name']:x for x in old['sources']}
results=[]
for s in json.loads((base/'sources.json').read_text()):
 r={'name':s['name'],'status':'Disabled pending permission review'}
 if s['enabled']:
  try:
   u=urllib.parse.urlsplit(s['url']); rp=urllib.robotparser.RobotFileParser(f'{u.scheme}://{u.netloc}/robots.txt'); rp.read()
   if not rp.can_fetch('ShadowGrimoireMonitor',s['url']): raise PermissionError('robots.txt disallows access')
   req=urllib.request.Request(s['url'],method='HEAD',headers={'User-Agent':'ShadowGrimoireMonitor'})
   with urllib.request.urlopen(req,timeout=20) as res:
    sig=res.headers.get('ETag') or res.headers.get('Last-Modified');r['signature']=sig
    before=prev.get(s['name'],{}).get('signature');r['status']='Change signal detected — review guide' if sig and before and sig!=before else 'No change signal' if sig and before else 'Baseline recorded' if sig else 'No usable change metadata; manual review required'
  except Exception as e:r['status']='Check failed: '+str(e)
 results.append(r)
(base/'source-status.json').write_text(json.dumps({'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sources':results},indent=2)+'\n')
