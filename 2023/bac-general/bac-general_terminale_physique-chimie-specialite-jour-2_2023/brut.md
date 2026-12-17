# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e7da90c01caf2863d4a2cb6295f66fc95724ddfa#diff-7a5535c6978fbc606559180934376b416ecce00cb701611939ccbb115be64636) |

## Présentation du sujet

L’épreuve du 21 mars 2023 (23-PYCJ2ME1) dure 3 h 30 et comporte trois exercices indépendants. La calculatrice est autorisée dans les conditions indiquées sur le sujet.

- L’exercice 1 (9 points) étudie la vitamine C du kiwi par spectroscopie, dosage et suivi cinétique.
- L’exercice 2 (5 points) modélise le saut d’un crapaud pour estimer la hauteur d’une barrière.
- L’exercice 3 (6 points) relie le temps de charge d’un condensateur à la teneur en eau d’un sol argileux.

## Exercice 1 — Étude de la vitamine C contenue dans les kiwis

### 1. Quelques propriétés de l’acide ascorbique

### Q1

#### Solution

La formule semi-développée est la suivante. Les traits verticaux sous les deux carbones du bas relient chacun un groupe hydroxyle à son carbone.

```text
HO-CH2-CH(OH)-CH---O---C(=O)
              |        |
              C   =    C
              |        |
              OH       OH
```

**Le groupe A appartient à la famille des alcools. Le groupe B est un ester cyclique.**

### Q2

#### Solution

Le spectre présente une bande large dans la région de $3\,200$ à $3\,700\,\mathrm{cm^{-1}}$, caractéristique des liaisons O–H, et une absorption vers $2\,920\,\mathrm{cm^{-1}}$, dans le domaine des liaisons C–H. La forte absorption vers $1\,670\,\mathrm{cm^{-1}}$ se situe dans la zone de recouvrement des domaines C=C et C=O du tableau. Le minimum vers $1\,750\,\mathrm{cm^{-1}}$ se situe légèrement au-dessus de la plage tabulée pour C=O. **Les absorptions relevées sont compatibles avec la structure de l’acide ascorbique.**

### Q3

#### Solution

La masse dissoute est $m$ et la masse molaire est $M$.

$$
n_0=\frac{m}{M}
$$

$$
\boxed{n_0\simeq 5{,}7\times10^{-3}\,\mathrm{mol}}
$$

### Q4

#### Solution

**Un acide est faible dans l’eau lorsque sa réaction de transfert d’un proton à l’eau est limitée.** À l’équilibre, une partie de l’acide introduit est encore présente sous sa forme acide.

### Q5

#### Solution

Avec $V_0$ le volume de la solution et en négligeant les ions oxonium issus de l’autoprotolyse de l’eau, l’avancement final $x_f$ est égal à la quantité d’ions oxonium formée.

$$
[\mathrm{H_3O^+}]_f=c^\circ 10^{-\mathrm{pH}}
$$

$$
x_f=V_0c^\circ 10^{-\mathrm{pH}}
$$

$$
x_f\simeq 1{,}3\times10^{-4}\,\mathrm{mol}
$$

L’eau est en excès. L’avancement maximal est donc $x_{\max}=n_0$, soit $5{,}7\times10^{-3}\,\mathrm{mol}$. Environ $2{,}2\,\%$ de l’acide a réagi. **La transformation est limitée et l’acide ascorbique est faible dans l’eau.**

### Q6

#### Solution

La constante d’acidité est sans dimension. Les concentrations dans son expression sont celles à l’équilibre.

$$
K_A=\frac{[\mathrm{C_6H_7O_6^-}]\,[\mathrm{H_3O^+}]}{c^\circ[\mathrm{C_6H_8O_6}]}
$$

Soit $h=[\mathrm{H_3O^+}]$ et $c_0=n_0/V_0$ la concentration initiale en acide. L’ion ascorbate et l’ion oxonium sont formés en quantités égales. Il reste donc une concentration $c_0-h$ d’acide.

$$
K_A=\frac{h^2}{c^\circ(c_0-h)}
$$

Avec $h\simeq 2{,}51\times10^{-3}\,\mathrm{mol\cdot L^{-1}}$ et $c_0\simeq 0{,}114\,\mathrm{mol\cdot L^{-1}}$, on obtient $K_A\simeq 5{,}7\times10^{-5}$.

$$
\mathrm{p}K_A=-\log_{10} K_A
$$

$$
\boxed{\mathrm{p}K_A\simeq 4{,}2}
$$

### 2. Acide ascorbique dans un kiwi jaune

### Q7

#### Solution

Le pH du jus vaut $3{,}5$, ce qui est inférieur au $\mathrm{p}K_A$ du couple, voisin de $4{,}2$. **La forme acide $\mathrm{C_6H_8O_6}$ prédomine.**

### Q8

#### Solution

À l’équivalence, deux moles d’ions thiosulfate ont été versées pour chaque mole de diiode restant à l’issue de l’étape 1.

$$
n_{\mathrm{restant}}(\mathrm{I_2})=\frac{C_2V_2}{2}
$$

$$
\boxed{n_{\mathrm{restant}}(\mathrm{I_2})\simeq 4{,}13\times10^{-4}\,\mathrm{mol}}
$$

### Q9

#### Solution

Le diiode était introduit en quantité $C_1V_1$. Une mole d’acide ascorbique consomme une mole de diiode, d’où, pour le prélèvement de $50{,}0\,\mathrm{mL}$,

$$
n_{\text{prélèvement}}=C_1V_1-\frac{C_2V_2}{2}
$$

$$
n_{\text{prélèvement}}\simeq 1{,}68\times10^{-4}\,\mathrm{mol}
$$

La fiole de volume $V_S=250\,\mathrm{mL}$ contient la totalité de l’acide ascorbique du fruit. Pour remonter du prélèvement de volume $V$ à la fiole, on multiplie la quantité par $V_S/V$.

$$
m_{\mathrm{kiwi}}=M\frac{V_S}{V}\left(C_1V_1-\frac{C_2V_2}{2}\right)
$$

$$
\boxed{m_{\mathrm{kiwi}}\simeq 1{,}5\times10^{2}\,\mathrm{mg}}
$$

On divise l’apport recherché, $m_{\mathrm{jour}}=110\,\mathrm{mg}$, par la masse d’acide ascorbique d’un fruit.

$$
N=\frac{m_{\mathrm{jour}}}{m_{\mathrm{kiwi}}}
$$

Avec la masse calculée avant arrondi, $N\simeq 0{,}75$. **Environ trois quarts de ce kiwi couvrent l’apport, soit un kiwi si l’on compte en fruits entiers.**

### Q10

#### Solution

Le volume de thiosulfate versé à l’équivalence est plus grand pour le kiwi vert. Il restait donc davantage de diiode à titrer. Comme la quantité de diiode introduite était la même, le prélèvement de kiwi vert en a consommé moins. **À même masse de fruit, le kiwi vert étudié contient moins d’acide ascorbique.**

### 3. Oxydation de l’acide ascorbique par le bleu de méthylène

### Q11

#### Solution

L’acide ascorbique s’oxyde.

$$
\mathrm{C_6H_8O_6(aq)}\longrightarrow \mathrm{C_6H_6O_6(aq)}+2\,\mathrm{H^+(aq)}+2\,\mathrm{e^-}
$$

L’ion bleu de méthylène se réduit.

$$
\mathrm{BM^+(aq)}+\mathrm{H^+(aq)}+2\,\mathrm{e^-}\longrightarrow \mathrm{BMH(aq)}
$$

En additionnant les demi-équations et en simplifiant les espèces communes, on obtient

$$
\boxed{\mathrm{C_6H_8O_6(aq)}+\mathrm{BM^+(aq)}\longrightarrow \mathrm{C_6H_6O_6(aq)}+\mathrm{BMH(aq)}+\mathrm{H^+(aq)}}
$$

### Q12

#### Solution

$$
v_{\mathrm{disp}}(t)=-\frac{\mathrm{d}C_{\mathrm{ASC}}}{\mathrm{d}t}
$$

À $28\,^\circ\mathrm C$, la tangente à la courbe en pointillés à l’instant initial passe par une ordonnée proche de $1{,}1\times10^{-4}\,\mathrm{mol\cdot L^{-1}}$ et coupe, une fois prolongée, l’axe des temps vers $22\,\mathrm s$. La vitesse initiale est l’opposé de sa pente.

$$
v_{\mathrm{disp}}(0)\simeq\frac{1{,}1\times10^{-4}\,\mathrm{mol\cdot L^{-1}}}{22\,\mathrm s}
$$

$$
\boxed{v_{\mathrm{disp}}(0)\simeq 5\times10^{-6}\,\mathrm{mol\cdot L^{-1}\cdot s^{-1}}}
$$

### Q13

#### Solution

À concentration initiale identique, la décroissance initiale est plus rapide à $40\,^\circ\mathrm C$ qu’à $28\,^\circ\mathrm C$. **La température est un facteur cinétique.**

À température fixée, la valeur absolue de la pente diminue à mesure que les réactifs sont consommés. **La concentration des réactifs est un facteur cinétique**, comme l’illustre l’évolution de la concentration en acide ascorbique.

## Exercice 2 — Protection des crapauds

### Q1

#### Solution

Dans le référentiel terrestre supposé galiléen, le crapaud est soumis à son seul poids durant la phase aérienne. La deuxième loi de Newton donne

$$
m\vec a_G=m\vec g
$$

Comme l’axe $Oz$ est orienté vers le haut, les projections fournissent

$$
\boxed{a_x=0}
$$

$$
\boxed{a_z=-g}
$$

### Q2

#### Solution

On intègre les composantes de l’accélération avec les conditions initiales $v_x(0)=v_0\cos\alpha$ et $v_z(0)=v_0\sin\alpha$.

$$
\boxed{v_x(t)=v_0\cos\alpha}
$$

$$
\boxed{v_z(t)=v_0\sin\alpha-gt}
$$

### Q3

#### Solution

On intègre les composantes de la vitesse. À la date initiale, $x(0)$ et $z(0)$ sont nuls puisque $G$ est à l’origine.

$$
\boxed{x(t)=v_0\cos\alpha\,t}
$$

$$
\boxed{z(t)=-\frac12 gt^2+v_0\sin\alpha\,t}
$$

### Q4

#### Solution

À l’arrivée, le centre de masse retrouve l’altitude de départ, donc $z(t_{\mathrm{saut}})=0$. On factorise le polynôme qui donne l’altitude.

$$
t_{\mathrm{saut}}\left(v_0\sin\alpha-\frac12 gt_{\mathrm{saut}}\right)=0
$$

La racine nulle correspond au départ. La racine positive donne la durée du saut.

$$
\boxed{t_{\mathrm{saut}}=\frac{2v_0\sin\alpha}{g}}
$$

### Q5

#### Solution

La longueur du saut est l’abscisse de $G$ à la réception.

$$
d=x(t_{\mathrm{saut}})
$$

$$
d=\frac{2v_0^2\sin\alpha\cos\alpha}{g}
$$

La vitesse étant positive pour un saut de portée non nulle, on obtient

$$
\boxed{v_0=\sqrt{\frac{gd}{2\sin\alpha\cos\alpha}}}
$$

### Q6

#### Solution

La longueur maximale annoncée vaut vingt fois la taille moyenne $\ell$ d’un crapaud.

$$
d=20\ell
$$

$$
d=2{,}0\,\mathrm m
$$

À $45^\circ$, le produit $2\sin\alpha\cos\alpha$ vaut 1.

$$
v_0=\sqrt{gd}
$$

$$
\boxed{v_0\simeq 4{,}4\,\mathrm{m\cdot s^{-1}}}
$$

### Q7

#### Solution

Pour un saut vertical, $\sin\alpha=1$. Au sommet, à la date $t_{\mathrm{sommet}}$, la composante verticale de la vitesse s’annule.

$$
t_{\mathrm{sommet}}=\frac{v_0}{g}
$$

En reportant cette date dans l’expression de l’altitude, on trouve

$$
z_{\max}=v_0\frac{v_0}{g}-\frac{g}{2}\left(\frac{v_0}{g}\right)^2
$$

$$
\boxed{z_{\max}=\frac{v_0^2}{2g}}
$$

### Q8

#### Solution

La hauteur minimale dans le modèle est la hauteur maximale du centre de masse lors du saut vertical. La vitesse de départ de Q6 vérifie $v_0^2=gd$.

$$
H_{\mathrm{champion}}=\frac{v_0^2}{2g}
$$

$$
\boxed{H_{\mathrm{champion}}\simeq 1{,}0\,\mathrm m}
$$

### Q9

#### Solution

Pour un saut incliné, le calcul de Q7 s’applique en remplaçant la vitesse de départ verticale par $v_0\sin\alpha$.

$$
z_{\mathrm{sommet}}=\frac{v_0^2\sin^2\alpha}{2g}
$$

À $45^\circ$ et pour la vitesse de Q6, le saut culmine à $0{,}50\,\mathrm m$. **Des barrières de 50 à 60 cm peuvent donc suffire pour des sauts obliques comme celui-ci.**

## Exercice 3 — Modélisation d’un détecteur capacitif d’humidité

### 1. Modélisation de la charge du condensateur

### Q1

#### Solution

Sur la figure 2, la permittivité du sol argileux augmente avec sa teneur en eau. D’après $C=\varepsilon S/d$, pour des armatures de géométrie fixe, **la capacité augmente avec la teneur en eau**.

### Q2

#### Solution

Une fois l’interrupteur fermé, la loi des mailles s’écrit

$$
E=u_R+u_C
$$

En convention récepteur, $u_R=Ri$. Pour le condensateur, la charge $q$ de l’armature où entre le courant s’écrit $q=Cu_C$.

$$
i=\frac{\mathrm{d}q}{\mathrm{d}t}
$$

$$
i=C\frac{\mathrm{d}u_C}{\mathrm{d}t}
$$

Après substitution, on obtient

$$
\boxed{\tau\frac{\mathrm{d}u_C}{\mathrm{d}t}+u_C=E}
$$

$$
\boxed{\tau=RC}
$$

### Q3

#### Solution

Pour la fonction proposée, la dérivée vaut

$$
\frac{\mathrm{d}u_C}{\mathrm{d}t}=\frac{E}{\tau}\,\mathrm{e}^{-t/\tau}
$$

Les deux termes exponentiels se compensent dans le membre de gauche de l’équation.

$$
\tau\frac{\mathrm{d}u_C}{\mathrm{d}t}+u_C=E\bigl[\mathrm{e}^{-t/\tau}+1-\mathrm{e}^{-t/\tau}\bigr]
$$

Le membre de gauche vaut ainsi $E$. À $t=0$, l’exponentielle vaut 1 et la tension calculée est nulle. **La fonction satisfait l’équation et la condition de décharge initiale.**

### Q4

#### Solution

À $t=\tau$, l’exposant vaut $-1$.

$$
u_C(\tau)=E(1-\mathrm{e}^{-1})
$$

$$
\boxed{u_C(\tau)\simeq 0{,}63\,E}
$$

### 2. Modélisation de la mesure de la teneur en eau d’un sol argileux

### Q5

#### Solution

La période d’échantillonnage vaut $1/f_e$, où $f_e=52\,000\,\mathrm{s^{-1}}$. En comptant dix intervalles d’acquisition depuis le début de la charge, il faut viser au moins

$$
\tau_{\min}\simeq\frac{10}{f_e}
$$

$$
\boxed{\tau_{\min}\simeq 1{,}9\times10^{-4}\,\mathrm s}
$$

Ce temps est **de l’ordre de $200\,\mu\mathrm{s}$**.

### Q6

#### Solution

En combinant les expressions du temps caractéristique et de la capacité, on obtient

$$
\tau=R\frac{\varepsilon S}{d}
$$

$$
\varepsilon_{\min}=\frac{\tau_{\min}d}{RS}
$$

Pour $\tau_{\min}\simeq 1{,}92\times10^{-4}\,\mathrm s$, la permittivité minimale est

$$
\boxed{\varepsilon_{\min}\simeq 8{,}7\times10^{-11}\,\mathrm{F\cdot m^{-1}}}
$$

Sur la figure 2, on part de cette valeur sur l’axe vertical, puis on reporte l’intersection avec la courbe sur l’axe horizontal. **La teneur minimale mesurable est d’environ $14\,\%$.**

### Q7

#### Solution

Le programme relève la tension pendant la charge et repère le premier franchissement du seuil qui correspond au temps caractéristique. **Il vise à estimer et à afficher la durée $\tau$ écoulée depuis le début de la charge.**

En Python, il faut indenter la ligne 6 dans la boucle et supprimer le mot `float` devant `tension`. Comme `time.time()` donne un temps en secondes, l’affichage en millisecondes annoncé à la ligne 9 exige de multiplier la différence par $1\,000$.

### Q8

#### Solution

La boucle poursuit les lectures tant que la tension est inférieure à $0{,}63\,E$.

```python
while tension < 0.63 * E:
```

### Q9

#### Solution

Le temps donné par l’affichage est d’environ $0{,}287\,\mathrm{ms}$.

$$
\tau\simeq 2{,}87\times10^{-4}\,\mathrm s
$$

$$
\varepsilon=\frac{\tau d}{RS}
$$

$$
\varepsilon\simeq 1{,}3\times10^{-10}\,\mathrm{F\cdot m^{-1}}
$$

Cette permittivité correspond sur la figure 2 à environ $21\,\%$ d’eau en volume. **La teneur est insuffisante pour la croissance normale décrite dans l’énoncé, car elle est inférieure au seuil de $24\,\%$.**

## Bilan

Le dosage indirect donne environ $150\,\mathrm{mg}$ d’acide ascorbique par kiwi jaune étudié. Le modèle balistique conduit à une hauteur de saut maximale de $1{,}0\,\mathrm m$ pour le saut vertical d’un crapaud champion. L’étalonnage du détecteur donne une teneur minimale mesurable d’environ $14\,\%$ et une teneur d’environ $21\,\%$ pour le sol testé.
