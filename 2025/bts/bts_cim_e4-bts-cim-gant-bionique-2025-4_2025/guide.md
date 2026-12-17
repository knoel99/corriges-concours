# BTS CIM — Épreuve E4 — Gant bionique (2025) · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/df7a3fd0cd020b26a5e1cc3fa22cec521a305591#diff-af46a0509f58cb94859ba4ed852cc48c02c8bfb9694de42f90fcddfd80b0b137) |

## Présentation du sujet

Comment assister les cinq doigts d’une main pendant une journée de travail, avec un mécanisme assez compact pour être porté dans un harnais ? L’épreuve E4 de conception préliminaire d’un système microtechnique (4 h, coefficient 2) suit l’effort depuis le doigt jusqu’au moteur, puis étudie la batterie, les capteurs et la télécommande.

Le dossier de travail demandé (TD) conseille **20 min de lecture** pour situer les données dans le dossier technique (DT) et les tracés dans les documents réponses (DR). Il reste 220 min pour les 36 questions.

| Questions | Temps conseillé | Travail à mener |
|---|---:|---|
| Q1 à Q6 | 30 min | Choisir une fibre et séparer déplacement géométrique et allongement. |
| Q7 à Q21 | 100 min | Remonter de la translation du crochet au couple moteur, sélectionner les composants et compléter le dessin d’ensemble. |
| Q22 à Q24 | 20 min | Passer d’un cycle de courant à la capacité puis à l’encombrement. |
| Q25 à Q30 | 30 min | Compter les impulsions et commander le retour en butée. |
| Q31 à Q36 | 40 min | Construire l’affichage, dimensionner un pont diviseur et câbler deux entrées. |

La difficulté principale est de changer de grandeur au bon endroit. Le pas relie la course de l’écrou en millimètres au nombre de tours de la vis. Le rapport de transmission relie ensuite le nombre de tours de la vis à celui du moteur. **Réserver du temps au DR3** pour la Q21. Les Q1, Q11, Q22 à Q25 et Q36 restent accessibles indépendamment du dessin. Les données imposées en début de sous-partie permettent de reprendre les calculs après un blocage.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d’actionnement (force et course) des tendons au niveau des unités de traction

Le modèle porte sur un seul doigt. La course du crochet doit à la fois raccourcir le trajet du tendon dans le gant et absorber sa déformation élastique sous charge.

**Rappel de cours.** En traction simple, la contrainte est l’effort normal divisé par la section. La déformation relative est l’augmentation de longueur divisée par la longueur initiale. Dans le domaine élastique linéaire, la loi de Hooke lie les deux grandeurs par $\sigma=E\varepsilon$.

### Q1
> [!INDICATION]
> Repérer dans la fonction FP1 du DT4 la partie du corps à laquelle s’applique la force indiquée. Compter les unités indépendantes sur le DT6.

#### Solution

Les 75 N s’appliquent à la main entière. Les cinq tendons participent au serrage. En supposant l’effort également réparti, la somme des cinq efforts donne l’effort nominal de la main.

$$
F_{\mathrm{doigt}}=\frac{F_{\mathrm{main}}}{5}
$$

$$
\boxed{F_{\mathrm{doigt}}=15\,\mathrm{N}}
$$

La tolérance de ±5 % concerne la force de serrage spécifiée. On dimensionne ici au point nominal, repris au début du TD2.

### Q2
> [!INDICATION]
> Dans le formulaire de traction du DT8, garder la force, la longueur et le diamètre constants. Chercher la propriété qui fait varier la déformation.

#### Solution

En combinant la loi de Hooke avec la définition de la contrainte, on obtient

$$
\Delta L=\frac{FL}{ES}
$$

À géométrie identique et pour le même effort, le matériau qui s’allonge le moins est celui qui possède le plus grand module de Young. Le **polyéthylène haut module (HMPE)** atteint **116 GPa**. Les fibres de lin et le Kevlar, qui viennent ensuite, atteignent 80 GPa. Le HMPE minimise donc l’allongement du tendon.

> [!PIEGE]
> Un matériau peut se déformer beaucoup avant de rompre. Pour limiter un allongement en service, comparer les modules de Young. Pour vérifier une résistance, comparer les contraintes.

### Q3
> [!INDICATION]
> Calculer l’aire de la section droite en vérifiant si la cote donnée est un diamètre ou un rayon.

> [!INDICATION]
> Travailler en newtons et millimètres. Exprimer le module en mégapascals pour obtenir directement un allongement en millimètres.

#### Solution

Le diamètre vaut 0,5 mm, donc le rayon vaut 0,25 mm. La section droite est un disque.

$$
S=\frac{\pi d^2}{4}
$$

$$
S\simeq0{,}19635\,\mathrm{mm^2}
$$

On étudie les 1,4 m reliant le gant à l’unité de traction, soit 1 400 mm. Le module du HMPE vaut 116 000 MPa, soit 116 000 N/mm². En l’absence de frottement dans la gaine, l’effort normal est celui obtenu en Q1.

$$
\Delta L=\frac{F_{\mathrm{doigt}}L}{ES}
$$

$$
\Delta L\simeq\frac{15\times1\,400}{116\,000\times0{,}19635}\,\mathrm{mm}
$$

$$
\boxed{\Delta L\simeq0{,}92\,\mathrm{mm}}
$$

On perd donc un peu moins d’un millimètre de déplacement du crochet pour mettre le tendon en tension.

> [!METHODE]
> Le produit du module en N/mm² par la section en mm² donne des newtons. Le rapport $F/(ES)$ est donc sans dimension. Multiplié par $L$, il donne une longueur.

### Q4
> [!INDICATION]
> Suivre sur les deux vues du DR1 la ligne indiquée par la légende « Tendon artificiel ». Comment mesurer la partie qui change plusieurs fois de direction ?

#### Solution

À l’échelle 1/1, on peut reporter le tracé sur un fil souple puis mesurer ce fil à plat, ou additionner les longueurs de petits segments suivant la ligne verte. Les extrémités à prendre sont celles du tendon artificiel sur chaque vue du majeur XL.

| Configuration du DR1 | Mesure approchée du trajet |
|---|---:|
| Doigt déplié | 140 mm |
| Doigt plié | 55 mm |

La partie située dans le gant se raccourcit quand le doigt se ferme. L’unité doit tirer la longueur libérée.

$$
c_{\mathrm{gant}}=L_{\text{déplié}}-L_{\text{plié}}
$$

$$
\boxed{c_{\mathrm{gant}}\simeq85\,\mathrm{mm}}
$$

Les éléments de correction donnent 135 mm et 45 mm, soit 90 mm par différence. Les longueurs sont des estimations obtenues par lecture du dessin. La Q5 reprend les 90 mm pour retrouver la course du corrigé de référence.

> [!PIEGE]
> Une mesure à la règle sur une impression réduite fausserait les deux longueurs. La vue pliée impose aussi de suivre les coudes du tracé, car la distance en ligne droite entre les extrémités est très courte.

### Q5
> [!INDICATION]
> Imaginer un premier mouvement qui replie le doigt sans effort, puis un second qui tend la fibre. Appliquer la marge après avoir compté les deux déplacements.

#### Solution

Les deux déplacements consomment de la course dans le même sens. Une partie du déplacement du crochet sert à allonger le tendon sous charge.

$$
c_{\min}=1{,}5\,(c_{\mathrm{gant}}+\Delta L)
$$

Avec les 85 mm relevés sur le DR1 en Q4, la course majorée vaut environ 129 mm. Les 90 mm des éléments de correction donnent environ 136,4 mm. Pour ce second calcul, en réservant 1 mm entier à l’allongement, on obtient

$$
c_{\min,\mathrm{retenue}}=1{,}5\,(90+1)\,\mathrm{mm}
$$

$$
\boxed{c_{\min,\mathrm{retenue}}=136{,}5\,\mathrm{mm}}
$$

Les 150 mm du TD2 couvrent cette valeur avec 13,5 mm de marge supplémentaire.

### Q6
> [!INDICATION]
> Isoler le tendon entre le crochet et le doigt. Quel effet l’hypothèse sur le frottement a-t-elle sur les efforts aux deux extrémités ?

> [!INDICATION]
> Former la contrainte normale et convertir dans la même unité la valeur indiquée dans la colonne « Résistance à la traction » du DT8.

#### Solution

Le tendon en équilibre, sans frottement dans la gaine, transmet intégralement l’effort du crochet. La **force d’actionnement vaut 15 N**. Pour la section de la Q3,

$$
\sigma=\frac{F_{\mathrm{doigt}}}{S}
$$

$$
\sigma\simeq\frac{15}{0{,}19635}\,\mathrm{N/mm^2}
$$

$$
\boxed{\sigma\simeq76{,}4\,\mathrm{MPa}}
$$

Avec la section arrondie à 0,196 mm², on trouve 76,5 MPa. Le DT8 donne 3,6 GPa, soit 3 600 MPa, environ 47 fois la contrainte calculée.

**La vérification est favorable sous l’hypothèse des éléments de correction**, qui prennent cette résistance pour limite élastique. La résistance à la traction indiquée au DT8 ne permet pas, à elle seule, d’établir la valeur exacte de la limite élastique.

> [!METHODE]
> La contrainte dépend de la force et de l’aire. La longueur intervient dans l’allongement. Doubler la longueur du tendon à section et effort inchangés doublerait l’allongement et laisserait la contrainte inchangée.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d’actionnement (force et course) des tendons

Le moteur entraîne une courroie crantée, qui fait tourner une vis. L’écrou guidé en translation déplace le crochet. Pour dimensionner cette chaîne, on la remonte en partant de la force et de la vitesse demandées au crochet.

## 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

Le TD2 fixe la force à **15 N** et la course à **150 mm** pour toute cette étude. Le diamètre retenu pour la vis est 5 mm. Ces données permettent de poursuivre indépendamment des estimations du DR1.

### Q7
> [!INDICATION]
> Comparer les colonnes du DR1 aux avantages et inconvénients du DT8. Repérer notamment les risques d’usure et les défauts de rigidité.

> [!INDICATION]
> Une solution économique peut rester encombrante. Écarter les critères qui ne figurent pas dans la grille demandée.

#### Solution

Les croix du DR1 se déduisent des avantages décrits au DT8.

| Solution | Simplicité | Rendement | Fiabilité | Rigidité (réactivité) | Faible encombrement |
|---|:---:|:---:|:---:|:---:|:---:|
| Tambour d’enroulement | X | — | — | — | — |
| Pignon-crémaillère | X | — | — | — | — |
| Levier | X | — | X | — | — |
| Vis-écrou classique | X | — | — | X | X |
| **Vis-écrou à billes** | **X** | **X** | **X** | **X** | **X** |
| Moteur linéaire | X | — | X | X | — |
| Pignon et courroie d’entraînement | — | X | — | — | — |

Le levier devient encombrant pour une grande course. Le moteur linéaire limite l’usure, mais son encombrement pénalise l’intégration dans le harnais. La courroie seule est flexible. La rigidité de la vis classique figure au DT8, d’où la croix dans cette colonne laissée vide par les éléments de correction. Cette solution présente un mauvais rendement et un risque d’usure.

La **vis à billes** associe compacité et rigidité. Le roulement des billes réduit les pertes par frottement lors de la transformation de mouvement. Elle réunit les cinq critères, au prix d’un coût supérieur à celui de la vis classique.

> [!METHODE]
> Préciser la fonction que l’on compare. En Q7, il faut assurer directement la traction. En Q12, la courroie sert à transmettre une rotation entre deux arbres. Ces deux emplois n’imposent pas les mêmes contraintes.

### Q8
> [!INDICATION]
> Lire la ligne de la vis retenue au DT9, puis dérouler sur un plan une spire de l’hélice.

> [!INDICATION]
> Identifier les côtés opposé et adjacent à l’angle d’hélice. Quelle longueur parcourt-on sur le pourtour du cylindre en un tour ?

#### Solution

La désignation $d_0\times p$ indique d’abord le diamètre nominal, puis l’avance par tour de la vis choisie. La ligne $5\times2$ donne donc **un pas de 2 mm**.

Sur le développement d’un tour, le côté horizontal mesure $\pi D$ et la montée axiale vaut $p$. La pente de l’hélice est

$$
\tan\alpha=\frac{p}{\pi D}
$$

$$
\alpha=\arctan\left(\frac{2}{5\pi}\right)
$$

$$
\boxed{\alpha\simeq7{,}26^\circ}
$$

Le quotient est sans dimension puisque le pas et le diamètre sont tous deux en millimètres. On utilise le résultat en degrés pour la lecture du DT10.

### Q9
> [!INDICATION]
> Identifier sur le DT10 la famille de courbes qui correspond à la technologie retenue, puis choisir la courbe au facteur de frottement du TD2.

#### Solution

Dans la zone supérieure de l’abaque des vis à billes, on part de $7{,}26^\circ$ en abscisse. On monte verticalement jusqu’à la courbe intermédiaire repérée $\mu=0{,}005$, puis on lit l’ordonnée en projetant horizontalement vers l’axe de gauche. La lecture est entre 0,9 et 1, proche de

$$
\boxed{\eta_{\mathrm{vis}}\simeq0{,}95}
$$

On retient donc environ **95 % de rendement** pour la conversion du mouvement de rotation en translation.

> [!PIEGE]
> Les flèches déjà tracées sur l’abaque illustrent un exemple à 2° avec un autre facteur de frottement. Il faut refaire la lecture avec les données du gant.

### Q10
> [!INDICATION]
> Choisir le cas du DT10 en identifiant ce qui fournit la puissance et ce qui la reçoit.

> [!INDICATION]
> Sur un tour de vis, comparer le travail du couple à celui d’une force qui déplace l’écrou d’un pas.

#### Solution

Le moteur fournit un couple à la vis. L’écrou exerce une force sur le crochet. C’est le cas 1 du DT10. Sur un tour, le travail reçu par la vis vaut $2\pi C_{\mathrm{vis}}$ et le travail utile transmis à l’écrou vaut $Fp$.

$$
\eta_{\mathrm{vis}}=\frac{Fp}{2\pi C_{\mathrm{vis}}}
$$

On isole le couple. Le pas de 2 mm correspond à 0,002 m.

$$
C_{\mathrm{vis}}=\frac{Fp}{2\pi\eta_{\mathrm{vis}}}
$$

$$
C_{\mathrm{vis}}\simeq\frac{15\times0{,}002}{2\pi\times0{,}95}\,\mathrm{N\,m}
$$

$$
\boxed{C_{\mathrm{vis}}\simeq5{,}03\,\mathrm{mN\,m}}
$$

> [!METHODE]
> La formule du DT10 comporte le facteur 2 000 au dénominateur parce qu’elle prend le pas en millimètres et fournit le couple en N·m. Si l’on convertit déjà le pas en mètres, seul le facteur 2 devant $\pi$ subsiste.

### Q11
> [!INDICATION]
> Relever le temps maximal autorisé pour un serrage complet. Calculer d’abord la vitesse du crochet dans une unité compatible avec celle du pas.

> [!INDICATION]
> Déterminer combien de tours sont nécessaires pour parcourir toute la course. Répartir ces tours sur le temps disponible.

#### Solution

La fonction FP1 du DT4 accorde au plus 1,5 s pour effectuer la course de 150 mm. La vitesse moyenne minimale du crochet est donc

$$
v_{\min}=\frac{c}{t_{\max}}
$$

$$
\boxed{v_{\min}=100\,\mathrm{mm/s}}
$$

L’écrou avance de 2 mm par tour de vis. Il faut ainsi $150/2$, soit **75 tours de vis** pour la course. À raison de 100 mm par seconde, la vis effectue 50 tours par seconde. Avec la conversion en minutes,

$$
N_{\mathrm{vis}}=\frac{60v_{\min}}{p}
$$

$$
\boxed{N_{\mathrm{vis}}=3\,000\,\mathrm{tr/min}}
$$

On vérifie en sens inverse que 50 tours par seconde pendant 1,5 s donnent bien les 75 tours nécessaires.

## 2.2 — Détermination des grandeurs d’entraînement du moteur à partir de la transmission de puissance par poulies-courroie

**Rappel de cours.** La puissance en rotation vaut $P=C\omega$. Pour une vitesse en tr/min, on écrit $\omega=2\pi N/60$. Dans un rapport de puissances, les facteurs de conversion se simplifient si les deux vitesses ont la même unité.

### Q12
> [!INDICATION]
> Identifier les poulies menante et menée. Compter les dents de courroie qui passent sur chacune en une minute.

#### Solution

La poulie motrice de 21 dents fait avancer la courroie de 21 pas par tour. La poulie de vis nécessite 40 pas par tour. Les deux comptages de dents doivent coïncider.

$$
Z_m N_m=Z_v N_{\mathrm{vis}}
$$

On définit le rapport de transmission comme la vitesse de sortie divisée par la vitesse d’entrée.

$$
i=\frac{N_{\mathrm{vis}}}{N_m}
$$

$$
i=\frac{Z_m}{Z_v}
$$

Le quotient de 21 par 40 donne

$$
\boxed{i=0{,}525}
$$

La poulie de vis tourne moins vite que la poulie du moteur. La transmission est réductrice.

### Q13
> [!INDICATION]
> Reprendre la définition du rapport en Q12. Vérifier si la vitesse inconnue est au numérateur ou au dénominateur.

#### Solution

La vitesse de sortie est imposée à 3 000 tr/min. Pour calculer la vitesse du moteur, on divise la vitesse de la vis par le rapport.

$$
N_m=\frac{N_{\mathrm{vis}}}{i}
$$

$$
N_m=\frac{3\,000}{0{,}525}\,\mathrm{tr/min}
$$

On obtient environ 5 714,3 tr/min. Pour atteindre la vitesse minimale en retenant un nombre entier de tours par minute, on arrondit vers le haut à **5 715 tr/min**.

> [!PIEGE]
> Introduire le rendement dans ce rapport fausserait la vitesse. Tant que la courroie reste engrenée, le rapport des vitesses est fixé par les dentures. Les pertes interviennent dans le bilan des puissances.

### Q14
> [!INDICATION]
> Écrire le rendement comme le rapport de la puissance disponible sur la vis à celle fournie par le moteur. Faire apparaître le rapport calculé en Q12.

#### Solution

Le TD3 reprend le calcul avec un couple de vis de 5 mN·m. Le rendement de la transmission par courroie est de 0,95. D’après la formule de puissance en rotation,

$$
\eta_{\mathrm{courroie}}=\frac{C_{\mathrm{vis}}N_{\mathrm{vis}}}{C_mN_m}
$$

L’isolement de $C_m$ fait apparaître $i$.

$$
C_m=\frac{i C_{\mathrm{vis}}}{\eta_{\mathrm{courroie}}}
$$

$$
C_m=\frac{0{,}525\times5}{0{,}95}\,\mathrm{mN\,m}
$$

$$
\boxed{C_m\simeq2{,}76\,\mathrm{mN\,m}}
$$

Le moteur tourne plus vite que la vis et fournit un couple plus faible. Son couple reste légèrement supérieur aux 2,625 mN·m qui suffiraient dans une transmission sans pertes.

> [!PIEGE]
> Les deux rendements valent ici 0,95. Celui de la vis intervient déjà en Q10. Seul le rendement de la courroie intervient pour remonter du couple de vis au couple moteur.

## 2.3 — Choix de la motorisation et de sa commande

Pour le choix du moteur, le TD3 fixe de nouvelles valeurs de référence. Il faut au moins 6 200 tr/min sous 3 mN·m, à une tension d’au plus 15 V. La présélection sur catalogue précède la vérification sur la courbe en charge.

### Q15
> [!INDICATION]
> Le tableau du DT13 donne le couple de démarrage et la vitesse à vide. Réécrire les conseils du constructeur pour comparer directement les valeurs du catalogue à des seuils.

> [!INDICATION]
> Appliquer d’abord les trois tests du DR2. Comparer ensuite les dimensions des moteurs qui les satisfont simultanément.

#### Solution

Au point de référence, la condition $C_m<C_d/2$ exige un couple de démarrage supérieur au double du couple demandé.

$$
C_d>6\,\mathrm{mN\,m}
$$

Le constructeur souhaite aussi que $N>N_0/2$. Pour satisfaire ce test dès la vitesse minimale demandée de 6 200 tr/min, on retient le critère de présélection

$$
N_0<12\,400\,\mathrm{tr/min}
$$

Les quatre modèles sont alimentés sous 12 V, tension compatible avec la limite de 15 V. Le DR2 se complète en indiquant dans chaque cellule la décision et la valeur du DT13.

| Moteur Faulhaber | Tension | $C_d$ en mN·m | $N_0$ en tr/min |
|---|---|---|---|
| SR 1016 012 | Oui, 12 V | Non, 2,32 | Non, 14 100 |
| **CXR 1741** | Oui, 12 V | Oui, 27,9 | Oui, 7 600 |
| CR 2657 012 | Oui, 12 V | Oui, 278 | Oui, 6 300 |
| S/G 1624 012S | Oui, 12 V | Non, 4,23 | Non, 13 000 |

Les SR 1016 et S/G 1624 échouent sur le couple de démarrage. Les deux autres passent les trois tests de présélection. On estime ensuite la vitesse en charge à 3 mN·m en assimilant la caractéristique de chaque moteur à la droite reliant le point à vide, de vitesse $N_0$, au point de blocage, de couple $C_d$.

$$
N\simeq N_0\left(1-\frac{C_m}{C_d}\right)
$$

L’estimation donne environ 6 780 tr/min pour le CXR 1741 et 6 230 tr/min pour le CR 2657 012. Les deux valeurs dépassent 6 200 tr/min. Le CXR 1741 a un diamètre de 17 mm pour une longueur de 41 mm. Le CR 2657 012 mesure 26 mm de diamètre pour 57 mm de longueur. Pour les cinq unités du harnais, on choisit donc le **Faulhaber 1741U012CXR**, qui réduit les deux dimensions.

> [!PIEGE]
> La vitesse à vide se mesure lorsque le moteur n’entraîne aucune charge utile. Un contrôle sur cette seule valeur ne garantit pas que la vitesse restera suffisante une fois le tendon tendu. Les Q16 à Q18 vérifient le fonctionnement en charge.

### Q16
> [!INDICATION]
> Lire les légendes du DR2. Les quatre courbes ont la même abscisse, mais chacune a sa propre échelle verticale. Repérer la grandeur imposée et celle cherchée.

#### Solution

L’axe horizontal porte le couple en mN·m. Sur ce graphique, la vitesse est donnée par la **droite noire décroissante**. Placer l’abscisse 3 mN·m entre 0 et 5 et tracer une verticale. Marquer le point $P$ où elle rencontre cette droite. Le segment horizontal de $P$ vers l’axe noir de gauche fournit l’ordonnée.

```text
N (tr/min)
    │╲
    │ ╲
    │··● P
    │  ┊╲
    │  ┊ ╲
    └──┴────────── couple (mN·m)
    0  3
```

Le schéma indique la construction. La valeur numérique se lit sur le DR2 gradué.

### Q17
> [!INDICATION]
> Encadrer l’ordonnée du point entre deux graduations de l’échelle noire de gauche, puis estimer sa position dans cet intervalle.

#### Solution

L’horizontale du point de fonctionnement coupe l’axe des vitesses entre 6 000 et 7 000 tr/min, juste sous 7 000 tr/min. La lecture retenue à 3 mN·m est

$$
\boxed{N\simeq6\,850\,\mathrm{tr/min}}
$$

L’espacement des graduations justifie une lecture approchée.

### Q18
> [!INDICATION]
> Comparer la fréquence lue aux deux exigences de vitesse du TD3. Distinguer le seuil du bureau d’études et la recommandation du fabricant.

#### Solution

Le bureau d’études demande au moins 6 200 tr/min. On calcule la marge au couple demandé.

$$
\Delta N=N-N_{\min}
$$

$$
\Delta N\simeq650\,\mathrm{tr/min}
$$

Pour le CXR 1741, la moitié de la vitesse à vide de 7 600 tr/min vaut 3 800 tr/min. La lecture de 6 850 tr/min dépasse aussi ce second seuil. **Le moteur satisfait les deux conditions de vitesse.**

### Q19
> [!INDICATION]
> Un blocage correspond à une vitesse nulle. Repérer l’abscisse correspondante avant de changer de courbe.

> [!INDICATION]
> À cette même abscisse, passer sur la caractéristique du courant et lire l’échelle de même couleur.

#### Solution

L’arbre s’arrête à l’extrémité droite de la caractéristique de vitesse, pour un couple proche de 28 mN·m. Le point correspondant sur la droite rouge pointillée se projette sur l’échelle rouge, à environ **2,1 A** compte tenu de la précision du graphe.

On peut contrôler cette lecture. À l’arrêt, la force contre-électromotrice est nulle. Après le transitoire électrique et dans le modèle résistif du DT14, la tension de 12 V est appliquée à la résistance de l’induit de 5,8 Ω.

$$
I_{\max}=\frac{U_m}{R_{\mathrm{induit}}}
$$

$$
\boxed{I_{\max}\simeq2{,}07\,\mathrm{A}}
$$

> [!PIEGE]
> L’extrémité gauche de la courbe de vitesse correspond au moteur à vide. Le courant qu’il absorbe alors est faible. Le blocage se produit à l’autre extrémité.

### Q20
> [!INDICATION]
> Comparer chaque grandeur du moteur à la limite de même nature du DT16. Distinguer valeur de crête et valeur permanente.

#### Solution

Une unité de traction comprend un moteur et son circuit de puissance. On compare donc les valeurs pour un seul moteur à la fiche du DRV8800.

| Grandeur | Besoin | Limite du DRV8800 | Décision |
|---|---:|---:|---|
| Tension d’alimentation du moteur | 12 V | 36 V | Compatible |
| Courant de blocage | Environ 2,1 A | 2,8 A en crête | Compatible en crête |

**Le DRV8800 convient sur les deux critères demandés.** La marge d’environ 0,7 A porte sur la crête. La séquence de prise d’origine prévoit de commander l’arrêt dès que le blocage est détecté.

## 2.4 — Représentation des solutions constructives d’une unité de traction

**Rappel de cours.** La mise en position (MIP) est assurée par les surfaces de contact qui situent une pièce. Le maintien en position (MAP) conserve ces contacts sous l’action des efforts. Un guidage doit laisser libre la mobilité utile.

### Q21
> [!INDICATION]
> Distinguer sur le DR3 le groupe fixe, les pièces qui tournent et celles qui se déplacent en translation. Partir des deux roulements et des deux axes déjà tracés.

> [!INDICATION]
> Pour chaque assemblage, identifier le centrage, l’appui axial et le moyen de maintien. Examiner ce qui empêche l’écrou de tourner avec la vis.

> [!INDICATION]
> Utiliser la coupe C-C pour les arrêts axiaux et la vue de bout pour les passages de vis et l’alignement des poulies. Une coupe supplémentaire au droit du crochet peut lever une ambiguïté.

#### Solution

Voici une **solution constructive possible**. Sur le DR3 à l’échelle 2/1, conserver la vis et les roulements fournis. Dessiner le support avant à droite, prolongé sous le tube pour recevoir le moteur. Les vues de principe repèrent les pièces. Les nombres entre parenthèses indiquent les nombres de dents des poulies.

```text
Coupe C-C                            côté transmission à droite

             traction ←───── crochet
                                │
       ┌──────── profilé ─────┐ │ ┌────────────────────────┐
  [palier AR]════ vis 5 × 2 ═[écrou]═══════════════[palier AV]──(40)
       └───────────────────────────────────────────────────┤      ║
                                    [codeur][moteur]───────┤────(21)
                                                    support AV  courroie

Coupe I-I au droit du crochet             Vue côté courroie

                    crochet                      ╭───────╮
                       │                        ╱  40 d.  ╲
               ●─────┐ │ ┌─────●                │    ⊙    │  vis
               │  ┌────┴────┐  │  patin         ╲         ╱
               │  │   (⊙)   │  │  écrou          │       │
               │  └─────────┘  │                 │ 21 d. │
               ●───────────────●                 │   ⊙   │  moteur
                                                 ╰───────╯
          ●  canal de fixation du tube     ⊙  axe de rotation
```

**1. Guider la vis.** Usiner dans chaque support un logement cylindrique coaxial aux portées de vis. Reprendre l’ajustement Ø5 H7/p6 indiqué au DR3. Les bagues intérieures tournent avec la vis.

- Au palier avant, un épaulement et un flasque retiennent la bague extérieure. Un anneau d’arrêt côté tube et une entretoise prenant appui sur le moyeu de la poulie peuvent arrêter la bague intérieure. L’entretoise ne doit toucher que cette bague. Ce palier reprend la poussée axiale dans les deux sens.
- Au palier arrière, guider radialement la bague extérieure et prévoir un ajustement glissant ainsi qu’un jeu axial dans le logement. On évite de contraindre la distance entre les deux roulements lors du serrage des supports.

**2. Fixer les supports au corps.** En vue de bout, utiliser les quatre canaux ouverts aux angles du tube. Chaque support se centre par un emboîtement court adapté au profil intérieur et prend appui sur la face du tube. Des vis autotaraudeuses traversent les supports avec jeu et se vissent dans les canaux du profilé. Leur diamètre dépend des canaux et leur longueur doit ménager une prise suffisante dans le tube. Représenter une fixation en coupe locale, avec la tête en appui sur le support et le filetage engagé dans le tube. Côté avant, ménager le dégagement des poulies et de la courroie.

**3. Fixer le moteur.** Centrer le nez Ø6 du moteur dans un alésage du support avec un faible jeu de montage. La face avant du moteur vient en appui plan. Des vis traversantes dans le support se vissent dans les taraudages M1,6 du moteur sur le cercle Ø10 du DT14. La longueur engagée doit rester compatible avec la profondeur de 3,5 mm. Le boîtier reste fixe et l’arbre tourne librement.

**4. Transmettre la rotation.** Sur la vue de face, tracer la grande poulie en haut, la petite en bas et les deux brins tangents d’une courroie non croisée. En coupe, aligner les dentures dans un même plan et ménager les jeux avec le support.

| Emplacement | Pièce du DT11 | Maintien proposé |
|---|---|---|
| Arbre du moteur | 21 dents, alésage Ø2, référence 6A18M021DF3002 | Centrage sur l’arbre et collage de retenue du moyeu |
| Extrémité de la vis | 40 dents, alésage Ø3, référence 6A18M040DF3003 | Emmanchement Ø3 H7/p6 et appui axial |
| Entre les poulies | Courroie de 72 dents, pas 1 mm, largeur 3 mm | Denture tournée vers les poulies, guidage entre les flasques |

Le croquis de correction prévoit un emmanchement Ø2 H7/p6 sur le moteur. Or le DT14 cote l’arbre de 1,991 à 1,996 mm. L’alésage Ø2 H7 laisse donc du jeu sur l’arbre de série. Le collage de retenue proposé assure l’immobilisation axiale et la transmission du couple.

**5. Relier l’écrou au crochet.** Le DT9 donne pour la vis $5\times2$ un écrou cylindrique de longueur 14 mm et de diamètre extérieur Ø10 g6. Le loger dans un patin en deux parties solidaires du crochet. Deux joues reprennent les faces d’extrémité de l’écrou. Un ergot du patin engagé dans la rainure de largeur 2 mm et de longueur 8 mm empêche la rotation de l’écrou. Assembler les deux parties du patin par vis. En coupe I-I, faire apparaître le guidage latéral dans le profilé et le jeu de glissement à la sortie du crochet.

Les détails suivants complètent les vues de principe. BE désigne la bague extérieure, BI la bague intérieure.

```text
Arrêts axiaux des roulements                         côté poulies →
Palier arrière
   Support   │ jeu axial │  [BE]  │ jeu axial │   logement glissant
   Vis   ───────────────────[BI]────────────────   Ø5 H7/p6

Palier avant
   Support          épaulement│[BE]│flasque
   Vis   ───────────── anneau ─[BI]─ entretoise ─ poulie menée
                            Ø5 H7/p6              Ø3 H7/p6

Fixation d’un support (coupe par une vis d’angle)
   Extérieur │   support    │ profilé
      tête ■──── passage ───┼─/\/\/\/→ canal du tube
                  avec jeu  │ prise du filetage
                            ↑ faces en appui

Montage du moteur en coupe (vis de fixation ramenée dans le plan)
        moteur               support avant             transmission
   taraudage M1,6 ←────────── vis, passage libre
   face du moteur ┤├───────── face d’appui
          nez Ø6 ─┼────────── alésage de centrage
        arbre Ø2 ═╪══════════════════════════════════ poulie collée

Écrou et patin (coupe longitudinale)
                          crochet vissé au patin
                                   │
               patin ┌─────────────┴─────────────┐
           vis ──────┼── joue│[écrou Ø10]│joue ──┼──────
                     └───────────────────────────┘
                                 14 mm
```

En coupe I-I, dessiner l’ergot en prise avec la rainure de l’écrou, ainsi que le jeu de glissement entre le patin et les flancs du profilé. Le dessin complet du DR3 corrigé donne la disposition des trois vues. [Éléments de correction, page 6](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/18620/18620-elements-de-correction-e4-gant-bionique-2025.pdf#page=6)

**Contrôle du montage.** Quand la vis tourne, le patin ne peut pas tourner dans le profilé. L’écrou l’entraîne donc en translation. La fente et le volume intérieur doivent dégager le crochet et l’écrou sur 150 mm, y compris aux deux extrémités de la course.

> [!METHODE]
> Suivre l’effort du tendon jusqu’au tube. Il passe par le crochet, le patin, les faces de l’écrou, les billes, la vis et le palier fixe. Si une pièce peut se décaler librement dans ce trajet, il manque un arrêt ou un appui sur le dessin.

## Problématique 3 — Choisir la batterie en rapport avec l’autonomie indiquée dans le cahier des charges tout en minimisant l’encombrement

**Rappel de cours.** À courant constant, la charge fournie pendant une durée $\Delta t$ est $I\Delta t$. Elle s’exprime en coulombs si la durée est en secondes, en ampères-heures si la durée est en heures. L’aire sous un chronogramme de courant représente cette charge.

### Q22
> [!INDICATION]
> Découper le chronogramme du TD5 en rectangles. La largeur de chacun se déduit des instants de début et de fin du palier.

> [!INDICATION]
> Chercher le courant constant qui fournirait la même charge pendant tout le cycle.

#### Solution

Chaque phase contribue selon sa durée. Le courant est mesuré à la sortie de la batterie et inclut donc déjà les charges alimentées par celle-ci.

| Phase | Intervalle (s) | Durée (s) | Courant (A) | Charge (A·s) |
|---|---|---:|---:|---:|
| Attente | 0 à 10 | 10 | 0,10 | 1,0 |
| Déplacement et serrage | 10 à 11 | 1 | 2,6 | 2,6 |
| Maintien | 11 à 16 | 5 | 0,50 | 2,5 |
| Retour | 16 à 18 | 2 | 0,20 | 0,4 |
| **Cycle** | | **18** | | **6,5** |

Le courant moyen correspond à la charge totale divisée par la durée totale.

$$
\langle I\rangle=\frac{\sum_k I_k\Delta t_k}{T}
$$

$$
\langle I\rangle=\frac{6{,}5}{18}\,\mathrm{A}
$$

$$
\boxed{\langle I\rangle\simeq0{,}36\,\mathrm{A}}
$$

> [!PIEGE]
> La moyenne arithmétique des quatre intensités accorderait autant de poids à la seconde de serrage qu’aux dix secondes d’attente. Le tableau montre aussi que le maintien consomme presque autant de charge que le serrage.

### Q23
> [!INDICATION]
> Repérer la fonction FC5 et sa borne supérieure. Relire la phrase qui suit la Q22 pour choisir le courant de dimensionnement.

#### Solution

Le DT5 prévoit une autonomie de 6 à 8 h suivant l’utilisation. La durée à couvrir est donc de **8 h**. Les essais menés sur plusieurs modes conduisent les techniciens à retenir une moyenne de 0,40 A pour dimensionner la batterie.

$$
Q=I_{\mathrm{retenu}}\,t_{\max}
$$

$$
Q=0{,}40\times8\,\mathrm{A\,h}
$$

$$
\boxed{Q=3{,}2\,\mathrm{A\,h}}
$$

Cette valeur est une quantité d’électricité. La tension interviendrait si l’on voulait évaluer l’énergie en wattheures.

### Q24
> [!INDICATION]
> Vérifier la technologie, la tension et la capacité des trois modèles. Une fois ces tests effectués, quelle grandeur permet de comparer leur encombrement global ?

#### Solution

Les trois batteries du DT13 sont de type lithium-ion et ont une tension nominale de 14,4 V, compatible avec les 15 V maximum de FC5. Chacune fournit au moins 3,2 A·h. Il faut donc comparer les volumes des enveloppes rectangulaires. Avec les dimensions en millimètres, le volume en centimètres cubes vaut

$$
V=\frac{L\,l\,h}{1\,000}
$$

| Modèle | Capacité (A·h) | Dimensions (mm) | Volume (cm³) |
|---|---:|---|---:|
| RRC2024 | 6,60 | 167 × 107 × 21 | 375,25 |
| RRC2054-2 | 6,90 | 150 × 77 × 22 | 254,10 |
| **RRC2054** | **3,45** | **85 × 77 × 22** | **143,99** |

La **RRC2054** occupe environ 144 cm³. Sa capacité de 3,45 A·h dépasse de 0,25 A·h le besoin. Si l’on suppose sa capacité nominale entièrement disponible, la durée correspondante est

$$
t_{\mathrm{th}}=\frac{Q_{\mathrm{nom}}}{I_{\mathrm{retenu}}}
$$

$$
t_{\mathrm{th}}\simeq8{,}6\,\mathrm{h}
$$

Elle couvre ainsi les 8 h visées avec le plus petit volume.

> [!METHODE]
> Sur un catalogue, éliminer d’abord les composants qui échouent à une exigence. Classer ensuite les autres selon le critère à optimiser.

## Problématique 4 — Valider le choix des composants de la chaîne d’information pour capter la position des tendons

Chaque moteur reçoit un codeur incrémental. On compte ses impulsions pour connaître le déplacement et on observe le décalage entre ses deux voies pour connaître le sens. À la mise sous tension, une prise d’origine permet de rattacher ce comptage à une position connue du mécanisme.

## 4.1 — Validation du choix du capteur de position

### Q25
> [!INDICATION]
> Diviser un tour complet en intervalles de même amplitude angulaire. Traduire l’exigence de résolution en une condition sur la largeur de chaque intervalle.

> [!INDICATION]
> Parmi les versions du DT14, comparer le pas angulaire de deux modèles qui encadrent la valeur recherchée. Compter les impulsions sur une seule voie.

#### Solution

Un tour représente 360°. Avec $k$ impulsions par tour et par voie, le pas angulaire est

$$
\Delta\theta=\frac{360^\circ}{k}
$$

Pour distinguer un déplacement de 1°, il faut que le pas angulaire soit au plus égal à 1°. Le nombre d’impulsions par tour doit donc vérifier

$$
k\geq360
$$

Les versions à 64, 128 ou 256 impulsions par tour ont un pas trop grand. Par exemple, avec 256 impulsions on obtient environ 1,41°. La première valeur disponible qui satisfait l’exigence est **512 impulsions par tour**, pour le **codeur IE2-512**.

$$
\boxed{\Delta\theta\simeq0{,}703^\circ}
$$

La version à 1 024 impulsions conviendrait aussi, mais la résolution de la version à 512 suffit.

### Q26
> [!INDICATION]
> Repérer l’arbre sur lequel est monté le codeur. Relever le nombre de tours de cet arbre donné dans la question et identifier la voie à compter.

#### Solution

La Q26 donne explicitement 155 tours **du moteur** pour la course complète de 75 tours de vis. Chaque tour moteur produit 512 impulsions sur A et autant sur B. Pour une seule voie,

$$
n_{\mathrm{imp}}=n_{\mathrm{mot}}\,k
$$

$$
n_{\mathrm{imp}}=155\times512
$$

$$
\boxed{n_{\mathrm{imp}}=79\,360\ \text{impulsions par voie}}
$$

**Contrôle de cohérence.** Le rapport des poulies obtenu en Q12 donnerait un autre nombre de tours. Avec les dentures de 21 et 40 dents,

$$
n_{\mathrm{mot}}=\frac{n_{\mathrm{vis}}}{i}
$$

$$
n_{\mathrm{mot}}\simeq142{,}86\ \text{tours pour 75 tours de vis}
$$

On conserve **79 360 impulsions** pour la Q26. L’étalonnage d’une unité réelle nécessiterait de vérifier la réduction mécanique.

> [!PIEGE]
> Compter les fronts montants d’une seule voie donne une impulsion par période. Compter les deux fronts de chaque voie conduirait à quatre événements par période. L’énoncé demande les impulsions produites sur A ou sur B.

## 4.2 — Prise d’origine du système

**Rappel de cours.** Les signaux A et B sont décalés d’environ un quart de période. Inverser la rotation inverse l’ordre de leurs transitions. Le pont en H applique une tension de l’un ou l’autre signe au moteur et peut aussi assurer son freinage.

### Q27
> [!INDICATION]
> Choisir deux fronts de même nature, par exemple deux fronts descendants voisins, loin du changement de phase. Les lire de gauche à droite et comparer leur ordre aux dessins du DT14.

#### Solution

Au retour, le premier front descendant de B se produit avant celui de A. Au serrage, on observe l’ordre inverse. Le DT14 associe ces deux avances de phase à deux sens de rotation, avec la convention de vue du constructeur.

| Phase du DR4 | Tension | Ordre des fronts de même nature | Sens selon le DT14 |
|---|---|---|---|
| 1. Retour à l’origine | $U_m<0$ | B précède A | **Antihoraire** |
| 2. Arrêt | $U_m=0$ | A et B restent fixes | **Immobile** |
| 3. Serrage | $U_m>0$ | A précède B | **Horaire** |

L’ordre change avec le sens de rotation. Au milieu du chronogramme, le moteur reste arrêté.

### Q28
> [!INDICATION]
> Sélectionner dans la table du DT16 les deux lignes donnant les polarités recherchées. Pour la phase centrale, retrouver l’opération de freinage prescrite dans le cycle de mise sous tension.

> [!INDICATION]
> Comparer ce que deviennent les bornes du moteur dans les états de veille et de freinage. Reporter les quatre entrées dans l’ordre du DR4.

#### Solution

Le circuit reste éveillé pendant toute la séquence. Pour le retour et le serrage, ENABLE valide la commande et PHASE sélectionne la polarité. Entre ces deux mouvements, la ligne « Freinage lent ou arrêt » impose une tension nulle par mise en court-circuit du moteur.

| Entrée du DRV8800 | 1. Retour | 2. Freinage lent | 3. Serrage |
|---|:---:|:---:|:---:|
| PHASE | 0 | X | 1 |
| ENABLE | 1 | 0 | 1 |
| MODE | X | 1 | X |
| nSLEEP | 1 | 1 | 1 |

**X signifie que l’entrée peut prendre 0 ou 1** dans la ligne considérée. Avec MODE fixé à 1 pendant les trois phases, il suffit de changer ENABLE et PHASE. La dernière ligne du DT16 comporte une coquille. Le fabricant indique MODE à 0 pour le freinage rapide dans les deux sens. [Fiche du DRV8800, tableau 8-1](https://www.ti.com/lit/ds/symlink/drv8800.pdf#page=14)

> [!PIEGE]
> Si nSLEEP passe à 0, les sorties deviennent à haute impédance. Le moteur est alors déconnecté. Le freinage lent demandé exige au contraire un chemin fermé pour le courant du moteur.

### Q29
> [!INDICATION]
> Que devient le nombre de transitions observées pendant une même durée quand le rotor cesse de tourner ? Chercher un critère qui reste valable quelle que soit la dernière position du codeur.

#### Solution

Tant que le moteur tourne, les niveaux de A et de B changent. En butée, les signaux conservent leur dernier état. Sur le DR4, les deux valent 1 pendant l’arrêt, mais l’état final dépend de l’angle d’arrêt du rotor.

On détecte donc **l’absence prolongée de fronts sur A et B alors que le retour est encore commandé**. Chaque transition réarme une temporisation. Si elle expire, le contrôleur reconnaît le blocage, commande le freinage lent et prend cette position pour origine dans le cycle décrit.

> [!METHODE]
> La durée de surveillance doit dépasser l’intervalle maximal attendu entre deux transitions pendant un retour normal. Un simple état logique lu à un instant donné ne permet pas de distinguer une butée d’un palier du signal.

### Q30
> [!INDICATION]
> Repérer sur le schéma du DRV8800 le composant relié entre SENSE et la masse. Relier la grandeur mesurée au comportement d’un moteur à courant continu immobilisé sous tension.

#### Solution

Pendant la phase alimentée, le courant traverse la résistance de mesure $R_{\mathrm{SENSE}}$ vers la masse pour les deux polarités de la tension moteur. La tension mesurée donne la valeur absolue du courant orienté $I_m$.

$$
U_{\mathrm{SENSE}}=R_{\mathrm{SENSE}}\,|I_m|
$$

Le couple électromagnétique est proportionnel au courant. Lorsque la vitesse tombe à zéro, la force contre-électromotrice s’annule. Sous tension maintenue, le courant tend alors vers le courant de blocage de la Q19.

On peut **détecter une surintensité persistante** en comparant la tension de mesure à un seuil après la phase de démarrage. La persistance du dépassement permet de distinguer le blocage du bref appel de courant au démarrage.

## Problématique 5 — Proposer une interface homme-machine (I.H.M.) pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2 (DT4/16)

Trois informations circulent dans cette partie. La commande lit un nombre issu du convertisseur analogique-numérique (CAN) pour afficher la charge. Elle mesure une tension pour estimer la force et lit deux entrées logiques pour modifier la consigne choisie par l’utilisateur.

## 5.1 — Visualisation du niveau de batterie

### Q31
> [!INDICATION]
> Associer à chaque taux de charge du TD7 son code de conversion. Observer le premier losange déjà complété sur le DR4 et suivre sa branche « non ».

> [!INDICATION]
> À chaque réponse négative, tester le seuil suivant. Prévoir une issue lorsque tous les tests sont faux et vérifier le traitement des égalités.

#### Solution

Le code du CAN augmente avec le taux de charge. Les quatre limites utiles sont celles de 80 %, 60 %, 40 % et 20 %. À 100 %, le code 859 relève déjà du premier cas. Sur le DR4, chaque branche « oui » écrit la valeur dans le port puis rejoint la fin. Les branches « non » conduisent au test suivant, jusqu’au dernier cas.

On écrit les valeurs du port en décimal, conformément aux combinaisons de DEL demandées dans le TD7. Ainsi, 15 vaut 01111 en binaire pour les quatre DEL blanches et 16 vaut 10000 pour la DEL rouge seule.

```text
Début
    Lire NCAN
    Si NCAN > 828 alors
        PORTB ← 15
    Sinon si NCAN > 796 alors
        PORTB ← 7
    Sinon si NCAN > 767 alors
        PORTB ← 3
    Sinon si NCAN > 736 alors
        PORTB ← 1
    Sinon
        PORTB ← 16
    Fin si
Fin
```

| Codes entiers du CAN | DEL blanches allumées | DEL rouge |
|---|---:|---|
| 829 et plus | 4 | Éteinte |
| 797 à 828 | 3 | Éteinte |
| 768 à 796 | 2 | Éteinte |
| 737 à 767 | 1 | Éteinte |
| 736 et moins | 0 | Allumée |

Le TD7 ne traite pas les égalités aux seuils. Les comparaisons strictes du DR4 placent **chaque égalité dans le palier inférieur**. Ainsi, le code 736 allume la DEL rouge.

> [!METHODE]
> Tester chaque frontière avec deux entiers voisins. Par exemple, 796 échoue au deuxième test et valide le troisième. Avec 797, le deuxième test réussit déjà. Cette vérification permet de repérer un seuil sauté ou une confusion entre « supérieur » et « supérieur ou égal ».

## 5.2 — Acquisition de la force de serrage

Le capteur résistif FSR transforme l’effort appliqué en variation de résistance. La mesure utilise un diviseur de tension suivi d’un amplificateur monté en suiveur. Le TD8 retient 20 N sur un doigt pour dimensionner cette interface avec une marge.

### Q32
> [!INDICATION]
> Sur le DT15, identifier les graduations principales de chaque axe et vérifier l’unité de l’ordonnée avant de convertir la lecture.

#### Solution

Le graphe donne la résistance du capteur pour une force appliquée sur 1 cm². Les deux échelles sont logarithmiques. Entre 10 et 100 N, la première graduation secondaire après 10 correspond à 20 N. On monte jusqu’à la courbe puis on projette horizontalement vers l’axe des résistances.

Le point se situe sous 1 kΩ, entre 0,7 et 0,8 kΩ. On retient environ 0,75 kΩ, soit

$$
\boxed{R\simeq750\,\Omega}
$$

> [!PIEGE]
> Les 15 N de la Q1 concernent l’effort nominal du tendon. Pour le capteur, utiliser la force maximale de 20 N demandée au TD8.

### Q33
> [!INDICATION]
> Identifier la résistance comprise entre l’entrée non inverseuse et la masse. Suivre le courant depuis l’alimentation lorsque l’entrée de l’amplificateur ne prélève rien.

#### Solution

Le DT15 place le capteur $R$ du côté de l’alimentation et $R_1$ du côté de la masse. Le courant d’entrée de l’amplificateur est supposé nul. Le même courant traverse donc les deux résistances en série.

$$
I=\frac{V_{\mathrm{dd}}}{R+R_1}
$$

Le potentiel de l’entrée non inverseuse est la chute de tension entre le point milieu et la masse.

$$
V_+=R_1 I
$$

En remplaçant le courant par son expression,

$$
\boxed{V_+=V_{\mathrm{dd}}\frac{R_1}{R+R_1}}
$$

> [!METHODE]
> Vérifier la formule en imaginant que le capteur devient très résistant. Le courant devient presque nul et la tension aux bornes de la résistance reliée à la masse tend vers zéro. La formule doit reproduire ce comportement.

### Q34
> [!INDICATION]
> Examiner la liaison entre la sortie et l’entrée inverseuse du suiveur. Partir de la relation du constructeur, multiplier par le dénominateur et regrouper les termes en résistance inconnue.

#### Solution

**Rappel de cours.** Dans un montage suiveur idéal en régime linéaire, la sortie recopie la tension d’entrée. La contre-réaction directe impose ici $V_{\mathrm{OUT}}=V_+$.

La relation obtenue en Q33 donne successivement

$$
V_{\mathrm{OUT}}(R+R_1)=V_{\mathrm{dd}}R_1
$$

$$
V_{\mathrm{OUT}}R=(V_{\mathrm{dd}}-V_{\mathrm{OUT}})R_1
$$

$$
R_1=\frac{V_{\mathrm{OUT}}R}{V_{\mathrm{dd}}-V_{\mathrm{OUT}}}
$$

Le schéma est alimenté sous 5 V. À 20 N, on veut 4 V en sortie et le capteur vaut environ 750 Ω.

$$
R_1=\frac{4\times750}{5-4}\,\Omega
$$

$$
\boxed{R_1=3\,000\,\Omega}
$$

La branche inférieure représente bien quatre cinquièmes de la résistance totale. La sortie reproduit donc quatre cinquièmes des 5 V d’alimentation.

### Q35
> [!INDICATION]
> Encadrer la résistance calculée par ses deux voisines de la série E12. Déterminer dans quel sens varie la sortie quand la résistance du bas augmente.

> [!INDICATION]
> Comparer les tensions obtenues à la force maximale en portant une attention particulière au sens de la contrainte sur la tension.

#### Solution

Quand l’effort augmente, la résistance du FSR diminue. La tension augmente donc jusqu’à sa valeur maximale à 20 N. À cette force, pour $R$ fixée, augmenter $R_1$ augmente la fraction de la tension disponible au point milieu.

On encadre 3 000 Ω par 2 700 et 3 300 Ω dans la série E12. On applique la relation du DT15 aux deux valeurs possibles.

| Valeur nominale | Calcul à 20 N | Tension obtenue | Décision |
|---|---|---:|---|
| 2,7 kΩ | $5\times2\,700/(750+2\,700)$ | 3,91 V | Conforme |
| 3,3 kΩ | $5\times3\,300/(750+3\,300)$ | 4,07 V | Dépassement |

La plus grande résistance normalisée respectant la limite de 4 V, avec les valeurs nominales du sujet, est donc

$$
\boxed{R_1=2{,}7\,\mathrm{k}\Omega}
$$

> [!PIEGE]
> Les deux valeurs sont à égale distance de 3 000 Ω. La contrainte porte sur une tension maximale. Le calcul des deux tensions permet de trancher sans ambiguïté.

## 5.3 — Acquisition de la force souhaitée par l’opérateur

### Q36
> [!INDICATION]
> Examiner séparément un bouton ouvert et un bouton fermé. Quel composant impose un potentiel à l’entrée lorsque le contact est ouvert ?

> [!INDICATION]
> Dessiner les deux branches indépendamment. Vérifier ensuite les noms des entrées et des boutons sur le TD8, car les deux colonnes de composants du DR5 sont dans un ordre précis.

#### Solution

Le niveau logique 0 au repos exige une **résistance de rappel à la masse** par entrée. L’appui doit relier directement l’entrée au +5 V. Sur le DR5, le poussoir « − » est au-dessus de R1, à gauche, et le poussoir « + » au-dessus de R2, à droite.

```text
+5 V ── poussoir « + » ──●── PA0
                         │
                     R2  56 kΩ
                         │
                        0 V

+5 V ── poussoir « − » ──●── PA1
                         │
                     R1  56 kΩ
                         │
                        0 V
```

Les deux branches partagent l’alimentation et la masse. Les points milieux restent distincts. Relier **PA0 au bouton « + »** et **PA1 au bouton « − »**. Sur le DR5, laisser les croisements de fils sans point de jonction entre ces deux voies.

| Action | PA0 | PA1 |
|---|:---:|:---:|
| Aucun appui | 0 | 0 |
| Appui sur « + » seul | 1 | 0 |
| Appui sur « − » seul | 0 | 1 |
| Appui simultané | 1 | 1 |

Au repos, chaque résistance fixe son entrée à 0 V. Pendant l’appui, le contact fermé fixe l’entrée à 5 V et la résistance limite le courant vers la masse. Les deux résistances de 56 kΩ du DR5 appartiennent au circuit des poussoirs, distinct du pont de mesure du capteur.

## Bilan

**Du doigt au moteur**, décomposer la course en déplacement géométrique et allongement. L’avance par tour donne la vitesse de la vis. Les dentures donnent le rapport des vitesses. Le bilan de puissance donne ensuite le couple à fournir. Une vérification utile consiste à repartir des 3 000 tr/min de la vis pour retrouver les 150 mm en 1,5 s.

**Du cycle à l’autonomie**, pondérer chaque courant par sa durée. La moyenne du cycle étudié vaut environ 0,36 A. Les essais imposent ensuite 0,40 A, soit 3,2 A·h pour 8 h. Le choix de la RRC2054 dépend à la fois de cette capacité et du volume disponible.

**Du signal à la décision**, identifier ce que mesure chaque dispositif. Le nombre d’impulsions donne une variation de position, l’ordre des fronts donne le sens et leur disparition sous commande permet de repérer la butée. Pour l’interface, vérifier les égalités aux seuils du CAN, la tension à la force maximale et l’état au repos des poussoirs.

Pour s’entraîner sur un autre système à vis, refaire les Q11 à Q14 avec un pas plus grand à force et vitesse de translation inchangées. La vis tournera moins vite et demandera plus de couple à rendement identique. Ce contrôle relie directement les résultats de cinématique au bilan de puissance.
