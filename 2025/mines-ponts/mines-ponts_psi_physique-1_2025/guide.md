# Mines-Ponts PSI — Physique 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b10e535fb1a587a05d1fd4d3de557bac05f48000#diff-5d7e00ab1a63feefd4e3041333de7b8d63ef6a74abf405dcf661451704910fcf) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1d2f3d743fa31b5d29697028561bede03b6c4295#diff-5d7e00ab1a63feefd4e3041333de7b8d63ef6a74abf405dcf661451704910fcf) |

## Présentation du sujet

Trois modèles se succèdent dans cette épreuve de **3 heures sans calculatrice**. Dans le premier, il faut passer de la trajectoire d'une particule d'eau à des grandeurs d'écoulement permanent : section, débit, perte de charge et puissance. Le deuxième part d'une expression de l'entropie molaire : la difficulté est de ne pas attribuer au gaz à covolume toutes les propriétés du gaz parfait. Le troisième demande de passer des symétries d'un courant à la description énergétique d'un circuit.

**Pour organiser la recherche**, Q1, Q3, Q7–Q8 et Q15 ont des points de départ indépendants et bien identifiables. Il est préférable d'obtenir leurs expressions littérales avant de consacrer du temps à un abaque ou à une application numérique. Pour les bilans, quelques secondes investies dans le choix des deux sections d'écoulement, du signe du travail ou de la convention de tension évitent de reprendre tout le calcul.

L'épreuve comporte **25 questions** : six sur le canon à eau, huit sur le canon à poudre et onze sur le canon électromagnétique. Les trois problèmes sont indépendants.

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

Le point de départ est l'identité thermodynamique. Après l'étude des fonctions d'état (Q7 et Q8), on compare deux lois de détente (Q9 et Q10). On en déduit la poussée sur le projectile (Q11 et Q12), puis son impulsion de sortie par le théorème de l'énergie cinétique (Q13 et Q14).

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
> Dessiner séparément les actions de pression sur les deux faces du culot. Quelle est la pression du côté du vide ?

> [!INDICATION]
> La loi de Q10 porte sur le volume molaire. L'écrire pour les $n$ moles, entre l'instant initial et un instant quelconque.

#### Solution

Le culot est un disque d'aire $\pi a^2$. Du côté de la chambre, les gaz exercent la pression $P$. De l'autre côté, l'extérieur est vide et n'exerce aucune force. La poussée est donc dirigée selon $+\vec e_x$ :

$$F_p=\pi a^2P.$$

Il reste à relier $P$ à la position. La loi de Q10 porte sur le volume molaire. Pour les $n$ moles, $V_m-b=(V-nb)/n$, si bien que le produit $P(V-nb)^q$ garde la valeur qu'il avait à $t=0^+$ :

$$P\,(V-nb)^q=P_i\,(V_c-nb)^q.$$

Avec $V(t)=V_c+\pi a^2X(t)$, on obtient

$$\boxed{F_p(t)=\pi a^2P_i\left(\frac{V_c-nb}{V_c-nb+\pi a^2X(t)}\right)^{q}}$$

À $X=0$, on retrouve $F_p=\pi a^2P_i$. La poussée décroît ensuite, d'autant plus vite que $q$ est grand. Elle ne dépend du temps que par l'intermédiaire de la position $X(t)$.

> [!PIEGE]
> C'est le volume disponible $V-nb$ qui intervient, pas le volume $V$. Oublier le covolume revient à traiter le gaz comme parfait, ce que l'énoncé exclut.

### Q12
> [!INDICATION]
> Pour une force à une dimension, chercher une primitive par rapport à la position. Que devient le travail sur un trajet fermé ?

#### Solution

**Oui, la force est conservative.** D'après Q11, la valeur de $F_p$ à une position donnée ne dépend ni de l'instant ni de la vitesse. Pour un mouvement à une dimension, cela suffit pour définir une énergie potentielle $E_p$ :

$$F_p(X)=-\frac{\mathrm dE_p}{\mathrm dX}.$$

Une primitive de $(V_c-nb+\pi a^2X)^{-q}$ fait apparaître l'exposant $1-q$. Pour $q>1$, en prenant $E_p$ nulle à l'infini :

$$\boxed{E_p(X)=\frac{P_i\,(V_c-nb)^q}{(q-1)\left(V_c-nb+\pi a^2X\right)^{q-1}}}$$

Entre deux positions $X_A$ et $X_B$, le travail de la poussée vaut $E_p(X_A)-E_p(X_B)$ : il ne dépend que de ces positions et s'annule sur un aller-retour.

On peut être tenté de répondre non, puisque le gaz cède de la chaleur aux parois. Mais ce transfert est déjà contenu dans l'exposant $q$. Tant que la pression reste une fonction du seul volume, la poussée reste une fonction de la seule position.

> [!PIEGE]
> L'existence d'un potentiel tient ici à la loi de pression imposée pour un état initial fixé. Si la pression à volume donné dépendait de l'histoire thermique du gaz, l'argument ne s'appliquerait plus.

## II.B — Balistique intérieure

### Q13
> [!INDICATION]
> Isoler le mobile et projeter les forces sur l'axe. Que devient la réaction normale dans cette projection ?

#### Solution

Dans le référentiel terrestre supposé galiléen, le projectile de masse constante $M$ est en translation selon $\vec e_x$. Sur cet axe, le principe fondamental de la dynamique donne

$$M\ddot X=\sum_j F_{j,x}.$$

Le poids et les frottements sont négligés. La réaction du tube est perpendiculaire à l'axe et sa projection est nulle. L'extérieur est vide. Il reste la poussée de Q11 :

$$\boxed{M\ddot X=\pi a^2P_i\left(\frac{V_c-nb}{V_c-nb+\pi a^2X}\right)^{q}}$$

C'est une équation du second ordre, non linéaire : elle n'a pas de solution $X(t)$ simple. Les conditions initiales sont $X(0)=0$ et $\dot X(0)=0$.

### Q14
> [!INDICATION]
> On ne cherche pas $X(t)$, seulement la vitesse à une position donnée. Quelle grandeur fait apparaître la multiplication de l'équation de Q13 par $\dot X$ ?

> [!INDICATION]
> Diviser le numérateur et le dénominateur de la poussée par $\pi a^2$ pour faire apparaître une longueur. Utiliser ensuite l'équation d'état à $t=0^+$ pour éliminer $P_i$.

> [!INDICATION]
> Pour interpréter le préfacteur, étudier la limite de la racine quand $\ell/X_0$ devient très grand. Comparer ensuite l'énergie cinétique correspondante à l'énergie interne initiale du gaz.

#### Solution

Divisons par $\pi a^2$ le numérateur et le dénominateur de la parenthèse de Q13. Il apparaît la longueur

$$X_0=\frac{V_c-nb}{\pi a^2},$$

et l'équation du mouvement devient

$$M\ddot X=\pi a^2P_i\left(\frac{X_0}{X_0+X}\right)^{q}.$$

La force ne dépend que de $X$. On multiplie par $\dot X$ pour faire apparaître la dérivée de l'énergie cinétique, puis on intègre entre le départ ($X=0$, vitesse nulle) et la sortie ($X=\ell$, vitesse $v_s$). C'est le théorème de l'énergie cinétique.

$$
\begin{aligned}
\tfrac12Mv_s^2&=\pi a^2P_iX_0^{\,q}\int_0^\ell\frac{\mathrm dX}{(X_0+X)^q}\\
&=\frac{\pi a^2P_iX_0^{\,q}}{q-1}\left[\frac{1}{X_0^{\,q-1}}-\frac{1}{(\ell+X_0)^{q-1}}\right]\\
&=\frac{\pi a^2P_iX_0}{q-1}\left[1-\left(\frac{X_0}{\ell+X_0}\right)^{q-1}\right].
\end{aligned}
$$

Le préfacteur se simplifie grâce à l'équation d'état à $t=0^+$, écrite en Q8 : $\pi a^2X_0P_i=(V_c-nb)P_i=nRT_i$. En multipliant par $2M$ et en prenant la racine, on obtient l'impulsion $p_s=Mv_s$ sous la forme annoncée :

$$p_s=p_\infty\sqrt{1-\left(\frac{X_0}{\ell+X_0}\right)^{q-1}}$$

avec

$$\boxed{X_0=\frac{V_c-nb}{\pi a^2}}$$

$$\boxed{p_\infty=\sqrt{\frac{2MnRT_i}{q-1}}}$$

$X_0$ est la longueur d'âme dont le volume est égal au volume disponible initial $V_c-nb$.

**Signification de $p_\infty$.** D'après Q10, $q>1$. Le quotient $X_0/(\ell+X_0)$ est compris entre 0 et 1 et tend vers zéro quand $\ell/X_0$ tend vers l'infini. La racine croît donc avec $\ell$ et tend vers 1. Ainsi $p_\infty$ est l'impulsion limite, celle d'un canon infiniment long : c'est une borne supérieure, jamais atteinte à longueur finie.

**Expression de $p_\infty$.** Avec $q-1=(1+\kappa)(\gamma-1)$ et $C_{V,m}=R/(\gamma-1)$, l'énergie cinétique limite s'écrit

$$
\begin{aligned}
\frac{p_\infty^2}{2M}&=\frac{nRT_i}{q-1}\\
&=\frac{nC_{V,m}T_i}{1+\kappa}.
\end{aligned}
$$

Dans une détente illimitée, la température du gaz tend vers zéro : il cède toute son énergie interne d'agitation thermique $nC_{V,m}T_i$. Le premier principe écrit en Q10, $\mathrm dU=(1+\kappa)\,\delta W$, montre que le projectile n'en reçoit que la fraction $1/(1+\kappa)$. Le reste est cédé aux parois. Pour $\kappa=0$, toute cette énergie est convertie.

$p_\infty$ augmente avec la quantité de gaz et avec sa température initiale. Elle ne dépend ni de $a$, ni de $V_c$, ni de $b$ : la géométrie fixe seulement l'échelle de longueur $X_0$, à laquelle il faut comparer $\ell$.

> [!METHODE]
> Quand une force ne dépend que de la position, multiplier l'équation du mouvement par la vitesse donne directement la vitesse en fonction de la position. On évite ainsi de résoudre l'équation en temps.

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
> Pour un mouvement à accélération constante depuis le repos, quelle est la forme du graphe de vitesse ? Que représente l'aire sous ce graphe ?

> [!INDICATION]
> La donnée est une impulsion. La convertir en vitesse de sortie, puis éliminer la durée entre les deux lois horaires.

#### Solution

Le projectile part du repos. Une accélération constante $a$ donne un graphe de vitesse qui est une droite passant par l'origine : $v(t)=at$. Le déplacement est l'aire du triangle sous cette droite :

$$
\begin{aligned}
X(t)&=\tfrac12t\,v(t)\\
&=\tfrac12at^2.
\end{aligned}
$$

La sortie a lieu quand $X(\Delta t)=\ell$. En gardant la racine positive :

$$\boxed{\Delta t=\sqrt{\frac{2\ell}{a}}}$$

La vitesse de sortie vaut alors $v_s=a\,\Delta t=\sqrt{2a\ell}$. Par définition de l'impulsion, $v_s=p_s/m$. On en déduit

$$\boxed{a=\frac{p_s^2}{2m^2\ell}}$$

Pour l'application numérique, la masse se convertit en kilogrammes : $m=0{,}050\ \mathrm{kg}$.

$$
\begin{aligned}
v_s&=\frac{p_s}{m}=2{,}0\times10^2\ \mathrm{m\,s^{-1}},\\
a&=\frac{v_s^2}{2\ell}=8{,}0\times10^2\ \mathrm{m\,s^{-2}},\\
\Delta t&=\frac{2\ell}{v_s}=0{,}25\ \mathrm s.
\end{aligned}
$$

Si le canon est incliné de $\theta$ sur l'horizontale, le poids se projette sur l'axe selon $-mg\sin\theta$. En valeur absolue, son importance relative est bornée par

$$\frac{mg|\sin\theta|}{ma}\leq\frac{g}{a}\simeq1{,}2\times10^{-2}.$$

L'accélération vaut environ 80 fois celle de la pesanteur. **Il est donc légitime de négliger le poids, quelle que soit la direction du tir** : l'erreur commise est de l'ordre du pour cent.

> [!PIEGE]
> Une quantité de mouvement a pour unité $\mathrm{kg\,m\,s^{-1}}$. Elle ne peut pas remplacer une vitesse dans une relation cinématique.

### Q17
> [!INDICATION]
> Pour trouver l'action magnétique sur une portion de conducteur, orienter d'abord le courant, puis repérer la direction du champ.

> [!INDICATION]
> Quelle portion du circuit est mobile ? Lui appliquer le principe fondamental de la dynamique avec l'accélération de Q16. Pour quelle orientation du champ la force est-elle la plus efficace ?

#### Solution

La force de Laplace sur un élément $\mathrm d\vec l$ d'un conducteur filiforme, orienté dans le sens du courant $I$, est

$$\boxed{\mathrm d\vec F=I\,\mathrm d\vec l\wedge\vec B}$$

Si le conducteur est rectiligne et si le champ est uniforme sur toute sa longueur, on peut sortir le champ de l'intégrale. La force résultante est $I\,\vec l\wedge\vec B$, où $\vec l$ est le vecteur longueur orienté dans le sens du courant.

Ici, le conducteur mobile est le projectile. Il relie les deux rails : sa longueur utile est l'écartement $d$, et il est traversé par le courant $I$. Le produit vectoriel fait intervenir le sinus de l'angle $\varphi$ entre le courant et le champ :

$$F=IdB\,|\sin\varphi|.$$

La force est maximale, et dirigée selon l'axe du canon, lorsque le champ est perpendiculaire au plan des rails. Dans ce cas le plus favorable, le principe fondamental de la dynamique s'écrit $ma=IdB$. Toute autre orientation demanderait un champ plus intense pour la même accélération. L'intensité minimale est donc

$$\boxed{B_0=\frac{ma}{Id}}$$

### Q18
> [!INDICATION]
> Reprendre le résultat de Q15 en remplaçant la distance au fil par celle que donne l'énoncé.

> [!INDICATION]
> Le champ est lui-même proportionnel au courant. Comment la force de Laplace dépend-elle alors de $I$ ?

#### Solution

L'énoncé assimile le champ à celui d'un fil infini situé à la distance $r=d/2$ du projectile. Le résultat de Q15, $\mu_0I/(2\pi r)$, donne

$$B_0=\frac{\mu_0I}{\pi d}.$$

Le courant qui crée ce champ est celui qui traverse le projectile : la force de Laplace est proportionnelle à $I^2$. En reportant dans la relation $ma=IdB_0$ de Q17, l'écartement $d$ se simplifie :

$$ma=\frac{\mu_0I^2}{\pi}.$$

Le courant minimal est donc

$$\boxed{I=\sqrt{\frac{\pi ma}{\mu_0}}}$$

Pour l'application numérique, la force nécessaire est $ma=0{,}050\times8{,}0\times10^2=40\ \mathrm N$. Sans calculatrice, on calcule d'abord le carré :

$$I^2=\frac{\pi\times40}{1{,}3\times10^{-6}}\simeq9{,}7\times10^7\ \mathrm{A^2}.$$

En écrivant $9{,}7\times10^7=97\times10^6$, la racine est un peu inférieure à $10\times10^3$ :

$$\boxed{I\simeq9{,}8\times10^3\ \mathrm A}$$

Il faut donc un courant de l'ordre de $10\ \mathrm{kA}$, maintenu pendant un quart de seconde. Le champ correspondant vaut $B_0=ma/(Id)\simeq0{,}41\ \mathrm T$.

> [!PIEGE]
> Le modèle de l'énoncé comporte un seul fil. Ajouter les champs des deux rails doublerait $B_0$ et changerait l'hypothèse de départ.

### Q19
> [!INDICATION]
> Distinguer une puissance instantanée d'une énergie cumulée. Quelle énergie la résistance dissipe-t-elle pendant la durée du tir, à courant constant ?

> [!INDICATION]
> Former le produit $I^2\Delta t$ à l'aide de Q16 et Q18. L'accélération et la longueur du canon doivent s'éliminer au profit de l'impulsion.

#### Solution

L'énergie utile est l'énergie cinétique du projectile à la sortie :

$$E_c=\frac{p_s^2}{2m}.$$

En convention récepteur, la résistance $R$ absorbe la puissance $RI^2$. À courant constant, elle dissipe pendant le tir l'énergie $RI^2\Delta t$. On assimile l'énergie électrique nécessaire au tir à ce seul terme. Cela suppose les pertes Joule très supérieures à l'énergie utile, ce que le résultat confirmera.

Formons le produit $I^2\Delta t$ avec les expressions de Q18 et de Q16.

$$
\begin{aligned}
I^2\Delta t&=\frac{\pi ma}{\mu_0}\sqrt{\frac{2\ell}{a}}\\
&=\frac{\pi m}{\mu_0}\sqrt{2a\ell}\\
&=\frac{\pi p_s}{\mu_0}.
\end{aligned}
$$

La dernière ligne utilise $\sqrt{2a\ell}=v_s=p_s/m$. Le rendement est alors

$$
\begin{aligned}
\eta&=\frac{E_c}{RI^2\Delta t}\\
&=\frac{\mu_0p_s}{2\pi mR}.
\end{aligned}
$$

Il est bien de la forme $\eta=R_u/R$, avec

$$\boxed{R_u=\frac{\mu_0p_s}{2\pi m}}$$

Cette grandeur est homogène à une résistance : $\mu_0$ s'exprime en $\mathrm{H\,m^{-1}}$, $p_s/m$ en $\mathrm{m\,s^{-1}}$, et $\mathrm{H\,s^{-1}}=\Omega$.

**Valeur numérique.** Avec $p_s/m=2{,}0\times10^2\ \mathrm{m\,s^{-1}}$, l'expression donne

$$R_u=\frac{1{,}3\times10^{-6}\times2{,}0\times10^2}{2\pi}\simeq4\times10^{-5}\ \Omega.$$

L'énoncé annonce un ordre de grandeur plus petit, $10^{-7}\ \Omega$. On peut contrôler directement la valeur obtenue : $E_c=1{,}0\ \mathrm{kJ}$ et $I^2\Delta t\simeq2{,}4\times10^7\ \mathrm{A^2\,s}$, dont le quotient est bien $4\times10^{-5}\ \Omega$. La conclusion est la même dans les deux cas.

**Conclusion.** Le rendement n'est appréciable que si la résistance totale du circuit est de l'ordre de $R_u$. Or, par exemple, deux rails de cuivre de $25\ \mathrm m$ et de section $1\ \mathrm{cm^2}$ ont déjà une résistance voisine de $10^{-2}\ \Omega$, sans compter les contacts et le générateur. Le rendement est donc très faible, inférieur au pour cent : la quasi-totalité de l'énergie électrique est dissipée par effet Joule. Un tel canon n'a d'intérêt que si la résistance du circuit est rendue extrêmement faible.

> [!PIEGE]
> Le rendement compare l'énergie utile à l'énergie **fournie**. On confond ici cette dernière avec les pertes Joule parce qu'elles dominent. Si $R$ était comparable à $R_u$, il faudrait ajouter l'énergie cinétique et l'énergie magnétique au dénominateur.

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
> Quelle force s'exerce sur un conducteur parcouru par un courant et placé dans un champ magnétique ? Qui crée ici ce champ ?

> [!INDICATION]
> De combien le flux propre varie-t-il quand le projectile avance de $\mathrm dX$ à courant fixé ? Comparer à la définition $\Phi=L(X)I$.

#### Solution

**Force propulsive.** Le projectile est un conducteur de longueur $d$, parcouru par le courant $I$. Il baigne dans le champ magnétique que crée le circuit lui-même. On suppose ce champ uniforme entre les rails, de norme $B$, et normal au plan du circuit, comme en III.A. D'après Q17, la force de Laplace sur le projectile vaut

$$F=IdB.$$

Elle est dirigée selon $+\vec e_x$ quel que soit le sens du courant : si l'on inverse $I$, le champ s'inverse aussi. Elle tend toujours à agrandir le circuit.

Relions $B$ à l'inductance. Quand le projectile avance de $\mathrm dX$ à courant fixé, la surface du circuit augmente de $d\,\mathrm dX$ et le flux propre de $Bd\,\mathrm dX$.

Or $\Phi=L(X)I$, donc $\mathrm d\Phi=I\,\mathrm dL$ à courant fixé. Par identification, $Bd=I\,\mathrm dL/\mathrm dX$ et

$$\boxed{F=I^2(t)\frac{\mathrm dL}{\mathrm dX}}$$

**Équation mécanique.** Le poids et les frottements sont négligés. Le principe fondamental de la dynamique appliqué au projectile de masse $m$, en projection sur $\vec e_x$, donne

$$\boxed{m\ddot X=I^2\frac{\mathrm dL}{\mathrm dX}}$$

Cette équation est couplée à l'équation électrique de Q21. Le courant fixe la force, et le mouvement modifie en retour le courant par le terme $I(\mathrm dL/\mathrm dX)\dot X$.

**Remarque : un facteur 2 discutable.** La justification précédente suppose le projectile soumis au champ $B$ tout entier. Un bilan de puissance donne un autre résultat. Une bobine linéaire emmagasine l'énergie $E_B=LI^2/2$. Le générateur alimente les pertes Joule, fait varier cette énergie et fournit la puissance mécanique $F\dot X$ :

$$E_0I=RI^2+\frac{\mathrm dE_B}{\mathrm dt}+F\dot X.$$

Multiplions l'équation de Q21 par $I$ et dérivons l'énergie stockée, avec $\dot L=(\mathrm dL/\mathrm dX)\dot X$.

$$
\begin{aligned}
E_0 I-RI^2&=LI\dot I+I^2\dot L,\\
\frac{\mathrm dE_B}{\mathrm dt}&=LI\dot I+\frac12 I^2\dot L.
\end{aligned}
$$

Les termes en $\dot I$ se compensent, mais la moitié du terme en $\dot L$ sert à faire varier l'énergie du champ. Il reste $F\dot X=I^2\dot L/2$, soit

$$F=\frac12I^2\frac{\mathrm dL}{\mathrm dX}.$$

C'est la moitié de la force de l'énoncé. L'écart vient de l'hypothèse de champ uniforme : en réalité, le champ passe de $B$ derrière le projectile à zéro devant lui, et le courant du projectile n'est soumis en moyenne qu'à $B/2$. On conserve dans la suite la forme de l'énoncé. Seule la constante $\alpha$ de Q25 en dépend.

> [!PIEGE]
> La puissance inductive $I\,\mathrm d\Phi/\mathrm dt$ et la dérivée de l'énergie magnétique coïncident pour une inductance fixe idéale. Si l'inductance varie, il faut dériver séparément le flux et l'énergie.

### Q23
> [!INDICATION]
> Repérer la portion effectivement parcourue par le courant. Que se passe-t-il au-delà du projectile ?

> [!INDICATION]
> Pour un conducteur homogène, relier la tension au champ électrique et l'intensité à la densité de courant. Combien de rails le courant parcourt-il, et quelle section lui est offerte ?

#### Solution

**L'argument incorrect.** La longueur totale $\ell$ des rails est fixe, mais le circuit se referme au niveau du projectile. Le courant quitte un rail à l'abscisse $X(t)$ et revient par l'autre. Les portions situées au-delà ne sont parcourues par aucun courant : elles ne contribuent pas à la résistance. La longueur à retenir est celle du trajet du courant, qui augmente avec $X$.

**Le modèle linéaire.** Considérons un conducteur homogène de longueur $s$, de section $A$ et de conductivité $\gamma$. Si la densité de courant est uniforme, elle vaut $j=I/A$. Par la loi d'Ohm locale, le champ électrique longitudinal vaut $j/\gamma$. En intégrant sur la longueur, on obtient la tension $u=sI/(\gamma A)$, donc la résistance

$$R_{\rm fil}=\frac{s}{\gamma A}.$$

Pour un rail, la section offerte au courant est $A=he$ et la longueur parcourue est $s=X$. Le courant parcourt les deux rails, placés en série. Les résistances du projectile et du générateur sont négligées, ainsi que celle de la portion fixe d'amenée du courant. Il vient

$$R(X)=\frac{2X}{\gamma he}.$$

C'est bien le modèle linéaire $R(X)=\rho X$, où $\rho$ est une **résistance linéique**, en $\Omega\,\mathrm{m^{-1}}$ :

$$\boxed{\rho=\frac{2}{\gamma he}}$$

> [!PIEGE]
> Ne pas oublier le facteur 2 : l'aller et le retour du courant se font chacun sur la longueur $X$. Par ailleurs, $\gamma$ désigne ici la conductivité électrique. Le paramètre de la partie II portait la même lettre et était sans dimension.

### Q24
> [!INDICATION]
> Pour déterminer la direction d'un champ dans un plan, vérifier la symétrie de la distribution des courants, pas seulement celle des pièces conductrices.

> [!INDICATION]
> Comme pour un solénoïde long, envisager un contour rectangulaire avec un côté dans chaque zone. Que faut-il supposer sur le champ extérieur et sur la répartition du courant ?

#### Solution

**Hypothèses.** On se place dans l'approximation des régimes quasi stationnaires : le théorème d'Ampère s'applique à chaque instant avec le courant $I(t)$. On néglige les effets de bord en assimilant les rails à deux plaques parallèles très longues, de grande hauteur devant leur écartement ($h\gg d$). Le courant de chaque rail est supposé uniformément réparti sur la hauteur $h$, et les deux courants sont opposés.

**Direction.** Le plan médian $z=0$ est un plan de symétrie de la distribution des **courants orientés**. Comme en Q15, le champ lui est perpendiculaire en chacun de ses points : il est porté par $\vec e_z$.

**Norme.** Comme pour le solénoïde infini, on prend le champ uniforme entre les rails, de norme $B_0$, et nul à l'extérieur, où les contributions des deux courants opposés se compensent.

Appliquons le théorème d'Ampère à un rectangle situé dans un plan $x=\mathrm{constante}$ et traversé par un seul rail. Deux de ses côtés, de longueur $s<h$, sont parallèles à $\vec e_z$ : l'un entre les rails, l'autre à l'extérieur. Les deux autres côtés sont perpendiculaires au champ et ne contribuent pas à la circulation.

La circulation se réduit donc à $B_0s$. Le courant enlacé est la fraction $s/h$ du courant du rail. D'où

$$B_0s\simeq\mu_0 I\frac{s}{h}.$$

La longueur arbitraire $s$ se simplifie, et l'on retrouve

$$\boxed{B_0\simeq\frac{\mu_0 I}{h}}$$

**Inductance.** Entre les rails, le circuit délimite une surface de largeur $d$ et de longueur $X$, traversée par le champ uniforme $B_0$. À une constante près, due à la partie fixe du circuit, le flux propre est

$$
\begin{aligned}
\Phi&=B_0\,d\,X\\
&=\frac{\mu_0d}{h}XI.
\end{aligned}
$$

Par définition $\Phi=L(X)I$. L'inductance est donc affine en $X$, et

$$\boxed{\frac{\mathrm dL}{\mathrm dX}=\frac{\mu_0d}{h}}$$

> [!PIEGE]
> L'uniformité du champ n'est qu'une approximation : elle demande $h\gg d$ et ignore les extrémités du circuit. Le résultat est un ordre de grandeur. En particulier, il surestime le champ au niveau du projectile, d'où le facteur 2 discuté en Q22.

### Q25
> [!INDICATION]
> Reporter dans l'équation mécanique de Q22 et dans l'équation électrique de Q21 les trois résultats intermédiaires : résistance linéique, champ, dérivée de l'inductance.

> [!INDICATION]
> Dans l'équation électrique, reconnaître la dérivée du produit $XI$, puis diviser par le coefficient de $XI$ pour retrouver la forme de l'énoncé.

#### Solution

**Constante $\alpha$.** Avec le résultat de Q24, l'équation mécanique de Q22 s'écrit $m\ddot X=\mu_0dI^2/h$. Par identification :

$$\boxed{\alpha=\frac{\mu_0d}{mh}}$$

Elle s'exprime en $\mathrm{m\,s^{-2}\,A^{-2}}$. Avec la force issue du bilan de puissance (remarque de Q22), $\alpha$ serait deux fois plus petit.

**Constantes $\tau$ et $\beta$.** Dans l'équation électrique de Q21, on prend $R=\rho X$ et $L=\mu_0dX/h$, en négligeant l'inductance de la partie fixe du circuit. Le flux propre $LI$ est alors proportionnel au produit $XI$, et

$$E_0=\rho XI+\frac{\mu_0d}{h}\frac{\mathrm d(XI)}{\mathrm dt}.$$

Divisons par $\rho$ et développons la dérivée du produit :

$$XI+\frac{\mu_0d}{\rho h}\left[I\frac{\mathrm dX}{\mathrm dt}+X\frac{\mathrm dI}{\mathrm dt}\right]=\frac{E_0}{\rho}.$$

C'est la forme de l'énoncé, avec $\tau=\mu_0d/(\rho h)$ et $\beta=E_0/\rho$. En remplaçant $\rho$ par $2/(\gamma he)$ :

$$
\boxed{\begin{aligned}
\tau&=\frac{\mu_0\gamma ed}{2},\\
\beta&=\frac{\gamma heE_0}{2}.
\end{aligned}}
$$

Les trois constantes sont bien positives. $\beta$ s'exprime en $\mathrm{A\,m}$.

**Dimension et sens de $\tau$.** Dans l'équation électrique, $XI$ et $\tau\,\mathrm d(XI)/\mathrm dt$ s'ajoutent : **$\tau$ a la dimension d'un temps**. On le vérifie sur son expression, puisque le produit $\mu_0\gamma$ s'exprime en $\mathrm{s\,m^{-2}}$.

C'est le rapport $L(X)/R(X)$, constante de temps d'un circuit inductif et résistif. Il ne dépend pas de $X$, car l'inductance et la résistance croissent toutes deux proportionnellement à la longueur de rails parcourue.

Posons $Y=XI$. L'équation électrique devient $Y+\tau\dot Y=\beta$, avec $Y(0)=0$ puisque $X(0)=0$. D'où

$$X(t)I(t)=\beta\left(1-\mathrm e^{-t/\tau}\right).$$

$\tau$ est donc la durée caractéristique au bout de laquelle la chute de tension dans les rails équilibre la tension du générateur. Pour $t\gg\tau$, on a $\rho XI\simeq E_0$ : le courant décroît comme $1/X$ à mesure que le projectile avance. C'est le produit $XI$ qui se relaxe, même si $I$ seul ne suit pas une loi exponentielle.

## Bilan

Trois vérifications résument les méthodes du sujet :

1. **Nommer les états comparés.** Dans le jet libre, $P=P_0$ est compatible avec une puissance cinétique de plusieurs dizaines de kilowatts. Dans un tube de même section à ses deux extrémités, une forte chute de pression n'est pas expliquée par un gain de vitesse : il faut examiner les pertes.
2. **Nommer la contrainte avant de dériver.** Le coefficient de $\mathrm dV_m$ dans $\mathrm dU_m$ s'annule parce que $U_m=U_m(T)$. Celui de $\mathrm dP$ dans $\mathrm dH_m$ ne s'annule pas : il cesse de contribuer *sur une isobare*. C'est ce qui permet de calculer correctement les deux capacités.
3. **Suivre l'énergie autant que le courant.** La maille fait intervenir la dérivée du flux lié. Le bilan énergétique fait intervenir la dérivée de l'énergie du champ. Confondre les deux ferait disparaître un échange de puissance.

Pour retravailler l'épreuve, les exercices les plus directement transposables sont un bilan hydraulique entre réservoir et conduite, une détente polytropique avec convention de signe imposée, et le bilan de puissance d'une inductance variable passive.
