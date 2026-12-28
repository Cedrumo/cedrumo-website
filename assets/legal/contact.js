(() => {
  const form = document.getElementById('inquiry');
  const btn = form.querySelector('button');
  const status = form.querySelector('output');
  if (location.origin !== 'https://cedrumo.com') return;
  btn.disabled = false;
  form.addEventListener('submit',async e=>{
    e.preventDefault();
    if (btn.disabled) return;
    if (!form.elements.message.value.trim()) {form.elements.message.focus();status.textContent=form.dataset.empty;return;}
    btn.disabled = true;
    const controller = new AbortController();
    const timeout=setTimeout(()=>controller.abort(),20000);
    try {
      status.textContent='…';
      const response=await fetch(form.action,{method:'POST',headers:{'Content-Type':'application/json'},
        body: JSON.stringify({...Object.fromEntries(new FormData(form)),lang:document.documentElement.lang}),
        credentials:'omit',redirect:'error',signal:controller.signal});
      if(!response.ok || !(await response.json()).sent) throw new Error();
      form.reset();
      status.textContent=form.dataset.ok;
    } catch { status.textContent=form.dataset.error; }
    finally {clearTimeout(timeout);btn.disabled=false;}
  });
})();
