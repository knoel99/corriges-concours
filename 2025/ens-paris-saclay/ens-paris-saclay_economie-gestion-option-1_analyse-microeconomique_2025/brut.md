# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5c2da2f34852fc77867b60bd60024451f936211e#diff-54948759fc8434fe1ee17adfec3e8f24d785cfb4d2ccfed4aebfd8b0b15403b4) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ff2d7fbac5532f20e5af4d2608ef4d8c31be4ba4#diff-54948759fc8434fe1ee17adfec3e8f24d785cfb4d2ccfed4aebfd8b0b15403b4) |

## Présentation du sujet

Épreuve d'analyse microéconomique du concours ENS Paris-Saclay, filière économie-gestion option 1 (ENSAI civil, INSEE attaché statisticien), session 2025 (lundi 14 avril 2025, 8 h 30 – 12 h 30, durée 4 h, calculatrices non autorisées). Le sujet comporte deux parties indépendantes :

- **Exercice (3 questions)** : équilibre général d'une petite économie à deux consommateurs, deux firmes, deux biens de consommation et un seul facteur de production (numéraire de prix $w = 1$). Technologies linéaires lues dans l'énoncé $y_1 = \frac{2}{5}x_1$ et $y_2 = \frac{1}{4}x_2$ ; dotations en facteur (40 et 80 unités) ; répartition des titres de propriété (60 % de la firme 1 et 30 % de la firme 2 pour le consommateur 1, le reste pour le consommateur 2) ; utilités $u_1(y_{11}, y_{21}) = 2\ln y_{11} + \ln y_{21}$ et $u_2(y_{12}, y_{22}) = \ln y_{12} + 2\ln y_{22}$.
- **Problème (33 questions en trois parties)** : choix intertemporel sur deux périodes (consommations $(c_1,c_2)$, épargne $s$, taux d'intérêt nominal $i$, inflation anticipée $\pi < i$, prix $p_1 = 1$ et $p_2 = 1+\pi$).
  Partie 1 : taux unique, utilité générale puis $u(c_1,c_2) = \sqrt{c_1} + \delta\sqrt{c_2}$ (demandes marshalliennes, effets de $i$, $\pi$, $\delta$ et $y_2$).
  Partie 2 : taux prêteur $i_p$ et emprunteur $i_e$ distincts ($i_e > i_p$), contrainte budgétaire coudée, trois régimes.
  Partie 3 : équilibre du marché du crédit entre deux types d'agents d'utilité $\ln c_1 + \delta_i \ln c_2$.

Notions mobilisées : condition de profit nul et équilibre général (exercice) ; contrainte budgétaire intertemporelle en valeur actualisée, TMS et taux d'intérêt réel, préférence pour le présent, effets de substitution et de revenu, demandes marshalliennes, contrainte budgétaire coudée, équilibre du marché du crédit (problème).

## Exercice — Équilibre général d'une économie à deux biens et un facteur

### Q1
#### Solution
En concurrence parfaite, les firmes prennent les prix comme donnés. Les technologies à rendements constants sont $y_1 = \frac{2}{5}x_1$ et $y_2 = \frac{1}{4}x_2$. Avec $w=1$, chaque firme choisit $x_j \geq 0$ pour maximiser son profit.

$$
\begin{aligned}
\pi_1(x_1) &= \left(\frac{2p_1}{5}-1\right)x_1,\\
\pi_2(x_2) &= \left(\frac{p_2}{4}-1\right)x_2.
\end{aligned}
$$

Un coefficient positif rend le profit non majoré. Un coefficient négatif impose une production nulle. Or les utilités logarithmiques exigent une consommation positive de chaque bien. Les deux coefficients doivent donc s'annuler à l'équilibre, ce qui donne des profits nuls et les prix suivants.

$$\boxed{p_1 = \frac{5}{2}w = \frac{5}{2}}$$

$$\boxed{p_2 = 4w = 4}$$

### Q2
#### Solution
Les profits étant nuls (rendements constants), les dividendes sont nuls quelle que soit la répartition des titres : le revenu de chaque consommateur est son seul revenu de facteur, soit $m_1 = 40$ et $m_2 = 80$ (en unités de numéraire, $w = 1$).

Pour le consommateur $j$, l'utilité est $a\ln y_{1j} + b\ln y_{2j}$ et le budget s'écrit $p_1y_{1j}+p_2y_{2j}=m_j$. L'égalité des utilités marginales par unité monétaire dépensée donne $a/(p_1y_{1j})=b/(p_2y_{2j})$. En utilisant le budget, on obtient les demandes optimales suivantes.

$$
\begin{aligned}
y_{1j} &= \frac{a}{a+b}\frac{m_j}{p_1},\\
y_{2j} &= \frac{b}{a+b}\frac{m_j}{p_2}.
\end{aligned}
$$

Pour le premier consommateur, $u_1 = 2\ln y_{11} + \ln y_{21}$.

$$\boxed{y_{11} = \frac{2}{3}\cdot\frac{40}{5/2} = \frac{32}{3}}$$

$$\boxed{y_{21} = \frac{1}{3}\cdot\frac{40}{4} = \frac{10}{3}}$$

Avec $u_2 = \ln y_{12} + 2\ln y_{22}$ :

$$\boxed{y_{12} = \frac{1}{3}\cdot\frac{80}{5/2} = \frac{32}{3}}$$

$$\boxed{y_{22} = \frac{2}{3}\cdot\frac{80}{4} = \frac{40}{3}}$$

### Q3
#### Solution
Les quantités offertes sont égales aux quantités demandées (à rendements constants, l'offre s'ajuste à la demande) :

$$\boxed{y_1 = y_{11} + y_{12} = \frac{64}{3}}$$

$$\boxed{y_2 = y_{21} + y_{22} = \frac{50}{3}}$$

Les demandes en facteur se déduisent des technologies par $x_1 = \frac{5}{2}y_1$ et $x_2 = 4y_2$.

$$\boxed{x_1 = \frac{5}{2}\cdot\frac{64}{3} = \frac{160}{3} \approx 53{,}33}$$

$$\boxed{x_2 = 4\cdot\frac{50}{3} = \frac{200}{3} \approx 66{,}67}$$

Vérification : $x_1 + x_2 = \frac{360}{3} = 120 = 40 + 80$ : le marché du facteur est exactement soldé.

## Problème — Partie 1 : choix intertemporel à taux unique (1.1 – 1.6)

### Q1.1
#### Solution
On suppose les revenus et le prix $1+\pi$ strictement positifs. On part des deux contraintes de période.

$$c_1 + s = y_1$$

$$(1+\pi)c_2 = y_2 + (1+i)s$$

En éliminant $s = y_1 - c_1$ :

$$(1+\pi)c_2 = y_2 + (1+i)(y_1 - c_1)$$

$$(1+i)c_1 + (1+\pi)c_2 = (1+i)y_1 + y_2$$

et, en divisant par $(1+i)$ (on prend la période 1 comme référence) :

$$\boxed{c_1 + \frac{1+\pi}{1+i}\,c_2 = y_1 + \frac{y_2}{1+i} = \Omega}$$

### Q1.1.1
#### Solution
La contrainte budgétaire intertemporelle exprime que la valeur actualisée (en unités de bien de période 1, numéraire puisque $p_1 = 1$) de la consommation sur les deux périodes égale la valeur actualisée des revenus. $\Omega = y_1 + \frac{y_2}{1+i}$ est la richesse intertemporelle (somme des revenus actualisés).

Dans le plan $(c_1, c_2)$, c'est une droite de pente $-\frac{1+i}{1+\pi} = -(1+r)$, passant par $(\Omega, 0)$ et $\left(0,\, \Omega\frac{1+i}{1+\pi}\right)$. Le **taux d'intérêt réel** est $r=\frac{i-\pi}{1+\pi}>0$ et le facteur de rendement réel vaut $1+r$.

### Q1.1.2
#### Solution
Le programme du consommateur s'écrit :

$$
\begin{aligned}
&\max_{c_1,c_2\geq 0}\ u(c_1,c_2)\\
&\text{sous la contrainte } c_1+qc_2=\Omega,\\
&\text{avec } q=\frac{1+\pi}{1+i}.
\end{aligned}
$$

### Q1.2
#### Solution
Avec le multiplicateur $\gamma\geq 0$, le lagrangien s'écrit $\mathcal{L} = u(c_1,c_2) + \gamma\,(\Omega - c_1 - q c_2)$. À l'optimum intérieur, les conditions du premier ordre sont les suivantes.

$$u_1'(c_1,c_2) = \gamma$$

$$u_2'(c_1,c_2) = \gamma q$$

$$c_1 + q c_2 = \Omega$$

En éliminant $\gamma>0$ (Q1.2.1), on obtient $\frac{u_1'}{u_2'} = \frac{1}{q}$. La concavité de $u$ sur le segment budgétaire rend ces conditions suffisantes. La stricte concavité garantirait l'unicité, mais l'énoncé ne suppose que la concavité.

### Q1.2.1
#### Solution
C'est l'axiome de **non-satiété locale**, satisfait en particulier si les préférences sont strictement croissantes. Si $\gamma = 0$, les deux utilités marginales seraient nulles. Par concavité, le plan tangent à $u$ en ce point serait horizontal et majorerait $u$ partout. Aucun panier voisin ne pourrait donc procurer plus d'utilité, en contradiction avec la non-satiété. Ainsi $\gamma>0$.

### Q1.2.2
#### Solution
Oui. En statique, le multiplicateur mesure l'utilité marginale du revenu. Ici, il mesure l'utilité marginale de la **richesse intertemporelle** $\Omega$, exprimée en unités de bien de première période.

Pour le vérifier, notons $V(\Omega)$ l'utilité maximale à $q$ fixé et $M=(c_1^*,c_2^*)$ un optimum intérieur. Pour une variation $h$ de richesse assez petite, on peut affecter tout $h$ à la consommation présente.

Par ailleurs, le plan tangent en $M$, de gradient $(\gamma,\gamma q)$, majore l'utilité de tout panier de budget $\Omega+h$. Ainsi

$$
u(c_1^*+h,c_2^*)-u(M)
\leq V(\Omega+h)-V(\Omega)
\leq \gamma h.
$$

Le premier membre vaut $\gamma h+o(h)$, d'où $\boxed{V'(\Omega)=\gamma}$.

### Q1.2.3
#### Solution
L'équilibre est caractérisé par l'égalité entre deux ratios :

$$\boxed{\frac{u_1'(c_1^*, c_2^*)}{u_2'(c_1^*, c_2^*)} = \frac{1+i}{1+\pi}}$$

Le rapport de droite vaut $1/q=1+r$.

Le taux marginal de substitution (TMS) mesure, à la marge, la quantité de $c_2$ nécessaire pour compenser la perte d'une unité de $c_1$ à utilité constante. À l'optimum intérieur, il égale le taux d'échange du marché. Une unité de $c_1$ épargnée rapporte $(1+i)$ unités monétaires, qui achètent $\frac{1+i}{1+\pi}$ unités de $c_2$ en période 2.

### Q1.2.4
#### Solution
La préférence pour le présent se manifeste par $u_1'(c,c) > u_2'(c,c)$ pour tout $c>0$. Sur la diagonale $c_1 = c_2$, le TMS est strictement supérieur à 1 (la courbe d'indifférence y est plus pentue que la droite de pente $-1$). Le consommateur valorise davantage une unité de consommation présente qu'une unité de consommation future.

### Q1.3
#### Solution
Dans le plan $(c_1,c_2)$, on repère les éléments suivants.

- la **droite budgétaire**, passant par $A = (\Omega, 0)$ et $B = \left(0,\, \Omega\frac{1+i}{1+\pi}\right)$, de pente $-\frac{1+i}{1+\pi}$ ;
- le **point de dotation** $E = \left(y_1, \frac{y_2}{1+\pi}\right)$, qui appartient à la droite (car $y_1 + q\frac{y_2}{1+\pi} = \Omega$) ;
- l'**équilibre** $M = (c_1^*, c_2^*)$, point de tangence entre la droite budgétaire et la plus haute courbe d'indifférence atteignable ; ses coordonnées sont données implicitement par le système de Q1.2.

Le schéma illustre le cas d'un prêteur. La courbe d'indifférence en pointillés touche le segment $BA$ en $M$, à gauche de $E$. Les échelles des deux axes sont différentes.

```text
   c2↑
  B ●        ·
    │  ╲      ·
    │     ╲    ·
    │        ╲  ·
    │           ╲·
    │              ╲·
    │                 ● M
    │                    ╲·
    │                       ╲ · ·
    │                          ● E  · · · · ·  u = u(M)
    │                             ╲
    │                                ╲
  0 └───────────────────────────────────●─→ c1
                                        A
```

### Q1.3.1
#### Solution
$M$ appartient à la plus haute courbe d'indifférence atteignable. Sa pente $-u_1'/u_2'$ y est égale à celle de la droite budgétaire, soit $-(1+i)/(1+\pi)$. Le TMS est donc la **valeur absolue** de cette pente, $1+r$ (Q1.2.3). Si $u$ est strictement concave, tout autre point du budget donne une utilité plus faible.

### Q1.3.2
#### Solution
L'épargne vaut $s = y_1 - c_1$. À gauche de $E$, le consommateur est **prêteur**. À droite, il est **emprunteur**. En $E$, il ne prête ni n'emprunte.

Pour déterminer le côté choisi, posons $R=(1+i)/(1+\pi)$. Sur le segment budgétaire, une hausse marginale de $c_1$ coûte $R$ unités de $c_2$ par unité de $c_1$. La dérivée de l'utilité le long du segment en $E$ vaut

$$u_1'(E)-R u_2'(E)=u_2'(E)\bigl(\mathrm{TMS}(E)-R\bigr).$$

Par concavité, avec $u_2'(E)>0$, on en déduit les trois cas.

- Si $\mathrm{TMS}(E)<R$, la courbe d'indifférence est moins pentue que le budget en $E$. L'optimum vérifie $c_1^*<y_1$ et $s>0$.
- Si $\mathrm{TMS}(E)>R$, elle est plus pentue. L'optimum vérifie $c_1^*>y_1$ et $s<0$.
- Si $\mathrm{TMS}(E)=R$, $E$ est optimal ($s=0$). La stricte concavité exclurait tout autre optimum.

### Q1.4
#### Solution
Une hausse de $i$ fait pivoter la droite budgétaire autour du point de dotation $E$ (inchangé : $s = 0$ satisfait les deux contraintes de période quel que soit $i$).

La pente $-\frac{1+i}{1+\pi}$ s'accentue (droite plus raide), l'abscisse à l'origine $\Omega = y_1 + \frac{y_2}{1+i}$ diminue, et l'ordonnée à l'origine $\Omega\frac{1+i}{1+\pi} = \frac{(1+i)y_1 + y_2}{1+\pi}$ augmente.

La rotation resserre les possibilités à droite de $E$ et les élargit à gauche. Notons $V$ l'utilité maximale en fonction de $i$. Supposons le choix optimal intérieur et différentiable par rapport à ce taux. En dérivant le budget et en utilisant Q1.2, on trouve

$$
\begin{aligned}
\frac{dV}{di}
&=\gamma\left(\frac{d\Omega}{di}-c_2^*\frac{dq}{di}\right)\\
&=\gamma\frac{(1+\pi)c_2^*-y_2}{(1+i)^2}\\
&=\frac{\gamma s}{1+i}.
\end{aligned}
$$

Dans les deux cas, l'effet de substitution favorise $c_2$ au détriment de $c_1$. Pour signer les effets de revenu sur les quantités, supposons que les deux consommations soient **normales**, ce que la seule concavité ne garantit pas.

- **Emprunteur** ($s<0$). Son bien-être diminue localement. L'effet de revenu réduit les deux consommations. Il renforce la substitution sur $c_1$, qui diminue. L'épargne augmente, donc l'emprunt diminue. L'effet sur $c_2$ est ambigu.
- **Prêteur** ($s>0$). Son bien-être augmente. L'effet de revenu accroît les deux consommations. Il renforce la substitution sur $c_2$, qui augmente. L'effet sur $c_1$, donc sur $s$, est ambigu.

Une hausse assez forte peut transformer un emprunteur en prêteur si $R$ dépasse le TMS en $E$. Dans ce cas, la perte initiale de bien-être ne permet pas de conclure sur la variation totale.

À l'inverse, un prêteur reste prêteur. Son panier initial passe strictement à l'intérieur du nouveau budget : par non-satiété, le nouveau choix lui est strictement préféré. Or les paniers du nouveau budget situés en $E$ ou à sa droite étaient déjà accessibles avant la hausse, sans être préférés au panier initial. Le nouvel optimum reste donc à gauche de $E$.

### Q1.5
#### Solution
Une hausse de l'inflation de $\pi$ à $\pi'<i$ augmente le prix relatif $q$ de la consommation future et laisse $\Omega$ inchangée. La droite pivote autour de $A=(\Omega,0)$ et s'aplatit. Le taux réel $r = \frac{1+i}{1+\pi} - 1$ diminue.

La nouvelle droite $B'A$ (en pointillés) est au-dessous de $BA$ pour tout $c_1<\Omega$. Son ordonnée à l'origine devient $\Omega(1+i)/(1+\pi')$.

Le point de dotation descend de $E$ à $E'=(y_1,y_2/(1+\pi'))$ sur la verticale $c_1=y_1$.

```text
   c2↑
  B ●
    │   ╲
    │       ╲
    │           ╲
    │               ╲
 B′ ● · ·               ╲
    │     · · · ·           ● E
    │             · · · ·       ╲
    │                     · ● E′    ╲
    │                             · · · ╲
  0 └───────────────────────────────────────●─→ c1
                                            A
```

L'ensemble budgétaire se rétrécit. Le bien-être diminue si tous les optima initiaux sont intérieurs, car aucun de ces paniers ne reste accessible.

L'effet de substitution favorise $c_1$ au détriment de $c_2$. Si les deux consommations sont normales, la perte de pouvoir d'achat les réduit toutes deux. Alors **$c_2$ diminue, tandis que les variations de $c_1$ et de $s$ sont ambiguës**. Sans hypothèse de normalité de $c_2$, sa baisse n'est pas garantie.

Dans le cas de Q1.6.7, $c_1$ augmente, $c_2$ et $s$ diminuent.

### Q1.6
#### Solution
Programme : $\max\ \sqrt{c_1} + \delta\sqrt{c_2}$ sous la contrainte $c_1 + q c_2 = \Omega$. L'utilité est strictement concave et chaque utilité marginale tend vers l'infini quand la consommation correspondante tend vers zéro. L'optimum est donc unique et intérieur. Les conditions du premier ordre donnent

$$\frac{1}{2\sqrt{c_1}} = \gamma$$

$$\frac{\delta}{2\sqrt{c_2}} = \gamma q$$

d'où $\frac{\sqrt{c_2}}{\delta\sqrt{c_1}} = \frac{1}{q}$, soit $c_2 = \frac{\delta^2}{q^2}c_1$. En reportant dans la contrainte : $c_1\left(1 + \frac{\delta^2}{q}\right) = \Omega$.

### Q1.6.1
#### Solution
$\delta \in \,]0,1[$ est le **facteur d'actualisation** : il mesure la patience de l'individu. La préférence pour le présent correspond à $\delta < 1$ ; le taux de préférence pour le présent $\rho$ est défini par $\delta = \frac{1}{1+\rho}$.

### Q1.6.2
#### Solution
En résolvant le système de Q1.6 :

$$\boxed{c_1(\Omega, \pi, i, \delta) = \frac{\Omega q}{q + \delta^2} = \frac{\Omega(1+\pi)}{(1+\pi) + \delta^2(1+i)}}$$

$$\boxed{c_2(\Omega, \pi, i, \delta) = \frac{\Omega \delta^2}{q(q+\delta^2)} = \frac{\Omega\,\delta^2(1+i)^2}{(1+\pi)\left[(1+\pi)+\delta^2(1+i)\right]}}$$

L'épargne s'en déduit par $s = y_1 - c_1$. La notation de l'énoncé suppose $y_1$ donné. À richesse actualisée identique, deux répartitions différentes des revenus entre les périodes donnent les mêmes consommations, mais des épargnes différentes.

$$
\boxed{\begin{aligned}
s &= y_1 - \frac{\Omega(1+\pi)}{(1+\pi)+\delta^2(1+i)}\\
  &= \frac{\delta^2 y_1(1+i)^2 - (1+\pi)y_2}{(1+i)\left[(1+\pi)+\delta^2(1+i)\right]}.
\end{aligned}}
$$

### Q1.6.3
#### Solution
D'après l'expression de $s$ : $s > 0 \iff \delta^2 y_1(1+i)^2 > (1+\pi)y_2 \iff \delta > \delta^*$, avec :

$$\boxed{\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}}$$

- Si $\delta > \delta^*$, le consommateur **prête** ($s > 0$).
- Si $\delta < \delta^*$, il **emprunte** ($s < 0$).
- Si $\delta = \delta^*$, alors $s = 0$ et $c_1 = y_1$.

Si $\delta^*\geq 1$, toutes les valeurs admissibles de $\delta$ conduisent donc à l'emprunt.

### Q1.6.4
#### Solution
Posons $q = \frac{1+\pi}{1+i}$ (qui décroît quand $i$ croît) et écrivons $\Omega = y_1 + \frac{y_2 q}{1+\pi}$. Alors $c_1(q) = \frac{q y_1 + \frac{y_2}{1+\pi}q^2}{q+\delta^2}$, d'où :

$$\frac{dc_1}{dq} = \frac{y_1\delta^2 + \frac{y_2}{1+\pi}(q^2 + 2q\delta^2)}{(q+\delta^2)^2} > 0$$

Comme $\frac{dq}{di} < 0$, $c_1$ **diminue** quand $i$ augmente. Pour la seconde période, on peut écrire

$$c_2 = \frac{\delta^2}{q+\delta^2}\left(\frac{y_1}{q}+\frac{y_2}{1+\pi}\right).$$

Les deux facteurs sont positifs et strictement décroissants en $q$. Donc $c_2$ **augmente** quand $i$ augmente. Enfin $s = y_1 - c_1$ augmente.

$$\boxed{i \uparrow \ \Longrightarrow\ c_1 \downarrow,\quad c_2 \uparrow,\quad s \uparrow}$$

### Q1.6.5
#### Solution
$\frac{dc_1}{d\delta} = -\frac{2\delta\left(q y_1 + \frac{y_2}{1+\pi}q^2\right)}{(q+\delta^2)^2} < 0$ et le budget donne $\frac{dc_2}{d\delta} = -\frac{1}{q}\frac{dc_1}{d\delta}>0$.

Quand $\delta$ diminue (préférence pour le présent plus forte), $c_1$ augmente, $c_2$ diminue, et $s = y_1 - c_1$ diminue.

$$\boxed{\delta \downarrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

### Q1.6.6
#### Solution
$\frac{d\Omega}{dy_2} = \frac{1}{1+i} > 0$, et $c_1$, $c_2$ sont croissantes en $\Omega$ (biens normaux) :

$$\frac{dc_1}{dy_2} = \frac{q}{(q+\delta^2)(1+i)} > 0$$

$$\frac{dc_2}{dy_2} = \frac{\delta^2}{q(q+\delta^2)(1+i)} > 0$$

Donc $c_1$ et $c_2$ augmentent, et $s = y_1 - c_1$ diminue. Le consommateur réduit son prêt ou accroît son emprunt. Il peut aussi passer de prêteur à emprunteur.

$$\boxed{y_2 \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \uparrow,\quad s \downarrow}$$

### Q1.6.7
#### Solution
$\pi$ agit seulement par $q$ ($\Omega$ ne dépend pas de $\pi$) : $\frac{dc_1}{dq} = \frac{\Omega\delta^2}{(q+\delta^2)^2} > 0$ et $\frac{dc_2}{dq} = -\frac{\Omega\delta^2(2q+\delta^2)}{q^2(q+\delta^2)^2} < 0$.

$$\boxed{\pi \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

Cohérent avec Q1.5 : le taux réel baisse et la consommation de seconde période est relativement plus chère.

## Problème — Partie 2 : taux prêteur et emprunteur distincts (2.1 – 2.4)

### Q2.1
#### Solution
Oui, ce différentiel est réaliste. Il traduit la **marge d'intermédiation** des établissements de crédit (coûts de collecte de l'épargne, de gestion des comptes, de réglementation prudentielle), la **prime de risque de défaut** (remboursement incertain), les **asymétries d'information** entre prêteur et emprunteur (sélection adverse, aléa moral), ainsi que les coûts de garantie et de recouvrement. L'intermédiaire rémunère l'épargne au taux $i_p$ et prête aux emprunteurs au taux $i_e>i_p$. Sa marge brute par unité prêtée est donc $i_e-i_p>0$.

### Q2.2
#### Solution
- Si l'individu **prête** ($s \geq 0$), son épargne est rémunérée au taux prêteur $i_p$ :

$$(1+i_p)c_1 + (1+\pi)c_2 = (1+i_p)y_1 + y_2$$

$$
\begin{aligned}
c_1 + q_p c_2 &= \Omega_p,\\
q_p &= \frac{1+\pi}{1+i_p},\\
\Omega_p &= y_1 + \frac{y_2}{1+i_p}.
\end{aligned}
$$

- Si l'individu **emprunte** ($s \leq 0$), il paie le taux emprunteur $i_e$ :

$$(1+i_e)c_1 + (1+\pi)c_2 = (1+i_e)y_1 + y_2$$

$$
\begin{aligned}
c_1 + q_e c_2 &= \Omega_e,\\
q_e &= \frac{1+\pi}{1+i_e},\\
\Omega_e &= y_1 + \frac{y_2}{1+i_e}.
\end{aligned}
$$

La contrainte budgétaire est donc une **droite coudée** au point de dotation $E = \left(y_1, \frac{y_2}{1+\pi}\right)$ : branche de gauche ($c_1 \leq y_1$) de pente $-\frac{1+i_p}{1+\pi}$, branche de droite ($c_1 \geq y_1$) de pente $-\frac{1+i_e}{1+\pi}$, plus raide puisque $i_e > i_p$.

Les extrémités sont $B_p=\left(0, \frac{(1+i_p)y_1+y_2}{1+\pi}\right)$ à gauche et $A_e=(\Omega_e, 0)$ à droite.

Comme $i_e > i_p$, on a $q_e < q_p$ et $\Omega_e < \Omega_p$. L'ensemble budgétaire est la partie convexe située sous cette droite coudée.

```text
   c2↑
 Bp ●
    │   ╲
    │       ╲
    │           ╲   prêt
    │               ╲
    │                   ● E
    │                    ╲
    │                     ╲
    │                      ╲   emprunt
    │                       ╲
  0 └────────────────────────●─→ c1
                             Ae
```

### Q2.3
#### Solution
Le programme s'écrit $\max\ u(c_1,c_2)$ sous la contrainte coudée de Q2.2. La résolution consiste à résoudre le problème sur chaque branche (avec le taux correspondant) et à comparer les utilités des candidats recevables, y compris le point de coude $E$ : l'optimum est le candidat de plus haute utilité.

### Q2.3.1
#### Solution
Graphiquement, les **trois régimes** se distinguent par la position de l'optimum $M$. Les pointillés représentent une courbe d'indifférence pour chacun des trois exemples. Dans le schéma central, $M=E$.

```text
        Prêt                    Coude                   Emprunt
   c2↑                       c2↑                       c2↑
 Bp ●  ·                   Bp ●     ·                Bp ●            ·
    │  ╲·                     │  ╲   ·                  │  ╲         ·
    │     M                   │     ╲  ·                │     ╲      ·
    │        ╲·               │        ╲·               │        ╲   ·
    │           E  · ·        │           M             │           E·
    │            ╲            │            ╲·           │            ╲·
    │             ╲           │             ╲  ·        │             M
    │              ╲          │              ╲          │              ╲· ·
  0 └───────────────●─→ c1  0 └───────────────●─→ c1  0 └───────────────●─→ c1
                    Ae                        Ae                        Ae
```

1. À gauche de $E$, l'individu est **prêteur** ($c_1^* < y_1$).
2. À droite de $E$, il est **emprunteur** ($c_1^* > y_1$).
3. Au **coude** $E$, on a $c_1^* = y_1$, $c_2^* = \frac{y_2}{1+\pi}$, $s = 0$.

Sur la branche $k\in\{p,e\}$, posons $R_k=(1+i_k)/(1+\pi)$. L'utilité le long du budget est une fonction concave de l'abscisse $t=c_1$.

$$
\begin{aligned}
F_k(t)&=u\left(t,\frac{y_2}{1+\pi}+R_k(y_1-t)\right),\\
F_k'(t)&=u_1'-R_k u_2'.
\end{aligned}
$$

À l'intérieur d'une branche, $F_k'=0$ donne la tangence $\mathrm{TMS}=R_k$. Il faut vérifier que la solution appartient à cette branche. Si une consommation peut s'annuler, on examine aussi $B_p$ (prêt) et $A_e$ (emprunt).

Au coude, l'utilité est maximale si et seulement si la dérivée à gauche est positive ou nulle et celle à droite négative ou nulle. En effet, par concavité sur chaque branche, ces signes excluent tout gain en s'éloignant du coude.

### Q2.3.2
#### Solution
Au point de dotation $E = \left(y_1, \frac{y_2}{1+\pi}\right)$, on a $F_k'(y_1)=u_2'(E)\bigl(\mathrm{TMS}(E)-R_k\bigr)$. Comme $u_2'(E)>0$ et $R_p<R_e$, on obtient la classification suivante.

- Si $\mathrm{TMS}(E)>R_e$, les deux dérivées sont positives. L'utilité augmente en allant vers la droite au voisinage de $E$. L'individu **emprunte**.
- Si $\mathrm{TMS}(E)<R_p$, les deux dérivées sont négatives. L'utilité augmente en allant vers la gauche au voisinage de $E$. L'individu **prête**.
- Si $R_p\leq\mathrm{TMS}(E)\leq R_e$, le **coude est optimal** ($s=0$). Si $R_p<\mathrm{TMS}(E)<R_e$, les deux dérivées sont de signes strictement opposés et $E$ est l'unique optimum. En cas d'égalité avec une borne, d'autres optima sur la branche correspondante restent possibles si l'utilité y est constante sur un segment issu de $E$.

### Q2.4
#### Solution
Avec $u(c_1,c_2) = \ln c_1 + \delta \ln c_2$, la stricte concavité assure l'unicité et les logarithmes excluent les extrémités sur les axes. À l'intérieur d'une branche de taux $i_k$, les conditions du premier ordre donnent $\frac{c_2}{\delta c_1} = \frac{1+i_k}{1+\pi}$, soit $c_2 = \frac{\delta(1+i_k)}{1+\pi}c_1$ ; en reportant dans la contrainte de la branche, $c_1(1+\delta) = \Omega_k$.

### Q2.4.1
#### Solution
- **Cas prêteur** (branche $i_p$, recevable si $s > 0$) :

$$
\boxed{\begin{aligned}
c_1 &= \frac{\Omega_p}{1+\delta},\\
c_2 &= \frac{\delta(1+i_p)\Omega_p}{(1+\pi)(1+\delta)},\\
s &= y_1 - \frac{\Omega_p}{1+\delta} > 0
\end{aligned}}
$$

- **Cas emprunteur** (branche $i_e$, recevable si $s < 0$) :

$$
\boxed{\begin{aligned}
c_1 &= \frac{\Omega_e}{1+\delta},\\
c_2 &= \frac{\delta(1+i_e)\Omega_e}{(1+\pi)(1+\delta)},\\
s &= y_1 - \frac{\Omega_e}{1+\delta} < 0
\end{aligned}}
$$

- **Cas coude** ($s = 0$) :

$$
\boxed{\begin{aligned}
c_1 &= y_1,\\
c_2 &= \frac{y_2}{1+\pi},\\
s &= 0
\end{aligned}}
$$

### Q2.4.2
#### Solution
Sur la branche prêteur, $s > 0 \iff y_1(1+\delta) > \Omega_p = y_1 + \frac{y_2}{1+i_p} \iff \delta > \delta_p$ avec $\delta_p = \frac{y_2}{y_1(1+i_p)}$. Sur la branche emprunteur, $s < 0 \iff \delta < \delta_e$ avec $\delta_e = \frac{y_2}{y_1(1+i_e)}$. Comme $i_e > i_p$, on a $\delta_e < \delta_p$ :

$$
\boxed{\begin{aligned}
\delta > \delta_p &\Rightarrow \text{prêteur},\\
\delta_e \leq \delta \leq \delta_p &\Rightarrow s = 0,\\
\delta < \delta_e &\Rightarrow \text{emprunteur}.
\end{aligned}}
$$

Ces intervalles se lisent dans $0<\delta<1$. Plus la préférence pour le présent est marquée, plus $\delta$ est faible. Le consommateur réduit alors son prêt, reste sans échange entre les deux seuils et emprunte davantage une fois au-dessous de $\delta_e$.

À $i_p$ fixé, une hausse de $i_e$ abaisse $\delta_e$ et élargit la zone sans échange. À $i_e$ fixé, une baisse de $i_p$ relève $\delta_p$ et a le même effet.

## Problème — Partie 3 : équilibre du marché du crédit (3.1.1 – 3.1.4)

### Q3.1.1
#### Solution
Oui. Notons $j$ le type de consommateur pour le distinguer du taux $i$. Avec l'utilité logarithmique, les deux seuils de Q2.4.2 coïncident quand $i_p=i_e=i$. En effet,

$$s_j=\frac{\delta_j y_1-y_2/(1+i)}{1+\delta_j}.$$

Le seuil est donc $\delta^* = \frac{y_2}{y_1(1+i)}$. L'agent prête si $\delta_j>\delta^*$, emprunte si $\delta_j<\delta^*$ et n'échange pas en cas d'égalité.

Comme $\delta_1 > \delta_2$, si l'un des deux types prête et l'autre emprunte, c'est nécessairement le **type 1** (le plus patient) qui prête et le **type 2** qui emprunte.

### Q3.1.2
#### Solution
À l'équilibre du marché du crédit, la somme des épargnes nettes est nulle. Avec autant d'agents de chaque type : $s_1 + s_2 = 0$, où $s_j = y_1 - \frac{\Omega}{1+\delta_j}$ et $\Omega = y_1 + \frac{y_2}{1+i^*}$. Ainsi :

$$2y_1 = \Omega\left(\frac{1}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{2y_1(1+\delta_1)(1+\delta_2)}{2+\delta_1+\delta_2}$$

et $y_1 + \frac{y_2}{1+i^*} = \Omega$ donne :

$$\boxed{1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}}$$

À taux donné, $s_j=y_1-\Omega/(1+\delta_j)$ croît strictement avec $\delta_j$. Ainsi $s_1>s_2$ et la somme nulle impose $s_1>0>s_2$, soit $\delta_1>\delta^*>\delta_2$.

La valeur obtenue donne un équilibre admissible si $i^*>\max\{0,\pi\}$. Sinon, aucun taux respectant les hypothèses du sujet n'équilibre le marché, puisque l'équation n'a qu'une solution.

### Q3.1.3
#### Solution
Ni $c_{1j} = \frac{\Omega}{1+\delta_j}$ ni $s_j = y_1 - \frac{\Omega}{1+\delta_j}$ ne dépendent de $\pi$ à taux donné. En effet, $\Omega = y_1 + \frac{y_2}{1+i}$ est indépendante de l'inflation anticipée.

La condition d'équilibre $s_1 + s_2 = 0$ reste donc la même tant que $\pi<i^*$.

$$\boxed{\text{quand } \pi \text{ augmente, } i^* \text{ est inchangé}}$$

Le taux réel $r^* = \frac{1+i^*}{1+\pi} - 1$ diminue. Avec l'utilité log, la part de la richesse consacrée à la première période est $\frac{1}{1+\delta_j}$, indépendante de $q$. Les effets de substitution et de revenu sur $c_{1j}$ se compensent exactement.

La hausse de $\pi$ fait pivoter la droite budgétaire autour de $(\Omega, 0)$. La consommation future $c_{2j}$ diminue, tandis que $c_{1j}$ et $s_j$ restent inchangés.

### Q3.1.4
#### Solution
Avec deux fois plus d'agents de type 1 que de type 2, l'équilibre du marché s'écrit $2s_1 + s_2 = 0$, soit :

$$3y_1 = \Omega\left(\frac{2}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{3y_1(1+\delta_1)(1+\delta_2)}{3+\delta_1+2\delta_2}$$

d'où :

$$\boxed{1+i^* = \frac{y_2(3+\delta_1+2\delta_2)}{y_1(2\delta_1+\delta_2+3\delta_1\delta_2)}}$$

Les agents de type 1 étant plus patients (ils prêtent), en augmenter la proportion accroît l'offre de crédit : le taux d'intérêt d'équilibre **baisse** par rapport à 3.1.2 (la différence des deux expressions de $1+i^*$ est proportionnelle à $(\delta_2-\delta_1)(1+\delta_1)(1+\delta_2) < 0$).

Ici encore, $s_1>s_2$ et $2s_1+s_2=0$ imposent $s_1>0>s_2$. Si le nouveau taux ne vérifie plus $i^*>\max\{0,\pi\}$, il n'y a plus d'équilibre dans le domaine imposé.

## Bilan

- **Exercice (équilibre général)** — Avec des technologies à rendements constants et $w = 1$, la condition de profit nul fixe les prix des biens produits à leur coût unitaire, soit $p_1 = 5/2$ et $p_2 = 4$. Les revenus se réduisent aux revenus de facteur ($m_1 = 40$, $m_2 = 80$).
  Les demandes de type Cobb–Douglas sont $y_{1j} = \frac{a_j}{a_j+b_j}\frac{m_j}{p_1}$ et $y_{2j} = \frac{b_j}{a_j+b_j}\frac{m_j}{p_2}$.
  On obtient $(y_1,y_2) = (64/3,50/3)$ et $(x_1,x_2) = (160/3,200/3)$, avec $x_1 + x_2 = 120$ (marché du facteur soldé, loi de Walras).
- **Problème, partie 1** — La contrainte intertemporelle s'écrit $c_1 + q c_2 = \Omega$ avec $q = \frac{1+\pi}{1+i}$ et $\Omega = y_1 + \frac{y_2}{1+i}$.
  À l'équilibre intérieur, le TMS vaut $\frac{1+i}{1+\pi} = 1+r$. La concavité et la non-satiété donnent $\gamma > 0$, avec $\gamma = \partial V/\partial\Omega$ (utilité marginale de la richesse actualisée).
  Une hausse de $i$ fait pivoter la droite autour de $E$. Localement, l'emprunteur perd et le prêteur gagne. Une hausse de $\pi$ la fait pivoter autour de $(\Omega,0)$. Le taux réel baisse et $c_2$ diminue si ce bien est normal.
  Avec $u = \sqrt{c_1}+\delta\sqrt{c_2}$, on a $c_1 = \frac{\Omega q}{q+\delta^2}$ et $c_2 = \frac{\Omega\delta^2}{q(q+\delta^2)}$. Le seuil de prêt est $\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}$ (variations en Q1.6.4–1.6.7).
- **Problème, partie 2** : contrainte coudée en $E$, branches de pentes $-\frac{1+i_p}{1+\pi}$ et $-\frac{1+i_e}{1+\pi}$ ; trois régimes caractérisés par le TMS au coude.
  Avec $u = \ln c_1 + \delta\ln c_2$ : $c_1 = \frac{\Omega_k}{1+\delta}$ sur la branche $k$, seuils $\delta_p = \frac{y_2}{y_1(1+i_p)}$ et $\delta_e = \frac{y_2}{y_1(1+i_e)}$.
- **Problème, partie 3** : seuil unique $\delta^* = \frac{y_2}{y_1(1+i)}$ ; le type le plus patient prête ; $1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}$ (répartition 1:1), inchangé par $\pi$ ; avec deux fois plus de type 1, $1+i^*$ baisse.
