# Centrale-Supélec PSI — Physique-chimie 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4d0c365f2e65f979552a99126aac24d95d8aed9c#diff-c984f7190c450dcc2e37c9a0d259cbd5e9b4e156561caf1f5a88b8eb439aac57) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures avec calculatrice, étudie la conception d'une éolienne. Les 38 questions portent successivement sur les besoins du parc automobile électrique, la puissance mécanique d'une éolienne Darrieus H, la conversion électromagnétique et la protection des aimants contre la corrosion. Les lectures graphiques (documents 3 et 5, figures 6 et 7) sont approximatives et signalées comme telles.

## Partie I — Enjeux énergétiques

### Q1
#### Solution

Le parc compte 32,5 millions de voitures. À kilométrages inchangés, la distance annuelle à parcourir est

$$d=12{,}7\times10^6\times8935+19{,}8\times10^6\times15910
\simeq 4{,}285\times10^{11}\ \mathrm{km}.$$

Si $c$ est la consommation électrique à la prise, le **supplément d'énergie électrique** est

$$\boxed{\Delta E=dc=85{,}7\ \mathrm{TWh}\times
\frac{c}{20\ \mathrm{kWh}/(100\ \mathrm{km})}}.$$

Il s'agit d'une normalisation : la consommation de 20 kWh aux 100 km n'est pas une donnée du document 1, mais elle se recoupe avec ses données. Les voitures particulières consomment $43{,}8\times0{,}80\times0{,}62\simeq21{,}7$ Mtep de carburant (« plus de 80 % » pour la route : borne basse retenue), soit $21{,}7\times10^6\times42\ \mathrm{GJ}\simeq9{,}1\times10^{17}\ \mathrm J\simeq253$ TWh (1 TWh $=3{,}6\times10^{15}$ J), ce qui représente 47 % de la production de 2019 si l'on ne corrige pas des rendements (borne haute).

Les consommations unitaires donnent un volume voisin, $8{,}3\times10^9$ L d'essence et $1{,}9\times10^{10}$ L de gazole, soit environ 9 kWh par litre. Une chaîne de traction électrique (rendement de l'ordre de 75 %, recharge comprise) consomme environ trois fois moins d'énergie finale qu'une chaîne thermique (de l'ordre de 25 %) : $253/3\simeq85$ TWh, ce qui retrouve la valeur ci-dessus.

Une méthode documentaire qui ne nécessite pas $c$ consiste à intégrer la courbe $p_1(t)$ du document 3 pour un million de voitures. En assimilant le jour représenté à un jour moyen de l'année :

$$\Delta E\simeq 32{,}5\times365\int_0^{24\,\mathrm h}p_1(t)\,\mathrm dt.$$

L'aire sous les courbes du document 3 est de l'ordre de 7 GWh par jour pour un million de véhicules (lecture grossière, à ± 15 % près), soit $32{,}5\times365\times7\ \mathrm{GWh}\simeq80$ TWh par an : même ordre de grandeur. Le supplément d'énergie électrique est donc d'environ **85 TWh par an**, soit **environ 16 %** des 537,7 TWh produits en 2019 (≈ 23 % de la production nucléaire, qui fait 70,6 % du total ; ≈ 2,5 fois la production éolienne, 6,3 % du total), avant majoration d'environ 2,2 % du besoin pour les pertes de transport. C'est une puissance moyenne supplémentaire d'environ $85{,}7\ \mathrm{TWh}/8760\ \mathrm h\simeq9{,}8$ GW. **Oui, il faudrait créer de nouvelles unités de production** (sauf à supprimer d'autres usages ou les exportations), et la puissance disponible à l'heure de pointe est une contrainte supplémentaire (Q2). L'électricité supplémentaire remplace du carburant : ce n'est pas un supplément égal d'énergie finale tous usages confondus (l'énergie finale totale diminue d'environ 170 TWh).

### Q2
#### Solution

Soit $p_{1,\max}$ la pointe de la courbe d'un million de voitures, sans pilotage. Pour le parc entier :

$$\boxed{P_{\mathrm{cr}}=32{,}5\,p_{1,\max}}.$$

Sur le document 3, la pointe du soir (vers 19 h) vaut environ 0,86 GW pour le scénario « Forte », 0,69 GW pour « Crescendo » et 0,66 GW pour « Opera » (lectures à ± 0,03 GW près). Dans le cas le plus contraignant,

$$\boxed{P_{\mathrm{cr}}\simeq32{,}5\times0{,}86\ \mathrm{GW}\simeq28\ \mathrm{GW}}$$

(21 à 22 GW pour les deux autres scénarios), soit plus du double de la puissance maximale atteinte en 2019 par tout le parc éolien français (13,3 GW, document 4).

Pour des machines de diamètre $D$ et de puissance nominale $P_n$, disposées en maillage carré au pas $bD$, il faut, **si elles fonctionnent toutes au nominal**, environ $P_{\mathrm{cr}}/P_n$ machines. L'emprise est donc

$$\boxed{S_{\mathrm{parc}}\simeq\frac{P_{\mathrm{cr}}}{P_n}(bD)^2}.$$

Le document 4 donne $b$ de 6 à 10, voire 15. Pour exprimer l'ordre de grandeur en unités pratiques :

$$S_{\mathrm{parc}}\simeq 1{,}63\times10^4\ \mathrm{km^2}
\frac{p_{1,\max}}{1\ \mathrm{GW}}
\left(\frac b{10}\right)^2
\left(\frac D{100\ \mathrm m}\right)^2
\frac{2\ \mathrm{MW}}{P_n}.$$

Pour des rapports unitaires, cela représente environ 3 % de la France métropolitaine ($S_F=550\,000\ \mathrm{km^2}$).

Le document 5 donne par exemple 100 m de diamètre pour 3 MW (éolienne terrestre de 2010) et 150 m pour 10 MW. Avec $P_{\mathrm{cr}}=28$ GW, une machine de 3 MW et $b=10$, il faut environ 9 300 machines occupant chacune $(1\ \mathrm{km})^2$ :

$$\boxed{S_{\mathrm{parc}}\simeq9\times10^3\ \mathrm{km^2}\simeq1{,}7\ \%\ \text{de}\ S_F}.$$

Avec $b=15$, la surface est multipliée par 2,25 : environ 21 000 km², soit 3,8 %. Avec 10 MW et 150 m, on trouve environ 6 300 km² ($b=10$) et 14 000 km² ($b=15$), car le rapport $D^2/P_n$, de l'ordre de 3 000 m² par MW, varie peu d'une machine à l'autre. L'ordre de grandeur est donc de **1 à 4 % du territoire** ; c'est un espacement de machines, non une surface entièrement artificialisée.

Si le critère est l'**énergie annuelle**, la puissance à installer est plutôt $\Delta E/(8760\ \mathrm h\times0{,}247)$, soit environ 40 GW pour 85,7 TWh : environ 13 000 machines de 3 MW, soit $1{,}3\times10^4\ \mathrm{km^2}$ pour $b=10$. **Aucun de ces deux dimensionnements ne garantit la pointe par vent nul** : pilotage de la recharge, stockage, échanges ou autres moyens de production sont nécessaires.

## Partie II — Conversion énergie éolienne en énergie mécanique – éolienne type Darrieus

### Q3
#### Solution

Si les fréquences de vent mesurées sont représentatives de l'année, la moyenne temporelle s'obtient en pondérant chaque puissance par la fraction de temps correspondante :

$$\overline P=0{,}37\times867+0{,}54\times5320+0{,}09\times10236
\simeq 4{,}1\ \mathrm{kW}.$$

$$\boxed{E_{\mathrm{an}}=\overline P\times8760\ \mathrm h\simeq36\ \mathrm{MWh}}.$$

Il s'agit d'une extrapolation, non d'une mesure annuelle.

### Q4
#### Solution

À chaque position, tracer $\vec v_0$ vers $+x$, de norme $(1-a)v_\infty=3{,}78\ \mathrm{m\,s^{-1}}$, et $-\vec u$ tangent au cercle dans le sens horaire, de norme $\lambda v_\infty=14{,}4\ \mathrm{m\,s^{-1}}$. La diagonale du parallélogramme est

$$\boxed{\vec w=(v_0+R\omega\sin\theta)\vec e_x-R\omega\cos\theta\,\vec e_y}.$$

Ainsi, en haut du cercle $\vec w$ est dirigé vers la droite, en bas vers la gauche ; au point le plus à droite, il est dirigé vers le bas et la droite.

### Q5
#### Solution

La décomposition $\vec e_x=\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta$ donne, avec $\lambda_0=R\omega/v_0=\lambda/(1-a)$,

$$\vec w=v_0\cos\theta\,\vec e_r-v_0(\lambda_0+\sin\theta)\vec e_\theta.$$

La base étant orthonormée, la somme des carrés des composantes donne

$$\boxed{w=v_0\sqrt{1+2\lambda_0\sin\theta+\lambda_0^2}}.$$

### Q6
#### Solution

Dans l'angle orienté de $\vec e_\theta$ vers $-\vec w$, la direction transverse positive est $-\vec e_r$. Ainsi $w\sin\alpha=v_0\cos\theta$ et $w\cos\alpha=v_0(\lambda_0+\sin\theta)$. D'où

$$\boxed{\tan\alpha=\frac{\cos\theta}{\lambda_0+\sin\theta}}.$$

Comme $\lambda_0\simeq3{,}81>1$, on a toujours $\cos\alpha>0$.

### Q7
#### Solution

La courbe est $2\pi$-périodique et du signe de $\cos\theta$. La dérivée de $\tan\alpha$ est

$$-\frac{1+\lambda_0\sin\theta}{(\lambda_0+\sin\theta)^2}.$$

Aux extrema, $\sin\theta=-1/\lambda_0$, donc $|\tan\alpha|=1/\sqrt{\lambda_0^2-1}$. Ainsi,

$$\boxed{|\alpha|\leq\arcsin(1/\lambda_0)\simeq15{,}2^\circ}.$$

Sur un tour, la courbe part de $14{,}7^\circ$, passe par zéro à $90^\circ$, atteint son minimum à $195{,}2^\circ$, repasse par zéro à $270^\circ$, atteint son maximum à $344{,}8^\circ$ et revient à sa valeur initiale.

### Q8
#### Solution

La vitesse relative varie de $R\omega-v_0$ à $R\omega+v_0$, soit de 10,6 à 18,2 m/s. Le nombre de Reynolds pertinent est

$$Re=\frac{\rho_{\mathrm{air}}w\ell}{\eta_{\mathrm{air}}}
\simeq 3{,}2\times10^5\ \text{à}\ 5{,}5\times10^5.$$

Il faut donc utiliser la polaire à $5\times10^5$. Pour le profil symétrique, la portance change de signe avec l'incidence. On assimile sa partie centrale à une droite par l'origine et l'on néglige la traînée devant la **valeur absolue** de la portance aux incidences modérées non nulles. La pente s'estime par $\Delta C_L/\Delta\alpha$, avec $\alpha$ en radians.

Sur la courbe à $5\times10^5$ de la figure 6, $C_L$ vaut environ 1,0 pour 10°, soit une pente d'environ 0,10 par degré ($5{,}7\ \mathrm{rad^{-1}}$), voisine de la valeur $2\pi\simeq6{,}28\ \mathrm{rad^{-1}}$ du profil mince ; la valeur donnée en Q12 fixe cette estimation :

$$\boxed{k\simeq6{,}3\ \mathrm{rad^{-1}}\quad (0{,}11\ \text{par degré})}.$$

L'incidence reste dans l'intervalle $|\alpha|\leq15{,}2^\circ$ de Q7, où la polaire est quasi linéaire et où $C_D$ (de l'ordre de 0,01) est petit devant $|C_L|$ (jusqu'à 1,2). L'approximation $C_D\ll |C_L|$ n'est pas uniforme : à incidence nulle, $C_L=0$ mais la traînée subsiste. La linéarisation devient aussi discutable à l'approche du décrochage.

### Q9
#### Solution

La normale extérieure est $\vec n=\cos\alpha\,\vec e_r+\sin\alpha\,\vec e_\theta$. Avec $S=L\ell$ et sans traînée :

$$\boxed{\vec F_1=\frac12\rho_{\mathrm{air}}S w^2 k\alpha
\left(\cos\alpha\,\vec e_r+\sin\alpha\,\vec e_\theta\right)}.$$

La composante radiale charge la structure mais a un moment nul sur $Oz$. La composante tangentielle est **motrice ou nulle** puisque $\alpha\sin\alpha\geq0$.

### Q10
#### Solution

Le moment axial vaut exactement, dans le modèle de portance linéaire,

$$\mathcal M_{z,1}=R F_{1,\theta}=\frac12\rho_{\mathrm{air}}S R k w^2\alpha\sin\alpha.$$

Pour obtenir la forme annoncée, il faut en outre utiliser les **petits angles** : $\alpha\sin\alpha\simeq\tan^2\alpha$. Avec Q5 et Q6, on obtient $\mathcal M_{z,1}\simeq\kappa f(\theta)$, où

$$f(\theta)=(1+2\lambda_0\sin\theta+\lambda_0^2)
\frac{\cos^2\theta}{(\lambda_0+\sin\theta)^2},$$

$$\boxed{\kappa=\frac12\rho_{\mathrm{air}}S R k(1-a)^2v_\infty^2}.$$

### Q11
#### Solution

Les moments s'ajoutent sur le même axe et les azimuts des trois pales sont décalés de $2\pi/3$. Dans le modèle approché :

$$\boxed{\Gamma_z=\kappa\sum_{n=0}^{2} f\left(\theta+\frac{2n\pi}{3}\right)=\kappa F(\theta)}.$$

### Q12
#### Solution

À vitesse angulaire constante, la moyenne temporelle est la moyenne angulaire. On peut calculer $\langle F\rangle$ sans la figure 7, par moyenne numérique de $3f$ à angles régulièrement espacés sur un tour. Pour $\lambda_0=2{,}4/0{,}63$, on trouve $\langle F\rangle\simeq1{,}58$, en accord avec la courbe $\lambda_0=3{,}8$ de la figure 7, qui oscille entre 1,56 et 1,60. Ainsi,

$$\mathcal P=\frac12\rho_{\mathrm{air}}S k\lambda(1-a)^2v_\infty^3\langle F\rangle.$$

Avec $S=3{,}60\ \mathrm{m^2}$, on trouve $\kappa\simeq778\ \mathrm{N\,m}$ et $\omega=3{,}60\ \mathrm{rad\,s^{-1}}$, d'où

$$\boxed{\mathcal P=\omega\kappa\langle F\rangle\simeq4{,}4\ \mathrm{kW}}.$$

À ce vent, après conversion électrique de rendement suffisant, on peut par exemple alimenter un chauffe-eau de 2 kW.

### Q13
#### Solution

Sans éolienne, la section frontale du cylindre face au vent est $A=2RL$. Le débit d'énergie cinétique est l'énergie cinétique incidente par unité de temps, soit le débit massique $\rho_{\mathrm{air}}A v_\infty$ multiplié par l'énergie cinétique massique :

$$\boxed{D_{E_c}=\frac12\rho_{\mathrm{air}}(2RL)v_\infty^3\simeq8{,}3\ \mathrm{kW}}.$$

### Q14
#### Solution

Le coefficient de puissance rapporte la puissance mécanique moyenne extraite au débit d'énergie cinétique incident de Q13 :

$$\boxed{\eta=\frac{\mathcal P}{D_{E_c}}
=\frac{k\ell}{2R}\lambda(1-a)^2\langle F\rangle\simeq0{,}53}.$$

La moyenne $\langle F\rangle$ dépend de $\lambda/(1-a)$. Le résultat est inférieur à l'unité et à la valeur de référence de Betz, $16/27$. Le modèle néglige notamment la traînée ; ce coefficient n'est ni le rendement du générateur ni le facteur de charge annuel.

### Q15
#### Solution

La permutation des trois pales laisse le couple invariant après un tiers de tour (la figure 7 montre trois périodes sur 360°). Outre la composante continue, les fréquences possibles sont

$$\boxed{f_m=\frac{3m\omega}{2\pi}=\frac{3m\lambda v_\infty}{2\pi R},\qquad m=1,2,\ldots}.$$

À $\lambda=2{,}4$ fixé, la fondamentale va de 0 à **4,58 Hz** pour la plage de vent indiquée et l'harmonique de rang $m$ jusqu'à $4{,}58m$ Hz. À l'arrêt il n'y a pas d'oscillation.

### Q16
#### Solution

La traînée est dirigée selon $\vec w/w$. La puissance qu'elle communique à une pale est

$$P_D=\vec F_D\cdot\vec u
=-\frac12\rho_{\mathrm{air}}S C_D w R\omega\,(R\omega+v_0\sin\theta).$$

Puisque $\lambda_0>1$, la dernière parenthèse est strictement positive. Pour $C_D>0$, la puissance est **négative en chaque position**, donc aussi en moyenne sur un tour. À cinématique et portance données, la traînée réduit la puissance disponible.

## Partie III — Générateur

### III.A

### Q17
#### Solution

Dans le fer de perméabilité infinie, $\vec H$ est négligeable. Un contour d'Ampère traversant l'entrefer dans un sens puis en retour dans le même demi-espace, sans enlacer de courant, donne la même composante radiale aux deux traversées. Les champs des deux demi-espaces sont opposés par symétrie. Sur un contour traversant les deux demi-espaces et enlaçant un brin de la spire, les deux contributions à la circulation de $\vec H$ s'ajoutent : $2eB_0/\mu_0=I$. Donc

$$\boxed{B_0=\frac{\mu_0 I}{2e}}.$$

Pour la normale de la spire orientée vers $+x$ par la règle de la main droite, le champ est **sortant pour $\cos\theta>0$, rentrant pour $\cos\theta<0$**. Inverser le courant inverse tous les sens.

### Q18
#### Solution

La deuxième spire donne un champ sortant pour $\sin\theta>0$. La somme des deux composantes radiales est

$$B(\theta)=B_0\big[\operatorname{sgn}(\cos\theta)+\operatorname{sgn}(\sin\theta)\big].$$

Le tracé est formé de **quatre paliers** :

| Intervalle angulaire | $(0,\pi/2)$ | $(\pi/2,\pi)$ | $(\pi,3\pi/2)$ | $(3\pi/2,2\pi)$ |
|---|---:|---:|---:|---:|
| $B(\theta)$ | $2B_0$ | $0$ | $-2B_0$ | $0$ |

Les discontinuités correspondent aux brins idéalisés ; le motif est périodique.

### Q19
#### Solution

Dans les conditions de puissance et tension constantes indiquées,

$$I=\frac PU=\frac{5000}{230}\ \mathrm A\simeq21{,}7\ \mathrm A.$$

L'amplitude spatiale de (III.2) vaut

$$\boxed{B_0(I)=\frac{N\mu_0 I}{2e}\simeq0{,}14\ \mathrm T}.$$

### III.B

### Q20
#### Solution

Il suffit de **reproduire le premier bobinage en le tournant de $+\pi/2$ autour de $Oz$**, en conservant le sens d'enroulement et la convention de courant. Son maximum passe ainsi de $+x$ à $+y$.

### Q21
#### Solution

Le coefficient de $\sin\theta$ dans le champ total doit être proportionnel à $\sin(\omega_s t)$, celui de $\cos\theta$ à $\cos(\omega_s t)$. Par la formule du cosinus d'une différence :

$$\boxed{\phi_2=\pi/2\pmod{2\pi}}.$$

On obtient $\vec B_s=B_t\cos(\theta-\omega_s t)\vec e_r$ avec

$$\boxed{B_t=\frac{N\mu_0 I_s}{2e}}.$$

### III.C

### Q22
#### Solution

Le volume de l'entrefer vaut $V_e\simeq\pi D_i e L_r$. On intègre $|\vec B_r+\vec B_s|^2/(2\mu_0)$ dans ce volume. La moyenne angulaire d'un cosinus carré vaut $1/2$, et celle du produit des deux cosinus vaut $\cos(\phi_r-\phi_s)/2$. D'où

$$\boxed{\mathcal E_{\mathrm{mag}}=
\frac{\pi D_i eL_r}{4\mu_0}
\left[B_r^2+B_t^2+2B_rB_t\cos(\phi_r-\phi_s)\right]}.$$

Ici $B_t=N\mu_0 I_s/(2e)$.

### Q23
#### Solution

On dérive par rapport à $\phi_r$ à courants statoriques fixés, donc à $\phi_s$ fixé. Posons $K_g=\pi N D_i L_r B_r/4$. Le seul terme variable est le terme croisé :

$$\boxed{\Gamma=-K_g I_s\sin(\phi_r-\phi_s)}.$$

Pour $0<\phi_r-\phi_s<\pi$, ce couple s'oppose à la rotation positive.

### Q24
#### Solution

La valeur absolue est maximale pour $|\sin\delta|=1$ :

$$|\Gamma|_{\max}=\frac{\pi N D_i L_r B_r I_s}{4}.$$

Le résultat est de $3{,}30\ \mathrm{N\,m}$ par tour effectif de bobinage. **Avec $N=21$ comme en Q19, $|\Gamma|_{\max}\simeq69\ \mathrm{N\,m}$.** À défaut de reconduire cette donnée, le résultat reste proportionnel à $N$.

### III.D

### Q25
#### Solution

Les flux rotoriques liés aux deux enroulements en quadrature ont pour expressions $K_g\cos\phi_r$ et $K_g\sin\phi_r$ : le flux est maximal quand le champ rotorique et l'axe du bobinage sont alignés. L'amplitude est proportionnelle au nombre de tours, à $B_r$ et à la surface caractéristique $D_iL_r$. La loi de Faraday $E=-\mathrm d\Phi/\mathrm dt$ donne bien

$$E_1=K_g\omega_r\sin\phi_r,$$

$$E_2=-K_g\omega_r\cos\phi_r.$$

### Q26
#### Solution

Prenons les amplitudes **crêtes** en convention $\operatorname{Re}(\underline X e^{j\omega_r t})$, avec $\phi_r=\omega_r t+\phi_{r0}$. L'impédance série d'une phase est $Z=R_\Sigma+j\omega_rL$, où $R_\Sigma=R+R_u$. En posant $E_m=K_g\omega_r$, la loi des mailles donne

$$\boxed{\underline I_1=\frac{-j E_m e^{j\phi_{r0}}}{Z}}.$$

$$\boxed{\underline I_2=\frac{-E_m e^{j\phi_{r0}}}{Z}=-j\underline I_1}.$$

### Q27
#### Solution

Soient $\chi=\arg Z$ et $I_s=E_m/|Z|$. Dans le temps, $I_1=I_s\sin(\phi_r-\chi)$ et $I_2=-I_s\cos(\phi_r-\chi)$. En sommant leurs champs :

$$\boxed{\vec B_s=\frac{N\mu_0 I_s}{2e}\sin(\phi_r-\chi-\theta)\vec e_r}.$$

La direction du maximum est $\phi_s=\phi_r-\chi-\pi/2$. Ainsi $\sin\delta=\cos\chi$ et Q23 donne le couple résistant

$$\boxed{\Gamma=-K_g I_s\cos\chi
=-\frac{K_g^2\omega_r R_\Sigma}{R_\Sigma^2+(\omega_r L)^2}}.$$

### Q28
#### Solution

En régime établi, sans pertes mécaniques, le couple de l'air compense le couple électromagnétique. Pour les deux phases identiques, avec $I_{\mathrm{eff}}$ le courant d'une phase :

$$\Gamma_{\mathrm{air}}=\frac{2(R_u+R)I_{\mathrm{eff}}^2}{\omega_r}.$$

Ici $\omega_r=2\pi\times50\ \mathrm{rad\,s^{-1}}$. Si les **5 kW sont reçus par la résistance $R_u$ du schéma d'une phase**, $I_{\mathrm{eff}}=5000/230=21{,}74\ \mathrm A$. Il faut fournir par phase 5 kW utiles et 473 W de pertes Joule :

$$\boxed{\Gamma_{\mathrm{air}}\simeq+34{,}8\ \mathrm{N\,m}\quad\text{pour les deux enroulements}}.$$

Si « 5 kW » désigne au contraire la **puissance utile totale du générateur**, chaque phase fournit 2,5 kW sous 230 V, soit 10,87 A. Le même bilan donne alors **$+16{,}7\ \mathrm{N\,m}$**. Enfin, si un **seul enroulement** est chargé à 5 kW, $(5000+473)/(2\pi\times50)\simeq+17{,}4\ \mathrm{N\,m}$. Le sujet ne précise pas laquelle de ces lectures est visée ; les deux dernières donnent environ $17\ \mathrm{N\,m}$.

### Q29
#### Solution

Avec $p$ paires de pôles, un tour mécanique fait défiler $p$ périodes du champ devant le stator. La pulsation électrique est $p\omega_r$. Il faut donc

$$\boxed{\omega_r=\frac{2\pi f}{p}\simeq26{,}2\ \mathrm{rad\,s^{-1}}
\quad (250\ \mathrm{tr\,min^{-1}})}.$$

Dans $\cos(p\theta-\phi_r)$, $\phi_r$ est désormais la **phase électrique**, égale à $p$ fois l'angle mécanique à une constante près. Le bobinage doit être sensible à cette répartition polaire.

## Partie IV — Aimants des rotors

### IV.A — Extraction du néodyme

### Q30
#### Solution

La tonne de minerai contient 600 à 700 kg d'oxydes de terres rares, dont 15 % de $\mathrm{Nd_2O_3}$, soit 90 à 105 kg de cet oxyde. La fraction massique du néodyme dans l'oxyde vaut

$$x_{\mathrm{Nd}}=\frac{2M_{\mathrm{Nd}}}{2M_{\mathrm{Nd}}+3M_{\mathrm O}}
=\frac{288{,}4}{336{,}4}\simeq0{,}857.$$

La masse de néodyme contenue dans le minerai est donc **comprise entre 77 et 90 kg**.

### IV.B — Corrosion des aimants

### Q31
#### Solution

| Espèce stable sur la figure B | Nombre d'oxydation du fer | Domaine à porter sur la figure |
|---|---:|---|
| $\mathrm{Fe(s)}$ | 0 | Immunité, aux bas potentiels |
| $\mathrm{Fe^{2+}}$ | $+\mathrm{II}$ | Corrosion, fer dissous |
| $\mathrm{Fe^{3+}}$ | $+\mathrm{III}$ | Corrosion, partie acide et oxydante |
| $\mathrm{Fe_2O_3(s)}$ | $+\mathrm{III}$ | Passivation, si l'oxyde forme une couche protectrice |

Dans l'oxyde, l'électroneutralité impose $2n_{\mathrm{Fe}}+3(-2)=0$.

### Q32
#### Solution

Pour la dissolution en fer(II), les deux bilans en milieu acide sont

$$\mathrm{Fe(s)}+2\mathrm{H^+}\longrightarrow\mathrm{Fe^{2+}}+\mathrm{H_2(g)},$$

$$\mathrm{Fe(s)}+\tfrac12\mathrm{O_2}+2\mathrm{H^+}
\longrightarrow\mathrm{Fe^{2+}}+\mathrm{H_2O}.$$

Avec les états standard du sujet, $\log_{10}K^\circ=n\Delta E^\circ/(0{,}06\ \mathrm V)$ et $n=2$ dans chaque bilan. On obtient respectivement

$$\boxed{K^\circ_1=10^{2(0+0{,}44)/0{,}06}\simeq4{,}6\times10^{14}}$$

et

$$\boxed{K^\circ_2=10^{2(1{,}23+0{,}44)/0{,}06}\simeq4{,}6\times10^{55}}.$$

Ces réactions sont thermodynamiquement très favorables, surtout avec le dioxygène ; cela ne fixe pas leur vitesse. Si l'oxydation se poursuit jusqu'au fer(III) soluble en milieu suffisamment acide et oxygéné, le bilan ultime est

$$\mathrm{Fe}+\tfrac34\mathrm{O_2}+3\mathrm{H^+}
\longrightarrow\mathrm{Fe^{3+}}+\tfrac32\mathrm{H_2O}.$$

Le passage additionnel de Fe(II) à Fe(III) ajoute $(1{,}23-0{,}77)/0{,}06$ à $\log_{10}K^\circ_2$, d'où $K^\circ\simeq2{,}2\times10^{63}$ pour ce dernier bilan.

### Q33
#### Solution

À l'anode : $\mathrm{Fe(s)}\longrightarrow\mathrm{Fe^{2+}}+2e^-$. À la cathode :

$$\mathrm{O_2(aq)}+2\mathrm{H_2O}+4e^-\longrightarrow4\mathrm{OH^-}.$$

Le bilan est

$$\boxed{2\mathrm{Fe(s)}+\mathrm{O_2(aq)}+2\mathrm{H_2O}
\longrightarrow2\mathrm{Fe^{2+}}+4\mathrm{OH^-}}.$$

La **zone 1**, pauvre en dioxygène, est l'anode ; la **zone 2**, mieux aérée en périphérie, est la cathode. Les électrons circulent dans le fer de 1 vers 2. Dans la goutte, les ions $\mathrm{Fe^{2+}}$ se déplacent depuis 1 vers 2 et les ions $\mathrm{OH^-}$ depuis 2 vers 1 ; leur rencontre peut provoquer une précipitation.

### Q34
#### Solution

La branche anodique démarre à l'équilibre du fer :

$$E_a=-0{,}44+\frac{0{,}06}{2}\log_{10}(10^{-6})=-0{,}62\ \mathrm V.$$

À pH 7 et sous 1 bar de dioxygène, le potentiel d'équilibre du dioxygène vaut $1{,}23-0{,}06\times7=0{,}81\ \mathrm V$. Le seuil cathodique estimé, surtension incluse, est $E_c'=0{,}81-0{,}50=0{,}31\ \mathrm V$.

Tracer $i_a>0$ croissant à droite de $E_a$, et $i_c<0$ de plus en plus négatif à gauche de $E_c'$. Le potentiel mixte vérifie $i_a=-i_c$. **Avec des branches symétriques**, il est au milieu des seuils :

$$\boxed{E_c=\frac{E_a+E_c'}{2}\simeq-0{,}16\ \mathrm V}.$$

### Q35
#### Solution

Le film d'eau salée en milieu marin conduit mieux les ions. Sa résistance est plus faible, les branches de polarisation sont plus pentues et le courant de corrosion est plus élevé, toutes choses égales par ailleurs. **La corrosion est donc plus rapide en milieu marin.**

### IV.C — Protection des aimants

### Q36
#### Solution

Pour $\mathrm{Ni^{2+}}+2e^-\longrightarrow\mathrm{Ni(s)}$, il faut deux faradays par mole de nickel. Le dépôt de volume $S_rh$ a pour masse $\rho_{\mathrm{Ni}}S_rh\simeq28{,}0\ \mathrm g$. Si tout le courant sert au nickelage :

$$\boxed{\Delta t=\frac{2\mathcal F\rho_{\mathrm{Ni}}S_rh}{M_{\mathrm{Ni}}I}
\simeq2{,}3\times10^4\ \mathrm s\simeq6{,}4\ \mathrm h}.$$

### Q37
#### Solution

À $C_0=1\ \mathrm{mol\,L^{-1}}$, le potentiel d'équilibre du nickel est $-0{,}25\ \mathrm V$, donc la surtension vaut $E_C-E_{\mathrm{eq}}=-0{,}25\ \mathrm V$. La loi fournie donne

$$|j_{\mathrm{Ni}}|=10^{-(\eta_{\mathrm{Ni}}+0{,}30)/0{,}15}
\simeq0{,}464\ \mathrm{A\,dm^{-2}},$$

où les potentiels sont exprimés en volts. Le courant partiel de dépôt est de 2,92 A. Pendant la durée de Q36, on obtient

$$\boxed{h_{\mathrm{réel}}=h\frac{|j_{\mathrm{Ni}}|S_r}{I}
\simeq37\ \mu\mathrm m}.$$

Le rendement faradique est d'environ 73 %. L'autre réaction cathodique possible est **$2\mathrm{H^+}+2e^-\longrightarrow\mathrm{H_2}$** : à pH 4,5 son potentiel d'équilibre est $-0{,}27\ \mathrm V$, supérieur au potentiel imposé.

### Q38
#### Solution

Les potentiels standard sont ordonnés selon $\mathrm{Zn^{2+}/Zn}<\mathrm{Fe^{2+}/Fe}<\mathrm{Ni^{2+}/Ni}$. Le nickel intact protège par effet barrière. Une fissure met en contact électrique deux métaux exposés au même électrolyte.

Pour construire le diagramme de polarisation du couplage, tracer, dans l'ordre usuel de noblesse, les courbes de courant net croissant de chaque métal, chacune nulle à son propre potentiel de corrosion. Au potentiel commun, **la somme des courants est nulle** :

| Couple | Intersection à construire | Conséquence |
|---|---|---|
| Fer–nickel | $i_{\mathrm{Fe}}=-i_{\mathrm{Ni}}>0$ | Fer anodique dans la fissure, réduction de l'oxydant sur le nickel |
| Zinc–fer | $i_{\mathrm{Zn}}=-i_{\mathrm{Fe}}>0$ | Zinc anodique, fer cathodique |

**Le nickel fissuré ne protège plus le fer** ; une grande cathode de nickel face à une petite anode de fer peut même concentrer l'attaque. **Le zinc fissuré protège encore le fer en se consommant**, tant qu'il reste du zinc actif en contact électrique.

## Bilan

À 6 m/s, le modèle des trois pales donne environ **4,4 kW mécaniques** pour **8,3 kW incidents**. La production annuelle extrapolée des mesures, **36 MWh**, relève d'une moyenne sur la distribution des vents et non d'un calcul à vent fixé. Le générateur exerce un couple résistant dont la puissance compense puissance utile et pertes ; la protection chimique de ses aimants dépend à la fois de la continuité du dépôt et de la noblesse du métal choisi.
