#!/usr/bin/env python3
"""Builds the public privacy and support pages of the new apps from each app's marketing/site/*.txt.
Output: this folder (GitHub Pages, repo vimal-tech-pm/app-help-pages, branch main)."""
import html, os, re
APPS = {'apron': ('Apron', '/home/vimal/ios-apps/50-tip-tracker/marketing/site', ['privacy', 'support']),
        'burn-an-inch': ('Burn an Inch', '/home/vimal/ios-apps/51-construction-calc/marketing/site', ['privacy', 'support', 'about']),
        'winner-stays': ('Winner Stays', '/home/vimal/ios-apps/52-score-keeper/marketing/site', ['privacy', 'support']),
        'lug-nut': ('Lug Nut', '/home/vimal/ios-apps/53-car-maintenance/marketing/site', ['privacy', 'support']),
        'drip-list': ('Drip List', '/home/vimal/ios-apps/55-subscription-tracker/marketing/site', ['privacy', 'support']),
        'shiftbrush': ('Shiftbrush', '/home/vimal/ios-apps/54-shift-calendar/marketing/site', ['privacy', 'support']),
        'topped-up': ('Topped Up', '/home/vimal/ios-apps/57-water-reminder/marketing/site', ['privacy', 'support']),
        'paceblok': ('Paceblok', '/home/vimal/ios-apps/56-interval-timer/marketing/site', ['privacy', 'support']),
        'furdose': ('Furdose', '/home/vimal/ios-apps/60-pet-meds/marketing/site', ['privacy', 'support']),
        'yearleaf': ('Yearleaf', '/home/vimal/ios-apps/61-one-line-journal/marketing/site', ['privacy', 'support']),
        'loaf-ledger': ('Loaf Ledger', '/home/vimal/ios-apps/62-sourdough-log/marketing/site', ['privacy', 'support']),
        'lensdial': ('Lensdial', '/home/vimal/ios-apps/59-contact-lens/marketing/site', ['privacy', 'support']),
        'duskring': ('Duskring', '/home/vimal/ios-apps/58-fasting-timer/marketing/site', ['privacy', 'support']),
        'hyzer-card': ('Hyzer Card', '/home/vimal/ios-apps/64-disc-golf/marketing/site', ['privacy', 'support']),
        'billfern': ('Billfern', '/home/vimal/ios-apps/67-invoice-maker/marketing/site', ['privacy', 'support']),
        'kelpnote': ('Kelpnote', '/home/vimal/ios-apps/63-aquarium-log/marketing/site', ['privacy', 'support']),
        'punchwell': ('Punchwell', '/home/vimal/ios-apps/65-hours-tracker/marketing/site', ['privacy', 'support']),
        'milequill': ('Milequill', '/home/vimal/ios-apps/66-mileage-log/marketing/site', ['privacy', 'support']),
        'owefade': ('Owefade', '/home/vimal/ios-apps/68-debt-payoff/marketing/site', ['privacy', 'support']),
        'tungsto': ('Tungsto', '/home/vimal/ios-apps/69-darts-scorer/marketing/site', ['privacy', 'support']),
        'purlnook': ('Purlnook', '/home/vimal/ios-apps/70-row-counter/marketing/site', ['privacy', 'support']),
        'stowroll': ('Stowroll', '/home/vimal/ios-apps/73-home-inventory/marketing/site', ['privacy', 'support']),
        'dayknot': ('Dayknot', '/home/vimal/ios-apps/71-habit-tracker/marketing/site', ['privacy', 'support']),
        'quirewick': ('Quirewick', '/home/vimal/ios-apps/72-book-tracker/marketing/site', ['privacy', 'support']),
        'chorepip': ('Chorepip', '/home/vimal/ios-apps/74-chore-chart/marketing/site', ['privacy', 'support']),
        'picker-wheel': ('Spin a Wheel', '/home/vimal/ios-apps/ios-79-picker-wheel/marketing/site', ['privacy', 'support'])}
TITLES = {'privacy': 'Privacy policy', 'support': 'Help and support', 'about': 'About your results'}
CSS = "body{margin:0;background:#f7f5f0;color:#1c2126;font:17px/1.55 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}main{max-width:680px;margin:0 auto;padding:32px 20px 64px}h1{font-size:28px;line-height:1.2;margin:0 0 4px}h2{font-size:19px;margin:32px 0 6px}p,li{margin:8px 0}.d{color:#5b646d;font-size:15px}nav{margin-top:40px;font-size:15px}nav a{margin-right:16px}a{color:#0b5cad}@media(prefers-color-scheme:dark){body{background:#121517;color:#eceef0}.d{color:#9aa3ab}a{color:#7db8f0}}"
def link(s):
    s = html.escape(s)
    s = re.sub(r'([\w.]+@[\w.]+\.\w+)', r'<a href="mailto:\1">\1</a>', s)
    return re.sub(r'\b(reportaproblem\.apple\.com)', r'<a href="https://\1">\1</a>', s)
def page(app, name, kind, lines, kinds):
    out, date, i, ul = [], '', 0, False
    lines = [l.rstrip() for l in lines]
    while i < len(lines):
        l = lines[i]; nxt = lines[i + 1] if i + 1 < len(lines) else ''
        if i == 0: i += 1; continue                      # the file's own title line
        if l.startswith('Last updated'): date = l; i += 1; continue
        if not l.strip() or set(l) <= {'-'}: i += 1; continue
        head = (nxt and set(nxt) <= {'-'}) or (l.isupper() and len(l) < 60)
        if ul and not l.startswith('- '): out.append('</ul>'); ul = False
        if head: out.append(f'<h2>{html.escape(l.capitalize() if l.isupper() else l)}</h2>')
        elif l.startswith('- '):
            if not ul: out.append('<ul>'); ul = True
            out.append(f'<li>{link(l[2:])}</li>')
        else: out.append(f'<p>{link(l)}</p>')
        i += 1
    if ul: out.append('</ul>')
    nav = ''.join(f'<a href="{k}.html">{TITLES[k]}</a>' for k in kinds if k != kind)
    t = f'{name}: {TITLES[kind]}'
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><style>{CSS}</style></head><body><main><h1>{t}</h1><p class="d">{html.escape(date)}</p>{"".join(out)}<nav>{nav}</nav></main></body></html>\n'
for slug, (name, src, kinds) in APPS.items():
    os.makedirs(slug, exist_ok=True)
    for k in kinds:
        open(f'{slug}/{k}.html', 'w').write(page(slug, name, k, open(f'{src}/{k}.txt').read().split('\n'), kinds))
    open(f'{slug}/index.html', 'w').write(open(f'{slug}/support.html').read())
open('index.html', 'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>App help pages</title><style>' + CSS + '</style></head><body><main><h1>App help pages</h1><p><a href="apron/">Apron</a></p><p><a href="burn-an-inch/">Burn an Inch</a></p><p><a href="winner-stays/">Winner Stays</a></p><p><a href="lug-nut/">Lug Nut</a></p><p><a href="drip-list/">Drip List</a></p><p><a href="shiftbrush/">Shiftbrush</a></p><p><a href="topped-up/">Topped Up</a></p><p><a href="paceblok/">Paceblok</a></p><p><a href="furdose/">Furdose</a></p><p><a href="yearleaf/">Yearleaf</a></p><p><a href="loaf-ledger/">Loaf Ledger</a></p><p><a href="lensdial/">Lensdial</a></p><p><a href="duskring/">Duskring</a></p><p><a href="hyzer-card/">Hyzer Card</a></p><p><a href="billfern/">Billfern</a></p><p><a href="kelpnote/">Kelpnote</a></p><p><a href="punchwell/">Punchwell</a></p><p><a href="milequill/">Milequill</a></p><p><a href="owefade/">Owefade</a></p></main></body></html>\n')
open('.nojekyll', 'w').write('')
