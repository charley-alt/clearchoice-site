(function () {
  // Mobile menu
  var btn = document.querySelector('.nav-toggle');
  var links = document.getElementById('nav-links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) { links.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Enquiry form (FormSubmit AJAX; first submission sends a one-time activation email to the inbox)
  var form = document.getElementById('enquiry');
  if (!form) return;
  var status = form.querySelector('.form-status');
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.className = 'form-status';
    if (!form.checkValidity()) {
      var bad = form.querySelector(':invalid');
      status.textContent = 'Please complete the required fields.';
      status.classList.add('err');
      if (bad) bad.focus();
      return;
    }
    var submit = form.querySelector('button[type=submit]');
    submit.disabled = true;
    status.textContent = 'Sending…';
    fetch(form.action.replace('formsubmit.co/', 'formsubmit.co/ajax/'), {
      method: 'POST',
      headers: { 'Accept': 'application/json' },
      body: new FormData(form)
    }).then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (res) {
        if (!res.ok || String(res.d.success) === 'false') throw new Error(res.d.message || 'error');
        form.reset();
        status.textContent = 'Thank you. We’ll be in touch shortly.';
        status.classList.add('ok');
      })
      .catch(function () {
        status.textContent = 'Sorry, something went wrong. Please email info@clearchoiceutilities.co.uk or call 0116 283 5032.';
        status.classList.add('err');
      })
      .finally(function () { submit.disabled = false; });
  });
})();
