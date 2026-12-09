# Centrale-Supélec TSI — Physique-chimie 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment un robot peut-il boucher les trous d’une clarinette, régler son souffle, puis produire la note voulue ? Le sujet relie ces opérations à des modèles que l’on peut tester : un bilan de forces donne la longueur d’un ressort à couper ; un manomètre à eau transforme une consigne électronique en pression mesurable ; un calcul de fréquence permet de mettre à l’épreuve un modèle de tuyau sonore.

- **I.A, les doigts (Q1–Q18)** : statique, loi du ressort, champ d’un solénoïde, réponse d’un circuit RL, bilan thermique et maille cristalline. La difficulté principale tient au choix du système et aux changements d’échelle, du doigt entier à l’atome de cuivre.
- **I.B, la bouche (Q19–Q28)** : codage, hydrostatique, incertitudes et lecture d’un programme Python. Le tableau expérimental et le code sont exploitables dans le texte.
- **I.C, le support (Q29–Q48)** : structure moléculaire, bilans de réaction, solubilité, acido-basicité et cinétique. Il faut distinguer les constantes qui décrivent un **équilibre** de celle qui décrit une **vitesse**.
- **II, les cavités (Q49–Q62)** : partir des équations de Maxwell, choisir une forme d’onde compatible avec les parois, puis transposer la quantification à l’acoustique.

**Gestion possible des 4 h :** 60 min pour I.A, 35 min pour I.B, 70 min pour I.C, 55 min pour II et 20 min de vérifications. Q16–Q18, Q23–Q27, Q43–Q47 et Q54–Q58 sont des séries courtes qu’on peut aborder même après un blocage ailleurs. Dans cet extrait, les chiffres des figures 14 et 19 ne sont pas lisibles : il importe, dans ces deux cas, de séparer une lecture expérimentale d’une valeur usuelle ou calculée.

## Partie I — Le robot

La pression exercée par un doigt, celle de l’air dans la bouche et la température du matériau se traitent par des bilans différents. Dans chaque sous-partie, préciser d’abord ce qu’on isole et ce qui est imposé de l’extérieur.

## I.A — Les doigts

**I.A.1) Choix des ressorts**

### Q1
> [!INDICATION]
> Isoler d’abord la pièce qui subit directement l’attraction de l’aimant. Comment cette action est-elle transmise au piston ?

> [!INDICATION]
> Sur le piston, distinguer la force qu’il exerce sur la clarinette de celle qu’il en reçoit.

#### Solution
Le cylindre est immobile en position de fermeture. Suivant son axe, l’attraction résiduelle est équilibrée par le câble ; la tension vaut donc $T=1{,}4\ \mathrm N$. On néglige les frottements et on traite le câble comme un transmetteur idéal de tension.

Isolons maintenant **le piston** et choisissons positif le sens de fermeture. La clarinette exerce sur le piston une réaction opposée à la poussée de $5\ \mathrm N$ qu’elle reçoit. La traction du câble tire également le piston en sens inverse de la fermeture. L’équilibre s’écrit $F_{\mathrm{ressort}}-T-5\ \mathrm N=0$. Il faut donc :

$$\boxed{F_{\mathrm{ressort}}=6{,}4\ \mathrm N}$$

> [!PIEGE]
> Les $5\ \mathrm N$ ne sont pas toute la force à fournir : c’est l’effort de contact qui doit subsister **après** compensation de la traction du câble.

### Q2
> [!INDICATION]
> Choisir un vecteur unitaire dont le sens ne dépend pas de l’état de compression ou d’extension. Tester ensuite le signe de la formule sur un ressort étiré.

#### Solution
On fixe l’extrémité $A$ et on note $M$ le point d’attache au système. Le vecteur $\vec u_{AM}$ est unitaire de $A$ vers $M$. La longueur courante est $\ell=AM$, la longueur à vide est $\ell_0$ et la raideur $k>0$ s’exprime en $\mathrm{N\,m^{-1}}$ en unités SI. La loi de Hooke donne, pour l’action du ressort sur le système :

$$\boxed{\vec F_{\mathrm{ressort}\to M}=-k(\ell-\ell_0)\vec u_{AM}}$$

```text
Extrémité fixe A │──∿∿∿∿∿∿∿──● M solidaire du piston
                  ←──── ℓ ────→
                  u_AM : A → M
                              ← force en extension
                              → force en compression
```

Le facteur $\ell-\ell_0$ est **algébrique**. Étendre le ressort fait tirer son extrémité vers $A$ ; le comprimer la fait pousser vers l’extérieur.

### Q3
> [!INDICATION]
> Appliquer l’équilibre à la jonction, puis écrire la déformation géométrique de l’ensemble. Quelle grandeur mécanique est commune aux deux ressorts ?

#### Solution
Sans force extérieure, chaque ressort est à sa longueur à vide : la longueur de l’ensemble est $\boxed{\ell_0=\ell_{01}+\ell_{02}}$. En traction statique, notons $T$ la valeur de l’effort. La jonction de masse négligeable reçoit deux forces opposées de même norme. Le premier ressort s’allonge de $T/k_1$ et le second de $T/k_2$. Comme les extrémités sont disposées bout à bout :

$$\ell-\ell_0=T\left(\frac1{k_1}+\frac1{k_2}\right).$$

Le ressort unique doit présenter le même allongement sous le même effort, donc $1/k=1/k_1+1/k_2$ et :

$$\boxed{k=\frac{k_1k_2}{k_1+k_2}}$$

> [!METHODE]
> La souplesse $1/k$ exprime l’allongement par unité de force. En série, ce sont les souplesses qui s’ajoutent. Avec deux ressorts identiques, le ressort équivalent est deux fois plus souple.

### Q4
> [!INDICATION]
> Ne pas réutiliser telle quelle la raideur du ressort avant la coupe. Exprimer celle du tronçon en fonction de sa longueur à vide.

> [!INDICATION]
> Écrire la compression du tronçon monté dans une cavité de longueur $x$, puis isoler la longueur inconnue.

#### Solution
Le produit « raideur × longueur à vide » est conservé par la coupe du ressort homogène. Pour un tronçon de longueur libre $\ell_c$, on a donc $k_c=k\ell_0/\ell_c$. La poussée suivant le vecteur de Q2 vaut $k_c(\ell_c-x)$. On en tire :

$$\begin{aligned}
F&=\frac{k\ell_0}{\ell_c}(\ell_c-x),\\
(k\ell_0-F)\ell_c&=k\ell_0 x.
\end{aligned}$$

D’où :

$$\boxed{\ell_c=\frac{k\ell_0 x}{k\ell_0-F}}$$

Pour une compression effective et une coupe réalisable, il faudra retrouver $x<\ell_c\le\ell_0$. Le produit $k\ell_0$ est une force, ce qui justifie sa soustraction avec $F$.

### Q5
> [!INDICATION]
> Les longueurs sont en millimètres et la raideur en newtons par millimètre. Peut-on garder ce jeu d’unités pour toute la substitution ?

#### Solution
Oui : $k\ell_0$ est directement en newtons et la longueur obtenue sera dans l’unité de $x$. Pour le C634, on utilise $k=0{,}4\ \mathrm{N\,mm^{-1}}$, $\ell_0=38\ \mathrm{mm}$ et $x=18{,}5\ \mathrm{mm}$. Il vient :

$$\boxed{\ell_c=\frac{(0{,}4\times38)\times18{,}5}{0{,}4\times38-6{,}4}\ \mathrm{mm}\simeq32\ \mathrm{mm}}$$

C’est la longueur **à garder**, non la longueur à retirer. Avec environ $32\ \mathrm{mm}$ conservés, la raideur augmente à environ $0{,}48\ \mathrm{N\,mm^{-1}}$ : sur environ $13{,}5\ \mathrm{mm}$ de compression, on retrouve bien la poussée voulue.

**I.A.2) Les solénoïdes**

### Q6
> [!INDICATION]
> Chercher, dans le modèle infini, un plan de symétrie des courants contenant $M$. Tenir compte du fait que le champ magnétique est un vecteur axial.

#### Solution
Le courant des spires circule autour de $Oz$. La réflexion dans le plan transversal d’altitude $z_M$ laisse cette distribution inchangée : elle échange les spires situées à égale distance du plan, sans renverser leur courant azimutal. En un point d’un plan de symétrie des courants, le champ magnétique est perpendiculaire à ce plan.

**Le champ intérieur en $M$ est axial**, donc porté par $\vec e_z$. Pour connaître son sens, on enroule les doigts de la main droite dans le sens du courant : le pouce indique le sens du champ. Vu depuis le côté $+z$, un courant trigonométrique donne un champ vers $+z$.

### Q7
> [!INDICATION]
> Exploiter d’abord les invariances pour réduire la dépendance du champ. Choisir ensuite un contour dont un côté se situe dans la zone de champ nul.

> [!INDICATION]
> Le courant enlacé dépend de la longueur axiale du contour : ce ne sont pas nécessairement les $N$ spires entières qui le traversent.

#### Solution
Dans le modèle infini, les rotations et translations axiales ne changent pas le bobinage. Le champ intérieur, déjà identifié comme axial, a donc une norme qui peut a priori dépendre seulement de la distance $r$ à l’axe. Choisissons un rectangle dans un plan méridien. Son côté intérieur, de longueur $b$, suit le champ ; le côté parallèle extérieur est dans une région de champ nul. Sur les côtés de raccordement, le produit scalaire du champ avec le déplacement est nul.

Pour un sens de parcours cohérent avec le courant, le théorème d’Ampère donne :

$$B(r)b=\mu_0\frac{N}{\ell}bI.$$

Avec $\vec u$ orienté suivant la règle de la main droite pour le sens positif du courant :

$$\boxed{\vec B(M)=\mu_0\frac{N}{\ell}I\,\vec u}$$

La disparition de $r$ prouve l’uniformité du champ intérieur, et pas seulement son caractère axial.

### Q8
> [!INDICATION]
> Remplacer le composant réel par les deux dipôles indiqués dans le sujet et écrire leurs tensions en convention récepteur.

#### Solution
La résistance et l’inductance sont en série et sont parcourues par le même courant. Leurs tensions s’additionnent pour donner la tension imposée : $u=rI+L\,\mathrm dI/\mathrm dt$. Pendant le palier d’alimentation, on obtient :

$$\boxed{L\frac{\mathrm dI}{\mathrm dt}+rI=E}$$

C’est une équation du premier ordre. Le terme dérivé exprime que le courant n’acquiert pas instantanément sa valeur résistive.

### Q9
> [!INDICATION]
> Comparer l’énergie magnétique juste avant et juste après l’application de l’échelon. Une tension finie peut-elle apporter une quantité finie d’énergie en un temps nul ?

#### Solution
À gauche de l’échelon, $I=0$ et $W_m=LI^2/2=0$. Un saut vers une intensité non nulle demanderait une augmentation finie de $W_m$. Or, pour une tension et un courant finis, l’énergie apportée $\int uI\,\mathrm dt$ tend vers zéro lorsque l’intervalle d’intégration se réduit à l’instant initial. Les pertes résistives ne peuvent pas fournir cette énergie. Il faut donc :

$$\boxed{I(0^+)=0}$$

> [!PIEGE]
> C’est le **courant** de la bobine qui est continu ici. La tension inductive, elle, peut sauter et faire changer immédiatement la dérivée du courant.

### Q10
> [!INDICATION]
> Chercher une solution constante, lui ajouter la solution de l’équation homogène, puis déterminer la constante d’intégration.

#### Solution
À courant constant, la chute de tension inductive est nulle, donc la solution particulière vaut $I_\infty=E/r$. L’équation sans second membre donne une exponentielle de constante de temps $\tau=L/r$. La forme générale est $I(t)=I_\infty+C e^{-t/\tau}$. L’annulation du courant à l’origine fixe $C=-I_\infty$. Finalement :

$$\boxed{I(t)=\frac Er\left(1-e^{-t/\tau}\right),\qquad \tau=\frac Lr,\quad 0\le t\le t_0}$$

La pente initiale vaut $E/L$, ce que l’on retrouve directement dans l’équation différentielle avec $I(0)=0$.

### Q11
> [!INDICATION]
> Comparer la durée de l’impulsion au temps d’établissement, non à l’inductance seule.

> [!INDICATION]
> Pour formuler un seuil chiffré, préciser quel écart au plateau est acceptable à la coupure.

#### Solution
L’écart relatif à $I_\infty$ à la date $t_0$ vaut $e^{-t_0/\tau}$. Pour que la montée occupe peu de temps à l’échelle de l’impulsion, on demande $\tau\ll t_0$. Ainsi, avec $r=12\ \Omega$ :

$$\boxed{L\ll rt_0=0{,}24\ \mathrm H}$$

Si le cahier des charges impose seulement un écart relatif inférieur à $\varepsilon$ **au moment de la coupure**, la borne précise est $L\le rt_0/\ln(1/\varepsilon)$. Par exemple, choisir $t_0\ge5\tau$ conduit à $\boxed{L\le48\ \mathrm{mH}}$ pour atteindre au moins $99{,}3\,\%$ du plateau à cette date. Un plateau exigé bien avant la coupure impose de choisir une valeur plus petite.

### Q12
> [!INDICATION]
> Après la coupure du palier, la source idéale impose zéro volt ; elle n’ouvre pas le circuit. Quelle valeur initiale faut-il prendre pour cette seconde phase ?

#### Solution
La loi des mailles devient $L\,\mathrm dI/\mathrm dt+rI=0$. L’origine de temps la plus commode est maintenant $t_0$. Le courant y vaut toujours celui de la fin de la montée, car la tension n’a pas d’impulsion infinie. On a donc $I(t)=I(t_0)e^{-(t-t_0)/\tau}$, soit :

$$\boxed{I(t)=\frac Er\left(1-e^{-t_0/\tau}\right)e^{-(t-t_0)/\tau},\qquad t\ge t_0}$$

Si $t_0\gg\tau$, la décroissance part pratiquement de $E/r$. L’expression exacte évite de faire apparaître un saut artificiel au raccordement.

### Q13
> [!INDICATION]
> Placer le point de raccordement avant de tracer. Repérer ensuite, sur chaque branche, le point situé une constante de temps après le début de la branche.

#### Solution
Notons $I_\infty=E/r\simeq1{,}67\ \mathrm A$. La première branche croît avec une pente qui diminue ; la seconde descend vers zéro et s’aplatit. Le tracé suivant est schématique :

```text
I
E/r ┤            ··············B
    │       ·····               ·
    │    A··                     ·
    │  ··                         C
    │ ·                            ···
  0 O─────────────────────────────────······················→ t
    0    τ                     t₀                         2t₀
```

| Point | Abscisse | Ordonnée |
|---|---|---|
| A | $\tau$ | $(1-e^{-1})I_\infty\simeq0{,}632I_\infty$ |
| B | $t_0$ | $(1-e^{-t_0/\tau})I_\infty$ |
| C | $t_0+\tau$ | $e^{-1}I(t_0)\simeq0{,}368I(t_0)$ |

**Les intervalles de temps de O à A et de B à C valent tous deux $L/r$.** Comme $t_0\gg\tau$, le courant est pratiquement nul à $2t_0$.

> [!METHODE]
> Autre construction graphique : la tangente initiale à la montée coupe le niveau du plateau à $\tau$. La tangente au début de la descente coupe l’axe du temps à $t_0+\tau$.

### Q14
> [!INDICATION]
> Dessiner mentalement le signal de puissance dans la résistance lorsque les deux transitoires sont très brefs.

#### Solution
La puissance dissipée est $rI^2$, toujours positive, même lors de la décharge de la bobine. Dans l’approximation demandée, sa courbe est un rectangle de hauteur $r(E/r)^2$ et de largeur $t_0$. Son aire vaut :

$$\boxed{W_J\simeq\frac{E^2t_0}{r}=\frac{20^2\times0{,}020}{12}\ \mathrm J\simeq0{,}67\ \mathrm J}$$

On peut contrôler l’approximation par un bilan : l’énergie magnétique est nulle au départ et après la décharge complète. L’énergie Joule exacte est donc aussi l’énergie fournie par la source, $\int_0^{t_0} EI(t)\,\mathrm dt$. La durée équivalente du rectangle exact est $t_0-\tau(1-e^{-t_0/\tau})$, qui tend bien vers $t_0$ relativement à la durée de l’impulsion.

### Q15
> [!INDICATION]
> Il faut une capacité thermique, donc une masse. Modéliser le fil déroulé comme un cylindre.

> [!INDICATION]
> Distinguer le diamètre qui sert à calculer la longueur d’une spire de celui qui sert à calculer la section du fil.

#### Solution
Une spire a pour longueur approximative $\pi D$ ; la longueur totale de cuivre est donc $N\pi D\simeq31{,}4\ \mathrm m$. En revanche, la section du fil se calcule avec $d=0{,}40\ \mathrm{mm}$ et vaut environ $1{,}26\times10^{-7}\ \mathrm{m^2}$. La masse est :

$$m=\rho_{\mathrm{Cu}}(N\pi D)\frac{\pi d^2}{4}\simeq0{,}0354\ \mathrm{kg}.$$

Sur une impulsion brève, estimons l’échauffement en négligeant les transferts thermiques et en comptant uniquement la capacité thermique du cuivre. Le bilan $mc_{\mathrm{Cu}}\Delta T=W_J$ donne :

$$\boxed{\Delta T\simeq0{,}050\ \mathrm K}$$

L’élévation de température est d’environ cinq centièmes de degré. Ce petit nombre concerne **une impulsion isolée** ; pour une succession de notes, la fréquence des impulsions et l’évacuation de chaleur interviennent aussi.

### Q16
> [!INDICATION]
> Compter séparément les sites aux sommets et ceux au centre des faces, avec leur fraction d’appartenance.

#### Solution
Un site de sommet est commun à huit cubes voisins ; huit sites de sommet contribuent donc pour un atome à la maille. Un site au centre d’une face est partagé par les deux cubes de part et d’autre de cette face ; les six faces contribuent pour trois atomes. Au total :

$$\boxed{Z=8/8+6/2=4\ \text{atomes par maille}}$$

Il n’y a pas, dans la maille CFC, d’atome supplémentaire au centre du cube.

### Q17
> [!INDICATION]
> Chercher une droite sur laquelle des sphères voisines sont au contact. Une arête et une diagonale de face ne jouent pas le même rôle en CFC.

#### Solution
Sur la diagonale d’une face, le centre d’un atome de face est à mi-distance des centres de deux atomes de sommet. Le contact sommet–face correspond à une distance entre centres $2r_{\mathrm{Cu}}$. La diagonale comprend deux telles distances. Géométriquement, c’est l’hypoténuse d’un triangle rectangle de côtés $a$ et $a$. On obtient :

$$\boxed{\sqrt2\,a=4r_{\mathrm{Cu}}}$$

### Q18
> [!INDICATION]
> Revenir à la définition de la masse volumique en l’appliquant à une seule maille. Dans quelle unité introduire la masse molaire pour obtenir directement le résultat en SI ?

#### Solution
La masse d’un atome est $M_{\mathrm{Cu}}/N_A$ ; celle de la maille est quatre fois plus grande. D’après Q17, $a=2\sqrt2\,r_{\mathrm{Cu}}$. Avec $r_{\mathrm{Cu}}=128\times10^{-12}\ \mathrm m$ et $M_{\mathrm{Cu}}=63{,}55\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ :

$$\boxed{\rho_{\mathrm{CFC}}=\frac{4M_{\mathrm{Cu}}}{N_Aa^3}\simeq8{,}90\times10^3\ \mathrm{kg\,m^{-3}}}$$

La valeur donnée est $8{,}96\times10^3\ \mathrm{kg\,m^{-3}}$, soit un écart relatif de l’ordre de $0{,}7\,\%$. Le rayon n’étant connu ici qu’au picomètre près et intervenant à la puissance trois, cet accord est satisfaisant.

## I.B — La « bouche » : contrôle de la pression

La chaîne d’étalonnage est la suivante : **entier de commande → hauteur d’eau → pression**. Pour choisir la commande d’une pression cible, il faudra parcourir cette chaîne dans l’autre sens.

### Q19
> [!INDICATION]
> Combien y a-t-il d’entiers de 0 à une borne donnée si les deux bornes sont incluses ? Comparer ce nombre au nombre de mots binaires disponibles.

#### Solution
Sur $b$ bits, on dispose de $2^b$ mots distincts. De 0 à 1024 **inclus**, il y a $1024-0+1=1025$ commandes. Dix bits ne permettent que 1024 mots ; onze en permettent 2048. Il faut donc **au minimum 11 bits pour représenter toute la plage littérale**.

Si le dispositif est en réalité annoncé à « 1024 niveaux », la dernière valeur codée à partir de zéro est 1023 ; dans cette autre interprétation, la réponse est **10 bits**. La seule mention de la plage ne permet pas de connaître la largeur matérielle effective du registre.

**I.B.1) Lien entre la différence de hauteur d’eau et la pression**

### Q20
> [!INDICATION]
> La pression sur chaque face exerce une poussée vers l’intérieur du volume. Quelles faces opposées subissent exactement la même pression à chaque altitude ?

#### Solution
Pour les faces verticales, à un élément de face correspond sur la face opposée un élément à la même altitude, donc à la même pression. Les forces horizontales s’annulent. La face inférieure, d’aire $\mathrm dS=\mathrm dx\,\mathrm dy$, reçoit une force verticale ascendante de norme $P(z)\mathrm dS$. La face supérieure reçoit une force descendante de norme $P(z+\mathrm dz)\mathrm dS$. Leur somme est :

$$\boxed{\mathrm d\vec F_p=[P(z)-P(z+\mathrm dz)]\,\mathrm dS\,\vec e_z}$$

### Q21
> [!INDICATION]
> Ajouter la force de volume à la force de surface de Q20. Diviser le bilan par le volume avant de prendre la limite.

#### Solution
L’axe étant ascendant, le poids du volume d’eau est dirigé suivant $-\vec e_z$. La projection de la condition d’équilibre s’écrit :

$$[P(z)-P(z+\mathrm dz)]\,\mathrm dS-\rho_{\mathrm{eau}}g\,\mathrm dS\,\mathrm dz=0.$$

Le quotient $(P(z+\mathrm dz)-P(z))/\mathrm dz$ tend vers la dérivée cherchée. Il vient :

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\rho_{\mathrm{eau}}g}$$

Le signe a un sens physique : monter dans le liquide revient à diminuer la hauteur d’eau qui pèse au-dessus de soi.

### Q22
> [!INDICATION]
> Relier les deux surfaces libres en intégrant la loi hydrostatique dans le même liquide. Quel niveau descend quand la pression de la bouche augmente ?

#### Solution
L’eau a une masse volumique constante, donc $P+\rho_{\mathrm{eau}}gz$ a la même valeur en tout point de l’eau connectée du tube. Du côté de la bouche, la pression à l’interface est $P_{\mathrm{bouche}}$, et à l’autre interface elle est $P_{\mathrm{atm}}$ si l’on néglige les gradients dans l’air et les effets capillaires différentiels. Ainsi :

$$P_{\mathrm{bouche}}+\rho_{\mathrm{eau}}g z_{\mathrm{bouche}}
=P_{\mathrm{atm}}+\rho_{\mathrm{eau}}g z_{\mathrm{atm}}.$$

Le niveau est plus bas du côté où l’air pousse le plus. Avec $\Delta h=z_{\mathrm{atm}}-z_{\mathrm{bouche}}$ :

$$\boxed{\Delta P=\rho_{\mathrm{eau}}g\Delta h}$$

> [!PIEGE]
> $\Delta h$ est déjà la différence des **deux** niveaux, et non le déplacement d’une seule interface. Il ne faut pas ajouter un facteur 2 à cette formule.

**I.B.2) Étalonnage : lien entre la commande envoyée au système de régulation de la pression dans la « bouche » du robot et la pression réelle obtenue**

### Q23
> [!INDICATION]
> Décomposer les deux facteurs de la ligne 10 : quel facteur vient de la différence de deux lectures indépendantes, et quel facteur vient de la conversion d’une tolérance en incertitude-type ?

#### Solution
Les hauteurs sont en millimètres. Le code utilise `uDh = (1/3**0.5)*2**0.5`, soit $u(\Delta h)=\sqrt{2/3}\ \mathrm{mm}$. Si les deux lectures ont la même incertitude-type $u_h$ et sont indépendantes, leurs variances s’ajoutent, même si l’on **soustrait** les hauteurs. On a donc $u(\Delta h)^2=2u_h^2$. On remonte à $u_h=1/\sqrt3\ \mathrm{mm}$.

Le formulaire associe à une tolérance symétrique de demi-largeur $p$ l’incertitude-type $p/\sqrt3$. La précision considérée est donc :

$$\boxed{p=1\ \mathrm{mm}\ \text{par lecture, soit une tolérance de }\pm1\ \mathrm{mm}}$$

Ce n’est pas une incertitude-type de $1\ \mathrm{mm}$ sur la différence de hauteur.

### Q24
> [!INDICATION]
> Repérer les variables qui sont tirées à nouveau lorsque l’indice de l’expérience simulée change.

#### Solution
Les commandes forment le tableau `x` construit une seule fois à la ligne 5. Elles entrent directement dans le calcul de pente à la ligne 27. À la ligne 23, le seul nouveau tirage porte sur `Dh[j]` avec l’écart-type `uDh`. **La simulation traite donc la commande comme exacte.** Cela ne signifie pas que le système produit une pression parfaitement reproductible ; cela décrit seulement le modèle d’incertitude du programme.

### Q25
> [!INDICATION]
> Vérifier les deux premières et la dernière abscisses du tableau. Dans les boucles, distinguer le nombre de jeux simulés et le nombre de points par jeu.

#### Solution
Le tableau donne $350,400,\ldots,750$, soit neuf valeurs séparées de 50. `range(9)` convient, mais pas le pas de 25 dans l’expression initiale. La boucle externe doit s’exécuter `N` fois et la boucle interne parcourir les `nx` indices des mesures :

```python
x = np.array([350 + 50*i for i in range(9)])  # ligne 5
# Conserver ensuite les définitions de nx, Dh, uDh, N et aMC.
for i in range(N):                            # ligne 18
    Dh_MC = []
    for j in range(nx):                       # ligne 21
        Dh_MC.append(np.random.normal(Dh[j], uDh))
    Dh_MC = np.array(Dh_MC)
    aMC.append(np.dot(x, Dh_MC) / np.dot(x, x))
```

La dernière instruction calcule une pente pour **une série entière**. Elle est donc située hors de la boucle sur `j`, mais à l’intérieur de la boucle sur `i`.

> [!METHODE]
> Pour un ajustement passant par l’origine, minimiser $\sum_j(y_j-ax_j)^2$ par rapport à $a$ donne $a=\sum_j x_jy_j/\sum_j x_j^2$. C’est ce que réalisent les deux produits scalaires de la ligne 27.

### Q26
> [!INDICATION]
> Écrire la grandeur portée en ordonnée comme le produit de la pente par la grandeur portée en abscisse.

#### Solution
La droite est contrainte à passer par l’origine, donc $\Delta h=ax$. La commande $x$ est un entier sans dimension, tandis que `Dh` est un tableau de différences de hauteurs en millimètres. **Une augmentation d’une unité de commande produit une augmentation de hauteur moyenne de $a$ millimètres.** L’unité est donc le **millimètre par unité de commande**, ou simplement le millimètre.

### Q27
> [!INDICATION]
> Arrondir d’abord l’incertitude, puis seulement la valeur centrale. Repérer le rang de la dernière décimale conservée.

#### Solution
L’écart-type issu des simulations vaut environ $0{,}00049699$. À un chiffre significatif, cela donne $0{,}0005$. La dernière décimale significative est la quatrième après la virgule. On arrondit la valeur $0{,}64753576\ldots$ à cette même décimale :

$$\boxed{a=(0{,}6475\pm0{,}0005)\ \mathrm{mm}\ \text{par unité de commande}}$$

Le signe $\pm$ désigne ici **une incertitude-type** ; le programme n’a appliqué aucun facteur d’élargissement.

### Q28
> [!INDICATION]
> Ne pas appliquer directement à une pression la pente obtenue pour une hauteur. Repérer le moment où l’on passe des mètres aux millimètres.

#### Solution
Convertissons d’abord la cible : $0{,}030\ \mathrm{bar}=3000\ \mathrm{Pa}$. La hauteur nécessaire est :

$$\Delta h=\frac{\Delta P}{\rho_{\mathrm{eau}}g}\simeq0{,}30581\ \mathrm m.$$

On utilise ensuite $305{,}81\ \mathrm{mm}$ avec la pente en millimètres par unité de commande. La valeur continue idéale est $x_*=\Delta h/a\simeq472{,}3$. Comme la pression du modèle croît linéairement avec l’entier $x$, il suffit d’arrondir au plus proche :

$$\boxed{x_{\mathrm{envoyé}}=472}$$

Cette commande est bien dans la plage **testée** de 350 à 750 : la réponse relève d’une interpolation et non d’une extrapolation.

## I.C — Synthèse du matériau servant de support à la clarinette

**I.C.1) Synthèse du méthacrylate de méthyle (MMA)**

On passe des électrons de valence aux interactions entre molécules, puis aux bilans de matière et d’enthalpie. Un schéma de Lewis ne représente pas un moment dipolaire : il faut ajouter l’information d’électronégativité pour orienter ce dernier.

### Q29
> [!INDICATION]
> Compter les électrons de valence avant de répartir doublets liants et non liants. Vérifier séparément le duet de H et l’octet des autres atomes.

#### Solution
HCN dispose de $1+4+5=10$ électrons de valence. La liaison simple HC et la liaison triple CN utilisent quatre doublets. Le dernier doublet est porté par N. L’eau possède $2\times1+6=8$ électrons de valence ; deux doublets sont engagés dans les liaisons OH, deux restent sur O :

```text
H—C≡N:          ..
                O:
               ╱ ╲
              H   H
```

**Bilan : un doublet non liant sur N, deux sur O.** Chaque hydrogène est entouré de deux électrons et les autres atomes de huit ; aucune charge formelle n’est nécessaire.

### Q30
> [!INDICATION]
> Localiser C et N dans la deuxième période de la classification. Une fois les pôles identifiés, préciser la convention de fléchage utilisée.

#### Solution
L’énoncé donne des numéros atomiques erronés : le carbone a 6 protons et l’azote 7. Dans la même période, l’azote, situé à droite du carbone, attire davantage le doublet de liaison. Pour la liaison CN considérée seule, le côté N porte l’excès partiel de charge négative.

Le **moment dipolaire physique** est orienté de la charge négative vers la charge positive. Son support est la droite CN et son sens va de N vers C :

$$\boxed{\mathrm C^{\delta+}\ \xleftarrow{\ \vec p_{\mathrm{CN}}\ }\ \mathrm N^{\delta-}}$$

> [!PIEGE]
> La flèche de polarisation à queue barrée souvent dessinée en chimie pointe vers l’atome le plus électronégatif. Elle représente le déplacement de densité électronique, avec un sens opposé à celui du vecteur moment dipolaire physique.

### Q31
> [!INDICATION]
> Placer H, C et N dans cet ordre sur une droite. Comparer les sens des deux contributions, pas seulement leurs directions.

#### Solution
La densité électronique de HC est déplacée vers C, plus électronégatif que H. Le moment physique de HC est donc dirigé de C vers H. De même, le moment de CN pointe de N vers C. Dans la molécule H–C–N, les deux flèches pointent du même côté. La somme vectorielle ne peut pas s’annuler : **HCN est polaire ; le moment moléculaire est dirigé de l’extrémité N vers l’extrémité H.**

La linéarité n’imposerait l’annulation que pour des contributions opposées qui se compensent. Ce n’est pas la situation ici.

### Q32
> [!INDICATION]
> Rechercher d’abord une interaction entre dipôles permanents, puis une interaction plus spécifique impliquant un hydrogène de l’eau et un doublet libre.

#### Solution
Les deux moments des liaisons OH ne se compensent pas dans l’eau coudée. L’eau et HCN sont donc deux molécules polaires : leurs **interactions dipôle–dipôle** favorisent la solvatation de HCN.

Par ailleurs, un hydrogène engagé dans une liaison OH de l’eau peut établir une **liaison hydrogène** avec le doublet non liant de N dans HCN. Le motif d’interaction est $\mathrm{O-H\cdots N}$. Ces deux arguments expliquent qualitativement pourquoi le mélange d’eau et de HCN est favorable, en accord avec la miscibilité en toutes proportions indiquée.

### Q33
> [!INDICATION]
> Identifier l’anion libéré en solution et distinguer le nom du solide de sa formule ionique dissoute.

#### Solution
Le solide $\mathrm{NaOH}$ est l’**hydroxyde de sodium**, couramment appelé **soude caustique**. Dissous dans l’eau, il forme des ions $\mathrm{Na^+}$ et $\mathrm{HO^-}$. La quantité d’ions hydroxyde libérée correspond à la quantité de solide dissous : on classe donc NaOH parmi les **bases fortes** en solution aqueuse.

### Q34
> [!INDICATION]
> Passer de la masse à la quantité de matière, puis de celle-ci à la concentration en ions hydroxyde. Le logarithme direct de cette concentration donne-t-il le pH ou le pOH ?

#### Solution
La quantité de NaOH introduite est $n=m/M_{\mathrm{NaOH}}=0{,}050\ \mathrm{mol}$. Il se forme autant d’ions hydroxyde. Pour un volume de solution voisin de $3{,}0\ \mathrm L$, $[\mathrm{HO^-}]\simeq0{,}0167\ \mathrm{mol\,L^{-1}}$ ; la contribution de l’autoprotolyse est négligeable devant cette valeur. Dans le modèle dilué, $\mathrm{pOH}=-\log_{10}([\mathrm{HO^-}]/c^\circ)\simeq1{,}78$.

À $25\,^\circ\mathrm C$, $pK_e=14$, donc :

$$\boxed{\mathrm{pH}=pK_e-\mathrm{pOH}\simeq12{,}22}$$

Un pH supérieur à 7 est cohérent avec la nature basique du soluté.

### Q35
> [!INDICATION]
> Pour un diacide, les deux dissociations successives n’ont pas nécessairement le même caractère. Que devient la première forme dans l’eau diluée ?

#### Solution
La première dissociation s’écrit $\mathrm{H_2SO_4}+\mathrm{H_2O}\to\mathrm{HSO_4^-}+\mathrm{H_3O^+}$. Elle est pratiquement totale dans l’eau diluée : la première acidité est forte. **La forme moléculaire $\mathrm{H_2SO_4}$ ne prédomine donc pas sur la plage représentée.** Le diagramme sert à départager l’hydrogénosulfate et le sulfate. L’absence d’un domaine de prédominance n’est pas une affirmation d’inexistence absolue de l’espèce.

### Q36
> [!INDICATION]
> Écrire la dissociation de l’hydrogénosulfate dans l’eau. Que vaut le rapport base/acide juste à la limite entre les deux domaines ?

#### Solution
La réaction est :

$$\mathrm{HSO_4^-}+\mathrm{H_2O}\rightleftharpoons\mathrm{SO_4^{2-}}+\mathrm{H_3O^+}.$$

En prenant l’activité du solvant égale à 1 :

$$K_a=a_{\mathrm{H_3O^+}}\frac{a_{\mathrm{SO_4^{2-}}}}{a_{\mathrm{HSO_4^-}}}.$$

Dans le modèle des solutions diluées, le rapport des activités est assimilé au rapport des concentrations. À la frontière de prédominance celui-ci vaut 1. En prenant le logarithme décimal négatif, on trouve :

$$\boxed{pK_a=\mathrm{pH}\ \text{à la séparation des deux domaines}}$$

Il faudrait lire cette abscisse sur la figure 14 pour donner le nombre imprimé. **Cette graduation manque dans l’extrait.** Le repère chimique usuel pour cette deuxième acidité est un $pK_a$ voisin de 2 ; il ne faut pas lui attribuer la précision d’une lecture de la figure.

### Q37
> [!INDICATION]
> Utiliser les deux enthalpies de formation fournies en fin de sujet et vérifier le sens A vers B. Distinguer ensuite la mise en température du maintien en température.

#### Solution
La cyanhydrine d’acétone A et le méthacrylamide B ont la même formule brute. La loi de Hess appliquée à leur conversion donne l’enthalpie de formation du produit **moins** celle du réactif :

$$\boxed{\Delta_rH^\circ=(-470)-(-120)=-350\ \mathrm{kJ\,mol^{-1}}}$$

Le système chimique libère de l’énergie : la réaction est **exothermique**. Une fois le milieu porté à $130\,^\circ\mathrm C$, il faut donc **évacuer la chaleur**, c’est-à-dire refroidir pendant la réaction pour maintenir la consigne. Il n’y a pas de contradiction entre un chauffage initial pour atteindre la température de travail et un refroidissement ensuite.

### Q38
> [!INDICATION]
> Suivre séparément le squelette carboné de l’amide, le groupe méthoxy de l’ester et l’azote. Utiliser la composition du sel pour fixer les coefficients entiers.

#### Solution
Le méthacrylamide, noté $B$, a pour formule $\mathrm{CH_2{=}C(CH_3)CONH_2}$. L’ester conserve le squelette insaturé et acquiert le groupe méthoxy provenant du méthanol. Pour obtenir un sulfate d’ammonium, il faut deux atomes d’azote : on fait donc intervenir deux amides et on produit deux molécules de MMA. L’acide sulfurique apporte le sulfate et les protons nécessaires. Le bilan avec les espèces neutres est :

$$\boxed{2B+2\,\mathrm{CH_3OH}+\mathrm{H_2SO_4}\longrightarrow2\,\mathrm{MMA}+(\mathrm{NH_4})_2\mathrm{SO_4}}$$

Ici $\mathrm{MMA}=\mathrm{CH_2{=}C(CH_3)COOCH_3}$. Vérification sur l’oxygène : à gauche, deux O des amides, deux des alcools et quatre de l’acide ; à droite, quatre des esters et quatre du sulfate. Il n’est pas nécessaire d’ajouter de l’eau au bilan net.

**I.C.2) Étude d’un sous-produit : le sulfate d’ammonium**

### Q39
> [!INDICATION]
> Quelles interactions peuvent stabiliser les espèces une fois séparées du cristal ? Chercher dans les données un indice quantitatif indépendant.

#### Solution
Le cristal est ionique. L’eau est polaire : ses molécules s’orientent pour stabiliser un cation par leur côté oxygène et un anion par leur côté hydrogène. Ces interactions ion–dipôle assurent une hydratation favorable de $\mathrm{NH_4^+}$ et de $\mathrm{SO_4^{2-}}$. Elles contribuent à compenser le coût de séparation des ions du réseau. Le produit de solubilité donné, $K_s=773$, est élevé et permettra de vérifier **la forte solubilité** par le calcul.

> [!PIEGE]
> « C’est un solide ionique » ne suffit pas à conclure : certains cristaux ioniques sont peu solubles. C’est la compétition entre la cohésion du cristal et la stabilisation des espèces dissoutes qui importe.

### Q40
> [!INDICATION]
> Partir d’une mole de formule solide. Quelles concentrations ioniques correspondent à une solubilité $s$ en eau initialement pure ?

> [!INDICATION]
> Dans le produit de solubilité, le coefficient d’un ion intervient aussi comme exposant de son activité.

#### Solution
La dissolution à saturation est décrite par :

$$(\mathrm{NH_4})_2\mathrm{SO_4}(s)\rightleftharpoons2\,\mathrm{NH_4^+}(aq)+\mathrm{SO_4^{2-}}(aq).$$

Pour $s$ moles de sel dissoutes par litre de solution, on obtient $[\mathrm{NH_4^+}]=2s$ et $[\mathrm{SO_4^{2-}}]=s$, en négligeant les équilibres secondaires. L’activité du solide pur est 1. Avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$ et l’approximation en concentrations :

$$K_s=\left(\frac{2s}{c^\circ}\right)^2\left(\frac{s}{c^\circ}\right)=4\left(\frac{s}{c^\circ}\right)^3.$$

On en déduit :

$$\boxed{s=c^\circ\sqrt[3]{773/4}\simeq5{,}78\ \mathrm{mol\,L^{-1}}}$$

La masse molaire de l’unité de sel vaut environ $132\ \mathrm{g\,mol^{-1}}$. La solubilité massique vaut donc :

$$\boxed{s_m=sM\simeq7{,}6\times10^2\ \mathrm{g\,L^{-1}}}$$

Il s’agit d’une masse par litre de **solution**. À des concentrations aussi élevées, l’assimilation des activités aux concentrations réduites est une approximation importante du modèle de calcul.

### Q41
> [!INDICATION]
> Reprendre le produit de solubilité en ajoutant le sulfate déjà présent à celui qu’apporte le cristal.

#### Solution
Notons $C_0$ la concentration initiale en sulfate, en prenant pour comparaison une solution sans ammonium initial. Après dissolution de $s'$ moles de sel par litre, les concentrations deviennent $2s'$ en ammonium et $C_0+s'$ en sulfate. La relation de saturation est :

$$4s'^2(C_0+s')=K_s(c^\circ)^3.$$

À solubilité égale à celle de l’eau pure, le produit ionique dépasserait la valeur de saturation. Comme ce produit est une fonction croissante de $s'$, l’égalité est atteinte pour **une plus petite quantité de solide dissoute**. C’est l’**effet d’ion commun** ; c’est la solubilité qui varie, et non la valeur de $K_s$ à température fixée.

### Q42
> [!INDICATION]
> Vérifier que l’enthalpie donnée concerne la dissolution, et non la précipitation. Examiner ensuite le signe de la dérivée dans la loi de Van’t Hoff.

#### Solution
Pour la dissolution, $\Delta_rH^\circ=+11{,}1\ \mathrm{kJ\,mol^{-1}}$ à $298\ \mathrm K$. La loi de Van’t Hoff s’écrit :

$$\frac{\mathrm d\ln K_s}{\mathrm dT}=\frac{\Delta_rH^\circ}{RT^2}.$$

Le dénominateur est positif. Dans le domaine où l’enthalpie reste positive, augmenter $T$ augmente donc $K_s$ ; la concentration compatible avec la saturation augmente aussi. Pour isoler le sel, on veut au contraire en laisser le moins possible en solution. **On refroidit le milieu pour faire cristalliser le sulfate d’ammonium, puis on sépare le solide à froid.**

### Q43
> [!INDICATION]
> Retirer un proton à l’ion ammonium pour identifier la base. Quelle constante tabulée correspond au transfert de ce proton à l’eau ?

#### Solution
La perte d’un proton par $\mathrm{NH_4^+}$ donne $\mathrm{NH_3}$, l’**ammoniac**. La réaction de l’acide du couple sur l’eau s’écrit :

$$\mathrm{NH_4^+}+\mathrm{H_2O}\rightleftharpoons\mathrm{NH_3}+\mathrm{H_3O^+}.$$

C’est la réaction de définition de $K_a$. À partir du $pK_a$ fourni, on obtient :

$$\boxed{K_a=10^{-9{,}2}\simeq6{,}3\times10^{-10}}$$

La faible valeur de cette constante est cohérente avec un acide faible. La formation d’ions oxonium explique le caractère acidifiant de l’ion ammonium.

### Q44
> [!INDICATION]
> Additionner à la réaction précédente une réaction qui fait disparaître l’ion oxonium en présence d’hydroxyde.

#### Solution
On ajoute la neutralisation $\mathrm{H_3O^+}+\mathrm{HO^-}\rightleftharpoons2\,\mathrm{H_2O}$ à la dissociation de Q43. Cette neutralisation est l’inverse de l’autoprotolyse de l’eau ; sa constante est donc $1/K_e$. Après simplification, le bilan devient :

$$\mathrm{NH_4^+}+\mathrm{HO^-}\rightleftharpoons\mathrm{NH_3}+\mathrm{H_2O}.$$

Les constantes d’équilibre se multiplient lors de l’addition des réactions :

$$\boxed{K=\frac{10^{-9{,}2}}{10^{-14}}\simeq6{,}3\times10^4}$$

La transformation est **très favorisée, ou quasi totale**, dans les conditions usuelles. C’est un résultat d’équilibre et non une indication de rapidité.

**I.C.3) Cinétique de la polymérisation du PMMA**

### Q45
> [!INDICATION]
> L’ordre donne la puissance à laquelle la concentration apparaît. Déduire l’unité de la constante de l’homogénéité de la loi.

#### Solution
Avec un seul réactif explicitement pris en compte, un modèle d’ordre 1 signifie que doubler la concentration en monomère, toutes choses égales par ailleurs, double la vitesse. La loi est :

$$\boxed{v_p=k[\mathrm{MMA}]}$$

Si $v_p$ s’exprime en $\mathrm{mol\,L^{-1}\,s^{-1}}$ et la concentration en $\mathrm{mol\,L^{-1}}$, le quotient est en $\mathrm{s^{-1}}$. La constante a donc pour dimension l’inverse d’un temps.

### Q46
> [!INDICATION]
> Traduire une vitesse de disparition positive en dérivée de concentration, puis séparer les variables.

#### Solution
Posons $C(t)=[\mathrm{MMA}](t)$. Avec le coefficient stœchiométrique demandé, $v_p=-\mathrm dC/\mathrm dt$. La combinaison avec Q45 donne $\mathrm dC/\mathrm dt=-kC$. À température fixée, $k$ est constant. L’intégration de $\mathrm dC/C=-k\,\mathrm dt$ entre l’état initial et la date $t$ donne $\ln(C(t)/C_0)=-kt$, soit :

$$\boxed{[\mathrm{MMA}](t)=[\mathrm{MMA}]_0e^{-kt}}$$

Le signe négatif est nécessaire : le monomère est consommé, et non produit.

### Q47
> [!INDICATION]
> Traduire « demi-réaction » en une condition sur la concentration restante du monomère.

#### Solution
Dans ce modèle où le monomère tend à être entièrement consommé, la demi-réaction correspond à $C(t_{1/2})=C_0/2$. En divisant la loi de Q46 par $C_0$, on obtient $e^{-kt_{1/2}}=1/2$. On prend le logarithme :

$$\boxed{t_{1/2}=\frac{\ln 2}{k}}$$

> [!METHODE]
> À température fixée, ce temps ne dépend pas de la concentration initiale. Des divisions successives par deux en des durées identiques sont une signature de la cinétique d’ordre 1.

### Q48
> [!INDICATION]
> Écrire deux fois la loi d’Arrhénius et former un rapport. Préciser à quelle condition le rapport des vitesses est celui des constantes de vitesse.

> [!INDICATION]
> Distinguer le facteur multiplicatif de la variation relative. Les températures qui interviennent sous l’exponentielle sont absolues.

#### Solution
La loi d’Arrhénius est $k(T)=A e^{-E_a/(RT)}$. On suppose $A$ et $E_a$ constants sur l’intervalle. Pour isoler l’effet de la température, on compare les vitesses à la **même concentration en MMA**, par exemple les deux vitesses initiales pour des préparations identiques. Alors :

$$\frac{v_{p,2}}{v_{p,1}}=\exp\left[\frac{E_a}{R}\left(\frac1{T_1}-\frac1{T_2}\right)\right].$$

Avec $R\simeq8{,}314\ \mathrm{J\,mol^{-1}\,K^{-1}}$, on prend $E_a=162\,000\ \mathrm{J\,mol^{-1}}$ et les températures $323{,}15$ et $328{,}15\ \mathrm K$. L’exposant vaut environ $0{,}919$, donc le rapport vaut environ $2{,}51$. La variation demandée est :

$$\boxed{\frac{\Delta v_p}{v_{p,1}}\simeq2{,}51-1=1{,}51,\quad\text{soit }+151\,\%}$$

> [!PIEGE]
> Même si l’écart de température n’est que de $5\ \mathrm K$, l’exposant n’est pas petit devant 1. Linéariser l’exponentielle fausserait sensiblement le résultat.

## Partie II — Cavités résonantes

## II.A — Cavité résonante électromagnétique

L’équation de propagation est une condition **locale** valable dans le vide. Les parois ajoutent des conditions **aux limites**. Satisfaire la première ne suffit pas à satisfaire les secondes : cette distinction explique le passage d’une onde progressive à des modes stationnaires.

### Q49
> [!INDICATION]
> Classer les quatre lois en deux équations de divergence et deux équations de rotationnel. Supprimer ensuite seulement les termes de source effectivement absents de la cavité.

#### Solution
Dans la forme locale en unités SI, $\rho$ est la densité volumique de charge et $\vec j$ la densité de courant électrique. Dans le vide de la cavité, on pose $\rho=0$ et $\vec j=\vec0$ :

| Loi | Équation générale | Dans la cavité |
|---|---|---|
| Maxwell–Gauss | $\nabla\cdot\vec E=\rho/\varepsilon_0$ | $\nabla\cdot\vec E=0$ |
| Maxwell–Thomson | $\nabla\cdot\vec B=0$ | $\nabla\cdot\vec B=0$ |
| Maxwell–Faraday | $\nabla\times\vec E=-\partial_t\vec B$ | $\nabla\times\vec E=-\partial_t\vec B$ |
| Maxwell–Ampère | $\nabla\times\vec B=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E$ | $\nabla\times\vec B=\mu_0\varepsilon_0\partial_t\vec E$ |

> [!PIEGE]
> L’absence de courants électriques de matière n’annule pas le terme en $\partial_t\vec E$. C’est précisément ce terme qui permet de décrire la propagation dans le vide.

### Q50
> [!INDICATION]
> Partir de la loi qui contient le rotationnel de $\vec E$. Appliquer un opérateur qui permette ensuite de remplacer le champ magnétique par une dérivée du champ électrique.

#### Solution
Prenons le rotationnel de Maxwell–Faraday. Les dérivées spatiales et temporelles commutent pour les champs considérés. En utilisant Maxwell–Ampère sans courant, on obtient :

$$\nabla\times(\nabla\times\vec E)=-\partial_t(\nabla\times\vec B)=-\mu_0\varepsilon_0\,\partial_t^2\vec E.$$

Or le double rotationnel est $\nabla(\nabla\cdot\vec E)-\Delta\vec E$. Le premier terme est nul d’après Maxwell–Gauss sans charge. En identifiant les deux expressions, on trouve **l’équation d’onde de d’Alembert** :

$$\boxed{\Delta\vec E-\mu_0\varepsilon_0\,\partial_t^2\vec E=\vec0}$$

Le coefficient devant la dérivée temporelle est l’inverse du carré d’une célérité.

### Q51
> [!INDICATION]
> Examiner tour à tour les surfaces de phase identique, le déplacement de ces surfaces, le contenu en fréquences et la direction du champ.

#### Solution
La phase est $\omega t-kx$. Cela permet de justifier les quatre qualificatifs suivants :

1. **Plane** : à un instant donné, toute la surface $x=\mathrm{constante}$ possède la même phase ; ce sont des plans perpendiculaires à $Ox$.
2. **Progressive** : en suivant une phase fixée, $x$ augmente à la vitesse $\omega/k$ ; la propagation se fait vers $+x$.
3. **Harmonique** ou monochromatique : à $x$ fixé, le champ oscille sinusoïdalement à une seule pulsation $\omega$.
4. **Polarisée rectilignement** : le vecteur champ électrique conserve la direction $\vec e_y$, même si sa composante algébrique change de signe. Cette polarisation est transverse à la direction $\vec e_x$.

### Q52
> [!INDICATION]
> Calculer les deux dérivées secondes du cosinus, puis réinjecter dans l’équation d’onde en gardant la solution non nulle.

#### Solution
Le champ dépend de l’espace seulement par $x$, donc $\Delta\vec E=\partial_x^2\vec E=-k^2\vec E$. De même, $\partial_t^2\vec E=-\omega^2\vec E$. L’équation de d’Alembert s’écrit alors $(-k^2+\mu_0\varepsilon_0\omega^2)\vec E=\vec0$. Puisque le champ n’est pas identiquement nul, le facteur scalaire doit être nul. Avec les conventions positives pour $k$ et $\omega$ :

$$\boxed{k=\frac{\omega}{c},\qquad c=\frac1{\sqrt{\mu_0\varepsilon_0}}}$$

La vitesse de déplacement de la phase, trouvée en Q51, vaut donc $c$.

### Q53
> [!INDICATION]
> Projeter la relation de passage sur $\vec e_y$. Le terme de charge surfacique a-t-il une composante dans cette direction ?

> [!INDICATION]
> La condition en une paroi doit être satisfaite à **tout** instant. Il suffit d’examiner la première paroi pour tester l’onde proposée.

#### Solution
Aux deux parois, la normale est portée par $Ox$. Le saut de champ permis par la relation de passage n’a donc pas de composante suivant $y$. Or dans le conducteur parfait le champ est nul ; il faut donc que le champ tangent du côté du vide soit nul en $x=0$ et en $x=L$.

Pour une seule onde progressive de la forme II.2, la condition en $x=0$ est $E_0\cos(\omega t)=0$ à tout instant. À $t=0$, elle donne directement $\boxed{E_0=0}$. Il n’existe pas de solution **non nulle de cette forme seule** ; cela n’interdit pas une superposition d’une onde incidente et d’une onde réfléchie.

### Q54
> [!INDICATION]
> Comparer une phase qui se déplace à une amplitude d’oscillation qui dépend du lieu. Les zéros spatiaux de l’expression II.3 se déplacent-ils ?

#### Solution
Dans $2E_0\sin(\omega t)\sin(kx)$, l’amplitude d’oscillation en chaque point est fixée par $\sin(kx)$. En tout point où ce sinus s’annule, le champ reste constamment nul : le nœud ne se déplace pas. **L’onde est stationnaire.** On peut d’ailleurs retrouver cette forme en soustrayant deux cosinus progressifs de phases $\omega t-kx$ et $\omega t+kx$.

### Q55
> [!INDICATION]
> Substituer l’abscisse de la paroi dans le facteur spatial avant de se préoccuper du facteur temporel.

#### Solution
Au bord gauche, le facteur spatial vaut $\sin(0)=0$. Ainsi :

$$\boxed{\vec E(0,t)=\vec0\quad\text{pour tout }t}$$

Le champ du vide a donc la même composante tangentielle nulle que celui du conducteur. Ici le champ est purement tangentiel, si bien que sa composante normale est également nulle de part et d’autre. La première paroi est un nœud, sans avoir à choisir de valeur particulière pour $k$.

### Q56
> [!INDICATION]
> Appliquer à la seconde paroi la condition trouvée à la première. Le facteur temporel peut-il garantir à lui seul cette condition à tout instant ?

#### Solution
En $x=L$, il faut $2E_0\sin(\omega t)\sin(kL)=0$ pour tout $t$. L’amplitude est non nulle et l’on cherche un champ oscillant. Il faut donc $\sin(kL)=0$, soit $kL=n\pi$. Le choix $n=0$ annulerait le champ partout ; on retient les entiers $n$ strictement positifs pour $k>0$. Ainsi :

$$\boxed{k_n=\frac{n\pi}{L},\qquad \omega_n=ck_n=\frac{n\pi c}{L}}$$

En remplaçant $k_n$ par $2\pi/\lambda_n$, on obtient :

$$\boxed{L=n\frac{\lambda_n}{2}}$$

> [!METHODE]
> Deux nœuds consécutifs d’une onde sinusoïdale stationnaire sont séparés d’une demi-longueur d’onde. Le rang $n$ compte les demi-ondes logées entre les deux parois.

## II.B — Résonance d’un tube acoustique ouvert à ses deux extrémités

L’analogie porte ici sur les conditions aux limites : une extrémité ouverte impose approximativement un nœud de **variation de pression**. Cela ne signifie pas que la pression absolue y est nulle.

### Q57
> [!INDICATION]
> Utiliser la quantification donnée et la relation entre fréquence, longueur d’onde et célérité. Quelle célérité faut-il prendre dans cette partie ?

#### Solution
Le tube ouvert–ouvert contient $n$ demi-longueurs d’onde, d’où $\lambda_n=2L/n$. La fréquence est le nombre de périodes par seconde et la célérité est la distance $\lambda_n$ parcourue en une période : $f_n=c_{\mathrm{son}}/\lambda_n$. On obtient :

$$\boxed{f_n=n\frac{c_{\mathrm{son}}}{2L},\qquad n=1,2,\ldots}$$

Les fréquences permises sont les multiples entiers du fondamental. La célérité est désormais celle du **son dans l’air**, non celle d’une onde électromagnétique dans le vide.

### Q58
> [!INDICATION]
> Sélectionner le rang fondamental, puis convertir la longueur du tube dans l’unité compatible avec la célérité donnée.

#### Solution
Pour $n=1$, le fondamental a une longueur d’onde égale à $2L=1{,}40\ \mathrm m$. Avec la célérité $346\ \mathrm{m\,s^{-1}}$ à la température demandée :

$$\boxed{f_1=\frac{c_{\mathrm{son}}}{2L}\simeq247\ \mathrm{Hz}}$$

Ce calcul est celui du modèle géométrique du sujet ; il ne fait pas intervenir de correction de longueur aux extrémités de la flûte.

### Q59
> [!INDICATION]
> Comparer la fréquence à celle des notes voisines. À défaut de table lisible, partir du diapason usuel et utiliser le rapport de fréquences d’un demi-ton tempéré.

#### Solution
Dans la convention française usuelle, la3 vaut $440\ \mathrm{Hz}$. Une octave, soit douze demi-tons, multiplie la fréquence par 2. Le rapport par demi-ton est donc $2^{1/12}$. Le si de l’octave située sous le la3, c’est-à-dire le si2, est dix demi-tons sous ce la. Sa fréquence vaut $440\times2^{-10/12}\ \mathrm{Hz}\simeq246{,}94\ \mathrm{Hz}$.

**La note cherchée est le si2** (B3 dans la notation scientifique qui appelle A4 le la à 440 Hz). L’identification est ainsi possible sans prétendre lire les entrées de la figure 20.

**II.B.1) Trous « anti-résonance parasite »**

### Q60
> [!INDICATION]
> Il s’agit du tube qui **entoure** l’instrument. Utiliser le modèle de la sous-partie et convertir la bande des notes problématiques en une plage de longueurs.

#### Solution
On suppose que le fondamental de la colonne d’air du tube extérieur est proche des fréquences perturbées. Dans la gamme tempérée référencée au la3, on calcule chaque fréquence par le nombre de demi-tons qui la sépare de ce la. L’inversion de la loi ouvert–ouvert donne $L=c_{\mathrm{son}}/(2f)$.

| Note | Écart au la3 | Fréquence calculée | Longueur équivalente |
|---|---:|---:|---:|
| ré♯3 | $-6$ demi-tons | $311\ \mathrm{Hz}$ | $0{,}556\ \mathrm m$ |
| mi3 | $-5$ demi-tons | $330\ \mathrm{Hz}$ | $0{,}525\ \mathrm m$ |
| fa3 | $-4$ demi-tons | $349\ \mathrm{Hz}$ | $0{,}496\ \mathrm m$ |

Le mi3 est au milieu de la bande. Une estimation raisonnable est donc $\boxed{L_{\mathrm{tube}}\approx0{,}52\ \mathrm m}$, à quelques centimètres près dans cette estimation. On ne cherche pas une longueur satisfaisant trois égalités exactes : un même tube n’a qu’un seul fondamental, et une résonance peut perturber des notes voisines de celui-ci.

## II.C — Son produit par une clarinette

On change maintenant d’objet : c’est **la clarinette** et non le tube extérieur qui est éprouvée par le modèle. Le calcul utile consiste à faire une prédiction et à la comparer à une donnée indépendante.

### Q61
> [!INDICATION]
> Identifier sur un spectre la fréquence qui fixe la hauteur de la note. Une raie intense peut correspondre à un harmonique de rang supérieur.

> [!INDICATION]
> Une fois le fondamental identifié, inverser la relation II.4. Ne pas utiliser comme entrée la longueur réelle : elle doit rester disponible pour le test de Q62.

#### Solution
Appelons $f_{\mathrm{sp}}$ la fréquence fondamentale du son. Sur la figure originale, il faudrait lire l’abscisse de la raie fondamentale et vérifier sa cohérence avec les fréquences des harmoniques visibles. Le fondamental n’est pas défini comme la raie d’amplitude maximale. Dans le modèle ouvert–ouvert, l’estimation recherchée serait :

$$\boxed{L_{\mathrm{ouvert}}=\frac{346\ \mathrm{m\,s^{-1}}}{2f_{\mathrm{sp}}}}$$

Autrement dit, on divise 173 par la valeur de $f_{\mathrm{sp}}$ en hertz pour obtenir une longueur en mètres. **Aucune abscisse de raie n’est lisible dans la figure 19 extraite.** La relation d’inversion est donc déterminée, mais pas son application numérique indépendante à partir du spectre.

### Q62
> [!INDICATION]
> Faire le test également dans le sens direct : quelle fréquence le modèle essayé exigerait-il pour la longueur géométrique connue ? Réfléchir ensuite au rôle de l’anche.

#### Solution
Pour un tube ouvert aux deux bouts de longueur $0{,}588\ \mathrm m$, le fondamental devrait être :

$$f_{1,\mathrm{oo}}=\frac{346}{2\times0{,}588}\ \mathrm{Hz}\simeq294\ \mathrm{Hz}.$$

Le test expérimental consiste à comparer **le fondamental**, et pas n’importe quelle raie du spectre, à cette valeur. Une fréquence nettement différente exclut le modèle.

Du côté du pavillon, une variation de pression proche de zéro est un bon modèle d’extrémité ouverte. Du côté de l’anche, l’air ne débouche pas librement dans l’atmosphère : l’extrémité se rapproche d’une fermeture et présente plutôt un ventre de pression. La distance entre un ventre et le nœud voisin est un quart de longueur d’onde. Le modèle fermé–ouvert conduit donc à $f_{1,\mathrm{fo}}=c_{\mathrm{son}}/(4L)\simeq147\ \mathrm{Hz}$. Si le fondamental expérimental est de cet ordre, Q61 rend environ $1{,}18\ \mathrm m$, au lieu de $0{,}588\ \mathrm m$.

**Le modèle ouvert–ouvert n’est donc pas le modèle physique approprié à la clarinette tous trous bouchés ; on lui préfère le modèle fermé–ouvert.** Le facteur deux est expliqué par les conditions aux limites. La valeur de $147\ \mathrm{Hz}$ ci-dessus est une prédiction, pas une mesure que l’on pourrait extraire du texte fourni.

## Bilan

- **Isoler avant de calculer.** Pour le doigt, le cylindre révèle la tension du câble, puis le piston révèle la poussée nécessaire. Pour une maille de cuivre, le même réflexe consiste à compter seulement la masse qui appartient au volume choisi.
- **Tester une approximation avec un rapport sans dimension.** Comparer $L/r$ à $t_0$ justifie le modèle de courant en créneau. Comparer une énergie d’activation multipliée par une différence de températures inverses à $R$ permet au contraire de voir pourquoi une linéarisation d’Arrhénius serait mauvaise.
- **Garder l’unité de la grandeur mesurée.** La pente d’étalonnage porte sur une hauteur en millimètres. L’équation hydrostatique en SI demande des mètres. L’arrondi à un code entier n’intervient qu’après ces conversions.
- **Écrire la réaction associée à chaque constante.** Cette précaution fixe le sens de variation de $K_s$, l’exposant de la concentration en ammonium et le quotient $K_a/K_e$.
- **Ne pas confondre prédiction et observation.** Les conditions aux limites donnent une série de fréquences possibles. Une fréquence observée sur un spectre peut valider ou invalider le modèle, à condition de n’avoir pas été elle-même calculée en supposant ce modèle vrai.
