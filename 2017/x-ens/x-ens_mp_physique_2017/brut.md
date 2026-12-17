# X-ENS MP — Physique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Mécanismes physiques de la perception auditive**. L’épreuve dure quatre heures, sans calculatrice. Les applications numériques sont données à un chiffre significatif, avec $T\simeq 3\times10^2\,\mathrm K$ à température ambiante.

Après une comparaison des énergies en jeu (I), le modèle de Howard-Hudspeth relie l’ouverture des canaux ioniques à la force exercée sur une touffe ciliaire (II). La partie III étudie ses oscillations libres, son gain sous excitation sinusoïdale et la régulation de ce gain par les ions.

On suit le tableau de la figure 3 et la figure 4. Pour une élongation totale $x$, l’allongement du ressort vaut $x$ si le canal est fermé et $x-d$ s’il est ouvert. L’ouverture détend donc le ressort.

## I) Question préliminaire

### Q0
#### Solution

Le travail de la force qui étire quasi statiquement le ressort depuis sa longueur à vide est stocké sous forme d’énergie élastique.

$$\Delta E_{\text{él}}=\int_0^d ku\,\mathrm du$$

$$\boxed{\Delta E_{\text{él}}=\frac{kd^2}{2}}$$

$$\Delta E_{\text{él}}\simeq 5\times10^{-21}\,\mathrm J$$

L’énergie thermique $k_BT\simeq 4\times10^{-21}\,\mathrm J$ est du même ordre. **L’agitation thermique peut modifier l’état des éléments.** En particulier, lorsque les énergies des deux états sont proches, retenir systématiquement l’état de plus basse énergie serait injustifié.

## II) Modèle à extension fixée

## II. A) Statistique d’ouverture d’un canal et ordres de grandeur

### Q1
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

### Q2
#### Solution

À l’équilibre avec le thermostat, la probabilité d’un état est proportionnelle à son poids de Boltzmann, avec $\beta=1/(k_BT)$. En divisant les deux poids par celui de l’état ouvert, on obtient

$$p_O(x)=\frac{e^{-\beta E_O(x)}}{e^{-\beta E_O(x)}+e^{-\beta E_F(x)}}$$

$$p_O(x)=\frac{1}{1+\exp[\beta E(x)]}$$

La constante de la formule (1) est donc **négative**.

$$\boxed{\Lambda=-\beta kd}$$

En introduisant la longueur thermique $\ell=k_BT/(kd)$, on a

$$\boxed{p_O(x)=\frac{1}{1+e^{-(x-x_0)/\ell}}}$$

### Q3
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

### Q4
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

### Q5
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

## II. B) Propriétés mécaniques de la touffe ciliaire

### Q6
#### Solution

À $x$ fixé, seul l’état du canal est aléatoire. En notant $p=p_O(x)$, la loi de la tension algébrique est

| État | Tension | Probabilité |
|---|---|---|
| Fermé | $kx$ | $1-p$ |
| Ouvert | $k(x-d)$ | $p$ |

La moyenne pondérée des deux tensions donne

$$\boxed{\langle f\rangle=k(x-dp)}$$

### Q7
#### Solution

Si $n$ canaux sont ouverts, la somme des tensions des $N$ ressorts en parallèle vaut

$$F=Nkx-kdn$$

Les ouvertures sont indépendantes à $x$ fixé. Le nombre $n$ suit la loi binomiale de paramètres $N$ et $p$. Son espérance est $Np$ et sa variance $Np(1-p)$. On en déduit

$$\boxed{\Phi(x)=Nk[x-dp_O(x)]}$$

$$\sigma_F=kd\sqrt{Np(1-p)}$$

Hors d’un zéro de la force moyenne,

$$\frac{\sigma_F}{|\Phi|}=\frac{d\sqrt{p(1-p)}}{\sqrt N\,|x-dp|}$$

**Les fluctuations relatives décroissent comme $N^{-1/2}$.** Même à force moyenne nulle, l’écart-type de la force par élément tend vers zéro.

### Q8
#### Solution

La dérivation de la loi de Boltzmann en Q3 donne $A=1/\ell$, soit $A=\beta kd$. On dérive la force moyenne en tenant compte de la variation du nombre de canaux ouverts.

$$K_{\mathrm{HH}}(x)=Nk[1-dp'_O(x)]$$

$$\boxed{K_{\mathrm{HH}}(x)=Nk\left[1-\beta kd^2p_O(x)(1-p_O(x))\right]}$$

Le second terme traduit la détente des ressorts dont les canaux s’ouvrent pendant l’étirement.

### Q9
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

### Q10
#### Solution

Avec des canaux bloqués, les $N$ ressorts en parallèle auraient la raideur constante $Nk$. La mobilité des canaux réduit cette raideur dans la zone de transition de $p_O$, sur quelques longueurs $\ell$ autour de $x_0$. C’est la **fenêtre d’amollissement**.

Sur une branche stable, une petite variation de force produit

$$\Delta x\simeq\frac{\Delta F}{K_{\mathrm{HH}}(x)}$$

La déflexion est donc amplifiée dans cette fenêtre, précisément là où $p_O$ réagit le plus à une variation de $x$. Le courant est ainsi très sensible aux faibles forces.

### Q11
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

### Q12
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

### Q13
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

### Q14
#### Solution

À force constante, la relation de Q7 s’écrit

$$x=\frac{F}{Nk}+\frac{nd}{N}$$

Une ouverture supplémentaire augmente donc $x$ de $d/N$. La tension de chacun des ressorts restés fermés augmente de $kd/N$. Comme $p'_O>0$, **une ouverture favorise les suivantes**.

Une petite hausse $\Delta x$ fait croître en moyenne la fraction ouverte de $p'_O\Delta x$. La détente associée, ramenée à un élément, est $d p'_O\Delta x$. Si elle dépasse l’étirement initial, la force à exercer pour maintenir le nouvel allongement diminue. C’est exactement le critère $d p'_O>1$ de raideur négative.

## III) Réponse en fréquence de la touffe ciliaire

## III. A) Dynamique d’une touffe ciliaire libre et acouphènes

### Q15
#### Solution

Les ressorts tirent les canaux vers leur point d’attache. Par action et réaction et en négligeant les fluctuations collectives, leur résultante est $-\Phi(x)\vec e_x$. Pour que $x_0$ soit un équilibre, la force extérieure doit la compenser. À demi-ouverture,

$$F_c=\Phi(x_0)$$

$$F_c=Nk(x_0-d/2)$$

$$\boxed{F_c=\frac{N\varepsilon}{d}}$$

Un écart $u$ à cet équilibre entraîne une résultante algébrique $-K_{\mathrm{HH}}(x_0)u$ au premier ordre. L’écart est amplifié si **$K_{\mathrm{HH}}(x_0)<0$**, donc si $d>d_{\min}$.

### Q16
#### Solution

En l’absence de force extérieure imposée, le principe fondamental de la dynamique projeté sur l’axe du mouvement donne

$$m\ddot x=-\lambda\dot x-\Phi(x)$$

Pour une variation sur la durée $\tau$, le rapport du terme inertiel au frottement est de l’ordre de $m/(\lambda\tau)\ll1$. Il reste

$$\boxed{\lambda\dot x=-Nk[x-dp_O(x)]}$$

### Q17
#### Solution

Désormais, $x_0$ est une variable interne et $p_O$ dépend de l’écart $x-x_0$. À l’état stationnaire, l’équation (2) impose $b=a$. L’écart nul entraîne $p_O=1/2$. L’annulation de la résultante de Q16 exige alors

$$\boxed{a=\frac d2}$$

$$\boxed{b=\frac d2}$$

### Q18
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

### Q19
#### Solution

Après substitution des modes exponentiels, le système homogène sur les amplitudes s’écrit

$$\begin{pmatrix}s+\kappa(1-\nu)&\kappa\nu\\-\alpha&s+\alpha\end{pmatrix}\begin{pmatrix}C\\C_0\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

Il existe un couple non nul si et seulement si le déterminant est nul. Le terme constant se réduit à $\alpha\kappa$, d’où

$$\boxed{s^2+[\alpha+\kappa(1-\nu)]s+\alpha\kappa=0}$$

### Q20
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

### Q21
#### Solution

Les racines ont pour produit $\alpha\kappa>0$ et pour somme $-D$. Elles ont toutes deux une partie réelle négative si $D>0$, qu’elles soient réelles ou conjuguées. Le seuil est donc

$$\boxed{\nu_c=1+\frac{\alpha}{\kappa}}$$

On a $D=\kappa(\nu_c-\nu)$. Dans le régime oscillant de Q20, les trajectoires du plan $(y,y_0)$ s’enroulent autour de l’origine. Sur le demi-axe $y>0$ où $y_0=0$, la vitesse verticale est positive. Les spirales tournent donc dans le sens trigonométrique.

- **Pour $\nu<\nu_c$**, les oscillations s’amortissent et la trajectoire converge vers l’origine.
- **Pour $\nu=\nu_c$**, l’approximation linéaire donne des ellipses parcourues à la pulsation $\omega_0$.
- **Pour $\nu>\nu_c$**, les oscillations croissent exponentiellement au départ. La trajectoire s’écarte de l’origine jusqu’à ce que les non-linéarités interviennent.

Loin du seuil, si $|D|\geq 2\omega_0$, les racines sont réelles. Le critère de stabilité reste le même, mais l’évolution ne présente plus ces oscillations.

### Q22
#### Solution

Du côté instable, la partie imaginaire tend en valeur absolue vers $\omega_0$. Avec les données de l’énoncé, $\kappa\simeq 10^6\,\mathrm{s^{-1}}$.

$$\omega_0=\sqrt{\frac{\alpha Nk}{\lambda}}$$

$$\boxed{\omega_0\simeq 10^2\,\mathrm{rad\,s^{-1}}}$$

La fréquence $\omega_0/(2\pi)$ est de l’ordre de $2\times10^1\,\mathrm{Hz}$, à la limite basse de l’audible. Si la régulation est défaillante, une fluctuation suffit à amorcer des oscillations spontanées. L’écart $y-y_0$ module alors l’ouverture des canaux et le courant ionique. **Un signal nerveux périodique peut ainsi être produit en l’absence d’onde sonore**, ce qui rend compte d’un acouphène dans ce modèle.

## III. B) Filtrage non linéaire

### Q23
#### Solution

La force supplémentaire agit dans le bilan des forces sur les canaux. La loi d’évolution du seuil interne est inchangée. On obtient

$$\boxed{\dot y=-\kappa[(1-\nu)y+\nu y_0]+\frac{F_a(t)}{\lambda}}$$

$$\boxed{\dot y_0=\alpha(y-y_0)}$$

### Q24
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

### Q25
#### Solution

On dérive la première équation de Q23 et on lui ajoute $\alpha$ fois cette même équation avant dérivation. Le terme en $\dot y_0+\alpha y_0$ se remplace par $\alpha y$. Après regroupement,

$$\ddot y+D\dot y+\omega_0^2y=\frac{\alpha}{\lambda}F_a+\frac{1}{\lambda}\dot F_a$$

Puisque $D=\kappa(\nu_c-\nu)$, c’est bien l’équation (4) privée du terme cubique, avec

$$\boxed{B_1=\frac{\alpha}{\lambda}}$$

$$\boxed{B_2=\frac{1}{\lambda}}$$

### Q26
#### Solution

La dérivation conserve les pulsations. Pour une vitesse sinusoïdale, le cube fait intervenir les sommes de trois pulsations prises parmi $\omega$ et $-\omega$. On obtient d’abord **le fondamental et l’harmonique 3**, avec leurs conjugués. Le mélange ultérieur des harmoniques ne crée que des rangs impairs, car la somme de trois entiers impairs est impaire.

On peut donc chercher une réponse forcée changeant de signe par translation d’une demi-période, comme l’excitation. La série de Fourier correspondante s’écrit, pour $k$ parcourant tous les entiers relatifs,

$$\boxed{y(t)=\sum_{k} y_{2k+1}e^{i(2k+1)\omega t}}$$

La réalité de $y$ impose

$$\boxed{y_{-p}=y_p^*}$$

### Q27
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

### Q28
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

## III. C) Mécanisme spontané de positionnement au point critique

### Q29
#### Solution

Le terme $-c/\tau$ décrit la disparition d’ions du compartiment considéré, par exemple par transport vers l’extérieur de la cellule. Si tous les canaux restent fermés, $c$ décroît exponentiellement avec la constante de temps $\tau$.

Le terme $J_0p_O$ modélise **l’entrée des ions par les canaux ouverts**. Le débit d’entrée par unité de volume vaut $J_0$ quand ils sont tous ouverts. Il s’exprime en unités de concentration par unité de temps. À ouverture constante, les deux effets se compensent pour

$$c_{\mathrm{eq}}=\tau J_0p_O$$

On utilise désormais la loi locale de la partie III. C, avec une faible ouverture au repos $a_0=p_O(0)$.

### Q30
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

### Q31
#### Solution

La concentration correspondant au seuil est $c_*=(\nu_0-\nu_c)/\chi$. Au départ, $c_0>c_*$ et les oscillations s’amortissent. Au repos, l’entrée résiduelle ramène $c_0$ vers $c_{\mathrm r}=\tau J_0a_0$. Pour que la baisse de concentration permette le franchissement du seuil, il faut

$$\boxed{\tau J_0a_0<c_*}$$

Alors $\nu$ augmente au-delà de $\nu_c$. Une fluctuation amorce des oscillations qui grandissent. Si elles augmentent l’ouverture **moyenne**, l’apport ionique s’accroît, $c_0$ remonte et $\nu$ diminue. Cette rétroaction et la dissipation cubique limitent l’amplitude. La condition sur l’ouverture moyenne sera précisée en Q33.

En régime périodique établi, $c_0$ et donc $\nu$ sont constants. En multipliant (4) sans forçage par $\dot y$ et en moyennant sur un cycle, les dérivées de $\dot y^2/2$ et de $\omega_0^2y^2/2$ disparaissent. On obtient

$$\kappa(\nu-\nu_c)\langle\dot y^2\rangle=\delta\langle\dot y^4\rangle$$

Pour une oscillation non nulle, le membre de droite est strictement positif. **Le régime permanent oscillant vérifie $\nu>\nu_c$.** Si l’entrée au repos est trop grande, un régime stationnaire sans oscillations reste possible.

### Q32
#### Solution

Le paramètre $\nu$ ne dépend que de la moyenne $c_0$. Il varie à l’échelle lente de l’adaptation, typiquement $\tau$. Une modulation lente à la pulsation $\Omega$ multiplie le fondamental de la vitesse et crée les pulsations $\omega_0\pm\Omega$, avec $|\Omega|\ll\omega_0$. Le terme moyen conserve la pulsation $\omega_0$. Il n’y a pas de mélange direct avec $c_1$.

Sur une période rapide, on peut donc **geler $\nu$**. Près du seuil, le terme cubique engendre aussi une composante à $3\omega_0$, loin de la résonance. En régime établi, on conserve le fondamental

$$y(t)\simeq y_ae^{i\omega_0t}+y_a^*e^{-i\omega_0t}$$

Les termes $\ddot y$ et $\omega_0^2y$ se compensent. En utilisant la projection du cube calculée en Q27, il reste

$$i\omega_0y_a\left[\kappa(\nu_c-\nu)+3\delta\omega_0^2|y_a|^2\right]=0$$

Sur la branche oscillante,

$$\boxed{|y_a|^2=\frac{\kappa}{3\delta\omega_0^2}(\nu_0-\nu_c-\chi c_0)}$$

Cette amplitude est celle de l’oscillation établie pour la valeur considérée de $c_0$.

### Q33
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

### Q34
#### Solution

La régulation ionique peut maintenir chaque touffe juste du côté oscillant, avec une oscillation spontanée faible. Une petite force proche de sa fréquence propre modifie alors sensiblement le mouvement et le courant ionique. **La détection est à la fois sensible aux sons faibles et sélective en fréquence.** La dissipation cubique limite la réponse aux sons plus forts.

Le gain divergent de Q28 est une limite idéale au point critique. Un écart résiduel au seuil et l’activité spontanée limitent la détection effective des stimuli très faibles.

## Bilan

L’ouverture détend le ressort d’un élément et réduit la raideur collective. La demi-ouverture réunit sensibilité maximale du courant et raideur minimale. Le seuil statique correspond à $\nu=1$. L’évolution du seuil d’ouverture déplace la limite de stabilité dynamique à $\nu_c=1+\alpha/\kappa$.

Au voisinage de cette limite, la touffe oscille à une pulsation proche de $\sqrt{\alpha\kappa}$. L’amortissement cubique explique la réponse en racine cubique à la résonance. La composante quadratique de la probabilité d’ouverture permet au courant ionique moyen de régler en retour l’écart au seuil.
