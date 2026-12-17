# ENS MP — Physique MPI 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve commune aux ENS de Paris, Lyon et Cachan dure cinq heures et autorise les calculatrices. Intitulée « Ouverture à la physique des instabilités », elle comporte 68 questions réparties en trois problèmes indépendants. Les questions 1 à 19 étudient l’excitation paramétrique d’un oscillateur, d’abord électrique puis mécanique. Les questions 20 à 46 portent sur le bilan thermique et les points de fonctionnement d’une lampe fer-hydrogène. Les questions 47 à 68 traitent de la solidification et de l’instabilité de forme de Mullins-Sekerka.

## Première partie — Étude d’une instabilité paramétrique

## I. Origine physique de l’instabilité

## A. Approche qualitative

### Q1

#### Solution

Pour le condensateur plan, $C(e)=\varepsilon_0 S/e=C_0 e_0/e$. À charge fixée, son énergie vaut

$$\mathcal U_{\rm el}(e,q)=\frac{q^2}{2 C_0}\frac{e}{e_0}$$

La variation lors de l’écartement des armatures de $e_{\min}=e_0(1-\epsilon)$ à $e_{\max}=e_0(1+\epsilon)$ est donc

$$\boxed{\Delta\mathcal U_{\rm el}=\frac{\epsilon q(t)^2}{C_0}}$$

### Q2

#### Solution

**La variation est nulle pour $q(t)=0$.** L’énergie électrostatique est nulle avant et après le saut. Le courant dans la bobine est continu pendant la commutation, donc l’énergie magnétique est également inchangée.

### Q3

#### Solution

Un rapprochement à charge fixée fait diminuer l’énergie de $\epsilon q^2/C_0$ en valeur absolue, sauf à charge nulle. En synchronisant l’étape CD avec un zéro de $q$, on peut revenir à $e_{\min}$ **sans rendre l’énergie acquise à l’écartement AB**. Cet écartement a lieu en un extremum de $q$, où l’apport est maximal pour l’oscillation considérée.

### Q4

#### Solution

Soit $E_n$ l’énergie juste avant le $n$-ième écartement. Le courant étant nul à l’extremum de charge, l’énergie est alors entièrement électrostatique et le saut la multiplie par

$$R=\frac{1+\epsilon}{1-\epsilon}$$

La décharge entre B et C convertit $R E_n$ en énergie magnétique. Au retour CD, $\mathcal U_{\rm el}$ reste nulle. Pendant DE l’énergie revient intégralement au condensateur, si bien que $E_{n+1}=R E_n$. On obtient, **à chaque extremum, une crête rehaussée par un saut vertical**, suivie d’une descente jusqu’à zéro au milieu du créneau. Entre deux commutations, l’arc est un morceau de cosinus carré ou de sinus carré. En notant $t_B$ l’instant de AB et $t_D$ l’instant de CD, et en posant $\omega_\pm=\sqrt{(1\pm\epsilon)/(LC_0)}$, on trace

$$\mathcal U_{\rm el}(t)=R E_n\cos^2\!\bigl(\omega_+(t-t_B)\bigr)$$

entre B et C, puis

$$\mathcal U_{\rm el}(t)=R E_n\sin^2\!\bigl(\omega_-(t-t_D)\bigr)$$

entre D et E. Ainsi, sur la figure 1 b, les valeurs aux points A, B, C, D et E sont respectivement $E_n$, $R E_n$, $0$, $0$ et $R E_n$. Les crêtes suivent une enveloppe géométrique croissante.

### Q5

#### Solution

Prolongeons d’abord le créneau à rapport cyclique $1/2$ de la figure 1, avec montée à un extremum initial de $q$. Pour repérer les commutations, on se sert de la période $T_0$ à l’ordre dominant en $\epsilon$.

| Période du créneau | Retour à $e_{\min}$ | Tracé de $\mathcal U_{\rm el}$ sur un créneau |
|---|---|---|
| $T_0$ | À $T_0/2$, sur une crête | Saut de $E_n$ à $R E_n$, puis un lobe de cette hauteur. Saut descendant à $E_n$, puis un lobe de hauteur $E_n$. Les deux sauts se compensent à cet ordre. |
| $3T_0/2$ | À $3T_0/4$, à un zéro de $\mathcal U_{\rm el}$ | Saut de $E_n$ à $R E_n$, un lobe complet et un demi-lobe descendant, raccord continu en zéro, puis un demi-lobe montant et un lobe complet. Les crêtes suivantes sont relevées d’un facteur $R$ par créneau. |

Si l’on impose au contraire que **tout retour ait lieu à un zéro de $q$**, on peut omettre des commutations pour espacer les montées de deux ou trois demi-périodes. Par exemple, on revient à $e_{\min}$ au premier zéro après la montée et on y demeure jusqu’à l’extremum sélectionné. Dans ce cas, pour les deux périodes, le tracé contient respectivement deux ou trois lobes entre deux sauts montants, l’énergie est continue au retour et $E_{n+1}=R E_n$. Les durées exactes entre extrema et zéros s’obtiennent avec $\omega_+$ et $\omega_-$, selon le plateau. La période seule ne fixe pas la phase du retour.

## B. Mise en œuvre expérimentale

### Q6

#### Solution

La sortie du multiplieur alimente la branche $(L,r)$ et le condensateur. L’entrée du multiplieur n’absorbe aucun courant. Avec $i=\dot q$ dirigé vers l’armature de potentiel $u=q/C$, la loi des mailles donne

$$L\ddot q+r\dot q+\frac{q}{C}=u_s$$

Or $u_s=-k U_e \cos(\omega_e t)q/C$. En identifiant les coefficients après division par $L$,

$$\boxed{\ddot q+2\lambda\omega_0\dot q+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)q=0}$$

Ici $\omega_0=1/\sqrt{LC}$, $\lambda=r/(2L\omega_0)$ et $f=k U_e/2$.

## II. Instabilité paramétrique du grand encensoir de Saint-Jacques de Compostelle

## A. Équation de Mathieu

### Q7

#### Solution

Le référentiel $\mathcal R'$ est en translation d’accélération $\ddot h\,\vec e_z$. La force d’inertie d’entraînement est $-m\ddot h\,\vec e_z$.

Elle se combine avec le poids $mg_0\vec e_z$ en un champ effectif suivant $\vec e_z$, d’intensité algébrique $g(t)=g_0-\ddot h(t)$.

Comme $\ddot h=-\omega_e^2h$, on obtient

$$\boxed{g(t)=g_0+\omega_e^2h(t)}$$

La tension du fil est radiale. La projection tangentielle donne $\ell\ddot\theta=-g(t)\sin\theta$, équation d’un pendule dans ce champ.

### Q8

#### Solution

En remplaçant $h(t)$ par $h_0\cos(\omega_e t)$ dans le résultat précédent,

$$\boxed{\ddot\theta+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)\sin\theta=0}$$

On identifie $\omega_0=\sqrt{g_0/\ell}$ et $f=h_0\omega_e^2/(2g_0)$, sans dimension.

### Q9

#### Solution

Au démarrage, $|\theta|\ll 1$, donc $\sin\theta=\theta+O(\theta^3)$. Au premier ordre,

$$\boxed{\ddot\theta+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)\theta=0}$$

## B. Diagramme de stabilité des solutions

### Q10

#### Solution

Avec $\omega=\omega_e/2$ et $\Omega=\omega/\omega_0$, écrivons $\theta=e^{\mu\omega_0 t}(a\cos\omega t+b\sin\omega t)$. Les produits trigonométriques se développent ainsi.

$$2\cos(2\omega t)\cos(\omega t)=\cos(3\omega t)+\cos(\omega t)$$

$$2\cos(2\omega t)\sin(\omega t)=\sin(3\omega t)-\sin(\omega t)$$

En éliminant la composante à $3\omega$, les coefficients de $\cos\omega t$ et $\sin\omega t$ donnent

$$
\begin{pmatrix}
1-\Omega^2+\mu^2+f & 2\mu\Omega \\
-2\mu\Omega & 1-\Omega^2+\mu^2-f
\end{pmatrix}
\begin{pmatrix}a\\ b\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}
$$

Le déterminant doit s’annuler. En développant $(1-\Omega^2+\mu^2)^2-f^2+4\mu^2\Omega^2$, on obtient

$$\boxed{\mu^4+2(\Omega^2+1)\mu^2+(\Omega^2-1)^2-f^2=0}$$

### Q11

#### Solution

Les deux racines en $X=\mu^2$ sont

$$X_\pm=-(1+\Omega^2)\pm\sqrt{4\Omega^2+f^2}$$

$X_-$ est négative et seule $X_+$ peut être positive. Dans ce cas, $\mu=+\sqrt{X_+}$ donne une perturbation qui croît exponentiellement. Or $\sqrt{4\Omega^2+f^2}>1+\Omega^2$ équivaut à

$$\boxed{f^2>(1-\Omega^2)^2}$$

L’égalité correspond à l’exposant nul qui repère le seuil.

### Q12

#### Solution

Dans le plan demandé, $\Omega$ est en abscisse et $f$ en ordonnée. Dans le demi-plan $f\geq 0$, la frontière est

$$\boxed{f_c(\Omega)=|1-\Omega^2|}$$

On trace l’arc $1-\Omega^2$ décroissant jusqu’au point $(1,0)$, puis l’arc $\Omega^2-1$ croissant. **L’intérieur de la langue d’instabilité est au-dessus de la frontière**. Sous la courbe, la troncature à la fondamentale ne donne pas de croissance exponentielle, et sur la courbe on est au seuil. Le calcul concerne le voisinage de $\Omega=1$ et les faibles $f$.

```text
f
↑       zone instable
│  ╲              ╱
│    ╲           ╱    f_c
│      ╲       ╱
│ stable ╲   ╱ stable
└──────────●──────────→ Ω
           1
```

### Q13

#### Solution

**À la résonance paramétrique $\omega_e=2\omega_0$, toute excitation non nulle rend l’équilibre instable** dans le modèle sans dissipation puisque $f_c(1)=0$. Pour $f\ll1$, le taux de croissance à cette pulsation vaut $\mu\omega_0\simeq f\omega_0/2$. Hors résonance, l’excitation doit dépasser $f_c(\Omega)=|1-\Omega^2|$. À fréquence fixée, dépasser davantage ce seuil augmente le taux de croissance, comme l’indique $X_+$.

### Q14

#### Solution

Puisque $\omega_e=2\omega_0(1+\epsilon)$, on a $\Omega=1+\epsilon$ et $f_c=|2\epsilon+\epsilon^2|\simeq2|\epsilon|$. La zone instable est à l’ordre dominant $-f/2<\epsilon<f/2$. Sa largeur totale en pulsation d’excitation, autour de $\omega_e=2\omega_0$, est donc

$$\boxed{\Delta\omega_e\simeq 2f\omega_0}$$

Si la largeur est exprimée avec la variable $\omega=\omega_e/2$ introduite en Q10, elle est $\Delta\omega\simeq f\omega_0$ autour de $\omega=\omega_0$.

### Q15

#### Solution

Avec les phases nulles, en substituant $\theta=\theta_0\cos\omega t+\theta_1\cos3\omega t$ et en négligeant le terme à $5\omega$, la projection sur $\cos3\omega t$ donne

$$(\omega_0^2-9\omega^2)\theta_1+f\omega_0^2\theta_0=0$$

D’où

$$\boxed{\frac{\theta_1}{\theta_0}=\frac{f}{9\Omega^2-1}}$$

Près de la résonance, le dénominateur vaut environ $8$. À amplitude $\theta_0$ fixée, $\theta_1$ est donc du même ordre que $f$, en prenant $\theta_0$ comme unité d’amplitude.

Le terme réinjecté dans l’équation de la fondamentale, $f\omega_0^2\theta_1$, est en $O(f^2\omega_0^2\theta_0)$, d’où la validité de la troncature au premier ordre en $f$.

## C. Introduction d’un terme de dissipation

### Q16

#### Solution

Le moment d’inertie par rapport à l’axe de rotation passant par $O'$ est $m\ell^2$. Le moment résistant divisé par $m\ell^2$ vaut $-2\lambda\omega_0\dot\theta$ sur cet axe. Le théorème du moment cinétique dans $\mathcal R'$, avec le poids effectif de Q7, mène après linéarisation à

$$\boxed{\ddot\theta+2\lambda\omega_0\dot\theta+\omega_0^2\bigl(1+2f\cos(\omega_e t)\bigr)\theta=0}$$

### Q17

#### Solution

On reprend les deux amplitudes $a,b$ de Q10. La dérivée due au frottement modifie le coefficient diagonal commun en $A(\mu)=1-\Omega^2+\mu^2+2\lambda\mu$ et le module du coefficient hors diagonale en $B(\mu)=2\Omega(\mu+\lambda)$. Le déterminant nul donne

$$f^2=A(\mu)^2+B(\mu)^2$$

Le second membre croît pour $\mu\geq 0$ puisque sa dérivée vaut $4(\mu+\lambda)(1+\Omega^2+\mu^2+2\lambda\mu)>0$. Le seuil d’apparition d’une racine réelle positive est atteint pour $\mu=0$, d’où

$$\boxed{f_c^2=(1-\Omega^2)^2+4\Omega^2\lambda^2}$$

### Q18

#### Solution

À $f$ fixé, le seuil est relevé par la dissipation, donc la zone instable se resserre. En posant $\epsilon=\Omega-1$ et en considérant un régime faiblement dissipatif, $f_c^2\simeq4(\epsilon^2+\lambda^2)$ à l’ordre dominant près de $\Omega=1$. Pour $f>2\lambda$, cela donne la largeur, dans la variable $\Omega$,

$$\boxed{\Delta\Omega\simeq\sqrt{f^2-4\lambda^2}}$$

Sans dissipation, elle valait $f$. Pour $f<2\lambda$, ce modèle local au premier ordre ne prévoit aucune bande instable près de la résonance.

### Q19

#### Solution

La frontière est la courbe $f_c$ de Q17, au-dessus de celle de Q12 pour $\Omega>0$. Le creux anguleux de Q12 est remplacé par un minimum arrondi situé à une hauteur positive.

Pour $\lambda<1/\sqrt{2}$, la dérivée de $f_c^2$ est $4\Omega(\Omega^2-1+2\lambda^2)$. Le creux se place donc en $\Omega_*=\sqrt{1-2\lambda^2}$, à la hauteur $f_c(\Omega_*)=2\lambda\sqrt{1-\lambda^2}$. En particulier, $f_c(1)=2\lambda$.

```text
f
↑                 zone instable
│  ╲                             ╱
│    ╲                         ╱
│      ╲_____________________╱     frontière f_c
│          zone stable
└─────────────────┬──────────────→ Ω
                  Ω*
```

**Une excitation finie est nécessaire même à proximité de la résonance.** Sous la frontière la perturbation est amortie, sur la frontière le mode au seuil est neutre, et au-dessus il croît. Si $\lambda\geq1/\sqrt{2}$, la formule tronquée donne une frontière croissante pour $\Omega\geq 0$, de minimum $1$, hors du domaine d’excitation faible étudié.

## Deuxième partie — Étude d’une lampe fer-hydrogène

## I. Cas où la résistance est indépendante de $T$

## A. Établissement de l’équation d’évolution

### Q20

#### Solution

Pour un métal à température ambiante, des ordres de grandeur usuels, compatibles avec le cas du fer, sont

$$\gamma\sim 10^7\,\mathrm{S\,m^{-1}}$$

$$\lambda\sim 10^2\,\mathrm{W\,m^{-1}\,K^{-1}}$$

### Q21

#### Solution

La loi de Fourier relie la densité de flux thermique conductif $\mathbf j_{\mathrm{cd}}$ au gradient de la température.

$$\boxed{\mathbf j_{\mathrm{cd}}=-\lambda\nabla T}$$

La loi d’Ohm locale dans un conducteur isotrope au repos relie la densité de courant $\mathbf j$ au champ électrique $\mathbf E$.

$$\boxed{\mathbf j=\gamma\mathbf E}$$

### Q22

#### Solution

La densité de courant uniforme sur la section vaut $\mathbf j=(I/A)\mathbf e_x$. La puissance électrique volumique reçue est $\mathbf j\cdot\mathbf E$. On intègre sur la tranche de volume $A\,\mathrm dx$ et sur la durée $\mathrm dt$.

$$\boxed{\delta^2 W=\frac{I^2}{\gamma A}\,\mathrm dx\,\mathrm dt}$$

### Q23

#### Solution

Sur la tranche $[x,x+\mathrm dx]$, la capacité thermique est $\mu c A\,\mathrm dx$ et le bilan d’énergie par unité de longueur s’écrit

$$\mu c A\,\partial_t T=-A\,\partial_x j_{\mathrm{cd}}-2\pi a h(T-T_e)+\frac{\rho I^2}{A}$$

Ici $j_{\mathrm{cd}}=-\lambda\partial_x T$ est la composante axiale signée. Son terme dans le bilan provient de la différence des puissances conductives aux deux extrémités. L’échange radiatif et convectif sort par la surface latérale $2\pi a\,\mathrm dx$. En divisant le bilan par $\mu c A$, on obtient

$$\boxed{\partial_t T=D\,\partial_x^2 T-\alpha(T-T_e)+\beta\rho I^2}$$

$$D=\frac{\lambda}{\mu c}$$

$$\alpha=\frac{2h}{\mu c a}$$

$$\beta=\frac{1}{\mu c A^2}$$

## B. Étude du régime stationnaire

## Profil de température en régime stationnaire

### Q24

#### Solution

La solution particulière constante pour $T-T_e$ vaut $\beta\rho I^2/\alpha$. L’équation homogène associée admet des solutions en $\exp(\pm x/\delta)$, où $\delta=\sqrt{D/\alpha}$. Ainsi

$$\boxed{\delta=\sqrt{\frac{\lambda a}{2h}}}$$

La température reste bornée à l’infini, donc l’exponentielle croissante est éliminée. La condition $T(0)=T_e$ fixe le coefficient de l’exponentielle décroissante.

$$\boxed{T(x)=T_e+\frac{\beta\rho I^2}{\alpha}(1-\mathrm e^{-x/\delta})}$$

### Q25

#### Solution

Pour $I\ne 0$, le profil de $T-T_e$ part de zéro, croît avec une pente initiale $(T_\ell-T_e)/\delta$, est concave vers le bas et tend asymptotiquement vers $T_\ell-T_e$. À $x=\delta$, il atteint la fraction $1-\mathrm e^{-1}$ du plateau.

$$\boxed{T_\ell=T_e+\frac{\rho I^2}{2\pi^2a^3h}}$$

```text
T − Tₑ
  ↑
  │ · · · · · · · · · · ·  Tℓ − Tₑ
  │             ╭────────
  │        ╭────╯
  │    ╭───╯
  │ ╭──╯
  ●─────────────────────→ x
```

Pour $I=0$, le profil est identiquement nul.

### Q26

#### Solution

Le débit thermique conductif algébrique à travers une section droite vaut

$$A j_{\mathrm{cd}}(x)=-\frac{A\lambda(T_\ell-T_e)}{\delta}\,\mathrm e^{-x/\delta}$$

Il est dirigé vers le contact froid et sa valeur absolue décroît avec $x$. **Le débit conductif n’est donc pas conservé** pour $I\ne 0$. Le bilan stationnaire compense sa variation par la différence entre production Joule et perte thermique latérale. Loin du contact, ces deux termes se compensent localement.

## Mise en évidence du caractère dissipatif du système. Création d’entropie

### Q27

#### Solution

En régime stationnaire, l’entropie de la tranche fixe est indépendante du temps. Le second principe donne, en comptant positivement l’entropie d’échange nette reçue,

$$\boxed{\delta^2S_c=-\delta^2S_{\mathrm{ech}}}$$

### Q28

#### Solution

À la section d’abscisse $x$, le flux entrant algébrique vaut $A j_{\mathrm{cd}}(x)$. À travers cette section interne au filament, la température est continue et vaut $T(x)$.

$$\boxed{\delta S_{\mathrm{ech}}^e=\frac{A j_{\mathrm{cd}}(x)}{T(x)}\,\mathrm dt}$$

### Q29

#### Solution

Le flux sortant algébrique de la face droite s’évalue en $x+\mathrm dx$ à la température locale de cette face. Le flux latéral est compté à la température $T_e$ du milieu extérieur pour inclure dans $\delta^2S_c$ l’irréversibilité du transfert à l’interface, comme dans le bilan demandé.

$$\boxed{\delta S_{\mathrm{ech}}^s=\left[\frac{A j_{\mathrm{cd}}(x+\mathrm dx)}{T(x+\mathrm dx)}+\frac{2\pi a h(T(x)-T_e)}{T_e}\,\mathrm dx\right]\mathrm dt}$$

La variation de $T$ le long de la surface latérale ne modifie cette expression qu’à un ordre supérieur en $\mathrm dx$.

### Q30

#### Solution

En retranchant l’entropie entrante de l’entropie sortante, puis en passant à la limite par unité de longueur et de temps, on obtient

$$\sigma(x)=A\frac{\mathrm d}{\mathrm dx}\left(\frac{j_{\mathrm{cd}}}{T}\right)+\frac{2\pi a h(T-T_e)}{T_e}$$

Le bilan énergétique stationnaire donne

$$A\frac{\mathrm d j_{\mathrm{cd}}}{\mathrm dx}=\frac{\rho I^2}{A}-2\pi a h(T-T_e)$$

On dérive le quotient et on remplace $j_{\mathrm{cd}}$ par $-\lambda T'$, d’où

$$\boxed{\sigma(x)=\frac{\rho I^2}{AT}+\frac{\lambda A}{T^2}\left(\frac{\mathrm d T}{\mathrm dx}\right)^2+2\pi a h(T-T_e)\left(\frac{1}{T_e}-\frac{1}{T}\right)}$$

### Q31

#### Solution

Les trois termes de Q30 proviennent respectivement de **l’effet Joule**, de **la conduction thermique sous gradient** et du **transfert radiatif et convectif entre milieux à températures différentes**. Pour ce dernier, $(T-T_e)(1/T_e-1/T)=(T-T_e)^2/(T_e T)$.

### Q32

#### Solution

À l’équilibre thermodynamique, le taux de création d’entropie est nul. Chaque terme de Q30 est positif ou nul. Pour un filament de résistivité positive, l’annulation du terme Joule impose $I=0$. Cette condition est suffisante sous les conditions aux limites de Q24, qui donnent alors $T(x)=T_e$ partout. **L’état stationnaire est un équilibre exactement lorsque le courant est nul.**

### Q33

#### Solution

En conduction pure, seuls subsistent les transferts conductifs internes.

$$\boxed{\sigma(x)=\frac{\lambda A}{T^2}\left(\frac{\mathrm d T}{\mathrm dx}\right)^2}$$

Puisque $\sigma$ doit être positive ou nulle pour tout gradient, $\lambda\ge 0$. La conductivité d’un métal conducteur de chaleur est strictement positive.

### Q34

#### Solution

Pour un échange de conductance thermique positive $G$, des corps aux températures de surface $T_1$ et $T_2$ s’échangent la puissance algébrique $\dot Q=G(T_1-T_2)$, de 1 vers 2. Le corps 2 reçoit le flux d’entropie $\dot Q/T_2$ et le corps 1 cède $\dot Q/T_1$. La différence donne la production d’entropie

$$\dot S_c=G\frac{(T_1-T_2)^2}{T_1T_2}$$

**Un transfert spontané entre températures de surface différentes crée de l’entropie.**

### Q35

#### Solution

En comptant de l’ordre d’un électron de conduction par atome, on estime la densité électronique par $\mu N_{\!A}/M$, où $M$ est la masse molaire du métal et $N_{\!A}$ la constante d’Avogadro. Avec une masse volumique de l’ordre de $8\times10^3\,\mathrm{kg\,m^{-3}}$ et une masse molaire de l’ordre de $6\times10^{-2}\,\mathrm{kg\,mol^{-1}}$, on obtient

$$\boxed{N\sim 10^{29}\,\mathrm{m^{-3}}}$$

Le modèle fourni donne le temps de relaxation

$$\tau=\frac{m_e\gamma_0}{Ne^2}$$

Avec cet ordre de grandeur pour $N$, la conductivité de Q20 et les constantes fournies, on obtient

$$\boxed{\tau\sim 10^{-14}\,\mathrm s}$$

### Q36

#### Solution

Pour un champ d’amplitude $E_0$ fixée, la puissance volumique moyenne est le produit de $E_0^2/2$ par $\operatorname{Re}\gamma(\omega)$. On obtient

$$\langle\mathbf j\cdot\mathbf E\rangle=\frac{\gamma_0 E_0^2}{2(1+\omega^2\tau^2)}$$

Le premier terme du développement de $\gamma(\omega)$ pour $\omega\tau\gg1$ est $-\mathrm i\gamma_0/(\omega\tau)$. Le courant est donc en quadrature avec le champ à cet ordre. **La dissipation tend vers zéro**, avec un terme résiduel d’ordre $(\omega\tau)^{-2}$ tant que la fréquence est finie.

### Q37

#### Solution

Pour un système fermé au contact d’un extérieur à $T_e$, le bilan s’écrit

$$\mathrm dS=\frac{\delta Q}{T_e}+\delta S_c$$

L’irréversibilité du transfert entre l’extérieur et la limite du système, où la température est $T$, produit l’entropie $\delta Q(1/T-1/T_e)$. En retranchant cette contribution de la création totale, on obtient

$$\boxed{\delta S_c^{\mathrm{int}}=\delta S_c-\delta Q\left(\frac1T-\frac1{T_e}\right)}$$

$$\boxed{\mathrm dS=\frac{\delta Q}{T}+\delta S_c^{\mathrm{int}}}$$

### Q38

#### Solution

La réversibilité impose simultanément $\delta S_c^{\mathrm{int}}=0$ et $\delta Q(1/T-1/T_e)=0$ puisque les productions interne et externe sont toutes deux positives ou nulles. Une transformation réversible est quasi statique et dépourvue de mécanismes dissipatifs. Si elle comporte des échanges de chaleur, ils se font dans la limite d’un écart de température nul. En l’absence d’échange thermique, cette condition sur les températures ne s’applique pas. La réversibilité des échanges thermiques à écart de température infinitésimal est au cœur du raisonnement de **Sadi Carnot**. La formulation en termes d’entropie, $\mathrm dS=\delta Q_{\mathrm{rev}}/T$, est l’égalité de **Rudolf Clausius**.

## II. Cas où $\rho$ dépend de $T$ — Recherche des solutions stationnaires stables

## A. Approche qualitative

### Q39

#### Solution

Dans l’approximation homogène, où l’on néglige l’effet du contact froid, le bilan stationnaire égale par unité de longueur la production Joule et les pertes de surface.

$$\frac{\rho(T)I^2}{A}=2\pi a h(T-T_e)$$

Pour $I\ne0$, le point de fonctionnement est l’intersection de la courbe $\rho(T)$ et de la droite $y(T)$.

$$\boxed{y(T)=p(T-T_e)}$$

$$p=\frac{2\pi^2a^3h}{I^2}$$

L’ordonnée à l’origine est $-pT_e$. Lorsque $I=0$, le bilan donne directement $T^*=T_e$.

### Q40

#### Solution

Toutes les droites passent par $(T_e,0)$. Leur pente diminue lorsque $|I|$ augmente. Sur la figure 4, tracer les deux droites issues de ce point tangentes à la courbe. Notons $B$ le point de tangence de plus faible température et $C$ celui de plus forte température. Les pentes correspondantes sont respectivement $p_{\min}$ et $p_{\max}$. Les intensités correspondantes sont

$$I_+=\sqrt{\frac{2\pi^2a^3 h}{p_{\min}}}$$

$$I_-=\sqrt{\frac{2\pi^2a^3 h}{p_{\max}}}$$

Pour une sécante dont la pente est comprise entre ces deux pentes, les intersections se lisent, de gauche à droite, sur la branche froide, sur la portion montante située entre $B$ et $C$, puis sur la branche chaude.

| Courant | Intersections distinctes |
|---|---|
| $0<\lvert I\rvert<I_-$ | Une intersection froide |
| $\lvert I\rvert=I_-$ | Une intersection froide et le point double $C$ |
| $I_-<\lvert I\rvert<I_+$ | Trois intersections, froide, intermédiaire et chaude |
| $\lvert I\rvert=I_+$ | Le point double $B$ et une intersection chaude |
| $\lvert I\rvert>I_+$ | Une intersection chaude |

La figure 4 ne donne pas d’échelles numériques pour déterminer $I_-$ ou $I_+$.

## B. Stabilité des solutions stationnaires

### Q41

#### Solution

Le bilan homogène non stationnaire s’écrit

$$\dot T=\beta I^2\bigl[\rho(T)-p(T-T_e)\bigr]$$

On introduit $T=T^*+\epsilon$ et on développe $\rho(T)$ au premier ordre en $\epsilon$. Le terme d’ordre zéro s’annule par définition de $T^*$.

$$\boxed{\dot\epsilon=\kappa\bigl[\tilde p(T^*)-p\bigr]\epsilon}$$

Ici $\kappa=\beta I^2$, $\tilde p(T^*)=\rho'(T^*)$ est la pente de la tangente à $\rho$ en $T^*$, et $p$ est la pente de la droite de fonctionnement.

### Q42

#### Solution

Une perturbation décroît exponentiellement si $\rho'(T^*)<p$ et croît si $\rho'(T^*)>p$. Dans ce dernier cas, la tangente à la courbe $\rho(T)$ est plus inclinée que la droite issue de $(T_e,0)$ qui passe par le point de fonctionnement.

La **zone instable** est ainsi l’arc ouvert de la courbe $\rho(T)$ compris entre $B$ et $C$. Les branches froide et chaude sont stables en dehors des tangences. Aux points de tangence, le terme linéaire est nul. Pour une tangence simple, le terme quadratique donne une attraction d’un côté et un éloignement de l’autre.

### Q43

#### Solution

La courbe se construit en choisissant $T^*\ge T_e$ comme paramètre, puis en reportant l’abscisse positive

$$I(T^*)=\sqrt{\frac{2\pi^2a^3h(T^*-T_e)}{\rho(T^*)}}$$

Dans le plan où $I$ est en abscisse, elle monte depuis $(0,T_e)$ jusqu’au repli $B$ d’abscisse $I_+$. Elle revient vers la gauche en montant jusqu’au repli $C$ d’abscisse $I_-$. Elle repart ensuite vers la droite en montant. Le trajet entre les replis est **instable** et les deux branches extérieures sont **stables**.

Une verticale d’abscisse $I\in(I_-,I_+)$ coupe ainsi, du bas vers le haut, les points de fonctionnement froid, intermédiaire et chaud. Pour un courant signé, on complète le tracé par symétrie par rapport à l’axe $I=0$.

```text
T*
↑                                   branche chaude
│                                    ╱
│                  C ●──────────────╯
│                     · · ·
│                           · · ·
│                                · ● B
│                         ╭────────╯
│        branche froide ╱
│  Tₑ ●───────────────╯
└────────────────────┬─────────────┬────→ I
                     I₋            I₊
       ─ stable        · instable
```

### Q44

#### Solution

En régime suffisamment lent, à courant positif croissant, on suit la branche froide jusqu’au voisinage de $I_+$, puis la température augmente rapidement vers la branche chaude. Au retour, on suit cette dernière jusqu’au voisinage de $I_-$, où l’on retombe sur la branche froide. Dans la limite quasi statique, les sauts sont verticaux dans le plan XY et relient les deux branches aux abscisses des replis. **Le tracé forme une boucle d’hystérésis, sans suivre la branche intermédiaire instable.**

Pour observer les deux sauts au cours d’un cycle, il faut balayer en deçà de $I_-$ et au-delà de $I_+$. En écrivant l’intervalle balayé sous la forme $[I_0-I_a,I_0+I_a]$, la demi-amplitude optimale a pour borne inférieure $(I_+-I_-)/2$, atteinte en limite lorsque $I_0=(I_++I_-)/2$. L’excursion crête à crête correspondante est $I_+-I_-$. En pratique, il faut franchir les deux seuils.

Si le balayage part de $I=0$, son maximum doit dépasser $I_+$. Avec un courant alternatif centré sur zéro, les mêmes changements de branche se produisent de part et d’autre de zéro, car l’échauffement dépend de $I^2$.

## C. Étude à tension imposée

### Q45

#### Solution

On applique la tension $U$ sur une longueur uniforme finie $\ell$ du filament, soit un champ imposé de norme $|U|/\ell$. La résistance vaut $\rho(T)\ell/A$, donc la puissance Joule par unité de longueur vaut $A U^2/(\rho(T)\ell^2)$. Le bilan stationnaire devient

$$\boxed{\rho(T)(T-T_e)=\frac{a}{2h}\left(\frac U\ell\right)^2}$$

Pour $U\ne0$, la droite de Q39 est remplacée, dans le plan $(T,\rho)$, par l’hyperbole décroissante d’équation $\rho=a(U/\ell)^2/[2h(T-T_e)]$, pour $T>T_e$. Elle coupe une seule fois la courbe croissante de la figure 4. Pour $U=0$, on retrouve $T^*=T_e$.

### Q46

#### Solution

À tension imposée, une hausse de température accroît la résistance et diminue la puissance de Joule $U^2/R$. En même temps, la perte thermique augmente. La puissance nette devient négative et ramène le filament vers le point de fonctionnement. Une baisse de température produit l’effet inverse. **Le point stationnaire est stable pour toute valeur de $U$**, dans le modèle homogène.

## Troisième partie — Instabilité de croissance de Mullins-Sekerka

## I. Mise en place du problème — Description des conditions aux limites

### Q47

#### Solution

Le travail de création d'une aire $\mathrm dS$ vaut $\gamma\,\mathrm dS$. La tension superficielle est donc une énergie par unité de surface, en $\mathrm{J\,m^{-2}}$ ou $\mathrm{N\,m^{-1}}$.

$$\boxed{[\gamma]=\mathsf{M}\mathsf{T}^{-2}}$$

## A. Relation de Gibbs-Thomson

### Q48

#### Solution

Le liquide reste à la pression $P_0$. La pression du solide est $P^*=P_0+2\gamma/R$. Les coefficients molaires des développements sont évalués en $(P_0,T_0)$.

$$\mu_\ell(P_0,T^*)\simeq\mu_\ell(P_0,T_0)-s_{m,\ell}(T^*-T_0)$$

$$\mu_s(P^*,T^*)\simeq\mu_s(P_0,T_0)+v_{m,s}(P^*-P_0)-s_{m,s}(T^*-T_0)$$

### Q49

#### Solution

Les potentiels chimiques sont égaux pour l'interface plane et pour l'interface courbe à leurs équilibres respectifs. En soustrayant les développements de Q48, puis en divisant par la masse molaire, on obtient

$$0=\frac{P^*-P_0}{\rho}+(s_\ell-s_s)(T^*-T_0)$$

On prend $s_\ell-s_s\simeq L/T_0$ à l'ordre considéré et on substitue le saut de pression de Laplace.

$$\boxed{T^*\simeq T_0\left(1-\frac{2\gamma}{R\rho L}\right)}$$

La courbure convexe du germe abaisse sa température de fusion.

### Q50

#### Solution

$\gamma/R$ s'exprime en pascals, comme $\rho L$ qui est une énergie par unité de volume. Le correctif $2\gamma/(R\rho L)$ est donc sans dimension et le produit par $T_0$ est bien une température.

### Q51

#### Solution

Quand $R$ tend vers l'infini, la courbure s'annule et le saut de pression tend vers zéro. L'équilibre de coexistence est alors celui de l'interface plane.

$$\boxed{T^*=T_0}$$

## B. Bilan d'énergie à la traversée de l'interface

### Q52

#### Solution

La solidification libère de la chaleur latente. Dans le liquide, la température au voisinage du front est plus élevée qu'au loin, où le liquide reste sous-refroidi. La température diminue donc quand on s'éloigne du front selon $+\vec e_z$. **Le gradient thermique du côté liquide pointe vers le front**, tandis que la chaleur diffuse du front vers le liquide.

### Q53

#### Solution

Pendant $\mathrm dt$, le front balaie, pour une aire $S$, un volume $SV(t)\,\mathrm dt$. La masse solidifiée libère une chaleur $\rho LSV(t)\,\mathrm dt$.

Pour une tranche de contrôle entourant le front, la chaleur qui sort est $S[j_\ell(z(t)^+)-j_s(z(t)^-)]\,\mathrm dt$, où $j_s$ et $j_\ell$ sont les projections des flux selon $+\vec e_z$.

À la limite d'une tranche mince, le stockage sensible y tend vers zéro et la chaleur libérée égale le flux net sortant intégré sur $\mathrm dt$. La loi de Fourier donne

$$\boxed{\rho LV(t)=\lambda_s\left.\frac{\partial T}{\partial z}\right|_{z(t)^-}-\lambda_\ell\left.\frac{\partial T}{\partial z}\right|_{z(t)^+}}$$

## II. Recherche de la solution stationnaire

### Q54

#### Solution

On note $\widetilde T(\tilde z,\tilde t)$ la température dans le repère mobile, avec $\tilde z=z-Vt$ et $\tilde t=t$. À $z$ fixé, la règle de dérivation en chaîne donne

$$\left.\frac{\partial T}{\partial t}\right|_z=\left.\frac{\partial\widetilde T}{\partial\tilde t}\right|_{\tilde z}-V\frac{\partial\widetilde T}{\partial\tilde z}$$

La dérivée seconde spatiale est inchangée par la translation à $t$ fixé. En partant de $\partial_t T=D\partial_z^2 T$ dans le laboratoire, on trouve

$$\boxed{\frac{\partial\widetilde T}{\partial\tilde t}-V\frac{\partial\widetilde T}{\partial\tilde z}=D\frac{\partial^2\widetilde T}{\partial\tilde z^2}}$$

### Q55

#### Solution

Pour $V>0$, le profil stationnaire dans le liquide vérifie $D_\ell\theta_\ell''+V\theta_\ell'=0$. Une première intégration donne une dérivée proportionnelle à $\exp(-V\tilde z/D_\ell)$. Le profil tend vers $T_\infty$ au loin et vaut $T_0$ au front plan.

$$\boxed{\delta_\ell=\frac{D_\ell}{V}}$$

$$\boxed{\theta_\ell(\tilde z)=T_\infty+(T_0-T_\infty)e^{-\tilde z/\delta_\ell}}$$

### Q56

#### Solution

La même équation dans le solide donne $\theta_s(\tilde z)=C_1+C_2e^{-V\tilde z/D_s}$. Au front plan, $\theta_s(0)=T_0$. À l'autre extrémité, $\theta_s(-Vt)=T_0$. Pour $t>0$, ces deux conditions donnent $C_2=0$ puis $C_1=T_0$.

$$\boxed{\theta_s(\tilde z)=T_0}$$

### Q57

#### Solution

Le profil présente un plateau à $T_0$ de $-Vt$ à $0$. Il est continu en $0$, puis décroît exponentiellement vers l'asymptote horizontale $T_\infty$, avec une pente initiale $-(T_0-T_\infty)/\delta_\ell$ côté liquide.

```text
Température
 T₀       ───────────╮
                     ⋮╲
                     ⋮ ╲__
 T∞       ···········⋮····╰────────··
          ───────────┼───────────────→ z̃
          −Vt        0
```

### Q58

#### Solution

$\delta_\ell$ est l'épaisseur caractéristique de la couche thermique dans le liquide. À la distance $\delta_\ell$ du front, l'écart à $T_\infty$ vaut $(T_0-T_\infty)/e$. À cette échelle, le temps de diffusion $\delta_\ell^2/D_\ell$ égale le temps d'avance du front $\delta_\ell/V$.

### Q59

#### Solution

Le gradient dans le solide est nul. À droite du front, $\theta_\ell'(0^+)=-(T_0-T_\infty)/\delta_\ell$. Le bilan de Q53 donne

$$\rho LV=\lambda_\ell\frac{T_0-T_\infty}{\delta_\ell}$$

En utilisant $D_\ell=\lambda_\ell/(\rho c)$ et $\delta_\ell=D_\ell/V$, on trouve $\rho LV=\rho c V(T_0-T_\infty)$. Pour un front avançant à la vitesse $V>0$, la condition est

$$\boxed{\Delta=1}$$

## III. Instabilité de forme — Croissance dendritique

### Q60

#### Solution

On applique $\vec j_{\mathrm{th}}=-\lambda_\ell\nabla T$ à la figure 10. Les flèches sont normales aux isothermes et dirigées vers les températures décroissantes, globalement du solide vers le liquide. Avec $z$ orienté vers la droite et $x$ vers le haut, le tracé se lit ainsi.

| Point | Sens de la flèche |
| --- | --- |
| A | Vers la droite, presque parallèle à $+\vec e_z$ |
| B | En oblique vers la droite et vers le haut |
| C | Vers la droite suivant l'axe de symétrie |
| D | En oblique vers la droite et vers le bas |
| E | Vers la droite, presque parallèle à $+\vec e_z$ |
| F | Vers la droite, parallèle à $+\vec e_z$ |

Pour des écarts de température égaux entre isothermes successives, on trace une flèche plus longue au sommet C, où les isothermes se resserrent, que dans la zone plus éloignée du défaut.

### Q61

#### Solution

À pas de température égal entre isothermes, leur écartement moindre au sommet C traduit une évacuation de chaleur plus forte par unité d’aire. À flux solide négligeable, le bilan de chaleur latente lie la vitesse normale à ce flux évacué. La vitesse est donc plus grande au sommet que sur les portions quasi planes du front. **La saillie prend de l'avance et son amplitude augmente.**

### Q62

#### Solution

Dans un repère qui suit l'avance moyenne, prolonger la pointe de la figure 10 vers $+z$ en laissant les portions éloignées du défaut sur le front plan de référence. Courber vers le liquide les isothermes proches de la pointe, avec un resserrement au sommet. Les isothermes éloignées redeviennent presque rectilignes, parallèles à la direction $x$. Dans le laboratoire, ce tracé est en outre translaté de l'avance du front de référence.

L'amplitude de la perturbation est proportionnelle à $e^{\sigma t}$. La condition de croissance est

$$\boxed{\sigma>0}$$

### Q63

#### Solution

Pour $k=2\pi/\lambda\geq 0$, posons $b=d_0\delta_\ell(1+n)>0$. La courbe $\sigma(k)=Vk(1-bk^2)$ part de l'origine avec la pente $V>0$. Sa dérivée vaut $V(1-3bk^2)$.

Le maximum est donc atteint en $k_m=1/\sqrt{3b}$, puis la courbe redescend et coupe l'axe en $k_c=1/\sqrt b$. Au-delà elle est négative.

$$\boxed{\|\vec k\|\in\,]0,k_c[}$$

```text
σ
↑             ● maximum
│           ╱   ╲
│        ╱        ╲
│     ╱             ╲
●─────────────────────●────────────→ k
0             kₘ      k_c ╲
                           ╲
```

### Q64

#### Solution

Une longueur d'onde est instable si $2\pi/\lambda<k_c$. La longueur d’onde de coupure, marginale, vaut $2\pi/k_c$, d’où

$$\boxed{\lambda_c=2\pi\sqrt{d_0\delta_\ell(1+n)}}$$

Les structures de longueur d'onde strictement supérieure à $\lambda_c$ peuvent croître.

### Q65

#### Solution

Près de la fusion, les grandeurs usuelles de l'eau liquide sont

$$c\simeq 4{,}2\times10^3\,\mathrm{J\,kg^{-1}\,K^{-1}}$$

$$\rho\simeq 10^3\,\mathrm{kg\,m^{-3}}$$

### Q66

#### Solution

Avec $T_0\simeq 273\,\mathrm K$, $L\simeq 3\times10^5\,\mathrm{J\,kg^{-1}}$ et $V\simeq 10^{-5}\,\mathrm{m\,s^{-1}}$, les longueurs caractéristiques valent

$$d_0=\frac{\gamma T_0c}{\rho L^2}$$

$$\boxed{d_0\simeq 4\times10^{-10}\,\mathrm m}$$

$$\delta_\ell=\frac{\lambda_\ell}{\rho c V}$$

$$\boxed{\delta_\ell\simeq 2\times10^{-2}\,\mathrm m}$$

### Q67

#### Solution

Avec $n\simeq 1$, la coupure vaut $\lambda_c\simeq 3\times10^{-5}\,\mathrm m$. Dans le régime linéaire, la longueur caractéristique qui se dégage le plus vite correspond au maximum de $\sigma$ calculé en Q63.

$$\lambda_m=\sqrt{3}\,\lambda_c$$

Avec les valeurs intermédiaires avant arrondi, on trouve $\lambda_m\simeq 5\times10^{-5}\,\mathrm m$. **L’échelle typique prédite est de quelques dizaines de micromètres.**

### Q68

#### Solution

Comme $d_0$ est proportionnel à $\gamma$, la tension superficielle renforce le terme négatif en $k^3$ de $\sigma(k)$. Elle augmente $\lambda_c$ et réduit l'intervalle des nombres d'onde instables. La correction de Gibbs-Thomson abaisse la température d’équilibre au sommet des saillies convexes, surtout pour les fortes courbures. À température du liquide donnée, elle réduit ainsi le sous-refroidissement local qui favorise leur croissance. **La tension superficielle stabilise les courtes longueurs d'onde.**

## Bilan

La modulation du paramètre de raideur effective crée une résonance principale autour de $\omega_e=2\omega_0$. L’amortissement impose un seuil d’excitation positif. La lampe à courant imposé peut présenter deux états stationnaires stables séparés par un état instable, ce qui produit une hystérésis. La tension imposée stabilise son point de fonctionnement. Dans le problème de solidification, le front plan uniforme à vitesse non nulle exige $\Delta=1$. La diffusion amplifie les déformations à grande longueur d’onde, tandis que la tension superficielle amortit les courtes longueurs d’onde.
