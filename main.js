{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // Miniatures YouTube introuvables : on garde l'écran avec le titre
  $$('.ecran img').forEach(img => { if (img.complete && img.naturalWidth === 0) img.remove(); });

  // Bandes en boucle (vidéos, retours) : on double la série pour une boucle sans coupure
  $$('.fil-groupe, .retours-groupe').forEach(groupe => {
    const copie = groupe.cloneNode(true);
    copie.setAttribute('aria-hidden', 'true');
    $$('button, a', copie).forEach(el => el.setAttribute('tabindex', '-1'));
    groupe.after(copie);
  });

  // Lecteur vidéo
  const dlg = $('#lecteur');
  const cadre = $('.cadre', dlg);
  const ouvrir = (id, format, titre) => {
    cadre.className = 'cadre' + (format === 'v' ? ' v' : '');
    cadre.textContent = '';
    const f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0&playsinline=1';
    f.title = titre;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    cadre.append(f);
    $('.lecteur-titre', dlg).textContent = titre;
    $('.lecteur-lien', dlg).href = 'https://www.youtube.com/watch?v=' + encodeURIComponent(id);
    if (dlg.showModal) dlg.showModal(); else window.open($('.lecteur-lien', dlg).href);
  };
  const fermer = () => { cadre.textContent = ''; if (dlg.open) dlg.close(); };
  document.addEventListener('click', ev => {
    const el = ev.target.closest('[data-yt]');
    if (!el) return;
    ev.preventDefault();
    ouvrir(el.dataset.yt, el.dataset.format, el.dataset.titre || 'Vidéo');
  });
  $('.fermer', dlg).addEventListener('click', fermer);
  dlg.addEventListener('click', ev => { if (ev.target === dlg) fermer(); });
  dlg.addEventListener('close', () => { cadre.textContent = ''; });

  // Filtres des projets
  const boutons = $$('.filtres button');
  const cartes = $$('.carte');
  const vide = $('.vide');
  const filtrer = f => {
    boutons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.f === f)));
    let n = 0;
    cartes.forEach(c => {
      const ok = f === 'tout' || c.dataset.cat.split(' ').includes(f);
      c.hidden = !ok;
      if (ok) n++;
    });
    vide.hidden = n > 0;
  };
  boutons.forEach(b => b.addEventListener('click', () => filtrer(b.dataset.f)));
  $$('[data-filtre]').forEach(a => a.addEventListener('click', () => filtrer(a.dataset.filtre)));

  // Retours : avancent d'une fiche toutes les 6 secondes, en boucle
  const piste = $('.retours-piste');
  const nAvis = $$('.retours-groupe:first-child .avis').length;
  if (piste && nAvis && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    let k = 0;
    const pas = () => { const a = $('.avis', piste); return a.offsetWidth + 36; };
    setInterval(() => {
      k++;
      piste.style.transition = '';
      piste.style.transform = 'translateX(' + (-k * pas()) + 'px)';
    }, 6000);
    piste.addEventListener('transitionend', () => {
      if (k >= nAvis) {
        k = 0;
        piste.style.transition = 'none';
        piste.style.transform = 'translateX(0)';
      }
    });
  }
}
