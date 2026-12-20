# Mines-Ponts MP — Physique 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c55af7f8678defa2e3ad0e58f6ba6a5e95793ba4#diff-66593a0e789b6ea9d8ea51c742e63a230db41841cc8c9646d5d95e294645bafb) |

## Présentation du sujet

Comment passer d'un spectre mesuré par satellite à une description de la matière d'une étoile ? Le problème combine plusieurs modèles, chacun avec son échelle et ses hypothèses :

- **I, Q1–Q2 :** la masse volumique moyenne d'une naine blanche donne un sens quantitatif à la légende du marteau.
- **II, Q3–Q9 :** l'atome d'hydrogène explique les raies ; le corps noir explique le continu. On mobilise l'énergie d'un photon, l'effet Doppler, la mécanique de Bohr et la recherche d'un maximum.
- **III, Q10–Q15 :** après le comptage des électrons, une variation virtuelle du volume permet de calculer la pression de compression gravitationnelle. Son équilibre avec la pression de dégénérescence fixe le rayon.
- **IV, Q16–Q23 :** le champ local ramène chaque noyau vers son site. Un calcul classique du déplacement puis une moyenne statistique sur les niveaux quantiques permettent d'appliquer le critère de fusion.

**Organisation possible des 3 h :** 10 min pour I, 55 min pour II, 40 min pour III, 60 min pour IV et 15 min de vérification. Les comptages (Q11, Q16), l'analyse dimensionnelle (Q12) et le théorème de Gauss (Q17) sont accessibles indépendamment des calculs plus longs. Deux passages demandent davantage d'attention : conserver le bon signe dans le travail de gravitation et distinguer, à la fin, moyenne temporelle et moyenne sur les noyaux.

Les calculs se font sans calculatrice, à un chiffre significatif. Deux figures sont à lire : le spectre de la figure 2 (positions des raies, maximum de l'ajustement de Planck) et les largeurs à mi-hauteur indiquées sur la figure 3. Une longueur d'onde calculée ne se confond pas avec une lecture graphique : le corrigé distingue les deux.

## Partie I — Le marteau

On fait ici une estimation, pas une étude de structure stellaire. Les seules données de densité accessibles viennent de la masse totale et du rayon de l'astre.

### Q1
> [!INDICATION]
> Quelle propriété intensive du matériau peut-on estimer à partir des deux caractéristiques globales de l'étoile ?

> [!INDICATION]
> Convertir séparément le rayon de l'astre et les trois longueurs de la tête du marteau, avant de former les volumes.

#### Solution

Supposons que la tête conserve la masse volumique moyenne de la naine blanche. La sphère stellaire a pour rayon $10^4\,\mathrm{km}$, soit $10^7\,\mathrm m$. Sa masse volumique est donc
$$\rho_\star=\frac{M_\star}{(4\pi/3)R_\star^3}\simeq2\times10^8\,\mathrm{kg\,m^{-3}}.$$

La tête a pour volume $V_m=(0{,}15\,\mathrm m)^2(0{,}21\,\mathrm m)$, de l'ordre de quelques litres. On néglige la masse du petit manche. En utilisant les expressions avant arrondi,
$$\boxed{m=\frac{M_\star}{(4\pi/3)R_\star^3}V_m\simeq10^6\,\mathrm{kg}}.$$

Ce sont donc environ mille tonnes pour un volume que l'on pourrait tenir dans ses mains.

> [!PIEGE]
> Le rayon est donné en kilomètres. Oublier sa conversion avant de le porter au cube introduit un facteur d'un milliard sur la masse volumique.

### Q2
> [!INDICATION]
> Repérer la coordonnée du centre de masse qui intervient dans l'énergie de pesanteur. La longueur totale du trajet est-elle utile ?

#### Solution

Près du sol, l'énergie potentielle est $mgz$ à une constante près, avec $z$ vertical ascendant. La hauteur exacte n'étant pas donnée, on la choisit à l'échelle du geste d'un personnage de taille humaine : abaisser le centre de masse de $H\sim1\,\mathrm m$ constitue une estimation suffisante.

Entre le point haut et le point bas, $z_f-z_i=-H$. Avec $g\simeq10\,\mathrm{m\,s^{-2}}$,
$$\boxed{\Delta E_p=-mgH\sim-10^7\,\mathrm J}.$$

La pesanteur fournit un travail positif $-\Delta E_p$. Son rapport à l'énergie de référence $10^6\,\mathrm J$ est de l'ordre de dix. **Même sans compter le travail de Thor, l'échelle d'énergie est considérable.** Le calcul ne suppose pas que toute cette énergie serve à fracturer le rocher.

## Partie II — Analyse du spectre de l'étoile naine

Sur un même spectre, trois éléments ont des significations différentes : **la position** d'une raie correspond à une différence d'énergie, **sa largeur** peut renseigner sur l'agitation de l'hydrogène et **l'enveloppe continue** caractérise le rayonnement thermique de surface.

### Q3
> [!INDICATION]
> Choisir l'état initial et l'état final pour une émission de Lyman. Former une différence d'énergie positive pour le photon.

> [!INDICATION]
> Calculer d'abord la longueur d'onde limite quand l'indice initial devient très grand. Toutes les autres s'en déduisent par des facteurs simples.

#### Solution

Prenons l'origine des énergies au seuil de l'ionisation de l'hydrogène. Les états liés ont alors $E_n=-E_0/n^2$, où $E_0$ désigne la valeur positive $13{,}6\,\mathrm{eV}$. Pour une transition d'un niveau $n\ge2$ vers le fondamental, l'énergie libérée est
$$E_\gamma=E_0\left(1-\frac1{n^2}\right).$$

En utilisant $E_\gamma=hc/\lambda_n$, on trouve
$$\boxed{\lambda_n=\frac{hc}{E_0}\frac{n^2}{n^2-1}}.$$

Le facteur commun $\lambda_\infty=hc/E_0$ se calcule en convertissant $E_0$ en joules :
$$\lambda_\infty=\frac{(6{,}6\times10^{-34})(3{,}0\times10^8)}{13{,}6\times1{,}6\times10^{-19}}\,\mathrm m\simeq9\times10^1\,\mathrm{nm}.$$

Pour distinguer les raies sans perdre leur séparation par arrondi, calculons leur écart à la limite :

| Raie théorique | $\lambda_n/\lambda_\infty$ | $\lambda_n-\lambda_\infty$ | $\lambda_n$ |
|---|---:|---:|---:|
| Ly$\alpha$, $2\to1$ | $4/3$ | $3\times10^1\,\mathrm{nm}$ | $121\,\mathrm{nm}$ |
| Ly$\beta$, $3\to1$ | $9/8$ | $1\times10^1\,\mathrm{nm}$ | $102\,\mathrm{nm}$ |
| Ly$\gamma$, $4\to1$ | $16/15$ | $6\,\mathrm{nm}$ | $97\,\mathrm{nm}$ |
| Ly$\delta$, $5\to1$ | $25/24$ | $4\,\mathrm{nm}$ | $95\,\mathrm{nm}$ |

Le groupe de raies attendu se trouve bien autour de $10^2\,\mathrm{nm}$. **L'attribution est compatible avec l'UV lointain.** Le test plus précis compare ces valeurs aux positions lues sur les figures : la figure 3 détaille deux raies centrées vers $102{,}58\,\mathrm{nm}$ et $97{,}26\,\mathrm{nm}$, qui correspondent à Ly$\beta$ et Ly$\gamma$ ; Ly$\delta$ est annotée sur la figure 2 entre $92$ et $96\,\mathrm{nm}$. Ly$\alpha$ ($\simeq121\,\mathrm{nm}$) sort de la fenêtre tracée, qui s'arrête vers $118\,\mathrm{nm}$.

### Q4
> [!INDICATION]
> Étudier la distance de la raie de rang $n$ à la limite de la série. Pour comparer deux séparations, garder les fractions exactes de Q3.

#### Solution

Physiquement, les niveaux $E_n=-E_0/n^2$ se resserrent vers $E=0$ quand $n$ augmente : les photons de Lyman, d'énergie $E_0(1-1/n^2)$, s'accumulent vers $E_0$. En longueur d'onde, la distance à la limite vaut
$$\lambda_n-\lambda_\infty=\frac{\lambda_\infty}{n^2-1}.$$

Les raies s'étagent donc du côté des grandes longueurs d'onde à partir de $\lambda_\infty$ et convergent vers elle. Pour voir qu'elles se rapprochent aussi **les unes des autres**, on peut directement calculer la séparation :
$$\lambda_n-\lambda_{n+1}=\lambda_\infty\frac{2n+1}{(n^2-1)((n+1)^2-1)}.$$

Elle décroît avec $n$ : la fonction $x\mapsto1/(x^2-1)$ a une pente négative dont la valeur absolue $2x/(x^2-1)^2$ décroît pour $x>1$. Pour le triplet de l'énoncé, Ly$\beta$ ($n=3$), Ly$\gamma$ ($n=4$) et Ly$\delta$ ($n=5$), passer de Ly$\beta$ à Ly$\gamma$ représente $\frac{7}{120}\lambda_\infty\simeq5\,\mathrm{nm}$, contre $\frac{3}{120}\lambda_\infty\simeq2\,\mathrm{nm}$ entre Ly$\gamma$ et Ly$\delta$ (et $2\times10^1\,\mathrm{nm}$ entre Ly$\alpha$ et Ly$\beta$). **Ly$\delta$ est donc plus proche de Ly$\gamma$ que Ly$\gamma$ ne l'est de Ly$\beta$.**

Plus généralement, **quel que soit le triplet consécutif considéré, la paire de plus grands indices est la plus rapprochée**.

### Q5
> [!INDICATION]
> Deux atomes émettent la même longueur d'onde au repos. L'observateur reçoit-il la même longueur d'onde s'ils n'ont pas la même vitesse le long de la visée ?

> [!INDICATION]
> Utiliser l'équipartition pour une seule composante de vitesse. Vérifier ensuite la convention de largeur d'une gaussienne.

#### Solution

Plaçons-nous dans le référentiel moyen du gaz. Une vitesse $v_\parallel$ dirigée à l'opposé de l'observateur produit, aux faibles vitesses, le décalage Doppler
$$\lambda-\lambda_0\simeq\frac{\lambda_0}{c}v_\parallel.$$

Les vitesses d'approche et de récession se compensent en moyenne mais pas en variance. Pour des atomes d'hydrogène en équilibre thermique, la composante $v_\parallel$ est gaussienne et l'équipartition donne
$$\frac12m_{\mathrm H}\langle v_\parallel^2\rangle=\frac12k_BT.$$

Le décalage est proportionnel à cette composante : on trouve un profil gaussien, compatible avec le type d'ajustement mentionné en figure 3. Son écart-type vérifie
$$\frac{\sigma_\lambda}{\lambda_0}=\sqrt{\frac{k_BT}{m_{\mathrm H}c^2}},$$
avec $m_{\mathrm H}\simeq m_p$. La largeur $\delta\lambda$ indiquée par les flèches de la figure 3 est la largeur totale à mi-hauteur de la gaussienne ajustée : celle-ci atteint sa demi-hauteur aux décalages $\pm\sqrt{2\ln2}\,\sigma_\lambda$, donc $\delta\lambda=2\sqrt{2\ln2}\,\sigma_\lambda$. La relation utilisable comme thermomètre est
$$\boxed{\frac{\delta\lambda}{\lambda}=2\sqrt{2\ln2}\sqrt{\frac{k_BT}{m_{\mathrm H}c^2}}}$$
$$\boxed{T=\frac{m_{\mathrm H}c^2}{8k_B\ln2}\left(\frac{\delta\lambda}{\lambda}\right)^2}.$$

C'est la température du gaz d'hydrogène, sous l'hypothèse que l'élargissement thermique domine.

**Application.** La figure 3 donne $\delta\lambda\simeq0{,}036\,\mathrm{nm}$ pour la raie centrée vers $102{,}58\,\mathrm{nm}$ et $0{,}034\,\mathrm{nm}$ pour celle de $97{,}26\,\mathrm{nm}$ : dans les deux cas $\delta\lambda/\lambda\simeq3{,}5\times10^{-4}$, d'où $T\simeq2\times10^5\,\mathrm K$. Cet ordre de grandeur dépasse la température du continu trouvée en Q9 : l'élargissement thermique n'est pas seul en cause (collisions, mouvements d'ensemble, résolution instrumentale), ou les raies se forment dans une couche plus chaude.

> [!PIEGE]
> La vitesse quadratique moyenne **totale** ferait apparaître un facteur 3. L'effet Doppler au premier ordre ne sonde que la projection sur la visée.

### Q6
> [!INDICATION]
> Écrire séparément la dynamique radiale du mouvement circulaire et la quantification du moment cinétique.

> [!INDICATION]
> Éliminer la vitesse pour obtenir le rayon autorisé, puis utiliser la dynamique radiale pour simplifier l'énergie totale.

#### Solution

Le noyau est considéré fixe. En posant $\kappa=e^2/(4\pi\varepsilon_0)$, la force électrique attractive a pour norme $\kappa/r^2$. La deuxième loi de Newton en mouvement circulaire donne
$$m_ev^2=\frac{\kappa}{r}.$$

La condition de Bohr porte sur le moment cinétique, donc sur le produit $m_evr$. En élevant $m_evr=n\hbar$ au carré et en remplaçant $m_ev^2$, on obtient
$$r_n=\frac{n^2\hbar^2}{m_e\kappa}.$$

L'énergie cinétique est $\kappa/(2r_n)$ alors que l'énergie potentielle est $-\kappa/r_n$. Leur somme est bien négative :
$$E_n=-\frac{m_e\kappa^2}{2n^2\hbar^2}.$$

En reprenant la convention positive pour l'énergie de liaison,
$$\boxed{E_0=\frac{m_e e^4}{2(4\pi\varepsilon_0)^2\hbar^2}}.$$

> [!METHODE]
> Pour une orbite circulaire coulombienne, l'équation radiale donne directement le rapport entre énergie cinétique et énergie potentielle. Elle évite de calculer explicitement la vitesse de chaque orbite.

### Q7
> [!INDICATION]
> Remplacer la longueur d'onde partout dans la loi de Planck, y compris dans son facteur de puissance. Regrouper les facteurs indépendants de $x$.

> [!INDICATION]
> Pour une fonction strictement positive, on peut chercher où la dérivée de son logarithme s'annule.

#### Solution

À température fixée, la loi donnée est une densité **par unité de longueur d'onde** :
$$u(\lambda)=\frac{8\pi hc}{\lambda^5}\frac{1}{\exp\!\left(hc/(\lambda k_BT)\right)-1}.$$

On conserve la même ordonnée et on paramètre son graphe par $x=hc/(\lambda k_BT)$. Comme $\mathrm dx/\mathrm d\lambda=-x/\lambda$ ne s'annule pas, la règle de dérivation en chaîne assure l'équivalence des conditions d'extremum.

La fonction à étudier est $u=C_T x^5/(e^x-1)$, avec $C_T$ constant positif. Sa dérivée logarithmique s'annule lorsque
$$\frac5x=\frac{e^x}{e^x-1}.$$

On multiplie par $x(1-e^{-x})$, non nul dans le domaine :
$$\boxed{5(1-e^{-x})=x,\qquad x>0}.$$

> [!PIEGE]
> On n'a pas transformé une densité par unité de longueur d'onde en une densité par unité de fréquence. Cette autre opération modifierait aussi l'ordonnée et ne conserverait pas la position du maximum.

### Q8
> [!INDICATION]
> Examiner les limites de $u$ et encadrer la solution positive de l'équation entre deux entiers. Quel terme y est petit devant 1 ?

#### Solution

Quand $x$ tend vers zéro, $e^x-1$ est équivalent à $x$ et $u$ tend vers zéro comme $x^4$. À l'autre extrémité, l'exponentielle l'emporte sur $x^5$, donc $u$ tend de nouveau vers zéro. Il existe un maximum intérieur.

Pour localiser le zéro non nul de $g(x)=5(1-e^{-x})-x$, remarquons que $g$ part de zéro avec une pente positive, puis que sa pente $5e^{-x}-1$ décroît jusqu'à devenir négative. Le changement de signe de $g$ entre 4 et 5 donne son seul zéro positif. Dans cet intervalle, $e^{-x}$ est petit devant 1. L'équation approchée donne **$x_{\max}\simeq5$**, et la correction relative négligée est bien petite puisque $e^{-5}\simeq7\times10^{-3}$.

En revenant à la longueur d'onde, on obtient
$$\boxed{\lambda_{\max}T\simeq\frac{hc}{5k_B}\simeq3\,\mathrm{mm\,K}}.$$

Le caractère entier de la valeur de $x$ n'est qu'une approximation, à la différence de la quantification de Q6.

### Q9
> [!INDICATION]
> Sur le panneau spectral, suivre l'ajustement lisse de corps noir. Quelle unité faut-il donner à son abscisse pour utiliser la constante de Wien ?

#### Solution

Il faut relever $\lambda_{\max}$ au sommet du **continu ajusté**, sans utiliser le sommet ni le creux d'une raie de Lyman. Si la lecture est en nanomètres, la formule directement exploitable est
$$T_s\simeq\frac{3\times10^6}{\lambda_{\max}/(1\,\mathrm{nm})}\,\mathrm K.$$

Sur la figure 2, la courbe d'ajustement de Planck passe par son maximum vers $\lambda_{\max}\simeq108\,\mathrm{nm}$ (lecture graphique). Donc
$$\boxed{T_s\simeq\frac{3\times10^6}{108}\,\mathrm K\simeq3\times10^4\,\mathrm K}.$$

Cette température est cohérente avec un maximum dans l'UV lointain.

## Partie III — Estimation du rayon de la naine blanche

Le raisonnement change d'échelle. L'état d'ionisation en surface se discute à partir d'énergies caractéristiques ; pour calculer le rayon, l'énoncé **impose** un cœur de carbone entièrement ionisé. Les noyaux y portent presque toute la masse, les électrons presque toute la pression de dégénérescence.

### Q10
> [!INDICATION]
> Convertir une énergie d'ionisation en température caractéristique, ou l'énergie d'agitation thermique en eV. Distinguer l'estimation thermique d'un seuil de photoionisation.

> [!INDICATION]
> Si l'on raisonne sur l'absorption d'un photon, identifier l'énergie pertinente et vérifier sur quel état initial agit le deuxième seuil.

#### Solution

**Estimation par l'agitation thermique.** L'échelle d'énergie est $k_BT_s$, soit environ $(9\times10^{-5}\,\mathrm{eV\,K^{-1}})T_s$. Les températures caractéristiques $E_{ik}/k_B$ associées aux premier, deuxième et dernier seuils valent respectivement environ $10^5\,\mathrm K$, $3\times10^5\,\mathrm K$ et $6\times10^6\,\mathrm K$.

Avec $T_s\simeq3\times10^4\,\mathrm K$ (Q9), $k_BT_s\simeq3\,\mathrm{eV}$. L'énergie cinétique moyenne $3k_BT_s/2\simeq4\,\mathrm{eV}$ reste elle aussi sous le premier seuil ($11\,\mathrm{eV}$) : $T_s$ est bien inférieure à $E_{i1}/k_B$. **Dans l'estimation élémentaire fondée sur cette énergie moyenne, on retient du carbone atomique (degré 0)**, et non des noyaux nus. Au cœur, $T_c\simeq10^7\,\mathrm K$ (donnée de Q23) dépasse le dernier seuil ($6\times10^6\,\mathrm K$) : la même estimation y donne une ionisation totale, ce qui justifie l'hypothèse de Q11.

**Estimation par irradiation.** Le photon au maximum du continu a pour énergie environ $5k_BT_s$, et non $k_BT_s$. Lorsque sa longueur d'onde vérifie
$$\frac{hc}{E_{i2}}<\lambda_{\max}\leq\frac{hc}{E_{i1}},$$
ce photon est capable d'ioniser $\mathrm{C}$ mais pas $\mathrm{C}^+$. Ici $hc/E_{i2}\simeq52\,\mathrm{nm}$ et $hc/E_{i1}\simeq113\,\mathrm{nm}$ : avec $\lambda_{\max}\simeq108\,\mathrm{nm}$ (énergie $\simeq11\,\mathrm{eV}$), la condition est remplie de peu. On dispose d'ailleurs d'un exemple indépendant de cette lecture : un photon Ly$\beta$ a l'énergie $(8/9)E_0$, supérieure à $11\,\mathrm{eV}$ et inférieure à $24\,\mathrm{eV}$. **Une ionisation simple est accessible** à ce rayonnement.

Ces comparaisons ne donnent pas des fractions d'ionisation. Une énergie moyenne n'est pas une borne supérieure des énergies de collision, et le continu n'est pas monochromatique. La densité du gaz, le rayonnement et la recombinaison interviennent dans les populations réelles. On ne peut assigner un état de charge certain à chaque atome de la surface avec les seuls seuils.

### Q11
> [!INDICATION]
> Compter d'abord les noyaux à partir de la masse. Utiliser ensuite le numéro atomique, et non le nombre de masse, pour compter les électrons.

#### Solution

Le noyau de carbone 12 contient six protons et six neutrons. Puisque $m_n=m_p$ dans les données, sa masse est approximativement $12m_p$. La contribution des électrons à la masse totale est négligeable : le nombre de noyaux est donc $M_\star/(12m_p)$.

Dans l'étoile neutre, le nombre d'électrons est six fois plus grand ; dans le modèle totalement ionisé, ils sont tous libres :
$$\boxed{N_e=\frac{6M_\star}{12m_p}=\frac{M_\star}{2m_p}}.$$

On compte donc un électron pour deux nucléons, c'est-à-dire le rapport $Z/A=6/12$ du carbone 12.

### Q12
> [!INDICATION]
> Donner l'unité de $\hbar$ en unités de base. Appliquer l'exposant $5/3$ à l'inverse d'un volume, pas à l'inverse d'une longueur.

#### Solution

Une action est une énergie multipliée par un temps, donc $\hbar$ s'exprime en $\mathrm{kg\,m^2\,s^{-1}}$. Le premier facteur dimensionné de $P_e$ a pour unité
$$[\hbar^2/m_e]=\mathrm{kg\,m^4\,s^{-2}}.$$

Le nombre $N_e$ est sans dimension. L'unité de $(3N_e/V_\star)^{5/3}$ est donc $(\mathrm{m^{-3}})^{5/3}$, soit $\mathrm{m^{-5}}$. Le produit s'exprime en **$\mathrm{kg\,m^{-1}\,s^{-2}}$, c'est-à-dire en newtons par mètre carré** : c'est bien une pression.

### Q13
> [!INDICATION]
> Orienter le vecteur radial avant d'écrire la force. Choisir l'origine de l'énergie potentielle pour deux masses infiniment éloignées.

#### Solution

Choisissons $\hat{\mathbf r}_{12}$ dirigé de 1 vers 2. Le corps 2 est attiré vers 1 ; la force qu'il subit est donc
$$\boxed{\vec F_{1\to2}=-\frac{Gm_1m_2}{r^2}\hat{\mathbf r}_{12}}.$$

Le corps 1 subit la force opposée. Pour le mouvement relatif, la composante radiale vérifie $F_r=-\mathrm dE_p/\mathrm dr$. En intégrant avec l'origine $E_p(\infty)=0$, on trouve
$$\boxed{E_p(r)=-\frac{Gm_1m_2}{r}}.$$

Le signe a une conséquence concrète : éloigner les masses augmente leur énergie potentielle. Il faudra retrouver ce même comportement lors d'une expansion de l'étoile.

### Q14
> [!INDICATION]
> Imaginer une petite dilatation de l'étoile à masse constante. La gravitation fournit-elle ou reçoit-elle du travail ?

> [!INDICATION]
> Calculer la dérivée de l'énergie par rapport au volume en passant par le rayon. Annoncer si la pression désigne une compression positive ou une force généralisée d'expansion.

#### Solution

Pour la sphère du sujet, $E_g=-3GM_\star^2/(5R_\star)$. Le signe moins est imposé par l'attraction avec une origine à séparation infinie. Une dilatation augmente $E_g$ et le travail fourni par la gravitation est négatif :
$$\delta W_g=-\mathrm dE_g=-\frac{3GM_\star^2}{5R_\star^2}\,\mathrm dR_\star.$$

Définissons $P_{\rm grav}>0$ comme une **pression de compression**. Son travail est alors $-P_{\rm grav}\,\mathrm dV_\star$. Or, la dérivée de $4\pi R_\star^3/3$ par rapport à $R_\star$ est la surface $4\pi R_\star^2$. L'identification donne
$$\boxed{P_{\rm grav}=\frac{3GM_\star^2}{20\pi R_\star^4}}.$$

Si l'on définit au contraire une pression algébrique par $\delta W_g=P_g\,\mathrm dV_\star$, elle vaut $P_g=-P_{\rm grav}$. Dans cette convention, l'équilibre s'écrira $P_e+P_g=0$. Il s'agit d'une pression effective pour la variation de volume de la sphère entière, et non de la pression locale en un point donné.

### Q15
> [!INDICATION]
> Exprimer la densité numérique d'électrons avec la masse et le rayon, puis relever la puissance de $R_\star$ dans chacune des pressions.

> [!INDICATION]
> Égaler les valeurs positives des pressions. Ne simplifier les coefficients numériques qu'après avoir isolé le rayon.

#### Solution

En répartissant les électrons de Q11 dans la sphère, on obtient
$$\frac{N_e}{V_\star}=\frac{3M_\star}{8\pi m_pR_\star^3}.$$

Dans la formule de Fowler figure **trois fois** cette densité numérique. Après substitution,
$$P_e=\frac{\pi^{4/3}\hbar^2}{15m_e}\left(\frac{9M_\star}{8\pi m_p}\right)^{5/3} R_\star^{-5}.$$

La gravitation fait intervenir $R_\star^{-4}$. L'équation $P_e=P_{\rm grav}$ ne laisse donc qu'une seule puissance du rayon à déterminer. Avant simplification du facteur numérique, on trouve
$$R_\star=\frac{20\pi}{3}\frac{\pi^{4/3}}{15}\left(\frac{9}{8\pi}\right)^{5/3}\frac{\hbar^2}{Gm_e m_p^{5/3}M_\star^{1/3}}.$$

Comme $8^{5/3}=32$, on en déduit
$$\boxed{R_\star=\frac{(9\pi)^{2/3}}8\frac{\hbar^2}{Gm_e m_p^{5/3}M_\star^{1/3}}}.$$

Pour le calcul mental, $M_\star^{1/3}=10^{10}\,\mathrm{kg^{1/3}}$ et $m_p^{5/3}=1{,}7^{5/3}\times10^{-45}$ en unités SI. L'indication $\frac18\frac{(9\pi)^{2/3}}{1{,}7^{5/3}}\simeq\frac12$ de l'énoncé absorbe le facteur numérique, il reste
$$\begin{aligned}R_\star&\simeq\frac12\frac{\hbar^2}{Gm_e\times10^{-45}\times10^{10}}\\&\simeq\frac12\frac{(1{,}1\times10^{-34})^2}{6{,}7\times10^{-11}\times9{,}1\times10^{-31}\times10^{-35}}\\&\simeq10^7\,\mathrm m.\end{aligned}$$

Avec les constantes données, **$R_\star\sim10^7\,\mathrm m$, soit $10^4\,\mathrm{km}$**.

> [!METHODE]
> Vérifier d'abord la loi d'échelle : à masse constante, la pression électronique augmente plus vite à la compression que la pression gravitationnelle. À l'équilibre, une naine blanche plus massive a ici un rayon plus petit. Ces deux contrôles sont indépendants du calcul des facteurs en $\pi$.

## Partie IV — Au cœur de la naine blanche

Le comptage global fournit d'abord la taille d'une cellule. Le calcul du champ **intérieur** à la cellule explique ensuite pourquoi un oscillateur harmonique peut représenter le mouvement local. La dernière étape utilise le spectre quantique simplifié donné par l'énoncé.

### Q16
> [!INDICATION]
> Combien de cellules faut-il pour un noyau ? Relier la somme de leurs volumes au volume stellaire.

#### Solution

Un noyau de charge $+6e$ est associé à six électrons de charge $-e$. Avec le comptage de Q11,
$$N_c=\frac{N_e}{6}=\frac{M_\star}{12m_p}.$$

Le réseau est cubique avec **un site par volume $a^3$**. En négligeant les effets de bord, on écrit $a^3=V_\star/N_c$. D'où
$$a^3=\frac{16\pi m_p R_\star^3}{M_\star}.$$

Le pas de réseau est donc
$$\boxed{a=R_\star\left(\frac{16\pi m_p}{M_\star}\right)^{1/3}\simeq4\times10^{-12}\,\mathrm m}.$$

Le facteur sous la racine est un rapport de masses, sans dimension : c'est bien $R_\star$ qui donne à $a$ la dimension d'une longueur.

### Q17
> [!INDICATION]
> Le champ qui agit sur le noyau est celui du fond électronique, pas le champ propre du noyau. Quel signe doit avoir la charge enfermée dans une sphère de Gauss ?

#### Solution

La distribution modélisée est sphérique et uniforme ; sa charge est négative puisque chaque électron porte $-e$. Sa densité de charge est $\rho_e=-6e/a^3$ (six électrons par cellule de volume $a^3$). Par symétrie, le champ est radial et sa composante $E_r(r)$ est constante sur une sphère centrée en $O$.

Pour $r<a$, la charge enfermée est $\rho_e\,4\pi r^3/3$. Gauss donne alors
$$4\pi r^2 E_r(r)=\frac{\rho_e}{\varepsilon_0}\frac{4\pi r^3}{3}.$$

Après simplification,
$$\boxed{\vec E(M)=-\frac{2e}{\varepsilon_0a^3}\vec r}.$$

Deux vérifications sont immédiates : le champ est nul au centre, et un noyau positif déplacé vers l'extérieur est rappelé vers le centre.

> [!PIEGE]
> Ne pas utiliser la charge totale d'une cellule à la place de la charge intérieure à la sphère de rayon $r$. Un champ en $1/r^2$ ne décrirait pas le voisinage du site.

### Q18
> [!INDICATION]
> Calculer le moment en $O$ de la force. Examiner aussi le cas où le moment cinétique initial est nul.

> [!INDICATION]
> Résoudre l'équation du mouvement avec les vecteurs position et vitesse initiaux. Dans la moyenne du carré, que devient le produit d'un sinus par un cosinus ?

#### Solution

La force vaut $6e\vec E$ ; elle est colinéaire à $\vec r$. Son moment en $O$ est donc nul. Si le moment cinétique initial est non nul, ce vecteur reste fixe et $\vec r(t)$ lui reste perpendiculaire : le mouvement est plan. Si le moment cinétique est nul, la position et la vitesse initiales sont colinéaires et le mouvement reste rectiligne, ce que confirme la solution ci-dessous.

En insérant le champ intérieur et la masse $12m_p$, on trouve
$$12m_p\ddot{\vec r}=-\frac{12e^2}{\varepsilon_0a^3}\vec r.$$

Chaque coordonnée obéit à l'équation de l'oscillateur harmonique avec la même pulsation :
$$\boxed{\omega=\frac{e}{\sqrt{\varepsilon_0m_pa^3}}}.$$

Les conditions initiales fixent la solution vectorielle
$$\vec r(t)=\vec r_0\cos(\omega t)+\frac{\vec v_0}{\omega}\sin(\omega t).$$

C'est l'image du cercle paramétré par $(\cos(\omega t),\sin(\omega t))$ par une application linéaire dans le plan. **La trajectoire est une ellipse de centre $O$**. Elle est circulaire lorsque les deux vecteurs coefficients sont orthogonaux et de même norme, et dégénère en segment s'ils sont colinéaires. Au repos au centre, elle se réduit à un point.

Pour calculer $s_0^2$, on élève la norme au carré. Les moyennes de $\cos^2$ et de $\sin^2$ valent $1/2$ sur une période, celle de $\sin\cos$ est nulle. Il reste
$$\boxed{s_0^2=\frac{r_0^2}{2}+\frac{v_0^2}{2\omega^2}}.$$

Ainsi les directions initiales n'interviennent pas, seulement les deux normes. Autre paramétrage des quatre constantes du problème : si $X,Y$ sont les amplitudes cartésiennes et $\varphi_x,\varphi_y$ les phases, alors $s_0^2=(X^2+Y^2)/2$. Les deux phases sont sans effet sur cette moyenne.

### Q19
> [!INDICATION]
> Choisir l'origine de l'énergie potentielle au centre. À quel instant est-il le plus simple de calculer l'énergie conservée ?

#### Solution

À la force $-m_c\omega^2\vec r$ correspond l'énergie potentielle $m_c\omega^2r^2/2$, nulle au site d'équilibre. L'énergie mécanique se conserve. À l'instant initial elle vaut
$$E_{\rm cl}=\frac{m_c\omega^2}{2}\left(r_0^2+\frac{v_0^2}{\omega^2}\right).$$

La parenthèse est précisément $2s_0^2$ d'après Q18. Par conséquent,
$$\boxed{E_{\rm cl}=m_c\omega^2s_0^2=12m_p\omega^2s_0^2}.$$

> [!PIEGE]
> La quantité $m_c\omega^2s_0^2/2$ est l'énergie **potentielle moyenne**. Pour cet oscillateur, l'énergie cinétique moyenne a la même valeur : l'énergie mécanique est leur somme.

### Q20
> [!INDICATION]
> À température imposée, écrire les poids de Boltzmann, puis reconnaître la série qui normalise leur somme.

#### Solution

Le volume étudié est en équilibre thermique à la température $T$. Le poids d'un niveau d'énergie $E_i$ est $e^{-\beta E_i}$, avec $\beta=1/(k_BT)$. On utilise **la suite de niveaux indiquée** dans ce modèle statistique simplifié, avec un état par indice $i$.

Posons $q=e^{-\beta\hbar\omega}$. Dans le poids du niveau $i$, le facteur $e^{-\beta\hbar\omega/2}$ est commun à tous les niveaux, le facteur restant est $q^i$. Puisque $0<q<1$, la fonction de partition vaut
$$Z=e^{-\beta\hbar\omega/2}\sum_{i=0}^{\infty}q^i=\frac{e^{-\beta\hbar\omega/2}}{1-q}.$$

En divisant le poids du niveau par $Z$, le facteur commun disparaît :
$$\boxed{p_i=(1-q)q^i,\qquad q=e^{-\hbar\omega/(k_BT)}}.$$

À basse température $q$ tend vers zéro : le niveau fondamental concentre bien toute la probabilité dans cette limite.

### Q21
> [!INDICATION]
> Calculer d'abord la moyenne de l'indice avec la loi géométrique. On peut aussi dériver le logarithme de la fonction de partition.

#### Solution

La dérivation de $\sum_{i\ge0}q^i=1/(1-q)$ donne $\sum_{i\ge0}i q^i=q/(1-q)^2$. Il faut encore multiplier cette dernière somme par le facteur de normalisation $1-q$ :
$$\langle i\rangle=\frac{q}{1-q}.$$

L'énergie est affine en $i$. Sa moyenne est donc
$$E_{\rm qs}=\hbar\omega\left(\frac12+\frac{1}{e^{\beta\hbar\omega}-1}\right).$$

Pour préparer le rapprochement avec la mécanique classique, mettons les deux termes au même dénominateur. On reconnaît l'inverse de la tangente hyperbolique :
$$\boxed{E_{\rm qs}=\frac{\hbar\omega}{2}\frac{1}{\tanh\!\left(\hbar\omega/(2k_BT)\right)}}.$$

> [!METHODE]
> Tester les deux limites : lorsque $T$ tend vers zéro, l'énergie tend vers $\hbar\omega/2$, non vers zéro. À haute température, $\tanh x\simeq x$ redonne $k_BT$ pour l'oscillateur simplifié du sujet.

### Q22
> [!INDICATION]
> Partir de l'énergie d'un noyau de Q19. Qu'est-ce qui change dans cette expression lorsque l'on moyenne sur tous les noyaux du volume ?

> [!INDICATION]
> Identifier séparément le facteur qui subsiste à température nulle et la température qui apparaît dans l'argument de la tangente hyperbolique.

#### Solution

Dans Q19, $s_0^2$ est une moyenne **temporelle pour un noyau**. Les noyaux n'ont pas tous la même amplitude. Lorsqu'on fait aussi la moyenne sur les noyaux du volume $V$, $s_0^2$ est remplacé par $s^2$. La relation étant linéaire en $s_0^2$, l'énergie classique moyenne devient $12m_p\omega^2s^2$.

Définissons le déplacement relatif quadratique par $\gamma^2=s^2/a^2$ (le rapport de Lindemann de l'énoncé). L'identification à l'énergie moyenne quantique donne
$$12m_p\omega^2a^2\gamma^2=\frac{\hbar\omega}{2\tanh\!\left(\hbar\omega/(2k_BT)\right)}.$$

On isole $\gamma^2$ :
$$\boxed{\gamma^2=\frac{\gamma_0^2}{\tanh(\theta/T)}}.$$

Le facteur indépendant de $T$ est $\gamma_0^2=\hbar/(24m_p\omega a^2)$. Avec la pulsation obtenue à partir du champ de rappel,
$$\boxed{\gamma_0^2=\frac{1}{24}\frac{\hbar}{e}\sqrt{\frac{\varepsilon_0}{m_pa}}}.$$

Par identification dans l'argument de la fonction $\tanh$, on a $\theta=\hbar\omega/(2k_B)$, donc
$$\boxed{\theta=\frac12\frac{\hbar e}{k_B\sqrt{\varepsilon_0m_pa^3}}}.$$

On lit **$A=1/24$ et $B=1/2$**. Le facteur $1/24$ contient à la fois le $1/2$ de l'énergie de point zéro et le facteur 12 de la masse du noyau.

### Q23
> [!INDICATION]
> Comparer les deux températures à $\theta$ avant d'évaluer la tangente hyperbolique. Pour la surface, réutiliser la température trouvée en Q9.

> [!INDICATION]
> Le nombre fourni pour l'agitation à température nulle est un carré. Avec quel nombre faut-il comparer $\gamma^2$ pour décider de la fusion ?

#### Solution

**Surface.** Avec $T_s\simeq3\times10^4\,\mathrm K$ (Q9), $\theta/T_s\simeq5{,}5\times10^5/3\times10^4\simeq2\times10^1$ : le rapport est grand devant 1, donc $\tanh(\theta/T_s)\simeq1$. Il reste l'agitation de point zéro :
$$\boxed{\gamma_s\simeq\sqrt{10^{-3}}\simeq3\times10^{-2}}.$$

Ce déplacement de l'ordre de $3\,\%$ du pas est inférieur au seuil de Lindemann. **Le réseau carboné reste solide dans la couche externe ainsi modélisée.**

**Cœur.** Pour $T_c\simeq10^7\,\mathrm K$, l'argument $\theta/T_c\simeq5{,}5\times10^{-2}$ est cette fois petit devant 1. L'approximation linéaire de la tangente hyperbolique donne
$$\gamma_c^2\simeq\gamma_0^2\frac{T_c}{\theta}\simeq2\times10^{-2}.$$

Le seuil en carré vaut $(10\,\%)^2=10^{-2}$. Ainsi **$\gamma_c\simeq0{,}13$ est de l'ordre d'un dixième du pas, au-dessus du seuil nominal : le réseau est fondu au cœur**. Comparer les carrés évite de décider à partir du seul affichage arrondi de $\gamma_c$, trop proche de $0{,}1$.

> [!METHODE]
> Préciser ce qui fond : c'est l'ordre cristallin des noyaux. La conclusion suppose les mêmes paramètres de cellule pour les deux estimations ; elle ne décrit ni une recombinaison des électrons dans le cœur ni la solidification de l'atmosphère d'hydrogène.

## Bilan

- **Lire un spectre :** une position de raie donne une différence d'énergie ; une largeur Doppler dépend d'une variance de vitesse ; un maximum de Planck donne une température. Le maximum du continu se lit sur l'ajustement de Planck, jamais sur une raie de Lyman.
- **Relier énergie et pression :** préciser le sens positif du travail, différentier à masse constante, puis équilibrer la compression gravitationnelle et la poussée électronique. Les puissances du rayon fournissent un contrôle du résultat.
- **Relier champ et agitation :** la densité uniforme donne un champ intérieur linéaire, donc un oscillateur. Son énergie étant proportionnelle à l'amplitude quadratique moyenne, la statistique des énergies devient une prédiction sur les déplacements.
- **Décider avec une approximation :** identifier d'abord le petit paramètre ($e^{-x}$, $\theta/T$ ou son inverse), puis comparer des grandeurs de même nature. En Q23, le carré du rapport de Lindemann $\gamma$ tranche mieux que $\gamma$ arrondi.
