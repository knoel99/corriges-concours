# BTS CIM — e51 bts cim juin — e51 corrige 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

Une même pièce d’ABS, le **support A du minidrone**, est au centre de l’étude. Elle porte quatre plots de connexion. Aujourd’hui, le moule donne un seul support par cycle et emprisonne les plots dans l’ABS. Le projet consiste à injecter huit supports nus à la fois, à insérer les plots dans les logements moulés puis à les souder à la carte électronique. Le gain de temps sur la presse doit financer à la fois un nouveau moule et une opération manuelle supplémentaire.

La sous-épreuve E51 de conception détaillée et pré-industrialisation dure **4 heures** et a pour coefficient **2**. Les 19 questions se répartissent comme suit selon le barème proposé sur 60 points.

| Questions | Travail demandé | Points |
|---|---|---:|
| Q1.1 à Q1.3 | Implanter les empreintes et chiffrer un support | 13 |
| Q2.1 à Q2.4 | Tracer les coûts et dater le retour sur investissement | 7 |
| Q3.1 à Q3.3 | Vérifier les capacités d’une presse | 6 |
| Q4.1 et Q4.2 | Comparer deux emplacements du seuil | 3 |
| Q5.1 à Q5.4 | Concevoir un logement, une éjection et une gamme d’usinage | 25 |
| Q6.1 à Q7.2 | Exploiter un diagramme de matériaux et une table de cambrage | 6 |

**Organisation possible.** Consacrer 75 min aux deux premières parties, 35 min à la presse et à la rhéologie, 95 min à la partie 5, 20 min aux deux dernières parties et 15 min à la relecture. La coupe Q5.3 et les croquis Q5.4 comptent à eux seuls pour 19 points. Les lectures de tableaux des Q4.1 et Q7.1 restent accessibles même si un calcul économique manque.

Les repères **DT** désignent les pages du dossier technique, **DR** les documents réponses et **DC** les pages de la proposition de corrigé. Deux coûts unitaires apparaissent dans les calculs. On reconstitue le tracé de DC3 puis on contrôle la décision en conservant toutes les décimales de DT4.

## 1 — Estimer le coût de production du support

**Rappel de cours.** Une grappe réunit les pièces moulées pendant un cycle et la matière qui les alimente. La carotte distribue le polymère aux canaux. Chaque canal se termine par un seuil, au contact d’une empreinte. Pour compter les volumes, il faut distinguer ce qui est commun à la grappe de ce qui est répété sur chaque branche.

### Q1.1

> [!INDICATION]
> Relever le nombre d’empreintes dans la colonne « support modifié » de DT4. Chercher la rotation qui ramène une branche de la grappe sur la suivante.

> [!INDICATION]
> Placer un premier rectangle à droite du centre. Repérer le côté où doit arriver le canal, puis faire tourner le rectangle et son canal ensemble.

#### Solution

Le moule doit fournir **huit pièces par cycle**. Les empreintes se répartissent régulièrement autour du centre de la carotte. Pour $n$ branches, l’angle entre deux axes consécutifs est

$$\theta=\frac{360^\circ}{n}$$

$$\boxed{\theta=45^\circ}$$

Le premier axe est horizontal, orienté vers la droite. Le support 1 est représenté par un rectangle de 16 mm selon cet axe et de 24 mm perpendiculairement à celui-ci. Le seuil de 1 mm débouche au milieu du côté de 24 mm le plus proche du centre. La cote de 38 mm de DC1 va du bord de la carotte au bord intérieur du support.

Le croquis représente les huit branches dans le plan de joint. Chaque numéro repère un rectangle solidaire de son rayon lors de la rotation.

```text
                       ┌─────────┐
               ╲       │    3    │       ╱
             ╱   ╲     └────┬────┘     ╱   ╲
           ╱       ╲        │        ╱       ╲
         ╱   4   ╱          │          ╲   2   ╲
       ╱       ╱╲           │           ╱╲       ╲
         ╲   ╱    ╲         │         ╱    ╲   ╱
           ╲        ╲       │       ╱        ╱
                      ╲     │     ╱
 ┌─────┐                ╲   │   ╱                ┌─────┐
 │     │                  ╲ │ ╱                  │     │
 │  5  ├────────────────────●────────────────────┤  1  │
 │     │                  ╱ │ ╲                  │     │
 └─────┘                ╱   │   ╲                └─────┘
                      ╱     │     ╲
           ╱        ╱       │       ╲        ╲
         ╱   ╲    ╱         │         ╲    ╱   ╲
       ╲       ╲╱           │           ╲╱       ╱
         ╲   6   ╲          │          ╱   8   ╱
           ╲       ╱        │        ╲       ╱
             ╲   ╱     ┌────┴────┐     ╲   ╱
               ╱       │    7    │       ╲
                       └─────────┘
```

Les rectangles 1 et 5 ont leur grand côté vertical. Pour 3 et 7, il est horizontal. Les quatre autres tournent de 45° par rapport aux précédents. Tous les trajets de la carotte aux seuils ont la même longueur et la même section. La distribution est ainsi **géométriquement équilibrée**.

> [!METHODE]
> Tracer d’abord une seule branche complète, puis la répéter autour de l’axe du moule. En gardant les huit rectangles parallèles entre eux, on changerait la face alimentée et l’écart entre pièces.

### Q1.2

> [!INDICATION]
> Chercher les deux points les plus proches entre les empreintes 1 et 2. La distance entre les centres ne mesure pas la largeur de matière qui reste dans le moule.

#### Solution

Entre les empreintes voisines, l’écartement se resserre vers la carotte. Les coins intérieurs en regard sont symétriques par rapport à la bissectrice des deux canaux. Leur distance se lit directement sur DC1, **11,50 mm**. La répétition circulaire donne huit fois le même intervalle critique.

En notant $d_{\min}$ la distance mesurée et $d_{\text{exigé}}$ le minimum de 8 mm, la marge est

$$m=d_{\min}-d_{\text{exigé}}$$

$$\boxed{m=3{,}50\ \mathrm{mm}}$$

La marge est positive. **La mise en grappe de huit supports est validée.**

> [!PIEGE]
> Les 38 mm sont portés le long du canal. La distance à vérifier se mesure d’un contour de support au contour voisin, en travers de l’espace qui les sépare.

### Q1.3

> [!INDICATION]
> Ouvrir trois colonnes au brouillon, une pour un cycle, une pour le lot et une pour le support. Affecter chaque donnée au bon niveau avant de diviser.

> [!INDICATION]
> Pour la matière, ajouter la masse de l’alimentation aux masses utiles. Pour le temps, compter une seule préparation de la presse et un seul entretien par lot. Repérer combien de plots sont déjà compris dans les 10 s de montage.

#### Solution

**1. Matière consommée.** La carotte occupe 3 000 mm³. Chacun des huit ensembles canal et seuil occupe 450 mm³. La masse volumique de 1 050 kg/m³ correspond à 1,05 g/cm³. Il faut donc diviser les volumes exprimés en mm³ par 1 000 avant d’appliquer cette dernière valeur.

$$V_{\mathrm{alim}}=V_{\mathrm{carotte}}+nV_{\mathrm{canal+seuil}}$$

$$m_{\mathrm{alim}}=\rho V_{\mathrm{alim}}$$

$$m_{\mathrm{grappe}}=m_{\mathrm{alim}}+n m_{\mathrm{support}}$$

| Grandeur | Calcul | Résultat |
|---|---|---:|
| Alimentation | $(3\,000+8\times450)/1\,000$ | 6,60 cm³ |
| Masse de l’alimentation | $6{,}60\times1{,}05$ | 6,93 g |
| Huit supports | $8\times0{,}8$ | 6,40 g |
| Masse injectée par cycle | $6{,}93+6{,}40$ | 13,33 g |
| Masse imputable à une pièce | $13{,}33/8$ | 1,66625 g |

Chaque support fini pèse 0,8 g. Il faut lui imputer aussi un huitième de l’alimentation. On retrouve ainsi les ordres de grandeur de DR2, soit 6,9 g, 13,3 g et 1,67 g pour les trois masses correspondantes.

**2. Occupation de la presse.** Pour un lot de $Q$ supports produits par groupes de $n$, le nombre de cycles est $Q/n$. La durée de cycle est exprimée en secondes et le temps de préparation en heures.

$$T_{\mathrm{machine}}=\frac{Q}{n}\frac{t_{\mathrm{cycle}}}{3\,600}+T_{\text{préparation}}$$

| Opération | Calcul pour le lot | Résultat |
|---|---|---:|
| Nombre d’injections | $8\,000/8$ | 1 000 |
| Injection | $1\,000\times12$ | 12 000 s |
| Conversion en heures | $12\,000/3\,600$ | 3 h 20 min |
| Montage, réglage et démontage compris | 3 h 20 min + 1 h | 4 h 20 min |
| Machine à 60 €/h | $60\times(4+20/60)$ | 260 € |
| Entretien à 40 €/h | $2\times40$ | 80 € |

**3. Coût par support.** Les frais machine et l’entretien portent sur le lot entier. La pose des quatre plots prend 10 s pour chaque support. Avec $p_t$ le prix de la tonne d’ABS et $m_u$ la masse imputée en grammes, les deux postes individuels se calculent ainsi.

$$c_{\mathrm{ABS}}=\frac{m_u p_t}{10^6}$$

$$c_{\mathrm{pose}}=\frac{t_{\mathrm{pose}}\,p_{\mathrm{horaire}}}{3\,600}$$

| Poste | Calcul | Coût par support en € |
|---|---|---:|
| Matière | $1{,}66625\times2\,000/10^6$ | 0,0033325 |
| Machine | $260/8\,000$ | 0,0325 |
| Pose des quatre plots | $10\times40/3\,600$ | 0,111111… |
| Entretien | $80/8\,000$ | 0,0100 |

$$c=c_{\mathrm{ABS}}+c_{\mathrm{machine}}+c_{\mathrm{pose}}+c_{\mathrm{entretien}}$$

$$\boxed{c\simeq0{,}15694\ \text{euro par support}}$$

**Lecture de DC2.** Le tableau emploie 0,00332 € pour l’ABS et 0,11 € pour la pose. Avec ces deux montants, on retrouve le coût de référence de la comparaison suivante.

$$c_{\mathrm{DC}}=0{,}00332+0{,}0325+0{,}11+0{,}01$$

$$\boxed{c_{\mathrm{DC}}=0{,}15582\ \text{euro par support}}$$

> [!METHODE]
> Vérifier l’ordre de grandeur en remontant au lot. À elle seule, la pose de 8 000 jeux de quatre plots représente 80 000 s, soit plus de 22 h de main-d’œuvre. Il est cohérent qu’elle coûte davantage que les 4 h 20 min de presse.

> [!PIEGE]
> Le tableau de référence indique 1,67 g. Multiplier cette masse arrondie par 0,002 €/g donnerait 0,00334 €. Pour les calculs de contrôle, garder la masse non arrondie et les secondes entières jusqu’au total.

## 2 — Comparer économiquement une modification

**Rappel de cours.** Dans un modèle affine, l’ordonnée à l’origine représente le coût fixe initial et la pente le coût par pièce supplémentaire. Ici, les frais qui reviennent à chaque lot complet sont déjà répartis sur ses 8 000 pièces. L’investissement dans le moule neuf intervient une seule fois.

### Q2.1

> [!INDICATION]
> Se placer à la date d’achat du nouveau moule, avant toute injection. Déterminer ce qui a déjà été dépensé pour chacune des deux solutions, puis ce que coûte un support supplémentaire.

#### Solution

On compare les coûts pour **le même nombre $N$ de supports**. Le coût total est la somme de l’investissement initial $F$ et du coût de fabrication de la quantité considérée.

$$C(N)=F+c_uN$$

La solution actuelle coûte 0,50 € par support, plots surmoulés. Son moule est amorti. Pour la nouvelle solution, le prix d’achat du moule s’élève à 5 000 € et la pose manuelle figure déjà dans le coût calculé en Q1.3. Les équations correspondant à DC3, en euros, sont donc

$$\boxed{C_1(N)=0{,}50N}$$

$$\boxed{C_2(N)=5\,000+0{,}15582N}$$

Le contrôle à partir des données de DT4 conserve le coût $c$ non arrondi de Q1.3.

$$C_2^*(N)=5\,000+cN$$

> [!PIEGE]
> Si l’on répartit les 5 000 € dans un coût par pièce puis qu’on ajoute encore 5 000 € dans l’équation, le moule est compté deux fois.

### Q2.2

> [!INDICATION]
> Pour chaque procédé, placer le point de départ et un point assez éloigné pour que la pente soit précise. Choisir une même grande abscisse pour les deux calculs.

#### Solution

On porte les supports en abscisse à raison de 1 cm pour 1 000 pièces et les coûts en ordonnée à raison de 1 cm pour 1 000 €. Les deux droites partent des hauteurs 0 et 5 cm. À l’abscisse 10 cm, les coûts du tracé de DC3 se calculent par substitution.

$$C_1(10\,000)=0{,}50\times10\,000$$

$$C_2(10\,000)=5\,000+0{,}15582\times10\,000$$

On place donc les deux points à 5 cm et à environ 6,56 cm de hauteur. Voici des coordonnées supplémentaires pour prolonger les droites de part et d’autre de leur intersection.

| Supports | $C_1$ en € | $C_2$ en € | Contrôle $C_2^*$ en € |
|---:|---:|---:|---:|
| 0 | 0 | 5 000,00 | 5 000,00 |
| 8 000 | 4 000 | 6 246,56 | 6 255,55 |
| 10 000 | 5 000 | 6 558,20 | 6 569,44 |
| 16 000 | 8 000 | 7 493,12 | 7 511,10 |
| 20 000 | 10 000 | 8 116,40 | 8 138,87 |

```text
Coût (k€)
10 │                                                      C1   ·╱
   │                                                        ·╱·
 9 │                                                     ·╱·
   │                                                  ·╱·    C2
 8 │                                               ·╱·   ──•────•
   │                                           ─×╱────•──
 7 │                                  ─•────•─╱─
   │                         •────•───    ·╱·
 6 │               •────•────          ·╱·
   │     •────•────                 ·╱·
 5 │•────                        ·╱·
   │                          ·╱·
 4 │                       ·╱·
   │                    ·╱·
 3 │                 ·╱·
   │              ·╱·
 2 │           ·╱·
   │        ·╱·
 1 │     ·╱·
   │  ·╱·
 0 │●──────────────┬──────────────┬──────────────┬──────────────┬
    0              5             10             15             20
                                          Milliers de supports
```

La droite $C_1$ part plus bas et monte plus vite. Le croisement, marqué par une croix, est proche de **14 500 pièces pour 7 260 €**. La variante $C_2^*$ se trouve à moins de 0,2 mm au-dessus de $C_2$ pour 16 000 pièces à l’échelle demandée.

> [!METHODE]
> Le choix doit changer entre les abscisses 8 000 et 16 000. Vérifier cet encadrement dans le tableau avant de lire le graphique. Le repère 6 558 € correspond à 10 000 supports sur la deuxième droite.

### Q2.3

> [!INDICATION]
> Écrire l’égalité des coûts. Isoler l’économie réalisée sur une pièce puis déterminer combien de fois elle doit se répéter pour couvrir l’investissement.

> [!INDICATION]
> Vérifier de quel côté du croisement le nouveau procédé coûte moins cher. Cela fixe le sens de l’arrondi lorsqu’on passe à un nombre entier de pièces.

#### Solution

Désignons par $c_2$ le coût unitaire retenu pour la solution à huit empreintes. Au seuil, les deux procédés ont le même coût total.

$$0{,}50N_0=5\,000+c_2N_0$$

$$(0{,}50-c_2)N_0=5\,000$$

$$N_0=\frac{5\,000}{0{,}50-c_2}$$

Pour les montants de DC3, l’économie est de 0,34418 € par support.

$$N_0\simeq14\,527{,}28$$

L’ordonnée du point d’intersection vaut environ 7 263,64 €. La lecture **14 527 pièces** donne le seuil à l’unité la plus proche. À 14 527 pièces, le nouveau procédé coûte encore environ 0,10 € de plus. À **14 528 pièces**, il est moins cher et la quantité correspond à un nombre entier de grappes.

La production mensuelle $q$ est de 8 000 supports. Le délai, en mois, vaut

$$t_0=\frac{N_0}{q}$$

$$\boxed{t_0\simeq1{,}816\ \text{mois}}$$

On retrouve **1,8 mois** au dixième de mois sur les deux bases de calcul.

| Coût retenu | Intersection en pièces | Premier entier rentable | Première quantité rentable par huit | Délai en mois |
|---|---:|---:|---:|---:|
| DC2 | 14 527,28 | 14 528 | 14 528 | 1,816 |
| Q1.3 sans arrondis | 14 574,86 | 14 575 | 14 576 | 1,822 |

> [!METHODE]
> L’intersection est une valeur continue. Pour obtenir la première quantité réalisable par grappes, diviser cette abscisse par huit, passer au nombre entier de cycles immédiatement supérieur puis multiplier par huit.

### Q2.4

> [!INDICATION]
> Relever dans DT3 le délai admissible. Contrôler le signe de l’économie à la fin de chacun des deux premiers lots.

#### Solution

Le gain net du changement au bout de $N$ pièces est le coût de la solution actuelle diminué de celui de la solution envisagée.

$$G(N)=C_1(N)-C_2(N)$$

Après un lot, il manque encore 2 246,56 € pour couvrir l’investissement avec les valeurs de DC3. À la fin du deuxième lot, la production atteint 16 000 pièces.

$$G(16\,000)=8\,000-7\,493{,}12$$

$$\boxed{G(16\,000)=506{,}88\ \text{euros}}$$

Avec les coûts non arrondis, le gain au même instant reste positif, à **488,90 €**. Le retour se fait pendant le **deuxième mois**, bien avant les six mois imposés. La série prévue de 100 000 pièces dépasse largement le seuil. **La solution par grappe est retenue sur le plan économique.**

## 3 — Choisir le moyen de production

**Rappel de cours.** La pression du polymère tend à séparer les deux moitiés du moule. Pour ce calcul, elle s’applique à la surface que l’on verrait en regardant la grappe selon la direction d’ouverture. Le volume injectable correspond, lui, à toute la matière nécessaire à un cycle.

### Q3.1

> [!INDICATION]
> Surligner les trois lignes « surface projetée » de DT4. Compter combien de fois chacune intervient dans le plan de joint.

> [!INDICATION]
> Exprimer les aires en centimètres carrés pour travailler directement en bars et en décanewtons. Garder la surface non arrondie jusqu’au calcul de la force.

#### Solution

Un ensemble formé d’un support et de son alimentation locale occupe 358 mm² pour la pièce et 150 mm² pour le canal et le seuil. La carotte commune ajoute 450 mm².

$$S=S_{\mathrm{carotte}}+n(S_{\mathrm{canal+seuil}}+S_{\text{pièce}})$$

$$S=\bigl[450+8(150+358)\bigr]\,\mathrm{mm^2}$$

$$S=4\,514\ \mathrm{mm^2}$$

Un centimètre carré représente 100 mm². On obtient donc **45,14 cm²**. Comme un bar vaut $10^5$ Pa et un centimètre carré $10^{-4}$ m², leur produit vaut 10 N, soit 1 daN.

$$F_{\mathrm{ouv}}=p_{\mathrm{ABS}}S$$

$$F_{\mathrm{ouv}}=1\,000\times45{,}14\ \mathrm{daN}$$

L’effort qui tend à ouvrir le moule atteint 45 140 daN. La presse doit exercer un effort de fermeture supérieur.

$$\boxed{F_{\mathrm{verrouillage}}>451{,}4\ \mathrm{kN}}$$

La valeur de 45 000 daN de DC4 correspond à une surface simplifiée à 45 cm². Cette différence reste faible devant les écarts de capacité entre les presses.

> [!PIEGE]
> La surface du rectangle utilisé pour implanter les supports en Q1.1 inclut des vides. Employer la surface projetée donnée pour une pièce réelle.

### Q3.2

> [!INDICATION]
> Reprendre le décompte de la Q3.1 en utilisant les lignes de volumes. Vérifier dans quelle colonne de DT4 figure le support sans plots surmoulés.

#### Solution

Le volume de la carotte et des huit canaux avec leurs seuils est déjà connu par Q1.3. On lui ajoute le volume des huit pièces. La valeur à retenir pour la géométrie modifiée est de 773 mm³ par pièce.

$$V_g=V_{\mathrm{carotte}}+n(V_{\mathrm{canal+seuil}}+V_{\text{pièce}})$$

$$V_g=\bigl[3\,000+8(450+773)\bigr]\,\mathrm{mm^3}$$

$$V_g=12\,784\ \mathrm{mm^3}$$

Un centimètre cube contient mille millimètres cubes. La grappe occupe donc 12,784 cm³.

$$\boxed{V_g\simeq12{,}8\ \mathrm{cm^3}}$$

Pour compléter le tableau, on convertit les capacités de verrouillage de DT4 en décanewtons en multipliant les valeurs en kilonewtons par 100. Les besoins du moule restent les mêmes dans chaque colonne.

| Grandeur | DEMAG 500 | ARBURG 170S | BABYPLAST 6/12 |
|---|---:|---:|---:|
| Verrouillage disponible (daN) | 150 000 | 15 000 | 6 200 |
| Effort d’ouverture (daN) | 45 140 | 45 140 | 45 140 |
| Volume maximal selon DT4 (cm³) | 231 | 15 | 15 |
| Volume de la grappe (cm³) | 12,8 | 12,8 | 12,8 |
| Pression maximale (bar) | 1 855 | 2 000 | 1 100 |
| Pression demandée (bar) | 1 000 | 1 000 | 1 000 |

DC4 indique 34 cm³ pour l’ARBURG 170S. Le tableau ci-dessus utilise les 15 cm³ du tableau constructeur reproduit en DT4. Les deux valeurs dépassent les 12,8 cm³ de la grappe.

> [!METHODE]
> On peut contrôler le volume par addition. Les huit pièces occupent 6 184 mm³ et leur alimentation 6 600 mm³. Ces deux contributions sont voisines. Un résultat proche de 6 cm³ pour toute la grappe signale probablement un oubli.

### Q3.3

> [!INDICATION]
> Vérifier les conditions une à une. Éliminer une presse dès qu’une capacité est insuffisante, même si les autres laissent une marge élevée.

#### Solution

Le plus petit volume maximal annoncé vaut 15 cm³ et la plus petite pression maximale 1 100 bar. Les trois presses couvrent donc le volume et la pression de 1 000 bar requis par l’ABS.

- **BABYPLAST 6/12** et **ARBURG 170S** disposent respectivement de 62 et 150 kN. Les deux valeurs sont inférieures à 451,4 kN.
- **DEMAG 500** fournit 1 500 kN. Elle couvre aussi le volume avec 231 cm³ et la pression avec 1 855 bar.

**La DEMAG 500 est la seule presse compatible avec les trois conditions.**

> [!PIEGE]
> La pression d’injection maximale est une capacité de la presse. Dans le calcul de Q3.1, on utilise la pression demandée par le procédé. Employer les trois pressions maximales donnerait à tort trois efforts différents pour une même grappe.

## 4 — Exploiter et comparer les données rhéologiques du support

**Rappel de cours.** La perte de charge traduit la chute de pression au cours de l’écoulement. La gaine libre désigne l’épaisseur restant disponible pour l’écoulement entre les couches de polymère déjà figées. Pour le temps avant éjection, c’est la zone la plus lente à refroidir qui impose l’attente.

### Q4.1

> [!INDICATION]
> Associer chaque carte à son unité, bar, seconde ou millimètre. Lire la légende propre à chaque image avant de comparer deux plages de même couleur.

> [!INDICATION]
> Repérer la zone la plus défavorable pour la pression et la durée. Pour la gaine libre, examiner quelle épaisseur de matière peut encore s’écouler.

#### Solution

La position 1 place le seuil en bout du support. La position 2 le place latéralement, vers le milieu du grand côté. Les cartes DT5, DT6 et DT7 donnent les valeurs maximales suivantes.

| Grandeur lue | Position 1 | Position 2 | Lecture pour ce comparatif |
|---|---:|---:|---|
| Pertes de charge, DT5 | 316,4 bar | 261,1 bar | Le maximum le plus faible est en 2 |
| Temps avant éjection, DT7 | 9,342 s | 5,358 s | La dernière zone est prête plus tôt en 2 |
| Gaine libre, DT6 | 1,917 mm | 1,405 mm | Le maximum est plus élevé en 1 |

Le tableau de DC5 attribue le critère de gaine libre à la position 1. Cette lecture est cohérente avec la valeur maximale plus élevée en 1. Elle ne signifie pas que la gaine y est plus épaisse en tout point. On inscrit un point par critère gagné et zéro pour l’autre position.

| Position du seuil | Pertes de charge | Temps avant éjection | Gaine libre | Total |
|---|---:|---:|---:|---:|
| 1, en bout de pièce | 0 | 0 | 1 | **1** |
| 2, au milieu du grand côté | 1 | 1 | 0 | **2** |

> [!METHODE]
> Additionner les deux totaux. Trois critères sans égalité doivent distribuer exactement trois points. Il faut encore vérifier que le point de chaque colonne est allé à la bonne position.

### Q4.2

> [!INDICATION]
> Vérifier si le tableau donne des poids différents aux critères. Nommer le compromis obtenu, en précisant aussi la grandeur pour laquelle la solution retenue est moins favorable.

#### Solution

**Le seuil 2 l’emporte par deux points contre un.** Par rapport au seuil en bout, la perte de charge maximale diminue de 55,3 bar. Le temps maximal avant éjection passe de 9,342 à 5,358 s, soit un gain de 3,984 s. Le seuil 1 garde l’avantage attribué à la gaine libre.

> [!PIEGE]
> Le temps avant éjection est une donnée locale de simulation. Les 12 s du calcul économique représentent le cycle complet d’injection. Les remplacer par 5,358 s modifierait sans justification le coût machine.

## 5 — Définir une solution microtechnique

La première coupe montre un plot en place. Pour passer à celle du moule, retirer mentalement le plot et remplir le logement par l’acier qui lui donne sa forme.

**Rappel de cours.** Un épaulement sert de butée axiale, une portée cylindrique assure le centrage et un jeu évite les interférences lors de l’insertion. Dans une coupe diamétrale centrée, le jeu radial apparaît de part et d’autre de l’axe.

### Q5.1

> [!INDICATION]
> Sur DT3, suivre le profil du plot depuis sa partie fendue jusqu’à la queue à souder. Repérer la face qui peut arrêter le plot pendant son insertion et le cylindre qui le centre.

> [!INDICATION]
> Pour chaque espace libre, indiquer s’il est mesuré parallèlement ou perpendiculairement à l’axe. Vérifier ensuite sur quelle surface la carte doit venir en appui.

#### Solution

Le plot est mis en place après démoulage. Il faut donc pouvoir l’introduire par la face de contact, queue en premier. Sur chacun des quatre axes, on réalise un **trou étagé débouchant obtenu au moulage**. La collerette entre dans le grand diamètre et sa face inférieure rencontre un épaulement. La portée plus petite assure le centrage.

Sur cette coupe de principe, le noir représente l’ABS. La queue de Ø 0,60 mm dépasse du support pour traverser la carte.

```text
             Côté contact
            │ │     │ │          partie fendue
███████ A┌──┘ └─────┘ └──┐A ███████  lamage Ø 3,50
███████  └──┬─────────┬──┘  ███████  collerette Ø 2,90
███████████j│         │j███████████  portée Ø 2,40
███████████ └───┐ ┌───┘ ███████████
███████████  J  │ │  J  ███████████  retrait axial
────────────────│ │────────────────  appui de la carte
                │ │                  queue à souder
```

**Jeu de la collerette.** La collerette mesure 2,90 mm de diamètre et 0,25 mm d’épaisseur. Le jeu $A$ choisi vaut 0,30 mm de chaque côté. En partant d’un bord du lamage, on rencontre un premier jeu, la collerette puis un second jeu.

$$D_{\mathrm{lamage}}=D_{\mathrm{collerette}}+2A$$

$$D_{\mathrm{lamage}}=(2{,}90+2\times0{,}30)\,\mathrm{mm}$$

$$\boxed{D_{\mathrm{lamage}}=3{,}50\ \mathrm{mm}}$$

Le jeu sur le diamètre est de **0,60 mm**. Ce choix conduit à un diamètre du catalogue de broches.

**Jeu de centrage.** La portée située sous la collerette mesure 2,40 mm de diamètre. La coupe DC6 indique un jeu de 0,10 mm au plus sur le côté représenté. Avec $j$ pour jeu radial et $d$ pour petit diamètre du trou, on a

$$j=\frac{d-D_{\text{portée}}}{2}$$

$$d_{\max}=(2{,}40+2\times0{,}10)\,\mathrm{mm}$$

Le diamètre de passage doit donc laisser le plot entrer librement, **sans dépasser 2,60 mm** dans cette lecture de la coupe. On vérifie aussi que la collerette de 2,90 mm conserve un appui sur l’épaulement.

**Jeu axial.** La portée sous la collerette est haute de 0,75 mm. Soit $h$ la distance mesurée en millimètres entre le fond du lamage et le plan d’appui de la carte. Le retrait de la face arrière du plot est

$$J=h-0{,}75$$

Il faut **$J>0$** pour que la carte s’appuie sur le support et que seule la queue traverse la carte. La coupe n’impose pas de valeur chiffrée de $J$.

> [!METHODE]
> Sur la coupe, placer $A$ entre la collerette et la paroi du grand logement, $j$ au droit de la portée de centrage et $J$ entre deux plans perpendiculaires à l’axe. Chacun des trois jeux répond à une fonction distincte.

### Q5.2

> [!INDICATION]
> Ouvrir les deux tableaux du catalogue à la ligne du diamètre déterminé en Q5.1. Repérer sur les dessins des séries 628 et 626 ce que désigne la lettre D.

> [!INDICATION]
> Identifier la plaque qui reçoit la tête de chaque élément dans la coupe du moule. Les deux têtes ne partent pas de la même hauteur.

#### Solution

Un éjecteur plein de la série 628 sert de broche. Son diamètre extérieur nominal est celui du lamage. L’éjecteur tubulaire 626 doit coulisser autour de lui. Le diamètre de commande du tube est donc son **diamètre intérieur**.

On choisit dans les cases disponibles des catalogues DT8 et DT9 les longueurs de la solution représentée sur DC6 et DC7. Les cotes du tableau sont en millimètres.

| Rôle | Diamètre de commande | Longueur | Tête, diamètre × épaisseur | Référence |
|---|---:|---:|---:|---|
| Broche pleine | 3,5 | 160 | 7 × 3 | **628-3.5-160** |
| Éjecteur tubulaire | 3,5 | 100 | 12 × 5 | **626-3.5-100** |

Le tube possède un diamètre extérieur de **6 mm**. Son alésage de guidage de Ø 3,5 H5 s’associe à la tige de Ø 3,5 g6. Les dimensions des têtes servent à dessiner les lamages de retenue de Q5.3.

> [!PIEGE]
> Pour la série 626, le diamètre extérieur se lit dans la colonne $D_1$. Choisir la ligne de commande 6 mm reviendrait à commander un tube dont l’alésage serait trop grand pour la broche.

### Q5.3

> [!INDICATION]
> Partir du logement de Q5.1. Dans la coupe du moule fermé, remplacer ce logement par le profil de la broche. Repérer autour du trou la couronne de plastique sur laquelle on peut pousser.

> [!INDICATION]
> Remonter depuis la pièce jusqu’aux deux têtes. L’une est liée à la carcasse du demi-moule mobile, l’autre doit suivre la course d’éjection. Prévoir le passage libre de la première tige à travers les plaques qui se déplacent.

#### Solution

**Rappel de cours.** La batterie d’éjection est l’ensemble des plaques qui déplacent les éjecteurs après l’ouverture du moule. Dans le repère du demi-moule mobile, la tige centrale est immobile pendant cette course. Le tube se déplace axialement par rapport à elle.

Sur DR6, on place le dispositif sur un axe de plot, décalé par rapport à la carotte centrale. Le croquis reprend l’orientation de la coupe B-B de DC7. Les hachures obliques représentent le tube 626, la bande centrale blanche la broche 628 et les signes + le support injecté.

```text
         Arrière du demi-moule mobile
████████████┌─────────┐████████████   semelle
████████████└──┐   ┌──┘████████████   tête 628
██████████████ │   │ ██████████████
               │   │                  tige 628
══════════════ │   │ ══════════════   contre-plaque
███████┌──────┐│   │┌──────┐███████   tête 626
███████└──┐///││   ││///┌──┘███████   porte-éjecteurs
          │///││   ││///│             ↓ course de la batterie
█████████ │///││   ││///│ █████████   plaque d’appui
█████████ │///││   ││///│ █████████   empreinte mobile
██████████│///││   ││///│██████████   portée de guidage
──────────┴───┴┤   ├┴───┴──────────   face annulaire du tube
+++++++++++++++└┐ ┌┘+++++++++++++++   ABS, logement étagé
++++++++++++++++│ │++++++++++++++++   passage débouchant
════════════════╧═╧════════════════   empreinte opposée
```

**Détail C, retenue des deux têtes.**

1. Dans la semelle arrière du demi-moule mobile, ménager un lamage pour la tête de la broche de Ø 7 mm et d’épaisseur 3 mm. La broche traverse les plaques d’éjection sans y être entraînée.
2. Loger la tête du tube de Ø 12 mm et d’épaisseur 5 mm dans la plaque porte-éjecteurs. La contre-plaque la retient. Son alésage central laisse passer la broche.
3. Prolonger le corps du tube à travers la plaque d’appui jusqu’à l’empreinte. Prévoir les dégagements hors des portées de guidage pour que la batterie puisse avancer et revenir.

**Détail D, extrémité moulante.** En allant de l’extérieur vers l’axe, on rencontre l’empreinte, le diamètre extérieur de 6 mm du tube, son alésage rodé de 3,5 mm puis la broche. Les éléments sont coaxiaux. Le catalogue donne une portée intérieure de guidage de 45 mm à l’avant du tube et un dégagement à Ø 4 mm à l’arrière.

La face annulaire du tube affleure l’empreinte au repos. Le dépassement de la broche de Ø 3,50 mm produit le lamage. Son nez, réduit au petit diamètre $d$ défini en Q5.1, porte contre l’empreinte opposée. Ce contact évite qu’une peau d’ABS ferme le fond du trou.

**Vérification du mouvement.**

| Phase | Broche 628 | Tube 626 | Conséquence pour la pièce |
|---|---|---|---|
| Injection | En position de moulage | Face affleurante | Le trou étagé prend forme |
| Moule ouvert, éjection | Reste liée à la semelle | Avance avec la batterie | La face annulaire pousse l’ABS et dégage la pièce de la broche |
| Retour | Même position dans la semelle | Revient en butée de repos | La surface de l’empreinte est rétablie |

**Le tube éjecte la pièce tandis que la broche forme le trou.** Ce mouvement relatif est la vérification essentielle de la coupe.

> [!METHODE]
> Au brouillon, tracer une seconde position du tube après ouverture. Sa tête et sa face annulaire doivent se déplacer de la même quantité. L’extrémité de la broche doit garder sa position par rapport à l’empreinte mobile.

> [!PIEGE]
> Si les deux têtes sont prises dans la batterie, les deux extrémités avancent ensemble et le tube ne dégage plus la pièce de la broche. Les plots métalliques, posés après injection, sont absents de cette coupe.

### Q5.4

> [!INDICATION]
> Examiner la broche de DT10 en vue de bout puis de profil. Comparer la forme de l’extrémité avec celle du corps. Où le fil pourrait-il traverser de part en part, et où doit-il rester de la matière ?

> [!INDICATION]
> Chercher à faire coïncider le fond de la rainure avec une face rapportée. Une fois les formes séparées, classer les surfaces de révolution et les profils de section constante.

#### Solution

**Rappel de cours.** En électroérosion à fil, le fil traverse la pièce. En suivant un profil ouvert de part en part, il enlève de la matière sur toute la hauteur traversée. On ne peut donc pas, par cette seule découpe axiale, obtenir directement une rainure qui s’arrête à une profondeur donnée tout en conservant la matière située derrière son fond.

DT10 concerne une **broche de forme de l’empreinte mobile**, distincte de la tige d’éjection de Q5.3. On retient la solution en deux parties de DC8. On ouvre le corps cylindrique 1 sur toute sa longueur puis on remplit une partie de l’ouverture par un insert prismatique 2. Sa face avant devient le fond de la rainure. Une goupille transversale maintient les deux pièces assemblées.

**Repérage des longueurs.** Le corps mesure 27,50 mm à partir de l’épaulement et le petit bout dépasse de 2,50 mm. La longueur totale est donc de 30,00 mm. Le fond est à 3,50 mm en retrait de l’épaulement, soit 6,00 mm depuis le bout. Si l’insert affleure la face arrière, sa longueur vaut

$$H=L_{\mathrm{corps}}-\ell_{\mathrm{retrait}}$$

$$H=(27{,}50-3{,}50)\,\mathrm{mm}$$

$$\boxed{H=24{,}00\ \mathrm{mm}}$$

**Croquis de fabrication.** La vue de profil place la partie active à gauche. Les vues de bout font apparaître le contour découpé. Le symbole « o » représente le trou transversal et le trait vertical la goupille. Les croquis sont hors échelle.

```text
Opération et machine       Avant                Après

1  Tour                  ┌─────────────┐        ┌───────────┐
   Profil                │  barre      │   →  ┌─┘     1     │
                         └─────────────┘      └─┐           │
                                                └───────────┘

2  Érosion à fil           ╭─────╮               ╭─────╮
   Bout du corps          (   1   )        →    ( ╭────╯
                           ╰─────╯              ( ╰────╮
                                                 ╰─────╯

3  Fraiseuse             ┌─────────────┐      ┌─────────┐
   Longueur              │  brut de 2  │   →  │    2    │
                         └─────────────┘      └─────────┘
                                               ← 24 mm →

4  Érosion à fil         ┌─────────┐           ╭───────╮
   Bout de l’insert      │    2    │       →  (    2    )
                         └─────────┘           ╰───────╯

5  Établi                 1 et 2 séparés        ┌───────────┐
   Mise en position                           ──┘  1        │
   Profil                                  →       ┌────────┤
                                                   │    2   │
                                              ──┐  └────────┤
                                                └───────────┘
6  Perceuse-aléseuse     [ 1 et 2 bridés ] →  [ 1 et 2  o ]
7  Presse d’assemblage   [ 1 et 2  o ]     →  [ 1 et 2  │ ]
```

**Gamme proposée.**

1. **Tour.** À partir d’une barre cylindrique, dresser les faces et tourner les deux diamètres sur un même axe. Obtenir Ø 5,21 mm sur 27,50 mm et Ø 4,25 mm sur 2,50 mm. Réaliser ces surfaces avant l’ouverture permet de travailler sur un cylindre continu.
2. **Machine d’électroérosion à fil.** Disposer l’axe du corps parallèlement au fil. Entrer par le côté et suivre le contour de l’ouverture. Le corps prend une section en C. À l’extrémité réduite, il reste les deux saillies visibles sur DT10.
3. **Fraiseuse.** Dresser les deux faces parallèles du brut de l’insert à la distance $H$. Ces faces fixent la position du fond de rainure au montage.
4. **Machine d’électroérosion à fil.** Découper sur la hauteur finie le profil complémentaire de l’ouverture. Respecter la forme arrondie de rayon 1,30 mm du détail C. Contrôler les raccordements des détails B et C.
5. **Établi d’ajustage.** Engager l’insert, faire affleurer les faces arrière puis vérifier le retrait de 3,50 mm par rapport à l’épaulement. Contrôler le raccord extérieur entre les pièces. Si le rayon du fil a laissé en zone A un excédent hors profil, effectuer une reprise locale avant l’assemblage définitif.
6. **Perceuse-aléseuse.** Les deux pièces étant maintenues en position, percer puis aléser transversalement le logement de goupille dans leur partie commune, vers l’arrière.
7. **Presse d’assemblage.** Mettre la goupille en place et contrôler à nouveau la forme assemblée, la profondeur de la rainure et les raccordements.

Les détails B et C admettent des rayons de 0,25 mm. La présence d’un petit rayon résiduel n’impose donc une reprise que s’il sort du profil admis. **La gamme utilise le tournage, le fraisage et la découpe au fil sans nécessiter d’électroérosion par enfonçage.**

> [!METHODE]
> Pour vérifier les longueurs, partir du bout des deux saillies et rejoindre la face arrière par deux chemins. On trouve 2,50 mm suivis de 27,50 mm sur le corps, ou bien 6,00 mm de vide suivis de 24,00 mm d’insert.

> [!PIEGE]
> Le rayon de 1,30 mm définit une surface du profil. Les rayons de 0,25 mm sont des raccordements admissibles. Leur rôle sur le dessin est différent.

## 6 — Choisir un matériau

**Rappel de cours.** La limite élastique caractérise le passage à une déformation permanente. La limite de fatigue porte sur la tenue sous des sollicitations répétées. Un matériau acceptable doit franchir les deux seuils pour une même nuance dans un même état.

### Q6.1

> [!INDICATION]
> Lire les noms des axes de DT12. Tracer séparément la frontière correspondant à chaque exigence, puis ne conserver que la partie commune aux deux zones admissibles.

#### Solution

L’axe horizontal porte la **limite de fatigue**. À partir du minimum demandé de 200 MPa, on conserve les points à droite de la verticale correspondante, frontière comprise.

$$\sigma_{\mathrm{fatigue}}\geq200\ \mathrm{MPa}$$

L’axe vertical porte la **limite élastique**. À partir de 500 MPa, on conserve les points sur l’horizontale de cette valeur ou au-dessus.

$$R_e\geq500\ \mathrm{MPa}$$

Le domaine des **aciers inoxydables** recouvre une partie étendue de l’angle supérieur droit ainsi défini. On retient dans cette famille une nuance et un état pour lesquels les deux conditions sont satisfaites simultanément.

> [!PIEGE]
> Une zone colorée représente une famille de matériaux. Une partie du domaine des inoxydables descend sous 500 MPa. Le nom de la famille ne garantit donc pas, à lui seul, les deux performances.

## 7 — Concevoir un poste de cambrage

**Rappel de cours.** Au déchargement, la part élastique de la déformation disparaît et l’angle intérieur du pli s’ouvre. Pour appliquer la table de DT11, on repère le matériau, l’épaisseur de la tôle et la position du rayon intérieur par rapport à cette épaisseur.

### Q7.1

> [!INDICATION]
> Comparer le rayon à l’épaisseur avant de choisir la ligne du tableau. Repérer de quel côté de la frontière est rangé le cas d’égalité.

> [!INDICATION]
> Imaginer l’ouverture du pli quand l’outil se retire. L’angle sous charge doit-il être plus grand ou plus petit que l’angle recherché ?

#### Solution

La tôle d’acier inoxydable a une épaisseur $e$ de 0,20 mm, inférieure à 0,8 mm. Le rayon intérieur $r$ vaut également 0,20 mm. Leur rapport permet de sélectionner la ligne du tableau.

$$\frac{r}{e}=1$$

On se place donc dans la ligne $r\leq e$ de la rubrique des aciers inoxydables. La correction de retour élastique y vaut **3,5°**. On note $\alpha$ l’ouverture finale souhaitée, $\beta$ la correction et $\alpha_{\mathrm{outil}}$ l’angle sous charge.

$$\alpha=\alpha_{\mathrm{outil}}+\beta$$

$$\alpha_{\mathrm{outil}}=\alpha-\beta$$

$$\alpha_{\mathrm{outil}}=97^\circ-3{,}5^\circ$$

$$\boxed{\alpha_{\mathrm{outil}}=93{,}5^\circ}$$

> [!METHODE]
> Vérifier le signe en simulant le déchargement sur le papier. Un pli de 93,5° qui s’ouvre de 3,5° redonne bien 97°. La correction de 4,6° de la ligne suivante concerne un rayon strictement supérieur à l’épaisseur.

### Q7.2

> [!INDICATION]
> Sur DR8, prolonger les deux faces de la matrice de part et d’autre de l’arrondi. Repérer le sommet théorique et choisir le secteur angulaire correspondant à l’ouverture calculée.

#### Solution

On utilise le plat supérieur dirigé vers la droite et le flanc qui descend vers la gauche. Leur intersection théorique est le centre de l’arc de cote. Les deux flèches de l’arc se terminent sur les directions de ces faces. On porte **93,5°** dans le secteur légèrement obtus.

```text
                sommet théorique
                        ●──────────┬──────── plat supérieur
                        │          ↑
                        │  93,5°   │
                        │         ╱
                       ╱        ╱
                       │←──────╯
                       │
                 flanc de la matrice
```

La matrice impose cette ouverture sous charge. Après le retour élastique de 3,5°, la lame libérée atteint 97°.

> [!PIEGE]
> DT11 emploie la lettre $\beta$ pour la correction. Pour éviter l’ambiguïté avec la légende du dessin de DC9, inscrire directement la valeur angulaire sur la matrice.

## Bilan

Trois vérifications permettent de reprendre l’étude sans refaire tous les calculs.

- **Compter à la bonne échelle.** Une carotte par cycle, huit branches par grappe, 1 000 cycles par lot, une pose des quatre plots par pièce. C’est la même décomposition qui conduit à la masse imputable de 1,67 g et au volume injecté de 12,8 cm³ par grappe.
- **Relier le chiffre à la décision.** Le gain devient positif avant la fin du deuxième mois dans les deux calculs de coût. Le verrouillage de 451,4 kN départage les presses en faveur de la DEMAG 500. Les pertes de charge et le temps d’éjection départagent les seuils en faveur de la position 2.
- **Relire les dessins en mouvement.** Suivre le plot jusqu’à sa butée, puis le tube pendant l’éjection. Sur la broche de forme, retrouver le fond de la rainure en suivant la face de l’insert. Sur la matrice, vérifier qu’une ouverture de 3,5° après déchargement conduit de 93,5° à 97°.

Pour s’entraîner sur un autre moule, les points à revoir en priorité sont les conversions de surfaces et de volumes, le calcul d’un seuil de rentabilité, la lecture d’un ajustement et la distinction entre une forme traversante et une forme arrêtée.
