# HEC Option scientifique — Mathématiques II 1999 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques II, option scientifique, session 1999 du concours d'admission sur classes préparatoires de HEC (concours commun HEC – ESCP-EAP – ESCL), identifiée par le slug `hec_option-scientifique_mathematiques-ii_1999`.

**Ce que la source déposée permet de lire : aucun texte.** Le dossier de la session contient `sujet.pdf` et `sujet.txt`. Le `sujet.txt` ne fait que 4 octets, à savoir quatre caractères de contrôle de saut de page (0x0C) : l'extraction de texte a rendu quatre pages vides, sans une seule ligne d'énoncé. Le `sujet.pdf` est un volume scanné de 28 086 076 octets dont chaque page est une image de 300 dpi et dont tous les flux de contenu sont compressés (`FlateDecode`) : lu tel quel, il ne restitue ni texte ni formules. Échantillonné à plusieurs offsets (début, 50 000, 100 000, 160 000, fin de fichier), ce PDF est identique, octet pour octet, à celui déposé dans le dossier de la session 2000 : il s'agit d'un même recueil partagé par plusieurs sessions, et si la session 2000 en a tiré un `sujet.txt` complet, les feuillets de 1999 qu'il contient n'ont pas de couche de texte exploitable.

**Format habituel de la série (contexte, pas l'énoncé 1999).** Les sessions voisines de la même banque déposées dans ce dépôt et dotées d'un texte OCR (1996, 1998, 2000, 2002, 2003) sont des problèmes de quatre feuillets (« Mathématiques II 1/4 » à « 4/4 »), pour une épreuve de quatre heures (8 h – 12 h), calculatrice et documents interdits, découpés en un préliminaire puis plusieurs parties à questions numérotées, portant sur le programme de l'option scientifique (analyse, algèbre linéaire, probabilités). Rien ne permet de garantir que le feuillet de 1999 suive exactement ce schéma, mais c'est le format de la série.

**Méthode de travail générale pour ce type d'épreuve**, indépendante de l'énoncé : lire l'intégralité du sujet avant d'écrire quoi que ce soit, repérer les parties indépendantes pour sécuriser des points même en cas de blocage ultérieur, noter au brouillon les notations et les données numériques avec leurs unités, et réserver les dernières minutes à la relecture des résultats encadrés.

## Source illisible : aucune question lisible

> [!INDICATION]
> Avant toute chose, vérifier ce qui est réellement lisible dans les fichiers déposés pour la session : compter les octets du `sujet.txt` et inspecter la nature du `sujet.pdf` (texte natif ou simple scan compressé).

> [!INDICATION]
> Ne jamais restituer un énoncé « de mémoire » ou « par analogie » avec une autre session de la même banque : une question reconstruite serait une invention, pas un corrigé.

#### Solution

Le `sujet.txt` de la session 1999 ne contient que 4 octets, tous des sauts de page (0x0C) : l'extraction de texte a produit quatre pages sans aucun caractère de texte. Le `sujet.pdf` (28 086 076 octets, environ 219 000 lignes en lecture binaire) est un recueil scanné : chaque page est une image (objets `Im*`, 300 dpi) accompagnée de flux de contenu tous compressés en `FlateDecode`, que la lecture seule ne décompresse pas. Sans outil d'exécution (décompression, puis OCR), aucune ligne de l'énoncé de 1999 n'est lisible. Le même volume binaire étant déposé dans le dossier 2000, dont le `sujet.txt` a été extrait avec succès, on peut en conclure que les feuillets « Mathématiques II 1999 » présents dans ce recueil ne portent pas de couche de texte exploitable par le pipeline d'extraction.

Conséquence : aucune question `Q<n>` n'est identifiable, donc aucune section `### Q<n>` avec sa `#### Solution` n'est ouverte dans ce corrigé guidé, ni dans le brut. Aucun énoncé n'est reconstruit, aucune réponse n'est donnée, aucun résultat numérique n'est avancé, conformément à la règle « n'invente rien » appliquée à une source totalement illisible.

> [!METHODE]
> Face à une source illisible, la bonne pratique consiste à consigner le constat précis (fichier, taille, nature du contenu) dans la revue, à ne rien produire d'autre, et à signaler la source manquante — plutôt que de fabriquer un corrigé qui ne correspond à aucun énoncé réel.

> [!PIEGE]
> Le piège serait de « reconnaître » le sujet de 1999 de mémoire et de rédiger le corrigé d'un autre énoncé : le lecteur penserait à tort disposer du corrigé de sa session, et les questions ne correspondraient à aucune numérotation réelle.

## Rappels de cours (programme de l'option scientifique, indépendants de l'énoncé)

Ces rappels sont ceux du programme général de l'option scientifique, valables quelle que soit la session ; ils ne présument rien de l'énoncé de 1999.

**Analyse.** Toute suite monotone et bornée converge ; pour les séries à termes positifs, les comparaisons (équivalents, $u_n = O(v_n)$) décident de la nature. L'intégration sur un segment se prête aux changements de variable et aux intégrations par parties ; la formule de Taylor avec reste intégral majore proprement.

**Probabilités.** Pour une variable aléatoire réelle admettant un moment d'ordre 2 :

$$V(X)=\mathbb{E}\left[X^2\right]-\left(\mathbb{E}[X]\right)^2$$

L'inégalité de Cauchy-Schwarz donne, pour deux variables admettant un moment d'ordre 2 :

$$\left|\operatorname{cov}(X,Y)\right|\le \sqrt{V(X)\,V(Y)}$$

**Espérance conditionnelle et indépendance.** Si $(A_1,\dots,A_p)$ est un système complet d'événements de probabilité non nulle :

$$\mathbb{E}[X]=\sum_{j=1}^{p}P(A_j)\,\mathbb{E}[X\mid A_j]$$

Deux variables indépendantes vérifient $\mathbb{E}[XY]=\mathbb{E}[X]\,\mathbb{E}[Y]$ et $V(X+Y)=V(X)+V(Y)$.

**Algèbre linéaire et optimisation.** La variance d'un portefeuille de poids $x$ s'écrit, avec la matrice des covariances $A$ :

$$V(x)=\sum_{i=1}^{n}\sum_{j=1}^{n}x_i\,A_{ij}\,x_j$$

Sur un compact, une fonction continue atteint son minimum ; sous contrainte linéaire, on compare le point critique aux bords du domaine.

## Bilan

- **Méthode à retenir de cette session** : vérifier toujours la lisibilité de la source avant de rédiger ; une extraction vide (ici 4 octets pour 4 pages) bloque tout corrigé, et il faut le dire plutôt que d'inventer.
- **Pré-requis à revoir pour la série** : le programme de l'option scientifique — suites et séries, intégration, probabilités (moments, conditionnement, indépendance), algèbre linéaire et optimisation sous contrainte — tel qu'il apparaît dans les sessions voisines publiées de la même banque.
- **Questions classiques transposables** : aucune n'est identifiable ici, faute de texte ; elles le seront dès qu'une OCR des quatre feuillets 1999 du volume `sujet.pdf` (ou une transcription) sera déposée.
- **Blocage restant** : source 1999 illisible (voir la revue) ; à lever par une nouvelle extraction avant toute rédaction de solutions.
