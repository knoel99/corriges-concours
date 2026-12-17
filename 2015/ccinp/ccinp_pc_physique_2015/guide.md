# CCINP PC — Physique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a7865b2828da4d43bd7f1b57de11a308f8d9ee13#diff-534166966ef1711ceb96973a4eba14a1eb8cdfac225ff05391290fa709d8177a) |

## Présentation du sujet

Épreuve spécifique de physique des Concours communs polytechniques (CCP, aujourd'hui CCINP), filière PC, session 2015 (durée 4 h, calculatrice autorisée). Le sujet comporte **trois problèmes indépendants** et **37 questions**.

- **Problème A (Q1–Q16)** : thermohydraulique du combustible d'un REP — conduction dans une plaque avec source volumique (équation de la chaleur), solide composite, pertes de charge dans le canal de refroidissement (conservation de la masse, bilan d'enthalpie, bilan de quantité de mouvement, Reynolds et Blasius) ;
- **Problème B (Q17–Q21)** : lunette astronomique — réglage afocal, grossissement, pupille de sortie, champ, aberration chromatique ;
- **Problème C (Q22–Q37)** : récupération d'énergie vibratoire — résonateur masse-ressort (fonction de transfert, facteur de qualité), transduction électrostatique (Gauss, condensateur variable, cycle de récupération) et électromagnétique (Faraday).

**Notions mobilisées** : équation de la chaleur, résistances thermiques en série, loi de Fourier ; conservation de la masse et premier principe en système ouvert ; théorème de la quantité de mouvement en écoulement permanent ; pertes de charge (accélération, gravité, frottement, $D_H$, $Re$, Blasius) ; optique géométrique paraxiale (conditions de Gauss, lentilles minces, afocalité, grossissement, pupille, aberrations) ; oscillateur harmonique forcé et filtre du 2nd ordre ; électrostatique (Gauss, condensateur plan, énergie) ; induction de Faraday.

**Difficulté et gestion du temps** — Les poids indicatifs des problèmes A, B et C sont de 50 %, 15 % et 35 %. Sur 4 h, cela correspond à environ 2 h, 35 min et 1 h 25 min. Réserver du temps aux tracés et lire sur les figures le sens des axes, les positions des armatures et les pièces mobiles.

## Problème A — Thermohydraulique du combustible nucléaire d'un REP

Ce problème enchaîne une étude de conduction dans la plaque combustible (Q1–Q6) puis une étude d'écoulement dans le canal de refroidissement (Q7–Q16).

**Rappels de cours** — La loi de Fourier s'écrit $\vec{q} = -\lambda\overrightarrow{\mathrm{grad}}\,T$. L'équation de la chaleur $\rho c\,\partial T/\partial t = \phi_v + \lambda\Delta T$ se réduit en régime permanent unidirectionnel à $\lambda T'' + \phi_v = 0$.

Côté fluide, la conservation locale de la masse s'écrit $\partial\rho/\partial t + \mathrm{div}(\rho\vec{v}) = 0$. Dans le bilan fourni, $D_m\,dh$ est la **puissance** thermique reçue par une tranche du canal. Pour le bilan de quantité de mouvement, conserver le sens de l'axe $z$ et les signes des intégrales de l'énoncé.

### Q1 (A.1.1)
> [!INDICATION]
> Examiner les unités de la puissance volumique et de la puissance demandée.

> [!INDICATION]
> Exprimer toutes les dimensions de la plaque en cm. Son épaisseur est $2e$.

#### Solution
Volume de combustible : $V = 2e\cdot l\cdot H = 4{,}0\times10^{-3}\times7{,}5\times10^{-2}\times1{,}0 = 3{,}00\times10^{-4}\ \text{m}^3 = 300\ \text{cm}^3$.

$$P_{th} = \phi_v\cdot V$$

$$P_{th} = 500\ \text{W·cm}^{-3}\times300\ \text{cm}^3 = 1{,}5\times10^{5}\ \text{W}$$

$$\boxed{P_{th} = 150\ \text{kW}}$$

> [!METHODE]
> Toute puissance volumique s'intègre sur le volume. Si elle est uniforme, $P=\phi_v V$. Convertir $\phi_v$ en W·m$^{-3}$ ou le volume en cm³.

### Q2 (A.1.2)
> [!INDICATION]
> En régime permanent et conduction 1D selon $x$, poser $\lambda T'' + \phi_v = 0$ et intégrer deux fois ; les constantes se règlent avec $T(-e)=T_1$, $T(e)=T_2$.

> [!INDICATION]
> Repérer le sommet de la parabole et vérifier qu'il se trouve dans la plaque. Sinon, comparer les températures aux deux bords.

#### Solution
En régime permanent, seule subsiste la dérivée seconde selon $x$.

$$\lambda\frac{d^2T}{dx^2} + \phi_v = 0$$

On intègre deux fois et on impose $T(-e)=T_1$ et $T(e)=T_2$.

$$T(x) = -\frac{\phi_v}{2\lambda}x^2 + \frac{T_2-T_1}{2e}x + \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda}$$

La parabole est concave puisque $T''=-\phi_v/\lambda<0$. Si son sommet appartient à $[-e,e]$, l'annulation de $T'$ donne

$$x_{max} = \frac{\lambda(T_2-T_1)}{2e\phi_v}$$

$$T_{max} = \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda} + \frac{\lambda(T_2-T_1)^2}{8e^2\phi_v}$$

Ces expressions valent pour $|T_2-T_1|\leq 2\phi_v e^2/\lambda$. Sinon, la température est monotone dans la plaque et le maximum vaut $\max(T_1,T_2)$, en $-e$ si $T_1>T_2$ et en $e$ si $T_2>T_1$.

> [!PIEGE]
> Ne pas oublier le terme linéaire en $x$ quand $T_1 \neq T_2$ : le sommet se décale du plan médian, mais l'axe de la parabole reste vertical.

### Q3 (A.1.3)
> [!INDICATION]
> Exploiter la symétrie des conditions aux limites. Avant l'application numérique, convertir $\phi_v$ en W·m$^{-3}$.

#### Solution
La symétrie impose un sommet au centre. Avec $\phi_v=5{,}0\times10^8\ \text{W·m}^{-3}$ et $e=2{,}0\times10^{-3}\ \text{m}$, la surélévation de température y vaut

$$
\begin{aligned}
\Delta T &= \frac{\phi_v e^2}{2\lambda}\\
&= \frac{5{,}0\times10^{8}\times(2{,}0\times10^{-3})^2}{2\times3{,}65}\ \text{K}\\
&\approx 274\ \text{K}.
\end{aligned}
$$

$$T(x) = 540\ \text{K} + \frac{\phi_v}{2\lambda}(e^2-x^2)$$

$$\boxed{x_{max} = 0}$$

$$\boxed{T_{max} \approx 814\ \text{K}}$$

**Profil** : parabole symétrique, $T(\pm e) = 540$ K, sommet 814 K en $x=0$.

```text
T (K)
 814 |                       .....*.....
 790 |                  .....           .....
 765 |               ...                     ...
 740 |             ..                           ..
 715 |           ..                               ..
 690 |         ..                                   ..
 665 |       ..                                       ..
 640 |     ..                                           ..
 615 |    .                                               .
 590 |  ..                                                 ..
 565 | .                                                     .
 540 |*                                                       *
     ++-------------+-------------+-------------+-------------+--> x (mm)
     -2            -1             0             1             2
```

### Q4 (A.1.4)
> [!INDICATION]
> Réutiliser les formules de Q2 avec $T_1 = 580$ K et $T_2 = 540$ K. Relier la température de la paroi à l'efficacité du refroidissement de chaque côté.

#### Solution
$$x_{max} = \frac{3{,}65\times(540-580)}{2\times2{,}0\times10^{-3}\times5{,}0\times10^{8}} = -7{,}3\times10^{-5}\ \text{m}$$

$$T_{max} \approx \left(560 + 274 + \frac{3{,}65\times40^2}{8\times(2{,}0\times10^{-3})^2\times5{,}0\times10^{8}}\right)\ \text{K}$$

$$\boxed{x_{max} \approx -73\ \mu\text{m}}$$

$$\boxed{T_{max} \approx 834\ \text{K}}$$

**Profil** de température dans la plaque, avec $T(-e)=580$ K et $T(e)=540$ K. Le sommet est décalé de 73 µm vers la paroi la plus chaude ($x<0$).

```text
T (K)
 834 |                      .....*.....
 810 |                 .....           .....
 785 |              ...                     ...
 760 |            ..                           ..
 735 |          ..                               ..
 710 |        ..                                   ..
 685 |      ..                                       ..
 660 |    ..                                           ..
 635 |   .                                               .
 610 | ..                                                 ..
 580 |*                                                     .
 560 |                                                       .
 540 |                                                        *
     ++-------------+-------------+-------------+-------------+--> x (mm)
     -2            -1             0             1             2
```

Pour comparer les deux refroidissements, la loi de Fourier donne les densités de flux **sortant** à gauche et à droite.

$$
\begin{aligned}
q_1&=\lambda T'(-e)=\phi_v e+\lambda\frac{T_2-T_1}{2e},\\
q_2&=-\lambda T'(e)=\phi_v e-\lambda\frac{T_2-T_1}{2e}.
\end{aligned}
$$

On a donc $q_2>q_1$. À fluide et géométrie identiques, un débit plus élevé limite l'échauffement de l'eau pour une même puissance reçue et favorise l'échange thermique avec la paroi. Le côté 2 reste le plus froid alors qu'il évacue le plus de chaleur, car le gradient de température y est plus fort en valeur absolue. On en déduit **$v_2>v_1$**.

> [!METHODE]
> Avec source uniforme et deux températures de paroi inégales, le sommet de la parabole se rapproche de la paroi la plus chaude.

### Q5 (A.2.1)
> [!INDICATION]
> Examiner la forme de $T(x)$ que permet l'équation de la chaleur sans source dans chacun des solides.

> [!INDICATION]
> Distinguer la continuité de la température de celle du flux. Que devient la pente lorsque la conductivité augmente ?

#### Solution
En régime permanent et sans source dans les deux solides, la conservation de l'énergie impose un flux thermique uniforme : $q = -\lambda\,dT/dx = \text{cste}$. Les profils sont donc **linéaires par morceaux**, **continus** en $x = e_1$ (pas de résistance de contact), et vérifient la relation suivante.

$$\frac{(dT/dx)_B}{(dT/dx)_A} = \frac{\lambda_A}{\lambda_B}$$

- **Profil 1 possible** si $\lambda_A<\lambda_B$, puisque la pente positive est plus forte dans A.
- **Profil 2 impossible** car les pentes de signes opposés imposeraient des flux de sens contraires à l'interface, sans source pour les alimenter.
- **Profil 3 impossible** car la portion courbe dans B contredit $T''=0$.
- **Profil 4 impossible** car le saut de température contredit le contact parfait.

Pour le profil 1, $T_2>T_0$. Le vecteur densité de flux $\vec q=q\,\vec e_x$ est dirigé vers les $x$ décroissants. En additionnant les écarts de température dans les deux solides, on obtient

$$q = \frac{T_0-T_2}{\dfrac{e_1}{\lambda_A}+\dfrac{e_2}{\lambda_B}}$$

La chute de température dans A vérifie $T_0-T(e_1)=q e_1/\lambda_A$, d'où

$$\boxed{T(e_1) = \frac{T_0\,\dfrac{e_2}{\lambda_B} + T_2\,\dfrac{e_1}{\lambda_A}}{\dfrac{e_1}{\lambda_A}+\dfrac{e_2}{\lambda_B}}}$$

> [!METHODE]
> Solide composite en série, sans source : penser « résistances thermiques en série », $R = e/(\lambda S)$, analogie électrique exacte.

### Q6 (A.2.2)
> [!INDICATION]
> Utiliser la symétrie du refroidissement. Dans quelles régions le terme de production de chaleur est-il présent ?

#### Solution
À cote $z$ fixée, les conditions de refroidissement identiques de part et d'autre imposent un profil $T(x)$ **symétrique**. Dans le combustible, $T''=-\phi_v/\lambda$ donne une parabole de maximum en $x=0$. Dans chaque gaine, $T''=0$ donne un segment de droite. La température et le flux sont continus à chaque interface, donc $\lambda T'$ se conserve au passage d'un matériau à l'autre.

```text
T
^       gaine |        combustible        | gaine
|             |          ...*...          |
|             |      ...         ...      |
|             |    ..               ..    |
|             |  ..                   ..  |
|             | .                       . |
|         ..../                           \....
|     ....    |                           |    ....
+-------------+-------------+-------------+---------> x
             -e             0             e
```

Le tracé illustre le cas d'une gaine plus conductrice que le combustible. La température de la paroi externe n'est pas nécessairement égale à la température moyenne de l'eau.

### Q7 (A.3.1)
> [!INDICATION]
> Écrire la conservation locale de la masse, la spécialiser en 1D selon $z$, puis passer en régime permanent.

#### Solution
$$\frac{\partial\rho}{\partial t} + \frac{\partial(\rho v)}{\partial z} = 0$$

En régime permanent : $\partial(\rho v)/\partial z = 0$, donc

$$\boxed{G = \rho(z)v(z) \ \text{indépendant de } z}$$

$$\boxed{D_m = \rho(z)S v(z) \ \text{indépendant de } z}$$

### Q8 (A.3.2)
> [!INDICATION]
> Dans le bilan donné, identifier le terme nul en régime permanent. Intégrer avec le premier débit, puis situer l'enthalpie de sortie par rapport aux deux valeurs de saturation.

#### Solution
En régime permanent, $\partial u/\partial t=0$. Le bilan sur la tranche $S\,dz$ se réduit à

$$D_m\bigl[h(z+dz)-h(z)\bigr] = \phi_L\,dz$$

On divise par $dz$ et on passe à la limite.

$$\boxed{D_m\,\frac{dh}{dz} = \phi_L}$$

Puisque $\phi_L$ et $D_m$ sont constants, l'intégration depuis l'entrée donne

$$h(z)=h_e+\frac{\phi_L z}{D_m}.$$

Avec $D_m=0{,}10\ \text{kg·s}^{-1}$ et $\phi_L=150\ \text{kW·m}^{-1}$, on obtient

$$
\begin{aligned}
h_s&=h_e+\frac{\phi_L H}{D_m}\\
&=\left(872+\frac{150\times1{,}0}{0{,}10}\right)\text{kJ·kg}^{-1}\\
&=\boxed{2372\ \text{kJ·kg}^{-1}}.
\end{aligned}
$$

À 6,89 MPa, $h'=1260\ \text{kJ·kg}^{-1}$ et $h''=2770\ \text{kJ·kg}^{-1}$. Comme $h'<h_s<h''$, l'eau sort **sous forme de mélange liquide-vapeur**. L'ébullition débute lorsque $h(z_{eb})=h'$, soit

$$\boxed{z_{eb}=\frac{D_m(h'-h_e)}{\phi_L}\approx 0{,}259\ \text{m}}.$$

### Q9 (A.3.3)
> [!INDICATION]
> Changer uniquement le débit dans le bilan de Q8. À quelle cote l'enthalpie est-elle la plus élevée ?

#### Solution
Avec le nouveau débit $D_m=1\ \text{kg·s}^{-1}$, la puissance est inchangée.

$$
\begin{aligned}
h_s &= h_e + \frac{\phi_L H}{D_m}\\
&= (872 + 150)\ \text{kJ·kg}^{-1}\\
&= 1022\ \text{kJ·kg}^{-1}.
\end{aligned}
$$

$$\boxed{h_s \approx 1{,}02\ \text{MJ·kg}^{-1} < h' = 1{,}26\ \text{MJ·kg}^{-1}}$$

$$\boxed{T_s < T_{sat} = 558\ \text{K}}$$

L'enthalpie croît avec $z$ et reste donc partout inférieure à $h'$. **L'écoulement reste monophasé liquide** (on retient $\rho_s = 806$ kg·m$^{-3}$).

> [!PIEGE]
> $h' = 1260$ kJ/kg est l'enthalpie du **liquide** saturant (et $h'' = 2770$ kJ/kg celle de la vapeur) : la comparaison se fait avec $h'$.

### Q10 (A.3.4)
> [!INDICATION]
> Distinguer la variation dans le volume fixe, les transferts par les faces et les forces extérieures. Que reste-t-il en régime stationnaire ?

#### Solution
C'est la **loi de la quantité de mouvement** (principe fondamental de la dynamique, ou deuxième loi de Newton). Pour un système matériel de masse constante, elle s'écrit $m\vec a_G=\sum\vec F_{\mathrm{ext}}$, où $G$ désigne ici le centre de masse.

Dans le bilan sur la tranche fixe, le membre de gauche mesure la variation temporelle de la quantité de mouvement contenue dans la tranche. À droite figurent successivement le flux entrant puis le flux sortant de quantité de mouvement, compté négativement, les forces de pression sur les deux faces et le poids. Le fluide est supposé non visqueux.

En régime permanent, le membre de gauche s'annule. En divisant par $S\,dz$, on obtient

$$
0=-\frac{(\rho v^2)(z+dz)-(\rho v^2)(z)}{dz}
-\frac{P(z+dz)-P(z)}{dz}-\rho(z)g.
$$

À la limite, il vient

$$\boxed{\frac{dP}{dz}=-\frac{d(\rho v^2)}{dz}-\rho g}.$$

Comme $\rho v$ est constant, $d(\rho v^2)/dz=\rho v\,dv/dz$. On retrouve ainsi l'équation d'Euler projetée sur $z$. Si la masse volumique est constante, $v$ l'est aussi dans cette conduite et $P+\rho gz$ est constant, cas particulier de la relation de Bernoulli.

### Q11 (A.3.5.a)
> [!INDICATION]
> Intégrer le bilan de Q10 entre $z=0$ et $z=H$ en incluant le frottement. Vérifier le signe déjà présent dans chaque intégrale du sujet.

#### Solution
En intégrant le bilan de Q10 de $0$ à $H$ et en ajoutant le frottement, on obtient, avec les **variations signées** définies par l'énoncé,

$$\boxed{\Delta P = P_s-P_e = \Delta P_{acc}+\Delta P_{grav}+\Delta P_{frott}}.$$

$$
\begin{aligned}
\Delta P_{acc}&=-(\rho_s v_s^2-\rho_e v_e^2),\\
\Delta P_{grav}&=-\int_0^H \rho(z)g\,dz,\\
\Delta P_{frott}&=-\int_0^H \frac{f\,G^2}{2D_H\,\rho(z)}\,dz.
\end{aligned}
$$

### Q12 (A.3.5.b)
> [!INDICATION]
> Déduire $G$ de la section du canal et du débit. Exprimer $\rho v^2$ en fonction de $G$ avant d'évaluer sa variation.

#### Solution
Avec $S=l d=3{,}75\times10^{-4}\ \text{m}^2$ et $D_m=1\ \text{kg·s}^{-1}$, il vient

$$G=\frac{D_m}{S}\approx 2{,}67\times10^{3}\ \text{kg·m}^{-2}\text{·s}^{-1}.$$

Comme $\rho v^2=G^2/\rho$, on obtient

$$\Delta P_{acc}=G^2\left(\frac{1}{\rho_e}-\frac{1}{\rho_s}\right).$$

$$\boxed{\Delta P_{acc}\approx -5{,}35\times10^2\ \text{Pa}\approx -0{,}53\ \text{kPa}}$$

> [!PIEGE]
> En montant, la masse volumique diminue et la vitesse augmente. L'accélération du fluide contribue donc à faire **baisser** la pression.

### Q13 (A.3.5.c)
> [!INDICATION]
> Remplacer la masse volumique sous l'intégrale par la moyenne arithmétique demandée. Tenir compte du sens de la pesanteur.

#### Solution
$$\bar{\rho} = \frac{\rho_e+\rho_s}{2} = 832\ \text{kg·m}^{-3}$$

$$\Delta P_{grav}\simeq -\bar{\rho}\,g\,H = -832\times9{,}81\times1{,}0\ \text{Pa}$$

$$\boxed{\Delta P_{grav} \approx -8{,}16\times10^{3}\ \text{Pa} \approx -8{,}2\ \text{kPa}}$$

### Q14 (A.3.5.d)
> [!INDICATION]
> Utiliser le périmètre mouillé indiqué dans le sujet pour calculer $D_H$. Comparer le nombre de Reynolds au seuil donné, puis intégrer le terme de frottement avec $f$ constant.

#### Solution
Le nombre de Reynolds compare les effets d'inertie aux effets visqueux. À l'échelle $D_H$, le rapport de leurs ordres de grandeur par unité de volume vaut $(\rho v^2/D_H)/(\mu v/D_H^2)=\rho v D_H/\mu$.

Avec $P_M=2l$ et $S=ld$, on obtient

$$D_H = \frac{4S}{P_M} = 2d$$

On a donc $D_H=1{,}0\times10^{-2}\ \text{m}$. À l'entrée,

$$
\begin{aligned}
Re_e &= \frac{G\,D_H}{\mu_e}\\
&\approx \frac{2{,}67\times10^{3}\times1{,}0\times10^{-2}}{1{,}35\times10^{-4}}\\
&\approx 1{,}98\times10^{5}.
\end{aligned}
$$

On dépasse le seuil de 2 500. La relation de Blasius s'applique donc selon l'énoncé.

$$f = 0{,}316\,Re^{-1/4} \approx 1{,}5\times10^{-2}$$

$$\boxed{Re \approx 2{,}0\times10^{5} \ \text{(turbulent)}}$$

$$\boxed{f \approx 1{,}5\times10^{-2}}$$

Avec $f=0{,}015$ constant et la masse volumique moyenne de Q13, l'intégrale de frottement donne

$$\Delta P_{frott}\simeq -\frac{fG^2 H}{2D_H\bar\rho}.$$

$$\boxed{\Delta P_{frott}\approx -6{,}41\times10^3\ \text{Pa}}$$

### Q15 (A.3.5.e)
> [!INDICATION]
> Sommer les trois variations de pression. Chercher une puissance sous la forme d'un produit de puissances de $|\Delta P_t|$, $D_m$ et $\rho_e$. Quel débit volumique utilise-t-on à l'entrée ?

#### Solution
En gardant la convention de Q11, la variation de pression totale vaut

$$\boxed{\Delta P_t=P_s-P_e\approx -15{,}1\ \text{kPa}}.$$

La pompe doit compenser cette chute de pression au débit imposé. Le rapport $|\Delta P_t|/P_s\approx 0{,}22\,\%$ justifie l'approximation de pression constante pour le bilan thermique à ce débit.

Posons $W_{pompe}=K|\Delta P_t|^a D_m^b\rho_e^c$ avec $K$ sans dimension. L'équation aux dimensions donne

$$M L^2 T^{-3}=(M L^{-1}T^{-2})^a(M T^{-1})^b(M L^{-3})^c.$$

On identifie $a+b+c=1$, $-a-3c=2$ et $2a+b=3$. On en déduit $a=b=1$ et $c=-1$.

Pour la puissance hydraulique idéale, $K=1$ car la pompe fournit le travail $|\Delta P_t|\,dV$ pour un volume $dV$.

$$\boxed{W_{pompe}=|\Delta P_t|\frac{D_m}{\rho_e}\approx 17{,}6\ \text{W}\simeq 18\ \text{W}}$$

Cette faible valeur concerne **un seul canal**. La puissance à fournir à une pompe réelle doit aussi tenir compte du reste du circuit et du rendement.

> [!METHODE]
> Toujours comparer la perte de charge totale à la pression de service : ici 15 kPa contre 6,89 MPa, d'où l'approximation $P = \text{cste}$.

### Q16 (A.3.5.f)
> [!INDICATION]
> Repérer ce qui est commun aux branches en parallèle et appliquer la conservation de la masse à leur entrée.

#### Solution
Les $N=2\,000$ canaux du cœur sont en parallèle. Ils ont les mêmes pressions d'entrée et de sortie, et leurs débits s'ajoutent.

$$\boxed{\Delta P_{coeur}=\Delta P_t}$$

$$\boxed{D_{m,coeur}=N D_m=2\,000\ \text{kg·s}^{-1}}$$

La puissance hydraulique nécessaire pour le cœur est donc

$$\boxed{W_{pompe,coeur}=\frac{N D_m}{\rho_e}|\Delta P_t|\approx 35{,}2\ \text{kW}}.$$

Avec la valeur arrondie de 18 W par canal donnée dans l'énoncé, on trouve **36 kW**.

#### Compléments de cours — Problème A (conduction et écoulements)

**Conduction avec source.** En régime permanent, l'équation de la chaleur se réduit à $\lambda\Delta T + \phi_v = 0$. En géométrie plane 1D, la solution est une parabole ; si le sommet est dans la plaque, le maximum est atteint là où le flux s'annule ($dT/dx = 0$), et son décalage par rapport au plan médian mesure l'asymétrie des températures de paroi ($x_{max} = \lambda(T_2-T_1)/(2e\phi_v)$). Sans source (composite A/B), le flux est uniforme : profils linéaires par morceaux, continus, de pentes inversement proportionnelles aux conductivités — exactement l'analogie des résistances thermiques en série, $R = e/(\lambda S)$.

**Écoulements en conduite.** En régime permanent à section constante, la conservation de la masse donne $\rho(z)v(z)$ constant (Q7). Le bilan $D_m\,dh/dz = \phi_L$ (Q8) lie l'échauffement du fluide à la puissance linéique reçue.

Le bilan de quantité de mouvement sans viscosité (Q10) fait apparaître les contributions de l'accélération et de la gravité. La Q11 y ajoute le frottement. Les trois contributions à $P_s-P_e$ sont négatives ici.

Le diamètre hydraulique $D_H = 4S/P_M$ vaut $2d$ avec le périmètre $P_M = 2l$ du sujet.

Le nombre de Reynolds $Re = G D_H/\mu$ permet de choisir la loi de frottement, $f = 64/Re$ ou $f = 0{,}316\,Re^{-1/4}$ selon le régime. Ici $Re \approx 2\times10^5$ et l'écoulement est turbulent.

**Ordres de grandeur du problème.** Une plaque de 300 cm³ produit 150 kW. Le canal est bordé de deux plaques (figure 5). En refroidissement symétrique, chacune lui cède la moitié de sa puissance, ce qui explique $\phi_L = P_{th}/H$.

À 0,10 kg/s, l'ébullition commence à 0,259 m. À 1 kg/s, $h_s = 1022$ kJ/kg reste inférieur à $h' = 1260$ kJ/kg à 6,89 MPa et l'eau reste liquide. La chute de pression d'environ 15 kPa est faible devant la pression de service. Elle correspond à une puissance hydraulique de 18 W par canal.

## Problème B — Lunette astronomique

Ce problème relève de l'optique géométrique paraxiale. On suit d'abord un faisceau de direction donnée pour déterminer le grossissement angulaire $G = \theta'/\theta$. On examine ensuite quelles montures arrêtent les rayons sur l'axe et hors axe.

### Q17 (B.1.1)
> [!INDICATION]
> À quelle distance un œil sans défaut voit-il net au repos ? En déduire où l'oculaire doit recevoir l'image formée par l'objectif.

#### Solution
Un œil sans défaut n'accommode pas si l'image **finale** est à l'infini. L'image intermédiaire de l'astre, formée dans le plan focal image de l'objectif, doit donc se trouver dans le plan focal objet de l'oculaire.

$$\boxed{F_1' = F_2}$$

Les lentilles sont donc séparées de $O_1O_2=f_1'+f_2'$. La lunette est **afocale**. Un faisceau parallèle ressort parallèle, le système complet n'a donc pas de foyers à distance finie.

### Q18 (B.1.2)
> [!INDICATION]
> Prolonger le rayon qui passe par le centre de l'objectif jusqu'au plan focal commun. Pour construire sa direction de sortie, tracer un rayon auxiliaire passant par le centre de l'oculaire.

> [!INDICATION]
> Exprimer de deux façons l'ordonnée du point de convergence intermédiaire, en gardant la même convention pour les deux angles.

#### Solution
**Conditions de Gauss** — Les rayons sont paraxiaux, proches de l'axe optique et peu inclinés sur lui. On assimile les tangentes des petits angles aux angles en radians.

Le rayon passant par $O_1$ n'est pas dévié par l'objectif. Il coupe le plan focal commun en $B_1$ puis atteint l'oculaire en $I$. Il en ressort parallèlement à $B_1O_2$, direction donnée par le rayon auxiliaire passant sans déviation par $O_2$ (pointillés).

```text
         objectif                oculaire
\           |                       |
   \        |                       |
      ↘     |                       |         ↗
    θ    \  |             F'1 = F2  |        /  θ'
------------O1----------------+-----O2------/--------> axe
            |  \              :    .|      /
            |     \           :   . |     /
            |        \        :  .  |    /
            |           \     : .   |   /
            |              \  :.    |  /
            |                 B1    | /
            |                    \  |/
            |                       I
            |                       |
            |                       |
```

En orientant les angles depuis l'axe vers les rayons, l'ordonnée de $B_1$ vérifie

$$y_{B_1}=f_1'\tan\theta=-f_2'\tan\theta'.$$

On en déduit dans les conditions de Gauss

$$\boxed{G=\frac{\theta'}{\theta}\simeq -\frac{f_1'}{f_2'}=-50}.$$

Le signe traduit le renversement de l'image. Si l'on prend les angles de la figure 7 en valeur absolue, le grossissement vaut **50**.

### Q19 (B.2)
> [!INDICATION]
> Suivre les deux rayons passant au bord de l'objectif. Repérer deux triangles semblables puis comparer le diamètre calculé à celui de l'oculaire.

#### Solution
Les deux rayons limites parallèles à l'axe entrent par les bords de l'objectif, se croisent au foyer commun $F=F_1'=F_2$ puis ressortent parallèles à l'axe.

```text
         objectif                oculaire
            |                       |
------>-----|                       |
            |  \                    |
            |     \                 |
   D1       |        \              |
            |           \           |------>---------
            |              \     /  |         D
------------O1----------------F-----O2---------------> axe
            |              /     \  |
            |           /           |------>---------
            |        /              |
            |     /                 |
            |  /                    |
------>-----|                       |
            |                       |
```

Les triangles de sommet $F$ ont pour hauteurs $D_1/2$ et $D/2$ et pour bases $f_1'$ et $f_2'$. D'où

$$D = D_1\,\frac{f_2'}{f_1'} = \frac{D_1}{|G|}$$

$$D = 10\ \text{cm}\times\frac{20\ \text{mm}}{1000\ \text{mm}} = 2{,}0\ \text{mm}$$

$$\boxed{D = 2{,}0\ \text{mm}}$$

Comme $D<D_2=6\ \text{mm}$, l'oculaire laisse passer tout ce faisceau centré. **La monture de l'objectif est donc le diaphragme d'ouverture.**

> [!METHODE]
> Pour un instrument afocal dont l'objectif est le diaphragme d'ouverture, le diamètre de la pupille de sortie vaut $D_{objectif}/|G|$. Un diamètre est positif même si l'image est renversée.

### Q20 (B.3)
> [!INDICATION]
> Suivre le rayon qui passe par $O_1$ jusqu'au plan de l'oculaire. Comment la position du faisceau évolue-t-elle par rapport au bord de la monture ?

#### Solution
Quand $|\theta|$ augmente, l'image intermédiaire s'éloigne de l'axe. Le rayon passant par $O_1$ arrive au centre du faisceau sur l'oculaire, à la distance $b=(f_1'+f_2')|\tan\theta|$ de l'axe. Le rayon du faisceau reste $D/2$.

- Tant que $b+D/2\leq D_2/2$, tous les rayons passent.
- Ensuite, la monture de l'oculaire intercepte une partie du faisceau. L'image s'assombrit par **vignettage**.
- Dès que $b\geq (D_2+D)/2$, la surface du faisceau transmise est nulle et le point disparaît.

La monture de l'oculaire limite donc les directions observables. C'est le **diaphragme de champ** de la lunette.

> [!METHODE]
> Pour vérifier les ordres de grandeur, le faisceau a un rayon de 1 mm et l'oculaire un rayon de 3 mm. Le vignettage commence pour un décalage de 2 mm, puis l'extinction est complète à 4 mm. Sur la distance $O_1O_2=1{,}02$ m, cela correspond à des angles incidents d'environ $0{,}11^\circ$ et $0{,}22^\circ$.

### Q21 (B.4)
> [!INDICATION]
> Comparer les angles de réfraction de deux couleurs à la traversée d'une même interface. Quelle propriété du verre intervient ?

#### Solution
Le verre est un **milieu dispersif**. Son indice $n$ dépend de la longueur d'onde dans le vide. D'après la loi de Snell-Descartes, deux rayons de couleurs différentes arrivant sous la même incidence oblique sont donc réfractés différemment. La distance focale dépend de la couleur. En dispersion normale, le bleu est plus dévié que le rouge et focalise plus près de la lentille convergente. Les images d'un point blanc ne se superposent pas, d'où l'aberration chromatique.

#### Compléments de cours — Problème B (optique paraxiale de la lunette)

**Lunette afocale.** Pour une lentille mince convergente, un faisceau parallèle incident sous l'angle algébrique $\theta$ converge dans le plan focal image en un point d'ordonnée $f_1'\tan\theta$. Si $F_1' = F_2$, ce point appartient aussi au plan focal objet de l'oculaire. Le faisceau émergent est parallèle et l'œil au repos voit net sans accommoder. Le grossissement algébrique vaut $G=-f_1'/f_2'$ (ici $-50$).

**Pupille de sortie et champ.** Le diamètre de la pupille de sortie est celui du faisceau axial émergent, $D = D_1/|G|$, ici 2,0 mm. Hors axe, le faisceau est décalé dans le plan de l'oculaire. Le champ de pleine lumière s'arrête quand son bord atteint la monture, soit pour $(f_1'+f_2')|\tan\theta|=(D_2-D)/2$.

**Aberrations.** Hors des conditions de Gauss, les rayons marginaux peuvent ne pas converger au même point que les rayons paraxiaux. Ce sont des aberrations géométriques. L'aberration chromatique, due à la dispersion du verre, subsiste même pour les rayons paraxiaux. On peut la réduire avec un doublet achromatique.

## Problème C — Récupération d'énergie vibratoire

Ce problème modélise un récupérateur résonant (Q22–Q30) puis deux transductions (électrostatique Q31–Q36, électromagnétique Q37).

**Rappels de cours** — Le déplacement $z$ est mesuré par rapport au boîtier. Dans ce référentiel en translation, il faut inclure la force d'inertie d'entraînement. La pulsation propre est $\omega_0 = \sqrt{k/m}$ et le facteur de qualité vaut $Q = m\omega_0/\lambda$.

Pour la transduction électrostatique, relier le champ, la capacité et l'énergie par le théorème de Gauss et les relations du condensateur plan. Pour la transduction électromagnétique, examiner le mouvement relatif de la bobine et de l'aimant avant d'appliquer la loi de Faraday.

### Q22 (C.1.1)
> [!INDICATION]
> Quelles sont les contraintes d'une source ambiante (puissance, spectre, régularité) et d'un dispositif embarqué (masse, encombrement, fiabilité) ?

#### Solution
Puissance disponible souvent très faible pour un petit dispositif (µW à mW), vibrations ambiantes souvent faibles, irrégulières, de spectre large (accord de la résonance difficile) ; masse et encombrement ajoutés à la structure hôte ; fatigue mécanique ; rendement de la transduction et du stockage. Plus le facteur de qualité est élevé, plus la bande de fréquences efficacement exploitée est étroite.

### Q23 (C.1.2)
> [!INDICATION]
> Exprimer l'amplitude $Z_{vib}$ et l'énergie cinétique en fonction de $a_{max}$ et $\omega$ ; conclure sur l'intérêt et le risque des grandes accélérations.

#### Solution
À fréquence fixée, $Z_{vib} = a_{max}/\omega^2$. Dans le régime linéaire, le déplacement relatif $Z=|H|Z_{vib}$ croît aussi proportionnellement à $a_{max}$. L'énergie cinétique relative maximale $\frac{1}{2}m\omega^2 Z^2$ croît donc comme le carré de l'accélération, ce qui augmente l'énergie récupérable. La course plus grande risque toutefois de provoquer des chocs contre les butées, des non-linéarités, de la fatigue voire une rupture.

### Q24 (C.1.3)
> [!INDICATION]
> Estimer l'énergie d'une batterie en Wh et la comparer à celle que livrerait en une heure un dispositif de puissance moyenne de l'ordre du milliwatt.

#### Solution
**Une recharge complète en quelques heures n'est pas réaliste avec un petit récupérateur de vibrations ambiantes.** Par exemple, pour une batterie de 10 Wh et une puissance électrique moyenne récupérée de 1 mW, la durée minimale, hors pertes et téléphone éteint, serait

$$
\begin{aligned}
t&=\frac{E}{P}\\
&=\frac{10\ \text{Wh}}{10^{-3}\ \text{W}}\\
&=10^4\ \text{h}.
\end{aligned}
$$

Une faible contribution à la charge reste possible, mais elle ne suffit généralement pas à compenser la consommation du téléphone.

> [!METHODE]
> Une densité d'énergie en mJ par cm³, comme dans le tableau du sujet, ne suffit pas à déterminer une durée de recharge. Il faut connaître le volume actif et la cadence des conversions pour en déduire une puissance moyenne.

### Q25 (C.1.4)
> [!INDICATION]
> Dériver deux fois le déplacement sinusoïdal du support. Relier sa vitesse maximale à son amplitude, puis distinguer le mouvement du support et celui du résonateur.

#### Solution
Puisque $\ddot z_{vib}=-\omega^2 z_{vib}$, l'amplitude de l'accélération est $a_{max}=\omega^2 Z_{vib}$.

$$Z_{vib}=\frac{a_{max}}{\omega^2}=\frac{5}{(2\pi\times200)^2}\ \text{m}\approx 3{,}2\times10^{-6}\ \text{m}$$

$$\boxed{Z_{vib} \approx 3\ \mu\text{m}}$$

La vitesse maximale du support vaut $\omega Z_{vib}=a_{max}/\omega$. Pour une masse de 1 g entraînée par le support, l'énergie cinétique maximale vaut

$$E = \frac{m a_{max}^2}{2\omega^2}\approx\frac{10^{-3}\times25}{2\times1{,}58\times10^{6}}\ \text{J}\approx 7{,}9\times10^{-9}\ \text{J}$$

$$\boxed{E \sim 10^{-8}\ \text{J}}$$

Cette estimation concerne la masse qui suit le **boîtier**. Pour la masse **résonante** du sujet, à $\omega=\omega_0$ avec $Q=100$, le déplacement relatif est $Z=Q Z_{vib}$. L'énergie mécanique maximale stockée dans l'oscillation relative est alors

$$E_{\mathrm{osc}}=\frac12 m\omega^2 Z^2=Q^2 E\approx 8\times10^{-5}\ \text{J}.$$

Cette énergie stockée se distingue de l'énergie fournie **par période**. À l'accord, $H(j\omega_0)=-jQ$ (Q28), donc la vitesse relative est en phase avec la force d'inertie d'amplitude $m a_{max}$. Si tout l'amortissement est utile, le travail récupérable sur une période vaut alors

$$W_T=\frac{T}{2}m a_{max}\omega Z=\pi m a_{max} Z\approx 5\times10^{-6}\ \text{J}.$$

### Q26 (C.2.1)
> [!INDICATION]
> Équilibre statique de la masse suspendue : le poids est équilibré par la tension du ressort.

#### Solution
À l'équilibre, la force de rappel vers le haut compense le poids. L'allongement est $l_{eq}-l_0$, d'où

$$k(l_{eq}-l_0)=mg$$

$$\boxed{l_{eq}=l_0+\frac{mg}{k}}$$

### Q27 (C.2.2)
> [!INDICATION]
> L'origine de l'axe est la position d'équilibre dans le boîtier. Exprimer la longueur du ressort pour $z>0$, puis déterminer l'accélération d'entraînement de ce référentiel.

#### Solution
L'axe $z$ est orienté vers le haut. Quand la masse monte de $z$ par rapport à sa position d'équilibre dans le boîtier, le ressort se raccourcit et sa longueur devient $l_{eq}-z$. La résultante du poids et de la force du ressort a pour projection

$$k(l_{eq}-z-l_0)-mg=-kz$$

d'après la Q26. Dans le référentiel du boîtier, en translation d'accélération $\ddot z_{vib}\,\vec e_z$, il faut ajouter au frottement $-\lambda\dot z$ la force d'inertie d'entraînement $-m\ddot z_{vib}\,\vec e_z$. On obtient

$$\boxed{m\ddot z+\lambda\dot z+kz=-m\ddot z_{vib}}.$$

Pour l'excitation sinusoïdale du sujet, le second membre vaut $m\omega^2 Z_{vib}\sin(\omega t)$.

### Q28 (C.2.3)
> [!INDICATION]
> Passer en notation complexe et isoler le rapport des amplitudes complexes. Étudier séparément les limites à basse et à haute fréquence, puis les extrema du module.

#### Solution
En régime sinusoïdal forcé, on remplace $d/dt$ par $j\omega$ dans l'équation de Q27. Les amplitudes complexes vérifient

$$(k-m\omega^2+j\lambda\omega)\,\underline Z=m\omega^2\,\underline Z_{vib}.$$

En divisant par $k$ et en posant $r=\omega/\omega_0$ avec les paramètres identifiés en Q29, on obtient

$$\boxed{H(j\omega)=\frac{\underline Z}{\underline Z_{vib}}=\frac{r^2}{1-r^2+jr/Q}}.$$

Pour $r\ll 1$, $H\sim r^2$ (pente de $+40$ dB par décade). Pour $r\gg 1$, $H\to -1$. C'est un **filtre passe-haut du second ordre**, de gain asymptotique unité, avec inversion de phase à haute fréquence.

Pour $r>0$, le carré de l'inverse du gain s'écrit

$$\frac{1}{|H|^2}=\left(\frac{1}{r^2}-1\right)^2+\frac{1}{Q^2 r^2}.$$

Ce trinôme en $1/r^2$ a son minimum en $1/r^2=1-1/(2Q^2)$. Il y a donc un **pic de résonance** à fréquence finie si $Q>1/\sqrt{2}$, comme ici.

> [!METHODE]
> À très basse fréquence, la masse suit le boîtier et le déplacement relatif tend vers zéro. À très haute fréquence, la masse reste presque immobile dans le référentiel terrestre, donc $z\simeq -z_{vib}$. Ces deux limites vérifient le numérateur et le signe de la fonction de transfert.

### Q29 (C.2.4)
> [!INDICATION]
> Comparer terme à terme le dénominateur issu de l'équation différentielle et celui de la forme canonique fournie.

#### Solution
En divisant $k-m\omega^2+j\lambda\omega$ par $m$ et en comparant à $\omega_0^2-\omega^2+j\omega\omega_0/Q$, on identifie $\omega_0^2=k/m$ et $\omega_0/Q=\lambda/m$. Ainsi,

$$\boxed{\omega_0 = \sqrt{\frac{k}{m}}}$$

$$\boxed{Q = \frac{m\omega_0}{\lambda} = \frac{\sqrt{km}}{\lambda}}$$

Le sujet appelle $\omega_0$ « pulsation de résonance ». C'est la pulsation propre. D'après la Q28, pour $Q>1/\sqrt{2}$ et à amplitude du boîtier fixée, le maximum de $|H|$ se situe exactement à $\omega_r=\omega_0/\sqrt{1-1/(2Q^2)}$. Pour $Q=100$, l'écart relatif est d'environ $2{,}5\times10^{-5}$.

### Q30 (C.2.5)
> [!INDICATION]
> Évaluer $|H|$ à $\omega = \omega_0$ ; relier amplitude du déplacement, énergie cinétique de la masse et puissance récupérable.

#### Solution
Pour une vibration imposée, on peut régler la raideur $k$ à masse et amortissement fixés. L'amplitude relative est

$$Z=\frac{m\omega^2 Z_{vib}}{\sqrt{(k-m\omega^2)^2+(\lambda\omega)^2}}.$$

Elle est maximale pour $k=m\omega^2$, soit **$\omega_0=\omega$**. Alors $|H(j\omega_0)|=Q$ et les 3 µm de déplacement du boîtier donnent environ 300 µm de déplacement relatif pour $Q=100$. La vitesse relative d'amplitude $\omega Z$ est également maximale. Un transducteur assimilé à un amortissement visqueux fixé reçoit donc une puissance moyenne maximale, proportionnelle à $\langle\dot z^2\rangle=\omega^2 Z^2/2$.

### Q31 (C.3.1.a)
> [!INDICATION]
> Exploiter les symétries du plan chargé. Choisir une surface de Gauss dont deux faces sont parallèles au plan, à égale distance de part et d'autre.

#### Solution
**Théorème de Gauss** — Le flux du champ électrique à travers une surface fermée $\Sigma$ orientée vers l'extérieur vaut la charge intérieure divisée par $\varepsilon_0$.

$$\iint_{\Sigma}\vec E\cdot d\vec S=\frac{Q_{int}}{\varepsilon_0}$$

Les symétries du plan infini et l'invariance par translation dans le plan imposent $\vec E=E_z(z)\vec e_z$, avec $E_z(-z)=-E_z(z)$.

Pour un cylindre droit de section $S$, d'axe $Oz$ et de bases en $z$ et $-z$ avec $z>0$, le flux latéral est nul et les flux des deux bases s'ajoutent.

$$2S E_z(z)=\frac{\sigma S}{\varepsilon_0}$$

Le champ est donc uniforme dans chaque demi-espace et dirigé vers l'extérieur du plan chargé positivement.

$$\boxed{\vec E_+=\frac{\sigma}{2\varepsilon_0}\vec e_z\quad (z>0)}$$

$$\boxed{\vec E_-=-\frac{\sigma}{2\varepsilon_0}\vec e_z\quad (z<0)}$$

### Q32 (C.3.1.b)
> [!INDICATION]
> Lire sur la figure 13 la cote et le signe de chaque plan. Superposer les deux champs dans chacune des trois régions.

#### Solution
Sur la figure 13, $P_1$ porte $+\sigma$ en $z=e$ et $P_2$ porte $-\sigma$ en $z=0$.

Entre les plans, les deux champs de norme $\sigma/(2\varepsilon_0)$ sont dirigés vers les $z$ décroissants, de $P_1$ vers $P_2$. À l'extérieur, ils sont opposés. Par superposition,

$$\boxed{\vec E=-\frac{\sigma}{\varepsilon_0}\vec e_z\quad (0<z<e)}$$

$$\boxed{\vec E_{z>e}=\vec E_{z<0}=\vec 0}$$

### Q33 (C.3.1.c)
> [!INDICATION]
> Relier la tension à la circulation du champ. Exprimer ensuite la charge de l'armature positive en fonction de sa surface et de sa densité de charge.

#### Solution
En négligeant les effets de bord, le champ est uniforme entre les armatures. Pour $e=d$, la tension positive est

$$
\begin{aligned}
U&=V_1-V_2\\
&=-\int_0^d E_z\,dz\\
&=\frac{\sigma d}{\varepsilon_0}.
\end{aligned}
$$

Ainsi $\vec E=-(U/d)\vec e_z$. Avec $q=\sigma S$, on en déduit

$$\boxed{C=\frac{q}{U}=\frac{\varepsilon_0 S}{d}}.$$

L'énergie électrostatique emmagasinée vaut

$$\boxed{W_e = \frac{1}{2}C U^2 = \frac{1}{2}\varepsilon_0 E^2\,S d}.$$

### Q34 (C.3.2)
> [!INDICATION]
> Repérer la plus petite et la plus grande distance possibles entre les armatures. Comment la capacité varie-t-elle avec cette distance ?

#### Solution
Avec $e(t)=d+z(t)$ et $d>Z$ pour éviter le contact des armatures, la capacité $C(z)=\varepsilon_0 S/(d+z)$ décroît avec $z$. Elle est donc maximale en $z=-Z$ et minimale en $z=+Z$.

$$\boxed{C_{max} = \frac{\varepsilon_0 S}{d-Z}}$$

$$\boxed{C_{min} = \frac{\varepsilon_0 S}{d+Z}}$$

### Q35 (C.3.3.a)
> [!INDICATION]
> Rapporter l'énergie électrostatique au volume occupé par le champ, puis éliminer la tension au profit du champ.

#### Solution
En rapportant l'énergie de Q33 au volume $Se$ entre les armatures, on retrouve la densité volumique d'énergie dans l'air,

$$\boxed{w=\frac{W_e}{Se}=\frac12\varepsilon_0 E^2}.$$

### Q36 (C.3.3.b)
> [!INDICATION]
> Examiner l'état des interrupteurs pendant le trajet de $-Z$ à $+Z$. Exprimer l'énergie aux deux extrémités en utilisant la grandeur conservée pendant ce trajet.

#### Solution
Au départ, en $z=-Z$, la charge est $q=C_{max}U$. Pendant l'écartement, les deux interrupteurs sont ouverts. La **charge reste constante** et la tension augmente jusqu'à $q/C_{min}$. L'énergie stockée vaut $W_e=q^2/(2C)$. Elle passe donc de $q^2/(2C_{max})$ à $q^2/(2C_{min})$.

À $z=+Z$, on ferme $K_2$ pour transférer l'énergie au circuit CRE. Après déduction de l'énergie initiale de charge, le gain fourni par le mouvement est

$$
\begin{aligned}
W&=\frac{q^2}{2}\left(\frac{1}{C_{min}}-\frac{1}{C_{max}}\right)\\
&=\frac{C_{max}^2 U^2}{2}\frac{C_{max}-C_{min}}{C_{max}C_{min}}.
\end{aligned}
$$

Ainsi, pour un cycle de durée $T$,

$$\boxed{W=\frac12(C_{max}-C_{min})\,\frac{C_{max}}{C_{min}}\,U^2}.$$

Les capacités de Q34 donnent aussi $W=\varepsilon_0 S Z U^2/(d-Z)^2$.

> [!PIEGE]
> La source impose $U$ uniquement pendant la charge initiale. Employer la même tension aux deux extrémités ferait disparaître le facteur $C_{max}/C_{min}$.

### Q37 (C.4)
> [!INDICATION]
> Repérer sur la figure 16 les pièces solidaires du boîtier et celles qui vibrent par rapport à lui. Quelle grandeur magnétique varie alors dans la bobine ?

#### Solution
Sur la figure 16, l'**aimant permanent est fixé au boîtier** et la **bobine est fixée à la poutre vibrante**. Le déplacement relatif de la bobine dans le champ non uniforme de l'aimant fait varier le flux magnétique total $\Phi$ à travers ses spires. La **loi de Faraday** donne la force électromotrice induite

$$e=-\frac{d\Phi}{dt}=-\frac{d\Phi}{dz}\,\dot z.$$

Si l'on ferme le circuit sur une charge résistive, le courant induit lui fournit de la puissance électrique. D'après la loi de Lenz, la force électromagnétique exercée sur la bobine freine en moyenne le mouvement relatif. L'énergie électrique provient du travail mécanique fourni par les vibrations.

#### Compléments de cours — Problème C (récupération d'énergie vibratoire)

**Oscillateur forcé et résonance.** Le déplacement relatif vérifie $m\ddot z+\lambda\dot z+kz=-m\ddot z_{vib}$. Le rapport des amplitudes complexes est celui d'un filtre passe-haut du second ordre.

$$H(j\omega)=\frac{\omega^2}{\omega_0^2-\omega^2+j\omega\omega_0/Q}$$

Avec $\omega_0=\sqrt{k/m}$ et $Q=\sqrt{km}/\lambda$, le gain à $\omega=\omega_0$ vaut exactement $Q$. Pour $Q\gg 1$, le pic du gain en fréquence est très voisin de cette pulsation. On accorde donc le résonateur sur la fréquence de la source (200 Hz ici).

Pour une vibration $z_{vib}=Z_{vib}\sin(\omega t)$, l'accélération maximale est $a_{max}=\omega^2 Z_{vib}$. À 200 Hz, pour 5 m·s$^{-2}$, le boîtier se déplace d'environ 3 µm en amplitude. Une masse de 1 g suivant le boîtier a une énergie cinétique maximale de l'ordre de $10^{-8}$ J.

**Transduction électrostatique.** Le théorème de Gauss donne le champ d'un plan infini chargé. Par superposition, les plans de la figure 13 créent un champ uniforme $\vec E=-\sigma\vec e_z/\varepsilon_0$ entre eux et nul à l'extérieur.

En négligeant les effets de bord, on a $E=U/e$, $C=\varepsilon_0 S/e$ et $W_e=\frac12 C U^2$. La densité volumique d'énergie vaut $w=\frac12\varepsilon_0 E^2$.

Si l'armature mobile vibre, $e(t)=d+z(t)$ et $C_{max/min}=\varepsilon_0 S/(d\mp Z)$. Pendant l'écartement, la charge $q=C_{max}U$ est conservée. Le gain d'énergie récupérable par le circuit CRE sur une période est $W=\frac12(C_{max}-C_{min})(C_{max}/C_{min})U^2$.

**Transduction électromagnétique.** La bobine solidaire de la poutre se déplace devant l'aimant fixé au boîtier. Le flux varie et la loi de Faraday donne $e=-d\Phi/dt$. Sur une charge résistive, le courant induit entraîne un freinage du mouvement relatif. Si l'inductance est négligeable et si $d\Phi/dz$ varie peu, la puissance dissipée $e^2/R$ est proportionnelle à $\dot z^2$, comme pour un frottement visqueux.

## Bilan

**Méthodes à retenir** :

- Conduction 1D avec source : $\lambda T'' + \phi_v = 0$, parabole de sommet dans la plaque pour les données étudiées, $T_{max} = \frac{T_1+T_2}{2} + \frac{\phi_v e^2}{2\lambda} + \frac{\lambda(T_2-T_1)^2}{8e^2\phi_v}$ ; composite sans source = résistances thermiques en série, profils linéaires continus, pente $\propto 1/\lambda$ (Q1–Q6).
- Écoulement en conduite (Q7–Q16) — En régime permanent à section constante, $\rho v$ est constant et le bilan fourni donne $D_m\,dh/dz = \phi_L$. Les contributions signées donnent $\Delta P_t = \Delta P_{acc}+\Delta P_{grav}+\Delta P_{frott}$. La pompe fournit une puissance hydraulique $|\Delta P_t|D_m/\rho_e$.
- Optique paraxiale (Q17–Q21) — Pour $F_1'=F_2$, la lunette est afocale. Le grossissement algébrique est $G=-f_1'/f_2'=-50$. La pupille de sortie a pour diamètre $D_1/|G|=2$ mm. L'oculaire limite le champ et la dispersion du verre explique l'aberration chromatique.
- Oscillateur forcé (Q22–Q30) — L'excitation du mouvement relatif est $-m\ddot z_{vib}$. Le rapport $H=r^2/(1-r^2+jr/Q)$ correspond à un passe-haut d'ordre 2. À l'accord, le gain vaut $Q=\sqrt{km}/\lambda$.
- Électrostatique et induction (Q31–Q37) — Le théorème de Gauss puis la superposition donnent le champ entre les plaques. Lors de l'écartement à charge constante, raisonner sur $W_e=q^2/(2C)$ pour obtenir $W=\frac12(C_{max}-C_{min})(C_{max}/C_{min})U^2$ par cycle. Pour la bobine mobile, appliquer les lois de Faraday et de Lenz.

**Pré-requis à revoir** : équation de la chaleur et loi de Fourier ; premier principe en système ouvert ; pertes de charge et turbulence (Blasius) ; optique géométrique des lentilles minces et afocalité ; oscillateur harmonique forcé et filtres du 2nd ordre ; théorème de Gauss et condensateur plan ; loi de Faraday.

**Questions classiques transposables** : Q2–Q4 (profil de température avec source), Q5 (composite thermique), Q8–Q9 (bilan enthalpique), Q12–Q15 (pertes de charge), Q19 (pupille de sortie), Q28 (forme canonique du 2nd ordre), Q32–Q36 (condensateur variable et récupération), Q37 (Faraday).
