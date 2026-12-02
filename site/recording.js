// GIFs load only after an explicit play action, including reduced-motion users.
document.querySelectorAll('[data-recording]').forEach(button=>{
 const frame=button.nextElementSibling;
 const stop=()=>{frame.replaceChildren();button.textContent=button.dataset.play;button.setAttribute('aria-pressed','false');};
 button.setAttribute('aria-pressed','false');
 button.addEventListener('click',()=>{
  if(frame.firstChild){stop();return;}
  const image=document.createElement('img');image.src=button.dataset.recording;image.alt=button.dataset.play;image.loading='eager';
  frame.replaceChildren(image);button.textContent=button.dataset.stop;button.setAttribute('aria-pressed','true');
 });
 button.closest('details').addEventListener('toggle',event=>{if(!event.target.open)stop();});
});
// Preserve deep links to useful reference content moved into the disclosure.
function revealHash(){if(!location.hash)return;let target;try{target=document.getElementById(decodeURIComponent(location.hash.slice(1)));}catch{return;}if(!target)return;for(let p=target.parentElement;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;target.scrollIntoView();}
window.addEventListener('hashchange',revealHash);revealHash();
