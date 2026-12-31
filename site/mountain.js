const menu = document.querySelector('#menu');
menu.addEventListener('click', () => {
  menu.setAttribute('aria-expanded', menu.getAttribute('aria-expanded') !== 'true');
});
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) menu.setAttribute('aria-expanded', 'false');
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    menu.setAttribute('aria-expanded', 'false');
    menu.focus();
  }
});

const steps = document.querySelectorAll('.steps button');
steps.forEach(step => step.addEventListener('click', () => {
  steps.forEach(item => item.setAttribute('aria-pressed', item === step));
  document.querySelector('#roadmap p').textContent = step.dataset.info;
}));

const reduced = matchMedia('(prefers-reduced-motion: reduce)');
let pauseTimer;
function ripple(x, y) {
  if (!enabled || reduced.matches || document.querySelector('dialog[open]')) return;
  for (let delay of [0, 200, 400]) {
    const ring = document.createElement('span');
    ring.className = 'ring';
    ring.style.cssText = 'left:' + x + 'px;top:' + y + 'px;animation-delay:' + delay + 'ms';
    ring.onanimationend = () => ring.remove();
    document.body.append(ring);
  }
}
document.addEventListener('pointermove', event => {
  clearTimeout(pauseTimer);
  if (event.pointerType === 'mouse') {
    pauseTimer = setTimeout(() => ripple(event.clientX, event.clientY), 160);
  }
});
document.documentElement.addEventListener('pointerleave', () => clearTimeout(pauseTimer));
document.addEventListener('pointerdown', event => {
  clearTimeout(pauseTimer);
  ripple(event.clientX, event.clientY);
});

// Only the sky and the water are redrawn. All coordinates below use the
// original alpine artwork as a fixed reference, independent of screen DPI.
const scene = document.querySelector('.scene');
const landscape = scene.querySelector('.landscape');
const sky = scene.querySelector('.sky').getContext('2d');
const lake = scene.querySelector('.lake').getContext('2d');
const motion = document.querySelector('#motion');
let enabled = !reduced.matches;
let inView = true;
let frame = 0;
let last = -Infinity;
const {sin, cos, PI} = Math;

// Build one soft vertical ray and reuse it across two independent curtains.
const ray = document.createElement('canvas');
ray.width = 2;
ray.height = 72;
const brush = ray.getContext('2d');
const light = brush.createLinearGradient(0,0,0,72);
light.addColorStop(0,'#00d5ff00');
light.addColorStop(.5,'#00ffe253');
light.addColorStop(.80,'#09ffdcbf');
light.addColorStop(.88,'#aefff5');
light.addColorStop(1,'#00ffc400');
brush.fillStyle = light;
brush.fillRect(0,0,2,72);

function curtain(t, start, width, right) {
  const pulse = .56 + .43 * sin(2.05*t);
  for (let x = 0; x < width; x += 2) {
    const u = x/width;
    const phase = u*14 - t*2.8;
    const ridge = right ? 75 - 59*u : 51 + 16*u;
    const base = ridge + 5*sin(phase) + 4*sin(phase*.48+t*2);
    const height = 36 + 21*pulse + 12*cos(phase*.75) + 8*sin(x*3.84);
    sky.globalAlpha = pulse * sin(PI*u) * (.78 + .2*sin(x*1.4+t*3));
    sky.drawImage(ray,start+x,base-height,2.3,height);
  }
}

// A small pre-sampled texture keeps the source artwork out of the frame loop.
const reflection = document.createElement('canvas');
reflection.width = 650;
reflection.height = 235;
const texture = reflection.getContext('2d');
let ready = false;
function prepareLake() {
  if (!landscape.naturalWidth || ready) return;
  texture.drawImage(landscape,0,0,650,235);
  ready = true;
}
landscape.addEventListener('load',prepareLake);
prepareLake();

const glint = document.createElement('canvas');
glint.width = 32;
glint.height = 1;
const shine = glint.getContext('2d');
const fade = shine.createLinearGradient(0,0,32,0);
fade.addColorStop(0,'#00ffe500');
fade.addColorStop(.48,'#baffff');
fade.addColorStop(1,'#00ffe500');
shine.fillStyle = fade;
shine.fillRect(0,0,32,1);

function drawLake(t) {
  if (!ready) return;
  lake.clearRect(0,0,520,108);
  for (let y=0; y<108; y++) {
    const depth = y/108;
    const wave = y*.62 - t*4.5 + 1.6*sin(y*.19-t*1.7);
    const dx = (4 + depth*8)*sin(wave) + 3*sin(y*2+t*3);
    const dy = 1.8*sin(wave*.64) + .8*cos(y*2.2-t*4);
    // The right inlet begins higher in the picture than the left shoreline.
    const left = Math.max(0, 325 - y*14);
    const end = 504 - Math.max(0,y-35)*.88;
    lake.globalAlpha = Math.min(1,y/9,(108-y)/10);
    lake.drawImage(reflection,65+left+dx,117.5+y+dy,end-left,1,left,y,end-left,1);
    for (const center of [112,408,450]) {
      if (center < left+20 || center > end-18) continue;
      const intensity = Math.max(0,sin(wave+center)*cos(y*2.63+t*.9));
      if (intensity < .05) continue;
      lake.globalAlpha = intensity * .76 * Math.min(1,y/10,(108-y)/12);
      lake.drawImage(glint,center-dx+9*sin(y*4)-7,y,5+intensity*15,1);
    }
  }
}

// Work in coordinates of a 1000 × 563 view of alpine.webp. Only the
// waterfall and the inlet need this extra layer, even on large displays.
const falls = scene.querySelector('.falls').getContext('2d');
falls.setTransform(2,0,0,2,-1460,-240);
const plume = document.createElement('canvas');
plume.width = plume.height = 64;
const vapor = plume.getContext('2d');
const haze = vapor.createRadialGradient(32,32,0,32,32,32);
haze.addColorStop(0,'#efffff');
haze.addColorStop(.42,'#a8faff94');
haze.addColorStop(1,'#5bdeff00');
vapor.fillStyle = haze;
vapor.fillRect(0,0,64,64);

// Each stream follows its own lip, with horizontal momentum giving way
// to gravity. Sampling points along each path once keeps the loop small.
const streams = [];
function addFall(x, y, width, slope, drop, count) {
  for (let i = 0; i < count; i++) {
    const u = (i+.5)/count;
    const lip = y - slope*u;
    const bend = 7 + 3*sin(i*2.7) + u*4;
    const points = [];
    for (let k=0; k<=100; k++) {
      const p = k/100;
      points.push([
        x + width*u - bend*(1-Math.exp(-5*p)) - p*(6+u*4) + p*sin(16*p+i),
        lip + (drop-lip)*p*p
      ]);
    }
    streams.push({points,phase:(i*.618+x*.01)%1, speed:.77+.12*cos(i), width:.65+1.9*u*u, shadow:i%3===1});
  }
}
addFall(779,166,6,2,243,5);
addFall(789,163,13,5,244,10);
addFall(834,147,37,11,241,28);

function drawFalls(t) {
  falls.clearRect(730,120,180,225);
  falls.lineCap = 'round';
  for (const stream of streams) {
    const {points,phase,speed,width,shadow} = stream;
    const head = (phase+t*speed)%1;
    for (let j=0; j<3; j++) {
      const p = (head+j/3)%1;
      const index = Math.floor(p*100);
      const tail = Math.max(0,index-8-j*2);
      falls.globalAlpha = Math.min(1,p*8,(1-p)*6)*(shadow ? .54 : .8);
      falls.strokeStyle = shadow ? '#006983' : j===1 ? '#62faff' : '#f0ffff';
      falls.lineWidth = width*(.48+p*.83);
      falls.beginPath();
      falls.moveTo(...points[tail]);
      falls.lineTo(...points[index]);
      falls.stroke();
    }
  }
  // Spray rises behind the shoreline, while the outflow passes through
  // the narrow opening between the two banks.
  for (let i=0; i<20; i++) {
    const age = (t*.53+i*.618)%1;
    const x = (i%3===0?782:827) + 12*sin(i*4.8) - age*13;
    const y = 248 - age*(10+8*cos(i));
    const r = 9 + age*15;
    falls.globalAlpha = .49*sin(age*PI);
    falls.drawImage(plume,x-r,y-r*.7,2*r,1.4*r);
  }
  for (let i=0; i<22; i++) {
    const p = (t*.92+i*.618)%1;
    const x = 810 + 6*sin(i*2.4) + 11*p*p;
    falls.globalAlpha = .92*sin(PI*p);
    falls.drawImage(glint,x-6,258+22*p,10+p*9,1.4);
  }
  // Flatten the expanding wave fronts in perspective, breaking them up
  // where they meet the animated lake reflection.
  for (let i=0; i<5; i++) {
    const p = (t*.34+i/5)%1;
    falls.globalAlpha = .84*sin(PI*Math.sqrt(p));
    falls.strokeStyle = '#8bfffa';
    falls.lineWidth = .8 + p*.55;
    falls.beginPath();
    for (let k=-30; k<=30; k++) {
      const u = k/30;
      const x = 816 + 10*p + u*(9+p*65);
      const y = 273 + 47*p*(1-.72*u*u) + .72*sin(k*.85-t*4);
      if (k===-30 || sin(k*.42+t*3+i)<-.55) falls.moveTo(x,y);
      else falls.lineTo(x,y);
    }
    falls.stroke();
  }
}

function animate(now) {
  frame = requestAnimationFrame(animate);
  if (now-last < 1000/24-1) return;
  last = now;
  const t = now/1000;
  sky.clearRect(0,0,480,90);
  curtain(t,28,219,false);
  curtain(t+.6,283,182,true);
  drawLake(t);
  drawFalls(t);
}
function syncMotion() {
  cancelAnimationFrame(frame);
  motion.textContent = enabled ? 'Pause motion' : 'Play motion';
  motion.setAttribute('aria-pressed',String(enabled));
  scene.classList.toggle('still',!enabled);
  if (enabled && !document.hidden && inView) frame = requestAnimationFrame(animate);
  if (!enabled) document.querySelectorAll('.ring').forEach(ring => ring.remove());
}
motion.onclick = () => { enabled = !enabled; syncMotion(); };
document.addEventListener('visibilitychange',syncMotion);
reduced.addEventListener('change', () => { enabled = !reduced.matches; syncMotion(); });
if ('IntersectionObserver' in window) {
  new IntersectionObserver(([entry]) => {
    inView = entry.isIntersecting;
    syncMotion();
  }).observe(scene);
}
syncMotion();
