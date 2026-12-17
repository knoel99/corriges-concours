# Bac technologique STI2D — Mathématiques (mars) — Mexique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fbf5d6d5bfc9b448bb83e68c8329651edbedf665#diff-dc03b82eb796dce007f66fe1c4bf2cd7078aeddb4a747381509885d33506fb64) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 22 mars 2023 dure trois heures. La calculatrice est autorisée dans les conditions indiquées sur le sujet. Le barème total attribue 14 points à la physique-chimie et 6 aux mathématiques.

L’exercice 1, commun aux deux disciplines, étudie la décharge d’un supercondensateur. L’exercice 2 traite du vol, du saut et de l’atterrissage. L’exercice 3 comporte quatre questions indépendantes de mathématiques. L’exercice 4 porte sur le bruit au travail et sur les sources d’énergie envisagées pour les avions.

## Exercice 1 (4 points)

### Q1

#### Solution

Le supercondensateur se charge **plus rapidement**, en environ une seconde contre plus de six minutes pour une batterie Li-ion. En revanche, il stocke **moins d’énergie par kilogramme**, de 4 à 5 Wh/kg contre 100 à 150 Wh/kg.

### Q2

#### Solution

Le voltmètre se branche **en dérivation aux bornes du supercondensateur**. Sa borne V rejoint la borne positive et **sa borne COM rejoint la borne négative**.

```text
                      K en position 2
(+) ────┬──────────┬────o──o────┐
        ↑ i(t)     │            │
     ↑  │          │            │
     │ ─┴─      borne V         │
u(t) │ ─┬─ C      (V)          [R]
     │  │         COM           │
        │          │            │
(−) ────┴──────────┴────────────┘
```

### Q3

#### Solution

À l’instant initial, le graphique donne $u(0)\simeq 2{,}3\,\mathrm V$. L’énergie emmagasinée vaut

$$
W_c(0)=\frac12 C\,u(0)^2
$$

Avec $C=372\,\mathrm F$, on obtient

$$
\boxed{W_c(0)\simeq 9{,}8\times10^2\,\mathrm J}
$$

### Q4

#### Solution

L’énergie stockée est d’environ $0{,}273\,\mathrm{Wh}$ après division par $3\,600$. La masse du supercondensateur vaut $0{,}060\,\mathrm{kg}$. Son énergie massique vaut donc

$$
E_m=\frac{W_c(0)}{m}
$$

$$
\boxed{E_m\simeq4{,}6\,\mathrm{Wh\,kg^{-1}}}
$$

Cette valeur est dans l’intervalle de 4 à 5 Wh/kg indiqué pour les supercondensateurs.

### Q5

#### Solution

En dérivant l’exponentielle de la décharge, on obtient

$$
f'(x)=-0{,}02576\mathrm e^{-0{,}0112x}
$$

La tangente au point d’abscisse $0$ a pour pente $f'(0)=-0{,}02576$ et pour ordonnée à l’origine $f(0)=2{,}3$. Son équation est

$$
\boxed{y=-0{,}02576x+2{,}3}
$$

### Q6

#### Solution

Sur l’axe des abscisses, l’ordonnée de la tangente est nulle. Il faut donc résoudre

$$
-0{,}02576\tau+2{,}3=0
$$

$$
\tau=\frac{2{,}3}{0{,}02576}
$$

$$
\boxed{\tau\simeq89{,}3\,\mathrm s}
$$

### Q7

#### Solution

La relation $\tau=RC$ donne

$$
C=\frac{\tau}{R}
$$

Avec $R=0{,}235\,\Omega$ et la valeur non arrondie de $\tau$, on trouve $C\simeq379{,}94\,\mathrm F$, soit

$$
\boxed{C\simeq380\,\mathrm F}
$$

Cette valeur dépasse de **8 F environ**, soit **2,1 %**, la valeur nominale de 372 F.

## Exercice 2 (6 points)

### Q1

#### Solution

Dans le référentiel terrestre supposé galiléen, le mouvement rectiligne uniforme implique une accélération nulle. La deuxième loi de Newton donne une résultante des forces nulle.

$$
\boxed{\sum\vec F_{\mathrm{ext}}=\vec 0}
$$

### Q2

#### Solution

La force à ajouter est **la traînée $\vec F_x$**. On la trace à partir de $G$, horizontalement vers la gauche, à l’opposé de la propulsion.

```text
                 ↑ R (réaction de l’air)
                 │
traînée F_x ←────G────→ F (propulsion)
                 │
                 ↓ P (poids)
```

### Q3

#### Solution

À 12 km d’altitude, le graphique donne une masse volumique de l’air d’environ $0{,}31\,\mathrm{kg\,m^{-3}}$. La norme de la traînée est

$$
F_x=\frac12\rho v^2SC_x
$$

$$
F_x\simeq\frac12\times0{,}31\times242^2\times221\times0{,}015\,\mathrm N
$$

$$
\boxed{F_x\simeq30\,\mathrm{kN}}
$$

### Q4

#### Solution

La traînée obtenue est proche des **31 kN** de la propulsion, compte tenu de la précision de lecture de $\rho$. Ces forces sont de sens opposés et se compensent dans le modèle du vol rectiligne uniforme.

### Q5

#### Solution

Avec l’échelle de la chronophotographie, les flèches de vitesse donnent environ $1{,}5\,\mathrm{m\,s^{-1}}$ en $M_6$ et $1{,}9\,\mathrm{m\,s^{-1}}$ en $M_8$. Elles sont toutes deux orientées vers le bas.

$$
\Delta v_7=v_8-v_6
$$

$$
\boxed{\Delta v_7\simeq0{,}4\,\mathrm{m\,s^{-1}}}
$$

### Q6

#### Solution

De $M_6$ à $M_8$, il s’écoule deux intervalles de $0{,}020\,\mathrm s$. La norme de l’accélération estimée en $M_7$ vaut

$$
a_7\simeq\frac{\Delta v_7}{2\Delta t}
$$

$$
\boxed{a_7\simeq10\,\mathrm{m\,s^{-2}}}
$$

L’accélération est dirigée vers le bas.

### Q7

#### Solution

La valeur mesurée est proche de $g=10\,\mathrm{m\,s^{-2}}$ et l’accélération a le sens de la pesanteur. **Sur l’intervalle étudié, on peut assimiler le mouvement à une chute libre** à la précision de l’expérience.

### Q8

#### Solution

Le poids et la réaction normale de la piste sont perpendiculaires au déplacement horizontal. Leur travail est nul. Le travail de la force de freinage, de norme $F_{\mathrm f}$ supposée constante, vaut $-F_{\mathrm f}d$ sur la distance $d$. Le théorème de l’énergie cinétique entre le toucher des roues et l’arrêt donne

$$
-\frac12 m v_i^2=-F_{\mathrm f}d
$$

$$
d=\frac{m v_i^2}{2F_{\mathrm f}}
$$

Avec $v_i=\frac{223}{3{,}6}\,\mathrm{m\,s^{-1}}$, $m=5{,}0\times10^4\,\mathrm{kg}$ et $F_{\mathrm f}=1{,}5\times10^5\,\mathrm N$, on obtient

$$
\boxed{d\simeq6{,}4\times10^2\,\mathrm m}
$$

## Exercice 3 (4 points)

### Q1

#### Solution

**1.** La solution constante de l’équation $(E)$ vaut $20$, car $-2\times20+40=0$. En posant $z=y-20$, l’équation devient $z'=-2z$. Les solutions sur $\mathbb R$ sont donc

$$
\boxed{y(x)=20+k\mathrm e^{-2x}}
$$

Le paramètre $k$ parcourt $\mathbb R$.

**2.** La condition initiale donne $20+k=200$, d’où $k=180$. La solution cherchée est

$$
\boxed{f(x)=20+180\mathrm e^{-2x}}
$$

### Q2

#### Solution

On dérive le produit $(x-1)\mathrm e^x$.

$$
f'(x)=\mathrm e^x+(x-1)\mathrm e^x
$$

$$
f'(x)=x\mathrm e^x
$$

L’exponentielle est strictement positive sur $\mathbb R$. Le facteur $x$ donne donc le signe de $f'(x)$, **négatif pour $x<0$, nul en $0$ et positif pour $x>0$**.

### Q3

#### Solution

**1.** Les modules se multiplient et les arguments s’additionnent.

$$
\frac{\pi}{3}+\frac{\pi}{4}=\frac{7\pi}{12}
$$

$$
\boxed{z_1z_2=2\sqrt{2}\,\mathrm e^{i7\pi/12}}
$$

**2.** La forme trigonométrique est

$$
\boxed{z_1z_2=2\sqrt{2}\left(\cos\frac{7\pi}{12}+i\sin\frac{7\pi}{12}\right)}
$$

### Q4

#### Solution

**1.** Le 1er janvier 2020 correspond à $t=0$. Le 1er janvier 2021 correspond à $t=1$.

$$
f(0)=10
$$

$$
f(1)=10\mathrm e^{0{,}02}
$$

Le modèle donne **10 millions d’habitants** en 2020 et **environ 10,20 millions** en 2021 à ces dates.

**2.** Pour dépasser 20 millions, il faut $\mathrm e^{0{,}02t}>2$. Le logarithme népérien est strictement croissant, ce qui donne

$$
t>\frac{\ln 2}{0{,}02}
$$

Le seuil est atteint après environ $34{,}66$ ans, entre le 1er janvier 2054 et le 1er janvier 2055. **La population dépasse 20 millions d’habitants durant l’année 2054.**

## Exercice 4 (6 points)

### Q1

#### Solution

Le niveau sonore à 20 m de l’avion vaut

$$
L=10\log_{10}\left(\frac{I}{I_0}\right)
$$

$$
L\simeq10\log_{10}\left(\frac{5{,}01\times10^{-4}}{1{,}0\times10^{-12}}\right)\mathrm{dB}
$$

On obtient **environ 87 dB**. Cette valeur dépasse le seuil de danger de 85 dB indiqué sur l’échelle du sujet. **Selon cette échelle, l’ouïe de l’avitailleur est en danger à cette distance.**

### Q2

#### Solution

La direction peut équiper l’avitailleur d’un **casque antibruit adapté** afin de réduire le niveau sonore reçu par ses oreilles.

### Q3

#### Solution

Si $L_i$ désigne la mesure numéro $i$, la moyenne de la série vaut

$$
\overline{L}_{8\mathrm h}=\frac{1}{10}\sum_{i=1}^{10}L_i
$$

La somme des dix valeurs est $795{,}4$.

$$
\boxed{\overline{L}_{8\mathrm h}=79{,}54\,\mathrm{dB}}
$$

### Q4

#### Solution

On calcule l’écart-type expérimental avec le dénominateur $n-1$.

$$
\sigma_{n-1}=\sqrt{\frac{\sum_{i=1}^{n}(L_i-\overline{L}_{8\mathrm h})^2}{n-1}}
$$

La somme des carrés des écarts à la moyenne vaut $5{,}504\,\mathrm{dB}^2$. Avec $n=10$, on obtient

$$
\boxed{\sigma_{n-1}\simeq0{,}782\,\mathrm{dB}}
$$

### Q5

#### Solution

L’incertitude-type de type A sur la moyenne s’obtient en divisant l’écart-type expérimental par $\sqrt n$.

$$
u(\overline{L}_{8\mathrm h})=\frac{\sigma_{n-1}}{\sqrt{n}}
$$

$$
\boxed{u(\overline{L}_{8\mathrm h})\simeq0{,}25\,\mathrm{dB}}
$$

### Q6

#### Solution

La moyenne est inférieure au seuil de $0{,}46\,\mathrm{dB}$. L’écart en nombre d’incertitudes-types vaut

$$
\frac{80-79{,}54}{0{,}247}\simeq1{,}86
$$

Le seuil de 80 dB se situe à moins de deux incertitudes-types de la moyenne. **Le risque pour l’ouïe sur une journée de travail reste possible.**

### Q7

#### Solution

L’énergie s’obtient en multipliant l’énergie massique $E_m$ par la masse $m$ du pack.

$$
E=E_m m
$$

$$
E\simeq150\times326\,\mathrm{Wh}
$$

$$
\boxed{E\simeq48{,}9\,\mathrm{kWh}}
$$

Le calcul avec l’énergie massique indicative aboutit à une valeur **environ 6 % inférieure** aux 52 kWh annoncés. Pour obtenir 52 kWh avec 326 kg, l’énergie massique devrait être d’environ $160\,\mathrm{Wh\,kg^{-1}}$.

### Q8

#### Solution

L’énergie correspondant à la consommation complète de $7{,}0\,\mathrm{kg}$ de dihydrogène se déduit de son pouvoir calorifique.

$$
E=\mathrm{PC}\times m
$$

$$
E=142\times7{,}0\,\mathrm{MJ}
$$

$$
\boxed{E\simeq9{,}9\times10^8\,\mathrm J}
$$

### Q9

#### Solution

Le **dihydrogène est un réducteur**. Il cède des électrons à l’anode. Le **dioxygène est un oxydant**. Il capte des électrons à la cathode.

### Q10

#### Solution

L’équation à l’anode décrit une **oxydation**, car les électrons figurent parmi les produits.

$$
\mathrm{H_2(g)}\longrightarrow 2\,\mathrm{H^+(aq)}+2\,\mathrm{e^-}
$$

L’équation à la cathode décrit une **réduction**, car les électrons figurent parmi les réactifs.

$$
\mathrm{O_2(g)}+4\,\mathrm{H^+(aq)}+4\,\mathrm{e^-}\longrightarrow 2\,\mathrm{H_2O(l)}
$$

### Q11

#### Solution

On double les coefficients de la demi-équation de l’anode, puis on additionne les deux demi-équations. Les quatre électrons et les quatre ions $\mathrm{H^+}$ se compensent.

$$
\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{H_2O(l)}}
$$

### Q12

#### Solution

L’équation-bilan montre qu’une mole de dihydrogène consommée produit une mole d’eau. Les masses molaires du dihydrogène et de l’eau sont respectivement $2{,}00\,\mathrm{g\,mol^{-1}}$ et $18{,}0\,\mathrm{g\,mol^{-1}}$. La masse d’eau rejetée vaut

$$
m(\mathrm{H_2O})=m(\mathrm{H_2})\frac{M(\mathrm{H_2O})}{M(\mathrm{H_2})}
$$

$$
\boxed{m(\mathrm{H_2O})=63\,\mathrm{kg}}
$$

La masse d’eau correspond aux **7,0 kg de dihydrogène** du réservoir et aux **56 kg de dioxygène** prélevés dans l’air.

## Bilan

L’étude de la décharge associe une lecture de tension à la dérivation du modèle. En mécanique, le bilan des forces et le théorème de l’énergie cinétique s’appliquent respectivement au vol uniforme et au freinage. L’exercice de mathématiques mobilise l’exponentielle dans quatre contextes, jusqu’à la détermination d’une année de franchissement par le logarithme. Le traitement acoustique rapporte l’écart au seuil à l’incertitude-type sur la moyenne. L’équation-bilan de la pile relie les masses des réactifs à celle de l’eau produite.
