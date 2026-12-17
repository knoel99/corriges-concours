# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/364244aa856bfae4f9aff473b353909d7fce5a1c#diff-194fc43d450c52a14fa2a7a32a0055a1ebede0f6cbc136e8faf21f876639384e) |

## Présentation du sujet

L'épreuve du 12 mai 2022 dure 3 h 30. L'exercice I, obligatoire et noté sur 10 points, étudie Mars par l'optique puis la mécanique. Le candidat choisit deux des trois exercices à 5 points sur la vanilline, l'effaceur d'encre et les piles historiques. Ce corrigé traite également les trois exercices au choix.

## Exercice I — Observation de la planète Mars

### 1. Observation de Mars avec une lunette astronomique

### Q1

#### Solution

**$L_1$ est l'objectif et $L_2$ est l'oculaire.** La lumière venant de Mars traverse d'abord l'objectif, puis l'oculaire placé du côté de l'œil.

### Q2

#### Solution

Une lunette afocale donne d'un objet à l'infini une **image à l'infini**. Les rayons venant d'un point à l'infini arrivent parallèles entre eux sur $L_1$. Ils convergent dans son plan focal image et ressortent parallèles entre eux après $L_2$ si ce plan est aussi le plan focal objet de l'oculaire.

$$
\boxed{F'_1=F_2}
$$

Sur l'annexe, ces deux foyers se placent au même repère, à l'intersection de la verticale pointillée et de l'axe optique. Ce repère est à gauche de $O_2$, symétrique de $F'_2$ par rapport à $O_2$.

### Q3

#### Solution

1. Prolonger sans les dévier les deux rayons qui passent par $O_1$. Ils coupent le plan focal image de $L_1$ en $P'_1$ sous l'axe et en $P'_2$ au-dessus de l'axe. Après $L_1$, le second rayon issu de chaque point passe aussi par l'image intermédiaire correspondante.
2. Prolonger chaque rayon jusqu'à son point d'incidence sur $L_2$. Pour chaque image intermédiaire $P'_i$, tracer la droite $P'_iO_2$ qui donne la direction de sortie. À partir des deux points d'incidence du faisceau correspondant, tracer les rayons émergents parallèles à cette droite.
3. **Indiquer $\theta'$ entre les directions des deux faisceaux émergents**, par exemple entre les prolongements vers la droite de $P'_1O_2$ et de $P'_2O_2$.

### Q4

#### Solution

$$
G_{\mathrm{lunette}}=\frac{f'_1}{f'_2}
$$

Le rapport de 900 mm à 20 mm donne **un grossissement de 45**, sans unité.

### Q5

#### Solution

L'angle sous lequel Mars est vue est inférieur au pouvoir séparateur de l'œil.

$$
4{,}9\times10^{-5}\,\mathrm{rad}<2{,}9\times10^{-4}\,\mathrm{rad}
$$

**L'œil ne distingue pas les deux points diamétralement opposés.** Mars apparaît comme un point lumineux.

### Q6

#### Solution

$$
\theta'=G_{\mathrm{lunette}}\theta
$$

Avec le grossissement 45, on obtient l'angle apparent suivant.

$$
\theta'\simeq 2{,}2\times10^{-3}\,\mathrm{rad}
$$

Cet angle est supérieur à $\varepsilon$. **L'observateur distingue les deux bords opposés de Mars et voit un petit disque.**

### 2. Détermination du diamètre de Mars

### Q7

#### Solution

Pour un même diamètre, l'angle apparent est d'autant plus grand que la distance est petite. Sur la figure 2, $D_1<D_2$. Le point A, d'ordonnée maximale, correspond donc à $\theta_1$ et le point B, d'ordonnée minimale, à $\theta_2$. La lecture de la figure 1 donne les valeurs approchées suivantes.

$$
\boxed{\theta_1\simeq 1{,}18\times10^{-4}\,\mathrm{rad}}
$$

$$
\boxed{\theta_2\simeq 1{,}7\times10^{-5}\,\mathrm{rad}}
$$

### Q8

#### Solution

La Terre est située entre les deux positions extrêmes de Mars. Leur séparation vaut deux fois le rayon de l'orbite martienne.

$$
D_1+D_2=2r_{\mathrm{SM}}
$$

Dans l'approximation des petits angles, la distance à chaque position $i$ vérifie la relation suivante.

$$
D_i=\frac{d_{\mathrm M}}{\theta_i}
$$

En reportant les deux distances dans leur somme, on obtient l'expression recherchée.

$$
\boxed{d_{\mathrm M}=\frac{2r_{\mathrm{SM}}}{1/\theta_1+1/\theta_2}}
$$

### Q9

#### Solution

On applique l'expression de Q8 avec $r_{\mathrm{SM}}$ en kilomètres.

$$
d_{\mathrm M}\simeq\frac{2\times 2{,}28\times10^8}{1/(1{,}18\times10^{-4})+1/(1{,}7\times10^{-5})}\,\mathrm{km}
$$

$$
\boxed{d_{\mathrm M}\simeq 6{,}8\times10^3\,\mathrm{km}}
$$

Cette valeur est **compatible avec le diamètre de référence de $6{,}78\times10^3\,\mathrm{km}$**, compte tenu de la précision de la lecture graphique.

### 3. Détermination de la masse de Mars

### Q10

#### Solution

Dans le référentiel centré sur Mars, supposé galiléen, on note $m_{\mathrm P}$ la masse de Phobos et $\vec n$ le vecteur unitaire dirigé de Phobos vers Mars. La seule force exercée sur Phobos est l'attraction de Mars.

$$
\vec F_{\mathrm{M}\to\mathrm{P}}=\frac{G M_{\mathrm M}m_{\mathrm P}}{r_{\mathrm{MP}}^2}\vec n
$$

La deuxième loi de Newton s'écrit

$$
m_{\mathrm P}\vec a=\vec F_{\mathrm{M}\to\mathrm{P}}.
$$

Après simplification par $m_{\mathrm P}$, on obtient l'accélération.

$$
\vec a=\frac{G M_{\mathrm M}}{r_{\mathrm{MP}}^2}\vec n.
$$

L'accélération étant purement radiale, la vitesse a une norme constante. Pour le mouvement circulaire de Phobos, la projection sur $\vec n$ donne

$$
\frac{v^2}{r_{\mathrm{MP}}}=\frac{G M_{\mathrm M}}{r_{\mathrm{MP}}^2}.
$$

On en déduit la norme de la vitesse.

$$
\boxed{v=\sqrt{\frac{G M_{\mathrm M}}{r_{\mathrm{MP}}}}}
$$

### Q11

#### Solution

Phobos parcourt la circonférence de son orbite en une période $T$.

$$
v=\frac{2\pi r_{\mathrm{MP}}}{T}
$$

En reportant cette vitesse dans la relation de Q10, on obtient la masse de Mars.

$$
M_{\mathrm M}=\frac{4\pi^2 r_{\mathrm{MP}}^3}{G T^2}
$$

La période de 7 h 39 min vaut $27\,540\,\mathrm{s}$ et le rayon orbital vaut $9{,}38\times10^6\,\mathrm m$. L'application numérique donne

$$
\boxed{M_{\mathrm M}\simeq 6{,}44\times10^{23}\,\mathrm{kg}}.
$$

Le rapport à la masse de la Terre vaut environ $0{,}108$. **La masse de Mars est bien voisine du dixième de celle de la Terre.**

## Exercice A — L'arôme de vanille

### 1. Étude de produits commerciaux « vanillés »

### Q1

#### Solution

La formule brute de la vanilline est $\mathrm{C_8H_8O_3}$ et celle de l'éthylvanilline est $\mathrm{C_9H_{10}O_3}$. Le remplacement du groupe méthoxy par un groupe éthoxy ajoute un carbone et deux hydrogènes. **Ces molécules ne sont pas isomères de constitution**, car leurs formules brutes diffèrent.

### Q2

#### Solution

```text
                          O──
                          │
                ╭─────────╮
  ╭┄┄┄╮        ╱           ╲
  ┊ O ┊       ╱             ╲
  ┊ ║ ┊      ╱               ╲  ╭┄┄┄┄╮
  ┊ ╰───────<        ○        >───OH ┊
  ╰┄┄┄╯      ╲               ╱  ╰┄┄┄┄╯
              ╲             ╱
               ╲           ╱
                ╰─────────╯
```

**La vanilline est le 4-hydroxy-3-méthoxybenzaldéhyde.** Le cercle représente le noyau aromatique. En numérotant 1 le sommet lié au groupe aldéhyde, le groupe méthoxy est en 3 et le groupe hydroxyle en 4. L'extrémité libre de la liaison à droite de l'oxygène du méthoxy représente le carbone du groupe méthyle.

### Q3

#### Solution

Sur la formule de Q2, le cadre en pointillés à gauche du cycle entoure le groupe terminal $-\mathrm{C(=O)H}$, caractéristique des **aldéhydes**. Celui de droite entoure le groupe hydroxyle $-\mathrm{OH}$. Lié directement au cycle aromatique, il caractérise ici la famille des **phénols**.

### Q4

#### Solution

```text
                 bouchon
                    │
          ╭─────────┴─────────╮
         ╱   phase organique   ╲
        │ acétate d'éthyle      │
        │ avec la vanilline     │
        ├───────────────────────┤
        │ phase aqueuse salée   │
         ╲   sucre dissous     ╱
          ╰─────────┬─────────╯
                    │ robinet
```

Les liquides sont non miscibles. L'acétate d'éthyle, de densité $0{,}897$, est moins dense que la solution aqueuse salée, de densité supérieure à 1. **La phase organique surnage et contient l'essentiel de la vanilline**, plus soluble dans l'acétate d'éthyle que dans l'eau salée.

### Q5

#### Solution

Sur la figure 3, les dépôts P1 et P2 présentent une tache à la même hauteur que la tache de vanilline de référence V. Le rapport frontal de ces taches est donc le même. Cette tache est absente pour P3. **La vanilline est détectée dans les produits 1 et 2.**

### 2. Titrage de la vanilline contenue dans le produit 1

### Q6

#### Solution

La solution S a été préparée en présence d'hydroxyde de sodium et son pH initial, voisin de 10 sur la figure 4, est supérieur au $\mathrm{p}K_{\mathrm A}$ du couple, qui vaut $7{,}4$. **La forme basique $\mathrm{A^-}$, l'ion vanillinate, prédomine au début du titrage.**

### Q7

#### Solution

L'ion vanillinate capte un proton apporté par l'ion oxonium de la solution titrante.

$$
\boxed{\mathrm{A^-(aq)}+\mathrm{H_3O^+(aq)}\longrightarrow\mathrm{AH(aq)}+\mathrm{H_2O(l)}}
$$

### Q8

#### Solution

Les deux minima de la courbe de la dérivée du pH donnent $V_{\mathrm{E1}}\simeq 2{,}4\,\mathrm{mL}$ et $V_{\mathrm{E2}}\simeq 12{,}6\,\mathrm{mL}$. Le volume consacré au titrage du vanillinate vaut

$$
\Delta V=V_{\mathrm{E2}}-V_{\mathrm{E1}}.
$$

Il est donc d'environ $10{,}2\,\mathrm{mL}$. D'après les coefficients de l'équation de Q7, la prise d'essai de $50{,}0\,\mathrm{mL}$ contient la quantité de vanillinate suivante, où $C_{\mathrm a}$ désigne la concentration de l'acide.

$$
n_{\mathrm{essai}}=C_{\mathrm a}\Delta V
$$

$$
n_{\mathrm{essai}}\simeq 4{,}18\times10^{-5}\,\mathrm{mol}
$$

Le volume total $V_{\mathrm S}$ de solution S est de $100{,}0\,\mathrm{mL}$. La masse de vanilline de l'échantillon initial est ainsi donnée par

$$
m_{\mathrm{van}}=M n_{\mathrm{essai}}\frac{V_{\mathrm S}}{V_{\mathrm{essai}}}.
$$

$$
m_{\mathrm{van}}\simeq 1{,}27\times10^{-2}\,\mathrm g
$$

Pour une masse d'échantillon $m_{\mathrm{prod}}$ de $0{,}31\,\mathrm g$, la fraction massique vaut

$$
w=\frac{m_{\mathrm{van}}}{m_{\mathrm{prod}}}.
$$

La teneur est d'environ **41 g de vanilline par kilogramme de produit**. Elle dépasse le seuil de $2\,\mathrm{g\cdot kg^{-1}}$ fixé dans l'énoncé. **Le produit peut porter l'appellation « extrait de vanille » selon ce critère.**

## Exercice B — Encre et effaceur

### 1. Encre des stylos plume

### Q1

#### Solution

Le maximum d'absorption se trouve vers 580 nm, dans l'orange selon le cercle chromatique du sujet. **L'encre paraît bleue**, car le bleu est la couleur complémentaire de l'orange.

### Q2

#### Solution

Le facteur de dilution est 20. Pour préparer le volume $V_2$ de solution fille, il faut prélever dans $\mathrm S_1$ le volume suivant.

$$
V_{\text{prélevé}}=\frac{V_2}{20}
$$

Avec $V_2$ de 100 mL, on utilise **une pipette jaugée de 5,0 mL et une fiole jaugée de 100 mL**.

### Q3

#### Solution

La figure 1 donne une absorbance d'environ $0{,}75$ à 580 nm. À cette longueur d'onde, la loi de Beer-Lambert donne

$$
C_2=\frac{A}{\varepsilon\ell}.
$$

Avec $\ell$ de $1{,}0\,\mathrm{cm}$ et le coefficient d'absorption molaire fourni par l'énoncé, on obtient

$$
\boxed{C_2\simeq 1{,}5\times10^{-5}\,\mathrm{mol\cdot L^{-1}}}.
$$

### Q4

#### Solution

La solution $\mathrm S_1$ est 20 fois plus concentrée que $\mathrm S_2$. Toute la quantité de bleu d'aniline de la cartouche est contenue dans le volume $V_1$ de $\mathrm S_1$.

$$
n_{\mathrm{cart}}=20 C_2 V_1
$$

Avec $V_1$ de $0{,}100\,\mathrm L$, on trouve

$$
\boxed{n_{\mathrm{cart}}\simeq 3{,}0\times10^{-5}\,\mathrm{mol}}.
$$

### Q5

#### Solution

La masse de colorant vaut $n_{\mathrm{cart}}M_{\mathrm{bleu}}$ et celle d'encre vaut $\rho_{\mathrm{encre}}V_{\mathrm{cartouche}}$. Le titre massique est leur rapport.

$$
w_{\mathrm{bleu}}=\frac{n_{\mathrm{cart}}M_{\mathrm{bleu}}}{\rho_{\mathrm{encre}}V_{\mathrm{cartouche}}}
$$

Avec une masse de colorant de $0{,}022131\,\mathrm g$ avant arrondi et une masse d'encre de $0{,}66\,\mathrm g$, on obtient

$$
\boxed{w_{\mathrm{bleu}}\simeq 3{,}4\,\%}.
$$

**Cette valeur appartient bien à l'intervalle de 3 à 5 % indiqué dans l'énoncé.**

### 2. Effaceur d'encre

### Q6

#### Solution

Les frontières du diagramme de prédominance sont les $\mathrm{p}K_{\mathrm A}$ des deux couples.

```text
       SO₂,H₂O        HSO₃⁻           SO₃²⁻
   ──────────────┬──────────────┬───────────────→ pH
                1,8            7,0        11,0
```

Le pH de la solution S est supérieur à $7{,}0$. **L'ion sulfite $\mathrm{SO_3^{2-}}$ est l'espèce prédominante.**

### Q7

#### Solution

Le sulfite est oxydé en sulfate en milieu basique.

$$
\mathrm{SO_3^{2-}}+2\,\mathrm{OH^-}\longrightarrow\mathrm{SO_4^{2-}}+\mathrm{H_2O}+2\,\mathrm e^-
$$

Le diiode est réduit en ions iodure.

$$
\mathrm{I_2}+2\,\mathrm e^-\longrightarrow 2\,\mathrm{I^-}
$$

Par addition des demi-équations, les électrons s'éliminent.

$$
\boxed{\mathrm{SO_3^{2-}}+\mathrm{I_2}+2\,\mathrm{OH^-}\longrightarrow\mathrm{SO_4^{2-}}+2\,\mathrm{I^-}+\mathrm{H_2O}}
$$

### Q8

#### Solution

Les coefficients stœchiométriques du sulfite et du diiode valent 1. À l'équivalence, la quantité de diiode versée est donc égale à la quantité de sulfite extraite de l'effaceur.

$$
n_{\mathrm{SO_3^{2-}}}=C_{\mathrm{I_2}}V_{\mathrm E}
$$

Avec $V_{\mathrm E}$ de $8{,}2\times10^{-3}\,\mathrm L$, on obtient

$$
\boxed{n_{\mathrm{SO_3^{2-}}}=8{,}2\times10^{-5}\,\mathrm{mol}}.
$$

### Q9

#### Solution

Pour une mole de colorant, il faut une mole d'ions sulfite. Le quotient des quantités de matière donne le nombre de volumes d'encre d'une cartouche que l'effaceur peut décolorer.

$$
N_{\text{équiv}}=\frac{n_{\mathrm{SO_3^{2-}}}}{n_{\mathrm{cart}}}
$$

$$
N_{\text{équiv}}\simeq 2{,}7
$$

**L'effaceur peut effacer intégralement l'encre de deux cartouches et une partie de la troisième.**

## Exercice C — Des piles historiques

### 1. Étude de la pile Volta

### Q1

#### Solution

Le zinc est le réducteur et s'oxyde en ions zinc.

$$
\mathrm{Zn(s)}\longrightarrow\mathrm{Zn^{2+}(aq)}+2\,\mathrm e^-
$$

Les ions hydrogène sont réduits et forment le dihydrogène observé sous forme de gaz.

$$
2\,\mathrm{H^+(aq)}+2\,\mathrm e^-\longrightarrow\mathrm{H_2(g)}
$$

L'addition des demi-équations donne le bilan.

$$
\boxed{\mathrm{Zn(s)}+2\,\mathrm{H^+(aq)}\longrightarrow\mathrm{Zn^{2+}(aq)}+\mathrm{H_2(g)}}
$$

### Q2

#### Solution

La cathode est le siège de la réduction. Les ions $\mathrm{H^+}$ captent les électrons à la surface de la rondelle de cuivre inerte, où se dégage le dihydrogène. **L'électrode en cuivre est la cathode.**

### Q3

#### Solution

**Le zinc est le pôle négatif, le cuivre le pôle positif.** Dans le circuit extérieur, les électrons vont du zinc au cuivre et le courant conventionnel va du cuivre au zinc. Dans le feutre, les cations se déplacent vers le cuivre et les anions vers le zinc.

```text
    ┌─────────────────┐
    │ Zinc (−)        ├────────┐
    ├─────────────────┤        │ ↓ électrons
    │ Feutre          │        R
    │ ↑ anions        │        │ ↑ courant I
    │ ↓ cations       │        │
    ├─────────────────┤        │
    │ Cuivre (+)      ├────────┘
    └─────────────────┘
```

### Q4

#### Solution

Le voltmètre affiche le potentiel de la borne V diminué de celui de la borne COM.

$$
U=V_{\mathrm{Cu}}-V_{\mathrm{Zn}}
$$

Le cuivre, pôle positif, est à un potentiel supérieur à celui du zinc. **Le signe positif de la mesure $U=0{,}82\,\mathrm V$ est cohérent.**

### Q5

#### Solution

Les points de la figure 4 sont presque alignés sur une droite passant par l'origine. Pour 16 cellules, on lit environ $13{,}6\,\mathrm V$, soit une pente d'environ $0{,}85\,\mathrm V$ par cellule. On propose donc la relation suivante pour $U$ exprimée en volts.

$$
\boxed{U\simeq (0{,}85\,\mathrm V)\,N}
$$

### Q6

#### Solution

Avec $a$ égal à la pente déterminée en Q5, le nombre de cellules est

$$
N\simeq\frac{U}{a}.
$$

Pour 100 V, on trouve environ 120 cellules. **L'ordre de grandeur est de $10^2$ cellules.**

### 2. La pile Daniell

### Q7

#### Solution

Les quantités initiales sont calculées séparément pour les deux réactifs.

$$
n_0(\mathrm{Cu^{2+}})=C V
$$

$$
n_0(\mathrm{Cu^{2+}})=1{,}00\times10^{-2}\,\mathrm{mol}
$$

$$
n_0(\mathrm{Zn})=\frac{m}{M_{\mathrm{Zn}}}
$$

$$
n_0(\mathrm{Zn})\simeq 1{,}5\,\mathrm{mol}
$$

Les coefficients stœchiométriques valent tous deux 1. **Les ions $\mathrm{Cu^{2+}}$, en plus faible quantité, sont limitants.**

### Q8

#### Solution

La réduction d'une mole d'ions $\mathrm{Cu^{2+}}$ consomme deux moles d'électrons. En notant $F$ la charge par mole d'électrons, la charge maximale fournie est

$$
Q_{\max}=2n_0(\mathrm{Cu^{2+}})F.
$$

Avec $F$ de $9{,}65\times10^4\,\mathrm{C\cdot mol^{-1}}$, on obtient

$$
Q_{\max}=1{,}93\times10^3\,\mathrm C.
$$

L'intensité étant supposée constante, la durée maximale se déduit du quotient suivant.

$$
t_{\max}=\frac{Q_{\max}}{I}
$$

Pour $I$ de $0{,}020\,\mathrm A$, on trouve environ $9{,}7\times10^4\,\mathrm s$.

$$
\boxed{t_{\max}\simeq 27\,\mathrm h}
$$

## Bilan

La lunette grossit 45 fois l'angle apparent. Les mesures conduisent à un diamètre de Mars d'environ $6{,}8\times10^3\,\mathrm{km}$ et à une masse de $6{,}44\times10^{23}\,\mathrm{kg}$.

Le produit 1 satisfait au critère de teneur en vanilline. Le titre massique du bleu d'aniline est voisin de 3,4 % et un effaceur traite l'encre de deux cartouches entières. Il faut de l'ordre de cent cellules Volta pour obtenir cent volts et la pile Daniell peut idéalement débiter 20 mA pendant environ 27 h.
