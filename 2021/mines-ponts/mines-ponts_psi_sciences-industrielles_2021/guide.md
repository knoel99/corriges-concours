# Mines-Ponts PSI — Sciences industrielles 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bfe9c1b2f635c9ee5fa366b052eba56134f04fa8#diff-a2472dabb46288857a083cc63b01cbc14b6221e35132415d44408ef183e4fa95) |

## Présentation du sujet

Pendant un essai de traction, on veut attribuer les efforts mesurés au comportement de la maquette dans l'eau, et non aux irrégularités de l'entraînement ou au poids du support. Trois études traduisent cette préoccupation :

- **Entraîner le chariot, Q1 à Q10.** Le profil de vitesse fixe l'accélération ; l'énergie cinétique fixe le couple ; les réactions du rail fixent l'adhérence nécessaire. L'étude énergétique seule ne permet pas de choisir le bandage.
- **Interpréter les efforts mesurés, Q11 à Q22.** Il faut d'abord identifier la liberté du mât, puis distinguer les efforts exercés par l'eau, les efforts transmis par le guidage et ceux lus sur les six capteurs.
- **Régler la vitesse, Q23 à Q33.** Le sujet fait étudier successivement l'effet d'une perturbation, la précision d'un PI, puis les marges et les réponses temporelles d'un PID. Un bon suivi simulé ne dit pas encore si le moteur peut recevoir la tension demandée.

**Organisation des quatre heures, sans calculatrice.** On peut réserver environ une heure à la dynamique du chariot, une heure et demie à la balance, puis une heure et quart à la commande, en gardant un quart d'heure pour les signes, les unités et les conclusions. Q1, Q8 à Q10, Q15, Q19, Q23, Q25 et Q29 sont de bons points de reprise. La difficulté principale est le changement d'isolement en mécanique ; en automatique, c'est le changement de modèle entre le correcteur proportionnel et les deux correcteurs intégrateurs.

Les seuils chiffrés de l'exigence 1.2 (annexe 4) et les diagrammes de référence du cahier réponse ne sont pas reproduits ici : les conditions des Q26 à Q28, Q30 et Q32 sont établies avec des seuils littéraux, $E_{\max}$ pour l'erreur de traînage et $\varphi_{\min}$ pour la marge de phase. Les relevés de la Q32 sont faits sur les figures 13 et 14, puis recoupés par un calcul.

## Partie 2 — Étude de l'exigence 1.1.1 : « Durée de l'essai »

**2.1 — Détermination de l'accélération minimale.** La longueur utile est imposée. Le temps passé à accélérer consomme une partie de cette longueur sans fournir de mesure à vitesse constante.

### Q1
> [!INDICATION]
> Sur un diagramme vitesse-temps, quelle aire mesure la distance parcourue ? Commencer par retrancher la distance utile à l'acquisition.

> [!INDICATION]
> Accélération et décélération ont même norme. Comparer les aires des deux triangles avant de calculer la pente.

#### Solution

Notons $D=X_f-X_0$. Durant le palier, le chariot parcourt $V_m t_{acq}$. Durant une rampe, sa vitesse moyenne vaut $V_m/2$ ; les deux rampes durent chacune $T_1$. On doit donc avoir

$$D-V_m t_{acq}=V_mT_1.$$

La durée d'accélération et sa pente se déduisent dans cet ordre :

$$\begin{aligned}
T_1&=\frac{D-V_m t_{acq}}{V_m},\\
\gamma&=\frac{V_m^2}{D-V_m t_{acq}} .
\end{aligned}$$

Le chariot n'utilise que $130-10=120\ \mathrm m$. Le palier en prend $80$, chaque rampe en prend $20$.
On a donc **$T_1=5\ \mathrm s$**, puis **$\gamma=1{,}6\ \mathrm{m\,s^{-2}}$**.
Le palier va de $5$ à $15\ \mathrm s$ et le chariot est arrêté à $20\ \mathrm s$. Si l'on demandait seulement de ne pas dépasser la course disponible, cette valeur de $\gamma$ serait la borne inférieure.

**2.2 — Dimensionnement de la motorisation.** Le modèle étudié garde deux roues motrices, pas les huit roues de la machine réelle. On utilise les masses de ce modèle sans réintroduire de facteur de symétrie.

### Q2
> [!INDICATION]
> Écrire le champ de vitesse de la roue entre son centre et son point de contact inférieur. Préciser d'abord dans quel sens la rotation est positive.

> [!INDICATION]
> Pour chaque roue, compter séparément l'énergie de translation du centre d'inertie et l'énergie de rotation autour de ce centre.

#### Solution

Prenons $\vec\Omega_{1/0}=\omega_R\vec z_0$. Le châssis ne tourne pas, donc la vitesse de rotation par rapport à (3) est aussi celle par rapport au sol. Si $I_1$ est le contact inférieur, $\overrightarrow{O_1 I_1}=-R\vec y_0$. La formule de transport des vitesses donne

$$\vec V_{I_1\in1/0}=V_3\vec x_0+\omega_R\vec z_0\times(-R\vec y_0).$$

L'annulation de cette vitesse impose **$V_3=-R\omega_R$** : une roue allant vers les $x_0$ croissants tourne dans le sens négatif de $\vec z_0$. En normes, on retrouverait le produit usuel du rayon par la vitesse angulaire.

La plateforme n'a qu'une énergie de translation, $\tfrac12m_3V_3^2$. Chaque roue a une énergie de translation $\tfrac12m_RV_3^2$ et une énergie de rotation $\tfrac12J_R\omega_R^2$. En négligeant les inerties des motoréducteurs comme demandé,

$$E_C(\Sigma/0)=\frac12\left(m_3+2m_R+\frac{2J_R}{R^2}\right)V_3^2.$$

Une roue ajoute $200\ \mathrm{kg}$ de masse réelle et $20/(0{,}25)^2=320\ \mathrm{kg}$ de masse ramenée par rotation. D'où **$M_{eq}=7\,040\ \mathrm{kg}$**.

> [!PIEGE]
> $M_{eq}$ sert à écrire une énergie avec la seule vitesse $V_3$. Ce n'est pas la masse pesante du système : le terme $J_R/R^2$ n'ajoute pas de poids.

### Q3
> [!INDICATION]
> Classer les actions d'après la frontière de $\Sigma$. Pour chaque force extérieure, chercher la vitesse de son point d'application, pas seulement la vitesse du chariot.

> [!INDICATION]
> À l'intérieur d'une machine, la paire d'actions rotor/stator peut fournir une puissance même si sa résultante globale est nulle.

#### Solution

Le rail et la Terre sont extérieurs à $\Sigma$.

- Les poids de la plateforme et des roues sont verticaux. Tous les centres d'inertie se déplaçant horizontalement, chaque produit force-vitesse est nul.
- Au contact de chacune des roues avec le rail, il y a une force normale et une force tangentielle. La vitesse du point matériel auquel elles s'appliquent est nulle par roulement sans glissement. **Même la force tangentielle ne développe pas de puissance.**
- Les actions fluides sont négligées dans cette partie.

Ainsi $\mathcal P_{\rm ext}=0$. Les liaisons internes passives sont parfaites ; dans le réducteur, le travail reçu à un arbre se retrouve à l'autre sans perte. Reste la conversion électromécanique : pour une motorisation, la puissance mécanique produite vaut $C_m\omega_m$. Avec $\omega_R=k\omega_m$, la puissance intérieure totale est

$$\boxed{\mathcal P_{\rm int}=-\frac{2C_m}{kR}V_3}.$$

> [!METHODE]
> On peut faire le bilan côté moteurs avec $C_m\omega_m$ ou côté roues avec $C_R\omega_R$. L'égalité de ces deux puissances traduit le rendement unité ; elle interdit de les compter deux fois.

### Q4
> [!INDICATION]
> Dériver l'énergie de Q2 avec $M_{eq}$ constant et identifier la somme des puissances de Q3.

#### Solution

Dans le référentiel galiléen du sol, $\mathrm dE_C/\mathrm dt=\mathcal P_{\rm ext}+\mathcal P_{\rm int}$. En phase 1 :

$$M_{eq}V_3\gamma=-\frac{2C_m V_3}{kR}.$$

On simplifie pour $V_3\ne0$ ; le résultat se prolonge au démarrage. Il faut à chacun des deux moteurs

$$C_m=-\frac{kR M_{eq}\gamma}{2}.$$

Le produit $kR$ vaut $0{,}01\ \mathrm m$. On trouve **$C_m\simeq-56{,}3\ \mathrm{N\,m}$** et, côté roue, $C_R=C_m/k=-1\,408\ \mathrm{N\,m}$. Le signe négatif n'indique pas un freinage : la roue et le moteur tournent eux aussi dans le sens négatif, donc la puissance fournie est positive.

**2.3 — Détermination du facteur de frottement minimal.** Il faut maintenant séparer effort tangentiel et charge normale, roue par roue. Le théorème de l'énergie, qui faisait disparaître les actions du rail, n'est plus le bon outil.

### Q5
> [!INDICATION]
> Choisir $O_1$ pour exprimer le moment dynamique. Distinguer les actions qui passent par ce point de celle dont la ligne d'action peut en être décalée.

#### Solution

En $O_1$, centre d'inertie, il n'y a pas de terme de transport de la résultante dynamique. L'axe de rotation est principal dans le modèle plan et de direction fixe. Le moment dynamique est donc

$$\vec\delta_{O_1}(1/0)=J_R\dot\omega_R\,\vec z_0.$$

L'inventaire sur **la roue seule** est le suivant, en donnant pour chaque torseur le couple (résultante ; moment) :

- au centre $O_1$, le poids : $(-m_Rg\vec y_0\,;\,\vec 0)$ ;
- en $O_1$, la liaison pivot de (3) sur (1) : $(X_{31}\vec x_0+Y_{31}\vec y_0\,;\,\vec 0)$ en modèle plan ;
- en $O_1$, le réducteur sur la roue : $(\vec 0\,;\,C_R\vec z_0)$ ;
- au contact $I_1$, le rail sur la roue : $(X_{01}\vec x_0+Y_{01}\vec y_0\,;\,\vec 0)$, la résistance au roulement étant négligée.

Le rail n'exerce pas de couple **en $I_1$**. Il peut néanmoins exercer un moment non nul **en $O_1$**.

### Q6
> [!INDICATION]
> Transporter en $O_1$ le moment de la réaction du rail. N'introduire le résultat énergétique pour le couple qu'après avoir écrit le théorème du moment.

#### Solution

Le bras de levier du contact est $-R\vec y_0$. Son produit vectoriel avec l'effort tangentiel est $+RX_{01}\vec z_0$. Les seules contributions suivant $\vec z_0$ sont donc le moment de cet effort et le couple d'entraînement :

$$J_R\dot\omega_R=C_R+RX_{01}.$$

Avec le roulement et la Q4, on obtient successivement

$$\begin{aligned}
X_{01}&=-\frac{J_R}{R^2}\gamma-\frac{C_R}{R},\\
X_{01}&=\left(\frac{M_{eq}}2-\frac{J_R}{R^2}\right)\gamma,\\
X_{01}&=\left(\frac{m_3}2+m_R\right)\gamma .
\end{aligned}$$

L'inertie de rotation n'apparaît plus dans le dernier résultat : la part du couple destinée à accélérer la rotation a déjà été retranchée. La même équation et le même couple s'appliquent à l'arrière. Ainsi **$X_{01}=X_{02}=5\,120\ \mathrm N$**. Leur somme est bien la masse réelle $m_3+2m_R$ multipliée par $\gamma$.

### Q7
> [!INDICATION]
> Deux réactions normales sont inconnues. Chercher un point où le moment de toute la réaction arrière est nul et où la réaction avant garde un bras de levier.

> [!INDICATION]
> Pour transporter le moment dynamique d'un solide, utiliser la hauteur de son centre d'inertie **au-dessus du rail**.

#### Solution

On rassemble de nouveau tous les solides dans $\Sigma$. Prenons le moment en $I_2$, contact arrière, et projetons-le sur $\vec z_0$. L'effort avant horizontal a sa ligne d'action sur la droite des deux contacts : il disparaît. La normale avant a un bras de levier $2L$.

Calculons séparément les contributions dynamiques en $I_2$ :

| Solide | Moment dynamique au centre, suivant $\vec z_0$ | Terme dû à l'accélération du centre |
|---|---:|---:|
| Plateforme | $0$ | $-(H+R)m_3\gamma$ |
| Roue avant | $J_R\dot\omega_R$ | $-Rm_R\gamma$ |
| Roue arrière | $J_R\dot\omega_R$ | $-Rm_R\gamma$ |

Ainsi,

$$\delta_{I_2,z}=-\left[m_3(H+R)+2Rm_R+\frac{2J_R}{R}\right]\gamma.$$

La masse réelle est $M=m_3+2m_R$. Le poids de la plateforme a pour bras $L$, celui de la roue avant $2L$, celui de la roue arrière zéro. Le moment de tous les poids vaut donc $-LMg$. Le théorème demandé donne

$$2L Y_{01}-L M g=-(m_3H+R M_{eq})\gamma.$$

On en tire

$$\boxed{Y_{01}=\frac{Mg}{2}-\frac{(m_3H+R M_{eq})\gamma}{2L}}.$$

> [!METHODE]
> Deux contrôles de signe : à accélération nulle, l'avant porte la moitié du poids ; en accélération vers l'avant, il se décharge. Un signe « plus » donnerait le transfert de charge inverse.

### Q8
> [!INDICATION]
> Une fois la charge avant connue, chercher un bilan qui ne fasse intervenir ni bras de levier ni inertie de rotation.

#### Solution

Garder $\Sigma$ isolé. Inventorier les actions du rail aux deux contacts et les poids ; les couples des motoréducteurs restent internes. Appliquer la résultante dynamique sur la verticale. La composante verticale de l'accélération de chaque centre de masse est nulle. On a ainsi $Y_{01}+Y_{02}-Mg=0$ : **reporter $Y_{01}$ de Q7 suffit**. Il n'est pas nécessaire de refaire un calcul de moment.

### Q9
> [!INDICATION]
> Au contact adhérent, la loi de Coulomb est une inégalité. Demander pour quel facteur le point de fonctionnement se trouve juste à la limite de cette inégalité.

#### Solution

Au contact $i$, la normale doit être positive et l'effort tangentiel doit vérifier $|X_{0i}|\le fY_{0i}$. On utilise les efforts calculés pour la phase la plus contraignante, puis on prend le plus petit $f$ compatible :

$$f_{i,\min}=\frac{|X_{0i}|}{Y_{0i}}.$$

Pour la demi-machine modélisée, la charge statique vaut $32\,000\ \mathrm N$ par roue. Le transfert de charge vaut $3\,104\ \mathrm N$.
On divise donc $5\,120\ \mathrm N$ par $28\,896\ \mathrm N$ à l'avant et par $35\,104\ \mathrm N$ à l'arrière. D'où **$0{,}177$ à l'avant et $0{,}146$ à l'arrière**, en accord avec l'énoncé.

> [!PIEGE]
> Une roue qui roule sans glisser ne vérifie pas nécessairement $|X|=fY$. L'égalité donne ici le facteur **minimal** pour des efforts déjà connus.

### Q10
> [!INDICATION]
> Identifier ce que modifient physiquement les roues libres, puis appliquer séparément le coefficient de sécurité. Le matériau doit convenir au contact le plus défavorable.

#### Solution

Les roues libres reprennent environ la moitié de la normale mais ne reprennent pas la force de propulsion. Pour une roue motrice, le rapport $|X|/Y$ est alors **multiplié par deux**. Le contact le plus exigeant nécessite déjà environ $2\times0{,}177=0{,}354$.

Le coefficient de sécurité est un deuxième facteur, cette fois de dimensionnement :

$$f_{\rm requis}\simeq 2\times0{,}354=0{,}708.$$

Il faut un couple de matériaux garantissant **$f\gtrsim0{,}71$**. Comparer à la valeur la plus basse garantie, et non à la plus haute espérée : pour l'acier et le caoutchouc secs, la borne basse est 1. **Retenir le caoutchouc pour toutes les roues.** Aucun des trois autres bandages du tableau ne passe ce test.

## Partie 3 — Étude de l'exigence 3 : « Acquérir les données »

**3.1 — Principe de la mesure de l'action de l'eau sur la maquette.** Le chemin des actions est : eau sur maquette (5), guidage vers (4), barres vers plateforme (3). À chaque étape, se demander quelles composantes peuvent franchir la liaison.

**3.2 — Étude de la liaison entre l'ensemble (5) et le solide (4).** On notera $[\mathcal T]_P$ le tableau des composantes d'un torseur : première colonne pour la résultante, seconde colonne pour le moment en $P$, lignes dans l'ordre $x_0,y_0,z_0$.

### Q11
> [!INDICATION]
> Une sphère sur un plan lisse transmet une force normale, sans couple au contact. Pour additionner les trois torseurs de 8b, choisir un point sur les lignes d'action.

> [!INDICATION]
> Au deuxième niveau, examiner séparément le contact en $S'$. Son intérêt dépend de sa ligne d'action, pas du seul fait qu'il s'agit d'un quatrième contact.

#### Solution

Pour un contact en $P$, la contribution au moment en $L$ est $\overrightarrow{LP}\times\vec F_P$.

Sur la figure 8b, les trois contacts sont à la distance $r_5$ de $L$ et leurs normales sont portées par $(L,\vec x_1)$, $(L,\vec x_2)$ et $(L,\vec x_0)$ : les trois lignes d'action concourent en $L$ et les trois produits vectoriels s'annulent.

Avec $\alpha=\pi/3$, on a $\vec x_1=\frac12\vec x_0-\frac{\sqrt3}2\vec z_0$ et $\vec x_2=-\frac12\vec x_0-\frac{\sqrt3}2\vec z_0$. Ces directions radiales engendrent le plan transversal $(\vec x_0,\vec z_0)$ : il reste deux composantes indépendantes de force,

$$[\mathcal T^1_{4\to5}]_L=
\begin{pmatrix}X_1&0\\0&0\\Z_1&0\end{pmatrix}$$

avec

$$\begin{aligned}
X_1&=X_R+\frac{X_P-X_Q}2,\\
Z_1&=-\frac{\sqrt3}2\,(X_P+X_Q).
\end{aligned}$$

C'est une **liaison linéaire annulaire** de centre $L$, d'axe $(L,\vec y_0)$. Elle interdit les translations transversales de son centre, mais ce premier étage seul ne fixe pas l'orientation du mât.

Au niveau de $L'$, les trois contacts radiaux jouent le même rôle : leur résultante est un vecteur du plan transversal, de moment nul en $L'$.

Le contact antirotation $S'$, tel que $\overrightarrow{S'L'}=d_5\vec x_0$, a pour normale $\vec z_0$ : sa ligne d'action ne passe pas par $L'$.
Pour une action $Z_{S'}\vec z_0$, le moment en $L'$ vaut $\overrightarrow{L'S'}\times Z_{S'}\vec z_0=d_5Z_{S'}\vec y_0$, perpendiculaire au plan transversal.
Avec $M_2=d_5Z_{S'}$, la forme est

$$[\mathcal T^2_{4\to5}]_{L'}=
\begin{pmatrix}X_2&0\\0&M_2\\Z_2&0\end{pmatrix}.$$

C'est la **concurrence des normales** en 8b, et le **décalage** de la normale du contact antirotation en 8c, qui distinguent les deux torseurs.

### Q12
> [!INDICATION]
> Ne pas juxtaposer deux tableaux réduits en des points différents. Transporter le second en $L$, puis rechercher la composante qui est identiquement nulle.

#### Solution

Pour transporter de $L'$ en $L$, on **ajoute** $\overrightarrow{LL'}\times\vec R_2$ au moment en $L'$. Comme $\overrightarrow{LL'}=-h_5\vec y_0$, on obtient

$$\overrightarrow{LL'}\times\vec R_2=-h_5 Z_2\vec x_0+h_5 X_2\vec z_0.$$

Ainsi les deux étages espacés peuvent reprendre des moments de basculement, alors qu'un seul étage radial en est incapable. La somme est

$$[\mathcal T_{4\to5}]_L=
\begin{pmatrix}
X_1+X_2&-h_5Z_2\\
0&M_2\\
Z_1+Z_2&h_5X_2
\end{pmatrix}.$$

Pour $h_5\ne0$, les trois moments et les deux efforts transversaux peuvent être réglés indépendamment. Il manque l'effort dans la direction $\vec y_0$ : la liaison parfaite équivalente est une **glissière de direction verticale**. Elle laisse la maquette monter ou descendre sans que le guidage la porte. Un encastrement imposerait une altitude, fausserait l'équilibre de flottaison et empêcherait le mouvement vertical dû à la houle.

**3.3 — Réglage de la ligne de flottaison.** L'eau est ici sans houle. La poussée est imposée par le volume déplacé ; le contrepoids modifie le poids apparent de la maquette suspendue.

### Q13
> [!INDICATION]
> Isoler le système prescrit avec le brin qui relie ses éléments. Pour éliminer la réaction du support, projeter le bilan de moments sur l'axe du pivot.

#### Solution

Sur l'ensemble poulie-contrepoids agissent la réaction du support, le poids $-m_7g\vec y_0$ et l'action du brin côté maquette $F_{56}\vec y_0$. La poulie et le câble ne pèsent pas dans le modèle. Le poids du contrepoids a la verticale de $I_6$ pour ligne d'action ; la force du brin côté maquette a la verticale de $J_6$ pour ligne d'action.

Ces verticales sont tangentes aux deux côtés de la poulie. Leurs bras de levier sont égaux à $R_6$ en valeur absolue ; le pivot ne transmet pas de moment sur son axe. L'équilibre donne donc

$$R_6 F_{56}+R_6 m_7g=0.$$

**$F_{56}=-m_7 g$.** Le signe est essentiel : c'est l'action **sur la poulie**, comptée vers le haut. Sur la maquette, le câble exerce au contraire une force vers le haut. Les longueurs verticales des brins n'interviennent pas dans les bras de levier.

### Q14
> [!INDICATION]
> Écrire d'abord l'équilibre vertical sans détailler la forme de coque. La poussée doit compenser le poids qui n'est pas repris par le câble.

> [!INDICATION]
> Pour passer d'un volume déplacé à une profondeur, identifier sur la vue de coque l'aire d'une tranche horizontale et, si elle varie, l'intégrer.

#### Solution

Soit $\mathcal V_{L_5,e_5}(h)$ le volume immergé jusqu'à la cote $h$ depuis le bas de la coque. L'énoncé impose le passage de la poussée par $G_5$ ; il ne faut donc pas calculer ici un autre centre de poussée :

$$[\mathcal T_{\rm eau\to5}]_{G_5}=
\begin{pmatrix}
0&0\\
\rho g\,\mathcal V_{L_5,e_5}(h_i)&0\\
0&0
\end{pmatrix}.$$

Sur (5), la composante verticale du guidage est nulle. La tension et la poussée sont ascendantes, le poids descendant. Après division du bilan vertical par $g$, il reste

$$\boxed{\rho\,\mathcal V_{L_5,e_5}(h_i)=m_5-m_7}.$$

La coque est un prisme à parois verticales (figures 9a et 9c) : l'aire de coupe $S$ ne dépend pas de la cote, donc $\mathcal V_{L_5,e_5}(h)=S\,h$. Elle se lit sur la figure 9c à partir des cotes $L_5$, $e_5$ et $2e_5$. Finalement

$$\boxed{h_i=\frac{m_5-m_7}{\rho S}}.$$

Le résultat sur le **volume** déplacé, $\mathcal V=(m_5-m_7)/\rho$, ne dépend pas de la forme de la coque.

### Q15
> [!INDICATION]
> Décomposer la masse de (5) en masse de maquette et masse de mât. Examiner ensuite quelle équation serait modifiée par un déplacement latéral du point d'attache.

#### Solution

À une hauteur cible $h^\star$ correspond le choix

$$m_7=m_5-\rho\mathcal V_{L_5,e_5}(h^\star).$$

Cela satisfait l'exigence de réglage dans la plage d'immersion et de contrepoids disponible. Pour voir la compensation, écrivons ce choix sous la forme

$$m_7=m_{\rm mât}+\big[m_{\rm maquette}-\rho\mathcal V_{L_5,e_5}(h^\star)\big].$$

La première part neutralise l'influence du mât. La seconde est l'ajustement de flottaison par rapport à la maquette seule. Si l'on veut sa flottaison naturelle, la quantité entre crochets est nulle. C'est ainsi qu'**une seule force réglable** réalise les deux fonctions sans exiger deux mécanismes.

Déplacer $A_5$ ne modifie ni la direction verticale de la tension, dans l'hypothèse du sujet, ni sa norme. Cela modifie son moment en $G_5$, repris par la glissière, et non la résultante verticale. **Pas d'effet sur $h_i$ dans ce modèle.** Sur un bateau libre de basculer, on ne pourrait pas écarter aussi vite l'effet d'un point d'attache déporté.

**3.4 — Détermination du torseur des actions mécaniques de l'eau sur la maquette.** Avec la houle, la poussée statique ne suffit plus pour décrire l'eau. En revanche, (4) reste immobile tandis que (5) ne fait que translater verticalement : on n'appliquera pas le même bilan aux deux solides.

### Q16
> [!INDICATION]
> Distinguer la mobilité de (4) par rapport à (3) et les mouvements possibles des barres qui n'entraînent aucun mouvement de (4).

#### Solution

En modèle réduit, une barre à deux rotules impose une distance, donc une seule contrainte scalaire. Six barres imposent six contraintes ; dans la configuration de mesure décrite, (4) est immobilisé. Il n'y a donc pas de contrainte redondante sur les six mouvements possibles de (4).

On peut vérifier par le comptage détaillé. En prenant (3) comme bâti, il reste (4) et six barres, soit sept solides. Les douze rotules apportent $12\times3=36$ inconnues statiques. Chaque barre peut tourner autour de la droite de ses deux rotules sans bouger ses extrémités : il y a six mobilités internes. La formule spatiale donne

$$h=36-6\times7+6=0.$$

**Le montage est isostatique.** Les efforts axiaux sont déterminés par l'équilibre ; aucun calcul de raideur n'est requis pour répartir le chargement entre les barres.

> [!PIEGE]
> Deux rotules concentriques en $A$ ne constituent pas une seule liaison : elles concernent deux barres différentes. À l'inverse, la rotation propre de chaque barre ne doit pas être attribuée à la plateforme de mesure.

### Q17
> [!INDICATION]
> Isoler (5) et commencer en $G_5$. Séparer les projections horizontales de la projection verticale. Pour les moments, exploiter l'absence de rotation de (5).

> [!INDICATION]
> Vérifier le sens du torseur demandé avant le transport : il s'agit de (4) **sur** (5), réduit en $L$.

#### Solution

Le poids et, sous l'approximation sur $a_5,c_5$, la tension du câble passent par $G_5$. Ils n'ont aucune composante horizontale. La résultante dynamique de (5) est elle aussi verticale. Les projections sur $\vec x_0$ et $\vec z_0$ donnent par conséquent

$$\vec R_{45}=-X_e\vec x_0-Z_e\vec z_0,$$

la composante verticale étant nulle par la nature de la glissière. Le moment dynamique en $G_5$ est nul pour la translation, même accélérée. Le moment du guidage en $G_5$ est donc $-L_e\vec x_0-M_e\vec y_0-N_e\vec z_0$.

Pour obtenir le moment en $L$, on ajoute $\overrightarrow{LG_5}\times\vec R_{45}$. Son terme suivant $\vec x_0$ vaut $+\lambda Z_e$ et son terme suivant $\vec z_0$ vaut $-\lambda X_e$. Finalement,

$$[\mathcal T_{4\to5}]_L=
\begin{pmatrix}
-X_e&-L_e+\lambda Z_e\\
0&-M_e\\
-Z_e&-N_e-\lambda X_e
\end{pmatrix}.$$

> [!METHODE]
> Pour vérifier le transport, prendre l'opposé pour passer à l'action de (5) sur (4), puis transporter de $L$ en $O$. On retrouve le moment suivant $\vec y_0$ admis plus loin : $M_e+eZ_e+fX_e$.

### Q18
> [!INDICATION]
> Compter les composantes effectivement transmises avant de compter les capteurs. Quelle autre mesure permettrait d'utiliser le bilan vertical de (5) ?

#### Solution

Aucune des cinq composantes non nulles de Q17 ne dépend de $Y_e$. Le guidage ne transmet pas de force verticale ; ajouter des capteurs pour mieux connaître ses réactions ne ferait pas réapparaître cette force. **La balance seule ne mesure donc pas $Y_e$.**

En revanche, le bilan vertical de (5) est une équation de mouvement. Il s'écrit

$$Y_e-m_5g+m_7(g-\gamma_5)=m_5\gamma_5.$$

En isolant l'action de l'eau,

$$Y_e=(m_5-m_7)g+(m_5+m_7)\gamma_5.$$

Une mesure indépendante de $\gamma_5$, avec les masses connues et le modèle de câble admis, permettrait cette reconstruction. À accélération nulle, on retrouve bien la valeur d'équilibre de la partie précédente.

### Q19
> [!INDICATION]
> Isoler la barre et écrire d'abord la résultante, puis le moment en l'un des centres de rotule. Que doit vérifier la ligne d'action de la force à l'autre extrémité ?

#### Solution

Notons $H$ le centre de la rotule sur (3) ; l'autre extrémité de B1 est en $A$ sur (4). Les deux rotules ne transmettent pas de couples. Comme la masse est négligée, il reste deux forces dont la somme est nulle. Leur moment total en $A$ ne peut être nul que si la force en $H$ est colinéaire à $\overrightarrow{AH}$.

L'action de la barre sur (4), opposée à celle de (4) sur la barre, est donc **un glisseur passant par $A$, d'axe la droite joignant les deux centres $(A,H)$**. D'après la figure 7, cet axe est parallèle à $\vec z_0$. Il n'y a qu'une inconnue scalaire : un effort de traction ou de compression.

### Q20
> [!INDICATION]
> Pour chaque barre, relever dans cet ordre : centre sur (4), centre sur (3), orientation choisie pour le signe de l'effort. À quel point le moment est-il immédiatement nul ?

#### Solution

Plaçons l'origine en $O$ et travaillons dans $b_0$. Pour chaque barre, notons $M_i$ son attache sur (4) et $\vec u_i=(u_{ix},u_{iy},u_{iz})$ le vecteur unitaire choisi sur son axe ; le signe de $F_i$ en dépend. Le moment est nul au point $M_i$, donc, **à son propre point**,

$$[\mathcal T_{Bi\to4}]_{M_i}=
\begin{pmatrix}
F_iu_{ix}&0\\
F_iu_{iy}&0\\
F_iu_{iz}&0
\end{pmatrix}.$$

Sur la figure 7, chaque barre est parallèle à un axe de $b_0$ :
B4, B5 et B6, en $D$, $A$ et $C$, sont verticales ;
B1 et B2, en $A$ et $C$, sont parallèles à $\vec z_0$ ;
B3, en $B$, est parallèle à $\vec x_0$.

On oriente $\vec u_i$ suivant l'axe correspondant, donc $F_i>0$ quand la barre pousse (4) dans le sens de cet axe :

| Barre | Point $M_i$ | $\vec u_i$ | Résultante dans $b_0$ |
|---|---|---|---|
| B1 | $A$ | $\vec z_0$ | $F_1\vec z_0$ |
| B2 | $C$ | $\vec z_0$ | $F_2\vec z_0$ |
| B3 | $B$ | $\vec x_0$ | $F_3\vec x_0$ |
| B4 | $D$ | $\vec y_0$ | $F_4\vec y_0$ |
| B5 | $A$ | $\vec y_0$ | $F_5\vec y_0$ |
| B6 | $C$ | $\vec y_0$ | $F_6\vec y_0$ |

Choisir l'orientation inverse pour une barre change à la fois $\vec u_i$ et le signe de $F_i$ : le torseur de la barre ne change pas.

### Q21
> [!INDICATION]
> Isoler (4), et non (5). Utiliser le torseur de (5) sur (4) donné dans l'énoncé : il est déjà réduit en un point intéressant pour le poids de (4).

> [!INDICATION]
> Calculer d'abord deux sommes à partir des barres : la somme de leurs forces et la somme de leurs moments en $O$. Identifier ensuite les composantes du torseur de l'eau.

#### Solution

Le solide (4) est immobile. En plus des barres, il subit son poids $-m_4g\vec y_0$, appliqué en $O$, et l'action de (5). Pour un calcul directement exploitable avec six mesures, formons

$$\begin{aligned}
\vec S&=\sum_{i=1}^6 F_i\vec u_i,\\
\vec J&=\sum_{i=1}^6 F_i\,\overrightarrow{OM_i}\times\vec u_i .
\end{aligned}$$

Les projections des forces donnent $X_e=-S_x$, $Z_e=-S_z$ et $S_y=m_4g$. Cette dernière égalité est un contrôle de cohérence des mesures. Le poids ne donne pas de moment en $O$. Avec le torseur fourni, les équations de moment sont donc

$$\begin{aligned}
0&=J_x+L_e-\lambda Z_e,\\
0&=J_y+M_e+eZ_e+fX_e,\\
0&=J_z+N_e+\lambda X_e .
\end{aligned}$$

Pour expliciter complètement le calcul en base $b_0$, posons $\overrightarrow{OM_i}=x_i\vec x_0+y_i\vec y_0+z_i\vec z_0$. Après substitution des deux forces déjà déterminées, on obtient, avec des sommes sur $i=1,\ldots,6$,

$$\begin{aligned}
X_e&=-\sum_i F_i u_{ix},\\
Z_e&=-\sum_i F_i u_{iz},\\
L_e&=\sum_i F_i\big[z_i u_{iy}-(y_i+\lambda)u_{iz}\big],\\
M_e&=\sum_i F_i\big[(f-z_i)u_{ix}+(x_i+e)u_{iz}\big],\\
N_e&=\sum_i F_i\big[(y_i+\lambda)u_{ix}-x_i u_{iy}\big].
\end{aligned}$$

Dans les trois dernières lignes, les coefficients des $F_i$ ont la dimension d'une longueur.

Sur la figure 7, $\overrightarrow{OA}=-a\vec x_0$, $\overrightarrow{OC}=a\vec x_0$, $\overrightarrow{OD}=-a\vec z_0$ et $\overrightarrow{OB}=d\vec z_0$. Avec les directions $\vec u_i$ choisies en Q20, on obtient

$$\begin{aligned}
X_e&=-F_3,\\
Z_e&=-(F_1+F_2),\\
L_e&=-\lambda(F_1+F_2)-aF_4,\\
M_e&=(e-a)F_1+(e+a)F_2+(f-d)F_3,\\
N_e&=\lambda F_3+a(F_5-F_6).
\end{aligned}$$

Le contrôle de cohérence $S_y=m_4g$ devient $F_4+F_5+F_6=m_4g$.

> [!PIEGE]
> Le torseur fourni pour la suite est celui de **(5) sur (4)**. Le changer une seconde fois de signe lors de l'isolement de (4) inverserait les efforts reconstruits.

### Q22
> [!INDICATION]
> Dans les coefficients de Q21, séparer les cotes que l'on mesure une fois au montage de celle qui change quand la maquette suit une vague.

#### Solution

Les directions des barres, leurs points d'attache, $e$ et $f$ sont des données fixes. Les $F_i$ sont déjà enregistrés. Reste **la position verticale relative $\lambda(t)$**, qui fixe le bras de levier entre le point de mesure et $G_5$.
Elle est nécessaire à $L_e$ et $N_e$ ; $X_e$, $Z_e$ et $M_e$ s'en passent.

On peut placer une **règle de déplacement linéaire** sur (4) et son curseur sur le mât (5). Un étalonnage à une cote connue fixe l'origine et le sens. Échantillonner cette lecture aux mêmes instants que les six efforts permet de reconstruire les cinq composantes demandées. Pour ces cinq composantes, il n'est pas nécessaire de dériver deux fois le déplacement.

## Partie 4 — Étude de l'exigence 1.2 : « Garantir un déplacement du chariot à vitesse constante »

**4.1 — Modélisation de l'asservissement en vitesse.** Le comparateur travaille avec deux images d'une vitesse. Leur étalonnage doit être cohérent avant même de choisir un correcteur.

### Q23
> [!INDICATION]
> Écrire l'unité de la sortie divisée par celle de l'entrée de chaque bloc. Puis parcourir toute la chaîne de retour pour trouver l'image d'une vitesse donnée.

#### Solution

La roue motrice reçoit une vitesse angulaire et impose une vitesse linéaire. La roue libre reçoit, au contraire, la vitesse du chariot et fournit une vitesse de rotation. Dans la convention de gains positifs du schéma, les angles sont orientés dans le sens du roulement :

$$\begin{aligned}
K_8&=R=0{,}25\ \mathrm{m\,rad^{-1}},\\
K_9&=\frac1r\simeq6{,}67\ \mathrm{rad\,m^{-1}} .
\end{aligned}$$

Cela ne change pas le signe trouvé en Q2 lorsqu'on exprime une rotation suivant l'axe géométrique $+\vec z_0$.

La chaîne de mesure produit $U_{\rm mes}=K_{11}K_{10}K_9V$. La chaîne de consigne produit $U_C=K_1V_c$. On veut l'égalité des deux tensions pour **toute** valeur commune de la consigne et de la sortie. D'où

$$\boxed{K_1=K_{11}K_{10}K_9,\quad [K_1]=\mathrm{V\,s\,m^{-1}}}.$$

**4.2 — Influence de la perturbation sur la réponse.** La force de résistance est une deuxième entrée. Elle est soustraite en amont du moteur et ne traverse pas le correcteur comme le fait la consigne.

### Q24
> [!INDICATION]
> Écrire l'équation de la sortie en laissant provisoirement $V$ du côté droit au comparateur. Rassembler ensuite tous les termes en $V$ du même côté.

> [!INDICATION]
> Pour les valeurs permanentes, utiliser les gains statiques de boucle fermée, en conservant la convention du sujet $V=V_1-V_2$.

#### Solution

Le moteur reçoit la commande corrigée diminuée de la tension équivalente de perturbation, qui traverse le bloc $K_c(1+T_ep)$ de la figure 11. La sortie se calcule donc selon

$$V=K_b H_m(p)\big[C K_a(V_c-V)-K_c(1+T_ep)F_{res}\big].$$

Posons $D(p)=(1+T_e p)(1+T_m p)$. Après multiplication par $D(p)$ et regroupement, on obtient

$$\big[D(p)+C K_aK_bK_m\big]V=C K_aK_bK_m V_c-K_cK_bK_m(1+T_ep)F_{res}.$$

Il y a un seul dénominateur, celui de la boucle fermée, mais deux numérateurs correspondant aux deux chemins d'entrée. L'identification avec la notation de l'énoncé donne

$$\begin{aligned}
H_1(p)&=\frac{K_{BO}}{D(p)+K_{BO}},\\
H_2(p)&=\frac{K_cK_bK_m(1+T_ep)}{D(p)+K_{BO}} .
\end{aligned}$$

Pour un gain positif, le polynôme du second ordre a ses coefficients strictement positifs ; la boucle fermée est stable. Les échelons sont $V_0/p$ et $F_0/p$. En appliquant à chaque réponse le théorème de la valeur finale (le facteur $1+T_ep$ vaut $1$ en $p=0$), il vient

$$\begin{aligned}
v_1&=\frac{K_{BO}V_0}{1+K_{BO}},\\
v_2&=\frac{K_cK_bK_m F_0}{1+K_{BO}} .
\end{aligned}$$

Une force résistante positive **diminue** donc la vitesse établie de $v_2$. Il ne faut pas mettre un autre signe moins dans la définition de $H_2$.

### Q25
> [!INDICATION]
> Former le rapport des deux effets permanents avant de remplacer les constantes par leurs valeurs. Quels blocs sont communs aux deux chemins ?

#### Solution

À partir de Q24, pour $V_0\ne0$ et $C>0$, le rapport recherché se simplifie en

$$\frac{|v_2|}{|v_1|}=\frac{K_c|F_0|}{C K_a|V_0|}.$$

Pour qu'il soit au plus égal à $0{,}1$, il faut

$$C\ge\frac{10K_c|F_0|}{K_a|V_0|}.$$

Ici la perturbation équivaut à $0{,}1\times400=40\ \mathrm V$, à comparer à $C$ fois l'image de consigne $1\,000\times8=8\,000\ \mathrm V$ dans ce schéma ramené. La borne est **$C_{\rm pert}=0{,}05$**. Cette comparaison porte sur les effets **permanents** dans le modèle proportionnel ; elle ne calcule pas une pointe transitoire de perturbation.

**4.3 — Étude d'un premier correcteur.** On néglige maintenant la perturbation comme le prescrit l'énoncé. Notons $E_{\max}$ le maximum admissible de l'erreur en rampe, converti en $\mathrm{m\,s^{-1}}$ si le cahier des charges l'exprime en pourcentage, et $\varphi_{\min}$ la marge de phase exigée.

### Q26
> [!INDICATION]
> Simplifier d'abord la boucle ouverte à l'aide du choix de $T_i$. Pour l'erreur, utiliser la fonction entre consigne et écart, et non celle entre consigne et vitesse.

> [!INDICATION]
> Pour passer de l'échelon à la rampe, il n'y a qu'un facteur $1/p$ supplémentaire dans la consigne. Étudier le comportement de la boucle près de $p=0$.

#### Solution

Le zéro du PI compense le pôle de constante $T_m$. La nouvelle boucle ouverte est

$$B_1(p)=\frac{C K_N}{T_m p(1+T_e p)}.$$

Pour $C>0$, le dénominateur caractéristique $T_m T_e p^2+T_m p+C K_N$ est stable. En retour unitaire, $E(p)=V_c(p)/(1+B_1(p))$. Pour un échelon,

$$E_S=\lim_{p\to0}\frac{V_0}{1+B_1(p)}=0.$$

Pour une rampe, on utilise le fait que $pB_1(p)$ a pour limite $C K_N/T_m$. On obtient

$$E_T=\lim_{p\to0}\frac{\gamma_0}{p[1+B_1(p)]}=\frac{T_m\gamma_0}{C K_N}.$$

Le correcteur annule l'erreur statique mais ne supprime pas le retard de suivi d'une rampe. La condition sur le gain pour Q26 est donc

$$\boxed{C\ge C_\varepsilon=\frac{T_m|\gamma_0|}{K_N E_{\max}}}.$$

Le seuil $E_{\max}$ est celui de l'exigence 1.2.3 (annexe 4). La pente à utiliser est celle prescrite pour ce critère : on ne doit pas assimiler sans justification toute pente de test à l'accélération minimale de Q1.

### Q27
> [!INDICATION]
> Changer un gain positif translate le diagramme de gain en décibels sans déplacer la courbe de phase. À quelle phase correspond la marge minimale ?

> [!INDICATION]
> Trouver la pulsation limite par la phase, puis chercher le gain du correcteur qui place exactement la coupure à cette pulsation.

#### Solution

La boucle $B_1$ comporte un intégrateur puis un pôle de constante $T_e$. Pour $\omega>0$,

$$\begin{aligned}
|B_1(j\omega)|&=\frac{C K_N}{T_m\omega\sqrt{1+T_e^2\omega^2}},\\
\arg B_1(j\omega)&=-90^\circ-\arctan(T_e\omega).
\end{aligned}$$

La marge se mesure à la pulsation de module unité. Comme la phase devient de plus en plus négative, il ne faut pas que cette coupure se déplace trop à droite. Pour une marge demandée entre $0^\circ$ et $90^\circ$, la limite est donnée par

$$90^\circ-\arctan(T_e\omega_\varphi)=\varphi_{\min}.$$

D'où $\omega_\varphi=\cot(\varphi_{\min})/T_e$. À la limite, on impose $|B_1(j\omega_\varphi)|=1$. Comme $\sqrt{1+\cot^2\varphi_{\min}}=1/\sin\varphi_{\min}$, il vient

$$\boxed{C\le C_\varphi=\frac{T_m}{K_N T_e}\frac{\cos\varphi_{\min}}{\sin^2\varphi_{\min}}}.$$

Le préfacteur numérique est **$0{,}50\ \mathrm{V\,s\,m^{-1}}$**. Il faut la valeur de $\varphi_{\min}$ dans l'annexe 4 pour chiffrer la borne elle-même.

> [!METHODE]
> Sur le diagramme fourni pour $C=1$, repérer la phase $-180^\circ+\varphi_{\min}$, remonter à la courbe de gain à la même abscisse, et lire $G_1$ en décibels. La translation limite à appliquer au gain est $-G_1$, ce qui fournit la même borne que le calcul.

### Q28
> [!INDICATION]
> Mettre les deux conditions sur un même axe de gains. Distinguer une borne inférieure imposée par l'erreur et une borne supérieure imposée par la marge.

#### Solution

Dans ce PI, augmenter $C$ réduit l'erreur de traînage, mais augmente la pulsation de coupure sur une courbe de phase décroissante. Les exigences étudiées conduisent donc à

$$C_\varepsilon\le C\le C_\varphi.$$

**Si l'intervalle est vide, le PI ne peut pas satisfaire le cahier des charges.** S'il est non vide, les gains qu'il contient passent ces deux tests ; il reste notamment à vérifier la réponse temporelle. La décision chiffrée sur le PI nécessite les seuils de précision et de phase de l'annexe 4. Le choix ultérieur d'un PID indique la stratégie du concepteur ; il ne remplace pas la comparaison des deux bornes.

**4.4 — Réglage du correcteur PID.** Le choix des temps d'intégration et de dérivation va laisser un zéro dans la boucle ouverte corrigée. Ce zéro change la phase aux pulsations élevées, sans supprimer l'intégrateur à basse fréquence.

### Q29
> [!INDICATION]
> Mettre les trois termes du PID au même dénominateur avant de remplacer les constantes de temps. Examiner le discriminant ou reconnaître une identité remarquable.

#### Solution

La forme parallèle donne d'abord

$$C_2(p)=\frac{C}{T_i p}\big(1+T_i p+T_i T_d p^2\big).$$

Avec $T_i=2T_e$ et $T_d=T_e/2$, le coefficient de $p^2$ vaut $T_e^2$. Le numérateur entre parenthèses est donc le carré de $1+T_e p$ :

$$C_2(p)=\frac{C}{2T_e p}(1+T_e p)^2.$$

Par identification, **$T=T_e$ et $K=C/(2T_e)$**. Le facteur $1/p$ n'a pas disparu : le gain $K$ n'a pas la même unité que $C$.

### Q30
> [!INDICATION]
> Multiplier le PID factorisé par la boucle naturelle avant d'étudier l'erreur. Compter les facteurs qui se simplifient et ceux qui subsistent.

#### Solution

Le système naturel possède un seul pôle de constante $T_e$, alors que le correcteur apporte deux zéros de cette constante. On obtient

$$B_2(p)=\frac{K K_N(1+T_e p)}{p(1+T_m p)}.$$

Le polynôme caractéristique est maintenant $T_m p^2+(1+K K_N T_e)p+K K_N$. Pour $K>0$, il est de degré deux à coefficients positifs, donc stable. À basse fréquence, la constante $\lim_{p\to0}pB_2(p)$ vaut $K K_N$. On reprend alors le calcul de la Q26, cette fois avec cette nouvelle constante :

$$\begin{aligned}
E_S&=0,\\
E_T&=\frac{\gamma_0}{K K_N}.
\end{aligned}$$

La borne de précision est **$K\ge|\gamma_0|/(K_N E_{\max})$**. Avec les unités du sujet, $K K_N$ est en $\mathrm{s^{-1}}$, donc $E_T$ est bien une erreur de **vitesse**. Un chiffrage de la borne nécessite l'exigence 1.2.3.

### Q31
> [!INDICATION]
> Construire le gain par contributions : intégrateur, pôle restant, zéro restant. Vérifier dans quel intervalle se trouve la solution de l'équation de gain nul en décibels.

> [!INDICATION]
> Le sujet autorise une approximation pour le **gain**. Pour la phase à l'abscisse trouvée, utiliser la courbe réelle ou la somme des arguments exacts.

#### Solution

Le produit $K K_N$ vaut numériquement 1 en unités SI. L'intégrateur donne une première droite à $-20\ \mathrm{dB/décade}$. Le pôle à $1/T_m=0{,}2\ \mathrm{rad\,s^{-1}}$ fait perdre encore $20\ \mathrm{dB/décade}$. Le zéro à $1/T_e=2\ \mathrm{rad\,s^{-1}}$ en rend autant. Pour reporter le tracé sur un axe logarithmique :

| Plage de $\omega$ en $\mathrm{rad\,s^{-1}}$ | Gain asymptotique en dB | Phase asymptotique par paliers |
|---|---|---:|
| Jusqu'à $0{,}2$ | $20\log_{10}(1/\omega)$ | $-90^\circ$ |
| De $0{,}2$ à $2$ | $20\log_{10}(0{,}2/\omega^2)$ | $-180^\circ$ |
| Au-delà de $2$ | $20\log_{10}(0{,}1/\omega)$ | $-90^\circ$ |

La droite centrale part d'environ $+14\ \mathrm{dB}$ et arrive à $-26\ \mathrm{dB}$. C'est elle qui coupe l'axe $0\ \mathrm{dB}$ : résoudre $0{,}2/\omega^2=1$ donne $\omega_c\simeq0{,}447\ \mathrm{rad\,s^{-1}}$, bien dans l'intervalle prévu.

L'écart à $-180^\circ$ se lit alors sur la vraie phase. Une reconstruction sans le cahier réponse donne

$$\begin{aligned}
\varphi(\omega_c)&=-90^\circ-\arctan(5\omega_c)+\arctan(0{,}5\omega_c),\\
\varphi(\omega_c)&\simeq-143^\circ .
\end{aligned}$$

On trace à $\omega_c$ le segment entre $-180^\circ$ et cette ordonnée : **$M_\varphi\simeq37^\circ$**. La phase réelle ne descend pas à $-180^\circ$ à pulsation finie ; c'est ici le **seuil de phase** qui doit être comparé à $37^\circ$.
Si l'exigence demande davantage, ce réglage ne convient pas. La comparaison à la marge exigée par l'annexe 4 conclut sur le cahier des charges.
L'énoncé retient d'ailleurs ensuite $K=7{,}5$ comme réglage qui permet de satisfaire 1.2.2, ce qui laisse entendre que $37^\circ$ est insuffisant.

> [!PIEGE]
> Lire la marge sur le palier asymptotique de phase à $-180^\circ$ donnerait zéro. Près des ruptures, cette approximation est trop grossière pour mesurer une marge.

### Q32
> [!INDICATION]
> Pour l'échelon, distinguer la hauteur du premier pic et l'instant où la courbe entre **définitivement** dans une bande autour de la valeur finale.

> [!INDICATION]
> Un palier précédé d'une rampe n'est pas un échelon. Si l'on doit remplacer la lecture par un calcul, écrire la consigne comme somme de rampes retardées.

#### Solution

**Lectures.** Sur la figure 13, $v_{\rm pic}\simeq8{,}6\ \mathrm{m\,s^{-1}}$ : $100(v_{\rm pic}-8)/8\simeq7{,}5\,\%$ de dépassement.
Pour le temps de réponse usuel à $5\,\%$, on trace les horizontales à $7{,}6$ et $8{,}4\ \mathrm{m\,s^{-1}}$ et on retient le dernier franchissement : la courbe reste dans la bande à partir de $t\simeq0{,}6\ \mathrm s$.
Sur la figure 14, la consigne atteint le palier à $t=5\ \mathrm s$ ; le maximum de la réponse, vers $t\simeq5{,}2\ \mathrm s$, vaut environ $8{,}08\ \mathrm{m\,s^{-1}}$, soit un dépassement d'environ $1\,\%$.

**Recoupement par le modèle nominal.** Le gain est désormais $7{,}5$, et non $0{,}05$. En fermant la boucle de Q30, on trouve

$$H_{\rm BF}(p)=\frac{K K_N(1+T_e p)}{T_m p^2+(1+K K_N T_e)p+K K_N}.$$

Le numérateur vaut $150+75p$ et le dénominateur $5p^2+76p+150$. Pour calculer la réponse indicielle normalisée $s(t)$, on peut passer par son complément à 1. La transformée de cette erreur pour un échelon unité est

$$\frac{1-H_{\rm BF}(p)}p=\frac{5p+1}{5p^2+76p+150}.$$

La décomposition sur les deux pôles donne, avec $t$ en secondes,

$$s(t)\simeq1+0{,}2023\,e^{-2{,}331t}-1{,}2023\,e^{-12{,}869t}.$$

Le maximum de cette fonction se trouve vers $0{,}33\ \mathrm s$ et vaut environ $1{,}076$. La dernière intersection avec la limite supérieure $s=1{,}05$ se trouve vers $0{,}59\ \mathrm s$.
La **prévision pour l'échelon** est donc **$8{,}61\ \mathrm{m\,s^{-1}}$ au premier pic, $7{,}6\,\%$ de dépassement et environ $0{,}6\ \mathrm s$ de temps de réponse à $5\,\%$**, en accord avec la lecture de la figure 13. Le zéro du numérateur explique qu'un dépassement soit possible malgré deux pôles réels.

Pour le trapèze, posons $T_a=V_0/\gamma_0$ et $G(t)=\int_0^t s(u)\,\mathrm du$, prolongée par zéro avant $t=0$. $G$ est la réponse à une rampe unité. Jusqu'au début du freinage, on a

$$v(t)=\gamma_0\big[G(t)-G(t-T_a)\big].$$

On cherche donc sur le palier l'instant où $s(t)=s(t-T_a)$.
La rampe de la figure 14 atteint $8\ \mathrm{m\,s^{-1}}$ à $t=5\ \mathrm s$ : c'est celle dimensionnée en Q1, avec $T_a=5\ \mathrm s$ et $\gamma_0=1{,}6\ \mathrm{m\,s^{-2}}$.
Le calcul donne un pic environ $0{,}17\ \mathrm s$ après la fin de la rampe, de vitesse $8{,}077\ \mathrm{m\,s^{-1}}$, soit **environ $0{,}96\,\%$ de dépassement**, ce que confirme la lecture de la figure 14.

**Conclusion de conformité.** Le réglage final satisfait 1.2.2 d'après l'énoncé : la coupure à $0\ \mathrm{dB}$ se fait vers $15\ \mathrm{rad\,s^{-1}}$, avec une marge de phase d'environ $83^\circ$.
En précision, son erreur statique est nulle et son erreur de traînage est $\gamma_0/(150\ \mathrm{s^{-1}})$.
Il reste à comparer les dépassements ($\simeq7{,}5\,\%$ à l'échelon, $\simeq1\,\%$ au trapèze), le temps de réponse ($\simeq0{,}6\ \mathrm s$) et l'erreur aux valeurs admissibles de l'annexe 4 pour conclure sur l'ensemble de l'exigence 1.2.

### Q33
> [!INDICATION]
> Observer ce que fait la pente de la consigne aux raccords du trapèze. Quel terme du PID y est particulièrement sensible ? Quelle limitation physique manque à un simple bloc de gain ?

#### Solution

**Lecture de la figure 15.** La tension présente une pointe d'environ $+3\,000\ \mathrm V$ à $t=0$, retombe vers $450\ \mathrm V$, puis croît presque linéairement jusqu'à environ $830\ \mathrm V$.
À $t=5\ \mathrm s$ elle plonge vers $-2\,200\ \mathrm V$, puis se stabilise à $400\ \mathrm V$.

**Interprétation.** La vitesse de consigne est continue, mais sa dérivée change brusquement au départ, à l'entrée et à la sortie du palier, puis à l'arrêt. La dérivation de l'écart demande alors des **sauts de commande** : la dérivée de l'écart saute de $\gamma_0=1{,}6\ \mathrm{m\,s^{-2}}$, ce qui crée un saut de tension de

$$K_aKT^2\gamma_0=1000\times7{,}5\times0{,}5^2\times1{,}6=3\,000\ \mathrm V.$$

Au départ, ce saut s'ajoute à une commande encore nulle : pointe de $+3\,000\ \mathrm V$. À l'entrée du palier, il vaut $-3\,000\ \mathrm V$ et s'ajoute aux $830\ \mathrm V$ de la rampe, d'où $\simeq-2\,200\ \mathrm V$. Il ne s'agit pas d'une impulsion due à un saut de la *vitesse de consigne*, comme pour un échelon.

Pendant un palier établi, la tension tend au contraire vers une valeur constante : sans perturbation, le modèle donne $U_m=V_0/(K_bK_m)$, soit $400\ \mathrm V$ pour $V_0=8\ \mathrm{m\,s^{-1}}$, valeur lue en fin de courbe.

Le variateur réel ne dispose pas d'une tension arbitraire : des pointes de plusieurs milliers de volts sont irréalisables, alors que le modèle linéaire n'impose aucune borne. Dans la figure 10, insérer **entre la sortie du variateur et l'entrée du moteur** une caractéristique, en domaine temporel,

$$u_m(t)=\min\!\big(U_{\max},\,\max(U_{\min},u_{\rm demandé}(t))\big).$$

Les bornes doivent provenir de l'alimentation et du mode de freinage effectifs, et non des pointes simulées. Une limite de courant peut être ajoutée si elle est connue. Une dérivation filtrée représente mieux la bande passante de commande ; un anti-emballement évite que l'intégrateur continue d'accumuler de l'erreur pendant la saturation. **La première correction du modèle reste la limitation de la tension appliquée.** Il faut ensuite vérifier de nouveau la durée d'établissement et le dépassement.

## Bilan

Trois distinctions permettent de contrôler l'essentiel de la copie :

1. **Masse réelle ou masse équivalente ?** Pour un bilan de poids ou de résultante dynamique, utiliser les masses réelles. Pour une puissance ayant $V_3$ comme variable cinématique unique, ramener aussi les inerties tournantes.
2. **Effort exercé ou effort transmis ?** Le poids apparent et le pilonnement déterminent l'effort vertical de l'eau, mais cet effort n'est pas une réaction de glissière verticale. Un transport de torseur change un moment, il ne crée pas la composante de force manquante.
3. **Précision, marge ou réalisabilité ?** L'intégrateur renseigne sur la précision à basse fréquence, la coupure à $0\ \mathrm{dB}$ sur la marge de phase, et la tension demandée sur les limites de l'actionneur. Aucun de ces trois tests ne dispense des deux autres.
