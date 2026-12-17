# Mines-Ponts PC — Physique 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Voyage au cœur du Soleil » propose trois façons d'accéder aux propriétés du plasma solaire : expliquer son rayonnement en surface, étudier ce que ses oscillations révèlent de l'intérieur, puis calculer un profil d'équilibre à partir d'une loi de pression. Elle comporte **26 questions indépendantes par parties**, à traiter en **4 h sans calculatrice**.

| Partie | Point de départ | Difficulté principale |
|---|---|---|
| I — La surface du Soleil | Flux du corps noir et force de Lorentz | Distinguer les deux courants et les deux forces radiales dans le tube |
| II — Modes de vibration des étoiles | Acoustique linéaire et conditions aux limites | Lire une cavité de propagation dans le signe de $k_r^2$, puis passer des ondes progressives aux modes propres |
| III — Modèle polytropique du Soleil | Équilibre entre pression et gravitation | Éliminer la masse intérieure, adimensionner, puis compter correctement les particules du gaz |

**Organisation possible.** Réserver environ 50 min à la partie I, 1 h 45 à la partie II, 1 h 05 à la partie III et 20 min à la relecture. Q1–Q4, Q9–Q11 et Q19–Q21 sont de bons points d'entrée. Un blocage sur le diagramme de propagation de Q12 n'empêche ni de traiter les conditions de résonance données ensuite, ni de résoudre le polytrope. Pour les calculs de tête, conserver les expressions littérales jusqu'au résultat : une pression obtenue par différence, puis élevée à la puissance quatre sous forme d'un rapport, supporte mal les arrondis précoces.

## Partie I — La surface du Soleil

On passe de l'échelle de l'étoile à celle d'une tache. La surface d'intégration de Q1 est une sphère ; le rayon $r$ utilisé à partir de Q2 est au contraire une distance à l'axe d'un tube local.

### Q1
> [!INDICATION]
> Quelle grandeur a pour unité le watt par mètre carré ? Sur quelle aire faut-il la sommer pour obtenir la luminosité ?

#### Solution

La loi de Stefan donne la puissance émise par unité de **surface émettrice**, toutes longueurs d'onde confondues. Un élément $\mathrm dS$ émet $\mathrm dL=\sigma T_s^4\,\mathrm dS$. La température étant supposée la même sur la sphère pour cette question, on peut sortir le flux de l'intégrale :

$$\boxed{L_\odot=4\pi R_\odot^2\sigma T_s^4}$$

La quatrième puissance de $5{,}7\times10^3\ \mathrm K$ est de l'ordre de $10^{15}\ \mathrm K^4$. Avec les constantes fournies, le flux vaut environ $6{,}3\times10^7\ \mathrm{W\,m^{-2}}$ et la surface $6{,}2\times10^{18}\ \mathrm{m^2}$. La luminosité vaut donc **$3{,}9\times10^{26}\ \mathrm W$**.

> [!PIEGE]
> L'aire $\pi R_\odot^2$ serait celle du disque qui intercepte un faisceau parallèle. Ici, même l'hémisphère invisible d'un observateur contribue à la luminosité.

## I.A — Les taches solaires

### Q2
> [!INDICATION]
> Sommer séparément les parties électrique et magnétique de la force de Lorentz sur toutes les espèces. Sur laquelle la neutralité agit-elle ?

> [!INDICATION]
> Pour exploiter la forme particulière du champ, calculer son rotationnel. Chercher ensuite une dérivée radiale exacte dans la force obtenue.

#### Solution

Il y a $n_i\,\mathrm d\tau$ particules de l'espèce $i$ dans le volume considéré. En sommant les forces qu'elles subissent, on obtient

$$\mathrm d\vec F=\left[\left(\sum_i n_iq_i\right)\vec E+\left(\sum_i n_iq_i\vec v_i\right)\times\vec B\right]\mathrm d\tau.$$

La première somme est nulle. La deuxième est la **densité de courant** : des espèces portant des charges opposées peuvent avoir des vitesses différentes et donner un courant non nul. Ainsi,

$$\boxed{\vec j=\sum_i n_iq_i\vec v_i}$$

La force par unité de volume est $\vec j\times\vec B$. La loi de Maxwell-Ampère en magnétostatique permet d'exprimer ce courant sans connaître les vitesses. Le champ n'a qu'une composante $B_z$, qui dépend de $r$ et non de $z$. Le rotationnel du formulaire donne

$$\vec j=-\frac{1}{\mu_0}\frac{\mathrm dB}{\mathrm dr}\hat u_\theta.$$

Le produit vectoriel avec $B\hat u_z$ est radial, car $\hat u_\theta\times\hat u_z=\hat u_r$. Sa composante vaut $-BB'/\mu_0$, opposée à la dérivée de $B^2/(2\mu_0)$. Finalement,

$$\boxed{\mathrm d\vec F=-\vec\nabla\left(\frac{B^2}{2\mu_0}\right)\mathrm d\tau}$$

La grandeur $\epsilon=B^2/(2\mu_0)$ est à la fois une énergie par unité de volume et une pression.

> [!METHODE]
> Le remplacement de la force magnétique par le seul opposé d'un gradient de pression a été **démontré pour ce champ**. Il ne s'applique pas tel quel à des lignes de champ courbes, pour lesquelles intervient aussi une tension magnétique.

### Q3
> [!INDICATION]
> Écrire le bilan des forces dans le plasma immobile et le projeter selon la surface. Comparer deux points situés à la même altitude.

> [!INDICATION]
> Pour passer de la pression à la température, chercher ce qui fixe le nombre de particules par unité de volume.

#### Solution

Sur un volume $\mathrm d\tau$ s'exercent la force de pression, la force magnétique de Q2 et le poids. Leur somme nulle impose

$$\vec\nabla\left(p+\frac{B^2}{2\mu_0}\right)=\rho_s\vec g.$$

La pesanteur est verticale dans la géométrie locale. La dérivée de la parenthèse dans toute direction tangente à la surface est donc nulle. On compare l'extérieur et le centre de la tache **sur cette même surface**, de sorte que

$$p_{\rm int}+\frac{B_{\rm int}^2}{2\mu_0}=p_{\rm ext}.$$

La pression extérieure vaut $1{,}3\times10^5\ \mathrm{Pa}$. Le terme magnétique associé à $0{,}5\ \mathrm T$ vaut $0{,}5^2/(8\pi\times10^{-7})$ en pascals, soit près d'un bar. Il reste

$$\boxed{p_{\rm int}\simeq3{,}1\times10^4\ \mathrm{Pa}\simeq0{,}31\ \mathrm{bar}}$$

Dans le plasma d'hydrogène complètement ionisé, à chaque proton correspond un électron. Comme la masse volumique est la même, la densité numérique de protons, et donc celle de l'ensemble des particules, ne change pas. Avec $p=(n_p+n_e)k_{\rm B}T$, la température est proportionnelle à la pression :

$$\boxed{T_{\rm int}=T_s\left(1-\frac{B_{\rm int}^2}{2\mu_0p_{\rm ext}}\right)\simeq1{,}3\times10^3\ \mathrm K}$$

> [!PIEGE]
> Ce n'est pas la pression du gaz qui est uniforme sur la surface. Ce n'est pas non plus la pression totale qui est indépendante de l'altitude si l'on conserve la pesanteur.

### Q4
> [!INDICATION]
> Comparer des puissances **par unité d'aire** avant de se demander si la tache est sombre. Quelle constante disparaît dans le quotient ?

#### Solution

Les deux régions sont traitées comme des corps noirs. Le quotient des flux est la quatrième puissance du quotient des températures. Q3 ayant relié ce dernier à un quotient de pressions,

$$\boxed{\frac{\phi_{\rm int}}{\phi_{\rm ext}}=\left(1-\frac{B_{\rm int}^2}{2\mu_0p_{\rm ext}}\right)^4\simeq3{,}0\times10^{-3}}$$

À aire égale, le centre de la tache émet donc, dans ce modèle, environ trois millièmes de ce qu'émet la surface normale. **Sombre ne veut pas dire non rayonnant** : c'est la comparaison avec la photosphère voisine qui donne le contraste. La valeur numérique dépend notamment de l'hypothèse de masse volumique uniforme.

## I.B — Les boucles magnétiques

### Q5
> [!INDICATION]
> Examiner le signe de la dérivée de la pression magnétique. Dans quel sens agit une force opposée à ce gradient ?

#### Solution

La pression magnétique est plus élevée près de l'axe qu'en périphérie. Plus précisément, là où $B'(r)<0$, la force volumique radiale de Q2 est

$$f_r=-\frac{B(r)B'(r)}{\mu_0}>0.$$

Cette force pousse la matière **vers l'extérieur du tube**. C'est une tendance à la dilatation, non une affirmation que le tube se dilate effectivement en présence d'autres forces.

### Q6
> [!INDICATION]
> Reprendre les symétries d'une distribution cylindrique de courant axial. Choisir un contour sur lequel la circulation du champ se calcule sans connaître sa dépendance en $r$.

> [!INDICATION]
> Le disque de rayon $r+\mathrm dr$ contient un peu plus de courant que celui de rayon $r$. Exprimer cet excédent de deux façons.

#### Solution

On néglige les extrémités du tube. L'invariance par rotation et par translation laisse une dépendance en $r$ seul. Un plan passant par l'axe est plan de symétrie des courants axiaux ; le champ magnétique, vecteur axial, est normal à ce plan. On a donc $\vec B_t=B_\theta(r)\hat u_\theta$.

On oriente le contour circulaire de rayon $r$ selon $\hat u_\theta$, et le disque correspondant selon $\hat u_z$. Le théorème d'Ampère donne $2\pi r B_\theta=\mu_0 I(r)$, soit

$$\boxed{\vec B_t=\frac{\mu_0 I(r)}{2\pi r}\hat u_\theta}$$

Pour retrouver la densité locale de courant, on peut partir de sa définition intégrale :

$$I(r)=\int_0^r j_t(s)\,2\pi s\,\mathrm ds.$$

La dérivation donne $j_t(r)=I'(r)/(2\pi r)$. La force correspondant au couple « courant axial, champ orthoradial » est $\mathrm d\vec F_t=j_t\hat u_z\times\vec B_t\,\mathrm d\tau$. Dans la base cylindrique directe, ce produit est dirigé suivant $-\hat u_r$ pour $I$ et $I'$ positifs :

$$\boxed{\mathrm d\vec F_t=-\frac{\mu_0 I(r)I'(r)}{4\pi^2r^2}\,\mathrm d\tau\,\hat u_r}$$

Le courant axial tend donc à **resserrer le tube**. Cette action est de sens opposé à celle de Q5.

> [!PIEGE]
> $I(r)$ est le courant **enlacé par le contour**, pas nécessairement le courant total du tube. Remplacer d'emblée $I(r)$ par $I(R)$ à l'intérieur ferait perdre la densité locale $j_t(r)$.

### Q7
> [!INDICATION]
> Construire les deux vecteurs totaux avant de faire le produit vectoriel. Combien de composantes de force restent-elles ?

#### Solution

Il faut associer à chaque champ le courant qui le crée, puis superposer :

| Composante | Courant | Champ |
|---|---|---|
| Orthoradiale | $j_\theta=-B'(r)/\mu_0$ | $B_\theta=\mu_0 I(r)/(2\pi r)$ |
| Axiale | $j_z=j_t(r)$ | $B_z=B(r)$ |

Les produits entre composantes de même direction sont nuls. Dans le sens radial positif, il reste la contribution $j_\theta B_z$ de Q5 et la contribution $-j_zB_\theta$ de Q6. Si les deux actions se compensent,

$$\boxed{j_\theta B_z=j_z B_\theta}$$

Cette égalité annule **tout** le produit vectoriel, puisqu'il n'a pas d'autre composante. La densité de courant totale est donc colinéaire au champ magnétique total. Il n'est pas nécessaire de diviser par une composante, qui pourrait s'annuler sur l'axe.

> [!METHODE]
> Préciser de quel équilibre on parle. L'équilibre *magnétique* étudié ici impose une force de Laplace nulle. Dans un équilibre plus général tel que celui de Q3, un gradient de pression peut compenser une force de Laplace non nulle.

### Q8
> [!INDICATION]
> Suivre une ligne de champ depuis son premier pied. Que devrait faire sa composante verticale pour que la ligne revienne sur la surface ?

> [!INDICATION]
> Distinguer un changement de direction de la vitesse d'un changement d'énergie cinétique.

#### Solution

Le modèle est construit autour d'un axe droit, avec invariance suivant $z$ et avec $B_z>0$. Suivant une ligne de champ orientée dans le sens de $\vec B$, l'altitude ne peut alors que croître. La composante orthoradiale ajoutée à Q6 permet de s'enrouler autour de l'axe, mais pas de revenir à une altitude déjà traversée. Il faut **autoriser un axe courbe et un champ dont l'orientation change le long du tube**. Aux deux pieds de l'arche, les composantes normales à la surface sont de signes opposés.

Une particule dont la vitesse change de direction est accélérée, même si sa vitesse en norme reste constante. La stationnarité d'un champ n'interdit pas une trajectoire courbe. En revanche, si l'on veut expliquer une variation de la **norme** de la vitesse, la puissance de $q\vec v\times\vec B$ est nulle : une autre action, par exemple celle d'un champ électrique, doit travailler. Une évolution temporelle du champ peut notamment faire intervenir l'induction. Le bilan macroscopique de Q7 n'est pas une équation du mouvement individuel des particules.

## Partie II — Modes de vibration des étoiles

Le tuyau sert à comprendre la quantification d'une onde confinée. Dans l'étoile, les limites de propagation ne sont pas nécessairement des parois : elles peuvent provenir d'un changement de signe du carré du nombre d'onde radial.

## II.A — Ondes acoustiques dans un fluide à une dimension

### Q9
> [!INDICATION]
> Il y a trois inconnues de perturbation. Inventorier une loi de conservation, une loi de dynamique et une loi thermodynamique.

> [!INDICATION]
> Linéariser autour du repos avant de dériver les équations. Dériver l'une en temps, l'autre en espace, de manière à éliminer la même dérivée mixte de la vitesse.

#### Solution

Le tuyau est de section constante et le mouvement est supposé uniforme sur chaque section. On néglige la viscosité, les transferts thermiques pendant l'oscillation et toute force volumique axiale. Les compressions sont supposées réversibles et adiabatiques, donc isentropiques. Les perturbations de pression et de masse volumique sont petites devant leurs valeurs d'équilibre et $|v_1|\ll c$.

**Conservation de la masse.** Dans $\partial_t\rho+\partial_x(\rho v)=0$, le produit $\rho_1v_1$ est du second ordre. Il reste

$$\partial_t\rho_1+\rho_0\partial_xv_1=0.$$

**Dynamique.** Dans l'équation d'Euler, l'accélération convective $v_1\partial_xv_1$ est du second ordre, tout comme $\rho_1\partial_t v_1$ dans la force d'inertie volumique. Comme $p_0$ est uniforme,

$$\rho_0\partial_t v_1=-\partial_xp_1.$$

**Fermeture thermodynamique.** Sur l'isentrope de l'état de repos, la définition de $\chi_S$ donne au premier ordre

$$\rho_1=\rho_0\chi_S p_1.$$

La continuité, dérivée en temps, contient $\rho_0\partial_x\partial_t v_1$. La dynamique, dérivée en espace, identifie ce terme à $-\partial_x^2p_1$. En remplaçant enfin $\rho_1$, on obtient

$$\boxed{\partial_t^2p_1-c^2\partial_x^2p_1=0}$$

avec

$$\boxed{c=\frac{1}{\sqrt{\rho_0\chi_S}}}$$

> [!METHODE]
> Le mécanisme apparaît déjà dans les équations couplées : un gradient de pression accélère le fluide ; une convergence de la vitesse le comprime et augmente la pression. À masse volumique fixée, plus le fluide est compressible, plus la célérité est faible.

### Q10
> [!INDICATION]
> Une paroi rigide interdit un mouvement, tandis qu'un réservoir ouvert impose une grandeur thermodynamique. Exprimer ces deux contraintes pour les perturbations.

> [!INDICATION]
> Pour un mode harmonique, retrouver la vitesse à partir du gradient de pression, puis appliquer les deux conditions aux limites à tout instant.

#### Solution

En $x=0$, l'imperméabilité de la paroi impose une vitesse normale nulle, ici $v_1(0,t)=0$. En $x=L$, on néglige les effets de rayonnement et de correction d'extrémité : la pression est celle de l'extérieur, $p_0$. C'est donc la **surpression** $p_1(L,t)$ qui s'annule.

Un mode propre résulte de la superposition d'ondes de même pulsation progressant en sens opposés. On peut aussi séparer $p_1=X(x)F(t)$ dans l'équation d'onde. Pour $F(t)=\cos(\omega t)$ par choix de phase temporelle, on trouve $X''+(\omega/c)^2 X=0$. Sa solution sinusoïdale générale, d'amplitude $P$, conduit à

$$p_1=P\cos(\omega t)\cos(kx+\phi).$$

On a nommé l'amplitude $P$ pour ne pas la confondre avec la pression au repos $p_0$. La dispersion est $\omega^2=c^2k^2$. L'équation d'Euler donne une accélération proportionnelle à $+k\cos(\omega t)\sin(kx+\phi)$. Sans composante de vitesse stationnaire, l'intégration donne

$$\boxed{v_1=\frac{Pk}{\rho_0\omega}\sin(\omega t)\sin(kx+\phi)}$$

Au fond fermé, $\sin\phi=0$ ; le choix $\phi=0$ suffit puisque le signe de $P$ est libre. À l'ouverture, il faut $\cos(kL)=0$. Ainsi,

$$k_nL=\frac{(2n+1)\pi}{2},\qquad n=0,1,2,\ldots$$

En passant de la pulsation à la fréquence,

$$\boxed{f_n=\frac{(2n+1)c}{4L}}$$

Le fondamental a une longueur d'onde $4L$. Les longueurs admises du tube, pour un $k$ donné, correspondent à un nombre impair de quarts de longueur d'onde. Deux fréquences consécutives sont séparées de **$c/(2L)$**, indépendamment du rang, bien que le fondamental vaille $c/(4L)$.

### Q11
> [!INDICATION]
> Placer d'abord le nœud ou le ventre imposé à chaque bout. À partir du fond fermé, avancer par quarts de longueur d'onde et noter les changements de signe.

#### Solution

Avec la numérotation de Q10, $n=1$ correspond à trois quarts de longueur d'onde dans le tube, $n=2$ à cinq quarts. Pour chaque mode, prenons un instant où $\omega_nt=\pi/4$ : les deux facteurs temporels sont non nuls et de même signe. Les deux profils, chacun divisé par son maximum en valeur absolue à cet instant, sont alors

$$P_n(x)=\cos(k_nx),$$

$$V_n(x)=\sin(k_nx).$$

Schéma des deux profils sur les mêmes axes normalisés : **●** pour la pression, **·** pour la vitesse, **×** lorsque les deux tracés se rencontrent. La ligne horizontale est le niveau zéro.

```text
n = 1
+1 |●       ·
   |  ●   ·   ·
   |    ×       ·
   |  ·   ●       ·
 0 |·-------●-------·-------●
   |          ●       ·   ●
   |            ●       ×
   |              ●   ●   ·
-1 |                ●       ·
    0       1/3     2/3     1   x/L

n = 2
+1 |●       ·                       ●       ·
   |  ●   ·   ·                   ●   ●   ·
   |    ×       ·               ●       ×
   |  ·   ●       ·           ●       ·   ●
 0 |·-------●-------·-------●-------·-------●
   |          ●       ·   ●       ·
   |            ●       ×       ·
   |              ●   ●   ·   ·
-1 |                ●       ·
    0       1/5     2/5     3/5     4/5     1   x/L
```

On peut vérifier le tracé sans calcul : pour $n=2$, la pression s'annule en $L/5$, $3L/5$ et $L$ ; la vitesse s'annule en $0$, $2L/5$ et $4L/5$. À un autre instant, chaque profil garde ses nœuds mais est multiplié par son propre facteur temporel.

> [!PIEGE]
> Le décalage spatial des nœuds ne remplace pas la quadrature temporelle. Si l'on choisit $\omega_nt=0$, la vitesse est nulle dans **tout** le tuyau à cet instant : ce n'est pas un bon instant pour dessiner simultanément les deux profils.

## II.B — Ondes mécaniques dans une étoile

### Q12
> [!INDICATION]
> Comparer des grandeurs de même convention : la figure porte des fréquences et l'équation fait intervenir une pulsation. Rapprocher ensuite le terme de Lamb du nombre d'onde horizontal donné.

> [!INDICATION]
> Lire l'équation radiale comme l'équation d'un oscillateur où la variable indépendante est $r$. Que se passe-t-il lorsque le coefficient de $\xi_r$ change de signe ?

#### Solution

Posons $f=\omega/(2\pi)$. Le coefficient de l'équation radiale est

$$k_r^2=\frac{\omega^2}{c^2}\left(1-\frac{N^2}{f^2}\right)\left(1-\frac{S_\ell^2}{f^2}\right).$$

À haute fréquence devant $N$, seule la seconde parenthèse doit être conservée. Or les définitions de l'épreuve donnent $2\pi S_\ell=ck_h$. Par conséquent,

$$k_r^2\simeq\frac{\omega^2}{c^2}-k_h^2.$$

Lorsque la différence est positive, $k_r\simeq\sqrt{\omega^2/c^2-k_h^2}$. En ajoutant $k_h^2$, on fait apparaître la **même dispersion acoustique** que dans le tuyau, mais avec la norme du vecteur d'onde tridimensionnel :

$$\boxed{\omega^2\simeq c(r)^2k(r)^2}$$

Localement, si les coefficients varient peu à l'échelle d'une longueur d'onde, $\xi_r''+k_r^2\xi_r=0$ a des solutions sinusoïdales pour $k_r^2>0$. Pour $k_r^2<0$, elles sont de type exponentiel : l'onde ne se propage pas radialement. Dans le régime considéré, il faut donc **$f>S_\ell(r)$** ; un passage par l'égalité marque une limite de la description propagative.

**Lecture pour $\ell=5$.** Tracer une horizontale à $1\ \mathrm{mHz}$, sélectionner la courbe en pointillé $S_5$ et retenir le segment où cette courbe est sous l'horizontale. Vérifier aussi que l'on est du côté $f>N$ du profil continu pour la branche acoustique. La limite interne fixée par Lamb se lit au croisement, c'est-à-dire à la solution de

$$\frac{\sqrt{30}\,c(r_1)}{r_1}=10^{-3}\ \mathrm{Hz}.$$

On lit ensuite la limite externe de la cavité, qui est $R_\odot$ si la zone admissible se prolonge jusqu'au bord du modèle. **L'extraction conserve les noms de courbes, pas les abscisses des croisements.** Ni une valeur de $r_1/R_\odot$ ni un second croisement chiffré ne peuvent être lus sur ce support.

> [!METHODE]
> L'équation complète a deux branches à $k_r^2>0$ : deux parenthèses positives ou deux parenthèses négatives. Tester seulement le produit sans regarder **pourquoi** il est positif ne permet pas de distinguer une onde acoustique d'une onde de gravité.

### Q13
> [!INDICATION]
> Simplifier les deux facteurs de $k_r^2$ dans la cavité. Dans l'intégrale de phase, quelle grandeur est constante et quelle grandeur dépend encore de $r$ ?

#### Solution

Dans l'approximation de très haute fréquence, le nombre d'onde radial est $k_r\simeq\omega/c(r)$. La pulsation est celle d'un même mode dans toute l'étoile ; on peut la sortir de l'intégrale, contrairement à $1/c(r)$. Il est naturel de définir

$$\beta=\int_{r_1}^{r_2}\frac{\mathrm dr}{c(r)}.$$

Cette intégrale se mesure en secondes : c'est le temps de trajet acoustique radial entre les limites de la cavité dans cette approximation. La condition d'interférence constructive est $\omega\beta\simeq\pi(n+\alpha_p)$. Il en résulte

$$\boxed{f_{n,p}\simeq\frac{n+\alpha_p}{2\beta}}$$

Si le temps de traversée change peu d'un mode au suivant, la soustraction de deux fréquences successives élimine la phase $\alpha_p$ :

$$\boxed{\Delta f_p\simeq\frac{1}{2\beta}}$$

L'écart est l'inverse du **temps d'aller-retour**, comme $c/(2L)$ dans le tuyau. Il n'est pas rigoureusement constant : les bornes peuvent se déplacer avec $f$. Surtout, près d'une frontière où $f=S_\ell$ ou $f=N$, on ne peut pas remplacer par $1$ le facteur qui s'annule. Le calcul constitue une approximation de la phase accumulée dans l'essentiel de la cavité, pas une solution uniforme jusqu'aux points de retournement.

### Q14
> [!INDICATION]
> Reprendre le test des signes lorsque le facteur de Lamb est maintenant négatif. Sur le diagramme, faire monter l'horizontale représentant la fréquence.

> [!INDICATION]
> Soulever légèrement un élément de plasma sans échange de chaleur. Comparer sa densité, à la pression de son nouveau milieu, à celle de ce milieu.

#### Solution

Pour $\ell\geq1$ et $f\ll S_\ell$, le terme $1$ est négligeable **dans la parenthèse de Lamb**. Le signe moins qui reste est essentiel :

$$k_r^2\simeq k_h^2\left(\frac{N^2}{f^2}-1\right).$$

Une onde radiale localement oscillante demande donc **$f<N(r)$**, dans la zone où la condition sur $S_\ell$ est satisfaite. À fréquence donnée, il faut retenir la partie du profil stable de $N$ située au-dessus de l'horizontale $f$. Plus $f$ est petite, plus de couches peuvent satisfaire le critère. Lorsque $f$ se rapproche du maximum de $N$, seules les couches autour des plus grandes valeurs de $N$ restent admissibles. Au-dessus de ce maximum il n'y a pas de cavité de gravité. Ces ondes sondent essentiellement **l'intérieur radiatif stable** et non l'enveloppe convective. Les rayons des différents croisements ne sont pas accessibles dans la figure 2 extraite. Pour $\ell=0$, $S_0=0$ et le régime étudié n'existe pas.

**Force de rappel.** Prenons $g$ positif en norme et le déplacement $\eta$ positif vers l'extérieur. La parcelle a le temps de s'ajuster à la pression locale mais évolue adiabatiquement : sa variation relative de masse volumique est $p_0'\eta/(\gamma p_0)$. Le milieu environnant, lui, a une variation relative $\rho_0'\eta/\rho_0$. Ainsi,

$$\rho_{\rm par}-\rho_{\rm amb}\simeq\rho_0\left(\frac{p_0'}{\gamma p_0}-\frac{\rho_0'}{\rho_0}\right)\eta.$$

La résultante des forces de pression vaut, par hydrostatique de l'ambiance, $+\rho_{\rm amb}Vg\,\hat u_r$. Le poids est $-\rho_{\rm par}Vg\,\hat u_r$. En divisant la somme par la masse de la parcelle au premier ordre, on obtient

$$\ddot\eta\simeq-g\left(\frac{p_0'}{\gamma p_0}-\frac{\rho_0'}{\rho_0}\right)\eta.$$

Quand le coefficient entre parenthèses est positif, une parcelle soulevée redescend, une parcelle abaissée remonte. C'est la **flottabilité** qui permet les oscillations et, par couplage des mouvements du fluide, les ondes internes de gravité. Dans un milieu convectivement instable, la force amplifierait au contraire un petit déplacement.

> [!PIEGE]
> La seule présence d'un champ de pesanteur ne suffit pas. Il faut comparer la variation de densité **adiabatique de la parcelle** à la variation **réelle du milieu**. C'est leur différence qui donne le signe du rappel.

### Q15
> [!INDICATION]
> Dans la formule de Q14, prendre maintenant la limite où la fréquence est aussi très petite devant $N$. Repérer de quel côté de la fraction apparaît $f$ dans l'intégrale de phase.

#### Solution

Pour $f\ll N$ dans la cavité de gravité, Q14 donne

$$k_r\simeq k_h\frac{N}{f}.$$

Cette fois, réduire la fréquence **augmente** le nombre d'onde radial. Posons $J_\ell=\int_{r_3}^{r_4} k_h N\,\mathrm dr$, grandeur homogène à une fréquence. La phase accumulée vaut $J_\ell/f$ et la condition de résonance donne

$$f_{n,g}\simeq\frac{J_\ell}{\pi(n+\alpha_g)}.$$

À cavité pratiquement fixée, augmenter le rang de un n'ajoute donc pas un écart de fréquence constant. En revanche,

$$\boxed{T_{n,g}\simeq\frac{\pi}{J_\ell}(n+\alpha_g)}$$

L'espacement des **périodes** est $\pi/J_\ell$. Avec l'expression de $k_h$ du sujet, il vaut

$$\boxed{\Delta T_g\simeq\left(2\sqrt{\ell(\ell+1)}\int_{r_3}^{r_4} N(r)\,\frac{\mathrm dr}{r}\right)^{-1}}$$

Cette régularité est asymptotique et doit être recherchée pour une **même valeur de $\ell$**. Ce sont bien des ondes de gravité progressives qui se superposent pour former le mode $g$ stationnaire.

> [!METHODE]
> Partir de la phase plutôt que mémoriser deux lois d'espacement. Si $k_r$ est proportionnel à $f$, la quantification porte sur la fréquence ; s'il est proportionnel à $1/f$, elle porte sur la période.

### Q16
> [!INDICATION]
> Dans un fluide parfait, identifier la direction de la force exercée par une perturbation plane de pression. Comparer cette direction à la normale aux fronts d'onde.

#### Solution

Pensons à une onde plane qui avance vers la droite. De part et d'autre d'une tranche de fluide, la différence de pression l'accélère vers la droite ou vers la gauche, c'est-à-dire suivant la normale aux fronts d'onde. Les tranches se rapprochent et s'écartent alternativement : il y a compressions et dilatations, non cisaillement transverse.

En notation complexe pour une onde en $\exp[i(\vec k\cdot\vec r-\omega t)]$, l'équation d'Euler linéarisée confirme cette construction :

$$\rho_0\omega\vec v_1=p_1\vec k.$$

**L'onde acoustique dans un fluide homogène est longitudinale** : le déplacement oscillant des particules est parallèle à $\vec k$. Cela ne signifie pas que les particules sont transportées d'un bout à l'autre du milieu avec l'onde.

### Q17
> [!INDICATION]
> Isoler $\omega$ dans la dispersion de Q14 en gardant $k_r$ et $k_h$. Pour effectuer les dérivées partielles, se placer à un endroit donné de l'étoile.

> [!INDICATION]
> Calculer le produit scalaire de la vitesse de groupe avec le vecteur d'onde. Distinguer ensuite direction de l'énergie et direction du mouvement matériel.

#### Solution

La relation de basse fréquence de Q14 donne $k_r^2+k_h^2\simeq k_h^2N^2/f^2$. Si $k=(k_r^2+k_h^2)^{1/2}$, on en tire la dispersion locale

$$\omega\simeq2\pi N\frac{k_h}{k}.$$

Seule la direction de $\vec k$ intervient dans le quotient $k_h/k$. En gardant $N(r)$ fixé et en dérivant, on trouve les composantes

$$\begin{aligned}
\frac{\partial\omega}{\partial k_r}&\simeq-\frac{2\pi N k_h k_r}{k^3},\\
\frac{\partial\omega}{\partial k_h}&\simeq\frac{2\pi N k_r^2}{k^3}.
\end{aligned}$$

En multipliant la première par $k_r$ et la seconde par $k_h$, on obtient deux quantités opposées. Ainsi,

$$\boxed{\vec v_g\cdot\vec k\simeq0}$$

Le paquet d'ondes transporte donc l'énergie **dans le plan des fronts de phase**, et non suivant leur normale. Pour qualifier le mouvement des particules, on utilise aussi le caractère très peu compressif des ondes internes dans ce régime local : au premier ordre dominant, la divergence de la vitesse oscillante est négligeable, ce qui donne $\vec k\cdot\vec v_1\simeq0$ pour une onde plane locale. **L'onde de gravité est transverse dans cette approximation**, par opposition à l'onde de compression de Q16.

> [!PIEGE]
> $\vec v_1$ est la vitesse du fluide, $\vec v_g$ celle du paquet d'ondes. La dispersion seule établit l'orthogonalité de $\vec v_g$ et $\vec k$ ; assimiler systématiquement vitesse de groupe et vitesse des particules ne serait pas une preuve de polarisation.

### Q18
> [!INDICATION]
> Associer chaque fenêtre de fréquence à une branche de propagation. Pour la visibilité, se demander où se situe l'instrument par rapport à chacune des deux cavités.

> [!INDICATION]
> Avant de chercher une régularité parmi des raies, choisir l'axe pertinent et sélectionner des modes comparables.

#### Solution

Les modes de pression ont les fréquences les plus élevées des deux familles considérées. Le détail gradué de $2\,000$ à $4\,000\ \mu\mathrm{Hz}$, soit **$2$ à $4\ \mathrm{mHz}$**, est dans la bande caractéristique des modes $p$ solaires. On recherche les modes $g$ **bien plus bas en fréquence**, par exemple dans le détail autour de $220\ \mu\mathrm{Hz}$, soit $0{,}22\ \mathrm{mHz}$. Ces valeurs repèrent des fenêtres du spectre, pas un seuil de séparation valable en tout point de l'étoile.

Le signal mesuré provient des couches externes. Une onde acoustique pouvant s'y propager y produit un déplacement et une perturbation de pression appréciables ; **les modes $p$ ressortent le mieux**. Un mode $g$ peut être présent à l'intérieur sans donner un signal comparable : son amplitude décroît dans la zone évanescente séparant sa cavité de la surface.

La différence de visibilité est donc cohérente avec les domaines de propagation. Un autre test est de chercher, parmi les raies acoustiques de **même degré**, des fréquences presque équidistantes au sens de Q13. Des degrés différents peuvent donner des séries intercalées. Aux basses fréquences, il faudrait plusieurs modes $g$ identifiés pour tester la régularité **en période** de Q15 ; une raie isolée ne la démontrerait pas. Dans le texte extrait, les graduations des agrandissements subsistent, mais pas les tracés nécessaires à une mesure fiable des séparations ou des hauteurs de raies.

## Partie III — Modèle polytropique du Soleil

Le calcul s'effectue en deux temps : trouver la **forme** d'un profil adimensionné, puis lui rendre son échelle à l'aide de la masse et du rayon. Dans cette partie, $n$ est un indice **polytropique**, non un rang de mode, et $\xi$ est un rayon sans dimension.

### Q19
> [!INDICATION]
> Choisir une surface de Gauss sur laquelle le champ a une norme constante. Orienter son vecteur surface avant d'écrire le flux.

#### Solution

Pour une distribution sphérique, $\vec g$ est radial et dirigé vers le centre. Notons $g(r)$ sa norme ; alors $\vec g=-g(r)\hat u_r$. La surface de Gauss est la sphère de rayon $r$, dont la normale sortante vaut $\hat u_r$. L'intégrale de flux est donc négative :

$$-4\pi r^2 g(r)=-4\pi GM(r).$$

Seule compte la masse **intérieure** à cette sphère. Il vient

$$\boxed{g(r)=\frac{GM(r)}{r^2}}$$

L'équilibre d'un élément de fluide impose $-\vec\nabla p+\rho\vec g=\vec 0$. La pression décroît vers l'extérieur suivant

$$\boxed{\frac{\mathrm dp}{\mathrm dr}=-\frac{GM(r)\rho(r)}{r^2}}$$

### Q20
> [!INDICATION]
> Introduire la densité sous sa forme adimensionnée dans la loi polytropique. Identifier le facteur qui reste au centre.

#### Solution

Dans $p=K\rho^{1+1/n}$, la substitution $\rho=\rho_c\Psi^n$ donne

$$p=K\rho_c^{1+1/n}\Psi^{n(1+1/n)}.$$

L'exposant de $\Psi$ est $n+1$. Au centre, la densité vaut $\rho_c$ et la pression est par définition $p_c$. On a donc

$$\boxed{p_c=K\rho_c^{1+1/n}}$$

et **$p=p_c\Psi^{n+1}$** dans toute l'étoile modélisée.

### Q21
> [!INDICATION]
> Augmenter le rayon d'intégration de $\mathrm dr$. Quelle région contribue à l'augmentation de masse ?

#### Solution

La symétrie sphérique permet de sommer les masses des couches concentriques :

$$M(r)=\int_0^r 4\pi s^2\rho(s)\,\mathrm ds.$$

Le théorème fondamental de l'analyse donne

$$\boxed{M'(r)=4\pi r^2\rho(r)}$$

Autrement dit, lorsqu'on augmente le rayon, la masse ajoutée est celle de la coquille mince et non celle d'une sphère de densité uniforme $\rho(r)$. La formule $M(r)=(4\pi/3)r^3\rho(r)$ serait fausse pour une densité locale variable.

### Q22
> [!INDICATION]
> Exprimer $M$ au moyen du gradient de pression, puis dériver : la dérivée de $M$ est déjà connue. Faire cette élimination avant de changer de variable.

> [!INDICATION]
> Dans $(1/\rho)\,\mathrm dp/\mathrm dr$, que deviennent les puissances de $\Psi$ ? Suivre ensuite les deux facteurs de longueur dans l'opérateur radial.

#### Solution

La valeur centrale $\rho(0)=\rho_c$ correspond à $\Psi(0)=1$. À la surface du modèle sans atmosphère, la pression s'annule. La loi polytropique à indice positif impose alors $\rho=0$ et **$\Psi(\xi_s)=0$**. Au voisinage du centre, $M(r)$ est de l'ordre de $r^3$, donc $g$ de l'ordre de $r$ ; la pente de la pression s'annule au centre. Pour la solution régulière, **$\Psi'(0)=0$**.

L'équilibre hydrostatique donne $(r^2/\rho)\,\mathrm dp/\mathrm dr=-GM(r)$. Dérivons par rapport à $r$ et divisons par $r^2$ :

$$\frac{1}{r^2}\frac{\mathrm d}{\mathrm dr}\left(\frac{r^2}{\rho}\frac{\mathrm dp}{\mathrm dr}\right)=-4\pi G\rho.$$

C'est ici que le choix des puissances de $\Psi$ est utile. La dérivée de $\Psi^{n+1}$ est proportionnelle à $\Psi^n$, qui se simplifie avec le facteur de densité :

$$\frac{1}{\rho}\frac{\mathrm dp}{\mathrm dr}=(n+1)K\rho_c^{1/n}\frac{\mathrm d\Psi}{\mathrm dr}.$$

Avec $r=r_0\xi$, l'équation devient

$$\frac{(n+1)K\rho_c^{1/n}}{r_0^2}\frac{1}{\xi^2}\frac{\mathrm d}{\mathrm d\xi}\left(\xi^2\frac{\mathrm d\Psi}{\mathrm d\xi}\right)=-4\pi G\rho_c\Psi^n.$$

Pour ne laisser aucun coefficient devant $\Psi^n$ dans l'équation réduite, il faut choisir

$$\boxed{r_0^2=\frac{(n+1)K}{4\pi G}\rho_c^{1/n-1}}$$

Le rayon caractéristique est la racine positive. Après division par le coefficient commun, on obtient bien

$$\boxed{\frac{1}{\xi^2}\frac{\mathrm d}{\mathrm d\xi}\left(\xi^2\Psi'\right)+\Psi^n=0}$$

> [!METHODE]
> $r_0$ n'est pas le rayon de l'étoile. Il sert à normaliser l'équation ; c'est le **premier zéro** de sa solution régulière qui fixe ensuite le rayon physique $R_\odot=r_0\xi_s$.

### Q23
> [!INDICATION]
> Réutiliser l'expression de $M$ avant la dérivation faite à Q22. Traduire la pente physique en pente par rapport au rayon réduit, puis se placer à la surface.

#### Solution

L'équilibre lie directement la masse intérieure à une pente du profil :

$$M(r)=-\frac{(n+1)K\rho_c^{1/n}}{G}\,r^2\frac{\mathrm d\Psi}{\mathrm dr}.$$

De Q22, le préfacteur sans le signe moins est $4\pi\rho_c r_0^2$. D'autre part, $r^2\,\mathrm d\Psi/\mathrm dr=r_0\xi^2\Psi'(\xi)$. On dispose ainsi d'une expression qui ne nécessite pas de réintégrer la densité :

$$M(r)=-4\pi\rho_c r_0^3\xi^2\Psi'(\xi).$$

En prenant la limite à la surface depuis l'intérieur, on trouve $M_\odot=-4\pi\rho_c r_0^3\xi_s^2\Psi'_s$. La définition de la masse volumique moyenne donne par ailleurs $M_\odot=(4\pi/3)\bar\rho\,r_0^3\xi_s^3$. La comparaison élimine $r_0$ :

$$\boxed{\rho_c=-\frac{\xi_s}{3\Psi'_s}\bar\rho}$$

> [!PIEGE]
> $\Psi'_s$ est la dérivée par rapport à $\xi$, non par rapport à $r$. Elle est négative pour un profil qui atteint son premier zéro en décroissant. Omettre le signe moins donnerait une densité centrale négative.

### Q24
> [!INDICATION]
> Partir de la masse volumique moyenne. Le facteur de concentration utile est déjà fourni : il n'est pas nécessaire de déterminer séparément la pente de surface.

> [!INDICATION]
> Pour choisir la courbe de la figure 4, regarder l'exposant de la **pression en fonction de la masse volumique**, non celui de la densité en fonction de $\Psi$.

#### Solution

La première donnée de densité vient de la géométrie :

$$\bar\rho=\frac{3M_\odot}{4\pi R_\odot^3}\simeq1{,}4\times10^3\ \mathrm{kg\,m^{-3}}.$$

Pour le polytrope d'indice $10/3$, l'énoncé fournit directement $-\xi_s/(3\Psi'_s)=112$. Il en résulte une densité centrale nettement supérieure à la moyenne :

$$\boxed{\rho_c=112\bar\rho\simeq1{,}6\times10^5\ \mathrm{kg\,m^{-3}}}$$

L'inverse de l'indice est $3/10$ ; il faut donc choisir la courbe $x\mapsto x^{1,3}$. On entrerait dans l'abaque à l'abscisse représentant la valeur de $\rho_c$ en $\mathrm{kg\,m^{-3}}$. La fonction tracée étant explicitement donnée, son évaluation remplace la lecture graphique dans l'extrait : avec la densité avant arrondi, l'ordonnée vaut environ $5{,}6\times10^6$. Elle doit encore être multipliée par $K=4\times10^9$ en unités SI. D'où

$$\boxed{p_c=K\rho_c^{1,3}\simeq2{,}3\times10^{16}\ \mathrm{Pa}}$$

> [!METHODE]
> Pour contrôler de tête l'ordre de grandeur de l'abaque, écrire $x^{1,3}=x\,x^{0,3}$. Quand $x$ est un peu supérieur à $10^5$, le deuxième facteur est un peu supérieur à $10^{1,5}$, donc de l'ordre de quelques dizaines, pas de plusieurs milliers.

### Q25
> [!INDICATION]
> Choisir comme échantillon une mole de **toutes les particules libres**. Écrire d'un côté le bilan de charge, de l'autre la masse d'hydrogène et la masse d'hélium dans cet échantillon.

> [!INDICATION]
> Une fois les électrons éliminés de la somme des fractions en nombre, utiliser la fraction **massique** pour exprimer chacune des deux fractions ioniques au moyen de la masse molaire cherchée.

#### Solution

Un proton porte $+e$, un noyau d'hélium complètement ionisé $+2e$, un électron $-e$. Si $N_i$ désigne ici un nombre de particules, la neutralité impose $N_e=N_p+2N_{\rm He}$. En divisant par $N_e+N_p+N_{\rm He}$, on obtient

$$\boxed{x_e=x_p+2x_{\rm He}}$$

Puisque la somme des trois fractions en nombre vaut $1$, il vient $2x_p+3x_{\rm He}=1$. Les coefficients ont un sens simple : un noyau d'hydrogène fournit deux particules libres en comptant son électron, un noyau d'hélium en fournit trois.

Notons $\mathcal M$ la masse d'une mole du mélange, exprimée en masse molaire. La masse électronique est négligeable dans le bilan de masse, **mais pas le nombre d'électrons dans le bilan de pression**. En négligeant aussi l'écart de masse neutron-proton et le défaut de masse nucléaire pour ce comptage, la masse molaire des noyaux d'hélium vaut environ $4M_p$. Les bilans de masse par mole de mélange donnent

$$\begin{aligned}
M_p x_p&=(1-Y)\mathcal M,\\
4M_p x_{\rm He}&=Y\mathcal M.
\end{aligned}$$

En reportant les deux fractions en nombre dans la normalisation, on trouve

$$1=\frac{\mathcal M}{M_p}\left[2(1-Y)+\frac{3Y}{4}\right].$$

Par conséquent,

$$\boxed{\mathcal M=\frac{4M_p}{8-5Y}\simeq6{,}1\times10^{-4}\ \mathrm{kg\,mol^{-1}}}$$

Enfin, la quantité de matière totale par unité de volume vaut $\rho_c/\mathcal M$. L'équation des gaz parfaits, avec $R$ la constante molaire, donne $T_c=p_c\mathcal M/(\rho_cR)$. Pour limiter l'effet des arrondis, on peut réintroduire directement la pression polytropique :

$$\boxed{T_c=\frac{K\mathcal M}{R}\rho_c^{1/n}\simeq1{,}1\times10^7\ \mathrm K}$$

> [!METHODE]
> Vérifier la formule de mélange en supprimant l'hélium : pour $Y=0$, il vient $\mathcal M=M_p/2$. C'est bien la masse molaire moyenne d'un mélange comptant autant d'électrons que de protons, la masse étant pratiquement tout entière dans les protons.

### Q26
> [!INDICATION]
> Convertir la température centrale dans l'unité du seuil fourni. Distinguer la nature physique de la réaction et le nom de la chaîne qui domine.

#### Solution

Il s'agit de **fusion thermonucléaire** : par une succession de réactions, des noyaux d'hydrogène sont transformés en hélium et une partie de la masse est convertie en énergie. La chaîne PP et le cycle CNO ont ce bilan global, le second faisant intervenir le carbone, l'azote et l'oxygène comme catalyseurs.

Le seuil indiqué est $20\ \mathrm{MK}$, soit $2{,}0\times10^7\ \mathrm K$. La température calculée, environ $11\ \mathrm{MK}$, est en dessous : **la chaîne proton-proton domine**. « Domine » ne signifie pas que l'autre mécanisme est strictement absent.

## Bilan

- **Équilibre de surface.** Identifier les forces effectivement compensées. Q3 compare une pression thermique et une pression magnétique à même altitude ; Q7 compare deux contributions à la force magnétique. Ces deux équilibres ne sont pas interchangeables.
- **Ondes confinées.** Dans le tuyau, les conditions portent sur des grandeurs différentes aux deux extrémités. Dans l'étoile, commencer par déterminer où une phase radiale peut s'accumuler, puis appliquer la condition de résonance. C'est la dépendance de $k_r$ en $f$ qui explique la différence entre les peignes de fréquences et de périodes.
- **Observation.** Une amplitude faible à la surface ne prouve pas l'absence d'un mode à l'intérieur. Entre les deux peut se trouver une couche évanescente.
- **Structure stellaire.** La stratégie transposable de Q19–Q24 est d'éliminer la masse intérieure, de choisir une échelle qui simplifie l'équation, puis de retrouver la masse totale à partir de la pente au bord. Le dernier passage, de la pression à la température, demande une information supplémentaire : le nombre de particules libres par unité de masse.
