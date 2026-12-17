# Bac technologique STL — Mathématiques — Polynésie 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/07b5cac8bb6ede6337377603cccc9d5cb8ee6fe9#diff-01504bd8acc0e2f2c5708700f9f25b56236b825f254a6fef07f02f08d2c7bfcb) |

## Présentation du sujet

L’épreuve de spécialité dure trois heures. L’exercice 1 associe lecture graphique et modèle exponentiel. L’exercice 2 étudie la rentabilité de panneaux photovoltaïques et leur résistance à la grêle. L’exercice 3 mobilise dérivation, logarithmes, programmation et intégration. L’exercice 4 relie les échanges d’électrons à la charge débitée par une pile.

Les lectures graphiques et les calculs du rendement et de la charge sont des questions courtes. Prévoir davantage de temps pour justifier les estimations de l’exercice 2. Une répartition possible est de 30 minutes pour chacun des exercices 1 et 3, 55 minutes pour l’exercice 2 et 40 minutes pour l’exercice 4. Les 25 minutes restantes servent à lire le sujet, à relire les calculs et à vérifier les documents réponse.

## Exercice 1 — Décomposition de l’eau oxygénée

Le même seuil de concentration sert à comparer les mesures de DR1 et les valeurs calculées avec $y$.

### Q1

> [!INDICATION]
> Chercher la concentration qui correspond à une division par deux de la concentration initiale.

> [!INDICATION]
> Partir de cette concentration sur l’axe des ordonnées et rejoindre la courbe selon une droite parallèle à l’axe des temps.

#### Solution

Le temps de demi-réaction est ici la durée au bout de laquelle la concentration en peroxyde d’hydrogène est divisée par deux. La concentration à repérer sur DR1 est donc

$$
\begin{aligned}
C(t_{1/2}) &= \frac{C(0)}{2}\\
           &= 0{,}10\,\mathrm{mol}\cdot\mathrm{L}^{-1}.
\end{aligned}
$$

Depuis cette ordonnée, tracer une horizontale jusqu’à la courbe. Depuis leur intersection, tracer une verticale jusqu’à l’axe des temps. On lit **$t_{1/2}\approx 250$ jours**. Le tableau confirme que le seuil est franchi entre 150 jours, où la concentration vaut $0{,}13\,\mathrm{mol}\cdot\mathrm{L}^{-1}$, et 300 jours, où elle vaut $0{,}085\,\mathrm{mol}\cdot\mathrm{L}^{-1}$.

### Q2

> [!INDICATION]
> Utiliser le taux de variation instantané de la concentration. Quel signe doit avoir une vitesse de disparition lorsque cette concentration baisse ?

#### Solution

La dérivée $C'(t)$ mesure la variation instantanée de la concentration. Elle est négative lorsque la courbe descend. On prend son opposé pour exprimer une vitesse de disparition positive.

$$
\boxed{v=-\frac{\mathrm{d}C}{\mathrm{d}t}}.
$$

La vitesse est exprimée en $\mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{j}^{-1}$ puisque $t$ est exprimé en jours.

### Q3

> [!INDICATION]
> Reconnaître une équation différentielle dans laquelle la dérivée est proportionnelle à la fonction.

> [!INDICATION]
> Une fois la forme générale obtenue, évaluer la solution à l’instant initial.

#### Solution

Pour une constante $a$, les solutions de $z'=az$ sont de la forme $z(t)=A\mathrm{e}^{at}$. Ici, on pose $k=2{,}77\times 10^{-3}$ et l’équation $y'=-ky$ donne

$$
y(t)=A\mathrm e^{-kt}.
$$

L’exponentielle vaut 1 en zéro, donc $A=y(0)$. L’énoncé donne $y(0)=0{,}20$.

$$
\boxed{y(t)=0{,}20\,\mathrm{e}^{-2{,}77\times 10^{-3}t}}
$$

pour tout $t\ge 0$.

> [!PIEGE]
> Le signe du coefficient dans l’équation différentielle se retrouve dans l’exposant. Ici, une concentration qui décroît correspond à un coefficient négatif.

### Q4

> [!INDICATION]
> Étudier d’abord ce que devient l’exposant $-kt$ quand $t$ augmente indéfiniment.

#### Solution

Le coefficient $k$ est strictement positif, donc $-kt\to-\infty$ quand $t\to+\infty$. Comme l’exponentielle tend vers zéro en $-\infty$, la multiplication par $0{,}20$ conserve cette limite.

$$
\boxed{\lim_{t\to+\infty}y(t)=0}
$$

### Q5

> [!INDICATION]
> Isoler le facteur exponentiel en divisant par la concentration initiale.

> [!INDICATION]
> Appliquer la fonction réciproque de l’exponentielle aux deux membres, puis isoler $t$.

#### Solution

On cherche l’instant où $y(t)=0{,}10$. En divisant par $0{,}20$, l’équation devient

$$
\mathrm e^{-kt}=\frac{1}{2}.
$$

Pour tout réel $u$, on a $\ln(\mathrm e^u)=u$. Les deux membres étant positifs, on peut prendre leur logarithme népérien.

$$
\begin{aligned}
-kt &= \ln\!\left(\frac12\right)\\
    &= -\ln(2).
\end{aligned}
$$

Le coefficient $k$ est non nul. La solution est unique et positive.

$$
\begin{aligned}
t &= \boxed{\frac{\ln(2)}{2{,}77\times 10^{-3}}}\\
  &\approx \boxed{250\,\text{jours}}.
\end{aligned}
$$

### Q6

> [!INDICATION]
> Comparer séparément l’instant de franchissement du seuil et l’évolution des concentrations aux temps les plus grands.

#### Solution

La courbe expérimentale et le modèle donnent tous deux **environ 250 jours** pour atteindre le seuil de $0{,}10\,\mathrm{mol}\cdot\mathrm{L}^{-1}$. Aux temps les plus grands, les points expérimentaux se rapprochent de l’axe des temps. Le tableau donne encore $0{,}010\,\mathrm{mol}\cdot\mathrm{L}^{-1}$ au bout de $1\,250$ jours, à comparer à la valeur du modèle au même instant.

$$
y(1\,250)\approx 6{,}3\times 10^{-3}\,\mathrm{mol}\cdot\mathrm{L}^{-1}.
$$

La décroissance mesurée est **compatible avec la limite théorique nulle**. Une limite à l’infini reste une prédiction du modèle, puisque l’expérience s’arrête à un temps fini.

## Exercice 2 — Les panneaux photovoltaïques autonomes

### Partie A — Étude de rentabilité

On calcule le rendement avec les puissances en conditions standard, puis le coût évité avec le relevé d’énergie hebdomadaire.

### Q1

> [!INDICATION]
> Pour chaque flèche de DR2, identifier ce qui entre dans le kit, ce qui est utilisable par le réseau et ce qui est dissipé dans l’environnement.

#### Solution

Le kit est le convertisseur. Chaque flèche de DR2 porte la forme d’énergie transférée.

| Flèche | Forme d’énergie transférée |
| --- | --- |
| Soleil → Kit | Énergie lumineuse ou rayonnante |
| Kit → Réseau électrique | Énergie électrique utile |
| Kit → Environnement | Énergie thermique dissipée |

### Q2

> [!INDICATION]
> L’unité de l’éclairement énergétique indique quelle puissance est reçue par mètre carré. Utiliser ensuite la surface totale.

#### Solution

L’éclairement énergétique $E$ est une puissance par unité de surface. Pour des panneaux d’aire totale $S$, sous l’éclairement uniforme des conditions standard,

$$
\begin{aligned}
P_{\mathrm{lum}} &= ES\\
                 &= (1\,000\times 3{,}92)\,\mathrm{W}\\
                 &= \boxed{3\,920\,\mathrm{W}}.
\end{aligned}
$$

Le produit des unités $\mathrm{W}\cdot\mathrm{m}^{-2}$ et $\mathrm{m}^{2}$ donne bien des watts.

### Q3

> [!INDICATION]
> Repérer laquelle des deux puissances est utile et laquelle est reçue. Le rendement traduit la part de la puissance reçue qui est utile.

#### Solution

La puissance utile est celle que le kit fournit sous forme électrique. Le rapport des deux puissances, exprimées dans la même unité, est sans unité.

$$
\begin{aligned}
\eta &= \frac{P_{\text{élec}}}{P_{\mathrm{lum}}}\\
     &= \frac{600}{3\,920}\\
     &\approx \boxed{15{,}3\,\%}.
\end{aligned}
$$

**Environ 15 % de la puissance lumineuse incidente est convertie en électricité** dans ces conditions. Une partie de la puissance restante est dissipée sous forme de chaleur.

### Q4

> [!INDICATION]
> Convertir le relevé de production en kilowattheures, l’unité employée pour la facturation.

> [!INDICATION]
> Pour estimer une économie sur un an, préciser ce que l’on suppose sur la production des autres semaines et sur la part consommée par le foyer.

#### Solution

La figure de la page 4 indique $14\,600\,\mathrm{Wh}$ sur la semaine du 3 au 9 juillet 2023. Un kilowattheure vaut $1\,000\,\mathrm{Wh}$. L’énergie hebdomadaire produite est donc $E_{\mathrm{hebdo}}=14{,}6\,\mathrm{kWh}$.

On prend cette semaine comme représentative de la production hebdomadaire moyenne. Sur 52 semaines, l’énergie produite est estimée à

$$
\begin{aligned}
E_{\mathrm{ann}} &= 52 E_{\mathrm{hebdo}}\\
                 &= (52\times 14{,}6)\,\mathrm{kWh}\\
                 &= 759{,}2\,\mathrm{kWh}.
\end{aligned}
$$

On suppose que le foyer consomme toute cette énergie et économise le prix $p$ du kilowattheure sur chaque kilowattheure produit. L’économie annuelle vaut alors

$$
\begin{aligned}
A_{\mathrm{ann}} &= p E_{\mathrm{ann}}\\
                 &= (0{,}21\times 759{,}2)\,\text{euros}\\
                 &\approx 159\,\text{euros}.
\end{aligned}
$$

Le coût $C_{\mathrm{achat}}$ est remboursé quand l’économie cumulée l’atteint. Avec le montant annuel calculé avant arrondi,

$$
\begin{aligned}
T &= \frac{C_{\mathrm{achat}}}{A_{\mathrm{ann}}}\\
  &= \frac{1\,200}{0{,}21\times 759{,}2}\,\text{ans}\\
  &\approx \boxed{7{,}5\,\text{ans}}.
\end{aligned}
$$

L’estimation est **inférieure à dix ans**. Sa portée dépend de la représentativité d’une semaine de juillet et des économies effectivement réalisées par le foyer.

> [!METHODE]
> Une puissance en watts décrit un débit d’énergie. Pour calculer une dépense au prix du kilowattheure, partir d’une énergie en kilowattheures sur la période considérée.

### Partie B — Résistance à la grêle

Le bilan d’énergie pour la chute libre sert de point de départ avant d’introduire les forces exercées par l’air.

### Q5

> [!INDICATION]
> À l’instant du départ, repérer laquelle des deux contributions à l’énergie mécanique s’annule.

#### Solution

L’énergie mécanique est la somme de l’énergie cinétique $\frac12 mv^2$ et de l’énergie potentielle de pesanteur $mgz$. En $N$, le grêlon est immobile et son altitude vaut $h$.

$$
\boxed{E_{\mathrm m}(N)=mgh}
$$

### Q6

> [!INDICATION]
> Utiliser le choix du niveau de référence imposé par le sujet et repérer la vitesse au point d’arrivée.

#### Solution

Au point $O$, l’énergie potentielle de pesanteur s’annule puisque l’altitude est nulle. L’énergie mécanique se réduit à l’énergie cinétique.

$$
\boxed{E_{\mathrm m}(O)=\frac12 mv_O^2}
$$

### Q7

> [!INDICATION]
> Relier les deux expressions d’énergie obtenues en Q5 et Q6. Repérer le facteur commun avant d’isoler la hauteur.

#### Solution

En chute libre, le poids est la seule force. L’énergie mécanique se conserve, donc $E_{\mathrm m}(N)=E_{\mathrm m}(O)$. Avec Q5 et Q6,

$$
mgh=\frac12 mv_O^2.
$$

En simplifiant par $m$ puis en divisant par $g$, on obtient

$$
\boxed{h=\frac{v_O^2}{2g}}.
$$

### Q8

> [!INDICATION]
> Introduire dans la formule précédente la vitesse d’impact spécifiée par la norme. Comparer la hauteur obtenue aux altitudes de formation de la grêle.

#### Solution

La vitesse d’impact retenue est $v_O=23\,\mathrm{m}\cdot\mathrm{s}^{-1}$. Selon le modèle de chute libre,

$$
\begin{aligned}
h &= \frac{23^2}{2\times9{,}81}\,\mathrm{m}\\
  &\approx \boxed{27\,\mathrm{m}}.
\end{aligned}
$$

En chute libre, **27 m de chute suffiraient** pour atteindre cette vitesse à partir du repos. Les altitudes de formation indiquées vont de $1\,000$ à $10\,000\,\mathrm{m}$. Sur les hauteurs de chute envisagées, le modèle ne permet donc pas d’expliquer une vitesse d’arrivée de l’ordre de celle de la norme. Il faut tenir compte de l’action de l’air.

### Q9

> [!INDICATION]
> Calculer la poussée et le poids dans la même unité, en convertissant la masse en kilogrammes.

> [!INDICATION]
> Pour décider si une force est négligeable devant l’autre, examiner le rapport de leurs valeurs.

#### Solution

La poussée d’Archimède est dirigée vers le haut et vaut le poids du volume d’air déplacé. Son intensité est

$$
\begin{aligned}
F_A &= \rho_{\mathrm{air}} V g\\
    &= (1{,}22\times 8{,}2\times 10^{-6}\times 9{,}81)\,\mathrm{N}\\
    &\approx 9{,}8\times 10^{-5}\,\mathrm{N}.
\end{aligned}
$$

La masse du grêlon vaut $7{,}53\times 10^{-3}\,\mathrm{kg}$. Son poids, dirigé vers le bas, a pour valeur

$$
\begin{aligned}
P &= mg\\
  &= (7{,}53\times 10^{-3}\times 9{,}81)\,\mathrm{N}\\
  &\approx 7{,}39\times 10^{-2}\,\mathrm{N}.
\end{aligned}
$$

$$
\begin{aligned}
\frac{F_A}{P} &= \frac{\rho_{\mathrm{air}}V}{m}\\
              &\approx 1{,}3\times 10^{-3}.
\end{aligned}
$$

**La poussée représente environ 0,13 % du poids**. On peut la négliger devant celui-ci dans le modèle du mouvement.

### Q10

> [!INDICATION]
> Appliquer la formule du régime permanent en gardant les unités du système international. Comparer le résultat arrondi à la vitesse de la norme.

#### Solution

En régime permanent, la vitesse est constante. La somme des forces est donc nulle. En négligeant la poussée d’Archimède, la force de frottement, dirigée vers le haut, compense le poids.

$$
k v_{\mathrm{rp}}^2=mg.
$$

Avec le coefficient $k=1{,}4\times 10^{-4}\,\mathrm{kg}\cdot\mathrm{m}^{-1}$ et la masse en kilogrammes,

$$
\begin{aligned}
v_{\mathrm{rp}} &= \sqrt{\frac{mg}{k}}\\
                &= \sqrt{\frac{7{,}53\times 10^{-3}\times 9{,}81}{1{,}4\times10^{-4}}}\,\mathrm{m}\cdot\mathrm{s}^{-1}\\
                &\approx \boxed{23\,\mathrm{m}\cdot\mathrm{s}^{-1}}.
\end{aligned}
$$

La valeur calculée est **cohérente avec les $23\,\mathrm{m}\cdot\mathrm{s}^{-1}$ retenus pour le test**.

## Exercice 3 — Mathématiques

La première question exploite la courbe de $f'$. Les suivantes utilisent la formule de $f$.

### Q1

> [!INDICATION]
> Observer de quel côté de l’axe des abscisses se trouve la courbe de la dérivée juste avant et juste après $B$.

> [!INDICATION]
> Traduire le signe de $f'$ en variations de $f$ de part et d’autre de l’abscisse de $B$.

#### Solution

Juste à gauche de $0{,}5$, la courbe est sous l’axe des abscisses, donc $f'$ est négative et $f$ décroît. Juste à droite, $f'$ est positive et $f$ croît.

La fonction admet un **minimum local** en $0{,}5$. Des valeurs prises juste à droite sont supérieures à $f(0{,}5)$, donc **l’affirmation est fausse**.

> [!PIEGE]
> L’égalité $f'(0{,}5)=0$ indique un point stationnaire. Pour décider s’il y a un extremum, lire le signe de la dérivée de chaque côté du point.

### Q2

> [!INDICATION]
> Après avoir remplacé $x$ par $\ln(4)$, utiliser la relation entre $\mathrm e^x$ et $\ln(x)$ et écrire 4 comme une puissance de 2.

#### Solution

Pour $a>0$, on a $\mathrm e^{\ln(a)}=a$. La règle $\ln(a^n)=n\ln(a)$ donne $\ln(4)=2\ln(2)$ en écrivant 4 comme le carré de 2.

$$
\begin{aligned}
f(\ln(4)) &= \bigl(2\ln(4)-3\bigr)\mathrm e^{\ln(4)}\\
          &= 4\bigl(4\ln(2)-3\bigr)\\
          &= \boxed{16\ln(2)-12}.
\end{aligned}
$$

### Q3

> [!INDICATION]
> Chercher les limites des deux facteurs de $f$ séparément et utiliser une règle de calcul de limites.

#### Solution

On calcule les deux limites.

$$
\begin{aligned}
\lim_{x\to+\infty}(2x-3) &= +\infty\\
\lim_{x\to+\infty}\mathrm e^x &= +\infty.
\end{aligned}
$$

Par la règle de la limite d’un produit,

$$
\boxed{\lim_{x\to+\infty}f(x)=+\infty}
$$

### Q4

> [!INDICATION]
> Reformuler la propriété à atteindre comme la négation de la condition de poursuite de la boucle.

> [!INDICATION]
> Examiner ce que représente $i$ au premier échec du test de la boucle.

#### Solution

On veut s’arrêter dès que $f(i)\ge 25$. La boucle se poursuit sous la condition $f(i)<25$. Le **programme n° 1** affiche l’indice courant, le premier pour lequel le test devient faux.

```python
i = 0
while f(i) < 25:
    i = i + 1
print(i)
```

Pour tout entier $i\le 1$, le facteur $2i-3$ est négatif et $\mathrm e^i$ est positif. La recherche peut donc commencer à 0. On a $f(2)=\mathrm e^2$, soit environ 7,39. Puis $f(3)=3\mathrm e^3$, soit environ 60,26.

Le plus petit entier recherché est donc **3**.

> [!PIEGE]
> Le programme n° 3 utilise le même test, mais affiche l’indice précédent avec `print(i - 1)`. Les programmes n° 2 et n° 4 utilisent un test faux dès l’indice initial et s’arrêtent avant d’examiner les indices suivants.

### Q5a

> [!INDICATION]
> Dériver le produit qui définit $F$. Factoriser ensuite par l’exponentielle.

#### Solution

Une primitive de $f$ est une fonction dont la dérivée vaut $f$. Pour dériver $F$, on utilise

$$
(uv)'=u'v+uv'.
$$

On pose $u(x)=2x-5$ et $v(x)=\mathrm e^x$. La dérivée de $u$ vaut 2 et celle de $v$ est $v$. Pour tout réel $x$,

$$
\begin{aligned}
F'(x) &= 2\mathrm e^x + (2x-5)\mathrm e^x\\
      &= (2x-3)\mathrm e^x\\
      &= f(x).
\end{aligned}
$$

**$F$ est donc une primitive de $f$ sur $\mathbb R$.**

### Q5b

> [!INDICATION]
> Évaluer la primitive précédente aux deux bornes indiquées et respecter leur ordre dans la soustraction.

#### Solution

Comme $f$ est continue, on peut calculer l’intégrale avec la primitive $F$. On a $F(2)=-\mathrm e^2$ et $F(0)=-5$, puisque $\mathrm e^0=1$. On soustrait la valeur à la borne inférieure de la valeur à la borne supérieure.

$$
\begin{aligned}
\int_0^2 f(x)\,\mathrm{d}x &= F(2)-F(0)\\
                           &= -\mathrm e^2-(-5)\\
                           &= \boxed{5-\mathrm e^2}.
\end{aligned}
$$

## Exercice 4 — La pile au citron

Les demi-équations situent les échanges d’électrons et donnent le rapport entre électrons transférés et ions consommés.

### Q1

> [!INDICATION]
> Écrire une demi-équation pour chacun des couples et repérer de quel côté apparaissent les électrons.

#### Solution

Un réducteur cède des électrons. Le zinc de la lame, à l’état solide, s’oxyde en ions zinc.

$$
\mathrm{Zn(s)}\longrightarrow\mathrm{Zn^{2+}(aq)}+2\mathrm e^-.
$$

Un oxydant capte des électrons. Les ions hydrogène sont réduits en dihydrogène sur l’électrode de cuivre.

$$
2\mathrm{H^+(aq)}+2\mathrm e^-\longrightarrow\mathrm{H_2(g)}.
$$

Le **réducteur est $\mathrm{Zn(s)}$** et l’**oxydant est $\mathrm{H^+(aq)}$**.

### Q2

> [!INDICATION]
> Repérer le rôle des ions hydrogène dans le bilan de réaction et relier leur concentration à l’acidité du jus.

#### Solution

Les ions $\mathrm{H^+}$ sont consommés à la cathode. Leur concentration diminue dans le modèle du sujet. Si $c$ est la valeur numérique de leur concentration en $\mathrm{mol}\cdot\mathrm{L}^{-1}$, alors

$$
\mathrm{pH}=-\log_{10}(c).
$$

La fonction $-\log_{10}$ est décroissante sur les réels strictement positifs. **Le pH augmente et le jus devient moins acide.**

### Q3

> [!INDICATION]
> Partir de l’électrode où l’oxydation libère des électrons et suivre leur trajet à travers le récepteur.

> [!INDICATION]
> Utiliser la convention de sens du courant dans les conducteurs métalliques.

#### Solution

L’oxydation se produit sur la lame de zinc. DR3 la montre à gauche. Elle est **l’anode, borne négative**. La réduction se produit sur la lame de cuivre, à droite. Elle est **la cathode, borne positive**.

- Pour les **électrons**, tracer une flèche vers le haut sur la branche du zinc, une flèche de gauche à droite dans le récepteur et une flèche vers le bas sur la branche du cuivre.
- Pour le **courant conventionnel**, tracer les flèches dans l’autre sens sur ce trajet. Le courant remonte du cuivre, traverse le récepteur de droite à gauche et redescend vers le zinc.

> [!METHODE]
> L’anode est le siège de l’oxydation et la cathode celui de la réduction. Dans une pile qui débite, l’anode fournit les électrons au circuit extérieur.

### Q4

> [!INDICATION]
> Convertir la durée en secondes et l’intensité en ampères, puis utiliser la relation entre charge, intensité constante et durée.

#### Solution

Un ampère correspond à un coulomb par seconde. On convertit la durée en secondes et l’intensité en ampères.

$$
\begin{aligned}
\Delta t &= (5\times 60+40)\,\mathrm{s}\\
         &= 340\,\mathrm{s}.
\end{aligned}
$$

$$
I=11{,}7\times 10^{-3}\,\mathrm{A}.
$$

Ainsi, la charge débitée vaut

$$
\begin{aligned}
Q &= I\Delta t\\
  &= (11{,}7\times 10^{-3}\times 340)\,\mathrm C\\
  &= 3{,}978\,\mathrm C\\
  &\approx \boxed{4{,}0\,\mathrm C}.
\end{aligned}
$$

### Q5

> [!INDICATION]
> La constante de Faraday donne la valeur de la charge portée par une mole d’électrons. S’en servir pour passer des coulombs aux moles.

> [!INDICATION]
> Revenir à l’équation à la cathode et comparer les coefficients des électrons et des ions hydrogène.

#### Solution

Une mole d’électrons transférés correspond à une charge de valeur $F$. Pour une charge totale $Q$, la quantité d’électrons transférés vaut

$$
n(\mathrm e^-)=\frac{Q}{F}.
$$

La réduction de Q1 consomme deux ions $\mathrm{H^+}$ pour deux électrons. Le rapport stœchiométrique entre la quantité d’ions consommés et celle des électrons transférés vaut donc 1. En conservant la valeur de la charge avant arrondi,

$$
\begin{aligned}
n(\mathrm{H^+}) &= n(\mathrm e^-)\\
                &= \frac{3{,}978}{96\,500}\,\mathrm{mol}\\
                &\approx \boxed{4{,}1\times 10^{-5}\,\mathrm{mol}}.
\end{aligned}
$$

> [!PIEGE]
> Comparer les coefficients de l’électron et de l’espèce demandée. Celui de $\mathrm{H_2}$ est 1, tandis que celui des ions $\mathrm{H^+}$ vaut 2.

## Bilan

- Revoir le signe de la dérivée, les règles de calcul du logarithme et la formule d’évaluation d’une intégrale par une primitive.
- Pour comparer expérience et modèle, fixer le même seuil dans les deux démarches. Dans la boucle de l’exercice 3, parcourir les entiers $i$ dans l’ordre croissant et s’arrêter au premier pour lequel $f(i)\ge 25$.
- Distinguer puissance et énergie, et justifier les hypothèses d’une extrapolation annuelle. Pour un bilan mécanique, préciser la référence d’altitude et les forces retenues.
- Passer des coulombs aux moles d’électrons, puis aux moles de l’espèce demandée grâce aux coefficients de la demi-équation.
