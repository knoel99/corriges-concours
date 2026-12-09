# Mines-Ponts PSI — Physique 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Trois modèles se succèdent dans cette épreuve de **3 heures sans calculatrice**. Dans le premier, il faut passer de la trajectoire d'une particule d'eau à des grandeurs d'écoulement permanent : section, débit, perte de charge et puissance. Le deuxième part d'une expression de l'entropie molaire : la difficulté est de ne pas attribuer au gaz à covolume toutes les propriétés du gaz parfait. Le troisième demande de passer des symétries d'un courant à la description énergétique d'un circuit.

**Pour organiser la recherche**, Q1, Q3, Q7–Q8 et Q15 ont des points de départ indépendants et bien identifiables. Il est préférable d'obtenir leurs expressions littérales avant de consacrer du temps à un abaque ou à une application numérique. Pour les bilans, quelques secondes investies dans le choix des deux sections d'écoulement, du signe du travail ou de la convention de tension évitent de reprendre tout le calcul.

**Périmètre du guide.** On distingue 25 repères, mais le texte courant et plusieurs informations graphiques manquent. Une piste conditionnelle ne prétend pas restituer une phrase absente. La thermodynamique, la mécanique et l'électricité générales sont expliquées ; les applications qui dimensionnent un lanceur d'arme ou calculent sa performance de tir sont laissées de côté. Aucun commentaire n'est attribué au jury.

## Partie I — Écoulement et portée d'un jet d'eau

La première décision concerne le système étudié. Pour la portée, on suit **une particule**. Pour le débit et la puissance, on considère au contraire **de l'eau qui traverse une section fixe**. La même vitesse intervient dans ces deux descriptions, mais les bilans ne sont pas les mêmes.

### Q1
> [!INDICATION]
> Quelle est la condition sur la coordonnée verticale à l'instant où la particule atteint la portée indiquée ?

> [!INDICATION]
> Une fois la vitesse obtenue, convertir le débit en unités SI. La section se déduit du volume qui la traverse en une seconde.

#### Solution

Prenons $O$ pour origine et $z$ vertical ascendant. Dans le modèle sans frottement de l'air, l'accélération d'une particule d'eau vaut $-g\vec e_z$. L'intégration avec les composantes de la vitesse initiale donne :

$$
\begin{aligned}
x(t)&=v_0\cos\theta\,t,\\
z(t)&=v_0\sin\theta\,t-\tfrac12gt^2.
\end{aligned}
$$

L'équation $z(t_f)=0$ a deux racines : il faut écarter $t=0$, instant du départ. La seconde racine est $t_f=2v_0\sin\theta/g$. On obtient alors :

$$L=x(t_f)=\frac{v_0^2}{g}\sin(2\theta).$$

Le sinus vaut au plus 1, valeur atteinte à $45^\circ$. Il n'est pas nécessaire de connaître la durée de parcours pour l'application numérique :

$$\boxed{v_0=\sqrt{gL}=\sqrt{9{,}8\times150}\ \mathrm{m\,s^{-1}}\simeq38\ \mathrm{m\,s^{-1}}}$$

Les $6\,000\ \mathrm L$ qui passent en une minute représentent $6\ \mathrm{m^3}$, donc $0{,}10\ \mathrm{m^3}$ en une seconde. La section de sortie vaut $D_v/v_0\simeq2{,}6\times10^{-3}\ \mathrm{m^2}$. Pour un disque :

$$\boxed{d=\sqrt{\frac{4D_v}{\pi v_0}}\simeq5{,}8\times10^{-2}\ \mathrm m}$$

> [!PIEGE]
> Le résultat à $45^\circ$ utilise l'égalité des altitudes de départ et d'arrivée. Il ne suffit pas que le mouvement soit parabolique pour que cet angle donne la portée maximale.

### Q2
> [!INDICATION]
> Chercher d'abord ce qui impose la pression à la surface de l'eau. Ensuite seulement choisir un deuxième point pour appliquer Bernoulli.

> [!INDICATION]
> Un point dans l'eau presque immobile d'un réservoir et un point dans un tube de même section que la sortie n'ont pas la même vitesse.

#### Solution

La surface du jet est au contact de l'atmosphère sous $P_0$. La tension superficielle étant négligée, il n'y a pas de saut de pression à travers cette interface. Dans le modèle de jet mince de Q1, on prend donc **$P(O)=P_0$**. C'est compatible avec une vitesse élevée : une pression statique n'est pas une énergie cinétique volumique.

Notons $A$ un point amont et supposons l'écoulement permanent, incompressible et non dissipatif. En l'absence de machine entre $A$ et $O$, Bernoulli conserve sur la ligne de courant la somme $P+\rho_0gz+\rho_0v^2/2$. Ainsi :

$$\boxed{P_A-P_0=\rho_0g(z_O-z_A)+\tfrac12\rho_0(v_0^2-v_A^2)}$$

- **Amont au repos et même altitude.** Il faut une surpression de l'ordre de $7{,}2\times10^5\ \mathrm{Pa}$ avec la vitesse arrondie du sujet. La pression absolue correspondante est voisine de $8{,}2\ \mathrm{bar}$, et non de $7{,}2\ \mathrm{bar}$.
- **Amont dans le tube de section constante.** La conservation du débit impose $v_A=v_0$. Dans ce modèle parfait, la différence de pression compense uniquement la montée de l'eau. Une longueur de $1{,}0\ \mathrm m$ inclinée de $45^\circ$ donne environ $6{,}9\times10^3\ \mathrm{Pa}$, très loin de plusieurs bars.

Le choix entre ces sections dépend de mots qui ne figurent plus dans Q2. La relation encadrée permet de faire ce choix sans confondre les deux modèles.

> [!METHODE]
> Avant de soustraire deux expressions de Bernoulli, écrire pour chaque point : pression connue ou non, vitesse nulle ou non, altitude. Le terme qui disparaît est alors justifié.

### Q3
> [!INDICATION]
> Identifier la longueur caractéristique du conduit et distinguer viscosité dynamique et viscosité cinématique.

#### Solution

Le nombre de Reynolds compare l'importance du transport inertiel de quantité de mouvement à celle de la diffusion visqueuse. Pour un tube circulaire, on prend le diamètre $d$ et la vitesse moyenne $v_0$. La viscosité donnée en $\mathrm{Pa\,s}$ est la viscosité **dynamique** $\eta$ :

$$
\mathrm{Re}=\frac{\rho_0v_0d}{\eta}.
$$

Le calcul peut se faire de tête : $38\times0{,}058$ est voisin de $2{,}2$, tandis que $\rho_0/\eta$ apporte un facteur $10^6$ en unités SI. D'où :

$$\boxed{\mathrm{Re}\simeq2{,}2\times10^6\ :\ \text{régime turbulent en conduite}}$$

On ne peut donc pas prendre la loi de perte de charge d'un écoulement laminaire de Poiseuille.

### Q4
> [!INDICATION]
> Les courbes de rugosité d'un abaque de conduite sont repérées par un rapport de longueurs. Mettre la rugosité et le diamètre dans la même unité.

> [!INDICATION]
> Même sans l'abaque, isoler le facteur numérique qui multiplie le coefficient de perte de charge. Quelle est son unité ?

#### Solution

Avec $d\simeq58\ \mathrm{mm}$, les valeurs $\varepsilon=0{,}1\ \mathrm{mm}$ et $\varepsilon=1{,}0\ \mathrm{mm}$ donnent :

$$
\begin{aligned}
(\varepsilon/d)_{\min}&\simeq1{,}7\times10^{-3},\\
(\varepsilon/d)_{\max}&\simeq1{,}7\times10^{-2}.
\end{aligned}
$$

On se place à l'abscisse trouvée à Q3. On remonte jusqu'à chacune des deux courbes de rugosité, puis on lit les ordonnées $\xi_{\min}$ et $\xi_{\max}$, en interpolant si nécessaire. Le fait de connaître $\mathrm{Re}$ ne dispense pas de choisir une courbe.

La pression dynamique vaut environ $7{,}2\times10^5\ \mathrm{Pa}$. Le facteur de longueur $\ell/d$ vaut environ 17. La formule du sujet devient ainsi :

$$\boxed{\Delta P\simeq(1{,}2\times10^7\ \mathrm{Pa})\,\xi}$$

L'intervalle demandé par une lecture graphique s'obtiendrait en multipliant ses deux ordonnées par ce même facteur. L'image ne permet pas de les lire ici. On peut toutefois tester la cohérence avec la suite : si $P_e-P_0=5{,}0\ \mathrm{bar}$ compense les pertes entre deux sections de même vitesse et sensiblement de même altitude, on trouve **$\xi\simeq0{,}040$** par le calcul inverse.

> [!PIEGE]
> Les $5{,}0\ \mathrm{bar}$ sont un contrôle à partir d'une donnée ultérieure. En tirer une valeur de $\xi$ ne reconstitue pas les deux points manquants de l'abaque.

### Q5
> [!INDICATION]
> Quel travail faut-il pour faire passer un volume élémentaire à travers une section sous pression ? Comment passer de ce travail à une puissance ?

> [!INDICATION]
> Distinguer l'énergie fournie à l'entrée du tube de celle qui subsiste sous forme cinétique à la sortie du jet libre.

#### Solution

Une différence de pression est une énergie par unité de volume : $\mathrm{Pa}=\mathrm{J\,m^{-3}}$. La multiplier par $D_v$ donne donc une puissance. La variation de l'énergie mécanique transportée entre deux sections vaut, par unité de volume :

$$
(P_2-P_1)+\tfrac12\rho_0(v_2^2-v_1^2)+\rho_0g(z_2-z_1).
$$

La puissance d'une machine doit en outre compenser les pertes situées entre les sections retenues :

$$
\mathcal P_{1\to2}
=D_v\left[(P_2-P_1)+\tfrac12\rho_0(v_2^2-v_1^2)+\rho_0g(z_2-z_1)+\Delta P_{\rm pertes}\right].
$$

Pour préciser l'application possible avec les données visibles, choisissons comme état de référence de l'eau au repos sous $P_0$. L'eau livrée à l'entrée du tube à même altitude possède la vitesse $v_0$ et la pression $P_e$. Le gain net de puissance hydraulique de l'eau est alors :

$$\boxed{\mathcal P_{\rm hyd}=D_v\left(P_e-P_0+\tfrac12\rho_0v_0^2\right)}$$

Dans le jet revenu à la pression atmosphérique, le terme cinétique vaut encore $\rho_0D_vv_0^2/2$ si la vitesse est restée $v_0$. Il ne faut pas ajouter une seconde fois à $\mathcal P_{\rm hyd}$ une perte aval déjà compensée par $P_e-P_0$. La définition de $k$ manque : il faut la connaître avant d'assimiler ce coefficient à un rendement ou à un rapport de puissances.

### Q6
> [!INDICATION]
> Calculer séparément les contributions de pression et de vitesse. Vérifier le sens d'un rapport avant de l'exprimer en pourcentage.

#### Solution

Avec des pressions absolues $P_e=6{,}0\ \mathrm{bar}$ et $P_0=1{,}0\ \mathrm{bar}$, la différence est $5{,}0\times10^5\ \mathrm{Pa}$. Le débit massique est $\rho_0D_v\simeq100\ \mathrm{kg\,s^{-1}}$. On en déduit :

$$
\begin{aligned}
\mathcal P_{\rm pression}&=(P_e-P_0)D_v\simeq50\ \mathrm{kW},\\
\mathcal P_{\rm jet}&=\tfrac12(\rho_0D_v)v_0^2\simeq72\ \mathrm{kW},\\
\mathcal P_{\rm hyd}&=\mathcal P_{\rm pression}+\mathcal P_{\rm jet}\simeq1{,}2\times10^2\ \mathrm{kW}.
\end{aligned}
$$

Dans ce bilan, la fraction qui se retrouve comme puissance cinétique du jet vaut :

$$\frac{\mathcal P_{\rm jet}}{\mathcal P_{\rm hyd}}\simeq\frac{72}{50+72}\simeq0{,}59.$$

**Si $k$ désigne cette fraction, sa valeur est $0{,}59$.** Ce n'est pas une mesure du rendement propre de la pompe : la puissance absorbée par son moteur ne figure pas dans le calcul. L'extrait ne permet pas de donner une valeur inconditionnelle de $k$.

## Partie II — Thermodynamique d'un gaz à covolume

Le point de départ n'est pas l'équation du gaz parfait, mais l'identité thermodynamique. On distingue les propriétés d'état (Q7–Q9) de l'hypothèse sur les échanges qui définit une transformation particulière (Q10).

### Q7
> [!INDICATION]
> Différencier le logarithme sans chercher d'abord à nommer le gaz. Quelles sont les deux variables indépendantes choisies pour l'entropie ?

> [!INDICATION]
> Comparer le coefficient de la variation de volume dans l'identité thermodynamique à ce qu'autorise une énergie interne fonction de la seule température.

#### Solution

Notons $\gamma$ le paramètre supérieur à 1 de l'exposant. Les constantes de référence du logarithme sont sans effet dans une différentielle. De l'entropie lisible on tire :

$$\mathrm dS_m=\frac{R}{\gamma-1}\frac{\mathrm dT}{T}+R\frac{\mathrm dV_m}{V_m-b}.$$

Reportons cette expression dans $\mathrm dU_m=T\,\mathrm dS_m-P\,\mathrm dV_m$ :

$$\mathrm dU_m=\frac{R}{\gamma-1}\,\mathrm dT+\left(\frac{RT}{V_m-b}-P\right)\mathrm dV_m.$$

Il ne s'agit pas de supposer une transformation à volume constant. C'est plus fort : puisque $U_m$ ne dépend que de $T$, **le coefficient de $\mathrm dV_m$ doit être nul pour tout état admissible**. On obtient à la fois la loi calorique et l'équation d'état :

$$\boxed{U_m(T)=U_m(T_*)+\frac{R}{\gamma-1}(T-T_*)}$$

$$\boxed{P(V_m-b)=RT}$$

Le volume molaire étant $V/n$, l'équation extensive est $P(V-nb)=nRT$. Le volume exclu pour $n$ moles est $nb$. À faible densité, $b/V_m$ devient négligeable et l'on retrouve la loi des gaz parfaits, ce qui identifie $R$. Quant à $b$, c'est un **volume par mole**, pas le volume total du gaz.

> [!PIEGE]
> L'intégration de la loi calorique laisse une constante. L'équation d'état ne fixe pas le zéro de l'énergie interne.

### Q8
> [!INDICATION]
> Revenir aux définitions des capacités thermiques. Pour celle à pression constante, exprimer l'enthalpie avant de dériver.

#### Solution

Par définition, $C_{V,m}=(\partial U_m/\partial T)_{V_m}$. La fonction de Q7 étant affine en $T$, la dérivation est immédiate :

$$\boxed{C_{V,m}=\frac{R}{\gamma-1}}$$

Pour $C_{P,m}$, on utilise $H_m=U_m+PV_m$. L'équation d'état fournit $PV_m=RT+bP$, si bien que :

$$\mathrm dH_m=(C_{V,m}+R)\,\mathrm dT+b\,\mathrm dP.$$

C'est **à pression fixée** que le second terme disparaît. Par conséquent :

$$\boxed{C_{P,m}=\frac{\gamma R}{\gamma-1}}$$

Les deux capacités sont positives et leur différence vaut $R$. Pourtant l'enthalpie, à la différence de l'énergie interne, n'est pas ici une fonction de $T$ seulement.

Enfin, pour $n$ moles à $T_i$ dans un volume $V_c$, on obtient l'état initial par simple substitution dans l'équation d'état :

$$\boxed{P_i=\frac{nRT_i}{V_c-nb}}$$

Le dénominateur doit être positif. Quand $nb/V_c$ est négligeable, cette pression tend vers $nRT_i/V_c$ : c'est un contrôle du placement de $n$.

### Q9
> [!INDICATION]
> Pour passer des variables $(T,V_m)$ aux variables $(P,V_m)$, différentier l'équation d'état. Ne pas supposer que l'entropie est constante avant d'avoir précisé la transformation.

#### Solution

Les symboles conservés suggèrent une écriture des différentielles au moyen de $P$ et de $V_m-b$. On dispose de l'identité :

$$R\,\mathrm dT=(V_m-b)\,\mathrm dP+P\,\mathrm dV_m.$$

En multipliant par $C_{V,m}/R$, on trouve la variation d'énergie interne. Puis $T\,\mathrm dS_m=\mathrm dU_m+P\,\mathrm dV_m$ donne :

$$
T\,\mathrm dS_m=\frac{(V_m-b)\,\mathrm dP+\gamma P\,\mathrm dV_m}{\gamma-1}.
$$

La simplification par $T=P(V_m-b)/R$ conduit à la relation générale :

$$\boxed{\mathrm dS_m=C_{V,m}\frac{\mathrm dP}{P}+C_{P,m}\frac{\mathrm dV_m}{V_m-b}}$$

**Application isentropique.** Si $\mathrm dS_m=0$, on divise par $C_{V,m}$ puis on intègre les deux dérivées logarithmiques :

$$\boxed{P(V_m-b)^\gamma=\mathrm{constante}}$$

Cette application est distincte de l'identité qui la précède. Le fragment de Q9 ne précise pas quelle forme finale était attendue.

### Q10
> [!INDICATION]
> Lors d'une expansion, quel est le signe du travail reçu par le gaz ? Écrire ensuite le premier principe pour une étape élémentaire.

> [!INDICATION]
> Remplacer la pression dans l'équation en $\mathrm dT$ pour obtenir des dérivées logarithmiques. Utiliser une seconde fois l'équation d'état pour éliminer $T$.

#### Solution

Fixons la convention de signe : $\delta W$ et $\delta Q$ sont positifs s'ils apportent de l'énergie au gaz. Pour une transformation en équilibre mécanique, $\delta W=-P\,\mathrm dV$. Une expansion donne donc un travail reçu négatif. Si le gaz perd de la chaleur, le rapport $\kappa=\delta Q/\delta W$ est positif, et non négatif.

En interprétant la proportionnalité indiquée comme **locale**, avec un coefficient constant, le premier principe s'écrit :

$$
\begin{aligned}
nC_{V,m}\,\mathrm dT&=\delta Q+\delta W,\\
nC_{V,m}\,\mathrm dT&=-(1+\kappa)P\,\mathrm dV.
\end{aligned}
$$

La substitution $P=nRT/(V-nb)$ permet de séparer les variables. Après intégration à quantité de matière fixée :

$$T(V-nb)^{(1+\kappa)(\gamma-1)}=\mathrm{constante}.$$

Comme $T$ est proportionnelle à $P(V-nb)$, on obtient une puissance supplémentaire du volume disponible. Passer du volume total au volume molaire change uniquement la constante :

$$\boxed{P(V_m-b)^q=\mathrm{constante}}$$

$$\boxed{q=1+(1+\kappa)(\gamma-1)}$$

Deux contrôles sont possibles. Pour $\kappa=0$, on retrouve l'exposant isentropique $\gamma$ de Q9. Pour $\kappa=-1$, le premier principe donne $\mathrm dU_m=0$, donc une isotherme ; la formule donne bien $q=1$.

> [!PIEGE]
> Une proportion entre les **totaux** $Q$ et $W$ sur une unique transformation finie n'impose pas une loi en chaque état intermédiaire. La démonstration utilise la proportion entre échanges élémentaires, ou son équivalent sur tout sous-intervalle.

### Q11
> [!INDICATION]
> Sur une membrane de mesure de pression, dessiner séparément les actions sur les deux faces avant de prendre leur résultante.

#### Solution

Prenons comme application passive une membrane plane fixe d'aire $A$. La force de pression est normale à la membrane. Si la normale positive va du fluide 1 au fluide 2, l'action du premier fluide se projette suivant $+AP_1$ et celle du second suivant $-AP_2$. Pour des pressions uniformes :

$$\boxed{F_n=A(P_1-P_2)}$$

Si les pressions ne sont pas uniformes, c'est leur différence locale qu'il faut intégrer sur la surface. Le contrôle physique est immédiat : pour des pressions égales, la résultante est nulle, même si la pression absolue est élevée des deux côtés. On s'en tient à cette loi de mesure, sans construire une loi de propulsion du projectile.

### Q12
> [!INDICATION]
> Vérifier qu'il reste au moins une grandeur à déterminer ou une hypothèse à justifier avant d'entreprendre un calcul.

#### Solution

Il ne reste ici **que le repère de la question**. La position entre une question de pression et une question mentionnant une abscisse ne suffit pas pour choisir un théorème. En particulier, faire un bilan sur le gaz et faire un bilan sur un solide ne répondraient pas à la même demande. Le libellé original est nécessaire.

### Q13
> [!INDICATION]
> Distinguer la définition géométrique d'une position et les informations qui déterminent une loi horaire.

#### Solution

La figure précédente donne un axe et une abscisse $X(t)$. Une loi horaire ne peut pas se déduire d'un repère. Par exemple, pour un mobile de laboratoire de masse constante, le principe de la dynamique projeté sur l'axe est :

$$M\ddot X=\sum_j F_{j,x}.$$

Pour que ce soit un problème d'évolution déterminé, il faut une loi pour les actions et, en général, une position et une vitesse initiales. Une origine des positions ne tient pas lieu de condition sur la vitesse. Comme **aucun verbe ni aucune relation demandée** n'accompagne le $X(t)$ de Q13 dans l'extrait, on ne peut lui attribuer une solution particulière.

### Q14
> [!INDICATION]
> Dans l'expression partiellement conservée, examiner les dimensions des deux termes additionnés au dénominateur, puis celle du facteur placé devant la racine.

#### Solution

Le quotient $X_0/(\ell+X_0)$ ne peut avoir de sens que si $X_0$ est une longueur. La racine carrée qui le fait intervenir est sans dimension. Le préfacteur transcrit « p1 » a donc la même dimension que $p_s$ : $\mathrm{kg\,m\,s^{-1}}$.

On peut aussi en lire la signification sans reconstituer son indice. Si $X_0>0$ et $q>1$, le terme élevé à la puissance $q-1$ tend vers zéro lorsque $\ell/X_0$ tend vers l'infini. La racine tend alors vers 1 : **le préfacteur est la valeur limite de l'expression**. Cette lecture mathématique ne nécessite pas de calculer des paramètres de tir à partir des caractéristiques du gaz et du projectile.

## Partie III — Magnétostatique et conversion électromécanique

Un champ, une force et une puissance répondent à trois questions différentes. Les symétries peuvent donner la direction du champ sans en donner la norme. Une force dépend du champ extérieur au conducteur étudié. Enfin, dans un bilan de puissance, une partie de l'énergie reçue peut rester stockée dans le champ.

### Q15
> [!INDICATION]
> Quelles translations et rotations laissent un fil indéfini identique à lui-même ? Quel plan de symétrie passe à la fois par le fil et par le point d'observation ?

> [!INDICATION]
> Choisir pour le théorème d'Ampère un contour sur lequel la composante tangentielle du champ est constante.

#### Solution

Le fil est porté par $Oz$. La distribution des courants ne change ni par translation suivant $z$ ni par rotation autour de $Oz$. En coordonnées cylindriques, c'est donc seulement de $r$ que peuvent dépendre les composantes du champ.

Le plan contenant $Oz$ et $M$ est un plan de symétrie des courants. Le champ magnétique est un vecteur axial : sur ce plan, il lui est **perpendiculaire**. On peut donc écrire $\vec B=B_\theta(r)\vec e_\theta$.

Prenons le cercle de rayon $r$ centré sur l'axe dans le plan transverse. À l'extérieur du fil, le courant enlacé est $I$. Avec l'orientation associée à $+z$ :

$$
\begin{aligned}
\oint\vec B\cdot\mathrm d\vec l&=2\pi r B_\theta(r),\\
\oint\vec B\cdot\mathrm d\vec l&=\mu_0I.
\end{aligned}
$$

D'où :

$$\boxed{\vec B(M)=\frac{\mu_0 I}{2\pi r}\vec e_\theta}$$

> [!METHODE]
> Les invariances réduisent les dépendances ; la symétrie fixe la direction ; le théorème d'Ampère fixe la norme. Aucun de ces trois arguments ne remplace les deux autres.

### Q16
> [!INDICATION]
> Pour un enregistrement de mouvement à accélération constante, quelle est la forme du graphe de vitesse ? Que représente l'aire sous ce graphe ?

#### Solution

Pour un mouvement rectiligne depuis le repos, une accélération constante $a$ donne un graphe de vitesse qui est une droite passant par l'origine. L'intégration donne $v(t)=at$. Le déplacement est l'aire du triangle sous cette droite :

$$x(t)-x(0)=\frac12t\,v(t)=\frac12at^2.$$

La durée, la vitesse finale et le déplacement ne sont donc pas trois données indépendantes. Par ailleurs, une quantité de mouvement a pour unité $\mathrm{kg\,m\,s^{-1}}$ : on ne peut pas la placer à la place d'une vitesse dans une relation cinématique. Ces vérifications s'appliquent à un enregistrement de translation ; on ne chiffre pas l'accélération nécessaire au tir spécifié.

### Q17
> [!INDICATION]
> Pour trouver l'action magnétique sur une portion de conducteur, orienter d'abord le courant, puis repérer la direction du champ extérieur.

#### Solution

La force de Laplace sur un élément de conducteur est :

$$\mathrm d\vec F=I\,\mathrm d\vec l\times\vec B_{\rm ext}.$$

Si le segment est droit et si le champ extérieur est uniforme sur toute sa longueur, on peut sortir le champ de l'intégrale. En orientant le vecteur longueur $\vec l$ dans le sens du courant, on obtient :

$$\boxed{\vec F=I\,\vec l\times\vec B_{\rm ext}}$$

Une portion parallèle au champ ne subit pas de force de Laplace ; pour une portion perpendiculaire, la force est orthogonale à la fois au champ et au fil. Ces constats permettent de contrôler un schéma de conducteur d'essai sans déduire de champ requis pour un lancement.

### Q18
> [!INDICATION]
> Une symétrie de distances renseigne sur des normes. Quelle information supplémentaire faut-il pour additionner deux champs ?

#### Solution

Dans le vide, la magnétostatique est linéaire : **le champ total est la somme des champs vectoriels des sources**. Même pour deux fils idéalisés donnant chacun un champ de même norme en $M$, la somme n'est pas nécessairement le double de cette norme. Le sens de chaque contribution se repère à partir du courant correspondant, comme à Q15.

Il faut également distinguer le champ calculé au point $M$ et le champ extérieur qui intervient dans l'action sur un conducteur. Ces principes sont les éléments de magnétostatique transposables de la question ; la déduction d'une intensité de courant pour le tir n'est pas effectuée.

### Q19
> [!INDICATION]
> Distinguer une puissance instantanée d'une énergie cumulée. Le rapport étudié compare-t-il des énergies prises sur le même intervalle ?

#### Solution

En convention récepteur, une résistance positive absorbe la puissance $u_R i=Ri^2$. Si le courant ou la résistance varie, l'énergie dissipée s'obtient par intégration :

$$\boxed{E_J=\int_{t_1}^{t_2}R(t)i(t)^2\,\mathrm dt}$$

La formule $Ri^2(t_2-t_1)$ n'est valable que lorsque le produit $Ri^2$ est constant. Par ailleurs, le rendement global d'un convertisseur est un rapport **énergie utile sur énergie reçue**. Un rapport d'énergie utile à la seule énergie perdue ne serait pas ce rendement.

L'expression lisible $\eta=R_u/R$ permet au moins de conclure que $R_u$ est homogène à des ohms. Cette conclusion dimensionnelle ne fournit pas une résistance de fonctionnement du lanceur, qui n'est pas calculée ici.

### Q20
> [!INDICATION]
> Séparer ce que représente le schéma électrique de ce que demanderait, en plus, un énoncé sur les hypothèses de modélisation.

#### Solution

Le dessin permet de reconnaître une source et des dipôles résistif et inductif disposés sur une même branche. Dans un modèle à éléments localisés, ils sont donc parcourus par la même intensité. Une telle lecture ne dit pas ce qui est demandé : justification d'une approximation, choix d'orientation et interprétation d'un composant seraient des questions distinctes. **Le libellé de Q20 ne peut pas être rétabli.**

### Q21
> [!INDICATION]
> Quelle grandeur doit être dérivée pour exprimer une tension inductive ? Distinguer la tension en convention récepteur de la force électromotrice d'induction.

#### Solution

Dans un circuit série, notons $\lambda$ le flux lié à la bobine. La force électromotrice d'induction est $-\mathrm d\lambda/\mathrm dt$, ce qui correspond à une **chute de tension** $+\mathrm d\lambda/\mathrm dt$ en convention récepteur. La loi de maille s'écrit donc :

$$E_0=R(t)i(t)+\frac{\mathrm d\lambda}{\mathrm dt}.$$

Dans une inductance linéaire, $\lambda=L(t)i(t)$. La dérivation porte sur tout le produit, même si la valeur instantanée de $L$ est connue :

$$\boxed{u_L=L(t)\frac{\mathrm di}{\mathrm dt}+i(t)\frac{\mathrm dL}{\mathrm dt}}$$

Une vérification consiste à considérer une bobine fixe d'inductance constante : le second terme s'annule et on retrouve l'équation du circuit série $RL$ ordinaire. Inversement, un courant constant ne garantit pas une tension inductive nulle si le flux lié varie.

### Q22
> [!INDICATION]
> Avant d'interpréter une puissance comme un travail mécanique, inventorier les formes d'énergie qui peuvent varier dans le convertisseur.

#### Solution

Une bobine linéaire peut emmagasiner l'énergie $E_B=Li^2/2$. Le facteur $1/2$ se vérifie, à inductance fixée, en intégrant $Li\,\mathrm di$ entre le courant nul et le courant final.

Dans un convertisseur, le générateur peut à la fois alimenter les pertes Joule, faire varier l'énergie du champ et fournir une puissance mécanique :

$$\boxed{E_0i=Ri^2+\frac{\mathrm dE_B}{\mathrm dt}+\mathcal P_{\rm mec}}$$

Le signe ci-dessus compte positivement la puissance mécanique **fournie par** le convertisseur. La distinction décisive est celle entre puissance inductive reçue $i\,\mathrm d\lambda/\mathrm dt$ et dérivée de l'énergie stockée : elles coïncident pour une inductance fixe idéale, pas en général pour un convertisseur. On ne développe pas le calcul de force du lanceur. Le fragment imprimé de Q22 ne suffit d'ailleurs pas à vérifier la normalisation de sa formule.

### Q23
> [!INDICATION]
> Pour un échantillon conducteur homogène, relier tension et champ électrique, puis intensité et densité de courant. Vérifier l'unité du coefficient d'une loi de résistance proportionnelle à une longueur.

#### Solution

Considérons un fil conducteur uniforme, de longueur $s$, de section $A$ et de conductivité $\sigma$. Loin des extrémités, la densité de courant vaut $j=i/A$. Par la loi d'Ohm locale, le champ longitudinal vaut $j/\sigma$. En intégrant sur la longueur :

$$
\begin{aligned}
u&=\frac{s}{\sigma A}i,\\
R_{\rm fil}&=\frac{s}{\sigma A}.
\end{aligned}
$$

Une résistance proportionnelle à la longueur est donc cohérente avec une section et un matériau constants. Des résistances de contact non négligeables ajouteraient une contribution qui ne suit pas forcément cette loi. Dans la relation imprimée $R(X)=\rho X$, il s'agit d'une **résistance linéique** :

$$\boxed{[\rho]=\Omega\,\mathrm{m^{-1}}}$$

> [!PIEGE]
> La résistivité du matériau est $1/\sigma$, en $\Omega\,\mathrm m$. La résistance linéique dépend aussi de la section. La même lettre grecque peut désigner l'une ou l'autre : c'est la relation de définition qui tranche.

### Q24
> [!INDICATION]
> Pour déterminer la direction d'un champ dans un plan, vérifier la symétrie de la distribution des courants, pas seulement celle des pièces conductrices.

> [!INDICATION]
> Si l'on raisonne sur une énergie magnétique, de quelle information spatiale a-t-on besoin en plus de la valeur du champ en un point ?

#### Solution

Les plans de symétrie des **courants orientés** donnent des contraintes sur $\vec B$, comme en Q15. Une fois la distribution du champ connue, l'énergie dans le vide est :

$$E_B=\int\frac{B^2}{2\mu_0}\,\mathrm dV.$$

Un champ donné en un point du plan $z=0$ ne suffit donc pas, à lui seul, à calculer une inductance. Remplacer l'intégrale par une densité multipliée par un volume demanderait de justifier une approximation de champ uniforme dans ce volume.

Deux vérifications restent possibles sur les fragments : $\mu_0 I/h$ a la dimension d'un champ magnétique, tandis qu'une variation d'inductance par unité de longueur s'exprime en $\mathrm{H\,m^{-1}}$. **Les dimensions ne déterminent ni le sens du champ ni le coefficient géométrique.** La construction du gradient d'inductance du lanceur n'est pas détaillée.

### Q25
> [!INDICATION]
> Commencer par l'homogénéité de la première équation. Dans la seconde, reconnaître une dérivation de produit avant d'interpréter le coefficient temporel.

#### Solution

La première équation imprimée relie une accélération à un carré d'intensité. Les unités suffisent pour conclure :

$$\boxed{[\alpha]=\mathrm{m\,s^{-2}\,A^{-2}}}$$

La combinaison différentielle visible dans la parenthèse vérifie l'identité :

$$I\frac{\mathrm dX}{\mathrm dt}+X\frac{\mathrm dI}{\mathrm dt}
=\frac{\mathrm d(XI)}{\mathrm dt}.$$

Le produit $XI$ a pour unité $\mathrm{m\,A}$ ; sa dérivée s'exprime en $\mathrm{m\,A\,s^{-1}}$. Il faut donc que **$\tau$ ait la dimension d'un temps** pour que l'addition figurant dans la question soit possible.

Pour interpréter une telle durée, considérons abstraitement une grandeur $y$ qui obéit à $y+\tau\dot y=c$, avec $c$ constant et $\tau>0$. C'est l'écart $y-c$ qui décroît exponentiellement : au bout d'une durée $\tau$, il est divisé par $\mathrm e$. Cette interprétation de premier ordre ne suppose pas connue la valeur du membre droit effacé du sujet et ne donne pas les paramètres d'un système de tir.

## Bilan

Trois vérifications résument les méthodes du sujet :

1. **Nommer les états comparés.** Dans le jet libre, $P=P_0$ est compatible avec une puissance cinétique de plusieurs dizaines de kilowatts. Dans un tube de même section à ses deux extrémités, une forte chute de pression n'est pas expliquée par un gain de vitesse : il faut examiner les pertes.
2. **Nommer la contrainte avant de dériver.** Le coefficient de $\mathrm dV_m$ dans $\mathrm dU_m$ s'annule parce que $U_m=U_m(T)$. Celui de $\mathrm dP$ dans $\mathrm dH_m$ ne s'annule pas : il cesse de contribuer *sur une isobare*. C'est ce qui permet de calculer correctement les deux capacités.
3. **Suivre l'énergie autant que le courant.** La maille fait intervenir la dérivée du flux lié. Le bilan énergétique fait intervenir la dérivée de l'énergie du champ. Confondre les deux ferait disparaître un échange de puissance.

Pour retravailler l'épreuve, les exercices les plus directement transposables sont un bilan hydraulique entre réservoir et conduite, une détente polytropique avec convention de signe imposée, et le bilan de puissance d'une inductance variable passive.
