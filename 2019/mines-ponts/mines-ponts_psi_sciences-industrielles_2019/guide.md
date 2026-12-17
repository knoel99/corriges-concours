# Mines-Ponts PSI — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le support est une rampe de pulvérisation « Axiale » montée sur un porteur RAPTOR. Trois mouvements différents sont étudiés : le **pliage commandé** d'un bras avant ou après le travail, l'**escamotage passif** de son extrémité devant un obstacle, et le **roulis asservi** de la rampe entière pendant le traitement. Il faut changer de système isolé, de repère et de critère de réussite lorsqu'on passe d'une étude à l'autre.

- **Q1 à Q6 — Plier et déplier.** Lire un mécanisme à chaînes fermées, compter ses mobilités en trois dimensions, construire deux positions puis convertir une course en temps de manœuvre.
- **Q7 à Q12 — S'effacer ou rester en place.** La puissance d'une liaison parfaite donne une relation entre effort et couple. La statique fixe le seuil d'escamotage ; la dynamique en virage impose une autre borne au même réglage.
- **Q13 à Q29 — Contrôler le roulis.** Passer des ressorts linéaires à une suspension de torsion, puis des équations mécaniques et hydrauliques à la boucle de position. Les dernières questions portent sur le choix du correcteur et la différence entre suivre une consigne et rejeter une perturbation.

**Gestion des 4 heures.** Une répartition possible est de consacrer environ trois quarts d'heure au pliage, une heure à l'escamotage et de garder le reste pour le roulis et la relecture. La construction de Q4 et la réduction de Q24 ne doivent pas bloquer la suite : les sections du vérin sont données pour Q5, et une fonction de transfert réduite est fournie pour Q25. Les Q3, Q7, Q9, Q14 et Q25 sont de bons points d'entrée si l'on reprend le problème en cours de partie.

**Mode d'emploi.** Essayer d'abord avec la première indication, puis vérifier les signes, les unités et la conclusion d'exigence dans la solution. L'extrait ne contient pas les annexes A1 à A4 ni le document-réponse ; les traits des courbes ont souvent disparu. Lorsqu'un chiffre ne peut pas être lu, la solution indique quelle grandeur mesurer, et, si possible, comment la retrouver par une autre voie.

## 3. Étude du pliage et dépliage de la rampe

**3.1. Pliage et dépliage du bras intermédiaire.** Dans cette étude, le bras principal joue le rôle de bâti : il n'est pas nécessaire de décrire son propre déplacement par rapport au tracteur.

### Q1
> [!INDICATION]
> Repérer un point solidaire du corps du vérin et un point solidaire de la tige. Quelle distance permet de comparer les deux positions sans tenir compte de l'orientation du vérin ?

#### Solution

Prendre les **deux centres d'attache**. Quand la tige sort, leur distance $\ell$ augmente. Si $\ell_{\rm dépliée}>\ell_{\rm pliée}$, la tige est sortie rampe dépliée et rentrée rampe pliée ; si l'inégalité est inverse, les réponses s'inversent. Cette comparaison demande la géométrie d'A1.2 ou le sens de variation du déplacement sur la figure 3. Elle ne résulte pas du mot « déplier » : le vérin peut tirer une biellette pour ouvrir le mécanisme.

L'intérêt du dispositif est de transformer une **course rectiligne limitée en une grande rotation du bras**. La position des pivots permet de répartir l'avantage mécanique sur la course. Un verrouillage par passage de point mort serait un avantage supplémentaire sur un montage le prévoyant, mais ne se déduit pas du seul nom « genouillère ».

### Q2
> [!INDICATION]
> Séparer la chaîne à quatre pivots de la branche qui contient le vérin. Commencer par compter les paramètres nécessaires pour décrire le mouvement du bras, pas ceux de toutes les pièces.

> [!INDICATION]
> Pour le calcul d'hyperstatisme, réintroduire les rotations de pièces qui ne changent pas l'angle du bras. Une rotation libre de la tige compte dans la mobilité totale.

#### Solution

Hors configuration singulière, une longueur de vérin règle une position du bras sur la branche d'assemblage choisie. On a donc **$m_u=1$**. Pour le modèle spatial, avec $N$ solides bâti compris et $N_L$ liaisons, le nombre de cycles indépendants est $N_L-N+1$. Le degré d'hyperstatisme vaut $6(N_L-N+1)-\sum f_i+m$, où $f_i$ désigne la liberté de chaque liaison et $m$ la mobilité totale.

Ici les deux cycles sont celui du quadrilatère $1a,5a,4a,6a$ et celui qui se ferme par le vérin. Le premier possède quatre pivots, donc $h_{\rm quad}=6-4+1=3$. Dans le mécanisme entier, la liaison rotule entre $3a$ et $4a$ est donnée. Il reste à lire l'attache du corps sur $1a$ et le guidage interne du vérin. Le bilan est :

$$\boxed{h=m+5-f_{12}-f_{23}}$$

Voici l'effet de deux modélisations usuelles de la branche du vérin ; elles ne doivent pas être confondues lors de la lecture du schéma :

| Attache corps/bâti | Tige/corps | Mobilités internes | $m$ | $h$ |
|---|---|---|---:|---:|
| Rotule | Pivot glissant | Rotation d'ensemble du vérin sur sa ligne d'attaches et rotation relative tige/corps | 3 | 3 |
| Rotule | Glissière | Rotation d'ensemble du vérin sur sa ligne d'attaches | 2 | 3 |

Sans A1.2 on ne peut pas certifier les deux symboles. Pour supprimer les trois surcontraintes du quadrilatère, dessiner en $6a/4a$ une **rotule** centrée sur l'ancien pivot et en $1a/6a$ un **pivot glissant** conservant l'axe de l'ancien pivot. La biellette n'exige plus le même alignement spatial des deux guidages et peut s'ajuster suivant l'axe du pivot glissant. Le mouvement utile est conservé. Avec une branche de vérin sans surcontrainte propre, le bilan passe de $h=3$ à $h=0$.

> [!PIEGE]
> Remplacer le comptage 3D par un comptage plan fait précisément disparaître les contraintes que la question demande de détecter.

### Q3
> [!INDICATION]
> Donner un procédé qui assure à la fois le centrage radial de l'axe et sa retenue axiale, sans frottement direct entre l'axe et son logement.

#### Solution

Un **montage sur roulements** convient. Deux roulements espacés guident l'axe et s'opposent à son basculement. Un palier positionne l'axe longitudinalement, par exemple avec des bagues en appui sur des épaulements et maintenues par écrou ou circlip. L'autre palier peut rester libre en translation axiale. L'ensemble ne laisse entre les deux pièces que la rotation recherchée.

**3.2. Étude de la commande automatique de pliage et dépliage de la rampe.** Pour relier l'étude géométrique au dimensionnement hydraulique, la grandeur intermédiaire est le **volume à injecter dans la chambre alimentée**.

### Q4
> [!INDICATION]
> Un point appartenant au bras intermédiaire décrit un cercle centré sur le pivot de ce bras. Construire d'abord la nouvelle position du point commun au bras et à la genouillère.

> [!INDICATION]
> Pour positionner la genouillère, utiliser ensuite la longueur de la biellette et une distance entre deux points de la genouillère. La rotule de tige ne se construit qu'en dernier.

#### Solution

Dans le plan du mouvement, $R$ est fixe dans $1a$, et $Q$ est fixe dans $5a$. À partir de la position donnée, tracer le cercle de centre $R$ et de rayon $RQ$. La rotation imposée au bras donne $Q'$ sur ce cercle ; pour un demi-tour, $Q'$ est le symétrique de $Q$ par rapport à $R$.

Introduisons $S$, pivot de la biellette sur $1a$. Le point $P'$ cherché doit vérifier simultanément $SP'=SP$ et $Q'P'=QP$. Tracer les deux cercles puis retenir l'intersection qui conserve la branche réelle du montage. Si $E$ est le centre de la rotule $3a/4a$, les trois points $P,Q,E$ constituent un triangle indéformable. Reporter ce triangle en respectant le côté de $P'Q'$ où se trouve $E'$.

Il reste à mesurer deux entraxes depuis **la même attache fixe** $A_v$ du corps. Pour un déplacement monotone de tige :

$$\boxed{c=|A_vE'-A_vE|}$$

Si l'on dispose plutôt de la loi de la figure 3, la lecture équivalente est l'écart entre la plus grande et la plus petite abscisse de tige utilisée pendant la manœuvre. Ni un dessin à l'échelle ni les ordonnées du trait ne sont disponibles ici.

> [!PIEGE]
> $EE'$ inclut le déplacement dû au pivotement du vérin. Même une tige immobile par rapport au corps pourrait avoir $EE'\ne 0$ si le corps tourne.

### Q5
> [!INDICATION]
> Faire un bilan de volume dans la chambre qui se remplit, non dans celle qui se vide. La tige n'occupe pas de place dans les deux chambres.

#### Solution

Le débit de $60\ \mathrm{L/min}$ correspond à **un litre par seconde**. Pour une sortie, le volume d'huile admis est $V_s=S_c c$. Pour une rentrée, c'est $V_r=(S_c-S_t)c$. La section active en rentrée n'est donc ni $S_c$ ni $S_t$, mais leur différence.

| Manœuvre de tige | Section alimentée | Volume en litres pour $c$ en m | Temps minimal en s pour $c$ en m |
|---|---:|---:|---:|
| Sortie | $1\,200\ \mathrm{mm^2}$ | $1{,}20c$ | $1{,}20c$ |
| Rentrée | $700\ \mathrm{mm^2}$ | $0{,}70c$ | $0{,}70c$ |

Le calcul est $t_{\min}=V/Q_{\max}$ et suppose tout le débit disponible pour **ce vérin**. La rentrée est donc plus rapide que la sortie à débit égal. Il faut reporter la course réelle et l'affectation pliage/dépliage obtenues sur le dessin. Prendre $c=0{,}6$ m au seul motif que l'axe est gradué jusqu'à $0{,}6$ m serait une fausse lecture. On peut en revanche utiliser cette graduation comme **majorant** si tout le tracé est dans le cadre : même pour cette course, les temps à plein débit ne seraient que $0{,}72$ s et $0{,}42$ s.

Une telle manœuvre peut mettre les longs bras en mouvement très brusquement. Les limiteurs permettent de **régler leur vitesse** et de ménager les articulations et les butées. La pression de service intervient dans la capacité à vaincre l'effort résistant ; elle ne remplace pas le débit dans ce calcul de durée.

### Q6
> [!INDICATION]
> Reprendre le même bilan, mais échanger la donnée et l'inconnue : le temps est maintenant imposé et l'on cherche un débit.

#### Solution

Soit $T_d$ la durée maximale autorisée pour le mouvement étudié. Il faut fournir le volume $S_dc$ au plus tard à $T_d$, donc :

$$\boxed{Q\geq Q_{\min}=\frac{S_dc}{T_d}}$$

En utilisant les volumes de Q5 et en convertissant des litres par seconde en litres par minute, le minimum est $72c/T_d$ pour une sortie et $42c/T_d$ pour une rentrée ($c$ en m, $T_d$ en s). La vérification est $Q_{\min}\leq Q_{\rm disponible}$, avec une disponibilité maximale de $60\ \mathrm{L/min}$.

Si l'exigence donne un **temps pour toute la rampe**, vérifier à quelles opérations il s'applique : pour deux vérins identiques simultanés, la pompe doit fournir la somme de leurs débits ; pour des étapes successives, la somme des durées doit tenir dans le temps alloué. Sans la séquence et le seuil de l'Id 1.1.1, on ne peut pas transformer la comparaison en résultat numérique pour le déploiement complet.

## 4. Exigence « Respect des normes de sécurité »

**4.1. Objectifs.** Le bras doit s'escamoter si un obstacle pousse assez fort, mais le même mouvement serait indésirable dans un virage normal. L'effort du ressort ne doit donc être ni choisi « le plus grand possible » ni choisi d'après le seul essai d'obstacle.

### Q7
> [!INDICATION]
> Une liaison parfaite peut transmettre des efforts non nuls. Écrire ce qui est nul pour le torseur de ces efforts et le torseur du mouvement relatif.

> [!INDICATION]
> Pour lire le pas, se demander de combien avancerait le bras en un tour si l'on prolongeait la loi hélicoïdale de la figure 5.

#### Solution

Au point de réduction sur l'axe de l'hélice, le mouvement comporte une vitesse axiale $V_x$ et une vitesse angulaire $\Omega_x$. Dans la puissance des actions de liaison, seules interviennent les composantes d'effort $X_O$ et de moment $L_O$ selon cet axe. Pour une hélice parfaite de pas signé $p_h$ :

$$
\begin{aligned}
V_x&=\frac{p_h}{2\pi}\Omega_x,\\
0&=X_OV_x+L_O\Omega_x .
\end{aligned}
$$

Cette égalité vaut pour tout mouvement relatif cinématiquement admissible, y compris comme relation sur les efforts à la limite du démarrage. On en tire :

$$\boxed{|L_O|=\frac{|p_h|}{2\pi}|X_O|}$$

Le graphique emploie les **degrés**. Si une variation de $\Delta\theta_{\rm deg}$ degrés entraîne une translation $\Delta\lambda$ en mm, le pas en mm/tour est $360\,\Delta\lambda/\Delta\theta_{\rm deg}$. Le coefficient $2\pi$ intervient ensuite dans la relation mécanique, lorsqu'on utilise les radians.

On peut contrôler l'ordre de grandeur malgré l'absence du trait. D'après Q8, l'effort axial correspondant au seuil annoncé vaut $4\,500\cos17^\circ$ N. Avec le couple arrondi fourni, on obtient :

$$|p_h|\simeq\frac{2\pi\times490}{4\,500\cos17^\circ}\ \mathrm{m/tour}\simeq 0{,}72\ \mathrm{m/tour}.$$

Cela correspond à une pente voisine de **$2\ \mathrm{mm}$ par degré** et à environ **$720\ \mathrm{mm/tour}$**. C'est un recoupement, non une mesure précise sur la figure absente.

### Q8
> [!INDICATION]
> Isoler le bras seul et choisir deux projections qui fassent intervenir exactement les deux composantes de liaison reliées en Q7.

#### Solution

Sur $2b$ agissent la liaison avec $1b$, le ressort et l'obstacle représenté par un **couple pur**. Le poids est négligé. Au dernier instant d'équilibre, le théorème de la résultante statique sur $\vec x_{2b}$ donne :

$$X_O-F_r(\vec x_r\cdot\vec x_{2b})=0.$$

L'angle utile pour cette projection est celui de la droite du ressort avec l'hélice, soit $17^\circ$. Le couple pur n'apparaît pas dans cette première équation.

Appliquons maintenant le théorème du moment statique sur l'axe d'escamotage. Le moment du ressort suivant cet axe est nul : les directions et le bras de position considérés sur la figure 6 sont coplanaires, alors que leur produit vectoriel est normal au plan. Il reste $L_O+C_{\rm esc}=0$. En remplaçant $X_O$ dans le résultat de Q7 :

$$\boxed{|C_{\rm esc}|=\frac{|p_h|}{2\pi}\,F_r\cos17^\circ}$$

> [!METHODE]
> La liaison hélicoïdale convertit ici un effort axial en moment résistant. Ce n'est pas le produit de l'effort du ressort par la longueur du bras escamotable : cette longueur intervient dans le **contact avec l'obstacle**, à la question suivante.

### Q9
> [!INDICATION]
> Passer d'un moment à une force en bout de bras. Chercher aussi si l'énoncé rappelle ailleurs le résultat de la comparaison au cahier des charges.

#### Solution

Avec le bras de levier effectif de $2{,}5$ m utilisé pour l'effort transversal en extrémité, le seuil vaut :

$$F_{\rm bout}=\frac{490}{2{,}5}\ \mathrm N\simeq196\ \mathrm N.$$

Pour une autre direction de contact, c'est la distance perpendiculaire effective dans le calcul du moment sur l'axe, et non systématiquement la longueur du bras, qu'il faudrait utiliser.

On dispose d'une confirmation indépendante du seuil d'effort exact de l'annexe : le texte précédant Q12 donne la plage de précontrainte assurant l'Id 1.8.2. Le réglage $4\,500\ \mathrm N$ est intérieur à $[3\,900;4\,800]\ \mathrm N$. **Le critère d'escamotage sur obstacle est respecté dans ce modèle.** On n'a pas encore démontré le maintien en virage.

### Q10
> [!INDICATION]
> Pendant la phase étudiée, le bras ne bouge pas par rapport au tracteur. Écrire le vecteur allant de l'axe fixe du virage jusqu'à sa masse ponctuelle.

> [!INDICATION]
> Pour une rotation uniforme, seule la composante de ce vecteur perpendiculaire à l'axe intervient dans l'accélération.

#### Solution

On note $I$ le point de vitesse nulle de l'axe de virage, et $\omega$ la dérivée de l'angle de virage. Dans la base directe de $1b$, $\vec\Omega=\omega\vec y_1$. Les deux vecteurs de position de la figure 7 ont pour somme :

$$\overrightarrow{IG_2}=(x_O+x_{G2})\vec x_1+y_{G2}\vec y_1+d_r\vec z_1.$$

Posons $X=x_O+x_{G2}$. Le champ de vitesse donne $\vec V_{G_2/0}=\vec\Omega\times\overrightarrow{IG_2}$, d'où :

$$\boxed{\vec V_{G_2/0}=\omega(d_r\vec x_1-X\vec z_1)}$$

Pour dériver dans le repère du sol, ne pas traiter $\vec x_1$ et $\vec z_1$ comme des vecteurs constants. Leur dérivée est le produit vectoriel par $\vec\Omega$. Comme $\dot\omega=0$, il reste :

$$\boxed{\vec a_{G_2/0}=-\omega^2(X\vec x_1+d_r\vec z_1)}$$

On retrouve une vitesse tangente et une accélération dirigée vers l'axe. La cote $y_{G2}$, parallèle à l'axe du virage, a disparu de ces deux expressions. Elle pourra cependant intervenir dans un **moment** dynamique.

### Q11
> [!INDICATION]
> La masse ponctuelle n'a pas de moment dynamique propre en son centre. Transporter sa résultante dynamique au point de l'articulation.

> [!INDICATION]
> Ne pas projeter sur l'axe vertical du virage : le couple qui déclencherait l'escamotage agit sur l'axe de la liaison hélicoïdale.

#### Solution

Prenons $O_3$, point repéré sur les deux figures, comme point de réduction sur l'axe d'escamotage. Avec $x=x_{G2}$ et $y=y_{G2}$, le bras de position de la masse ponctuelle est $x\vec x_1+y\vec y_1$. Le moment dynamique est le moment de $m_2\vec a_{G_2/0}$, même si le point de réduction se déplace :

$$\vec\delta_{O_3}=m_2\omega^2\big(-yd_r\vec x_1+xd_r\vec y_1+yX\vec z_1\big).$$

Soit $\alpha$ l'angle orienté de $\vec x_1$ vers $\vec x_{2b}$, avec $\vec x_{2b}=\cos\alpha\,\vec x_1+\sin\alpha\,\vec y_1$. La troisième composante ne contribue donc pas :

$$\boxed{\vec\delta_{O_3}\cdot\vec x_{2b}=m_2\omega^2 d_r(x\sin\alpha-y\cos\alpha)}$$

Isolons $2b$ dans le repère du sol. Les actions extérieures sont celles de la liaison et du ressort ; il n'y a pas d'obstacle pendant le virage. Le moment du ressort sur l'axe est nul comme à la Q8. Le théorème du moment dynamique donne par conséquent :

$$\boxed{L_O=m_2\omega^2 d_r(x\sin\alpha-y\cos\alpha)}$$

Le signe correspond à l'action **sur** le bras. En particulier, pour $d_r=0$, l'accélération de cette phase est dans le plan de la figure 6 et ne sollicite plus l'escamotage par un moment projeté sur cet axe.

### Q12
> [!INDICATION]
> Un maintien exigé pendant toute une accélération se dimensionne sur une valeur extrême. Ne pas confondre l'axe des efforts et celui de la vitesse du tracteur.

> [!INDICATION]
> Écrire séparément la contrainte de maintien et celle d'escamotage, puis chercher leur intersection.

#### Solution

Posons $F_l(t)$ la courbe de calcul de l'effort nécessaire pour une rampe de longueur $l$. Pour l'Id 1.8.1 seule, les valeurs à relever sont :

| Rampe | Précontrainte minimale de maintien |
|---|---|
| 20 m | $M_{20}=\max_t F_{20}(t)$ |
| 24 m | $M_{24}=\max_t F_{24}(t)$ |
| 28 m | $M_{28}=\max_t F_{28}(t)$ |
| 33 m | $M_{33}=\max_t F_{33}(t)$ |

La position verticale du **texte de la légende** n'est pas une valeur de pic. Les courbes n'apparaissant pas dans l'extraction, on ne peut ni chiffrer ces quatre maxima ni désigner un modèle non conforme d'après la figure 8.

Pour tester le réglage de référence, comparer chaque $M_l$ à $4\,500\ \mathrm N$. Pour décider si une adaptation est nécessaire, il faut en outre conserver la capacité d'escamotage : la plage admissible pour la longueur $l$ est l'intersection de $[M_l;+\infty[$ avec $[3\,900;4\,800]\ \mathrm N$. On en tire trois décisions distinctes :

- si tous les pics sont inférieurs au réglage de référence, ce réglage convient à tous ;
- si certains dépassent $4\,500$ N mais qu'aucun ne dépasse $4\,800$ N, on peut relever la précontrainte ; un réglage commun reste possible ;
- si un pic dépasse $4\,800$ N, augmenter simplement la précontrainte sur la rampe concernée ferait perdre l'exigence d'escamotage. Il faut revoir la solution ou les conditions d'emploi.

Comparer enfin **l'essai 20 m au modèle 20 m**, en distinguant la traction mesurée et l'effort minimal calculé. Des vibrations ou des écarts de pic inviteraient à étudier l'inertie répartie plutôt que ponctuelle, la souplesse des tronçons, le jeu et les frottements, ou encore l'accélération réellement imposée. L'accélération angulaire nulle était l'hypothèse de la **phase 1**, pas celle de l'essai accéléré de phase 2.

## 5. Exigence « Contrôle du roulis de la rampe »

**5.1 et 5.2. Objectifs et modélisation de la rampe axiale.** Le vérin de dévers est d'abord supposé rigide. Le faux châssis suit donc le châssis du tracteur ; le cadre de rampe reste suspendu. Cette distinction fixe le sens de la déformation à employer.

### Q13
> [!INDICATION]
> Étudier une petite rotation du cadre, le faux châssis étant pris pour référence. Repérer avec un signe l'abscisse de chaque point d'attache par rapport au pivot.

> [!INDICATION]
> Le bras de levier intervient deux fois : pour calculer le déplacement de l'attache, puis pour calculer le moment de l'effort incrémental.

#### Solution

La petite rotation relative est $\phi=\theta_{20}-\theta_{10}$. Une attache mobile à distance horizontale signée $x_i$ de $A$ se déplace verticalement de $x_i\phi$. Pour deux attaches situées à $+L$ et $-L$, les déplacements sont opposés. Sur le document-réponse il faut relier chaque ancrage du faux châssis à son attache sur le cadre incliné et marquer l'écart de longueur avec la position de repos. Si l'ancrage fixe est au-dessus, l'attache qui monte **raccourcit** le ressort de $|x_i\phi|$ ; celle qui descend l'allonge d'autant.

L'effort supplémentaire est proportionnel à cette variation. On peut sommer les moments, ou identifier les énergies élastiques quadratiques autour de l'équilibre :

$$\frac12 k_r\phi^2=\sum_i\frac12 k_i(x_i\phi)^2.$$

Les termes dus aux efforts initiaux s'équilibrent dans la position de référence ; les directions d'effort sont supposées fixes comme le prescrit le sujet. Il vient **$k_r=\sum_i k_i x_i^2$**. Avec une paire à $L_1$ et une paire à $L_2$, cela donne :

$$\boxed{k_r=2k_{(1)}L_1^2+2k_{(2)}L_2^2}$$

Si la raideur de tous les ressorts est $k_i$, le résultat est $2k_i(L_1^2+L_2^2)$. En cas d'attaches numérotées séparément, affecter à chaque terme sa propre raideur. Le schéma extrait ne permet pas de reporter les quatre signes sur un dessin coté.

> [!PIEGE]
> Un ressort de traction précontraint qui se raccourcit par rapport au repos du mécanisme ne travaille pas nécessairement en compression : sa traction diminue.

### Q14
> [!INDICATION]
> Quels termes de l'équation contiennent l'entrée $\theta_{10}$ ? Conserver le terme lié à sa dérivée avant d'identifier une forme canonique.

#### Solution

Notons $J_2$ l'inertie autour de l'axe du pivot, ici passant par $G_2$. Avec des conditions initiales nulles, les dérivées temporelles deviennent des multiplications par $p$ dans l'équation de Laplace :

$$(J_2p^2+k_vp+k_r)\Theta_{20}=(k_vp+k_r)\Theta_{10}.$$

On divise les deux membres du rapport sortie/entrée par $k_r$ :

$$F_r(p)=\frac{1+(k_v/k_r)p}{1+(k_v/k_r)p+(J_2/k_r)p^2}.$$

Par identification avec $K(1+2\xi p/\omega_0)/(1+2\xi p/\omega_0+p^2/\omega_0^2)$ :

$$
\begin{aligned}
K&=1,\\
\omega_0&=\sqrt{k_r/J_2},\\
\xi&=\frac{k_v}{2\sqrt{J_2k_r}} .
\end{aligned}
$$

Le système est du **deuxième ordre**. Le zéro du numérateur exprime le fait que l'amortisseur transmet un effort lors d'un changement rapide d'angle du tracteur. Le supprimer modifierait le comportement fréquentiel et le début de la réponse temporelle.

### Q15
> [!INDICATION]
> Se rappeler le seuil de résonance d'un deuxième ordre, mais vérifier à quelle sortie il s'applique. La figure suivante représente l'angle relatif et non l'angle absolu.

#### Solution

Pour la rotation relative au faux châssis, la fonction de transfert est :

$$\frac{\Theta_{21}}{\Theta_{10}}=F_r-1=\frac{-J_2p^2}{J_2p^2+k_vp+k_r}.$$

Avec $u=\omega/\omega_0$, le carré de son module est $u^4/[(1-u^2)^2+4\xi^2u^2]$. Pour qu'il n'excède jamais sa valeur asymptotique 1, il faut que $1+(4\xi^2-2)u^2$ soit positif ou nul pour tout $u$. D'où **$\xi\geq1/\sqrt2$**. C'est aussi la valeur limite de non-résonance du deuxième ordre usuel à numérateur constant.

Le choix à la limite évite de suramortir les pôles. Avec la pulsation propre imposée, les identifications de Q14 donnent :

$$
\begin{aligned}
k_r&=J_2\omega_0^2,\\
k_v&=2\xi J_2\omega_0=\sqrt2\,J_2\omega_0 .
\end{aligned}
$$

Pour $\omega_0=1{,}6\ \mathrm{rad/s}$, les facteurs numériques sont respectivement $2{,}56$ et environ $2{,}26$, avec $J_2$ en $\mathrm{kg\,m^2}$, $k_r$ en $\mathrm{N\,m/rad}$ et $k_v$ en $\mathrm{N\,m\,s/rad}$. Si l'on choisit chacun des deux amortisseurs, son coefficient linéaire est $f_v=k_v/(2L_3^2)$.

**Précision importante :** pour l'angle **absolu**, le numérateur de Q14 change le résultat strict. La différence entre le carré de son module et 1 est :

$$|F_r(j\omega)|^2-1=\frac{2u^2-u^4}{(1-u^2)^2+4\xi^2u^2}.$$

Elle est positive au-dessous de $\sqrt2\,\omega_0$, hors fréquence nulle. Il subsiste donc une amplification pour tout amortissement fini. Le réglage usuel ne doit pas être présenté comme supprimant mathématiquement tout maximum de **cette** transmissibilité.

### Q16
> [!INDICATION]
> Pour interpréter la figure 12, écrire la composition des angles. Tester la valeur finale avec le gain statique plutôt que de se fier à l'aspect de la courbe relative.

#### Solution

On a $\theta_{20}=\theta_{21}+\theta_{10}$. Le tracteur prend instantanément $5^\circ$ dans le modèle d'ornière ; l'inertie de la rampe empêche un saut de son angle absolu. On a donc $\theta_{21}(0^+)=-5^\circ$. Ensuite l'amortissement dissipe l'énergie du mouvement relatif. Le système est stable et son gain statique absolu vaut un : pour l'échelon maintenu, la rampe finit à $5^\circ$ par rapport au sol, donc à $0^\circ$ par rapport au faux châssis.

On peut vérifier la lecture attendue sans la courbe par :

$$\Theta_{21}(p)=-\theta_s\,\frac{p}{p^2+2\xi\omega_0p+\omega_0^2},$$

où $\theta_s$ est l'amplitude de l'échelon dans une unité angulaire cohérente. L'angle relatif s'amortit vers zéro, éventuellement après changement de signe. La suspension a donc une fonction de **filtrage**, non de correction statique de l'inclinaison. Si l'Id 1.4.3.1 impose l'horizontalité après un dévers maintenu, la solution passive seule ne suffit pas. Une durée précise de stabilisation ou un maximum transitoire ne sont pas lisibles dans l'extraction.

**5.3. Modélisation du système « SLANT CONTROL ».** Le vérin de dévers est maintenant actif. Pour conserver des signes et des unités cohérents, on sépare la géométrie du vérin, la compression de l'huile, la dynamique des deux corps et enfin la boucle de commande.

### Q17
> [!INDICATION]
> Fermer le triangle dont un sommet est le pivot de roulis et dont les deux autres sont les attaches du vérin. Quel côté a une longueur variable ?

> [!INDICATION]
> Exprimer dans la base du tracteur le vecteur rigide lié au faux châssis. Une somme de carrés éliminera l'orientation inconnue du vérin.

#### Solution

Appelons $A$ le pivot, $B$ l'attache fixe du vérin et $C$ son attache mobile. Le chemin $A\to B\to C$ a le même vecteur que $A\to C$ :

$$\overrightarrow{AB}+\ell\,\vec e_v=\overrightarrow{AC},$$

avec $\vec e_v$ unitaire de $B$ vers $C$. La description suivante utilise seulement les quatre coordonnées géométriques des attaches : $\overrightarrow{AB}$ a pour composantes $(b_x,b_y)$ dans le châssis, $\overrightarrow{AC}$ a pour composantes $(c_x,c_y)$ dans le faux châssis. Si une attache est cotée en coordonnées polaires $a,\beta_g$, on utilise pour ses composantes $a\cos\beta_g,a\sin\beta_g$ avec les signes du dessin.

Pour $\theta=\theta_{31}$ et $\gamma=(\vec x_1,\vec e_v)$, la projection de la fermeture donne :

$$
\begin{aligned}
b_x+\ell\cos\gamma&=c_x\cos\theta-c_y\sin\theta,\\
b_y+\ell\sin\gamma&=c_x\sin\theta+c_y\cos\theta .
\end{aligned}
$$

En isolant les deux composantes de $\ell\vec e_v$ puis en prenant la norme :

$$\boxed{\ell(\theta)=\sqrt{(c_x\cos\theta-c_y\sin\theta-b_x)^2+(c_x\sin\theta+c_y\cos\theta-b_y)^2}}$$

La grandeur tracée comme course peut être négative ; un entraxe, lui, ne le peut pas. Pour une course nulle au neutre, positive en sortie, il faut donc écrire $\lambda_{45}=\ell(\theta)-\ell(0)$. La loi est déterminée sans angle auxiliaire. Les quatre paramètres nommés sur A2.2–A2.3 doivent être substitués **avec leurs signes** ; les annexes ne permettent pas ici d'en garantir la correspondance lettre par lettre.

> [!PIEGE]
> Ne pas prendre le cosinus d'une transformée de Laplace. La fermeture est géométrique et instantanée ; c'est sa **linéarisation** qui devient un bloc de transfert.

### Q18
> [!INDICATION]
> Identifier la grandeur portée en ordonnée de la figure 13, puis comparer les unités de sa pente à celles du bloc demandé.

#### Solution

La courbe représente un angle en fonction d'une translation. La pente locale s'exprime donc en $\mathrm{rad/m}$ alors que le bloc $H_6=\Lambda_{45}/\Theta_{31}$ doit être en $\mathrm{m/rad}$. Au point de fonctionnement, on prend l'inverse de la pente, ou l'on dérive directement la longueur de Q17.

En effet, la dérivée d'une norme vaut la projection de la dérivée du vecteur sur sa direction unitaire. Au neutre :

$$\left.\frac{\mathrm d\ell}{\mathrm d\theta}\right|_0=\vec e_v(0)\cdot\big(\vec z_1\times\overrightarrow{AC}(0)\big).$$

En coordonnées, il vient :

$$\boxed{H_6=\frac{b_xc_y-b_yc_x}{\ell(0)}\ \text{avec les longueurs exprimées en mètres}}$$

Il s'agit d'un gain pur. La forme vectorielle montre que sa valeur absolue est la distance de l'axe de rotation à la ligne d'action du vérin dans le plan, c'est-à-dire le bras de levier du vérin au neutre. Avec des grandeurs de puissance conjuguées, le même coefficient signé apparaît dans $F\dot\lambda_{45}=M\dot\theta_{31}$. Il n'est pas possible de chiffrer ce coefficient en reliant simplement deux graduations extrêmes : il faudrait deux points de la droite ou les dimensions des attaches.

### Q19
> [!INDICATION]
> Intégrer le bilan de débit à conditions initiales nulles. Quelle serait la course si l'huile était incompressible ? À quoi sert la différence avec la course réelle ?

#### Solution

On conserve le coefficient de compressibilité **tel que donné dans le sujet**, $C_h=V_0/(2\beta)$. En Laplace :

$$Q=Sp\Lambda_{45}+C_h pP.$$

Le premier terme est le débit qui déplace le piston ; le second fait monter la différence de pression. En divisant par $Sp$, puis en isolant $P$ :

$$P=\frac{S}{C_h}\left(\frac{Q}{Sp}-\Lambda_{45}\right).$$

Une réalisation, employée pour la réduction de Q24, est donc :

- $H_1=1/(Sp)$, du débit à la course qu'aurait le piston si toute l'huile contribuait au déplacement ;
- $H_2=S/C_h=2\beta S/V_0$, de la différence entre cette course et la course réelle à la différence de pression.

Le contrôle des dimensions est immédiat : une course en mètres multipliée par $H_2$ doit donner des pascals. Si le schéma place au contraire le comparateur **avant** l'intégration du débit, l'équation à reporter est :

$$\boxed{P=\frac{1}{C_h p}\big(Q-Sp\Lambda_{45}\big)}$$

Dans ce cas, lire $Sp$ sur la branche du débit de déplacement et $1/(C_h p)$ du débit de compression vers la pression. L'équation physique est sans ambiguïté ; les appellations dépendent des signaux inscrits aux bornes des blocs d'A4.

### Q20
> [!INDICATION]
> Pour obtenir deux accélérations angulaires distinctes, combien de systèmes faut-il isoler ? Choisir l'axe de projection qui élimine les réactions inconnues du pivot.

#### Solution

Le tracteur est supposé sans roulis dans ce modèle. On raisonne dans un référentiel galiléen, ou en translation rectiligne uniforme avec le tracteur, et on utilise le théorème du moment dynamique sur $(A,\vec z_1)$. Les inerties notées $J_3,J_2$ sont celles qui interviennent autour de cet axe. La projection évite d'introduire les efforts radiaux du pivot dans les équations scalaires.

1. **Isoler $3$.** Le vérin fournit, avec l'orientation de l'énoncé, le moment $M=Fd$. Lorsque le faux châssis prend de l'avance sur le cadre, les ressorts s'opposent à cet écart et les amortisseurs à la vitesse relative. Leur couple total sur $3$ vaut $-C_s$.
2. **Isoler $2$.** Le vérin n'agit pas directement sur cet ensemble. Par actions réciproques, le couple de suspension vaut $+C_s$.

Avec les moments extérieurs du modèle retenu, on obtient :

$$
\begin{aligned}
C_s&=k_r(\theta_{31}-\theta_{21})+k_v(\dot\theta_{31}-\dot\theta_{21}),\\
J_3\ddot\theta_{31}&=M-C_s,\\
J_2\ddot\theta_{21}&=C_s .
\end{aligned}
$$

> [!METHODE]
> Additionner les deux dernières lignes constitue un contrôle de signe : pour l'ensemble $2+3$, ressort et amortisseur sont internes. Seul le moment du vérin doit rester.

### Q21
> [!INDICATION]
> Transformer les deux équations et regrouper raideur et amortissement sous un même facteur. Utiliser aussi la somme des deux équations : elle ne contient plus ce facteur.

> [!INDICATION]
> Lorsque les numéros de blocs ne sont pas disponibles, commencer par écrire les rapports entre grandeurs physiques explicitement nommées.

#### Solution

On pose $D(p)=k_r+k_vp$ et $M=Fd$. La deuxième équation donne une première fonction canonique :

$$\frac{\Theta_{21}}{\Theta_{31}}=\frac{1+(k_v/k_r)p}{1+(k_v/k_r)p+(J_2/k_r)p^2}.$$

La première peut s'écrire $(J_3p^2+D)\Theta_{31}=M+D\Theta_{21}$. Ainsi, si on la réalise directement, le dénominateur normalisé de ses deux branches est $1+(k_v/k_r)p+(J_3/k_r)p^2$ ; leurs numérateurs sont respectivement $1/k_r$ pour $M$ et $1+(k_v/k_r)p$ pour $\Theta_{21}$.

Il existe une séparation plus courte pour la réduction demandée en Q24. La somme des équations donne exactement :

$$\Theta_{31}=\frac{1}{J_3p^2}M-\frac{J_2}{J_3}\Theta_{21}.$$

Pour un sommateur noté $\Theta_{31}=H_5 M-H_4\Theta_{21}$, les blocs correspondants sont donc **$H_5=1/(J_3p^2)$** et **$H_4=J_2/J_3$**. C'est cette convention de signaux que nous emploierons ; l'annexe A4 n'est pas présente pour y vérifier la numérotation.

En éliminant $\Theta_{31}$ entre la somme et la deuxième équation, on obtient le rapport mécanique complet :

$$\frac{\Theta_{21}}{M}=\frac{D}{p^2[J_2J_3p^2+(J_2+J_3)D]}.$$

Pour la forme canonique, posons $J_\Sigma=J_2+J_3$, $t_v=k_v/k_r$ et $t_J^2=J_2J_3/(k_rJ_\Sigma)$. Les deux transferts d'angle sous l'action du couple sont alors :

$$\boxed{T_{21}=\frac{1+t_vp}{J_\Sigma p^2(1+t_vp+t_J^2p^2)}}$$

$$\boxed{T_{31}=\frac{1+t_vp+(J_2/k_r)p^2}{J_\Sigma p^2(1+t_vp+t_J^2p^2)}}$$

Le double intégrateur a un sens physique : ressorts et amortisseurs s'opposent à une rotation **relative**, pas à une rotation commune de $2$ et $3$. En basse fréquence, le couple extérieur accélère l'inertie totale.

### Q22
> [!INDICATION]
> Compter d'abord les pôles avec leur multiplicité. Sur les tracés élémentaires, distinguer l'identification d'une constante de temps de celle d'un coefficient de double intégration.

#### Solution

La forme donnée comporte $p^2$ et deux facteurs $1+\tau_i p$ au dénominateur. Le modèle non simplifié est **d'ordre quatre**, et non d'ordre trois parce que son degré relatif serait trois. Le zéro $1+\tau_0p$ ne supprime pas un ordre tant qu'une simplification n'est pas établie.

Sur le diagramme de gain, les deux pôles réels produisent chacun une diminution de pente de $20\ \mathrm{dB/décade}$ à partir de leur pulsation de cassure. Le zéro donne une augmentation de pente de même valeur. Pour une pulsation de cassure lue en $\mathrm{rad/s}$, la constante de temps est **son inverse en secondes**. Le pôle de plus grande constante de temps casse en premier.

La droite élémentaire de $K/p^2$ a pour niveau :

$$g(\omega)=20\log_{10}|K|-40\log_{10}\omega$$

en utilisant les valeurs numériques dans les unités du diagramme. On peut donc lire $g(1)$ et calculer $|K|=10^{g(1)/20}$, ou utiliser $|K|=\omega_i^2\,10^{g(\omega_i)/20}$ à une autre pulsation. Pour une entrée en couple et une sortie en angle, $K$ est en $\mathrm{rad/(N\,m\,s^2)}$. Dans la réalisation $H_3=T_{21}$ de Q21, $K=1/J_\Sigma$ ; les constantes du dénominateur vérifient $\tau_1+\tau_2=t_v$ et $\tau_1\tau_2=t_J^2$, et celle du numérateur vaut $t_v$.

Ces relations et les règles de lecture ne donnent pas trois constantes de temps numériques sans inerties ni cassures. Le texte de la figure 15 ne conserve que les noms des axes et de la décomposition.

### Q23
> [!INDICATION]
> Comparer les lieux de cassure des deux facteurs de premier ordre de signes opposés. Que deviennent leurs contributions à la phase s'ils cassent presque à la même pulsation ?

#### Solution

Si $\tau_i$ est voisine de $\tau_0$, le facteur $(1+\tau_0p)/(1+\tau_i p)$ est voisin de 1 sur la bande utile. Sur Bode, il faut constater **à la fois** que les variations de pente se compensent et que les variations de phase se recouvrent. Ce n'est pas le double intégrateur que l'on doit supprimer.

Le modèle réduit garde le coefficient de basse fréquence, et sa constante de temps est celle du pôle non compensé :

$$\boxed{K'=K,\qquad \tau'=\tau_j\quad(j\ne i)}$$

Dans la factorisation mécanique de Q21, $\tau_0=\tau_1+\tau_2$. Lorsque $\tau_1$ est très supérieure à $\tau_2$, c'est bien $\tau_1$ qui est proche de $\tau_0$, et $\tau'=\tau_2$. Graphiquement on lirait $1/\tau'$ à l'endroit où la pente globale passe durablement de $-40$ à $-60\ \mathrm{dB/décade}$. L'absence du tracé empêche l'identification numérique de $K'$ et $\tau'$.

> [!PIEGE]
> Deux cassures proches justifient une **approximation**. Elles ne prouvent pas qu'un pôle et un zéro sont rigoureusement égaux dans le système physique.

### Q24
> [!INDICATION]
> Nommer les signaux aux points de branchement : débit, pression, couple, angle du faux châssis, angle du cadre. Quel angle intervient dans la course qui rétroagit sur la pression ?

> [!INDICATION]
> Une réduction possible consiste à exprimer les deux angles en fonction d'un même couple, puis à éliminer ce couple dans l'équation hydraulique.

#### Solution

Posons $U$ la commande du distributeur. La chaîne directe jusqu'au couple comporte $Q=K_{sd}U$ et $M=SdP$. Attention à la branche de retour : $\Lambda_{45}=H_6\Theta_{31}$, puisque c'est **le faux châssis** qui porte l'attache du vérin. En revanche, la sortie demandée est $\Theta_{21}$.

Avec $T_{31}=\Theta_{31}/M$ et $T_{21}=\Theta_{21}/M$, le bilan hydraulique s'écrit :

$$K_{sd}U=SpH_6T_{31}M+\frac{C_h p}{Sd}M.$$

En isolant $M$, puis en multipliant par $T_{21}$, on trouve :

$$\boxed{F_{\rm DYN}(p)=\frac{K_{sd}Sd\,T_{21}(p)}{C_h p+S^2d\,pH_6(p)T_{31}(p)}}$$

Cette écriture permet de contrôler toute réduction d'A4 sans dépendre de la façon dont sont répartis les gains dans les blocs.

Pour retrouver la présentation demandée, utilisons la réalisation explicite de Q19 et Q21 :

- $P=H_2(H_1K_{sd}U-H_6\Theta_{31})$ ;
- $A=SdH_2$, conversion de l'écart de course en couple ;
- $B=T_{21}$, transfert du couple $Fd$ vers l'angle $\Theta_{21}$, de la forme donnée pour $H_3$ ;
- $\Theta_{31}=H_5M-H_4\Theta_{21}$, donc $T_{31}=H_5-BH_4$.

Il vient $M=A[H_1K_{sd}U-H_6(H_5-BH_4)M]$. Après regroupement :

$$\boxed{F_{\rm DYN}=\frac{ABH_1K_{sd}}{1+AH_6(H_5-BH_4)}}$$

Le signe moins à l'intérieur du crochet provient de la répartition du moment dynamique entre les deux solides ; le signe plus dans le dénominateur provient du retour de la course dans le modèle de pression. Si les entrées des blocs d'A4 sont normalisées autrement, il faut conserver ces deux relations physiques plutôt que leur attribuer des numéros par analogie.

**Étude de l'asservissement de roulis.** Pour les cinq dernières questions, on repart du modèle réduit fourni, après fermeture des boucles internes de vitesse et d'accélération. Il n'est pas nécessaire de connaître les valeurs numériques manquantes de Q22 pour poursuivre.

### Q25
> [!INDICATION]
> Si le diagramme n'est pas accessible, retrouver la lecture par le calcul. La phase doit être évaluée à la pulsation où le **module réel** vaut un.

#### Solution

Avec $K_{\rm dyn}=1$ et $T=1$ s, la boucle ouverte sans correcteur est :

$$L_0(j\omega)=\frac{1}{j\omega(1+j\omega)}.$$

Le module est $1/[\omega\sqrt{1+\omega^2}]$. Pour qu'il vaille un, le nombre $z=\omega^2$ doit vérifier $z^2+z-1=0$. Seule la racine positive a un sens. On trouve :

$$\boxed{\omega_c=\sqrt{\frac{\sqrt5-1}{2}}\simeq0{,}79\ \mathrm{rad/s}}$$

La phase du premier facteur vaut $-90^\circ$ et celle du second $-\arctan\omega_c$. On lit donc, de manière équivalente au calcul, une phase d'environ $-128^\circ$, puis :

$$\boxed{M_0=180^\circ+\arg L_0(j\omega_c)\simeq52^\circ}$$

La boucle non corrigée possède une marge positive. Ce constat ne suffit pas pour déclarer conforme l'Id 1.6.3 : il faut que sa marge **minimale exigée** soit inférieure ou égale à cette valeur, seuil non reproduit.

> [!PIEGE]
> La pulsation $1/T=1\ \mathrm{rad/s}$ est la cassure du pôle, pas la coupure réelle de la boucle. À cette pulsation le module est déjà inférieur à un.

### Q26
> [!INDICATION]
> Localiser d'abord le zéro et le pôle du correcteur. Pour étudier la coupure, calculer son module à la pulsation de son maximum de phase.

#### Solution

Le correcteur est :

$$C(p)=\frac{1}{\sqrt a}\frac{1+a\tau p}{1+\tau p},\qquad a>1.$$

Le zéro casse à $1/(a\tau)$, avant le pôle à $1/\tau$. La phase du numérateur augmente donc plus tôt que le retard du dénominateur : c'est une **avance de phase**. Son maximum est atteint à la moyenne géométrique des deux pulsations, $\omega_m=1/(\tau\sqrt a)$.

En ce point, $a\tau\omega_m=\sqrt a$ et $\tau\omega_m=1/\sqrt a$. On obtient :

$$|C(j\omega_m)|=\frac{1}{\sqrt a}\sqrt{\frac{1+a}{1+1/a}}=1.$$

On choisit donc $\omega_m=\omega_c$ de Q25. Le gain corrigé à l'ancienne coupure reste $0$ dB, mais la phase y augmente. **La coupure est conservée par le centrage et la normalisation ensemble.** Le seul nom de « correcteur à avance » ne permettrait pas cette conclusion ; ailleurs qu'au centre son module n'est pas généralement égal à un.

### Q27
> [!INDICATION]
> La phase à ajouter n'est pas la marge totale demandée. Déduire d'abord la différence entre la marge cible et la marge existante, puis imposer le centrage du correcteur.

#### Solution

Notons $M_{\rm req}$ la valeur portée par l'Id 1.6.3. Si la boucle a besoin d'une avance, choisir à la limite $\varphi_m=M_{\rm req}-M_0$, avec $M_0\simeq52^\circ$. Le paramètre $a$ résulte de la relation du sujet :

$$\sin\varphi_m=\frac{a-1}{a+1}.$$

En isolant $a$, puis en centrant comme à la Q26 :

$$
\begin{aligned}
a&=\frac{1+\sin\varphi_m}{1-\sin\varphi_m},\\
\tau&=\frac{1}{\omega_c\sqrt a}\simeq\frac{1{,}27}{\sqrt a}\ \mathrm s .
\end{aligned}
$$

Le résultat doit avoir $a>1$ et $\tau$ en secondes. Si la marge initiale répond déjà à l'exigence, il n'y a pas de déficit à combler. S'il faut une marge strictement supérieure à un seuil, viser un peu au-dessus. Enfin une seule cellule d'avance de cette forme donne une avance maximale strictement inférieure à $90^\circ$. L'annexe 3 est indispensable pour remplacer $M_{\rm req}$ par un chiffre et obtenir le couple numérique $(a,\tau)$.

### Q28
> [!INDICATION]
> Distinguer les propriétés qui se lisent en réponse indicielle de celle qui se lit en boucle ouverte. Vérifier aussi quel correcteur a servi à produire chaque courbe.

#### Solution

Pour exploiter la courbe du document-réponse, il faudrait relever, avec leurs unités :

1. **La précision.** Pour un échelon de consigne $r_0$, comparer la limite $y_\infty$ à $r_0$. Dans le modèle stable à retour unitaire, $e_\infty=r_0/[1+L(0)]$ au sens de la limite en basse fréquence. L'intégrateur de la chaîne donne donc $e_\infty=0$ s'il n'est pas compensé par un zéro à l'origine.
2. **La rapidité et l'excursion transitoire.** Repérer le premier instant après lequel la sortie reste dans la bande prescrite autour de sa valeur finale. Pour une bande à 5 %, on ne retient pas la première **traversée** de la valeur finale. Si un dépassement est spécifié, relever aussi le pic et le rapporter à l'amplitude de l'échelon.
3. **La stabilité relative.** Reporter la marge de phase évaluée en boucle ouverte et la comparer au seuil de l'Id 1.6.3. Le réglage de Q27 construit cette marge pour la cellule à avance choisie.

La courbe mentionnée pour cette question est celle d'un **PID optimisé**. La marge d'un correcteur ne vaut pas automatiquement pour un autre : si ce PID diffère du correcteur précédent, il faut ses données fréquentielles pour certifier sa marge. L'extrait permet de prévoir la précision indicielle du modèle intégrateur, pas de donner le temps de réponse mesuré ni de certifier toutes les exigences 1.6.1 à 1.6.3.

### Q29
> [!INDICATION]
> Mettre la variation de consigne à zéro et conserver l'entrée additive du côté de la sortie. Comparer ensuite le transfert obtenu au transfert de suivi.

#### Solution

Dans le modèle de la figure 16, $\Theta_{20}=\Theta_{21}+\Theta_{10}$ et la correction dépend de l'erreur de position absolue. Pour les variations autour d'une consigne constante, l'erreur vaut $-\Delta\Theta_{20}$. Avec $L=C F_{\rm DYN2}$ :

$$(1+L)\Delta\Theta_{20}=\Delta\Theta_{10}.$$

Le transfert de rejet est donc $S_{\rm pert}=1/(1+L)$, alors que le transfert de suivi est $T_{\rm suivi}=L/(1+L)$. On a exactement $S_{\rm pert}=1-T_{\rm suivi}$. Si le graphe disponible représente la réponse de suivi à un échelon unitaire, on propose donc le tracé suivant :

$$\boxed{\Delta\theta_{20}(t)=0{,}1\,[1-y_{u,\rm suivi}(t)]\quad(t\geq0)}$$

Pour une courbe de suivi non unitaire, la normaliser d'abord par l'amplitude de son échelon. À l'instant du saut de perturbation, l'actionneur n'a pas encore bougé : l'angle absolu saute de $+0{,}1$ rad. Ensuite le correcteur commande une rotation en sens inverse. Dans la boucle stable de gain statique ouvert infini, l'angle absolu revient à sa valeur initiale, tandis que l'angle du cadre par rapport au tracteur change de $-0{,}1$ rad au total. Si la réponse de suivi dépasse sa cible, la réponse au dévers passe temporairement sous sa valeur initiale.

**Conclusion :** contrairement à la suspension passive de Q16, le système asservi rejette le dévers constant en régime permanent. Le temps passé hors tolérance se vérifie sur la courbe et avec le critère précis de l'Id 1.4.3.1 ; il ne découle pas du seul théorème de la valeur finale.

## Bilan

Trois méthodes peuvent être reprises dans d'autres sujets :

- **Choisir un intermédiaire mesurable.** Pour le pliage, c'est l'entraxe du vérin, puis le volume de la chambre alimentée. Cela évite de confondre déplacement d'une articulation, course de tige et distance parcourue par le bout du bras.
- **Projeter sur l'axe qui gouverne le phénomène.** L'axe de virage sert à calculer l'accélération, l'axe d'escamotage à tester le maintien. Le ressort doit satisfaire deux inégalités de sens opposés ; connaître un seul seuil ne suffit pas pour le choisir.
- **Nommer l'entrée et la sortie avant d'utiliser une formule d'automatique.** Angle absolu et angle relatif n'ont pas la même résonance ; coupure et cassure ne désignent pas la même pulsation ; suivi et rejet donnent des réponses complémentaires. Les vérifications $\omega_c\simeq0{,}79\ \mathrm{rad/s}$, $M_0\simeq52^\circ$ et $S_{\rm pert}(0)=0$ testent trois propriétés distinctes de la boucle.
