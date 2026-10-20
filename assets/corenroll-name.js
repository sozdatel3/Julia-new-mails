(function () {
  var name = (new URLSearchParams(window.location.search).get('fname') || '')
    .replace(/[\u0000-\u001f\u007f]/g, '').trim().slice(0, 80);
  if (!name || /[{}<>*|]/.test(name)) return;
  var greeting = document.querySelector('[data-greeting]');
  if (greeting) {
    greeting.textContent = document.documentElement.lang === 'ru'
      ? 'Здравствуйте, ' + name + '!' : 'Dear ' + name + ',';
  }
  var link = document.querySelector('[data-language-link]');
  if (link) {
    var url = new URL(link.href);
    url.searchParams.set('fname', name);
    link.href = url.toString();
  }
})();
