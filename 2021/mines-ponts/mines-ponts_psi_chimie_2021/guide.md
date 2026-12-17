# Mines-Ponts PSI — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a5192d3946f1eb21d82a8a75ca9e9f8572955fa1#diff-1b99d5b800979d21d5b40bc7af8b1a33a3a766fca49f64dbb21b5c91557f9bb1) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2021 : **1 h 30, calculatrice interdite**, énoncé de 5 pages en 5 parties indépendantes et **23 questions**, toutes centrées sur l'élément **strontium** (un même fil conducteur : structure de l'atome, du cristal et des espèces en solution, désintégration du ⁹⁰Sr, thermodynamique de SrCO₃, et une application électrochimique originale, la « batterie nucléaire à eau »).

**Découpage et notions mobilisées** :

- **A) Structure électronique (Q1–Q3)** : configuration électronique (règle de Klechkowski, cœur de gaz noble), énergies d'ionisation, schéma de Lewis et formes de résonance ;
- **B) Cristallographie (Q4–Q6)** : réseau CFC, sites tétraédriques, coordinence, contact ionique et rayon ionique ;
- **C) Cinétique (Q7–Q9)** : désintégration β⁻, loi de décroissance d'ordre 1, demi-vie, activité en Bq ;
- **D) Thermodynamique du carbonate de strontium (Q10–Q16)** : diagramme de prédominance acide/base, $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $\ln K = -\Delta_r G^\circ/RT$, produit de solubilité, loi de Henry, relation de Van't Hoff, combinaison de constantes d'équilibre ;
- **E) Batterie nucléaire à base d'eau (Q17–Q23)** : montage à trois électrodes et potentiostat, pile à combustible alcaline, équilibrage en milieu basique, formule de Nernst, surtensions, courbes intensité–potentiel, loi de Faraday.

**Difficulté et gestion du temps** : 23 questions en 90 minutes, soit environ 4 minutes par question — il faut avancer sans se bloquer. Les questions rapides et sûres : Q1–Q3, Q4, Q7, Q10, Q14, Q18, Q20 (calcul direct), Q23. Les questions qui demandent plus de soin : Q11 (calcul thermodynamique complet), Q12 (hydrolyse du carbonate), Q15–Q16 (combinaison d'équilibres, puis racine cubique), Q21 (allure des courbes). **Questions abordables à ne pas laisser passer** : Q1–Q3, Q7–Q8, Q10, Q12, Q14, Q18, Q20, Q22.

## A) Structure électronique

Cette partie fixe les espèces chimiques de tout le sujet. **Rappel de cours** : la règle de Klechkowski remplit les sous-couches par $n+\ell$ croissants, et à $n+\ell$ égal par $n$ croissant ; un cœur de gaz noble est particulièrement stable. Les alcalino-terreux ont tous une configuration de valence $ns^2$ et des propriétés chimiques voisines.

### Q1
> [!INDICATION]
> Lire $Z$ sur la position dans la classification (5ᵉ ligne, 2ᵉ colonne), puis remplir jusqu'à $Z$ en partant du cœur $[\mathrm{Kr}]$.

> [!INDICATION]
> L'élément juste au-dessus appartient à la même colonne, une période plus haut : lequel, et quelle configuration ?

> [!INDICATION]
> Pour la substitution Sr/Ca : comparer les configurations de valence, les charges des ions formés et les rayons ioniques ; penser au minéral de l'os (hydroxyapatite).

#### Solution
$Z = 38$ : après le cœur $[\mathrm{Kr}]$ (36 électrons), il reste 2 électrons placés dans $5s$ :

$$\boxed{\mathrm{Sr} : [\mathrm{Kr}]\,5s^2}$$

L'élément au-dessus est le **calcium** ($Z = 20$) :

$$\boxed{\mathrm{Ca} : [\mathrm{Ar}]\,4s^2}$$

Même colonne donc même valence $ns^2$ et ions de même charge $+2$ ; les rayons ioniques sont voisins ($r(\mathrm{Sr^{2+}}) \approx 118$ pm, $r(\mathrm{Ca^{2+}}) \approx 100$ pm en coordinence 6). Dans l'os, $\mathrm{Sr^{2+}}$ occupe les sites de $\mathrm{Ca^{2+}}$ (même charge) et y est retenu par les métabolismes du calcium : il s'y substitue et provoque des troubles osseux.

### Q2
> [!INDICATION]
> Quels électrons partent le plus facilement ? Quelle configuration reste-t-il alors ?

> [!INDICATION]
> Comparer l'énergie à fournir pour arracher un 3ᵉ électron (cœur $4p$ plein) à celle des deux premiers.

#### Solution
Perdre les deux électrons $5s$ laisse le cœur $[\mathrm{Kr}]$ (gaz noble, très stable) ; la troisième ionisation casserait ce cœur plein et coûte beaucoup plus cher. D'où :

$$\boxed{\mathrm{Sr^{2+}} : [\mathrm{Kr}]}$$

Le degré d'oxydation $+2$ est quasi exclusif.

> [!METHODE]
> Pour un alcalino-terreux, compter les électrons de valence et chercher la configuration du gaz noble qui le précède.

### Q3
> [!INDICATION]
> Dénombrer les électrons de valence de $\mathrm{CO_3^{2-}}$ (4 pour C, 6 par O, + 2 pour la charge).

> [!INDICATION]
> Placer C au centre, répartir les doublets pour satisfaire l'octet de chaque atome, puis calculer les charges formelles de chaque structure limite.

> [!INDICATION]
> Les trois oxygènes peuvent-ils échanger leurs rôles sans déplacer les noyaux ?

#### Solution
On compte $4+3\times 6+2=24$ électrons de valence, soit 12 doublets. L'octet du carbone impose quatre doublets liants à répartir entre trois oxygènes. Les trois positions possibles de la double liaison $\mathrm{C=O}$ donnent trois formes mésomères équivalentes.

```text
       :O:               ..               ..
        ║               :O:⁻             :O:⁻
    ..  ║   ..       ..  │   ..       ..  │   ..
  ⁻:O───C───O:⁻  ↔   O═══C───O:⁻  ↔ ⁻:O───C═══O
    ..      ..       ..      ..       ..      ..
```

Chaque paire de points représente un doublet non liant. L’oxygène doublement lié en porte deux et chaque oxygène simplement lié en porte trois.

Charges formelles : C = 0, O doublement lié = 0, O simplement lié = $-1$ (total $-2$). L'hybride de résonance est **plan** (angles 120°) avec trois liaisons $\mathrm{C-O}$ équivalentes d'ordre $\frac{4}{3}$.

> [!PIEGE]
> Ne pas oublier les 2 électrons de la charge dans le décompte, et ne pas laisser une forme avec un carbone à 10 électrons : l'octet du carbone impose exactement une double liaison.

## B) Cristallographie

Le fluorure de strontium adopte la structure « fluorine » $\mathrm{CaF_2}$. **Rappel de cours** : dans un réseau CFC, il y a 4 entités par maille et 8 sites tétraédriques (chacune des trois coordonnées réduites vaut $\frac14$ ou $\frac34$) ; la coordinence d'un ion est le nombre de ses plus proches voisins de charge opposée ; deux ions sont au contact lorsque la distance qui les sépare vaut la somme de leurs rayons.

### Q4
> [!INDICATION]
> Combien de $\mathrm{Sr^{2+}}$ dans une maille CFC (coins et faces) ? Combien de sites tétraédriques offre un réseau CFC ?

> [!INDICATION]
> Quelle stœchiométrie impose $\mathrm{SrF_2}$ ? La neutralité de la maille est-elle alors assurée ?

#### Solution
Maille CFC de cations : $8\times\frac18 + 6\times\frac12 = 4$ ions $\mathrm{Sr^{2+}}$ ; le réseau CFC offre **8 sites tétraédriques**. $\mathrm{SrF_2}$ exige 8 $\mathrm{F^-}$ par maille, et $4\times(+2) + 8\times(-1) = 0$ : **les 8 sites tétraédriques sont tous occupés** (les sites octaédriques restent vides).

### Q5
> [!INDICATION]
> Écrire les coordonnées des $\mathrm{Sr^{2+}}$ (CFC) puis des 8 sites tétraédriques de type $(\frac14,\frac14,\frac14)$.

> [!INDICATION]
> Coordinence de $\mathrm{Sr^{2+}}$ : combien de $\mathrm{F^-}$ aux sommets du cube dont le $\mathrm{Sr^{2+}}$ est le centre ? Et pour $\mathrm{F^-}$ ?

#### Solution
Projection sur le plan $(x,y)$. Les lettres repèrent les ions superposés et la légende donne leurs cotes $z/a$.

```text
y/a
  1     A─────────B─────────A
        │                   │
 3/4    │    F         F    │
        │                   │
 1/2    B         A         B
        │                   │
 1/4    │    F         F    │
        │                   │
  0     A─────────B─────────A
        0   1/4  1/2  3/4   1   x/a

A : Sr²⁺ à 0 et 1       B : Sr²⁺ à 1/2
F : F⁻ à 1/4 et 3/4
```

Coordinence de $\mathrm{Sr^{2+}}$ : **8** (cubique, les 8 $\mathrm{F^-}$ des huitièmes de cube) ; coordinence de $\mathrm{F^-}$ : **4** (tétraédrique, les 4 $\mathrm{Sr^{2+}}$ les plus proches).

> [!METHODE]
> Dans une structure ionique, la coordinence se lit directement sur la maille : compter les voisins de charge opposée à distance minimale.

### Q6
> [!INDICATION]
> Où se trouve le contact $\mathrm{Sr^{2+}}$–$\mathrm{F^-}$ dans la maille ? (indice : coin $(0,0,0)$ et site $(\frac14,\frac14,\frac14)$)

> [!INDICATION]
> Exprimer cette distance en fonction de $a$, égaler à $r + R$, et isoler $r$.

#### Solution
La distance du sommet au centre du petit cube d'arête $a/2$ vaut la moitié de sa diagonale.

$$r + R = \frac{\sqrt{3}}{4}\,a$$

$$r = (144\sqrt{3} - 132)\ \mathrm{pm}$$

$$\boxed{r \approx 117\ \mathrm{pm}}$$

L'approximation $\sqrt{3}\simeq 7/4$ fournie pour le calcul à la main donne $r\simeq 120\ \mathrm{pm}$.

> [!PIEGE]
> La diagonale du petit cube mesure $a\sqrt{3}/2$. Le contact entre cation et anion n'en occupe que la moitié, soit $a\sqrt{3}/4$.

## C) Cinétique

Le ⁹⁰Sr se désintègre par émission $\beta^-$ avec une demi-vie de 30 ans. **Rappel de cours** : pour une réaction nucléaire d'ordre 1, $A(t) = A_0 e^{-\lambda t}$ avec $\lambda = \ln 2/t_{1/2}$ ; l'activité s'exprime en becquerels (1 Bq = 1 désintégration par seconde) ; $A(t) = A_0/2$ après une demi-vie.

### Q7
> [!INDICATION]
> Dans une désintégration $\beta^-$, comment équilibrer les nombres de masse et les charges entre le noyau père, le noyau fils et les particules émises ?

#### Solution
$Z(\mathrm{Sr}) = 38$ et $A = 90$ (52 neutrons) ; l'yttrium a $Z = 39$ :

$$\boxed{{}^{90}_{38}\mathrm{Sr} \longrightarrow {}^{90}_{39}\mathrm{Y} + {}^{0}_{-1}\mathrm{e}^{-} + \bar{\nu}}$$

### Q8
> [!INDICATION]
> Écrire $A(t) = A_0 e^{-\lambda t}$ avec $\lambda = \ln2/t_{1/2}$.

> [!INDICATION]
> Combien d'années entre 1986 et 2016 ? Combien de demi-vies cela représente-t-il ?

#### Solution
On interprète « temps d'activité » comme l'**activité résiduelle** du strontium 90 en 2016, puisque la question suivante fixe un seuil en becquerels.

$2016 - 1986 = 30$ ans $= t_{1/2}$ : l'activité est divisée par 2.

$$A(2016) = \frac{A_0}{2} = \frac{8\,000\ \mathrm{TBq}}{2}$$

$$\boxed{A(2016) \approx 4\,000\ \mathrm{TBq} = 4\times 10^{15}\ \mathrm{Bq}}$$

### Q9
> [!INDICATION]
> Exprimer $t$ en fonction de $\ln(A_0/A)$ et de $\lambda$ ; poser le rapport $A_0/A$ avec $A_0 = 8\times10^{15}$ Bq et $A = 8\times10^3$ Bq.

> [!INDICATION]
> Utiliser $\ln 10 \approx 2{,}3$ pour évaluer $\ln(10^{12})$, puis $t = \ln(A_0/A)/\lambda$.

#### Solution
$$e^{-\lambda t}=\frac{8\times10^3}{8\times10^{15}}=10^{-12}$$

$$\lambda t=12\ln 10\approx 27{,}6$$

$$t = \frac{12\ln 10}{\ln 2}\,t_{1/2} \approx \frac{27{,}6\times 30}{0{,}69}\ \mathrm{ans}$$

$$\boxed{t \approx 1{,}2\times 10^{3}\ \mathrm{ans}}$$

soit vers l'an $1986 + 1200 \approx 3200$ (environ 40 demi-vies : $t = t_{1/2}\log_2(10^{12})$).

> [!METHODE]
> Nombre de demi-vies pour passer de $A_0$ à $A$ : $n = \log_2(A_0/A)$, et $t = n\,t_{1/2}$ — souvent plus rapide que de repasser par $\lambda$.

## D) Thermodynamique du carbonate de strontium

Cette partie enchaîne diagramme de prédominance, calcul de constante d'équilibre par la thermodynamique, puis solubilité en eau pure et en milieu $\mathrm{CO_2}$.

**Rappel de cours**. La frontière acide/base est à $\mathrm{pH}=\mathrm{p}K_a$. Pour une réaction de constante $K$, $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $\ln K = -\Delta_r G^\circ/(RT)$. Lorsqu'on additionne des équations de réaction, leurs constantes se multiplient.

On note $K_s$ le produit de solubilité de $\mathrm{SrCO_3(s) \rightleftharpoons Sr^{2+} + CO_3^{2-}}$. La relation de Van't Hoff donne $\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2}$. À température fixée, la loi de Henry relie la concentration en gaz dissous à sa pression partielle.

### Q10
> [!INDICATION]
> À quelle condition deux espèces acide/base conjuguées ont-elles même concentration ?

> [!INDICATION]
> Placer les deux $\mathrm{p}K_a$ (6,4 et 10,4) sur un axe des pH et conclure sur les zones de prédominance.

#### Solution
À la frontière, $\mathrm{pH} = \mathrm{p}K_a$ :

```text
pH :   0        6,4         10,4        14
       ├─────────┼────────────┼──────────┤
       CO₂,H₂O    HCO₃⁻        CO₃²⁻
```

$\mathrm{CO_2,H_2O}$ prédomine pour $\mathrm{pH} < 6{,}4$, $\mathrm{HCO_3^-}$ pour $6{,}4 < \mathrm{pH} < 10{,}4$, $\mathrm{CO_3^{2-}}$ pour $\mathrm{pH} > 10{,}4$.

### Q11
> [!INDICATION]
> Calculer $\Delta_r H^\circ$ puis $\Delta_r S^\circ$ de la dissolution à partir des données (attention aux signes : produits moins réactif).

> [!INDICATION]
> En déduire $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ à 298 K, puis $\ln K_s = -\Delta_r G^\circ/(RT)$.

> [!INDICATION]
> À quel entier peut-on arrondir $\ln K_s$ pour utiliser l'une des approximations numériques de l'énoncé ?

#### Solution
$$\Delta_r H^\circ = -546 - 677 + 1219 = -4\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = -33 - 57 - 97 = -187\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = -4\,000 + 298\times 187 \approx +51\,700\ \mathrm{J\cdot mol^{-1}}$$

$$\ln K_s = -\frac{\Delta_r G^\circ}{RT} \approx -20{,}91$$

En arrondissant l'exposant à l'entier pour utiliser l'approximation fournie, on retrouve la valeur demandée, retenue pour la suite.

$$\boxed{K_s \approx e^{-21} \approx 7{,}6\times 10^{-10}\ \text{à } 298\ \mathrm{K}}$$

> [!PIEGE]
> Le signe de $\Delta_r S^\circ$ ne se déduit pas du seul nombre d'ions formés. La somme des entropies molaires standard des ions en solution vaut déjà $-90\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$. On retranche ensuite celle du solide. Ici, $-T\Delta_r S^\circ$ est positif et l'emporte sur l'enthalpie négative. On a donc $\Delta_r G^\circ>0$ et $K_s\ll 1$.

### Q12
> [!INDICATION]
> La dissolution fournit un atome de carbone pour chaque ion $\mathrm{Sr^{2+}}$. Sous quelles formes ce carbone peut-il se trouver en solution ?

> [!INDICATION]
> Écrire la réaction acido-basique du carbonate avec l'eau. Utiliser les bilans de matière et de charge pour relier la concentration en ions hydroxyde à celle des ions hydrogénocarbonate.

#### Solution
Dans les calculs des Q12 à Q16, les concentrations sont prises en $\mathrm{mol\cdot L^{-1}}$. On assimile l'activité d'un soluté à sa concentration divisée par $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$.

Si l'on néglige les réactions acido-basiques, on trouve $[\mathrm{Sr^{2+}}]=[\mathrm{CO_3^{2-}}]$ et la solubilité simplifiée vaut

$$s_0=c^\circ\sqrt{K_s}\approx 2{,}8\times10^{-5}\ \mathrm{mol\cdot L^{-1}}.$$

En eau pure, sans apport extérieur de $\mathrm{CO_2}$, une partie du carbonate libéré réagit avec l'eau.

$$\mathrm{CO_3^{2-}+H_2O\rightleftharpoons HCO_3^-+OH^-}$$

$$K_b=\frac{K_e}{K_{a2}}=10^{-3{,}6}\approx 2{,}5\times10^{-4}$$

Posons $x=[\mathrm{HCO_3^-}]$ et $y=[\mathrm{CO_3^{2-}}]$. En négligeant provisoirement $\mathrm{CO_2(aq)}$ et $\mathrm{H^+}$, le bilan du carbone donne $s=[\mathrm{Sr^{2+}}]\simeq x+y$.

L'électroneutralité s'écrit $2s\simeq x+2y+[\mathrm{OH^-}]$, donc $[\mathrm{OH^-}]\simeq x$.

L'équilibre d'hydrolyse donne $K_b\simeq x^2/(y c^\circ)$. Parmi les espèces carbonées, seul le carbonate libre intervient dans le produit de solubilité, d'où $K_s=sy/(c^\circ)^2$.

$$
\begin{aligned}
y &\simeq \frac{x^2}{K_b c^\circ},\\
K_s &\simeq \frac{(x+y)y}{(c^\circ)^2}.
\end{aligned}
$$

Le produit $(x+y)y$ croît avec $x$. En essayant successivement les valeurs $5\times10^{-5}$ puis $6\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$, on trouve pour le produit réduit environ $6{,}0\times10^{-10}$ puis $1{,}1\times10^{-9}$. On affine entre ces deux essais.

Pour $x\simeq 5{,}4\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$, on trouve $y\simeq 1{,}16\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$, ce qui redonne $K_s\simeq 7{,}6\times10^{-10}$.

$$\boxed{s\simeq 6{,}6\times10^{-5}\ \mathrm{mol\cdot L^{-1}}}$$

On vérifie que $\mathrm{pH}\simeq 14+\log(x/c^\circ)\simeq 9{,}7$. Ainsi $[\mathrm{H^+}]\ll x$ et $[\mathrm{CO_2}]/x=10^{6{,}4-\mathrm{pH}}\simeq 5\times10^{-4}$. Les deux espèces négligées sont bien minoritaires.

> [!PIEGE]
> La stœchiométrie impose l'égalité entre la concentration en strontium et la concentration totale en carbone dissous. Au pH obtenu, c'est l'ion hydrogénocarbonate qui prédomine (Q10). Prendre tout le carbone sous forme de carbonate sous-estime donc la solubilité.

### Q13
> [!INDICATION]
> Écrire la relation de Van't Hoff et donner le signe de $\Delta_r H^\circ$ de la dissolution (Q11).

#### Solution
$$\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$$

Comme $\Delta_r H^\circ=-4\ \mathrm{kJ\cdot mol^{-1}}<0$, **$K_s$ diminue quand on chauffe** au voisinage de 298 K. Dans le modèle simplifié de la Q12, **la solubilité $s_0$ diminue** donc aussi. Pour conclure sur la solubilité totale $s$ en tenant compte de l'hydrolyse, il faudrait également connaître la variation de $K_e/K_{a2}$ avec la température.

### Q14
> [!INDICATION]
> Pour l'équilibre $\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$, écrire l'activité du gaz à l'aide de sa pression partielle et de la pression standard.

#### Solution
$$\frac{[\mathrm{CO_2,H_2O}]}{c^\circ}=K\,\frac{P(\mathrm{CO_2})}{P^\circ}$$

Ici $P(\mathrm{CO_2})=P^\circ=1{,}0\ \mathrm{bar}$ et $K=0{,}024$.

$$\boxed{[\mathrm{CO_2,H_2O}] = 2{,}4\times10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q15
> [!INDICATION]
> Quelle réaction faut-il ajouter à la dissolution pour obtenir $\mathrm{SrCO_3 + CO_2,H_2O \rightleftharpoons Sr^{2+} + 2HCO_3^-}$ ? Exprimer sa constante avec $K_{a1}$ et $K_{a2}$.

> [!INDICATION]
> Écrire $K'$ en fonction des concentrations à l'équilibre, puis exprimer $[\mathrm{HCO_3^-}]$ en fonction de $s' = [\mathrm{Sr^{2+}}]$.

#### Solution
On ajoute $\mathrm{CO_3^{2-} + CO_2,H_2O \rightleftharpoons 2HCO_3^-}$. Cette réaction est la somme de la première dissociation acide et de l'inverse de la seconde. Sa constante vaut $\frac{K_{a1}}{K_{a2}} = 10^{10{,}4-6{,}4} = 10^4$.

$$K' = K_s\times\frac{K_{a1}}{K_{a2}} = 7{,}6\times10^{-10}\times10^4$$

$$\boxed{K' = 7{,}6\times10^{-6}}$$

Notons $C=[\mathrm{CO_2,H_2O}]$ et $s'=[\mathrm{Sr^{2+}}]$. Si les ions dominants sont $\mathrm{Sr^{2+}}$ et $\mathrm{HCO_3^-}$, l'électroneutralité donne $[\mathrm{HCO_3^-}]\simeq 2s'$. On obtient alors

$$K'=\frac{s'[\mathrm{HCO_3^-}]^2}{C(c^\circ)^2}\simeq\frac{4(s')^3}{C(c^\circ)^2}.$$

> [!METHODE]
> Lorsqu'on additionne des équations d'équilibre, on multiplie leurs constantes. Inverser une équation revient à prendre l'inverse de sa constante.

### Q16
> [!INDICATION]
> Isoler $s'$ dans la relation de la Q15, avec la concentration de la Q14. Comment vérifier après le calcul que les deux ions retenus dominent le bilan de charge ?

> [!INDICATION]
> Pour la racine cubique, faire apparaître une puissance de dix dont l'exposant est un multiple de trois. Comparer ensuite à la solubilité de la Q12 et expliquer le rôle du $\mathrm{CO_2}$ dissous.

#### Solution
$$(s')^3\simeq\frac{K'C(c^\circ)^2}{4}\simeq 4{,}56\times10^{-8}\ \mathrm{mol^3\cdot L^{-3}}$$

On peut écrire $4{,}56\times10^{-8}=45{,}6\times10^{-9}$. Comme $3{,}6^3\simeq 46{,}7$, la racine cubique est voisine de $3{,}6\times10^{-3}$.

$$\boxed{s' \approx 3{,}6\times10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

On vérifie l'approximation de la Q15. Le premier couple donne $\mathrm{pH}\simeq 6{,}4+\log(2s'/C)\simeq 5{,}9$. Les concentrations en $\mathrm{H^+}$ et $\mathrm{OH^-}$ sont donc négligeables devant $2s'$, de même que $[\mathrm{CO_3^{2-}}]=K_s(c^\circ)^2/s'\simeq 2{,}1\times10^{-7}\ \mathrm{mol\cdot L^{-1}}$.

La solubilité est multipliée par **environ 55** par rapport à l'eau pure en tenant compte de l'hydrolyse, ou par environ 130 si l'on compare à $s_0$. Le $\mathrm{CO_2}$ dissous acidifie le milieu et transforme $\mathrm{CO_3^{2-}}$ en $\mathrm{HCO_3^-}$ ; l'équilibre de dissolution est déplacé vers la droite (Le Chatelier) : $\mathrm{SrCO_3}$ est beaucoup plus soluble en eau chargée en $\mathrm{CO_2}$.

## E) Une batterie nucléaire à base d'eau

Dernière partie, électrochimie. On étudie un montage de voltampérométrie (document 1) puis une pile à combustible alcaline classique (document 2).

**Rappel de cours**. En milieu basique, on équilibre les demi-équations avec $\mathrm{OH^-}$ et $\mathrm{H_2O}$. Pour une demi-équation écrite en réduction, la loi de Nernst donne $E = E^\circ - \frac{0{,}06}{n}\log Q_r$ à 298 K, où $Q_r$ est le quotient de réaction sans les électrons.

La f.é.m. théorique est la différence des potentiels d'équilibre $E_c-E_a$. La loi de Faraday relie la charge échangée à la quantité d'électrons par $Q=n_eF$.

### Q17
> [!INDICATION]
> Dans un montage à 3 électrodes, qui porte le courant, qui sert de référence de potentiel, et sur quelle électrode trace-t-on la courbe $I(E)$ ?

> [!INDICATION]
> Quel appareil impose le potentiel d'ET par rapport à ER et mesure le courant ? Comment procède-t-on expérimentalement (balayage de potentiel, courant stationnaire) ?

#### Solution
Dans le document 1, la source de ${}^{90}\mathrm{Sr}$ protégée par le film de PET se trouve en face de l'électrode de travail, dans la solution de KOH à $1\ \mathrm{mol\cdot L^{-1}}$. On relie les trois électrodes à un potentiostat.

- **ET** = électrode de **travail** ($\mathrm{TiO_2}$ nanostructuré/Pt) : c'est elle dont on trace la courbe intensité–potentiel.
- **CE** = **contre-électrode** (auxiliaire) : elle ferme le circuit et assure le passage du courant ;
- **ER** = **électrode de référence**. Son potentiel reste stable et le courant qui la traverse est quasi nul.

On impose par paliers la différence de potentiel $E_{\mathrm{ET}}-E_{\mathrm{ER}}$. À chaque palier, on attend la stabilisation du courant $I$ dans le circuit ET–CE, puis on trace $I$ en fonction du potentiel d'ET par rapport à ER. Si l'on rapporte $I$ à la surface $S$ d'ET, on obtient la densité de courant $j=I/S$.

> [!METHODE]
> Retenir les trois rôles : ER = référence de potentiel (pas de courant), CE = passage du courant, ET = électrode étudiée. C'est le potentiostat qui découple la mesure de potentiel (ET–ER) de la mesure de courant (ET–CE).

### Q18
> [!INDICATION]
> En milieu alcalin, qui est oxydé (donneur d'électrons) et qui est réduit ? Écrire les deux demi-équations en équilibrant avec $\mathrm{OH^-}$ et $\mathrm{H_2O}$.

> [!INDICATION]
> Multiplier la demi-équation de $\mathrm{H_2}$ par 2 pour égaliser les électrons, puis sommer.

#### Solution
- anode (oxydation) : $\mathrm{H_2(g) + 2OH^- \rightarrow 2H_2O + 2e^-}$ ;
- cathode (réduction) : $\mathrm{O_2(g) + 2H_2O + 4e^- \rightarrow 4OH^-}$ ;
- bilan :

$$\boxed{\mathrm{2H_2(g) + O_2(g) \longrightarrow 2H_2O(l)}}$$

### Q19
> [!INDICATION]
> Suivre le sens des électrons dans le circuit extérieur. Quelle électrode les libère et laquelle les capte ?

> [!INDICATION]
> Relier les entrées, la sortie et le sens de déplacement des ions dans l'électrolyte aux deux demi-équations de la Q18.

#### Solution
La flèche du document 2 montre que les électrons vont de **a** vers **b** dans le circuit extérieur. L'électrode **a** est donc l'**anode** (oxydation, pôle $-$) et **b** la **cathode** (réduction, pôle $+$). D'après les demi-équations de la Q18, on identifie les flux suivants.

1. Le dioxygène $\mathrm{O_2}$ entre à la cathode **b**.
2. Le dihydrogène $\mathrm{H_2}$ entre à l'anode **a**.
3. L'eau $\mathrm{H_2O}$ produite à l'anode en sort.
4. Les ions hydroxyde $\mathrm{OH^-}$ formés à la cathode migrent dans l'électrolyte vers l'anode, où ils sont consommés.

> [!PIEGE]
> Dans une pile, l'anode est toujours le siège de l'oxydation (pôle $-$ en décharge) : c'est l'électrode alimentée en combustible, pas celle où arrive $\mathrm{O_2}$.

### Q20
> [!INDICATION]
> Écrire la loi de Nernst du couple $\mathrm{O_2/H_2O}$ ($\mathrm{O_2 + 4H^+ + 4e^- \rightleftharpoons 2H_2O}$) à $P_{\mathrm{O_2}} = 1$ bar ; faire apparaître le pH.

> [!INDICATION]
> Même démarche pour $\mathrm{H^+/H_2}$ à $P_{\mathrm{H_2}} = 1$ bar. Calculer les deux potentiels à pH = 14, puis la f.é.m. $E = E_c - E_a$.

> [!INDICATION]
> Pourquoi la valeur réelle est-elle plus faible ? (surtensions données sur Pt, chute ohmique, transport)

#### Solution
Les pressions partielles valent $P^\circ$ et l'activité de l'eau est prise égale à 1. En écrivant les deux demi-équations dans le sens de la réduction, on compte autant de protons consommés que d'électrons échangés. Le terme de Nernst est donc le même dans les deux cas.

$$
\begin{aligned}
E_c &= E^\circ(\mathrm{O_2/H_2O}) - 0{,}06\,\mathrm{pH}\\
    &= 1{,}23 - 0{,}84 = 0{,}39\ \mathrm{V},\\
E_a &= E^\circ(\mathrm{H^+/H_2}) - 0{,}06\,\mathrm{pH}\\
    &= 0{,}00 - 0{,}84 = -0{,}84\ \mathrm{V}.
\end{aligned}
$$

$$\boxed{E = E_c - E_a = 1{,}23\ \mathrm{V}}$$

Lorsque la pile débite, les **surtensions** augmentent le potentiel de l'anode et abaissent celui de la cathode. Sur platine, l'énoncé donne respectivement $0{,}1$ et $0{,}5\ \mathrm{V}$ en valeur absolue. La **chute ohmique** et les limitations du transport des réactifs réduisent aussi la tension disponible. La chute ohmique s'annule à courant nul. En circuit ouvert, des réactions parasites peuvent néanmoins établir des potentiels mixtes aux électrodes et abaisser la tension mesurée.

> [!METHODE]
> À 298 K, lorsqu'une réduction consomme $n$ protons pour $n$ électrons, chaque unité de pH supplémentaire abaisse le potentiel de $0{,}06\ \mathrm{V}$, toutes choses égales par ailleurs. Ici, les deux décalages se compensent dans la f.é.m.

### Q21
> [!INDICATION]
> Avec la convention d'un courant anodique positif, de quel côté du potentiel d'équilibre faut-il se placer pour oxyder le dihydrogène ? Et pour réduire le dioxygène ?

> [!INDICATION]
> Décaler chaque potentiel d'équilibre de la surtension correspondante avec le bon signe. Tracer les deux branches sur les mêmes axes et envisager une limitation par le transport des gaz dissous.

#### Solution
On porte l'intensité $i$ en ordonnée et le potentiel $E$ par rapport à l'électrode standard à hydrogène en abscisse. On assimile les surtensions données à des surtensions de seuil. Pour les deux branches utiles en décharge, on obtient

$$
\begin{aligned}
E_{a,\mathrm{seuil}} &= -0{,}84 + 0{,}10 = -0{,}74\ \mathrm{V},\\
E_{c,\mathrm{seuil}} &= +0{,}39 - 0{,}50 = -0{,}11\ \mathrm{V}.
\end{aligned}
$$

```text
  i
  ↑     Oxydation de H₂
  │                      ╭─────────────
  │                  ╭───╯
  │                ╭─╯
  │              ╭─╯                 −0,11       +0,39
 0├────────○─────╯─────────────────────╭───────────○────→ E (V)
  │      −0,84 −0,74                 ╭─╯
  │                                ╭─╯
  │                            ╭───╯
  │           ─────────────────╯          Réduction de O₂
```

Les cercles indiquent les potentiels d'équilibre. L'oxydation de $\mathrm{H_2}$ donne un courant positif pour $E>-0{,}74\ \mathrm{V}$. La réduction de $\mathrm{O_2}$ donne un courant négatif pour $E<-0{,}11\ \mathrm{V}$. Les paliers apparaissent si le transport des gaz dissous devient limitant. Le tracé est qualitatif.

> [!METHODE]
> Pour une pile débitant un courant $I>0$, lire le potentiel de l'anode à $i=+I$ et celui de la cathode à $i=-I$. Leur différence, potentiel cathodique moins potentiel anodique, donne la tension avant déduction de la chute ohmique.

### Q22
> [!INDICATION]
> Lire sur les courbes de la Q21 l'écart des deux seuils lorsque l'intensité débitée tend vers zéro.

> [!INDICATION]
> Comparer cet écart à la f.é.m. réversible de la Q20. Que peut-on rapprocher du rendement annoncé ?

#### Solution
Dans le modèle des seuils de la Q21, on estime la **tension à vide** en extrapolant les branches de décharge vers un courant débité très faible. La chute ohmique tend vers zéro.

$$\boxed{U_0\simeq E_{c,\mathrm{seuil}}-E_{a,\mathrm{seuil}}=0{,}63\ \mathrm{V}}$$

Le rapport $0{,}63/1{,}23\simeq 51\,\%$ est proche du rendement de 50 % annoncé. Cette comparaison porte sur les tensions et ne suffit pas à déterminer le rendement énergétique global.

À l'équilibre réversible strict, les surtensions sont nulles et la tension vaut $1{,}23\ \mathrm{V}$ (Q20), indépendamment du pH commun aux deux électrodes. Les seuls seuils de courant observable ne permettent pas de prédire exactement la tension mesurée en circuit ouvert.

### Q23
> [!INDICATION]
> La charge débitée en 8 ans vaut $Q = I\times t$ (convertir les années en secondes) ; la quantité d'électrons vaut $n_e = Q/F$.

> [!INDICATION]
> Combien de moles d'électrons par mole de $\mathrm{O_2}$ à la cathode ? En déduire $n(\mathrm{O_2})$ puis le volume $V = n\,V_m$.

> [!INDICATION]
> Le rendement de 50 % intervient-il dans le bilan de matière à courant imposé ?

#### Solution
$$Q = 20\times10^{-6}\times 8\times365\times24\times3600 \approx 5{,}0\times10^{3}\ \mathrm{C}$$

$$n_e = \frac{Q}{F} \approx 5{,}2\times10^{-2}\ \mathrm{mol}$$

La réduction d'une mole de $\mathrm{O_2}$ consomme quatre moles d'électrons (Q18).

$$n(\mathrm{O_2}) = \frac{n_e}{4} \approx 1{,}3\times10^{-2}\ \mathrm{mol}$$

$$V(\mathrm{O_2}) = n(\mathrm{O_2})\,V_m \approx 1{,}3\times10^{-2}\times 25$$

$$\boxed{V(\mathrm{O_2}) \approx 0{,}33\ \mathrm{L}}$$

On a interprété les 50 % comme un rendement énergétique et supposé le rendement faradique unitaire. À courant imposé, la quantité de dioxygène consommée est alors fixée par la charge. Si les 50 % désignaient la fraction du dioxygène fourni effectivement utilisée pour produire ce courant, il faudrait fournir le double, soit environ $0{,}65\ \mathrm{L}$.

> [!PIEGE]
> 8 ans en secondes : $8\times365\times24\times3600 \approx 2{,}52\times10^{8}$ s — l'erreur classique est d'oublier la conversion ans → secondes. Autre piège : 4 électrons par $\mathrm{O_2}$ (et non 2) à la cathode.

## Bilan

**Méthodes à retenir** :

- **Structure électronique** : configuration par Klechkowski, stabilité de la configuration de gaz noble de $\mathrm{Sr^{2+}}$ (Q1–Q2) ; Lewis avec décompte des électrons de valence incluant la charge, charges formelles, formes de résonance (Q3).
- **Cristallographie** : décompte des entités par maille CFC (4) et des sites tétraédriques (8) ; stœchiométrie + neutralité → occupation totale (Q4) ; coordinence = voisins de charge opposée (Q5) ; contact ionique sur la demi-diagonale de longueur $\frac{\sqrt3}{4}a$ (Q6).
- **Cinétique nucléaire** : $A = A_0 e^{-\lambda t}$, $\lambda = \ln2/t_{1/2}$ ; une demi-vie divise l'activité par 2 (Q8) ; $t = t_{1/2}\log_2(A_0/A)$ (Q9).
- **Thermodynamique des équilibres**. On utilise $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ et $\ln K = -\Delta_r G^\circ/(RT)$ (Q11). Distinguer carbonate libre et carbone total en eau pure (Q12). La relation de Van't Hoff donne le sens de variation de $K_s$ avec $T$ (Q13).
  En présence de dioxyde de carbone, associer la loi de Henry (Q14), la combinaison des équilibres $K'=K_s K_{a1}/K_{a2}$ (Q15) et le bilan de charge pour obtenir $s'\simeq (K'C(c^\circ)^2/4)^{1/3}$ (Q16).
- **Électrochimie** : montage à 3 électrodes + potentiostat (Q17) ; équilibrage en milieu alcalin avec $\mathrm{OH^-}$ (Q18) ; Nernst : $E = E^\circ - 0{,}06\,\mathrm{pH}$ pour les couples de l'eau, f.é.m. indépendante du pH (Q20, Q22) ; lecture des seuils sur les courbes $i(E)$ pour estimer la tension à vide (Q21–Q22) ; loi de Faraday $Q = n_e F$, 4 e⁻ par $\mathrm{O_2}$ (Q23).

**Prérequis à revoir** : règle de Klechkowski et énergies d'ionisation ; schémas de Lewis et résonance ; mailles CFC et sites interstitiels ; loi de décroissance radioactive ; relations $\Delta_r G^\circ$–$K$ et de Van't Hoff ; diagrammes de prédominance acide/base ; loi de Henry ; demi-équations redox en milieu basique, formule de Nernst, surtensions ; loi de Faraday.

**Questions classiques transposables à d'autres sujets** : Q6 (rayon ionique dans une structure fluorine — même calcul pour $\mathrm{CaF_2}$, $\mathrm{UO_2}$…), Q9 (temps pour atteindre un seuil d'activité), Q11 (constante d'équilibre par $\Delta_r G^\circ$), Q15–Q16 (solubilité en milieu acide/CO₂ — transposable aux carbonates de calcium, karsts), Q20 (potentiel de Nernst à pH imposé), Q23 (volume de gaz par la loi de Faraday).
