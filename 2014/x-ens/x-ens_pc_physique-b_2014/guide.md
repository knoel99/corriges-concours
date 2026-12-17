# X-ENS PC — Physique B 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, porte sur la vibration des cordes et des lames et sur le timbre des instruments qui les utilisent. Les 40 questions vont du dispositif de Melde à la comparaison de deux pianos. Les applications numériques se donnent à un chiffre significatif.

- Q1 à Q4 mobilisent les ondes stationnaires et l’accord par changement de longueur vibrante.
- Q5 à Q9 établissent l’équation d’une lame en examinant les forces et les moments sur un tronçon. La convention des actions entre les deux parties de la lame sert dans toute la suite.
- Q10 à Q31 comparent la lame sur appuis simples et la lame encastrée-libre. La flèche statique donne une raideur et la mesure acoustique permet d’estimer l’amplitude du mode fondamental. Le poids intervient seulement lorsqu’on vérifie le contact.
- Q32 à Q40 combinent tension et flexion dans une corde de piano. Les calculs finaux relient le décalage des fréquences et l’effort sur le cadre aux dimensions de la corde.

Les questions d’interprétation et les bilans simples offrent des points d’entrée rapides. On peut aborder Q11, Q17 et Q29 à partir des seules liaisons mécaniques. Donner du temps à Q7–Q8 évite de propager un signe d’effort erroné. Pour la fin, garder les valeurs intermédiaires jusqu’aux comparaisons acoustiques et aux charges totales.

## Partie I — Préliminaires : vibration d’une corde souple

**Rappel de cours.** La longueur d’onde est la distance entre deux points successifs de même phase pour une onde progressive. Elle est reliée à la fréquence par $c=\lambda\nu$. Pour quantifier les modes propres, on utilise ensuite les conditions aux deux bords du domaine. Dans un montage forcé, le vibreur fixe la fréquence d’excitation.

### Q1

> [!INDICATION]
> Distinguer les propriétés de la corde, les approximations sur le mouvement et les contraintes du montage. Identifier l’élément qui règle la tension.

#### Solution

La corde est homogène, de masse linéique $\mu$ constante et de raideur de flexion négligeable. Elle est tendue par une force axiale $N$ uniforme, dont les vibrations ne modifient pas la valeur au premier ordre. Les déplacements sont transversaux et de faible pente. La pesanteur sur le brin vibrant et les frottements sont négligés. La célérité des ondes transversales vaut

$$\boxed{c=\sqrt{\frac{N}{\mu}}}$$

Dans l’expérience de Melde, le vibreur impose un déplacement transversal en $x=0$. Une poulie de renvoi fixe définit l’autre extrémité du brin vibrant et une masse suspendue $m_s$ impose la tension $N\simeq m_sg$.

```text
 vibreur ↕                                 poulie fixe
     ●───────────────────────────────────────────○
    x=0              brin vibrant              x=L│
                                                  │
                                                 [mₛ]
```

### Q2

> [!INDICATION]
> Marquer le nœud imposé en $L$. Pour une fréquence choisie librement, dessiner une portion de sinusoïde partant de ce nœud et vérifier son ordonnée à l’autre extrémité.

> [!INDICATION]
> Pour les modes libres, imaginer le vibreur immobilisé et compter les demi-longueurs d’onde permises. Près d’une résonance, distinguer le profil modal dominant de la petite contribution nécessaire pour satisfaire l’excitation.

#### Solution

Hors résonance, la réflexion sur l’extrémité droite impose un nœud en $L$. Le profil signé est une portion de sinusoïde ayant un zéro en $L$ et une valeur imposée en $0$. Le nombre de zéros intérieurs dépend de la pulsation. L’amplitude locale est la valeur absolue du profil signé. Voici un exemple sans nœud intérieur.

```text
 amplitude
      ↑          ╭──╮
      │      ╭───╯  ╰───╮
      ●──────╯          ╰──╮
      │                    ╰──╮
      └───────────────────────●──→ x
      0                       L
```

En résonance dans une expérience faiblement amortie, le profil est dominé par la forme d’un mode propre. Le schéma ci-dessous montre l’enveloppe du mode 2. Les deux fuseaux vibrent en opposition de phase.

```text
 amplitude du mode 2
      ↑       ╭───╮                 ╭───╮
      │    ╭──╯   ╰──╮           ╭──╯   ╰──╮
      ●────╯         ╰────●──────╯         ╰────●──→ x
      0                  L/2                    L
```

Le vibreur, dont le déplacement reste imposé, est un quasi-nœud relativement aux ventres. Dans le modèle idéal sans amortissement, il n’existe pas de régime forcé harmonique d’amplitude finie à la résonance exacte pour un déplacement imposé non nul. Pour le mode propre de rang $n$, les deux extrémités sont des nœuds. On loge donc $n$ demi-longueurs d’onde entre $0$ et $L$, d’où

$$\boxed{\omega_n=\frac{n\pi c}{L}}$$

L’indice $n$ parcourt les entiers strictement positifs.

> [!PIEGE]
> L’amplitude du profil est positive ou nulle. Le signe de la sinusoïde spatiale représente une phase et peut changer d’un fuseau à l’autre. Au bord excité, le déplacement reste celui du vibreur même en résonance. C’est le mode libre qui a un nœud exact à l’origine.

### Q3

> [!INDICATION]
> Rapprocher la relation de quantification de Q2 et l’expression de la célérité en fonction des paramètres mécaniques. Passer de la pulsation à la fréquence.

#### Solution

$$\boxed{\nu_1=\frac{1}{2L}\sqrt{\frac{N}{\mu}}}$$

La fréquence fondamentale augmente si l’on raccourcit le brin vibrant, si l’on augmente la tension ou si l’on diminue la masse linéique, les autres paramètres étant maintenus.

### Q4

> [!INDICATION]
> Partir du facteur multiplicatif d’un demi-ton. Chercher une façon de modifier la longueur vibrante sur un instrument à une seule corde en conservant presque la même tension.

#### Solution

On tend une corde sur un manche fretté, entre un sillet en $x=0$ et un chevalet en $x=L_0$. On accorde la corde à vide au la₃. Chaque frette fixe alors une extrémité du brin vibrant et la distance au chevalet en détermine la longueur, à tension et masse linéique pratiquement constantes. Après $j$ demi-tons, la fréquence visée est $(440\,\mathrm{Hz})\,2^{j/12}$. La frette doit se trouver en

$$\boxed{x_j=L_0\bigl(1-2^{-j/12}\bigr)}$$

La corde à vide et les douze frettes donnent les treize hauteurs, bornes comprises. La douzième frette divise la longueur vibrante par deux et produit le la₄.

> [!METHODE]
> On peut dimensionner les frettes en calculant d’abord la longueur entre chaque frette et le chevalet, puis en la retranchant de la longueur à vide. Des intervalles égaux en demi-tons correspondent à une progression géométrique des longueurs vibrantes. Les positions sur le manche se resserrent progressivement vers le chevalet.

## Partie II — Équation générale

**Rappel de cours.** Pour appliquer les théorèmes de la dynamique à un milieu continu, on isole un tronçon. Chaque action interne de la partie droite sur la partie gauche a son opposée sur l’autre partie. Le bilan des forces contient alors une différence de valeurs aux deux bords. Après division par la longueur et passage à la limite, elle devient une dérivée spatiale. Le bilan des moments nécessite aussi de tenir compte des bras de levier.

### Q5

> [!INDICATION]
> Faire apparaître la pente de la tangente à partir des coordonnées du point de la fibre moyenne. Linéariser la fonction trigonométrique obtenue.

#### Solution

Puisque $X=0$, la pente de la fibre moyenne dans le plan $(xOy)$ est $\partial_xY=\tan\alpha$. À l’ordre linéaire en $\alpha$,

$$\boxed{\alpha\simeq\partial_xY}$$

### Q6

> [!INDICATION]
> Incliner une lame droite sans la courber. Examiner ce que donnerait chacune des deux lois dans cette situation.

> [!INDICATION]
> Comparer les unités du moment et de la déformation retenue. À matériau identique, penser à l’influence de la forme de la section sur la flexion.

#### Solution

Une lame droite peut être inclinée rigidement. Pour la configuration $Y=ax+b$, la pente vaut $a$ et la courbure est nulle. Le moment doit être nul puisque la lame reste rectiligne. Seule la loi proportionnelle à la dérivée seconde satisfait ce test.

$$\boxed{M=\gamma\,\partial_x^2Y}$$

$M$ s’exprime en $\mathrm{N\,m}$ et $\partial_x^2Y$ en $\mathrm{m^{-1}}$. La rigidité $\gamma$ s’exprime donc en $\mathrm{N\,m^2}$. Pour une lame homogène élastique, $\gamma=E I_z$. Elle dépend du module d’Young $E$ et de la géométrie de la section par son moment quadratique $I_z=\int_S y^2\,\mathrm dS$ autour de l’axe neutre parallèle à $Oz$.

> [!METHODE]
> Le test du mouvement rigide permet de distinguer un changement d’orientation d’une déformation. Pour comprendre le rôle de la section, imaginer que les sections restent perpendiculaires à la fibre moyenne. Une fibre située à une distance $|y|$ de l’axe neutre subit un allongement ou un raccourcissement relatif proportionnel à $|y|$ pour une courbure fixée. La contrainte élastique est donc proportionnelle à $|y|$. Pour le moment résultant intervient encore un bras de levier $|y|$, d’où la pondération en $y^2$.

### Q7

> [!INDICATION]
> Tracer les actions sur le tronçon isolé. À la coupure gauche, utiliser l’action opposée à celle que définit l’énoncé.

> [!INDICATION]
> Calculer les deux moments d’effort tranchant par rapport au centre du tronçon. Comparer leurs signes en tenant compte du sens des deux bras de levier.

#### Solution

Au bord droit, la résultante et le moment ont les signes de la convention du sujet. Au bord gauche, ils ont les signes opposés par action et réaction. Autour du centre du tronçon, les forces tangentielles à la fibre ont un bras de levier nul au premier ordre en $\mathrm dx$. Les deux efforts tranchants donnent des moments de même sens algébrique, car les bras ont eux aussi des sens opposés. Le moment dynamique étant négligé, le bilan au premier ordre en $\mathrm dx$ donne

$$0=M(x+\mathrm dx,t)-M(x,t)+\frac{\mathrm dx}{2}\bigl[T(x+\mathrm dx,t)+T(x,t)\bigr]$$

Il en résulte $T=-\partial_xM$. Avec la loi de flexion,

$$\boxed{T=-\gamma\,\partial_x^3Y}$$

Pour le signe du moment des efforts tranchants, le bras droit vaut $\mathrm dx\,\vec e_x/2$ à l’ordre utile et la force transverse est portée par $\vec e_y$. Sur la face gauche, le bras est opposé et la force change aussi de signe. Les contributions se somment au premier ordre. Le résultat donne une vérification immédiate des diagrammes de Q19.

### Q8

> [!INDICATION]
> Projeter la résultante interne sur $\vec e_y$ avant de soustraire les deux actions de bord. Une tension presque horizontale possède une petite projection verticale.

> [!INDICATION]
> Utiliser le bilan longitudinal au premier ordre pour simplifier la dérivée du produit entre la tension et la pente.

#### Solution

La résultante communiquée par la partie droite à la partie gauche a pour composante verticale $N\sin\alpha+T\cos\alpha$. Au premier ordre en pente, elle vaut $N\partial_xY+T$. La projection longitudinale du principe fondamental impose une tension uniforme en $x$ à cet ordre, car $X=0$ et $T\sin\alpha$ est d’ordre supérieur. On prend la tension imposée constante dans le temps. La projection transversale du bilan, divisée par $\mathrm dx$, donne

$$\mu\,\partial_t^2Y=\partial_x(N\partial_xY+T)$$

En introduisant $c^2=N/\mu$ et $A=\gamma/\mu$, on obtient

$$\boxed{\partial_t^2Y-c^2\partial_x^2Y+A\partial_x^4Y=0}$$

La corde de Melde se retrouve avec $\gamma=0$, donc avec une équation d’ordre deux en espace. La tension reste non nulle.

> [!METHODE]
> Pour vérifier les signes, essayer une onde $Y\propto\exp(i\omega t-iqx)$. La relation de dispersion qui en résulte est $\omega^2=c^2q^2+Aq^4$. À nombre d’onde fixé, augmenter la tension ou la rigidité augmente la pulsation.

### Q9

> [!INDICATION]
> Compter l’ordre de la dérivée spatiale la plus élevée. Associer ensuite les déplacements et rotations imposés à leurs actions mécaniques correspondantes.

#### Solution

L’équation est d’ordre quatre en espace. **Il faut quatre conditions aux limites indépendantes, généralement deux par extrémité.** Elles peuvent imposer une grandeur géométrique, le déplacement $Y$ ou la pente $\partial_xY$, ou une grandeur mécanique, le moment $M$ ou la force transversale totale $N\partial_xY+T$. Sans tension, cette dernière se réduit à l’effort tranchant $T$. Les conditions initiales sur $Y$ et $\partial_tY$ complètent le problème d’évolution.

> [!PIEGE]
> Les conditions aux limites s’appliquent aux extrémités pour tout temps. Les conditions initiales décrivent l’ensemble de la lame à une date donnée. Lorsque le terme de flexion disparaît, deux conditions spatiales suffisent au total.

## Partie III — Instruments à lame vibrante

La tension disparaît de l’équation. Les différents spectres résultent désormais des conditions aux limites imposées à un même modèle de flexion. La déformée statique sert ensuite à construire un oscillateur équivalent pour le premier mode.

## III.A — Solutions harmoniques

**Rappel de cours.** Pour un système linéaire sans dissipation, le facteur $e^{i\omega t}$ permet de transformer chaque dérivée temporelle en multiplication par $i\omega$. Le déplacement physique est la partie réelle. Une racine réelle dans l’équation en espace donne une exponentielle spatiale. Elle ne renseigne pas sur une croissance dans le temps.

### Q10

> [!INDICATION]
> Remplacer la dérivée temporelle seconde par son action sur le facteur exponentiel de l’écriture complexe.

> [!INDICATION]
> Introduire une exponentielle en espace et classer les racines de l’équation caractéristique en paires de racines opposées.

#### Solution

La tension est nulle. La substitution de $f(x)\exp(i\omega t)$ dans l’équation (5) donne

$$A f^{(4)}-\omega^2 f=0$$

Pour $\omega>0$, l’équation caractéristique $A\lambda^4-\omega^2=0$ a pour racines $K$, $-K$, $iK$ et $-iK$, avec

$$\boxed{K=\left(\frac{\omega^2}{A}\right)^{1/4}}$$

En regroupant les exponentielles associées aux racines opposées, on trouve

$$\boxed{f(x)=B_1\sin(Kx)+B_2\cos(Kx)+B_3\sinh(Kx)+B_4\cosh(Kx)}$$

Les $B_j$ sont complexes. Le cas statique $\omega=0$ donne un polynôme de degré au plus trois.

## III.B — Lame posée : le xylophone

## III.B.a — Cadre général

Un appui simple bloque le déplacement et autorise la rotation. Après traduction de ces propriétés en conditions sur $f$, la recherche des modes consiste à repérer les valeurs du nombre d’onde pour lesquelles les équations homogènes sur les amplitudes ont une solution non nulle.

### Q11

> [!INDICATION]
> Déterminer ce que le contact empêche et ce que l’appui ponctuel laisse libre. Examiner si la réaction exerce un couple au point de contact.

#### Solution

**Chaque appui impose un déplacement vertical nul et un moment fléchissant nul.** Le déplacement est bloqué tant que le contact subsiste. L’appui simple exerce une réaction ponctuelle passant par l’extrémité. Il n’impose aucun couple et laisse la rotation libre.

### Q12

> [!INDICATION]
> Appliquer d’abord les conditions en $0$ pour réduire le nombre de coefficients inconnus avant de traiter l’autre extrémité.

> [!INDICATION]
> Après avoir divisé l’équation sur $f''$ par $K^2$, considérer les effets d’une somme et d’une différence avec l’équation sur $f$.

#### Solution

D’après Q6, les conditions aux extrémités portent sur $f$ et $f''$. En $0$, elles donnent $B_2+B_4=0$ puis $-B_2+B_4=0$, donc les termes en cosinus et cosinus hyperbolique disparaissent. En $L$, en combinant les conditions $f(L)=0$ et $f''(L)=0$, on obtient séparément

$$B_1\sin(KL)=0$$

$$B_3\sinh(KL)=0$$

Comme $KL>0$, le sinus hyperbolique est non nul et $B_3$ s’annule. Une solution non triviale impose alors $KL=n\pi$.

$$\boxed{K_n=nK_1}$$

$$\boxed{K_1=\frac{\pi}{L}}$$

$$\boxed{f_n(x)=C_n\sin\left(\frac{n\pi x}{L}\right)}$$

Ici $n$ est un entier strictement positif et $C_n$ une amplitude complexe.

> [!METHODE]
> Les dérivées secondes de $\sin(Kx)$ et de $\sinh(Kx)$ sont proportionnelles aux fonctions dont elles proviennent, avec des coefficients de signes opposés. Quand une extrémité impose à la fois le déplacement et la courbure, on peut donc isoler chaque famille. La méthode ressert pour le piano, avec deux nombres d’onde distincts.

### Q13

> [!INDICATION]
> Choisir une amplitude réelle positive et placer les zéros puis les extrema sur le segment. Le signe du profil indique quels points vibrent en opposition de phase.

#### Solution

On choisit les amplitudes réelles positives et unitaires. Le mode 1 forme une demi-sinusoïde positive. Le mode 2 forme une demi-sinusoïde positive puis une demi-sinusoïde négative. Les points suivants situent les nœuds et les ventres des deux courbes.

| Abscisse | $0$ | $L/4$ | $L/2$ | $3L/4$ | $L$ |
|---|---:|---:|---:|---:|---:|
| $f_1$ | $0$ | $1/\sqrt{2}$ | $1$ | $1/\sqrt{2}$ | $0$ |
| $f_2$ | $0$ | $1$ | $0$ | $-1$ | $0$ |

```text
Mode 1                       Mode 2
         ╭───╮                     ╭──╮
      ╭──╯   ╰──╮               ╭──╯  ╰──╮
     ●╯         ╰●             ●╯        ╰●╮        ╭●
                                           ╰──╮  ╭──╯
                                              ╰──╯
     0    L/2    L             0          L/2        L
```

### Q14

> [!INDICATION]
> Exprimer $\omega$ à partir de $K$. Vérifier ensuite si toutes les sinusoïdes temporelles partagent une période commune.

#### Solution

D’après Q10, $\omega_n=\sqrt{A}K_n^2$. On en déduit

$$\boxed{\omega_n=n^2\omega_1}$$

$$\boxed{\omega_1=\frac{\pi^2\sqrt A}{L^2}}$$

**Oui, la vibration libre idéale admet une série de Fourier temporelle.** À $x$ fixé, chaque pulsation est un multiple entier de $\omega_1$, si bien que la somme modale admet la période $2\pi/\omega_1$. Sa période minimale peut être un diviseur de cette période. Dans la série de Fourier de pulsation de base $\omega_1$, seuls les rangs carrés peuvent avoir des coefficients non nuls.

> [!PIEGE]
> Une série de Fourier peut avoir de nombreux coefficients nuls. Le rang du mode classe les profils propres de la lame. Le rang de l’harmonique compte les multiples entiers de la pulsation de base. Ainsi, le mode 2 de la lame sur appuis simples est à la fréquence de l’harmonique 4.

### Q15

> [!INDICATION]
> Placer les fréquences des deux instruments sur une même échelle en prenant leurs fondamentales égales. Chercher la fréquence visée en utilisant le rapport d’une octave.

#### Solution

À fondamentale commune, les pulsations de la corde souple sont dans les rapports $1,2,3,4,\ldots$. Celles de la lame sur appuis simples sont dans les rapports $1,4,9,16,\ldots$. **Le mode à l’octave supérieure est absent de la lame idéale**, puisque $2$ n’est pas un carré parfait. Son deuxième mode se situe à deux octaves du fondamental. Une corde parfaitement souple possède un mode à la première octave.

## III.B.b — Applications

### Q16

> [!INDICATION]
> Considérer des lames de même bois et de même épaisseur. Déduire de la loi du fondamental si une octave exige de multiplier ou de diviser la longueur et par quel facteur.

#### Solution

On suppose les lames de même rigidité par unité de masse linéique $A$. Pour des sections rectangulaires de même épaisseur $h$ selon $Oy$ et de largeurs quelconques, on a $A=Eh^2/(12\rho)$. Le bois et l’épaisseur étant supposés identiques, la fréquence fondamentale varie comme $L^{-2}$. Le la₂ est une octave au-dessous du la₃ et le la₄ une octave au-dessus.

$$L_{\mathrm{la}_2}=\sqrt 2\,L_{\mathrm{la}_3}$$

$$\boxed{L_{\mathrm{la}_2}\simeq 5\times10^1\,\mathrm{cm}}$$

$$L_{\mathrm{la}_4}=\frac{L_{\mathrm{la}_3}}{\sqrt 2}$$

$$\boxed{L_{\mathrm{la}_4}\simeq 2\times10^1\,\mathrm{cm}}$$

> [!METHODE]
> Lorsque la largeur $b$ varie, elle multiplie la rigidité et la masse linéique dans la même proportion. Pour un rectangle, le moment quadratique s’obtient en intégrant $by^2$ sur l’épaisseur et vaut $bh^3/12$. La section vaut $bh$. Le quotient $A$ dépend donc de $h^2$. L’hypothèse d’une épaisseur commune est nécessaire au calcul proposé.

## III.B.c — Étude statique

**Rappel de cours.** À l’équilibre, la résultante des forces et la somme de leurs moments sont nulles. En choisissant le point de calcul des moments sur la ligne d’action d’une force inconnue, on élimine cette force de l’équation de moments. Isoler une demi-lame permet ensuite de faire apparaître les efforts internes.

### Q17

> [!INDICATION]
> Faire le bilan sur la lame entière et choisir l’un des appuis pour calculer les moments.

#### Solution

Pour la lame entière, le bilan des forces verticales donne $R_A+R_B=F$. Le bilan des moments en $A$ donne $R_BL=FL/2$. Il vient

$$\boxed{R_A=\frac{F}{2}}$$

$$\boxed{R_B=\frac{F}{2}}$$

Les réactions d’appuis placés sous la lame sont compatibles avec le contact pour $F\geqslant 0$.

### Q18

> [!INDICATION]
> Couper la lame à l’abscisse demandée et choisir la portion qui évite d’inclure la charge centrale.

> [!INDICATION]
> Écrire les forces et les moments de la portion gardée. Identifier le côté de la coupe sur lequel agissent les efforts définis par l’énoncé.

#### Solution

Pour $0<x<L/2$, isolons $[0,x]$. Au premier ordre, la section coupée reçoit $T\vec{e}_y$ et le couple $M\vec{e}_z$. L’équilibre vertical donne $R_A+T=0$ et celui des moments en $P(x)$ donne $M-xR_A=0$. Ainsi,

$$\boxed{T(x)=-\frac{F}{2}}$$

$$\boxed{M(x)=\frac{Fx}{2}}$$

Pour $L/2<x<L$, isolons $[x,L]$. L’action sur la portion droite étant opposée à celle définie dans l’énoncé, le bilan vertical donne $R_B-T=0$ et celui des moments en $P(x)$ donne $(L-x)R_B-M=0$. On obtient

$$\boxed{T(x)=\frac{F}{2}}$$

$$\boxed{M(x)=\frac{F(L-x)}{2}}$$

> [!PIEGE]
> L’action du côté droit sur le côté gauche porte les signes de $T$ et $M$ dans l’énoncé. Si on isole la portion droite, les deux signes changent dans son bilan. On peut vérifier le calcul sur chaque demi-lame avec la relation locale $T=-M'$.

### Q19

> [!INDICATION]
> Placer les valeurs à chaque extrémité et les limites à gauche et à droite du milieu. Relier les points sur chacun des deux intervalles en respectant la loi obtenue.

#### Solution

Pour $F>0$, **$T$ est formé de deux paliers**. Il vaut $-F/2$ à gauche et $F/2$ à droite. Il saute de $F$ sous la charge ponctuelle. **$M$ forme un triangle** dont les sommets sont $(0,0)$, $(L/2,FL/4)$ et $(L,0)$. Sa pente vaut $F/2$ à gauche et $-F/2$ à droite.

```text
 T                         M
 ↑         ┌────────       ↑          /\
 │         │               │         /  \
 0─────────┼────────→ x    0────────/────\────────→ x
 ├─────────┘                       0 L/2 L
 0        L/2        L
```

### Q20

> [!INDICATION]
> Reprendre les conditions des appuis simples. Examiner ensuite comment les deux parties de la déformée se raccordent au milieu.

> [!INDICATION]
> Chercher dans le diagramme de Q19 quel effort présente un saut et le traduire en condition sur une dérivée de $Y$.

#### Solution

**Aux appuis**, le déplacement et le moment sont nuls.

$$Y(0)=0$$

$$Y(L)=0$$

$$Y''(0)=0$$

$$Y''(L)=0$$

**Sous la charge**, la fibre et sa tangente sont continues. En l’absence de couple ponctuel, le moment est continu, donc $Y''$ l’est aussi. Le saut de l’effort tranchant fournit la dernière condition de raccordement.

$$\boxed{Y'''((L/2)^+)-Y'''((L/2)^-)=-\frac{F}{\gamma}}$$

Par symétrie par rapport à $x=L/2$, la pente y est nulle.

> [!METHODE]
> Pour obtenir les sauts à travers une charge concentrée, isoler un tronçon très court qui encadre cette charge. La force finie subsiste dans le bilan des forces. Dans le bilan des moments au point chargé, son bras de levier est nul et les autres bras liés à la petite longueur tendent vers zéro. Un couple ponctuel, s’il était présent, subsisterait dans ce second bilan.

### Q21

> [!INDICATION]
> Intégrer la courbure sur une seule demi-lame. Utiliser la symétrie pour choisir la condition qui fixe la constante de pente.

#### Solution

Sur la moitié gauche, $\gamma Y''=Fx/2$. Deux intégrations avec $Y(0)=0$ et $Y'(L/2)=0$ donnent

$$Y(x)=\frac{F}{48\gamma}x(4x^2-3L^2)$$

Le profil sur l’autre moitié s’obtient par réflexion. Au milieu,

$$Y(L/2)=-\frac{FL^3}{48\gamma}$$

$$\boxed{Y_M=\frac{|F|L^3}{48\gamma}}$$

Le déplacement du milieu est bien négatif pour une force dirigée vers le bas. Sur la moitié gauche la pente est négative et remonte jusqu’à zéro, ce qui concorde avec une courbure positive. Le rapport entre force et flèche varie comme $\gamma/L^3$, dont l’unité est le newton par mètre.

## III.B.d — Aspect énergétique

**Rappel de cours.** La force de rappel d’un ressort linéaire est proportionnelle à l’élongation mesurée depuis l’équilibre. Le rapport entre force et flèche issu de la statique fixe la raideur équivalente. La pulsation libre dépend aussi de la masse qui participe au mouvement lorsque l’on prend la flèche comme coordonnée.

### Q22

> [!INDICATION]
> Comparer la vitesse du milieu à celle des autres sections. Écrire la somme des contributions de ces sections à l’énergie cinétique.

#### Solution

Soit $q(t)$ le déplacement du milieu et $\phi(x)$ la forme de la déformée normalisée à $1$ au milieu. La vitesse locale vaut $\dot q\,\phi(x)$, d’où l’énergie cinétique répartie

$$E_c=\frac{1}{2}\dot q^{\,2}\int_0^L\mu\,\phi(x)^2\,\mathrm dx$$

On a $|\phi|<1$ en dehors du milieu, avec une vitesse nulle aux appuis. La masse qui reproduit cette énergie avec la vitesse du milieu est donc **inférieure à $m$**. Avec la forme sinusoïdale de Q12, l’intégrale vaut $m/2$, proche de la masse adoptée.

### Q23

> [!INDICATION]
> Identifier le rapport de la force à l’allongement à partir de Q21. Appliquer l’équation du mouvement d’un oscillateur libre.

#### Solution

Pour le ressort équivalent, $Y_M=|F|/k_1$. En comparant avec Q21, on trouve

$$\boxed{k_1=\frac{48\gamma}{L^3}}$$

Le mouvement libre a pour pulsation

$$\boxed{\omega_1=\sqrt{\frac{k_1}{m_1}}}$$

En insérant $m_1=48m/\pi^4$ et $m=\mu L$, on retrouve la pulsation modale de Q14.

$$\omega_1=\frac{\pi^2}{L^2}\sqrt{\frac{\gamma}{\mu}}$$

> [!METHODE]
> La masse $m_1$ donnée combine une raideur extraite de la statique avec la pulsation exacte du premier mode. La masse modale trouvée en intégrant le carré du sinus en Q22 fournit une estimation voisine. Le modèle équivalent dépend donc du choix de la coordonnée et des grandeurs que l’on veut retrouver.

### Q24

> [!INDICATION]
> Évaluer l’énergie à une extrémité de la course de la masse équivalente. Quel terme y disparaît ?

#### Solution

Au cours du cycle, l’énergie se répartit entre l’énergie cinétique de la masse équivalente et l’énergie élastique du ressort. À une élongation maximale, la vitesse s’annule et l’énergie mécanique est entièrement élastique.

$$\boxed{U=\frac12 k_1 Y_M^2}$$

$$U=\frac12 m_1\omega_1^2Y_M^2$$

### Q25

> [!INDICATION]
> Retrouver l’intensité correspondant au niveau de 60 dB. Sur quelle surface faut-il intégrer ce flux ?

> [!INDICATION]
> Estimer l’énergie rayonnée à l’aide d’une durée caractéristique. Exprimer ensuite la raideur en fonction de la masse dynamique et de la pulsation.

#### Solution

Pour une distance $d$ et un niveau $\mathcal L$ exprimé en décibels, l’intensité et la puissance acoustiques sont

$$I=I_{\mathrm{ref}}10^{\mathcal L/10}$$

$$P=4\pi d^2 I$$

À $60\,\mathrm{dB}$, on trouve $I=10^{-6}\,\mathrm{W\,m^{-2}}$. Si $\tau$ désigne la durée caractéristique de l’émission, $P\tau$ donne l’ordre de grandeur de l’énergie initiale rayonnée par la lame.

$$U_0\sim 4\pi d^2 I_{\mathrm{ref}}10^{\mathcal L/10}\tau$$

$$U_0\sim 3\times10^{-4}\,\mathrm J$$

L’amplitude initiale se déduit de Q24 avec $\omega_1=2\pi\nu_1$ et la masse dynamique donnée.

$$\boxed{Y_M=\frac{\pi}{4\sqrt{6}\,\nu_1}\sqrt{\frac{U_0}{m}}}$$

> [!PIEGE]
> Le décibel donne ici un logarithme d’intensité avec un facteur $10$. La conversion en puissance passe ensuite par l’aire de la sphère. L’énergie est l’intégrale temporelle de la puissance. Faute de loi de décroissance donnée, on l’estime par le produit d’une puissance représentative et de la durée de persistance.

### Q26

> [!INDICATION]
> Utiliser les kilogrammes dans la formule de Q25. Garder les facteurs numériques jusqu’à l’arrondi final.

#### Solution

Avec $m=260\,\mathrm g$, $\nu_1=440\,\mathrm{Hz}$ et l’estimation de Q25 prise avant arrondi, on obtient **une amplitude de l’ordre de quelques dizaines de micromètres**.

$$\boxed{Y_M\sim 3\times10^{-5}\,\mathrm m}$$

### Q27

> [!INDICATION]
> Partir de la définition du facteur de qualité à partir des énergies. Ramener la puissance acoustique dissipée à un cycle d’oscillation.

#### Solution

Le facteur de qualité est le rapport de l’énergie stockée à l’énergie dissipée sur un cycle, multiplié par $2\pi$. Pour un amortissement faible, la perte par cycle est approximativement $P/\nu_1$.

$$Q\simeq \frac{2\pi\nu_1 U_0}{P}$$

Avec $U_0/P\sim1\,\mathrm s$, il vient

$$\boxed{Q\sim 3\times10^3}$$

Cette valeur dépasse celle d’un circuit RLC série passif ordinaire. Par exemple, pour $L=10\,\mathrm{mH}$, $C=1\,\mu\mathrm F$ et $R=10\,\Omega$, la formule $Q=\sqrt{L/C}/R$ donne un facteur de l’ordre de $10$.

> [!METHODE]
> Pour une puissance dissipée proportionnelle à l’énergie, le rapport $U/P$ est la constante de temps de décroissance de l’énergie. Dans un amortissement faible, l’énergie est proportionnelle au carré de l’amplitude. La constante de temps de l’amplitude vaut donc deux fois celle de l’énergie. Assimiler une durée de persistance à l’une ou l’autre ne change pas l’ordre de grandeur.

### Q28

> [!INDICATION]
> Chercher une condition sur le signe des réactions verticales et appliquer le principe fondamental de la dynamique à la lame entière.

> [!INDICATION]
> Le déplacement du centre de masse est la moyenne des déplacements le long de la lame homogène. Utiliser le profil statique normalisé et examiner l’instant où l’accélération vers le bas est la plus forte.

#### Solution

Notons $q(t)$ le déplacement du milieu par rapport à l’équilibre sous le poids. Dans le modèle quasistatique, le profil de déplacement est $q(t)\phi(x)$. D’après Q21, à gauche, en posant $u=2x/L$,

$$\phi(x)=\frac{3u-u^3}{2}$$

La moitié droite donne la même contribution par symétrie. Le déplacement moyen, qui est celui du centre de masse, vaut $\eta q(t)$ avec

$$\eta=\int_0^1\frac{3u-u^3}{2}\,\mathrm du$$

$$\eta=\frac{5}{8}$$

Si les deux contacts sont maintenus, les réactions sont égales. Le bilan vertical de la lame entière donne

$$R_A=R_B$$

$$R_A=\frac{m}{2}\bigl(g+\eta\ddot q\bigr)$$

L’accélération est la plus négative au maximum de $q$, où elle vaut approximativement $-\omega_1^2Y_M$. Le contact exige une réaction positive ou nulle. La condition est donc

$$Y_M\leqslant\frac{g}{\eta\omega_1^2}$$

Pour $g\simeq 10\,\mathrm{m\,s^{-2}}$, cette limite est de l’ordre de $2\times10^{-6}\,\mathrm m$, dépassée par l’amplitude de Q26. **Le contact ne peut pas être maintenu pendant tout le cycle dans les conditions du modèle.**

Le profil sinusoïdal du fondamental sur appuis simples donne un facteur moyen $2/\pi$, très proche de $5/8$. Le verdict de perte du contact est donc le même avec ce profil. La superposition du poids et de la vibration est utilisée jusqu’au premier décollement.

> [!PIEGE]
> La masse dynamique de Q22 sert à représenter l’énergie avec la vitesse du milieu. Pour calculer la quantité de mouvement de la lame entière, il faut sa masse totale et la vitesse de son centre de masse. Une réaction calculée négative signifie que le modèle avec contact continu a cessé d’être applicable.

## III.C — Lame encastrée : boîte à musique, clarinette, ou saxophone

## III.C.a — Détermination des modes d’oscillation libres de la lame

L’encastrement impose deux conditions géométriques à gauche. Les deux conditions à droite traduisent l’absence d’action mécanique sur la section de bout. Pour comparer les spectres, il faut convertir les nombres d’onde en pulsations avec la même relation de dispersion que pour le xylophone.

### Q29

> [!INDICATION]
> À l’origine, lister les libertés que supprime l’encastrement. À l’extrémité libre, chercher quelles actions internes peuvent être transmises au-delà de la lame.

#### Solution

En $x=0$, l’encastrement bloque la translation transversale et la rotation. Il impose donc $Y(0,t)=0$ et $\partial_xY(0,t)=0$. En $x=L$, aucune force ni aucun couple n’est exercé sur l’extrémité. Les conditions $M(L,t)=0$ et $T(L,t)=0$ donnent $\partial_x^2Y(L,t)=0$ et $\partial_x^3Y(L,t)=0$ par les lois de Q6 et Q7.

> [!METHODE]
> Pour chaque liaison, partir de ce qu’elle impose à la géométrie de la fibre puis déterminer les efforts qu’elle peut transmettre. Une extrémité libre permet la translation et la rotation. À un encastrement, les deux efforts de liaison peuvent être non nuls.

### Q30

> [!INDICATION]
> Dans la condition sur $KL$, étudier le comportement du terme hyperbolique lorsque $KL$ augmente.

> [!INDICATION]
> Chercher les points où le cosinus s’approche de la petite valeur imposée. Utiliser la pente locale pour estimer la correction à ces points.

#### Solution

Posons $z=KL$. Lorsque $z$ est grand, $1/\cosh z$ est de l’ordre de $e^{-z}$. Les solutions se placent donc au voisinage des zéros de $\cos z$. Au voisinage de chacun de ces zéros, la pente de $\cos z$ tend en valeur absolue vers $1$, tandis que celle de $1/\cosh z$ tend vers zéro. Il y a ainsi une racine près de chaque zéro à grand rang. En les indexant par le zéro voisin,

$$\boxed{K_nL=\left(n-\tfrac12\right)\pi+O\bigl(e^{-(n-1/2)\pi}\bigr)}$$

En particulier, $K_nL$ est légèrement décalé du côté où le cosinus est négatif.

**Origine de la condition spectrale.** Les conditions à l’origine permettent d’écrire

$$f(x)=a\bigl(\cos Kx-\cosh Kx\bigr)+b\bigl(\sin Kx-\sinh Kx\bigr)$$

En annulant $f''(L)$ et $f'''(L)$, puis en divisant par $-K^2$ et $-K^3$ respectivement, on obtient

$$\begin{pmatrix}\cos z+\cosh z & \sin z+\sinh z \\ \sinh z-\sin z & \cos z+\cosh z\end{pmatrix}\begin{pmatrix}a\\b\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

Le déterminant vaut $2(1+\cos z\cosh z)$. Son annulation est la condition d’existence d’un mode non nul.

### Q31

> [!INDICATION]
> Convertir les rapports de nombres d’onde en rapports de pulsations grâce à la relation de dispersion.

> [!INDICATION]
> Pour examiner une période commune qui ne serait pas celle du premier mode, utiliser Q30 et considérer les différences secondes de la suite des pulsations.

#### Solution

Comme $\omega_n=\sqrt A\,K_n^2$, les rapports de pulsations sont ceux de l’équation (11). Le deuxième mode est situé vers $6{,}250\,\omega_1$, entre deux harmoniques consécutifs de $\omega_1$. **Les modes de la lame encastrée ne forment donc pas un spectre harmonique de fondamentale $\omega_1$.**

Il n’existe pas non plus de pulsation commune plus basse dont tous les modes seraient des multiples entiers. D’après Q30, $z_n^2$ diffère de $\pi^2(n-\tfrac12)^2$ d’un écart non nul qui tend vers zéro. Si tous les $z_n^2$ étaient multiples entiers d’un même pas positif, leurs différences secondes convergeraient dans cet ensemble discret, donc seraient finalement constantes. Leur limite vaut $2\pi^2$. L’écart au polynôme quadratique aurait alors une différence seconde nulle à partir d’un certain rang. Cet écart serait affine à partir de ce rang, et sa limite nulle le rendrait identiquement nul, ce qui contredit $\cos z_n=-1/\cosh z_n$. Le spectre complet ne fournit donc aucune période commune à toutes les superpositions.

> [!PIEGE]
> Les décimales données suffisent à écarter des rangs entiers de $\omega_1$. Une approximation décimale ne permet pas de reconnaître une pulsation irrationnelle. L’argument utilisant l’ensemble des racines distingue ces deux questions. Une vibration monomodale, elle, reste périodique.

## Partie IV — Un piano joue plus ou moins juste …

Dans la corde de piano, traction et flexion agissent ensemble. Les amplitudes doivent toujours satisfaire les conditions de bord. La fréquence de chaque mode se déduit ensuite du nombre d’onde permis et de la relation de dispersion.

## IV.A — Anharmonicité d’une corde réelle

### Q32

> [!INDICATION]
> Appliquer l’écriture harmonique à la seule variable temporelle puis diviser l’équation par $c^2$.

#### Solution

La dérivation temporelle seconde du facteur harmonique multiplie celui-ci par $-\omega^2$. L’équation devient $Af^{(4)}-c^2f''-\omega^2f=0$. Avec $D=A/c^2$ et $k=\omega/c$,

$$\boxed{Df^{(4)}-f''-k^2 f=0}$$

### Q33

> [!INDICATION]
> Écrire l’équation caractéristique comme une équation quadratique en le carré de l’exposant spatial.

> [!INDICATION]
> Classer les deux valeurs du carré par signe avant de prendre les racines. Associer chaque paire de racines aux fonctions réelles correspondantes.

#### Solution

L’essai $f=e^{sx}$ donne $Ds^4-s^2-k^2=0$. Pour $D>0$ et $k>0$, les deux valeurs de $s^2$ sont

$$u_+=\frac{1+\sqrt{1+4Dk^2}}{2D}$$

$$u_-=\frac{1-\sqrt{1+4Dk^2}}{2D}$$

Comme $u_+>0$ et $u_-<0$, les racines de l’équation caractéristique sont $\pm K_R$ et $\pm iK_I$. Par conséquent,

$$\boxed{K_R=\sqrt{\frac{1+\sqrt{1+4Dk^2}}{2D}}}$$

$$\boxed{K_I=\sqrt{\frac{\sqrt{1+4Dk^2}-1}{2D}}}$$

Les exponentielles de racines réelles donnent le sinus et le cosinus hyperboliques. Les deux racines imaginaires donnent le sinus et le cosinus ordinaires, ce qui restitue la forme (14).

> [!METHODE]
> Le signe vient des opérations dans le bon ordre. On résout d’abord pour $s^2$, puis on prend les racines carrées. Le terme $u_-$ négatif correspond aux deux racines imaginaires. Pour contrôler les unités, $D$ a la dimension d’une longueur au carré et $Dk^2$ est sans dimension.

### Q34

> [!INDICATION]
> Chercher une liaison qui bloque la position de l’extrémité tout en laissant pivoter la corde dans le plan de flexion. Vérifier qu’elle peut aussi reprendre la traction.

#### Solution

On peut employer **deux pivots idéaux d’axes parallèles à $Oz$**, solidaires du bâti, centrés sur les extrémités de la fibre moyenne. À chaque extrémité, la corde est solidaire de la partie mobile du pivot.

```text
    bâti fixe                                  bâti fixe
        ⊙──────────────────────────────────────────⊙
       x=0                 corde                   x=L
   pivot selon z                              pivot selon z
```

Les pivots bloquent les translations et reprennent en particulier la traction axiale. La rotation de chaque extrémité est libre dans le plan de vibration. Le couple de liaison projeté selon $\vec e_z$ est donc nul, ce qui impose $f''=0$ en vertu de $M=\gamma\,\partial_x^2 Y$.

> [!PIEGE]
> Un serrage qui fixe aussi l’orientation de la corde modélise un encastrement. Il imposerait une pente nulle. Ici, l’orientation de la pièce mobile suit la tangente et la liaison est capable de transmettre une force sans couple autour de son axe.

### Q35

> [!INDICATION]
> Écrire la contribution trigonométrique et la contribution hyperbolique séparément. À chaque bord, quelles informations indépendantes donnent $f$ et $f''$ ?

> [!INDICATION]
> Après séparation, étudier les zéros possibles des deux familles sur l’intervalle.

#### Solution

Écrivons $f=g+h$, où $g$ contient les termes trigonométriques et $h$ les termes hyperboliques. Pour chaque extrémité, $f=0$ impose $h=-g$ et $f''=-K_I^2g+K_R^2h$. Ainsi $f''=0$ y donne $(K_I^2+K_R^2)g=0$. Les fonctions $g$ et $h$ s’annulent donc séparément aux deux bords.

Pour $h$, la condition en $0$ élimine le cosinus hyperbolique, puis celle en $L$ élimine le sinus hyperbolique, car $\sinh(K_RL)>0$. Pour $g$, la condition en $0$ élimine le cosinus. Il reste une solution non nulle lorsque $\sin(K_IL)=0$, soit

$$\boxed{K_{I,n}=\frac{n\pi}{L}}$$

$$\boxed{f_n(x)=F_1\sin\left(\frac{n\pi x}{L}\right)}$$

Ici $n$ est un entier strictement positif et $F_1$ représente l’amplitude complexe du mode.

### Q36

> [!INDICATION]
> Réutiliser l’équation caractéristique en prenant l’exposant imaginaire. Insérer ensuite le nombre d’onde autorisé.

> [!INDICATION]
> Factoriser la contribution de la tension. Remplacer le même coefficient de deux façons, d’abord avec $N$, puis avec la fréquence de la corde parfaitement souple.

#### Solution

Pour une racine $s=iK_I$, l’équation caractéristique donne $k^2=K_I^2+DK_I^4$. On en tire

$$\omega_n^2=c^2K_{I,n}^2+AK_{I,n}^4$$

En remplaçant $K_{I,n}$ par $n\pi/L$ et en factorisant le terme de tension, on trouve

$$\boxed{\nu_n=n\nu_0\sqrt{1+Bn^2}}$$

$$\nu_0=\frac{c}{2L}$$

$$B=\frac{\pi^2 A}{c^2L^2}$$

La masse linéique $\mu=\pi r^2\rho$ et la relation $c^2=N/\mu$, avec $A=r^2E/(4\rho)$, donnent

$$\boxed{B=\frac{\pi^3 E r^4}{4NL^2}}$$

En exprimant $c$ par $2L\nu_0$, on obtient aussi

$$\boxed{B=\frac{\pi^2 r^2 E}{16\rho L^4\nu_0^2}}$$

> [!METHODE]
> La relation de dispersion porte sur la pulsation au carré. Le terme de tension est proportionnel au carré du nombre d’onde et celui de flexion à sa quatrième puissance. Après factorisation, leur rapport est en $n^2$. Le quotient entre une fréquence et la fréquence de la corde souple contient ensuite une racine carrée.

### Q37

> [!INDICATION]
> Repérer quels paramètres font diminuer le coefficient sans changer les autres. Examiner le rapport des deux termes de rappel pour un mode donné.

#### Solution

À autres paramètres fixés, $B$ décroît en allongeant la corde, en augmentant sa tension, en diminuant son rayon ou en utilisant un matériau de module d’Young plus faible. À hauteur fixée, la seconde formule de Q36 montre notamment l’intérêt d’une corde plus longue et plus fine pour un même matériau.

Lorsque $Bn^2\ll 1$ sur les rangs considérés, la contribution de flexion à $\omega_n^2$ est faible devant celle de la tension. Les fréquences tendent vers $n\nu_0$, celles d’une **corde souple de Melde**. À $B$ fixé, l’écart à ce modèle devient plus sensible quand le rang augmente.

## IV.B — Piano droit, piano à queue

On compare deux cordes accordées à la même note. L’accord contraint la tension et la longueur conjointement. Garder les chiffres utiles dans les étapes intermédiaires permet de distinguer un petit décalage spectral des arrondis imposés.

### Q38

> [!INDICATION]
> Repérer la fréquence que désigne le la₂. Comparer le dixième partiel au dixuple de cette fréquence.

> [!INDICATION]
> Utiliser un développement de la racine sur le rapport des fréquences. Comparer les écarts relatifs avant d’arrondir la fréquence calculée.

#### Solution

Les $220\,\mathrm{Hz}$ sont la fréquence réelle $\nu_1$. En éliminant $\nu_0$ entre les modes $1$ et $10$,

$$\nu_{10}=10\nu_1\sqrt{\frac{1+100B}{1+B}}$$

Comme $100B$ vaut $3{,}5\times10^{-2}$, le développement de la racine donne un décalage relatif par rapport à $10\nu_1$ proche de $99B/2$, soit $2\times10^{-2}$ à un chiffre significatif. L’écart en fréquence vaut

$$\boxed{\nu_{10}-10\nu_1\simeq 4\times10^1\,\mathrm{Hz}}$$

La fréquence $\nu_{10}$ vaut donc environ $2\times10^3\,\mathrm{Hz}$ à un chiffre significatif. Pour la situer plus finement, le demi-ton supérieur à l’harmonique parfaite se trouve à $2^{1/12}(10\nu_1)$, soit près de $6\,\%$ au-dessus de celle-ci. Ainsi,

$\boxed{10\nu_1<\nu_{10}}$

$\boxed{\nu_{10}<2^{1/12}(10\nu_1)}$

Le dixième partiel est plus aigu que l’harmonique parfaite, avec un écart inférieur à un demi-ton.

La quantité pertinente pour mesurer l’anharmonicité à accord identique est l’écart à $10\nu_1$. Pour le trouver, on peut réécrire le carré du rapport $\nu_{10}/(10\nu_1)$ sous la forme $1+99B/(1+B)$ puis développer $\sqrt{1+x}$ au premier ordre.

> [!PIEGE]
> Un arrondi immédiat à un chiffre significatif donne la même valeur pour le partiel, l’harmonique et le demi-ton supérieur. Comparer des écarts relatifs permet de conserver le sens physique de l’estimation tout en respectant la consigne d’arrondi.

### Q39

> [!INDICATION]
> Former le rapport des coefficients de Q36 en choisissant l’expression qui exploite directement les dimensions des deux cordes.

> [!INDICATION]
> Tenir compte du fait que les deux instruments jouent la même note. Repérer la puissance de la longueur qui gouverne la comparaison.

#### Solution

Notons $\mathrm d$ le piano droit et $\mathrm q$ le piano à queue. Le module d’Young et la masse volumique sont identiques. Pour le même la₂, les fréquences $\nu_0$ diffèrent de $\nu_1$ d’un facteur $\sqrt{1+B}$ voisin de $1$. À l’ordre utile,

$$\frac{B_{\mathrm q}}{B_{\mathrm d}}\simeq\left(\frac{0{,}79}{0{,}96}\right)^2\left(\frac{67{,}7}{170{,}1}\right)^4$$

$$\boxed{\frac{B_{\mathrm d}}{B_{\mathrm q}}\simeq 6\times 10^1}$$

On obtient $B_{\mathrm q}\simeq 6\times10^{-6}$. Les écarts relatifs entre partiels et harmoniques parfaites sont, aux rangs tels que $Bn^2\ll 1$, proportionnels à $B$ au premier ordre. Le piano à queue a donc, dans ce modèle, un spectre plus proche du spectre harmonique.

En conservant la correction de la fondamentale, on trouve à $\nu_1$ fixée

$$\frac{B}{1+B}=\frac{\pi^2 E r^2}{16\rho L^4\nu_1^2}$$

Dans les deux exemples, $B$ est assez petit pour assimiler le membre de gauche à $B$. Le calcul avec les diamètres est valable parce que leur rapport est identique à celui des rayons.

### Q40

> [!INDICATION]
> Déduire la tension de la masse linéique et de la vitesse de propagation. Pour retrouver la vitesse, relier la longueur au la₂.

> [!INDICATION]
> Appliquer ensuite le nombre de cordes du modèle au résultat par corde. Effectuer un seul arrondi sur chaque charge totale.

#### Solution

Pour une corde, $N=\mu c^2$ avec $c=2L\nu_0$ et $\nu_0=\nu_1/\sqrt{1+B}$. Par conséquent,

$$N=\frac{4\pi\rho r^2L^2\nu_1^2}{1+B}$$

Le cadre doit reprendre $88\times3$ tensions. Leur somme en norme est

$$F_{\mathrm{cadre}}=264\,\frac{4\pi\rho r^2L^2\nu_1^2}{1+B}$$

On prend $\nu_1=220\,\mathrm{Hz}$ et $\rho=8\,000\,\mathrm{kg\,m^{-3}}$. Le facteur $1+B$ est assimilable à $1$ à la précision demandée. Avec $L_{\mathrm d}=0{,}677\,\mathrm m$ et $r_{\mathrm d}=0{,}48\,\mathrm{mm}$,

$$\boxed{F_{\mathrm{cadre,d}}\simeq 1\times10^5\,\mathrm N}$$

Avec $L_{\mathrm q}=1{,}701\,\mathrm m$ et $r_{\mathrm q}=0{,}395\,\mathrm{mm}$,

$$\boxed{F_{\mathrm{cadre,q}}\simeq 6\times10^5\,\mathrm N}$$

Les tensions individuelles sont de l’ordre de $5\times10^2\,\mathrm N$ pour le piano droit et de $2\times10^3\,\mathrm N$ pour le piano à queue. Les totaux sont calculés avant l’arrondi des tensions individuelles. Ils estiment la charge exercée sur le cadre par les ancrages. Les forces des deux extrémités d’une même corde sont opposées.

> [!METHODE]
> À note fixée, la célérité est proportionnelle à la longueur, à faible $B$. Une corde plus longue peut donc être moins anharmonique tout en chargeant davantage le cadre. La formule $N=\mu c^2$ permet de comparer l’effet de l’allongement de la corde à celui de la diminution du diamètre.

## Bilan

Les conditions aux extrémités se déduisent des mouvements interdits et des actions transmissibles. Appliquées à la solution spatiale, elles sélectionnent les nombres d’onde autorisés. La relation de dispersion fixe ensuite le spectre. Une corde souple donne des fréquences proportionnelles au rang, une lame sur deux appuis donne une suite quadratique, et la lame encastrée-libre n’a pas de période commune à tous ses modes. Chercher cette période permet de distinguer série de Fourier temporelle et décomposition en modes.

Sous une charge ponctuelle, le saut de l’effort tranchant se traduit en un saut de la dérivée troisième du déplacement. La relation entre la force et la flèche fournit la raideur du ressort équivalent. Pour une estimation acoustique, enchaîner conversion des décibels en intensité, intégration sur la sphère, puis estimation de l’énergie sur la durée caractéristique. La vérification du contact relève d’un autre bilan, celui de la quantité de mouvement de la lame entière.

Dans le piano, le nombre d’onde conserve sa valeur $n\pi/L$ avec les fixations retenues. La flexion déplace les partiels, surtout aux rangs élevés. À hauteur fixée, l’influence de la longueur sur l’anharmonicité se lit dans la dépendance en $L^{-4}$. L’effort sur le cadre se retrouve pour sa part à partir de la tension par corde.
