# ENS Paris-Saclay Économie-gestion option 1 — Analyse microéconomique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'analyse microéconomique du concours ENS Paris-Saclay, filière économie-gestion option 1 (ENSAI civil, INSEE attaché statisticien), session 2025 (lundi 14 avril 2025, 8 h 30 – 12 h 30, durée 4 h, **calculatrices non autorisées**). Le sujet comporte deux parties indépendantes, pour **34 questions** au total :

- **Exercice (Q1–Q3)** : équilibre général d'une petite économie à deux consommateurs, deux firmes, deux biens de consommation et un seul facteur de production (travail, prix numéraire $w = 1$). Technologies linéaires lues dans l'énoncé $y_1 = x_1/5$ et $y_2 = 4x_2$ ; dotations en facteur (40 et 80 unités) ; titres de propriété (60 %/30 % pour l'agent 1, 40 %/70 % pour l'agent 2) ; utilités log-linéaires $u_1 = 2\ln y_{11} + \ln y_{21}$, $u_2 = \ln y_{12} + 2\ln y_{22}$. Questions courtes et calculatoires : prix d'équilibre (profit nul), demandes (Cobb–Douglas), quantités offertes et demandes en facteur.
- **Problème (Q1.1–Q3.1.4, trois parties)** : choix intertemporel sur deux périodes (consommations $c_1$, $c_2$, épargne $s$, taux nominal $i$, inflation anticipée $\pi < i$, prix $p_1 = 1$, $p_2 = 1+\pi$). Partie 1 : taux unique, utilité générale puis $u = \sqrt{c_1} + \delta\sqrt{c_2}$ (demandes marshalliennes, effets de $i$, $\pi$, $\delta$, $y_2$). Partie 2 : taux prêteur $i_p$ et emprunteur $i_e$ distincts, contrainte budgétaire coudée, trois régimes. Partie 3 : équilibre du marché du crédit entre deux types d'agents d'utilité $\ln c_1 + \delta_i\ln c_2$.

**Notions du programme mobilisées** : équilibre général et condition de profit nul ; préférences log-linéaires (Cobb–Douglas) ; contrainte budgétaire intertemporelle en valeur actualisée, taux d'intérêt réel, TMS, préférence pour le présent (facteur d'actualisation $\delta$) ; effets de substitution et de revenu d'une variation de taux ; demandes marshalliennes ; contrainte budgétaire coudée (kink) ; équilibre sur le marché du crédit.

**Difficulté et gestion du temps** : 4 h pour deux parties indépendantes, soit environ 2 h par partie. L'exercice est rapide (trois questions de cours, ~30–40 min). Dans le problème, les questions de méthode (1.1, 1.2, 1.3, 2.2, 2.3) structurent les suivantes ; les calculs explicites (1.6.2, 1.6.3, 2.4, 3.1.2) sont les plus rentables. **Questions à ne pas manquer** : Q1–Q3 (exercice), Q1.1 (contrainte intertemporelle), Q1.2.3 (TMS = 1+r), Q1.6.2–1.6.3 (demandes et seuil), Q2.2 et Q2.4 (contrainte coudée), Q3.1.2 (taux d'équilibre). Les représentations graphiques (1.3, 2.2, 2.3.1) se préparent au brouillon : points remarquables, pentes, tangence.

**Lecture de l'énoncé** : les technologies sont lues $y_1 = x_1/5$ et $y_2 = 4x_2$ (coûts unitaires $5w$ et $w/4$) ; la seconde utilité, imprimée $u_1$ dans l'extraction, est $u_2$. Les graphiques demandés sont décrits en texte précis (points et pentes), faute de figure dans ce format.

## Exercice — Équilibre général d'une économie à deux biens et un facteur

**Rappel de cours** : en concurrence parfaite avec des technologies à rendements d'échelle constants, le profit $\pi = p\,y - w\,x = (p\,a - w)x$ n'est borné que si $p\,a = w$ : le prix est égal au coût unitaire et le profit est nul à l'équilibre. Pour des préférences $u = a\ln y_1 + b\ln y_2$, les demandes sont $y_1 = \frac{a}{a+b}\frac{m}{p_1}$, $y_2 = \frac{b}{a+b}\frac{m}{p_2}$ (Cobb–Douglas : part fixe du budget consacrée à chaque bien).

### Q1
> [!INDICATION]
> Quelles sont les technologies des deux firmes et que vaut le prix du facteur (numéraire) ? Que vaut le profit d'une firme de technologie linéaire $y = ax$ quand son prix $p$ diffère de $w/a$ ?

> [!INDICATION]
> Écrire le programme de profit de chaque firme ; à quelles conditions ce programme est-il borné, et quand la production est-elle positive ? Conclure sur les prix d'équilibre.

#### Solution
Les firmes sont en concurrence parfaite et les technologies sont à rendements d'échelle constants : $y_1 = x_1/5$ (coût unitaire $5w$) et $y_2 = 4x_2$ (coût unitaire $w/4$). Le programme de la firme 1 s'écrit :

$$\max_{x_1 \geq 0}\ \pi_1 = p_1 y_1 - w x_1 = \left(\frac{p_1}{5} - 1\right) x_1$$

Ce programme n'est borné que si $p_1/5 \leq 1$, et la production est positive seulement si $p_1/5 = 1$. À l'équilibre (les deux biens sont consommés), la condition de profit nul fixe les prix :

$$\boxed{p_1 = 5w = 5}$$

$$\boxed{p_2 = \frac{w}{4} = \frac{1}{4}}$$

> [!METHODE]
> Rendements constants + concurrence parfaite ⇒ prix = coût unitaire (profit nul). C'est la seule façon d'obtenir des prix d'équilibre déterminés avec une technologie linéaire.

### Q2
> [!INDICATION]
> Quel est le revenu de chaque consommateur ? Penser aux dividendes : que valent les profits des firmes à l'équilibre, et donc les dividendes quelle que soit la répartition des titres ?

> [!INDICATION]
> Reconnaître des préférences de type Cobb–Douglas (log-linéaire) : quelles sont les demandes de chaque bien en fonction du revenu et des prix ?

#### Solution
Les profits étant nuls (rendements constants), les dividendes sont nuls quelle que soit la répartition des titres : le revenu de chaque consommateur est son seul revenu de facteur, soit $m_1 = 40$ et $m_2 = 80$ (en unités de numéraire, $w = 1$).

Pour une utilité $a\ln y_{i1} + b\ln y_{i2}$ et un budget $p_1 y_{i1} + p_2 y_{i2} = m_i$, les demandes optimales sont $y_{i1} = \frac{a}{a+b}\frac{m_i}{p_1}$ et $y_{i2} = \frac{b}{a+b}\frac{m_i}{p_2}$. Avec $u_1 = 2\ln y_{11} + \ln y_{21}$ :

$$\boxed{y_{11} = \frac{2}{3}\cdot\frac{40}{5} = \frac{16}{3} \approx 5{,}33}$$

$$\boxed{y_{21} = \frac{1}{3}\cdot\frac{40}{1/4} = \frac{160}{3} \approx 53{,}33}$$

Avec $u_2 = \ln y_{12} + 2\ln y_{22}$ :

$$\boxed{y_{12} = \frac{1}{3}\cdot\frac{80}{5} = \frac{16}{3} \approx 5{,}33}$$

$$\boxed{y_{22} = \frac{2}{3}\cdot\frac{80}{1/4} = \frac{640}{3} \approx 213{,}33}$$

> [!PIEGE]
> Ne pas ajouter de dividende au revenu : à l'équilibre de rendements constants, le profit est nul. Les pourcentages de détention des firmes ne servent ici qu'à vérifier que les dividendes seraient nuls (et que les parts somment bien à 100 %).

### Q3
> [!INDICATION]
> À rendements constants, quelle est la quantité offerte de chaque bien à l'équilibre ? (penser à l'équilibre du marché du bien)

> [!INDICATION]
> Relier la quantité produite et le facteur utilisé par la technologie de chaque firme ; conclure en vérifiant que le marché du facteur est soldé (loi de Walras).

#### Solution
Les quantités offertes sont égales aux quantités demandées (à rendements constants, l'offre s'ajuste à la demande) :

$$\boxed{y_1 = y_{11} + y_{12} = \frac{32}{3} \approx 10{,}67}$$

$$\boxed{y_2 = y_{21} + y_{22} = \frac{800}{3} \approx 266{,}67}$$

Les demandes en facteur se déduisent des technologies, $x_1 = 5y_1$ et $x_2 = y_2/4$ :

$$\boxed{x_1 = 5\cdot\frac{32}{3} = \frac{160}{3} \approx 53{,}33}$$

$$\boxed{x_2 = \frac{1}{4}\cdot\frac{800}{3} = \frac{200}{3} \approx 66{,}67}$$

Vérification : $x_1 + x_2 = \frac{360}{3} = 120 = 40 + 80$ : le marché du facteur est exactement soldé.

> [!METHODE]
> Dans une économie à rendements constants, le prix est fixé par le coût, la quantité par la demande, et le marché du facteur se solde automatiquement (Walras) : le vérifier en sommant les demandes en facteur.

## Problème — Partie 1 : choix intertemporel à taux unique (1.1 – 1.6)

**Rappel de cours** : sur deux périodes, les contraintes $c_1 + s = y_1$ et $p_2 c_2 = y_2 + (1+i)s$ se combinent en une contrainte intertemporelle unique, écrite en valeur actualisée (référence période 1) : $c_1 + q\,c_2 = \Omega$ avec $q = \frac{p_2}{1+i}$ et $\Omega = y_1 + \frac{y_2}{1+i}$. Ici $p_2 = 1+\pi$, donc $q = \frac{1+\pi}{1+i}$ et le taux réel est $1+r = \frac{1+i}{1+\pi} > 1$ (car $\pi < i$). L'équilibre est la tangence entre courbe d'indifférence et droite budgétaire : TMS = pente = $\frac{1+i}{1+\pi}$.

### Q1.1
> [!INDICATION]
> Quelles sont les deux contraintes de période (consommation + épargne = revenu ; richesse de période 2 = revenu + épargne rémunérée) ?

> [!INDICATION]
> Éliminer $s$ entre les deux égalités, puis diviser par $(1+i)$ pour exprimer la contrainte en prenant la période 1 comme référence. Que devient le membre de droite ?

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
> [!INDICATION]
> Interpréter chaque membre de la contrainte obtenue : que représente $\Omega$ ? Quelle est la pente de la droite dans le plan $(c_1,c_2)$ et quel taux économique y reconnaît-on ?

#### Solution
La contrainte budgétaire intertemporelle exprime que la valeur actualisée (en unités de bien de période 1, numéraire puisque $p_1 = 1$) de la consommation sur les deux périodes égale la valeur actualisée des revenus. $\Omega = y_1 + \frac{y_2}{1+i}$ est la **richesse intertemporelle** (somme des revenus actualisés). Dans le plan $(c_1, c_2)$, c'est une droite de pente $-\frac{1+i}{1+\pi} = -(1+r)$, où $1+r = \frac{1+i}{1+\pi}$ est le taux d'intérêt réel ($r > 0$ car $\pi < i$), passant par $(\Omega, 0)$ et $\left(0,\, \Omega\frac{1+i}{1+\pi}\right)$.

### Q1.1.2
> [!INDICATION]
> Écrire le programme du consommateur : fonction à maximiser, variables, contrainte, positivités.

#### Solution
Le programme du consommateur s'écrit :

$$\max_{c_1, c_2 \geq 0}\ u(c_1, c_2) \quad \text{sous la contrainte}\quad c_1 + q c_2 = \Omega, \qquad q = \frac{1+\pi}{1+i}$$

### Q1.2
> [!INDICATION]
> Former le lagrangien avec le multiplicateur $\lambda \geq 0$ associé à la contrainte budgétaire intertemporelle. Quelles sont les trois conditions du premier ordre ?

> [!INDICATION]
> Éliminer $\lambda$ entre les deux premières conditions : quel ratio obtient-on ? Avec la contrainte, combien de solutions ?

#### Solution
Lagrangien : $\mathcal{L} = u(c_1,c_2) + \lambda\,(\Omega - c_1 - q c_2)$. À l'optimum intérieur, les conditions du premier ordre sont :

$$u_1'(c_1,c_2) = \lambda$$

$$u_2'(c_1,c_2) = \lambda q$$

$$c_1 + q c_2 = \Omega$$

En éliminant $\lambda$ : $\frac{u_1'}{u_2'} = \frac{1}{q}$. Le couple $(c_1^*, c_2^*)$ est alors déterminé de façon unique par ce système (TMS égal au prix relatif, plus la contrainte), l'unicité venant de la stricte concavité de $u$.

### Q1.2.1
> [!INDICATION]
> Supposer $\lambda = 0$ et examiner les deux premières conditions du premier ordre : quelle hypothèse sur $u$ (dans l'énoncé : « croissante ») rend cela impossible ?

#### Solution
C'est l'axiome de **monotonie stricte** de l'utilité (préférences strictement croissantes) : $u$ strictement croissante en chaque argument implique $u_1' > 0$ et $u_2' > 0$. Si $\lambda = 0$, les conditions du premier ordre donneraient $u_1' = u_2' = 0$, ce qui contredit la monotonie stricte. Donc nécessairement $\lambda > 0$.

> [!METHODE]
> Dès qu'une contrainte est saturée à l'optimum, le multiplicateur est strictement positif : c'est la monotonie (non-satiation locale) qui l'impose.

### Q1.2.2
> [!INDICATION]
> Dans le modèle statique, que vaut le multiplicateur par le théorème de l'enveloppe ? Ici, la contrainte est exprimée en quelle unité (quelle période sert de numéraire) ? Le multiplicateur s'interprète-t-il différemment ?

#### Solution
Oui, l'interprétation est la même. Par le théorème de l'enveloppe, $\lambda = \frac{\partial V}{\partial \Omega}$ est l'utilité marginale de la richesse. Dans le modèle statique à deux biens, $\lambda = \partial V/\partial m$ s'interprète en utils par unité monétaire ; ici la contrainte est exprimée en unités de la période 1 (numéraire, $p_1 = 1$), donc $\lambda$ est l'utilité marginale d'une unité de richesse **intertemporelle** (valeur actualisée $\Omega$), exprimée en bien de première période. Même nature (utilité marginale du revenu/patrimoine) ; seule la richesse considérée change : c'est $\Omega$, et non le seul revenu courant.

### Q1.2.3
> [!INDICATION]
> Réécrire la condition $\frac{u_1'}{u_2'} = \frac{1}{q}$ avec $q = \frac{1+\pi}{1+i}$ : quel ratio de taux obtient-on ? Quelle quantité de $c_2$ une unité de $c_1$ épargnée permet-elle d'acheter ?

#### Solution
L'équilibre est caractérisé par l'égalité entre deux ratios :

$$\boxed{\frac{u_1'(c_1^*, c_2^*)}{u_2'(c_1^*, c_2^*)} = \frac{1}{q} = \frac{1+i}{1+\pi} = 1+r}$$

Interprétation : le taux marginal de substitution (combien d'unités de $c_2$ le consommateur exige pour céder une unité de $c_1$) égale le taux auquel le marché échange les deux biens : une unité de $c_1$ non consommée en période 1 rapporte $(1+i)$ unités monétaires, qui achètent $\frac{1+i}{1+\pi}$ unités de $c_2$ en période 2.

### Q1.2.4
> [!INDICATION]
> « Préférence pour le présent » : que vaut la comparaison de $u_1'$ et $u_2'$ lorsque $c_1 = c_2$ ? Que vaut alors le TMS sur la diagonale du plan $(c_1,c_2)$ ?

#### Solution
La préférence pour le présent se manifeste par $u_1'(c,c) > u_2'(c,c)$ pour tout $c$ : sur la diagonale $c_1 = c_2$, le TMS est strictement supérieur à 1 (la courbe d'indifférence y est plus pentue que la droite de pente $-1$). Le consommateur valorise davantage une unité de consommation présente qu'une unité de consommation future.

### Q1.3
> [!INDICATION]
> Tracer la droite budgétaire dans le plan $(c_1,c_2)$ : quelles sont ses deux intersections avec les axes ? Le point de dotation $E = (y_1, y_2/(1+\pi))$ appartient-il à la droite ?

> [!INDICATION]
> Où se situe l'équilibre $M$ ? Quelles coordonnées (même implicites) pour les points remarquables $A$, $B$, $E$, $M$ ?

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
> [!INDICATION]
> Relire le graphique : que signifie la tangence en $M$ pour le TMS et la pente de la droite (cf. 1.2.3) ?

#### Solution
$M$ est le point de la droite budgétaire situé sur la courbe d'indifférence la plus élevée : la tangence exprime exactement que le TMS égale la pente de la droite, soit $\frac{1+i}{1+\pi} = 1+r$ (Q1.2.3). Tout autre point de la droite appartient à une courbe d'indifférence plus basse.

### Q1.3.2
> [!INDICATION]
> Exprimer $s$ en fonction de $c_1$ et $y_1$. De quel côté du point de dotation $E$ se situe un prêteur ? un emprunteur ?

#### Solution
L'épargne vaut $s = y_1 - c_1$. Le **point de dotation** $E$ partage la droite budgétaire en deux demi-droites : si l'optimum $M$ est à gauche de $E$ ($c_1^* < y_1$), alors $s > 0$ et l'individu est **prêteur** ; s'il est à droite de $E$ ($c_1^* > y_1$), alors $s < 0$ et l'individu est **emprunteur** ; si $M = E$, alors $s = 0$. Graphiquement, la position de l'équilibre par rapport au point de dotation $E$ détermine donc l'attitude de prêt ou d'emprunt.

> [!METHODE]
> Concept-clé : le point de dotation (endowment). Toute variation de taux fait pivoter la droite budgétaire autour de ce point, ce qui permet de lire graphiquement qui gagne et qui perd.

### Q1.4
> [!INDICATION]
> Une hausse de $i$ change-t-elle le point de dotation $E$ ? Autour de quel point la droite pivote-t-elle, et dans quel sens (pente, intersections avec les axes) ?

> [!INDICATION]
> Pour un emprunteur ($c_1^* > y_1$), la nouvelle droite est-elle au-dessus ou au-dessous de l'ancienne sur la partie droite de $E$ ? Et pour un prêteur ? En déduire qui gagne/perd, puis décomposer en effet de substitution et effet de revenu.

#### Solution
Une hausse de $i$ fait pivoter la droite budgétaire autour du point de dotation $E$ (inchangé : $s = 0$ satisfait les deux contraintes de période quel que soit $i$) : la pente $-\frac{1+i}{1+\pi}$ s'accentue (droite plus raide), l'abscisse à l'origine $\Omega = y_1 + \frac{y_2}{1+i}$ diminue, et l'ordonnée à l'origine $\Omega\frac{1+i}{1+\pi} = \frac{(1+i)y_1 + y_2}{1+\pi}$ augmente.

- **Emprunteur** ($c_1^* > y_1$) : pour $c_1 > y_1$, la nouvelle droite est strictement au-dessous de l'ancienne ; l'ensemble budgétaire se rétrécit et le consommateur est moins bien loti. L'effet de substitution ($c_1$ relativement plus cher) et l'effet de revenu (appauvrissement) jouent dans le même sens sur $c_1$, qui diminue sans ambiguïté ; $c_2$ est ambigu ; $s = y_1 - c_1$ augmente (il emprunte moins).
- **Prêteur** ($c_1^* < y_1$) : pour $c_1 < y_1$, la nouvelle droite est au-dessus de l'ancienne ; l'ensemble budgétaire s'élargit et le consommateur est mieux loti. Effet de substitution : $c_1$ diminue, $c_2$ augmente ; effet de revenu (enrichissement) : les deux augmentent. Au total, $c_2$ augmente sans ambiguïté, $c_1$ est ambigu, donc $s$ est ambigu.

> [!PIEGE]
> Ne pas dire « le taux monte donc tout le monde épargne plus » : seul l'emprunteur voit son épargne augmenter sans ambiguïté ; pour le prêteur, $s$ est ambigu (substitution et revenu s'opposent sur $c_1$).

### Q1.5
> [!INDICATION]
> Une hausse de $\pi$ change-t-elle $\Omega$ ? Autour de quel point la droite pivote-t-elle, et comment évoluent la pente, l'ordonnée à l'origine et le point de dotation $E$ ? Quel taux économique baisse ?

> [!INDICATION]
> L'ensemble budgétaire se rétrécit-il ? Quels effets (substitution, revenu) sur $c_1$ et $c_2$ ? Conclure sur le signe de la variation de $c_2$. (Le cas explicite 1.6.7 confirmera les signes de $c_1$ et $s$.)

#### Solution
Une hausse de $\pi$ (toujours avec $\pi < i$) augmente $q = \frac{1+\pi}{1+i}$ et laisse $\Omega$ inchangé : la droite pivote autour de $A = (\Omega, 0)$, son ordonnée à l'origine $B = \left(0, \Omega\frac{1+i}{1+\pi}\right)$ descend, sa pente s'aplatit, et le point de dotation $E = \left(y_1, \frac{y_2}{1+\pi}\right)$ glisse vers le bas sur la verticale $c_1 = y_1$ en restant sur la droite. Le taux d'intérêt réel $r = \frac{1+i}{1+\pi} - 1$ diminue. Pour tout $c_1 < \Omega$, la nouvelle droite est au-dessous de l'ancienne : l'ensemble budgétaire se rétrécit, l'ancien optimum n'est plus atteignable et le consommateur est moins bien loti. Effets : $c_2$ relativement plus cher, donc substitution vers $c_1$ ; effet de revenu défavorable (on est plus pauvre en termes réels de $c_2$). Bilan : **$c_2$ diminue sans ambiguïté, $c_1$ est ambigu** (dans le cas explicite de 1.6.7 : $c_1$ augmente, $c_2$ et $s$ diminuent).

### Q1.6
> [!INDICATION]
> Former le lagrangien avec $u = \sqrt{c_1} + \delta\sqrt{c_2}$ ; écrire les deux conditions du premier ordre (dérivées partielles de la racine) et éliminer $\lambda$.

#### Solution
Programme : $\max\ \sqrt{c_1} + \delta\sqrt{c_2}$ sous la contrainte $c_1 + q c_2 = \Omega$. Les conditions du premier ordre du lagrangien donnent :

$$\frac{1}{2\sqrt{c_1}} = \lambda$$

$$\frac{\delta}{2\sqrt{c_2}} = \lambda q$$

d'où $\frac{\sqrt{c_2}}{\delta\sqrt{c_1}} = \frac{1}{q}$, soit $c_2 = \frac{\delta^2}{q^2}c_1$. En reportant dans la contrainte : $c_1\left(1 + \frac{\delta^2}{q}\right) = \Omega$.

### Q1.6.1
> [!INDICATION]
> Dans $u = \sqrt{c_1} + \delta\sqrt{c_2}$, quel rôle joue $\delta$ ? Que mesure $\rho$ défini par $\delta = 1/(1+\rho)$ ?

#### Solution
$\delta \in \,]0,1[$ est le **facteur d'actualisation** : il mesure la patience de l'individu. La préférence pour le présent correspond à $\delta < 1$ ; le taux de préférence pour le présent $\rho$ est défini par $\delta = \frac{1}{1+\rho}$.

### Q1.6.2
> [!INDICATION]
> À partir de $c_2 = \frac{\delta^2}{q^2}c_1$ et de la contrainte, exprimer $c_1$ puis $c_2$ en fonction de $\Omega$ et $q$ ; réécrire avec $q = (1+\pi)/(1+i)$. L'épargne s'obtient par $s = y_1 - c_1$ ; la réécrire en faisant apparaître $y_1$ et $y_2$ (via $\Omega$).

#### Solution
En résolvant le système de Q1.6 :

$$\boxed{c_1(\Omega, \pi, i, \delta) = \frac{\Omega q}{q + \delta^2} = \frac{\Omega(1+\pi)}{(1+\pi) + \delta^2(1+i)}}$$

$$\boxed{c_2(\Omega, \pi, i, \delta) = \frac{\Omega \delta^2}{q(q+\delta^2)} = \frac{\Omega\,\delta^2(1+i)^2}{(1+\pi)\left[(1+\pi)+\delta^2(1+i)\right]}}$$

L'épargne s'en déduit par $s = y_1 - c_1$ :

$$\boxed{s(\Omega, \pi, i, \delta) = y_1 - \frac{\Omega(1+\pi)}{(1+\pi)+\delta^2(1+i)} = \frac{\delta^2 y_1(1+i)^2 - (1+\pi)y_2}{(1+i)\left[(1+\pi)+\delta^2(1+i)\right]}}$$

> [!METHODE]
> Utilité quasi-linéaire en racine ⇒ demandes marshalliennes explicites ; toujours finir par réécrire $s = y_1 - c_1$ en fonction des seules paramètres primitifs pour lire le signe.

### Q1.6.3
> [!INDICATION]
> Le signe de $s$ dépend de la comparaison de quels deux termes ? En déduire le seuil $\delta^*$ en fonction de $\pi$, $i$, $y_1$, $y_2$, et l'attitude (prêt/emprunt) selon que $\delta$ dépasse ou non ce seuil.

#### Solution
D'après l'expression de $s$ : $s > 0 \iff \delta^2 y_1(1+i)^2 > (1+\pi)y_2 \iff \delta > \delta^*$, avec :

$$\boxed{\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}}$$

Si $\delta > \delta^*$ : le consommateur **prête** ($s > 0$) ; si $\delta < \delta^*$ : il **emprunte** ($s < 0$) ; si $\delta = \delta^*$ : $s = 0$ ($c_1 = y_1$, pas d'échange intertemporel).

### Q1.6.4
> [!INDICATION]
> Attention : quand $i$ varie, $q$ **et** $\Omega = y_1 + y_2/(1+i)$ varient. Exprimer $c_1$ et $c_2$ en fonction de $q$ seul (utiliser $\Omega = y_1 + y_2 q/(1+\pi)$) et dériver par rapport à $q$ ; conclure avec le signe de $dq/di$.

#### Solution
Posons $q = \frac{1+\pi}{1+i}$ (qui décroît quand $i$ croît) et écrivons $\Omega = y_1 + \frac{y_2 q}{1+\pi}$. Alors $c_1(q) = \frac{q y_1 + \frac{y_2}{1+\pi}q^2}{q+\delta^2}$, d'où :

$$\frac{dc_1}{dq} = \frac{y_1\delta^2 + \frac{y_2}{1+\pi}(q^2 + 2q\delta^2)}{(q+\delta^2)^2} > 0$$

Comme $\frac{dq}{di} < 0$, $c_1$ **diminue** quand $i$ augmente. De même, $c_2 = \frac{\delta^2\left(y_1 + \frac{y_2 q}{1+\pi}\right)}{q(q+\delta^2)}$ vérifie $\frac{dc_2}{dq} < 0$, donc $c_2$ **augmente** quand $i$ augmente. Enfin $s = y_1 - c_1$ augmente.

$$\boxed{i \uparrow \ \Longrightarrow\ c_1 \downarrow,\quad c_2 \uparrow,\quad s \uparrow}$$

> [!PIEGE]
> Ici $\Omega$ dépend de $i$ : ne pas dériver comme si $\Omega$ était constant (ce serait l'erreur de croire que seule la pente change).

### Q1.6.5
> [!INDICATION]
> « Préférence pour le présent augmente » signifie $\delta$ diminue. Dériver $c_1$ et $c_2$ par rapport à $\delta$ (à $q$ et $\Omega$ fixés) et conclure sur $c_1$, $c_2$, $s$.

#### Solution
$\frac{dc_1}{d\delta} = -\frac{2\delta\left(q y_1 + \frac{y_2}{1+\pi}q^2\right)}{(q+\delta^2)^2} < 0$ et $\frac{dc_2}{d\delta} > 0$ : quand $\delta$ diminue (préférence pour le présent plus forte), $c_1$ augmente, $c_2$ diminue, et $s = y_1 - c_1$ diminue.

$$\boxed{\delta \downarrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

### Q1.6.6
> [!INDICATION]
> Quand $y_2$ augmente, de combien $\Omega$ augmente-t-il ? $c_1$ et $c_2$ sont-ils des biens normaux ici ? Signe de $s = y_1 - c_1$ ?

#### Solution
$\frac{d\Omega}{dy_2} = \frac{1}{1+i} > 0$, et $c_1$, $c_2$ sont croissantes en $\Omega$ (biens normaux) :

$$\frac{dc_1}{dy_2} = \frac{q}{(q+\delta^2)(1+i)} > 0$$

$$\frac{dc_2}{dy_2} = \frac{\delta^2}{q(q+\delta^2)(1+i)} > 0$$

Donc $c_1$ et $c_2$ augmentent, et $s = y_1 - c_1$ diminue (on consomme davantage en période 1 en s'endettant contre le revenu futur).

$$\boxed{y_2 \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \uparrow,\quad s \downarrow}$$

### Q1.6.7
> [!INDICATION]
> Quand $\pi$ augmente, $\Omega$ est-il fixe ? Dériver $c_1 = \Omega q/(q+\delta^2)$ et $c_2 = \Omega\delta^2/[q(q+\delta^2)]$ par rapport à $q$ et conclure.

#### Solution
$\pi$ agit seulement par $q$ ($\Omega$ ne dépend pas de $\pi$) : $\frac{dc_1}{dq} = \frac{\Omega\delta^2}{(q+\delta^2)^2} > 0$ et $\frac{dc_2}{dq} = -\frac{\Omega\delta^2(2q+\delta^2)}{q^2(q+\delta^2)^2} < 0$.

$$\boxed{\pi \uparrow \ \Longrightarrow\ c_1 \uparrow,\quad c_2 \downarrow,\quad s \downarrow}$$

Cohérent avec Q1.5 : le taux réel baisse et la consommation de seconde période est relativement plus chère.

#### Compléments de cours — Partie 1 (choix intertemporel à taux unique)

**Contrainte intertemporelle.** Les deux contraintes de période $c_1 + s = y_1$ et $(1+\pi)c_2 = y_2 + (1+i)s$ se combinent en $c_1 + q c_2 = \Omega$, avec $q = \frac{1+\pi}{1+i}$ (prix relatif de $c_2$ en unités de $c_1$) et $\Omega = y_1 + \frac{y_2}{1+i}$ (richesse actualisée). Le taux d'intérêt réel est $1+r = \frac{1+i}{1+\pi}$ : l'inflation anticipée $\pi < i$ garantit $r > 0$. La droite budgétaire passe par le point de dotation $E = (y_1, y_2/(1+\pi))$ et par $(\Omega, 0)$.

**Optimum.** Tangence : $\frac{u_1'}{u_2'} = \frac{1}{q} = 1+r$. Le multiplicateur $\lambda = \partial V/\partial\Omega > 0$ (monotonie stricte) est l'utilité marginale de la richesse actualisée. Prêt/emprunt selon la position de l'optimum par rapport au point de dotation $E$.

**Variations de taux.** Hausse de $i$ : pivotement autour de $E$ (emprunteur perd, prêteur gagne). Hausse de $\pi$ : pivotement autour de $(\Omega, 0)$ ($\Omega$ fixe), le taux réel baisse, l'ensemble budgétaire se rétrécit.

**Utilité $\sqrt{c_1} + \delta\sqrt{c_2}$.** Demandes $c_1 = \frac{\Omega q}{q+\delta^2}$, $c_2 = \frac{\Omega\delta^2}{q(q+\delta^2)}$, $s = y_1 - c_1$ ; seuil $\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}$ ; signes : $i\uparrow \Rightarrow (c_1\downarrow, c_2\uparrow, s\uparrow)$ ; $\delta\downarrow \Rightarrow (c_1\uparrow, c_2\downarrow, s\downarrow)$ ; $y_2\uparrow \Rightarrow (c_1\uparrow, c_2\uparrow, s\downarrow)$ ; $\pi\uparrow \Rightarrow (c_1\uparrow, c_2\downarrow, s\downarrow)$.

## Problème — Partie 2 : taux prêteur et emprunteur distincts (2.1 – 2.4)

**Rappel de cours** : quand le taux créditeur $i_e$ dépasse le taux débiteur $i_p$, la contrainte budgétaire intertemporelle est une droite **coudée** au point de dotation $E$ : branche de gauche (prêt, pente $-\frac{1+i_p}{1+\pi}$) et branche de droite (emprunt, pente $-\frac{1+i_e}{1+\pi}$, plus raide). L'optimum est soit une tangence sur l'une des deux branches, soit le coude.

### Q2.1
> [!INDICATION]
> D'où vient, dans la pratique, un écart entre taux créditeur et taux débiteur ? (intermédiation, risque, information, coûts)

#### Solution
Oui, ce différentiel est réaliste. Il traduit la **marge d'intermédiation** des établissements de crédit (coûts de collecte de l'épargne, de gestion des comptes, de réglementation prudentielle), la **prime de risque de défaut** (remboursement incertain), les **asymétries d'information** entre prêteur et emprunteur (sélection adverse, aléa moral), ainsi que les coûts de garantie et de recouvrement. L'intermédiaire emprunte à $i_e$ et prête à $i_p < i_e$.

### Q2.2
> [!INDICATION]
> Écrire la contrainte de période 2 dans les deux cas : $s \geq 0$ (rémunération à $i_p$) et $s \leq 0$ (coût $i_e$). Les ramener à la référence période 1 en divisant par $(1+i_k)$.

> [!INDICATION]
> Montrer que les deux droites passent par le point de dotation $E = (y_1, y_2/(1+\pi))$ ; comparer leurs pentes ($i_e > i_p$) et leurs intersections avec les axes. Décrire le graphique (coude en $E$).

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
> [!INDICATION]
> Comment résout-on un max sous contrainte coudée ? (résoudre sur chaque branche, garder les candidats recevables, comparer avec le coude)

#### Solution
Le programme s'écrit $\max\ u(c_1,c_2)$ sous la contrainte coudée de Q2.2. La résolution consiste à résoudre le problème sur chaque branche (avec le taux correspondant) et à comparer les utilités des candidats recevables, y compris le point de coude $E$ : l'optimum est le candidat de plus haute utilité.

### Q2.3.1
> [!INDICATION]
> Sur le graphique, quelles sont les trois positions possibles de l'optimum par rapport à la droite coudée (tangence à gauche, tangence à droite, coude) ?

> [!INDICATION]
> Analytiquement, quelle condition de signe sur $s$ rend le candidat d'une branche recevable ?

#### Solution
Graphiquement, **trois cas** sont possibles :

1. tangence d'une courbe d'indifférence avec la branche de gauche ($c_1^* < y_1$) : l'individu est **prêteur** ;
2. tangence avec la branche de droite ($c_1^* > y_1$) : l'individu est **emprunteur** ;
3. optimum au **coude** $E$ : $c_1^* = y_1$, $c_2^* = \frac{y_2}{1+\pi}$, $s = 0$.

Analytiquement, chaque branche prise isolément est une contrainte linéaire de pente $-\frac{1+i_k}{1+\pi}$ ($k \in \{p,e\}$) ; le problème restreint à la branche $k$ a une solution intérieure caractérisée par $\frac{u_1'}{u_2'} = \frac{1+i_k}{1+\pi}$, recevable seulement si elle respecte la condition de signe de $s$ de la branche ; sinon, l'optimum est au coude.

### Q2.3.2
> [!INDICATION]
> Quel est le point remarquable du graphique où comparer les pentes ? Évaluer le TMS en ce point $E$.

> [!INDICATION]
> Comparer ce TMS aux deux pentes de la droite coudée ($\frac{1+i_p}{1+\pi}$ et $\frac{1+i_e}{1+\pi}$) : trois intervalles, trois régimes. Lesquels ?

#### Solution
On évalue le TMS au **point remarquable** $E$ (le coude), où $E = \left(y_1, \frac{y_2}{1+\pi}\right)$ :

- si $\frac{u_1'(E)}{u_2'(E)} > \frac{1+i_e}{1+\pi}$ : la courbe d'indifférence est plus pentue que la branche de droite en $E$, l'utilité augmente en se déplaçant vers la droite de la droite budgétaire → cas **emprunteur** ;
- si $\frac{u_1'(E)}{u_2'(E)} < \frac{1+i_p}{1+\pi}$ : elle est plus plate que la branche de gauche → cas **prêteur** ;
- si $\frac{1+i_p}{1+\pi} < \frac{u_1'(E)}{u_2'(E)} < \frac{1+i_e}{1+\pi}$ : le coude est optimal → $s = 0$.

> [!METHODE]
> Pour une contrainte coudée, le critère décisif est la comparaison des pentes au coude : TMS au coude entre les deux pentes ⇒ optimum au coude.

### Q2.4
> [!INDICATION]
> Avec $u = \ln c_1 + \delta\ln c_2$, écrire les CPO sur une branche de taux $i_k$ : que vaut $\frac{u_1'}{u_2'} = \frac{c_2}{\delta c_1}$ ? En déduire la relation entre $c_2$ et $c_1$, puis résoudre avec la contrainte de la branche.

#### Solution
Avec $u(c_1,c_2) = \ln c_1 + \delta \ln c_2$, sur une branche de taux $i_k$ les conditions du premier ordre donnent $\frac{c_2}{\delta c_1} = \frac{1+i_k}{1+\pi}$, soit $c_2 = \frac{\delta(1+i_k)}{1+\pi}c_1$ ; en reportant dans la contrainte de la branche, $c_1(1+\delta) = \Omega_k$.

### Q2.4.1
> [!INDICATION]
> Appliquer le résultat de Q2.4 aux deux branches ($k = p$ et $k = e$) : donner $c_1$, $c_2$, $s$ dans chaque cas, plus le cas du coude ($s = 0$).

#### Solution
- **Cas prêteur** (branche $i_p$, recevable si $s > 0$) :

$$\boxed{c_1 = \frac{\Omega_p}{1+\delta}, \qquad c_2 = \frac{\delta(1+i_p)\Omega_p}{(1+\pi)(1+\delta)}, \qquad s = y_1 - \frac{\Omega_p}{1+\delta} > 0}$$

- **Cas emprunteur** (branche $i_e$, recevable si $s < 0$) :

$$\boxed{c_1 = \frac{\Omega_e}{1+\delta}, \qquad c_2 = \frac{\delta(1+i_e)\Omega_e}{(1+\pi)(1+\delta)}, \qquad s = y_1 - \frac{\Omega_e}{1+\delta} < 0}$$

- **Cas coude** ($s = 0$) :

$$\boxed{c_1 = y_1, \qquad c_2 = \frac{y_2}{1+\pi}, \qquad s = 0}$$

### Q2.4.2
> [!INDICATION]
> À partir de $s = y_1 - \Omega_k/(1+\delta)$, écrire la condition $s > 0$ (branche $p$) et $s < 0$ (branche $e$) sous forme de seuils sur $\delta$ ; comparer les deux seuils (utiliser $i_e > i_p$).

#### Solution
Sur la branche prêteur, $s > 0 \iff y_1(1+\delta) > \Omega_p = y_1 + \frac{y_2}{1+i_p} \iff \delta > \delta_p$ avec $\delta_p = \frac{y_2}{y_1(1+i_p)}$. Sur la branche emprunteur, $s < 0 \iff \delta < \delta_e$ avec $\delta_e = \frac{y_2}{y_1(1+i_e)}$. Comme $i_e > i_p$, on a $\delta_e < \delta_p$ :

$$\boxed{\delta > \delta_p \Rightarrow \text{prêteur} \qquad \delta_e \leq \delta \leq \delta_p \Rightarrow s = 0 \qquad \delta < \delta_e \Rightarrow \text{emprunteur}}$$

Interprétation : plus $\delta$ est faible (impatience forte, préférence pour le présent marquée), plus l'individu emprunte ; l'écart entre les deux taux élargit la zone $[\delta_e, \delta_p]$ où l'individu ne prête ni n'emprunte.

#### Compléments de cours — Partie 2 (contrainte coudée)

**Origine du coude.** Taux créditeur $i_e$ > taux débiteur $i_p$ ⇒ deux demi-droites budgétaires se rejoignant au point de dotation $E = (y_1, y_2/(1+\pi))$ : pente $-\frac{1+i_p}{1+\pi}$ à gauche (prêt), $-\frac{1+i_e}{1+\pi}$ à droite (emprunt). L'ensemble budgétaire reste convexe car la branche de droite est plus raide.

**Trois régimes.** Le TMS au coude $E$ décide : TMS$(E) > \frac{1+i_e}{1+\pi}$ ⇒ emprunteur ; TMS$(E) < \frac{1+i_p}{1+\pi}$ ⇒ prêteur ; entre les deux ⇒ $s = 0$ (coude optimal).

**Utilité log.** Sur la branche $k$ : $c_1 = \frac{\Omega_k}{1+\delta}$, $c_2 = \frac{\delta(1+i_k)\Omega_k}{(1+\pi)(1+\delta)}$, $s = y_1 - \frac{\Omega_k}{1+\delta}$, avec $\Omega_k = y_1 + \frac{y_2}{1+i_k}$. Seuils : $\delta_p = \frac{y_2}{y_1(1+i_p)}$, $\delta_e = \frac{y_2}{y_1(1+i_e)}$, $\delta_e < \delta_p$ ; la largeur $\delta_p - \delta_e$ croît avec l'écart de taux.

## Problème — Partie 3 : équilibre du marché du crédit (3.1.1 – 3.1.4)

**Rappel de cours** : avec un taux commun $i$ et $u_i = \ln c_1 + \delta_i \ln c_2$, l'agent $i$ a pour épargne $s_i = y_1 - \frac{\Omega}{1+\delta_i}$ ($\Omega = y_1 + \frac{y_2}{1+i}$) ; il prête si $\delta_i > \delta^* = \frac{y_2}{y_1(1+i)}$, emprunte sinon. L'équilibre du marché du crédit s'obtient en annulant la somme des épargnes nettes (les prêteurs financent les emprunteurs).

### Q3.1.1
> [!INDICATION]
> Avec un taux unique $i$, quel est le seuil $\delta^*$ qui partage prêteurs et emprunteurs ? L'agent de paramètre $\delta_1 > \delta_2$ est-il plutôt prêteur ou emprunteur si les deux attitudes coexistent ?

#### Solution
Oui. Avec un taux commun $i$ et l'utilité log, le seuil de la partie 1 est $\delta^* = \frac{y_2}{y_1(1+i)}$ : l'agent de type $i$ prête si $\delta_i > \delta^*$ et emprunte si $\delta_i < \delta^*$. Comme $\delta_1 > \delta_2$, si l'un des deux types prête et l'autre emprunte, c'est nécessairement le **type 1** (le plus patient) qui prête et le **type 2** qui emprunte.

### Q3.1.2
> [!INDICATION]
> Condition d'équilibre du marché du crédit : somme des épargnes nettes nulle. Avec autant d'agents de chaque type, écrire $s_1 + s_2 = 0$ avec $s_i = y_1 - \Omega/(1+\delta_i)$.

> [!INDICATION]
> En déduire $\Omega$, puis $1+i^*$ via $\Omega = y_1 + y_2/(1+i^*)$. (La configuration supposée : type 1 prête, type 2 emprunte.)

#### Solution
À l'équilibre du marché du crédit, la somme des épargnes nettes est nulle. Avec autant d'agents de chaque type : $s_1 + s_2 = 0$, où $s_i = y_1 - \frac{\Omega}{1+\delta_i}$ et $\Omega = y_1 + \frac{y_2}{1+i^*}$. Ainsi :

$$2y_1 = \Omega\left(\frac{1}{1+\delta_1} + \frac{1}{1+\delta_2}\right)$$

$$\Omega = \frac{2y_1(1+\delta_1)(1+\delta_2)}{2+\delta_1+\delta_2}$$

et $y_1 + \frac{y_2}{1+i^*} = \Omega$ donne :

$$\boxed{1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}}$$

(valable dans la configuration où le type 1 prête et le type 2 emprunte, c'est-à-dire $\delta_1 > \delta^* > \delta_2$).

> [!METHODE]
> Marché du crédit à l'équilibre : offre de fonds (épargnes positives) = demande de fonds (épargnes négatives), soit somme des $s_i$ nulle ; le taux $i^*$ s'en déduit.

### Q3.1.3
> [!INDICATION]
> $\pi$ intervient-il dans $c_1^i = \Omega/(1+\delta_i)$ ou dans $s_i$ ? (regarder de quoi dépend $\Omega$). La condition d'équilibre dépend-elle de $\pi$ ?

> [!INDICATION]
> Interprétation : pourquoi, avec l'utilité log, la part de la richesse consacrée à $c_1$ est-elle indépendante du prix relatif $q$ ? Que devient le taux réel $r^*$ ?

#### Solution
Ni $c_1^i = \frac{\Omega}{1+\delta_i}$ ni $s_i = y_1 - \frac{\Omega}{1+\delta_i}$ ne dépendent de $\pi$ (seul $q$ dépend de $\pi$, et $\Omega = y_1 + \frac{y_2}{1+i}$ n'en dépend pas). La condition d'équilibre $s_1 + s_2 = 0$ est donc indépendante de $\pi$ :

$$\boxed{\text{quand } \pi \text{ augmente, } i^* \text{ est inchangé}}$$

Seul le taux réel $r^* = \frac{1+i^*}{1+\pi} - 1$ diminue. Explication : avec l'utilité log, la part de la richesse consacrée à $c_1$ est $\frac{1}{1+\delta}$, indépendante du prix relatif $q$ (effets de substitution et de revenu de $q$ sur $c_1$ se compensent exactement) ; la hausse de $\pi$ fait seulement pivoter la droite budgétaire autour de $(\Omega, 0)$, sans changer $c_1$ ni donc $s$.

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

> [!PIEGE]
> Ne pas confondre taux nominal $i^*$ (inchangé par $\pi$) et taux réel $r^* = (1+i^*)/(1+\pi) - 1$ (qui baisse quand $\pi$ augmente).

## Bilan

**Méthodes à retenir** :

- **Équilibre général (exercice)** : rendements constants + concurrence parfaite ⇒ prix = coût unitaire (profit nul) et dividendes nuls, donc revenu = revenu de facteur ; demandes de Cobb–Douglas (parts de budget constantes) ; quantités produites = quantités demandées ; vérifier que le marché du facteur se solde (Walras) : ici $x_1 + x_2 = 120$ = dotation totale. Résultats : $p_1 = 5$, $p_2 = 1/4$ ; $y_{11} = y_{12} = 16/3$, $y_{21} = 160/3$, $y_{22} = 640/3$ ; $y_1 = 32/3$, $y_2 = 800/3$, $x_1 = 160/3$, $x_2 = 200/3$.
- **Contrainte intertemporelle** : combiner les deux contraintes de période, actualiser à la période 1 : $c_1 + q c_2 = \Omega$, $q = \frac{1+\pi}{1+i}$, $\Omega = y_1 + \frac{y_2}{1+i}$ ; équilibre par tangence : TMS $= \frac{1+i}{1+\pi} = 1+r$ ; le point de dotation $E = (y_1, y_2/(1+\pi))$ est le pivot des variations de $i$, l'axe des abscisses $(\Omega, 0)$ celui des variations de $\pi$.
- **Multiplicateur** : $\lambda > 0$ par monotonie stricte ; $\lambda = \partial V/\partial\Omega$ = utilité marginale de la richesse actualisée (même interprétation qu'en statique, appliquée à $\Omega$).
- **Demandes marshalliennes explicites** ($u = \sqrt{c_1} + \delta\sqrt{c_2}$) : $c_1 = \frac{\Omega q}{q+\delta^2}$, $c_2 = \frac{\Omega\delta^2}{q(q+\delta^2)}$, seuil de prêt/emprunt $\delta^* = \frac{\sqrt{y_2(1+\pi)}}{(1+i)\sqrt{y_1}}$ ; signes des effets de $i$, $\delta$, $y_2$, $\pi$ (Q1.6.4–1.6.7), en n'oubliant pas que $\Omega$ dépend de $i$.
- **Contrainte coudée** (partie 2) : deux branches de pentes $-\frac{1+i_p}{1+\pi}$ et $-\frac{1+i_e}{1+\pi}$ se rejoignant en $E$ ; trois régimes décidés par le TMS au coude ; avec l'utilité log, $c_1 = \frac{\Omega_k}{1+\delta}$ sur la branche $k$ et seuils $\delta_p = \frac{y_2}{y_1(1+i_p)} > \delta_e = \frac{y_2}{y_1(1+i_e)}$.
- **Marché du crédit** (partie 3) : à taux commun, seuil unique $\delta^* = \frac{y_2}{y_1(1+i)}$ (le plus patient prête) ; équilibre par somme des épargnes nulle : $1+i^* = \frac{y_2(2+\delta_1+\delta_2)}{y_1(\delta_1+\delta_2+2\delta_1\delta_2)}$ (répartition 1:1), inchangé par $\pi$ (seul le taux réel baisse), et plus faible quand les agents patients (type 1) sont proportionnellement plus nombreux.

**Pré-requis à revoir** : équilibre général et profit nul (rendements constants) ; préférences Cobb–Douglas ; actualisation et taux d'intérêt réel ; TMS et tangence ; effets de substitution et de revenu (pivotements de la droite budgétaire) ; multiplicateur de Lagrange et théorème de l'enveloppe ; contraintes coudées ; équilibre d'un marché (offre = demande de fonds).

**Questions classiques transposables** : prix = coût unitaire et demandes Cobb–Douglas (exercice) ; contrainte intertemporelle et TMS = 1+r (Q1.1–1.2.3) ; prêteur/emprunteur et position par rapport au point de dotation (Q1.3.2, Q1.4) ; demandes marshalliennes et seuils sur $\delta$ (Q1.6, Q2.4) ; contrainte coudée et TMS au coude (Q2.2–2.3.2) ; taux d'équilibre d'un marché du crédit (Q3.1.2–3.1.4).
