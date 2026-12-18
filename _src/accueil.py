"""Accueil 2027 (bannière collage, projets, savoir-faire, Fill, studio, questions, contact) : page autonome écrite dans _src/accueil.html,
sans la feuille de style ni les scripts communs du site. Exécuté par build.py juste après la génération de l'ancien accueil :
on reprend l'en-tête de celui-ci (titre, description, partage, données structurées, polices, mesure d'audience) et on remplace le reste.
Visuels dans /accueil/. securite.py pose ensuite la politique de sécurité (empreintes des scripts en ligne)."""
import os, re
_f = os.path.join(OUT, 'index.html'); _h = open(_f, encoding='utf8').read()
_t = _h[_h.index('<meta charset="utf-8">') + len('<meta charset="utf-8">'):_h.index('</head>')]
_t = re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>|<meta name="referrer"[^>]*>|<link rel="stylesheet"[^>]*>|<script src="[^"]*"[^>]*></script>', '', _t)
_a = open(os.path.join(D, 'accueil.html'), encoding='utf8').read()
open(_f, 'w', encoding='utf8').write(_a.replace('<!--TETE-->', _t.strip(), 1))
print('accueil 2027 écrit')
