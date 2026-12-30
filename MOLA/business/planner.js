(() => {
  "use strict";
  const towns = ["Alaró","Alcúdia","Algaida","Andratx","Artà","Benestar - sa Cabana","Binissalem","Bunyola","Cala d’Or","Cala Millor","Cala Ratjada","Calvià","Campanet","Campos","Can Picafort","Canyamel","Capdepera","Colònia de Sant Jordi","Consell","Es Pont d’Inca","Esporles","Felanitx","Inca","Lloseta","Llucmajor","Magaluf","Manacor","Montuïri","Muro","Palma · Can Pastilla","Palma · Centre / Jaume III","Palma · El Molinar / Portixol","Palma · Pere Garau","Palma · Plaça d’Espanya","Palma · Porto Pi / Passeig Marítim","Palma · Santa Catalina","Palmanova","Peguera","Petra","Platja d’Alcúdia","Pollença","Porreres","Port d’Alcúdia","Port d’Andratx","Port de Pollença","Port de Sóller","Portals Nous","Porto Cristo","Portocolom","Pòrtol","Portopetro","S’Arenal","Sa Cabaneta","Sa Coma","Sa Pobla","Sa Torre","Santa Margalida","Santa Maria del Camí","Santa Ponça","Santanyí","Selva","Ses Salines","Sineu","Sóller","Son Ferrer","Son Servera","Valldemossa","Vilafranca de Bonany"];
  const root = document.getElementById('planner');
  const contact = document.querySelector('#contact form');
  if (!root || !contact) return;
  const langs = ['de', 'en', 'es'];
  const lang = document.documentElement.lang;
  const tr = (de,en,es) => [de,en,es][langs.indexOf(lang)];
  const packages = {
    local: ['Local',29,30,1,2,tr('1 Ort · 1 Kategorie','1 town · 1 category','1 localidad · 1 categoría')],
    regional: ['Regional',49,30,5,1,tr('Bis 5 Orte · 1 Kategorie','Up to 5 towns · 1 category','Hasta 5 localidades · 1 categoría')],
    premium: ['Premium',99,30,0,3,tr('Alle Orte · mehrere Kategorien','All towns · multiple categories','Todas las localidades · varias categorías')],
    season: [tr('Saison','Seasonal','Temporada'),19,14,1,4,tr('1 Ort · 1 Kategorie','1 town · 1 category','1 localidad · 1 categoría')]
  };
  const labels = {
    restaurant: 'Restaurant', bar: 'Bar', cafe: tr('Café','Café','Cafetería'),
    bicycle: tr('Fahrradverleih und Werkstatt','Bike hire and repair','Alquiler y taller de bicicletas'),
    supermarket: tr('Supermarkt & Lebensmittel','Groceries','Alimentación'),
    hardware: tr('Baumarkt & Garten','DIY & garden','Bricolaje y jardín'),
    drugstore: tr('Drogeriemarkt','Personal care','Droguería')
  };
  if (lang==='es') labels.restaurant='Restaurante';
  const date = new Intl.DateTimeFormat(lang,{timeZone:'UTC',day:'numeric',month:'short',year:'numeric'});
  const today = () => new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Madrid'}).format(new Date());
  const money = n => new Intl.NumberFormat(lang,{style:'currency',currency:'EUR',maximumFractionDigits:0}).format(n);
  const duration = n => n+' '+tr('Tage','days','días');
  const title = tr('Anzeige planen','Plan your ad','Planifica tu anuncio');
  const example = tr('Ihr Unternehmen','Your business','Tu negocio');
  const placeholder = tr('Was möchten Sie Ihren Kunden anbieten?','What would you like to offer?','¿Qué quieres ofrecer a tus clientes?');
  const selectTown = tr('Ort wählen','Select town','Elegir localidad');
  const allTowns = tr('Alle MOLA-Orte','All MOLA locations','Todas las localidades de MOLA');
  const invalid = tr('Bitte prüfen Sie Name, Text und Zieladresse.','Please check the name, text and destination.','Revisa el nombre, el texto y la dirección.');
  const urlHelp = tr('Direkte HTTPS-Adresse ohne Abfrageparameter.','Direct HTTPS address without query parameters.','Dirección HTTPS directa sin parámetros.');
  const action = tr('In Anfrage übernehmen','Add to enquiry','Añadir a la solicitud');
  // Only developer-controlled strings enter the layout. User content uses textContent and value.
  root.innerHTML = '<div class="eyebrow">'+tr('Händlerportal · Vorschau','Advertiser portal · Preview','Portal de anunciantes · Vista previa')+'</div>'+
    '<h2>'+title+'</h2><p>'+tr('Wählen Sie, wo und wann Ihr Angebot erscheint. Die Anfrage ist unverbindlich.',
      'Choose where and when to show your offer. Enquiries are non-binding.',
      'Elige dónde y cuándo aparecerá tu oferta. La solicitud no es vinculante.')+'</p>'+
    '<div class="mp-plans" role="group" aria-label="'+title+'">'+Object.entries(packages).map(([id,[label,price,days,,,scope]])=>
      '<button type="button" data-plan="'+id+'" aria-pressed="'+(id==='local')+'"><strong>'+label+'</strong><span>'+scope+'</span><b>'+money(price)+' <em>/ '+duration(days)+'</em></b></button>').join('')+'</div>'+
    '<div class="mp-grid"><form id="mp-config"><label>'+example+'<input name="brand" maxlength="60" required autocomplete="organization"></label>'+
    '<label>'+tr('Start auf Mallorca','Start in Mallorca','Inicio en Mallorca')+'<input name="start" type="date" required></label>'+
    '<label data-scope>'+tr('Kategorie','Category','Categoría')+'<select name="category"></select></label>'+
    '<label data-scope>'+tr('Ort der Anzeige','Ad location','Localidad del anuncio')+'<select name="place"></select></label>'+
    '<div class="wide mp-extra" hidden></div>'+
    '<label class="wide">'+tr('Anzeigentext','Ad copy','Texto del anuncio')+' · '+lang.toUpperCase()+'<textarea name="copy" rows="3" maxlength="120" required></textarea></label>'+
    '<label class="wide">'+tr('Zielseite','Destination','Página de destino')+'<input name="dest" type="url" required maxlength="240" placeholder="https://"><span>'+urlHelp+'</span></label>'+
    '<label class="wide">'+tr('Bild testen (optional)','Try an image (optional)','Probar una imagen (opcional)')+'<input name="photo" type="file" accept="image/jpeg,image/png,image/webp"><span>'+
      tr('Bis 3 MB. Das Bild bleibt auf Ihrem Gerät und wird nicht mitgesendet.','Up to 3 MB. The image stays on your device and is not submitted.','Hasta 3 MB. La imagen se queda en tu dispositivo y no se envía.')+'</span></label>'+
    '<button class="button" type="submit">'+action+' →</button><output role="status"></output></form>'+
    '<aside><div class="mp-label">'+tr('So sieht Ihre Anzeige aus','Your ad preview','Así se verá tu anuncio')+'</div>'+
    '<div class="mp-ad"><span>'+tr('Werbung','Ad','Publicidad')+'</span><img hidden alt=""><strong></strong><p></p><b>'+tr('Website öffnen','Open website','Abrir sitio web')+' ↗</b></div>'+
    '<div class="mp-summary" aria-live="polite"><strong></strong><b></b><span></span><span></span></div><p>'+
    tr('Unverbindliche Nettopreise. CEDRUMO prüft Inhalt und Verfügbarkeit vor dem Angebot. Keine automatische Buchung.',
       'Indicative prices before tax. CEDRUMO reviews content and availability before quoting. No automatic booking.',
       'Precios orientativos sin impuestos. CEDRUMO revisa el contenido y la disponibilidad antes de enviar el presupuesto. Sin reserva automática.')+
    '</p></aside></div>';
  const $ = sel => root.querySelector(sel);
  const form = $('#mp-config'), fields = form.elements, preview = $('.mp-ad'), summary = $('.mp-summary');
  const [brand,start,category,place,copy,dest,photo] = ['brand','start','category','place','copy','dest','photo'].map(n=>fields.namedItem(n));
  // Explicit action only. Never transfer contact details, media, payment or approval flags.
  const localPreview=location.origin==='http://127.0.0.1:18332';
  const base=(localPreview?'http://127.0.0.1:18334':'https://mola-mallorca.web.app')+'/monetization/portal/?lang='+lang;
  const portal=document.createElement('button');
  portal.type='submit';portal.className='button';
  portal.textContent=tr('Im Testportal öffnen','Open in test portal','Abrir en el portal de prueba');
  const account=document.createElement('a');
  account.href=base;
  account.textContent=tr('Zum Händlerkonto','Advertiser sign-in','Acceso de anunciantes');
  if(localPreview || document.body.dataset.merchantPortal==='test'){
    form.append(portal,account);
  }
  const extra = $('.mp-extra');
  let plan='local', reader, lastDraft='', pending=null;
  start.min=start.value=today();
  for (const [value,name] of Object.entries(labels)) category.add(new Option(name,value));
  place.add(new Option(selectTown,''));
  towns.forEach(t=>place.add(new Option(t,t)));
  for (let i=2;i<=5;i++) {
    const next=place.cloneNode(true);
    next.name='town'+i;
    next.setAttribute('aria-label',selectTown+' '+i);
    extra.append(next);
  }
  const places=[place,...extra.querySelectorAll('select')];
  function draft() {
    const [label,price,days,count,format]=packages[plan];
    const through=start.value ? new Date(Date.parse(start.value)+(days-1)*86400000).toISOString().slice(0,10) : '';
    return {label,price,format,creative:{plan,name:brand.value.trim(),
      towns:places.slice(0,count).map(p=>p.value).filter(Boolean),
      category:count ? category.value : '*',from:start.value,through,
      copy:{[lang]:copy.value.trim()},url:dest.value.trim()}};
  }
  function render(){
    const {label,price,creative:a}=draft();
    preview.querySelector('strong').textContent=a.name||example;
    preview.querySelector('p').textContent=a.copy[lang]||placeholder;
    summary.children[0].textContent='MOLA '+label;
    summary.children[1].textContent=money(price);
    summary.children[2].textContent=a.from ? date.format(new Date(a.from))+' – '+date.format(new Date(a.through)) : '—';
    summary.children[3].textContent=a.category==='*'?allTowns:(a.towns.join(', ')||selectTown)+' · '+labels[a.category];
  }
  function choose(id){
    plan=id;
    for(const button of root.querySelectorAll('[data-plan]'))button.setAttribute('aria-pressed',String(button.dataset.plan===plan));
    for(const el of root.querySelectorAll('[data-scope]'))el.hidden=plan==='premium';
    extra.hidden=plan!=='regional';
    place.required=plan!=='premium';
    places.forEach((v,i)=>{v.disabled=i>=packages[plan][3];v.setCustomValidity('');});
    render();
  }
  root.querySelectorAll('[data-plan]').forEach(button=>button.addEventListener('click',()=>choose(button.dataset.plan)));
  form.addEventListener('input',()=>{
    for(const field of [brand,copy,dest,...places])field.setCustomValidity('');
    $('output').textContent='';
    render();
  });
  photo.addEventListener('change',()=>{
    const file=photo.files[0], img=preview.querySelector('img');
    if(reader)reader.abort();
    img.removeAttribute('src');
    img.hidden=true;
    photo.setCustomValidity('');
    if(!file)return;
    if(file.size>3145728 || !['image/webp','image/jpeg','image/png'].includes(file.type)){
      photo.setCustomValidity('JPG, PNG, WebP · max. 3 MB');photo.reportValidity();return;
    }
    reader=new FileReader();
    img.onerror=()=>{img.hidden=true;photo.setCustomValidity('JPG, PNG, WebP');photo.reportValidity();};
    img.onload=()=>{img.hidden=false;};
    reader.onload=()=>{img.src=reader.result;};
    reader.readAsDataURL(file);
  });
  form.addEventListener('submit',e=>{
    e.preventDefault();
    start.min=today();
    const {creative:a,format,price}=draft();
    if(new Set(a.towns).size!==a.towns.length)place.setCustomValidity(tr('Orte bitte nur einmal auswählen.','Select each town once.','Elige cada localidad una sola vez.'));
    const blocked=value=>/claudiaparr|parrclaudia|consultaarta|629317573/.test(value.normalize('NFKD').toLowerCase().replace(/[^a-z0-9]/g,''));
    for (const field of [brand,copy]) {
      field.value=field.value.trim().replace(/\s+/g,' ');
      if(!field.value || /[<>\p{C}]/u.test(field.value) || blocked(field.value))field.setCustomValidity(invalid);
    }
    a.copy[lang]=copy.value;
    a.name=brand.value;
    let u;
    try{ u=new URL(a.url); }catch{}
    if(!u || !/^https:\/\/(?:[a-z0-9][a-z0-9-]*\.)+[a-z]{2,24}\/[a-zA-Z0-9/_-]*$/.test(u.href) ||
       u.pathname.includes('//') || /\.(local|internal|localhost)$/.test(u.hostname) || u.href.length>240 || blocked(u.href))dest.setCustomValidity(urlHelp);
    if(!form.reportValidity())return;
    a.url=u.href;
    if(e.submitter===portal){
      location.assign(base+'#draft='+encodeURIComponent(JSON.stringify(a)));
      return;
    }
    const c=contact.elements;
    const text=['MOLA '+packages[plan][0]+' · '+money(price)+' · '+duration(packages[plan][2]),
      a.from+' – '+a.through, a.category==='*'?allTowns:a.towns.join(', ')+' · '+labels[a.category],
      a.name, a.copy[lang], a.url].join('\n');
    const rest=lastDraft && c.message.value.startsWith(lastDraft) ? c.message.value.slice(lastDraft.length).trim() : c.message.value.trim();
    const complete=text+(rest?'\n\n'+rest:'');
    if(complete.length>c.message.maxLength){$('output').textContent=tr('Bitte kürzen Sie die Nachricht im Kontaktformular.','Please shorten your message in the contact form.','Acorta el mensaje en el formulario de contacto.');return;}
    lastDraft=text;
    pending=a;
    c.message.rows=8;
    c.message.value=complete;
    if(!c.company.value)c.company.value=a.name;
    c.format.value=String(format);
    if(!c.town.value && a.towns.length)c.town.value=a.towns[0];
    document.querySelector('#contact').scrollIntoView();
    c.company.focus({preventScroll:true});
  });
  // The existing contact handler sends a draft, never a publication or payment instruction.
  contact.addEventListener('formdata',e=>{
    if(!pending || !lastDraft)return;
    const message=e.formData.get('message');
    if(!message.startsWith(lastDraft))return;
    const full=message+'\n\nMOLA-DRAFT/1 '+JSON.stringify(pending);
    if(full.length<=2400)e.formData.set('message',full);
  });
  contact.addEventListener('reset',()=>{lastDraft='';pending=null;});
  const link=document.querySelector('[data-event="partner"]');
  link.href='#planner';
  link.firstChild.nodeValue=title+' ';
  choose(plan);
  root.hidden=false;
  if(location.hash==='#planner')root.scrollIntoView();
})();
