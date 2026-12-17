# X-ENS MP — Physique 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Effet du champ gravitationnel terrestre sur le mouvement d’un gyroscope en orbite.** Cette composition de quatre heures, sans calculatrice, étudie les deux précessions mesurées par Gravity Probe B. Le modèle proposé transpose les équations de Maxwell aux courants de masse. Il vise les ordres de grandeur. Les applications numériques sont arrondies à un chiffre significatif.

- **Q1 à Q13 · I.1 à I.13** — Champs, forces et couple sur un gyroscope.
- **Q14 à Q18 · II.1 à II.5** — Effet géodétique dû à la révolution du satellite.
- **Q19 à Q26 · III.1 à III.8** — Effet Lense-Thirring dû à la rotation de la Terre.
- **Q27 à Q34 · IV.1 à IV.8** — Champ du gyroscope et précision de la mesure.

**Comment aborder les 34 questions.** Les premiers calculs de symétrie et de flux sont classiques. La difficulté augmente lorsqu’il faut orienter une précession, puis moyenner un couple dont la direction change au cours de l’orbite. La partie IV peut se traiter indépendamment, en reprenant la mesure fournie en III.7 pour la dernière question.

On peut consacrer 70 minutes à la partie I, 40 à la partie II, 65 à la partie III et 50 à la partie IV. Il reste alors 15 minutes pour contrôler les schémas et les applications numériques. Les questions sur les sources ponctuelles, la vitesse orbitale, le courant électronique et la cinématique de rotation offrent autant de points de départ en cas de blocage.

**Pour travailler le sujet**, commencer chaque partie sur une feuille avec les axes choisis. Après une première tentative, lire une indication et reprendre le calcul. Dans les parties II et III, réserver deux lignes distinctes au champ et au vecteur de précession permet de suivre à la fois le signe et le facteur numérique.

## I. Une théorie du gravitomagnétisme

La partie commence par une identification des constantes, puis met le modèle à l’épreuve sur deux géométries, le fil et la spire. **Rappel de cours.** Le flux à travers une surface fermée s’obtient en intégrant la divergence dans le volume. La circulation le long d’un contour orienté est égale au flux du rotationnel à travers une surface orientée qui s’appuie sur ce contour.

### Q1

> [!INDICATION]
> Choisir un vecteur unitaire orienté de la source vers le point d’observation. Dans quel sens une masse attire-t-elle une masse d’essai ?

#### Solution

**I.1 — Champs d’une source ponctuelle**

Posons $\vec r=\overrightarrow{OM}$, de norme $r>0$, et $\vec e_r=\vec r/r$. Les lois de Coulomb et de Newton donnent respectivement

$$\boxed{\vec E(M)=\frac{q}{4\pi\varepsilon_0 r^2}\,\vec e_r}$$

$$\boxed{\vec g(M)=-\frac{Gm}{r^2}\,\vec e_r}$$

Le champ gravitationnel pointe vers la masse qui le crée.

Le champ s’obtient en divisant la force par la charge ou par la masse de la particule d’essai. La masse $m$ qui subsiste ici est celle de la source en $O$.

### Q2

> [!INDICATION]
> Comparer les coefficients des deux lois en $1/r^2$ avant de passer à une distribution continue.

> [!INDICATION]
> Partir de Maxwell-Gauss en électrostatique, puis intégrer la relation locale sur le volume délimité par la surface de Gauss.

#### Solution

**I.2 — Équation locale et théorème de Gauss**

Par superposition, le passage d’une source ponctuelle à une densité conserve la correspondance entre les coefficients de Q1. Dans la loi électrostatique $\nabla\cdot\vec E=\rho_e/\varepsilon_0$, on remplace $\rho_e$ par $\rho$ et $1/(4\pi\varepsilon_0)$ par $-G$. On obtient

$$\nabla\cdot\vec g=-4\pi G\rho$$

En écrivant cette loi sous la forme demandée, il vient

$$\boxed{\nabla\cdot\vec g=\frac{\rho}{\varepsilon_g}}$$

$$\boxed{\varepsilon_g=-\frac{1}{4\pi G}}$$

Sur un volume $\mathcal V$ de frontière $\mathcal S$ orientée vers l’extérieur, le théorème de la divergence donne

$$\oiint_{\mathcal S}\vec g\cdot\mathrm d\vec S=\iiint_{\mathcal V}\nabla\cdot\vec g\,\mathrm d\tau$$

En notant $M_{\rm int}$ la masse contenue dans $\mathcal V$, on retrouve le **théorème de Gauss gravitationnel**,

$$\boxed{\oiint_{\mathcal S}\vec g\cdot\mathrm d\vec S=-4\pi G M_{\rm int}}$$

> [!METHODE]
> Sur une sphère centrée sur une masse ponctuelle, la normale sortante est opposée au champ. Le produit de l’aire de la sphère par la composante radiale redonne le flux négatif, indépendamment du rayon.

### Q3

> [!INDICATION]
> Comparer les dimensions d’un rotationnel et d’une dérivée temporelle à l’aide de la première équation de couplage.

#### Solution

**I.3 — Dimension du champ gravitomagnétique**

Comme $\nabla\times\vec g=-\partial_t\vec h$, la dimension de $\partial_t\vec h$ est celle d’une accélération divisée par une longueur, soit $\mathsf T^{-2}$. Ainsi

$$\boxed{[\vec h]=\mathsf T^{-1}}$$

Le champ $\vec h$ s’exprime en $\mathrm{s^{-1}}$.

Le produit d’une vitesse par ce champ a donc la dimension d’une accélération. Ce contrôle servira pour la force de Q6.

### Q4

> [!INDICATION]
> Quelle opération différentielle annule un rotationnel ?

> [!INDICATION]
> Appliquer cette opération à l’équation où apparaît le courant de masse, puis éliminer le champ à l’aide de sa divergence.

#### Solution

**I.4 — Conservation de la masse**

La divergence de $\nabla\times\vec h$ est nulle. En divisant par $\mu_g$ et en permutant les dérivations, on obtient

$$\nabla\cdot\vec j+\varepsilon_g\partial_t(\nabla\cdot\vec g)=0$$

La relation de Q2 et la définition $\vec j=\rho\vec v$ donnent la conservation locale de la masse,

$$\boxed{\partial_t\rho+\nabla\cdot(\rho\vec v)=0}$$

**Rappel de cours.** L’intégrale de la divergence sur un volume fixe mesure le débit de masse sortant. Si ce débit est positif, la masse contenue dans le volume décroît. C’est un moyen de vérifier le signe de l’équation locale.

### Q5

> [!INDICATION]
> Prendre le rotationnel de l’équation qui contient $\partial_t\vec h$. Conserver le terme de dérivée temporelle dans l’autre équation de couplage.

> [!INDICATION]
> Développer le double rotationnel par la formule du sujet et comparer à l’équation de d’Alembert.

#### Solution

**I.5 — Propagation dans le vide**

Dans le vide, $\rho=0$ et $\vec j=\vec 0$. On a donc $\nabla\cdot\vec g=0$. Le rotationnel de l’équation de Q3 donne

$$\nabla\times(\nabla\times\vec g)=-\partial_t(\nabla\times\vec h)$$

Le membre de gauche se réduit à $-\Delta\vec g$ d’après le formulaire. À droite, on remplace $\nabla\times\vec h$ par $\mu_g\varepsilon_g\,\partial_t\vec g$. Il vient

$$\boxed{\Delta\vec g-\mu_g\varepsilon_g\,\partial_t^2\vec g=\vec 0}$$

Chaque composante vérifie la même équation. Pour une onde plane de profil $f(x-ct)$, la dérivée seconde en temps apporte un facteur $c^2$ par rapport à la dérivée seconde en espace.

La célérité imposée fixe $\mu_g\varepsilon_g=1/c^2$. Par Q2,

$$\boxed{\mu_g=-\frac{4\pi G}{c^2}}$$

> [!PIEGE]
> Les deux constantes gravitationnelles sont négatives. C’est leur produit qui doit être positif pour que l’équation décrive une propagation à célérité réelle.

### Q6

> [!INDICATION]
> Distinguer les deux termes de la force de Lorentz et suivre la substitution qui a conduit des charges aux masses.

#### Solution

**I.6 — Force sur une masse en mouvement**

La contribution newtonienne est

$$\boxed{\vec F_g=m\vec g}$$

Le terme magnétique $q\vec v\times\vec B$ a pour analogue

$$\boxed{\vec F_h=m\vec v\times\vec h}$$

La force totale est la somme de ces deux termes.

Comme $\vec v\cdot\vec F_h=0$, cette seconde force ne fournit aucune puissance instantanée. Elle peut modifier la direction du mouvement.

### Q7

> [!INDICATION]
> Au point considéré, chercher deux plans de symétrie de la distribution. Qu’imposent-ils à un vecteur polaire ?

> [!INDICATION]
> Choisir une surface fermée sur laquelle le champ a une norme constante partout où il contribue au flux.

#### Solution

**I.7 — Champ d’un fil immobile**

Prenons le fil pour axe $Oz$ et notons $s$ la distance à cet axe. Le plan méridien passant par $M$ et le plan transversal passant par $M$ sont des plans de symétrie. Le champ polaire $\vec g$ appartient à leur intersection, la droite radiale. On oriente $\vec e_s$ du fil vers $M$. Les invariances par translation suivant $Oz$ et par rotation autour de cet axe donnent $\vec g=g_s(s)\vec e_s$.

Les deux arguments ont des rôles distincts. Les réflexions déterminent la direction du champ. Les translations et les rotations permettent de comparer sa norme en des points différents.

Sur un cylindre coaxial de rayon $s$ et de longueur $L$, le flux à travers les bases est nul. La masse intérieure vaut $\lambda L$. Par Q2,

$$2\pi s L\,g_s(s)=-4\pi G\lambda L$$

En tout point extérieur,

$$\boxed{\vec g(M)=-\frac{2G\lambda}{s}\,\vec e_s}$$

> [!METHODE]
> La décroissance en $1/s$ vient de l’aire latérale du cylindre, proportionnelle à $s$ pour une longueur fixée. Pour une source ponctuelle, l’aire de la sphère croît comme le carré du rayon.

### Q8

> [!INDICATION]
> Isoler un tronçon du second fil. Quelle masse multiplie le champ du premier fil ?

#### Solution

**I.8 — Attraction par unité de longueur**

Soit $\vec e_{12}$ le vecteur unitaire perpendiculaire aux fils dirigé du premier vers le second. Un tronçon de longueur $L$ du second fil subit la force $\lambda L\,\vec g_1(d)$. Par unité de longueur, avec la notation de l’énoncé,

$$\boxed{\vec F_g=-\frac{2G\lambda^2}{d}\,\vec e_{12}}$$

**Les fils s’attirent.**

La première puissance de $\lambda$ provient du champ source et la seconde de la masse sur laquelle il agit. La force linéique s’exprime en $\mathrm{N\,m^{-1}}$.

### Q9

> [!INDICATION]
> Le mouvement parallèle à un fil infini et homogène rend-il la distribution dépendante du temps ?

> [!INDICATION]
> Le champ analogue au champ magnétique est un vecteur axial. Étudier sa direction par réflexion dans un plan contenant le courant, puis choisir un contour d’Ampère.

#### Solution

**I.9 — Champ d’un courant de masse rectiligne**

Écrivons $\vec v=v\vec e_z$, avec $v$ algébrique, et posons $\vec e_\varphi=\vec e_z\times\vec e_s$. Le courant est invariant par réflexion dans le plan méridien de $M$. Le champ axial $\vec h$ est donc normal à ce plan. Les invariances de translation et de rotation donnent $\vec h=h_\varphi(s)\vec e_\varphi$.

**Rappel de cours.** Dans un plan de symétrie de ses sources, un vecteur axial invariant par réflexion ne conserve que sa composante normale. Le plan transversal de Q7, lui, renverrait ici le courant sur son opposé.

Le régime est stationnaire car la densité linéique et la vitesse ne changent en aucun point du fil. Le terme $\partial_t\vec g$ est nul et le débit massique à travers le disque de rayon $s$ centré sur l’axe, de normale $\vec e_z$, vaut $\lambda v$. Le théorème d’Ampère appliqué au bord de ce disque donne

$$2\pi s\,h_\varphi(s)=\mu_g\lambda v$$

Par Q5,

$$\boxed{\vec h(M)=-\frac{2G\lambda v}{c^2s}\,\vec e_\varphi}$$

> [!PIEGE]
> Le sens positif du contour est fixé par la normale choisie pour le disque. Le signe de $\mu_g$ intervient ensuite dans le résultat de la circulation.

### Q10

> [!INDICATION]
> Utiliser le champ du premier fil au niveau du second. Garder les deux vitesses algébriques distinctes jusqu’au calcul de la force.

> [!INDICATION]
> Dans la base cylindrique directe, reprendre l’ordre des deux vecteurs du produit vectoriel de Q6.

#### Solution

**I.10 — Interaction de deux courants parallèles**

Notons $v_1$ et $v_2$ les vitesses algébriques suivant $Oz$. La force linéique sur le second fil vaut $\lambda v_2\vec e_z\times\vec h_1(d)$. Comme $\vec e_z\times\vec e_\varphi=-\vec e_{12}$ au second fil,

$$\vec F_h=\frac{2G\lambda^2v_1v_2}{dc^2}\,\vec e_{12}$$

À vitesses égales, la contribution gravitomagnétique est **répulsive**,

$$\boxed{\vec F_h=\frac{2G\lambda^2v^2}{dc^2}\,\vec e_{12}}$$

$$\boxed{\frac{\|\vec F_h\|}{\|\vec F_g\|}=\frac{v^2}{c^2}}$$

Pour $v\ll c$, cette correction est négligeable et l’interaction totale reste attractive. Inverser une seule vitesse rend $\vec F_h$ **attractive**, à norme inchangée.

> [!METHODE]
> En mouvement de même sens, les deux signes négatifs proviennent de $\mu_g$ puis du produit vectoriel. En inversant les deux vitesses à la fois, le produit $v_1v_2$ reste inchangé.

### Q11

> [!INDICATION]
> Construire le vecteur surface de la spire en orientant son contour dans le sens du courant.

#### Solution

**I.11 — Moment magnétique d’une spire**

Lorsque les doigts de la main droite suivent le sens du courant, le pouce indique la normale unitaire $\vec n$. Le moment magnétique de la spire vaut

$$\boxed{\vec M=I\pi R^2\vec n}$$

L’intensité multiplie l’aire du disque délimité par le fil. Le moment magnétique s’exprime donc en $\mathrm{A\,m^2}$.

### Q12

> [!INDICATION]
> Quelle masse traverse une section fixe de l’anneau pendant un tour ?

> [!INDICATION]
> Comparer le moment obtenu à partir du débit massique et le moment cinétique calculé avec l’inertie d’un anneau mince.

#### Solution

**I.12 — Moment gravitomagnétique et moment cinétique**

Pour une vitesse de rotation de norme $\omega$, toute la masse $m$ franchit une section fixe en une période $2\pi/\omega$. Le courant massique vaut donc $I_m=m\omega/(2\pi)$. La normale orientée est celle de $\vec\omega$. Par Q11,

$$\vec M_g=\frac{mR^2}{2}\vec\omega$$

Tous les éléments de masse étant à la distance $R$ de l’axe, le moment d’inertie est $mR^2$. Le moment cinétique vaut $\vec\sigma=mR^2\vec\omega$. Ainsi

$$\boxed{\vec M_g=\frac12\vec\sigma}$$

> [!PIEGE]
> L’inertie d’une spire diffère de celle d’un disque plein. Ici, le facteur $1/2$ vient du rapport entre l’aire $\pi R^2$ et le facteur $2\pi$ qui intervient dans la période.

### Q13

> [!INDICATION]
> Écrire le théorème du moment cinétique au centre du gyroscope à partir du couple magnétique usuel.

> [!INDICATION]
> Pour reconnaître une rotation, placer le vecteur de vitesse angulaire à gauche du produit vectoriel. Examiner ensuite la norme du moment cinétique et sa projection sur le champ.

#### Solution

**I.13 — Précession dans un champ uniforme**

Le couple magnétique est $\vec\Gamma=\vec M\times\vec B$. Sous le seul couple gravitomagnétique, le théorème du moment cinétique et Q12 donnent

$$\boxed{\frac{\mathrm d\vec\sigma}{\mathrm dt}=\frac12\vec\sigma\times\vec h}$$

En écrivant cette dérivée sous la forme $\vec\omega_p\times\vec\sigma$, on identifie le vecteur de précession

$$\boxed{\vec\omega_p=-\frac12\vec h}$$

Pour le voir sur un déplacement infinitésimal, un vecteur solidaire d’une rotation de vecteur angle $\mathrm d\vec\alpha$ varie de $\mathrm d\vec\alpha\times\vec\sigma$. Diviser par la durée du déplacement donne l’ordre des facteurs à employer.

La dérivée est orthogonale à $\vec\sigma$ et à $\vec h$. La norme de $\vec\sigma$ et sa projection sur le champ constant sont conservées. **Le moment cinétique décrit un cône de révolution** autour de la direction du champ, à la vitesse angulaire $\|\vec h\|/2$, dans le sens donné par $-\vec h$. Il reste fixe si le couple est nul.

> [!METHODE]
> Décomposer le moment en une partie parallèle au champ et une partie perpendiculaire. La première est fixe, la seconde décrit un cercle. Si le moment initial est perpendiculaire au champ, l’évolution entière se déroule dans ce cercle.

## II. Effet gravitomagnétique sur un satellite dû à sa révolution

Le calcul se fait en deux temps. On détermine d’abord l’orbite dans le référentiel géocentrique, puis on étudie le mouvement apparent de la Terre dans le référentiel barycentrique du satellite. L’énoncé autorise à traiter ce dernier comme galiléen pour cette seule partie.

### Q14

> [!INDICATION]
> Le rayon de la trajectoire se mesure depuis le centre de la Terre. Écrire l’accélération normale d’un mouvement circulaire uniforme.

> [!INDICATION]
> Éliminer le produit $GM_\oplus$ à l’aide de la pesanteur en surface avant de prendre la limite de basse altitude.

#### Solution

**II.1 — Vitesse et période orbitales**

On note $r=R_\oplus+a$ le rayon de l’orbite. L’attraction terrestre est centrale et fournit l’accélération centripète,

$$\frac{v^2}{r}=\frac{GM_\oplus}{r^2}$$

**Rappel de cours.** L’accélération d’un mouvement circulaire possède une composante tangentielle $\mathrm dv/\mathrm dt$ et une composante normale $v^2/r$ vers le centre. La force est radiale, donc seule la direction de la vitesse varie.

Il vient, en utilisant ensuite $GM_\oplus=gR_\oplus^2$,

$$\boxed{v=\sqrt{\frac{GM_\oplus}{R_\oplus+a}}}$$

$$\boxed{v=R_\oplus\sqrt{\frac{g}{R_\oplus+a}}}$$

La distance parcourue en une période est $2\pi r$, d’où

$$\boxed{T=2\pi\sqrt{\frac{(R_\oplus+a)^3}{gR_\oplus^2}}}$$

À basse altitude, $v\simeq\sqrt{gR_\oplus}$ et $T\simeq 2\pi\sqrt{R_\oplus/g}$. Avec les données du sujet,

$$\boxed{v\simeq 8\times10^3\ \mathrm{m\,s^{-1}}}$$

$$\boxed{T\simeq 5\times10^3\ \mathrm s}$$

> [!METHODE]
> Sans calculatrice, remplacer $g$ par $10\ \mathrm{m\,s^{-2}}$ dans la racine donne un carré voisin de $64\times10^6$ en unités SI. Pour la période, diviser la circonférence, voisine de $4\times10^7\ \mathrm m$, par la vitesse.

### Q15

> [!INDICATION]
> Distinguer le champ au centre de la spire du champ dipolaire à grande distance. Orienter l’axe de la spire par son courant.

#### Solution

**II.2 — Champ au centre d’une spire**

Pour une spire de rayon $R$, la normale unitaire $\vec n$ étant orientée par le courant comme en Q11, le champ magnétique au centre est

$$\boxed{\vec B_{\rm centre}=\frac{\mu_0 I}{2R}\,\vec n}$$

Par symétrie de révolution, le champ est porté par l’axe. À courant fixé, éloigner chaque élément de courant du centre diminue le champ. La dépendance en $1/R$ tient compte de la croissance simultanée de la longueur totale du fil.

### Q16

> [!INDICATION]
> Lors du passage aux positions et vitesses relatives de la Terre par rapport au satellite, que devient le produit vectoriel de la position par la vitesse ?

> [!INDICATION]
> Remplacer le mouvement périodique par son courant massique moyen, puis utiliser l’équation de l’orbite pour éliminer la masse terrestre.

#### Solution

**II.3 — Champ dû à la révolution apparente de la Terre**

Soit $\vec n_{\rm orb}$ la normale orientée par le mouvement du satellite autour de la Terre. Dans le référentiel du satellite, supposé galiléen ici, les vecteurs position et vitesse de la Terre sont les opposés de ceux du satellite dans le référentiel géocentrique. Leur produit vectoriel conserve donc le même sens.

Le courant massique moyen sur la spire de rayon $r$ est $M_\oplus/T$. Au centre, le champ est normal au plan de l’orbite par symétrie de réflexion. Sa valeur ne dépend pas de la phase orbitale, une rotation autour de la normale laissant ce vecteur inchangé. On peut donc calculer ce champ par le courant moyen dans l’analogie du sujet.

Une masse ponctuelle ne remplit pas simultanément la circonférence. Dans la moyenne sur un tour, elle séjourne la même durée dans des arcs de même longueur. La distribution moyenne est donc une spire uniforme. L’argument de symétrie au centre permet de passer du champ moyen au champ instantané dans ce modèle.

La transposition de Q15 donne

$$\vec h=\frac{\mu_g M_\oplus}{2rT}\,\vec n_{\rm orb}$$

Avec Q5 et $GM_\oplus/r=v^2$,

$$\boxed{\vec h=-\frac{2\pi}{T}\frac{v^2}{c^2}\,\vec n_{\rm orb}}$$

> [!PIEGE]
> Inverser seulement la vitesse lors du changement d’origine inverserait à tort la normale. C’est ici la constante $\mu_g$ qui rend le champ opposé à la normale orbitale.

### Q17

> [!INDICATION]
> Reprendre l’équation de Q13 en tenant compte de l’orientation du champ obtenu en Q16.

> [!INDICATION]
> Pour tracer le mouvement, se placer du côté de la normale orbitale positive et choisir le moment initial vers la droite.

#### Solution

**II.4 — Sens de la précession géodétique**

Le champ de Q16 est constant. Par Q13, $\vec\omega_1=-\vec h/2$. La vitesse angulaire de précession et son vecteur sont donc

$$\boxed{\omega_1=\frac{\pi}{T}\frac{v^2}{c^2}}$$

$$\boxed{\vec\omega_1=\omega_1\vec n_{\rm orb}}$$

Initialement perpendiculaire au champ, $\vec\sigma$ demeure dans le plan orbital. **Il tourne dans le sens de la révolution du satellite.** Dans le schéma, l’observateur regarde le plan orbital depuis le côté de la normale positive. Le gyroscope est en $S$.

```text
                                     ↑ variation de σ
                                     │
  révolution ↺          S ───────────→  σ initial
                              ↺ précession

  ⊙ normale orbitale et ω₁          ⊗ champ h
```

Le symbole $\odot$ désigne un vecteur sortant du plan et $\otimes$ un vecteur entrant.

Si $\vec u$ est le vecteur unitaire porté par $\vec\sigma(0)$ et de même sens, le vecteur $\vec w=\vec n_{\rm orb}\times\vec u$ pointe vers le haut du schéma. La solution de norme $\sigma$ s’écrit explicitement

$$\vec\sigma(t)=\sigma\bigl(\cos(\omega_1t)\,\vec u+\sin(\omega_1t)\,\vec w\bigr)$$

> [!METHODE]
> La tangente à la trajectoire de la pointe de $\vec\sigma$ donne le sens de rotation. Vérifier cette tangente à l’instant initial avec $\vec\sigma\times\vec h$ suffit pour orienter le schéma.

### Q18

> [!INDICATION]
> Calculer d’abord l’angle par révolution, puis compter les révolutions en un an. Conserver les facteurs numériques jusqu’à la comparaison finale.

#### Solution

**II.5 — Déviation en un an**

Pendant une durée $\tau$ d’un an, l’angle parcouru vaut

$$\alpha_1=\pi\frac{\tau}{T}\frac{v^2}{c^2}$$

À basse altitude, le satellite accomplit environ $6\times10^3$ révolutions en un an et $v^2/c^2$ est voisin de $7\times10^{-10}$. Le petit angle par tour s’accumule toujours dans le même sens.

Avec $\tau=3{,}2\times10^7\ \mathrm s$ et les expressions de Q14 à basse altitude,

$$\boxed{\alpha_1\simeq 1\times10^{-5}\ \mathrm{rad}}$$

Le rapport de la prévision à la mesure de $3{,}2\times10^{-5}\ \mathrm{rad}$ vaut environ $0{,}4$ avant arrondi de l’angle. **Le modèle sous-estime la déviation mais donne le bon ordre de grandeur.**

Le calcul repose sur l’analogie avec les champs électromagnétiques et sur une hypothèse de référentiel galiléen pour un satellite accéléré. Une comparaison précise des coefficients demanderait de dépasser ces hypothèses.

## III. Effet gravitomagnétique de la rotation de la Terre sur un satellite

On revient au référentiel géocentrique galiléen. Le champ du dipôle terrestre varie le long de l’orbite. On cherche la dérive du gyroscope d’un tour au suivant en intégrant le couple.

### Q19

> [!INDICATION]
> Identifier le moment cinétique associé à la rotation propre de la Terre. Reprendre la proportionnalité admise après I.12.

#### Solution

**III.1 — Moment de la Terre en rotation**

L’axe terrestre $Oz$ est un axe principal d’inertie dans le modèle de la Terre en rotation. Son moment cinétique propre est $J_\oplus\Omega_\oplus\vec e_z$. La relation de Q12 donne

$$\boxed{\vec M_g=\frac{J_\oplus\Omega_\oplus}{2}\,\vec e_z}$$

On peut retrouver ce résultat en découpant la Terre en anneaux coaxiaux. Chacun contribue au moment gravitomagnétique pour la moitié de son moment cinétique. Les contributions s’ajoutent suivant le même axe.

### Q20

> [!INDICATION]
> Dans la formule fournie pour le dipôle, faire les deux substitutions, sur le moment et sur la constante de couplage.

> [!INDICATION]
> Pour orienter le tracé, examiner le champ sur l’axe puis sur l’équateur. Pour préciser la courbe, exprimer que sa tangente est parallèle au champ.

#### Solution

**III.2 — Dipôle terrestre et lignes de champ**

Au point $P$, on note $r=OP$, $\vec n=\overrightarrow{OP}/r$ et $\vartheta$ la colatitude comptée depuis $+Oz$. Introduisons l’amplitude positive

$$H(r)=\frac{GJ_\oplus\Omega_\oplus}{2c^2r^3}$$

La formule du dipôle avec $\mu_g=-4\pi G/c^2$ et le moment de Q19 donne

$$\boxed{\vec h(P)=H(r)\bigl(\vec e_z-3\cos\vartheta\,\vec n\bigr)}$$

Le produit scalaire $\vec M_g\cdot\vec n$ vaut la norme du moment multipliée par $\cos\vartheta$. À l’équateur, le premier terme du numérateur de la formule du sujet disparaît. Le signe négatif de $\mu_g$ inverse alors celui du terme restant.

Dans un demi-plan méridien, on prend $\vec e_\vartheta$ dans le sens des colatitudes croissantes. Les composantes sont

$$h_r=-2H(r)\cos\vartheta$$

$$h_\vartheta=-H(r)\sin\vartheta$$

Une ligne de champ est tangente à $\vec h$ en tout point. Son déplacement élémentaire dans le plan s’écrit $\mathrm d r\,\vec n+r\,\mathrm d\vartheta\,\vec e_\vartheta$. La proportionnalité de ses composantes à celles du champ fixe l’équation différentielle.

Hors de l’axe, la tangence impose $\mathrm d r/(r\,\mathrm d\vartheta)=2\cot\vartheta$. En intégrant, on trouve, pour une constante $C>0$,

$$\boxed{r=C\sin^2\vartheta}$$

**À l’extérieur de la Terre, les lignes sortent au sud, traversent l’équateur vers le nord et rentrent au nord.** Sur l’axe, le champ est dirigé vers $-Oz$ de part et d’autre de la Terre.

```text
  z ↑                  ↓
    │     ╭───────↘    N    ↙───────╮
        ╭─╯         .─────.         ╰─╮
        ↑          /       \          ↑
        │         │    O    │         │  équateur
        ↑          \       /          ↑
        ╰─╮         '─────'         ╭─╯
          ╰───────↙    S    ↘───────╯
                       ↓
```

> [!METHODE]
> Pour compléter le croquis, faire varier $C$, qui représente la distance à l’axe au passage de l’équateur. Les deux moitiés du dessin sont symétriques par rapport à $Oz$. L’orientation des flèches se lit directement sur $h_\vartheta$ entre les deux pôles.

### Q21

> [!INDICATION]
> Écrire le vecteur radial à l’aide des coordonnées données. Quelle composante de ce vecteur intervient dans le produit scalaire avec le moment terrestre ?

#### Solution

**III.3 — Champ le long de l’orbite polaire**

Sur l’orbite de rayon $r=R_\oplus+a$, on note simplement $H$ la valeur constante de $H(r)$. L’angle orbital $\theta$ est orienté de $+Oz$ vers $+Oy$ et décrit un tour complet. La direction radiale est $\vec n=\sin\theta\,\vec e_y+\cos\theta\,\vec e_z$. La projection du champ de Q20 donne $h_x=0$ et

$$\boxed{h_y=-3H\sin\theta\cos\theta}$$

$$\boxed{h_z=H(1-3\cos^2\theta)}$$

> [!METHODE]
> Aux deux pôles, la composante verticale vaut $-2H$. Aux deux passages dans le plan équatorial, elle vaut $H$. Ces vérifications utilisent les directions du croquis de Q20 et fixent aussi les valeurs relatives des amplitudes.

### Q22

> [!INDICATION]
> Intégrer l’équation du mouvement sur une révolution. Où peut-on remplacer le moment cinétique par sa valeur initiale au premier ordre ?

> [!INDICATION]
> Le mouvement circulaire est uniforme. Calculer les moyennes de $\sin\theta\cos\theta$ et de $\cos^2\theta$ sur un tour avant de prendre le produit vectoriel.

#### Solution

**III.4 — Variation du moment cinétique en un tour**

Les axes barycentriques restent parallèles aux axes géocentriques. La force d’inertie de translation a un moment nul au centre de masse du gyroscope. On peut donc y appliquer le théorème du moment cinétique pour étudier le couple dû à la rotation terrestre.

Choisissons $\vec\sigma_0=\sigma\vec e_y$ avec $\sigma>0$. La faible variation de $\vec\sigma$ permet, au premier ordre en $HT$, de le remplacer par $\vec\sigma_0$ dans le couple. Ainsi

$$\delta\vec\sigma\simeq\frac12\vec\sigma_0\times\int_0^T\vec h(t)\,\mathrm dt$$

En effet, une variation de l’ordre de $\sigma HT$ dans le moment multiplie un champ de l’ordre de $H$. Après intégration sur $T$, la correction est de l’ordre de $\sigma(HT)^2$. C’est un ordre au-delà du terme recherché.

La vitesse angulaire orbitale est constante en norme. La moyenne temporelle d’une fonction de $\theta$ est donc sa moyenne sur un tour. Le produit $\sin\theta\cos\theta$ est de moyenne nulle et $\cos^2\theta$ de moyenne $1/2$. Il vient

$$\langle\vec h\rangle=-\frac H2\vec e_z$$

**Rappel de cours.** Sur une orbite circulaire uniforme, la moyenne d’une grandeur $f$ périodique en $\theta$ s’écrit

$$\langle f\rangle=\frac{1}{2\pi}\int_0^{2\pi}f(\theta)\,\mathrm d\theta$$

La décomposition $\cos^2\theta=(1+\cos(2\theta))/2$ fait apparaître une partie fixe et une partie de fréquence double de la fréquence orbitale. Seule la partie fixe subsiste dans la moyenne.

Comme $\vec e_y\times\vec e_z=\vec e_x$, on obtient

$$\boxed{\delta\vec\sigma\simeq-\frac{\sigma HT}{4}\,\vec e_x}$$

Si le moment initial est dirigé vers $-Oy$, la variation est opposée.

> [!PIEGE]
> L’approximation porte sur le moment cinétique dans l’intégrale. Remplacer le champ par sa valeur initiale ferait perdre ses changements de signe le long de l’orbite.

### Q23

> [!INDICATION]
> Relier la longueur du petit déplacement de l’extrémité du moment à l’angle entre ses deux orientations. Quel axe orienté fait passer de $+\vec e_y$ à $-\vec e_x$ pour une rotation positive ?

#### Solution

**III.5 — Angle et vitesse moyenne de précession**

La variation de Q22 est perpendiculaire au moment initial. Au premier ordre, l’angle net en radians entre les orientations initiale et finale du moment vaut $\|\delta\vec\sigma\|/\sigma$. Par Q22,

$$\boxed{\varepsilon\simeq\frac{HT}{4}}$$

La rotation se fait autour de $+\vec e_z$ car $\vec e_z\times\vec e_y=-\vec e_x$. Le vecteur de précession moyenne est $\vec\omega_2=\omega_2\vec e_z$. En divisant l’angle par la période et en remplaçant $H$,

$$\boxed{\omega_2\simeq\frac{GJ_\oplus\Omega_\oplus}{8c^2(R_\oplus+a)^3}}$$

La composante $h_z$ change de signe au cours du tour. La pointe de $\vec\sigma$ peut donc revenir sur ses pas. L’angle de précession moyen se déduit de la variation nette sur la période.

> [!METHODE]
> Le coefficient $1/8$ se retrouve en suivant trois facteurs $1/2$. Le premier vient du moment gravitomagnétique de la Terre, le deuxième de la moyenne orbitale du champ et le troisième du couple sur le gyroscope.

### Q24

> [!INDICATION]
> Substituer l’inertie terrestre fournie. Regrouper ensuite la constante gravitationnelle, la masse et une puissance du rayon orbital pour réutiliser II.1.

#### Solution

**III.6 — Limite de basse altitude**

Avec $J_\oplus\simeq M_\oplus R_\oplus^2/3$ et $v^2=GM_\oplus/r$, Q23 devient

$$\omega_2\simeq\frac{\Omega_\oplus}{24}\frac{v^2}{c^2}\left(\frac{R_\oplus}{r}\right)^2$$

Pour $a\ll R_\oplus$, on en déduit

$$\boxed{\omega_2\simeq\frac{\Omega_\oplus}{24}\frac{v^2}{c^2}}$$

Une Terre sans rotation propre produirait toujours un effet géodétique. La seconde précession s’annulerait avec la vitesse de rotation terrestre.

### Q25

> [!INDICATION]
> Comparer les modules des vitesses de précession. Quel petit facteur commun aux deux effets disparaît ?

> [!INDICATION]
> Introduire la durée d’un tour de la Terre sur elle-même. Pour la comparaison expérimentale, convertir la prévision en angle par an.

#### Solution

**III.7 — Comparaison des deux précessions**

En divisant les modules des vitesses angulaires de Q24 et Q17 dans la limite de basse altitude, on obtient

$$\boxed{\frac{\omega_2}{\omega_1}\simeq\frac{\Omega_\oplus T}{24\pi}}$$

On peut aussi former le quotient avant l’approximation de basse altitude. En utilisant Q23 et l’équation de l’orbite, on obtient

$$\frac{\omega_2}{\omega_1}\simeq\frac{J_\oplus}{M_\oplus r^2}\frac{\Omega_\oplus T}{8\pi}$$

Le premier rapport est sans dimension. La donnée sur l’inertie le ramène à environ un tiers à basse altitude.

On prend pour période de rotation terrestre $D$ un jour, soit environ $86\,400\ \mathrm s$. Comme $\Omega_\oplus=2\pi/D$, le rapport vaut $T/(12D)$, d’où

$$\boxed{\frac{\omega_2}{\omega_1}\simeq 5\times10^{-3}}$$

Sur un an de durée $\tau$, l’angle théorique à basse altitude s’écrit

$$\alpha_2\simeq\frac{2\pi\tau}{24D}\frac{gR_\oplus}{c^2}$$

On trouve ainsi

$$\boxed{|\omega_2|\simeq 7\times10^{-8}\ \mathrm{rad/an}}$$

La mesure de $1{,}9\times10^{-7}\ \mathrm{rad/an}$ est environ trois fois supérieure. **L’ordre de grandeur est compatible avec le modèle.**

> [!METHODE]
> Le quotient des deux angles mesurés est voisin de $6\times10^{-3}$. Cette seconde comparaison confirme que le modèle restitue assez bien l’importance relative des deux effets. Pour calculer l’angle absolu, repartir de l’expression littérale évite de propager l’arrondi de Q18.

### Q26

> [!INDICATION]
> Placer sur le même dessin les deux axes de précession, puis étudier le mouvement initial d’un vecteur porté par $Oy$.

> [!INDICATION]
> Distinguer la direction d’un axe de rotation de celle du déplacement qu’il produit.

#### Solution

**III.8 — Séparation des deux effets**

Pour $\theta$ croissant, la normale orbitale est $-\vec e_x$. En effet, au passage en $+Oz$, la vitesse est dirigée selon $+\vec e_y$. La précession géodétique a donc pour axe $-Ox$, tandis que la précession moyenne de Q23 a pour axe $+Oz$.

Pour $\vec\sigma_0=\sigma\vec e_y$, les contributions initiales à la dérive, la seconde étant moyennée sur l’orbite, sont

$$\left(\frac{\mathrm d\vec\sigma}{\mathrm dt}\right)_1=-\sigma\omega_1\vec e_z$$

$$\left\langle\frac{\mathrm d\vec\sigma}{\mathrm dt}\right\rangle_2\simeq-\sigma\omega_2\vec e_x$$

**La dérive géodétique est dans le plan orbital et la dérive Lense-Thirring lui est perpendiculaire.** Les projections sur $Oz$ et sur $Ox$ permettent de les mesurer séparément. Une inversion du sens de parcours change le signe de la première seulement.

Le choix de l’orientation initiale joue aussi un rôle. Pour un moment porté par l’un des axes de précession, la rotation autour de cet axe serait indétectable sur ce moment. La direction $Oy$ rend ici les deux déplacements transversaux et orthogonaux.

## IV. Mesure du mouvement du gyroscope

Le champ à mesurer est maintenant le champ magnétique $\vec B$ du gyroscope. **Rappel de cours.** Les potentiels définissent les champs par $\vec B=\nabla\times\vec A$ et $\vec E=-\nabla V-\partial_t\vec A$. Les équations de Maxwell précisent ensuite comment ces champs sont reliés à la charge et au courant.

### Q27

> [!INDICATION]
> Déduire l’unité de $\vec A$ de celle du champ magnétique. Pour décomposer le tesla, utiliser la force magnétique sur une charge en mouvement.

#### Solution

**IV.1 — Dimension du potentiel vecteur**

Comme $\vec B=\nabla\times\vec A$, le potentiel vecteur s’exprime en $\mathrm{T\,m}$. D’après la force de Lorentz, le tesla équivaut à $\mathrm{kg\,C^{-1}\,s^{-1}}$. Ainsi

$$\boxed{\left[\frac{e\vec A}{m_e}\right]=\mathsf L\,\mathsf T^{-1}}$$

La relation donnée est **homogène à une vitesse**.

> [!METHODE]
> On peut aussi comparer directement $e\vec A$ à $m_e\vec v$. Les deux ont l’unité d’une quantité de mouvement. Une vérification dimensionnelle ne permet pas de fixer le signe d’une relation.

### Q28

> [!INDICATION]
> La densité de courant est le produit de la densité volumique de charge mobile par la vitesse des porteurs. Préciser le signe de leur charge.

#### Solution

**IV.2 — Courant électronique**

Chaque électron porte la charge $-e$, avec $e>0$. Pour $N$ électrons par unité de volume,

$$\boxed{\vec j=-Ne\vec v}$$

La relation admise en Q27 conduit à

$$\boxed{\vec j=-\frac{Ne^2}{m_e}\vec A}$$

Dans cette question, le réseau positif est immobile. Il compense la charge volumique des électrons sans contribuer au courant. Le symbole $\vec j$ désigne désormais un courant électrique, en $\mathrm{A\,m^{-2}}$.

### Q29

> [!INDICATION]
> Distinguer la charge des électrons mobiles de la charge totale qui intervient dans Maxwell-Gauss.

> [!INDICATION]
> Utiliser la loi d’Ohm écrite avec la résistivité dans le matériau au repos. Reporter ensuite le courant de Q28 dans l’équation de continuité.

#### Solution

**IV.3 — Conservation de la charge et condition sur le potentiel**

Notons $\rho_{\rm ch}$ la densité volumique totale de charge. Sa conservation s’écrit

$$\boxed{\partial_t\rho_{\rm ch}+\nabla\cdot\vec j=0}$$

Dans le modèle ohmique de l’énoncé, au repos et pour un courant fini, la résistivité nulle impose $\vec E=\vec 0$ dans le volume. Par Maxwell-Gauss, $\rho_{\rm ch}=0$ à l’intérieur. Il en résulte $\nabla\cdot\vec j=0$. Avec Q28 et $N$ uniforme,

$$\boxed{\nabla\cdot\vec A=0}$$

Si $N$ variait d’un point à l’autre, il faudrait conserver le facteur $N$ sous la divergence. La relation obtenue serait alors $\nabla\cdot(N\vec A)=0$.

> [!PIEGE]
> Écrire la loi d’Ohm sous la forme $\vec E=\eta\vec j$ avec la résistivité $\eta$ évite une division par zéro. La disparition du champ électrique pour $\eta=0$ reste compatible avec un courant fini.

### Q30

> [!INDICATION]
> Inverser la relation de Q28 et remplacer le potentiel dans les définitions des deux champs. Le facteur qui relie le potentiel au courant dépend-il du temps ou de la position ?

#### Solution

**IV.4 — Champs exprimés à l’aide du courant**

Posons $K=m_e/(Ne^2)$, constant pour le matériau homogène considéré. Alors $\vec A=-K\vec j$. Le potentiel scalaire étant nul, $\vec E=-\partial_t\vec A$ et $\vec B=\nabla\times\vec A$. Par suite,

$$\boxed{\vec E=K\,\partial_t\vec j}$$

$$\boxed{\vec B=-K\,\nabla\times\vec j}$$

Dans le régime de Q29, le champ électrique nul impose en outre $\partial_t\vec j=\vec 0$.

Le signe de $\vec E$ résulte de deux signes négatifs successifs, celui de la charge du porteur puis celui de la dérivée temporelle du potentiel. Seul le premier intervient pour $\vec B$.

### Q31

> [!INDICATION]
> Tester séparément les équations sans sources et celles dont le second membre contient une densité de charge ou de courant.

> [!INDICATION]
> Utiliser la divergence d’un rotationnel, puis permuter dérivées temporelles et spatiales. À quel endroit la neutralité du volume est-elle nécessaire ?

#### Solution

**IV.5 — Équations de Maxwell satisfaites**

La divergence d’un rotationnel est identiquement nulle. Par ailleurs, $\nabla\times\vec E=K\partial_t(\nabla\times\vec j)$. Ainsi **Maxwell-Thomson et Maxwell-Faraday** sont des identités pour les champs de Q30,

$$\nabla\cdot\vec B=0$$

$$\nabla\times\vec E=-\partial_t\vec B$$

En outre, $\nabla\cdot\vec E=K\partial_t(\nabla\cdot\vec j)$ est nul d’après Q29. Comme $\rho_{\rm ch}=0$, **Maxwell-Gauss** est aussi satisfaite dans le volume étudié.

**Maxwell-Ampère reste à imposer.** Avec le courant de Q28 comme seule source et $\nabla\cdot\vec j=0$, elle exigerait

$$\Delta\vec j-\frac{1}{c^2}\partial_t^2\vec j=\frac{\mu_0}{K}\vec j$$

Pour retrouver cette dernière équation, calculer le rotationnel de $\vec B$. Le double rotationnel de $\vec j$ se réduit à $-\Delta\vec j$, d’où $\nabla\times\vec B=K\Delta\vec j$. Dans le membre de droite de Maxwell-Ampère, le courant de déplacement apporte $(K/c^2)\partial_t^2\vec j$. La relation obtenue après division par $K$ contraint effectivement le courant.

> [!METHODE]
> Les deux premières équations découlent des seules définitions des potentiels. Pour conclure sur la troisième, il faut mentionner les résultats de Q29. Cette distinction permet de préciser le sens du mot « automatiquement ».

### Q32

> [!INDICATION]
> Écrire, dans le référentiel où l’axe est fixe, la vitesse d’un point entraîné par une rotation solide.

> [!INDICATION]
> Revenir directement à la relation entre vitesse et potentiel vecteur. Calculer le rotationnel en coordonnées cartésiennes.

#### Solution

**IV.6 — Champ dans la pellicule en rotation**

Les électrons sont entraînés par le matériau. Dans le référentiel où le centre est fixe et où le solide tourne,

$$\boxed{\vec v(\vec r)=\vec\Omega\times\vec r}$$

Pour $\vec\Omega=\Omega\vec e_z$, le champ de vitesse est $\vec v=-\Omega y\,\vec e_x+\Omega x\,\vec e_y$. Seule la composante suivant $Oz$ de son rotationnel est non nulle,

$$\partial_x v_y-\partial_y v_x=2\Omega$$

Comme $\vec A=(m_e/e)\vec v$ dans la pellicule, il vient

$$\boxed{\vec B_0=\frac{2m_e}{e}\,\vec\Omega}$$

Le champ est **uniforme et de même sens que $\vec\Omega$**. Dans le volume neutre en rotation, le courant du réseau positif compense celui des électrons entraînés avec lui.

**Rappel de cours.** Être immobile par rapport au matériau signifie que la vitesse relative au solide est nulle. La vitesse dans le référentiel des axes fixes augmente, elle, proportionnellement à la distance à l’axe.

> [!PIEGE]
> Maxwell-Ampère fait intervenir le courant total. Utiliser le seul courant électronique de Q28 comme source dans le solide en rotation conduirait à attribuer un rotationnel non nul au champ uniforme obtenu ici.

### Q33

> [!INDICATION]
> La relation entre potentiel et vitesse est donnée dans le niobium. Quelles équations le champ vérifie-t-il dans le quartz isolant en régime stationnaire ?

> [!INDICATION]
> Comparer deux champs possibles dans le quartz. Quelle condition au bord vérifie leur différence ? Chercher à exprimer l’intégrale du carré de sa norme par un flux.

#### Solution

**IV.7 — Champ dans le quartz**

Dans la boule de quartz, assimilée à un milieu non magnétique sans courant en régime stationnaire, $\vec B$ a une divergence et un rotationnel nuls. Le champ uniforme $\vec B_0$ de Q32 vérifie ces deux conditions. La continuité de la composante normale de $\vec B$ à la surface interne du revêtement impose à $\vec b=\vec B-\vec B_0$ de vérifier $\vec b\cdot\vec n=0$ au bord.

Cette continuité découle du flux nul de $\vec B$ à travers un petit cylindre traversant l’interface. Lorsque sa hauteur tend vers zéro, le flux latéral disparaît et les flux par les deux bases se compensent. Cette propriété suffit, même sans information sur la composante tangentielle.

Le champ $\vec b$ est irrotationnel dans une boule. Par le théorème de Stokes, sa circulation sur tout contour fermé y est nulle. Il existe donc un potentiel $u$ tel que $\vec b=\nabla u$. Puisque $\nabla\cdot\vec b=0$, on a $\nabla\cdot(u\vec b)=\|\vec b\|^2$. En intégrant sur la boule $\mathcal V$,

$$\iiint_{\mathcal V}\|\vec b\|^2\,\mathrm d\tau=\oiint_{\partial\mathcal V}u\vec b\cdot\vec n\,\mathrm dS$$

Le flux est nul. L’intégrande de gauche étant continu et positif ou nul, $\vec b$ s’annule partout. **Le champ est uniforme dans tout le quartz**,

$$\boxed{\vec B=\frac{2m_e}{e}\,\vec\Omega}$$

Avec $\Omega=900\ \mathrm{rad\,s^{-1}}$, on obtient

$$\boxed{B\simeq 1\times10^{-8}\ \mathrm T}$$

> [!METHODE]
> Pour démontrer l’unicité d’un champ, soustraire deux solutions permet d’obtenir une condition au bord homogène. La quantité à intégrer doit ensuite être choisie positive, pour que la nullité de son intégrale entraîne celle du champ.

### Q34

> [!INDICATION]
> Choisir la composante du champ qui varie au premier ordre lorsque l’axe du gyroscope tourne d’un petit angle.

> [!INDICATION]
> Évaluer le signal attendu sur un an à partir de la mesure de III.7, puis comparer la résolution du SQUID à ce signal.

#### Solution

**IV.8 — Précision du SQUID sur l’effet Lense-Thirring**

Le champ suit l’axe du gyroscope. Pour une déviation $\alpha_2$ dans la direction de l’effet Lense-Thirring, la composante transverse correspondante, initialement nulle, varie en valeur absolue de $B|\sin\alpha_2|$. Au premier ordre sur la durée $\tau$,

$$|\Delta B_\perp|\simeq B|\omega_2|\tau$$

La projection sur la direction initiale varie comme $B(1-\cos\alpha_2)$ en valeur absolue, donc seulement au second ordre. La projection transverse choisie en Q26 isole au contraire une variation linéaire en l’angle.

Pour la déviation mesurée en un an, soit $1{,}9\times10^{-7}\ \mathrm{rad}$, on attend

$$|\Delta B_\perp|\simeq 2\times10^{-15}\ \mathrm T$$

La résolution angulaire $\delta B/B$ est voisine de $5\times10^{-9}\ \mathrm{rad}$. La précision relative due à la seule résolution du SQUID est donc

$$\frac{\delta\omega_2}{|\omega_2|}\simeq\frac{\delta B}{B|\omega_2|\tau}$$

En utilisant $\delta B=5\times10^{-17}\ \mathrm T$ et la valeur de $B$ avant arrondi,

$$\boxed{\frac{\delta\omega_2}{|\omega_2|}\simeq 3\,\%}$$

> [!PIEGE]
> La sensibilité $\delta B$ est donnée pour une variation de composante. Le quotient $\delta B/B$ fournit une incertitude angulaire absolue en radians. Il faut encore diviser par l’angle très petit accumulé en un an pour obtenir une incertitude relative.

## Bilan

**Trois calculs à savoir refaire.**

1. **Du fil à la force.** Choisir la surface de Gauss ou le contour d’Ampère après avoir déterminé la direction du champ. Les deux forces linéiques varient en $1/d$. Leur rapport, indépendant de la densité linéique, se ramène à $v^2/c^2$.
2. **Du couple à la précession.** Remettre le produit vectoriel dans l’ordre d’une rotation, puis contrôler la conservation de la norme du moment. Pour un champ variable, comparer la durée d’un tour à celle de la précession avant de moyenner le couple. Le déplacement de la pointe du moment se lit sur la perpendiculaire à l’axe de rotation et au moment initial.
3. **Du champ à la mesure.** Distinguer le champ axial, qui vaut environ $10^{-8}\ \mathrm T$, de sa variation transverse, voisine de $2\times10^{-15}\ \mathrm T$ en un an. La résolution instrumentale doit être rapportée à cette variation pour évaluer la précision relative de l’effet Lense-Thirring.

**Pour vérifier ses acquis**, reprendre Q9 en inversant le courant, Q22 en changeant l’origine de l’angle orbital, puis Q34 en choisissant une composante longitudinale. Le premier changement inverse le champ, le deuxième laisse sa moyenne inchangée et le dernier supprime le signal au premier ordre. Ces trois vérifications mobilisent les symétries, les moyennes périodiques et les développements limités.
