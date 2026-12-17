# Centrale-Supélec PSI — Physique-chimie 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Les scènes de *Seul sur Mars* fournissent des situations à modéliser. Pour juger la tempête, il faut passer d’une mesure de pression au moment d’une force. Pour juger le sauvetage, calculer le temps de vol ne suffit pas : il faut que la planète soit au rendez-vous. La dernière partie présente une difficulté analogue de choix du système : le peroxyde disparaît **dans** les bactéries, mais la concentration mesurée concerne un volume bien plus grand.

| Partie | Questions | Outils principaux |
|---|---|---|
| I — La planète Mars | Q1–Q3 | Propagation, troisième loi de Kepler, gravitation |
| II — Tempête sur Mars | Q4–Q11 | Pressions partielles, corps pur, traînée, moments |
| III — Panneaux solaires | Q12–Q15 | Pompe à chaleur, conduction radiale, bilans de puissance |
| IV — Sauvetage | Q16–Q23 | Ellipse de transfert, vitesse angulaire relative, quantité de mouvement |
| V — Fabrication d’eau | Q24–Q30 | Stœchiométrie, maille CFC, équilibre, enthalpie |
| VI — Culture sur Mars | Q31–Q45 | Diffusion, oxydo-réduction, cinétique, bilans couplés |

**Organisation des 4 h.** La moyenne est d’un peu plus de cinq minutes par question, mais Q19–Q20 et Q40–Q45 méritent davantage de temps que Q9, Q24, Q26 ou Q37–Q38. Tracer dès Q17 deux cercles et y reporter les positions à chaque date évite de recommencer le calcul de phasage. Les parties V et VI sont indépendantes des calculs d’astronautique.

**Lecture des données.** Les images de l’écran du scaphandre et des photographies ne sont pas restituées dans l’extrait. On note $T_e$ la température extérieure, et $T_*=213{,}15\ \mathrm K$ un **repère de calcul** : $-60\,^\circ\mathrm C$ figure dans la table de vapeur saturante, sans que cela en fasse la température de la scène. Les résultats numériques qui dépendent de $T_e$ sont donnés sous une forme permettant d’y substituer toute lecture de l’écran original.

## Partie I — La planète Mars

Le premier outil est géométrique : une distance Terre–Mars n’est pas un rayon héliocentrique. Le second est dynamique : à astre central donné, la période mesure le demi-grand axe d’une orbite.

### Q1
> [!INDICATION]
> Identifier les deux extrémités du trajet du signal. Le temps annoncé est-il un temps d’aller-retour ?

> [!INDICATION]
> Dessiner deux alignements : Terre et Mars du même côté du Soleil, puis de part et d’autre. Dans lequel faut-il ajouter la distance Terre–Soleil à celle parcourue par la lumière ?

#### Solution

Le signal allant de la Terre à Mars parcourt $d=c\,\delta t$. L’article donne ainsi environ $90$ millions de kilomètres pour le trajet le plus court et $396$ millions pour le plus long.

Pour transformer ces nombres en une estimation des apsides, on fait une hypothèse supplémentaire sur les alignements :

- au plus près, la Terre est entre le Soleil et Mars, et l’on estime le périhélie par $r_p\simeq150+90=240$ millions de kilomètres ;
- au plus loin, le Soleil est entre la Terre et Mars, et l’on estime l’aphélie par $r_a\simeq396-150=246$ millions de kilomètres.

Ainsi, **$r_M$ est estimé entre $240$ et $246$ millions de kilomètres**. Le Soleil est au foyer et non au centre de l’ellipse, mais la somme des deux distances extrêmes au foyer vaut précisément le grand axe :

$$\boxed{a_M\simeq\frac{r_p+r_a}{2}\simeq243\times10^6\ \mathrm{km}}.$$

> [!PIEGE]
> La précision apparente de ce petit intervalle est trompeuse. Rien dans une citation donnant des minutes entières ne garantit que l’opposition la plus proche ait été observée exactement au périhélie.

### Q2
> [!INDICATION]
> Les deux planètes tournent autour du même astre. Faire d’abord un rapport pour éliminer la masse inconnue, puis revenir à la loi dimensionnée pour la calculer.

#### Solution

Pour un objet de masse négligeable devant celle du Soleil, la loi de Kepler s’écrit $T^2/a^3=4\pi^2/(GM_\odot)$. Le membre de droite est commun aux deux planètes. Avec une année terrestre arrondie à 365 jours :

$$a_M=a_T\left(\frac{687}{365}\right)^{2/3}\simeq2{,}29\times10^8\ \mathrm{km}.$$

L’écart à $2{,}43\times10^8\ \mathrm{km}$ est d’environ 6 %. **La citation est compatible avec l’échelle des distances, pas avec une détermination fine des apsides.** On conserve ensuite $228\times10^6\ \mathrm{km}$, comme prescrit.

Pour la masse, on prend cette fois le rayon terrestre orbital en mètres, soit $1{,}50\times10^{11}\ \mathrm m$, et l’année en secondes :

$$\boxed{M_\odot=\frac{4\pi^2a_T^3}{GT_T^2}\simeq2{,}0\times10^{30}\ \mathrm{kg}}.$$

> [!METHODE]
> Dans le rapport de Kepler, des périodes en jours conviennent. Dès qu’intervient la valeur SI de $G$, il faut convertir les jours en secondes et les kilomètres en mètres.

### Q3
> [!INDICATION]
> La table ne donne pas la masse de Mars. Quelle donnée permet de la reconstituer en assimilant Mars à une sphère ?

#### Solution

La densité $3{,}9$ est rapportée à celle de l’eau : la masse volumique moyenne de Mars est $3900\ \mathrm{kg\,m^{-3}}$. Sa masse vaut donc $M_M=(4\pi/3)R_M^3\rho_M$. À la surface d’une planète sphérique, le champ gravitationnel a la même valeur que si toute cette masse était au centre. En négligeant l’effet de la rotation :

$$\boxed{g_M=\frac{GM_M}{R_M^2}=\frac{4\pi G\rho_MR_M}{3}\simeq3{,}7\ \mathrm{m\,s^{-2}}}.$$

Le résultat est un peu inférieur aux deux cinquièmes de la pesanteur terrestre : ce sera le bon facteur de comparaison pour le **poids**, pas pour la **masse** du VAM.

## Partie II — Tempête sur Mars

**II.A — L’atmosphère martienne.** Commencer par convertir les deux pressions. On les réutilise pour trois questions différentes : respirer dépend d’une pression partielle, changer de phase d’une condition de coexistence, et calculer une masse volumique de l’équation d’état du mélange.

### Q4
> [!INDICATION]
> Deux mélanges contenant la même fraction de dioxygène à des pressions totales différentes fournissent-ils la même pression de dioxygène ?

#### Solution

La loi de Dalton donne $p_{\mathrm O_2}=x_{\mathrm O_2}P_{\mathrm{sc}}$, où $x_{\mathrm O_2}$ est la fraction molaire. Or $4{,}75\ \mathrm{psi}$ ne valent que $0{,}327\ \mathrm{bar}$. Si l’on y reproduit la composition terrestre à 21 % de dioxygène, la pression partielle descend à $0{,}069\ \mathrm{bar}$, environ le tiers de sa valeur terrestre : ce mélange serait très hypoxique.

Le test quantitatif pour l’affichage est de calculer la fraction nécessaire pour retrouver la pression partielle terrestre :

$$\boxed{x_{\mathrm O_2,\mathrm{réf}}=\frac{0{,}21\ \mathrm{bar}}{0{,}327\ \mathrm{bar}}\simeq0{,}64}.$$

**Le problème est d’interpréter un pourcentage sans tenir compte de la basse pression du scaphandre.** Une fraction de dioxygène bien plus élevée que dans l’air est normale à basse pression ; une fraction voisine de celle de l’air ne suffit pas. La valeur à confronter à ce test n’est pas lisible sur la figure 1 extraite. Les 64 % sont une référence pour reproduire la pression partielle terrestre, pas un seuil physiologique universel.

### Q5
> [!INDICATION]
> Écrire l’équation d’état en faisant apparaître la masse plutôt que la quantité de matière. Quelle espèce suffit pour une première estimation de la masse molaire martienne ?

#### Solution

De $PV=(m/M)\mathcal R T$, on tire $\rho=PM/(\mathcal R T)$. La pression extérieure est $0{,}007579\ \mathrm{bar}$, soit $758\ \mathrm{Pa}$. Le mélange étant à 95 % constitué de $\mathrm{CO_2}$, on peut employer $M\simeq44\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ pour une estimation. On obtient :

$$\boxed{\rho\simeq\frac{4{,}01\ \mathrm{kg\,K\,m^{-3}}}{T_e}\simeq0{,}0188\,\frac{T_*}{T_e}\ \mathrm{kg\,m^{-3}}}.$$

Le même calcul pour l’air terrestre, avec une masse molaire voisine de $29\ \mathrm{g\,mol^{-1}}$, à $1\ \mathrm{bar}$ et $15\,^\circ\mathrm C$, donne environ $1{,}2\ \mathrm{kg\,m^{-3}}$. **L’atmosphère martienne au sol est de l’ordre de plusieurs dizaines de fois moins dense.** Le froid et la masse molaire élevée du $\mathrm{CO_2}$ ne compensent pas la très faible pression.

### Q6
> [!INDICATION]
> Construire trois frontières entre phases. Pour trouver le signe de la pente de la frontière de fusion, se demander si la pression favorise la glace ordinaire ou l’eau liquide, plus dense.

#### Solution

On place la température en abscisse et la pression en ordonnée. Les deux points remarquables sont très éloignés en pression : le schéma doit rendre la topologie, non respecter une échelle linéaire.

```text
P
↑        \                          ● C
|  glace  \        liquide       .´
|          \                  .´
|           \              .´
|            \          .´
|             \      .´         vapeur
|              ● Tr
|           .´
|        .´
+--------------------------------------→ T
```

La branche arrivant au point triple depuis les basses températures est la **sublimation**. La branche qui monte vers la gauche est la **fusion** : augmenter la pression favorise ici le liquide, plus dense que la glace. La branche qui monte vers la droite est la **vaporisation**.

- En $\mathrm{Tr}$, à $0{,}01\,^\circ\mathrm C$ et $611\ \mathrm{Pa}$, les trois phases peuvent coexister à l’équilibre.
- En $\mathrm C$, à $374\,^\circ\mathrm C$ et $22\ \mathrm{MPa}$, la différence entre liquide et vapeur disparaît. Au-delà du point critique, on peut passer continûment d’un état peu dense à un état dense sans traverser de frontière liquide–vapeur.

### Q7
> [!INDICATION]
> Placer d’abord l’isobare extérieure par rapport au point triple. Puis utiliser la table pour chercher où elle coupe la courbe de vaporisation.

#### Solution

La pression extérieure, $758\ \mathrm{Pa}$, dépasse de peu les $611\ \mathrm{Pa}$ du point triple. À cette pression, si la température martienne lue est franchement négative, **l’état condensé stable de l’eau est la glace**. Pour l’eau pure, une petite plage liquide existe néanmoins : on franchit la fusion près de $0\,^\circ\mathrm C$, puis l’ébullition lorsque $P_s$ atteint $758\ \mathrm{Pa}$. La table donne $611{,}15\ \mathrm{Pa}$ à $0\,^\circ\mathrm C$ et $872{,}60\ \mathrm{Pa}$ à $5\,^\circ\mathrm C$ ; le passage a lieu vers $3\,^\circ\mathrm C$.

Il ne faut pas en conclure que toute l’eau présente sur Mars est solide. **Dans un mélange gazeux**, de la vapeur d’eau peut subsister à une pression partielle faible ; de la glace peut même se sublimer si l’air est sous-saturé. La figure 1 ne permet pas ici de placer numériquement la température extérieure.

> [!PIEGE]
> « La pression est faible » n’implique pas « elle est inférieure à la pression triple ». La conversion des psi en pascals décide du sens de cette comparaison.

### Q8
> [!INDICATION]
> À température inchangée, suivre la chute de pression. Examiner séparément ce qui arrive à la respiration et ce qui arrive à une surface humide à température corporelle.

#### Solution

La première impossibilité est **respiratoire**. Même si le gaz sous $758\ \mathrm{Pa}$ était du dioxygène pur, sa pression partielle resterait dérisoire par rapport aux conditions respirables. L’extérieur fournit en réalité surtout du $\mathrm{CO_2}$.

La seconde est liée à **la décompression des liquides corporels exposés**. La table donne, dès $35\,^\circ\mathrm C$, $P_s=5626{,}7\ \mathrm{Pa}$ : l’eau à cette température est soumise, à la fin de la décompression, à une pression bien inférieure à sa pression de vapeur saturante. Elle peut se mettre à bouillir. Cela concerne notamment l’humidité des surfaces exposées ; il n’est pas nécessaire de prétendre que tout le sang se mettrait instantanément à bouillir dans les vaisseaux.

**II.B — Une tempête martienne peut-elle faire basculer le VAM ?** Une comparaison de forces donne une première échelle ; le critère de basculement est, lui, une comparaison de moments.

### Q9
> [!INDICATION]
> La masse du véhicule ne dépend pas de la planète. Reprendre la grandeur calculée en Q3.

#### Solution

Dix tonnes représentent $10^4\ \mathrm{kg}$. La force de pesanteur exercée sur le VAM, appliquée en son centre de gravité, est verticale et dirigée vers le bas :

$$\boxed{P=mg_M\simeq3{,}7\times10^4\ \mathrm N}.$$

### Q10
> [!INDICATION]
> Vu par le vent, le cylindre présente-t-il un disque ou un rectangle ? Distinguer la surface de traînée de la longueur utilisée dans le nombre de Reynolds.

> [!INDICATION]
> Sur Terre, écrire une seconde fois la loi de traînée et imposer l’égalité des forces, pas celle des vitesses.

#### Solution

La surface projetée est le rectangle de hauteur $H$ et de largeur $D=2R$, donc $S=200\ \mathrm{m^2}$. La longueur de référence indiquée par la figure 9 est $D$. Avec $120\ \mathrm{km\,h^{-1}}=33{,}3\ \mathrm{m\,s^{-1}}$, on trouve :

$$\mathrm{Re}_M=\frac{\rho V D}{\eta}\simeq5{,}9\times10^5\frac{T_*}{T_e}.$$

Sur le document graphique, on devrait relever $c_{D,M}$ à cette abscisse. L’extrait transmet les graduations, pas la courbe exploitable. La force en fonction de cette lecture est :

$$\boxed{F_D=\tfrac12\rho V^2 S c_{D,M}\simeq(2{,}1\ \mathrm{kN})\,c_{D,M}\frac{T_*}{T_e}}.$$

Pour fixer l’ordre de grandeur sans inventer une lecture, prenons le $c_D=0{,}4$ admis à la question suivante : au repère $T_*$, il donne $0{,}84\ \mathrm{kN}$. Sur Terre, le même véhicule soumis à la même force doit vérifier :

$$V_T=V\sqrt{\frac{\rho c_{D,M}}{\rho_T c_{D,T}}}.$$

À coefficients de traînée comparables, cela fait environ $4{,}2\ \mathrm{m\,s^{-1}}$ au repère retenu, soit **un vent terrestre de l’ordre d’une quinzaine de kilomètres par heure**. Pour affiner, il faudrait déterminer $c_{D,T}$ au Reynolds *terrestre*, calculé avec $V_T$ et la viscosité de l’air.

### Q11
> [!INDICATION]
> Au moment où un côté de la base quitte le sol, par quel point passe la réaction d’appui restante ?

> [!INDICATION]
> Calculer les bras de levier à l’instant précisé par l’énoncé, avant toute inclinaison appréciable.

#### Solution

On prend le moment par rapport au bord d’appui $O$, ce qui élimine la réaction inconnue. À $\alpha=0$, le poids vertical passe à la distance horizontale $R$ de $O$. Si le vent est uniforme et que la force se répartit également sur la hauteur, la résultante horizontale passe à la hauteur $H/2$.

Le moment déstabilisant atteint le moment stabilisant pour $F_{D,c}H/2=mg_MR$, soit $F_{D,c}\simeq1{,}85\times10^4\ \mathrm N$. En remplaçant $F_{D,c}$ par l’expression de traînée :

$$\tfrac12\rho V_c^2c_D(2RH)\frac H2=mg_MR.$$

Le rayon se simplifie : il intervient à la fois dans le maître-couple et dans le bras du poids. D’où :

$$\boxed{V_c=\sqrt{\frac{2mg_M}{\rho c_D H^2}}\simeq157\sqrt{\frac{T_e}{T_*}}\ \mathrm{m\,s^{-1}}}.$$

Au repère de température choisi, il faudrait environ **$560\ \mathrm{km\,h^{-1}}$**, contre 120 au maximum mesuré. La faible densité atmosphérique l’emporte ici sur la faiblesse de la pesanteur : le basculement de la scène n’est pas expliqué par le modèle.

> [!PIEGE]
> Poser $F_D=mg$ ne teste pas un basculement. Deux forces de normes différentes peuvent avoir des moments égaux si leurs bras de levier diffèrent.

## Partie III — Dimensionnement des panneaux solaires

On remonte la chaîne énergétique en partant du besoin : perte thermique du module, travail de la pompe à chaleur, puis puissance lumineuse à intercepter. La température intérieure de cette partie est celle de l’**habitat**, fixée à $20\,^\circ\mathrm C$.

### Q12
> [!INDICATION]
> Choisir le fluide de la machine comme système. Repérer la grandeur payée par l’utilisateur et celle qui constitue le service de chauffage.

> [!INDICATION]
> Écrire les deux principes sur un cycle. Pour quelle classe de cycles l’inégalité entropique devient-elle une égalité ?

#### Solution

Le fluide reçoit le travail $W>0$, prélève $Q_f>0$ à la source froide et cède $|Q_h|$ à la source chaude ; sa chaleur algébriquement reçue de celle-ci est $Q_h<0$. L’efficacité demandée est la chaleur fournie à l’habitat par unité de travail reçu, $\varepsilon=|Q_h|/W$.

Sur un cycle, énergie interne et entropie du fluide retrouvent leurs valeurs initiales. Il vient :

$$\begin{aligned}
W&=|Q_h|-Q_f,\\
\frac{Q_f}{T_e}-\frac{|Q_h|}{T_i}&\le0.
\end{aligned}$$

Donc $Q_f\le |Q_h|T_e/T_i$. À chauffage donné, le travail est minimal lorsque l’égalité est réalisée, c’est-à-dire sans production d’entropie. En notant $\Delta T=T_i-T_e$ :

$$\boxed{\varepsilon_{\mathrm{Carnot}}=\frac{T_i}{T_i-T_e}=\frac{293{,}15\ \mathrm K}{\Delta T}}.$$

Par exemple, pour l’écart de référence $80\ \mathrm K$ correspondant à $T_e=T_*$, l’efficacité maximale vaut **$3{,}66$**. Une valeur supérieure à 1 ne viole pas le premier principe : une fraction de la chaleur livrée provient de l’extérieur.

### Q13
> [!INDICATION]
> Dans l’isolant, imaginer deux surfaces cylindriques coaxiales. En régime permanent, est-ce la densité de flux ou la puissance totale qui doit être identique sur ces surfaces ?

#### Solution

Aucune puissance n’est produite dans l’isolant et les bases ne laissent pas passer de chaleur dans le modèle. Toute la puissance $\Phi$ qui traverse une surface de rayon $r$ traverse donc aussi celle de rayon $r+\mathrm dr$. La loi de Fourier s’écrit :

$$\Phi=-\lambda(2\pi r L)\frac{\mathrm dT}{\mathrm dr}.$$

Prenons $R$ au bord intérieur de l’isolant. En séparant les variables et en intégrant de $R$ à $R+e$, on obtient :

$$T_i-T_e=\frac{\Phi}{2\pi\lambda L}\ln\left(\frac{R+e}{R}\right).$$

La résistance cherchée est le rapport de la différence de température à la puissance :

$$\boxed{R_{\mathrm{th}}\simeq0{,}247\ \mathrm{K\,W^{-1}}}.$$

L’estimation à surface constante $e/(\lambda\,2\pi RL)$ donne $0{,}265\ \mathrm{K\,W^{-1}}$. Si le rayon annoncé désignait le rayon *extérieur*, le logarithme serait $\ln[R/(R-e)]$ ; l’estimation resterait voisine. La convention géométrique importe moins ici que la conversion de $15\ \mathrm{mW\,m^{-1}\,K^{-1}}$ en $0{,}015\ \mathrm{W\,m^{-1}\,K^{-1}}$.

### Q14
> [!INDICATION]
> Le régime permanent impose une puissance de chauffage. Ce n’est pas encore la puissance électrique à fournir.

#### Solution

La fuite thermique est $\Phi=\Delta T/R_{\mathrm{th}}$. La puissance chaude de la pompe doit précisément la compenser, puisque la température du module ne varie pas. L’efficacité réelle est $0{,}34\,\varepsilon_{\mathrm{Carnot}}$, et non $0{,}34$ seul. On divise donc la puissance chaude par ce coefficient :

$$\boxed{\mathcal P_M=\frac{\Delta T/R_{\mathrm{th}}}{0{,}34\,T_i/\Delta T}=\frac{(\Delta T)^2}{0{,}34\,R_{\mathrm{th}}T_i}}.$$

Numériquement, **$\mathcal P_M\simeq260(\Delta T/80\ \mathrm K)^2\ \mathrm W$**. Au repère $T_e=T_*$, environ $324\ \mathrm W$ fuient par l’enveloppe et l’efficacité réelle est voisine de $1{,}25$. Ces valeurs permettent de contrôler le sens du rapport.

> [!METHODE]
> L’écart de température intervient deux fois : quand il augmente, la fuite augmente et la pompe devient moins efficace. C’est pourquoi le travail requis varie comme $(\Delta T)^2$ dans ce modèle.

### Q15
> [!INDICATION]
> Ramener d’abord le flux lumineux incident à la puissance électrique produite par un mètre carré de panneau.

#### Solution

Chaque mètre carré reçoit $490\ \mathrm W$ mais n’en convertit que 20 %, soit $98\ \mathrm W$ utilisables. Il faut donc :

$$\boxed{S_{\mathrm{PV}}=\frac{\mathcal P_M}{0{,}20P_S}\simeq2{,}65\left(\frac{\Delta T}{80\ \mathrm K}\right)^2\ \mathrm{m^2}}.$$

Pour apprécier l’échelle, le rectangle de longueur et de diamètre égaux à ceux du module fait $12\ \mathrm{m^2}$, et la paroi latérale environ $38\ \mathrm{m^2}$. **Le chauffage seul demande une surface de quelques mètres carrés au repère choisi**, sous l’éclairement donné. Une installation réelle doit aussi passer la nuit et alimenter d’autres équipements ; on ne peut pas déclarer superflue une surface supérieure. Faute de photographie exploitable, on ne peut ni compter les panneaux de la figure 3 ni en mesurer l’aire.

## Partie IV — Sauvetage de Mark Watney par le vaisseau Hermès

**IV.A — Trajectoire du vaisseau Hermès.** Les deux extrémités d’un transfert sont diamétralement opposées par rapport au Soleil. Pendant le transfert, les planètes continuent de se déplacer. On va donc tenir deux comptes distincts : l’angle parcouru par le vaisseau entre ses apsides, et l’angle parcouru par chaque planète sur son cercle.

### Q16
> [!INDICATION]
> Mesurer le grand axe en passant successivement du périhélie au foyer, puis du foyer à l’aphélie.

#### Solution

Le périhélie du transfert appartient à l’orbite terrestre et son aphélie à l’orbite martienne. Leurs distances au Soleil valent donc $a_T$ et $a_M$. Comme le foyer est entre ces deux points sur la ligne des apsides, $2a=a_T+a_M$. Ainsi :

$$\boxed{a=1{,}89\times10^8\ \mathrm{km}}.$$

### Q17
> [!INDICATION]
> Trouver la période d’une révolution complète sur l’ellipse fictivement prolongée. Quelle fraction de cette période le transfert occupe-t-il ?

> [!INDICATION]
> Placer d’abord l’arrivée du vaisseau. Pour trouver Mars au lancement, remonter le mouvement de Mars depuis cette arrivée.

#### Solution

Les deux demi-ellipses délimitées par le grand axe sont de parcours symétriques ; le transfert dure une demi-période. La troisième loi de Kepler donne :

$$\boxed{\tau=\frac{T_T}{2}\left(\frac{a}{a_T}\right)^{3/2}\simeq258\ \mathrm j}.$$

Orientons les longitudes dans le sens commun des mouvements et fixons $T_0$ à $0^\circ$. L’arrivée à l’aphélie impose $M_1$ à $180^\circ$. Mars avance à vitesse angulaire $n_M=2\pi/T_M$ ; en 258 jours, elle parcourt environ $135{,}3^\circ$. Elle doit donc se trouver, au départ, à $180^\circ-135{,}3^\circ$, soit **$44{,}7^\circ$ en avance sur la Terre**.

La Terre avance plus vite : avec $n_T=2\pi/T_T$, elle parcourt $254{,}6^\circ$ dans le même temps. La position $T_1$ a donc pour longitude **$254{,}6^\circ$**, soit $74{,}6^\circ$ en avance sur $M_1$.

> [!PIEGE]
> La longitude $180^\circ$ est celle de Mars **à l’arrivée**. Placer Mars en opposition avec le point de départ dès le lancement conduit le vaisseau à un endroit que Mars a quitté depuis longtemps.

### Q18
> [!INDICATION]
> Une fenêtre de départ est définie par un angle relatif. Chercher le temps mis par cet angle pour changer d’un tour, pas le temps nécessaire au retour des planètes à leurs longitudes initiales.

#### Solution

Deux départs terrestres successifs doivent présenter la même avance de Mars sur la Terre. La longitude relative varie à la vitesse $n_M-n_T$. Son premier retour modulo $2\pi$ nécessite un tour relatif :

$$\boxed{T_{\mathrm{syn}}=\frac{2\pi}{n_T-n_M}=\frac{1}{1/T_T-1/T_M}\simeq779\ \mathrm j}.$$

C’est bien **environ 780 jours**. Le système Terre–Mars peut alors avoir tourné dans son ensemble par rapport au schéma de départ ; cela n’empêche pas le transfert.

### Q19
> [!INDICATION]
> Écrire la condition de rendez-vous au retour : où doit se trouver la Terre une demi-période après le départ depuis Mars ?

> [!INDICATION]
> Choisir une seule différence de longitudes et garder son signe. Pour calculer l’attente, chercher la prochaine valeur convenable dans le sens où cette différence évolue.

#### Solution

Prenons $D=\lambda_T-\lambda_M$. Cette différence **augmente** à la vitesse $n_T-n_M>0$. À l’arrivée du trajet aller, elle vaut $\beta=n_T\tau-\pi\simeq74{,}6^\circ$.

Si le vaisseau repart de $M_2$, il atteint le cercle terrestre à la longitude $\lambda_{M_2}+\pi$. Pour un rendez-vous, la Terre doit y être au même instant :

$$\lambda_{T_2}+n_T\tau\equiv\lambda_{M_2}+\pi\pmod{2\pi}.$$

Au départ du retour, il faut donc $D\equiv-\beta\pmod{2\pi}$. La première valeur accessible en augmentant à partir de $\beta$ est $2\pi-\beta$. Il reste un angle relatif de $360^\circ-2\times74{,}6^\circ\simeq210{,}8^\circ$ à parcourir. D’où :

$$\boxed{t_a=\frac{2\pi-2\beta}{n_T-n_M}\simeq456\ \mathrm j}.$$

> [!METHODE]
> Un résultat négatif issu d’une congruence angulaire peut désigner une fenêtre passée. Pour obtenir le premier délai futur, ajouter un tour à l’angle cible avant de diviser par la vitesse relative.

### Q20
> [!INDICATION]
> Utiliser un cercle par planète et conserver la même origine des angles aux trois dates. Pour l’arc de retour, distinguer la position de la Terre au départ et son point de rencontre final.

#### Solution

On trace deux cercles concentriques de centre $S$ et de rayons dans le rapport $a_M/a_T=1{,}52$. On tourne l’ensemble, si nécessaire, de façon à avoir $T_0$ à droite de $S$ ; le sens positif est alors le sens trigonométrique. Les points à placer sont les suivants :

| Date | Terre | Mars |
|---|---|---|
| $0$ | $T_0$ à $0^\circ$ | $M_0$ à $44{,}7^\circ$ |
| $\tau$ | $T_1$ à $254{,}6^\circ$ | $M_1$ à $180^\circ$ |
| $\tau+t_a$ | $T_2$ à $344{,}4^\circ$ | $M_2$ à $59{,}0^\circ$ |

La dernière ligne vient de $\lambda_{T_2}\equiv254{,}6^\circ+n_Tt_a$ et $\lambda_{M_2}\equiv180^\circ+n_Mt_a$, modulo un tour. Schéma de placement :

```text
                          M2  (aphélie du retour)
                               M0

 M1                 S          T0
                              T2

             T3  (périhélie du retour)
                  T1
```

Pour tracer les arcs sans ambiguïté :

1. **Aller** : tracer la moitié supérieure de l’ellipse tangente au petit cercle en $T_0$ et au grand cercle en $M_1$. La parcourir de $0^\circ$ à $180^\circ$.
2. **Retour** : tracer le diamètre passant par $M_2$. Il recoupe le cercle terrestre, du côté opposé, en $T_3$ à $59^\circ+180^\circ=239^\circ$. Tracer la demi-ellipse tangente en $M_2$ et en $T_3$, parcourue dans le sens des longitudes croissantes.

Les deux ellipses ont le **même foyer solaire et le même demi-grand axe**, mais pas la même orientation. Joindre $M_2$ à $T_2$ représenterait un trajet instantané, pas le transfert de retour.

### Q21
> [!INDICATION]
> Distinguer les temps de vol du temps passé à attendre la géométrie de retour. Le parcours chronométré dans le film commence-t-il sur la même planète que celui calculé ?

#### Solution

Pour la mission qui commence sur Terre, on paie deux vols et au moins l’attente de Q19 :

$$\boxed{t_{\text{Terre–Mars–Terre}}=2\tau+t_a\simeq972\ \mathrm j}.$$

C’est un minimum **dans le modèle des deux transferts de Hohmann**. Rater la première fenêtre de retour ajoute une période synodique.

La comparaison avec les 549 jours du film demande une précaution : le film chronomètre un **Mars–Terre–Mars**. Deux vols de Hohmann prendraient déjà environ 516 jours. Après le premier, à l’arrivée sur Terre, la Terre précède Mars de $\pi-n_M\tau\simeq44{,}7^\circ$. Pour le prochain départ terrestre, elle doit au contraire être derrière Mars du même angle. L’attente correspondante est :

$$t'_a=\frac{360^\circ-2\times44{,}7^\circ}{360^\circ/T_T-360^\circ/T_M}\simeq585\ \mathrm j.$$

Il faudrait alors environ $1100$ jours, et non 549. **Le calendrier ne correspond pas à un enchaînement de deux Hohmann avec attente.** Un survol avec changement de trajectoire est un autre problème : comparer 549 à 972 ne prouve pas à lui seul l’impossibilité de toute manœuvre de sauvetage.

**IV.B — La récupération de Mark Watney.** Les deux idées de propulsion reposent sur le même bilan : une quantité de mouvement est emportée par le gaz. Dans un cas on demande une impulsion totale, dans l’autre une force instantanée.

### Q22
> [!INDICATION]
> Pendant la vidange supposée brève, isoler l’ensemble vaisseau et air. Estimer la masse de gaz avant de chercher le volume des modules.

#### Solution

Plaçons-nous dans un référentiel momentanément comobile avec le vaisseau avant l’éjection. Pour diminuer la vitesse de l’Hermès, l’air doit emporter de la quantité de mouvement vers l’avant. En ordre de grandeur, l’impulsion de freinage est $M_H\Delta v$, celle du gaz est $m_{\mathrm{éj}}u$. Leur égalité donne :

$$m_{\mathrm{éj}}\simeq M_H\frac{\Delta v}{u}\simeq(5{,}0\times10^5)\frac{30}{500}\ \mathrm{kg}\simeq3{,}0\times10^4\ \mathrm{kg}.$$

La perte représente environ 6 % de la masse du vaisseau, ce qui suffit à la cohérence de ce calcul au premier ordre. Le volume cherché est celui de l’air **avant** son éjection. Il dépend de la pression et de la température des modules :

$$V\simeq\frac{m_{\mathrm{éj}}}{\rho_{\mathrm{cab}}}.$$

À titre d’estimation pour une cabine proche des conditions terrestres, $\rho_{\mathrm{cab}}\simeq1{,}2\ \mathrm{kg\,m^{-3}}$ donne **$V\simeq2{,}5\times10^4\ \mathrm{m^3}$**. Il faudrait davantage de volume à pression plus basse. Même avec une éjection efficace, cela correspond à un cube d’environ 29 m de côté ; vider quelques petits compartiments ne suffirait pas. Le texte ne donne pas de jauge des modules de la figure 4.

### Q23
> [!INDICATION]
> Vérifier l’unité annoncée pour le trou. Quelle force peut-on construire avec la pression interne et la section d’ouverture ?

> [!INDICATION]
> Pour commenter le mouvement, dessiner aussi la droite d’action de la poussée par rapport au centre de masse.

#### Solution

Le centimètre carré est une unité d’aire : on interprète la donnée comme $A\sim10^{-4}\ \mathrm{m^2}$. Prendre un orifice circulaire de diamètre $1\ \mathrm{cm}$ changerait cette section d’un facteur $\pi/4$, sans modifier l’ordre de grandeur.

La poussée résulte du débit de quantité de mouvement et de la pression résiduelle au débouché. Avec le vide à l’extérieur, l’échelle imposée par le réservoir est :

$$P_{\mathrm{sc}} A\simeq(3{,}27\times10^4)(10^{-4})\ \mathrm N\simeq3{,}3\ \mathrm N.$$

On peut vérifier cette échelle avec $F\sim\dot m u$ et $\dot m\sim\rho_{\mathrm{jet}}Au$. À température habitable, la masse volumique du gaz sous $0{,}327\ \mathrm{bar}$ est de l’ordre de $0{,}4\ \mathrm{kg\,m^{-3}}$. Utiliser cette densité et $u\sim500\ \mathrm{m\,s^{-1}}$ donne environ $10\ \mathrm N$, estimation grossière car le gaz se détend. Il ne s’agit pas de deux forces calculées exactement et à additionner.

**On retient quelques newtons, sans précision sur le coefficient de débit.** Une telle force agit bien en apesanteur, mais sa durée est limitée par la réserve d’air et la baisse de pression. Si la poussée exercée au niveau de la main ne passe pas par le centre de masse, elle imprime une rotation en plus de la translation. Ce sont le sens du recul, la direction du jet et ce risque de rotation qu’il faut vérifier sur la figure 7. Un trait visible ne serait pas, à lui seul, une représentation fidèle d’un jet d’air sec transparent ; d’éventuelles particules ou gouttelettes changeraient l’aspect. L’extraction ne permet pas de décrire la posture effectivement photographiée.

## Partie V — Fabrication d’eau sur Mars

La partie sépare trois problèmes : le bilan des atomes, l’équilibre chimique et l’énergie de combustion. Une quantité suffisante de réactifs sur le papier ne garantit ni que ces réactifs soient faciles à obtenir, ni que la transformation soit rapide.

### Q24
> [!INDICATION]
> Compter les électrons de valence de N et de H. Après avoir formé les liaisons, vérifier le duet de chaque hydrogène et l’octet de chaque azote.

#### Solution

L’azote possède cinq électrons de valence. Dans ces molécules neutres, chaque atome d’azote peut satisfaire l’octet avec trois liaisons, comptées avec leur multiplicité, et un doublet libre.

| Molécule | Squelette de Lewis | Doublets non liants |
|---|---|---|
| Hydrazine | $\mathrm{H_2N{-}NH_2}$ | un sur chaque N |
| Ammoniac | un N relié par trois liaisons simples à trois H | un sur N |
| Diazote | $\mathrm{{:}N{\equiv}N{:}}$ | un à chaque extrémité |

Dans l’hydrazine, la liaison $\mathrm{N{-}N}$ est bien **simple** : chacun des deux azotes possède déjà deux liaisons vers des hydrogènes.

### Q25
> [!INDICATION]
> L’ammoniac est un intermédiaire dans deux des équations. Faire disparaître cet intermédiaire avant de calculer la quantité de dihydrogène disponible.

> [!INDICATION]
> Partir du besoin final en moles d’eau et remonter la chaîne jusqu’au volume de liquide initial.

#### Solution

La somme des première et troisième décompositions élimine $4\mathrm{NH_3}$. Elle donne $4\mathrm{N_2H_4}\to4\mathrm{N_2}+8\mathrm{H_2}$, soit le même bilan unitaire que la deuxième réaction. Si la conversion en diazote et dihydrogène est complète, une mole d’hydrazine libère donc deux moles de dihydrogène. Or une mole de $\mathrm{H_2}$ donne une mole de $\mathrm{H_2O}$ lors de la combustion.

Les $600\ \mathrm L$ d’eau liquide correspondent à environ $600\ \mathrm{kg}$. On trouve successivement :

$$\begin{aligned}
n_{\mathrm{H_2O}}&\simeq\frac{600}{0{,}018}=3{,}33\times10^4\ \mathrm{mol},\\
n_{\mathrm{N_2H_4}}&=\tfrac12 n_{\mathrm{H_2O}}\simeq1{,}67\times10^4\ \mathrm{mol},\\
m_{\mathrm{N_2H_4}}&=n_{\mathrm{N_2H_4}}M_{\mathrm{N_2H_4}}\simeq533\ \mathrm{kg}.
\end{aligned}$$

À la masse volumique $1{,}02\ \mathrm{kg\,L^{-1}}$, cela donne **environ $523\ \mathrm L$ d’hydrazine**. Il s’agit d’un besoin idéal minimal : toute perte de dihydrogène ou conversion incomplète l’augmenterait.

### Q26
> [!INDICATION]
> La constante d’équilibre renseigne-t-elle sur la barrière qui sépare les réactifs des produits, ou sur la différence d’enthalpie libre entre ces états ?

#### Solution

La constante vérifie $\Delta_r G^\circ=-\mathcal R T\ln K^\circ$. L’iridium introduit une autre voie réactionnelle avec des barrières cinétiques différentes ; il ne change pas les potentiels chimiques standards des espèces du bilan. **À conditions imposées identiques, il ne change donc pas l’état d’équilibre.** Il permet de s’en approcher plus rapidement.

### Q27
> [!INDICATION]
> Dessiner séparément une face horizontale et le plan à mi-hauteur. Compter la part de chaque atome qui appartient à un seul cube.

> [!INDICATION]
> Chercher la direction du cube sur laquelle un atome de face est en contact avec deux atomes de sommet.

#### Solution

Une structure cubique à faces centrées diffère de la cubique centrée : il n’y a **pas** de centre atomique au centre du cube. Voici les couches vues de dessus, avec les mêmes coordonnées horizontales dans les deux dessins :

```text
face inférieure ou supérieure      couche à mi-hauteur
          ● · ●                           · ● ·
          · ● ·                           ● · ●
          ● · ●                           · ● ·
```

Les huit sommets sont partagés entre huit cubes, les six centres de face entre deux cubes. La maille contient donc en propre $8/8+6/2=4$ atomes. Pour une arête $a$ :

$$\rho_{\mathrm{Ir}}a^3=\frac{4M_{\mathrm{Ir}}}{\mathcal N_A}.$$

Le long d’une diagonale de face, on rencontre un rayon de l’atome de sommet, un diamètre de l’atome de face, puis un rayon du sommet opposé. Donc $\sqrt2\,a=4r$, et :

$$\boxed{r=\frac{1}{2\sqrt2}\left(\frac{4M_{\mathrm{Ir}}}{\rho_{\mathrm{Ir}}\mathcal N_A}\right)^{1/3}}.$$

La densité donne $\rho_{\mathrm{Ir}}=22{,}5\times10^3\ \mathrm{kg\,m^{-3}}$. Pour aller jusqu’au nombre, il manque $M_{\mathrm{Ir}}$ dans les données reproduites. **Complément du tableau périodique** : avec $192{,}2\ \mathrm{g\,mol^{-1}}$, on trouve $a\simeq3{,}84\times10^{-10}\ \mathrm m$ et **$r\simeq1{,}36\times10^{-10}\ \mathrm m$**. Le seul nombre d’Avogadro ne permet pas de remplacer cette masse molaire.

### Q28
> [!INDICATION]
> Conserver les coefficients de l’équation telle qu’elle est écrite. Dans la table, distinguer l’enthalpie standard de formation d’un corps simple de son entropie standard molaire.

#### Solution

On effectue pour chaque grandeur la somme « produits moins réactifs ». L’enthalpie standard de formation du dioxygène gazeux est nulle ; son entropie molaire ne l’est pas. Pour deux moles de $\mathrm{CO_2}$ réagissant suivant l’équation du sujet :

$$\begin{aligned}
\Delta_r H^\circ&=2(-111)-2(-394)=566\ \mathrm{kJ\,mol^{-1}},\\
\Delta_r S^\circ&=237+2(198)-2(214)=205\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$

Dans l’approximation d’Ellingham, ces deux nombres sont traités comme indépendants de la température. À $T=800+273{,}15\simeq1073\ \mathrm K$, on calcule alors :

$$\Delta_r G^\circ\simeq566\,000-1073\times205\simeq3{,}46\times10^5\ \mathrm{J\,mol^{-1}}.$$

La relation entre enthalpie libre standard et constante d’équilibre donne :

$$\boxed{K^\circ=\exp\left(-\frac{\Delta_r G^\circ}{\mathcal R T}\right)\simeq1{,}4\times10^{-17}}.$$

Le signe de $\Delta_r G^\circ$ et la petitesse de $K^\circ$ concordent. **La dissociation thermique du $\mathrm{CO_2}$ est très défavorisée** à cette température et à pression ordinaire. Cela ne veut pas dire qu’aucune molécule ne se dissocie, mais que l’équilibre simple n’est pas une source abondante de dioxygène.

### Q29
> [!INDICATION]
> Repérer d’abord dans quel sens la réaction absorbe de la chaleur. Confirmer avec le signe de la dérivée de $\ln K^\circ$.

#### Solution

Dans le sens écrit, la réaction consomme de l’énergie : $\Delta_r H^\circ>0$. La loi de van ’t Hoff donne :

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_r H^\circ}{\mathcal R T^2}>0.$$

**Refroidir diminue donc $K^\circ$.** À partir de l’équilibre, à pression fixée, le déplacement se fait vers la gauche : le monoxyde de carbone et le dioxygène tendent à reformer du dioxyde de carbone. C’est le sens exothermique.

### Q30
> [!INDICATION]
> Traduire « température maximale » en une hypothèse sur les échanges thermiques. Quel produit faut-il échauffer si les gaz purs sont en proportions stœchiométriques et la combustion complète ?

> [!INDICATION]
> Imaginer un chemin fictif : réaction à la température initiale, puis échauffement des produits sans réaction.

#### Solution

L’estimation usuelle est celle d’une **température de flamme adiabatique isobare**. On suppose la combustion complète de $\mathrm{H_2}+\tfrac12\mathrm{O_2}$ sans gaz inerte ; la matière finale correspondant à une mole de dihydrogène est une mole de vapeur d’eau. Dans une transformation isobare adiabatique sans autre travail que celui de pression, l’enthalpie se conserve.

Le chemin fictif sépare l’enthalpie de réaction, négative, de l’enthalpie d’échauffement, positive :

$$0=\Delta_r H^\circ(T_0)+\int_{T_0}^{T_f} C_{p,\mathrm{H_2O(g)}}(T)\,\mathrm dT.$$

Pour une application de référence avec les gaz initialement à $298\ \mathrm K$, on utilise $-242\ \mathrm{kJ\,mol^{-1}}$ et on extrapole le $C_p$ constant de la table. Il vient :

$$\boxed{T_f\simeq T_0+\frac{242\,000}{37}\simeq6{,}8\times10^3\ \mathrm K}.$$

**Ce nombre indique surtout la limite du calcul.** La table ne vaut que jusqu’à $1000\,^\circ\mathrm C$, et la vapeur ne resterait pas intégralement sous forme de molécules d’eau à la température obtenue. Il faudrait un bilan incluant la dissociation, des données à haute température et l’état initial réel pour déterminer une température physique précise. La chaleur dégagée par condensation en eau liquide ne doit pas être ajoutée à l’échauffement d’une flamme de vapeur.

## Partie VI — Peut-on cultiver des pommes de terre sur Mars ?

**VI.A — Métabolisme de la bactérie.** Le peroxyde a trois devenirs dans le modèle : il peut être produit, décomposé ou transporté. Le flux membranaire est une quantité **par seconde**, tandis que les lois enzymatiques donnent des quantités **par litre et par seconde**. Suivre les unités évite la plupart des erreurs de cette partie.

**VI.A.1 — Diffusion à travers la paroi**

### Q31
> [!INDICATION]
> Pour chaque analogue, donner un couple complet : quelle différence provoque quel débit ?

#### Solution

En **électricité**, une différence de potentiel $U_1-U_2$ est associée à un débit de charge, le courant, par $I=(U_1-U_2)/R_{\mathrm{él}}$. En **conduction thermique stationnaire**, une différence de température $T_1-T_2$ est associée à une puissance transférée par $\Phi=(T_1-T_2)/R_{\mathrm{th}}$.

Ici, le rôle de la tension est tenu par $C_i-C_e$, et celui du courant par le flux molaire sortant $\phi$. On écrit donc $\phi=(C_i-C_e)/R_p$. Dans les trois cas, **la résistance relie une différence entre deux bords à un débit total**, et non à un débit par unité de surface.

### Q32
> [!INDICATION]
> Écrire la loi de Fick locale. Dans la paroi sphérique, multiplier la densité de flux par l’aire de la sphère de rayon courant avant d’intégrer.

#### Solution

À la distance $r$ du centre, le vecteur densité de flux a pour composante radiale $j_r=-D\,\mathrm dC/\mathrm dr$. Aucune réaction n’est prise en compte dans la paroi. En régime stationnaire, toute la matière traversant une sphère doit donc traverser la suivante, ce qui rend $\phi=4\pi r^2j_r$ constant.

En séparant les variables, on intègre entre $C_i$ au rayon $R-e$ et $C_e$ au rayon $R$ :

$$C_i-C_e=\frac{\phi}{4\pi D}\int_{R-e}^{R}\frac{\mathrm dr}{r^2}.$$

L’identification à $R_p\phi$ donne :

$$\boxed{R_p=\frac{1}{4\pi D}\left(\frac{1}{R-e}-\frac{1}{R}\right)=\frac{e}{4\pi D R(R-e)}}.$$

Le signe est cohérent : la résistance est positive et une concentration plus forte à l’intérieur produit un flux sortant.

### Q33
> [!INDICATION]
> Comparer les aires des deux faces de la paroi lorsque son épaisseur devient très petite devant le rayon.

#### Solution

Pour $e/R\ll1$, on peut remplacer $R-e$ par $R$ dans le produit du dénominateur, après avoir effectué la différence de Q32 :

$$\boxed{R_p\simeq\frac{e}{4\pi DR^2}}.$$

On retrouve une résistance de couche plane $e/(DS)$ où $S=4\pi R^2$. Une grande épaisseur s’oppose au passage ; une grande surface ou une forte diffusivité le facilite. Ce contrôle physique fixe le sens des trois dépendances.

### Q34
> [!INDICATION]
> Le rayon n’est pas tabulé, mais le volume l’est. Choisir un système d’unités compatible avec le coefficient $D$ fourni.

#### Solution

Le coefficient $D$ étant en $\mathrm{m^2\,s^{-1}}$, on convertit en mètres cubes : $3{,}2\times10^{-15}\ \mathrm L=3{,}2\times10^{-18}\ \mathrm{m^3}$. Avec le volume d’une sphère :

$$R=\left(\frac{3V_i}{4\pi}\right)^{1/3}\simeq0{,}91\ \mathrm{\mu m}.$$

La paroi de $9\ \mathrm{nm}$ représente environ un centième de ce rayon. La formule simplifiée est donc adaptée :

$$\boxed{R_p\simeq\frac{9\times10^{-9}}{4\pi(2{,}0\times10^{-13})(9{,}1\times10^{-7})^2}\simeq4{,}3\times10^{15}\ \mathrm{s\,m^{-3}}}.$$

> [!PIEGE]
> Avec cette valeur SI, $\phi$ est en $\mathrm{mol\,s^{-1}}$ si $C$ est en $\mathrm{mol\,m^{-3}}$. Pour employer des $\mathrm{mol\,L^{-1}}$, la résistance numérique devient $4{,}3\times10^{12}\ \mathrm{s\,L^{-1}}$.

### Q35
> [!INDICATION]
> Quelle quantité de peroxyde est contenue dans le compartiment intérieur ? Écrire sa variation en considérant seulement ce qui traverse la membrane.

#### Solution

L’intérieur est homogène et de volume pratiquement égal à $V_i$ à l’approximation de paroi mince. Il contient $V_i C_i$ moles de peroxyde. Une mole qui sort de la bactérie est une mole en moins à l’intérieur. Avec la convention de flux sortant :

$$\frac{\mathrm d(V_i C_i)}{\mathrm dt}=-\frac{C_i-C_e}{R_p}.$$

À volume constant, on obtient $\mathrm dC_i/\mathrm dt=-(C_i-C_e)/(R_pV_i)$ pour la seule diffusion. **Le coefficient cherché est l’inverse du produit résistance–volume.** On utilise la résistance stationnaire de la paroi comme une relation instantanée entre les deux compartiments : c’est l’approximation quasi stationnaire pour la paroi, non pour toute la cellule.

### Q36
> [!INDICATION]
> Tester d’abord le signe avec une bactérie initialement plus concentrée que son environnement. Remplacer ensuite le volume et la résistance par leurs expressions géométriques.

#### Solution

Si $C_i>C_e$, du peroxyde sort et $C_i$ diminue. Il faut le **signe négatif** devant $k_d(C_i-C_e)$. Avec le volume total utilisé pour représenter la cellule :

$$k_d=\frac{4\pi D R(R-e)}{eV_i}=\frac{3D(R-e)}{eR^2}.$$

À l’ordre dominant en $e/R$, il vient :

$$\boxed{k_d\simeq\frac{3D}{eR}\simeq73\ \mathrm{s^{-1}}}.$$

Le produit $V_iR_p$ a bien la dimension d’un temps. Pour un extérieur imposé et en l’absence de réactions, l’écart de concentration décroîtrait avec un temps caractéristique voisin de $1/k_d\simeq0{,}014\ \mathrm s$. Prendre le volume intérieur strict plutôt que le volume total ne change pas le résultat à l’ordre dominant.

**VI.A.2 — Cinétique michaelienne**

### Q37
> [!INDICATION]
> Examiner les deux termes additionnés au dénominateur, puis chercher à quelle concentration la vitesse atteint la moitié de sa limite.

#### Solution

Dans $v=v_{\max}[S]/([S]+K_M)$, la somme impose que $K_M$ ait la même dimension que $[S]$ : **c’est une concentration**, par exemple en $\mathrm{mol\,L^{-1}}$. Pour $[S]=K_M$, le numérateur est $v_{\max}K_M$ et le dénominateur $2K_M$, d’où $v=v_{\max}/2$.

Cela donne deux régimes utiles pour la suite. À faible concentration, la pente est $v_{\max}/K_M$. À forte concentration, la vitesse tend vers $v_{\max}$ et ne croît presque plus avec le substrat. **La concentration de demi-saturation sépare ces deux comportements.**

**VI.A.3 — Dynamique du peroxyde d’hydrogène**

### Q38
> [!INDICATION]
> Utiliser le nombre d’oxydation usuel de H et la neutralité des molécules. Comparer les deux destins possibles de l’oxygène du peroxyde.

#### Solution

H est au degré $+\mathrm I$ dans l’eau et dans le peroxyde. Par neutralité, l’oxygène est à $-\mathrm I$ dans $\mathrm{H_2O_2}$ et à $-\mathrm{II}$ dans $\mathrm{H_2O}$. Dans le corps simple $\mathrm{O_2}$, son degré est nul.

Une partie de l’oxygène passe de $-\mathrm I$ à $-\mathrm{II}$ : elle est réduite. Une autre passe de $-\mathrm I$ à 0 : elle est oxydée. **La même espèce initiale fournit un produit réduit et un produit oxydé : c’est une dismutation.**

### Q39
> [!INDICATION]
> Associer le couple de potentiel le plus élevé à la réduction. Après addition des demi-équations, comparer les coefficients obtenus à l’équation exacte de la question.

#### Solution

Écrivons les deux demi-équations en milieu acide :

$$\begin{aligned}
\mathrm{H_2O_2}+2\mathrm{H^+}+2e^-&\longrightarrow 2\mathrm{H_2O},\\
\mathrm{H_2O_2}&\longrightarrow\mathrm{O_2}+2\mathrm{H^+}+2e^-.
\end{aligned}$$

Pour leur somme, deux électrons sont échangés et la différence de potentiels standards vaut $1{,}77-0{,}69=1{,}08\ \mathrm V$. L’enthalpie libre standard de cette somme est donc $-2F\times1{,}08\ \mathrm V$. Or le sujet écrit la réaction **par mole de peroxyde**, avec un demi-dioxygène. Son enthalpie libre de réaction est deux fois plus petite en valeur absolue.

Avec $\Delta_r G^\circ=-\mathcal R T\ln K^\circ$ :

$$\boxed{\log_{10}K^\circ=\frac{1{,}08\ \mathrm V}{(\mathcal R T/F)\ln10}\simeq18}.$$

La constante vaut donc environ **$10^{18}$** à la précision de la donnée électrochimique. L’équilibre favorise les produits ; une barrière cinétique peut néanmoins rendre la décomposition lente sans enzyme.

> [!PIEGE]
> $10^{36}$ serait l’ordre de grandeur de la constante pour **deux** peroxydes. Diviser les coefficients stœchiométriques par deux divise $\Delta_r G^\circ$ par deux, mais prend la racine carrée de $K^\circ$.

### Q40
> [!INDICATION]
> Faire un bilan pour une bactérie, puis un bilan pour tout le volume extérieur. Quel terme de la première équation traverse réellement la frontière du second système ?

> [!INDICATION]
> Contrôler les signes et les volumes en additionnant les deux bilans de **quantité de matière**, pas directement les deux dérivées de concentrations.

#### Solution

Notons $x$ la concentration interne, $y$ la concentration externe, et $v_j(x)=v_{\max}^j x/(K_M^j+x)$ la vitesse de consommation par l’enzyme $j$. La production métabolique augmente $x$, les deux enzymes le diminuent. Le flux sortant transporté par une bactérie vaut $V_i k_d(x-y)$. En divisant le bilan de la bactérie par $V_i$ :

$$\boxed{\dot x=k_p-v_{\mathrm{Ahp}}(x)-v_{\mathrm{Cat}}(x)-k_d(x-y)}.$$

L’extérieur reçoit $N$ fois le flux d’une bactérie ; en divisant par le volume $V_e$ et en utilisant $n=N/V_e$, il vient :

$$\boxed{\dot y=nV_i k_d(x-y)}.$$

Un contrôle utile consiste à sommer les quantités $NV_i x$ et $V_e y$. On vérifie :

$$\frac{\mathrm d}{\mathrm dt}(NV_i x+V_e y)=NV_i[k_p-v_{\mathrm{Ahp}}(x)-v_{\mathrm{Cat}}(x)].$$

Le terme d’échange a disparu. C’est indispensable : **la diffusion peut déplacer une molécule, mais ne peut pas la détruire**.

### Q41
> [!INDICATION]
> L’état stationnaire concerne les deux équations. Exploiter d’abord la plus courte, puis linéariser les lois enzymatiques au voisinage des faibles concentrations.

#### Solution

Lorsque les deux concentrations sont constantes, l’équation extérieure impose $x_{\mathrm{st}}=y_{\mathrm{st}}$ pour $n>0$. Le terme de diffusion disparaît alors de l’équation intérieure. Sous l’hypothèse $x_{\mathrm{st}}\ll K_M^j$, on peut remplacer $v_j$ par $(v_{\max}^j/K_M^j)x_{\mathrm{st}}$. Le bilan restant s’écrit :

$$k_p\simeq\left(\frac{v_{\max}^{\mathrm{Ahp}}}{K_M^{\mathrm{Ahp}}}+\frac{v_{\max}^{\mathrm{Cat}}}{K_M^{\mathrm{Cat}}}\right)x_{\mathrm{st}}.$$

Ainsi :

$$\boxed{x_{\mathrm{st}}\simeq\frac{k_p}{v_{\max}^{\mathrm{Ahp}}/K_M^{\mathrm{Ahp}}+v_{\max}^{\mathrm{Cat}}/K_M^{\mathrm{Cat}}}}.$$

> [!PIEGE]
> « Sans stress exogène » ne signifie pas que l’extérieur est maintenu artificiellement à $y=0$. Dans le milieu fermé de Q40, l’extérieur peut recevoir du peroxyde jusqu’à annulation du flux net.

### Q42
> [!INDICATION]
> Comparer les pentes initiales des deux lois, pas seulement leurs vitesses maximales. Après le calcul, vérifier les deux inégalités qui ont permis la linéarisation.

#### Solution

Pour Ahp, le rapport $6{,}6\times10^{-4}/(1{,}2\times10^{-6})$ vaut $550\ \mathrm{s^{-1}}$. Pour Cat, le rapport $0{,}49/(5{,}9\times10^{-3})$ ne vaut que $83\ \mathrm{s^{-1}}$. Avec $k_p=15\times10^{-6}\ \mathrm{mol\,L^{-1}\,s^{-1}}$ :

$$\boxed{x_{\mathrm{st}}\simeq\frac{15\times10^{-6}}{550+83}\ \mathrm{mol\,L^{-1}}\simeq24\ \mathrm{nmol\,L^{-1}}}.$$

Cette concentration vaut environ 2 % du $K_M$ de Ahp et $4\times10^{-6}$ de celui de Cat. Les **deux hypothèses de faible concentration sont cohérentes**. Bien que la catalase possède de loin la plus grande vitesse maximale, c’est Ahp qui élimine le plus de peroxyde dans ce régime : elle représente environ $550/633$ de la pente totale.

**VI.B — Situation de stress oxydant.** On passe dans le régime opposé : les enzymes sont presque saturées. Il faut alors distinguer la vitesse de réaction par litre de cellules de la vitesse de disparition par litre de milieu extérieur.

### Q43
> [!INDICATION]
> Comparer la concentration imposée aux deux constantes de Michaelis. Que devient la partie chimique de l’équation intérieure ?

> [!INDICATION]
> Si les deux concentrations se suivent, le peroxyde détruit dans les cellules doit être remplacé depuis l’extérieur. Pour calculer la variation commune, utiliser le bilan total de Q40.

#### Solution

À $x\simeq1\ \mathrm{mol\,L^{-1}}$, on a $x\gg K_M^{\mathrm{Cat}}$ et $x\gg K_M^{\mathrm{Ahp}}$. Chaque vitesse enzymatique est donc presque égale à sa valeur maximale. Notons le débit chimique net par unité de volume intérieur :

$$q=v_{\max}^{\mathrm{Cat}}+v_{\max}^{\mathrm{Ahp}}-k_p\simeq0{,}491\ \mathrm{mol\,L^{-1}\,s^{-1}}.$$

Dans l’équation intérieure, la partie réactionnelle seule vérifie $(\mathrm dx/\mathrm dt)_{\mathrm{chim}}\simeq-q$. L’équation approchée **avec transport** devient :

$$\boxed{\dot x\simeq-q+k_d(y-x)}.$$

Le petit écart $y-x$ maintient un flux entrant qui compense largement la destruction locale. Si l’on souhaite éliminer cette différence non mesurée, on additionne les **quantités** dans les deux compartiments et on pose $x\simeq y\simeq C$ dans la quantité totale. Avec $b=NV_i/V_e=nV_i$, il vient :

$$(1+b)\dot C\simeq-bq.$$

Cette seconde forme décrit la décroissance observée de la concentration commune. À la différence de la vitesse de réaction locale, elle dépend de la fraction de volume occupée par les bactéries.

> [!PIEGE]
> Imposer exactement $x=y$ dans le **flux** ferait prédire $\dot y=0$, alors que le réservoir extérieur se vide. « Diffusion non limitante » autorise à négliger un écart de concentration relatif, pas à supprimer le transport de matière.

### Q44
> [!INDICATION]
> La vitesse maximale est fournie en moles par litre et par seconde. Par quel volume faut-il la multiplier pour compter des moles par seconde dans une bactérie ?

#### Solution

Les deux enzymes agissent dans le même volume cellulaire. La décomposition brute par bactérie et par seconde vaut :

$$\dot n_{\mathrm{déc}}\simeq(3{,}2\times10^{-15}\ \mathrm L)(0{,}49+0{,}00066)\ \mathrm{mol\,L^{-1}\,s^{-1}}.$$

D’où **$\dot n_{\mathrm{déc}}\simeq1{,}6\times10^{-15}\ \mathrm{mol\,s^{-1}}$ par bactérie**. Si l’on cherche la disparition nette de peroxyde, on retranche la petite production $V_i k_p$ : elle ne change pas les chiffres retenus. À saturation, la catalase domine, contrairement au régime physiologique de Q42.

### Q45
> [!INDICATION]
> Choisir un litre de milieu extérieur comme base de comptage. Combien contient-il de bactéries dans chacun des deux cas ?

> [!INDICATION]
> Vérifier si les enzymes restent saturées à la fin de l’intervalle demandé. Une loi de demi-vie exponentielle est-elle alors appropriée ?

#### Solution

Dans un litre, il y a respectivement $10^{10}$ et $10^{12}$ bactéries. Le rapport entre volume cellulaire cumulé et volume extérieur vaut donc $b=3{,}2\times10^{-5}$ ou $3{,}2\times10^{-3}$. On peut négliger le stockage intracellulaire devant le stock extérieur. La vitesse nette par litre de milieu est alors pratiquement $nV_iq$.

À mi-décomposition, la concentration vaut encore environ $0{,}5\ \mathrm{mol\,L^{-1}}$, bien au-dessus des deux $K_M$. La vitesse est donc approximativement **constante**, et non proportionnelle au stock restant. Il suffit de diviser la concentration à décomposer par la vitesse volumique :

$$t_{1/2}\simeq\frac{0{,}5\ \mathrm{mol\,L^{-1}}}{nV_iq}.$$

| Densité annoncée | Disparition nette par litre et par seconde | Temps nécessaire |
|---|---:|---:|
| $10^7\ \mathrm{mL^{-1}}$ | $1{,}57\times10^{-5}\ \mathrm{mol\,L^{-1}\,s^{-1}}$ | **$3{,}2\times10^4\ \mathrm s$, soit $8{,}8\ \mathrm h$** |
| $10^9\ \mathrm{mL^{-1}}$ | $1{,}57\times10^{-3}\ \mathrm{mol\,L^{-1}\,s^{-1}}$ | **$3{,}2\times10^2\ \mathrm s$, soit $5{,}3\ \mathrm{min}$** |

La multiplication de la densité par cent multiplie par cent la capacité totale de décomposition. **Le calcul donne une durée si les bactéries restent actives ; il ne prédit pas qu’elles survivent.** Le modèle ne contient ni loi de mortalité, ni évolution de l’activité enzymatique, ni description complète d’un sol martien.

## Bilan

- **Définir le système avant d’écrire le bilan.** Le gaz d’une combinaison, le fluide d’une pompe à chaleur, une bactérie et l’ensemble du milieu n’ont pas les mêmes échanges. En Q43, changer de système explique pourquoi deux vitesses de décroissance très différentes sont toutes deux pertinentes.
- **Conserver la géométrie dans le calcul.** Pour la traînée, utiliser la surface projetée ; pour un moment, la distance à la droite d’action ; pour une résistance, la surface de traversée au rayon courant ; pour un transfert, les positions à la bonne date.
- **Vérifier l’approximation après le calcul.** Le rapport $e/R$ justifie une paroi mince, les rapports $x/K_M$ justifient deux régimes cinétiques opposés, alors que la température de flamme calculée invalide l’extrapolation quantitative de la table.
- **Distinguer ce qu’un modèle exclut de ce qu’il ne traite pas.** Le vent ne renverse pas le cylindre modélisé, les 549 jours ne conviennent pas à deux Hohmann raccordés, et une activité enzymatique théorique ne garantit pas une culture viable. Chacune de ces conclusions a un périmètre précis.
