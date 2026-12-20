# X-ENS PC — Physique B 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 5.5 | max · standard | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6b4ab99569c0be3c1a2458a165614309916a8dd9#diff-22d403cfcd6d99bb11f320590b82eba496fa53fe3420dfb4146e4c0bdcc9df5d) |

## Présentation du sujet

Épreuve de physique B de la filière PC, concours X-ENS 2020 : 4 heures, calculatrice interdite. Le sujet, « Ondes de gravité dans un fluide », comporte 42 questions réparties en deux parties indépendantes.

- **Partie 1 — Ondes de surface (Q1 à Q25).** Un cylindre flotte à moitié immergé dans un canal. On établit la pulsation de ses oscillations verticales (analyse dimensionnelle, puis poussée d'Archimède), on exploite un enregistrement $Y(t)$, on montre que la traînée n'explique pas l'amortissement, puis on l'attribue au rayonnement d'ondes de surface : chronophotographie, relation de dispersion $\omega^2 = gk\tanh(kH)$, bilan d'énergie et facteur de qualité.
- **Partie 2 — Ondes internes (Q26 à Q42).** Dans une eau linéairement stratifiée, un cylindre oscille entre deux eaux. Les équations linéarisées donnent la relation de dispersion $\omega^2(k_x^2+k_y^2) = \alpha^2k_x^2$, d'où des vitesses de phase et de groupe orthogonales ; on interprète une croix de Saint-André, puis on étudie la réflexion sur une paroi verticale et sur une pente critique.

Valeurs usuelles non fournies par l'énoncé : $g \approx 9{,}8\ \text{m}\cdot\text{s}^{-2}$ et $\rho = 1{,}0\times10^3\ \text{kg}\cdot\text{m}^{-3}$ pour l'eau. Les valeurs lues sur les figures 2, 3 et 5 de l'énoncé sont des estimations, dont la précision est indiquée. Les schémas demandés sont donnés sous forme de tracés textuels.

## Partie 1 — Ondes de surface

### Q1

#### Solution

À l'équilibre, le flotteur, de volume $V = \pi D^2L/4$, est soumis à son poids et à la poussée d'Archimède, égale au poids de l'eau déplacée (l'action de l'air est négligée). À moitié immergé, il déplace le volume $V/2$ :

$$\rho_cVg = \rho\,\frac{V}{2}\,g$$

$$\boxed{\rho_c = \frac{\rho}{2}}$$

Numériquement, $\rho_c = 5{,}0\times10^2\ \text{kg}\cdot\text{m}^{-3}$.

### Q2

#### Solution

**Paramètres pertinents.** Écarté de $u$, le flotteur subit une force de rappel : la variation de la poussée d'Archimède, qui fait intervenir $\rho$, $g$ et la géométrie de la partie immergée ($D$ et $L$). Son inertie est sa masse $m = \rho_c\pi D^2L/4$, qui fait intervenir $\rho_c$, $D$ et $L$. Sont écartés la profondeur $H$ (le fond n'influence pas le mouvement, par hypothèse), la viscosité (aucune dissipation), l'air (négligé) et l'amplitude (petites oscillations, donc linéaires et isochrones). Ainsi :

$$\omega_0^2 = f(g, \rho, \rho_c, D, L)$$

**Analyse dimensionnelle.**

| Grandeur | $\omega_0^2$ | $g$ | $\rho$ et $\rho_c$ | $D$ et $L$ |
|---|---|---|---|---|
| Dimension | $\mathsf{T}^{-2}$ | $\mathsf{L}\,\mathsf{T}^{-2}$ | $\mathsf{M}\,\mathsf{L}^{-3}$ | $\mathsf{L}$ |

Six grandeurs et trois dimensions indépendantes donnent trois nombres sans dimension, par exemple $\omega_0^2D/g$, $\rho_c/\rho$ et $L/D$. Seul $g$ contient le temps, donc $\omega_0^2$ est proportionnel à $g$ ; la masse n'apparaît que dans $\rho$ et $\rho_c$, donc seulement par leur rapport :

$$\omega_0^2 = \frac{g}{D}\,\Phi\!\left(\frac{\rho_c}{\rho}, \frac{L}{D}\right)$$

**Arguments physiques.** La force de rappel et la masse sont toutes deux proportionnelles à $L$, car chaque tranche d'épaisseur $\mathrm{d}z$ du flotteur se comporte de la même façon : $L$ se simplifie et $\Phi$ ne dépend pas de $L/D$. La raideur est proportionnelle à $\rho g$ et la masse à $\rho_c$, donc, à géométrie d'immersion donnée, $\omega_0^2$ est proportionnel à $\rho/\rho_c$. Cette géométrie est fixée par la demi-immersion, qui impose $\rho_c/\rho = 1/2$. Il reste :

$$\boxed{\omega_0^2 = C\,\frac{g}{D}}$$

où $C$ est une constante numérique. $\omega_0^2$ ne dépend ni de $L$, ni de $H$, ni, à demi-immersion imposée, des masses volumiques. La question 4 donne $C = 8/\pi$.

### Q3

#### Solution

À l'équilibre, la surface libre passe par l'axe du cylindre : la section à la flottaison est un rectangle de largeur $D$ et de longueur $L$. Si le flotteur monte de $u$, la ligne de flottaison se trouve à la distance $u$ sous l'axe, et le volume immergé perd la tranche comprise entre ces deux plans. En notant $s$ la cote comptée depuis l'axe, la corde vaut $2\sqrt{R^2-s^2}$, égale à $D$ à un terme relatif d'ordre $s^2/R^2$ près :

$$\begin{aligned}
\delta V_{\text{im}} &= -L\int_{-u}^{0}2\sqrt{R^2-s^2}\,\mathrm{d}s \\
&= -LDu\left(1 + O\!\left(\frac{u^2}{R^2}\right)\right)
\end{aligned}$$

$$\boxed{\delta V_{\text{im}} = -L\,D\,u}$$

Le signe traduit qu'un flotteur qui monte ($u > 0$) est moins immergé.

### Q4

#### Solution

On applique le principe fondamental de la dynamique au flotteur dans $\mathcal{R}$ galiléen, en projection sur $\vec u_y$ (poids et poussée d'Archimède, en vertu du N.B. de l'énoncé) :

$$m\ddot Y = -mg + \rho g\left(V_{\text{im},0} + \delta V_{\text{im}}\right)$$

À l'équilibre $mg = \rho gV_{\text{im},0}$, et $\ddot Y = \ddot u$. Avec $\delta V_{\text{im}} = -LDu$ et $m = \rho_c\pi D^2L/4$, c'est-à-dire $m = \rho\pi D^2L/8$ :

$$\frac{\rho\pi D^2L}{8}\,\ddot u = -\rho gLD\,u$$

$$\ddot u + \omega_0^2\,u = 0$$

$$\boxed{\omega_0 = \sqrt{\frac{8g}{\pi D}}}$$

On retrouve la forme $Cg/D$ de Q2, avec $C = 8/\pi$, soit environ 2,5, et $L$ s'est simplifié.

### Q5

#### Solution

$$\begin{aligned}
f_0 &= \frac{\omega_0}{2\pi} \\
&= \frac{1}{2\pi}\sqrt{\frac{8g}{\pi D}}
\end{aligned}$$

Avec $\pi D \approx 0{,}471$ m, on obtient $8g/(\pi D) \approx 1{,}7\times10^2\ \text{s}^{-2}$, puis $\omega_0 \approx 12{,}9\ \text{rad}\cdot\text{s}^{-1}$ :

$$\boxed{f_0 \approx 2{,}1\ \text{Hz}}$$

La période correspondante est $T_0 \approx 0{,}49$ s.

### Q6

#### Solution

**Lecture de la figure 2.** Jusqu'à $t \approx 0{,}5$ s, $Y$ reste constant vers $-9{,}8$ mm : le flotteur est maintenu enfoncé, puis lâché. Il oscille ensuite autour de $Y = 0$, ce qui confirme $Y_0 = 0$ : à demi-immersion, le centre est au niveau de la surface libre, où se trouve l'origine. Extremums successifs relevés :

| $t$ (s) | 0,78 | 1,03 | 1,28 | 1,55 | 1,73 |
|---|---|---|---|---|---|
| $Y$ (mm) | +3,5 | −2,0 | +0,8 | −0,5 | +0,35 |

**Amplitude initiale.** L'écart initial $u_0 = Y(0) - Y_0$ vaut environ $-10$ mm, soit $|u_0| \approx 1{,}0$ cm. Comme $|u_0|/R \approx 0{,}13$, l'hypothèse $|u| \ll R$ est raisonnablement vérifiée.

**Pseudo-fréquence.** Deux pseudo-périodes séparent les maximums de 0,78 s et de 1,73 s, et une seule les minimums de 1,03 s et de 1,55 s, d'où $T_{\text{exp}} \approx 0{,}49$ s :

$$\boxed{f_{\text{exp}} \approx 2{,}0\ \text{Hz}}$$

**Facteur de qualité, par le décrément logarithmique.** Pour $\ddot u + (\omega_0/Q)\dot u + \omega_0^2u = 0$, l'amplitude décroît en $\exp(-\omega_0t/2Q)$. Deux extremums de même signe séparés d'une pseudo-période sont donc dans le rapport $\exp(\delta)$, avec $\delta \approx \pi/Q$ tant que $Q$ n'est pas trop petit. On lit $\ln(3{,}5/0{,}8) \approx 1{,}5$ et $\ln(2{,}0/0{,}5) \approx 1{,}4$ ; sur deux pseudo-périodes, $\tfrac12\ln(3{,}5/0{,}35) \approx 1{,}15$. Ainsi $\delta$ est compris entre 1,2 et 1,5 :

$$Q \approx \frac{\pi}{\delta}$$

$$\boxed{Q \approx 2{,}5}$$

à 0,5 près. Contrôle : au bout de $Q$ pseudo-périodes, l'amplitude est divisée par $e^{\pi} \approx 23$. On passe de 10 mm à environ 0,4 mm vers $t \approx 1{,}7$ s, soit environ 2,5 pseudo-périodes après le lâcher.

### Q7

#### Solution

$f_{\text{exp}} \approx 2{,}0$ Hz et $f_0 \approx 2{,}05$ Hz diffèrent d'environ 3 %, moins que la précision de la lecture (environ 5 %). L'amortissement abaisse d'ailleurs légèrement la pseudo-fréquence :

$$f_{\text{exp}} = f_0\sqrt{1 - \frac{1}{4Q^2}}$$

soit $f_{\text{exp}} \approx 0{,}98\,f_0$ pour $Q \approx 2{,}5$, ce qui est compatible avec l'écart observé. **Le modèle, poussée d'Archimède et inertie du seul flotteur, prévoit correctement la fréquence des oscillations**, alors même que l'amortissement est fort.

### Q8

#### Solution

Le nombre de Reynolds compare, dans l'équation de Navier-Stokes, le terme convectif $\rho(\vec v\cdot\overrightarrow{\text{grad}})\vec v$, d'ordre $\rho V^2/D$, au terme visqueux $\eta\Delta\vec v$, d'ordre $\eta V/D^2$ :

$$\boxed{R_e = \frac{VD}{\nu}}$$

- **Vitesse caractéristique** : celle du flotteur, d'amplitude $V \sim \omega_0|u_0|$.
- **Longueur caractéristique** : le diamètre $D$. L'écoulement est plan, dans $(O,x,y)$ : la vitesse varie à l'échelle de la section du cylindre, et rien ne varie le long de l'axe, si bien que $L$ ne joue aucun rôle.

Estimation : $\omega_0|u_0| \approx 0{,}13\ \text{m}\cdot\text{s}^{-1}$, tandis que la pente maximale de la figure 2 donne environ $0{,}08\ \text{m}\cdot\text{s}^{-1}$, l'amortissement étant fort. Avec $V \approx 0{,}1\ \text{m}\cdot\text{s}^{-1}$ :

$$R_e \approx \frac{0{,}1\times0{,}15}{10^{-6}}$$

$$\boxed{R_e \sim 10^4}$$

**Commentaire.** $R_e \gg 1$ : le transport convectif de quantité de mouvement l'emporte largement sur la diffusion visqueuse. La viscosité n'agit que dans une couche limite mince, d'épaisseur de l'ordre de $D/\sqrt{R_e} \sim 1$ mm ; l'écoulement décolle et forme un sillage, et la traînée, essentiellement due à la pression, est quadratique en vitesse. Comme $|u_0| \ll D$, le sillage n'a toutefois pas le temps de se développer complètement au cours d'une oscillation.

### Q9

#### Solution

Pour une sphère de rayon $R$ aux nombres de Reynolds élevés, compris entre $10^3$ et $10^5$ environ, la traînée est quadratique, $\vec F = -\frac12C_x\rho\pi R^2\lVert\vec V\rVert\vec V$, avec un coefficient $C_x \approx 0{,}4$ à $0{,}5$ quasi constant. La loi de Stokes, linéaire en vitesse, ne vaut que pour $R_e \ll 1$. Pour le cylindre se déplaçant perpendiculairement à son axe, la surface frontale $\pi R^2$ est remplacée par le maître-couple $S = DL$ :

$$\boxed{\vec F_T = -\frac12\,C_x\,\rho\,D\,L\,|V|\,V\,\vec u_y}$$

avec $C_x$ de l'ordre de 1 pour un cylindre dans ce domaine de $R_e$. Le facteur $|V|V$ garantit que la force s'oppose toujours au mouvement.

### Q10

#### Solution

On prend pour grandeurs caractéristiques l'amplitude $u_m$ des oscillations (initialement $u_m \approx |u_0|$) et l'amplitude de vitesse $V_m \approx \omega_0u_m$. La force de rappel de Q4 a pour amplitude $\rho gLD\,u_m$, et la traînée $\frac12C_x\rho DL\,V_m^2$ :

$$\begin{aligned}
K_{TR} &= \frac{\frac12C_x\rho DL\,\omega_0^2u_m^2}{\rho gLD\,u_m} \\
&= \frac{C_x\,\omega_0^2\,u_m}{2g}
\end{aligned}$$

Avec $\omega_0^2 = 8g/(\pi D)$ :

$$\boxed{K_{TR} = \frac{4C_x}{\pi}\,\frac{u_m}{D}}$$

### Q11

#### Solution

Avec $C_x \approx 1$, $u_m \approx 1$ cm et $D = 15$ cm :

$$K_{TR} \approx \frac{4}{15\pi}$$

$$\boxed{K_{TR} \approx 0{,}08}$$

Avec la vitesse maximale mesurée ($0{,}08\ \text{m}\cdot\text{s}^{-1}$), le rapport $C_xV^2/(2gu_m)$ ne vaut que 0,03. De plus, $K_{TR}$ est proportionnel à $u_m$ et diminue avec l'amplitude.

**Conclusion.** Pour un oscillateur à amortissement linéaire, le rapport des amplitudes de la force dissipative et de la force de rappel vaut $1/Q$ : le $Q \approx 2{,}5$ observé demanderait un rapport voisin de 0,4. La traînée en fournit au plus 0,1, et de moins en moins à mesure que l'amplitude décroît. Un bilan d'énergie sur une période (traînée quadratique, vitesse $\omega_0u_m\sin\omega_0t$) donne le facteur de qualité qu'aurait la seule traînée :

$$Q_T = \frac{3\pi^2}{32\,C_x}\,\frac{D}{u_m}$$

soit $Q_T \approx 14$ au début des oscillations, et davantage ensuite. **La traînée ne contribue que marginalement à l'amortissement**, pour moins de 20 % au début : un autre mécanisme domine.

### Q12

#### Solution

Chaque ligne de l'image du bas représente l'état de la ligne de pixels à un instant donné : le temps croît vers le bas et l'abscisse $x$ est conservée. La bande verticale centrale est la trace du flotteur, d'abscisse fixe. Selon que la surface libre passe au-dessus ou au-dessous de la ligne de pixels, placée juste sous le niveau de repos, un pixel montre l'eau ou l'air : l'alternance de bandes claires et sombres traduit le passage des creux et des crêtes.

Une ligne oblique est donc le lieu, dans le plan $(x, t)$, d'une même phase de l'onde (une crête ou un creux) : **ce sont les trajectoires des crêtes et des creux des ondes de surface émises par le flotteur, qui s'en éloignent de part et d'autre**, sous la forme $h = A\sin(\Omega_0t \mp kx)$ pour $x \gtrless 0$. Ces lignes sont rectilignes, donc les ondes se propagent à vitesse constante, et leur pente donne la célérité. Elles naissent au flotteur à chaque oscillation, et leur contraste diminue vers le bas, avec l'amortissement des oscillations.

### Q13

#### Solution

**Démarche.** En un point fixe, la surface oscille à la fréquence de la source, c'est-à-dire du flotteur. On suit une verticale de l'image du bas, près de la trace du flotteur, où le contraste est le meilleur. On mesure l'écart vertical entre la première et la $(n+1)$-ième bande sombre, on le divise par $n$, et on le convertit en durée : la hauteur totale de l'image correspond à 3 s, soit 750 images.

**Lecture.** Deux bandes sombres consécutives sont séparées d'environ un sixième de la hauteur totale, soit $T' \approx 0{,}5$ s :

$$\boxed{f'_{\text{exp}} \approx 2\ \text{Hz}}$$

en accord avec $f_{\text{exp}}$ (Q6).

### Q14

#### Solution

On procède de même le long d'une horizontale, c'est-à-dire à un instant donné : la distance entre deux bandes consécutives de même teinte, du même côté du flotteur, est la longueur d'onde. On prolonge au besoin les bandes, qui sont rectilignes. L'échelle des longueurs est fournie par la largeur de la trace du flotteur, égale à $D = 15$ cm, puisque la ligne de pixels passe presque par l'axe du cylindre au repos.

Cette distance vaut environ 4 à 5 fois la largeur de la trace, d'où, à 0,1 m près :

$$\boxed{\lambda_{\text{exp}} \approx 0{,}65\ \text{m}}$$

### Q15

#### Solution

$$\begin{aligned}
c_{\text{exp}} &= \lambda_{\text{exp}}\,f'_{\text{exp}} \\
&\approx 0{,}65\times2\ \text{m}\cdot\text{s}^{-1}
\end{aligned}$$

$$\boxed{c_{\text{exp}} \approx 1{,}3\ \text{m}\cdot\text{s}^{-1}}$$

Contrôle par la pente des lignes obliques : une crête franchit les quelque 0,6 m qui séparent le flotteur du bord de l'image en un sixième à un septième de la hauteur totale, soit 0,45 à 0,5 s, ce qui donne 1,2 à 1,4 m/s. On retient $c_{\text{exp}} \approx 1{,}3 \pm 0{,}2\ \text{m}\cdot\text{s}^{-1}$.

### Q16

#### Solution

$\omega(k) = \sqrt{gk\tanh(kH)}$ est croissante et concave.

- **Quand $k \to 0$** ($kH \ll 1$) : $\tanh(kH) \approx kH$, donc $\omega \approx k\sqrt{gH}$. La courbe part de l'origine avec la tangente $\omega = k\sqrt{gH}$.
- **Quand $k \to \infty$** ($kH \gg 1$) : $\tanh(kH) \to 1$, donc $\omega \approx \sqrt{gk}$. C'est une branche en racine carrée : $\omega$ croît sans borne, de plus en plus lentement, sans asymptote horizontale ni oblique, puisque $\omega/k \to 0$.
- Comme $\tanh x < x$ et $\tanh x < 1$, la courbe reste sous sa tangente à l'origine et sous la courbe $\sqrt{gk}$. Le changement de régime a lieu pour $kH \sim 1$.

```text
  ω
  ^            /  tangente à l'origine : ω = k √(gH)
  |           /               . . .   ω ≈ √(g k)  (kH >> 1)
  |          /            . .
  |         /         . .
  |        /      . .
  |       /   . .
  |      /  .            courbe ω(k)
  |     / .
  |    /.
  |   /.
  |  /.
  | /.
  |/.
  +------------------------------------------------------> k
  0    k ~ 1/H
```

### Q17

#### Solution

Le milieu est non dispersif si $\omega$ est proportionnelle à $k$, c'est-à-dire si la vitesse de phase $\omega/k$ ne dépend pas de $k$. C'est le cas dans la limite des ondes longues devant la profondeur :

$$\boxed{kH \ll 1}$$

soit $\lambda \gg 2\pi H$. Alors $\omega = k\sqrt{gH}$ et toutes les composantes se propagent à $\sqrt{gH}$. En pratique, $kH \lesssim 0{,}3$, soit $\lambda \gtrsim 20H$ (environ 4 m ici), assure un écart inférieur à 2 % sur la célérité.

### Q18

#### Solution

$c_{\text{exp}}$ a été obtenue comme $\lambda f = \omega/k$, ou en suivant une crête, donc une phase donnée, sur la chronophotographie : **c'est une vitesse de phase.** Dans la limite non dispersive ($kH \ll 1$), vitesse de phase et vitesse de groupe sont égales, et $c_{\text{exp}}$ représente aussi la vitesse de propagation de l'énergie.

### Q19

#### Solution

Pour $kH \ll 1$, $\tanh(kH) \approx kH$ et la relation (1) devient $\omega^2 = gHk^2$ :

$$\boxed{c = \sqrt{gH}}$$

Numériquement, $gH \approx 1{,}96\ \text{m}^2\cdot\text{s}^{-2}$, d'où $c \approx 1{,}4\ \text{m}\cdot\text{s}^{-1}$. L'écart avec $c_{\text{exp}} \approx 1{,}3\ \text{m}\cdot\text{s}^{-1}$ est d'environ 7 %, inférieur à l'incertitude de lecture (environ 15 %) : **les deux valeurs sont compatibles.**

Remarque : avec $\lambda_{\text{exp}} \approx 0{,}65$ m, le produit $kH = 2\pi H/\lambda_{\text{exp}}$ vaut environ 1,9 : la condition $kH \ll 1$ n'est pas remplie. À cette longueur d'onde, la relation (1) complète donnerait $\sqrt{(g/k)\tanh(kH)} \approx 1{,}0\ \text{m}\cdot\text{s}^{-1}$. L'accord avec $\sqrt{gH}$ n'est donc qu'un accord d'ordre de grandeur, et le modèle d'eau peu profonde, que l'énoncé adopte pour la suite, est une approximation grossière.

### Q20

#### Solution

L'eau comprise entre les abscisses $x$ et $x+\mathrm{d}x$, sur la largeur $L$, s'étend du fond ($y = -H$) à la surface ($y = h$). Son énergie potentielle de pesanteur est :

$$\mathrm{d}E = \rho gL\,\mathrm{d}x\int_{-H}^{h}y\,\mathrm{d}y$$

Comme $\int_{-H}^{h}y\,\mathrm{d}y - \int_{-H}^{0}y\,\mathrm{d}y = h^2/2$, l'énergie par rapport à l'état de référence (surface plane) est, pour $h$ positif ou négatif :

$$\mathrm{d}E_p = \frac12\rho gL\,h^2\,\mathrm{d}x$$

Sur une longueur d'onde, la valeur moyenne de $\sin^2$ vaut $1/2$ :

$$\begin{aligned}
E_p &= \frac12\rho gL\int_0^{\lambda}A^2\sin^2(\Omega_0t \pm kx)\,\mathrm{d}x \\
&= \frac12\rho gL\,A^2\,\frac{\lambda}{2}
\end{aligned}$$

$$\boxed{E_p = \frac14\,\rho\,g\,L\,A^2\,\lambda}$$

Elle est indépendante du temps.

### Q21

#### Solution

L'onde est progressive et, dans la limite non dispersive, l'énergie se propage à la célérité $c$. Pendant une période $T = \lambda/c$, l'énergie contenue dans une longueur d'onde traverse la section ; le flux moyen est donc :

$$\begin{aligned}
\Phi_p &= \frac{E_p}{T} \\
&= \frac14\rho gLA^2\,\frac{\lambda}{T}
\end{aligned}$$

$$\boxed{\Phi_p = \frac14\,\rho\,g\,L\,A^2\,c}$$

C'est le produit de l'énergie potentielle moyenne par unité de longueur, $\rho gLA^2/4$, par la vitesse de propagation.

### Q22

#### Solution

Volume d'une bosse, qui occupe une demi-longueur d'onde sur la largeur $L$ :

$$\begin{aligned}
V_b &= L\int_0^{\lambda/2}A\sin(kx)\,\mathrm{d}x \\
&= \frac{2AL}{k} \\
&= \frac{AL\lambda}{\pi}
\end{aligned}$$

Pendant une demi-période, le flotteur passe d'une position extrême à l'autre et se déplace de $2B$ : sa section à la flottaison, $DL$, balaie le volume $2BDL$. Ce volume est égal à celui des deux bosses formées de part et d'autre :

$$2\,\frac{AL\lambda}{\pi} = 2BDL$$

$$\boxed{A = \frac{\pi BD}{\lambda}}$$

### Q23

#### Solution

L'énergie mécanique du flotteur oscillant à l'amplitude $B$, lentement variable, est celle d'un oscillateur de raideur $K = \rho gDL$ (Q4) :

$$E = \frac12\rho gDL\,B^2$$

Le flotteur rayonne deux ondes, une de chaque côté, qui emportent chacune le flux $\Phi_p$ :

$$\frac{\mathrm{d}E}{\mathrm{d}t} = -2\Phi_p$$

Avec $\Phi_p = \frac14\rho gLA^2c$ et $A = \pi BD/\lambda$ :

$$\rho gDL\,B\dot B = -\frac12\rho gLc\,\frac{\pi^2B^2D^2}{\lambda^2}$$

$$\dot B + \frac{\pi^2cD}{2\lambda^2}\,B = 0$$

$$\boxed{\tau = \frac{2\lambda^2}{\pi^2\,c\,D}}$$

$\tau$ croît comme $\lambda^2$ et décroît quand $c$ ou $D$ augmente. Si l'on comptait aussi l'énergie cinétique de l'onde, égale en moyenne à son énergie potentielle, le flux serait doublé et $\tau$ divisé par 2.

### Q24

#### Solution

L'amplitude décroît en $e^{-t/\tau}$, donc l'énergie en $e^{-2t/\tau}$. Par définition du facteur de qualité :

$$\begin{aligned}
Q &= 2\pi\,\frac{E}{|\mathrm{d}E/\mathrm{d}t|\,T} \\
&= \frac{\pi\tau}{T}
\end{aligned}$$

ce qui équivaut à $Q = \omega\tau/2$, puisque l'oscillateur amorti canonique a une amplitude en $\exp(-\omega t/2Q)$. Les ondes sont émises à la période $T$ des oscillations, et $\lambda = cT$ en régime non dispersif :

$$Q = \frac{2\lambda^2}{\pi cDT}$$

$$\boxed{Q = \frac{2\,c\,T}{\pi\,D}}$$

### Q25

#### Solution

Avec $c = \sqrt{gH}$, soit $1{,}4\ \text{m}\cdot\text{s}^{-1}$, $T \approx 0{,}49$ s et $D = 0{,}15$ m :

$$Q \approx \frac{2\times1{,}4\times0{,}49}{\pi\times0{,}15}$$

$$\boxed{Q \approx 3}$$

On trouve 2,7 avec $c_{\text{exp}} \approx 1{,}3\ \text{m}\cdot\text{s}^{-1}$.

**Analyse.** Cette valeur est proche du $Q \approx 2{,}5$ tiré de la figure 2 : **le rayonnement d'ondes de surface explique l'essentiel de l'amortissement.** En ajoutant les pertes par traînée (Q11), $1/Q \approx 1/2{,}9 + 1/14$, soit $Q \approx 2{,}4$ au début des oscillations, en très bon accord avec l'expérience. $Q$ est proportionnel à $\lambda/D$ : le flotteur rayonne d'autant mieux que sa taille approche la longueur d'onde (ici $D/\lambda \approx 0{,}2$), d'où un oscillateur très amorti, qui s'arrête en trois pseudo-périodes. Le modèle reste sommaire (volume des bosses, seule l'énergie potentielle comptée, $kH$ qui n'est pas petit) : seul l'ordre de grandeur est significatif.

## Partie 2 — Ondes internes

### Q26

#### Solution

**Poussée d'Archimède.** Elle est opposée au poids du fluide de référence qui occuperait le volume $V = \pi D^2L/4$ du cylindre. La masse volumique est affine en $y$, et le centre du volume du cylindre homogène est $G$, d'ordonnée $Y$ :

$$\begin{aligned}
\int_V\rho_0(y)\,\mathrm{d}V &= \rho_0(0)\,V - \frac{\bar\rho}{\ell}\int_Vy\,\mathrm{d}V \\
&= V\left(\rho_0(0) - \frac{\bar\rho}{\ell}\,Y\right) \\
&= V\rho_0(Y)
\end{aligned}$$

La poussée vaut donc $\rho_0(Y)Vg\,\vec u_y$ : tout se passe comme si le fluide avait partout la masse volumique qu'il a au niveau de $G$.

**Équilibre.** Il s'écrit $\rho_cVg = \rho_0(Y_0)Vg$ :

$$\rho_0(0) - \bar\rho\,\frac{Y_0}{\ell} = \rho_c$$

$$\boxed{Y_0 = \ell\,\frac{\rho_0(0) - \rho_c}{\bar\rho}}$$

Cet équilibre existe entre deux eaux si $\rho_0(H) < \rho_c < \rho_0(0)$, plus précisément si $R < Y_0 < H - R$.

**Mouvement.** Le principe fondamental de la dynamique, projeté sur $\vec u_y$, donne avec $Y = Y_0 + u$ :

$$\begin{aligned}
\rho_cV\ddot u &= \left(\rho_0(Y_0 + u) - \rho_c\right)Vg \\
&= -\frac{\bar\rho g}{\ell}\,Vu
\end{aligned}$$

$$\ddot u + \Omega_0^2\,u = 0$$

$$\boxed{\Omega_0^2 = \frac{g\,\bar\rho}{\ell\,\rho_c}}$$

$\Omega_0^2 > 0$ parce que la masse volumique décroît avec l'altitude : la stratification est stable et l'équilibre aussi.

### Q27

#### Solution

$\bar\rho$ est la moyenne de $\rho_0$ sur la hauteur d'eau $[0, H]$. Pour une fonction affine, c'est la valeur au milieu de l'intervalle : $\bar\rho = \rho_0(H/2)$. Si $Y_0 = H/2$, l'équilibre impose $\rho_c = \rho_0(H/2)$, c'est-à-dire $\rho_c = \bar\rho$, d'où :

$$\boxed{\Omega_0^2 = \frac{g}{\ell}}$$

### Q28

#### Solution

$$T_0 = 2\pi\sqrt{\frac{\ell}{g}}$$

Avec $\ell \sim 10^7$ m et $g \approx 10\ \text{m}\cdot\text{s}^{-2}$, $\sqrt{\ell/g} \approx 10^3$ s :

$$\boxed{T_0 \approx 6\times10^3\ \text{s}}$$

soit environ 1 h 45 min. Dans l'expérience de laboratoire de la figure 5, $\ell = 12$ m donne $2\pi\sqrt{\ell/g} \approx 7$ s.

### Q29

#### Solution

Avec $k_x = 2k_y > 0$, la direction de propagation est celle du vecteur d'onde :

$$\vec u = \frac{\vec k}{\lVert\vec k\rVert}$$

$$\vec u = \frac{2\,\vec u_x + \vec u_y}{\sqrt5}$$

$\vec u$ fait avec $(Ox)$ l'angle $\theta = \arctan(1/2)$, environ 27°, vers la droite et vers le haut. À $t$ fixé, les plans d'égale phase, d'équation $k_xx + k_yy = \text{cste}$, sont perpendiculaires à $\vec u$ et espacés de $\lambda = 2\pi/k$ ; ils se déplacent selon $+\vec u$ puisque $\omega > 0$.

```text
   y
   ^
λy +         \         \         \
   |\         \         \         \                .-> u
   | \         \         \         \           .-'
   |  \         \         \         \      .-'
   |   \         \         \         \ .-'
   |    \         \         \         \
   |     \         \         \         \
   |      \         \         \         \
   |       \         \         \         \
   |        \         \         \         \
 O +---------+---------+---------+---------+---> x
   0         λx        2λx       3λx       4λx
```

Les traits sont des plans d'égale phase (par exemple des crêtes), de pente $-2$, donc perpendiculaires à $\vec u$ (flèche), qui pointe vers le haut et la droite.

- $\lambda_x$ est la distance entre deux plans consécutifs mesurée le long de $(Ox)$ : à $y$ et $t$ fixés, le champ est périodique en $x$, de période $2\pi/k_x$.
- $\lambda_y$ s'obtient de même le long de $(Oy)$.

$$\lambda_x = \frac{2\pi}{k_x}$$

$$\lambda_y = \frac{2\pi}{k_y}$$

Ici $\lambda_y = 2\lambda_x$. La longueur d'onde $\lambda$, mesurée selon $\vec u$, vérifie $\lambda = \lambda_x\cos\theta$ et $\lambda = \lambda_y\sin\theta$, soit $1/\lambda^2 = 1/\lambda_x^2 + 1/\lambda_y^2$ : $\lambda_x$ et $\lambda_y$ sont plus grandes que $\lambda$, ce ne sont pas des projections.

### Q30

#### Solution

Les quatre équations sont linéarisées : on n'a gardé que les termes du premier ordre en perturbations.

1. $\operatorname{div}(\delta\vec v) = 0$ : **incompressibilité** de l'écoulement, c'est-à-dire conservation du volume des particules de fluide.
2. **Conservation de la masse volumique de chaque particule** ($\mathrm{D}\rho/\mathrm{D}t = 0$, conséquence de la conservation de la masse et de l'incompressibilité), linéarisée. En un point fixe, $\rho$ varie parce que le mouvement vertical y amène du fluide venu d'une autre altitude, de masse volumique différente.
3. **Équation d'Euler** (fluide parfait) linéarisée, projetée sur $(Ox)$. L'accélération convective, du second ordre, est négligée, et la masse volumique est remplacée par $\bar\rho$ dans le terme d'inertie (approximation de Boussinesq, légitime car $H \ll \ell$).
4. **Équation d'Euler linéarisée, projetée sur $(Oy)$**, dont on a retranché l'équilibre hydrostatique $\mathrm{d}P_0/\mathrm{d}y = -\rho_0g$. Le terme $-g\,\delta\rho$ est la poussée d'Archimède par unité de volume sur l'excès de masse volumique : c'est la force de rappel des ondes internes.

### Q31

#### Solution

Avec $\delta\psi = A_\psi\exp[i(\omega t - k_xx - k_yy)]$, les dérivations deviennent des multiplications : $\partial/\partial t$ par $i\omega$, $\partial/\partial x$ par $-ik_x$ et $\partial/\partial y$ par $-ik_y$. On note $A_x$, $A_y$, $A_\rho$ et $A_P$ les amplitudes complexes de $\delta v_x$, $\delta v_y$, $\delta\rho$ et $\delta P$, et l'on utilise $\mathrm{d}\rho_0/\mathrm{d}y = -\bar\rho/\ell$ :

$$\begin{cases}
k_xA_x + k_yA_y = 0 \\
i\omega A_\rho - \dfrac{\bar\rho}{\ell}A_y = 0 \\
\bar\rho\,\omega A_x - k_xA_P = 0 \\
i\omega\bar\rho A_y - ik_yA_P + gA_\rho = 0
\end{cases}$$

Sous forme matricielle :

$$\begin{pmatrix}
k_x & k_y & 0 & 0 \\
0 & -\bar\rho/\ell & i\omega & 0 \\
\bar\rho\,\omega & 0 & 0 & -k_x \\
0 & i\omega\bar\rho & g & -ik_y
\end{pmatrix}
\begin{pmatrix} A_x \\ A_y \\ A_\rho \\ A_P \end{pmatrix}
= \begin{pmatrix} 0 \\ 0 \\ 0 \\ 0 \end{pmatrix}$$

### Q32

#### Solution

Le système est linéaire et homogène : une onde non nulle n'existe que si son déterminant est nul. Par substitution, la deuxième équation donne $A_\rho = \bar\rho A_y/(i\omega\ell)$. La première et la troisième donnent $A_x = -k_yA_y/k_x$, puis $A_P = -\bar\rho\,\omega k_yA_y/k_x^2$. On a $k_x \neq 0$ : sinon la troisième imposerait $A_x = 0$, la première $A_y = 0$, et l'onde serait nulle. En reportant dans la quatrième :

$$i\omega\bar\rho A_y + i\,\frac{\bar\rho\,\omega k_y^2}{k_x^2}\,A_y + \frac{g\bar\rho}{i\omega\ell}\,A_y = 0$$

On multiplie par $\omega k_x^2/(i\bar\rho A_y)$, avec $A_y \neq 0$ et $i^2 = -1$ :

$$\omega^2k_x^2 + \omega^2k_y^2 - \frac{g}{\ell}\,k_x^2 = 0$$

$$\boxed{\omega^2\left(k_x^2 + k_y^2\right) = \alpha^2k_x^2}$$

$$\boxed{\alpha = \sqrt{\frac{g}{\ell}}}$$

Le déterminant de la matrice de Q31 vaut d'ailleurs $\bar\rho\left[\omega^2(k_x^2+k_y^2) - (g/\ell)k_x^2\right]$. On reconnaît en $\alpha$ la pulsation $\Omega_0$ de Q27, pulsation de Brunt-Väisälä du milieu.

### Q33

#### Solution

Avec $k_x = k\cos\theta$ et $k_y = k\sin\theta$, où $k = \lVert\vec k\rVert$, la relation (8) devient $\omega^2 = \alpha^2\cos^2\theta$. Comme $\omega \geq 0$ :

$$\boxed{\omega = \alpha\,|\cos\theta|}$$

### Q34

#### Solution

- **La pulsation ne dépend que de la direction de $\vec k$, pas de sa norme.** Imposer $\omega$ par l'excitation fixe l'inclinaison du vecteur d'onde, $|\cos\theta| = \omega/\alpha$, soit quatre directions ($\pm\theta_0$ et $\pi\pm\theta_0$, avec $\theta_0 = \arccos(\omega/\alpha)$), mais laisse la longueur d'onde libre : celle-ci dépend de la source (taille du cylindre), pas de $\omega$.
- **Bande de fréquences** : $0 \leq \omega \leq \alpha$. Une excitation plus rapide que $\alpha$ ne rayonne aucune onde progressive ; la perturbation reste localisée près de la source.
- **Cas limites** : pour $\omega \to \alpha$, $\vec k$ est horizontal et le fluide oscille verticalement, à la pulsation $\Omega_0$ de Q27 ; pour $\omega \to 0$, $\vec k$ est vertical et le fluide oscille horizontalement.
- Le milieu est **anisotrope**, la pesanteur privilégiant la verticale, et **dispersif**, puisque $\omega/k = \alpha|\cos\theta|/k$ dépend de $k$. On en déduira (Q37) des vitesses de phase et de groupe orthogonales.

### Q35

#### Solution

Les plans de phase se déplacent selon $\vec k/k$ à la vitesse $\omega/k$ :

$$\vec V_\varphi = \frac{\omega}{k^2}\,\vec k$$

$$\boxed{\vec V_\varphi = \frac{\alpha\,|k_x|}{\left(k_x^2 + k_y^2\right)^{3/2}}\left(k_x\,\vec u_x + k_y\,\vec u_y\right)}$$

### Q36

#### Solution

Avec $\omega = \alpha|k_x|\left(k_x^2 + k_y^2\right)^{-1/2}$, les composantes de $\vec V_g$ sont les dérivées partielles de $\omega$ :

$$\begin{aligned}
\frac{\partial\omega}{\partial k_x} &= \alpha\operatorname{sgn}(k_x)\left[\frac{1}{(k_x^2+k_y^2)^{1/2}} - \frac{k_x^2}{(k_x^2+k_y^2)^{3/2}}\right] \\
&= \frac{\alpha\operatorname{sgn}(k_x)\,k_y^2}{(k_x^2+k_y^2)^{3/2}}
\end{aligned}$$

$$\frac{\partial\omega}{\partial k_y} = -\frac{\alpha\,|k_x|\,k_y}{(k_x^2+k_y^2)^{3/2}}$$

$$\boxed{\vec V_g = \frac{\alpha\operatorname{sgn}(k_x)\,k_y}{\left(k_x^2 + k_y^2\right)^{3/2}}\left(k_y\,\vec u_x - k_x\,\vec u_y\right)}$$

Pour $k_x > 0$, $\operatorname{sgn}(k_x) = 1$.

### Q37

#### Solution

**Orthogonalité.** $\vec V_\varphi$ est colinéaire à $(k_x, k_y)$ et $\vec V_g$ à $(k_y, -k_x)$. Le produit scalaire de ces deux vecteurs est nul :

$$k_xk_y - k_yk_x = 0$$

donc **les vitesses de phase et de groupe sont orthogonales.**

**Composantes selon $(Ox)$.**

$$V_{\varphi,x} = \frac{\alpha\,|k_x|\,k_x}{k^3}$$

$$V_{g,x} = \frac{\alpha\operatorname{sgn}(k_x)\,k_y^2}{k^3}$$

Toutes deux ont le signe de $k_x$ (pour $k_y \neq 0$) : **elles sont de même signe.** En revanche, $V_{\varphi,y}$ a le signe de $k_y$ et $V_{g,y} = -\alpha|k_x|k_y/k^3$ le signe opposé : la phase monte quand l'énergie descend, et inversement.

**Vitesse du fluide.** La première équation de (7) donne, en notation complexe, $k_xA_x + k_yA_y = 0$, soit $\vec k\cdot\delta\vec v = 0$ à chaque instant : **$\delta\vec v$ est orthogonale à $\vec k$**, l'onde est transversale. Dans le plan, $\delta\vec v$ est donc colinéaire à $\vec V_g$ : les particules oscillent le long des plans de phase.

### Q38

#### Solution

Pour $k_x = 2k_y > 0$ : $\vec k$ et $\vec V_\varphi$ sont dirigés selon $(2, 1)$, $\vec V_g$ selon $(1, -2)$, vers la droite et vers le bas ; le rapport $\lVert\vec V_g\rVert/\lVert\vec V_\varphi\rVert$ vaut $|k_y|/|k_x|$, soit 1/2. $\delta\vec v$ oscille le long de la droite $(\Delta)$ de direction $(1, -2)$ passant par le point considéré.

```text
          (Δ)                                    .-> Vφ (et k)
             \                               .-'
              \                          .-'
               \                     .-'
                \                .-'
                 \           .-'
                  \      .-'
                   \ .-'
                    O
                     \
                      \
                       \
                        \
                         \
                          \
                           \
                            v Vg
```

- $\vec V_\varphi$ (et $\vec k$) : vers la droite et vers le haut, direction $(2, 1)$, à $27^\circ$ de l'horizontale.
- $\vec V_g$ : vers la droite et vers le bas, direction $(1, -2)$, deux fois plus courte que $\vec V_\varphi$.
- $(\Delta)$ : support de $\delta\vec v$, qui va et vient le long de cette droite, perpendiculaire à $\vec k$.

### Q39

#### Solution

**Description.** Le champ est concentré dans quatre faisceaux rectilignes issus du cylindre, qui forment une croix (croix de Saint-André) symétrique par rapport à la verticale et à l'horizontale passant par le cylindre. Ils sont inclinés d'environ 25 à 30° sur l'horizontale. Dans chaque faisceau alternent des bandes rouges et bleues (gradient positif et négatif), allongées parallèlement au faisceau. Hors des faisceaux, le champ est quasi nul (jaune-vert), et l'intensité décroît en s'éloignant du cylindre.

**Interprétation.** L'énergie se propage selon $\vec V_g$, donc le long des faisceaux ; les bandes de couleur sont des lignes d'égale phase, parallèles à $\vec V_g$ et orthogonales à $\vec k$, conformément à Q37. Les quatre branches correspondent aux quatre orientations de $\vec k$ ($\pm\theta_0$ et $\pi\pm\theta_0$) compatibles avec la pulsation imposée (Q34).

**Une onde plane unique ne suffit pas.** Une onde plane remplit tout l'espace avec une amplitude uniforme et des plans de phase parallèles illimités. Ici, le champ est localisé dans des faisceaux de largeur finie, et quatre directions de $\vec k$ coexistent. Le champ est une superposition d'ondes planes de même pulsation : quatre familles de directions et, dans chacune, une distribution de normes $k$, que la relation de dispersion laisse libre, ce qui forme des faisceaux de largeur finie.

### Q40

#### Solution

Le faisceau suit $\vec V_g$, orthogonale à $\vec k$. Si le faisceau fait l'angle $\beta$ avec l'horizontale, $\vec k$ fait l'angle $\theta = \pi/2 - \beta$ avec $(Ox)$, et :

$$\begin{aligned}
\omega &= \alpha\cos\theta \\
&= \alpha\sin\beta
\end{aligned}$$

Sur la figure 5, en supposant les mêmes échelles sur les deux axes, les branches joignent à peu près le centre aux coins du cadre : $\beta \approx 27^\circ$ (entre 25 et 30°), soit $\sin\beta \approx 0{,}45$. Avec $\ell = 12$ m, $\alpha = \sqrt{g/\ell}$ vaut environ $0{,}90\ \text{rad}\cdot\text{s}^{-1}$ :

$$\boxed{\omega \approx 0{,}4\ \text{rad}\cdot\text{s}^{-1}}$$

La période d'excitation est d'environ 15 s, et $\omega/\alpha \approx 0{,}45$.

### Q41

#### Solution

La paroi verticale impose $\delta v_x = 0$ en chacun de ses points et à chaque instant. L'onde réfléchie a donc la même pulsation $\omega$ et la même composante $k_y$, parallèle à la paroi, que l'onde incidente. La relation de dispersion, qu'elle vérifie, impose alors $k_x'^2 = k_x^2$, donc $k_x' = -k_x$ pour une onde distincte de l'onde incidente :

$$\vec k' = -k_x\,\vec u_x + k_y\,\vec u_y$$

La formule de Q36 donne les vitesses de groupe :

| Onde | $\vec k$ | $\vec V_g$ |
|---|---|---|
| incidente ($k_x = 2k_y > 0$) | direction $(2, 1)$ | direction $(1, -2)$ : vers la paroi et vers le bas |
| réfléchie | direction $(-2, 1)$ | direction $(-1, -2)$ : s'éloigne de la paroi, toujours vers le bas |

```text
   y
   ^      océan              obstacle
   |   \              |##############
   |    \             |##############
   |     \            |##############   rayon incident :
   |      \           |##############   k selon (2, 1), Vg selon (1, -2)
   |       \          |##############
   |        \         |##############
   |         \        |##############
   |          \       |##############
   |           \      |##############
   |            \     |##############
   |             \    |##############
   |              \   |##############
   |               \  |##############
   |                \ |##############
   |                 \|##############
   |                 /|##############
   |                / |##############   rayon réfléchi :
   |               /  |##############   k' selon (-2, 1), Vg' selon (-1, -2)
   |              /   |##############
   |             /    |##############
   |            v     |##############
   +------------------+--------------> x
```

Le rayon réfléchi est le symétrique du rayon incident par rapport à la paroi ; il garde son inclinaison de 63° sur l'horizontale. La longueur d'onde est conservée ($\lVert\vec k'\rVert = \lVert\vec k\rVert$), ainsi que la largeur du faisceau : l'énergie incidente est entièrement renvoyée vers le large, sans concentration.

### Q42

#### Solution

**Lois de la réflexion.** Comme en Q41, l'onde réfléchie a la même pulsation $\omega$, donc, d'après Q33, un vecteur d'onde de même inclinaison sur l'horizontale : **le rayon réfléchi garde son inclinaison sur l'horizontale**, ici 63°, quelle que soit la pente de la paroi. Elle a aussi la même composante de $\vec k$ le long de la paroi, pour que la condition aux limites soit satisfaite en tout point de celle-ci.

**Situation critique.** La paroi $y - 2x = \text{cste}$ a pour direction $(1, 2)$ : elle est inclinée de $\arctan2 \approx 63^\circ$ sur l'horizontale, exactement comme les rayons incidents, de direction $(1, -2)$. À cette pulsation, les rayons possibles ont les quatre directions $(\pm1, \pm2)$. La direction $(1, -2)$ est celle de l'onde incidente ; le retour selon $(-1, 2)$ exigerait d'inverser la composante de $\vec k$ le long de la paroi. Restent les directions $(1, 2)$ et $(-1, -2)$, **parallèles à la paroi**. Pour ces rayons, $\vec k'$ est normal à la paroi : aucune onde de longueur d'onde finie ne conserve la composante tangentielle de $\vec k$. La solution est la limite d'une paroi presque critique, pour laquelle $\lVert\vec k'\rVert \to \infty$ : la longueur d'onde réfléchie tend vers zéro, et la vitesse de groupe $\lVert\vec V_g'\rVert = \alpha|k_y'|/k'^2$ aussi.

```text
  y
  ^ rayons incidents                  /##########
  |  \     \                         /###########
  |   \     \                       /############   rayons réfléchis :
  |    \     \                     /#############   le long de la paroi,
  |     \     \                   /##############   confondus avec elle
  |      \     \                 /###############   (faisceau réfléchi
  |       \     \               /################   de largeur nulle)
  |        \     \             /#################
  |         \     \           /##################
  |          \     \         /###################
  |           \     \       /####################
  |            \     \     /#####################
  |             \     \   /######################
  |              \     \ /#######################
  |               \     / I2 ####################
  |                \   /#########################
  |                 \ /##########################
  |                  / I1 #######################
  |                 /############################
  +----------------/-----------------------------> x
```

Deux rayons incidents parallèles frappent la paroi en $I_1$ et $I_2$ ; après réflexion, ils longent tous deux la paroi.

**Analyse énergétique.** La distance entre les deux rayons réfléchis est nulle. Le flux d'énergie transporté entre les deux rayons incidents distants de $d$, $e\,\lVert\vec V_g\rVert\,d$ par unité de longueur selon $z$ (où $e$ est la densité d'énergie), se conserve à la réflexion. Il devrait passer dans une section de largeur nulle, avec une vitesse de groupe qui tend vers zéro : **la densité d'énergie diverge au voisinage de la paroi.** L'énergie incidente n'est plus renvoyée vers le large ; elle s'accumule le long de la pente : c'est la réflexion critique. En pratique, la viscosité, les effets non linéaires et le déferlement dissipent cette énergie et mélangent le fluide près de la paroi, ce qui fait de ces pentes des lieux de mélange intense de l'océan. Le sens de propagation le long de la paroi est vers le haut de la pente pour une paroi un peu moins raide que les rayons, vers le bas pour une paroi un peu plus raide ; dans le cas exactement critique, le modèle linéaire non dissipatif devient singulier.

## Bilan

| Question | Résultat |
|---|---|
| Q1 | $\rho_c = \rho/2$, soit $5{,}0\times10^2\ \text{kg}\cdot\text{m}^{-3}$ |
| Q2 à Q5 | $\omega_0^2 = 8g/(\pi D)$, $f_0 \approx 2{,}1$ Hz |
| Q6 et Q7 | $f_{\text{exp}} \approx 2{,}0$ Hz, $u_0 \approx -1$ cm, $Q \approx 2{,}5$ |
| Q8 à Q11 | $R_e \sim 10^4$, traînée quadratique, $K_{TR} = 4C_xu_m/(\pi D)$, environ 0,08 : traînée marginale |
| Q12 à Q15 | $f'_{\text{exp}} \approx 2$ Hz, $\lambda_{\text{exp}} \approx 0{,}65$ m, $c_{\text{exp}} \approx 1{,}3\ \text{m}\cdot\text{s}^{-1}$ (vitesse de phase) |
| Q16 à Q19 | non dispersif si $kH \ll 1$, $c = \sqrt{gH}$, soit 1,4 m/s |
| Q20 à Q22 | $E_p = \rho gLA^2\lambda/4$, $\Phi_p = \rho gLA^2c/4$, $A = \pi BD/\lambda$ |
| Q23 à Q25 | $\tau = 2\lambda^2/(\pi^2cD)$, $Q = 2cT/(\pi D)$, environ 3 : amortissement par rayonnement |
| Q26 à Q28 | $\Omega_0^2 = g\bar\rho/(\ell\rho_c)$, puis $g/\ell$ ; $T_0 \approx 6\times10^3$ s |
| Q29 à Q34 | $\omega^2(k_x^2+k_y^2) = (g/\ell)k_x^2$, $\omega = \alpha\vert \cos\theta\vert $ |
| Q35 à Q38 | $\vec V_\varphi \perp \vec V_g$, composantes horizontales de même signe, $\delta\vec v \perp \vec k$ |
| Q39 et Q40 | croix de Saint-André, superposition d'ondes planes, $\omega \approx 0{,}4\ \text{rad}\cdot\text{s}^{-1}$ |
| Q41 et Q42 | réflexion à inclinaison conservée ; pente critique : rayons réfléchis le long de la paroi, énergie concentrée |

Les deux parties reposent sur la même idée : une force de rappel liée à la pesanteur (poussée d'Archimède sur le flotteur, sur le cylindre immergé ou sur une particule de fluide) produit des oscillations et des ondes. Les lectures graphiques (figures 2, 3 et 5) sont approchées ; l'accord entre le facteur de qualité mesuré et celui du modèle de rayonnement reste un accord d'ordre de grandeur.
