# X MP — Composition de physique 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures, sans calculatrice. Elle demande des applications numériques à un chiffre significatif. Trois parties indépendantes étudient comment des mesures à l’échelle macroscopique renseignent sur les dimensions et les surfaces à l’échelle nanométrique.

- **Partie I, Q1 à Q17.** Le rayonnement dipolaire d’un électron fournit une amplitude élémentaire. Les déphasages entre électrons révèlent ensuite la taille des objets diffusants. Le calcul pour une sphère conduit aux régimes de Guinier et de Porod, interprétés sur un exemple de particules de silice.
- **Partie II, Q18 à Q25.** La loi d’action de masse s’applique d’abord à une couche adsorbée, puis à des empilements de molécules. La linéarisation BET permet de remonter à la surface spécifique du solide.
- **Partie III, Q26 à Q33.** L’équilibre des potentiels chimiques et le saut de pression à un ménisque donnent accès à un rayon de courbure. L’épaisseur de la couche déjà adsorbée permet de convertir ce rayon en diamètre de pore.

Les Q1 à Q5 mettent en place les ordres de grandeur électromagnétiques. Les Q18 à Q23 et les Q26 à Q30 peuvent être traitées directement à partir des équilibres. Réserver du temps au calcul du facteur de forme sphérique et aux lectures graphiques. Pour les estimations à la main, garder les chiffres intermédiaires jusqu’au dernier calcul, surtout lorsqu’il faut soustraire des valeurs proches.

## Partie I — Diffusion des rayons X aux petits angles

On suit l’onde incidente jusqu’au détecteur. La charge fournit le champ rayonné, la géométrie fixe sa phase, puis les interférences convertissent les différences de phase en variations d’intensité. Après le modèle discret, une intégrale sur la sphère donne l’amplitude diffusée par un objet étendu.

**I.1 — Interaction d’une onde électromagnétique avec un électron libre**

**Rappel de cours.** En régime sinusoïdal, dériver deux fois une grandeur complexe multiplie son amplitude par $-\omega^2$. Une charge déplacée de $\vec\delta$ a un moment dipolaire $Q\vec\delta$ par rapport à sa position moyenne. Le champ dipolaire lointain est proportionnel à la dérivée seconde de ce moment, évaluée au temps retardé.

### Q1

> [!INDICATION]
> Écrire la force électrique à l’origine en tenant compte du signe de la charge.

> [!INDICATION]
> Chercher la réponse forcée de même pulsation que le champ et dériver deux fois le déplacement proposé.

#### Solution

*I.1.1.* À l’ordre retenu, le champ électrique est évalué en $O$. Le principe fondamental de la dynamique donne

$$m_e\ddot{\vec\delta}=-eE_0e^{i\omega t}\vec e_z$$

Avec $\vec\delta=\delta_0e^{i\omega t}\vec e_z$, la dérivée seconde vaut $-\omega^2\vec\delta$. On obtient la solution harmonique demandée avec

$$\boxed{\delta_0=\frac{eE_0}{m_e\omega^2}}$$

En notation complexe, il suffit de résoudre l’équation linéaire sur le champ complexe puis de prendre la partie réelle. La solution homogène décrit un déplacement uniforme éventuel. La solution particulière recherchée oscille autour de l’origine avec le même $\omega$ que l’onde.

> [!PIEGE]
> La charge de l’électron est négative. Le signe de son déplacement forcé combine ce signe avec celui de la dérivée seconde en régime harmonique.

### Q2

> [!INDICATION]
> Obtenir l’amplitude du champ à partir de son intensité et la pulsation à partir de la longueur d’onde.

> [!INDICATION]
> Comparer à l’unité la variation de phase de l’onde sur l’excursion maximale de l’électron.

#### Solution

*I.1.2.* On utilise $I_0=2\times10^8\ \mathrm{W\,m^{-2}}$ et $\omega=2\pi c/\lambda$.

$$\delta_0=\frac{e\lambda^2}{4\pi^2m_ec^2}\sqrt{\frac{2I_0}{\varepsilon_0c}}$$

$$\boxed{\delta_0\simeq2\times10^{-22}\ \mathrm m}$$

$$\boxed{\frac{\delta_0}{\lambda}\simeq2\times10^{-12}}$$

Le déphasage sur le déplacement est borné par $2\pi\delta_0/\lambda\ll1$. De plus, cette solution est polarisée selon $\vec e_z$, perpendiculairement à $\vec k$.

Le champ s’obtient d’abord en isolant $E_0$ dans l’expression de l’intensité.

$$E_0=\sqrt{\frac{2I_0}{\varepsilon_0c}}$$

$$E_0\simeq4\times10^5\ \mathrm{V\,m^{-1}}$$

> [!PIEGE]
> Un millimètre carré représente $10^{-6}\ \mathrm{m^2}$. La conversion de l’intensité vers les unités SI multiplie donc sa valeur numérique par $10^6$. La petitesse de l’excursion s’explique par le facteur $1/\omega^2$ dans la réponse.

### Q3

> [!INDICATION]
> Calculer la pulsation de l’onde et celle associée à la constante de Rydberg.

> [!INDICATION]
> Pour un modèle harmonique de liaison, comparer le rappel et l’inertie sur la réponse à la fréquence du forçage.

#### Solution

*I.1.3.* On compare les deux pulsations.

$$\omega=\frac{2\pi c}{\lambda}$$

$$\omega\simeq2\times10^{19}\ \mathrm{rad\,s^{-1}}$$

$$\omega_0=2\pi cR_\infty$$

$$\omega_0\simeq2\times10^{16}\ \mathrm{rad\,s^{-1}}$$

Ainsi $\omega/\omega_0=1/(\lambda R_\infty)$ est de l’ordre de $10^3$. Le rapport du terme de rappel atomique au terme inertiel est d’ordre $(\omega_0/\omega)^2$, soit $10^{-6}$. **L’approximation de l’électron libre est justifiée dans ce modèle.**

Dans une modélisation par force de rappel linéaire, les modules du rappel et de l’inertie valent respectivement $m_e\omega_0^2|\delta_0|$ et $m_e\omega^2|\delta_0|$. La comparaison est donc indépendante de l’amplitude du déplacement.

$$\frac{\omega}{\omega_0}\simeq9\times10^2$$

> [!METHODE]
> À fréquence de forçage très supérieure à la fréquence propre, commencer par équilibrer la force imposée avec l’inertie. L’évaluation du terme de rappel sur cette réponse contrôle l’approximation.

### Q4

> [!INDICATION]
> Identifier la puissance de $r$ dans les expressions des champs et le régime de distance associé.

> [!INDICATION]
> Relier le retard au trajet entre le dipôle et le point d’observation.

#### Solution

*I.1.4.* Ces expressions décrivent le **champ de rayonnement en zone lointaine**. L’extension de la source dipolaire est petite devant la longueur d’onde et le point $M$ est à une distance grande devant la longueur d’onde et la taille de la source. Les termes conservés décroissent en $1/r$.

Le champ mesuré à l’instant $t$ provient du dipôle à l’instant $t-r/c$, car la propagation entre $O$ et $M$ dure $r/c$.

Dans l’expression complète du champ d’un dipôle, les contributions d’induction et de proche voisinage décroissent plus rapidement. Pour une excitation sinusoïdale, leurs importances relatives par rapport au terme radiatif sont de l’ordre de $1/(kr)$ et de $1/(kr)^2$. La condition radiative s’écrit donc $kr\gg1$.

### Q5

> [!INDICATION]
> Remplacer le déplacement dans le moment dipolaire et dériver deux fois.

> [!INDICATION]
> Comparer les préfacteurs des deux expressions du champ.

#### Solution

*I.1.5.* Puisque $p=-e\delta$, la dérivée seconde du moment scalaire est

$$\ddot p(t)=\frac{e^2E_0}{m_e}e^{i\omega t}$$

En l’introduisant dans le champ rayonné, on trouve

$$\boxed{\vec E_1(M)=\frac{b}{r}E_0e^{i\omega(t-r/c)}\sin\theta\,\vec e_\theta}$$

$$b=\frac{e^2}{4\pi\varepsilon_0m_ec^2}$$

$$\boxed{b\simeq3\times10^{-15}\ \mathrm m}$$

Le dipôle $p=-e\delta$ et la dérivée seconde donnent chacun un signe négatif. La composition des deux rend le coefficient $b$ positif avec la convention du sujet. L’amplitude du mouvement forcé porte un facteur $\omega^{-2}$, qui se simplifie avec le facteur $\omega^2$ issu du rayonnement. C’est l’origine de l’absence de $\omega$ dans $b$.

### Q6

> [!INDICATION]
> Reprendre le raisonnement avec une charge et une masse quelconques. La charge intervient dans le mouvement, puis dans le calcul du moment dipolaire.

> [!INDICATION]
> Comparer la masse du noyau à celle de ses nucléons, puis à celle de l’électron.

#### Solution

*I.1.6.* Une charge $Q$ a une accélération forcée proportionnelle à $Q/m$, où $m$ est sa masse. La dérivée seconde de son moment dipolaire est alors proportionnelle à $Q^2/m$.

Pour un noyau de charge $Ze$ et de masse $m_N\simeq A m_p$, le rapport des amplitudes, dans une direction de rayonnement non nulle, vaut donc

$$\frac{E_{\mathrm{noyau}}}{E_{\text{électron}}}=\frac{Z^2m_e}{m_N}$$

Comme $A\ge Z$, ce rapport est majoré par $Zm_e/m_p$ et $m_p/m_e$ est de l’ordre de $2\times10^3$. Même pour $Z$ de l’ordre de $10^2$, cette borne est de quelques pour cent. **Le champ rayonné directement par le noyau est négligeable devant celui d’un électron.**

> [!METHODE]
> Pour comparer les rayonnements de deux charges dans la même onde, garder le produit « charge fois accélération ». Le noyau porte $Z$ charges élémentaires, mais sa grande masse limite son accélération. Le facteur de comparaison porte sur les champs. Pour comparer leurs intensités prises séparément, il faudrait élever ce rapport au carré.

**I.2 — Diffusion par un ensemble d’électrons**

**Rappel de cours.** Pour des ondes cohérentes et de même polarisation, on additionne d’abord les amplitudes complexes. L’intensité est proportionnelle au module carré de la somme et contient des termes d’interférence. Si la phase relative varie de façon aléatoire, ces termes peuvent disparaître après la moyenne.

### Q7

> [!INDICATION]
> Dessiner $O$, $M$ et la position moyenne $P_j$ d’un électron. Projeter $\overrightarrow{OP_j}$ sur la direction de visée.

> [!INDICATION]
> Distinguer la phase de l’onde incidente en $P_j$ de celle acquise entre $P_j$ et $M$. Comparer à l’électron placé à l’origine.

#### Solution

*I.2.1.* Soit $P_j$ la position moyenne de l’électron $j$. Le schéma représente les trajets vers le détecteur et le projeté orthogonal $H_j$ de $P_j$ sur $OM$.

```text
             Pj ●
                │ ╲
                │    ╲
                │       ╲
                │          ╲
            O ●─●─────────────● M
                Hj
```

Au premier ordre, la distance $P_jM$ est $OM$ diminuée de la projection algébrique $OH_j$.

$$P_jM=r-\vec e_r\cdot\vec r_j+O(\lVert\vec r_j\rVert^2/r)$$

On évalue les amplitudes et les facteurs angulaires au même point lointain. Dans la phase, on conserve la correction linéaire de distance. Si $D$ mesure la taille de l’ensemble, la correction de phase du second ordre est négligeable en champ lointain lorsque $kD^2/r\ll1$. La phase incidente apporte le facteur $e^{-i\vec k\cdot\vec r_j}$ et la propagation ajoute le facteur $e^{ik\vec e_r\cdot\vec r_j}$ par rapport au rayonnement depuis $O$. En sommant les champs,

$$\boxed{\vec E(M)=\vec E_1(M)\sum_{j=1}^N e^{i\vec q\cdot\vec r_j}}$$

$$\vec q=k\vec e_r-\vec k$$

Le coût en phase d’un trajet de longueur $\ell$ est $-k\ell$ avec la convention temporelle $e^{i\omega t}$. Un électron vers lequel la projection sur $\vec e_r$ est positive a un trajet vers $M$ plus court que celui depuis $O$.

Sa phase au détecteur est donc augmentée de $k\vec e_r\cdot\vec r_j$. En revanche, sa phase d’excitation est celle de l’onde incidente prise en $P_j$.

> [!PIEGE]
> La condition de distance qui autorise le remplacement de $1/P_jM$ par $1/r$ est moins forte que celle qui autorise le développement de la phase au premier ordre. Le facteur $k$ multiplie une erreur de trajet avant son entrée dans l’exponentielle.

### Q8

> [!INDICATION]
> Former le triangle des vecteurs d’onde incident et diffusé. Exploiter l’égalité de leurs normes.

#### Solution

*I.2.2.* Les deux vecteurs dont on prend la différence ont la même norme $k$. La loi des cosinus donne $q^2=2k^2(1-\cos\beta)$, d’où

$$\boxed{q=\frac{4\pi}{\lambda}\sin\frac{\beta}{2}}$$

> [!METHODE]
> Avec des vecteurs incident et diffusé de même norme, le transfert se lit comme une corde d’un cercle de rayon $k$. Pour $\beta\ll1$ exprimé en radians, cette corde a pour longueur approchée $k\beta$. La norme du transfert s’annule dans la direction incidente.

### Q9

> [!INDICATION]
> Passer du champ complexe rayonné au flux énergétique moyen et tenir compte de l’orientation du détecteur.

> [!INDICATION]
> Remplacer l’aire du détecteur par l’angle solide dans la définition de la section efficace.

#### Solution

*I.2.3.* En zone de rayonnement, le flux moyen d’énergie est radial et sa norme vaut $\varepsilon_0c\lVert\vec E(M)\rVert^2/2$. La puissance recueillie est obtenue en multipliant cette intensité par $r^2\delta\Omega$. En divisant par $I_0\delta\Omega$, on obtient

$$\boxed{\sigma(\vec q)=b^2\sin^2\theta\left|\sum_{j=1}^N e^{i\vec q\cdot\vec r_j}\right|^2}$$

La section efficace différentielle rapporte la puissance collectée à la puissance incidente par unité de surface et à l’angle solide. Le facteur $r^2$ du détecteur compense exactement le carré du facteur $1/r$ dans le champ. La section efficace s’exprime donc comme une aire par unité d’angle solide, usuellement en $\mathrm{m^2\,sr^{-1}}$.

### Q10

> [!INDICATION]
> Développer le module carré et isoler les couples d’indices égaux.

> [!INDICATION]
> Étudier les termes croisés lorsque les déphasages entre électrons sont négligeables ou fluctuent fortement.

#### Solution

*I.2.4.* Le produit par la somme conjuguée fait apparaître les différences $\vec r_{jk}=\vec r_j-\vec r_k$. Les termes $j,k$ et $k,j$ se regroupent.

$$\sigma(\vec q)=(b\sin\theta)^2\left[N+2\sum_{j<k}\cos(\vec q\cdot\vec r_{jk})\right]$$

Pour des distances toutes grandes devant $q^{-1}$ et une répartition aléatoire, les phases relatives se compensent en moyenne. Le terme diagonal subsiste et les intensités s’additionnent.

$$\boxed{\langle\sigma(\vec q)\rangle\simeq N(b\sin\theta)^2}$$

Quand toutes les distances sont petites devant $q^{-1}$, les contributions sont en phase. Les amplitudes s’additionnent et l’intensité est proportionnelle à leur carré.

$$\boxed{\sigma(\vec q)\simeq N^2(b\sin\theta)^2}$$

Pour illustrer la moyenne, si les orientations d’une paire de distance $d$ sont isotropes, la projection de son vecteur séparation s’écrit $du$, avec $u$ uniforme sur $[-1,1]$. Le facteur de phase moyen vaut

$$\left\langle e^{i\vec q\cdot\vec r_{jk}}\right\rangle_{\mathrm{orientations}}=\frac{\sin(qd)}{qd}$$

Il tend vers zéro quand $qd$ est grand, et vers l’unité quand $qd$ est petit.

> [!PIEGE]
> La loi en $N$ concerne le signal moyenné. Une configuration figée et une direction unique peuvent donner des interférences résiduelles.

### Q11

> [!INDICATION]
> Repérer, d’après la question précédente, quand des points séparés par la taille de la particule cessent de diffuser en phase.

> [!INDICATION]
> Développer la relation entre $q$ et $\beta$ à petit angle, puis convertir en degrés.

#### Solution

*I.2.5.* Pour sonder une taille $D$, il faut accéder au domaine $qD\sim1$. Avec $D\sim10\ \mathrm{nm}$ et $\lambda=0{,}1\ \mathrm{nm}$, l’approximation des petits angles donne

$$\beta\sim\frac{\lambda}{2\pi D}$$

$$\boxed{\beta\sim9\times10^{-2}\,{}^\circ}$$

Il faut isoler le signal diffusé à environ un dixième de degré du faisceau direct, beaucoup plus intense. La collimation du faisceau et le masquage de son impact au détecteur limitent notamment les angles accessibles.

Le régime très cohérent apporte surtout une mesure d’amplitude globale. Pour accéder à la taille, il faut parcourir la zone où les phases changent sensiblement, ce qui explique le choix de $qD\sim1$. Une résolution angulaire nettement plus fine que l’ordre de grandeur calculé permet de distinguer les variations à proximité du faisceau direct.

**I.3 — Diffusion par une suspension diluée de nanoparticules**

**Rappel de cours.** Lorsqu’une distribution continue est translatée, l’intégrale de son amplitude diffusée acquiert un facteur de phase. Pour une distribution sphérique, il est avantageux de choisir la direction du vecteur de diffusion comme axe des coordonnées sphériques. L’intégrale ne dépend alors que de sa norme.

### Q12

> [!INDICATION]
> Écrire la densité comme le fond uniforme de solvant plus un contraste dans les particules.

> [!INDICATION]
> Centrer l’intégrale sur une particule déplacée et examiner ce que devient son intensité. Utiliser ensuite l’hypothèse de dilution.

#### Solution

*I.3.1.* La contribution du fond uniforme de densité $\rho_1$ est négligeable aux $\vec q$ considérés, par hypothèse. Il reste l’excès de densité $\Delta\rho$ à l’intérieur de chaque particule.

Dans l’intégrale d’amplitude, une sphère centrée en $O$ contribue pour $\Delta\rho\,g(\vec q)$, tandis qu’une sphère centrée en $\vec R$ contribue pour $\Delta\rho\,e^{i\vec q\cdot\vec R}g(\vec q)$, par translation. Le facteur de phase ne modifie pas l’intensité d’une particule. Comme les particules diffusent indépendamment, leurs intensités s’additionnent.

$$\boxed{J(\vec q)=\frac{n}{V}b^2(\Delta\rho)^2|g(\vec q)|^2}$$

Une écriture explicite du contraste utilise l’indicatrice $\mathbf{1}_{P}$ du volume de la particule.

$$\rho(\vec r)=\rho_1+\Delta\rho\,\mathbf{1}_{P}(\vec r)$$

Le terme de fond écarté par l’énoncé peut contribuer dans le faisceau direct. L’indépendance des particules concerne les termes croisés entre centres distincts, tandis que le module carré de $g$ conserve les interférences entre les différents points d’une même particule.

> [!METHODE]
> Une diffusion en contraste s’annule quand le milieu environnant et la particule ont la même densité électronique. Le signe du contraste change la phase de l’amplitude, et son carré détermine l’intensité d’une particule seule.

### Q13

> [!INDICATION]
> Mettre $\vec q$ le long de l’axe polaire pour simplifier le produit scalaire.

> [!INDICATION]
> L’intégration azimutale est immédiate. Pour l’intégrale polaire, changer de variable et conserver l’intégrale radiale pour la fin.

#### Solution

*I.3.2.* On choisit $\vec q$ comme axe polaire, $u$ comme coordonnée radiale et la variable angulaire $t=\cos\vartheta$.

$$g(\vec q)=2\pi\int_0^R u^2\,\mathrm du\int_{-1}^1 e^{iqut}\,\mathrm dt$$

$$g(\vec q)=\frac{4\pi}{q}\int_0^R u\sin(qu)\,\mathrm du$$

Avec $x=qR$, l’intégrale donnée conduit à

$$\boxed{g(\vec q)=\frac{4\pi}{q^3}\bigl(\sin x-x\cos x\bigr)}$$

L’intégration en cosinus de l’angle polaire donne la fonction sinus cardinal.

$$\int_{-1}^1 e^{iqut}\,\mathrm dt=\frac{2\sin(qu)}{qu}$$

Le facteur $u^2$ de l’élément de volume se réduit alors à $u$ sous l’intégrale radiale. Le changement de variable $v=qu$ fournit les deux puissances supplémentaires de $1/q$. La symétrie centrale impose un $g$ réel, et sa limite quand $q$ tend vers zéro est bien le volume de la sphère.

### Q14

> [!INDICATION]
> Développer le numérateur de $g$ assez loin pour connaître le terme d’ordre deux après division.

> [!INDICATION]
> Comparer le développement de l’intensité, obtenu en prenant le module carré, à celui de l’exponentielle de Guinier.

#### Solution

*I.3.3.* Le développement au voisinage de $x=qR=0$ donne

$$\sin x-x\cos x=\frac{x^3}{3}-\frac{x^5}{30}+o(x^5)$$

Comme $V_P=4\pi R^3/3$, il vient

$$\frac{g(\vec q)}{V_P}=1-\frac{x^2}{10}+o(x^2)$$

$$\frac{|g(\vec q)|^2}{V_P^2}=1-\frac{x^2}{5}+o(x^2)$$

C’est le développement au même ordre de $e^{-x^2/5}$. En reportant dans Q12, on retrouve la loi de Guinier à l’ordre $(qR)^2$.

$$\boxed{J_G(\vec q)=\frac{n}{V}b^2(\Delta\rho)^2V_P^2e^{-(qR)^2/5}}$$

L’annulation des termes linéaires du numérateur explique pourquoi il faut pousser le développement jusqu’au degré cinq pour obtenir une correction quadratique. Le coefficient d’ordre deux double quand on élève l’amplitude au carré. Au premier ordre utile du modèle de Guinier, une représentation de $\ln(J/J_*)$ en fonction de $q^2$ est affine, avec $J_*$ une intensité de référence.

> [!PIEGE]
> La loi de Guinier porte sur l’intensité. Le facteur de forme obtenu en intégrant sur la sphère est une amplitude.

### Q15

> [!INDICATION]
> Dans l’expression du facteur de forme, factoriser la plus grande puissance de $qR$ présente au numérateur.

> [!INDICATION]
> Identifier le facteur géométrique qui dépend de $R$ et le rapport qui apparaît quand toutes les sphères sont comptées.

#### Solution

*I.3.4.* Avec $S=4\pi nR^2$, on réécrit exactement Q12–Q13 sous la forme

$$J(\vec q)=\frac{4\pi b^2(\Delta\rho)^2S}{Vq^4}\left[\cos(qR)-\frac{\sin(qR)}{qR}\right]^2$$

À grand $qR$, le crochet au carré vaut $\cos^2(qR)+O(1/(qR))$.

$$\boxed{J(\vec q)=\frac{4\pi b^2(\Delta\rho)^2S}{Vq^4}\left[\cos^2(qR)+O\!\left(\frac{1}{qR}\right)\right]}$$

À facteur oscillant près, $J$ est proportionnelle à la surface totale $S$, pour $V$ fixé.

On peut lire la puissance en $q$ directement sur l’amplitude. Le terme dominant du numérateur porte un facteur $qR$ tandis que le dénominateur porte $q^3$. Le carré donne donc une enveloppe en $R^2/q^4$.

> [!PIEGE]
> Au voisinage d’un zéro du cosinus dominant, le terme en sinus peut être du même ordre que lui. L’erreur d’ordre $1/(qR)$ indiquée dans le crochet est une erreur absolue sur le facteur oscillant.

### Q16

> [!INDICATION]
> Comparer l’étalement des phases dû à la dispersion des rayons à la période de l’oscillation.

> [!INDICATION]
> Décomposer le cosinus carré en une contribution constante et une contribution sinusoïdale.

#### Solution

*I.3.5.* Une dispersion de rayons de largeur $\Delta R$ produit une dispersion des phases de l’ordre de $q\Delta R$. Si la distribution de tailles est suffisamment étalée pour couvrir plusieurs périodes et que $qR\gg1$ pour les tailles qui contribuent, la moyenne pondérée par les surfaces ramène $\cos^2(qR)$ à $1/2$. En notant $S$ la somme des surfaces de toutes les particules,

$$\boxed{J_P(\vec q)\simeq\frac{2\pi b^2(\Delta\rho)^2S}{Vq^4}}$$

Pour des rayons différents $R_j$, chaque terme d’intensité porte le poids de la surface $4\pi R_j^2$. Dans une distribution régulière, la composante $\cos(2qR_j)$ oscille alors rapidement en fonction du rayon. La moyenne s’effectue avec les mêmes poids, ce qui explique que le coefficient de Porod fasse intervenir la somme des aires.

> [!PIEGE]
> La condition $qR\gg1$ décrit le régime d’une sphère. Le lissage des oscillations demande aussi que $q\Delta R$ soit assez grand. Un ensemble parfaitement monodisperse conserve ses oscillations.

### Q17

> [!INDICATION]
> Repérer l’échelle des amas aux petits transferts et le régime d’interface par sa pente sur le tracé logarithmique.

> [!INDICATION]
> Dans le domaine intermédiaire attribué aux particules primaires, choisir les variables dans lesquelles la loi de Guinier devient affine.

#### Solution

*I.3.6.* Le texte extrait donne les axes. Le tracé de la figure 2 du PDF fourni, page 4, distingue trois domaines.

- Aux plus petits $q$, la forte décroissance traduit la diffusion à l’échelle des amas.
- L’épaulement vers $q\sim10^{-2}\ \mathrm{nm^{-1}}$ correspond au régime de Guinier des particules primaires, avec un recouvrement entre les régimes.
- Entre environ $0{,}1$ et $1\ \mathrm{nm^{-1}}$, la pente est voisine de $-4$ dans le plan doublement logarithmique, signature du régime de Porod des interfaces. La courbe s’aplatit à l’extrémité de la plage mesurée.

Dans le régime de Guinier des particules, le tracé de $\ln(J/J_*)$ en fonction de $q^2$ a une pente $m_G$, avec $J_*$ une intensité de référence. Le rayon s’en déduit par

$$R=\sqrt{-5m_G}$$

On peut estimer cette pente par $\ln(J_2/J_1)/(q_2^2-q_1^2)$. Sur l’épaulement, on lit environ $J_1=4\times10^5\ \mathrm{cm^{-1}}$ à $q_1=0{,}015\ \mathrm{nm^{-1}}$. À $q_2=0{,}030\ \mathrm{nm^{-1}}$, on lit $J_2=2\times10^5\ \mathrm{cm^{-1}}$.

La pente donne un rayon de quelques dizaines de nanomètres. Le coude vers quelques $10^{-2}\ \mathrm{nm^{-1}}$ donne le même ordre via $qR\sim1$.

Le diamètre vaut $D=2R$.

$$\boxed{D\sim10^2\ \mathrm{nm}}$$

La lecture donne un ordre de grandeur, car la pente est prise dans un domaine de raccordement où $qR$ est déjà de l’ordre de l’unité.

Avec les deux lectures, le calcul de pente s’écrit

$$m_G\simeq-\frac{\ln 2}{(0{,}030)^2-(0{,}015)^2}\ \mathrm{nm^2}$$

$$R\simeq7\times10^1\ \mathrm{nm}$$

La barre de $200\ \mathrm{nm}$ de l’encart permet un contrôle visuel de l’ordre de grandeur du diamètre. Les disques des particules primaires y mesurent approximativement la moitié de la barre.

> [!METHODE]
> La pente de Porod se lit sur $\ln J$ en fonction de $\ln q$. Pour Guinier, préparer un tracé différent, $\ln(J/J_*)$ en fonction de $q^2$. La faible courbure apparente sur des axes logarithmiques sert à repérer le domaine à examiner.

> [!PIEGE]
> Aux plus petits $q$, un rayon obtenu à partir de la pente caractériserait les amas si un régime de Guinier des amas était isolé. Le tracé fourni montre surtout leur décroissance. Pour les particules primaires, l’étroitesse de l’épaulement et le recouvrement des contributions limitent la précision de l’estimation.

## Partie II — Isotherme d’adsorption

La mesure porte sur le volume de diazote adsorbé par gramme de solide. Le modèle de Langmuir décrit l’occupation de la première couche. L’analyse BET permet de retrouver sa capacité au sein d’une adsorption multicouche.

**Rappel de cours.** Une constante d’équilibre s’écrit à partir d’activités sans dimension. Pour le gaz parfait, l’activité rapporte la pression à une référence standard. Dans un mélange condensé idéal, l’activité correspond à la fraction du constituant. Ici, les deux constituants de la couche de surface sont les sites vides et occupés.

**II.1 — Modèle de Langmuir de l’adsorption monocouche**

### Q18

> [!INDICATION]
> Écrivez le quotient de réaction en distinguant les deux types de sites de surface et la molécule présente dans le gaz.

#### Solution

*II.1.1.* Dans la couche condensée idéale, les activités des sites occupés et vides valent respectivement $\tau$ et $1-\tau$. Pour la molécule dans le gaz parfait, l’activité vaut $p/p_0$. La loi d’action de masse donne

$$\boxed{K(T)=\frac{\tau}{(1-\tau)(p/p_0)}}$$

> [!PIEGE]
> Gardez la pression de référence dans l’activité du gaz. La constante $K$ est sans dimension. Le coefficient $a=K/p_0$ a la dimension de l’inverse d’une pression.

### Q19

> [!INDICATION]
> Traduisez « exothermique » en signe de l’enthalpie standard. Utilisez la loi de Van ’t Hoff pour déterminer le sens de variation de la constante.

#### Solution

*II.1.2.* L’adsorption exothermique a une enthalpie standard $\Delta_{\mathrm r}H^0<0$. D’après la loi de Van ’t Hoff,

$$\frac{\mathrm d\ln K}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^0}{R_{\mathrm{GP}}T^2}$$

Si $\Delta_{\mathrm r}H^0$ est indépendante de $T$, l’intégration depuis une température $T_*$ donne

$$K(T)=K(T_*)\exp\!\left[-\frac{\Delta_{\mathrm r}H^0}{R_{\mathrm{GP}}}\left(\frac1T-\frac1{T_*}\right)\right]$$

**La constante d’équilibre diminue quand la température augmente.**

À pression fixée, un réchauffement réduit donc le taux d’occupation à l’équilibre. Une prévision de la vitesse d’adsorption demanderait un modèle cinétique.

### Q20

> [!INDICATION]
> Isolez le taux de couverture et étudiez la variation de sa pente. Comparez la courbure obtenue au profil de la figure 3.

#### Solution

*II.1.3.* L’équation d’équilibre s’écrit $\tau=ap(1-\tau)$. On en tire

$$\boxed{\tau(p)=\frac{ap}{1+ap}}$$

La pente est $a/(1+ap)^2$ et la dérivée seconde vaut $-2a^2/(1+ap)^3$.

La courbe part de l’origine avec une pente $a$, passe par le point de coordonnées $p=1/a$ et $\tau=1/2$, puis s’approche de l’asymptote $\tau=1$. La portion physique de l’isotherme est limitée aux pressions inférieures à $p_s$.

```text
τ
1   · · · · · · · · · · · · · ·  asymptote
│                      _______
│               ______/
│          ____/
½        ●/
│    ___/
│ __/
0/───────┴───────────────────── p
         1/a
```

La figure 3 du PDF présente une augmentation marquée de la pente vers $p/p_s\simeq0{,}8$ à $0{,}9$. **La concavité de l’isotherme de Langmuir exclut cette accélération et rend le modèle monocouche insuffisant pour décrire la courbe entière.**

L’abscisse $1/a$ fixe l’échelle de pression du remplissage. À basse pression, les sites libres sont nombreux et le taux d’adsorption augmente presque proportionnellement à la pression. Plus la première couche se remplit, plus l’occupation de nouveaux sites ralentit.

**II.2 — Théorie BET (Brunauer, Emmett et Teller) de l’adsorption multicouche**

### Q21

> [!INDICATION]
> Identifiez le support rencontré par la première molécule et par les suivantes. Pour le rapport $bp$, considérez la série des fractions de sites.

#### Solution

*II.2.1.* La première molécule se lie au solide. À partir de la deuxième, elle se lie au diazote déjà adsorbé. Le modèle suppose la même interaction dans toutes les couches supérieures, assimilées à du liquide, d’où un coefficient $b$ commun. La normalisation impose $\theta_0>0$, car une fraction vide nulle annulerait par récurrence toutes les fractions. Pour $p>0$, il faut **$bp<1$**. Au-delà de cette borne ou à la borne elle-même, les fractions $\theta_n$ sont croissantes ou constantes pour $n\geq1$, et leur somme diverge.

La récurrence décrit une distribution de hauteurs de colonnes. Deux sites voisins peuvent porter des empilements de hauteurs différentes. Dès la deuxième couche, le modèle adopte les mêmes conditions d’équilibre entre vapeur et couche adsorbée pour chaque ajout.

### Q22

> [!INDICATION]
> Écrivez les premiers termes de la récurrence et distinguez le premier facteur de ceux qui se répètent en passant d’une couche à l’autre.

#### Solution

*II.2.2.* Pour $n\geq1$, on itère la récurrence à partir de $\theta_1=ap\theta_0$.

$$\theta_n=(bp)^{n-1}ap\theta_0$$

Avec $a=Cb$, il vient

$$\boxed{\theta_n=C(bp)^n\theta_0}$$

Le facteur $C$ distingue l’effet du contact avec le solide, qui n’intervient qu’une fois par colonne occupée. La fraction des sites vides se trouve en normalisant l’ensemble des classes.

### Q23

> [!INDICATION]
> Mettez à part les sites vides, puis sommez la série des classes occupées à l’aide de sa raison.

#### Solution

*II.2.3.* Posons $x=bp$. Chaque site appartient à une unique classe de hauteur. La normalisation des fractions et la somme géométrique donnent

$$1=\theta_0\left(1+\frac{Cx}{1-x}\right)$$

$$\boxed{\theta_0=\frac{1-x}{1+(C-1)x}}$$

Lorsque $p$ tend vers zéro, la fraction vide tend vers un. À l’approche de la borne supérieure $bp=1$, elle tend vers zéro. Ces limites vérifient le sens physique de l’expression.

### Q24

> [!INDICATION]
> Comptez le nombre de molécules présentes sur un site de classe $n$. Cherchez la série adaptée dans le formulaire.

> [!INDICATION]
> Repérez la limite qui autorise une couche liquide macroscopique et reliez-la à la pression de saturation.

#### Solution

*II.2.4.* Les sites de hauteur $n$ portent $nN_S\theta_n$ molécules. Le taux de couverture, nombre moyen de molécules par site, est donc

$$\tau=\sum_{n=1}^{\infty}n\theta_n$$

En posant $x=bp$, la série du formulaire donne

$$\tau=C\theta_0\frac{x}{(1-x)^2}$$

Après substitution de $\theta_0$,

$$\boxed{\tau=\frac{Cbp}{(1-bp)[1+(C-1)bp]}}$$

Dans le modèle, les couches supérieures assimilées à du liquide peuvent s’épaissir sans borne à l’approche de la liquéfaction à $p_s$. La divergence de $\tau$ se produit pour $bp\to1^-$, d’où **$bp_s=1$**.

> [!PIEGE]
> Le taux monocouche de Langmuir est une fraction de sites occupés. Le taux BET compte les molécules de toutes les couches. Il peut dépasser un. La fraction des sites occupés vaut ici $1-\theta_0$.

### Q25

> [!INDICATION]
> Identifiez les deux coefficients de la droite BET. Cherchez une combinaison qui élimine $C$ et une autre qui élimine $v_S$.

> [!INDICATION]
> Une fois la capacité de la première couche connue, convertissez ce volume de gaz en nombre de molécules aux conditions où il est tabulé.

#### Solution

*II.2.5.* Posons $x=p/p_s$ et $Y=x/[v_A(1-x)]$. Avec $bp_s=1$ et $v_A=v_S\tau$, Q24 donne la droite BET.

$$Y=\frac{1+(C-1)x}{Cv_S}$$

L’ordonnée à l’origine $B$ vaut $1/(Cv_S)$ et la pente $A$ vaut $(C-1)/(Cv_S)$. Par conséquent,

$$C=1+\frac{A}{B}$$

$$v_S=\frac1{A+B}$$

Sur la figure 5 du PDF, on lit $Y\simeq1{,}2\times10^{-3}\,\mathrm{g\,cm^{-3}}$ pour $x\simeq0{,}05$ et $Y\simeq5{,}1\times10^{-3}\,\mathrm{g\,cm^{-3}}$ pour $x\simeq0{,}25$. La pente vaut environ $1{,}9\times10^{-2}\,\mathrm{g\,cm^{-3}}$, et l’ordonnée à l’origine, extrapolée, est de l’ordre de $2\times10^{-4}\,\mathrm{g\,cm^{-3}}$.

$$\boxed{C\sim10^2}$$

$$\boxed{v_S\simeq5\times10^1\,\mathrm{cm^3\,g^{-1}}}$$

La capacité monocouche $v_S$, exprimée en volume de gaz aux conditions standard, représente $v_SN_A/V_M$ molécules par gramme et chaque molécule occupe une aire $s_m$. Ainsi,

$$\Sigma=\frac{v_S}{V_M}N_A s_m$$

Avec $V_M=2{,}5\times10^4\,\mathrm{cm^3\,mol^{-1}}$ et $s_m=1{,}6\times10^{-19}\,\mathrm{m^2}$, on trouve

$$\boxed{\Sigma\simeq2\times10^2\,\mathrm{m^2\,g^{-1}}}$$

> [!METHODE]
> Utilisez deux points suffisamment éloignés pour obtenir la pente. L’ordonnée à l’origine est ici nettement plus petite que les valeurs mesurées. Une petite variation de cette ordonnée modifie fortement $C$ et peu $v_S$, dont le calcul dépend surtout de la pente.

> [!PIEGE]
> Les $\mathrm{cm^3}$ de l’isotherme expriment un volume équivalent de gaz aux conditions standard. Employez $V_M$ pour le convertir en quantité de matière. Le volume molaire du diazote liquide intervient dans la partie suivante.

## Partie III — Condensation capillaire

Le liquide qui tapisse le pore présente au gaz un ménisque concave. Le modèle replace localement cette interface par celle d’une bulle sphérique, avec le gaz du côté de la pression la plus élevée. Pour prévoir le remplissage, il faut combiner cet équilibre mécanique avec l’équilibre de transfert de matière.

**Rappel de cours.** Le potentiel chimique d’une phase pure est son enthalpie libre molaire. Sa variation avec la pression à température fixée a pour pente le volume molaire. L’intégration donne une dépendance logarithmique pour un gaz parfait et linéaire pour un liquide incompressible.

### Q26

> [!INDICATION]
> Isolez la tension superficielle dans le saut de pression et exprimez le pascal à l’aide du newton et du mètre.

#### Solution

*III.1.* Les termes $p_G-p_L$ et $2\gamma/r$ ont la même dimension. Multiplier le saut par le rayon donne donc une force par unité de longueur.

$$[\gamma]=\frac{[\mathrm{force}]}{[\mathrm{longueur}]}$$

$$\boxed{[\gamma]=\mathsf{M}\mathsf{T}^{-2}}$$

En unités SI, un pascal multiplié par un mètre est un newton par mètre. On peut aussi interpréter $\gamma$ comme une énergie de création d’interface par unité d’aire, le joule par mètre carré étant équivalent au newton par mètre.

### Q27

> [!INDICATION]
> Partez de la différentielle de l’enthalpie libre molaire. À température fixe, quelle expression fournit l’équation d’état pour le coefficient de la variation de pression ?

#### Solution

*III.2.* Pour une phase pure, $\mathrm d\mu=-s_{\mathrm{mol}}\,\mathrm dT+v_m\,\mathrm dp$, où $s_{\mathrm{mol}}$ et $v_m$ sont l’entropie et le volume molaires. À température constante, la loi des gaz parfaits donne

$$\left(\frac{\partial\mu_G}{\partial p}\right)_T=\frac{R_{\mathrm{GP}}T}{p}$$

En intégrant entre la référence $p_0$ et la pression $p_G$, on trouve

$$\boxed{\mu_G(T,p_G)=\mu_G(T,p_0)+R_{\mathrm{GP}}T\ln\frac{p_G}{p_0}}$$

Le rapport des pressions rend l’argument du logarithme sans dimension.

### Q28

> [!INDICATION]
> Écrivez la condition de coexistence en évaluant chaque potentiel chimique à la pression de sa propre phase. Remplacez ensuite la pression du liquide par le saut de Laplace.

#### Solution

*III.3.* À température fixée, le transfert d’une quantité infinitésimale de matière entre les deux phases est à l’équilibre quand

$$\mu_G(T,p_G)=\mu_L(T,p_L)$$

Pour la bulle de gaz, la pression de la phase intérieure est supérieure de $2\gamma/r$ à celle de la phase liquide extérieure. On écrit donc

$$p_L=p_G-\frac{2\gamma}{r}$$

En utilisant le modèle de chaque phase, la condition d’équilibre à rayon fixé devient

$$\boxed{\mu_G(T,p_0)+R_{\mathrm{GP}}T\ln\frac{p_G}{p_0}=\mu_L(T,p_0)+v_L\left(p_G-\frac{2\gamma}{r}-p_0\right)}$$

> [!PIEGE]
> Le saut de pression dépend de la géométrie de l’interface. Ici le gaz est à l’intérieur de la bulle. Pour une goutte de liquide dans le gaz, la phase du côté de la pression élevée serait le liquide.

### Q29

> [!INDICATION]
> Faites tendre le rayon vers l’infini dans la condition mécanique. Identifiez le point de coexistence correspondant sur le diagramme de phases à la température de l’expérience.

#### Solution

*III.4.* Une interface plane a une courbure nulle. Les pressions du gaz et du liquide ont donc une valeur commune $p$ dans cette limite. L’égalité des potentiels chimiques pour les deux phases à la même pression définit la courbe de coexistence liquide-vapeur. À la température $T$, cette pression vaut **$p_s(T)$** et vérifie

$$\mu_G(T,p_s)=\mu_L(T,p_s)$$

La pression $p_0$ introduite dans les expressions des potentiels sert de référence thermodynamique. La valeur $p_s$ se déduit de la coexistence et dépend du corps pur et de la température.

### Q30

> [!INDICATION]
> Écrivez côte à côte, au brouillon, les équilibres à interface plane et courbe, avec la même référence $p_0$. Quelle opération élimine les termes inconnus à la pression standard ?

#### Solution

*III.5.* Pour l’interface plane, l’expression développée est

$$\mu_G(T,p_0)+R_{\mathrm{GP}}T\ln\frac{p_s}{p_0}=\mu_L(T,p_0)+v_L(p_s-p_0)$$

On la retranche de l’équation obtenue pour la bulle. La différence des logarithmes donne $\ln(p_G(r)/p_s)$. La différence des pressions du liquide est $p_G(r)-2\gamma/r-p_s$. On obtient

$$\boxed{R_{\mathrm{GP}}T\ln\frac{p_G(r)}{p_s}=v_L\left(p_G(r)-p_s-\frac{2\gamma}{r}\right)}$$

Tous les termes ont l’unité d’une énergie par mole. Les données de l’équilibre de référence sont entièrement regroupées dans $p_s$.

### Q31

> [!INDICATION]
> Normalisez les pressions par $p_s$ et comparez le coefficient du terme linéaire en pression au volume molaire de la vapeur saturante.

> [!INDICATION]
> Pour un rapport de pressions $x$ inférieur à un, comparez $1-x$ et $-\ln x$ en intégrant $1/u$ entre $x$ et $1$.

#### Solution

*III.6.* Introduisons $x=p_G(r)/p_s$. Avec le gaz parfait, le volume molaire de la vapeur saturante vaut

$$v_{G,s}=\frac{R_{\mathrm{GP}}T}{p_s}$$

Le paramètre sans dimension qui gouverne la correction du liquide est

$$\varepsilon=\frac{v_L}{v_{G,s}}$$

Dans le régime de l’expérience, le liquide est beaucoup plus dense que la vapeur et $\varepsilon\ll1$. Pour l’azote liquide de l’énoncé, $v_L$ vaut environ $3\times10^{-5}\,\mathrm{m^3\,mol^{-1}}$.

Le critère $\varepsilon\ll1$ correspond à une pression saturante petite devant $R_{\mathrm{GP}}T/v_L$, qui est ici de l’ordre de $2\times10^7\,\mathrm{Pa}$. La coexistence du diazote à $77\,\mathrm K$, près de son point normal d’ébullition, est à une pression de l’ordre du bar.

L’équation exacte de Q30, divisée par $R_{\mathrm{GP}}T$, prend la forme

$$\ln x=\varepsilon(x-1)-\frac{2\gamma v_L}{rR_{\mathrm{GP}}T}$$

Pour $0<x\leq1$, on a $1-x\leq-\ln x$. Le terme $\varepsilon(x-1)$ est donc petit devant le logarithme même près de la saturation. En le négligeant puis en exponentiant, on obtient la relation de Kelvin.

$$\boxed{p_G(r)\simeq p_s\exp\!\left(-\frac{r_0}{r}\right)}$$

$$\boxed{r_0=\frac{2\gamma v_L}{R_{\mathrm{GP}}T}}$$

> [!METHODE]
> Le petit rapport qui justifie l’approximation compare les deux volumes molaires. L’exponentielle reste utile même pour une dépression appréciable. Un développement de l’exponentielle exigerait en plus $r_0/r\ll1$.

### Q32

> [!INDICATION]
> Calculez le volume molaire de l’azote liquide à partir de sa masse volumique. Sur le schéma du pore, repérez la largeur associée au rayon de courbure.

#### Solution

*III.7.* À partir de $M=28\times10^{-3}\,\mathrm{kg\,mol^{-1}}$ et de $\rho=810\,\mathrm{kg\,m^{-3}}$,

$$v_L=\frac{M}{\rho}$$

On trouve environ $3{,}46\times10^{-5}\,\mathrm{m^3\,mol^{-1}}$ en gardant des chiffres pour le calcul suivant. En reportant dans

$$r_0=\frac{2\gamma M}{\rho R_{\mathrm{GP}}T}$$

on obtient environ $0{,}96\,\mathrm{nm}$ à $77\,\mathrm K$.

$$\boxed{r_0\simeq 1\,\mathrm{nm}}$$

Dans la géométrie de la figure 6, le ménisque a pour diamètre l’ouverture libre $2r$. On prend les dimensions données dans cette question pour ces diamètres libres. On évalue alors

$$\frac{p_G}{p_s}\simeq\exp\!\left(-\frac{2r_0}{d_{\mathrm{libre}}}\right)$$

| Diamètre libre $d_{\mathrm{libre}}$ | Rayon $r$ | Rapport $p_G/p_s$ à un chiffre significatif |
|---|---:|---:|
| $5\,\mathrm{nm}$ | $2{,}5\,\mathrm{nm}$ | $0{,}7$ |
| $10\,\mathrm{nm}$ | $5\,\mathrm{nm}$ | $0{,}8$ |
| $100\,\mathrm{nm}$ | $50\,\mathrm{nm}$ | $1$ |

Les rapports avant arrondi sont voisins de $0{,}68$, $0{,}82$ et $0{,}98$. Pour le pore de $100\,\mathrm{nm}$, l’indication la plus parlante est la dépression relative, d’environ $2\,\%$. Le confinement abaisse davantage la pression de condensation lorsque le ménisque est plus fortement courbé.

### Q33

> [!INDICATION]
> Repérez sur l’isotherme le changement rapide de volume adsorbé associé au remplissage des pores. Cherchez où la pente est la plus grande.

> [!INDICATION]
> Isolez le rayon de courbure dans la loi de Kelvin. Comptez sur une coupe du pore les épaisseurs adsorbées que traverse son diamètre.

#### Solution

*III.8.* L’adsorption progressive sur les parois donne une croissance du volume adsorbé avant le remplissage. La zone de montée rapide de la figure 3 correspond à l’augmentation du volume de liquide dans les pores. Sur le tracé du PDF, le volume adsorbé passe d’environ $270$ à $320\,\mathrm{cm^3\,g^{-1}}$ pour un rapport de pressions allant de $0{,}83$ à $0{,}85$. La pente est la plus forte au voisinage de $x_c=p_G/p_s\simeq0{,}84$. Pour cet échantillon, cette lecture fournit une pression représentative du remplissage.

La loi de Kelvin donne alors le rayon de l’ouverture encore libre.

$$r=\frac{r_0}{\ln(1/x_c)}$$

Avec $\ln(1/0{,}84)\simeq0{,}17$, le rayon libre vaut environ $5{,}5\,\mathrm{nm}$. Le diamètre géométrique comprend la couche adsorbée sur chacune des deux parois de la coupe.

$$d_{\mathrm{pore}}=2\left(\frac{r_0}{\ln(1/x_c)}+e_A\right)$$

L’épaisseur $e_A=2{,}1\,\mathrm{nm}$ porte ainsi le diamètre estimé à environ $15\,\mathrm{nm}$ avant arrondi. **La lecture conduit à $2\times10^1\,\mathrm{nm}$ à un chiffre significatif.**

> [!METHODE]
> Le choix du point de lecture compte d’autant plus que $x_c$ est proche de $1$. La largeur du saut d’adsorption et l’utilisation d’un seul ménisque sphérique pour l’interpréter limitent la précision du diamètre moyen.

## Bilan

- **Diffusion.** Les différences de phase modulent l’intensité issue de la somme des champs. Le profil de diffusion distingue une zone sensible à la taille, associée à Guinier, et une zone sensible à la surface, associée à Porod. Les projections d’une différence de trajet en Q7 et le développement limité du facteur de forme en Q14 sont deux calculs à savoir refaire.
- **Adsorption.** Les activités donnent l’isotherme de Langmuir. Le modèle BET ajoute les couches supérieures et transforme la mesure en lecture d’une pente et d’une ordonnée à l’origine. La conversion du volume de monocouche en nombre de molécules donne l’aire accessible par unité de masse.
- **Condensation.** Le saut de Laplace donne le signe de la correction de pression. Comparer ensuite les potentiels chimiques avec une interface plane supprime les références arbitraires. L’inversion de la loi de Kelvin mesure le rayon libre, à augmenter de l’épaisseur adsorbée pour obtenir le rayon du pore.

Les prérequis à revoir sont la représentation complexe des ondes et le vecteur de Poynting moyen, l’intégration en coordonnées sphériques, les séries géométriques, les activités d’un mélange idéal et les potentiels chimiques des phases pures.
