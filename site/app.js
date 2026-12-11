(function () {
  'use strict';

  var REPO_URL = 'https://github.com/AlgizPure/business-skills-index';
  var TIERS = ['S', 'A', 'B', 'C', 'D'];
  var AGENT_NAMES = { 'claude-code': 'Claude Code', 'claude-ai': 'Claude.ai', codex: 'Codex', antigravity: 'Antigravity', kimi: 'Kimi', gemini: 'Gemini CLI', cursor: 'Cursor', qwen: 'Qwen Code' };
  var AGENT_LEVELS = { tested: 'проверено', declared: 'заявлено', 'by-standard': 'по стандарту', no: 'нет', unknown: 'неизвестно' };
  var OUTCOMES = { worked: 'сработал', partial: 'частично', failed: 'не сработал', 'not-run': 'не запустился' };
  var SENT = { positive: 'позитивно', mixed: 'смешанно', negative: 'негативно', neutral: 'нейтрально' };
  var SRC_TYPES = { catalog: 'каталог', blog: 'блог', hn: 'HN', issue: 'issue', reddit: 'Reddit', video: 'видео', docs: 'доки', x: 'X', forum: 'форум' };
  var DEFAULTS = { g: '', cat: '', q: '', st: '', tier: '', fb: '', norisk: '', lic: '', sort: 'score', open: '' };

  var D = null;          // data
  var S = Object.assign({}, DEFAULTS);
  var byId = {};
  var $ = function (id) { return document.getElementById(id); };

  // ---------- utils ----------
  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function fmtInt(n) { return (n || 0).toLocaleString('ru-RU'); }
  function fmtStars(n) {
    n = n || 0;
    if (n >= 10000) return (n / 1000).toFixed(0) + 'k';
    if (n >= 1000) return (n / 1000).toFixed(1).replace('.', ',') + 'k';
    return String(n);
  }
  function fmtScore(n) { return n == null ? '—' : Number(n).toFixed(1).replace('.', ','); }
  var MONTHS = ['янв', 'фев', 'мар', 'апр', 'мая', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек'];
  function fmtDate(s, long) {
    if (!s) return '—';
    var m = String(s).match(/^(\d{4})-(\d{2})-(\d{2})/);
    if (!m) return esc(s);
    if (long) return +m[3] + ' ' + MONTHS[+m[2] - 1] + ' ' + m[1];
    return m[3] + '.' + m[2] + '.' + m[1].slice(2);
  }
  function licKnown(l) { return !!l && !/^(none|noassertion|нет|other)$/i.test(String(l)); }
  function catTitle(id) { return (D.categories[id] && D.categories[id].title) || id || '—'; }
  function itemCats(it) { return [it.category].concat(it.also || []).filter(Boolean); }
  function riskShort(f) { var i = String(f).indexOf(':'); return i > 0 ? f.slice(0, i) : 'риск'; }
  function riskRest(f) { var i = String(f).indexOf(':'); return i > 0 ? f.slice(i + 1).trim() : f; }

  // ---------- hash state ----------
  function readHash() {
    var p = new URLSearchParams(location.hash.replace(/^#/, ''));
    var s = Object.assign({}, DEFAULTS);
    Object.keys(DEFAULTS).forEach(function (k) { if (p.has(k)) s[k] = p.get(k) || ''; });
    if (['score', 'stars', 'fresh', 'curator', 'field'].indexOf(s.sort) < 0) s.sort = 'score';
    return s;
  }
  function hashOf(s) {
    var p = new URLSearchParams();
    Object.keys(DEFAULTS).forEach(function (k) { if (s[k] && s[k] !== DEFAULTS[k]) p.set(k, s[k]); });
    var h = p.toString();
    return h ? '#' + h : '';
  }
  // Only location.hash / location.replace — no History API.
  function setState(patch, replace) {
    var next = Object.assign({}, S, patch);
    var h = hashOf(next);
    if (h === (location.hash || '')) { S = next; render(); return; }
    if (replace) {
      location.replace(location.href.split('#')[0] + (h || '#'));
    } else {
      location.hash = h || '#';
    }
  }

  // ---------- filtering ----------
  function haystack(it) {
    if (!it._hay) {
      it._hay = [it.repo, it.purpose_ru, (it.use_cases_ru || []).join(' '), (it.key_skills || []).join(' '), catTitle(it.category)]
        .join(' ').toLowerCase();
    }
    return it._hay;
  }
  function baseFilter(it, ignoreCat) {
    if (S.g) {
      var inGroup = itemCats(it).some(function (c) { return D.categories[c] && D.categories[c].group === S.g; });
      if (!inGroup) return false;
    }
    if (!ignoreCat && S.cat && itemCats(it).indexOf(S.cat) < 0) return false;
    if (S.st && it.status !== S.st) return false;
    if (S.tier) { if (S.tier.split(',').indexOf(it.tier) < 0) return false; }
    if (S.fb && !(it.feedback_n > 0)) return false;
    if (S.norisk && (it.risk_flags || []).length) return false;
    if (S.lic && !licKnown(it.license)) return false;
    if (S.q) {
      var h = haystack(it);
      var words = S.q.toLowerCase().split(/\s+/).filter(Boolean);
      for (var i = 0; i < words.length; i++) if (h.indexOf(words[i]) < 0) return false;
    }
    return true;
  }
  var SORTERS = {
    score: function (a, b) { return (b.score || 0) - (a.score || 0); },
    stars: function (a, b) { return (b.stars || 0) - (a.stars || 0); },
    fresh: function (a, b) { return String(b.pushed_at || '').localeCompare(String(a.pushed_at || '')); },
    curator: function (a, b) { return (b.curator || 0) - (a.curator || 0); },
    field: function (a, b) { return (b.feedback_n > 0) - (a.feedback_n > 0) || (b.field || 0) - (a.field || 0); }
  };
  function sorted(list) {
    var f = SORTERS[S.sort] || SORTERS.score;
    return list.slice().sort(function (a, b) { return f(a, b) || (b.score || 0) - (a.score || 0) || (a.rank || 0) - (b.rank || 0); });
  }

  // ---------- rendering ----------
  function renderGroups() {
    var counts = {};
    D.items.forEach(function (it) {
      var gs = {};
      itemCats(it).forEach(function (c) { if (D.categories[c]) gs[D.categories[c].group] = 1; });
      Object.keys(gs).forEach(function (g) { counts[g] = (counts[g] || 0) + 1; });
    });
    var html = '<button class="tab" role="tab" data-g="" aria-selected="' + (!S.g) + '">Все<span class="n">' + D.items.length + '</span></button>';
    Object.keys(D.groups).forEach(function (g) {
      html += '<button class="tab" role="tab" data-g="' + esc(g) + '" aria-selected="' + (S.g === g) + '">' + esc(D.groups[g]) + '<span class="n">' + (counts[g] || 0) + '</span></button>';
    });
    $('groups').innerHTML = html;
  }
  function renderChips() {
    var cats = Object.keys(D.categories).filter(function (c) { return !S.g || D.categories[c].group === S.g; });
    var counts = {};
    D.items.forEach(function (it) {
      if (!baseFilter(it, true)) return;
      itemCats(it).forEach(function (c) { counts[c] = (counts[c] || 0) + 1; });
    });
    $('chips').innerHTML = cats.map(function (c) {
      var n = counts[c] || 0;
      return '<button type="button" class="chip" data-cat="' + esc(c) + '" aria-pressed="' + (S.cat === c) + '">' + esc(D.categories[c].title) + '<span class="n">' + n + '</span></button>';
    }).join('');
  }
  function rowHTML(it, i) {
    var parts = String(it.repo).split('/');
    var flags = it.risk_flags || [];
    var fbn = it.feedback_n || 0;
    var meta = '<span class="tag tag--cat">' + esc(catTitle(it.category)) + '</span>';
    (it.also || []).slice(0, 2).forEach(function (c) { meta += '<span class="tag tag--also">+ ' + esc(catTitle(c)) + '</span>'; });
    if (it.status && it.status !== 'candidate') meta += '<span class="tag tag--st-' + esc(it.status) + '">' + esc(D.statuses[it.status] || it.status) + '</span>';
    if (!licKnown(it.license)) meta += '<span class="tag tag--risk">лицензия ?</span>';
    flags.forEach(function (f) { meta += '<span class="tag tag--risk" title="' + esc(f) + '">' + esc(riskShort(f)) + '</span>'; });
    var place = it.rank || i + 1;
    return '<li class="row"><button type="button" class="row__btn" data-id="' + esc(it.id) + '" aria-label="' + esc(it.repo + ', тир ' + it.tier + ', балл ' + fmtScore(it.score)) + '">' +
      '<span class="rank num">' + place + '</span>' +
      '<span class="tiercell"><span class="tier tier--' + esc(it.tier) + '" title="Тир ' + esc(it.tier) + '">' + esc(it.tier) + '</span></span>' +
      '<span class="score">' + fmtScore(it.score) + '<small>кур. ' + esc(it.curator != null ? it.curator : '—') + '</small></span>' +
      '<span class="main-cell"><span class="repo"><span class="owner">' + esc(parts[0]) + '/</span><wbr>' + esc(parts.slice(1).join('/')) + '</span>' +
      '<span class="purpose">' + esc(it.purpose_ru || 'Описание пока не заполнено.') + '</span>' +
      '<span class="meta">' + meta + '</span></span>' +
      '<span class="cell-num">' + fmtStars(it.stars) + '</span>' +
      '<span class="cell-num">' + fmtDate(it.pushed_at) + '</span>' +
      '<span class="cell-num">' + (fbn ? fbn : '<span class="zero">0</span>') + '</span>' +
      '<span class="mnums"><span>★ ' + fmtStars(it.stars) + '</span><span>push ' + fmtDate(it.pushed_at) + '</span><span>отзывов ' + fbn + '</span></span>' +
      '</button></li>';
  }
  function hasFilters() {
    return !!(S.g || S.cat || S.q || S.st || S.tier || S.fb || S.norisk || S.lic);
  }
  function renderList() {
    var list = sorted(D.items.filter(function (it) { return baseFilter(it, false); }));
    var rows = $('rows');
    if (!list.length) {
      rows.innerHTML = '<li class="empty"><h3>Ничего не нашлось</h3><p>Под эти условия нет ни одной позиции. Ослабьте фильтры или измените запрос.</p><button type="button" class="btn" data-reset>Сбросить фильтры</button></li>';
    } else {
      rows.innerHTML = list.map(rowHTML).join('');
    }
    var fbTotal = list.reduce(function (s, it) { return s + (it.feedback_n || 0); }, 0);
    var applied = [];
    if (S.g) applied.push(D.groups[S.g]);
    if (S.cat) applied.push(catTitle(S.cat));
    if (S.st) applied.push(D.statuses[S.st] || S.st);
    if (S.tier) applied.push('тир ' + S.tier.split(',').join(', '));
    if (S.fb) applied.push('с отзывами');
    if (S.norisk) applied.push('без рисков');
    if (S.lic) applied.push('лицензия известна');
    if (S.q) applied.push('«' + S.q + '»');
    $('summary').innerHTML = 'Показано <b>' + list.length + '</b> из ' + D.items.length + ', отзывов в выборке: ' + fbTotal +
      (applied.length ? ' · ' + esc(applied.join(' · ')) : '');
    $('reset').hidden = !hasFilters();
  }
  function syncControls() {
    var q = $('q'); if (document.activeElement !== q && q.value !== S.q) q.value = S.q;
    $('f-status').value = S.st;
    $('f-sort').value = S.sort;
    $('f-fb').checked = !!S.fb; $('f-norisk').checked = !!S.norisk; $('f-lic').checked = !!S.lic;
    var sel = S.tier ? S.tier.split(',') : [];
    Array.prototype.forEach.call(document.querySelectorAll('.tierbtn'), function (b) {
      b.setAttribute('aria-pressed', String(sel.indexOf(b.dataset.tier) >= 0));
    });
  }
  function render() {
    if (!D) return;
    renderGroups(); renderChips(); syncControls(); renderList(); renderDrawer();
  }

  // ---------- drawer ----------
  var lastFocus = null;
  function sec(title, body, extra) {
    return '<section class="sec"><h3>' + title + (extra || '') + '</h3>' + body + '</section>';
  }
  function listOrEmpty(arr, empty) {
    if (!arr || !arr.length) return '<p class="nodata">' + (empty || 'Нет данных.') + '</p>';
    return '<ul class="bul">' + arr.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>';
  }
  function drawerHTML(it) {
    var gh = 'https://github.com/' + it.repo;
    var card = REPO_URL + '/blob/main/cards/' + encodeURIComponent(it.id) + '.md';
    var h = '';
    h += '<header class="d-head"><span class="tier tier--' + esc(it.tier) + '" aria-label="Тир ' + esc(it.tier) + '">' + esc(it.tier) + '</span>' +
      '<div><h2 class="d-title" id="d-title"><a href="' + esc(gh) + '" rel="noopener" target="_blank">' + esc(it.repo) + '</a></h2>' +
      '<p class="d-sub">№ ' + esc(it.rank) + ' · ' + esc(catTitle(it.category)) + ' · ' + esc(D.statuses[it.status] || it.status || '—') +
      (it.format ? ' · ' + esc(it.format) : '') + (it.language ? ' · ' + esc(it.language) : '') + '</p></div>' +
      '<button type="button" class="iconbtn" data-close aria-label="Закрыть"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path stroke="currentColor" stroke-width="2" d="M6 6l12 12M18 6 6 18"/></svg></button></header>';
    h += '<div class="d-body">';
    var fb = it.feedback_n || 0;
    h += '<dl class="kpis">' +
      '<div><dt>Балл</dt><dd>' + fmtScore(it.score) + '<small> /100</small></dd></div>' +
      '<div><dt>Куратор</dt><dd>' + esc(it.curator != null ? it.curator : '—') + '<small> /10</small></dd></div>' +
      '<div><dt>Практика' + (fb ? ' · ' + fb + ' отз.' : ' · нет отзывов') + '</dt><dd>' + (fb && it.field != null ? fmtScore(it.field) : '—') + '<small> /10</small></dd></div>' +
      '<div><dt>Звёзды</dt><dd>' + fmtInt(it.stars) + '</dd></div></dl>';

    h += sec('Назначение', '<p>' + esc(it.purpose_ru || 'Не заполнено.') + '</p>' +
      ((it.also || []).length ? '<p class="muted">Также в категориях: ' + esc(it.also.map(catTitle).join(', ')) + '</p>' : ''));
    h += sec('Сценарии', listOrEmpty(it.use_cases_ru, 'Сценарии пока не описаны.'));
    if ((it.key_skills || []).length) {
      h += sec('Ключевые скилы' + (it.skills_count ? ' <span class="muted">· всего ' + esc(it.skills_count) + '</span>' : ''),
        '<div class="skills">' + it.key_skills.map(function (k) { return '<code>' + esc(k) + '</code>'; }).join('') + '</div>');
    }
    if (it.install) {
      h += sec('Установка', '<div class="code"><button type="button" class="copy" data-copy="' + esc(it.install) + '">Копировать</button><pre><code>' + esc(it.install) + '</code></pre></div>');
    }
    var ag = it.agents || {};
    var agKeys = Object.keys(ag);
    var ok = it.agents_ok || [];
    ok.forEach(function (a) { if (agKeys.indexOf(a) < 0) agKeys.push(a); });
    h += sec('Совместимость с агентами', agKeys.length ? '<div class="agents">' + agKeys.map(function (a) {
      var lv = ok.indexOf(a) >= 0 ? 'tested' : (ag[a] || 'unknown');
      return '<div class="agent"><b>' + esc(AGENT_NAMES[a] || a) + '</b><span class="lv lv--' + esc(lv === 'by-standard' ? 'std' : lv) + '">' + esc(AGENT_LEVELS[lv] || lv) + '</span></div>';
    }).join('') + '</div><p class="muted" style="margin-top:8px;font-size:var(--text-xs)">«Проверено» — есть успешный отзыв сессии; «по стандарту» — формат SKILL.md, явной поддержки нет.</p>' : '<p class="nodata">Нет данных.</p>');

    var risks = '';
    risks += '<p><b>Лицензия:</b> ' + esc(it.license || 'не указана') + (licKnown(it.license) ? '' : ' <span class="risk">(штраф 4)</span>') + '</p>';
    if ((it.deps || []).length) risks += '<p><b>Зависимости:</b></p>' + listOrEmpty(it.deps);
    if ((it.risk_flags || []).length) {
      risks += '<p><b>Флаги риска:</b></p><ul class="bul">' + it.risk_flags.map(function (f) {
        return '<li><span class="risk">' + esc(riskShort(f)) + ':</span> ' + esc(riskRest(f)) + '</li>';
      }).join('') + '</ul>';
    } else risks += '<p class="muted">Флагов риска нет.</p>';
    if (it.security_ru) risks += '<p><b>Безопасность:</b> ' + esc(it.security_ru) + '</p>';
    h += sec('Зависимости и риски', risks);

    h += sec('Вердикт куратора' + (it.reviewed_at ? ' <span class="muted">· ' + fmtDate(it.reviewed_at, true) + '</span>' : ''),
      it.verdict_ru ? '<p class="verdict">' + esc(it.verdict_ru) + '</p>' : '<p class="nodata">Вердикт пока не написан.</p>');

    var rv = it.reviews || {};
    if (rv.summary_ru || (rv.sources || []).length) {
      var body = rv.summary_ru ? '<p>' + esc(rv.summary_ru) + '</p>' : '';
      if ((rv.pros_ru || []).length || (rv.cons_ru || []).length) {
        body += '<div class="pc"><div><h4>Плюсы</h4>' + listOrEmpty(rv.pros_ru, '—') + '</div><div><h4>Минусы</h4>' + listOrEmpty(rv.cons_ru, '—') + '</div></div>';
      }
      if ((rv.sources || []).length) {
        body += '<ul class="srcs">' + rv.sources.map(function (s) {
          return '<li><span class="ty">' + esc(SRC_TYPES[s.type] || s.type || 'ссылка') + '</span><span><a href="' + esc(s.url) + '" rel="noopener" target="_blank">' + esc(s.title || s.url) + '</a>' + (s.date ? ' <span class="muted">' + fmtDate(s.date) + '</span>' : '') + '</span></li>';
        }).join('') + '</ul>';
      }
      h += sec('Внешние отзывы', body, rv.sentiment ? '<span class="sent sent--' + esc(rv.sentiment) + '">' + esc(SENT[rv.sentiment] || rv.sentiment) + '</span>' : '');
    } else {
      h += sec('Внешние отзывы', '<p class="nodata">Внешние отзывы ещё не собраны.</p>');
    }

    var fbl = it.feedback || [];
    if (fbl.length) {
      h += sec('Отзывы сессий <span class="muted">· ' + fbl.length + ' (сработал ' + (it.worked || 0) + ', частично ' + (it.partial || 0) + ', нет ' + (it.failed || 0) + ')</span>',
        '<div class="tbl-wrap"><table><thead><tr><th>Дата</th><th>Агент</th><th>Проект</th><th>Задача</th><th>Итог</th><th>Оценка</th></tr></thead><tbody>' +
        fbl.map(function (f) {
          var task = esc(f.task) + (f.sub_skill ? ' <span class="muted">(' + esc(f.sub_skill) + ')</span>' : '');
          if (f.path) task = '<a href="' + esc(REPO_URL + '/blob/main/' + f.path) + '" rel="noopener" target="_blank">' + task + '</a>';
          return '<tr><td class="nowrap mono">' + fmtDate(f.date) + '</td><td class="nowrap">' + esc(AGENT_NAMES[f.agent] || f.agent) + (f.model ? '<br><span class="muted">' + esc(f.model) + '</span>' : '') + '</td><td>' + esc((D.projects && D.projects[f.project]) || f.project || '—') + '</td><td>' + task + '</td><td><span class="oc oc--' + esc(f.outcome) + '">' + esc(OUTCOMES[f.outcome] || f.outcome) + '</span></td><td class="mono nowrap">' + esc(f.score) + '/5</td></tr>';
        }).join('') + '</tbody></table></div>');
    } else {
      h += sec('Отзывы сессий', '<p class="nodata">Отзывов сессий пока нет. Практика приравнена к оценке куратора.</p>');
    }

    var hist = it.history || [];
    h += sec('История решений', hist.length ? '<ol class="hist">' + hist.map(function (x) {
      var m = String(x).match(/^(\d{4}-\d{2}-\d{2}):?\s*(.*)$/);
      return '<li>' + (m ? '<time datetime="' + m[1] + '">' + fmtDate(m[1], true) + '</time>' + esc(m[2]) : esc(x)) + '</li>';
    }).join('') + '</ol>' : '<p class="nodata">История пуста.</p>');

    var misc = [];
    if (it.release) misc.push('Последний релиз: <span class="mono">' + esc(it.release) + '</span>');
    misc.push('Последний push: ' + fmtDate(it.pushed_at, true));
    if ((it.used_in || []).length) misc.push('Используется в: ' + esc(it.used_in.map(function (p) { return (D.projects && D.projects[p]) || p; }).join(', ')));
    h += '<p class="muted">' + misc.join(' · ') + '</p>';

    h += '<div class="d-links"><a class="btn" href="' + esc(gh) + '" rel="noopener" target="_blank">Репозиторий на GitHub</a>' +
      '<a class="btn btn--ghost" href="' + esc(card) + '" rel="noopener" target="_blank">Карточка в индексе</a></div>';
    h += '</div>';
    return h;
  }
  function renderDrawer() {
    var dlg = $('drawer');
    var it = S.open && byId[S.open];
    if (it) {
      if (dlg.dataset.id !== it.id) {
        $('drawer-body').innerHTML = drawerHTML(it);
        $('drawer-body').scrollTop = 0;
        dlg.dataset.id = it.id;
      }
      if (!dlg.open) {
        lastFocus = document.activeElement;
        dlg.showModal();
        document.body.classList.add('locked');
        var c = dlg.querySelector('[data-close]'); if (c) c.focus();
      }
    } else if (dlg.open) {
      dlg.close();
    }
  }

  // ---------- events ----------
  function copyText(text, btn) {
    function ok() { btn.textContent = 'Скопировано'; btn.classList.add('done'); setTimeout(function () { btn.textContent = 'Копировать'; btn.classList.remove('done'); }, 1600); }
    function fallback() {
      var ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      (btn.closest('dialog') || document.body).appendChild(ta); ta.select();
      try { document.execCommand('copy'); ok(); } catch (e) { btn.textContent = 'Не удалось'; }
      ta.remove();
    }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fallback); else fallback();
  }

  function bind() {
    $('groups').addEventListener('click', function (e) {
      var b = e.target.closest('[data-g]'); if (!b) return;
      var g = b.dataset.g;
      var patch = { g: g };
      if (S.cat && g && D.categories[S.cat] && D.categories[S.cat].group !== g) patch.cat = '';
      setState(patch);
    });
    $('groups').addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      var tabs = Array.prototype.slice.call(this.querySelectorAll('.tab'));
      var i = tabs.indexOf(document.activeElement); if (i < 0) return;
      var n = tabs[(i + (e.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
      n.focus(); n.click();
    });
    $('chips').addEventListener('click', function (e) {
      var b = e.target.closest('[data-cat]'); if (!b) return;
      setState({ cat: S.cat === b.dataset.cat ? '' : b.dataset.cat });
    });
    var t;
    $('q').addEventListener('input', function () {
      var v = this.value; clearTimeout(t);
      t = setTimeout(function () { setState({ q: v.trim() }, true); }, 160);
    });
    $('f-status').addEventListener('change', function () { setState({ st: this.value }); });
    $('f-sort').addEventListener('change', function () { setState({ sort: this.value }); });
    $('f-fb').addEventListener('change', function () { setState({ fb: this.checked ? '1' : '' }); });
    $('f-norisk').addEventListener('change', function () { setState({ norisk: this.checked ? '1' : '' }); });
    $('f-lic').addEventListener('change', function () { setState({ lic: this.checked ? '1' : '' }); });
    $('f-tiers').addEventListener('click', function (e) {
      var b = e.target.closest('[data-tier]'); if (!b) return;
      var sel = S.tier ? S.tier.split(',') : [];
      var i = sel.indexOf(b.dataset.tier);
      if (i >= 0) sel.splice(i, 1); else sel.push(b.dataset.tier);
      sel.sort(function (a, b2) { return TIERS.indexOf(a) - TIERS.indexOf(b2); });
      setState({ tier: sel.join(',') });
    });
    function reset() { $('q').value = ''; setState({ g: '', cat: '', q: '', st: '', tier: '', fb: '', norisk: '', lic: '' }); }
    $('reset').addEventListener('click', reset);
    $('rows').addEventListener('click', function (e) {
      if (e.target.closest('[data-reset]')) { reset(); return; }
      var b = e.target.closest('[data-id]'); if (!b) return;
      setState({ open: b.dataset.id });
    });
    var dlg = $('drawer');
    dlg.addEventListener('click', function (e) {
      if (e.target === dlg || e.target.closest('[data-close]')) { e.preventDefault(); setState({ open: '' }); return; }
      var c = e.target.closest('[data-copy]');
      if (c) copyText(c.dataset.copy, c);
    });
    dlg.addEventListener('cancel', function (e) { e.preventDefault(); setState({ open: '' }); });
    dlg.addEventListener('close', function () {
      document.body.classList.remove('locked');
      dlg.dataset.id = '';
      if (S.open) setState({ open: '' }, true);
      if (lastFocus && document.contains(lastFocus)) lastFocus.focus();
    });
    document.querySelectorAll('[data-copy-target]').forEach(function (b) {
      b.addEventListener('click', function () { copyText($(b.dataset.copyTarget).textContent, b); });
    });
    $('theme').addEventListener('click', function () {
      var r = document.documentElement;
      var next = r.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      r.setAttribute('data-theme', next);
      try { localStorage.setItem('bsi-theme', next); } catch (e) {}
      this.setAttribute('aria-label', next === 'dark' ? 'Включить светлую тему' : 'Включить тёмную тему');
    });
    window.addEventListener('hashchange', function () { S = readHash(); render(); });
  }

  function init(data) {
    D = data;
    D.groups = D.groups || {}; D.categories = D.categories || {}; D.statuses = D.statuses || {}; D.projects = D.projects || {};
    D.items = (D.items || []).filter(function (it) { return it && it.repo; });
    D.items.forEach(function (it) { if (!it.id) it.id = it.repo.replace('/', '__'); byId[it.id] = it; });
    $('st-items').textContent = fmtInt(D.items.length);
    $('st-fb').textContent = fmtInt(D.items.reduce(function (s, it) { return s + (it.feedback_n || 0); }, 0));
    $('st-date').textContent = fmtDate(D.generated, true);
    $('st-date').parentNode.title = 'Дата сборки рейтинга';
    var st = $('f-status');
    Object.keys(D.statuses).forEach(function (k) {
      var o = document.createElement('option'); o.value = k; o.textContent = D.statuses[k]; st.appendChild(o);
    });
    $('f-tiers').innerHTML = TIERS.map(function (t) {
      return '<button type="button" class="tierbtn" data-tier="' + t + '" aria-pressed="false" aria-label="Тир ' + t + '">' + t + '</button>';
    }).join('');
    S = readHash();
    render();
  }

  document.addEventListener('DOMContentLoaded', function () {
    var isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    $('theme').setAttribute('aria-label', isDark ? 'Включить светлую тему' : 'Включить тёмную тему');
    bind();
    fetch('site.json', { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
      .then(init)
      .catch(function (err) {
        $('rows').innerHTML = '<li class="empty"><h3>Данные не загрузились</h3><p>Не удалось получить site.json (' + esc(err.message) + '). Обновите страницу или откройте рейтинг в репозитории.</p><a class="btn" href="' + REPO_URL + '/blob/main/RATING.md">RATING.md на GitHub</a></li>';
        $('summary').textContent = '';
      });
  });
})();
