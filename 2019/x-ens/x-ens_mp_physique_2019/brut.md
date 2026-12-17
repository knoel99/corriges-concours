# X-ENS MP — Physique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**La dynamique de l’Univers** fait l’objet de 29 questions en six parties. L’épreuve dure quatre heures, sans calculatrice. Les résultats numériques sont arrondis à un chiffre significatif en fin de calcul.

La loi de Hubble conduit à introduire le facteur d’échelle $a(t)$. La gravitation newtonienne permet d’abord de prévoir son évolution pour un Univers de matière froide. Le premier principe précise ensuite le rôle du rayonnement. Enfin, la propagation de la lumière relie les observations de supernovae à l’accélération de l’expansion, que le sujet interprète à l’aide d’une constante cosmologique.

On note $t_0$ l’instant présent. Les grandeurs portant l’indice $0$ sont évaluées à cette date. On conserve la normalisation arbitraire $a_0$ du facteur d’échelle.

## Partie 1 — Hubble : l’Univers est en expansion

### Q1

#### Solution

**a)** À la première émission, prise pour origine des temps, la galaxie se trouve à la distance $r$. À la seconde, elle se trouve à la distance $r+vT$. Les dates de réception sont donc $r/c$ et $T+(r+vT)/c$. Leur différence vaut

$$\boxed{T'=T\left(1+\frac vc\right)}$$

**b)** Deux crêtes successives jouent le rôle des deux impulsions. Comme $\lambda=cT$ et $\lambda'=cT'$, on obtient

$$\boxed{\lambda'\simeq\lambda\left(1+\frac vc\right)}$$

Le calcul classique identifie les temps de la source et de l’observateur. Pour la lumière, ce résultat vaut au premier ordre en $v/c$, pour une source proche en mouvement radial pratiquement uniforme avec $v\ll c$.

**c)** En retranchant $\lambda$ puis en divisant par $\lambda$, on trouve

$$\boxed{z\simeq\frac vc}$$

L’éloignement donne bien un décalage vers le rouge.

### Q2

#### Solution

**a)** Puisque $H_0$ est le rapport d’une vitesse à une longueur,

$$\boxed{[H_0]=\mathsf T^{-1}}$$

**b)** Un mégaparsec vaut $3{,}09\times10^{22}\,\mathrm m$. La conversion donne

$$H_0=\frac{70\times10^3}{3{,}09\times10^{22}}\,\mathrm{s^{-1}}$$

$$\boxed{H_0\simeq2\times10^{-18}\,\mathrm{s^{-1}}}$$

### Q3

#### Solution

À un même instant, on retranche les vitesses de deux galaxies entraînées par l’expansion, les axes restant parallèles.

$$\vec v_{A/O'}=\vec v_{A/O}-\vec v_{O'/O}$$

$$\vec v_{A/O'}=H_0\left(\overrightarrow{OA}-\overrightarrow{OO'}\right)$$

$$\boxed{\vec v_{A/O'}=H_0\overrightarrow{O'A}}$$

**La loi est identique en tout point et dans toute direction.** Elle ne désigne aucun centre privilégié.

### Q4

#### Solution

La coordonnée comobile $\vec\chi$ est constante. La dérivée de $\vec r=a\vec\chi$ est donc $\dot{\vec r}=\dot a\vec\chi$. En identifiant avec la loi (2), on obtient

$$\boxed{H(t)=\frac{\dot a(t)}{a(t)}}$$

## Partie 2 — Évolution du paramètre d’échelle $a(t)$ en cosmologie newtonienne

### Q5

#### Solution

Le champ newtonien dérive d’un potentiel et ses sources sont attractives. Les équations locales sont

$$\boxed{\vec\nabla\times\vec g=\vec 0}$$

$$\boxed{\vec\nabla\cdot\vec g=-4\pi G\rho}$$

### Q6

#### Solution

Avec la coupure sphérique à grande distance admise par l’énoncé, la symétrie impose $\vec g=g_r(r,t)\vec e_r$. Sur la sphère centrée en O passant par A, le théorème de Gauss donne

$$4\pi r^2g_r=-4\pi G M_r$$

$$M_r=\frac{4\pi}{3}\rho r^3$$

Les couches extérieures ne contribuent pas au champ en A. Dans le référentiel supposé galiléen, la masse $m$ se simplifie dans la deuxième loi de Newton. On en déduit

$$\boxed{\ddot{\vec r}=-\frac{4\pi G}{3}\rho\,\vec r}$$

Comme $\ddot{\vec r}=\ddot a\vec\chi$ pour la galaxie suivie,

$$\boxed{\ddot a=-\frac{4\pi G}{3}\rho a}$$

### Q7

#### Solution

La sphère de rayon $a(t)\chi$ accompagne le mouvement des galaxies. Aucune ne traverse sa frontière. En l’absence de création ou de perte de masse, **la masse intérieure $M_r$ reste constante**.

$$M_r=\frac{4\pi}{3}\chi^3\rho(t)a^3(t)$$

En comparant à l’instant présent,

$$\boxed{\rho(t)=\rho_0\left(\frac{a_0}{a(t)}\right)^3}$$

### Q8

#### Solution

Posons $C=8\pi G\rho_0a_0^3/3$. Les deux questions précédentes donnent $\ddot a=-C/(2a^2)$. En multipliant par $2\dot a$, on reconnaît une dérivée totale.

$$\frac{\mathrm d}{\mathrm dt}\left(\dot a^2-\frac C a\right)=0$$

$$\boxed{K=\dot a^2-\frac{8\pi G}{3}\frac{\rho_0a_0^3}{a}}$$

En multipliant cette égalité par $m\chi^2/2$ et en utilisant la masse intérieure constante de Q7, on trouve

$$\boxed{\frac{m\chi^2}{2}K=\frac12m\dot r^2-\frac{GmM_r}{r}}$$

Le premier terme est l’énergie cinétique de A, le second son énergie potentielle effective dans le champ de la masse intérieure, avec zéro à l’infini. **$K$ a le signe de l’énergie mécanique de ce mouvement radial.**

### Q9

#### Solution

Avec $\dot a_0=H_0a_0$, l’évaluation de la constante à l’instant présent donne

$$K=a_0^2\left(H_0^2-\frac{8\pi G}{3}\rho_0\right)$$

En divisant l’égalité de Q8 par $a^2$ et en substituant cette valeur, on obtient l’équation (3).

$$\boxed{\frac{\dot a^2}{a^2}-\frac{8\pi G}{3}\rho_0\frac{a_0^3}{a^3}=\frac{a_0^2}{a^2}\left(H_0^2-\frac{8\pi G}{3}\rho_0\right)}$$

### Q10

#### Solution

Pour $\rho_0=0$, l’accélération est nulle. La dérivée $\dot a$ garde sa valeur présente $H_0a_0$, d’où

$$\boxed{a(t)=a_0\left[1+H_0(t-t_0)\right]}$$

L’extrapolation vers le passé annule toutes les distances entre points comobiles à la date

$$\boxed{t'=t_0-\frac{1}{H_0}}$$

C’est l’origine de l’expansion dans ce modèle. Dans le vide strict, cette annulation du facteur d’échelle n’entraîne aucune divergence de la densité de matière.

On en déduit l’âge $T_0=t_0-t'$ d’un Univers vide, qui donne aussi la limite pour un Univers quasi vide.

$$\boxed{T_0=\frac{1}{H_0}}$$

En utilisant la fraction de Q2 avant arrondi et une année de $3{,}16\times10^7\,\mathrm s$, on obtient

$$\boxed{T_0\simeq1\times10^{10}\,\mathrm{ans}}$$

### Q11

#### Solution

D’après Q8, $\dot a^2=K+C/a$. Si $K<0$, ce carré ne peut rester positif ou nul que pour $a\leq C/(-K)$. D’après Q9, ce cas correspond à $\rho_0>\rho_c$, avec

$$\boxed{\rho_c=\frac{3H_0^2}{8\pi G}}$$

Pendant l’expansion, l’accélération reste négative et son module est au moins $C/(2a_{\max}^2)$, où $a_{\max}=C/(-K)$. La vitesse s’annule donc en temps fini et change de signe.

En reprenant la valeur non arrondie de $H_0$,

$$\boxed{\rho_c\simeq9\times10^{-27}\,\mathrm{kg\,m^{-3}}}$$

$$\frac{\rho_c}{m_p}\simeq5\,\mathrm{m^{-3}}$$

Cette densité moyenne correspond à la masse de **quelques protons par mètre cube**.

### Q12

#### Solution

À la densité critique, $K=0$. Sur la branche en expansion, on prend la racine positive de l’équation de Q8.

$$a^{1/2}\dot a=H_0a_0^{3/2}$$

Le membre de gauche est la dérivée de $2a^{3/2}/3$. En intégrant à partir de $t_0$, on trouve

$$\boxed{a(t)=a_0\left[1+\frac32H_0(t-t_0)\right]^{2/3}}$$

Le crochet s’annule à l’origine de l’expansion. L’âge actuel est donc

$$\boxed{T_0=\frac{2}{3H_0}}$$

$$\boxed{T_0\simeq9\times10^9\,\mathrm{ans}}$$

### Q13

#### Solution

Posons $x=a/a_0$, $\tau=H_0t$ et $\Omega_0=\rho_0/\rho_c$. La dérivée temporelle de $a$ vaut $a_0H_0\,\mathrm dx/\mathrm d\tau$. Après multiplication de (3) par $x^2/H_0^2$, il vient

$$\boxed{\left(\frac{\mathrm dx}{\mathrm d\tau}\right)^2=1-\Omega_0+\frac{\Omega_0}{x}}$$

À $\tau_0=H_0t_0$, le facteur réduit et sa dérivée par rapport à $\tau$ valent tous deux 1.

### Q14

#### Solution

**a)** Le signe de $K$ est celui de $1-\Omega_0$. Si $\Omega_0<1$, la vitesse d’expansion reste minorée par une constante positive. Pour $\Omega_0=1$, la solution de Q12 croît encore indéfiniment. L’Univers est donc **ouvert pour $\Omega_0\leq1$** au sens de l’énoncé. L’énergie mécanique de A est positive ou nulle, avec vitesse asymptotique nulle au seuil.

Si $\Omega_0>1$, l’énergie est négative. La galaxie est liée et **l’Univers est fermé**. En annulant le membre de droite de Q13, on obtient

$$\boxed{x_{\max}=\frac{\Omega_0}{\Omega_0-1}}$$

**b)** Au maximum atteint à $t_m$, la vitesse est nulle et l’accélération strictement négative. La contraction commence. Le changement $t\mapsto 2t_m-t$ change le signe de $\dot a$ et préserve son carré dans (3). Il préserve aussi l’équation de Q6 avec la densité de Q7.

À chaque valeur de $a$ sous le maximum, les vitesses de montée et de descente sont donc opposées, de même module $\sqrt{K+C/a}$. Le temps pour parcourir un même intervalle d’échelle est identique dans les deux sens. Ainsi, pour toute durée $s$ mesurée depuis le maximum et avant la singularité,

$$\boxed{a(t_m+s)=a(t_m-s)}$$

Entre $a=0$ et aujourd’hui, la durée est finie. En effet, sur $0<x\leq1$, la vitesse réduite d’expansion vaut au moins 1 d’après Q13. Si $t'$ est la date initiale, le retour à zéro se produit donc à la date future

$$\boxed{t''=2t_m-t'}$$

La densité diverge alors comme $a^{-3}$.

**c)** D’après Q6, pour toute densité de matière strictement positive et tant que $a>0$,

$$\boxed{\ddot a<0}$$

L’attraction gravitationnelle ralentit l’expansion, même si elle ne suffit pas à l’arrêter. Dans le vide, $\ddot a=0$.

**d)** La figure 3 porte en abscisse $H_0(t-t_0)$. La distance horizontale de l’origine au premier zéro de chaque courbe mesure donc $H_0T_0$. Les zéros se rapprochent du présent lorsque la densité augmente.

Les lectures approchées de l’âge réduit, à un chiffre significatif, sont les suivantes.

- Pour $\Omega_0=0$, la droite en tirets donne $H_0T_0=1$.
- Pour $\Omega_0=0{,}5$, la courbe en traits mixtes donne $H_0T_0\simeq0{,}8$.
- Pour $\Omega_0=1$, la courbe en trait plein donne $H_0T_0\simeq0{,}7$.
- Pour $\Omega_0=3$, la courbe en pointillés donne $H_0T_0\simeq0{,}5$.

En séparant les variables sur la branche croissante de Q13, on retrouve cette dépendance.

$$H_0T_0=\int_0^1\frac{\mathrm dx}{\sqrt{1+\Omega_0(1/x-1)}}$$

Pour $0<x<1$, l’intégrande décroît avec $\Omega_0$. **À $H_0$ fixé, plus l’Univers est dense, plus son âge estimé est court.** Un freinage plus fort implique une expansion passée plus rapide pour aboutir à la même vitesse présente.

## Partie 3 — De quoi est constitué l’Univers ?

## 3.1 — La matière baryonique et la matière noire

### Q15

#### Solution

Les deux composantes se comportent comme de la matière non relativiste. Leurs contributions s’ajoutent.

$$\Omega_M=\Omega_B+\Omega_{\mathrm{DM}}$$

Avec les valeurs $0{,}05$ et $0{,}26$ du sujet,

$$\boxed{\Omega_M\simeq0{,}3}$$

Cette valeur est inférieure à 1. **L’Univers contenant uniquement ces deux composantes est ouvert** d’après Q14.

### Q16

#### Solution

La conservation de la masse en Q7 donne $\rho_0a_0^3/a=\rho(t)a^2$. En reportant dans Q8 et en divisant par $a^2$, on retrouve (5).

$$\boxed{\frac{\dot a^2}{a^2}=\frac{8\pi G}{3}\rho(t)+\frac K{a^2}}$$

## 3.2 — Influence de la matière relativiste et du rayonnement sur l’équation de Friedmann-Lemaître

Pour la suite, l’énoncé conserve la forme (5) et y introduit la densité totale d’énergie divisée par $c^2$. Le terme $K/a^2$ est alors lié à la courbure de l’espace.

## Partie 4 — Thermodynamique de l’Univers

### Q17

#### Solution

Le volume comobile $V=4\pi a^3\chi^3/3$ contient l’énergie interne $U=uV$. L’évolution est adiabatique. À l’équilibre mécanique local, le seul travail reçu est celui des forces de pression. Le premier principe s’écrit

$$\mathrm d(uV)=-P\,\mathrm dV$$

Après développement,

$$V\dot u+(u+P)\dot V=0$$

Or $\dot V/V=3\dot a/a$, donc

$$\boxed{\dot u+3\frac{\dot a}{a}(u+P)=0}$$

### Q18

#### Solution

L’équivalence masse-énergie donne $u=\rho c^2$. La célérité $c$ étant constante, on divise la relation de Q17 par $c^2$ pour obtenir (6).

$$\boxed{\dot\rho+3\frac{\dot a}{a}\left(\rho+\frac{P}{c^2}\right)=0}$$

### Q19

#### Solution

La masse de matière non relativiste se conserve dans le volume comobile. En dérivant $\rho_Ma^3=\rho_{M0}a_0^3$, on obtient

$$a^3\dot\rho_M+3a^2\dot a\,\rho_M=0$$

$$\boxed{\dot\rho_M=-3\frac{\dot a}{a}\rho_M}$$

### Q20

#### Solution

On applique (6) à la matière non relativiste supposée sans échange d’énergie avec les autres composantes. En retranchant le bilan de Q19, il reste

$$3\frac{\dot a}{a}\frac{P_M}{c^2}=0$$

En phase d’expansion, et par continuité en un éventuel instant de retournement,

$$\boxed{P_M=0}$$

C’est l’approximation de matière froide, où l’on néglige l’agitation thermique devant l’énergie de masse.

## Partie 5 — Le rayonnement et la matière relativiste

### Q21

#### Solution

Pour $N$ particules d’un gaz parfait monoatomique classique, les trois degrés de liberté de translation donnent, hors énergie de masse,

$$U=\frac32Nk_BT$$

La loi des gaz parfaits est $PV=Nk_BT$. En éliminant la température et en posant $u=U/V$, il vient

$$\boxed{P=\frac23u}$$

Pour le rayonnement, $P_{\mathrm{em}}=u_{\mathrm{em}}/3$. À densités d’énergie égales, **la pression du gaz est le double de celle du rayonnement**.

### Q22

#### Solution

En l’absence d’échange avec les autres constituants, le rayonnement vérifie (6) avec $P_{\mathrm{em}}=\rho_{\mathrm{em}}c^2/3$. D’où

$$\dot\rho_{\mathrm{em}}+4\frac{\dot a}{a}\rho_{\mathrm{em}}=0$$

En multipliant par $a^4$, on reconnaît la dérivée de $a^4\rho_{\mathrm{em}}$. Ainsi

$$\boxed{\rho_{\mathrm{em}}(t)=\rho_{\mathrm{em}0}\left(\frac{a_0}{a(t)}\right)^4}$$

La densité d’énergie $u_{\mathrm{em}}$ suit la même loi.

### Q23

#### Solution

Les neutrinos sont assimilés au rayonnement par hypothèse. La densité $\rho_R$ suit donc la loi de Q22. On insère dans (5) la somme de cette densité et de celle de la matière non relativiste.

$$\boxed{\frac{\dot a^2}{a^2}=\frac{8\pi G}{3}\left[\rho_{M0}\left(\frac{a_0}{a}\right)^3+\rho_{R0}\left(\frac{a_0}{a}\right)^4\right]+\frac{K}{a^2}}$$

### Q24

#### Solution

En multipliant l’équation précédente par $a^2$, on obtient

$$\dot a^2=\frac{8\pi G}{3}\left(\frac{\rho_{M0}a_0^3}{a}+\frac{\rho_{R0}a_0^4}{a^2}\right)+K$$

On dérive par rapport au temps. Le terme constant disparaît. En expansion, $\dot a>0$, donc on peut diviser par $2a\dot a$. Les lois de dilution donnent alors

$$\boxed{\frac{\ddot a}{a}=-\frac{4\pi G}{3}\left(\rho_M+2\rho_R\right)}$$

Les densités sont positives ou nulles. **Dès que l’une d’elles est non nulle, l’expansion est ralentie**, quel que soit $K$.

## Partie 6 — L’énergie noire

## 6.1 — Mesure du paramètre de décélération

### Q25

#### Solution

**a)** À l’instant $t$, la séparation physique est le produit de $a(t)$ par la valeur absolue de la différence des coordonnées comobiles. Comme $\mathrm d\chi<0$ vers O,

$$\boxed{A_nA_{n+1}=-a(t)\,\mathrm d\chi}$$

**b)** La lumière parcourt localement cette distance à la célérité $c$. Pendant la traversée, la séparation varie d’une quantité de l’ordre de $|\dot a\,\mathrm d\chi|\,\mathrm dt$, donc du second ordre. Au premier ordre,

$$\boxed{c\,\mathrm dt=-a(t)\,\mathrm d\chi}$$

**c)** Pendant le trajet de $t_1$ à $t_2$, la coordonnée du photon passe de $\chi_A$ à zéro. En intégrant,

$$\int_{\chi_A}^{0}\mathrm d\chi=-c\int_{t_1}^{t_2}\frac{\mathrm dt}{a(t)}$$

$$\boxed{\chi_A=c\int_{t_1}^{t_2}\frac{\mathrm dt}{a(t)}}$$

### Q26

#### Solution

Notons $a_1=a(t_1)$ et $a_2=a(t_2)$.

**a)** Les deux impulsions parcourent la même distance comobile. En retranchant leurs relations (8), on obtient

$$\int_{t_1}^{t_1+\delta t_1}\frac{\mathrm dt}{a(t)}=\int_{t_2}^{t_2+\delta t_2}\frac{\mathrm dt}{a(t)}$$

Le facteur d’échelle varie de façon négligeable sur chacun de ces deux courts intervalles. Il vient

$$\boxed{\frac{\delta t_2}{\delta t_1}=\frac{a_2}{a_1}}$$

**b)** Pour deux crêtes successives, les intervalles sont les périodes locales. En multipliant chacune par $c$, on obtient

$$\boxed{\lambda'=\lambda\frac{a_2}{a_1}}$$

**c)** Pour deux points comobiles quelconques séparés de $\Delta\chi$, leur distance physique $D(t)=a(t)|\Delta\chi|$ est multipliée par $a_2/a_1$. Ainsi

$$\boxed{\frac{\lambda'}{\lambda}=\frac{D(t_2)}{D(t_1)}}$$

La longueur d’onde se dilate dans le même rapport que les distances de l’Univers.

**d)** L’énergie d’un photon est $E=hc/\lambda$. Pour une réception aujourd’hui, $t_2=t_0$, ce qui donne

$$\boxed{\frac{E'}{E}=\frac{a_1}{a_0}}$$

**e)** Sans création ni absorption, le nombre moyen de photons dans un volume comobile du rayonnement homogène se conserve. Leur densité numérique décroît comme $a^{-3}$ et leur énergie individuelle comme $a^{-1}$. Leur produit donne

$$\boxed{u_{\mathrm{em}}\propto a^{-4}}$$

On retrouve la dilution établie en Q22.

**f)** Par définition, $1+z=\lambda'/\lambda$. En appliquant le résultat de b) à la réception aujourd’hui, on trouve (9).

$$\boxed{1+z=\frac{a_0}{a(t_1)}}$$

### Q27

#### Solution

**a)** L’énergie émise pendant $\delta t_1$ vaut $N\bar E$. La luminosité est donc

$$\boxed{L=\frac{N\bar E}{\delta t_1}}$$

**b)** En l’absence d’absorption, pour une émission isotrope, les photons se répartissent uniformément sur la sphère de rayon $R=a_2\chi_A$ représentée figure 5. Le flux reçu vaut

$$\boxed{p_s=\frac{N\bar E'}{4\pi R^2\delta t_2}}$$

D’après Q26, $\bar E'/\bar E=a_1/a_2$ et $\delta t_1/\delta t_2=a_1/a_2$. La diminution de l’énergie des photons et celle de leur cadence d’arrivée se cumulent.

$$\boxed{p_s=\frac{L}{4\pi a^2(t_2)\chi_A^2}\left(\frac{a(t_1)}{a(t_2)}\right)^2}$$

**c)** La luminosité intrinsèque étant connue, la mesure de $p_s$ fixe l’unique distance positive

$$\boxed{d_L=\sqrt{\frac{L}{4\pi p_s}}}$$

À la réception aujourd’hui, la comparaison avec b) et la relation (9) donnent

$$\boxed{d_L=a_0\chi_A(1+z)}$$

On en déduit la distance actuelle, puis celle à l’émission, plus petite d’un facteur $1+z$.

$$\boxed{OA(t_0)=\frac{d_L}{1+z}}$$

$$\boxed{OA(t_1)=\frac{d_L}{(1+z)^2}}$$

## 6.2 — La constante cosmologique et l’énergie noire

### Q28

#### Solution

**a)** Dans (10), $\Lambda c^2/3$ a la même dimension que $H^2$, soit l’inverse d’un temps au carré. Par conséquent,

$$\boxed{[\Lambda]=\mathsf L^{-2}}$$

**b)** On identifie le terme supplémentaire à celui d’une densité de masse dans (5).

$$\frac{8\pi G}{3}\rho_\Lambda=\frac{\Lambda c^2}{3}$$

$$\boxed{\rho_\Lambda=\frac{\Lambda c^2}{8\pi G}}$$

**c)** La densité d’énergie s’en déduit en multipliant cette densité de masse par $c^2$.

$$\boxed{u_\Lambda=\frac{\Lambda c^4}{8\pi G}}$$

### Q29

#### Solution

**a)** Puisque $\Lambda$, $G$ et $c$ sont constants, les densités de Q28 sont indépendantes du temps.

$$\boxed{\dot u_\Lambda=0}$$

La densité d’énergie du vide ne se dilue donc pas. L’énergie contenue dans un volume comobile est proportionnelle à $a^3$.

**b)** Par rapport à Q24, l’équation pour $\dot a^2$ comporte le terme supplémentaire $\Lambda c^2a^2/3$. En dérivant et en divisant par $2a\dot a$ en phase d’expansion, on obtient

$$\frac{\ddot a}{a}=-\frac{4\pi G}{3}(\rho_M+2\rho_R)+\frac{\Lambda c^2}{3}$$

Avec la densité critique de Q11 et l’identification de Q28,

$$\frac{\ddot a_0}{a_0H_0^2}=\Omega_\Lambda-\frac{\Omega_M}{2}-\Omega_R$$

L’accélération actuelle exige donc

$$\boxed{\Omega_\Lambda>\frac{\Omega_M}{2}+\Omega_R}$$

Les autres densités étant positives, **$\Lambda$ est strictement positive**. La valeur $0{,}69$ donnée pour $\Omega_\Lambda$ satisfait largement l’inégalité, même à la borne haute de la contribution des neutrinos. En effet, la somme $\Omega_R=\Omega_{\mathrm{em}}+\Omega_\nu$ reste inférieure à $2\times10^{-2}$. Le seuil est donc voisin de $0{,}2$.

**c)** Le premier principe appliqué au vide dans un volume comobile donne $\mathrm d(u_\Lambda V)=-P_\Lambda\,\mathrm dV$. Comme $u_\Lambda$ est constante,

$$\boxed{P_\Lambda=-u_\Lambda}$$

La pression du vide est négative et vaut $-\rho_\Lambda c^2$.

**d)** Pour la galaxie A, $\ddot{\vec r}=(\ddot a/a)\vec r$. La contribution du vide à son accélération relative à O est donc

$$\boxed{\vec g_\Lambda=\frac{\Lambda c^2}{3}\vec r}$$

Elle est dirigée de O vers A. **L’effet gravitationnel de l’énergie noire est répulsif.**

## Bilan

La gravitation de la matière seule ralentit l’expansion. Dans ce modèle, la densité critique sépare les mouvements liés des expansions indéfinies. Le rayonnement se dilue plus vite que la matière et renforce le ralentissement à densité de masse égale.

La mesure conjointe du décalage spectral et du flux d’une source de luminosité connue renseigne sur deux époques de l’expansion. L’accélération actuelle rapportée dans le sujet exige une contribution supplémentaire. Une constante cosmologique positive, de densité d’énergie constante et de pression opposée à cette densité, en rend compte lorsque le seuil de Q29 est franchi.
