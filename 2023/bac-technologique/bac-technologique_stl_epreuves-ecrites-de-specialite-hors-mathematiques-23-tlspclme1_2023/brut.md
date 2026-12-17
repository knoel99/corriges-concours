# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 23-TLSPCLME1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/555c9b6c663df2ddf32623c95b25ef6d08bd99c6#diff-08af3b04f50e09f7f7985f8f47b69d2df99ab6c639b5bfb93e2b6a0b000d3f7c) |

## Présentation du sujet

Cette épreuve de trois heures de sciences physiques et chimiques en laboratoire est consacrée à la transformation du jus de raisin. Les quatre exercices sont obligatoires et indépendants. Le candidat choisit leur ordre et rend le document réponse de la page 13.

| Exercice | Objet de l’étude | Barème |
|---|---|---:|
| 1 | Dosage de l’acide éthanoïque après distillation | 6 points |
| 2 | Mesure de la concentration en sucre par réfractométrie | 5 points |
| 3 | Mesure et régulation de la température | 5 points |
| 4 | Mesure des ouvertures d’un tamis et comparaison des méthodes | 4 points |

## Exercice 1 — La piqûre acétique

### Q1

#### Solution

Le document 3 présente le pictogramme de corrosion pour les deux réactifs. On porte **des lunettes de protection** contre les projections dans les yeux, **des gants adaptés** pour protéger les mains et **une blouse fermée** pour protéger la peau et les vêtements.

### Q2

#### Solution

On choisit **le montage 2**. Le ballon chauffé est surmonté d’une colonne de Vigreux. Les vapeurs qui la franchissent sont condensées dans le réfrigérant incliné et le distillat est recueilli dans un récipient distinct.

### Q3

#### Solution

L’acide éthanoïque cède un proton à l’ion hydroxyde. Il se forme un ion éthanoate et une molécule d’eau.

$$\boxed{\mathrm{CH_3COOH_{(aq)}}+\mathrm{HO^-_{(aq)}}\longrightarrow\mathrm{CH_3COO^-_{(aq)}}+\mathrm{H_2O_{(l)}}}$$

### Q4

#### Solution

La réaction de titrage s’obtient en additionnant la dissociation de l’acide dans l’eau, de constante $K_A$, et la réaction entre l’ion oxonium et l’ion hydroxyde, de constante $1/K_e$ puisque c’est la réaction inverse de l’autoprotolyse de l’eau.

$$K=\frac{K_A}{K_e}$$

$$K=\frac{10^{-4{,}8}}{1{,}0\times10^{-14}}$$

$$\boxed{K\simeq1{,}6\times10^9}$$

Cette valeur dépasse $10^4$. **La réaction satisfait le critère imposé pour servir de support au titrage.**

### Q5

#### Solution

Sur le document réponse, on trace deux tangentes parallèles à la courbe de part et d’autre du saut de pH, puis leur parallèle équidistante. L’intersection de cette dernière avec la courbe repère le point d’équivalence. On lit l’abscisse de ce point sur l’axe des volumes.

$$\boxed{V_e\simeq16{,}8\,\mathrm{mL}}$$

### Q6

#### Solution

Les coefficients stœchiométriques de l’acide et des ions hydroxyde valent 1. À l’équivalence, la quantité d’acide récupérée dans le distillat et la quantité d’ions hydroxyde versée sont égales. En notant $c_B$ la concentration du titrant, on obtient

$$n_{\text{distillat}}=c_BV_e$$

$$n_{\text{distillat}}=1{,}50\times10^{-1}\times16{,}8\times10^{-3}\,\mathrm{mol}$$

$$\boxed{n_{\text{distillat}}\simeq2{,}52\times10^{-3}\,\mathrm{mol}}$$

### Q7

#### Solution

On rapporte la quantité d’acide dosée au volume $V_{\text{vin}}$ de vin prélevé, soit $20{,}0\,\mathrm{mL}$. Ce calcul donne la concentration correspondant à la fraction d’acide récupérée.

$$C_{\text{dosée}}=\frac{n_{\text{distillat}}}{V_{\text{vin}}}$$

$$\boxed{C_{\text{dosée}}\simeq1{,}26\times10^{-1}\,\mathrm{mol\,L^{-1}}}$$

### Q8

#### Solution

La distillation récupère $80\,\%$ de l’acide éthanoïque initial. La concentration en masse dans le vin s’obtient en ramenant la concentration dosée à la quantité totale et en multipliant par la masse molaire $M$.

$$C_{\text{massique, vin}}=\frac{M\,C_{\text{dosée}}}{0{,}80}$$

$$\boxed{C_{\text{massique, vin}}\simeq9{,}5\,\mathrm{g\,L^{-1}}}$$

Cette valeur dépasse la limite de $0{,}9\,\mathrm{g\,L^{-1}}$ donnée dans le document 1. **Le vin a subi la piqûre acétique selon ce critère.**

## Exercice 2 — Le raisin est-il arrivé à maturité ?

### Q1

#### Solution

La droite d’étalonnage du document 2 vérifie $n=aC_m+b$. La ligne 35 soustrait l’ordonnée à l’origine $b$ à l’indice $n$, puis divise cette différence par le coefficient directeur $a$.

$$\boxed{C_m=\frac{n-b}{a}}$$

L’indice de réfraction est sans unité et $a$ est en $\mathrm{L\,g^{-1}}$. La concentration calculée est donc en $\mathrm{g\,L^{-1}}$.

### Q2

#### Solution

La fonction utilise l’ordonnée à l’origine du document 2 et son incertitude-type.

```python
def b_mes():
    b_th = 1.3334
    u_b = 2e-4
    tirage = np.random.normal()
    return b_th + u_b * tirage
```

### Q3

#### Solution

L’histogramme est centré autour de $224\,\mathrm{g\,L^{-1}}$. Il indique une moyenne de $224{,}2\,\mathrm{g\,L^{-1}}$ et une incertitude-type de $14{,}3\,\mathrm{g\,L^{-1}}$. La quasi-totalité de la distribution est au-dessus du seuil de maturité. Même en retranchant deux incertitudes-types à la moyenne, on obtient

$$\overline{C_m}-2u(\overline{C_m})=195{,}6\,\mathrm{g\,L^{-1}}$$

Cette valeur excède $180\,\mathrm{g\,L^{-1}}$. **Le raisin récolté est à bonne maturité pour le critère considéré.**

### Q4

#### Solution

Le degré alcoolique $D_{\mathrm{alc}}$ est proportionnel à la concentration en masse de sucre selon l’hypothèse de l’énoncé.

$$D_{\mathrm{alc}}=\frac{\overline{C_m}}{17{,}0\,\mathrm{g\,L^{-1}}}\times1{,}00\,\%$$

$$\boxed{D_{\mathrm{alc}}\simeq13{,}2\,\%}$$

**Le degré alcoolique estimé dépasse le minimum de $10{,}5\,\%$ indiqué pour l’AOC Cahors.**

## Exercice 3 — Fermentation du jus de raisin

### Q1

#### Solution

La résistance d’une CTN décroît quand la température augmente. Sur la caractéristique, on lit le minimum à $30\,^\circ\mathrm{C}$ et le maximum à $28\,^\circ\mathrm{C}$.

$$\boxed{R_{\min}\simeq720\,\Omega}$$

$$\boxed{R_{\max}\simeq780\,\Omega}$$

### Q2

#### Solution

La tension aux bornes de la CTN est mesurée sur **l’entrée analogique A0**. La ligne 4 configure cette broche en entrée et le programme la lit avec `analogRead(A0)`.

### Q3

#### Solution

Chaque bit peut prendre deux valeurs. Le nombre d’états est donc

$$N_{\text{états}}=2^{10}$$

Il y a **1 024 valeurs binaires**, correspondant aux entiers de 0 à 1 023.

### Q4

#### Solution

La plage de conversion s’étend de $0$ à $5{,}0\,\mathrm{V}$. D’après la relation du document 4,

$$q=\frac{\Delta U}{2^{10}-1}$$

$$\boxed{q\simeq4{,}9\,\mathrm{mV}}$$

### Q5

#### Solution

On applique la relation du diviseur de tension, avec les résistances en ohms.

$$U_{\mathrm{CTN}}=5\,\mathrm{V}\times\frac{R_{\mathrm{CTN}}}{1\,000\,\Omega+R_{\mathrm{CTN}}}$$

À $28\,^\circ\mathrm{C}$, la résistance vaut environ $780\,\Omega$.

$$U_{\mathrm{CTN}}(28\,^\circ\mathrm{C})\simeq\frac{5\times780}{1\,000+780}\,\mathrm{V}$$

$$\boxed{U_{\mathrm{CTN}}(28\,^\circ\mathrm{C})\simeq2{,}19\,\mathrm{V}}$$

À $30\,^\circ\mathrm{C}$, elle vaut environ $720\,\Omega$.

$$U_{\mathrm{CTN}}(30\,^\circ\mathrm{C})\simeq\frac{5\times720}{1\,000+720}\,\mathrm{V}$$

$$\boxed{U_{\mathrm{CTN}}(30\,^\circ\mathrm{C})\simeq2{,}09\,\mathrm{V}}$$

### Q6

#### Solution

La ligne 14 met la broche 12 à l’état haut et **allume la DEL bleue**. La ligne 15 met la broche 4 à l’état bas et éteint la DEL rouge. La ligne 16 met la broche 8 à l’état bas et éteint la DEL verte. Cette branche s’exécute quand l’état lu est supérieur à 447.

### Q7

#### Solution

L’état 400 est inférieur à 427. Les lignes 21 à 23 mettent la broche 4 seule à l’état haut. **La DEL rouge s’allume**, ce qui signale une température trop élevée.

### Q8

#### Solution

On rapporte la tension au quantum de Q4 sans arrondi intermédiaire.

$$\frac{2{,}09\,\mathrm{V}}{5{,}0\,\mathrm{V}/1\,023}=427{,}614$$

L’arrondi à l’entier le plus proche donne **428**. Une troncature donne **427**, le seuil bas utilisé dans le programme. L’énoncé ne précise pas la convention de conversion en entier.

### Q9

#### Solution

Les trois critères de performance sont **la stabilité**, **la rapidité** et **la précision**. Ils caractérisent respectivement le retour à un régime établi après une perturbation, le temps de réponse et l’écart à la consigne en régime permanent.

### Q10

#### Solution

| Rôle | Grandeur |
|---|---|
| Grandeur réglée | Température du bain thermostaté |
| Grandeur réglante | Puissance de la résistance chauffante |
| Grandeur perturbatrice | Température ambiante |

La puissance de chauffe permet d’agir sur la température du bain. La température ambiante influe sur les échanges thermiques du bain avec le laboratoire.

## Exercice 4 — Un jus de raisin limpide ?

### Q1

#### Solution

On note $D$ la distance de l’œil à la particule et on choisit l’axe de visée passant par un des bords. La taille limite $d$ est le côté opposé à l’angle $\alpha$. Avec l’approximation des petits angles en radians,

$$d=D\tan\alpha$$

$$d\simeq D\alpha$$

À partir de $D=0{,}25\,\mathrm{m}$ et de $\alpha=3{,}0\times10^{-4}\,\mathrm{rad}$, on trouve

$$\boxed{d\simeq75\,\mu\mathrm{m}}$$

### Q2

#### Solution

Sur la photographie d’étalonnage, la zone de $1{,}00\,\mathrm{mm}$ couvre environ 40 petits intervalles de la graduation micrométrique. La longueur $p$ d’un intervalle s’en déduit.

$$p\simeq\frac{1{,}00\,\mathrm{mm}}{40}$$

$$p\simeq25\,\mu\mathrm{m}$$

Sur la photographie du tamis, on reporte la distance entre les bords intérieurs d’une ouverture sur la graduation, dans la direction de la largeur. L’ouverture mesurée couvre environ 5,4 petits intervalles. Puisque les graduations sont identiques, la conversion s’applique même si les deux photographies ont des agrandissements différents.

$$c_1\simeq5{,}4\,p$$

$$\boxed{c_1\simeq135\,\mu\mathrm{m}}$$

### Q3

#### Solution

On additionne les huit largeurs et on divise leur somme par huit.

$$\overline{c_2}=\frac{117+120+122+129+127+119+123+129}{8}\,\mu\mathrm{m}$$

$$\boxed{\overline{c_2}=123{,}25\,\mu\mathrm{m}}$$

### Q4

#### Solution

On divise l’écart-type expérimental donné par la racine du nombre de mesures.

$$u(\overline{c_2})=\frac{\sigma_{n-1}}{\sqrt{n}}$$

$$u(\overline{c_2})=\frac{4{,}62}{\sqrt{8}}\,\mu\mathrm{m}$$

$$\boxed{u(\overline{c_2})\simeq1{,}63\,\mu\mathrm{m}}$$

### Q5

#### Solution

L’incertitude-type de la méthode 2, d’environ $1{,}63\,\mu\mathrm{m}$, est inférieure à celle de la méthode 1, égale à $14\,\mu\mathrm{m}$. **On prend comme référence la moyenne issue de la méthode 2.**

$$\boxed{c_{\text{référence}}=123{,}25\,\mu\mathrm{m}}$$

### Q6

#### Solution

On utilise l’incertitude-type de la méthode 1 au dénominateur, conformément au critère fourni.

$$z=\frac{|c_1-c_{\text{référence}}|}{u(c_1)}$$

$$z\simeq\frac{|135-123{,}25|}{14}$$

$$\boxed{z\simeq0{,}84}$$

Cette valeur est inférieure à 2. **La mesure de la méthode 1 est compatible avec la valeur de référence.**

### Q7

#### Solution

La largeur de référence des ouvertures, voisine de $123\,\mu\mathrm{m}$, dépasse la limite de perception de $75\,\mu\mathrm{m}$. Des particules perceptibles peuvent donc traverser le tamis. **Le tamis choisi est inadapté au critère de limpidité de l’énoncé.**

## Bilan

Le titrage conduit à une concentration en acide éthanoïque supérieure à la limite après correction du rendement de récupération. La réfractométrie et la simulation montrent que le raisin atteint le seuil de maturité et que le degré alcoolique estimé dépasse le minimum indiqué. La CTN traduit l’intervalle de fermentation en une plage de tensions puis de codes. La mesure de référence des ouvertures du tamis dépasse le seuil visuel.
