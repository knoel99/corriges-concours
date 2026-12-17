# ENS PSI — Physique U 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de six heures « Jonctions Josephson et cryogénie » compte 64 questions en deux parties largement indépendantes. La première étudie les jonctions Josephson, de l’effet tunnel aux marches de Shapiro (Q1 à Q38). La seconde modélise le refroidissement par évaporation de l’hélium puis par dilution (Q39 à Q64). Les calculatrices sont interdites et les applications numériques sont demandées à un chiffre significatif.

## Première partie — Relations courant-phase dans une jonction Josephson

## 1 — Statique d’une jonction Josephson

**1.1 — Équations Josephson**

### Q1

#### Solution

Chaque paire de Cooper porte la charge $-2e$. Puisque $|\Psi|^2$ est la densité de paires, $\rho=-2e|\Psi|^2$. La dérivée du produit $\Psi^*\Psi$, calculée avec Schrödinger et son équation conjuguée, donne après simplification des termes en potentiel réel $U(x)$

$$\partial_t\rho=-\frac{ie\hbar}{m}\left(\Psi^*\partial_x^2\Psi-\Psi\partial_x^2\Psi^*\right)$$

L’identité du formulaire permet d’écrire

$$\partial_t\rho=\partial_x\left[\frac{2e\hbar}{m}\operatorname{Im}\!\left(\Psi^*\partial_x\Psi\right)\right]$$

Le terme entre crochets est $I$ défini par (2), car $\operatorname{Re}(z/i)=\operatorname{Im}(z)$. Le courant de charge vers $+x$ vaut donc $-I$. Avec la convention de (2), la continuité s’écrit

$$\boxed{\partial_t\rho-\partial_x I=0}$$

### Q2

#### Solution

Pour chaque $x$, l’équation (3) est une équation différentielle en $t$ à coefficient constant. En posant $\psi(x)=\Psi(x,0)$, on trouve

$$\boxed{\Psi(x,t)=\psi(x)e^{-iEt/\hbar}}$$

Après substitution dans (1) et simplification du facteur temporel, dans $N$ où le potentiel vaut $U$, il reste

$$\boxed{-\frac{\hbar^2}{2m}\psi''+U\psi=E\psi}$$

### Q3

#### Solution

Pour $E<U$, posons

$$\kappa=\frac{\sqrt{2m(U-E)}}{\hbar}$$

L’équation $\psi''=\kappa^2\psi$ a pour racines caractéristiques $+\kappa$ et $-\kappa$. La somme et la différence des exponentielles donnent la base équivalente

$$\boxed{\psi(x)=A\cosh(\kappa x)+B\sinh(\kappa x)}$$

### Q4

#### Solution

Le facteur temporel commun se simplifie dans les conditions de continuité. Posons $a_j=\sqrt{n_j}e^{i\theta_j}$. À gauche puis à droite, ces conditions donnent

$$\psi(-d)=a_1$$

$$\psi(d)=a_2$$

Leur somme isole le terme en cosinus hyperbolique et leur différence celui en sinus hyperbolique. On obtient

$$\boxed{A=\frac{\sqrt{n_1}e^{i\theta_1}+\sqrt{n_2}e^{i\theta_2}}{2\cosh(\kappa d)}}$$

$$\boxed{B=\frac{\sqrt{n_2}e^{i\theta_2}-\sqrt{n_1}e^{i\theta_1}}{2\sinh(\kappa d)}}$$

### Q5

#### Solution

La densité de charge d’un état stationnaire est indépendante du temps. D’après Q1, $I$ est constant dans $N$. Au centre de la barrière, $\psi(0)=A$ et $\psi'(0)=\kappa B$, d’où

$$I_s=\frac{2e\hbar\kappa}{m}\operatorname{Im}(A^*B)$$

Les termes en $|a_j|^2$ de $A^*B$ sont réels. La différence $a_1^*a_2-a_2^*a_1$ fournit la contribution imaginaire, et $2\cosh(\kappa d)\sinh(\kappa d)=\sinh(2\kappa d)$. On obtient

$$\operatorname{Im}(A^*B)=\frac{\sqrt{n_1n_2}\sin(\theta_2-\theta_1)}{\sinh(2\kappa d)}$$

Avec $\phi=\theta_2-\theta_1$, la première équation de Josephson s’écrit

$$\boxed{I_s(\phi)=I_c\sin\phi}$$

$$\boxed{I_c=\frac{2e\hbar\kappa\sqrt{n_1n_2}}{m\sinh(2\kappa d)}}$$

### Q6

#### Solution

Dans $S_j$, la dérivation de $\sqrt{n_j}e^{i\theta_j(t)}$ à densité constante donne

$$-\hbar\dot{\theta}_j=E_j$$

Comme $\hbar\dot\phi=E_1-E_2$ et $E_1-E_2=2eV$, la seconde équation de Josephson s’écrit

$$\boxed{\dot{\phi}=\frac{2eV}{\hbar}}$$

### Q7

#### Solution

Pour $V=0$, la phase garde sa valeur initiale. Le courant $I_c\sin\phi$ peut prendre toute valeur de $-I_c$ à $I_c$ et la puissance électrique $VI_s$ est nulle.

Sous une tension continue non nulle, la phase varie linéairement.

$$\phi(t)=\phi(0)+\frac{2eV}{\hbar}t$$

Le courant est sinusoïdal. Une période correspond à une variation de phase de $2\pi$ en valeur absolue, donc

$$\boxed{f_J=\frac{2e|V|}{h}}$$

Pour $V>0$, le rapport demandé vaut à un chiffre significatif

$$\boxed{\frac{f_J}{V}\simeq 0{,}5\,\mathrm{GHz}\,\mu\mathrm V^{-1}}$$

### Q8

#### Solution

Le travail électrique reçu vaut $\delta W=VI_s\,dt$. En substituant les relations de Josephson, on obtient

$$\delta W=\frac{\hbar I_c}{2e}\sin\phi\,d\phi$$

L’intégration avec $E_J(0)=0$ donne

$$\boxed{E_J(\phi)=E_c(1-\cos\phi)}$$

$$\boxed{E_c=\frac{\hbar I_c}{2e}}$$

### Q9

#### Solution

En convention récepteur, une bobine idéale vérifie $V=L\,dI/dt$. Pour la jonction, la dérivation de $I_s$ et l’équation (6) donnent

$$\frac{dI_s}{dt}=\frac{2eI_c}{\hbar}\cos\phi\,V$$

L’inductance différentielle, définie lorsque $\cos\phi\ne 0$, vaut

$$\boxed{L_J(\phi)=\frac{L_c}{\cos\phi}}$$

$$\boxed{L_c=\frac{\hbar}{2eI_c}}$$

**1.2 — Réponse à un champ magnétique d’une Jonction Josephson unique**

### Q10

#### Solution

Le champ uniforme impose un gradient de phase constant. En intégrant depuis le bord gauche,

$$\boxed{\phi(y)=\phi(-W/2)+\frac{2\pi}{\Phi_0}\,2dB\left(y+\frac W2\right)}$$

Le flux orienté est $\Phi_B=2dWB$. Entre les deux bords, la variation de phase vaut donc

$$\boxed{\phi(W/2)-\phi(-W/2)=2\pi\frac{\Phi_B}{\Phi_0}}$$

### Q11

#### Solution

On pose $u=(y+W/2)/W$ et $\phi(-W/2)=0$. Le tracé de $j_s/j_c$ sur $0\le u\le 1$ est donné par les fonctions et points suivants.

| Flux | Courbe | Points caractéristiques |
|---|---|---|
| $\Phi_0/2$ | $\sin(\pi u)$ | Demi-sinusoïde positive, nulle aux bords et maximale en $u=1/2$. |
| $\Phi_0$ | $\sin(2\pi u)$ | Sinusoïde complète, maximum en $u=1/4$, minimum en $u=3/4$, zéros aux bords et en $u=1/2$. |

Pour $\Phi_B=n\Phi_0$ avec $n\ne0$, la phase parcourt $|n|$ périodes du sinus. **Les contributions positives et négatives se compensent pour toute phase de départ**, donc $I_s=0$.

La trace a correspond au demi-quantum de flux et la trace b au quantum entier. Les marques o indiquent les croisements à la résolution du tracé.

```text
j_s / j_c
|         bbbbbbb  aaaaaaaaaaaaaaa
|      bbb   aaaaoob              aaaaaa
|    bb  aaaa       bb                  aaaa
|  bb aaa             bb                    aaa
|boaaa                  bb                     aaaa
oa------------------------b------------------------ao
|                          bb                     bb
|                            bb                 bb
|                              bb             bb
|                                bbb       bbb
|                                   bbbbbbb
0                         1/2                       1   u
```

### Q12

#### Solution

Posons $a=\pi\Phi_B/\Phi_0$ et $\phi_-=\phi(-W/2)$. Le courant total est

$$I_s=j_cW\int_0^1\sin(\phi_-+2au)\,du$$

Pour $a\ne 0$, l’intégrale donne une différence de cosinus divisée par $2a$. L’identité trigonométrique correspondante conduit à

$$\boxed{I_s=j_cW\,\frac{\sin a}{a}\sin(\phi_-+a)}$$

À $a=0$, la fraction est prolongée par sa limite $1$. La maximisation sur $\phi_-$ choisit le signe du sinus de manière à rendre le produit positif. Ainsi

$$\boxed{I_c(\Phi_B)=j_cW\left|\frac{\sin(\pi\Phi_B/\Phi_0)}{\pi\Phi_B/\Phi_0}\right|}$$

### Q13

#### Solution

En abscisse, on porte $x=\Phi_B/\Phi_0$, en ordonnée $I_c/(j_cW)$. La courbe est paire. **Le lobe central culmine à $1$ en $x=0$ et s’annule en $x=\pm1$.** Les lobes latéraux sont positifs entre deux entiers consécutifs, s’annulent à chaque entier non nul et ont des sommets décroissants sous l’enveloppe $1/(\pi|x|)$. C’est la figure de diffraction de Fraunhofer de la jonction.

Allure du courant critique réduit.

```text
I_c / (j_c W)
                         ***
                        * | *
                       *  |  *
                      *   |   *
                          |
                     *    |    *
                    *     |     *
                          |
            ****   *      |      *   ****
  ******  **    * *       |       * *    **  ******
**------**-------*--------+--------*-------**------**
-3      -2       -1       0       1        2        3   x
```

**1.3 — Montage en anneau**

### Q14

#### Solution

Posons $\delta=2\pi\Phi_B/\Phi_0$. Avec $\phi_2=\phi_1+\delta$, la loi des nœuds et l’identité sur la somme de deux sinus donnent

$$I=2I_{c,0}\cos(\delta/2)\sin(\phi_1+\delta/2)$$

L’optimisation sur $\phi_1$ donne

$$\boxed{I_c(\Phi_B)=2I_{c,0}\left|\cos(\pi\Phi_B/\Phi_0)\right|}$$

Le tracé est un cosinus redressé de période $\Phi_0$, avec des sommets égaux à $2I_{c,0}$ aux flux entiers et des zéros aux flux demi-entiers.

Sur le tracé, l’abscisse $x$ est le flux réduit $\Phi_B/\Phi_0$.

```text
I_c / (2 I_c,0)
***                     *****                     ***
   **                 **  |  **                 **
     *               *    |    *               *
      **           **     |     **           **
        *         *       |       *         *
         *       *        |        *       *
          *     *         |         *     *
                          |
           *   *          |          *   *
            * *           |           * *
-------------*------------+------------*-------------
-1          -1/2           0          1/2           1   x
```

### Q15

#### Solution

À flux fixé, la branche 2 apporte un courant d’ordre $\gamma I_{c,1}$. À l’ordre zéro, la maximisation se réduit donc à celle de $I_{c,1}\sin\phi_1$. Sur une période, le maximum donne

$$\boxed{\phi_1^{(0)}=\frac{\pi}{2}}$$

$$\boxed{I_c^{(0)}=I_{c,1}}$$

### Q16

#### Solution

À flux fixé, $d\phi_2/d\phi_1=1$. Le maximum vérifie donc

$$0=I_{c,1}\cos\phi_{c,1}+I'_{s,2}(\phi_{c,1}+\delta)$$

Écrivons $\phi_{c,1}=\pi/2+\varepsilon$, avec $\varepsilon=O(\gamma)$. Pour un profil normalisé de la jonction 2 régulier, $I'_{s,2}$ est d’ordre $\gamma I_{c,1}$ et sa variation due à $\varepsilon$ est d’ordre $\gamma^2 I_{c,1}$. Comme $\cos(\pi/2+\varepsilon)=-\sin\varepsilon$, l’équation à l’ordre un donne

$$\boxed{\phi_{c,1}=\frac{\pi}{2}+\frac{I'_{s,2}(\pi/2+\delta)}{I_{c,1}}+O(\gamma^2)}$$

Le courant de la branche 1 est stationnaire en $\pi/2$, donc sa variation est quadratique en $\varepsilon$. La variation du courant de la branche 2 est proportionnelle à sa petite amplitude et au déplacement de phase, donc d’ordre deux également. Il reste

$$\boxed{I_c(\Phi_B)=I_{c,1}+I_{s,2}\!\left(\frac{\pi}{2}+\frac{2\pi\Phi_B}{\Phi_0}\right)+O(\gamma^2 I_{c,1})}$$

### Q17

#### Solution

La relation de Q16 associe $\phi_2=0$ modulo $2\pi$ aux flux réduits $\Phi_B/\Phi_0=-1/4$ modulo $1$. À cette abscisse, $I_{s,2}(0)$ se lit en soustrayant le niveau de référence $I_{c,1}$. Pour les courbes quasi sinusoïdales de la figure 3 du PDF, ce niveau se repère par la ligne médiane de chaque tracé.

Sur la courbe du haut, au plus grand $E_{\rm ext}$ représenté, le passage à cette abscisse est voisin de la ligne médiane et $I_{s,2}(0)$ est voisin de zéro. En descendant dans la figure, $E_{\rm ext}$ décroît et les tracés se décalent vers les flux croissants. À cette même abscisse, les trois autres traces sont au-dessus de leur ligne médiane, ce qui indique un courant positif à phase nulle dans cette lecture centrée. Les décalages verticaux de présentation empêchent de chiffrer les courants absolus.

Un modèle de ces tracés est

$$I_{s,2}(\phi_2)\simeq I_{c,2}\sin(\phi_2-\phi_0)$$

**Le champ électrique règle la phase d’annulation $\phi_0$**, d’où le nom de la jonction. Le déplacement entre minima annoté sur la figure correspond à environ $0{,}7\pi$ en phase.

## 2 — Dynamique d’une jonction Josephson

**2.1 — Modèles RCSJ et RSJ**

### Q18

#### Solution

La loi des nœuds et les relations de comportement des trois branches donnent

$$I=\frac{V}{R}+C\frac{dV}{dt}+I_c\sin\phi$$

La seconde équation de Josephson donne $V=\hbar\dot\phi/(2e)$. Ainsi, le modèle RCSJ vérifie

$$\boxed{\frac{\hbar C}{2e}\ddot\phi+\frac{\hbar}{2eR}\dot\phi+I_c\sin\phi=I}$$

### Q19

#### Solution

On multiplie l’équation de Q18 par $\hbar/(2e)$ pour l’écrire sous la forme

$$m\ddot\phi=-k\dot\phi-\frac{dU}{d\phi}$$

L’identification des coefficients donne

$$\boxed{m=C\left(\frac{\hbar}{2e}\right)^2}$$

$$k=\frac{1}{R}\left(\frac{\hbar}{2e}\right)^2$$

Le terme périodique de $dU/d\phi$ vaut $E_c\sin\phi$ d’après Q8. Le courant imposé ajoute le terme constant $-\hbar I/(2e)$ à la dérivée. En prenant $U(0)=0$, on obtient

$$\boxed{U(\phi)=E_J(\phi)-E_c\frac{I}{I_c}\phi}$$

### Q20

#### Solution

On place $\phi$ en abscisse et $U$ en ordonnée. Dans les deux cas, $U$ est un cosinus renversé superposé à une droite décroissante. À chaque avancée de $2\pi$, le potentiel baisse de $2\pi E_c I/I_c$.

Pour $0<I<I_c$, la dérivée change de signe deux fois par période. En posant $\alpha=\arcsin(I/I_c)$, le tracé présente **des minima locaux** aux abscisses $\alpha+2\pi j$ et **des maxima locaux** en $\pi-\alpha+2\pi j$, avec $j$ entier. Les puits successifs descendent de gauche à droite.

Pour $I>I_c$, la pente reste négative partout. Le tracé est **strictement décroissant**, avec une pente moins forte près de $\pi/2+2\pi j$ et plus forte près de $3\pi/2+2\pi j$.

Profils représentatifs des deux régimes.

```text
U / E_c     (0 < I < I_c)
|
|      *********
*******---------**-----------------------------------
|                 **
|                   **               **
|                     **        *****  ****
|                       ********           **
|                                            *
|                                             **
|                                               **
|                                                 ***
0                         2pi                      4pi  phi

U / E_c     (I > I_c)
|
************-----------------------------------------
|           *****
|                ***
|                   ***
|                      *****
|                           ************
|                                       ****
|                                           ***
|                                              ***
|                                                 ***
0                         2pi                      4pi  phi
```

### Q21

#### Solution

Pour $I=0$, les minima stables de $E_J$ sont $\phi=2\pi j$, pour tout entier $j$. Au voisinage d’un tel minimum, en posant $\phi=2\pi j+\delta$,

$$U(2\pi j+\delta)=\frac{E_c}{2}\delta^2+O(\delta^4)$$

En l’absence de frottement, les petites oscillations vérifient

$$m\ddot\delta+E_c\delta=0$$

La tension étant proportionnelle à $\dot\delta$, elle oscille à la fréquence plasma

$$\boxed{f_{\rm p}=\frac{1}{2\pi}\sqrt{\frac{2e I_c}{\hbar C}}}$$

### Q22

#### Solution

Pour $|I|<I_c$, le potentiel possède des puits. Le frottement dissipe l’énergie des oscillations d’une particule piégée, qui se stabilise à un minimum. La phase y est constante et le courant imposé est entièrement porté par le supercourant. **La branche statique est horizontale à $\langle V\rangle=0$ pour $|I|<I_c$.**

### Q23

#### Solution

Dans le modèle RSJ, $k\dot\phi=-U'(\phi)$ et $V$ est proportionnelle à $\dot\phi$. Pour $I$ juste au-dessus de $I_c$, la phase passe beaucoup de temps près de $\pi/2+2\pi j$, où le potentiel est presque plat et $V$ presque nulle. Elle traverse rapidement les zones de pente forte. **Le tracé temporel présente de longs creux à très faible tension séparés par des pics positifs étroits.**

Pour $I\gg I_c$, la pente est presque constante et $\phi$ croît presque linéairement. **Le tracé est une tension presque constante**, proche de $RI$, avec une faible ondulation relative quasi sinusoïdale, d’amplitude voisine de $RI_c$.

Exemples des deux allures. L’origine du temps est placée sur un minimum du signal.

```text
V / (R I_c)     (I juste au-dessus de I_c)
|             *                           *
|
|
|
|
|
|            * *                         * *
|
|           *   *                       *   *
|          *     *                     *     *
***********-------*********************-------***********
0                           1                           2   t / T

V / (R I_c)     (I grand devant I_c)
|          *******                     *******
|     *****       *****           *****       *****
******                 ***********                 ******
|
|
|
|
|
|
|
+--------------------------------------------------------
0                           1                           2   t / T
```

### Q24

#### Solution

La branche Josephson transporte au plus $I_c$ en valeur absolue. Dans la limite $I\gg I_c$, l’essentiel du courant circule **dans la résistance**. On en déduit

$$\boxed{\langle V\rangle\sim RI}$$

### Q25

#### Solution

Pour $I>I_c$, l’équation du modèle RSJ s’écrit

$$\dot\phi=\frac{2eR}{\hbar}(I-I_c\sin\phi)$$

La phase croît strictement. La tension se répète à chaque avancée de $2\pi$. Le temps nécessaire vaut

$$T=\frac{\hbar}{2eRI_c}\int_0^{2\pi}\frac{d\phi}{I/I_c-\sin\phi}$$

Le formulaire, appliqué avec $a=I/I_c>1$, donne

$$\boxed{T=\frac{h}{2eR\sqrt{I^2-I_c^2}}}$$

### Q26

#### Solution

Pour $I>I_c$, la tension intégrée sur une période est proportionnelle à l’incrément de phase.

$$\int_t^{t+T}V(t')\,dt'=\frac{\hbar}{2e}\,2\pi$$

Par conséquent,

$$\boxed{\langle V\rangle=\frac{h}{2eT}}$$

La fréquence $1/T$ vérifie la relation de Q7 avec la tension moyenne. Le changement simultané de signe de $\phi$ et de $I$ conserve l’équation du mouvement. Pour $I<-I_c$, l’incrément sur une période vaut donc $-2\pi$. Pour $|I|>I_c$,

$$\boxed{\langle V\rangle=R\,\operatorname{sgn}(I)\sqrt{I^2-I_c^2}}$$

### Q27

#### Solution

En abscisse figure $I$ et en ordonnée $\langle V\rangle$. La caractéristique RSJ est **impaire**. Elle comporte un **segment horizontal de $-I_c$ à $I_c$** à tension nulle. Chaque seuil se raccorde à la branche résistive de Q26 avec une tangente verticale du côté résistif. Près de $I_c$ par valeurs supérieures, la tension croît comme $R\sqrt{2I_c(I-I_c)}$. Pour les forts courants positifs, elle tend vers l’asymptote $\langle V\rangle=RI$ par valeurs inférieures. La branche négative s’obtient par symétrie centrale autour de l’origine.

Caractéristique en variables réduites.

```text
<V> / (R I_c)
                          |                         *
                          |                      ***
                          |                  ****
                          |               ***
                          |            ***
                          |          **
                          |        **
------------------*****************------------------
                **        |
              **          |
           ***            |
        ***               |
    ****                  |
 ***                      |
*                         |
-3               -1       0       1                3   I / I_c
```

### Q28

#### Solution

Le défilement de la phase de $2\pi$ par période produit une émission à la fréquence fondamentale $f_J=2e|\langle V\rangle|/h$. Le signal fondamental est détecté quand cette fréquence coïncide avec $f_d$. On attend donc les tensions

$$\langle V\rangle_{\rm pic}=\pm\frac{hf_d}{2e}$$

Avec $h=2\pi\hbar$ et $f_d=3\,\mathrm{GHz}$,

$$\boxed{\langle V\rangle_{\rm pic}\simeq\pm6\,\mu\mathrm V}$$

Ce sont les positions des pics de la figure 5a. La caractéristique moyenne de Q26 place ces pics sur les deux branches de tension non nulle.

### Q29

#### Solution

À même fréquence de détection, la tension mesurée est approximativement doublée sur la figure 5b. On conserve la seconde équation de Josephson et on introduit un courant de période $4\pi$, par exemple

$$\boxed{I_s(\phi)=I_c\sin(\phi/2)}$$

Une période de ce courant correspond à un incrément de phase de module $4\pi$. Sa fréquence fondamentale devient

$$f_{4\pi}=\frac{e|\langle V\rangle|}{h}$$

À $3\,\mathrm{GHz}$, la tension détectée a donc pour module $hf_d/e$, qui donne environ $12\,\mu\mathrm V$ avant l’arrondi à un chiffre significatif. La légende indique bien des pics autour de $\pm 12\,\mu\mathrm V$. Le terme **effet Josephson fractionnaire** désigne ici la fréquence égale à la moitié de la fréquence usuelle à même tension moyenne.

**2.2 — Marches de Shapiro**

### Q30

#### Solution

Sous verrouillage, l’avance de phase sur une période d’excitation $1/f$ est $2\pi n$. La tension est périodique sur cette durée. Sa moyenne vaut

$$\langle V\rangle=f\int_t^{t+1/f}\frac{\hbar}{2e}\dot\phi(t')\,dt'$$

D’où

$$\boxed{\langle V\rangle=n\frac{hf}{2e}}$$

Le potentiel retrouve au temps $t+1/f$ la même inclinaison qu’au temps $t$. Si le potentiel possède un minimum à la phase initiale, le point décalé de $2\pi n$ est également un minimum du profil final. **La particule s’est déplacée de $n$ puits dans le sens orienté de $\phi$.**

### Q31

#### Solution

On définit le temps et la pulsation de forçage adimensionnés par

$$\boxed{\tau=\frac{2eRI_c}{\hbar}t}$$

$$\boxed{\xi=\frac{hf}{2eRI_c}}$$

Avec $i_{\rm dc}=I_{\rm dc}/I_c$ et $i_{\rm ac}=I_{\rm ac}/I_c$, l’équation RSJ prend la forme demandée.

$$\boxed{\frac{d\phi}{d\tau}+\sin\phi=i_{\rm dc}+i_{\rm ac}\sin(\xi\tau)}$$

La tension réduite $v=V/(RI_c)$ est égale à $d\phi/d\tau$.

### Q32

#### Solution

L’impédance inductive locale de la branche Josephson a pour module $2\pi f|L_J|$. Lorsque ce module est grand devant $R$, **l’essentiel de la composante alternative du courant passe dans la résistance**. La déformation du signal par le supercourant non linéaire est faible. À sa composante continue près, la tension est approximativement sinusoïdale.

### Q33

#### Solution

On note $x=v_0/\xi$. En remplaçant la dérivée de $\phi$ par $v$, on trouve

$$\langle v\rangle+v_0\cos(\xi\tau+\theta)+\sin\!\bigl(\phi_0+\langle v\rangle\tau+x\sin(\xi\tau+\theta)\bigr)=i_{\rm dc}+i_{\rm ac}\sin(\xi\tau)$$

On applique Jacobi–Anger à $\exp[i x\sin(\xi\tau+\theta)]$, puis on multiplie la série obtenue par $\exp[i(\phi_0+\langle v\rangle\tau)]$ et on en prend la partie imaginaire. Il vient

$$\langle v\rangle+v_0\cos(\xi\tau+\theta)+\sum_{m\in\mathbb Z}J_m(x)\sin\!\bigl((\langle v\rangle+m\xi)\tau+\phi_0+m\theta\bigr)=i_{\rm dc}+i_{\rm ac}\sin(\xi\tau)$$

### Q34

#### Solution

Les termes sinusoïdaux de pulsation non nulle ont une moyenne temporelle nulle. Si $\langle v\rangle$ est différent de tout multiple entier de $\xi$, il ne reste que $\langle v\rangle=i_{\rm dc}$. En unités physiques,

$$\boxed{\langle V\rangle=RI_{\rm dc}}$$

Si $\langle V\rangle=n\Delta V$, alors $\langle v\rangle=n\xi$. Seul le terme d’indice $m=-n$ de la série a une pulsation nulle. La moyenne donne

$$\langle v\rangle+J_{-n}(x)\sin(\phi_0-n\theta)=i_{\rm dc}$$

En utilisant $J_{-n}(x)=(-1)^nJ_n(x)$ et en revenant aux unités physiques, on obtient

$$\boxed{\langle V\rangle=RI_{\rm dc}-(-1)^n RI_c J_n\!\left(\frac{2eRI_cv_0}{hf}\right)\sin(\phi_0-n\theta)}$$

### Q35

#### Solution

À $I_{\rm ac}$ fixé, $x=v_0/\xi$ est fixé. En faisant varier le sinus entre $-1$ et $1$, la condition moyenne autorise le verrouillage au niveau $n$ pour

$$\boxed{I_{\rm dc}\in\left[\frac{n\Delta V}{R}-I_c|J_n(x)|\,;\,\frac{n\Delta V}{R}+I_c|J_n(x)|\right]}$$

La largeur en courant du palier vaut donc

$$\boxed{\Delta I_n=2I_c|J_n(x)|}$$

### Q36

#### Solution

La condition de l’énoncé correspond à $x=1$. Dans le plan d’abscisse $I_{\rm dc}$ et d’ordonnée $\langle V\rangle$, **les marches sont des segments horizontaux également espacés en tension**, aux niveaux $n\Delta V$. Chaque segment est centré en abscisse sur $n\Delta V/R$ et a pour longueur $2I_c|J_n(1)|$. La droite $\langle V\rangle=RI_{\rm dc}$ passe par leurs milieux et donne le comportement ohmique du modèle moyenné hors verrouillage.

À $x=1$, la figure 6 montre que $J_0(1)$, $J_1(1)$, $J_2(1)$ et $J_3(1)$ sont positifs et rangés par ordre décroissant. **La marche centrale est la plus large et les premières marches se rétrécissent à mesure qu’on s’éloigne de zéro.** Les rangs opposés ont la même largeur. On peut construire le tracé à partir des repères suivants.

| Niveau de tension | Centre en courant | Largeur horizontale |
|---|---|---|
| $0$ | $0$ | $2I_c J_0(1)$ |
| $\pm\Delta V$ | $\pm\Delta V/R$ | $2I_c J_1(1)$ |
| $\pm2\Delta V$ | $\pm2\Delta V/R$ | $2I_c J_2(1)$ |
| $\pm3\Delta V$ | $\pm3\Delta V/R$ | $2I_c J_3(1)$ |

Le modèle moyenné fixe ces segments et la tendance hors verrouillage. Un tracé détaillé des transitions demande de résoudre la dynamique au-delà de l’approximation sinusoïdale.

### Q37

#### Solution

Pour une relation courant-phase purement $4\pi$-périodique, le verrouillage entier synchronise une avance de phase de $4\pi n$ sur une période d’excitation. La seconde équation de Josephson donne l’espacement vertical

$$\boxed{\Delta V_{4\pi}=\frac{hf}{e}}$$

Les marches de ce modèle occupent donc les niveaux **pairs** dans les unités conventionnelles $hf/(2e)$.

### Q38

#### Solution

**La signature fractionnaire est la plus visible à $2\,\mathrm{GHz}$.** Sur la figure 7, les premiers paliers impairs, aux niveaux $-1$ et $+1$, sont absents alors que ceux aux niveaux $\pm2$ et $\pm4$ sont nets. Des structures impaires subsistent à des rangs supérieurs, ce qui est compatible avec la coexistence de contributions de périodes $2\pi$ et $4\pi$. À $1\,\mathrm{GHz}$, les paliers de rang $\pm1$ sont visibles. À $6{,}6\,\mathrm{GHz}$, l’étagement est beaucoup moins marqué hors du palier central. La lecture des fréquences et des paliers s’appuie sur la figure du PDF local.

## Deuxième partie — Réfrigérateur à dilution

## 3 — Le « pot 1 K »

### Q39

#### Solution

Le pompage fait baisser la pression de la vapeur. Le liquide et sa vapeur restant en équilibre, leur état suit la courbe de vaporisation du diagramme $(P,T)$. La pression de vapeur saturante est croissante avec la température. **L’abaissement de la pression entraîne donc le refroidissement du bain.**

### Q40

#### Solution

On note $dn_{\rm vap}>0$ la quantité vaporisée. Dans le modèle du bain liquide, la vaporisation prélève l’énergie molaire $L_4$. Le bain, isolé thermiquement, fournit cette énergie en se refroidissant. Au premier ordre, en négligeant l’effet direct de la variation de pression sur l’enthalpie du liquide, le bilan s’écrit

$$\boxed{nC_4\,dT+L_4\,dn_{\rm vap}=0}$$

La quantité de liquide restant dans le bain varie selon $dn=-dn_{\rm vap}$.

### Q41

#### Solution

Le bilan de Q40 donne

$$\frac{dn}{n}=\frac{C_4}{L_4}\,dT$$

Avec $C_4$ et $L_4$ constants, l’intégration depuis l’état initial donne

$$\boxed{\frac{n(T)}{n_0}=\exp\!\left[\frac{C_4}{L_4}(T-T_4)\right]}$$

À $1\,\mathrm K$, l’exposant vaut environ $-0{,}4$. Avec la donnée de l’énoncé, on obtient

$$\boxed{\frac{n(1\,\mathrm K)}{n_0}\simeq 0{,}7}$$

### Q42

#### Solution

Les potentiels chimiques des deux phases sont égaux sur la courbe de saturation. Leurs différentielles le long de cette courbe vérifient donc

$$-s_{4L}\,dT+v_{4L}\,dP_s=-s_{4G}\,dT+v_{4G}\,dP_s$$

L’enthalpie de vaporisation molaire vaut $L_4=T(s_{4G}-s_{4L})$. L’égalité précédente donne

$$\frac{dP_s}{dT}=\frac{L_4}{T(v_{4G}-v_{4L})}$$

Comme le volume molaire du liquide est négligeable devant celui du gaz,

$$\boxed{\frac{dP_s}{dT}\simeq\frac{L_4}{Tv_{4G}}}$$

### Q43

#### Solution

Pour la vapeur idéale, $v_{4G}=RT/P_s$. L’équation de Clapeyron devient

$$\frac{d\ln P_s}{dT}=\frac{L_4}{RT^2}$$

On intègre avec la condition $P_s(T_4)=P_0$. La pression de la vapeur en équilibre vaut

$$\boxed{P(T)=P_0\exp\!\left[-\frac{L_4}{R}\left(\frac1T-\frac1{T_4}\right)\right]}$$

### Q44

#### Solution

Le débit molaire stationnaire est le produit du débit volumique par la concentration molaire de la vapeur. Pour un débit $D_v$ évalué aux conditions du pot, le gaz parfait donne

$$\boxed{\dot n=\frac{D_vP_s(T)}{RT}}$$

À température et débit volumique fixés, le débit molaire est donc proportionnel à la pression. Lorsqu’on compare des régimes de températures différentes pour le même $D_v$, le facteur $1/T$ varie aussi.

### Q45

#### Solution

Chaque mole vaporisée prélève l’énergie $L_4$. La puissance frigorifique, comptée positivement pour une extraction de chaleur, vaut

$$\boxed{\mathcal P_{\rm frig}=L_4\dot n}$$

Pour un débit volumique constant dans les conditions du pot, sa dépendance en température s’écrit

$$\mathcal P_{\rm frig}(T)=\frac{L_4D_v}{RT}\,P_s(T)$$

D’après Q43,

$$\frac{1}{\mathcal P_{\rm frig}}\frac{d\mathcal P_{\rm frig}}{dT}=\frac1T\left(\frac{L_4}{RT}-1\right)$$

Sur le domaine étudié, $T\leq T_4$ et $T_4<L_4/R$. **La puissance frigorifique chute donc quand la température baisse**, sous l’effet de la diminution rapide de la pression de vapeur.

### Q46

#### Solution

Le régime limite vérifie $P_s(T_{\lim})=P_{\lim}$. L’expression de Q43 donne

$$T_{\lim}=\left[\frac1{T_4}+\frac{R}{L_4}\ln\!\left(\frac{P_0}{P_{\lim}}\right)\right]^{-1}$$

Avec $P_0/P_{\lim}\simeq 10^3$, l’inverse de la température limite est voisin de $0{,}9\,\mathrm{K^{-1}}$. À un chiffre significatif,

$$\boxed{T_{\lim}\simeq 1\,\mathrm K}$$

Cette valeur justifie l’appellation « pot 1 K ». Des températures largement inférieures nécessiteraient une pression de vapeur bien plus faible que la pression minimale de cette pompe. La puissance frigorifique chuterait également.

### Q47

#### Solution

Dans le même modèle, appliqué à l’hélium 3, on a

$$T_{\lim,3}=\left[\frac1{T_3}+\frac{R}{L_3}\ln\!\left(\frac{P_0}{P_{\lim}}\right)\right]^{-1}$$

La somme dans les crochets est de l’ordre de $3\,\mathrm{K^{-1}}$. À la même pression limite,

$$\boxed{T_{\lim,3}\simeq 0{,}3\,\mathrm K}$$

## 4 — Circuit de dilution

**4.1 — Mélange binaire ³He/⁴He dans la chambre de mélange**

### Q48

#### Solution

Sur la figure 9, le point de composition globale $x_3\simeq 0{,}2$ et de température $T\simeq 1\,\mathrm K$ se situe au-dessus du dôme de démixtion et dans le domaine superfluide. **Le mélange est liquide, homogène et superfluide.**

### Q49

#### Solution

Le refroidissement suit la verticale $x_3\simeq 0{,}2$. Il traverse la branche gauche du dôme vers $0{,}5\,\mathrm K$, puis le mélange se sépare en deux liquides. À $T_M=10\,\mathrm{mK}$, les extrémités de l’horizontale dans le domaine biphasé donnent les compositions suivantes.

$$\boxed{x_{3,M}\simeq 0{,}06\ \text{dans la phase diluée}}$$

$$\boxed{x_{3,c}\simeq 1\ \text{dans la phase concentrée}}$$

La deuxième teneur permet d’assimiler la phase concentrée à du ³He pur. La phase diluée occupe le bas de la chambre.

**4.2 — Pompage dans le bouilleur et pression osmotique**

### Q50

#### Solution

Dans les deux chambres, on a les différentielles suivantes.

$$dU_M=T_M\,dS_M-P_M\,dV_M+\mu_{3,M}\,dn_{3,M}+\mu_{4,M}\,dn_{4,M}$$

$$dU_B=T_B\,dS_B-P_B\,dV_B+\mu_{3,B}\,dn_{3,B}+\mu_{4,B}\,dn_{4,B}$$

Les volumes sont fixés, la variation d’entropie est négligée selon le modèle et le ³He ne traverse pas la membrane idéale. Il reste les termes suivants.

$$\boxed{dU_M=\mu_{4,M}\,dn_{4,M}}$$

$$\boxed{dU_B=\mu_{4,B}\,dn_{4,B}}$$

### Q51

#### Solution

La quantité totale de ⁴He est fixée, donc $dn_{4,B}=-dn_{4,M}$. À l’équilibre, l’énergie interne totale est stationnaire pour un transfert virtuel à entropies et volumes fixés.

$$d(U_M+U_B)=(\mu_{4,M}-\mu_{4,B})\,dn_{4,M}$$

Cette variation est nulle à l’équilibre.

Le transfert virtuel pouvant être pris dans les deux sens, on obtient l’égalité recherchée.

$$\boxed{\mu_{4,M}(T_M,P_M)=\mu_{4,B}(T_B,P_B)}$$

### Q52

#### Solution

On prend, dans le modèle de solution idéale diluée, l’activité du solvant égale à sa fraction molaire $1-x_3$. En omettant l’indice $M$ ou $B$, on écrit

$$\mu_4(T,P,x_3)=\mu_4^\circ(T,P)+RT\ln(1-x_3)$$

Le développement du logarithme donne

$$\boxed{\mu_4(T,P,x_3)=\mu_4^\circ(T,P)-RTx_3+O(RTx_3^2)}$$

Ici $\mu_4^\circ(T,P)$ désigne le potentiel chimique du ⁴He pur au même couple $(T,P)$.

### Q53

#### Solution

Pour le ⁴He pur, la différentielle $d\mu_4^\circ=-s_4\,dT+v_4\,dP$ donne, dans la phase superfluide idéalisée,

$$\boxed{\left(\frac{\partial\mu_4^\circ}{\partial P}\right)_T=v_4^S}$$

$$\boxed{\left(\frac{\partial\mu_4^\circ}{\partial T}\right)_P=-s_4^S}$$

Le modèle néglige $s_4^S$.

### Q54

#### Solution

Au premier ordre autour de l’état $(T_B,P_B)$, on obtient

$$\mu_4^\circ(T_M,P_M)-\mu_4^\circ(T_B,P_B)\simeq v_4^S(P_M-P_B)-s_4^S(T_M-T_B)$$

On néglige le terme d’entropie conformément au modèle. L’égalité des potentiels chimiques du ⁴He en solution impose alors

$$v_4^S(P_M-P_B)\simeq R(T_M x_{3,M}-T_B x_{3,B})$$

La différence de pression dans ce modèle est donc

$$\boxed{\Pi=\frac{R}{v_4^S}(T_M x_{3,M}-T_B x_{3,B})}$$

### Q55

#### Solution

En l’absence de pompage, le ³He se redistribue jusqu’à la disparition de l’écart osmotique moteur, en négligeant à ce stade la charge hydrostatique.

$$\boxed{\Pi=0}$$

L’équation (15) conduit alors à

$$x_{3,B}=x_{3,M}\frac{T_M}{T_B}$$

$$\boxed{x_{3,B}\simeq 9\times 10^{-4}}$$

**La valeur $0{,}009$ imprimée dans le sujet correspond à $T_M\simeq 100\,\mathrm{mK}$ pour ces mêmes $x_{3,M}$ et $T_B$.**

### Q56

#### Solution

À $T_M$, $T_B$ et $x_{3,M}$ fixés, $\Pi$ décroît avec $x_{3,B}$. Sa valeur maximale est atteinte dans la limite $x_{3,B}=0$.

$$\boxed{\Pi_{\max}=\frac{RT_M x_{3,M}}{v_4^S}}$$

### Q57

#### Solution

On prend $T_M=100\,\mathrm{mK}$ conformément à la prescription du sujet pour l’estimation de $\Pi_{\max}$. Avec $v_4^S=27{,}6\times10^{-6}\,\mathrm{m^3\,mol^{-1}}$, on obtient

$$\boxed{\Pi_{\max}\simeq 2\times10^3\,\mathrm{Pa}}$$

La masse volumique de la colonne vaut $\rho_4=M_4/v_4^S$. Comme le bouilleur se trouve au-dessus de la chambre de mélange, la charge de pesanteur vaut

$$\Delta P_{\rm hyd}=\frac{M_4}{v_4^S}g\ell$$

$$\boxed{\Delta P_{\rm hyd}\simeq 7\times10^2\,\mathrm{Pa}}$$

La pression osmotique maximale est environ deux à trois fois supérieure à cette charge. **Il existe donc une marge pour entraîner le ³He vers le bouilleur** si le pompage maintient $x_{3,B}$ assez faible et si les pertes de charge restent suffisamment petites.

**4.3 — Pouvoir frigorifique de la chambre de mélange et du bouilleur**

### Q58

#### Solution

Le pompage retire du ³He au bouilleur et entretient le transfert du ³He dilué de la chambre de mélange vers le bouilleur. La vapeur pompée est recondensée, puis le ³He concentré repasse par les échangeurs et rejoint la chambre de mélange. Le passage de la phase concentrée à la phase diluée y absorbe de la chaleur et refroidit l’échantillon couplé à la chambre. Le ⁴He reste globalement en place.

**La vaporisation se déroule au bouilleur, à température plus élevée que celle de la chambre froide.** La pression limite de la pompe contraint la vaporisation au bouilleur. À la chambre de mélange, le refroidissement repose sur une transition entre deux phases liquides et sa température résulte du bilan d’enthalpie et des apports thermiques.

### Q59

#### Solution

On note $u_E$ et $v_E$ l’énergie interne et le volume molaires à l’entrée, et $P_E$ la pression. Les mêmes grandeurs portent l’indice $d$ pour le courant dilué sortant. Les termes cinétiques et de pesanteur sont négligés. L’énergie du fluide contenu dans la chambre est stationnaire, donc la variation de l’énergie du système fermé est $(u_d-u_E)\,dn_3$. Les forces de pression fournissent $P_E v_E\,dn_3$ à l’entrée et $-P_d v_d\,dn_3$ à la sortie. Le premier principe donne

$$(u_d-u_E)\,dn_3=P_{\rm ext,M}\,dt+(P_E v_E-P_d v_d)\,dn_3$$

En regroupant les termes en enthalpies molaires transportées et en divisant par $dt$, on obtient

$$\boxed{P_{\rm ext,M}+\dot n_3 H_3(T_E)=\dot n_3 H_{3,d}(T_M)}$$

### Q60

#### Solution

Avec $T_E=T_M$ et les lois quadratiques fournies sous $40\,\mathrm{mK}$, on trouve la puissance absorbée à l’équilibre par la chambre de mélange.

$$\boxed{P_{\rm ext,M}=\dot n_3(h_{3,d}-h_3)\,T_M^2}$$

### Q61

#### Solution

Pour les échangeurs parfaits, la température est imposée par la charge thermique stationnaire.

$$T_{\min}=\sqrt{\frac{P_{\rm ext,M}}{\dot n_3(h_{3,d}-h_3)}}$$

$$\boxed{T_{\min}\simeq 1\times10^{-2}\,\mathrm K}$$

Cette température de l’ordre de $10\,\mathrm{mK}$ appartient au domaine des lois quadratiques.

### Q62

#### Solution

Si $P_{\rm ext,M}=0$ et $\dot n_3>0$, les enthalpies molaires de l’entrée et de la sortie s’égalent. Dans le domaine quadratique,

$$\boxed{T_M=\sqrt{\frac{h_3}{h_{3,d}}}\,T_E}$$

L’hélium entrant à une température finie fixe donc, même en l’absence de fuite thermique, une température minimale proportionnelle à $T_E$. **Les échangeurs doivent abaisser autant que possible la température du flux entrant.**

### Q63

#### Solution

Le flux concentré passe de $T_P$ à $T_B$ et cède au bouilleur une puissance $\dot n_3[H_3(T_P)-H_3(T_B)]$. Le flux dilué y prélève une puissance $\dot n_3 L_{3,d}$ par vaporisation du ³He. En régime stationnaire, la somme de la puissance extérieure et de l’apport du courant entrant couvre ce prélèvement.

$$\boxed{P_{\rm ext,B}=\dot n_3\bigl\{L_{3,d}-[H_3(T_P)-H_3(T_B)]\bigr\}}$$

### Q64

#### Solution

La puissance correspondant à la vaporisation seule vaut

$$\dot n_3 L_{3,d}\simeq 9\times10^{-4}\,\mathrm W$$

L’enthalpie à $0{,}7$ et $1{,}3\,\mathrm K$ manque pour chiffrer rigoureusement la correction due au pré-refroidissement. À titre d’estimation conditionnelle, si l’on prolonge la loi $H_3(T)\simeq h_3 T^2$ au-delà des $40\,\mathrm{mK}$ pour lesquels elle est fournie, le bilan donne

$$P_{\rm ext,B}\simeq \dot n_3[L_{3,d}-h_3(T_P^2-T_B^2)]$$

$$\boxed{P_{\rm ext,B}\simeq 5\times10^{-4}\,\mathrm W}$$

Sous cette hypothèse, la puissance absorbable au bouilleur est de l’ordre du milliwatt, environ $2\times10^3$ fois celle de la chambre de mélange dans l’exemple de Q61. Sans hypothèse sur l’écart d’enthalpie, les données fixent le terme de vaporisation et la formule de Q63, tandis que la valeur nette dépend de la part de ce terme consommée par le refroidissement du courant concentré.

## Bilan

Les équations de Josephson convertissent une différence de phase en supercourant et une tension en vitesse de phase. L’intégration spatiale explique la figure de diffraction d’une jonction unique et la somme de deux courants donne les interférences en anneau. La dynamique RSJ conduit à une caractéristique courant-tension non linéaire, puis à des paliers sous excitation périodique.

La loi de coexistence liquide-vapeur décrit le refroidissement du pot 1 K. Dans le circuit de dilution, l’équilibre du ⁴He fixe la différence de pression osmotique, tandis que la puissance frigorifique à la chambre de mélange résulte de la variation d’enthalpie du ³He lors de sa dilution.
