# Mines-Ponts MP — Chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/01e2d02548718d14551f6425ab9d8a4f11703775#diff-e91c336059706b581f668556c1816dfa4d3bdf56e243542fac38baf0acaeda9d) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière MP, session 2020 : **1 h 30, calculatrice et tout dispositif électronique interdits**. Le sujet, « Le gadolinium » (Z = 64), enchaîne trois parties indépendantes et **22 questions**, soit environ 4 minutes par question en moyenne.

**Découpage et notions mobilisées** :

- **Partie A — L'ion Gd³⁺ (Q1 à Q11)** : structure électronique (règle de Klechkowski, stabilité de la demi-couche 4f⁷), diagramme de prédominance d'un polyacide, loi de Beer-Lambert et dosage spectrophotométrique, stœchiométrie de complexation lue sur une courbe de dosage, tableau d'avancement à pH fixé, constante d'équilibre et constante conditionnelle (log K′ = f(pH)) ;
- **Partie B — Le gadolinium métal (Q12 à Q18)** : cristallographie (maille cubique centrée : coordinence, masse volumique, rayon), thermochimie (équilibres de sublimation, critère de Le Chatelier, approximation d'Ellingham pour ΔrG°(T)), volatilité comparée de deux métaux ;
- **Partie C — Électrodéposition cathodique (Q19 à Q22)** : produit de solubilité et pH de précipitation, électrolyse de l'eau, cellule à trois électrodes et potentiostat, diagramme potentiel-pH (comparaison de potentiels standard).

**Difficulté et gestion du temps** : la partie A est la plus longue ; elle mêle cours classique (Q1–Q3) et raisonnement sur des résultats expérimentaux (Q5–Q8, Q10). **Questions abordables à ne pas manquer** : Q1–Q3 (cours direct), Q12–Q14 (formules de maille), Q15–Q16 (ajustement d'équation), Q19 et Q22 (formules directes). Les questions Q6–Q8 et Q10 demandent de bien maîtriser la méthode « point anguleux » et « pente de log K′ vs pH ».

**Lectures graphiques** : les valeurs tirées des figures 1 et 2 du sujet (bande du ligand vers 430 nm, bande du complexe vers 545 nm, absorbance 0,23 à q = 0 et palier vers 1,12, droites qui se coupent en q = 1,5) sont lues à la précision du tracé.

## Partie A — L'ion Gd³⁺

Cette partie combine chimie quantique (Q1–Q2), acidobasicité (Q3), puis une étude expérimentale de complexation suivie par spectrophotométrie (Q4–Q11). **Rappels de cours** : règle de Klechkowski (remplissage par n + l croissant, puis n croissant) ; un ion monoatomique se forme en perdant d'abord les électrons de plus grand n ; diagramme de prédominance d'un polyacide (frontières à pH = pKa, espèce prédominante entre deux pKa) ; loi de Beer-Lambert $A = \varepsilon\,l\,c$ avec additivité des absorbances ; pour une courbe de dosage A = f(q), le point anguleux repère le rapport stœchiométrique ; pour un équilibre avec H⁺ consommé, la constante conditionnelle K′ = K[H⁺]ᶻ vérifie log K′ = log K − z·pH.

### Q1
> [!INDICATION]
> Appliquer la règle de Klechkowski au-delà de [Xe] : quelles sous-couches se remplissent après la 6s ?

> [!INDICATION]
> Compter les électrons à placer après Z = 54 et les répartir.

#### Solution
Après [Xe] (Z = 54), la sous-couche 6s (n + l = 6) se remplit avant la 4f (n + l = 7). Les 10 électrons restants donnent 6s² puis 4f⁸ :

$$\boxed{[\mathrm{Xe}]\,4f^{8}\,6s^{2}}$$

La configuration réelle donnée par l'énoncé, $[\mathrm{Xe}]\,4f^{7}\,5d^{1}\,6s^{2}$, en diffère : un électron 4f est promu en 5d, ce que la règle usuelle ne prévoit pas (effet de la stabilité de la demi-couche 4f⁷, voir Q2).

> [!METHODE]
> « Configuration selon les règles usuelles » = Klechkowski + Hund, sans tenir compte des exceptions (demi-couches pleines ou à moitié pleines).

### Q2
> [!INDICATION]
> Quels électrons partent les premiers quand un atome s'ionise en cation ?

> [!INDICATION]
> Quelle configuration reste-t-il pour Gd³⁺, et quelle propriété remarquable présente cette sous-couche à moitié remplie ?

#### Solution
Les électrons les plus externes (grand n) partent d'abord : les deux 6s² et l'électron 5d¹, d'où :

$$\mathrm{Gd^{3+}} : [\mathrm{Xe}]\,4f^{7}$$

La sous-couche 4f⁷ contient sept électrons célibataires : l'énergie d'échange est maximale et la répartition électronique est à symétrie sphérique, ce qui rend la demi-couche particulièrement stable. Retirer un quatrième électron détruirait cette structure : **Gd³⁺ est le cation le plus fréquemment observé**.

> [!PIEGE]
> Ne pas écrire Gd³⁺ = 4f⁶5d¹ ou « perdre les 4f d'abord » : on ionise toujours les électrons de plus grand n (6s puis 5d), jamais la 4f avant.

### Q3
> [!INDICATION]
> Première acidité forte : que devient H₄Ch dès pH = 0, et quelles frontières tracer ensuite ?

> [!INDICATION]
> Classer les cinq espèces par acidité croissante et placer les pKa 2,2 ; 4,7 ; 11,8 sur un axe de pH.

#### Solution
H₄Ch étant un acide fort, il est totalement dissocié en H₃Ch⁻ + H⁺ et n'apparaît pas sur l'échelle usuelle. Les frontières sont à pH = pKa :

$$
\begin{aligned}
\mathrm{H_3Ch^-} &\rightleftharpoons \mathrm{H_2Ch^{2-}} + \mathrm{H^+} \quad (\mathrm pK_{a1}=2{,}2) \\
\mathrm{H_2Ch^{2-}} &\rightleftharpoons \mathrm{HCh^{3-}} + \mathrm{H^+} \quad (\mathrm pK_{a2}=4{,}7) \\
\mathrm{HCh^{3-}} &\rightleftharpoons \mathrm{Ch^{4-}} + \mathrm{H^+} \quad (\mathrm pK_{a3}=11{,}8)
\end{aligned}
$$

```
pH      0        2,2         4,7                   11,8        14
        ├────────┼──────────┼──────────────────────┼───────────┤
       H₃Ch⁻    H₂Ch²⁻       HCh³⁻                  Ch⁴⁻
```

À pH 5,9, l'espèce prédominante est **HCh³⁻**.

> [!METHODE]
> Diagramme de prédominance d'un polyacide : une frontière par couple acide/base, espèce prédominante entre ses deux pKa voisins ; à pH = pKa, les deux formes sont à concentrations égales.

### Q4
> [!INDICATION]
> À quelle couleur correspond une absorption à 545 nm ? Penser à la couleur complémentaire.

> [!INDICATION]
> Sur la figure 1, que deviennent la bande du ligand et l'absorbance à 545 nm quand on ajoute Gd³⁺ ? Que signifient les points où les courbes se coupent ?

#### Solution
545 nm est dans le **vert** ; le complexe, qui absorbe le vert, apparaît de la couleur complémentaire, **rouge violacé (magenta)**.

Sur la figure 1 (courbe n°1 = ligand seul, bande intense vers 430 nm) : lors des ajouts successifs de Gd³⁺, la bande du ligand diminue (ligand consommé) et le maximum se décale vers les grandes longueurs d'onde (courbe 3), puis une bande centrée sur 545 nm apparaît et croît (courbes 4 à 7) : c'est le complexe qui se forme. Les spectres 3 à 7 se croisent à peu près en un même point vers 510 nm (**point isosbestique** approché : sur cette série, deux espèces absorbantes seulement, ligand libre et complexe) ; les spectres 1 et 2 passent nettement plus bas, il n'y a donc pas de point isosbestique commun à toute la série. À 545 nm, l'absorbance croît avec la quantité de complexe formé (figure 2).

> [!PIEGE]
> Ne pas dire « le complexe absorbe le rouge » : c'est la longueur d'onde absorbée (545 nm, vert) qui détermine la couleur observée, par complémentarité.

### Q5
> [!INDICATION]
> Écrire l'équation de complexation avec la forme prédominante du ligand à pH 5,9.

> [!INDICATION]
> Ligand en excès + réaction quantitative : tout le Gd³⁺ apporté est complexé. Exprimer [complexe] puis [ligand libre] par bilan de matière, et appliquer Beer-Lambert avec additivité des absorbances.

#### Solution
À pH 5,9, le ligand prédominant est HCh³⁻ (Q3) :

$$x\,\mathrm{Gd^{3+}} + y\,\mathrm{HCh^{3-}} \rightleftharpoons [\mathrm{Gd}_x(\mathrm{HCh})_y]^{3x-3y}$$

Ligand en excès (q < x/y), réaction quantitative : $[\mathrm{C}] = q\,C_L/x$ et $[\mathrm{L}] = C_L - y[\mathrm{C}] = C_L(1-\frac{y}{x}q)$. Beer-Lambert à 545 nm, $A = l(\varepsilon_L[\mathrm{L}] + \varepsilon_c[\mathrm{C}])$ :

$$
\begin{aligned}
A &= l\left[\varepsilon_L\,C_L\left(1-\frac{y}{x}q\right)+\varepsilon_c\,\frac{q\,C_L}{x}\right] \\
&= l\,C_L\left[\varepsilon_L\left(1-\frac{y}{x}q\right)+\frac{\varepsilon_c}{x}\,q\right]
\end{aligned}
$$

$$\boxed{A = l\,C_L\left[\varepsilon_L\left(1-\frac{y}{x}q\right)+\frac{\varepsilon_c}{x}\,q\right]}$$

Gd³⁺ n'absorbant pas, A est affine en q : ordonnée à l'origine $l\,\varepsilon_L\,C_L$ (ligand seul, A ≈ 0,23 pour q = 0 sur la figure 2), pente $l\,C_L\,(\varepsilon_c - y\,\varepsilon_L)/x > 0$ : c'est la branche croissante de la figure 2.

> [!METHODE]
> Dosage spectrophotométrique d'un réactif par un ligand coloré : on se place à une longueur d'onde où le produit absorbe et le réactif peu, puis on exploite la linéarité de A en fonction de l'avancement.

### Q6
> [!INDICATION]
> Sur la figure 2, repérer les deux régimes de la courbe A = f(q) : que vaut [complexe] dans chaque régime ?

> [!INDICATION]
> Le point anguleux correspond au moment où les deux réactifs sont en proportions stœchiométriques : à quelle valeur de q a-t-il lieu ?

#### Solution
Deux régimes : tant que le ligand est en excès, tout le Gd³⁺ est complexé, $[\mathrm{C}] \propto q$ et A est affine en q (droite) ; une fois le ligand entièrement consommé, $[\mathrm{C}] = C_L/y$ est fixé et A est constante (plateau). Le point anguleux a lieu pour q = x/y ; sur la figure 2, la droite initiale et le palier (A ≈ 1,12) se coupent en q = 1,5, la courbe expérimentale s'arrondissant autour de ce point :

$$
\begin{aligned}
\frac{x}{y} &= 1{,}5 \\
2x &= 3y
\end{aligned}
$$

> [!METHODE]
> « Point anguleux d'une courbe de dosage » = rapport stœchiométrique : c'est la méthode classique de détermination d'une formule de complexe par suivi spectrophotométrique.

### Q7
> [!INDICATION]
> Écrire le tableau d'avancement de la réaction avec H⁺, en notant que q = 1,5 = x/y rend les réactifs Gd³⁺ et ligand stœchiométriques.

> [!INDICATION]
> Exprimer les concentrations d'équilibre en fonction du taux de formation α, puis substituer dans Kxyz et utiliser x = 1,5y pour faire apparaître les exposants demandés.

#### Solution
Réaction : $x\,\mathrm{Gd^{3+}} + y\,\mathrm{HCh^{3-}} + z\,\mathrm{H^+} \rightleftharpoons [\mathrm{Gd}_x(\mathrm{HCh})_y\mathrm{H}_z]^{3(x-y)+z}$.

| Espèce | $x\,\mathrm{Gd^{3+}}$ | $y\,\mathrm{HCh^{3-}}$ | $z\,\mathrm{H^+}$ | complexe |
|---|---|---|---|---|
| État initial | $1{,}5\,C_L V$ | $C_L V$ | tampon | 0 |
| Équilibre | $1{,}5\,C_L V - x\xi$ | $C_L V - y\xi$ | tampon | $\xi$ |

$\xi_{\max} = C_L V/y$ et $\alpha = \xi/\xi_{\max}$, d'où, avec x/y = 1,5 :

$$
\begin{aligned}
[\mathrm{Gd^{3+}}] &= 1{,}5\,C_L - \frac{x\,\alpha\,C_L}{y} \\
&= 1{,}5\,C_L\,(1-\alpha) \\
[\mathrm{HCh^{3-}}] &= C_L - y\,\frac{\alpha\,C_L}{y} \\
&= C_L\,(1-\alpha) \\
[\mathrm{C}] &= \frac{\alpha\,C_L}{y}
\end{aligned}
$$

En substituant dans $K_{xyz} = \dfrac{[\mathrm{C}]}{[\mathrm{Gd^{3+}}]^x[\mathrm{HCh^{3-}}]^y[\mathrm{H^+}]^z}$ :

$$
\begin{aligned}
K_{xyz} &= \alpha\,y^{-1}\,C_L^{\,1-x-y}\,(1{,}5)^{-x}\,(1-\alpha)^{-(x+y)}\,[\mathrm{H^+}]^{-z} \\
&= (1{,}5)^{-1{,}5y}\,\alpha\,(1-\alpha)^{-2{,}5y}\,y^{-1}\,C_L^{\,1-2{,}5y}\,[\mathrm{H^+}]^{-z}
\end{aligned}
$$

$$\boxed{K_{xyz} = (1{,}5)^{-1{,}5y}\,\alpha\,(1-\alpha)^{-2{,}5y}\,y^{-1}\,C_L^{\,1-2{,}5y}\,[\mathrm{H^+}]^{-z}}$$

> [!PIEGE]
> L'exposant de (1−α) est −(x+y) = −2,5y et non −y : les deux réactifs Gd³⁺ et ligand contribuent à ce facteur, et comme q = x/y ils disparaissent au même taux (1−α).

### Q8
> [!INDICATION]
> Avec x = 3 et y = 2, isoler dans la relation de Q7 la partie indépendante de [H⁺] : c'est K′₃₂z. Comment mesurer α expérimentalement à chaque pH ?

> [!INDICATION]
> Quelle droite tracer pour obtenir à la fois la pente −z et l'ordonnée à l'origine log K₃₂z ?

#### Solution
Avec x = 3, y = 2 : $K_{32z} = K'_{32z}[\mathrm{H^+}]^{-z}$ avec $K'_{32z} = \dfrac{(1{,}5)^{-3}\alpha(1-\alpha)^{-5}}{2\,C_L^{4}}$. À q = 1,5 et $C_L$ fixés, on tamponne à plusieurs pH et on mesure α par l'absorbance à 545 nm, affine en α puisque le ligand libre absorbe aussi : $\alpha = (A - A_L)/(A_C - A_L)$, avec $A_L$ l'absorbance du ligand seul et $A_C$ celle de la complexation totale (palier obtenu avec un excès de Gd³⁺). Comme $\log K'_{32z} = \log K_{32z} - z\,\mathrm{pH}$, le graphe de log K′ en fonction du pH est une droite de pente −z et d'ordonnée à l'origine log K₃₂z. L'énoncé en donne le résultat :

$$\boxed{z = 3}$$

$$\boxed{\log K_{323} = 16{,}27}$$

Le complexe formé est $[\mathrm{Gd_3(HCh)_2H_3}]^{6+}$, noté (3,2,3).

> [!METHODE]
> Constante conditionnelle : K′ = K[H⁺]ᶻ (H⁺ consommé) → log K′ = log K − z·pH. Pente = −z, ordonnée à l'origine = log K. C'est la méthode standard de détermination simultanée de z et de K.

### Q9
> [!INDICATION]
> Quel complexe est le plus stable, celui avec le chrome azurol S ou celui avec l'acide malique ? Que devient alors le Gd³⁺ du complexe (3,2,3) quand on ajoute MalH₂ ?

> [!INDICATION]
> À 545 nm, qui absorbe : le complexe (3,2,3) ou le ligand libre ? Tracer l'allure de A en fonction de la quantité ajoutée, avec un point anguleux à l'équivalence.

#### Solution
Le complexe malique est de très loin le plus stable (Q11), donc le malate déplace quasi totalement le Gd³⁺ du complexe (3,2,3) : le complexe coloré disparaît, le ligand libre (peu absorbant à 545 nm) est libéré, et l'absorbance **décroît** linéairement dès le premier ajout, depuis $A_0$ jusqu'à un point anguleux à l'équivalence, puis reste sur un palier non nul (ligand libre) :

```
    A ↑
      │
   A₀ ●
      │  ╲
      │    ╲    décroissance linéaire (déplacement quasi total)
      │      ╲
      │        ╲
      │          ●──────────────  palier (ligand libre)
      │          ┊
      └──────────┴──────────────► n(acide malique) ajouté
               n_éq
```

> [!METHODE]
> Méthode du « complexe sacrificiel » : on part d'un complexe coloré de constante modérée ; l'analyte forme un complexe incolore bien plus stable, ce qui libère le ligand coloré et fait chuter l'absorbance — d'où un dosage spectrophotométrique indirect.

### Q10
> [!INDICATION]
> Quelle relation lie log K″ et le pH (constante conditionnelle avec H⁺ consommé) ? Que valent la pente et l'ordonnée à l'origine de la droite obtenue ?

> [!INDICATION]
> La pente donne z′ ; avec x′ = 3 et y′ = 2 connus, en déduire la formule du complexe (penser à la forme prédominante du malate à pH 6,5) et log K.

#### Solution
$K_{x'y'z'} = K''_{x'y'z'}[\mathrm{H^+}]^{-z'}$, donc $\log K'' = \log K - z'\,\mathrm{pH}$. Pente de la droite :

$$
\begin{aligned}
\frac{18{,}38-20{,}21}{6{,}54-5{,}63} &= \frac{-1{,}83}{0{,}91} \\
&\approx -2{,}0
\end{aligned}
$$

La pente vaut $-z'$, donc :

$$\boxed{z' = 2}$$

Ordonnée à l'origine : $\log K = 20{,}21 + 2\times5{,}63 = 31{,}47 \approx 31{,}5$. À pH 6,5, le malate prédominant est $\mathrm{Mal^{2-}}$ (pKa2′ = 5,2 < 6,5), d'où :

$$3\,\mathrm{Gd^{3+}} + 2\,\mathrm{Mal^{2-}} + 2\,\mathrm{H^+} \rightleftharpoons [\mathrm{Gd_3(Mal)_2H_2}]^{7+}$$

$$\boxed{[\mathrm{Gd_3(Mal)_2H_2}]^{7+}}$$

$$
\begin{aligned}
\log K_{322} &\approx 31{,}5 \\
K &\approx 3\times10^{31}
\end{aligned}
$$

> [!PIEGE]
> Le signe de la pente : comme la formation du complexe consomme des H⁺, augmenter le pH (diminuer [H⁺]) diminue K″ → pente négative, et z′ = −pente = +2.

### Q11
> [!INDICATION]
> Comparer les ordres de grandeur des deux constantes (log K malique ≈ 31,5 ; log K CAS = 16,27).

> [!INDICATION]
> Cette hiérarchie rend-elle la réaction de déplacement du Gd³⁺ quasi totale ? Est-ce cohérent avec l'allure de la Q9 ?

#### Solution
$$
\begin{aligned}
\frac{K_{\text{malique}}}{K_{\text{CAS}}} &\approx 10^{31{,}5-16{,}27} \\
&\approx 10^{15{,}2} \\
&\approx 2\times10^{15}
\end{aligned}
$$

**Oui, c'est cohérent** : le complexe malique est environ 10¹⁵ fois plus stable, donc l'acide malique déplace quasi totalement le Gd³⁺ du complexe (3,2,3) ; le ligand coloré libéré fait chuter l'absorbance à 545 nm (Q9), ce qui valide la méthode du complexe sacrificiel.

#### Compléments de cours — Partie A (structure électronique, acidobasicité, complexation spectrophotométrique)

**Structure électronique.** Règle de Klechkowski : remplissage par n + l croissant, à n + l égal par n croissant ; règle de Hund pour le remplissage des orbitales dégénérées. Exceptions fréquentes : stabilité des sous-couches à moitié pleines ou pleines (ex. Cr, Cu, et ici Gd avec 4f⁷5d¹6s²). Lors de l'ionisation, les électrons de plus grand n partent d'abord.

**Diagrammes de prédominance.** Pour un polyacide HₙA, frontière à pH = pKa entre chaque couple ; l'espèce prédominante entre deux frontières ; acide fort = jamais prédominant en solution aqueuse. À pH fixé, on peut définir des constantes conditionnelles en « gelant » [H⁺].

**Spectrophotométrie et dosage.** Beer-Lambert : $A(\lambda) = l\sum_i \varepsilon_i(\lambda)c_i$ (additivité). On choisit une longueur d'onde où le produit absorbe et le réactif peu. Courbe de dosage A = f(q) : deux droites, le point anguleux donne le rapport stœchiométrique x/y (Q6). Un point isosbestique commun à une série de spectres signale deux espèces absorbantes seulement (Q4 : spectres 3 à 7).

**Tableau d'avancement à pH fixé et constantes conditionnelles.** Avec H⁺ consommé (z > 0) et pH tamponné, on écrit K = K′[H⁺]⁻ᶻ, d'où log K′ = log K − z·pH : droite de pente −z, ordonnée à l'origine log K (Q8, Q10). Le taux de formation α = ξ/ξmax se déduit de l'absorbance, affine en α quand le ligand absorbe aussi : α = (A − A_L)/(A_C − A_L) (Q8).

## Partie B — Le gadolinium métal

Cette partie passe du complexe en solution au métal : cristallographie de la phase cubique centrée (Q12–Q14), préparation du chlorure anhydre (Q15–Q16), réduction par le calcium et bilan thermodynamique (Q17), purification par volatilisation sélective (Q18). **Rappels de cours** : une maille cubique centrée contient 2 atomes, coordinence 8, contact selon la diagonale du cube $\sqrt3 a = 4r$ ; $\rho = ZM/(N_Aa^3)$ ; sublimation d'un solide = équilibre déplacé vers la formation du gaz si celui-ci est éliminé (Le Chatelier) ; approximation d'Ellingham : $\Delta_rG^\circ(T) \approx \Delta_rH^\circ(298) - T\Delta_rS^\circ(298)$ ; à T fixée, un corps est d'autant plus volatil que sa température de vapeur saturante donnée est basse.

### Q12
> [!INDICATION]
> Dans une maille cubique centrée, combien de plus proches voisins possède l'atome au centre du cube ?

#### Solution
L'atome au centre du cube est entouré des **8 atomes des sommets** :

$$\boxed{\text{coordinence} = 8}$$

### Q13
> [!INDICATION]
> Combien d'atomes contient une maille cubique centrée (8 sommets × 1/8 + 1 centre) ? Écrire la masse d'une maille puis diviser par son volume a³.

#### Solution
La maille contient 2 atomes, de masse totale $2M/N_A$, dans un volume $a^3$ :

$$\boxed{\rho = \frac{2M}{N_A\,a^{3}}}$$

$$
\begin{aligned}
\rho &= \frac{2\times157{,}25\times10^{-3}}{6{,}0\times10^{23}\times(406\times10^{-12})^{3}} \\
&\approx 7{,}8\times10^{3}\ \mathrm{kg\,m^{-3}}
\end{aligned}
$$

Cohérent avec la valeur de référence 7900 kg/m³.

> [!PIEGE]
> Ne pas oublier le facteur 2 (atome central) et convertir a en mètres (406 pm = 406×10⁻¹² m) avant le calcul.

### Q14
> [!INDICATION]
> Dans la maille cubique centrée, selon quelle direction les atomes se touchent-ils ? Relier cette longueur à a, puis à r.

#### Solution
Le contact se fait selon la **diagonale du cube**, de longueur $\sqrt{3}\,a$, qui vaut 4 rayons atomiques :

$$\boxed{r = \frac{\sqrt{3}\,a}{4}}$$

$$
\begin{aligned}
r &= \frac{1{,}73\times406}{4}\ \mathrm{pm} \\
&\approx 176\ \mathrm{pm}
\end{aligned}
$$

(avec l'approximation $\sqrt3 \approx 7/4$ fournie : $r \approx 178$ pm).

La valeur de référence r(Gd) = 180 pm est cohérente : l'écart, de 1 à 2 %, reste dans la précision du modèle des sphères dures. Le rayon apparent dépend d'ailleurs un peu de la coordinence : la valeur de référence se rapporte à la phase α, stable à température ambiante (hexagonale compacte, coordinence 12), où il est légèrement plus grand qu'en coordinence 8.

### Q15
> [!INDICATION]
> Les produits autres que le chlorure mixte ne contiennent ni Gd ni Cl : quels atomes reste-t-il à caser (H, O, N) ? Penser à H₂O et NH₃.

> [!INDICATION]
> Équilibrer Gd₂O₃ + a NH₄Cl → 2 (NH₄)₂[GdCl₅] + b H₂O + c NH₃ espèce par espèce.

#### Solution
Les autres produits sont l'eau et l'ammoniac. L'ajustement donne :

$$\boxed{\mathrm{Gd_2O_3} + 10\,\mathrm{NH_4Cl} \longrightarrow 2\,(\mathrm{NH_4})_2[\mathrm{GdCl_5}] + 3\,\mathrm{H_2O} + 6\,\mathrm{NH_3}}$$

Vérification : Gd 2 = 2 ; Cl 10 = 10 ; N 10 = 4 + 6 ; H 40 = 16 + 6 + 18 ; O 3 = 3.

> [!METHODE]
> Pour ajuster une équation avec contrainte (« les autres produits ne contiennent ni Gd ni Cl »), poser des coefficients inconnus devant les seuls produits autorisés possibles et résoudre espèce par espèce (Cl d'abord, puis O, N, H).

### Q16
> [!INDICATION]
> Quels atomes du chlorure mixte retrouve-t-on dans GdCl₃, et que deviennent les autres ? Quel est l'état de NH₄Cl au-dessus de 350 °C (sublimation à 338 °C) ?

> [!INDICATION]
> Sous vide, que devient la pression partielle du produit gazeux, et quel est alors le sens de déplacement de l'équilibre (Le Chatelier) ?

#### Solution
$$\boxed{(\mathrm{NH_4})_2[\mathrm{GdCl_5}]_{\mathrm{(s)}} \longrightarrow \mathrm{GdCl_3}_{\mathrm{(s)}} + 2\,\mathrm{NH_4Cl}_{\mathrm{(g)}}}$$

Au-dessus de 350 °C (> 338 °C), NH₄Cl est gazeux ; c'est le seul gaz du système : $Q = (p_{\mathrm{NH_4Cl}}/P^\circ)^2$. Le pompage élimine ce gaz au fur et à mesure et maintient $p_{\mathrm{NH_4Cl}}$ très faible, donc $Q < K^\circ$ : la réaction progresse dans le **sens direct** jusqu'à disparition du chlorure mixte (rupture d'équilibre), vers la formation de $\mathrm{GdCl_3}$ anhydre. Le chauffage aide aussi : la réaction crée un gaz ($\Delta_\mathrm r S^\circ > 0$), donc $K^\circ$ augmente avec T.

> [!METHODE]
> « Chauffage sous vide au-dessus de la température de sublimation d'un produit » = piégeage continu de ce produit gazeux → déplacement de l'équilibre dans le sens de sa formation (Le Chatelier).

### Q17
> [!INDICATION]
> À 1350 °C = 1623 K, déterminer l'état physique de chaque constituant grâce aux Tf du tableau. Réécrire l'équation avec les états.

> [!INDICATION]
> Calculer ΔrH° et ΔrS° à partir des valeurs du tableau (états liquides), puis appliquer l'approximation d'Ellingham à 1623 K. Quel signe doit avoir ΔrG° pour que la réduction soit possible ?

#### Solution
À 1623 K : Ca(l) (Tf = 1112 K < 1623 K < 1757 K, son ébullition), $\mathrm{GdCl_3}$(l) (Tf = 875 K < 1623 K < 1853 K), Gd(l) (Tf = 1585 K) et $\mathrm{CaCl_2}$(l) (Tf = 1045 K) :

$$\boxed{2\,\mathrm{GdCl_3}_{\mathrm{(l)}} + 3\,\mathrm{Ca}_{\mathrm{(l)}} \longrightarrow 2\,\mathrm{Gd}_{\mathrm{(l)}} + 3\,\mathrm{CaCl_2}_{\mathrm{(l)}}}$$

Approximation d'Ellingham (ΔrH° et ΔrS° constantes, valeurs du tableau pour les liquides) :

$$
\begin{aligned}
\Delta_\mathrm r H^\circ &= \left[2\times10+3\times(-768)\right]-\left[2\times(-967)+3\times9\right] \\
&= -2284+1907 \\
&= -377\ \mathrm{kJ\,mol^{-1}}
\end{aligned}
$$

$$
\begin{aligned}
\Delta_\mathrm r S^\circ &= \left[2\times74+3\times131\right]-\left[2\times198+3\times50\right] \\
&= 541-546 \\
&= -5\ \mathrm{J\,K^{-1}\,mol^{-1}}
\end{aligned}
$$

$$
\begin{aligned}
\Delta_\mathrm r G^\circ(1623\ \mathrm K) &\approx \Delta_\mathrm r H^\circ - T\,\Delta_\mathrm r S^\circ \\
&= -377000 - 1623\times(-5) \\
&\approx -3{,}69\times10^{5}\ \mathrm{J\,mol^{-1}}
\end{aligned}
$$

$$\boxed{\Delta_\mathrm r G^\circ(1350\,^{\circ}\mathrm C) \approx -369\ \mathrm{kJ\,mol^{-1}} < 0}$$

**Commentaire** : ΔrG° largement négatif → la réduction de $\mathrm{GdCl_3}$ par Ca est thermodynamiquement très favorisée (quasi totale) à 1350 °C ; le calcium convient comme réducteur.

> [!PIEGE]
> L'état physique à 1623 K se lit avec les Tf du tableau, pas à 298 K : ici tous les constituants sont liquides. Ne pas oublier de convertir 1350 °C en 1623 K et les kJ en J dans le terme TΔrS°.

### Q18
> [!INDICATION]
> Pourquoi chauffer sous vide de 0,1 Pa ? Comparer les températures données pour atteindre P_sat = 0,1 Pa pour Ca (790 K) et pour Gd (1680 K) à la température de l'expérience (1623 K).

#### Solution
Le chauffage bref à 1350 °C sous 0,1 Pa **évapore l'excès de calcium** : à 790 K, P_sat(Ca) vaut déjà 0,1 Pa, donc à 1623 K, P_sat(Ca) ≫ 0,1 Pa et le calcium s'évapore (le vide l'entraîne). Pour le gadolinium, il faudrait 1680 K pour atteindre 0,1 Pa : à 1623 K, P_sat(Gd) < 0,1 Pa, le gadolinium s'évapore beaucoup moins. Si près de 1680 K, sa pression de vapeur n'est cependant pas négligeable : le chauffage est **bref** pour limiter la perte de gadolinium. On purifie ainsi le bloc de métal (le lavage à l'eau avait déjà éliminé CaCl₂, soluble).

> [!METHODE]
> Purification par volatilisation sélective : sous vide poussé à T, le métal dont la température de vapeur saturante est la plus basse s'évapore ; l'autre reste.

#### Compléments de cours — Partie B (cristallographie, thermochimie, volatilité)

**Maille cubique centrée (cc).** 2 atomes par maille (8×1/8 + 1), coordinence 8, compacité 0,68. Masse volumique : $\rho = \frac{ZM}{N_Aa^3}$ avec Z = 2 (Q13). Contact atome-atome selon la diagonale du cube : $\sqrt3\,a = 4r$ (Q14).

**Équilibres et Le Chatelier.** Si un produit est gazeux et éliminé (vide, courant de gaz), l'équilibre est déplacé dans le sens de sa formation (Q16 : sublimation de NH₄Cl au-dessus de 338 °C).

**Approximation d'Ellingham.** $\Delta_rH^\circ$ et $\Delta_rS^\circ$ supposées indépendantes de T : $\Delta_rG^\circ(T) \approx \Delta_rH^\circ - T\Delta_rS^\circ$ ; signe de ΔrG°(T) = critère d'évolution à T (Q17). Attention aux états physiques à la température de réaction (liquides ici) et aux unités (J vs kJ).

**Volatilité comparée.** À température T fixée, le corps dont la température de vapeur saturante de 0,1 Pa est la plus basse est le plus volatil : Ca (790 K) s'évapore bien avant Gd (1680 K) à 1623 K (Q18).

## Partie C — Électrodéposition cathodique d'hydroxyde de gadolinium

Dernière partie, plus courte : précipitation (Q19), électrolyse (Q20–Q22). **Rappels de cours** : produit de solubilité $K_s = [\mathrm{Gd^{3+}}][\mathrm{HO^-}]^3$ ; précipitation dès que le produit ionique atteint Ks ; à 298 K, pH + pOH = 14 et $\frac{RT\ln10}{F} = 0{,}06$ V ; potentiel de Nernst $E = E^\circ + \frac{0{,}06}{n}\log(\text{oxydant})$ ; l'eau est réduite à la cathode ($2\,\mathrm{H_2O} + 2e^- \to \mathrm{H_2} + 2\,\mathrm{HO^-}$) ; cellule à trois électrodes pilotée par potentiostat (travail + référence + auxiliaire) pour contrôler le potentiel de la cathode ; un métal très électropositif (E° très négatif) ne se dépose pas dans l'eau, c'est l'eau qui est réduite.

### Q19
> [!INDICATION]
> Écrire la condition de précipitation (produit ionique = Ks) avec [Gd³⁺] = 0,01 mol/L, et en déduire [HO⁻] puis le pH.

#### Solution
La précipitation débute quand $[\mathrm{Gd^{3+}}][\mathrm{HO^-}]^3 = K_s$ :

$$
\begin{aligned}
[\mathrm{HO^-}] &= \left(\frac{K_s}{[\mathrm{Gd^{3+}}]}\right)^{1/3} \\
&= \left(\frac{2\times10^{-23}}{10^{-2}}\right)^{1/3} \\
&= (2\times10^{-21})^{1/3} \\
&\approx 1{,}3\times10^{-7}\ \mathrm{mol\,L^{-1}}
\end{aligned}
$$

$$
\begin{aligned}
\mathrm{pOH} &\approx 6{,}9 \\
\mathrm{pH} &= 14 - \mathrm{pOH}
\end{aligned}
$$

$$\boxed{\mathrm{pH} \approx 7{,}1}$$

Dès que le pH local à la cathode dépasse ≈ 7,1, $\mathrm{Gd(OH)_3}$ précipite.

> [!METHODE]
> pH de début de précipitation d'un hydroxyde M(OH)ₙ : $[\mathrm{HO^-}] = (K_s/[\mathrm{M^{n+}}])^{1/n}$, puis pH = 14 − pOH à 298 K.

### Q20
> [!INDICATION]
> Quelles sont les deux demi-réactions à la cathode (réduction de l'eau, précipitation) ? Les combiner pour annuler les HO⁻.

#### Solution
Réduction de l'eau à la cathode :

$$2\,\mathrm{H_2O} + 2\,e^- \longrightarrow \mathrm{H_2}_{\mathrm{(g)}} + 2\,\mathrm{HO^-}$$

Précipitation :

$$\mathrm{Gd^{3+}} + 3\,\mathrm{HO^-} \longrightarrow \mathrm{Gd(OH)_3}_{\mathrm{(s)}}$$

Bilan (3× la première + 2× la seconde) :

$$\boxed{2\,\mathrm{Gd^{3+}} + 6\,\mathrm{H_2O} + 6\,e^- \longrightarrow 2\,\mathrm{Gd(OH)_3}_{\mathrm{(s)}} + 3\,\mathrm{H_2}_{\mathrm{(g)}}}$$

### Q21
> [!INDICATION]
> Pour contrôler le potentiel de la cathode, il faut mesurer ce potentiel (électrode de référence) et imposer la tension (potentiostat) tout en laissant passer le courant (contre-électrode). Quels trois électrodes, et comment les relier ?

#### Solution
Cellule à **trois électrodes** + potentiostat, dans $\mathrm{GdCl_3}$ 0,01 mol/L : électrode de travail (cathode = substrat à recouvrir), électrode de référence (ECS) au voisinage de la cathode par un capillaire de Luggin, contre-électrode en Pt (anode, oxydation de l'eau en O₂ ; Cl⁻ non électroactive ici). Le potentiostat est relié aux trois électrodes : il impose la tension entre cathode et référence et fait passer le courant entre cathode et contre-électrode :

```
        ┌────────────────── potentiostat ───────────────────┐
        │ travail             référence             contre  │
        └────┬────────────────────┬────────────────────┬────┘
             │                    │                    │
     │       │                    │                    │       │
     │   ┌───┴───┐            ┌───┴───┐            ┌───┴───┐   │
     │   │cathode│◄─ Luggin ──│  ECS  │            │  Pt   │   │
     │   └───────┘            └───────┘            └───────┘   │
     │   (travail)           (référence)            (anode)    │
     │      solution aqueuse de GdCl₃ à 0,01 mol/L             │
     └─────────────────────────────────────────────────────────┘
```

> [!METHODE]
> Dès qu'on veut imposer ou mesurer le potentiel d'une électrode, on passe en montage à trois électrodes avec potentiostat : la référence mesure le potentiel (quasi pas de courant), l'auxiliaire ferme le circuit de courant.

### Q22
> [!INDICATION]
> Calculer E(Gd³⁺/Gd) par Nernst avec [Gd³⁺] = 0,01 M. Calculer E(H₂O/H₂) à pH 7. Lequel des deux couples est réduit en premier à la cathode ?

#### Solution
$$
\begin{aligned}
E(\mathrm{Gd^{3+}/Gd}) &= -2{,}40 + \frac{0{,}06}{3}\log(10^{-2}) \\
&= -2{,}40 - 0{,}04 \\
&\approx -2{,}44\ \mathrm V
\end{aligned}
$$

$$
\begin{aligned}
E(\mathrm{H_2O/H_2}) &= -0{,}06\times\mathrm{pH} \\
&\approx -0{,}42\ \mathrm V\ \text{à pH 7}
\end{aligned}
$$

$$\boxed{E(\mathrm{Gd^{3+}/Gd}) \approx -2{,}44\ \mathrm V \ll E(\mathrm{H_2O/H_2}) \approx -0{,}42\ \mathrm V}$$

**Non** : à la cathode, c'est l'eau qui est réduite (potentiel bien moins négatif), même en tenant compte de la surtension de H₂ ; le potentiel ne peut pas atteindre −2,44 V dans l'eau. Il n'y a donc **pas de risque de dépôt de gadolinium métallique** en compétition avec la précipitation de $\mathrm{Gd(OH)_3}$.

> [!PIEGE]
> Ne pas comparer E°(Gd³⁺/Gd) à E°(H⁺/H₂) = 0 V sans tenir compte du pH : à pH 7, le couple de l'eau est à −0,42 V. Mais ici la conclusion (pas de dépôt de Gd) est la même, et très robuste (−2,44 V est inaccessible dans l'eau).

#### Compléments de cours — Partie C (précipitation, électrolyse, potentiels)

**Produit de solubilité.** $\mathrm{Gd(OH)_3}_{\mathrm{(s)}} \rightleftharpoons \mathrm{Gd^{3+}} + 3\,\mathrm{HO^-}$, $K_s = 2\times10^{-23}$ à 298 K. Précipitation dès que $[\mathrm{Gd^{3+}}][\mathrm{HO^-}]^3 \geq K_s$ ; pH de début : $[\mathrm{HO^-}] = (K_s/[\mathrm{Gd^{3+}}])^{1/3}$, pH = 14 − pOH (Q19 : pH ≈ 7,1).

**Électrolyse de l'eau.** Cathode : $2\,\mathrm{H_2O} + 2e^- \to \mathrm{H_2} + 2\,\mathrm{HO^-}$ (milieu neutre/basique). Les HO⁻ formés localement font monter le pH à la cathode et précipitent les hydroxydes métalliques peu solubles (Q20). Bilan de l'électrodéposition : $2\,\mathrm{Gd^{3+}} + 6\,\mathrm{H_2O} + 6e^- \to 2\,\mathrm{Gd(OH)_3} + 3\,\mathrm{H_2}$.

**Potentiel de Nernst à 298 K.** $E = E^\circ + \frac{0{,}06}{n}\log\frac{[\text{ox}]}{[\text{red}]}$ ; pour l'eau à pH 7 : $E(\mathrm{H_2O/H_2}) = -0{,}06\times7 \approx -0{,}42$ V. Un métal de E° très négatif (Gd : −2,40 V) ne se dépose pas dans l'eau : l'eau est réduite avant (Q22).

**Cellule à trois électrodes.** Potentiostat + électrode de travail (cathode) + électrode de référence (ECS, mesure du potentiel via capillaire de Luggin) + contre-électrode (Pt, passage du courant) (Q21).

## Bilan

**Méthodes à retenir** :

- Structure électronique : Klechkowski pour la configuration « usuelle », électrons de plus grand n perdus à l'ionisation, stabilité des demi-couches à moitié pleines (4f⁷ de Gd³⁺) (Q1–Q2).
- Diagramme de prédominance d'un polyacide : frontières à pH = pKa, forme prédominante à pH donné (Q3).
- Dosage spectrophotométrique d'un métal par complexation colorée : Beer-Lambert avec additivité, point anguleux de A = f(q) = rapport stœchiométrique x/y, points isosbestiques (Q4–Q6).
- Tableau d'avancement à pH fixé avec taux de formation α ; constante conditionnelle K′ = K[H⁺]ᶻ → log K′ = log K − z·pH : pente −z, ordonnée à l'origine log K (Q7–Q8, Q10).
- Méthode du complexe sacrificiel : un ligand formant un complexe incolore et beaucoup plus stable déplace le métal d'un complexe coloré de constante modérée → chute d'absorbance dosable (Q9, Q11).
- Cristallographie : maille cc → 2 atomes, coordinence 8, $\rho = 2M/(N_Aa^3)$, $r = \sqrt3\,a/4$ (Q12–Q14).
- Équilibres hétérogènes : sublimation d'un produit gazeux éliminé sous vide → Le Chatelier (Q16) ; approximation d'Ellingham pour ΔrG°(T), avec les bons états physiques à T (Q17) ; volatilisation sélective sous vide (Q18).
- Électrochimie : pH de précipitation depuis Ks (Q19), électrolyse de l'eau et bilan de dépôt (Q20), cellule à trois électrodes + potentiostat (Q21), comparaison de potentiels de Nernst pour écarter le dépôt métallique (Q22).

**Pré-requis à revoir** : configurations électroniques et règles de remplissage, acidobasicité des polyacides, loi de Beer-Lambert et courbes de dosage, tableaux d'avancement et constantes conditionnelles, cristallographie des métaux (maille cc), thermochimie (ΔrG°(T), Ellingham, Le Chatelier), produit de solubilité, potentiel de Nernst et électrodes de référence.

**Questions classiques transposables à d'autres sujets** : Q3 (diagramme de prédominance d'un polyacide), Q6 (point anguleux d'une courbe de dosage), Q7–Q8 et Q10 (pente de log K′ vs pH), Q13–Q14 (maille cc : ρ et r), Q15–Q16 (ajustement d'équation avec contrainte, sublimation sous vide), Q17 (Ellingham avec états physiques), Q19 (pH de précipitation), Q22 (compétition eau/métal à la cathode).

**Lectures graphiques** : les valeurs tirées des figures 1 et 2 (Q4 à Q6, Q8) sont lues à la précision du tracé ; l'allure de la Q9 est déduite du raisonnement, sans courbe expérimentale fournie.
