"""Generate public static pages. Run with python tools/build_lab.py."""
from pathlib import Path
from html import escape
import re
root=Path(__file__).resolve().parents[1]
site=root/'site'
def source(name):
    return (root/'tools/pages'/f'{name}.html').read_text()
home=source('home')
pages=[]
Q='/projects/kasquatch/'
K='/projects/kascade/'
X='/projects/xtm-miner/'
git='https://github.com/DeepFriedBlockchains/XTM-MINER'
social='https://x.com/KASUAL_LABZ'
quatch='https://x.com/Kasquatchtoken'
token='380151c0dd404ac59e9381a8b34ac05f7897d5fd327e2d50bceb33bf0256e535'
market='https://app.kasseal.com/token/'+token
nav=[('Home','/'),('Projects','/projects/'),('Research','/research/'),('Roadmap','/roadmap/'),('Support','/support/'),('Contact','/contact/'),('Merch',Q+'merch/')]
company=[('About','/about/'),('Team','/team/'),('News','/news/'),('Press kit','/press/'),('Docs','/docs/'),('FAQ','/faq/'),('Privacy','/privacy/'),('Terms','/terms/')]
qs=[('Token',Q),('Tokenomics',Q+'#tokenomics'),('Live tracker',Q+'#live-tracking'),('NFTs',Q+'nfts/'),('Community & airdrops',Q+'community/'),('Roadmap & access',Q+'roadmap/'),('Merch',Q+'merch/')]
xs=[('Overview',X),('Features',X+'features/'),('Downloads',X+'downloads/'),('Documentation',X+'docs/')]
projects=[('All projects','/projects/'),('Kasquatch',Q),('KASCADE',K),('XTM-MINER',X)]
def links(items,current='',cls=''):
    return '\n'.join(f'<a class="{cls}" href="{url}"'+(' aria-current="page"' if current==url else '')+f'>{name}</a>' for name,url in items)
def actions(items):
    return '<div class="actions">'+links(items,cls='action')+'</div>' if items else ''
footer='<footer class="lab-foot"><strong>KasualLabz</strong>'+links(company+[('Contact','/contact/'),('Donate','/support/')])+'<small class="copyright">© <span id="current-year">2026</span> KasualLabz. All rights reserved.</small></footer>'
def cards(*items):
    result='<div class="tile-grid">'
    for title,copy,url,*art in items:
        tag='a' if url else 'article'
        result+='<'+tag+' class="tile"'+(f' href="{url}"' if url else '')+'>'
        if art: result+=f'<i aria-hidden="true" class="art {art[0]}"></i>'
        result+=f'<h3>{title}</h3><p>{copy}</p>'+('<b>Explore ↗</b>' if url else '')+f'</{tag}>'
    return result+'</div>'
def section(title,content,id=''):
    return f'<section id="{id}"><h2>{title}</h2>{content}</section>' if id else f'<section><h2>{title}</h2>{content}</section>'
def save(url,html):
    file=site/(url.strip('/')+'/index.html' if url!='/' else 'index.html')
    file.parent.mkdir(exist_ok=True,parents=True)
    file.write_text(html+'\n')
    pages.append(url)
def page(url,title,desc,body,buttons=(),scripts=(),art='',extra=''):
    group,rail,style=('The lab',company,'')
    if url.startswith(Q): group,rail,style='Kasquatch',qs,'quatch'
    elif url.startswith(X): group,rail,style='XTM-MINER',xs,'miner'
    elif url.startswith('/projects/') or url=='/research/':group,rail,style='Projects',projects,'falls' if url==K else ''
    elif url in ['/support/','/contact/','/join/']:group,rail='Community',[('Support','/support/'),('Contact','/contact/'),('Get involved','/join/'),('FAQ','/faq/')]
    tags=''.join(f'<script defer src="/{s}.js"></script>' for s in ('lab',*scripts))
    header=f'''<header class="lab-head"><a href="/" class="lab-id"><i></i>KasualLabz</a>
<button type="button" aria-expanded="false" aria-controls="lab-nav">Menu ☰</button>
<nav aria-label="Main" id="lab-nav">{links(nav,url)}</nav></header>
<nav class="rail" aria-label="{group}">{links(rail,url)}</nav>'''
    save(url,f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | KasualLabz</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#031212">
<link rel="canonical" href="https://kasuallabz.xyz{url}">
<meta property="og:title" content="{escape(title)} | KasualLabz">
<meta property="og:image" content="https://kasuallabz.xyz/assets/kl-chrome.webp">
<link rel="icon" href="/assets/kl-chrome.webp">
<link rel="stylesheet" href="/styles.css"><link rel="stylesheet" href="/lab.css">
{tags}</head><body class="{'kasquatch-page' if url.startswith(Q) else 'lab-page'}">
<a href="#main-content" class="skip-link">Skip to content</a>{header}
<main id="main-content">
<div class="lead {art or style}"><div><div class="path"><a href="/">KasualLabz</a> / {group}</div>
<h1>{escape(title)}</h1><p>{escape(desc)}</p>{actions(buttons)}</div></div>
{('<div class="page">'+body+'</div>') if body else ''}{extra}
</main>{footer}</body></html>''')

dialog=home[home.index('<dialog'):home.index('</dialog>')+9]
home=home.replace('<link rel="stylesheet" href="mountain.css">','<link rel="stylesheet" href="/lab.css"><link rel="stylesheet" href="mountain.css">')
home=home.replace('href="#projects">Projects','href="/projects/">Projects').replace('/projects/kaspa-fork/">Research','/research/">Research').replace('/projects/kaspa-fork/',K)
home=home.replace('href="#roadmap"','href="/roadmap/"').replace('href="#about"','href="/about/"').replace('href="#faq"','href="/faq/"').replace('href="#contact">Contact','href="/contact/">Contact').replace('href="#contact" class','href="/join/" class')
home=home.replace('id="donation-menu-open" href="#donation-open" aria-haspopup="dialog"','href="/support/"')
home=home.replace('</head>', '<script defer src="/lab.js"></script></head>').replace('</body>',footer+'</body>')
save('/',home)
page('/projects/','Projects','Explore our work on Kaspa and Tari, from community projects to mobile mining software.',cards(
('Kasquatch','Track KSQT, meet the community and browse merchandise.',Q,'quatch'),
('KASCADE','Follow our independent blockchain project as it moves toward a first testnet.',K,'falls'),
('XTM-MINER','See what is ready for developers and what still needs testing on Android.',X,'miner')))
page(Q,'Kasquatch','A community token on Kaspa. Check the KSQT token ID, supply and market activity before opening Kasseal.','',
[('Open Kasseal ↗',market),('Live tracker','#live-tracking'),('Community',Q+'community/')],('script','kasquatch-live'),extra=source('token'))
page(Q+'merch/','Merch','Browse Kasquatch apparel and accessories. Choose a design to ask about availability.','',scripts=('script','merchandise'),extra=source('merch'))
page(Q+'nfts/','NFT collections','Kasquatch collectibles are in development. Collection previews and mint announcements will appear here.',
cards(('Collection gallery','No public collection has been added yet. Artwork, traits and rarity information will appear with each published collection.',None),
('Early access','Check the roadmap for registration windows and release updates.',Q+'roadmap/'),('Community drops','Giveaway announcements and future collection launches are tracked separately.',Q+'community/')), [('Follow Kasquatch ↗',quatch)])
page(Q+'community/','Community & airdrops','Find giveaway announcements and participation rules directly from Kasquatch.',
section('Giveaway updates','<p>Check the original announcement for deadlines, prize amounts and entry instructions. This page does not collect entries or wallet addresses.</p>'+actions([('See posts on X ↗',quatch),('Ask about a giveaway','/contact/?topic=Giveaways')]))+
section('Before you enter',cards(('Check the account','Look for @Kasquatchtoken and confirm that you are reading the original post.',None),('Check the network','When a giveaway requests a Kaspa address, use a public receiving address beginning with kaspa:.',None),('Keep your wallet private','Never enter a recovery phrase or private key in a giveaway form.',None))))
def roadmap(items):
    topics=list(dict.fromkeys(i[0] for i in items))
    completed=sum(i[1]=='Complete' for i in items)
    choices=''.join(f'<button value="{t}" aria-pressed="{str(t=="All").lower()}">{t}</button>' for t in ['All',*topics])
    rows=''.join(f'<li class="{"done" if status=="Complete" else ""}" data-topic="{topic}"><span class="eyebrow">{topic} · {status}</span><h3>{name}</h3><p>{desc}</p></li>' for topic,status,name,desc in items)
    return f'<div class="controls" aria-label="Filter milestones">{choices}</div><progress aria-label="Completed milestones" value="{completed}" max="{len(items)}"></progress><output id="count">{completed} of {len(items)} milestones complete</output><ol class="flow">{rows}</ol>'
milestones=[
('Lab','Complete','Independent startup','KasualLabz operates independently.'),
('Token','Complete','KSQT token page','Token ID and supply details are published.'),
('Token','Complete','Market tracker','The tracker shows data from Kascov when available.'),
('Community','Complete','Merchandise gallery','Visitors can browse concepts and request availability.'),
('Lab','In progress','Website expansion','New project pages, support tools and mobile navigation.'),
('Mining','In progress','Android validation','Test the miner on physical devices and verify accepted shares.'),
('Research','In progress','Initial testnet','KASCADE is under development. A launch date has not been announced.'),
('Community','Planned','NFT collections','Publish collection previews and participation details.')]
page('/roadmap/','Development roadmap','Filter by project area and scroll through completed work and upcoming milestones. Progress counts the milestones listed here.',roadmap(milestones))
page(Q+'roadmap/','Roadmap & access','Track token and community milestones and check registration availability.',roadmap([r for r in milestones if r[0] in ('Token','Community')])+section('Whitelist status','<p>Token and NFT registrations are unavailable on this site. Follow Kasquatch for opening dates.</p>'+actions([('Follow updates ↗',quatch)])))
page(K,'KASCADE','An independent Layer 1 blockchain project built from a Kaspa fork. Development is underway toward an initial testnet.',
section('Public updates','<p>We haven’t announced a testnet date or published a download here. Follow KasualLabz for the next project announcement.</p>','project-updates'),[('Follow development ↗',social),('Lab roadmap','/roadmap/')])
save('/projects/kaspa-fork/','''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/projects/kascade/"><link rel="canonical" href="https://kasuallabz.xyz/projects/kascade/"><title>KASCADE | KasualLabz</title></head><body><a href="/projects/kascade/">Continue to KASCADE</a></body></html>''')
page(X,'XTM-MINER','An Android CPU miner for Tari (XTM), currently in development.',
section('Development update','<p>Source code is available for review. Physical device behavior and accepted pool shares still need validation. We have no confirmed APK release date.</p>','development-update')+
cards(('Features','Learn about the target mining mode and platform.',X+'features/'),('Downloads','Check build availability before installing anything.',X+'downloads/'),('Documentation','Read compatibility notes or report a reproducible issue.',X+'docs/')), [('Release status',X+'downloads/'),('Source on GitHub ↗',git)])
page(X+'features/','Miner features','The current development target is Android on ARM64. These are source milestones and design goals.',
cards(('CPU mining','The project targets standalone Tari RandomX (RxT), using the phone’s CPU.',None),('Pool connection','The selected mining route uses an XMRig-compatible pool for XTM-RX work.',None),('Device testing','Real device behavior, sustained performance and accepted shares still need verification.',None)),[('Read documentation',X+'docs/')])
page(X+'downloads/','Downloads','No validated Android APK is available through KasualLabz.',
section('Developer source','<p>The repository contains development code. An installable consumer release, checksums and device requirements will be listed here once verified.</p>'+actions([('Browse source ↗',git),('Compatibility notes ↗',git+'/blob/main/docs/COMPATIBILITY.md')])))
page(X+'docs/','Miner docs','Review the development build, check compatibility and help the team reproduce issues.',
cards(('Build notes','Read the current ARM64 Termux source milestone and build instructions.',git+'#readme'),('Compatibility','Review the target mining route and pool requirements.',git+'/blob/main/docs/COMPATIBILITY.md'),('Report an issue','Include Android version, device model, build revision and steps to reproduce. Remove personal data from logs.',git+'/issues')))
page('/research/','Research','Explore how network delays affect blocks and what we look for when testing mobile mining software.',
section('What happens when two nodes build at once?', '''<div class="split"><div><p>Imagine that node A creates a block at time zero. Node B will build at 200 milliseconds. Change the time it takes A’s block to reach B.</p>
<p>This simplified example illustrates message timing. It does not simulate a specific network or predict throughput.</p></div>
<div class="tile"><label for="delay">Message delay</label> · <output id="delay-value" for="delay">280 ms</output><input id="delay" type="range" min="0" max="500" step="10" value="280"><p id="example" aria-live="polite"></p></div></div>''')+
section('Research areas',cards(('BlockDAGs','A block can reference multiple earlier blocks. This lets a network represent parallel work.',K),('Mobile mining','Compare source builds with physical device tests and accepted pool shares.',X+'docs/'),('Post-quantum security','We’re interested in how new cryptographic standards affect software, storage and compatibility. Contact us to contribute.','/join/'))))
page('/support/','Support the lab','Help fund blockchain research, test hardware and independent software development.',
section('Choose a donation method','''<p>Choose Bitcoin, Ethereum, Zcash, Kaspa or Solana to view the receiving network, address and QR code. Confirm the network before sending.</p>
<button class="action" aria-haspopup="dialog" id="donation-open">Choose cryptocurrency →</button><p>For other ways to help, <a href="/join/">get involved</a> or <a href="/contact/?topic=Support">contact the team</a>.</p>''')+
section('Where support helps',cards(('Research','Compare approaches to blockchain security and post-quantum compatibility.',None),('Testing','Evaluate builds on real Android devices and test network behavior.',None),('Infrastructure','Maintain development tools, testing environments and public documentation.',None)))+
section('Fundraising updates','<p>A verified campaign total is unavailable. No progress percentage is shown until a funding goal and contributions can be confirmed.</p>'),scripts=('donation',),extra=dialog)
def contact(topic):
    options=''.join('<option'+(' selected' if name==topic else '')+'>'+name+'</option>' for name in ['General','Contribute','Partnership','Idea','Giveaways','Support','Press','Security','Updates'])
    return f'''<div class="split"><form id="write" method="dialog" class="lab-form">
<h2>Write to the team</h2>
<label>Topic<select name="topic">{options}</select></label>
<label>Name<input required name="name" autocomplete="name" maxlength="80"></label>
<label>Reply email<input required name="reply" type="email" autocomplete="email" maxlength="150"></label>
<label>Message<textarea name="message" required maxlength="1000"></textarea></label>
<small>This opens your email app. You review and send the message there. Leave out wallet secrets and confidential information.</small>
<button class="action" type="submit">Create email draft ↗</button><output aria-live="polite"></output></form>
<div><h2>Official channels</h2><p><a href="mailto:contact@kasuallabz.xyz">contact@kasuallabz.xyz</a></p><p><a href="{social}">KasualLabz on X ↗</a></p><p><a href="{quatch}">Kasquatch on X ↗</a></p><p><a href="https://github.com/DeepFriedBlockchains">GitHub ↗</a></p><p>For security concerns, send a brief description first and ask for a private follow-up.</p></div></div>'''
page('/contact/','Contact','Ask about a project, share an idea or start a partnership conversation.',contact('General'),[('Get involved','/join/'),('Share an idea','/contact/?topic=Idea#write')])
page('/join/','Get involved','Tell us what you want to work on, what you’ve tried and how much time you have.',
cards(('Developers','Help improve Android software, network testing or the website.',None),('Testers','Check mobile layouts, reproduce bugs and document device behavior.',None),('Writers & researchers','Improve guides, explain technical concepts and review public materials.',None))+'<br>'+contact('Contribute'))
page('/about/','About the lab','KasualLabz is an independent startup building blockchain software and community projects.',
cards(('Our work','Explore the token, network and miner projects.', '/projects/'),('Our team','Meet the disciplines behind the lab.','/team/'),('Our priorities','See what’s complete and what’s next.','/roadmap/')), [('Explore projects','/projects/'),('Read lab news','/news/')])
page('/team/','The team','KasualLabz brings development, testing, research and community work together.',
cards(('Engineering','Build mobile software and test network behavior.',X),('Community','Organize Kasquatch updates, merchandise and giveaway announcements.',Q+'community/'),('Research & documentation','Explain the tradeoffs behind the software and publish usable guides.','/research/')),[('Contribute','/join/'),('Partner with us','/contact/?topic=Partnership')])
page('/news/','Lab news','Follow project milestones and community announcements.',
cards(('KasualLabz is independent','Our lab now operates independently. Read about our projects and priorities.','/about/'),('Follow KSQT','Find token details, marketplace links and the public tracker.',Q),('XTM-MINER source update','Read why the Android build still needs testing.',X+'#development-update')),
[('Announcements ↗',social),('Request email updates','/contact/?topic=Updates')])
page('/press/','Press kit','KasualLabz is an independent blockchain development startup working on mobile mining, network research and the Kasquatch community.',
'<div class="split"><div class="tile"><img width="400" height="267" style="height:auto" src="/assets/kl-chrome.webp" alt="KasualLabz chrome and teal logo"><a class="inline" href="/assets/kl-chrome.webp" download>Download logo · WebP</a></div><div><h2>Project names</h2><p>Kasquatch ($KSQT) · KCC-20 community token on Kaspa</p><p>KASCADE · blockchain project in development</p><p>XTM-MINER · Android mining software for Tari</p><p>For comments, additional artwork or interviews, <a href="/contact/?topic=Press">contact the lab</a>.</p></div></div>')
page('/docs/','Documentation','Find token details, development notes and support resources.',
cards(('Verify KSQT','Compare the full token ID with the listing on Kasseal.',Q+'#token-details-title'),('Market data','See the tracker, chart and source information.',Q+'#live-tracking'),('Miner documentation','Read build notes and compatibility information.',X+'docs/'),('Research example','Experiment with block arrival times.','/research/'),('Common questions','Search by project name or topic.','/faq/'),('Report a problem','Include the page address and the steps that led to the issue.','/contact/?topic=Support')))
faq=[
('What is KasualLabz?','An independent startup working on blockchain software, research and community projects. <a href="/about/">About the lab</a>.'),
('Where can I find the KSQT token ID?',f'Open <a href="{Q}#token-details-title">Token information</a> and use Copy ID.'),
('Can I buy Kasquatch here?',f'The token page links to <a href="{market}">Kasseal</a>. Wallet connection and purchases happen there.'),
('Why is the tracker missing data?','If the public feed cannot provide timely data, the tracker displays an unavailable message. Try again later.'),
('Are NFTs or whitelist registrations open?',f'Check the <a href="{Q}roadmap/">access page</a>. The site does not currently accept registrations.'),
('How do I enter an airdrop?',f'Follow the original rules linked from <a href="{Q}community/">Community &amp; airdrops</a>.'),
('Can I download XTM-MINER?',f'Check <a href="{X}downloads/">Downloads</a>. A validated Android release is not available here yet.'),
('Where are KASCADE updates?',f'The <a href="{K}">project page</a> lists the current public milestone.'),
('How do I donate?','Open <a href="/support/">Support</a> and choose a cryptocurrency to see the address and QR code.'),
('How do I order merchandise?',f'Pick an item in the <a href="{Q}merch/">gallery</a> and request availability by email.'),
('How do I volunteer?','Share your interests and availability on the <a href="/join/">contributor page</a>.')]
page('/faq/','FAQ','Search questions about tokens, software, donations and community projects.',
'<label class="search">Search questions<input data-search type="search" placeholder="Try “wallet” or “miner”"></label><output id="matches" aria-live="polite"></output>'+''.join(f'<details data-result><summary>{q}</summary><p>{a}</p></details>' for q,a in faq),[('Contact the team','/contact/')])
page('/privacy/','Privacy','How this site handles messages, public data and external services.',
section('Messages and merchandise','<p>The forms prepare an email in your mail app. The lab receives the details you send, including your email address and any message or product selections. We use those details to respond to your request.</p>')+
section('Hosting and data services','<p>GitHub Pages hosts the website. The Kasquatch tracker requests market data from Kascov. These requests can expose information such as your IP address and browser type to those services. External sites such as Kasseal and X have their own privacy practices.</p>')+
section('Donations and contact','<p>The donation panel loads public addresses and QR images without connecting to your wallet. For questions about your information, email <a href="mailto:contact@kasuallabz.xyz">contact@kasuallabz.xyz</a>.</p>'))
page('/terms/','Site terms','What to expect when using project information and community tools.',
section('Development status','<p>Roadmaps describe current plans. Dates, features and test results can change. Developer source code is distinct from a tested software release.</p>')+
section('Marketplaces and merchandise','<p>Market data may be delayed or unavailable. Check transaction details on the external platform before confirming. Merchandise requests are inquiries. Sending an inquiry does not place an order.</p>')+
section('Community events','<p>Each giveaway has its own announcement, eligibility requirements and deadline. Contact the team if you are unsure which announcement applies.</p>'))
(site/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>https://kasuallabz.xyz'+p+'</loc></url>\n' for p in pages if p!='/projects/kaspa-fork/')+'</urlset>\n')
print(len(pages),'routes')
