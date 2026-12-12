# Builds verify-id.html and hi/verify-id.html (ID card verification) from the
# certificate.html page shell, so header, footer, fonts and scripts stay identical.
# Data: data/idcards.json   Photos: data/id-photos/<ID>.jpg
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent

T = {
 'en': dict(
   title='Verify a SAKAAR ID Card | SAKAAR',
   desc='Scan or enter the number on a SAKAAR identity card to check that it is genuine, valid and issued by SAKAAR.',
   kicker='Identity cards', h1='Verify a SAKAAR ID card',
   lead='Every identity card SAKAAR issues carries a number and a QR code. Scanning the QR opens this page and shows the card&rsquo;s details as recorded by SAKAAR.',
   label='ID card number', ph='SKR-EVT-27-001', btn='Verify',
   L=dict(verified='VERIFIED', verified_s='This identity card is genuine and valid, issued by SAKAAR.',
          expired='EXPIRED', expired_s='This card was issued by SAKAAR but its validity has ended. Do not accept it.',
          revoked='REVOKED', revoked_s='This card has been withdrawn by SAKAAR. Do not accept it.',
          notfound='NOT FOUND', notfound_s='No SAKAAR identity card exists with this number. Do not trust the card or the person presenting it, and please inform SAKAAR.',
          id='ID No.', role='Role', org='Organisation', scope='Authorised for', issued='Issued on',
          valid='Valid till', by='Issued by', checked='Checked on',
          money='The holder is not authorised to collect money, donations or sponsorship on behalf of SAKAAR.',
          enter='Enter the number printed on the card.', loading='Checking&hellip;',
          err='Could not check right now. Please try again or call +91 85100 97300.'),
   safety='<b>Before you trust any card:</b> make sure the address bar shows <b>sakaarindia.org</b> and the photo matches the person. For any doubt, call SAKAAR on <a href="tel:+918510097300">+91 85100 97300</a> or WhatsApp the ID number.'),
 'hi': dict(
   title='SAKAAR पहचान पत्र का सत्यापन | SAKAAR',
   desc='SAKAAR पहचान पत्र पर छपा नंबर या QR कोड जाँचें — कार्ड असली, वैध और SAKAAR द्वारा जारी है या नहीं।',
   kicker='पहचान पत्र', h1='SAKAAR पहचान पत्र सत्यापन',
   lead='SAKAAR द्वारा जारी हर पहचान पत्र पर एक नंबर और QR कोड होता है। QR स्कैन करते ही यह पेज खुलता है और SAKAAR के रिकॉर्ड में दर्ज विवरण दिखाता है।',
   label='पहचान पत्र नंबर', ph='SKR-EVT-27-001', btn='सत्यापित करें',
   L=dict(verified='सत्यापित', verified_s='यह पहचान पत्र असली और वैध है, SAKAAR द्वारा जारी।',
          expired='अवधि समाप्त', expired_s='यह कार्ड SAKAAR ने जारी किया था, पर इसकी वैधता समाप्त हो चुकी है। इसे स्वीकार न करें।',
          revoked='रद्द', revoked_s='यह कार्ड SAKAAR द्वारा वापस ले लिया गया है। इसे स्वीकार न करें।',
          notfound='नहीं मिला', notfound_s='इस नंबर का कोई SAKAAR पहचान पत्र नहीं है। कार्ड या व्यक्ति पर भरोसा न करें और SAKAAR को सूचित करें।',
          id='आईडी नं.', role='भूमिका', org='संस्था', scope='अधिकृत कार्य', issued='जारी तिथि',
          valid='वैधता', by='जारीकर्ता', checked='जाँच का समय',
          money='धारक SAKAAR के नाम पर कोई राशि, दान या प्रायोजन लेने हेतु अधिकृत नहीं है।',
          enter='कार्ड पर छपा नंबर लिखें।', loading='जाँच हो रही है&hellip;',
          err='अभी जाँच नहीं हो सकी। दोबारा प्रयास करें या +91 85100 97300 पर कॉल करें।'),
   safety='<b>किसी भी कार्ड पर भरोसा करने से पहले:</b> देखें कि ब्राउज़र में पता <b>sakaarindia.org</b> ही है और फ़ोटो व्यक्ति से मिलती है। संदेह हो तो SAKAAR को <a href="tel:+918510097300">+91 85100 97300</a> पर कॉल करें या आईडी नंबर WhatsApp करें।'),
}

CSS = """<style>
.vid-wrap{max-width:560px;margin:0 auto}
.vid-card{background:#fff;border:1px solid rgba(176,132,58,.35);border-radius:14px;overflow:hidden;box-shadow:0 10px 30px rgba(61,15,22,.10);margin-top:22px}
.vid-band{display:flex;align-items:center;gap:12px;padding:14px 18px;color:#fff;font-weight:700;letter-spacing:.06em}
.vid-band .ic{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.18);font-size:20px;flex:none}
.vid-band small{display:block;font-weight:500;letter-spacing:0;font-size:.82rem;opacity:.95;margin-top:2px}
.vid-ok{background:linear-gradient(135deg,#1f7a3f,#155c2f)} .vid-warn{background:linear-gradient(135deg,#b7791f,#8a5a12)} .vid-bad{background:linear-gradient(135deg,#a32020,#7a1515)}
.vid-body{display:grid;grid-template-columns:120px 1fr;gap:18px;padding:20px 18px 8px}
.vid-photo{width:120px;height:148px;object-fit:cover;border-radius:8px;border:2px solid #c39a48;background:#eee}
.vid-name{font-family:"Playfair Display",Georgia,serif;font-size:1.45rem;color:#3d0f16;margin:0 0 2px;line-height:1.2}
.vid-roleh{color:#5a1520;font-weight:600;font-size:.95rem;margin:0 0 10px}
.vid-dl{display:grid;grid-template-columns:auto 1fr;gap:5px 12px;font-size:.9rem;margin:0}
.vid-dl dt{color:#7a6550} .vid-dl dd{margin:0;color:#2a1a14;font-weight:500}
.vid-money{margin:12px 18px 0;padding:10px 12px;background:#fbf3e4;border-left:3px solid #c39a48;font-size:.86rem;color:#4a3a30;border-radius:4px}
.vid-foot{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;padding:12px 18px 16px;font-size:.78rem;color:#7a6550}
.vid-safe{margin-top:18px;font-size:.88rem;color:#4a3a30;background:#fff8ec;border:1px dashed #c9a14f;border-radius:10px;padding:12px 14px}
.vid-msg{margin-top:10px;font-size:.92rem;color:#5a1520}
@media(max-width:520px){.vid-body{grid-template-columns:1fr;justify-items:center;text-align:center}.vid-dl{text-align:left}}
@media print{.r8-nop,header.site,footer.site{display:none!important}}
</style>"""

SCRIPT = r"""<script>
(function(){var L=%(L)s,hi=%(hi)s,base=hi?'../':'';
var f=document.getElementById('vid-form'),inp=document.getElementById('vid-id'),out=document.getElementById('vid-out'),msg=document.getElementById('vid-msg');
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function norm(s){return String(s||'').toUpperCase().replace(/[\/\s_]+/g,'-').replace(/[^A-Z0-9-]/g,'').slice(0,30);}
function fd(d){if(!d)return'';var x=new Date(d+'T00:00:00+05:30');return x.toLocaleDateString(hi?'hi-IN':'en-IN',{day:'numeric',month:'long',year:'numeric'});}
function today(){var n=new Date(Date.now()+5.5*3600e3);return n.toISOString().slice(0,10);}
function band(cls,ic,t,s){return '<div class="vid-band '+cls+'"><span class="ic">'+ic+'</span><div>'+t+'<small>'+s+'</small></div></div>';}
function show(c,id){var now=new Date().toLocaleString(hi?'hi-IN':'en-IN',{timeZone:'Asia/Kolkata',dateStyle:'medium',timeStyle:'short'});
 if(!c){out.innerHTML='<div class="vid-card">'+band('vid-bad','&#10007;',L.notfound+' &middot; '+esc(id),L.notfound_s)+'<div class="vid-foot"><span>'+L.checked+': '+now+'</span></div></div>';out.hidden=false;return;}
 var st=c.status==='revoked'?'revoked':(c.valid_till&&today()>c.valid_till?'expired':'verified');
 var b=st==='verified'?band('vid-ok','&#10003;',L.verified,L.verified_s):st==='expired'?band('vid-warn','!',L.expired,L.expired_s):band('vid-bad','&#10007;',L.revoked,L.revoked_s);
 var g=function(k){return esc(hi&&c[k+'_hi']?c[k+'_hi']:c[k]);};
 out.innerHTML='<div class="vid-card">'+b+'<div class="vid-body"><img class="vid-photo" src="'+base+esc(c.photo)+'" alt="'+esc(c.name)+'" width="120" height="148"><div><p class="vid-name">'+g('name')+'</p><p class="vid-roleh">'+g('role')+'</p><dl class="vid-dl"><dt>'+L.id+'</dt><dd>'+esc(c.id)+'</dd><dt>'+L.org+'</dt><dd>'+g('org')+'</dd><dt>'+L.scope+'</dt><dd>'+g('scope')+'</dd><dt>'+L.issued+'</dt><dd>'+fd(c.issued)+'</dd><dt>'+L.valid+'</dt><dd>'+fd(c.valid_till)+'</dd><dt>'+L.by+'</dt><dd>'+g('issued_by')+'</dd></dl></div></div><p class="vid-money">'+L.money+'</p><div class="vid-foot"><span>SAKAAR India Development &amp; Empowerment Council &middot; CIN U88900DC2026NPL473044</span><span>'+L.checked+': '+now+'</span></div></div>';
 out.hidden=false;}
function check(raw){var id=norm(raw);if(!id){msg.innerHTML=L.enter;return;}msg.innerHTML=L.loading;
 fetch(base+'data/idcards.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json();}).then(function(d){msg.innerHTML='';
  var c=(d.items||[]).filter(function(x){return norm(x.id)===id;})[0];show(c,id);
  try{history.replaceState(null,'',location.pathname+'?id='+encodeURIComponent(id));}catch(_){}
  out.scrollIntoView({behavior:'smooth',block:'start'});}).catch(function(){msg.innerHTML=L.err;});}
f.addEventListener('submit',function(e){e.preventDefault();check(inp.value);});
var q=new URLSearchParams(location.search).get('id');if(q){inp.value=norm(q);check(q);}
})();
</script>"""


def build(lang):
    t = T[lang]; hi = lang == 'hi'
    src = (ROOT / ('hi/certificate.html' if hi else 'certificate.html')).read_text(encoding='utf-8')
    lines = src.split('\n')
    # locate <main id="main"> ... </main>
    mi = next(i for i, l in enumerate(lines) if '<main id="main">' in l)
    me = next(i for i, l in enumerate(lines) if '</main>' in l)
    head = '\n'.join(lines[:mi + 1]); tail = '\n'.join(lines[me:])
    head = head.replace('certificate.html', 'verify-id.html')
    head = re.sub(r'<title>[^<]*</title>', f'<title>{t["title"]}</title>', head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + t['desc'], head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + t['title'], head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + t['desc'], head)
    if 'name="robots"' not in head:
        head = head.replace('</title>', '</title>\n<meta name="robots" content="noindex, nofollow">', 1)
    else:
        head = re.sub(r'<meta name="robots"[^>]*>', '<meta name="robots" content="noindex, nofollow">', head)
    main = f'''{CSS}
<div class="r8-nop"><section class="phero"><div class="wrap"><p class="kicker">{t["kicker"]}</p><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p></div></section></div>
<section class="r5-sec r5-ivory"><div class="wrap vid-wrap">
<form class="r8-vform r8-nop" id="vid-form" novalidate><label for="vid-id">{t["label"]}</label><div><input id="vid-id" name="id" placeholder="{t["ph"]}" maxlength="30" autocomplete="off"><button class="r5-btn" type="submit"><span>{t["btn"]}</span></button></div></form>
<p class="vid-msg" id="vid-msg" role="status"></p>
<div id="vid-out" hidden></div>
<p class="vid-safe">{t["safety"]}</p>
</div></section>
{SCRIPT % dict(L=__import__("json").dumps(t["L"], ensure_ascii=False), hi="true" if hi else "false")}'''
    out = ROOT / ('hi/verify-id.html' if hi else 'verify-id.html')
    out.write_text(head + '\n' + main + '\n' + tail, encoding='utf-8')
    print('wrote', out)


if __name__ == '__main__':
    build('en'); build('hi')
