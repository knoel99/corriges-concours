# Centrale-Supélec PSI — Physique-chimie 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cc668ba22c11faa71840936bd6acbe143c675514#diff-921899d90d25b62280d9f50f093506895a7e83841127cf13ce13f73be61286c1) |

## Présentation du sujet

L’épreuve dure quatre heures, calculatrice autorisée. Les deux parties sont indépendantes. La première relie la structure électronique de l’oxygène, la photodissociation du dioxygène et le profil d’ozone dans la stratosphère. La seconde étudie la formation d’un nuage puis la croissance d’une ondulation à l’interface entre deux couches d’air en mouvement.

## Partie I — Étude de deux composants de l’atmosphère : le dioxygène et l’ozone

## I.A — Étude structurale de l’oxygène et de l’ozone

### Q1
#### Solution

L’atome neutre possède huit électrons. Par remplissage des sous-couches dans l’ordre d’énergie croissante, sa configuration fondamentale est **$1s^2\,2s^2\,2p^4$**. Les **six électrons de valence** occupent la couche $n=2$ ; les **deux électrons de cœur** occupent la sous-couche $1s$.

### Q2
#### Solution

La couche occupée de plus grand nombre quantique principal est celle de $n=2$. L’oxygène appartient à la **deuxième période**.

### Q3
#### Solution

Deux isotopes ont le même numéro atomique $Z$ et des nombres de masse $A$ différents. Chaque noyau contient $Z$ protons et $A-Z$ neutrons :

| Noyau | Protons | Neutrons |
|---|---:|---:|
| $^{16}\mathrm O$ | 8 | 8 |
| $^{17}\mathrm O$ | 8 | 9 |
| $^{18}\mathrm O$ | 8 | 10 |

À charge donnée, ils ont la même configuration électronique, en particulier la même couche de valence : **leur comportement chimique est identique en première approximation**, aux effets isotopiques de masse près.

### Q4
#### Solution

Soit $x_A$ la fraction en nombre de l’isotope de masse molaire $M_A$. On a $x_{17}=0{,}00037$ et $x_{16}=1-x_{17}-x_{18}$. La moyenne pondérée des masses donne

$$x_{18}=\frac{\overline M-M_{16}-x_{17}(M_{17}-M_{16})}{M_{18}-M_{16}}.$$

Avec les masses isotopiques fournies, on trouve $x_{18}\simeq 0{,}002055$ et $x_{16}\simeq 0{,}997575$. Les abondances sont donc **environ 99,76 % de $^{16}\mathrm O$ et 0,21 % de $^{18}\mathrm O$**.

### Q5
#### Solution

Les douze électrons de valence forment deux doublets liants et quatre doublets non liants :

$$\boxed{\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm O}}=\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm O}}}$$

Chaque oxygène respecte l’octet et porte une charge formelle nulle.

### Q6
#### Solution

Le cycle hypothétique est un triangle de trois liaisons simples :

```text
       O
      / \
     O───O
```

Chaque O porte en outre **deux doublets non liants**, sans charge formelle. Les trois sommets étant équivalents, la symétrie du triangle équilatéral, avec son plan de symétrie moléculaire, impose un **moment dipolaire nul**. Ce modèle ne rend pas compte de la polarité observée.

### Q7
#### Solution

Les deux formes mésomères sont

$$\mathrm{O}^{-}-\mathrm{O}^{+}=\mathrm{O}
\quad\longleftrightarrow\quad
\mathrm{O}=\mathrm{O}^{+}-\mathrm{O}^{-}.$$

Dans chacune, l’atome central porte un doublet non liant ; les O terminaux en portent trois pour celui lié simplement, deux pour celui lié doublement. Ces charges sont **formelles** : aucun électron célibataire n’est nécessaire. Les deux liaisons réelles sont équivalentes. L’environnement central est de type $AX_2E$ : **molécule coudée**, d’angle voisin de $120^\circ$, avec un moment dipolaire porté par la bissectrice.

## I.B — Dissociation de la molécule de dioxygène

### Q8
#### Solution

Notons $D_{AB}$ l’enthalpie standard de dissociation de $AB$. La voie passant par les atomes gazeux donne

$$\Delta_r H_1^\circ=\tfrac12D_{AA}+\tfrac12D_{BB}.$$

La formation de $AB$ à partir des atomes a pour enthalpie $-D_{AB}$. D’après la loi de Hess, $\Delta_r H_2^\circ=\Delta_r H_1^\circ-D_{AB}$, d’où

$$\boxed{D_{AB}=\tfrac12D_{AA}+\tfrac12D_{BB}-\Delta_r H_2^\circ}.$$

### Q9
#### Solution

Pour former une mole d’eau gazeuse, on dissocie une mole de $\mathrm H_2$ et une demi-mole de $\mathrm O_2$, puis on forme deux moles de liaisons O–H. Avec l’enthalpie de liaison O–H fournie :

$$\Delta_fH^\circ(\mathrm{H_2O}_{(g)})=D_{\mathrm{HH}}+\tfrac12D_{\mathrm{O_2}}-2D_{\mathrm{OH}}.$$

Ainsi, à $298\ \mathrm K$,

$$D_{\mathrm{O_2}}=2\big[\Delta_fH^\circ(\mathrm{H_2O}_{(g)})-D_{\mathrm{HH}}+2D_{\mathrm{OH}}\big].$$

Le calcul $2[-243-435+2(463)]$ donne **$D_{\mathrm{O_2}}=496\ \mathrm{kJ\,mol^{-1}}$**.

### Q10
#### Solution

Pour un photon de fréquence $\nu$, la relation de Planck-Einstein est **$E_\gamma=h\nu$**.

### Q11
#### Solution

La dissociation par un photon est énergétiquement possible si $hc/\lambda\geq D_{\mathrm{O_2}}/N_A$. La longueur d’onde maximale vaut

$$\boxed{\lambda_{\max}=\frac{hcN_A}{D_{\mathrm{O_2}}}\simeq 2{,}41\times10^{-7}\ \mathrm m}.$$

Le seuil est **241 nm, dans l’UV-C** ; les longueurs d’onde plus courtes correspondent à des photons plus énergétiques.

### Q12
#### Solution

Lorsque $\lambda$ diminue, l’énergie disponible **par photon** augmente : davantage de transformations, puis des ionisations lorsque leur seuil est franchi, deviennent possibles. Le risque effectif dépend aussi de la dose et de l’absorption. **Dissocier n’est pas ioniser** : le seuil de Q11 concerne la rupture de la liaison, non l’arrachement d’un électron. En absorbant les photons responsables de cette photolyse, le dioxygène en altitude contribue à protéger le sol des UV-C. Plus généralement, la haute atmosphère atténue aussi des rayonnements de plus haute énergie, ionisants.

## I.C — La couche d’ozone

### Q13
#### Solution

Vers le sol, le rayonnement solaire photodissociant a presque entièrement été absorbé ; en montant, la colonne absorbante située **au-dessus** du point étudié diminue. Ainsi $k_1$, proportionnel à l’intensité reçue, croît depuis une valeur presque nulle vers un plateau $k_{1,\infty}$.

```text
k₁ ↑                         ─────── plateau
   │                    ╭────
   │                 ╭──╯
   │              ╭──╯
   │──────────────╯
   └────────────────────────────────→ z
```

D’après A2, $n_{\mathrm{O_3}}$ est proportionnel à $n_{\mathrm{O_2}}\sqrt{k_1}$. En bas, il manque des photons ; très haut, il manque du dioxygène. **La concentration d’ozone présente donc un maximum intermédiaire**, là où le dioxygène et les UV sont tous deux disponibles.

### Q14
#### Solution

Posons $a=Hn_0\sigma_{\mathrm{O_2}}$ et $u=\exp(-z/H)$. Alors $k_1(z)=k_{1,\infty}\exp(-au)$. La valeur de référence fixe la normalisation :

$$k_{1,\infty}=k_1(50\ \mathrm{km})\exp\!\left[a\exp\!\left(-\frac{50\ \mathrm{km}}H\right)\right].$$

Avec $H=7000\ \mathrm m$ dans $a$, on obtient $a\simeq39{,}1$ et $k_{1,\infty}\simeq3{,}09\times10^{-12}\ \mathrm{s^{-1}}$. D’après A2,

$$n_{\mathrm{O_3}}=n_0\sqrt{\frac{k_{1,\infty}k_2}{k_3k_4}}\,u\exp(-au/2).$$

La dérivée de $u\exp(-au/2)$ est du signe de $1-au/2$. Le maximum est atteint pour $u=2/a$, soit

$$\boxed{z_m=H\ln(a/2)\simeq20{,}8\ \mathrm{km}}.$$

La concentration correspondante est

$$\boxed{n_{\mathrm{O_3},m}=\frac{2}{H\sigma_{\mathrm{O_2}}}\sqrt{\frac{k_{1,\infty}k_2}{k_3k_4}}\,\exp(-1)\simeq2{,}3\times10^{-5}\ \mathrm{mol\,m^{-3}}}.$$

Le maximum se situe dans la stratosphère. À cette altitude, $n_{\mathrm{O_2}}\simeq0{,}48\ \mathrm{mol\,m^{-3}}$ ; avec environ 21 % de dioxygène dans l’air, la fraction molaire d’ozone est de l’ordre de **$10^{-5}$**, conformément à A2. La consommation de dioxygène pour former cette trace d’ozone est bien faible.

## Partie II — Modélisation linéaire de l’instabilité de Kelvin-Helmholtz

## II.A — Pression atmosphérique dans la zone concernée

### Q15
#### Solution

L’équilibre vertical d’une tranche d’air de section $S$ impose $P(z)S-P(z+\mathrm dz)S-\rho gS\,\mathrm dz=0$ au premier ordre. L’axe étant ascendant,

$$\boxed{\mathrm dP=-\rho g\,\mathrm dz}.$$

### Q16
#### Solution

Pour le gaz parfait isotherme, $\rho=MP/(RT_0)$. En substituant dans Q15 et en intégrant à partir du sol :

$$\begin{aligned}
\boxed{P(z)=P_0\exp\!\left(-\frac{z}{H_P}\right)},\\
H_P=\frac{RT_0}{Mg}.
\end{aligned}$$

### Q17
#### Solution

Pour une épaisseur verticale $h$, la baisse de pression rapportée à la pression à la base du nuage est indépendante de son altitude :

$$\frac{P_{\rm bas}-P_{\rm haut}}{P_{\rm bas}}=1-\exp(-h/H_P).$$

À $273\ \mathrm K$, $H_P\simeq7{,}97\ \mathrm{km}$. Le seuil de 10 % fixe l’épaisseur maximale à **$-H_P\ln(0{,}90)\simeq0{,}84\ \mathrm{km}$**.

Sur la figure 2, le nuage au centre de l’image occupe en hauteur environ 40 à 50 % du repère de 2 km, soit **0,8 à 1,0 km**. Le contour inférieur est en partie masqué par le relief. La baisse de pression estimée est de **10 à 12 %** environ. L’approximation est donc limite, car la variation peut dépasser 10 % sur toute la hauteur. Dans la seule zone ondulée au-dessus du trait à 4 500 m, l’épaisseur est d’environ 0,4 km et la baisse d’environ 5 %.

## II.B — Formation d’un nuage par soulèvement orographique

### Q18
#### Solution

Sur le versant au vent, le relief force l’ascension d’une parcelle d’air humide. On la suppose fermée, sans mélange, en équilibre de pression avec l’extérieur. La montée est rapide devant les échanges thermiques ; on modélise la détente par une **adiabatique réversible de gaz parfait**, d’abord sans condensation, donc « sèche » au sens de B3. La pression et la température diminuent. Le rapport de mélange réel $r$ se conserve, tandis que le rapport de mélange saturant diminue le long de cette détente. Lorsque $P_{\rm vap}=P_s(T)$, **la saturation est atteinte**. Une poursuite de la montée produit des gouttelettes, éventuellement des cristaux, qui rendent le nuage visible. La chaleur libérée par la condensation modère alors le refroidissement.

### Q19
#### Solution

Sur l’émagramme de B3 (figure 7), partir de **$10\,^\circ\mathrm C$ au sol**, au niveau de $1000\ \mathrm{hPa}$ sur le diagramme. Suivre l’**adiabatique sèche** jusqu’à sa première intersection avec l’**iso-rapport de mélange saturant $0{,}8\ \mathrm{g\,kg^{-1}}$**. On lit environ $-25\,^\circ\mathrm C$ et $630\ \mathrm{hPa}$.

En suivant les lignes obliques d’iso-altitude vers l’échelle de droite, on situe le début de la condensation entre **3,5 et 4 km** environ. C’est compatible avec le repère de **4,5 km** sur la photographie, qui traverse le nuage déjà formé.

## II.C — Modélisation de l’écoulement

**II.C.1) — Écoulements hors de la zone de mélange**

### Q20
#### Solution

Aucune masse ne traverse la paroi latérale d’un tube de courant stationnaire. Dans chaque tube, le débit massique **$D_{mi}=\rho_i v_iS$ est conservé** de section en section. La masse volumique y étant constante, le débit volumique **$D_{vi}=D_{mi}/\rho_i=v_iS$ est également conservé**. Rien n’impose à ce stade l’égalité des débits des deux tubes.

### Q21
#### Solution

Pour $T_1>T_2$, la loi $\rho=A+B/T$, avec $B>0$, donne $\rho_1<\rho_2$. À même débit massique et même section, $\rho_1v_1=\rho_2v_2$. Pour les vitesses prises dans le sens de l’écoulement, **$v_2/v_1=\rho_1/\rho_2<1$** : l’air chaud circule plus vite.

### Q22
#### Solution

La normale sortante de la partie supérieure sur sa face inférieure est $-\vec e_z$. La **force tangentielle par unité d’aire de la partie inférieure sur la partie supérieure** est

$$\boxed{\frac{\mathrm d\vec F_{\rm visq}}{\mathrm dS}=-\eta\frac{\mathrm dv_x}{\mathrm dz}\,\vec e_x}.$$

Elle freine la partie supérieure si celle-ci est la plus rapide.

### Q23
#### Solution

Pour $L\sim10^3\ \mathrm m$ et $U=40/3{,}6\ \mathrm{m\,s^{-1}}$,

$$\boxed{\mathrm{Re}=\frac{UL}{\nu_a}\simeq8\times10^8}.$$

L’inertie domine à cette échelle. Un **profil de base uniforme hors de la couche de cisaillement** est une idéalisation cohérente, la viscosité n’y imposant pas un profil fortement courbé. Ce très grand Reynolds ne prouve ni l’uniformité réelle, ni l’absence de fluctuations turbulentes.

**II.C.2) — Relation de Bernoulli**

### Q24
#### Solution

Dans un écoulement parfait, stationnaire, incompressible et homogène, soumis à la pesanteur, **le long d’une même ligne de courant**,

$$\boxed{P+\tfrac12\rho v^2+\rho gz=\text{constante}}.$$

La constante peut différer d’une ligne de courant à l’autre.

### Q25
#### Solution

On prend pour surface de contrôle fixe $\Sigma$ la surface d’un tube de courant mince fermé par deux sections normales, entrée E et sortie S. Le système matériel fermé $\Sigma^*$ occupe à $t$ le volume de contrôle augmenté de la tranche qui va entrer pendant $\mathrm dt$ ; à $t+\mathrm dt$, il occupe ce volume augmenté de la tranche sortie.

La stationnarité fait disparaître la variation d’énergie contenue dans le volume fixe. La conservation du débit et la constance de $\rho$ donnent une même masse $\mathrm dm=\rho\,\mathrm dV$ et un même volume $\mathrm dV$ aux deux tranches. La pression ne travaille pas sur les parois latérales, tangentes à la vitesse. Les actions de pression internes ont une puissance volumique $P\operatorname{div}\vec u$ nulle par incompressibilité. Le fluide parfait n’exerce pas d’efforts visqueux et le poids est pris en compte par l’énergie potentielle. Le bilan d’énergie mécanique donne

$$\mathrm dm\left[\frac{v_{\rm S}^2-v_{\rm E}^2}{2}+g(z_{\rm S}-z_{\rm E})\right]=(P_{\rm E}-P_{\rm S})\,\mathrm dV.$$

En divisant par $\mathrm dV$, on obtient **l’égalité des valeurs de Bernoulli de Q24** en E et S sur le tube infinitésimal.

**II.C.3) — Profil de vitesse dans la zone de mélange**

### Q26
#### Solution

Les raccords supérieur et inférieur imposent respectivement $\langle v\rangle+\gamma/2=v_1$ et $\langle v\rangle-\gamma/2=v_2$. Ainsi,

$$\begin{aligned}
\boxed{\langle v\rangle=\frac{v_1+v_2}{2}},\\
\boxed{\gamma=v_1-v_2}.
\end{aligned}$$

### Q27
#### Solution

Les lignes de champ sont **les droites horizontales $z=\text{constante}$**, orientées dans le sens de la vitesse. Pour le sens de la figure 3, la longueur des flèches indique la norme de la vitesse.

```text
 z ↑
   │       ──────────────────→   air chaud
+e/2 · · · · · · · · · · · · ·
   │       ─────────────→        zone de mélange
−e/2 · · · · · · · · · · · · ·
   │       ────────→             air froid
   └──────────────────────────→ x
```

Le profil, avec $u_x$ en abscisse, est formé de deux segments verticaux reliés par un segment oblique.

```text
 z ↑                     │ v₁
+e/2                     ●
                      ╱
  0                ●        vitesse moyenne
                ╱
−e/2         ●
             │ v₂
             └──────────────────→ uₓ
```

### Q28
#### Solution

La divergence est nulle : $u_x$ dépend de $z$, pas de $x$, et $u_z=0$. **Le profil est compatible avec l’incompressibilité et avec une densité uniforme dans chaque couche** ; les deux couches réunies ne sont pas homogènes si $\rho_1\ne\rho_2$.

La contrainte de Q22 est nulle sur les plateaux, mais de module $\eta|\gamma|/e$ dans la zone de mélange pour l’air visqueux. **Négliger la viscosité se justifie donc plus facilement à l’extérieur.** Cinématiquement, un cisaillement n’est pas interdit dans un modèle parfait : si l’on pose $\eta=0$, il n’engendre pas de contrainte visqueuse.

**II.C.4) — Effet d’une déformation de l’interface**

### Q29
#### Solution

Dans le raisonnement quasi stationnaire, les lignes de courant suivent l’interface sans la traverser. D’après Q20, à débit conservé, la vitesse augmente quand la section diminue. Le croquis accentue les déviations autour d’une bosse et d’un creux.

```text
                          bosse           creux
                           ╭──╮
air chaud   ───────────────╯  ╰──────────╮    ╭────────→
                                         ╰────╯
                          ╭────╮
                         ╭╯    ╰╮
interface   ─────────────╯      ╰──────╮        ╭──────→
                                       ╰╮      ╭╯
                                        ╰──────╯
                           ╭──╮
air froid   ───────────────╯  ╰──────────╮    ╭────────→
                                         ╰────╯
```

**Bosse :** les lignes se resserrent au-dessus (accélération) et s’écartent au-dessous (ralentissement). **Creux :** elles s’écartent au-dessus et se resserrent au-dessous ; les variations de vitesse s’inversent.

### Q30
#### Solution

Appliquons Q24 **séparément dans chaque couche**. Relativement à la pression de base à la même altitude, la variation de pression due au changement de vitesse est

$$p_i'=\tfrac12\rho_i(v_i^2-u_i^2).$$

Au-dessus d’une bosse, l’accélération produit une dépression ; au-dessous, le ralentissement produit une surpression. Ce déséquilibre dynamique tend à **soulever davantage la bosse**. Au creux, les signes s’inversent et le creux se creuse. **Le mécanisme de cisaillement amplifie la perturbation.** Il s’agit d’une tendance des pressions de part et d’autre d’une déformation imposée, non d’un saut permanent de pression à une interface libre sans tension superficielle. La stratification de densité sous pesanteur peut, elle, exercer un rappel.

## II.D — Condition d’instabilité de l’interface et onde de surface

**II.D.1) — Modes de la perturbation**

### Q31
#### Solution

À un instant fixé, les **lignes de courant** sont les courbes de niveau de la fonction courant réelle, comme les courbes d’altitude constante d’une carte topographique. Une carte d’isovaleurs donne donc les directions du champ en tout point régulier. Pour une fonction courant de perturbation seule, on ajoute celle de l’écoulement de base avant de tracer les lignes du champ total. En régime instationnaire, ces lignes ne sont pas en général les trajectoires.

### Q32
#### Solution

Dans chaque demi-espace ouvert, $v_b=v_i$ est constant, donc $v_b''=0$. En remplaçant la fonction courant par la forme proposée dans l’équation de Rayleigh, on peut diviser par l’exponentielle complexe et par $v_i-c\ne0$. Il reste, **de chaque côté de l’interface**,

$$\boxed{\Phi_i''-k^2\Phi_i=0}.$$

### Q33
#### Solution

Les solutions sont combinaisons de $\exp(kz)$ et $\exp(-kz)$. Puisque $k>0$, la première exponentielle est exclue en haut et la seconde en bas par la condition à l’infini. Les valeurs limites en $0^\pm$ fixent les coefficients :

$$\begin{aligned}
\boxed{\Phi_1(z)=A_1\exp(-kz)} && (z>0),\\
\boxed{\Phi_2(z)=A_2\exp(kz)} && (z<0).
\end{aligned}$$

### Q34
#### Solution

Pour un mode non nul, le déterminant du système en $(A_1,A_2)$ doit être nul, soit

$$(v_1-c)^2+(v_2-c)^2=0.$$

En posant $\langle V\rangle=(v_1+v_2)/2$ et $\Gamma=v_1-v_2>0$, l’équation devient $(c-\langle V\rangle)^2=-\Gamma^2/4$. Ainsi,

$$\boxed{c_\pm=\langle V\rangle\pm\mathrm i\,\Gamma/2}.$$

**Précision de phase :** la première équation de raccord impose $A_2/A_1=\mp\mathrm i$ pour $c_\pm$. Les deux amplitudes modales ne peuvent donc pas être simultanément réelles et non nulles, malgré la convention de l’énoncé. On peut choisir l’origine des phases dans une couche.

### Q35
#### Solution

Comme $\omega=kc$, les deux relations de dispersion sont

$$\boxed{\omega_\pm=k\langle V\rangle\pm\mathrm i\,k\Gamma/2}.$$

### Q36
#### Solution

Écrivons $A_i=|A_i|\exp(\mathrm i\varphi_i)$. La partie réelle dans la couche $i$ est

$$\Psi_i=|A_i|\exp(-k|z|)\exp(\omega_{\rm im}t)\cos(kx-\omega_{\rm re}t+\varphi_i).$$

Le déplacement à phase constante vérifie $k\,\mathrm dx-\omega_{\rm re}\,\mathrm dt=0$. Ainsi,

$$\begin{aligned}
v_\varphi&=\frac{\omega_{\rm re}}k\\
&=\operatorname{Re}(c)\\
&=\langle V\rangle.
\end{aligned}$$

### Q37
#### Solution

**Les deux branches se propagent dans le même sens**, celui de $\langle V\rangle$ : vers $+x$ si elle est positive, vers $-x$ si elle est négative ; il n’y a pas de déplacement de phase si elle est nulle.

Dans chaque couche, les plans $x=\text{constante}$ sont des plans d’équiphase, mais l’amplitude varie en $z$ : **onde de surface à phase plane, non uniforme sur un plan d’onde**. Il n’y a **pas de dispersion de phase**, car $v_\varphi$ ne dépend pas de $k$.

**II.D.2) — Croissance et profils**

### Q38
#### Solution

Les exponentielles spatiales de Q33 et temporelles de Q36 donnent

$$\begin{aligned}
\boxed{\delta=1/k},\\
\boxed{\sigma=k\Gamma/2}.
\end{aligned}$$

En prenant comme référence la phase de la couche étudiée, **$F(x,t)=\cos[k(x-\langle V\rangle t)]$**. Le produit demandé est $A_i\exp(-|z|/\delta)F(x,t)\exp(\pm\sigma t)$ dans cette convention locale.

Pour une même origine des phases dans les deux couches, il faut remplacer $A_iF$ par $|A_i|\cos[k(x-\langle V\rangle t)+\varphi_i]$ : le raccord de Q34 exclut un cosinus réel commun avec deux coefficients réels.

### Q39
#### Solution

La convention $\exp[\mathrm i(kx-\omega t)]$ donne le facteur réel $\exp(\omega_{\rm im}t)$. C’est donc **la branche $+$**, de partie imaginaire positive, qui croît. La branche $-$ décroît.

À $k$ fixé, **la croissance est d’autant plus rapide que $\Gamma$ est grand**, puisque $\sigma=k\Gamma/2$.

### Q40
#### Solution

Avec $\theta=k(x-\langle V\rangle t)$, la fonction courant réelle du mode instable est

$$\Psi(x,z,t)=
\begin{cases}
\exp(-kz+\sigma t)\operatorname{Re}(A_1\exp(\mathrm i\theta)),&z>0,\\
\exp(kz+\sigma t)\operatorname{Re}(A_2\exp(\mathrm i\theta)),&z<0.
\end{cases}$$

Dans la convention d’une amplitude réelle prise séparément sur chaque côté, les facteurs oscillants s’écrivent **$A_i\cos\theta$**.

Dans un repère de phase commun avec $A_1$ réel, ils sont respectivement proportionnels à **$\cos\theta$ en haut et $\sin\theta$ en bas** sur la branche croissante.

### Q41
#### Solution

À $x,t$ fixés, soit $C_i$ la valeur limite de $\Psi$ en $0^\pm$ du côté $i$. Le tracé est constitué de deux exponentielles. Voici le profil pour un instant où $C_1>C_2>0$.

```text
 Ψ ↑                          ○ C₁
   │                          ┆╲
   │                      C₂ ○┆ ╲
   │                       ╭╯ ┆  ╲
   │                    ╭──╯  ┆   ╰─────●──╮
   │              ╭──●──╯     ┆            ╰──╮
   │       ───────╯           ┆               ╰────
   └─────────────────┬────────┼─────────┬──────────→ z
                    −δ        0        +δ
```

| $z$ | $-\infty$ | $-\delta$ | $0^-$ | $0^+$ | $+\delta$ | $+\infty$ |
|---|---:|---:|---:|---:|---:|---:|
| $\Psi$ | $0$ | $C_2/\mathrm e$ | $C_2$ | $C_1$ | $C_1/\mathrm e$ | $0$ |

**$\delta=1/k$ est la distance d’atténuation d’un facteur $\mathrm e$** à partir de l’interface. Au cours du temps, cette largeur ne change pas. À $x$ fixé, les $C_i$ oscillent si $\langle V\rangle\ne0$, changent de signe et ont une enveloppe qui croît comme $\exp(\sigma t)$. Ce n’est pas la valeur instantanée qui croît monotonement.

### Q42
#### Solution

À $z$ fixé, le tracé est une **sinusoïde de longueur d’onde $\lambda=2\pi/k$**. À l’instant $t$, on note $x_c$ l’abscisse d’une crête et $B=|A_i|\exp(-k|z|+\sigma t)$ son amplitude.

```text
 Ψ ↑      ╭─●─╮                           ╭─●─╮     +B
   │    ╭─╯   ╰─╮                       ╭─╯   ╰─╮
 0 ├────╯───────╰─╮───────────────────╭─╯───────╰──→ x
   │              ╰─╮               ╭─╯
   │                ╰───────●───────╯               −B
            ├─────────────── λ ─────────────┤
           x_c
```

| $x-x_c$ | $0$ | $\lambda/4$ | $\lambda/2$ | $3\lambda/4$ | $\lambda$ |
|---|---:|---:|---:|---:|---:|
| $\Psi$ | $B$ | $0$ | $-B$ | $0$ | $B$ |

En une durée $\Delta t$, le profil se translate de **$\langle V\rangle\Delta t$** et son amplitude est multipliée par **$\exp(\sigma\Delta t)$**, sans changement de longueur d’onde.

**II.D.3) — Temps de développement**

### Q43
#### Solution

Le temps d’amplification d’un facteur $\mathrm e$ vaut

$$\boxed{\tau=\frac1\sigma=\frac{\lambda}{\pi\Gamma}}.$$

Sur la figure 2, mesurer une longueur $d$ couvrant $N$ **intervalles** entre crêtes et la longueur $b$ du repère « environ 2 km », dans la même unité sur l’image. Alors $\lambda\simeq(2\ \mathrm{km})d/(Nb)$. Avec $\Gamma\simeq10\ \mathrm{m\,s^{-1}}$,

$$\boxed{\tau\simeq64\,\frac{d}{Nb}\ \mathrm s}.$$

Sur la photographie, cinq crêtes successives au centre couvrent quatre intervalles et une distance horizontale d’environ $1{,}1b$. On en déduit $\lambda\simeq0{,}55\ \mathrm{km}$ et **$\tau\simeq18\ \mathrm s$**, soit de l’ordre de vingt secondes. L’amplitude peut ainsi évoluer sensiblement en quelques dizaines de secondes, ce qui est compatible avec l’aspect fugace du motif.

## Bilan

Le maximum d’ozone, vers **21 km**, résulte du produit de deux facteurs antagonistes : disponibilité du dioxygène et pénétration des UV. Pour le nuage, la saturation explique la condensation ; c’est un autre mécanisme, le cisaillement, qui explique la croissance des ondulations. Le modèle prédit une advection à la vitesse moyenne, une pénétration verticale $1/k$ et un temps de croissance $\lambda/(\pi\Gamma)$. Il ne décrit pas le déferlement non linéaire.
