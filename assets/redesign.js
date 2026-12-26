(() => {
  const desktopGroups = [...document.querySelectorAll('.nav-group')];
  desktopGroups.forEach((group) => {
    const button = group.querySelector('button');
    const setOpen = (open) => {
      desktopGroups.forEach((other) => {
        if (other !== group) {
          other.classList.remove('open');
          other.querySelector('button').setAttribute('aria-expanded', 'false');
        }
      });
      group.classList.toggle('open', open);
      button.setAttribute('aria-expanded', String(open));
    };
    button.addEventListener('click', () => setOpen(!group.classList.contains('open')));
  });

  const toggle = document.querySelector('.menu-toggle');
  const drawer = document.querySelector('.mobile-drawer');
  const closeButton = document.querySelector('.drawer-close');
  const backdrop = document.querySelector('.drawer-backdrop');
  let returnFocus;
  const focusable = () => [...drawer.querySelectorAll('a,button,summary')].filter((item) => item.getClientRects().length > 0);
  const setDrawer = (open) => {
    if (open) returnFocus = document.activeElement;
    drawer.classList.toggle('open', open);
    if (open) {
      drawer.inert = false;
      drawer.setAttribute('aria-hidden', 'false');
    } else {
      returnFocus?.focus();
      drawer.inert = true;
      drawer.setAttribute('aria-hidden', 'true');
    }
    toggle.setAttribute('aria-expanded', String(open));
    backdrop.hidden = !open;
    document.body.classList.toggle('drawer-open', open);
    if (open) closeButton.focus();
  };
  toggle?.addEventListener('click', () => setDrawer(true));
  closeButton?.addEventListener('click', () => setDrawer(false));
  backdrop?.addEventListener('click', () => setDrawer(false));
  drawer?.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => setDrawer(false)));

  document.addEventListener('click', (event) => {
    if (!event.target.closest('.nav-group')) desktopGroups.forEach((group) => {
      group.classList.remove('open');
      group.querySelector('button').setAttribute('aria-expanded', 'false');
    });
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') {
      desktopGroups.forEach((group) => {
        group.classList.remove('open');
        group.querySelector('button').setAttribute('aria-expanded', 'false');
      });
      if (drawer?.classList.contains('open')) setDrawer(false);
    }
    if (event.key === 'Tab' && drawer?.classList.contains('open')) {
      const items = focusable();
      if (event.shiftKey && document.activeElement === items[0]) { event.preventDefault(); items.at(-1).focus(); }
      else if (!event.shiftKey && document.activeElement === items.at(-1)) { event.preventDefault(); items[0].focus(); }
    }
  });
  window.addEventListener('resize', () => { if (innerWidth >= 900 && drawer?.classList.contains('open')) setDrawer(false); });

  const current = location.pathname === '/' ? '/' : location.pathname;
  document.querySelectorAll('header a, .mobile-drawer a').forEach((link) => {
    if (link.getAttribute('href') === current) { link.classList.add('active'); link.setAttribute('aria-current', 'page'); }
  });

  document.querySelectorAll('[data-filter]').forEach((button) => button.addEventListener('click', () => {
    document.querySelectorAll('[data-filter]').forEach((item) => item.classList.toggle('active', item === button));
    document.querySelectorAll('[data-category]').forEach((card) => { card.hidden = button.dataset.filter !== 'all' && card.dataset.category !== button.dataset.filter; });
  }));

  const form = document.querySelector('#contact-form');
  form?.addEventListener('submit', (event) => {
    const invalid = [...form.elements].find((field) => field.willValidate && !field.validity.valid);
    if (invalid) {
      event.preventDefault();
      const status = form.querySelector('.form-status');
      if (status) status.textContent = 'Please complete the required fields and enter a valid email address.';
      invalid.setAttribute('aria-invalid', 'true');
      invalid.focus();
    }
  }, true);

  if (current === '/contact.html') {
    const interest = form?.elements.namedItem('interest');
    const params = new URLSearchParams(location.search);
    if (interest && !interest.value && params.get('service') === 'ai-receptionist') {
      interest.value = 'Inbound-only AI Receptionist';
      if (params.get('intent') === 'demo') form.querySelector('[data-enquiry-heading]').textContent = 'Request a live AI Receptionist demo';
    }
    if (form && params.get('service') === 'srlines-pbx') {
      if (interest && !interest.value) interest.value = 'SRLINES PBX';
      if (params.get('intent') === 'consultation') {
        const heading = form.querySelector('[data-enquiry-heading]');
        if (heading) heading.textContent = 'Book an AI calling consultation';
      }
    }
    form?.addEventListener('wcrm:form-success', () => {
      if (typeof window.oaiq === 'function') {
        window.oaiq('measure', 'lead_created', { type: 'customer_action' });
      }
    });
  }
})();

(() => {
  // Fixed event names only. No input values, phone numbers or query strings.
  function measure(name) {
    if (typeof window.oaiq === 'function') {
      window.oaiq('measure', 'custom', {type: 'custom'}, {custom_event_name: name});
    }
  }
  if (location.pathname === '/ai-receptionist-pakistan.html') measure('receptionist_view');
  if (location.pathname === '/ai-pbx-pricing-pakistan.html') measure('pricing_view');
  document.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (!link) return;
    if (link.protocol === 'tel:') measure('call_click');
    else if (link.search.includes('intent=demo')) measure('demo_request');
    else if (link.hash === '#demo' || link.hostname === 'youtu.be') measure('demo_open');
    else if (link.matches('[data-limit]')) measure('package_select');
    else if (link.search.includes('intent=consultation')) measure('consultation_click');
  });

  const section = document.querySelector('#estimate');
  if (!section) return;
  const form = section.querySelector('form');
  const output = section.querySelector('output');
  const plans = [...section.querySelectorAll('[data-limit]')];
  const custom = section.querySelector('[data-volume]');
  function clearEstimate() {
    output.textContent = '';
    for (const link of [...plans, custom]) link.hidden = true;
  }
  form.addEventListener('input', clearEstimate);
  form.addEventListener('submit', event => {
    event.preventDefault();
    clearEstimate();
    const {calls, duration, days, share} = form.elements;
    const minutes = Math.ceil(calls.valueAsNumber * Math.ceil(duration.valueAsNumber)
      * days.valueAsNumber * Math.round(share.valueAsNumber * 10) / 1000);
    const plan = plans.find(link => Number(link.dataset.limit) >= minutes);
    output.textContent = minutes
      ? `Estimated usage is ${minutes.toLocaleString('en-PK')} AI minutes. ${plan ? 'See recommended plan' : 'Above Scale.'}`
      : 'No AI minutes needed at this share.';
    if (minutes) (plan || custom).hidden = false;
    measure('inbound_estimate');
  });
  form.hidden = false;
})();
