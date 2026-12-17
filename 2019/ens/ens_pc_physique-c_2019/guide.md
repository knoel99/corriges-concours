# ENS PC — Physique C 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, sans calculatrice, étudie comment détecter et caractériser des exoplanètes à partir de la lumière reçue sur Terre. Les 71 questions suivent trois démarches largement indépendantes.

- **Q1 à Q12.** Relier le champ électromagnétique au flux de rayonnement, puis passer du spectre du corps noir à la puissance collectée. Le théorème de Poynting, l’angle solide et les aires projetées sont les trois outils principaux.
- **Q13 à Q52.** Déduire la masse planétaire du mouvement périodique de l’étoile puis comprendre la mesure Doppler. La mécanique conduit à la fonction de masse et la diffraction explique le choix d’un réseau échelle blazé.
- **Q53 à Q71.** Exploiter la projection de l’orbite et les occultations pour mesurer rayons, périodes, inclinaisons et contraste de brillance. L’antitransit introduit une estimation de l’excentricité et un calcul de rapport signal sur bruit.

Les étapes courtes comme Q5 à Q9, Q13 à Q17, Q33 à Q34 ou Q65 à Q67 permettent de progresser avant de reprendre les calculs plus longs. Les résultats intermédiaires donnés par le sujet permettent de reprendre Q38 à Q44 ou Q60 à Q64 si une dérivation bloque. Pour les applications numériques, garder une ou deux décimales dans les rapports utiles, puis arrondir la grandeur finale à la précision du graphique ou du formulaire.

## Partie I — Préambule : quelques éléments de physique du rayonnement

Le théorème de Poynting donne un bilan local, tandis que les questions sur les photons imposent de choisir la bande spectrale et les directions que l’on compte. Pour passer de la brillance au flux d’une surface, garder le facteur de projection de la normale. La puissance reçue au loin suppose ensuite un deuxième calcul géométrique, lié à la distance de l’astre.

### Q1

> [!INDICATION]
> Repartir de la dépendance spatiale de l’onde plane. Quelle composante du champ électrique intervient dans sa divergence ?

> [!INDICATION]
> Fixer deux flèches orthogonales pour la propagation et le champ électrique, puis orienter la troisième avec la règle de la main droite.

#### Solution

Dans le repère du schéma, $\vec n$ pointe vers la droite et $\vec E$ vers le haut. L’équation (2) donne alors $\vec B$ sortant du plan de la page, représenté par ⊙.

~~~text
          E
          ↑
          ⊙ ───→ n
          B
~~~

La transversalité de $\vec E$ vient de $\operatorname{div}\vec E=0$ pour l’onde plane monochromatique. Lorsque les champs sont non nuls, **le triplet $(\vec n,\vec E,\vec B)$ est orthogonal direct**.

> [!METHODE]
> Pour un champ de la forme $\vec E(\vec n\cdot\vec r-ct)$, la divergence est la dérivée de $\vec n\cdot\vec E$ par rapport à l’argument. Dans une onde monochromatique de fréquence non nulle, une composante longitudinale constante en phase est exclue.

### Q2

> [!INDICATION]
> Appliquer l’identité du formulaire au produit vectoriel des deux champs en gardant l’ordre des termes.

> [!INDICATION]
> Reconnaître dans chaque produit scalaire la dérivée d’un carré. Tester ensuite le signe intégré sur un volume par lequel l’énergie ne fait que sortir.

#### Solution

L’identité vectorielle du formulaire et les deux équations de Maxwell faisant intervenir un rotationnel donnent

$$
\operatorname{div}\left(\frac{\vec E\times\vec B}{\mu_0}\right)
=-\frac{\vec B}{\mu_0}\cdot\frac{\partial\vec B}{\partial t}
-\varepsilon_0\vec E\cdot\frac{\partial\vec E}{\partial t}.
$$

En reconnaissant les dérivées temporelles des carrés, on obtient

$$
u=\frac{\varepsilon_0 E^2}{2}+\frac{B^2}{2\mu_0}.
$$

$$
\vec\Pi=\frac{\vec E\times\vec B}{\mu_0}.
$$

$$
\boxed{\frac{\partial u}{\partial t}+\operatorname{div}\vec\Pi=0}
$$

Avec la normale sortante, la forme intégrale est donc

$$
\frac{\mathrm d\mathcal E}{\mathrm dt}
=-\iint_\Sigma \vec\Pi\cdot\mathrm d\vec S .
$$

Le signe moins corrige celui de l’équation (4) du sujet.

> [!PIEGE]
> La normale sortante rend positif le flux qui quitte la région étudiée. Une source interne ajouterait un terme au bilan, mais ici le vide ne comporte ni charges ni courants.

### Q3

> [!INDICATION]
> Insérer l’expression du champ magnétique dans le produit vectoriel de Poynting. Utiliser la transversalité avant de simplifier le résultat.

> [!INDICATION]
> Comparer les parties électrique et magnétique de la densité d’énergie en utilisant la relation entre $c$ et les constantes du vide.

#### Solution

Le double produit vectoriel dans $\vec E\times(\vec n\times\vec E)$ se réduit à $E^2\vec n$, puisque $\vec E\cdot\vec n=0$. Ainsi,

$$
\boxed{\vec\Pi=\frac{E^2}{\mu_0 c}\vec n}
$$

$$
\boxed{\Pi=\frac{E^2}{\mu_0 c}}
$$

Comme $B=E/c$ et $\varepsilon_0\mu_0 c^2=1$, les contributions électrique et magnétique à $u$ sont égales. On obtient aussi

$$
\boxed{\Pi=cu}
$$

### Q4

> [!INDICATION]
> Remonter les rayons qui atteignent la surface pendant $\mathrm dt$ jusqu’à leur position initiale. Calculer le volume qu’ils balayaient en prenant une section orthogonale aux rayons.

#### Solution

Les rayons qui traversent la surface pendant $\mathrm dt$ occupent, à l’instant initial, le volume balayé en déplaçant la surface de $c\,\mathrm dt$ vers l’amont. En coupe, ce volume est un prisme droit pour la surface normale à $\vec n$, et un prisme oblique pour la surface inclinée.

~~~text
Surface normale à n              Surface inclinée
       n →                              n →
    ┌─────┐                         ┌─────┐
    │     │ dS                       \     \ dS
    └─────┘                           └─────┘
    c dt                              c dt
~~~

La section perpendiculaire au faisceau vaut $\mathrm dS$ dans le premier cas, et la projection $\mathrm dS\cos\theta$ dans le second, avec $\theta$ mesuré entre $\vec n$ et la normale orientée $\vec e$. En multipliant le volume élémentaire par $u$, on trouve respectivement

$$
\boxed{\mathrm dE=cu\,\mathrm dS\,\mathrm dt}
$$

$$
\boxed{\mathrm dE=cu\cos\theta\,\mathrm dS\,\mathrm dt}
$$

Pour un flux orienté, le signe de $\cos\theta$ indique le sens de la traversée.

> [!PIEGE]
> Si l’angle est donné par rapport au plan de la surface, c’est le complémentaire de l’angle avec la normale. Vérifier le facteur trigonométrique avec une surface qui regarde de face le faisceau.

### Q5

> [!INDICATION]
> Faire le bilan d’énergie par unité de volume dans une seule bande spectrale en comptant les photons. Sommer ensuite ces contributions.

#### Solution

En multipliant le nombre de photons par unité de volume dans la bande $\mathrm d\lambda$ par l’énergie d’un photon, puis en sommant sur le spectre, on trouve

$$
\boxed{u_\lambda=\frac{hc}{\lambda}n_\lambda}
$$

$$
\boxed{u=\int_0^\infty \frac{hc}{\lambda}n_\lambda\,\mathrm d\lambda}
$$

> [!METHODE]
> Une densité spectrale dépend de la variable de description choisie. Ici on multiplie par $\mathrm d\lambda$. Une densité par hertz aurait une expression différente, même si elle donne la même énergie totale.

### Q6

> [!INDICATION]
> Dans le calcul du volume balayé, ne compter que les photons appartenant à la bande considérée. Leur énergie individuelle dépend de la longueur d’onde centrale.

#### Solution

Dans Q4, on remplace $u$ par la contribution $u_\lambda\,\mathrm d\lambda$ de la bande spectrale considérée. Avec Q5,

$$
\boxed{\mathrm dE_\lambda
=\frac{hc^2}{\lambda}n_\lambda\cos\theta\,\mathrm dS\,\mathrm dt\,\mathrm d\lambda}
$$

### Q7

> [!INDICATION]
> Faire varier les deux angles sur leurs intervalles complets et intégrer l’élément d’angle solide donné par l’énoncé.

#### Solution

L’intégration couvre tous les azimuts et tous les angles polaires.

$$
\Omega_0=\int_0^{2\pi}\mathrm d\phi\int_0^\pi\sin\theta\,\mathrm d\theta
$$

L’intégrale polaire vaut $2$, l’intégrale azimutale vaut $2\pi$. Ainsi **$\Omega_0=4\pi\ \mathrm{sr}$**.

> [!METHODE]
> L’angle solide est l’aire découpée par le faisceau sur une sphère unité. Le facteur $\sin\theta$ représente le rayon du parallèle à la colatitude $\theta$.

### Q8

> [!INDICATION]
> Reprendre le décompte photonique de Q6 pour le seul ensemble de directions délimité par $\mathrm d\Omega$. Identifier le coefficient du produit des éléments différentiels.

#### Solution

Pour la contribution de directions comprise dans $\mathrm d\Omega$, la densité spectrale de photons à mettre dans Q6 est $N_\lambda(\theta,\phi)\,\mathrm d\Omega$. L’identification avec l’équation (6) donne

$$
\boxed{I_\lambda(\theta,\phi)=\frac{hc^2}{\lambda}N_\lambda(\theta,\phi)}
$$

### Q9

> [!INDICATION]
> Identifier ce qui subsiste dans l’énergie élémentaire après division par la surface, le temps et la largeur de bande. Intégrer cette quantité sur les directions.

#### Solution

Le flux orienté s’obtient en divisant l’équation (6) par $\mathrm dt\,\mathrm dS\,\mathrm d\lambda$ et en intégrant sur la sphère des directions.

$$
\boxed{F_\lambda=\int_0^{2\pi}\int_0^\pi I_\lambda(\theta,\phi)
\cos\theta\sin\theta\,\mathrm d\theta\,\mathrm d\phi}
$$

> [!PIEGE]
> Une même brillance contribue moins au flux surfacique quand les rayons sont rasants. Une direction entrante a une contribution négative au flux net à travers la surface orientée.

### Q10

> [!INDICATION]
> Traiter séparément les angles et la longueur d’onde. Dans l’intégrale spectrale, prendre l’argument de l’exponentielle comme nouvelle variable.

> [!INDICATION]
> Faire apparaître le jacobien du changement de variable. Vérifier les dimensions de la constante de Stefan à la fin du calcul.

#### Solution

Dans l’hémisphère sortant, $I_\lambda$ est constant sur les directions. Le facteur angulaire est

$$
2\pi\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm d\theta=\pi.
$$

Il vient

$$
\boxed{F_\lambda^+=\pi B_\lambda(T)}
$$

En intégrant la fonction de Planck sur les longueurs d’onde et en posant $x=hc/(\lambda kT)$, les bornes sont inversées et l’on obtient

$$
F=\frac{2\pi k^4 T^4}{h^3c^2}\int_0^\infty\frac{x^3}{\exp(x)-1}\,\mathrm dx .
$$

L’intégrale fournie dans l’énoncé vaut $\pi^4/15$. On en déduit

$$
\boxed{F=\sigma T^4}
$$

$$
\boxed{\sigma=\frac{2\pi^5 k^4}{15h^3 c^2}}
$$

Le formulaire donne un ordre de grandeur de $6\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}$ avec ses constantes arrondies, cohérent avec la valeur annoncée.

> [!METHODE]
> Le facteur angulaire du flux est celui de l’aire projetée, intégrée sur un hémisphère. Intégrer seulement l’angle solide donnerait un facteur deux trop grand.

### Q11

> [!INDICATION]
> Distinguer la surface qui émet et la surface apparente vue de loin. Choisir la première pour la puissance totale émise par l’astre.

#### Solution

Chaque élément de la sphère rayonne dans son hémisphère extérieur avec la même densité de flux. L’intégration sur la surface de l’astre donne

$$
\boxed{L=4\pi R^2\sigma T^4}
$$

$$
\boxed{L_\lambda=4\pi^2 R^2 B_\lambda(T)}
$$

### Q12

> [!INDICATION]
> Entourer l’astre d’une sphère de rayon $D$. Quel argument permet de répartir uniformément la luminosité sur cette sphère ?

> [!INDICATION]
> Appliquer le même bilan à une petite bande de longueurs d’onde avant d’y substituer le résultat de Q11.

#### Solution

Par symétrie sphérique, la puissance traverse uniformément une sphère de rayon $D$ centrée sur l’astre. Le petit détecteur perpendiculaire à la ligne de visée intercepte la fraction $S/(4\pi D^2)$ des luminosités. Avec Q11,

$$
\boxed{W=\frac{SR^2}{D^2}\sigma T^4}
$$

$$
\boxed{W_\lambda=\frac{\pi SR^2}{D^2}B_\lambda(T)}
$$

> [!METHODE]
> La luminosité est une puissance propre à la source. La puissance détectée dépend de la surface collectrice et de la dilution géométrique. Dans la suite, la photométrie normalisée éliminera les deux facteurs instrumentaux.

## Partie II — Détection par la méthode des vitesses radiales

Le mouvement orbital de l’étoile fournit un signal périodique dont le décalage des raies donne la composante radiale. La partie mécanique prédit la forme du signal. La partie optique explique comment le disperser sur un détecteur.

## II.1 — Réduction du problème de Kepler à deux corps

**Rappel de cours.** La quantité de mouvement totale d’un système isolé se conserve. Le repère barycentrique permet d’éliminer la translation commune aux deux astres et de garder un seul vecteur relatif.

### Q13

> [!INDICATION]
> Tracer le vecteur $\vec r$ et les deux forces avant d’écrire la deuxième loi de Newton. Chaque astre est attiré vers l’autre.

#### Solution

Le vecteur $\vec r$ est dirigé de l’étoile vers la planète. L’attraction gravitationnelle et le principe des actions réciproques donnent

$$
\boxed{M\ddot{\vec R}_E=\frac{GMm}{r^3}\vec r}
$$

$$
\boxed{m\ddot{\vec R}_P=-\frac{GMm}{r^3}\vec r}
$$

### Q14

> [!INDICATION]
> Écrire la définition pondérée du barycentre, avec le même point d’origine pour toutes les positions.

#### Solution

La définition du centre de masse donne

$$
\boxed{\vec R_C=\frac{M\vec R_E+m\vec R_P}{M+m}}
$$

### Q15

> [!INDICATION]
> Additionner les bilans de quantité de mouvement. Identifier la quantité qui s’annule grâce au caractère isolé du système.

#### Solution

La somme des équations de Q13 s’écrit

$$
(M+m)\ddot{\vec R}_C=\vec 0.
$$

**Le centre de masse a donc une vitesse constante.** Dans un référentiel galiléen en translation à cette vitesse, sa position est fixe.

> [!METHODE]
> Les forces internes produisent des accélérations individuelles, mais leur résultante est nulle. Le référentiel du centre de masse est galiléen dès lors qu’il est en translation uniforme par rapport au référentiel de départ.

### Q16

> [!INDICATION]
> Isoler les deux positions grâce à la définition du vecteur relatif et à la relation barycentrique. Vérifier ensuite les signes dans le référentiel centré en $C$.

#### Solution

Avec $M_t=M+m$, on résout la relation barycentrique et la définition de $\vec r$.

$$
\boxed{\vec R_E=\vec R_C-\frac{m}{M_t}\vec r}
$$

$$
\boxed{\vec R_P=\vec R_C+\frac{M}{M_t}\vec r}
$$

En prenant $C$ pour origine, il vient

$$
\boxed{\vec r_E=-\frac{m}{M_t}\vec r}
$$

$$
\boxed{\vec r_P=\frac{M}{M_t}\vec r}
$$

### Q17

> [!INDICATION]
> Soustraire les deux accélérations en conservant l’ordre planète moins étoile. Choisir le facteur multiplicatif qui fait réapparaître la force gravitationnelle.

> [!INDICATION]
> Se demander quelles données permettent de reconstruire séparément les deux trajectoires une fois le mouvement relatif intégré.

#### Solution

On soustrait l’accélération de $E$ de celle de $P$.

$$
\ddot{\vec r}=-\frac{GM_t}{r^3}\vec r.
$$

Avec la masse réduite $\mu=mM/M_t$, l’équation devient

$$
\boxed{\mu\ddot{\vec r}=\vec F}
$$

$$
\boxed{\vec F=-\frac{G\mu M_t}{r^3}\vec r}
$$

La résolution fournit $\vec r(t)$. Avec le mouvement uniforme de $C$, les expressions de Q16 donnent les deux trajectoires dans $(R)$. **Le problème se ramène au mouvement libre du centre de masse et à celui d’une particule fictive de masse $\mu$ dans un champ de force centrale.**

> [!METHODE]
> La masse qui intervient dans l’accélération relative est la masse totale. La masse réduite sert à écrire cette même équation sous la forme d’une loi de Newton pour une seule particule.

## II.2 — Résolution du mouvement relatif

**Rappel de cours.** Sous une force centrale, le moment cinétique est conservé. La force newtonienne est aussi conservative. Ces deux intégrales premières réduisent le mouvement plan à un bilan radial, puis le changement de variable en $1/r$ donne l’équation de l’orbite.

### Q18

> [!INDICATION]
> Intégrer l’opposé de la composante radiale de la force par rapport à $r$. Fixer la constante avec une référence à grande distance.

#### Solution

La composante radiale de la force vaut $-\mathrm dE_p/\mathrm dr$. Il faut donc intégrer

$$
\frac{\mathrm dE_p}{\mathrm dr}=\frac{G\mu M_t}{r^2}.
$$

En choisissant l’énergie potentielle nulle à l’infini, on obtient

$$
\boxed{E_p(r)=-\frac{G\mu M_t}{r}}
$$

### Q19

> [!INDICATION]
> Calculer le moment de la force par rapport au centre. Chercher ensuite ce que l’orthogonalité du rayon vecteur au moment cinétique impose à chaque instant.

#### Solution

Le théorème du moment cinétique donne

$$
\frac{\mathrm d\vec L}{\mathrm dt}=\vec r\times\vec F.
$$

Le produit vectoriel s’annule pour la force centrale. Comme $\vec r$ et $\vec v$ sont orthogonaux à $\vec L$ qui est constant, **le mouvement est plan, dans le plan passant par $C$ et orthogonal à $\vec L$** si $\vec L\ne\vec 0$. Dans le cas $\vec L=\vec 0$, le mouvement est radial.

> [!PIEGE]
> Le raisonnement par un vecteur normal au plan suppose un moment cinétique non nul. Si celui-ci s’annule, la vitesse reste colinéaire au rayon vecteur tant que le centre de force n’est pas atteint.

### Q20

> [!INDICATION]
> Décomposer la vitesse dans la base cylindrique. Repérer la composante dont le produit vectoriel avec le rayon vecteur est non nul.

#### Solution

Dans le plan $z=0$, la vitesse s’écrit

$$
\vec v=\dot r\,\vec e_r+r\dot\theta\,\vec e_\theta.
$$

Dans $\vec r\times\mu\vec v$, seule la composante orthoradiale contribue, suivant $\vec e_z$. On en déduit

$$
\boxed{L=\mu r^2\dot\theta}
$$

### Q21

> [!INDICATION]
> Séparer les deux contributions à l’énergie cinétique dans le plan. Éliminer la vitesse angulaire avec l’intégrale première de Q20.

#### Solution

La force étant conservative, l’énergie mécanique est constante.

$$
E=\frac{\mu}{2}\left(\dot r^2+r^2\dot\theta^2\right)+E_p(r).
$$

En éliminant $\dot\theta$ grâce à Q20,

$$
\boxed{E=\frac{\mu}{2}\dot r^2+E_{p,\mathrm{eff}}(r)}
$$

$$
\boxed{E_{p,\mathrm{eff}}(r)=E_p(r)+\frac{L^2}{2\mu r^2}}
$$

> [!METHODE]
> Après élimination du mouvement angulaire, l’énergie radiale ressemble à celle d’un mouvement à une dimension. Cette représentation isole la barrière à courte distance due au moment cinétique.

### Q22

> [!INDICATION]
> Comparer les limites du potentiel aux deux extrémités du domaine puis étudier le signe de sa dérivée.

> [!INDICATION]
> Déplacer mentalement une droite horizontale d’énergie fixée sur le graphe. Dans quelles régions la vitesse radiale au carré reste-t-elle admissible ?

#### Solution

Pour $L>0$, on note $V(r)=E_{p,\mathrm{eff}}(r)$. Sa dérivée vaut

$$
V'(r)=\frac{G\mu M_t r-L^2/\mu}{r^3}.
$$

$V$ tend vers $+\infty$ en $0^+$, décroît jusqu’à son unique minimum puis remonte vers zéro par valeurs négatives. L’abscisse du minimum est

$$
r_c=\frac{L^2}{G\mu^2M_t}.
$$

~~~text
V(r)
 ↑ ╲
 │  ╲
0┼───╲───────────────────────────────────→ r
 │    ╲                       ╭─────────
 │     ╰────╮          ╭─────╯
 │          ╰──────────╯
~~~

Les rayons accessibles vérifient $V(r)\leq E$. En dessous du minimum, aucun mouvement n’est possible. Au minimum, le rayon est constant et l’orbite est circulaire. Entre le minimum et zéro, deux rayons de rebroussement bornent le mouvement, qui décrit une ellipse d’après Q24. Pour $E=0$ ou $E>0$, le domaine accessible s’étend jusqu’à l’infini. La formule de la conique de Q24, prolongée à ces énergies, donne respectivement une parabole et une hyperbole. L’orbite est bornée pour

$$
\boxed{E\in\bigl[V(r_c),0\bigr[}
$$

### Q23

> [!INDICATION]
> Chercher les rayons où la vitesse radiale s’annule. Avec la nouvelle variable, faire apparaître un trinôme et interpréter son discriminant.

#### Solution

Aux extrema du rayon, $\dot r=0$. Avec $u=1/r$, l’égalité $E=E_{p,\mathrm{eff}}$ devient

$$
\frac{L^2}{2\mu}u^2-G\mu M_tu-E=0.
$$

On introduit

$$
\boxed{p=\frac{L^2}{G\mu^2M_t}}
$$

$$
\boxed{e=\sqrt{1+\frac{2EL^2}{G^2\mu^3 M_t^2}}}
$$

Les racines du trinôme sont $(1+e)/p$ et $(1-e)/p$. La plus grande racine donne le plus petit rayon.

$$
\boxed{r_{\min}=\frac{p}{1+e}}
$$

$$
\boxed{r_{\max}=\frac{p}{1-e}}
$$

Pour une orbite bornée, **$0\leq e<1$**. Le cas $e=0$ correspond au minimum de l’énergie potentielle effective et $e$ tend vers $1$ lorsque $E$ tend vers $0$ par valeurs négatives.

> [!PIEGE]
> Le rayon minimal correspond à la plus grande valeur de son inverse. Tester les expressions dans le cas où les deux rayons coïncident.

### Q24

> [!INDICATION]
> Exprimer la dérivée temporelle de $r$ à partir de la dérivée angulaire de $u$ et de la relation sur le moment cinétique.

> [!INDICATION]
> Dériver l’équation d’énergie par rapport à l’angle. Repérer les points qui nécessitent un argument de continuité avant d’utiliser les conditions au périastre.

#### Solution

En notant $u'=\mathrm du/\mathrm d\theta$, on combine $\dot\theta=Lu^2/\mu$ et $\mathrm dr/\mathrm d\theta=-u'/u^2$.

$$
\dot r=-\frac{L}{\mu}u'.
$$

L’énergie prend donc la forme demandée,

$$
E=A_0(u')^2+A_1u^2+A_2u,
$$

avec

$$
\boxed{A_0=\frac{L^2}{2\mu}}
$$

$$
\boxed{A_1=\frac{L^2}{2\mu}}
$$

$$
\boxed{A_2=-G\mu M_t}
$$

Sur une orbite non circulaire, on dérive par rapport à $\theta$ et on divise par $u'$ entre les apsides. Le résultat se prolonge aux apsides par continuité. Il est aussi satisfait sur l’orbite circulaire, où $u=1/p$.

$$
u''+u=\frac{1}{p}.
$$

La grandeur $u-1/p$ vérifie l’équation de l’oscillateur harmonique en $\theta$. Au périastre, $u(0)=(1+e)/p$ et $u'(0)=0$. Il vient

$$
u(\theta)=\frac{1+e\cos\theta}{p}.
$$

$$
\boxed{r(\theta)=\frac{p}{1+e\cos\theta}}
$$

Pour $0<e<1$, c’est une ellipse dont $C$ est un foyer.

> [!METHODE]
> La variable indépendante de l’oscillateur est l’angle orbital. Le terme constant de l’équation fixe la valeur moyenne autour de laquelle oscille $u$.

### Q25

> [!INDICATION]
> Partir de la coïncidence des rayons extrêmes. Utiliser ensuite la conservation du moment cinétique pour calculer les deux vitesses demandées.

#### Solution

Pour une orbite circulaire, $e=0$ et le rayon vaut $p$.

$$
\boxed{r_0=\frac{L^2}{G\mu^2 M_t}}
$$

Le moment cinétique conservé donne un module de vitesse constant, $v_0=L/(\mu r_0)$. En remplaçant $r_0$,

$$
\boxed{v_0=\frac{G\mu M_t}{L}}
$$

La vitesse angulaire vaut $L/(\mu r_0^2)$. C’est une constante qui s’exprime aussi par

$$
\boxed{\omega_0=\frac{G^2\mu^3 M_t^2}{L^3}}
$$

En intégrant,

$$
\boxed{\theta(t)=\theta_0+\omega_0t}
$$

### Q26

> [!INDICATION]
> Choisir la phase initiale sur le cercle à l’aide du signe de $x(0)$. Éliminer $L$ du produit de la pulsation et du rayon demandé.

#### Solution

Les conditions initiales placent la particule sur le demi-axe des $x$ positifs. On choisit $\theta_0=0$.

$$
\boxed{x(t)=r_0\cos(\omega_0t)}
$$

$$
\boxed{y(t)=r_0\sin(\omega_0t)}
$$

Avec $\omega_0=L/(\mu r_0^2)$, le produit $\omega_0^2r_0^3$ vaut $L^2/(\mu^2r_0)$, d’où

$$
\boxed{\omega_0^2r_0^3=GM_t}
$$

C’est la **troisième loi de Kepler**, avec la masse totale du système.

> [!METHODE]
> Sur une orbite circulaire, une vérification indépendante vient de l’égalité entre l’accélération centripète et l’accélération gravitationnelle relative.

## II.3 — Cinématique de l’étoile en présence d’une planète

La géométrie de projection relie le mouvement orbital à l’observation. Les deux vitesses barycentriques sont opposées en permanence. Leur rapport de modules est imposé par les masses, comme la conservation de la quantité de mouvement.

### Q27

> [!INDICATION]
> Reprendre les deux relations de position dans le repère barycentrique. Appliquer la même transformation aux deux coordonnées cartésiennes.

#### Solution

Les positions se déduisent de celle de $X$ par les homothéties de centre $C$ de Q16. Pour $\beta=m/M$, le rapport vaut $1/(1+\beta)$ pour la planète et $-\beta/(1+\beta)$ pour l’étoile.

$$
\boxed{x_P(t)=\frac{r_0}{1+\beta}\cos(\omega_0t)}
$$

$$
\boxed{y_P(t)=\frac{r_0}{1+\beta}\sin(\omega_0t)}
$$

$$
\boxed{x_E(t)=-\frac{\beta r_0}{1+\beta}\cos(\omega_0t)}
$$

$$
\boxed{y_E(t)=-\frac{\beta r_0}{1+\beta}\sin(\omega_0t)}
$$

### Q28

> [!INDICATION]
> Choisir l’instant initial de Q26, où les trois positions sont alignées avec $C$. Placer d’abord leurs abscisses, puis tracer les orbites de centre $C$.

#### Solution

Les trois trajectoires sont des cercles concentriques. On les trace dans le plan $Cxy$ de la figure 3, avec les rayons et positions initiales suivants.

| Point | Rayon du cercle (UA) | Abscisse initiale (UA) | Ordonnée initiale (UA) |
|---|---:|---:|---:|
| $E$ | $1/4$ | $-1/4$ | $0$ |
| $P$ | $3/4$ | $3/4$ | $0$ |
| $X$ | $1$ | $1$ | $0$ |

~~~text
                    y
                    ↑
             ╭──────┼──────╮         X : cercle extérieur
           ╱   ╭────┼────╮   ╲       P : cercle intermédiaire
          │   ╱   ╭─┼─╮   ╲   │      E : cercle intérieur
──────────┼──┼────E─C─┼────P──X──→ x
          │   ╲   ╰─┼─╯   ╱   │
           ╲   ╰────┼────╯   ╱
             ╰──────┼──────╯
~~~

$E$ et $P$ restent sur des demi-droites opposées. $P$ et $X$ restent sur la même demi-droite. Tous trois tournent dans le sens des $\theta$ croissants avec la même vitesse angulaire.

> [!METHODE]
> La particule fictive représente la séparation relative des astres. Son rayon est la somme des deux rayons barycentriques dans la configuration circulaire.

### Q29

> [!INDICATION]
> Décomposer le vecteur de visée dans la coupe du plan orbital relevée en figure 3. Une des composantes de la vitesse orbitale est perpendiculaire à cette coupe.

> [!INDICATION]
> Contrôler le signe avec un instant où l’étoile a une vitesse parallèle à $Cy$. Le signe de la vitesse radiale indique le sens du mouvement vu depuis l’observateur.

#### Solution

L’axe $Cx$ est perpendiculaire au plan de la vue de droite de la figure 3. Avec le sens positif dessiné pour $i$, on a

$$
\vec n=-\sin i\,\vec e_y+\cos i\,\vec e_z.
$$

La composante de $\vec v_E$ selon $\vec e_z$ est nulle. On dérive $y_E(t)$ et on projette sur $\vec n$.

$$
\boxed{v_\parallel(t)=\frac{m}{M_t}r_0\omega_0\sin i\cos(\omega_0t)}
$$

### Q30

> [!INDICATION]
> Relever le coefficient du cosinus et distinguer amplitude positive et coefficient signé.

> [!INDICATION]
> Élever l’amplitude au cube pour utiliser la loi de Kepler. Étudier la monotonie du membre qui contient $m$ si l’inclinaison est connue.

#### Solution

Le signal est un cosinus centré sur zéro lorsque $C$ est fixe. Il a pour période $T=2\pi/\omega_0$. Pour $i>0$, les points caractéristiques du tracé sont les suivants.

| $t$ | $0$ | $T/4$ | $T/2$ | $3T/4$ | $T$ |
|---|---:|---:|---:|---:|---:|
| $v_\parallel(t)$ | $K$ | $0$ | $-K$ | $0$ | $K$ |

~~~text
 v∥
 +K ●╮                             ╭●
     │ ╲                         ╱ │
  0  ┼───────●────────────────●────┼──→ t
     │         ╲            ╱      │
 −K  │            ╰───●───╯        │
     0      T/4      T/2    3T/4   T
~~~

Pour $i<0$, les ordonnées changent de signe. Dans les deux cas, l’amplitude vaut

$$
K=\frac{m}{M_t}r_0\omega_0|\sin i|.
$$

On élève au cube et on élimine $r_0$ par la troisième loi de Kepler.

$$
K^3=\frac{2\pi G}{T}\frac{m^3|\sin i|^3}{(M+m)^2}.
$$

Pour la fonction de masse définie par l’équation (16) avec $i$ signé,

$$
\boxed{|f|=\frac{TK^3}{2\pi G}}
$$

Pour $M$ et $|\sin i|>0$ connus, cette relation détermine $m$ de façon unique. En effet, la dérivée de $m^3/(M+m)^2$ vaut $m^2(3M+m)/(M+m)^3$ et est strictement positive pour $m>0$. Pour $i=0$, le signal radial s’annule.

> [!METHODE]
> Une vitesse uniforme du centre de masse se traduirait par un décalage constant du modèle radial, au premier ordre en vitesse. L’amplitude et la période se mesurent autour de cette vitesse moyenne.

### Q31

> [!INDICATION]
> Simplifier la masse totale pour une planète légère. Identifier la configuration extrême du facteur géométrique de projection.

> [!INDICATION]
> Pour comparer la détectabilité de deux systèmes, fixer la masse de la planète et sa période. Chercher comment la masse stellaire modifie l’amplitude observée.

#### Solution

Pour $m\ll M$, la fonction de masse donne

$$
m|\sin i|\simeq K\left(\frac{TM^2}{2\pi G}\right)^{1/3}.
$$

Comme $|\sin i|\leq1$, la masse minimale estimée est

$$
\boxed{m_{>}\simeq K\left(\frac{TM^2}{2\pi G}\right)^{1/3}}
$$

Elle correspond à $|i|=\pi/2$, lorsque l’orbite est vue par la tranche. À masse planétaire et période fixées, $K$ est proportionnel à $|\sin i|M^{-2/3}$. **La détection est favorisée par une orbite vue par la tranche et une étoile de faible masse**, à paramètres comparables.

### Q32

> [!INDICATION]
> Sur la figure 4, s’appuyer sur le tracé ajusté. Lire la largeur du cycle replié et la demi-différence entre les extrêmes du tracé.

> [!INDICATION]
> Convertir la période en secondes. Estimer la racine cubique en arrondissant d’abord la mantisse et la puissance de dix.

#### Solution

La figure 4 du PDF montre les mesures repliées sur un cycle de durée $T\simeq11{,}2\ \mathrm j$, soit $9{,}7\times10^5\ \mathrm s$. La demi-différence entre les extrêmes de la courbe ajustée donne $K\simeq1{,}4\ \mathrm{m\,s^{-1}}$.

$$
m_{>}\simeq K\left(\frac{TM^2}{2\pi G}\right)^{1/3}.
$$

Avec $M=2{,}4\times10^{29}\ \mathrm{kg}$, la racine cubique est d’environ $5{,}1\times10^{24}\ \mathrm{kg\,s\,m^{-1}}$. On obtient

$$
\boxed{m_{>}\simeq7\times10^{24}\ \mathrm{kg}}
$$

Cela représente **environ $1{,}2$ masse terrestre**.

> [!PIEGE]
> L’étendue des points expérimentaux mêle le signal et leur dispersion. L’amplitude recherchée est celle de la courbe périodique ajustée.

## II.4 — Principe de la spectroscopie Doppler

**Rappel de cours.** Pour un petit rapport entre vitesse radiale et célérité, la variation de longueur d’onde au premier ordre est proportionnelle à ce rapport. L’unité du pouvoir de résolution disparaît car il compare deux longueurs d’onde.

### Q33

> [!INDICATION]
> Identifier le rapport sans dimension qui joue le rôle de petit paramètre. Développer d’abord le quotient sous la racine puis la racine elle-même.

#### Solution

On pose $\beta_{\mathrm D}=v_\parallel/c$. Le rapport sous la racine dans l’équation (17) est $1+2\beta_{\mathrm D}+O(\beta_{\mathrm D}^2)$. En développant la racine, on obtient

$$
\frac{\lambda_o}{\lambda}=1+\beta_{\mathrm D}+O(\beta_{\mathrm D}^2).
$$

Au premier ordre,

$$
\boxed{\frac{\delta\lambda}{\lambda}\simeq\frac{v_\parallel}{c}}
$$

Un éloignement correspond à un décalage vers les grandes longueurs d’onde.

### Q34

> [!INDICATION]
> Penser à une onde mécanique dont un observateur peut percevoir la fréquence. Comparer les phases d’approche et d’éloignement d’une source mobile.

#### Solution

**Le son de la sirène d’une ambulance est plus aigu pendant l’approche et plus grave pendant l’éloignement** pour un observateur immobile. C’est l’effet Doppler acoustique.

### Q35

> [!INDICATION]
> Convertir l’amplitude de vitesse en amplitude de déplacement d’une raie. Comparer ce déplacement à l’intervalle spectral que le spectromètre peut distinguer.

#### Solution

Pour résoudre directement l’écart maximal entre la raie décalée et sa position de référence, on impose $\lambda K/c\geq\Delta\lambda$. Le pouvoir de résolution $R$ doit donc vérifier

$$
\boxed{K\geq\frac{c}{R}}
$$

Pour $m\ll M$, la relation de Q31 donne

$$
K=m_{>}\left(\frac{2\pi G}{M^2T}\right)^{1/3}.
$$

Le critère de résolution directe appliqué à Proxima Centauri b devient

$$
\boxed{R\geq\frac{c}{m_{>}}\left(\frac{M^2T}{2\pi G}\right)^{1/3}}
$$

L’ordre de grandeur du seuil vaut $2\times10^8$ avec Q32. Ce seuil concerne la séparation directe de deux positions spectrales par un élément de résolution. Un ajustement de profils de raies peut mesurer un décalage plus petit que cet élément.

> [!METHODE]
> Le pouvoir de résolution décrit la séparation de deux longueurs d’onde. Une mesure de vitesse peut exploiter un décalage commun de raies dont les profils sont déjà mesurés, avec une précision qui dépend aussi du bruit et du nombre de raies.

## II.5 — Étude d’un réseau en réflexion

**Rappel de cours.** Pour des contributions cohérentes, on somme les amplitudes complexes avant de prendre le module carré. Distinguer la phase entre motifs, la direction d’un ordre entier et la largeur d’un maximum principal.

### Q36

> [!INDICATION]
> Évaluer la phase en $\vec r_p$. Faire apparaître la seule composante de $\vec k_i$ qui intervient, celle suivant la direction du pas.

#### Solution

Avec la convention de la figure 5, la projection du vecteur d’onde incident sur $\vec e_z$ vaut $k\sin\theta_i$. En évaluant la phase au point $\vec r_p=pa\vec e_z$, on trouve

$$
E_i(\vec r_p,t)=E_i e^{ip\varphi_i}e^{-i\omega t}.
$$

$$
\boxed{\varphi_i=ka\sin\theta_i}
$$

> [!PIEGE]
> La convention de phase est celle de l’énoncé. Inverser cette convention changerait le signe de chaque phase complexe.

### Q37

> [!INDICATION]
> Développer le produit scalaire de propagation sans modifier la phase incidente. Utiliser la projection signée du vecteur d’onde réfléchi.

#### Solution

La projection de $\vec k_r$ sur $\vec e_z$ vaut $-k\sin\theta_r$. Le terme $-\vec k_r\cdot\vec r_p$ dans la phase de propagation ajoute donc le déphasage $p\varphi_r$, avec

$$
\boxed{\varphi_r=ka\sin\theta_r}
$$

En combinant les phases incidente et réfléchie, on retrouve

$$
E_r^{(p)}(\vec r,t)=\rho E_i e^{ip(\varphi_i+\varphi_r)}e^{i(\vec k_r\cdot\vec r-\omega t)}.
$$

> [!METHODE]
> Pour contrôler l’ensemble des signes, vérifier le cas spéculaire sur un réseau plan. Les vecteurs d’onde incident et réfléchi y ont la même composante tangentielle.

### Q38

> [!INDICATION]
> Sortir de la somme le facteur qui contient la dépendance en temps et en position. Identifier ensuite la suite des amplitudes.

#### Solution

On additionne les champs à $\vec k_r$ fixé. Le facteur $e^{i(\vec k_r\cdot\vec r-\omega t)}$ est commun à tous les termes, ce qui caractérise une onde plane progressive monochromatique de même vecteur d’onde et de même pulsation. Son amplitude complexe vaut

$$
\boxed{E_r=\rho E_i\sum_{p=0}^{N-1}e^{ip\varphi}}
$$

Pour $\varphi\notin 2\pi\mathbb Z$, la somme géométrique donne

$$
E_r=\rho E_i\frac{1-e^{iN\varphi}}{1-e^{i\varphi}}.
$$

Pour $\varphi\in 2\pi\mathbb Z$, l’amplitude vaut $N\rho E_i$.

> [!PIEGE]
> Le dénominateur de la somme géométrique s’annule dans certaines directions. Dans ce cas, revenir à la somme initiale avant de calculer son module.

### Q39

> [!INDICATION]
> Comparer les phases de deux motifs consécutifs. Traduire leur égalité modulo un tour en différence de marche.

#### Solution

Les ondes de deux motifs adjacents interfèrent de façon constructive si leur différence de phase $\varphi$ est un multiple entier de $2\pi$. En utilisant $\varphi=ka(\sin\theta_i+\sin\theta_r)$ et $k=2\pi/\lambda$, on obtient

$$
\boxed{a(\sin\theta_i+\sin\theta_r)=q\lambda}
$$

Dans ces directions, tous les termes $e^{ip\varphi}$ valent $1$.

### Q40

> [!INDICATION]
> Transformer chacun des deux termes de la forme $1-e^{ix}$ en un produit contenant un sinus. Prendre seulement ensuite le module carré.

#### Solution

En factorisant les demi-phases dans la somme géométrique de Q38, on trouve, hors $\varphi\in 2\pi\mathbb Z$,

$$
\sum_{p=0}^{N-1}e^{ip\varphi}=e^{i(N-1)\varphi/2}\frac{\sin(N\varphi/2)}{\sin(\varphi/2)}.
$$

L’intensité est proportionnelle à $|E_r|^2$. La phase commune disparaît et l’on pose

$$
\kappa=\frac{\sin\theta_i+\sin\theta_r}{\lambda}.
$$

On obtient

$$
\boxed{I(\theta_r)=I_0N^2 R(\kappa)}
$$

$$
R(\kappa)=\left[\frac{\sin(N\pi\kappa a)}{N\sin(\pi\kappa a)}\right]^2.
$$

En $\kappa=q/a$, la somme vaut $N$ et $R$ se prolonge par la valeur $1$.

> [!METHODE]
> Pour une onde monochromatique, une phase complexe commune change le champ instantané de référence, mais disparaît de l’intensité moyenne.

### Q41

> [!INDICATION]
> Chercher les zéros du numérateur de part et d’autre d’un maximum principal. Écarter les points où le dénominateur s’annule lui aussi.

> [!INDICATION]
> Vérifier quelle largeur est demandée et distinguer cette largeur de l’écart entre deux pics.

#### Solution

Les pics principaux sont centrés aux abscisses $\kappa_q=q/a$. L’écart entre pics vaut donc

$$
\boxed{\Delta\kappa=\frac{1}{a}}
$$

Pour $N>1$, les zéros les plus proches sont en $\kappa_q\pm 1/(Na)$, où le dénominateur est non nul. La largeur entre ces zéros vaut

$$
\boxed{\delta\kappa=\frac{2}{Na}}
$$

### Q42

> [!INDICATION]
> Fixer l’ordre zéro dans la loi du réseau avant de faire varier la longueur d’onde. Chercher quelle information spectrale subsiste dans l’angle de sortie.

#### Solution

Dans l’ordre zéro, $\sin\theta_r=-\sin\theta_i$ pour toute longueur d’onde. **Il n’y a aucune dispersion dans l’ordre zéro.**

### Q43

> [!INDICATION]
> Tracer les segments sur le seul intervalle de longueurs d’onde éclairant le réseau. Projeter leurs extrémités sur l’axe des ordonnées.

> [!INDICATION]
> Comparer la plus grande ordonnée de l’ordre $q$ et la plus petite de l’ordre suivant. Traduire un recouvrement vertical en observation de rayons sortants.

#### Solution

La loi du réseau donne la famille de droites

$$
y_q(\lambda)=\frac{q\lambda}{a}-\sin\theta_i.
$$

Le schéma représente l’ordonnée translatée $y_q+\sin\theta_i$. Le tableau précise les extrémités des segments sur le domaine spectral.

~~~text
y + sin θᵢ
    ↑                  ╱ q = 2
    │              ╱
    │          ╱
    │                 ╱ q = 1
    │        ╱
    ├────────────────── q = 0
    └──┬────────────┬──→ λ
       λb           λr
~~~

| Ordre | À $\lambda_b$ | À $\lambda_r$ |
|---|---:|---:|
| $0$ | $0$ | $0$ |
| $1$ | $\lambda_b/a$ | $\lambda_r/a$ |
| $2$ | $2\lambda_b/a$ | $2\lambda_r/a$ |

Pour $q\geq 0$, et dans le domaine des angles propagatifs, les ordres se recouvrent si la borne haute de l’ordre $q$ dépasse la borne basse de l’ordre $q+1$. Un même angle de sortie reçoit alors deux longueurs d’onde distinctes. La condition $q\lambda_r>(q+1)\lambda_b$ équivaut à

$$
\boxed{\frac{q}{q+1}>\frac{\lambda_b}{\lambda_r}}
$$

À l’égalité, les plages se touchent en un seul angle.

Pour HARPS, le rapport $378/691$ est compris entre $1/2$ et $2/3$. **Le premier recouvrement a donc lieu entre les ordres $2$ et $3$.**

> [!PIEGE]
> À la limite d’égalité, les intervalles angulaires ont un seul bord commun. Un recouvrement sur une plage d’angles exige une inégalité stricte.

### Q44

> [!INDICATION]
> Exprimer la séparation des centres des deux pics et la distance jusqu’au premier zéro dans une même variable angulaire.

#### Solution

Pour une longueur d’onde $\lambda$, le premier zéro au-delà du pic de l’ordre $q>0$ est distant de $1/(Na)$ en $\kappa$, soit de $\lambda/(Na)$ en $y=\sin\theta_r$. Les pics de $\lambda$ et de $\lambda+\Delta\lambda$ sont séparés de $q\Delta\lambda/a$ en $y$. Le critère du sujet donne

$$
\frac{q\Delta\lambda}{a}=\frac{\lambda}{Na}.
$$

Il vient

$$
\boxed{R=qN}
$$

À $N$ fixé, **un ordre élevé confère une meilleure résolution**, sous réserve qu’il soit accessible et assez lumineux. Pour un ordre négatif, on obtient $R=|q|N$.

> [!METHODE]
> Le critère demandé compare un centre à un zéro, donc il utilise la demi-largeur zéro à zéro calculée en Q41.

### Q45

> [!INDICATION]
> Pour un élément donné, remplacer son unique point d’émission par des points déplacés d’une quantité $\xi$. Mettre en regard la modification des phases incidente et réfléchie.

#### Solution

Le point d’abscisse $pa+\xi$ de l’élément $p$ acquiert une phase totale $p\varphi+\varphi\xi/a$. Sous éclairement uniforme, les contributions élémentaires s’additionnent avec le poids normalisé $\mathrm d\xi/\epsilon$. On obtient

$$
\boxed{E_r^{(p)}(\vec r,t)=\rho E_i e^{ip\varphi} e^{i(\vec k_r\cdot\vec r-\omega t)}
\int_{-\epsilon/2}^{\epsilon/2}e^{i\varphi\xi/a}\frac{\mathrm d\xi}{\epsilon}}
$$

> [!PIEGE]
> Les vibrations d’un même élément sont cohérentes entre elles. On additionne donc leurs champs complexes avant de calculer l’intensité.

### Q46

> [!INDICATION]
> Calculer la moyenne de phase sur la largeur d’un motif. Distinguer le facteur obtenu pour un motif et celui dû à la somme sur les motifs.

> [!INDICATION]
> Pour le tracé, repérer les zéros de l’enveloppe puis l’échantillonner dans les directions données par la loi du réseau.

#### Solution

Avec $\varphi/a=2\pi\kappa$, l’intégrale de Q45 vaut

$$
\int_{-\epsilon/2}^{\epsilon/2}e^{2i\pi\kappa\xi}\frac{\mathrm d\xi}{\epsilon}
=\frac{\sin(\pi\kappa\epsilon)}{\pi\kappa\epsilon}.
$$

Ce facteur commun à tous les motifs multiplie l’amplitude de Q38. En passant au module carré,

$$
\boxed{I(\theta_r)=I_0N^2 F(\kappa)R(\kappa)}
$$

$$
F(\kappa)=\left[\frac{\sin(\pi\kappa\epsilon)}{\pi\kappa\epsilon}\right]^2.
$$

Pour $\epsilon=a/5$, les directions constructives $\kappa=q/a$ sont espacées de $1/a$ sous l’enveloppe paire $F$, dont les premiers zéros sont en $\kappa=\pm5/a$. Le tableau donne les intensités normalisées à ces abscisses pour le lobe central. La pente de l’enveloppe peut déplacer légèrement le maximum d’un pic par rapport à l’abscisse constructive. Des lobes secondaires plus faibles se trouvent au-delà, avec extinction au centre des ordres multiples non nuls de $5$.

| $\lvert\kappa\rvert a$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---:|---:|---:|---:|---:|---:|
| $I/(I_0N^2)$ | $1$ | $0{,}88$ | $0{,}57$ | $0{,}25$ | $0{,}055$ | $0$ |

~~~text
I/(I₀N²)               │
    ↑              │   │   │
    │          │   │   │   │   │
    │      │   │   │   │   │   │   │
    └──×───┴───┴───┴───┴───┴───┴───┴───×──→ κa
      −5               0               +5
~~~

Le produit atteint son maximum absolu en $\kappa=0$, où ses deux facteurs valent $1$. **C’est l’ordre zéro**, qui vérifie $\theta_r=-\theta_i$. On retrouve la loi de Snell-Descartes de la réflexion spéculaire dans la convention d’angle du sujet.

> [!METHODE]
> Le motif impose l’échelle large de diffraction et la répétition impose l’échelle fine des interférences. Augmenter le nombre de motifs affine les pics sans déplacer les zéros de l’enveloppe d’un motif.

### Q47

> [!INDICATION]
> Mettre en regard la direction qui fournit le plus de lumière et le choix d’ordre qu’exige un pouvoir de résolution élevé.

#### Solution

À $N$ fixé, un grand pouvoir de résolution exige un ordre élevé. **L’enveloppe d’un motif plan concentre la lumière autour de l’ordre zéro**, qui ne disperse pas. À mesure qu’on s’en éloigne, le flux disponible décroît globalement malgré les lobes secondaires. Le recouvrement des ordres complique aussi leur séparation.

## II.6 — Un réseau échelle « blazé »

Le réseau échelle concentre le flux dans un ordre élevé grâce à la réflexion sur une facette inclinée. La lentille de sortie convertit ensuite des directions en positions sur le détecteur. Le sujet traite cette conversion au voisinage de la direction de blaze.

### Q48

> [!INDICATION]
> Mesurer les angles d’incidence et de réflexion par rapport à la normale de la facette. Appliquer la réflexion spéculaire dans ce repère avant de revenir aux angles du réseau.

#### Solution

La normale à la facette est tournée de $\gamma$ par rapport à la normale du réseau. Rapportés à la normale locale, les angles algébriques valent $\theta_i-\gamma$ et $\theta_{r,\max}-\gamma$. La réflexion spéculaire impose que leur somme soit nulle, soit

$$
\boxed{\theta_{r,\max}=2\gamma-\theta_i}
$$

> [!PIEGE]
> La facette impose la pente qui maximise l’enveloppe. Le pas du réseau impose encore les directions d’interférence constructive entre motifs successifs.

### Q49

> [!INDICATION]
> En incidence normale, retrouver la direction de retour de l’onde sur la facette. Chercher quand cette direction coïncide avec le centre d’un ordre.

#### Solution

En Littrow, l’incidence est normale à la facette, donc $\theta_i=\gamma$. D’après Q48,

$$
\boxed{\theta_{r,\max}=\gamma}
$$

La loi du réseau donne le rang pour lequel le centre d’un pic coïncide avec le sommet de l’enveloppe.

$$
\boxed{q_{\max}(\lambda)=\frac{2a\sin\gamma}{\lambda}}
$$

Si le rang calculé est non entier, il indique le voisinage de l’ordre entier à privilégier. Pour un ordre $q>0$ fixé, la longueur d’onde optimale vaut

$$
\boxed{\lambda_{\max}(q)=\frac{2a\sin\gamma}{q}}
$$

### Q50

> [!INDICATION]
> Inverser la densité de traits pour obtenir le pas. Convertir le pas et les deux longueurs d’onde dans une même unité avant de choisir les entiers.

#### Solution

Le pas, inverse de la densité de traits, vaut $a\simeq31{,}6\ \mathrm{\mu m}$. Le produit $2a\sin 75^\circ$ vaut environ $61\ \mathrm{\mu m}$. En divisant par chaque longueur d’onde dans la même unité,

$$
\frac{2a\sin\gamma}{\lambda_r}\simeq88{,}47.
$$

$$
\frac{2a\sin\gamma}{\lambda_b}\simeq161{,}7.
$$

Les ordres entiers les plus proches des valeurs avant arrondi sont **environ $88$ pour le rouge et $162$ pour le bleu**.

### Q51

> [!INDICATION]
> Dans un faisceau parallèle incliné, suivre le rayon passant par le centre optique jusqu’au plan focal image. Linéariser le résultat géométrique.

#### Solution

Le rayon passant par le centre optique coupe le plan focal image à l’abscisse $X=f\tan\delta\theta$. Au premier ordre pour un angle en radians,

$$
\boxed{X\simeq f\,\delta\theta}
$$

> [!METHODE]
> Le plan focal image sélectionne les directions. Une inclinaison fixée correspond donc à la même position quel que soit le point de passage des rayons dans la lentille idéale.

### Q52

> [!INDICATION]
> Linéariser le sinus dans la loi du réseau autour de la direction de blaze. Remplacer le petit angle par la coordonnée focale de Q51.

> [!INDICATION]
> Repérer la pente de chaque droite et son intersection avec $X=0$. Comparer ensuite plusieurs longueurs d’onde à une même position $X$.

#### Solution

En Littrow, on remplace $\theta_i$ par $\gamma$ et $\theta_r$ par $\gamma+\delta\theta$ dans la loi du réseau. Au premier ordre en $\delta\theta$,

$$
q\lambda\simeq a(2\sin\gamma+\delta\theta\cos\gamma).
$$

En utilisant Q51, on obtient, dans cette approximation,

$$
\boxed{X(\lambda,q)=\frac{f}{\cos\gamma}\left(\frac{q\lambda}{a}-2\sin\gamma\right)}
$$

Chaque ordre positif donne un segment de droite, de pente $fq/(a\cos\gamma)$, au voisinage de son zéro $\lambda_{\max}(q)$. Quand $q$ augmente, la pente augmente et le zéro se déplace vers les courtes longueurs d’onde.

~~~text
X          q+1        q          q−1
↑           /         /          /
0 ─────────×─────────×──────────×────→ λ
          /         /          /
~~~

À une même abscisse $X$, les longueurs d’onde issues de plusieurs ordres peuvent se superposer. La dispersion croisée les sépare dans la direction perpendiculaire à $X$.

> [!METHODE]
> Un second disperseur peut lever la superposition en séparant les ordres dans une direction transverse. Une seule coordonnée sur le premier détecteur ne suffit pas à identifier conjointement l’ordre et la longueur d’onde.

## Partie III — Détection par la méthode des transits

Quand une image du système ne permet pas de séparer les deux astres, on mesure leur puissance totale reçue. Les instants où les disques se recouvrent livrent une information sur la géométrie. Leurs variations de puissance livrent une information sur la surface occultée et sur la lumière planétaire.

## III.1 — Caractéristiques d’un transit sur la courbe de lumière

**Rappel de cours.** La projection orthogonale d’un cercle incliné est une ellipse. Son petit axe fixe la séparation minimale projetée. Près de cette position, la tangente et la vitesse instantanée fournissent la corde et les durées recherchées.

### Q53

> [!INDICATION]
> Dessiner l’observateur, le centre de l’étoile et le cercle orbital dans la configuration de plus grand écart apparent.

> [!INDICATION]
> Comparer la distance du système à la taille de l’orbite. Pour une expression exacte, chercher le rayon visuel tangent au cercle dans le cas où la direction de visée est dans le plan orbital.

#### Solution

Notons $z$ la coordonnée de la planète suivant la ligne de visée, positivement vers la Terre depuis l’étoile. La distance projetée vaut $\sqrt{r_0^2-z^2}$. L’angle entre les directions apparentes des deux astres vérifie

$$
\tan\delta(z)=\frac{\sqrt{r_0^2-z^2}}{D-z}.
$$

Le carré de cette expression croît jusqu’à $z=r_0^2/D$, puis décroît. Comme $|z|\leq r_0|\sin i|$, il suffit de l’évaluer en

$$
z_*=\min\left(\frac{r_0^2}{D},r_0|\sin i|\right).
$$

Si le point stationnaire est accessible, on trouve $\delta_{\max}=\arcsin(r_0/D)$. Lorsque $D\gg r_0$, la distance longitudinale vaut approximativement $D$ pour toutes les phases, et le maximum de la distance projetée vaut $r_0$ à la quadrature. Dans tous les cas,

$$
\boxed{\delta_{\max}\simeq\frac{r_0}{D}}
$$

en radians.

### Q54

> [!INDICATION]
> Projeter le cercle orbital sur le ciel. Pour les centres à leur plus faible séparation projetée, chercher le critère pour que les deux disques se rencontrent quand la planète est au premier plan.

#### Solution

À la conjonction où la planète est devant l’étoile, la distance projetée des centres est minimale. Elle vaut $r_0\cos i$ en projection parallèle. Il y a recouvrement des disques si cette distance est inférieure à la somme des rayons.

$$
\boxed{r_0\cos i<R+a}
$$

Pour une orbite extérieure, cela équivaut à $|i|>\arccos((R+a)/r_0)$. Si $a\ll R$, le seuil approché devient $r_0\cos i<R$. L’égalité avec $R+a$ correspond à une simple tangence, de profondeur nulle.

> [!PIEGE]
> La condition d’un transit quelconque inclut les transits rasants. Exiger que toute la planète passe à l’intérieur du disque stellaire donne un autre seuil.

### Q55

> [!INDICATION]
> Mesurer la longueur de l’ensemble des inclinaisons qui satisfont la condition précédente. Diviser par la longueur de l’intervalle de tirage.

#### Solution

Les inclinaisons favorables forment deux intervalles symétriques, chacun de largeur $\pi/2-\arccos((R+a)/r_0)$. La loi uniforme en $i$ donne le rapport de leur longueur cumulée à $\pi$.

$$
\boxed{\mathbb P(\text{transit})=\frac{2}{\pi}\arcsin\left(\frac{R+a}{r_0}\right)}
$$

Si $a\ll R\ll r_0$, cette probabilité vaut environ $2R/(\pi r_0)$.

> [!PIEGE]
> La variable de tirage est explicitement uniforme en $i$. Pour peupler isotropiquement l’espace avec des normales aux orbites, le poids des inclinaisons serait différent.

### Q56

> [!INDICATION]
> Parcourir le profil de gauche à droite. Repérer le début de l’entrée, la fin de l’entrée, le début de la sortie et la fin de la sortie.

> [!INDICATION]
> Pour chacune de ces étapes, représenter les deux disques à leur point de tangence. Distinguer tangence extérieure et intérieure.

#### Solution

Dans l’ordre, les quatre contacts marquent le début de la descente, la fin de la descente, le début de la remontée et la fin de la remontée. Sur l’ajustement de la figure 10 du PDF, ils se situent approximativement aux abscisses affichées suivantes.

$$
(\varphi_1,\varphi_2,\varphi_3,\varphi_4)\simeq(-0{,}017,-0{,}009,0{,}009,0{,}017).
$$

La renormalisation de la phase ne permet pas de convertir directement ces valeurs en durées absolues. Les tangences s’identifient ainsi sur un schéma des disques vus de face.

| Contact | Position du disque planétaire | Distance des centres projetés |
|---|---|---:|
| Premier | Tangence extérieure à l’entrée | $R+a$ |
| Deuxième | Tangence intérieure à l’entrée | $R-a$ |
| Troisième | Tangence intérieure à la sortie | $R-a$ |
| Quatrième | Tangence extérieure à la sortie | $R+a$ |

Les coupes diamétrales ci-dessous donnent les positions relatives pour un transit central. Les crochets figurent les bords du disque stellaire et les parenthèses ceux du disque planétaire.

~~~text
                                mouvement de P →
1.       ( P )[          E          ]
2.            [( P )     E          ]
3.            [          E     ( P )]
4.            [          E          ]( P )
~~~

> [!METHODE]
> Les variations de pente permettent de repérer des contacts même quand l’assombrissement du bord rend le fond du transit légèrement incurvé.

### Q57

> [!INDICATION]
> Réécrire Q12 pour faire apparaître l’aire du disque projeté. Évaluer ensuite quelle aire émet encore vers le détecteur lorsque le disque planétaire est entièrement devant l’étoile.

#### Solution

D’après Q12, la puissance spectrale hors transit s’écrit avec l’aire projetée $\pi R^2$ et le facteur de collecte $S/D^2$.

$$
\boxed{W_{\lambda,0}=B_\lambda(T_\star)\,\pi R^2\frac{S}{D^2}}
$$

En occultation, la brillance uniforme s’intègre sur la partie visible du disque stellaire. Si $A_{\mathrm{rec}}$ désigne l’aire de recouvrement des disques projetés, alors

$$
W_\lambda=B_\lambda(T_\star)\left(\pi R^2-A_{\mathrm{rec}}\right)\frac{S}{D^2}.
$$

Au milieu d’un transit où le disque planétaire est entièrement devant l’étoile, $A_{\mathrm{rec}}=\pi a^2$. On obtient

$$
\boxed{W_\lambda=B_\lambda(T_\star)\,\pi(R^2-a^2)\frac{S}{D^2}}
$$

> [!PIEGE]
> Le modèle de corps noir uniforme donne la même brillance pour tous les points du disque apparent. Un transit rasant demande l’aire effective de recouvrement des deux disques.

### Q58

> [!INDICATION]
> Diviser la perte de puissance au milieu du transit par la puissance hors transit. Pour les deux exemples solaires, utiliser les rapports de rayons du formulaire.

> [!INDICATION]
> Lire la profondeur sur l’axe des ordonnées de la figure 10 avant de remonter au rayon de HD189733b.

#### Solution

Pour un transit où le disque planétaire est entièrement devant l’étoile, la profondeur relative est la fraction occultée de l’aire stellaire.

$$
d=\frac{W_{\lambda,0}-W_\lambda}{W_{\lambda,0}}.
$$

$$
\boxed{d=\left(\frac{a}{R}\right)^2}
$$

On en déduit $a=R\sqrt d$. Pour Jupiter ou la Terre devant le Soleil, on applique le carré du rapport des rayons donnés dans le formulaire.

$$
\boxed{d_{\mathrm{Jupiter}}\simeq1{,}0\,\%}
$$

$$
\boxed{d_{\mathrm{Terre}}\simeq8{,}4\times10^{-5}}
$$

Pour HD189733b, le minimum de la courbe de la figure 10 est voisin de $0{,}975$ à $0{,}976$, soit une profondeur de $2{,}4$ à $2{,}5\,\%$. Avec $R=0{,}8R_\odot$, soit $5{,}6\times10^8\ \mathrm m$, il vient

$$
\boxed{a\simeq9\times10^7\ \mathrm m}
$$

### Q59

> [!INDICATION]
> Écrire les coordonnées du cercle projeté autour du passage à la plus petite distance apparente. Développer la coordonnée dans la direction du déplacement et la coordonnée perpendiculaire.

> [!INDICATION]
> Estimer l’étendue de l’angle orbital parcouru à partir de la taille du disque stellaire, puis comparer l’écart à la tangente à cette échelle.

#### Solution

Soit $u$ l’angle orbital compté à partir de la conjonction. Dans le plan du ciel, on choisit un axe tangent à la trajectoire au milieu du transit et un axe perpendiculaire. La position projetée s’écrit

$$
x=r_0\sin u.
$$

$$
y=r_0\cos i\cos u.
$$

Si $|u|\ll1$ sur la durée du transit, $x\simeq r_0u$ tandis que la variation de $y$ autour du point de tangence est du second ordre en $u$. Il suffit que **$R+a\ll r_0$**, puisque la planète n’occulte l’étoile que pour une séparation projetée inférieure à $R+a$ au voisinage de la conjonction.

### Q60

> [!INDICATION]
> Tracer la droite parcourue par le centre planétaire et les deux cercles de contact centrés sur l’étoile. La droite est à la distance $b$ du centre de ces cercles.

> [!INDICATION]
> Calculer les longueurs des cordes par Pythagore. Exprimer la vitesse de parcours au voisinage de la conjonction grâce à la période orbitale.

#### Solution

Le centre de la planète se déplace suivant une droite à distance $b$ du centre stellaire. Si $x$ est l’abscisse sur cette droite depuis le milieu du transit, la distance des centres projetés vaut $\sqrt{x^2+b^2}$. Aux contacts extérieurs, elle vaut $R+a$. Les abscisses sont ainsi opposées et de module $\sqrt{(R+a)^2-b^2}$. Aux contacts intérieurs, on remplace $R+a$ par $R-a$. Ces contacts existent pour $b\leq R-a$ et coïncident pour $b=R-a$.

À la conjonction, la vitesse orbitale est parallèle au plan du ciel. Sur le trajet court, sa projection est approximativement constante et vaut $2\pi r_0/T$ en module. Le rapport de chaque corde à cette vitesse donne la durée correspondante.

$$
\boxed{\Delta t_{\mathrm{tot}}=\frac{T}{\pi r_0}\sqrt{(R+a)^2-b^2}}
$$

$$
\boxed{\Delta t_{\mathrm{full}}=\frac{T}{\pi r_0}\sqrt{(R-a)^2-b^2}}
$$

> [!PIEGE]
> La durée du transit complet se mesure entre les contacts extérieurs. La durée de recouvrement complet du disque planétaire se mesure entre les contacts intérieurs.

### Q61

> [!INDICATION]
> Former le rapport des deux durées pour éliminer la vitesse. Travailler avec les carrés et isoler $b^2$ avant de développer en $a/R$.

> [!INDICATION]
> Pour l’estimation graphique, faire un rapport de largeurs sur l’axe de la figure. Une incertitude sur les contacts se répercute sur $b/R$.

#### Solution

Posons $s=\Delta t_{\mathrm{full}}/\Delta t_{\mathrm{tot}}$. Le rapport des carrés des deux durées élimine la vitesse projetée.

$$
s^2=\frac{(R-a)^2-b^2}{(R+a)^2-b^2}.
$$

On isole $b^2$ et on prend la racine positive.

$$
\boxed{b=\sqrt{R^2+a^2-2Ra\frac{1+s^2}{1-s^2}}}
$$

Pour $a\ll R$, en négligeant $a^2$ devant $R^2$ dans le carré de $b$, on obtient

$$
b^2\simeq R^2-2Ra\frac{1+s^2}{1-s^2}.
$$

Sous l’hypothèse d’une renormalisation affine de la phase, le rapport des largeurs sur la figure 10 vaut environ $0{,}5$. Avec $a/R\simeq0{,}16$, l’expression complète donne **$b/R\simeq0{,}7$**.

> [!METHODE]
> L’échelle horizontale inconnue s’élimine dans un rapport si la phase est graduée linéairement. Une durée absolue nécessite une calibration ou une autre donnée de l’énoncé.

### Q62

> [!INDICATION]
> Reprendre la durée totale en laissant le facteur de corde apparent. Utiliser la durée en secondes fournie par l’énoncé avec la période en secondes.

#### Solution

On isole $r_0$ dans l’expression de la durée totale.

$$
\boxed{r_0=\frac{T}{\pi\Delta t_{\mathrm{tot}}}\sqrt{(R+a)^2-b^2}}
$$

Avec la période de $2{,}2$ jours, soit $1{,}90\times10^5\ \mathrm s$, le rapport $T/(\pi\Delta t_{\mathrm{tot}})$ vaut environ $10$. Les estimations de Q58 et Q61 donnent une demi-corde d’environ $0{,}92R$.

$$
\boxed{r_0\simeq5\times10^9\ \mathrm m}
$$

### Q63

> [!INDICATION]
> Relier la distance minimale projetée au petit axe de l’ellipse apparente. Évaluer d’abord l’écart de l’inclinaison à une orbite vue par la tranche.

#### Solution

La projection du rayon orbital à la conjonction donne

$$
\boxed{b=r_0\cos i}
$$

On trouve $\cos i\simeq0{,}08$. L’écart à l’inclinaison d’une orbite vue par la tranche vaut donc environ $0{,}08\ \mathrm{rad}$.

$$
\boxed{|i|\simeq1{,}49\ \mathrm{rad}}
$$

La géométrie du transit laisse le signe de $i$ indéterminé.

### Q64

> [!INDICATION]
> Utiliser la période et le rayon orbital dans la troisième loi de Kepler. Identifier la masse que fournit la loi avant d’employer l’approximation planétaire.

#### Solution

La troisième loi de Kepler relie la période à la masse totale. En négligeant $m$ devant $M$,

$$
\boxed{M\simeq\frac{4\pi^2r_0^3}{GT^2}}
$$

Avec $r_0\simeq5{,}2\times10^9\ \mathrm m$ avant arrondi et $T\simeq1{,}90\times10^5\ \mathrm s$, on trouve

$$
\boxed{M\simeq2\times10^{30}\ \mathrm{kg}}
$$

Cette estimation est de l’ordre de la masse solaire. Le cube de $r_0$ amplifie l’incertitude issue de la lecture des contacts.

> [!METHODE]
> Le rayon intervient au cube. L’estimation de masse doit garder une précision cohérente avec la lecture du paramètre d’impact.

## III.2 — Détection de l’antitransit

La phase d’occultation indique de quel astre disparaît une partie de la lumière. Pour comparer deux événements peu profonds, le niveau de référence est celui qu’aurait le système à la même phase en l’absence d’occultation.

### Q65

> [!INDICATION]
> Situer la planète sur l’orbite au moment du second creux. Chercher quelle source est alors cachée puisqu’aucun disque ne masque l’avant de l’étoile.

#### Solution

**Lors de l’antitransit, l’étoile occulte la planète.** Le disque stellaire reste visible en entier et la contribution lumineuse de la planète disparaît pendant l’occultation totale.

### Q66

> [!INDICATION]
> À longueur d’onde fixée, chercher quel facteur de la fonction de Planck dépend de la température. Étudier le sens de variation de ce facteur.

#### Solution

À longueur d’onde fixée, le dénominateur de la fonction de Planck diminue lorsque la température augmente. La brillance est donc une fonction croissante de la température.

$$
\boxed{B_\lambda(T_p)<B_\lambda(T_\star)}
$$

### Q67

> [!INDICATION]
> Énumérer les surfaces visibles de l’étoile et de la planète dans chaque configuration. Associer à chacune la brillance de l’objet qui émet.

#### Solution

En disjonction, chaque disque visible contribue suivant son aire et sa brillance. En antitransit total, seule l’étoile contribue. En transit, le disque planétaire entièrement projeté sur l’étoile masque une aire stellaire $\pi a^2$ tandis que l’émission de la planète reste visible.

$$
\boxed{W_{\lambda,t}=\alpha\left[(R^2-a^2)B_\lambda(T_\star)+a^2B_\lambda(T_p)\right]}
$$

$$
\boxed{W_{\lambda,a}=\alpha R^2B_\lambda(T_\star)}
$$

$$
\boxed{W_{\lambda,d}=\alpha\left[R^2B_\lambda(T_\star)+a^2B_\lambda(T_p)\right]}
$$

### Q68

> [!INDICATION]
> Classer les trois puissances calculées en Q67. Placer leurs niveaux dans l’ordre chronologique pendant une orbite circulaire.

#### Solution

Dans le modèle uniforme, le niveau hors éclipses est constant. Les pertes de puissance au transit et à l’antitransit s’écrivent

$$
W_{\lambda,d}-W_{\lambda,t}=\alpha a^2B_\lambda(T_\star).
$$

$$
W_{\lambda,d}-W_{\lambda,a}=\alpha a^2B_\lambda(T_p).
$$

Le transit produit donc le creux le plus profond. Sur une orbite circulaire, les centres des deux creux sont séparés de $T/2$. Le recouvrement partiel aux entrées et aux sorties raccorde les trois niveaux.

~~~text
Wλ
 ↑               disjonction       disjonction
 │ ──╲       ╱──────────────╲__╱────────────────╲       ╱── Wλ,d
 │    ╲_____╱                                   ╲_____╱
 └───────┬────────────────────┬────────────────────┬──────→ t
         0                   T/2                   T
       transit            antitransit           transit
~~~

> [!METHODE]
> Si les surfaces visibles des deux objets restent constantes, leur lumière combinée dessine un plateau. Des valeurs intermédiaires apparaissent pendant les entrées et les sorties, à mesure que les disques se recouvrent.

### Q69

> [!INDICATION]
> Sur le graphique agrandi, observer la puissance entre les événements et comparer sa variation à la disjonction dans le modèle théorique.

> [!INDICATION]
> Se demander si l’hémisphère planétaire visible est éclairé de la même manière avant et après le passage de la planète devant l’étoile.

#### Solution

Sur le panneau agrandi de la figure 11, la puissance hors éclipses augmente à l’approche de l’antitransit et diminue ensuite. Le modèle de Q68 prédit un plateau. **La lumière stellaire réfléchie par la planète explique une modulation de cette forme**. La fraction visible de l’hémisphère éclairé est minimale au transit et maximale juste avant et après l’antitransit. Une face éclairée plus chaude que la face nocturne peut aussi moduler l’émission thermique dans le même sens.

### Q70

> [!INDICATION]
> Dessiner les deux conjonctions de part et d’autre du foyer. Une orbite est parcourue à vitesse aréolaire constante, donc les deux temps se comparent à partir des secteurs orbitaux.

> [!INDICATION]
> Dans le cas proposé, orienter le grand axe dans le plan du ciel. Relier la part de l’aire comprise entre deux conjonctions à la position du foyer, puis observer où se place le creux secondaire.

#### Solution

Prenons une orbite vue par la tranche avec le grand axe perpendiculaire à la visée. Les conjonctions correspondent aux intersections de la droite de visée passant par le foyer avec l’ellipse. Cette droite partage l’ellipse en deux surfaces que balaie successivement le rayon vecteur étoile–planète. Par la loi des aires, l’intervalle de temps entre les conjonctions, rapporté à la période, est la fraction d’aire correspondante.

À $e=0$, les deux surfaces sont égales. Si $A$ est le demi-grand axe, la droite qui les sépare est décalée de $Ae$ par rapport au centre dans la direction du grand axe. En ramenant l’ellipse au disque unité par changement d’échelle selon ses axes, la corde se trouve à une distance $e$ du centre. La fraction d’aire du petit segment diminue continûment quand $e$ augmente. Le décalage de l’antitransit par rapport à la demi-période permet ainsi, dans cette configuration, d’estimer $e$.

Sur la figure 11, l’antitransit a lieu vers $1{,}1\ \mathrm j$ après le transit pour une période proche de $2{,}2\ \mathrm j$. **La figure indique une faible excentricité dans la géométrie considérée.** Cette déduction dépend de l’orientation de l’ellipse. Par exemple, une visée le long du grand axe partage l’ellipse en deux aires égales quelle que soit l’excentricité.

> [!PIEGE]
> Le décalage des dates de conjonction dépend aussi de l’orientation de l’ellipse. La comparaison au milieu de la période contraint l’excentricité sous l’hypothèse géométrique adoptée.

### Q71

> [!INDICATION]
> Si les fluctuations d’orbites distinctes sont indépendantes, calculer la dispersion résiduelle après moyennage du signal replié.

> [!INDICATION]
> Comparer les profondeurs des deux creux à leurs niveaux locaux, sur deux échelles verticales différentes. Imposer le même rapport signal sur bruit aux deux moyennes.

#### Solution

Supposons que le bruit ait la même variance d’une orbite à l’autre et que les réalisations soient indépendantes. Après repliement sur la période, moyenner $n$ orbites préserve la profondeur $S$ et divise l’amplitude du bruit $N$ par $\sqrt n$. Le même rapport signal sur bruit pour les deux événements impose

$$
S_t\sqrt{N_t}=S_a\sqrt{N_a}.
$$

Ainsi,

$$
\boxed{\frac{N_a}{N_t}=\left(\frac{S_t}{S_a}\right)^2}
$$

Par rapport au continuum local, les panneaux de la figure 11 donnent $S_t\simeq7\times10^{-3}$ et $S_a\simeq(1\ \text{à}\ 1{,}5)\times10^{-4}$. Le rapport des profondeurs vaut environ $50$ à $70$.

$$
\boxed{\frac{N_a}{N_t}\simeq\text{quelques }10^3}
$$

> [!METHODE]
> L’estimation suppose des bruits comparables d’une orbite à l’autre et un bruit sans corrélation durable. Un biais qui se reproduit à la même phase ne disparaît pas par moyennage.

## Bilan

- **Rayonnement.** Enchaîner bilan local et intégral, projection de surface, intégration sur les directions et intégration sur le spectre. Q2, Q9 et Q10 sont transposables aux bilans radiatifs où l’on connaît la brillance mais où l’on cherche un flux.
- **Mécanique.** Revoir le référentiel barycentrique, la barrière centrifuge du potentiel effectif et la troisième loi de Kepler. Q19 à Q24 constituent une méthode de résolution pour une force centrale. Q29 à Q31 montrent quels paramètres une projection laisse indéterminés.
- **Optique.** Revoir la somme géométrique complexe et le passage de l’amplitude à l’intensité. Q40 à Q46 séparent trois longueurs utiles sur le graphe d’un réseau, l’écart entre les ordres, la largeur d’un pic et l’étendue de l’enveloppe du motif. Q48 à Q52 ajoutent la normale locale et la conversion focale angle-position.
- **Courbes de lumière.** Associer la profondeur à une aire et les durées à des cordes. Q56 à Q64 permettent de reconstruire le problème inverse à partir d’un croquis de disques. En Q70, la loi des aires relie les phases à la géométrie de l’ellipse. En Q71, l’incertitude de la moyenne décroît comme l’inverse de la racine carrée du nombre d’orbites sous l’hypothèse de bruits indépendants.

Pour vérifier une application sans calculatrice, conserver d’abord l’expression littérale puis estimer séparément les unités, les puissances de dix et les facteurs géométriques. Les figures 4, 10 et 11 du PDF suffisent pour les lectures approximatives utilisées ici. La figure 10 donne des rapports de longueurs sous l’hypothèse d’une échelle affine de phase, et la durée absolue utilisée vient de Q62.
