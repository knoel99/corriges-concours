# X-ENS PC — Physique B 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Les applications numériques sont données à un chiffre significatif. Deux parties indépendantes étudient la physique des gouttes. La première calcule l'effort exercé par la pluie sur un pare-brise, puis tient compte de la distribution des rayons. La seconde étudie l'instabilité de Rayleigh-Plateau par un bilan d'aire, puis par la relation de dispersion d'un filet d'eau.

## Partie I — Impact mécanique de la pluie

**I.A — Chute d’une goutte d’eau**

### Q1

#### Solution

**a)** Une goutte de pluie a typiquement un rayon de l'ordre du millimètre et tombe à quelques mètres par seconde. On prend pour l'estimation $r=1\,\mathrm{mm}$ et $v=5\,\mathrm{m\,s^{-1}}$.

**b)** Le diamètre $2r$ est la longueur caractéristique de l'écoulement d'air autour de la goutte.

$$\mathrm{Re}=\frac{2\rho_a r v}{\eta_a}$$

$$\mathrm{Re}\simeq 6\times10^2$$

L'inertie de l'air domine les effets visqueux à cette échelle. Le régime est **inertiel**, ce qui justifie ici le modèle de traînée quadratique à $C_x$ constant.

**c)** Le poids est dirigé vers le bas. En air immobile, la poussée d'Archimède et la traînée sont dirigées vers le haut. En posant $V_g=4\pi r^3/3$ et en supposant $v\geq 0$,

$$\vec P=\rho_e V_g g\,\vec e_x$$

$$\vec\Pi=-\rho_a V_g g\,\vec e_x$$

$$\vec F_{\mathrm{tr}}=-\frac12 C_x\rho_a\pi r^2v^2\,\vec e_x$$

**d)** Le rapport de la poussée au poids vaut $\rho_a/\rho_e\simeq10^{-3}$. En négligeant la poussée, le principe fondamental de la dynamique projeté vers le bas donne

$$\rho_e V_g\dot v=\rho_e V_g g-\frac12 C_x\rho_a\pi r^2v^2$$

$$\boxed{\frac{\dot v}{g}=1-\left(\frac{v}{u}\right)^2}$$

$$\boxed{u=\sqrt{\frac{8}{3C_x}\frac{\rho_e}{\rho_a}\,gr}}$$

À $v=u$ la traînée équilibre le poids. **La vitesse $u$ est la vitesse limite** et la résultante des forces ramène la vitesse vers cette valeur.

### Q2

#### Solution

**a)** Avec $v(0)=0$, le changement de variable $s=v/u$ donne, par séparation des variables,

$$\int_0^{v/u}\frac{\mathrm ds}{1-s^2}=\frac{g t}{u}$$

$$\boxed{v(t)=u\tanh(t/t^\star)}$$

$$\boxed{t^\star=\frac{u}{g}}$$

**b)** En axes réduits, la courbe part de l'origine avec une pente égale à 1, croît avec une concavité vers le bas, puis s'approche de l'asymptote horizontale $v/u=1$. Au début, $v\simeq gt$. Pour placer la courbe, aux abscisses 1 et 2 les ordonnées valent respectivement environ $0{,}76$ et $0{,}96$.

```text
v/u
 1 ┆ · · · · · · · · · · · · · ·
   │                ╭───────────
   │          ╭─────╯
   │      ╭───╯
   │   ╭──╯
   │ ╭─╯
 0 └─╯───────┬────────┬────────→ t/t*
             1        2
```

**c)** La distance de chute $H(t)$ s'obtient en intégrant la vitesse depuis le départ.

$$H(t)=\frac{u^2}{g}\ln\!\cosh(t/t^\star)$$

La distance caractéristique est **$H^\star=u t^\star$**, de l'ordre de la distance parcourue quand la vitesse est pratiquement établie. Par exemple, un critère à $95\,\%$ donne $H_{95}=-u^2\ln(1-0{,}95^2)/(2g)$, soit environ $1{,}2\,H^\star$.

**d)** Pour le rayon de référence $r_0=0{,}5\,\mathrm{mm}$ donné dans la suite du sujet,

$$u=\sqrt{\frac{8\rho_e g r_0}{3C_x\rho_a}}$$

$$\boxed{u\simeq 5\,\mathrm{m\,s^{-1}}}$$

$$H^\star=\frac{8\rho_e r_0}{3C_x\rho_a}$$

$$\boxed{H^\star\simeq 3\,\mathrm m}$$

Pour l'autre choix $r=1\,\mathrm{mm}$ de Q1, on obtient $u\simeq 7\,\mathrm{m\,s^{-1}}$ et $H^\star\simeq 6\,\mathrm m$. **Quelques mètres suffisent**, bien moins que la hauteur de chute habituelle depuis un nuage.

**I.B — Effort mécanique**

### Q3

#### Solution

**a)** Pendant $\mathrm dt$, les gouttes qui atteignent une surface horizontale $A$ occupent initialement un volume d'air $Au\,\mathrm dt$. Chaque goutte apporte un volume d'eau $V_0=4\pi r_0^3/3$. La hauteur d'eau recueillie est $N_0Au\,\mathrm dt\,V_0/A$.

$$\boxed{N_0=\frac{I}{u V_0}}$$

**b)** Avec $I=(0{,}300/3600)\,\mathrm{m\,s^{-1}}$,

$$\boxed{N_0\simeq 3\times10^4\,\mathrm{m^{-3}}}$$

**c)** Le volume d'air disponible par goutte est $1/N_0$. Une estimation de l'espacement typique est

$$d_0\sim N_0^{-1/3}$$

$$\boxed{d_0\simeq 3\,\mathrm{cm}}$$

### Q4

#### Solution

**a)** En coupe, $AB$ représente le pare-brise, $x$ est dirigé vers le bas et $y$ vers la droite.

Le parallélogramme $ABB'A'$ se prolonge sur la largeur $\ell$ pour former le prisme intercepté. Les arêtes A′A et B′B sont verticales et mesurent chacune $u\,\mathrm dt$.

```text
      y →
x ↓   A' ●
         │ ╲
       A ●   ● B'
           ╲ │
             ● B
```

La projection du rectangle sur le plan horizontal a pour aire $S\cos\alpha$.

**b)** Le volume intercepté est $\mathrm dV=S u\cos\alpha\,\mathrm dt$. Chaque goutte de masse $m_0=\rho_e V_0$ cède au pare-brise la quantité de mouvement $m_0u\,\vec e_x$. La force est donc

$$\boxed{\vec F_0=k S\rho_e u^2\cos\alpha\,\vec e_x}$$

$$\boxed{k=N_0\frac{4\pi r_0^3}{3}}$$

Le facteur $k$ est la fraction volumique d'eau, **sans dimension**.

**c)** Puisque $k=I/u$, et avec $S=h\ell$,

$$F_0=\rho_e Iu S\cos\alpha$$

$$\boxed{F_0\simeq 2\times10^{-1}\,\mathrm N}$$

### Q5

#### Solution

**a)** Une vitesse de croisière de plusieurs centaines de kilomètres par heure correspond à **$W\sim10^2\,\mathrm{m\,s^{-1}}$**. On prend $W=2\times10^2\,\mathrm{m\,s^{-1}}$ pour chiffrer l'effort.

**b)** Dans le repère de l'avion, la vitesse des gouttes est

$$\vec v_{\mathrm{rel}}=u\,\vec e_x-W\,\vec e_y$$

Comme $u/W\ll 1$, les arêtes joignant $A'$ à $A$ et $B'$ à $B$ sont presque horizontales et pointent vers l'arrière. Le quadrilatère se prolonge sur la largeur $\ell$.

```text
      y →
x ↓   A ●─────────● A'
         ╲         ╲
          B ●─────────● B'
```

L'aire interceptante dans cette approximation est la projection verticale $S\sin\alpha$. La normale extérieure de la face avant est $\vec n=-\cos\alpha\,\vec e_x+\sin\alpha\,\vec e_y$.

**c)** Le volume d'air rencontré par unité de temps vaut $S(-\vec v_{\mathrm{rel}}\cdot\vec n)$. Le pare-brise reçoit par goutte la quantité de mouvement $m_0\vec v_{\mathrm{rel}}$. Il en résulte

$$\vec F=N_0m_0 S(u\cos\alpha+W\sin\alpha)(u\,\vec e_x-W\,\vec e_y)$$

À l'ordre dominant en $u/W$,

$$\boxed{\vec F\simeq -k\rho_e S W^2\sin\alpha\,\vec e_y}$$

**d)** En remplaçant $k$ par $I/u$,

$$F\simeq\frac{\rho_e I S W^2\sin\alpha}{u}$$

$$\boxed{F\simeq 2\times10^2\,\mathrm N}$$

**I.C — Distribution du rayon des gouttes**

### Q6

#### Solution

**a)** En intégrant la distribution sur tous les rayons,

$$N_0=\int_0^\infty n_0e^{-r/\lambda}\,\mathrm dr$$

$$\boxed{N_0=n_0\lambda}$$

**b)** La densité de probabilité d'un rayon est $e^{-r/\lambda}/\lambda$ pour $r\geq0$.

$$P(r>\lambda)=e^{-1}$$

$$P(r\leq\lambda)=1-e^{-1}$$

Comme $e>2$, **la majorité des gouttes a un rayon inférieur à $\lambda$**.

**c)** En posant $x=r/\lambda$ dans l'intégrale qui définit la moyenne,

$$\langle r\rangle=\frac{1}{N_0}\int_0^\infty r n(r)\,\mathrm dr$$

$$\langle r\rangle=\lambda J_1$$

$$\boxed{\langle r\rangle=\lambda}$$

La moyenne est supérieure à la médiane. Les rayons de la queue de distribution compensent leur moindre fréquence par une valeur plus élevée.

### Q7

#### Solution

**a)** $\mathrm dM(r)$ est la masse d'eau, **par unité de volume d'atmosphère**, portée par les gouttes dont le rayon est compris entre $r$ et $r+\mathrm dr$.

**b)** La masse par unité de volume d'air et de rayon est

$$\mu(r)=\frac{4\pi}{3}\rho_e n_0 r^3 e^{-r/\lambda}$$

La courbe part de zéro avec une tangente horizontale, croît jusqu'à un maximum, puis décroît vers zéro à mesure que l'exponentielle l'emporte.

```text
 μ
 │           ╭──●──╮
 │        ╭──╯     ╰──╮
 │     ╭──╯           ╰───╮
 │╭────╯                  ╰────────
 └──────────────┬──────────────────→ r
               3λ
```

**c)** Pour $r>0$, la dérivée logarithmique est

$$\frac{\mu'(r)}{\mu(r)}=\frac{3}{r}-\frac{1}{\lambda}$$

Le signe de $\mu'$ passe du positif au négatif en $r=3\lambda$. **Les gouttes proches de $3\lambda$ contribuent le plus à la masse**, à largeur égale d'intervalle de rayon.

**d)** En intégrant $\mathrm dM(r)$ et en divisant par $N_0$,

$$\langle m\rangle=\frac{4\pi\rho_e n_0}{3N_0}\lambda^4 J_3$$

$$\boxed{\langle m\rangle=8\pi\rho_e\lambda^3}$$

**e)** Avec $\langle r\rangle=\lambda$ et $J_3=6$,

$$\boxed{\langle m\rangle=6\,m(\langle r\rangle)}$$

La masse croît comme le cube du rayon. La queue des grands rayons a donc un poids beaucoup plus marqué dans la moyenne des masses que dans la moyenne des rayons.

### Q8

#### Solution

**a)** Dans l'approximation de Q5, le coefficient $Q$ s'écrit

$$Q=\frac{4\pi}{3}\rho_e S W^2\sin\alpha$$

En additionnant les flux de quantité de mouvement de toutes les classes de rayon,

$$\vec F_D=-Q\vec e_y\int_0^\infty r^3 n(r)\,\mathrm dr$$

$$\boxed{\vec F_D=-6Q N_0\lambda^3\,\vec e_y}$$

**b)** Les deux forces ont la même direction et le même sens. À nombre total fixé, si $\langle r\rangle=r_0$,

$$\phi=\frac{\lVert\vec F_D\rVert}{\lVert\vec F\rVert}$$

$$\boxed{\phi=6}$$

**c)** Pour les paramètres de Q5, la dispersion des rayons à $N_0$ fixé porte la force à un ordre de grandeur de **$10^3\,\mathrm N$**. L'intensité de précipitation change quand on change la distribution à $N_0$ fixé. En prenant pour la croisière une différence de pression cabine–extérieur de l'ordre de $5\times10^4\,\mathrm{Pa}$, on obtient un effort normal de module

$$F_{\mathrm{press}}=(p_{\mathrm{int}}-p_{\mathrm{ext}})S$$

$$F_{\mathrm{press}}\sim 3\times10^4\,\mathrm N$$

**L'effort de pressurisation domine la force moyenne due à la pluie**, même en tenant compte de la distribution des rayons dans le modèle considéré.

### Q9

#### Solution

**a)** La loi (6) se teste en traçant l'ordonnée logarithmique

$$\ln n(r)=\ln n_0-\frac{r}{\lambda}$$

Une exponentielle correspond à une droite décroissante sur ce graphique. Les relevés de la figure 2 du PDF présentent chacun une branche décroissante assez rectiligne sur une plage intermédiaire. Pour les petits rayons, le nombre mesuré croît d'abord et se trouve nettement sous l'extrapolation de la droite. La loi rend compte de la décroissance sur la plage d'ajustement.

**b)** Le régime de plus faible précipitation est celui de plus faible flux volumique d'eau. La courbe **e** est la plus basse sur la plage des rayons qui portent le flux. En effet, l'intensité est l'intégrale de $(4\pi/3)r^3 u(r)n(r)$, et tous les facteurs de pondération sont positifs. On ajuste la droite semi-logarithmique sur la branche décroissante de e, par exemple entre environ $2$ et $6\,\mathrm{mm}$. Deux points $(r_1,n_1)$ et $(r_2,n_2)$ de la droite donnent

$$\boxed{\lambda=\frac{r_2-r_1}{\ln(n_1/n_2)}}$$

$$\boxed{n_0=n_1 e^{r_1/\lambda}}$$

On lit $n_0$ à l'intersection de la droite extrapolée avec l'axe gradué en $n$. En coordonnées logarithmiques décimales, la pente vaut $-1/(\lambda\ln 10)$.

$$\boxed{\lambda\simeq 0{,}5\,\mathrm{mm}}$$

$$\boxed{n_0\simeq 4\times10^3\,\mathrm{m^{-3}\,mm^{-1}}}$$

**c)** La moyenne vaut $\lambda$ d'après Q6.

$$\boxed{\langle r\rangle\simeq 0{,}5\,\mathrm{mm}}$$

$$N_0=n_0\lambda$$

$$\boxed{N_0\simeq 2\times10^3\,\mathrm{m^{-3}}}$$

On utilise la même unité de rayon pour $n_0$, exprimé par unité de rayon et par unité de volume, et pour $\lambda$. La concentration est environ un ordre de grandeur plus faible qu'en Q3, ce qui est cohérent avec un régime moins intense. L'extrapolation surestime la population des petits rayons et affecte cette estimation de $N_0$.

**d)** L'erreur sur $N_0$ est l'intégrale de l'écart $\delta n(r)$ entre les données et la loi ajustée. Le numérateur de la moyenne des rayons pondère cet écart par $r$, et le dénominateur est encore $N_0$. En définissant l'écart comme la distribution mesurée moins la loi ajustée, la correction à la force s'écrit

$$\delta\vec F=-Q\vec e_y\int_0^\infty r^3\delta n(r)\,\mathrm dr$$

**La force est l'estimation la moins sensible à l'écart dominant observé aux petits rayons**. La pondération en $r^3$ réduit fortement leur contribution, et la branche décroissante est proche de la droite sur la plage qui porte l'essentiel de ce moment.

## Partie II — Formation des gouttes - Instabilité de Rayleigh-Plateau

**II.A — Approche statique**

### Q10

#### Solution

**a)** Les extrémités de la portion de filet sont des sections fictives. L'énergie de son interface latérale avec l'air est

$$\boxed{E_0=2\pi\gamma R_0L}$$

**b)** Les aires des $N$ gouttes s'additionnent.

$$\boxed{E_N=4\pi\gamma N r^2}$$

**c)** La conservation du volume d'eau impose

$$\pi R_0^2L=N\frac{4\pi}{3}r^3$$

Elle permet d'éliminer $N$ du rapport des énergies.

$$\frac{E_N}{E_0}=\frac{3R_0}{2r}$$

L'état fragmenté est strictement favorisé si et seulement si

$$\boxed{r>\frac{3}{2}R_0}$$

À volume fixé, un chapelet de gouttes plus grosses et moins nombreuses présente moins d'aire. Le bilan compare les deux états et indique qu'une fragmentation peut diminuer l'énergie de surface. Le seuil de croissance d'une modulation se détermine en étudiant la déformation du cylindre.

### Q11

#### Solution

**a)** On calcule le volume sur une période $\lambda$. Ce calcul s'étend au filet de longueur $L$ en négligeant les effets de bord lorsque $kL\gg 1$. L'intégrale de $\sin(kx)$ s'annule et la moyenne de son carré vaut $1/2$. Par conservation du volume,

$$\pi\lambda R_0^2=\pi\lambda\left(\langle R\rangle^2+\frac{a^2}{2}\right)$$

Le développement de la racine positive donne

$$\boxed{\langle R\rangle=R_0-\frac{a^2}{4R_0}+O\!\left(\frac{a^4}{R_0^3}\right)}$$

**b)** L'aire de la surface de révolution s'obtient en intégrant la circonférence locale sur la longueur de la génératrice.

$$S_\lambda(a)=2\pi\int_0^\lambda R(x)\sqrt{1+R'(x)^2}\,\mathrm dx$$

Comme $R'(x)=ka\cos(kx)$ et $ka\ll1$,

$$\sqrt{1+R'(x)^2}=1+\frac{(ka)^2}{2}\cos^2(kx)+O((ka)^4)$$

La moyenne de $\cos^2(kx)$ vaut $1/2$. Le produit $\sin(kx)\cos^2(kx)$ a une intégrale nulle sur la période. À l'ordre deux,

$$S_\lambda(a)\simeq 2\pi\lambda\langle R\rangle\left(1+\frac{(ka)^2}{4}\right)$$

Avec $S_\lambda(0)=2\pi\lambda R_0$ et l'expression de $\langle R\rangle$,

$$\boxed{S_\lambda(a)\simeq S_\lambda(0)\left[1+\frac{a^2}{4R_0^2}\big((kR_0)^2-1\big)\right]}$$

**c)** La variation d'énergie $\gamma[S_\lambda(a)-S_\lambda(0)]$ a le signe de $(kR_0)^2-1$ à cet ordre. **Les longues ondes $\lambda>2\pi R_0$ sont favorisées**. Elles réduisent suffisamment le rayon moyen pour compenser l'augmentation d'aire due aux pentes de la surface. Les courtes ondes $\lambda<2\pi R_0$ accroissent l'énergie. Au seuil $\lambda=2\pi R_0$, le terme quadratique s'annule.

**II.B — Approche dynamique**

### Q12

#### Solution

**a)** On pose $K=kR_0$. D'après (13), le signe de $\omega^2$ est celui de $K^2-1$.

- Pour $0<\lambda<2\pi R_0$ ($K>1$), **$\omega$ est réelle**.
- Pour $\lambda>2\pi R_0$ ($0<K<1$), **$\omega$ est imaginaire pure**.
- Pour $\lambda=2\pi R_0$, **$\omega=0$**.

**b)** Avec $\omega$ réelle et non nulle, la partie réelle de la perturbation est une onde progressive d'amplitude constante. Elle se propage dans le sens de $x$ croissant pour $\omega>0$, en sens inverse pour $\omega<0$. Pour $0<K<1$, on pose

$$\sigma=\Omega_0 K\sqrt{1-K^2}$$

Dans la convention $\exp[j(\omega t-kx)]$, la racine $\omega=-j\sigma$ donne le facteur temporel $e^{\sigma t}$, et $\omega=+j\sigma$ le facteur $e^{-\sigma t}$. **La première branche est instable**. Au seuil, le mode de la forme (12) est stationnaire.

### Q13

#### Solution

**a)** Pour $0\le K\le1$, les branches $f_\pm$ représentent $\operatorname{Im}\omega/\Omega_0$. La branche inférieure $f_-$ donne l'amplification.

Pour $K\ge1$, les branches $g_\pm$ représentent $\operatorname{Re}\omega/\Omega_0$. Le tracé suivant donne les deux régimes séparés par $K=1$.

```text
  ordonnée          Kc      1
  1,5                       ┆           g+
                            ┆         ╱
  0,5         ╭─────●─╮     ┆      ╱
            ╭─╯  f+   ╰──╮  ┆   ╱
  0     ●───┴───────────────●─────────────→ K
            ╰─╮  f−   ╭──╯  ┆   ╲
 −0,5         ╰─────●─╯     ┆      ╲
                            ┆         ╲
 −1,5                       ┆           g−
              exponentiel      propagatif
```

**b)** Maximiser le taux de croissance revient à maximiser son carré.

$$\frac{\sigma^2}{\Omega_0^2}=\frac14-\left(K^2-\frac12\right)^2$$

$$\boxed{K_c=\frac{1}{\sqrt 2}}$$

$$\sigma_c=\frac{\Omega_0}{2}$$

L'amplitude est multipliée par $e$ durant le temps

$$\boxed{\tau_c=\frac{2}{\Omega_0}}$$

**c)** **La tension superficielle** entraîne le mouvement qui diminue l'aire de l'interface. **L'inertie de l'eau** s'oppose à son accélération et fixe avec la tension superficielle l'échelle de temps. La dispersion donnée suppose la viscosité négligeable.

**d)** Avec $R_0=1\,\mathrm{mm}$,

$$\lambda_c=2\pi\sqrt{2}\,R_0$$

$$\boxed{\lambda_c\simeq9\,\mathrm{mm}}$$

$$\tau_c=2\sqrt{\frac{2\rho_e R_0^3}{\gamma}}$$

$$\boxed{\tau_c\simeq1\times10^{-2}\,\mathrm s}$$

**e)** Une phase constante vérifie $k\,\mathrm dx=\omega\,\mathrm dt$. La vitesse de phase vaut donc $\omega/k$. Sur le graphique, c'est la pente de la droite joignant l'origine au point choisi de $g_\pm$, multipliée par $\Omega_0R_0$.

$$\boxed{c_\phi=\pm\Omega_0R_0\sqrt{K^2-1}}$$

Dans la limite $K^2\gg1$ de la relation (13),

$$\boxed{c_\phi\sim\pm\Omega_0R_0K}$$

**II.C — Instabilité d’un filet d’eau en chute libre**

### Q14

#### Solution

**a)** Le débit $Q$ est massique. Avec une vitesse uniforme sur la section de sortie,

$$Q=\rho_e\pi R_0^2U_0$$

$$U_0=\frac{Q}{\rho_e\pi R_0^2}$$

$$\boxed{U_0\simeq 0{,}6\,\mathrm{m\,s^{-1}}}$$

**b)** On suppose que le mode qui domine à la rupture est celui de temps de croissance $\tau_c$. Entre la sortie et le premier pincement à la distance $L_b$, la perturbation croît pendant $L_b/U_0$. On prend pour seuil de rupture une amplitude de l'ordre de $R_0$.

$$a\,\exp\!\left(\frac{L_b}{U_0\tau_c}\right)\sim R_0$$

$$\boxed{a\sim R_0\exp\!\left(-\frac{L_b}{U_0\tau_c}\right)}$$

La photographie 5-a du PDF permet de repérer la sortie et le premier pincement, en utilisant l'échelle de la figure. On lit $L_b\sim4\,\mathrm{cm}$, soit environ six temps de croissance avec les valeurs intermédiaires de $U_0$ et $\tau_c$.

$$\boxed{a\sim 3\,\mu\mathrm m}$$

Cette amplitude est cohérente avec une perturbation initiale faible devant $R_0$.

### Q15

#### Solution

**a)** On oriente $x$ vers le bas et on adopte la coordonnée $x'=x-U_0t$ dans le référentiel entraîné par le filet. La phase $\omega t-kx'$ s'écrit $(\omega+kU_0)t-kx$ dans le laboratoire.

$$\omega_{\mathrm{lab}}=\omega+kU_0$$

L'onde est figée au laboratoire, donc $\omega_{\mathrm{lab}}=0$ et $\omega=-kU_0$. **La pulsation relative au filet est réelle et négative**, ce qui situe l'onde sur $g_-$, avec $K>1$.

**b)** Les crêtes sont immobiles au laboratoire. Dans l'eau, elles se déplacent vers l'amont avec une vitesse de module $U_0$.

$$\boxed{c_{\phi,\mathrm{lab}}=0}$$

$$\boxed{c_\phi=-U_0}$$

**c)** Sur la photographie 5-b du PDF, on mesure la distance axiale entre plusieurs crêtes sur la même rive du jet. On convertit cette distance à l'aide de l'échelle, puis on divise par le nombre d'intervalles. On compte environ quatre intervalles sur un peu plus de $5\,\mathrm{mm}$, soit une lecture intermédiaire d'environ $1{,}3\,\mathrm{mm}$.

$$\boxed{\lambda_{\mathrm{mes}}\simeq 1\,\mathrm{mm}}$$

En utilisant la lecture avant arrondi,

$$K_{\mathrm{mes}}=\frac{2\pi R_0}{\lambda_{\mathrm{mes}}}$$

$$\boxed{K_{\mathrm{mes}}\simeq5}$$

**d)** La dispersion donne pour la branche remontante dans le filet

$$c_{\phi,\mathrm{mes}}=-\Omega_0R_0\sqrt{K_{\mathrm{mes}}^2-1}$$

La lecture de 5-b donne **environ $-0{,}9\,\mathrm{m\,s^{-1}}$**. Le sens et l'ordre de grandeur concordent avec $-U_0\simeq-0{,}6\,\mathrm{m\,s^{-1}}$. L'écart en module est appréciable et conduit à réexaminer l'hypothèse de vitesse uniforme. Avec cette hypothèse, la condition de stationnarité et la dispersion prédisent

$$K_{\mathrm{th}}=\sqrt{1+\frac{2\rho_e R_0U_0^2}{\gamma}}$$

$$\lambda_{\mathrm{th}}=\frac{2\pi R_0}{K_{\mathrm{th}}}$$

$$\boxed{\lambda_{\mathrm{th}}\simeq 2\,\mathrm{mm}}$$

**e)** En chute libre, la pesanteur accroît la vitesse $U(x)$ au fur et à mesure que le filet descend. La conservation du débit impose que son rayon $R(x)$ diminue.

$$Q=\rho_e\pi R(x)^2 U(x)$$

Si le rayon et la vitesse varient assez lentement, la relation de dispersion s'applique localement, en remplaçant $R_0$ et $U_0$ par $R(x)$ et $U(x)$.

$$\lambda_{\mathrm{stat}}(x)=\frac{2\pi R(x)}{\sqrt{1+2\rho_e R(x)U(x)^2/\gamma}}$$

Quand $U$ augmente, $R$ décroît comme $U^{-1/2}$ et $RU^2$ croît comme $U^{3/2}$. **Une bille placée plus bas sélectionne ainsi une longueur d'onde plus courte**. Sur 5-c, la bille est plus proche de la sortie et la longueur d'onde lue près de la bille est plus grande, d'environ $2\,\mathrm{mm}$.

**f)** Les mouvements internes liés à l'onde sont amortis par la **viscosité de l'eau**, qui dissipe leur énergie. Le frottement avec l'air peut aussi contribuer à la décroissance de l'amplitude en s'éloignant de l'obstacle qui entretient la perturbation.

## Bilan

Dans la première partie, le flux de quantité de mouvement s'obtient en multipliant l'impulsion par goutte par le débit de gouttes à travers la surface projetée. La force en vol est proportionnelle au moment d'ordre trois de la distribution. Dans la seconde partie, la conservation du volume détermine le rayon moyen du filet perturbé. La dispersion retrouve le seuil énergétique et fixe l'échelle inertio-capillaire de croissance. Le changement de référentiel relie enfin l'onde stationnaire observée à une onde remontante dans l'eau.
