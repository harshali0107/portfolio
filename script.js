// The plain, decorated spines. Seeded, so the shelves look the same on every visit.
const P=[['#b8442f','#f3d9ae'],['#23594f','#e5b85c'],['#e0a045','#5b2231'],['#2f57c4','#f3ead9'],['#efe1c6','#b8442f'],['#5b2231','#e9a77c'],['#89a5c9','#1d2b57'],['#d98a6a','#3a1a2a'],['#3c6b78','#f3ead9']];
let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;let last=-1;

function spine(h){const w=Math.round(26+R()*26);h=Math.round(h*(.74+R()*.26));let k;do k=Math.floor(R()*P.length);while(k===last);last=k;const[a,b]=P[k],m=w/2,t=Math.floor(R()*6);let o='';
const band=y=>`<rect y="${y}" width="${w}" height="4" fill="${b}"/>`;
if(t==0)for(let y=34;y<h-36;y+=w*.8)o+=`<path d="M5 ${y+w*.6}L${m} ${y}L${w-5} ${y+w*.6}Z" fill="none" stroke="${b}" stroke-width="2"/>`;
if(t==1)for(let y=36;y<h-30;y+=24)o+=`<circle cx="${m}" cy="${y}" r="5" fill="${b}"/>`;
if(t==2)o+=`<ellipse cx="${m}" cy="${h*.3}" rx="${m-6}" ry="${m+2}" fill="${b}"/><rect x="${m-1.5}" y="${h*.3+m+12}" width="3" height="${Math.max(0,h*.5-m)}" fill="${b}"/>`;
if(t==3)o+=`<rect x="5" y="30" width="${w-10}" height="${h*.42}" fill="${b}"/>`+band(h*.42+44)+band(h*.42+54);
if(t==4){o+=`<path d="M${m} 34V${h-34}" stroke="${b}" stroke-width="2"/>`;for(let y=46;y<h-46;y+=20)o+=`<path d="M${m} ${y+12}Q5 ${y+8} 6 ${y-4}Q${m} ${y-2} ${m} ${y+12}Q${w-5} ${y+8} ${w-6} ${y-4}Q${m} ${y-2} ${m} ${y+12}" fill="${b}"/>`}
if(t==5)for(let y=38;y<h-34;y+=30)o+=`<path d="M${m} ${y}l${m-6} 11l${6-m} 11l${6-m} -11Z" fill="${b}"/>`;
return[w,h,`<rect width="${w}" height="${h}" fill="${a}"/>${band(12)}${band(20)}${band(h-18)}${o}<rect width="4" height="${h}" fill="#000" opacity=".16"/>`]}
const wrap=([w,h,i])=>`<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${i}</svg>`;

function fill(){s=7;document.querySelectorAll('.books').forEach(e=>{e.innerHTML='';const W=e.clientWidth-20,H=e.clientHeight-24;if(W<30)return;
if('lean'in e.dataset){const a=spine(H*.82),b=spine(H*.84);e.innerHTML=`<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="overflow:visible"><g transform="translate(${W*.12} ${H}) rotate(15) translate(0 ${-a[1]})">${a[2]}</g><g transform="translate(${W*.12+a[0]*1.04} ${H}) rotate(15) translate(0 ${-b[1]})">${b[2]}</g></svg>`;return}
let x=0,out='',lim=W*Math.min(1,+e.dataset.fill);const tall=+e.dataset.fill>1?H*1.5:H*.94;while(1){const b=spine(tall);if(x+b[0]>lim)break;x+=b[0];out+=wrap(b)}e.innerHTML=out})}

fill();
let wait;
addEventListener('resize', () => { clearTimeout(wait); wait = setTimeout(fill, 150); });

document.querySelectorAll('#year').forEach(el => { el.textContent = new Date().getFullYear(); });

// home: pause button, and the blurb under the covers
const stop = document.querySelector('.stop');
if (stop) {
  stop.onclick = () => {
    const still = stop.parentNode.classList.toggle('still');
    stop.textContent = still ? 'Play' : 'Pause';
    stop.setAttribute('aria-pressed', still);
  };
  const h = document.querySelector('#blurb h2'), p = document.querySelector('#blurb p');
  document.querySelectorAll('.cov').forEach(c => ['mouseenter', 'focus'].forEach(e => c.addEventListener(e, () => {
    h.textContent = c.dataset.t; p.textContent = c.dataset.d;
  })));
}
