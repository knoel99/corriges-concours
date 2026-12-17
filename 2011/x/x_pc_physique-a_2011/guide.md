# X PC — Physique A 2011 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice, et comporte 25 questions. Elle étudie des particules dont le champ extérieur induit les moments dipolaires. Les mêmes interactions permettent ensuite de rapprocher deux particules, de comprimer un gel et de faire tourner un dimère.

| Partie | Repères dans l'énoncé | Questions | Travail demandé |
|---|---|---|---|
| I — Interaction dipôle-dipôle | I.1 à I.5 | Q1 à Q5 | Développer un potentiel, calculer une force et passer au cas magnétique. |
| II — Cinétique d'agrégation entre deux particules | II.1 à II.10 | Q6 à Q15 | Établir une loi de rapprochement et la comparer à la diffusion brownienne. |
| III — Mesure de propriétés élastiques à l'échelle submicronique | III.1 à III.5 | Q16 à Q20 | Déduire un module d'Young d'un équilibre sous champ. |
| IV — Mouvement dans un champ tournant | IV.1 à IV.5 | Q21 à Q25 | Déterminer le déphasage, mesurer une viscosité et décrire le décrochage. |

Les parties II, III et IV exploitent la partie I et sont largement indépendantes entre elles. Les lois de Coulomb, de Stokes et de Fick, les bilans et l'analyse dimensionnelle fournissent plusieurs points d'entrée. Réservez du temps aux comparaisons d'échelles de Q14–Q15 et à l'étude des signes de Q21–Q25. Q1, Q7, Q12 et Q17 permettent de reprendre des résultats de cours avant de poursuivre les calculs. Cherchez chaque question, puis utilisez les indications dans l'ordre si vous bloquez.

## Partie I — Interaction dipôle-dipôle

**Rappel de cours.** Un champ électrostatique se déduit du potentiel par $\vec E=-\vec\nabla V$. Une équipotentielle est orthogonale aux lignes de champ hors des points où le champ s'annule. Un système de charges de somme nulle peut garder un moment dipolaire non nul. Dans le développement à grande distance, ce moment fixe le premier terme du potentiel si le terme monopolaire s'annule et que le moment dipolaire subsiste.

### Q1
> [!INDICATION]
> Fixez la référence du potentiel, puis utilisez la symétrie sphérique pour orienter le champ.

> [!INDICATION]
> Dans une coupe passant par la charge, distinguez les courbes où la distance à l'origine est constante des courbes tangentes au champ.

#### Solution

On pose $\vec r=\overrightarrow{OM}$, $r=\|\vec r\|$ et $\vec e_r=\vec r/r$. On note $\varepsilon_0$ la permittivité du vide et on choisit le potentiel nul à l'infini. La loi de Coulomb donne, pour $r>0$,

$$\boxed{V(M)=\frac{q}{4\pi\varepsilon_0r}}$$

$$\boxed{\vec E(M)=\frac{q}{4\pi\varepsilon_0r^2}\vec e_r}$$

Dans un plan passant par $O$, on trace des cercles concentriques pour les équipotentielles et des demi-droites issues de $O$ pour les lignes de champ. Les flèches vont de $O$ vers l'extérieur si $q>0$, et vers $O$ si $q<0$. Dans l'espace, les équipotentielles sont des sphères.

Coupe schématique pour $q>0$, avec champ radial et deux équipotentielles.

~~~text
                   ↑
             ╭─────┼─────╮
           ╱       │       ╲
          │    ╭───┼───╮    │
     ←────┼────┼───O───┼────┼────→
          │    ╰───┼───╯    │
           ╲       │       ╱
             ╰─────┼─────╯
                   ↓
~~~

> [!METHODE]
> Pour construire le schéma, placez d'abord plusieurs valeurs de $r$ sur un rayon et tracez les cercles correspondants. Ajoutez les flèches du champ sur des rayons différents. Changer le signe de la charge inverse toutes les flèches et change le signe de chaque valeur du potentiel.

### Q2
> [!INDICATION]
> Additionnez les potentiels des deux charges avec leurs distances respectives à $M$. Choisissez $\delta/r$ comme petit paramètre.

> [!INDICATION]
> Pour le tracé, comparez le déplacement tangent d'un point d'une ligne de champ aux composantes radiale et polaire de $\vec E$.

#### Solution

L'angle polaire $\theta$ se mesure depuis $+Oz$ et $\phi$ est l'azimut. Les deux charges donnent exactement

$$V(M)=\frac{q}{4\pi\varepsilon_0}\left(\frac{1}{\sqrt{r^2-2r\delta\cos\theta+\delta^2}}-\frac{1}{r}\right)$$

Au premier ordre en $\delta/r$, l'inverse de la distance à la charge positive se développe selon

$$\frac{1}{|\vec r-\delta\vec e_z|}=\frac1r+\frac{\delta\cos\theta}{r^2}+O\left(\frac{\delta^2}{r^3}\right)$$

Le terme monopolaire s'annule. Avec $p=q\delta$, il vient

$$\boxed{V(M)\simeq\frac{p\cos\theta}{4\pi\varepsilon_0r^2}}$$

Le potentiel est indépendant de $\phi$. Les dérivées radiale et polaire donnent

$$\boxed{\vec E(M)\simeq\frac{p}{4\pi\varepsilon_0r^3}\left(2\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta\right)}$$

Dans chaque demi-plan méridien, le déplacement tangent à une ligne a pour composantes $\mathrm dr$ et $r\,\mathrm d\theta$. Leur rapport est celui des composantes du champ.

$$\frac{\mathrm dr}{r\,\mathrm d\theta}=2\cot\theta$$

$$r=C\sin^2\theta$$

Pour tracer ces lignes, on choisit plusieurs constantes $C>0$. Chaque arc quitte le voisinage de l'origine du côté $+Oz$, traverse le plan équatorial à $r=C$, puis revient vers l'origine du côté $-Oz$. Le tracé est interrompu près de l'origine, où l'approximation dipolaire cesse d'être valable pour les deux charges à distance finie. Pour $p>0$, les flèches pointent vers le bas à l'équateur. Sur l'axe, le champ est dirigé selon $+\vec e_z$ des deux côtés.

~~~text
                       +z ↑
                          │
           ╭────────╮     │     ╭────────╮
         ╭─╯        ╰──╮  ↑  ╭──╯        ╰─╮
         │             ╰╴ │ ╶╯             │
         ↓                O                ↓
         │             ╭╴ │ ╶╮             │
         ╰─╮        ╭──╯  ↑  ╰──╮        ╭─╯
           ╰────────╯     │     ╰────────╯
~~~

Le calcul du champ mobilise le gradient sphérique. En position donnée, le déplacement dans la direction polaire est $r\,\mathrm d\theta$. La composante polaire de $\vec E$ est donc $-r^{-1}\partial_\theta V$.

Pour intégrer l'équation des lignes, écrivez séparément $\mathrm dr/r$ et $2\cot\theta\,\mathrm d\theta$. Une primitive de $\cot\theta$ est $\ln(\sin\theta)$ pour $0<\theta<\pi$.

> [!PIEGE]
> L'équation polaire obtenue concerne les lignes hors axe. Elle se prolonge formellement jusqu'au voisinage de l'origine, où le champ des charges séparées doit être calculé directement.

### Q3
> [!INDICATION]
> Exprimez l'énergie des deux charges dans le potentiel extérieur, puis développez la différence de potentiel au premier ordre.

> [!INDICATION]
> Cherchez une disposition de la paire où le champ produit par l'un des dipôles favorise à la fois l'orientation de l'autre et leur rapprochement.

#### Solution

Si $\vec E$ dérive d'un potentiel extérieur $V_{\rm ext}$, la somme des énergies des deux charges développée au premier ordre est $\vec p\cdot\vec\nabla V_{\rm ext}$. Ainsi,

$$\boxed{U=-\vec p\cdot\vec E}$$

L'énergie est minimale en orientation quand $\vec p$ est parallèle et de même sens que $\vec E$. Deux dipôles libres peuvent se placer bout à bout, avec leurs moments parallèles à la droite des centres et de même sens. Le pôle positif de l'un fait alors face au pôle négatif de l'autre. Dans cette disposition, le champ de l'un est parallèle au moment de l'autre et sa norme augmente lorsque la distance diminue. Le rapprochement abaisse donc l'énergie et favorise l'agrégation.

Pour un moment permanent de norme fixée dans un champ local, l'énergie est proportionnelle à l'opposé du cosinus de l'angle. Le couple qui tend à réduire cet angle s'annule à l'alignement. L'attraction concerne ensuite la translation du dipôle dans le champ non uniforme produit par l'autre.

### Q4
> [!INDICATION]
> Projetez le champ du premier dipôle dans la direction commune des deux moments.

> [!INDICATION]
> Calculez le gradient par rapport à la position du deuxième dipôle en gardant les orientations fixées. Vérifiez les facteurs géométriques du gradient sphérique.

#### Solution

Les deux moments sont dirigés selon $\vec e_z$. La droite des centres fait l'angle $\theta$ avec cet axe. En utilisant $\vec e_z=\cos\theta\,\vec e_r-\sin\theta\,\vec e_\theta$, on trouve la projection du champ du premier dipôle sur $\vec e_z$.

$$\vec E_1\cdot\vec e_z=\frac{p}{4\pi\varepsilon_0r^3}(2\cos^2\theta-\sin^2\theta)$$

L'énergie mutuelle de la paire s'obtient par $U=-p\,\vec E_1\cdot\vec e_z$.

$$\boxed{U(r,\theta)=\frac{p^2}{4\pi\varepsilon_0r^3}(1-3\cos^2\theta)}$$

Pour le dipôle en $\vec r$, on dérive $U$ à orientations fixées. Les composantes radiale et polaire du gradient donnent

$$F_r=-\frac{\partial U}{\partial r}$$

$$F_\theta=-\frac1r\frac{\partial U}{\partial\theta}$$

$$\boxed{F_r=\frac{3p^2}{4\pi\varepsilon_0r^4}(1-3\cos^2\theta)}$$

$$\boxed{F_\theta=-\frac{3p^2}{2\pi\varepsilon_0r^4}\cos\theta\sin\theta}$$

$$F_\phi=0$$

> [!METHODE]
> L'énergie mutuelle se compte une fois par paire. Pour déterminer le signe des composantes, testez les deux géométries simples. Sur l'axe, $F_r<0$ et l'attraction rapproche les centres. Dans le plan équatorial, $F_r>0$ et deux dipôles de même orientation se repoussent. Pour un angle aigu, $F_\theta<0$ et la force resserre l'angle avec le champ.

### Q5
> [!INDICATION]
> Comparez les unités du moment et du champ divisé par la perméabilité. Reliez ensuite le moment total à l'aimantation et au volume.

> [!INDICATION]
> Repérez le facteur dépendant du moment dans chacune des composantes de la force magnétique.

#### Solution

Un moment magnétique a pour unité $\mathrm{A\,m^2}$ et $B/\mu_0$ s'exprime en $\mathrm{A\,m^{-1}}$. La polarisabilité $\alpha_m$ a donc la dimension d'un volume. À champ et matériau fixés, le moment total est l'aimantation moyenne multipliée par le volume. Pour des sphères semblables, la réponse de l'aimantation au champ ne fait intervenir aucun autre rapport de longueurs dans ce modèle. On obtient ainsi la dépendance en $a^3$.

Avec la polarisabilité donnée pour une sphère très magnétisable,

$$\boxed{\vec m=\frac{4\pi a^3B_0}{\mu_0}\vec e_z}$$

La substitution de $m$ dans les expressions magnétiques de l'énoncé donne

$$\boxed{F_r=\frac{12\pi a^6B_0^2}{\mu_0r^4}(1-3\cos^2\theta)}$$

$$\boxed{F_\theta=-\frac{24\pi a^6B_0^2}{\mu_0r^4}\cos\theta\sin\theta}$$

$$F_\phi=0$$

Le facteur en $a^6$ dans la force résulte des deux moments, chacun proportionnel au volume. Le facteur en $B_0^2$ traduit de la même façon l'induction des deux moments par le même champ. Doubler $B_0$ multiplie donc la force par quatre à géométrie fixée.

## Partie II — Cinétique d’agrégation entre deux particules

**Rappel de cours.** La traînée de Stokes est linéaire en vitesse en écoulement rampant. Une vitesse soumise à cette traînée seule décroît exponentiellement. En régime forcé et suramorti, la vitesse suit le bilan instantané des forces. Pour la diffusion, la distance explorée croît comme la racine carrée du temps.

### Q6
> [!INDICATION]
> Faites l'inventaire des forces sur une sphère. Examinez séparément la gravité et l'effet d'un champ appliqué spatialement uniforme.

#### Solution

Le poids et la poussée d'Archimède se compensent puisque la masse volumique des sphères est celle du liquide. Le champ extérieur uniforme ne produit pas de force de translation sur un dipôle. Dans le modèle déterministe, il reste sur la sphère $i$ la force dipolaire de l'autre sphère et la force de frottement du fluide. Dans le référentiel du laboratoire supposé galiléen,

$$\boxed{M\frac{\mathrm d\vec v_i}{\mathrm dt}=\vec F_{{\rm mag},i}+\vec F_{{\rm visc},i}}$$

Ici $M$ désigne la masse d'une sphère et le liquide est au repos loin des particules.

La résultante de la gravité et de la poussée est proportionnelle à la différence de masses volumiques. L'hypothèse d'égalité isole ici la dynamique magnétique et visqueuse. Les fluctuations du fluide entrent en jeu dans la description brownienne de Q12 à Q15.

### Q7
> [!INDICATION]
> Dans la limite où la masse volumique du fluide n'intervient plus, formez un produit de $\eta$, $a$ et $v$ homogène à une force.

> [!INDICATION]
> Pour vérifier cette limite, comparez les effets de l'inertie du fluide et de la viscosité à l'échelle de la sphère.

#### Solution

Dans le régime où l'inertie du fluide est négligeable, les grandeurs disponibles sont $\eta$, $a$ et la norme de la vitesse relative $v$. Comme $\eta$ est homogène à $\mathrm{kg\,m^{-1}\,s^{-1}}$, le produit $\eta av$ a la dimension d'une force. Avec le préfacteur donné et un signe opposé à la vitesse, la loi de Stokes s'écrit

$$\boxed{\vec F_{\rm visc}=-6\pi\eta a\,\vec v}$$

Elle s'applique à une sphère isolée, en fluide newtonien, en régime rampant, avec adhérence du fluide à la sphère. L'estimation du nombre de Reynolds par $\mathrm{Re}=\rho_f av/\eta$ doit être très inférieure à un. Ici $\rho_f$ est la masse volumique du fluide.

> [!METHODE]
> Un petit nombre de Reynolds compare l'inertie du fluide à sa viscosité. Pour négliger aussi l'inertie propre de la particule dans son équation du mouvement, comparez des temps, comme en Q8. La loi de la sphère isolée suppose en plus que l'écoulement soit peu perturbé par la sphère voisine.

### Q8
> [!INDICATION]
> Placez les deux centres sur l'axe du champ et projetez le bilan des forces sur cet axe.

> [!INDICATION]
> Estimez le temps qu'il faut à une vitesse initiale pour décroître sous l'effet de la seule traînée. Comparez-le au temps sur lequel l'attraction évolue.

#### Solution

On repère les centres par $z_1<z_2$ et on note $r=z_2-z_1$. Sur l'axe, la force est attractive. L'équilibre instantané des forces sur la sphère supérieure donne

$$\boxed{6\pi\eta a\,\dot z_2=-\frac{24\pi a^6B_0^2}{\mu_0r^4}}$$

Sur la sphère inférieure, le membre de droite change de signe. L'équation avec inertie a pour temps de relaxation celui de la décroissance libre de la vitesse sous l'effet du frottement. En notant $\rho_p$ la masse volumique des sphères,

$$\tau_v=\frac{M}{6\pi\eta a}$$

$$\boxed{\tau_v=\frac{2\rho_p a^2}{9\eta}}$$

Il faut se placer après le transitoire initial et avoir $\tau_v$ très inférieur au temps local de variation de la force magnétique. Puisque la force varie comme $r^{-4}$, ce temps vaut $r/(4|\dot r|)$.

Pour faire apparaître $\tau_v$, considérez l'expérience fictive qui coupe la force magnétique alors que la sphère a une vitesse $v(0)$.

$$v(t)=v(0)\exp(-t/\tau_v)$$

Lorsque la force varie assez lentement sur ce temps, la vitesse relaxe vers sa valeur imposée par le bilan visqueux. Comme le rapprochement s'accélère fortement, la comparaison des temps doit rester valable au cours de la trajectoire.

### Q9
> [!INDICATION]
> Écrivez l'évolution de la distance entre centres à partir des vitesses des deux sphères.

> [!INDICATION]
> Multipliez l'équation obtenue par la puissance de $r$ qui permet de reconnaître la dérivée d'une seule fonction de $r$.

#### Solution

Les deux sphères se déplacent en sens opposés avec des vitesses de même norme. En soustrayant leurs vitesses, on obtient

$$\dot r=-\frac{8a^5B_0^2}{\mu_0\eta r^4}$$

On sépare les variables et on intègre entre $r_0$ et $r(t)$.

$$\int_{r_0}^{r(t)}s^4\,\mathrm ds=-\frac{8a^5B_0^2}{\mu_0\eta}\int_0^t\mathrm du$$

$$\boxed{1-\frac{r(t)^5}{r_0^5}=\frac{t}{\tau_b}}$$

$$\boxed{\tau_b=\frac{\mu_0\eta}{40B_0^2}\left(\frac{r_0}{a}\right)^5}$$

Pour $a=1\,\mathrm{\mu m}$, $r_0=10\,\mathrm{\mu m}$ et $B_0=10\,\mathrm{mT}$,

$$\boxed{\tau_b\simeq 3\times10^{-2}\,\mathrm s}$$

Dans ce modèle, le contact a lieu à $r=2a$, au temps $\tau_b[1-(2a/r_0)^5]$, très proche de $\tau_b$ lorsque $r_0\gg a$.

> [!PIEGE]
> La loi de Stokes porte sur la vitesse de chaque sphère dans le liquide. La diminution de distance inclut le déplacement des deux centres. Une sphère immobilisée conduirait à un temps de rapprochement double dans ce même modèle.

Le terme $(2a/r_0)^5$ corrige la borne de contact dans l'intégration. L'application de la force dipolaire ponctuelle et de la traînée isolée devient moins précise près du contact. Pour $r_0\gg a$, l'essentiel de la durée intégrée est accumulé aux grandes séparations, où la vitesse est la plus faible.

### Q10
> [!INDICATION]
> Évaluez le volume disponible par particule et déduisez-en une longueur typique avant de reprendre le résultat de Q9.

#### Solution

Le volume par particule est $1/n$ et la distance typique entre voisines est de l'ordre de sa racine cubique.

$$\boxed{r_0\sim n^{-1/3}}$$

En évaluant le temps du modèle à deux sphères à cette distance, on obtient

$$\boxed{\tau\sim\frac{\mu_0\eta}{40B_0^2a^5}\,n^{-5/3}}$$

Le coefficient $1/40$ provient de la paire axiale. Le passage de $r_0$ à $n$ fixe la loi d'échelle de la suspension.

La loi de puissance rend le temps très sensible à la dilution. Une distance moyenne multipliée par deux correspond à une concentration divisée par huit. Dans le modèle magnétique, cela multiplie le temps d'approche par $2^5$.

### Q11
> [!INDICATION]
> Dans la force obtenue en Q5, repérez l'effet d'une variation du rayon, puis celui d'une variation de la distance entre centres.

#### Solution

À champ donné, $m$ décroît comme $a^3$ quand on réduit le rayon. La force dipolaire est d'ordre $a^6B_0^2/(\mu_0r^4)$. La dilution augmente la distance typique $r$ et réduit encore la force.

L'énergie d'interaction, d'ordre $a^6B_0^2/(\mu_0r^3)$, devient alors petite devant l'énergie thermique $kT$.

À séparation fixée, diviser le rayon par deux divise la force dipolaire par $2^6$. Pour un rayon fixé, doubler la séparation divise la force par $2^4$. Ces estimations restent valables pour une géométrie relative comparable. Le rapport entre énergie magnétique et énergie thermique est le critère qui permettra de caractériser la dilution pertinente.

### Q12
> [!INDICATION]
> Exprimez le flux en fonction du gradient de concentration. Appliquez un bilan sur un volume fixe en orientant sa surface vers l'extérieur.

> [!INDICATION]
> Utilisez le théorème de la divergence pour obtenir une relation locale. L'unité de $D$ se lit en comparant dérivée temporelle et laplacien.

#### Solution

On note $c(\vec r,t)$ la concentration en nombre et $\vec j$ le flux de particules. La loi de Fick s'écrit

$$\boxed{\vec j=-D\vec\nabla c}$$

Pour un volume fixe $\mathcal V$ de frontière $\partial\mathcal V$, en l'absence de source, le débit sortant est compté avec la normale extérieure $\vec n$.

$$\frac{\mathrm d}{\mathrm dt}\int_{\mathcal V}c\,\mathrm dV=-\int_{\partial\mathcal V}\vec j\cdot\vec n\,\mathrm dS$$

Le théorème de la divergence et le caractère arbitraire de $\mathcal V$ donnent la conservation locale.

$$\partial_t c+\vec\nabla\cdot\vec j=0$$

Pour $D$ uniforme, on trouve

$$\boxed{\partial_t c=D\,\Delta c}$$

Puisque $\Delta c$ est homogène à une concentration divisée par une longueur au carré, $D$ s'exprime en $\mathrm{m^2\,s^{-1}}$. Avec la relation d'Einstein,

$$D=\frac{kT}{6\pi\eta a}$$

$$\boxed{D\simeq 2{,}2\times10^{-13}\,\mathrm{m^2\,s^{-1}}}$$

> [!PIEGE]
> Le flux est orienté vers les faibles concentrations. Le signe négatif dans la loi de Fick rend donc la diffusion homogénéisante. Au voisinage d'un maximum local lisse, le laplacien est négatif ou nul et la concentration y diminue ou reste momentanément constante.

Le produit $kT$ a l'unité d'une énergie. Le dénominateur $6\pi\eta a$ est le coefficient de traînée, dont l'unité est $\mathrm{kg\,s^{-1}}$. Leur rapport donne bien l'unité d'une longueur au carré divisée par un temps.

### Q13
> [!INDICATION]
> Estimez les deux membres de l'équation de diffusion avec une même échelle de variation de concentration. Comptez les dérivées spatiales.

#### Solution

Pour une variation typique $\Delta c_{\rm typ}$ de concentration, les deux membres de l'équation de diffusion sont respectivement d'ordre $\Delta c_{\rm typ}/\tau_d$ et $D\Delta c_{\rm typ}/r_0^2$. On en déduit

$$\boxed{\tau_d\sim\frac{r_0^2}{D}}$$

Il s'agit du temps caractéristique pour que le déplacement quadratique moyen d'une particule soit d'ordre $r_0^2$. Pour une diffusion libre en trois dimensions, $\langle|\Delta\vec r|^2\rangle=6Dt$, ce qui donne la même échelle.

Chaque direction cartésienne contribue à hauteur de $2Dt$ au déplacement quadratique moyen en diffusion libre. Pour suivre la séparation de deux particules browniennes indépendantes, leurs déplacements relatifs feraient intervenir $2D$. La consigne d'ordre de grandeur permet de conserver $D$ comme échelle.

### Q14
> [!INDICATION]
> Comparez la variation des temps diffusif et magnétique avec la séparation. Demandez-vous lequel contrôle la première approche dans une suspension diluée.

> [!INDICATION]
> Introduisez une séparation de capture. Utilisez-la comme condition initiale de la phase dirigée et arrêtez cette phase au contact.

#### Solution

À grande distance, le temps caractéristique de rapprochement par attraction croît comme $r^5$, tandis que celui de diffusion croît comme $r^2$. Lorsque la séparation initiale $r_0$ est grande devant la distance de capture $r_c$, atteinte quand les deux échelles deviennent comparables dans une configuration attractive, l'approche est d'abord brownienne. À plus faible séparation, la force croît rapidement et entraîne un rapprochement dirigé. Le terme « balistique » désigne ici cette phase déterministe et sa vitesse suit le bilan suramorti de Q8.

On trace un chemin irrégulier aux changements de direction fréquents, puis un dernier tronçon orienté vers la voisine dans la zone d'attraction. L'échelle de durée de l'approche diffusive est $\tau_d\sim r_0^2/D$ pour $r_c\ll r_0$. Si l'on prend ensuite une entrée axiale à $r_c$, la durée jusqu'au contact dans le modèle de Q9 est

$$\boxed{\tau_{\rm capture}=\frac{\mu_0\eta}{40B_0^2a^5}\left(r_c^5-(2a)^5\right)}$$

Pour $r_c\gg 2a$, la durée dirigée est donc d'ordre $\tau_b(r_c)$. À la transition, cette durée est du même ordre que $r_c^2/D$. Dans une suspension diluée, la durée diffusive à l'échelle $r_0$ est beaucoup plus grande. Si l'attraction domine dès $r_0$, la phase dirigée commence à cette séparation et dure environ $\tau_b(r_0)$.

~~~text
            ╭──╮
     départ ●  ╰─╮   ╭──╮
            ╭────╯   ╰─╮╰─●────────→● voisine
            ╰──────────╯  entrée en capture
~~~

> [!METHODE]
> Sur un même graphique en fonction de la séparation, comparez une loi en $r^2$ et une loi en $r^5$. Leur intersection situe l'entrée dans une zone où l'attraction peut l'emporter. La forme réelle de cette zone dépend de l'angle avec le champ. Le dernier tronçon du schéma représente une capture dans une direction attractive.

Le temps diffusif est un temps d'exploration de la distance à une voisine typique. Un calcul de premier passage nécessiterait de préciser la géométrie de capture et les conditions aux limites.

### Q15
> [!INDICATION]
> Définissez la transition en comparant les deux temps à la séparation moyenne d'une même suspension.

> [!INDICATION]
> Insérez la relation d'Einstein dans le temps diffusif, puis utilisez le volume moyen par particule pour changer de variable.

#### Solution

Le croisement des temps se fait à une même séparation, notée $r^\ast$. En conservant les lois d'échelle des deux durées, la condition $\tau_b\sim\tau_d$ s'écrit

$$\frac{\mu_0\eta(r^\ast)^5}{a^5B_0^2}\sim\frac{\eta a(r^\ast)^2}{kT}$$

$$\boxed{r^\ast\sim\left(\frac{a^6B_0^2}{\mu_0kT}\right)^{1/3}}$$

$$\boxed{n^\ast\sim\frac{\mu_0 kT}{a^6 B_0^2}}$$

Pour $n\ll n^\ast$, le rapprochement commence en régime diffusif. Pour $n\gg n^\ast$, il peut être dirigé dès la distance interparticulaire typique. Avec $a=1\,\mathrm{\mu m}$, $B_0=10\,\mathrm{mT}$ et $T=300\,\mathrm K$, l'évaluation d'échelle donne

$$\boxed{n^\ast\sim 5\times10^{13}\,\mathrm{m^{-3}}}$$

$$\boxed{r^\ast\sim 3\times10^{-5}\,\mathrm m}$$

Cette distance est de l'ordre de quelques dizaines de micromètres et dépasse largement le diamètre $2a=2\,\mathrm{\mu m}$.

On peut aussi construire le seuil en comparant l'énergie dipolaire typique à $kT$. Le rapport des deux temps du raisonnement d'échelle est inversement proportionnel au rapport de ces énergies.

Si l'on fixe par convention $\tau_d(r)=r^2/D$ et si l'on conserve tous les coefficients du modèle axial et de la relation d'Einstein, l'égalité des temps conduit à

$$n^\ast_{\rm conv}=\frac{\mu_0kT}{240\pi a^6B_0^2}$$

$$n^\ast_{\rm conv}\simeq 6{,}9\times10^{10}\,\mathrm{m^{-3}}$$

$$r^\ast_{\rm conv}\simeq 2{,}4\times10^{-4}\,\mathrm m$$

Cette valeur illustre l'effet cumulé des coefficients sur une estimation du seuil. Le temps de rencontre diffusif, le lien géométrique entre $n$ et la séparation et les orientations de capture ont ici une définition conventionnelle. La réponse d'ordre de grandeur de l'énoncé correspond au bilan d'échelles donné plus haut.

## Partie III — Mesure de propriétés élastiques à l’échelle submicronique

**Rappel de cours.** La contrainte de compression est une force rapportée à une aire. La déformation est une variation relative de longueur. En élasticité linéaire uniaxiale, leur rapport donne le module d'Young. L'expérience fournit la relation entre effort magnétique et déformation de la lamelle.

### Q16
> [!INDICATION]
> Calculez la distance centre à centre à partir des deux demi-hauteurs et de l'épaisseur de la lamelle. Utilisez ensuite la force du cas axial.

#### Solution

Entre les deux centres se trouvent deux demi-hauteurs de cylindre et la lamelle. La distance entre centres vaut $d=h+\delta$. Les moments sont coaxiaux et de même sens. Avec le modèle dipolaire imposé, la force sur le cylindre supérieur vaut

$$\boxed{\vec F_{\rm mag}=-\frac{24\pi a^6B_0^2}{\mu_0(h+\delta)^4}\vec e_z}$$

La force sur le cylindre inférieur est opposée.

> [!METHODE]
> La loi magnétique est écrite entre centres. La lamelle fixe seulement l'écart entre les faces. Dans le calcul de la force, l'épaisseur $\delta$ s'ajoute à $h$ avant d'élever la distance à la puissance quatre. Le sujet applique aux cylindres le modèle de moments ponctuels de la partie I.

### Q17
> [!INDICATION]
> Divisez la force donnée par l'aire du disque et identifiez les deux grandeurs que relie le coefficient $Y$.

#### Solution

La contrainte normale moyenne de compression vaut $\sigma=F_c/(\pi R^2)$. Le module d'Young $Y$ est le rapport de la contrainte normale à la déformation relative axiale dans le régime élastique linéaire.

$$\boxed{Y=\frac{\sigma}{\epsilon}}$$

La déformation $\epsilon$ est sans dimension. **Le module d'Young s'exprime en pascals**, c'est-à-dire en newtons par mètre carré.

Pour une même déformation, un matériau de module deux fois plus grand demande deux fois plus de contrainte. Si la force est fixée, la déformation dépend de la section par l'intermédiaire de la contrainte moyenne.

### Q18
> [!INDICATION]
> À l'équilibre, comparez les modules des deux forces qui agissent selon l'axe des cylindres.

> [!INDICATION]
> Exprimez la compression à l'aide des distances mesurées à champ nul et sous champ. Pour une série de mesures, regroupez les grandeurs mesurables d'un même côté de la relation.

#### Solution

À l'équilibre, la répulsion de la lame comprimée compense l'attraction magnétique. Avec $R=a$,

$$\pi a^2 Y\epsilon=\frac{24\pi a^6B_0^2}{\mu_0d^4}$$

La mesure à champ nul donne $d_0=h+\delta_0$. Une mesure à champ non nul donne alors $\epsilon=(d_0-d)/\delta_0$, puis

$$\boxed{Y=\frac{24 B_0^2}{\mu_0\epsilon}\left(\frac{a}{d}\right)^4}$$

Pour exploiter plusieurs mesures, on trace $\epsilon d^4$ en fonction de $B_0^2$. La loi prévoit une droite passant par l'origine, de pente $24a^4/(\mu_0Y)$.

> [!METHODE]
> La distance $d$ apparaît dans la déformation et dans la force magnétique. Il est possible de former directement, pour chaque mesure de $d$, l'ordonnée $d^4(d_0-d)/\delta_0$. Sa proportionnalité à $B_0^2$ représente à la fois un moyen d'estimer $Y$ et un contrôle du modèle sur la plage de champs étudiée.

### Q19
> [!INDICATION]
> Calculez la déformation relative avec les deux épaisseurs. Réécrivez la distance centre à centre en factorisant le rayon.

> [!INDICATION]
> Identifiez le petit rapport géométrique à négliger et séparez les données chiffrées du coefficient géométrique fourni seulement en ordre de grandeur.

#### Solution

La déformation relative mesurée se calcule par le rapport $(100-80)/100$.

$$\epsilon=0{,}20$$

Le modèle à distance finie donne

$$Y=\frac{24B_0^2}{\mu_0\epsilon\,(\beta+\delta/a)^4}$$

Comme $\delta\ll a$ et $h=\beta a$, on a $d\simeq\beta a$. L'estimation du module est donc

$$Y\simeq\frac{24B_0^2}{\mu_0\epsilon\,\beta^4}$$

Pour $B_0=10\,\mathrm{mT}$, la pression caractéristique $B_0^2/\mu_0$ vaut environ $80\,\mathrm{Pa}$.

$$\boxed{Y\simeq 9{,}5\times10^3\,\beta^{-4}\,\mathrm{Pa}}$$

Pour $\beta=1$, cela correspond à environ $10^4\,\mathrm{Pa}$. La valeur numérique dépend de $\beta$, dont le sujet indique seulement l'ordre de grandeur.

La minceur de la couche permet d'utiliser la hauteur du cylindre comme distance au premier ordre. L'estimation reste sensible au choix de $\beta$, qui intervient à la puissance quatre. Ainsi le passage de $\beta=1$ à $\beta=2$ divise la valeur issue de la couche mince par seize. La géométrie chiffrée serait nécessaire pour resserrer l'estimation.

### Q20
> [!INDICATION]
> Comparez la sensibilité de deux localisations individuelles et celle d'un ajustement qui exploite des points répartis autour de chaque contour.

#### Solution

Chaque point du contour apporte une contrainte sur le centre et le rayon du cercle. Des points répartis autour de la sphère contraignent le centre dans les deux directions de l'image. L'ajustement sur l'ensemble du profil atténue les erreurs aléatoires de détection et l'effet de la pixellisation. La mesure entre deux points concentre l'incertitude sur deux localisations isolées, souvent dans la région où les contours sont les plus rapprochés. **L'ajustement rend la distance entre centres plus précise**, sous réserve des biais systématiques de l'image.

Un décalage aléatoire vers l'extérieur sur un côté du cercle peut être compensé par les mesures faites sur le reste du profil. Pour des erreurs du même ordre et peu corrélées, l'ajustement exploite en moyenne davantage d'information quand le nombre de points répartis sur le contour augmente. Un biais commun à une portion du profil ou à la calibration de l'image peut persister.

## Partie IV — Mouvement dans un champ tournant

**Rappel de cours.** Le couple projeté sur un axe est l'opposé de la dérivée de l'énergie par rapport à l'angle orienté autour de cet axe. Un minimum d'énergie donne un équilibre stable dans le champ fixe. Dans le champ tournant, le retard entre les deux directions sert de variable pour étudier les états à vitesse angulaire constante.

### Q21
> [!INDICATION]
> Reprenez l'énergie mutuelle de deux moments parallèles, avec l'angle entre le champ et la droite des centres. Déterminez la distance des centres.

> [!INDICATION]
> Repérez comment évolue $\varphi$ si le dimère tourne vers le champ. Pour la stabilité, classez les extrema d'énergie sur une période du couple.

#### Solution

Les deux moments $\vec m$ sont parallèles au champ extérieur. En notant $\theta_B$ l'angle orienté de $Oz$ vers le champ autour de $+\vec e_y$, on prend $\varphi=\theta_B-\theta$, conformément au signe du couple donné dans l'énoncé. Les centres sont distants de $2a$. L'énergie d'interaction dépendant de l'orientation de l'axe vaut

$$\boxed{E_B=C(1-3\cos^2\varphi)}$$

$$C=\frac{\mu_0m^2}{4\pi(2a)^3}$$

L'énergie due au seul champ appliqué est constante lors d'une rotation du dimère, puisque les deux moments restent parallèles à ce champ et de norme fixe. Le couple projeté sur $\vec e_y$ vaut

$$\Gamma_B=\frac{\mathrm dE_B}{\mathrm d\varphi}$$

$$\boxed{\Gamma_B=\Gamma_0\sin(2\varphi)}$$

$$\Gamma_0=3C$$

$$\Gamma_0=\frac{3\pi a^3B_0^2}{2\mu_0}$$

La courbe est une sinusoïde de période $\pi$. Sur une période, elle passe par les points suivants.

| $\varphi$ | $0$ | $\pi/4$ | $\pi/2$ | $3\pi/4$ | $\pi$ |
|---|---:|---:|---:|---:|---:|
| $\Gamma_B/\Gamma_0$ | $0$ | $1$ | $0$ | $-1$ | $0$ |

~~~text
 ΓB/Γ0
   1 │         ╭─╮
     │     ╭───╯ ╰───╮
     │  ╭──╯         ╰──╮
   0 ●──╯───────────────╰─●───────────────────╭─●──→ ϕ
     │                    ╰──╮             ╭──╯
     │                       ╰───╮     ╭───╯
  −1 │                           ╰─────╯
     0         π/4       π/2       3π/4         π
~~~

Les positions alignées, $\varphi=0\pmod{\pi}$, sont stables, car ce sont des minima d'énergie. Les positions perpendiculaires, $\varphi=\pi/2\pmod{\pi}$, sont instables, car ce sont des maxima.

Pour retrouver le signe à partir du travail virtuel, tenez le champ fixe et faites varier $\theta$. Alors $\mathrm d\varphi=-\mathrm d\theta$ et $\Gamma_B=-\partial E_B/\partial\theta$. Près de $\varphi=0$, le couple est positif si le champ est en avance. Il entraîne le dimère dans le sens qui réduit ce retard. L'énergie et le couple se répètent après un demi-tour, car une rotation de $\pi$ permute les deux sphères identiques.

### Q22
> [!INDICATION]
> Exprimez la vitesse d'un centre situé à distance $a$ de l'axe de rotation, puis estimez le moment de sa traînée.

#### Solution

Chaque centre est à distance $a$ du milieu du dimère. Il se déplace à la vitesse de norme $a|\dot\theta|$. La traînée est d'ordre $\eta a^2|\dot\theta|$. Son bras de levier est $a$, et les deux moments s'ajoutent dans le sens opposé à la rotation. Ainsi,

$$\boxed{\vec\Gamma_v\sim-\eta a^3\dot\theta\,\vec e_y}$$

La rotation propre des sphères et leurs interactions hydrodynamiques peuvent modifier le préfacteur. On prend le coefficient égal à un comme demandé.

Les vitesses des centres sont opposées et leurs vecteurs position par rapport au milieu le sont aussi. Les deux produits vectoriels du bras de levier avec la force de frottement ont donc le même sens. La puissance du couple visqueux est négative, proportionnelle à $-\eta a^3\dot\theta^2$.

### Q23
> [!INDICATION]
> Écrivez l'angle du champ et l'angle du dimère dans la même convention, puis exprimez leur différence.

> [!INDICATION]
> Appliquez le théorème du moment cinétique. Identifiez le temps de relaxation qui autorise éventuellement un bilan instantané des couples.

#### Solution

Le champ fait l'angle orienté $\omega t$ avec $Oz$. Le retard est donc $\varphi=\omega t-\theta$. Si $J$ est le moment d'inertie du dimère autour de l'axe de rotation, le théorème du moment cinétique donne

$$\boxed{J\ddot\theta+\eta a^3\dot\theta=\Gamma_0\sin\bigl(2(\omega t-\theta)\bigr)}$$

Dans le régime suramorti, le temps de relaxation $J/(\eta a^3)$ est très court devant les temps de l'évolution angulaire. Comme $J$ est d'ordre $\rho_p a^5$, il s'agit d'un temps d'ordre $\rho_p a^2/\eta$. L'équation se réduit alors à

$$\boxed{\dot\theta=\frac{\Gamma_0}{\eta a^3}\sin\bigl(2(\omega t-\theta)\bigr)}$$

La condition initiale est $\theta(0)=0$.

Dans le modèle suramorti, on peut directement étudier le retard. Sa dérivée est la différence entre la pulsation imposée et la vitesse angulaire instantanée du dimère.

$$\dot\varphi=\omega-\frac{\Gamma_0}{\eta a^3}\sin(2\varphi)$$

L'alignement initial impose $\varphi(0)=0$. À cet instant le couple magnétique est nul, puis le champ prend de l'avance et met le dimère en rotation.

### Q24
> [!INDICATION]
> Déduisez la vitesse angulaire du dimère de la condition de retard constant. Écrivez l'équilibre des couples correspondant.

> [!INDICATION]
> Pour sélectionner la branche accessible, examinez si une petite augmentation du retard augmente ou diminue la vitesse du dimère.

#### Solution

Un retard stationnaire $\varphi_s$ correspond à $\dot\theta=\omega$. Le couple visqueux compense alors le couple magnétique.

$$\sin(2\varphi_s)=\frac{\eta a^3\omega}{\Gamma_0}$$

Pour $\omega>0$ et en deçà du seuil, l'évolution suramortie depuis l'alignement initial sélectionne le retard $0<\varphi_s<\pi/4$. On obtient

$$\boxed{\varphi_s=\frac12\arcsin\left(\frac{2\mu_0\eta\omega}{3\pi B_0^2}\right)}$$

Pour une pulsation non nulle et un champ connus, on mesure le retard stationnaire et on en déduit la viscosité.

$$\boxed{\eta=\frac{3\pi B_0^2}{2\mu_0\omega}\sin(2\varphi_s)}$$

Pour $0<\omega<\omega^\ast$, la seconde solution sur la période positive est $\pi/2-\varphi_s$. Au voisinage du retard stable, un petit écart $u$ suit, dans l'approximation linéaire,

$$\dot u=-\frac{2\Gamma_0}{\eta a^3}\cos(2\varphi_s)\,u$$

La décroissance de $u$ sélectionne le retard inférieur à $\pi/4$. L'autre retard donne un coefficient de signe opposé devant $u$. Cette lecture du signe est également utile si l'on mesure le retard pendant que la rotation se met en place.

### Q25
> [!INDICATION]
> Utilisez l'amplitude du couple magnétique pour déterminer la plus grande vitesse de rotation que le dimère peut suivre à retard constant.

> [!INDICATION]
> Étudiez l'équation du retard au-delà du seuil, puis reportez le signe de la vitesse du dimère pendant une période angulaire du couple.

#### Solution

La valeur maximale du couple magnétique fixe la pulsation de décrochage.

$$\boxed{\omega^\ast=\frac{\Gamma_0}{\eta a^3}}$$

$$\boxed{\omega^\ast=\frac{3\pi B_0^2}{2\mu_0\eta}}$$

Une solution à retard constant existe pour $|\omega|\leq\omega^\ast$. La pulsation $\omega^\ast$ s'exprime en radians par seconde et la fréquence correspondante en hertz vaut $\omega^\ast/(2\pi)$. Pour $0<\omega<\omega^\ast$, la branche de Q24 est stable, car une augmentation du retard accroît le couple moteur et réduit ensuite le retard. L'autre branche est instable. Au seuil positif, les branches se rejoignent à $\varphi_s=\pi/4$. Dans le modèle suramorti, ce point fixe est attractif par la gauche et répulsif par la droite. L'alignement initial mène à une approche asymptotique par la gauche.

Au-dessus du seuil et en régime suramorti,

$$\dot\varphi=\omega-\omega^\ast\sin(2\varphi)$$

La dérivée est toujours positive. Le champ gagne un demi-tour sur le dimère à chaque passage du retard d'un multiple de $\pi$ au suivant. Pour tracer $\theta(t)$, on part de $\theta(0)=0$ avec une tangente horizontale.

La courbe monte pendant la première moitié de la période angulaire du retard, jusqu'à $\varphi=\pi/2$. Elle descend pendant la seconde moitié, jusqu'à $\varphi=\pi$. Les tangentes sont horizontales à ces deux extrémités.

Le motif se répète à des angles croissants. En effet, à phases séparées de $\pi/2$, les vitesses du dimère ont des sens opposés et des normes égales, tandis que le retard avance moins vite pendant la montée. Le dimère avance donc davantage pendant la montée qu'il ne recule pendant la descente.

~~~text
     θ
     ↑                                  ╭──╮
     │                              ╭───╯  ╰─╮
     │                         ╭────╯        ╰─╴
     │            ╭──╮       ╭─╯
     │       ╭────╯  ╰─╮   ╭─╯
     │   ╭───╯         ╰───╯
     ●───╯──────────────────────────────────────→ t
~~~

Une représentation du second membre de l'équation de $\dot\varphi$ illustre le seuil. En dessous, il coupe deux fois l'axe horizontal sur une période angulaire. Au seuil positif, il touche l'axe en $\pi/4$ et reste positif de part et d'autre. Au-dessus du seuil, il est strictement positif. Les retards augmentent alors par glissements successifs. Les angles étant déroulés dans le tracé de $\theta(t)$, la montée cumulée est visible d'un motif au suivant.

**Période des glissements.** Dans le régime suramorti au-dessus du seuil positif, le temps $T_g$ d'un gain de $\pi$ du retard est l'intégrale sur une période du couple.

$$T_g=\int_{-\pi/2}^{\pi/2}\frac{\mathrm d\varphi}{\omega-\omega^\ast\sin(2\varphi)}$$

Le changement de variable $u=\tan\varphi$ transforme le dénominateur en un polynôme du second degré.

$$T_g=\int_{-\infty}^{+\infty}\frac{\mathrm du}{\omega(1+u^2)-2\omega^\ast u}$$

En complétant le carré et en intégrant par une arctangente, on trouve

$$T_g=\frac{\pi}{\sqrt{\omega^2-(\omega^\ast)^2}}$$

Comme le champ avance de $\omega T_g$ pendant que le retard croît de $\pi$, le dimère avance en moyenne par cycle.

$$\theta(t+T_g)-\theta(t)=\omega T_g-\pi$$

Ce déplacement est positif. La vitesse moyenne est inférieure à celle du champ et peut s'écrire

$$\langle\dot\theta\rangle=\omega-\sqrt{\omega^2-(\omega^\ast)^2}$$

## Bilan

- En électrostatique, développez le potentiel avant de calculer le champ. En coordonnées sphériques, repérez les facteurs géométriques des dérivées. Les signes de la force sur l'axe et dans le plan équatorial permettent un contrôle rapide.
- En mécanique visqueuse, distinguez la vitesse d'un objet de la vitesse d'évolution d'une distance. Identifiez le temps de relaxation avant de passer au bilan suramorti.
- Pour comparer diffusion et attraction dipolaire, utilisez la même distance dans les deux temps caractéristiques. L'attraction l'emporte d'autant plus facilement que les particules sont proches ou fortement aimantées.
- Pour une mesure mécanique, écrivez l'équilibre des forces ou des couples avec la géométrie mesurée. La compression sous champ donne un module d'Young. Le retard sous champ tournant donne une viscosité.
- Pour étudier la synchronisation, utilisez le retard comme variable et examinez le signe du second membre de son équation. La pente aux points fixes renseigne sur la stabilité. La disparition des points fixes décrit le décrochage.

Si une étape vous a bloqué, revoyez le gradient sphérique pour Q2–Q4, les bilans locaux de particules pour Q12, les échelles de temps pour Q13–Q15, puis les équations différentielles du premier ordre et la stabilité pour Q23–Q25.
