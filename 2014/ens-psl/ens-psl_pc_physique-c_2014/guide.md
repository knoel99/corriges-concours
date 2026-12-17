# ENS-PSL PC — Physique C 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, avec calculatrice, suit le trajet du signal mesuré par Planck. Elle part du rayonnement cosmologique, ajoute l'émission produite dans la Galaxie, puis examine comment le détecteur recueille une puissance très faible et comment on le maintient assez froid pour la mesurer.

- **Q1 à Q24.** Les intégrales d'angle solide relient les grandeurs photométriques. La loi de Planck sert ensuite à étudier le refroidissement cosmologique, le dipôle et les fluctuations de température.
- **Q25 à Q42.** Une même section efficace intervient dans l'absorption et l'émission d'un grain. Le bilan de puissance d'un grain puis l'équation de transfert expliquent le contraste des poussières selon la direction.
- **Q43 à Q63.** La résolution de diffraction fixe le pas du balayage. Le bilan thermique de l'absorbeur et le circuit de la thermistance donnent ensuite une sensibilité et un temps de réponse.
- **Q64 à Q86.** Trois bilans thermodynamiques donnent les mécanismes et les limites du refroidissement par détente, évaporation et dilution.

Les quatre parties sont largement indépendantes. Des groupes abordables comme Q1–Q5, Q25–Q32, Q43–Q45 et Q73–Q75 permettent de commencer une partie rapidement. Pour gagner du temps sur les calculs longs, garder les expressions littérales jusqu'au bout et réutiliser les résultats fournis par l'énoncé lorsqu'une démonstration antérieure a bloqué. Les indications sont conçues pour être lues une par une, avec un nouvel essai avant d'ouvrir la solution.

## I. Le fond diffus cosmologique

L'**intensité spécifique** est une puissance par surface projetée, par angle solide et par intervalle de fréquence. Une intégrale de flux compte le signe de la projection sur la normale. La pression de radiation utilise le carré de cette projection parce qu'on projette aussi la quantité de mouvement des photons.

Pour le **corps noir**, le rapport $h\nu/(kT)$ compare l'énergie d'un photon à l'échelle thermique. Il sert à organiser les développements asymptotiques, les intégrales spectrales et la recherche du maximum. En thermodynamique, le travail de pression reçu lors d'une variation de volume vaut $-p\,\mathrm dV$. Une détente réversible et adiabatique conserve l'entropie, ce qui fournit la relation entre température et volume.

### Q1

> [!INDICATION]
> Isoler les facteurs qui multiplient l'intensité spécifique dans l'énergie élémentaire. Regarder ensuite l'effet de l'intégration angulaire et celui de la division par une vitesse.

#### Solution

L'énergie élémentaire est le produit de $I_\nu$ par une surface, une durée, un angle solide et une largeur de bande en fréquence. L'intégration angulaire et le facteur $1/c$ donnent ensuite les unités de $u_\nu$ et $F_\nu$.

| Grandeur | Unité SI |
| --- | --- |
| $I_\nu$ | $\mathrm{W\,m^{-2}\,sr^{-1}\,Hz^{-1}}$ |
| $u_\nu$ | $\mathrm{J\,m^{-3}\,Hz^{-1}}$ |
| $F_\nu$ | $\mathrm{W\,m^{-2}\,Hz^{-1}}$ |

> [!METHODE]
> Garder le symbole du stéradian quand une grandeur est donnée par unité d'angle solide. Un intervalle spectral en hertz et une durée en secondes ont des rôles différents dans la définition.

### Q2

> [!INDICATION]
> Délimiter l'ensemble des photons qui peuvent atteindre la surface pendant $\mathrm dt$ depuis une direction donnée. Quelle aire voient-ils lorsqu'ils arrivent obliquement ?

> [!INDICATION]
> Utiliser la section projetée du prisme, puis multiplier le nombre de photons par leur énergie individuelle.

#### Solution

Dans la direction $\vec u$, pendant $\mathrm dt$, les photons traversant $\mathrm dA$ occupent un prisme de longueur $c\,\mathrm dt$ et de section projetée $\cos\theta\,\mathrm dA$ pour $\cos\theta>0$. Leur nombre dans les intervalles choisis est le volume du prisme multiplié par $N_\nu(\theta,\phi)\,\mathrm d\nu\,\mathrm d\Omega$. En multipliant par l'énergie $h\nu$ d'un photon, il vient

$$
\mathrm dE_\nu=h\nu\,N_\nu(\theta,\phi)c\cos\theta\,\mathrm dA\,\mathrm dt\,\mathrm d\Omega\,\mathrm d\nu.
$$

L'identification à la définition de $I_\nu$ donne

$$
\boxed{I_\nu=h\nu c\,N_\nu(\theta,\phi)}.
$$

La même relation vaut dans le sens opposé en prenant le flux signé avec la normale $\vec n$.

### Q3

> [!INDICATION]
> Revenir à la différence entre un nombre de photons par unité d'angle solide et le nombre total à fréquence fixée. Quelle intégrale faut-il faire ?

#### Solution

L'isotropie rend $N_\nu$ indépendant de la direction. Son intégrale sur les $4\pi$ stéradians vaut $n_\nu$. Ainsi,

$$
\boxed{I_\nu=\frac{h\nu c}{4\pi}\,n_\nu}.
$$

### Q4

> [!INDICATION]
> Repérer le seul facteur angulaire dans chacune des deux intégrales. Pour celle contenant $\cos^2\theta$, prendre $z=\cos\theta$ comme variable.

#### Solution

L'intégrale angulaire de $1$ vaut $4\pi$. Avec $z=\cos\theta$, celle de $\cos^2\theta$ vaut $2\pi\int_{-1}^1 z^2\,\mathrm dz$, soit $4\pi/3$. On obtient

$$
\boxed{u_\nu=\frac{4\pi}{c}I_\nu}.
$$

$$
\boxed{p_\nu=\frac{4\pi}{3c}I_\nu}.
$$

Le rapport est le même à toutes les fréquences. Après intégration,

$$
\boxed{p=\frac{u}{3}}.
$$

> [!METHODE]
> La moyenne angulaire du carré d'une composante d'un vecteur unitaire isotrope se lit aussi par symétrie. Les trois carrés ont même moyenne et leur somme vaut un.

### Q5

> [!INDICATION]
> Couper l'intégrale de flux au plan tangent à l'élément de surface. Observer le signe de $\cos\theta$ sur chaque domaine.

#### Solution

Pour le flux selon $+\vec n$, on intègre sur $0\le\theta\le\pi/2$.

$$
F_\nu^+=2\pi I_\nu\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm d\theta.
$$

$$
\boxed{F_\nu^+=\pi I_\nu}.
$$

Sur l'autre hémisphère, le flux a le même module et une projection opposée sur $\vec n$.

$$
\boxed{F_\nu^-=-\pi I_\nu}.
$$

Le flux net à travers la surface est donc **nul**. Avec une normale orientée selon $-\vec n$, le flux dans ce sens a pour valeur positive $\pi I_\nu$.

> [!PIEGE]
> Le mot « flux » peut désigner une grandeur orientée ou son module. Avant d'additionner des contributions, les projeter sur la même normale.

### Q6

> [!INDICATION]
> À température fixée, réécrire la dépendance de l'intensité en fonction de $x$. La dérivée logarithmique transforme le quotient en une différence de deux termes simples.

> [!INDICATION]
> Isoler l'exponentielle après l'annulation de la dérivée, en gardant la condition $x>0$.

#### Solution

Posons $A=3+\beta$. À température fixée, $I_\nu$ est proportionnelle à $x^A/(\mathrm e^x-1)$. Le maximum recherché est intérieur, avec $x>0$. En annulant la dérivée logarithmique,

$$
\frac{A}{x}=\frac{\mathrm e^x}{\mathrm e^x-1}.
$$

Sous la forme demandée, cela donne

$$
\boxed{\mathrm e^x=f_\beta(x)}.
$$

$$
\boxed{f_\beta(x)=\frac{3+\beta}{3+\beta-x}}.
$$

> [!PIEGE]
> L'équation de stationnarité est obtenue pour une intensité strictement positive. La racine formelle $x=0$ de l'équation réarrangée est un point du bord, où le spectre tend vers zéro.

### Q7

> [!INDICATION]
> Écrire $x$ comme la valeur indiquée par l'énoncé diminuée d'un petit écart. Chercher une relation où l'écart multiplie une exponentielle que l'on puisse développer.

> [!INDICATION]
> Pour la variation avec $\beta$, exprimer $3+\beta$ en fonction de $x$ et étudier le sens de variation de cette fonction sur $x>0$.

#### Solution

Écrivons $x=A-\delta$ avec $\delta$ petit et positif. La relation de Q6 devient

$$
\delta\,\mathrm e^{-\delta}=A\,\mathrm e^{-A}.
$$

Le membre de gauche vaut $\delta+O(\delta^2)$. Comme $\nu=(kT/h)x$, le premier ordre donne

$$
\boxed{\nu_{m,\beta}\simeq\frac{kT}{h}(3+\beta)\bigl(1-\mathrm e^{-(3+\beta)}\bigr)}.
$$

À température fixée, $\nu_{m,\beta}$ augmente avec $\beta$. En effet, $A=x/(1-\mathrm e^{-x})$ est une fonction croissante de $x>0$, puisque $1-(1+x)\mathrm e^{-x}>0$. Pour le corps noir, la formule approchée donne

$$
\boxed{\frac{\nu_{m,0}}{T}\simeq 59{,}4\ \mathrm{GHz\,K^{-1}}}.
$$

La résolution numérique de l'équation exacte donne $x\simeq2{,}8214$, soit $58{,}8\ \mathrm{GHz\,K^{-1}}$.

Le paramètre qui contrôle le développement est $A\,\mathrm e^{-A}$. Pour le corps noir, la correction de premier ordre vaut environ $0{,}15$ en $x$, ce qui laisse un écart d'environ $1\,\%$ sur la fréquence par rapport à la résolution exacte. Pour les indices de poussières de Q28, $A$ augmente et l'écart devient plus faible.

### Q8

> [!INDICATION]
> Partir du flux sortant à une fréquence donnée et insérer la loi d'émissivité. Pour retrouver l'intégrale du formulaire, choisir la variable sans dimension qui apparaît dans l'exponentielle.

#### Solution

La loi d'émissivité donne $I_\nu=\Lambda\nu^\beta B_\nu(T)$. En utilisant Q5,

$$
F=\frac{2\pi h\Lambda}{c^2}\int_0^\infty \frac{\nu^{3+\beta}}{\mathrm e^{h\nu/(kT)}-1}\,\mathrm d\nu.
$$

Le changement de variable $x=h\nu/(kT)$ fait apparaître l'intégrale $Q(3+\beta)$ et le facteur $(kT/h)^{4+\beta}$.

$$
\boxed{F=\sigma_{\beta,\Lambda}T^{4+\beta}}.
$$

$$
\boxed{\sigma_{\beta,\Lambda} =\frac{2\pi\Lambda k^{4+\beta}}{c^2 h^{3+\beta}}\,Q(3+\beta)}.
$$

> [!METHODE]
> Dans une intégrale spectrale, remplacer à la fois la fréquence dans l'intégrande et la largeur élémentaire $\mathrm d\nu$. Cette dernière apporte une puissance supplémentaire de $T$.

### Q9

> [!INDICATION]
> Spécialiser le résultat de Q8 aux paramètres du corps noir, puis prendre dans le formulaire la valeur de l'intégrale requise.

#### Solution

Pour $\Lambda=1$ et $\beta=0$, le formulaire donne $Q(3)=\pi^4/15$. On en déduit

$$
\sigma=\frac{2\pi^5 k^4}{15c^2h^3}.
$$

$$
\boxed{\sigma\simeq5{,}67\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}}.
$$

### Q10

> [!INDICATION]
> Comparer, à même fréquence, l'énergie volumique de Q4 et le flux sortant de Q5. Intégrer ensuite sur les fréquences.

#### Solution

Les résultats de Q4 et Q5 donnent $F_\nu^+=cu_\nu/4$. L'intégration spectrale et la loi de Stefan-Boltzmann conduisent à

$$
\boxed{u(T)=\frac{4\sigma}{c}\,T^4}.
$$

> [!PIEGE]
> La loi de Stefan-Boltzmann donne la puissance surfacique émise dans l'hémisphère sortant. Dans un bain isotrope, cette puissance est compensée par ce qui traverse la surface en sens inverse.

### Q11

> [!INDICATION]
> Distinguer deux comparaisons. D'abord, à une fréquence donnée, étudier le dénominateur quand $T$ varie. Ensuite, utiliser Q7 pour déplacer les maxima et les limites de Q12 pour compléter les tracés.

#### Solution

Les deux courbes partent de l'origine avec une croissance quadratique, culminent et s'éteignent exponentiellement (Q12). Le maximum se décale vers les fréquences élevées proportionnellement à $T$. En outre, $B_\nu(T)$ croît avec $T$ à chaque $\nu>0$, puisque le dénominateur de la loi de Planck décroît. La courbe à $T_2$ est donc au-dessus de celle à $T_1$ partout pour $\nu>0$. Son pic est plus élevé et plus à droite.

```text
Bν
↑
│                  ╭────╮       T₂
│              ╭───╯    ╰────╮
│           ╭──╯             ╰────────╮
│        ╭──╯                         ╰───
│      ╱ ╭────╮       T₁
│    ╱ ╭─╯    ╰──────╮
│  ╱ ╭─╯             ╰────────────────────
└────────────────────────────────────────→ ν
```

Le rapport des fréquences aux sommets est $T_2/T_1$. Sur un même axe vertical, le rapport des hauteurs des sommets vaut $(T_2/T_1)^3$ puisque l'argument de l'exponentielle est identique aux deux maxima.

> [!METHODE]
> À la position du maximum, $h\nu/(kT)$ reste fixe. Le facteur $\nu^3$ de la loi de Planck permet alors de comparer les hauteurs des pics sur un dessin fait avec les mêmes axes.

### Q12

> [!INDICATION]
> Dans chaque limite, simplifier d'abord $\mathrm e^x-1$. Déterminer quand le terme $1$ peut être négligé et quand il annule le terme constant du développement.

#### Solution

Aux basses fréquences, $\mathrm e^x-1\simeq x$ pour $x=h\nu/(kT)$. La loi de Rayleigh-Jeans est

$$
\boxed{B_\nu(T)\simeq\frac{2kT\nu^2}{c^2}}.
$$

Aux hautes fréquences, $\mathrm e^x-1\simeq\mathrm e^x$. La loi de Wien est

$$
\boxed{B_\nu(T)\simeq\frac{2h\nu^3}{c^2}\,\mathrm e^{-h\nu/(kT)}}.
$$

### Q13

> [!INDICATION]
> Relier une grandeur totale et sa densité volumique à l'aide d'une intégrale sur l'enceinte. Se servir de l'uniformité du rayonnement.

#### Solution

La densité d'énergie $u(T)$ est uniforme dans l'enceinte. L'énergie du rayonnement s'obtient en l'intégrant sur le volume.

$$
\boxed{U(T,V)=u(T)V}.
$$

### Q14

> [!INDICATION]
> Différentier l'énergie de Q13, puis isoler la chaleur reçue en tenant compte du travail de pression. Identifier les coefficients devant les deux différentielles indépendantes.

> [!INDICATION]
> Pour l'entropie, considérer une transformation réversible entre états d'équilibre voisins et appliquer le second principe.

#### Solution

Avec le travail de pression reçu $-p\,\mathrm dV$ et $p=u/3$, le premier principe donne

$$
\delta Q=V\frac{\mathrm du}{\mathrm dT}\,\mathrm dT+(u+p)\,\mathrm dV.
$$

Puisque $u$ est proportionnelle à $T^4$,

$$
\boxed{C_V=\frac{4Vu}{T}}.
$$

$$
\boxed{\ell=\frac{4u}{3}}.
$$

Pour une évolution réversible entre états d'équilibre, $\mathrm dS=\delta Q_{\mathrm{rev}}/T$. Il vient

$$
\boxed{\mathrm dS=\frac{4Vu}{T^2}\,\mathrm dT+\frac{4u}{3T}\,\mathrm dV}.
$$

> [!PIEGE]
> Le terme en $\mathrm dV$ a deux origines. Il traduit la variation de $U$ à température fixée et le travail de pression qu'il faut compenser dans le bilan de chaleur.

### Q15

> [!INDICATION]
> Intégrer la différentielle d'entropie le long d'un chemin à volume fixé. La constante d'intégration peut dépendre de $V$ avant application du troisième principe.

#### Solution

À volume fixé, le coefficient de $\mathrm dT$ dans $\mathrm dS$ vaut $16\sigma VT^2/c$. Son intégration de $0$ à $T$, avec $S(0,V)=0$, donne

$$
\boxed{S(T,V)=\frac{16\sigma}{3c}\,VT^3}.
$$

La dérivée à température fixée vaut $16\sigma T^3/(3c)$, conformément au terme en $\mathrm dV$ de Q14.

### Q16

> [!INDICATION]
> Déterminer la conséquence sur $S$ des deux mots « adiabatique » et « réversible ». Rapprocher l'invariant obtenu de la forme de la loi de Laplace.

#### Solution

La détente adiabatique réversible conserve l'entropie. Q15 impose donc $VT^3$ constant, d'où

$$
\boxed{T\propto V^{-1/3}}.
$$

Dans l'écriture de Laplace, $TV^{\gamma-1}$ est constant. On lit **$\gamma=4/3$**. Cela donne aussi $pV^{4/3}$ constant puisque $p=u/3$.

### Q17

> [!INDICATION]
> Relier le facteur d'échelle à la taille linéaire d'un volume comobile. Que vaut ce facteur aujourd'hui dans l'expression fournie ?

> [!INDICATION]
> Pour vérifier l'ordre de grandeur du calcul, évaluer d'abord l'argument de la fonction sinus hyperbolique à l'époque d'émission.

#### Solution

Comme $V\propto R^3$, Q16 donne $T(t)R(t)$ constant. La normalisation est $R(t_0)=1$. On obtient

$$
T_{\mathrm{CMB}}=T_{\mathrm{LSS}}\left[\frac{\sinh(bt_{\mathrm{LSS}}/t_0)}{\sinh b}\right]^{2/3}.
$$

Le facteur d'échelle à l'émission vaut $7{,}86\times10^{-4}$. La température **donnée par ce modèle vaut $2{,}36\ \mathrm K$**. Pour les questions suivantes, on adopte la valeur imposée $2{,}725\ \mathrm K$.

Numériquement, $bt_{\mathrm{LSS}}/t_0\simeq3{,}23\times10^{-5}$. Le sinus hyperbolique du numérateur est donc pratiquement égal à son argument. Le rapport des deux sinus hyperboliques est proche de $2{,}20\times10^{-5}$, sur lequel on applique ensuite la puissance $2/3$.

### Q18

> [!INDICATION]
> Prendre la valeur de température prescrite après Q17 et reprendre le rapport fréquence sur température calculé en Q7.

#### Solution

Le maximum de $B_\nu(T_{\mathrm{CMB}})$ est obtenu en multipliant le rapport de Q7 par $T_{\mathrm{CMB}}$. La formule approchée donne $162\ \mathrm{GHz}$ et l'équation exacte donne $160\ \mathrm{GHz}$.

$$
\boxed{\nu_{\max}\simeq1{,}6\times10^{11}\ \mathrm{Hz}}.
$$

### Q19

> [!INDICATION]
> Situer les neuf fréquences, sur un axe allant de quelques dizaines à plusieurs centaines de gigahertz, par rapport au maximum de Q18. Faire le lien avec la présence d'autres sources sur le ciel.

#### Solution

Les canaux à $143$ et $217\ \mathrm{GHz}$ encadrent le maximum du CMB. Les neuf bandes échantillonnent aussi les deux flancs du spectre. La couverture de fréquences fournit une signature spectrale pour **distinguer le CMB des émissions galactiques**, notamment celle des poussières dans les canaux de haute fréquence.

### Q20

> [!INDICATION]
> Appliquer la relation photon-intensité dans les deux référentiels, ce qui fait apparaître un facteur supplémentaire par rapport à la transformation de $N_\nu$.

> [!INDICATION]
> Insérer la loi de Planck écrite avec $\nu_e$, puis exprimer toute l'intensité en fonction de la fréquence effectivement mesurée.

#### Solution

Notons $\mathcal D(\vartheta)=\nu_o/\nu_e$ le facteur Doppler donné. Comme $N_o/N_e=\mathcal D^2$, la relation de Q2 donne

$$
I_o(\nu_o,\vartheta)=\mathcal D^3 B_{\nu_e}(T_{\mathrm{CMB}}).
$$

Avec $\nu_e=\nu_o/\mathcal D$, le préfacteur est $2h\nu_o^3/c^2$. L'exponentielle est évaluée en $h\nu_o/(k\mathcal D T_{\mathrm{CMB}})$. **Le spectre observé est donc celui d'un corps noir** de température directionnelle

$$
\boxed{T(\vartheta)=T_{\mathrm{CMB}}\frac{\sqrt{1-v^2/c^2}}{1-(v/c)\cos\vartheta}}.
$$

> [!METHODE]
> La loi de transformation donnée laisse $I_\nu/\nu^3$ invariant le long de la correspondance entre fréquences et directions. C'est la raison pour laquelle la forme spectrale de Planck est conservée dans une direction donnée.

### Q21

> [!INDICATION]
> Examiner séparément le premier ordre de la racine carrée et celui de l'inverse du dénominateur. Comparer ensuite la forme angulaire à la projection d'un vecteur fixe.

#### Solution

Le numérateur diffère de $1$ à l'ordre deux en $v/c$. L'inverse du dénominateur donne au premier ordre

$$
\boxed{T(\vartheta)=T_{\mathrm{CMB}}\left(1+\frac{v}{c}\cos\vartheta\right)+O\!\left(T_{\mathrm{CMB}}\frac{v^2}{c^2}\right)}.
$$

La perturbation est proportionnelle à $\cos\vartheta$, positive vers $\vec v$, négative dans la direction opposée et nulle dans le plan perpendiculaire. Cette dépendance angulaire caractérise un **dipôle**.

### Q22

> [!INDICATION]
> Identifier les deux angles où le signal de Q21 est extrémal. La donnée est un écart entre ces valeurs.

#### Solution

Les deux extrema de température correspondent à $\cos\vartheta=\pm1$. Leur écart vaut $2T_{\mathrm{CMB}}v/c$ au premier ordre. Avec $\Delta T_{\mathrm{dipole}}=6{,}692\ \mathrm{mK}$,

$$
v=\frac{c\,\Delta T_{\mathrm{dipole}}}{2T_{\mathrm{CMB}}}.
$$

$$
\boxed{v\simeq368\ \mathrm{km\,s^{-1}}}.
$$

> [!PIEGE]
> Une amplitude du terme en $\cos\vartheta$ et une amplitude crête-à-crête diffèrent d'un facteur deux. On peut le retrouver en écrivant les deux températures avant de soustraire.

### Q23

> [!INDICATION]
> Utiliser le modèle d'orbite circulaire. Pour la Terre, on peut équilibrer accélération centripète et gravitation. Pour le système solaire, employer le rayon et la période galactiques du formulaire.

#### Solution

Pour une orbite terrestre traitée comme circulaire, la gravitation solaire fournit l'accélération centripète. Il vient

$$
v_{\mathrm T}=\sqrt{\frac{GM_\odot}{D_{\mathrm T}}}.
$$

$$
\boxed{v_{\mathrm T}\simeq3{,}0\times10^4\ \mathrm{m\,s^{-1}}}.
$$

Pour le mouvement galactique, on divise le périmètre $2\pi D_\odot$ par la période orbitale solaire, soit environ $7{,}26\times10^{15}\ \mathrm s$.

$$
\boxed{v_{\mathrm{Gal}}\simeq2{,}3\times10^5\ \mathrm{m\,s^{-1}}}.
$$

### Q24

> [!INDICATION]
> La fréquence de mesure reste fixée pendant la perturbation. Identifier le facteur de la loi de Planck qui change avec $T$.

> [!INDICATION]
> Écrire une dérivée logarithmique et convertir la variation de $x$ en variation relative de température avant d'évaluer les constantes.

#### Solution

À fréquence fixée, $x=h\nu/(kT)$ varie selon $\delta x=-x\,\delta T/T$. Le préfacteur de $B_\nu$ est constant et sa dérivée logarithmique par rapport à $x$ vaut $-\mathrm e^x/(\mathrm e^x-1)$. Au premier ordre,

$$
\boxed{\frac{\delta B_\nu}{B_\nu}=\frac{\delta T_{\mathrm{CMB}}}{T_{\mathrm{CMB}}}\,g\!\left(\frac{h\nu}{kT_{\mathrm{CMB}}}\right)}.
$$

$$
\boxed{g(x)=\frac{x}{1-\mathrm e^{-x}}}.
$$

À $143\ \mathrm{GHz}$, $x\simeq2{,}52$ et $g(x)\simeq2{,}74$. Pour une fluctuation relative de température de $10^{-5}$, **la fluctuation relative d'intensité vaut environ $2{,}7\times10^{-5}$**.

> [!METHODE]
> On peut vérifier le coefficient de conversion à ses deux extrémités. En régime de Rayleigh-Jeans l'intensité est proportionnelle à $T$. Dans la loi de Wien, elle devient beaucoup plus sensible à $T$ lorsque l'exponentielle domine.

## II. L'émission thermique des poussières de la Galaxie

La **section efficace** transforme une densité volumique d'obstacles en coefficient d'atténuation par unité de longueur. L'épaisseur optique est l'intégrale de ce coefficient le long du rayon. Pour la poussière en équilibre thermique, la loi de Kirchhoff fournie par l'énoncé relie l'émission à la même section efficace.

La variation d'intensité le long d'un trajet associe une perte proportionnelle à l'intensité déjà présente et un terme source propre au milieu. En régime stationnaire pour un grain, on compare de même une puissance absorbée définie par le flux reçu et une puissance émise calculée sur toute sa surface.

### Q25

> [!INDICATION]
> Diviser la loi d'atténuation par l'intensité. Exprimer les dimensions de la densité de grains et de l'élément de trajet.

#### Solution

Dans $\mathrm d I_\nu/I_\nu=-\sigma_\nu n_d\,\mathrm ds$, le membre de gauche est sans dimension. Comme $n_d$ est une densité volumique,

$$
\boxed{[\sigma_\nu]=\text{longueur}^2}.
$$

L'unité SI de la section efficace est le $\mathrm m^2$.

### Q26

> [!INDICATION]
> Séparer les variables en choisissant l'entrée du milieu pour la condition initiale. Reconnaître le produit qui constitue l'épaisseur optique.

#### Solution

Dans un milieu homogène, $\sigma_\nu n_d$ est constant. L'intégration de $\mathrm d I_\nu/I_\nu=-\sigma_\nu n_d\,\mathrm ds$ avec la condition d'entrée donne

$$
\boxed{I_\nu(s)=I_\nu(0)\,\mathrm e^{-\tau_\nu(s)}}.
$$

L'épaisseur optique $\tau_\nu(s)=\sigma_\nu n_d s$ est sans dimension.

### Q27

> [!INDICATION]
> Convertir en longueur d'onde l'extrémité de la bande qui met le plus à l'épreuve l'approximation. Comparer à la borne du modèle et à la taille des grains.

#### Solution

À la fréquence maximale, de l'ordre de $1\ \mathrm{THz}$, la longueur d'onde minimale est $c/\nu_{\max}\simeq300\ \mathrm{\mu m}$. Elle dépasse $100\ \mathrm{\mu m}$ et reste très supérieure au plus grand rayon indiqué pour les grains, de l'ordre de $0{,}3\ \mathrm{\mu m}$. **La loi d'émissivité à grande longueur d'onde s'applique sur toute la bande de Planck.**

### Q28

> [!INDICATION]
> Reconnaître le modèle spectral de Q6 en identifiant la puissance de $\nu$ qui multiplie la fonction de Planck. Reprendre ensuite l'estimation du maximum de Q7.

#### Solution

Avec $T_d=17\ \mathrm K$, on applique la formule de Q7 au produit $\varepsilon_\nu B_\nu(T_d)$.

$$
\nu_{m,\beta}\simeq\frac{kT_d}{h}(3+\beta)\bigl(1-\mathrm e^{-(3+\beta)}\bigr).
$$

| Indice $\beta$ | Fréquence au maximum |
| --- | --- |
| $1$ | $1{,}39\ \mathrm{THz}$ |
| $2$ | $1{,}76\ \mathrm{THz}$ |

Les maxima correspondent respectivement à des longueurs d'onde d'environ $216$ et $170\ \mathrm{\mu m}$.

### Q29

> [!INDICATION]
> Calculer d'abord la puissance sortante d'un petit élément de surface du grain. Intégrer ensuite ce flux sur toute la sphère.

#### Solution

Le flux spectral sortant par unité de surface vaut $\pi I_\nu$ d'après Q5. Il est uniforme sur la sphère de surface $4\pi a^2$. Avec $I_\nu=\varepsilon_0 a\nu^\beta B_\nu(T_d)$, la puissance spectrale du grain vérifie

$$
\boxed{\mathrm dP_e=4\pi^2a^3\varepsilon_0\,\nu^\beta B_\nu(T_d)\,\mathrm d\nu}.
$$

> [!PIEGE]
> La surface rayonnante d'une sphère et la section interceptée par un faisceau collimaté sont deux grandeurs géométriques différentes. Leur rôle apparaît respectivement dans Q29 et Q32.

### Q30

> [!INDICATION]
> Réutiliser l'intégrale spectrale de Q8 avec le coefficient d'émissivité approprié au grain, ou effectuer le même changement de variable dans Q29.

#### Solution

Dans le modèle d'émissivité donné, on intègre Q29 sur toutes les fréquences. On peut aussi multiplier le flux de Q8, avec $\Lambda=\varepsilon_0a$, par la surface du grain. Il vient

$$
\boxed{P_e(a,T_d,\beta)=\frac{8\pi^2a^3\varepsilon_0 k^{4+\beta}}{c^2 h^{3+\beta}}\,Q(3+\beta)\,T_d^{4+\beta}}.
$$

### Q31

> [!INDICATION]
> Identifier le flux par unité de surface émis par un corps noir, puis exprimer la surface stellaire à laquelle il s'applique.

#### Solution

Le flux sortant de l'étoile est $\sigma T_\star^4$. Sa puissance totale est ce flux multiplié par la surface de l'étoile.

$$
\boxed{P_\star=4\pi R_\star^2\sigma T_\star^4}.
$$

### Q32

> [!INDICATION]
> Déterminer le flux stellaire reçu à la distance $d$ par conservation de la puissance. Chercher ensuite la surface qui intercepte le faisceau vu de l'étoile.

#### Solution

À la distance $d$, la puissance stellaire se répartit sur une sphère de surface $4\pi d^2$. Le grain intercepte un faisceau de section $\pi a^2$ et l'absorbe avec une efficacité supposée égale à $1$. Ainsi,

$$
P_a=\pi a^2\frac{P_\star}{4\pi d^2}.
$$

$$
\boxed{P_a=\pi\sigma T_\star^4\left(\frac{aR_\star}{d}\right)^2}.
$$

### Q33

> [!INDICATION]
> Poser le bilan de puissance stationnaire et isoler d'abord la puissance $4+\beta$ de la température.

> [!INDICATION]
> Remplacer la constante de Stefan par son expression issue de l'intégrale de Planck pour simplifier les facteurs communs.

#### Solution

À l'équilibre thermique, $P_e=P_a$. On simplifie par $a^2$ et on remplace $\sigma$ par l'expression de Q9, sous la forme $\sigma=2\pi k^4Q(3)/(c^2 h^3)$. Il reste

$$
T_d^{4+\beta}=\frac{Q(3)}{4\varepsilon_0Q(3+\beta)}\left(\frac hk\right)^\beta \frac{T_\star^4}{a}\left(\frac{R_\star}{d}\right)^2.
$$

D'où la forme demandée,

$$
\boxed{T_d=C_\beta\left[\frac{T_\star^4}{a}\left(\frac{R_\star}{d}\right)^2\right]^{1/(4+\beta)}}.
$$

$$
\boxed{C_\beta=\left[\frac{Q(3)}{4\varepsilon_0Q(3+\beta)} \left(\frac hk\right)^\beta\right]^{1/(4+\beta)}}.
$$

### Q34

> [!INDICATION]
> Convertir le rayon du grain en mètres, ainsi que le rayon stellaire et la distance. L'exposant final porte sur l'ensemble du terme de chauffage et du facteur dépendant de la taille du grain.

#### Solution

Dans Q33, on prend $a=10^{-7}\ \mathrm m$, $R_\star=1{,}33\times10^9\ \mathrm m$ et $d=1{,}50\times10^{12}\ \mathrm m$. Avec $\beta=2$ et $T_\star=9700\ \mathrm K$, **la température calculée dans le modèle** est

$$
\boxed{T_d\simeq3{,}6\times10^2\ \mathrm K}.
$$

La dépendance en distance se lit directement dans Q33. Une fois le type de grain et l'étoile fixés, augmenter $d$ divise le chauffage comme $d^{-2}$ et réduit la température seulement comme $d^{-2/(4+\beta)}$. La vérification du domaine spectral est faite à la question suivante.

### Q35

> [!INDICATION]
> Comparer l'éclairement direct de l'étoile au champ diffus qui chauffe normalement les grains. Tester aussi la validité de l'émissivité en évaluant où le spectre calculé culmine.

#### Solution

Le grain est placé près d'une étoile chaude et lumineuse. Le flux reçu, proportionnel à $T_\star^4(R_\star/d)^2$, est bien plus intense que le champ de rayonnement galactique moyen auquel se rapportent les $10$ à $20\ \mathrm K$ de l'introduction.

La température de Q34 implique aussi, via Q7, un maximum d'émission à une fréquence correspondant à une longueur d'onde d'environ $8\ \mathrm{\mu m}$. Cette valeur sort du domaine de la loi d'émissivité adoptée, qui commence vers $100\ \mathrm{\mu m}$. **Q34 donne une estimation formelle** à cette distance.

### Q36

> [!INDICATION]
> Comparer l'énergie d'un seul photon à l'énergie nécessaire pour augmenter notablement la température du grain. Examiner le scénario si la durée de refroidissement est plus courte que l'attente avant le photon suivant.

#### Solution

Pour un agrégat de quelques atomes, l'énergie d'un photon peut représenter une fraction importante de l'énergie interne vibratoire. La capacité thermique est très faible et un événement d'absorption entraîne un échauffement important, suivi d'un refroidissement radiatif avant l'absorption suivante. **Le bilan à température constante est alors inadéquat**. Il faut décrire des absorptions et refroidissements successifs, même si les puissances moyennes se compensent.

### Q37

> [!INDICATION]
> Partir de la puissance spectrale totale émise par une sphère. En raison de l'isotropie de l'émission vue de loin, quelle fraction va dans l'angle solide demandé ?

#### Solution

La puissance totale de Q29 se répartit isotropiquement dans $4\pi$ stéradians. On en prend la fraction $\mathrm d\Omega/(4\pi)$. Comme $\sigma_\nu=\pi a^2\varepsilon_\nu$, il vient

$$
\boxed{\mathrm d^2P_e=\sigma_\nu B_\nu(T_d)\,\mathrm d\Omega\,\mathrm d\nu}.
$$

### Q38

> [!INDICATION]
> Compter les grains par le volume de la tranche. Écrire la définition de la variation d'intensité avec une surface normale au rayon, puis identifier les deux expressions de la puissance.

#### Solution

La tranche contient $n_d\,\mathrm dA\,\mathrm ds$ grains. On multiplie la puissance de Q37 par ce nombre, puis on identifie la puissance résultante à $\mathrm d I_\nu^+\,\mathrm dA\,\mathrm d\Omega\,\mathrm d\nu$. La section est perpendiculaire au rayon, donc le facteur de projection vaut $1$.

$$
\boxed{\mathrm d I_\nu^+=\sigma_\nu n_d B_\nu(T_d)\,\mathrm ds}.
$$

### Q39

> [!INDICATION]
> Écrire séparément le gain par émission et la perte par absorption sur un même trajet élémentaire. Regrouper les facteurs géométriques et matériels en introduisant l'épaisseur optique.

#### Solution

On ajoute au gain de Q38 la perte par absorption de Q25, proportionnelle à l'intensité déjà présente. Le facteur commun $\sigma_\nu n_d\,\mathrm ds$ est $\mathrm d\tau_\nu$.

$$
\boxed{\frac{\mathrm d I_\nu}{\mathrm d\tau_\nu}=B_\nu(T_d)-I_\nu}.
$$

### Q40

> [!INDICATION]
> Avec une source uniforme, étudier l'écart à la solution constante de l'équation différentielle. Imposer ensuite la condition à l'entrée.

> [!INDICATION]
> Dans le cas mince, développer l'exponentielle à l'ordre un dans chacun des termes de la solution.

#### Solution

La température des grains est uniforme. L'écart $I_\nu-B_\nu(T_d)$ décroît exponentiellement avec l'épaisseur optique. À la sortie,

$$
\boxed{I_\nu(L)=I_\nu(0)\,\mathrm e^{-\tau_\nu(L)}+ B_\nu(T_d)\bigl(1-\mathrm e^{-\tau_\nu(L)}\bigr)}.
$$

À l'entrée, **$I_\nu(0)=B_\nu(T_{\mathrm{CMB}})$** dans le modèle du CMB moyen. En milieu optiquement épais, l'intensité tend vers $B_\nu(T_d)$. En milieu optiquement mince, le développement au premier ordre donne

$$
\boxed{I_\nu(L)=I_\nu(0)+\bigl[B_\nu(T_d)-I_\nu(0)\bigr]\tau_\nu(L)+O\!\left(\tau_\nu(L)^2\right)}.
$$

On peut lire la solution comme une somme de deux contributions pondérées. L'intensité incidente porte un poids $\mathrm e^{-\tau_\nu(L)}$ et le rayonnement thermique du nuage porte le poids complémentaire. La somme des deux poids vaut un. Cette structure vérifie les deux cas limites d'un nuage transparent et d'un nuage très opaque.

> [!PIEGE]
> L'absorption agit dès le premier ordre en épaisseur optique, au même titre que l'émission. Pour la variation nette de l'intensité, garder les deux effets dans le développement.

### Q41

> [!INDICATION]
> Identifier dans la solution de Q40 la part produite à l'intérieur du nuage. Lors du rapport de deux lois de Planck à même fréquence, simplifier avant de calculer.

> [!INDICATION]
> Vérifier si les deux lignes de visée relèvent de la limite optiquement mince, puis appliquer les épaisseurs optiques en gardant leur ordre de grandeur.

#### Solution

La contribution émise par les poussières, rapportée au CMB incident, vaut

$$
\frac{I_{\nu,\text{poussières}}}{B_\nu(T_{\mathrm{CMB}})} =\frac{B_\nu(T_d)}{B_\nu(T_{\mathrm{CMB}})}\bigl(1-\mathrm e^{-\tau_\nu(L)}\bigr).
$$

À $143\ \mathrm{GHz}$, le rapport des deux fonctions de Planck est proche de $22{,}9$. Les deux épaisseurs optiques permettent d'employer $1-\mathrm e^{-\tau_\nu(L)}\simeq\tau_\nu(L)$.

| Direction | Émission des poussières rapportée au CMB incident | Modification nette, absorption incluse, rapportée au CMB incident |
| --- | --- | --- |
| Hors du plan galactique | **$4{,}6\times10^{-7}$** | $4{,}4\times10^{-7}$ |
| Vers le centre galactique | **$2{,}3\times10^{-2}$** | $2{,}2\times10^{-2}$ |

La modification nette s'obtient en retranchant la fraction absorbée $1-\mathrm e^{-\tau_\nu(L)}$.

### Q42

> [!INDICATION]
> Comparer les grandeurs dans la même unité en revenant au contraste d'intensité primordiale calculé en Q24. Examiner comment le diagnostic dépend de la ligne de visée.

#### Solution

**Oui, pour exploiter le ciel jusque dans les régions poussiéreuses.** À $143\ \mathrm{GHz}$, la fluctuation primordiale recherchée est de l'ordre de $2{,}7\times10^{-5}$ en intensité. L'émission des grains est beaucoup plus faible hors du plan pour l'épaisseur proposée, mais atteint près de mille fois cette échelle vers le centre galactique. Sa variation avec la direction peut masquer le signal primordial. Les mesures à plusieurs fréquences permettent d'estimer la contribution des poussières et de la soustraire.

> [!METHODE]
> Pour mesurer une anisotropie, la référence pertinente est l'amplitude de la petite variation recherchée. Une émission peut être faible devant le signal moyen tout en dominant les fluctuations.

## III. Détection bolométrique

Un absorbeur de capacité thermique $C$ relié à un thermostat par une conductance $G$ forme un système du **premier ordre**. Pour une excitation en échelon, l'écart au régime final décroît exponentiellement. Sous excitation sinusoïdale, la réponse s'évalue à l'aide du gain complexe.

La **diffraction** fixe une taille angulaire, et la vitesse de balayage convertit cette taille en durée. Deux pas interviennent dans la couverture du ciel. La rotation propre détermine l'échantillonnage le long d'un grand cercle, et le déplacement de l'axe détermine l'espacement entre grands cercles. La fréquence de l'onde $\nu$ règle la diffraction, alors que la pulsation temporelle $\omega$ intervient dans la réponse du bolomètre.

### Q43

> [!INDICATION]
> Écrire ce qu'impose la stationnarité au flux de chaleur de l'absorbeur lorsque celui-ci ne reçoit aucune puissance.

#### Solution

En régime permanent sans puissance incidente, le flux thermique $G(T-T_s)$ vers le thermostat est nul.

$$
\boxed{T=T_s}.
$$

### Q44

> [!INDICATION]
> Choisir l'absorbeur comme système et inventorier les deux puissances qui entrent dans son bilan.

> [!INDICATION]
> Trouver la solution stationnaire, puis résoudre en prenant comme inconnue l'écart à cette solution. Employer la température juste avant le changement comme condition initiale.

#### Solution

Le bilan de l'absorbeur est

$$
C\frac{\mathrm dT}{\mathrm dt}=P_0-G(T-T_s).
$$

La température stationnaire et la constante de temps sont données par

$$
\boxed{T_e=T_s+\frac{P_0}{G}}.
$$

$$
\boxed{\tau=\frac CG}.
$$

La solution avec continuité de $T$ et $T(0)=T_s$ est, pour $t\ge0$,

$$
\boxed{T(t)=T_s+\frac{P_0}{G}\bigl(1-\mathrm e^{-t/\tau}\bigr)}.
$$

> [!METHODE]
> Dans ce modèle thermique, $C$ mesure l'énergie à apporter par kelvin et $G$ la puissance évacuée par kelvin. Leur quotient a la dimension d'un temps, comme le produit d'une résistance et d'une capacité dans un circuit RC.

### Q45

> [!INDICATION]
> Déterminer l'équilibre pour chaque valeur de la puissance. Au moment de la coupure, utiliser la continuité de la température de l'absorbeur.

#### Solution

L'absorbeur est à $T_e$ pour $t<0$. Après la coupure, l'écart à la nouvelle température stationnaire $T_s$ suit l'équation homogène et vaut initialement $P_0/G$. Pour $t\ge0$,

$$
\boxed{T(t)=T_s+\frac{P_0}{G}\,\mathrm e^{-t/\tau}}.
$$

### Q46

> [!INDICATION]
> Repérer dans le formulaire l'argument de la fonction $\mathcal J$ qui donne la mi-hauteur du pic.

> [!INDICATION]
> Traduire cet argument en un angle à l'aide de l'approximation des petits angles. Sur un profil symétrique, compter les deux côtés du centre pour obtenir la largeur.

#### Solution

Le premier point à mi-hauteur est donné par $\mathcal J(u_{1/2})=1/2$, soit $u_{1/2}\simeq1{,}616$ d'après le formulaire. Pour les petits angles, $u_{1/2}\simeq\pi D\nu\theta_{1/2}/c$. La largeur totale est deux fois le rayon angulaire.

$$
\boxed{\psi(\nu)=\frac{bc}{D\nu}}.
$$

$$
\boxed{b=\frac{2u_{1/2}}{\pi}}.
$$

On trouve $b\simeq1{,}03$. Pour $D=1{,}5\ \mathrm m$ et $\nu=143\ \mathrm{GHz}$,

$$
\boxed{\psi\simeq1{,}44\times10^{-3}\ \mathrm{rad}}.
$$

Cela correspond à environ $4{,}95$ minutes d'arc.

> [!PIEGE]
> La largeur à mi-hauteur couvre tout l'intervalle entre les deux points de demi-intensité de part et d'autre du maximum. Le calcul d'un seul point donne un rayon angulaire.

### Q47

> [!INDICATION]
> Écrire les fréquences des deux bords à partir de la largeur totale de bande. Évaluer le diamètre à chacune en utilisant sa dépendance en fréquence.

#### Solution

Le diamètre est maximal à la fréquence basse $0{,}85\nu_0$ et minimal à la fréquence haute $1{,}15\nu_0$. Leur différence vaut

$$
\Delta\psi=\psi(\nu_0)\left(\frac1{0{,}85}-\frac1{1{,}15}\right).
$$

$$
\boxed{\Delta\psi\simeq4{,}4\times10^{-4}\ \mathrm{rad}}.
$$

Cela représente $1{,}5$ minute d'arc, soit environ $31\,\%$ de $\psi(\nu_0)$.

### Q48

> [!INDICATION]
> Intégrer l'élément d'angle solide de Q1 à Q5 sur le cône, en choisissant l'angle polaire maximal à partir du diamètre. Développer ensuite pour petit angle.

#### Solution

Le cône de demi-angle $\psi/2$ couvre l'angle solide

$$
\Omega(\nu)=2\pi\int_0^{\psi/2}\sin\theta\,\mathrm d\theta.
$$

Le terme dominant de $1-\cos(\psi/2)$ vaut $\psi^2/8$. D'où

$$
\boxed{\Omega(\nu)\simeq\frac{\pi\psi(\nu)^2}{4}}.
$$

### Q49

> [!INDICATION]
> Pendant l'établissement du régime permanent, le télescope tourne encore. Exprimer la distance angulaire balayée durant ce temps et lui appliquer le critère de l'énoncé.

#### Solution

Le télescope balaie un angle $\omega_s\delta t$ pendant le temps d'établissement $\delta t=5\tau$. Il faut que cet angle soit au plus $\psi/2$. On en déduit

$$
\boxed{\tau_{\max}=\frac{\psi}{10\omega_s}}.
$$

Le facteur cinq correspond à un écart résiduel de $\mathrm e^{-5}$, soit environ $0{,}7\,\%$ après un échelon. Ce seuil d'établissement explique la différence entre la constante de temps recherchée et la durée minimale allouée à une mesure dans le modèle.

### Q50

> [!INDICATION]
> Convertir le tour par minute en radians par seconde avant d'appliquer le résultat de Q49.

#### Solution

Une rotation par minute donne $\omega_s=2\pi/(60\ \mathrm s)$, soit environ $0{,}105\ \mathrm{rad\,s^{-1}}$. Avec le diamètre de Q46,

$$
\boxed{\tau_{\max}\simeq1{,}37\ \mathrm{ms}}.
$$

Le temps maximal correspondant entre deux mesures est $5\tau_{\max}\simeq6{,}9\ \mathrm{ms}$.

### Q51

> [!INDICATION]
> Que deviennent les directions Soleil–Terre et Soleil–Planck lorsqu'elles restent alignées ? On peut estimer le mouvement terrestre avec une orbite circulaire.

#### Solution

L'alignement permanent impose à Planck la même vitesse angulaire de révolution que la Terre. En assimilant l'orbite terrestre à un cercle de rayon $D_{\mathrm T}$, la gravitation solaire donne

$$
\omega_P=\sqrt{\frac{GM_\odot}{D_{\mathrm T}^3}}.
$$

$$
\boxed{\omega_P\simeq2{,}0\times10^{-7}\ \mathrm{rad\,s^{-1}}}.
$$

C'est un tour par an à la précision des données.

### Q52

> [!INDICATION]
> Dessiner dans le plan orbital l'axe Soleil–Terre aux deux instants encadrant une correction. Chaque orientation définit un plan de balayage sur le ciel.

> [!INDICATION]
> Comparer le plus grand écart entre les deux grands cercles au pas angulaire admissible. Utiliser la vitesse orbitale de Q51 pour traduire cet écart en durée.

#### Solution

Dans le plan orbital, $S$ désigne le Soleil, $T_0$ et $T_1$ deux positions de la Terre, $P_0$ et $P_1$ les positions correspondantes de Planck.

```text
                    P₁
                 ╱
             T₁
          ╱
      ╱    δθP
S ─────────────── T₀ ─────────────── P₀
```

L'axe à suivre tourne de $\omega_P\delta t_P$ entre deux corrections. Chaque orientation fixe de l'axe donne un grand cercle du ciel perpendiculaire à celui-ci. Deux grands cercles successifs sont séparés au maximum de l'angle entre leurs axes, sur l'équateur du plan orbital. Le critère de Shannon limite cet écart à $\psi/2$. On choisit le plus grand pas autorisé pour espacer les corrections.

$$
\boxed{\delta\theta_P=\frac{\psi}{2}}.
$$

$$
\boxed{\delta t_P=\frac{\psi}{2\omega_P}}.
$$

À $143\ \mathrm{GHz}$, cela donne **$7{,}2\times10^{-4}\ \mathrm{rad}$** par correction, soit **environ $1{,}0\ \mathrm h$** entre deux corrections.

> [!METHODE]
> Sur la sphère céleste, deux plans de balayage se coupent le long de la droite des pôles du plan orbital. L'écart transverse entre leurs traces est nul aux pôles et maximal dans le plan orbital. Cette coupe équatoriale suffit pour dimensionner le pas entre les cercles.

### Q53

> [!INDICATION]
> Compter les orientations distinctes du plan de balayage. Vérifier notamment ce qu'il advient d'un grand cercle lorsque l'axe de rotation a changé de sens.

#### Solution

Un tour de rotation propre balaie les deux moitiés d'un même grand cercle. Lorsque l'axe tourne de $\pi$ autour du Soleil, ses directions couvrent tous les plans de balayage, puisqu'un axe et son opposé donnent le même cercle. Le ciel a donc été couvert en

$$
\boxed{\Delta t_{\mathrm{survey}}=\frac{\pi}{\omega_P}}.
$$

Ce temps vaut environ six mois. La durée nominale annoncée est d'environ $30$ mois. Le modèle donne **environ cinq relevés complets**.

### Q54

> [!INDICATION]
> Identifier la puissance électrique dissipée sous courant imposé et l'ajouter au bilan de Q44. À l'équilibre, annuler le terme dérivé en prenant la valeur de $R$ à la température recherchée.

#### Solution

La thermistance dissipe une puissance $i_0^2R(T)$ dans l'ensemble à la température $T$. Le bilan devient

$$
C\frac{\mathrm dT}{\mathrm dt}=P_0+\delta P+i_0^2R(T)-G(T-T_s).
$$

En divisant par $G$, avec les grandeurs de Q44, on obtient

$$
\boxed{\tau\frac{\mathrm dT}{\mathrm dt}+T=T_e+\frac{\delta P+i_0^2R(T)}{G}}.
$$

L'équilibre sans perturbation est la solution de

$$
\boxed{T_0=T_e+\frac{i_0^2R(T_0)}{G}}.
$$

### Q55

> [!INDICATION]
> Développer la résistance au premier ordre, puis retrancher l'équation vérifiée par l'état stationnaire.

> [!INDICATION]
> Regrouper les termes linéaires en $\delta T$ du côté du terme dérivé et reconnaître l'équation d'un système du premier ordre.

#### Solution

On écrit $R(T_0+\delta T)\simeq R(T_0)+R'(T_0)\delta T$. Après soustraction du bilan stationnaire, l'équation linéarisée est

$$
C\frac{\mathrm d\delta T}{\mathrm dt}+\bigl[G-i_0^2R'(T_0)\bigr]\delta T=\delta P.
$$

On note $G_{\mathrm{eff}}=G-i_0^2 R'(T_0)$. Pour un équilibre stable, $G_{\mathrm{eff}}>0$ et

$$
\boxed{\tau_e=\frac{C}{G-i_0^2R'(T_0)}}.
$$

### Q56

> [!INDICATION]
> Dériver la loi de résistance pour connaître le signe de la correction au coefficient d'évacuation thermique. Envisager une petite hausse de température et examiner la réaction de la puissance Joule.

#### Solution

La résistance décroît avec la température, puisque

$$
R'(T)=-\frac{R(T)}{2T}\sqrt{\frac{T_g}{T}}.
$$

Ainsi $G_{\mathrm{eff}}>0$. Lorsque $\delta P$ s'annule, $\delta T$ décroît exponentiellement vers zéro avec la constante de temps $\tau_e$. **L'équilibre est stable.** À $T_0=0{,}1\ \mathrm K$,

$$
\boxed{R(T_0)\simeq7{,}4\ \mathrm{M\Omega}}.
$$

> [!METHODE]
> À courant imposé, une hausse de température diminue ici la résistance et réduit l'échauffement Joule. Cette variation s'ajoute à l'augmentation du flux thermique qui s'échappe vers le thermostat.

### Q57

> [!INDICATION]
> Écrire l'équation linéarisée en amplitudes complexes avec une excitation en $\mathrm e^{\mathrm i\omega t}$.

> [!INDICATION]
> Développer la loi de tension au premier ordre et distinguer le gain complexe du rapport positif des amplitudes.

#### Solution

La fluctuation de tension est $\delta V=i_0R'(T_0)\delta T$ au premier ordre. Pour une excitation harmonique, l'équation de Q55 fournit le rapport des amplitudes complexes

$$
\frac{\widetilde{\delta V}}{\widetilde{\delta P}}= \frac{i_0R'(T_0)}{G_{\mathrm{eff}}}\frac{1}{1+\mathrm i\omega\tau_e}.
$$

En prenant le module, on obtient les amplitudes positives vérifiant

$$
\boxed{\frac{|\delta V|}{|\delta P|}=\frac{S_0}{\sqrt{1+(\omega\tau_e)^2}}}.
$$

$$
\boxed{S_0=\frac{|i_0 R'(T_0)|}{G-i_0^2R'(T_0)}}.
$$

Pour un courant $i_0>0$, le gain statique signé est négatif, car la thermistance est moins résistante quand elle chauffe.

> [!METHODE]
> Le module donne l'atténuation, tandis que le signe du gain statique indique si la tension augmente ou diminue avec la puissance. À la pulsation $1/\tau_e$, le module vaut le gain statique en valeur absolue divisé par $\sqrt 2$.

### Q58

> [!INDICATION]
> Calculer d'abord $R(T_0)$ et sa dérivée à chaque température. Comparer le terme d'origine électrique à $G$ avant d'évaluer les deux grandeurs demandées.

#### Solution

On évalue $R'(T_0)=-R(T_0)\sqrt{T_g/T_0}/(2T_0)$ à chaque température, puis on emploie les expressions de Q55 et Q57.

| $T_0$ | $R'(T_0)$ en $\mathrm{\Omega\,K^{-1}}$ | $G_{\mathrm{eff}}$ en $\mathrm{W\,K^{-1}}$ | $\tau_e$ | $S_0$ |
| --- | --- | --- | --- | --- |
| $0{,}1\ \mathrm K$ | $-4{,}95\times10^8$ | $5{,}69\times10^{-10}$ | **$1{,}76\ \mathrm{ms}$** | **$8{,}7\times10^8\ \mathrm{V\,W^{-1}}$** |
| $4\ \mathrm K$ | $-24{,}3$ | $7{,}40\times10^{-11}$ | **$13{,}5\ \mathrm{ms}$** | **$3{,}3\times10^2\ \mathrm{V\,W^{-1}}$** |

À $0{,}1\ \mathrm K$, le terme $-i_0^2R'(T_0)$ vaut environ $4{,}95\times10^{-10}\ \mathrm{W\,K^{-1}}$, soit plusieurs fois $G$. À $4\ \mathrm K$, il vaut seulement $2{,}43\times10^{-17}\ \mathrm{W\,K^{-1}}$. Le temps de réponse à $4\ \mathrm K$ est donc essentiellement celui de l'absorbeur seul.

> [!PIEGE]
> Le paramètre $R_0$ de la loi de résistance est une constante de matériau. Dans le bilan linéarisé, la résistance et sa pente s'évaluent à la température de fonctionnement.

### Q59

> [!INDICATION]
> À fréquence fixée, partir de la définition photométrique avec la surface du miroir et le petit cône de directions acceptées. Comptabiliser ensuite transmission et absorption.

> [!INDICATION]
> Exprimer le produit de la surface de collecte et de l'angle solide en réutilisant la loi de diffraction.

#### Solution

La surface du miroir vaut $A=\pi D^2/4$. Pour une intensité isotrope, la puissance collectée dans la bande $\mathrm d\nu$ est $I_\nu A\Omega(\nu)\,\mathrm d\nu$ dans le modèle de tache adopté. Dans le cône étroit, la projection de la surface du miroir est assimilée à $A$. On multiplie par la transmission $\mathcal T(\nu)$ du filtre et par la fraction absorbée $\eta$. Avec Q46 et Q48,

$$
A\Omega(\nu)\simeq\left(\frac{\pi bc}{4\nu}\right)^2.
$$

Il vient

$$
\boxed{P_0=\eta\left(\frac{\pi bc}{4}\right)^2 \int_0^\infty\frac{I_\nu\,\mathcal T(\nu)}{\nu^2}\,\mathrm d\nu}.
$$

> [!METHODE]
> Pour un rayonnement uniforme et un faisceau limité par la diffraction, augmenter le diamètre du miroir élargit la surface collectrice tout en réduisant l'angle observé. Les deux effets se compensent dans le produit surface–angle solide du modèle.

### Q60

> [!INDICATION]
> Utiliser la transmission pour fixer les bornes d'intégration. Sortir la partie de l'intégrande que l'énoncé autorise à traiter comme constante.

> [!INDICATION]
> L'intégrale restante est élémentaire. Pour la comparer à une bande étroite, exprimer ensuite la largeur en fraction de la fréquence centrale.

#### Solution

On pose $\eta=1$ et on remplace $I_\nu$ par $I_{\nu_0}$ dans la bande. L'intégrale restante de $\nu^{-2}$ est la différence des inverses des bornes.

$$
\boxed{P_0\simeq\left(\frac{\pi bc}{4}\right)^2 I_{\nu_0}\, \frac{\Delta\nu}{\nu_0^2-(\Delta\nu/2)^2}}.
$$

Au premier ordre en $\Delta\nu/\nu_0$, le facteur spectral se réduit à $\Delta\nu/\nu_0^2$.

Avec une bande de largeur relative $0{,}30$, l'intégration de $\nu^{-2}$ majore de $2{,}3\,\%$ le résultat obtenu en prenant partout $\psi(\nu_0)$. L'écart est d'ordre deux en largeur de bande, car le terme linéaire de la variation de $\nu^{-2}$ s'intègre à zéro entre deux bornes symétriques.

### Q61

> [!INDICATION]
> Évaluer la loi de Planck à la température du CMB et à la fréquence centrale. Exprimer la fréquence et la largeur de bande en hertz dans le calcul de puissance.

#### Solution

À la fréquence centrale, la loi de Planck à $2{,}725\ \mathrm K$ donne

$$
I_{\nu_0}=B_{\nu_0}(T_{\mathrm{CMB}}).
$$

$$
I_{\nu_0}\simeq3{,}77\times10^{-18}\ \mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}}.
$$

Avec $\Delta\nu=43\ \mathrm{GHz}$ dans Q60,

$$
\boxed{P_0\simeq4{,}8\times10^{-13}\ \mathrm W}.
$$

L'approximation au premier ordre en largeur de bande donne $4{,}7\times10^{-13}\ \mathrm W$.

### Q62

> [!INDICATION]
> À fréquence temporelle nulle, relier le seuil de tension à une puissance minimale grâce au gain de Q57. Rapporter ensuite cette puissance au niveau moyen de Q61.

#### Solution

En régime continu, la résolution en tension $\delta V_{\min}\simeq10\ \mathrm{nV}$ correspond à la sensibilité relative

$$
\left(\frac{|\delta P|}{P_0}\right)_{\min}=\frac{\delta V_{\min}}{S_0P_0}.
$$

| $T_0$ | Sensibilité relative calculée |
| --- | --- |
| $0{,}1\ \mathrm K$ | **$2{,}4\times10^{-5}$** |
| $4\ \mathrm K$ | **$6{,}4\times10^1$** |

À $4\ \mathrm K$, la valeur excède largement l'unité. Cette extrapolation de la sensibilité locale indique l'inaccessibilité des petites fluctuations.

À $0{,}1\ \mathrm K$, diviser le seuil relatif de puissance par $g(h\nu/(kT_{\mathrm{CMB}}))$ donne le seuil relatif équivalent en température du ciel, proche de $8{,}8\times10^{-6}$. Il correspond à une fluctuation absolue de température du CMB d'environ $24\ \mathrm{\mu K}$.

### Q63

> [!INDICATION]
> Exprimer le signal recherché et le seuil instrumental en variations relatives de puissance. Pour le signal, utiliser la dérivée spectrale de Q24.

> [!INDICATION]
> Vérifier séparément l'ordre de grandeur du temps de réponse et l'amplitude détectable à basse fréquence.

#### Solution

Dans l'approximation de bande de Q60, la fluctuation de puissance à $143\ \mathrm{GHz}$ suit celle de l'intensité de Q24. Une fluctuation relative de température de $10^{-5}$ donne $|\delta P|/P_0\simeq2{,}7\times10^{-5}$. À $0{,}1\ \mathrm K$, elle produit environ $11\ \mathrm{nV}$ en régime continu et **atteint de peu le seuil de détection**. À $4\ \mathrm K$, elle est très en dessous de ce seuil.

Les valeurs numériques donnent aussi $\tau_e\simeq1{,}76\ \mathrm{ms}$ à $0{,}1\ \mathrm K$, contre $\tau_{\max}\simeq1{,}37\ \mathrm{ms}$ en Q50. La sensibilité statique est donc suffisante de peu, tandis que le critère d'établissement à $5\tau_e$ n'est pas satisfait avec ces paramètres de balayage.

> [!PIEGE]
> Le contraste de température du ciel, le contraste de puissance reçue et le rapport signal sur tension de seuil sont des grandeurs distinctes. La dérivée de la loi de Planck puis le gain du bolomètre relient les trois.

## IV. Architecture cryogénique

Dans un **système ouvert en régime permanent**, l'énergie transportée par le fluide comprend l'énergie interne et le travail de pression associé à son entrée et à sa sortie. On les regroupe dans l'enthalpie. Le signe du coefficient de Joule-Thomson décrit la pente d'une trajectoire à enthalpie fixée.

Pour deux phases en équilibre, l'égalité des **potentiels chimiques** s'applique à chaque constituant. Dans un corps pur, le potentiel chimique est l'enthalpie libre molaire. Dans le mélange, c'est l'enthalpie libre molaire partielle de l'isotope qui entre dans le bilan. Une puissance frigorifique correspond à une énergie prélevée par mole multipliée par un débit molaire.

### Q64

> [!INDICATION]
> Faire le bilan énergétique d'une mole qui entre à la pression amont et sort à la pression aval. Écrire les travaux de pression sur les deux faces et leur signe.

#### Solution

Pour une mole traversant le tampon, les forces de pression fournissent le travail $P_1v_1$ à l'entrée et $-P_2v_2$ à la sortie. Le tube est calorifugé. En négligeant les variations d'énergie cinétique et de pesanteur dans le montage, le premier principe donne

$$
u_2-u_1=P_1v_1-P_2v_2.
$$

On a ici noté $u_j$ les énergies internes molaires. Par définition de l'enthalpie molaire,

$$
\boxed{h_2=h_1}.
$$

> [!METHODE]
> En régime permanent, la pression pousse le fluide à l'entrée et s'oppose à sa sortie en aval. Regrouper ces travaux avec l'énergie interne fait apparaître l'enthalpie transportée par le fluide.

### Q65

> [!INDICATION]
> Partir de la différentielle de l'enthalpie d'un fluide simple. Introduire l'expression calorimétrique pour le terme entropique entre états d'équilibre voisins.

> [!INDICATION]
> Imposer ensuite que l'enthalpie reste constante pour obtenir la dérivée cherchée.

#### Solution

L'identité thermodynamique molaire est $\mathrm dh=T\,\mathrm ds+v\,\mathrm dP$. L'expression calorimétrique donnée fournit $T\,\mathrm ds$ pour une évolution réversible entre états d'équilibre voisins. Elle permet donc d'écrire

$$
\mathrm dh=c_p\,\mathrm dT+ \left[v-T\left(\frac{\partial v}{\partial T}\right)_P\right]\,\mathrm dP.
$$

En posant $\mathrm dh=0$,

$$
\boxed{\mu_{\mathrm{JT}}=\frac{Tv}{c_p}\left[ \frac1v\left(\frac{\partial v}{\partial T}\right)_P-\frac1T \right]}.
$$

> [!PIEGE]
> Le tampon produit une transformation irréversible. La chaleur calorimétrique de l'énoncé s'interprète comme $T\,\mathrm ds$ sur un chemin réversible auxiliaire entre états voisins. L'adiabaticité du dispositif donne le bilan énergétique de Q64.

### Q66

> [!INDICATION]
> Pour un gaz parfait, écrire le volume molaire en fonction de $T$ à pression fixée et introduire la dérivée obtenue dans Q65.

#### Solution

Pour un gaz parfait, $v=RT/P$. À pression fixée, la dérivée par rapport à $T$ vaut $v/T$, d'où

$$
\boxed{\mu_{\mathrm{JT}}=0}.
$$

La température d'un gaz parfait est conservée au cours de la détente isenthalpique.

### Q67

> [!INDICATION]
> Traduire « point d'inflexion à tangente horizontale » par deux conditions de dérivation le long d'une même isotherme.

> [!INDICATION]
> Éliminer la température entre les deux équations, puis retrouver pression et température par substitution.

#### Solution

Sur l'isotherme $P=RT/(v-b)-a/v^2$, la pente et la dérivée seconde s'annulent simultanément au point critique.

$$
0=-\frac{RT_c}{(v_c-b)^2}+\frac{2a}{v_c^3}.
$$

$$
0=\frac{2RT_c}{(v_c-b)^3}-\frac{6a}{v_c^4}.
$$

En éliminant $RT_c$, on obtient $2v_c=3(v_c-b)$. On reporte dans la première dérivée puis dans l'équation d'état.

$$
\boxed{v_c=3b}.
$$

$$
\boxed{T_c=\frac{8a}{27Rb}}.
$$

$$
\boxed{P_c=\frac{a}{27b^2}}.
$$

### Q68

> [!INDICATION]
> Exprimer les variables dimensionnées comme le produit d'une variable réduite et de sa valeur critique. Examiner les paramètres qui subsistent après simplification.

#### Solution

On remplace $P$, $v$ et $T$ par leurs expressions en variables réduites, puis on élimine les constantes critiques à l'aide de Q67.

$$
\boxed{\left(P_r+\frac{3}{v_r^2}\right)(3v_r-1)=8T_r}.
$$

Cette relation est la même pour tous les fluides décrits par cette équation d'état. Les paramètres propres à chaque fluide fixent les échelles $P_c$, $v_c$ et $T_c$. C'est la **loi des états correspondants** dans ce modèle.

### Q69

> [!INDICATION]
> Différentier l'équation d'état à pression constante et isoler la dérivée du volume molaire par rapport à $T$.

> [!INDICATION]
> Insérer cette dérivée dans Q65 avant de passer aux variables réduites. Repérer le facteur qui doit s'annuler à l'inversion.

#### Solution

On dérive $P=RT/(v-b)-a/v^2$ à pression fixée.

$$
\left(\frac{\partial v}{\partial T}\right)_P =\frac{R/(v-b)}{RT/(v-b)^2-2a/v^3}.
$$

On insère cette expression dans Q65, puis on utilise $v=3bv_r$ et $T=T_cT_r$. On trouve

$$
\boxed{\mu_{\mathrm{JT}}=\frac{b}{c_p}\, \frac{3v_r(3v_r-1)^2-4T_rv_r^3}{4T_rv_r^3-(3v_r-1)^2}}.
$$

Sur la branche mécaniquement stable, le dénominateur est positif puisque $(\partial P/\partial v)_T<0$. Le numérateur s'annule à

$$
\boxed{T_{r,i}=\frac{27}{4}\left(1-\frac{1}{3v_r}\right)^2}.
$$

### Q70

> [!INDICATION]
> Sur la courbe d'inversion, la température est déjà une fonction de $v_r$. Insérer cette fonction dans l'équation d'état réduite.

> [!INDICATION]
> Pour interpréter les deux branches, chercher les limites à pression nulle et l'extremum de pression du paramétrage.

#### Solution

On substitue $T_{r,i}$ à $T_r$ dans l'équation réduite de Q68.

$$
\boxed{P_{r,i}(v_r)=\frac{9(2v_r-1)}{v_r^2}}.
$$

$$
\boxed{T_{r,i}(v_r)=\frac{27}{4}\left(1-\frac1{3v_r}\right)^2}.
$$

Le graphe à pression positive correspond à $v_r\ge1/2$. La pression d'inversion maximale vaut $9$ pour $v_r=1$, où $T_{r,i}=3$. À pression nulle, la branche basse atteint $T_{r,i}=3/4$ pour $v_r=1/2$ et la branche haute tend vers $T_{r,i}=27/4$ lorsque $v_r\to\infty$.

On peut retrouver les deux températures d'inversion à pression réduite fixée en résolvant l'équation quadratique pour $1/v_r$. Entre $P_r=0$ et $P_r=9$, les branches sont

$$
T_{r,i,\pm}(P_r)=\frac34\left(2\pm\sqrt{1-\frac{P_r}{9}}\right)^2.
$$

Le signe plus repère la branche supérieure. À $P_r=9$, les deux expressions donnent la même température, ce qui vérifie l'extrémité droite du diagramme.

### Q71

> [!INDICATION]
> Dans la relation différentielle le long d'une isenthalpe, quel est le signe de $\mathrm dP$ pendant la traversée du tampon ? Déduire de la courbe où une baisse de température est possible.

#### Solution

Sur une isenthalpe, $\mathrm dT=\mu_{\mathrm{JT}}\,\mathrm dP$. Une diminution de pression fait donc baisser la température **si $\mu_{\mathrm{JT}}>0$**. Dans le diagramme fourni, la zone de refroidissement se trouve entre les deux branches de la courbe d'inversion. Pour que la température baisse tout au long d'une détente finie, le trajet doit rester dans cette zone.

### Q72

> [!INDICATION]
> Repérer les températures extrêmes de la région de refroidissement dans le diagramme réduit. Utiliser Q70 pour retrouver les valeurs précises en approchant l'axe des températures.

> [!INDICATION]
> Revenir aux kelvins pour chaque fluide à l'aide de sa propre température critique.

#### Solution

La température supérieure d'inversion est la plus élevée dans la limite $P_r\to0$. De même, l'extrémité de la branche inférieure fixe la température la plus basse de la zone de refroidissement dessinée. Les bornes idéales déduites du diagramme sont

$$
T_{\max,\text{entrée}}=\frac{27}{4}\,T_c.
$$

$$
T_{\min,\mathrm{sortie}}=\frac{3}{4}\,T_c.
$$

| Fluide | Borne supérieure en entrée | Borne inférieure en sortie dans le diagramme |
| --- | --- | --- |
| Hydrogène | **$224\ \mathrm K$** | **$24{,}9\ \mathrm K$** |
| Hélium 4 | **$35{,}0\ \mathrm K$** | **$3{,}89\ \mathrm K$** |

Ces extrema sont les limites à pression réduite nulle. À pression donnée, les bornes se lisent aux intersections avec les branches de Q70. La température effectivement atteinte dépend de l'isenthalpe suivie et des pressions de fonctionnement.

> [!PIEGE]
> La courbe d'inversion renseigne sur le signe de la pente à enthalpie fixée. Les conditions d'entrée et de sortie d'une détente réelle se relient en suivant une isenthalpe.

### Q73

> [!INDICATION]
> À saturation, comparer d'abord les enthalpies molaires. Faire apparaître ensuite l'enthalpie libre molaire pour obtenir l'expression en fonction des entropies.

#### Solution

La chaleur latente molaire de vaporisation est l'enthalpie nécessaire pour convertir une mole de liquide saturé en une mole de vapeur saturée à la même température. Pour les deux phases coexistantes,

$$
\boxed{L_v(T)=h_g(T)-h_l(T)}.
$$

Comme $g=h-Ts$ et que les enthalpies libres molaires coïncident à l'équilibre,

$$
\boxed{L_v(T)=T\bigl[s_g(T)-s_l(T)\bigr]}.
$$

### Q74

> [!INDICATION]
> Identifier le potentiel qui contrôle le transfert d'une mole d'un corps pur d'une phase vers l'autre à température et pression fixées.

#### Solution

À température et pression communes, l'équilibre impose l'égalité des potentiels chimiques du corps pur, égaux ici à ses enthalpies libres molaires.

$$
\boxed{g_l(T,P_s(T))=g_g(T,P_s(T))}.
$$

### Q75

> [!INDICATION]
> Différentier la condition de coexistence en suivant la pression saturante lorsque la température change.

> [!INDICATION]
> Utiliser la différentielle molaire de l'enthalpie libre, puis faire intervenir la chaleur latente pour écrire le saut d'entropie.

#### Solution

On différentie Q74 le long de la courbe de coexistence et l'on utilise $\mathrm dg=-s\,\mathrm dT+v\,\mathrm dP$. Il vient

$$
(v_g-v_l)\,\mathrm dP_s=(s_g-s_l)\,\mathrm dT.
$$

En utilisant Q73, on obtient la formule de Clapeyron.

$$
\boxed{\frac{\mathrm dP_s}{\mathrm dT}=\frac{L_v}{T(v_g-v_l)}}.
$$

### Q76

> [!INDICATION]
> Comparer les volumes molaires du liquide et de la vapeur. Adopter le modèle de gaz pertinent pour une vapeur suffisamment diluée.

> [!INDICATION]
> Séparer les variables et intégrer de l'état de référence à l'état courant. Examiner le signe de la dérivée et la limite à basse température pour le tracé.

#### Solution

On traite la vapeur comme un gaz parfait, de volume molaire $RT/P_s$, et on néglige le volume molaire du liquide devant ce volume. Avec $L_v$ constante dans le domaine étudié, Q75 donne

$$
\frac{\mathrm d\ln P_s}{\mathrm dT}=\frac{L_v}{RT^2}.
$$

L'intégration à partir de $P_s(T_a)=P_a$ fournit

$$
\boxed{P_s(T)=P_a\,\exp\!\left[-\frac{L_v}{R}\left(\frac1T-\frac1{T_a}\right)\right]}.
$$

La courbe est croissante, passe par $(T_a,P_a)$ et tend exponentiellement vers zéro à basse température dans ce modèle.

```text
Pₛ ↑
   │                        ╱
   │                      ╱
Pₐ ├┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄┄●
   │               ╭───╯┆
   │  ╭─────────────╯    ┆
   └────────────────────┴────────→ T
                       Tₐ
```

> [!METHODE]
> L'allure physique se lit aussi sur un graphe de $\ln P_s$ en fonction de $1/T$. Les hypothèses de cette question conduisent alors à une droite, dont la pente permettrait d'estimer $L_v$.

### Q77

> [!INDICATION]
> Considérer le petit déséquilibre créé par le retrait de vapeur. Identifier le changement de phase qui rapproche le système de la saturation et la provenance de l'énergie correspondante.

#### Solution

Le pompage retire progressivement la vapeur. Une partie du liquide s'évapore pour rétablir l'équilibre à une pression plus basse. L'évaporation consomme de la chaleur latente, prélevée sur le bain et sur le composant en contact. **Le bain et le composant refroidissent, et la quantité de liquide diminue.** Le pompage lent permet de les traiter comme proches de la courbe de saturation pendant cette évolution.

### Q78

> [!INDICATION]
> Convertir le transfert d'une mole de liquide en chaleur prélevée. Passer ensuite à une puissance avec le débit donné et reprendre la loi de pression saturante.

#### Solution

Chaque mole vaporisée prélève une énergie $L_v$. Si le débit molaire vaut $\alpha P_s(T)$ avec $\alpha>0$ constant, la puissance de refroidissement est

$$
\boxed{\dot q_E(T)=\alpha L_v P_a\,\exp\!\left[-\frac{L_v}{R}\left(\frac1T-\frac1{T_a}\right)\right]}.
$$

Avec les hypothèses de Q76, cette puissance chute exponentiellement en $1/T$ lors du refroidissement.

### Q79

> [!INDICATION]
> Utiliser le caractère monotone de la courbe de saturation pour identifier la condition à la température minimale.

> [!INDICATION]
> Prendre le logarithme du rapport des deux pressions dans la même unité et isoler l'inverse de la température.

#### Solution

La pression de saturation étant croissante en $T$, la pression minimale correspond à la température minimale. En posant $P_s(T_{\min})=P_{\min}$ dans Q76,

$$
\boxed{T_{\min}=\left[\frac1{T_a}+\frac{R}{L_v}\ln\!\left(\frac{P_a}{P_{\min}}\right)\right]^{-1}}.
$$

### Q80

> [!INDICATION]
> Convertir les deux pressions dans une unité commune avant de calculer leur rapport. Utiliser les données de température et de chaleur latente propres à chaque isotope.

#### Solution

On utilise la formule de Q79 avec $P_a/P_{\min}=1013$.

| Fluide | Température minimale |
| --- | --- |
| Hélium 4 | **$1{,}08\ \mathrm K$** |
| Hélium 3 | **$0{,}396\ \mathrm K$** |

L'évaporation d'hélium 3 permet de descendre plus bas dans ces conditions.

### Q81

> [!INDICATION]
> Étudier le sens de variation du terme exponentiel multiplié par $T^{2/3}$ et celui du polynôme en $T$. Marquer le domaine de coexistence sur l'axe horizontal.

> [!INDICATION]
> Évaluer à la fois les expressions à la température de fonctionnement et leurs limites vers zéro. Ces deux étapes permettent de quantifier l'approximation demandée.

#### Solution

Le produit $T^{2/3}\exp(-a_1/T)$ est croissant pour $T>0$. La fraction $x_{3,c}$ décroît à partir de $1$, tandis que $x_{3,d}$ croît à partir de $a_2$. Les deux branches se rapprochent vers $T_\lambda\simeq0{,}9\ \mathrm K$, limite de la description à deux phases.

```text
x₃ ↑
1  ●─────╮
   │     ╰─────╮   concentrée
   │           ╰─────╮
   │                 ╰───────●
   │                ╭────────●
   │          ╭─────╯   diluée
a₂ ●──────────╯
   └─────────────────────────┴──→ T
   0                        Tλ
```

À $T_0=0{,}1\ \mathrm K$, les expressions de l'énoncé donnent

$$
\boxed{x_{3,c}(T_0)\simeq0{,}9993}.
$$

$$
\boxed{x_{3,d}(T_0)=0{,}0715}.
$$

À température nulle, les valeurs limites sont

$$
\boxed{\lim_{T\to0^+}x_{3,c}(T)=1}.
$$

$$
\boxed{\lim_{T\to0^+}x_{3,d}(T)=0{,}066}.
$$

Dans l'approximation demandée pour la suite, on assimile les fractions à ces limites.

Les coefficients donnés illustrent le rapprochement des branches. À $0{,}90\ \mathrm K$, ils donnent environ $0{,}57$ dans la phase concentrée et $0{,}51$ dans la phase diluée. L'intersection formelle des expressions se situe vers $0{,}94\ \mathrm K$, en accord avec une valeur de $T_\lambda$ donnée au dixième de kelvin. À $0{,}1\ \mathrm K$, remplacer la fraction diluée calculée par sa limite revient à accepter un écart absolu de $0{,}0055$.

### Q82

> [!INDICATION]
> À pression pratiquement fixe, relier l'incrément d'enthalpie à la capacité thermique molaire et choisir $T=0$ comme référence d'intégration.

#### Solution

En négligeant les variations de pression, on intègre $\mathrm dh_{3,c}=b_c T\,\mathrm dT$ à partir de $T=0$.

$$
\boxed{h_{3,c}(T)=h_{3,c}(0)+\frac{b_c}{2}\,T^2}.
$$

### Q83

> [!INDICATION]
> La différentielle de l'entropie fait intervenir la chaleur réversible divisée par la température. Simplifier ce quotient avant d'intégrer dans chacune des phases.

#### Solution

Dans le modèle calorimétrique donné, l'incrément d'entropie molaire est $c_{3,j}(T)\,\mathrm dT/T$ pour chacune des phases $j$. En intégrant avec les entropies nulles à l'origine,

$$
\boxed{s_{3,c}(T)=b_cT}.
$$

$$
\boxed{s_{3,d}(T)=b_dT}.
$$

### Q84

> [!INDICATION]
> À l'équilibre, appliquer la condition de Q74 au constituant échangé en utilisant son potentiel chimique dans le mélange.

> [!INDICATION]
> Développer chacun de ces potentiels avec l'enthalpie et l'entropie molaires partielles et isoler l'enthalpie de la phase diluée.

#### Solution

À température et pression communes, le potentiel chimique de chaque isotope doit être le même dans les deux phases. Pour l'hélium 3, le potentiel chimique est son enthalpie libre molaire partielle, ce qui donne

$$
h_{3,c}-Ts_{3,c}=h_{3,d}-Ts_{3,d}.
$$

En remplaçant les entropies à l'aide de Q83 et l'enthalpie concentrée à l'aide de Q82, on obtient

$$
\boxed{h_{3,d}(T)=h_{3,c}(0)+\left(b_d-\frac{b_c}{2}\right)T^2}.
$$

### Q85

> [!INDICATION]
> Calculer la chaleur absorbée par mole d'hélium 3 transférée et utiliser le débit molaire effectif de cet isotope pour en faire une puissance.

#### Solution

Le passage d'une mole d'hélium 3 de la phase concentrée vers la phase diluée absorbe l'enthalpie $h_{3,d}-h_{3,c}$. Avec le débit $\dot n_3$ imposé et le résultat de Q84,

$$
\boxed{\dot q_D(T)=\dot n_3(b_d-b_c)T^2}.
$$

La puissance est positive puisque $b_d>b_c$.

### Q86

> [!INDICATION]
> Passer des micromoles aux moles et utiliser l'écart de coefficients calorimétriques. Comparer la puissance obtenue à celle de l'évaporation à la même température et au même débit.

#### Solution

Dans la formule de Q85, on remplace $\dot n_3$ par $7\times10^{-6}\ \mathrm{mol\,s^{-1}}$, $b_d-b_c$ par $84\ \mathrm{J\,mol^{-1}\,K^{-2}}$ et $T$ par $0{,}1\ \mathrm K$.

$$
\boxed{\dot q_D(T_0)\simeq5{,}9\ \mathrm{\mu W}}.
$$

**La dilution fournit plusieurs microwatts à $0{,}1\ \mathrm K$.** À cette température, la puissance de refroidissement par évaporation est très inférieure au microwatt selon l'énoncé.

> [!METHODE]
> À débit de dilution fixé, la puissance décroît comme $T^2$. Dans la comparaison avec l'évaporation, c'est la chute du débit avec la pression de vapeur saturante qui pénalise le refroidissement à basse température.

## Bilan

- **Q4–Q12.** Avant d'intégrer un rayonnement, identifier si l'on cherche une densité, un flux orienté ou une puissance sortante. Faire apparaître $h\nu/(kT)$ rend directement comparables des spectres à des températures différentes.
- **Q16–Q24.** Une relation thermodynamique donne l'échelle d'évolution de la température. La dérivée logarithmique à fréquence fixée donne ensuite le contraste observable et sert de référence en Q42 et Q63.
- **Q29–Q42.** Pour un bilan d'irradiation, distinguer la surface rayonnante de la section interceptée. Pour un transfert à travers un nuage, conserver les deux contributions au premier ordre en épaisseur optique.
- **Q46–Q63.** Passer du rayon au diamètre de diffraction puis du diamètre au pas d'échantillonnage. Appliquer le bilan d'un premier ordre à la température et convertir son gain en seuil de puissance. Vérifier le gain et la rapidité avec leurs critères respectifs.
- **Q64–Q86.** Identifier le bilan énergétique adapté à une détente, écrire l'équilibre entre phases, puis calculer ce qu'emporte chaque mole transférée. Les lois de pression saturante et l'enthalpie de dilution expliquent leurs domaines de température respectifs.

Les notions de cours les plus transposables sont les intégrales en coordonnées sphériques, les développements limités, le premier principe en écoulement, la réponse d'un filtre du premier ordre et la différentielle de l'enthalpie libre. Les applications numériques de Q17, Q34 et Q63 donnent aussi trois occasions de confronter le résultat d'un modèle à son domaine d'emploi.
