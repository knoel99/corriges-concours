# Centrale-Supélec MP — Physique-chimie 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un ruban adhésif fournit ici quatre problèmes indépendants, à traiter en quatre heures, calculatrice autorisée.

- **Pelage (Q1–Q17).** Passer d’un potentiel moléculaire à une énergie de surface, puis d’un bilan de travail à un modèle masse-ressort avec frottement. La difficulté se concentre sur la fin du glissement : une solution correcte d’une équation différentielle peut cesser de décrire le mouvement.
- **Préparation du support (Q18–Q28).** Choisir un acide par oxydoréduction puis optimiser une conversion en phase gazeuse. Les données nécessaires sont dans les tables ; la précaution essentielle est de préciser ce qu’on maintient fixé quand on perturbe l’équilibre.
- **Biréfringence (Q29–Q49).** Relier trois descriptions d’un même retard : différence de marche, déphasage du champ électrique, positions de raies sur un spectre. La lecture critique des observations de l’annexe demande plus de temps que la propagation de l’onde.
- **Carbone (Q50–Q60).** Exploiter un diagramme d’état, compter des atomes en propre et relier les distances aux liaisons.

Pour gérer les quatre heures, on peut réserver environ une heure au pelage, quarante minutes à la chimie, une heure vingt à l’optique et quarante minutes au carbone, ce qui laisse vingt minutes de lecture et de vérification. Ne pas sacrifier les questions de cristallographie ou de Lewis à une difficulté de lecture graphique en I.B. Les numéros d’origine figurent dans les solutions.

## Partie I — Pelage d’un ruban adhésif collé sur un substrat plan

**I.A — Principe de l’essai de pelage.** L’énergie de séparation se calcule par unité d’aire. Pour la relier à une force, il faut connaître le déplacement du **point d’application** de cette force, qui n’est pas le front de pelage.

### Q1
> [!INDICATION]
> Comparer une interaction entre molécules à la liaison qui maintient ensemble les deux atomes d’une molécule de dihydrogène.

#### Solution

**I.A.1)** Une liaison covalente résulte de la mise en commun d’électrons entre deux atomes. **L’énergie nécessaire pour rompre une liaison covalente est, en général, nettement supérieure** à l’énergie d’une interaction de van der Waals entre deux molécules. Cette comparaison s’entend *par liaison* : sur une surface macroscopique, un très grand nombre d’interactions faibles peuvent contribuer à l’adhésion.

### Q2
> [!INDICATION]
> Le signe qui distingue attraction et répulsion est celui de la force radiale. Comment la déduire d’une énergie potentielle ?

#### Solution

**I.A.2) a)** Orientons $\vec u_r$ vers l’extérieur, à partir de l’une des molécules. Dans un potentiel central la force sur l’autre est $-(\mathrm dE_{LJ}/\mathrm dr)\vec u_r$. Pour les deux termes :
$$\begin{aligned}
F_{r,12}&=+12\alpha/r^{13},\\
F_{r,6}&=-6\beta/r^7.
\end{aligned}$$
Le premier terme tend à écarter les molécules : **répulsion à très courte distance**. Le second les rapproche : **attraction**, dominante à grande distance.

> [!PIEGE]
> Ce n’est pas le signe du potentiel en soi qui indique le sens de la force : on pourrait ajouter une constante au potentiel sans changer la force.

### Q3
> [!INDICATION]
> Étudier les deux limites, chercher le zéro puis l’extremum. Pour l’énergie de dissociation, choisir les états initial et final de la paire.

#### Solution

**I.A.2) b)** Lorsque $r$ tend vers zéro, le terme en $r^{-12}$ l’emporte et l’énergie tend vers $+\infty$. Au contraire, à grande distance l’énergie approche zéro par valeurs négatives. En factorisant le potentiel, on trouve son zéro fini $r_z=(\alpha/\beta)^{1/6}$. En annulant la force calculée à la question précédente, on trouve le minimum à $r_m=(2\alpha/\beta)^{1/6}>r_z$.

Pour tracer : partir d’une branche presque verticale descendante, traverser l’axe en $r_z$, placer le fond à $r_m$, puis remonter vers l’asymptote horizontale sans plus la couper. La paire au fond a pour énergie $-\beta^2/(4\alpha)$ ; séparée à l’infini, elle a pour énergie zéro. La flèche verticale du fond vers cette asymptote a pour hauteur
$$\boxed{D=E_{LJ}(\infty)-E_{LJ}(r_m)=\frac{\beta^2}{4\alpha}}.$$
Il s’agit d’une énergie positive à fournir.

### Q4
> [!INDICATION]
> Imaginer que l’on double la largeur du ruban sans rien changer à l’état des surfaces. Qu’est-ce qui double à l’échelle moléculaire ?

#### Solution

**I.A.2) c)** Les molécules qui comptent sont celles des couches superficielles, en regard à courte distance. À l’échelle macroscopique, une interface homogène a un nombre moyen de contacts par unité d’aire. Séparer deux fois plus d’aire revient à rompre deux fois plus de contacts de même énergie moyenne. En négligeant les bords, **le travail est proportionnel à $A$**. Le coefficient $\gamma=W_{\rm adh}/A$ a la dimension d’une énergie surfacique, équivalente à celle d’une force par unité de longueur.

### Q5
> [!INDICATION]
> Décomposer le déplacement de l’extrémité tirée en une translation du front et une variation du vecteur allant du front à l’extrémité.
>
> [!INDICATION]
> L’inextensibilité fixe la variation de la *longueur* de ce vecteur ; la constance de l’angle fixe la variation de sa *direction*.

#### Solution

**I.A.3) a)** Appelons $\vec t$ le vecteur unitaire dirigé du front $L$ vers l’extrémité $I$. Lorsque le front avance de $\mathrm dx_L$, cette même longueur de bande passe de la partie collée à la partie libre. La longueur $LI$ croît donc de $\mathrm dx_L$, même si la projection horizontale de $LI$ ne croît pas de cette quantité. La relation de position est
$$\overrightarrow{OI}=x_L\vec u_x+LI\,\vec t.$$
Comme $\vec t$ ne tourne pas, sa différentiation donne $\mathrm d\vec\ell_I=(\vec u_x+\vec t)\mathrm dx_L$. Avec l’angle du brin par rapport au support du côté déjà décollé, la composante horizontale de $\vec t$ vaut $-\cos\theta$. Par suite,
$$\boxed{\mathrm d\vec\ell_I=\left[(1-\cos\theta)\vec u_x+\sin\theta\,\vec u_y\right]\mathrm dx_L}.$$
Le travail est le produit scalaire de ce déplacement par $F_p\vec t$ :
$$\boxed{\delta W_p=F_p(1-\cos\theta)\,\mathrm dx_L}.$$

> [!METHODE]
> En cas de doute sur une figure d’angle, garder le facteur $1+\vec t\cdot\vec u_x$ jusqu’à la dernière ligne. Un changement de convention ne peut pas changer le travail prédit.

### Q6
> [!INDICATION]
> Égaler le travail reçu au coût énergétique de la bande élémentaire de surface libérée.

#### Solution

**I.A.3) b)** À vitesse négligeable, il n’y a pas d’accroissement d’énergie cinétique ; le modèle n’inclut ici ni extension élastique ni autre coût que celui de la séparation. La surface libérée est un rectangle de largeur $b$ et de longueur $\mathrm dx_L$. Il vient
$$F_p(1-\cos\theta)\,\mathrm dx_L=\gamma b\,\mathrm dx_L.$$
Ainsi
$$\boxed{F_p=\frac{\gamma b}{1-\cos\theta}}.$$
Si l’on utilise à la place l’angle $\theta_+$ de $\vec t$ avec $+\vec u_x$, l’expression strictement équivalente est $\gamma b/(1+\cos\theta_+)$. Le numérateur $\gamma b$ est bien en newtons.

> [!METHODE]
> Tester le signe avec une bande complètement repliée sur la partie encore collée : le front avance et la partie libre s’allonge dans le même sens. L’extrémité avance alors deux fois plus que le front.

### Q7
> [!INDICATION]
> Dans quel référentiel la hauteur et l’abscisse de l’axe du cylindre sont-elles toutes deux constantes ? Y placer une droite tangente d’inclinaison fixée.

#### Solution

**I.A.4) a)** Dans le laboratoire, un brin d’orientation fixée tangent au cylindre de rayon constant occupe une droite fixe. Le plan sur lequel glisse le support reste également fixe comme plan géométrique. Leur intersection, le front, ne se déplace donc pas dans le laboratoire. En revanche, des points matériels du support défilent sous ce front à la vitesse $\vec V_0$. La vitesse du front par rapport au support est $-\vec V_0$, vers $+x$ :
$$\boxed{x_L(t)=x_L(0)+\|\vec V_0\|t}.$$

### Q8
> [!INDICATION]
> Faire un bilan de longueur sur le brin entre le front et le cylindre. Comparer les débits de bande à ses deux extrémités.

#### Solution

**I.A.4) b)** Tant que l’angle est constant, la distance entre point de tangence et front est constante : le brin libre n’accumule pas de longueur. En un temps $\mathrm dt$, le front libère $\|\vec V_0\|\mathrm dt$ de ruban. Le cylindre, sans glissement relatif de la bande, en absorbe $r_0|\Omega|\mathrm dt$. L’inextensibilité impose l’égalité :
$$\boxed{|\Omega|=\|\vec V_0\|/r_0}.$$
Il faut bien sûr tourner dans le sens qui **enroule** le ruban. Si l’épaisseur déjà bobinée cessait d’être négligeable, c’est le rayon instantané d’enroulement qu’il faudrait employer.

### Q9
> [!INDICATION]
> Examiner la direction de la traction et la relation entre force et énergie surfacique pour l’orientation proposée.

#### Solution

**I.A.4) c)** Le brin est vertical, position facile à repérer par rapport au front ; la traction est normale au support. Le facteur géométrique vaut alors un :
$$\boxed{\gamma=F_p/b\quad\text{à }90^\circ}.$$
Ce choix facilite donc l’interprétation de l’essai. Il ne rend pas l’angle constant par lui-même : cette constance dépend encore de la synchronisation étudiée en Q8.

**I.B — Modélisation du comportement dynamique du ruban au cours de l’essai.** Le ressort stocke de l’énergie pendant l’adhérence. Une fois le seuil franchi, le frottement change de loi ; on doit contrôler à quel moment la nouvelle loi cesse d’être applicable.

### Q10
> [!INDICATION]
> Utiliser la relation entre deux référentiels en translation uniforme, et non le mouvement du ruban par rapport au support.

#### Solution

**I.B.1)** Le laboratoire est considéré comme galiléen sur la durée et à l’échelle de l’essai. Le support n’a par rapport à lui ni rotation ni accélération : sa vitesse de translation est constante. **Son référentiel est donc également galiléen** à cette approximation. Il n’y aura pas de force d’inertie d’entraînement à introduire.

### Q11
> [!INDICATION]
> Écrire séparément les abscisses des deux extrémités du ressort. La donnée à $t=0$ fixe la constante de position du point entraîné.

#### Solution

**I.B.2)** Le front est à $x_L(0)=0$, le point entraîné $I$ à $x_I(0)=\ell_0$. Dans le repère du support, $I$ se déplace à la vitesse constante $+V_p\vec u_x$. Ainsi $x_I(t)=\ell_0+V_pt$. Dans la configuration de la figure 3, $\ell=x_I-x_L$, donc
$$\boxed{\ell(t)=\ell_0+V_pt-x_L(t)}.$$
C’est l’allongement $V_pt-x_L$, non la longueur $\ell$, qui entre dans la loi de Hooke.

### Q12
> [!INDICATION]
> Tester d’abord l’hypothèse d’immobilité. Quel frottement serait nécessaire pour la réaliser ? Est-il admissible à l’instant initial et juste après ?

#### Solution

**I.B.3)** À l’instant initial, la vitesse de la masse est nulle et le ressort à sa longueur à vide. Une force de frottement nulle suffit pour maintenir le repos. Si $x_L$ reste nul, le ressort tire ensuite la masse vers la droite avec la force $kV_pt$. Le support peut équilibrer exactement cette force tant que sa valeur n’a pas atteint $F_p$. Puisque la traction part continûment de zéro, il y a bien un intervalle initial non vide de **stick**. Sa fin est définie par $kV_pt_0=F_p$, soit
$$\boxed{t_0=\frac{F_p}{kV_p}}.$$

### Q13
> [!INDICATION]
> Projeter la loi de Newton dans la direction du mouvement en prenant cette fois la loi de frottement de glissement.

#### Solution

**I.B.4)** Au départ du slip, le ressort exerce encore $F_p$ vers la droite, alors que le frottement ne vaut plus que $(1-\varepsilon)F_p$ vers la gauche. L’accélération initiale est donc positive. Tant que la vitesse est positive, le bilan s’écrit
$$m\ddot x_L=k(V_pt-x_L)-(1-\varepsilon)F_p.$$
Le terme restaurateur $-kx_L$ donne
$$\boxed{\omega_0^2=k/m}.$$
Le second membre dépend explicitement du temps à cause de l’entraînement du point $I$.

> [!PIEGE]
> En adhérence, le frottement s’ajuste ; en glissement, sa norme est imposée. Utiliser la même valeur constante dans les deux phases ferait disparaître le mécanisme de déclenchement.

### Q14
> [!INDICATION]
> Déplacer l’origine des temps dans le terme d’entraînement avant d’identifier la solution particulière.
>
> [!INDICATION]
> À la transition, la force peut changer brutalement, mais il n’y a pas d’impulsion. Quelles grandeurs mécaniques sont continues ?

#### Solution

**I.B.5)** Notons $d=F_p/k$ l’allongement au seuil et $h=\varepsilon d$ la chute de force entre les deux lois de frottement, exprimée en longueur. On a $V_pt_0=d$. Avec $t'=t-t_0$, l’équation devient
$$\ddot x_L+\omega_0^2x_L=\omega_0^2(V_pt'+h).$$
Une solution particulière est $V_pt'+h$, ce qui fixe $C_3$. La position au début du slip est encore zéro : $C_1+C_3=0$. La vitesse initiale est elle aussi nulle : $\omega_0C_2+V_p=0$. On a donc **$C_1=-h$, $C_2=-V_p/\omega_0$, $C_3=h$**, d’où
$$x_L(t')=h(1-\cos\omega_0t')+V_p\left(t'-\frac{\sin\omega_0t'}{\omega_0}\right).$$
Les trois constantes ont bien la dimension d’une longueur.

### Q15
> [!INDICATION]
> Lire l’abscisse du portrait : ce n’est pas $x_L$. Calculer l’allongement et la vitesse à la transition.
>
> [!INDICATION]
> Pour poser une flèche, chercher le signe des deux dérivées au départ et situer le centre du portrait.

#### Solution

**I.B.6) a)** L’origine de $t'$ est la fin du stick : l’allongement vaut $d=1{,}0\,\mathrm{mm}$, la vitesse zéro. Le point initial est donc le même sur les deux figures. Posons $s=\ell-\ell_0$, $s_c=d-h$, $u=\omega_0t'$ et $B=V_p/\omega_0$. En utilisant $s=d+V_pt'-x_L$, on trouve
$$\begin{aligned}
s-s_c&=h\cos u+B\sin u,\\
(v_L-V_p)/\omega_0&=h\sin u-B\cos u.
\end{aligned}$$
La somme des carrés vaut $h^2+B^2$ ; il s’agit d’une ellipse dans les axes gradués en longueur et vitesse. On a $\dot s=V_p-v_L$ et $\dot v_L=\omega_0^2(s-s_c)$. À l’instant initial ces dérivées sont positives. **Partir de $(1{,}0\,\mathrm{mm},0)$ vers la droite en montant**, en sens trigonométrique autour de $(s_c,V_p)$.

### Q16
> [!INDICATION]
> Sur le portrait, chercher le prochain point où un retour à l’adhérence est envisageable. Sur le graphe de position, quel est le signe distinctif du même instant ?
>
> [!INDICATION]
> Si une intersection paraît tangente à l’échelle du dessin, utiliser la symétrie de l’ellipse ou résoudre l’équation d’intersection. Vérifier ensuite le seuil statique.

#### Solution

**I.B.6) b)** La solution tracée est celle du glissement **vers la droite**. Sur chaque portrait, l’axe $v_L=0$ coupe l’ellipse au départ, d’abscisse $d=s_c+h$, puis au point symétrique par rapport à $s=s_c$, d’abscisse $s_1=s_c-h$. C’est cette deuxième intersection qu’il faut marquer. Sur $x_L(t')$, elle donne la première tangente horizontale après le départ, juste avant que le prolongement mathématique ne décroisse.

Pour préciser l’instant malgré les échelles graphiques, factorisons la vitesse :
$$v_L=2\sin(u/2)\big[V_p\sin(u/2)+\omega_0h\cos(u/2)\big].$$
La première racine strictement positive est dans $]\pi,2\pi[$ :
$$\boxed{\omega_0t'_1=2\pi-2\arctan(\omega_0h/V_p)}.$$
Ici $\omega_0 h=1{,}5\,\mathrm{m\,s^{-1}}$. On obtient :

| Figure | Abscisse temporelle $\omega_0t'_1$ | Temps après le déclenchement | Position sur le portrait |
|---|---:|---:|---|
| A, $2{,}0\,\mathrm{m\,s^{-1}}$ | $5{,}00\simeq1{,}59\pi$ | $0{,}50\,\mathrm{ms}$ | $(0{,}70\,\mathrm{mm},0)$ |
| B, $20\,\mathrm{m\,s^{-1}}$ | $6{,}13\simeq1{,}95\pi$ | $0{,}61\,\mathrm{ms}$ | $(0{,}70\,\mathrm{mm},0)$ |

Au repos en ce point, le frottement nécessaire a pour norme $ks_1=0{,}70F_p$, admissible en adhérence. **Les deux glissements s’arrêtent.** Pour B, le minimum de la vitesse sur l’ellipse prolongée ne vaut que $20-\sqrt{20^2+1{,}5^2}\simeq-0{,}056\,\mathrm{m\,s^{-1}}$, contre $-0{,}50\,\mathrm{m\,s^{-1}}$ pour A. Une apparente tangence au zéro sur B ne prouve donc pas un glissement permanent.

### Q17
> [!INDICATION]
> Pendant l’arrêt, continuer de déplacer $I$ mais immobiliser $L$. Suivre le point représentatif jusqu’au prochain déclenchement.

#### Solution

**I.B.6) c)** Au second zéro de la vitesse, l’allongement a diminué de $d-s_1=2h$. La longueur imposée cumulée donne alors $x_1=V_pt'_1+2h$. La position reste à cette valeur tant que l’allongement, qui croît désormais à la vitesse $V_p$, n’a pas retrouvé le seuil $d$. La durée du palier est donc $2h/V_p$.

| Tracé à compléter | Figure A | Figure B |
|---|---:|---:|
| Cote du premier palier de $x_L$ | $1{,}30\,\mathrm{mm}$ | $12{,}6\,\mathrm{mm}$ |
| Durée du palier | $0{,}15\,\mathrm{ms}$ | $0{,}015\,\mathrm{ms}$ |
| Largeur du palier sur l’axe $\omega_0t'$ | $1{,}5$ | $0{,}15$ |

Sur le portrait, **supprimer la petite portion d’ellipse qui passerait sous l’axe**. À la place, relier $(0{,}70\,\mathrm{mm},0)$ à $(1{,}0\,\mathrm{mm},0)$ par un segment horizontal fléché vers la droite. Au point final, le système a la même vitesse et le même allongement qu’au début du slip précédent : il parcourt de nouveau le même arc. La position, elle, n’est pas périodique : elle progresse d’une montée puis d’un palier à chaque cycle.

> [!METHODE]
> Un raccord entre lois de mouvement demande deux tests : atteindre la frontière du premier régime, puis vérifier que le deuxième régime est mécaniquement admissible.

## Partie II — Préparation du substrat préalablement à l’essai de pelage

**II.A — Comparaison de différents acides minéraux.** Le caractère acide ne suffit pas à prédire un décapage : le métal doit pouvoir céder des électrons à une espèce présente en solution.

### Q18
> [!INDICATION]
> Compter les électrons de valence. Pour l’oxoacide, placer les hydrogènes sur des oxygènes et chercher une représentation sans charges formelles.

#### Solution

**II.A.1)** H apporte un électron de valence et Cl sept. Dans $\mathrm{H{-}Cl}$, il y a un doublet liant et trois doublets non liants sur Cl : H a son duet, Cl son octet.

S a six électrons de valence comme O, mais se trouve en troisième période. Pour $\mathrm{H_2SO_4}$, on dispose en tout de 32 électrons de valence. Dans la représentation **$\mathrm{HO{-}S(=O)_2{-}OH}$**, il y a deux groupes hydroxyle, deux oxygènes doublement liés à S et deux doublets libres sur chacun des quatre oxygènes. On compte huit doublets liants et huit non liants. Cette écriture à soufre hypervalent n’attribue pas de charge formelle aux atomes.

### Q19
> [!INDICATION]
> Écrire la demi-équation correspondant à l’enlèvement du cuivre métallique. Chercher dans chaque solution une espèce capable de prendre les électrons.
>
> [!INDICATION]
> L’anion de l’acide est-il toujours spectateur ? S’en tenir aux couples indiqués dans la table.

#### Solution

**II.A.2)** Enlever du cuivre revient à réaliser $\mathrm{Cu}\longrightarrow\mathrm{Cu^{2+}}+2e^-$. Le potentiel standard du couple accepteur doit être supérieur à celui de $\mathrm{Cu^{2+}/Cu}$ pour que la réaction globale soit favorisée dans les conditions standard. Or le couple du proton est à $0\,\mathrm V$, celui du cuivre à $0{,}34\,\mathrm V$. Le proton seul n’est donc pas un oxydant approprié. Dans le modèle de l’énoncé, ni chlorure ni sulfate n’apporte un autre oxydant : **HCl et $\mathrm{H_2SO_4}$ ne conviennent pas**.

En milieu nitrique, en revanche,
$$\mathrm{NO_3^-}+4\,\mathrm{H^+}+3e^-\longrightarrow\mathrm{NO}+2\,\mathrm{H_2O}.$$
La différence des potentiels standard vaut $0{,}96-0{,}34=0{,}62\,\mathrm V>0$. En échangeant six électrons, on obtient
$$3\,\mathrm{Cu}+2\,\mathrm{NO_3^-}+8\,\mathrm{H^+}
\longrightarrow 3\,\mathrm{Cu^{2+}}+2\,\mathrm{NO}+4\,\mathrm{H_2O}.$$
**L’acide nitrique peut attaquer le cuivre.**

> [!PIEGE]
> Ne pas généraliser cette conclusion à tout milieu réel : le dioxygène dissous peut fournir un autre oxydant. La question compare l’action des acides eux-mêmes avec les couples retenus dans l’énoncé.

**II.B — Étude d’une étape de la synthèse de l’acide sulfurique.** On optimise la fraction du soufre gazeux présente sous forme $\mathrm{SO_3}$, pas la quantité de produit fabriquée par unité de temps. L’étude expérimentale des tendances précède le calcul de $K$ et de $Q$.

### Q20
> [!INDICATION]
> À température donnée, comparer les courbes d’une même figure. D’une figure à l’autre, identifier la fraction molaire qui est tenue constante.

#### Solution

**II.B.1)** Les courbes de conversion décroissent quand on parcourt l’axe de température vers la droite : la **basse température** est favorable à l’équilibre. Les trois comparaisons sont ensuite distinctes :

- Figure 4 : pour une même charge gazeuse initiale, augmenter la pression de 1 vers 8 bar augmente la conversion.
- Figure 5 : la fraction de diazote est $79\,\%$ partout. La composition I, plus riche en $\mathrm{O_2}$ et plus pauvre en $\mathrm{SO_2}$ que II et III, donne la plus grande fraction convertie.
- Figure 6 : cette fois c’est la fraction de $\mathrm{SO_2}$ qui est fixée. Remplacer du diazote par du dioxygène améliore encore la conversion.

On choisirait donc, pour ce critère, **une température vers le bas du domaine représenté, une pression vers le haut, un excès de dioxygène et une dilution réduite**. $400\,^\circ\mathrm C$ et $8$ bar illustrent les extrémités favorables sur la figure 4. Cela ne signifie pas qu’un réacteur industriel doive travailler à la température la plus basse possible : la cinétique n’est pas représentée.

### Q21
> [!INDICATION]
> Relier la constante thermodynamique à l’enthalpie libre *standard*. Décomposer celle-ci avant d’utiliser l’approximation d’Ellingham.

#### Solution

**II.B.2) a)** À température $T$ donnée, la constante d’équilibre vérifie $\Delta_rG^\circ(T)=-RT\ln K(T)$. D’autre part, l’enthalpie libre standard vaut $\Delta_rH^\circ(T)-T\Delta_rS^\circ(T)$. On en tire
$$\ln K(T)=\frac{\Delta_rS^\circ(T)}R-\frac{\Delta_rH^\circ(T)}{RT}.$$
Lorsque les deux grandeurs standard du membre de droite sont supposées indépendantes de $T$, on obtient la loi demandée, avec **$k_1=\Delta_rS^\circ/R$** et **$k_2=-\Delta_rH^\circ/R$**. $K$ est sans dimension ; $T$ doit être en kelvins.

### Q22
> [!INDICATION]
> Faire deux bilans stœchiométriques indépendants. Les enthalpies de la table sont des enthalpies de formation, les entropies sont des entropies molaires.

#### Solution

**II.B.2) b)** Le coefficient de $\mathrm{O_2}$ est $1/2$. La loi de Hess appliquée aux enthalpies de formation donne
$$\Delta_rH^\circ=(-396)-(-297)-\tfrac12(0)=-99\,\mathrm{kJ\,mol^{-1}}.$$
Le bilan des entropies molaires donne
$$\Delta_rS^\circ=257-248-\tfrac12(205)=-93{,}5\,\mathrm{J\,mol^{-1}\,K^{-1}}.$$
L’entropie molaire du dioxygène n’est pas nulle, bien que son enthalpie standard de formation le soit. Après conversion des kilojoules en joules :
$$\begin{aligned}
k_1&=-93{,}5/8{,}314\simeq-11{,}25,\\
k_2&=99000/8{,}314\simeq1{,}19\times10^4\,\mathrm K.
\end{aligned}$$

### Q23
> [!INDICATION]
> Chercher le signe de la variation de $\ln K$ quand on chauffe. Ne pas confondre constante d’équilibre et composition d’équilibre.

#### Solution

**II.B.2) c)** La dérivée de $\ln K$ par rapport à $T$ vaut $-k_2/T^2$, négative ici. En chauffant, on diminue donc $K$, et en refroidissant on favorise thermodynamiquement la formation de $\mathrm{SO_3}$. C’est cohérent avec le caractère **exothermique** de la réaction directe et avec la décroissance de la conversion dans les trois figures. En revanche, à $T$ fixé, une modification de pression ou de composition ne modifie pas $K$ ; il faut étudier les activités pour en connaître l’effet sur $\alpha$.

### Q24
> [!INDICATION]
> Dans la loi d’action de masse, isoler le rapport des quantités des deux oxydes de soufre. Exprimer ce même rapport à partir de la définition de $\alpha$.

#### Solution

**II.B.3) a)** L’activité d’un gaz parfait est $P_i/P^\circ$. La réaction comporte un seul oxyde de soufre de chaque côté, donc leurs pressions standard se simplifient :
$$K=\frac{P_{\mathrm{SO_3}}/P_{\mathrm{SO_2}}}{\sqrt{P_{\mathrm{O_2}}/P^\circ}}.$$
Or le rapport des pressions partielles est le rapport des quantités de matière dans le même volume. Par définition de la conversion,
$$\frac{\alpha}{1-\alpha}=K\sqrt{P_{\mathrm{O_2}}/P^\circ}.$$
Il vient
$$\boxed{\alpha=\frac{K\sqrt{P_{\mathrm{O_2}}/P^\circ}}{1+K\sqrt{P_{\mathrm{O_2}}/P^\circ}}}.$$
La pression partielle qui figure ici est celle **à l’équilibre**, et non nécessairement celle déduite de la composition initiale.

### Q25
> [!INDICATION]
> Étudier les variations de la fonction $X\mapsto X/(1+X)$ pour $X>0$. Pour une compression, raisonner au besoin juste après la perturbation.

#### Solution

**II.B.3) b)** La fonction indiquée est croissante : un $K$ plus grand ou une pression partielle d’oxygène plus élevée donnent une conversion plus forte. Les conditions qualitatives de Q20 sont donc cohérentes : refroidissement pour augmenter $K$, enrichissement en $\mathrm{O_2}$ pour en augmenter la disponibilité.

Pour isoler l’effet de pression, comprimons un mélange à l’équilibre d’un facteur supérieur à un, à $T$ fixé. Avant que la composition ait changé, toutes les pressions partielles ont été multipliées par le même facteur ; le rapport des pressions des oxydes est inchangé mais le dénominateur en $\sqrt{P_{\mathrm{O_2}}}$ du quotient augmente. On a alors $Q<K$ : **le système fabrique du $\mathrm{SO_3}$**. Cela retrouve la tendance de la figure 4 sans supposer constantes les fractions molaires *finales*.

### Q26
> [!INDICATION]
> Faire une photographie du système après mélange du gaz inerte et avant toute nouvelle réaction. Quel terme de la loi des pressions partielles change ?

#### Solution

**II.B.4) a)** Notons $n_3,n_2,n_O$ les quantités initialement à l’équilibre des espèces $\mathrm{SO_3,SO_2,O_2}$ et $n$ la quantité totale, diazote compris. À l’instant de la photographie, seuls les moles de diazote et le total ont augmenté. Pour chacune des trois espèces réactives,
$$P_i=P\,\frac{n_i}{n+\mathrm dn_{\mathrm{N_2}}}.$$
Le rapport entre les pressions des deux oxydes reste $n_3/n_2$. En revanche le dioxygène est dilué :
$$\boxed{Q=\frac{n_3}{n_2}\left(\frac{P^\circ}{P}\,\frac{n+\mathrm dn_{\mathrm{N_2}}}{n_O}\right)^{1/2}}.$$
Cette expression vaut immédiatement après l’ajout, pas après le rétablissement de l’équilibre.

### Q27
> [!INDICATION]
> Comparer le quotient précédent à sa valeur avant ajout. Utiliser le sens de réaction qui ramène $Q$ à $K$.

#### Solution

**II.B.4) b)** Avant l’ajout on avait la même expression, avec $n$ au lieu de $n+\mathrm dn_{\mathrm{N_2}}$, et elle valait $K$. La température ne changeant pas, la valeur cible de $K$ reste la même. On obtient
$$\frac{Q}{K}=\sqrt{1+\frac{\mathrm dn_{\mathrm{N_2}}}{n}}>1.$$
La réaction repart donc dans le sens qui **consomme du trioxyde de soufre**. À pression totale fixée, la dilution par un inerte favorise ici le côté qui présente le plus de moles gazeuses. Éviter cette dilution est favorable à la conversion, comme le suggéraient les figures.

> [!PIEGE]
> À volume et température fixés, l’ajout de gaz inerte ne changerait aucune des pressions partielles réactives. La conclusion serait différente.

### Q28
> [!INDICATION]
> Distinguer rendement d’équilibre et coût d’obtention des réactifs.

#### Solution

**II.B.4) c)** Le dioxygène de l’air est disponible sans purification préalable. Fournir du dioxygène pur impose de séparer les gaz, donc de consommer de l’énergie et d’engager des frais supplémentaires. Le gain de conversion ne justifie pas nécessairement cette dépense. **Une alimentation par l’air peut être plus rentable malgré la présence de diazote.**

## Partie III — Mesure de la biréfringence d’un ruban adhésif

**III.A — Préambule : mesure d’une différence d’indice optique à l’aide d’un interféromètre de Mach-Zehnder.** On utilise le montage équilibré du sujet. La grandeur à calculer est le chemin optique $\int n\,\mathrm ds$, dont la différence entre les bras fixe la phase relative.

### Q29
> [!INDICATION]
> Penser au montage historique à séparatrice et deux miroirs, dont on translate couramment l’un des miroirs en travaux pratiques.

#### Solution

**III.A.1)** C’est **l’interféromètre de Michelson**, mis au point au début des années 1880, vers **1881**. Il sépare l’amplitude d’une onde incidente en un faisceau transmis et un faisceau réfléchi. La célèbre expérience de Michelson et Morley de 1887 est postérieure à l’invention.

### Q30
> [!INDICATION]
> Suivre les deux chemins depuis l’entrée jusqu’au même écran et dresser, pour chacun, le bilan des lames rencontrées.

#### Solution

**III.A.2)** Un des faisceaux est réfléchi par la séparatrice et transmis par la combinatrice ; pour l’autre, les rôles sont échangés. Les lames sont identiques et, dans la disposition compensée du schéma, les deux faisceaux ont des traversées de verre équivalentes, sous les mêmes inclinaisons. Chaque bras contient de plus un miroir. **Il n’y a pas d’épaisseur de verre différentielle à rattraper** au moyen d’une compensatrice, contrairement au cas du Michelson à séparatrice épaisse non compensée.

### Q31
> [!INDICATION]
> Calculer d’abord la modification du chemin optique d’un seul bras lorsque le verre remplace l’air. Y a-t-il un trajet retour dans la lame ?

#### Solution

**III.A.3)** Les bras géométriques sont équilibrés avant l’introduction des lames. À incidence normale, un trajet de longueur $e$ auparavant dans l’air devient un trajet de même longueur dans le matériau d’indice $n$. L’augmentation de chemin optique vaut $(n-1)e$. En retranchant la contribution de la référence de celle de l’essai, il vient
$$\boxed{\delta=(n_e-n_0)e=e\Delta n}.$$
Il y a une traversée par bras, donc **pas de facteur deux**. Inverser l’ordre de la soustraction ne change pas les conclusions sur l’intensité.

### Q32
> [!INDICATION]
> Appliquer la formule de superposition de deux ondes cohérentes de même intensité. Chercher ensuite si la phase relative dépend du point d’observation.

#### Solution

**III.A.4)** On se place sur la sortie constructive pour des bras équilibrés, sans déphasage instrumental résiduel. La phase entre les contributions est $2\pi\delta/\lambda$. Les $I_0$ sont les intensités reçues séparément **sur l’écran**, et non les intensités à l’entrée du montage. Par conséquent
$$I=I_0+I_0+2\sqrt{I_0 I_0}\cos(2\pi\delta/\lambda).$$
Une forme commode du résultat est
$$\boxed{I=4I_0\cos^2(\pi e\Delta n/\lambda)}.$$
Les deux ondes émergentes parallèles ont la même différence de marche en tout point de leur recouvrement. L’écran présente donc **une plage uniformément éclairée**, éventuellement noire ; il n’y a pas d’alternance spatiale de franges.

### Q33
> [!INDICATION]
> Traduire la condition d’interférence constructive en une condition sur l’ordre d’interférence.

#### Solution

**III.A.5)** La fonction $\cos^2$ vaut un lorsque son argument est un multiple de $\pi$. L’ordre $p=e\Delta n/\lambda$ doit donc être entier. Ici $e\Delta n>0$ et $\lambda$ est finie positive :
$$\boxed{\lambda_p=\frac{e\Delta n}{p},\qquad p=1,2,3,\ldots}.$$
Il n’y a de maximum observable que pour les valeurs qui appartiennent au spectre de la source et à la bande de détection.

### Q34
> [!INDICATION]
> Une seule longueur d’onde donnant un maximum laisse un entier inconnu. Quelle graduation spectrale rend régulière la succession des maxima ?
>
> [!INDICATION]
> Compter des intervalles plutôt que d’attribuer un ordre absolu à la première raie.

#### Solution

**III.A.6)** Éclairer en lumière blanche et remplacer l’écran par l’entrée d’un spectromètre étalonné. Enregistrer le spectre de sortie ; le rapport à un spectre enregistré en masquant un bras permet de corriger l’enveloppe spectrale de la source et du détecteur. On peut aussi balayer la longueur d’onde avec une source accordable et enregistrer l’intensité normalisée.

Dans la variable $\sigma=1/\lambda$, les maxima satisfont $e\Delta n\,\sigma_p=p$. Si deux maxima sont séparés de $q$ intervalles, on déduit, sans connaître $p$,
$$\boxed{\Delta n=\frac{q}{e\,|\sigma_{p+q}-\sigma_p|}}.$$
Utiliser plusieurs intervalles réduit l’influence du pointage. Il faut une bande et une résolution suffisantes et un $\Delta n$ sensiblement constant dans cette bande. Si la bande ne permet pas de compter deux maxima, une autre solution consiste à compenser la différence de marche par un retard optique réglable et étalonné, jusqu’au retour de la frange blanche d’équilibre ; le retard compensé est $e\Delta n$ dans le modèle non dispersif.

**III.B — Propagation d’une onde polarisée à travers un morceau de Scotch®.** On conserve la convention $\exp(j\omega t)$ du sujet. Une propagation sur un chemin optique $L_{\rm opt}$ apporte alors le facteur de phase $\exp(-jk_0L_{\rm opt})$.

### Q35
> [!INDICATION]
> Identifier le milieu dans lequel est défini le champ *incident*, sa direction et son sens de propagation.

#### Solution

**III.B.1) a)** Avant l’entrée, l’onde est dans l’air assimilé au vide. Son nombre d’onde est $k_0=\omega/c$, et le signe de la dépendance $\omega t-\vec k\cdot\overrightarrow{OM}$ oriente $\vec k$ dans le sens de propagation. On a donc
$$\boxed{\vec k=\frac{\omega}{c}\vec u_z}.$$
Le vecteur ne contient ni $n_0$ ni $n_e$ : ces indices interviendront à l’intérieur de la lame.

### Q36
> [!INDICATION]
> Appliquer l’équation de Maxwell-Gauss dans le domaine incident à la forme plane de l’onde.

#### Solution

**III.B.1) b)** Dans le vide sans charge, $\operatorname{div}\underline{\vec E}=0$. L’amplitude $\vec E_0$ est constante ; la dérivation spatiale ne porte que sur l’exponentielle et fait apparaître $-j\vec k$. Il vient
$$-j(\vec k\cdot\vec E_0)e^{j(\omega t-\vec k\cdot\overrightarrow{OM})}=0.$$
L’exponentielle ne s’annule pas, d’où **$\vec k\cdot\vec E_0=0$**. La polarisation se décrit entièrement dans le plan transverse $xy$.

### Q37
> [!INDICATION]
> Additionner les phases acquises sur deux segments : l’épaisseur de matériau, puis la distance résiduelle dans l’air.

#### Solution

**III.B.2)** À l’entrée $z=0$, le champ est $E_0e^{j\omega t}\vec u_x$. La vibration est sur une ligne neutre, conserve sa direction et parcourt la lame à la vitesse $c/n_0$. Le retard à la sortie est $n_0e/c$ :
$$\underline{\vec E}(e,t)=E_0e^{j(\omega t-k_0n_0e)}\vec u_x.$$
Jusqu’à un point $z>e$, il reste un retard $(z-e)/c$ dans l’air. Avec les réflexions négligées comme le demande l’énoncé,
$$\boxed{\underline{\vec E}(z,t)=E_0e^{j\{\omega t-k_0[n_0e+(z-e)]\}}\vec u_x}.$$
Pour $n_0=1$, on retrouve bien la phase de propagation dans le vide jusqu’en $z$.

### Q38
> [!INDICATION]
> Décomposer la polarisation incidente suivant les deux lignes neutres. Propager chaque composante comme à la question précédente puis mettre une phase commune en facteur.

#### Solution

**III.B.3) a)** La projection sur chacun des axes vaut $E_0/\sqrt2$ à l’entrée, avec la même phase. La composante $x$ parcourt le chemin optique $n_0e+z-e$, la composante $y$ le chemin $n_e e+z-e$. Cette dernière accumule donc un retard de phase supplémentaire $\Phi=k_0e(n_e-n_0)$. Par linéarité,
$$\boxed{\underline{\vec E}(z,t)=\frac{E_0}{\sqrt2}
e^{j\{\omega t-k_0[z+(n_0-1)e]\}}
\left(\vec u_x+e^{-j\Phi}\vec u_y\right)}.$$
La phase commune dépend de l’observateur ; la phase relative $-\Phi$ est la même partout après la sortie.

### Q39
> [!INDICATION]
> À un point fixé, se demander quand le rapport des deux composantes *réelles* du champ peut rester constant au cours du temps.

#### Solution

**III.B.3) b)** Les composantes réelles sont deux sinusoïdes de même pulsation et de même amplitude, mais déphasées de $\Phi$. Leur combinaison **décrit en général une ellipse** dans le plan $xy$. La direction ne reste fixe que si elles sont en phase ou en opposition, donc si $\Phi=m\pi$ avec $m$ entier. Le cas $\Phi=\pi/2\bmod\pi$ est particulier lui aussi : avec ces amplitudes égales, l’extrémité du champ décrit alors un cercle.

### Q40
> [!INDICATION]
> Distinguer « polarisation rectiligne » et « même direction rectiligne qu’à l’entrée ». Examiner le facteur complexe relatif.

#### Solution

**III.B.3) c)** Avec $e\Delta n=p\lambda$, la phase $\Phi$ vaut $2\pi p$, car $k_0=2\pi/\lambda$. Le facteur $e^{-j\Phi}$ est exactement un. Il ne reste dans la parenthèse de Q38 que $\vec u_x+\vec u_y$ : **l’onde émergente est polarisée sur la première bissectrice**, comme l’onde incidente. Un retard demi-entier en longueurs d’onde aurait au contraire donné l’autre bissectrice.

**III.C — Analyse d’une expérience.** Le verre porte-échantillon permet de tourner le ruban sans changer d’incidence. L’annexe donne deux séries distinctes de données : des raies connues pour étalonner le réseau, puis des raies sombres pour estimer le retard de dix couches.

### Q41
> [!INDICATION]
> Régler d’abord les polariseurs sans matériau susceptible de modifier la polarisation entre eux.

#### Solution

**III.C.1) a)** Éclairer le polariseur, retirer le ruban et faire tourner l’analyseur autour de l’axe du faisceau en observant la lumière transmise. Pour deux axes faisant l’angle $\beta$, la loi de Malus donne $I_A=I_P\cos^2\beta$. **Le minimum de transmission**, idéalement l’obscurité totale, repère la position croisée. Vérifier que la rotation de l’analyseur de part et d’autre du minimum fait réapparaître la lumière évite de confondre extinction et absence d’éclairage.

### Q42
> [!INDICATION]
> Chercher d’abord une orientation du ruban dans laquelle aucune superposition de deux vibrations propres n’est excitée. Cette orientation est plus facile à repérer qu’une direction à $45^\circ$.

#### Solution

**III.C.1) b)** Conserver le polariseur et l’analyseur croisés. Introduire le ruban et faire tourner la plaque dans son plan. Lorsqu’une ligne neutre est parallèle à l’axe du polariseur, l’onde transmise par le ruban reste sur cet axe pour toutes les couleurs ; elle est éteinte par l’analyseur. On repère ainsi une orientation d’extinction en lumière blanche. Il suffit **d’ajouter $45^\circ$ à l’angle de la plaque**, sans bouger les deux polariseurs. Il est indifférent de savoir si la ligne trouvée en premier était la rapide ou la lente.

### Q43
> [!INDICATION]
> Écrire la différence de marche entre deux traits voisins du réseau. Identifier la pente de la droite dans le sens choisi par les élèves.

#### Solution

**III.C.2) a)** À incidence normale, l’accord de phase dans la direction $i$ s’écrit $a\sin i=m\lambda$. Pour l’ordre $m=1$ observé, le graphe de $\sin i$ en fonction de $\lambda$ doit donc être une droite passant par l’origine, de pente $1/a$. Les couples de l’annexe donnent une pente voisine de $6{,}0\times10^{-4}\,\mathrm{nm^{-1}}$. Un contrôle sur la raie verte du mercure donne
$$a=\frac{546{,}1\,\mathrm{nm}}{0{,}328}\simeq1{,}66\times10^3\,\mathrm{nm}.$$
L’ensemble des raies conduit à **$a\simeq1{,}67\,\mu\mathrm m$**, c’est-à-dire $1/a\simeq600$ traits par millimètre. Le pas est une longueur, pas un nombre de traits.

### Q44
> [!INDICATION]
> Séparer les défauts communs à toute la série des erreurs de pointage propres à chaque raie.

#### Solution

**III.C.2) b)** Un décalage du zéro angulaire ou une incidence non normale fausse systématiquement la relation d’étalonnage. La largeur finie de la fente et des images de raies, la qualité de la mise au point, le centrage de la lunette et la résolution de la graduation limitent la reproductibilité de chaque angle. Enfin, les sinus tabulés sont arrondis et la pente est ajustée sur un nombre fini de mesures.

À longueur d’onde connue, une petite erreur de pointage $\delta i$ entraîne en valeur absolue $|\delta a|/a\simeq|\cot i|\,|\delta i|$, avec $\delta i$ en radians. Les petites déviations sont ainsi sensibles au pointage. Mesurer les directions des deux ordres opposés et prendre leur demi-écart aide à corriger un défaut d’origine des angles.

### Q45
> [!INDICATION]
> Se demander quelle polarisation, après le ruban, est complètement rejetée par l’analyseur. Appliquer le résultat à l’épaisseur totale.

#### Solution

**III.C.3) a)** Le polariseur incident et l’analyseur étant croisés, il y a extinction lorsque la polarisation obtenue est de nouveau celle du polariseur. À $45^\circ$ des lignes neutres, les deux vibrations propres sont excitées ; elles reprennent la phase relative initiale chaque fois que le retard est un nombre entier de périodes. Pour $N$ couches orientées de la même façon,
$$\boxed{Ne\Delta n=p\lambda,\qquad p\in\mathbb N^*}.$$
L’énergie de cette couleur n’a pas disparu lors de la traversée du matériau : **c’est l’analyseur qui bloque la polarisation obtenue**. Le terme « raies d’absorption » décrit leur apparence, pas leur origine physique.

### Q46
> [!INDICATION]
> Nommer les limites de la bande visible *effectivement observée*. Pour chaque nombre de couches, écrire la condition pour qu’un ordre sombre tombe dans cette bande.
>
> [!INDICATION]
> Essayer d’abord l’interprétation « l’ordre 1 vient d’entrer par le violet ». Vérifier ensuite si « première raie observée » impose réellement son numéro d’ordre.

#### Solution

**III.C.3) b)** Soit $D_N=Ne\Delta n$. Un ordre $p$ est détectable si $D_N/p$ est entre $\lambda_v$ et $\lambda_r$, donc si $D_N$ appartient à $[p\lambda_v,p\lambda_r]$.

Prenons d’abord le modèle usuel d’une bande visible d’environ $400$ à $800\,\mathrm{nm}$ entièrement observée. Les intervalles des ordres successifs se touchent ou se recouvrent ; dès que $D_N\geq\lambda_v$, il y a au moins une raie. L’absence de raie à deux couches et la présence à trois donnent alors
$$\frac{\lambda_v}{3e}\leq\Delta n<\frac{\lambda_v}{2e}.$$
Pour $e=28{,}0\,\mu\mathrm m$, l’encadrement est environ $4{,}8\times10^{-3}$ à $7{,}1\times10^{-3}$. **L’estimation de la valeur maximale par entrée de l’ordre 1 est donc $7\times10^{-3}$.**

Il faut distinguer ce modèle de ce qui est garanti par l’observation. La source, l’œil et le spectrogoniomètre n’ont pas une bande effective précisée jusqu’à $800\,\mathrm{nm}$. Supposons, pour illustrer la difficulté, que seuls $400$ à $700\,\mathrm{nm}$ soient bien détectés. Si $2e\Delta n$ est entre $700$ et $800\,\mathrm{nm}$, l’ordre 1 à deux couches est trop rouge et l’ordre 2 trop violet. À une couche, aucune raie n’est visible non plus. Pourtant à trois couches, l’ordre 2 tombe entre $525$ et $600\,\mathrm{nm}$. Cette deuxième possibilité admet un **maximum estimé voisin de $1{,}4\times10^{-2}$**, et non de $7\times10^{-3}$.

> [!METHODE]
> Une non-observation n’est une borne quantitative qu’avec une hypothèse de détection. Donner la borne usuelle, sa bande de référence et le cas qu’une bande plus étroite laisserait échapper.

### Q47
> [!INDICATION]
> Les longueurs d’onde des raies ne sont pas équidistantes. Dans quelle variable les ordres d’extinction constituent-ils une graduation régulière ?
>
> [!INDICATION]
> Exploiter le nombre d’intervalles entre les deux raies extrêmes. Contrôler l’hypothèse employée avec les raies intermédiaires et avec l’observation à deux couches.

#### Solution

**III.C.3) c)** Supposons que l’on a relevé toutes les raies entre $433{,}4$ et $680{,}0\,\mathrm{nm}$ et que $\Delta n$ varie peu dans cet intervalle. Avec $D=10e\Delta n$, la variable $D/\lambda$ est l’ordre entier. Du rouge vers le violet il augmente de **trois**, non de quatre. On en tire
$$D\simeq\frac{3}{1/\lambda_{\rm violet}-1/\lambda_{\rm rouge}}\simeq3{,}59\,\mu\mathrm m.$$
Avec l’épaisseur totale $280\,\mu\mathrm m$, la méthode des espacements donne
$$\boxed{\Delta n\simeq0{,}0128}.$$
Pour contrôler la régularité, on peut calculer $1/|\Delta(1/\lambda)|$ pour chacune des trois paires voisines : on trouve environ $3{,}49$, $3{,}62$ et $3{,}65\,\mu\mathrm m$. Ce ne sont pas exactement trois mesures d’un même retard. Il serait donc excessif de tirer de nombreuses décimales du résultat ou de prétendre déterminer exactement les ordres absolus.

La valeur de l’annexe, $0{,}0139$, est du même ordre de grandeur ; l’écart relatif à cette référence est proche de $8\,\%$. Ajuster $n_e$ pour une raie isolée sans identifier son ordre est ambigu : plusieurs différences d’indice donneraient une extinction. Le choix $n_0=1$ n’est ni une mesure de cet indice ni une étape nécessaire ; seul $\Delta n$ intervient. Une dispersion de la biréfringence, des erreurs de pointage ou d’épaisseur peuvent aussi limiter l’accord. Sans incertitudes, on ne peut pas trancher entre ces effets.

Enfin, notre estimation donne $2e\Delta n\simeq717\,\mathrm{nm}$. Si cette longueur d’onde était observable avec une bonne sensibilité, on aurait dû voir une raie à deux couches. Si elle était hors bande utile, la première raie à trois couches peut être l’ordre 2 vers $538\,\mathrm{nm}$. **Les observations ne valident donc pas sans réserve l’hypothèse d’ordre 1 de Q46.**

### Q48
> [!INDICATION]
> Ne pas chercher deux rayons spatialement séparés. Identifier deux amplitudes qui se propagent indépendamment, puis l’élément qui permet de les faire interférer.

#### Solution

**III.C.4) a)** Les « bras » sont deux vibrations orthogonales, suivant $x$ et $y$, qui traversent la même épaisseur avec des indices distincts. Le polariseur prépare une direction oblique aux lignes neutres ; **la projection de cette amplitude incidente sur les deux modes propres de la lame** joue le rôle de la séparatrice. Ces deux amplitudes sont cohérentes car elles proviennent du même champ polarisé. L’analyseur joue ensuite le rôle de la combinatrice : il les projette sur un même axe pour qu’elles puissent s’ajouter ou s’annuler.

> [!PIEGE]
> Avant projection par l’analyseur, deux composantes sur des axes orthogonaux ne produisent pas de terme d’interférence dans l’intensité totale. La lame seule ne crée donc pas le spectre cannelé en intensité.

### Q49
> [!INDICATION]
> Appeler $\psi$ l’angle entre la direction du polariseur et la première ligne neutre. Faire les projections à l’entrée *et* à la sortie.
>
> [!INDICATION]
> Distinguer la profondeur de modulation mesurée en intensité de la visibilité normalisée d’un système idéal.

#### Solution

**III.C.4) b)** Juste après le polariseur, les amplitudes relatives sur $x,y$ sont $\cos\psi$ et $\sin\psi$. La lame introduit la phase supplémentaire $-\Phi$ sur $y$. L’axe de l’analyseur croisé a pour composantes $(-\sin\psi,\cos\psi)$. En supprimant une phase globale, l’amplitude transmise rapportée à l’amplitude incidente sur la lame est donc
$$-\sin\psi\cos\psi+\cos\psi\sin\psi\,e^{-j\Phi}.$$
Après passage au module carré, pour une intensité $I_P$ à la sortie du polariseur :
$$\boxed{I_A=I_P\sin^2(2\psi)\sin^2(\Phi/2)}.$$
La profondeur des cannelures $I_{\max}-I_{\min}$ est maximale pour $\psi=45^\circ\bmod90^\circ$ : deux modes d’égale intensité sont alors excités et le sommet des bandes claires est le plus lumineux. Sur un axe neutre, au contraire, le spectre transmis serait tout noir.

Le mot « contraste » de l’annexe désigne ainsi la **modulation absolue**, ou la facilité pratique d’observation. Avec des polariseurs croisés parfaits, $I_{\min}=0$ pour toute orientation non dégénérée ; la visibilité au sens $(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$ vaut donc un, pas seulement à $45^\circ$.

## Partie IV — Obtention de graphène par le procédé d’exfoliation « au Scotch® »

**IV.A — Diagramme de phases du carbone.** Un diagramme d’état indique la phase thermodynamiquement stable, non la vitesse à laquelle une phase déjà formée va se transformer.

### Q50
> [!INDICATION]
> Convertir les deux coordonnées dans les unités des axes avant de situer le point.

#### Solution

**IV.A.1)** La température $0\,^\circ\mathrm C$ correspond à environ $273\,\mathrm K$ et la pression $1$ bar à $10^5\,\mathrm{Pa}$. On se trouve à basse température et au bas de l’échelle de pression, dans le domaine solide du **graphite**. Ce n’est pas le domaine de stabilité du diamant.

### Q51
> [!INDICATION]
> À une température pour laquelle le carbone reste solide, imaginer une montée verticale en pression. L’axe de pression est logarithmique.

#### Solution

**IV.A.2)** Le domaine du diamant se trouve du côté des hautes pressions par rapport à la courbe de coexistence graphite–diamant. Il faut atteindre **des pressions de l’ordre du gigapascal à plusieurs gigapascals**, typiquement sur l’échelle $10^9$–$10^{10}\,\mathrm{Pa}$ ; il n’existe pas de seuil unique indépendant de $T$. Ces pressions sont rencontrées en profondeur dans le manteau terrestre. On peut aussi les réaliser en laboratoire dans des dispositifs à haute pression. Le franchissement de la frontière rend la transformation favorable, pas nécessairement rapide.

### Q52
> [!INDICATION]
> Une évolution peut-elle être thermodynamiquement favorable et pourtant inobservable à l’échelle d’une vie humaine ?

#### Solution

**IV.A.3)** À pression et température ordinaires, le graphite est la phase d’équilibre, mais passer du réseau diamant au réseau graphite exige de casser et reformer un grand nombre de liaisons. La barrière d’activation est très élevée. **Le diamant se conserve à l’état métastable** : sa vitesse de transformation à température ambiante est négligeable à l’échelle de la conservation d’un bijou. Il n’y a donc aucune contradiction avec le diagramme.

**IV.B — Structure cristallographique du diamant.** Utiliser la maille cubique conventionnelle. Un comptage de population concerne les fractions d’atomes appartenant à la maille ; un calcul de distance concerne, lui, les positions de leurs centres.

### Q53
> [!INDICATION]
> Construire d’abord un cube à faces centrées, puis le découper mentalement en huit petits cubes. Où se trouvent les sites tétraédriques ? Comment en occuper quatre en alternance ?

#### Solution

**IV.B.1)** Dessiner les atomes aux huit sommets et aux six centres de face. Pour placer les autres sans ambiguïté, on peut translater les quatre positions indépendantes du réseau CFC de $(1/4,1/4,1/4)$ en coordonnées réduites. On obtient les centres de quatre des huit petits cubes. Voici le dessin de la maille **par coupes horizontales** ; chaque couple indique $(x/a_d,y/a_d)$ :

| Hauteur $z/a_d$ | Points à dessiner |
|---|---|
| $0$ | quatre coins du carré et son centre |
| $1/4$ | $(1/4,1/4)$ et $(3/4,3/4)$ |
| $1/2$ | milieux des quatre côtés du carré |
| $3/4$ | $(1/4,3/4)$ et $(3/4,1/4)$ |
| $1$ | quatre coins du carré et son centre |

Dans la vue en perspective, on peut relier l’atome $(1/4,1/4,1/4)$ au sommet $(0,0,0)$ et aux centres des trois faces qui contiennent ce sommet. Ces quatre liaisons illustrent la **coordination tétraédrique** ; ce ne sont pas les sommets voisins sur une arête qui sont liés entre eux.

### Q54
> [!INDICATION]
> Déterminer la population en distinguant sommets, faces et intérieur. Pour la tangence, utiliser une liaison effectivement présente dans le dessin précédent.

#### Solution

**IV.B.2)** Les huit coins fournissent un atome en propre, les centres de faces trois, les sites intérieurs quatre. Le total est $Z=8$. Entre le sommet et le premier site tétraédrique, les trois écarts de coordonnées valent $a_d/4$. La distance est donc $a_d\sqrt3/4$. La tangence des sphères de rayon $R$ impose $R=a_d\sqrt3/8$.

La compacité est le volume des huit sphères en propre divisé par le volume du cube :
$$\boxed{\mathcal C=\frac{8}{a_d^3}\,\frac{4\pi}{3}\left(\frac{a_d\sqrt3}{8}\right)^3=\frac{\pi\sqrt3}{16}\simeq0{,}34}.$$
La structure est beaucoup moins compacte qu’un empilement compact, ce qui est cohérent avec quatre voisins seulement.

> [!PIEGE]
> La relation de tangence sur une diagonale de face du CFC compact ne s’applique pas au diamant. Les atomes des sites tétraédriques changent la distance de plus proche voisin.

### Q55
> [!INDICATION]
> Passer d’une masse molaire à la masse d’une maille, puis de son volume à son arête. Il reste encore une étape géométrique pour répondre.

#### Solution

**IV.B.3)** Une maille du diamant contient huit carbones, d’où
$$\rho_d a_d^3=\frac{8M_{\rm C}}{\mathcal N_A}.$$
En employant $M_{\rm C}=12\times10^{-3}\,\mathrm{kg\,mol^{-1}}$ et $\rho_d=3520\,\mathrm{kg\,m^{-3}}$, on trouve $a_d\simeq3{,}56\times10^{-10}\,\mathrm m$. Ce n’est pas encore la longueur d’une liaison. D’après la géométrie de Q54,
$$\boxed{d_{\rm CC}=\frac{\sqrt3}{4}\,a_d\simeq1{,}54\times10^{-10}\,\mathrm m=154\,\mathrm{pm}}.$$
Une distance atomique de l’ordre de l’ångström fournit un contrôle immédiat des conversions d’unités.

**IV.C — Structure cristallographique du graphite et comparaison.** Dans un cristal en couches, on peut raisonner à partir de la masse par unité d’aire d’un seul feuillet : cette méthode évite de confondre la période verticale et la distance entre plans voisins.

### Q56
> [!INDICATION]
> Compter d’abord les atomes d’un pavage plan en nid d’abeille. Chercher ensuite au bout de combien de couches on retrouve la position A.

#### Solution

**IV.C.1)** Dans un feuillet, un cycle de côté égal à la longueur C–C porte six atomes aux sommets, chacun commun à trois cycles. Il correspond donc à deux carbones en propre. On peut aussi choisir un losange primitif de même aire : la population surfacique est la même. L’empilement est ABAB, de sorte que la période verticale contient un feuillet A et un feuillet B en propre. On a ainsi **$Z=2\times2=4$ pour la maille de base d’aire un cycle**.

Si l’on représente le grand prisme hexagonal constitué de trois bases primitives, sa population est douze et son volume triple. Il faut simplement conserver la même base au numérateur du calcul de masse et au dénominateur du calcul de densité.

### Q57
> [!INDICATION]
> Décomposer un hexagone de carbone en triangles équilatéraux. Comparer sa masse surfacique à la masse volumique du graphite.
>
> [!INDICATION]
> La densité fournie est sans dimension. Transformer ses bornes en masses volumiques et vérifier le sens de variation de la distance cherchée.

#### Solution

**IV.C.2)** Six triangles équilatéraux de côté $l=141\,\mathrm{pm}$ forment un hexagone d’aire
$$S=6\,\frac{\sqrt3}{4}l^2\simeq5{,}17\times10^{-20}\,\mathrm{m^2}.$$
Au-dessus d’une telle aire, un feuillet compte deux carbones en propre. Sa masse surfacique est donc $2M_{\rm C}/(\mathcal N_A S)$. En empilant ces feuillets tous les $H$, on obtient la masse volumique
$$\rho_g=\frac{2M_{\rm C}}{\mathcal N_A S H}.$$
On retrouve la même formule en divisant la masse de quatre carbones par le volume de maille $2HS$. Avec la masse volumique de l’eau donnée, les deux bornes de $\rho_g$ sont $2090$ et $2230\,\mathrm{kg\,m^{-3}}$. Puisque $H$ est inversement proportionnel à $\rho_g$, on obtient
$$\boxed{0{,}346\,\mathrm{nm}\lesssim H\lesssim0{,}369\,\mathrm{nm}}.$$

> [!PIEGE]
> La hauteur qui ramène un plan A sur un plan A vaut $2H$. La prendre pour la distance entre voisins introduit un facteur deux.

### Q58
> [!INDICATION]
> Classer les trois distances obtenues ou fournies. Mettre cette comparaison en rapport avec le nombre de voisins et la rigidité selon la direction considérée.

#### Solution

**IV.C.3)** Dans le diamant, les plus proches voisins sont à $154\,\mathrm{pm}$ ; chacun des quatre liens du carbone est une liaison covalente simple, et le réseau se prolonge dans les trois directions. Dans un plan du graphite, chaque carbone a trois voisins à $141\,\mathrm{pm}$ : la liaison est également covalente mais avec une contribution supplémentaire d’électrons $\pi$ délocalisés, cohérente avec une distance plus courte.

Entre plans, l’écart de $346$ à $369\,\mathrm{pm}$ est très supérieur à ces longueurs de liaison. **La cohésion interplan est faible, essentiellement de van der Waals.** Il n’est donc pas contradictoire qu’un feuillet soit difficile à déchirer dans son plan, alors que le cristal de graphite se clive et que ses plans glissent facilement. Dans le diamant, il n’existe pas de séparation analogue entre plans faiblement liés.

**IV.D — Du graphite au graphène.** Les deux dernières questions demandent des arguments qualitatifs. Les informations utiles sont déjà disponibles : hiérarchie des cohésions et nombre d’électrons de valence du carbone.

### Q59
> [!INDICATION]
> Lors du pelage, comparer les surfaces que l’on peut séparer plutôt que de raisonner sur la résistance d’un atome isolé. Suivre aussi l’étape finale de transfert.

#### Solution

**IV.D.1)** Quand le ruban adhère au bloc, plusieurs séparations sont possibles : décoller proprement la colle, séparer deux plans de graphite ou déchirer le réseau covalent d’un plan. La dernière voie demande de rompre des liaisons fortes. Si l’adhésion du ruban au bloc est suffisante par rapport à la faible cohésion interplan, le pelage **détache une lamelle qui reste sur le ruban**.

En appuyant cette lamelle contre un autre morceau d’adhésif puis en écartant les rubans, on peut de nouveau séparer des feuillets. En répétant l’opération, certains fragments deviennent des monocouches, sans qu’il soit nécessaire que chaque séparation divise exactement le nombre de plans par deux. Enfin, un contact avec un support lisse, puis un dernier pelage dans des conditions d’adhésion favorables, peuvent laisser la monocouche sur le support. C’est le **contraste entre les énergies de séparation** qui rend plausible la séquence de la figure 10.

### Q60
> [!INDICATION]
> Après formation de trois liaisons dans le plan, faire le bilan des quatre électrons de valence du carbone. Une orbitale peut-elle contribuer à une liaison étendue sur plusieurs sites ?

#### Solution

**IV.D.2)** Dans la structure trigonale plane, chaque carbone forme trois liaisons $\sigma$ avec ses trois voisins. Il reste par carbone un électron dans une orbitale perpendiculaire au feuillet. Le recouvrement de ces orbitales voisines donne un système **$\pi$ délocalisé** : les électrons correspondants ne sont pas enfermés dans une liaison localisée entre une seule paire d’atomes. Ils peuvent ainsi participer au transport de charge le long du feuillet. Cette distinction explique simplement la conductivité du graphène, alors que dans le diamant les quatre directions de valence participent au réseau des liaisons simples.

## Bilan

- **Travail d’une force :** déplacer le point d’application, puis projeter sur la direction de la force. Déplacer uniquement le front de pelage donnerait un bilan faux.
- **Mouvement par phases :** résoudre chaque équation avec sa loi de frottement, vérifier le domaine de validité, puis raccorder position et vitesse. Un portrait de phase permet de voir l’arrêt que le graphe de position fait à peine apparaître.
- **Équilibre chimique :** la température fixe $K$ ; une perturbation de pression ou de composition agit à travers $Q$. Toujours distinguer pression totale fixée et volume fixé.
- **Interférences :** conserver la phase relative, compter en $1/\lambda$, et ne pas attribuer un ordre absolu à une raie sans information supplémentaire. Dans une mesure par extinction, la bande réellement détectée fait partie des données utiles.
- **Cristallographie :** associer un comptage d’atomes à un volume bien défini. Comparer ensuite les distances permet de relier la maille, les liaisons, la conduction et le comportement mécanique du matériau.
