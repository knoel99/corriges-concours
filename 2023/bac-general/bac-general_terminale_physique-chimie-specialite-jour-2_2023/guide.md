# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e7da90c01caf2863d4a2cb6295f66fc95724ddfa#diff-29dc31e5de8990b4ab3e6014621c15e5698dc5b2d659b81aff91da3a6d8a1b0c) |

## Présentation du sujet

Ce sujet du 21 mars 2023 (23-PYCJ2ME1) dure 3 h 30. Il comporte 31 questions réparties en trois exercices indépendants. La calculatrice est autorisée dans les conditions indiquées sur le sujet.

- **Vitamine C des kiwis (9 points).** On identifie des groupes caractéristiques et on étudie l’équilibre acide-base de la vitamine C. On suit ensuite le diiode à travers les deux étapes d’un dosage par excès, puis on exploite des courbes cinétiques.
- **Protection des crapauds (5 points).** On passe du bilan des forces aux équations horaires. Deux conditions distinctes permettent d’obtenir la longueur du saut et sa hauteur maximale.
- **Détecteur capacitif d’humidité (6 points).** On établit l’équation de charge d’un condensateur, puis on associe un temps mesuré à une teneur en eau à l’aide d’une courbe d’étalonnage.

On peut consacrer 1 h 30, 50 min et 1 h aux trois exercices, puis garder dix minutes de relecture. Les questions 3 de l’exercice 1, 1 à 3 de l’exercice 2 et 4 de l’exercice 3 mobilisent des relations directes. Pour les questions ouvertes (exercice 1, Q9 et exercice 3, Q6), commencer par écrire la chaîne des grandeurs à déterminer.

## Exercice 1 — Étude de la vitamine C contenue dans les kiwis

### 1. Quelques propriétés de l’acide ascorbique

En formule topologique, chaque sommet non étiqueté représente un atome de carbone. On rétablit ses hydrogènes en complétant ses quatre liaisons. En solution aqueuse, le pH donne accès à la concentration en ions oxonium, qui renseigne sur l’avancement d’une réaction acide-base.

### Q1

> [!INDICATION]
> Suivre le cycle puis la chaîne latérale. Compter les liaisons de chaque carbone, en comptant deux liaisons pour une double liaison.

> [!INDICATION]
> Pour le groupe B, examiner les deux oxygènes liés au carbone du carbonyle et repérer les atomes qui ferment le cycle.

#### Solution

Le cycle contient, en partant du carbone lié à la chaîne latérale, un groupe CH, un oxygène, un carbone carbonylé et deux carbones liés par une double liaison. Chacun de ces deux derniers carbones porte un groupe OH. La chaîne latérale comprend un groupe CH(OH) et un groupe CH₂OH.

```text
HO-CH2-CH(OH)-CH---O---C(=O)
              |        |
              C   =    C
              |        |
              OH       OH
```

**Le groupe hydroxyle A est porté par un carbone saturé et caractérise la famille des alcools. Le groupe B est un ester cyclique.**

> [!METHODE]
> Pour repérer un ester, suivre la séquence carbone carbonylé, oxygène lié par une liaison simple, puis carbone. Le cycle se ferme ici en passant par cet oxygène.

### Q2

> [!INDICATION]
> Sur un spectre en transmittance, repérer les creux. Comparer leur position et leur largeur aux domaines indiqués dans le tableau du sujet.

#### Solution

La bande large dans la région $3\,200$ à $3\,700\,\mathrm{cm^{-1}}$ indique la présence de liaisons O–H. Une absorption vers $2\,920\,\mathrm{cm^{-1}}$ est compatible avec les liaisons C–H de la molécule. On relève aussi une forte absorption vers $1\,670\,\mathrm{cm^{-1}}$, dans la zone commune aux plages des liaisons C=C et C=O. Un autre minimum, vers $1\,750\,\mathrm{cm^{-1}}$, se situe légèrement au-dessus de la plage C=O du tableau. **Les absorptions relevées sont compatibles avec la structure de l’acide ascorbique.**

> [!METHODE]
> Lire le nombre d’onde d’un minimum sur l’axe horizontal. Lorsque deux domaines se recouvrent, le nombre d’onde à lui seul donne une attribution ambiguë.

### Q3

> [!INDICATION]
> Choisir la relation entre quantité de matière, masse et masse molaire. Vérifier la cohérence des unités de masse.

#### Solution

La fiole reçoit la masse $m=1{,}0\,\mathrm g$ d’acide ascorbique de masse molaire $M=176\,\mathrm{g\cdot mol^{-1}}$.

$$
n_0=\frac{m}{M}
$$

$$
\boxed{n_0\simeq 5{,}7\times10^{-3}\,\mathrm{mol}}
$$

Le volume de la fiole intervient lorsqu’on passe de cette quantité à la concentration apportée.

### Q4

> [!INDICATION]
> Raisonner sur le transfert de proton à l’eau et sur la composition à l’équilibre.

#### Solution

**Un acide faible dans l’eau réagit de façon limitée avec l’eau.** Pour la transformation étudiée, avec l’eau en excès, l’avancement final est inférieur à l’avancement maximal. Une partie de l’acide reste sous sa forme moléculaire à l’équilibre.

### Q5

> [!INDICATION]
> Déduire la concentration en ions oxonium du pH mesuré, puis utiliser le volume de la solution pour obtenir une quantité de matière.

> [!INDICATION]
> Comparer l’avancement déduit de la quantité d’ions oxonium à celui qu’on atteindrait si tout l’acide réagissait.

#### Solution

On note $V_0=50\,\mathrm{mL}$ le volume de la solution. Le pH fournit

$$
[\mathrm{H_3O^+}]_f=c^\circ 10^{-\mathrm{pH}}
$$

$$
[\mathrm{H_3O^+}]_f\simeq 2{,}51\times10^{-3}\,\mathrm{mol\cdot L^{-1}}
$$

L’autoprotolyse de l’eau contribue de façon négligeable à cette concentration. D’après l’équation de réaction, un avancement d’une mole produit une mole d’ions oxonium.

$$
x_f=V_0[\mathrm{H_3O^+}]_f
$$

$$
x_f\simeq 1{,}26\times10^{-4}\,\mathrm{mol}
$$

Si la transformation était totale, l’acide serait le réactif limitant et l’eau resterait en excès. L’avancement maximal serait donc $n_0$.

$$
\frac{x_f}{x_{\max}}\simeq 2{,}2\,\%
$$

**L’acide ascorbique est faible dans l’eau.** Seule une petite fraction de l’acide a cédé un proton.

> [!METHODE]
> Pour comparer le mesuré et le théorique, utiliser deux avancements en moles ou deux concentrations en moles par litre. Pour obtenir $x_f$ en moles, prendre $V_0$ en litres.

### Q6

> [!INDICATION]
> Écrire le quotient de réaction à l’équilibre. Pour rendre chaque concentration sans dimension, la rapporter à $c^\circ$ et prendre l’activité de l’eau liquide égale à 1 dans ce modèle.

> [!INDICATION]
> À partir de la quantité d’ions oxonium trouvée en Q5, déduire les concentrations de l’ion ascorbate formé et de l’acide restant.

#### Solution

La réaction avec l’eau produit un ion ascorbate et un ion oxonium chaque fois qu’une molécule d’acide réagit. L’expression de la constante avec les concentrations à l’équilibre est

$$
K_A=\frac{[\mathrm{C_6H_7O_6^-}]\,[\mathrm{H_3O^+}]}{c^\circ[\mathrm{C_6H_8O_6}]}
$$

On note $h=[\mathrm{H_3O^+}]$, de sorte que la concentration en ion ascorbate est aussi $h$ dans le modèle de Q5. Avant réaction, la concentration apportée vaut

$$
c_0=\frac{n_0}{V_0}
$$

$$
c_0\simeq 0{,}114\,\mathrm{mol\cdot L^{-1}}
$$

Le même bilan de matière donne une concentration d’acide restant égale à $c_0-h$. On en déduit

$$
K_A=\frac{h^2}{c^\circ(c_0-h)}
$$

$$
K_A\simeq 5{,}7\times10^{-5}
$$

On calcule enfin

$$
\mathrm{p}K_A=-\log_{10}K_A
$$

$$
\boxed{\mathrm{p}K_A\simeq 4{,}2}
$$

### 2. Acide ascorbique dans un kiwi jaune

Pour un couple acide-base en solution, la comparaison du pH et du $\mathrm{p}K_A$ permet de trouver la forme prédominante. Le dosage qui suit utilise l’excès d’un réactif et comporte deux bilans stœchiométriques.

### Q7

> [!INDICATION]
> Comparer le pH du jus au $\mathrm{p}K_A$ trouvé. Retrouver le sens de la comparaison à partir du rapport entre la base et l’acide du couple.

#### Solution

La relation de Q6, combinée à la définition du pH, donne

$$
\frac{[\mathrm{C_6H_7O_6^-}]}{[\mathrm{C_6H_8O_6}]}=10^{\mathrm{pH}-\mathrm{p}K_A}
$$

Le pH du jus vaut $3{,}5$. Il est inférieur au $\mathrm{p}K_A$, voisin de $4{,}2$, et le rapport est d’environ $0{,}20$. **La forme acide $\mathrm{C_6H_8O_6}$ est prédominante.** Elle est environ cinq fois plus concentrée que la forme ascorbate.

### Q8

> [!INDICATION]
> Utiliser les coefficients stœchiométriques de la réaction de titrage et la quantité de thiosulfate versée à l’équivalence.

#### Solution

À l’équivalence, la quantité de thiosulfate ajoutée correspond exactement à celle nécessaire pour consommer tout le diiode restant dans l’erlenmeyer. L’équation de titrage donne

$$
C_2V_2=2\,n_{\mathrm{restant}}(\mathrm{I_2})
$$

$$
n_{\mathrm{restant}}(\mathrm{I_2})=\frac{C_2V_2}{2}
$$

Avec $C_2=5{,}00\times10^{-2}\,\mathrm{mol\cdot L^{-1}}$ et $V_2=16{,}5\times10^{-3}\,\mathrm L$, on trouve

$$
\boxed{n_{\mathrm{restant}}(\mathrm{I_2})\simeq 4{,}13\times10^{-4}\,\mathrm{mol}}
$$

### Q9

> [!INDICATION]
> Faire le bilan du diiode dans l’erlenmeyer. Repérer la quantité connue avant l’étape 1, puis celle mesurée à l’étape 2.

> [!INDICATION]
> Remonter du prélèvement à la totalité du jus. La fiole de solution S contient le jus d’un fruit entier et les $50{,}0\,\mathrm{mL}$ prélevés en représentent une fraction.

#### Solution

Au départ, la quantité de diiode apportée est

$$
n_{\mathrm{introduit}}(\mathrm{I_2})=C_1V_1
$$

$$
n_{\mathrm{introduit}}(\mathrm{I_2})=5{,}8\times10^{-4}\,\mathrm{mol}
$$

Le diiode consommé pendant l’étape 1 est la différence entre la quantité introduite et celle qui reste. Chaque mole de diiode consommée correspond à une mole d’acide ascorbique oxydée. Pour le prélèvement,

$$
n_{\text{prélèvement}}=C_1V_1-\frac{C_2V_2}{2}
$$

$$
n_{\text{prélèvement}}\simeq 1{,}68\times10^{-4}\,\mathrm{mol}
$$

La solution est homogène. La quantité dans la fiole de volume $V_S=250\,\mathrm{mL}$ est cinq fois celle du prélèvement de volume $V=50{,}0\,\mathrm{mL}$.

$$
n_{\mathrm{kiwi}}=n_{\text{prélèvement}}\frac{V_S}{V}
$$

$$
n_{\mathrm{kiwi}}\simeq 8{,}38\times10^{-4}\,\mathrm{mol}
$$

$$
m_{\mathrm{kiwi}}=M n_{\mathrm{kiwi}}
$$

$$
\boxed{m_{\mathrm{kiwi}}\simeq 1{,}5\times10^2\,\mathrm{mg}}
$$

En gardant les chiffres intermédiaires, la masse calculée est voisine de $147\,\mathrm{mg}$. On la compare à la masse journalière de référence, $m_{\mathrm{jour}}=110\,\mathrm{mg}$.

$$
N=\frac{m_{\mathrm{jour}}}{m_{\mathrm{kiwi}}}
$$

$$
N\simeq 0{,}75
$$

**Environ trois quarts du kiwi jaune étudié couvrent l’apport demandé. Un fruit entier suffit.**

> [!METHODE]
> Dans un dosage par excès, écrire la soustraction avant le calcul numérique. Les coefficients des deux réactions interviennent à des étapes différentes. Garder les chiffres intermédiaires jusqu’au calcul de la masse dans le fruit.

### Q10

> [!INDICATION]
> Partir du nouveau volume à l’équivalence. Suivre son effet sur le diiode restant, puis sur le diiode consommé.

#### Solution

Le kiwi vert conduit à un volume à l’équivalence plus grand. Avec la même concentration de thiosulfate, cela traduit une plus grande quantité de diiode restant. Puisque le diiode était apporté en même quantité au départ, il s’en est consommé moins en présence du kiwi vert. **Le kiwi vert étudié contient donc moins d’acide ascorbique que le kiwi jaune de même masse.**

### 3. Oxydation de l’acide ascorbique par le bleu de méthylène

Une oxydation libère des électrons et une réduction en consomme. En cinétique, on obtient une vitesse instantanée à partir de la pente de la tangente à une courbe de concentration en fonction du temps.

### Q11

> [!INDICATION]
> Orienter une demi-équation dans le sens de l’oxydation et l’autre dans le sens de la réduction. Équilibrer les atomes puis les charges.

> [!INDICATION]
> Avant de faire la somme, vérifier qu’autant d’électrons sont produits dans une demi-équation que consommés dans l’autre.

#### Solution

L’acide ascorbique est le réducteur. Son oxydation libère deux protons et deux électrons.

$$
\mathrm{C_6H_8O_6(aq)}\longrightarrow \mathrm{C_6H_6O_6(aq)}+2\,\mathrm{H^+(aq)}+2\,\mathrm{e^-}
$$

Le bleu de méthylène est l’oxydant. La formation de BMH demande un proton. Une fois ce proton ajouté, il faut deux électrons pour obtenir la même charge des deux côtés.

$$
\mathrm{BM^+(aq)}+\mathrm{H^+(aq)}+2\,\mathrm{e^-}\longrightarrow \mathrm{BMH(aq)}
$$

À l’addition des deux demi-équations, les électrons se compensent et il reste un proton dans les produits.

$$
\boxed{\mathrm{C_6H_8O_6(aq)}+\mathrm{BM^+(aq)}\longrightarrow \mathrm{C_6H_6O_6(aq)}+\mathrm{BMH(aq)}+\mathrm{H^+(aq)}}
$$

### Q12

> [!INDICATION]
> La vitesse recherchée est instantanée. Quelle droite permet de lire la dérivée à l’instant initial sur la courbe à $28\,^\circ\mathrm C$ ?

> [!INDICATION]
> Prolonger cette tangente et prendre deux points bien espacés dessus. Réfléchir au signe à donner à une vitesse de disparition.

#### Solution

La concentration du réactif décroît au cours du suivi. Sa dérivée est négative et la vitesse de disparition est positive.

$$
v_{\mathrm{disp}}(t)=-\frac{\mathrm{d}C_{\mathrm{ASC}}}{\mathrm{d}t}
$$

Sur la figure 2, on prend la courbe en pointillés marquée par des cercles, correspondant à $28\,^\circ\mathrm C$. À l’origine des temps, la concentration est proche de $1{,}1\times10^{-4}\,\mathrm{mol\cdot L^{-1}}$. On trace la tangente en ce point en suivant la direction du tout début de la courbe. En la prolongeant, on lit une intersection avec l’axe des temps vers $22\,\mathrm s$. Entre ces deux points de la droite, la variation de concentration est d’environ $-1{,}1\times10^{-4}\,\mathrm{mol\cdot L^{-1}}$.

$$
v_{\mathrm{disp}}(0)\simeq -\frac{-1{,}1\times10^{-4}\,\mathrm{mol\cdot L^{-1}}}{22\,\mathrm s}
$$

$$
\boxed{v_{\mathrm{disp}}(0)\simeq 5\times10^{-6}\,\mathrm{mol\cdot L^{-1}\cdot s^{-1}}}
$$

> [!METHODE]
> Choisir deux points éloignés sur la tangente rend le calcul de pente moins sensible aux incertitudes de lecture. On peut prolonger la tangente pour atteindre un axe.

### Q13

> [!INDICATION]
> Comparer les pentes initiales pour isoler l’effet de la température. Puis examiner la variation de pente sur une seule courbe.

#### Solution

Pour les deux essais, la concentration initiale en acide ascorbique est la même. La valeur absolue de la pente initiale est plus grande à $40\,^\circ\mathrm C$ qu’à $28\,^\circ\mathrm C$. **L’élévation de la température accélère la réaction.**

Sur une même courbe, à température fixée, la pente devient moins forte en valeur absolue au fur et à mesure que les réactifs sont consommés. **Leur concentration constitue un second facteur cinétique.**

## Exercice 2 — Protection des crapauds

La deuxième loi de Newton donne l’accélération du centre de masse à partir des forces extérieures. Dans un repère fixe, intégrer une composante de l’accélération donne la composante de vitesse, puis une deuxième intégration donne la coordonnée. Les conditions initiales fixent les constantes à chaque étape.

### Q1

> [!INDICATION]
> Faire le bilan des forces pendant la phase aérienne. Déterminer ensuite le sens du champ de pesanteur par rapport à $Oz$.

#### Solution

On étudie le centre de masse $G$ du crapaud après le départ, dans le référentiel terrestre supposé galiléen. L’action de l’air est négligée et le poids est la seule force. La deuxième loi de Newton s’écrit

$$
m\vec a_G=m\vec g
$$

En divisant par la masse, on obtient une accélération verticale et dirigée vers le bas. Comme $Ox$ est horizontal et $Oz$ est orienté vers le haut,

$$
\boxed{a_x=0}
$$

$$
\boxed{a_z=-g}
$$

### Q2

> [!INDICATION]
> Intégrer les deux composantes de l’accélération. Projeter le vecteur vitesse initiale pour déterminer les constantes d’intégration.

#### Solution

La vitesse initiale forme l’angle $\alpha$ avec l’horizontale. Dans le triangle des projections, la composante horizontale est associée au côté adjacent et la verticale au côté opposé.

$$
v_x(0)=v_0\cos\alpha
$$

$$
v_z(0)=v_0\sin\alpha
$$

La composante horizontale de l’accélération est nulle, donc la vitesse horizontale demeure constante.

$$
\boxed{v_x(t)=v_0\cos\alpha}
$$

La composante verticale de l’accélération est constante et égale à $-g$. En intégrant à partir de la date initiale,

$$
\boxed{v_z(t)=v_0\sin\alpha-gt}
$$

### Q3

> [!INDICATION]
> Prendre des primitives de $v_x$ et $v_z$. Où se trouve $G$ à la date initiale ?

#### Solution

Les composantes de la vitesse sont les dérivées temporelles de $x$ et $z$. On peut intégrer la composante horizontale, qui est constante, puis la composante verticale, affine en $t$. Au départ, $G$ est placé en $O$, donc les deux constantes d’intégration sont nulles.

$$
\boxed{x(t)=v_0\cos\alpha\,t}
$$

$$
\boxed{z(t)=-\frac12 gt^2+v_0\sin\alpha\,t}
$$

> [!METHODE]
> Pour vérifier une équation horaire, regarder sa valeur en zéro et la dériver. On doit retrouver à la fois la position initiale et l’expression de la vitesse.

### Q4

> [!INDICATION]
> À la réception, quelle coordonnée retrouve sa valeur initiale ? Factoriser l’équation obtenue et interpréter ses deux racines.

#### Solution

Sur terrain de niveau dans le modèle, $G$ retrouve son altitude de départ après le saut. La date de réception vérifie donc

$$
z(t_{\mathrm{saut}})=0
$$

En utilisant Q3, on obtient

$$
t_{\mathrm{saut}}\left(v_0\sin\alpha-\frac12 gt_{\mathrm{saut}}\right)=0
$$

Le premier facteur s’annule au départ. À la réception, c’est le deuxième qui est nul, d’où

$$
\boxed{t_{\mathrm{saut}}=\frac{2v_0\sin\alpha}{g}}
$$

### Q5

> [!INDICATION]
> Exprimer la distance horizontale parcourue pendant le temps de vol. Remplacer ce temps par l’expression de Q4 et isoler la vitesse initiale.

#### Solution

Le saut part de l’origine, la composante horizontale de la vitesse est constante et le crapaud se réceptionne à la date $t_{\mathrm{saut}}$. La portée vaut

$$
d=v_0\cos\alpha\,t_{\mathrm{saut}}
$$

En utilisant le résultat de Q4,

$$
d=\frac{2v_0^2\sin\alpha\cos\alpha}{g}
$$

Pour un saut vers l’avant avec $0<\alpha<90^\circ$, le produit des facteurs trigonométriques est positif. La norme de la vitesse s’obtient en prenant la racine positive.

$$
\boxed{v_0=\sqrt{\frac{gd}{2\sin\alpha\cos\alpha}}}
$$

### Q6

> [!INDICATION]
> Déterminer la portée associée à la taille d’un crapaud. Simplifier ensuite le facteur trigonométrique pour l’angle donné.

#### Solution

On utilise $\ell=0{,}10\,\mathrm m$ pour la taille du crapaud.

$$
d=20\ell
$$

$$
d=2{,}0\,\mathrm m
$$

À $45^\circ$, sinus et cosinus valent chacun $\sqrt{2}/2$. Le facteur $2\sin\alpha\cos\alpha$ vaut donc 1.

$$
v_0=\sqrt{gd}
$$

$$
\boxed{v_0\simeq 4{,}4\,\mathrm{m\cdot s^{-1}}}
$$

### Q7

> [!INDICATION]
> Pour un saut vertical, chercher la date à laquelle le crapaud passe de la montée à la descente. Reporter cette date dans l’altitude.

#### Solution

À $90^\circ$, la vitesse initiale est entièrement verticale. La composante $v_z(t)$ passe d’une valeur positive pendant la montée à une valeur négative pendant la descente. Elle s’annule à la date $t_{\mathrm{sommet}}$.

$$
v_0-gt_{\mathrm{sommet}}=0
$$

D’où

$$
t_{\mathrm{sommet}}=\frac{v_0}{g}
$$

On substitue cette date dans $z(t)$ donnée en Q3, avec $\sin\alpha=1$.

$$
z_{\max}=v_0\frac{v_0}{g}-\frac{g}{2}\left(\frac{v_0}{g}\right)^2
$$

$$
\boxed{z_{\max}=\frac{v_0^2}{2g}}
$$

> [!METHODE]
> À un sommet, on annule la dérivée de l’altitude. Pour trouver une date de retour à l’altitude de départ, on utilise l’altitude elle-même.

### Q8

> [!INDICATION]
> Utiliser la vitesse de Q6 dans la hauteur obtenue en Q7. Garder sa valeur avant arrondi, ou reprendre son expression littérale.

#### Solution

La hauteur seuil correspond au point le plus haut de la trajectoire verticale du centre de masse.

$$
H_{\mathrm{champion}}=\frac{v_0^2}{2g}
$$

La relation de Q6 donne $v_0^2=gd$ pour le saut de $2{,}0\,\mathrm m$ à $45^\circ$. Le calcul se simplifie donc en

$$
H_{\mathrm{champion}}=\frac d2
$$

$$
\boxed{H_{\mathrm{champion}}\simeq 1{,}0\,\mathrm m}
$$

Ce seuil s’applique ici à la vitesse des crapauds les plus puissants et à un départ vertical.

### Q9

> [!INDICATION]
> Pour une même vitesse de départ, examiner ce qui arrive à la composante verticale quand l’angle de lancement diminue.

#### Solution

La montée est déterminée par la vitesse initiale verticale. Dans un saut oblique, on remplace donc $v_0$ par $v_0\sin\alpha$ dans le calcul de la hauteur de Q7.

$$
z_{\mathrm{sommet}}=\frac{v_0^2\sin^2\alpha}{2g}
$$

À $45^\circ$, le carré du sinus vaut $1/2$. À la vitesse de départ de Q6, le crapaud culmine alors à $0{,}50\,\mathrm m$ tout en avançant horizontalement. **Une barrière de 50 à 60 cm peut donc suffire pour un saut oblique à cet angle.**

## Exercice 3 — Modélisation d’un détecteur capacitif d’humidité

### 1. Modélisation de la charge du condensateur

La capacité caractérise la charge acquise par un condensateur pour une tension donnée. En convention récepteur, le courant entre par l’armature dont la charge vaut $q=Cu_C$. Dans un circuit série, le même courant traverse la résistance et le condensateur.

### Q1

> [!INDICATION]
> Lire le sens de variation de la permittivité sur la figure 2. Fixer les paramètres géométriques dans l’expression de la capacité.

#### Solution

La figure 2 donne une permittivité $\varepsilon$ croissante avec la teneur en eau. Les armatures ont une surface $S$ et une séparation $d$ constantes.

$$
C=\frac{\varepsilon S}{d}
$$

**La capacité du détecteur augmente quand la teneur en eau du sol augmente.**

### Q2

> [!INDICATION]
> Écrire la loi des mailles après la fermeture de l’interrupteur. Exprimer la tension de la résistance en fonction du courant.

> [!INDICATION]
> Utiliser la relation entre charge et tension du condensateur et dériver pour éliminer le courant.

#### Solution

On ferme l’interrupteur à $t=0$. La loi des mailles et la loi d’Ohm donnent successivement

$$
E=u_R+u_C
$$

$$
u_R=Ri
$$

Pour une capacité constante au cours de la charge, on a

$$
q=Cu_C
$$

$$
i=C\frac{\mathrm{d}u_C}{\mathrm{d}t}
$$

En remplaçant $i$ dans la loi des mailles, on obtient

$$
RC\frac{\mathrm{d}u_C}{\mathrm{d}t}+u_C=E
$$

On reconnaît l’équation demandée et on identifie le coefficient de la dérivée.

$$
\boxed{\tau=RC}
$$

> [!METHODE]
> Le produit $RC$ est un temps. On peut le vérifier avec $\Omega$ en volts par ampère et le farad en coulombs par volt.

### Q3

> [!INDICATION]
> Dériver la fonction proposée, puis la substituer avec sa dérivée dans l’équation. Vérifier séparément sa valeur à $t=0$.

#### Solution

On vérifie l’équation pour la fonction donnée

$$
u_C(t)=E(1-\mathrm{e}^{-t/\tau})
$$

La dérivée de l’exponentielle fournit un facteur $-1/\tau$. Le signe moins déjà présent dans $u_C$ rend la dérivée positive.

$$
\frac{\mathrm{d}u_C}{\mathrm{d}t}=\frac{E}{\tau}\,\mathrm{e}^{-t/\tau}
$$

On réunit les deux termes dans le membre de gauche.

$$
\tau\frac{\mathrm{d}u_C}{\mathrm{d}t}+u_C=E\bigl[\mathrm{e}^{-t/\tau}+1-\mathrm{e}^{-t/\tau}\bigr]
$$

Les exponentielles se simplifient et le membre vaut $E$. À la date initiale, $\mathrm{e}^0=1$ et on obtient

$$
u_C(0)=0
$$

**La fonction est donc solution et respecte la condition de condensateur initialement déchargé.**

### Q4

> [!INDICATION]
> Évaluer le rapport $t/\tau$ à la date demandée, puis calculer le facteur qui multiplie $E$.

#### Solution

À $t=\tau$, l’exposant prend la valeur $-1$.

$$
u_C(\tau)=E(1-\mathrm{e}^{-1})
$$

Le facteur $1-\mathrm{e}^{-1}$ vaut environ $0{,}632$.

$$
\boxed{u_C(\tau)\simeq 0{,}63\,E}
$$

Le seuil de $63\,\%$ de la tension finale sert de repère pour mesurer le temps caractéristique pendant la charge.

### 2. Modélisation de la mesure de la teneur en eau d’un sol argileux

Une fréquence d’échantillonnage correspond à un nombre d’acquisitions par seconde. La courbe d’étalonnage permet de convertir la permittivité en teneur en eau. Pour la lire dans ce sens, on part de l’ordonnée et on cherche l’abscisse correspondante.

### Q5

> [!INDICATION]
> Calculer le temps entre deux valeurs successives, puis l’ordre de grandeur du temps nécessaire pour disposer de dix valeurs.

#### Solution

Le microcontrôleur prend $f_e=52\,000$ mesures par seconde. La durée entre deux acquisitions est

$$
\Delta t=\frac{1}{f_e}
$$

$$
\Delta t\simeq 19{,}2\,\mu\mathrm{s}
$$

Pour disposer de dix mesures, on dimensionne le dispositif en prévoyant dix intervalles d’acquisition au cours de la durée $\tau$.

$$
\tau_{\min}\simeq 10\Delta t
$$

$$
\boxed{\tau_{\min}\simeq 1{,}9\times10^{-4}\,\mathrm s}
$$

Le temps caractéristique minimal doit donc être de l’ordre de **$200\,\mu\mathrm{s}$**.

### Q6

> [!INDICATION]
> Relier le temps caractéristique à la capacité, puis à la permittivité. Vérifier le sens dans lequel le temps varie quand la teneur en eau augmente.

> [!INDICATION]
> Reporter la permittivité correspondant au seuil sur l’axe vertical de la courbe d’étalonnage. Vérifier le facteur d’échelle indiqué sur cet axe.

#### Solution

La résistance et les dimensions des armatures sont fixées. En remplaçant la capacité dans l’expression de $\tau$ obtenue en Q2, on trouve

$$
\tau=R\frac{\varepsilon S}{d}
$$

Ainsi, quand le sol est plus humide, sa permittivité augmente et le temps caractéristique augmente aussi. La contrainte sur $\tau$ se traduit par une permittivité minimale

$$
\varepsilon_{\min}=\frac{\tau_{\min}d}{RS}
$$

On utilise $\tau_{\min}\simeq 1{,}92\times10^{-4}\,\mathrm s$, avec $d=1{,}0\times10^{-2}\,\mathrm m$. La résistance vaut $2{,}2\times10^5\,\Omega$ et la surface $1{,}0\times10^{-1}\,\mathrm{m^2}$.

$$
\varepsilon_{\min}\simeq 8{,}7\times10^{-11}\,\mathrm{F\cdot m^{-1}}
$$

Sur la figure 2, l’unité de l’axe vertical est $10^{-10}\,\mathrm{F\cdot m^{-1}}$. On place donc l’ordonnée $0{,}87$ entre les graduations $0{,}8$ et $0{,}9$. On trace une horizontale jusqu’à la courbe, puis on descend jusqu’à l’axe horizontal. **La plus petite teneur en eau mesurable est d’environ $14\,\%$.**

> [!PIEGE]
> Avant de placer une permittivité sur le graphique, exprimer sa valeur dans l’unité de l’axe. Ici, une ordonnée de 1 représente $10^{-10}\,\mathrm{F\cdot m^{-1}}$.

### Q7

> [!INDICATION]
> Repérer où sont pris les deux instants et quelle grandeur est affichée à la dernière ligne.

#### Solution

Le programme prend l’instant initial $t_i$, puis la boucle effectue des mesures de la tension du condensateur. Dès qu’une mesure atteint ou dépasse le seuil correspondant au temps caractéristique, la boucle se termine et le programme relève $t_f$. **L’objectif est d’estimer $\tau$ par la différence $t_f-t_i$ et d’afficher ce temps.** Cette durée peut ensuite servir à calculer la teneur en eau.

En Python, l’instruction de la ligne 6 doit être indentée dans la boucle et commencer par `tension =`, sans le mot `float`. Les appels à `time.time()` donnent des temps en secondes. Pour afficher la durée en millisecondes comme l’annonce la ligne 9, il faut donc afficher `1000 * (t_f - t_i)`.

### Q8

> [!INDICATION]
> Reprendre le seuil obtenu en Q4. Dans une boucle `while`, la condition doit être vraie pendant que les acquisitions se poursuivent.

#### Solution

Le condensateur est en train de se charger et sa tension croît. La boucle continue tant que la tension mesurée est strictement inférieure à $0{,}63\,E$. La ligne 5 complétée est

```python
while tension < 0.63 * E:
```

### Q9

> [!INDICATION]
> Convertir le temps affiché en secondes et reprendre la relation entre temps caractéristique et permittivité.

> [!INDICATION]
> Utiliser la courbe d’étalonnage après le calcul, puis placer la teneur lue par rapport à l’intervalle indiqué pour la croissance.

#### Solution

L’énoncé donne le résultat en millisecondes. En secondes, il vaut environ

$$
\tau\simeq 2{,}87\times10^{-4}\,\mathrm s
$$

Le temps dépasse le seuil d’acquisition de Q5. On peut déterminer la permittivité du sol étudié avec

$$
\varepsilon=\frac{\tau d}{RS}
$$

$$
\varepsilon\simeq 1{,}3\times10^{-10}\,\mathrm{F\cdot m^{-1}}
$$

On lit l’abscisse sur la figure 2 à l’ordonnée $1{,}3$, dans l’unité de l’axe. La teneur en eau du sol vaut environ $21\,\%$. Cette valeur est en dessous des $24\,\%$ requis au minimum. **Le sol ne contient donc pas assez d’eau pour la croissance normale définie dans le sujet.**

## Bilan

- **Dosage par excès.** En Q8 et Q9 de l’exercice 1, les coefficients de titrage donnent le réactif restant. Le bilan de matière donne la quantité consommée. Le rapport entre les volumes ramène le prélèvement à la préparation entière.
- **Deux usages d’une courbe.** La pente locale donne une vitesse de disparition (exercice 1, Q12). La correspondance entre une ordonnée et une abscisse donne une teneur en eau (exercice 3, Q6 et Q9). Dans chaque cas, les graduations déterminent la précision du résultat.
- **Équations horaires.** Revoir la projection des vecteurs et l’utilisation des conditions initiales. Pour transposer l’exercice 2, écrire l’altitude de réception avant de déterminer la durée du vol, puis utiliser la vitesse verticale pour repérer le sommet.
- **Charge d’un condensateur.** Revoir la loi des mailles, la relation charge-tension et la dérivation d’une exponentielle. Le seuil à $63\,\%$ donne un repère temporel qui se combine avec la fréquence d’échantillonnage et l’étalonnage du capteur.
