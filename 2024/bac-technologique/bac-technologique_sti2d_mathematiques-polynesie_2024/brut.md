# Bac technologique STI2D — Mathématiques — Polynésie 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b543f1702dee82d760dc4efc04b03f569d21ff6#diff-37175cf58855768c788bd0797e67233152ef4986543150ff96b2411529db5bec) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques dure trois heures. Elle comporte quatre exercices portant sur les transferts thermiques et les équations différentielles, la corrosion et sa prévention, les nombres complexes appliqués à un filtre RC, puis l’acoustique. La calculatrice est autorisée dans les conditions de l’énoncé. Le document-réponse de la page 12 est à rendre avec la copie.

## Exercice 1 — Étude de l’évolution de la température d’un soda (4 points)

### Q1

#### Solution

- La **conduction** est un transfert thermique sans déplacement macroscopique de matière, par exemple le long d’une cuillère métallique plongée dans un liquide chaud.
- La **convection** est un transfert thermique lié au mouvement d’un fluide, par exemple l’air qui s’échauffe au voisinage d’un radiateur et s’élève.
- Le **rayonnement** est un transfert par ondes électromagnétiques, par exemple l’énergie reçue du Soleil à travers le vide.

### Q2

#### Solution

La fonction constante de valeur 21 est solution de l’équation, car $-\frac{21}{90}+\frac{7}{30}=0$. Posons $g(t)=f(t)-21$. Alors

$$g'(t)=-\frac{1}{90}g(t).$$

Il existe donc une constante $K$ telle que $g(t)=K\mathrm e^{-t/90}$. La condition initiale donne $K=7-21$. Pour tout $t\geqslant 0$, on obtient

$$\boxed{f(t)=21-14\mathrm e^{-t/90}.}$$

### Q3

#### Solution

Lorsque $t$ tend vers $+\infty$, le terme $\mathrm e^{-t/90}$ tend vers zéro. Ainsi,

$$\boxed{\lim_{t\to+\infty} f(t)=21.}$$

**La température du soda se rapproche de la température ambiante de 21 °C.**

### Q4

#### Solution

L’équation $f(t)=20$ se ramène à

$$\mathrm e^{-t/90}=\frac{1}{14}.$$

En prenant le logarithme népérien, on obtient l’unique solution positive

$$t=90\ln(14).$$

Le résultat arrondi à la minute est **238 min après la première mesure**.

### Q5

#### Solution

À dimensions égales, la paroi en acier, de conductivité thermique $45{,}6\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$, conduit mieux la chaleur que la paroi en porcelaine, de conductivité $1{,}0\ \mathrm{W}\cdot\mathrm{m}^{-1}\cdot\mathrm{K}^{-1}$. Le soda, initialement plus froid que l’air, se réchauffe donc plus vite dans l’acier. Sur le document 2, la courbe qui se rapproche le plus rapidement de 21 °C est **$C_1$, la courbe du gobelet en acier**.

## Exercice 2 — Protection cathodique par anode sacrificielle (6 points)

### Étude de l’oxydation du fer

### Q1

#### Solution

L’oxydation de deux atomes de fer libère les quatre électrons consommés par la réduction du dioxygène.

$$2\,\mathrm{Fe}_{(\mathrm{s})}\longrightarrow 2\,\mathrm{Fe}_{(\mathrm{aq})}^{2+}+4\,\mathrm e^{-}$$

$$\mathrm O_{2(\mathrm{aq})}+2\,\mathrm{H_2O}_{(\ell)}+4\,\mathrm e^{-}\longrightarrow 4\,\mathrm{HO}_{(\mathrm{aq})}^{-}$$

On additionne ces demi-équations et on simplifie les électrons.

$$\boxed{2\,\mathrm{Fe}_{(\mathrm{s})}+\mathrm O_{2(\mathrm{aq})}+2\,\mathrm{H_2O}_{(\ell)}\longrightarrow 2\,\mathrm{Fe}_{(\mathrm{aq})}^{2+}+4\,\mathrm{HO}_{(\mathrm{aq})}^{-}}$$

### Q2

#### Solution

La coloration bleue du document 4 révèle la formation d’**ions fer(II) $\mathrm{Fe}^{2+}$**, mis en évidence par le ferricyanure de potassium. La coloration rose de la phénolphtaléine révèle la formation d’**ions hydroxyde $\mathrm{HO}^{-}$**.

### Étude de l’oxydation du zinc

### Q3

#### Solution

Le zinc métallique est consommé. **Sa masse diminue.** La réaction forme des ions zinc $\mathrm{Zn}^{2+}$ par oxydation et des ions hydroxyde $\mathrm{HO}^{-}$ par réduction du dioxygène. À volume de solution constant, **les concentrations massiques de ces deux ions augmentent** pour la réaction étudiée.

### Protection du fer par ajout de zinc

### Q4

#### Solution

Préparer deux boîtes de Pétri avec des clous identiques. Placer dans la première un **clou seul** et dans la seconde un **clou dont une partie est en contact métallique direct avec un ruban de zinc**. Recouvrir les deux montages avec le même volume de solution S. Laisser agir dans les mêmes conditions, puis comparer les colorations autour des clous et rechercher un dépôt blanc dans le montage avec zinc.

### Q5

#### Solution

Une coloration bleue apparaît autour du clou témoin. Autour du clou relié au zinc, **l’absence ou la forte diminution du bleu** indique que la formation d’ions fer(II) est inhibée. Dans ce montage, **un précipité blanc d’hydroxyde de zinc** montre que des ions $\mathrm{Zn}^{2+}$ ont été produits. Ces observations indiquent que le zinc s’oxyde et protège le fer.

### Protection du fer par anode sacrificielle de zinc dans le chauffe-eau

### Q6

#### Solution

Pour la consommation totale de l’anode, la durée de vie calculée est

$$\Delta t_{\mathrm{totale}}=\frac{Q}{I}.$$

Le courant de $5{,}0\ \mathrm{mA}$ vaut $5{,}0\times 10^{-3}\ \mathrm A$. Avec $Q$ exprimée en ampères-heures, on obtient

$$\Delta t_{\mathrm{totale}}=\frac{9{,}0\times10^{2}}{5{,}0\times10^{-3}}\ \mathrm h.$$

$$\boxed{\Delta t_{\mathrm{totale}}=1{,}8\times10^{5}\ \mathrm h.}$$

Cette durée est d’environ **21 ans** à raison de 365 jours par an.

### Q7

#### Solution

À courant constant, la consommation de 50 % du zinc correspond à la moitié de la charge disponible et donc à la moitié de la durée calculée.

$$\Delta t_{50\,\%}=\frac{\Delta t_{\mathrm{totale}}}{2}.$$

$$\boxed{\Delta t_{50\,\%}=9{,}0\times10^{4}\ \mathrm h.}$$

Cela représente environ **10,3 ans** avec les valeurs du modèle. Cette durée dépasse légèrement la borne haute des 5 à 10 ans préconisés.

## Exercice 3 — Filtre et fonction de transfert (4 points)

### Q1

#### Solution

La pulsation de coupure est $\omega_c=\dfrac{1}{RC}$. Avec la résistance et la capacité données,

$$\omega_c=\frac{1}{10^{6}\times10^{-6}}\ \mathrm{rad}\cdot\mathrm{s}^{-1}.$$

$$\boxed{\omega_c=1\ \mathrm{rad}\cdot\mathrm{s}^{-1}.}$$

Comme $RC\omega_c=1$, on a $H(\omega_c)=\dfrac{1}{1+\mathrm i}$. On multiplie le numérateur et le dénominateur par $1-\mathrm i$.

$$H(\omega_c)=\frac{1-\mathrm i}{1-\mathrm i^2}.$$

$$\boxed{H(\omega_c)=\frac12-\frac12\mathrm i.}$$

### Q2

#### Solution

Le module $r$ du complexe $H(\omega_c)$ vaut

$$r=\sqrt{\left(\frac12\right)^2+\left(-\frac12\right)^2}.$$

$$r=\frac{1}{\sqrt{2}}.$$

Le cosinus d’un argument vaut $\frac{\sqrt{2}}2$ et son sinus vaut $-\frac{\sqrt{2}}2$. On peut donc prendre l’argument $-\frac{\pi}{4}$.

$$\boxed{H(\omega_c)=\frac{1}{\sqrt{2}}\mathrm e^{-\mathrm i\pi/4}.}$$

### Q3

#### Solution

Le module trouvé en Q2 vaut $2^{-1/2}$, d’où

$$G_{\mathrm{dB}}=20\log\bigl(2^{-1/2}\bigr).$$

Par la propriété du logarithme d’une puissance,

$$\boxed{G_{\mathrm{dB}}=-10\log(2).}$$

### Q4

#### Solution

Pour les deux filtres identiques en cascade,

$$H_T(\omega_c)=\left(\frac{1}{\sqrt{2}}\mathrm e^{-\mathrm i\pi/4}\right)^2.$$

$$H_T(\omega_c)=\frac12\mathrm e^{-\mathrm i\pi/2}.$$

**Le module est $\frac12$ et un argument est $-\frac{\pi}{2}$ rad.**

## Exercice 4 — Installation d’un piano (6 points)

### Mise au diapason d’un piano

### Q1

#### Solution

Le chronogramme du document 5 montre quatre périodes sur l’intervalle de $9{,}00\ \mathrm{ms}$. En divisant cette durée par quatre, on trouve

$$\boxed{T\simeq 2{,}25\ \mathrm{ms}.}$$

### Q2

#### Solution

La fréquence est l’inverse de la période exprimée en secondes.

$$f=\frac{1}{T}.$$

$$f\simeq \frac{1}{2{,}25\times10^{-3}}\ \mathrm{Hz}.$$

$$\boxed{f\simeq 444\ \mathrm{Hz}.}$$

Cette estimation graphique est proche de la valeur de référence de 440 Hz.

### Q3

#### Solution

Le document 7 représente **le spectre en fréquence** du son émis par le piano. Il donne le niveau en décibels en fonction de la fréquence.

### Q4

#### Solution

Le spectre comporte plusieurs pics, notamment à 436 Hz, à 882 Hz et à 1 213 Hz. Le signal comporte plusieurs composantes fréquentielles. **Le son est complexe.**

### Q5

#### Solution

Le premier pic du spectre associé à la note donne sa **fréquence fondamentale, 436 Hz**. Elle est inférieure de 4 Hz aux 440 Hz du La₃ de référence. Le son est légèrement trop grave. **Il faut accorder le piano pour ramener la fréquence du La₃ à 440 Hz.**

### Q6

#### Solution

La **hauteur** d’un son correspond à sa fréquence fondamentale. Plus cette fréquence est élevée, plus le son est aigu.

Le **timbre** permet de distinguer deux sons de même hauteur. Il dépend notamment des harmoniques présentes et de leurs amplitudes relatives.

### Insonorisation de la pièce

### Q7

#### Solution

Un **sonomètre** mesure le niveau sonore en décibels.

### Q8

#### Solution

Pour le niveau sonore $L_1$ mesuré près du piano, la formule donne

$$I_1=I_0\,10^{L_1/10}.$$

$$I_1=10^{-12}\times 10^{92{,}7/10}\ \mathrm{W}\cdot\mathrm{m}^{-2}.$$

$$\boxed{I_1\simeq 1{,}86\times10^{-3}\ \mathrm{W}\cdot\mathrm{m}^{-2}.}$$

### Q9

#### Solution

Sur le document-réponse, les mots à placer sont les suivants.

| Case | Énergie |
| --- | --- |
| À gauche, flèche dirigée vers la cloison | **Incidente** |
| En bas à gauche, flèche qui repart du côté de la source | **Réfléchie** |
| Sous la cloison, flèche à l’intérieur de la paroi | **Absorbée** |
| À droite, flèche qui ressort de la cloison | **Transmise** |

### Q10

#### Solution

D’après le document 9, le niveau sonore d’une salle de séjour est de 40 dB. L’affaiblissement minimal est la différence entre le niveau de 87 dB à l’entrée de la cloison et cette valeur cible.

$$R_{\min}=87\ \mathrm{dB}-40\ \mathrm{dB}.$$

$$\boxed{R_{\min}=47\ \mathrm{dB}.}$$

### Q11

#### Solution

Les cloisons 6 et 7 satisfont le seuil de 47 dB avec des indices respectifs de 50 dB et 64 dB. **La cloison de type 6** est la moins épaisse des deux, avec 12 cm et deux plaques BA13 de chaque côté de la laine minérale. Le niveau sonore prévu dans le séjour est

$$L_{\text{séjour}}=87\ \mathrm{dB}-50\ \mathrm{dB}.$$

$$\boxed{L_{\text{séjour}}=37\ \mathrm{dB}.}$$

Le niveau attendu est inférieur à la valeur cible de 40 dB.

## Bilan

Les décisions techniques reposent sur un critère identifiable dans chaque exercice. La vitesse de réchauffement départage les matériaux du gobelet, la fraction de zinc consommée fixe l’échéance de remplacement et un écart de niveau sonore fixe le seuil de choix de la cloison.
