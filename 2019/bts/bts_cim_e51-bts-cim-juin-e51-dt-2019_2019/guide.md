# BTS CIM — e51 bts cim juin — e51 dt 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c3bc5f5db4da6e43676a5ab1cc558f28e8e0f2d1#diff-7776e050279c5ab6dba7a0c678b9457019b0f6b9b9d1c6fbf0249d5eac81f482) |

## Présentation du sujet

La sous-épreuve E51 du BTS CIM 2019 porte sur la pré-industrialisation du support A. Ce connecteur du système « Smart Block » du minidrone est injecté pièce par pièce autour de quatre plots métalliques. Le projet dissocie le moulage et la pose des plots. Il faut établir si la production de huit pièces par cycle compense le prix du moule et la nouvelle opération manuelle. La fin de l’épreuve traite du choix d’un matériau et de l’effet du retour élastique sur un angle de pliage.

Les **19 questions** suivent les deux pages du fascicule « Travail demandé » (TD). Les références DT1 à DT12 désignent le dossier technique. Les références DC renvoient à la proposition de corrigé de la session. Les croquis de principe et les cotes permettent de restituer les réponses graphiques sur les feuilles DR.

**Organisation possible des 4 h, coefficient 2.** Garder 15 min pour lire le dossier et 15 min pour contrôler les unités, les tracés et les justifications. Le reste du temps peut se répartir ainsi.

| Parties | Travail à produire | Temps indicatif |
|---|---|---:|
| 1 et 2 | Grappe, coût par pièce et comparaison des deux procédés | 55 min |
| 3 et 4 | Calcul de verrouillage, capacités des presses et lecture des simulations | 35 min |
| 5 | Coupe du logement, choix des éléments du moule, éjection et gamme de fabrication | 95 min |
| 6 et 7 | Lecture d’un diagramme de matériaux et d’une table de correction angulaire | 25 min |

La coupe de Q5.3 et les croquis de Q5.4 demandent le plus de soin. Les questions 3.1 et 3.2 se traitent directement à partir du DT4, sans attendre le calcul de coût. Les trois dernières questions sont indépendantes de l’étude du support.

## Partie 1 — Estimer le coût de production du support

**Rappel de cours.** Une grappe est l’ensemble de la matière sortant du moule en un cycle, y compris le réseau qui conduit l’ABS jusqu’aux empreintes. Le coût moyen d’un support se calcule en divisant le coût du lot par le nombre de supports obtenus. La consommation de matière dépend de toute la grappe.

### Q1.1
> [!INDICATION]
> Isoler sur le DR1 le motif que l’on peut déplacer autour du centre de la carotte. Quels éléments doivent rester solidaires dans ce déplacement ?

> [!INDICATION]
> Diviser un tour complet en autant de secteurs que d’empreintes. Compter le motif déjà tracé.

#### Solution

Le nombre de sorties par cycle est donné par la colonne « Production du support modifié » du DT4. On trace le rayon qui passe par le milieu du seuil déjà dessiné. Il sert de direction de départ pour la répétition circulaire.

**La grappe comporte huit empreintes identiques autour d’une carotte centrale O.** On reproduit le motif complet du DR1, canal et seuil compris, par sept rotations successives autour du point O. Pour $n$ empreintes, le pas angulaire vaut

$$
\begin{aligned}
\theta &= \frac{360^\circ}{n} \\
\theta &= \frac{360^\circ}{8} \\
\theta &= 45^\circ.
\end{aligned}
$$

```text
                        ┌───────────┐
                        │           │
                        │     3     │
             ╱ ╲        │           │        ╱ ╲
           ╱     ╲      └─────┬─────┘      ╱     ╲
         ╱         ╲          │          ╱         ╲
       ╱     4     ╱          │          ╲     2     ╲
       ╲         ╱            │            ╲         ╱
         ╲     ╱╲             │             ╱╲     ╱
           ╲ ╱    ╲           │           ╱    ╲ ╱
                    ╲         │         ╱
                      ╲       │       ╱
┌───────┐               ╲     │     ╱               ┌───────┐
│       │                 ╲   │   ╱                 │       │
│       │                   ╲ │ ╱                   │       │
│   5   ├─────────────────────O─────────────────────┤   1   │
│       │                   ╱ │ ╲                   │       │
│       │                 ╱   │   ╲                 │       │
└───────┘               ╱     │     ╲               └───────┘
                      ╱       │       ╲
                    ╱         │         ╲
           ╱ ╲    ╱           │           ╲    ╱ ╲
         ╱     ╲╱             │             ╲╱     ╲
       ╱         ╲            │            ╱         ╲
       ╲     6     ╲          │          ╱     8     ╱
         ╲         ╱          │          ╲         ╱
           ╲     ╱      ┌─────┴─────┐      ╲     ╱
             ╲ ╱        │           │        ╲ ╱
                        │     7     │
                        │           │
                        └───────────┘
```

Chaque rectangle mesure 16 mm dans la direction radiale et 24 mm dans la direction tangentielle. La branche de 38 mm arrive au milieu du grand côté, avec un seuil de 1 mm (DC1). La rotation conserve les longueurs et les sections des huit chemins d’alimentation.

Le contrôle se fait en bout de tracé. Une rotation élémentaire supplémentaire appliquée à la huitième branche doit ramener exactement sur la première. Chaque grand côté regardant la carotte est perpendiculaire au rayon de sa branche.

> [!METHODE]
> Pour équilibrer géométriquement une alimentation, comparer les trajets complets de la carotte aux empreintes. Des canaux de même longueur peuvent présenter des résistances différentes si les sections ou les seuils diffèrent.

### Q1.2
> [!INDICATION]
> Repérer le couple de contours le plus rapproché. La donnée de 8 mm concerne l’espace laissé entre les pièces.

> [!INDICATION]
> Tracer la bissectrice de deux branches voisines et repérer les deux sommets symétriques qui encadrent cet espace.

#### Solution

L’écart le plus faible se mesure entre les deux sommets intérieurs en vis-à-vis de deux empreintes consécutives. Cette distance se répète huit fois par symétrie. On lit 11,50 mm sur la grappe cotée (DC1).

$$
\begin{aligned}
m &= d_{\min}-d_{\text{imposé}} \\
m &= 11{,}50-8 \\
m &= 3{,}50\ \mathrm{mm}.
\end{aligned}
$$

**La mise en grappe est validée avec 3,50 mm de marge.**

On peut retrouver le critère par projection. Soit $R$ la distance du point O au milieu de la face d’entrée d’une empreinte et $b$ la demi-largeur de cette face. L’angle entre une branche et la bissectrice vaut la moitié du pas. La distance du milieu de face à la bissectrice vaut $R\sin(\theta/2)$. Le sommet intérieur s’en rapproche de $b\cos(\theta/2)$.

$$
\begin{aligned}
d_{\min} &= 2\left(R\sin\frac{\theta}{2}-b\cos\frac{\theta}{2}\right) \\
R_{\min} &= \frac{d_{\text{imposé}}/2+b\cos(\theta/2)}{\sin(\theta/2)} \\
R_{\min} &= \frac{4+12\cos(22{,}5^\circ)}{\sin(22{,}5^\circ)} \\
R_{\min} &\approx 39{,}42\ \mathrm{mm}.
\end{aligned}
$$

La distance de 11,50 mm indiquée au DC1 correspond par ce calcul à une distance $R$ d’environ 44 mm, supérieure à la distance minimale requise.

> [!PIEGE]
> La cote de branche commence au bord de la carotte. Prendre son origine au centre déplacerait toutes les pièces vers l’intérieur et réduirait artificiellement la distance calculée.

### Q1.3
> [!INDICATION]
> Classer les données du DT4 selon leur fréquence. Certaines dépenses reviennent à chaque cycle, d’autres à chaque support, d’autres à chaque lot.

> [!INDICATION]
> Calculer séparément la masse du réseau d’alimentation et celle des pièces utiles. Pour les temps, écrire sur chaque ligne combien de fois l’opération se répète dans le mois.

> [!INDICATION]
> Ramener les grammes à des tonnes et les secondes à des heures avant d’appliquer les tarifs. Reporter le prix du moule dans la comparaison économique.

#### Solution

**Rappel de cours.** La masse s’obtient en multipliant le volume par la masse volumique. Un centimètre cube contient 1 000 mm³. Un kilogramme par mètre cube représente 0,001 g/cm³. Au tarif de 2 000 €/t, la matière coûte 2 €/kg, donc 0,002 € par gramme.

**Matière.** Il y a une seule carotte par cycle et un canal avec seuil par support. La masse volumique de l’ABS vaut $1{,}05\ \mathrm{g/cm^3}$. On prend la masse unitaire de 0,8 g indiquée au DT4 et on impute toute l’alimentation à la grappe.

$$
\begin{aligned}
V_{\mathrm{alim}} &= V_{\mathrm{carotte}}+nV_{\mathrm{canal+seuil}} \\
V_{\mathrm{alim}} &= 3\,000+8\times450 \\
V_{\mathrm{alim}} &= 6\,600\ \mathrm{mm^3} \\
m_{\mathrm{alim}} &= \rho V_{\mathrm{alim}} \\
m_{\mathrm{alim}} &= 1{,}05\times6{,}6 \\
m_{\mathrm{alim}} &= 6{,}93\ \mathrm{g}.
\end{aligned}
$$

$$
\begin{aligned}
m_{\mathrm{grappe}} &= m_{\mathrm{alim}}+nm_{\text{pièce}} \\
m_{\mathrm{grappe}} &= 6{,}93+8\times0{,}8 \\
m_{\mathrm{grappe}} &= 13{,}33\ \mathrm{g} \\
m_{\text{imputée}} &= \frac{m_{\mathrm{grappe}}}{n} \\
m_{\text{imputée}} &= 1{,}66625\ \mathrm{g}.
\end{aligned}
$$

**Temps de presse.** Pour le lot mensuel de $N_L$ supports, on ajoute à l’injection une heure de montage, réglage et démontage. Le taux de 60 €/h est appliqué à toute l’occupation de la presse, comme au DC2. Le dossier ne donne ce taux que pour le montage du moule : son application à l’injection est une hypothèse de calcul.

$$
\begin{aligned}
n_{\mathrm{cycles}} &= \frac{N_L}{n} \\
n_{\mathrm{cycles}} &= \frac{8\,000}{8} \\
n_{\mathrm{cycles}} &= 1\,000 \\
t_{\mathrm{inj}} &= n_{\mathrm{cycles}}t_{\mathrm{cycle}} \\
t_{\mathrm{inj}} &= 1\,000\times 12\ \mathrm{s} \\
t_{\mathrm{inj}} &= 3\ \mathrm{h}\ 20\ \mathrm{min} \\
t_{\mathrm{presse}} &= t_{\mathrm{inj}}+t_{\text{préparation}} \\
t_{\mathrm{presse}} &= 4\ \mathrm{h}\ 20\ \mathrm{min}.
\end{aligned}
$$

Pour chaque poste facturé à l’heure, on multiplie le temps en heures par le coût horaire, puis on divise par le nombre de pièces auquel ce temps se rapporte.

**Coût de réalisation hors achat du moule (DR2).** Les 10 s de montage couvrent les quatre plots d’un support. L’entretien est effectué une fois par lot.

| Poste | Principe du calcul | Calcul en euros | Coût par support |
|---|---|---|---:|
| ABS à 2 000 €/t | Masse imputée en tonnes × prix à la tonne | $1{,}66625\times2\,000/10^6$ | 0,0033325 € |
| Presse, 260 € par lot | Durée d’occupation × taux horaire / effectif du lot | $60(1+12\,000/3\,600)/8\,000$ | 0,0325 € |
| Pose des plots | Durée par support × taux horaire | $40\times10/3\,600$ | 0,111111… € |
| Entretien, 80 € par lot | Durée d’entretien × taux horaire / effectif du lot | $40\times2/8\,000$ | 0,0100 € |

$$
\begin{aligned}
c &= c_{\mathrm{ABS}}+c_{\mathrm{presse}}+c_{\mathrm{pose}}+c_{\mathrm{entretien}} \\
c &= 0{,}0033325+0{,}0325+\frac{40\times10}{3\,600}+0{,}01 \\
c &\approx 0{,}156944\ \text{euro par support}.
\end{aligned}
$$

Le lot revient à **1 255,55 €**, soit environ **0,157 € par support**. Avec les montants intermédiaires du DC2, notamment 0,11 € pour la pose et 0,00332 € pour l’ABS, on retrouve **0,15582 €**. La suite conserve les valeurs non arrondies et indique les repères correspondants du DC.

**Contrôle par le lot complet.** Mille grappes consomment 13,33 kg d’ABS, soit 26,66 €. L’opération manuelle exige 80 000 s pour le lot, soit 22 h 13 min 20 s. Son coût est d’environ 888,89 €. En ajoutant les 260 € de presse et les 80 € d’entretien, on retrouve le total précédent.

L’opération la plus coûteuse est donc la pose des plots. Un écart d’un millième d’euro sur ce poste représente déjà 8 € par mois. Cela explique la sensibilité de l’abscisse d’intersection aux arrondis.

> [!PIEGE]
> Les 10 s sont données pour les quatre plots d’une pièce. Les multiplier par quatre surestime le coût. Les diviser par huit reviendrait à supposer que les plots des huit pièces sont tous montés en 10 s.

## Partie 2 — Valider la solution pour la production des supports

**Rappel de cours.** Pour un volume $N$ de production, un coût fixe $F$ et un coût moyen hors investissement $c$, le modèle affine s’écrit

$$
C(N)=F+cN.
$$

L’ordonnée à l’origine représente l’investissement initial. La pente mesure le coût supplémentaire d’une pièce dans ce modèle. Le seuil de rentabilité entre deux procédés est l’abscisse à laquelle leurs coûts cumulés sont égaux.

### Q2.1
> [!INDICATION]
> Calculer d’abord ce que coûte une même quantité de huit supports dans chaque procédé. Identifier la dépense engagée avant le premier cycle.

> [!INDICATION]
> Vérifier l’unité de l’axe horizontal du DR3 avant d’y reporter le coefficient directeur.

#### Solution

Le DT3 désigne par « lot » la fabrication mensuelle de 8 000 pièces. En Q2.1, le groupe de huit représente la quantité obtenue en un cycle du nouveau procédé. Pour fournir la même quantité, le procédé actuel effectue huit cycles.

L’ancien moule est amorti. Le nouveau coûte 5 000 € une seule fois. Pour $g$ groupes de huit supports, les coûts cumulés, en euros, sont

$$
\begin{aligned}
C_1(8g) &= 8g\times0{,}50 \\
C_1(8g) &= 4g \\
C_2(8g) &= 5\,000+8cg \\
C_2(8g) &\approx 5\,000+1{,}25555g.
\end{aligned}
$$

Chaque groupe de huit ajoute donc **4 € en production actuelle** et **environ 1,256 € en production envisagée**. Pour le tracé du DR3, l’abscisse $N$ compte les supports. Avec $N=8g$, on obtient

$$
\boxed{C_1(N)=0{,}50N}
$$

$$
\boxed{C_2(N)=5\,000+cN}
$$

Pour huit pièces, les deux totaux sont donc de 4 € et d’environ 5 001,26 € si l’on impute tout l’achat du moule au démarrage. Le modèle répartit les frais de chaque lot mensuel sur 8 000 supports. Avec la valeur du DC2, la seconde droite s’écrit $C_2(N)=5\,000+0{,}15582N$.

Le deuxième groupe de huit augmente le coût cumulé du seul montant de sa fabrication. Avec la valeur unitaire du DC2, l’accroissement par grappe est de 1,24656 €.

> [!PIEGE]
> Si l’on ajoutait au coût unitaire une part des 5 000 € d’investissement tout en gardant cette somme comme ordonnée à l’origine, le moule serait compté deux fois.

### Q2.2
> [!INDICATION]
> Pour tracer chaque droite, chercher deux points suffisamment éloignés. L’un des deux peut être obtenu avant même le début de la production.

> [!INDICATION]
> Placer aussi un point au bout d’un mois puis un autre au bout de deux mois. Comparer l’ordre des courbes à ces deux dates.

#### Solution

Sur le DR3, on porte **1 000 pièces par centimètre** en abscisse et **1 000 € par centimètre** en ordonnée. Les deux droites passent par les points du tableau. La dernière colonne donne les repères du tracé avec le coût unitaire du DC2.

| Nombre de supports | $C_1$ en € | $C_2$ en € | $C_2$ en € avec 0,15582 €/pièce |
|---:|---:|---:|---:|
| 0 | 0 | 5 000,00 | 5 000,00 |
| 8 000 | 4 000 | 6 255,55 | 6 246,56 |
| 10 000 | 5 000 | 6 569,44 | 6 558,20 |
| 16 000 | 8 000 | 7 511,10 | 7 493,12 |

```text
Coût cumulé en milliers d’euros
8 │                                                / C1
  │                                            ×/··· C2
7 │                                  ········/·
  │                        ··········     /
6 │               ·········            /
  │     ··········                  /
5 │·····                         /
  │                           /
4 │                        /
  │                     /
3 │                  /
  │               /
2 │            /
  │         /
1 │      /
  │   /
0 │/
  └┬───────────┬───────────┬───────────┬───────────┬──→
   0           4           8          12          16
                         Milliers de supports
```

**Les deux droites se croisent vers 14 600 pièces et 7 300 €.** À droite de ce point, le projet est le moins coûteux.

**Lecture du graphique.** À 8 000 pièces, l’ancien procédé coûte environ 2 256 € de moins. À 16 000 pièces, il coûte environ 489 € de plus. Il existe donc un point de croisement dans cet intervalle. La pente de la droite du projet est plus faible, ce qui assure que le gain se maintient ensuite.

> [!METHODE]
> Pour reporter un point sur le DR3, diviser la quantité et le coût par 1 000. Par exemple, pour 10 000 pièces, le point du projet se situe à 10 cm de l’axe vertical et à environ 6,57 cm au-dessus de l’axe horizontal.

### Q2.3
> [!INDICATION]
> Exprimer l’économie apportée par un support avant le remboursement du moule. Quelle quantité permet de cumuler une économie égale à l’investissement ?

> [!INDICATION]
> Distinguer l’abscisse théorique, la première quantité réalisable par cycles complets et le mois auquel le résultat est constaté.

#### Solution

À l’intersection des droites, l’économie cumulée sur les supports couvre le prix du moule.

$$
\begin{aligned}
C_1(N_*) &= C_2(N_*) \\
(0{,}50-c)N_* &= 5\,000 \\
N_* &= \frac{5\,000}{0{,}50-c} \\
N_* &\approx 14\,574{,}86.
\end{aligned}
$$

Le seuil théorique correspond à **14 575 supports à l’unité supérieure**, soit **14 576 supports par grappes entières**. Au rythme de 8 000 supports par mois, le délai moyen vaut

$$
\begin{aligned}
T &= \frac{N_*}{N_L}\times 1\ \text{mois} \\
T &\approx 1{,}82\ \text{mois}.
\end{aligned}
$$

Avec le coût de 0,15582 € du DC2, l’intersection est à **14 527,28 pièces** environ, soit 14 528 pièces par grappes entières. Les deux calculs donnent un **retour sur investissement au deuxième mois**.

Pour contrôler l’arrondi, on divise le seuil théorique par huit puis on prend l’entier supérieur. Avec le coût non arrondi, on trouve environ 1 821,86 grappes, donc 1 822 cycles. Le point de croisement des droites a une ordonnée d’environ 7 287,43 €.

Pour retrouver précisément le tracé du DC3, le calcul avec sa pente est

$$
\begin{aligned}
N_{\mathrm{DC}} &= \frac{5\,000}{0{,}50-0{,}15582} \\
N_{\mathrm{DC}} &\approx 14\,527{,}28.
\end{aligned}
$$

La différence d’environ 48 supports est inférieure à un demi-millimètre à l’échelle du tracé. Le délai lu au dixième de mois est de 1,8 mois dans les deux cas.

> [!PIEGE]
> Le seuil lu sur une droite qui répartit les coûts de lot est une estimation continue. Si l’on attend la fin de chaque lot pour dresser le bilan, le premier résultat positif est celui du deuxième lot.

### Q2.4
> [!INDICATION]
> Relever sur le DT3 la durée maximale acceptée et la taille de la série. Établir si les deux conditions sont satisfaites.

#### Solution

Au terme du deuxième lot, l’économie nette, achat du moule compris, vaut

$$
\begin{aligned}
G(2N_L) &= 2N_L(0{,}50-c)-5\,000 \\
G(16\,000) &\approx 488{,}90\ \text{euros}.
\end{aligned}
$$

**La solution à huit empreintes est validée économiquement.** Le deuxième lot suffit à couvrir l’investissement, dans la limite demandée de six mois. La série de 100 000 pièces dépasse largement le seuil.

Le délai maximal correspond à une production de 48 000 supports. En appliquant le même modèle à six lots entiers, on obtient environ 11 466,71 € d’économie nette. Ce contrôle utilise des lots complets, pour lesquels le calcul par pièce répartit exactement les frais de préparation et d’entretien.

> [!METHODE]
> Une conclusion économique précise le procédé choisi, la grandeur qui sert à décider et la contrainte correspondante. Un faible coût unitaire ne suffit pas lorsque la durée de production est limitée.

## Partie 3 — Choisir un moyen de production

**Rappel de cours.** La pression sur la surface projetée au plan de joint tend à séparer les deux demi-moules. Le dispositif de verrouillage doit s’opposer à cet effort. Le groupe d’injection doit aussi fournir le volume de matière d’une grappe et atteindre la pression prescrite.

### Q3.1
> [!INDICATION]
> Dresser le même inventaire qu’en Q1.3, en lisant cette fois les lignes de surfaces projetées au DT4.

> [!INDICATION]
> Choisir un couple d’unités de pression et de surface dont le produit donne directement une force. Tenir compte du préfixe de l’unité du tableau réponse.

#### Solution

On applique uniformément la pression fournie pour l’ABS. Il faut évaluer l’aire qui serait visible en regardant la grappe dans la direction d’ouverture du moule.

La pression agit sur la surface projetée de la grappe dans le plan de joint. La carotte est commune aux huit empreintes.

$$
\begin{aligned}
S &= S_{\mathrm{carotte}}+n(S_{\mathrm{canal+seuil}}+S_{\text{pièce}}) \\
S &= 450+8(150+358) \\
S &= 4\,514\ \mathrm{mm^2}.
\end{aligned}
$$

La pression d’injection de 1 000 bars correspond à $100\ \mathrm{N/mm^2}$. L’effort tendant à ouvrir le moule vaut

$$
\begin{aligned}
F_{\mathrm{ouv}} &= pS \\
F_{\mathrm{ouv}} &= 100\times4\,514\ \mathrm{N} \\
F_{\mathrm{ouv}} &= 451{,}4\ \mathrm{kN}.
\end{aligned}
$$

**L’effort de verrouillage doit dépasser 451,4 kN**, soit 45 140 daN.

**Vérification en unités d’atelier.** Un bar vaut $10^5\ \mathrm{Pa}$ et un centimètre carré représente $10^{-4}\ \mathrm{m^2}$. Leur produit vaut 10 N, soit un décanewton. La surface projetée de 4 514 mm² représente 45,14 cm².

$$
\begin{aligned}
F_{\mathrm{ouv}} &= (1\,000\ \mathrm{bar})\times(45{,}14\ \mathrm{cm^2}) \\
F_{\mathrm{ouv}} &= 45\,140\ \mathrm{daN}.
\end{aligned}
$$

La proposition du DC4 arrondit la surface à 45 cm² avant multiplication et obtient 45 000 daN. Ce niveau de précision suffit pour classer les trois presses.

> [!PIEGE]
> Compter la carotte une seule fois. Les empreintes et leurs canaux sont répétés huit fois. Les dimensions hors tout des plaques relèvent de l’encombrement du moule.

### Q3.2
> [!INDICATION]
> Utiliser la colonne du support modifié au DT4. Reprendre le volume d’alimentation de Q1.3 et ajouter le volume des empreintes remplies.

> [!INDICATION]
> Écrire les besoins dans les mêmes unités que les capacités des trois presses. Le volume est donné par cycle.

#### Solution

Le support modifié occupe 773 mm³. On ajoute le volume de l’alimentation à celui des huit pièces.

$$
\begin{aligned}
V_{\mathrm{grappe}} &= V_{\mathrm{carotte}}+n(V_{\mathrm{canal+seuil}}+V_{\text{pièce}}) \\
V_{\mathrm{grappe}} &= 3\,000+8(450+773) \\
V_{\mathrm{grappe}} &= 12\,784\ \mathrm{mm^3}.
\end{aligned}
$$

**La presse doit injecter 12,784 cm³ par cycle.** Le tableau de choix du DR4 se complète avec les capacités du DT4.

| Critère | Besoin | DEMAG 500 | ARBURG 170S | BABYPLAST 6/12 |
|---|---:|---:|---:|---:|
| Verrouillage (daN) | plus de 45 140 | 150 000 | 15 000 | 6 200 |
| Volume (cm³) | 12,784 | 231 | 15 | 15 |
| Pression (bar) | 1 000 | 1 855 | 2 000 | 1 100 |

On vérifie le volume par addition des deux contributions. Les huit supports occupent 6 184 mm³, le réseau d’alimentation 6 600 mm³. Le réseau représente donc à lui seul un peu plus de la moitié du volume injecté.

Si l’on multiplie le volume de la grappe par la masse volumique de l’ABS, on trouve environ 13,42 g. La petite différence avec Q1.3 vient de la masse de pièce fournie au dixième de gramme. Un volume de 773 mm³ donne en effet 0,81165 g, cohérent avec les 0,8 g du DT4.

> [!METHODE]
> Conserver la grandeur fournie pour le calcul demandé. La presse se choisit à partir du volume géométrique. La ligne de masse du tableau de coût utilise la masse unitaire indiquée.

### Q3.3
> [!INDICATION]
> Comparer chaque colonne à l’ensemble des besoins. Repérer le critère qui suffit à éliminer une machine.

#### Solution

Les trois presses ont un volume injectable et une pression maximale suffisants. L’ARBURG et la BABYPLAST ne développent respectivement que 150 et 62 kN au verrouillage. **Seule la DEMAG 500 convient** avec ses 1 500 kN disponibles pour un effort d’ouverture de 451,4 kN.

Les 2 000 bars de l’ARBURG caractérisent la pression d’injection. Sa force de fermeture reste limitée à 15 000 daN. Ces deux caractéristiques concernent des organes distincts de la presse.

> [!PIEGE]
> Il faut satisfaire simultanément les trois conditions. Une réserve de pression ou de volume ne compense pas un défaut de force de fermeture.

## Partie 4 — Exploiter les données rhéologiques du support

**Rappel de cours.** Le seuil est la zone d’entrée du polymère dans une empreinte. La perte de charge mesure la chute de pression au cours du remplissage. Au contact des parois froides, le polymère se solidifie progressivement. La gaine libre est une grandeur lue sur les cartes ; le dossier n’en donne pas de définition. Pour pouvoir éjecter toute la pièce, il faut attendre que la zone la plus lente ait suffisamment refroidi.

### Q4.1
> [!INDICATION]
> Lire séparément la légende de chacune des six cartes des DT5 à DT7. Une même couleur peut correspondre à deux valeurs différentes.

> [!INDICATION]
> Pour chaque ligne, préciser quelle valeur extrême commande la comparaison et dans quel sens la grandeur est favorable. Reporter ensuite les notes dans l’ordre des colonnes du DR5.

#### Solution

Les flèches jaunes des cartes indiquent le seuil. En suivant la progression des couleurs à partir de la flèche, on repère les régions atteintes après la plus grande chute de pression. Pour le temps d’éjection, la zone la plus lente se trouve sur le relief central du support.

Les valeurs hautes des légendes des DT5 à DT7 permettent de comparer les deux simulations. L’emplacement 1 est en bout de pièce. L’emplacement 2 est au milieu du grand côté.

| Grandeur lue | Emplacement 1 | Emplacement 2 | Critère retenu |
|---|---:|---:|---|
| Perte de charge maximale | 316,4 bar | 261,1 bar | La plus faible |
| Temps maximal avant éjection | 9,342 s | 5,358 s | Le plus court |
| Gaine libre maximale | 1,917 mm | 1,405 mm | La plus grande, selon le classement du DC5 |

On inscrit 1 pour l’emplacement préféré sur chaque critère et 0 pour l’autre.

| Position du seuil | Pertes de charge | Temps avant éjection | Gaine libre | Total |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 | **1** |
| 2 | 1 | 1 | 0 | **2** |

**Portée du critère de gaine libre.** La légende du premier cas va de 0 à 1,917 mm. Celle du second va de 0,276 à 1,405 mm. Le point donné au cas 1 dans le DC5 correspond à la comparaison des valeurs hautes. Une comparaison des seuls minima conduirait à une autre lecture. Les valeurs hautes ne donnent donc ni la valeur moyenne ni l’uniformité de la gaine libre sur la pièce.

> [!METHODE]
> Un contrôle rapide du tableau consiste à sommer les deux notes de chaque colonne. Un critère départageant les deux solutions doit distribuer exactement un point.

### Q4.2
> [!INDICATION]
> Comparer les totaux avec la même pondération pour les trois critères. Justifier le choix par les grandeurs physiques qui ont fait la différence.

#### Solution

**On retient l’emplacement 2, au milieu du grand côté.** À poids égaux, il remporte deux critères sur trois. La perte de charge maximale diminue de 55,3 bar et le temps maximal avant éjection de 3,984 s. L’emplacement 1 conserve l’avantage sur la valeur maximale de gaine libre.

Pour quantifier l’un des écarts, on prend le cas 1 comme référence.

$$
\begin{aligned}
\Delta t &= t_1-t_2 \\
\Delta t &= 9{,}342-5{,}358 \\
\Delta t &= 3{,}984\ \mathrm{s}.
\end{aligned}
$$

Le libellé de la seconde simulation mentionne aussi une modification d’épaisseur. Les cartes permettent de comparer les deux configurations proposées. Elles ne permettent pas d’isoler l’effet du seul déplacement du seuil.

> [!PIEGE]
> Le DT7 représente le temps avant éjection. Le DT4 donne 12 s pour le cycle complet, valeur à conserver dans le calcul économique.

## Partie 5 — Choisir une solution d’injection plastique

**Rappel de cours.** Un lamage est un logement cylindrique à fond plat. Son épaulement assure un appui axial. Dans le moule, la broche donne sa forme au passage du plot et l’éjecteur tubulaire applique une poussée autour de ce passage. La dernière question vise une autre broche, celle que désigne la flèche du DT10.

### Q5.1
> [!INDICATION]
> Comparer le plot surmoulé du DT2 et le nouveau plot du DT3. Imaginer la trajectoire de la nouvelle pièce métallique lorsqu’on l’introduit dans l’ABS déjà solidifié.

> [!INDICATION]
> En coupe axiale, distinguer la surface qui arrête le plot, celle qui le centre et le plan sur lequel la carte doit reposer.

> [!INDICATION]
> Coter le logement à partir du diamètre de la collerette. Compter combien de fois le jeu dessiné d’un seul côté intervient dans le diamètre.

#### Solution

Le nouveau plot possède une collerette unique. Son corps de centrage doit pouvoir traverser l’ouverture du support et sa collerette doit être arrêtée par l’épaulement. Un logement étagé permet ce montage sans déformer la pièce moulée.

Les quatre logements sont identiques. En coupe axiale, le plot entre par le côté emboîtement, queue vers la carte. La collerette prend appui au fond d’un lamage. Le corps cylindrique se centre dans le passage débouchant. La coupe ci-dessous passe par deux parois opposées de la partie fendue. Les hachures repèrent l’ABS et les jeux sont agrandis pour la lecture.

```text
    Côté emboîtement                    Côté carte
                 ABS du support           │
                      ┌────────────┐      │
                      │////////////│      │
                      └────┐///////│      │
                       A ↕ │///////│      │
                        ┌──┼───────┘      │
                        │  │ ↕ jeu        │
                        │  └───────┐      │
  ┌─────────────────────┤          │←─J──→│
  └─────────────────────┤          │      │
                        │          └──────┼─────────┐
  ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ ·
                        │          ┌──────┼─────────┘
  ┌─────────────────────┤          │      │ Ø 0,60
  └─────────────────────┤          │      │
                        │  ┌───────┘      │
                        │  │              │
                        └──┼───────┐      │
                           │///////│      │
                      ┌────┘///////│      │
                      │////////////│      │
                      └────────────┘      │
    Ø 1,89            Ø 2,90   Ø 2,40   carte
```

Pour le tracé à l’échelle du DR6, on prend pour origine la face de la collerette côté partie fendue et pour sens positif l’axe dirigé vers la carte. Les cotes réelles du DT3 sont en millimètres.

| Tronçon du plot | Début axial | Fin axiale | Diamètre extérieur |
|---|---:|---:|---:|
| Partie fendue | −2,20 | 0 | 1,89 |
| Collerette | 0 | 0,25 | 2,90 |
| Corps de centrage | 0,25 | 1,00 | 2,40 |
| Queue à souder | 1,00 | 2,70 | 0,60 |

**Construction du profil.** Reporter les abscisses du tableau sur l’axe. À chaque abscisse, tracer une perpendiculaire puis porter la moitié du diamètre de part et d’autre de l’axe. Avec un facteur d’agrandissement $k$, une longueur réelle $L$ se trace sur le papier avec la longueur $kL$. L’indication chiffrée de la cote reste celle de la pièce réelle.

Par exemple, les deux faces planes de la collerette sont séparées de 0,25 mm. Le début de la queue se trouve à 0,25 mm plus 0,75 mm de l’origine. La longueur propre de cette queue est de 1,70 mm.

La paroi de la partie fendue a une épaisseur de 0,20 mm et chacune des quatre fentes mesure 0,20 mm de large. Avec le jeu radial $A$ de 0,30 mm retenu sur le DC6, le lamage a pour diamètre

$$
\begin{aligned}
D &= d_{\mathrm{collerette}}+2A \\
D &= 2{,}90+2\times0{,}30 \\
D &= 3{,}50\ \mathrm{mm}.
\end{aligned}
$$

**Le jeu de guidage au droit du corps de 2,40 mm est limité à 0,10 mm.** Le jeu axial $J$ entre l’épaulement de la queue et la carte doit rester positif pour que **la carte repose sur le support**. La queue traverse la carte pour le soudage.

On peut contrôler le jeu axial par une chaîne de cotes. Si $h$ désigne la distance du fond du lamage au plan d’appui de la carte, la longueur de corps qui dépasse du fond vers la carte est de 0,75 mm.

$$
\begin{aligned}
J &= h-0{,}75\ \mathrm{mm} \\
J &>0.
\end{aligned}
$$

Une valeur positive garantit que l’épaulement métallique ne soulève pas la carte. Le DT3 donne les dimensions du plot seul. La hauteur exacte du plan d’appui doit provenir du dessin du support.

> [!PIEGE]
> Le jeu de 0,30 mm se place au rayon, entre le bord de la collerette et le lamage. Le jeu de guidage se place plus loin sur l’axe, entre le corps de 2,40 mm et l’alésage. Ces deux jeux ont des fonctions différentes.

### Q5.2
> [!INDICATION]
> Repérer la lettre D sur chacun des deux dessins de catalogue. Identifier les deux surfaces qui coulissent l’une sur l’autre.

> [!INDICATION]
> Sur la ligne du diamètre retenu, chercher les longueurs disponibles. En coupe, comparer le point de départ de la broche à celui de l’éjecteur tubulaire.

#### Solution

La référence commerciale associe le numéro de la famille, le diamètre nominal D et la longueur L. La ligne colorée du catalogue confirme l’existence du couple retenu. Le dessin de tête de page illustre la syntaxe de commande.

On associe à chaque logement une broche pleine et un éjecteur tubulaire coaxiaux. Le diamètre de 3,50 mm est commun à la tige de la broche et à l’alésage de guidage du tube.

| Fonction | Série | Longueur catalogue | Référence | Nombre par support |
|---|---|---:|---|---:|
| Broche formant le logement | Éjecteur plein 628 | 160 mm | **628-3.5-160** | 4 |
| Poussée annulaire | Éjecteur tubulaire 626 | 100 mm | **626-3.5-100** | 4 |

Sur le détail C du DC7, la lecture à l’échelle donne des longueurs en place d’environ 129 mm pour la broche et 83 mm pour le tube, têtes comprises. Les longueurs de 125 et 75 mm sont trop courtes. Les premières longueurs disponibles au-dessus de ces valeurs aux DT8 et DT9 sont 160 et 100 mm, à ajuster à l’empilage. Le tube a un diamètre extérieur de 6 mm.

**Lecture des lignes de catalogue.** Toutes les dimensions de ce tableau sont en millimètres.

| Repère | 628, pièce pleine | 626, pièce tubulaire |
|---|---|---|
| D | Tige de 3,50 g6 | Alésage de 3,50 H5 |
| C, diamètre de tête | 7 | 12 |
| E, épaisseur de tête | 3 | 5 |
| R, raccordement sous tête | 0,3 | 0,5 |
| Dimensions propres au tube | Sans objet | Extérieur de 6 g6, alésage dégagé de 4, portée de guidage de 45 |

Sur la feuille A3 du DC7, le détail C est au double de la grandeur réelle. La distance entre le dos de chaque tête et l’extrémité moulante se lit dans la direction de l’axe. On divise les longueurs graphiques, environ 258 et 165 mm, par deux. La broche traverse la batterie depuis la semelle arrière. Le tube part de la batterie, plus près du plan de joint.

Les nombres 246 × 276 et 218 × 246 du DT8 sont les dimensions des plaques dans leur plan. Le DT8 précise que la batterie n’est pas dimensionnée. C’est la coupe de montage, avec le choix fourni au DC6, qui complète ces données.

> [!METHODE]
> Vérifier séparément la compatibilité des diamètres, la disponibilité des longueurs et la place des têtes. Les quatre passages d’une empreinte correspondent à quatre paires. Pour huit empreintes identiques, on compte donc 32 paires.

### Q5.3
> [!INDICATION]
> Tracer l’axe commun des deux composants dans la coupe générale et le prolonger dans les deux détails. Déterminer quelle pièce doit rester liée à la semelle pendant l’éjection.

> [!INDICATION]
> Placer d’abord les deux têtes et leurs appuis en C. Suivre ensuite les contours jusqu’au contact avec le plastique dans le détail D.

> [!INDICATION]
> Faire mentalement avancer la batterie. Vérifier que les pièces mobiles disposent de leur course, que la poussée porte sur l’ABS et que le trou reste ouvert au moulage.

#### Solution

Sur la coupe B-B, la semelle du demi-moule mobile est du côté opposé à la buse. La pièce plastique se situe près du plan de joint. Il faut suivre le même passage de plot sur les trois vues. Le détail C montre la fixation et le guidage général, tandis que le détail D agrandit l’extrémité moulante.

**La broche B est solidaire de la semelle du demi-moule mobile. Le tube T est solidaire de la batterie d’éjection.** En coupe axiale, le montage au repos du DR7 se représente ainsi, du dos de la semelle vers l’empreinte fixe. Les signes `#` désignent les plaques et les signes `+` la matière moulée.

```text
Semelle arrière       #####BBBBBBBBB#####   tête de B
                      ###### BBBBB ######
Plaque d’appui        ###### BBBBB ######
Porte-éjecteurs       ##TTTTTBBBBBTTTTT##   tête de T
                      #####TTBBBBBTT#####
Espace de course           TTBBBBBTT        ↓ éjection
Plaque mobile         #### TTBBBBBTT ####
Guide côté empreinte  #####TTBBBBBTT#####
Support en ABS        +++++++BBBBB+++++++   lamage
                      ++++++++BBB++++++++   passage
Empreinte fixe        ###################   fermeture
```

**Détail C, agrandissement × 2.** Loger la tête de B (Ø 7 mm, épaisseur 3 mm) dans la semelle arrière. La tige traverse librement la batterie. La tête de T (Ø 12 mm, épaisseur 5 mm) est emprisonnée dans le lamage de la plaque porte-éjecteurs par la plaque d’appui.

**Détail D, agrandissement × 5.** Guider le diamètre extérieur de 6 mm du tube dans l’empreinte mobile et son alésage de 3,50 mm sur la broche, avec l’ajustement H5/g6. Au repos, la face annulaire du tube affleure la surface moulante. La broche fait saillie, avec un épaulement formant le lamage et un bout réduit qui rejoint l’empreinte opposée pour obtenir le trou débouchant.

Une fois le moule ouvert, la batterie avance par rapport à la semelle. Le tube pousse l’ABS autour du passage et dégage la pièce de la broche. Le retour de la batterie rétablit l’affleurement.

**Contrôle des deux détails.** Sur le dessin au repos, les quatre vérifications suivantes permettent de contrôler la coupe.

| Zone | Vérification graphique | Raison |
|---|---|---|
| Tête de la broche | Appui dans la semelle et passage libre dans les plaques intermédiaires | La batterie peut se déplacer indépendamment de la broche. |
| Tête du tube | Collerette prise entre les plaques de la batterie, rayon sous tête dégagé | La batterie entraîne le tube à l’aller et au retour. |
| Guidage | Jeu de dégagement en arrière des portées et centrage au voisinage de la cavité | Le tube coulisse en restant coaxial avec la broche. |
| Extrémités | Couronne du tube au niveau de la surface moulante, téton de la broche en contact avec la partie opposée | La poussée porte sur l’anneau de plastique et la matière ne ferme pas le passage. |

En coupe longitudinale, on laisse la broche pleine sans hachures. On représente les deux parois du tube sectionné en hachures distinctes de celles des plaques adjacentes.

> [!PIEGE]
> Si les deux têtes étaient entraînées ensemble par la batterie, le mouvement relatif nécessaire pour extraire la pièce de la broche disparaîtrait.

### Q5.4
> [!INDICATION]
> Observer le fond du dégagement et les détails B et C du DT10. Quelles surfaces sont de révolution et quel contour pourrait être découpé avec un fil traversant ?

> [!INDICATION]
> Chercher un plan de séparation permettant de produire le fond du dégagement par l’extrémité d’une pièce rapportée.

> [!INDICATION]
> Repérer l’origine de la cote de 3,50 mm avant de calculer la longueur de cette pièce. Prévoir aussi une liaison qui maintienne sa position.

#### Solution

**Rappel de cours.** Le tournage engendre les surfaces de révolution. En électroérosion à fil, un fil tendu découpe un contour traversant dans une pièce conductrice. Il faut donc que le profil reste accessible de part en part selon la direction du fil. Un fond arrêté à une profondeur déterminée pose ici la difficulté.

**On réalise la broche du DT10 en deux pièces goupillées**, un corps cylindrique ouvert longitudinalement et un insert prismatique. L’ouverture du corps traverse la pièce et peut se découper au fil. L’extrémité de l’insert forme le fond du dégagement. Cette décomposition évite l’électroérosion par enfonçage.

| Phase | Machine | Opération et état obtenu |
|---|---|---|
| 1 | Tour | Dresser le rond et tourner les deux portées coaxiales. Le corps est au Ø 5,21 sur 27,50 mm et le bout au Ø 4,25 sur 2,50 mm. |
| 2 | Machine d’électroérosion à fil | Fil parallèle à l’axe, ouvrir le profil du corps par le côté C sur toute la longueur. Conserver la paroi côté B et les deux branches en bout. |
| 3 | Fraiseuse | Dresser les faces du brut d’insert et régler sa longueur pour que sa face arrière affleure celle du corps. |
| 4 | Machine d’électroérosion à fil | Découper le profil complémentaire de l’insert. Respecter l’arrondi R 1,30 du détail C et les raccordements admis au DT10. |
| 5 | Perceuse puis poste d’assemblage | Ajuster l’insert, le maintenir en position, percer et aléser transversalement les deux pièces ensemble, puis poser la goupille. |

Croquis des états successifs. Les phases 1, 3 et 5 sont vues de profil, les phases 2 et 4 en bout. En phase 5, les deux branches visibles depuis l’ouverture restent reliées par le dos du corps. Les lettres I et G repèrent l’insert et la goupille.

```text
       Avant                             Après
1   ┌────────────────┐                ┌──────────────┐
    │      rond      │     →       ┌──┘              │
    │                │             └──┐              │
    └────────────────┘                └──────────────┘

2        _____                          _____
       /  ___  \                      / _____\
      |  (   )  |          →         | (        ouverture
       \  ‾‾‾  /                      \ ‾‾‾‾‾/
         ‾‾‾‾‾                          ‾‾‾‾‾

3   ╭───────────────╮                ┌────────────┐
    │  brut insert  │      →         │   24 mm    │
    ╰───────────────╯                └────────────┘

4       ┌───────┐                        _______
        │       │          →            (___I___)
        └───────┘

5      ┌──────────────┐               ┌──────────G───┐
    ┌──┘              │            ┌──┘          G   │
    └─────────────────┘            └─────┬───────G───┤
        + IIIIIIIIIIII     →             │IIIIIIIGIII│
    ┌─────────────────┐            ┌─────┴───────G───┤
    └──┐              │            └──┐          G   │
       └──────────────┘               └──────────G───┘
```

Le retrait $a$ du fond par rapport à l’épaulement vaut 3,50 mm. Le fond est donc à 6,00 mm des pointes. L’insert occupe le reste du corps.

$$
\begin{aligned}
L_I &= L_{\mathrm{corps}}-a \\
L_I &= 27{,}50-3{,}50 \\
L_I &= 24{,}00\ \mathrm{mm}.
\end{aligned}
$$

Les rayons résiduels de découpe sont à contrôler aux endroits indiqués en B et C. Ils doivent rester dans la limite de **0,25 mm** aux raccordements concernés. Vérifier enfin le profil et le retrait de l’insert après goupillage.

**Contrôle des origines axiales.** En prenant la pointe comme origine, on peut relire le profil sans ambiguïté.

| Section | Abscisse en mm | Origine de la valeur |
|---|---:|---|
| Pointes | 0 | Origine choisie |
| Épaulement du corps | 2,50 | Longueur du bout tourné |
| Face avant de l’insert | 6,00 | Épaulement décalé de 3,50 mm |
| Face arrière commune | 30,00 | Somme des longueurs tournées de 2,50 et 27,50 mm |

L’usinage au fil laisse un rayon dans les angles intérieurs. Il faut tenir compte du rayon du fil et du jeu d’étincelage. Si le rayon résiduel empêche la mise en place de l’insert, une reprise locale doit dégager l’angle dans la limite admise par le dessin.

> [!METHODE]
> Pour chaque croquis de gamme, conserver si possible la même orientation de la pièce avant et après l’opération. Un changement de vue est utile pour la découpe au fil, puisque le contour se voit en regardant dans la direction du fil.

## Partie 6 — Choisir un matériau

**Rappel de cours.** La limite élastique caractérise le seuil d’apparition d’une déformation permanente. La limite de fatigue caractérise la tenue sous chargement répété dans les conditions de l’essai. Un diagramme de familles représente des plages de propriétés qui varient d’un matériau à l’autre au sein d’une même famille.

### Q6.1
> [!INDICATION]
> Lire le nom des axes du DT12 avant de placer les deux valeurs du cahier des charges. Repérer les graduations déjà tracées.

> [!INDICATION]
> Hachurer mentalement les deux domaines admissibles. Rechercher une famille qui occupe une portion de leur intersection.

#### Solution

Sur le diagramme du DT12, la limite de fatigue est portée en abscisse et la limite élastique en ordonnée. La zone admissible est à droite de la verticale de 200 MPa et au-dessus de l’horizontale de 500 MPa, frontières incluses.

$$
\begin{aligned}
\sigma_{\mathrm{D}} &\geq 200\ \mathrm{MPa} \\
R_{\mathrm{e}} &\geq 500\ \mathrm{MPa}.
\end{aligned}
$$

**On retient la famille des aciers inoxydables.** Son domaine présente une zone étendue où les deux critères sont satisfaits simultanément. Le diagramme valide la famille dans cette zone, sans préciser de nuance.

Le DT12 permet de comprendre pourquoi les deux conditions doivent être examinées ensemble. Certaines familles d’alliages d’aluminium dépassent la limite élastique minimale dans une partie de leur domaine qui reste à gauche de la verticale de fatigue. De même, l’extension d’un domaine vers la droite ne garantit pas une ordonnée suffisante.

> [!PIEGE]
> Les échelles sont logarithmiques. Utiliser les graduations 200 et 500 déjà inscrites. Prendre séparément les deux maxima d’une même bulle risquerait d’attribuer à un seul matériau des propriétés qui ne sont jamais réunies.

## Partie 7 — Concevoir un poste de cambrage

**Rappel de cours.** Une tôle conserve une déformation plastique et récupère la part élastique de sa déformation quand l’effort cesse. La figure du DT11 désigne par $\alpha$ l’angle final recherché et par $\beta$ la correction. La dernière étape consiste à reporter sur le dessin la grandeur effectivement demandée.

### Q7.1
> [!INDICATION]
> Lire la cote d’épaisseur sur la vue de profil et la valeur du rayon dans la phrase située sous le dessin. Choisir d’abord la ligne du matériau.

> [!INDICATION]
> Examiner dans quelle ligne du tableau se trouve le signe d’égalité à la limite des deux cas. Pour le signe de la correction, revenir au schéma du bas du DT11.

#### Solution

L’épaisseur de la tôle est de 0,20 mm et le rayon intérieur de cambrage est de 0,20 mm. Le rapport $r/e$ vaut donc 1. Dans le tableau du DT11, pour les aciers inoxydables d’épaisseur inférieure à 0,8 mm, le cas $r\leq e$ donne une correction $\beta$ de 3,5°.

Le retour élastique ouvre l’angle. Pour l’angle final nominal de 97°, l’angle sous charge est donc

$$
\begin{aligned}
\alpha_{\mathrm{outil}} &= \alpha-\beta \\
\alpha_{\mathrm{outil}} &= 97^\circ-3{,}5^\circ \\
\alpha_{\mathrm{outil}} &= 93{,}5^\circ.
\end{aligned}
$$

**L’angle à produire est de 93,5°.**

**Contrôle du signe.** À l’angle sous charge, on ajoute l’ouverture due au retour élastique. La somme de 93,5° et 3,5° restitue bien la cote nominale de 97°. La valeur de 4,6° appartient à la ligne où le rayon est strictement supérieur à l’épaisseur.

> [!PIEGE]
> L’épaisseur détermine le groupe de lignes du tableau. C’est la comparaison du rayon à l’épaisseur qui départage les deux valeurs d’un même groupe.

### Q7.2
> [!INDICATION]
> Sur la vue de la matrice, prolonger les deux génératrices jusqu’à leur sommet théorique. Repérer le secteur angulaire qui correspond à la convention du DT11.

#### Solution

Sur le DR8, l’arc de cote relie la face horizontale supérieure de la matrice, vers la droite, à son flanc incliné descendant, du côté de l’angle obtus.

```text
             O────────────────→ face supérieure
            /    ⌒
           /       93,5°
          /
    flanc incliné
```

**La cote de la matrice est 93,5°.** La correction de 3,5° ramène l’angle à 97° après déchargement. La tolérance de ±0,5° est celle de la pièce finie.

Le sommet O s’obtient par intersection des prolongements des deux faces. On centre sur O l’arc de cote, avec une flèche à chacune de ses extrémités. Les limites d’acceptation de la pièce après retour sont 96,5° et 97,5°. Le dessin donne cette tolérance sur l’angle final.

> [!METHODE]
> Utiliser un symbole distinct pour l’angle d’outillage. Le même calcul permet alors de vérifier le sens de la correction et d’éviter de confondre l’angle porté sur la matrice avec l’écart lu dans le tableau.

## Bilan

**Le projet est rentable au deuxième mois.** Ce résultat tient à la différence de coût de production entre les deux procédés. Les 12 s d’injection se répartissent sur huit supports, soit 1,5 s par pièce. La pose des quatre plots, à 10 s par support, constitue le premier poste de coût. La force de fermeture impose la DEMAG 500. Le classement des deux simulations conduit à l’emplacement 2.

Pour refaire ce sujet sans aide, quatre contrôles sont particulièrement utiles.

- **Q1.3 à Q2.4.** Reconstituer le coût d’un lot entier, puis retrouver le coût d’une grappe et celui d’un support. Vérifier le changement de signe de l’économie entre les deux premiers lots.
- **Q3.1 à Q4.2.** Convertir les unités avant de comparer les presses. Lire l’échelle de chaque carte et justifier le sens de préférence de chaque critère.
- **Q5.1 à Q5.4.** Refaire les coupes en distinguant les appuis et les guidages. Retrouver le mouvement relatif entre broche et tube, puis expliquer comment la décomposition de la broche du DT10 rend la découpe traversante possible.
- **Q6.1 à Q7.2.** Croiser les deux exigences sur un même diagramme. Pour l’acier inoxydable retenu, vérifier que la correction de 3,5° relie l’angle de matrice de 93,5° à l’angle final de 97°.
