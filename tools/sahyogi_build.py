# Builds the animated "Sahyogi / Supporting organisations" logo wall on
# index.html, awards.html, hi/index.html, hi/awards.html.
# To add a supporter: put a .webp in assets/sahyogi/ and add a row to S, then run:
#   python3 tools/sahyogi_build.py
import re, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent

# (website or None, logo file stem or None for text card, English name, Hindi name)
S = [
    ('https://cgaindia.com', 'cga', 'CGA India', 'CGA India'),
    ('https://canjain.com', 'canjain-com', 'Canjain Global Advisors', 'कैनजैन ग्लोबल एडवाइज़र्स'),
    ('https://canjain.in', 'canjain-in', 'Canjain', 'कैनजैन'),
    ('https://legalixo.in', 'legalixo', 'Legalixo', 'लीगलिक्सो'),
    ('https://24x7newstime.in', '24x7newstime', '24x7 News Time', '24x7 न्यूज़ टाइम'),
    (None, 'india-breaking-now', 'India Breaking Now', 'इंडिया ब्रेकिंग नाउ'),
    ('https://digidonation.org', 'digidonation', 'DigiDonation', 'डिजिडोनेशन'),
    (None, 'aman-dairy', 'Aman Dairy', 'अमन डेयरी'),
    (None, 'ashu-ayurveda', 'Ashu Ayurveda', 'आशु आयुर्वेद'),
    ('https://dhimanenviro.com', 'dhiman-enviro', 'Dhiman Enviro', 'धीमान एनवायरो'),
    (None, None, 'Parkash Industries', 'प्रकाश इंडस्ट्रीज़'),
    ('https://www.snaxup.com', 'snaxup', 'SnaXup', 'स्नैक्सअप'),
    ('https://justkabaddi.in', 'justkabaddi', 'Just Kabaddi', 'जस्ट कबड्डी'),
    (None, 'premium-cakes', 'Premium Cakes &amp; Co', 'प्रीमियम केक्स एंड कंपनी'),
    (None, 'beol', 'beol', 'बियोल'),
    (None, 'sugarease', 'SugarEase', 'शुगरईज़'),
    (None, 'aushadhm', 'Aushadhm', 'औषधम्'),
    (None, 'apc-aushadhm', 'APC Aushadhm Piles Clinic', 'APC औषधम् पाइल्स क्लिनिक'),
    (None, 'avit-fresh-foods', 'Avit Fresh Foods', 'अविट फ्रेश फूड्स'),
    (None, 'madhu-amrit', 'Madhu Amrit', 'मधु अमृत'),
    (None, 'cozycato', 'Cozycato', 'कोज़ीकैटो'),
    (None, 'vipso', 'VIPSO', 'विप्सो'),
]

def card(it, hi, pre, dup):
    u, f, n, nh = it
    label = nh if hi else n
    tab = ' tabindex="-1"' if dup else ''
    if f is None:
        inner = '<span class="sk-word">PARKASH<br>INDUSTRIES<small>SAFIDON · HARYANA</small></span>'
    else:
        w, h = Image.open(ROOT / f'assets/sahyogi/{f}.webp').size
        alt = '' if dup else n
        inner = (f'<img src="{pre}assets/sahyogi/{f}.webp" alt="{alt}" width="{w}" '
                 f'height="{h}" loading="lazy" decoding="async">')
    inner += f'<span class="n">{label}</span>'
    if u:
        return f'<a class="sk-card" href="{u}" target="_blank" rel="noopener"{tab}>{inner}</a>'
    return f'<div class="sk-card">{inner}</div>'

def rows(hi, pre):
    half = (len(S) + 1) // 2
    out = ''
    for k, r in enumerate([S[:half], S[half:]]):
        a = ''.join(card(i, hi, pre, False) for i in r)
        b = ''.join(card(i, hi, pre, True) for i in r)
        out += (f'<div class="sk-marq{" rev" if k else ""}"><div class="sk-track">'
                f'<div class="sk-set">{a}</div><div class="sk-set" aria-hidden="true">{b}</div>'
                f'</div></div>')
    return out

for path, hi, pre in [('awards.html', 0, ''), ('index.html', 0, ''),
                      ('hi/awards.html', 1, '../'), ('hi/index.html', 1, '../')]:
    p = ROOT / path
    s = p.read_text(encoding='utf-8')
    s2, n = re.subn(r'<div class="sk-logos">.*?</div><p class="sk-note">',
                    lambda m: '<div class="sk-logos">' + rows(hi, pre) + '</div><p class="sk-note">',
                    s, flags=re.S)
    p.write_text(s2, encoding='utf-8')
    print(path, n, 'cards:', len(S))
