(() => {
  const menu = document.querySelector('.languages');
  const trigger = menu.querySelector('summary');
  const panel = menu.querySelector('.language-panel');
  const search = panel.querySelector('input');
  const sheet = document.createElement('dialog');
  sheet.className = 'language-sheet';
  sheet.setAttribute('aria-label', panel.querySelector('strong').textContent);
  document.body.append(sheet);
  const mobile = matchMedia('(max-width: 680px)');

  function normalize(word) {
    return word.trim().toLocaleLowerCase(document.documentElement.lang)
      .normalize('NFKD').replace(/\p{M}/gu, '').replaceAll('ي', 'ی')
      .replaceAll('ك', 'ک').replaceAll('‌', ' ')
      .replace(/电报|телеграм(м)?/gu, 'telegram');
  }

  document.querySelectorAll('[data-filter]').forEach(root => {
    const input = root.querySelector('input');
    input.parentElement.hidden = false;
    const links = [...root.querySelectorAll('[data-match]')];
    const jumps = root.querySelector('.guide-jumps');
    const texts = links.map(a => normalize(a.textContent + ' ' + a.dataset.match));
    input.addEventListener('input', () => {
      const terms = normalize(input.value).split(/\s+/);
      if (jumps) jumps.hidden = input.value.trim().length > 0;
      links.forEach((a, i) => { a.hidden = !terms.every(term => texts[i].includes(term)); });
      root.querySelectorAll('[data-group]').forEach(group => {
        group.hidden = !group.querySelector('[data-match]:not([hidden])');
      });
      root.querySelector('[role=status]').hidden = links.some(a => !a.hidden);
    });
    input.addEventListener('keydown', event => {
      if (event.isComposing) return;
      const first = links.find(a => !a.hidden);
      if (event.key === 'ArrowDown' && first) {
        event.preventDefault();
        first.focus();
      }
      if (event.key === 'Enter' && first) {
        event.preventDefault();
        first.click();
      }
    });
  });
  const dismiss = panel.querySelector('.dismiss');
  dismiss.hidden = false;
  function closePicker() {
    if (sheet.open) sheet.close();
    menu.open = false;
    trigger.focus();
  }
  menu.addEventListener('toggle', () => {
    if (!menu.open) {
      search.value = '';
      search.dispatchEvent(new Event('input'));
      return;
    }
    panel.scrollTop = 0;
    if (mobile.matches && sheet.showModal) {
      sheet.append(panel);
      sheet.showModal();
    } else search.focus({preventScroll:true});
  });
  sheet.addEventListener('close', () => {
    menu.append(panel);
    menu.open = false;
    trigger.focus();
  });
  sheet.addEventListener('click', e => { if (e.target === sheet) closePicker(); });
  dismiss.addEventListener('click', closePicker);
  document.addEventListener('click', event => {
    if (!sheet.open && !menu.contains(event.target)) menu.open = false;
  });
  document.addEventListener('keydown', event => {
    if (menu.open && event.key === 'Escape') {
      event.preventDefault();
      closePicker();
    }
  });
  document.addEventListener('focusin', e => {
    if (menu.open && !sheet.open && !menu.contains(e.target)) menu.open = false;
  });
  mobile.addEventListener?.('change', () => { if (menu.open) closePicker(); });

  const directory = document.querySelector('.chapters details');
  if (directory) {
    const narrow = matchMedia('(max-width: 820px)');
    const adapt = () => {
      directory.open = !narrow.matches;
      const current = directory.querySelector('[aria-current="page"]');
      const sidebar = directory.parentElement;
      if (directory.open && current && current.offsetTop + current.offsetHeight > sidebar.clientHeight) {
        sidebar.scrollTop = current.offsetTop - sidebar.clientHeight / 2;
      }
    };
    adapt();
    narrow.addEventListener?.('change', adapt);
  }

  const switcher = document.querySelector('.switcher');
  if (switcher) {
    const buttons = [...switcher.querySelectorAll('button')];
    function select(active) {
      buttons.forEach(button => {
        button.setAttribute('aria-pressed', String(button === active));
        document.getElementById(button.getAttribute('aria-controls')).hidden = button !== active;
      });
    }
    buttons.forEach(button => button.addEventListener('click', () => select(button)));
    select(buttons[0]);
    switcher.hidden = false;
  }

  if (!window.HTMLDialogElement || !document.querySelector('.home-shot__frame')) return;
  const viewer = document.createElement('dialog');
  viewer.className = 'zoom';
  viewer.innerHTML = '<form method="dialog"><button autofocus>×</button></form><img alt="">';
  viewer.querySelector('button').setAttribute('aria-label', dismiss.getAttribute('aria-label'));
  const image = viewer.querySelector('img');
  document.body.append(viewer);
  viewer.onclick = event => { if (event.target === viewer) viewer.close(); };
  document.querySelectorAll('.home-shot__frame').forEach(link => {
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      image.alt = link.querySelector('img').alt;
      image.src = link.href;
      viewer.setAttribute('aria-label', image.alt);
      viewer.showModal();
    });
  });
})();
