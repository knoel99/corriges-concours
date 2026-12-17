# X-ENS MP — Physique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3d13ba07ac7e595f8bd7ccb8cd3930c4c42aef2b#diff-f5ef5b785b950d64dee7f5b6ade410c2503d59851af76689d7f4e095be5e5daa) |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Les deux problèmes sont indépendants. Le premier (Q1 à Q20) détermine à quelles énergies les protons du Soleil fusionnent le plus souvent. Le second (Q21 à Q37) compare deux modèles de moteur ditherme pour distinguer rendement maximal et rendement à puissance maximale.

## I – Fusion thermonucléaire au cœur du Soleil

### Q1

#### Solution

Les noyaux et les électrons libres constituent un **plasma**.

### Q2

#### Solution

L’**effet tunnel** permet la traversée d’une barrière de potentiel à une énergie inférieure à sa hauteur.

### Q3

#### Solution

Pour $x>0$, l’équation de Schrödinger stationnaire s’écrit

$$-\frac{\hbar^2}{2m}\psi''+V\psi=E\psi.$$

Posons $\kappa=\sqrt{2m(V-E)}/\hbar$. Des deux solutions exponentielles, seule celle en $e^{-\kappa x}$ reste bornée en $+\infty$. La continuité en zéro fixe son amplitude à $\psi(0)$. Ainsi

$$\boxed{t(x)=\exp\left(-\frac{x\sqrt{2m(V-E)}}{\hbar}\right).}$$

### Q4

#### Solution

Le coefficient de transmission est le rapport du courant de probabilité transmis au courant incident, tous deux comptés vers la droite.

$$\Theta(E)=\frac{j_{\mathrm{tr}}}{j_{\mathrm{inc}}}.$$

Avec l’approximation proposée, $\Theta(E)\simeq e^{-2\kappa L}$. La condition de faible transmission s’écrit donc

$$\boxed{\frac{2L\sqrt{2m(V-E)}}{\hbar}\gg 1.}$$

Dans une barrière finie, les deux exponentielles sont admissibles. Le raccordement de $\psi$ et de $\psi'$ à la seconde interface impose aussi une composante croissante. De plus, $\psi(0)$ inclut l’onde réfléchie. La décroissance calculée sur la marche donne le facteur exponentiel dominant et omet les facteurs de raccordement.

### Q5

#### Solution

Prenons l’énergie potentielle nulle à l’infini et posons $A=e^2/(4\pi\varepsilon_0)$. Les deux charges sont de même signe, d’où

$$\boxed{V(x)=\frac{A}{x}.}$$

C’est une **branche d’hyperbole positive, décroissante et convexe**, asymptote aux deux axes. On y porte le niveau d’énergie $E$.

```text
   V
    ↑     •
    │      •
    │      •
    │       •
    │        ••
    │          ••
  E │· · · · · · •●••
    │             ┆  ••••••
    │             ┆        ••••••••••••••••
    │             ┆
    └─────────────┬─────────────────────────→ x
   0              L
```

### Q6

#### Solution

L’énergie mécanique relative vaut $E$ puisque les protons sont initialement très éloignés. Au point de rebroussement classique, l’énergie cinétique s’annule, donc $V(L)=E$. La zone interdite s’étend de ce point jusqu’au contact à l’origine.

$$\boxed{L=\frac{e^2}{4\pi\varepsilon_0 E}.}$$

### Q7

#### Solution

La substitution (1) donne

$$\ln\Theta(E)\simeq-\frac{2\sqrt{2m}}{\hbar}\int_0^L\sqrt{\frac{A}{x}-E}\,\mathrm dx.$$

Près de zéro, l’intégrande se comporte comme $\sqrt{A/x}$, dont l’intégrale converge. Avec $u=x/L$ et $A=EL$, l’intégrale vaut, d’après (2),

$$
\begin{aligned}
I&=L\sqrt E\int_0^1\sqrt{\frac1u-1}\,\mathrm du\\
&=\frac{\pi A}{2\sqrt E}.
\end{aligned}
$$

Il vient $\ln\Theta(E)\simeq-\pi A\sqrt{2m}/(\hbar\sqrt E)$. Dans le modèle adopté,

$$\boxed{\Theta(E)=\exp\left(-\sqrt{\frac{E_G}{E}}\right)}$$

avec

$$\boxed{E_G=\frac{2\pi^2m}{\hbar^2}\left(\frac{e^2}{4\pi\varepsilon_0}\right)^2.}$$

### Q8

#### Solution

En posant $y=\sqrt{E_G/E}$, on trouve

$$
\begin{aligned}
\Theta'(E)&=\frac{y}{2E}e^{-y}\\
\Theta''(E)&=\frac{y(y-3)}{4E^2}e^{-y}.
\end{aligned}
$$

La courbe **croît de 0 à 1**. Elle part avec une tangente horizontale, passe de convexe à concave au point $I$ d’abscisse $E_G/9$ et d’ordonnée $e^{-3}$, puis tend vers l’asymptote horizontale d’ordonnée 1. Cette dernière limite extrapole la formule au-delà du régime de faible transmission.

Allure d’ensemble de la courbe du modèle.

```text
  Θ
  ↑
1 ├· · · · · · · · · · · · · · · · · · · · ·
  │                            •••••••••••••
  │                   •••••••••
  │              •••••
  │           •••
  │         ••
  │       ••
  │    •••
  ●─────────────────────────────────────────→ E
  0
```

Le second croquis agrandit le début de la courbe pour faire apparaître $I$.

```text
      Θ
 0,25 ↑· · · · · · · · · · · · · · · · · · ••
      │                               •••••
      │                           ••••
      │                       ••••
      │                   ••••
      │               ••••
      │            •••
      │         •••
 0,05 │· · · · I•
      │    ••••┆
      ●••••────┬─────────────────────────────┬─→ E
     0       E_G/9                         E_G/2
```

### Q9

#### Solution

Les deux masses étant égales, $v_G=(v_1+v_2)/2$. On a $v_1=v_G+v/2$ et $v_2=v_G-v/2$. Les termes croisés s’annulent, d’où

$$\boxed{\frac{m_p}{2}(v_1^2+v_2^2)=m_pv_G^2+\frac{m_p}{4}v^2.}$$

Le premier terme est l’énergie de translation de la masse $2m_p$. Le second est l’énergie relative $E=\mu v^2/2$ avec

$$\boxed{\mu=\frac{m_p}{2}.}$$

C’est cette masse qui remplace $m$ dans $E_G$.

### Q10

#### Solution

Les vitesses de deux protons du gaz parfait sont indépendantes. Le produit de leurs facteurs de Boltzmann donne

$$\boxed{P(v_1,v_2)\propto\exp\left[-\frac{m_p(v_1^2+v_2^2)}{2k_BT}\right].}$$

### Q11

#### Solution

La transformation de $(v_G,v)$ en $(v_1,v_2)$ a pour matrice

$$M=\begin{pmatrix}1&1/2\\1&-1/2\end{pmatrix}.$$

Son déterminant vaut $-1$, donc les éléments d’aire sont égaux. D’après Q9, l’exponentielle se factorise en $P^*(v_G,v)=P_G(v_G)P^*(v)$ avec

$$\boxed{P_G(v_G)\propto\exp\left(-\frac{m_pv_G^2}{k_BT}\right)}$$

et

$$\boxed{P^*(v)\propto\exp\left(-\frac{\mu v^2}{2k_BT}\right).}$$

Les deux vitesses sont indépendantes. La vitesse relative suit la **loi gaussienne centrée d’une particule de masse $\mu$ à la température $T$**. Par équipartition, $\mu\langle v^2\rangle/2=k_BT/2$, ce qui donne la variance $k_BT/\mu$.

### Q12

#### Solution

Pour $E>0$, les deux antécédents $v_\pm=\pm\sqrt{2E/\mu}$ donnent des contributions égales. Sur chaque branche, $|\mathrm dv/\mathrm dE|=1/\sqrt{2\mu E}$. Ainsi

$$p(E)=\frac{2P^*(\sqrt{2E/\mu})}{\sqrt{2\mu E}},$$

soit

$$\boxed{p(E)\propto E^{-1/2}\exp\left(-\frac{E}{k_BT}\right).}$$

### Q13

#### Solution

La fraction des paires dans la tranche considérée est $p(E)\,\mathrm dE$. La fréquence de leurs rencontres est proportionnelle à la **vitesse d’approche**, donc à $|v|$ pour une énergie donnée. Chaque rencontre conduit à une fusion avec la probabilité $\Theta(E)$ dans ce modèle. Le produit des trois facteurs donne le nombre de fusions par unité de temps, à une constante près.

### Q14

#### Solution

Le facteur $|v|=\sqrt{2E/\mu}$ compense exactement le facteur $E^{-1/2}$ de Q12. Il reste

$$\boxed{\Gamma(E)=K\exp[-\varphi(E)]}$$

où $K$ est indépendant de $E$ et

$$\boxed{\varphi(E)=\frac{E}{k_BT}+\sqrt{\frac{E_G}{E}}.}$$

### Q15

#### Solution

Aux deux extrémités de l’intervalle $]0,+\infty[$, $\varphi$ tend vers $+\infty$. Sa dérivée

$$\varphi'(E)=\frac{1}{k_BT}-\frac{\sqrt{E_G}}{2E^{3/2}}$$

croît strictement de $-\infty$ à $1/(k_BT)$. Elle s’annule une seule fois, en

$$\boxed{E_0=\left(\frac{E_G(k_BT)^2}{4}\right)^{1/3}.}$$

Ainsi $\varphi$ décroît puis croît, et **$\Gamma$ atteint son unique maximum en $E_0$**.

### Q16

#### Solution

Les deux rapports pertinents sont

$$
\begin{aligned}
\frac{E_0}{k_BT}&=\left(\frac{E_G}{4k_BT}\right)^{1/3}\\
\frac{E_0}{E_G}&=\left(\frac{k_BT}{2E_G}\right)^{2/3}.
\end{aligned}
$$

Lorsque $E_G\gg k_BT$, le premier est grand et le second petit. **L’énergie $E_0$ est très supérieure à $k_BT$ et très inférieure à $E_G$.**

Au cœur du Soleil, $E_0^3\simeq 281{,}25\,\mathrm{keV}^3$. Les cubes de $6{,}55$ et $6{,}6$ valent environ 281,01 et 287,50. La racine est donc légèrement supérieure à 6,55 et s’arrondit, à deux chiffres significatifs, à

$$\boxed{E_0\simeq 6{,}6\,\mathrm{keV}.}$$

### Q17

#### Solution

La condition $\varphi'(E_0)=0$ entraîne $\sqrt{E_G/E_0}=2E_0/(k_BT)$. La somme des deux termes vaut donc

$$
\begin{aligned}
\varphi(E_0)&=\frac{3E_0}{k_BT}\\
&=3\left(\frac{E_G}{4k_BT}\right)^{1/3}.
\end{aligned}
$$

Avec les valeurs solaires,

$$\boxed{\varphi(E_0)\simeq 13.}$$

### Q18

#### Solution

La fonction $\Gamma$ part de zéro avec une tangente horizontale, croît jusqu’à $K e^{-\varphi(E_0)}$, puis décroît vers zéro. À basse énergie, la probabilité de traversée est très faible. À haute énergie, les paires rapides sont rares.

```text
   Γ
    ↑           •●•
    │          • ┆ •
    │         •  ┆  •
    │        •   ┆   •
    │        •   ┆    •
    │       •    ┆     •
    │       •    ┆      •
    │      •     ┆       ••
    │      •     ┆         ••
    │    ••      ┆           •••••
    │••••        ┆                ••••••••••
    ●────────────┬──────────────────────────→ E
   0            E₀
```

Comme $\varphi''(E_0)=3/(2E_0 k_BT)$, un développement au voisinage du maximum donne

$$\frac{\Gamma(E)}{\Gamma(E_0)}\simeq\exp\left[-\frac{3(E-E_0)^2}{4E_0k_BT}\right].$$

L’écart qui réduit cette expression d’un facteur $e$ vérifie

$$\frac{|\Delta E|}{E_0}\simeq\frac{2}{\sqrt3}\sqrt{\frac{k_BT}{E_0}}.$$

Ce rapport tend vers zéro lorsque $E_G/(k_BT)$ tend vers l’infini. **La largeur relative du pic de Gamow devient très petite.**

### Q19

#### Solution

Posons $M=m_1+m_2$ et $v_G=(m_1v_1+m_2v_2)/M$. En substituant $v_1=v_G+m_2v/M$ et $v_2=v_G-m_1v/M$, on obtient

$$\frac{m_1v_1^2+m_2v_2^2}{2}=\frac{Mv_G^2}{2}+\frac{\mu v^2}{2}$$

avec

$$\boxed{\mu=\frac{m_1m_2}{m_1+m_2}.}$$

L’énergie potentielle vaut désormais $Z_1Z_2A/x$, d’où $L=Z_1Z_2A/E$ et

$$\boxed{E_G=\frac{2\pi^2\mu}{\hbar^2}\left(\frac{Z_1Z_2e^2}{4\pi\varepsilon_0}\right)^2.}$$

Le changement de vitesses a pour déterminant $-(m_1+m_2)/M=-1$. La densité conjointe se factorise comme en Q11. La densité de la vitesse du barycentre vaut, à une constante près,

$$P_G(v_G)\propto\exp\left(-\frac{Mv_G^2}{2k_BT}\right).$$

La loi de $v$ reste celle de Q11 avec cette masse réduite. Les dépendances en énergie de $p$, $\Theta$ et $\Gamma$ gardent la même forme. Les expressions de $E_0$ et $\varphi(E_0)$ restent valables avec la nouvelle énergie de Gamow.

### Q20

#### Solution

Le pic étroit de Q18 conduit à retenir, dans le taux intégré sur les énergies, le facteur exponentiel dominant $e^{-\varphi(E_0)}$. Or

$$\varphi(E_0)=\left(\frac{27E_G}{4k_BT}\right)^{1/3}.$$

En identifiant avec l’exponentielle du modèle tridimensionnel, on prévoit $b_i\simeq 27E_{G,i}/(4k_B)$ en kelvins. Dans les rapports, l’unité commune de $10^9\,\mathrm K$ s’élimine. Ainsi

$$\boxed{b_i\propto\mu_i(Z_1Z_2)^2.}$$

On assimile les masses de D et de ${}^3\mathrm{He}$ à $2m_p$ et $3m_p$.

- **Proton et proton.** La masse réduite vaut $m_p/2$ et le produit des numéros atomiques vaut 1. Cette réaction sert de référence.
- **Proton et deutéron.** La masse réduite vaut $2m_p/3$ pour le même produit de charges. On prévoit donc $b_2/b_1\simeq4/3$.
- **Deux noyaux d’hélium 3.** La masse réduite vaut $3m_p/2$ et le produit des numéros atomiques vaut 4. Le rapport prévu est $b_3/b_1\simeq48$.

On en déduit aussi $b_3/b_2\simeq36$. Avec $b_1=38{,}65$, dans l’unité du tableau,

$$
\begin{aligned}
\frac43 b_1&\simeq 51{,}53\\
48 b_1&=1\,855{,}2.
\end{aligned}
$$

La table indique 51,52 et 1 828. **Le modèle reproduit $b_2$ à mieux que 0,1 % et surestime $b_3$ d’environ 1,5 %.** La comparaison porte sur l’exponentielle dominante et laisse indéterminés les préfacteurs $a_i$.

## II – Rendement énergétique d’une machine thermique à sa puissance maximale

### Q21

#### Solution

On compte positivement la chaleur $Q$ reçue de la source chaude et le travail $W$ fourni à l’extérieur. Le rendement est la fraction de l’énergie thermique reçue convertie en travail utile.

$$\boxed{\eta=\frac{W}{Q}.}$$

### Q22

#### Solution

Soit $Q_f$ la chaleur cédée à la source froide, comptée positivement. Sur un cycle, les variations d’énergie interne et d’entropie de la machine sont nulles. Le premier principe et le bilan d’entropie de l’ensemble machine et sources donnent

$$
\begin{aligned}
W&=Q-Q_f\\
S_c&=\frac{Q_f}{T_2}-\frac{Q}{T_1}.
\end{aligned}
$$

Comme $S_c\geq 0$, la chaleur rejetée est au moins $QT_2/T_1$. Le travail maximal à $Q$ fixé est atteint pour un cycle réversible.

$$\boxed{W_{\max}=Q\left(1-\frac{T_2}{T_1}\right)}$$

$$\boxed{\eta_0=1-\frac{T_2}{T_1}.}$$

## Premier modèle – Transfert thermique

### Q23

#### Solution

La puissance thermique $G_{\mathrm{th}}(T_1-T_3)$ est constante. Pendant un cycle, la source solide fournit donc

$$\boxed{Q=G_{\mathrm{th}}\tau(T_1-T_3).}$$

### Q24

#### Solution

Le moteur réversible reçoit $Q$ du fluide à $T_3$ et rejette de la chaleur à $T_2$. Son rendement de Carnot vaut $1-T_2/T_3$. Par suite,

$$\boxed{W=G_{\mathrm{th}}\tau(T_1-T_3)\left(1-\frac{T_2}{T_3}\right).}$$

### Q25

#### Solution

La puissance extraite $\mathcal P=W/\tau$ vaut

$$\mathcal P(T_3)=G_{\mathrm{th}}\left(T_1+T_2-T_3-\frac{T_1T_2}{T_3}\right).$$

Elle est positive entre $T_2$ et $T_1$ et nulle aux deux bornes. Ses dérivées sont

$$
\begin{aligned}
\mathcal P'(T_3)&=G_{\mathrm{th}}\left(\frac{T_1T_2}{T_3^2}-1\right)\\
\mathcal P''(T_3)&=-\frac{2G_{\mathrm{th}}T_1T_2}{T_3^3}.
\end{aligned}
$$

La courbe est **strictement concave, avec un unique maximum intérieur**.

```text
   Puissance
    ↑             •••●••••
    │           ••   ┆    •••
    │         ••     ┆       ••
    │        •       ┆         ••
    │       •        ┆           ••
    │      •         ┆             ••
    │     •          ┆               •
    │    •           ┆                •
    │   •            ┆                 ••
    │   •            ┆                   •
    └──●─────────────┬────────────────────●─→ T₃
      T₂            T₃*                  T₁
```

### Q26

#### Solution

Pour $T_3<T_1$ dans le domaine moteur,

$$\boxed{\eta(T_3)=1-\frac{T_2}{T_3}.}$$

La dérivée $T_2/T_3^2$ est positive et décroissante. Le rendement croît donc de zéro en $T_2$ vers $\eta_0$ en $T_1$, avec une courbe concave.

```text
   η
 η₀ ↑· · · · · · · · · · · · · · · · · •••○
    │                            ••••••
    │                        ••••
    │                   •••••
    │                •••
    │             •••
    │          •••
    │       •••
    │     ••
    │   ••
    └──●──────────────────────────────────┬─→ T₃
      T₂                                 T₁
```

Quand $T_3$ tend vers $T_1$, la puissance thermique reçue tend vers zéro. **Le rendement tend vers celui de Carnot à puissance nulle.** À égalité des températures, pour une durée finie, le quotient $W/Q$ est indéfini puisque les deux énergies sont nulles.

### Q27

#### Solution

D’après Q25, l’annulation de la dérivée impose $(T_3^*)^2=T_1T_2$. La racine positive appartient à l’intervalle moteur et la concavité assure le maximum.

$$\boxed{T_3^*=\sqrt{T_1T_2}.}$$

La puissance correspondante vaut

$$\mathcal P_{\max}=G_{\mathrm{th}}\left(\sqrt{T_1}-\sqrt{T_2}\right)^2.$$

### Q28

#### Solution

En évaluant $1-T_2/T_3$ à la température optimale, on obtient

$$\boxed{\eta_1=1-\sqrt{\frac{T_2}{T_1}}.}$$

### Q29

#### Solution

Puisque $T_2/T_1=1-\eta_0$,

$$\boxed{\eta_1=1-\sqrt{1-\eta_0}.}$$

La dérivée $1/(2\sqrt{1-\eta_0})$ croît de $1/2$ à $+\infty$. La courbe est croissante et convexe, sous la première bissectrice, avec une tangente verticale au point limite $(1,1)$.

```text
   η₁
  1 ↑· · · · · · · · · · · · · · · · · · ·○
    │                                     •
    │                                   ••
    │                                 ••
    │                              •••
    │                          ••••
    │                     •••••
    │                •••••
    │          ••••••
    │   •••••••
    ●•••──────────────────────────────────┬─→ η₀
   0                                      1
```

Au voisinage de zéro, le développement de la racine donne

$$\eta_1=\frac{\eta_0}{2}+\frac{\eta_0^2}{8}+O(\eta_0^3).$$

En particulier, **$\eta_1\sim\eta_0/2$** lorsque $\eta_0$ tend vers zéro.

## Deuxième modèle – Création d’entropie

### Q30

#### Solution

La loi $S_c=\Sigma/\tau$ fait décroître l’entropie créée **par cycle** quand on ralentit le fonctionnement. Elle tend vers zéro dans la limite des cycles infiniment lents. Le second principe impose

$$\boxed{\Sigma\geq 0.}$$

L’unité de $\Sigma$ est $\mathrm{J\,s\,K^{-1}}$. Pour $\Sigma>0$, la divergence prédite aux temps très courts indique une limite du modèle.

### Q31

#### Solution

Le bilan d’entropie de Q22 donne $Q_f=T_2(Q/T_1+\Sigma/\tau)$. En retranchant cette chaleur de $Q$, on trouve

$$\boxed{W=Q\left(1-\frac{T_2}{T_1}\right)-\frac{T_2\Sigma}{\tau}.}$$

La création d’entropie réduit le travail disponible de $T_2S_c$.

### Q32

#### Solution

À $Q$ fixé, pour $\Sigma>0$ et $T_1>T_2$,

$$
\begin{aligned}
\mathcal P(\tau)&=\frac{Q\eta_0}{\tau}-\frac{T_2\Sigma}{\tau^2}\\
\mathcal P'(\tau)&=\frac{2T_2\Sigma-Q\eta_0\tau}{\tau^3}.
\end{aligned}
$$

La dérivée passe du signe positif au signe négatif en

$$\boxed{\tau_2=\frac{2T_2\Sigma}{Q\eta_0}.}$$

Cette durée est le double du seuil $T_2\Sigma/(Q\eta_0)$ au-delà duquel le travail est positif. Le maximum est donc bien dans le domaine moteur. Si $\Sigma=0$, la puissance décroît en $1/\tau$ sans maximum à durée finie.

### Q33

#### Solution

À l’optimum, la perte $T_2\Sigma/\tau_2$ vaut $Q\eta_0/2$. Il reste la moitié du travail réversible, donc

$$\boxed{\eta_2=\frac{\eta_0}{2}.}$$

## Discussion

### Q34

#### Solution

De $1-\eta_0=(1-\eta_1)^2$ et de Q33, on déduit

$$\boxed{\eta_1-\eta_2=\frac{\eta_1^2}{2}.}$$

À puissance maximale, le premier modèle donne donc le rendement le plus élevé pour des sources de températures distinctes. Les deux prédictions coïncident au premier ordre lorsque $\eta_0\ll 1$, c’est-à-dire lorsque les températures sont proches en valeur relative.

Pour l’ensemble du dispositif, Q22 donne $T_2 S_c=Q(\eta_0-\eta)$. Aux deux optima, $S_c/(Q/T_1)$ tend donc vers zéro. Il s’agit d’une **faible irréversibilité** à l’échelle de l’entropie reçue.

### Q35

#### Solution

Le moteur entre $T_3$ et $T_2$ est réversible. Seul le passage de la chaleur $Q$ du solide au fluide crée de l’entropie.

$$S_c=Q\left(\frac1{T_3}-\frac1{T_1}\right).$$

En remplaçant $T_3$ par $T_1-Q/(G_{\mathrm{th}}\tau)$, il vient

$$\boxed{S_c=\frac{Q^2}{G_{\mathrm{th}}\tau T_1^2}\left(1-\frac{Q}{G_{\mathrm{th}}\tau T_1}\right)^{-1}.}$$

À $Q$ fixé, si $Q/(G_{\mathrm{th}}\tau T_1)\ll1$, l’écart de température à l’interface est faible devant $T_1$. Alors

$$\boxed{S_c\simeq\frac{Q^2}{G_{\mathrm{th}}T_1^2}\frac1{\tau}.}$$

On retrouve le deuxième modèle avec $\Sigma=Q^2/(G_{\mathrm{th}}T_1^2)$. À l’optimum du premier, le petit paramètre vaut $1-T_3^*/T_1$, soit $\eta_1$. Cela explique l’accord de Q34 pour des sources proches.

### Q36

#### Solution

Si le combustible coûte $c$ par unité d’énergie thermique et si la construction amortie et le fonctionnement coûtent $F$ par unité de temps, le coût par unité d’énergie utile est

$$C=\frac{c}{\eta}+\frac{F}{\mathcal P}.$$

Si le combustible domine, on cherche à **maximiser le rendement** pour réduire la chaleur à fournir pour un travail donné. Si les coûts de construction et de fonctionnement dominent, on cherche à **maximiser la puissance** pour répartir ces coûts sur davantage d’énergie produite pendant la même durée.

### Q37

#### Solution

Pour Sizewell B, $T_2/T_1=288/581$, soit un peu moins de $1/2$. Les expressions de Q22, Q28 et Q33 donnent

$$
\begin{aligned}
\eta_0&\simeq 0{,}504\\
\eta_1&\simeq 0{,}296\\
\eta_2&\simeq 0{,}252.
\end{aligned}
$$

Le rendement observé de 36 % **reste sous la borne de Carnot et dépasse les deux rendements calculés à puissance maximale**. Dans le premier modèle, il correspondrait à $T_3=T_2/(1-\eta)$, soit $450\,\mathrm K$, contre environ $409\,\mathrm K$ à puissance maximale. On serait sur la branche où augmenter le rendement réduit la puissance. Le seul rendement mesuré ne permet pas de situer l’optimum de la centrale réelle.

## Bilan

La fusion solaire se concentre autour de **quelques keV**. La probabilité de traverser la barrière y reste faible, mais les paires de plus haute énergie deviennent trop rares.

Dans les deux modèles de moteur, **la puissance maximale est obtenue au prix d’une perte de rendement**. Pour des sources proches, le rendement optimal en puissance vaut au premier ordre la moitié du rendement de Carnot. Le calcul de l’entropie créée à l’interface explique cet accord.
