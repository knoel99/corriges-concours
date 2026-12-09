# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'analyse microéconomique du concours ENS Paris-Saclay, filière économie-gestion option 1 (ENSAI civil, INSEE attaché statisticien), session 2025 (lundi 14 avril 2025, 8 h 30 – 12 h 30, durée 4 h, calculatrices non autorisées). Le sujet comporte deux parties indépendantes :

- **Exercice (3 questions)** : équilibre général d'une petite économie à deux consommateurs, deux firmes, deux biens de consommation et un seul facteur de production (travail, prix numéraire $w = 1$). Technologies linéaires lues dans l'énoncé $y_1 = x_1/5$ et $y_2 = 4x_2$ ; dotations en facteur (40 et 80 unités) ; répartition des titres de propriété (60 % de la firme 1 et 30 % de la firme 2 pour le consommateur 1, le reste pour le consommateur 2) ; utilités $u_1(y_{11}, y_{21}) = 2\ln y_{11} + \ln y_{21}$ et $u_2(y_{12}, y_{22}) = \ln y_{12} + 2\ln y_{22}$.
- **Problème (31 questions en trois parties)** : choix intertemporel sur deux périodes (consommations $c_1$, $c_2$, épargne $s$, taux d'intérêt nominal $i$, inflation anticipée $\pi < i$, prix $p_1 = 1$ et $p_2 = 1+\pi$). Partie 1 : taux unique, utilité générale puis $u(c_1,c_2) = \sqrt{c_1} + \delta\sqrt{c_2}$ (demandes marshalliennes, effets de $i$, $\pi$, $\delta$, $y_2$). Partie 2 : taux prêteur $i_p$ et emprunteur $i_e$ distincts ($i_e > i_p$), contrainte budgétaire coudée, trois régimes. Partie 3 : équilibre du marché du crédit entre deux types d'agents d'utilité $\ln c_1 + \delta_i \ln c_2$.

Notions mobilisées : condition de profit nul et équilibre général (exercice) ; contrainte budgétaire intertemporelle en valeur actualisée, TMS et taux d'intérêt réel, préférence pour le présent, effets de substitution et de revenu, demandes marshalliennes, contrainte budgétaire coudée, équilibre du marché du crédit (problème).

## Exercice — Équilibre général d'une économie à deux biens et un facteur

### Q1
#### Solution
Les firmes sont en concurrence parfaite et les technologies sont à rendements d'échelle constants : $y_1 = x_1/5$ (coût unitaire $5w$) et $y_2 = 4x_2$ (coût unitaire $w/4$). Le programme de la firme 1 s'écrit :

$$\max_{x_1 \geq 0}\ \pi_1 = p_1 y_1 - w x_1 = \left(\frac{p_1}{5} - 1\right) x_1$$

Ce programme n'est borné que si $p_1/5 \leq 1$, et la production est positive seulement si $p_1/5 = 1$. À l'équilibre (les deux biens sont consommés), la condition de profit nul fixe les prix :

$$\boxed{p_1 = 5w = 5}$$

$$\boxed{p_2 = \frac{w}{4} = \frac{1}{4}}$$

### Q2
#### Solution
Les profits étant nuls (rendements constants), les dividendes sont nuls quelle que soit la répartition des titres : le revenu de chaque consommateur est son seul revenu de facteur, soit $m_1 = 40$ et $m_2 = 80$ (en unités de numéraire, $w = 1$).

Pour une utilité $a\ln y_{i1} + b\ln y_{i2}$ et un budget $p_1 y_{i1} + p_2 y_{i2} = m_i$, les demandes optimales sont $y_{i1} = \frac{a}{a+b}\frac{m_i}{p_1}$ et $y_{i2} = \frac{b}{a+b}\frac{m_i}{p_2}$. Avec $u_1 = 2\ln y_{11} + \ln y_{21}$ :

$$\boxed{y_{11} = \frac{2}{3}\cdot\frac{40}{5} = \frac{16}{3} \approx 5{,}33}$$

$$\boxed{y_{21} = \frac{1}{3}\cdot\frac{40}{1/4} = \frac{160}{3} \approx 53{,}33}$$

Avec $u_2 = \ln y_{12} + 2\ln y_{22}$ :

$$\boxed{y_{12} = \frac{1}{3}\cdot\frac{80}{5} = \frac{16}{3} \approx 5{,}33}$$

$$\boxed{y_{22} = \frac{2}{3}\cdot\frac{80}{1/4} = \frac{640}{3} \approx 213{,}33}$$

### Q3
#### Solution
Les quantités offertes sont égales aux quantités demandées (à rendements constants, l'offre s'ajuste à la demande) :

$$\boxed{y_1 = y_{11} + y_{12} = \frac{32}{3} \approx 10{,}67}$$

$$\boxed{y_2 = y_{21} + y_{22} = \frac{800}{3} \approx 266{,}67}$$

Les demandes en facteur se déduisent des technologies, $x_1 = 5y_1$ et $x_2 = y_2/4$ :

$$\boxed{x_1 = 5\cdot\frac{32}{3} = \frac{160}{3} \approx 53{,}33}$$

$$\boxed{x_2 = \frac{1}{4}\cdot\frac{800}{3} = \frac{200}{3} \approx 66{,}67}$$

Vérification : $x_1 + x_2 = \frac{360}{3} = 120 = 40 + 80$ : le marché du facteur est exactement soldé.

## Problème — Partie 1 : choix intertemporel à taux unique (1.1 – 1.6)

### Q1.1
#### Solution
On part des deux contraintes de période :

$$c_1 + s = y_1$$

$$(1+\pi)c_2 = y_2 + (1+i)s$$

En éliminant $s = y_1 - c_1$ :

$$(1+\pi)c_2 = y_2 + (1+i)(y_1 - c_1)$$

$$(1+i)c_1 + (1+\pi)c_2 = (1+i)y_1 + y_2$$

et, en divisant par $(1+i)$ (on prend la période 1 comme référence) :

$$\boxed{c_1 + \frac{1+\pi}{1+i}\,c_2 = y_1 + \frac{y_2}{1+i} = \Omega}$$

### Q1.1.1
#### Solution
La contrainte budgétaire intertemporelle exprime que la valeur actualisée (en unités de bien de période 1, numéraire puisque $p_1 = 1$) de la consommation sur les deux périodes égale la valeur actualisée des revenus. $\Omega = y_1 + \frac{y_2}{1+i}$ est la richesse intertemporelle (somme des revenus actualisés). Dans le plan $(c_1, c_2)$, c'est une droite de pente $-\frac{1+i}{1+\pi} = -(1+r)$, où $1+r = \frac{1+i}{1+\pi}$ est le taux d'intérêt réel ($r > 0$ car $\pi < i$), passant par $(\Omega, 0)$ et $\left(0,\, \Omega\frac{1+i}{1+\pi}\right)$.

### Q1.1.2
#### Solution
Le programme du consommateur s'écrit :

$$\max_{c_1, c_2 \geq 0}\ u(c_1, c_2) \quad \text{sous la contrainte}\quad c_1 + q c_2 = \Omega, \qquad q = \frac{1+\pi}{1+i}$$

### Q1.2
#### Solution
Lagrangien : $\mathcal{L} = u(c_1,c_2) + \lambda\,(\Omega - c_1 - q c_2)$. À l'optimum intérieur, les conditions du premier ordre sont :

$$u_1'(c_1,c_2) = \lambda$$

$$u_2'(c_1,c_2) = \lambda q$$

$$c_1 + q c_2 = \Omega$$

En éliminant $\lambda$ : $\frac{u_1'}{u_2'} = \frac{1}{q}$. Le couple $(c_1^*, c_2^*)$ est alors déterminé de façon unique par ce système (TMS égal au prix relatif, plus la contrainte), l'unicité venant de la stricte concavité de $u$.

### Q1.2.1
#### Solution
C'est l'axiome de **monotonie stricte** de l'utilité (préférences strictement croissantes) : $u$ strictement croissante en chaque argument implique $u_1' > 0$ et $u_2' > 0$. Si $\lambda = 0$, les conditions du premier ordre donneraient $u_1' = u_2' = 0$, ce qui contredit la monotonie stricte. Donc nécessairement $\lambda > 0$.

### Q1.2.2
#### Solution
Oui, l'interprétation est la même. Par le théorème de l'enveloppe, $\lambda = \frac{\partial V}{\partial \Omega}$ est l'utilité marginale de la richesse. Dans le modèle statique à deux biens, $\lambda = \partial V/\partial m$ s'interprète en utils par unité monétaire ; ici la contrainte est exprimée en unités de la période 1 (numéraire, $p_1 = 1$), donc $\lambda$ est l'utilité marginale d'une unité de richesse **intertemporelle** (valeur actualisée $\Omega$), exprimée en bien de première période. Même nature (utilité marginale du revenu/patrimoine) ; seule la richesse considérée change : c'est $\Omega$, et non le seul revenu courant.

### Q1.2.3
#### Solution
L'équilibre est caractérisé par l'égalité entre deux ratios :

$$\boxed{\frac{u_1'(c_1^*, c_2^*)}{u_2'(c_1^*, c_2^*)} = \frac{1}{q} = \frac{1+i}{1+\pi} = 1+r}$$

Interprétation : le taux marginal de substitution (combien d'unités de $c_2$ le consommateur exige pour céder une unité de $c_1$) égale le taux auquel le marché échange les deux biens : une unité de $c_1$ non consommée en période 1 rapporte $(1+i)$ unités monétaires, qui achètent $\frac{1+i}{1+\pi}$ unités de $c_2$ en période 2.

### Q1.2.4
#### Solution
La préférence pour le présent se manifeste par $u_1'(c,c) > u_2'(c,c)$ pour tout $c$ : sur la diagonale $c_1 = c_2$, le TMS est strictement supérieur à 1 (la courbe d'indifférence y est plus pentue que la droite de pente $-1$). Le consommateur valorise davantage une unité de consommation présente qu'une unité de consommation future.

### Q1.3
#### Solution
Dans le plan $(c_1, c_2)$, le graphique comporte (description textuelle du tracé) :

- la **droite budgétaire**, passant par $A = (\Omega, 0)$ et $B = \left(0,\, \Omega\frac{1+i}{1+\pi}\right)$, de pente $-\frac{1+i}{1+\pi}$ ;
- le **point de dotation** $E = \left(y_1, \frac{y_2}{1+\pi}\right)$, qui appartient à la droite (car $y_1 + q\frac{y_2}{1+\pi} = \Omega$) ;
- l'**équilibre** $M = (c_1^*, c_2^*)$, point de tangence entre la droite budgétaire et la plus haute courbe d'indifférence atteignable ; ses coordonnées sont données implicitement par le système de Q1.2.

```
c2
│ B = (0, Ω(1+i)/(1+π))
│  \  pente = -(1+i)/(1+π)
│   \        M = (c1*, c2*)  ← tangence
│    \      /
│     \    / E = (y1, y2/(1+π))  ← point de dotation
│      \  /
│       \/
└────────┴────────── A = (Ω, 0) ── c1
```

### Q1.3.1
#### Solution
$M$ est le point de la droite budgétaire situé sur la courbe d'indifférence la plus élevée : la tangence exprime exactement que le TMS égale la pente de la droite, soit $\frac{1+i}{1+\pi} = 1+r$ (Q1.2.3). Tout autre point de la droite appartient à une courbe d'indifférence plus basse.

### Q1.3.2
#### Solution
L'épargne vaut $s = y_1 - c_1$. Le **point de dotation** $E$ partage la droite budgétaire en deux demi-droites : si l'optimum $M$ est à gauche de $E$ ($c_1^* < y_1$), alors $s > 0$ et l'individu est **prêteur** ; s'il est à droite de $E$ ($c_1^* > y_1$), alors $s < 0$ et l'individu est **emprunteur** ; si $M = E$, alors $s = 0$. Graphiquement, la position de l'équilibre par rapport au point de dotation $E$ détermine donc l'attitude de prêt ou d'emprunt.

### Q1.4
#### Solution
Une hausse de $i$ fait pivoter la droite budgétaire autour du point de dotation $E$ (inchangé : $s = 0$ satisfait les deux contraintes de période quel que soit $i$) : la pente $-\frac{1+i}{1+\pi}$ s'accentue (droite plus raide), l'abscisse à l'origine $\Omega = y_1 + \frac{y_2}{1+i}$ diminue, et l'ordonnée à l'origine $\Omega\frac{1+i}{1+\pi} = \frac{(1+i)y_1 + y_2}{1+\pi}$ augmente.

- **Emprunteur** ($c_1^* > y_1$) : pour $c_1 > y_1$, la nouvelle droite est strictement au-dessous de l'ancienne ; l'ensemble budgétaire se rétrécit et le consommateur est moins bien loti. L'effet de substitution ($c_1$ relativement plus cher) et l'effet de revenu (appauvrissement) jouent dans le même sens sur $c_1$, qui diminue sans ambiguïté ; $c_2$ est ambigu ; $s = y_1 - c_1$ augmente (il emprunte moins).
- **Prêteur** ($c_1^* < y_1$) : pour $c_1 < y_1$, la nouvelle droite est au-dessus de l'ancienne ; l'ensemble budgétaire s'élargit et le consommateur est mieux loti. Effet de substitution : $c_1$ diminue, $c_2$ augmente ; effet de revenu (enrichissement) : les deux augmentent. Au total, $c_2$ augmente sans ambiguïté, $c_1$ est ambigu, donc $s$ est ambigu.

### Q1.5
#### Solution
Une hausse de $\pi$ (toujours avec $\pi < i$) augmente $q = \frac{1+\pi}{1+i}$ et laisse $\Omega$ inchangé : la droite pivote autour de $A = (\Omega, 0)$, son ordonnée à l'origine $B = \left(0, \Omega\frac{1+i}{1+\pi}\right)$ descend, sa pente s'aplatit, et le point de dotation $E = \left(y_1, \frac{y_2}{1+\pi}\right)$ glisse vers le bas sur la verticale $c_1 = y_1$ en restant sur la droite. Le taux d'intérêt réel $r = \frac{1+i}{1+\pi} - 1$ diminue. Pour tout $c_1 < \Omega$, la nouvelle droite est au-dessous de l'ancienne : l'ensemble budgétaire se rétrécit, l'ancien optimum n'est plus atteignable et le consommateur est moins bien loti. Effets : $c_2$ relativement plus cher, donc substitution vers $c_1$ ; effet de revenu défavorable (on est plus pauvre en termes réels de $c_2$). Bilan : **$c_2$ diminue sans ambiguïté, $c_1$ est ambigu** (dans le cas explicite de 1.6.7 : $c_1$ augmente, $c_2$ et $s$ diminuent).

### Q1.6
#### Solution
Programme : $\max\ \sqrt{c_1} + \delta\sqrt{c_2}$ sous la contrainte $c_1 + q c_2 = \Omega$. Les conditions du premier ordre du lagrangien donnent :

$$\frac{1}{2\sqrt{c_1}} = \lambda$$

$$\frac{\delta}{2\sqrt{c_2}} = \lambda q$$

d'où $\frac{\sqrt{c_2}}{\delta\sqrt{c_1}} = \frac{1}{q}$, soit $c_2 = \frac{\delta^2}{q^2}c_1$. En reportant dans la contrainte : $c_1\left(1 + \frac{\delta^2}{q}\right) = \Omega$.

### Q1.6.1
#### Solution
$\delta \in \,]0,1[$ est le **facteur d'actualisation** : il mesure la patience de l'individu. La préférence pour le présent correspond à $\delta < 1$ ; le taux de préférence pour le présent $\rho$ est défini par $\delta = \frac{1}{1+\rho}$.

### Q1.6.2
#### Solution
En résolvant le système de Q1.6 :

$$\boxed{c_1(\Omega, \pi, i, \delta) = \frac{\Omega q}{q + \delta^2} = \frac{\Omega(1+\pi)}{(1+\pi) + \delta^2(1+i)}}$$

$$\boxed{c_2(\Omega, \pi, i, \delta) = \frac{\Omega \delta^2}{q(q+\delta^2)} = \frac{\Omega\,\delta^2(1+i)^2}{(1+\pi)\left[(1+\pi)+\delta^2(1+i)\right]}}$$

L'épargne s'en déduit par $s = y_1 - c_1$ :

$$\boxed{s(\Omega, \pi, i, \delta) = y_1 - \frac{\Omega(1+\pi)}{(1+\pi)+\delta^2(1+i)} = \frac{\delta^2 y_1(1+i)^2 - (1+\pi)y_2}{(1+i)\left[(1+\pi)+\delta^2(1+i)\right]}}$$

### Q1.6.3
#### Solution
D'après l'expression de $s$ : $s > 0 \iff \delta^2 y_1(1+i)^2 > (1+\pi)y_2 \iff \delta > \delta^*$, avec :

$$\boxed{\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}}$$

Si $\delta > \delta^*$ : le consommateur **prête** ($s > 0$) ; si $\delta < \delta^*$ : il **emprunte** ($s < 0$) ; si $\delta = \delta^*$ : $s = 0$ ($c_1 = y_1$, pas d'échange intertemporel).

### Q1.6.4
#### Solution
Posons $q = \frac{1+\pi}{1+i}$ (qui décroît quand $i$ croît) et écrivons $\Omega = y_1 + \frac{y_2 q}{1+\pi}$. Alors $c_1(q) = \frac{q y_1 + \frac{y_2}{1+\pi}q^2}{q+\delta^2}$, d'où :

$$\frac{dc_1}{dq} = \frac{y_1\delta^2 + \frac{y_2}{1+\pi}(q^2 + 2q\delta^2)}{(q+\delta^2)^2} > 0$$

Comme $\frac{dq}{di} < 0$, $c_1$ **diminue** quand $i$ augmente. De même, $c_2 = \frac{\delta^2\left(y_1 + \frac{y_2 q}{1+\pi}\right)}{q(q+\delta^2)}$ vérifie $\frac{dc_2}{dq} < 0$, donc $c_2$ **augmente** quand $i$ augmente. Enfin $s = y_1 - c_1$ augmente.

$$\boxed{i \uparrow \ \Longrightarrow\ c_1 \downarrow,\quad c_2 \uparrow,\quad s \uparrow}$$

### Q1.6.5
#### Solution
$\frac{dc_1}{d\delta} = -\frac{2\delta\left(q y_1 + \frac{y_2}{1+\pi}q^2\right)}{(q+\delta^2)^2} < 0$ et $\frac{dc_2}{d\delta} > 0$ : quand $\delta$ diminue (préférence pour le présent plus forte), $c_1$ augmente, $c_2$ diminue, et $s = y_1 - c_1$ diminue.

$$\boxed{\delta \downarrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

### Q1.6.6
#### Solution
$\frac{d\Omega}{dy_2} = \frac{1}{1+i} > 0$, et $c_1$, $c_2$ sont croissantes en $\Omega$ (biens normaux) :

$$\frac{dc_1}{dy_2} = \frac{q}{(q+\delta^2)(1+i)} > 0$$

$$\frac{dc_2}{dy_2} = \frac{\delta^2}{q(q+\delta^2)(1+i)} > 0$$

Donc $c_1$ et $c_2$ augmentent, et $s = y_1 - c_1$ diminue (on consomme davantage en période 1 en s'endettant contre le revenu futur).

$$\boxed{y_2 \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \uparrow,\quad s \downarrow}$$

### Q1.6.7
#### Solution
$\pi$ agit seulement par $q$ ($\Omega$ ne dépend pas de $\pi$) : $\frac{dc_1}{dq} = \frac{\Omega\delta^2}{(q+\delta^2)^2} > 0$ et $\frac{dc_2}{dq} = -\frac{\Omega\delta^2(2q+\delta^2)}{q^2(q+\delta^2)^2} < 0$.

$$\boxed{\pi \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

Cohérent avec Q1.5 : le taux réel baisse et la consommation de seconde période est relativement plus chère.

## Problème — Partie 2 : taux prêteur et emprunteur distincts (2.1 – 2.4)

### Q2.1
#### Solution
Oui, ce différentiel est réaliste. Il traduit la **marge d'intermédiation** des établissements de crédit (coûts de collecte de l'épargne, de gestion des comptes, de réglementation prudentielle), la **prime de risque de défaut** (remboursement incertain), les **asymétries d'information** entre prêteur et emprunteur (sélection adverse, aléa moral), ainsi que les coûts de garantie et de recouvrement. L'intermédiaire emprunte à $i_e$ et prête à $i_p < i_e$.

### Q2.2
#### Solution
- Si l'individu **prête** ($s \geq 0$), son épargne est rémunérée au taux prêteur $i_p$ :

$$(1+i_p)c_1 + (1+\pi)c_2 = (1+i_p)y_1 + y_2$$

$$c_1 + q_p c_2 = \Omega_p, \qquad q_p = \frac{1+\pi}{1+i_p}, \quad \Omega_p = y_1 + \frac{y_2}{1+i_p}$$

- Si l'individu **emprunte** ($s \leq 0$), il paie le taux emprunteur $i_e$ :

$$(1+i_e)c_1 + (1+\pi)c_2 = (1+i_e)y_1 + y_2$$

$$c_1 + q_e c_2 = \Omega_e, \qquad q_e = \frac{1+\pi}{1+i_e}, \quad \Omega_e = y_1 + \frac{y_2}{1+i_e}$$

La contrainte budgétaire est donc une **droite coudée** au point de dotation $E = \left(y_1, \frac{y_2}{1+\pi}\right)$ : branche de gauche ($c_1 \leq y_1$) de pente $-\frac{1+i_p}{1+\pi}$, branche de droite ($c_1 \geq y_1$) de pente $-\frac{1+i_e}{1+\pi}$, plus raide puisque $i_e > i_p$. Points remarquables : $\left(0, \frac{(1+i_p)y_1+y_2}{1+\pi}\right)$ à l'extrémité gauche et $(\Omega_e, 0)$ à l'extrémité droite. Comme $i_e > i_p$, on a $q_e < q_p$ et $\Omega_e < \Omega_p$. L'ensemble budgétaire est la partie convexe située sous cette droite coudée.

```
c2
│ Bp = (0, ((1+ip)y1+y2)/(1+π))
│  \
│   \  pente -(1+ip)/(1+π)   (branche de gauche, c1 ≤ y1)
│    \
│     E = (y1, y2/(1+π))   ← coude
│      \
│       \  pente -(1+ie)/(1+π)  (branche de droite, plus raide)
│        \
└─────────\──────── Ae = (Ωe, 0) ── c1
```

### Q2.3
#### Solution
Le programme s'écrit $\max\ u(c_1,c_2)$ sous la contrainte coudée de Q2.2. La résolution consiste à résoudre le problème sur chaque branche (avec le taux correspondant) et à comparer les utilités des candidats recevables, y compris le point de coude $E$ : l'optimum est le candidat de plus haute utilité.

### Q2.3.1
#### Solution
Graphiquement, **trois cas** sont possibles :

1. tangence d'une courbe d'indifférence avec la branche de gauche ($c_1^* < y_1$) : l'individu est **prêteur** ;
2. tangence avec la branche de droite ($c_1^* > y_1$) : l'individu est **emprunteur** ;
3. optimum au **coude** $E$ : $c_1^* = y_1$, $c_2^* = \frac{y_2}{1+\pi}$, $s = 0$.

Analytiquement, chaque branche prise isolément est une contrainte linéaire de pente $-\frac{1+i_k}{1+\pi}$ ($k \in \{p,e\}$) ; le problème restreint à la branche $k$ a une solution intérieure caractérisée par $\frac{u_1'}{u_2'} = \frac{1+i_k}{1+\pi}$, recevable seulement si elle respecte la condition de signe de $s$ de la branche ; sinon, l'optimum est au coude.

### Q2.3.2
#### Solution
On évalue le TMS au **point remarquable** $E$ (le coude), où $E = \left(y_1, \frac{y_2}{1+\pi}\right)$ :

- si $\frac{u_1'(E)}{u_2'(E)} > \frac{1+i_e}{1+\pi}$ : la courbe d'indifférence est plus pentue que la branche de droite en $E$, l'utilité augmente en se déplaçant vers la droite de la droite budgétaire → cas **emprunteur** ;
- si $\frac{u_1'(E)}{u_2'(E)} < \frac{1+i_p}{1+\pi}$ : elle est plus plate que la branche de gauche → cas **prêteur** ;
- si $\frac{1+i_p}{1+\pi} < \frac{u_1'(E)}{u_2'(E)} < \frac{1+i_e}{1+\pi}$ : le coude est optimal → $s = 0$.

### Q2.4
#### Solution
Avec $u(c_1,c_2) = \ln c_1 + \delta \ln c_2$, sur une branche de taux $i_k$ les conditions du premier ordre donnent $\frac{c_2}{\delta c_1} = \frac{1+i_k}{1+\pi}$, soit $c_2 = \frac{\delta(1+i_k)}{1+\pi}c_1$ ; en reportant dans la contrainte de la branche, $c_1(1+\delta) = \Omega_k$.

### Q2.4.1
#### Solution
- **Cas prêteur** (branche $i_p$, recevable si $s > 0$) :

$$\boxed{c_1 = \frac{\Omega_p}{1+\delta}, \qquad c_2 = \frac{\delta(1+i_p)\Omega_p}{(1+\pi)(1+\delta)}, \qquad s = y_1 - \frac{\Omega_p}{1+\delta} > 0}$$

- **Cas emprunteur** (branche $i_e$, recevable si $s < 0$) :

$$\boxed{c_1 = \frac{\Omega_e}{1+\delta}, \qquad c_2 = \frac{\delta(1+i_e)\Omega_e}{(1+\pi)(1+\delta)}, \qquad s = y_1 - \frac{\Omega_e}{1+\delta} < 0}$$

- **Cas coude** ($s = 0$) :

$$\boxed{c_1 = y_1, \qquad c_2 = \frac{y_2}{1+\pi}, \qquad s = 0}$$

### Q2.4.2
#### Solution
Sur la branche prêteur, $s > 0 \iff y_1(1+\delta) > \Omega_p = y_1 + \frac{y_2}{1+i_p} \iff \delta > \delta_p$ avec $\delta_p = \frac{y_2}{y_1(1+i_p)}$. Sur la branche emprunteur, $s < 0 \iff \delta < \delta_e$ avec $\delta_e = \frac{y_2}{y_1(1+i_e)}$. Comme $i_e > i_p$, on a $\delta_e < \delta_p$ :

$$\boxed{\delta > \delta_p \Rightarrow \text{prêteur} \qquad \delta_e \leq \delta \leq \delta_p \Rightarrow s = 0 \qquad \delta < \delta_e \Rightarrow \text{emprunteur}}$$

Interprétation : plus $\delta$ est faible (impatience forte, préférence pour le présent marquée), plus l'individu emprunte ; l'écart entre les deux taux élargit la zone $[\delta_e, \delta_p]$ où l'individu ne prête ni n'emprunte.

## Problème — Partie 3 : équilibre du marché du crédit (3.1.1 – 3.1.4)

### Q3.1.1
#### Solution
Oui. Avec un taux commun $i$ et l'utilité log, le seuil de la partie 1 est $\delta^* = \frac{y_2}{y_1(1+i)}$ : l'agent de type $i$ prête si $\delta_i > \delta^*$ et emprunte si $\delta_i < \delta^*$. Comme $\delta_1 > \delta_2$, si l'un des deux types prête et l'autre emprunte, c'est nécessairement le **type 1** (le plus patient) qui prête et le **type 2** qui emprunte.

### Q3.1.2
#### Solution
À l'équilibre du marché du crédit, la somme des épargnes nettes est nulle. Avec autant d'agents de chaque type : $s_1 + s_2 = 0$, où $s_i = y_1 - \frac{\Omega}{1+\delta_i}$ et $\Omega = y_1 + \frac{y_2}{1+i^*}$. Ainsi :

$$2y_1 = \Omega\left(\frac{1}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{2y_1(1+\delta_1)(1+\delta_2)}{2+\delta_1+\delta_2}$$

et $y_1 + \frac{y_2}{1+i^*} = \Omega$ donne :

$$\boxed{1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}}$$

(valable dans la configuration où le type 1 prête et le type 2 emprunte, c'est-à-dire $\delta_1 > \delta^* > \delta_2$).

### Q3.1.3
#### Solution
Ni $c_1^i = \frac{\Omega}{1+\delta_i}$ ni $s_i = y_1 - \frac{\Omega}{1+\delta_i}$ ne dépendent de $\pi$ (seul $q$ dépend de $\pi$, et $\Omega = y_1 + \frac{y_2}{1+i}$ n'en dépend pas). La condition d'équilibre $s_1 + s_2 = 0$ est donc indépendante de $\pi$ :

$$\boxed{\text{quand } \pi \text{ augmente, } i^* \text{ est inchangé}}$$

Seul le taux réel $r^* = \frac{1+i^*}{1+\pi} - 1$ diminue. Explication : avec l'utilité log, la part de la richesse consacrée à $c_1$ est $\frac{1}{1+\delta}$, indépendante du prix relatif $q$ (effets de substitution et de revenu de $q$ sur $c_1$ se compensent exactement) ; la hausse de $\pi$ fait seulement pivoter la droite budgétaire autour de $(\Omega, 0)$, sans changer $c_1$ ni donc $s$.

### Q3.1.4
#### Solution
Avec deux fois plus d'agents de type 1 que de type 2, l'équilibre du marché s'écrit $2s_1 + s_2 = 0$, soit :

$$3y_1 = \Omega\left(\frac{2}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{3y_1(1+\delta_1)(1+\delta_2)}{3+\delta_1+2\delta_2}$$

d'où :

$$\boxed{1+i^* = \frac{y_2(3+\delta_1+2\delta_2)}{y_1(2\delta_1+\delta_2+3\delta_1\delta_2)}}$$

Les agents de type 1 étant plus patients (ils prêtent), en augmenter la proportion accroît l'offre de crédit : le taux d'intérêt d'équilibre **baisse** par rapport à 3.1.2 (la différence des deux expressions de $1+i^*$ est proportionnelle à $(\delta_2-\delta_1)(1+\delta_1)(1+\delta_2) < 0$).

## Bilan

- **Exercice (équilibre général)** : avec des technologies à rendements constants et $w = 1$, les prix d'équilibre sont fixés par la condition de profit nul ($p_k$ = coût unitaire) : $p_1 = 5$, $p_2 = 1/4$ ; les profits étant nuls, les titres de propriété ne procurent aucun dividende et les revenus sont les seuls revenus de facteur ($m_1 = 40$, $m_2 = 80$) ; demandes de type Cobb–Douglas $y_{i1} = \frac{a_i}{a_i+b_i}\frac{m_i}{p_1}$, $y_{i2} = \frac{b_i}{a_i+b_i}\frac{m_i}{p_2}$ ; quantités $y_1 = 32/3$, $y_2 = 800/3$, $x_1 = 160/3$, $x_2 = 200/3$, avec $x_1 + x_2 = 120$ = dotation totale (marché du facteur soldé, loi de Walras).
- **Problème, partie 1** : contrainte intertemporelle $c_1 + q c_2 = \Omega$ avec $q = \frac{1+\pi}{1+i}$ et $\Omega = y_1 + \frac{y_2}{1+i}$ ; équilibre : TMS $= \frac{1+i}{1+\pi} = 1+r$ ; $\lambda > 0$ par monotonie stricte et $\lambda = \partial V/\partial\Omega$ (utilité marginale de la richesse actualisée). Hausse de $i$ : pivotement de la droite autour de $E$, l'emprunteur perd, le prêteur gagne. Hausse de $\pi$ : pivotement autour de $(\Omega, 0)$, le taux réel baisse et $c_2$ diminue. Avec $u = \sqrt{c_1} + \delta\sqrt{c_2}$ : $c_1 = \frac{\Omega q}{q+\delta^2}$, $c_2 = \frac{\Omega\delta^2}{q(q+\delta^2)}$, seuil prêteur/emprunteur $\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}$, et les signes de 1.6.4–1.6.7.
- **Problème, partie 2** : contrainte coudée en $E$, branches de pentes $-\frac{1+i_p}{1+\pi}$ et $-\frac{1+i_e}{1+\pi}$ ; trois régimes caractérisés par le TMS au coude ; avec $u = \ln c_1 + \delta\ln c_2$ : $c_1 = \frac{\Omega_k}{1+\delta}$ sur la branche $k$, seuils $\delta_p = \frac{y_2}{y_1(1+i_p)}$ et $\delta_e = \frac{y_2}{y_1(1+i_e)}$.
- **Problème, partie 3** : seuil unique $\delta^* = \frac{y_2}{y_1(1+i)}$ ; le type le plus patient prête ; $1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}$ (répartition 1:1), inchangé par $\pi$ ; avec deux fois plus de type 1, $1+i^*$ baisse.
