# Centrale-Supélec PSI — Physique-chimie 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4d0c365f2e65f979552a99126aac24d95d8aed9c#diff-21dfd8ce60fa17b29c82e808c6aeea0cc62d864011a688763f568e83f332b3b9) |

## Présentation du sujet

Comment passer d'un vent de vitesse donnée à une puissance électrique utilisable, et que faut-il protéger pour que la machine dure ? Le sujet répond à ces questions à quatre échelles.

| Partie | Questions | Travail demandé |
|---|---|---|
| I. Enjeux énergétiques | Q1–Q2 | Estimer une énergie annuelle, une pointe de consommation et une emprise au sol à partir de documents |
| II. Rotor Darrieus | Q3–Q16 | Construire un triangle de vitesses, projeter une force aérodynamique et moyenner un couple |
| III. Générateur | Q17–Q29 | Relier champ d'entrefer, énergie magnétique, couple et puissance active de deux circuits déphasés |
| IV. Aimants | Q30–Q38 | Suivre un bilan de matière, identifier une pile de corrosion et calculer un dépôt électrolytique |

**Gestion des 4 heures.** Le sujet conseille de ne pas dépasser 20 minutes en partie I. Une répartition possible est ensuite 80 minutes pour le rotor, 75 pour le générateur, 55 pour la chimie et 10 de vérification. La partie II demande du soin sur les angles orientés ; la partie III, sur les phases. Q3, Q13, Q19, Q30 et Q36 sont abordables indépendamment d'une grande partie des calculs qui les précèdent.

**Mode de travail.** Avant de lire une solution, identifier la grandeur cherchée et son unité. En particulier, trois « moyennes » interviennent et ne sont pas interchangeables : moyenne sur l'année, moyenne sur un tour de pale et moyenne sur une période électrique. Les lectures de graphiques (documents 3 et 5, figures 6 et 7) sont approximatives et indiquées comme telles ; les résultats se contrôlent par formules.

## Partie I — Enjeux énergétiques

Le document 1 décrit un parc de véhicules. Le document 3 décrit une journée de puissance appelée pour **un million** de véhicules. Pour passer à la France entière, on peut partir des kilomètres parcourus, de l'énergie des carburants consommés ou de l'aire sous une courbe de charge.

### Q1
> [!INDICATION]
> Quelle distance totale faudra-t-il encore parcourir après le changement de motorisation ? Quelle donnée convertirait directement cette distance en énergie électrique ?

> [!INDICATION]
> À défaut d'une consommation par kilomètre, chercher dans le document 3 une grandeur dont l'intégrale donne la consommation quotidienne.

> [!INDICATION]
> Le document 1 donne aussi la consommation de carburant (en Mtep et en L/100 km) et le formulaire la valeur de la tep. Convertir en TWh l'énergie des carburants, puis tenir compte du rapport entre les rendements des deux chaînes de traction.

#### Solution

Les voitures à essence parcourent environ $1{,}135\times10^{11}$ km par an, et les diesels $3{,}150\times10^{11}$ km. On a multiplié **chaque** kilométrage annuel par l'effectif correspondant. Au total :

$$d\simeq4{,}285\times10^{11}\ \mathrm{km/an}.$$

**Première méthode : par le kilométrage.** Notons $c_{100}$ la valeur numérique, en kWh, de l'énergie appelée à la prise pour 100 km. Le supplément de demande électrique est

$$\boxed{\Delta E_{\mathrm{an}}=4{,}285\,c_{100}\ \mathrm{TWh}}.$$

Cette écriture permet de tester les hypothèses : par exemple, **si** $c_{100}=20$, on trouve 85,7 TWh/an. Il ne s'agit pas d'une consommation spécifiée dans le texte : la méthode suivante la recoupe avec les données du document 1.

**Deuxième méthode : par l'énergie des carburants.** Le document 1 attribue aux voitures particulières $43{,}8\times0{,}80\times0{,}62\simeq21{,}7$ Mtep (80 % pour la route, borne basse de « plus de 80 % »). Avec $1\ \mathrm{tep}=42$ GJ, cela fait $9{,}1\times10^{17}$ J, soit 253 TWh en divisant par $3{,}6\times10^{15}$ J/TWh : sans correction de rendement, c'est 47 % de la production de 2019 (borne haute).

Les consommations unitaires donnent un volume voisin : $12{,}7\times10^{6}\times8935\times0{,}073\simeq8{,}3\times10^{9}$ L d'essence et $19{,}8\times10^{6}\times15910\times0{,}061\simeq1{,}9\times10^{10}$ L de gazole, soit $2{,}75\times10^{10}$ L et environ 9 kWh par litre. À service rendu égal, une chaîne électrique (rendement de l'ordre de 75 %, recharge comprise) consomme environ trois fois moins d'énergie finale qu'une chaîne thermique (de l'ordre de 25 %) : $253/3\simeq85$ TWh, ce qui retrouve la valeur obtenue avec $c_{100}=20$.

**Troisième méthode : par la demande de recharge.** Choisir un scénario, lire sa puissance $p_1$ de deux heures en deux heures, par exemple, et sommer les aires de trapèzes. Si $p_1$ est en MW et le temps en heures, l'intégrale est en MWh. En prolongeant ce jour type sur l'année, on obtient

$$\Delta E_{\mathrm{an}}\simeq (12{,}7+19{,}8)\times365\int_0^{24\,\mathrm h}p_1(t)\,\mathrm dt.$$

Une lecture grossière des trois courbes donne une aire de l'ordre de 7 GWh par jour pour un million de véhicules (à ± 15 % près), soit $32{,}5\times365\times7\ \mathrm{GWh}\simeq80$ TWh par an : même ordre de grandeur que les deux méthodes précédentes. En outre, un jour ouvré moyen n'est qu'une approximation pour un week-end ou un jour de grand froid.

**Production à mobiliser.** Les trois méthodes donnent de l'ordre de 85 TWh par an : la demande supplémentaire représente $85{,}7/537{,}7\simeq16\,\%$ de la production de 2019, environ 23 % de sa part nucléaire (70,6 % du total, document 2) et environ 2,5 fois la production éolienne (6,3 % du total) ; le transport du courant majore encore légèrement l'énergie à produire (pertes de 2,2 %). C'est une puissance moyenne supplémentaire d'environ $85{,}7\ \mathrm{TWh}/8760\ \mathrm h\simeq9{,}8$ GW. **Oui, il faudrait créer de nouvelles unités de production**, sauf à supprimer d'autres usages ou les exportations d'électricité. La puissance disponible à l'heure de pointe est une contrainte supplémentaire, étudiée en Q2.

> [!PIEGE]
> Les TWh de carburant économisés ne sont pas les TWh d'électricité à produire. Et les pertes sur le réseau ne sont pas une réserve d'énergie disponible pour les voitures.

### Q2
> [!INDICATION]
> Cette fois, sur la même courbe, faut-il mesurer une aire ou une ordonnée ? Distinguer la pointe du parc automobile de la puissance nominale d'une borne.

> [!INDICATION]
> Dessiner une maille carrée d'un parc éolien vue de dessus. Quelle longueur détermine son côté ? Examiner ensuite ce qui se passe si le vent tombe au moment de la recharge.

#### Solution

La simultanéité des recharges est déjà prise en compte dans le profil étudié par RTE. On ne suppose pas que les 32,5 millions de véhicules se branchent en même temps à pleine puissance. Si $p_{1,\max}$ est le maximum lu pour un million de véhicules, la réponse en puissance est

$$\boxed{P_{\mathrm{cr}}=32{,}5\,p_{1,\max}}.$$

Sur le document 3, la pointe du soir (vers 19 h) vaut environ 0,86 GW pour le scénario « Forte », 0,69 GW pour « Crescendo » et 0,66 GW pour « Opera » (lectures à ± 0,03 GW près). On obtient donc $P_{\mathrm{cr}}\simeq32{,}5\times0{,}86\simeq28$ GW dans le cas le plus contraignant, et 21 à 22 GW pour les deux autres scénarios. La recharge naturelle du soir est contraignante parce qu'elle s'ajoute à la consommation des autres usages. Pour comparaison, le maximum observé de l'ensemble de l'éolien français en 2019 est de 13,33 GW : la pointe de recharge est plus de deux fois supérieure.

**Estimation de surface.** Choisir sur le document 5 une *même* éolienne pour son diamètre $D$ et sa puissance $P_n$. Le nombre de machines à pleine puissance serait $P_{\mathrm{cr}}/P_n$, à arrondir par excès. Avec un pas $bD$, l'aire par machine est approximativement $(bD)^2$. Par conséquent :

$$S_{\mathrm{parc}}\simeq \frac{32{,}5\,p_{1,\max}}{P_n}(bD)^2.$$

Voici cette estimation mise à l'échelle, valable pour n'importe quelle machine du document 5 :

$$\boxed{S_{\mathrm{parc}}\simeq1{,}63\times10^4\ \mathrm{km^2}
\frac{p_{1,\max}}{1\ \mathrm{GW}}
\frac{2\ \mathrm{MW}}{P_n}
\left(\frac{D}{100\ \mathrm m}\right)^2
\left(\frac b{10}\right)^2}.$$

Pour des rapports unitaires, cela représenterait près de 3 % des $550\,000\ \mathrm{km^2}$ métropolitains.

Application avec le document 5 : une éolienne terrestre de 2010 a 100 m de diamètre et 3 MW. Pour $P_{\mathrm{cr}}=28$ GW et $b=10$, on compte environ 9 300 machines, chacune occupant $(1\ \mathrm{km})^2$ : $S_{\mathrm{parc}}\simeq9\times10^3\ \mathrm{km^2}$, soit 1,7 % du territoire.

Le choix du pas importe beaucoup : passer de 10 à 15 diamètres multiplie la surface par 2,25, soit $2\times10^4\ \mathrm{km^2}$ ou 3,8 %. Avec une machine de 10 MW et 150 m, on trouve $6\times10^3\ \mathrm{km^2}$ ($b=10$) et $1{,}4\times10^4\ \mathrm{km^2}$ ($b=15$) : le rapport $D^2/P_n$, de l'ordre de 3 000 m² par MW, varie peu d'une machine à l'autre, de sorte que la réponse reste de **1 à 4 % du territoire**. Il s'agit du territoire couvert par le parc, pas de la surface des fondations.

**Deux cahiers des charges différents.** Pour livrer une *énergie annuelle*, il faut diviser la puissance moyenne demandée par le facteur de charge. Avec celui de 2019, cela donne

$$P_{\mathrm{installée,an}}\simeq
\frac{\Delta E_{\mathrm{an}}}{0{,}247\times8760\ \mathrm h}.$$

On trouverait près de 40 GW installés pour 85,7 TWh/an (environ 13 000 machines de 3 MW, soit $1{,}3\times10^4\ \mathrm{km^2}$ pour $b=10$). Pour *garantir une puissance à 19 h*, cette division ne suffit pas : le facteur de charge est une moyenne, pas une borne inférieure de production. Décaler la recharge, disposer de stockage ou pouvoir appeler d'autres producteurs change donc le dimensionnement.

## Partie II — Conversion énergie éolienne en énergie mécanique – éolienne type Darrieus

Un point de la pale décrit un cercle, alors que le vent au rotor est horizontal. Toute la géométrie de la partie vient de cette différence. On notera $S=L\ell$ la surface d'une pale ; la surface qui intercepte le vent pour l'ensemble du rotor sera une autre grandeur.

### Q3
> [!INDICATION]
> Quelle information du tableau permet de transformer trois moyennes conditionnelles en une moyenne temporelle ?

#### Solution

Pendant la fraction de temps $p_i$, l'éolienne délivre en moyenne $P_i$. Sur une durée $T$, la contribution de cette classe de vents à l'énergie est donc $p_iTP_i$. En divisant la somme par $T$ :

$$\overline P=\sum_i p_i P_i.$$

Numériquement, les trois contributions sont d'environ 321 W, 2 873 W et 921 W. Il vient

$$\boxed{\overline P\simeq4{,}1\ \mathrm{kW}}.$$

Sous l'hypothèse que la distribution mesurée sur le site se retrouve sur l'année :

$$\boxed{E_{\mathrm{an}}\simeq4{,}115\ \mathrm{kW}\times8760\ \mathrm h\simeq36\ \mathrm{MWh}}.$$

Les pondérations obtenues directement à partir des nombres de mesures diffèrent à peine des pourcentages arrondis. La puissance moyenne vaut ici environ 41 % de la puissance nominale ; ce résultat de site n'a pas à coïncider avec le facteur de charge du parc français.

### Q4
> [!INDICATION]
> Se placer d'abord dans le référentiel du sol. Construire la vitesse du point de la pale, puis changer de référentiel en faisant attention au signe.

#### Solution

Le point de la pale a pour vitesse $\vec u=R\omega\vec e_\theta$. Sur la figure A, on doit tracer **son opposé** : c'est une tangente de sens horaire en chaque point. Sa longueur à l'échelle représente $R\omega=\lambda v_\infty=14{,}4\ \mathrm{m\,s^{-1}}$.

Le vecteur vent $\vec v_0$ est, lui, partout identique : horizontal vers la droite, de norme $(1-a)v_\infty=3{,}78\ \mathrm{m\,s^{-1}}$. À partir de chaque position, reporter les deux vecteurs bout à bout ; la flèche allant de l'origine du premier à l'extrémité du second représente $\vec w$. Pour tout azimut :

$$\boxed{(w_x,w_y)=(v_0+R\omega\sin\theta,\,-R\omega\cos\theta)}.$$

Repères de tracé, en $\mathrm{m\,s^{-1}}$ :

| Position | $-\vec u$ en composantes $(x,y)$ | $\vec w$ en composantes $(x,y)$ |
|---|---|---|
| Droite, $\theta=0$ | $(0;-14{,}4)$ | $(3{,}78;-14{,}4)$ |
| Haut-droite, $\theta=\pi/4$ (pale $P_1$ de la figure A) | $(10{,}18;-10{,}18)$ | $(13{,}96;-10{,}18)$ |
| Haut, $\theta=\pi/2$ | $(14{,}4;0)$ | $(18{,}18;0)$ |
| Gauche, $\theta=\pi$ | $(0;14{,}4)$ | $(3{,}78;14{,}4)$ |
| Bas-gauche, $\theta=5\pi/4$ | $(-10{,}18;10{,}18)$ | $(-6{,}40;10{,}18)$ |
| Bas, $\theta=3\pi/2$ | $(-14{,}4;0)$ | $(-10{,}62;0)$ |

Ce tableau couvre les six positions de pale de la figure A et fixe l'échelle et le sens des flèches.

### Q5
> [!INDICATION]
> Projeter le vent dans la base locale avant de prendre la norme. Dans cette base, la vitesse d'entraînement n'a qu'une composante.

#### Solution

Le vecteur radial fait l'angle $\theta$ avec l'axe $x$. Ainsi, $\vec e_x$ a pour projections $\cos\theta$ et $-\sin\theta$ dans la base polaire. En soustrayant la vitesse de la pale au vent local :

$$\vec w=v_0\cos\theta\,\vec e_r-(v_0\sin\theta+R\omega)\vec e_\theta.$$

Le rapport $R\omega/v_0$ est $\lambda_0$ et non $\lambda$, puisque le vent a déjà ralenti au niveau du rotor. Il vient

$$w^2=v_0^2\left[\cos^2\theta+(\lambda_0+\sin\theta)^2\right].$$

Après développement et simplification :

$$\boxed{w=v_0\sqrt{1+2\lambda_0\sin\theta+\lambda_0^2}}.$$

Aux deux positions où vent et vitesse tangentielle sont colinéaires, on retrouve bien les normes extrêmes de la construction de Q4.

### Q6
> [!INDICATION]
> Le côté de départ de l'angle est $\vec e_\theta$. Dans quelle direction pointe un vecteur obtenu en le tournant de $+\pi/2$ ?

#### Solution

Une rotation positive d'un quart de tour transforme $\vec e_\theta$ en $-\vec e_r$. Dans la base directe $(\vec e_\theta,-\vec e_r)$, le vecteur qui définit l'incidence, **$-\vec w$**, a donc les coordonnées

$$(w\cos\alpha,w\sin\alpha)=\big(v_0(\lambda_0+\sin\theta),v_0\cos\theta\big).$$

Le rapport de la seconde à la première donne

$$\boxed{\tan\alpha=\frac{\cos\theta}{\sin\theta+\lambda_0}}.$$

La première coordonnée est positive puisque $\lambda_0=3{,}81>1$. On peut donc utiliser l'arctangente principale sans saut de $\pi$.

### Q7
> [!INDICATION]
> Chercher les zéros et le signe de l'incidence avant d'en chercher les extrema.

> [!INDICATION]
> Là où l'arctangente est continue, il est équivalent de chercher les extrema de son argument.

#### Solution

Le dénominateur de Q6 ne s'annule pas. La courbe est lisse, périodique, positive du côté $x>0$ du cercle et négative du côté $x<0$. La dérivation donne

$$\frac{\mathrm d(\tan\alpha)}{\mathrm d\theta}
=-\frac{\lambda_0\sin\theta+1}{(\lambda_0+\sin\theta)^2}.$$

Il y a deux extrema par tour, pour $\sin\theta=-1/\lambda_0$. En remplaçant le sinus par cette valeur dans Q6, on trouve $|\tan\alpha|=1/\sqrt{\lambda_0^2-1}$. Cela équivaut à $|\sin\alpha|=1/\lambda_0$ aux extrema. D'où

$$\boxed{-15{,}2^\circ\ \lesssim\ \alpha\ \lesssim\ +15{,}2^\circ}.$$

Pour tracer la courbe, relier sans angle vif les points suivants ; la variation est décroissante, puis croissante après le minimum, puis décroissante après le maximum.

| $\theta$ en degrés | 0 | 90 | 180 | 195,2 | 270 | 344,8 | 360 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $\alpha$ en degrés | 14,7 | 0 | −14,7 | −15,2 | 0 | 15,2 | 14,7 |

> [!PIEGE]
> L'incidence ressemble à un cosinus, mais ses extrema ne sont pas en $0$ et $\pi$ : le dénominateur varie lui aussi.

### Q8
> [!INDICATION]
> Pour choisir la polaire de la figure 6, quelle vitesse l'air possède-t-il par rapport au profil, et quelle longueur caractérise ce profil ?

> [!INDICATION]
> Pour exploiter une pente sur le graphique, contrôler l'unité de l'abscisse. Examiner séparément le cas de l'incidence nulle.

#### Solution

Le nombre de Reynolds d'une aile fait intervenir la **corde**, pas la hauteur de pale. La vitesse caractéristique est $w$ ; en prenant les valeurs extrêmes sur le tour :

$$Re=\frac{\rho_{\mathrm{air}}w\ell}{\eta_{\mathrm{air}}}
\in[3{,}2\times10^5\,;\,5{,}5\times10^5]\ \text{environ}.$$

La courbe à $5\times10^5$ est donc la référence parmi les trois proposées. Avec un profil symétrique, les incidences opposées donnent des portances opposées. Sur la partie sensiblement rectiligne avant décrochage, on peut conserver le terme de premier ordre, $C_L\simeq k\alpha$. Pour estimer $k$ sur une polaire lisible, on prend deux points bien séparés de cette partie et l'on calcule

$$k\simeq\frac{\Delta C_L}{(\pi/180)\,\Delta\alpha_{\mathrm{degrés}}}.$$

Sur la courbe à $5\times10^5$ de la figure 6, $C_L$ passe de 0 à environ 1,0 quand l'incidence passe de 0 à 10° : pente de l'ordre de 0,10 par degré, soit $5{,}7\ \mathrm{rad^{-1}}$, voisine de la valeur $2\pi\simeq6{,}28\ \mathrm{rad^{-1}}$ du profil mince.

La valeur de travail fournie en Q12 est **$k=6{,}3\ \mathrm{rad^{-1}}$**, correspondant à une variation de $C_L$ d'environ 0,11 par degré ; on la retient.

La traînée est faible devant la portance en module sur l'essentiel de la zone portante modélisée : pour $|\alpha|\leq15{,}2^\circ$ (Q7), $C_D$ est de l'ordre de $10^{-2}$ alors que $|C_L|$ atteint 1,2. Deux réserves comptent : à $\alpha=0$, la comparaison relative n'a plus de sens puisque la portance s'annule ; vers les incidences extrêmes, la polaire peut s'écarter de la droite. On utilise donc un **modèle de calcul**, pas une inégalité valable en toute position.

### Q9
> [!INDICATION]
> Construire d'abord le vecteur unitaire suivant le vent apparent. Parmi ses deux normales, choisir celle dont la projection radiale est positive.

#### Solution

D'après la définition de l'incidence :

$$\vec t=\frac{\vec w}{w}=\sin\alpha\,\vec e_r-\cos\alpha\,\vec e_\theta.$$

La normale demandée s'en déduit par un quart de tour positif :

$$\vec n=\cos\alpha\,\vec e_r+\sin\alpha\,\vec e_\theta.$$

Sa composante radiale est bien positive. Mais la portance n'est pas toujours vers l'extérieur : **$C_L$ est algébrique**. Avec $C_D=0$, $C_L=k\alpha$ et $S=L\ell$, la réponse est

$$\boxed{\vec F_1=\frac12\rho_{\mathrm{air}}S w^2 k\alpha
(\cos\alpha\,\vec e_r+\sin\alpha\,\vec e_\theta)}.$$

La composante radiale change de sens avec l'incidence et sollicite les attaches. Sa ligne d'action passe par l'axe : elle ne fait pas tourner le rotor. La composante tangentielle contient $\alpha\sin\alpha$ ; quand l'incidence change de signe, les deux facteurs changent de signe ensemble. **Les deux moitiés du tour peuvent donc être motrices.**

### Q10
> [!INDICATION]
> Quelle composante de la force survit au produit vectoriel avec le rayon ?

> [!INDICATION]
> Comparer la dépendance angulaire exacte obtenue avec le carré de la tangente donné par Q6. Quelle approximation manque pour retrouver l'expression proposée ?

#### Solution

Le bras du levier est $R\vec e_r$ et $\vec e_r\times\vec e_\theta=\vec e_z$. Le calcul exact avec la force précédente donne

$$\mathcal M_{z,1}=\frac12\rho_{\mathrm{air}}S R k w^2\alpha\sin\alpha.$$

La fonction $f$ annoncée fait apparaître $\cos^2\theta/(\lambda_0+\sin\theta)^2$, c'est-à-dire $\tan^2\alpha$.

On utilise donc que, **pour $\alpha$ en radians**, $\sin\alpha$, $\tan\alpha$ et $\alpha$ ont même terme du premier ordre. Ici $|\alpha|\lesssim0{,}27\ \mathrm{rad}$. En conservant le terme principal du produit, $\alpha\sin\alpha\simeq\tan^2\alpha$. Il vient

$$\mathcal M_{z,1}\simeq
\frac12\rho_{\mathrm{air}}S R k v_0^2
(1+2\lambda_0\sin\theta+\lambda_0^2)
\frac{\cos^2\theta}{(\lambda_0+\sin\theta)^2}.$$

Le facteur qui ne dépend pas de l'azimut est

$$\boxed{\kappa=\frac12\rho_{\mathrm{air}}S R k(1-a)^2v_\infty^2}.$$

> [!METHODE]
> Contrôler le statut d'une égalité annoncée. Négliger la traînée et linéariser la portance ne suffisent pas ici : il faut aussi approcher le facteur de projection. Dimensionnellement, $\rho v_0^2$ est une pression ; multipliée par $S$ puis par $R$, elle donne bien un moment.

### Q11
> [!INDICATION]
> Remplacer la pale 1 par la pale suivante revient à décaler l'abscisse de la même fonction de moment, non à changer sa forme.

#### Solution

Quand l'azimut de la première pale vaut $\theta$, ceux des deux autres peuvent s'écrire $\theta+2\pi/3$ et $\theta+4\pi/3$. Les couples sont des moments sur le même axe : on additionne leurs valeurs algébriques.

$$\boxed{\Gamma_z(\theta)=\kappa\left[f(\theta)+f(\theta+2\pi/3)+f(\theta+4\pi/3)\right]}.$$

La somme entre crochets est $F(\theta)$. Une rotation de $2\pi/3$ permute simplement ses trois termes. Cette propriété servira pour la fréquence du couple, même sans disposer de son graphique.

### Q12
> [!INDICATION]
> À vitesse de rotation constante, par quelle moyenne sur la position peut-on remplacer la moyenne temporelle ?

> [!INDICATION]
> Si la courbe de la figure 7 n'est pas disponible, les trois termes de la somme ont-ils des moyennes différentes sur un tour complet ?

#### Solution

Pour une rotation uniforme, $\mathrm dt=\mathrm d\theta/\omega$. Sur une période entière, le poids statistique des azimuts est donc uniforme. Puisque l'intégrale d'une fonction périodique sur un tour ne dépend pas de l'origine choisie :

$$\langle F\rangle=\frac{3}{2\pi}\int_0^{2\pi}f(\theta)\,\mathrm d\theta.$$

Une évaluation de calculatrice consiste à choisir, par exemple, $m=360$ et à calculer $(3/m)\sum_{j=0}^{m-1} f(2\pi j/m)$. Pour $\lambda_0\simeq3{,}81$, on trouve **1,58**, ce que confirme la courbe $\lambda_0=3{,}8$ de la figure 7 (entre 1,56 et 1,60). La lecture de la courbe suffit donc aussi pour l'application numérique.

La surface d'une pale vaut $0{,}45\times8{,}0=3{,}60\ \mathrm{m^2}$. Le facteur de moment vaut $\kappa\simeq778\ \mathrm{N\,m}$. Après multiplication par la moyenne, le couple moyen est donc proche de $1{,}23\times10^3\ \mathrm{N\,m}$. Enfin, $\omega=\lambda v_\infty/R=3{,}60\ \mathrm{rad\,s^{-1}}$. D'où

$$\boxed{\mathcal P=\kappa\langle F\rangle\omega
=\frac12\rho_{\mathrm{air}}S k\lambda(1-a)^2v_\infty^3\langle F\rangle
\simeq4{,}4\ \mathrm{kW}}.$$

Un chauffe-eau électrique de 2 kW est un exemple de charge compatible avec cet ordre de grandeur, sous le vent considéré et sous réserve des pertes de conversion. **4,4 kW est une puissance mécanique à un vent fixé**, tandis que Q3 exploite une distribution de vents.

### Q13
> [!INDICATION]
> Imaginer la tranche d'air qui arrive en une seconde sur le rotor absent. Quelle est sa section vue de face et quelle énergie transporte chaque kilogramme ?

#### Solution

Vu dans la direction du vent, le rotor vertical présente un rectangle de largeur $2R$ et de hauteur $L$. La masse d'air entrant par unité de temps à travers cette silhouette est

$$\dot m=\rho_{\mathrm{air}}(2RL)v_\infty.$$

Chaque kilogramme transporte $v_\infty^2/2$ joules d'énergie cinétique. La puissance incidente est donc

$$\boxed{D_{E_c}=\frac12\rho_{\mathrm{air}}(2RL)v_\infty^3\simeq8{,}3\ \mathrm{kW}}.$$

> [!PIEGE]
> On cherche le débit **incident**, pas le flux net sortant de la surface cylindrique fermée. Il ne faut prendre ni l'aire latérale $2\pi RL$ ni celle d'un disque $\pi R^2$.

### Q14
> [!INDICATION]
> Former un rapport dont le dénominateur serait disponible même en l'absence du rotor. Vérifier quelles dimensions géométriques se simplifient.

#### Solution

Le coefficient de puissance est la fraction du flux d'énergie cinétique amont effectivement convertie en puissance mécanique. En divisant les résultats de Q12 et Q13, les facteurs $\rho_{\mathrm{air}}v_\infty^3/2$ s'éliminent. Le rapport de surfaces qui subsiste est $S/(2RL)=\ell/(2R)$ :

$$\boxed{\eta=\frac{k\ell}{2R}\,\lambda(1-a)^2
\left\langle F\right\rangle_{\lambda_0=\lambda/(1-a)}}.$$

Le nombre de pales est déjà pris en compte dans $F$ ; il ne faut pas remultiplier par trois. L'application donne **$\eta\simeq0{,}53$**, ce que l'on retrouve directement par $4{,}4/8{,}3$ avec les arrondis précédents. C'est une extraction importante mais inférieure au repère de Betz $16/27$ du rotor idéal. Une partie du vent doit poursuivre son mouvement en aval ; l'énergie incidente n'est pas intégralement récupérable. La traînée et les pertes du générateur diminuent ensuite la puissance électrique par rapport à celle que suggérerait un modèle sans pertes.

### Q15
> [!INDICATION]
> Combien de fois, au cours d'un tour, la machine retrouve-t-elle exactement la même configuration de pales face au vent ?

#### Solution

Le couple ne distingue pas les numéros inscrits sur les pales. Sa période de répétition est donc un tiers du temps d'un tour dans ce modèle à trois pales identiques, ce que montre la figure 7 : trois périodes sur 360°. La fréquence de passage des pales est $3f_{\mathrm{rot}}$. Plus généralement, la somme des trois contributions déphasées annule les harmoniques de la rotation dont le rang n'est pas multiple de trois. Il reste la moyenne et des composantes possibles aux fréquences

$$\boxed{f_m=\frac{3m\lambda v_\infty}{2\pi R},\qquad m\geq1\text{ entier}}.$$

À $\lambda$ maintenu à 2,4, la fondamentale vaut environ $0{,}286\,v_\infty$ en Hz si $v_\infty$ est en m/s. Elle vaut par exemple 1,72 Hz à 6 m/s et atteint **4,58 Hz** à 16 m/s. Les harmoniques parcourent les plages correspondantes multipliées par $m$. La borne zéro correspond à l'arrêt, non à un couple alternatif observable.

### Q16
> [!INDICATION]
> La bonne puissance est le produit scalaire de la force par la vitesse de la **pale**, non par la vitesse relative de l'air.

#### Solution

Le vecteur $\vec u$ est tangent dans le sens positif. La composante tangentielle de $\vec w$ est $-(R\omega+v_0\sin\theta)$. Elle est négative sur **tout** le tour dans le régime étudié : sa valeur maximale est $-R\omega+v_0<0$. Or la traînée est dans le sens de $\vec w$ avec un coefficient positif. Explicitement :

$$\vec F_D\cdot\vec u=-\frac12\rho_{\mathrm{air}}S C_D w R\omega\,(R\omega+v_0\sin\theta).$$

Le travail sur un tour est l'intégrale de cette quantité négative dans le temps. Ainsi la **puissance moyenne de traînée est négative** ; accroître $C_D$ à cinématique et portance inchangées augmente la perte de puissance.

> [!METHODE]
> Une petite traînée devant la portance totale n'est pas forcément petite devant sa composante motrice : la traînée se projette tangentiellement avec un facteur $\cos\alpha$, la portance avec un facteur $\sin\alpha$.

## Partie III — Générateur

On change d'objet : $N$ désigne maintenant un nombre effectif de tours du bobinage. L'étude part du champ d'une spire, construit un champ tournant, puis impose la compatibilité entre le couple magnétique et la puissance dissipée dans les circuits.

### III.A

### Q17
> [!INDICATION]
> Appliquer le théorème d'Ampère à $\vec H$. Quelles parties d'un contour traversant le stator, le rotor et l'entrefer contribuent encore si la perméabilité du fer tend vers l'infini ?

> [!INDICATION]
> Comparer deux contours : l'un n'enlace aucun brin, l'autre en enlace un. Combien de fois traverse-t-on l'entrefer pour revenir au point de départ ?

#### Solution

Dans le fer doux, pour un champ $\vec B$ fini, $\vec H=\vec B/(\mu_0\mu_r)$ tend vers zéro. Dans l'air, $\vec H=\vec B/\mu_0$. Prenons un contour qui sort du stator par une traversée radiale, se poursuit dans le rotor, rentre par une autre traversée radiale, puis se ferme dans le stator. Si les deux traversées sont du même côté des conducteurs, la circulation nulle impose des composantes radiales égales.

La spire définit ainsi deux demi-espaces. Les composantes y sont de même module et de signes opposés : le flux qui sort d'une moitié du stator rentre par l'autre. Si le contour enlace cette fois un brin parcouru par $I$, on traverse une fois l'entrefer dans le sens sortant et une fois dans le sens rentrant. Les deux contributions **s'ajoutent** dans la circulation :

$$2e\,\frac{B_0}{\mu_0}=I.$$

$$\boxed{B_0=\frac{\mu_0 I}{2e}}.$$

En orientant la normale de la première spire suivant $+x$, convention cohérente avec la suite, la règle de la main droite donne $\vec B=+B_0\vec e_r$ dans la moitié $x>0$ et $\vec B=-B_0\vec e_r$ dans la moitié $x<0$.

Les frontières sont aux azimuts $\pi/2$ et $3\pi/2$.

### Q18
> [!INDICATION]
> Tracer séparément les signes des composantes radiales dues aux deux spires. Additionner ensuite les ordonnées, quadrant par quadrant.

#### Solution

La normale de la seconde spire est suivant $+y$. Elle produit donc la même fonction en créneau que la première, décalée d'un quart de tour. Le premier champ change de signe avec $\cos\theta$, le second avec $\sin\theta$. Voici les points de repère pour le tracé :

| Quadrant parcouru dans le sens direct | Signe du champ 1 | Signe du champ 2 | $B(\theta)/B_0$ |
|---|---:|---:|---:|
| De 0 à $\pi/2$ | $+$ | $+$ | 2 |
| De $\pi/2$ à $\pi$ | $-$ | $+$ | 0 |
| De $\pi$ à $3\pi/2$ | $-$ | $-$ | −2 |
| De $3\pi/2$ à $2\pi$ | $+$ | $-$ | 0 |

**Tracer des paliers horizontaux**, et non une sinusoïde. Ce n'est qu'avec de nombreuses spires adéquatement réparties que l'énoncé admettra une forme sinusoïdale. Le flux total sortant reste nul : les aires algébriques des deux paliers non nuls se compensent.

### Q19
> [!INDICATION]
> Utiliser la relation de puissance dans les conditions particulières de cette question, puis distinguer amplitude spatiale et valeur en un point de l'entrefer.

#### Solution

Pour une puissance constante $P$ sous la tension donnée $U$, le courant est

$$I=\frac PU\simeq21{,}7\ \mathrm A.$$

La composante radiale du champ dépend de $\theta$ et atteint son maximum en valeur absolue lorsque le cosinus vaut $+1$ ou $-1$. Avec $N=21$, $\mu_0\simeq4\pi\times10^{-7}\ \mathrm{H\,m^{-1}}$ et un entrefer de $2\times10^{-3}$ m :

$$\boxed{B_{\max}=\frac{N\mu_0 I}{2e}\simeq0{,}14\ \mathrm T}.$$

Il n'y a pas à introduire un facteur $\sqrt2$ : le maximum cherché ici est celui du profil **spatial** de (III.2) au courant calculé.

### III.B

### Q20
> [!INDICATION]
> À la différence d'un déphasage du courant, quel changement matériel déplace la position du maximum de champ à courant fixé ?

#### Solution

La première répartition de spires fournit un profil proportionnel à $\cos\theta$. Pour obtenir $\cos(\theta-\pi/2)$, il faut déplacer tout ce profil vers les angles croissants. On réalise donc **une copie du premier enroulement tournée de $+\pi/2$ autour de $Oz$**, avec le même branchement relatif des bornes. La symétrie cylindrique de la machine conserve l'amplitude spatiale pour un même courant.

### Q21
> [!INDICATION]
> Développer le cosinus demandé avec la formule du cosinus d'une différence. Comparer séparément les coefficients des deux fonctions de la position.

#### Solution

Les deux bobinages donnent, par superposition, une composante radiale proportionnelle à

$$\cos\theta\cos(\omega_s t)+\sin\theta\cos(\omega_s t-\phi_2).$$

Il faut identifier cette expression à $\cos(\theta-\omega_s t)$ à toute date et en toute position. Le coefficient de $\sin\theta$ doit donc être $\sin(\omega_s t)$. Cette condition fixe

$$\boxed{\phi_2=\pi/2\pmod{2\pi}}.$$

Le multiplicateur commun est l'amplitude spatiale du champ d'un seul enroulement pour le courant crête $I_s$ :

$$\boxed{B_t=B_0(I_s)=\frac{N\mu_0 I_s}{2e}}.$$

Le maximum se déplace à $\theta=\omega_s t$. Un contrôle de signe consiste à partir de $t=0$ : un quart de période plus tard, le maximum doit être passé de $+x$ à $+y$.

### III.C

### Q22
> [!INDICATION]
> Quelle grandeur faut-il d'abord additionner avant de prendre le carré qui intervient dans la densité d'énergie ?

> [!INDICATION]
> Dans l'entrefer mince, isoler l'intégration angulaire. Que devient sur un tour le produit de deux cosinus décalés ?

#### Solution

Dans l'air, la densité d'énergie magnétique est $B^2/(2\mu_0)$. Les deux champs sont locaux, radiaux et colinéaires ; c'est **la somme algébrique des champs** qui intervient :

$$B(\theta)=B_r\cos(\theta-\phi_r)+B_t\cos(\theta-\phi_s).$$

Le volume par unité d'angle est environ $(D_i/2)eL_r$. Les carrés des deux cosinus s'intègrent chacun à $\pi$ sur un tour. Pour le terme croisé :

$$\int_0^{2\pi}\cos(\theta-\phi_r)\cos(\theta-\phi_s)\,\mathrm d\theta
=\pi\cos(\phi_r-\phi_s).$$

En effet, dans la formule du produit, le cosinus de la différence est constant et celui de la somme a une intégrale nulle. Le résultat est

$$\boxed{\mathcal E_{\mathrm{mag}}=
\frac{\pi D_i e L_r}{4\mu_0}
\left[B_r^2+B_t^2+2B_r B_t\cos(\phi_r-\phi_s)\right]}.$$

Le premier terme est dû aux aimants seuls, le deuxième au stator seul, le dernier à leur interaction. La dépendance en $I_s$ est donnée par $B_t=N\mu_0 I_s/(2e)$.

### Q23
> [!INDICATION]
> Imaginer un petit déplacement du rotor en maintenant l'excitation du stator à sa valeur instantanée. Quel terme d'énergie « voit » ce déplacement ?

#### Solution

La dérivée demandée se prend à $\phi_s$ et $I_s$ fixés. On ne dérive donc pas l'énergie *le long du mouvement synchrone*, pour lequel la différence des angles sera constante. Le terme croisé donne

$$\Gamma=-\frac{\pi D_i e L_r}{2\mu_0}B_r B_t\sin(\phi_r-\phi_s).$$

En remplaçant $B_t$, l'épaisseur d'entrefer explicite se simplifie. Il est commode d'introduire la constante de machine $K_g=\pi N D_i L_r B_r/4$ :

$$\boxed{\Gamma=-K_g I_s\sin\delta,\qquad \delta=\phi_r-\phi_s}.$$

Pour un rotor en avance de moins d'un demi-tour sur le champ statorique, $\sin\delta>0$ : le couple est résistant. Pour des champs alignés, il est nul. Ces deux cas permettent de contrôler le signe et la dépendance angulaire.

### Q24
> [!INDICATION]
> À excitation fixée, quelle est la seule variable du couple sur laquelle puisse porter la maximisation ?

#### Solution

Les amplitudes des deux champs étant fixées, la valeur absolue varie seulement comme $|\sin\delta|$. Elle est maximale lorsque les axes de champ sont en quadrature. On obtient

$$|\Gamma|_{\max}=\frac{\pi}{4}N D_i L_r B_r I_s.$$

Avec les longueurs en mètres, le coefficient de $N$ est $(\pi/4)\times0{,}530\times0{,}300\times1{,}2\times22$, soit environ $3{,}30\ \mathrm{N\,m}$. En reprenant les 21 tours effectifs utilisés en Q19 :

$$\boxed{|\Gamma|_{\max}\simeq69\ \mathrm{N\,m}}.$$

La mention « dans cette question uniquement » en Q19 invite à préciser cette reprise : si $N$ n'est pas reconduit, seule la valeur **par tour de bobinage effectif** est fixée. Il ne s'agit pas du nombre de pales.

### III.D

### Q25
> [!INDICATION]
> Commencer par le flux, plus facile à visualiser que la f.é.m. Dans quelle position le flux lié à l'enroulement 1 est-il maximal ? Et pour l'enroulement 2 ?

#### Solution

Le flux du rotor vu par le premier enroulement varie comme $\cos\phi_r$. Le second est à angle droit, donc son flux varie comme $\cos(\phi_r-\pi/2)=\sin\phi_r$. Les deux amplitudes sont égales : elles sont proportionnelles à $N$, au champ rotorique et à la dimension de surface $D_iL_r$. Le coefficient de flux de (III.3) est précisément $K_g$. On peut aussi le reconnaître dans le terme d'interaction de Q22, qui s'écrit $K_g(I_1\cos\phi_r+I_2\sin\phi_r)$.

D'après la loi de Faraday, la f.é.m. induite est l'opposé de la dérivée du flux lié. Avec $\dot\phi_r=\omega_r$ :

$$E_1=-\frac{\mathrm d}{\mathrm dt}(K_g\cos\phi_r)=K_g\omega_r\sin\phi_r,$$

$$E_2=-\frac{\mathrm d}{\mathrm dt}(K_g\sin\phi_r)=-K_g\omega_r\cos\phi_r.$$

La proportionnalité à la vitesse et la quadrature sont donc attendues. À rotor bloqué, les deux f.é.m. sont nulles même si le champ des aimants ne l'est pas.

### Q26
> [!INDICATION]
> Déclarer la convention temporelle et dire si les modules des amplitudes complexes sont des valeurs efficaces ou crêtes.

> [!INDICATION]
> Les impédances des deux circuits sont identiques. Le déphasage relatif des courants doit donc être celui des deux f.é.m.

#### Solution

On représente un signal par $x(t)=\operatorname{Re}(\underline X e^{j\omega_r t})$. Son amplitude $|\underline X|$ est une valeur crête. Gardons une origine des dates quelconque en posant $\phi_r=\omega_r t+\phi_{r0}$ et notons $E_m=K_g\omega_r$. La première f.é.m. est un sinus, donc son amplitude complexe est $-j E_m e^{j\phi_{r0}}$. La seconde est un cosinus opposé, d'amplitude $-E_m e^{j\phi_{r0}}$.

La résistance totale série est $R_\Sigma=R+R_u$. Posons $Z=R_\Sigma+j\omega_r L$. La division de chaque f.é.m. par $Z$ donne

$$\boxed{\underline I_1=-\frac{jK_g\omega_r}{R_\Sigma+j\omega_r L}\,e^{j\phi_{r0}}}.$$

$$\boxed{\underline I_2=-\frac{K_g\omega_r}{R_\Sigma+j\omega_r L}\,e^{j\phi_{r0}}}.$$

On vérifie $\underline I_2=-j\underline I_1$. Prendre $\phi_{r0}=0$ simplifierait les deux formules sans modifier leur rapport ni le couple physique.

### Q27
> [!INDICATION]
> Revenir aux courants réels avec le retard de phase introduit par l'impédance. Chercher l'angle du **maximum positif** du champ résultant.

> [!INDICATION]
> Une fois le décalage entre les axes rotorique et statorique connu, reprendre le couple déjà calculé par dérivation de l'énergie.

#### Solution

Notons $\chi=\arctan(\omega_rL/R_\Sigma)$ et $I_s=K_g\omega_r/|Z|$. Le circuit inductif retarde chaque courant de $\chi$ sur sa f.é.m. On obtient

$$I_1=I_s\sin(\phi_r-\chi),$$

$$I_2=-I_s\cos(\phi_r-\chi).$$

Multiplions le premier courant par $\cos\theta$, le second par $\sin\theta$, et ajoutons les contributions des deux enroulements. La formule du sinus d'une différence donne

$$\boxed{\vec B_s=\frac{N\mu_0 I_s}{2e}\sin(\phi_r-\chi-\theta)\,\vec e_r}.$$

Le maximum positif vérifie $\phi_r-\chi-\theta=\pi/2$ modulo $2\pi$. L'axe statorique est donc en retard de $\delta=\pi/2+\chi$ sur le rotor. Dans la formule de Q23, $\sin\delta=\cos\chi=R_\Sigma/|Z|$. Finalement :

$$\boxed{\Gamma=-\frac{K_g^2\omega_r R_\Sigma}{R_\Sigma^2+(\omega_r L)^2}}.$$

> [!METHODE]
> Vérification par la puissance : le résultat implique $-\Gamma\omega_r=R_\Sigma I_s^2$. Or il y a deux phases et chacune dissipe $R_\Sigma(I_s/\sqrt2)^2$. Ce contrôle teste à la fois le signe du couple et le facteur deux.

### Q28
> [!INDICATION]
> Faire le bilan de puissance active de **chaque** circuit de la figure 9. Quel composant ne consomme pas de puissance moyenne en régime sinusoïdal ?

> [!INDICATION]
> Indiquer si les 5 kW utilisés dans le calcul sont la puissance sur une résistance dessinée ou la puissance des deux phases réunies.

#### Solution

À vitesse constante, le couple moteur de l'air compense le couple électromagnétique résistant, en négligeant les pertes mécaniques. La bobine idéale ne dissipe pas d'énergie en moyenne. La puissance mécanique nécessaire est donc la somme des puissances dissipées dans les deux charges et les deux résistances internes :

$$P_{\mathrm{méc}}=2(R_u+R)I_{\mathrm{eff}}^2.$$

Avant le changement de nombre de pôles de Q29, $\omega_r=2\pi f\simeq314\ \mathrm{rad\,s^{-1}}$. Le couple demandé est $P_{\mathrm{méc}}/\omega_r$.

**Lecture par charge de la figure 9.** Pour 5 kW reçus dans *une* résistance $R_u$ sous 230 V efficaces, cette résistance vaut $230^2/5000\simeq10{,}6\ \Omega$. Le courant efficace vaut 21,74 A ; dans la résistance interne de $1\ \Omega$, cela représente 473 W. Pour les deux phases :

$$\boxed{\Gamma_{\mathrm{air}}=\frac{2(5000+473)}{2\pi\times50}\ \mathrm{N\,m}
\simeq+34{,}8\ \mathrm{N\,m}}.$$

**Lecture en puissance globale.** Si le générateur fournit **en tout** 5 kW utiles, chaque résistance reçoit 2,5 kW. Le courant efficace d'une phase est alors 10,87 A. Les pertes totales sont de 236 W, d'où **$\Gamma_{\mathrm{air}}\simeq+16{,}7\ \mathrm{N\,m}$**.

**Lecture à un seul enroulement chargé.** Si seule la charge de la figure 9 reçoit 5 kW, le même bilan donne $(5000+473)/(2\pi\times50)\simeq+17{,}4\ \mathrm{N\,m}$. Le sujet ne tranche pas entre ces trois lectures ; les deux dernières donnent environ $17\ \mathrm{N\,m}$. La différence entre les lectures porte sur le système auquel on attribue les 5 kW, pas sur la loi mécanique.

> [!PIEGE]
> Diviser directement les watts utiles par la vitesse angulaire néglige les pertes cuivre ; employer la valeur crête dans $RI^2$ pour la puissance moyenne double ces pertes.

### Q29
> [!INDICATION]
> Suivre un point fixe du stator pendant un tour mécanique complet. Combien de périodes d'une répartition spatiale d'ordre $p$ défilent devant ce point ?

#### Solution

Pour rendre explicite la solidarité du champ avec le rotor, notons $\theta_m$ son angle mécanique. Le profil de champ est proportionnel à $\cos[p(\theta-\theta_m)]$ à une origine angulaire près. Ainsi, à $\theta$ fixé, la phase temporelle varie à la vitesse $p\dot\theta_m$. Les courants induits dans un bobinage adapté ont pour fréquence fondamentale $p\omega_r/(2\pi)$. On en déduit

$$\boxed{\omega_r=\frac{2\pi\times50}{12}\simeq26{,}2\ \mathrm{rad\,s^{-1}}}.$$

Cela correspond à $50/12$ tours par seconde, soit **250 tours par minute**. Le rôle du grand nombre de pôles est de produire une fréquence électrique élevée à vitesse mécanique moindre. Dans l'écriture de la question, la phase $\phi_r$ doit donc être comprise comme **électrique**. Un enroulement idéal resté purement sinusoïdal d'ordre spatial 1 ne couplerait pas au profil d'ordre 12 : le résultat suppose que le stator capte ce nouveau champ.

## Partie IV — Aimants des rotors

On passe de l'alliage à ses constituants. Une fraction massique renseigne sur l'élément extrait ; le diagramme potentiel-pH renseigne sur les états stables du fer. Pour parler de vitesse de corrosion ou de quantité déposée, il faudra ensuite faire intervenir un courant.

### IV.A — Extraction du néodyme

### Q30
> [!INDICATION]
> À quelle masse de référence s'applique le pourcentage de 15 % ? La masse obtenue à ce stade est-elle celle de l'élément ou de l'oxyde ?

#### Solution

Il y a trois niveaux de composition :

1. Dans 1 000 kg de minerai, les oxydes de terres rares représentent entre 600 et 700 kg.
2. Parmi ces oxydes, $\mathrm{Nd_2O_3}$ représente 15 %, soit 90 à 105 kg.
3. Dans une mole de cet oxyde, 288,4 g sont du néodyme et 48,0 g de l'oxygène.

La fraction de néodyme dans l'oxyde vaut donc $288{,}4/336{,}4\simeq0{,}857$. En combinant les trois niveaux :

$$\boxed{m_{\mathrm{Nd}}\in[77\,;\,90]\ \mathrm{kg}\quad\text{pour une tonne de minerai}}.$$

C'est une masse **contenue** dans le minerai ; aucun rendement industriel d'extraction n'est fourni ni nécessaire.

### IV.B — Corrosion des aimants

### Q31
> [!INDICATION]
> Séparer deux informations : le degré d'oxydation de l'élément et l'état physique, solide ou dissous, de l'espèce stable.

#### Solution

Le fer élémentaire a le nombre d'oxydation 0. Pour un ion monoatomique, le nombre d'oxydation est sa charge algébrique : $+\mathrm{II}$ pour $\mathrm{Fe^{2+}}$, $+\mathrm{III}$ pour $\mathrm{Fe^{3+}}$.

Enfin, dans $\mathrm{Fe_2O_3}$, les trois oxygènes apportent au total $-6$ ; chaque fer est donc au degré $+\mathrm{III}$.

Pour annoter la figure B, inscrire :

- **Immunité** dans le domaine $\mathrm{Fe(s)}$ en bas : le métal est la forme stable.
- **Corrosion** dans chacun des domaines $\mathrm{Fe^{2+}}$ et $\mathrm{Fe^{3+}}$ : une oxydation peut faire passer le fer en solution.
- **Passivation** dans le domaine de l'oxyde solide $\mathrm{Fe_2O_3}$ : un produit solide de surface peut isoler le métal.

Le même degré $+\mathrm{III}$ correspond donc à deux comportements différents. La passivation repérée sur le diagramme suppose une couche effectivement adhérente et protectrice ; la seule stabilité d'un oxyde n'en assure pas l'étanchéité.

### Q32
> [!INDICATION]
> En milieu acide, écrire l'oxydation d'un atome de fer en ion fer(II). Quelles demi-équations peuvent consommer les électrons : l'une en l'absence d'oxygène, l'autre en sa présence ?

> [!INDICATION]
> Relier la constante d'équilibre à la différence des potentiels **standard**. Le nombre d'électrons doit correspondre à l'équation normalisée à un fer.

#### Solution

L'oxydation active considérée pour la corrosion est $\mathrm{Fe}\to\mathrm{Fe^{2+}}+2e^-$. Dans l'eau acidifiée, les protons peuvent recevoir ces électrons. Avec le dioxygène, le produit de la réduction est l'eau. Les bilans sont respectivement :

$$\mathrm{Fe}+2\mathrm{H^+}\longrightarrow\mathrm{Fe^{2+}}+\mathrm{H_2},$$

$$\mathrm{Fe}+\tfrac12\mathrm{O_2}+2\mathrm{H^+}
\longrightarrow\mathrm{Fe^{2+}}+\mathrm{H_2O}.$$

Pour une réaction échangeant $n$ électrons, on identifie $-RT\ln K^\circ$ et $-n\mathcal F\Delta E^\circ$, où l'on soustrait au potentiel du couple qui reçoit les électrons celui du couple qui les fournit. Avec la constante de Nernst du sujet :

$$\log_{10}K^\circ=\frac{n\Delta E^\circ}{0{,}06\ \mathrm V}.$$

| Oxydant pour la formation de Fe(II) | $\Delta E^\circ$ | $n$ | $K^\circ$ |
|---|---:|---:|---:|
| $\mathrm{H^+}$ | $0-(-0{,}44)=0{,}44\ \mathrm V$ | 2 | $4{,}6\times10^{14}$ |
| $\mathrm{O_2}$ | $1{,}23-(-0{,}44)=1{,}67\ \mathrm V$ | 2 | $4{,}6\times10^{55}$ |

**Les deux attaques sont favorisées**, beaucoup plus fortement encore pour le dioxygène. Les constantes standard utilisent la référence gazeuse du couple oxygène/eau ; l'oxygène dissous peut être alimenté par l'atmosphère.

**Si l'on suit l'oxydation jusqu'au fer(III).** En milieu assez acide pour le maintenir dissous, $\mathrm{Fe^{2+}}$ peut encore céder un électron au dioxygène. Cette étape ajoute $(1{,}23-0{,}77)/0{,}06$ au logarithme de la seconde constante. Le bilan cumulé est alors

$$\mathrm{Fe}+\tfrac34\mathrm{O_2}+3\mathrm{H^+}
\longrightarrow\mathrm{Fe^{3+}}+\tfrac32\mathrm{H_2O},$$

avec $K^\circ\simeq2{,}2\times10^{63}$. Il ne faut pas associer la constante du bilan en fer(II) à celui en fer(III).

> [!PIEGE]
> Une constante d'équilibre très grande n'implique pas une attaque rapide. Les surtensions, la résistance ionique et l'approvisionnement en oxydant vont précisément intervenir dans les questions suivantes.

### Q33
> [!INDICATION]
> Laquelle des deux réactions a besoin d'une alimentation en dioxygène ? Placer celle-ci dans la goutte avant de nommer les électrodes.

> [!INDICATION]
> Suivre séparément le trajet d'un électron dans le conducteur et celui des espèces chargées dans la goutte.

#### Solution

Sous la goutte, il y a continuité métallique mais hétérogénéité de concentration en oxygène. En **zone 2**, le dioxygène arrive facilement depuis l'air : la réduction cathodique est

$$\mathrm{O_2(aq)}+2\mathrm{H_2O}+4e^-\longrightarrow4\mathrm{OH^-}.$$

En **zone 1**, pauvre en dioxygène, le fer fournit les électrons par oxydation anodique :

$$\mathrm{Fe(s)}\longrightarrow\mathrm{Fe^{2+}}+2e^-.$$

Multiplier la seconde équation par deux et additionner donne

$$\boxed{2\mathrm{Fe}+\mathrm{O_2(aq)}+2\mathrm{H_2O}
\longrightarrow2\mathrm{Fe^{2+}}+4\mathrm{OH^-}}.$$

**Flèches sur la figure C :**

| Milieu | Porteur | Sens à indiquer |
|---|---|---|
| Fer métallique | Électrons | Centre pauvre en oxygène (anode 1) vers périphérie aérée (cathode 2) |
| Goutte d'eau | $\mathrm{Fe^{2+}}$ produit en 1 | Depuis l'anode vers la région cathodique |
| Goutte d'eau | $\mathrm{OH^-}$ produit en 2 | Depuis la cathode vers la région anodique |

La rencontre des produits peut faire précipiter $\mathrm{Fe(OH)_2}$ si son seuil de solubilité est dépassé. Un dépôt visible n'indique donc pas nécessairement l'emplacement exact où les atomes de fer sont entrés en solution.

### Q34
> [!INDICATION]
> Placer sur un axe de potentiel les deux équilibres de Nernst aux conditions locales. Lequel faut-il ensuite déplacer pour tenir compte d'une surtension ?

> [!INDICATION]
> Au potentiel mixte, l'absence de courant dans un circuit extérieur exige-t-elle que chaque courant partiel soit nul ?

#### Solution

Pour le fer, l'activité du solide vaut un. Pour l'oxygène, la pression de référence est 1 bar. Les deux potentiels d'équilibre sont donc

$$E_{\mathrm{Fe}}=E^\circ_{\mathrm{Fe^{2+}/Fe}}+\frac{0{,}06}{2}\log_{10}(10^{-6})
=-0{,}62\ \mathrm V,$$

$$E_{\mathrm{O_2}}=E^\circ_{\mathrm{O_2/H_2O}}-0{,}06\,\mathrm{pH}
=0{,}81\ \mathrm V.$$

La dissolution du fer commence sans surtension dans le modèle de la question. En revanche, pour observer la réduction de l'oxygène, il faut abaisser le potentiel d'environ 0,50 V : son seuil cathodique pratique est **$+0{,}31$ V**.

**Construction de $i=f(E)$.** Prendre $E$ en abscisse et le courant algébrique en ordonnée. Un exemple de branches symétriques est donné, sur l'intervalle entre les seuils, par les deux droites de même pente $g>0$ :

$$i_a(E)=g(E+0{,}62\ \mathrm V),$$

$$i_c(E)=g(E-0{,}31\ \mathrm V).$$

La première part de zéro et monte dans les courants positifs. La seconde rejoint zéro en $+0{,}31$ V en venant des courants négatifs. Tracer aussi, si l'on souhaite lire une intersection, le symétrique $-i_c$ de la seconde branche. La condition est $i_a(E_c)=-i_c(E_c)$, soit

$$\boxed{E_c\simeq\frac{-0{,}62+0{,}31}{2}\ \mathrm V
\simeq-0{,}16\ \mathrm V}.$$

Au potentiel trouvé, il y a bien dissolution : seul le **courant total** est nul, pas le courant anodique. La valeur de ce courant n'est pas calculable sans information sur les pentes. Le milieu des deux seuils ne serait pas en général la réponse si les branches n'étaient pas symétriques.

### Q35
> [!INDICATION]
> Comparer la conduction ionique d'un film d'eau salée et d'un film d'eau peu minéralisée. Revenir ensuite au courant de corrosion de Q34.

#### Solution

L'eau salée du milieu marin contient davantage d'ions mobiles. À géométrie et humidification comparables, le chemin ionique a une résistance plus faible. Les pentes des branches $i(E)$ sont donc plus grandes dans le modèle fourni. L'égalité des courants anodique et cathodique en module se réalise à un **courant de corrosion plus intense**.

Par la loi de Faraday, la quantité de fer dissous par unité de temps est proportionnelle au courant anodique. On prévoit donc une **attaque plus rapide en milieu marin**, à protection identique. Il s'agit d'une conclusion cinétique ; il n'est pas nécessaire que le domaine thermodynamique de stabilité du fer change.

### IV.C — Protection des aimants

### Q36
> [!INDICATION]
> Remonter de l'épaisseur à la masse, puis à la quantité de matière. Combien de moles d'électrons faut-il faire passer pour déposer une mole de nickel ?

#### Solution

L'épaisseur est petite et le recouvrement supposé uniforme. Le volume de nickel vaut $S_rh$. En unités SI, $S_r=0{,}063\ \mathrm{m^2}$ et $h=50\times10^{-6}\ \mathrm m$. Il faut donc déposer

$$m_{\mathrm{Ni}}=\rho_{\mathrm{Ni}}S_rh\simeq2{,}80\times10^{-2}\ \mathrm{kg}.$$

Avec $M_{\mathrm{Ni}}=58{,}7\ \mathrm{g\,mol^{-1}}$, cela représente environ 0,478 mol. La réduction $\mathrm{Ni^{2+}}+2e^-\to\mathrm{Ni}$ mobilise deux électrons par ion : la charge nécessaire est proche de $9{,}2\times10^4$ C. En supposant le courant de dépôt égal au courant total :

$$\boxed{\Delta t=\frac{2\mathcal F\rho_{\mathrm{Ni}} S_rh}{M_{\mathrm{Ni}} I}
\simeq2{,}3\times10^4\ \mathrm s\simeq6{,}4\ \mathrm h}.$$

> [!METHODE]
> La chaîne d'unités permet de retrouver la formule sans la mémoriser : volume, puis kilogrammes, puis moles de métal, puis moles d'électrons, puis coulombs. Diviser les coulombs par les ampères donne les secondes.

### Q37
> [!INDICATION]
> La loi logarithmique utilise une **surtension**, non le potentiel de cathode lui-même. Par rapport à quel équilibre faut-il la calculer ?

> [!INDICATION]
> À durée et surface identiques, comparer la charge qui a réellement servi au dépôt à la charge utilisée en Q36.

#### Solution

Pour le couple $\mathrm{Ni^{2+}/Ni}$, la concentration indiquée correspond à l'activité unité dans l'approximation du sujet. Le potentiel d'équilibre est donc $-0{,}25$ V. En appliquant $-0{,}50$ V, on impose la surtension

$$\eta_{\mathrm{Ni}}=E_C-E_{\mathrm{eq}}=-0{,}25\ \mathrm V.$$

La relation donnée en volts et en $\mathrm{A\,dm^{-2}}$ devient $\log_{10}|j_{\mathrm{Ni}}|=-1/3$ pour la valeur numérique de la densité. D'où $|j_{\mathrm{Ni}}|\simeq0{,}464\ \mathrm{A\,dm^{-2}}$. Il faut cette fois conserver la surface en $\mathrm{dm^2}$ pour la multiplier par la densité :

$$|I_{\mathrm{Ni}}|=S_r|j_{\mathrm{Ni}}|\simeq2{,}92\ \mathrm A.$$

Seulement $2{,}92/4{,}0\simeq73\,\%$ de la charge sert à former le nickel. À durée inchangée, le nombre de moles et l'épaisseur sont réduits dans cette même proportion :

$$\boxed{h_{\mathrm{réel}}\simeq0{,}73\times50\ \mu\mathrm m\simeq37\ \mu\mathrm m}.$$

Environ 1,1 A peuvent alimenter une réaction parasite. La solution est acidifiée et le potentiel de l'équilibre $\mathrm{H^+/H_2}$ à pH 4,5 vaut $-0{,}27$ V sous 1 bar. La cathode est à un potentiel plus bas : la réaction **$2\mathrm{H^+}+2e^-\to\mathrm{H_2}$** peut consommer une partie des électrons. C'est un défaut de rendement *faradique*, non un changement de la masse volumique du dépôt.

### Q38
> [!INDICATION]
> Protection par isolement et protection par mise en contact avec un métal moins noble sont deux mécanismes différents. Lequel subsiste après une rayure ?

> [!INDICATION]
> Pour chaque couple de surfaces mouillées, chercher le potentiel commun auquel les deux courants nets sont opposés. Identifier le métal sur la branche anodique.

#### Solution

Une couche métallique continue et imperméable protège d'abord parce qu'elle sépare le fer de l'électrolyte. Lorsqu'elle se fissure, le métal support et le revêtement sont désormais en **court-circuit électronique** et tous deux en contact avec l'eau. Le classement des potentiels standard, $-0{,}76$ V pour le zinc, $-0{,}44$ V pour le fer et $-0{,}25$ V pour le nickel, indique l'ordre de noblesse usuel dans la comparaison demandée.

**Tracé de polarisation.** Pour chaque métal isolé dans le milieu, représenter le courant net de surface $i_M(E)$, croissant et nul à son potentiel de corrosion libre. À gauche du zéro domine la réduction de l'oxydant du milieu ; à droite domine l'oxydation du métal. On travaille en **courants de surface totaux**, en multipliant au besoin les densités par les aires exposées. Pour dessiner le point de fonctionnement d'un couple, tracer $i_M(E)$ pour le métal le moins noble et $-i_{M'}(E)$ pour le plus noble. Leur intersection se place entre les deux potentiels libres :

| Métal le moins noble, courbe montante | Métal le plus noble, courbe réfléchie descendante | Point de fonctionnement |
|---|---|---|
| Fer | Nickel | $i_{\mathrm{Fe}}=-i_{\mathrm{Ni}}>0$ |
| Zinc | Fer | $i_{\mathrm{Zn}}=-i_{\mathrm{Fe}}>0$ |

**Nickel fissuré.** Le courant net du fer est anodique : il y a dissolution dans la fissure. Les électrons gagnent le nickel où peut, en particulier, se réduire le dioxygène. Une grande aire de nickel peut alimenter un courant important rapporté à la petite aire de fer nu ; **l'attaque localisée peut être aggravée**.

**Zinc fissuré.** Le zinc fournit les électrons en s'oxydant. Le fer exposé est cathodique : la réduction s'y produit sans que le fer ait à fournir les électrons par sa propre dissolution. **Le zinc joue le rôle d'anode sacrificielle** tant qu'il en reste et que le contact est assuré. Les potentiels standard expliquent la comparaison qualitative ; les courbes de polarisation réelles seraient nécessaires pour chiffrer les courants et la durée de protection.

## Bilan

- **Énergie ou puissance ?** L'aire sous une courbe de charge donne l'énergie, son maximum donne la pointe. Un facteur de charge permet un bilan annuel, pas une garantie horaire.
- **Quel référentiel, quelle surface ?** La polaire de l'aile utilise $w$ et la corde ; l'effort utilise $L\ell$ ; le flux incident utilise $v_\infty$ et $2RL$. Ce choix précède tout calcul de rendement.
- **Quel angle ?** L'incidence commande la projection de la portance. Dans le générateur, c'est au contraire la différence entre deux phases de champ qui commande le couple. Dans les deux cas, vérifier le signe sur une configuration simple évite une erreur globale.
- **Quelle puissance est conservée ?** En régime établi, la puissance mécanique reçue par le générateur compense la puissance utile **et** les pertes. Le comptage des phases et la distinction crête/efficace donnent un contrôle indépendant du calcul de champ.
- **Stabilité, vitesse ou quantité ?** Un diagramme potentiel-pH indique les domaines stables ; les courbes de polarisation fixent un courant ; son intégrale fixe une masse par la loi de Faraday. Choisir le bon outil évite de tirer une conclusion cinétique d'une constante d'équilibre.
