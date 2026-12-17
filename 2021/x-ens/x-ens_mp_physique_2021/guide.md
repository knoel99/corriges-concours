# X-ENS MP — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63e965b87e88fca2968d9d586e96aaf8e50ae195#diff-eb5fb13e5f25737a3fe832f8fb3271d3e5017d0f3d4794a44af9a06711c00ffe) |

## Présentation du sujet

**Comment l’énergie solaire met-elle l’air en mouvement, et pourquoi cet air forme-t-il des nuages en montant ?** Les 43 questions de « Thermodynamique de l’atmosphère » suivent d’abord une parcelle d’air, puis étudient l’ensemble de la troposphère, avant de descendre à l’échelle d’une goutte.

Pour les quatre heures sans calculatrice, on peut répartir le travail de la façon suivante.

- **1 h 45 pour les Q1 à Q21** sur les bilans radiatifs, la stabilité d’une parcelle et l’équilibre liquide-vapeur.
- **1 h 05 pour les Q22 à Q33** sur le moteur ditherme, le maximum de puissance et la vitesse des vents.
- **55 min pour les Q34 à Q43** sur le coût de surface, le rayon critique et les gouttes en cavité.
- **15 min de relecture** pour les signes, les unités, les températures absolues et les arrondis.

Les trois parties sont indépendantes. Les Q1 à Q6, Q17 à Q18, Q22 à Q25 et Q34 à Q36 sont de bons points d’entrée. Les passages les plus délicats consistent à distinguer la parcelle de son environnement en Q7 à Q13 et à choisir la frontière du système en Q26 et Q31. Si le calcul de la Q13 résiste, l’équation (2) de l’énoncé permet de poursuivre.

Pour les applications numériques, garder les valeurs intermédiaires jusqu’au dernier calcul. Le sujet demande deux chiffres significatifs aux Q1 à Q3 et un seul ensuite. Les valeurs relevées sur les axes des figures servent de données de lecture.

## 1 — Structure verticale de l’atmosphère

On commence par déterminer quelle surface émet vers l’espace. On étudie ensuite la réaction d’une parcelle à un déplacement et l’effet d’une condensation sur sa température. Les dernières questions établissent la loi de variation de la pression de vapeur saturante.

**Rappel de cours.** Une puissance surfacique multipliée par une aire donne une puissance. Pour un bilan par unité d’aire, toutes les faces du modèle plan ont la même aire, qui se simplifie. En régime stationnaire, la puissance totale reçue par chaque système égale la puissance totale qu’il cède.

### Q1

> [!INDICATION]
> Isoler un mètre carré de sol. Repérer dans l’énoncé le flux qui lui parvient effectivement et la face par laquelle il rayonne.

#### Solution

À l’équilibre, le flux émis par le sol compense le flux solaire absorbé. La loi de Stefan donne $sT_0^4=I$, d’où

$$T_0=\left(\frac{I}{s}\right)^{1/4}$$

Pour le calcul mental, on utilise

$$\left(\frac{220}{5{,}67\times10^{-8}}\right)^{1/4}=10^2\left(\frac{220}{5{,}67}\right)^{1/4}$$

L’annexe fournit la dernière racine, d’où

$$\boxed{T_0\simeq 2{,}5\times10^2\ \mathrm{K}}$$

La température obtenue est inférieure au point de fusion de la glace et très en dessous des quelque $290\ \mathrm{K}$ observés en moyenne au sol. **Ce modèle sous-estime la température moyenne au sol.**

### Q2

> [!INDICATION]
> Dessiner une flèche par flux. Suivre séparément le rayonnement solaire et le rayonnement infrarouge.

> [!INDICATION]
> Écrire deux bilans locaux. Pour les contrôler, entourer ensuite le sol et la couche d’une seule frontière.

#### Solution

Le rayonnement solaire traverse la couche et atteint le sol. Le rayonnement infrarouge du sol est entièrement absorbé par la couche, qui émet par ses deux faces. Les bilans de la couche puis du sol s’écrivent

$$2sT_a^4=sT_0^4$$

$$sT_0^4=I+sT_a^4$$

Par élimination, le flux sortant au sommet vaut $sT_a^4=I$. On obtient

$$T_a=\left(\frac{I}{s}\right)^{1/4}$$

$$T_0=2^{1/4}T_a$$

On retrouve pour $T_a$ la valeur numérique de la Q1. En utilisant $2^{1/4}\simeq1{,}2$ donné en annexe, on obtient

$$\boxed{T_a\simeq 2{,}5\times10^2\ \mathrm{K}}$$

$$\boxed{T_0\simeq 3{,}0\times10^2\ \mathrm{K}}$$

Le rayonnement infrarouge descendant réchauffe le sol sans modifier le flux total perdu vers l’espace. C’est **l’effet de serre**. Le modèle à une couche entièrement absorbante surestime légèrement la température moyenne au sol.

> [!METHODE]
> Dans le bilan global, les échanges entre le sol et l’atmosphère se compensent. On peut ainsi retrouver directement la température de la couche qui rayonne vers l’espace. Pour connaître celle du sol, il faut revenir à un bilan local.

### Q3

> [!INDICATION]
> Construire une mole du mélange à partir des fractions molaires. Vérifier sous quelle forme se trouvent les éléments dont l’annexe fournit les masses molaires.

#### Solution

L’air sec contient environ **78 % de diazote et 21 % de dioxygène** en quantité de matière. La masse molaire du mélange est la moyenne des masses molaires pondérée par les fractions molaires. Attention aux données atomiques de l’annexe. Les molécules sont diatomiques.

En négligeant les autres gaz et en normalisant ces proportions, on trouve

$$M\simeq\frac{0{,}78\times 2M_{\mathrm N}+0{,}21\times 2M_{\mathrm O}}{0{,}78+0{,}21}$$

$$\boxed{M\simeq 29\ \mathrm{g\,mol^{-1}}}$$

### Q4

> [!INDICATION]
> Isoler une tranche d’air horizontale de faible épaisseur. Faire son bilan de forces, puis éliminer la masse volumique par l’équation d’état.

> [!INDICATION]
> Développer la différentielle du logarithme dans (1). La relation de Mayer permet de réécrire le coefficient de la différentielle de pression.

#### Solution

L’axe vertical est ascendant. Pour une tranche de section $A$ et d’épaisseur $\mathrm dz$, les forces de pression sur les faces latérales n’ont pas de composante verticale. L’équilibre s’écrit au premier ordre

$$[P(z)-P(z+\mathrm dz)]A-\rho gA\,\mathrm dz=0$$

On divise par le volume de la tranche pour obtenir

$$\frac{\mathrm dP}{\mathrm dz}=-\rho g$$

La loi des gaz parfaits donne $\rho=MP/(RT)$. Avec la relation de Mayer, $1/\gamma-1=-R/C_p$. En effet, $1/\gamma=C_v/C_p$ et $C_v-C_p=-R$. Pour une quantité de matière fixée, l’équation (1) s’écrit donc

$$\frac{\mathrm dS}{n}=C_p\frac{\mathrm dT}{T}-R\frac{\mathrm dP}{P}$$

L’hypothèse isentropique annule le membre de gauche. En multipliant par $T$, on obtient

$$C_p\,\mathrm dT=RT\frac{\mathrm dP}{P}$$

En substituant le gradient hydrostatique, il vient $C_p\,\mathrm dT=-Mg\,\mathrm dz$. L’intégration à partir du sol donne

$$\boxed{T(z)=T_0-\frac{Mg}{C_p}z}$$

### Q5

> [!INDICATION]
> Se rappeler la capacité thermique molaire à volume constant d’un gaz diatomique, puis utiliser Mayer. Examiner les unités du résultat avant de passer au kilomètre.

#### Solution

Pour un gaz parfait diatomique aux températures considérées, $C_v=5R/2$ et $C_p=7R/2$. Les trois degrés de liberté de translation et les deux de rotation contribuent à l’énergie interne, les vibrations étant négligées. Le gradient sec vaut donc

$$\Gamma_{\mathrm s}=-\frac{2Mg}{7R}$$

Avec $M=29\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et $g\simeq 10\ \mathrm{m\,s^{-2}}$, on obtient

$$\boxed{\Gamma_{\mathrm s}\simeq-1\times10^1\ \mathrm{K\,km^{-1}}}$$

> [!PIEGE]
> Avec les masses molaires en kilogrammes par mole, le quotient $Mg/C_p$ s’exprime en kelvins par mètre. La variation sur un kilomètre est mille fois plus grande. Ici le gradient est signé, il est négatif lorsque l’air se refroidit en montant.

### Q6

> [!INDICATION]
> Quelle grandeur d’état de la parcelle est conservée quand le transfert thermique et la création d’entropie sont simultanément nuls ?

#### Solution

La transformation adiabatique réversible n’entraîne ni échange ni création d’entropie. Cette propriété concerne la parcelle, même si le milieu ambiant présente un profil quelconque. L’intégration de l’équation (1) à entropie constante donne

$$C_p\ln\frac{T_f}{T_i}=R\ln\frac{P_f}{P_i}$$

$$\boxed{T_f=T_i\left(\frac{P_f}{P_i}\right)^{R/C_p}}$$

### Q7

> [!INDICATION]
> Comparer les masses volumiques dans le nouvel état, en identifiant la grandeur commune à la parcelle et à son environnement.

> [!INDICATION]
> Après avoir retiré la perturbation, comparer le sens de la résultante du poids et de la poussée d’Archimède à celui du déplacement initial.

#### Solution

Notons $T_e=T(z_i+\mathrm dz)$ la température extérieure à l’arrivée. La parcelle et l’air environnant sont à la même pression, donc $\rho_f/\rho_e=T_e/T_f$. La résultante du poids et de la poussée d’Archimède sur la parcelle de volume $V$ a pour projection sur l’axe ascendant $(\rho_e-\rho_f)Vg$.

En divisant par la masse $\rho_f V$, on trouve l’accélération initiale après libération

$$a_z=g\left(\frac{T_f}{T_e}-1\right)$$

Pour un déplacement initial **vers le haut**, deux cas se présentent.

- Si $T_f<T_e$, la parcelle plus dense redescend vers son niveau initial. L’atmosphère est **stable**.
- Si $T_f>T_e$, la parcelle plus légère poursuit son ascension. L’atmosphère est **instable**.

Pour un déplacement initial vers le bas, si $T_f>T_e$, la parcelle remonte vers son niveau initial et l’atmosphère est stable. Si $T_f<T_e$, la parcelle poursuit sa descente et l’atmosphère est instable. La stabilité correspond toujours à une force de rappel.

### Q8

> [!INDICATION]
> Développer la relation de la Q6 pour une variation infinitésimale de pression. Calculer séparément la température de l’air que retrouve la parcelle.

> [!INDICATION]
> Dans le développement au premier ordre, utiliser la masse volumique au point de départ pour le gradient de pression.

#### Solution

Posons $\delta P=P_f-P_i$. On utilise le développement de $(1+x)^\alpha$ au voisinage de zéro avec $x=\delta P/P_i$. La Q6 donne alors au premier ordre

$$T_f-T_i=\frac{RT_i}{C_pP_i}\frac{\mathrm dP}{\mathrm dz}(z_i)\,\mathrm dz+o(\mathrm dz)$$

À l’altitude initiale, l’équilibre hydrostatique permet de remplacer le coefficient de $\mathrm dz$ par $\Gamma_{\mathrm s}$. La variation de température du milieu extérieur vérifie de son côté

$$T_e-T_i=\Gamma\,\mathrm dz+o(\mathrm dz)$$

La différence entre les deux températures à l’arrivée vaut donc

$$T_f-T_e=(\Gamma_{\mathrm s}-\Gamma)\,\mathrm dz+o(\mathrm dz)$$

On retrouve à la neutralité le **gradient du profil isentropique des Q4 et Q5**.

$$\boxed{\Gamma=-\frac{Mg}{C_p}}$$

L’atmosphère est stable pour $\Gamma>\Gamma_{\mathrm s}$ et instable pour $\Gamma<\Gamma_{\mathrm s}$.

> [!METHODE]
> La Q7 donne une force du signe de $T_f-T_e$. Une force de rappel doit avoir le signe opposé à celui de $\mathrm dz$. Ce test traite simultanément une perturbation vers le haut et une perturbation vers le bas.

### Q9

> [!INDICATION]
> Repérer l’ordre des axes de la figure 1. Mesurer une variation de température sur deux intervalles d’altitude éloignés.

> [!INDICATION]
> Chercher ensuite où la tangente à la courbe devient parallèle à une droite représentant le gradient de la Q8.

#### Solution

La figure 1 porte la température en abscisse et l’altitude en ordonnée. On estime $\Gamma$ par $\Delta T/\Delta z$.

**Près du sol**, on lit environ 296 K à 0 km et 254 K à 2 km. On en déduit

$$\Gamma_{\text{bas}}\simeq\frac{254-296}{2}\ \mathrm{K\,km^{-1}}$$

$$\boxed{\Gamma_{\text{bas}}\simeq -2\times10^1\ \mathrm{K\,km^{-1}}}$$

**En altitude**, on lit environ 215 K à 10 km et 214 K à 15 km. La baisse d’environ 1 K sur 5 km donne un gradient presque nul,

$$\boxed{\Gamma_{\text{haut}}\simeq -0{,}2\ \mathrm{K\,km^{-1}}}$$

Pour situer la transition, tracer une direction de référence correspondant à un déplacement de 10 K vers la gauche quand on monte de 1 km. Faire glisser cette direction jusqu’à la tangence.

Entre 3 et 4 km, la température passe d’environ 241 à 231 K. C’est dans cet intervalle que la pente de la tangente correspond au gradient sec. Le profil est **instable dans les trois à quatre premiers kilomètres et stable au-dessus**. La variation de température en haute altitude est à la limite de la précision du tracé.

> [!PIEGE]
> Une droite verticale sur cette figure correspond à une température constante. Le coefficient directeur habituel sur la feuille représente la variation d’altitude par kelvin, qui est l’inverse du gradient demandé.

### Q10

> [!INDICATION]
> Chercher une rupture de pente sur la figure 2. Comparer chaque portion au profil radiatif, puis au gradient de neutralité sèche.

#### Solution

Sur la figure 2, la température décroît presque linéairement d’environ 288 K au sol à 216 K vers 11 km. La pente $\Delta T/\Delta z$ vaut environ $-7\ \mathrm{K\,km^{-1}}$. C’est la **troposphère**. Sur les cinq premiers kilomètres, la baisse est d’environ 30 K sur la figure 2 et 70 K sur la figure 1. À altitude comparable, le gradient moyen du profil standard est donc environ deux fois moins raide. La convection transporte de l’énergie vers le haut et atténue la forte décroissance prévue près du sol par le seul rayonnement. La pente est même moins raide que celle de l’adiabatique sèche.

La **tropopause** marque la rupture de pente vers 11 km. De là à 20 km, la **basse stratosphère** représentée est pratiquement isotherme, donc stable, comme le haut du profil radiatif. La redistribution convective a modifié le profil sur toute une couche, dont l’épaisseur diffère de celle de la zone initialement instable.

### Q11

> [!INDICATION]
> Comparer, au début de l’ascension, la pression partielle qu’aurait la vapeur sans changement d’état et la pression de vapeur saturante à la nouvelle température.

> [!INDICATION]
> Chercher ce que devient l’énergie libérée lors du changement d’état, en gardant la parcelle entière comme système fermé.

#### Solution

Initialement, $P_v=P_{\mathrm{sat}}(T)$. En l’absence de condensation, la fraction molaire resterait constante et la pression partielle $P_v=x_v P$ diminuerait dans la même proportion que la pression totale. En montant, la parcelle se détend et se refroidit. Si $P_{\mathrm{sat}}$ descend sous cette valeur hypothétique de $P_v$, une partie de la vapeur se liquéfie. L’énergie libérée réduit le refroidissement de la parcelle, même sans apport thermique extérieur.

Dans une atmosphère neutre au sens du critère sec, la parcelle devient alors plus chaude que son environnement. Si l’effet de la charge en gouttelettes reste négligeable, la poussée d’Archimède l’emporte sur le poids. **L’ascension se poursuit et un nuage se forme.**

> [!PIEGE]
> Adiabatique signifie que la frontière de la parcelle ne laisse pas passer de chaleur. Les échanges d’énergie entre vapeur, liquide et air à l’intérieur de cette frontière restent possibles.

### Q12

> [!INDICATION]
> Différentier le quotient exact avant de faire l’approximation de mélange dilué. Quelle quantité de matière reste constante lorsque l’eau se condense ?

#### Solution

La quantité $n_a$ d’air sec est constante. En différentiant la fraction molaire, on trouve

$$\mathrm dx_v=\frac{n_a}{(n_a+n_v)^2}\,\mathrm dn_v$$

Le coefficient de $\mathrm dn_v$ s’écrit aussi $(1+n_v/n_a)^{-2}/n_a$. Pour $n_v\ll n_a$, on peut donc écrire

$$\boxed{\mathrm dx_v\simeq\frac{\mathrm dn_v}{n_a}}$$

### Q13

> [!INDICATION]
> Compter les moles qui quittent la phase vapeur. Utiliser l’entropie de la phase gazeuse telle que la définit la question.

> [!INDICATION]
> Multiplier l’expression de la variation d’entropie par la température, puis diviser par la quantité d’air sec. Éliminer ensuite la pression comme à la Q4.

#### Solution

Notons $L=\Delta_{\mathrm{vap}}H$ l’enthalpie molaire de vaporisation. La condensation de $-\mathrm dn_v$ moles libère l’enthalpie $\mathrm dH_{\mathrm{cond}}=-L\,\mathrm dn_v$. Avec $\mathrm dn_v<0$, cette libération d’enthalpie est bien positive. Pour la phase gazeuse, l’énoncé prescrit $T\,\mathrm dS=\mathrm dH_{\mathrm{cond}}$. En reprenant la différentielle de la Q4, on a donc

$$n_a C_p\,\mathrm dT-n_aRT\frac{\mathrm dP}{P}=-L\,\mathrm dn_v$$

D’après la Q12, le bilan divisé par $n_a$ s’écrit

$$C_p\,\mathrm dT-RT\frac{\mathrm dP}{P}=-L\,\mathrm dx_v$$

On utilise la relation hydrostatique locale avec la densité de la parcelle, en négligeant l’écart de densité avec l’air extérieur dans le calcul du gradient de pression. Ainsi $RT\,\mathrm dP/P=-Mg\,\mathrm dz$, d’où

$$\boxed{-\Delta_{\mathrm{vap}}H\frac{\mathrm dx_v}{\mathrm dz}=C_p\frac{\mathrm dT}{\mathrm dz}+Mg}$$

En distinguant la température extérieure $T_e$ de celle de la parcelle, l’hydrostatique extérieure donnerait $-RT\,\mathrm dP/P=Mg(T/T_e)\,\mathrm dz$. La relation (2) revient à prendre $T/T_e\simeq 1$ dans ce terme.

Comme $\mathrm dx_v/\mathrm dz<0$ lors de la condensation, le gradient est moins négatif que le gradient sec.

> [!PIEGE]
> Appliquer l’isentropie de la parcelle complète à la seule phase gazeuse supprimerait l’effet cherché. La variation d’entropie de la phase gazeuse tient compte ici de l’énergie cédée par l’eau qui se condense.

### Q14

> [!INDICATION]
> Intégrer l’équation (2) entre les deux altitudes, en laissant la fraction molaire sous forme d’une dérivée. Les valeurs aux deux extrémités suffisent.

#### Solution

Entre 0 et $h$, la fraction molaire passe de $x_v^{(i)}$ à zéro. Comme $L$ est constant, l’intégrale ne dépend que des valeurs extrêmes du trajet

$$-L\int_0^h\frac{\mathrm dx_v}{\mathrm dz}\,\mathrm dz=L[x_v(0)-x_v(h)]$$

L’intégration de (2) donne alors

$$C_p[T(h)-T(0)]+Mgh=Lx_v^{(i)}$$

$$\boxed{\Gamma_h=-\frac{Mg}{C_p}+\frac{\Delta_{\mathrm{vap}}H\,x_v^{(i)}}{C_ph}}$$

### Q15

> [!INDICATION]
> Comparer, pour une mole d’air sec, le gain d’énergie potentielle sur toute la montée et l’enthalpie libérée. Reporter leur différence dans la Q14.

#### Solution

Avec $C_p=7R/2$, la formule précédente devient

$$\Gamma_h=\frac{2}{7R}\left(\frac{Lx_v^{(i)}}{h}-Mg\right)$$

Pour $x_v^{(i)}=0{,}04$ et $h=10^4\ \mathrm m$, le calcul peut se faire sur l’ensemble de la montée. On retranche le gain d’énergie potentielle de l’enthalpie libérée, en joules par mole, avant d’arrondir. Puis on divise par $C_p$ et par la hauteur en kilomètres, soit

$$\Gamma_h\simeq\frac{4{,}1\times10^4\times0{,}04-0{,}029\times10\times10^4}{(7\times8{,}314/2)\times10}\ \mathrm{K\,km^{-1}}$$

$$\boxed{\Gamma_h\simeq-4\ \mathrm{K\,km^{-1}}}$$

Le profil standard de la figure 2 est **intermédiaire entre le profil sec et ce profil équatorial humide**. L’énergie de condensation compense une partie du refroidissement par détente, ce qui explique une décroissance moins rapide sous les latitudes humides.

> [!PIEGE]
> Les deux gradients sont négatifs. Un refroidissement moins rapide correspond à un gradient plus grand algébriquement et plus petit en valeur absolue.

### Q16

> [!INDICATION]
> Considérer l’aire sur laquelle se répartit un faisceau solaire selon son incidence. Suivre ensuite une boucle complète de la figure 3.

> [!INDICATION]
> Sur chaque branche verticale, préciser le sens de variation de la température et ce qu’il implique pour l’humidité relative.

#### Solution

En moyenne annuelle, les rayons solaires arrivent plus près de la verticale à l’équateur. Un même faisceau éclaire une surface plus petite, ce qui accroît le flux reçu par unité d’aire et favorise $T_1>T_0$.

Pour une incidence $i$ mesurée depuis la normale, une surface horizontale d’aire $A$ intercepte un faisceau de section droite $A\cos i$. C’est l’origine du facteur géométrique qui intervient dans le bilan moyen.

La figure 3 montre **deux cellules de Hadley**. Près de la surface, l’air converge des latitudes subtropicales vers l’équateur, où l’océan le réchauffe et l’humidifie. Il s’élève, se détend et se refroidit. La condensation produit des nuages, et la chaleur libérée entretient l’ascendance. Les gouttelettes grossissent et donnent de fortes pluies équatoriales.

En altitude, l’air s’écoule vers les deux tropiques. Appauvri en vapeur d’eau, il redescend vers $30^\circ$ de latitude dans chaque hémisphère, se réchauffe par compression et voit son humidité relative diminuer. Les régions de subsidence sont donc plutôt sèches. Le retour vers l’équateur au sol ferme les cellules.

### Q17

> [!INDICATION]
> Développer les deux produits de la définition de l’enthalpie libre. Commencer par une seule phase à quantité de matière constante.

> [!INDICATION]
> Pour recomposer le système entier, exprimer la quantité de liquide à l’aide des deux quantités données dans la question.

#### Solution

Pour une mole de corps pur en une seule phase, on différentie $G=U+PV-TS$ à quantité fixée. La règle de dérivation d’un produit donne

$$\mathrm dG=\mathrm dU+P\,\mathrm dV+V\,\mathrm dP-T\,\mathrm dS-S\,\mathrm dT$$

Dans une phase pure à quantité constante, la relation (6) se réduit à $\mathrm dU=T\,\mathrm dS-P\,\mathrm dV$. Les termes en $\mathrm dS$ et $\mathrm dV$ se compensent. Pour les grandeurs molaires de chacune des phases, il reste

$$\boxed{\mathrm dG_{l,m}=-S_{l,m}\,\mathrm dT+V_{l,m}\,\mathrm dP}$$

$$\boxed{\mathrm dG_{v,m}=-S_{v,m}\,\mathrm dT+V_{v,m}\,\mathrm dP}$$

En négligeant l’interface, l’extensivité donne pour les deux phases réunies

$$\boxed{G=(n-n_v)G_{l,m}+n_vG_{v,m}}$$

### Q18

> [!INDICATION]
> À température et pression fixées, faire varier uniquement la répartition de l’eau entre les deux phases. Exploiter la possibilité d’un transfert dans chaque sens.

#### Solution

À température, pression et quantité totale d’eau fixées, la variation de $G$ au cours d’un transfert de matière est

$$\mathrm dG=(G_{v,m}-G_{l,m})\,\mathrm dn_v$$

À la coexistence, les deux sens de transfert sont possibles. Le minimum de $G$ exige donc

$$\boxed{G_{v,m}(T,P)=G_{l,m}(T,P)}$$

> [!METHODE]
> À température et pression imposées, l’expression de la Q17 est affine en $n_v$. Si son coefficient directeur est positif, la vaporisation augmente $G$ et le minimum se trouve du côté liquide. S’il est négatif, le minimum se trouve du côté vapeur. Seule une pente nulle permet la coexistence.

### Q19

> [!INDICATION]
> Écrire deux fois la condition de la Q18 en se déplaçant sur la courbe de coexistence. Les deux coordonnées du point changent.

> [!INDICATION]
> Utiliser la différentielle de la Q17, puis exprimer la différence des entropies molaires à l’aide de la différence des enthalpies molaires.

#### Solution

Posons $P=P_{\mathrm{sat}}(T)$ et $\mathrm dP=P_{\mathrm{sat}}'(T)\,\mathrm dT$. Les deux conditions de coexistence s’écrivent à l’ordre un en $\mathrm dT$

$$G_{v,m}(T,P)=G_{l,m}(T,P)$$

$$G_{v,m}(T+\mathrm dT,P+\mathrm dP)=G_{l,m}(T+\mathrm dT,P+\mathrm dP)$$

Par soustraction, les variations des deux enthalpies libres molaires sont égales le long de la courbe. La Q17 donne

$$-S_{v,m}\,\mathrm dT+V_{v,m}\,\mathrm dP=-S_{l,m}\,\mathrm dT+V_{l,m}\,\mathrm dP$$

On rassemble séparément les variations de pression et de température, ce qui donne

$$(V_{v,m}-V_{l,m})\,\mathrm dP=(S_{v,m}-S_{l,m})\,\mathrm dT$$

Or $G_m=H_m-TS_m$. À l’équilibre, l’égalité des enthalpies libres molaires entraîne $T(S_{v,m}-S_{l,m})=\Delta_{\mathrm{vap}}H$. On trouve la relation de Clapeyron

$$\boxed{\frac{\mathrm dP_{\mathrm{sat}}}{\mathrm dT}=\frac{\Delta_{\mathrm{vap}}H}{T(V_{v,m}-V_{l,m})}}$$

L’enthalpie de vaporisation et l’augmentation de volume sont positives. **La pression de vapeur saturante augmente avec la température.**

### Q20

> [!INDICATION]
> Après les approximations de l’énoncé, séparer les variables de pression et de température. Fixer la constante d’intégration en utilisant le point de référence.

#### Solution

En négligeant $V_{l,m}$ devant $V_{v,m}$ et en posant $V_{v,m}=RT/P_{\mathrm{sat}}$, il vient

$$\mathrm d\ln P_{\mathrm{sat}}=\frac{L}{R}\frac{\mathrm dT}{T^2}$$

Avec $L$ constant, l’intégration entre $T_0$ et $T$ se ramène à

$$\int_{P_{\mathrm{sat}}(T_0)}^{P_{\mathrm{sat}}(T)}\frac{\mathrm dp}{p}=\frac{L}{R}\int_{T_0}^T\frac{\mathrm dt}{t^2}$$

Une primitive de $1/t^2$ est $-1/t$. Il vient donc

$$\boxed{\ln\frac{P_{\mathrm{sat}}(T)}{P_{\mathrm{sat}}(T_0)}=C\left(\frac1{T_0}-\frac1T\right)}$$

$$\boxed{C=\frac{\Delta_{\mathrm{vap}}H}{R}}$$

> [!PIEGE]
> Le coefficient $C$ a la dimension d’une température. Pour une température supérieure à la référence, le logarithme doit être positif d’après la Q19. Cette vérification détecte une inversion des deux termes en température inverse.

### Q21

> [!INDICATION]
> Appliquer la Q20 à chacune des deux variétés d’eau et chercher une grandeur relative sensible à la température.

> [!INDICATION]
> Suivre la composition de la vapeur restante après plusieurs précipitations. Distinguer les informations fournies par la composition et par la profondeur de la glace.

#### Solution

Notons $q(T)$ le rapport des pressions de vapeur saturante des eaux contenant respectivement de l’oxygène 18 et de l’oxygène 16. En soustrayant les relations de la Q20 pour leurs enthalpies de vaporisation $L_{18}$ et $L_{16}$, on trouve

$$\ln\frac{q(T)}{q(T_0)}=\frac{L_{18}-L_{16}}{R}\left(\frac1{T_0}-\frac1T\right)$$

Le partage des isotopes entre vapeur et condensat dépend donc de la température. Les seules données du sujet ne fixent pas le sens du fractionnement. On sait expérimentalement que l’eau contenant de l’oxygène 18 est moins volatile et se condense préférentiellement.

Lors du refroidissement d’une masse d’air en route vers les pôles, les précipitations successives appauvrissent la vapeur restante en oxygène 18. À origine et trajet comparables, les neiges polaires sont d’autant plus pauvres en oxygène 18 que le refroidissement a été prononcé.

**La mesure du rapport isotopique dans les couches datées d’une carotte de glace, après étalonnage local, permet de reconstituer les variations passées de température.** Les deux isotopes étant stables, le rapport ne varie pas par décroissance radioactive.

> [!METHODE]
> Chaque précipitation peut être enrichie en oxygène 18 par rapport à la vapeur dont elle provient et néanmoins être plus pauvre en oxygène 18 que la précédente. Les deux comparaisons ont des références différentes. La profondeur renseigne sur la chronologie du dépôt.

## 2 — La troposphère vue comme une machine thermique

La circulation atmosphérique transporte de la chaleur et fournit du travail. Pour comprendre ce que coûte un transfert thermique rapide, on interpose des résistances entre le fluide et les thermostats de la figure 4.

**Rappel de cours.** L’énergie interne et l’entropie sont des fonctions d’état. Leurs variations s’annulent sur un cycle. Les transferts thermiques et le travail dépendent du chemin suivi. Dans cette partie, $R$ désigne une résistance thermique, en $\mathrm{K\,W^{-1}}$.

### Q22

> [!INDICATION]
> Définir le rendement par les grandeurs utiles au fonctionnement du moteur. Commencer par le bilan d’énergie sur un cycle complet.

> [!INDICATION]
> Écrire ensuite le bilan d’entropie en conservant les signes des chaleurs reçues. Repérer la condition pour que la borne soit atteinte.

#### Solution

Soient $Q_c>0$ et $Q_f<0$ les transferts thermiques algébriques reçus des thermostats chaud et froid. Le travail reçu par le fluide est $W<0$. Sur un cycle, le premier principe donne $W+Q_c+Q_f=0$. Le rendement rapporte le travail fourni à la chaleur prélevée à la source chaude. Sa définition puis le bilan d’énergie donnent

$$\xi=\frac{-W}{Q_c}$$

$$\xi=1+\frac{Q_f}{Q_c}$$

L’entropie du fluide retrouve sa valeur initiale. Les thermostats ont échangé des chaleurs opposées à celles reçues par le fluide. La variation d’entropie de l’ensemble, égale à l’entropie créée, vaut donc

$$S_{\text{créée}}=-\frac{Q_c}{T_c}-\frac{Q_f}{T_f}$$

Le second principe impose ainsi

$$\frac{Q_c}{T_c}+\frac{Q_f}{T_f}\leq 0$$

En multipliant par $T_f/Q_c$, on obtient $\xi\leq\xi_c$. Un cycle réversible atteint la borne de Carnot

$$\boxed{\xi_c=1-\frac{T_f}{T_c}}$$

### Q23

> [!INDICATION]
> Suivre le sens physique de chaque transfert sur la figure 4. Pour ordonner les deux températures internes, imaginer d’abord le fluide en contact avec ses seules sources effectives.

#### Solution

Le moteur reçoit de la chaleur pendant l’isotherme chaude, en rejette pendant l’isotherme froide et fournit du travail. Ainsi **$Q_1>0$, $Q_2<0$ et $W<0$**.

La chaleur traverse spontanément chaque résistance du côté chaud vers le côté froid. Pour le fluide, la borne de Carnot de la Q22 se calcule avec les températures de contact. Elle vaut $1-T_2/T_1$. Un rendement strictement positif exige donc que $T_1$ dépasse $T_2$. Par conséquent,

$$\boxed{T_c>T_1}$$

$$\boxed{T_1>T_2}$$

$$\boxed{T_2>T_f}$$

> [!PIEGE]
> La flèche $Q_2$ de la figure 4 fixe le sens positif choisi pour le transfert. La valeur algébrique trouvée indique dans quel sens la chaleur circule réellement.

### Q24

> [!INDICATION]
> Utiliser la définition d’une résistance thermique en orientant le flux vers le fluide. Distinguer le flux et la quantité de chaleur échangée.

#### Solution

La puissance thermique reçue par le fluide est la différence de température entre le thermostat et le fluide divisée par la résistance thermique $R$. Elle reste constante sur chaque isotherme de durée $\tau$, donc

$$\boxed{Q_1=\frac{\tau}{R}(T_c-T_1)}$$

$$\boxed{Q_2=\frac{\tau}{R}(T_f-T_2)}$$

### Q25

> [!INDICATION]
> Utiliser le premier principe sur un cycle. Distinguer la durée d’un échange et la durée nécessaire pour revenir à l’état de départ.

#### Solution

Chacune des deux isothermes dure $\tau$. Les adiabatiques peuvent donner lieu à du travail même si elles sont rapides. Le premier principe sur le cycle permet d’en tenir compte sans les étudier séparément.

La durée des adiabatiques étant négligeable, la puissance motrice moyenne est $\mathcal P=-W/(2\tau)$. Le premier principe donne $-W=Q_1+Q_2$, d’où

$$\boxed{\mathcal P=\frac{T_c-T_1+T_f-T_2}{2R}}$$

### Q26

> [!INDICATION]
> Placer mentalement la frontière sur le pointillé de la figure 4. Quelles températures le fluide rencontre-t-il aux endroits où la chaleur traverse cette frontière ?

> [!INDICATION]
> Conserver d’abord le terme de création d’entropie. Remplacer les transferts par les expressions de la Q24 seulement après avoir écrit le bilan.

#### Solution

La frontière du fluide $\mathcal F$ est aux températures $T_1$ et $T_2$ pendant les échanges. Sur un cycle, le second principe appliqué au fluide seul donne

$$0=\frac{Q_1}{T_1}+\frac{Q_2}{T_2}+S_{\text{créée},\mathcal F}$$

L’entropie créée étant positive ou nulle, la somme des deux termes d’échange est négative ou nulle. Après substitution des transferts de la Q24 et division par $\tau/R$, on trouve

$$\frac{T_c-T_1}{T_1}+\frac{T_f-T_2}{T_2}\leq 0$$

On en tire

$$\boxed{\frac{T_c}{T_1}+\frac{T_f}{T_2}\leq 2}$$

L’égalité retenue dans la suite traduit la réversibilité interne du fluide. Les résistances sont extérieures à ce système.

> [!METHODE]
> Si on élargissait le système jusqu’aux faces extérieures des résistances, les températures d’échange deviendraient celles des thermostats. On retrouverait la borne de la Q22, mais on perdrait l’information précise sur les deux températures du fluide.

### Q27

> [!INDICATION]
> Dans l’égalité de la Q26, isoler le terme qui dépend de $T_2$. Diviser ensuite toutes les températures de la Q25 par $T_c$.

> [!INDICATION]
> Pour factoriser, regrouper les deux termes dépendant de la température du thermostat froid.

#### Solution

En posant $X=T_1/T_c$ et $\eta=T_f/T_c$, l’égalité de la Q26 donne $T_f/T_2=2-1/X$. On en tire

$$T_2=\frac{T_fX}{2X-1}$$

La Q25 devient

$$\mathcal P=\frac{T_c}{2R}\left(1-X+\eta-\frac{\eta X}{2X-1}\right)$$

En réduisant les deux derniers termes au même dénominateur, on utilise

$$1-\frac{X}{2X-1}=-\frac{1-X}{2X-1}$$

On peut ainsi écrire $\mathcal P=T_c f(X,\eta)/(2R)$ avec

$$\boxed{f(X,\eta)=(1-X)\left(1-\frac{\eta}{2X-1}\right)}$$

### Q28

> [!INDICATION]
> Examiner le signe de chaque température absolue dans l’expression de $T_2$. Une autre inégalité de la Q23 permet de resserrer l’intervalle.

#### Solution

Comme $T_f/T_2$ est strictement positif, $2-1/X>0$, donc **$X>1/2$**. On peut donc multiplier par $2X-1$ sans changer le sens d’une inégalité. La condition $T_1>T_2$ devient

$$XT_c>\frac{XT_f}{2X-1}$$

On simplifie par $XT_c$ et l’on obtient $2X-1>\eta$. La condition $T_1<T_c$ fixe l’autre borne. Le domaine moteur est ainsi

$$\boxed{X\in\left]\frac{1+\eta}{2},1\right[}$$

### Q29

> [!INDICATION]
> Chercher les points stationnaires en maintenant le rapport des températures extérieures constant. Utiliser le domaine précédent pour sélectionner les solutions.

> [!INDICATION]
> Étudier le signe de la dérivée de part et d’autre du point retenu. Pour évaluer la puissance, revenir à la forme factorisée.

#### Solution

Les facteurs $T_c$ et $1/(2R)$ sont constants et positifs. Maximiser la puissance équivaut donc à maximiser $f$. Pour dériver, la forme développée de la Q27 est commode car

$$\frac{\mathrm d}{\mathrm dX}\left(\frac{X}{2X-1}\right)=-\frac{1}{(2X-1)^2}$$

À $\eta$ fixé, il vient

$$\frac{\partial f}{\partial X}=-1+\frac{\eta}{(2X-1)^2}$$

Sur le domaine moteur, cette dérivée est strictement décroissante. Elle s’annule pour $2X-1=\sqrt{\eta}$. Puisque $\eta$ est strictement compris entre 0 et 1, sa racine carrée est comprise entre $\eta$ et 1. Le maximum est donc atteint à l’intérieur du domaine, pour

$$\boxed{X_+=\frac{1+\sqrt{\eta}}{2}}$$

Les deux facteurs de $f$ prennent alors les valeurs

$$1-X_+=\frac{1-\sqrt{\eta}}{2}$$

$$1-\frac{\eta}{2X_+-1}=1-\sqrt{\eta}$$

On en déduit

$$\boxed{\mathcal P_{\max}=\frac{T_c}{4R}(1-\sqrt{\eta})^2}$$

> [!METHODE]
> Aux deux extrémités de l’intervalle moteur, la puissance s’annule pour deux raisons différentes. À la borne basse, le fluide échange de la chaleur sur deux isothermes de même température. À la borne haute, les écarts de température dans les résistances s’annulent et les transferts cessent.

### Q30

> [!INDICATION]
> Utiliser la réversibilité du fluide pour remplacer un rapport de chaleurs par un rapport de températures. Évaluer ensuite ce rapport au point trouvé à la Q29.

#### Solution

La réversibilité interne donne $Q_2/Q_1=-T_2/T_1$. En reportant le rapport des températures de la Q27 dans le rendement $1+Q_2/Q_1$, on trouve

$$\boxed{\xi(X)=1-\frac{\eta}{2X-1}}$$

Au maximum de puissance, on a $2X_+-1=\sqrt{\eta}$. En substituant dans le dénominateur, on obtient

$$\boxed{\xi(X_+)=1-\sqrt{\eta}}$$

Comme $\sqrt{\eta}>\eta$, **le rendement à puissance maximale est inférieur au rendement de Carnot** $1-\eta$.

> [!METHODE]
> À mesure que $X$ augmente vers 1, le rendement tend vers celui de Carnot et la puissance tend vers zéro. Pour voir pourquoi les deux optimisations diffèrent, observer que le rendement rapporte le travail fourni à la chaleur absorbée alors que la puissance le rapporte au temps.

### Q31

> [!INDICATION]
> Localiser les écarts de température qui persistent lorsque le fluide décrit un cycle réversible. Choisir un système dont la frontière n’est traversée par aucune chaleur.

> [!INDICATION]
> Calculer les variations d’entropie des deux thermostats. À l’optimum, la Q30 permet de remplacer l’un des transferts par l’autre.

#### Solution

**Les transferts de chaleur dans les deux résistances sont irréversibles** car ils s’effectuent sous des écarts de température finis. On englobe le fluide, les résistances et les deux thermostats dans un système qui n’échange que du travail avec l’extérieur. Sur un cycle, le fluide et les résistances retrouvent leur état initial.

Le thermostat chaud perd $Q_1$, tandis que le thermostat froid gagne $-Q_2$. Le travail ne transporte pas d’entropie. L’entropie créée est donc la somme des variations d’entropie des deux thermostats. En divisant par la durée du cycle, on a

$$\dot S=\frac{1}{2\tau}\left(-\frac{Q_1}{T_c}-\frac{Q_2}{T_f}\right)$$

Posons $u=\sqrt{\eta}$. À puissance maximale, les Q24 et Q30 donnent

$$Q_1=\frac{\tau T_c}{2R}(1-u)$$

$$Q_2=-uQ_1$$

En utilisant $T_f=u^2T_c$ et en factorisant $Q_1$ dans le bilan, on trouve

$$\dot S=\frac{Q_1}{2\tau T_c}\left(\frac1u-1\right)$$

Le remplacement de $Q_1$ et de $u$ donne finalement

$$\boxed{\dot S=\frac{(1-\sqrt{\eta})^2}{4R\sqrt{\eta}}}$$

Ce taux est positif et s’exprime en $\mathrm{W\,K^{-1}}$.

> [!METHODE]
> On peut vérifier le signe résistance par résistance. Une chaleur positive $Q$ transférée d’une face chaude à une face froide crée l’entropie $Q(1/T_{\text{froide}}-1/T_{\text{chaude}})$, positive dès que l’écart est non nul.

### Q32

> [!INDICATION]
> Revenir au sens physique des sources de la Q23 et comparer les deux valeurs en kelvins avant d’attribuer les indices.

> [!INDICATION]
> Repérer sur quelle aire et sur quelle durée le flux solaire fourni a déjà été moyenné. Quel rendement s’applique dans le régime demandé ?

#### Solution

Le paragraphe d’application inverse les indices des thermostats. Conformément à la Q23, **le sol est la source chaude** à $T_c=290\ \mathrm K$ et le sommet de la troposphère la source froide à $T_f=220\ \mathrm K$.

Le flux $I$ est déjà moyenné sur le temps et sur toute la surface terrestre. La puissance reçue est donc $4\pi R_\oplus^2 I$, où $R_\oplus$ est le rayon terrestre. Le rendement de la Q30 donne alors la puissance mécanique des vents

$$\mathcal P_{\mathrm{vents}}=4\pi R_\oplus^2 I\left(1-\sqrt{\frac{T_f}{T_c}}\right)$$

Pour éviter la soustraction de deux nombres proches, on multiplie le numérateur et le dénominateur par la quantité conjuguée. Le rendement devient

$$1-\sqrt{\frac{T_f}{T_c}}=\frac{T_c-T_f}{T_c\left(1+\sqrt{T_f/T_c}\right)}$$

La racine est proche de $0{,}87$ car $0{,}87^2$ est voisin de $22/29$. Avec $R_\oplus=6{,}4\times10^6\ \mathrm m$ et $I=220\ \mathrm{W\,m^{-2}}$, on trouve à un chiffre significatif

$$\boxed{\mathcal P_{\mathrm{vents}}\simeq 1\times10^{16}\ \mathrm W}$$

> [!PIEGE]
> Le flux solaire est déjà une puissance moyenne par unité de surface. C’est $Q_1/(2\tau)$ qui correspond à la puissance reçue sur la sphère entière. La diviser encore par deux ou prendre l’aire d’un disque conduirait à sous-estimer l’apport.

### Q33

> [!INDICATION]
> En moyenne sur un temps long, que devient l’énergie cinétique si le régime est stationnaire ? Écrire la masse de la couche d’air avant toute substitution numérique.

#### Solution

La troposphère est une couche mince de masse $\mathcal M\simeq4\pi R_\oplus^2h\rho$. En régime statistiquement stationnaire, la dissipation compense la puissance mécanique injectée. La loi de dissipation donne alors

$$0{,}05\,\frac{\mathcal M U^3}{h}\simeq\mathcal P_{\mathrm{vents}}$$

Après substitution de l’expression littérale de la Q32, l’aire terrestre et l’épaisseur se simplifient. Il reste

$$U\simeq\left[\frac{I}{0{,}05\,\rho}\left(1-\sqrt{\frac{T_f}{T_c}}\right)\right]^{1/3}$$

$$\boxed{U\simeq 8\ \mathrm{m\,s^{-1}}}$$

On peut contrôler le calcul de tête en comparant la quantité sous la racine cubique à $8^3$ et $9^3$. En unités SI, elle se trouve entre ces deux cubes et plus près du premier.

C’est l’ordre de grandeur d’un vent modéré. Le modèle fournit une vitesse caractéristique globale et laisse de côté les écarts entre régions et altitudes.

## 3 — Nucléation et formation des nuages

L’air peut contenir davantage de vapeur que ne le prévoit l’équilibre avec une surface plane. On cherche ce qui empêche alors l’apparition immédiate de liquide, puis on modifie la géométrie du germe.

**Rappel de cours.** Pour un système fermé à température et pression imposées, en l’absence de travail autre que celui des forces de pression, l’enthalpie libre décroît lors d’une évolution spontanée. Un minimum local résiste aux petites perturbations. Un maximum sépare deux sens possibles d’évolution. Ici $R$ désigne à nouveau la constante des gaz parfaits.

### Q34

> [!INDICATION]
> Revenir à la condition de coexistence de la Q18. Identifier la pression à employer pour l’eau dans le mélange gazeux.

#### Solution

Un transfert infinitésimal d’eau entre les phases doit laisser le potentiel thermodynamique stationnaire à l’équilibre. Dans le mélange gazeux, c’est la pression partielle de l’eau qui intervient dans son potentiel chimique.

À la pression de vapeur saturante, l’eau liquide et sa vapeur sont en équilibre pour une interface plane. La condition de la Q18 devient pour les potentiels chimiques de l’eau

$$\boxed{\mu_l(T)=\mu_v\bigl(T,P_{\mathrm{sat}}(T)\bigr)}$$

### Q35

> [!INDICATION]
> Reprendre la différentielle de l’enthalpie libre de la Q17 en laissant maintenant varier les quantités de matière de chaque phase.

> [!INDICATION]
> Distinguer ce qui est conservé lors de la condensation et ce qui varie. Ajouter la contribution due au changement d’aire.

#### Solution

Avant prise en compte de l’interface, la différentielle générale déduite de (6) est

$$\mathrm dG_{\text{volume}}=-S\,\mathrm dT+V\,\mathrm dP+\mu_a\,\mathrm dn_a+\mu_l\,\mathrm dn_l+\mu_v\,\mathrm dn_v$$

La température, la pression et la quantité d’air sont constantes. Les trois premiers termes s’annulent. En ajoutant la variation du terme de surface à $\sigma$ constant, on trouve

$$\mathrm dG=\mu_l\,\mathrm dn_l+\mu_v\,\mathrm dn_v+\sigma\,\mathrm dA$$

La conservation de l’eau impose $\mathrm dn_v=-\mathrm dn_l$, donc

$$\boxed{\mathrm dG=(\mu_l-\mu_v)\,\mathrm dn_l+\sigma\,\mathrm dA}$$

> [!METHODE]
> Le potentiel chimique de la vapeur peut varier si le gaz s’appauvrit en eau. La formule différentielle du sujet tient déjà compte de la composition. On n’a pas à ajouter de termes en $\mathrm d\mu_i$ au bilan.

### Q36

> [!INDICATION]
> Écrire la quantité de matière de la goutte à partir de son volume. Exprimer ensuite les deux différentielles qui figurent dans la Q35 au moyen de la variation du rayon.

#### Solution

On note $M_e=M_{\mathrm{H_2O}}$ la masse molaire de l’eau. La sphère a pour aire $A=4\pi r^2$ et contient $n_l=4\pi\rho_0r^3/(3M_e)$ moles. Lorsque le rayon augmente de $\mathrm dr$, la mince couche ajoutée a un volume $4\pi r^2\,\mathrm dr$ au premier ordre. On en déduit

$$\mathrm dn_l=\frac{4\pi\rho_0r^2}{M_e}\,\mathrm dr$$

$$\mathrm dA=8\pi r\,\mathrm dr$$

En reportant ces expressions dans le bilan de la Q35, on obtient

$$\boxed{\mathrm dG=4\pi r\left[2\sigma+\frac{\rho_0r}{M_e}(\mu_l-\mu_v)\right]\mathrm dr}$$

> [!METHODE]
> Le produit d’une quantité de matière par un potentiel chimique est une énergie. Le produit de $\sigma$ par une aire a la même dimension, puisque $\mathrm{kg\,s^{-2}}$ est équivalent à $\mathrm{J\,m^{-2}}$.

### Q37

> [!INDICATION]
> Prendre le gaz sans goutte comme référence. Intégrer en gardant les potentiels chimiques constants, comme l’indique la question.

> [!INDICATION]
> Comparer les puissances du rayon aux petites et aux grandes tailles. Pour préciser le dessin, utiliser le signe de la dérivée déjà calculée.

#### Solution

Posons $a=\rho_0(\mu_v-\mu_l)/M_e$. Dans le système fermé, on peut tenir les potentiels chimiques pour fixes tant que le germe prélève une part négligeable de la vapeur disponible.

En additionnant le coût de création de l’interface et la contribution du volume de liquide formé, on trouve

$$G(r)-G(0)=\int_0^r(8\pi\sigma x-4\pi ax^2)\,\mathrm dx$$

La primitive donne

$$\boxed{G(r)-G(0)=4\pi\sigma r^2-\frac{4\pi}{3}ar^3}$$

Les deux courbes partent de l’origine pour $G-G(0)$, avec une tangente horizontale et une courbure positive. Le signe de $G'(r)=4\pi r(2\sigma-ar)$ fixe leur allure.

- Si $\mu_l>\mu_v$, la courbe est **strictement croissante et convexe**. Elle tend vers $+\infty$.
- Si $\mu_l<\mu_v$, la courbe **monte jusqu’au maximum** en $2\sigma/a$, puis redescend. Elle recoupe l’axe en $3\sigma/a$ et tend vers $-\infty$ à potentiels fixés.

```text
      μl > μv                          μl < μv
 G − G(0)                        G − G(0)
    ↑               ╱               ↑          maximum
    │              ╱                │         ╭──●──╮
    │             ╱                 │       ╭─╯  ⋮  ╰╮
    │           ╱                   │     ╭─╯    ⋮   ╰╮
    │        ╭─╯                    │   ╭─╯      ⋮    ╲
    │  ╭─────╯                      │ ╭─╯        ⋮     ╲
    O━━╯──────────────→ r           O━╯──────────┴──────╲──→ r
                                               2σ/a      ╲
                                                          ╲
```

### Q38

> [!INDICATION]
> Sur chaque branche du tracé, déterminer quelle variation du rayon diminue l’enthalpie libre. Repérer la position où ce sens change.

> [!INDICATION]
> Pour calculer la barrière, évaluer la différence d’enthalpie libre entre le sommet et la situation initiale. Simplifier le terme cubique à l’aide de la condition de stationnarité.

#### Solution

À température et pression imposées, la goutte évolue de façon à diminuer $G$. Dans le modèle à potentiels fixés de la Q37, pour $\mu_l>\mu_v$, **toute goutte s’évapore**. Il en va de même à égalité des potentiels, à cause du coût de surface.

Pour $\mu_l<\mu_v$, le coefficient $a$ est positif. À rayon non nul, le signe de $G'(r)$ est celui de $2\sigma-ar$. La dérivée s’annule donc à un rayon positif

$$\boxed{r_c=\frac{2\sigma M_e}{\rho_0(\mu_v-\mu_l)}}$$

**Une goutte de rayon inférieur à $r_c$ s’évapore. Une goutte de rayon supérieur croît.** Le maximum en $r_c$ correspond à un équilibre instable.

Pour former une goutte à partir du seul gaz, il faut franchir la barrière $E_a=G(r_c)-G(0)$. Au sommet, la relation $ar_c=2\sigma$ donne pour la valeur absolue du terme volumique

$$\frac{4\pi}{3}ar_c^3=\frac{8\pi}{3}\sigma r_c^2$$

En retranchant cette quantité de l’énergie de surface, on trouve

$$E_a=\frac{4\pi}{3}\sigma r_c^2$$

$$\boxed{E_a=\frac{16\pi\sigma^3 M_e^2}{3\rho_0^2(\mu_v-\mu_l)^2}}$$

> [!PIEGE]
> Le rayon où la courbe recoupe le niveau de départ est supérieur à celui du maximum. Entre ces deux rayons, une goutte déjà présente peut grossir spontanément, car c’est la pente locale du potentiel qui décide du sens d’évolution.

### Q39

> [!INDICATION]
> Utiliser l’état saturé comme référence pour comparer les deux potentiels chimiques. Que devient le terme standard de la relation (7) quand on soustrait deux valeurs à la même température ?

#### Solution

On soustrait les expressions (7) du potentiel chimique de la vapeur à $P_v$ et à $P_{\mathrm{sat}}(T)$. La fonction $\mu_v^{(0)}(T)$ s’élimine et la différence de logarithmes fait disparaître la pression de référence. Il reste

$$\mu_v(T,P_v)-\mu_v(T,P_{\mathrm{sat}})=RT\ln\frac{P_v}{P_{\mathrm{sat}}}$$

La Q34 donne alors

$$\mu_v(T,P_v)-\mu_l(T)=RT\ln\frac{P_v}{P_{\mathrm{sat}}(T)}$$

Avec $\chi=P_v/P_{\mathrm{sat}}(T)$, cette différence vaut $RT\ln\chi$. Elle est positive pour $\chi>1$. Le rayon critique vaut donc

$$\boxed{r_c=\frac{2\sigma M_{\mathrm{H_2O}}}{\rho_0RT\ln\chi}}$$

### Q40

> [!INDICATION]
> Identifier la grandeur énergétique qui freine l’apparition d’un germe. Vérifier si elle se rapporte à un germe ou à une mole de germes.

> [!INDICATION]
> Reporter la différence de potentiels de la Q39 dans la barrière de la Q38. Examiner l’exposant lorsque la vapeur s’approche de la saturation.

#### Solution

La barrière $E_a$ est une énergie par germe. Le facteur de Boltzmann associé est $\exp[-E_a/(k_{\mathrm B}T)]$, où $k_{\mathrm B}$ désigne la constante de Boltzmann. En remplaçant la différence de potentiels dans la Q38, on trouve

$$E_a=\frac{16\pi\sigma^3M_e^2}{3\rho_0^2(RT)^2(\ln\chi)^2}$$

À température fixée, avec un préfacteur $J_0$ supposé constant, le taux d’apparition des gouttes s’écrit

$$\boxed{J(\chi)=J_0\exp\left[-\frac{16\pi\sigma^3M_e^2}{3k_{\mathrm B}T\,\rho_0^2(RT)^2(\ln\chi)^2}\right]}$$

Quand $\chi$ tend vers 1 par valeurs supérieures, $\ln\chi\sim\chi-1$. Le taux tend alors vers zéro plus vite que toute puissance de $\chi-1$. **Une augmentation de la sursaturation peut accélérer très fortement la nucléation** en abaissant la barrière.

> [!PIEGE]
> Dans la loi du gaz parfait, $RT$ est une énergie molaire. Dans le facteur exponentiel, l’énergie de la goutte entière est en joules. Le dénominateur adapté à cette énergie est $k_{\mathrm B}T$. Confondre ces deux échelles modifierait considérablement le taux calculé.

### Q41

> [!INDICATION]
> Couper le cône par un plan contenant son axe. Identifier les côtés opposé et adjacent au demi-angle d’ouverture.

> [!INDICATION]
> Distinguer la portion d’interface en contact avec le gaz de celle en contact avec la paroi. Reprendre ensuite la Q35.

#### Solution

Le demi-angle $\theta$ est mesuré par rapport à l’axe. La hauteur du domaine liquide est $\ell=r/\tan\theta$. Son volume et la seule aire d’interface retenue sont

$$V_l=\frac{\pi r^3}{3\tan\theta}$$

$$A=\pi r^2$$

L’aire latérale mouillée n’entre pas dans le modèle de la question. La hauteur change avec le rayon quand le cône se remplit. À angle fixé, la différentiation donne

$$\mathrm dV_l=\frac{\pi r^2}{\tan\theta}\,\mathrm dr$$

$$\mathrm dA=2\pi r\,\mathrm dr$$

En substituant $\mathrm dn_l=(\rho_0/M_e)\,\mathrm dV_l$ dans la Q35, on obtient

$$\boxed{\mathrm dG=\pi r\left[2\sigma+\frac{\rho_0r}{M_e\tan\theta}(\mu_l-\mu_v)\right]\mathrm dr}$$

### Q42

> [!INDICATION]
> Chercher un extremum à rayon strictement positif. Réutiliser la simplification de la Q38 en tenant compte du nouveau coefficient de surface.

#### Solution

Avec la notation $a$ de la Q37, la dérivée a le signe de $2\sigma-ar/\tan\theta$ pour tout rayon strictement positif. Lorsque $\mu_v>\mu_l$, ce facteur s’annule et change de signe du positif au négatif au rayon

$$\boxed{r_{c,\text{cône}}=\frac{2\sigma M_e\tan\theta}{\rho_0(\mu_v-\mu_l)}}$$

Le domaine liquide régresse en dessous de ce seuil et croît au-dessus, tant que la géométrie conique reste valable. À potentiels fixés, l’intégration donne

$$G(r)-G(0)=\pi\sigma r^2-\frac{\pi ar^3}{3\tan\theta}$$

Au sommet, la condition de stationnarité est $ar_{c,\text{cône}}=2\sigma\tan\theta$. Le terme cubique compense donc les deux tiers du terme de surface. L’énergie d’activation vaut $\pi\sigma r_{c,\text{cône}}^2/3$, soit

$$\boxed{E_{a,\text{cône}}=\frac{4\pi\sigma^3M_e^2\tan^2\theta}{3\rho_0^2(\mu_v-\mu_l)^2}}$$

Si $\mu_v\leq\mu_l$, la fonction est croissante et aucun rayon critique positif n’existe.

> [!METHODE]
> Le rayon critique conique s’obtient en multipliant celui de la sphère par $\tan\theta$. Il faut aussi tenir compte de l’aire exposée lorsque l’on compare les énergies. À rayon donné, le disque offre le quart de la surface d’une sphère.

### Q43

> [!INDICATION]
> Comparer les deux énergies d’activation à composition et température identiques. Quel paramètre géométrique subsiste dans leur quotient ?

> [!INDICATION]
> Relier la variation de la barrière à celle du facteur de Boltzmann. Préciser la portée de la conclusion pour une cavité réelle.

#### Solution

À sursaturation et température identiques, le rapport des barrières des Q42 et Q38 vaut

$$\boxed{\frac{E_{a,\text{cône}}}{E_{a,\text{sphère}}}=\frac{\tan^2\theta}{4}}$$

À préfacteurs supposés égaux, la Q40 donne pour les deux taux

$$\frac{J_{\text{cône}}}{J_{\text{sphère}}}=\exp\left[\frac{E_{a,\text{sphère}}-E_{a,\text{cône}}}{k_{\mathrm B}T}\right]$$

Les cavités telles que $\tan\theta<2$ abaissent la barrière si elles sont assez grandes pour accueillir le germe critique. Dans une cavité étroite, un petit disque d’interface suffit pour un volume liquide important. Le taux de formation des germes augmente alors. L’effet peut être important du fait de la dépendance exponentielle à la barrière. **Les particules offrant de tels sites favorisent la formation des nuages par nucléation hétérogène.**

> [!METHODE]
> Une cavité de demi-angle $45^\circ$ divise la barrière par quatre dans ce modèle. Même si le rayon critique est alors le même que pour une goutte sphérique, le taux de nucléation augmente. Le modèle néglige toute variation d’énergie liée au mouillage de la paroi.

## Bilan

**Trois raisonnements à savoir refaire.**

- **Déplacer une parcelle.** Écrire séparément les variations de température de la parcelle et du milieu. À pression finale commune, le signe de leur différence donne le sens de la force. Les Q6 à Q9 se transposent à toute étude de convection dans un fluide stratifié.
- **Choisir la frontière d’une machine.** Entourer d’abord le fluide pour optimiser le cycle, puis inclure les résistances et les thermostats pour localiser l’entropie créée. Aux Q26 et Q31, changer de système change les termes du bilan. Le rendement maximal et la puissance maximale correspondent à des régimes différents.
- **Lire un potentiel.** Partir de la conservation de la matière, puis exprimer l’aire et le volume dans la même variable. La dérivée fixe le sens d’évolution, la hauteur de la barrière fixe le facteur de Boltzmann. Cette distinction relie les Q37 à Q43.

Pour réviser, reprendre la relation de Mayer, les deux principes sur un cycle et la différentielle de l’enthalpie libre. Trois vérifications rapides permettent de tester les calculs. En supprimant la vapeur initiale, on doit retrouver le gradient sec. En égalisant les températures des sources, on doit annuler la puissance motrice. En ramenant la vapeur à saturation, on doit rendre impossible la croissance spontanée d’une goutte sphérique de rayon fini.
