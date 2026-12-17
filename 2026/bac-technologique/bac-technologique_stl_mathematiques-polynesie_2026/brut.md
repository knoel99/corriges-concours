# Bac technologique STL — Mathématiques — Polynésie 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/07b5cac8bb6ede6337377603cccc9d5cb8ee6fe9#diff-7b5a14638d1b6a50d93d57abb7cf0ba20f9531432672b074340baa95da4c29ad) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques dure trois heures. Les quatre exercices portent sur la décomposition de l’eau oxygénée (4 points), les panneaux photovoltaïques (7 points), l’étude d’une fonction comportant une exponentielle (4 points) et la pile au citron (5 points). Les documents réponse DR1 à DR3 sont à rendre avec la copie.

## Exercice 1 — Décomposition de l’eau oxygénée

### Q1

#### Solution

La concentration initiale vaut $0{,}20\,\mathrm{mol}\cdot\mathrm{L}^{-1}$. Sur DR1, on trace la droite d’ordonnée $0{,}10\,\mathrm{mol}\cdot\mathrm{L}^{-1}$, la moitié de cette concentration. On projette son point d’intersection avec la courbe sur l’axe des temps. L’abscisse lue donne **un temps de demi-réaction d’environ 250 jours**.

### Q2

#### Solution

La vitesse de disparition est l’opposé de la dérivée de la concentration par rapport au temps.

$$
\boxed{v=-\frac{\mathrm{d}C}{\mathrm{d}t}}
$$

Elle s’exprime ici en $\mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{j}^{-1}$.

### Q3

#### Solution

On pose $k=2{,}77\times 10^{-3}$, avec $t$ exprimé en jours. Les solutions de $y'=-ky$ sont de la forme $y(t)=A\mathrm{e}^{-kt}$, où $A$ est une constante.

La condition initiale donne $A=0{,}20$ puisque $\mathrm e^0=1$. Pour tout $t\ge 0$,

$$
\boxed{y(t)=0{,}20\,\mathrm{e}^{-2{,}77\times 10^{-3}t}}
$$

### Q4

#### Solution

Comme $k>0$, l’exposant $-kt$ tend vers $-\infty$. L’exponentielle tend donc vers zéro.

$$
\boxed{\lim_{t\to+\infty}y(t)=0}
$$

### Q5

#### Solution

L’équation $y(t)=0{,}10$ se ramène à $\mathrm{e}^{-kt}=\frac12$. En appliquant le logarithme népérien, on obtient $-kt=\ln\!\left(\frac12\right)$. La solution est donc

$$
\begin{aligned}
t &=\boxed{\frac{\ln(2)}{2{,}77\times 10^{-3}}}\\
  &\approx 250\,\text{jours}.
\end{aligned}
$$

### Q6

#### Solution

Le modèle donne **250 jours à l’unité près**, en accord avec la lecture de DR1. Les concentrations expérimentales décroissent et atteignent $0{,}010\,\mathrm{mol}\cdot\mathrm{L}^{-1}$ à $1\,250$ jours d’après le tableau. Cette tendance est compatible avec la limite théorique nulle. La limite à l’infini reste une prédiction du modèle.

## Exercice 2 — Les panneaux photovoltaïques autonomes

### Partie A — Étude de rentabilité

### Q1

#### Solution

Sur DR2, on renseigne les trois transferts.

| Flèche | Forme d’énergie transférée |
| --- | --- |
| Soleil → Kit | Énergie lumineuse ou rayonnante |
| Kit → Réseau électrique | Énergie électrique |
| Kit → Environnement | Énergie thermique dissipée |

### Q2

#### Solution

La puissance lumineuse reçue est le produit de l’éclairement énergétique $E$ par la surface $S$.

$$
\begin{aligned}
P_{\mathrm{lum}} &= E S\\
                 &= (1\,000\times 3{,}92)\,\mathrm{W}\\
                 &= \boxed{3\,920\,\mathrm{W}}.
\end{aligned}
$$

### Q3

#### Solution

Le rendement rapporte la puissance électrique utile à la puissance lumineuse reçue.

$$
\begin{aligned}
\eta &= \frac{P_{\text{élec}}}{P_{\mathrm{lum}}}\\
     &= \frac{600}{3\,920}\\
     &\approx \boxed{15{,}3\,\%}.
\end{aligned}
$$

Environ **15 % de la puissance incidente** est convertie en puissance électrique. Une partie de la puissance restante est dissipée sous forme de chaleur.

### Q4

#### Solution

Le document donne $14\,600\,\mathrm{Wh}$, soit $14{,}6\,\mathrm{kWh}$ pour la semaine du 3 au 9 juillet 2023. On suppose que cette production représente la moyenne hebdomadaire sur l’année et que toute l’énergie produite remplace de l’électricité achetée à $0{,}21$ euro par kilowattheure.

$$
\begin{aligned}
E_{\mathrm{ann}} &= 52 E_{\mathrm{hebdo}}\\
                 &= (52\times 14{,}6)\,\mathrm{kWh}\\
                 &= 759{,}2\,\mathrm{kWh}.
\end{aligned}
$$

Avec $p$ le prix du kilowattheure, l’économie annuelle vaut

$$
\begin{aligned}
A_{\mathrm{ann}} &= p E_{\mathrm{ann}}\\
                 &= (0{,}21\times 759{,}2)\,\text{euros}\\
                 &\approx 159\,\text{euros}.
\end{aligned}
$$

En divisant le coût d’achat $C_{\mathrm{achat}}$ par cette économie annuelle, on trouve

$$
\begin{aligned}
T &= \frac{C_{\mathrm{achat}}}{A_{\mathrm{ann}}}\\
  &= \frac{1\,200}{0{,}21\times 759{,}2}\,\text{ans}\\
  &\approx \boxed{7{,}5\,\text{ans}}.
\end{aligned}
$$

Cette estimation est **compatible avec l’annonce de moins de dix ans**, sous les hypothèses retenues.

### Partie B — Résistance à la grêle

### Q5

#### Solution

En $N$, le grêlon part sans vitesse, donc son énergie cinétique est nulle. Son altitude vaut $h$ par rapport au niveau de référence.

$$
\boxed{E_{\mathrm m}(N)=mgh}
$$

### Q6

#### Solution

En $O$, l’énergie potentielle de pesanteur est nulle car le panneau est à l’altitude de référence. Il reste l’énergie cinétique.

$$
\boxed{E_{\mathrm m}(O)=\frac12 m v_O^2}
$$

### Q7

#### Solution

En chute libre, l’énergie mécanique se conserve, donc $E_{\mathrm m}(N)=E_{\mathrm m}(O)$. D’après Q5 et Q6,

$$
mgh=\frac12 m v_O^2.
$$

En divisant par $mg$, on obtient

$$
\boxed{h=\frac{v_O^2}{2g}}
$$

### Q8

#### Solution

Avec la vitesse d’impact de la norme, on trouve

$$
\begin{aligned}
h &= \frac{23^2}{2\times 9{,}81}\,\mathrm{m}\\
  &\approx \boxed{27\,\mathrm{m}}.
\end{aligned}
$$

Cette hauteur est très inférieure aux altitudes de formation indiquées, de $1\,000$ à $10\,000\,\mathrm{m}$. **La chute libre est inadaptée** pour expliquer une vitesse d’impact de $23\,\mathrm{m}\cdot\mathrm{s}^{-1}$ sur les hauteurs de chute envisagées.

### Q9

#### Solution

La poussée d’Archimède vaut

$$
\begin{aligned}
F_A &= \rho_{\mathrm{air}} V g\\
    &= (1{,}22\times 8{,}2\times 10^{-6}\times 9{,}81)\,\mathrm{N}\\
    &\approx 9{,}8\times 10^{-5}\,\mathrm{N}.
\end{aligned}
$$

Le poids vaut

$$
\begin{aligned}
P &= mg\\
  &= (7{,}53\times 10^{-3}\times 9{,}81)\,\mathrm{N}\\
  &\approx 7{,}39\times 10^{-2}\,\mathrm{N}.
\end{aligned}
$$

Le rapport $F_A/P$ est d’environ $1{,}3\times 10^{-3}$. **La poussée d’Archimède est négligeable devant le poids.**

### Q10

#### Solution

Dans le modèle avec frottement, la vitesse en régime permanent vaut

$$
\begin{aligned}
v_{\mathrm{rp}} &= \sqrt{\frac{mg}{k}}\\
                &= \sqrt{\frac{7{,}53\times 10^{-3}\times 9{,}81}{1{,}4\times 10^{-4}}}\,\mathrm{m}\cdot\mathrm{s}^{-1}\\
                &\approx \boxed{23\,\mathrm{m}\cdot\mathrm{s}^{-1}}.
\end{aligned}
$$

Elle est **cohérente avec la vitesse d’impact de la norme**.

## Exercice 3 — Mathématiques

### Q1

#### Solution

L’affirmation est **fausse**. La courbe de $f'$ passe sous l’axe des abscisses à gauche de $B$ et au-dessus à droite, au voisinage de $B$. Ainsi, $f$ décroît puis croît de part et d’autre de $0{,}5$. Elle admet donc un minimum local en $0{,}5$.

### Q2

#### Solution

Comme $\mathrm{e}^{\ln(4)}=4$ et $\ln(4)=2\ln(2)$,

$$
\begin{aligned}
f(\ln(4)) &= \bigl(2\ln(4)-3\bigr)\mathrm{e}^{\ln(4)}\\
          &= 4\bigl(4\ln(2)-3\bigr)\\
          &= \boxed{16\ln(2)-12}.
\end{aligned}
$$

### Q3

#### Solution

Lorsque $x$ tend vers $+\infty$, les deux facteurs $2x-3$ et $\mathrm e^x$ tendent vers $+\infty$. Par produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q4

#### Solution

Le **programme n° 1** augmente $i$ tant que $f(i)<25$ et affiche la valeur de $i$ à l’arrêt.

Pour tout entier $i\le 1$, le facteur $2i-3$ est négatif et donc $f(i)<0$. Puis $f(2)=\mathrm e^2$ est inférieur à 25, tandis que $f(3)=3\mathrm e^3$ dépasse 25. Le programme s’arrête et affiche **3**.

### Q5a

#### Solution

En dérivant $F(x)=(2x-5)\mathrm e^x$ par la règle du produit, on obtient

$$
\begin{aligned}
F'(x) &= 2\mathrm e^x+(2x-5)\mathrm e^x\\
      &= (2x-3)\mathrm e^x\\
      &= f(x).
\end{aligned}
$$

**$F$ est une primitive de $f$ sur $\mathbb R$.**

### Q5b

#### Solution

Avec la primitive de Q5a,

$$
\begin{aligned}
\int_0^2 f(x)\,\mathrm{d}x &= F(2)-F(0)\\
                           &= -\mathrm e^2-(-5)\\
                           &= \boxed{5-\mathrm e^2}.
\end{aligned}
$$

## Exercice 4 — La pile au citron

### Q1

#### Solution

Le **réducteur est le zinc solide $\mathrm{Zn(s)}$**, qui cède des électrons.

$$
\mathrm{Zn(s)} \longrightarrow \mathrm{Zn^{2+}(aq)}+2\mathrm e^-
$$

L’**oxydant est l’ion $\mathrm{H^+(aq)}$**, qui capte des électrons.

$$
2\mathrm{H^+(aq)}+2\mathrm e^- \longrightarrow \mathrm{H_2(g)}
$$

### Q2

#### Solution

La réaction consomme des ions $\mathrm{H^+(aq)}$. Leur concentration diminue dans le jus de citron. **Le pH augmente**.

### Q3

#### Solution

Sur DR3, la lame de zinc à gauche est **l’anode, borne négative**. La lame de cuivre à droite est **la cathode, borne positive**.

- Les **électrons** remontent du zinc vers le circuit, traversent le récepteur de gauche à droite et descendent vers le cuivre.
- Le **courant conventionnel** remonte du cuivre vers le circuit, traverse le récepteur de droite à gauche et descend vers le zinc.

### Q4

#### Solution

La durée de fonctionnement vaut $340\,\mathrm{s}$ et l’intensité vaut $11{,}7\times 10^{-3}\,\mathrm{A}$. La charge électrique fournie est

$$
\begin{aligned}
Q &= I\Delta t\\
  &= (11{,}7\times 10^{-3}\times 340)\,\mathrm{C}\\
  &= 3{,}978\,\mathrm{C}\\
  &\approx \boxed{4{,}0\,\mathrm{C}}.
\end{aligned}
$$

### Q5

#### Solution

D’après la demi-équation de réduction, deux ions $\mathrm{H^+}$ sont consommés pour deux électrons transférés. La quantité de matière d’ions consommés est donc celle des électrons transférés, calculée à l’aide de la constante de Faraday $F$.

$$
\begin{aligned}
n(\mathrm{H^+}) &= n(\mathrm e^-)\\
                &= \frac{Q}{F}\\
                &= \frac{3{,}978}{96\,500}\,\mathrm{mol}\\
                &\approx \boxed{4{,}1\times 10^{-5}\,\mathrm{mol}}.
\end{aligned}
$$

## Bilan

La lecture du temps de demi-réaction rejoint le calcul par le logarithme. Dans l’étude de fonction, le signe de la dérivée donne le sens de variation et la primitive donne la valeur exacte de l’intégrale. Les autres résultats reposent sur les bilans de puissance et d’énergie, puis sur le bilan des électrons à la cathode.
