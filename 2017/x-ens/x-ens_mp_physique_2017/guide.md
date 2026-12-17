# X-ENS MP — Physique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Mécanismes physiques de la perception auditive**. Comment une déflexion de quelques nanomètres peut-elle déclencher un signal électrique mesurable et comment l’oreille peut-elle distinguer deux fréquences proches ? Le sujet suit cette chaîne depuis le ressort associé à un canal ionique jusqu’à la régulation d’une touffe entière.

L’épreuve comporte **35 questions, de Q0 à Q34**, à traiter en quatre heures sans calculatrice. On garde un chiffre significatif pour les applications numériques, avec $T\simeq 3\times10^2\,\mathrm K$ à température ambiante.

- **I et II, Q0 à Q14.** Une comparaison d’énergies conduit à la loi de Boltzmann. On en déduit le courant, la raideur puis la stabilité sous force imposée. Les tracés de Q3, Q9 et Q11 se déduisent les uns des autres.
- **III. A, Q15 à Q22.** L’introduction d’une variable d’adaptation transforme la dynamique. L’enjeu est de distinguer la rapidité des oscillations de celle de leur croissance.
- **III. B, Q23 à Q28.** La résonance fait apparaître la limite du modèle linéaire. La difficulté principale consiste à extraire le fondamental du cube d’une vitesse réelle.
- **III. C, Q29 à Q34.** Le bilan des flux ioniques fait intervenir une moyenne temporelle. On cherche dans quelles conditions cette moyenne maintient le système près du seuil d’oscillation.

**Gestion du temps.** On peut consacrer 75 minutes aux deux premières parties, 50 minutes à la dynamique libre, 55 minutes au filtrage et 50 minutes à la régulation, en réservant dix minutes aux vérifications. Les questions Q6, Q15 à Q17 et Q29 permettent de reprendre le fil après une difficulté. En cas de blocage sur les modes propres, l’équation (4) offre un point de départ pour le filtrage.

**Conventions de lecture.** On suit le tableau de la figure 3 et la figure 4. Pour une élongation totale $x$, l’allongement du ressort vaut $x$ si le canal est fermé et $x-d$ s’il est ouvert. L’ouverture détend donc le ressort. La majuscule $X$ désigne la déflexion de la touffe entière.

## I) Question préliminaire

**Rappel de cours.** Pour une force conservative à une dimension, $F_{\mathrm{int}}=-\mathrm dE_p/\mathrm dx$. Pour évaluer l’importance des fluctuations thermiques, on compare une différence d’énergie à $k_BT$ à l’échelle d’un seul élément.

### Q0
> [!INDICATION]
> Déterminer le travail élémentaire nécessaire pour passer de l’allongement $u$ à $u+\mathrm du$. Quelle énergie donne l’échelle de comparaison pour un élément au contact du thermostat ?

#### Solution

Le travail de la force qui étire quasi statiquement le ressort depuis sa longueur à vide est stocké sous forme d’énergie élastique.

$$\Delta E_{\text{él}}=\int_0^d ku\,\mathrm du$$

$$\boxed{\Delta E_{\text{él}}=\frac{kd^2}{2}}$$

$$\Delta E_{\text{él}}\simeq 5\times10^{-21}\,\mathrm J$$

L’énergie thermique $k_BT\simeq 4\times10^{-21}\,\mathrm J$ est du même ordre. **L’agitation thermique peut modifier l’état des éléments.** En particulier, lorsque les énergies des deux états sont proches, retenir systématiquement l’état de plus basse énergie serait injustifié.

> [!METHODE]
> Le rapport $kd^2/(2k_BT)$ est sans dimension. Le comparer à l’unité permet de décider si l’état de plus basse énergie suffit pour décrire un système microscopique. Ici, c’est l’écart entre les énergies **totales** qui peut devenir faible malgré le coût de conformation de dix unités thermiques.

## II) Modèle à extension fixée

Le déplacement est d’abord commandé par la pièce rigide. On pourra donc comparer les deux états d’un canal à géométrie extérieure identique.

## II. A) Statistique d’ouverture d’un canal et ordres de grandeur

**Rappel de cours.** Un système à deux états d’énergies $E_1$ et $E_2$, en contact avec un thermostat, vérifie $P_2/P_1=\exp[-\beta(E_2-E_1)]$. Avec $P_1+P_2=1$, cela détermine chaque probabilité. La même différence d’énergie doit expliquer le sens de variation du courant.

### Q1
> [!INDICATION]
> Dessiner les deux configurations à la même valeur de $x$. Quelles longueurs faut-il introduire dans l’énergie élastique ?

> [!INDICATION]
> Former la différence dans l’ordre demandé puis identifier la pente et le zéro de la fonction affine obtenue.

#### Solution

À déplacement imposé, chaque état associe une énergie de conformation à l’énergie de son ressort. On note $\varepsilon=\varepsilon_O-\varepsilon_F$ le coût de l’ouverture du canal seul.

$$E_F(x)=\varepsilon_F+\frac{kx^2}{2}$$

$$E_O(x)=\varepsilon_O+\frac{k(x-d)^2}{2}$$

En soustrayant, les termes quadratiques en $x$ disparaissent.

$$E(x)=\varepsilon+\frac{kd^2}{2}-kdx$$

L’identification avec $-\phi(x-x_0)$ donne

$$\boxed{\phi=kd}$$

$$\boxed{x_0=\frac d2+\frac{\varepsilon}{kd}}$$

La force $\phi$ est la baisse de tension à l’ouverture. Au-delà de $x_0$, l’économie d’énergie élastique compense le coût de l’ouverture.

> [!PIEGE]
> Le paragraphe sous la figure 3 intervertit les états dans la description de l’extension du canal. Un test physique permet de choisir la bonne convention. Une grande traction doit favoriser l’ouverture. La différence $E_O-E_F$ doit donc décroître quand $x$ augmente.

### Q2
> [!INDICATION]
> Écrire les deux poids statistiques en prenant les énergies de l’élément complet.

> [!INDICATION]
> Normaliser les poids, puis vérifier le sens de variation de la probabilité pour une forte traction.

#### Solution

À l’équilibre avec le thermostat, la probabilité d’un état est proportionnelle à son poids de Boltzmann, avec $\beta=1/(k_BT)$. En divisant les deux poids par celui de l’état ouvert, on obtient

$$p_O(x)=\frac{e^{-\beta E_O(x)}}{e^{-\beta E_O(x)}+e^{-\beta E_F(x)}}$$

$$p_O(x)=\frac{1}{1+\exp[\beta E(x)]}$$

La constante de la formule (1) est donc **négative**.

$$\boxed{\Lambda=-\beta kd}$$

En introduisant la longueur thermique $\ell=k_BT/(kd)$, on a

$$\boxed{p_O(x)=\frac{1}{1+e^{-(x-x_0)/\ell}}}$$

**Vérification du signe.** Pour $x$ très supérieur à $x_0$, le poids de l’état ouvert est beaucoup plus grand que celui de l’état fermé. Le terme exponentiel au dénominateur de (1) doit alors tendre vers zéro. Avec la valeur trouvée pour $\Lambda$, c’est bien le cas.

### Q3
> [!INDICATION]
> Chercher les limites et comparer les probabilités en deux points symétriques autour de $x_0$.

> [!INDICATION]
> Dériver la fonction et regarder où sa pente est la plus grande.

#### Solution

La courbe est une **sigmoïde croissante** entre les asymptotes 0 et 1. Elle est symétrique par rapport au point d’inflexion de coordonnées $(x_0,1/2)$ puisque $p_O(x_0+u)=1-p_O(x_0-u)$.

```text
pO
 1 │                       ╭────────
   │                    ╭──╯
   │                  ╭─╯
½  │·················●
   │               ╭─╯
   │            ╭──╯
 0 └────────────╯────┬──────────────→ x
                     x₀
```

En effet, la dérivée vaut

$$p'_O(x)=\frac{p_O(x)[1-p_O(x)]}{\ell}$$

Elle culmine à $1/(4\ell)$ pour $x=x_0$. Quand $x$ augmente de quelques $\ell$ de part et d’autre du point de demi-ouverture, la population passe d’une majorité de canaux fermés à une majorité de canaux ouverts.

**Échelle horizontale du tracé.** Pour placer d’autres points, on inverse la relation de Q2 en prenant le logarithme du rapport des probabilités.

$$x-x_0=\ell\ln\frac{p_O}{1-p_O}$$

Les probabilités $1/4$ et $3/4$ sont donc atteintes à la même distance $\ell\ln 3$ du centre. Cette inversion resservira pour les extrémités du cycle de Q13.

### Q4
> [!INDICATION]
> **4.a.** Quelle relation entre les deux poids statistiques traduit une demi-ouverture ? Revenir ensuite aux deux allongements possibles du ressort.

> [!INDICATION]
> **4.b.** Utiliser la tangente au point de fonctionnement. Distinguer la déflexion de la touffe de la variation d’extension du lien.

#### Solution

**4.a — Précontrainte.** La demi-ouverture correspond à l’égalité des deux énergies. L’extension imposée $x_r$ de la question 5 est donc $x_0$. Avec l’énergie de conformation donnée, on obtient

$$\boxed{x_r=\frac d2+\frac{10k_BT}{kd}}$$

$$x_r\simeq 2\times10^{-8}\,\mathrm m$$

Le ressort est alors allongé de $x_r$ ou de $x_r-d$ avec la même probabilité. Les tensions correspondantes sont $kx_r$ et $k(x_r-d)$. Elles valent respectivement $1\times10^{-11}\,\mathrm N$ et $9\times10^{-12}\,\mathrm N$. L’allongement moyen est $x_r-d/2$ et la tension moyenne vaut

$$\langle f\rangle_r=k(x_r-d/2)$$

$$\boxed{\langle f\rangle_r=\frac{\varepsilon}{d}}$$

$$\langle f\rangle_r\simeq 1\times10^{-11}\,\mathrm N$$

À ce point, la pente de $p_O$ est maximale. **La cellule est sensible aux petites variations des deux signes** autour du repos.

**4.b — Déflexion.** Au voisinage de ce point, la variation de probabilité est

$$\Delta p_O\simeq\frac{\gamma\Delta X}{4\ell}$$

Pour une variation absolue de $0{,}1$, on trouve

$$X_0\simeq\frac{0{,}4k_BT}{\gamma kd}$$

$$\boxed{X_0\simeq 7\times10^{-9}\,\mathrm m}$$

L’ordre de grandeur est la dizaine de nanomètres.

**Contrôle de la linéarisation.** Passer de $0{,}5$ à $0{,}6$ correspond exactement à

$$\Delta X=\frac{\ell}{\gamma}\ln\frac{3}{2}$$

Le logarithme est proche de $0{,}4$, ce qui confirme l’estimation par la tangente.

> [!PIEGE]
> La géométrie réduit le déplacement transmis au lien. Pour remonter du déplacement du lien à celui de la touffe, on divise par $\gamma$. Une variation relative de 10 % à partir de la demi-ouverture ne représenterait que cinq points de probabilité. Elle diviserait environ par deux la déflexion calculée, sans changer l’échelle nanométrique.

### Q5
> [!INDICATION]
> Écrire le courant moyen en comptant les canaux ouverts. Reporter ensuite la déflexion sinusoïdale dans la loi de Q2.

> [!INDICATION]
> Pour une petite excursion, remplacer la sigmoïde par sa tangente. Pour une grande excursion, suivre une demi-période en repérant les zones de saturation.

#### Solution

On pose $X(t)=x_r/\gamma+X_A\sin(\omega t)$. Dans l’approximation où les canaux suivent instantanément le déplacement, le courant moyen, représentatif d’une grande population, vaut

$$\boxed{I(t)=\frac{Ni}{1+\exp[-(\gamma X_A/\ell)\sin(\omega t)]}}$$

La symétrie de la sigmoïde donne une moyenne temporelle $Ni/2$.

- Pour $X_A\ll X_0$, la linéarisation donne une sinusoïde de faible amplitude.

$$I(t)\simeq\frac{Ni}{2}+\frac{Ni\gamma X_A}{4\ell}\sin(\omega t)$$

- Pour $X_A\gg X_0$, dès que $\gamma X_A\gg\ell$, la sortie sature. Le courant approche un créneau, voisin de $Ni$ pendant l’alternance positive et de zéro pendant l’alternance négative.

```text
Faible amplitude
  Ni │
     │
     │     ╭──────╮
     │  ╭──╯      ╰──╮
Ni/2 ●─╯··············╰─●─╮··············╭─●
     │                     ╰──╮      ╭──╯
     │                        ╰──────╯
     │
   0 └─────────────────────────────────────→ t

Forte amplitude
  Ni ╭──────────────────╮
     │                  │
Ni/2 ●··················●··················●
     │                  │                  │
   0 └──────────────────╰──────────────────╯→ t
```

**Le régime linéaire restitue le mieux la forme et l’amplitude du stimulus.** À saturation, les passages par la moyenne repèrent encore la période, mais une augmentation d’amplitude modifie très peu les plateaux.

> [!METHODE]
> Les deux alternances se correspondent par la relation $I(t+\pi/\omega)=Ni-I(t)$. Avant de tracer, placer les passages par la moyenne et les extrêmes. La saturation conserve les instants de passage par la moyenne et déforme tout le reste de la sinusoïde.

## II. B) Propriétés mécaniques de la touffe ciliaire

**Rappel de cours.** Des ressorts en parallèle ont le même déplacement imposé et leurs forces s’additionnent. Dans une loi force-déplacement non linéaire, la raideur locale est la pente de la tangente. La pente de la droite joignant l’origine au point étudié peut être très différente.

### Q6
> [!INDICATION]
> À extension totale imposée, recenser les configurations de l’élément et appliquer la loi de Hooke dans chacune.

#### Solution

À $x$ fixé, seul l’état du canal est aléatoire. En notant $p=p_O(x)$, la loi de la tension algébrique est

| État | Tension | Probabilité |
|---|---|---|
| Fermé | $kx$ | $1-p$ |
| Ouvert | $k(x-d)$ | $p$ |

La moyenne pondérée des deux tensions donne

$$\boxed{\langle f\rangle=k(x-dp)}$$

Un autre calcul consiste à noter $q$ l’indicatrice de l’ouverture d’un canal. Elle vaut 1 pour un canal ouvert et 0 pour un canal fermé. L’écriture $f=kx-kdq$ permet de moyenner immédiatement en utilisant $\langle q\rangle=p$.

### Q7
> [!INDICATION]
> Utiliser le nombre aléatoire de canaux ouverts comme seule variable aléatoire de la somme des tensions.

> [!INDICATION]
> Comparer les dépendances en $N$ de l’espérance et de l’écart-type de ce nombre.

#### Solution

Si $n$ canaux sont ouverts, la somme des tensions des $N$ ressorts en parallèle vaut

$$F=Nkx-kdn$$

Les ouvertures sont indépendantes à $x$ fixé. Le nombre $n$ suit la loi binomiale de paramètres $N$ et $p$. Son espérance est $Np$ et sa variance $Np(1-p)$. On en déduit

$$\boxed{\Phi(x)=Nk[x-dp_O(x)]}$$

$$\sigma_F=kd\sqrt{Np(1-p)}$$

Hors d’un zéro de la force moyenne,

$$\frac{\sigma_F}{|\Phi|}=\frac{d\sqrt{p(1-p)}}{\sqrt N\,|x-dp|}$$

**Les fluctuations relatives décroissent comme $N^{-1/2}$.** Même à force moyenne nulle, l’écart-type de la force par élément tend vers zéro.

> [!METHODE]
> L’indépendance permet d’additionner les variances. Pour des contributions identiques, l’écart-type de la somme croît comme $\sqrt N$, alors que l’espérance croît comme $N$. Cette justification cesse de s’appliquer si la contrainte imposée couple les ouvertures, comme à la question 14.

### Q8
> [!INDICATION]
> Avant de dériver la force, repérer les deux endroits où le déplacement intervient. Réécrire la dérivée de l’exponentielle à l’aide de $p_O$.

#### Solution

La dérivation de la loi de Boltzmann en Q3 donne $A=1/\ell$, soit $A=\beta kd$. On dérive la force moyenne en tenant compte de la variation du nombre de canaux ouverts.

$$K_{\mathrm{HH}}(x)=Nk[1-dp'_O(x)]$$

$$\boxed{K_{\mathrm{HH}}(x)=Nk\left[1-\beta kd^2p_O(x)(1-p_O(x))\right]}$$

Le second terme traduit la détente des ressorts dont les canaux s’ouvrent pendant l’étirement.

**Détail de la dérivation.** Si $u=e^{-(x-x_0)/\ell}$, on obtient

$$p'_O(x)=\frac{u}{\ell(1+u)^2}$$

Les deux facteurs $1/(1+u)$ et $u/(1+u)$ sont les probabilités des états ouvert et fermé. On comprend ainsi pourquoi l’effet sur la raideur disparaît lorsque l’un des deux états devient très rare.

### Q9
> [!INDICATION]
> Étudier d’abord la raideur comme fonction de la probabilité, comprise entre 0 et 1.

> [!INDICATION]
> Mettre le produit de probabilités sous forme canonique, puis revenir à l’axe des extensions.

#### Solution

Le produit $p(1-p)$ vaut $1/4-(p-1/2)^2$. Il est maximal pour $p=1/2$. La raideur présente donc un **minimum unique**.

$$\boxed{x_{\min}=x_0}$$

$$\boxed{K_{\min}=Nk\left(1-\frac{\beta kd^2}{4}\right)}$$

La courbe est symétrique autour de $x_0$. Elle décroît puis croît, avec la même asymptote $Nk$ aux deux extrémités.

```text
 K
 Nk  ┊┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄
     │──────╮                 ╭──────
     │      ╰──╮           ╭──╯
     │         ╰──╮     ╭──╯
 Kmin│············╰──●──╯
     │               ┊
     └───────────────┴───────────────→ x
                     x₀
```

Ce tracé correspond aux données initiales, pour lesquelles $\beta kd^2/4\simeq 0{,}6$ et le minimum reste positif.

> [!METHODE]
> On peut vérifier le tracé sans calculer de dérivée seconde. Comme $p_O$ augmente continûment de 0 à 1, chaque probabilité intermédiaire est prise une seule fois. Une étude de variation en fonction de $p$ donne donc directement les variations en fonction de $x$.

### Q10
> [!INDICATION]
> Comparer deux petites variations de déplacement produites par le même incrément de force, à deux points de fonctionnement différents.

#### Solution

Avec des canaux bloqués, les $N$ ressorts en parallèle auraient la raideur constante $Nk$. La mobilité des canaux réduit cette raideur dans la zone de transition de $p_O$, sur quelques longueurs $\ell$ autour de $x_0$. C’est la **fenêtre d’amollissement**.

Sur une branche stable, une petite variation de force produit

$$\Delta x\simeq\frac{\Delta F}{K_{\mathrm{HH}}(x)}$$

La déflexion est donc amplifiée dans cette fenêtre, précisément là où $p_O$ réagit le plus à une variation de $x$. Le courant est ainsi très sensible aux faibles forces.

La sensibilité complète du courant à la force fait intervenir les deux mécanismes en série. Là où l’on peut inverser localement $\Phi$,

$$\frac{\mathrm dI}{\mathrm dF}=\frac{Ni\,p'_O(x)}{K_{\mathrm{HH}}(x)}$$

Le numérateur augmente et le dénominateur diminue au voisinage du centre de la fenêtre. Cette formule locale suppose que la branche reste stable au cours de la perturbation.

### Q11
> [!INDICATION]
> Examiner d’abord le signe de la raideur minimale. Que deviennent les pentes de la caractéristique lorsque les canaux sont presque tous dans le même état ?

> [!INDICATION]
> Pour localiser les extrema de force, résoudre une équation du second degré en $p_O$, puis inverser la loi de Q2.

#### Solution

La condition $K_{\min}\leq 0$ définit le seuil

$$\boxed{d_{\min}=2\sqrt{\frac{k_BT}{k}}}$$

$$d_{\min}\simeq 5\times10^{-9}\,\mathrm m$$

À l’égalité, la pente de $\Phi$ s’annule en un point sans changer de signe. **Une plage de raideur strictement négative exige $d>d_{\min}$.**

Dans ce cas, les deux zéros de $K_{\mathrm{HH}}$ correspondent aux probabilités

$$p_\pm=\frac{1\pm\sqrt{1-(d_{\min}/d)^2}}{2}$$

Leurs abscisses s’obtiennent par inversion de la sigmoïde.

$$x_\pm=x_0+\ell\ln\frac{p_\pm}{1-p_\pm}$$

La force croît jusqu’à $F_{\max}=\Phi(x_-)$, décroît jusqu’à $F_{\min}=\Phi(x_+)$, puis croît à nouveau. Ses asymptotes à gauche et à droite sont respectivement $Nkx$ et $Nk(x-d)$.

```text
 Φ
     ↑                                 ╱
 Fmax│·········●                      ╱
     │       ╱   ╲                  ╱
     │     ╱       ╲              ╱
     │   ╱           ╲          ╱
 Fmin│·╱···············╲─────●
     ╱         ┊             ┊
     └─────────┴─────────────┴─────────→ x
               x₋            x₊
```

**Comment construire les deux branches extrêmes ?** Avec presque tous les canaux fermés, la pièce rigide étire tous les ressorts de la longueur imposée. Avec presque tous les canaux ouverts, chaque ressort a rendu la longueur $d$. Cela explique le décalage horizontal $d$ entre les deux asymptotes de même pente.

> [!PIEGE]
> Les données numériques de départ donnent $d<d_{\min}$. Les questions suivantes explorent aussi ce qui se passerait avec une plus grande variation de longueur lors de l’ouverture.

### Q12
> [!INDICATION]
> Sur le dessin de Q11, représenter la commande en force par une droite et compter les intersections.

> [!INDICATION]
> Déplacer très légèrement le système de part et d’autre de chaque intersection. Dans quel sens agit la force résultante ?

#### Solution

À force imposée, les équilibres sont les intersections de l’horizontale de hauteur $F$ avec la courbe précédente. Pour $F_{\min}<F<F_{\max}$, on en trouve trois. On les note $x_1$, $x_2$ et $x_3$ dans l’ordre croissant.

```text
 Φ
   ↑           ╭──╮                ╱
   │         ╱      ╲            ╱
 F │────────●─────────●────────●──────
   │      ╱             ╲    ╱
   │    ╱                 ╰─╯
   └────────┬─────────┬────────┬─────→ x
            x₁        x₂       x₃
            →←        ←→       →←
```

Lorsque la courbe est sous l’horizontale, la résultante $F-\Phi(x)$ est positive et pousse vers la droite. Elle pousse vers la gauche au-dessus de l’horizontale. **Les deux intersections de pente positive sont stables, celle de pente négative est instable.** Il y a bistabilité. À chaque extrémité de l’intervalle, deux équilibres se confondent en un point de tangence. Au-delà, il ne reste qu’un équilibre, stable.

> [!METHODE]
> Un équilibre est stable lorsque la résultante change de signe en passant du positif au négatif avec $x$ croissant. Pour une force imposée constante, la pente de la résultante est l’opposée de celle de la caractéristique mécanique. Sous déplacement imposé, le dispositif extérieur peut au contraire maintenir le système sur la portion décroissante.

### Q13
> [!INDICATION]
> Faire monter l’horizontale de Q12, puis la faire redescendre en suivant l’équilibre stable occupé précédemment.

> [!INDICATION]
> Lorsqu’une branche disparaît, quelle grandeur le dispositif extérieur maintient-il pendant le saut ?

#### Solution

Les extensions initiale et finale sont $x_i=x_0-\ell\ln 99$ et $x_f=x_0+\ell\ln 99$. Les forces associées sont $F_0=\Phi(x_i)$ et $F_1=\Phi(x_f)$.

**Si $d<d_{\min}$**, la courbe est strictement croissante. La montée et la descente parcourent le même arc en sens contraires. L’aire du cycle est nulle.

**Si $d>d_{\min}$**, on suppose que l’on suit chaque équilibre stable jusqu’à sa disparition, sans saut anticipé par activation thermique, et que le balayage couvre les deux plis.

```text
  Sans hystérésis             Avec hystérésis
 F ↑                        F ↑                     ● 1
   │                 ● 1      │                   ╱
   │                ╱         │ Fmax    A ─────→ B
   │        ↗    ╭─╯          │        ↗        ↙
   │         ╭───╯            │       ╱        ╱
   │      ╭──╯    ↙           │ Fmin D ←───── C
   │     ╱                    │     ╱
   │   ● 0                    │   ● 0
   └───────────────────→ x    └─────────────────────→ x
```

À la montée, on suit la branche gauche jusqu’en A, puis on saute à force constante en B sur la branche droite. Au retour, cette branche subsiste jusqu’en C, où l’on saute en D. Les portions entre 0 et D, puis entre B et 1, sont parcourues dans les deux sens.

Le cycle est **horaire** dans le plan $(x,F)$. Le travail fourni $\oint F\,\mathrm dx$ est positif et égal à l’aire de la boucle. La valeur de $x$ dépend donc de l’histoire de la force.

Les probabilités extrêmes prescrites doivent être accessibles sur les branches correspondantes. Pour le cycle complet, il faut $F_0\leq F_{\min}$ et $F_1\geq F_{\max}$. La seule existence de deux plis ne garantit pas qu’un balayage donné les franchisse.

**Vérification des forces de départ et d’arrivée.** La symétrie de $p_O$ donne une symétrie centrale de la courbe de force autour de $(x_0,\Phi(x_0))$. En remplaçant les extensions extrêmes dans la loi de force, il vient

$$F_1-\Phi(x_0)=Nk(\ell\ln 99-0{,}49d)$$

$$\Phi(x_0)-F_0=Nk(\ell\ln 99-0{,}49d)$$

Ces expressions permettent de vérifier que la plage choisie embrasse les deux extrema lorsqu’on précise les paramètres.

> [!PIEGE]
> Un saut à force imposée est horizontal dans ce repère. Bien que le balayage soit lent, le changement de branche est rapide. Si les fluctuations font quitter une branche avant sa disparition, la boucle observée peut être plus petite.

### Q14
> [!INDICATION]
> Réécrire le bilan des tensions en isolant $x$. Que se passe-t-il si le nombre de canaux ouverts augmente d’une unité à force fixée ?

> [!INDICATION]
> Relier le mécanisme obtenu à la compétition entre les deux contributions à la raideur de Q8.

#### Solution

À force constante, la relation de Q7 s’écrit

$$x=\frac{F}{Nk}+\frac{nd}{N}$$

Une ouverture supplémentaire augmente donc $x$ de $d/N$. La tension de chacun des ressorts restés fermés augmente de $kd/N$. Comme $p'_O>0$, **une ouverture favorise les suivantes**.

Une petite hausse $\Delta x$ fait croître en moyenne la fraction ouverte de $p'_O\Delta x$. La détente associée, ramenée à un élément, est $d p'_O\Delta x$. Si elle dépasse l’étirement initial, la force à exercer pour maintenir le nouvel allongement diminue. C’est exactement le critère $d p'_O>1$ de raideur négative.

**Lien avec la statistique.** Pour une ouverture supplémentaire, l’augmentation du nombre moyen d’ouvertures prédite par la variation de $x$ est de l’ordre de $Np'_O(x)\,d/N$. Lorsque ce nombre dépasse l’unité, la modification du partage des tensions peut déclencher une suite d’ouvertures. C’est l’interprétation collective de la branche instable.

## III) Réponse en fréquence de la touffe ciliaire

La partie III ajoute une adaptation de la position de demi-ouverture et un frottement fluide. Garder séparées la variable mécanique $x$ et la position $x_0$ de demi-ouverture permet de comprendre comment naissent les oscillations.

## III. A) Dynamique d’une touffe ciliaire libre et acouphènes

**Rappel de cours.** Pour un mode $e^{st}$, la partie réelle de $s$ commande l’enveloppe et la partie imaginaire commande la phase. Deux équations différentielles du premier ordre couplées peuvent produire des oscillations, même lorsque l’inertie mécanique est négligeable.

### Q15
> [!INDICATION]
> Isoler les canaux du reste du dispositif et préciser le sens de la force des ressorts. Examiner la résultante après une petite perturbation de l’équilibre.

#### Solution

Les ressorts tirent les canaux vers leur point d’attache. Par action et réaction et en négligeant les fluctuations collectives, leur résultante est $-\Phi(x)\vec e_x$. Pour que $x_0$ soit un équilibre, la force extérieure doit la compenser. À demi-ouverture,

$$F_c=\Phi(x_0)$$

$$F_c=Nk(x_0-d/2)$$

$$\boxed{F_c=\frac{N\varepsilon}{d}}$$

Un écart $u$ à cet équilibre entraîne une résultante algébrique $-K_{\mathrm{HH}}(x_0)u$ au premier ordre. L’écart est amplifié si **$K_{\mathrm{HH}}(x_0)<0$**, donc si $d>d_{\min}$.

> [!PIEGE]
> On maintient ici la demi-ouverture avec une force extérieure constante. À la question suivante on retire cette force, puis en Q17 on laisse le seuil d’ouverture se déplacer. Il faudra donc déterminer à nouveau l’équilibre.

### Q16
> [!INDICATION]
> Écrire d’abord la dynamique avec l’inertie. Estimer la vitesse et l’accélération à l’aide d’une même variation de position et de la durée $\tau$.

#### Solution

En l’absence de force extérieure imposée, le principe fondamental de la dynamique projeté sur l’axe du mouvement donne

$$m\ddot x=-\lambda\dot x-\Phi(x)$$

Pour une variation sur la durée $\tau$, le rapport du terme inertiel au frottement est de l’ordre de $m/(\lambda\tau)\ll1$. Il reste

$$\boxed{\lambda\dot x=-Nk[x-dp_O(x)]}$$

**Contrôle par les échelles.** Pour une excursion de longueur $u$, les ordres de grandeur des forces d’inertie et de frottement sont respectivement $mu/\tau^2$ et $\lambda u/\tau$. Leur rapport ne dépend pas de $u$. L’équation réduite ne décrit pas le très court transitoire inertiel de durée $m/\lambda$.

### Q17
> [!INDICATION]
> Annuler les deux dérivées, en commençant par la loi d’adaptation. À quel endroit de la courbe de Q3 le système se trouve-t-il alors ?

#### Solution

Désormais, $x_0$ est une variable interne et $p_O$ dépend de l’écart $x-x_0$. À l’état stationnaire, l’équation (2) impose $b=a$. L’écart nul entraîne $p_O=1/2$. L’annulation de la résultante de Q16 exige alors

$$\boxed{a=\frac d2}$$

$$\boxed{b=\frac d2}$$

**Interprétation.** Tant que le déplacement reste au-dessus de la position de demi-ouverture, l’équation (2) fait croître cette position. À déplacement constant, l’écart se referme exponentiellement avec le temps $1/\alpha$. Le retard de cette adaptation va jouer un rôle dans la stabilité.

### Q18
> [!INDICATION]
> Déterminer l’argument complet de la sigmoïde après translation de l’origine des deux coordonnées.

> [!INDICATION]
> Développer la probabilité autour de cet argument au repos. Vérifier que les termes constants disparaissent de l’équation mécanique.

#### Solution

L’écart à introduire dans la sigmoïde est $y-y_0$. Au premier ordre,

$$p_O\simeq\frac12+\frac{\beta kd}{4}(y-y_0)$$

En reportant dans l’équation de Q16, le terme constant disparaît puisque $a=d/2$. Les paramètres cherchés sont

$$\boxed{\kappa=\frac{Nk}{\lambda}}$$

$$\boxed{\nu=\frac{\beta kd^2}{4}}$$

On retrouve le système (3).

$$\boxed{\dot y=-\kappa[(1-\nu)y+\nu y_0]}$$

$$\boxed{\dot y_0=\alpha(y-y_0)}$$

Le paramètre $\kappa$ est un taux de relaxation et $\nu$ est sans dimension.

Le regroupement qui fixe les signes peut se faire avant multiplication par $-Nk/\lambda$.

$$x-dp_O\simeq y-\nu(y-y_0)$$

Si les deux coordonnées se déplacent également, le canal garde la même probabilité d’ouverture. La variation de force est alors celle d’un faisceau de ressorts ordinaires. Si au contraire $y_0$ reste nul, on retrouve la raideur minimale de Q9.

$$K_{\min}=Nk(1-\nu)$$

### Q19
> [!INDICATION]
> Transformer chaque dérivée en multiplication par le même nombre $s$. À quelle condition le système homogène admet-il un mode non nul ?

#### Solution

Après substitution des modes exponentiels, le système homogène sur les amplitudes s’écrit

$$\begin{pmatrix}s+\kappa(1-\nu)&\kappa\nu\\-\alpha&s+\alpha\end{pmatrix}\begin{pmatrix}C\\C_0\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

Il existe un couple non nul si et seulement si le déterminant est nul. Le terme constant se réduit à $\alpha\kappa$, d’où

$$\boxed{s^2+[\alpha+\kappa(1-\nu)]s+\alpha\kappa=0}$$

> [!METHODE]
> Le déterminant évite de diviser par une amplitude susceptible de s’annuler. Pour contrôler le résultat, donner à $s$ la dimension d’un inverse de temps. Les trois termes de l’équation caractéristique ont alors la dimension d’une pulsation au carré.

### Q20
> [!INDICATION]
> Comparer les deux contributions au discriminant avant d’effectuer une approximation.

> [!INDICATION]
> Séparer le facteur qui fixe la durée d’une oscillation de celui qui change son amplitude d’un cycle à l’autre.

#### Solution

Notons $D=\alpha+\kappa(1-\nu)$ et $\omega_0=\sqrt{\alpha\kappa}$. Le coefficient $D$ est au plus d’ordre $\alpha$. L’hypothèse $\kappa\gg\alpha$ assure donc $D^2\ll 4\omega_0^2$. Les racines sont

$$s_\pm=-\frac{D}{2}\pm i\sqrt{\omega_0^2-\frac{D^2}{4}}$$

En séparant les parties réelle et imaginaire à l’ordre dominant,

$$\boxed{\operatorname{Re}s_\pm=-\frac{\alpha+\kappa(1-\nu)}{2}}$$

$$\boxed{\operatorname{Im}s_\pm\simeq\pm\sqrt{\alpha\kappa}}$$

Les deux variables oscillent avec la même période rapide et une enveloppe exponentielle lente.

$$T_{\mathrm{osc}}\simeq\frac{2\pi}{\sqrt{\alpha\kappa}}$$

$$\boxed{t_{\mathrm{env}}=\frac{2}{|D|}}$$

Le temps d’enveloppe est typiquement d’ordre $1/\alpha$. Il diverge si les deux contributions à $D$ se compensent.

**Pourquoi conserver le terme en $D$ ?** Sa contribution relative à la pulsation est petite, car

$$\frac{D^2}{4\omega_0^2}=O\left(\frac{\alpha}{\kappa}\right)$$

Mais c’est la seule contribution à la partie réelle. Un mode réel s’écrit, pour des constantes réelles $U$ et $V$ et la pulsation $\omega_{\mathrm d}=|\operatorname{Im}s_+|$,

$$y(t)=e^{-Dt/2}\left[U\cos(\omega_{\mathrm d}t)+V\sin(\omega_{\mathrm d}t)\right]$$

L’exponentielle donne le temps au bout duquel l’amplitude est multipliée ou divisée par $e$. La parenthèse donne la durée séparant deux oscillations.

### Q21
> [!INDICATION]
> Utiliser le signe du produit et celui de la somme des deux racines. Examiner aussi le cas de racines conjuguées.

> [!INDICATION]
> Pour orienter une trajectoire, calculer la composante verticale de la vitesse en un point de l’axe horizontal.

#### Solution

Les racines ont pour produit $\alpha\kappa>0$ et pour somme $-D$. Elles ont toutes deux une partie réelle négative si $D>0$, qu’elles soient réelles ou conjuguées. Le seuil est donc

$$\boxed{\nu_c=1+\frac{\alpha}{\kappa}}$$

On a $D=\kappa(\nu_c-\nu)$. Dans le régime oscillant de Q20, les trajectoires du plan $(y,y_0)$ s’enroulent autour de l’origine. Sur le demi-axe $y>0$ où $y_0=0$, la vitesse verticale est positive. Les spirales tournent donc dans le sens trigonométrique.

- **Pour $\nu<\nu_c$**, les oscillations s’amortissent et la trajectoire converge vers l’origine.
- **Pour $\nu=\nu_c$**, l’approximation linéaire donne des ellipses parcourues à la pulsation $\omega_0$.
- **Pour $\nu>\nu_c$**, les oscillations croissent exponentiellement au départ. La trajectoire s’écarte de l’origine jusqu’à ce que les non-linéarités interviennent.

Loin du seuil, si $|D|\geq 2\omega_0$, les racines sont réelles. Le critère de stabilité reste le même, mais l’évolution ne présente plus ces oscillations.

**Tracer le portrait de phase.** Pour une même racine, le rapport des amplitudes vaut

$$\frac{C_0}{C}=\frac{\alpha}{s+\alpha}$$

Au seuil, l’argument de ce rapport est négatif pour $s=i\omega_0$. Le maximum de $y_0$ vient donc après celui de $y$. En partant du demi-axe horizontal positif, faire tourner le point vers le haut, puis resserrer ou élargir les tours selon le signe de la partie réelle.

> [!PIEGE]
> La raideur statique change de signe à $\nu=1$. Le seuil dynamique est légèrement plus élevé. Dans l’intervalle $1<\nu<\nu_c$, la variable interne mobile stabilise un équilibre qui serait instable si le seuil d’ouverture était bloqué.

### Q22
> [!INDICATION]
> Faire tendre le coefficient d’amortissement vers zéro dans la formule de Q20, puis évaluer la pulsation en unités SI.

> [!INDICATION]
> Reconstituer la chaîne de conversion entre un mouvement spontané de la touffe et un signal transmis au cerveau.

#### Solution

Du côté instable, la partie imaginaire tend en valeur absolue vers $\omega_0$. Avec les données de l’énoncé, $\kappa\simeq 10^6\,\mathrm{s^{-1}}$.

$$\omega_0=\sqrt{\frac{\alpha Nk}{\lambda}}$$

$$\boxed{\omega_0\simeq 10^2\,\mathrm{rad\,s^{-1}}}$$

La fréquence $\omega_0/(2\pi)$ est de l’ordre de $2\times10^1\,\mathrm{Hz}$, à la limite basse de l’audible. Si la régulation est défaillante, une fluctuation suffit à amorcer des oscillations spontanées. L’écart $y-y_0$ module alors l’ouverture des canaux et le courant ionique. **Un signal nerveux périodique peut ainsi être produit en l’absence d’onde sonore**, ce qui rend compte d’un acouphène dans ce modèle.

> [!METHODE]
> La pulsation est la moyenne géométrique de deux taux très différents. Avec les valeurs données, le produit $\alpha\kappa$ est d’ordre $10^4\,\mathrm{s^{-2}}$. Prendre la racine puis diviser par $2\pi$ seulement pour passer aux hertz. Le calcul suppose ici que $\nu$ est réglé au voisinage du seuil, comme le demande l’énoncé.

## III. B) Filtrage non linéaire

**Rappel de cours.** La convention complexe du sujet écrit un signal réel comme la somme de deux exponentielles conjuguées. Si $u(t)=Ue^{i\omega t}+U^*e^{-i\omega t}$, sa valeur de crête est $2|U|$. Dériver multiplie le coefficient de rang $p$ par $ip\omega$. Pour un produit, on additionne les rangs des facteurs.

### Q23
> [!INDICATION]
> Revenir au bilan des forces avant division par le coefficient de frottement. La loi d’adaptation contient-elle la force appliquée ?

#### Solution

La force supplémentaire agit dans le bilan des forces sur les canaux. La loi d’évolution du seuil interne est inchangée. On obtient

$$\boxed{\dot y=-\kappa[(1-\nu)y+\nu y_0]+\frac{F_a(t)}{\lambda}}$$

$$\boxed{\dot y_0=\alpha(y-y_0)}$$

La force est appliquée à la pièce commune. Elle s’ajoute une seule fois au bilan portant sur les $N$ canaux. Après division par $\lambda$, le terme de forçage a les dimensions d’une vitesse.

### Q24
> [!INDICATION]
> Introduire aussi une amplitude complexe pour $y_0$ et utiliser la seconde équation pour l’éliminer.

> [!INDICATION]
> Retrouver le polynôme de Q19 à une valeur imaginaire de $s$. Étudier les limites du module et le point où le dénominateur devient petit.

#### Solution

Notons $y_{0a}$ le coefficient de $e^{i\omega t}$ dans $y_0$. La seconde équation donne

$$y_{0a}=\frac{\alpha}{\alpha+i\omega}y_a$$

En reportant dans la première et en utilisant la normalisation de $F_a$ par $\lambda$, on trouve

$$\frac{y_a}{f_0}=\frac{\alpha+i\omega}{\omega_0^2-\omega^2+iD\omega}$$

Au point critique, $D=0$. Pour $\omega\ne\omega_0$, la solution particulière demandée a pour coefficient

$$\boxed{y_a=\frac{\alpha+i\omega}{\omega_0^2-\omega^2}f_0}$$

Le coefficient de $e^{-i\omega t}$ est son conjugué. Le gain vaut

$$\boxed{g(\omega)=\frac{\sqrt{\alpha^2+\omega^2}}{|\omega_0^2-\omega^2|}}$$

Il part de $1/\kappa$, croît jusqu’à l’asymptote verticale en $\omega_0$, puis décroît vers zéro comme $1/\omega$. À la résonance exacte, le modèle linéaire critique n’admet **aucune solution forcée périodique bornée** pour $f_0\ne 0$.

```text
   Au seuil                   Juste sous le seuil
 g ↑         ╱ ┊ ╲          g ↑            ╭╮
   │        ╱  ┊  ╲           │           ╱  ╲
   │       ╱   ┊   ╲          │          ╱    ╲
   │     ╱     ┊    ╰──╮      │        ╱      ╰──╮
1/κ●───╯       ┊       ╰╮  1/κ●──────╯           ╰╮
   │           ┊        ╰─    │                   ╰─
   └───────────┴────────→ ω   └────────────┴────────→ ω
               ω₀                          ω₀
```

Pour $\nu$ légèrement inférieur à $\nu_c$, l’amortissement positif arrondit le pic et le rend fini. Son maximum est au voisinage de **$\omega_0=\sqrt{\alpha\kappa}$**.

**Détail de l’élimination.** Le coefficient de fréquence positive de la première équation vérifie

$$[i\omega+\kappa(1-\nu)]y_a+\kappa\nu y_{0a}=f_0$$

Multiplier par $\alpha+i\omega$ élimine le dénominateur de $y_{0a}$. Le coefficient de $y_a$ est alors le polynôme caractéristique de Q19 évalué en $i\omega$. Le module pour $D>0$ s’écrit

$$g(\omega)=\frac{\sqrt{\alpha^2+\omega^2}}{\sqrt{(\omega_0^2-\omega^2)^2+D^2\omega^2}}$$

À $\omega_0$, le dénominateur vaut $D\omega_0$. Il reste petit mais non nul juste sous le seuil.

> [!PIEGE]
> Au seuil, les oscillations libres ne s’amortissent plus. Hors résonance, on a isolé une solution particulière à la pulsation imposée. À la résonance, un terme proportionnel à $t e^{i\omega_0t}$ apparaît dans la solution linéaire, d’où la nécessité de conserver une non-linéarité.

### Q25
> [!INDICATION]
> Chercher une combinaison de la première équation et de sa dérivée qui fasse apparaître le membre de gauche de $\dot y_0+\alpha y_0=\alpha y$.

#### Solution

On dérive la première équation de Q23 et on lui ajoute $\alpha$ fois cette même équation avant dérivation. Le terme en $\dot y_0+\alpha y_0$ se remplace par $\alpha y$. Après regroupement,

$$\ddot y+D\dot y+\omega_0^2y=\frac{\alpha}{\lambda}F_a+\frac{1}{\lambda}\dot F_a$$

Puisque $D=\kappa(\nu_c-\nu)$, c’est bien l’équation (4) privée du terme cubique, avec

$$\boxed{B_1=\frac{\alpha}{\lambda}}$$

$$\boxed{B_2=\frac{1}{\lambda}}$$

> [!METHODE]
> Une vérification rapide consiste à remplacer les dérivées par $i\omega$ dans l’équation obtenue. Le second membre a alors pour coefficient $(\alpha+i\omega)f_0$, ce qui restitue le numérateur de la fonction de transfert précédente.

### Q26
> [!INDICATION]
> Écrire une vitesse sinusoïdale réelle avec ses deux fréquences signées et développer son cube.

> [!INDICATION]
> Répéter le raisonnement avec les rangs obtenus à la première étape. Quelle propriété des rangs est conservée ?

#### Solution

La dérivation conserve les pulsations. Pour une vitesse sinusoïdale, le cube fait intervenir les sommes de trois pulsations prises parmi $\omega$ et $-\omega$. On obtient d’abord **le fondamental et l’harmonique 3**, avec leurs conjugués. Le mélange ultérieur des harmoniques ne crée que des rangs impairs, car la somme de trois entiers impairs est impaire.

On peut donc chercher une réponse forcée changeant de signe par translation d’une demi-période, comme l’excitation. La série de Fourier correspondante s’écrit, pour $k$ parcourant tous les entiers relatifs,

$$\boxed{y(t)=\sum_{k} y_{2k+1}e^{i(2k+1)\omega t}}$$

La réalité de $y$ impose

$$\boxed{y_{-p}=y_p^*}$$

**Pourquoi la symétrie de l’excitation se retrouve-t-elle dans la réponse ?** Au seuil, si $u$ et $v$ sont deux solutions périodiques de même période que la force, leur différence $w=u-v$ vérifie un bilan sans forçage.

$$\frac{\mathrm d}{\mathrm dt}\left(\frac{\dot w^2+\omega_0^2w^2}{2}\right)=-\delta(\dot u-\dot v)(\dot u^3-\dot v^3)$$

Le cube est strictement croissant. L’énergie de la différence décroît au sens large et elle est périodique, donc constante. Les vitesses coïncident et l’équation impose ensuite $w=0$. Or $-u(t+\pi/\omega)$ répond à la même excitation que $u(t)$. L’unicité de la réponse périodique, si elle existe, impose donc la symétrie utilisée.

### Q27
> [!INDICATION]
> Comparer le facteur issu de l’oscillateur linéaire pour le fondamental et pour ses premiers multiples. Tenir compte des rangs négatifs.

> [!INDICATION]
> Dans le cube de la vitesse, conserver les produits dont les trois rangs ont pour somme 1. Compter leurs permutations.

#### Solution

Il faut comprendre la comparaison de l’énoncé pour $|2k+1|\geq3$. En effet, $k=-1$ donne $|y_{-1}|=|y_1|$.

Au seuil, le facteur linéaire du rang $p$ est $\omega_0^2-p^2\omega^2$. Près de $\omega_0$, il est petit aux rangs $\pm1$. Pour les autres rangs impairs, son module tend vers $(p^2-1)\omega_0^2$, soit au minimum $8\omega_0^2$. Ces harmoniques ne sont excitées que par le terme cubique. Pour une faible excitation, le premier terme en $y_3$ est ainsi d’ordre $\delta\omega^3|y_1|^3/(8\omega_0^2)$, petit devant $|y_1|$.

À l’ordre dominant, on retient donc

$$y(t)\simeq y_1e^{i\omega t}+y_1^*e^{-i\omega t}$$

Posons $v_1=i\omega y_1$. Pour obtenir le rang 1 dans le cube de la vitesse, on choisit deux fois le rang 1 et une fois le rang $-1$, de trois façons. Il vient

$$[(\dot y)^3]_1=3v_1^2v_1^*$$

$$[(\dot y)^3]_1=3i\omega^3|y_1|^2y_1$$

La projection de (4) sur le fondamental donne l’équation cubique

$$\boxed{\left(\omega_0^2-\omega^2+3i\delta\omega^3|y_1|^2\right)y_1=(\alpha+i\omega)f_0}$$

**Contrôle du terme négligé.** Au rang 3, le cube de la vitesse fournit d’abord $(i\omega y_1)^3$. La première estimation de l’harmonique correspondante est

$$y_3\simeq-\frac{\delta(i\omega y_1)^3}{\omega_0^2-9\omega^2}$$

À la résonance, le rapport des modules est de l’ordre de $\delta\omega_0|y_1|^2/8$. Il tend vers zéro avec l’amplitude du mouvement.

> [!PIEGE]
> Prendre la partie réelle après avoir élevé une seule exponentielle au cube ferait disparaître le fondamental. Il faut former la vitesse réelle avec les deux fréquences signées avant de la multiplier par elle-même.

### Q28
> [!INDICATION]
> **28.a.** Passer au module au carré pour éliminer la phase. Comparer les deux termes en amplitude lorsque la fréquence est accordée, puis à désaccord fixé.

> [!INDICATION]
> **28.b.** Imaginer la réponse de plusieurs touffes différemment accordées à un même son composé de deux fréquences.

#### Solution

**28.a — Gain.** En posant $R=|y_1|^2$ et en prenant le module au carré de l’équation précédente, on obtient

$$9\delta^2\omega^6R^3+(\omega_0^2-\omega^2)^2R=(\alpha^2+\omega^2)|f_0|^2$$

À la résonance, le terme linéaire en $R$ disparaît. Il reste

$$3\delta\omega_0^3|y_1|^3=\sqrt{\alpha^2+\omega_0^2}\,|f_0|$$

$$\boxed{\frac{|y_1|}{|f_0|}=\left(\frac{\sqrt{\alpha^2+\omega_0^2}}{3\delta\omega_0^3}\right)^{1/3}|f_0|^{-2/3}}$$

Le gain devient arbitrairement grand quand le stimulus tend vers zéro, alors que le déplacement tend vers zéro comme $|f_0|^{1/3}$.

À désaccord fixé non nul, pour $3\delta\omega^3R\ll|\omega_0^2-\omega^2|$, le terme linéaire domine. Le gain devient **indépendant de l’amplitude** à faible excitation.

$$\frac{|y_1|}{|f_0|}\simeq\frac{\sqrt{\alpha^2+\omega^2}}{|\omega_0^2-\omega^2|}$$

**28.b — Intérêt auditif.** Chaque touffe proche du seuil amplifie surtout les sons faibles dont la fréquence est voisine de sa fréquence propre. Les diverses fréquences propres permettent de couvrir une large bande tout en séparant les composantes d’un son. La loi en racine cubique réduit le contraste entre niveaux forts et faibles à la sortie. **Sensibilité, sélectivité et compression** sont ainsi compatibles.

**Exemple de compression.** Dans la plage où la loi en racine cubique s’applique, multiplier l’amplitude du stimulus par huit multiplie celle de la réponse par deux. Le gain est donc divisé par quatre. Hors résonance et à faible niveau, le même changement d’entrée multiplie le déplacement par huit.

> [!METHODE]
> Pour tester le domaine linéaire, comparer les deux termes en facteur de $y_1$ en Q27. Même un petit terme cubique peut dominer si le désaccord de fréquence est encore plus petit.

## III. C) Mécanisme spontané de positionnement au point critique

**Rappel de cours.** La moyenne d’une dérivée sur une période est nulle en régime périodique. La moyenne d’un carré conserve en revanche des produits de fréquences opposées. C’est ainsi qu’une vibration de moyenne nulle peut agir sur une concentration moyenne.

### Q29
> [!INDICATION]
> Examiner séparément l’évolution sans ouverture et celle à fraction ouverte fixée. Quelles unités doit avoir $J_0$ ?

#### Solution

Le terme $-c/\tau$ décrit la disparition d’ions du compartiment considéré, par exemple par transport vers l’extérieur de la cellule. Si tous les canaux restent fermés, $c$ décroît exponentiellement avec la constante de temps $\tau$.

Le terme $J_0p_O$ modélise **l’entrée des ions par les canaux ouverts**. Le débit d’entrée par unité de volume vaut $J_0$ quand ils sont tous ouverts. Il s’exprime en unités de concentration par unité de temps. À ouverture constante, les deux effets se compensent pour

$$c_{\mathrm{eq}}=\tau J_0p_O$$

On utilise désormais la loi locale de la partie III. C, avec une faible ouverture au repos $a_0=p_O(0)$.

> [!PIEGE]
> L’énoncé change la loi d’ouverture pour cette partie. Réutiliser la valeur $1/2$ des questions précédentes imposerait une entrée ionique au repos que ce nouveau modèle ne suppose plus. La constante de temps $\tau$ désigne ici celle de la concentration ionique.

### Q30
> [!INDICATION]
> **30.a.** Identifier les composantes de l’entrée ionique quand le déplacement est une sinusoïde d’amplitude lentement variable. Étudier la réponse du premier ordre à chacune d’elles.

> [!INDICATION]
> **30.b.** Avant de moyenner, par quelle exponentielle faut-il multiplier $c$ pour rendre constante la composante recherchée ?

#### Solution

**30.a — Séparation des temps.** Près du seuil et à faible amplitude, la dynamique libre est dominée par l’oscillateur de pulsation $\omega_0$. On se place assez près du seuil pour que $\kappa|\nu-\nu_c|\ll\omega_0$, avec un amortissement cubique faible sur une période. On écrit $y(t)\simeq y_a(t)e^{i\omega_0t}+y_a^*(t)e^{-i\omega_0t}$, où l’amplitude complexe varie peu sur une période. À l’ordre linéaire, la source $J_0(a_0+a_1y)$ comporte une partie constante et un fondamental.

Comme l’équation (6) est linéaire en $c$, on cherche

$$\boxed{c(t)\simeq c_0(t)+c_1(t)e^{i\omega_0t}+c_1^*(t)e^{-i\omega_0t}}$$

L’identification des composantes lentes et oscillantes donne, à cet ordre,

$$\dot c_0+\frac{c_0}{\tau}=J_0a_0$$

$$\dot c_1+(\tau^{-1}+i\omega_0)c_1=J_0a_1y_a$$

La **relaxation ionique** se fait sur $\tau\gg 1/\omega_0$. On inclut le transitoire réel en $e^{-t/\tau}$ dans $c_0$. Le coefficient oscillant suit alors l’enveloppe lente du mouvement.

$$c_1\simeq\frac{J_0a_1y_a}{\tau^{-1}+i\omega_0}$$

Si l’adaptation ionique pilote cette enveloppe, les deux coefficients évoluent sur l’échelle $\tau$. Plus généralement, $c_1$ suit le temps de variation de $y_a$, qui peut aussi dépendre de l’écart au seuil.

**30.b — Extraction des coefficients.** Notons $T_0=2\pi/\omega_0$. En gelant les enveloppes pendant une période, toute exponentielle de rang entier non nul a une moyenne nulle. On définit donc les projections locales

$$\boxed{c_0(t)=\frac{1}{T_0}\int_t^{t+T_0}c(t')\,\mathrm dt'}$$

$$\boxed{c_1(t)=\frac{1}{T_0}\int_t^{t+T_0}c(t')e^{-i\omega_0t'}\,\mathrm dt'}$$

La seconde projection ramène le terme de rang 1 au rang zéro. L’identification avec les enveloppes est exacte si elles sont constantes sur la période.

**Origine des deux échelles.** Si $y_a$ est constant, la réponse à la composante oscillante s’obtient par le facteur $1/(\tau^{-1}+i\omega_0)$. La solution libre de l’équation sur $c$ est proportionnelle à une exponentielle réelle décroissante. La réponse conserve donc l’oscillation rapide, avec un déphasage proche de $-\pi/2$, sur un fond qui se réajuste lentement.

> [!METHODE]
> Une moyenne sur la période est une projection sur le rang zéro. Pour extraire le rang 1, on le décale vers zéro. Le terme conjugué se retrouve alors au rang $-2$ et disparaît à la moyenne.

### Q31
> [!INDICATION]
> Comparer la concentration atteinte en l’absence d’oscillations à celle qui annule l’amortissement linéaire.

> [!INDICATION]
> Pour déterminer de quel côté du seuil une oscillation peut subsister, former un bilan d’énergie sur une période.

#### Solution

La concentration correspondant au seuil est $c_*=(\nu_0-\nu_c)/\chi$. Au départ, $c_0>c_*$ et les oscillations s’amortissent. Au repos, l’entrée résiduelle ramène $c_0$ vers $c_{\mathrm r}=\tau J_0a_0$. Pour que la baisse de concentration permette le franchissement du seuil, il faut

$$\boxed{\tau J_0a_0<c_*}$$

Alors $\nu$ augmente au-delà de $\nu_c$. Une fluctuation amorce des oscillations qui grandissent. Si elles augmentent l’ouverture **moyenne**, l’apport ionique s’accroît, $c_0$ remonte et $\nu$ diminue. Cette rétroaction et la dissipation cubique limitent l’amplitude. La condition sur l’ouverture moyenne sera précisée en Q33.

En régime périodique établi, $c_0$ et donc $\nu$ sont constants. En multipliant (4) sans forçage par $\dot y$ et en moyennant sur un cycle, les dérivées de $\dot y^2/2$ et de $\omega_0^2y^2/2$ disparaissent. On obtient

$$\kappa(\nu-\nu_c)\langle\dot y^2\rangle=\delta\langle\dot y^4\rangle$$

Pour une oscillation non nulle, le membre de droite est strictement positif. **Le régime permanent oscillant vérifie $\nu>\nu_c$.** Si l’entrée au repos est trop grande, un régime stationnaire sans oscillations reste possible.

**Interprétation du bilan.** La dérivée de l’énergie quadratique associée à l’oscillateur libre s’écrit

$$\frac{\mathrm d}{\mathrm dt}\left(\frac{\dot y^2+\omega_0^2y^2}{2}\right)=\kappa(\nu-\nu_c)\dot y^2-\delta\dot y^4$$

Le dernier terme dissipe toujours de l’énergie. Pour compenser cette perte, le premier terme doit en fournir. Pour une très petite vitesse, le terme quadratique domine. Quand la vitesse augmente, le terme de degré quatre peut arrêter la croissance.

> [!PIEGE]
> Le repos exact avec une vitesse nulle reste une solution même après le changement de stabilité. Une perturbation, par exemple d’origine thermique, est nécessaire pour amorcer le mouvement.

### Q32
> [!INDICATION]
> Distinguer la concentration instantanée de celle qui intervient dans la loi de couplage. Examiner le produit d’une modulation lente par une sinusoïde rapide.

> [!INDICATION]
> Reprendre la projection de Q27 pour l’oscillation libre, en rétablissant l’amortissement linéaire.

#### Solution

Le paramètre $\nu$ ne dépend que de la moyenne $c_0$. Il varie à l’échelle lente de l’adaptation, typiquement $\tau$. Une modulation lente à la pulsation $\Omega$ multiplie le fondamental de la vitesse et crée les pulsations $\omega_0\pm\Omega$, avec $|\Omega|\ll\omega_0$. Le terme moyen conserve la pulsation $\omega_0$. Il n’y a pas de mélange direct avec $c_1$.

Sur une période rapide, on peut donc **geler $\nu$**. Près du seuil, le terme cubique engendre aussi une composante à $3\omega_0$, loin de la résonance. En régime établi, on conserve le fondamental

$$y(t)\simeq y_ae^{i\omega_0t}+y_a^*e^{-i\omega_0t}$$

Les termes $\ddot y$ et $\omega_0^2y$ se compensent. En utilisant la projection du cube calculée en Q27, il reste

$$i\omega_0y_a\left[\kappa(\nu_c-\nu)+3\delta\omega_0^2|y_a|^2\right]=0$$

Sur la branche oscillante,

$$\boxed{|y_a|^2=\frac{\kappa}{3\delta\omega_0^2}(\nu_0-\nu_c-\chi c_0)}$$

Cette amplitude est celle de l’oscillation établie pour la valeur considérée de $c_0$.

**Vérification indépendante par l’énergie.** Pour une sinusoïde de déplacement de crête $2|y_a|$, les moyennes des puissances de la vitesse sont

$$\langle\dot y^2\rangle=2\omega_0^2|y_a|^2$$

$$\langle\dot y^4\rangle=6\omega_0^4|y_a|^4$$

Le quotient de la seconde moyenne par la première dans le bilan de Q31 redonne le facteur $3\omega_0^2|y_a|^2$.

> [!PIEGE]
> La constance de $\nu$ est locale à l’échelle d’une période. Pendant l’adaptation, les amplitudes peuvent encore évoluer. C’est pour une oscillation d’amplitude établie que le bilan entre amplification et dissipation devient une égalité algébrique.

### Q33
> [!INDICATION]
> Moyenner le bilan ionique sur une période. Développer le carré du déplacement réel avant de prendre sa moyenne.

> [!INDICATION]
> Éliminer l’amplitude entre ce bilan et Q32. Quel coefficient de la loi d’ouverture permet une rétroaction sur la concentration moyenne ?

#### Solution

En régime périodique, la concentration retrouve sa valeur après chaque période. En moyennant l’équation (6), on obtient, avec la moyenne définie en (7),

$$\boxed{c_0=\tau J_0\langle p_O\rangle}$$

Notons $R=|y_a|^2$. La moyenne de $y$ est nulle. Dans le carré de $y$, le produit croisé est le seul terme constant, donc $\langle y^2\rangle=2R$. La loi quadratique donne

$$c_0=\tau J_0(a_0+2a_2R)$$

Pour résoudre conjointement cette relation et celle de Q32, posons

$$L=\tau J_0$$

$$h=\frac{3\delta\omega_0^2}{\kappa}$$

$$\Delta_0=\nu_0-\nu_c$$

Comme $hR=\Delta_0-\chi c_0$, l’élimination de $c_0$ fournit

$$(h+2\chi La_2)R=\Delta_0-\chi La_0$$

On en déduit les deux grandeurs demandées.

$$\boxed{|y_a|^2=\frac{\Delta_0-\chi La_0}{h+2\chi La_2}}$$

$$\boxed{c_0=L\,\frac{ha_0+2a_2\Delta_0}{h+2\chi La_2}}$$

L’écart résiduel au point critique vaut

$$\boxed{\nu-\nu_c=\frac{\Delta_0-\chi La_0}{1+2\chi La_2/h}}$$

Une ouverture au repos assez faible pour que $\chi La_0<\Delta_0$ permet le démarrage. Une **courbure positive** ($a_2>0$) fait croître l’entrée moyenne avec l’amplitude. Lorsque $2\chi La_2\gg h$, l’écart positif au seuil est fortement réduit. Il faut que l’amplitude reste dans le domaine du développement quadratique, avec une probabilité comprise entre zéro et un. En particulier, $c_0\leq L$ impose que $c_*$ soit accessible à cette échelle pour pouvoir approcher le seuil.

La croissance de $p_O$ seule ne suffit pas. Le terme en $a_1$ disparaît à la moyenne et, pour $a_2=0$, l’amplitude ne règle plus la concentration moyenne à cet ordre.

**Sens du retour vers le seuil.** À déplacement symétrique autour de zéro, la loi quadratique donne

$$\frac{p_O(u)+p_O(-u)}{2}=a_0+a_2u^2$$

Pour $a_2>0$, l’entrée supplémentaire lors de l’alternance positive l’emporte sur la diminution d’entrée pendant l’alternance négative. Une hausse d’amplitude augmente donc $c_0$, abaisse $\nu$ et freine la croissance du mouvement. Pour $a_2<0$, la réaction ionique va dans l’autre sens.

**Contrôle de stabilité du régime obtenu.** À l’ordre dominant en variations lentes, l’énergie quadratique moyenne vaut $2\omega_0^2R$. En moyennant sa dérivée avec les résultats de Q32 et en conservant le bilan ionique, on obtient

$$\dot R\simeq\kappa R(\Delta_0-\chi c_0-hR)$$

$$\dot c_0\simeq J_0(a_0+2a_2R)-\frac{c_0}{\tau}$$

Au voisinage de la solution stationnaire d’amplitude carrée $R_*>0$, la matrice des variations linéaires est

$$M=\begin{pmatrix}-\kappa hR_*&-\kappa\chi R_*\\2J_0a_2&-1/\tau\end{pmatrix}$$

Sa trace est négative. Son déterminant vaut

$$\det M=\frac{\kappa R_*}{\tau}(h+2\chi La_2)$$

Il est positif pour $a_2>0$. Comme en Q21, les petites perturbations d’amplitude et de concentration moyenne s’amortissent dans ce modèle moyenné.

### Q34
> [!INDICATION]
> Relier le réglage spontané obtenu en Q33 à la réponse d’une touffe forcée en Q28. Distinguer les effets de la fréquence et du niveau du stimulus.

#### Solution

La régulation ionique peut maintenir chaque touffe juste du côté oscillant, avec une oscillation spontanée faible. Une petite force proche de sa fréquence propre modifie alors sensiblement le mouvement et le courant ionique. **La détection est à la fois sensible aux sons faibles et sélective en fréquence.** La dissipation cubique limite la réponse aux sons plus forts.

Le gain divergent de Q28 est une limite idéale au point critique. Un écart résiduel au seuil et l’activité spontanée limitent la détection effective des stimuli très faibles.

> [!METHODE]
> Pour conclure sur un détecteur, distinguer la taille de sa réponse à un faible signal, sa capacité à distinguer deux fréquences et sa réponse aux signaux forts. Une grande réponse spontanée pourrait masquer le signal utile. C’est pourquoi l’écart au seuil et l’amplitude de repos comptent autant que le gain calculé sous excitation.

## Bilan

L’ouverture détend le ressort d’un élément et réduit la raideur collective. La demi-ouverture réunit sensibilité maximale du courant et raideur minimale. Le seuil statique correspond à $\nu=1$. L’évolution du seuil d’ouverture déplace la limite de stabilité dynamique à $\nu_c=1+\alpha/\kappa$.

Au voisinage de cette limite, la touffe oscille à une pulsation proche de $\sqrt{\alpha\kappa}$. L’amortissement cubique explique la réponse en racine cubique à la résonance. La composante quadratique de la probabilité d’ouverture permet au courant ionique moyen de régler en retour l’écart au seuil.

**Trois calculs à savoir refaire.**

- **Q2 à Q10.** Passer d’une différence d’énergie à une probabilité, puis à une force moyenne. En dérivant la force, inclure la variation des populations. Cette méthode s’applique à tout ensemble de systèmes à deux états dont les forces diffèrent.
- **Q19 à Q25.** Écrire le polynôme des modes libres, discuter le signe des parties réelles, puis retrouver le même polynôme dans la réponse forcée. Le numérateur, lui, dépend de la manière dont le stimulus est appliqué.
- **Q27 à Q33.** Conserver les deux fréquences conjuguées avant de former un produit. Le fondamental de la vitesse au cube fixe l’amplitude du mouvement et la moyenne du déplacement au carré règle le flux ionique.

**Pour s’entraîner**, redessiner de mémoire la probabilité d’ouverture et en déduire la raideur, puis la force. Refaire ensuite Q32 par le bilan énergétique de Q31. Les deux approches doivent donner le même coefficient numérique pour la saturation.
