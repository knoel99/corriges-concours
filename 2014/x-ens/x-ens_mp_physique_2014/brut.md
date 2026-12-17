# X-ENS MP — Physique 2014 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment déduire le mouvement d'un boîtier de mesures faites à l'intérieur de celui-ci ? Le problème **Centrale inertielle** étudie deux types d'accéléromètres, la lecture de très petits déplacements et la mesure d'une vitesse angulaire par interférométrie. Ses **41 questions** se répartissent en quatre parties indépendantes.

- **I, Q1 à Q11.** Le déplacement d'une masse suspendue à un ressort renseigne sur l'accélération du boîtier. L'amortissement règle la durée du régime transitoire.
- **II, Q12 à Q18.** Une mesure capacitive permet de lire ce déplacement, mais les électrodes exercent elles-mêmes une force sur la masse.
- **III, Q19 à Q28.** La tension d'une lame vibrante modifie sa fréquence propre. Un bilan d'énergie relie cette fréquence à la géométrie de la lame.
- **IV, Q29 à Q41.** Le décalage Doppler à la réflexion permet de calculer le déphasage de Sagnac dans un gyromètre à miroirs, puis à fibre optique.

L'épreuve dure **4 heures, sans calculatrice**. Les résultats numériques sont donnés à un chiffre significatif, avec $g=10\,\mathrm{m\,s^{-2}}$ et $c=3\times10^8\,\mathrm{m\,s^{-1}}$.

## I — Étude d'un accéléromètre pendulaire

### Q1

#### Solution

Modélisons le geste par $x(t)=A\cos(2\pi ft)$, avec une amplitude $A=0{,}2\,\mathrm m$, soit une course de 40 cm. La dérivée seconde a pour amplitude

$$\boxed{a_{\max}=4\pi^2Af^2}$$

| Geste choisi | Fréquence | Accélération maximale | En unités de pesanteur |
|---|---|---|---|
| Lent, un aller-retour en 5 s | $0{,}2\,\mathrm{Hz}$ | $0{,}3\,\mathrm{m\,s^{-2}}$ | $0{,}03g$ |
| Rapide, deux allers-retours par seconde | $2\,\mathrm{Hz}$ | $3\times10^1\,\mathrm{m\,s^{-2}}$ | $3g$ |

Ces deux amplitudes sont **détectables et dans la gamme** de mesure, entre le seuil de $0{,}01g$ et la pleine échelle de $5g$ en valeur absolue. Un geste plus brusque peut saturer la mesure. Les $10^4g$ indiquent la tenue aux chocs, très supérieure aux accélérations estimées.

### Q2

#### Solution

Soit $x_b$ l'abscisse du centre du boîtier. La masse a pour abscisse $x_b+X$ et pour accélération $a+\ddot X$. Le poids et la réaction du guidage n'ont pas de composante selon $Ox$. La projection du principe fondamental de la dynamique donne

$$m(a+\ddot X)=-kX-2m\gamma\dot X.$$

Avec $\omega_r^2=k/m$, il vient

$$\boxed{\ddot X+2\gamma\dot X+\omega_r^2X=-a(t).}$$

### Q3

#### Solution

Pour $t\geqslant0$, une solution particulière est $X_s=-a/\omega_r^2$. L'écart $X-X_s$ a pour équation caractéristique

$$(r+\gamma)^2=\gamma^2-\omega_r^2.$$

**Faible amortissement.** Pour $\gamma<\omega_r$, posons $\omega_d=\sqrt{\omega_r^2-\gamma^2}$. Les racines sont $-\gamma\pm i\omega_d$, d'où

$$\boxed{X(t)=X_s+e^{-\gamma t}\bigl(A\cos(\omega_dt)+B\sin(\omega_dt)\bigr).}$$

**Fort amortissement.** Pour $\gamma>\omega_r$, posons $\delta=\sqrt{\gamma^2-\omega_r^2}$. Les racines sont $-\gamma\pm\delta$, d'où

$$\boxed{X(t)=X_s+A'e^{-(\gamma-\delta)t}+B'e^{-(\gamma+\delta)t}.}$$

Les constantes sont fixées dans chaque cas par $X(0)=0$ et $\dot X(0)=0$.

### Q4

#### Solution

Dans le premier cas, les facteurs trigonométriques sont bornés et $\gamma>0$. Dans le second, $\delta<\gamma$, donc les deux exponentielles décroissent vers zéro. Ainsi, dans les deux cas,

$$\boxed{\lim_{t\to+\infty}X(t)=-\frac{a}{\omega_r^2}.}$$

La force du ressort fournit alors à la masse l'accélération du boîtier.

### Q5

#### Solution

Les deux courbes partent de zéro avec une tangente horizontale et $\ddot X(0^+)=-a$. Les tracés de $X(t)$ correspondent à $a>0$. La ligne discontinue repère l'asymptote $X_s=-a/\omega_r^2$, située sous l'origine. Pour $a<0$, on réfléchit les deux tracés par rapport à l'axe des temps.

**Faible amortissement.** La dérivée de l'équation de Q2 pour $t>0$ donne, avec les données initiales,

$$\dot X(t)=-\frac{a}{\omega_d}e^{-\gamma t}\sin(\omega_dt).$$

Le premier extremum est atteint à $t=\pi/\omega_d$. La masse dépasse sa position stationnaire puis **oscille autour d'elle avec une amplitude décroissante**.

```text
   X
   ^
 0 +**-------------------------------------------------------> t
   | **
   |  **
   |   *
   |    *
   |    *                 **
   |     *              *******
   |     *             **     **
   |      *           **       **            **********
Xs |- - - * - - - - -** - - - - *** - - - -***- - - - *****
   |       *        **            **     ***              **
   |       **      **              ******
   |        *      *
   |        **   **
   |         *****
   |
   |
```

**Fort amortissement.** Le même calcul donne

$$\dot X(t)=-\frac{a}{\delta}e^{-\gamma t}\sinh(\delta t).$$

La vitesse garde le signe de $-a$. L'approche est **monotone, sans dépassement**.

```text
   X
   ^
 0 +****-----------------------------------------------------> t
   |   ****
   |      ***
   |        ****
   |           ***
   |             ****
   |                *****
   |                    ******
   |                         *********
   |                                 *****************
Xs |- - - - - - - - - - - - - - - - - - - - - - - - -*******
   |
```

### Q6

#### Solution

On retient le temps caractéristique de décroissance de l'enveloppe ou du mode le plus lent. En régime faiblement amorti, l'enveloppe est proportionnelle à $e^{-\gamma t}$, donc

$$\boxed{\tau_{\mathrm{faible}}=\frac1\gamma.}$$

En régime fortement amorti, le mode en $e^{-(\gamma-\delta)t}$ est le plus lent. Son coefficient est non nul pour un échelon non nul, car un seul mode ne permettrait pas une vitesse initiale nulle. On obtient

$$\tau_{\mathrm{fort}}=\frac1{\gamma-\sqrt{\gamma^2-\omega_r^2}}.$$

En multipliant par l'expression conjuguée,

$$\boxed{\tau_{\mathrm{fort}}=\frac{\gamma+\sqrt{\gamma^2-\omega_r^2}}{\omega_r^2}.}$$

### Q7

#### Solution

En posant $r=\gamma/\omega_r$, on porte en ordonnée $w=\omega_r\tau$. Pour $r<1$, la branche $w=1/r$ décroît de l'infini à 1. Pour $r>1$, la branche $w=r+\sqrt{r^2-1}$ croît à partir de 1 avec une tangente verticale à droite. Son asymptote à l'infini est $w=2r$.

```text
  w
  ^  *                                             **
  |  *                                          ****
  |  *                                       ****
  |   *                                  ****
  |   *                               ****
  |   *                           *****
  |   **                       ****
  |    *                    ****
  |    **                ****
  |     **            ****
  |      ***       ****
  |        ****  ***
1 |- - - - - - - o
  |              |
0 +---------------------------------------------------> r
                 1
```

Au point de raccordement, la racine est double. Le transitoire est de la forme $(A+Bt)e^{-\omega_r t}$, avec la même échelle exponentielle que la limite des deux branches.

### Q8

#### Solution

Le minimum est au **régime critique**, pour $\gamma=\omega_r$. Il vaut, au sens du temps caractéristique de Q6,

$$\boxed{\tau_{\min}=\frac1{\omega_r}.}$$

### Q9

#### Solution

D'après la définition du sujet, $\gamma=\omega_r/Q$ avec $Q=5$. Le régime est faiblement amorti. Pour $\omega_r=2\pi\times 5\,500\,\mathrm{rad\,s^{-1}}$,

$$\tau=\frac{Q}{\omega_r}.$$

$$\boxed{\tau\simeq 1\times10^{-4}\,\mathrm s.}$$

Pour une accélération $a=+g$, le déplacement vaut

$$X_s=-\frac{g}{\omega_r^2}.$$

$$\boxed{X_s\simeq-8\,\mathrm{nm}.}$$

### Q10

#### Solution

La sensibilité statique en valeur absolue vaut

$$S_X=\left|\frac{\mathrm d X_s}{\mathrm d a}\right|.$$

La loi de Q4 donne $S_X=1/\omega_r^2$. Même en optimisant l'amortissement,

$$\boxed{\tau\geqslant\sqrt{S_X}.}$$

À masse fixée, assouplir le ressort augmente le déplacement pour une accélération donnée, mais diminue la pulsation propre. **Une sensibilité mécanique élevée impose donc un temps de réponse minimal plus long.**

### Q11

#### Solution

L'axe incliné est supposé de direction fixe. En projetant le bilan dynamique sur $\vec u$, on trouve

$$\ddot X+2\gamma\dot X+\omega_r^2X=(\vec g-\vec a)\cdot\vec u.$$

L'indication obtenue avec l'étalonnage horizontal est $a_{\mathrm{lu}}=-\omega_r^2X_s$, donc

$$\boxed{a_{\mathrm{lu}}=(\vec a-\vec g)\cdot\vec u.}$$

Une inclinaison au repos peut ainsi produire la même lecture qu'une accélération horizontale. En chute libre, l'indication est nulle.

## II — Détection électrostatique

### Q12

#### Solution

On oriente $\vec n$ de la première électrode fixe vers la mobile, dans le sens des $X$ croissants. On pose $U=V_{\mathrm{fixe}}-V_{\mathrm{mobile}}$ et $d=e+X$. L'invariance par translation parallèlement aux plans impose que le champ dépende seulement de l'abscisse normale $x$. Tout plan contenant la normale au point considéré est un plan de symétrie, donc $\vec E=E(x)\vec n$.

Dans l'entrefer vide de charges, un cylindre d'axe $\vec n$, de bases d'aire $S_0$ aux abscisses $x_1$ et $x_2$, a un flux latéral nul. Le théorème de Gauss donne

$$S_0\bigl(E(x_2)-E(x_1)\bigr)=0.$$

Le champ est uniforme. Puisque $U=\int_0^d E(x)\,\mathrm dx$, on obtient

$$\boxed{\vec E=\frac{U}{e+X}\,\vec n.}$$

### Q13

#### Solution

Soit $S$ l'aire en regard, supposée grande devant $d^2$ pour négliger les effets de bord. Une boîte de Gauss à cheval sur la face interne de l'électrode fixe donne $\sigma=\varepsilon_0 E$, le champ étant nul dans le métal. La charge de cette face est donc

$$q=\frac{\varepsilon_0 S U}{e+X}.$$

Le rapport $q/U$ donne la capacité. En notant $C$ sa valeur au centre,

$$\boxed{C=\frac{\varepsilon_0 S}{e}.}$$

$$\boxed{C_1=\frac{C}{1+X/e}.}$$

### Q14

#### Solution

Les faces portent des charges opposées, de densités $\sigma$ et $-\sigma$. Par symétrie et théorème de Gauss, une nappe plane seule crée de chaque côté un champ de module $|\sigma|/(2\varepsilon_0)$. Le champ dû à la seule électrode fixe au niveau de la mobile vaut donc $\vec E/2$. La charge mobile étant $-q$,

$$\vec F=-\frac{\varepsilon_0 S}{2}\left(\frac{U}{e+X}\right)^2\vec n.$$

En utilisant $\varepsilon_0 S=Ce$,

$$\boxed{\vec F=-\frac{CeU^2}{2(e+X)^2}\,\vec n.}$$

La force est **attractive** pour toute tension non nulle, quel que soit son signe.

### Q15

#### Solution

À $X=0$, le module de la force vaut

$$F_0=\frac{CU^2}{2e}.$$

Avec $C=10^{-13}\,\mathrm F$, $e=10^{-6}\,\mathrm m$ et $U=1\,\mathrm V$, on trouve

$$\boxed{F_0=5\times10^{-8}\,\mathrm N.}$$

La masse de $1\,\mathrm{\mu g}$ vaut $10^{-9}\,\mathrm{kg}$. La force inertielle à mesurer a pour module

$$mg=10^{-8}\,\mathrm N.$$

La lecture exerce donc au centre une force équivalente à **cinq fois le signal recherché**. Une détection à une seule électrode sous cette tension perturbe fortement la mesure. Il faudrait réduire la tension ou compenser cette force, qui dépend en outre de la position.

### Q16

#### Solution

Pour $|X|<e$, on a $C_1=Ce/(e+X)$ à gauche et $C_2=Ce/(e-X)$ à droite. Le voltmètre idéal ne prélève aucune charge. La neutralité de la mobile impose

$$C_1(V-V_s)+C_2(V+V_s)=0.$$

Il en résulte

$$V=V_s\frac{C_1-C_2}{C_1+C_2}.$$

La mise au même dénominateur donne la loi exacte

$$\boxed{V=-V_s\frac{X}{e}.}$$

### Q17

#### Solution

Les champs comptés dans le sens de $\vec n$ sont $(V_s-V)/(e+X)$ à gauche et $(V+V_s)/(e-X)$ à droite. D'après Q16, chacun vaut $V_s/e$. La pression électrique sur chaque face vaut ainsi $\varepsilon_0(V_s/e)^2/2$. Les aires sont égales et les actions opposées, d'où

$$\boxed{\vec F_{\mathrm{tot}}=\vec 0.}$$

La compensation est exacte **pour toute position entre les plaques** dans ce modèle.

### Q18

#### Solution

Avec une seule électrode fixe, $C_1$ varie comme l'inverse de l'entrefer et la force de lecture attire la masse. Le montage symétrique donne une **tension exactement proportionnelle au déplacement signé**, de pente $-V_s/e$, et **annule la résultante électrostatique** sur la masse neutre. Il permet de lire directement les petits déplacements sans introduire le biais mécanique de Q15.

## III — Accéléromètre vibrant

### Q19

#### Solution

La lame 1 est à gauche et la lame 2 à droite. Une tension positive correspond à une traction. Les forces des lames sur la masse, projetées sur $Ox$, sont donc $-T_1$ et $+T_2$. Dans le boîtier, l'équilibre relatif s'écrit

$$F_e-T_1+T_2=0.$$

En soustrayant les deux lois de pulsation, on élimine $\omega_0$ et l'on trouve

$$\boxed{\omega_1-\omega_2=\alpha F_e.}$$

Pour deux lames identiques sans précontrainte, les variations de longueur sont opposées. Dans le régime élastique linéaire, $T_1=F_e/2$ et $T_2=-F_e/2$.

### Q20

#### Solution

Pour une translation horizontale, $F_e=-ma_x$. La sensibilité en différence de pulsations par unité d'accélération a donc pour module $\alpha m$. **Une grande raideur axiale est compatible avec une lecture sensible en fréquence.** La masse peut suivre rapidement le boîtier sans qu'un grand déplacement soit nécessaire, ce qui atténue le compromis de Q10.

Le risque d'atteindre une butée mécanique diminue, ce qui élargit la plage de mesure possible. Celle-ci peut s'étendre jusqu'aux limites de résistance, de stabilité en compression ou de linéarité des lames. Le temps de suivi des fréquences par l'électronique limite aussi la rapidité effective.

### Q21

#### Solution

La lame étant homogène et de section uniforme, l'élément de longueur $\mathrm dx$ a pour masse $\mathrm dm=(M/L)\,\mathrm dx$. Sa vitesse transverse est

$$\partial_t y(x,t)=-\omega Y(x)\sin(\omega t).$$

L'intégration de $\tfrac12(\partial_t y)^2\,\mathrm dm$ donne

$$\boxed{E_c(t)=\frac{M\omega^2}{2L}\sin^2(\omega t)\int_0^L Y(x)^2\,\mathrm dx.}$$

### Q22

#### Solution

À temps fixé, l'élément déformé a pour longueur $\mathrm ds=\sqrt{1+(\partial_x y)^2}\,\mathrm dx$. Pour $|\partial_x y|\ll1$, le développement de la racine donne l'allongement $\delta(x)=\mathrm ds-\mathrm dx$ au premier ordre non nul,

$$\boxed{\delta(x)\simeq\frac12(\partial_x y)^2\,\mathrm dx.}$$

En intégrant sur la lame et en remplaçant $y$ par sa forme harmonique,

$$\boxed{\Delta(t)\simeq\frac12\cos^2(\omega t)\int_0^L Y'(x)^2\,\mathrm dx.}$$

### Q23

#### Solution

La tension $T$ est déjà présente lorsque la lame est droite. La variation d'énergie pour un allongement élémentaire $\mathrm d\Delta$ est $T\,\mathrm d\Delta$. On prend l'état rectiligne pour référence. L'énergie de tension vaut alors $T\Delta$, soit à l'ordre retenu

$$\boxed{E_{\mathrm{tension}}(t)=\frac{T}{2}\cos^2(\omega t)\int_0^L Y'(x)^2\,\mathrm dx.}$$

Elle est négative en compression, ce qui diminue l'effet de rappel.

### Q24

#### Solution

On repère une tranche par sa distance algébrique $u$ au plan central. Les arcs des deux fibres ont le même angle $\mathrm d\theta$ et leurs rayons diffèrent de $|u|$. La variation de longueur due à la seule courbure a donc pour module $|u\,\mathrm d\theta|$. Avec la raideur $Eb\,\mathrm du/\mathrm dx$, la somme des énergies élastiques vaut

$$\mathrm dE_{\mathrm{courbure}}=\frac{Eb(\mathrm d\theta)^2}{2\,\mathrm dx}\int_{-h/2}^{h/2}u^2\,\mathrm du.$$

L'intégrale vaut $h^3/12$, d'où

$$\boxed{\mathrm dE_{\mathrm{courbure}}=\frac{Ebh^3}{24}\frac{(\mathrm d\theta)^2}{\mathrm dx}.}$$

### Q25

#### Solution

L'angle de la tangente avec l'horizontale vérifie $\tan\theta=\partial_x y$. Aux petites pentes, la rotation relative des sections voisines est donc, au signe d'orientation près,

$$\mathrm d\theta\simeq\partial_x^2y\,\mathrm dx.$$

En reportant dans Q24 et en sommant sur $x$, on obtient

$$\boxed{E_{\mathrm{courbure}}(t)=\frac B2\int_0^L\bigl(\partial_x^2y(x,t)\bigr)^2\,\mathrm dx.}$$

La rigidité de flexion vaut

$$\boxed{B=\frac{Ebh^3}{12}.}$$

### Q26

#### Solution

Posons, pour alléger l'écriture,

$$J_0=\int_0^L Y^2\,\mathrm dx,$$

$$J_1=\int_0^L (Y')^2\,\mathrm dx,$$

$$J_2=\int_0^L (Y'')^2\,\mathrm dx.$$

À $t=0$, la lame est immobile et son énergie potentielle est $(BJ_2+TJ_1)/2$. Un quart de période plus tard, elle est droite et son énergie cinétique est $M\omega^2J_0/(2L)$. La conservation de l'énergie du mode libre impose

$$\frac ML\omega^2J_0=BJ_2+TJ_1.$$

Pour un profil modal tenu fixe, à un facteur d'amplitude près, il vient

$$\boxed{\omega^2=\omega_0^2+\beta T.}$$

$$\boxed{\omega_0=\sqrt{\frac{BLJ_2}{MJ_0}}.}$$

$$\boxed{\beta=\frac{LJ_1}{MJ_0}.}$$

Si la charge modifie sensiblement la forme du mode, les rapports d'intégrales dépendent eux-mêmes de $T$. On néglige cette variation dans le modèle retenu. Il faut rester sur la branche stable, avec $BJ_2+TJ_1>0$. Pour $|\beta T|\ll\omega_0^2$, le développement de la racine donne la relation (1) au premier ordre,

$$\boxed{\omega\simeq\omega_0+\alpha T.}$$

$$\boxed{\alpha=\frac{\beta}{2\omega_0}.}$$

### Q27

#### Solution

Avec $q=2\pi/L$, le profil $Y=Y_0(1-\cos qx)$ et sa pente s'annulent aux deux extrémités. Les dérivées sont $Y'=qY_0\sin qx$ et $Y''=q^2Y_0\cos qx$. Sur $[0,L]$, le cosinus est de moyenne nulle et les carrés du sinus et du cosinus ont pour moyenne $1/2$. On trouve

$$J_0=\frac32LY_0^2,$$

$$J_1=\frac12Lq^2Y_0^2,$$

$$J_2=\frac12Lq^4Y_0^2.$$

Dans l'approximation du profil proposé, Q26 donne après simplification de l'amplitude

$$\boxed{\omega_0=4\pi^2\sqrt{\frac{B}{3ML^3}}.}$$

Le coefficient de $T$ dans $\omega^2$ est $\beta=4\pi^2/(3ML)$. On en déduit

$$\boxed{\alpha=\frac12\sqrt{\frac{L}{3MB}}.}$$

### Q28

#### Solution

On a $M=10^{-8}\,\mathrm{kg}$ et $L=2\times10^{-3}\,\mathrm m$. Avec $b=30\,\mathrm{\mu m}$ et $h=60\,\mathrm{\mu m}$, Q25 redonne la rigidité fournie $B=5{,}4\times10^{-8}\,\mathrm{N\,m^2}$. La fréquence fondamentale à vide est

$$f_0=2\pi\sqrt{\frac{B}{3ML^3}}.$$

$$\boxed{f_0\simeq9\times10^4\,\mathrm{Hz}.}$$

La formule de Q27 pour la sensibilité en pulsation donne

$$\boxed{\alpha\simeq6\times10^5\,\mathrm{rad\,s^{-1}\,N^{-1}}.}$$

La masse d'épreuve est $m=10^{-5}\,\mathrm{kg}$. Pour la lame du VIA soumise à tout l'effort de traction, $T=mg$ vaut $10^{-4}\,\mathrm N$. La variation de fréquence est

$$\Delta f\simeq\frac{\alpha mg}{2\pi}.$$

$$\boxed{\Delta f\simeq+9\,\mathrm{Hz}.}$$

Le signe s'inverse en compression. Le rapport $|\beta T|/\omega_0^2$ est de l'ordre de $2\times10^{-4}$, ce qui justifie la linéarisation. Dans le montage à **deux** lames identiques de Q19, chacune subirait la moitié de l'effort en valeur absolue. Les décalages individuels seraient alors environ $+4\,\mathrm{Hz}$ et $-4\,\mathrm{Hz}$, pour un écart de $9\,\mathrm{Hz}$ calculé avant arrondi.

## IV — Gyromètre laser

### Q29

#### Solution

Comme sur la figure 6, on oriente la normale $\vec n$ du miroir vers le faisceau incident et on note $v_\perp=\vec v\cdot\vec n$, positif quand le miroir s'approche. À $t_1=0$, le point $A_2$ est à la distance normale $d\cos\theta$ du miroir. Sa vitesse normale est $-c\cos\theta$. La rencontre a lieu lorsque

$$d\cos\theta-ct_2\cos\theta=v_\perp t_2.$$

Ainsi,

$$\boxed{t_2=\frac{d\cos\theta}{c\cos\theta+v_\perp}.}$$

### Q30

#### Solution

Notons $H_1$ et $H_2$ les points d'impact. Dans la base de la figure 6, normale vers la droite et tangente vers le haut, la direction du rayon incident remonté vers la source est $\vec p=(\cos\theta,\sin\theta)$. La direction réfléchie est $\vec u_r=(\cos\theta,-\sin\theta)$ dans l'approximation de l'énoncé.

À $t_2$, le premier point a parcouru $ct_2$ à partir de $H_1$ selon $\vec u_r$. Le second est en $H_2$, avec

$$\overrightarrow{H_1H_2}=(d-ct_2)\vec p.$$

La distance entre les fronts est la projection de $\overrightarrow{A_2A_1}$ sur $\vec u_r$. Comme $\vec p\cdot\vec u_r=\cos(2\theta)$,

$$d'=ct_2-(d-ct_2)\cos(2\theta).$$

En utilisant $(d-ct_2)\cos\theta=v_\perp t_2$ et l'identité $1+\cos(2\theta)=2\cos^2\theta$, il vient

$$d'=d-2v_\perp t_2\cos\theta.$$

Après substitution de Q29,

$$\boxed{d'=d\left(1-\frac{2v_\perp\cos^2\theta}{c\cos\theta+v_\perp}\right).}$$

### Q31

#### Solution

Deux fronts de même phase séparés d'une longueur d'onde subissent la même phase de réflexion dans les conditions du problème. En prenant $d=\lambda$ dans Q30, on obtient

$$\boxed{\lambda'=\lambda\left(1-\frac{2v_\perp\cos^2\theta}{c\cos\theta+v_\perp}\right).}$$

Un miroir qui s'approche raccourcit la longueur d'onde.

### Q32

#### Solution

À angle fixé, hors incidence rasante, le numérateur de la correction est déjà du premier ordre en $v_\perp/c$. On peut donc y remplacer le dénominateur par $c\cos\theta$ à cet ordre. Il vient

$$\frac{\lambda'}{\lambda}\simeq1-\frac{2v_\perp\cos\theta}{c}.$$

Puisque $\omega'/\omega_\ell=\lambda/\lambda'$, le développement de l'inverse donne

$$\boxed{\omega'\simeq\omega_\ell\left(1+\frac{2v_\perp\cos\theta}{c}\right).}$$

### Q33

#### Solution

Il s'agit de l'**effet Doppler**, ici en réflexion. On l'entend lorsqu'une sirène paraît plus aiguë à l'approche du véhicule et plus grave après son passage. En **échographie Doppler**, le décalage de fréquence des ultrasons rétrodiffusés par les globules rouges renseigne sur la composante de leur vitesse suivant le faisceau.

### Q34

#### Solution

On note $S$ la séparatrice, au sommet inférieur droit du carré. On la suppose idéale, réciproque et sans pertes. Les deux faisceaux ont la même polarisation. Les deux parcours jusqu'au détecteur sont

| Sens | Départ de $S$ | Ordre des miroirs | Retour sur $S$ vers le détecteur |
|---|---|---|---|
| Trigonométrique | Réflexion | $M_3,M_2,M_1$ | Réflexion sur l'autre face |
| Antitrigonométrique | Transmission | $M_1,M_2,M_3$ | Transmission |

Chacune des contributions isolées à un port de sortie a l'intensité $I_0/4$. **Vers le laser**, chaque trajet comporte une transmission et une réflexion sur la même face de $S$. Les deux trajets ont la même longueur et comportent les mêmes trois réflexions sur les miroirs. Les amplitudes de retour s'ajoutent donc en phase, donnant une intensité $4(I_0/4)$, soit $I_0$.

Par conservation de l'énergie, **le port du photodétecteur est sombre au repos**,

$$\boxed{I_{\mathrm{det}}(0)=0.}$$

### Q35

#### Solution

Pour tout sommet $P$, la vitesse est $\vec v_P=\Omega\vec e_z\times\overrightarrow{OP}$. Les trois miroirs ont une normale radiale et se déplacent donc dans leur plan au point d'incidence. Sur la figure 7, la séparatrice est orientée selon la droite $(OS)$. Sa vitesse est normale à sa surface,

$$\vec v_S=\frac{\Omega a}{2}(\vec e_x+\vec e_y).$$

**Seules les réflexions sur la séparatrice** produisent un décalage Doppler au premier ordre. Une transmission dans la même direction à travers la lame idéale ne change pas la pulsation.

### Q36

#### Solution

Le faisceau incident arrive de la droite selon $-\vec e_x$. L'onde transmise part vers $M_1$ dans le sens antitrigonométrique. L'onde réfléchie part vers $M_3$ dans le sens trigonométrique. Pour celle-ci, la normale dirigée vers l'incident est $(\vec e_x+\vec e_y)/\sqrt2$. Ainsi $v_\perp=\Omega a/\sqrt2$ et $\theta=\pi/4$.

Le facteur $2v_\perp\cos\theta/c$ vaut $\Omega a/c$. Les miroirs ne changeant plus la pulsation, on a sur tout le tour, au premier ordre,

$$\boxed{\omega_t\simeq\omega_L\left(1+\frac{\Omega a}{c}\right).}$$

$$\boxed{\omega_a=\omega_L.}$$

### Q37

#### Solution

On compte positivement le retard de propagation, avec une onde écrite $\cos(\omega t-\varphi)$. La propagation sur une longueur $\ell$ apporte $\omega\ell/c$. Pour le trajet carré de longueur $4a$, à la phase commune des trois miroirs près, Q36 donne

$$\boxed{\varphi_t\simeq\frac{4a\omega_L}{c}\left(1+\frac{\Omega a}{c}\right).}$$

$$\boxed{\varphi_a=\frac{4a\omega_L}{c}.}$$

La différence $\Delta\varphi=\varphi_t-\varphi_a$ vaut donc

$$\Delta\varphi\simeq\frac{4a^2\Omega\omega_L}{c^2}.$$

Comme cette différence est déjà du premier ordre en vitesse, on peut y utiliser $\omega_L\simeq2\pi c/\lambda$ à l'ordre zéro. Ainsi,

$$\boxed{\Delta\varphi\simeq\frac{8\pi a^2\Omega}{\lambda c}.}$$

### Q38

#### Solution

L'onde antitrigonométrique arrive de $M_3$ et traverse $S$ sans décalage. L'onde trigonométrique arrive de $M_1$ selon $+\vec e_x$ et se réfléchit sur l'autre face. La vitesse normale signée est alors $-\Omega a/\sqrt2$. En posant $\epsilon=\Omega a/c$, la pulsation de cette onde vers le détecteur est

$$\omega_{t,\mathrm{sortie}}\simeq\omega_L(1+\epsilon)(1-\epsilon).$$

Au premier ordre, **les deux ondes sortent à la pulsation $\omega_L$**. Leur différence de phase est donc constante. La séparatrice apporte l'opposition de phase au repos établie en Q34. Pour des intensités individuelles $I_0/4$, la formule des interférences donne

$$I_{\mathrm{det}}=\frac{I_0}{2}\bigl(1-\cos\Delta\varphi\bigr).$$

Avec le déphasage de Q37,

$$\boxed{I_{\mathrm{det}}\simeq I_0\sin^2\left(\frac{4\pi a^2\Omega}{\lambda c}\right).}$$

### Q39

#### Solution

Soit $\vec V$ la vitesse de translation commune, supposée constante pendant un tour. Pour une réflexion de direction incidente $\vec u_i$ et de direction finale $\vec u_f$, la loi de Descartes donne $\vec u_f-\vec u_i=2\cos\theta\,\vec n$, avec la normale dirigée vers l'incident. D'après Q32, au premier ordre,

$$\frac{\delta\omega}{\omega_L}\simeq\frac{\vec V\cdot(\vec u_f-\vec u_i)}{c}.$$

Cette écriture donne aussi zéro en transmission directe. Les différences de directions successives se télescopent. Depuis la direction initiale $\vec u_0=-\vec e_x$, la pulsation sur un côté de direction $\vec u$ vaut donc

$$\omega(\vec u)\simeq\omega_L\left[1+\frac{\vec V\cdot(\vec u-\vec u_0)}{c}\right].$$

Chaque onde parcourt une fois chacune des quatre directions $\pm\vec e_x$ et $\pm\vec e_y$ sur la même longueur $a$. La somme des quatre phases est identique dans les deux sens. La direction finale vers le détecteur est commune, donc la pulsation finale l'est aussi. On retrouve **la sortie sombre de Q34**, avec $I_{\mathrm{det}}=0$.

### Q40

#### Solution

La formule de Q37 fait intervenir l'aire orientée $a^2$ de la boucle. Pour une spire circulaire de rayon $R$ normale à l'axe, on remplace cette aire par $\pi R^2$. Les déphasages de $N$ spires de même orientation s'ajoutent. La loi de Sagnac adaptée à la bobine est

$$\Delta\varphi\simeq\frac{8\pi\Omega N\pi R^2}{\lambda c}.$$

Pour une longueur enroulée $\ell=2\pi RN$, cela donne

$$\boxed{\Delta\varphi\simeq\frac{4\pi\Omega R\ell}{\lambda c}.}$$

La fibre multiplie par $N$ **la sensibilité du déphasage à la rotation** par rapport à une seule spire de même rayon, tout en gardant un faible encombrement. C'est l'aire cumulée qui compte. Des spires parcourues avec des orientations opposées se compenseraient.

### Q41

#### Solution

On prend $\ell=10^3\,\mathrm m$, $R=10^{-1}\,\mathrm m$ et $\lambda=8\times10^{-7}\,\mathrm m$. Pour $\Omega=1\,\mathrm{rad\,s^{-1}}$, Q40 donne

$$\Delta\varphi\simeq\frac{4\pi\times10^{-1}\times10^3}{(8\times10^{-7})(3\times10^8)}\,\mathrm{rad}.$$

Il vient, dans la convention de retard positif de Q37,

$$\boxed{\varphi_t-\varphi_a\simeq5\,\mathrm{rad}.}$$

## Bilan

L'accéléromètre pendulaire mesure la projection de $\vec a-\vec g$ sur son axe. Pour $1g$, le déplacement n'est que de **8 nm** en valeur absolue. Deux électrodes fixes permettent de le lire sans force électrostatique résultante sur la masse neutre. Une masse d'épreuve de 10 mg soumise à cette même accélération décale la fréquence de la lame du VIA d'environ **9 Hz** lorsqu'elle lui transmet tout l'effort.

Le gyromètre mesure une rotation grâce à la différence de phase entre deux parcours inverses. La translation uniforme n'introduit aucun déphasage différentiel. L'enroulement de la fibre cumule les aires des spires et conduit ici à un retard relatif d'environ **5 rad**.
