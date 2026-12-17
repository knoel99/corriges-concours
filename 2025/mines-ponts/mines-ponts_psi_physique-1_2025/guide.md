# Mines-Ponts PSI — Physique 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b10e535fb1a587a05d1fd4d3de557bac05f48000#diff-5d7e00ab1a63feefd4e3041333de7b8d63ef6a74abf405dcf661451704910fcf) |

## Présentation du sujet

Trois modèles se succèdent dans cette épreuve de **3 heures sans calculatrice**. Dans le premier, il faut passer de la trajectoire d'une particule d'eau à des grandeurs d'écoulement permanent : section, débit, perte de charge et puissance. Le deuxième part d'une expression de l'entropie molaire : la difficulté est de ne pas attribuer au gaz à covolume toutes les propriétés du gaz parfait. Le troisième demande de passer des symétries d'un courant à la description énergétique d'un circuit.

**Pour organiser la recherche**, Q1, Q3, Q7–Q8 et Q15 ont des points de départ indépendants et bien identifiables. Il est préférable d'obtenir leurs expressions littérales avant de consacrer du temps à un abaque ou à une application numérique. Pour les bilans, quelques secondes investies dans le choix des deux sections d'écoulement, du signe du travail ou de la convention de tension évitent de reprendre tout le calcul.

L'épreuve comporte **25 questions**. Les réponses aux Q11, Q13, Q14, Q16 à Q19 et Q22 à Q25 se limitent aux lois physiques et à l'analyse des équations. Les calculs de dimensionnement et de performance des armes restent hors du corrigé.

## Partie I — Canon à eau

La première décision concerne le système étudié. Pour la portée, on suit **une particule**. Pour le débit et la puissance, on considère au contraire **de l'eau qui traverse une section fixe**. La même vitesse intervient dans ces deux descriptions, mais les bilans ne sont pas les mêmes.

### Q1
> [!INDICATION]
> Éliminer le temps entre les deux coordonnées. Quelle est la condition sur la coordonnée verticale à l'instant où la particule atteint la portée indiquée ?

> [!INDICATION]
> Une fois la vitesse obtenue, convertir le débit en unités SI. La section se déduit du volume qui la traverse en une seconde.

#### Solution

Prenons $O$ pour origine et $z$ vertical ascendant. Notons $\theta$ l'angle que fait la vitesse initiale avec l'horizontale. Dans le modèle sans frottement de l'air, l'accélération d'une particule d'eau vaut $-g\vec e_z$. On intègre en tenant compte des deux composantes de la vitesse initiale.

$$
\begin{aligned}
x(t)&=v_0\cos\theta\,t,\\
z(t)&=v_0\sin\theta\,t-\tfrac12gt^2.
\end{aligned}
$$

En éliminant $t$ pour $\cos\theta\ne0$, on obtient l'équation d'une **parabole** concave vers le bas.

$$z(x)=x\tan\theta-\frac{g x^2}{2v_0^2\cos^2\theta}.$$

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
> À l'intérieur du jet, comparer l'accélération trouvée en Q1 à celle que produirait le poids seul. Que reste-t-il pour la résultante des forces de pression ?

> [!INDICATION]
> Appliquer Bernoulli entre $O$ et un point de la trajectoire. À quelle altitude la vitesse est-elle minimale ?

#### Solution

La surface du jet est au contact de l'atmosphère sous $P_0$. La tension superficielle étant négligée, il n'y a pas de saut de pression à travers cette interface. Pour étendre ce résultat à l'intérieur, considérons une particule d'eau. Par unité de volume, elle subit son poids et la résultante des forces de pression.

$$\rho_0\vec a=\rho_0\vec g-\vec\nabla P.$$

Or $\vec a=\vec g$ d'après Q1. Le gradient de pression est donc nul et **tout le jet est à la pression $P_0=1{,}0\ \mathrm{bar}$**.

Le jet est supposé permanent, parfait, homogène et incompressible. Sa courbure n'empêche pas d'appliquer le théorème de Bernoulli le long d'une ligne de courant. Entre $O$ et un point à l'altitude $z$, on a

$$P_0+\tfrac12\rho_0v_0^2=P_0+\tfrac12\rho_0v^2+\rho_0gz.$$

Ainsi $v^2=v_0^2-2gz$ est minimal au sommet de la parabole. La composante verticale s'y annule, mais la composante horizontale garde sa valeur initiale.

$$\boxed{v_{\min}=v_0\cos45^\circ=\frac{v_0}{\sqrt2}\simeq27\ \mathrm{m\,s^{-1}}.}$$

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
> Se placer à l'abscisse de Q3 sur la figure 3. Entre quelles courbes se trouve chacune des deux rugosités relatives ?

#### Solution

Avec $d\simeq58\ \mathrm{mm}$, les valeurs $\varepsilon=0{,}1\ \mathrm{mm}$ et $\varepsilon=1{,}0\ \mathrm{mm}$ donnent :

$$
\begin{aligned}
(\varepsilon/d)_{\min}&\simeq1{,}7\times10^{-3},\\
(\varepsilon/d)_{\max}&\simeq1{,}7\times10^{-2}.
\end{aligned}
$$

On se place à l'abscisse trouvée à Q3. On remonte jusqu'à chacune des deux courbes de rugosité, puis on lit les ordonnées $\xi_{\min}$ et $\xi_{\max}$, en interpolant si nécessaire. Le fait de connaître $\mathrm{Re}$ ne dispense pas de choisir une courbe.

Pour la rugosité minimale, les courbes voisines portent les valeurs $0{,}001$ et $0{,}002$. Pour la rugosité maximale, ce sont $0{,}015$ et $0{,}020$. Les lectures approchées sur l'axe de gauche sont

$$
\begin{aligned}
\xi_{\min}&\simeq 0{,}023,\\
\xi_{\max}&\simeq 0{,}046.
\end{aligned}
$$

La pression dynamique vaut environ $7{,}2\times10^5\ \mathrm{Pa}$. On applique la loi de Darcy-Weisbach avec $\ell=1{,}0\ \mathrm m$ et $d\simeq0{,}058\ \mathrm m$.

$$\Delta P=\xi\,\frac{\ell}{d}\frac{\rho_0v_0^2}{2}.$$

Avec $v_0\simeq38\ \mathrm{m\,s^{-1}}$, on trouve

$$
\begin{aligned}
\Delta P_{\min}&\simeq 2{,}9\ \mathrm{bar},\\
\Delta P_{\max}&\simeq 5{,}7\ \mathrm{bar}.
\end{aligned}
$$

Les pertes sont de plusieurs bars. Elles doublent environ lorsque la rugosité est multipliée par dix. Ici les courbes sont presque horizontales, signe que la rugosité relative joue un rôle prépondérant.

> [!PIEGE]
> Les $5{,}0\ \mathrm{bar}$ indiqués dans la suite sont bien dans cet intervalle. On en déduirait $\xi\simeq0{,}040$, mais ce contrôle ne remplace pas les deux lectures de l'abaque.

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

Entre le réservoir et l'entrée du tube, les frottements dans la pompe sont négligés. L'eau est prélevée au repos sous $P_0$ et livrée à la même altitude avec la vitesse $v_0$ et la pression $P_e$. La puissance fournie par la pompe est donc

$$\boxed{\mathcal P_{\rm hyd}=D_v\left(P_e-P_0+\tfrac12\rho_0v_0^2\right)}$$

À la sortie du tube, le jet est à la pression atmosphérique et sa vitesse est toujours $v_0$. Sa puissance cinétique vaut $\mathcal P_{\rm jet}=\rho_0D_vv_0^2/2$. Il ne faut pas ajouter une seconde fois à $\mathcal P_{\rm hyd}$ une perte aval déjà compensée par $P_e-P_0$.

Le rendement propulsif compare cette puissance cinétique à la puissance fournie par la pompe. Le débit se simplifie dans le quotient.

$$
\boxed{\begin{aligned}
k&=\frac{\mathcal P_{\rm jet}}{\mathcal P_{\rm hyd}}\\
 &=\frac{\rho_0v_0^2/2}{P_e-P_0+\rho_0v_0^2/2}.
\end{aligned}}
$$

### Q6
> [!INDICATION]
> Calculer séparément les contributions de pression et de vitesse. Vérifier le sens d'un rapport avant de l'exprimer en pourcentage.

#### Solution

Avec les pressions absolues $P_e=6{,}0\ \mathrm{bar}$ et $P_0=1{,}0\ \mathrm{bar}$, la différence est $5{,}0\times10^5\ \mathrm{Pa}$. Le débit massique est $\rho_0D_v=1{,}0\times10^2\ \mathrm{kg\,s^{-1}}$. Avec la vitesse arrondie du sujet, on obtient

$$
\begin{aligned}
\mathcal P_{\rm pression}&=(P_e-P_0)D_v\simeq 5{,}0\times10^4\ \mathrm W,\\
\mathcal P_{\rm jet}&=\tfrac12\rho_0D_vv_0^2\simeq72\ \mathrm{kW},\\
\mathcal P_{\rm hyd}&=\mathcal P_{\rm pression}+\mathcal P_{\rm jet}\simeq1{,}2\times10^2\ \mathrm{kW}.
\end{aligned}
$$

Dans ce bilan, la fraction qui se retrouve comme puissance cinétique du jet vaut :

$$\boxed{k\simeq\frac{72}{50+72}\simeq0{,}59.}$$

Environ $59\,\%$ de la puissance se retrouve dans l'énergie cinétique du jet. Les $41\,\%$ restants compensent essentiellement les pertes de charge. Ce rendement propulsif se distingue du rendement propre de la pompe, qui ferait intervenir la puissance absorbée par son moteur.

## Partie II — Canon à propulsion chimique

Le point de départ est l'identité thermodynamique. Après l'étude des fonctions d'état (Q7 et Q8), on compare deux lois de détente (Q9 et Q10) et on examine la dépendance de la force de pression en position.

## II.A — Le modèle des gaz de Joule

### Q7
> [!INDICATION]
> Différencier le logarithme sans chercher d'abord à nommer le gaz. Quelles sont les deux variables indépendantes choisies pour l'entropie ?

> [!INDICATION]
> Comparer le coefficient de la variation de volume dans l'identité thermodynamique à ce qu'autorise une énergie interne fonction de la seule température.

#### Solution

Notons $\gamma$ le paramètre supérieur à 1 de l'exposant. Les constantes de référence du logarithme sont sans effet dans une différentielle. De l'expression (3) on tire

$$\mathrm dS_m=\frac{R}{\gamma-1}\frac{\mathrm dT}{T}+R\frac{\mathrm dV_m}{V_m-b}.$$

Reportons cette expression dans $\mathrm dU_m=T\,\mathrm dS_m-P\,\mathrm dV_m$ :

$$\mathrm dU_m=\frac{R}{\gamma-1}\,\mathrm dT+\left(\frac{RT}{V_m-b}-P\right)\mathrm dV_m.$$

Il ne s'agit pas de supposer une transformation à volume constant. C'est plus fort : puisque $U_m$ ne dépend que de $T$, **le coefficient de $\mathrm dV_m$ doit être nul pour tout état admissible**. On obtient à la fois la loi calorique et l'équation d'état :

$$\boxed{U_m(T)=U_m(T_*)+\frac{R}{\gamma-1}(T-T_*)}$$

$$\boxed{P(V_m-b)=RT}$$

Le volume molaire étant $V/n$, l'équation extensive est $P(V-nb)=nRT$. Le volume exclu pour $n$ moles est $nb$. À faible densité, $b/V_m$ devient négligeable et l'on retrouve la loi des gaz parfaits, ce qui identifie $R$.

Pour que cette loi soit exacte à tout volume, il faut prendre la limite **$b=0$**. Il reste à traduire le caractère **monoatomique**. L'énergie interne molaire d'un tel gaz parfait vaut $3RT/2$ à une constante près. La comparaison des pentes donne

$$
\begin{aligned}
\frac{R}{\gamma-1}&=\frac32R,\\
\gamma&=\frac53.
\end{aligned}
$$

Dans la suite, on conserve le covolume $b>0$ et une valeur quelconque de $\gamma>1$.

> [!PIEGE]
> L'intégration de la loi calorique laisse une constante. L'équation d'état ne fixe pas le zéro de l'énergie interne.

### Q8
> [!INDICATION]
> Revenir aux définitions des capacités thermiques. Pour celle à pression constante, exprimer l'enthalpie avant de dériver.

#### Solution

Par définition, $C_{V,m}=(\partial U_m/\partial T)_{V_m}$. La fonction de Q7 étant affine en $T$, la dérivation est immédiate :

$$\boxed{C_{V,m}=\frac{R}{\gamma-1}}$$

La définition à pression constante est $C_{P,m}=(\partial H_m/\partial T)_P$, avec $H_m=U_m+PV_m$. L'équation d'état fournit $PV_m=RT+bP$, si bien que

$$\mathrm dH_m=(C_{V,m}+R)\,\mathrm dT+b\,\mathrm dP.$$

C'est **à pression fixée** que le second terme disparaît. Par conséquent :

$$\boxed{C_{P,m}=\frac{\gamma R}{\gamma-1}}$$

Les deux capacités sont constantes, positives et indépendantes de $b$. On retrouve la relation de Mayer $C_{P,m}-C_{V,m}=R$ et le rapport $C_{P,m}/C_{V,m}=\gamma$. Pourtant l'enthalpie, à la différence de l'énergie interne, n'est pas ici une fonction de $T$ seulement.

Enfin, pour $n$ moles à $T_i$ dans un volume $V_c$, on obtient l'état initial par simple substitution dans l'équation d'état :

$$\boxed{P_i=\frac{nRT_i}{V_c-nb}}$$

Le dénominateur doit être positif. Quand $nb/V_c$ est négligeable, cette pression tend vers $nRT_i/V_c$ : c'est un contrôle du placement de $n$.

### Q9
> [!INDICATION]
> Faire le bilan d'entropie de la détente. Pour passer de $(T,V_m)$ à $(P,V_m)$, différencier l'équation d'état.

#### Solution

La détente est adiabatique, donc l'entropie échangée est nulle. Elle est aussi réversible, donc l'entropie créée est nulle. Le second principe donne ainsi $\mathrm dS_m=0$.

Pour exprimer cette contrainte dans les variables demandées, différentions l'équation d'état de Q7.

$$R\,\mathrm dT=(V_m-b)\,\mathrm dP+P\,\mathrm dV_m.$$

En multipliant par $C_{V,m}/R$, on trouve la variation d'énergie interne. Puis $T\,\mathrm dS_m=\mathrm dU_m+P\,\mathrm dV_m$ donne :

$$
T\,\mathrm dS_m=\frac{(V_m-b)\,\mathrm dP+\gamma P\,\mathrm dV_m}{\gamma-1}.
$$

La simplification par $T=P(V_m-b)/R$ conduit à la relation générale :

$$\boxed{\mathrm dS_m=C_{V,m}\frac{\mathrm dP}{P}+C_{P,m}\frac{\mathrm dV_m}{V_m-b}}$$

Pour cette **détente isentropique**, on annule le membre de droite, on divise par $C_{V,m}$ puis on intègre les deux dérivées logarithmiques en utilisant $C_{P,m}/C_{V,m}=\gamma$.

$$\boxed{P(V_m-b)^\gamma=\mathrm{constante}}$$

On retrouve la loi de Laplace du gaz parfait dans la limite $b=0$.

### Q10
> [!INDICATION]
> Lors d'une expansion, quel est le signe du travail reçu par le gaz ? Écrire ensuite le premier principe pour une étape élémentaire.

> [!INDICATION]
> Remplacer la pression dans l'équation en $\mathrm dT$ pour obtenir des dérivées logarithmiques. Utiliser une seconde fois l'équation d'état pour éliminer $T$.

#### Solution

Les échanges $\delta W$ et $\delta Q$ sont positifs s'ils apportent de l'énergie au gaz. Pour la détente intérieurement réversible, $\delta W=-P\,\mathrm dV<0$. Le gaz est initialement très chaud et les parois sont vraisemblablement plus froides. On s'attend donc à une perte thermique, $\delta Q<0$, d'où **$\kappa=\delta Q/\delta W>0$**.

Avec la relation locale $\delta Q=\kappa\,\delta W$ et un coefficient constant, le premier principe s'écrit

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
> Dessiner séparément les actions de pression sur les deux faces. Quelle est la pression du côté du vide ?

#### Solution

La force de pression est normale à la surface d'aire $A$. Si la normale positive va du fluide 1 au fluide 2, l'action du premier fluide se projette suivant $+AP_1$ et celle du second suivant $-AP_2$. Pour des pressions uniformes, on obtient

$$\boxed{F_n=A(P_1-P_2)}$$

Si les pressions ne sont pas uniformes, c'est leur différence locale qu'il faut intégrer sur la surface. Pour des pressions égales, la résultante est nulle, même si la pression absolue est élevée des deux côtés.

Ici la seconde face donne sur le vide, donc $P_2=0$. À état initial fixé, la loi obtenue en Q10 associe une seule pression à chaque volume. Le volume étant une fonction de $X$, la force $F_p$ dépend du temps seulement par l'intermédiaire de la position.

### Q12
> [!INDICATION]
> Pour une force à une dimension, chercher une primitive par rapport à la position. Que devient le travail sur un trajet fermé ?

#### Solution

**La force est conservative dans le modèle de la question.** D'après Q11, la valeur de $F_p$ à une position donnée ne dépend ni de l'instant ni de la vitesse. Sur l'intervalle étudié, on peut donc définir

$$E_p(X)=-\int_0^X F_p(u)\,\mathrm du.$$

En dérivant, on retrouve $F_p(X)=-\mathrm dE_p/\mathrm dX$. Entre deux positions $X_A$ et $X_B$, le travail vaut $E_p(X_A)-E_p(X_B)$, quel que soit le trajet. Il est donc nul pour un aller-retour.

> [!PIEGE]
> L'existence d'un potentiel tient ici à la loi de pression imposée pour un état initial fixé. Si la pression à volume donné dépendait de l'histoire thermique du gaz, l'argument ne s'appliquerait plus.

## II.B — Balistique intérieure

### Q13
> [!INDICATION]
> Isoler le mobile et projeter les forces sur l'axe. Que devient la réaction normale dans cette projection ?

#### Solution

Dans le référentiel terrestre supposé galiléen, le mobile de masse constante est en translation. Sur l'axe du mouvement, le principe fondamental de la dynamique donne

$$M\ddot X=\sum_j F_{j,x}.$$

Le poids et les frottements sont négligés. La réaction normale est perpendiculaire à l'axe et sa projection est nulle. Il reste la force de pression, dont la dépendance en position a été établie en Q11.

$$\boxed{M\ddot X(t)=F_p\bigl(X(t)\bigr).}$$

C'est une équation du second ordre. L'origine est choisie telle que $X(0)=0$ et le départ au repos donne $\dot X(0)=0$.

### Q14
> [!INDICATION]
> Dans la relation donnée, examiner les dimensions des termes additionnés au dénominateur. Étudier ensuite la limite de la racine quand $\ell/X_0$ devient très grand.

#### Solution

Le quotient $X_0/(\ell+X_0)$ ne peut avoir de sens que si $X_0$ est une longueur. La racine carrée qui le fait intervenir est sans dimension. Le préfacteur $p_\infty$ a donc la même unité que $p_s$, soit $\mathrm{kg\,m\,s^{-1}}$.

D'après Q10, $\kappa>0$ et $\gamma>1$ entraînent $q>1$. Pour $X_0>0$, le quotient tend vers zéro lorsque $\ell/X_0$ tend vers l'infini. L'exposant $q-1$ étant positif, la racine tend vers 1.

$$\boxed{\lim_{\ell\to+\infty}p_s=p_\infty.}$$

Pour toute longueur finie strictement positive, le quotient est compris strictement entre 0 et 1. La limite est donc une borne supérieure, jamais atteinte à longueur finie.

## Partie III — Canon électromagnétique

Un champ, une force et une puissance répondent à trois questions différentes. Les symétries peuvent donner la direction du champ sans en donner la norme. Une force dépend du champ extérieur au conducteur étudié. Enfin, dans un bilan de puissance, une partie de l'énergie reçue peut rester stockée dans le champ.

## III.A — Ordres de grandeur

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

La durée, la vitesse finale et le déplacement ne sont donc pas trois données indépendantes. Pour un déplacement $\ell$ depuis le repos, on résout $\ell=a(\Delta t)^2/2$ en gardant la racine positive.

$$\boxed{\Delta t=\sqrt{\frac{2\ell}{a}}.}$$

Si l'axe est incliné de $\theta$ sur l'horizontale, le poids se projette selon $-mg\sin\theta$. En valeur absolue, son importance relative est bornée par

$$\frac{mg|\sin\theta|}{ma}\leq\frac{g}{a}.$$

Le critère $g\ll a$ suffit donc pour négliger le poids, même si le mouvement n'est pas horizontal.

> [!PIEGE]
> Une quantité de mouvement a pour unité $\mathrm{kg\,m\,s^{-1}}$. Elle ne peut pas remplacer une vitesse dans une relation cinématique.

### Q17
> [!INDICATION]
> Pour trouver l'action magnétique sur une portion de conducteur, orienter d'abord le courant, puis repérer la direction du champ extérieur.

#### Solution

La force de Laplace sur un élément de conducteur est :

$$\mathrm d\vec F=I\,\mathrm d\vec l\times\vec B_{\rm ext}.$$

Si le segment est droit et si le champ extérieur est uniforme sur toute sa longueur, on peut sortir le champ de l'intégrale. En orientant le vecteur longueur $\vec l$ dans le sens du courant, on obtient :

$$\boxed{\vec F=I\,\vec l\times\vec B_{\rm ext}}$$

Le produit vectoriel fait intervenir le sinus de l'angle entre le fil et le champ. Une portion parallèle au champ ne subit pas de force de Laplace. À normes fixées, la force est maximale pour une portion perpendiculaire au champ et elle est alors orthogonale à la fois au champ et au fil.

### Q18
> [!INDICATION]
> Comparer l'hypothèse de la question avec celle de Q15. Combien de fils comporte le modèle indiqué ?

#### Solution

La Q18 assimile le champ à celui d'**un seul fil infini**, comme en Q15. En magnétostatique, les champs de plusieurs sources s'ajoutent vectoriellement, mais le recours à deux contributions distinctes changerait ici l'hypothèse de départ.

### Q19
> [!INDICATION]
> Distinguer une puissance instantanée d'une énergie cumulée. Le rapport étudié compare-t-il des énergies prises sur le même intervalle ?

#### Solution

En convention récepteur, une résistance positive absorbe la puissance $u_R I=RI^2$. Si le courant ou la résistance varie, l'énergie dissipée s'obtient par intégration.

$$\boxed{E_J=\int_{t_1}^{t_2}R(t)I(t)^2\,\mathrm dt}$$

La formule $RI^2(t_2-t_1)$ s'applique directement lorsque le produit $RI^2$ est constant. Par ailleurs, le rendement global d'un convertisseur est le rapport de **l'énergie utile à l'énergie reçue**. Un rapport d'énergie utile à la seule énergie perdue ne serait pas ce rendement.

À intensité constante, introduisons $R_u$ comme l'énergie cinétique $E_c$ divisée par $I^2\Delta t$. Cette grandeur s'exprime en ohms, puisque $\mathrm{J}/(\mathrm{A}^2\,\mathrm s)=\Omega$. Si la dépense électrique totale est modélisée par $RI^2\Delta t$, la définition du rendement donne

$$\eta=\frac{E_c}{RI^2\Delta t}=\frac{R_u}{R}.$$

Si $R$ désigne uniquement la résistance ohmique, $RI^2\Delta t$ ne représente que les pertes Joule. Le quotient demandé est alors une approximation qui suppose ces pertes prépondérantes devant l'énergie utile et la variation d'énergie stockée.

Avec la valeur $R_u\simeq10^{-7}\ \Omega$ donnée par l'énoncé, le rendement est très faible dès que $R$ est grand devant cette valeur. On ne peut pas donner un rendement numérique sans connaître $R$.

## III.B — Modélisation

### Q20
> [!INDICATION]
> De quoi dépend le flux d'un champ magnétique à travers une surface ? Sur la figure 7, repérer ce qui peut varier au cours du temps.

#### Solution

Orientons le circuit dans le sens choisi pour le courant. La règle de la main droite définit alors la normale positive à la surface $S(t)$ délimitée par le circuit. Le flux est

$$\Phi(t)=\iint_{S(t)}\vec B(M,t)\cdot\mathrm d\vec S.$$

La loi de Faraday donne la force électromotrice induite dans le sens choisi.

$$\boxed{\mathcal E_{\rm ind}=-\frac{\mathrm d\Phi}{\mathrm dt}.}$$

Dans le cas de Neumann, le contour est fixe et le champ varie. Dans celui de Lorentz, le contour se déplace ou se déforme dans un champ stationnaire. **Les deux effets coexistent sur la figure 7**. La surface varie avec $X(t)$ et le champ propre varie avec $I(t)$. Une seule loi de Faraday prend en compte les deux variations.

### Q21
> [!INDICATION]
> Quelle grandeur doit être dérivée pour exprimer une tension inductive ? Distinguer la tension en convention récepteur de la force électromotrice d'induction.

#### Solution

La force électromotrice d'induction est $-\mathrm d\Phi/\mathrm dt$, ce qui correspond à une **chute de tension** $+\mathrm d\Phi/\mathrm dt$ en convention récepteur. La loi de maille s'écrit donc

$$E_0=R(X)I+\frac{\mathrm d\Phi}{\mathrm dt}.$$

Dans le modèle linéaire, le flux propre est $\Phi=L(X(t))I(t)$. La dérivation porte sur tout le produit. Puisque $\dot L=(\mathrm dL/\mathrm dX)\dot X$, il vient

$$\boxed{E_0=R(X)I+L(X)\dot I+I\frac{\mathrm dL}{\mathrm dX}\dot X.}$$

Une vérification consiste à considérer une bobine fixe d'inductance constante. Le dernier terme s'annule et on retrouve l'équation du circuit série $RL$ ordinaire. Inversement, un courant constant ne garantit pas une tension inductive nulle si le flux lié varie.

### Q22
> [!INDICATION]
> Avant d'attribuer une puissance à la conversion mécanique, inventorier les formes d'énergie qui peuvent varier dans le convertisseur.

#### Solution

Une bobine linéaire peut emmagasiner l'énergie $E_B=LI^2/2$. Le facteur $1/2$ se vérifie, à inductance fixée, en intégrant $LI\,\mathrm dI$ entre le courant nul et le courant final.

Dans un convertisseur, le générateur peut à la fois alimenter les pertes Joule, faire varier l'énergie du champ et fournir une puissance mécanique :

$$\boxed{E_0I=RI^2+\frac{\mathrm dE_B}{\mathrm dt}+\mathcal P_{\rm mec}}$$

La puissance mécanique est comptée positivement en sortie. Pour l'isoler, multiplions l'équation de Q21 par $I$ et comparons le résultat à la dérivée de l'énergie stockée.

$$
\begin{aligned}
E_0 I-RI^2&=LI\dot I+I^2\dot L,\\
\frac{\mathrm dE_B}{\mathrm dt}&=LI\dot I+\frac12 I^2\dot L.
\end{aligned}
$$

Les termes en $\dot I$ se compensent, mais la moitié du terme en $\dot L$ sert à faire varier l'énergie du champ. Il reste donc

$$\boxed{\mathcal P_{\rm mec}=\tfrac12 I^2\dot L.}$$

**Le bilan met en évidence une incohérence en Q22.** Pour tester la formule de l'énoncé, multiplions-la par $\dot X$. Comme $\dot L=(\mathrm dL/\mathrm dX)\dot X$, on trouverait $I^2\dot L$, soit le double du résultat précédent. Avec l'inductance propre définie en Q21, il manque un facteur $1/2$ dans la formule imprimée.

> [!PIEGE]
> La puissance inductive $I\,\mathrm d\Phi/\mathrm dt$ et la dérivée de l'énergie magnétique coïncident pour une inductance fixe idéale. Si l'inductance varie, il faut dériver séparément le flux et l'énergie.

### Q23
> [!INDICATION]
> Repérer la portion effectivement parcourue par le courant. Pour un conducteur homogène, relier ensuite la tension au champ électrique et l'intensité à la densité de courant.

#### Solution

La longueur totale $\ell$ est fixe, mais le circuit se referme au niveau du contact mobile. Les portions situées au-delà ne sont pas parcourues par le courant dans ce modèle. La longueur à retenir varie donc avec $X$.

Considérons un fil conducteur uniforme, de longueur $s$, de section $A$ et de conductivité $\gamma$. Loin des extrémités, la densité de courant vaut $j=I/A$. Par la loi d'Ohm locale, le champ longitudinal vaut $j/\gamma$. En intégrant sur la longueur du fil, on obtient

$$
\begin{aligned}
u&=\frac{s}{\gamma A}I,\\
R_{\rm fil}&=\frac{s}{\gamma A}.
\end{aligned}
$$

La section et le matériau étant constants, la résistance est proportionnelle à la longueur parcourue. Les contributions fixes, notamment celles des contacts et des connexions, sont supposées négligeables. On a donc $R(X)=\rho X$, où $\rho$ est une **résistance linéique**.

$$\boxed{[\rho]=\Omega\,\mathrm{m^{-1}}}$$

> [!PIEGE]
> La résistivité du matériau est $1/\gamma$, en $\Omega\,\mathrm m$. La résistance linéique dépend aussi de la section. Ici $\gamma$ désigne la conductivité électrique. Le paramètre de la partie II portait la même lettre et était sans dimension.

### Q24
> [!INDICATION]
> Pour déterminer la direction d'un champ dans un plan, vérifier la symétrie de la distribution des courants, pas seulement celle des pièces conductrices.

> [!INDICATION]
> Comme pour un solénoïde long, envisager un contour rectangulaire avec un côté dans chaque zone. Que faut-il supposer sur le champ extérieur et sur la répartition du courant ?

#### Solution

On suppose la distribution des **courants orientés** symétrique par rapport au plan médian $z=0$. Comme en Q15, le champ est perpendiculaire à ce plan aux points de celui-ci. On néglige les effets de bord et on suppose le champ intérieur uniforme dans la région centrale, y compris sur la hauteur utilisée pour le contour. Comme pour le solénoïde long, on néglige le champ extérieur.

Dans l'approximation des régimes quasi stationnaires, appliquons le théorème d'Ampère à un rectangle qui traverse un seul conducteur. Deux côtés sont parallèles au champ, l'un dans la zone intérieure et l'autre à l'extérieur. On choisit leur longueur $s<h$ de façon à rester loin des bords. Les deux côtés perpendiculaires au champ ont une contribution nulle.

La circulation vaut donc environ $B_0s$. Si la densité de courant est uniforme dans la section, la fraction de courant enlacée est $s/h$. D'où

$$B_0s\simeq\mu_0 I\frac{s}{h}.$$

La longueur arbitraire $s$ se simplifie, et l'on retrouve

$$\boxed{B_0\simeq\frac{\mu_0 I}{h}.}$$

La variation d'inductance par unité de longueur s'exprime en $\mathrm{H\,m^{-1}}$.

> [!PIEGE]
> L'uniformité du champ dans le seul plan médian ne suffit pas à calculer l'énergie magnétique dans tout un volume. L'argument de circulation suppose lui aussi le champ sensiblement uniforme le long du côté intérieur du rectangle.

### Q25
> [!INDICATION]
> Commencer par l'homogénéité de la première équation. Dans la seconde, reconnaître une dérivation de produit avant d'interpréter le coefficient temporel.

#### Solution

La première équation imprimée relie une accélération à un carré d'intensité. Les unités suffisent pour conclure :

$$\boxed{[\alpha]=\mathrm{m\,s^{-2}\,A^{-2}}}$$

Reconnaissons la dérivée d'un produit dans la seconde équation.

$$I\frac{\mathrm dX}{\mathrm dt}+X\frac{\mathrm dI}{\mathrm dt}=\frac{\mathrm d(XI)}{\mathrm dt}.$$

Posons $Y=XI$. Le membre de droite est la constante $\beta$, de même unité que $Y$, soit $\mathrm{m\,A}$. L'équation devient

$$Y+\tau\dot Y=\beta.$$

Comme $\dot Y$ s'exprime en $\mathrm{m\,A\,s^{-1}}$, **$\tau$ a la dimension d'un temps**. En retranchant la solution constante $\beta$, on obtient une équation homogène du premier ordre, d'où

$$Y(t)-\beta=\bigl(Y(0)-\beta\bigr)\mathrm e^{-t/\tau}.$$

Au bout d'une durée $\tau$, l'écart à la valeur limite est divisé par $\mathrm e$. C'est le produit $XI$ qui se relaxe, même si $I$ seul ne suit pas une loi exponentielle.

Lorsque l'inductance et la résistance sont proportionnelles à $X$, leur rapport est constant pour $X>0$. En multipliant la loi de maille de Q21 par $L/R$ et en utilisant $\Phi=LI$, on obtient

$$\Phi+\frac LR\dot\Phi=\frac LR E_0.$$

Puisque $\Phi$ est proportionnel à $Y$, on reconnaît le **temps de relaxation électrique $\tau=L/R$**.

## Bilan

Trois vérifications résument les méthodes du sujet :

1. **Nommer les états comparés.** Dans le jet libre, $P=P_0$ est compatible avec une puissance cinétique de plusieurs dizaines de kilowatts. Dans un tube de même section à ses deux extrémités, une forte chute de pression n'est pas expliquée par un gain de vitesse : il faut examiner les pertes.
2. **Nommer la contrainte avant de dériver.** Le coefficient de $\mathrm dV_m$ dans $\mathrm dU_m$ s'annule parce que $U_m=U_m(T)$. Celui de $\mathrm dP$ dans $\mathrm dH_m$ ne s'annule pas : il cesse de contribuer *sur une isobare*. C'est ce qui permet de calculer correctement les deux capacités.
3. **Suivre l'énergie autant que le courant.** La maille fait intervenir la dérivée du flux lié. Le bilan énergétique fait intervenir la dérivée de l'énergie du champ. Confondre les deux ferait disparaître un échange de puissance.

Pour retravailler l'épreuve, les exercices les plus directement transposables sont un bilan hydraulique entre réservoir et conduite, une détente polytropique avec convention de signe imposée, et le bilan de puissance d'une inductance variable passive.
