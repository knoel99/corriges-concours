# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/117479a2e702b9e7c52196ecfb6578e768dcaef2#diff-cb9a8c476cfcead3a3c5731197f0030cb635a23e98bdd1e289ad6c1b8f181a08) |

## Présentation du sujet

L’épreuve dure 3 h 30. L’exercice 1, obligatoire et noté sur 10 points, étudie l’acide méthacrylique, l’estérification qui fournit le monomère MMA et la polymérisation qui donne le PMMA. Le candidat traite ensuite deux exercices à 5 points parmi le saut à l’élastique (A), la mesure d’épaisseur d’un film plastique (B) et les interférences dans un film de savon (C). Les trois options sont corrigées ci-dessous.

## Exercice 1 — Vers la synthèse du Plexiglas

Le méthacrylate de méthyle (MMA) est le monomère du polyméthacrylate de méthyle (PMMA).

## 1. Étude de l’acide méthacrylique

### Q1.1

#### Solution

**Manipuler sous hotte avec une blouse, des lunettes de protection et des gants adaptés.** La hotte limite l’inhalation des vapeurs nocives et irritantes. Les équipements protègent la peau et les yeux des projections d’un liquide corrosif et toxique par contact cutané. Utiliser une propipette en cas de prélèvement à la pipette, afin d’éviter une ingestion.

### Q1.2

#### Solution

Formule topologique de l’acide méthacrylique, avec les carbones implicites aux extrémités des traits et aux jonctions.

```text
               O
               ║
    ═════●─────●──OH
         │
         │
```

**Entourer le groupe carboxyle** $\mathrm{-C(=O)-OH}$ **et la double liaison** $\mathrm{C{=}C}$, caractéristique de l’alcène.

### Q1.3

#### Solution

Le groupe carboxyle peut céder l’ion $\mathrm{H^+}$ porté par son groupe $\mathrm{O-H}$. La molécule est donc un **acide de Brønsted**. Sa base conjuguée est l’ion méthacrylate. Le couple s’écrit $\mathrm{CH_2{=}C(CH_3){-}COOH/CH_2{=}C(CH_3){-}COO^-}$.

### Q1.4

#### Solution

L’acide transmet un proton à l’eau.

$$
\boxed{\mathrm{HA_{(aq)} + H_2O_{(l)} \rightleftharpoons A^-_{(aq)} + H_3O^+_{(aq)}}}
$$

### Q1.5

#### Solution

Avec la concentration de référence $c^\circ=1\,\mathrm{mol\,L^{-1}}$, la constante d’acidité s’écrit

$$
\boxed{K_{\mathrm A}=\frac{[\mathrm{A^-}]_{\mathrm{eq}}[\mathrm{H_3O^+}]_{\mathrm{eq}}}{[\mathrm{HA}]_{\mathrm{eq}}c^\circ}}
$$

L’eau est le solvant. Avec les valeurs numériques des concentrations en $\mathrm{mol\,L^{-1}}$, le facteur $c^\circ$ vaut 1.

### Q1.6

#### Solution

La concentration initiale en acide est

$$
c=\frac{c_m}{M}
$$

$$
c\simeq 1{,}16\,\mathrm{mol\,L^{-1}}
$$

En négligeant l’autoprotolyse de l’eau, la dissociation d’une concentration $x$ d’acide forme la même concentration de chaque ion. À l’équilibre, $[\mathrm{A^-}]_{\mathrm{eq}}$ et $[\mathrm{H_3O^+}]_{\mathrm{eq}}$ valent $x$, et $[\mathrm{HA}]_{\mathrm{eq}}$ vaut $c-x$. On obtient

$$
K_{\mathrm A}=\frac{x^2}{(c-x)c^\circ}
$$

Avec $K_{\mathrm A}=10^{-4{,}7}$, la racine positive de l’équation du second degré est

$$
x=\frac{\sqrt{(K_{\mathrm A}c^\circ)^2+4K_{\mathrm A}c^\circ c}-K_{\mathrm A}c^\circ}{2}
$$

$$
x\simeq 4{,}8\times 10^{-3}\,\mathrm{mol\,L^{-1}}
$$

Cette valeur confirme que les ions oxonium proviennent essentiellement de l’acide. On en déduit

$$
\mathrm{pH}=-\log_{10}(x/c^\circ)
$$

$$
\boxed{\mathrm{pH}\simeq 2{,}3}
$$

## 2. Synthèse du monomère — le méthacrylate de méthyle (MMA)

### Q2.1

#### Solution

**Chauffage à reflux du mélange réactionnel.**

```text
                  Ouvert à l’air
                        │
  Sortie d’eau ← ┌──────┴──────┐  raccord supérieur
                 │ Réfrigérant │
                 │   vertical  │
 Entrée d’eau  → └──────┬──────┘  raccord inférieur
                        │
                   .─────────.
                  (   Ballon  )  mélange réactionnel agité
                   '─────────'
                  Chauffe-ballon
```

Les vapeurs se condensent dans le réfrigérant et le liquide retombe dans le ballon.

### Q2.2

#### Solution

L’acide méthacrylique et le méthanol réagissent mole à mole pour former le MMA et l’eau. L’estérification est limitée.

$$
\boxed{\mathrm{CH_2{=}C(CH_3){-}COOH + CH_3OH \rightleftharpoons CH_2{=}C(CH_3){-}COOCH_3 + H_2O}}
$$

### Q2.3

#### Solution

**La phase organique est au-dessus** lors du lavage à l’eau glacée. Elle est principalement constituée d’éther diéthylique, de densité $0{,}71$, et contient le MMA extrait, de densité $0{,}94$ et peu soluble dans l’eau. **La phase aqueuse est en dessous.** L’eau de lavage reçoit du méthanol et de l’acide méthacrylique résiduels, solubles dans l’eau, ainsi que des espèces issues de l’acide sulfurique.

### Q2.4

#### Solution

La distillation fractionnée **isole et purifie le MMA** par différence de températures d’ébullition. Surveiller la température des vapeurs en tête de colonne et recueillir, à pression atmosphérique, **la fraction correspondant à un palier vers $101\,^\circ\mathrm C$**.

### Q2.5

#### Solution

Pour l’acide méthacrylique, avec $m_{\mathrm{acide}}=10{,}0\,\mathrm g$,

$$
n_{\mathrm{acide}}=\frac{m_{\mathrm{acide}}}{M_{\mathrm{acide}}}
$$

$$
\boxed{n_{\mathrm{acide}}\simeq 0{,}116\,\mathrm{mol}}
$$

Pour le méthanol, avec $V_{\text{méthanol}}=35\,\mathrm{mL}$, la masse volumique vaut $0{,}79\,\mathrm{g\,mL^{-1}}$.

$$
n_{\text{méthanol}}=\frac{\rho_{\text{méthanol}}V_{\text{méthanol}}}{M_{\text{méthanol}}}
$$

$$
\boxed{n_{\text{méthanol}}\simeq 0{,}86\,\mathrm{mol}}
$$

L’acide sulfurique joue le rôle de catalyseur.

### Q2.6

#### Solution

Les coefficients stœchiométriques de l’acide et du méthanol valent 1. L’acide méthacrylique est limitant, donc la quantité maximale de MMA vaut $n_{\mathrm{acide}}$.

$$
m_{\mathrm{MMA,max}}=n_{\mathrm{acide}}M_{\mathrm{MMA}}
$$

$$
\boxed{m_{\mathrm{MMA,max}}\simeq 11{,}6\,\mathrm g}
$$

### Q2.7

#### Solution

**Le chauffage à reflux accélère la transformation.** L’acide sulfurique la catalyse aussi. **Le méthanol introduit en excès favorise la formation de l’ester à l’équilibre** et augmente le rendement de l’estérification.

## 3. Synthèse et propriétés du polymère — le polyméthacrylate de méthyle (PMMA)

### Q3.1

#### Solution

La double liaison carbone-carbone du MMA s’ouvre. Les deux carbones rejoignent le squelette de la macromolécule, ce qui donne le motif suivant.

$$
\boxed{\mathrm{-CH_2-C(CH_3)(COOCH_3)-}}
$$

### Q3.2

#### Solution

L’absorption associée à la double liaison $\mathrm{C{=}C}$ du MMA se situe dans la plage $1620$ à $1690\,\mathrm{cm^{-1}}$. Cette liaison est consommée au cours de la polymérisation. Le groupe ester est conservé, ce qui explique la présence de la bande $\mathrm{C{=}O}$ dans les deux spectres. **La diminution de la bande du $\mathrm{C{=}C}$ permet de suivre la disparition du monomère.**

### Q3.3

#### Solution

La concentration finale est négligeable à l’échelle de la figure 3. La demi-réaction correspond donc à la consommation de la moitié de la concentration initiale.

$$
[\mathrm{MMA}](t_{1/2})\simeq \frac{[\mathrm{MMA}](0)}{2}
$$

L’horizontale d’ordonnée $259\,\mathrm{mmol\,L^{-1}}$ coupe la courbe pointillée à un temps **$t_{1/2}$ d’environ $1{,}2\,\mathrm h$**. Le point à 1 h est encore à $311\,\mathrm{mmol\,L^{-1}}$, au-dessus de $259\,\mathrm{mmol\,L^{-1}}$ : le seuil n’est franchi qu’après 1 h. La polymérisation se déroule à l’échelle de l’heure. Après 6 h, il reste environ 3 % du monomère initial.

### Q3.4

#### Solution

La vitesse volumique de disparition est l’opposé de la dérivée de la concentration.

$$
v_{p,0}=-\left.\frac{\mathrm d[\mathrm{MMA}]}{\mathrm dt}\right|_0
$$

On trace la tangente à l’origine de la courbe lissée de la figure 3. Elle part du point $(0\,\mathrm h\,;\,518\,\mathrm{mmol\,L^{-1}})$ et passe approximativement par $(1{,}0\,\mathrm h\,;\,310\,\mathrm{mmol\,L^{-1}})$. La figure 4 confirme l’ordre de grandeur : son point d’abscisse $518\,\mathrm{mmol\,L^{-1}}$ a une ordonnée voisine de $207\,\mathrm{mmol\,L^{-1}\,h^{-1}}$.

$$
v_{p,0}\simeq -\frac{310-518}{1{,}0-0}\,\mathrm{mmol\,L^{-1}\,h^{-1}}
$$

$$
\boxed{v_{p,0}\simeq 2{,}1\times 10^2\,\mathrm{mmol\,L^{-1}\,h^{-1}}}
$$

### Q3.5

#### Solution

Une loi d’ordre 1 impose une proportionnalité entre vitesse et concentration.

$$
v_p=k[\mathrm{MMA}]
$$

La droite pointillée de la figure 4 passe près de l’origine et suit la tendance d’ensemble des points. **Un ordre 1 constitue un modèle approché.** L’écart du point à $311\,\mathrm{mmol\,L^{-1}}$ illustre la dispersion des mesures autour de cette droite.

## Exercice A — Saut à l’élastique

### Q1

#### Solution

En chute libre dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne $m\vec a=m\vec g$. L’axe vertical est dirigé vers le haut.

$$
\boxed{\vec a(t)=\begin{pmatrix}0\\-g\end{pmatrix}_{(\vec i,\vec k)}}
$$

### Q2

#### Solution

La primitive de $a_z$ qui vérifie $v_z(0)=-v_0$ est

$$
v_z(t)=-gt-v_0
$$

En intégrant avec $z(0)=H$, on trouve

$$
\boxed{z(t)=-\frac{1}{2}gt^2-v_0t+H}
$$

### Q3

#### Solution

**Oui.** Le coefficient du terme en $t^2$, $-4{,}90\,\mathrm{m\,s^{-2}}$, correspond à $-g/2$. Le terme constant, $49{,}8\,\mathrm m$, concorde avec la hauteur initiale d’environ $50\,\mathrm m$.

### Q4

#### Solution

L’élastique commence à se tendre quand la chute atteint $L_0$.

$$
H-z(t)=L_0
$$

Dans l’ajustement expérimental, notons $a$ la valeur $4{,}90\,\mathrm{m\,s^{-2}}$ du coefficient de $t^2$ en valeur absolue. Le déplacement vers le bas vaut alors $at^2+v_0t$, avec $v_0=1{,}10\,\mathrm{m\,s^{-1}}$. La racine positive de l’équation est

$$
t=\frac{\sqrt{v_0^2+4aL_0}-v_0}{2a}
$$

$$
\boxed{t\simeq 1{,}17\,\mathrm s}
$$

### Q5

#### Solution

La vitesse est la norme du vecteur vitesse. Le sauteur descend, donc $v=-v_z$.

$$
v=g t+v_0
$$

À la mise en tension, on obtient

$$
\boxed{v\simeq 12{,}6\,\mathrm{m\,s^{-1}}}
$$

## 6. Distance de sécurité

### Q6.1

#### Solution

**La courbe C représente l’énergie cinétique.** Elle est faible au départ, croît en chute libre et revient presque à zéro au point bas, lorsque le sauteur s’arrête. **La courbe B représente l’énergie potentielle de pesanteur**, $mgz$, qui diminue à la descente puis augmente à la remontée. **La courbe A représente l’énergie mécanique** du système sauteur-élastique. En phase 1, elle est la somme des deux précédentes et reste sensiblement constante.

### Q6.2

#### Solution

Lorsque l’élastique est tendu, il faut ajouter l’énergie potentielle élastique à l’énergie cinétique et à l’énergie potentielle de pesanteur. **Il faut connaître la loi reliant la tension de l’élastique à son allongement**, soit sa raideur $k$ si cette loi est linéaire. L’allongement se déduit alors de la position du sauteur et de la longueur à vide. Dans le modèle linéaire,

$$
E_{\text{p, él}}=\frac{1}{2}k(\Delta L)^2
$$

### Q6.3

#### Solution

Le minimum de la courbe B, vers $2{,}5\,\mathrm s$, est d’environ $2{,}25\times 10^4\,\mathrm J$. L’altitude minimale vaut

$$
z_{\min}=\frac{E_{\mathrm{p,min}}}{mg}
$$

$$
z_{\min}\simeq 29\,\mathrm m
$$

Sur la première descente, la distance maximale depuis le pont vaut

$$
d_{\max}=H-z_{\min}
$$

$$
\boxed{d_{\max}\simeq 21\,\mathrm m}
$$

La longueur à vide est comprise dans cette distance.

$$
\Delta L_{\max}=d_{\max}-L_0
$$

L’allongement maximal est d’environ $13\,\mathrm m$, inférieur à $4L_0$, soit $32\,\mathrm m$. **Le critère de sécurité donné est respecté.**

## Exercice B — Mesures d’épaisseur

## 1. Mesure optique de l’épaisseur du film plastique

### Q1.1

#### Solution

Depuis $B$, tracer un rayon passant par $O_1$, qui continue en ligne droite, et un rayon parallèle à l’axe, qui ressort de l’objectif en passant par $F'_1$.

L’intersection des rayons donne $B_1$ sous l’axe. Sa projection $A_1$ sur l’axe est située **entre $F'_1$ et $F_2$** sur l’annexe.

Depuis $B_1$, tracer un rayon passant par $O_2$ et un rayon parallèle à l’axe qui ressort de l’oculaire en passant par $F'_2$.

Les rayons émergents se coupent en **$B_2$, au-dessus de l’axe et à droite de $F'_2$**. La projection de $B_2$ sur l’axe donne $A_2$.

### Q1.2

#### Solution

Les rayons émergents se rencontrent en $B_2$. L’image est **réelle, droite par rapport à $AB$ et agrandie**. Les deux lentilles retournent chacune l’image et la construction donne une hauteur $A_2B_2$ supérieure à celle de $AB$.

### Q1.3

#### Solution

Pour que les rayons issus d’un même point de l’image intermédiaire émergent parallèlement entre eux, **$A_1B_1$ doit se former dans le plan focal objet de l’oculaire**. Il faut placer $A_1$ en $F_2$.

### Q1.4

#### Solution

On lit environ 128 et 150 sur la figure 3, soit un écart $\Delta g$ de 22 unités sur la graduation. Le déplacement $\Delta d$ est donné par

$$
\Delta d=\frac{\Delta g}{10}\times 20\,\mathrm{\mu m}
$$

$$
\Delta d\simeq 44\,\mathrm{\mu m}
$$

L’épaisseur est donc donnée par

$$
e=n\Delta d
$$

$$
\boxed{e\simeq 66\,\mathrm{\mu m}}
$$

Cette valeur se trouve dans l’intervalle donné de $50$ à $120\,\mathrm{\mu m}$.

## 2. Mesure capacitive de l’épaisseur du film plastique

### Q2.1

#### Solution

Le courant $i$ entre par l’armature de charge $q$ du condensateur. La loi des mailles donne

$$
E=Ri+u_C
$$

D’après $q=Cu_C$, on a

$$
i=C\frac{\mathrm du_C}{\mathrm dt}
$$

Après substitution, pour $t\geq 0$,

$$
\boxed{RC\frac{\mathrm du_C}{\mathrm dt}+u_C=E}
$$

### Q2.2

#### Solution

En régime permanent, la dérivée de $u_C$ s’annule et $u_C$ tend vers $B$. D’où

$$
\boxed{B=E}
$$

Comme le condensateur est initialement déchargé, $A+B$ vaut zéro.

$$
\boxed{A=-E}
$$

En injectant la solution proposée dans l’équation, le coefficient du terme exponentiel doit être nul.

$$
A\left(1-\frac{RC}{\tau}\right)=0
$$

Pour la charge étudiée, $A$ est non nul et

$$
\boxed{\tau=RC}
$$

### Q2.3

#### Solution

Sur la figure 6, le palier donne **$B\simeq 6{,}0\,\mathrm V$**. À $t=\tau$,

$$
u_C(\tau)=B(1-\mathrm e^{-1})
$$

On repère donc le point de la courbe d’ordonnée $0{,}632B$, soit environ $3{,}8\,\mathrm V$. Son abscisse donne **$\tau\simeq 6{,}0\times10^{-5}\,\mathrm s$**.

### Q2.4

#### Solution

$$
C=\frac{\tau}{R}
$$

Avec $R=1{,}00\times 10^4\,\mathrm{\Omega}$,

$$
\boxed{C\simeq 6{,}0\times 10^{-9}\,\mathrm F}
$$

### Q2.5

#### Solution

L’aire commune des armatures vaut $S=(0{,}20\,\mathrm m)^2$. Les deux films entre les armatures ont ensemble l’épaisseur $2e$. En isolant $e$ dans la relation fournie, on obtient en unités SI

$$
e=\frac{1{,}95\times 10^{-11}S}{2C}
$$

$$
\boxed{e\simeq 65\,\mathrm{\mu m}}
$$

L’épaisseur se situe dans la gamme annoncée et concorde avec la mesure optique à la précision des lectures graphiques.

## Exercice C — Étude d’un film de savon

## 1. Le phénomène d’interférences

### Q1.1

#### Solution

Sur l’image filtrée à $600\,\mathrm{nm}$, **les bandes claires correspondent aux interférences constructives** et **les bandes sombres aux interférences destructives**. L’intensité est maximale dans les premières et minimale dans les secondes.

### Q1.2

#### Solution

Les interférences sont **constructives lorsque les deux ondes arrivent en phase**. Leurs amplitudes se renforcent. Elles sont **destructives lorsque les ondes arrivent en opposition de phase**. Leurs amplitudes se compensent, totalement si elles sont égales.

### Q1.3

#### Solution

Sous incidence normale, la différence de chemin optique donnée conduit à

$$
\frac{\delta(M)}{\lambda}=\frac{2ne}{\lambda}-\frac{1}{2}
$$

$$
\frac{\delta(M)}{\lambda}\simeq 3{,}52
$$

Ce rapport est très proche du demi-entier $3{,}5$. **Les interférences sont donc quasi destructives au point $M$.**

## 2. Comparaison du phénomène d’interférences suivant la longueur d’onde étudiée

### Q2.1

#### Solution

Pour des interférences constructives, $\delta$ vaut un multiple entier de $\lambda$. On obtient

$$
2ne_k-\frac{\lambda}{2}=k\lambda
$$

$$
\boxed{e_k=\frac{2k+1}{4}\frac{\lambda}{n}}
$$

Comme $e_k$ est positive, l’entier $k$ est positif ou nul.

### Q2.2

#### Solution

L’épaisseur augmente avec $k$. Le minimum correspond à $k=0$.

$$
e_{\min}=\frac{\lambda_{\mathrm{bleu}}}{4n}
$$

Avec $\lambda_{\mathrm{bleu}}=458\,\mathrm{nm}$ et $n=1{,}34$,

$$
\boxed{e_{\min}\simeq 85{,}4\,\mathrm{nm}}
$$

### Q2.3

#### Solution

Sous l’effet de la pesanteur, le liquide s’écoule vers le bas. **Le film s’amincit progressivement de haut en bas.** Là où il devient très mince, la différence de chemin optique approche $-\lambda/2$ et les interférences sont destructives. La zone sombre gagne donc des régions situées plus bas.

### Q2.4

#### Solution

En prolongeant le comptage des franges claires numérotées sur la figure 5, le point $A$ correspond à **l’ordre 8 en bleu et à l’ordre 6 en rouge-orangé**. L’expression de la question 2.1 donne pour les deux lectures

$$
e_{8,\mathrm{bleu}}=\frac{17\lambda_{\mathrm{bleu}}}{4n}
$$

$$
e_{6,\mathrm{rouge}}=\frac{13\lambda_{\mathrm{rouge}}}{4n}
$$

Avec les longueurs d’onde fournies, on trouve respectivement environ $1453\,\mathrm{nm}$ et $1455\,\mathrm{nm}$. Ces valeurs sont compatibles avec le recouvrement des deux franges claires.

$$
\boxed{e_A\simeq 1{,}45\,\mathrm{\mu m}}
$$

## Bilan

L’estérification fournit au maximum $11{,}6\,\mathrm g$ de MMA avec les quantités introduites. La consommation de la double liaison permet de suivre sa polymérisation. Pour les exercices au choix, le sauteur descend d’environ $21\,\mathrm m$, les deux méthodes donnent une épaisseur de plastique voisine de $65\,\mathrm{\mu m}$ et la superposition des franges au point $A$ correspond à environ $1{,}45\,\mathrm{\mu m}$ de film de savon.
