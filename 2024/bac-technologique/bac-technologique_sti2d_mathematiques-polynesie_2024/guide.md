# Bac technologique STI2D — Mathématiques — Polynésie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b543f1702dee82d760dc4efc04b03f569d21ff6#diff-3695e61fba86ce6927fd1bb763e03ce151762d6da29728776dcc95ff9c2922a5) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques dure trois heures et totalise 20 points. La calculatrice en mode examen actif ou le modèle sans mémoire de type collège est autorisé. Le document-réponse de la page 12 est à rendre pour l’exercice 4, Q9.

Les quatre exercices sont indépendants. Ils mobilisent les équations différentielles et les transferts thermiques, l’oxydoréduction, les nombres complexes et l’acoustique. Les questions de lecture de documents demandent de relier une mesure à une décision.

Les définitions et les premiers calculs permettent d’avancer rapidement. Réserver du temps pour la lecture des documents et la justification des choix techniques.

## Exercice 1 — Étude de l’évolution de la température d’un soda (4 points)

La température ambiante sert de repère pour interpréter l’équation différentielle et les courbes de réchauffement.

### Q1

> [!INDICATION]
> Distinguer le transfert au sein d’un solide, celui qui accompagne le mouvement d’un fluide et celui qui peut avoir lieu à travers le vide. Chercher un exemple pour chacun.

#### Solution

- La **conduction** transfère de l’énergie de proche en proche, sans déplacement macroscopique de matière. Elle se produit le long d’une cuillère métallique plongée dans un liquide chaud.
- La **convection** est liée au déplacement d’un fluide. Près d’un radiateur, l’air chauffé s’élève et emporte de l’énergie.
- Le **rayonnement** transfère l’énergie par ondes électromagnétiques, comme du Soleil à la Terre.

### Q2

> [!INDICATION]
> Chercher une température constante qui vérifie l’équation. Quelle est la dérivée d’une fonction constante ?

> [!INDICATION]
> Introduire l’écart entre la température du soda et celle de l’air. Écrire l’équation différentielle de cet écart, puis utiliser sa valeur à l’instant initial.

#### Solution

La dérivée d’une fonction constante est nulle. La constante de valeur 21 vérifie l’équation puisque

$$-\frac{21}{90}+\frac{7}{30}=0.$$

On pose $g(t)=f(t)-21$. Comme $g'$ est égale à $f'$, il reste

$$g'(t)=-\frac{1}{90}g(t).$$

Les solutions de $y'=ay$, avec $a$ constant, sont de la forme $K\mathrm e^{at}$.

Ici, $a=-\frac1{90}$ et $K$ est la valeur de $g$ à l’instant initial.

$$K=7-21.$$

Comme $f(t)=21+g(t)$, on obtient

$$\boxed{f(t)=21-14\mathrm e^{-t/90}.}$$

### Q3

> [!INDICATION]
> Examiner ce que devient l’exposant lorsque le temps augmente indéfiniment. Utiliser ensuite la limite de l’exponentielle correspondante.

#### Solution

Comme $-t/90$ tend vers $-\infty$, l’exponentielle tend vers zéro.

$$\boxed{\lim_{t\to+\infty}f(t)=21.}$$

**La température du soda tend vers les 21 °C de l’air ambiant.**

> [!PIEGE]
> À tout temps fini, le terme exponentiel est positif. La température du soda reste donc inférieure à celle de l’air.

### Q4

> [!INDICATION]
> Écrire l’équation qui traduit la température demandée et isoler l’exponentielle.

> [!INDICATION]
> Appliquer la fonction réciproque de l’exponentielle aux deux membres de l’équation obtenue. Garder la valeur exacte jusqu’au dernier calcul.

#### Solution

On remplace $f(t)$ par 20 dans l’expression obtenue à la Q2.

$$21-14\mathrm e^{-t/90}=20.$$

L’écart à la température ambiante est alors de 1 °C.

$$\mathrm e^{-t/90}=\frac{1}{14}.$$

Le membre de droite est positif. On peut donc prendre son logarithme népérien.

$$-\frac{t}{90}=\ln\!\left(\frac{1}{14}\right).$$

Comme $\ln(1/14)$ est l’opposé de $\ln(14)$, l’unique solution est

$$t=90\ln(14).$$

La valeur à la calculatrice est d’environ $237{,}52$ min. **Le soda atteint 20 °C environ 238 min après la première mesure.**

### Q5

> [!INDICATION]
> Comparer les conductivités à géométrie identique. Sur le document 2, repérer ensuite quelle courbe est la plus proche de la température ambiante à un même instant.

#### Solution

L’air, plus chaud que le soda, lui cède de l’énergie. À dimensions égales, la paroi en acier facilite ce transfert grâce à sa conductivité de $45{,}6\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$, contre $1{,}0\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$ pour la porcelaine.

Sur le document 2, $C_1$ est au-dessus de $C_2$ après le départ et se rapproche plus tôt de 21 °C. **La courbe $C_1$ correspond au gobelet en acier.**

## Exercice 2 — Protection cathodique par anode sacrificielle (6 points)

**Rappel de cours.** L’oxydation à l’anode libère des électrons. Le métal protégé joue le rôle de cathode, où ces électrons sont consommés par la réduction.

### Étude de l’oxydation du fer

### Q1

> [!INDICATION]
> Compter les électrons libérés dans la demi-équation du fer puis les électrons consommés dans celle du dioxygène.

> [!INDICATION]
> Multiplier l’une des demi-équations par le coefficient nécessaire pour pouvoir simplifier tous les électrons lors de l’addition.

#### Solution

Le fer libère deux électrons par atome et le dioxygène en consomme quatre par molécule. On double la demi-équation (a).

$$2\,\mathrm{Fe}_{(\mathrm{s})}\longrightarrow 2\,\mathrm{Fe}_{(\mathrm{aq})}^{2+}+4\,\mathrm e^{-}$$

La demi-équation (b) consomme les quatre électrons.

$$\mathrm O_{2(\mathrm{aq})}+2\,\mathrm{H_2O}_{(\ell)}+4\,\mathrm e^{-}\longrightarrow 4\,\mathrm{HO}_{(\mathrm{aq})}^{-}$$

Après addition membre à membre, les quatre électrons se simplifient.

$$\boxed{2\,\mathrm{Fe}_{(\mathrm{s})}+\mathrm O_{2(\mathrm{aq})}+2\,\mathrm{H_2O}_{(\ell)}\longrightarrow 2\,\mathrm{Fe}_{(\mathrm{aq})}^{2+}+4\,\mathrm{HO}_{(\mathrm{aq})}^{-}}$$

> [!METHODE]
> Vérifier la conservation des atomes et de la charge totale de part et d’autre de la flèche.

### Q2

> [!INDICATION]
> Relever les deux couleurs annotées sur la photographie et retrouver, dans le texte du document 4, l’indicateur responsable de chacune.

#### Solution

Le ferricyanure de potassium donne une **coloration bleue** en présence des **ions fer(II) $\mathrm{Fe}^{2+}$**, issus de l’oxydation du fer.

La phénolphtaléine donne une **coloration rose** en présence des **ions hydroxyde $\mathrm{HO}^{-}$**, produits par la réduction du dioxygène.

### Étude de l’oxydation du zinc

### Q3

> [!INDICATION]
> Dans les deux demi-équations de cette réaction, repérer où figurent le métal zinc et chacun des ions demandés. Raisonner à volume de solution constant.

#### Solution

Le métal est un réactif. **La masse du ruban de zinc diminue.** Les ions $\mathrm{Zn}^{2+}$ sont produits par l’oxydation du zinc et les ions $\mathrm{HO}^{-}$ par la réduction du dioxygène. **Leurs concentrations massiques augmentent** pour ce bilan, à volume de solution constant.

### Protection du fer par ajout de zinc

### Q4

> [!INDICATION]
> Prévoir un clou témoin et un clou soumis à la protection. Reprendre la solution indicatrice du document 4 pour comparer les deux montages.

> [!INDICATION]
> Reproduire le lien électrique du chauffe-eau avec les deux métaux disponibles. Garder identiques les autres conditions et le temps d’observation.

#### Solution

1. Placer un clou de fer seul dans une boîte de Pétri. Il sert de témoin.
2. Dans une deuxième boîte, serrer un ruban de zinc autour d’une partie d’un clou identique. Le contact métallique permet le passage des électrons.
3. Recouvrir les deux montages du même volume de solution S. Après un même temps d’observation, comparer les colorations et rechercher un dépôt blanc.

> [!METHODE]
> Un troisième montage, avec les deux métaux plongés dans la solution S en restant séparés, permet d’isoler l’effet du contact électrique.

### Q5

> [!INDICATION]
> Chercher un indice de l’oxydation du fer dans le témoin, puis un indice de la production d’ions zinc dans le montage protégé. Exploiter la réaction de précipitation indiquée dans l’énoncé.

#### Solution

Le bleu autour du clou témoin signale la formation d’ions $\mathrm{Fe}^{2+}$. **Sur le clou protégé, le bleu doit disparaître ou s’atténuer fortement**, signe que le fer s’oxyde moins.

Le précipité blanc se forme là où les ions zinc rencontrent les ions hydroxyde.

$$\mathrm{Zn}_{(\mathrm{aq})}^{2+}+2\,\mathrm{HO}_{(\mathrm{aq})}^{-}\longrightarrow \mathrm{Zn(OH)_2}_{(\mathrm{s})}$$

**Ce dépôt révèle l’oxydation du zinc** en ions $\mathrm{Zn}^{2+}$. Le rose peut aussi signaler la présence d’ions hydroxyde là où ils restent en solution.

### Protection du fer par anode sacrificielle de zinc dans le chauffe-eau

### Q6

> [!INDICATION]
> Isoler la durée dans la relation donnée. Convertir le courant en ampères pour que le quotient par une intensité donne une durée en heures à partir de la charge en ampères-heures.

#### Solution

Pour la capacité totale de l’anode, on isole la durée dans $Q=I\Delta t$.

$$\Delta t_{\mathrm{totale}}=\frac{Q}{I}.$$

On convertit l’intensité en ampères.

$$I=5{,}0\times10^{-3}\ \mathrm A.$$

$$\Delta t_{\mathrm{totale}}=\frac{9{,}0\times10^{2}}{5{,}0\times10^{-3}}\ \mathrm h.$$

$$\boxed{\Delta t_{\mathrm{totale}}=1{,}8\times10^{5}\ \mathrm h.}$$

On divise par le nombre d’heures dans une année de 365 jours. La durée totale est d’**environ 21 ans** à deux chiffres significatifs.

### Q7

> [!INDICATION]
> Repérer la fraction de zinc qui peut être consommée avant le remplacement conseillé. À intensité constante, utiliser la proportionnalité entre la charge débitée et la durée.

#### Solution

La quantité d’électricité débitée est proportionnelle à la quantité de zinc oxydée. Au seuil de remplacement de 50 %, la charge disponible et la durée à courant constant sont donc divisées par deux.

$$\Delta t_{50\,\%}=\frac{\Delta t_{\mathrm{totale}}}{2}.$$

$$\Delta t_{50\,\%}=9{,}0\times10^{4}\ \mathrm h.$$

On obtient **environ 10,3 ans** avec les valeurs du sujet. Ce résultat se situe légèrement au-dessus de la borne haute des 5 à 10 ans préconisés.

## Exercice 3 — Filtre et fonction de transfert (4 points)

À la coupure, on passe de la forme algébrique du transfert à sa forme exponentielle pour lire le module et l’argument et traiter la mise en cascade.

### Q1

> [!INDICATION]
> Calculer le produit de la résistance par la capacité. Dans l’expression de transfert, remplacer ensuite la pulsation par son expression littérale à la coupure.

> [!INDICATION]
> Utiliser le conjugué du dénominateur pour obtenir un dénominateur réel.

#### Solution

On calcule la pulsation de coupure avec $R=10^6\ \Omega$ et $C=10^{-6}\ \mathrm F$.

$$\omega_c=\frac{1}{RC}.$$

$$\omega_c=\frac{1}{10^6\times10^{-6}}\ \mathrm{rad}\cdot\mathrm{s}^{-1}.$$

$$\boxed{\omega_c=1\ \mathrm{rad}\cdot\mathrm{s}^{-1}.}$$

À la coupure, le produit $RC\omega_c$ vaut 1.

$$H(\omega_c)=\frac{1}{1+\mathrm i}.$$

On multiplie le numérateur et le dénominateur par $1-\mathrm i$. Le produit des conjugués vaut 2 puisque $\mathrm i^2=-1$.

$$H(\omega_c)=\frac{1-\mathrm i}{1-\mathrm i^2}.$$

$$\boxed{H(\omega_c)=\frac12-\frac12\mathrm i.}$$

### Q2

> [!INDICATION]
> Calculer le module à partir des parties réelle et imaginaire. Diviser ensuite le complexe par son module pour obtenir un point du cercle trigonométrique.

> [!INDICATION]
> Utiliser le signe de la partie réelle et celui de la partie imaginaire pour choisir le quadrant, puis reconnaître l’angle à partir du cosinus et du sinus.

#### Solution

La forme exponentielle d’un complexe non nul s’écrit $r\mathrm e^{\mathrm i\theta}$, où $r$ est son module et $\theta$ un argument. Le module est la distance de son point à l’origine.

$$r=\sqrt{\left(\frac{1}{2}\right)^2+\left(-\frac{1}{2}\right)^2}.$$

$$r=\frac{1}{\sqrt{2}}.$$

On divise la partie réelle et la partie imaginaire par $r$. On obtient respectivement le cosinus et le sinus d’un argument.

$$\cos\theta=\frac{\sqrt{2}}{2}.$$

$$\sin\theta=-\frac{\sqrt{2}}{2}.$$

Le point correspondant est dans le quatrième quadrant et on peut prendre $\theta=-\frac{\pi}{4}$.

$$\boxed{H(\omega_c)=\frac{1}{\sqrt{2}}\mathrm e^{-\mathrm i\pi/4}.}$$

### Q3

> [!INDICATION]
> Écrire le module comme une puissance de 2. Appliquer la propriété qui permet de sortir l’exposant d’un logarithme.

#### Solution

En écrivant le module sous la forme $2^{-1/2}$, on obtient le gain par un logarithme décimal.

$$G_{\mathrm{dB}}=20\log\bigl(2^{-1/2}\bigr).$$

Pour un réel $u>0$, on a $\log(u^\alpha)=\alpha\log(u)$. En appliquant cette propriété,

$$G_{\mathrm{dB}}=20\left(-\frac12\right)\log(2).$$

$$\boxed{G_{\mathrm{dB}}=-10\log(2).}$$

Ce gain vaut environ $-3{,}01\ \mathrm{dB}$. Son signe traduit une atténuation à la coupure.

### Q4

> [!INDICATION]
> Partir de la forme exponentielle de la Q2. Dans un produit de deux complexes, traiter séparément le produit des modules et la somme des arguments.

#### Solution

Les deux transferts sont identiques, d’où

$$H_T(\omega_c)=\left(\frac{1}{\sqrt 2}\mathrm e^{-\mathrm i\pi/4}\right)^2.$$

On élève le module au carré et on double l’argument.

$$H_T(\omega_c)=\frac12\mathrm e^{-\mathrm i\pi/2}.$$

**Le module est $\frac12$ et un argument de $H_T(\omega_c)$ est $-\frac{\pi}{2}$ rad.**

## Exercice 4 — Installation d’un piano (6 points)

Le chronogramme donne accès à la période et le spectre aux composantes en fréquence. Le niveau sonore sert ensuite à dimensionner l’isolation.

### Mise au diapason d’un piano

### Q1

> [!INDICATION]
> Compter le nombre de motifs complets sous la flèche annotée dans le document 5. Ramener la durée indiquée à celle d’un seul motif.

#### Solution

Une période est la durée d’un motif complet. On peut la repérer entre deux passages par zéro consécutifs avec une pente positive. Le document 5 donne $9{,}00\ \mathrm{ms}$ pour quatre motifs.

$$T\simeq \frac{9{,}00\ \mathrm{ms}}{4}.$$

$$\boxed{T\simeq 2{,}25\ \mathrm{ms}.}$$

> [!METHODE]
> Mesurer plusieurs périodes et prendre la moyenne réduit l’effet de l’incertitude sur la lecture des extrémités.

### Q2

> [!INDICATION]
> Convertir d’abord la durée d’un motif en secondes. Relier ensuite la durée d’un motif au nombre de motifs par seconde.

#### Solution

La fréquence est le nombre de périodes par seconde.

$$f=\frac{1}{T}.$$

$$T\simeq 2{,}25\times10^{-3}\ \mathrm s.$$

$$f\simeq \frac{1}{2{,}25\times10^{-3}}\ \mathrm{Hz}.$$

$$\boxed{f\simeq 444\ \mathrm{Hz}.}$$

Cette estimation graphique est proche des 440 Hz annoncés pour le diapason.

### Q3

> [!INDICATION]
> Regarder la grandeur portée en abscisse sur le document 7, puis la comparer à celle portée en abscisse sur les chronogrammes.

#### Solution

L’axe horizontal est gradué en hertz et l’axe vertical donne des niveaux en décibels. Le graphique est **le spectre en fréquence du son du piano**.

### Q4

> [!INDICATION]
> Rappeler combien de composantes fréquentielles possède un son pur. Examiner les pics du document 7.

#### Solution

Un son pur présente une seule composante sinusoïdale et donc un seul pic dans son spectre idéal. Ici, plusieurs composantes sont visibles, notamment aux fréquences indiquées de 436 Hz, 882 Hz et 1 213 Hz. **Le son émis par le piano est complexe.**

### Q5

> [!INDICATION]
> Sur le spectre, repérer le premier pic marqué associé à la note. Comparer sa fréquence à celle du La₃ de référence fournie dans l’énoncé.

#### Solution

Le premier pic marqué donne la **fréquence fondamentale de 436 Hz**. La note est légèrement trop grave, à 4 Hz sous les 440 Hz du diapason annoncés dans l’énoncé. **Il faut accorder le piano en augmentant la fréquence de son La₃ jusqu’à 440 Hz.**

### Q6

> [!INDICATION]
> Identifier ce qui fait qu’un son est grave ou aigu, puis ce qui permet de distinguer une même note jouée par deux instruments.

#### Solution

La **hauteur** est liée à la fréquence fondamentale. Plus cette fréquence est élevée, plus le son est aigu.

Le **timbre** distingue les sons de même hauteur, par exemple la même note jouée sur deux instruments. Il dépend des harmoniques et de leurs amplitudes relatives ainsi que de l’évolution temporelle du son, notamment de son attaque.

### Insonorisation de la pièce

### Q7

> [!INDICATION]
> Lire l’unité du niveau affiché dans le document 8. Retrouver le nom de l’appareil qui mesure cette grandeur.

#### Solution

Le **sonomètre** mesure le niveau sonore. Dans le document 8, il affiche $92{,}7\ \mathrm{dB}$ pour la mesure réalisée près du piano.

### Q8

> [!INDICATION]
> Prendre le niveau sonore de la mesure près du piano et la valeur de l’intensité de référence. Dans la formule donnée, calculer l’exposant avant d’évaluer la puissance de 10.

#### Solution

On applique la relation du sujet au niveau mesuré près du piano.

$$I_1=I_0\,10^{L_1/10}.$$

$$I_1=10^{-12}\times 10^{9{,}27}\ \mathrm{W}\cdot\mathrm{m}^{-2}.$$

On additionne les exposants dans le produit des puissances de 10.

$$I_1=10^{-2{,}73}\ \mathrm{W}\cdot\mathrm{m}^{-2}.$$

$$\boxed{I_1\simeq 1{,}86\times10^{-3}\ \mathrm{W}\cdot\mathrm{m}^{-2}.}$$

### Q9

> [!INDICATION]
> Repérer le sens des flèches par rapport à la cloison. Distinguer ce qui arrive sur la paroi, ce qui repart du même côté, ce qui traverse et ce qui se dissipe dans le matériau.

#### Solution

L’énergie incidente se répartit entre trois contributions.

$$E_{\text{incidente}}=E_{\text{réfléchie}}+E_{\text{absorbée}}+E_{\text{transmise}}.$$

Les quatre cases de l’annexe se complètent ainsi.

| Position sur le document-réponse | Énergie à inscrire |
| --- | --- |
| À gauche, flèche qui arrive sur la paroi | **Incidente** |
| En bas à gauche, flèche qui repart vers la pièce source | **Réfléchie** |
| Sous la paroi, flèche qui reste dans le matériau | **Absorbée** |
| À droite, flèche du côté de la pièce voisine | **Transmise** |

### Q10

> [!INDICATION]
> Relever le niveau cible d’une salle de séjour sur le document 9. Comparer cette valeur au niveau mesuré à proximité de la cloison, dans la pièce du piano.

#### Solution

L’indice $R$ mesure la baisse de niveau à travers la cloison.

$$L_{\text{sortie}}=L_{\text{entrée}}-R.$$

Le document 9 fixe la cible à 40 dB. Côté piano, on relève 87 dB à la cloison. En décibels, il faut donc

$$87-R\leqslant 40.$$

$$R_{\min}=87\ \mathrm{dB}-40\ \mathrm{dB}.$$

$$\boxed{R_{\min}=47\ \mathrm{dB}.}$$

> [!PIEGE]
> Associer chaque mesure à son lieu. Le niveau de 92,7 dB a servi au calcul d’intensité près du piano et le niveau de 87 dB sert au calcul d’affaiblissement à l’entrée de la cloison.

### Q11

> [!INDICATION]
> Dans le document 10, relever les types de cloisons qui satisfont le seuil de la Q10. Parmi ces possibilités, comparer leurs épaisseurs.

#### Solution

Les types 6 et 7 dépassent le seuil de 47 dB, avec 50 et 64 dB respectivement. Les types 1 à 5 plafonnent à 43 dB.

**On retient le type 6**, soit deux plaques BA13 de chaque côté de la laine minérale. Il est le plus mince des types admissibles, avec 12 cm contre 18 cm pour le type 7.

$$L_{\text{séjour}}=87\ \mathrm{dB}-50\ \mathrm{dB}.$$

$$\boxed{L_{\text{séjour}}=37\ \mathrm{dB}.}$$

Le séjour dispose ainsi d’une marge de 3 dB sous le niveau cible.

## Bilan

- Pour une évolution vers un équilibre, écrire l’équation de l’écart à cet équilibre. Utiliser un logarithme pour retrouver la date à laquelle une valeur intermédiaire est atteinte.
- Pour une réaction d’oxydoréduction, égaliser les nombres d’électrons, puis vérifier les atomes et la charge. Un témoin relie les produits observés à la présence du zinc.
- Pour les complexes, partir de la forme algébrique pour situer un argument, puis utiliser la forme exponentielle pour les produits.
- En acoustique, associer chaque grandeur à son document. Le chronogramme donne une période, le spectre une hauteur et un seuil en décibels fixe le critère d’isolation.
