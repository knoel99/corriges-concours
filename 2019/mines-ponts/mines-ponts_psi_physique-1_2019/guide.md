# Mines-Ponts PSI — Physique 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi une boussole perd-elle sa direction près d'un pôle, alors que le champ magnétique y est *plus* intense ? Pourquoi l'épaisseur de la banquise n'augmente-t-elle pas à vitesse constante alors que l'air reste à la même température ? Ces deux questions résument les principales difficultés physiques de l'épreuve : choisir la bonne composante d'un vecteur et identifier ce qui limite un transfert de chaleur.

Les **23 questions** se répartissent en quatre études :

- **I.A, Q1 à Q5** : équilibre et petites oscillations d'un dipôle, champ terrestre en coordonnées sphériques, passage de la colatitude à la latitude.
- **I.B, Q6 à Q10** : force de Lorentz, courant équivalent à une charge en rotation, force moyenne dans un champ non uniforme. Il faut distinguer la rotation du proton et la progression du centre de son orbite.
- **II.A, Q11 à Q15** : lois de Coulomb, bilan des forces, réponse du premier ordre et accélération en virage.
- **II.B, Q16 à Q23** : diffusion, résistances thermiques, bilan d'enthalpie à une interface qui se solidifie, puis résolution d'une équation différentielle.

**Organisation possible des trois heures** : 70 minutes pour la partie I, 35 minutes pour le traîneau, 60 minutes pour la thermique et 15 minutes de vérification. Les parties I et II sont indépendantes, tout comme I.A et I.B. En cas de blocage sur la force magnétique moyenne, on peut reprendre sans perte à Q11. Les calculs de seuil et de temps de réponse (Q13–Q14) et les résistances thermiques (Q18–Q19) sont de bons points d'entrée. Sans calculatrice, conserver les expressions littérales jusqu'à la dernière ligne évite de propager les arrondis.

## Partie I — Pôles géographiques et magnétiques

### I.A — Boussole, champ géomagnétique et dipôle central

Deux descriptions du même instrument vont servir : son énergie donne la position d'équilibre ; le moment du couple autour du pivot donne la période. Le modèle dipolaire permet ensuite d'interpréter ce que l'instrument mesure selon la latitude.

### Q1
> [!INDICATION]
> L'aiguille ne peut pas s'orienter librement dans l'espace. De quelles composantes du champ son énergie dépend-elle lorsqu'elle tourne autour du pivot ?

> [!INDICATION]
> Comparer les deux orientations pour lesquelles la dérivée de l'énergie par rapport à l'angle s'annule.

#### Solution

Décomposons le champ en une projection horizontale $\vec B_h$ et une composante verticale $B_r\vec e_r$. Le moment $\vec m$ restant horizontal, sa projection sur $\vec e_r$ est toujours nulle. Si $\psi$ est l'angle de $\vec B_h$ vers l'aiguille, le produit scalaire du formulaire donne

$$E_p(\psi)=-mB_h\cos\psi.$$

Il y a deux équilibres par tour pour $B_h>0$. Pour $\psi=0$, une petite rotation augmente l'énergie : **le moment pointe dans le sens de $\vec B_h$ et l'équilibre est stable**. C'est le nord magnétique local. Pour $\psi=\pi$, une petite rotation diminue l'énergie : cet équilibre, aiguille à l'envers, est instable. En présence de faibles frottements, l'aiguille finit par se placer dans la première orientation.

> [!PIEGE]
> Le couple magnétique total n'a pas besoin d'être nul à l'équilibre. Seule compte sa projection sur l'axe de rotation autorisé ; le pivot peut s'opposer au basculement de l'aiguille.

### Q2
> [!INDICATION]
> Passer de l'énergie au couple de rappel, puis comparer l'équation aux petits angles à celle d'un oscillateur harmonique.

#### Solution

Le couple autour de la verticale s'obtient soit en projetant $\vec m\times\vec B$ sur le pivot, soit en dérivant l'énergie de Q1 :

$$\Gamma_r=-\frac{\mathrm dE_p}{\mathrm d\psi}=-mB_h\sin\psi.$$

Le signe se contrôle physiquement : pour un petit écart positif, le couple tend à diminuer $\psi$. En négligeant les frottements dans le calcul de la période et en remplaçant $\sin\psi$ par $\psi$, le théorème du moment cinétique donne

$$\ddot\psi+\frac{mB_h}{I}\psi=0.$$

La pulsation propre est donc $\sqrt{mB_h/I}$. La mesure de la pseudo-période fournit, à faible amortissement,

$$\boxed{B_h\simeq\frac{4\pi^2 I}{m\tau_{\rm osc}^2}}$$

C'est une mesure d'intensité **horizontale**, non de la norme du champ total. La mention « pseudo-période » importe : avec un amortissement non négligeable et inconnu, les trois données ne suffiraient pas, en général, à retrouver exactement la pulsation propre.

### Q3
> [!INDICATION]
> Dans la formule du dipôle, remplacer le vecteur position par $R_T\vec e_r$. Il reste à exprimer l'axe fixe du dipôle dans la base sphérique locale.

#### Solution

L'angle entre l'axe $Oz$ et le rayon est la colatitude $\theta$. Le vecteur $\vec e_\theta$ pointant vers les $\theta$ croissants, on a

$$\vec e_z=\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta.$$

Le champ du formulaire peut s'écrire, à la surface,

$$\vec B=\frac{\mu_0}{4\pi R_T^3}\big[3(\vec M\cdot\vec e_r)\vec e_r-\vec M\big].$$

Or $\vec M\cdot\vec e_r=M_0\cos\theta$. La projection radiale de la quantité entre crochets est donc $(3-1)M_0\cos\theta$ ; sa projection sur $\vec e_\theta$ est $+M_0\sin\theta$. Finalement,

$$\boxed{\vec B(R_T,\theta)=\frac{\mu_0M_0}{4\pi R_T^3}\left(2\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta\right)}$$

L'absence de composante selon $\vec e_\varphi$ signifie qu'en chaque point le champ reste dans le plan méridien.

### Q4
> [!INDICATION]
> Se placer à l'équateur avant de chercher le signe du moment. Vers quel pôle irait-on en suivant les $\theta$ croissants ?

> [!INDICATION]
> Pour les pôles, examiner séparément la valeur du coefficient de $\vec e_r$ et le sens de ce vecteur local.

#### Solution

À l'équateur, $\theta=\pi/2$. Seule subsiste la composante selon $\vec e_\theta$, vecteur tangent au méridien vers le sud. L'énoncé impose un champ de norme $B_E$ vers le nord : cette composante est donc $-B_E$. Ainsi,

$$\frac{\mu_0M_0}{4\pi R_T^3}=-B_E.$$

Il faut convertir le rayon en mètres avant de le porter au cube. Les facteurs $4\pi$ se simplifient avec celui de $\mu_0$ :

$$\boxed{M_0=-\frac{4\pi R_T^3B_E}{\mu_0}\simeq -7{,}9\times10^{22}\ \mathrm{A\,m^2}}$$

Le dipôle terrestre modélisé pointe du nord géographique vers le sud géographique. En reportant son signe dans le champ :

| Lieu | Champ en base locale | Sens physique |
|---|---|---|
| Pôle nord, $\theta=0$ | $-2B_E\vec e_r$ | vertical, vers le sol |
| Pôle sud, $\theta=\pi$ | $+2B_E\vec e_r$ | vertical, vers le ciel |

La norme polaire est **$2B_E=6{,}0\times10^{-5}\ \mathrm T$**. Les sens « vers le sol » et « vers le ciel » sont opposés dans les repères locaux, mais correspondent ici au même vecteur $-2B_E\vec e_z$ dans le repère géocentrique.

### Q5
> [!INDICATION]
> Construire le triangle formé par le champ, sa projection horizontale et sa composante verticale algébrique. Relire la définition de l'angle dans l'énoncé avant de choisir le signe.

> [!INDICATION]
> Pour le tracé, examiner l'équateur, les limites aux pôles et l'effet du changement $\lambda\mapsto-\lambda$.

#### Solution

Dans les deux hémisphères, la projection horizontale pointe selon $-\vec e_\theta$. Avec $\cos\theta=\sin\lambda$, la composante verticale, positive vers le haut, est

$$B_r=-2B_E\sin\lambda.$$

Avec $\sin\theta=\cos\lambda$, la norme horizontale est

$$B_h=B_E\cos\lambda.$$

L'angle orienté défini par le sujet a donc pour tangente $B_r/B_h$. Sa valeur est entre $-\pi/2$ et $\pi/2$ puisque la projection sur le nord local est positive :

$$\boxed{D(\lambda)=-\arctan(2\tan\lambda)}$$

**Au nord, $D<0$** : le champ plonge dans la Terre. Les points suivants permettent de tracer la courbe ; aux extrémités, on porte les limites, car le nord horizontal n'y est pas défini.

| $\lambda$ | $-\pi/2$ (limite) | $-\pi/4$ | $0$ | $\pi/4$ | $\pi/2$ (limite) |
|---|---:|---:|---:|---:|---:|
| $D$ | $+\pi/2$ | $\arctan 2$ | $0$ | $-\arctan 2$ | $-\pi/2$ |

On relie ces points par une courbe décroissante, symétrique par rapport à l'origine. Sa pente, en radians par radian, vaut

$$\frac{\mathrm dD}{\mathrm d\lambda}=-\frac{2}{1+3\sin^2\lambda}.$$

La courbe est donc plus raide près de l'équateur que près des pôles. Pour la boussole, c'est l'inverse de ce que suggérerait la seule norme du champ : aux pôles le champ est intense, mais il n'a plus de composante capable de ramener l'aiguille vers un azimut. À proximité, un faible champ parasite peut modifier fortement l'indication. Enfin, à $\lambda$ et $-\lambda$, la composante accessible à la boussole est la même : **on ne peut pas identifier l'hémisphère avec cette seule aiguille horizontale**. Une mesure du signe de la composante verticale le permettrait.

> [!PIEGE]
> Le sujet nomme « déclinaison » un angle avec l'horizontale. La déclinaison géomagnétique usuelle est un angle *dans* le plan horizontal, entre nord géographique et nord magnétique. C'est la définition et la convention de signe du sujet qu'il faut appliquer.

### I.B — Aurores polaires

Dans le champ uniforme, on suit d'abord le proton ou, plus généralement, une charge sur une orbite. Dans le champ non uniforme, on moyenne cette rotation rapide : la force de Q8 concerne la progression de l'orbite, non l'accélération centripète instantanée.

### Q6
> [!INDICATION]
> Calculer la puissance de la force de Lorentz. Pour le sens de rotation, écrire ensuite l'équation radiale en conservant le signe de $\dot\theta$.

#### Solution

Le produit scalaire de $q\vec v\times\vec B_0$ avec $\vec v$ est nul. Le théorème de l'énergie cinétique impose donc une vitesse de norme constante. Sur le cercle de rayon $r$, cela donne un mouvement circulaire uniforme.

On choisit l'orientation polaire associée à $+\vec e_z$. La vitesse est $r\dot\theta\,\vec e_\theta$ et le champ est $-B_0\vec e_z$. Comme $\vec e_\theta\times\vec e_z=\vec e_r$, la force a pour composante radiale $-qB_0r\dot\theta$. D'où

$$mr\dot\theta^2=qB_0r\dot\theta.$$

Pour une charge en rotation, on peut simplifier par $r\dot\theta$. La vitesse angulaire **algébrique** est

$$\boxed{\dot\theta=qB_0/m}$$

Le mouvement est direct pour une charge positive, rétrograde pour une charge négative, lorsqu'on regarde le plan depuis $z>0$. Si l'on utilise $\omega_c$ comme pulsation intervenant dans la période, il faut prendre la norme : $\omega_c=|q|B_0/m$ et la période est $2\pi/\omega_c$.

### Q7
> [!INDICATION]
> Orienter la surface de la boucle, puis compter le nombre **algébrique** de tours par seconde. Quel courant correspond au passage périodique de la charge ?

> [!INDICATION]
> Utiliser la relation de Q6 pour faire apparaître le carré de la vitesse dans le produit scalaire demandé.

#### Solution

Choisissons la normale $+\vec e_z$ : le sens positif du courant est alors le sens direct. La charge $q$ effectue $\dot\theta/(2\pi)$ tours algébriques par seconde ; le courant moyen est donc $i=q\dot\theta/(2\pi)$. Le moment d'une boucle est le courant multiplié par l'aire orientée :

$$\vec M=\frac{qr^2\dot\theta}{2}\,\vec e_z.$$

Le produit $q\dot\theta$ est positif : quand on change le signe de la charge, son sens de parcours s'inverse aussi. **Le moment pointe selon $+\vec e_z$, donc à l'opposé du champ.** On obtient

$$\begin{aligned}
-\vec M\cdot\vec B_0
&=\frac12 qr^2\dot\theta B_0\\
&=\frac12 mr^2\dot\theta^2\\
&=E_c.
\end{aligned}$$

La deuxième ligne utilise $qB_0=m\dot\theta$. On retiendra pour la suite $\boxed{M_z=E_c/B_0}$. Si le centre de l'orbite avance aussi le long du champ, l'énergie qui fixe le moment est celle de la rotation transverse, non la somme des énergies transverse et longitudinale.

### Q8
> [!INDICATION]
> Dessiner l'axe $z$ au pôle nord et y placer le sol. Le gradient demandé est la dérivée du **module** du champ par rapport à $z$.

#### Solution

L'axe positif sort de la Terre au pôle nord. Trois vérifications donnent les trois vecteurs :

1. Le champ terrestre entre dans le sol à ce pôle : $\vec B_0$ est selon $-\vec e_z$.
2. Le courant équivalent du proton a un moment opposé au champ : $\vec M$ est selon $+\vec e_z$.
3. En s'éloignant de la Terre, donc en augmentant $z$, le module du champ diminue. Ainsi $G_m<0$. Dans la formule admise $F_z=-M_zG_m$, les signes donnent $F_z>0$ : **la force moyenne est dirigée vers l'extérieur**.

Le proton arrive avec $v_z<0$. Son accélération axiale est de sens opposé à sa vitesse axiale : **la progression vers le pôle ralentit**.

> [!PIEGE]
> « Freiné » ne signifie pas que la force de Lorentz détruit de l'énergie. En champ magnétostatique seul, la norme de la vitesse totale se conserve. La diminution de l'énergie du mouvement parallèle s'accompagne d'une augmentation de celle du mouvement transverse.

### Q9
> [!INDICATION]
> Appliquer l'équation de Maxwell au champ proposé dans un volume. Une expression donnée seulement sur l'axe permet-elle le même calcul de divergence ?

#### Solution

La conservation du flux magnétique s'écrit localement $\operatorname{div}\vec B=0$. Si les composantes transverses sont identiquement nulles dans un voisinage et si $B_z=-B_0(z)$, on obtient

$$\operatorname{div}\vec B=\frac{\partial B_z}{\partial z}=-G_m(z).$$

**Dans cette interprétation tridimensionnelle, la réponse est non** : on ne peut pas garder un gradient longitudinal non nul et supprimer partout les composantes transverses.

Il n'y a pas de contradiction pour le vrai champ dipolaire. Le champ peut être exactement vertical *sur l'axe*, mais incliné de part et d'autre. À travers deux sections d'un tube mince, le flux a la même valeur absolue ; là où le champ est plus fort, la section est plus petite. Les lignes voisines de l'axe ne sont donc pas parallèles. Ce sont les variations transverses du champ qui manquent au calcul unidimensionnel.

### Q10
> [!INDICATION]
> Partir du champ **polaire**, et non du champ équatorial. Utiliser la dépendance du champ dipolaire avec la distance au centre.

> [!INDICATION]
> Dans l'accélération moyenne, remplacer le moment cyclotron par l'expression de Q7 avant l'application numérique. Quel rapport de deux grandeurs magnétiques intervient-il ?

#### Solution

Prenons l'origine de $z$ au centre de la Terre : la surface polaire correspond alors à $z=R_T$. Puisque le champ dipolaire varie en raison inverse du cube de la distance et vaut $2B_E$ à la surface du pôle,

$$B_0(z)=2B_E\left(\frac{R_T}{z}\right)^3.$$

Sa dérivée est $G_m(z)=-3B_0(z)/z$. À la surface, on trouve

$$\boxed{G_m(R_T)=-\frac{6B_E}{R_T}\simeq-2{,}8\times10^{-11}\ \mathrm{T\,m^{-1}}}$$

On cherche l'accélération associée à la force **moyennée**, donc $F_z/m_p$. Grâce à Q7, elle s'écrit

$$a_z=-\frac{E_c}{m_p}\frac{G_m}{B_0}.$$

Le rapport $G_m/B_0$ est simplement $-3/R_T$ au point étudié. Pour la conversion de l'énergie, $0{,}50\ \mathrm{keV}$ représente $5{,}0\times10^2$ électronvolts, soit $8{,}0\times10^{-17}\ \mathrm J$. Ainsi,

$$\boxed{a_z=\frac{3E_c}{m_pR_T}\simeq+2{,}2\times10^4\ \mathrm{m\,s^{-2}}}$$

La pesanteur est de sens opposé et environ deux mille fois plus faible. On peut donc l'omettre pour étudier le freinage axial de ce proton. Si sa vitesse longitudinale s'annule avant qu'il atteigne l'atmosphère, il repart vers les champs plus faibles : c'est un effet de miroir magnétique. Le calcul local ne dit pas que tous les protons sont réfléchis.

> [!METHODE]
> Pour une grandeur variant comme $z^{-n}$, le rapport de sa dérivée à sa valeur est $-n/z$. Ici, ce calcul évite d'arrondir séparément le moment magnétique et la force.

## Partie II — La glace de la banquise

### II.A — Un traîneau sur la glace

Tracer d'abord les forces, puis choisir les axes d'après le mouvement : parallèle et perpendiculaire à la pente en montée, tangent et normal à la trajectoire en virage. On note $g=g_0$.

### Q11
> [!INDICATION]
> Isoler la corde plutôt que le traîneau. Un bilan des forces fixe les intensités relatives ; quel bilan impose aussi la ligne d'action ?

#### Solution

Un brin tendu sans contact intermédiaire subit les forces $\vec F_A$ et $\vec F_B$ exercées à ses extrémités. Son poids et son inertie sont négligeables. La loi de la résultante dynamique impose

$$\vec F_A+\vec F_B=\vec 0.$$

Deux forces peuvent être opposées sans avoir la même ligne d'action : elles formeraient alors un couple. Or le moment dynamique du brin est également négligeable. En prenant les moments en $A$, on élimine $\vec F_A$ et il reste

$$\overrightarrow{AB}\times\vec F_B=\vec 0.$$

La direction commune est donc celle de $AB$. **Les actions du brin sur les deux objets qu'il relie sont des tractions de même intensité, orientées le long du brin, en sens opposés.** La masse négligeable intervient dans cette preuve ; l'inextensibilité, elle, est une contrainte de longueur.

### Q12
> [!INDICATION]
> Calculer la réaction normale avant d'utiliser la loi de Coulomb. Regrouper ensuite toutes les forces qui s'opposent à la montée.

#### Solution

La traction est supposée parallèle à la piste. Perpendiculairement à la pente, le traîneau n'accélère pas ; seul le poids a une composante qui compense la réaction normale. D'où $N=Mg\cos\alpha$.

Pendant la montée, le frottement d'intensité $\mu_dN$ est dirigé vers le bas de la pente, comme la composante tangentielle du poids. La projection vers le haut donne

$$M\dot v=F-Mg(\sin\alpha+\mu_d\cos\alpha).$$

Pour comparer au mouvement horizontal, on met la force résistante sous la forme $\mu'_d Mg$, avec le **même facteur $Mg$** qu'à l'horizontale. Ainsi,

$$\boxed{\mu'_d=\mu_d\cos\alpha+\sin\alpha}$$

On vérifie que $\mu'_d=\mu_d$ pour $\alpha=0$. Sur une faible pente, $\cos\alpha$ ne change pas au premier ordre mais $\sin\alpha$ vaut environ $\alpha$ : le coefficient équivalent est augmenté d'environ $\alpha$ en radians. Ce n'est pas le coefficient de frottement du matériau qui change ; c'est la composante du poids qui s'y ajoute dans l'équation du mouvement.

### Q13
> [!INDICATION]
> À vitesse nulle, chercher la plus grande traction que le contact peut encore équilibrer. Quelle loi de Coulomb s'applique avant le glissement ?

#### Solution

Sur le plat, $N=Mg$. Tant que le traîneau reste immobile, la force de frottement s'ajuste à la traction $F(0)=F_0$, dans la limite de l'adhérence. Un équilibre est donc possible si $F_0\leq\mu_sMg$. La valeur critique est

$$\boxed{F_{0,\rm seuil}=\mu_sMg\simeq3{,}9\times10^2\ \mathrm N}$$

À l'égalité, le contact est à la limite du glissement ; une traction strictement supérieure impose le départ. Le coefficient dynamique ne servira qu'une fois le traîneau en mouvement.

### Q14
> [!INDICATION]
> Écrire deux fois le bilan horizontal en glissement : une fois pendant le transitoire, une fois à la vitesse limite. Soustraire les deux équations.

> [!INDICATION]
> À $t_1$, les 5 % portent sur la fraction de l'écart à la vitesse limite qui reste à combler.

#### Solution

En ligne droite, la tension est $F_0-\beta v$, opposée au frottement de norme constante $\mu_dMg$. La dynamique et sa limite stationnaire donnent respectivement

$$M\dot v=F_0-\beta v-\mu_dMg,$$

$$0=F_0-\beta v_0-\mu_dMg.$$

En éliminant les termes constants, on obtient $M\dot v=-\beta(v-v_0)$. C'est un retour exponentiel à l'équilibre, de constante de temps $M/\beta$. Pour un départ sans vitesse,

$$\frac{v_0-v(t)}{v_0}=\exp\left(-\frac{\beta t}{M}\right).$$

Au temps $t_1$, le membre de gauche vaut $0{,}05$, non $0{,}95$. En prenant le logarithme, puis en utilisant l'équation stationnaire, on trouve

$$\boxed{\beta=\frac{M\ln20}{t_1}\simeq3{,}0\times10^2\ \mathrm{kg\,s^{-1}}}$$

$$\boxed{F_0=\beta v_0+\mu_d Mg\simeq1{,}1\times10^3\ \mathrm N}$$

Le seuil de démarrage est bien franchi. En revanche, à la vitesse limite, les chiens ne fournissent plus $F_0$ : leur effort sert exactement à compenser le frottement dynamique.

> [!METHODE]
> Pour un premier ordre, raisonner sur l'écart à la valeur finale supprime le terme constant de l'équation. Le temps de réponse à 5 % vaut $\ln(20)$ fois la constante de temps, soit environ trois constantes de temps.

### Q15
> [!INDICATION]
> Une norme de vitesse constante n'implique pas une accélération nulle. Projeter la dynamique sur la tangente au cercle puis vers son centre.

#### Solution

Dans le plan horizontal, prenons $\vec t$ tangent au mouvement et $\vec n$ dirigé vers le centre $O$. Le poids et la réaction normale se compensent verticalement. Le frottement cinétique est antiparallèle à la vitesse : il est selon $-\vec t$ et n'assure **aucune** part de l'accélération vers $O$ dans ce modèle.

La composante tangentielle de la tension doit donc équilibrer le frottement, tandis que sa composante normale doit assurer toute la courbure :

$$T\cos\theta=\mu_dMg,$$

$$T\sin\theta=\frac{Mv_0^2}{R}.$$

La force exercée par la corde sur le traîneau s'écrit

$$\boxed{\vec T=\mu_dMg\,\vec t+\frac{Mv_0^2}{R}\vec n}$$

En prenant la norme puis le rapport des composantes, on obtient

$$\boxed{T=M\sqrt{(\mu_d g)^2+\left(\frac{v_0^2}{R}\right)^2}}$$

$$\boxed{\theta=\arctan\left(\frac{v_0^2}{\mu_dgR}\right)}$$

La vérification $R\to\infty$ redonne une traction tangentielle et l'effort de ligne droite. Pour tout rayon fini, la traction requise est plus grande. La question fixe la vitesse du **traîneau** et demande l'effort nécessaire ; si l'on prescrit en plus aux chiens la vitesse $v_0$ et les paramètres inchangés de la loi de Q14, l'effort disponible ne permet pas ce mouvement.

### II.B — Croissance hivernale de l'épaisseur de glace

Il faut séparer trois lieux : l'intérieur des couches, où la chaleur se propage par conduction ; la surface supérieure, qui échange avec l'air ; la base de la glace, où la solidification libère de l'énergie. La puissance thermique est continue à travers la surface supérieure, mais pas à travers la base en cours de solidification.

### Q16
> [!INDICATION]
> Faire le bilan sur une tranche *intérieure* à la glace. Fixer un sens positif pour le flux et écrire la puissance reçue par chacune des deux faces.

#### Solution

Choisissons le haut comme sens positif et notons $j_g(z,t)$ le flux thermique par unité d'aire dans ce sens. Pendant $\mathrm dt$, la face du bas reçoit $S j_g(z,t)\,\mathrm dt$ ; la face du haut laisse sortir $S j_g(z+\delta z,t)\,\mathrm dt$. L'énergie stockée dans la tranche augmente donc selon

$$\rho_g c_gS\delta z\,\partial_tT_g=S\big[j_g(z,t)-j_g(z+\delta z,t)\big]$$

au premier ordre en $\delta z$. Après division par $S\delta z$ et passage à la limite, il vient $\rho_g c_g\partial_tT_g=-\partial_z j_g$. En substituant la loi de Fourier $j_g=-\lambda_g\partial_zT_g$, on obtient

$$\boxed{\partial_t T_g=a_g\,\partial_z^2 T_g}$$

où $a_g=\lambda_g/(\rho_g c_g)$ est la diffusivité thermique. La chaleur latente n'apparaît pas dans cette équation : la tranche considérée est déjà solide, le changement de phase se produisant à sa base **seulement si la tranche atteint l'interface eau-glace**. Pour une tranche strictement intérieure, il n'y en a pas.

### Q17
> [!INDICATION]
> Estimer chaque dérivée de l'équation de diffusion à partir d'un écart de température caractéristique, d'une longueur et d'une durée. Comparer ensuite deux temps distincts.

#### Solution

Pour une variation caractéristique de température $\delta T$ sur une hauteur $\Delta z$, les ordres de grandeur de $\partial_tT_g$ et de $\partial_z^2T_g$ pendant un transitoire diffusif sont respectivement $\delta T/\Delta t$ et $\delta T/(\Delta z)^2$. La température s'élimine entre les deux membres de l'équation de Q16 :

$$\boxed{t_{\rm diff}(\Delta z)\sim\frac{(\Delta z)^2}{a_g}}$$

Une couche deux fois plus épaisse met donc environ quatre fois plus de temps à réajuster son profil. Pour que le transitoire initial ait disparu à l'échelle de la couche entière, il faut attendre un temps grand devant $t_{\rm diff}(z_g)$. Il faut aussi que les conditions imposées ne changent pas notablement *pendant* un temps de diffusion.

Si la seule cause d'évolution est l'épaississement, son temps caractéristique est $t_{\rm croiss}=z_g/|\dot z_g|$. La condition $t_{\rm diff}(z_g)\ll t_{\rm croiss}$ s'écrit

$$\boxed{z_g|\dot z_g|\ll a_g}$$

**Quasi-statique ne signifie pas immobile** : on calcule le profil de température comme un profil stationnaire pour l'épaisseur instantanée ; ce profil évolue lentement à mesure que la glace s'épaissit. Aucune durée chiffrée ne peut être donnée sans fixer l'épaisseur et la diffusivité.

### Q18
> [!INDICATION]
> À un instant donné, intégrer la loi de Fourier dans une couche homogène sans source. Attention à la différence entre une puissance et un flux par unité d'aire.

#### Solution

En régime quasi-stationnaire, $\partial_z j$ est négligeable dans chaque couche : la puissance $P=Sj$ est la même à travers les deux faces de cette couche. Pour une conductivité constante, le gradient est constant et le profil affine. L'intégration de Fourier sur une épaisseur $L$ donne

$$P=\lambda S\frac{T_{\rm bas}-T_{\rm haut}}{L}.$$

La résistance thermique se définit par le rapport de la chute de température à la **puissance totale** qui traverse la couche. Pour la glace et pour la couche d'eau refroidie, respectivement,

$$\boxed{R_g=\frac{z_g}{\lambda_g S}}$$

$$\boxed{R_e=\frac{e}{\lambda_e S}}$$

À conductivité donnée, augmenter l'épaisseur augmente la résistance, augmenter l'aire la diminue. Le facteur $S$ est nécessaire pour obtenir des $\mathrm{K\,W^{-1}}$, même si on choisit ensuite une aire unité.

### Q19
> [!INDICATION]
> Appliquer la même définition de la résistance, en remplaçant la conduction à travers une épaisseur par la loi d'échange de surface.

#### Solution

La surface de glace est plus chaude que l'air. La puissance orientée de la glace vers l'air est donc $P_i=hS(T_s-T_2)$. On en tire

$$\boxed{R_i=\frac{1}{hS}}$$

Il existe ainsi une chute de température entre la surface solide et l'air extérieur dès qu'une puissance est évacuée. Imposer d'emblée $T_s=T_2$ reviendrait à négliger cette résistance, ce qui supprimerait l'un des deux régimes de croissance cherchés à la fin du problème.

### Q20
> [!INDICATION]
> Identifier le point du circuit où l'énergie est libérée. Calculer la masse qui change d'état pendant $\mathrm dt$, puis faire un bilan de puissance à cet endroit.

> [!INDICATION]
> Deux résistances ne sont parcourues par la même puissance que si aucun apport d'énergie ne se trouve entre elles.

#### Solution

Appelons $J$ le nœud situé à l'interface eau-glace. Sa température est $T_0$. Le trajet de la chaleur, figuré dans le sens des températures décroissantes, s'écrit ainsi :

```text
T1 ── Re ── J ── Rg ── Ts ── Ri ── T2
            ↑
            Φ
```

À gauche, l'eau « chaude » en profondeur apporte à $J$ une puissance $P_e=(T_1-T_0)/R_e$. À droite, la puissance qui traverse la glace est ensuite évacuée à travers sa surface. En additionnant les deux chutes de température, on trouve

$$P_{\rm haut}=\frac{T_0-T_2}{R_g+R_i}.$$

Le volume de glace supplémentaire formé pendant $\mathrm dt$ est $S v_g\,\mathrm dt$. Il faut le multiplier par la masse volumique de la **glace**, puisqu'on mesure l'augmentation du volume solide. La solidification de cette masse libère son enthalpie de fusion, d'où une puissance injectée en $J$ :

$$\boxed{\Phi=\rho_g l_f S v_g}$$

Le bilan de puissance au nœud est donc

$$\boxed{P_e+\Phi=P_{\rm haut}}$$

C'est exactement une loi des nœuds avec un générateur de courant. Le « courant » est en watts ; par unité d'aire, l'injection vaut $\rho_g l_f v_g$ en $\mathrm{W\,m^{-2}}$. Le dispositif $D$ représente la contrainte de température en $J$ sans ajouter un terme de puissance au bilan.

### Q21
> [!INDICATION]
> Chercher un montage dans lequel l'égalité des potentiels résulte d'une contre-réaction. Distinguer le courant absorbé aux entrées du courant fourni par la sortie.

#### Solution

Les deux bornes d'entrée d'un amplificateur linéaire intégré idéal ne prélèvent aucun courant. **En régime linéaire**, la tension différentielle $V_+-V_-$ est nulle. Pour obtenir ce fonctionnement, on utilise une contre-réaction négative et on reste hors saturation. Exemple : on place la tension de référence sur l'entrée non inverseuse et on relie la sortie à l'entrée inverseuse. Le nœud de sortie suit la référence ; s'il faut y injecter un courant, ce courant vient de la sortie de l'amplificateur.

En thermodynamique, il n'y a pas besoin d'une régulation électronique : à pression donnée, la coexistence à l'équilibre de l'eau pure liquide et de la glace impose la température de fusion. **Le nœud $J$ reste à $T_0=0\,^\circ\mathrm C$ tant que les deux phases y coexistent à l'équilibre local.** Le bilan de puissance détermine la masse qui change d'état par unité de temps, non une dérive de la température du nœud.

> [!PIEGE]
> Un fil impose une tension nulle mais peut transporter un courant non nul. Un voltmètre idéal ne prélève aucun courant mais n'impose pas une tension nulle. C'est l'entrée différentielle de l'amplificateur idéal en régime linéaire qui réunit les deux propriétés.

### Q22
> [!INDICATION]
> Partir de la loi des nœuds de Q20 et diviser par $S$. La chaleur libérée par le gel est-elle égale à toute la chaleur évacuée dans l'air ?

> [!INDICATION]
> Comparer les deux puissances avant d'éliminer un terme. Pour intégrer l'équation restante, reconnaître une dérivée de polynôme en $z_g$.

#### Solution

La puissance évacuée vers le haut comprend l'apport venu de l'eau profonde **et** la chaleur libérée par le gel. Seule leur différence fixe donc la vitesse de solidification. En remplaçant les résistances dans $P_{\rm haut}-P_e=\Phi$ et en divisant par l'aire, on obtient

$$\boxed{\rho_g l_f\dot z_g=\frac{T_0-T_2}{z_g/\lambda_g+1/h}-\frac{T_1-T_0}{e/\lambda_e}}$$

Pour justifier l'approximation, on peut former le rapport des puissances :

$$\frac{P_e}{P_{\rm haut}}=\frac{T_1-T_0}{T_0-T_2}\,\frac{z_g/\lambda_g+1/h}{e/\lambda_e}.$$

Le premier facteur vaut $4/40$ ; le second est petit par hypothèse. On néglige donc l'apport de l'eau, **pas** la résistance de surface. En posant $\Delta T=T_0-T_2>0$, l'équation réduite se réécrit

$$\left(z_g+\frac{\lambda_g}{h}\right)\frac{\mathrm dz_g}{\mathrm dt}=\frac{\lambda_g\Delta T}{\rho_g l_f}.$$

Le membre de gauche est la dérivée de $z_g^2/2+(\lambda_g/h)z_g$. L'épaisseur est nulle au début de la formation, donc la constante d'intégration est nulle :

$$z_g^2+\frac{2\lambda_g}{h}z_g=\frac{2\lambda_g\Delta T}{\rho_g l_f}\,t.$$

Pour identifier les paramètres sans perdre un facteur deux, on écrit la forme demandée avec un coefficient unité devant $z_g^2$. Le coefficient de $z_g$ est alors $\ell_g$ et celui de $t$ est $\ell_g^2/\tau_g$. Il vient

$$\boxed{\ell_g=\frac{2\lambda_g}{h}}$$

$$\boxed{\tau_g=\frac{2\rho_g l_f\lambda_g}{h^2(T_0-T_2)}}$$

On retrouve bien $\tau_g[\ell_g z_g(t)+z_g^2(t)]=\ell_g^2t$. Le quotient $\lambda_g/h$ est une longueur ; le quotient $\rho_g l_f/(h\Delta T)$ est l'inverse d'une vitesse. Leur produit a donc bien la dimension d'un temps.

### Q23
> [!INDICATION]
> Choisir des axes sans dimension à partir de Q22. Sélectionner la branche qui part de l'origine, puis comparer les termes du polynôme pour les petites et les grandes épaisseurs.

> [!INDICATION]
> Pour expliquer les deux formes de la courbe, revenir aux résistances entre la base de la glace et l'air : laquelle varie au cours du temps ?

#### Solution

Posons $x=t/\tau_g$ et $y=z_g/\ell_g$. L'équation devient $y^2+y=x$. Des deux racines, une seule est positive pour $x>0$ et nulle en $x=0$ :

$$\boxed{z_g(t)=\frac{\ell_g}{2}\left(\sqrt{1+\frac{4t}{\tau_g}}-1\right)}$$

La pente réduite $\mathrm dy/\mathrm dx=1/\sqrt{1+4x}$ est positive et décroît à partir de 1. On trace donc une courbe partant de l'origine, de tangente initiale $y=x$, qui s'infléchit vers le bas. Les points $(2,1)$, $(6,2)$ et $(12,3)$ se placent sans calculatrice en utilisant $x=y+y^2$.

```text
z_g/ℓ_g
  3 │                                ····●
    │                        ········
  2 │                ··●·····
    │          ······
  1 │     ●····
    │  ···
  0 ●────────────────────────────────────→ t/τ_g
    0     2            6                 12
```

**Glace mince, $t\ll\tau_g$.** Dans le polynôme réduit, $y^2$ est négligeable devant $y$. La loi initiale est donc

$$z_g\sim\frac{\ell_g}{\tau_g}t=\frac{h(T_0-T_2)}{\rho_g l_f}t.$$

La glace mince oppose peu de résistance : c'est l'échange avec l'air qui limite la puissance évacuée. Celle-ci est pratiquement constante, donc la masse qui gèle chaque seconde l'est aussi.

**Glace épaisse, $t\gg\tau_g$.** Le terme $y^2$ devient prépondérant. Il en résulte

$$z_g\sim\sqrt{\frac{2\lambda_g(T_0-T_2)}{\rho_g l_f}\,t}.$$

La résistance dominante est maintenant proportionnelle à l'épaisseur de glace. Pour la même différence de température, doubler l'épaisseur divise alors approximativement par deux la puissance extraite et la vitesse de croissance. Le raccord est progressif : si l'on choisit $R_g=R_i$ comme repère, on a $z_g=\ell_g/2$, atteint à $t=3\tau_g/4$.

> [!PIEGE]
> Une pente qui tend vers zéro n'est pas une épaisseur qui tend vers une constante. La loi réduite croît en $\sqrt t$. Elle ne doit toutefois pas être extrapolée au-delà des temps pour lesquels l'apport de chaleur par l'eau reste négligeable.

## Bilan

- **Choisir la projection qui correspond à la mesure.** Pour une boussole, projeter le couple sur le pivot ; pour le proton, séparer rotation transverse et progression axiale ; pour le traîneau, distinguer effort tangentiel et effort centripète.
- **Contrôler les signes par une situation physique.** Le champ plonge au nord, le frottement s'oppose au glissement et l'eau à $4\,^\circ\mathrm C$ apporte de la chaleur à la base de la glace. Ces trois constats permettent de vérifier des équations sans refaire les calculs.
- **Distinguer transport et production.** Une résistance thermique relie une puissance à une chute de température. La chaleur latente, elle, est une puissance libérée à un nœud ; c'est pourquoi les trois résistances de la banquise ne sont pas parcourues par une puissance commune.
- **Tester le domaine d'un modèle.** Un champ écrit sur un axe n'est pas un champ défini dans tout l'espace ; un profil quasi-stationnaire n'interdit pas une frontière mobile. Pour réviser la fin du sujet, savoir retrouver les lois en $t$ et en $\sqrt t$ directement à partir des résistances dominantes est aussi utile que savoir intégrer l'équation.
