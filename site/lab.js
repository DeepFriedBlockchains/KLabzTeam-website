(() => {
  const year = document.getElementById('current-year');
  if (year) year.textContent = String(new Date().getFullYear());
  const toggle = document.querySelector('.lab-head button');
  if (toggle) {
    toggle.onclick = () => toggle.setAttribute('aria-expanded', toggle.getAttribute('aria-expanded') !== 'true');
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        toggle.setAttribute('aria-expanded','false');
        toggle.focus();
      }
    });
  }
  const search = document.querySelector('[data-search]');
  if (search) {
    const items = [...document.querySelectorAll('[data-result]')];
    search.oninput = () => {
      const query = search.value.toLowerCase().trim();
      items.forEach(item => item.hidden = !item.textContent.toLowerCase().includes(query));
      const total = items.filter(item => !item.hidden).length;
      document.querySelector('#matches').textContent = total ? total + ' matching questions' : 'No matches. Try another word or contact the team.';
    };
  }
  const phases = [...document.querySelectorAll('.flow li')];
  if (phases.length) {
    const observe = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) entry.target.classList.add('seen');
    }), {rootMargin:'0px 0px -8% 0px'});
    phases.forEach(step => observe.observe(step));
    document.querySelectorAll('.controls button').forEach(button => {
      button.onclick = () => {
        document.querySelectorAll('.controls button').forEach(b => b.setAttribute('aria-pressed', b === button));
        phases.forEach(step => step.hidden = button.value !== 'All' && step.dataset.topic !== button.value);
        const shown = phases.filter(step => !step.hidden);
        const done = shown.filter(step => step.classList.contains('done')).length;
        const meter = document.querySelector('progress');
        meter.max = shown.length;
        meter.value = done;
        document.querySelector('#count').textContent = done + ' of ' + shown.length + ' milestones complete';
      };
    });
  }
  const form = document.querySelector('.lab-form');
  if (form) {
    const topic = new URLSearchParams(parent.active.search).get('topic');
    if ([...form.elements.topic.options].some(o => o.value === topic)) form.elements.topic.value = topic;
    form.addEventListener('submit', event => {
      event.preventDefault();
      const data = new FormData(form);
      const body = data.get('message').trim() + '\n\n' + data.get('name').trim() + '\n' + data.get('reply');
      form.querySelector('output').textContent = 'Send the draft in your email app. If nothing opened, email contact@kasuallabz.xyz directly.';
      location.href = 'mailto:contact@kasuallabz.xyz?subject=' + encodeURIComponent('KasualLabz · '+data.get('topic')) + '&body=' + encodeURIComponent(body);
    });
  }
  const slider = document.getElementById('delay');
  if (slider) {
    slider.oninput = () => {
      document.getElementById('delay-value').textContent = slider.value + ' ms';
      const arrival = Number(slider.value);
      document.getElementById('example').textContent = arrival < 200 ?
        'Node B sees block A before building its next block at 200 ms. It can reference A.' :
        arrival === 200 ? 'Both events happen at 200 ms. Which happens first depends on processing order.' :
        'Node B builds before it hears about A. The two blocks can be parallel. A later block can reference both.';
    };
    slider.oninput();
  }
})();
