# X PC — Physique A 2013 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Le rayonnement solaire pour la navigation spatiale » dure quatre heures, sans calculatrice. Les applications numériques sont données à un chiffre significatif. La partie I établit la pression de rayonnement sur un conducteur. La partie II étudie les orbites héliocentriques d'un satellite muni d'une voile. La partie III cherche des positions où un vaisseau peut rester immobile dans le référentiel Terre–Soleil. Les repères de l'énoncé sont repris sous les titres des questions.

## I. Pression de rayonnement

### Q1

#### Solution

**I.1** — La conservation locale de la charge s'écrit

$$\partial_t\rho+\nabla\cdot\vec j=0.$$

Dans un conducteur ohmique homogène au repos, de conductivité $\gamma$,

$$\vec j=\gamma\vec E.$$

D'après la loi de Gauss, $\nabla\cdot\vec E=\rho/\varepsilon_0$. À chaque point intérieur $\vec r$, il vient

$$\partial_t\rho+\frac{\gamma}{\varepsilon_0}\rho=0.$$

$$\boxed{\rho(\vec r,t)=\rho(\vec r,0)\exp(-t/\tau)}$$

$$\boxed{\tau=\frac{\varepsilon_0}{\gamma}}$$

La densité volumique de charge tend exponentiellement vers zéro.

### Q2

#### Solution

**I.2** — Pour $\rho=0$, les équations de Maxwell dans le conducteur sont

$$\nabla\cdot\vec E=0.$$

$$\nabla\cdot\vec B=0.$$

$$\nabla\times\vec E=-\partial_t\vec B.$$

$$\nabla\times\vec B=\mu_0\gamma\vec E+\mu_0\varepsilon_0\partial_t\vec E.$$

### Q3

#### Solution

**I.3** — Le champ électrique incident met en mouvement les charges mobiles du conducteur. Les courants induits rayonnent et produisent l'onde réfléchie. Le champ total pénètre dans le conducteur en s'atténuant sur une profondeur caractéristique, appelée épaisseur de peau. Une partie de la puissance incidente est dissipée par effet Joule lorsque la conductivité est finie. **La réflexion est due aux courants induits au voisinage de la surface.**

### Q4

#### Solution

**I.4** — Pour une pulsation $\omega$, les amplitudes du courant de conduction et du courant de déplacement sont respectivement $\gamma|\vec E|$ et $\varepsilon_0\omega|\vec E|$. La limite de bonne conduction correspond à

$$\boxed{\gamma\gg\varepsilon_0\omega}$$

Dans cette limite, la profondeur de peau vaut

$$\delta_{\rm p}=\sqrt{\frac{2}{\mu_0\gamma\omega}}.$$

Pour un conducteur épais devant $\delta_{\rm p}$, la limite parfaite correspond à une pénétration négligeable et à une réflexion totale, sans perte moyenne. À la surface, le champ électrique tangentiel total s'annule. Le champ magnétique tangentiel extérieur est associé à un courant qui devient surfacique dans la limite idéale.

### Q5

#### Solution

**I.5** — Dans l'équation de Maxwell–Ampère **à l'intérieur du conducteur**, on néglige le courant de déplacement $\varepsilon_0\partial_t\vec E$ devant $\vec j$. Ainsi,

$$\boxed{\nabla\times\vec B\simeq\mu_0\vec j}$$

### Q6

#### Solution

**I.6** — La densité volumique de force de Laplace exercée sur le courant est $\vec f_{\rm L}=\vec j\times\vec B$. La relation précédente donne

$$\boxed{\vec f_{\rm L}=\frac{1}{\mu_0}(\nabla\times\vec B)\times\vec B}$$

### Q7

#### Solution

**I.7** — On prend $x=0$ à la surface et $\vec e_x$ dirigé vers l'intérieur du métal. L'invariance dans le plan de la surface impose que les champs ne dépendent que de $x$ et de $t$. La composante normale de $\vec B$ est nulle par $\nabla\cdot\vec B=0$ et décroissance en profondeur. Ainsi $(\vec B\cdot\nabla)\vec B=\vec 0$. L'identité du double produit vectoriel différentiel donne

$$\vec f_{\rm L}=-\frac{1}{2\mu_0}\frac{\partial \lVert\vec B\rVert^2}{\partial x}\vec e_x.$$

On intègre la force par unité de surface dans la couche de peau, où $\vec B$ décroît vers zéro en profondeur. On obtient

$$\boxed{P(t)=\frac{\lVert\vec B(0,t)\rVert^2}{2\mu_0}}$$

La force est dirigée vers l'intérieur du conducteur. À conductivité finie, le champ magnétique est continu à l'interface dans ce modèle de courant volumique. On identifie donc $\vec B(0,t)$ au champ de la face extérieure avant de prendre la limite parfaite.

### Q8

#### Solution

**I.8** — À la surface, la condition sur le champ électrique tangentiel impose $\vec E_{\rm r}=-\vec E_{\rm i}$. Pour une onde plane dans le vide,

$$\vec B=\frac{\vec e_{\rm prop}\times\vec E}{c}.$$

Les sens de propagation étant opposés, $\vec B_{\rm r}=\vec B_{\rm i}$ à la surface. On en déduit

$$\boxed{\vec B(0,t)=2\vec B_{\rm i}(0,t)}$$

### Q9

#### Solution

**I.9** — Dans l'onde incidente, $\lVert\vec E_{\rm i}\rVert=c\lVert\vec B_{\rm i}\rVert$. Les densités d'énergie électrique et magnétique sont égales. Leur somme vaut

$$u=\frac{\lVert\vec B_{\rm i}\rVert^2}{\mu_0}.$$

Les résultats de I.7 et I.8 donnent donc

$$\boxed{P=2u}$$

Cette relation vaut pour les grandeurs instantanées à la surface et pour leurs moyennes temporelles.

### Q10

#### Solution

**I.10** — Le vecteur de Poynting incident est $\vec\Pi_{\rm i}=\vec E_{\rm i}\times\vec B_{\rm i}/\mu_0$. Le module vaut $cu$, d'où

$$\boxed{P=\frac{2\lVert\vec\Pi_{\rm i}\rVert}{c}}$$

### Q11

#### Solution

**I.11** — Le flux solaire donné est la puissance incidente moyenne par unité de surface sous incidence normale. Ainsi,

$$P_0=\frac{2\Phi_0}{c}.$$

$$\boxed{P_0\simeq 9\times10^{-6}\ \mathrm{Pa}}$$

La force est de quelques micronewtons par mètre carré. Cette pression est environ dix milliards de fois plus faible que la pression atmosphérique.

### Q12

#### Solution

**I.12** — La luminosité solaire se répartit sur une sphère d'aire $4\pi r^2$. À incidence fixée, la pression est donc proportionnelle à $r^{-2}$. Sous incidence normale,

$$\boxed{P(r)=P_0\left(\frac{D}{r}\right)^2}$$

### Q13

#### Solution

**I.13** — Dans le vide,

$$\omega=c\lVert\vec k\rVert.$$

Le module de la quantité de mouvement d'un photon est donc $p=\hbar\omega/c$. Sous incidence normale, $nc$ photons frappent une unité de surface par unité de temps. Chacun transmet la quantité de mouvement normale $2p$ en rebondissant. Il vient

$$P=2ncp.$$

Comme $u=n\hbar\omega$, on retrouve **$P=2u$**.

### Q14

#### Solution

**I.14** — Pour un angle $\alpha$ entre la direction incidente et la normale dirigée dans le sens de la pression, le nombre de photons reçus par unité de surface réelle et par unité de temps est $nc\cos\alpha$. La réflexion spéculaire inverse la composante normale de la quantité de mouvement et conserve sa composante tangentielle. Le transfert normal par photon vaut $2p\cos\alpha$. Ainsi,

$$\boxed{P=2u\cos^2\alpha}$$

**La force de pression est normale à la voile.**

### Q15

#### Solution

**I.15** — En notant $F$ la force mesurée et $S$ l'aire de la voile, la pression expérimentale est

$$P_{\rm exp}=\frac{F}{S}.$$

$$\boxed{P_{\rm exp}\simeq 6\times10^{-6}\ \mathrm{Pa}}$$

Elle est du même ordre que la pression idéale à la distance terrestre. La distance au Soleil, l'incidence et la réflectivité effective peuvent influer sur cette comparaison.

Pour une force de module $F$ et de direction approximativement constante pendant un mois, l'ordre de grandeur de la variation de vitesse imputable à la voile est

$$\lVert\Delta\vec v\rVert\sim\frac{F\Delta t}{m}.$$

Avec $\Delta t$ de l'ordre de $2{,}6\times10^6\ \mathrm{s}$ comme valeur de calcul intermédiaire, on obtient

$$\boxed{\lVert\Delta\vec v\rVert\sim 9\ \mathrm{m\,s^{-1}}}$$

Ce résultat est compatible avec la dizaine de mètres par seconde annoncée. La variation du module de la vitesse dépend de la direction de la poussée.

## II. Satellite en orbite héliocentrique

### Q16

#### Solution

**II.1** — Sur une orbite circulaire, l'accélération est centripète, de module $v^2/r$. La gravitation solaire donne

$$\frac{v^2}{r}=\frac{GM}{r^2}.$$

$$\boxed{v=\sqrt{\frac{GM}{r}}}$$

### Q17

#### Solution

**II.2** — Sous incidence normale, la voile reçoit la pression de I.12 sur toute sa surface. En notant $\vec e_r$ le vecteur unitaire dirigé du Soleil vers le satellite,

$$\boxed{\vec F_{\rm R}=P_0S\frac{D^2}{r^2}\vec e_r}$$

### Q18

#### Solution

**II.3** — Les modules des deux forces sont égaux pour la masse surfacique critique $\sigma_c$ telle que

$$GM\sigma_c=P_0D^2.$$

La relation de II.1 appliquée à la Terre donne $GM=Dv_0^2$. Ainsi,

$$\boxed{\sigma_c=\frac{P_0D}{v_0^2}}$$

### Q19

#### Solution

**II.4** — En unités SI, on applique la relation précédente avec $D=1{,}5\times10^{11}\ \mathrm m$ et $v_0=3\times10^4\ \mathrm{m\,s^{-1}}$. Le calcul intermédiaire donne $1{,}5\times10^{-3}\ \mathrm{kg\,m^{-2}}$, soit à un chiffre significatif

$$\boxed{\sigma_c\simeq 2\times10^{-3}\ \mathrm{kg\,m^{-2}}}$$

Pour une voile seule, de masse volumique $\rho_{\rm mat}$ de l'ordre de $10^3\ \mathrm{kg\,m^{-3}}$, l'épaisseur correspondante est $e=\sigma_c/\rho_{\rm mat}$. **Elle est de l'ordre du micromètre.** La masse surfacique $\sigma$ de l'énoncé comprend aussi la charge utile et la structure.

### Q20

#### Solution

**II.5** — On pose $q=\sigma_c/\sigma$. Sous incidence normale, la résultante est

$$\vec F=-\frac{GMm(1-q)}{r^2}\vec e_r.$$

Avec une origine de l'énergie potentielle à l'infini, $\vec F=-(\mathrm dE_{\rm p}/\mathrm dr)\vec e_r$ donne

$$\boxed{E_{\rm p}(r)=-\frac{GMm}{r}\left(1-\frac{\sigma_c}{\sigma}\right)}$$

Pour un moment cinétique non nul, la classification est la suivante.

| Masse surfacique | Résultante | Trajectoires possibles |
| --- | --- | --- |
| $\sigma>\sigma_c$ | Attractive | Ellipse, dont le cercle, si $E_{\rm m}<0$. Parabole si $E_{\rm m}=0$. Hyperbole si $E_{\rm m}>0$. |
| $\sigma=\sigma_c$ | Nulle | Mouvement rectiligne uniforme ou repos. |
| $\sigma<\sigma_c$ | Répulsive | Branche d'hyperbole, avec $E_{\rm m}>0$. |

Un moment cinétique nul donne un mouvement radial lorsque la force est non nulle.

### Q21

#### Solution

**II.6** — Soit $r$ le rayon initial et $A$ le point de déploiement. Le déploiement est supposé instantané et sans impulsion, de sorte que la vitesse en $A$ reste tangentielle et de module $\sqrt{GM/r}$. Après déploiement, le potentiel de II.5 fixe la nouvelle énergie mécanique, qui est ensuite conservée.

$$\boxed{E_{\rm m}=\frac{GMm}{r}\left(\frac{\sigma_c}{\sigma}-\frac12\right)}$$

| Rapport $\sigma/\sigma_c$ | Nouvelle trajectoire |
| --- | --- |
| $>2$ | Ellipse |
| $2$ | Parabole |
| Entre $1$ et $2$ | Hyperbole attractive |
| $1$ | Droite tangente au cercle |
| $<1$ | Hyperbole répulsive |

Pour préciser le tracé, on note $R(\varphi)$ la distance au Soleil et on mesure $\varphi$ à partir de $OA$ dans le sens du mouvement. Le moment cinétique par unité de masse est $h=R^2\dot\varphi$ et vérifie $h^2=GMr$. En posant $u=1/R$, l'accélération radiale s'écrit $-h^2u^2(u''+u)$, où la dérivation est faite par rapport à $\varphi$. La force en $1/R^2$ impose alors

$$u''+u=\frac{1-q}{r}.$$

En $A$, $u(0)=1/r$ et $u'(0)=0$. Par suite,

$$\boxed{R(\varphi)=\frac{r}{1-q+q\cos\varphi}}$$

On retient la branche accessible depuis $\varphi=0$ et de dénominateur positif. Les nouvelles trajectoires sont tangentes au cercle en $A$, point de distance minimale au Soleil pour $q>0$.

Dans le croquis, $A$ est à droite de $O$ et la vitesse initiale est orientée vers le haut. Les tracés représentent $q=0$ (cercle C), $q=1/4$ (ellipse E), $q=1/2$ (parabole P), $q=3/4$ (hyperbole attractive H), $q=1$ (tangente T) et $q=2$ (hyperbole répulsive R). Une étoile marque des courbes très proches à l'échelle du dessin. Les trajectoires ouvertes sont tracées après le déploiement.

```text
                            HH          T                    RR
                             HH         T                   RR
                              H         T                  RR
PPP                           HH        T                 RR
  PPPPP                        HH       T                RR
      PPPPP                     H       T              RRR
          PPPPP                 HH      T             RR
              PPPP               HH     T            RR
                 PPPP             H     T           RR
                    PPPP          HH    T          RR
                       PPPP        HH   T         RR
                          PPPP      H   T        RR
                             PPP    HH  T       RR
                               PPP   H  T     RRR
                                 PPP HH T    RR
                         EEEEEEE   PP H T   RR
                     EEEEE     EEEEEPPHHT  RR
                   EEE      CCCCCCC***PHT RR
                 EEE      CCC       C****RR
                EE       CC           C**R
                E       CC             C*R
----------------E-------C-------O-------A--------------------------->
                E       CC             C*
                EE       CC           C*E
                 EEE      CCC       C**E
                   EEE      CCCCCCC**E
                     EEEEE     EEEEE
                         EEEEEEE
```

### Q22

#### Solution

**II.7** — D'après I.14, la force de pression sous incidence $\alpha$ est $P_0S(D/r)^2\cos^2\alpha$ selon $\vec n$. En la rapportant à $F_{\rm G}=GMm/r^2$, il vient

$$\boxed{\vec F_{\rm R}=\beta F_{\rm G}\vec n}$$

$$\boxed{\beta=\frac{\sigma_c}{\sigma}\cos^2\alpha}$$

Le coefficient est positif sous éclairement oblique ou normal et nul à incidence rasante.

### Q23

#### Solution

**II.8** — On oriente $\theta$ dans le sens de révolution, de sorte que $v_\theta>0$. Dans le plan orbital, on mesure l'angle signé $\alpha$ de $\vec e_r$ vers $\vec n$. Ainsi, $\vec n\cdot\vec e_\theta=\sin\alpha$. En projection sur l'axe normal à l'orbite, le théorème du moment cinétique par unité de masse donne

$$\frac{\mathrm d}{\mathrm dt}(rv_\theta)=\frac{\beta GM}{r}\sin\alpha.$$

La gravitation et la composante radiale de la pression ont un moment nul au Soleil. À l'ordre de l'approximation quasi circulaire de l'énoncé, $v_\theta=\sqrt{GM/r}$. On en déduit

$$\boxed{\dot r=2\beta\sin\alpha\sqrt{\frac{GM}{r}}}$$

$$\boxed{\frac{v_r}{v_\theta}=2\beta\sin\alpha}$$

Pour un angle constant, si $r_i$ est le rayon au début de la manœuvre à $t_i$, la loi d'évolution approchée s'intègre sous la forme

$$r(t)^{3/2}=r_i^{3/2}+3\beta\sqrt{GM}\sin\alpha\,(t-t_i).$$

Si $\alpha$ désigne seulement la valeur positive de l'incidence, le signe du rapport est celui de $\vec n\cdot\vec e_\theta$.

### Q24

#### Solution

**II.9** — Puisque $v_\theta=r\dot\theta$, le rapport obtenu en II.8 conduit à

$$\frac{\mathrm dr}{\mathrm d\theta}=2\beta\sin\alpha\,r.$$

$$\boxed{r(\theta)=r_i\exp\!\big[2\beta\sin\alpha\,(\theta-\theta_i)\big]}$$

La trajectoire est une **spirale logarithmique** sortante pour un couple moteur positif et rentrante pour un couple négatif. Si le couple est nul, le modèle donne un cercle. L'angle entre la tangente et la direction orthoradiale reste constant.

Croquis d'une spirale sortante, parcourue depuis $A$ dans le sens trigonométrique autour de $O$. L'écartement est amplifié.

```text
                **********
            *****        ******
         ****                 ***
        **           **         ***
      ***      *************      **
     **      ***           ***     **
    **      **               **     *
    *      **                 **    **
    *      *                   *     *
   **     **          O        A     *
          **                        **
           *                        *
           **                      **
            **                   ***
             ***               ***
               ****         ****
                  ***********
```

### Q25

#### Solution

**II.10** — On incline la normale vers l'avant, avec $\alpha\in[0,\pi/2]$. Pour un même rayon, maximiser $\dot r$ revient à maximiser $f(\alpha)=\sin\alpha\cos^2\alpha$. La même orientation minimise le temps de transfert entre deux rayons fixés d'après II.8.

$$f'(\alpha)=\cos\alpha\left(1-3\sin^2\alpha\right).$$

Le maximum est intérieur, car $f$ est positive à l'intérieur et nulle aux deux bornes. Il correspond à

$$\boxed{\alpha=\arcsin\!\left(\frac{1}{\sqrt3}\right)}$$

## III. Statite

### Q26

#### Solution

**III.1** — On note $r_{\rm S}$ la distance du satellite au Soleil. La force centrifuge dépend de la distance à l'axe de rotation, tandis que la gravitation solaire est dirigée vers $O$. Leur somme exacte dans le modèle vaut

$$\vec F_{\rm S+c}=m\omega^2\big[(D+x')\vec e_x+y\vec e_y\big]-\frac{GMm}{r_{\rm S}^3}\big[(D+x')\vec e_x+y\vec e_y+z\vec e_z\big].$$

Le mouvement circulaire de la Terre donne

$$\boxed{\omega=\sqrt{\frac{GM}{D^3}}}$$

Avec $r_{\rm S}=\sqrt{(D+x')^2+y^2+z^2}$, le développement au premier ordre est

$$\frac{1}{r_{\rm S}^3}\simeq\frac{1}{D^3}\left(1-3\frac{x'}{D}\right).$$

Les termes constants en $\vec e_x$ et les termes linéaires en $y$ se compensent. Il reste

$$\boxed{\vec F_{\rm S+c}\simeq m\omega^2(3x'\vec e_x-z\vec e_z)}$$

### Q27

#### Solution

**III.2** — Sur l'axe $Ox$, la gravitation terrestre a pour composante $-GM_\oplus m x'/|x'|^3$. La force de Coriolis s'annule à l'équilibre. Pour $x'\ne0$, la condition d'équilibre s'écrit

$$3\omega^2=\frac{GM_\oplus}{|x'|^3}.$$

Les deux solutions sont $x'=-d$ pour $L_1$ et $x'=d$ pour $L_2$, où

$$\boxed{d=D\left(\frac{M_\oplus}{3M}\right)^{1/3}}$$

La condition de validité est $d/D\ll1$. Elle est satisfaite pour le rapport de masses de la question suivante, qui donne $d/D=10^{-2}$.

### Q28

#### Solution

**III.3** — Avec $M_\oplus/M=3\times10^{-6}$, le rapport sous la racine cubique vaut $10^{-6}$. On obtient $d=10^{-2}D$, soit $1{,}5\times10^6\ \mathrm{km}$ avant arrondi.

$$\boxed{d\simeq 2\times10^6\ \mathrm{km}}$$

### Q29

#### Solution

**III.4** — Soit $s=\sqrt{x'^2+y^2+z^2}$ la distance au centre de la Terre. La force à fournir par la voile est l'opposée de la somme des forces centrifuge et gravitationnelles. Avec le résultat de III.1,

$$\vec F_{\rm requise}=m\omega^2\left[3x'\left(\frac{d^3}{s^3}-1\right)\vec e_x+3\frac{d^3}{s^3}y\vec e_y+\left(1+3\frac{d^3}{s^3}\right)z\vec e_z\right].$$

Toute poussée non nulle de la voile a une composante selon $\vec e_x$ strictement positive. En effet, la normale prise dans le sens de la poussée vérifie $\vec n\cdot\vec e_x=\cos\alpha>0$ pour une voile éclairée. Lorsque la voile est de profil, cette projection et la pression sont nulles. Réciproquement, pour une force à composante longitudinale positive, on oriente $\vec n$ dans sa direction et on ajuste l'aire à $\lVert\vec F_{\rm requise}\rVert/P(\alpha)$.

La condition est donc $x'(d^3/s^3-1)>0$. Dans le domaine de l'approximation et à l'extérieur de la Terre, **l'équilibre est possible dans les régions suivantes**.

- **Côté Soleil,** $x'<0$ et $s>d$.
- **Côté opposé,** $x'>0$ et $s<d$.
- **Aux points $L_1$ et $L_2$,** la force requise est nulle et la voile peut être mise de profil.

Sur les frontières $x'=0$ ou $s=d$, les deux composantes transversales de la force requise s'annulent simultanément seulement en $L_1$ et $L_2$.

Dans cette coupe hors échelle contenant l'axe $Ox$, les dièses marquent les régions admissibles, les points dessinent le cercle frontière de rayon $d$ et les deux « o » indiquent les équilibres à poussée nulle. Le trait vertical est la trace du plan $x'=0$. La Terre est repérée par T.

```text
rayons solaires --->
####################....|....
###############..       |#######..
#############.          |##########.
###########.            |############.
##########.             |#############.
#########.              |##############.
---------o--------------T--------------o--------> x'
        L1            Terre           L2
#########.              |##############.
##########.             |#############.
###########.            |############.
#############.          |##########.
###############..       |#######..
####################....|....
```

### Q30

#### Solution

**III.5** — Au sommet du cône d'ombre, le Soleil et la Terre vus depuis l'axe ont le même rayon angulaire. Leurs centres sont à des distances respectives $D+\delta$ et $\delta$. L'égalité des sinus des rayons angulaires donne

$$\frac{R_\oplus}{\delta}=\frac{R}{D+\delta}.$$

$$\boxed{\delta=D\frac{R_\oplus}{R-R_\oplus}}$$

Sur l'axe au-delà de la Terre, le disque terrestre masque entièrement le Soleil jusqu'à cette limite.

### Q31

#### Solution

**III.6** — En reportant $R_\oplus/R=9\times10^{-3}$ dans l'expression de III.5, on obtient

$$\frac{\delta}{D}=\frac{9\times10^{-3}}{1-9\times10^{-3}}.$$

Le produit par $D$ donne environ $1{,}36\times10^6\ \mathrm{km}$ avant arrondi, soit

$$\boxed{\delta\simeq 1\times10^6\ \mathrm{km}}$$

La comparaison des distances avant arrondi donne $\delta/d\simeq0{,}91$. **La pointe du cône d'ombre se trouve entre la Terre et $L_2$.**

### Q32

#### Solution

**III.7** — Dans l'ombre totale, la pression solaire s'annule. Il faut donc retirer de la région admissible côté opposé au Soleil la portion comprise dans le cône d'ombre de la Terre. En coupe, les deux tangentes communes au Soleil et à la Terre délimitent l'ombre totale et convergent vers le point axial $x'=\delta$. La région côté Soleil et les points $L_1$ et $L_2$ subsistent. En pénombre, la partie visible du Soleil fournit encore un flux. Dans le modèle à direction des rayons fixée et à aire ajustable, la diminution de ce flux entraîne une augmentation de l'aire requise.

Le croquis reprend la coupe de III.4. Les « x » figurent l'ombre totale retranchée. L'astérisque situe sa pointe, à $x'=\delta$. L'ouverture du cône est amplifiée.

```text
rayons solaires --->
####################....|....
###############..       |#######..
#############.          |##########.
###########.            |xx##########.
##########.             |xxxxx########.
#########.              |xxxxxxxx######.
---------o--------------Txxxxxxxxxxx*--o--------> x'
        L1            Terre           L2
#########.              |xxxxxxxx######.
##########.             |xxxxx########.
###########.            |xx##########.
#############.          |##########.
###############..       |#######..
####################....|....
```

## Bilan

- Pour une réflexion spéculaire, le transfert normal de quantité de mouvement donne $P=2u\cos^2\alpha$.
- Sous incidence normale, la voile modifie le coefficient de la force centrale en $1/r^2$. Avec une voile inclinée, le couple de la poussée produit une dérive radiale et une trajectoire en spirale dans l'approximation quasi circulaire.
- Près de la Terre, on équilibre les gravitations et la force centrifuge par une poussée à composante antisolaire. L'ombre totale retire une partie de la région d'équilibre aval.
