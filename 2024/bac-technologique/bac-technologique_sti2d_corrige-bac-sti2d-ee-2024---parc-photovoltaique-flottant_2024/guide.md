# Bac technologique STI2D — Énergies et environnement 2024 — Parc photovoltaïque flottant · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/20dcf680ca494783087d39e7c4f6e90123a1c03a#diff-fc7dbb730b38ce668e16ec5780c163a46bc3eda19177cb070ef7e0546af513d8) |

## Présentation du sujet

Pourquoi installer des panneaux presque à plat sur l’eau alors qu’un panneau plus incliné peut produire davantage sur l’année ? Pour répondre, il faut préciser ce que l’on compare. À Saint-Élix-le-Château, on cherche à maximiser l’énergie produite dans l’espace disponible sur le lac du Vignoble. Le sujet change ensuite d’échelle pour suivre l’électricité jusqu’au réseau et expliquer les écarts de production.

L’épreuve de **4 h** compte **50 questions**. Les deux parties sont indépendantes et se traitent sur des copies séparées. Les documents réponses DR1 à DR7 et DRS1 sont à rendre avec les copies.

- **Partie commune, Q1.1 à Q5.3.** Les 2 h 30 conseillées pour 12 points couvrent les impacts, l’espacement des rangées, la flottaison, l’ancrage et le réseau de communication.
- **Énergies et environnement, QA.1 à QD.3.** En 1 h 30 pour 8 points, il faut estimer les productions, constituer les lignes, choisir les onduleurs, évaluer les pertes et interpréter les courbes.

Les lectures directes de Q1.1, Q2.5, Q4.1 et Q5.1 permettent d’avancer rapidement. Réserver du temps pour les tableaux DR6 et DRS1, puis pour la liaison aller-retour de la partie C. Les principales difficultés tiennent au choix des unités et de la grandeur de référence.

**Repère pour le brouillon.** Inscrire les effectifs séparément. La partie commune fixe le nombre de panneaux à 34 000. La partie A en donne 30 590. La partie B demande d’abord un minimum théorique, puis fixe un effectif pour le câblage.

## Partie commune — 2 h 30, 12 points

## Partie 1 — Le parc photovoltaïque flottant permet-il de réduire l’impact environnemental ?

On évalue d’abord les émissions qu’aurait entraînées la production de la même quantité d’électricité par le mix français. On compare ensuite les emprises des deux parcs à production annuelle égale.

**Rappel de cours.** Un facteur d’émission en tonnes équivalent CO₂ par MWh donne la masse associée à une unité d’énergie. Pour établir un bilan annuel, chaque facteur doit être pondéré par la part de sa filière dans le mix.

### Q1.1

> [!INDICATION]
> Dans le DT1, repérer la colonne qui exprime une masse par unité d’énergie. Quel critère permet d’y sélectionner les filières demandées ?

#### Solution

Dans le mix français de 2021 du DT1, les trois filières dont le facteur d’émission est non nul sont **le charbon, le fioul et le gaz**.

### Q1.2

> [!INDICATION]
> Reprendre le calcul amorcé pour le gaz dans le DR1. Quelle quantité d’énergie sert de base à chacun des pourcentages ?

> [!INDICATION]
> Pour chaque filière, calculer d’abord les MWh correspondants, puis convertir ces MWh en masse avec le facteur de la même ligne.

#### Solution

Pour une production annuelle $P$ de 15 450 MWh, on note $p_i$ la part de chaque filière exprimée en fraction. Son facteur d’émission est noté $f_i$. On calcule successivement l’énergie et la masse d’équivalent CO₂ de chaque filière.

$$
\begin{aligned}
W_i &= p_i P \\
M_i &= f_i W_i
\end{aligned}
$$

Le charbon illustre les deux étapes du calcul. Sa part de 0,7 % s’écrit 0,007.

$$
\begin{aligned}
W_{\mathrm{charbon}} &= 0{,}007 \times 15\,450\ \mathrm{MWh} \\
&=108{,}15\ \mathrm{MWh} \\
M_{\mathrm{charbon}} &=0{,}986 \times 108{,}15\ \mathrm{t} \\
&\simeq 106{,}64\ \mathrm{t}
\end{aligned}
$$

**DR1 — Émissions annuelles pour une production égale à celle du parc**

```text
Filière   Part  MWh/an  t éq. CO₂/MWh  t éq. CO₂/an
-------  -----  ------  -------------  ------------
Gaz      6,3 %  973,35          0,429        417,57
Charbon  0,7 %  108,15          0,986        106,64
Fioul    0,4 %   61,80          0,777         48,02
```

La masse annuelle totale est la somme des masses calculées sans arrondi.

$$
M_{\mathrm{mix}}=15\,450(0{,}063 \times 0{,}429+0{,}007 \times 0{,}986+0{,}004 \times 0{,}777)\ \mathrm{t/an}
$$

$$
\boxed{M_{\mathrm{mix}}\simeq 572{,}2\ \text{t éq.}\ \mathrm{CO_2/an}}
$$

Le DT1 attribue un facteur nul au solaire. À production identique, le parc permet donc d’éviter **environ 572,2 tonnes équivalent CO₂ par an** dans ce modèle.

> [!PIEGE]
> Les parts des trois filières carbonées n’ont aucune raison de totaliser 100 %. Les ramener à 100 % reviendrait à remplacer tout le mix par ces seules filières.

### Q1.3

> [!INDICATION]
> Quel contour faut-il retenir pour mesurer l’occupation du plan d’eau ? Relire la définition d’un îlot et le seuil du DT3.

#### Solution

La surface des deux îlots comprend les panneaux et les flotteurs. Le taux de couverture du lac vaut

$$
\begin{aligned}
t &= \frac{S_{\text{îlots}}}{S_{\mathrm{lac}}} \\
  &= \frac{12}{27{,}6} \\
  &\simeq 0{,}435 \\
  &\simeq 43{,}5\,\%
\end{aligned}
$$

**L’exigence de couverture strictement inférieure à 50 % est respectée.** La lumière atteint encore les 15,6 ha découverts, soit environ 56,5 % du lac, et y permet la photosynthèse.

> [!METHODE]
> Pour une seconde vérification, comparer directement la surface des îlots à la moitié de la superficie du lac, soit 13,8 ha.

### Q1.4

> [!INDICATION]
> À Cintegabelle, combien d’hectares sont mobilisés pour un MWh annuel ? Choisir dans le DT2 la superficie qui inclut les espaces entre les panneaux.

> [!INDICATION]
> Appliquer ce besoin en hectares par MWh à la production de Saint-Élix, puis comparer uniquement les terres cultivables mobilisées.

#### Solution

On suppose que chaque hectare de parc au sol produit autant d’électricité qu’à Cintegabelle (DT2). La surface nécessaire pour obtenir 15 450 MWh par an se déduit par proportionnalité.

$$
\begin{aligned}
S_{\mathrm{sol}} &= S_{\mathrm{Cintegabelle}}\frac{E_{\text{Saint-Élix}}}{E_{\mathrm{Cintegabelle}}} \\
&= 7{,}19 \times \frac{15\,450}{6\,700}\ \mathrm{ha} \\
&\simeq 16{,}58\ \mathrm{ha}
\end{aligned}
$$

**DR2 — Comparaison à production égale**

```text
Grandeur                   Cintegabelle       Saint-Élix
-------------------------  ------------  ---------------
Surface occupée                 7,19 ha  12 ha sur l’eau
Énergie par an                6 700 MWh       15 450 MWh
Terres pour 15 450 MWh/an      16,58 ha             0 ha
```

L’implantation des îlots sur le lac épargne donc **16,58 ha de terres cultivables**.

> [!PIEGE]
> Retrancher les 12 ha du lac à la surface terrestre calculée donnerait un écart d’emprise totale. La question porte sur les terres cultivables épargnées.

### Q1.5

> [!INDICATION]
> Pour chaque ligne du DR3, traduire le commentaire en avantage, désavantage ou neutralité. Reprendre la surface calculée pour justifier le critère agricole.

#### Solution

**DR3 — Évaluation des deux implantations**. Le signe $+$ indique un effet favorable, le signe $-$ un effet défavorable et $0$ un effet neutre dans la grille.

```text
Critère                    Flottant  Au sol
-------------------------  --------  ------
Température et production     +        −
Surfaces cultivables          +        −
Faune et flore                0        0
Impact visuel                 +        −
Maintenance                   −        +
```

**Commentaire sur les surfaces cultivables.** À production identique de 15 450 MWh par an, les îlots occupent le plan d’eau et préservent les 16,58 ha de terres nécessaires au sol.

L’eau limite l’échauffement des cellules et améliore leur production à éclairement égal. Les îlots dépassent l’eau de 44 cm au plus, ce qui les rend plus discrets que les grands panneaux au sol inclinés à 30°. Les nuisances pour la faune et la flore sont limitées et compensées dans les deux cas, notamment par des haies et des nichoirs. L’accès par des passerelles flottantes en milieu humide complique cependant les interventions.

**Le parc flottant est le moins impactant selon cette grille.** Il présente trois avantages, un critère neutre et un inconvénient lié à la maintenance.

### Q1.6

> [!INDICATION]
> Donner deux comparaisons chiffrées en précisant pour chacune l’alternative au projet. Quelle précaution faut-il garder en interprétant le DT1 ?

#### Solution

**Le projet réduit les émissions de fonctionnement et préserve les terres cultivables.** Pour 15 450 MWh par an, les 572,2 t éq. CO₂ évitées par rapport au mix du DT1 dépassent l’objectif de réduction de 12 t éq. CO₂ par an fixé dans le DT3. Face à une centrale au sol comparable, il épargne près de 16,6 ha. Le recouvrement limité du lac maintient une zone éclairée. Ces résultats concernent les impacts étudiés et ne constituent pas un bilan du cycle de vie complet.

> [!METHODE]
> Une conclusion environnementale est vérifiable lorsqu’elle donne l’indicateur, la référence de comparaison et la période. Pour élargir le bilan à la fabrication, au transport et à la fin de vie, il faudrait d’autres données.

## Partie 2 — Comment optimiser la production d’énergie électrique dans l’espace disponible du plan d’eau ?

On passe de la puissance crête installée à l’énergie produite sur une année. Le dernier calcul permet d’arbitrer entre la production d’une rangée et la place qu’elle occupe.

**Rappel de cours.** Le watt-crête (Wc) mesure une puissance dans des conditions d’essai de référence. Le kilowattheure (kWh) mesure une énergie. À puissance constante, l’énergie est le produit de la puissance par la durée. Une simulation solaire tient compte des variations de l’ensoleillement au cours de l’année.

### Q2.1

> [!INDICATION]
> Dans le DT5, identifier la colonne de la référence exacte et la ligne correspondant à la puissance nominale. Conserver le nombre de panneaux de la présentation.

#### Solution

Le DT5 donne une puissance crête unitaire de 425 Wc pour la référence SPR-MAX3-425. Avec les 34 000 panneaux installés,

$$
\begin{aligned}
P_c &= N P_{\mathrm{module}} \\
&= 34\,000 \times 425\ \mathrm{Wc} \\
&= 14{,}45\ \mathrm{MWc}
\end{aligned}
$$

**La puissance crête installée atteint 14,45 MWc**, soit 1,45 MWc de plus que les 13 MWc annoncés.

> [!PIEGE]
> La fiche donne déjà la puissance électrique du module. Multiplier cette valeur par le rendement appliquerait la conversion solaire une seconde fois.

### Q2.2

> [!INDICATION]
> Quelle information du DT4 porte directement sur l’échéance demandée ? Sur quelle puissance initiale doit-elle s’appliquer ?

#### Solution

Le DT4 garantit au minimum 92 % de la puissance initiale à 25 ans. La puissance garantie est donc

$$
\begin{aligned}
P_{C25} &= 0{,}92 P_c \\
&= 0{,}92 \times 14{,}45\ \mathrm{MWc} \\
&= 13{,}294\ \mathrm{MWc}
\end{aligned}
$$

**Les 13,294 MWc garantis à 25 ans respectent l’exigence du DT3**, avec une marge de 294 kWc sur le seuil de 13 MWc.

La garantie à 25 ans permet de répondre directement. La dégradation annuelle maximale indiquée à côté ne doit pas être déduite une deuxième fois.

### Q2.3

> [!INDICATION]
> Sur le schéma de jour, identifier l’origine de l’électricité et le réseau qui la reçoit. Suivre le trait de liaison à la sortie de chaque bloc, y compris lorsqu’il change de ligne.

#### Solution

De jour, le parc injecte de l’énergie sur le réseau. Le **DR4** se complète dans le sens de cette injection.

**Chaîne de panneaux → onduleur → transformateur 400 V/20 kV → poste de livraison → réseau de distribution 20 kV.**

À la sortie des panneaux, puis à l’entrée et à la sortie de l’onduleur, du transformateur et du poste de livraison, les flèches pointent vers la droite. La dernière flèche descend dans le bloc du réseau. La nuit, le réseau alimente les auxiliaires par le poste de livraison.

Le trait qui sort de l’onduleur revient vers la gauche de la feuille sous les deux premiers blocs avant de rejoindre l’entrée gauche du transformateur.

### Q2.4

> [!INDICATION]
> Séparer les deux questions que pose chaque étiquette. Le courant change-t-il de sens périodiquement ? À quel endroit la tension change-t-elle de domaine ?

#### Solution

Les trois étiquettes du **DR4** s’inscrivent dans l’ordre du trajet de l’énergie.

- **DC BT** entre les panneaux et l’onduleur, en courant continu basse tension.
- **AC BT** entre l’onduleur et le transformateur, en courant alternatif basse tension à 400 V sur le schéma.
- **AC HTA** à la sortie du transformateur, au poste de livraison puis jusqu’au réseau, en courant alternatif à 20 kV.

**L’onduleur convertit le courant continu des panneaux en courant alternatif synchronisé avec le réseau.** Le transformateur élève ensuite la tension à 20 kV.

### Q2.5

> [!INDICATION]
> Chercher le type des cellules dans les caractéristiques mécaniques du DT5. Déterminer ensuite pour quel ensemble de modules la simulation est demandée.

#### Solution

La simulation concerne une rangée de vingt modules SPR-MAX3-425, installés sans intégration à un bâtiment.

$$
\begin{aligned}
P_{\text{rangée}} &= N_{\text{rangée}}P_{\mathrm{module}} \\
&= 20 \times 425\ \mathrm{Wc} \\
&= 8{,}5\ \mathrm{kWc}
\end{aligned}
$$

**DR5 — Paramètres à saisir dans PVGIS**

```text
Paramètre          Choix ou valeur
-----------------  -----------------------
Technologie (DT5)  Silicium monocristallin
Montage            À l’air libre
Puissance crête    8,5 kWc
Inclinaison        11°
Azimut             15°
```

Les deux cases à cocher sont **silicium monocristallin** et **à l’air libre**.

Les flotteurs laissent circuler l’air autour des panneaux. L’inclinaison se mesure par rapport à l’horizontale et l’azimut décrit l’orientation dans le plan horizontal.

### Q2.6

> [!INDICATION]
> Examiner la définition et l’unité de chaque colonne du DT8. Laquelle décrit l’électricité produite par le système complet ?

#### Solution

Pour les vingt panneaux inclinés à 11°, la ligne « Total » de la colonne $E_m$ du DT8 donne la valeur à reporter dans le DR6.

$$
\boxed{E_{\mathrm{an}}=10\,002{,}5\ \mathrm{kWh}}
$$

Les douze valeurs mensuelles affichées totalisent 11 967,5 kWh. Pour la comparaison demandée, on conserve le total annuel imprimé.

> [!PIEGE]
> La colonne d’irradiation est exprimée en kWh par mètre carré. La colonne de dispersion décrit les variations d’une année à l’autre. Aucune de ces deux colonnes ne mesure la production de la rangée.

### Q2.7

> [!INDICATION]
> Comparer l’unité inscrite sous la cote de la figure 4 avec celle demandée pour le dénominateur du rapport.

> [!INDICATION]
> Sur une largeur disponible donnée, le nombre de rangées varie en sens inverse du pas. Construire le quotient qui en tient compte.

#### Solution

La figure 4 mesure le pas $D_p$ entre les bords de deux rangées successives, du même côté de chaque panneau. Les valeurs du DR6 sont donc 158 cm, 205 cm et 251 cm. On les convertit en mètres pour calculer le rapport

$$
R_A=\frac{E_{\mathrm{an}}}{D_p}
$$

À 11°, on obtient par exemple

$$
R_A(11^\circ)=\frac{10\,002{,}5}{1{,}58}\ \mathrm{kWh\,m^{-1}}
$$

Les deux autres colonnes se calculent de la même façon.

$$
\begin{aligned}
R_A(22^\circ) &= \frac{12\,673}{2{,}05}\ \mathrm{kWh\,m^{-1}} \\
R_A(35^\circ) &= \frac{13\,053}{2{,}51}\ \mathrm{kWh\,m^{-1}}
\end{aligned}
$$

**DR6 — Production annuelle d’une rangée de 20 panneaux**

```text
Inclinaison  Pas (m)  Énergie (kWh)  RA (kWh/m)
-----------  -------  -------------  ----------
        11°     1,58       10 002,5     6 330,7
        22°     2,05         12 673     6 182,0
        35°     2,51         13 053     5 200,4
```

> [!METHODE]
> Vérifier le quotient par le produit inverse. Une énergie annuelle par mètre multipliée par le pas en mètres doit rendre l’énergie annuelle d’une rangée.

### Q2.8

> [!INDICATION]
> Comparer le classement obtenu avec la colonne d’énergie et celui obtenu avec le rapport. Quel classement correspond à une largeur de lac imposée ?

#### Solution

Une rangée isolée produit davantage à 35°, mais l’ombre qu’elle porte impose d’espacer les rangées. Une faible inclinaison limite cet ombrage et permet de placer davantage de rangées sur la même largeur de lac. **À surface disponible fixée, le meilleur des trois couples étudiés est donc 11° et 1,58 m**, avec la plus forte production annuelle par mètre, à pertes de conversion comparables.

Pour une bande de largeur $B$ perpendiculaire aux rangées, le nombre de rangées est voisin de $B/D_p$ si l’on néglige les bords. Leur énergie annuelle s’estime alors par

$$
\begin{aligned}
E_{\mathrm{bande}} &\simeq \frac{B}{D_p}E_{\mathrm{an}} \\
&\simeq B R_A
\end{aligned}
$$

Le gain par mètre du premier réglage par rapport au deuxième est d’environ 2,4 %. Ce raisonnement tient pour des rangées de même longueur et pour les trois configurations proposées.

## Partie 3 — Comment maintenir des modules photovoltaïques en surface d’un plan d’eau en toute sécurité et en minimisant les impacts environnementaux ?

Le DT10 sert à étudier le passage de la lumière à travers la centrale. La figure 5 sert ensuite à calculer la surface qui déplace de l’eau lorsque le flotteur s’enfonce.

**Rappel de cours.** La poussée d’Archimède est verticale, dirigée vers le haut et égale au poids du volume de fluide déplacé. Pour une partie immergée de section horizontale constante, ce volume est le produit de la section par la profondeur d’immersion.

### Q3.1

> [!INDICATION]
> Sur chaque dessin du DT9, suivre le chemin du poids du panneau jusqu’au support final. Dans le cas suspendu, poursuivre le trajet de part et d’autre des câbles.

#### Solution

Les éléments en gras complètent le **DR7**. Chaque suite décrit le chemin de la charge des panneaux jusqu’à leur appui, d’après le DT9.

- Solution 1, sur flotteurs — Panneaux → fixations → flotteurs → plan d’eau.
- Solution 2, sur pilotis — Panneaux → fixations → plancher → **pilotis** → **fond de l’étang**.
- Solution 3, suspendue — Panneaux → fixations → **plancher** → câbles → **piliers** → rives gauche et droite.

### Q3.2

> [!INDICATION]
> Tracer mentalement le pourtour du rectangle noir du DT10. Repérer les parties hachurées qui laissent la lumière atteindre l’eau.

> [!INDICATION]
> Compter séparément les ajours centraux et les petites bandes latérales. Faire tout le calcul dans une unité d’aire unique avant de multiplier par l’effectif.

#### Solution

Le rectangle du DT10 a une longueur de 1 812 mm. Sa largeur est la somme des deux cotes de 1 046 mm et 758 mm. En convertissant les longueurs en mètres, on obtient

$$
\begin{aligned}
S &= L(l_1+l_2) \\
&= 1{,}812(1{,}046+0{,}758)\ \mathrm{m^2} \\
&= 3{,}268848\ \mathrm{m^2}
\end{aligned}
$$

Deux ouvertures de surface $S_1$ et quatre de surface $S_2$ laissent passer la lumière. La surface masquée par un ensemble est donc

$$
\begin{aligned}
S_m &= S-2S_1-4S_2 \\
&= (3{,}268848-2 \times 0{,}063248-4 \times 0{,}035140)\ \mathrm{m^2} \\
&= 3{,}001792\ \mathrm{m^2}
\end{aligned}
$$

Pour la centrale entière,

$$
\begin{aligned}
S_{mt} &= N S_m \\
&= 34\,000 \times 3{,}001792\ \mathrm{m^2} \\
&\simeq 102\,000\ \mathrm{m^2}
\end{aligned}
$$

**Un module masque environ 3,00 m² et l’ensemble du parc environ 10,2 ha.**

La différence entre 12 ha d’emprise des îlots et 10,2 ha de masque n’est pas contradictoire. Les ouvertures et les espaces libres à l’intérieur des îlots laissent passer de la lumière.

> [!PIEGE]
> Lorsqu’une longueur est divisée par mille pour passer des millimètres aux mètres, une surface exprimée en millimètres carrés doit être divisée par un million.

### Q3.3

> [!INDICATION]
> Imaginer la surface de l’eau sous le panneau puis en plein soleil. Comparer l’énergie reçue et la facilité avec laquelle la vapeur d’eau peut s’éloigner.

#### Solution

Les panneaux ombragent une partie du lac. Les flotteurs blancs réfléchissent une partie du rayonnement solaire et limitent l’apport de chaleur à l’eau. Sous la structure, le vent renouvelle moins l’air humide au contact de l’eau. **La réduction de la surface exposée, de l’échauffement et du renouvellement de l’air freine l’évaporation.**

Quand le vent chasse l’air chargé de vapeur d’eau, il le remplace par un air plus sec qui favorise l’évaporation. Les flotteurs atténuent ce phénomène.

### Q3.4

> [!INDICATION]
> Décomposer la zone blanche en figures simples. Que forment ensemble les deux extrémités arrondies ?

#### Solution

L’ouverture centrale de la figure 5 est constituée d’un rectangle de dimensions $a$ et $d$ et de deux demi-disques qui forment un disque de diamètre $d$. La surface d’appui grisée vaut

$$
\begin{aligned}
S_a &= Ll-ad-\frac{\pi d^2}{4} \\
&= \left(1{,}890 \times 0{,}980-0{,}631 \times 0{,}315-\frac{\pi \times 0{,}315^2}{4}\right)\mathrm{m^2} \\
&\simeq 1{,}5755\ \mathrm{m^2}
\end{aligned}
$$

**La surface d’appui est d’environ 1,58 m².**

> [!PIEGE]
> La cote de 631 mm décrit la partie droite de l’ouverture. Le diamètre des bouts arrondis est de 315 mm. Utiliser ce diamètre à la place du rayon dans la formule de l’aire d’un disque quadruplerait le terme circulaire.

### Q3.5

> [!INDICATION]
> Isoler l’ensemble portant le panneau. Écrire les intensités des deux forces verticales qui agissent sur lui à l’équilibre.

> [!INDICATION]
> Exprimer le volume déplacé avec la surface prescrite dans la question. Simplifier l’équation avant de remplacer les grandeurs par leurs valeurs.

#### Solution

On prend la surface d’appui imposée de **1,60 m²** pour $S_a$. Le volume d’eau déplacé vaut $S_a h_i$. L’eau a une masse volumique de 1 000 kg/m³ et l’ensemble chargé a une masse de 34,4 kg. À l’équilibre, la poussée d’Archimède compense le poids de l’ensemble.

$$
\begin{aligned}
\rho S_a h_i g &= mg \\
h_i &= \frac{m}{\rho S_a} \\
&= \frac{34{,}4}{1\,000 \times 1{,}60}\ \mathrm{m} \\
&= 0{,}0215\ \mathrm{m}
\end{aligned}
$$

$$
\boxed{h_i=21{,}5\ \mathrm{mm}}
$$

On peut vérifier le résultat en calculant le volume déplacé.

$$
\begin{aligned}
V_{\text{immergé}} &= S_a h_i \\
&= 1{,}60 \times 0{,}0215\ \mathrm{m^3} \\
&= 0{,}0344\ \mathrm{m^3}
\end{aligned}
$$

Ce sont 34,4 litres d’eau, dont la masse est exactement celle de l’ensemble étudié.

### Q3.6

> [!INDICATION]
> Comparer l’enfoncement nécessaire à l’équilibre avec la hauteur disponible sur la figure 6. Quelle partie du flotteur dépasse encore de l’eau ?

#### Solution

Le flotteur a une épaisseur de 150 mm (figure 6). Sa hauteur émergée vaut

$$
\begin{aligned}
h_{\text{émergée}} &= e-h_i \\
&= (150-21{,}5)\ \mathrm{mm} \\
&= 128{,}5\ \mathrm{mm}
\end{aligned}
$$

**La structure flotte sous la charge étudiée.** La poussée de l’eau équilibre déjà le poids lorsque seule une faible partie de l’épaisseur du flotteur est immergée.

> [!METHODE]
> Un calcul de flottaison statique permet de tester l’équilibre sous la masse indiquée. Pour conclure sur la dérive au vent, il faut examiner les efforts horizontaux et les ancrages.

## Partie 4 — Comment stabiliser la position de la centrale sur le lac, éviter sa dérive ?

L’étude porte sur l’îlot sud et sur le vent dominant de nord-ouest. Il faut passer de la vitesse mesurée à une force sur l’îlot, puis à un nombre d’ancrages.

**Rappel de cours.** La composante d’une force sur un axe vaut son intensité multipliée par le cosinus de l’angle avec cet axe. Seules les composantes suivant la direction de l’effort à reprendre s’additionnent pour le dimensionnement demandé.

### Q4.1

> [!INDICATION]
> Dans la fiche de Palaminy, distinguer les valeurs extrêmes de la vitesse moyenne sur dix minutes. Examiner la dernière colonne.

#### Solution

La ligne « La rafale maximale de vent » de la fiche de Palaminy (DT11) donne le record de décembre 2011.

$$
\boxed{V_{\max}=33{,}7\ \mathrm{m\,s^{-1}}}
$$

### Q4.2

> [!INDICATION]
> Placer la rafale retenue entre deux graduations de l’axe des vitesses. Rejoindre la courbe d’essai, puis l’axe des forces.

#### Solution

Sur le DT12, la verticale issue de l’abscisse 33,7 m/s coupe la courbe entre les niveaux 200 et 225 kN. La lecture de l’ordonnée donne, pour l’îlot sud soumis au vent de nord-ouest,

$$
\boxed{F_v\simeq 214\ \mathrm{kN}}
$$

> [!METHODE]
> Pour une lecture graphique, indiquer l’unité de l’axe et éviter de donner davantage de chiffres que ne le permet le quadrillage.

### Q4.3

> [!INDICATION]
> Repérer les deux lignes qui encadrent la mesure d’essai en N·m. Quel palier permet de retenir une résistance prudente à partir du tableau ?

#### Solution

Dans le tableau du L5K-200 du DT13, le couple moyen mesuré de 6 700 N·m se situe entre 6 404 et 7 294 N·m. La capacité indiquée augmente avec le couple de vissage. On retient **le palier immédiatement inférieur, soit 6 404 N·m**, pour ne pas surestimer la résistance du pieu.

### Q4.4

> [!INDICATION]
> Un filin tendu cherche-t-il à enfoncer le pieu ou à l’extraire ? Suivre la ligne choisie en Q4.3 jusqu’à la colonne en kN adaptée.

#### Solution

Pour ce palier, la colonne « Capacité en tension » du DT13 donne la résistance à l’arrachement.

$$
\boxed{T_{A,\mathrm{L5K}}=47{,}3\ \mathrm{kN}}
$$

La valeur de 94,5 kN sur la même ligne correspond à la compression.

La remarque sous le tableau du DT13 précise que les capacités annoncées incluent déjà un facteur de sécurité vis-à-vis de la rupture. On emploie directement la valeur donnée pour la charge de service.

### Q4.5

> [!INDICATION]
> Projeter la tension d’un pieu sur la direction du vent. L’angle de la figure 7 est mesuré par rapport à l’horizontale.

> [!INDICATION]
> Écrire la condition de résistance pour un nombre entier de pieux, puis tester les deux entiers encadrant le quotient.

#### Solution

L’axe du pieu fait un angle de 12° avec l’horizontale. Chaque pieu mobilise horizontalement

$$
\begin{aligned}
T_{H,\mathrm{L5K}} &= T_{A,\mathrm{L5K}}\cos 12^\circ \\
&= 47{,}3\cos 12^\circ\ \mathrm{kN} \\
&\simeq 46{,}3\ \mathrm{kN}
\end{aligned}
$$

Le nombre de pieux doit vérifier $nT_{H,\mathrm{L5K}}\geq F_v$. Avec la valeur arrondie,

$$
\begin{aligned}
\frac{F_v}{T_{H,\mathrm{L5K}}} &\simeq \frac{214}{46{,}3} \\
&\simeq 4{,}62
\end{aligned}
$$

Quatre pieux reprennent environ 185 kN et cinq environ 231 kN. **Il faut donc au minimum cinq pieux pour l’îlot sud dans la direction étudiée.**

Le choix est stable sur toute la plage de lecture de Q4.2. Quatre pieux reprennent moins que la borne basse de 200 kN et cinq dépassent aussi la borne haute de 225 kN.

> [!PIEGE]
> Le nombre de pieux trouvé concerne la direction et l’îlot étudiés. Il ne fournit pas à lui seul le nombre total d’ancrages du parc pour tous les vents.

## Partie 5 — Comment structurer le réseau de communication ?

On suit d’abord le message destiné au logiciel de supervision, puis on identifie les équipements du site sur la figure 8.

**Rappel de cours.** Une adresse IPv4 comporte 32 bits. Le préfixe indique combien de bits, en partant de la gauche, désignent le réseau. Dans le sous-réseau de l’exercice, deux combinaisons de la partie hôte sont réservées, celle dont tous les bits valent 0 et celle dont tous les bits valent 1.

### Q5.1

> [!INDICATION]
> Dans le DT7, suivre le message qui arrive au logiciel SCADA. Quel terme du libellé renseigne sur la nature des données ?

#### Solution

Le message 2 du DT7 va de la centrale au logiciel de supervision SCADA. Il transporte **un flux d’informations numériques**, notamment les données de production destinées à l’exploitant.

### Q5.2

> [!INDICATION]
> S’appuyer sur le préfixe de la station météo. Combien de bits restent disponibles pour les équipements du réseau local ?

> [!INDICATION]
> Déterminer les bornes de la plage puis exclure les adresses réservées et celles déjà visibles sur le dessin.

#### Solution

La station météo a l’adresse 172.16.64.6/27. Le masque 255.255.255.224 délimite ici le sous-réseau 172.16.64.0/27, dont les adresses d’hôtes vont de 172.16.64.1 à 172.16.64.30.

Le préfixe /27 laisse cinq bits pour la partie hôte. Le dernier octet du masque commence par trois bits à 1, de poids 128, 64 et 32. La somme donne 224. Il existe $2^5$ combinaisons, soit 32 adresses, dont 30 utilisables par des hôtes. La première adresse désigne le réseau, la dernière, 172.16.64.31, sert à la diffusion.

On peut proposer **172.16.64.5/27** pour la caméra 2, sous réserve que l’adresse soit libre. Elle est distincte de celles du serveur DNS, de la station et du routeur indiquées sur la figure 8.

> [!PIEGE]
> La figure ne précise pas l’adresse de la caméra 1. Une proposition d’adresse pour la caméra 2 doit donc rester conditionnée à sa disponibilité.

### Q5.3

> [!INDICATION]
> Repérer les clients explicitement nommés dans le texte de la figure 8. Quelle fonction le routeur assure-t-il entre les deux côtés du dessin ?

#### Solution

La figure 8 montre **trois clients**, les deux caméras et la station météo. En comptant aussi le serveur DNS, on obtient quatre équipements terminaux. Le routeur assure la liaison entre les réseaux.

- Le **LAN** est le réseau local Ethernet du site. Il relie les équipements pour collecter et consulter les données sur place.
- Le **WAN** est le réseau étendu, côté Internet. Il permet de consulter les informations du parc depuis l’extérieur.

## Enseignement spécifique — Énergies et environnement — 1 h 30, 8 points

## Partie A — Quelle quantité d’énergie peut produire la centrale photovoltaïque flottante ?

La centrale terrestre de référence est inclinée à 38°. Les deux simulations flottantes conservent une inclinaison de 11°. Pour isoler l’effet de la température, on compare donc les deux simulations flottantes entre elles.

**Rappel de cours.** Une production spécifique en kWh/kWc exprime l’énergie obtenue pour une unité de puissance crête installée. Le coefficient de température est une variation relative par degré. Son signe et le signe de la variation de température interviennent tous deux dans le calcul.

### QA.1

> [!INDICATION]
> Repartir des données figurant au début de la partie A. Calculer en watts-crête, puis exprimer la puissance dans l’unité compatible avec le DRS1.

#### Solution

Pour les 30 590 panneaux de 425 Wc de cette étude,

$$
\begin{aligned}
P_{\mathrm{centrale}} &= N P_{\mathrm{module}} \\
&= 30\,590 \times 425\ \mathrm{Wc} \\
&= 13\,000\,750\ \mathrm{Wc}
\end{aligned}
$$

On retient **13 MWc, soit 13 000 kWc**, pour les estimations annuelles.

La puissance exacte est de 13 000,75 kWc. L’arrondi à 13 000 kWc modifie les estimations de moins de 0,006 %. On conserve le même arrondi pour toutes les installations afin de comparer à puissance identique.

### QA.2

> [!INDICATION]
> Dans le DRS1, quelle colonne concerne le parc au sol ? Lire la production annuelle pour l’unité de puissance installée, puis passer à la centrale entière.

#### Solution

Le DRS1 de l’énoncé donne, pour l’installation terrestre inclinée à 38°, une production annuelle spécifique $e_T$ de 1 334,4 kWh par kWc installé. On obtient

$$
\begin{aligned}
E_{CT} &= P_{\mathrm{centrale}}e_T \\
&= 13\,000 \times 1\,334{,}4\ \mathrm{kWh}
\end{aligned}
$$

$$
\boxed{E_{CT}=17\,347\,200\ \mathrm{kWh}\ \text{sur un an}}
$$

> [!METHODE]
> Pour contrôler le calcul, faire disparaître les kWc dans le produit des unités. Le tableau donne déjà une énergie annuelle par kWc, il serait incorrect de multiplier une seconde fois par une durée.

### QA.3

> [!INDICATION]
> Dans le DTS2, distinguer les coefficients associés à la puissance, à la tension et au courant. Appliquer la relation du DTS1 à la grandeur qui détermine l’énergie produite.

> [!INDICATION]
> Écrire la température finale moins la température initiale avec son signe. Utiliser une ligne déjà remplie de la dernière colonne pour vérifier le sens de la correction.

#### Solution

Pour la puissance maximale, le DTS2 indique un coefficient de température de $-0{,}27\,\%$ par degré Celsius. Dans la formule du DTS1, $c=-0{,}27$ est la valeur du coefficient exprimée en pourcentage et $\Delta\theta=-2{,}5\ ^\circ\mathrm{C}$ la variation de température d’avril à novembre. Le facteur multiplicatif vaut

$$
\begin{aligned}
k &= 1+\frac{c}{100}\Delta\theta \\
&= 1+\frac{-0{,}27}{100} \times (-2{,}5) \\
&= 1{,}00675
\end{aligned}
$$

Ce facteur s’applique à la production mensuelle du parc flottant à 11°. Les quatre autres mois restent inchangés. Pour avril, par exemple,

$$
\begin{aligned}
e_{\mathrm{FR,avril}} &= k e_{\mathrm{F,avril}} \\
&= 1{,}00675 \times 122{,}7\ \mathrm{kWh/kWc} \\
&\simeq 123{,}5\ \mathrm{kWh/kWc}
\end{aligned}
$$

**DRS1 — Énergie mensuelle en kWh pour 1 kWc installé**

```text
Mois       Sol à 38°  Flottant à 11°  Refroidi à 11°
---------  ---------  --------------  --------------
Janvier         75,7            52,7            52,7
Février         89,2            69,6            69,6
Mars           118,9           104,5           104,5
Avril          125,4           122,7           123,5
Mai            125,0           131,6           132,5
Juin           136,7           137,8           138,7
Juillet        131,4           141,1           142,1
Août           135,5           133,5           134,4
Septembre      124,6           113,5           114,3
Octobre        109,2            88,1            88,7
Novembre        84,1            60,2            60,6
Décembre        78,8            52,1            52,1
---------  ---------  --------------  --------------
Total        1 334,5         1 207,4         1 213,7
```

Les trois cases d’avril, mai et juin valent respectivement **123,5 kWh, 132,5 kWh et 138,7 kWh** pour 1 kWc.

Les totaux imprimés du DRS1 de l’énoncé (1 334,4 et 1 207,5) diffèrent chacun de 0,1 kWh/kWc des sommes des mois affichés.

À titre de contrôle, juillet donne

$$
\begin{aligned}
e_{\mathrm{FR,juillet}} &= 141{,}1 \times 1{,}00675\ \mathrm{kWh/kWc} \\
&\simeq 142{,}1\ \mathrm{kWh/kWc}
\end{aligned}
$$

On retrouve la valeur déjà inscrite dans le DRS1. Le gain de 0,675 % s’applique aux huit mois concernés.

> [!PIEGE]
> L’écart de température est négatif lors du refroidissement. Avec un coefficient de puissance négatif, le produit des deux variations est positif. Une baisse de production dans la colonne corrigée doit conduire à vérifier les signes.

### QA.4

> [!INDICATION]
> Additionner tous les mois de la colonne refroidie, y compris les mois sans correction. Quelle opération permet ensuite de passer du tableau au parc ?

#### Solution

La somme des douze valeurs de la dernière colonne du DRS1 complété donne une production annuelle spécifique $e_{\mathrm{FR}}$ de 1 213,7 kWh/kWc. Pour la centrale flottante refroidie,

$$
\begin{aligned}
E_{CFR} &= P_{\mathrm{centrale}} e_{\mathrm{FR}} \\
&= 13\,000 \times 1\,213{,}7\ \mathrm{kWh}
\end{aligned}
$$

$$
\boxed{E_{CFR}=15\,778\,100\ \mathrm{kWh}\ \text{sur un an}}
$$

Autre vérification possible avec les sommes mensuelles. La production flottante d’avril à novembre, avant correction, est de 928,5 kWh/kWc. Les quatre autres mois représentent 278,9 kWh/kWc. On retrouve le résultat en appliquant le facteur seulement à la première somme.

$$
e_{\mathrm{FR}}\simeq(278{,}9+928{,}5 \times 1{,}00675)\ \mathrm{kWh/kWc}
$$

L’arrondi au dixième donne bien 1 213,7 kWh/kWc.

### QA.5

> [!INDICATION]
> Dans chacun des deux rapports, quelle centrale sert de référence ? Placer son énergie au dénominateur dans les deux calculs.

> [!INDICATION]
> Les puissances crête installées sont identiques. Quelle simplification peut-on faire pour contrôler les résultats avec le DRS1 seul ?

#### Solution

On conserve la référence terrestre de QA.2 et on compare les deux colonnes flottantes sur la base de leurs sommes mensuelles. Sans refroidissement,

$$
\begin{aligned}
E_{CF} &= P_{\mathrm{centrale}} e_F \\
&= 13\,000 \times 1\,207{,}4\ \mathrm{kWh} \\
&= 15\,696\,200\ \mathrm{kWh}
\end{aligned}
$$

La référence commune aux deux rapports est la production terrestre.

$$
\begin{aligned}
R_{FT} &= \frac{E_{CF}}{E_{CT}} \\
&= \frac{15\,696\,200}{17\,347\,200} \\
&\simeq 90{,}48\,\%
\end{aligned}
$$

$$
\begin{aligned}
R_{FRT} &= \frac{E_{CFR}}{E_{CT}} \\
&= \frac{15\,778\,100}{17\,347\,200} \\
&\simeq 90{,}95\,\%
\end{aligned}
$$

**Le refroidissement fait passer la production de 90,48 % à 90,95 % de la référence terrestre.**

Le calcul sur les productions spécifiques donne les mêmes rapports puisque la puissance commune se simplifie.

$$
\frac{P_{\mathrm{centrale}}e_F}{P_{\mathrm{centrale}}e_T}=\frac{e_F}{e_T}
$$

Si l’on reprend directement le total imprimé de 1 207,5 kWh/kWc au lieu d’additionner les mois, on trouve 15 697 500 kWh et 90,49 % sans refroidissement. Le choix du total explique ce dernier centième d’écart.

### QA.6

> [!INDICATION]
> Quelle différence d’énergies mesure uniquement l’effet du refroidissement ? La ramener à la consommation d’un foyer sur la même période.

#### Solution

La différence entre les deux productions flottantes mesure le gain annuel dû au refroidissement.

$$
\begin{aligned}
\Delta E &= E_{CFR}-E_{CF} \\
&= (15\,778\,100-15\,696\,200)\ \mathrm{kWh} \\
&= 81\,900\ \mathrm{kWh}
\end{aligned}
$$

On divise ce gain par la consommation annuelle moyenne d’un foyer, soit 4 679 kWh.

$$
\begin{aligned}
N_{\mathrm{foyers}} &= \frac{\Delta E}{E_{\mathrm{foyer}}} \\
&= \frac{81\,900}{4\,679} \\
&\simeq 17{,}5
\end{aligned}
$$

Le gain couvre **la consommation annuelle complète de 17 foyers moyens** et environ la moitié de celle d’un dix-huitième.

Le contrôle par les entiers donne 79 543 kWh pour 17 foyers et 84 222 kWh pour 18. L’énergie supplémentaire est comprise entre ces deux consommations.

> [!METHODE]
> Distinguer un nombre équivalent de foyers et un nombre de consommations annuelles entièrement couvertes. Le premier peut être décimal. Le second conduit à garder l’entier inférieur.

### QA.7

> [!INDICATION]
> Séparer l’effet de l’implantation sur le lac et l’effet du refroidissement. Pour le second, choisir comme référence la production flottante avant refroidissement.

#### Solution

À puissance crête égale, la centrale flottante refroidie fournit environ 91 % de la production annuelle de la centrale terrestre. Elle valorise le plan d’eau, préserve les surfaces agricoles et reste discrète. Le refroidissement augmente la production flottante de

$$
\begin{aligned}
G &= \frac{\Delta E}{E_{CF}} \\
&= \frac{81\,900}{15\,696\,200} \\
&\simeq 0{,}52\,\%
\end{aligned}
$$

**Le gain de 81,9 MWh par an réduit en partie l’écart avec la centrale terrestre de référence, inclinée à 38°.** Il représente environ 0,47 point de pourcentage lorsqu’on rapporte les deux productions à cette référence.

> [!PIEGE]
> La différence entre deux pourcentages rapportés au même total s’exprime en points de pourcentage. Pour exprimer une augmentation relative, diviser l’énergie gagnée par l’énergie avant amélioration. Les deux valeurs n’ont donc pas le même dénominateur.

## Partie B — Quel type d’onduleur et quelle association choisir pour raccorder la centrale au réseau de distribution ?

Le dimensionnement se fait à trois échelles. La puissance fixe le nombre minimal de panneaux. La tension impose la taille d’une ligne. La répartition des lignes fixe enfin la puissance à prévoir par poste.

**Rappel de cours.** Dans une association en série, la même intensité traverse tous les éléments et les tensions s’ajoutent. Dans une association en parallèle, les branches ont la même tension et leurs intensités s’ajoutent. On utilise les valeurs du point de puissance maximale pour représenter un panneau en production.

### QB.1

> [!INDICATION]
> Mettre la puissance visée et celle du panneau dans la même unité. Comment arrondir un quotient non entier lorsqu’il faut au moins atteindre une puissance donnée ?

#### Solution

Le nombre minimal de panneaux pour atteindre 13 MWc est l’entier immédiatement supérieur au quotient de la puissance visée par la puissance unitaire.

$$
\begin{aligned}
N_{\min} &= \left\lceil\frac{P_{\text{visée}}}{P_{\mathrm{module}}}\right\rceil \\
&= \left\lceil\frac{13\,000\,000}{425}\right\rceil \\
&= 30\,589
\end{aligned}
$$

**Il faut au minimum 30 589 panneaux.** Avec 30 588 panneaux, il manquerait 100 Wc.

Le quotient non arrondi vaut environ 30 588,24. Avec l’effectif retenu, le calcul de contrôle donne

$$
30\,589 \times 425\ \mathrm{Wc}=13\,000\,325\ \mathrm{Wc}
$$

Ce léger excédent est la conséquence du choix d’un nombre entier de panneaux.

### QB.2

> [!INDICATION]
> La fiche donne plusieurs tensions. Laquelle correspond à un panneau qui débite au maximum de sa puissance ? Utiliser ensuite la règle d’association d’une ligne.

#### Solution

À puissance maximale, le panneau fournit 70,0 V (DTS2). Les tensions s’ajoutent en série.

$$
\begin{aligned}
n_s &= \frac{U_{\mathrm{ligne}}}{U_{\mathrm{module}}} \\
&= \frac{560}{70{,}0} \\
&= 8
\end{aligned}
$$

**Une ligne comporte huit panneaux en série.**

> [!PIEGE]
> À circuit ouvert, la tension est plus élevée mais l’intensité est nulle. Cette tension ne décrit pas le fonctionnement recherché ici.

### QB.3

> [!INDICATION]
> Repérer la consigne qui précède immédiatement la question. Grouper les panneaux par lignes entières de même taille.

#### Solution

Pour la suite, l’énoncé retient 30 592 panneaux afin de constituer des lignes complètes.

$$
\begin{aligned}
N_{\mathrm{lignes}} &= \frac{N}{n_s} \\
&= \frac{30\,592}{8}
\end{aligned}
$$

$$
\boxed{N_{\mathrm{lignes}}=3\,824}
$$

Le minimum de QB.1 ne permettait pas de former uniquement des groupes de huit. Les trois panneaux supplémentaires portent l’effectif au premier multiple de huit qui convient.

### QB.4

> [!INDICATION]
> Chercher le nombre de postes dans la mise en situation. Quelle information apporte le reste de la division entière du nombre de lignes par ce nombre de postes ?

> [!INDICATION]
> Donner à tous les postes le même nombre entier de lignes, puis distribuer les lignes restantes une par une.

#### Solution

La centrale comporte **sept postes de transformation**. La division entière donne

$$
3\,824=7 \times 546+2
$$

Chaque poste reçoit 546 lignes et deux postes reçoivent chacun une ligne supplémentaire. La puissance crête d’un poste comportant $n$ lignes vaut

$$
P_{\mathrm{poste}}=n\,n_s P_{\mathrm{module}}
$$

- **Cinq postes de 546 lignes** ont chacun une puissance de $546 \times 8 \times 425\ \mathrm{Wc}$, soit **1 856,4 kWc**.
- **Deux postes de 547 lignes** ont chacun une puissance de $547 \times 8 \times 425\ \mathrm{Wc}$, soit **1 859,8 kWc**.

La puissance maximale à prendre en compte par poste est donc **environ 1,86 MWc**.

Un poste ne peut pas recevoir une fraction de ligne. Avec cette répartition, l’écart entre les deux puissances est celui d’une seule ligne, soit 3,4 kWc. La somme doit rendre la puissance des 30 592 panneaux.

$$
\begin{aligned}
P_{\mathrm{total}} &= (5 \times 1\,856{,}4+2 \times 1\,859{,}8)\ \mathrm{kWc} \\
&=13\,001{,}6\ \mathrm{kWc}
\end{aligned}
$$

### QB.5

> [!INDICATION]
> Dans le catalogue du DTS3, rechercher la plus petite configuration dont la puissance couvre le poste le plus chargé.

#### Solution

La configuration à 16 onduleurs du DTS3 accepte 1 760 kWc, ce qui est insuffisant pour 1 859,8 kWc. La première configuration convenable est **le conteneur SUNSYS Shelter de 2 200 kWc équipé de 20 onduleurs**.

### QB.6

> [!INDICATION]
> Repérer la frontière entre l’entrée continue et la sortie alternative dans le DTS4. De quel côté se trouvent les panneaux ?

> [!INDICATION]
> Comparer les deux références à effectif d’onduleurs identique. Distinguer la capacité cumulée des appareils de celle de l’ensemble du conteneur.

#### Solution

Pour 20 onduleurs, la puissance photovoltaïque maximale cumulée en entrée vaut $P_{\mathrm{PV,max}}=20P_{\mathrm{PV,unitaire}}$. Les puissances d’entrée du DTS4 donnent les résultats suivants.

- Avec le **P66TL**, on dispose de $20 \times 80\ \mathrm{kW}$, soit **1 600 kW**.
- Avec le **P100TL**, on dispose de $20 \times 120\ \mathrm{kW}$, soit **2 400 kW**.

Le P66TL ne couvre pas la puissance crête de 1 859,8 kWc. **Le SUNSYS P100TL convient en puissance** et la tension de ligne de 560 V appartient à sa plage de suivi du point de puissance maximale, de 450 à 850 V. La limite de la configuration complète du DTS3 reste de 2 200 kWc.

Le poste le plus chargé représente environ 93 kWc par onduleur pour une répartition équilibrée. Cette moyenne confirme le choix en puissance. Le suivi du point de puissance maximale, appelé MPPT, adapte le fonctionnement des panneaux pour exploiter la puissance disponible.

> [!METHODE]
> Sur une fiche d’onduleur, distinguer la puissance photovoltaïque admissible à l’entrée et la puissance alternative à la sortie. Les limites en tension et en courant de chaque entrée doivent ensuite être vérifiées séparément.

## Partie C — Quelle est l’influence des câbles sur le bon fonctionnement des onduleurs ?

L’étude suit une liaison entre une boîte de jonction et un onduleur. Pour conserver les bonnes longueurs, dessiner le départ et le retour à côté du calcul.

**Rappel de cours.** Pour un conducteur de résistance $R$ parcouru par une intensité $I$, la loi d’Ohm donne $\Delta U=RI$. L’effet Joule dissipe une puissance $P_J=RI^2$. À section et température données, la résistance d’un câble est proportionnelle à sa longueur.

### QC.1

> [!INDICATION]
> Suivre l’intensité à travers une ligne, puis au point où les seize lignes se rejoignent. À quel endroit faut-il appliquer la loi des nœuds ?

#### Solution

Au point de puissance maximale, le courant de chaque panneau est de 6,07 A (DTS2). Ce courant est commun aux huit panneaux en série d’une ligne. Les courants des seize lignes en parallèle s’ajoutent dans la boîte de jonction.

$$
\begin{aligned}
I_J &= n_{\parallel} I_{\mathrm{module}} \\
&= 16 \times 6{,}07\ \mathrm{A}
\end{aligned}
$$

$$
\boxed{I_J=97{,}12\ \mathrm{A}}
$$

On peut contrôler l’ordre de grandeur avec la puissance de la boîte de jonction.

$$
\begin{aligned}
P_{\text{départ}} &= U_{\mathrm{ligne}} I_J \\
&=560 \times 97{,}12\ \mathrm{W} \\
&\simeq 54{,}39\ \mathrm{kW}
\end{aligned}
$$

Le produit du nombre de panneaux par leur puissance unitaire donne 54,4 kWc. Le très faible écart vient des arrondis de tension et de courant du DTS2.

### QC.2

> [!INDICATION]
> Identifier le mode de pose et la température ambiante de référence du DTS5. Parcourir la colonne des intensités admissibles par sections croissantes.

#### Solution

Pour une température ambiante de 70 °C, le facteur de correction du DTS5 est de 1,00. En pose à l’air libre, la section de 10 mm² admet 89 A, ce qui est insuffisant. La section suivante admet 120 A. **La section minimale préconisée d’après le courant admissible est de 16 mm².**

> [!PIEGE]
> Trois températures interviennent dans la fiche. L’air ambiant sert à corriger le courant admissible. La température de l’âme sert à choisir la résistance linéique. La température maximale admissible de l’âme est une limite du câble.

### QC.3

> [!INDICATION]
> Lire la résistance par unité de longueur dans la colonne adaptée à la température du conducteur. Dans quelle unité faut-il exprimer la longueur pour obtenir des ohms ?

> [!INDICATION]
> Pour l’instant, ne considérer que le conducteur demandé. Appliquer la loi d’Ohm après le calcul de sa résistance.

#### Solution

À 90 °C, le DTS5 donne une résistance linéique $r$ de 1,587 Ω/km pour 16 mm². La longueur d’un conducteur est de 0,050 km.

$$
\begin{aligned}
R_{50} &= rL \\
&= 1{,}587 \times 0{,}050\ \Omega \\
&= 0{,}07935\ \Omega
\end{aligned}
$$

Pour **un seul conducteur**, la loi d’Ohm donne

$$
\begin{aligned}
\Delta U_c &= R_{50} I_J \\
&= 0{,}07935 \times 97{,}12\ \mathrm{V} \\
&= 7{,}706472\ \mathrm{V}
\end{aligned}
$$

$$
\boxed{\Delta U_c\simeq 7{,}71\ \mathrm{V}}
$$

On peut aussi convertir la résistance linéique en 0,001587 Ω/m et conserver la longueur en mètres.

### QC.4

> [!INDICATION]
> Quel trajet complet le courant parcourt-il entre le départ et le retour ? Rapporter la chute totale à la tension disponible au départ.

#### Solution

Les deux conducteurs de 50 m forment l’aller et le retour. Leurs chutes de tension s’additionnent.

$$
\begin{aligned}
\Delta U_L &= 2\Delta U_c \\
&= 2 \times 7{,}706472\ \mathrm{V} \\
&\simeq 15{,}41\ \mathrm{V}
\end{aligned}
$$

Rapportée à la tension de départ de 560 V, la chute en pourcentage vaut

$$
\begin{aligned}
\delta_U &= \frac{\Delta U_L}{U_{\mathrm{ligne}}} \\
&= \frac{15{,}412944}{560} \\
&\simeq 2{,}75\,\%
\end{aligned}
$$

**La liaison fait perdre 15,41 V, soit environ 2,75 %.**

> [!METHODE]
> Garder la valeur non arrondie de la chute sur un câble avant de la doubler. Cette précaution évite qu’un arrondi intermédiaire modifie le dernier chiffre de la chute totale.

### QC.5

> [!INDICATION]
> Utiliser la résistance de la boucle complète dans la formule des pertes par effet Joule. Vérifier ensuite l’ordre de grandeur par la courbe de section correspondante du DTS5.

#### Solution

La puissance dissipée par effet Joule dans les deux conducteurs vaut

$$
\begin{aligned}
P_L &= 2R_{50}I_J^2 \\
&= 2 \times 0{,}07935 \times 97{,}12^2\ \mathrm{W} \\
&\simeq 1\,497\ \mathrm{W}
\end{aligned}
$$

**La perte est d’environ 1,50 kW.** L’abaque du DTS5 donne environ 15 W/m pour ce courant et cette section, soit 1 500 W sur 100 m de conducteur.

Un deuxième calcul est possible à partir de la puissance au départ et à l’arrivée. Le courant est commun aux deux câbles.

$$
\begin{aligned}
P_L &= U_{\mathrm{ligne}}I_J-U_{\text{entrée}}I_J \\
&= \Delta U_L I_J \\
&\simeq 15{,}41 \times 97{,}12\ \mathrm{W} \\
&\simeq 1{,}50\ \mathrm{kW}
\end{aligned}
$$

### QC.6

> [!INDICATION]
> Comparer la perte relative à la limite du sujet. Calculer ensuite la tension réellement reçue et la situer dans la plage de suivi du DTS4.

> [!INDICATION]
> Écrire le rapport entre puissance perdue et puissance de départ. Quelle grandeur commune disparaît ?

#### Solution

**La chute de 2,75 % est inférieure à la limite de 5 %.** Sur 560 V, la perte autorisée est de 28 V. Au point étudié, la tension à l’entrée de l’onduleur est

$$
\begin{aligned}
U_{\text{entrée}} &= U_{\mathrm{ligne}}-\Delta U_L \\
&\simeq (560-15{,}41)\ \mathrm{V} \\
&\simeq 544{,}6\ \mathrm{V}
\end{aligned}
$$

Cette tension appartient à la plage de 450 à 850 V du DTS4. Comme le courant est identique aux deux extrémités, la liaison dissipe aussi **2,75 % de la puissance de départ** à ce point de fonctionnement. Augmenter la section réduirait la résistance et les pertes.

En simplifiant le courant commun, on retrouve l’égalité des deux pertes relatives.

$$
\begin{aligned}
\frac{P_L}{P_{\text{départ}}} &= \frac{\Delta U_L I_J}{U_{\mathrm{ligne}} I_J} \\
&= \frac{\Delta U_L}{U_{\mathrm{ligne}}}
\end{aligned}
$$

Le rendement de cette liaison est donc d’environ 97,25 % au courant étudié. Si le courant est divisé par deux, la chute est divisée par deux et la puissance dissipée par quatre. Le pourcentage de perte annuelle dépend donc du profil de production.

> [!PIEGE]
> Le P100TL dispose de trois voies de suivi. Le DTS4 indique un courant maximal de 80 A par voie de suivi du point de puissance maximale et une section de raccordement en courant continu de 25 à 120 mm². Avec 97,12 A et une section de 16 mm², la liaison étudiée ne peut pas être raccordée directement à une seule voie du P100TL.

## Partie D — Comment identifier un défaut de production ?

Le DTS6 rapproche un épisode météorologique de quatre journées de production. Pour interpréter ces courbes, il faut distinguer une observation, une cause plausible et le moyen de la vérifier.

**Rappel de cours.** Un écart de puissance à un instant donné ne donne pas directement l’énergie perdue. Sur une courbe de puissance en fonction du temps, un déficit durable se traduit par une aire entre les deux courbes.

### QD.1

> [!INDICATION]
> Repérer avec les flèches de la légende la courbe issue des mesures. Comparer les deux tracés du 16 mars aux heures où la production attendue est forte, puis rapprocher l’observation de l’article.

#### Solution

Le 16 mars 2022, notamment vers midi, la production mesurée et mise à l’échelle passe nettement sous la prévision du DTS6. L’article signale une pluie de sable saharien. **Un dépôt de poussière sur les panneaux a pu réduire l’éclairement des cellules** et donc la puissance électrique produite.

### QD.2

> [!INDICATION]
> Comparer l’allure des courbes les 16, 17 et 18 mars. Quel événement aurait pu supprimer la cause proposée en QD.1 ?

#### Solution

Le 18 mars, les deux courbes se superposent presque. **Une pluie ayant rincé les panneaux ou un nettoyage manuel** a pu éliminer le dépôt et rétablir l’éclairement des cellules. Les courbes seules ne permettent pas de départager ces hypothèses.

Pour choisir entre les deux explications, on pourrait vérifier les précipitations de la station météo et le registre des opérations de maintenance.

### QD.3

> [!INDICATION]
> Décrire ce que peut faire l’exploitant entre le premier constat d’un écart et le retour à la normale. Comment vérifier l’efficacité de son intervention ?

#### Solution

**Comparer la production mesurée à la prévision permet de repérer rapidement une baisse anormale.** Un écart persistant justifie de contrôler les conditions météorologiques, l’état des panneaux et le fonctionnement de l’installation. L’exploitant peut ainsi intervenir pour limiter l’énergie perdue, puis vérifier sur les courbes le retour à la normale.

> [!METHODE]
> Une baisse en fin de journée peut être normale. Comparer les productions à la même heure pour des conditions d’ensoleillement comparables.

## Bilan

**Le choix du dénominateur change le diagnostic.** Une rangée à 35° fournit plus d’énergie sur l’année. Sur une largeur de lac fixée, les rangées à 11° utilisent mieux la place disponible. À puissance crête identique, l’avantage reste à la centrale terrestre pour la production annuelle. La centrale flottante permet en revanche de préserver les terres agricoles.

- **Que compare-t-on ?** En Q1.4, comparer les emprises pour 15 450 MWh par an. En QA.5, garder une référence terrestre commune.
- **Quelle surface intervient ?** Distinguer l’emprise, le masque solaire et la section qui intervient dans la poussée d’Archimède.
- **Comment arrondir ?** Choisir le palier prudent pour la résistance d’un pieu, l’entier supérieur pour un nombre de pieux et l’entier inférieur pour des consommations entièrement couvertes.
- **Où circule le courant ?** Repérer les modules en série, les lignes en parallèle et l’aller-retour du courant avant de calculer les pertes.
- **Que prouve la mesure ?** Distinguer une baisse de production observée d’une cause encore à confirmer.

**Pour s’entraîner**, reprendre Q3.5 avec une masse plus grande, puis QC.3 à QC.5 avec une liaison deux fois plus longue à courant fixé. Prévoir le sens de variation à partir de l’expression littérale avant de refaire les calculs.
