# Mines-Ponts PC — Physique 2 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve comporte **24 questions en 4 h, sans calculatrice**. Les trois parties sont indépendantes. Chacune demande de distinguer une grandeur mesurable de celle qu’on pourrait être tenté de lui substituer : champ horizontal et champ total pour la boussole, puissance évacuée et puissance de solidification pour la glace, vitesse de l’eau de surface et vitesse du vent pour la dérive.

| Partie | Questions | Outils à mobiliser |
|---|---|---|
| I. Pôles géographiques et magnétiques | Q1–Q5 | Énergie d’un dipôle, petites oscillations, base sphérique, latitude |
| II.A. Un traîneau sur la glace | Q6–Q10 | Bilans de forces et de moments, lois de Coulomb, réponse du premier ordre, accélération normale |
| II.B. Croissance hivernale de l’épaisseur de glace | Q11–Q18 | Loi de Fourier, temps de diffusion, résistances thermiques, bilan de changement d’état |
| III. La spirale d’Ekman | Q19–Q24 | Référentiel terrestre, équation de Navier–Stokes, conditions aux limites, résolution complexe |

**Gestion du temps.** Une répartition possible est de prendre 40 min pour la boussole, 40 min pour le traîneau, 1 h 10 pour la thermique et 1 h 10 pour l’océan. Il reste 20 min pour vérifier les signes et les applications numériques, limitées à deux chiffres significatifs. Les seuils de frottement, les résistances thermiques et la pression hydrostatique sont accessibles indépendamment des calculs plus longs. Les étapes à soigner sont le bilan au front de glace (Q15–Q17) et le choix de la solution qui décroît **en profondeur** (Q23).

## Partie I — Pôles géographiques et magnétiques

Le pivot n’autorise qu’une rotation autour de la verticale. On commence donc par déterminer la partie du champ qui agit sur cet angle ; on calcule ensuite cette composante à partir du dipôle terrestre.

### Q1
> [!INDICATION]
> Faire tourner mentalement l’aiguille autour du pivot. Quelle projection du champ intervient dans le produit scalaire avec son moment magnétique ?

> [!INDICATION]
> Pour décider de la stabilité, regarder comment varie l’énergie quand on écarte légèrement l’aiguille de l’orientation candidate.

#### Solution

Notons $\vec B_H$ la projection du champ dans le plan horizontal et $\psi$ l’angle de $\vec B_H$ vers $\vec m$. Le moment de l’aiguille n’ayant pas de composante verticale, l’énergie est

$$E_p(\psi)=-mB_H\cos\psi.$$

Pour $B_H>0$, la position $\psi=0$ est un minimum : une petite rotation, dans l’un ou l’autre sens, augmente l’énergie. **L’extrémité indiquée par $\vec m$ pointe dans la direction de $\vec B_H$, le nord magnétique local. L’équilibre est stable.** À $\psi=\pi$, l’énergie est au contraire maximale : c’est un équilibre instable. Lorsque le champ est purement vertical, l’énergie est indépendante de $\psi$.

> [!PIEGE]
> Le pivot peut exercer un couple qui empêche l’aiguille de s’incliner. Il serait donc faux d’exiger que $\vec m$ soit parallèle au champ total à l’équilibre.

### Q2
> [!INDICATION]
> Projeter le théorème du moment cinétique sur le seul axe de rotation autorisé.

> [!INDICATION]
> Linéariser le couple autour de l’orientation stable. À quelle condition la pseudo-période mesurée est-elle assimilable à la période propre ?

#### Solution

Le moment autour de l’axe du pivot se déduit de l’énergie : $\Gamma_\Delta=-\mathrm dE_p/\mathrm d\psi$. En négligeant d’abord le frottement, on a

$$I\ddot\psi=-mB_H\sin\psi.$$

Pour une petite amplitude, $\sin\psi\simeq\psi$. C’est l’équation d’un oscillateur de pulsation propre au carré $\omega_0^2=mB_H/I$. Le pivot étant à faible frottement, on assimile $\tau_{\mathrm{osc}}$ à $2\pi/\omega_0$, d’où

$$\boxed{B_H\simeq\frac{4\pi^2 I}{m\tau_{\mathrm{osc}}^2}}$$

La précaution sur le frottement a un sens expérimental. Par exemple, avec un couple visqueux $-c\dot\psi$, la pulsation mesurée vérifierait

$$\left(\frac{2\pi}{\tau_{\mathrm{osc}}}\right)^2=\frac{mB_H}{I}-\left(\frac{c}{2I}\right)^2.$$

Sans connaître $c$, la détermination ne serait pas exacte. Dans aucun des deux cas cette expérience ne mesure la composante verticale.

### Q3
> [!INDICATION]
> Le moment source a un axe fixe, mais la base dans laquelle on demande le résultat est locale. Décomposer le vecteur de l’axe polaire dans le plan méridien.

#### Solution

La colatitude $\theta$ est mesurée depuis le nord. Le vecteur $\vec e_\theta$ est orienté dans le sens des $\theta$ croissants, donc

$$\vec e_z=\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta.$$

Le formulaire, écrit avec le vecteur unitaire radial, donne

$$\vec B=\frac{\mu_0}{4\pi r^3}\left[3(\vec M\cdot\vec e_r)\vec e_r-\vec M\right].$$

Le premier terme dans le crochet fournit $3M_0\cos\theta\,\vec e_r$. La soustraction de $\vec M$ enlève $M_0\cos\theta\,\vec e_r$ et apporte $M_0\sin\theta\,\vec e_\theta$. Sur la sphère terrestre,

$$\boxed{\vec B=\frac{\mu_0M_0}{4\pi R_T^3}\left(2\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta\right)}$$

Il n’y a pas de composante selon $\vec e_\varphi$. Le vecteur appartient partout au plan méridien, comme le suggère la symétrie du dipôle.

### Q4
> [!INDICATION]
> Se placer d’abord à l’équateur : l’information utile pour le signe de $M_0$ est le **sens** du champ, pas son intensité.

> [!INDICATION]
> Aux pôles, distinguer la direction de l’axe terrestre et le sens de la verticale locale ascendante.

#### Solution

À l’équateur, $\theta=\pi/2$. La formule de Q3 donne un champ porté par $\vec e_\theta$, avec un coefficient du signe de $M_0$. Or $\vec e_\theta$ pointe vers le sud et le champ mesuré pointe vers le nord. On doit donc avoir

$$\frac{\mu_0M_0}{4\pi R_T^3}=-B_E.$$

Ainsi $M_0=-4\pi R_T^3 B_E/\mu_0$. En utilisant $R_T=6{,}4\times10^6\ \mathrm m$ et la valeur donnée de $\mu_0$, on trouve

$$\boxed{M_0\simeq-7{,}9\times10^{22}\ \mathrm{A\,m^2}}$$

Au nord, $\cos\theta=1$ et le champ est $-2B_E\vec e_r$ : il entre dans la Terre. Au sud, $\cos\theta=-1$ et le champ est $+2B_E\vec e_r$ : il en sort. La norme est dans les deux cas **$6{,}0\times10^{-5}\ \mathrm T$**. Dans la base fixe, les deux vecteurs pointent vers $-\vec e_z$ ; c’est la verticale locale qui change de sens d’un pôle à l’autre.

### Q5
> [!INDICATION]
> Exprimer séparément la composante verticale ascendante et la norme de la projection horizontale. Seule la première est susceptible de changer de signe.

> [!INDICATION]
> Pour le tracé, déterminer les limites aux pôles avant de chercher des points intermédiaires. Le couple de rappel de Q2 aide à interpréter ces limites.

#### Solution

Le nord horizontal correspond aux colatitudes décroissantes : $\vec e_N=-\vec e_\theta$. On remplace $\cos\theta$ par $\sin\lambda$ et $\sin\theta$ par $\cos\lambda$ dans le champ de Q3. Il vient

$$\vec B=-2B_E\sin\lambda\,\vec e_r+B_E\cos\lambda\,\vec e_N.$$

Le coefficient de $\vec e_N$ est positif hors des pôles. L’angle signé avec l’horizontale, positif vers le ciel selon l’énoncé, vérifie

$$\boxed{\tan D=-2\tan\lambda}$$

Il faut prendre $D$ entre $-\pi/2$ et $\pi/2$, soit $D=-\arctan(2\tan\lambda)$. **Dans l’hémisphère nord le champ plonge vers le sol et $D<0$.** Pour tracer la courbe, on peut placer les points suivants et les relier par une courbe lisse :

| Du sud au nord | Pôle Sud, limite | $\lambda=-45^\circ$ | Équateur | $\lambda=45^\circ$ | Pôle Nord, limite |
|---|---:|---:|---:|---:|---:|
| Angle $D$ | $90^\circ$ | $63^\circ$ | $0^\circ$ | $-63^\circ$ | $-90^\circ$ |

La courbe est symétrique par rapport à l’origine. Sa pente est $-2/(1+3\sin^2\lambda)$ : sa descente est la plus rapide à l’équateur.

À proximité d’un pôle, ce n’est pas le champ total qui manque : il est même plus intense qu’à l’équateur. C’est $B_H$ qui tend vers zéro. Le couple magnétique autour du pivot devient alors trop faible devant les frottements ou un champ parasite. Au pôle, il n’existe même plus de direction horizontale déduite du champ. Enfin $B_H$ est identique aux latitudes $\lambda$ et $-\lambda$ : **l’aiguille horizontale ne permet pas de savoir dans quel hémisphère on est**. Une mesure du sens de l’inclinaison le permettrait.

> [!PIEGE]
> L’énoncé appelle $D$ « déclinaison ». En géomagnétisme usuel, la déclinaison est un angle dans le plan horizontal. Ici, c’est la définition explicite du sujet, angle avec l’horizontale positif vers le haut, qui fixe le calcul.

## Partie II — La glace de la banquise

### II.A — Un traîneau sur la glace

Sur une piste droite, le mouvement est régi par la projection des forces selon la piste. En virage, il faudra ajouter une seconde projection **dans le plan de la piste**, sans la confondre avec la direction verticale de la réaction normale.

### Q6
> [!INDICATION]
> Isoler le brin de corde plutôt que le traîneau. Après avoir écrit le bilan de quantité de mouvement, se demander si deux forces opposées de droites d’action différentes conviendraient.

#### Solution

Les seules actions sur le brin libre sont les forces $\vec T_A$ et $\vec T_B$ exercées à ses extrémités. La masse étant négligeable, une accélération finie impose $\vec T_A+\vec T_B=\vec 0$. Les normes sont donc égales, mais ce bilan ne dit pas encore que les forces ont le support $AB$.

Le moment d’inertie du brin est lui aussi négligeable. En prenant les moments en $A$, la force en $A$ disparaît et il reste

$$\overrightarrow{AB}\times\vec T_B=\vec 0.$$

Les forces sont donc **colinéaires à la corde, de sens opposés sur le brin, et de même intensité**. Par action et réaction, les objets attachés à ses deux bouts subissent les tractions correspondantes.

> [!METHODE]
> L’absence de masse justifie le bilan des forces à résultante nulle ; l’inextensibilité est une contrainte de longueur. Ce ne sont pas deux justifications interchangeables.

### Q7
> [!INDICATION]
> Choisir un axe ascendant parallèle à la piste et un axe normal à celle-ci. Déterminer la réaction normale avant d’appliquer la loi de frottement dynamique.

#### Solution

La traction est supposée parallèle au déplacement sur la pente. Le contact étant maintenu et l’accélération normale à la piste étant nulle, le bilan normal donne $N=Mg\cos\alpha$. En glissement vers le haut, le frottement est dirigé vers le bas de la pente et a pour norme $\mu_d N$. La projection tangentielle est donc

$$M\dot v=F-Mg\sin\alpha-\mu_d Mg\cos\alpha.$$

Sur piste horizontale, le dernier terme résistant dans l’équation est simplement $-\mu_d Mg$. En gardant $Mg$ comme force de référence, on identifie

$$\boxed{\mu'_d=\sin\alpha+\mu_d\cos\alpha}$$

Ce coefficient **effectif** incorpore la composante tangentielle du poids ; il ne traduit pas une modification du contact entre les patins et la glace. À faible pente, il vaut $\mu_d+\alpha$ au premier ordre en radians. Pour $\alpha=0$, on retrouve bien $\mu_d$.

### Q8
> [!INDICATION]
> Tant que le traîneau n’a pas démarré, la loi de Coulomb est une inégalité. Chercher la plus grande traction qui puisse encore être équilibrée.

#### Solution

À $v=0$, les chiens exercent la traction $F_0$. Le frottement statique s’ajuste pour la compenser tant que sa norme ne dépasse pas $\mu_s Mg$ sur la piste horizontale. D’où la valeur seuil

$$F_{0,\mathrm{seuil}}=\mu_s Mg.$$

En substituant $\mu_s=8{,}0\times10^{-2}$ et $M=5{,}0\times10^2\ \mathrm{kg}$, on obtient

$$\boxed{F_{0,\mathrm{seuil}}\simeq3{,}9\times10^2\ \mathrm N}$$

À l’égalité, l’équilibre est limite ; au-dessus, le traîneau démarre. Le coefficient dynamique n’intervient qu’une fois le glissement engagé.

### Q9
> [!INDICATION]
> Écrire l’équation différentielle après le départ. Déterminer d’abord sa solution constante, puis l’évolution de l’écart à cette solution.

> [!INDICATION]
> Traduire « atteinte à 5 % près » par une condition sur l’écart restant et non sur la vitesse acquise.

#### Solution

En ligne droite, le traîneau et les chiens reliés par la corde tendue ont la même vitesse. Après rupture de l’adhérence,

$$M\dot v=F_0-\beta v-\mu_d Mg.$$

Le régime stationnaire annule le membre de droite, d’où $F_0=\beta v_0+\mu_d Mg$. En retranchant l’équation stationnaire de l’équation d’évolution, on voit que $v-v_0$ relaxe exponentiellement avec un temps caractéristique $M/\beta$. Comme $v(0)=0$,

$$\frac{v_0-v(t)}{v_0}=e^{-\beta t/M}.$$

La vitesse croît sans dépassement ; à la première entrée dans la bande de 5 %, le membre de gauche vaut $1/20$. Le logarithme fourni dans le sujet donne

$$\boxed{\beta=\frac{M}{t_1}\ln20}$$

Numériquement $\beta\simeq3{,}0\times10^2\ \mathrm{kg\,s^{-1}}$. On reporte alors ce résultat dans le bilan stationnaire :

$$\boxed{F_0=\beta v_0+\mu_d Mg\simeq1{,}1\times10^3\ \mathrm N}$$

Cette valeur est supérieure au seuil statique. Le calcul de l’évolution à partir du repos est donc cohérent avec le démarrage effectif.

> [!METHODE]
> Deux informations expérimentales jouent des rôles différents : la valeur finale fixe un bilan de forces ; le temps nécessaire pour atteindre une fraction de cette valeur fixe le coefficient de relaxation.

### Q10
> [!INDICATION]
> Construire la base tangente–normale au point où se trouve le traîneau. Même à vitesse de norme constante, une des composantes de l’accélération subsiste.

> [!INDICATION]
> Le frottement de glissement s’oppose à la vitesse. Quelle force peut alors fournir la composante dirigée vers le centre ?

#### Solution

Prenons $\vec t$ dans le sens de la vitesse et $\vec n$ vers le centre du cercle. Sur piste plane et avec une corde horizontale, la réaction verticale équilibre le poids. La force de frottement est $-\mu_d Mg\,\vec t$. L’accélération tangentielle est nulle, mais l’accélération normale vaut $v_0^2/R$. Le bilan horizontal donne donc

$$\boxed{\vec T=\mu_d Mg\,\vec t+\frac{Mv_0^2}{R}\,\vec n}$$

Les composantes étant orthogonales, la norme de la force requise est

$$T=M\sqrt{(\mu_d g)^2+\left(\frac{v_0^2}{R}\right)^2}.$$

L’angle de la corde **avec la tangente**, du côté du centre, vérifie

$$\boxed{\tan\theta=\frac{v_0^2}{\mu_d gR}}$$

À grand rayon, l’angle revient à zéro et l’on retrouve l’effort de ligne droite. À rayon fini, tourner exige davantage de tension. Il faut ici distinguer la cinématique prescrite au traîneau de la loi d’effort des chiens : si l’on fixe également leur vitesse à $v_0$ en conservant cette loi, Q9 ne laisse disponible que la composante tangentielle nécessaire. Une telle hypothèse additionnelle ne permettrait pas ce virage à vitesse constante.

### II.B — Croissance hivernale de l’épaisseur de glace

On oriente les puissances thermiques positivement de l’océan vers l’air. L’eau fournit de la chaleur à l’interface, tandis que la glace nouvellement formée y libère de la chaleur latente. Ces deux contributions doivent être évacuées vers l’atmosphère.

### Q11
> [!INDICATION]
> Faire le bilan d’énergie entre les cotes $z$ et $z+\delta z$ dans la glace déjà formée. Distinguer la densité de flux de la puissance qui traverse une face.

#### Solution

Notons $j_g$ la densité de flux thermique ascendante, en $\mathrm{W\,m^{-2}}$. L’énergie reçue par la tranche par unité de temps est la puissance qui entre en bas moins celle qui sort en haut :

$$\rho_g c_g S\delta z\,\partial_tT_g=Sj_g(z,t)-Sj_g(z+\delta z,t).$$

Après division et passage à la limite, on trouve $\rho_g c_g\partial_tT_g=-\partial_zj_g$. La loi de Fourier exprime le transport du chaud vers le froid par $j_g=-\lambda_g\partial_zT_g$. Ainsi

$$\boxed{\partial_tT_g=a_g\partial_z^2T_g}$$

avec $a_g=\lambda_g/(\rho_g c_g)$. La température diffuse à l’intérieur de la glace. Il n’y a pas de terme de chaleur latente dans cette équation : la tranche choisie ne change pas d’état. C’est le bilan **à la base**, en Q15, qui contiendra ce terme.

### Q12
> [!INDICATION]
> Remplacer chaque dérivée de l’équation de diffusion par son ordre de grandeur pour une variation thermique donnée sur une distance $\Delta z$.

> [!INDICATION]
> Comparer le temps ainsi trouvé au temps sur lequel l’épaisseur change d’une fraction appréciable.

#### Solution

Soit $\Delta T_*$ l’amplitude caractéristique d’une variation du profil. Les ordres de grandeur des deux membres de Q11 sont $\Delta T_*/\Delta t$ et $a_g\Delta T_*/(\Delta z)^2$. Le facteur de température s’élimine :

$$\boxed{\Delta t_{\mathrm{diff}}\sim\frac{\rho_g c_g}{\lambda_g}(\Delta z)^2}$$

Pour que toute la couche se soit adaptée après une modification des conditions aux limites, il faut attendre le passage du transitoire, soit un temps de l’ordre de plusieurs temps de diffusion sur **l’épaisseur entière**. Aucune durée numérique universelle ne peut être donnée : elle dépend notamment de cette épaisseur au carré.

Dans un problème de croissance continue, il faut en outre que le profil s’adapte avant que l’épaisseur ou le forçage thermique ne changent notablement. En notant $t_{\mathrm{évol}}$ le plus court des temps caractéristiques de ces changements, on exige $z_g^2/a_g\ll t_{\mathrm{évol}}$. Pour l’évolution géométrique seule, cela s’écrit

$$\boxed{\frac{z_g|\dot z_g|}{a_g}\ll1}$$

> [!PIEGE]
> « Quasi stationnaire » n’interdit pas au profil de dépendre de $t$ par l’intermédiaire de $z_g(t)$. Cela permet de calculer, à chaque instant, le profil comme si l’épaisseur était momentanément fixée.

### Q13
> [!INDICATION]
> Intégrer la loi de Fourier à puissance constante à travers une seule couche. Quelle différence de température faut-il pour y faire passer un watt ?

#### Solution

Dans une couche sans source, de conductivité constante, le régime quasi stationnaire impose que la même puissance traverse chaque section. En une dimension, la loi de Fourier se réduit à une pente de température constante. Pour une couche d’épaisseur $L$,

$$P=\lambda S\frac{T_{\mathrm{chaud}}-T_{\mathrm{froid}}}{L}.$$

La résistance thermique est le rapport $(T_{\mathrm{chaud}}-T_{\mathrm{froid}})/P$. Pour l’eau refroidie, la chute est de $T_1$ à $T_0$ sur la distance $e$. Pour la glace, la chute est de $T_0$ à $T_s$ sur la distance $z_g$. Il vient

$$\boxed{R_e=\frac{e}{\lambda_e S}}$$

$$\boxed{R_g=\frac{z_g}{\lambda_g S}}$$

L’unité est le kelvin par watt. Doubler la section divise bien la résistance par deux : deux surfaces côte à côte offrent deux passages à la chaleur.

### Q14
> [!INDICATION]
> La loi de Newton du sujet est donnée par unité d’aire. La mettre sous la même forme que la relation entre puissance et chute de température de Q13.

#### Solution

L’air étant plus froid que la surface, la puissance transférée de la glace vers l’air est positive dans notre convention :

$$P_i=hS(T_s-T_2).$$

En identifiant avec $P_i=(T_s-T_2)/R_i$, on trouve

$$\boxed{R_i=\frac{1}{hS}}$$

Cette résistance ne porte pas d’épaisseur de matériau. Elle représente l’échange de surface : plus $h$ est grand, plus une faible différence de température suffit à évacuer une puissance donnée.

### Q15
> [!INDICATION]
> Calculer la masse formée dans le cylindre pendant $\mathrm dt$. Décider si la solidification prélève de l’énergie thermique au nœud ou si elle lui en fournit.

> [!INDICATION]
> Placer successivement les températures de l’eau profonde, du front de solidification, du sommet de la glace et de l’air. À quel nœud les puissances entrante et sortante cessent-elles d’être égales ?

#### Solution

La masse nouvellement formée pendant $\mathrm dt$ est $\mathrm dm_g=\rho_g S v_g\,\mathrm dt$. Comme $l_f>0$ est l’enthalpie massique de **fusion**, le processus inverse, la solidification, libère $l_f\,\mathrm dm_g$ de chaleur. Le générateur équivalent injecte donc au front une puissance

$$\boxed{\Phi=\rho_g S l_f v_g}$$

Les potentiels électriques sont représentés par les températures et les intensités par les puissances thermiques. La succession des nœuds utiles se lit ainsi :

```text
                   apport de chaleur latente
                              ↓
T1 ───── Re ──────── front à T0 ───── Rg ───── Ts ───── Ri ───── T2
```

La branche de gauche fournit $P_e=(T_1-T_0)/R_e$. À droite du front, la même puissance $P_g$ traverse la glace puis l’interface glace-air : $R_g$ et $R_i$ sont en série. D’où

$$P_g=\frac{T_0-T_2}{R_g+R_i}.$$

Le front ne stocke pas de chaleur sensible ; son bilan tient compte de la transformation de phase par le générateur. On a ainsi **$P_g=P_e+\Phi$**. Le dispositif $D$ figuré dans l’analogie sert à maintenir le potentiel du front à la valeur de référence $T_0$ sans ajouter un autre courant à ce bilan.

> [!PIEGE]
> Les trois résistances ne sont pas simplement en série entre $T_1$ et $T_2$. Cela imposerait la même puissance dans l’eau et dans la glace et ne laisserait aucune puissance pour le changement d’état.

### Q16
> [!INDICATION]
> Chercher un montage qui réalise simultanément deux conditions : égalité de deux potentiels et absence de courant dans les fils qui les comparent. Un simple fil ne réalise que la première.

#### Solution

On peut prendre les **deux entrées d’un amplificateur opérationnel idéal**, muni d’une contre-réaction négative, fonctionnant hors saturation. Leurs courants sont nuls et la sortie se règle de manière à imposer $V_-=V_+$. On relie par exemple l’entrée $+$ à la référence et l’entrée $-$ au nœud à asservir. La sortie agit sur ce nœud dans le sens qui réduit l’écart ; le suiveur est le cas d’une liaison directe de la sortie à l’entrée $-$. C’est l’absence de **courants d’entrée** qui importe, non la nullité du courant de sortie.

Dans le système thermique, on n’a pas besoin d’un appareil qui thermostatise artificiellement le front. La coexistence de l’eau pure liquide et solide, à pression donnée et à l’équilibre local, fixe sa température de changement d’état. La différence avec la référence $T_0$ est donc nulle. Modifier la puissance disponible modifie la quantité de glace produite par seconde, pas cette température tant que la coexistence persiste.

### Q17
> [!INDICATION]
> Partir du bilan au front et diviser par la section. Avant de supprimer une branche, comparer ses **puissances** et pas seulement ses résistances.

> [!INDICATION]
> Une fois l’apport de l’eau négligé, regrouper tous les termes dépendant de l’épaisseur avec sa différentielle. Utiliser l’épaisseur initiale pour fixer la constante d’intégration.

#### Solution

La puissance de solidification est la différence entre la puissance évacuée vers l’air et celle reçue de l’eau. En substituant les résistances et en divisant par $S$, on obtient l’équation complète

$$\boxed{\rho_g l_f\dot z_g=\frac{T_0-T_2}{z_g/\lambda_g+1/h}-\frac{T_1-T_0}{e/\lambda_e}}$$

Chaque terme est ici une puissance **par unité d’aire**. Posons $\Delta T=T_0-T_2>0$. Pour vérifier l’approximation proposée, écrivons le rapport des deux puissances positives :

$$\frac{P_e}{P_g}=\frac{T_1-T_0}{\Delta T}\,\frac{z_g/\lambda_g+1/h}{e/\lambda_e}.$$

Le premier facteur vaut $0{,}10$ d’après les températures de l’énoncé, et le second est supposé très petit. Dans le modèle réduit, la séparation des variables donne

$$\left(\frac{z_g}{\lambda_g}+\frac{1}{h}\right)\mathrm dz_g=\frac{\Delta T}{\rho_g l_f}\,\mathrm dt.$$

L’intégrale de $z_g\,\mathrm dz_g$ apporte un facteur $1/2$. En partant de zéro à l’instant initial et en multipliant le résultat par $2\lambda_g$, on trouve

$$z_g^2+\frac{2\lambda_g}{h}z_g=\frac{2\lambda_g\Delta T}{\rho_g l_f}\,t.$$

Pour retrouver exactement la forme demandée, on identifie d’abord le coefficient de $z_g$ à $\ell_g$, puis le coefficient de $t$ à $\ell_g^2/\tau_g$. Il vient

$$\boxed{\ell_g=\frac{2\lambda_g}{h}}$$

$$\boxed{\tau_g=\frac{2\rho_g l_f\lambda_g}{h^2(T_0-T_2)}}$$

On a bien $\tau_g(\ell_g z_g+z_g^2)=\ell_g^2 t$. Le quotient $\lambda_g/h$ est une longueur ; le coefficient de $t$ dans l’équation intégrée s’exprime en $\mathrm{m^2\,s^{-1}}$. Ces deux contrôles distinguent la longueur et le temps introduits par l’énoncé.

### Q18
> [!INDICATION]
> Écrire l’équation de Q17 en prenant $z_g/\ell_g$ et $t/\tau_g$ comme variables. La racine à garder doit satisfaire la condition initiale.

> [!INDICATION]
> Comparer les résistances de la glace et de l’interface avec l’air dans les limites de très petite et de grande épaisseur.

#### Solution

Posons $y=z_g/\ell_g$ et $u=t/\tau_g$. La relation se réduit à $y^2+y=u$. Des deux racines, seule celle avec le signe positif devant le radical vaut zéro pour $u=0$. Ainsi

$$\boxed{z_g(t)=\frac{\ell_g}{2}\left(\sqrt{1+4t/\tau_g}-1\right)}$$

Pour le tracé en axes réduits, il est plus simple de choisir des **ordonnées** $y$ et de calculer les abscisses $u=y+y^2$ :

| Abscisse $u$ | $0$ | $3/4$ | $2$ | $6$ |
|---|---:|---:|---:|---:|
| Ordonnée $y$ | $0$ | $1/2$ | $1$ | $2$ |

La pente réduite est $1/\sqrt{1+4u}$ : la courbe part de l’origine suivant la droite $y=u$, puis reste croissante en s’incurvant vers le bas.

- **Au début**, le terme $y$ domine $y^2$. On a $z_g\sim(\ell_g/\tau_g)t$, soit une vitesse initiale $h\Delta T/(\rho_g l_f)$. La glace offre peu de résistance et c’est l’échange au sommet qui fixe un flux pratiquement constant.
- **Plus tard**, le terme $y^2$ domine $y$. On obtient $z_g\sim\sqrt{2\lambda_g\Delta T\,t/(\rho_g l_f)}$. Pour une même différence de température, une couche de glace deux fois plus épaisse évacue alors environ deux fois moins de puissance : la vitesse de croissance diminue.

Le point $y=1/2$ a une interprétation : $z_g=\lambda_g/h$, donc $R_g=R_i$. La transition est progressive, non une rupture de pente. Le comportement tardif en $\sqrt t$ appartient au modèle qui néglige $P_e$ ; il n’autorise pas à conclure à une croissance indéfinie de la banquise réelle.

## Partie III — La spirale d’Ekman

Ici, $T_0$ n’est plus une température : c’est la durée du jour. Le repère est direct, avec $x$ dans le sens du vent et $z$ vers le ciel. Pour un observateur tourné dans le sens du vent, $+\vec e_y$ est donc à gauche. Ce repérage permettra de traduire le signe d’une composante en direction de dérive.

### Q19
> [!INDICATION]
> Raisonner sur le cisaillement d’un liquide : les couches voisines doivent se réarranger les unes par rapport aux autres. Ne pas transposer sans précaution une propriété des gaz.

#### Solution

Dans l’intervalle considéré, l’agitation thermique facilite les réarrangements des molécules d’eau nécessaires à l’écoulement relatif des couches. À gradient de vitesse donné, la contrainte visqueuse est donc plus forte dans l’eau liquide froide qu’à température ambiante. **La viscosité dynamique est plus élevée sous la glace.** La valeur à $4\,^\circ\mathrm C$ fournie dans le sujet servira à estimer la longueur caractéristique ; aucune valeur ambiante n’est nécessaire pour cette comparaison qualitative.

### Q20
> [!INDICATION]
> Représenter le vecteur rotation terrestre au pôle Nord. Développer ensuite son produit vectoriel avec la vitesse horizontale, en gardant le signe de la force d’inertie.

#### Solution

Au pôle Nord, le vecteur rotation de la Terre pointe selon la verticale ascendante, et sa norme est $\Omega=2\pi/T_0$. La pesanteur par unité de masse est $-g_0\vec e_z$. La force de Coriolis par unité de masse, dans le référentiel tournant, s’écrit

$$\vec a_C=-2\vec\Omega\times\left(v_x\vec e_x+v_y\vec e_y\right).$$

En utilisant $\vec e_z\times\vec e_x=\vec e_y$ et $\vec e_z\times\vec e_y=-\vec e_x$, on trouve

$$\boxed{\vec a_C=\frac{4\pi}{T_0}\left(v_y\vec e_x-v_x\vec e_y\right)}$$

Pour une vitesse vers $+x$, cette force pointe vers $-y$, donc vers la droite. Quant aux forces d’entraînement dues à la rotation propre, il n’y a pas de terme lié à une variation de $\vec\Omega$ et la distance à l’axe de rotation est nulle au pôle. Le terme centrifuge y est donc nul. On n’ajoute pas de seconde contribution centrifuge à la pesanteur donnée.

### Q21
> [!INDICATION]
> Évaluer séparément l’accélération locale et l’accélération convective. L’existence d’une variation de vitesse avec $z$ suffit-elle à rendre la seconde non nulle ?

> [!INDICATION]
> Après projection verticale, intégrer en laissant a priori une fonction de $x$ et $y$. Quelle condition à la surface permet de la déterminer ?

#### Solution

Pour l’eau incompressible de masse volumique et de viscosité constantes, l’équation locale dans le référentiel terrestre est

$$\rho_e\left[\partial_t\vec v+(\vec v\cdot\nabla)\vec v\right]=-\nabla P+\eta_e\nabla^2\vec v-\rho_e g_0\vec e_z-2\rho_e\vec\Omega\times\vec v.$$

Le mouvement est stationnaire. De plus, l’opérateur d’advection est $v_x\partial_x+v_y\partial_y$ puisque $v_z=0$. Or les deux dérivées horizontales de $\vec v$ sont nulles. Chaque particule reste à sa cote dans une couche de vitesse uniforme : **son accélération est nulle**, même si la vitesse varie d’une couche à l’autre.

Selon $z$, le terme visqueux est nul car $v_z=0$, et le terme de Coriolis est horizontal au pôle. Il reste

$$\partial_zP=-\rho_e g_0.$$

On en déduit $P(x,y,z)=-\rho_e g_0z+C(x,y)$. La pression à la surface plane vaut partout $P_0$ ; ainsi $C(x,y)=P_0$ et

$$\boxed{P(z)=P_0-\rho_e g_0 z}$$

Le signe se vérifie en descendant : pour $z<0$, la pression est plus élevée que dans l’atmosphère. Il n’y a pas de gradient de pression horizontal à reporter en Q22.

### Q22
> [!INDICATION]
> Une fois le gradient horizontal de pression éliminé, projeter le bilan restant sur $x$ et $y$. Le laplacien de chaque composante ne garde qu’une seule dérivée seconde.

> [!INDICATION]
> Chercher une longueur à partir de la viscosité cinématique et de la fréquence de Coriolis. Expliciter la convention choisie pour le facteur numérique.

#### Solution

Le terme visqueux agit par la courbure du profil de vitesse. En posant $\nu_e=\eta_e/\rho_e$ et $f=2\Omega$, les projections du bilan par unité de masse sont

$$\begin{aligned}
0&=\nu_e v_x''+f v_y,\\
0&=\nu_e v_y''-f v_x.
\end{aligned}$$

Le rapport $\nu_e/f$ a la dimension d’une longueur au carré. On choisit la convention dans laquelle $\delta$ sera directement la longueur de décroissance de l’amplitude en Q23 :

$$\boxed{\delta=\sqrt{\frac{2\nu_e}{f}}=\sqrt{\frac{\eta_e T_0}{2\pi\rho_e}}}$$

Les deux équations deviennent alors

$$\begin{aligned}
v_x''&=-\frac{2}{\delta^2}v_y,\\
v_y''&=\frac{2}{\delta^2}v_x.
\end{aligned}$$

Les données donnent $\nu_e=1{,}6\times10^{-6}\ \mathrm{m^2\,s^{-1}}$ et $\delta\simeq0{,}15\ \mathrm m$. Cette longueur est calculée avec la **viscosité moléculaire** du sujet. Si l’on préfère mettre les équations sous la forme d’un couplage de coefficient $1/L^2$, on trouve $L=\sqrt{\nu_e/f}$ ; la longueur d’atténuation est alors $\sqrt{2}L$. Les deux conventions décrivent le même système.

### Q23
> [!INDICATION]
> Les seconds membres de Q22 échangent les composantes avec un changement de signe. Former une inconnue complexe pour remplacer le système par une seule équation.

> [!INDICATION]
> Sélectionner la racine caractéristique en faisant tendre la **cote** vers moins l’infini. Utiliser seulement ensuite la vitesse imposée en surface.

#### Solution

Introduisons $U(z)=v_x(z)+i v_y(z)$. Multiplier $U$ par $i$ donne $-v_y+i v_x$, précisément la combinaison que font apparaître les dérivées secondes. Le système est donc équivalent à

$$U''=\frac{2i}{\delta^2}U.$$

Pour une solution en $e^{kz}$, l’équation caractéristique donne $k^2=2i/\delta^2$. Comme $(1+i)^2=2i$, les deux racines sont $k=\pm(1+i)/\delta$. Le terme associé à la racine de partie réelle négative divergerait pour $z\to-\infty$. On l’écarte pour conserver un courant borné, qui s’éteint loin de la surface. La condition de surface donne alors

$$U(z)=v_0 e^{(1+i)z/\delta}.$$

La partie réelle et la partie imaginaire fournissent les deux composantes demandées :

$$\boxed{v_x(z)=v_0 e^{z/\delta}\cos(z/\delta)}$$

$$\boxed{v_y(z)=v_0 e^{z/\delta}\sin(z/\delta)}$$

À la surface on retrouve bien $(v_x,v_y)=(v_0,0)$. En descendant un peu, $v_y$ devient négatif. Puis l’amplitude diminue tandis que l’angle continue de tourner : ce sont ces deux effets simultanés qui dessinent la spirale dans le plan des vitesses.

> [!PIEGE]
> La spirale n’est pas la trajectoire d’une particule d’eau. Elle relie les extrémités de vecteurs vitesses pris à des **profondeurs différentes** ; dans cet écoulement, aucune particule ne descend ces couches.

### Q24
> [!INDICATION]
> À une profondeur donnée, lire le module et l’argument de la solution complexe. Éliminer la profondeur pour relier atténuation et déviation.

> [!INDICATION]
> Identifier la vitesse qui sert de référence au « 2 % » expérimental, puis celle qui sert de référence à l’exponentielle de Q23.

#### Solution

Soit $d=-z$ la profondeur, positive. On fait l’hypothèse de comparaison que le pack suit l’eau à une profondeur effective $d$. La solution donne une vitesse de norme $v_0 e^{-d/\delta}$ et un angle orienté $-d/\delta$ par rapport au vent. **Le courant tourne donc vers la droite en descendant depuis la surface**, conformément au sens observé.

Sur la première rotation, une déviation à droite de $20^\circ$ à $40^\circ$ correspond à $\gamma=d/\delta$ entre $0{,}35$ et $0{,}70$ rad. Avec le $\delta$ calculé, cela représente des profondeurs d’environ $5{,}2$ à $10\ \mathrm{cm}$ dans ce modèle moléculaire. Pour la vitesse, il en résulte

$$\frac{\|\vec v(d)\|}{v_0}=e^{-\gamma}.$$

L’eau à la profondeur considérée conserve ainsi **environ la moitié à sept dixièmes de la vitesse de surface**. Ce n’est pas une prédiction de la vitesse rapportée au vent. Pour savoir si les ordres de grandeur peuvent coexister, écrivons plutôt

$$\frac{\|\vec v(d)\|}{V_{\mathrm{vent}}}=\frac{v_0}{V_{\mathrm{vent}}}\,e^{-\gamma}.$$

Le rapport de gauche peut valoir $0{,}02$ si celui des vitesses de surface et de vent est de l’ordre de $0{,}02e^\gamma$, soit de $2{,}8\,\%$ à $4{,}0\,\%$ pour ces angles. Cette condition **n’est ni imposée ni exclue** par l’énoncé : il prescrit la direction du courant de surface, mais pas une loi de transmission de la vitesse du vent à l’eau, ni la profondeur effective à laquelle est entraîné le pack.

À l’inverse, si l’on identifiait $v_0$ à $V_{\mathrm{vent}}$, une atténuation jusqu’à $2\,\%$ exigerait $d/\delta=\ln 50\simeq3{,}9$, et non $0{,}35$ à $0{,}70$. **Compatibilité qualitative, donc, mais pas de validation quantitative des deux observations sans données supplémentaires.**

## Bilan

- **Projeter selon le mouvement réellement permis.** Pour la boussole, c’est le moment autour du pivot qui commande la rotation. Pour le traîneau, la tangente et la normale à la trajectoire répondent à deux questions différentes : maintenir la norme de la vitesse et en changer la direction.
- **Comparer les échelles avant de simplifier.** Le temps de diffusion doit être court devant celui de la croissance. Une fois le régime quasi stationnaire admis, c’est la comparaison entre puissances reçue et évacuée qui justifie la loi de croissance simplifiée.
- **Distinguer transport et source.** Une résistance thermique décrit un transport ; la chaleur latente libérée au front est une source. Leur association explique pourquoi la même puissance traverse la glace et l’interface avec l’air, mais pas la couche d’eau.
- **Vérifier une solution sur ses conditions aux limites et sur un observable.** Pour la spirale, la bonne exponentielle décroît quand $z$ devient négatif. Son argument donne le sens de rotation, son module l’atténuation ; la comparaison à une observation exige encore que les deux rapports de vitesses aient le même dénominateur.
