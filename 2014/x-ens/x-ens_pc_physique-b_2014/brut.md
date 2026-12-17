# X-ENS PC — Physique B 2014 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures, sans calculatrice, étudie les sons des instruments à corde et à lame. Les applications numériques sont données à un chiffre significatif. Les 40 questions partent des vibrations d’une corde souple, établissent l’équation d’un élément résistant à la flexion, puis l’appliquent au xylophone, à la lame encastrée et à la corde de piano.

## Partie I — Préliminaires : vibration d’une corde souple

### Q1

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

### Q3

#### Solution

$$\boxed{\nu_1=\frac{1}{2L}\sqrt{\frac{N}{\mu}}}$$

La fréquence fondamentale augmente si l’on raccourcit le brin vibrant, si l’on augmente la tension ou si l’on diminue la masse linéique, les autres paramètres étant maintenus.

### Q4

#### Solution

On tend une corde sur un manche fretté, entre un sillet en $x=0$ et un chevalet en $x=L_0$. On accorde la corde à vide au la₃. Chaque frette fixe alors une extrémité du brin vibrant et la distance au chevalet en détermine la longueur, à tension et masse linéique pratiquement constantes. Après $j$ demi-tons, la fréquence visée est $(440\,\mathrm{Hz})\,2^{j/12}$. La frette doit se trouver en

$$\boxed{x_j=L_0\bigl(1-2^{-j/12}\bigr)}$$

La corde à vide et les douze frettes donnent les treize hauteurs, bornes comprises. La douzième frette divise la longueur vibrante par deux et produit le la₄.

## Partie II — Équation générale

### Q5

#### Solution

Puisque $X=0$, la pente de la fibre moyenne dans le plan $(xOy)$ est $\partial_xY=\tan\alpha$. À l’ordre linéaire en $\alpha$,

$$\boxed{\alpha\simeq\partial_xY}$$

### Q6

#### Solution

Une lame droite peut être inclinée rigidement. Pour la configuration $Y=ax+b$, la pente vaut $a$ et la courbure est nulle. Le moment doit être nul puisque la lame reste rectiligne. Seule la loi proportionnelle à la dérivée seconde satisfait ce test.

$$\boxed{M=\gamma\,\partial_x^2Y}$$

$M$ s’exprime en $\mathrm{N\,m}$ et $\partial_x^2Y$ en $\mathrm{m^{-1}}$. La rigidité $\gamma$ s’exprime donc en $\mathrm{N\,m^2}$. Pour une lame homogène élastique, $\gamma=E I_z$. Elle dépend du module d’Young $E$ et de la géométrie de la section par son moment quadratique $I_z=\int_S y^2\,\mathrm dS$ autour de l’axe neutre parallèle à $Oz$.

### Q7

#### Solution

Au bord droit, la résultante et le moment ont les signes de la convention du sujet. Au bord gauche, ils ont les signes opposés par action et réaction. Autour du centre du tronçon, les forces tangentielles à la fibre ont un bras de levier nul au premier ordre en $\mathrm dx$. Les deux efforts tranchants donnent des moments de même sens algébrique, car les bras ont eux aussi des sens opposés. Le moment dynamique étant négligé, le bilan au premier ordre en $\mathrm dx$ donne

$$0=M(x+\mathrm dx,t)-M(x,t)+\frac{\mathrm dx}{2}\bigl[T(x+\mathrm dx,t)+T(x,t)\bigr]$$

Il en résulte $T=-\partial_xM$. Avec la loi de flexion,

$$\boxed{T=-\gamma\,\partial_x^3Y}$$

### Q8

#### Solution

La résultante communiquée par la partie droite à la partie gauche a pour composante verticale $N\sin\alpha+T\cos\alpha$. Au premier ordre en pente, elle vaut $N\partial_xY+T$. La projection longitudinale du principe fondamental impose une tension uniforme en $x$ à cet ordre, car $X=0$ et $T\sin\alpha$ est d’ordre supérieur. On prend la tension imposée constante dans le temps. La projection transversale du bilan, divisée par $\mathrm dx$, donne

$$\mu\,\partial_t^2Y=\partial_x(N\partial_xY+T)$$

En introduisant $c^2=N/\mu$ et $A=\gamma/\mu$, on obtient

$$\boxed{\partial_t^2Y-c^2\partial_x^2Y+A\partial_x^4Y=0}$$

La corde de Melde se retrouve avec $\gamma=0$, donc avec une équation d’ordre deux en espace. La tension reste non nulle.

### Q9

#### Solution

L’équation est d’ordre quatre en espace. **Il faut quatre conditions aux limites indépendantes, généralement deux par extrémité.** Elles peuvent imposer une grandeur géométrique, le déplacement $Y$ ou la pente $\partial_xY$, ou une grandeur mécanique, le moment $M$ ou la force transversale totale $N\partial_xY+T$. Sans tension, cette dernière se réduit à l’effort tranchant $T$. Les conditions initiales sur $Y$ et $\partial_tY$ complètent le problème d’évolution.

## Partie III — Instruments à lame vibrante

## III.A — Solutions harmoniques

### Q10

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

### Q11

#### Solution

**Chaque appui impose un déplacement vertical nul et un moment fléchissant nul.** Le déplacement est bloqué tant que le contact subsiste. L’appui simple exerce une réaction ponctuelle passant par l’extrémité. Il n’impose aucun couple et laisse la rotation libre.

### Q12

#### Solution

D’après Q6, les conditions aux extrémités portent sur $f$ et $f''$. En $0$, elles donnent $B_2+B_4=0$ puis $-B_2+B_4=0$, donc les termes en cosinus et cosinus hyperbolique disparaissent. En $L$, en combinant les conditions $f(L)=0$ et $f''(L)=0$, on obtient séparément

$$B_1\sin(KL)=0$$

$$B_3\sinh(KL)=0$$

Comme $KL>0$, le sinus hyperbolique est non nul et $B_3$ s’annule. Une solution non triviale impose alors $KL=n\pi$.

$$\boxed{K_n=nK_1}$$

$$\boxed{K_1=\frac{\pi}{L}}$$

$$\boxed{f_n(x)=C_n\sin\left(\frac{n\pi x}{L}\right)}$$

Ici $n$ est un entier strictement positif et $C_n$ une amplitude complexe.

### Q13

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

#### Solution

D’après Q10, $\omega_n=\sqrt{A}K_n^2$. On en déduit

$$\boxed{\omega_n=n^2\omega_1}$$

$$\boxed{\omega_1=\frac{\pi^2\sqrt A}{L^2}}$$

**Oui, la vibration libre idéale admet une série de Fourier temporelle.** À $x$ fixé, chaque pulsation est un multiple entier de $\omega_1$, si bien que la somme modale admet la période $2\pi/\omega_1$. Sa période minimale peut être un diviseur de cette période. Dans la série de Fourier de pulsation de base $\omega_1$, seuls les rangs carrés peuvent avoir des coefficients non nuls.

### Q15

#### Solution

À fondamentale commune, les pulsations de la corde souple sont dans les rapports $1,2,3,4,\ldots$. Celles de la lame sur appuis simples sont dans les rapports $1,4,9,16,\ldots$. **Le mode à l’octave supérieure est absent de la lame idéale**, puisque $2$ n’est pas un carré parfait. Son deuxième mode se situe à deux octaves du fondamental. Une corde parfaitement souple possède un mode à la première octave.

## III.B.b — Applications

### Q16

#### Solution

On suppose les lames de même rigidité par unité de masse linéique $A$. Pour des sections rectangulaires de même épaisseur $h$ selon $Oy$ et de largeurs quelconques, on a $A=Eh^2/(12\rho)$. Le bois et l’épaisseur étant supposés identiques, la fréquence fondamentale varie comme $L^{-2}$. Le la₂ est une octave au-dessous du la₃ et le la₄ une octave au-dessus.

$$L_{\mathrm{la}_2}=\sqrt 2\,L_{\mathrm{la}_3}$$

$$\boxed{L_{\mathrm{la}_2}\simeq 5\times10^1\,\mathrm{cm}}$$

$$L_{\mathrm{la}_4}=\frac{L_{\mathrm{la}_3}}{\sqrt 2}$$

$$\boxed{L_{\mathrm{la}_4}\simeq 2\times10^1\,\mathrm{cm}}$$

## III.B.c — Étude statique

### Q17

#### Solution

Pour la lame entière, le bilan des forces verticales donne $R_A+R_B=F$. Le bilan des moments en $A$ donne $R_BL=FL/2$. Il vient

$$\boxed{R_A=\frac{F}{2}}$$

$$\boxed{R_B=\frac{F}{2}}$$

Les réactions d’appuis placés sous la lame sont compatibles avec le contact pour $F\geqslant 0$.

### Q18

#### Solution

Pour $0<x<L/2$, isolons $[0,x]$. Au premier ordre, la section coupée reçoit $T\vec{e}_y$ et le couple $M\vec{e}_z$. L’équilibre vertical donne $R_A+T=0$ et celui des moments en $P(x)$ donne $M-xR_A=0$. Ainsi,

$$\boxed{T(x)=-\frac{F}{2}}$$

$$\boxed{M(x)=\frac{Fx}{2}}$$

Pour $L/2<x<L$, isolons $[x,L]$. L’action sur la portion droite étant opposée à celle définie dans l’énoncé, le bilan vertical donne $R_B-T=0$ et celui des moments en $P(x)$ donne $(L-x)R_B-M=0$. On obtient

$$\boxed{T(x)=\frac{F}{2}}$$

$$\boxed{M(x)=\frac{F(L-x)}{2}}$$

### Q19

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

#### Solution

**Aux appuis**, le déplacement et le moment sont nuls.

$$Y(0)=0$$

$$Y(L)=0$$

$$Y''(0)=0$$

$$Y''(L)=0$$

**Sous la charge**, la fibre et sa tangente sont continues. En l’absence de couple ponctuel, le moment est continu, donc $Y''$ l’est aussi. Le saut de l’effort tranchant fournit la dernière condition de raccordement.

$$\boxed{Y'''((L/2)^+)-Y'''((L/2)^-)=-\frac{F}{\gamma}}$$

Par symétrie par rapport à $x=L/2$, la pente y est nulle.

### Q21

#### Solution

Sur la moitié gauche, $\gamma Y''=Fx/2$. Deux intégrations avec $Y(0)=0$ et $Y'(L/2)=0$ donnent

$$Y(x)=\frac{F}{48\gamma}x(4x^2-3L^2)$$

Le profil sur l’autre moitié s’obtient par réflexion. Au milieu,

$$Y(L/2)=-\frac{FL^3}{48\gamma}$$

$$\boxed{Y_M=\frac{|F|L^3}{48\gamma}}$$

## III.B.d — Aspect énergétique

### Q22

#### Solution

Soit $q(t)$ le déplacement du milieu et $\phi(x)$ la forme de la déformée normalisée à $1$ au milieu. La vitesse locale vaut $\dot q\,\phi(x)$, d’où l’énergie cinétique répartie

$$E_c=\frac{1}{2}\dot q^{\,2}\int_0^L\mu\,\phi(x)^2\,\mathrm dx$$

On a $|\phi|<1$ en dehors du milieu, avec une vitesse nulle aux appuis. La masse qui reproduit cette énergie avec la vitesse du milieu est donc **inférieure à $m$**. Avec la forme sinusoïdale de Q12, l’intégrale vaut $m/2$, proche de la masse adoptée.

### Q23

#### Solution

Pour le ressort équivalent, $Y_M=|F|/k_1$. En comparant avec Q21, on trouve

$$\boxed{k_1=\frac{48\gamma}{L^3}}$$

Le mouvement libre a pour pulsation

$$\boxed{\omega_1=\sqrt{\frac{k_1}{m_1}}}$$

En insérant $m_1=48m/\pi^4$ et $m=\mu L$, on retrouve la pulsation modale de Q14.

$$\omega_1=\frac{\pi^2}{L^2}\sqrt{\frac{\gamma}{\mu}}$$

### Q24

#### Solution

Au cours du cycle, l’énergie se répartit entre l’énergie cinétique de la masse équivalente et l’énergie élastique du ressort. À une élongation maximale, la vitesse s’annule et l’énergie mécanique est entièrement élastique.

$$\boxed{U=\frac12 k_1 Y_M^2}$$

$$U=\frac12 m_1\omega_1^2Y_M^2$$

### Q25

#### Solution

Pour une distance $d$ et un niveau $\mathcal L$ exprimé en décibels, l’intensité et la puissance acoustiques sont

$$I=I_{\mathrm{ref}}10^{\mathcal L/10}$$

$$P=4\pi d^2 I$$

À $60\,\mathrm{dB}$, on trouve $I=10^{-6}\,\mathrm{W\,m^{-2}}$. Si $\tau$ désigne la durée caractéristique de l’émission, $P\tau$ donne l’ordre de grandeur de l’énergie initiale rayonnée par la lame.

$$U_0\sim 4\pi d^2 I_{\mathrm{ref}}10^{\mathcal L/10}\tau$$

$$U_0\sim 3\times10^{-4}\,\mathrm J$$

L’amplitude initiale se déduit de Q24 avec $\omega_1=2\pi\nu_1$ et la masse dynamique donnée.

$$\boxed{Y_M=\frac{\pi}{4\sqrt{6}\,\nu_1}\sqrt{\frac{U_0}{m}}}$$

### Q26

#### Solution

Avec $m=260\,\mathrm g$, $\nu_1=440\,\mathrm{Hz}$ et l’estimation de Q25 prise avant arrondi, on obtient **une amplitude de l’ordre de quelques dizaines de micromètres**.

$$\boxed{Y_M\sim 3\times10^{-5}\,\mathrm m}$$

### Q27

#### Solution

Le facteur de qualité est le rapport de l’énergie stockée à l’énergie dissipée sur un cycle, multiplié par $2\pi$. Pour un amortissement faible, la perte par cycle est approximativement $P/\nu_1$.

$$Q\simeq \frac{2\pi\nu_1 U_0}{P}$$

Avec $U_0/P\sim1\,\mathrm s$, il vient

$$\boxed{Q\sim 3\times10^3}$$

Cette valeur dépasse celle d’un circuit RLC série passif ordinaire. Par exemple, pour $L=10\,\mathrm{mH}$, $C=1\,\mu\mathrm F$ et $R=10\,\Omega$, la formule $Q=\sqrt{L/C}/R$ donne un facteur de l’ordre de $10$.

### Q28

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

## III.C — Lame encastrée : boîte à musique, clarinette, ou saxophone

## III.C.a — Détermination des modes d’oscillation libres de la lame

### Q29

#### Solution

En $x=0$, l’encastrement bloque la translation transversale et la rotation. Il impose donc $Y(0,t)=0$ et $\partial_xY(0,t)=0$. En $x=L$, aucune force ni aucun couple n’est exercé sur l’extrémité. Les conditions $M(L,t)=0$ et $T(L,t)=0$ donnent $\partial_x^2Y(L,t)=0$ et $\partial_x^3Y(L,t)=0$ par les lois de Q6 et Q7.

### Q30

#### Solution

Posons $z=KL$. Lorsque $z$ est grand, $1/\cosh z$ est de l’ordre de $e^{-z}$. Les solutions se placent donc au voisinage des zéros de $\cos z$. Au voisinage de chacun de ces zéros, la pente de $\cos z$ tend en valeur absolue vers $1$, tandis que celle de $1/\cosh z$ tend vers zéro. Il y a ainsi une racine près de chaque zéro à grand rang. En les indexant par le zéro voisin,

$$\boxed{K_nL=\left(n-\tfrac12\right)\pi+O\bigl(e^{-(n-1/2)\pi}\bigr)}$$

En particulier, $K_nL$ est légèrement décalé du côté où le cosinus est négatif.

### Q31

#### Solution

Comme $\omega_n=\sqrt A\,K_n^2$, les rapports de pulsations sont ceux de l’équation (11). Le deuxième mode est situé vers $6{,}250\,\omega_1$, entre deux harmoniques consécutifs de $\omega_1$. **Les modes de la lame encastrée ne forment donc pas un spectre harmonique de fondamentale $\omega_1$.**

Il n’existe pas non plus de pulsation commune plus basse dont tous les modes seraient des multiples entiers. D’après Q30, $z_n^2$ diffère de $\pi^2(n-\tfrac12)^2$ d’un écart non nul qui tend vers zéro. Si tous les $z_n^2$ étaient multiples entiers d’un même pas positif, leurs différences secondes convergeraient dans cet ensemble discret, donc seraient finalement constantes. Leur limite vaut $2\pi^2$. L’écart au polynôme quadratique aurait alors une différence seconde nulle à partir d’un certain rang. Cet écart serait affine à partir de ce rang, et sa limite nulle le rendrait identiquement nul, ce qui contredit $\cos z_n=-1/\cosh z_n$. Le spectre complet ne fournit donc aucune période commune à toutes les superpositions.

## Partie IV — Un piano joue plus ou moins juste …

## IV.A — Anharmonicité d’une corde réelle

### Q32

#### Solution

La dérivation temporelle seconde du facteur harmonique multiplie celui-ci par $-\omega^2$. L’équation devient $Af^{(4)}-c^2f''-\omega^2f=0$. Avec $D=A/c^2$ et $k=\omega/c$,

$$\boxed{Df^{(4)}-f''-k^2 f=0}$$

### Q33

#### Solution

L’essai $f=e^{sx}$ donne $Ds^4-s^2-k^2=0$. Pour $D>0$ et $k>0$, les deux valeurs de $s^2$ sont

$$u_+=\frac{1+\sqrt{1+4Dk^2}}{2D}$$

$$u_-=\frac{1-\sqrt{1+4Dk^2}}{2D}$$

Comme $u_+>0$ et $u_-<0$, les racines de l’équation caractéristique sont $\pm K_R$ et $\pm iK_I$. Par conséquent,

$$\boxed{K_R=\sqrt{\frac{1+\sqrt{1+4Dk^2}}{2D}}}$$

$$\boxed{K_I=\sqrt{\frac{\sqrt{1+4Dk^2}-1}{2D}}}$$

Les exponentielles de racines réelles donnent le sinus et le cosinus hyperboliques. Les deux racines imaginaires donnent le sinus et le cosinus ordinaires, ce qui restitue la forme (14).

### Q34

#### Solution

On peut employer **deux pivots idéaux d’axes parallèles à $Oz$**, solidaires du bâti, centrés sur les extrémités de la fibre moyenne. À chaque extrémité, la corde est solidaire de la partie mobile du pivot.

```text
    bâti fixe                                  bâti fixe
        ⊙──────────────────────────────────────────⊙
       x=0                 corde                   x=L
   pivot selon z                              pivot selon z
```

Les pivots bloquent les translations et reprennent en particulier la traction axiale. La rotation de chaque extrémité est libre dans le plan de vibration. Le couple de liaison projeté selon $\vec e_z$ est donc nul, ce qui impose $f''=0$ en vertu de $M=\gamma\,\partial_x^2 Y$.

### Q35

#### Solution

Écrivons $f=g+h$, où $g$ contient les termes trigonométriques et $h$ les termes hyperboliques. Pour chaque extrémité, $f=0$ impose $h=-g$ et $f''=-K_I^2g+K_R^2h$. Ainsi $f''=0$ y donne $(K_I^2+K_R^2)g=0$. Les fonctions $g$ et $h$ s’annulent donc séparément aux deux bords.

Pour $h$, la condition en $0$ élimine le cosinus hyperbolique, puis celle en $L$ élimine le sinus hyperbolique, car $\sinh(K_RL)>0$. Pour $g$, la condition en $0$ élimine le cosinus. Il reste une solution non nulle lorsque $\sin(K_IL)=0$, soit

$$\boxed{K_{I,n}=\frac{n\pi}{L}}$$

$$\boxed{f_n(x)=F_1\sin\left(\frac{n\pi x}{L}\right)}$$

Ici $n$ est un entier strictement positif et $F_1$ représente l’amplitude complexe du mode.

### Q36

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

### Q37

#### Solution

À autres paramètres fixés, $B$ décroît en allongeant la corde, en augmentant sa tension, en diminuant son rayon ou en utilisant un matériau de module d’Young plus faible. À hauteur fixée, la seconde formule de Q36 montre notamment l’intérêt d’une corde plus longue et plus fine pour un même matériau.

Lorsque $Bn^2\ll 1$ sur les rangs considérés, la contribution de flexion à $\omega_n^2$ est faible devant celle de la tension. Les fréquences tendent vers $n\nu_0$, celles d’une **corde souple de Melde**. À $B$ fixé, l’écart à ce modèle devient plus sensible quand le rang augmente.

## IV.B — Piano droit, piano à queue

### Q38

#### Solution

Les $220\,\mathrm{Hz}$ sont la fréquence réelle $\nu_1$. En éliminant $\nu_0$ entre les modes $1$ et $10$,

$$\nu_{10}=10\nu_1\sqrt{\frac{1+100B}{1+B}}$$

Comme $100B$ vaut $3{,}5\times10^{-2}$, le développement de la racine donne un décalage relatif par rapport à $10\nu_1$ proche de $99B/2$, soit $2\times10^{-2}$ à un chiffre significatif. L’écart en fréquence vaut

$$\boxed{\nu_{10}-10\nu_1\simeq 4\times10^1\,\mathrm{Hz}}$$

La fréquence $\nu_{10}$ vaut donc environ $2\times10^3\,\mathrm{Hz}$ à un chiffre significatif. Pour la situer plus finement, le demi-ton supérieur à l’harmonique parfaite se trouve à $2^{1/12}(10\nu_1)$, soit près de $6\,\%$ au-dessus de celle-ci. Ainsi,

$\boxed{10\nu_1<\nu_{10}}$

$\boxed{\nu_{10}<2^{1/12}(10\nu_1)}$

Le dixième partiel est plus aigu que l’harmonique parfaite, avec un écart inférieur à un demi-ton.

### Q39

#### Solution

Notons $\mathrm d$ le piano droit et $\mathrm q$ le piano à queue. Le module d’Young et la masse volumique sont identiques. Pour le même la₂, les fréquences $\nu_0$ diffèrent de $\nu_1$ d’un facteur $\sqrt{1+B}$ voisin de $1$. À l’ordre utile,

$$\frac{B_{\mathrm q}}{B_{\mathrm d}}\simeq\left(\frac{0{,}79}{0{,}96}\right)^2\left(\frac{67{,}7}{170{,}1}\right)^4$$

$$\boxed{\frac{B_{\mathrm d}}{B_{\mathrm q}}\simeq 6\times 10^1}$$

On obtient $B_{\mathrm q}\simeq 6\times10^{-6}$. Les écarts relatifs entre partiels et harmoniques parfaites sont, aux rangs tels que $Bn^2\ll 1$, proportionnels à $B$ au premier ordre. Le piano à queue a donc, dans ce modèle, un spectre plus proche du spectre harmonique.

### Q40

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

## Bilan

La corde souple a des fréquences proportionnelles à $n$, tandis que la lame sur appuis simples sélectionne les rangs carrés d’un spectre harmonique. La lame encastrée-libre donne un spectre dépourvu de période commune. Pour la corde de piano, la tension conserve les profils sinusoïdaux avec les appuis choisis, et la flexion relève d’autant plus les fréquences que le rang du mode est élevé.

La statique de la lame donne une raideur équivalente et l’énergie acoustique fournit l’ordre de grandeur de sa vibration. À cette amplitude, le poids ne suffit pas à maintenir la lame sur les deux appuis pendant tout le cycle.
