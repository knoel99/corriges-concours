# ENS MP — Physique MPI 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve commune aux ENS de Paris, Lyon et Cachan dure cinq heures, sans calculatrice. Ses 56 questions se répartissent en quatre parties indépendantes. Un miroir monté sur un micro-résonateur sert à étudier le refroidissement par contre-réaction, la mesure interférométrique d’un déplacement, la photodétection et les fluctuations du nombre de photons d’un laser.

## Partie 1 — Refroidissement d’un résonateur mécanique

### Q1

#### Solution

En l’absence de frottement, la deuxième loi de Newton donne

$$m\ddot x+Kx=0$$

La pulsation propre vaut donc

$$\boxed{\omega_0=\sqrt{\frac{K}{m}}}$$

Avec la fréquence proposée, $\omega_0=2\pi f_0$ donne $\omega_0\simeq 6{,}3\times10^6\,\mathrm{rad\,s^{-1}}$.

### Q2

#### Solution

Le mouvement libre vérifie

$$\ddot x+\gamma\dot x+\omega_0^2x=0$$

Les racines de l’équation caractéristique dans le régime pseudo-périodique s’écrivent

$$r_\pm=-\frac{\gamma}{2}\pm i\sqrt{\omega_0^2-\frac{\gamma^2}{4}}$$

La pulsation des oscillations libres vaut

$$\boxed{\omega=\sqrt{\omega_0^2-\frac{\gamma^2}{4}}}$$

Le développement en $\gamma/\omega_0$ ne comporte pas de terme linéaire.

$$\frac{\omega}{\omega_0}=1-\frac18\left(\frac{\gamma}{\omega_0}\right)^2+O\!\left(\left(\frac{\gamma}{\omega_0}\right)^4\right)$$

Pour une force sinusoïdale de pulsation $\Omega$, il faut minimiser $(\omega_0^2-\Omega^2)^2+\gamma^2\Omega^2$ pour trouver le maximum de l’amplitude de déplacement. Le maximum correspond à $\sqrt{\omega_0^2-\gamma^2/2}$. Il donne aussi $\omega_0$ au premier ordre en $\gamma/\omega_0$.

### Q3

#### Solution

Avec une vitesse initiale nulle, la solution est

$$x(t)=x_0 e^{-\gamma t/2}\left[\cos(\omega t)+\frac{\gamma}{2\omega}\sin(\omega t)\right]$$

Pour $x_0>0$, le tracé part de $x_0$ avec une tangente horizontale et une courbure négative. Il oscille autour de zéro, avec une pseudo-période $2\pi/\omega$ et des maxima et minima de module décroissant. Les premiers extrema se placent ainsi.

| Abscisse | Ordonnée | Sens du tracé à partir de ce point |
| --- | --- | --- |
| $0$ | $x_0$ | décroissant |
| $\pi/\omega$ | $-x_0e^{-\gamma\pi/(2\omega)}$ | croissant |
| $2\pi/\omega$ | $x_0e^{-\gamma\pi/\omega}$ | décroissant |
| $3\pi/\omega$ | $-x_0e^{-3\gamma\pi/(2\omega)}$ | croissant |

```text
x/x0
  ^
1 **
  | *                 *
  |  *              ** **                ***
  |   *            *     *             **   **              ***
  |               *       *           *       *           **
0 +----*---------*---------*---------*---------*---------*-----> t
  |     *       *           *       *           **     **
  |      *                   *     *              *****
  |       *   **              *****
  |        ***
  |
```

Les extrema suivants se placent sur les courbes $\pm x_0e^{-\gamma t/2}$. Le tracé pour $x_0<0$ s’obtient par symétrie autour de l’axe des temps.

### Q4

#### Solution

En prenant l’origine de l’énergie élastique au repos du ressort,

$$E_c(t)=\frac12m\dot x(t)^2$$

$$E_p(t)=\frac12Kx(t)^2$$

$$\boxed{E_m(t)=\frac12m\dot x(t)^2+\frac12Kx(t)^2}$$

### Q5

#### Solution

Dans un gaz à l’équilibre sans écoulement moyen, la composante fluctuante des chocs suivant $Ox$ est centrée. La contribution systématique dépendant de la vitesse est déjà comptée dans $F_v$. La moyenne statistique de $F_T$ est donc nulle, comme sa moyenne temporelle sur un échantillonnage suffisamment long en régime stationnaire. Une réalisation quelconque peut fluctuer sur une période.

Dans le modèle sinusoïdal de l’énoncé, intégrer l’équation du mouvement sur une période donne aussi une moyenne nulle, puisque $x$, $\dot x$ et $\ddot x$ ont chacun une moyenne nulle.

### Q6

#### Solution

La moyenne du carré du cosinus sur une période vaut $1/2$.

$$\langle E_p\rangle=\frac14Kx_T^2$$

L’équipartition donne alors

$$\boxed{x_T=\sqrt{\frac{2k_BT}{K}}}$$

De même, $\langle E_c\rangle=m\omega_0^2x_T^2/4$, ce qui donne la même amplitude.

### Q7

#### Solution

Pour $m=10^{-7}\,\mathrm{kg}$ et $f_0=10^6\,\mathrm{Hz}$, la raideur $m(2\pi f_0)^2$ vaut environ $4{,}0\times10^6\,\mathrm{N\,m^{-1}}$. À $T\simeq300\,\mathrm K$,

$$x_T=\sqrt{\frac{2k_BT}{m(2\pi f_0)^2}}$$

$$\boxed{x_T\simeq4{,}6\times10^{-14}\,\mathrm m}$$

L’amplitude vaut quelques dizaines de femtomètres.

### Q8

#### Solution

La puissance mécanique totale des forces autres que celle du ressort donne

$$\frac{\mathrm dE_m}{\mathrm dt}=F_T\dot x-m\gamma\dot x^2$$

En régime thermique stationnaire, le membre de gauche est de moyenne nulle. Avec $m\langle\dot x^2\rangle=k_BT$ par équipartition,

$$P_{F_T}=m\gamma\langle\dot x^2\rangle$$

$$\boxed{P_{F_T}=\gamma k_BT}$$

### Q9

#### Solution

La dissipation moyenne vaut désormais $m\gamma(1+g)\langle\dot x^2\rangle$. L’approximation sinusoïdale en régime faiblement amorti donne

$$\langle\dot x^2\rangle\simeq\frac12\omega_0^2x_{\mathrm{cr}}^2$$

À l’équilibre du bilan de puissance,

$$\frac12m\gamma(1+g)\omega_0^2x_{\mathrm{cr}}^2=\gamma k_BT$$

Pour $\gamma>0$, on obtient

$$\boxed{x_{\mathrm{cr}}=\frac{x_T}{\sqrt{1+g}}}$$

### Q10

#### Solution

Dans l’approximation harmonique, l’énergie vaut $Kx_{\mathrm{cr}}^2/2$. Par Q6 et Q9,

$$\boxed{E_{m,\mathrm{cr}}=\frac{k_BT}{1+g}}$$

En identifiant cette énergie à l’énergie mécanique moyenne $k_BT'$ d’un oscillateur à l’équilibre thermique, on définit

$$\boxed{T'=\frac{T}{1+g}}$$

### Q11

#### Solution

Une augmentation de pression accroît le taux de collisions. À température fixée, le gaz augmente à la fois le frottement $\gamma$ et la puissance fluctuante $\gamma k_BT$ qu’il fournit. L’équilibre du bilan laisse donc $\langle E_m\rangle=k_BT$ et **l’amplitude thermique reste inchangée** à raideur fixée. La contre-réaction de Q9 ajoute une dissipation sans accroître l’excitation du gaz.


## Partie 2 — Mesure de petits déplacements

### Q12

#### Solution

Notons $a_0$ l’amplitude complexe incidente et $\varphi_j$ la phase acquise lors d’un aller-retour dans le bras du miroir $M_j$, à une phase commune près.

D’après les figures 5 et 6, $Ph_1$ reçoit le retour transmis de $M_1$. Il reçoit aussi le retour de $M_2$, réfléchi sur la face de coefficient $-r$. Vers $Ph_2$, les deux contributions sont respectivement réfléchi-réfléchi et transmis-transmis. Le circulateur achemine ce second faisceau sans modifier son amplitude.

$$a_1=rt\,a_0\bigl(e^{i\varphi_1}-e^{i\varphi_2}\bigr)$$

$$a_2=a_0\bigl(r^2e^{i\varphi_1}+t^2e^{i\varphi_2}\bigr)$$

L’aller-retour double la différence de marche. En posant

$$\theta(t)=\frac{4\pi}{\lambda}\bigl(\Delta L_0+x(t)\bigr)$$

et en prenant les modules au carré avec $r=t=1/\sqrt2$, on obtient

$$\boxed{I_1=\frac{I_0}{2}\bigl(1-\cos\theta(t)\bigr)}$$

$$\boxed{I_2=\frac{I_0}{2}\bigl(1+\cos\theta(t)\bigr)}$$

À bras égaux, $Ph_1$ est sombre et $Ph_2$ reçoit toute l’intensité incidente.

### Q13

#### Solution

La différence des intensités donne $s(t)=\eta I_0\cos\theta(t)$. Pour $\lvert 4\pi x/\lambda\rvert\ll1$, le développement à l’ordre un donne $s(t)\simeq s_0+\alpha x(t)$. En notant $\theta_0=4\pi\Delta L_0/\lambda$,

$$\boxed{s_0=\eta I_0\cos\theta_0}$$

$$\boxed{\alpha=-\frac{4\pi\eta I_0}{\lambda}\sin\theta_0}$$

### Q14

#### Solution

La pente est maximale et positive pour $\sin\theta_0=-1$. On choisit donc

$$\boxed{\Delta L_0=-\frac{\lambda}{8}+n\frac{\lambda}{2}}$$

où $n$ est entier. Les deux photorécepteurs reçoivent alors la même intensité à l’équilibre, d’où $s_0=0$. La pente vaut

$$\boxed{\alpha_{\max}=\frac{4\pi\eta I_0}{\lambda}}$$

### Q15

#### Solution

Pour une dérive $D$, on développe la réponse autour de $\Delta L_0+D$. Au réglage de Q14, la pente devient

$$\alpha'=\alpha_{\max}\cos\!\left(\frac{4\pi D}{\lambda}\right)$$

**Une dérive de $\lambda/8$ en module suffit à annuler la sensibilité au premier ordre.** La pente change de signe au passage de ce seuil.

### Q16

#### Solution

On écrit la sortie exacte au réglage initial sous la forme $s(t)=\eta I_0\sin(4\pi(D(t)+x(t))/\lambda)$. Avec $D(t)=\lambda t/t_d$, un développement en $x$ seul donne $s(t)\simeq s'_0(t)+\alpha'(t)x(t)$, où

$$\boxed{s'_0(t)=\eta I_0\sin\!\left(\frac{4\pi t}{t_d}\right)}$$

$$\boxed{\alpha'(t)=\alpha_{\max}\cos\!\left(\frac{4\pi t}{t_d}\right)}$$

Le premier zéro donne le temps caractéristique $t_{\mathrm{exp}}\sim t_d/8$, soit de l’ordre de la seconde. Une sensibilité quasi constante exige de rester en deçà de cette échelle. Pour une perte relative admissible $\varepsilon$ entre 0 et 1, la limite sur la première plage est

$$t_\varepsilon=\frac{t_d}{4\pi}\arccos(1-\varepsilon)$$

### Q17

#### Solution

La période mécanique vaut $1/f_0=1\,\mathrm{\mu s}$. Il s’écoule de l’ordre de $10^6$ périodes avant le premier zéro de sensibilité. **Une acquisition brève permet donc d’observer un grand nombre d’oscillations à sensibilité presque constante.** Pour une mesure prolongée, il faut stabiliser le point de fonctionnement.

### Q18

#### Solution

Dans le régime linéaire, $l_C=\beta s$. Il vient

$$s=\alpha_{\max}(D-\beta s+x)$$

En posant $G=\beta\alpha_{\max}$, on isole le signal

$$\boxed{s(t)=\frac{\alpha_{\max}}{1+G}\bigl(D(t)+x(t)\bigr)}$$

### Q19

#### Solution

La différence résiduelle de longueur des bras vaut

$$\Delta L(t)-\Delta L_0=\frac{D(t)+x(t)}{1+G}$$

La sortie du régime linéaire est estimée par un résidu de l’ordre de $\lambda/8$. Avec $D(t)=\lambda t/t_d$ et $x(t)$ de faible amplitude, on trouve

$$\boxed{t_{\max}\sim\frac{(1+G)t_d}{8}}$$

Pour $G$ de l’ordre de $10^3$ et $t_d$ de l’ordre de $10\,\mathrm s$, cela donne environ $1{,}3\times10^3\,\mathrm s$, soit une vingtaine de minutes. Pour garder une marge de linéarité, la durée d’acquisition doit rester inférieure à cette échelle.

### Q20

#### Solution

Le coefficient de $x(t)$ dans l’expression de Q18 est

$$\boxed{\alpha_{\mathrm{asservie}}=\frac{\alpha_{\max}}{1+\beta\alpha_{\max}}}$$

Le gain de mesure est divisé par $1+\beta\alpha_{\max}$ puisque la platine compense aussi le mouvement du résonateur.

### Q21

#### Solution

À basse pulsation le gain tend vers 1. À haute pulsation son module décroît comme $\omega_c/\lvert\omega\rvert$. C’est un **passe-bas du premier ordre**, de pulsation de coupure $\omega_c$. Pour transmettre la dérive lente et atténuer l’oscillation dans la voie de commande, on choisit

$$\boxed{\frac{1}{t_d}\ll\omega_c}$$

$$\boxed{\omega_c\ll\omega_0}$$

### Q22

#### Solution

En notation complexe, $u_C(\omega)=H(\omega)s(\omega)$. Le déplacement de la platine vaut $l_C(\omega)=\beta u_C(\omega)$. Dans la boucle linéarisée,

$$\boxed{s(\omega)=\frac{\alpha_{\max}\bigl(D(\omega)+x(\omega)\bigr)}{1+G H(\omega)}}$$

Pour les variations lentes, $H\simeq 1$ et la dérive résiduelle garde la pente de Q19, à un transitoire près. Pour une rampe démarrant à $t=0$ avec la boucle initialement au repos et hors oscillations du miroir, le résidu $e_D=D-l_C$ se calcule à partir de $\dot l_C+(1+G)\omega_c l_C=G\omega_c D$.

$$e_D(t)=\frac{\lambda}{t_d}\left[\frac{t}{1+G}+\frac{G\bigl(1-e^{-(1+G)\omega_c t}\bigr)}{(1+G)^2\omega_c}\right]$$

Le second terme entre crochets ne produit qu’un décalage borné, négligeable devant le seuil de linéarité une fois multiplié par $\lambda/t_d$, si $\omega_c t_d\gg1$ pour le grand gain considéré. **La durée reste de l’ordre de $t_{\max}$.**

À la pulsation mécanique, il faut $G|H(\omega_0)|\ll1$ pour retrouver une sensibilité voisine de $\alpha_{\max}$. Une fenêtre de coupure suffisante est donc

$$\boxed{\frac{1}{t_d}\ll\omega_c}$$

$$\boxed{\omega_c\ll\frac{\omega_0}{1+G}}$$

Elle est large ici. Par exemple une coupure de l’ordre de $10^2\,\mathrm{rad\,s^{-1}}$ satisfait les deux contraintes pour $G\simeq10^3$.

## Partie 3 — Le photodétecteur

### Q23

#### Solution

Chaque photon apporte l’énergie $hc/\lambda$. Le débit de photons est la puissance captée divisée par cette énergie.

$$\boxed{\Phi=\frac{P\lambda}{hc}}$$

### Q24

#### Solution

Dans la photodiode idéale, chaque photon produit une charge collectée de module $e$. Le courant inverse positif vaut $i_D=e\Phi$. En identifiant avec $i_D=\kappa P$,

$$\boxed{\kappa=\frac{e\lambda}{hc}}$$

### Q25

#### Solution

Pour $\lambda=630\,\mathrm{nm}$, l’énergie par photon est d’environ $3{,}1\times10^{-19}\,\mathrm J$. Le rapport $e/E_{\mathrm{ph}}$ donne

$$\boxed{\kappa\simeq0{,}51\,\mathrm{A\,W^{-1}}}$$

### Q26

#### Solution

Sur la figure 10, la tension du nœud commun aux photodiodes est recopiée en sortie par le suiveur. L’amplificateur idéal ne prélève pas de courant à son entrée. Le photocourant de la diode éclairée par $P_2$ entre dans ce nœud et celui de la diode éclairée par $P_1$ en sort. La loi des nœuds donne

$$\frac{s}{R}=\kappa(P_2-P_1)$$

$$\boxed{s=\kappa R(P_2-P_1)}$$

### Q27

#### Solution

Les tensions inverses aux bornes des photodiodes sont

$$u_{D1}=V_{\mathrm{cc}}+s$$

$$u_{D2}=V_{\mathrm{cc}}-s$$

Pour qu’elles dépassent ou atteignent toutes deux $10\,\mathrm V$, il faut $\lvert s\rvert\le5\,\mathrm V$. Dans ces conditions, la sortie reste entre les tensions d’alimentation. L’écart de puissance maximal est $P_{\max}=10\,\mathrm{mW}$, obtenu lorsqu’une diode reçoit cette puissance et l’autre aucune. La sensibilité $\kappa R$ croît avec $R$, d’où

$$R_{\max}=\frac{V_{\mathrm{cc}}-10\,\mathrm V}{\kappa P_{\max}}$$

$$\boxed{R_{\max}\simeq 9{,}8\times10^2\,\Omega}$$

Avec la photosensibilité idéale de Q25, une valeur de $980\,\Omega$ respecte la contrainte et donne un gain proche du maximum.

### Q28

#### Solution

Les deux capacités sont reliées au nœud commun et à des potentiels d’alimentation fixes. Leur courant total sortant du nœud est $2C\dot s$. La loi des nœuds devient

$$2C\dot s+\frac{s}{R}=\kappa(P_2-P_1)$$

La composante continue de $P_2-P_1$ est nulle. En prenant les amplitudes complexes selon la convention $e^{i\omega t}$, le signal forcé vérifie

$$\underline s=\frac{2\kappa RP_0\xi}{1+i\,2RC\omega}$$

Il en résulte en régime permanent

$$\boxed{s(t)=\frac{2\kappa RP_0\xi}{\sqrt{1+(2RC\omega)^2}}\cos\!\bigl(\omega t-\arctan(2RC\omega)\bigr)}$$

### Q29

#### Solution

Le montage est un passe-bas à une constante de temps $2RC$. À la coupure, le module du gain est divisé par $\sqrt2$ par rapport au gain statique.

$$\boxed{f_c=\frac{1}{4\pi RC}}$$

### Q30

#### Solution

Avec $R$ choisi en Q27 et $C\simeq1\,\mathrm{nF}$, on obtient $f_c\simeq8\times10^4\,\mathrm{Hz}$. À $1\,\mathrm{MHz}$, le rapport du gain au gain statique vaut

$$\frac{1}{\sqrt{1+(f_0/f_c)^2}}\simeq0{,}08$$

Pour $P_0=5\,\mathrm{mW}$, il reste une amplitude d’environ $0{,}4\,\xi\,\mathrm V$ sur les $5\,\xi\,\mathrm V$ qu’aurait données le gain statique.

Le retard de phase est d’environ $85^\circ$. **Ce montage avec la résistance de Q27 est donc inadapté à une mesure directe au gain statique à $1\,\mathrm{MHz}$.** Réduire fortement $R$ améliorerait la bande passante, au prix d’une conversion courant-tension plus faible.

### Q31

#### Solution

Sur la figure 12, la contre-réaction de chacun des deux premiers étages impose à l’entrée inverseuse le potentiel nul de l’entrée non inverseuse. L’anode de la photodiode est au potentiel $-V_{\mathrm{cc}}$ et la cathode à cette masse virtuelle. La tension inverse vaut donc constamment $V_{\mathrm{cc}}$. Comme le courant capacitif est proportionnel à sa dérivée temporelle, **chaque capacité parasite a un courant nul dans ce modèle d’amplificateur idéal**.

### Q32

#### Solution

Notons $v_1$ et $v_2$ les sorties des deux premiers étages. Dans chaque étage, le photocourant sort du nœud de masse virtuelle en direction de $-V_{\mathrm{cc}}$. Le courant fourni par la résistance de rétroaction $R'$ impose

$$v_i=\kappa R'P_i$$

pour $i=1$ et $i=2$. À l’étage 3, le diviseur formé de deux résistances $R$ impose $v_+=v_2/2$. En régime linéaire, $v_-=v_+$. La loi des nœuds à l’entrée inverseuse donne

$$\frac{v_1-v_-}{R}+\frac{s-v_-}{R}=0$$

La sortie est donc la différence $v_2-v_1$.

$$\boxed{s=\kappa R'(P_2-P_1)}$$

Les quatre résistances $R$ de l’étage 3 donnent un gain différentiel unitaire.

## Partie 4 — Fluctuations d’intensité d’un laser

#### 4.1 — Le laser

### Q33

#### Solution

**LASER** signifie *Light Amplification by Stimulated Emission of Radiation*, soit amplification de lumière par émission stimulée de rayonnement.

### Q34

#### Solution

Le premier laser a fonctionné en **1960**. Theodore Maiman a réalisé un laser à rubis.

### Q35

#### Solution

La lumière laser est **directive, spectralement étroite et cohérente**. Le faisceau diverge peu et sa faible largeur spectrale favorise la cohérence temporelle. Les relations de phase à travers le faisceau traduisent aussi sa cohérence spatiale. Une ampoule à incandescence émet un spectre thermique large dans de nombreuses directions, avec une faible cohérence.

### Q36

#### Solution

À un mètre d’une ampoule supposée isotrope, une pupille de diamètre $3\,\mathrm{mm}$ présente une aire $S_p\simeq7\times10^{-6}\,\mathrm{m^2}$. En majorant la puissance rayonnée par les $100\,\mathrm W$ électriques, la puissance entrant dans la pupille est bornée par

$$P_{\mathrm{pupille}}\le(100\,\mathrm W)\frac{S_p}{4\pi r^2}$$

$$P_{\mathrm{pupille}}\lesssim6\times10^{-5}\,\mathrm W$$

Un faisceau laser de $10\,\mathrm{mW}$ plus étroit que la pupille peut apporter la quasi-totalité de sa puissance dans l’œil.

Pour un faisceau peu divergent, la diffraction donne une taille de tache de l’ordre de $\lambda f/D$. Avec une longueur d’onde de $0{,}6\,\mathrm{\mu m}$, une focale oculaire de $17\,\mathrm{mm}$ et un diamètre éclairé de quelques millimètres, le rayon de la tache est de l’ordre de $10\,\mathrm{\mu m}$. Un filament de quelques millimètres vu à un mètre forme une image rétinienne de quelques dizaines de micromètres. Le flux laser, bien supérieur au flux capté de l’ampoule, est concentré sur une très petite aire. L’éclairement énergétique de cette tache peut atteindre **quelques $10^7\,\mathrm{W\,m^{-2}}$**, d’où le danger pour la rétine.

### Q37

#### Solution

La durée d’un aller-retour est $2L/c$. Le nombre de rencontres avec le miroir avant jusqu’à la première transmission suit une loi géométrique de paramètre $T$. Sa moyenne vaut $1/T$. Le décalage entre la création du photon et sa première rencontre avec le miroir est de l’ordre d’un aller-retour au plus. Pour $T\ll1$,

$$\boxed{t_{\mathrm{vie}}\simeq\frac{2L}{cT}}$$

### Q38

#### Solution

Le miroir avant transmet la fraction $T$ de la puissance incidente sur sa face intérieure, d’où

$$P_{\mathrm{in}}=\frac{P}{T}$$

$$\boxed{P_{\mathrm{in}}=0{,}20\,\mathrm W}$$

Par Q37, avec $L=0{,}20\,\mathrm m$ et $T=0{,}05$,

$$\boxed{t_{\mathrm{vie}}\simeq2{,}7\times10^{-8}\,\mathrm s}$$

#### 4.2 — Statistique des photons émis par un laser

### Q39

#### Solution

L’énergie incidente sur le miroir avant pendant $\tau$ vaut $P_{\mathrm{in}}\tau$. En la divisant par l’énergie $hc/\lambda$ d’un photon et en utilisant $P_{\mathrm{in}}=P/T$, on trouve

$$\boxed{N=\frac{P\tau\lambda}{Thc}}$$

### Q40

#### Solution

Dans le modèle, chaque incidence est un essai de Bernoulli indépendant de probabilité de transmission $T$. Les $k$ transmissions peuvent être placées parmi les $N$ incidences de $\binom Nk$ façons.

$$\boxed{p_k=\binom Nk T^k(1-T)^{N-k}}$$

### Q41

#### Solution

On pose $T=\mu/N$. Pour $k$ fixé,

$$\binom Nk\left(\frac{\mu}{N}\right)^k=\frac{\mu^k}{k!}\prod_{j=0}^{k-1}\left(1-\frac{j}{N}\right)$$

Le produit tend vers 1, avec la convention du produit vide pour $k=0$. Par ailleurs,

$$(N-k)\ln\!\left(1-\frac{\mu}{N}\right)\longrightarrow-\mu$$

Par exponentiation de ce dernier terme et multiplication par le premier facteur,

$$\boxed{p_k\longrightarrow\frac{\mu^k}{k!}e^{-\mu}}$$

### Q42

#### Solution

Dans la somme de la moyenne, le terme $k=0$ est nul et $k/k!=1/(k-1)!$ pour $k\ge1$. Le changement d’indice $j=k-1$ donne

$$\bar k=\mu e^{-\mu}\sum_{j=0}^{\infty}\frac{\mu^j}{j!}$$

La somme vaut $e^\mu$, d’où

$$\bar k=\mu$$

$$\boxed{\bar k=NT}$$

La fraction moyenne des incidences qui donnent une transmission est $T$, conformément à la transmission en intensité du miroir.

### Q43

#### Solution

Le facteur $k(k-1)$ annule les termes $k=0$ et $k=1$. Le changement d’indice $j=k-2$ donne

$$\overline{k(k-1)}=\mu^2 e^{-\mu}\sum_{j=0}^{\infty}\frac{\mu^j}{j!}$$

Par conséquent, $\overline{k^2}=\mu^2+\mu$ et la variance est $\mu$.

$$\boxed{\sigma(k)=\sqrt{\mu}}$$

La puissance mesurée est proportionnelle au nombre de photons reçus pendant $\tau$. Avec $\mu=P\tau\lambda/(hc)$,

$$\boxed{\frac{\sigma(k)}{\bar k}=\sqrt{\frac{hc}{P\tau\lambda}}}$$

### Q44

#### Solution

Pour $\lambda=630\,\mathrm{nm}$, l’énergie d’un photon vaut environ $3{,}1\times10^{-19}\,\mathrm J$. À $P=10\,\mathrm{mW}$, le débit moyen est donc d’environ $3{,}2\times10^{16}\,\mathrm{s^{-1}}$. En appliquant Q43 pour une mesure de durée $1\,\mathrm s$,

$$\boxed{\frac{\sigma(k)}{\bar k}\simeq5{,}6\times10^{-9}}$$

Pour une mesure de durée $1\,\mathrm{ns}$,

$$\boxed{\frac{\sigma(k)}{\bar k}\simeq1{,}8\times10^{-4}}$$

#### 4.3 — Réduction des fluctuations d’intensité

### Q45

#### Solution

On oriente $Ox$ dans le sens de propagation incidente. À la réflexion, la composante de la quantité de mouvement du photon passe de $h/\lambda$ à $-h/\lambda$. Chaque photon cède au miroir l’impulsion $2h/\lambda$ selon $Ox$.

Pendant $\mathrm dt$, le miroir reçoit en moyenne $P\lambda\,\mathrm dt/(hc)$ photons, ce qui donne

$$\overline F=\frac{2P}{c}$$

L’équilibre quasi statique avec la force de rappel impose $K\bar x=\overline F$.

$$\boxed{\bar x=\frac{2P}{Kc}}$$

### Q46

#### Solution

Les $k_n$ photons occupent initialement une longueur $c\tau$.

$$\boxed{d_n=\frac{k_n}{c\tau}}$$

### Q47

#### Solution

À $t_n$, le premier photon du paquet suivant se trouve à l’abscisse $x_n-c\tau$. Il atteint le miroir en $x_{n+1}$ après avoir parcouru $c(t_{n+1}-t_n)$. On en déduit

$$\boxed{t_{n+1}-t_n=\tau+\frac{x_{n+1}-x_n}{c}}$$

### Q48

#### Solution

À $t_{n+1}$, le front du paquet réfléchi a atteint l’abscisse $x_n-c(t_{n+1}-t_n)$, tandis que son arrière se trouve en $x_{n+1}$. Leur séparation est la longueur réfléchie.

$$\ell'_n=x_{n+1}-x_n+c(t_{n+1}-t_n)$$

Par Q47,

$$\boxed{\ell'_n=c\tau+2(x_{n+1}-x_n)}$$

Le nombre de photons est conservé à la réflexion.

$$\boxed{d'_n=\frac{k_n}{c\tau+2(x_{n+1}-x_n)}}$$

### Q49

#### Solution

Quand le miroir part de sa position moyenne, un paquet plus dense que la moyenne tend à accroître la pression de radiation. Le miroir recule, de sorte que $x_{n+1}-x_n>0$. Le paquet s’allonge après réflexion et sa densité diminue. Pour un paquet moins dense, le rappel élastique ramène le miroir vers la source. Le paquet se raccourcit et sa densité augmente s’il contient des photons. **Le mouvement du miroir atténue ainsi l’écart à la densité moyenne dans le régime de faibles déplacements étudié ensuite, lorsque le paquet précédent a laissé le miroir en $\bar x$.** Pour une position initiale quelconque, le changement de densité dépend du déplacement pendant le paquet.

### Q50

#### Solution

L’impulsion cédée par les $k_n$ photons, comptée suivant $Ox$, vaut

$$\boxed{\Delta p_n=\frac{2hk_n}{\lambda}}$$

La force moyenne associée s’obtient en divisant l’impulsion par la durée de Q47, avec $x_n=\bar x$.

$$\boxed{F_n=\frac{2hc\,k_n}{\lambda(c\tau+x_{n+1}-\bar x)}}$$

### Q51

#### Solution

À l’instant $t_{n+1}$, l’équilibre des forces impose $Kx_{n+1}=F_n$. On multiplie par $c\tau+x_{n+1}-\bar x$, qui est positif puisque c’est $c$ fois la durée d’interaction.

$$\boxed{x_{n+1}^2-x_{n+1}(\bar x-c\tau)-\frac{2hc}{\lambda K}k_n=0}$$

### Q52

#### Solution

On élimine $P$ entre $\bar x=2P/(Kc)$ et $\bar k=P\tau\lambda/(hc)$.

$$\frac{2hc}{\lambda K}=\frac{c\tau\bar x}{\bar k}$$

L’équation de Q51 s’écrit alors

$$\boxed{x_{n+1}(c\tau+x_{n+1}-\bar x)=c\tau\bar x\,\frac{k_n}{\bar k}}$$

### Q53

#### Solution

Puisque $\lvert x_{n+1}-\bar x\rvert\ll c\tau$, le facteur entre parenthèses en Q52 est équivalent à $c\tau$. Sur la branche physique où la force de rappel s’oppose à la pression de radiation,

$$\boxed{x_{n+1}\simeq\bar x\frac{k_n}{\bar k}}$$

### Q54

#### Solution

Le rapport $k_n/\bar k$ est égal à $d_n/\bar d$. En reportant le déplacement de Q53 dans la longueur réfléchie de Q48, on obtient, dans la même approximation,

$$\boxed{d'_n\simeq\frac{d_n}{1+A(d_n-\bar d)/\bar d}}$$

$$\boxed{A=\frac{2\bar x}{c\tau}}$$

### Q55

#### Solution

La densité moyenne du faisceau réfléchi est le nombre total de photons divisé par la longueur totale du train. Pour $M$ paquets consécutifs, la somme des longueurs réfléchies est télescopique.

$$\sum_{n=1}^M\ell'_n=Mc\tau+2(x_{M+1}-x_1)$$

Les photons sont conservés et le terme de bord est négligeable devant $Mc\tau$ sur un long train. **La densité moyenne réfléchie pondérée par les longueurs des paquets vaut donc $\bar d$.** La moyenne arithmétique par paquet vaut aussi $\bar d$ à l’ordre linéaire en fluctuation utilisé en Q56.

### Q56

#### Solution

On pose $\delta_n=(d_n-\bar d)/\bar d$. Cette fluctuation est centrée et son écart-type vaut $1/\sqrt{\bar k}$ par Q43. Dans le modèle de Q54,

$$\frac{d'_n}{\bar d}=1+(1-A)\frac{\delta_n}{1+A\delta_n}$$

Le développement au premier ordre en $\delta_n$ conserve le terme croisé $A\delta_n$.

$$d'_n=\bar d+(1-A)(d_n-\bar d)+O(\bar d A\delta_n^2)$$

Le reste est d’ordre supérieur en fluctuation et peut décaler la moyenne arithmétique d’un ordre relatif $A/\bar k$. Comme $0<A\ll1$, la partie linéaire donne

$$\boxed{\sigma(d'_n)\simeq(1-A)\sigma(d_n)}$$

La réduction est faible, car le recul moyen est très petit devant la longueur du paquet.

## Bilan

Le bilan de puissance de l’oscillateur relie l’amplitude thermique à l’équipartition et donne la baisse de température effective par contre-réaction. Le Michelson transforme le déplacement en phase. L’asservissement filtré compense la dérive lente en conservant la sensibilité à la fréquence mécanique. Le photodétecteur différentiel convertit les puissances en tension. Une polarisation inverse constante supprime le courant des capacités parasites dans le modèle idéal. La statistique de Poisson fixe le bruit relatif de comptage. Le mouvement du miroir sous l’effet de la pression de radiation atténue légèrement les fluctuations des paquets réfléchis.
