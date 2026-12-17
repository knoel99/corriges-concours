# ENS Rennes 2SEP — Biomécanique (SVSAPS 1) 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Trois exercices indépendants mobilisent successivement la conservation de l’énergie, l’équilibre d’un solide et le calcul d’un barycentre. Les calculs peuvent se faire à la main. Sur les deux heures, garder du temps pour relire les graduations des bras sur la page 3. La question de hauteur peut être traitée sans information sur la posture initiale si l’on écrit la grandeur effectivement calculable.

## Exercice 1

### 1) Échanges d’énergie

> [!INDICATION]
> Distinguer les instants où le perchiste accélère, où la perche est le plus fléchie et où le centre de masse est au plus haut.

#### Solution

Pendant l’élan, les muscles transforment de l’énergie chimique en travail mécanique. La vitesse augmente, ainsi que l’énergie cinétique du perchiste. À l’appel, le perchiste plante la perche, qui fléchit. Une partie de l’énergie cinétique du système se retrouve alors sous forme d’énergie potentielle élastique de la perche. En même temps, le centre de masse du perchiste commence à s’élever. Lors du redressement de la perche, l’énergie élastique diminue et contribue à l’élévation du perchiste et à son mouvement. Après le lâcher, l’énergie cinétique verticale restante se convertit en énergie potentielle de pesanteur jusqu’au sommet du vol. À la descente, cette dernière diminue au profit de l’énergie cinétique. Le tapis arrête finalement le mouvement en se déformant et en dissipant l’énergie reçue.

> [!METHODE]
> Choisir le système avant de dresser le bilan. L’énergie élastique est stockée dans la perche.

### 2) Hauteur théorique

> [!INDICATION]
> Comparer deux instants pour lesquels la perche est détendue. Quel terme de pesanteur dépend d’une différence d’altitude ?

#### Solution

Dans le modèle idéal, toute l’énergie cinétique initiale du perchiste devient une augmentation de l’énergie potentielle de pesanteur de son centre de masse. La perche a la même énergie élastique, nulle, aux deux instants de comparaison. En notant $z_0$ la hauteur du centre de masse en fin d’élan et $z_1$ celle atteinte au sommet,

$$\tfrac12 m v^2=mg(z_1-z_0),\qquad z_1-z_0=\frac{v^2}{2g}.$$

Avec $m=85\,\mathrm{kg}$, $v=11\,\mathrm{m\,s^{-1}}$ et $g=9{,}81\,\mathrm{m\,s^{-2}}$, l’énergie cinétique est d’environ $5{,}14\,\mathrm{kJ}$ et le gain de hauteur vaut **environ $6{,}2\,\mathrm{m}$**. Avec l’arrondi $g=10\,\mathrm{m\,s^{-2}}$ utilisé à l’exercice 2, on trouve $6{,}05\,\mathrm m$. La hauteur absolue est $z_0+v^2/(2g)$. L’énoncé ne donne ni $z_0$ ni la géométrie du corps au franchissement, donc la hauteur exacte de barre reste indéterminée.

> [!METHODE]
> La conservation d’énergie donne le déplacement vertical du centre de masse. La barre, le sol et le centre de masse ont des hauteurs distinctes.

### 3) Effet d’une masse inférieure de 10 kg

> [!INDICATION]
> Écrire séparément l’énergie cinétique du sprinter plus léger et l’énergie nécessaire pour l’élever.

#### Solution

À vitesse égale, le perchiste de $75\,\mathrm{kg}$ possède moins d’énergie cinétique, dans la proportion $75/85$. L’énergie requise pour élever son centre de masse d’un mètre diminue dans la même proportion. La masse se simplifie dans $\Delta z=v^2/(2g)$. **Les deux gains théoriques de hauteur sont égaux.**

> [!METHODE]
> Avant de calculer avec 75 kg, vérifier quels facteurs sont communs aux deux membres de l’égalité.

### 4) Limites du modèle

> [!INDICATION]
> Quelles formes d’énergie peuvent être présentes au sommet même si la vitesse verticale est nulle ?

#### Solution

En pratique, l’énergie du perchiste seul varie par le travail de la perche et par le travail musculaire pendant l’appel et le renversement. Les mouvements de rotation et une vitesse horizontale résiduelle au sommet mobilisent une part de l’énergie mécanique. La perche restitue imparfaitement l’énergie emmagasinée. La prise, la raideur choisie, la direction de l’appel et la synchronisation avec le redressement déterminent la fraction convertie en élévation du centre de masse. À vitesse égale, la masse influence la flexion d’une même perche. Enfin, la hauteur franchie dépend de la posture par rapport à la barre, en plus de la trajectoire du centre de masse.

> [!METHODE]
> Une vitesse verticale nulle au sommet ne suffit pas à annuler la vitesse horizontale ni la rotation du corps.

## Exercice 2

### 1) Forces appliquées sur la perche

> [!INDICATION]
> Isoler la perche seule et placer les points où l’extérieur agit sur elle.

#### Solution

On isole la perche immobile. La main arrière agit en $A$, à son extrémité. La main avant agit en $B$, à $0{,}40\,\mathrm m$ de $A$ mesurés le long de la perche. Le poids agit en son milieu $G$, à $2{,}0\,\mathrm m$ de $A$. Les forces de contact sont verticales. La main avant pousse vers le haut et la main arrière vers le bas, les sens étant confirmés par les équations d’équilibre.

![Figure 1 — Perche isolée, réactions des deux mains et poids au milieu. Les longueurs des flèches indiquent seulement leur sens.](figures/forces-perche.svg)

> [!METHODE]
> L’action exercée par une main sur la perche et l’action exercée par la perche sur la main sont opposées.

### 2) Intensités des forces des mains

> [!INDICATION]
> Choisir le point de calcul des moments qui élimine une inconnue. Tracer la perpendiculaire à chaque ligne d’action.

#### Solution

L’axe vertical est orienté vers le haut. Le poids de la perche vaut $P=m_p g=4\times 10=40\,\mathrm N$. La masse du perchiste n’intervient pas dans le bilan des forces sur la perche. Pour une force verticale, le bras de levier autour de $A$ est la distance horizontale à sa ligne d’action. Les distances utiles valent $0{,}40\cos60^\circ=0{,}20\,\mathrm m$ et $2{,}0\cos60^\circ=1{,}0\,\mathrm m$. À l’équilibre, la somme des moments autour de $A$ est nulle,

$$F_B\,(0{,}40\cos60^\circ)-40\,(2{,}0\cos60^\circ)=0.$$

D’où $F_B=200\,\mathrm N$. L’équilibre vertical donne $F_A+F_B-P=0$, donc $F_A=-160\,\mathrm N$. **La main avant exerce $200\,\mathrm N$ vers le haut et la main arrière $160\,\mathrm N$ vers le bas sur la perche.**

> [!METHODE]
> Une force verticale a pour bras de levier une distance horizontale. Le signe négatif obtenu pour une réaction indique un sens vers le bas.

## Exercice 3

### 1) Masses segmentaires

> [!INDICATION]
> Commencer par les masses d’un seul bras et d’une seule jambe, puis reconstituer les groupes associés aux cinq points noirs.

#### Solution

Multiplions les fractions de la table par la masse corporelle $M=67\,\mathrm{kg}$. Les six premières fractions désignent **un** segment, droit ou gauche.

| Segment | Masse d’un segment (kg) |
| --- | ---: |
| Main | $0{,}402$ |
| Avant-bras | $1{,}072$ |
| Bras | $1{,}876$ |
| Pied | $0{,}9715$ |
| Jambe | $3{,}1155$ |
| Cuisse | $6{,}70$ |
| Tronc et tête ensemble | $38{,}726$ |

Le dessin regroupe la main, l’avant-bras et le bras en un membre supérieur de masse $3{,}35\,\mathrm{kg}$, soit $0{,}050M$. Un membre inférieur regroupe le pied, la jambe et la cuisse, de masse totale $10{,}787\,\mathrm{kg}$, soit $0{,}161M$. On retrouve $2\times3{,}35+2\times10{,}787+38{,}726=67\,\mathrm{kg}$.

> [!METHODE]
> La somme des masses des cinq groupes doit reproduire la masse corporelle. Arrondir après cette vérification.

### 2) Coordonnées des cinq centres de masse

> [!INDICATION]
> Retrouver l’origine en suivant les deux flèches. Examiner l’alignement horizontal et vertical de chaque point noir.

#### Solution

Prenons l’origine à l’intersection des axes tracés, en bas à gauche. L’abscisse augmente vers la droite et l’ordonnée vers le haut. Un carreau mesure $10\,\mathrm{cm}$. Les deux points des bras se trouvent à mi-distance entre deux verticales de la grille.

| Groupe de segments | $(x,y)$ en carreaux | $(x,y)$ en cm |
| --- | ---: | ---: |
| Membre inférieur gauche (MIG) | $(6,11)$ | $(60,110)$ |
| Membre inférieur droit (MID) | $(11,11)$ | $(110,110)$ |
| Tronc et tête | $(8,6)$ | $(80,60)$ |
| Membre supérieur gauche (MSG) | $(6{,}5,3)$ | $(65,30)$ |
| Membre supérieur droit (MSD) | $(9{,}5,3)$ | $(95,30)$ |

La figure donne la position du centre de chaque membre entier. La taille de la gymnaste ne sert pas au changement d’échelle puisque le quadrillage est déjà étalonné.

> [!METHODE]
> Une position horizontale peut tomber à mi-carreau. Il n’y a pas lieu d’arrondir d’emblée au carreau le plus proche.

### 3) Centre de masse du corps entier

> [!INDICATION]
> Quelle masse chaque point représente-t-il ? Écrire deux sommes pondérées distinctes.

#### Solution

Les coordonnées du barycentre des cinq groupes vérifient $x_G=\sum_i(m_i/M)x_i$ et $y_G=\sum_i(m_i/M)y_i$. En centimètres,

$$x_G=0{,}161(60+110)+0{,}578\times80+0{,}050(65+95)=81{,}61,$$

$$y_G=0{,}161(110+110)+0{,}578\times60+0{,}050(30+30)=73{,}10.$$

À la précision du dessin, **le centre de masse se situe à environ $(82\,\mathrm{cm},73\,\mathrm{cm})$** dans le repère fourni. Il est légèrement à droite et au-dessus du centre du tronc et de la tête, ce qui concorde avec la disposition des jambes.

> [!METHODE]
> Le barycentre doit se trouver dans l’enveloppe des cinq points. Sa proximité avec le centre du tronc s’explique par la masse de ce groupe.

## Bilan

Pour le saut, comparer les énergies aux deux instants choisis et préciser l’origine des altitudes. Pour la perche tenue en équilibre, écrire à la fois l’équilibre des moments et celui des forces. Pour la gymnaste, associer à chaque point du dessin sa masse entière et convertir une seule fois les carreaux en longueur.
