# BTS CIM — Épreuve E4, Gant bionique, session 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aecccfe32dff05aa5e1f05f9928831d84118b068#diff-c35be042a6e328df918f6d3d2b52be9b92f3bc3b92927aca9269b0424ecb7316) |

## Présentation du sujet

Comment aider à tenir un objet pendant toute une journée de travail sans raccorder le gant au secteur ? Le dossier E4 de conception préliminaire d’un système microtechnique (4 h, coefficient 2) part de ce besoin. Après le contact avec l’objet, les moteurs tendent les tendons jusqu’à la force de consigne. Le gant maintient alors l’effort, puis détend les tendons quand l’opérateur relâche sa prise (DT7).

Le dossier technique (DT) fournit les exigences et les fiches des composants. Le dossier « Travail demandé » (TD) répartit les **36 questions** en cinq problématiques. Cinq documents réponses (DR) accueillent les relevés et les tracés. La calculatrice est autorisée dans les conditions de l’épreuve.

| Temps conseillé | Travail | Points d’appui |
|---|---|---|
| 20 min | Lire les dossiers et repérer les renvois | DT4 à DT7, feuilles DR1 à DR5 |
| 30 min | Q1 à Q6, effort et course | Traction, mesure à l’échelle |
| 100 min | Q7 à Q21, mécanisme et motorisation | Vis à billes, puissance, caractéristiques du moteur, dessin d’ensemble |
| 20 min | Q22 à Q24, autonomie | Moyenne temporelle, capacité |
| 30 min | Q25 à Q30, position et retour à l’origine | Codeur incrémental, pont en H |
| 40 min | Q31 à Q36, télécommande et mesure | Seuils du CAN, diviseur de tension, entrées logiques |

La difficulté principale est de passer d’un organe à l’autre sans changer de référence en cours de calcul. Les Q1, Q8, Q22 et Q36 sont accessibles indépendamment des développements précédents. Réserver du temps au dessin de Q21. Si une valeur manque, repérer celles que le TD fixe à nouveau au début de chaque étude.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d’actionnement (force et course) des tendons au niveau des unités de traction

**Rappel de cours.** Un fil tendu s’allonge en proportion de sa longueur initiale dans le domaine élastique linéaire. Le mouvement du crochet sert à la fois à raccourcir le trajet du tendon dans le gant et à mettre le fil en tension.

### Q1

> [!INDICATION]
> Sur DT4, la force annoncée concerne-t-elle un doigt ou la main entière ? Compter ensuite les unités de traction sur DT6.

#### Solution

FP1 exige 75 N pour une main de cinq doigts. Chaque unité agit sur son propre tendon (DT6). En supposant la répartition uniforme, la force de serrage est la somme de cinq efforts identiques.

$$
\begin{aligned}
F_d &= \frac{F_{\mathrm{main}}}{5} \\
F_d &= \frac{75}{5}\,\mathrm{N} \\
F_d &= \boxed{15\,\mathrm{N}}.
\end{aligned}
$$

La tolérance relative de 5 % se conserve lorsqu’on divise par cinq. L’écart maximal par doigt est de 0,75 N, soit **de 14,25 à 15,75 N**.

### Q2

> [!INDICATION]
> Dans le formulaire du DT8, repérer la propriété du matériau qui intervient dans la déformation. Dans quel sens cette propriété doit-elle varier pour diminuer l’allongement ?

#### Solution

La loi de Hooke relie la contrainte $\sigma$ à la déformation relative $\varepsilon$. Pour une même force et une même section, la contrainte est fixée.

$$
\begin{aligned}
\sigma &= E\varepsilon \\
\varepsilon &= \frac{\sigma}{E} \\
\Delta l &= \frac{\sigma l}{E}.
\end{aligned}
$$

Il faut donc maximiser le module de Young. Celui du **polyéthylène haut module (HMPE)** atteint **116 GPa**, devant les 80 GPa du lin et du Kevlar, puis les 70 GPa de la fibre de verre.

> [!PIEGE]
> La colonne « Résistance à la traction » donne la contrainte maximale supportée en traction. La force correspondante dépend aussi de la section du tendon. La rigidité du fil dépend de son module, de sa section et de sa longueur.

### Q3

> [!INDICATION]
> Choisir un système d’unités dans lequel les newtons et les millimètres se combinent directement. La longueur soumise à l’effort s’étend du gant au harnais.

> [!INDICATION]
> Calculer la section pleine du fil à partir de son diamètre, puis remplacer la contrainte par le quotient de l’effort normal par cette section.

#### Solution

Le tendon est assimilé à un cylindre de diamètre 0,5 mm. Sa section droite est un disque de rayon 0,25 mm.

$$
\begin{aligned}
S &= \frac{\pi d^2}{4} \\
S &\simeq 0{,}19635\,\mathrm{mm^2}.
\end{aligned}
$$

La longueur de 1,4 m représente 1 400 mm. Un mégapascal correspond à un newton par millimètre carré. Le module de 116 GPa vaut donc $116\,000\,\mathrm{N/mm^2}$. La gaine étant supposée sans frottement, l’effort normal est celui de Q1.

$$
\begin{aligned}
\Delta l &= \frac{F_d\,l}{E S} \\
\Delta l &\simeq \frac{15\times 1\,400}{116\,000\times 0{,}19635}\,\mathrm{mm} \\
\Delta l &\simeq \boxed{0{,}92\,\mathrm{mm}}.
\end{aligned}
$$

La déformation relative vaut environ $0{,}92/1\,400$, soit 0,066 %.

> [!METHODE]
> Vérifier les dimensions de $ES$. Cette grandeur est une force, donc le quotient de l’effort par $ES$ est sans dimension et le produit par la longueur initiale donne bien une longueur.

### Q4

> [!INDICATION]
> Sur DR1, identifier le chemin suivi par le fil ajouté au gant. Pour chaque posture, suivre le trait de bout en bout, y compris les retours à l’intérieur du doigt fléchi.

> [!INDICATION]
> Reporter sur une bande de papier les longueurs des tronçons successifs. Vérifier l’échelle d’impression avant de les additionner.

#### Solution

Le tendon artificiel est le tracé vert. Sur le dessin à l’échelle 1/1, le fil déplié suit une ligne légèrement courbe. Sur le dessin du bas, en partant du côté de la main, on suit un segment presque horizontal, une descente, le fond du coude puis une remontée. Leurs longueurs sont de l’ordre de 18, 18, 7 et 13 mm respectivement.

| Case du DR1 | Estimation |
|---|---:|
| Majeur XL déplié | 140 mm |
| Majeur XL plié | 56 mm |

Quand le doigt se replie, le trajet dans le gant devient plus court. Le crochet doit récupérer la longueur libérée.

$$
\begin{aligned}
c_g &= L_{\text{déplié}}-L_{\text{plié}} \\
c_g &\simeq \boxed{84\,\mathrm{mm}}.
\end{aligned}
$$

Ce sont des **mesures graphiques**. Un écart de quelques millimètres peut dépendre du suivi des arrondis et de l’épaisseur du trait.

> [!PIEGE]
> La distance droite entre les deux extrémités du tracé plié traverse l’intérieur de la boucle. Elle sous-estime la longueur de fil qui reste dans le gant.

### Q5

> [!INDICATION]
> Distinguer ce que le crochet reprendrait avec un fil inextensible et ce qu’il doit reprendre en plus lorsque le fil s’allonge. Appliquer la majoration à la course totale.

#### Solution

Au débattement de 84 mm s’ajoute la déformation de 0,92 mm calculée pour toute la longueur tendue. Le déplacement utile avant majoration vaut donc environ 84,92 mm.

$$
\begin{aligned}
c_{\min} &= 1{,}5\,(c_g+\Delta l) \\
c_{\min} &\simeq 1{,}5\,(84+0{,}92)\,\mathrm{mm} \\
c_{\min} &\simeq 127{,}4\,\mathrm{mm}.
\end{aligned}
$$

Avec ces relevés, on prévoit **128 mm au millimètre supérieur**. La valeur de **150 mm imposée à partir du TD2** est suffisante. Elle laisse un peu plus de 22 mm par rapport au minimum estimé.

> [!METHODE]
> Pour apprécier l’effet de la lecture du DR1, faire varier le déplacement mesuré de 1 mm. La course majorée varie alors de 1,5 mm, ce qui relativise la précision des décimales du calcul.

### Q6

> [!INDICATION]
> Isoler un tendon dans sa gaine, puis faire le bilan des forces axiales. Comparer la contrainte obtenue à la grandeur effectivement nommée dans la colonne du DT8.

#### Solution

La gaine ne reprend aucun effort par frottement dans le modèle du TD1. Les deux tractions aux extrémités du fil s’équilibrent. **L’unité doit tirer avec une force de 15 N** en régime nominal.

$$
\begin{aligned}
\sigma &= \frac{F_d}{S} \\
\sigma &\simeq \frac{15}{0{,}19635}\,\mathrm{N/mm^2} \\
\sigma &\simeq \boxed{76{,}4\,\mathrm{MPa}}.
\end{aligned}
$$

En limite haute de la tolérance, la section reste la même et la contrainte croît de 5 %.

$$
\begin{aligned}
\sigma_{\max} &= 1{,}05\,\sigma \\
\sigma_{\max} &\simeq 80{,}2\,\mathrm{MPa}.
\end{aligned}
$$

Le DT8 indique une résistance à la traction de 3,6 GPa, donc 3 600 MPa. Cette valeur représente environ 47 fois la contrainte nominale. **La résistance à la rupture est suffisante** pour ce chargement statique.

La condition de tenue élastique sur toute la plage serait $R_e\geq 80{,}2\,\mathrm{MPa}$. Il manque la valeur de $R_e$ pour l’attester. Le rapport de 47 porte uniquement sur la résistance à la traction.

> [!PIEGE]
> Une pièce peut avoir subi une déformation permanente bien avant la rupture. Pour conclure sur le retour à la longueur initiale après décharge, il faut disposer de la limite élastique.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d’actionnement (force et course) des tendons

Le moteur entraîne la petite poulie. La courroie entraîne la vis dont l’écrou, empêché de tourner, tire le crochet. Pour dimensionner l’ensemble, on part du besoin au crochet puis on remonte jusqu’au moteur. Le TD2 fixe désormais la force à 15 N et la course à 150 mm.

## 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

**Rappel de cours.** Le pas d’une vis à un filet est le déplacement axial de l’écrou en un tour si l’écrou est immobilisé en rotation. Le rendement compare le travail utile reçu par l’écrou au travail fourni à la vis.

### Q7

> [!INDICATION]
> Reprendre les cinq colonnes du DR1. Chercher dans les deux colonnes du DT8 ce qui renseigne directement sur chacune d’elles.

> [!INDICATION]
> Pour la fiabilité, relever les mentions d’usure et examiner la différence de contact entre les deux types de vis. Distinguer un avantage établi d’un critère non renseigné.

#### Solution

X marque un avantage dans la grille. Un tiret signifie que la case reste vide, soit parce qu’un inconvénient est signalé, soit parce que la propriété n’est pas établie. On prend l’usure comme indice de fiabilité. L’astérisque précise l’appréciation déduite du principe mécanique.

| Solution | Simplicité | Rendement | Fiabilité | Rigidité (réactivité) | Faible encombrement |
|---|:---:|:---:|:---:|:---:|:---:|
| Tambour d’enroulement | X | — | — | — | — |
| Pignon-crémaillère | X | — | — | — | — |
| Levier | X | — | — | — | — |
| Vis-écrou classique | X | — | — | X | X |
| Vis-écrou à billes | X | X | $\mathrm{X}^{\ast}$ | X | X |
| Moteur linéaire | X | — | X | X | — |
| Pignon et courroie d’entraînement | — | X | — | — | — |

Le tambour risque d’user le fil. Le pignon-crémaillère présente aussi un risque d’usure. Tous deux sont encombrants et le levier exige de la place pour une longue course. La vis classique apporte la compacité et la rigidité, avec des pertes par glissement.

Sur la **vis à billes**, des éléments roulants réduisent les frottements et le risque d’usure des filets. C’est le sens de la case $\mathrm{X}^{\ast}$. Le DT8 indique explicitement sa simplicité, son très bon rendement, sa rigidité et sa compacité. Le moteur linéaire est lourd et encombrant. La transmission directe par courroie est flexible. La vis à billes répond donc le mieux aux critères du DR1 malgré son prix plus élevé.

> [!METHODE]
> Repérer le rôle de chaque composant. La courroie est écartée pour tirer directement le tendon, mais elle reste adaptée à la transmission de la rotation entre les deux arbres.

### Q8

> [!INDICATION]
> Sélectionner la ligne du DT9 d’après le diamètre nominal. Dérouler ensuite un seul tour d’hélice sur un plan.

> [!INDICATION]
> Dans le triangle rectangle obtenu, identifier la longueur parcourue à la périphérie du cylindre et l’avance axiale sur ce tour.

#### Solution

Le premier nombre de la désignation $d_0\times p$ est le diamètre nominal. La ligne $5\times2$ fournit **un pas de 2 mm**. La base horizontale du triangle développé mesure $\pi d_0$ et son côté vertical mesure $p$. L’angle demandé est mesuré à partir de la base.

$$
\begin{aligned}
\alpha &= \arctan\left(\frac{p}{\pi d_0}\right) \\
\alpha &= \arctan\left(\frac{2}{5\pi}\right) \\
\alpha &\simeq \boxed{7{,}26^\circ}.
\end{aligned}
$$

> [!PIEGE]
> Le DT9 donne aussi un diamètre de 4 mm pour le fond de filet. Le DT10 définit l’angle à partir du diamètre nominal. Mettre la calculatrice en degrés pour lire ensuite l’abaque.

### Q9

> [!INDICATION]
> Sur DT10, repérer la famille de courbes correspondant à la technologie retenue. Utiliser l’angle calculé en abscisse et le facteur de frottement pour choisir la courbe.

#### Solution

On part de $7{,}26^\circ$, entre les graduations 7 et 8. Dans la bande supérieure « Vis à billes », la courbe pour $\mu=0{,}005$ est celle du milieu. Le report horizontal vers l’axe des rendements donne **environ 0,96**, soit **96 %**.

Pour contrôler la lecture, on distingue le facteur de frottement $\mu$ de l’angle de frottement $\varphi$. Le cas moteur de la vis donne

$$
\begin{aligned}
\varphi &= \arctan\mu \\
\varphi &\simeq 0{,}286^\circ \\
\eta_{\mathrm{vis}} &\simeq \frac{\tan\alpha}{\tan(\alpha+\varphi)} \\
\eta_{\mathrm{vis}} &\simeq 0{,}962.
\end{aligned}
$$

> [!PIEGE]
> Les flèches roses déjà tracées sur l’abaque illustrent un autre angle et un autre facteur de frottement. Refaire les projections avec les données du TD2.

### Q10

> [!INDICATION]
> Identifier sur DT10 l’organe moteur et l’organe récepteur. Comparer, sur un tour, le travail du couple et celui de la force axiale.

#### Solution

Le moteur fournit un couple à la vis pour faire avancer l’écrou. Il faut donc utiliser le cas 1. Le travail fourni pendant un tour vaut $2\pi C_{\mathrm{vis}}$. Le travail utile vaut $Fp$ si le pas est exprimé en mètres. Comme une partie du travail est perdue, le couple nécessaire augmente lorsque le rendement diminue.

En prenant le pas en millimètres, on introduit le facteur de conversion $1/1\,000$ du DT10.

$$
\begin{aligned}
C_{\mathrm{vis}} &= \frac{F p}{2\,000\pi\eta_{\mathrm{vis}}} \\
C_{\mathrm{vis}} &\simeq \frac{15\times 2}{2\,000\pi\times 0{,}96}\,\mathrm{N\,m} \\
C_{\mathrm{vis}} &\simeq \boxed{4{,}97\,\mathrm{mN\,m}}.
\end{aligned}
$$

Un couple de **5 mN·m** est donc cohérent avec les données retenues ensuite au TD3.

> [!METHODE]
> Faire un contrôle sans pertes. Le couple idéal serait d’environ 4,77 mN·m. Le résultat réel doit être un peu plus élevé puisque l’écrou doit recevoir le même travail.

### Q11

> [!INDICATION]
> Relever la durée limite dans FP1. Utiliser la course retenue au début du TD2 et calculer la vitesse moyenne à la limite de conformité.

> [!INDICATION]
> Chercher combien de pas de vis il faut parcourir en une seconde, puis convertir en tours par minute.

#### Solution

Le temps de serrage de 1,5 s est un maximum. À course donnée, il conduit à une vitesse moyenne minimale.

$$
\begin{aligned}
v_{\min} &= \frac{c}{t_{\max}} \\
v_{\min} &= \frac{150}{1{,}5}\,\mathrm{mm/s} \\
v_{\min} &= \boxed{100\,\mathrm{mm/s}}.
\end{aligned}
$$

À chaque tour de vis, le crochet avance de 2 mm. Il faut donc 50 tours par seconde.

$$
\begin{aligned}
N_{\mathrm{vis}} &= 60\,\frac{v_{\min}}{p} \\
N_{\mathrm{vis}} &= \boxed{3\,000\,\mathrm{tr/min}}.
\end{aligned}
$$

On peut aussi compter les tours nécessaires sur toute la course.

$$
\begin{aligned}
n_{\mathrm{vis}} &= \frac{c}{p} \\
n_{\mathrm{vis}} &= \frac{150}{2} \\
n_{\mathrm{vis}} &= 75.
\end{aligned}
$$

À 50 tours par seconde, ces 75 tours occupent bien 1,5 s. La valeur trouvée est une moyenne sur le serrage complet.

## 2.2 — Détermination des grandeurs d’entraînement du moteur à partir de la transmission de puissance par poulies-courroie

**Rappel de cours.** Dans une transmission synchrone, la vitesse de passage des dents est commune aux deux poulies. Le rendement intervient dans la puissance transmise. Le TD3 impose pour la suite 3 000 tr/min et 5 mN·m sur la vis.

### Q12

> [!INDICATION]
> Définir le rapport en choisissant la sortie et l’entrée. Compter les dents que chaque poulie fait défiler pendant une minute.

#### Solution

Le moteur, à l’entrée, fait défiler $Z_mN_m$ dents par minute. La vis, à la sortie, en reçoit $Z_vN_{\mathrm{vis}}$. Ces produits sont égaux. La courroie est ouverte, les deux arbres tournent dans le même sens.

$$
\begin{aligned}
r &= \frac{N_{\mathrm{vis}}}{N_m} \\
r &= \frac{Z_m}{Z_v} \\
r &= \frac{21}{40} \\
r &= \boxed{0{,}525}.
\end{aligned}
$$

Le montage est **réducteur de vitesse**. Si l’on utilise la convention inverse, le facteur de réduction est $40/21$, soit environ 1,90.

### Q13

> [!INDICATION]
> Isoler la vitesse d’entrée dans la définition du rapport. Contrôler le sens de la variation en comparant les tailles des poulies.

#### Solution

À chaque tour du moteur, la vis ne fait qu’une fraction de tour. Le moteur doit donc tourner plus vite que la vis.

$$
\begin{aligned}
N_m &= \frac{N_{\mathrm{vis}}}{r} \\
N_m &= \frac{3\,000}{0{,}525}\,\mathrm{tr/min} \\
N_m &\simeq \boxed{5\,714\,\mathrm{tr/min}}.
\end{aligned}
$$

Le produit de la fréquence moteur trouvée par 0,525 redonne bien environ 3 000 tr/min.

### Q14

> [!INDICATION]
> Écrire la définition du rendement entre les deux arbres de la transmission par courroie. Remplacer chaque puissance de rotation par le produit d’un couple et d’une vitesse angulaire.

> [!INDICATION]
> Regrouper les deux vitesses en un rapport connu. Vérifier de quel côté des pertes se situe le moteur.

#### Solution

Le moteur délivre la puissance d’entrée. La vis reçoit la puissance de sortie. Le rapport des vitesses angulaires est égal au rapport des fréquences de rotation, car le facteur de conversion $2\pi/60$ se simplifie.

$$
\begin{aligned}
C_{\mathrm{vis}}\omega_{\mathrm{vis}} &= \eta_c C_m\omega_m \\
C_m &= \frac{r\,C_{\mathrm{vis}}}{\eta_c} \\
C_m &= \frac{0{,}525\times 5}{0{,}95}\,\mathrm{mN\,m} \\
C_m &\simeq \boxed{2{,}76\,\mathrm{mN\,m}}.
\end{aligned}
$$

Le rendement utilisé ici est celui de la courroie. Les pertes de la vis ont déjà été comptées pour obtenir son couple d’entraînement.

> [!METHODE]
> Vérifier l’ordre de grandeur des puissances en watts. Le produit de 15 N par 0,10 m/s vaut 1,50 W au crochet. La vis à 3 000 tr/min et 5 mN·m demande environ 1,57 W. Avant la courroie, le moteur doit délivrer environ 1,65 W.

## 2.3 — Choix de la motorisation et de sa commande

Le bureau d’études fixe maintenant un **point de sélection** plus exigeant que le besoin calculé en Q13 et Q14. Pour lire les caractéristiques, distinguer la vitesse à vide, le point de travail et le blocage.

### Q15

> [!INDICATION]
> Sur DR2, traiter séparément les trois colonnes de critères. Pour chaque modèle du DT13, préparer les deux demi-valeurs recommandées par le constructeur.

> [!INDICATION]
> Vérifier que le couple et la vitesse peuvent être obtenus simultanément, puis départager les moteurs admissibles par leurs dimensions.

#### Solution

La tension nominale doit rester inférieure ou égale à 15 V. Le couple demandé de 3 mN·m doit rester strictement inférieur à la moitié du couple de démarrage. La vitesse au couple de 3 mN·m doit atteindre 6 200 tr/min et dépasser la moitié de la vitesse à vide.

Pour contrôler la vitesse disponible **sous charge**, on utilise le modèle affine du moteur à courant continu à tension constante. La droite passe par la vitesse à vide à couple nul et par la vitesse nulle au couple de démarrage.

$$
N(C_m)\simeq N_0\left(1-\frac{C_m}{C_d}\right)
$$

$$
\begin{aligned}
N_{\mathrm{CXR}} &\simeq 7\,600\left(1-\frac{3}{27{,}9}\right)\,\mathrm{tr/min} \\
N_{\mathrm{CXR}} &\simeq 6\,780\,\mathrm{tr/min} \\
N_{\mathrm{CR}} &\simeq 6\,300\left(1-\frac{3}{278}\right)\,\mathrm{tr/min} \\
N_{\mathrm{CR}} &\simeq 6\,230\,\mathrm{tr/min}.
\end{aligned}
$$

| Moteur | Tension | $C_d/2$ en mN·m et critère de couple | $N_0/2$ en tr/min | Vitesse estimée à 3 mN·m en tr/min | Critères de vitesse |
|---|---|---:|---:|---:|:---:|
| SR 1016 012 | 12 V, oui | 1,16 — non | 7 050 | Point inaccessible | Non |
| CXR 1741 | 12 V, oui | 13,95 — oui | 3 800 | 6 780 | Oui |
| CR 2657 012 | 12 V, oui | 139 — oui | 3 150 | 6 230 | Oui |
| S/G 1624 012S | 12 V, oui | 2,115 — non | 6 500 | 3 780 | Non |

Pour le SR 1016, le couple demandé dépasse même les 2,32 mN·m de démarrage. Pour le S/G 1624, les 3 mN·m dépassent la moitié des 4,23 mN·m de démarrage. Sa vitesse estimée sous charge est également trop faible. Ces deux modèles sont éliminés.

Le CXR et le CR satisfont les critères. Le CXR mesure 17 mm de diamètre pour 41 mm de long, contre 26 mm et 57 mm pour le CR. Il laisse également plus de marge en vitesse. On inscrit **Faulhaber CXR 1741, référence 1741U012CXR** sur DR2.

> [!PIEGE]
> À vide, le CR dépasse le minimum de 100 tr/min. Une fois le couple appliqué, la marge n’est plus que d’une trentaine de tours par minute. Cette différence justifie le contrôle en charge.

### Q16

> [!INDICATION]
> Partir de l’axe horizontal du DR2. Choisir dans la légende la courbe qui porte la grandeur demandée en ordonnée.

#### Solution

Le couple est gradué en mN·m. Placer la verticale de 3 mN·m, à trois petites divisions de l’origine. Elle rencontre plusieurs courbes. Marquer **M sur la droite noire décroissante** de fréquence de rotation, puis reporter M horizontalement jusqu’à l’axe noir de gauche.

### Q17

> [!INDICATION]
> Encadrer la projection de M par deux grandes graduations de même couleur que la courbe. Interpoler à la précision du tracé.

#### Solution

La projection est comprise entre 6 000 et 7 000 tr/min, proche de 7 000. On lit sur DR2

$$
\boxed{N\simeq 6\,800\,\mathrm{tr/min}}.
$$

L’estimation de 6 780 tr/min de Q15 est cohérente avec cette lecture. On reporte la valeur lue sur la ligne du DR2.

### Q18

> [!INDICATION]
> Retrouver au TD3 les deux inégalités de vitesse. Elles ont des origines différentes.

#### Solution

Le premier seuil vient du besoin. La marge disponible est d’environ

$$
\begin{aligned}
\Delta N &= N-N_{\min} \\
\Delta N &\simeq (6\,800-6\,200)\,\mathrm{tr/min} \\
\Delta N &\simeq 600\,\mathrm{tr/min}.
\end{aligned}
$$

Le second seuil est la moitié de la vitesse à vide, soit 3 800 tr/min pour ce moteur. Les 6 800 tr/min lus sont au-dessus des deux seuils. **La fréquence de rotation convient à 3 mN·m.**

### Q19

> [!INDICATION]
> Quelle grandeur mécanique s’annule lorsque l’arbre se bloque ? Repérer l’abscisse correspondante avant de changer de courbe et d’échelle.

#### Solution

Au blocage, la fréquence de rotation est nulle. Sur DR2, on prolonge au besoin la droite noire jusqu’à l’axe des couples, près de 28 mN·m. À cette abscisse, on rejoint la droite rouge pointillée, puis on lit l’axe rouge, tout à gauche. Le **courant de blocage vaut environ 2,0 A**.

À l’arrêt, le rotor ne produit plus de force contre-électromotrice. La loi d’Ohm appliquée à l’induit donne une estimation indépendante à partir du DT14, en négligeant la chute aux balais.

$$
\begin{aligned}
I_{\mathrm{bloc}} &\simeq \frac{U_m}{R_a} \\
I_{\mathrm{bloc}} &\simeq \frac{12}{5{,}8}\,\mathrm{A} \\
I_{\mathrm{bloc}} &\simeq 2{,}07\,\mathrm{A}.
\end{aligned}
$$

> [!PIEGE]
> La lecture sur la verticale de Q16 donnerait le courant consommé sous le couple de travail. Le courant de blocage correspond à l’autre extrémité de la caractéristique.

### Q20

> [!INDICATION]
> Associer chaque limite du DT16 à la grandeur du moteur qui lui correspond. Repérer la durée d’application implicite de la limite de courant.

#### Solution

Un DRV8800 commande un seul moteur. On compare donc ses limites aux valeurs d’une unité de traction.

| Contrôle | Besoin | Limite du DT16 | Conclusion |
|---|---:|---:|---|
| Tension | 12 V au moteur | 36 V d’alimentation | Compatible |
| Courant de pointe | Environ 2,0 A, estimation électrique de 2,07 A | 2,8 A en crête | Compatible |

**Le DRV8800 convient pour ces deux critères.** Le pont doit être commandé pour respecter la tension nominale du moteur. Une limite de crête renseigne sur un appel bref de courant. Le programme interrompt donc l’alimentation motrice après détection de la butée.

## 2.4 — Représentation des solutions constructives d’une unité de traction

**Rappel de cours.** La mise en position (MIP) définit les surfaces qui situent les pièces l’une par rapport à l’autre. Le maintien en position (MAP) garde ces surfaces en contact sous charge. Pour des pièces guidées en translation, on prévoit un jeu de fonctionnement compatible avec le coulissement.

### Q21

> [!INDICATION]
> Sur DR3, repérer les pièces déjà représentées, les deux axes de rotation et la fente du profilé. Colorier mentalement d’une même couleur les pièces solidaires du bâti.

> [!INDICATION]
> Suivre le chemin de l’effort du tendon jusqu’au tube. Où passe la poussée axiale de la vis ? Qu’est-ce qui empêche l’écrou de tourner avec elle ?

> [!INDICATION]
> Utiliser une vue en bout pour les fixations hors du plan de coupe. Vérifier l’alignement des dentures, l’accès aux vis et les possibilités de montage avant de hachurer.

#### Solution

Les éléments de correction donnent le dessin d’ensemble en coupe C-C, en vue de bout et en coupe I-I au niveau de l’écrou. Le montage décrit ci-dessous est une variante avec un palier arrière libre et des poulies fixées par vis de pression. Sur DR3, la coupe C-C place le support avant à droite, du côté des poulies. Le facteur 2/1 double les longueurs tracées sur la feuille. Les valeurs des cotes restent les dimensions réelles en millimètres. [Dessin d’ensemble, p. 6 des éléments de correction](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/18620/18620-elements-de-correction-e4-gant-bionique-2025.pdf#page=6)

```text
Arrière                  Coupe C-C de principe                    Avant
   ┌─────────────────── profilé rainuré ─────────────────────────────┐
   │                    crochet coulissant                           │
   │                          │                                      │
 [palier libre]══════ vis ═[écrou à billes]═══════════════════[palier fixe]─(40)
   │                                                                 │       ║
   └─────────────────────────────────────────────────────────────────┤       ║
                                              codeur ─ moteur ──[platine]──(21)
```

**1. Guidage de la vis.** Conserver les deux roulements dessinés. Les bagues intérieures tournent avec la vis. Reprendre l’ajustement serré Ø 5 H7/p6 indiqué sur DR3. Dessiner un alésage coaxial au roulement dans chaque flasque.

- À l’avant, immobiliser la bague intérieure par deux arrêts minces sur la portée lisse, en dehors de la piste hélicoïdale. La bague extérieure vient en appui entre un épaulement du support et un couvercle vissé. Dégager le couvercle au droit de la bague tournante.
- À l’arrière, garder la bague intérieure solidaire de l’arbre. Loger la bague extérieure avec un ajustement glissant et réserver du jeu axial en fond de logement. La vis reste guidée radialement malgré la liberté axiale de cette bague.

La poussée transite de la vis vers le roulement avant, son flasque et le tube. L’autre palier absorbe les écarts de longueur du montage.

```text
Palier avant, demi-coupe suivant la vis
          support fixe                     couvercle vissé
                └─ épaulement │ bague ext. │ appui ─┘
                                  bille      jeu
                jonc d’arrêt │ bague int. │ jonc d’arrêt
Axe ─────────────── portée Ø 5 serrée ─────────── bout Ø 3 ────

Palier arrière, demi-coupe suivant la vis
                   alésage glissant du support
           │ jeu axial │ bague ext. │ jeu axial │
                            bille
                        bague int.
Axe ─────────────── portée Ø 5 serrée ─────────────────────────
```

**2. Supports sur le tube.** Prolonger chaque support jusqu’aux quatre coins du profilé. Prévoir un appui plan sur le bout du tube et un emboîtement court épousant le contour intérieur, avec un léger jeu de montage. Le profil non circulaire assure l’orientation.

En vue de bout, placer une vis autotaraudeuse dans chacun des quatre canaux d’angle existants. Une coupe locale décalée montre la tête en appui, le passage libre dans le flasque et le filetage engagé dans le canal. Pour un profilé en métal tendre, on peut choisir le bout plat F du DT12. Le diamètre et la longueur sont à adapter au canal et à l’épaisseur du flasque.

**3. Moteur sur le support avant.** Prolonger le flasque avant vers le bas. Prévoir une platine réglable dans la direction de l’entraxe. La face du moteur porte sur le plan de la platine. Le bossage de Ø 6 du DT14 s’engage dans un alésage court Ø 6 H7. Trois vis M1,6 à 120° utilisent un taraudage sur deux du cercle Ø 10. Ne pas dépasser 3,5 mm d’engagement. Loger les têtes en retrait pour dégager la poulie. Les vis de platine dans les lumières bloquent le réglage après tension.

**4. Poulies et courroie.** Le DT14 donne l’arbre du moteur à Ø 2. Le dessin complété cote le bout réduit de la vis à Ø 3. Pour la fixation par vis de pression proposée ici, prévoir un faible jeu à l’emmanchement.

| Arbre | Poulie du DT11 | Denture | Alésage | Diamètre extérieur | Longueur |
|---|---|---:|---:|---:|---:|
| Moteur | 6A18M021DF3002 | 21 dents | 2 mm | 6,5 mm | 11 mm |
| Vis | 6A18M040DF3003 | 40 dents | 3 mm | 13 mm | 11 mm |

Dessiner les moyeux vers les supports et aligner les deux pistes dentées. Les vis de pression doivent porter sur des méplats dans la longueur réellement engagée de chaque arbre. Conserver un jeu axial entre les moyeux et les pièces fixes. Sur la vue de bout, représenter les deux brins tangents de la courroie fermée, montée sans croisement, dents à l’intérieur. Sa largeur est de 3 mm et son pas de 1 mm pour 72 dents. Les deux paires de flasques assurent son guidage latéral.

**5. Écrou et crochet.** Pour la vis $5\times2$, le DT9 donne un écrou cylindrique de longueur 14 et de diamètre extérieur 10 g6. Dessiner autour de lui un porte-écrou alésé Ø 10 H7. Un épaulement et une plaque annulaire vissée retiennent les deux faces de l’écrou sans toucher la vis. Une languette s’engage dans sa rainure de longueur 8, de largeur 2 et de profondeur 1, avec jeu en fond.

En coupe transversale, le porte-écrou entoure l’écrou sous les lèvres du profilé. Deux oreilles remontent de part et d’autre du pied du crochet. Prévoir un dégagement du pied au droit de l’écrou de Ø 10 et du porte-écrou. Deux axes transversaux dans les perçages d’extrémité du crochet, de part et d’autre de l’écrou dans la direction de la course, rendent les pièces solidaires. Placer ces axes hors du volume de la vis. La fente du tube guide le crochet avec un faible jeu latéral et interdit la rotation de l’ensemble mobile. Vérifier que les deux positions extrêmes, espacées de **150 mm**, laissent le crochet et le porte-écrou libres de tout contact avec les flasques.

> [!METHODE]
> À la relecture du dessin, faire tourner fictivement l’arbre moteur d’un tour. Les deux poulies doivent tourner sans toucher les supports. La vis reste axialement en place et l’écrou avance. Avec le rapport du TD3, le crochet parcourt 1,05 mm par tour moteur.

## Problématique 3 — Choisir la batterie en rapport avec l’autonomie indiquée dans le cahier des charges tout en minimisant l’encombrement

**Rappel de cours.** À courant constant, la charge débitée est le produit du courant par la durée. En ampères et secondes, on obtient des coulombs. En ampères et heures, on obtient des ampères-heures. Pour des courants variables par paliers, les charges des intervalles successifs s’ajoutent.

### Q22

> [!INDICATION]
> Sur le chronogramme du TD5, calculer la largeur de chaque palier. Quelle grandeur représente l’aire de chaque rectangle ?

#### Solution

Le courant mesuré à la batterie alimente l’ensemble du gant. On calcule la charge de chaque phase avec $Q_i=I_i\,\Delta t_i$.

| Phase | Durée (s) | Courant (A) | Charge (C) |
|---|---:|---:|---:|
| Attente | 10 | 0,10 | 1,00 |
| Serrage | 1 | 2,60 | 2,60 |
| Maintien | 5 | 0,50 | 2,50 |
| Retour | 2 | 0,20 | 0,40 |
| Ensemble du cycle | 18 | | 6,50 |

Un courant constant équivalent doit débiter cette même charge en 18 secondes.

$$
\begin{aligned}
\langle I\rangle &= \frac{\sum_i I_i\,\Delta t_i}{T} \\
\langle I\rangle &= \frac{0{,}10\times10+2{,}6\times1+0{,}50\times5+0{,}20\times2}{18}\,\mathrm{A} \\
\langle I\rangle &\simeq \boxed{0{,}361\,\mathrm{A}}.
\end{aligned}
$$

> [!PIEGE]
> Une moyenne des quatre intensités donnerait autant de poids à la seconde de serrage qu’aux dix secondes d’attente. La durée de chaque phase compte dans le calcul.

### Q23

> [!INDICATION]
> Repérer la borne supérieure de la durée dans FC5. Relire la phrase du TD5 située entre les deux questions de calcul.

#### Solution

FC5 exige de 6 à 8 h selon l’utilisation. Pour garantir la durée maximale, on dimensionne la batterie pour **8 h**. Les essais successifs ont conduit les techniciens à retenir **0,40 A** pour les usages courants. Le premier cycle de Q22 n’était qu’un essai particulier.

$$
\begin{aligned}
Q_{\min} &= \langle I\rangle_{\mathrm{usuel}}\,t_{\max} \\
Q_{\min} &= 0{,}40\times8\,\mathrm{A\,h} \\
Q_{\min} &= \boxed{3{,}2\,\mathrm{A\,h}}.
\end{aligned}
$$

Le résultat équivaut à **3 200 mA·h**. C’est cette capacité qu’il faut comparer aux fiches de batteries.

### Q24

> [!INDICATION]
> Éliminer les modèles incompatibles avec la technologie, la tension nominale et la capacité nécessaires. Utiliser les trois dimensions pour classer les autres.

#### Solution

Les trois modèles du DT13 utilisent la technologie Li-ion. Leur tension nominale de 14,4 V est inférieure à 15 V et leurs capacités dépassent 3,2 A·h. On compare les volumes extérieurs en divisant le produit des trois dimensions en millimètres par 1 000 pour obtenir des centimètres cubes.

$$
V_{\mathrm{cm^3}}=\frac{L_{\mathrm{mm}}\,l_{\mathrm{mm}}\,h_{\mathrm{mm}}}{1\,000}
$$

| Batterie | Capacité (A·h) | Dimensions (mm) | Volume (cm³) |
|---|---:|---|---:|
| RRC2024 | 6,60 | 167 × 107 × 21 | 375 |
| RRC2054-2 | 6,90 | 150 × 77 × 22 | 254 |
| RRC2054 | 3,45 | 85 × 77 × 22 | 144 |

La **RRC2054** est la plus compacte. Elle offre 0,25 A·h de plus que le minimum. La vérification par l’autonomie nominale donne

$$
\begin{aligned}
t &= \frac{Q_{\mathrm{nom}}}{\langle I\rangle_{\mathrm{usuel}}} \\
t &= \frac{3{,}45}{0{,}40}\,\mathrm{h} \\
t &\simeq 8{,}63\,\mathrm{h}.
\end{aligned}
$$

Ce résultat suppose que toute la capacité nominale est disponible. Le DT13 ne précise pas la tension à pleine charge. La comparaison au seuil de 15 V porte sur la tension nominale.

## Problématique 4 — Valider le choix des composants de la chaîne d’information pour capter la position des tendons

Un codeur incrémental délivre deux trains d’impulsions décalés. Le nombre d’impulsions permet de suivre le déplacement depuis une origine connue. L’ordre des fronts donne le sens et le temps entre fronts renseigne sur la vitesse.

## 4.1 — Validation du choix du capteur de position

### Q25

> [!INDICATION]
> Imaginer un tour partagé en intervalles angulaires égaux. Traduire l’exigence de résolution en une borne sur la largeur d’un intervalle, puis consulter les références du DT14.

#### Solution

Un tour mesure 360°. Pour distinguer des positions séparées d’un degré, le pas de mesure doit être au plus égal à un degré. Le TD6 demande des impulsions sur A ou B. On compte une impulsion par période sur une voie.

$$
\begin{aligned}
n_{\min} &= \frac{360^\circ}{\Delta\theta_{\max}} \\
n_{\min} &= \frac{360^\circ}{1^\circ} \\
n_{\min} &= 360.
\end{aligned}
$$

Parmi les modèles à 64, 128, 256, 512 et 1 024 impulsions par tour, **l’IE2-512** est le premier qui convient.

$$
\begin{aligned}
\Delta\theta_{512} &= \frac{360^\circ}{512} \\
\Delta\theta_{512} &\simeq 0{,}703^\circ.
\end{aligned}
$$

La version à 256 impulsions donnerait environ 1,41° par impulsion, ce qui est trop grossier.

> [!PIEGE]
> Exploiter les deux fronts de deux voies en quadrature permettrait de compter quatre transitions par période. Ce mode de décodage modifierait le nombre d’événements comptés. Le nombre d’impulsions annoncé par voie reste celui du DT14.

### Q26

> [!INDICATION]
> Repérer l’arbre portant le codeur. Utiliser d’abord le nombre de tours que la question lui attribue, puis contrôler la correspondance entre les deux arbres avec le rapport de Q12.

#### Solution

Le codeur est solidaire de l’arbre moteur. Pour les 155 tours moteur indiqués au TD6, chaque voie fournit

$$
\begin{aligned}
n_{\mathrm{course}} &= n_{\mathrm{imp/tour}}\,n_m \\
n_{\mathrm{course}} &= 512\times155 \\
n_{\mathrm{course}} &= \boxed{79\,360}.
\end{aligned}
$$

On communique donc **79 360 impulsions par voie** pour l’hypothèse de Q26.

Une vérification mécanique fait apparaître une discordance. La vis doit bien effectuer 75 tours pour avancer de 150 mm, mais la transmission du TD3 conduirait à

$$
\begin{aligned}
n_m &= \frac{n_{\mathrm{vis}}}{r} \\
n_m &= 75\,\frac{40}{21} \\
n_m &\simeq 142{,}86\,\text{tours} \\
n_{\mathrm{imp}} &= n_m\times512 \\
n_{\mathrm{imp}} &\simeq 73\,143\,\text{impulsions}.
\end{aligned}
$$

Ces valeurs correspondent à deux hypothèses distinctes. Avant de fixer une consigne logicielle sur la machine, il faut confirmer le rapport de transmission monté.

## 4.2 — Prise d’origine du système

Au démarrage, le système ramène le mécanisme à une butée pour définir une référence de position. Le DR4 sépare le mouvement de retour, l’arrêt et le serrage suivant.

### Q27

> [!INDICATION]
> Comparer deux fronts descendants proches l’un de l’autre pendant chaque mouvement. Retrouver dans le DT14 le dessin où la même voie est en avance.

#### Solution

En lisant de gauche à droite, pendant le retour, le premier front descendant de B apparaît avant celui de A. Lors du serrage, A redescend avant B. Le DT14 fixe la convention physique de rotation.

| Cas | Ordre des fronts | Sens à porter sur DR4 |
|---|---|---|
| 1. Retour à l’origine, $U_m<0$ | B précède A | **Antihoraire** |
| 3. Serrage, $U_m>0$ | A précède B | **Horaire** |

> [!METHODE]
> Vérifier aussi sur les fronts montants. Les deux comparaisons doivent conduire au même sens. Le signe de la tension seul ne définit pas un sens horaire sans la convention de raccordement.

### Q28

> [!INDICATION]
> Pour chaque colonne du DR4, chercher dans le DT16 la ligne qui impose la tension ou le mode d’arrêt voulu. Distinguer les bornes court-circuitées d’une sortie en haute impédance.

#### Solution

Le retour demande une tension négative. Le serrage demande une tension positive. Entre les deux, le freinage lent met les bornes du moteur au même potentiel. Le circuit reste actif pendant les trois intervalles.

| Entrée du DRV8800 | 1. Retour origine | 2. Arrêt, freinage lent | 3. Serrage |
|---|:---:|:---:|:---:|
| PHASE | 0 | X | 1 |
| ENABLE | 1 | 0 | 1 |
| MODE | X | 1 | X |
| nSLEEP | 1 | 1 | 1 |

X indique un niveau indifférent. À l’arrêt, la fiche constructeur confirme que MODE = 1 commande le freinage lent quelle que soit la valeur de PHASE. La dernière ligne du DT16, qui décrit un freinage rapide pour PHASE = 0, devrait donner MODE = 0. Avec le seul tableau imprimé, on peut choisir PHASE = 1 à l’arrêt pour éviter ce recouvrement. [Table de commande du DRV8800](https://www.ti.com/lit/ds/symlink/drv8800.pdf?ts=1780067597204#page=13)

> [!PIEGE]
> Abaisser nSLEEP bloque les transistors et laisse les sorties en haute impédance. La consigne d’arrêt de l’exercice exige le freinage lent.

### Q29

> [!INDICATION]
> Observer ce qui change sur les deux pistes entre la fin du retour et le début de l’arrêt. Imaginer ensuite que l’arbre se bloque un peu plus tôt dans une période.

#### Solution

Tant que le moteur tourne, les transitions de A et B se succèdent. En butée, les niveaux se figent. Sur DR4 les deux sont hauts, mais une autre position angulaire pourrait donner d’autres niveaux fixes.

Le microcontrôleur relance une temporisation à chaque front. Si la commande de retour est toujours active et si **aucune transition n’arrive sur A ni sur B** pendant un délai supérieur à l’intervalle normal entre fronts, il détecte l’arrêt, commande le freinage lent et peut initialiser le compteur d’origine. Cette détection suppose que le blocage lors du retour correspond à la butée prévue.

### Q30

> [!INDICATION]
> Rechercher sur le schéma du pont en H le composant qui transforme le courant du moteur en tension mesurable. Que devient la force contre-électromotrice à l’arrêt ?

#### Solution

En butée, la vitesse devient nulle. La force contre-électromotrice s’annule et l’intensité augmente vers la valeur de blocage de Q19. La résistance de mesure du DT16 donne une image du courant pendant l’alimentation du moteur.

$$
U_{\mathrm{SENSE}}=R_{\mathrm{SENSE}}\,I_m
$$

Le microcontrôleur peut comparer cette tension à un seuil correspondant à un courant supérieur au courant normal de retour et inférieur au courant de blocage. On écarte l’appel initial au démarrage et on exige un dépassement persistant. **La détection de surintensité commande alors le freinage lent.**

## Problématique 5 — Proposer une Interface Homme-Machine (I.H.M.) pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2 (DT4/16)

La télécommande affiche la charge et reçoit une consigne. Le capteur de chaque doigt fournit la force effectivement exercée. Le programme confronte cette mesure à la consigne pendant le serrage (DT7).

## 5.1 — Visualisation du niveau de batterie

### Q31

> [!INDICATION]
> Mettre en regard les deux tableaux du TD7. À chaque losange du DR4, suivre la branche « non » pour déterminer quels niveaux de batterie restent possibles.

> [!INDICATION]
> Reprendre le sens de comparaison déjà imprimé dans le premier losange. Tester ensuite un code exactement égal à un seuil.

#### Solution

Le convertisseur analogique-numérique (CAN) fournit un entier croissant avec le niveau de batterie. Une charge complète donne 859. Cette donnée est un point de contrôle, car au-delà du seuil de 80 % les quatre LED blanches sont déjà allumées.

Le premier test du DR4 compare le code à 828. Les trois losanges suivants reçoivent **796, 767 et 735**, dans cet ordre. Le dernier test, `NCAN > 735`, inclut 736, le code associé à 20 %, dans le palier à une LED blanche. Chaque branche « oui » mène directement à l’affichage, puis à la fin. Les valeurs de PORTB ci-dessous sont écrites en décimal.

```text
Lire NCAN
Si NCAN > 828 alors
    PORTB ← 15
Sinon si NCAN > 796 alors
    PORTB ← 7
Sinon si NCAN > 767 alors
    PORTB ← 3
Sinon si NCAN > 735 alors
    PORTB ← 1
Sinon
    PORTB ← 16
Fin si
```

| Code lu avec les tests du DR4 | LED blanches allumées | LED rouge |
|---|---:|---|
| À partir de 829 | 4 | Éteinte |
| De 797 à 828 | 3 | Éteinte |
| De 768 à 796 | 2 | Éteinte |
| De 736 à 767 | 1 | Éteinte |
| Jusqu’à 735 inclus | 0 | Allumée |

Pour 780, les deux premiers tests échouent et le troisième réussit. Deux LED blanches s’allument.

> [!PIEGE]
> Les égalités à 40 %, 60 % et 80 % vont au palier inférieur avec les comparaisons strictes du DR4. Les éléments de correction proposent `NCAN > 736` au dernier test, ce qui allume aussi le rouge pour le code associé à 20 %.

Sur DR4, recopier les étiquettes `$15`, `$7`, `$3`, `$1`, `$16` du TD7. Dans un programme qui interprète `$` comme un préfixe hexadécimal, 15 et 16 s’écrivent `$0F` et `$10`. Les masques binaires correspondants sont `01111` pour les quatre LED blanches et `10000` pour la LED rouge seule.

## 5.2 — Acquisition de la force de serrage

**Rappel de cours.** Le FSR est une résistance qui diminue quand la force augmente. Dans le montage du DT15, un amplificateur en suiveur recopie la tension du pont diviseur tout en prélevant un courant négligeable à son entrée.

### Q32

> [!INDICATION]
> Identifier la décennie contenant la force de dimensionnement du TD8. Sur un axe logarithmique, quel multiple de la première graduation représente le premier trait secondaire ?

#### Solution

Le TD8 élargit la plage de mesure à 20 N sur un doigt pour garder une marge. L’abscisse 20 est la première graduation secondaire après 10 dans la décennie allant de 10 à 100 N. On suit sa verticale jusqu’au carré rouge, puis on rejoint l’axe de gauche gradué en kilo-ohms.

Le point est compris entre 0,7 et 0,8 kΩ. On retient **environ 0,75 kΩ**, soit **750 Ω** pour la force appliquée sur 1 cm². La précision de la courbe ne justifie pas une valeur plus détaillée.

### Q33

> [!INDICATION]
> Tracer le chemin du courant de l’alimentation à la masse. Quelle résistance a ses bornes aux mêmes potentiels que les deux extrémités de la flèche de mesure ?

#### Solution

Le FSR de résistance $R$ est placé du côté de l’alimentation. $R_1$ relie le point milieu à la masse. L’entrée non inverseuse ne prélevant pas de courant, les deux résistances sont traversées par la même intensité. La tension cherchée est celle aux bornes de $R_1$.

$$
\begin{aligned}
I &= \frac{V_{\mathrm{dd}}}{R+R_1} \\
V_+ &= R_1 I \\
V_+ &= \boxed{\frac{V_{\mathrm{dd}}R_1}{R+R_1}}.
\end{aligned}
$$

> [!METHODE]
> Examiner une valeur extrême pour contrôler le numérateur. Lorsque la résistance du capteur devient très grande, la branche supérieure laisse passer très peu de courant. La tension au point milieu doit alors être voisine de zéro.

### Q34

> [!INDICATION]
> Observer la liaison entre la sortie et l’entrée inverseuse de l’amplificateur. Partir de la relation du DT15 et regrouper tous les termes contenant la résistance à choisir.

#### Solution

La contre-réaction directe fait fonctionner l’amplificateur en suiveur. En régime linéaire, sa sortie est au potentiel de l’entrée non inverseuse. Pour obtenir 4 V avec une alimentation de 5 V, le rapport de division doit être de quatre cinquièmes.

$$
\begin{aligned}
V_{\mathrm{OUT}}(R+R_1) &= V_{\mathrm{dd}}R_1 \\
R_1 &= \frac{V_{\mathrm{OUT}}R}{V_{\mathrm{dd}}-V_{\mathrm{OUT}}} \\
R_1 &\simeq \frac{4\times750}{5-4}\,\Omega \\
R_1 &\simeq \boxed{3{,}0\,\mathrm{k\Omega}}.
\end{aligned}
$$

La résistance inférieure vaut donc quatre fois celle du FSR à 20 N. Le courant commun produit une chute de 4 V aux bornes de la résistance de 3,0 kΩ et de 1 V aux bornes du capteur de 0,75 kΩ.

### Q35

> [!INDICATION]
> Déterminer dans quel sens varie la tension quand la résistance de réglage augmente. Essayer les deux valeurs E12 voisines et appliquer le sens de l’inégalité demandée.

#### Solution

Pour une force fixée, on peut réécrire le diviseur sous la forme

$$
V_{\mathrm{OUT}}=\frac{V_{\mathrm{dd}}}{1+R/R_1}.
$$

Une augmentation de $R_1$ diminue le dénominateur, donc augmente la tension. À $R_1$ fixée, une pression plus forte diminue $R$ et augmente aussi la tension. Le cas extrême sur la plage étudiée est donc la force de 20 N.

Les deux voisins de 3,0 kΩ dans la série E12 du DT15 sont 2,7 et 3,3 kΩ. En gardant toutes les résistances en kilo-ohms dans le quotient, on obtient

$$
\begin{aligned}
V_{\mathrm{OUT}}(2{,}7\,\mathrm{k\Omega}) &\simeq 5\,\frac{2{,}7}{0{,}75+2{,}7}\,\mathrm{V} \\
V_{\mathrm{OUT}}(2{,}7\,\mathrm{k\Omega}) &\simeq 3{,}91\,\mathrm{V} \\
V_{\mathrm{OUT}}(3{,}3\,\mathrm{k\Omega}) &\simeq 5\,\frac{3{,}3}{0{,}75+3{,}3}\,\mathrm{V} \\
V_{\mathrm{OUT}}(3{,}3\,\mathrm{k\Omega}) &\simeq 4{,}07\,\mathrm{V}.
\end{aligned}
$$

**La plus grande valeur E12 admissible est 2,7 kΩ** pour les caractéristiques nominales. La dispersion des composants demanderait un contrôle supplémentaire si leurs tolérances étaient connues.

## 5.3 — Acquisition de la force souhaitée par l’opérateur

### Q36

> [!INDICATION]
> Commencer par dessiner le circuit au repos, les deux contacts ouverts. Chaque entrée doit posséder un chemin vers un potentiel défini. Fermer ensuite un seul bouton et vérifier que l’autre entrée ne change pas.

#### Solution

Sur DR5, le bouton « − » est dessiné à gauche et le bouton « + » à droite. Relier leurs bornes hautes au +5 V. Placer la jonction du bouton gauche et de R1 sur **PA1**. Placer la jonction du bouton droit et de R2 sur **PA0**. Relier les deux pieds des résistances à la masse commune.

```text
+5 V ── bouton « − » ──●──────── PA1
                       └── R1 (56 kΩ) ── masse

+5 V ── bouton « + » ──●──────── PA0
                       └── R2 (56 kΩ) ── masse
```

Les deux résistances de **56 kΩ** sont celles du DR5. Elles sont indépendantes de la résistance du pont de mesure du DT15. Au repos elles ramènent les entrées à 0 V. À l’appui, le contact relie directement l’entrée concernée au +5 V.

| Action | PA0 | PA1 |
|---|:---:|:---:|
| Aucune | 0 | 0 |
| « + » seul | 1 | 0 |
| « − » seul | 0 | 1 |
| Les deux | 1 | 1 |

> [!PIEGE]
> Si les fils de PA0 et de PA1 se croisent sur le dessin, ne pas dessiner de point à leur croisement. Une jonction commune ferait réagir les deux entrées à chaque appui.

## Bilan

- **Partir de la grandeur utile.** Le besoin au doigt donne l’effort de traction. Le développé du fil et son allongement donnent la course. Le pas de la vis transforme cette course en nombre de tours.
- **Contrôler la transmission par la puissance.** En remontant du crochet vers le moteur, on retrouve des puissances croissantes. Le rapport des poulies fixe les vitesses et les rendements corrigent les couples.
- **Lire le point de fonctionnement complet.** Le CXR 1741 fournit environ 6 800 tr/min à 3 mN·m. Le blocage conduit à un autre point de la courbe, utile pour le choix du pont et la prise d’origine.
- **Vérifier ce que mesure chaque signal.** L’aire sous le courant donne une charge, les impulsions une position relative et l’ordre des fronts un sens. La sortie du diviseur indique la force appliquée, les boutons définissent la consigne.
- **Tester les limites.** Les égalités aux seuils du CAN, la valeur E12 voisine, les poussoirs ouverts et la correspondance entre tours moteur et tours de vis sont des vérifications réutilisables sur d’autres systèmes motorisés.
