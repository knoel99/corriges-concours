# X-ENS MP — Physique 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1c8dd148a90b561c6dbd33f7e7865c8d8d7050ba#diff-52d69119084bc80f67396b6ad6a081016796e254bc54302325b27a21f11affca) |

## Présentation du sujet

**Faisceaux gaussiens et pinces optiques.** Un photon incident apporte de la quantité de mouvement à une bille. Comment le même faisceau peut-il aussi la ramener vers son foyer ? La réponse tient à la façon dont l’intensité varie de part et d’autre de la bille.

| Questions | Objectif | Outils à mobiliser |
|---|---|---|
| I, Q1 à Q5 | Associer une direction de propagation à chaque composante du champ | Équation de Helmholtz, décomposition fournie, solutions d’une équation différentielle |
| II, Q6 à Q10 | Déduire la figure de diffraction d’une fente | Intégration d’une exponentielle, plan focal image |
| III, Q11 à Q14 | Décrire la divergence et les fronts d’onde d’une nappe laser | Spectre gaussien, module complexe, développements limités |
| IV, Q15 à Q24 | Passer de l’électron lié au moment dipolaire d’une bille | Théorème de Gauss, oscillateur forcé, polarisation |
| V, Q25 à Q37 | Déterminer si la bille résiste à la poussée lumineuse et à l’agitation thermique | Quantité de mouvement, force de Lorentz, stabilité, équipartition |

**Organisation des quatre heures.** Réserver par exemple 45 minutes aux deux premières parties, 35 minutes au faisceau gaussien, 55 minutes à l’atome et à la sphère, puis 90 minutes à la pince. Il reste un quart d’heure pour vérifier les unités et les arrondis. Les résultats numériques sont demandés à un chiffre significatif, sans calculatrice.

La partie I demande surtout de lire le formulaire. En cas de difficulté avec les intégrales, les formules (17) et (18) permettent de reprendre en Q12. La partie IV repart de l’électrostatique. En fin d’épreuve, les forces données en Q34 rendent Q35 et Q37 accessibles même si le calcul des coefficients de Q30 a résisté.

On adopte la dépendance temporelle $e^{-i\omega t}$. Dans le vide, on note $k=\omega/c$ et $\lambda=2\pi/k$. Les grandeurs physiques s’obtiennent en prenant la partie réelle.

## I — Propagation et décomposition en ondes planes d’un champ électrique

**Rappel de cours.** Pour une onde plane, les plans de phase constante sont perpendiculaires au vecteur d’onde. Le formulaire décompose ici le champ sur les seules exponentielles en $x$. Il reste à établir comment le coefficient de chacune évolue avec $z$.

### Q1

> [!INDICATION]
> Les deux dérivées spatiales ne portent pas sur les mêmes facteurs dans la formule (3). Repérer ces facteurs avant de dériver.

> [!INDICATION]
> Une fois l’intégrale mise sous la forme de (4), préciser quelle variable demeure fixée lorsqu’on applique cette propriété.

#### Solution

À $z$ fixé, la formule de reconstruction est

$$
E(x,z)=\int_{\mathbb R}\widetilde E(\alpha,z)e^{i\alpha x}\frac{\mathrm d\alpha}{2\pi}.
$$

L’équation de Helmholtz s’écrit $(\partial_x^2+\partial_z^2+k^2)E=0$. Dans la représentation (3), la dérivée seconde en $x$ multiplie chaque exponentielle par $-\alpha^2$. La dérivée en $z$ porte sur le coefficient de Fourier. Il vient

$$
\int_{\mathbb R}\left[\partial_z^2\widetilde E(\alpha,z)+(k^2-\alpha^2)\widetilde E(\alpha,z)\right]e^{i\alpha x}\frac{\mathrm d\alpha}{2\pi}=0.
$$

Cette identité étant vraie pour tout $x$, la propriété (4) annule le coefficient de chaque exponentielle. En posant $\gamma^2=k^2-\alpha^2$, on obtient

$$
\boxed{\partial_z^2\widetilde E+\gamma^2\widetilde E=0.}
$$

> [!METHODE]
> Dans cette transformation, $z$ joue le rôle d’un paramètre pour l’unicité de Fourier. À chaque $z$ fixé, l’intégrale est nulle pour tout $x$. Une annulation en un point isolé ne permettrait aucune conclusion sur les coefficients.

### Q2

> [!INDICATION]
> Fixer $\alpha$ et écrire l’équation caractéristique de l’équation différentielle en $z$.

> [!INDICATION]
> Distinguer les deux signes de $k^2-\alpha^2$ et examiner aussi le cas d’une racine double.

#### Solution

En cherchant un terme $e^{sz}$ à $\alpha$ fixé, on trouve

$$
s^2=\alpha^2-k^2.
$$

Si $|\alpha|<k$, on choisit la racine réelle positive $\gamma=\sqrt{k^2-\alpha^2}$. Les deux racines de l’équation caractéristique sont $\pm i\gamma$, d’où

$$
\boxed{\widetilde E(\alpha,z)=A_+(\alpha)e^{i\gamma z}+A_-(\alpha)e^{-i\gamma z}.}
$$

Si $|\alpha|>k$, on pose $\delta=\sqrt{\alpha^2-k^2}$ et $\gamma=i\delta$. Les deux solutions indépendantes donnent

$$
\boxed{\widetilde E(\alpha,z)=B_+(\alpha)e^{-\delta z}+B_-(\alpha)e^{\delta z}.}
$$

Au seuil $|\alpha|=k$, la dérivée seconde est nulle. **La solution est affine** en $z$, de la forme $C(\alpha)+zD(\alpha)$.

> [!PIEGE]
> La question demande la solution générale. Les deux constantes d’intégration peuvent dépendre de $\alpha$. C’est seulement après cette question que les conditions aux limites sélectionnent une branche.

### Q3

> [!INDICATION]
> Comparer la phase d’un terme de (10) à celle d’une onde plane dans le formulaire. Que mesure le poids d’un petit intervalle de valeurs de $\alpha$ ?

#### Solution

Avec la branche retenue par l’énoncé, chaque terme a pour phase $\alpha x+\gamma z-\omega t$. C’est une onde plane progressive monochromatique polarisée selon $\vec e_y$, de vecteur d’onde

$$
\boxed{\vec k_\alpha=\alpha\vec e_x+\gamma\vec e_z.}
$$

Tous ces vecteurs ont la même norme $k$ et pointent vers les $z$ croissants. Le champ est leur superposition cohérente. **$A(\alpha)$ est la densité d’amplitude complexe** pour la mesure $\mathrm d\alpha/(2\pi)$. Son module pondère les directions et son argument fixe leur phase relative.

La polarisation est transverse puisque $\vec e_y\cdot\vec k_\alpha=0$. Dans la superposition, deux termes de même fréquence peuvent interférer. Il faut donc additionner les champs avant de former une intensité.

### Q4

> [!INDICATION]
> Séparer le module et l’argument de l’exponentielle après substitution de la valeur de $\gamma$. Suivre ensuite un point de phase constante.

#### Solution

Pour $\gamma=i\delta$, la contribution de l’intervalle $\mathrm d\alpha$ au champ complexe s’écrit

$$
\mathrm dE=A(\alpha)e^{-\delta z}e^{i(\alpha x-\omega t)}\frac{\mathrm d\alpha}{2\pi}.
$$

La phase se propage parallèlement au plan $z=0$, dans le sens de $\alpha\vec e_x$. L’amplitude décroît d’un facteur $e$ sur la distance $1/\delta$ selon $Oz$. C’est une **onde évanescente**, sans propagation de phase selon $z$.

> [!METHODE]
> Le signe de la racine se contrôle en s’éloignant de la source. Dans le demi-espace supérieur sans autre source, une croissance exponentielle à l’infini serait incompatible avec un champ borné.

### Q5

> [!INDICATION]
> Choisir le plan où le facteur de propagation est le plus simple et relire les deux conventions de (3).

#### Solution

En $z=0$, le facteur de propagation vaut un. On a donc $\widetilde E(\alpha,0)=A(\alpha)$. La transformée directe de (3) donne

$$
\boxed{A(\alpha)=\int_{\mathbb R} E(x,0)e^{-i\alpha x}\,\mathrm dx.}
$$

> [!PIEGE]
> Le facteur $1/(2\pi)$ appartient ici à la reconstruction du champ. Seule la convention (3) fixe sa place. Les dimensions donnent un contrôle différent, puisque $A$ a la dimension d’un champ multiplié par une longueur et $\mathrm d\alpha$ celle d’une longueur inverse.

## II — Étude de la limitation transversale d’un faisceau lumineux

La fente découpe un profil rectangulaire dans l’onde incidente. La lentille permet ensuite de lire la répartition des directions sur un capteur. On distinguera l’abscisse $x$ dans la fente de l’abscisse $X$ dans le plan focal.

### Q6

> [!INDICATION]
> Identifier la plus petite longueur imposée par la géométrie. Exprimer toutes les dimensions en micromètres avant de comparer.

#### Solution

L’optique géométrique suppose que la longueur d’onde soit très petite devant les dimensions pertinentes, ici $\lambda\ll W_0$. Avec $\lambda=0{,}6\,\mu\mathrm m$ et une ouverture de quelques micromètres, $\lambda/W_0$ est de l’ordre de $10^{-1}$. Le critère n’est pas satisfait : **l’optique géométrique n’est pas applicable**. L’étalement angulaire est appréciable. **On observe la diffraction** perpendiculairement à la fente, que la propagation rectiligne seule ne décrit pas.

### Q7

> [!INDICATION]
> Commencer par dessiner le champ immédiatement derrière l’écran, en gardant l’origine au milieu de la fente.

> [!INDICATION]
> Dans l’intégrale de Q5, décomposer l’exponentielle en sinus et cosinus. Exploiter la parité et traiter séparément l’origine pour le tracé.

#### Solution

Dans le modèle de la fente idéale, le champ en sortie vaut $E_0$ pour $|x|<W_0/2$ et s’annule ailleurs. D’après Q5,

$$
A(\alpha)=E_0\int_{-W_0/2}^{W_0/2}e^{-i\alpha x}\,\mathrm dx.
$$

La partie impaire en $x$ s’intègre à zéro. Pour $\alpha\ne0$, il reste le double de l’intégrale du cosinus sur la demi-fente,

$$
A(\alpha)=\frac{2E_0}{\alpha}\sin\!\left(\frac{\alpha W_0}{2}\right).
$$

En posant $u=\alpha W_0/2$, l’intégration donne

$$
\boxed{A(\alpha)=E_0W_0\,\frac{\sin u}{u}.}
$$

Par continuité, $A(0)=E_0W_0$. On choisit la phase de référence pour avoir $E_0$ réel positif.

L’amplitude s’annule pour $\alpha=2p\pi/W_0$ avec $p$ entier non nul. On la trace en fonction de $v=u/\pi$, soit $v=\alpha W_0/(2\pi)$, de sorte que les zéros tombent aux entiers. L’amplitude normalisée est paire. Le lobe central positif est entouré de lobes de signes alternés, entre les enveloppes $\pm 1/(\pi |v|)$.

```text
      A / (E0 W0)
    1                             *****
                                 ** | **
                                **  |  **
                               **   |   **
                              **    |    **
                              *     |     *
                             *      |      *
                            **      |      **
                           **       |       **
        ********           *        |        *           ********
    0 **-------***--------*---------+---------*--------***-------** -> v
                 ***    **          |          **    ***
                   ******           |           ******
                                    |
      -3       -2        -1         0         1         2         3
```

> [!METHODE]
> Un calcul direct de $A(0)$ donne l’aire algébrique du profil dans la fente. Ce contrôle repère immédiatement un facteur deux oublié aux bornes. Pour le tracé, le lobe entre les zéros $-1$ et $1$ en variable $v$ est deux fois plus large que chaque lobe secondaire.

### Q8

> [!INDICATION]
> Projeter le vecteur d’onde sur les deux axes du plan. Utiliser sa norme pour passer de $\alpha$ à $\theta$.

> [!INDICATION]
> Distinguer la recherche des zéros de celle des extrema. Dans la dérivée du quotient, vérifier à part le point où le dénominateur s’annule.

#### Solution

La direction de propagation vérifie $\alpha=k\sin\theta$. L’argument du sinus cardinal est donc

$$
u=\frac{\pi W_0}{\lambda}\sin\theta.
$$

Le maximum global de l’amplitude normalisée se trouve en $\theta=0$, car $|\sin u|<|u|$ hors de l’origine. Les zéros correspondent à $u=p\pi$ pour $p$ entier non nul, soit

$$
\boxed{\sin\theta_p=p\,\frac{\lambda}{W_0}.}
$$

On conserve les directions physiquement accessibles, avec $|p|\lambda\leq W_0$. Les **deux premiers zéros** sont ainsi donnés par $|\sin\theta_1|=\lambda/W_0$. Dans l’approximation des petits angles demandée par l’énoncé ($\tan\theta\simeq\sin\theta\simeq\theta$), cela donne $|\theta_1|\simeq\lambda/W_0$.

Pour $u\ne 0$, le numérateur de la dérivée du sinus cardinal est $u\cos u-\sin u$. Les extrema secondaires correspondent aux racines non nulles de

$$
\boxed{\tan u=u.}
$$

Sur chaque branche positive de la tangente après la première, $\tan u-u$ croît strictement puisque sa dérivée vaut $\tan^2 u$. Sa valeur à $p\pi$ est $-p\pi$ et elle tend vers $+\infty$ à l’approche de l’asymptote suivante.

Il y a une racine positive par intervalle $(p\pi,p\pi+\pi/2)$ pour $p$ entier strictement positif. Les racines négatives s’en déduisent par symétrie. On ne retient que celles pour lesquelles $|u|\leq\pi W_0/\lambda$.

> [!PIEGE]
> L’équation des extrema secondaires résulte d’une dérivation hors de l’origine. Un minimum négatif de l’amplitude donne un maximum local de son carré. Les extinctions, elles, restent au même endroit.

### Q9

> [!INDICATION]
> Dans un faisceau de rayons parallèles entre eux, lequel permet de repérer le point de convergence sans construire de rayon réfracté ?

> [!INDICATION]
> Préciser la grandeur mesurée par le capteur avant d’interpréter les lobes négatifs de Q7.

#### Solution

Les rayons parallèles à $Oz$ convergent au foyer image $F'$. Les rayons parallèles entre eux, inclinés de $\theta$, convergent au foyer secondaire repéré par le rayon non dévié passant par le centre optique. Son abscisse est $X=f'\tan\theta$, soit $X\simeq f'\theta$ dans les conditions de Gauss.

À petits angles, la pulsation spatiale associée au point de coordonnées $(X,0)$ dans ce plan est ainsi

$$
\alpha\simeq\frac{2\pi X}{\lambda f'}.
$$

Le capteur enregistre une intensité proportionnelle au carré du module de l’amplitude. En utilisant Q7 et Q8 dans l’approximation des petits angles,

$$
\boxed{\frac{I_f(X)}{I_f(0)}\simeq\left[\frac{\sin(\pi W_0X/(\lambda f'))}{\pi W_0X/(\lambda f')}\right]^2.}
$$

Dans la coupe $y=0$, on observe **une tache centrale brillante**, encadrée de maxima secondaires décroissants séparés par des zéros d’intensité.

> [!METHODE]
> En optique de Fourier, la lentille associe une position à chaque direction. Les deux opérations à enchaîner sont la conversion de l’angle en abscisse, puis le passage de l’amplitude à l’intensité. La seconde enlève le signe des lobes et accentue leur différence de hauteur.

### Q10

> [!INDICATION]
> Reporter sur le plan focal les deux directions symétriques des premières extinctions. Repérer ce que mesure exactement $\Delta x$.

#### Solution

Le premier zéro est à la distance $\Delta x\simeq f'|\theta_1|$ de $F'$. Ainsi

$$
\boxed{\Delta x\simeq\frac{f'\lambda}{W_0}.}
$$

La largeur totale est inversement proportionnelle à celle de l’ouverture. Plus la fente est fine, plus la tache est large. Pour les données de l’énoncé,

$$
2\Delta x\simeq 2\times 200\,\mathrm{mm}\times\frac{0{,}6\,\mu\mathrm m}{10\,\mu\mathrm m}.
$$

$$
\boxed{2\Delta x\simeq 2\,\mathrm{cm}.}
$$

> [!PIEGE]
> $\Delta x$ désigne la demi-largeur mesurée du maximum au premier zéro. La largeur demandée va d’un zéro à l’autre. Ne faire l’arrondi à un chiffre significatif qu’après cette multiplication.

## III — Source laser et faisceau gaussien

On remplace le bord net de la fente par une décroissance progressive du champ. **Rappel de cours.** Un facteur complexe de module un modifie la phase sans modifier l’intensité. La formule (17) sépare ainsi les informations de largeur et de courbure.

### Q11

> [!INDICATION]
> Reprendre Q5 pour le profil (16). Le formulaire contient déjà l’intégrale à calculer.

> [!INDICATION]
> Comparer la largeur du spectre obtenu à $k$ avant d’étendre les bornes de l’intégrale. Développer la racine seulement dans la zone utile.

#### Solution

La superposition des ondes progressant vers $z>0$ donne pour la partie propagative

$$
E_L(x,z)=\int_{-k}^{k} A(\alpha)\exp\!\left[i\alpha x+iz\sqrt{k^2-\alpha^2}\right]\frac{\mathrm d\alpha}{2\pi}.
$$

La transformée de la gaussienne du plan initial, donnée par (5), fournit

$$
\boxed{A(\alpha)=E_0 W_0\sqrt{\pi}\,\exp\!\left(-\frac{W_0^2\alpha^2}{4}\right).}
$$

Le module du spectre tombe à $1/e$ de son maximum dès $|\alpha|=2/W_0$. Au bord du domaine propagatif, son rapport à la valeur centrale vaut

$$
\frac{|A(k)|}{|A(0)|}=\exp\!\left[-\frac{(kW_0)^2}{4}\right].
$$

Puisque $kW_0\gg1$, le spectre est négligeable au-delà de $|\alpha|=k$. Sur sa partie utile, $\gamma\simeq k-\alpha^2/(2k)$. Le prolongement des bornes admis dans l’énoncé donne alors

$$
\boxed{E_L(x,z)\simeq E_0W_0\sqrt{\pi}\,e^{ikz}\int_{\mathbb R}e^{-W_0^2\alpha^2/4}e^{i\alpha x-i\alpha^2z/(2k)}\frac{\mathrm d\alpha}{2\pi}.}
$$

> [!METHODE]
> En remplaçant $z$ par zéro dans l’intégrale approchée, on retrouve la transformée inverse de la gaussienne initiale. Ce test contrôle la normalisation à l’origine. La parité de la gaussienne ne permettrait pas de repérer une inversion du signe devant la variable de Fourier.

### Q12

> [!INDICATION]
> Introduire $s=z/z_R$. Pour les grandes distances, commencer par factoriser la puissance dominante de $s$ sous la racine.

> [!INDICATION]
> Tracer la droite approchée loin du col et lire sa pente. Préciser si l’angle est mesuré depuis l’axe ou entre les deux bords.

#### Solution

La loi $W(z)=W_0\sqrt{1+(z/z_R)^2}$ de (18) se développe près du col. Pour $z\ll z_R$, il vient

$$
W(z)\simeq W_0\left(1+\frac{z^2}{2z_R^2}\right).
$$

Pour $z\gg z_R$, la courbe tend vers une droite passant par l’origine,

$$
W(z)\sim W_0\frac{z}{z_R}.
$$

Le profil est croissant et convexe pour $z>0$, à tangente horizontale au col. Il passe par le point de coordonnées réduites $(1,\sqrt 2)$.

```text
      W / W0
      |                                         *
    3 |                                     ****
      |                                 ****
      |                              ***
      |                          ****
    2 |                      ****
      |                 *****
      |             ****
      |       ******
    1 ********
      |
      |
      |
    0 +-------------+-------------+-------------+ -> z / zR
      0             1             2             3
```

On définit le demi-angle de divergence $\theta$ entre l’axe et l’asymptote de $x=W(z)$. Sa tangente vaut $W_0/z_R$. Avec $z_R=\pi W_0^2/\lambda$, on trouve en régime paraxial

$$
\boxed{\theta\simeq\frac{\lambda}{\pi W_0}.}
$$

L’ouverture totale vaut $2\theta$. La divergence croît lorsque la largeur initiale diminue, signature de la **diffraction** déjà rencontrée avec la fente.

> [!METHODE]
> Comparer des définitions de largeur identiques avant de comparer deux angles. Pour la fente, Q8 emploie le premier zéro. Pour la gaussienne, qui ne s’annule pas à distance finie, $W$ est la distance à laquelle l’amplitude a diminué d’un facteur $e$ par rapport à sa valeur sur l’axe.

### Q13

> [!INDICATION]
> Séparer les facteurs de (17) qui affectent le module de ceux qui affectent seulement la phase.

> [!INDICATION]
> Calculer le rapport des hauteurs sur l’axe avant de tracer les deux coupes dans les mêmes unités. Comparer aussi les aires.

#### Solution

**Rappel de cours.** Pour une grandeur sinusoïdale réelle de représentation complexe $E_L e^{-i\omega t}$, la moyenne de son carré vaut $|E_L|^2/2$. On prend donc le module avant de mettre au carré.

L’intensité est proportionnelle à $|E_L|^2$. Le facteur de courbure a un module unité et (18) donne

$$
\frac{|K(z)|^2}{|K(0)|^2}=\frac{1}{\sqrt{1+z^2/z_R^2}}.
$$

En notant $I_*=I_L(0,0)$, le profil reste **gaussien** à chaque cote,

$$
\boxed{I_L(x,z)=I_*\frac{W_0}{W(z)}\exp\!\left(-\frac{2x^2}{W(z)^2}\right).}
$$

Les deux coupes demandées sont

$$
I_L(x,0)=I_*e^{-2x^2/W_0^2}.
$$

$$
I_L(x,z_R)=\frac{I_*}{\sqrt 2}\,e^{-x^2/W_0^2}.
$$

Pour situer les intersections, poser $v=x/W_0$ et égaler les deux intensités normalisées. Il reste $e^{-v^2}=1/\sqrt 2$. Les deux courbes se coupent aux abscisses

$$
x=\pm W_0\sqrt{\frac{\ln 2}{2}}.
$$

Les étoiles représentent le profil au col, les ronds celui à la distance de Rayleigh et les dièses les recouvrements à la résolution du tracé.

```text
      I / I*
    1                           *****
                              *** | ***
                             **   |   **
                            **    |    **
                           **ooooooooooo**
                          *#oo    |    oo#*
  1/2                    ##o      |      o##
                       o##        |        ##o
                     oo#*         |         *#oo
                   ooo**          |          **ooo
                ooo ***           |           *** ooo
           ooooo*****             |             *****ooooo
    0 +-------------+-------------+-------------+-------------+ -> x / W0
      -2           -1             0             1             2
```

De $0$ à $z_R$, le rayon à $1/e^2$ du maximum est multiplié par $\sqrt 2$ et la hauteur divisée par $\sqrt 2$.

Le changement de variable $x/W(z)$ montre que l’aire sous la courbe, proportionnelle à la puissance par unité de longueur selon $y$, est conservée.

> [!PIEGE]
> Le préfacteur imprimé en (18) donnerait $K(0)=\sqrt 2\,E_0$, tandis que (16) fixe $K(0)=E_0$. En normalisant par l’intensité au col, on élimine ce facteur global. La dépendance en $z$ est bien déterminée.

### Q14

> [!INDICATION]
> Comparer la phase à celle d’une onde dont les surfaces de phase constante sont des cercles dans le plan étudié.

> [!INDICATION]
> Développer la distance $OM$ en puissances de $x/z$. Indépendamment, chercher le terme dominant de $R(z)$ de part et d’autre de la distance de Rayleigh.

#### Solution

Pour $z\gg z_R$, on a $R(z)\sim z$. D’autre part, pour $|x|\ll z$, la distance à l’origine $r=\sqrt{x^2+z^2}$ se développe en

$$
r=z+\frac{x^2}{2z}+O\!\left(\frac{x^4}{z^3}\right).
$$

Remplacer $R(z)$ par $z$ dans la phase quadratique revient à négliger une correction relative de l’ordre de $(z_R/z)^2$ sur ce terme. On retrouve ainsi les deux premiers termes du développement de $kr$. À l’ordre paraxial et en champ lointain, on reconnaît donc la phase radiale

$$
\boxed{e^{ikz}e^{ikx^2/(2R(z))}\simeq e^{ikr}.}
$$

Les fronts sont approximativement des arcs de cercle de rayon $R(z)\simeq z$ dans le plan étudié, donc **cylindriques** pour la nappe invariante selon $y$. Près du col, $R(z)\sim z_R^2/z$ devient très grand. Les fronts sont quasi plans et la courbure s’annule au col.

En reprenant $\lambda=600\,\mathrm{nm}$ de la partie II dans $z_R=\pi W_0^2/\lambda$, on obtient

| Rayon au col $W_0$ | Distance de Rayleigh $z_R$ |
|---|---|
| $100\,\mu\mathrm m$ | $5\,\mathrm{cm}$ |
| $1\,\mathrm{mm}$ | $5\,\mathrm m$ |

> [!METHODE]
> Pour tester les applications numériques, multiplier le rayon initial par dix. La pente asymptotique est alors divisée par dix et la distance de Rayleigh multipliée par cent. Un col plus large permet ainsi une propagation quasi parallèle sur une distance plus grande.

## IV — Moment dipolaire d’un atome et d’une assemblée d’atomes

L’objectif est d’obtenir le moment dipolaire total en fonction du champ appliqué. On étudie d’abord un électron, puis une densité d’atomes, enfin une sphère de volume fini. Les trois grandeurs correspondantes seront $\vec d_{\mathrm{at}}$, $\vec P$ et $\vec D$.

## IV.A — Modèle d’atome — l’électron élastiquement lié

**Rappel de cours.** Le flux du champ électrique à travers une surface fermée orientée vers l’extérieur vaut la charge intérieure divisée par $\varepsilon_0$. La symétrie permet de choisir une surface sur laquelle ce flux se calcule sans intégration explicite.

### Q15

> [!INDICATION]
> Isoler la distribution qui exerce la force sur l’électron. Commencer par calculer la charge qu’elle contient entre le centre et le rayon $r$.

> [!INDICATION]
> Écrire le vecteur force avant d’identifier le coefficient de rappel. Vérifier si la longueur numérique donnée est un rayon ou un diamètre.

#### Solution

La charge positive enfermée dans une sphère concentrique de rayon $r<R_0$ vaut $e(r/R_0)^3$. Par symétrie sphérique, son champ est radial et de norme constante sur cette surface. Le théorème de Gauss appliqué à la distribution positive donne

$$
4\pi r^2 E_+(r)=\frac{e}{\varepsilon_0}\frac{r^3}{R_0^3}.
$$

Sur la surface de Gauss, le vecteur unitaire radial s’écrit $\vec r/r$. Il en résulte un champ intérieur proportionnel au vecteur position,

$$
\vec E_+(\vec r)=\frac{e}{4\pi\varepsilon_0R_0^3}\,\vec r.
$$

En multipliant le champ au point $\vec r_e$ par la charge $-e$, on trouve la force de rappel

$$
\boxed{\vec F_{\mathrm{el}}=-\frac{e^2}{4\pi\varepsilon_0 R_0^3}\,\vec r_e.}
$$

La raideur vaut $k_{\mathrm{el}}=e^2/(4\pi\varepsilon_0R_0^3)$. On définit la pulsation propre par $k_{\mathrm{el}}=m_e\omega_0^2$, soit

$$
\boxed{\omega_0=\sqrt{\frac{e^2}{4\pi\varepsilon_0m_eR_0^3}}.}
$$

Avec $R_0=5\times10^{-11}\,\mathrm m$, on obtient

$$
\boxed{\omega_0\simeq 4\times10^{16}\,\mathrm{rad\,s^{-1}}.}
$$

> [!PIEGE]
> Le champ propre de l’électron ne fait pas partie du champ qui le sollicite. À l’intérieur de la sphère positive, la charge enfermée augmente avec le rayon. Employer partout le champ d’une charge ponctuelle au centre ferait disparaître le rappel linéaire.

## IV.B — Établissement du moment dipolaire de l’atome

On teste les approximations du modèle avant d’écrire l’équation du mouvement. **Rappel de cours.** Dans un oscillateur linéaire amorti, le régime libre décroît. Seule subsiste en régime établi la réponse à la fréquence d’excitation.

### Q16

> [!INDICATION]
> Quelle est la plus grande différence de marche possible entre deux points de l’atome ? La traduire en différence de phase.

#### Solution

La variation maximale de phase sur le diamètre est $2kR_0$, soit $4\pi R_0/\lambda$. Pour une longueur d’onde visible de quelques centaines de nanomètres, elle est de l’ordre de $10^{-3}\,\mathrm{rad}$. Les deux champs de l’onde plane ont la même phase spatiale. **Leurs amplitudes complexes sont pratiquement uniformes à l’échelle de l’atome.**

Le critère peut aussi s’exprimer en durée. Le temps de traversée de l’atome par la lumière est très inférieur à la période d’oscillation, ce qui autorise à évaluer les deux champs au centre en Q19.

### Q17

> [!INDICATION]
> Comparer la réponse de deux particules de charges opposées et de masses très différentes à la même excitation sinusoïdale.

#### Solution

Dans le champ uniforme, les deux charges opposées subissent des forces électriques extérieures de même amplitude. Les forces mutuelles sont également opposées. Les accélérations sont donc, à cet ordre, inversement proportionnelles aux masses. À pulsation imposée, l’amplitude du déplacement est celle de l’accélération divisée par $\omega^2$. La masse du noyau étant très supérieure à $m_e$, **le déplacement du noyau est négligeable** devant celui de l’électron.

### Q18

> [!INDICATION]
> Relier les amplitudes des champs d’une onde plane dans le vide, puis majorer la norme du produit vectoriel dans la force de Lorentz.

#### Solution

Pour une onde plane progressive dans le vide, $B_0=E_0/c$. À la vitesse $v$, la norme de la force magnétique est majorée par $evB_0$. En la comparant à l’amplitude de la force électrique, on obtient

$$
\frac{F_{\mathrm{mag}}}{eE_0}\leq\frac{v}{c}.
$$

L’électron étant non relativiste, **la contribution magnétique est négligeable** dans l’équation de son mouvement.

> [!PIEGE]
> Cette approximation concerne le mouvement de l’électron isolé. En Q27, les contributions électriques dominantes de deux charges opposées se compensent. Il faudra alors reprendre le bilan de Lorentz complet pour le dipôle.

### Q19

> [!INDICATION]
> Dresser le bilan des forces sur la seule charge mobile. Vérifier le sens du rappel et le signe de la charge qui subit l’excitation.

#### Solution

Le principe fondamental de la dynamique appliqué à l’électron fait intervenir le rappel, le frottement $-m_e\Gamma\dot{\vec r}_e$ et la force excitatrice $-e\vec E(O,t)$. En divisant par $m_e$, il vient

$$
\boxed{\ddot{\vec r}_e+\Gamma\dot{\vec r}_e+\omega_0^2\vec r_e=-\frac{e}{m_e}\vec E(O,t).}
$$

> [!METHODE]
> Couper fictivement l’excitation et l’amortissement. Le mouvement doit redevenir celui d’un oscillateur de pulsation $\omega_0$. De plus, la puissance du frottement vaut $-m_e\Gamma\|\dot{\vec r}_e\|^2$, ce qui confirme le signe du terme dissipatif.

### Q20

> [!INDICATION]
> Substituer l’expression complexe proposée dans l’équation de Q19 avant de simplifier le facteur temporel commun.

> [!INDICATION]
> Pour passer du déplacement au dipôle, repérer dans quel sens pointe le moment d’un couple de charges opposées.

#### Solution

En régime sinusoïdal forcé, les deux dérivées temporelles successives multiplient l’amplitude par $-i\omega$ puis, au total, par $-\omega^2$. Posons

$$
L(\omega)=\omega_0^2-\omega^2-i\Gamma\omega.
$$

Après simplification de l’exponentielle temporelle dans l’équation du mouvement,

$$
m_e L(\omega)\vec r_{e,0}=-e\vec E_0.
$$

L’amplitude de déplacement et le moment dipolaire complexe associé sont alors

$$
\boxed{\vec r_{e,0}=-\frac{e}{m_e L(\omega)}\,\vec E_0.}
$$

$$
\boxed{\vec d_{\mathrm{at}}(t)=\frac{e^2}{m_e L(\omega)}\,\vec E_0 e^{-i\omega t}.}
$$

On a utilisé $\vec d_{\mathrm{at}}=-e\vec r_e$. Le moment physique est la partie réelle de cette expression. On note $\alpha_{\mathrm{at}}=e^2/(m_eL(\omega))$ la polarisabilité atomique.

> [!METHODE]
> Dans la limite statique, la polarisabilité tend vers $e^2/(m_e\omega_0^2)$, quantité réelle positive. L’électron se déplace contre le champ et le dipôle s’aligne sur lui. Ce test repère une erreur de signe sur la charge ou sur la définition du moment.

## IV.C — Moment dipolaire d’une sphère diélectrique et indice optique

La polarisation est une densité volumique de moment dipolaire. Il faudra surveiller le changement de champ excitateur entre le milieu de Q21 et la sphère de Q23.

### Q21

> [!INDICATION]
> Raisonner sur un petit volume contenant de nombreux atomes, puis comparer le coefficient de réponse à celui de (19).

#### Solution

Dans un volume $\mathrm dV$, les $N\,\mathrm dV$ atomes équivalents ont le même moment dipolaire local. Le moment par unité de volume est donc

$$
\boxed{\vec P(\vec r,t)=N\vec d_{\mathrm{at}}(\vec r,t).}
$$

Le coefficient de proportionnalité entre $\vec P$ et $\vec E$ vaut ainsi $N\alpha_{\mathrm{at}}$. Son identification à $\varepsilon_0(n^2-1)$ donne

$$
\boxed{n^2=1+\frac{Ne^2}{\varepsilon_0m_e(\omega_0^2-\omega^2-i\Gamma\omega)}.}
$$

> [!PIEGE]
> $N$ compte les atomes par unité de volume. L’unité de $\vec P$ est donc le coulomb par mètre carré. Une nouvelle division par le volume donnerait une unité incompatible avec $\varepsilon_0\vec E$.

### Q22

> [!INDICATION]
> À l’extrémité haute de l’intervalle optique, comparer séparément les termes inertiel et dissipatif au terme de rappel.

> [!INDICATION]
> Factoriser le carré de la pulsation propre dans le dénominateur de Q21 et utiliser la formule obtenue en Q15.

#### Solution

Dans le domaine indiqué, $\omega/\omega_0$ est au plus de l’ordre de $10^{-1}$. Le terme relatif $\omega^2/\omega_0^2$ est donc au plus de l’ordre du centième. Le terme dissipatif relatif $(\Gamma/\omega_0)(\omega/\omega_0)$ est également petit puisque $\Gamma\ll\omega_0$. Ces deux estimations se lisent directement sur la forme réduite

$$
\frac{L(\omega)}{\omega_0^2}=1-\left(\frac{\omega}{\omega_0}\right)^2-i\frac{\Gamma}{\omega_0}\frac{\omega}{\omega_0}.
$$

À l’ordre dominant, $L(\omega)\simeq\omega_0^2$. Avec Q15,

$$
\boxed{n^2\simeq 1+4\pi N R_0^3.}
$$

**L’indice varie peu dans le visible** pour ce modèle, où la résonance est très au-dessus des pulsations optiques.

> [!METHODE]
> L’éloignement de la résonance est essentiel. La seule petitesse de $\Gamma$ ne suffirait pas à garantir un indice presque constant si les deux termes réels du dénominateur se compensaient.

### Q23

> [!INDICATION]
> Distinguer le champ envoyé sur la sphère et celui effectivement ressenti par chaque atome.

> [!INDICATION]
> Après avoir sommé les dipôles par unité de volume, regrouper tous les termes contenant la polarisation dans un seul membre.

#### Solution

Chaque atome répond au champ intérieur de (20). Son moment a pour amplitude

$$
\boxed{\vec d_{\mathrm{at}}=\alpha_{\mathrm{at}}\left(\vec E_0-\frac{\vec P}{3\varepsilon_0}\right).}
$$

En multipliant par $N$ et en utilisant Q21, on obtient

$$
\vec P=\varepsilon_0(n^2-1)\vec E_0-\frac{n^2-1}{3}\vec P.
$$

Le coefficient de $\vec P$ après regroupement vaut $(n^2+2)/3$. Par conséquent,

$$
\boxed{\vec P=3\varepsilon_0\frac{n^2-1}{n^2+2}\,\vec E_0.}
$$

En reportant la polarisation dans (20), on obtient aussi le champ intérieur

$$
\vec E=\frac{3}{n^2+2}\,\vec E_0.
$$

Pour un indice réel supérieur à un, le champ intérieur est atténué. Ce contrôle permet de vérifier le signe de la correction de (20).

### Q24

> [!INDICATION]
> Quelle opération permet de passer d’une densité volumique de moment au moment de l’objet ? Justifier la simplification pour cette bille.

#### Solution

La polarisation est uniforme à l’échelle de la sphère. Son intégrale sur le volume vaut $\vec D=(4\pi a^3/3)\vec P$. D’où

$$
\boxed{\vec D=4\pi\varepsilon_0a^3\frac{n^2-1}{n^2+2}\,\vec E_0.}
$$

> [!METHODE]
> Si la sphère a l’indice du vide, le contraste s’annule et le moment aussi. À indice fixé, doubler le rayon multiplie le nombre d’atomes par huit. Le moment total doit suivre la même loi tant que le champ reste uniforme.

## V — Principe d’une pince optique

Une bille reçoit l’impulsion de la lumière qu’elle diffuse. Elle subit aussi une force due aux variations spatiales du champ. La dernière partie met ces deux effets en concurrence sur l’axe du faisceau.

## V.A — Forces optiques subies par la bille

Le poids et la poussée d’Archimède sont négligés. On raisonne sur une durée assez longue pour moyenner les oscillations optiques et assez courte pour considérer la position de la bille comme fixe.

## V.A.a — Force radiative de diffusion

**Rappel de cours.** La force moyenne se déduit de la quantité de mouvement transférée par unité de temps. La puissance diffusée donne accès au nombre de photons concernés par seconde.

### Q25

> [!INDICATION]
> Distinguer la puissance, l’énergie transférée pendant un intervalle de temps et l’énergie d’un seul photon.

#### Solution

Notons $\mathcal P$ la puissance moyenne diffusée de (22). Pendant $\mathrm dt$, l’énergie diffusée en moyenne est

$$
\boxed{\mathrm dE=\mathcal P\,\mathrm dt.}
$$

La diffusion étant élastique, chaque photon diffusé porte l’énergie $\hbar\omega$. Leur nombre moyen est donc

$$
\boxed{\mathrm dN=\frac{\mathcal P}{\hbar\omega}\,\mathrm dt.}
$$

> [!METHODE]
> La vérification des unités est immédiate. Diviser des joules par des joules donne un nombre de photons. En divisant directement la puissance par l’énergie d’un photon, on aurait un débit de photons.

### Q26

> [!INDICATION]
> Faire deux bilans d’impulsion, l’un pour les photons retirés du faisceau incident, l’autre pour les photons diffusés.

> [!INDICATION]
> Utiliser le vecteur d’onde dans le solvant pour convertir le nombre de photons en impulsion, puis diviser par la durée.

#### Solution

Les photons diffusés dans des directions opposées se compensent en impulsion. La bille reçoit donc l’impulsion des photons prélevés sur l’onde incidente,

$$
\mathrm d\vec p=\hbar\vec k\,\mathrm dN.
$$

Avec $\vec k=(n_s\omega/c)\vec u$ où $\vec u$ est le vecteur unitaire de propagation, la division par $\mathrm dt$ donne

$$
\boxed{\vec F_d=\frac{n_s\mathcal P}{c}\,\vec u.}
$$

Le nombre de photons diffusés par unité de temps étant proportionnel à $1/\omega$ à puissance fixée, sa dépendance explicite en $\omega$ compense celle de l’impulsion de chaque photon. La puissance $\mathcal P$ garde, elle, la dépendance en longueur d’onde que traduit (22).

Cette force **pousse la bille vers l’aval**, selon $+\vec e_z$ pour un faisceau dirigé suivant $Oz$.

> [!PIEGE]
> La symétrie centrale annule la somme vectorielle des impulsions sortantes, même si l’émission n’est pas isotrope. Les énergies, toutes positives, s’ajoutent. La puissance diffusée peut ainsi être non nulle alors que l’impulsion totale diffusée est nulle.

## V.A.b — Force de gradient

Revenir ici aux champs réels instantanés. Les forces sur les deux charges opposées sont évaluées en des points légèrement différents. Cette différence doit être conservée avant de faire la moyenne temporelle.

### Q27

> [!INDICATION]
> Écrire la vitesse de chaque charge à partir des positions de l’énoncé. Reporter ces vitesses dans la force de Lorentz avant de développer les champs.

> [!INDICATION]
> À pulsation fixée, comment varie l’amplitude de la vitesse si l’on divise l’amplitude du déplacement par deux ? En tenir compte pour compter les ordres dans le terme magnétique.

#### Solution

La charge positive est fixe et la vitesse de la charge négative vaut $-\dot{\vec\delta}$. La somme des forces de Lorentz instantanées est

$$
\vec F_{\mathrm{Lor}}=q\vec E(\vec r_0,t)-q\vec E(\vec r_-,t)+q\dot{\vec\delta}\times\vec B(\vec r_-,t).
$$

La différence des deux champs électriques donne $(\vec\delta\cdot\nabla)\vec E$ au premier ordre. À pulsation fixée, $\dot{\vec\delta}$ est du premier ordre en amplitude. La correction spatiale de $\vec B$ dans le dernier terme ne contribue donc qu’au second ordre. Avec $\vec D_b=q\vec\delta$ et les champs pris en $\vec r_0$,

$$
\boxed{\vec F_{\mathrm{Lor}}=(\vec D_b\cdot\nabla)\vec E+\dot{\vec D}_b\times\vec B.}
$$

> [!METHODE]
> Remplacer mentalement $\vec\delta$ par $\eta\vec\delta$ avec $\eta$ petit. La vitesse est alors proportionnelle à $\eta$. Le premier terme correctif de $\vec B$ porte un second facteur $\eta$. Cette façon de compter évite d’éliminer tout le terme magnétique.

### Q28

> [!INDICATION]
> Dans l’identité fournie, isoler le terme de dérivée directionnelle du champ électrique.

> [!INDICATION]
> L’équation de Maxwell-Faraday transforme un rotationnel en dérivée temporelle. Chercher ensuite les deux termes issus de la dérivation d’un produit.

#### Solution

Les champs sont ici réels et $E^2=\vec E\cdot\vec E$. En utilisant l’identité donnée puis l’équation de Maxwell-Faraday $\nabla\times\vec E=-\partial_t\vec B$, on trouve

$$
(\vec E\cdot\nabla)\vec E=\frac12\nabla E^2+\vec E\times\partial_t\vec B.
$$

Dans Q27, le terme en $\dot{\vec D}_b$ apporte le complément nécessaire. Plus précisément,

$$
\partial_t(\vec E\times\vec B)=(\partial_t\vec E)\times\vec B+\vec E\times(\partial_t\vec B).
$$

La bille est supposée immobile sur une période et $\vec D_b=A\vec E$. La règle de dérivation d’un produit vectoriel donne donc

$$
\boxed{\vec F_{\mathrm{Lor}}=\frac A2\nabla E^2+A\,\partial_t(\vec E\times\vec B).}
$$

> [!PIEGE]
> Le terme $(\vec E\cdot\nabla)\vec E$ ne se réduit à lui seul au demi-gradient de $E^2$ que si le produit vectoriel avec le rotationnel s’annule. Une onde électromagnétique variable interdit en général de faire cette simplification.

### Q29

> [!INDICATION]
> Intégrer la dérivée temporelle sur une période entière à position fixée. Comparer les valeurs aux deux bornes.

#### Solution

Les champs sont $T$-périodiques. Le produit vectoriel a donc la même valeur aux deux extrémités de l’intervalle d’intégration. Sa dérivée a pour moyenne

$$
\left\langle\partial_t(\vec E\times\vec B)\right\rangle_T=\frac{(\vec E\times\vec B)(T)-(\vec E\times\vec B)(0)}{T}.
$$

Cette expression est nulle. Le gradient spatial commute avec la moyenne à position fixée, d’où

$$
\boxed{\vec F_g=\frac A2\nabla\langle E^2\rangle_T.}
$$

> [!METHODE]
> On peut associer à cette force le potentiel $U_g=-A\langle E^2\rangle_T/2$, à une constante près. Un maximum de la moyenne du carré du champ est donc un minimum de ce potentiel si $A$ est positif. Ce raisonnement concerne uniquement la force de gradient.

## V.B — Piégeage d’une bille diélectrique

Le coefficient $A$ de (21) est la polarisabilité de la bille dans le solvant. Le faisceau de (27) est limité selon les deux directions transverses, alors que la nappe de la partie III était invariante selon $y$. On utilisera directement le profil de (27) pour les calculs de stabilité et de puissance.

### Q30

> [!INDICATION]
> Exprimer séparément la moyenne du carré du champ et le carré de son amplitude crête en fonction de l’intensité.

> [!INDICATION]
> Conserver le symbole $A$ jusqu’à avoir exprimé la puissance diffusée à l’aide de $I$. Remplacer ensuite $A$ par (25) et regrouper les puissances de $n_s$.

#### Solution

Posons $b=(m^2-1)/(m^2+2)$ avec $m=n/n_s$. La polarisabilité (25) vaut $A=4\pi\varepsilon_0n_s^2a^3 b$. En remplaçant la moyenne de $E^2$ par $I/(n_s\varepsilon_0c)$ dans Q29, on obtient

$$
\boxed{\vec F_g=\frac{2\pi n_s a^3}{c}\,b\,\nabla I.}
$$

Pour la diffusion, $D_{b,0}=|A|E_0$ et la moyenne temporelle du carré du champ réel vaut $E_0^2/2$. Il faut donc rétablir le facteur deux quand on utilise (22). L’amplitude crête du dipôle vérifie

$$
D_{b,0}^2=\frac{2A^2 I}{n_s\varepsilon_0c}.
$$

La substitution dans (22) donne

$$
\mathcal P=\frac{8\pi^3 A^2}{3\varepsilon_0^2\lambda^4}\,I.
$$

Il vient alors par Q26, avec $\lambda$ mesurée dans le vide,

$$
\boxed{\vec F_d=\frac{128\pi^5 n_s^5 a^6}{3c\lambda^4}\,b^2 I\,\vec u.}
$$

> [!METHODE]
> Le rapport $I/c$ a la dimension d’une pression. Le facteur $a^6/\lambda^4$ a la dimension d’une surface, comme il se doit dans la poussée de diffusion. Pour le gradient, le volume $a^3$ multiplie une pression par unité de longueur. Les deux résultats sont bien des forces.

### Q31

> [!INDICATION]
> Tester d’abord un petit déplacement selon $x$. Quel doit être le signe de la force pour que la bille revienne vers l’axe ?

> [!INDICATION]
> Sur l’axe, examiner la résultante au foyer, puis un peu en aval. Pour comparer diffusion et gradient, diviser par l’intensité locale, qui est positive.

> [!INDICATION]
> Une force qui s’annule ne suffit pas à garantir un équilibre stable. Regarder dans quel sens elle change de signe lorsqu’on traverse ce point.

#### Solution

On prend $\vec u=\vec e_z$ et on note $B$ et $C$ les coefficients de Q30 définis par $\vec F_g=B\nabla I$ et $\vec F_d=CI\vec e_z$.

Pour être rappelée vers l’axe où l’intensité est maximale, la bille doit vérifier $B>0$, donc **$n>n_s$**. À indices égaux les deux forces disparaissent.

En $O$, le gradient est nul alors que la diffusion pousse la bille en aval. **Un équilibre exactement en $O$ exige une poussée de diffusion nulle ou compensée.** Avec un seul faisceau et une diffusion non nulle, il faut chercher un équilibre sur l’axe en aval du col. D’après (27),

$$
F_z(0,0,z)=I(0,0,z)\left(C-\frac{4Bz}{z_R^2+z^2}\right).
$$

Pour obtenir la parenthèse, on a divisé la force de gradient axiale par l’intensité. En dérivant le logarithme de (27) sur l’axe, on trouve directement

$$
\frac{\partial_z I}{I}=-\frac{4z}{z_R^2+z^2}.
$$

Pour déterminer combien de fois la force peut s’annuler, posons $g(z)=4z/(z_R^2+z^2)$. Sa dérivée vaut

$$
g'(z)=\frac{4(z_R^2-z^2)}{(z_R^2+z^2)^2}.
$$

La fonction $4z/(z_R^2+z^2)$ croît de zéro à $2/z_R$ entre $0$ et $z_R$, puis décroît. Pour que la résultante passe du sens positif au sens négatif, il faut donc

$$
\boxed{\frac CB<\frac{2}{z_R}.}
$$

En termes physiques, rapportée à l’intensité locale, la force de gradient axiale doit pouvoir dépasser la poussée de diffusion : son maximum vaut $2B/z_R$, atteint en $z=z_R$.

Au premier zéro, avant $z_R$, un petit déplacement vers l’aval rend $F_z$ négative. Un déplacement vers l’amont la rend positive. Le premier zéro est donc stable. Le second est instable. Au seuil, la force ne change pas de signe. Pour un équilibre proche du centre, il suffit que $Cz_R/B\ll1$.

> [!PIEGE]
> Il faut distinguer une petite force et une force nulle. La diffusion peut être bien inférieure au rappel à quelque distance du col, mais au col le rappel disparaît. Une poussée même faible suffit alors à décaler la position moyenne.

### Q32

> [!INDICATION]
> Comparer le facteur qui distingue (30) de (28) et (29) à l’unité lorsque le faisceau est large. Sur quel axe la diffusion agit-elle ?

#### Solution

Pour une bille plus réfringente que le liquide, chacune des trois composantes de la force de gradient donnée par (28) à (30) tend à ramener la coordonnée correspondante à zéro. Dans un faisceau large, la pente du rappel longitudinal est très faible devant les pentes transverses, alors que la diffusion pousse précisément le long de cet axe. La bille peut rester centrée transversalement tout en s’échappant vers l’aval.

**Une forte focalisation** raccourcit la zone de grande intensité et augmente le gradient axial relativement à l’intensité. Le rappel peut alors vaincre la poussée et assurer le piégeage dans les trois directions.

> [!METHODE]
> Augmenter la puissance à géométrie fixée multiplie l’intensité et son gradient dans la même proportion. Cela renforce le rappel face à l’agitation thermique, mais ne modifie pas le rapport des deux forces optiques au même point.

### Q33

> [!INDICATION]
> Réutiliser la distance de Rayleigh de la partie III. Pour apprécier l’extension axiale, évaluer la fraction d’intensité restante à cette distance.

> [!INDICATION]
> Comparer les forces pour des déplacements de même amplitude à partir du col, en s’appuyant sur les trois dérivées données.

#### Solution

En reportant l’estimation $W_0\simeq\lambda/\pi$ dans $z_R=\pi W_0^2/\lambda$, on obtient

$$
\boxed{z_R\simeq\frac{\lambda}{\pi}.}
$$

À $\lambda=600\,\mathrm{nm}$, cela représente environ $2\times10^{-7}\,\mathrm m$. Dans (27), l’intensité sur l’axe est déjà réduite au quart de $I_0$ à $|z|=z_R$. La demi-étendue axiale utile est donc de l’ordre de $z_R$, comparable à $W_0$. Pour des déplacements égaux près du foyer, le rapport des coefficients de rappel axial et transverse vaut

$$
\frac{\kappa_z}{\kappa_x}=\frac{\lambda^2}{\pi^2W_0^2}.
$$

Il est d’ordre un et les deux directions transverses sont équivalentes. **Les trois rappels sont comparables.**

> [!PIEGE]
> L’estimation $W_0\sim\lambda/\pi$ correspond à une forte focalisation. On utilise les relations imposées par le sujet pour évaluer des échelles de longueur. À cette ouverture, l’approximation des petits angles ne permet plus de prétendre à une grande précision.

### Q34

> [!INDICATION]
> À la cote du foyer, découper le plan en couronnes concentriques. Multiplier l’intensité locale par l’aire de chaque couronne pour calculer la puissance.

> [!INDICATION]
> Exprimer la longueur d’onde en centimètres si l’on souhaite directement l’unité demandée. Pour la stabilité, comparer les sens de la résultante à deux positions sur l’axe.

#### Solution

Appelons $P_L$ la puissance du laser. Au foyer, on introduit la distance à l’axe $\rho=\sqrt{x^2+y^2}$. L’intégration de (27) sur le plan transverse donne

$$
P_L=2\pi I_0\int_0^\infty \rho\,e^{-2\rho^2/W_0^2}\,\mathrm d\rho.
$$

Posons $u=2\rho^2/W_0^2$. La différentielle vérifie $\rho\,\mathrm d\rho=(W_0^2/4)\,\mathrm du$. L’intégrale restante est celle de $e^{-u}$ de zéro à l’infini, égale à un.

La surface effective du faisceau est donc $\pi W_0^2/2$, d’où

$$
\boxed{I_0=\frac{2P_L}{\pi W_0^2}.}
$$

En prenant $W_0\simeq\lambda/\pi$, on estime $I_0\simeq 2\pi P_L/\lambda^2$. Pour $P_L=40\,\mathrm{mW}$ et $\lambda=6\times10^{-5}\,\mathrm{cm}$, on trouve

$$
\boxed{I_0\simeq 7\times10^7\,\mathrm{W\,cm^{-2}}.}
$$

La silice est plus réfringente que l’eau. À $50\,\mathrm{nm}$ en aval, la force de rappel donnée, de l’ordre de $1\,\mathrm{pN}$, domine la poussée de $0{,}2\,\mathrm{pN}$. Au foyer, seule la poussée subsiste. **Il existe donc un équilibre stable** sur l’axe entre ces deux positions, avec rappel transverse.

> [!PIEGE]
> Le profil gaussien n’éclaire pas uniformément un disque de rayon $W_0$. La division par $\pi W_0^2$ seule sous-estimerait l’intensité de crête d’un facteur deux. Pour les calculs mécaniques qui suivent, les données de référence sont les forces indiquées dans la question.

### Q35

> [!INDICATION]
> Identifier le coefficient du déplacement dans chaque projection de la force de gradient. Quelle pente peut-on estimer avec l’indication numérique de Q34 ?

#### Solution

Les dérivées (28) à (30) sont linéaires en chaque coordonnée et de signe opposé au déplacement. Puisque $B>0$, on a localement $F_{g,x}=-\kappa_x x$ et des lois analogues selon $y$ et $z$. Les raideurs sont

$$
\kappa_x=\frac{4BI_0}{W_0^2}.
$$

$$
\kappa_y=\kappa_x.
$$

$$
\kappa_z=\frac{4BI_0}{z_R^2}.
$$

Elles sont du même ordre d’après Q33. Avec les valeurs de force et de déplacement fournies en Q34,

$$
\kappa\simeq\frac{1\,\mathrm{pN}}{50\,\mathrm{nm}}.
$$

$$
\boxed{\kappa\simeq 2\times10^{-5}\,\mathrm{N\,m^{-1}}.}
$$

En assimilant la diffusion à une force constante près du col, le décalage axial $F_d/\kappa_z$ est de l’ordre de $10\,\mathrm{nm}$ vers l’aval.

> [!METHODE]
> Ajouter une poussée constante à un ressort déplace son point d’équilibre sans changer sa raideur. Ici, la variation de $I$ près de son maximum commence au second ordre. Au premier ordre, on peut donc traiter la diffusion comme une constante.

### Q36

> [!INDICATION]
> Former les rapports aux forces de la bille de référence pour séparer l’effet du rayon de celui du contraste d’indice.

> [!INDICATION]
> Pour la longueur d’onde, étudier le rapport de la poussée au rappel. Préciser ce qui reste fixe lorsqu’on change la couleur du laser.

#### Solution

À position, faisceau et solvant fixés, Q30 donne $F_g\propto a^3|b|$ et $F_d\propto a^6b^2$. Pour la silice, doubler le rayon multiplie les forces respectivement par $2^3$ et $2^6$.

Pour le polystyrène de même rayon que la bille initiale, le contraste est multiplié par $0{,}14/0{,}02$, soit $7$. Les facteurs sont alors $7$ et $49$.

| Bille | Force de gradient à l’écart considéré | Force de diffusion |
|---|---|---|
| Silice, $200\,\mathrm{nm}$ | $8\,\mathrm{pN}$ | $\simeq 10\,\mathrm{pN}$ |
| Polystyrène, $100\,\mathrm{nm}$ | $7\,\mathrm{pN}$ | $\simeq 10\,\mathrm{pN}$ |

La diffusion devient comparable au rappel à $50\,\mathrm{nm}$. Le piégeage est moins favorable. Cette comparaison en un point ne suffit pas à exclure tout équilibre. Pour $a=200\,\mathrm{nm}$, l’hypothèse $a\ll\lambda$ est particulièrement fragile.

À profil d’intensité et indices fixés, le rapport $F_d/F_g$ varie comme $\lambda^{-4}$. On privilégie donc **une longueur d’onde plus grande** pour limiter la diffusion relative. Si la largeur du faisceau croît comme $\lambda$, à même position relative dans le faisceau, $I/|\nabla I|$ croît aussi comme $\lambda$. Le rapport décroît encore, en $\lambda^{-3}$, mais le confinement s’affaiblit à puissance fixée.

À puissance et ouverture fixées, le rayon au col suit la longueur d’onde. Q34 donne alors $I_0\propto\lambda^{-2}$ et Q35 donne $\kappa_x\propto\lambda^{-4}$ à contraste fixé. Le choix de la longueur d’onde doit donc préserver une raideur suffisante face à l’agitation thermique.

### Q37

> [!INDICATION]
> Écrire l’énergie potentielle associée au rappel selon un seul axe, puis compter ses termes quadratiques.

> [!INDICATION]
> Utiliser la position moyenne indiquée pour relier la grandeur fournie par l’équipartition à la variance. Comparer l’écart-type à deux longueurs différentes.

#### Solution

**Rappel de cours.** Chaque terme quadratique indépendant dans l’énergie d’un système classique à l’équilibre thermique contribue pour $k_BT/2$ à l’énergie moyenne. L’énergie cinétique selon $x$ a sa propre contribution. Pour calculer une fluctuation de position, il suffit de considérer le terme potentiel.

L’énergie potentielle transverse est $\kappa_x x_b^2/2$. L’équipartition à l’équilibre thermique donne pour ce terme quadratique

$$
\frac12\kappa_x\langle x_b^2\rangle=\frac12 k_BT.
$$

La position moyenne étant nulle,

$$
\boxed{\sigma_x=\sqrt{\frac{k_BT}{\kappa_x}}.}
$$

Avec $T=300\,\mathrm K$ et la raideur de Q35, la variance s’estime avant extraction de la racine,

$$
\sigma_x^2\simeq\frac{1{,}4\times10^{-23}\times300}{2\times10^{-5}}\,\mathrm{m^2}.
$$

À un chiffre significatif, il vient

$$
\boxed{\sigma_x\simeq 1\times10^{-8}\,\mathrm m.}
$$

L’écart-type est de l’ordre de $10\,\mathrm{nm}$, contre un rayon de $100\,\mathrm{nm}$ et une largeur caractéristique $W_0$ de l’ordre de $200\,\mathrm{nm}$. **Le confinement transverse est satisfaisant** et les fluctuations typiques restent dans le domaine de validité du rappel linéaire.

> [!METHODE]
> Un contrôle d’unité permet de retrouver la racine carrée. L’énergie thermique est en joules et la raideur en newtons par mètre. Leur quotient s’exprime en mètres carrés. La dépendance en racine implique qu’il faut quadrupler la raideur pour diviser l’écart-type par deux.

## Bilan

**Du champ à l’image, Q1 à Q14.** La largeur en position et l’étalement des directions varient en sens inverse. Le test le plus rapide consiste à prédire ce qui se passe si l’on double la largeur initiale. La tache focale de la fente devient deux fois plus étroite. Pour la nappe gaussienne, la divergence est divisée par deux et la distance de Rayleigh quadruple.

**De l’atome à la bille, Q15 à Q24.** La réponse de l’électron lié se lit comme celle d’un oscillateur forcé. Chaque changement d’échelle se contrôle par les unités. Le moment d’un atome s’exprime en coulombs-mètres, la polarisation en coulombs par mètre carré, puis l’intégrale sur la sphère redonne un moment. La correction de champ intérieur explique le dénominateur du facteur de contraste.

**Du bilan des forces au confinement, Q25 à Q37.** Trois vérifications répondent à trois questions différentes.

- La bille revient-elle vers l’axe ? Le signe du contraste d’indice décide du sens de la force de gradient.
- Reste-t-elle à une cote fixe ? Il faut que la résultante axiale s’annule et change de signe dans le sens du rappel. Le décalage vers l’aval est ici de l’ordre de $10\,\mathrm{nm}$.
- Quelle est la précision de localisation ? La pente de la force donne la raideur, puis l’équipartition donne la fluctuation typique. Pour la bille initiale, celle-ci est de l’ordre de $10\,\mathrm{nm}$ transversalement.

**Pour refaire le sujet.** Reprendre Q7 à Q10 en partant du tracé de l’ouverture, Q23 en redéfinissant explicitement les deux champs et Q31 en esquissant la force totale en fonction de $z$. Ces trois exercices font travailler la traduction d’une description physique en équations, à chaque fois avec un contrôle graphique ou dimensionnel.
