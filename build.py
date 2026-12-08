# Génère index.html à partir des données ci-dessous.
# Pour ajouter une vidéo, un projet ou un retour : modifier les listes, puis lancer « python3 build.py ».
from html import escape as e

VIDEOS_HAUT = [  # les 4 téléphones autour de la photo : (id YouTube, titre court)
    ("T0yLzOQ--T8", "UGC Sklum"),
    ("p0eXDOVgCAA", "Coulisses JAM"),
    ("zyg8Z_mH0J8", "Snack content"),
    ("pH4acx7zkzI", "UGC Sklum 2"),
]
# position de chaque téléphone dans la grappe : left, top (en %), rotation, z-index, décalage d'animation
POS_HAUT = [("0%", "5%", -12, 1, -0.4), ("13%", "44%", -4, 2, -2.2), ("73%", "2%", 11, 1, -1.3), ("61%", "46%", 5, 2, -3.4)]

VIDEOS_FIL = [  # (id YouTube, catégorie, titre, format v = vertical / h = horizontal)
    ("T0yLzOQ--T8", "UGC · concept", "Sklum, déco #1", "v"),
    ("pH4acx7zkzI", "UGC · concept", "Sklum, déco #2", "v"),
    ("ZK8Y6E3K9Ak", "UGC · concept", "Sklum, déco #3", "v"),
    ("wLXDlIMt-6A", "Montage · JAM", "Charte graphique", "v"),
    ("p0eXDOVgCAA", "Montage · JAM", "Coulisses de la charte", "v"),
    ("zyg8Z_mH0J8", "Montage · JAM", "Snack content", "v"),
    ("iULR0Mjaii0", "Montage · PlayPlay", "Promo du Content Summit", "h"),
    ("-rcFnsbEffw", "Montage · PlayPlay", "Post-event Content Summit", "h"),
]

PROJETS = [  # (catégories, étiquette, titre, texte, vidéo liée (id, format, titre) ou lien externe ou None)
    ("social", "Social media · omomi (B2C)", "Lancer les réseaux d'une marque de carafes filtrantes, from scratch",
     "Stratégie, ligne éditoriale, calendrier et création des posts, puis newsletter pour convertir et fidéliser.", None),
    ("social", "Social media · PlayPlay (B2B SaaS)", "+20 000 abonnés LinkedIn en 3 ans",
     "Une ligne éditoriale recentrée sur la valeur ajoutée, et des programmes d'employee & leader advocacy.", None),
    ("content video", "Événement · PlayPlay", "Le Content Summit, piloté de bout en bout",
     "La conférence en ligne annuelle de la marque : 15+ speakers experts et plus de 4 000 participants par an.", ("iULR0Mjaii0", "h", "Promo du Content Summit")),
    ("content", "Emailing · PlayPlay", "Refonte des séquences sales et Customer Success",
     "Et des séquences événementielles complètes : acquisition, promotion, puis nurturing après l'événement.", None),
    ("content", "Content marketing · PlayPlay", "Guide « 9 tendances vidéo pour 2024 »",
     "Les 9 tendances vidéo à suivre pour transformer sa communication, réunies dans un guide.", "https://acoustic-work-308.notion.site/9-tendances-vid-o-pour-transformer-votre-communication-en-2024-1-96cfae5ae9a8423eb24e4b3b61d60666"),
    ("video", "Branding & vidéo · JAM Dance Studio", "Donner une identité à un studio de danse",
     "Identité visuelle, site et vidéos Instagram et TikTok pour construire l'expérience client du projet.", ("p0eXDOVgCAA", "v", "Coulisses de la charte graphique")),
]

RETOURS = [  # (langue, texte, nom, rôle, prénom pour le bouton)
    ("fr", "Léa m’a accompagnée sur le lancement de mes réseaux sociaux. Elle est partie de zéro : stratégie, ligne éditoriale, calendrier, création des posts. Elle a aussi mis en place des newsletters et séquences de nurturing pour convertir et fidéliser nos clients. Elle comprend vite une marque, propose des idées concrètes et tient les délais.",
     "Caroline Romero Cortell", "Fondatrice · cliente freelance", "Caroline"),
    ("fr", "Léa est une créative de l'âme. Elle a l'art et la manière de transformer une idée en vidéo, en deux temps trois mouvements (c'est ce qu'on voit de l'extérieur, car en vérité, il y a beaucoup de travail de réflexion et d'exécution). Sa proactivité et son état d'esprit positif sont de vrais atouts dans une équipe. Un vrai plaisir de travailler ensemble !",
     "Hanna Savarin", "Marketing Director chez Onepilot", "Hanna"),
    ("en", "Lea is a dynamic and smart marketer. She has a talent for content creation, namely for strategy, copywriting and public speaking. I worked with her on several large-scale marketing operations as part of a partnership between our 2 companies, and it was always a pleasure. Plus she totally masters employee advocacy.",
     "Deborah Orzech", "Head of Community chez HomeExchange", "Deborah"),
]

EMAIL = ""      # ex. "lea@exemple.fr" — laissé vide tant qu'il n'est pas fourni
LINKEDIN = ""   # ex. "https://www.linkedin.com/in/..."
MALT = "https://www.malt.fr/profile/leafonlupt"


def phone(vid, titre, fmt="v"):
    return (f'<button type="button" class="phone{" h" if fmt == "h" else ""}" data-yt="{e(vid)}" data-format="{fmt}" data-titre="{e(titre)}" aria-label="Lire la vidéo : {e(titre)}">'
            f'<span class="ecran">{e(titre)}<img src="https://i.ytimg.com/vi/{e(vid)}/hqdefault.jpg" alt="" loading="lazy" onerror="this.remove()"><span class="play" aria-hidden="true"></span></span></button>')


haut = "\n".join(
    f'<div class="pos" style="left:{l};top:{t};transform:rotate({r}deg);z-index:{z}"><div style="animation-delay:{d}s">{phone(v, ti)}</div></div>'
    for (v, ti), (l, t, r, z, d) in zip(VIDEOS_HAUT, POS_HAUT))

delais = [-0.3, -1.4, -2.5, -0.9, -3.1, -2.0, -1.1, -2.7]
fil = "\n".join(
    f'<div class="pendu{" l" if f == "h" else ""}" style="animation-delay:{delais[i % len(delais)]}s"><span class="pince" aria-hidden="true"></span>{phone(v, ti, f)}'
    f'<p class="legende"><small>{e(c)}</small>{e(ti)}</p></div>'
    for i, (v, c, ti, f) in enumerate(VIDEOS_FIL))

cartes = "\n".join(
    f'<article class="carte tile" data-cat="{e(cat)}"><small>{e(lab)}</small><h3>{e(t)}</h3><p>{e(txt)}</p>'
    + (f'<a href="{e(vid)}">Voir le guide →</a>' if isinstance(vid, str)
       else f'<a href="https://www.youtube.com/watch?v={e(vid[0])}" class="voir" data-yt="{e(vid[0])}" data-format="{vid[1]}" data-titre="{e(vid[2])}">Voir la vidéo →</a>' if vid else "")
    + '</article>'
    for cat, lab, t, txt, vid in PROJETS)

citations = "\n".join(
    f'<blockquote class="citation"{"" if i == 0 else " hidden"} lang="{l}"><p>{e(txt)}</p><footer><cite>{e(n)}</cite><span>{e(r)}</span></footer></blockquote>'
    for i, (l, txt, n, r, p) in enumerate(RETOURS))
choix = "\n".join(
    f'<button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-i="{i}">{e(p)}</button>'
    for i, (l, txt, n, r, p) in enumerate(RETOURS))

mail = (f'<a class="btn mail" href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>' if EMAIL
        else '<a class="btn mail" href="#contact">Email à venir</a>')
linkedin = f'<a class="btn" href="{e(LINKEDIN)}">LinkedIn</a>' if LINKEDIN else ""

tpl = open("template.html", encoding="utf-8").read()
out = (tpl.replace("{{HAUT}}", haut).replace("{{FIL}}", fil).replace("{{CARTES}}", cartes)
       .replace("{{CITATIONS}}", citations).replace("{{CHOIX}}", choix)
       .replace("{{MAIL}}", mail).replace("{{LINKEDIN}}", linkedin).replace("{{MALT}}", e(MALT)))
open("index.html", "w", encoding="utf-8").write(out)
print("index.html généré")
