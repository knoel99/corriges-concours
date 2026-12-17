# Mines-Ponts PSI — Physique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/05eab6b37337fd29157d0ad3fe4683758b8d6dd5#diff-641d3a0060a1ff78861e5e250870db4e5430e94afd9fa102930f8b31c7a34703) |

## Présentation du sujet

La difficulté de cette épreuve de 3 h sans calculatrice tient aux choix de bilan : sur quelle surface intégrer un débit ou un flux ? Sur quel axe projeter un moment ? Quelle partie d'une force contribue à sa puissance ? Les trois parties sont indépendantes.

| Partie | Questions | Notions à mobiliser |
|---|---|---|
| La circulation capillaire | Q1–Q10 | Estimation d'un débit, incompressibilité, cisaillement visqueux, profil de Poiseuille, puissance de pression |
| Le magnétron | Q11–Q21 | Champ d'un solénoïde, potentiel coaxial, force de Lorentz, moment cinétique, énergie, charge et courant volumiques |
| Lévitation magnétique | Q22–Q27 | Milieu magnétique linéaire, inductances, induction en régime sinusoïdal, flux de $\vec B$ et force de Laplace |

**Organisation possible :** 50 min pour la circulation, 70 min pour le magnétron, 50 min pour les bobines et 10 min de vérification. Les débuts de partie sont accessibles indépendamment : une difficulté sur la tension de coupure en Q17 ne doit pas empêcher d'aborder Q18, qui change de modèle, ni Q22. Pour les calculs numériques, mieux vaut garder les puissances de dix et ne faire l'arrondi final qu'après avoir simplifié les expressions.

## Partie I — La circulation capillaire

Deux échelles interviennent : le cœur alimente un réseau entier, alors que le bilan des forces porte sur une portion d'un seul tube. Le lien entre les deux est le débit volumique ; le débit massique s'obtient en le multipliant par $\rho$.

### Q1
> [!INDICATION]
> Comparer le temps de transport par l'écoulement et le temps de diffusion visqueuse sur une même distance.

#### Solution

Soit $U$ une vitesse caractéristique et $D$ une longueur caractéristique. L'écoulement transporte la quantité de mouvement sur une distance $D$ en un temps caractéristique $t_{\rm conv}=D/U$.

La viscosité cinématique $\nu=\eta/\rho$ joue le rôle de coefficient de diffusion de la quantité de mouvement. Sur la même distance, le temps caractéristique de diffusion visqueuse est donc $t_{\rm diff}=D^2/\nu$. Le rapport $t_{\rm diff}/t_{\rm conv}$ définit le nombre de Reynolds.

$$\boxed{\mathrm{Re}=\frac{\rho U D}{\eta}.}$$

Pour un conduit cylindrique, nous utiliserons la vitesse moyenne de section et le **diamètre** $D=2R$. Si $\mathrm{Re}\ll1$, la diffusion visqueuse de quantité de mouvement domine son transport par inertie.

### Q2
> [!INDICATION]
> Quelle donnée permet de compter les vaisseaux équivalents ? Faire intervenir ce nombre dans deux sommes distinctes, l'une sur les sections, l'autre sur les longueurs.

#### Solution

Le rayon typique explicitement retenu est $R=10\,\mu\mathrm m$. Un vaisseau a donc une section $S=\pi R^2\simeq3{,}1\times10^{-10}\,\mathrm{m^2}$. Dans l'approximation de sections identiques, la section cumulée $\Sigma=0{,}5\,\mathrm{m^2}$ correspond au nombre

$$N=\frac{\Sigma}{S}\simeq1{,}6\times10^9.$$

La longueur cumulée $L_\Sigma=100\,000\,\mathrm{km}$ est la somme de $N$ longueurs, soit $N\bar\ell$. En convertissant d'abord $L_\Sigma$ en mètres, il vient

$$\boxed{\bar\ell=L_\Sigma\frac{\pi R^2}{\Sigma}\simeq 6\times10^{-2}\,\mathrm m.}$$

> [!PIEGE]
> Les 5 à 6 litres désignent tout le sang de l'organisme, pas le volume contenu dans les seuls capillaires. On ne peut pas en déduire leur longueur moyenne en divisant ce volume par $\Sigma$.

### Q3
> [!INDICATION]
> Partir de ce qu'éjecte le cœur en une seconde. Pour passer du réseau au tube, on peut soit partager le débit, soit calculer d'abord une vitesse débitante.

#### Solution

Le volume systolique est $V_s=10^{-4}\,\mathrm{m^3}$ et la fréquence cardiaque est $\nu=1\,\mathrm{s^{-1}}$. Le débit volumique total est donc $Q_{\rm tot}=V_s\nu$. Puisque le sang se répartit sur une section cumulée $\Sigma$, la vitesse débitante est

$$U=\frac{V_s\nu}{\Sigma}=2\times10^{-4}\,\mathrm{m\,s^{-1}}.$$

Le débit volumique d'un capillaire de section $S$ est $SU$, soit environ $6{,}3\times10^{-14}\,\mathrm{m^3\,s^{-1}}$. On en tire

$$\boxed{D_m=\rho\pi R^2U\simeq7\times10^{-11}\,\mathrm{kg\,s^{-1}}.}$$

Pour la comparaison entre inertie et viscosité, la longueur pertinente n'est pas la longueur du vaisseau mais sa dimension transversale :

$$\mathrm{Re}=\frac{(1{,}1\times10^3)(2\times10^{-4})(2\times10^{-5})}{1{,}6\times10^{-3}}\simeq 3\times10^{-3}.$$

**Le régime est laminaire et très visqueux au sens de cette comparaison.** Une convention fondée sur le rayon diviserait le nombre annoncé par deux, sans changer cette conclusion.

### Q4
> [!INDICATION]
> Distinguer « stationnaire » et « sans accélération ». Suivre la vitesse d'une particule qui avance le long d'une ligne de courant.

#### Solution

La stationnarité élimine la dérivée temporelle locale, mais elle n'élimine pas, à elle seule, l'accélération convective. Utilisons d'abord l'incompressibilité. Comme le champ de vitesse n'a qu'une composante axiale,

$$\operatorname{div}\vec v=\frac{\partial v}{\partial z}=0.$$

Chaque particule se déplace donc à $r$ constant, dans la direction constante $\hat e_z$, avec une vitesse qui ne varie pas le long de son trajet. En écriture eulérienne,

$$\boxed{\vec a=\frac{\partial\vec v}{\partial t}+(\vec v\cdot\vec\nabla)\vec v=\vec 0.}$$

Deux particules à des rayons différents peuvent néanmoins avoir des vitesses différentes. C'est précisément ce qui permet un cisaillement en Q5.

### Q5
> [!INDICATION]
> Isoler le **cylindre plein** de rayon $r$, pas une couronne. Sur quelles faces la pression exerce-t-elle une force axiale ? Sur quelle face agit le cisaillement axial ?

> [!INDICATION]
> Écrire le bilan pour une longueur $h$ avant de passer à la limite locale. Examiner alors les variables dont dépend chaque membre.

#### Solution

Orientons $z$ dans le sens de l'écoulement. Les pressions exercées sur les bases donnent la force axiale $\pi r^2[P(z)-P(z+h)]$. Sur la surface latérale, de normale sortante $\hat e_r$, la contrainte axiale exercée sur le fluide intérieur est $\eta\,\mathrm dv/\mathrm dr$. Elle est négative si les couches rapides sont du côté de l'axe.

Le poids étant négligé et l'accélération nulle, la somme des forces axiales est nulle :

$$\pi r^2[P(z)-P(z+h)]+2\pi rh\,\eta\frac{\mathrm dv}{\mathrm dr}=0.$$

Divisons par le volume $\pi r^2h$ et prenons la limite $h\to0$ :

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=\frac{2\eta}{r}\frac{\mathrm dv}{\mathrm dr}.}$$

Cette relation est vraie pour tous les $z$ et tous les $0<r\leq R$. À $r$ fixé, le membre de droite ne change pas avec $z$ : le gradient axial de pression est donc constant. Notons-le $p'$.

> [!METHODE]
> La dérivée de vitesse dans la contrainte se calcule **au rayon de la surface isolée**. En faisant varier ce rayon, on obtient une équation sur le profil entier, et non seulement le frottement à la paroi.

### Q6
> [!INDICATION]
> Une seule intégration reste à faire. Quelle condition sur la vitesse est imposée par une paroi solide immobile ?

#### Solution

Q5 donne $\mathrm dv/\mathrm dr=p'r/(2\eta)$. L'intégration fournit $v=p'r^2/(4\eta)+C$. La constante se détermine à la paroi par la condition d'adhérence $v(R)=0$. D'où

$$\boxed{v(r,z)=\frac{-p'}{4\eta}(R^2-r^2).}$$

On retrouve bien une vitesse indépendante de $z$, maximale sur l'axe et nulle à la paroi. Puisque $v$ est positive dans le tube, la pression diminue dans le sens de l'écoulement.

### Q7
> [!INDICATION]
> Additionner les débits de couronnes concentriques. Ne pas confondre la vitesse sur l'axe et la vitesse moyenne de section.

#### Solution

L'aire de la couronne entre $r$ et $r+\mathrm dr$ est $2\pi r\,\mathrm dr$. En y intégrant le profil de Q6, on obtient

$$\begin{aligned}
D_m&=-\frac{\rho\pi p'}{2\eta}\int_0^R(R^2-r^2)r\,\mathrm dr\\
&=-\frac{\rho\pi R^4}{8\eta}\,p'.
\end{aligned}$$

Ainsi, pour un débit massique donné, la loi de pression est

$$\frac{\mathrm dP}{\mathrm dz}=-\frac{8\eta}{\rho\pi R^4}D_m.$$

L'énoncé rapporte la **valeur absolue** du gradient de pression au débit massique. Il définit $R_u$ par $|p'|=R_uD_m$, d'où

$$\boxed{R_u=\frac{8\eta}{\rho\pi R^4}.}$$

> [!PIEGE]
> La loi de Poiseuille est souvent mémorisée pour le **débit volumique**. Ici, on demande la résistance associée au **débit massique** : le facteur $1/\rho$ dans $R_u$ est indispensable.

### Q8
> [!INDICATION]
> Utiliser la longueur prescrite pour la suite du problème. Exprimer la perte de pression avec la vitesse moyenne permet d'éviter l'arrondi sur le débit d'un seul tube.

#### Solution

Le gradient étant constant, la chute de pression positive vaut $\Delta P=P(0)-P(\ell)=R_uD_m\ell$. Avec $D_m=\rho\pi R^2U$, la masse volumique se simplifie :

$$\Delta P=\frac{8\eta\ell U}{R^2}.$$

La longueur à utiliser est désormais $5\,\mathrm{cm}$, et non la moyenne estimée en Q2. L'application numérique donne

$$\boxed{\Delta P=\frac{8(1{,}6\times10^{-3})(5\times10^{-2})(2\times10^{-4})}{(10^{-5})^2}\,\mathrm{Pa}\simeq1{,}3\,\mathrm{kPa}.}$$

**La pression amont est supérieure à la pression aval.** La différence de pression compense le freinage par viscosité, même si la vitesse d'une particule ne change pas.

### Q9
> [!INDICATION]
> Sur chacune des sections extrêmes, intégrer la puissance de la force de pression. Les normales sortantes aux deux bases ont des sens opposés.

#### Solution

La force élémentaire de pression sur la frontière du fluide est $-P\hat n\,\mathrm dS$. À l'entrée, elle travaille dans le sens du mouvement : sa puissance est $P(0)Q$, où $Q=D_m/\rho$. À la sortie, la puissance est $-P(\ell)Q$. Le débit $Q$ est le même aux deux bouts et la pression latérale ne travaille pas. Il vient

$$\boxed{\mathcal P_{\rm cap}=\Delta P\,\frac{D_m}{\rho}.}$$

La définition de $R_u$ donne $\Delta P=R_u\ell D_m$, d'où

$$\boxed{\mathcal P_{\rm cap}=\frac{R_u\ell}{\rho}D_m^2.}$$

Cette puissance positive est dissipée par viscosité : il n'y a ni gain d'énergie cinétique du débit entre les deux bases ni gain d'énergie potentielle dans le modèle.

### Q10
> [!INDICATION]
> Les capillaires représentent-ils, dans l'estimation de Q3, des conduits traversés successivement par tout le débit, ou des branches qui se partagent ce débit ?

#### Solution

Dans le réseau de branches équivalentes, la puissance dissipée est la somme des puissances individuelles. Chaque branche subit la même chute de pression, et la somme des débits volumiques est le débit cardiaque. Ainsi,

$$\mathcal P_{\rm cap,tot}=\Delta P\,Q_{\rm tot}.$$

Avec $\Delta P\simeq1{,}3\times10^3\,\mathrm{Pa}$ et $Q_{\rm tot}=10^{-4}\,\mathrm{m^3\,s^{-1}}$, cela représente environ $0{,}13\,\mathrm W$.

**Le coût hydraulique des capillaires seuls est de l'ordre du dixième de watt.** Le cœur doit au moins le couvrir en moyenne. Il ne s'agit ni d'une mesure exacte de toute sa puissance mécanique, ni de sa consommation métabolique.

> [!METHODE]
> Dans des branches en parallèle, les débits s'ajoutent ; dans des tronçons en série, ce sont les chutes de pression qui s'ajoutent. Les puissances dissipées, elles, s'additionnent dans les deux cas.

## Partie II — Le magnétron

On choisit $B_0>0$ et on écrit la charge de l'électron $q=-e$, avec $e=1{,}6\times10^{-19}\,\mathrm C$ positif. Jusqu'à Q17, on étudie un électron émis à vitesse négligeable dans des champs imposés. À partir de Q18, la rotation circulaire d'un nuage chargé est une **nouvelle hypothèse**, pas le prolongement de la trajectoire précédente.

### Q11
> [!INDICATION]
> Chercher un bobinage qui soit presque invariant par translation suivant l'axe dans toute la région utile. Que fixe le sens du courant ?

#### Solution

Un solénoïde long, d'axe $(Oz)$, convient. Son rayon intérieur doit laisser la place à la cavité et sa longueur doit être grande devant son rayon. On répartit régulièrement des spires serrées et on place la région utile loin des extrémités : ce sont les conditions d'approximation du solénoïde infini.

Si $n_M$ est le nombre de tours par mètre, le théorème d'Ampère donne le champ intérieur $B_0=\mu_0 n_M I$ dans le vide. Il faut donc un courant continu

$$\boxed{I=\frac{B_0}{\mu_0 n_M}.}$$

Vu depuis le demi-axe $z>0$ en regardant le solénoïde, le courant doit tourner dans le sens trigonométrique pour créer un champ vers $+\hat e_z$.

### Q12
> [!INDICATION]
> Une fois les effets de bord et les coupures de l'anode négligés, quelles coordonnées peuvent disparaître du potentiel ? Utiliser l'équation locale valable en l'absence de charge.

#### Solution

Les deux surfaces de référence sont des cylindres coaxiaux équipotentiels. Dans le modèle sans effets de bord, $V$ est indépendant de $\theta$ et de $z$. La cavité étant initialement vide, l'équation de Poisson se réduit à celle de Laplace :

$$\frac1r\frac{\mathrm d}{\mathrm dr}\left(r\frac{\mathrm dV}{\mathrm dr}\right)=0.$$

On en déduit que $r\,\mathrm dV/\mathrm dr$ est constant. En intégrant depuis la cathode, on obtient $V(r)-V(a)=A\ln(r/a)$. La valeur de $A$ est fixée par la tension $V(b)-V(a)=U_0$, d'où

$$\boxed{V(r)=V(a)+U_0\frac{\ln(r/a)}{\ln(b/a)}.}$$

Vérification : le potentiel croît vers l'anode et le champ électrique pointe vers l'axe. C'est bien **vers l'extérieur** que ce champ accélère une charge négative.

### Q13
> [!INDICATION]
> Projeter la loi de Lorentz sur l'axe du dispositif. Ne pas oublier la condition initiale pour passer de l'accélération à la position.

#### Solution

Le champ électrique de Q12 est radial. Le produit vectoriel $\vec v\times\vec B_0$ n'a pas non plus de composante suivant $\hat e_z$, puisque $\vec B_0$ est axial. Par conséquent, $\ddot z=0$ et la vitesse axiale conserve sa valeur à l'émission.

Dans le modèle où la vitesse initiale est négligée, il s'ensuit

$$\boxed{z(t)=z(0).}$$

Le plan du mouvement est donc perpendiculaire à l'axe. La seule absence de force axiale ne suffirait pas à cette conclusion si l'électron était lancé avec $\dot z(0)\ne0$.

### Q14
> [!INDICATION]
> Le champ électrique accélère l'électron, mais exerce-t-il un moment autour de l'axe ? Isoler la composante de la force magnétique qui contribue à ce moment.

> [!INDICATION]
> Dans l'équation projetée, reconnaître deux dérivées temporelles et intégrer **depuis la surface de la cathode**.

#### Solution

Dans un référentiel galiléen et pour un point fixe $O$ de l'axe, le théorème du moment cinétique s'écrit

$$\frac{\mathrm d\vec L_O}{\mathrm dt}=\sum\vec{\mathcal M}_O(\vec F).$$

La composante axiale du moment cinétique est $L_z=m_e r^2\dot\theta$. La force électrique est radiale : son moment axial est nul.

Pour la force magnétique, le terme $\dot r\hat e_r\times B_0\hat e_z$ est dirigé selon $-\hat e_\theta$ si $\dot r>0$. En multipliant par la charge $-e$, il reste $F_\theta=eB_0\dot r$. Le moment axial correspondant est $rF_\theta$.

$$\frac{\mathrm d}{\mathrm dt}(m_e r^2\dot\theta)=\frac{eB_0}{2}\frac{\mathrm d(r^2)}{\mathrm dt}.$$

Initialement $r=a$ et $\dot\theta$ est négligeable. L'intégration donne $m_e r^2\dot\theta=eB_0(r^2-a^2)/2$. Avec $\omega_c=eB_0/m_e$,

$$\boxed{\dot\theta=\frac{\omega_c}{2}\left(1-\frac{a^2}{r^2}\right).}$$

> [!PIEGE]
> L'absence de travail de la force magnétique ne signifie pas que son **moment** est nul. Ici, c'est précisément cette force qui fait croître le moment cinétique axial sur le trajet sortant.

### Q15
> [!INDICATION]
> La fréquence donnée est celle du mouvement près d'une électrode déterminée. Évaluer la loi de Q14 au bon rayon avant de convertir fréquence et pulsation.

#### Solution

Le rayon à utiliser est celui de l'anode : $r\simeq b$. La condition d'émission du modèle est $\dot\theta(b)=2\pi f_0$. On obtient donc

$$2\pi f_0=\frac{eB_0}{2m_e}\left(1-\frac{a^2}{b^2}\right).$$

Le facteur géométrique vaut $35/36$. Pour $f_0=2{,}45\times10^9\,\mathrm{Hz}$, il faut

$$\boxed{B_0=\frac{4\pi m_e f_0}{e(1-a^2/b^2)}\simeq1{,}8\times10^{-1}\,\mathrm T.}$$

La pulsation $\omega_c$ n'est donc pas directement la pulsation rayonnée : la rotation de l'électron au rayon $b$ est ici un peu plus lente que $\omega_c/2$.

### Q16
> [!INDICATION]
> Examiner séparément la puissance de chacune des deux parties de la force de Lorentz. Quelle partie de l'énergie cinétique est déjà connue grâce à Q14 ?

#### Solution

Le produit scalaire $\vec v\cdot(\vec v\times\vec B_0)$ est nul. Le champ magnétique dévie la vitesse sans modifier l'énergie cinétique. La force électrique est conservative, d'énergie potentielle $qV=-eV$. Dans le modèle mécanique où l'on néglige la réaction du rayonnement, l'énergie mécanique se conserve.

L'électron part pratiquement du repos en $r=a$. À la distance $r$, le travail électrique a donc fourni **toute** l'énergie cinétique :

$$\frac12m_e\dot r^2+\frac12m_e r^2\dot\theta^2=e[V(r)-V(a)].$$

Pour isoler $\dot r^2$, on soustrait la contribution azimutale. Q14 donne $r\dot\theta=(\omega_c/2)(r-a^2/r)$, et Q12 fournit la différence de potentiel. Finalement,

$$\boxed{\dot r=\pm\sqrt{\frac{2eU_0}{m_e}\frac{\ln(r/a)}{\ln(b/a)}-\frac{\omega_c^2}{4}\left(r-\frac{a^2}{r}\right)^2}.}$$

Le signe est $+$ tant que le rayon augmente et $-$ sur une branche de retour. Un zéro du radicand peut donc marquer un retournement, sans que l'électron soit immobile.

### Q17
> [!INDICATION]
> Considérer d'abord le cas limite où la trajectoire est tangente à l'anode. Quelle composante de la vitesse doit alors s'annuler ?

> [!INDICATION]
> Après avoir trouvé la tension limite, regarder comment une augmentation de $U_0$ modifie le domaine radial accessible.

#### Solution

À la limite du contact, on doit avoir $\dot r(b)=0$, mais la vitesse tangentielle trouvée en Q14 subsiste. Dans l'expression de Q16, le quotient des logarithmes vaut 1 en $r=b$. La tension de contact tangent est donc

$$\boxed{U_\ast=\frac{m_e\omega_c^2}{8e}\left(b-\frac{a^2}{b}\right)^2=\frac{eB_0^2}{8m_e}\left(b-\frac{a^2}{b}\right)^2.}$$

Pour vérifier qu'il s'agit bien du **premier** rayon de retournement après le départ, on examine la condition $\dot r^2\geq0$ en Q16. Pour tout rayon $r>a$, elle fixe une borne inférieure sur $U_0$, proportionnelle à $(r-a^2/r)^2/\ln(r/a)$. Avec $s=\ln(r/a)$, ce quotient vaut $4a^2\sinh^2(s)/s$.

Ce quotient est croissant, car $\sinh s$ est croissante et $\sinh(s)/s$ l'est aussi. En effet, $\sinh(s)/s=\int_0^1\cosh(su)\,\mathrm du$ croît avec $s$ pour $s>0$. La tension de contact tangent permet donc d'atteindre tous les rayons intermédiaires jusqu'à $b$.

Ainsi, plus la tension est élevée, plus le rayon de retournement est grand. **Le réglage recherché est $U_0<U_\ast$, avec $U_\ast-U_0$ très faible devant $U_\ast$.** À l'égalité, même un contact tangent est déjà un contact ; bien en dessous, les électrons ne s'approchent plus suffisamment de l'anode.

### Q18
> [!INDICATION]
> Repartir de la dynamique d'un mouvement circulaire, sans réutiliser le champ électrique calculé pour la cavité vide. Écrire les forces avec leur signe radial.

#### Solution

Le nuage tourne cette fois à vitesse angulaire commune $\omega$. À un rayon donné, l'accélération est centripète et vaut $-\omega^2r\hat e_r$. La vitesse est $\omega r\hat e_\theta$, de sorte que $\vec v\times\vec B_0=\omega rB_0\hat e_r$. Les composantes non radiales de la force devant être nulles, le champ électrique est radial.

La projection de la deuxième loi de Newton donne

$$-m_e\omega^2r=-eE_r-e\omega r B_0.$$

On isole le champ nécessaire à cette rotation :

$$\boxed{\vec E(r)=-\frac{m_e}{e}\omega(\omega_c-\omega)r\,\hat e_r.}$$

Le coefficient de $r$ est le même dans tout l'anneau. Le champ n'est plus celui en $1/r$ de Q12 : la différence vient de la présence de charge dans la cavité.

### Q19
> [!INDICATION]
> Revenir à la définition de la tension entre les deux électrodes. L'intégration se fait de la cathode vers l'anode.

#### Solution

Comme $\vec E=-\vec\nabla V$, la tension positive de l'anode par rapport à la cathode est

$$U_0=-\int_a^b E_r(r)\,\mathrm dr.$$

Le champ de Q18 étant proportionnel à $r$, cette intégration fait apparaître la différence des carrés des rayons :

$$\boxed{U_0=\frac{m_e}{2e}\omega(\omega_c-\omega)(b^2-a^2).}$$

La positivité de $U_0$, avec $B_0>0$, impose $0<\omega<\omega_c$. Dans cet intervalle, le champ électrique est dirigé vers l'axe : la force électrique sur l'électron est dirigée vers l'extérieur, tandis que la force magnétique l'emporte et fournit la résultante centripète.

### Q20
> [!INDICATION]
> Quelle équation de Maxwell relie localement le champ électrique à la charge ? Utiliser la divergence d'un champ radial **cylindrique**.

#### Solution

Les questions précédentes permettent d'écrire simplement

$$E_r(r)=-\frac{2U_0}{b^2-a^2}\,r.$$

Dans la zone $a<r<b$, la densité volumique de charge est $\rho_{\rm el}=-en_e$. La loi locale de Gauss s'écrit ici

$$\rho_{\rm el}=\epsilon_0\frac{1}{r}\frac{\mathrm d}{\mathrm dr}(rE_r).$$

La divergence d'un champ radial $kr\hat e_r$ vaut $2k$, et non $k$. La charge volumique est donc négative et indépendante de $r$. En divisant par la charge d'un électron, on obtient

$$\boxed{n_e=\frac{4\epsilon_0U_0}{e(b^2-a^2)}.}$$

> [!METHODE]
> Contrôler le passage d'une densité de charge à une densité de particules : la seconde doit être **positive** et s'exprimer en $\mathrm{m^{-3}}$.

### Q21
> [!INDICATION]
> Une densité de charge en rotation constitue un courant. Déterminer sa direction, puis la variation de champ magnétique qu'il impose entre les deux rayons.

> [!INDICATION]
> Comparer cette variation au champ imposé, et non à zéro. La relation de Q19 permet d'éliminer la tension si l'on veut une estimation sans choisir de valeur arbitraire de $U_0$.

#### Solution

La rotation crée un courant volumique azimutal stationnaire $j_\theta=-en_e\omega r$. Le champ propre de cette distribution est axial dans le modèle long sans effets de bord. L'équation de Maxwell-Ampère donne

$$-\frac{\mathrm d B_z}{\mathrm dr}=\mu_0j_\theta.$$

Le champ total est donc plus faible du côté de la cathode que du côté de l'anode. En prenant le champ imposé comme référence à l'extérieur de la couche de courant, la correction maximale en valeur absolue est la variation entre $a$ et $b$ :

$$\begin{aligned}
\delta B&=\frac{\mu_0 en_e\omega}{2}(b^2-a^2)\\
&=\frac{2U_0\omega}{c^2},
\end{aligned}$$

où l'on a utilisé Q20 et $c^2=1/(\mu_0\epsilon_0)$. Avec Q19, le rapport au champ imposé s'écrit

$$\frac{\delta B}{B_0}=\frac{\omega^2(b^2-a^2)}{c^2}\left(1-\frac{\omega}{\omega_c}\right).$$

Ce rapport est petit dans la limite où les vitesses $\omega r$ sont petites devant $c$.

Pour le borner avec les données du sujet, on pose $x=\omega/\omega_c$. Sur $0<x<1$, la dérivée de $x^2(1-x)$ vaut $x(2-3x)$. Le maximum est donc atteint en $x=2/3$ et vaut $4/27$. Avec le champ de Q15, on obtient

$$\frac{\delta B}{B_0}\leq \frac{4\omega_c^2(b^2-a^2)}{27c^2}\simeq 0{,}06.$$

**L'hypothèse est raisonnable à quelques pour cent près dans ce modèle.** Elle ne serait pas justifiée par la seule stationnarité : un courant stationnaire produit bien un champ magnétique.

## Partie III — Lévitation magnétique

Deux lois sur le magnétisme jouent des rôles différents : le théorème d'Ampère pour $\vec H$ relie le champ aux courants libres, et la conservation du flux de $\vec B$ relie les composantes axiale et radiale du champ. La seconde sera décisive pour déterminer la direction de la force.

### Q22
> [!INDICATION]
> Partir de l'unité du moment magnétique d'une boucle de courant. Distinguer la relation générale définissant $\vec H$ de la loi constitutive du matériau.

#### Solution

Le moment dipolaire magnétique d'une boucle est un courant multiplié par une aire. L'aimantation, moment par unité de volume, a donc pour unité $\mathrm{A\,m^{-1}}$. L'excitation $\vec H$ a la même unité, comme le montre aussi sa circulation dans le théorème d'Ampère. Le coefficient de proportionnalité $\chi$ entre ces deux grandeurs est **sans dimension**.

La relation entre les trois champs est

$$\vec B=\mu_0(\vec H+\vec M).$$

C'est en introduisant la loi matérielle $\vec M=\chi\vec H$ qu'on peut écrire $\vec B=\mu\vec H$, avec $\mu=\mu_0(1+\chi)$. La perméabilité relative est donc

$$\boxed{\mu_r=\frac{\mu}{\mu_0}=1+\chi.}$$

### Q23
> [!INDICATION]
> Exploiter la forme donnée $B_0(z)\hat e_z$ dans l'équation de conservation du flux. Pour la valeur du champ, choisir ensuite un contour qui enlace les deux enroulements.

#### Solution

Pour le champ admis dans l'énoncé, $\operatorname{div}\vec B=\mathrm dB_0/\mathrm dz$. Comme cette divergence est nulle et que le modèle ne fait pas dépendre $B_0$ du rayon, le champ est uniforme dans le cylindre. Le milieu étant homogène et linéaire, il en est de même pour $\vec H=\vec B/(\mu_0\mu_r)$, puis pour $\vec M=\chi\vec H$.

Orientons les deux courants de façon que leurs contributions s'ajoutent pour des valeurs positives. Un contour d'Ampère comporte un trajet axial sur toute la hauteur $\ell$ du matériau et un retour extérieur. Dans le modèle où l'on néglige la circulation extérieure, l'intégrale de $\vec H$ se réduit à $H_z\ell$. Le courant libre enlacé est la somme des ampères-tours :

$$H_z\ell=N_1 I_1+N_2 I_2.$$

La valeur du champ uniforme est alors

$$\boxed{B_0=\frac{\mu_0\mu_r}{\ell}(N_1 I_1+N_2 I_2).}$$

> [!PIEGE]
> Le champ extérieur négligé est une approximation pour ce calcul de circuit magnétique. Dans un cylindre fini, les lignes de $\vec B$ doivent se refermer : le champ de fuite ne peut pas être rigoureusement nul partout.

### Q24
> [!INDICATION]
> Distinguer le flux à travers une seule spire et le flux total lié à un enroulement. Repérer, dans ce dernier, le coefficient de chacun des courants.

#### Solution

Le noyau remplit presque toute la section $S=\pi R^2$ de chaque spire. Dans le modèle de Q23, une spire voit le flux $SB_0$. Pour la bobine 1, le flux total est donc

$$\Phi_1=\frac{\mu_0\mu_r S}{\ell}\left(N_1^2 I_1+N_1N_2 I_2\right).$$

On identifie cette expression à $L_1 I_1+M_0 I_2$. Pour la bobine 2, on multiplie le même flux d'une spire par $N_2$ et on identifie les coefficients dans $M_0 I_1+L_2 I_2$. Il vient

$$\boxed{L_i=\frac{\mu_0\mu_r\pi R^2}{\ell}N_i^2,}$$

$$\boxed{M_0=\frac{\mu_0\mu_r\pi R^2}{\ell}N_1N_2.}$$

Le signe positif de $M_0$ correspond à nos orientations concordantes. L'égalité $M_0=\sqrt{L_1L_2}$ exprime que, dans cette première approximation, tout le flux est commun. La suite introduit au contraire un couplage dépendant de la séparation : $M(z)=M_0f(z)$.

### Q25
> [!INDICATION]
> Une bobine « fermée sur elle-même » n'a pas de générateur en série, mais elle a une résistance et est soumise à une induction. Écrire la loi de la maille à flux mutuel variable dans le temps.

> [!INDICATION]
> À altitude fixée, seule la variation de $I_1$ intervient dans la dérivée du flux mutuel. Identifier séparément les coefficients du sinus et du cosinus dans l'équation du secondaire.

#### Solution

La résistance de la bobine 2 est $1/G$. Son flux lié est $L_2I_2+M(z)I_1$. La loi de Faraday, avec la convention d'orientation de Q24, conduit à

$$L_2\frac{\mathrm dI_2}{\mathrm dt}+\frac{I_2}{G}=-M(z)\frac{\mathrm dI_1}{\mathrm dt}.$$

Comme $I_1=I\cos(\omega t)$, le second membre vaut $M(z)\omega I\sin(\omega t)$. En régime forcé, on cherche la solution périodique, sans transitoire. Posons $x=\omega G L_2$ et écrivons la solution sous la forme demandée $I_2=I[\beta\sin(\omega t)-\alpha\cos(\omega t)]$. L'équation donne les deux relations

$$\begin{aligned}
x\beta-\alpha&=0,\\
\beta+x\alpha&=\omega GM(z).
\end{aligned}$$

En résolvant ce système,

$$\boxed{\beta(z)=\frac{\omega GM(z)}{1+(\omega G L_2)^2},}$$

$$\boxed{\alpha(z)=\frac{\omega^2G^2 L_2 M(z)}{1+(\omega G L_2)^2}.}$$

Le courant recherché est donc

$$\boxed{I_2(z,t)=I\frac{\omega GM(z)}{1+x^2}\left[\sin(\omega t)-x\cos(\omega t)\right].}$$

> [!METHODE]
> Vérifier le signe dans une limite simple : si la résistance devient négligeable à fréquence fixée, la partie alternative du flux total doit s'annuler. On retrouve bien $I_2\simeq-(M/L_2)I_1$ dans cette limite.

### Q26
> [!INDICATION]
> L'inductance mutuelle donne accès au flux du primaire à travers le secondaire. Utiliser deux positions voisines d'un tour pour relier une **différence de flux** à un champ latéral.

> [!INDICATION]
> Fermer les deux disques par la surface latérale d'un cylindre mince. Prendre le même sens $+\hat e_z$ pour définir le flux de chaque disque, puis tenir compte des normales sortantes.

#### Solution

On suppose les tours de la bobine 2 assez minces et rapprochés pour les assimiler à $N_2$ cercles de rayon $R$ à l'altitude $z$. Le champ de la bobine 1 est axisymétrique. Dans l'approximation des régimes quasi stationnaires magnétiques, le temps de propagation à travers le dispositif est négligeable devant la période électrique. À un instant donné, le flux $\phi$ du champ primaire à travers **un seul cercle** vaut alors

$$\phi(z,t)=\frac{M(z)I_1(t)}{N_2}.$$

Appliquons $\operatorname{div}\vec B=0$ au cylindre compris entre $z$ et $z+\mathrm dz$. Le flux sortant des bases vaut $\phi(z+\mathrm dz,t)-\phi(z,t)$. Sur la surface latérale, la normale est $+\hat e_r$ ; le flux sortant vaut, au premier ordre, $2\pi R\,\mathrm dz\, B_r(R,z,t)$. Le flux total est nul, d'où

$$B_r(R,z,t)=-\frac{1}{2\pi R}\frac{\partial\phi}{\partial z}.$$

La dérivation se fait à **instant fixé** : elle ne porte pas sur $I_1$. Il en résulte $B_r=-I_1 M_0 f'(z)/(2\pi R N_2)$. Avec la valeur approchée de $M_0$ de Q24, on trouve

$$\boxed{B_r(R,z,t)\simeq-\frac{\mu_0\mu_r N_1 R}{2\ell}\,I_1(t)f'(z).}$$

Ce bilan ne nécessite pas un champ axial uniforme sur chaque disque : c'est son **flux** que donne $M(z)$. En revanche, l'assimilation de tous les tours au même cercle doit être valable à l'échelle de variation de ce flux. Le modèle réintroduit les fuites par $f(z)$ ; conserver ici un champ partout purement axial ne permettrait pas d'expliquer la force cherchée.

> [!METHODE]
> Contrôle géométrique du signe : pour $I_1>0$, si le flux axial diminue quand on monte, une partie du flux doit **sortir par le côté**. Le champ radial au bord doit alors être positif.

### Q27
> [!INDICATION]
> Calculer d'abord la force instantanée. Dans $\mathrm d\vec\ell\times\vec B$, quelle composante du champ contribue à une force axiale sur tout le tour ?

> [!INDICATION]
> Pour la moyenne temporelle, ne pas multiplier les valeurs moyennes des courants. Repérer la composante de $I_2$ dont le produit avec $I_1$ a une moyenne non nulle.

#### Solution

Sur un tour du secondaire, $\mathrm d\vec\ell=R\,\mathrm d\theta\,\hat e_\theta$. La composante axiale du champ crée une force locale radiale, qui s'annule après intégration vectorielle sur le tour. C'est le champ **radial** qui donne une résultante axiale, car $\hat e_\theta\times\hat e_r=-\hat e_z$. En sommant sur les tours,

$$F_z=-2\pi R N_2 I_2 B_r.$$

Grâce à la relation de flux établie en Q26, cette formule prend la forme particulièrement simple $F_z=I_1I_2 M'(z)$. À altitude fixe, $M'$ est constant pendant la moyenne. Or la moyenne de $\cos(\omega t)\sin(\omega t)$ est nulle et celle de $\cos^2(\omega t)$ vaut $1/2$. Puisque $I$ est l'amplitude du courant imposé,

$$\langle I_1I_2\rangle=-\frac{I^2}{2}\alpha(z).$$

Avec les expressions de Q25, la force moyenne s'écrit

$$\langle F_z\rangle=-\frac{I^2}{2}\frac{\omega^2G^2 L_2}{1+(\omega G L_2)^2}\,M(z)M'(z).$$

En revenant à $f$ et à $x=\omega G L_2$, la réponse vectorielle est

$$\boxed{\langle\vec F\rangle=-\frac{I^2M_0^2}{2L_2}\frac{x^2}{1+x^2}f(z)f'(z)\,\hat e_z.}$$

Le produit moyen des courants est négatif, tout comme $M'$ là où le couplage diminue : **la force moyenne est une répulsion vers le haut**. Sa dépendance en altitude est proportionnelle à $-\mathrm d(f^2)/\mathrm dz$. Une faible pente du couplage donne donc une faible force, même si le couplage lui-même reste appréciable.

Si la bobine se déplace lentement à l'échelle d'une période électrique, on peut comparer cette force moyenne au poids. Une altitude d'équilibre exige $\langle F_z\rangle=mg$. Pour qu'il y ait rappel vertical, la force moyenne doit être supérieure au poids juste sous l'équilibre et inférieure juste au-dessus. Une pente strictement négative de $\langle F_z\rangle$ à l'équilibre suffit à vérifier cette condition. La décroissance de $f$ seule ne renseigne pas suffisamment sur celle de $f|f'|$ pour garantir cette stabilité.

## Bilan

- **Choisir ce qui se conserve.** Dans le capillaire, le débit volumique est commun aux sections successives, mais la pression décroît. Un bilan des forces explique cette décroissance ; un bilan de puissance en donne le coût pour le cœur.
- **Séparer moment et énergie.** Dans le magnétron, la force magnétique change le moment cinétique sans travailler. Le moment détermine la vitesse azimutale ; l'énergie restante détermine le mouvement radial. C'est la vitesse radiale, non la vitesse totale, qui s'annule au seuil de contact.
- **Passer d'un flux à une force.** Pour les bobines, $M$ fixe le flux induit, tandis que $M'$ fixe la conversion du produit des courants en force axiale. Il faut donc connaître à la fois la variation spatiale du couplage et le déphasage temporel des courants.
- **Vérifier les signes par un effet observable.** La pression la plus élevée doit être en amont, une charge négative est accélérée vers le potentiel le plus élevé, et une diminution du flux axial à travers des disques successifs doit s'accompagner d'un flux latéral sortant.
