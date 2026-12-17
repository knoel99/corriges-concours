# Centrale-Supélec TSI — Physique-chimie 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eff70b4a1520e4b1f37c874ca48a2f20c443387c#diff-2e6ad73335a9eae59ed5a004fb107b9fca2ca887a66b86de81c5298f603bfd8f) |

## Présentation du sujet

En 4 heures, calculatrice autorisée, le sujet propose 56 questions sur deux applications de la physique-chimie à la santé.

- **Cabinet dentaire, Q1 à Q31.** L’eau oxygénée fait intervenir deux types d’équilibres qu’il faut distinguer : échange d’électrons et échange de proton. L’autoclave conduit à une étude de pression de vapeur, puis sa liaison wifi à un calcul de flux électromagnétique. La fraise fournit un exemple de système mécanique du premier ordre.
- **Fonctionnement du cœur, Q32 à Q56.** La loi de Coulomb puis le potentiel d’un dipôle expliquent ce que mesurent les électrodes périphériques. Le débit et le travail des forces de pression permettent ensuite un bilan énergétique. Enfin, le viscosimètre de Couette relie une grandeur accessible, le couple, à celle que l’on cherche, la viscosité.

**Gestion du temps.** Une répartition possible est de consacrer 2 h 10 à la première partie, 1 h 35 à la seconde et 15 min aux vérifications. Q8, Q15, Q23, Q32, Q38 et Q43 sont des points d’entrée rapides. Les séquences Q16–Q21 et Q48–Q56 demandent surtout de conserver les mêmes conventions d’une question à la suivante. En cas de blocage, un résultat fourni par l’énoncé permet souvent de reprendre plus loin.

## Partie I — Cabinet dentaire

La première partie change plusieurs fois de système physique. Avant un calcul, préciser ce qui est étudié : un couple chimique, l’air enfermé, la vapeur, l’onde ou le rotor. Ce choix détermine la loi utilisable.

### I.A — Produit de blanchiment pour les dents

### Q1
> [!INDICATION]
> Repérer le côté oxydant de chaque couple. Équilibrer d’abord les atomes, puis la charge en milieu acide.

#### Solution

Dans l’écriture conventionnelle $\mathrm{Ox}/\mathrm{Red}$, on écrit une réduction en plaçant l’oxydant et les électrons à gauche. Pour le couple peroxyde/eau, les deux atomes d’oxygène du peroxyde se retrouvent dans deux molécules d’eau :

$$\mathrm{H_2O_2(aq)}+2\,\mathrm{H^+(aq)}+2\,e^-\rightleftharpoons2\,\mathrm{H_2O(l)}.$$

Pour le couple dioxygène/peroxyde, les deux atomes d’oxygène sont déjà équilibrés :

$$\mathrm{O_2(g)}+2\,\mathrm{H^+(aq)}+2\,e^-\rightleftharpoons\mathrm{H_2O_2(aq)}.$$

Dans les deux lignes, la charge totale à gauche comme à droite est nulle. Le peroxyde apparaît une fois de chaque côté : il peut être réduit **ou** oxydé.

### Q2
> [!INDICATION]
> Comparer les deux potentiels standards pour décider quelle demi-équation conserver dans le sens de la réduction.

> [!INDICATION]
> Dans le bilan, ni les électrons ni les protons échangés entre les deux demi-réactions ne doivent subsister.

#### Solution

Le couple à $1{,}77\,\mathrm V$ fournit l’oxydant le plus fort des deux : le peroxyde s’y réduit en eau. Le réducteur du couple à $0{,}68\,\mathrm V$, également le peroxyde, s’oxyde en dioxygène. La différence de potentiel standard dans ce sens est positive, $1{,}09\,\mathrm V$, donc la variation d’enthalpie libre standard de la réaction est négative. Les deux demi-équations échangent déjà le même nombre d’électrons. Leur combinaison donne

$$\boxed{2\,\mathrm{H_2O_2(aq)}\longrightarrow2\,\mathrm{H_2O(l)}+\mathrm{O_2(g)}}.$$

Une même espèce est à la fois oxydée et réduite : c’est une **dismutation**.

> [!PIEGE]
> La comparaison des potentiels renseigne sur le sens thermodynamiquement favorisé, pas sur la rapidité de décomposition du produit.

### Q3
> [!INDICATION]
> Distinguer le composé introduit sur la dent et l’espèce qui se dégage dans le bilan précédent. Le bilan contient-il un pigment ?

#### Solution

L’agent blanchissant est **le peroxyde d’hydrogène $\mathrm{H_2O_2}$**. Les espèces oxygénées réactives qu’il peut former oxydent les groupes responsables de la couleur des pigments.

Le **dioxygène $\mathrm{O_2}$** est le gaz libéré par la dismutation de Q2. Le bilan de cette réaction décrit la décomposition du peroxyde. L’oxydation des pigments est une réaction distincte.

### Q4
> [!INDICATION]
> Cette fois, suivre un proton et non des électrons. Identifier l’acide, sa base conjuguée et l’espèce qui reçoit le proton.

#### Solution

L’acide $\mathrm{H_2O_2}$ perd un proton, donnant $\mathrm{HO_2^-}$ ; l’eau qui le reçoit devient $\mathrm{H_3O^+}$. Ainsi,

$$\mathrm{H_2O_2(aq)}+\mathrm{H_2O(l)}\rightleftharpoons\mathrm{HO_2^-(aq)}+\mathrm{H_3O^+(aq)}.$$

La réaction étant précisément celle de dissociation de l’acide dans l’eau, sa constante est $K_a$, et non son inverse. Avec $pK_a=11{,}6$ :

$$\boxed{K_a=10^{-11{,}6}\simeq2{,}5\times10^{-12}}.$$

### Q5
> [!INDICATION]
> Faire un bilan de matière en ne comptant, comme demandé, que les ions issus de la réaction de Q4.

> [!INDICATION]
> Après le calcul, vérifier deux hypothèses distinctes : la faible consommation de l’acide et la possibilité de négliger l’eau comme source d’ions.

#### Solution

Notons $x$ l’avancement volumique. Le modèle imposé donne $[\mathrm{HO_2^-}]=[\mathrm{H_3O^+}]=x$ et il reste $C-x$ de peroxyde, en concentration. Pour des solutés dilués, l’activité d’une espèce est assimilée à sa concentration divisée par $c^\circ=1\,\mathrm{mol\,L^{-1}}$. D’où

$$K_a=\frac{x^2}{c^\circ(C-x)}.$$

En première approximation, remplaçons $C-x$ par $C$. On trouve $x\simeq\sqrt{K_a c^\circ C}$, soit $5{,}0\times10^{-8}\,\mathrm{mol\,L^{-1}}$. C’est très peu devant $10^{-3}\,\mathrm{mol\,L^{-1}}$ : **l’acide est bien peu dissocié**. Mais le pH calculé à partir de ce $x$ vaut

$$\boxed{\mathrm{pH}_{\text{calculé}}\simeq7{,}30}.$$

L’ajout d’un acide seul à l’eau pure ne peut pas rendre la solution basique. La concentration obtenue est même inférieure à la concentration en ions oxonium de l’eau pure à $298\,\mathrm K$. **C’est la négligence de l’autoprotolyse qui échoue**, et non l’approximation $C-x\simeq C$.

### Q6
> [!INDICATION]
> Recenser les deux anions présents quand les deux équilibres fonctionnent simultanément.

> [!INDICATION]
> Écrire l’électroneutralité, puis exprimer chacune des concentrations anioniques à l’aide de la même concentration en ions oxonium.

#### Solution

Il faut tenir compte à la fois de l’action acide du peroxyde sur l’eau et de

$$2\,\mathrm{H_2O(l)}\rightleftharpoons\mathrm{H_3O^+(aq)}+\mathrm{OH^-(aq)}.$$

Notons $h=[\mathrm{H_3O^+}]$. En conservant l’approximation justifiée $[\mathrm{H_2O_2}]\simeq C$, les équilibres donnent

$$\begin{aligned}
\bigl[\mathrm{OH^-}\bigr]&=\frac{K_e(c^\circ)^2}{h},\\
\bigl[\mathrm{HO_2^-}\bigr]&\simeq\frac{K_a c^\circ C}{h}.
\end{aligned}$$

La neutralité impose $h=[\mathrm{OH^-}]+[\mathrm{HO_2^-}]$. Après multiplication par $h$, on obtient

$$h\simeq\sqrt{K_e(c^\circ)^2+K_a c^\circ C}.$$

Le résultat, $1{,}12\times10^{-7}\,\mathrm{mol\,L^{-1}}$, correspond à **$\mathrm{pH}\simeq6{,}95$**. La solution est très légèrement acide.

> [!METHODE]
> Des équilibres couplés ne donnent pas des concentrations finales que l’on pourrait additionner comme si chaque équilibre agissait seul. Ils partagent ici la même inconnue $h$.

### I.B — Utilisation d’un autoclave

### Q7
> [!INDICATION]
> Partir du point où coexistent les trois phases. Pour placer les régions, imaginer ensuite un chauffage à pression constante.

#### Solution

On place $T$ en abscisse et $P$ en ordonnée. Le point triple Tr sépare trois branches d’équilibre. À basse pression, le solide peut passer directement à la vapeur en franchissant la branche de sublimation. À une pression intermédiaire, une horizontale parcourue de gauche à droite traverse successivement les domaines solide, liquide et vapeur.

```text
P
↑      ╲        liquide             ● C
│       ╲                       _.-´
│ solide ╲                 _.-´
│         ╲           _.-´
│          ●_____..-´
│       .-´ Tr             vapeur
│    .-´
└────────────────────────────────────→ T
```

La branche de **fusion de la glace ordinaire remonte vers la gauche** : une augmentation de pression favorise l’eau liquide, plus dense que la glace. La branche de vaporisation remonte vers la droite jusqu’au **point critique** C. Au-delà de ce point, il n’y a plus de frontière de coexistence liquide-vapeur.

### Q8
> [!INDICATION]
> Se demander avec quelle autre phase la vapeur doit être en équilibre et quelle pression caractérise cet équilibre.

#### Solution

La vapeur d’eau est **saturante** lorsqu’elle est en équilibre avec l’eau liquide. Pour un corps pur donné, sa pression est alors fixée par la température : c’est $P_{\mathrm{sat}}(T)$.

S’il y a aussi de l’air, c’est la **pression partielle de l’eau** qui est égale à $P_{\mathrm{sat}}(T)$ à l’équilibre, pas la somme des pressions de l’air et de l’eau. Cette distinction commande les questions suivantes.

### Q9
> [!INDICATION]
> Avant l’ouverture de la soupape, quel constituant gazeux conserve sa quantité de matière ?

> [!INDICATION]
> La condition de soulèvement concerne la pression totale. L’appliquer seulement après le calcul sur ce constituant.

#### Solution

L’air enfermé ne peut pas encore s’échapper. On l’assimile à un gaz parfait dont le volume disponible ne varie pratiquement pas ; son rapport pression partielle/température absolue reste constant. Initialement, toute la pression gazeuse est celle de l’air d’après l’hypothèse du sujet. Par conséquent,

$$P_{\mathrm{air},1}=P_0\frac{T_1}{T_0}.$$

On utilise $T_1=85+273$ en kelvins. Avec $T_0=293\,\mathrm K$, il vient **$P_{\mathrm{air},1}\simeq1{,}22\,\mathrm{bar}$**. Au début du soulèvement, la pression intérieure excède la pression extérieure de $0{,}69\,\mathrm{bar}$ : elle vaut donc $1{,}69\,\mathrm{bar}$. D’après la loi de Dalton,

$$P_{\mathrm{vapeur},1}=P_0+\Delta P-P_{\mathrm{air},1}.$$

On trouve **$0{,}47\,\mathrm{bar}$** de vapeur d’eau.

> [!PIEGE]
> Ne pas appliquer la loi des gaz parfaits à quantité de matière constante au mélange entier : de l’eau s’évapore. Ne pas non plus extrapoler à $85\,^\circ\mathrm C$ la loi de Duperray fournie.

### Q10
> [!INDICATION]
> Reprendre la condition sur la pression totale lorsque l’air a disparu, puis inverser la relation de saturation.

#### Solution

La soupape maintient la pression intérieure au voisinage de $P_0+\Delta P$. À la différence de Q9, il ne reste que de la vapeur au-dessus du liquide. On peut donc identifier directement cette pression à $P_{\mathrm{sat}}$.

La loi de Duperray s’inverse par une racine quatrième. La **valeur numérique en degrés Celsius** est

$$t=100\left(1+\frac{\Delta P}{P_0}\right)^{1/4}.$$

Pour un rapport de pressions absolues de $1{,}69$, on trouve **$114\,^\circ\mathrm C$** environ. Cette température, supérieure à la température d’ébullition sous un bar, explique l’intérêt de l’auto-cuiseur.

### Q11
> [!INDICATION]
> Relier la différence de pression à l’effort que doit soutenir la fermeture.

#### Solution

Une pression de réglage plus élevée permettrait de chauffer l’eau liquide à plus haute température. En contrepartie, sur une surface $S$ du couvercle, la force due à la différence de pression est $\Delta P\,S$. Augmenter le réglage accroît donc directement l’effort sur la fixation et les contraintes dans la cuve.

Le réglage est un **compromis entre température utile et sécurité mécanique**. Une enveloppe prévue pour une certaine surpression ne peut pas être utilisée indifféremment à une surpression supérieure.

### Q12
> [!INDICATION]
> Une mesure correcte de pression totale suffit-elle si un autre gaz peut rester emprisonné dans un paquet d’instruments ?

#### Solution

L’objectif est que **la vapeur d’eau saturée atteigne partout les surfaces à stériliser**, à la température voulue et pendant la durée requise. Il faut donc chasser l’air de l’enceinte et de la charge, et disposer celle-ci de façon à permettre la pénétration de la vapeur.

Deux effets expliquent cette précaution. Une poche d’air peut empêcher le contact de la vapeur avec une surface ; de plus, si l’air contribue à la pression mesurée, la pression partielle de vapeur est inférieure à la pression totale. Lorsque la vapeur saturée rencontre un instrument initialement plus froid, sa condensation lui transfère de l’énergie par changement d’état.

### Q13
> [!INDICATION]
> Calculer d’abord une pression absolue. Pour la comparaison, exprimer ensuite les deux résultats selon la même convention.

#### Solution

À $134\,^\circ\mathrm C$, la loi donnée conduit à

$$P_{\mathrm{sat}}=P_0(1{,}34)^4.$$

La pression obtenue est **$3{,}22\,\mathrm{bar}$ absolus**, au lieu de $1{,}69\,\mathrm{bar}$ absolu dans l’auto-cuiseur après élimination de l’air. Si l’on s’intéresse à la sollicitation de la cuve, on soustrait dans chaque cas la pression extérieure : **$2{,}22\,\mathrm{bar}$ de surpression** pour l’autoclave, contre **$0{,}69\,\mathrm{bar}$** pour l’auto-cuiseur.

### Q14
> [!INDICATION]
> Penser à la partie de la feuille la moins bien exposée, plutôt qu’à sa teinte moyenne.

#### Solution

La feuille est située au milieu d’un pack poreux. Le motif thermosensible passe du gris au noir lorsqu’il est exposé à la vapeur d’eau saturée dans les conditions du test. Un virage uniforme montre que la vapeur a atteint toute la feuille.

- **a** présente le motif gris avant exposition. Elle sert de témoin pour apprécier l’étendue du virage.
- **b correspond au test réussi.** Tout le motif a noirci, y compris le carré central.
- **c correspond au test échoué.** La périphérie a noirci et le centre reste gris, signe que la vapeur saturée n’a pas atteint ce point dans les conditions requises.

### Q15
> [!INDICATION]
> Chercher la distance parcourue par l’onde pendant une période. Convertir la fréquence avant le calcul.

#### Solution

La période vaut $1/f$ et la propagation dans l’air est assimilée à celle dans le vide. Il vient

$$\lambda=\frac{c}{f}.$$

Avec $f=2{,}45\times10^9\,\mathrm{Hz}$, on trouve **$\lambda\simeq0{,}122\,\mathrm m$**, soit $12{,}2\,\mathrm{cm}$. Cette longueur d’onde décimétrique appartient au domaine des **micro-ondes**. Il s’agit d’une onde radio, pas d’un rayonnement optique.

### Q16
> [!INDICATION]
> Se placer dans la région de propagation, sans densité de charge ni de courant. Écrire les quatre équations locales.

> [!INDICATION]
> Pour éliminer le champ magnétique, appliquer un rotationnel à Maxwell-Faraday et utiliser l’identité du formulaire.

#### Solution

Les deux lois de divergence et les deux lois de rotationnel s’écrivent ici

$$\begin{aligned}
\nabla\cdot\vec E&=0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\varepsilon_0\,\partial_t\vec E.
\end{aligned}$$

D’une part, le double rotationnel de $\vec E$ est $\nabla(\nabla\cdot\vec E)-\Delta\vec E$. Le premier terme est nul. D’autre part, en commutant les dérivées spatiales et temporelles :

$$\begin{aligned}
\nabla\times(\nabla\times\vec E)&=-\partial_t(\nabla\times\vec B)\\
&=-\mu_0\varepsilon_0\,\partial_t^2\vec E.
\end{aligned}$$

On identifie les deux expressions et on utilise $c=1/\sqrt{\mu_0\varepsilon_0}$. L’équation de propagation est

$$\boxed{\Delta\vec E-\frac{1}{c^2}\partial_t^2\vec E=\vec 0}.$$

> [!PIEGE]
> « Dans le vide » ne permet pas de supprimer le terme en $\partial_t\vec E$ de Maxwell-Ampère. C’est précisément ce terme qui conduit à la propagation.

### Q17
> [!INDICATION]
> Traduire séparément « plane », « progressive vers les $z$ croissants », « monochromatique » et « polarisée suivant $Ox$ ».

#### Solution

Les plans d’onde sont perpendiculaires à $Oz$. Le champ ne dépend ni de $x$ ni de $y$. Une onde progressive vers les $z$ croissants reproduit à l’abscisse $z$ le signal de l’origine avec un retard $z/c$.

La dépendance monochromatique est sinusoïdale, ici selon la direction fixe $\vec u_x$.

$$\boxed{\vec E(z,t)=E_m\cos(\omega t-kz+\varphi_0)\,\vec u_x}.$$

$E_m$ est la valeur crête du champ et $\varphi_0$ la phase pour $t=z=0$. La pulsation vaut $\omega=2\pi f$.

Le nombre d’onde $k=2\pi/\lambda$ vérifie $k=\omega/c$. En suivant une crête, on maintient $\omega t-kz$ constant. Elle avance donc bien vers les $z$ croissants.

### Q18
> [!INDICATION]
> Utiliser Maxwell-Faraday ou la relation de structure d’une onde plane progressive. Vérifier le sens du produit vectoriel.

#### Solution

Pour une phase $\Phi=\omega t-kz+\varphi_0$, les dérivations complexes en $z$ et en $t$ correspondent aux facteurs $-ik$ et $i\omega$. Maxwell-Faraday relie ainsi le champ magnétique au produit de $\vec u_z$ par le champ électrique :

$$\vec B=\frac{k}{\omega}\vec u_z\times\vec E.$$

Comme $\vec u_z\times\vec u_x=\vec u_y$ et $k/\omega=1/c$, le champ demandé est

$$\boxed{\vec B(z,t)=\frac{E_m}{c}\cos\Phi\,\vec u_y}.$$

Il est **en phase** avec $\vec E$, et le trièdre formé par le champ électrique, le champ magnétique et la direction de propagation est direct.

### Q19
> [!INDICATION]
> Partir de la définition du flux d’énergie électromagnétique. Il faut ici sa valeur instantanée.

#### Solution

Le vecteur de Poynting est $\vec\Pi=(\vec E\times\vec B)/\mu_0$. Les deux champs ont le même facteur temporel, si bien que leur produit est proportionnel à $\cos^2\Phi$. La direction est celle de $\vec u_x\times\vec u_y$, soit $+\vec u_z$. Avec $1/(\mu_0 c)=\varepsilon_0 c$ :

$$\boxed{\vec\Pi(z,t)=\varepsilon_0 c E_m^2\cos^2\Phi\,\vec u_z}.$$

Son unité est le $\mathrm{W\,m^{-2}}$ : son flux à travers une surface est une puissance.

### Q20
> [!INDICATION]
> À position fixée, isoler le seul facteur qui varie sur une période.

#### Solution

À position fixée, seul le facteur $\cos^2\Phi$ dépend du temps. L’identité $\cos^2\Phi=(1+\cos 2\Phi)/2$ montre que sa moyenne temporelle vaut $1/2$. Ainsi,

$$\boxed{\langle\vec\Pi\rangle=\frac{\varepsilon_0 c E_m^2}{2}\vec u_z}.$$

> [!PIEGE]
> La moyenne du produit des champs n’est pas le produit de leurs moyennes. Chacun des deux champs a une moyenne nulle, alors que l’onde transporte une puissance moyenne non nulle.

### Q21
> [!INDICATION]
> Entourer l’antenne d’une surface sur laquelle le flux moyen par unité d’aire est uniforme.

> [!INDICATION]
> Raccorder le bilan de puissance global au résultat local de Q20, en gardant la convention d’amplitude crête.

#### Solution

L’isotropie fait de la sphère de rayon $d$ le bon choix : le flux est radial et sa valeur moyenne par unité d’aire est la même partout. L’intensité moyenne vaut donc

$$I=\frac{P}{4\pi d^2}.$$

À $5\,\mathrm m$ de la source de $0{,}100\,\mathrm W$, cela représente environ $3{,}2\times10^{-4}\,\mathrm{W\,m^{-2}}$. Localement, la direction radiale joue le rôle de $\vec u_z$ pour l’onde plane. On identifie $I$ à $\varepsilon_0 c E_m^2/2$, d’où

$$\boxed{E_m=\sqrt{\frac{P}{2\pi d^2\varepsilon_0 c}}}.$$

L’application numérique donne **$E_m\simeq0{,}49\,\mathrm{V\,m^{-1}}$**.

> [!METHODE]
> La puissance surfacique décroît en $1/d^2$, mais l’amplitude du champ décroît en $1/d$, car la puissance est quadratique en champ.

### Q22
> [!INDICATION]
> Vérifier d’abord que la fréquence entre dans la bande indiquée, puis comparer des grandeurs de même nature.

#### Solution

La fréquence $2{,}45\,\mathrm{GHz}$ appartient à l’intervalle annoncé. Le rapport de l’amplitude calculée à la limite est environ $0{,}49/61$, soit $8{,}0\times10^{-3}$. **Le champ est donc très inférieur au seuil**, d’un facteur voisin de $125$. Cette conclusion vaut pour la puissance, la distance et le modèle isotrope retenus.

### I.C — Instrumentation rotative

### Q23
> [!INDICATION]
> La grandeur conjuguée du moment d’un couple, dans l’expression de la puissance, est une vitesse angulaire.

#### Solution

Autour de l’axe fixe, la puissance est $\mathcal P_1=\Gamma_1\omega$. En remplaçant le moment du frottement par sa loi, on obtient

$$\boxed{\mathcal P_1=-\alpha\omega^2}.$$

Un frottement doit retirer de l’énergie mécanique pour l’un comme pour l’autre sens de rotation. Le carré ne changeant pas de signe, il faut **$\alpha>0$** pour un frottement effectivement dissipatif.

### Q24
> [!INDICATION]
> Projeter le théorème du moment cinétique sur l’axe du cylindre.

> [!INDICATION]
> Déterminer une solution constante avant d’ajuster le terme transitoire à la condition initiale.

#### Solution

Le moment cinétique axial du rotor vaut $J\omega$. Sa dérivée est la somme du couple moteur et du couple de frottement :

$$J\dot\omega+\alpha\omega=\Gamma_0.$$

La solution constante vaut $\Gamma_0/\alpha$. L’écart à cette solution satisfait une équation homogène du premier ordre de constante de temps $\tau=J/\alpha$. Cet écart vaut initialement $-\Gamma_0/\alpha$, puisque le rotor démarre immobile. Ainsi,

$$\boxed{\omega(t)=\frac{\Gamma_0}{\alpha}\left(1-e^{-t/\tau}\right)}.$$

La pente initiale vaut $\Gamma_0/J$ : au démarrage, le frottement fluide est nul.

### Q25
> [!INDICATION]
> En régime permanent, quelle grandeur s’annule : la vitesse ou son taux de variation ?

#### Solution

À long terme, le rotor n’accélère plus. Le couple de frottement compense exactement le couple moteur. La condition $\Gamma_0-\alpha\omega_l=0$ donne

$$\boxed{\omega_l=\frac{\Gamma_0}{\alpha}}.$$

On retrouve la même limite en faisant tendre $t$ vers l’infini dans Q24. Le moment d’inertie influe sur le temps de démarrage, **pas** sur cette vitesse permanente.

### Q26
> [!INDICATION]
> Réécrire le bilan de Q24 avec le couple variable. Utiliser la relation d’équilibre de Q25 avant de développer tous les termes.

#### Solution

Comme $\omega_l$ est constante, la dérivée de $\omega_l(1+\varepsilon)$ est $\omega_l\dot\varepsilon$. Le bilan devient

$$J\omega_l\dot\varepsilon=\Gamma_0+\Gamma_0\gamma\cos\Omega t-\alpha\omega_l-\alpha\omega_l\varepsilon.$$

Le couple constant $\Gamma_0$ annule exactement le terme $-\alpha\omega_l$. En regroupant les termes en $\varepsilon$ puis en divisant par $J\omega_l$, il vient

$$\boxed{\dot\varepsilon+\frac{\alpha}{J}\varepsilon=\frac{\alpha\gamma}{J}\cos\Omega t}.$$

Aucun développement limité n’est nécessaire : la loi de frottement utilisée est déjà linéaire en vitesse.

### Q27
> [!INDICATION]
> Séparer la solution homogène de la solution forcée. Laquelle subsiste après plusieurs constantes de temps ?

> [!INDICATION]
> En régime sinusoïdal, remplacer la dérivation par un facteur complexe. Lire l’amplitude et le retard sur le module et l’argument.

#### Solution

L’équation s’écrit $\tau\dot\varepsilon+\varepsilon=\gamma\cos\Omega t$, avec $\tau=J/\alpha>0$. Toute solution homogène décroît en $e^{-t/\tau}$. Pour $t\gg\tau$, il reste donc la réponse forcée. Posons

$$\varepsilon(t)=\operatorname{Re}(\underline{\varepsilon}e^{i\Omega t}).$$

En remplaçant $\mathrm d/\mathrm dt$ par $i\Omega$, on obtient

$$\underline{\varepsilon}=\frac{\gamma}{1+i\Omega\tau}.$$

Pour $\gamma$ pris comme intensité positive, le dénominateur a pour module $\sqrt{1+(\Omega\tau)^2}$ et pour argument $\arctan(\Omega\tau)$. L’inversion change le signe de l’argument. Dans la notation demandée $\varepsilon(t)=a\cos(\Omega t-\phi)$ :

$$\boxed{a=\frac{\gamma}{\sqrt{1+(\Omega J/\alpha)^2}}}$$

$$\boxed{\phi=\arctan(\Omega J/\alpha)}.$$

Le signe « moins » devant $\phi$ traduit un **retard** de la vitesse sur le couple. Si l’on autorise un $\gamma$ négatif, le module contient $|\gamma|$ et le changement de signe se traduit par un déphasage supplémentaire de $\pi$.

### Q28
> [!INDICATION]
> Dans le résultat de Q27, chercher un paramètre qui agit sur l’ondulation sans modifier la vitesse moyenne. Examiner ensuite la contrainte de place.

#### Solution

Pour une masse donnée, l’éloigner de l’axe est particulièrement efficace : un anneau mince de masse $M$ à la distance $R$ ajoute $MR^2$ au moment d’inertie. À $\Omega$ non nulle, augmenter $J$ réduit l’amplitude $a$. Le volant limite ainsi les variations de vitesse pendant les alternances du couple moteur ; le prix à payer est notamment un démarrage plus lent.

Un anneau lourd de grand rayon enlèverait à la pièce à main sa **compacité et sa maniabilité**. Une autre stratégie est d’agir sur la perturbation plutôt que sur l’inertie : stabiliser l’alimentation en air, réduire l’irrégularité du couple, ou **asservir la vitesse**. Le modèle indique également qu’à intensité $\gamma$ donnée, une ondulation de pulsation $\Omega$ plus élevée est mieux filtrée.

### Q29
> [!INDICATION]
> Calculer la distance parcourue par le point périphérique en un tour. Exprimer le résultat par millimètre de rayon si la cote manque.

#### Solution

En un tour, un point de la périphérie parcourt $2\pi R$. La fréquence est $400\,000/60$ tours par seconde, d’où une vitesse angulaire voisine de $4{,}19\times10^4\,\mathrm{rad\,s^{-1}}$. La vitesse linéaire est

$$v_l=R\omega.$$

L’écriture la plus utile en l’absence de cote est

$$\boxed{v_l\simeq42\,\frac{R}{1\,\mathrm{mm}}\ \mathrm{m\,s^{-1}}}.$$

Ainsi, **pour un rayon de l’ordre du millimètre**, la vitesse périphérique est de l’ordre de plusieurs dizaines de mètres par seconde. À titre de lecture de la formule, $1\,\mathrm{mm}$ de rayon correspondrait à environ $150\,\mathrm{km\,h^{-1}}$. C’est une échelle de comparaison, non une dimension mesurée sur la figure 3.

> [!PIEGE]
> Ne pas introduire directement des tours par minute dans $v_l=R\omega$. Il faut convertir les minutes en secondes et les tours en radians.

### Q30
> [!INDICATION]
> Faire le bilan des couples à l’instant du contact, alors que la vitesse n’a pas encore eu le temps de changer.

#### Solution

Avant contact, le couple moteur compense les résistances à vide. L’appui sur la dent fait apparaître une force tangentielle de coupe et de frottement, donc un **couple résistant supplémentaire**. À la vitesse précédente, la somme des moments devient négative et la turbine décélère. Le nouveau point de fonctionnement est atteint à une vitesse plus basse.

Ce n’est pas la composante radiale de l’appui qui produit directement le moment de freinage ; c’est l’effort tangentiel associé au travail de la fraise. Sans loi de couple en charge, on explique le ralentissement, mais on ne calcule pas le facteur « presque deux ».

### Q31
> [!INDICATION]
> Associer chaque dispositif à une difficulté concrète : voir au fond de la bouche et travailler au contact d’un outil très rapide.

#### Solution

La **fibre optique** conduit la lumière près de l’extrémité de la pièce à main. Le dentiste éclaire ainsi la zone de coupe même si l’instrument fait écran à une source extérieure.

Les **jets d’eau** évacuent la chaleur produite par la coupe et les frottements. Ils refroidissent l’outil et la dent, protègent notamment la pulpe contre un échauffement excessif et entraînent les débris qui gêneraient la visibilité.

## Partie II — Fonctionnement du cœur

Deux modèles, de natures différentes, sont utilisés. Le cœur est d’abord représenté par un dipôle électrique dont on mesure des projections. Pour le bilan mécanique, il devient une pompe qui fait franchir au sang une différence de pression.

### II.A — Activité électrique du cœur

**II.A.1) Charges ponctuelles et dipôle électrique**

### Q32
> [!INDICATION]
> Donner le sens du champ avant sa norme. Pour le potentiel, utiliser la condition à l’infini afin de fixer la constante.

#### Solution

La symétrie d’une charge isolée impose un champ radial. Une charge positive repousse une charge d’essai positive : $\vec u_r$ pointe de $O$ vers $M$. Pour $r>0$, la loi de Coulomb donne

$$\boxed{\vec E(M)=\frac{q}{4\pi\varepsilon_0 r^2}\vec u_r}.$$

Le potentiel vérifie $\mathrm dV/\mathrm dr=-E_r$. Une primitive est $q/(4\pi\varepsilon_0r)$ et elle s’annule déjà à l’infini. On a donc

$$\boxed{V(M)=\frac{q}{4\pi\varepsilon_0r}}.$$

Le potentiel est positif et décroît lorsqu’on se déplace dans le sens du champ.

### Q33
> [!INDICATION]
> Pour tracer une équipotentielle, chercher ce qui reste constant dans l’expression de $V$. Pour tracer une ligne de champ, suivre le vecteur local.

#### Solution

Une **ligne de champ** est orientée de façon que sa tangente ait en chaque point la direction et le sens de $\vec E$. Une **surface équipotentielle** rassemble des points de même potentiel. Puisque $\vec E=-\nabla V$, le champ est normal aux équipotentielles là où il est non nul.

Ici le champ est partout radial sortant. Les lignes partent donc de $O$ selon des demi-droites. Comme $V$ ne dépend que de $r$, une équipotentielle est une sphère de rayon fixé. Une coupe par un plan contenant $O$ donne des cercles et des rayons :

```text
           ↑
        .--|--.
       /   |   \
  ←---(---(O)---)---→
       \   |   /
        '--|--'
           ↓
```

Les flèches appartiennent aux lignes de champ, pas aux cercles.

### Q34
> [!INDICATION]
> Faire deux superpositions distinctes : l’une pour un scalaire et l’autre pour des vecteurs. Dessiner au milieu le sens de chaque contribution.

#### Solution

$O$ est à la même distance $a$ des deux charges. Les contributions au potentiel ont des signes opposés et des modules égaux :

$$\boxed{V(O)=0}.$$

Pour le champ, la charge positive située à droite donne en $O$ un champ vers la gauche. La charge négative située à gauche attire une charge d’essai également vers la gauche. Les deux champs ont chacun pour module $q/(4\pi\varepsilon_0a^2)$ ; ils s’ajoutent :

$$\boxed{\vec E(O)=-\frac{2q}{4\pi\varepsilon_0a^2}\vec u_x}.$$

> [!PIEGE]
> Un potentiel nul en un point n’impose pas un champ nul. Le champ dépend des variations spatiales du potentiel, pas de sa seule valeur en ce point.

### Q35
> [!INDICATION]
> Utiliser le potentiel valable à grande distance, puis lire dans le formulaire le coefficient géométrique de la dérivée angulaire.

#### Solution

Le potentiel dipolaire varie en $r^{-2}$ et en $\cos\theta$. Pour obtenir le champ, on prend **l’opposé** du gradient. La dérivée radiale de $r^{-2}$ apporte le facteur $-2r^{-3}$ :

$$\boxed{E_r=\frac{2p\cos\theta}{4\pi\varepsilon_0 r^3}}.$$

Pour la composante polaire, la dérivée de $\cos\theta$ apporte $-\sin\theta$, mais il faut aussi diviser par $r$ dans le gradient sphérique. D’où

$$\boxed{E_\theta=\frac{p\sin\theta}{4\pi\varepsilon_0 r^3}}.$$

Enfin $E_\varphi=0$ : une rotation autour de l’axe du dipôle ne change pas le potentiel. Les deux composantes non identiquement nulles décroissent bien avec la **même** puissance de $r$. Ces formules ne doivent pas être appliquées au milieu du dipôle étudié en Q34 : elles supposent $r\gg d$.

### Q36
> [!INDICATION]
> Se placer dans la base locale du point $M$. Identifier la composante adjacente et la composante opposée à l’angle recherché.

#### Solution

L’axe dirigé de $O$ vers $M$ porte le vecteur $\vec u_r$. Dans le plan du champ, la composante sur cet axe est $E_r$ et la composante perpendiculaire est $E_\theta$.

Pour $E_r\ne0$, on forme leur rapport, dans lequel le facteur commun en $p/r^3$ disparaît. On obtient

$$\boxed{\tan\alpha=\frac12\tan\theta}.$$

Il ne faut pas perdre l’information de sens en utilisant une tangente. Si $\cos\theta<0$, la composante radiale est négative et l’angle du champ avec le rayon sortant est obtus. Si $\theta=\pi/2$, la composante radiale s’annule et le champ fait un angle droit avec le rayon.

### Q37
> [!INDICATION]
> Évaluer les composantes dans chaque cas, puis traduire la base locale en une direction sur le dessin : le vecteur polaire n’est pas fixe.

#### Solution

Pour $\theta=0$, le point est sur le demi-axe positif du dipôle. La composante polaire s’annule, $\vec u_r=\vec u_x$, et

$$\boxed{\vec E( r,0)=\frac{2p}{4\pi\varepsilon_0r^3}\vec u_x}.$$

Pour $\theta=\pi/2$, le point est dans le plan médiateur des charges. La composante radiale s’annule. Le vecteur $\vec u_\theta$, orienté vers les $\theta$ croissants, est alors dirigé selon $-\vec u_x$. Ainsi,

$$\boxed{\vec E(r,\pi/2)=-\frac{p}{4\pi\varepsilon_0r^3}\vec u_x}.$$

```text
          E ← ● M équatorial
              │
 A (−q) ───── O ───── B (+q) ───── ● M axial → E     x →
```

À même grande distance, le champ axial a une norme double de celle du champ équatorial. Leurs sens par rapport au moment dipolaire sont opposés.

**II.A.2) Dérivations périphériques**

### Q38
> [!INDICATION]
> Compter les choix lorsque l’une des deux bornes est imposée, puis les paires lorsque les deux bornes sont exploratrices.

#### Solution

Une dérivation unipolaire conserve toujours la borne $W$ et choisit l’une des trois électrodes $R$, $L$ ou $F$ : cela donne **trois dérivations**.

Pour une dérivation bipolaire, on choisit deux électrodes parmi trois. Les paires sont $RL$, $RF$ et $LF$, donc encore **trois dérivations**. À convention de signe près, les tensions sont $V_L-V_R$, $V_F-V_R$ et $V_F-V_L$. Inverser les fils inverse un tracé sans créer une nouvelle direction d’exploration.

### Q39
> [!INDICATION]
> Comparer les directions allant du centre aux sommets d’un triangle et les directions de ses côtés. Que manque-t-il si l’on ne regarde qu’un tracé ?

#### Solution

Un signal petit sur une dérivation peut simplement correspondre à un dipôle mal orienté par rapport à cette dérivation. Les électrodes référencées au centre explorent les directions allant vers les sommets, tandis que les différences entre sommets explorent les directions des côtés. **Les associer fournit plusieurs projections de l’activité électrique dans le plan frontal.**

Ces vues facilitent l’étude de l’orientation du dipôle au cours du temps et la comparaison des directions dans lesquelles apparaît une anomalie. Cela ne crée pas six degrés de liberté : par exemple, $V_F-V_R$ est la somme de $V_F-V_L$ et de $V_L-V_R$. On ne reconstitue pas non plus par ces seules mesures la composante perpendiculaire au plan.

### Q40
> [!INDICATION]
> Choisir, parmi les deux expressions du potentiel dans le sujet, celle qui utilise un produit scalaire plutôt qu’un angle.

#### Solution

Dans la formule dipolaire, le vecteur position est dirigé de la source vers le point d’observation. Pour l’électrode $R$, ce vecteur est donc $\overrightarrow{OR}$ et sa norme est $r_R$. La même substitution aux deux autres sommets donne

$$\begin{aligned}
V_R&=\frac{\vec p\cdot\overrightarrow{OR}}{4\pi\varepsilon_0r_R^3},\\
V_L&=\frac{\vec p\cdot\overrightarrow{OL}}{4\pi\varepsilon_0r_L^3},\\
V_F&=\frac{\vec p\cdot\overrightarrow{OF}}{4\pi\varepsilon_0r_F^3}.
\end{aligned}$$

Le vecteur $\vec p$ est pris au même instant dans les trois expressions. La puissance trois au dénominateur est cohérente avec la décroissance du potentiel en $1/r^2$ : le vecteur du numérateur a lui-même une norme $r$.

### Q41
> [!INDICATION]
> Exploiter deux propriétés géométriques différentes : la position du centre du cercle circonscrit et la relation vectorielle du centre de gravité.

#### Solution

D’après l’hypothèse 2, la variation du moment dipolaire ne s’accompagne pas d’un déplacement de son origine : les vecteurs de $O$ vers les électrodes sont fixes. D’après l’hypothèse 3, le triangle est équilatéral et $O$ en est le centre de gravité, donc aussi le centre du cercle circonscrit. Il est à une **même distance** $r_0$ des trois sommets. Les dénominateurs de Q40 sont identiques.

En outre, pour le centre de gravité d’un triangle,

$$\boxed{\overrightarrow{OR}+\overrightarrow{OL}+\overrightarrow{OF}=\vec 0}.$$

L’égalité des distances et la nullité de la somme vectorielle joueront chacune un rôle dans la construction de la référence.

### Q42
> [!INDICATION]
> Additionner les trois potentiels en factorisant leur dénominateur commun.

> [!INDICATION]
> Pour la réalisation pratique, chercher un montage passif dans lequel la loi des nœuds fait intervenir les trois potentiels avec le même poids.

#### Solution

Grâce au même dénominateur, la somme des trois potentiels est proportionnelle à

$$\vec p\cdot\big(\overrightarrow{OR}+\overrightarrow{OL}+\overrightarrow{OF}\big).$$

Cette expression est nulle **quelle que soit** la valeur instantanée de $\vec p$. La moyenne des potentiels définit donc une référence constante, nulle dans ce modèle :

$$\boxed{V_W=\frac{V_R+V_L+V_F}{3}=0}.$$

Pour réaliser cette moyenne, on relie chaque électrode à un nœud commun $W$ par une résistance de même valeur $\mathcal R$. L’entrée de mesure en $W$ doit avoir une très grande impédance. Sans courant prélevé par cette entrée, la loi des nœuds s’écrit

$$\frac{V_R-V_W}{\mathcal R}+\frac{V_L-V_W}{\mathcal R}+\frac{V_F-V_W}{\mathcal R}=0.$$

Le potentiel du nœud est bien la moyenne recherchée : c’est la **borne centrale de Wilson**.

> [!PIEGE]
> Il ne s’agit ni de court-circuiter les trois électrodes, ni de brancher $W$ à la terre. Le zéro provient du modèle dipolaire et du choix de référence ; le montage réalise une moyenne.

### II.B — Écoulement sanguin et cœur

**II.B.1) Débit, travail cardiaque et viscosité du sang**

### Q43
> [!INDICATION]
> Raisonner sur une minute : combien de volumes d’éjection constituent le volume total écoulé ?

#### Solution

En une minute, le cœur éjecte $70$ fois le volume cherché et le volume total est $5{,}4\,\mathrm L$. Plus généralement, $D_v=fV$. On peut donc diviser directement les données, leurs unités de temps étant les mêmes :

$$V=\frac{D_v}{f}.$$

On trouve **$V\simeq77\,\mathrm{mL}$ par battement**. Pour un travail de pression calculé en joules, la valeur à utiliser sera $7{,}7\times10^{-5}\,\mathrm{m^3}$.

### Q44
> [!INDICATION]
> Identifier la pression à vaincre à la sortie et le travail de pression déjà apporté par le sang à l’entrée.

#### Solution

Une pression uniforme $P$ sur une section $S$ exerce une force de norme $PS$. Lorsque la section se déplace d’une distance $\ell$, le volume déplacé est $S\ell$ : le travail correspondant en valeur absolue est donc le produit de la pression par le volume.

Pour éjecter $V$, le cœur doit fournir $P_1V$ du côté artériel. La pression veineuse contribue pour $P_2V$ du côté de l’admission. En négligeant les variations d’énergie cinétique et de pesanteur dans ce bilan de pompe, le travail net est

$$\boxed{W_{\mathrm u}=(P_1-P_2)V}.$$

La différence de pression est de $10{,}4\times10^3\,\mathrm{Pa}$. On obtient **$W_{\mathrm u}\simeq0{,}80\,\mathrm J$**. Le signe positif est cohérent : c’est bien le cœur qui fournit du travail au sang.

### Q45
> [!INDICATION]
> Distinguer le travail hydraulique utile et l’énergie totale mobilisée. Définir le rendement avant de l’utiliser.

#### Solution

En supposant maintenu le régime au repos, le nombre quotidien de battements est $N=70\times60\times24$, soit $100\,800$. Le travail mécanique utile de la journée est alors d’environ $8{,}1\times10^4\,\mathrm J$.

Par définition, le rendement est le rapport de ce travail utile à l’énergie totale mobilisée. Pour $\rho=0{,}60$ :

$$W_{\mathrm{total}}=\frac{N W_{\mathrm u}}{\rho}.$$

Il faut donc **environ $135\,\mathrm{kJ}$ par jour**. En divisant par la durée d’un jour, on trouve une puissance moyenne totale voisine de **$1{,}6\,\mathrm W$**. L’énergie journalière s’explique par la répétition d’un petit travail plus de cent mille fois ; elle est supérieure au travail transmis au sang, comme l’exige un rendement inférieur à un.

> [!METHODE]
> On peut contrôler le calcul sans compter les battements : la puissance utile moyenne de la pompe est $(P_1-P_2)D_v$, avec le débit en mètres cubes par seconde. On trouve environ $0{,}94\,\mathrm W$ avant prise en compte du rendement.

### Q46
> [!INDICATION]
> Décomposer successivement le pascal en newtons par unité de surface, puis le newton en unités de base.

#### Solution

La pression est une force par surface et la viscosité dynamique a l’unité d’une pression multipliée par un temps. On en déduit

$$\begin{aligned}
1\,\mathrm{Pa}&=1\,\mathrm{kg\,m^{-1}\,s^{-2}},\\
1\,\mathrm{Pa\,s}&=1\,\mathrm{kg\,m^{-1}\,s^{-1}}.
\end{aligned}$$

La dimension demandée est donc **$\mathsf{M\,L^{-1}\,T^{-1}}$**. Cette unité est aussi cohérente avec une contrainte de cisaillement divisée par un gradient de vitesse, qui a la dimension de l’inverse d’un temps.

### Q47
> [!INDICATION]
> Pour un fluide newtonien à température donnée, quelle allure aurait le graphe de la viscosité en fonction du gradient de vitesse ?

#### Solution

Le taux de cisaillement indique de combien la vitesse change d’une couche de fluide à la suivante, par unité de distance. La figure montre une légère remontée aux taux les plus faibles, puis une large plage où la viscosité apparente diminue avec le cisaillement. Le sang est **rhéofluidifiant** dans cette plage.

À température fixée, pour un fluide **newtonien**, la contrainte de cisaillement est proportionnelle au taux de cisaillement. La viscosité est le coefficient constant de cette proportionnalité.

Aux grands taux de cisaillement, la figure associe le domaine de **l’aorte** à une viscosité pratiquement constante, de l’ordre de quelques $\mathrm{mPa\,s}$ (repère $4\times10^{-3}\,\mathrm{Pa\,s}$). **C’est sur ce palier que l’approximation newtonienne est pertinente.** Dans le domaine associé aux capillaires sur le graphique, la variation ne peut pas être négligée de la même façon. Il n’est pas nécessaire de fixer une abscisse précise de transition.

**II.B.2) Viscosimètre de Couette**

### Q48
> [!INDICATION]
> Examiner séparément la stationnarité, les rotations de l’ensemble et les translations compatibles avec l’hypothèse de cylindres très longs.

#### Solution

Le mouvement est stationnaire, donc les composantes du champ de vitesse sont indépendantes du temps. Une rotation de tout le dispositif autour de $Oz$ ne change pas les conditions imposées au fluide. Les **composantes dans la base cylindrique** sont donc indépendantes de $\theta$. De même, loin des extrémités, une translation suivant $z$ ne change pas les parois : il n’y a pas de dépendance en $z$.

Le rayon $r$, lui, distingue des points plus ou moins proches de chaque paroi. Avec $v_z=0$ par hypothèse, la forme la plus générale à ce stade est

$$\boxed{\vec v=v_r(r)\vec u_r+v_\theta(r)\vec u_\theta}.$$

> [!PIEGE]
> L’invariance des composantes en $\theta$ ne signifie pas que les vecteurs vitesses de deux points d’un même cercle sont parallèles : les vecteurs de base tournent avec le point.

### Q49
> [!INDICATION]
> Simplifier la divergence avant d’intégrer. Pour fixer la constante d’intégration, choisir une condition à une paroi du domaine fluide.

#### Solution

Dans la divergence cylindrique, les termes dérivés par rapport à $\theta$ et $z$ sont nuls. La condition de divergence nulle donne donc

$$\frac{1}{r}\frac{\mathrm d(rv_r)}{\mathrm dr}=0.$$

Ainsi, $rv_r$ est constant. Le cylindre intérieur ne se déplace pas radialement et le fluide ne peut pas le traverser ; l’imperméabilité donne $v_r(R_1)=0$. La constante est nulle, donc **$v_r=0$ dans tout l’entrefer**. L’écoulement est purement azimutal.

> [!PIEGE]
> Ne pas imposer une condition de régularité en $r=0$ : l’axe ne fait pas partie du domaine fluide.

### Q50
> [!INDICATION]
> Une condition à la paroi a déjà servi pour la vitesse normale. Quelle condition supplémentaire impose-t-on à la vitesse tangentielle d’un fluide visqueux ?

#### Solution

On applique la condition d’**adhérence**, ou de non-glissement : la particule de fluide au contact d’une paroi a la vitesse de cette paroi. Sur un cylindre de rayon $R_i$ tournant à la vitesse angulaire $\omega_i$, cette vitesse tangentielle vaut $R_i\omega_i$. En valeur algébrique selon $\vec u_\theta$ :

$$\begin{aligned}
v(R_1)&=R_1\omega_1,\\
v(R_2)&=R_2\omega_2.
\end{aligned}$$

C’est la vitesse **linéaire** qui constitue la condition aux limites du profil $v(r)$ ; les dimensions seraient incorrectes si l’on imposait seulement $\omega_i$.

### Q51
> [!INDICATION]
> Diviser le profil par le rayon avant de l’évaluer aux deux parois. Éliminer ensuite l’une des constantes par soustraction.

#### Solution

Le profil imposé conduit aux équations

$$\begin{aligned}
A+\frac{B}{R_1^2}&=\omega_1,\\
A+\frac{B}{R_2^2}&=\omega_2.
\end{aligned}$$

Leur différence donne $B(1/R_1^2-1/R_2^2)=\omega_1-\omega_2$. On en tire $B$ puis, en reportant à l’une des parois, $A$ :

$$\boxed{B=\frac{R_1^2R_2^2(\omega_1-\omega_2)}{R_2^2-R_1^2}}$$

$$\boxed{A=\frac{\omega_2 R_2^2-\omega_1R_1^2}{R_2^2-R_1^2}}.$$

**Vérification.** Si les deux cylindres tournent à la même vitesse angulaire, $B$ s’annule et $v(r)=\omega_1r$ : on retrouve la rotation en bloc.

### Q52
> [!INDICATION]
> Commencer par exploiter l’immobilité de la paroi intérieure : elle relie les deux constantes du profil.

> [!INDICATION]
> Dans l’analogie plane, c’est le gradient normal de la vitesse tangentielle, évalué à la paroi, qui donne la contrainte.

#### Solution

L’immobilité du cylindre intérieur impose $AR_1+B/R_1=0$, donc $B=-AR_1^2$. La direction normale à la surface, vers le fluide, est celle des $r$ croissants. À partir de $v(r)=Ar+B/r$, on trouve

$$\begin{aligned}
v'(r)&=A-\frac{B}{r^2},\\
v'(R_1)&=2A.
\end{aligned}$$

Dans l’entrefer mince assimilé localement à deux plans, la contrainte exercée par le fluide sur la paroi fixe vaut $\eta v'(R_1)$ dans la direction tangentielle. En multipliant par l’aire élémentaire :

$$\boxed{\mathrm d\vec F=2\eta A\,\mathrm dS\,\vec u_\theta}.$$

Pour $\omega_2>0$, $A$ est positif : le fluide **tend à entraîner** le cylindre intérieur dans le sens du cylindre extérieur. La force de la paroi sur le fluide aurait le signe opposé.

### Q53
> [!INDICATION]
> Identifier la distance de la force tangentielle à l’axe. C’est la projection du moment sur $Oz$ qui est demandée.

#### Solution

Le point d’application est à la distance $R_1$ de l’axe. La composante de son vecteur position selon $z$ ne contribue pas au moment axial. La composante radiale $R_1\vec u_r$, en produit vectoriel avec la force tangentielle, donne un moment selon $\vec u_z$, car $\vec u_r\times\vec u_\theta=\vec u_z$. Ainsi,

$$\boxed{\mathrm d\Gamma=2\eta A R_1\,\mathrm dS}.$$

L’unité obtenue est le newton-mètre, et le signe est celui de la vitesse angulaire extérieure.

### Q54
> [!INDICATION]
> Intégrer le moment sur la surface réellement mouillée en négligeant les effets de bord. Ne remplacer $A$ qu’à la fin.

#### Solution

Sur la surface latérale intérieure, $\mathrm dS=R_1\,\mathrm d\theta\,\mathrm dz$. Le facteur $2\eta A R_1$ est constant sur cette surface, donc

$$\begin{aligned}
\Gamma&=2\eta A R_1\int_{\text{latérale}}\mathrm dS\\
&=4\pi\eta A R_1^2L.
\end{aligned}$$

Avec $\omega_1=0$, la valeur de $A$ se réduit à $\omega_2R_2^2/(R_2^2-R_1^2)$. On obtient bien

$$\boxed{\Gamma=4\pi\eta L\,\frac{\omega_2R_1^2R_2^2}{R_2^2-R_1^2}}.$$

> [!METHODE]
> Deux forces tangentielles diamétralement opposées ont une somme vectorielle nulle, mais leurs moments axiaux s’ajoutent. Ici, il faut intégrer les moments, non chercher un moment à partir de la seule résultante des forces.

### Q55
> [!INDICATION]
> Isoler le cylindre intérieur. Quelle doit être la somme des moments axiaux s’il reste immobile ?

#### Solution

Le fluide exerce sur le cylindre intérieur le couple calculé en Q54. Pour que son moment cinétique reste nul, le support doit exercer un couple de maintien compensateur. En moments algébriques :

$$\boxed{\Gamma_{\mathrm{app}}=-4\pi\eta L\,\frac{\omega_2R_1^2R_2^2}{R_2^2-R_1^2}}.$$

Si le cylindre extérieur tourne dans le sens positif, le moment à appliquer est négatif. Le couple existe bien que le cylindre maintenu immobile ne reçoive aucune puissance mécanique de ce couple.

### Q56
> [!INDICATION]
> Parmi les grandeurs de Q55, distinguer celles que l’on impose, celles que l’on connaît par construction et celle qu’un capteur doit mesurer.

#### Solution

Les rayons $R_1$, $R_2$ et la longueur immergée $L$ sont connus. On impose une vitesse angulaire extérieure $\omega_2$ non nulle et on maintient le cylindre intérieur fixe. On mesure le **couple de maintien** avec un capteur de couple, ou avec un bras de levier de longueur connue et une mesure de force tangentielle.

L’inversion de la relation de Q55 donne une viscosité positive :

$$\boxed{\eta=\frac{|\Gamma_{\mathrm{app}}|(R_2^2-R_1^2)}{4\pi L|\omega_2|R_1^2R_2^2}}.$$

Pour un fluide newtonien, on peut recommencer à plusieurs vitesses : la pente du graphe de $|\Gamma_{\mathrm{app}}|$ en fonction de $|\omega_2|$ donne la même viscosité, après correction d’éventuels couples parasites. Pour un fluide dont la viscosité varie avec le cisaillement, une mesure en **entrefer mince** caractérise une viscosité apparente au cisaillement imposé, et non une constante universelle du fluide.

## Bilan

- **Contrôler une approximation après le calcul.** En Q5, $x\ll C$ est vérifié, mais négliger l’autoprotolyse ne l’est pas. Une même solution peut donc valider une hypothèse et en invalider une autre.
- **Choisir la bonne pression.** Le gaz parfait utilise une pression absolue, l’équilibre de la vapeur une pression partielle, et l’effort sur une paroi ou le travail d’une pompe une différence de pression.
- **Distinguer réponse locale et bilan global.** Pour le wifi, le champ local donne une puissance surfacique ; c’est son flux sur une sphère qui redonne la puissance de l’antenne. Pour le viscosimètre, c’est l’intégration des moments de cisaillement qui donne le couple mesuré.
- **Reconnaître les structures transposables.** Le rotor suit la même dynamique du premier ordre qu’un filtre passe-bas. Les dérivations cardiaques exploitent des projections et une moyenne électrique. Dans le dispositif de Couette, la chaîne « invariances, équation locale, conditions aux limites, mesure » permet de reconstruire le raisonnement sans mémoriser la formule finale.
