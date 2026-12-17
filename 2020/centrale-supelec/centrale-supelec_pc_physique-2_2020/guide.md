# Centrale-Supélec PC — Physique 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Pourquoi un bateau rapide laisse-t-il parfois un sillage plus étroit que les $19{,}47^\circ$ prédits par Kelvin ?** Pour répondre, il faut distinguer trois mesures : la direction des crêtes sur l'eau, celle dans laquelle voyage un paquet de vagues et celle du maximum d'intensité sur la photographie.

- **Partie I, Q1 à Q21.** On passe d'une image aux grandeurs physiques du problème, puis on estime un bilan de puissance. Les questions de gravitation et d'optique sur SPOT forment un ensemble autonome.
- **Partie II, Q22 à Q40.** On linéarise les équations d'un liquide parfait autour de l'équilibre hydrostatique. La difficulté est de traduire les propriétés de la surface libre en conditions aux limites.
- **Partie III, Q41 à Q61.** L'acoustique fournit un premier exemple de sillage en V. La construction doit être modifiée pour l'eau : un paquet d'ondes n'y suit pas une crête.

**Organisation possible des 4 heures, calculatrice autorisée.** Consacrer environ 10 minutes au survol de l'article et du sujet, 70 minutes à la partie I, 65 à la partie II, 80 à la partie III et 15 à la relecture. Ne pas laisser une lecture d'image incertaine bloquer l'optique, ni une difficulté sur la surface libre empêcher la géométrie finale : les relations de dispersion y sont rappelées. Q1–Q3, Q15–Q20, Q22–Q30 et Q50–Q53 mobilisent des résultats de cours directement accessibles.

**Source disponible.** Les légendes et les données techniques subsistent, mais pas les détails mesurables de la photographie. Une valeur issue d'une légende, une valeur calculée à partir d'une mesure et une hypothèse d'ordre de grandeur sont signalées comme telles.

## Partie I — Analyse des données de sillages

Le fil directeur est le choix de l'échelle : longueur de coque pour l'écoulement, longueur d'onde pour une vague, taille du pixel pour une image. Les trois ne sont pas interchangeables.

**I.A – Généralités**

### Q1
> [!INDICATION]
> Identifier la vitesse à laquelle le dénominateur du nombre de Froude permet de comparer celle du bateau.

#### Solution

Dans l'article, $\mathrm{Fr}$ compare la vitesse $U$ du bateau à la vitesse des ondes dont la longueur d'onde est de l'ordre de $L$. Or $\mathrm{Fr}=U/\sqrt{gL}$. L'échelle cherchée est donc

$$\boxed{v_\varphi(L)\sim\sqrt{gL}.}$$

Il ne s'agit pas d'une égalité entre célérités. En eau profonde, la partie II donnera un facteur $1/\sqrt{2\pi}$ si l'on prend exactement $\lambda=L$.

### Q2
> [!INDICATION]
> Partir du repos et faire le bilan du travail du poids jusqu'au point d'arrivée.

#### Solution

Sur une descente de hauteur $L$, le poids fournit le travail positif $mgL$. En chute libre, c'est la seule force et la vitesse initiale est nulle. Le théorème de l'énergie cinétique donne

$$\frac12 mv_f^2=mgL.$$

On obtient **$v_f=\sqrt{2gL}$**. Dans la chute comme dans l'onde, $g$ et $L$ définissent l'échelle de vitesse $\sqrt{gL}$. Le facteur numérique dépend du mouvement étudié.

### Q3
> [!INDICATION]
> Comparer deux termes de l'équation du mouvement d'un fluide visqueux en leur associant les échelles $U$ et $L$.

#### Solution

L'accélération convective, multipliée par $\rho$, a pour échelle $\rho U^2/L$. La force visqueuse par unité de volume, qui fait intervenir deux dérivées spatiales de la vitesse, a pour échelle $\eta U/L^2$. Leur rapport est le **nombre de Reynolds** :

$$\boxed{\mathrm{Re}=\frac{\rho UL}{\eta}=\frac{UL}{\nu}.}$$

Ici $\eta$ est la viscosité dynamique et $\nu=\eta/\rho$ la viscosité cinématique. À petite valeur de ce rapport, la viscosité domine l'inertie convective à l'échelle considérée.

**I.B – Observation des sillages**

### Q4
> [!INDICATION]
> Commencer par les grandeurs purement géométriques : identifier un étalon de longueur, les deux extrémités de la coque, l'axe et les bords du V.

> [!INDICATION]
> Pour la vitesse, chercher de quelle distance et de quel angle parlent les relations (I.1). Une direction de propagation se lit normalement aux crêtes.

#### Solution

**Étalonner, puis mesurer la coque.** Sur un panneau de la figure, soit $b$ la longueur à la règle d'une barre cotée $S$ mètres. Un millimètre de papier représente $S/b$ mètres si $b$ est en millimètres. Sur ce même panneau, une coque de longueur graphique $\ell$ a donc pour longueur réelle

$$L=S\frac{\ell}{b}.$$

La mesure va de la poupe à la proue, pas jusqu'à la fin du remous blanc. Si le bateau est mesuré sur un agrandissement sans barre métrique, relever d'abord un segment commun aux deux panneaux pour transférer l'étalonnage. Pour l'incertitude, délimiter les positions plausibles de chaque extrémité. Si les lectures sont encadrées par $\ell_{\min},\ell_{\max}$ et $b_{\min},b_{\max}$, alors

$$\frac{S\ell_{\min}}{b_{\max}}\le L\le\frac{S\ell_{\max}}{b_{\min}}.$$

Le milieu de l'intervalle et sa demi-largeur donnent une estimation simple et son incertitude de lecture.

**Demi-angle du V.** Prendre le sommet comme origine et la bissectrice comme axe arrière. À une distance $d$ le long de l'axe, relever la largeur totale $2w$ du V perpendiculairement à cet axe. Alors $\alpha=\arctan(w/d)$. On peut aussi ajuster une droite sur chaque branche, mesurer l'angle entre les deux droites et le diviser par deux. Refaire le tracé avec les bords plausibles des branches brillantes fournit un intervalle.

**Vitesse du bateau.** Choisir un train de crêtes localement parallèles et tracer leur normale. Sur cette normale, mesurer la distance $s$ entre la première et la dernière de $n+1$ crêtes consécutives. On a $\lambda=s/n$. Relever l'angle $\theta$ entre la normale et l'axe d'avancement. Comme $\lambda_g=\lambda/\cos^2\theta$, la première relation (I.1) donne

$$\boxed{U=\frac{\sqrt{g\lambda/(2\pi)}}{\cos\theta}.}$$

Une estimation au premier ordre des contributions maximales à l'erreur relative est

$$\frac{\Delta U}{U}\lesssim\frac{\Delta\lambda}{2\lambda}+|\tan\theta|\,\Delta\theta,$$

avec $\Delta\theta$ en radians. Une mesure directe de la longueur d'onde de la composante axiale, si elle est visible, évite la mesure angulaire.

**Que peut-on chiffrer ici ?** La légende de l'annexe 1 situe le demi-angle de son exemple du lac Ontario vers **$9^\circ$**. En revanche, les longueurs graphiques, les crêtes et leurs orientations ne figurent pas dans l'extraction de la photographie de la figure 3. On ne peut pas y obtenir une mesure de $L$, de $U$ ou des barres d'incertitude.

> [!PIEGE]
> $\alpha$ est l'angle d'une branche du V avec l'axe arrière. $\theta$ est l'angle d'une **normale aux crêtes** avec la direction d'avancement. Mettre $\cos\alpha$ dans la formule de vitesse revient à exploiter le mauvais angle.

### Q5
> [!INDICATION]
> Lire les deux intitulés d'axes du graphique de l'annexe, puis chercher si la longueur d'onde et la longueur du bateau interviennent par un rapport.

#### Solution

Le point à placer a pour coordonnées $(U/\sqrt{gL},\alpha)$, avec $\alpha$ en degrés. En remplaçant $U$ par l'expression de Q4, il vient

$$\boxed{\mathrm{Fr}=\frac{1}{\cos\theta}\sqrt{\frac{\lambda}{2\pi L}}.}$$

Ainsi, si la coque et les crêtes sont lisibles sur un même panneau, **le rapport de deux longueurs graphiques** suffit pour obtenir $\lambda/L$, même sans connaître l'échelle en mètres.

Le plateau mesuré est vers $19{,}5^\circ$ pour $\mathrm{Fr}\lesssim0{,}5$. Un angle de l'ordre des $9^\circ$ cités pour le lac Ontario relève plutôt de la branche décroissante. En raccordant grossièrement la loi en $1/\mathrm{Fr}$ au plateau près de $0{,}5$, on attendrait pour cet angle un Froude d'ordre unité. **C'est une inférence à partir de la tendance**, non la détermination indépendante de l'abscisse du bateau de la figure 3 ; celle-ci exige la photographie.

**I.C – Capillarité**

### Q6
> [!INDICATION]
> Imaginer que l'on déplace un côté mobile bordant une interface. Relier le travail nécessaire à l'aire que l'on vient de créer.

#### Solution

Si une aire supplémentaire $\mathrm dS$ est créée réversiblement à température et composition fixées, il faut fournir le travail $\gamma\,\mathrm dS$. L'unité de $\gamma$ est donc le **joule par mètre carré**. Sur un élément de ligne de longueur $\mathrm d\ell$, la norme de la force de tension vaut $\gamma\,\mathrm d\ell$ pour une interface. Elle est tangente à la surface et perpendiculaire à l'élément de ligne. D'où l'unité équivalente :

$$\boxed{\mathrm{J\,m^{-2}}=\mathrm{N\,m^{-1}}.}$$

### Q7
> [!INDICATION]
> Partir de l'unité de $\gamma$. Quelles puissances de la masse volumique, de la vitesse et de la longueur permettent de la retrouver ?

#### Solution

Écrivons le numérateur sous la forme $\rho^b U^c L^d$. Sa dimension est $M^b L^{-3b+c+d}T^{-c}$, à égaler à $MT^{-2}$, dimension de $\gamma$. La masse impose $b=1$, le temps $c=2$, puis la longueur $d=1$. À un facteur conventionnel près, le groupe recherché est

$$\boxed{\mathrm{We}=\frac{\rho U^2L}{\gamma}.}$$

On retrouve son sens physique en comparant une force inertielle d'échelle $\rho U^2 L^2$ et une force capillaire d'échelle $\gamma L$.

### Q8
> [!INDICATION]
> Faire apparaître $L$ et le nombre de Froude dans l'expression de Weber. Pour décider si la capillarité importe, une grande précision est-elle nécessaire ?

#### Solution

La substitution $U=\mathrm{Fr}\sqrt{gL}$ donne

$$\mathrm{We}=\frac{\rho g L^2}{\gamma}\,\mathrm{Fr}^2.$$

La figure manquante empêche de remplacer $L$ et $U$ par leurs valeurs mesurées. Pour évaluer l'échelle, prenons comme **référence**, et non comme mesure, la vedette de $L_0=52\ \mathrm{ft}$ mentionnée en Q14. Cela donne $L_0\simeq16\ \mathrm m$. À $\mathrm{Fr}=1$, la valeur de référence est

$$\mathrm{We}_0=\frac{\rho gL_0^2}{\gamma}\sim4\times10^7.$$

Pour le bateau réel, il faut multiplier cette évaluation par $(L/L_0)^2\mathrm{Fr}^2$. La conclusion $\mathrm{We}\gg1$ ne dépend pas d'un choix précis de la taille ou de la vitesse d'une telle vedette. **À l'échelle des grandes vagues du sillage, on néglige la tension de surface.** Une petite maquette et des rides centimétriques ne sont pas dans la même situation.

**I.D – Force de trainée de vague**

### Q9
> [!INDICATION]
> Comparer la répartition de la masse d'eau dans la vague à celle du même volume au repos.

#### Solution

La surface plane au repos minimise l'énergie potentielle de pesanteur. Former la vague revient à transférer une partie de l'eau des creux vers les bosses. En plus de l'énergie cinétique liée au mouvement de l'eau, on stocke donc de **l'énergie potentielle de pesanteur**. Ce mécanisme ne nécessite pas la compression de l'eau.

### Q10
> [!INDICATION]
> Travailler sur une tranche de largeur unité dans la direction de la crête. Évaluer la masse déplacée, puis la hauteur sur laquelle elle est soulevée.

#### Solution

Dans une période spatiale, la bosse occupe une largeur horizontale d'ordre $\lambda$ et une hauteur d'ordre $a$. Son volume par unité de longueur de crête est donc d'ordre $a\lambda$. Le centre de masse de l'eau déplacée a gagné une altitude d'ordre $a$. Le produit de la masse correspondante par $g$ et par cette élévation donne

$$\boxed{E'_p\sim\rho g a^2\lambda\quad\text{en }\mathrm{J\,m^{-1}}.}$$

On peut vérifier la dépendance en $a$ en intégrant l'énergie des colonnes verticales par rapport à l'état plat : par unité de longueur de crête, la différence est $\rho g\int_0^\lambda \zeta(x)^2\,\mathrm dx/2$. Creux et bosses contribuent avec le même signe à cette différence totale.

### Q11
> [!INDICATION]
> Chercher d'abord le temps séparant deux vagues successives. Pour la largeur, utiliser la seule échelle géométrique de la source retenue dans l'énoncé.

#### Solution

Dans le modèle d'ordre de grandeur de cette sous-partie, une vague progresse à une vitesse d'ordre $U$. Une période correspond au parcours d'une longueur d'onde, si bien que la fréquence de production est d'ordre **$U/\lambda$**.

La largeur demandée est celle de la portion de crête alimentée par le bateau, non la distance entre deux crêtes. Toutes les dimensions de la source étant représentées par une seule échelle dans ce modèle, on prend pour cette largeur un ordre de grandeur **$L$**. Ce n'est pas une affirmation sur la largeur du V très loin derrière le bateau.

### Q12
> [!INDICATION]
> Passer successivement d'une énergie par mètre de crête à une énergie par vague, puis à une énergie par seconde.

> [!INDICATION]
> Relier la puissance perdue par le navire au travail de la force qui s'oppose à son mouvement.

#### Solution

L'énergie cinétique moyenne est égale à l'énergie potentielle moyenne ; pour une proportionnalité cela ne change rien. L'énergie totale d'une vague est ainsi de l'ordre de $\rho g a^2\lambda L$. Multiplions par le nombre $U/\lambda$ de vagues produites par seconde : la longueur d'onde disparaît et l'on obtient

$$\boxed{P_{\rm vagues}\sim\rho g a^2LU.}$$

Le travail résistant par unité de temps sur le bateau vaut $-FU$ pour une force de norme $F$. La puissance positive communiquée aux vagues est son opposée, d'où

$$\boxed{F\sim\rho g a^2 L.}$$

> [!PIEGE]
> L'absence de $U$ explicite dans l'expression de $F$ ne signifie pas que la traînée réelle est indépendante de la vitesse : l'amplitude $a$ produite par la coque dépend elle-même du régime de navigation.

### Q13
> [!INDICATION]
> Choisir une amplitude petite devant la longueur d'onde et distinguer les facteurs mesurés de ceux que l'on doit supposer. Tester la sensibilité à l'amplitude.

#### Solution

À titre d'estimation, choisissons **$a\sim0{,}5\ \mathrm m$**, compatible avec des vagues de vedette de longueur d'onde de plusieurs mètres ou davantage. La formule à évaluer avec les lectures photographiques serait $\rho g(0{,}5\ \mathrm m)^2LU$.

À défaut de ces lectures, on peut chiffrer le coefficient pour la longueur de référence de Q8 et une vitesse de référence définie par $\mathrm{Fr}=1$. Cela donne $L_0\simeq15{,}85\ \mathrm m$ et $U_0=\sqrt{gL_0}\simeq12{,}5\ \mathrm{m\,s^{-1}}$. Ainsi,

$$\boxed{P_{\rm vagues}\sim5\times10^5\ \mathrm W
\left(\frac{a}{0{,}5\ \mathrm m}\right)^2
\frac{L}{L_0}\frac{U}{U_0}.}$$

On obtient quelques centaines de kilowatts pour les paramètres de référence ; le résultat propre à la photographie demande encore $L$ et $U$. Diviser l'amplitude supposée par deux divise déjà cette puissance par quatre. Une indication au kilowatt près ne serait pas justifiée.

### Q14
> [!INDICATION]
> Employer les conversions du sujet, puis préciser quelles puissances seraient égales dans un système propulsif idéal et lesquelles ne le sont pas sur un bateau réel.

#### Solution

Les 52 pieds correspondent à $52\times0{,}3048\ \mathrm m$, soit environ $16\ \mathrm m$. La puissance nominale du moteur, avec le cheval anglais de l'énoncé, vaut

$$P_{\rm nom}=715\times746\ \mathrm W\simeq533\ \mathrm{kW}.$$

C'est une échelle comparable à l'estimation de Q13 pour une vedette rapide de cette taille. Le rayonnement de vagues peut donc constituer **un poste important de la puissance propulsive** ; il n'y a pas lieu d'identifier ces deux puissances chiffre à chiffre. Une partie de la puissance mécanique est perdue dans la propulsion, une partie de la puissance utile combat d'autres traînées, et le moteur n'est pas nécessairement utilisé à pleine puissance.

**I.E – Imagerie satellitaire**

### Q15
> [!INDICATION]
> Écrire l'accélération normale du satellite en fonction de sa période. Depuis quel point faut-il mesurer le rayon de courbure ?

> [!INDICATION]
> Évaluer le champ gravitationnel du même astre à sa surface pour éliminer sa masse.

#### Solution

On se place dans le référentiel géocentrique supposé galiléen. La distance au centre de la Terre est $R=R_T+h$. Sur le cercle, le module de l'accélération est $(2\pi/T)^2R$. La force de gravitation est radiale, dirigée vers le centre ; après division par la masse du satellite,

$$\frac{4\pi^2R}{T^2}=\frac{\mathcal GM_T}{R^2}.$$

On en tire $T=2\pi\sqrt{R^3/(\mathcal GM_T)}$. À la surface de la Terre sphérique, en négligeant la rotation dans l'évaluation de $g$, le produit $\mathcal GM_T$ vaut $gR_T^2$. Finalement,

$$\boxed{T=2\pi\sqrt{\frac{(R_T+h)^3}{gR_T^2}}.}$$

Pour $R_T=6{,}38\times10^6\ \mathrm m$ et $h=694\times10^3\ \mathrm m$, on obtient $T\simeq5{,}92\times10^3\ \mathrm s$, soit **$98{,}6\ \mathrm{min}$**. L'écart à $98{,}79\ \mathrm{min}$ est d'environ deux dixièmes de pour cent. Ce satellite d'orbite basse décrit près de quinze tours par jour ; il n'est pas géostationnaire.

### Q16
> [!INDICATION]
> Dessiner un rayon de visée vers chacun des deux bords d'un pixel au sol, près de la verticale du satellite.

#### Solution

La distance de l'instrument au terrain, en visée au nadir, est **$h$**, et non $R_T+h$ comme dans le calcul d'orbite. Comme $r\ll h$, l'angle entre les deux rayons est $\theta_r\simeq r/h$. Avec le pas au sol annoncé pour les images SPOT, $r=1{,}5\ \mathrm m$, on trouve

$$\boxed{\theta_r\simeq2{,}2\ \mathrm{\mu rad}.}$$

C'est l'angle correspondant à un pixel du produit livré. Sa définition ne fait pas encore intervenir la diffraction.

### Q17
> [!INDICATION]
> Pour un objet très lointain, comparer la dimension de l'image dans le plan focal à l'angle sous lequel est vu l'objet.

#### Solution

Pour deux directions séparées de $\theta_r$, les centres des images dans le plan focal sont distants d'environ $f\theta_r$. Si cette distance est celle d'un pixel physique $r_p=12\ \mathrm{\mu m}$, alors

$$\boxed{f_{\rm équiv}\simeq\frac{r_p}{\theta_r}=\frac{hr_p}{r}\simeq5{,}6\ \mathrm m.}$$

Cette focale dépasse les dimensions du satellite. Pour autant, une grande focale n'exige pas un tube rectiligne aussi long : un télescope à miroirs peut replier le trajet lumineux.

Il existe une seconde vérification, indépendante de la compacité. L'annexe donne $N_O=16$ et $D=200\ \mathrm{mm}$, donc une focale instrumentale de **$3{,}2\ \mathrm m$**. À cette focale, un pixel physique de $12\ \mathrm{\mu m}$ correspondrait géométriquement à environ $2{,}6\ \mathrm m$ au sol. La dimension annoncée de $1{,}5\ \mathrm m$ concerne les **images produites** ; les indications ne permettent pas de l'interpréter comme la projection directe d'un seul pixel physique ni de préciser tout le traitement instrumental.

### Q18
> [!INDICATION]
> Se demander si rétrécir l'ouverture augmente ou diminue l'étalement d'un point lumineux.

#### Solution

La diffraction par une ouverture de diamètre $D$ donne une largeur angulaire de l'ordre de

$$\boxed{\theta_d\sim\frac{\lambda_o}{D}.}$$

Les angles sont en radians. Pour une pupille circulaire, la première extinction est à un angle $1{,}22\,\lambda_o/D$ de l'axe du faisceau. C'est un rayon angulaire ; le diamètre de la tache centrale est deux fois plus grand en mesure angulaire.

### Q19
> [!INDICATION]
> Faire passer la largeur angulaire de Q18 dans le plan du capteur et chercher le rapport géométrique défini dans l'annexe.

#### Solution

Le capteur est dans le plan focal : une taille angulaire $\theta$ petite devient une taille linéaire $f\theta$. La taille diffractée est donc proportionnelle à $f\lambda_o/D$. Le nombre d'ouverture $N_O=f/D$ étant égal à **16** pour les télescopes de l'annexe, on a bien

$$\boxed{r_d=A N_O\lambda_o.}$$

Le facteur $A$ englobe la convention utilisée pour définir la taille de l'image d'un point. Il vaut $2{,}44$ pour le diamètre entre premières extinctions d'une figure d'Airy.

### Q20
> [!INDICATION]
> Exprimer la longueur d'onde dans la même unité que le pas du capteur avant de comparer les deux tailles.

#### Solution

À $\lambda_o=0{,}600\ \mathrm{\mu m}$, le diamètre de la tache est

$$r_d=2{,}44\times16\times0{,}600\ \mathrm{\mu m}\simeq23\ \mathrm{\mu m}.$$

Ce diamètre est très proche de **deux pas de pixel** : $r_d/r_p\simeq1{,}95$. L'image d'un point n'est pas infiniment petite par rapport aux photosites. Diffraction et échantillonnage doivent donc être distingués lorsqu'on discute la résolution.

> [!PIEGE]
> Le diamètre d'une tache, la séparation de deux points selon le critère de Rayleigh et le pas d'une grille de pixels sont trois longueurs différentes.

### Q21
> [!INDICATION]
> Exprimer une même distance sur l'image une fois en mètres, une autre fois en pixels. Un simple grossissement à l'écran change-t-il la résolution de la prise de vue ?

#### Solution

On cherche **la distance au sol par pixel de l'image**. Sur un même panneau, notons $b_m$ la longueur graphique de la barre métrique indiquant $S$ mètres et $b_p$ celle du repère indiquant $n$ pixels. Le second repère couvre physiquement $S b_p/b_m$ mètres, d'où

$$\boxed{r=\frac{S}{n}\frac{b_p}{b_m}\quad\text{en mètres par pixel}.}$$

Si les repères sont sur deux agrandissements différents, il faut d'abord ramener les longueurs au même grossissement. Les seules inscriptions chiffrées du texte ne donnent pas $b_p/b_m$ ; aucune valeur mesurée de $r$ n'en résulte.

On comparerait le résultat à $1{,}5\ \mathrm{m/pixel}$ pour SPOT ou à $0{,}41\ \mathrm{m/pixel}$ pour GeoEye 1. Une résolution réellement submétrique indiquerait des détails plus fins que le pas du produit SPOT annoncé ; un simple rééchantillonnage ne crée pas de tels détails. On ne peut pas identifier un satellite sur le seul zoom d'affichage. En revanche, **la date exclut SPOT 7**, lancé après le cliché.

## Partie II — Modèle hydrodynamique des ondes de surface

Trois ingrédients ont des rôles distincts. L'équation d'Euler relie pression et vitesse ; l'incompressibilité fixe l'équation spatiale du potentiel ; le fond et la surface libre sélectionnent les solutions physiques.

**II.A – Champ des vitesses**

### Q22
> [!INDICATION]
> Faire disparaître de l'équation d'Euler tout terme qui requiert un mouvement du fluide.

#### Solution

À l'ordre zéro, le fluide est au repos et sa pression est $p_0$. Les accélérations locale et convective sont nulles. Le gradient de pression compense la force de pesanteur :

$$\boxed{\nabla p_0=\rho\vec g=-\rho g\vec u_z.}$$

La dérivée horizontale de $p_0$ est donc nulle, et sa dérivée verticale est négative avec la convention « $z$ vers le haut ».

### Q23
> [!INDICATION]
> Choisir comme point de référence un endroit où la pression au repos est connue.

#### Solution

L'intégration de $dp_0/dz=-\rho g$ donne $p_0=C-\rho gz$. Au repos la surface est en $z=0$, en contact avec l'air à pression imposée. Ainsi,

$$\boxed{p_0(z)=P_{\rm air}-\rho gz.}$$

Au fond, $z=-h$ et la pression dépasse bien celle de l'air de $\rho gh$. Quand une vague apparaît, on conserve cette fonction comme terme d'ordre zéro : c'est **$P=p_0+p_1$**, et non $p_0$ seul, qui doit satisfaire la condition à la surface déplacée.

### Q24
> [!INDICATION]
> Soustraire l'équation de repos de l'équation complète et compter le nombre de facteurs perturbés dans chaque terme restant.

#### Solution

Le gradient de $p_0$ et le poids se compensent exactement par Q22. Le terme convectif $(\vec v_1\cdot\nabla)\vec v_1$ contient deux facteurs de petite amplitude : il est du second ordre. À l'ordre un, il reste

$$\boxed{\rho\,\partial_t\vec v_1=-\nabla p_1.}$$

La masse volumique n'a pas été développée : elle est constante pour le liquide homogène incompressible de cette partie.

### Q25
> [!INDICATION]
> Si deux perturbations de pulsations différentes satisfont séparément l'équation, que se passe-t-il pour leur somme ?

#### Solution

L'équation est **linéaire** : toute superposition de solutions reste solution. De plus, ses coefficients ne dépendent pas du temps. Une décomposition temporelle en composantes de Fourier transforme donc le problème en une étude séparée pour chaque $\omega$. On utilise les exponentielles complexes pour dériver facilement et on prend la partie réelle pour revenir aux pressions et aux vitesses mesurables.

### Q26
> [!INDICATION]
> Appliquer d'un côté la dérivée temporelle, de l'autre le gradient spatial, en tenant compte de ce qui dépend ou non du temps.

#### Solution

Le facteur $\exp(j\omega t)$ est commun à la pression et à la vitesse. En le simplifiant, Euler linéarisée devient $j\rho\omega\vec v_{1,0}=-\nabla p_{1,0}$. D'où, pour une composante oscillante,

$$\boxed{\vec v_{1,0}=-\frac{\nabla p_{1,0}}{j\rho\omega}.}$$

Le gradient porte sur toute l'amplitude spatiale, qui peut dépendre à la fois de $x$ et de $z$.

### Q27
> [!INDICATION]
> Examiner la nature du champ vectoriel obtenu à Q26 avant de calculer son rotationnel composante par composante.

#### Solution

À $\omega$ non nul, la vitesse est le gradient d'une fonction scalaire, à savoir $-p_1/(j\rho\omega)$ en notation complexe. Le rotationnel d'un gradient étant nul, l'écoulement ondulatoire est **irrotationnel**. On choisit la convention

$$\boxed{\vec v_1=\nabla\phi,}$$

et la partie réelle du potentiel complexe décrit l'écoulement physique. Ajouter à $\phi$ une fonction du temps seule ne change pas la vitesse. Cette liberté servira à Q35.

> [!METHODE]
> L'équation linéarisée impose en général que le rotationnel de la vitesse soit constant dans le temps. Ici on étudie une perturbation oscillante du repos, pas un éventuel mouvement tourbillonnaire permanent superposé.

### Q28
> [!INDICATION]
> Utiliser la propriété du fluide qui impose une contrainte sur la divergence de la vitesse.

#### Solution

La conservation de la masse à masse volumique constante impose $\nabla\cdot\vec v_1=0$. Comme $\vec v_1=\nabla\phi$, on en déduit l'équation de Laplace :

$$\boxed{\Delta\phi=0.}$$

Elle porte sur les variables d'espace à chaque instant. La dépendance temporelle des ondes sera déterminée par la condition à la surface libre.

### Q29
> [!INDICATION]
> Chercher une autre situation où le flux est à la fois sans source et proportionnel au gradient d'un scalaire.

#### Solution

**Électrostatique.** Dans une région du vide dépourvue de charge, le champ électrique est à divergence nulle. Or $\vec E=-\nabla V$ en électrostatique. Le potentiel vérifie donc $\Delta V=0$, même si des charges extérieures à la région imposent des conditions aux limites non triviales.

**Conduction thermique.** Dans un matériau homogène de conductivité $\kappa$ constante, la loi de Fourier s'écrit $\vec j_Q=-\kappa\nabla T$. En régime stationnaire sans production volumique de chaleur, $\nabla\cdot\vec j_Q=0$ et donc $\Delta T=0$. La seule stationnarité ne suffirait pas s'il existait une source interne de chaleur.

### Q30
> [!INDICATION]
> Quelle composante de la vitesse ferait traverser le fond à l'eau ?

#### Solution

Le fond est horizontal, fixe et imperméable. La vitesse verticale y est donc nulle : $v_z(x,-h,t)=0$. En potentiel des vitesses, cela devient

$$\boxed{\partial_z\phi(x,-h,t)=0.}$$

Le modèle parfait n'impose pas que la vitesse tangentielle soit nulle ; seule la condition de non-pénétration est nécessaire.

### Q31
> [!INDICATION]
> Tester la compatibilité d'une vitesse qui divergerait à grande distance avec l'approximation utilisée depuis Q24.

#### Solution

La quantité physique en jeu est $\nabla\phi$, c'est-à-dire la vitesse de l'eau. L'onde est supposée représenter partout un petit écart au repos, de vitesse faible devant la célérité. Une vitesse qui augmenterait sans limite dans un sens de l'axe finirait par violer cette hypothèse. On retient donc **des gradients bornés pour tout $x$**, et pas seulement près de l'origine. Cette condition ne demande pas à une onde progressive harmonique de s'annuler à l'infini.

### Q32
> [!INDICATION]
> Après séparation, comparer une fonction de $x$ à une fonction de $z$. Choisir le signe de la constante de séparation en regardant d'abord le comportement horizontal.

> [!INDICATION]
> Pour appliquer la condition au fond, centrer les solutions verticales en $z=-h$.

#### Solution

Notons $G$ le facteur vertical pour le distinguer de l'accélération $g$. En substituant $f(x)G(z)e^{j\omega t}$ dans $\Delta\phi=0$, il vient $f''G+fG''=0$. On sépare :

$$\frac{f''}{f}=-\frac{G''}{G}.$$

La constante pour un mode propagatif doit donner une oscillation selon $x$. En effet, des exponentielles réelles ne pourraient garder une vitesse bornée à la fois en $+\infty$ et en $-\infty$, sauf solution triviale. On choisit $f''=-k^2 f$ avec $k>0$, et donc $G''=k^2G$.

La solution verticale s'écrit $G=B\cosh(k(z+h))+C\sinh(k(z+h))$. Au fond, la dérivée du premier terme est nulle et celle du second vaut $kC$. La condition d'imperméabilité impose $C=0$, d'où

$$\boxed{G(z)=B\cosh(k(z+h)).}$$

Le cas $k=0$, à dépendance horizontale au plus affine, ne représente pas la vague propagative recherchée.

### Q33
> [!INDICATION]
> Résoudre l'équation horizontale sans écarter d'avance l'un des deux sens de propagation.

#### Solution

Les solutions indépendantes de $f''+k^2 f=0$ sont, en écriture complexe, $e^{-jkx}$ et $e^{jkx}$. En absorbant la constante verticale dans leurs amplitudes, le mode général s'écrit

$$\boxed{\phi(x,z,t)=\cosh(k(z+h))
\left[C_+ e^{j(\omega t-kx)}+C_- e^{j(\omega t+kx)}\right].}$$

Le champ mesurable est la partie réelle. Une translation horizontale de $2\pi/k$ ne change pas la phase : **$k$ est le nombre d'onde, $k=2\pi/\lambda$**. La linéarité permet ensuite de superposer des modes compatibles avec les conditions aux limites.

### Q34
> [!INDICATION]
> Suivre d'abord une phase constante selon $x$, puis comparer le même mode à deux profondeurs différentes.

#### Solution

Pour $\omega>0$, la phase $\omega t-kx$ avance vers $+x$ et la phase $\omega t+kx$ vers $-x$. La solution rassemble donc deux ondes progressives opposées ; à amplitudes convenables elles donnent une onde stationnaire. Il n'y a pas de phase de propagation verticale dans cette solution.

Le facteur $\cosh(k(z+h))$ est minimal au fond et maximal à la surface. Pour comparer des profondeurs à amplitude de surface fixée, il faut le **normaliser** :

$$\frac{G(z)}{G(0)}=\frac{\cosh(k(z+h))}{\cosh(kh)}.$$

Quand $h$ tend vers l'infini à $z$ fixé, ce rapport tend vers $e^{kz}$. Le mouvement est ainsi concentré près de la surface sur une épaisseur d'ordre $1/k$ ; une vague courte pénètre moins en profondeur qu'une vague longue.

**II.B – Relation de dispersion**

### Q35
> [!INDICATION]
> Écrire Euler linéarisée sous forme de gradient nul. Une quantité indépendante de l'espace peut-elle encore dépendre du temps ?

> [!INDICATION]
> Il faut deux renseignements à la surface : la valeur de la pression et le fait qu'une particule de cette surface y reste.

#### Solution

En utilisant le potentiel dans Euler, en conservant la pression **totale**, on obtient

$$\nabla\big(\rho\partial_t\phi+P+\rho gz\big)=0.$$

La parenthèse vaut donc $C(t)$. Ajouter à $\phi$ une fonction du temps dont on choisit la dérivée permet de remplacer $C(t)$ par la constante $P_{\rm air}$ sans changer aucune vitesse. C'est la relation de Bernoulli au premier ordre.

**Condition dynamique.** Sur la surface $z=\zeta$, on a $P=P_{\rm air}$, la capillarité étant négligée. Il reste $\partial_t\phi(x,\zeta,t)+g\zeta=0$. Comme $\phi$ est déjà du premier ordre, remplacer $\zeta$ par zéro dans son point d'évaluation ne fait qu'une différence du second ordre. La condition devient

$$\partial_t\phi(x,0,t)+g\zeta(x,t)=0.$$

**Condition cinématique.** Une particule à la surface vérifie $z(t)=\zeta(x(t),t)$. En dérivant le long de sa trajectoire, on trouve $v_z=\partial_t\zeta+v_x\partial_x\zeta$. Le produit $v_x\partial_x\zeta$ est du second ordre ; ainsi $\partial_t\zeta=\partial_z\phi(x,0,t)$.

Dérivons maintenant la condition dynamique par rapport au temps et éliminons $\partial_t\zeta$. On obtient

$$\boxed{\partial_{tt}\phi(x,0,t)+g\partial_z\phi(x,0,t)=0.}$$

> [!PIEGE]
> Remplacer la surface réelle par $z=0$ trop tôt ferait disparaître le terme $g\zeta$. On applique d'abord la pression imposée à la **surface déplacée**, puis on linéarise.

### Q36
> [!INDICATION]
> Calculer à la surface le rapport de la dérivée verticale du mode à sa valeur. Comparer à l'effet d'une double dérivée temporelle.

#### Solution

Pour un mode de pulsation $\omega$, la dérivée temporelle seconde fournit le facteur $-\omega^2$. D'autre part, pour le facteur vertical de Q32,

$$\frac{G'(0)}{G(0)}=k\frac{\sinh(kh)}{\cosh(kh)}.$$

La condition de Q35 s'écrit $-\omega^2G(0)+gG'(0)=0$. Pour une amplitude non nulle, cela donne la **relation de dispersion**

$$\boxed{\omega^2=gk\tanh(kh).}$$

Le produit $kh$ est sans dimension ; $gk$ est bien homogène à une pulsation au carré.

### Q37
> [!INDICATION]
> Distinguer le déplacement d'une crête sinusoïdale de celui d'une enveloppe formée par des pulsations voisines.

#### Solution

Pour que $\omega t-kx$ reste constant, il faut $dx/dt=\omega/k$. Cette **vitesse de phase** est celle du motif sinusoïdal. La relation de Q36 fournit, pour $k$ et $\omega$ positifs,

$$\boxed{v_\varphi(k)=\sqrt{\frac{g}{k}\tanh(kh)}.}$$

Pour un paquet regroupant des nombres d'onde voisins, la variation de pulsation entre composantes satisfait $\delta\omega\simeq(\mathrm d\omega/\mathrm dk)\delta k$. L'enveloppe se déplace à la **vitesse de groupe**

$$\boxed{v_g=\frac{\mathrm d\omega}{\mathrm dk}.}$$

Elle décrit le déplacement d'une zone d'amplitude importante et, dans le modèle sans dissipation, le transport d'énergie du paquet. Ni l'une ni l'autre de ces vitesses ne désigne la vitesse oscillante d'une particule d'eau.

### Q38
> [!INDICATION]
> Prendre la limite à longueur d'onde fixée et identifier la limite de la fonction hyperbolique.

#### Solution

En eau profonde, $kh$ est grand, de sorte que $\tanh(kh)$ est pratiquement égal à un. Les relations se simplifient en

$$\boxed{\omega^2=gk,}$$

$$\boxed{v_\varphi=\sqrt{g/k}=\sqrt{g\lambda/(2\pi)}.}$$

Les grandes longueurs d'onde se propagent donc plus vite en phase que les petites : le milieu est dispersif pour ces ondes. On retrouve, en posant $\lambda=L$, l'échelle annoncée en Q1.

### Q39
> [!INDICATION]
> Écrire le quotient entre la célérité approchée et la célérité exacte avant d'imposer le pourcentage. Annoncer la valeur à laquelle l'erreur est rapportée.

#### Solution

La célérité à profondeur finie vaut $v_\varphi(h)=v_\infty\sqrt{\tanh(kh)}$, avec $v_\infty=\sqrt{g/k}$. L'approximation « eau profonde » surestime la vitesse. Si on rapporte l'erreur à la célérité exacte, l'inégalité à satisfaire est

$$\frac{v_\infty-v_\varphi(h)}{v_\varphi(h)}\le e.$$

Il en résulte $\tanh(kh)\ge(1+e)^{-2}$. La tangente hyperbolique étant croissante sur les réels, la profondeur seuil est

$$\boxed{h_\infty=\frac{\operatorname{artanh}((1+e)^{-2})}{k}.}$$

Pour $e=0{,}01$, il faut $kh\gtrsim2{,}30$. En divisant par $2\pi$ on obtient **$h_\infty/\lambda\simeq0{,}37$**. La règle pratique $h\ge\lambda/2$ serait donc suffisante, mais plus sévère que nécessaire pour ce critère.

Si l'on prend plutôt $v_\infty$ pour référence au dénominateur, la condition exacte est $\tanh(kh)\ge(1-e)^2$ ; le rapport arrondi à deux décimales reste $0{,}37$.

### Q40
> [!INDICATION]
> Considérer d'abord la vitesse à $k$ fixé. Puis, pour une onde qui arrive réellement à la côte, décider si c'est sa fréquence ou sa longueur d'onde qui reste imposée.

#### Solution

À $k$ donné, une profondeur plus faible donne une valeur plus petite de $\tanh(kh)$ : la vitesse de phase diminue. Pour suivre une onde qui s'approche d'un rivage en pente douce, la fréquence est imposée par la source et ne change pas sur une bathymétrie fixe. Dans $gk\tanh(kh)=\omega^2$, la diminution de $h$ impose alors une **augmentation de $k$**. La longueur d'onde raccourcit et la vitesse $\omega/k$ baisse.

Lorsque $kh\ll1$, on remplace $\tanh(kh)$ par $kh$. On trouve $\omega^2\simeq ghk^2$, soit

$$\boxed{v_\varphi\simeq\sqrt{gh}.}$$

Cette limite explique aussi la réfraction près des côtes : la partie d'un front qui entre d'abord en eau peu profonde ralentit. Les phénomènes de forte cambrure et de déferlement qui peuvent suivre excèdent l'approximation des petites vagues.

## Partie III — Sillages en V

Dans les deux constructions, il faut choisir un instant d'observation commun à tous les fronts. Pour le son, une seule célérité suffit. Pour l'eau, il faudra placer deux points différents sur une même direction d'émission.

**III.A – Cas des ondes acoustiques**

### Q41
> [!INDICATION]
> Identifier ce qui joue le rôle de déformation élastique dans une onde sonore, même en l'absence de surface libre.

#### Solution

L'eau de la partie II pouvait être supposée incompressible : la perturbation provenait du déplacement de l'interface dans le champ de pesanteur. Pour le son, le milieu subit localement des **compressions et détentes** ; on doit donc autoriser de petites variations de $\rho$. Une compressibilité faible mais non nulle suffit, ce qui n'empêche pas un liquide de transmettre le son.

### Q42
> [!INDICATION]
> Pour une masse fixée, traduire une diminution relative de volume en variation relative de masse volumique. Préciser la transformation thermodynamique retenue.

#### Solution

À masse fixée, $\mathrm d\rho/\rho=-\mathrm dV/V$. Le coefficient acoustique est la compressibilité **isentropique**, les petites compressions étant modélisées comme adiabatiques et réversibles :

$$\boxed{\chi_s=-\frac{1}{V}\left(\frac{\partial V}{\partial P}\right)_s
=\frac{1}{\rho}\left(\frac{\partial\rho}{\partial P}\right)_s.}$$

Elle est positive et s'exprime en $\mathrm{Pa^{-1}}$. L'équation de continuité signifie que l'augmentation locale de masse est l'opposé du flux net sortant par unité de volume :

$$\partial_t\rho+\nabla\cdot(\rho\vec v)=0.$$

Dans le modèle unidimensionnel cela donne $\partial_t\rho+\partial_x(\rho v)=0$.

### Q43
> [!INDICATION]
> Dresser une liste de trois lois : conservation de masse, quantité de mouvement et réponse de la masse volumique à la pression.

> [!INDICATION]
> Choisir ensuite les dérivations pour éliminer la pression en gardant la vitesse comme inconnue finale.

#### Solution

On perturbe l'état uniforme de repos en posant $\rho=\rho_0+\rho_1$, $P=P_0+p$, $v=v_1$. Les variations relatives de densité et de pression sont petites, et $|v_1|\ll c$. On ne garde qu'un seul facteur de perturbation dans chaque terme.

- **Masse :** dans le flux $\rho v$, on retient $\rho_0v_1$ et on omet $\rho_1v_1$. Ainsi $\partial_t\rho_1+\rho_0\partial_xv_1=0$.
- **Euler :** l'inertie locale est $\rho_0\partial_t v_1$ au premier ordre ; l'inertie convective est d'ordre deux. Le gradient de $P_0$ étant nul, $\rho_0\partial_t v_1=-\partial_xp$.
- **Loi du milieu :** le développement isentropique autour du repos donne $\rho_1=(\partial\rho/\partial P)_s p=\rho_0\chi_s p$.

La première et la troisième relation donnent $\partial_t p=-\partial_x v_1/\chi_s$. En dérivant l'équation d'Euler en temps, son membre de droite devient $-\partial_x\partial_t p$. On obtient l'équation cherchée :

$$\boxed{\partial_{tt}v_1-\frac{1}{\rho_0\chi_s}\partial_{xx}v_1=0.}$$

> [!METHODE]
> Les deux lois de conservation ne suffisent pas à relier trois champs perturbés. C'est la loi thermodynamique linéarisée qui ferme le système et qui fixe la célérité du son.

### Q44
> [!INDICATION]
> Identifier dans l'équation de propagation le coefficient d'une dérivée spatiale seconde, puis vérifier sa dimension.

#### Solution

Dans la forme $\partial_{tt}v_1-c^2\partial_{xx}v_1=0$, le coefficient de Q43 s'identifie à $c^2$. Ainsi

$$\boxed{c=\frac{1}{\sqrt{\rho_0\chi_s}}.}$$

À densité donnée, un milieu plus difficile à comprimer transmet donc plus vite la perturbation. Dans l'air à température ambiante on retient **$c\simeq3{,}4\times10^2\ \mathrm{m\,s^{-1}}$**.

### Q45
> [!INDICATION]
> Substituer un mode plan dans l'équation de d'Alembert et regarder si la vitesse obtenue varie avec la fréquence.

#### Solution

Pour $v_1\propto e^{j(\omega t-kx)}$, les dérivées secondes produisent respectivement $-\omega^2$ et $-k^2$. La propagation impose donc

$$\boxed{\omega^2=c^2 k^2.}$$

Pour une propagation vers $+x$ avec $\omega>0$, on a $\omega=ck$. La pente de $\omega(k)$ et le rapport $\omega/k$ sont tous deux égaux à $c$. Ainsi **le son est non dispersif dans ce modèle** : toutes les composantes d'un paquet voyageant dans le même sens ont la même célérité.

### Q46
> [!INDICATION]
> Placer les anciennes positions de la source, mais dessiner les fronts tels qu'ils sont **maintenant**, pas tels qu'ils étaient lors des émissions.

#### Solution

Voici une construction à la règle et au compas d'une coupe de la figure demandée. Orienter la trajectoire vers la droite et placer en $N$ la position actuelle de l'avion. Choisir un intervalle de temps graphique $\tau$ et utiliser le tableau :

| Âge du front | Position du centre à gauche de $N$ | Rayon du cercle à tracer |
|---|---:|---:|
| $\tau$ | $U\tau$ | $c\tau$ |
| $2\tau$ | $2U\tau$ | $2c\tau$ |
| $3\tau$ | $3U\tau$ | $3c\tau$ |

Les cercles représentent des coupes des sphères centrées aux points d'émission, immobiles dans le référentiel de l'air. Pour $U<c$, le rayon de chacun dépasse la distance de son centre à $N$. De plus, entre deux émissions, l'écart des centres est inférieur à la différence des rayons à l'instant d'observation : **les cercles sont emboîtés**. Leurs intersections avec l'axe sont rapprochées en avant du mobile et espacées à l'arrière.

### Q47
> [!INDICATION]
> Pour une émission périodique, comparer la distance parcourue par un front et celle parcourue par la source pendant une période.

#### Solution

Soit $T_0$ la période de la source. Pendant $T_0$, un front avance de $cT_0$ et la source de $UT_0$. À l'avant, la distance séparant deux fronts consécutifs est leur différence ; à l'arrière, c'est leur somme. Devant un observateur fixe dans l'air, les fronts passent à la vitesse $c$. Les fréquences perçues sur l'axe sont donc

$$\boxed{f_{\rm approche}=\frac{c}{(c-U)T_0}=\frac{f_0}{1-U/c},}$$

$$\boxed{f_{\rm éloignement}=\frac{c}{(c+U)T_0}=\frac{f_0}{1+U/c}.}$$

Le déplacement de la source **modifie l'espacement des fronts**, non la vitesse de propagation dans l'air : le son est perçu plus aigu à l'approche et plus grave à l'éloignement.

### Q48
> [!INDICATION]
> Reprendre le tableau de Q46 en renversant l'inégalité des vitesses. Chercher une droite passant par la position actuelle et tangente aux cercles.

#### Solution

Traçons par exemple trois cercles, de centres aux distances $U\tau$, $2U\tau$, $3U\tau$ derrière $N$, et de rayons respectifs $c\tau$, $2c\tau$, $3c\tau$. Comme $U>c$, **même l'extrémité avant de chaque cercle est derrière le mobile**. Les deux tangentes menées du point extérieur $N$ au premier cercle sont tangentes aux autres : les cercles se déduisent les uns des autres par dilatation de centre $N$.

La coupe de l'enveloppe est ainsi formée de deux demi-droites derrière $N$. En trois dimensions, l'enveloppe est un **cône de révolution de sommet $N$**, le cône de Mach.

### Q49
> [!INDICATION]
> Relier le point de tangence au centre du front sphérique. Où est l'angle droit ?

#### Solution

Considérons une émission de centre $C$, antérieure de $\tau$ à l'observation. Sa sphère a pour rayon $c\tau$, alors que $CN=U\tau$. Au point de tangence $A$, le rayon $CA$ est perpendiculaire à la génératrice $NA$. Dans le triangle rectangle $CAN$, l'angle entre la génératrice et l'axe arrière est l'angle en $N$, d'où

$$\sin\alpha=\frac{CA}{CN}=\frac{c}{U}.$$

Avec $M=U/c$, on en déduit **$\alpha=\arcsin(1/M)$**. Le cône est très ouvert juste au-dessus de Mach 1 et se resserre quand $M$ augmente. Le résultat fait intervenir un sinus, car le déplacement de l'avion est l'**hypoténuse**.

**III.B – Les ondes de surface**

### Q50
> [!INDICATION]
> Une translation perpendiculaire à la direction de propagation ne doit pas changer la phase d'une onde plane.

#### Solution

Avec la convention temporelle en $e^{j\omega t}$, on peut écrire $\zeta$ localement comme la partie réelle d'une amplitude multipliée par $e^{j\Phi}$. Pour un déplacement dans la direction de propagation, la phase spatiale doit compenser l'avance temporelle. D'où

$$\boxed{\Phi(\vec r,t)=\omega t-\vec k\cdot\vec r+\Phi_0.}$$

À un instant fixé, les lignes de crête sont perpendiculaires à $\vec k$. Cette propriété justifie la lecture de $\theta$ en Q4.

### Q51
> [!INDICATION]
> Décomposer le vecteur position depuis $O$ en une partie qui suit le navire et une partie mesurée à bord.

#### Solution

Le bateau quitte $O$ à $t=0$. La relation de Chasles donne $\vec r=\vec U t+\vec r'$. La phase exprimée avec la nouvelle position est

$$\Phi=(\omega-\vec k\cdot\vec U)t-\vec k\cdot\vec r'+\Phi_0.$$

Pour qu'une personne à position $\vec r'$ fixe voie une phase constante, le coefficient de $t$ doit s'annuler. La condition de stationnarité est donc

$$\boxed{\omega=\vec k\cdot\vec U.}$$

Les crêtes sont alors fixes dans le référentiel du bateau ; cela ne signifie pas que les particules de liquide y sont au repos.

### Q52
> [!INDICATION]
> Développer le produit scalaire en utilisant l'angle entre ses deux vecteurs, puis reconnaître un quotient de pulsation par un nombre d'onde.

#### Solution

Puisque $\theta$ est mesuré entre $\vec k$ et $\vec U$, la condition précédente s'écrit $\omega=Uk\cos\theta$. Le quotient $\omega/k$ étant la vitesse de phase,

$$\boxed{v_\varphi(k)=U\cos\theta.}$$

C'est la composante **normale aux crêtes** de la vitesse du bateau qui doit suivre leur progression. Pour une pulsation positive, la composante du vecteur d'onde vers l'avant est positive.

### Q53
> [!INDICATION]
> Combiner la stationnarité et la dispersion en eau profonde. Traiter l'onde axiale comme un cas particulier de la famille obtenue.

#### Solution

La dispersion $\omega^2=gk$ entraîne $v_\varphi^2=g/k$. En utilisant Q52, on en tire $k=g/(U^2\cos^2\theta)$. La longueur d'onde vaut donc

$$\lambda=\frac{2\pi U^2}{g}\cos^2\theta.$$

La composante qui se propage selon l'axe du bateau correspond à $\theta=0$. Sa longueur d'onde, notée $\lambda_g$ dans le sujet, est

$$\boxed{\lambda_g=\frac{2\pi U^2}{g}.}$$

En divisant la relation générale par celle du mode axial, puis en tenant compte du signe positif de $\cos\theta$, on retrouve

$$\boxed{\cos\theta=\sqrt{\lambda/\lambda_g}.}$$

Ainsi $\lambda_g$ est la plus grande longueur d'onde stationnaire pour cette vitesse.

### Q54
> [!INDICATION]
> Écrire les deux distances parcourues depuis l'émission pendant le même temps. Chercher quelle projection traduit leur rapport.

#### Solution

Le point demandé $M$ suit ici une **phase** de l'onde. À l'instant $t$, sa distance à $O$ est $OM=v_\varphi t$. Le navire est sur la trajectoire rectiligne à la distance $ON=Ut$. Le quotient $OM/ON=\cos\theta$ montre que $M$ est le pied de la perpendiculaire abaissée de $N$ sur $(OM)$.

**Tracé sans mesure numérique :** conserver $O$ et $M$ de la figure, élever en $M$ la perpendiculaire à $OM$, la prolonger jusqu'à la trajectoire du bateau et nommer l'intersection $N$. L'angle droit est en **$M$**, pas en $O$. Le tracé fonctionne que le sens d'avancement soit dessiné vers la gauche ou vers la droite.

### Q55
> [!INDICATION]
> Identifier les deux angles aigus du triangle ainsi construit ; préciser depuis quelle demi-droite l'observateur embarqué mesure son angle.

#### Solution

Sur la moitié supérieure du sillage, l'angle au point $O$ entre $ON$ et $OM$ vaut $\theta$. L'angle au point $N$ entre la direction arrière $NO$ et la ligne de visée $NM$ est $\beta$. Les angles aigus du triangle rectangle en $M$ sont complémentaires :

$$\boxed{\beta=\frac{\pi}{2}-\theta.}$$

L'autre moitié du V se déduit par symétrie. L'utilisation de la direction **arrière** au point $N$ évite de remplacer $\beta$ par son supplémentaire.

### Q56
> [!INDICATION]
> Dériver la pulsation, et non son carré, par rapport au nombre d'onde.

#### Solution

Pour la branche de pulsation positive, $\omega(k)=\sqrt{gk}$. Sa dérivée donne $v_g=\sqrt g/(2\sqrt k)$, alors que le quotient $\omega/k$ vaut $\sqrt g/\sqrt k$. Ainsi

$$\boxed{v_g=\frac12v_\varphi.}$$

Le facteur $1/2$ vient de la racine carrée de $k$ dans la dispersion. Il est caractéristique ici de l'eau profonde, pas de toutes les ondes à la surface de l'eau.

### Q57
> [!INDICATION]
> Distinguer le point de phase déjà placé du centre de l'enveloppe. Les distances se comparent à temps de propagation identique.

#### Solution

La dispersion est isotrope : le paquet voyage dans la direction de $\vec k$, c'est-à-dire le long de $OM$. Mais son maximum se déplace à la vitesse de groupe. Il faut donc placer $P$ à la distance

$$OP=v_gt=\frac{OM}{2}.$$

**Placer le milieu $P$ de $[OM]$ et le joindre au navire $N$.** L'angle entre $NO$ et $NP$ est $\alpha$ ; le segment $NP$ est à l'intérieur de l'angle $\beta$ entre $NO$ et $NM$. On a donc $0\le\alpha\le\beta$.

> [!PIEGE]
> La stationnarité de Q52 sélectionne une vitesse de **phase**. Placer ensuite le maximum d'énergie à cette même vitesse effacerait précisément l'effet de la dispersion qui produit l'angle de Kelvin.

### Q58
> [!INDICATION]
> Comparer les tangentes de deux angles en $N$ dans les triangles rectangles qui ont le côté $NM$ en commun.

#### Solution

Les points $O,P,M$ sont alignés et $NM$ est perpendiculaire à leur droite. Dans $NMO$, on a $\tan\beta=OM/NM$. Dans $NMP$, l'angle en $N$ est compris entre $NP$ et $NM$ et vaut donc $\beta-\alpha$. Son côté opposé est $MP$. Comme $MP=OM/2$,

$$\boxed{\tan(\beta-\alpha)=\frac{MP}{NM}=\frac12\tan\beta.}$$

Cette égalité compare des **tangentes** ; elle ne dit pas que les angles sont divisés par deux pour tout $\beta$.

### Q59
> [!INDICATION]
> Choisir la branche de l'inverse de la tangente à partir de la disposition des trois demi-droites issues de $N$.

#### Solution

On considère des angles intérieurs au demi-sillage. Comme $0\le\beta-\alpha<\pi/2$ pour le triangle non dégénéré, l'arctangente redonne cet angle sans ambiguïté. D'où

$$\boxed{\alpha(\beta)=\beta-\arctan\!\left(\tfrac12\tan\beta\right).}$$

On peut aussi préparer l'optimisation en prenant la tangente de cette différence, plutôt qu'en dérivant une composition de fonctions trigonométriques.

### Q60
> [!INDICATION]
> Transformer la tangente de la différence en fonction rationnelle de $x$. Justifier que son maximum correspond bien à celui de l'angle.

#### Solution

Posons $x=\tan\beta$. La tangente du second angle dans la différence de Q59 est $x/2$. La formule d'addition donne alors

$$y=\tan\alpha=\frac{x-x/2}{1+x^2/2}=\frac{x}{2+x^2}.$$

Lorsque $\beta$ parcourt l'intervalle de $0$ à $\pi/2$, $x$ varie de zéro à l'infini. La fonction $y$ tend vers zéro aux deux extrémités et sa dérivée est

$$y'(x)=\frac{2-x^2}{(2+x^2)^2}.$$

Elle croît jusqu'à $x=\sqrt2$ puis décroît. La tangente étant croissante dans le domaine des angles considérés, le maximum de $y$ donne celui de $\alpha$. On trouve $\tan\alpha_{\max}=1/(2\sqrt2)$. La conversion en sinus donne $1/3$, d'où

$$\boxed{\alpha_{\max}=\arcsin(1/3)\simeq19{,}47^\circ.}$$

C'est le **demi-angle** du sillage. La direction de propagation qui le produit est différente : elle fait $\theta=\pi/2-\arctan\sqrt2\simeq35{,}3^\circ$ avec l'avancement.

### Q61
> [!INDICATION]
> Autour du maximum de la fonction angle, où arrivent deux paquets émis dans des directions très proches ? Penser à la lumière concentrée près de l'arc-en-ciel.

> [!INDICATION]
> La géométrie permet de construire un paquet pour chaque direction. Le bateau réel fournit-il autant d'énergie à toutes les longueurs d'onde correspondantes ?

#### Solution

**Pourquoi un bord brillant ?** Un petit intervalle de directions d'émission donne, en général, un intervalle de directions d'observation. Au maximum de $\alpha$, la dérivée de cet angle par rapport à la direction d'émission s'annule. Des paquets voisins se concentrent alors dans un très petit intervalle angulaire vu du bateau. Les deux familles de directions donnant le même $\alpha<\alpha_{\max}$ se rejoignent au bord, et il n'y a plus de rayon de groupe stationnaire au-delà. Cet effet est analogue à la concentration de lumière près de la déviation extrémale qui forme l'arc-en-ciel. Si les modes du bord sont excités, on observe le **V de Kelvin**, indépendant de $U$ et de $L$.

**Pourquoi un maximum parfois à l'intérieur du V ?** Au maximum géométrique, Q60 donne $\cos^2\theta=2/3$. La longueur d'onde correspondante vaut donc $\lambda_*=(2/3)\lambda_g$, soit

$$\frac{\lambda_*}{L}=\frac{4\pi}{3}\,\mathrm{Fr}^2.$$

À grand nombre de Froude, ces très grandes longueurs d'onde sont peu alimentées par une coque de longueur $L$. Les vagues fortement excitées peuvent plutôt avoir $k$ d'ordre $1/L$. Pour elles, la stationnarité impose $\cos\theta=\sqrt{g/k}/U$, petit et d'ordre $1/\mathrm{Fr}$. Puisque $\beta=\pi/2-\theta$, on a alors $\beta\simeq\cos\theta$, en radians. Q59 donne $\alpha\simeq\beta/2$ dans cette limite.

On comprend ainsi les **deux observations** de l'annexe : jusqu'à $\mathrm{Fr}$ voisin de $0{,}5$, le maximum visible est compatible avec $19{,}47^\circ$ ; à plus grande vitesse, il décroît approximativement en $1/\mathrm{Fr}$. **Le maximum d'amplitude s'est déplacé, pas la limite de Kelvin.** La ressemblance avec un cône de Mach à grande vitesse n'implique pas que les ondes de gravité soient devenues non dispersives.

## Bilan

- **Pour dépouiller un sillage**, repérer séparément l'axe, la branche brillante et la normale aux crêtes. Reporter les échelles entre zooms avant de calculer des longueurs. Une mesure sur plusieurs périodes limite l'effet de l'imprécision de pointage.
- **Pour établir une dispersion**, traiter dans l'ordre l'état de repos, les équations linéarisées dans le volume et les conditions aux limites. À la surface libre, la condition dynamique sur la pression et la condition cinématique sur la vitesse sont toutes deux nécessaires.
- **Pour construire une enveloppe**, écrire pour chaque point « distance = vitesse pertinente × même durée ». Sur l'eau, $OM$ suit une phase, $OP$ un groupe, $ON$ la source. Le rapport $OP/OM=1/2$ est le fait physique dont découle toute la construction angulaire.
- **Pour interpréter le résultat expérimental**, distinguer ce qui est permis de ce qui est effectivement excité. La dispersion et la stationnarité fixent les directions accessibles ; le spectre produit par la coque détermine lesquelles seront les plus visibles.
