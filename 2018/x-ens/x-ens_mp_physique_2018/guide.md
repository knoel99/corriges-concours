# X-ENS MP — Physique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Pourquoi rétrécir d’abord la tuyère d’un moteur dont on veut accélérer les gaz ?** L’étude du dispositif de propulsion d’Ariane 5 relie cette question à la célérité du son dans le gaz, puis au débit et à la poussée. L’axe $Ox$ suit le jet. Le sens de la poussée lui est opposé.

- **Partie 1 (Q1 à Q7)** — Comparer un modèle d’agitation moléculaire et l’écoulement réel à l’entrée.
- **Partie 2 (Q8 à Q12)** — Déterminer le sens de variation de la vitesse par un bilan de masse et la dynamique.
- **Partie 3 (Q13 à Q22)** — Intégrer une équation différentielle et suivre le trajet du gaz sur une courbe à deux branches.
- **Partie 4 (Q23 et Q24)** — Trouver la section du col à l’amorçage.
- **Partie 5 (Q25 à Q35)** — Relier la détente à l’énergie du jet et à la pression extérieure.
- **Partie 6 (Q36 à Q41)** — Passer de la géométrie d’un canal au débit, puis de la courbe de vol à la poussée.

**Organisation des quatre heures.** Les 41 questions sont courtes, mais la difficulté se concentre dans le passage d’un graphe à l’autre. On peut réserver une heure aux deux premières parties, une heure aux parties 3 et 4, une heure à la partie 5 et les trois derniers quarts d’heure aux propulseurs d’appoint. Il reste un quart d’heure pour contrôler les signes et les unités. En cas de blocage, les relations (5), (6), (8) et (9) sont fournies. Les Q25, Q34 à Q36 et la lecture de la Q41 restent accessibles indépendamment de l’intégration de la Q17.

**Sans calculatrice.** Le sujet demande un chiffre significatif pour les résultats numériques. Pour passer d’une figure à l’autre, conserver la position lue sur l’axe. Un arrondi trop tôt déplace fortement le point sur une branche très pentue.

## 1 — Analyse préliminaire

**Rappel de cours.** Un débit massique est une masse traversant une surface par unité de temps. Dans un écoulement uniforme normal à cette surface, le volume qui la traverse pendant $\mathrm dt$ est celui d’un cylindre de base $A$ et de longueur $v\,\mathrm dt$. À l’échelle moléculaire, la vitesse comporte aussi une part aléatoire, qui contribue à la pression.

### Q1
> [!INDICATION]
> Suivre pendant une durée très courte la fusée et la masse de gaz qui va s’en séparer.

> [!INDICATION]
> Se placer dans un référentiel galiléen ayant la vitesse initiale de la fusée. Quelle quantité de mouvement le gaz emporte-t-il dans ce référentiel ?

#### Solution

Pendant $\mathrm dt$, la masse $D\,\mathrm dt$, initialement embarquée, acquiert par rapport à la fusée la vitesse $v_s\vec e_x$. Dans un référentiel galiléen instantanément comobile, sa variation de quantité de mouvement due à l’éjection vaut, au premier ordre, $D\,\mathrm dt\,v_s\vec e_x$. Par réaction, la fusée subit la poussée

$$\boxed{\vec F=-D v_s\vec e_x}$$

On néglige ici le terme de pression à la sortie, nul si le jet est à la pression ambiante. On notera $F$ la norme de la poussée.

On peut vérifier que la vitesse du lanceur ne doit pas intervenir. Dans un référentiel où le lanceur se déplace à la vitesse $\vec V$, la masse éjectée possédait déjà la quantité de mouvement $D\,\mathrm dt\,\vec V$. En la retranchant de la quantité de mouvement finale, on retrouve seulement le terme lié à la vitesse relative.

> [!METHODE]
> Pour un système qui perd de la masse, garder provisoirement dans le système fermé la matière qui vient de le quitter. Le bilan de quantité de mouvement fait alors apparaître la vitesse relative d’éjection.

### Q2
> [!INDICATION]
> Distinguer la vitesse moyenne des molécules et la moyenne du carré de leur vitesse.

> [!INDICATION]
> Appliquer l’équipartition aux seules composantes du mouvement du centre de masse de chaque molécule. Relier ensuite la masse d’une molécule à la masse molaire.

#### Solution

On suppose le gaz parfait à l’équilibre thermique local et le mouvement d’ensemble négligeable dans la chambre. Pour une molécule de masse $m$, l’équipartition appliquée aux trois composantes de translation donne

$$\frac{m}{2}\langle\vec v^{\,2}\rangle=\frac{3}{2}k_{\mathrm B}T_0$$

Puisque $k_{\mathrm B}/m=r$, on en déduit la moyenne du carré de la vitesse

$$\boxed{\langle\vec v^{\,2}\rangle=3rT_0}$$

La vitesse quadratique moyenne proprement dite est donc $v_{\mathrm{th}}=\sqrt{3rT_0}$.

L’isotropie implique que les trois moyennes des carrés des composantes sont égales. Par exemple,

$$\langle v_x^2\rangle=\frac{k_{\mathrm B}T_0}{m}$$

Les rotations et les vibrations de la molécule peuvent contribuer à son énergie interne. Elles ne figurent pas dans la vitesse de translation de son centre de masse.

### Q3
> [!INDICATION]
> Commencer par évaluer la masse qui traverserait $A_0$ en une seconde dans la situation fictive.

> [!INDICATION]
> Faire intervenir la loi des gaz parfaits après avoir écrit le flux de quantité de mouvement.

#### Solution

Dans l’expérience de pensée proposée, toute la vapeur traverse $A_0$ à la vitesse dirigée $v_{\mathrm{th}}$. Le débit correspondant est $D_{\mathrm{th}}=\rho_0 A_0 v_{\mathrm{th}}$. La norme du flux de quantité de mouvement vaut donc

$$F_{\mathrm{th}}=\rho_0 A_0 v_{\mathrm{th}}^2$$

Avec $\rho_0 rT_0=P_0$, il vient

$$\boxed{F_{\mathrm{th}}=3P_0 A_0}$$

La première puissance de la vitesse vient de la longueur de la tranche de vapeur qui sort en une seconde. La seconde vient de la quantité de mouvement par unité de masse transportée par cette tranche.

> [!PIEGE]
> Dans le scénario idéal, on impose à la fois la masse volumique, la section et la vitesse. Imposer aussi le débit réel donnerait quatre contraintes incompatibles.

### Q4
> [!INDICATION]
> Comparer la force obtenue à celle qu’il faut compenser juste pour quitter le sol. Vérifier aussi le débit qu’exigerait cette situation.

#### Solution

Le produit de la pression par la section a la dimension d’une force. Avec $P_0=110\times10^5\ \mathrm{Pa}$ et $A_0\simeq 0{,}196\ \mathrm{m^2}$, la formule précédente donne

$$\boxed{F_{\mathrm{th}}\simeq 6\times10^6\ \mathrm N}$$

Le poids initial $m_{F0}g$ vaut environ $8\times10^6\ \mathrm N$ pour $g\simeq 10\ \mathrm{m\,s^{-2}}$. **Même cette poussée fictive ne suffirait pas au décollage.** En outre, le débit $\rho_0 A_0\sqrt{3rT_0}$ atteindrait environ $3\times10^3\ \mathrm{kg\,s^{-1}}$, très au-delà des $250\ \mathrm{kg\,s^{-1}}$ disponibles.

Pour comparer les ordres de grandeur, on peut faire le quotient avant arrondi.

$$\frac{F_{\mathrm{th}}}{m_{F0}g}\simeq 0{,}8$$

La difficulté de cette hypothèse idéale apparaît déjà au niveau moléculaire. Dans un gaz au repos, les contributions des vitesses opposées s’annulent dans la moyenne vectorielle, même si la moyenne des carrés est grande.

### Q5
> [!INDICATION]
> Choisir une loi de Laplace faisant intervenir directement la pression et la masse volumique.

> [!INDICATION]
> La dériver avant d’utiliser la loi des gaz parfaits.

#### Solution

La détente est adiabatique et réversible. Pour un gaz parfait à $\gamma$ constant, la loi de Laplace donne $P\rho^{-\gamma}=\mathrm{Cste}$. Sa différentiation le long de l’isentrope fournit

$$\frac{\mathrm dP}{\mathrm d\rho}=\gamma\frac P\rho$$

En utilisant l’équation d’état, on obtient

$$\boxed{c^2=\gamma rT}$$

On peut contrôler le facteur $\gamma$ en comparant à une compression isotherme. À température fixée, la même dérivée vaudrait seulement $rT$. Une compression adiabatique accroît aussi la température et produit donc une augmentation plus forte de la pression.

> [!PIEGE]
> Une dérivée de pression par rapport à la masse volumique dépend de la transformation suivie. Indiquer ce qui reste constant avant de dériver.

### Q6
> [!INDICATION]
> Quelle masse de vapeur traverse la section d’entrée pendant $\mathrm dt$ ? Comparer à ce que fournit réellement la chambre.

#### Solution

En régime permanent, le débit produit dans la chambre traverse la section d’entrée. Ainsi $D=\rho_0 A_0v_0$. L’équation d’état fournit $\rho_0=P_0/(rT_0)$, d’où

$$\boxed{v_0=\frac{DrT_0}{P_0 A_0}}$$

$$\boxed{v_0\simeq 2\times10^2\ \mathrm{m\,s^{-1}}}$$

Pour l’application numérique, $\rho_0$ est de l’ordre de $7\ \mathrm{kg\,m^{-3}}$. Un mètre de conduit à la section d’entrée contient donc un peu plus d’un kilogramme de vapeur. La vitesse obtenue est compatible avec le débit annoncé.

### Q7
> [!INDICATION]
> Comparer deux vitesses mesurées au même endroit. Pour les lectures sur les figures suivantes, garder une décimale supplémentaire dans le calcul.

#### Solution

On divise la vitesse d’entrée par la célérité à la même température.

$$M_0=\frac{DrT_0}{P_0A_0c_0}$$

Avec $c_0\simeq 1\,450\ \mathrm{m\,s^{-1}}$, on trouve

$$\boxed{M_0\simeq 1\times10^{-1}}$$

L’écoulement est **subsonique**. On garde l’abscisse $0{,}13$ pour les lectures graphiques.

Un calcul direct, qui évite l’arrondi prématuré de $v_0$, consiste à simplifier $c_0$ dans l’expression du Mach.

$$M_0=\frac{D}{P_0 A_0}\sqrt{\frac{rT_0}{\gamma}}$$

Le rapport de $D$ à $P_0 A_0$ a la dimension de l’inverse d’une vitesse.

## 2 — Relation de Hugoniot

**Rappel de cours.** Un écoulement stationnaire a des grandeurs indépendantes du temps en chaque point. Une particule fluide peut pourtant accélérer en passant d’une section à l’autre. On utilise maintenant $\mathrm d$ pour comparer deux sections voisines dans le sens de l’écoulement.

### Q8
> [!INDICATION]
> Délimiter un volume de contrôle fixe par deux sections quelconques et la paroi de la tuyère. Y faire le bilan de masse.

#### Solution

Entre deux sections fixes de la tuyère, il n’y a ni source de masse ni flux à travers la paroi. La masse contenue dans ce volume est constante en régime stationnaire. Les débits traversant les deux sections sont donc égaux. Les grandeurs étant uniformes sur chaque section et la vitesse normale à celle-ci,

$$\boxed{\rho(x)v(x)A(x)=D}$$

Plus explicitement, pour une masse $m_{12}$ entre deux sections, la conservation s’écrit

$$\frac{\mathrm dm_{12}}{\mathrm dt}=\rho_1v_1 A_1-\rho_2v_2 A_2$$

C’est le membre de gauche qui s’annule en régime permanent.

### Q9
> [!INDICATION]
> Différentier le produit constant obtenu à la question précédente.

> [!INDICATION]
> La dynamique relie la pression à la vitesse. Quelle autre relation permet d’éliminer la masse volumique ?

#### Solution

La différentielle logarithmique du débit donne

$$\frac{\mathrm d\rho}{\rho}+\frac{\mathrm dv}{v}+\frac{\mathrm dA}{A}=0$$

En substituant $\mathrm dP=c^2\mathrm d\rho$ dans l’équation dynamique $\rho v\,\mathrm dv=-\mathrm dP$, on obtient

$$\frac{\mathrm d\rho}{\rho}=-\frac{v^2}{c^2}\frac{\mathrm dv}{v}$$

Il reste la **relation de Hugoniot**

$$\boxed{\frac{\mathrm dA}{A}=(M^2-1)\frac{\mathrm dv}{v}}$$

Le mécanisme du changement de signe se lit dans le bilan de masse. Quand la vitesse augmente, la masse volumique diminue. Si $M<1$, la baisse relative de densité est plus petite que le gain relatif de vitesse. Il faut donc réduire la section pour conserver le débit. Si $M>1$, la baisse de densité l’emporte.

> [!METHODE]
> Dans un bilan de débit compressible, conserver le terme de densité jusqu’au bout. L’omettre reviendrait à appliquer à tous les Mach la règle des écoulements incompressibles.

### Q10
> [!INDICATION]
> À partir du Mach d’entrée, construire un tableau des signes des variations de section et de vitesse. Examiner d’abord la première portion de chacun des trois profils.

#### Solution

À l’entrée, $M_0<1$. Les variations de section et de vitesse ont des signes opposés. **Le divergent seul (a) freine donc le gaz.** Le convergent (b) l’accélère, mais ne permet d’atteindre au mieux que le régime sonique en sortie. Pour accélérer au-delà, il faut le convergent-divergent (c).

On peut maintenant associer chaque forme de conduit au régime dans lequel elle accélère le gaz.

- **En régime subsonique**, une augmentation de section ralentit le gaz. Le convergent simple convient donc si l’on demande seulement un gain de vitesse dans ce régime.
- **En régime supersonique**, une augmentation de section accélère le gaz. La tuyère de Laval réunit les deux géométries dans l’ordre voulu.

### Q11
> [!INDICATION]
> Raisonner séparément de chaque côté du col. Dans le divergent, examiner les deux signes possibles du facteur qui multiplie la variation relative de vitesse.

> [!INDICATION]
> À quel endroit la section peut-elle avoir la dérivée imposée par le franchissement du régime sonique ?

#### Solution

Dans le convergent, $\mathrm dA<0$ et la vitesse augmente. Au col, la section est minimale. Dans le divergent, $\mathrm dA>0$ et deux évolutions sont possibles.

- Si l’écoulement reste subsonique, la vitesse **passe par un maximum au col puis décroît**.
- Si l’écoulement devient supersonique, la vitesse **continue de croître**.

Au franchissement régulier de Mach 1, la relation de Hugoniot impose une dérivée nulle de la section. **L’amorçage exige le passage par Mach 1 au col, de la branche subsonique à la branche supersonique.**

Sur les deux profils de vitesse, la verticale en pointillés repère le col.

```text
  Reste subsonique            Franchit Mach 1
v ^                         v ^                /
  |         .--.              |              _/
  |       .' :  '.            |            _/
  |     .'   :    '.          |          _/:
  | __.'     :      '--       |      ___/  :
  |          :                | ____/      :
  +----------+--------> x     +------------+-----> x
            col                           col
```

La condition au col est nécessaire. Pour trancher entre les deux tracés, il faut encore savoir quelle branche est suivie dans le divergent. La Q20 montrera comment lire ce choix sur la courbe de section en fonction du Mach.

> [!PIEGE]
> Au point sonique, diviser par $M^2-1$ fait perdre le cas que l’on cherche à étudier. Conserver le facteur devant la dérivée de vitesse et examiner d’abord la dérivée de section.

### Q12
> [!INDICATION]
> Appliquer la relation de Hugoniot en imposant à la fois une section croissante et une accélération. Préciser la vitesse à laquelle se rapporte le Mach.

#### Solution

Pour avoir simultanément $\mathrm dA>0$ et $\mathrm dv>0$, il faut **un écoulement supersonique dans le divergent**. Le gaz doit donc y parvenir déjà supersonique, ou à Mach 1 si l’entrée joue le rôle de col sonique. Le nombre de Mach en cause est celui du gaz par rapport à la tuyère.

Un même appareil peut être dans des régimes différents à l’extérieur et à l’intérieur de son moteur. Pour appliquer la relation de la Q9, il faut utiliser la vitesse et la température du même élément de gaz.

## 3 — Dépendance des grandeurs avec le nombre de Mach

**Rappel de cours.** Pour une grandeur positive, une différentielle logarithmique mesure une variation relative. Dans un produit de puissances, chaque exposant devient le coefficient de la variation relative correspondante. Ici, cela permet d’éliminer successivement la température et la vitesse au profit du seul nombre de Mach.

### Q13
> [!INDICATION]
> Écrire la célérité comme une puissance de la température et prendre la différentielle logarithmique du quotient définissant le Mach.

#### Solution

Par définition, $M=v/\sqrt{\gamma rT}$. Comme $\gamma$ et $r$ sont constants, la différentiation logarithmique donne

$$\boxed{\frac{\mathrm dM}{M}=\frac{\mathrm dv}{v}-\frac12\frac{\mathrm dT}{T}}$$

En effet, la célérité obéit à

$$\frac{\mathrm dc}{c}=\frac{1}{2}\frac{\mathrm dT}{T}$$

Une accélération et un refroidissement contribuent donc tous les deux à l’augmentation du Mach.

### Q14
> [!INDICATION]
> Choisir la forme de la loi de Laplace qui relie $T$ et $P$. Puis diviser l’équation (4) par la pression.

> [!INDICATION]
> Introduire $v^2$ au numérateur en faisant apparaître la différentielle logarithmique de la vitesse.

#### Solution

La loi de Laplace et l’équation d’état impliquent que $TP^{(1-\gamma)/\gamma}$ est constant. Ainsi

$$\frac{\mathrm dT}{T}=\frac{\gamma-1}{\gamma}\frac{\mathrm dP}{P}$$

La relation (4), avec $P=\rho rT$, fournit

$$\frac{\mathrm dP}{P}=-\gamma M^2\frac{\mathrm dv}{v}$$

On en déduit

$$\boxed{\frac{\mathrm dv}{v}=-\frac{1}{(\gamma-1)M^2}\frac{\mathrm dT}{T}}$$

Pour détailler la deuxième étape, on divise (4) par $P$ et on multiplie le numérateur et le dénominateur de la fraction de droite par $v$.

$$\frac{\mathrm dP}{P}=-\frac{v^2}{rT}\frac{\mathrm dv}{v}$$

Or le facteur $v^2/(rT)$ vaut $\gamma M^2$. Le signe se vérifie physiquement. Quand le gaz accélère, la pression diminue par la relation (4) et la température diminue par la loi de Laplace.

> [!METHODE]
> Pour retrouver la loi de Laplace sous une autre forme, repartir de $P\rho^{-\gamma}$ et remplacer $\rho$ par $P/(rT)$. Cette opération permet de reconstituer le signe de l’exposant de $P$.

### Q15
> [!INDICATION]
> Commencer par exprimer la variation relative de Mach à l’aide de celle de la vitesse seule. Revenir ensuite à la relation (5).

#### Solution

En éliminant $\mathrm dT/T$ entre les deux résultats précédents, on trouve

$$\frac{\mathrm dM}{M}=\left(1+\frac{\gamma-1}{2}M^2\right)\frac{\mathrm dv}{v}$$

On pose

$$\boxed{\alpha=\frac{\gamma-1}{2}}$$

Cette constante est positive. En reportant dans la relation de Hugoniot, il vient

$$\boxed{\frac{\mathrm dA}{A}=\frac{M^2-1}{1+\alpha M^2}\frac{\mathrm dM}{M}}$$

Le facteur $1+\alpha M^2$ est strictement positif. Ainsi $M$ et $v$ varient toujours dans le même sens dans cette détente, même si leur rapport change. On pourra réutiliser les conclusions de la Q11 pour lire les graphes en fonction du Mach.

### Q16
> [!INDICATION]
> Chasser les dénominateurs de l’identité (7), puis lire les coefficients des puissances successives de $M$.

#### Solution

Après multiplication de la décomposition (7) par $M(1+\alpha M^2)$, on doit avoir identiquement

$$M^2-1=C_1+C_2 M+(\alpha C_1+C_3)M^2$$

L’identification des trois coefficients donne

$$\boxed{(C_1,C_2,C_3)=(-1,0,1+\alpha)}$$

Le terme constant fixe d’abord $C_1$. L’absence de terme en $M$ impose ensuite $C_2=0$. Le coefficient de $M^2$ contient la contribution de la première fraction, d’où le terme supplémentaire $\alpha$ dans $C_3$.

### Q17
> [!INDICATION]
> Intégrer entre l’entrée et un point courant pour ne manipuler que des logarithmes de rapports sans dimension.

> [!INDICATION]
> Dans la deuxième fraction de (7), comparer le numérateur à la dérivée du dénominateur. Après exponentiation, vérifier la normalisation en zéro.

#### Solution

On intègre entre l’entrée et la section considérée. Le second terme de la décomposition est proportionnel à la dérivée logarithmique de $1+\alpha M^2$. Avec $\beta=(1+\alpha)/(2\alpha)$, on obtient

$$\ln\frac{A}{A_0}=-\ln\frac{M}{M_0}+\beta\ln\frac{1+\alpha M^2}{1+\alpha M_0^2}$$

Par exponentiation et regroupement,

$$\boxed{A f(M)=A_0 f(M_0)}$$

$$\boxed{f(M)=\frac{M}{(1+\alpha M^2)^\beta}}$$

Le dénominateur tend vers 1 à l’origine, ce qui assure la normalisation demandée.

Pour vérifier l’intégration, décomposons la différentielle obtenue avant de prendre la primitive.

$$\frac{\mathrm dA}{A}=-\frac{\mathrm dM}{M}+\frac{1+\alpha}{2\alpha}\frac{\mathrm d(1+\alpha M^2)}{1+\alpha M^2}$$

Ajouter une constante à la primitive reviendrait à multiplier $f$ par un facteur constant. La condition sur $f(M)/M$ élimine cette liberté.

> [!PIEGE]
> Pour passer de la primitive à l’invariant, isoler $A/A_0$ et vérifier le comportement à petit Mach. Confondre $f(M)$ et $1/f(M)$ ferait tendre l’aire vers zéro lorsque le Mach tend vers zéro.

### Q18
> [!INDICATION]
> Exploiter la constance du produit établi à la Q17. La relation (6) donne déjà le signe d’une dérivée logarithmique.

#### Solution

La dérivée logarithmique de $f$ est l’opposée de celle de $A$ par rapport à $M$.

$$\frac{f'(M)}{f(M)}=\frac{1-M^2}{M(1+\alpha M^2)}$$

Sur l’axe des Mach positifs, $f$ est positive. Elle croît sur $]0,1[$ puis décroît sur $]1,+\infty[$. **Son unique maximum est atteint pour $M=1$**, avec $f(1)=(1+\alpha)^{-\beta}$.

On peut aussi observer que $f(M)$ tend vers zéro aux deux extrémités du domaine. À grand Mach, la puissance dominante de $M$ est $1-2\beta$, qui vaut $-1/\alpha$ et est donc négative.

### Q19
> [!INDICATION]
> Passer du graphe de $f$ à celui de son inverse multiplicatif. Pour les extrémités, garder le terme dominant du dénominateur de $f$.

> [!INDICATION]
> Pour placer l’étoile, se demander à quelle branche appartient le gaz à l’entrée.

#### Solution

Notons $K=A_0 f(M_0)$. La courbe $A=K/f(M)$ décroît de l’infini jusqu’au minimum $A_*=K/f(1)$, puis remonte à l’infini. En effet, $A$ est équivalente à $K/M$ à l’origine et à $K\alpha^\beta M^{1/\alpha}$ à l’infini. L’étoile est sur la branche subsonique.

```text
 A
 ^  \                                /
 |   \                              /
A0 - -*                            /
 |     \                         _/
 |      \                      _/
 |       \__               ___/
A* - - - - - '----o-------'
 |    :           :
 +----+-----------+-------------------> M
      M0          1
```

Une droite horizontale située au-dessus de $A_*$ coupe la courbe en deux points. La seule connaissance d’une section ne suffit donc pas à connaître le Mach. L’histoire de l’écoulement détermine le choix de l’intersection.

### Q20
> [!INDICATION]
> Déplacer une horizontale représentant la section locale. Partir de l’étoile et suivre par continuité l’intersection avec la courbe.

> [!INDICATION]
> Comparer la hauteur minimale atteinte par cette horizontale au minimum de la courbe de la Q19.

#### Solution

Depuis l’étoile, le point descend vers la droite dans le convergent. Notons $A_c$ la section géométrique au col. Trois cas se présentent.

- **$A_c>A_*$**. Le point rebrousse chemin avant le minimum et remonte vers la gauche dans le divergent. Tout le parcours est subsonique.
- **$A_c=A_*$**. Le point atteint le minimum. Il remonte vers la droite pour la tuyère amorcée. Un retour sur la branche gauche décrit le cas limite sans passage au supersonique.
- **$A_c<A_*$**. La courbe ne comporte aucun point à cette section. Le débit et les autres données d’entrée ne peuvent être maintenus simultanément dans le modèle stationnaire choisi.

Dans le cas d’égalité, le retour à gauche doit s’entendre comme la limite des parcours entièrement subsoniques. Pour un col dont la section a un minimum quadratique, ce retour donnerait une pointe sur le graphe de $M(x)$. Le passage régulier et accéléré se fait vers la droite.

> [!METHODE]
> Tracer une flèche sur chaque branche parcourue. Un minimum de section sur la tuyère correspond soit à un aller-retour sur une branche, soit au passage d’une branche à l’autre au point où elles se rejoignent.

### Q21
> [!INDICATION]
> Ne pas confondre l’abscisse du graphique de la Q19 et la distance parcourue par le gaz. Suivre le sens de variation du Mach avant et après le col.

#### Solution

Dans une tuyère amorcée, le point parcourt la courbe précédente **toujours vers la droite**. Le nombre de Mach croît depuis $M_0$, franchit 1 au col et continue de croître dans le divergent.

```text
M
^                                  /
|                              ___/
|                          ___/
1 - - - - - - - - - - - o - - - - - -
|                    __/:
|                ___/   :
M0 *____________/       :
+-----------------------+-----------> x
                       col
```

**Pourquoi le tracé peut-il traverser le niveau sonique avec une pente non nulle ?** La relation de la Q15 donne au voisinage de 1, à l’ordre dominant,

$$\frac{1}{A}\frac{\mathrm dA}{\mathrm dM}\simeq \frac{2(M-1)}{1+\alpha}$$

En intégrant au voisinage du col, on trouve

$$\frac{A-A_c}{A_c}\simeq\frac{(M-1)^2}{1+\alpha}$$

Si l’écart de section est proportionnel à $(x-x_c)^2$, le passage de gauche à droite correspond à un écart $M-1$ proportionnel à $x-x_c$. L’annulation de la pente de la section n’impose donc aucune tangente horizontale au Mach sonique.

### Q22
> [!INDICATION]
> Distinguer ce que fixe la géométrie et ce que fixe la condition d’entrée. Quelle constante de la Q17 change quand on modifie le Mach initial ?

> [!INDICATION]
> Comparer le nouveau minimum de la courbe aire–Mach à la section réelle du col, puis utiliser la Q20.

#### Solution

Si $M'_0<M_0$, la constante $K'=A_0 f(M'_0)$ est inférieure à $K$. La nouvelle section critique $K'/f(1)$ est donc inférieure à la section du col, inchangée. Le gaz reste **subsonique**, avec un maximum de Mach inférieur à 1 et une tangente horizontale au col. La courbe en pointillés reste sous le premier tracé.

```text
M
^                                  /
|                              ___/
|                          ___/
1 - - - - - - - - - - - o - - - - - -
|                    __/:
|                ___/ . : .
M0 *____________/  .    :    .
M'0* . . . . . . .      :       . . .
+-----------------------+-----------> x
                       col
```

Au nouveau maximum, le Mach est strictement inférieur à 1. Dans l’équation (6), le facteur de $\mathrm dM/M$ est alors non nul. La dérivée de la section s’annulant au col, celle du Mach s’y annule aussi. C’est la différence avec le passage sonique de la Q21.

## 4 — Caractérisation de la situation au col

La section $A_c$ est celle du col matériel. La valeur $A_*$ se déduit des conditions d’entrée. Pour décider si la tuyère peut fonctionner comme prévu, il faut comparer ces deux aires.

### Q23
> [!INDICATION]
> Écrire le même invariant à l’entrée et au col. Examiner quelles données subsistent dans le quotient.

#### Solution

À l’amorçage, $A_c f(1)=A_0 f(M_0)$, donc

$$\boxed{k_{c0}=M_0\left(\frac{1+\alpha}{1+\alpha M_0^2}\right)^\beta}$$

Puisque $f(M_0)<f(1)$, ce rapport est inférieur à 1. **Le Mach d’entrée et la nature du gaz imposent un unique rapport de sections** pour que le col soit sonique. Pour un petit Mach d’entrée, ce rapport est pratiquement proportionnel à $M_0$.

Plus précisément, pour $M_0$ petit on peut remplacer le facteur $1+\alpha M_0^2$ par 1 dans le quotient. Il vient

$$k_{c0}\simeq (1+\alpha)^\beta M_0$$

Le facteur restant est sans dimension. On vérifie aussi que lorsque le Mach d’entrée tend vers 1, la restriction nécessaire tend à disparaître.

### Q24
> [!INDICATION]
> Sur la figure 2, commencer par repérer le point d’entrée. Lire attentivement l’ordre des sections dans le rapport porté en ordonnée.

#### Solution

À l’abscisse d’entrée voisine de $0{,}13$, la branche gauche de la figure 2 donne $A_0/A_c$ voisin de $4{,}6$. Il faut inverser cette ordonnée.

$$\boxed{k_{c0}\simeq 2\times10^{-1}}$$

La section cherchée est $A_c=k_{c0} A_0$, soit

$$\boxed{A_c\simeq 4\times10^{-2}\ \mathrm{m^2}}$$

La pente de la courbe est forte dans cette zone. Pour contrôler la lecture sans calculatrice, on peut utiliser $\alpha=0{,}15$ et $\beta=23/6$ dans l’approximation de la Q23. Le facteur $(1+\alpha)^\beta$ est proche de $1{,}15^4$, ce qui donne bien un rapport de sections un peu supérieur à un cinquième.

> [!PIEGE]
> Un contrôle géométrique détecte une inversion de rapport. Dans le convergent la section au col est inférieure à la section d’entrée.

## 5 — Adaptation en pression

**Rappel de cours.** Dans un bilan d’énergie en système ouvert, l’enthalpie massique $h$ inclut le travail des forces de pression lié au passage du fluide. Pour un gaz parfait à capacités constantes, la relation de Mayer s’écrit $c_p-c_v=r$. Elle se combine à $\gamma=c_p/c_v$.

### Q25
> [!INDICATION]
> Au bord de chaque jet, déterminer de quel côté la pression doit être la plus forte pour expliquer la déviation observée. Puis reprendre les définitions du sujet.

#### Solution

La frontière du domaine grisé indique dans quel sens le jet se déforme à la sortie.

- **a) Régime adapté.** Le jet garde sa largeur, car $P_s=P_e$.
- **b) Régime sur-détendu.** Le jet se resserre sous l’effet de la pression extérieure, car $P_s<P_e$.
- **c) Régime sous-détendu.** Le jet s’élargit en poursuivant sa détente dans l’atmosphère, car $P_s>P_e$.

On peut aussi raisonner à partir de la pression qu’il reste à perdre. Quand le gaz sort à une pression trop élevée, il lui reste à se détendre hors de la tuyère. C’est ce qui justifie le préfixe « sous » dans le cas c.

### Q26
> [!INDICATION]
> Transformer la variation relative de vitesse en variation de l’énergie cinétique par unité de masse.

> [!INDICATION]
> Identifier le coefficient de la variation de température à l’aide de la relation de Mayer.

#### Solution

On multiplie l’équation de la Q14 par $v^2$ et on remplace $v^2/M^2$ par $\gamma rT$. On trouve

$$\boxed{\frac{\gamma r}{\gamma-1}\,\mathrm dT+v\,\mathrm dv=0}$$

Pour ce gaz parfait, la capacité thermique massique à pression constante est $c_p=\gamma r/(\gamma-1)$. Avec $\mathrm dh=c_p\,\mathrm dT$, l’équation traduit la **conservation de l’enthalpie totale massique** dans l’écoulement adiabatique sans travail utile, à pesanteur négligée.

$$\boxed{h+\frac{v^2}{2}=\mathrm{Cste}}$$

Les deux termes ont la même unité, le joule par kilogramme. Sur une portion de tuyère, l’intégration entre les sections 1 et 2 donne directement

$$\frac{v_2^2-v_1^2}{2}=c_p(T_1-T_2)$$

Cette forme fait apparaître la conversion d’une baisse d’enthalpie en gain d’énergie cinétique.

### Q27
> [!INDICATION]
> Dans la relation de la Q13, isoler la variation relative de vitesse. Multiplier par $v^2$ avant de remplacer la vitesse par sa définition en fonction de $M$.

> [!INDICATION]
> Regrouper les termes en $\mathrm dT$ et en $\mathrm dM$ pour reconnaître la dérivée d’un produit.

#### Solution

D’après la Q13, en remplaçant à nouveau $v^2$ par $\gamma rTM^2$,

$$v\,\mathrm dv=\gamma r\left(TM\,\mathrm dM+\frac{M^2}{2}\,\mathrm dT\right)$$

En reportant dans la Q26 et en divisant par $c_p$, on reconnaît la différentielle d’un produit.

$$(1+\alpha M^2)\,\mathrm dT+2\alpha TM\,\mathrm dM=0$$

Ainsi,

$$\boxed{T(1+\alpha M^2)=T_0(1+\alpha M_0^2)}$$

Une autre manière de contrôler la constante est de diviser l’enthalpie totale de la Q26 par $c_p$, en choisissant $h=c_p T$ comme référence. Le terme cinétique devient

$$\frac{v^2}{2c_p}=\frac{\gamma-1}{2}TM^2$$

On retrouve le produit de la question. Sa valeur est la température qu’atteindrait le gaz ramené au repos par décélération adiabatique sans travail utile.

> [!PIEGE]
> Les données indicées par 0 sont celles de l’entrée, où le gaz est déjà en mouvement. Ne remplacer la température totale par $T_0$ qu’après avoir estimé le terme cinétique d’entrée.

### Q28
> [!INDICATION]
> Éliminer la température entre la loi de Laplace et l’invariant précédent. Contrôler le sens de variation de la pression.

#### Solution

Le long de l’isentrope, la loi de Laplace s’écrit

$$\frac{P}{P_0}=\left(\frac{T}{T_0}\right)^{\gamma/(\gamma-1)}$$

La relation précédente conduit donc à

$$\boxed{P(1+\alpha M^2)^{\gamma/(\gamma-1)}=P_0(1+\alpha M_0^2)^{\gamma/(\gamma-1)}}$$

Pour reporter un point sur la figure 4, il est commode d’écrire la loi sous forme de rapport.

$$\frac{P}{P_0}=\left(\frac{1+\alpha M_0^2}{1+\alpha M^2}\right)^{\gamma/(\gamma-1)}$$

À l’entrée, on retrouve bien l’ordonnée 1. L’exposant étant positif, la pression décroît lorsque le Mach augmente.

### Q29
> [!INDICATION]
> Appliquer la condition d’adaptation à la relation de la Q28, puis inverser la puissance avant d’isoler $M_s^2$.

> [!INDICATION]
> Pour choisir les termes négligeables, estimer le rapport des pressions après élévation à la puissance indiquée.

#### Solution

À l’adaptation, $P_s=P_e$. En élevant le rapport des pressions à la puissance $(\gamma-1)/\gamma$ et en isolant le carré du Mach, on obtient

$$\boxed{M_s^2=\frac{1}{\alpha}\left[(1+\alpha M_0^2)\left(\frac{P_0}{P_e}\right)^{(\gamma-1)/\gamma}-1\right]}$$

Le terme $\alpha M_0^2$ est de l’ordre de $10^{-3}$. En revanche, le facteur $110^{3/13}$ est voisin de 3. On conserve donc la soustraction de l’unité.

$$\boxed{M_s^2\simeq\frac{1}{\alpha}\left[\left(\frac{P_0}{P_e}\right)^{(\gamma-1)/\gamma}-1\right]}$$

Pour voir l’effet de l’exposant sans calculatrice, on peut comparer $3/13$ à $1/4$. La racine quatrième de 100 est la racine carrée de 10. On attend donc un facteur de l’ordre de trois, même si le rapport des pressions dépasse cent.

### Q30
> [!INDICATION]
> Repérer d’abord la décade de l’ordonnée cherchée sur la figure 4. Revenir ensuite à l’axe horizontal, qui est gradué linéairement.

#### Solution

Sur la figure 4, on part de l’ordonnée $P_e/P_0=1/110$, juste au-dessous de $10^{-2}$ sur l’échelle logarithmique. L’horizontale rencontre la courbe vers l’abscisse $3{,}6$, que l’on garde pour les reports. À un chiffre significatif,

$$\boxed{M_s\simeq 4}$$

**Contrôle de lecture.** Avec la Q29, le numérateur de l’expression approchée est voisin de 2. Le quotient par $0{,}15$ est donc voisin de 13. On retrouve bien un Mach entre 3 et 4, plus proche de 4.

> [!METHODE]
> Sur une échelle logarithmique, le milieu entre deux graduations correspond à leur moyenne géométrique. Ici, le rapport de pressions est si proche d’une puissance de dix qu’il suffit de situer l’ordonnée par rapport à la grande graduation voisine.

### Q31
> [!INDICATION]
> Reporter sur la figure 2 la position obtenue sur la figure 4 avant tout arrondi. Vérifier quelle branche convient.

#### Solution

La figure 2 représente directement le rapport cherché sur la branche supersonique. D’après la Q17, son expression est

$$k_{sc}=\frac{1}{M_s}\left(\frac{1+\alpha M_s^2}{1+\alpha}\right)^\beta$$

À l’abscisse $3{,}6$, l’ordonnée est voisine de dix.

$$\boxed{k_{sc}\simeq 1\times10^1}$$

Sur cette partie de la courbe, la pente est déjà forte. Reporter directement le résultat arrondi de la Q30 conduirait à lire une ordonnée voisine de 16 à la place de la dizaine attendue. L’écart suffit à modifier la conclusion numérique.

### Q32
> [!INDICATION]
> La figure 5 donne une température réduite. Comment s’en déduit le rapport des célérités ?

> [!INDICATION]
> Passer du Mach à la vitesse avant de calculer la poussée. Pour interpréter l’écart avec la Q3, comparer les deux débits.

#### Solution

La figure 5 donne $T_s/T_0$ voisin de $0{,}34$ à la même abscisse. Comme $c$ est proportionnelle à $\sqrt T$, la vitesse d’éjection vaut

$$v_s=M_s c_0\sqrt{\frac{T_s}{T_0}}$$

On trouve $v_s\simeq 3\times10^3\ \mathrm{m\,s^{-1}}$. La poussée dans les conditions d’adaptation est donc

$$F_s=D M_s c_0\sqrt{\frac{T_s}{T_0}}$$

$$\boxed{F_s\simeq 8\times10^5\ \mathrm N}$$

**Vulcain fournit environ un dixième du poids initial** et une poussée environ huit fois plus faible que $F_{\mathrm{th}}$. La vitesse d’éjection dépasse pourtant $v_{\mathrm{th}}$. C’est le débit fictif de la Q3, beaucoup plus élevé que $D$, qui explique cet écart.

On peut contrôler la vitesse sans utiliser l’ordonnée de la figure 5, en éliminant le Mach à l’aide de l’enthalpie totale.

$$v_s^2=v_0^2+2c_pT_0\left[1-\left(\frac{P_e}{P_0}\right)^{(\gamma-1)/\gamma}\right]$$

La pression de sortie étant plus faible que la pression initiale, la différence des carrés des vitesses est positive. La détente ne peut cependant libérer plus que l’enthalpie disponible.

> [!PIEGE]
> À température de sortie plus basse, le son se propage moins vite. Multiplier le Mach de sortie par la célérité d’entrée surestimerait donc la vitesse du jet.

### Q33
> [!INDICATION]
> Sur la branche de sortie, relier successivement une augmentation du rapport de sections à la variation du Mach puis à celle de la pression.

> [!INDICATION]
> Quelle grandeur extérieure varie beaucoup au cours du vol ?

#### Solution

Sur la branche supersonique, $A/A_c$ croît avec $M$, tandis que $P$ décroît. Le rapport 45, supérieur au rapport adapté au sol, entraîne donc $P_s<P_e$. **La tuyère est sur-détendue au décollage.** La pression atmosphérique diminue en altitude. Ce choix privilégie donc le fonctionnement en altitude, où l’adaptation exige une détente plus poussée.

Le rapport 45 est hors de la plage tracée sur la figure 2. La monotonie établie en Q19 suffit pour classer le régime. Il n’est pas nécessaire de prolonger graphiquement la courbe et de lui attribuer une ordonnée incertaine.

### Q34
> [!INDICATION]
> Dessiner mentalement une flèche normale à la paroi, du gaz vers le solide, en plusieurs points du profil. Projeter chaque flèche sur l’axe.

> [!INDICATION]
> Distinguer l’endroit où l’on calcule le flux de quantité de mouvement et les surfaces matérielles qui subissent les forces.

#### Solution

Le gaz exerce des forces de pression normales aux parois. Par symétrie, les composantes transversales se compensent. Pour un axe $Ox$ orienté vers la sortie, les contributions axiales des pressions intérieures se répartissent ainsi.

- **Fond amont de la chambre.** Le gaz pousse le fond vers $-x$, dans le sens de la poussée.
- **Paroi parallèle à l’axe.** La force de pression n’a aucune composante axiale.
- **Convergent.** La composante axiale pointe vers $+x$ et s’oppose à la poussée.
- **Divergent.** La composante axiale pointe vers $-x$ et contribue à la poussée.

La résultante tient aussi compte des pressions extérieures. **Les parois et leurs attaches doivent transmettre des efforts importants tout en résistant à un gaz très chaud.** La tenue mécanique et le refroidissement des parois sont donc liés.

Dans une coupe contenant l’axe, considérer la paroi du haut. Quand elle descend vers l’axe, sa normale orientée du gaz vers le solide pointe vers le haut et l’aval. Quand elle s’écarte de l’axe, la normale pointe vers le haut et l’amont. La paroi du bas donne le même signe axial et le signe transversal opposé.

> [!METHODE]
> Pour un bilan global, le flux de quantité de mouvement se calcule sur une section fictive. Pour étudier les contraintes mécaniques, revenir aux actions locales sur les parois.

### Q35
> [!INDICATION]
> Confronter l’une des hypothèses du modèle à une condition physique locale. On peut par exemple examiner la vitesse au contact d’une paroi inclinée.

#### Solution

**L’hypothèse d’une vitesse partout parallèle à l’axe est particulièrement discutable.** Sur une paroi fixe imperméable, la vitesse doit être tangente à la paroi. Quand le rayon varie avec $x$, une vitesse axiale non nulle ne satisfait pas cette condition. Le modèle décrit des grandeurs moyennes et devient moins fidèle là où la pente de la paroi est forte.

Une autre limite est la réversibilité. Des frottements dans les couches proches des parois ou un choc créent de l’entropie. Un écoulement peut ainsi rester presque adiabatique tout en s’écartant de la loi de Laplace. Cette distinction importe lorsque la tuyère fonctionne loin de l’adaptation.

## 6 — Propulseurs d’appoint

**Rappel de cours.** Le débit est lié à la masse transformée par unité de temps. Pour passer de la coupe de la figure 6 à une aire latérale, il faut repérer les interfaces entre solide et gaz sur toute la hauteur $H$. Les faces d’extrémité ne participent pas à la combustion dans ce modèle.

### Q36
> [!INDICATION]
> Sur une coupe droite de la figure 6, surligner le contour en combustion. Comparer ses longueurs à des instants régulièrement espacés.

> [!INDICATION]
> Pour le canal plan, imaginer une corde qui se déplace parallèlement à elle-même dans un disque. Sa longueur varie-t-elle aussi vite au centre que près du bord ?

#### Solution

À vitesse de front constante, le débit est proportionnel à l’aire en combustion, donc à la longueur du contour actif en coupe droite, la hauteur étant fixe.

- **Canal plan (a).** Les deux faces sont portées par des cordes qui s’éloignent du centre du disque. Elles raccourcissent d’abord lentement, puis de plus en plus vite. Le débit est **décroissant et concave**, avec une tangente verticale à l’extinction dans ce modèle.
- **Canal cylindrique (b).** Le rayon du trou croît linéairement, de même que sa circonférence. Le débit **croît suivant une droite** à partir d’une valeur positive, puis tombe à zéro dès que le front atteint l’enveloppe.

```text
 (a)   Q                   (b)   Q
       ^                         ^              /|
       |--------.                |           /   |
       |         '-.             |        /      |
       |            \            |     /         |
       |             \           |  /            |
       |              |          |*              |
       |              |          |               |
       +--------------+--> t     +---------------+--> t
```

Dans le cas (a), chaque extrémité d’une corde suit le bord circulaire. Au départ, le déplacement de la face change peu la longueur de la corde. Tout près du bord, il la fait disparaître rapidement. Dans le cas (b), la longueur gagnée pendant deux intervalles de temps égaux est la même. C’est ce qui distingue les deux courbures.

### Q37
> [!INDICATION]
> Écrire la masse consommée pendant un temps court par une portion de front. Identifier ensuite les deux surfaces actives.

> [!INDICATION]
> Suivre séparément les rayons intérieur et extérieur. Lequel des deux fronts disparaît le premier si l’épaisseur initiale est petite mais non nulle ?

#### Solution

On compte le temps depuis le début de la combustion uniforme et on néglige l’accumulation de gaz. Une surface active $S$ consomme le volume $Su\,\mathrm dt$ pendant $\mathrm dt$, d’où $Q=\mu uS$.

Le cylindre central rétrécit et la cavité s’étend vers l’extérieur. Les rayons des deux fronts sont

$$R_i(t)=\frac{R_0}{2}-ut$$

$$R_e(t)=\frac{R_0}{2}+e_0+ut$$

Tant que les deux fronts existent, leur aire totale est $2\pi H(R_i+R_e)$. La somme des rayons est constante, d’où

$$\boxed{Q(t)=2\pi\mu H u(R_0+e_0)}$$

Le front extérieur atteint l’enveloppe à l’instant

$$t_1=\frac{R_0/2-e_0}{u}$$

Il ne reste alors que le front intérieur. De $t_1$ jusqu’à l’extinction à $t_2=R_0/(2u)$, le débit vaut

$$\boxed{Q(t)=2\pi\mu H u\left(\frac{R_0}{2}-ut\right)}$$

Au-delà de $t_2$, il est nul. À l’ordre dominant en $e_0/R_0$, **le débit vaut $2\pi\mu H uR_0$ pendant pratiquement toute la combustion**.

Juste avant $t_1$, le front extérieur a pour rayon $R_0$ et le front intérieur a encore pour rayon $e_0$. La disparition du premier réduit donc beaucoup le débit. La vérification des dimensions confirme la formule. Le produit $\mu H u$ s’exprime en kilogrammes par mètre et par seconde. Il reste à le multiplier par la longueur du contour.

> [!PIEGE]
> Sur le front intérieur, la dérivée du rayon est négative. La masse consommée y reste positive. Les deux débits s’ajoutent, même si les rayons évoluent en sens contraires.

### Q38
> [!INDICATION]
> Marquer les instants de disparition des deux fronts sur l’axe des temps. Comparer la durée du dernier intervalle à celle de la combustion.

#### Solution

Le graphe commence par un palier. À $t_1$, la contribution du front extérieur disparaît. Le débit chute à $2\pi\mu H u e_0$, puis décroît linéairement jusqu’à zéro en un temps $e_0/u$. La fin du tracé est dilatée ci-dessous.

```text
Q
^
|------------------------+
|                        |
|                        |
|                        |
|                        +.
|                          '.
+------------------------+---+------> t
                         t1  t2
```

Dans la limite d’un canal très mince, **le tracé se confond avec un créneau**.

La fraction du temps total occupée par la phase terminale s’écrit

$$\frac{t_2-t_1}{t_2}=\frac{2e_0}{R_0}$$

Le même petit paramètre explique donc à la fois la faible durée de cette phase et la faiblesse de son débit résiduel.

### Q39
> [!INDICATION]
> Préciser comment la poussée devrait évoluer au décollage et pendant les premières minutes de vol. Comparer les trois profils pour ce même critère.

#### Solution

À vitesse d’éjection sensiblement constante, la poussée suit le débit. Pour disposer dès le départ d’une poussée forte et la maintenir jusqu’à l’extinction, **le canal annulaire (c) est préférable**. La diminution d’aire d’un front compense l’augmentation d’aire de l’autre. Le canal plan perd progressivement de la poussée, tandis que le canal cylindrique en fournit le moins au début, quand le lanceur est le plus lourd.

On peut comparer les longueurs actives initiales à rayon extérieur identique. Le canal plan très mince fournit deux diamètres, soit environ $4R_0$. Les deux circonférences du canal annulaire donnent ensemble environ $2\pi R_0$. Le trou cylindrique unique a une circonférence inférieure à celle de l’enveloppe. Le profil annulaire combine donc une grande surface initiale et un débit régulier. La masse du lanceur diminuant, une poussée constante ne donne toutefois pas une accélération constante.

### Q40
> [!INDICATION]
> Chercher une section d’un seul tenant où coexistent des portions du contour dont les longueurs évoluent en sens opposés. Vérifier qu’aucune partie du solide n’est isolée.

#### Solution

On peut proposer **un canal axial de section étoilée**. Il réunit un évidement central et des fentes radiales qui s’arrêtent avant l’enveloppe. Les portions planes qui se raccourcissent peuvent compenser approximativement la croissance des portions arrondies du contour. On vise ainsi un périmètre actif peu variable, sans cylindre central isolé à soutenir.

Dans une coupe droite, le gaz occupe l’étoile et le solide qui l’entoure reste relié à l’enveloppe. La compensation recherchée est qualitative. La seule appellation « étoile » ne garantit pas un débit rigoureusement constant pendant toute la combustion.

### Q41
> [!INDICATION]
> Sur le graphe de vitesse, distinguer la hauteur du point, la pente de la tangente et les variations de cette pente. Associer chacune à une grandeur mécanique.

> [!INDICATION]
> Tracer la tangente au départ et choisir deux points éloignés sur cette droite. Écrire ensuite la dynamique verticale en tenant compte du poids.

> [!INDICATION]
> Après l’étoile, vérifier jusqu’où l’hypothèse de vol vertical est justifiée. Pour le pourcentage initial, identifier avec soin la force de référence.

#### Solution

**Avant l’extinction**, la courbe est croissante et convexe. En notant $V$ la vitesse ascensionnelle et $F_{\mathrm{tot}}$ la poussée totale, la dynamique du vol quasi vertical, à traînée négligée, donne

$$\frac{\mathrm dV}{\mathrm dt}=\frac{F_{\mathrm{tot}}}{m(t)}-g$$

À poussée à peu près constante, la diminution de masse de 800 à 250 tonnes explique l’augmentation de la pente. À l’étoile, vers $110\ \mathrm s$, la vitesse atteint environ $2\times10^3\ \mathrm{m\,s^{-1}}$.

**À l’extinction**, la poussée et l’accélération chutent. La vitesse reste continue. Quelques secondes plus tard, le largage des 76 tonnes ramène la masse à environ 174 tonnes, à la consommation intermédiaire près. Il augmente l’accélération à poussée donnée, sans saut de vitesse si l’impulsion de séparation est négligeable. La figure 7 montre ensuite une pente positive faible, de l’ordre de $4\ \mathrm{m\,s^{-2}}$. Prolonger le modèle vertical avec la poussée de la Q32 donnerait une accélération négative, car le poids dépasse $F_s$ même après le largage. L’inclinaison de la trajectoire peut réduire la composante du poids opposée au mouvement.

**Au décollage**, la tangente à l’origine passe approximativement par le point de coordonnées $100\ \mathrm s$ et $500\ \mathrm{m\,s^{-1}}$. On lit donc $a_0\simeq 5\ \mathrm{m\,s^{-2}}$. La traînée initiale est négligeable. Il vient

$$F_{\mathrm{tot},0}=m_{F0}(g+a_0)$$

$$\boxed{F_{\mathrm{tot},0}\simeq 1\times10^7\ \mathrm N}$$

En utilisant la poussée de la Q32 comme estimation pour Vulcain et en faisant le quotient avant arrondi,

$$\boxed{\frac{F_s}{m_{F0}(g+a_0)}\simeq 6\,\%}$$

**La poussée initiale vient donc pour l’essentiel des deux propulseurs d’appoint.** Cette comparaison est approchée puisque la tuyère réelle n’est pas adaptée au sol.

**Vérification de la pente.** Juste après le départ, on lit près de $50\ \mathrm{m\,s^{-1}}$ à $10\ \mathrm s$. Cette courte sécante donne un résultat proche de celui de la tangente. En revanche, la sécante allant du départ à l’étoile donne une accélération moyenne bien plus élevée, car la courbe est convexe.

**Calcul du pourcentage.** Au départ, le rapport entre la poussée totale et le poids est $1+a_0/g$, soit environ une fois et demie le poids. Pour le quotient, on garde au dénominateur le produit $8\times10^5\times(10+5)$ en unités SI et au numérateur la valeur issue de $D M_s c_0\sqrt{T_s/T_0}$. La division des deux valeurs déjà arrondies en newtons serait trop imprécise.

**Après la cassure.** La vitesse varie d’un peu moins de $400\ \mathrm{m\,s^{-1}}$ en $90\ \mathrm s$. Une pente aussi faible est comparable à l’accélération que Vulcain seul donnerait à la masse restante en l’absence de pesanteur. Pour une trajectoire faisant un angle $\theta$ avec l’horizontale et une poussée tangente, la contribution du poids à la pente est $-g\sin\theta$. La figure ne permet pas d’isoler un second changement de pente au largage.

> [!PIEGE]
> Au décollage, $m_{F0}a_0$ représente la résultante des forces. Il faut rétablir le poids pour retrouver la poussée. Le terme dû à la masse éjectée est déjà inclus dans cette poussée.

## Bilan

**Trois questions à se poser devant une tuyère.**

1. *Quelle grandeur se conserve ?* La masse fixe le débit. L’énergie lie la chute de température au gain de vitesse. La réversibilité et l’adiabaticité permettent en plus de relier la température à la pression.
2. *Sur quelle branche se trouve le gaz ?* Le signe de $M^2-1$ commande celui de la réponse à une variation de section. Une même aire peut correspondre à deux états. Pour les départager, suivre le point représentatif depuis l’entrée.
3. *Quelle condition impose-t-on à la sortie ?* Le franchissement sonique se décide au col. La pression extérieure détermine ensuite la section de sortie adaptée. Dans le modèle du sujet, Vulcain est sur-détendu au départ et sa contribution estimée ne représente qu’environ $6\,\%$ de la poussée initiale.

**Pour s’entraîner**, refaire les Q9, Q17 et Q27 à partir des seules lois de conservation et de la loi de Laplace. Reprendre ensuite les Q36 et Q41 avec les figures seules. On doit pouvoir expliquer la courbure d’un débit à partir d’une longueur de contour et celle d’une vitesse à partir de la diminution de masse. Ces deux raisonnements s’appliquent aussi à d’autres bilans de matière et à d’autres mouvements à masse variable.
