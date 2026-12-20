# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5c2da2f34852fc77867b60bd60024451f936211e#diff-0607a16c082227e57e941eb99a1962aacac72401558867cb126459e735a87fbb) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2025/ens-paris-saclay/ens-paris-saclay_economie-gestion-option-1_analyse-microeconomique_2025/guide.md) |

## Présentation du sujet

Épreuve d'analyse microéconomique du concours ENS Paris-Saclay, filière économie-gestion option 1 (ENSAI civil, INSEE attaché statisticien), session 2025 (lundi 14 avril 2025, 8 h 30 – 12 h 30, durée 4 h, **calculatrices non autorisées**). Le sujet comporte deux parties indépendantes, pour **36 questions** au total :

- **Exercice (Q1–Q3)** : équilibre général d'une petite économie à deux consommateurs, deux firmes, deux biens de consommation et un seul facteur de production (numéraire de prix $w = 1$). Technologies linéaires lues dans l'énoncé $y_1 = \frac{2}{5}x_1$ et $y_2 = \frac{1}{4}x_2$ ; dotations en facteur (40 et 80 unités) ; titres de propriété (60 %/30 % pour l'agent 1, 40 %/70 % pour l'agent 2) ; utilités log-linéaires $u_1 = 2\ln y_{11} + \ln y_{21}$, $u_2 = \ln y_{12} + 2\ln y_{22}$. Questions courtes et calculatoires : prix d'équilibre (profit nul), demandes (Cobb–Douglas), quantités offertes et demandes en facteur.
- **Problème (Q1.1–Q3.1.4, trois parties)** : choix intertemporel sur deux périodes (consommations $(c_1,c_2)$, épargne $s$, taux nominal $i$, inflation anticipée $\pi < i$, prix $p_1 = 1$, $p_2 = 1+\pi$).
  Partie 1 : taux unique, utilité générale puis $u = \sqrt{c_1} + \delta\sqrt{c_2}$ (demandes marshalliennes, effets de $i$, $\pi$, $\delta$ et $y_2$).
  Partie 2 : taux prêteur $i_p$ et emprunteur $i_e$ distincts, contrainte budgétaire coudée, trois régimes.
  Partie 3 : équilibre du marché du crédit entre deux types d'agents d'utilité $\ln c_1 + \delta_i\ln c_2$.

**Notions du programme mobilisées** : équilibre général et condition de profit nul ; préférences log-linéaires (Cobb–Douglas) ; contrainte budgétaire intertemporelle en valeur actualisée, taux d'intérêt réel, TMS, préférence pour le présent (facteur d'actualisation $\delta$) ; effets de substitution et de revenu d'une variation de taux ; demandes marshalliennes ; contrainte budgétaire coudée ; équilibre sur le marché du crédit.

**Difficulté et gestion du temps** : 4 h pour deux parties indépendantes, dont 30 à 40 min pour l'exercice et le reste pour le problème et la relecture. Dans le problème, les questions de méthode (1.1, 1.2, 1.3, 2.2, 2.3) structurent les suivantes ; les calculs explicites (1.6.2, 1.6.3, 2.4, 3.1.2) réutilisent ces méthodes. **Questions à ne pas manquer** : Q1–Q3 (exercice), Q1.1 (contrainte intertemporelle), Q1.2.3 (TMS = 1+r), Q1.6.2–1.6.3 (demandes et seuil), Q2.2 et Q2.4 (contrainte coudée), Q3.1.2 (taux d'équilibre). Les représentations graphiques (1.3, 1.5, 2.2, 2.3.1) se préparent au brouillon : points remarquables, pentes, tangence.

**Lecture de l'énoncé** — Les coefficients de $x_1$ et $x_2$ sont respectivement $2/5$ et $1/4$ (page 2). La seconde utilité, imprimée $u_1$ dans le sujet, est notée $u_2$. Les schémas sont accompagnés des coordonnées et des pentes utiles.

## Exercice — Équilibre général d'une économie à deux biens et un facteur

**Rappel de cours** — Pour une technologie $y=ax$, le profit $(pa-w)x$ est majoré sur $x\geq 0$ si et seulement si $pa\leq w$. Si $pa<w$, seule la production nulle est optimale. Une production strictement positive exige donc $pa=w$.

Pour des préférences $u = a\ln y_1 + b\ln y_2$, les demandes sont $y_1 = \frac{a}{a+b}\frac{m}{p_1}$, $y_2 = \frac{b}{a+b}\frac{m}{p_2}$ (Cobb–Douglas : part fixe du budget consacrée à chaque bien).

### Q1
> [!INDICATION]
> Quelles sont les technologies des deux firmes et que vaut le prix du facteur (numéraire) ? Que vaut le profit d'une firme de technologie linéaire $y = ax$ quand son prix $p$ diffère de $w/a$ ?

> [!INDICATION]
> Écrire le programme de chaque firme. À quelles conditions le profit est-il majoré ? Quand une production positive est-elle optimale ? Conclure sur les prix d'équilibre.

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

> [!METHODE]
> En concurrence parfaite, une firme à rendements constants qui produit effectivement vend au coût unitaire. À ce prix, toutes les quantités lui procurent le même profit nul.

### Q2
> [!INDICATION]
> Quel est le revenu de chaque consommateur ? Penser aux dividendes : que valent les profits des firmes à l'équilibre, et donc les dividendes quelle que soit la répartition des titres ?

> [!INDICATION]
> Reconnaître des préférences de type Cobb–Douglas (log-linéaire) : quelles sont les demandes de chaque bien en fonction du revenu et des prix ?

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

> [!PIEGE]
> Pour chaque consommateur, le premier indice désigne le bien et le second le consommateur. Les parts de propriété n'affectent pas les revenus puisque les deux profits sont nuls.

### Q3
> [!INDICATION]
> À rendements constants, quelle est la quantité offerte de chaque bien à l'équilibre ? (penser à l'équilibre du marché du bien)

> [!INDICATION]
> Relier la quantité produite et le facteur utilisé par la technologie de chaque firme ; conclure en vérifiant que le marché du facteur est soldé (loi de Walras).

#### Solution
Les quantités offertes sont égales aux quantités demandées (à rendements constants, l'offre s'ajuste à la demande) :

$$\boxed{y_1 = y_{11} + y_{12} = \frac{64}{3}}$$

$$\boxed{y_2 = y_{21} + y_{22} = \frac{50}{3}}$$

Les demandes en facteur se déduisent des technologies par $x_1 = \frac{5}{2}y_1$ et $x_2 = 4y_2$.

$$\boxed{x_1 = \frac{5}{2}\cdot\frac{64}{3} = \frac{160}{3} \approx 53{,}33}$$

$$\boxed{x_2 = 4\cdot\frac{50}{3} = \frac{200}{3} \approx 66{,}67}$$

Vérification : $x_1 + x_2 = \frac{360}{3} = 120 = 40 + 80$ : le marché du facteur est exactement soldé.

> [!METHODE]
> Dans une économie à rendements constants, le prix est fixé par le coût, la quantité par la demande, et le marché du facteur se solde automatiquement (Walras) : le vérifier en sommant les demandes en facteur.

## Problème — Partie 1 : choix intertemporel à taux unique (1.1 – 1.6)

**Rappel de cours** : sur deux périodes, les contraintes $c_1 + s = y_1$ et $p_2 c_2 = y_2 + (1+i)s$ se combinent en une contrainte intertemporelle unique, écrite en valeur actualisée (référence période 1) : $c_1 + q\,c_2 = \Omega$ avec $q = \frac{p_2}{1+i}$ et $\Omega = y_1 + \frac{y_2}{1+i}$.

Ici $p_2 = 1+\pi$, donc $q = \frac{1+\pi}{1+i}$. Le facteur de rendement réel est $1+r = \frac{1+i}{1+\pi} > 1$ (car $\pi < i$). À l'optimum intérieur, la courbe d'indifférence est tangente à la droite budgétaire. Le TMS est égal à la valeur absolue de leur pente commune.

### Q1.1
> [!INDICATION]
> Quelles sont les deux contraintes de période (consommation + épargne = revenu ; richesse de période 2 = revenu + épargne rémunérée) ?

> [!INDICATION]
> Éliminer $s$ entre les deux égalités, puis diviser par $(1+i)$ pour exprimer la contrainte en prenant la période 1 comme référence. Que devient le membre de droite ?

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
> [!INDICATION]
> Interpréter chaque membre de la contrainte obtenue : que représente $\Omega$ ? Quelle est la pente de la droite dans le plan $(c_1,c_2)$ et quel taux économique y reconnaît-on ?

#### Solution
La contrainte budgétaire intertemporelle exprime que la valeur actualisée (en unités de bien de période 1, numéraire puisque $p_1 = 1$) de la consommation sur les deux périodes égale la valeur actualisée des revenus. $\Omega = y_1 + \frac{y_2}{1+i}$ est la **richesse intertemporelle** (somme des revenus actualisés).

Dans le plan $(c_1, c_2)$, c'est une droite de pente $-\frac{1+i}{1+\pi} = -(1+r)$, passant par $(\Omega, 0)$ et $\left(0,\, \Omega\frac{1+i}{1+\pi}\right)$. Le **taux d'intérêt réel** est $r=\frac{i-\pi}{1+\pi}>0$ et le facteur de rendement réel vaut $1+r$.

### Q1.1.2
> [!INDICATION]
> Écrire le programme du consommateur : fonction à maximiser, variables, contrainte, positivités.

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
> [!INDICATION]
> Former le lagrangien avec le multiplicateur $\gamma \geq 0$ associé à la contrainte budgétaire intertemporelle. Quelles sont les trois conditions du premier ordre ?

> [!INDICATION]
> Éliminer $\gamma$ entre les deux premières conditions. Quel ratio obtient-on ? Que permet d'affirmer la concavité ?

#### Solution
Avec le multiplicateur $\gamma\geq 0$, le lagrangien s'écrit $\mathcal{L} = u(c_1,c_2) + \gamma\,(\Omega - c_1 - q c_2)$. À l'optimum intérieur, les conditions du premier ordre sont les suivantes.

$$u_1'(c_1,c_2) = \gamma$$

$$u_2'(c_1,c_2) = \gamma q$$

$$c_1 + q c_2 = \Omega$$

En éliminant $\gamma>0$ (Q1.2.1), on obtient $\frac{u_1'}{u_2'} = \frac{1}{q}$. La concavité de $u$ sur le segment budgétaire rend ces conditions suffisantes. La stricte concavité garantirait l'unicité, mais l'énoncé ne suppose que la concavité.

### Q1.2.1
> [!INDICATION]
> Supposer $\gamma=0$. Que vaudraient les deux utilités marginales ? Pour une utilité concave, que signifierait un tel point en l'absence de contrainte ?

#### Solution
C'est l'axiome de **non-satiété locale**, satisfait en particulier si les préférences sont strictement croissantes. Si $\gamma = 0$, les deux utilités marginales seraient nulles. Par concavité, le plan tangent à $u$ en ce point serait horizontal et majorerait $u$ partout. Aucun panier voisin ne pourrait donc procurer plus d'utilité, en contradiction avec la non-satiété. Ainsi $\gamma>0$.

> [!METHODE]
> Une contrainte saturée peut avoir un multiplicateur nul. Ici, la concavité et la non-satiété excluent cette possibilité. Une croissance au sens large autoriserait un palier de satiété.

### Q1.2.2
> [!INDICATION]
> À prix fixés, que mesure la variation de l'utilité maximale si le budget augmente légèrement ? Dans quelle unité la richesse est-elle exprimée ici ?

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
> [!INDICATION]
> Former le rapport des deux utilités marginales à partir de Q1.2. Quelle quantité de $c_2$ une unité de $c_1$ épargnée permet-elle d'acheter ?

#### Solution
L'équilibre est caractérisé par l'égalité entre deux ratios :

$$\boxed{\frac{u_1'(c_1^*, c_2^*)}{u_2'(c_1^*, c_2^*)} = \frac{1+i}{1+\pi}}$$

Le rapport de droite vaut $1/q=1+r$.

Le taux marginal de substitution (TMS) mesure, à la marge, la quantité de $c_2$ nécessaire pour compenser la perte d'une unité de $c_1$ à utilité constante. À l'optimum intérieur, il égale le taux d'échange du marché. Une unité de $c_1$ épargnée rapporte $(1+i)$ unités monétaires, qui achètent $\frac{1+i}{1+\pi}$ unités de $c_2$ en période 2.

### Q1.2.4
> [!INDICATION]
> « Préférence pour le présent » : que vaut la comparaison de $u_1'$ et $u_2'$ lorsque $c_1 = c_2$ ? Que vaut alors le TMS sur la diagonale du plan $(c_1,c_2)$ ?

#### Solution
La préférence pour le présent se manifeste par $u_1'(c,c) > u_2'(c,c)$ pour tout $c>0$. Sur la diagonale $c_1 = c_2$, le TMS est strictement supérieur à 1 (la courbe d'indifférence y est plus pentue que la droite de pente $-1$). Le consommateur valorise davantage une unité de consommation présente qu'une unité de consommation future.

### Q1.3
> [!INDICATION]
> Tracer la droite budgétaire dans le plan $(c_1,c_2)$ : quelles sont ses deux intersections avec les axes ? Le point de dotation $E = (y_1, y_2/(1+\pi))$ appartient-il à la droite ?

> [!INDICATION]
> Où se situe l'équilibre $M$ ? Quelles coordonnées (même implicites) pour les points remarquables $A$, $B$, $E$, $M$ ?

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
> [!INDICATION]
> Relire le graphique : que signifie la tangence en $M$ pour le TMS et la pente de la droite (cf. 1.2.3) ?

#### Solution
$M$ appartient à la plus haute courbe d'indifférence atteignable. Sa pente $-u_1'/u_2'$ y est égale à celle de la droite budgétaire, soit $-(1+i)/(1+\pi)$. Le TMS est donc la **valeur absolue** de cette pente, $1+r$ (Q1.2.3). Si $u$ est strictement concave, tout autre point du budget donne une utilité plus faible.

### Q1.3.2
> [!INDICATION]
> Exprimer $s$ en fonction de $c_1$ et $y_1$. De quel côté du point de dotation $E$ se situe un prêteur ? un emprunteur ?

#### Solution
L'épargne vaut $s = y_1 - c_1$. À gauche de $E$, le consommateur est **prêteur**. À droite, il est **emprunteur**. En $E$, il ne prête ni n'emprunte.

Pour déterminer le côté choisi, posons $R=(1+i)/(1+\pi)$. Sur le segment budgétaire, une hausse marginale de $c_1$ coûte $R$ unités de $c_2$ par unité de $c_1$. La dérivée de l'utilité le long du segment en $E$ vaut

$$u_1'(E)-R u_2'(E)=u_2'(E)\bigl(\mathrm{TMS}(E)-R\bigr).$$

Par concavité, avec $u_2'(E)>0$, on en déduit les trois cas.

- Si $\mathrm{TMS}(E)<R$, la courbe d'indifférence est moins pentue que le budget en $E$. L'optimum vérifie $c_1^*<y_1$ et $s>0$.
- Si $\mathrm{TMS}(E)>R$, elle est plus pentue. L'optimum vérifie $c_1^*>y_1$ et $s<0$.
- Si $\mathrm{TMS}(E)=R$, $E$ est optimal ($s=0$). La stricte concavité exclurait tout autre optimum.

> [!METHODE]
> À inflation donnée, une variation du taux d'intérêt fait pivoter la droite budgétaire autour du point de dotation. Comparer la pente en valeur absolue au TMS en ce point permet d'identifier le sens de l'échange.

### Q1.4
> [!INDICATION]
> Une hausse de $i$ change-t-elle le point de dotation $E$ ? Autour de quel point la droite pivote-t-elle, et dans quel sens (pente, intersections avec les axes) ?

> [!INDICATION]
> Pour un emprunteur ($c_1^* > y_1$), la nouvelle droite est-elle au-dessus ou au-dessous de l'ancienne sur la partie droite de $E$ ? Et pour un prêteur ? En déduire qui gagne/perd, puis décomposer en effet de substitution et effet de revenu.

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

> [!PIEGE]
> Les conclusions sur l'épargne supposent ici des biens normaux. Même sous cette hypothèse, les effets de substitution et de revenu s'opposent sur la consommation présente du prêteur.

### Q1.5
> [!INDICATION]
> Une hausse de $\pi$ change-t-elle $\Omega$ ? Autour de quel point la droite pivote-t-elle, et comment évoluent la pente, l'ordonnée à l'origine et le point de dotation $E$ ? Quel taux économique baisse ?

> [!INDICATION]
> Comparer les deux ensembles budgétaires, puis distinguer substitution et revenu. Pour signer l'effet de revenu sur chaque consommation, quelle hypothèse faut-il ajouter ?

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
> [!INDICATION]
> Former le lagrangien avec $u = \sqrt{c_1} + \delta\sqrt{c_2}$ ; écrire les deux conditions du premier ordre (dérivées partielles de la racine) et éliminer $\gamma$.

#### Solution
Programme : $\max\ \sqrt{c_1} + \delta\sqrt{c_2}$ sous la contrainte $c_1 + q c_2 = \Omega$. L'utilité est strictement concave et chaque utilité marginale tend vers l'infini quand la consommation correspondante tend vers zéro. L'optimum est donc unique et intérieur. Les conditions du premier ordre donnent

$$\frac{1}{2\sqrt{c_1}} = \gamma$$

$$\frac{\delta}{2\sqrt{c_2}} = \gamma q$$

d'où $\frac{\sqrt{c_2}}{\delta\sqrt{c_1}} = \frac{1}{q}$, soit $c_2 = \frac{\delta^2}{q^2}c_1$. En reportant dans la contrainte : $c_1\left(1 + \frac{\delta^2}{q}\right) = \Omega$.

### Q1.6.1
> [!INDICATION]
> Dans $u = \sqrt{c_1} + \delta\sqrt{c_2}$, quel rôle joue $\delta$ ? Que mesure $\rho$ défini par $\delta = 1/(1+\rho)$ ?

#### Solution
$\delta \in \,]0,1[$ est le **facteur d'actualisation** : il mesure la patience de l'individu. La préférence pour le présent correspond à $\delta < 1$ ; le taux de préférence pour le présent $\rho$ est défini par $\delta = \frac{1}{1+\rho}$.

### Q1.6.2
> [!INDICATION]
> Reporter $c_2 = \frac{\delta^2}{q^2}c_1$ dans la contrainte, puis rétablir $q=(1+\pi)/(1+i)$. Pour l'épargne, quel revenu faut-il connaître en plus de $\Omega$ ?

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

> [!METHODE]
> L'utilité est une somme pondérée de deux racines carrées. Les deux utilités marginales dépendent des quantités consommées. Pour lire le signe de $s=y_1-c_1$, faire apparaître les deux revenus dans son numérateur.

### Q1.6.3
> [!INDICATION]
> Quels termes du numérateur déterminent le signe de $s$ ? Isoler $\delta$ et vérifier si le seuil appartient à l'intervalle admissible.

#### Solution
D'après l'expression de $s$ : $s > 0 \iff \delta^2 y_1(1+i)^2 > (1+\pi)y_2 \iff \delta > \delta^*$, avec :

$$\boxed{\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}}$$

- Si $\delta > \delta^*$, le consommateur **prête** ($s > 0$).
- Si $\delta < \delta^*$, il **emprunte** ($s < 0$).
- Si $\delta = \delta^*$, alors $s = 0$ et $c_1 = y_1$.

Si $\delta^*\geq 1$, toutes les valeurs admissibles de $\delta$ conduisent donc à l'emprunt.

### Q1.6.4
> [!INDICATION]
> Quand $i$ varie, $q$ **et** $\Omega = y_1 + y_2/(1+i)$ varient.
> Utiliser $\Omega = y_1 + y_2 q/(1+\pi)$ pour exprimer les deux consommations en fonction de $q$ seul. Dériver puis conclure avec le signe de $dq/di$.

#### Solution
Posons $q = \frac{1+\pi}{1+i}$ (qui décroît quand $i$ croît) et écrivons $\Omega = y_1 + \frac{y_2 q}{1+\pi}$. Alors $c_1(q) = \frac{q y_1 + \frac{y_2}{1+\pi}q^2}{q+\delta^2}$, d'où :

$$\frac{dc_1}{dq} = \frac{y_1\delta^2 + \frac{y_2}{1+\pi}(q^2 + 2q\delta^2)}{(q+\delta^2)^2} > 0$$

Comme $\frac{dq}{di} < 0$, $c_1$ **diminue** quand $i$ augmente. Pour la seconde période, on peut écrire

$$c_2 = \frac{\delta^2}{q+\delta^2}\left(\frac{y_1}{q}+\frac{y_2}{1+\pi}\right).$$

Les deux facteurs sont positifs et strictement décroissants en $q$. Donc $c_2$ **augmente** quand $i$ augmente. Enfin $s = y_1 - c_1$ augmente.

$$\boxed{i \uparrow \ \Longrightarrow\ c_1 \downarrow,\quad c_2 \uparrow,\quad s \uparrow}$$

> [!PIEGE]
> Ici $\Omega$ dépend de $i$ : ne pas dériver comme si $\Omega$ était constant (ce serait l'erreur de croire que seule la pente change).

### Q1.6.5
> [!INDICATION]
> Dans quel sens varie $\delta$ quand la préférence pour le présent augmente ? À $q$ et $\Omega$ fixés, dériver la demande présente, puis utiliser le budget pour la demande future.

#### Solution
$\frac{dc_1}{d\delta} = -\frac{2\delta\left(q y_1 + \frac{y_2}{1+\pi}q^2\right)}{(q+\delta^2)^2} < 0$ et le budget donne $\frac{dc_2}{d\delta} = -\frac{1}{q}\frac{dc_1}{d\delta}>0$.

Quand $\delta$ diminue (préférence pour le présent plus forte), $c_1$ augmente, $c_2$ diminue, et $s = y_1 - c_1$ diminue.

$$\boxed{\delta \downarrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

### Q1.6.6
> [!INDICATION]
> Quand $y_2$ augmente, de combien $\Omega$ augmente-t-il ? $c_1$ et $c_2$ sont-ils des biens normaux ici ? Dans quel sens varie $s = y_1 - c_1$ ?

#### Solution
$\frac{d\Omega}{dy_2} = \frac{1}{1+i} > 0$, et $c_1$, $c_2$ sont croissantes en $\Omega$ (biens normaux) :

$$\frac{dc_1}{dy_2} = \frac{q}{(q+\delta^2)(1+i)} > 0$$

$$\frac{dc_2}{dy_2} = \frac{\delta^2}{q(q+\delta^2)(1+i)} > 0$$

Donc $c_1$ et $c_2$ augmentent, et $s = y_1 - c_1$ diminue. Le consommateur réduit son prêt ou accroît son emprunt. Il peut aussi passer de prêteur à emprunteur.

$$\boxed{y_2 \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \uparrow,\quad s \downarrow}$$

### Q1.6.7
> [!INDICATION]
> Quand $\pi$ augmente, $\Omega$ est-il fixe ? Dériver $c_1 = \Omega q/(q+\delta^2)$ et $c_2 = \Omega\delta^2/[q(q+\delta^2)]$ par rapport à $q$ et conclure.

#### Solution
$\pi$ agit seulement par $q$ ($\Omega$ ne dépend pas de $\pi$) : $\frac{dc_1}{dq} = \frac{\Omega\delta^2}{(q+\delta^2)^2} > 0$ et $\frac{dc_2}{dq} = -\frac{\Omega\delta^2(2q+\delta^2)}{q^2(q+\delta^2)^2} < 0$.

$$\boxed{\pi \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

Cohérent avec Q1.5 : le taux réel baisse et la consommation de seconde période est relativement plus chère.

#### Compléments de cours — Partie 1 (choix intertemporel à taux unique)

**Contrainte intertemporelle.** Les deux contraintes de période $c_1 + s = y_1$ et $(1+\pi)c_2 = y_2 + (1+i)s$ se combinent en $c_1 + q c_2 = \Omega$.

On a $q = \frac{1+\pi}{1+i}$ (prix relatif de $c_2$ en unités de $c_1$) et $\Omega = y_1 + \frac{y_2}{1+i}$ (richesse actualisée).

Le taux d'intérêt réel est $r = \frac{i-\pi}{1+\pi}$. L'hypothèse $\pi<i$ garantit $r>0$. La droite budgétaire passe par le point de dotation $E = (y_1, y_2/(1+\pi))$ et par $(\Omega, 0)$.

**Optimum.** Tangence : $\frac{u_1'}{u_2'} = \frac{1}{q} = 1+r$. Le multiplicateur $\gamma = \partial V/\partial\Omega > 0$ (concavité et non-satiété) est l'utilité marginale de la richesse actualisée. Prêt/emprunt selon la position de l'optimum par rapport au point de dotation $E$.

**Variations de taux.** Hausse de $i$ : pivotement autour de $E$ (localement, l'emprunteur perd et le prêteur gagne). Hausse de $\pi$ : pivotement autour de $(\Omega, 0)$ ($\Omega$ fixe), le taux réel baisse, l'ensemble budgétaire se rétrécit.

**Utilité $\sqrt{c_1} + \delta\sqrt{c_2}$.** Demandes $c_1 = \frac{\Omega q}{q+\delta^2}$, $c_2 = \frac{\Omega\delta^2}{q(q+\delta^2)}$, $s = y_1 - c_1$ ; seuil $\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}$.

Les variations sont $i\uparrow \Rightarrow (c_1\downarrow, c_2\uparrow, s\uparrow)$ ; $\delta\downarrow \Rightarrow (c_1\uparrow, c_2\downarrow, s\downarrow)$ ; $y_2\uparrow \Rightarrow (c_1\uparrow, c_2\uparrow, s\downarrow)$ ; $\pi\uparrow \Rightarrow (c_1\uparrow, c_2\downarrow, s\downarrow)$.

## Problème — Partie 2 : taux prêteur et emprunteur distincts (2.1 – 2.4)

**Rappel de cours** : quand le taux débiteur $i_e$ dépasse le taux créditeur $i_p$, la contrainte budgétaire intertemporelle est une droite **coudée** au point de dotation $E$ : branche de gauche (prêt, pente $-\frac{1+i_p}{1+\pi}$) et branche de droite (emprunt, pente $-\frac{1+i_e}{1+\pi}$, plus raide). Pour des consommations strictement positives, l'optimum est une tangence sur l'une des branches ou le coude.

### Q2.1
> [!INDICATION]
> D'où vient, dans la pratique, un écart entre taux créditeur et taux débiteur ? (intermédiation, risque, information, coûts)

#### Solution
Oui, ce différentiel est réaliste. Il traduit la **marge d'intermédiation** des établissements de crédit (coûts de collecte de l'épargne, de gestion des comptes, de réglementation prudentielle), la **prime de risque de défaut** (remboursement incertain), les **asymétries d'information** entre prêteur et emprunteur (sélection adverse, aléa moral), ainsi que les coûts de garantie et de recouvrement. L'intermédiaire rémunère l'épargne au taux $i_p$ et prête aux emprunteurs au taux $i_e>i_p$. Sa marge brute par unité prêtée est donc $i_e-i_p>0$.

### Q2.2
> [!INDICATION]
> Écrire la contrainte de période 2 dans les deux cas : $s \geq 0$ (rémunération à $i_p$) et $s \leq 0$ (coût $i_e$). Les ramener à la référence période 1 en divisant par $(1+i_k)$.

> [!INDICATION]
> Montrer que les deux droites passent par le point de dotation $E = (y_1, y_2/(1+\pi))$ ; comparer leurs pentes ($i_e > i_p$) et leurs intersections avec les axes. Décrire le graphique (coude en $E$).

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
> [!INDICATION]
> Quels intervalles de valeurs de $c_1$ correspondent aux deux branches ? Quels points faut-il examiner en plus des points de tangence ?

#### Solution
Le programme s'écrit $\max\ u(c_1,c_2)$ sous la contrainte coudée de Q2.2. La résolution consiste à résoudre le problème sur chaque branche (avec le taux correspondant) et à comparer les utilités des candidats recevables, y compris le point de coude $E$ : l'optimum est le candidat de plus haute utilité.

### Q2.3.1
> [!INDICATION]
> Où la plus haute courbe d'indifférence accessible peut-elle rencontrer la frontière budgétaire ? Penser aussi au point où la pente change.

> [!INDICATION]
> Analytiquement, quelle condition de signe sur $s$ rend le candidat d'une branche recevable ?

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
> [!INDICATION]
> Quel est le point remarquable du graphique où comparer les pentes ? Évaluer le TMS en ce point $E$.

> [!INDICATION]
> Comparer ce TMS aux valeurs absolues des deux pentes ($\frac{1+i_p}{1+\pi}$ et $\frac{1+i_e}{1+\pi}$). Que se passe-t-il en cas d'égalité ?

#### Solution
Au point de dotation $E = \left(y_1, \frac{y_2}{1+\pi}\right)$, on a $F_k'(y_1)=u_2'(E)\bigl(\mathrm{TMS}(E)-R_k\bigr)$. Comme $u_2'(E)>0$ et $R_p<R_e$, on obtient la classification suivante.

- Si $\mathrm{TMS}(E)>R_e$, les deux dérivées sont positives. L'utilité augmente en allant vers la droite au voisinage de $E$. L'individu **emprunte**.
- Si $\mathrm{TMS}(E)<R_p$, les deux dérivées sont négatives. L'utilité augmente en allant vers la gauche au voisinage de $E$. L'individu **prête**.
- Si $R_p\leq\mathrm{TMS}(E)\leq R_e$, le **coude est optimal** ($s=0$). Si $R_p<\mathrm{TMS}(E)<R_e$, les deux dérivées sont de signes strictement opposés et $E$ est l'unique optimum. En cas d'égalité avec une borne, d'autres optima sur la branche correspondante restent possibles si l'utilité y est constante sur un segment issu de $E$.

> [!METHODE]
> Au coude, le TMS se compare aux valeurs absolues des pentes. L'intervalle pour lequel le coude est optimal inclut les deux bornes.

### Q2.4
> [!INDICATION]
> Avec $u = \ln c_1 + \delta\ln c_2$, écrire les CPO sur une branche de taux $i_k$ : que vaut $\frac{u_1'}{u_2'} = \frac{c_2}{\delta c_1}$ ? En déduire la relation entre $c_2$ et $c_1$, puis résoudre avec la contrainte de la branche.

#### Solution
Avec $u(c_1,c_2) = \ln c_1 + \delta \ln c_2$, la stricte concavité assure l'unicité et les logarithmes excluent les extrémités sur les axes. À l'intérieur d'une branche de taux $i_k$, les conditions du premier ordre donnent $\frac{c_2}{\delta c_1} = \frac{1+i_k}{1+\pi}$, soit $c_2 = \frac{\delta(1+i_k)}{1+\pi}c_1$ ; en reportant dans la contrainte de la branche, $c_1(1+\delta) = \Omega_k$.

### Q2.4.1
> [!INDICATION]
> Appliquer le résultat de Q2.4 aux deux branches ($k = p$ et $k = e$) : donner $c_1$, $c_2$, $s$ dans chaque cas, plus le cas du coude ($s = 0$).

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
> [!INDICATION]
> À partir de $s = y_1 - \Omega_k/(1+\delta)$, traduire le signe de l'épargne sur chaque branche en un seuil pour $\delta$. Comparer les deux seuils à l'aide de $i_e>i_p$.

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

#### Compléments de cours — Partie 2 (contrainte coudée)

**Origine du coude.** Le taux débiteur $i_e$ dépasse le taux créditeur $i_p$. Les deux segments budgétaires se rejoignent au point de dotation $E = (y_1, y_2/(1+\pi))$ : pente $-\frac{1+i_p}{1+\pi}$ à gauche (prêt), $-\frac{1+i_e}{1+\pi}$ à droite (emprunt). L'ensemble budgétaire reste convexe car la branche de droite est plus raide.

**Trois régimes.** Le TMS au coude $E$ décide : TMS$(E) > \frac{1+i_e}{1+\pi}$ ⇒ emprunteur ; TMS$(E) < \frac{1+i_p}{1+\pi}$ ⇒ prêteur ; entre les deux, bornes incluses, $s=0$ est optimal.

**Utilité log.** Sur la branche $k$ : $c_1 = \frac{\Omega_k}{1+\delta}$, $c_2 = \frac{\delta(1+i_k)\Omega_k}{(1+\pi)(1+\delta)}$, $s = y_1 - \frac{\Omega_k}{1+\delta}$, avec $\Omega_k = y_1 + \frac{y_2}{1+i_k}$.

Seuils : $\delta_p = \frac{y_2}{y_1(1+i_p)}$, $\delta_e = \frac{y_2}{y_1(1+i_e)}$, $\delta_e < \delta_p$. La largeur $\delta_p - \delta_e$ croît avec l'écart de taux si l'un des deux taux reste fixe.

## Problème — Partie 3 : équilibre du marché du crédit (3.1.1 – 3.1.4)

**Rappel de cours** — Pour un taux commun $i$ et une utilité logarithmique, l'épargne d'un agent de type $j$ vaut $s_j = y_1 - \frac{\Omega}{1+\delta_j}$. Si elle est positive, l'agent prête. Si elle est négative, il emprunte. Si elle est nulle, il n'échange pas. L'équilibre du marché du crédit s'obtient en annulant la somme des épargnes nettes (les prêteurs financent les emprunteurs).

### Q3.1.1
> [!INDICATION]
> Avec un taux unique $i$, quel est le seuil $\delta^*$ qui partage prêteurs et emprunteurs ? L'agent de paramètre $\delta_1 > \delta_2$ est-il plutôt prêteur ou emprunteur si les deux attitudes coexistent ?

#### Solution
Oui. Notons $j$ le type de consommateur pour le distinguer du taux $i$. Avec l'utilité logarithmique, les deux seuils de Q2.4.2 coïncident quand $i_p=i_e=i$. En effet,

$$s_j=\frac{\delta_j y_1-y_2/(1+i)}{1+\delta_j}.$$

Le seuil est donc $\delta^* = \frac{y_2}{y_1(1+i)}$. L'agent prête si $\delta_j>\delta^*$, emprunte si $\delta_j<\delta^*$ et n'échange pas en cas d'égalité.

Comme $\delta_1 > \delta_2$, si l'un des deux types prête et l'autre emprunte, c'est nécessairement le **type 1** (le plus patient) qui prête et le **type 2** qui emprunte.

### Q3.1.2
> [!INDICATION]
> Condition d'équilibre du marché du crédit : somme des épargnes nettes nulle. Avec autant d'agents de chaque type, écrire $s_1 + s_2 = 0$ avec $s_j = y_1 - \Omega/(1+\delta_j)$.

> [!INDICATION]
> En déduire $\Omega$, puis $1+i^*$ via $\Omega = y_1 + y_2/(1+i^*)$. Vérifier le sens des échanges et les restrictions sur le taux.

#### Solution
À l'équilibre du marché du crédit, la somme des épargnes nettes est nulle. Avec autant d'agents de chaque type : $s_1 + s_2 = 0$, où $s_j = y_1 - \frac{\Omega}{1+\delta_j}$ et $\Omega = y_1 + \frac{y_2}{1+i^*}$. Ainsi :

$$2y_1 = \Omega\left(\frac{1}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{2y_1(1+\delta_1)(1+\delta_2)}{2+\delta_1+\delta_2}$$

et $y_1 + \frac{y_2}{1+i^*} = \Omega$ donne :

$$\boxed{1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}}$$

À taux donné, $s_j=y_1-\Omega/(1+\delta_j)$ croît strictement avec $\delta_j$. Ainsi $s_1>s_2$ et la somme nulle impose $s_1>0>s_2$, soit $\delta_1>\delta^*>\delta_2$.

La valeur obtenue donne un équilibre admissible si $i^*>\max\{0,\pi\}$. Sinon, aucun taux respectant les hypothèses du sujet n'équilibre le marché, puisque l'équation n'a qu'une solution.

> [!METHODE]
> À l'équilibre, le total des épargnes positives égale la valeur absolue du total des épargnes négatives. On additionne donc les épargnes avec leur signe, en les pondérant par les effectifs.

### Q3.1.3
> [!INDICATION]
> $\pi$ intervient-il dans $c_{1j} = \Omega/(1+\delta_j)$ ou dans $s_j$ ? (regarder de quoi dépend $\Omega$). La condition d'équilibre dépend-elle de $\pi$ ?

> [!INDICATION]
> Interprétation : pourquoi, avec l'utilité log, la part de la richesse consacrée à $c_1$ est-elle indépendante du prix relatif $q$ ? Que devient le taux réel $r^*$ ?

#### Solution
Ni $c_{1j} = \frac{\Omega}{1+\delta_j}$ ni $s_j = y_1 - \frac{\Omega}{1+\delta_j}$ ne dépendent de $\pi$ à taux donné. En effet, $\Omega = y_1 + \frac{y_2}{1+i}$ est indépendante de l'inflation anticipée.

La condition d'équilibre $s_1 + s_2 = 0$ reste donc la même tant que $\pi<i^*$.

$$\boxed{\text{quand } \pi \text{ augmente, } i^* \text{ est inchangé}}$$

Le taux réel $r^* = \frac{1+i^*}{1+\pi} - 1$ diminue. Avec l'utilité log, la part de la richesse consacrée à la première période est $\frac{1}{1+\delta_j}$, indépendante de $q$. Les effets de substitution et de revenu sur $c_{1j}$ se compensent exactement.

La hausse de $\pi$ fait pivoter la droite budgétaire autour de $(\Omega, 0)$. La consommation future $c_{2j}$ diminue, tandis que $c_{1j}$ et $s_j$ restent inchangés.

> [!PIEGE]
> Ne pas confondre taux nominal $i^*$ (inchangé par $\pi$) et taux réel $r^* = (1+i^*)/(1+\pi) - 1$ (qui baisse quand $\pi$ augmente).

### Q3.1.4
> [!INDICATION]
> Avec deux fois plus d'agents de type 1, la condition d'équilibre devient $2s_1 + s_2 = 0$. Reprendre le calcul de 3.1.2.

> [!INDICATION]
> Comparer le $1+i^*$ obtenu à celui de 3.1.2 : quelle est l'offre de crédit des agents les plus patients, et que devient le taux quand leur proportion augmente ?

#### Solution
Avec deux fois plus d'agents de type 1 que de type 2, l'équilibre du marché s'écrit $2s_1 + s_2 = 0$, soit :

$$3y_1 = \Omega\left(\frac{2}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{3y_1(1+\delta_1)(1+\delta_2)}{3+\delta_1+2\delta_2}$$

d'où :

$$\boxed{1+i^* = \frac{y_2(3+\delta_1+2\delta_2)}{y_1(2\delta_1+\delta_2+3\delta_1\delta_2)}}$$

Les agents de type 1 étant plus patients (ils prêtent), en augmenter la proportion accroît l'offre de crédit : le taux d'intérêt d'équilibre **baisse** par rapport à 3.1.2 (la différence des deux expressions de $1+i^*$ est proportionnelle à $(\delta_2-\delta_1)(1+\delta_1)(1+\delta_2) < 0$).

Ici encore, $s_1>s_2$ et $2s_1+s_2=0$ imposent $s_1>0>s_2$. Si le nouveau taux ne vérifie plus $i^*>\max\{0,\pi\}$, il n'y a plus d'équilibre dans le domaine imposé.

## Bilan

**Méthodes à retenir** :

- **Équilibre général (exercice)** : rendements constants + concurrence parfaite ⇒ prix = coût unitaire (profit nul) et dividendes nuls, donc revenu = revenu de facteur ; demandes de Cobb–Douglas (parts de budget constantes) ; quantités produites = quantités demandées ; vérifier que le marché du facteur se solde (Walras) : ici $x_1 + x_2 = 120$ = dotation totale.
  Les prix sont $p_1 = 5/2$ et $p_2 = 4$. Les demandes vérifient $y_{11} = y_{12} = 32/3$, $y_{21} = 10/3$ et $y_{22} = 40/3$.
  On obtient $y_1 = 64/3$, $y_2 = 50/3$ et $(x_1,x_2) = (160/3,200/3)$.
- **Contrainte intertemporelle** : combiner les deux contraintes de période, actualiser à la période 1 : $c_1 + q c_2 = \Omega$, $q = \frac{1+\pi}{1+i}$, $\Omega = y_1 + \frac{y_2}{1+i}$ ; équilibre par tangence : TMS $= \frac{1+i}{1+\pi} = 1+r$.
  Le point de dotation $E = (y_1, y_2/(1+\pi))$ est le pivot des variations de $i$, le point $(\Omega, 0)$ celui des variations de $\pi$.
- **Multiplicateur** — La concavité et la non-satiété donnent $\gamma > 0$. L'utilité marginale de la richesse actualisée vaut $\gamma = \partial V/\partial\Omega$ (même interprétation qu'en statique, appliquée à $\Omega$).
- **Demandes marshalliennes explicites** ($u = \sqrt{c_1} + \delta\sqrt{c_2}$) : $c_1 = \frac{\Omega q}{q+\delta^2}$, $c_2 = \frac{\Omega\delta^2}{q(q+\delta^2)}$, seuil de prêt/emprunt $\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}$.
  Signes des effets de $i$, $\delta$, $y_2$, $\pi$ (Q1.6.4–1.6.7), en n'oubliant pas que $\Omega$ dépend de $i$.
- **Contrainte coudée** (partie 2) : deux branches de pentes $-\frac{1+i_p}{1+\pi}$ et $-\frac{1+i_e}{1+\pi}$ se rejoignant en $E$ ; trois régimes décidés par le TMS au coude ; avec l'utilité log, $c_1 = \frac{\Omega_k}{1+\delta}$ sur la branche $k$ et seuils $\delta_p = \frac{y_2}{y_1(1+i_p)} > \delta_e = \frac{y_2}{y_1(1+i_e)}$.
- **Marché du crédit** (partie 3) : à taux commun, seuil unique $\delta^* = \frac{y_2}{y_1(1+i)}$ (le plus patient prête) ; équilibre par somme des épargnes nulle : $1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}$ (répartition 1:1), inchangé par $\pi$ (seul le taux réel baisse), et plus faible quand les agents patients (type 1) sont proportionnellement plus nombreux.

**Pré-requis à revoir** : équilibre général et profit nul (rendements constants) ; préférences Cobb–Douglas ; actualisation et taux d'intérêt réel ; TMS et tangence ; effets de substitution et de revenu (pivotements de la droite budgétaire) ; multiplicateur de Lagrange et utilité marginale de la richesse ; contraintes coudées ; équilibre d'un marché (offre = demande de fonds).

**Questions classiques transposables** : prix = coût unitaire et demandes Cobb–Douglas (exercice) ; contrainte intertemporelle et TMS = 1+r (Q1.1–1.2.3) ; prêteur/emprunteur et position par rapport au point de dotation (Q1.3.2, Q1.4) ; demandes marshalliennes et seuils sur $\delta$ (Q1.6, Q2.4) ; contrainte coudée et TMS au coude (Q2.2–2.3.2) ; taux d'équilibre d'un marché du crédit (Q3.1.2–3.1.4).
