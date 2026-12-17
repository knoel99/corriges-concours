# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a8d12009b92dc4c218bde03c3a3c1b5627fbb091#diff-513f44ac9f1b277b2fe87360ecfc134678b5cbf024bedacd94a0475138576a93) |

## Présentation du sujet

L'épreuve TPC7MO du CCINP 2023 comporte 42 questions réparties en trois parties indépendantes. Elle porte sur les performances thermiques et acoustiques du Kairlin® et sur l'énergie grise volumique de ce composite biosourcé.

## Partie I — Étude des performances thermiques

**I.1 — Étude analytique du régime stationnaire**

### Q1
#### Solution
La modélisation unidimensionnelle selon $x$ repose sur les hypothèses suivantes.

- Les deux dimensions latérales de la paroi sont grandes devant son épaisseur $L$ (plaque « infinie »). Loin des bords, les températures imposées sur chaque face étant uniformes, on admet l'invariance par translation selon $y$ et $z$. Ainsi, la température est uniforme dans tout plan parallèle à la paroi, donc $T = T(x,t)$.
- Le matériau est homogène et isotrope, de conductivité thermique $\lambda$ uniforme.
- Le transfert thermique se fait uniquement par conduction selon $x$ (pas d'effet de bord, pas de source interne).

### Q2
#### Solution
En régime permanent, $\partial T/\partial t = 0$. Comme $\lambda/(\rho c_p)>0$, l'équation (1) se réduit à

$$
\frac{\mathrm{d}^2 T}{\mathrm{d}x^2}=0.
$$

La dérivée $\mathrm{d}T/\mathrm{d}x$ est constante, égale à $A$. Une seconde intégration donne

$$
\boxed{T(x)=Ax+B}.
$$

### Q3
#### Solution
Les conditions aux limites $T(0) = T_{\text{int}}$ et $T(L) = T_{\text{ext}}$ donnent

$$
\begin{aligned}
B &= T_{\text{int}},\\
A &= \frac{T_{\text{ext}}-T_{\text{int}}}{L}.
\end{aligned}
$$

$$
\boxed{T(x) = T_{\text{int}} + \left(T_{\text{ext}} - T_{\text{int}}\right)\frac{x}{L}}
$$

### Q4
#### Solution
La **résistance thermique** est l'analogue thermique de la résistance électrique. C'est le rapport de l'écart de température $\Delta T=T_{\text{int}}-T_{\text{ext}}$ au flux thermique $\Phi$ traversant la paroi. Plus elle est grande, moins la paroi laisse passer de chaleur à écart de température fixé.

D'après Q3 et la loi de Fourier, la densité de courant thermique est uniforme sur la section. En orientant celle-ci selon $+\vec e_x$, on obtient

$$
\begin{aligned}
\Phi &= -\lambda S\,\frac{\mathrm{d}T}{\mathrm{d}x}\\
&= \frac{\lambda S}{L}\left(T_{\text{int}}-T_{\text{ext}}\right).
\end{aligned}
$$

Il vient donc

$$
\boxed{R_{\text{th}} = \frac{\Delta T}{\Phi} = \frac{L}{\lambda S}}.
$$

### Q5
#### Solution
Pour $S=1{,}0\,\mathrm{m^2}$ et $R_{\text{th}}=3{,}2\,\mathrm{K\,W^{-1}}$, on trouve

$$
\begin{aligned}
L &= R_{\text{th}}\,\lambda S\\
&= 3{,}2\times 3{,}7\times 10^{-2}\times 1{,}0\,\mathrm m\\
&= 0{,}1184\,\mathrm m.
\end{aligned}
$$

Il faut donc une épaisseur d'environ **12 cm**.

**I.2 — Étude numérique du régime transitoire**

### Q6
#### Solution
Les $N_x$ points régulièrement espacés sur $[0,L]$ définissent $N_x-1$ intervalles. Le pas spatial est

$$
\boxed{\mathrm{d}x = \frac{L}{N_x-1}}.
$$

Comme $x_0=0$, l'abscisse du point d'indice $i$ pour $0\leq i\leq N_x-1$ est

$$
\boxed{x_i = i\,\mathrm{d}x}.
$$

### Q7
#### Solution
Notons $D_i^n=(T_{i+1}^n-T_i^n)/\mathrm{d}x$ la différence avant approchant la dérivée spatiale en $(x_i,t_n)$. En appliquant de nouveau la différence avant, pour $0\le i\le N_x-3$, on obtient

$$
\begin{aligned}
\frac{\partial^2 T}{\partial x^2}(x_i,t_n)
&\simeq \frac{D_{i+1}^n-D_i^n}{\mathrm{d}x}\\
&= \frac{(T_{i+2}^n-T_{i+1}^n)-(T_{i+1}^n-T_i^n)}{(\mathrm{d}x)^2}\\
&= \boxed{\frac{T_{i+2}^n-2T_{i+1}^n+T_i^n}{(\mathrm{d}x)^2}}.
\end{aligned}
$$

### Q8
#### Solution
L'équation (2) discrétisée s'écrit

$$
\frac{T_i^{n+1}-T_i^n}{\mathrm{d}t}
=k_{\text{th}}\frac{T_{i+2}^n-2T_{i+1}^n+T_i^n}{(\mathrm{d}x)^2}.
$$

En multipliant par $\mathrm{d}t$ et en isolant $T_i^{n+1}$, on trouve

$$
\boxed{T_i^{n+1}=T_i^n+K\left(T_{i+2}^n-2T_{i+1}^n+T_i^n\right)}
$$

avec

$$
\boxed{K=\frac{k_{\text{th}}\,\mathrm{d}t}{(\mathrm{d}x)^2}}.
$$

La diffusivité $k_{\text{th}}=\lambda/(\rho c_p)$ s'exprime en $\mathrm{m^2\,s^{-1}}$, donc $K$ est sans dimension.

### Q9
#### Solution
À la ligne 21, on écrit

```python
dx = L / (Nx - 1)
```

### Q10
#### Solution
À la ligne 24, on écrit

```python
K = kth * dt / dx**2
```

### Q11
#### Solution
La première ligne correspond à $x=0$. Il faut y imposer la température intérieure à toutes les dates, y compris à $t=0$. La ligne 28 est donc

```python
T[0, :] = Tint
```

La dernière ligne reste à `Text`, valeur déjà affectée à tout le tableau à la ligne 27.

### Q12
#### Solution
La relation (3) fait intervenir $T_{i-1}^n$ et $T_{i+1}^n$. Elle ne s'applique qu'aux points **intérieurs**, d'indices $1$ à $N_x-2$ inclus. La ligne 32 s'écrit donc

```python
for i in range(1, Nx - 1):
```

### Q13
#### Solution
À la ligne 33, les trois températures du membre de droite sont lues dans la colonne `n`. On écrit le résultat dans la colonne suivante.

```python
T[i, n + 1] = (1 - 2*K) * T[i, n] + K * (T[i + 1, n] + T[i - 1, n])
```

### Q14
#### Solution
À $t=0$, l'isolant est à $T_{\text{ext}}$ partout sauf en $x=0$ où $T=T_{\text{int}}$. C'est la courbe à points ronds de la figure 5, repérée par $t_3$.

L'isolant se réchauffe. À $x=5\,\mathrm{cm}$, on lit ensuite environ $7{,}3\,^\circ\mathrm{C}$ sur la courbe à croix et $10{,}8\,^\circ\mathrm{C}$ sur la courbe en tirets. Ainsi, avec les étiquettes de la figure,

$$
\boxed{t_3<t_1<t_2}.
$$

### Q15
#### Solution
D'après Q2, le profil stationnaire est affine. À $t_2$, la courbe en tirets de la figure 5 est proche de la droite joignant les températures imposées aux deux faces. Sa faible courbure traduit, d'après l'équation (1), une évolution lente de la température.

Le régime permanent est donc **approché**. Il subsiste au centre un écart d'environ $1{,}7\,^\circ\mathrm{C}$ entre les $12{,}5\,^\circ\mathrm{C}$ prévus par Q3 et les $10{,}8\,^\circ\mathrm{C}$ lus sur la figure.

## Partie II — Étude des performances acoustiques

**II.1 — Modélisation de la propagation des ondes acoustiques**

### Q16
#### Solution
La surpression et la variation de masse volumique sont petites devant les valeurs au repos. La vitesse vibratoire est petite devant la célérité du son. On suppose donc

$$
\boxed{\begin{aligned}
|P_1| &\ll P_a,\\
|\rho_1| &\ll \rho_a,\\
|v_1| &\ll c.
\end{aligned}}
$$

Ces inégalités permettent de négliger les produits de perturbations lors de la linéarisation des équations.

### Q17
#### Solution
La compressibilité $\chi_S$ est homogène à l'inverse d'une pression. En notant $\mathsf M$, $\mathsf L$ et $\mathsf T$ les dimensions de masse, de longueur et de temps, on obtient

$$
\begin{aligned}
\left[\rho_a\right] &= \mathsf M\,\mathsf L^{-3},\\
\left[\chi_S\right] &= \mathsf M^{-1}\mathsf L\,\mathsf T^2,\\
\left[\rho_a^\alpha\chi_S^\beta\right] &= \mathsf M^{\alpha-\beta}\mathsf L^{-3\alpha+\beta}\mathsf T^{2\beta}.
\end{aligned}
$$

L'identification avec $[c]=\mathsf L\,\mathsf T^{-1}$ impose

$$
\begin{cases}
\alpha-\beta=0,\\
-3\alpha+\beta=1,\\
2\beta=-1.
\end{cases}
$$

On trouve $\boxed{\alpha=\beta=-1/2}$. La forme imposée par l'énoncé donne alors

$$
\boxed{c = \frac{1}{\sqrt{\rho_a\,\chi_S}}}.
$$

### Q18
#### Solution
D'après Q17, $\rho_a c^2=1/\chi_S$ est homogène à une pression. En divisant par $c$, on voit que $\rho_a c$ est homogène à un rapport pression sur vitesse. L'unité commune est

$$
\boxed{\mathrm{Pa\,s\,m^{-1}}=\mathrm{kg\,m^{-2}\,s^{-1}}}.
$$

### Q19
#### Solution
D'après (5), $P_i=+\rho_a c\,v_i$ pour l'onde directe d'argument $t-x/c$ et $P_r=-\rho_a c\,v_r$ pour l'onde rétrograde d'argument $t+x/c$. L'air étant initialement au repos, $v(x,t)=v_1(x,t)$. La somme des deux vitesses donne

$$
\boxed{v_1(x,t) = \frac{1}{\rho_a c}\left[P_i\!\left(t - \frac{x}{c}\right) - P_r\!\left(t + \frac{x}{c}\right)\right]}.
$$

**II.2 — Réflexion et transmission des ondes acoustiques**

### Q20
#### Solution
L'onde réfléchie se propage vers les $x$ décroissants. À phase $\omega t+kx$ constante, on a $\mathrm{d}x/\mathrm{d}t=-\omega/k=-c$. L'équation (5) donne donc $\underline v_r=-\underline P_r/Z$, soit

$$
\boxed{\underline v_r(x,t)=-\frac{\underline r P_0}{Z}\exp\!\left[\mathrm i(\omega t+kx)\right]}.
$$

L'onde transmise se propage vers les $x$ croissants. À phase $\omega t-kx$ constante, on a $\mathrm{d}x/\mathrm{d}t=+\omega/k=+c$. Cette fois, $\underline v_t=+\underline P_t/Z$, soit

$$
\boxed{\underline v_t(x,t)=\frac{\underline t P_0}{Z}\exp\!\left[\mathrm i(\omega t-kx)\right]}.
$$

### Q21
#### Solution
Dans le milieu 1, les ondes incidente et réfléchie se superposent. À chaque position et à chaque instant,

$$
\boxed{\begin{aligned}
\underline P_1(x,t)&=\underline P_i(x,t)+\underline P_r(x,t),\\
\underline v_1(x,t)&=\underline v_i(x,t)+\underline v_r(x,t).
\end{aligned}}
$$

### Q22
#### Solution
Sur l'axe $x$, la force de pression de l'air de gauche vaut $S(P_a+P_1)$ et celle de l'air de droite vaut $-S(P_a+P_2)$. Les contributions de la pression au repos se compensent. La plaque est imperméable, donc sa vitesse est celle de l'air à son contact, soit $v_2(0,t)$ au premier ordre.

Pour une masse $m=\sigma S$, la deuxième loi de Newton projetée sur $x$ donne, en notation complexe,

$$
\sigma S\,\frac{\mathrm d\underline v_2}{\mathrm dt}(0,t)
=S\bigl(\underline P_1(0,t)-\underline P_2(0,t)\bigr).
$$

Après division par $S$,

$$
\boxed{\sigma\,\frac{\mathrm d\underline v_2}{\mathrm dt}(0,t)
=\underline P_1(0,t)-\underline P_2(0,t)}.
$$

En utilisant Q21 et le fait que seule l'onde transmise existe dans le milieu 2, on retrouve l'équation (6).

$$
\boxed{\sigma\,\frac{\mathrm d\underline v_t}{\mathrm dt}(0,t)
=\underline P_i(0,t)+\underline P_r(0,t)-\underline P_t(0,t)}.
$$

### Q23
#### Solution
En $x=0$, toutes les ondes ont le facteur commun $P_0\exp(\mathrm i\omega t)$. La vitesse transmise vaut ce facteur multiplié par $\underline t/Z$. Sa dérivée temporelle s'obtient en la multipliant par $\mathrm i\omega$. En simplifiant (6) par le facteur commun, on trouve

$$
\mathrm i\omega\sigma\,\frac{\underline t}{Z}=1+\underline r-\underline t.
$$

En regroupant les termes en $\underline t$, on obtient la relation (7).

$$
\boxed{\underline t\left(1+\mathrm i\frac{\omega\sigma}{Z}\right)=1+\underline r}.
$$

### Q24
#### Solution
En $x=0$, la continuité de la vitesse s'écrit

$$
\frac{P_0}{Z}\exp(\mathrm i\omega t)(1-\underline r)
=\frac{P_0}{Z}\exp(\mathrm i\omega t)\,\underline t.
$$

Le signe moins provient de la vitesse de l'onde réfléchie. Il vient donc

$$
\boxed{1-\underline r=\underline t}.
$$

### Q25
#### Solution
D'après (8), $\underline r=1-\underline t$. En reportant dans (7), on obtient

$$
\begin{aligned}
\underline t\left(1+\mathrm i\frac{\omega\sigma}{Z}\right)&=2-\underline t,\\
\underline t\left(2+\mathrm i\frac{\omega\sigma}{Z}\right)&=2.
\end{aligned}
$$

En posant $\omega_c=2Z/\sigma$, on trouve

$$
\boxed{\underline t = \frac{2Z}{2Z+\mathrm i\sigma\omega}
=\frac{1}{1+\mathrm i\omega/\omega_c}}.
$$

### Q26
#### Solution
Les deux milieux étant de même nature, le rapport des puissances transmise et incidente vaut

$$
\frac{I_t}{I_i}=|\underline t|^2=\frac{1}{1+(\omega/\omega_c)^2}.
$$

Comme $\omega=2\pi f$ et $\omega_c=2Z/\sigma$, l'indice d'affaiblissement en décibels est

$$
\boxed{R_{\mathrm{dB}}(f)=10\log_{10}\!\left[1+\left(\frac{\pi\sigma f}{Z}\right)^2\right]}.
$$

Cet indice croît avec $f$ pour $f\geq 0$. La fraction de puissance transmise décroît donc avec la fréquence. **La paroi transmet mieux les basses fréquences.**

**II.3 — Analyse des résultats expérimentaux**

### Q27
#### Solution
Dans `data[:, j]`, les deux-points sélectionnent toutes les lignes et `j` désigne la colonne, les indices commençant à zéro. Le code Python 2 extrait ainsi trois tableaux de même longueur.

- Ligne 5, `f = data[:, 0]` extrait les fréquences.
- Ligne 6, `Ie = data[:, 1]` extrait les intensités émises.
- Ligne 7, `Ir = data[:, 2]` extrait les intensités reçues après transmission.

### Q28
#### Solution
La division de `Ie` par `Ir` puis le logarithme décimal s'effectuent terme à terme. À la ligne 9, on écrit

```python
RdB = 10 * np.log10(Ie / Ir)
```

### Q29
#### Solution
**Non.** Quand la fréquence passe de $400$ à $4\,000\,\mathrm{Hz}$, l'indice d'affaiblissement de la figure 8 décroît d'environ $3{,}3$ à $1{,}2\,\mathrm{dB}$. Le modèle de Q26 prévoit au contraire un indice croissant. Il ne reproduit donc pas la tendance expérimentale sur cette plage de fréquences.

## Partie III — Étude de la fabrication du Kairlin®

**III.1 — Étude macroscopique du matériau**

### Q30
#### Solution
À $300\,\mathrm{nm}$, la figure 10 donne une transmittance d'environ $89\,\%$ pour le PLA et $1\,\%$ pour le lin. À $700\,\mathrm{nm}$, on lit respectivement environ $91\,\%$ et $3{,}5\,\%$.

Le PLA transmet presque autant de lumière dans les deux cas, tandis que le lin en transmet nettement moins à $300\,\mathrm{nm}$. Le rapport des intensités transmises par le PLA et par le lin vaut environ $89$ à cette longueur d'onde, contre $26$ à $700\,\mathrm{nm}$. On choisit donc **la source à 300 nm**.

**L'élément le plus sombre est celui de transmittance la plus faible**, donc la fibre de lin.

### Q31
#### Solution
Le test est strict. Un pixel de valeur égale au seuil devient noir.

```python
def seuil(Vpixel: int, Vseuil: int = 100) -> int:
    if Vpixel > Vseuil:
        return 255            # pixel blanc
    else:
        return 0              # pixel noir
```

### Q32
#### Solution
À la ligne 15, le nombre de pixels est le produit des deux dimensions de l'image.

```python
nb_pixels = nb_lignes * nb_colonnes
```

### Q33
#### Solution
À la ligne 21, on remplace le pixel courant dans le tableau reçu en argument.

```python
image[i, j] = valeur
```

### Q34
#### Solution
Chaque pixel noir contribue pour 0 et chaque pixel blanc pour 255. La somme vaut donc $255\,N_b$, où $N_b$ est le nombre de pixels blancs. La ligne 23 s'écrit

```python
Pourcentage = 100 * somme / (255 * nb_pixels)
```

### Q35
#### Solution
Le code balaie chaque pixel une seule fois et lui applique `seuil`, qui s'exécute en temps constant. Le nombre d'itérations est exactement `nb_lignes * nb_colonnes`. Les autres opérations de chaque itération ont aussi un coût constant. Le temps d'exécution est donc **linéaire en nombre de pixels**, d'ordre

$$
\boxed{\Theta\!\left(\mathtt{nb\_lignes}\times\mathtt{nb\_colonnes}\right)}.
$$

### Q36
#### Solution
On suppose la coupe représentative du composite et on assimile la fraction surfacique de lin à sa fraction volumique. Pour $V=1{,}0\,\mathrm{m^3}$, les fibres occupent $0{,}42\,\mathrm{m^3}$ et le PLA $0{,}58\,\mathrm{m^3}$. Les masses sont donc

$$
\begin{aligned}
m_{\text{fibres}} &= \rho_{\text{lin}}\times 0{,}42\,V\\
&= 1{,}4\times 10^3\times 0{,}42\,\mathrm{kg}\\
&= \boxed{588\,\mathrm{kg}},\\
m_{\text{PLA}} &= \rho_{\text{PLA}}\times 0{,}58\,V\\
&= 1{,}2\times 10^3\times 0{,}58\,\mathrm{kg}\\
&= \boxed{696\,\mathrm{kg}}.
\end{aligned}
$$

À deux chiffres significatifs, on obtient environ **590 kg de lin et 700 kg de PLA**.

**III.2 — Étude de la fabrication du polymère**

### Q37
#### Solution
Posons $u(t)=[M](t)-[M]_{\text{éq}}$. La concentration d'équilibre étant constante, l'équation (10) devient

$$
u'(t)=-k\,u(t).
$$

La solution vérifiant $u(0)=[M]_0-[M]_{\text{éq}}$ est $u(t)=u(0)\exp(-kt)$. On en déduit

$$
\boxed{[M](t)=[M]_{\text{éq}}+\bigl([M]_0-[M]_{\text{éq}}\bigr)\exp(-kt)}.
$$

### Q38
#### Solution
Posons $a=[M]_{\text{éq}}/[M]_0$. L'expression du taux de conversion donne

$$
\begin{aligned}
0{,}95&=(1-a)\left(1-\exp(-kt_{95})\right),\\
\exp(-kt_{95})&=\frac{0{,}05-a}{1-a}.
\end{aligned}
$$

La conversion limite vaut $1-a$. Pour atteindre $95\,\%$ en un temps fini, il faut donc $a<0{,}05$. Sous cette condition, le logarithme népérien donne

$$
\boxed{t_{95}=\frac{1}{k}\ln\!\left(
\frac{1-[M]_{\text{éq}}/[M]_0}{0{,}05-[M]_{\text{éq}}/[M]_0}
\right)}.
$$

### Q39
#### Solution
Avec $[M]_0=1{,}2\,\mathrm{mol\,L^{-1}}$ et $[M]_{\text{éq}}=1{,}8\times10^{-2}\,\mathrm{mol\,L^{-1}}$, on trouve $a=0{,}015$. La condition de Q38 est remplie. Pour $k=4{,}6\times10^{-5}\,\mathrm{s^{-1}}$,

$$
\begin{aligned}
t_{95}&=\frac{1}{4{,}6\times10^{-5}}\ln\!\left(\frac{0{,}985}{0{,}035}\right)\,\mathrm s\\
&\simeq 7{,}25\times10^4\,\mathrm s\\
&\simeq \boxed{20{,}2\,\mathrm h}.
\end{aligned}
$$

**Oui**, cette durée est compatible avec la figure 12. Les points ronds indiquent une conversion proche de $0{,}95$ vers $20\,\mathrm h$. Les concentrations initiales des différentes séries ne sont pas précisées, ce qui empêche d'attribuer avec certitude une courbe à la concentration étudiée.

**III.3 — Calcul de l’énergie grise volumique du Kairlin®**

### Q40
#### Solution
En assimilant la dépense énergétique de la synthèse à celle du chauffage, on trouve pour les $20\,\mathrm h$ de fonctionnement

$$
\begin{aligned}
E &= P\,\Delta t\\
&= 0{,}050\,\mathrm{kW}\times20\,\mathrm h\\
&= \boxed{1{,}0\,\mathrm{kWh}}.
\end{aligned}
$$

### Q41
#### Solution
Le volume de mélange réactionnel est $V=50\,\mathrm{mL}=5{,}0\times10^{-5}\,\mathrm{m^3}$. L'énergie de synthèse par unité de volume vaut donc

$$
\begin{aligned}
E_{g,\text{PLA}}&=\frac{E}{V}\\
&=\frac{1{,}0}{5{,}0\times10^{-5}}\,\mathrm{kWh\,m^{-3}}\\
&=\boxed{2{,}0\times10^4\,\mathrm{kWh\,m^{-3}}}.
\end{aligned}
$$

### Q42
#### Solution
L'énergie grise volumique du composite est la moyenne des énergies grises volumiques des constituants, pondérée par leurs fractions volumiques (Q36). Pour le lin, on utilise la valeur $40\,\mathrm{kWh\,m^{-3}}$ donnée dans la question. Le tableau indique $30\,\mathrm{kWh\,m^{-3}}$ pour les fibres de lin prises comme isolant de référence.

$$
\begin{aligned}
E_{g,\text{Kairlin}} &= 0{,}42\, E_{g,\text{lin}} + 0{,}58\, E_{g,\text{PLA}}\\
&= (0{,}42\times40+0{,}58\times20\,000)\,\mathrm{kWh\,m^{-3}}\\
&= \boxed{11\,616{,}8\,\mathrm{kWh\,m^{-3}}}.
\end{aligned}
$$

En appliquant le facteur de réduction annoncé à la dépense du composite, on obtient à l'échelle industrielle

$$
\begin{aligned}
E_{g,\text{ind}}&\simeq\frac{E_{g,\text{Kairlin}}}{15}\\
&\simeq\boxed{774\,\mathrm{kWh\,m^{-3}}}.
\end{aligned}
$$

Cette valeur se situe **entre celles des polyesters et du polystyrène extrudé** (respectivement 600 et 850 en $\mathrm{kWh\,m^{-3}}$). Elle reste supérieure à celle de la laine de verre (250) et inférieure à celle de la mousse de polyuréthane (1 100).
