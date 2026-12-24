from pathlib import Path
from urllib.parse import urljoin,urlparse
from html.parser import HTMLParser
import json
site=Path(__file__).resolve().parents[1]/'site'
class Page(HTMLParser):
    def __init__(self,p):
        super().__init__()
        self.ids=set()
        self.links=[]
        self.feed(p.read_text())
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:
            assert d['id'] not in self.ids,d['id']
            self.ids.add(d['id'])
        for k in ['src','href']:
            if d.get(k): self.links.append(d[k])
pages={'/'+str(f.relative_to(site))[:-10]:Page(f) for f in site.rglob('index.html')}
seen=set(['/'])
checks=0
for name,p in pages.items():
    for link in p.links:
        url=urlparse(urljoin('https://kasuallabz.xyz'+name,link))
        if url.netloc!='kasuallabz.xyz':continue
        checks+=1
        if url.path in pages:
            if url.fragment: assert url.fragment in pages[url.path].ids,(name,link)
        else: assert (site/url.path.lstrip('/')).is_file(),(name,link)
for n in range(len(pages)):
    for p in list(seen):
        for a in pages[p].links:
            path=urlparse(a).path
            if path in pages:seen.add(path)
assert set(pages)-seen=={'/projects/kaspa-fork/'},set(pages)-seen
for wallet in json.loads((site/'donation-wallets.json').read_text())['wallets']:
    for key in ['logo','qr']:assert (site/wallet[key].lstrip('/')).is_file()
print(len(pages),'routes',checks,'internal references checked')
