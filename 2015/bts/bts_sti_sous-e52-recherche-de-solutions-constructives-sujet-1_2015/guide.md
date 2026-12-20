# BTS STI — sous e52 recherche de solutions constructives sujet 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/566098147b9997d43bf02ab04399e0479e390d58#diff-c0da011a5b12bb11a1f34cc57adeebf21dd4f2ccbf915607456a87ce46b631a0) |

## Présentation du sujet

La commune veut construire des logements sociaux à ossature bois en Seine-et-Marne. Dans cette sous-épreuve E52 du BTS Aménagement finition, le travail consiste à justifier des choix à partir du dossier technique. La partie 1 vise tout le bâtiment. Dès la Q5, l’étude se concentre sur le logement accessible du rez-de-chaussée, **LOGT 1**.

Les durées conseillées représentent **4 h**, dont 10 min de lecture. Un premier repérage des plans et des documents réponse évite de chercher les mêmes cotes à plusieurs reprises.

| Travail | Temps conseillé | À repérer dès la lecture |
|---|---:|---|
| Q1 à Q4, permis de construire | 30 min | Les zones closes de chaque niveau et les modulations du DT1 |
| Q5 à Q8, entraxe des montants | 30 min | Les couches du mur et la frontière extérieure du calcul |
| Q9 à Q11, vapeur d’eau | 60 min | L’ordre des couches sur DR1, les deux faces des films et la table DT2.4 |
| Q12, plafond | 60 min | Les lignes qui changent entre les trois tableaux du DR3 |
| Q13 et Q14, accessibilité | 50 min | Le sens du lit sur le détail DT4.3 et le passage côté couloir sur DT6 |

La difficulté principale est en Q9. Il faut faire deux calculs dans le même mur, l’un avec des résistances thermiques et l’autre avec des épaisseurs d’air équivalentes. Les Q5, Q12 et Q13 peuvent être traitées indépendamment. En Q7, les coefficients numériques devant le terme de pont thermique suffisent déjà à comparer les entraxes.

## Partie 1 — Aide à la rédaction du permis de construire

**Rappel de cours.** La surface de référence est calculée niveau par niveau selon la règle donnée au DT1.1. Le besoin bioclimatique $B_{\mathrm{bio}}$ caractérise les besoins liés à la conception du bâti. La consommation $C_{\mathrm{ep}}$ tient aussi compte des systèmes énergétiques. Ces deux grandeurs ont chacune leur plafond.

### Q1
> [!INDICATION]
> Sur les deux plans du DT6, entourer les surfaces closes et chauffées en suivant le nu extérieur des murs. Repérer à quel niveau l’escalier du duplex crée un vide.

> [!INDICATION]
> Comparer la longueur des deux façades avant de choisir une formule d’aire. À l’étage, décomposer le plan en deux ailes permet de traiter la terrasse une seule fois.

#### Solution

**1. Délimiter les surfaces.** Le DT1.1 compte l’épaisseur des murs et des cloisons. Les valeurs inscrites au milieu des logements correspondent à des surfaces intérieures. Leur somme laisserait de côté une partie des planchers à compter.

Le DT6 donne une profondeur $D$ de 7,06 m. Les façades parallèles mesurent 16,23 m côté entrées et 16,13 m à l’arrière. Le léger biais du pignon gauche explique les 10 cm d’écart. L’aire d’un trapèze est le produit de la distance entre ses bases par leur longueur moyenne.

$$L_m=\frac{L_{\mathrm{avant}}+L_{\text{arrière}}}{2}$$

$$L_m=\frac{16{,}23+16{,}13}{2}$$

$$L_m=16{,}18\ \mathrm{m}$$

**2. Rez-de-chaussée.** Le plan indique une entrée distincte pour le LOGT 2. L’escalier central dessert la terrasse ouverte à l’étage. Je suppose ce volume non chauffé et j’enlève la surface libre de la cage, carrée de côté 2,20 m. Les murs entourant les logements restent comptés.

$$S_0=D L_m-S_{\mathrm{cage}}$$

$$S_0=16{,}18\times7{,}06-2{,}20^2$$

$$\boxed{S_0=109{,}3908\ \mathrm{m^2}}$$

**3. Étage.** L’aile gauche mesure 7,04 m d’un côté et 6,94 m de l’autre. L’aile droite mesure 4,65 m. La somme des largeurs moyennes vaut donc 11,64 m. On la retrouve en retranchant la bande de terrasse de 4,54 m de la longueur moyenne de 16,18 m.

Le vide de l’escalier central se trouve déjà dans la bande écartée. Dans l’aile droite, l’escalier intérieur du duplex traverse le plancher haut du rez-de-chaussée. Sa trémie de 0,80 m sur 3,50 m retire 2,80 m² à l’étage.

$$S_1=D\left(\frac{7{,}04+6{,}94}{2}+4{,}65\right)-S_{\text{trémie}}$$

$$S_1=7{,}06\times11{,}64-2{,}80$$

$$\boxed{S_1=79{,}3784\ \mathrm{m^2}}$$

**4. Total.**

$$\mathrm{SHON}_{\mathrm{RT}}=S_0+S_1$$

$$\boxed{\mathrm{SHON}_{\mathrm{RT}}\simeq188{,}77\ \mathrm{m^2}}$$

Si l’escalier du LOGT 2 est dans le volume chauffé au rez-de-chaussée, les 4,84 m² correspondants s’ajoutent au total, qui passe à **193,61 m²**. Le plan ne tranche pas ce point.

> [!METHODE]
> Faire un signe sur le plan à chaque déduction. Une terrasse exclue par le choix du contour et une trémie exclue à l’étage ne doivent plus être retranchées du total.

### Q2
> [!INDICATION]
> Repérer le numéro du département sur la carte. Chercher ensuite dans le DT1.2 la colonne correspondant à la catégorie et à l’usage imposés par le sujet.

> [!INDICATION]
> Lire la phrase qui précède le tableau de surface. Quelle surface faut-il comparer aux bornes des tranches ?

#### Solution

Le DT1.2 attribue la catégorie **CE1** au projet. La consigne d’assimilation à une maison individuelle détermine la colonne du tableau. Le calcul demande encore de choisir le nombre de logements pour former la moyenne. Je prends les **deux logements annoncés** dans le dossier de travail.

$$S_m=\frac{\mathrm{SHON}_{\mathrm{RT}}}{N_{\mathrm{logements}}}$$

$$S_m=\frac{188{,}7692}{2}$$

$$S_m=94{,}3846\ \mathrm{m^2}$$

| Terme du DT1.2 | Lecture | Valeur |
|---|---|---:|
| Besoin maximal moyen | Habitation CE1, tableau c | 60 points |
| Modulation géographique | Département 77, zone H1a, tableau d | 1,2 |
| Modulation d’altitude | 45 m, tranche inférieure à 400 m, tableau e | 0 |
| Modulation de surface | Maison CE1, tranche de 70 à 120 m², tableau f | $0{,}6-S_m/200$ |

Dans la dernière ligne, on introduit la valeur de $S_m$ en m².

$$M_{b,\mathrm{surf}}=0{,}6-\frac{94{,}3846}{200}$$

$$M_{b,\mathrm{surf}}=0{,}128077$$

Les trois modulations s’additionnent avant la multiplication par la base.

$$B_{\mathrm{bio,max}}=B_{\mathrm{bio,max,moyen}}\left(M_{b,\text{géo}}+M_{b,\mathrm{alt}}+M_{b,\mathrm{surf}}\right)$$

$$B_{\mathrm{bio,max}}=60(1{,}2+0+0{,}128077)$$

$$\boxed{B_{\mathrm{bio,max}}\simeq79{,}68\ \text{points}}$$

**Contrôle des hypothèses.** Si la cage est chauffée, la moyenne sur deux logements monte à 96,80 m² et le plafond vaut environ 78,96 points. La surface reste dans la même tranche. Le cartouche du DT6 et les repères LOGT 1, 2 et 3 décrivent, eux, trois logements. En conservant la catégorie imposée, avec les 188,77 m² et trois logements, la moyenne serait de 62,92 m². Le tableau donnerait alors 0,25 de modulation et **87 points**.

> [!PIEGE]
> Appliquer le tableau à la totalité des 188,77 m² comme s’il n’y avait qu’un seul logement ferait utiliser la tranche de 140 à 200 m². Avec la modulation $0{,}467-188{,}7692/300$, le plafond tomberait à 62,27 points. La mention « maison individuelle » fixe ici le type de construction. Le DT1.2 f demande de raisonner sur la moyenne des logements.

### Q3
> [!INDICATION]
> Rechercher la formule dont le premier facteur est 50 et comparer ses termes à la liste des coefficients qui la suit.

> [!INDICATION]
> Vérifier les deux usages du bois mentionnés dans la dernière condition du DT1.3. Les deux sont-ils précisés pour le projet ?

#### Solution

Bien que la question renvoie au DT1.2, c’est le **DT1.3** qui traite la consommation. La base de calcul est en kilowattheures d’énergie primaire par mètre carré et par an.

| Coefficient | Justification | Valeur |
|---|---|---:|
| $M_{c,\mathrm{type}}$ | CE1, tableau g | 1 |
| $M_{c,\mathrm{alt}}$ | Altitude de 45 m, tableau h | 0 |
| $M_{c,\text{géo}}$ | H1a en habitation, tableau i | 1,2 |
| $M_{c,\mathrm{surf}}$ | Maison individuelle, alinéa j | 1 |
| $M_{c,\mathrm{GES}}$ | Bois comme énergie principale du chauffage et de l’eau chaude sanitaire (ECS), alinéa k | 0,3 si les deux usages sont établis |

Le dossier garantit le chauffage au bois. Le sigle « ECS » porté au plan situe un équipement sans en indiquer l’énergie. On calcule donc le cas sans bonification, en posant le dernier terme nul, et le cas où la condition complète est vérifiée.

**Lecture de la formule telle qu’elle est imprimée.**

$$C_{\mathrm{ep,max}}=50\,M_{c,\mathrm{type}}\left(M_{c,\mathrm{alt}}+M_{c,\mathrm{surf}}+M_{c,\mathrm{GES}}\right)$$

$$C_{\mathrm{ep,max}}=50\times1\times(0+1+M_{c,\mathrm{GES}})$$

**Lecture avec le terme géographique.** Le DT1.3 définit et chiffre ce terme mais l’omet de la formule. Si on l’ajoute dans la parenthèse, on obtient

$$C'_{\mathrm{ep,max}}=50\times1\times(1{,}2+0+1+M_{c,\mathrm{GES}})$$

Les plafonds calculés sont les suivants, en $\mathrm{kWh_{EP}/(m^2\cdot an)}$.

| Calcul | Sans bonification | Bois pour chauffage et ECS |
|---|---:|---:|
| Formule du DT1.3 | **50** | **65** |
| En rétablissant la géographie | **110** | **125** |

L’ajout de la modulation géographique relève chaque plafond de 60. La bonification bois ajoute 15. Ce sont deux hypothèses distinctes.

### Q4
> [!INDICATION]
> Comparer chaque valeur du projet à son propre plafond. Distinguer les conclusions qui restent vraies dans les différentes lectures de celles qui dépendent d’une hypothèse.

#### Solution

Les deux tests sont cumulatifs. Dépasser un plafond suffit à échouer au contrôle demandé.

| Critère | Projet | Plafond retenu | Conclusion |
|---|---:|---:|---|
| Besoin bioclimatique en points | 70 | 79,68 | Respecté avec une marge de 9,68 points |
| Consommation, formule imprimée, en kWhEP/(m²·an) | 120 | 50 ou 65 | Dépassement de 70 ou 55 |
| Consommation avec géographie, sans bonification | 120 | 110 | Dépassement de 10 |
| Consommation avec géographie et bonification | 120 | 125 | Marge de 5 |

**Avec la formule imprimée, le bâtiment ne satisfait pas au contrôle demandé.** La consommation est trop élevée, même avec la bonification. Avec le seul terme géographique, le plafond vaut 110 et la consommation le dépasse de 10. Si l’on rétablit la modulation géographique et si le bois assure aussi l’ECS, **les deux critères étudiés sont respectés**. Ces deux points nécessitent confirmation avant de conclure favorablement sur le permis. Le dossier ne précise que le chauffage au bois : la conformité n’est donc pas établie.

> [!METHODE]
> Dans une note de calcul, associer chaque plafond à la formule et aux hypothèses qui l’ont produit. Cela permet de retrouver immédiatement pourquoi deux lectures d’une même annexe peuvent conduire à des décisions différentes.

## Partie 2 — Recherche de l’entraxe des montants d’ossature

**Rappel de cours.** Pour un flux perpendiculaire à un mur, les couches successives opposent des résistances qui s’ajoutent. Le coefficient de transmission est l’inverse de la résistance totale. Il augmente quand le mur laisse passer davantage de chaleur. Dans ce sujet, un montant remplace l’isolant sur une bande étroite et crée un pont thermique répété.

### Q5
> [!INDICATION]
> Utiliser le DT2.2 pour repérer les couches, puis le DT2.1 pour les matériaux et les cotes. Identifier les éléments qui occupent la même profondeur.

#### Solution

La coupe passe dans une travée isolée. L’extérieur est à gauche. Les doubles traits repèrent les films continus. Les flèches montantes matérialisent la ventilation sous le parement extérieur.

```text
                 Coupe verticale entre deux montants
         pare-pluie                        pare-vapeur
                  ↓                        ↓
Ext. │  1  │  2   ║  3  │        4         ║  5  │  6   │ Int.
     │  ╱  │  ↑   ║ /// │  ~~~~~~~~~~~~~   ║     │      │
     │  ╱  │  ↑   ║ /// │  ~~~~~~~~~~~~~   ║     │      │
     │  ╱  │  ↑   ║ /// │  ~~~~~~~~~~~~~   ║     │      │
 mm  │ 4,5 │  44  ║ 12  │       160        ║ 25  │ 12,6 │
```

| Repère de l’extérieur vers l’intérieur | Composition | Épaisseur |
|---|---|---:|
| 1 | Ardoises de façade | 4,5 mm |
| 2 | Liteaux et tasseaux verticaux, lame d’air ventilée | 44 mm |
| Entre 2 et 3 | Pare-pluie continu, $S_d$ de 0,02 m | Film |
| 3 | Voile travaillant OSB 3 | 12 mm |
| 4 | Métisse entre montants en bois massif C24 de section 50 × 160 mm | 160 mm |
| Entre 4 et 5 | Pare-vapeur continu, $S_d$ de 20 m | Film |
| 5 | Tasseaux et lame d’air non ventilée | 25 mm |
| 6 | Plaque de plâtre BA13 | 12,6 mm |

Dans la couche 4, le montant présente une face de 50 mm de large et une profondeur de 160 mm. Entre deux montants, les 160 mm sont remplis de Métisse. Une coupe passant par un montant montrerait le bois à la place des fibres.

$$e_{\mathrm{tot}}=e_1+e_2+e_3+e_4+e_5+e_6$$

$$e_{\mathrm{tot}}=4{,}5+44+12+160+25+12{,}6$$

$$\boxed{e_{\mathrm{tot}}=258{,}1\ \mathrm{mm}\ \text{hors films}}$$

> [!PIEGE]
> Le DT2.2 est un exemple de principe avec 12 cm d’isolant. Le marché étudié impose 16 cm. Les valeurs de 20 m et de 0,02 m pour les films expriment une résistance à la diffusion de vapeur sous forme d’épaisseur d’air équivalente.

### Q6
> [!INDICATION]
> Suivre le trajet de la chaleur au milieu d’une travée. Où s’arrête ce trajet lorsque la lame sous ardoise est ventilée ?

> [!INDICATION]
> Regarder dans le DT3 quelles résistances sont déjà données et quelles couches ont une conductivité. Conserver les épaisseurs du projet lorsqu’elles sont plus précises.

#### Solution

La lame extérieure est fortement ventilée et traitée comme l’extérieur selon le DT2.1. Le trajet utile part de l’air intérieur et s’arrête côté pare-pluie. Les ardoises et les 44 mm ventilés figurent sur la coupe, sans contribuer à la somme thermique.

Pour un matériau homogène traversé sur une épaisseur $e$ en mètres, la résistance surfacique vaut

$$R=\frac{e}{\lambda}$$

Ainsi, pour le Métisse du DT2.3,

$$R_{\text{Métisse}}=\frac{0{,}160}{0{,}039}\ \mathrm{m^2\cdot K/W}$$

$$R_{\text{Métisse}}\simeq4{,}1026\ \mathrm{m^2\cdot K/W}$$

Le tableau du DT3 concerne l’autre position de l’OSB. Les caractéristiques des couches communes restent utilisables. Il indique 0,13 m²·K/W de chaque côté de la paroi, dont la face sous bardage abritée du vent, et 0,18 m²·K/W pour la lame intérieure de 25 mm. Le DT2.1 permet de négliger les résistances thermiques des films.

| Couche ou échange | Épaisseur (m) | $\lambda$ en W/(m·K) | $R$ en m²·K/W |
|---|---:|---:|---:|
| Échange intérieur | — | — | 0,1300 |
| BA13 | 0,0126 | 0,25 | 0,0504 |
| Air non ventilé | 0,025 | — | 0,1800 |
| Pare-vapeur | — | — | 0 |
| Métisse | 0,160 | 0,039 | 4,1026 |
| OSB 3 | 0,012 | 0,13 | 0,0923 |
| Pare-pluie | — | — | 0 |
| Échange côté lame ventilée | — | — | 0,1300 |

En reportant les valeurs non arrondies,

$$R_{\mathrm{tot}}=R_{si}+R_{\mathrm{BA13}}+R_{\mathrm{air}}+R_{\text{Métisse}}+R_{\mathrm{OSB}}+R_{se}$$

$$R_{\mathrm{tot}}\simeq4{,}6853\ \mathrm{m^2\cdot K/W}$$

$$U_c=\frac{1}{R_{\mathrm{tot}}}$$

$$\boxed{U_c\simeq0{,}2134\ \mathrm{W/(m^2\cdot K)}}$$

Le DT3 donne 4,68687 m²·K/W. L’écart s’explique par les 13 mm de BA13 qu’il utilise. Les 0,4 mm supplémentaires y ajoutent 0,0016 m²·K/W. À trois décimales, les deux calculs donnent le même $U_c$.

> [!METHODE]
> Ranger les couches dans l’ordre du DR1 dès la Q6. Le total des résistances reste identique si deux couches sont permutées, mais la température de leur interface change.

### Q7
> [!INDICATION]
> Dessiner une bande de mur comprise entre deux axes de montants. Compter les deux demi-montants situés sur ses bords.

> [!INDICATION]
> Le coefficient du pont thermique s’exprime par mètre de montant. Chercher combien de mètres linéaires de montant correspondent à un mètre carré de façade.

#### Solution

La correction par les ponts linéiques est le supplément de conductance ramené à l’aire de paroi $A$. Pour des montants identiques de coefficient $\psi$ en W/(m·K),

$$\Delta u=\frac{\sum_j \psi L_j}{A}$$

La bande répétitive a une hauteur $H$ et une largeur égale à l’entraxe $a$. Ses deux demi-montants comptent pour un montant complet. La longueur totale équivalente est donc $H$ et l’aire $aH$.

$$\Delta u=\frac{\psi H}{aH}$$

$$\boxed{\Delta u=\frac{\psi}{a}}$$

| Entraxe | Longueur de montant par m² de mur | Fraction de bois en façade | $\Delta u$ en W/(m²·K) |
|---|---:|---:|---:|
| 0,400 m | 2,500 m | 12,50 % | $2{,}50\,\psi$ |
| 0,600 m | 1,667 m | 8,33 % | $\dfrac{5}{3}\,\psi$ |

Le coefficient à introduire est celui du montant de **50 × 160 mm** dans la paroi étudiée. Le texte renvoie à la page 74 du fascicule 4 des règles Th-U, § 3.9.3.2.1. Cette page manque au dossier. **Les coefficients 2,50 et 1,667 permettent de comparer les entraxes.** Pour obtenir les deux suppléments en valeur absolue, il faudrait le coefficient linéique du fascicule.

> [!PIEGE]
> La fraction de bois se calcule en divisant la largeur du montant par l’entraxe. Elle illustre la différence entre les deux murs. Multiplier encore le coefficient linéique par cette fraction compterait une seconde fois l’effet de la largeur du montant.

### Q8
> [!INDICATION]
> Chercher le terme commun aux deux coefficients de transmission. Comparer ensuite uniquement les suppléments pour une même section de montant.

#### Solution

La partie courante garde la même composition. La relation demandée est

$$U_p=U_c+\Delta u$$

Les coefficients surfaciques en W/(m²·K) s’obtiennent en prenant $\psi$ en W/(m·K).

$$\boxed{U_{p,400}\simeq0{,}2134+2{,}50\,\psi}$$

$$\boxed{U_{p,600}\simeq0{,}2134+\frac{5}{3}\,\psi}$$

Un montant conduit davantage la chaleur que le Métisse qu’il remplace. Le supplément est donc positif. Pour le même coefficient linéique dans les deux cas, le rapport des suppléments s’écrit

$$\frac{\Delta u_{600}}{\Delta u_{400}}=\frac{0{,}400}{0{,}600}$$

$$\frac{\Delta u_{600}}{\Delta u_{400}}=\frac{2}{3}$$

**L’entraxe de 600 mm minimise les déperditions** dans la plage autorisée. Le supplément dû aux montants diminue d’un tiers. La diminution relative sur l’ensemble du mur est plus faible, puisque la contribution $U_c$ subsiste.

## Partie 3 — Choix du matériau et position du système de limitation de migration de la vapeur d’eau

La chaleur et la vapeur d’eau traversent les mêmes couches. **Rappel de cours.** En régime stationnaire, la chute de température dans une couche est proportionnelle à sa résistance thermique. En l’absence de condensation, la chute de pression partielle de vapeur est proportionnelle à sa résistance à la diffusion, représentée ici par $S_d$. Le test consiste à comparer la pression partielle et la pression saturante au même endroit.

## 3.1 — Étude de la paroi avec OSB du côté froid

### Q9
> [!INDICATION]
> Préparer deux colonnes de cumuls, l’une pour la chaleur et l’autre pour la vapeur. Partir du local chauffé et vérifier que les deux parcours redonnent les conditions extérieures.

> [!INDICATION]
> Repérer les grandeurs qui restent constantes à travers une membrane dont on néglige la résistance thermique. Une telle membrane peut-elle tout de même faire varier la pression de vapeur ?

> [!INDICATION]
> Les propriétés de diffusion manquantes peuvent se retrouver dans le DT3. Utiliser son flux et les différences de pression. Pour le voile et l’isolant, travailler d’abord sur la traversée des deux couches réunies.

#### Solution

**Étape 1 — Températures du DR1.** Le tableau de Q6 fournit les épaisseurs, conductivités et résistances des lignes du DR1. On y a obtenu une résistance totale de 4,68527 m²·K/W et un coefficient $U_c$ de 0,2134 W/(m²·K). La différence entre 19 °C et −7 °C est de 26 K. Avec le sens positif vers l’extérieur,

$$\varphi=\frac{T_i-T_e}{R_{\mathrm{tot}}}$$

$$\varphi=\frac{26}{4{,}68527}\ \mathrm{W/m^2}$$

$$\boxed{\varphi\simeq5{,}55\ \mathrm{W/m^2}}$$

On note $R_{\mathrm{cumul},k}$ la somme des résistances traversées jusqu’au point $k$. Chaque température se recalcule à partir de la température intérieure pour éviter de propager les arrondis.

$$T_k=T_i-\varphi R_{\mathrm{cumul},k}$$

Par exemple, jusqu’à la face chaude du pare-vapeur, on traverse la résistance superficielle intérieure, le BA13 puis la lame d’air.

$$R_{\mathrm{cumul},F}=(0{,}13+0{,}0504+0{,}18)\ \mathrm{m^2\cdot K/W}$$

$$T_F\simeq19-5{,}5493\times0{,}3604$$

$$T_F\simeq17{,}0\ ^\circ\mathrm C$$

Le pare-vapeur est thermiquement négligeable. Sa face froide E a donc la même température. La traversée du Métisse entraîne ensuite une chute d’environ 22,77 K jusqu’au point D.

**Étape 2 — Pressions saturantes.** Le DT2.4 se lit avec la température arrondie à 0,1 °C. Pour −5,8 °C, prendre la ligne −5 et la colonne 0,8 du tableau des températures négatives. Sur cette partie du document, la colonne 0 est à droite.

| Point | Position, de l’intérieur vers l’extérieur | $T$ (°C) | $p_{\mathrm{sat}}$ (Pa) |
|---|---|---:|---:|
| I | Air intérieur | 19,0 | 2 188,18 |
| H | Après $R_{si}$ | 18,3 | 2 094,78 |
| G | Après le BA13 | 18,0 | 2 055,83 |
| F | Après la lame d’air, face chaude du pare-vapeur | 17,0 | 1 930,57 |
| E | Face froide du pare-vapeur | 17,0 | 1 930,57 |
| D | Entre Métisse et OSB | −5,8 | 399,71 |
| C | Entre OSB et pare-pluie | −6,3 | 384,86 |
| B | Après le pare-pluie | −6,3 | 384,86 |
| A | Air extérieur, après $R_{se}$ | −7,0 | 364,90 |

**Étape 3 — Épaisseurs d’air équivalentes.** Le facteur de résistance à la diffusion $\mu$ est sans dimension. Une couche d’épaisseur $e$ oppose à la vapeur la même résistance qu’une épaisseur d’air

$$S_d=\mu e$$

Le DT2.1 donne directement les valeurs des films. Le Métisse a un facteur de 2,2 selon le DT2.3.

$$S_{d,\text{Métisse}}=2{,}2\times0{,}160\ \mathrm m$$

$$S_{d,\text{Métisse}}=0{,}352\ \mathrm m$$

Le fascicule 2 cité n’est pas joint. On peut toutefois reconstituer les facteurs utilisés pour les matériaux communs à partir du **DT3**, indépendamment du type de membrane. Dans cette variante, le flux $g_3$ vaut environ 0,080 g/(m²·h). Le DR1 et le DT3 donnent la perméabilité de l’air $\pi_0$.

$$\pi_0=6{,}75\times10^{-4}\ \mathrm{g/(m\cdot h\cdot Pa)}$$

Pour retrouver un $S_d$, on isole ce terme dans la formule du flux, avec $\Delta p$ la différence de pression entre les deux faces de la couche.

$$S_{d,\mathrm{couche}}=\frac{\pi_0\,\Delta p}{g_3}$$

| Couche du DT3 | Chute lue en Pa | $S_d$ déduit du flux arrondi | Exploitation |
|---|---:|---:|---|
| BA13, épaisseur de 13 mm dans ce tableau | 1 312,91 − 1 297,52 | 0,130 m | Facteur voisin de 10 |
| Lame d’air de 25 mm | 1 297,52 − 1 294,56 | 0,025 m | Facteur voisin de 1 |
| OSB et Métisse ensemble | 406,95 − 294,29 | 0,951 m | Soustraire la part connue du Métisse |

Ce dernier regroupement évite de dépendre de l’ordre incertain des deux chutes intermédiaires du DT3. Il reste environ 0,60 m pour l’OSB, ce qui correspond à un facteur proche de 50 pour une épaisseur de 12 mm. Pour le projet, le facteur 10 du plâtre s’applique à 12,6 mm. Les échanges superficiels n’ont pas de terme de diffusion dans le modèle du DR1.

| Élément traversé | $\mu$ | $S_d$ de l’élément (m) | $S_d$ cumulé (m) |
|---|---:|---:|---:|
| Échange intérieur | — | 0 | 0 |
| BA13 | 10 | 0,126 | 0,126 |
| Air non ventilé | 1 | 0,025 | 0,151 |
| Pare-vapeur | — | 20,000 | 20,151 |
| Métisse | 2,2 | 0,352 | 20,503 |
| OSB | 50 | 0,600 | 21,103 |
| Pare-pluie | — | 0,020 | **21,123** |
| Échange extérieur | — | 0 | 21,123 |

**Étape 4 — Flux de vapeur.** L’humidité relative est le rapport de la pression partielle de vapeur à la pression saturante. Pour obtenir la pression partielle, on utilise l’humidité en fraction.

$$p=\frac{\mathrm{HR}\ (\%)}{100}\,p_{\mathrm{sat}}$$

$$p_i=0{,}60\times2\,188{,}18\ \mathrm{Pa}$$

$$p_i=1\,312{,}908\ \mathrm{Pa}$$

$$p_e=0{,}80\times364{,}90\ \mathrm{Pa}$$

$$p_e=291{,}92\ \mathrm{Pa}$$

Malgré son humidité relative plus grande, l’air froid extérieur a la pression de vapeur la plus basse. La vapeur diffuse vers l’extérieur.

$$g=\pi_0\frac{p_i-p_e}{\sum S_d}$$

$$g=6{,}75\times10^{-4}\frac{1\,020{,}988}{21{,}123}\ \mathrm{g/(m^2\cdot h)}$$

$$\boxed{g\simeq0{,}03263\ \mathrm{g/(m^2\cdot h)}}$$

**Étape 5 — Pressions aux interfaces.** Le gradient par mètre d’air équivalent vaut environ 48,335 Pa/m en valeur absolue. En allant de I vers A, la pression diminue.

$$p_k=p_i-\frac{g}{\pi_0}S_{d,\mathrm{cumul},k}$$

Au point E, le cumul est déjà de 20,151 m.

$$p_E=\left(1\,312{,}908-\frac{1\,020{,}988}{21{,}123}\times20{,}151\right)\mathrm{Pa}$$

$$p_E\simeq338{,}90\ \mathrm{Pa}$$

Pour compléter le contrôle, les humidités relatives sont calculées avec les pressions saturantes de la deuxième étape.

$$\mathrm{HR}_k\ (\%)=100\frac{p_k}{p_{\mathrm{sat},k}}$$

| Point | $p$ (Pa) | HR (%) |
|---|---:|---:|
| I | 1 312,91 | 60,00 |
| H | 1 312,91 | 62,68 |
| G | 1 306,82 | 63,57 |
| F | 1 305,61 | 67,63 |
| E | 338,90 | 17,55 |
| D | 321,89 | 80,53 |
| C | 292,89 | 76,10 |
| B | 291,92 | 75,85 |
| A | 291,92 | 80,00 |

En A, on retrouve exactement la pression extérieure 291,92 Pa. Ce contrôle fixe aussi le signe de la soustraction dans l’expression de $p_k$.

> [!PIEGE]
> Une membrane de résistance thermique négligeable occupe tout de même une ligne dans le DR1. La supprimer empêcherait de distinguer ses deux faces et ferait disparaître la chute de pression qu’elle provoque.

### Q10
> [!INDICATION]
> Repérer le côté froid du DR2 et y reporter les points correspondants du DR1. Conserver une abscisse pour chaque face du pare-vapeur.

> [!INDICATION]
> Dans la zone où la température baisse le plus, comparer la plus haute pression de vapeur avec la plus basse pression saturante de cette zone.

#### Solution

Le DR1 commence à l’intérieur, le DR2 à l’extérieur. Pour la solution étudiée, l’ordre des éléments est celui du DT2.1. Le pare-vapeur se trouve entre le Métisse et l’air non ventilé. On corrige les mentions ambiguës de l’axe du DR2 en utilisant les unités des tableaux de pressions.

Les points A à I du DR1 se lisent de gauche à droite, de l’extérieur vers l’intérieur. **S** désigne la pression saturante et **p** la pression partielle. Les abscisses séparent les interfaces sans représenter les épaisseurs à l’échelle. Les ordonnées sont en **Pa**.

```text
  Pa
2200 │                                                       ╱─S
2100 │                                               S────S──
2000 │                                           ╱───
1900 │                                S─────────S
1800 │                              ╱─
1700 │                             ╱
1600 │                            ╱
1500 │                           ╱
1400 │                          ╱
1300 │                         ╱                p────p────p────p
1200 │                        ╱                ╱
1100 │                       ╱                ╱
1000 │                      ╱                ╱
 900 │                    ╱─                ╱
 800 │                   ╱                 ╱
 700 │                  ╱                 ╱
 600 │                 ╱                 ╱
 500 │                ╱                 ╱
 400 │S────S────S────S                 ╱
 300 │p────p────p────p────────────────p
     └──────────────────────────────────────────────────────────
      A    B    C    D                E         F    G    H    I
```

| Segment du diagramme | Couche traversée de gauche à droite |
|---|---|
| A–B puis B–C | Échange extérieur puis pare-pluie |
| C–D | OSB |
| D–E | Métisse |
| E–F | Pare-vapeur |
| F–G | Lame d’air non ventilée |
| G–H puis H–I | BA13 puis échange intérieur |

Les petits écarts sont à lire dans les tableaux de Q9, le tracé ayant un pas vertical de 100 Pa. En lisant depuis le côté chaud, on observe une forte chute de pression partielle entre F et E, à température constante. Ensuite, dans le Métisse, la température baisse fortement, mais la pression de vapeur est déjà faible.

- **Dans le Métisse**, la pression partielle ne dépasse pas 338,90 Pa et la pression saturante ne descend pas sous 399,71 Pa.
- **Au point D**, la marge au contact de l’OSB s’élève à 77,82 Pa. L’humidité relative y atteint environ 80,5 %.
- **Dans l’OSB**, la pression partielle reste au plus à 321,89 Pa, sous la saturation minimale de 384,86 Pa.

La pression partielle reste inférieure à la pression saturante sur tout le parcours. **Le modèle ne prévoit aucune condensation interstitielle pour les conditions d’hiver imposées.**

> [!METHODE]
> Si la plus forte pression partielle d’une couche reste sous sa plus faible pression saturante, les courbes ne peuvent pas se croiser dans cette couche. Ce contrôle évite de dépendre de l’épaisseur des traits du graphique.

## 3.2 — Comparaison des deux solutions

### Q11
> [!INDICATION]
> Séparer les postes communs des postes qui changent de prix. Puis vérifier dans chaque solution si la vapeur atteint la saturation.

> [!INDICATION]
> Multiplier la résistance thermique de l’OSB par le flux surfacique du DT3. Comparer le résultat à l’écart de température affiché.

#### Solution

**Vérification de la variante chaude.** D’après le DT3, toutes les humidités relatives sont inférieures à 100 %. Le point le plus humide indiqué est à 91,39 %, avec une pression de 365,30 Pa sous une saturation de 399,71 Pa.

Le tableau présente toutefois une anomalie. Il fait passer la température de 17,0 à −5,8 °C sur la ligne « Voile travaillant ». Or, pour le voile seul,

$$\Delta T_{\mathrm{OSB}}=\varphi_3 R_{\mathrm{OSB}}$$

$$\Delta T_{\mathrm{OSB}}\simeq5{,}55\times0{,}09231\ \mathrm K$$

$$\Delta T_{\mathrm{OSB}}\simeq0{,}51\ \mathrm K$$

La chute de 22,8 K correspond au Métisse. La chute de pression de 41,65 Pa sur cette même ligne correspond aussi aux 0,352 m d’air équivalent du Métisse. La chute suivante, de 71,01 Pa, correspond aux 0,60 m de l’OSB.

Pour respecter la disposition chaude annoncée, on applique donc la petite chute thermique et la chute de pression de 71,01 Pa immédiatement après le frein-vapeur. L’interface OSB–Métisse est alors à environ **16,5 °C**.

$$p_{\text{OSB/Métisse}}\simeq(406{,}95-71{,}01)\ \mathrm{Pa}$$

$$p_{\text{OSB/Métisse}}\simeq336\ \mathrm{Pa}$$

Le DT2.4 donne 1 870,49 Pa à 16,5 °C. À l’autre face du Métisse, on retrouve 294,29 Pa pour une saturation à 384,86 Pa. Même le maximum de pression dans le Métisse reste sous ce dernier seuil. **La remise en ordre des deux couches conserve la conclusion d’absence de condensation.**

**Comparaison économique.** Les deux variantes emploient le même voile et le même isolant. On peut comparer les prix des seules membranes à surface et autres coûts identiques.

| Solution | Prix de la membrane | Résultat pour les conditions étudiées |
|---|---:|---|
| OSB côté froid et pare-vapeur côté chaud | 3,40 €/m² | Pas de condensation, Q10 |
| OSB et frein-vapeur côté chaud | 2,40 €/m² | Pas de condensation, DT3 et contrôle ci-dessus |

$$\Delta C=C_{\mathrm{pare}}-C_{\mathrm{frein}}$$

$$\Delta C=(3{,}40-2{,}40)\ \mathrm{EUR/m^2}$$

**Le voile travaillant et le frein-vapeur côté chaud permettent d’économiser 1,00 €/m² de membrane.** C’est la solution à retenir au regard des deux critères donnés. Ce calcul porte sur un état hivernal et sur les prix unitaires indiqués.

## Partie 4 — Choix d’un revêtement de plafond pour la pièce

**Rappel de cours.** La réverbération est la persistance du son après arrêt de la source. Le temps de réverbération correspond à une décroissance de 60 dB du niveau sonore. Dans le modèle de Sabine, il augmente avec le volume et diminue quand l’aire d’absorption équivalente augmente. Une paroi de surface $S$ et de coefficient d’absorption $\alpha$ contribue à cette aire pour $S\alpha$.

### Q12
> [!INDICATION]
> Superposer mentalement les trois tableaux du DR3. Quelle ligne de matériau change quand on passe de la chambre de référence à une variante ?

> [!INDICATION]
> Calculer séparément pour chaque fréquence la part de l’absorption qui reste commune aux trois plafonds. Employer les coefficients de la ligne du DT4.2 correspondant à l’épaisseur de la dalle.

> [!INDICATION]
> Relire le titre de la colonne de droite du tableau réglementaire. Sur quelles grandeurs doit porter la moyenne ?

#### Solution

**1. Volume et formule.** Le DR3 donne 12,2 m² de sol et autant de plafond. Sur le détail de la chambre du DT4.3, la hauteur sous plafond est de 2,70 m.

$$V=S_{\mathrm{sol}}h$$

$$V=12{,}2\times2{,}70\ \mathrm{m^3}$$

$$V=32{,}94\ \mathrm{m^3}$$

Pour chaque bande de fréquence $f$, la formule de Sabine du DT4.1 s’applique à l’ensemble des parois.

$$A_f=\sum_i S_i\alpha_{i,f}$$

$$T_{r,f}=\frac{0{,}16V}{A_f}$$

Le numérateur commun aux trois bandes vaut 5,2704 dans le système d’unités du DT4.1. Comme vérification, le plafond d’origine donne à 500 Hz le temps $5{,}2704/2{,}510$, soit 2,10 s comme sur le DR3.

**2. Isoler les surfaces fixes.** Le sol, la porte, la fenêtre, le placard et les cinq murs gardent les mêmes surfaces et coefficients. À chaque fréquence, on enlève uniquement l’absorption de l’ancien plafond du total de référence.

$$A_{\mathrm{fixe},f}=A_{\mathrm{total,BA13},f}-S_{\mathrm{plafond}}\alpha_{\mathrm{BA13},f}$$

À 500 Hz, on utilise le produit exact, même si la cellule d’origine l’affiche arrondi à 0,37 m².

$$A_{\mathrm{fixe},500}=(2{,}510-12{,}2\times0{,}03)\ \mathrm{m^2}$$

$$A_{\mathrm{fixe},500}=2{,}144\ \mathrm{m^2}$$

**3. Remplacer le plafond.** Le tissu est caractérisé dans la question et les dalles de 30 mm dans le DT4.2. On ajoute la contribution du nouveau plafond.

$$A_{\mathrm{nouveau},f}=A_{\mathrm{fixe},f}+12{,}2\,\alpha_{\mathrm{nouveau},f}$$

Par exemple, la ligne « dalles » à 500 Hz s’obtient ainsi.

$$A_{\mathrm{dalles},500}=(2{,}144+12{,}2\times0{,}42)\ \mathrm{m^2}$$

$$A_{\mathrm{dalles},500}=7{,}268\ \mathrm{m^2}$$

$$T_{\mathrm{dalles},500}=\frac{5{,}2704}{7{,}268}\ \mathrm s$$

$$T_{\mathrm{dalles},500}\simeq0{,}725\ \mathrm s$$

**DR3 complété.** Chacun des deux revêtements couvre 12,2 m².

| Plafond et grandeur | 500 Hz | 1 000 Hz | 2 000 Hz |
|---|---:|---:|---:|
| Aire équivalente hors plafond (m²) | 2,144 | 2,347 | 2,511 |
| Tissu tendu, $\alpha$ | 0,11 | 0,18 | 0,30 |
| Tissu, aire du plafond pondérée (m²) | 1,342 | 2,196 | 3,660 |
| Tissu, aire totale équivalente (m²) | 3,486 | 4,543 | 6,171 |
| **Tissu, temps (s)** | **1,512** | **1,160** | **0,854** |
| Dalles de 30 mm, $\alpha$ | 0,42 | 0,70 | 0,80 |
| Dalles, aire du plafond pondérée (m²) | 5,124 | 8,540 | 9,760 |
| Dalles, aire totale équivalente (m²) | 7,268 | 10,887 | 12,271 |
| **Dalles, temps (s)** | **0,725** | **0,484** | **0,430** |

**4. Comparer les temps moyens.** Pour les trois bandes du tableau, le DT4.1 demande la moyenne arithmétique des durées.

$$\overline T_r=\frac{T_{r,500}+T_{r,1000}+T_{r,2000}}{3}$$

$$\overline T_{\mathrm{tissu}}\simeq\frac{1{,}512+1{,}160+0{,}854}{3}\ \mathrm s$$

$$\boxed{\overline T_{\mathrm{tissu}}\simeq1{,}18\ \mathrm s}$$

$$\overline T_{\mathrm{dalles}}\simeq\frac{0{,}725+0{,}484+0{,}430}{3}\ \mathrm s$$

$$\boxed{\overline T_{\mathrm{dalles}}\simeq0{,}55\ \mathrm s}$$

Le sujet assimile la chambre à une salle de restauration. La moyenne doit être strictement supérieure à 0,40 s et strictement inférieure à 0,80 s. Le tissu améliore les 1,88 s du BA13, mais dépasse encore la limite haute. **Seules les dalles acoustiques de 30 mm conviennent.**

> [!PIEGE]
> Le coefficient moyen 0,64 du DT4.2 ne permet pas d’appliquer directement le critère. Le temps dépend de l’inverse de l’aire d’absorption. Il faut effectuer trois divisions avant de faire la moyenne.

## Partie 5 — Accès aux personnes à mobilité réduite

**Rappel de cours.** Un passage se mesure entre les obstacles finis. Un fauteuil a aussi besoin d’une aire pour faire demi-tour. Le DT5 autorise le chevauchement de cette aire avec des passages libres autour du lit. Le contrôle porte donc à la fois sur les largeurs et sur la disposition du mobilier.

### Q13
> [!INDICATION]
> Orienter le plan de la chambre avec la fenêtre en haut. Partir de la largeur intérieure de la pièce pour établir la chaîne de cotes traversant les deux passages et le lit.

> [!INDICATION]
> Prendre sur le DT5 la longueur du lit de référence. Sur le détail DT4.3, suivre les lignes d’attache des cotes longitudinales pour identifier celle qui va du mur de tête au mur de pied.

#### Solution

**Choix de la disposition.** Le DT5 présente deux possibilités pour accéder aux trois côtés libres d’un lit de 1,40 m sur 1,90 m.

| Disposition | De chaque côté | En bout de lit |
|---|---:|---:|
| Exemple 1 | 0,90 m minimum | 1,20 m minimum |
| Exemple 2 | 1,20 m minimum | 0,90 m minimum |

Le second cas demanderait 3,80 m de largeur, alors que le plan n’en offre que 3,14 m au droit du lit. On teste donc le premier. Pour la gauche et la droite, on se place au pied du lit et on regarde vers la fenêtre.

```text
                   Mur 3 et fenêtre
           ┌──────────────────────────────┐
           │        ┌────────────┐        │
  Couloir  │ gauche │    lit     │ droite │  Escalier
   1,31 m  │        │   1,40 m   │ 0,90 m │
           │        └────────────┘        │
           │           pied               └──────┐
     porte       aire de rotation                │
           └─────────────────────────────────────┘
                          Mur 1
```

**Calcul des largeurs libres.** Le mur 2 sépare la chambre du couloir. Le mur 4, du côté de l’escalier, est à 0,90 m du lit. Il reste à gauche

$$d_{\mathrm{gauche}}=L_{\mathrm{chambre}}-L_{\mathrm{lit}}-d_{\mathrm{droite}}$$

$$d_{\mathrm{gauche}}=(3{,}14-1{,}40-0{,}90)\ \mathrm m$$

$$\boxed{d_{\mathrm{gauche}}=0{,}84\ \mathrm m}$$

Dans l’autre sens, les 2,30 m et 1,13 m du DT4.3 repèrent le décrochement du mur côté placard. La profondeur totale est de 3,43 m. Le calcul du passage en bout de lit utilise cette profondeur et la longueur de référence de 1,90 m.

$$d_{\mathrm{pied}}=P_{\mathrm{chambre}}-\ell_{\mathrm{lit}}$$

$$d_{\mathrm{pied}}=(3{,}43-1{,}90)\ \mathrm m$$

$$\boxed{d_{\mathrm{pied}}=1{,}53\ \mathrm m}$$

**DR4 — Tableau T2.** Le couloir est coté 1,31 m sur le plan du rez-de-chaussée. La donnée complémentaire fixe la largeur de la porte de chambre à 0,93 m. Les seuils utilisés pour la porte intérieure et le couloir sont les repères usuels de cours pour le logement, non explicités dans les pages du DT5.

| Critère du DR4 | Minimum retenu | Projet LOGT 1 | Conforme |
|---|---:|---:|---|
| Espace à gauche du lit, côté couloir | 0,90 m | 0,84 m | **Non** |
| Espace à droite du lit, côté escalier | 0,90 m | 0,90 m | **Oui** |
| Espace en bout de lit | 1,20 m | 1,53 m | **Oui** |
| Ouverture de la porte de la chambre | 0,80 m de largeur nominale | 0,93 m | **Oui** sur la largeur nominale |
| Largeur du couloir | 0,90 m | 1,31 m | **Oui** |

Le vantail s’ouvre dans la chambre, vers le mur 1. Le cercle de rotation de diamètre 1,50 m est dessiné au pied du lit, à côté du débattement de la porte. La cote nominale de la porte est suffisante. Pour vérifier les 0,77 m de passage utile, il faudrait connaître l’espace réellement libre entre l’ouvrant à 90° et le bâti. Les données sur les fenêtres (éléments de manœuvre à mi-hauteur, allège de 0,90 m) n’ont pas de ligne dans le DR4 : elles ne sont pas contrôlées ici.

**La non-conformité mesurable porte sur le côté du couloir.** Le déficit y est de 6 cm. Le passage à droite est exactement au minimum.

> [!METHODE]
> Reporter les deux passages, le lit et la largeur totale sur une même ligne de cote. On voit immédiatement si un simple déplacement du lit suffit ou si toute la pièce doit gagner de la largeur.

### Q14
> [!INDICATION]
> Additionner la largeur du lit et les deux passages minimaux. Chercher du côté du couloir la réserve disponible, puis vérifier ce qu’il en restera après modification.

#### Solution

La largeur intérieure requise par la première disposition du DT5 est

$$L_{\text{nécessaire}}=L_{\mathrm{lit}}+2d_{\text{latéral,min}}$$

$$L_{\text{nécessaire}}=(1{,}40+2\times0{,}90)\ \mathrm m$$

Il faut donc 3,20 m. Déplacer seulement le lit de 6 cm vers l’escalier ramènerait le passage de droite à 0,84 m. Cela déplacerait le défaut.

$$\delta_{\min}=L_{\text{nécessaire}}-L_{\mathrm{chambre}}$$

$$\boxed{\delta_{\min}=0{,}06\ \mathrm m}$$

**Je déplace la cloison séparant la chambre du couloir de 6 cm au minimum vers le couloir**, sans modifier son épaisseur de 7 cm. Le lit garde sa position par rapport au mur de droite. Les deux nouveaux passages valent chacun 0,90 m.

$$L_{\text{couloir,après}}=L_{\mathrm{couloir,avant}}-\delta_{\min}$$

$$L_{\text{couloir,après}}=(1{,}31-0{,}06)\ \mathrm m$$

$$\boxed{L_{\text{couloir,après}}=1{,}25\ \mathrm m}$$

Le couloir reste plus large que le minimum retenu. Il faut reporter la porte avec sa cloison, vérifier son débattement, garder libre le cercle de 1,50 m et implanter le radiateur sans empiéter sur les passages. Ce gain de 6 cm porte sur les cotes du plan : il reste à vérifier sur les cotes finies, que le plan ne précise pas.

## Bilan

| Pour refaire ce type d’étude | Contrôle rapide |
|---|---|
| Métré et seuils thermiques | Tracer le contour de chaque niveau, compter les vides une seule fois et écrire le nombre de logements utilisé pour la moyenne. |
| Mur à ossature bois | Calculer le mur entre montants avant d’ajouter une longueur de pont thermique par unité de surface. Passer à 600 mm réduit cette longueur d’un tiers. |
| Diffusion de vapeur | Vérifier les deux conditions extérieures après cumul, puis comparer les pressions à la même interface. Ici, le frein-vapeur et l’OSB côté chaud économisent 1 €/m². |
| Acoustique | Remplacer une contribution dans chaque bande et moyenner les temps. Les dalles ramènent la moyenne à 0,55 s. |
| Accessibilité | Après avoir repris 6 cm sur le couloir, contrôler les deux espaces concernés, porte ouverte et équipements en place. |

Pour s’entraîner, on peut reprendre la Q9 en déplaçant seulement l’OSB. La somme des résistances thermiques reste la même, alors que la température au contact du panneau change fortement. C’est ce qui justifie de vérifier l’ordre des couches avant de conclure sur le risque de condensation.
