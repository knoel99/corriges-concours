# X-ENS MP — Physique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5c0661dbcf8d6ecb6a239ad92d0370a9fd5bb79a#diff-93171b039e62463843f1a246b42e3eb4aee9348ee3ef096a47cdc9b5a6f66b08) |

## Présentation du sujet

**Flexion et flambage de systèmes mécaniques** est une épreuve de quatre heures sans calculatrice. Les 45 questions se répartissent en trois parties largement indépendantes. La chaîne d’aimants (Q1 à Q25) et la lame encastrée (Q26 à Q38) fléchissent sous leur poids. Le verre (Q39 à Q45) vibre autour d’une forme déjà courbe. Dans chaque cas, le terme quadratique de l’énergie potentielle détermine le rappel et, avec l’énergie cinétique, la pulsation.

## 1 — Chaîne d’aimants en interaction magnétique

## 1.1 — Caractérisation du champ magnétique créé par un aimant

### Q1

#### Solution

Dans un plan méridien, la tangente à la ligne de champ a pour composantes $\mathrm dr$ et $r\,\mathrm d\theta$. La colinéarité avec le champ (3) donne, hors de l’axe,

$$\frac{\mathrm dr}{r}=2\cot\theta\,\mathrm d\theta.$$

L’intégration fournit, pour toute constante $C$ positive,

$$\boxed{r=C\sin^2\theta}.$$

Le tracé est symétrique de part et d’autre de $Oz$. Les lignes **sortent du côté nord** de la bille, s’écartent de l’axe, traversent le plan équatorial vers le bas à la distance $C$, puis **rentrent du côté sud**. En effet, $B_\theta$ est positif pour $0<\theta<\pi$. Sur les deux demi-axes, le champ pointe vers $+z$.

```text
                    ↑ z
                    ↑
        ╭────←────╮   ╭────→────╮
     ╭──╯         ╰─N─╯         ╰──╮
     │             (↑)             │
     ↓───────────── O ─────────────↓──→ y
     │             ( )             │
     ╰──╮         ╭─S─╮         ╭──╯
        ╰────→────╯   ╰────←────╯
                    ↑
```

### Q2

#### Solution

L’angle positif est compté de $\vec e_z$ vers $-\vec e_y$. On a donc

$$\vec e_r=\cos\theta\,\vec e_z-\sin\theta\,\vec e_y,$$

$$\vec e_\theta=-\sin\theta\,\vec e_z-\cos\theta\,\vec e_y.$$

Dans (3), le facteur $\cos\theta$ change de signe en même temps que $\vec e_r$ entre les deux pôles. À l’équateur, c’est le produit $\sin\theta\,\vec e_\theta$ qui vaut toujours $-\vec e_z$. D’où, en notant $B_D=\mu_0 M/(4\pi D^3)$,

$$\boxed{\vec B_0(P_1)=2B_D\,\vec e_z},$$

$$\boxed{\vec B_0(P_2)=-B_D\,\vec e_z},$$

$$\boxed{\vec B_0(P_3)=2B_D\,\vec e_z},$$

$$\boxed{\vec B_0(P_4)=-B_D\,\vec e_z}.$$

### Q3

#### Solution

L’aimantation est uniforme et la bille a pour rayon $D/2$. Son moment vaut donc

$$M=M_v\frac{\pi D^3}{6}.$$

En reportant dans le champ axial, on obtient

$$\boxed{\vec B_0(P_1)\cdot\vec e_z=\frac{\mu_0 M_v}{12}}.$$

Avec les données de l’énoncé, cela donne **$9{,}4\times10^{-2}\ \mathrm T$**. Ce champ, de l’ordre du dixième de tesla, dépasse de plusieurs milliers de fois un champ terrestre de quelques dizaines de microteslas. La dépendance en $D$ disparaît car le point d’observation est à une distance égale au diamètre.

## 1.2 — Maillon formé de deux billes

### Q4

#### Solution

Posons $a=D/2$. Sur la bille fixe, l’arc parcouru de $I_0$ au contact $I$ a pour longueur algébrique $a\theta$.

Sur la bille mobile, la direction du contact a tourné de $\theta$ alors que le rayon matériel allant vers $I_1$ a tourné de $\theta_1$. Le roulement sans glissement impose l’égalité des longueurs des arcs parcourus en sens opposés sur les deux billes. On obtient donc

$$a\theta=a(\theta_1-\theta).$$

Comme les deux marques coïncidaient à l’origine,

$$\boxed{\theta_1=2\theta}.$$

### Q5

#### Solution

La bille (1) subit **son poids** appliqué en $O_1$, **l’action magnétique de (0)**, qui comporte une force et un couple au centre, et **la réaction de contact en $I$**, avec une composante normale et une composante tangentielle de frottement statique.

### Q6

#### Solution

La puissance de la paire d’actions de contact est le produit scalaire de la force de contact par la vitesse relative en $I$. Elle est nulle par roulement sans glissement. Le support agit sur une bille immobile. La pesanteur et l’interaction magnétique des moments permanents dérivent d’énergies potentielles. En l’absence de dissipation, **la somme de l’énergie cinétique et des deux énergies potentielles est constante**.

### Q7

#### Solution

Le moment est lié à la bille. Il fait avec $\vec e_r$ l’angle orienté $\theta_1-\theta$, qui vaut $\theta$ d’après Q4. Ainsi

$$\boxed{\vec M_1=M(\cos\theta\,\vec e_r+\sin\theta\,\vec e_\theta)}.$$

### Q8

#### Solution

L’énergie d’interaction de la paire, comptée une seule fois, est $U=-\vec M_1\cdot\vec B_0(O_1)$. Avec (3) et Q7,

$$U(\theta)=-\frac{\mu_0M^2}{4\pi D^3}(2\cos^2\theta+\sin^2\theta).$$

En retranchant $U(0)$, on trouve

$$E_B=\frac{\mu_0M^2}{4\pi D^3}\sin^2\theta.$$

L’identification avec (4), puis la substitution du moment de Q3, donnent

$$K=\frac{\mu_0M^2}{2\pi D^3},$$

$$\boxed{K=\frac{\pi\mu_0 M_v^2 D^3}{72}}.$$

### Q9

#### Solution

La vitesse du centre est $D\dot\theta\,\vec e_\theta$ et la vitesse angulaire propre est $\dot\theta_1\,\vec e_x$. La somme des énergies de translation du centre et de rotation autour du centre donne

$$\boxed{E_{c1}=\frac12 mD^2\dot\theta^2+\frac12 J\dot\theta_1^2}.$$

### Q10

#### Solution

Comme $\dot\theta_1=2\dot\theta$, le coefficient de $\dot\theta^2/2$ vaut

$$J'=mD^2+4J.$$

La formule (2) conduit à

$$\boxed{J'=\frac75mD^2}.$$

### Q11

#### Solution

L’altitude du centre passe de $D$ à $D\cos\theta$. Avec la référence imposée,

$$\boxed{E_{g1}=mgD(\cos\theta-1)}.$$

### Q12

#### Solution

Les deux courbes sont paires. Sur $[0,\pi]$, $E_B$ monte de zéro jusqu’à $K/2$ au milieu de l’intervalle, puis redescend à zéro. Sur ce même intervalle, $E_{g1}$ décroît de zéro à $-2mgD$ et vaut $-mgD$ au milieu.

Les deux courbes se rejoignent avec une **tangente horizontale en $\theta=0$**. Elles ont aussi une tangente horizontale en $\theta=\pm\pi$. Les deux maxima de $E_B$ en $\theta=\pm\pi/2$ ont eux aussi une tangente horizontale.

```text
 Énergie ↑
     K/2 │           •••••                   •••••            E_B
         │         ••     •                 •     ••
         │        •        ••             ••        •
         │       •           •           •           •
         │      •             •         •             •
         │  ••••               •••• ••••               ••••
       0 ├─●───────────────────────●───────────────────────●──→ θ
         │                 ×××××××× ××××××××
         │               ××                 ××
    −mgD │            ×××                     ×××             E_g1
         │         ×××                           ×××
         │      ×××                                 ×××
   −2mgD │ ×××××                                       ×××××
           −π        −π/2          0          π/2          π
```

Les hauteurs sont schématiques. Le magnétisme favorise les deux alignements verticaux. La pesanteur favorise la position basse et déstabilise la position haute. **La stabilité en haut dépend donc des courbures des deux courbes à l’origine.**

### Q13

#### Solution

Posons $V=E_B+E_{g1}$. La conservation de l’énergie donne après dérivation

$$\dot\theta\left[J'\ddot\theta+(K\cos\theta-mgD)\sin\theta\right]=0.$$

Pour un mouvement non constant, on simplifie aux instants où la vitesse est non nulle, puis on prolonge par continuité aux points de rebroussement. Les équilibres vérifient aussi $V'(\theta)=0$. L’équation est

$$\boxed{J'\ddot\theta+(K\cos\theta-mgD)\sin\theta=0}.$$

### Q14

#### Solution

La courbure de l’énergie en position haute vaut

$$V''(0)=K-mgD.$$

Le rapport $S=K/(mgD)$ compare la raideur magnétique de rappel à la valeur absolue de la raideur déstabilisante du poids. Pour $S=1$, la forme exacte est

$$V(\theta)=-\frac{mgD}{2}(1-\cos\theta)^2.$$

L’origine est alors un maximum, même si la courbure s’annule. Le critère de stabilité locale est donc

$$\boxed{S>1}.$$

Dans ce cas, les maxima voisins vérifient $\cos\theta=1/S$. Ils séparent le puits de la position haute des positions basses d’énergie $-2mgD$.

### Q15

#### Solution

Comme $S\sim 100$, le rappel magnétique domine largement près de l’origine. La position haute est **stable pour les petites perturbations**, métastable si l’on autorise le passage vers le bas.

### Q16

#### Solution

Au premier ordre, l’équation du mouvement est

$$J'\ddot\theta+(K-mgD)\theta=0.$$

C’est un oscillateur harmonique de pulsation

$$\boxed{\omega_1=\sqrt{\frac{5g}{7D}(S-1)}}.$$

Pour $S\gg1$, on peut remplacer $S-1$ par $S$.

Avec $S\simeq 100$ et $D=13\ \mathrm{mm}$, on trouve $\omega_1\simeq 2{,}3\times10^2\ \mathrm{rad\,s^{-1}}$. La fréquence $f_1=\omega_1/(2\pi)$ vaut donc

$$\boxed{f_1\simeq 37\ \mathrm{Hz}}.$$

## 1.3 — Édifice formé de N billes

### Q17

#### Solution

La courbure est uniforme à chaque instant. **Un seul mouvement collectif** est décrit. Une oscillation présentant un nœud intérieur, avec des portions qui fléchissent en sens opposés, est exclue, de même que la propagation d’une déformation le long de la chaîne.

### Q18

#### Solution

Le champ dipolaire et l’énergie de couplage à orientations fixées décroissent en $1/r^3$. Près de l’alignement, le deuxième voisin, à distance voisine de $2D$, contribue donc environ **huit fois moins** que le premier à l’énergie d’interaction. La force décroît même en $1/r^4$. La troncature aux premiers voisins est une approximation.

### Q19

#### Solution

Notons $\beta_j$ l’inclinaison de la droite orientée $O_{j-1}O_j$ par rapport à la verticale. Notons $\varphi_j$ la rotation de la bille $j$ depuis la configuration verticale.

Les deux angles fléchés de la figure 4, lus sur les prolongements des liaisons, donnent $\beta_1=\alpha$, puis $\beta_2=2\alpha$. Avec $H_\alpha$,

$$\beta_j=j\alpha.$$

Pour appliquer Q4 et Q8 au contact $j$, plaçons-nous dans le repère lié à la bille inférieure. L’angle du maillon dans ce repère est $\eta_j=\beta_j-\varphi_{j-1}$. Le roulement donne

$$\varphi_j-\varphi_{j-1}=2\eta_j.$$

Ainsi $\varphi_j=\beta_j+\eta_j$. Au contact suivant, on obtient

$$\eta_{j+1}=\alpha-\eta_j.$$

Puisque $\varphi_0=0$, le premier angle relatif vaut $\alpha$. Les suivants valent alternativement $0$ et $\alpha$. Seuls les contacts de rang impair contribuent. La somme sur les paires voisines, puis son développement à l’ordre deux, donnent

$$E_{BN}=\frac K2\sum_{j=1}^N\sin^2\eta_j,$$

$$\boxed{E_{BN}\simeq\frac K2\left\lceil\frac N2\right\rceil\alpha^2}.$$

**Convention géométrique.** L’égalité des angles entre cordes successives fixe leurs écarts, mais il reste à préciser l’inclinaison initiale. Si l’on impose plutôt que le rayon $AO$ soit exactement horizontal, la première corde fait le demi-angle au centre avec la verticale. On a alors $\beta_1=\alpha/2$, ce qui donne $\eta_j=\alpha/2$ à chaque contact et **$E_{BN}\simeq NK\alpha^2/8$**. On conserve les angles fléchés pour la suite du calcul principal.

### Q20

#### Solution

La projection verticale de la première liaison est $D\cos\alpha$. La variation $D(\cos\alpha-1)$ vaut donc, au premier ordre non nul,

$$\boxed{\Delta z_1\simeq-\frac{D\alpha^2}{2}}.$$

### Q21

#### Solution

Il faut ajouter à la variation précédente celle de la seconde liaison, inclinée de $2\alpha$,

$$\Delta z_2=D(\cos\alpha+\cos 2\alpha-2).$$

Les pertes d’altitude dues aux deux liaisons sont dans le rapport de $1$ à $4$, d’où

$$\boxed{\Delta z_2\simeq-\frac52D\alpha^2}.$$

### Q22

#### Solution

Les $n$ liaisons conduisant à $O_n$ ont toutes une inclinaison petite puisque $|N\alpha|\ll1$. En additionnant leurs projections, on trouve

$$\Delta z_n\simeq-\frac{D\alpha^2}{2}\sum_{j=1}^n j^2,$$

$$\boxed{\Delta z_n\simeq-\frac{D\alpha^2}{12}n(n+1)(2n+1)}.$$

### Q23

#### Solution

Chaque bille mobile apporte $mg\Delta z_n$. Avec l’approximation (8), la somme intérieure des carrés est équivalente à $n^3/3$ pour $n$ grand. Il reste donc

$$E_{gN}\simeq-\frac{mgD\alpha^2}{6}\int_0^N x^3\,\mathrm dx,$$

$$\boxed{E_{gN}\simeq-\frac{mgD}{24}N^4\alpha^2}.$$

Sans l’approximation intégrale, la somme des $n(n+1)(2n+1)$ vaut $N(N+1)^2(N+2)/2$. Il suffirait donc de remplacer $N^4$ par $N(N+1)^2(N+2)$ dans ce résultat.

### Q24

#### Solution

L’énergie potentielle est paire en $\alpha$, donc sa dérivée s’annule dans la configuration verticale. Cette configuration est un minimum local à l’ordre deux si le coefficient de $\alpha^2$ dans $E_{BN}+E_{gN}$ est strictement positif. Avec Q19 et Q23, cette condition s’écrit

$$N^4<12S\left\lceil\frac N2\right\rceil.$$

Pour conserver seulement le terme dominant en $N$ comme dans (8), on remplace le nombre de contacts impairs par $N/2$. Ainsi

$$\boxed{N^3<6S}.$$

Si le terme quadratique s’annule, la stabilité dépend des termes d’ordre supérieur. La rigidité magnétique croît comme $N$ et l’effet déstabilisant du poids comme $N^4$. L’approximation intégrale **sous-estime la perte d’altitude** et surestime donc la hauteur stable. Elle est médiocre si le nombre critique est de l’ordre de dix.

### Q25

#### Solution

Pour $S\sim10^2$, le seuil continu de Q24 est

$$N_c\simeq(6S)^{1/3}.$$

On trouve $N_c\simeq8{,}4$, soit **environ huit billes mobiles** au-dessus de la bille fixe. À titre de contrôle, pour $S$ fixé à $100$, la somme discrète impose

$$N(N+1)^2(N+2)<12S\left\lceil\frac N2\right\rceil.$$

Elle donne sept billes mobiles stables, la huitième déstabilisant l’édifice.

**Influence de la géométrie de départ.** Si l’on retient la tangence verticale en $O$ évoquée en Q19, les inclinaisons deviennent $\beta_j=(j-1/2)\alpha$. Dans la somme de Q22, on remplace donc $j^2$ par $(j-1/2)^2$. On aurait alors

$$\Delta z_n\simeq-\frac{D\alpha^2}{24}n(4n^2-1).$$

Les deux premières variations seraient alors $-D\alpha^2/8$ et $-5D\alpha^2/4$. Le terme dominant de Q23 reste le même, mais le rappel de Q19 conduit à $N^3<3S$, soit un seuil voisin de $6{,}7$.

Enfin, attribuer directement à chaque contact l’énergie $K\alpha^2/2$ de la première paire donnerait $E_{BN}\simeq NK\alpha^2/2$. Le critère serait alors $N^3<12S$, soit un seuil d’environ onze billes. Cette dernière estimation suppose des ressorts angulaires identiques sollicités chacun de $\alpha$ et omet la rotation des billes intermédiaires dans la loi de roulement.

## 2 — Instabilité de flambage d’une lame

## 2.1 — Caractérisation du comportement élastique du matériau

### Q26

#### Solution

Il faut une **petite déformation relative**, en restant dans le domaine élastique linéaire du matériau,

$$\boxed{\frac{|u|}{a}\ll1}.$$

La loi de Hooke est alors le terme du premier ordre de la relation entre contrainte et déformation au voisinage de l’état naturel.

### Q27

#### Solution

Lors d’une déformation quasi statique, le travail élémentaire reçu est $F\,\mathrm du$, car $u$ mesure l’écartement supplémentaire des deux extrémités. En utilisant (9),

$$E_{Y,b}=\int_0^u\frac{YS}{a}v\,\mathrm dv,$$

$$\boxed{E_{Y,b}=\frac{YS}{2a}u^2}.$$

Cette énergie est positive en traction comme en compression.

## 2.2 — Étude du flambage

### Q28

#### Solution

Sur la figure 7, $L=R\theta$. La fibre repérée par $h$ décrit le même angle que la fibre neutre avec le rayon algébrique $R+h$. Son allongement vaut donc

$$u(h)=h\theta.$$

Appliquons Q27 à la couche de section $b\,\mathrm dh$ et de longueur initiale $L$. Son énergie élastique vaut

$$\mathrm dE_Y=\frac{Yb}{2L}u(h)^2\,\mathrm dh.$$

En sommant sur les deux côtés de la surface neutre, on obtient

$$E_Y=\frac{Yb\theta^2}{2L}\int_{-e/2}^{e/2}h^2\,\mathrm dh,$$

$$\boxed{E_Y=\frac{Ybe^3}{24L}\theta^2}.$$

### Q29

#### Solution

La déformation relative est $h/R$. Sa valeur absolue est maximale à la surface, en $h=\pm e/2$. Il faut donc

$$\boxed{\frac{e}{2|R|}\ll1}.$$

### Q30

#### Solution

Notons $s$ l’altitude initiale d’une tranche. Après flexion, son angle au centre est $s/R$ et l’altitude d’une fibre vaut $(R+h)\sin(s/R)$. Le terme en $h$ s’annule en moyenne sur la section symétrique. Avec la masse initiale $\rho be\,\mathrm ds$, on obtient

$$E_g=\rho gbe\int_0^L\left[R\sin(s/R)-s\right]\mathrm ds.$$

Le premier terme de $R\sin(s/R)$ compense l’altitude initiale. Il reste

$$E_g\simeq-\frac{\rho gbe}{6R^2}\int_0^L s^3\,\mathrm ds.$$

Avec $1/R=\theta/L$, on trouve

$$\boxed{E_g\simeq-\frac{\rho gbeL^2}{24}\theta^2}.$$

La baisse du centre de masse est indépendante du sens de flexion.

### Q31

#### Solution

La somme des deux énergies vaut à l’ordre deux

$$E_Y+E_g\simeq\frac{be}{24L}\left(Ye^2-\rho gL^3\right)\theta^2.$$

Le coefficient de $\theta^2$ s’annule pour $L_c^3=Ye^2/(\rho g)$. Il est positif pour $L<L_c$, où la verticale est stable, et négatif au-delà, où elle devient instable. La fonction demandée est

$$\boxed{F(Y,\rho,g,e)=\left(\frac{Y}{\rho ge}\right)^{1/3}}.$$

On a bien $L_c/e=F(Y,\rho,g,e)$. Doubler la largeur double à la fois la masse et le nombre de fibres sollicitées à chaque distance de la surface neutre. Les deux énergies sont proportionnelles à $b$, qui se simplifie au seuil.

### Q32

#### Solution

Les quantités $Y$ et $\rho ge$ ont la dimension d’une pression. Le triplet $\rho,g,e$ possède des dimensions indépendantes, car seule $\rho$ fait intervenir la masse et seul $g$ fait intervenir le temps. Pour le vérifier, imposons que $Y^p\rho^r g^s e^t$ soit sans dimension. L’annulation successive des exposants de masse, de temps et de longueur donne

$$r=-p,$$

$$s=-p,$$

$$t=-p.$$

Il reste donc un unique groupe indépendant formé avec ces quatre paramètres. Pour le voir apparaître dans la loi cherchée, prenons $e$ pour unité de longueur, $\sqrt{e/g}$ pour unité de temps et $\rho e^3$ pour unité de masse.

Dans ces unités, $e$, $g$ et $\rho$ ont pour valeur numérique 1. Seule la valeur de $Y$, égale à $Y/(\rho ge)$ dans ces unités, peut alors faire varier le rapport sans dimension $L_c/e$. L’homogénéité autorise donc toute loi de la forme

$$\frac{L_c}{e}=\Phi\left(\frac{Y}{\rho ge}\right).$$

**L’analyse dimensionnelle seule ne détermine ni la fonction $\Phi$, ni même l’exposant $1/3$ si l’on postule une loi de puissance.** Il faut une information mécanique sur la flexion.

### Q33

#### Solution

Pour un papier courant, prenons comme hypothèse un grammage $\sigma$ de $80\ \mathrm{g\,m^{-2}}$. Avec $e\simeq10^{-4}\ \mathrm m$, on estime la masse volumique par $\rho=\sigma/e$, soit **$8\times10^2\ \mathrm{kg\,m^{-3}}$**.

Sur la figure 8, en suivant la bande courbe depuis la prise entre les doigts jusqu’à la pointe, on estime la longueur libre à environ deux tiers de la longueur totale de $29{,}7\ \mathrm{cm}$. Comme elle dépasse à peine le seuil, on prend $L_c\simeq0{,}2\ \mathrm m$. Q31 donne

$$Y=\frac{\rho g L_c^3}{e^2}.$$

On trouve environ $6\times10^9\ \mathrm{Pa}$, soit **un ordre de grandeur de $10^{10}\ \mathrm{Pa}$**. La perspective et la position des doigts rendent la lecture de la longueur incertaine. Comme $Y$ varie en $L_c^3$, une erreur relative de 10 % sur cette longueur se traduit au premier ordre par une erreur relative de 30 % sur le module.

### Q34

#### Solution

Le centre de l’arc a pour ordonnée $-R$. À l’altitude initiale $z$, le point de la fibre neutre a tourné de $z/R$. Son déplacement horizontal vaut donc

$$\delta(z)=R\big[\cos(z/R)-1\big].$$

Pour une fibre décalée de $h$, le facteur devant les crochets devient $R+h$, ce qui laisse inchangé le terme du premier ordre en $\theta$. Finalement,

$$\boxed{\delta(z)\simeq-\frac{z^2}{2L}\theta}.$$

À angle positif, l’extrémité se déplace vers les $y$ négatifs, conformément à la figure 7.

### Q35

#### Solution

La vitesse horizontale de la tranche à l’altitude initiale $z$ vaut $-z^2\dot\theta/(2L)$. En sommant les énergies de translation,

$$E_{ct}=\frac{\rho be\dot\theta^2}{8L^2}\int_0^L z^4\,\mathrm dz,$$

$$\boxed{E_{ct}=\frac{\rho beL^3}{40}\dot\theta^2}.$$

### Q36

#### Solution

En divisant les coefficients de $\dot\theta^2$ dans (11) et dans Q35, on obtient

$$\frac{E_{cr}}{E_{ct}}=\frac59\left(\frac eL\right)^2.$$

La rotation propre des tranches est donc négligeable pour **une lame élancée**, telle que $e\ll L$.

### Q37

#### Solution

L’énergie cinétique s’écrit $I\dot\theta^2/2$ et l’énergie potentielle $C\theta^2/2$, avec

$$I=\frac{\rho beL^3}{20},$$

$$C=\frac{be}{12L}(Ye^2-\rho gL^3).$$

On dérive l’énergie mécanique constante et on simplifie par $\dot\theta$ entre les points de rebroussement. L’équation $I\ddot\theta+C\theta=0$ se prolonge par continuité en ces points.

Posons $q=L/L_c$. Pour $q<1$, la pulsation est la racine positive de $C/I$. On trouve

$$\boxed{\omega=\sqrt{\frac{5g}{3L}\left(q^{-3}-1\right)}}.$$

Elle décroît avec $L$ et s’annule au seuil, où le rappel élastique compense exactement l’effet du poids à l’ordre linéaire. Pour $L\ll L_c$ tout en gardant $e\ll L$, la gravité devient négligeable et

$$\omega\simeq\frac{e}{L^2}\sqrt{\frac{5Y}{3\rho}}.$$

### Q38

#### Solution

Pour $q>1$, la raideur $C$ est négative. Une solution en $\exp(t/\tau)$ vérifie $I/\tau^2=-C$. Il vient

$$\boxed{\tau=\sqrt{\frac{3L}{5g(1-q^{-3})}}}.$$

La solution générale est une somme de deux exponentielles, $A\exp(t/\tau)+B\exp(-t/\tau)$. Sauf condition initiale annulant $A$, la perturbation croît et sort du domaine linéaire. Juste au-dessus du seuil, $1-q^{-3}\simeq3(q-1)$, donc

$$\tau\simeq\sqrt{\frac{L_c}{5g(q-1)}}.$$

La déstabilisation est très lente près du seuil. Pour $L\gg L_c$, on retrouve le temps gravitaire $\sqrt{3L/(5g)}$. À matériau et épaisseur fixés, $\tau^2$ varie comme $q^4/(q^3-1)$, dont la dérivée a le signe de $q^3-4$. La déstabilisation est donc la plus rapide pour **$L=4^{1/3}L_c$**.

## 3 — Le chant d’une flûte à champagne

### Q39

#### Solution

Le contour et sa tangente doivent se raccorder après un tour. Pour une amplitude non nulle, il faut donc $\sin(2\pi k)=0$ et $\cos(2\pi k)=1$. Ainsi $k$ est entier positif.

Pour $k=1$, l’équation polaire décrit au premier ordre un cercle de même rayon décalé de $a_0\varepsilon$ selon $Oy$. En effet, avec $x=a\cos\theta$ et $y=a\sin\theta$,

$$x^2+(y-a_0\varepsilon)^2=a_0^2+O(a_0^2\varepsilon^2).$$

La courbure n’est donc pas modifiée au premier ordre. Les modes **de flexion** correspondent à

$$\boxed{k\in\{2,3,4,\ldots\}}.$$

L’onde est **stationnaire** puisque l’amplitude temporelle multiplie un profil fixe. Pour $k=2$, les quatre nœuds sont sur les axes. Si $\varepsilon>0$, le verre s’allonge suivant $y=x$ et se resserre suivant $y=-x$. Pour $\varepsilon<0$, les deux diagonales échangent leurs rôles.

Sur cette vue de dessus, la déformation est amplifiée. Les points fins figurent le cercle initial et les disques marquent les nœuds. Les signes + et − tracent respectivement les contours à amplitude positive et négative.

```text
                      y
                      │
              −−−−    │    ++++
          −−−−  ··−−−−●−−++··  ++++
       −−−  ···· ++++ │ −−−− ····  +++
     −−   ···  +++    │    −−−  ···   ++
    −−  ··   +++      │      −−−   ··  ++
   −−  ·   +++        │        −−−   ·  ++
   −  ·  +++          │          −−−  ·  +
   − · +++            │            −−− · +
   −··++              │              −−··+
   −·+                │                −·+
────●─────────────────O─────────────────●────→ x
   +·−                │                +·−
   +··−−              │              ++··−
   + · −−−            │            +++ · −
   +  ·  −−−          │          +++  ·  −
   ++ ··   −−−        │        +++   ·· −−
    ++  ··   −−−      │      +++   ··  −−
     ++   ···  −−−    │    +++  ···   −−
       +++  ···· −−−− │ ++++ ····  −−−
          ++++  ··++−−●−−−−··  −−−−
              ++++    │    −−−−
                      │
```

### Q40

#### Solution

La configuration naturelle minimise l’énergie locale de déformation. Les deux expressions s’annulent en $R=a_0$, mais (a) devient négative si le rayon augmente. Seule la **proposition (b)** donne un minimum nul et un coût quadratique de chaque variation de courbure,

$$\boxed{F(R)=\left(\frac1R-\frac1{a_0}\right)^2}.$$

### Q41

#### Solution

À temps fixé, posons $u=\varepsilon\sin(k\theta)$. Alors $r=a_0(1+u)$ et $r''=-a_0k^2u$. Le carré de $r'$ est d’ordre deux en amplitude à $k$ fixé. Au premier ordre, le numérateur et le dénominateur de (15) deviennent

$$(r^2+r'^2)^{3/2}\simeq a_0^3(1+3u),$$

$$r^2+2r'^2-rr''\simeq a_0^2[1+(2+k^2)u].$$

En développant l’inverse du dénominateur puis le produit,

$$\boxed{R(\theta,\varepsilon)\simeq a_0[1-(k^2-1)\varepsilon\sin(k\theta)]}.$$

### Q42

#### Solution

L’écart de courbure vaut au premier ordre

$$\frac1R-\frac1{a_0}\simeq\frac{k^2-1}{a_0}\varepsilon\sin(k\theta).$$

Comme (13) contient son carré, cet ordre suffit. Pour $k$ entier non nul, l’intégrale de $\sin^2(k\theta)$ sur un tour vaut $\pi$. Avec $k_Y=Ybe^3a_0/12$, il vient

$$\boxed{E_Y\simeq\frac{\pi Ybe^3}{24a_0}(k^2-1)^2\varepsilon^2}.$$

### Q43

#### Solution

Dans le modèle radial, la vitesse d’un point est $a_0\dot\varepsilon\sin(k\theta)\,\vec u_r$. Le secteur élémentaire conserve sa masse initiale $\rho bea_0\,\mathrm d\theta$. On obtient

$$E_c=\frac12\rho bea_0^3\dot\varepsilon^2\int_0^{2\pi}\sin^2(k\theta)\,\mathrm d\theta,$$

$$\boxed{E_c=\frac{\pi\rho bea_0^3}{2}\dot\varepsilon^2}.$$

### Q44

#### Solution

Pendant les oscillations libres, on dérive l’énergie mécanique constante $E_c+E_Y$ et on simplifie par $\dot\varepsilon$ entre les points de rebroussement. On obtient au premier ordre l’équation suivante, qui se prolonge par continuité en ces points.

$$\pi\rho bea_0^3\ddot\varepsilon+\frac{\pi Ybe^3}{12a_0}(k^2-1)^2\varepsilon=0.$$

En divisant par le coefficient d’inertie, on identifie

$$\boxed{\omega_k=(k^2-1)\frac{e}{a_0^2}\sqrt{\frac{Y}{12\rho}}}.$$

La hauteur $b$ multiplie de la même façon les deux énergies. Le mode de flexion de plus basse fréquence est **$k=2$**.

### Q45

#### Solution

Sur la figure 10, entre les crêtes situées vers $-3{,}9\ \mathrm{ms}$ et $+3{,}9\ \mathrm{ms}$, on compte douze périodes. Avec $T\simeq7{,}8\ \mathrm{ms}/12$, on obtient

$$T\simeq0{,}65\ \mathrm{ms},$$

$$f_2\simeq1{,}5\ \mathrm{kHz}.$$

En isolant $Y$ dans Q44 pour $k=2$ et en utilisant $\omega_2=2\pi/T$,

$$Y=\frac{4\rho a_0^4}{3e^2}\left(\frac{2\pi}{T}\right)^2.$$

Avec $a_0=26\ \mathrm{mm}$, $e=1{,}4\ \mathrm{mm}$ et $\rho=3{,}0\times10^3\ \mathrm{kg\,m^{-3}}$, il vient

$$\boxed{Y\simeq8{,}7\times10^{10}\ \mathrm{Pa}}.$$

Le fond et la liaison au pied gênent l’ovalisation près de la base. L’amplitude varie alors avec la hauteur et la paroi doit aussi fléchir dans le sens longitudinal. Cette raideur supplémentaire tend à augmenter la fréquence à module et inertie comparables. En attribuant toute la raideur à la seule flexion circonférentielle, le modèle **tend donc à surestimer $Y$** si le raidissement par le fond domine les autres écarts géométriques.

## Bilan

La limite de stabilité correspond à la disparition du terme de rappel linéaire. Pour les aimants, le nombre critique croît comme $S^{1/3}$. Pour la lame, la longueur critique varie comme $(Ye^2/(\rho g))^{1/3}$. Dans le verre, c’est la variation de courbure autour du cercle naturel qui sélectionne les modes de flexion et permet de remonter de la période sonore au module de Young.
