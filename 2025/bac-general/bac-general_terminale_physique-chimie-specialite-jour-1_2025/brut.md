# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/45053ee6d2b599e3289b6ca5817b44b51e737087#diff-ce2aedb9051483bfb47e962e054e0fad2bb189028a007d794f86481f91655965) |

## Présentation du sujet

L’épreuve dure 3 h 30 et comporte trois exercices. Le premier (9 points) étudie la synthèse du bleu de bromophénol, son identification et son utilisation comme indicateur de fraîcheur du poisson. Le deuxième (6 points) date une roche par la décroissance du rubidium 87 et la formation du strontium 87. Le troisième (5 points) utilise la chute d’une bille dans l’huile pour déterminer la viscosité du liquide.

## Exercice 1 — Un emballage intelligent au rayon poissonnerie

### 1. Synthèse du bleu de bromophénol

### Q1

#### Solution

L’étape 1 correspond à la **transformation des réactifs**, l’étape 2 à la **séparation**, et les étapes 3 et 4 à l’**analyse du produit brut**.

### Q2

#### Solution

Le dépôt c présente une tache haute absente des dépôts a et b. Elle révèle une nouvelle espèce chimique, ce qui établit qu’une transformation a eu lieu. Le dépôt c présente aussi une seconde tache, à la hauteur de celle du dépôt b. Le produit brut contient donc **au moins deux espèces détectées** et **il est impur**.

### Q3

#### Solution

Le spectre du produit brut présente, comme celui du BBP de référence, un maximum d’absorbance vers **590 nm**. Cette bande commune indique que **le produit brut contient du BBP**.

### Q4

#### Solution

On peut mesurer la température de fusion des cristaux à l’aide d’un appareil à capillaire et la comparer à celle du **BBP pur, 273 °C**. Une fusion nette à cette température appuie l’identification. Les impuretés du produit brut peuvent modifier l’intervalle de fusion.

### 2. Identification du produit synthétisé par une mesure de $pK_A$

### Q5

#### Solution

L’équilibre acide-base s’écrit

$$
\mathrm{BH_2(aq)} + \mathrm{H_2O}(\ell) \rightleftharpoons \mathrm{BH^-(aq)} + \mathrm{H_3O^+(aq)}
$$

La constante d’acidité vaut, avec les concentrations à l’équilibre,

$$
\boxed{K_A = \frac{[\mathrm{BH^-}][\mathrm{H_3O^+}]}{c^\circ[\mathrm{BH_2}]}}
$$

### Q6

#### Solution

On isole le rapport qui intervient dans la définition du pH.

$$
\frac{[\mathrm{H_3O^+}]}{c^\circ} = K_A\frac{[\mathrm{BH_2}]}{[\mathrm{BH^-}]}
$$

En prenant l’opposé du logarithme décimal et en utilisant $pK_A=-\log K_A$, on obtient

$$
\boxed{pH = pK_A + \log\!\left(\frac{[\mathrm{BH^-}]}{[\mathrm{BH_2}]}\right)}
$$

### Q7

#### Solution

À l’équivalence, la quantité de réactif titrant versée et la quantité initiale de réactif titré sont **dans les proportions stœchiométriques de la réaction de titrage**. Ici, la quantité d’ions hydroxyde versée est égale à la quantité d’acide introduite.

### Q8

#### Solution

Le volume équivalent est l’abscisse du maximum de la courbe de la dérivée $\mathrm{d}pH/\mathrm{d}V$, là où la courbe de pH monte le plus vite. La figure 1 donne

$$
\boxed{V_E \simeq 14{,}8\ \mathrm{mL}}
$$

### Q9

#### Solution

Soient $n_0$ la quantité d’acide introduite et $c_b$ la concentration en ions hydroxyde de la solution titrante. Comme les coefficients stœchiométriques valent tous deux 1, $n_0=c_bV_E$.

Au voisinage de la demi-équivalence, on néglige dans le bilan la quantité de $\mathrm{BH^-}$ due à la réaction de $\mathrm{BH_2}$ avec l’eau. Les ions hydroxyde versés sont entièrement consommés. Le bilan de la réaction de titrage donne

$$
n(\mathrm{BH^-}) = c_bV
$$

$$
n(\mathrm{BH_2}) = n_0 - c_bV
$$

Pour $V=V_E/2$, les deux quantités de matière valent $n_0/2$. Les espèces étant dans le même volume de solution, on a **$[\mathrm{BH^-}]=[\mathrm{BH_2}]$ à la demi-équivalence**.

### Q10

#### Solution

À la demi-équivalence, le rapport des concentrations vaut 1 et son logarithme est nul. La relation de Q6 donne donc $pH=pK_A$. On lit le pH sur la courbe de titrage à l’abscisse $V_E/2\simeq 7{,}4\ \mathrm{mL}$.

$$
\boxed{pK_{A,\mathrm{exp}} \simeq 3{,}9}
$$

### Q11

#### Solution

L’écart normalisé entre la mesure et la valeur tabulée vaut

$$
z = \frac{|pK_{A,\mathrm{exp}}-pK_{A,\mathrm{ref}}|}{u(pK_A)}
$$

$$
z \simeq \frac{|3{,}9-4{,}1|}{0{,}3}
$$

On obtient environ $0{,}7$, soit un écart inférieur à une incertitude-type. **La mesure est compatible avec la présence de BBP dans le produit purifié.**

### 3. Étude de la couleur de la pastille dans l’emballage intelligent

### Q12

#### Solution

Le spectre de la figure 2 montre un maximum d’absorption vers **435 nm**, dans le violet. La lumière transmise est appauvrie en violet. Le cercle chromatique de la figure 3 indique que la couleur complémentaire est le **jaune**. La solution contenant majoritairement la forme acide est donc jaune.

### Q13

#### Solution

L’acide chlorhydrique est un acide fort. Pour la solution diluée à préparer, la concentration en soluté apporté est égale à celle des ions oxonium.

$$
c_{\mathrm{cible}} = c^\circ 10^{-pH}
$$

$$
c_{\mathrm{cible}} = 1{,}0\times 10^{-2}\ \mathrm{mol\cdot L^{-1}}
$$

La masse volumique de la solution commerciale vaut $d\rho_{\mathrm{eau}}$. La concentration molaire en chlorure d’hydrogène apporté s’obtient à partir du titre massique $t_m$.

$$
c_{\mathrm{com}} = \frac{t_m d\rho_{\mathrm{eau}}}{M}
$$

$$
c_{\mathrm{com}} \simeq 12\ \mathrm{mol\cdot L^{-1}}
$$

La conservation de la quantité de soluté lors de la dilution fixe le volume de solution commerciale à prélever.

$$
V_0 = \frac{c_{\mathrm{cible}} V}{c_{\mathrm{com}}}
$$

$$
V_0 \simeq 0{,}17\ \mathrm{mL}
$$

La plus petite pipette jaugée a un volume de $1{,}0\ \mathrm{mL}$. **Une dilution unique est donc impossible avec le matériel proposé.**

### Q14

#### Solution

La méthanamine porte déjà un groupe méthyle lié à l’azote. « Diméthyl » désigne deux groupes méthyle supplémentaires et « N,N » précise qu’ils sont tous deux liés à l’azote. La formule est $(\mathrm{CH_3})_3\mathrm{N}$. C’est la **molécule B**.

### Q15

#### Solution

La forme acide du BBP cède un proton à la N,N-diméthylméthanamine.

$$
\boxed{\mathrm{BH_2(aq)} + \mathrm{R_3N(aq)} \longrightarrow \mathrm{BH^-(aq)} + \mathrm{R_3NH^+(aq)}}
$$

La formation de $\mathrm{BH^-}$, la forme basique, rend la pastille **bleue**.

### 4. Cinétique d’ordre 1 de la décoloration du BBP en présence d’ion hydroxyde

### Q16

#### Solution

L’ion $\mathrm{BH^-}$ est **amphotère**. Il peut capter un proton pour former $\mathrm{BH_2}$ et joue alors le rôle de base.

$$
\mathrm{BH^-(aq)} + \mathrm{H_3O^+(aq)} \rightleftharpoons \mathrm{BH_2(aq)} + \mathrm{H_2O}(\ell)
$$

Il peut aussi céder un proton pour former $\mathrm{B^{2-}}$ et joue alors le rôle d’acide.

$$
\mathrm{BH^-(aq)} + \mathrm{OH^-(aq)} \longrightarrow \mathrm{B^{2-}(aq)} + \mathrm{H_2O}(\ell)
$$

### Q17

#### Solution

La transformation est totale avec les ions hydroxyde en excès. À l’état final, les ions $\mathrm{BH^-}$ sont consommés. Le temps de demi-réaction est donc l’abscisse à laquelle leur concentration a diminué de moitié. La figure 4 donne une concentration initiale voisine de $5{,}6\ \mu\mathrm{mol\cdot L^{-1}}$. La concentration de $2{,}8\ \mu\mathrm{mol\cdot L^{-1}}$ est atteinte vers

$$
\boxed{t_{1/2} \simeq 7{,}5\times 10^2\ \mathrm{s}}
$$

La pastille est d’abord **jaune**, puis devient **bleue** quand l’amine produite par le poisson transforme la forme acide du BBP en $\mathrm{BH^-}$. Si le milieu devient très basique, elle se **décolore** par consommation de cette forme bleue. Le temps de demi-réaction dans l’essai est d’environ douze minutes et demie, une durée très courte à l’échelle de la dégradation du poisson, qui prend plusieurs jours. **Cette décoloration rapide rend la pastille inadaptée à un signal durable si elle atteint un milieu comparable à celui de l’essai.**

## Exercice 2 — Datation d’une roche

### 1. Le rubidium 87, un isotope radioactif adapté pour dater une roche

### Q1

#### Solution

Des noyaux isotopes ont **le même nombre de protons $Z$ et des nombres de neutrons différents**. Leurs nombres de masse sont donc différents.

### Q2

#### Solution

La flèche va du rubidium 87 au strontium 87. Le nombre de masse se conserve et le numéro atomique augmente d’une unité, ce qui s’accompagne de l’émission d’un électron.

$$
\boxed{{}^{87}_{37}\mathrm{Rb} \longrightarrow {}^{87}_{38}\mathrm{Sr} + {}^{0}_{-1}\mathrm{e}}
$$

Cette écriture simplifiée omet l’antineutrino électronique également émis, qui ne porte aucune charge électrique et ne contient aucun nucléon.

### Q3

#### Solution

C’est une **désintégration $\beta^-$**, avec émission d’un électron. Dans le noyau, un neutron se transforme en proton.

### Q4

#### Solution

Le temps de demi-vie est **la durée au bout de laquelle il reste la moitié des noyaux radioactifs initialement présents** dans un échantillon.

### Q5

#### Solution

Le nombre de noyaux est divisé par deux à chaque demi-vie. Après $n$ demi-vies, il vaut

$$
N_{\mathrm{Rb}}(nt_{1/2}) = \frac{N_{\mathrm{Rb}}(0)}{2^n}
$$

La condition de détection s’écrit

$$
2^n \le \frac{N_{\mathrm{Rb}}(0)}{N_{\min}}
$$

Le rapport vaut $2{,}9\times10^{11}$ et se situe entre $2^{38}$ et $2^{39}$. La quantité restante est suffisante après 38 demi-vies et elle passe sous le seuil avant 39 demi-vies. **Le maximum est de 38 demi-vies entières.**

### Q6

#### Solution

Trente-huit demi-vies correspondent à une durée d’environ $1{,}87\times10^{12}$ ans. L’âge de la roche, de l’ordre de quelques centaines de millions d’années, est très inférieur à cette durée. **Le rubidium 87 restant est donc détectable dans 1 g de cette roche selon le seuil donné, ce qui permet d’employer la méthode de datation proposée.**

### 2. Décroissance radioactive du rubidium 87 dans une roche

### Q7

#### Solution

La dérivée de la fonction proposée est

$$
\frac{\mathrm{d}N_{\mathrm{Rb}}}{\mathrm{d}t} = -\lambda N_{\mathrm{Rb}}(0)\,\mathrm{e}^{-\lambda t}
$$

Le membre de droite vaut $-\lambda N_{\mathrm{Rb}}(t)$. De plus, à $t=0$, l’exponentielle vaut 1. **La fonction vérifie donc l’équation différentielle et la condition initiale.**

### Q8

#### Solution

Par définition de $t_f$, on a

$$
\mathrm{e}^{-\lambda t_f} = \frac{N_{\min}}{N_{\mathrm{Rb}}(0)}
$$

En prenant le logarithme népérien et en isolant $t_f$, on trouve

$$
\boxed{t_f = \frac{1}{\lambda}\ln\!\left(\frac{N_{\mathrm{Rb}}(0)}{N_{\min}}\right)}
$$

### Q9

#### Solution

Avec la constante radioactive exprimée en $\mathrm{a^{-1}}$, le calcul donne

$$
t_f \simeq \frac{\ln(2{,}9\times10^{11})}{1{,}41\times10^{-11}}\ \mathrm{a}
$$

$$
\boxed{t_f \simeq 1{,}87\times10^{12}\ \mathrm{a}}
$$

Cette durée correspond à un peu plus de 38 demi-vies. La durée nécessaire pour atteindre le seuil de détection dépasse largement l’âge de la roche de Meymac, ce qui confirme la réponse à Q6.

### 3. Datation d’une roche du site de Meymac au strontium 87

### Q10

#### Solution

Il se forme un noyau de strontium 87 pour chaque noyau de rubidium 87 disparu. Ainsi

$$
\boxed{N_{\text{Sr formé}}(t) = N_{\mathrm{Rb}}(0)-N_{\mathrm{Rb}}(t)}
$$

### Q11

#### Solution

La loi de décroissance donne

$$
N_{\mathrm{Rb}}(0) = N_{\mathrm{Rb}}(t)\,\mathrm{e}^{\lambda t}
$$

On remplace $N_{\mathrm{Rb}}(0)$ dans le bilan de Q10 et on factorise.

$$
\boxed{N_{\text{Sr formé}}(t) = N_{\mathrm{Rb}}(t)\left(\mathrm{e}^{\lambda t}-1\right)}
$$

### Q12

#### Solution

Le coefficient directeur de la droite d’ajustement vaut $0{,}0042$. Dans l’équation 3, c’est le facteur qui multiplie $x$.

$$
\mathrm{e}^{\lambda t_{\mathrm{roche}}}-1 = 0{,}0042
$$

$$
t_{\mathrm{roche}} = \frac{\ln(1+0{,}0042)}{\lambda}
$$

$$
\boxed{t_{\mathrm{roche}} \simeq 3{,}0\times10^8\ \mathrm{a}}
$$

La roche est âgée d’environ **300 millions d’années**.

## Exercice 3 — Viscosimètre à chute de bille

### Q1

#### Solution

La norme du frottement est le produit de $\alpha$, de $\eta_C$ et de $v$. Une force s’exprime en newtons, $\alpha$ en mètres et $v$ en mètres par seconde. L’unité de la viscosité se déduit du quotient

$$
[\eta_C] = \frac{\mathrm{N}}{\mathrm{m}\cdot(\mathrm{m\cdot s^{-1}})}
$$

La viscosité s’exprime en **$\mathrm{N\cdot m^{-2}\cdot s}$**.

### Q2

#### Solution

La norme $\lVert\vec f\rVert=\alpha\eta_C v$ est proportionnelle à la valeur de la vitesse, car $\alpha$ et $\eta_C$ sont des constantes positives. **Le frottement augmente en valeur quand la vitesse augmente.**

### Q3

#### Solution

Le poids est vertical vers le bas. La poussée d’Archimède et le frottement, opposé au mouvement descendant, sont verticaux vers le haut. Le schéma superpose les deux flèches ascendantes à partir du centre de la bille.

```text
   ↑ poussée d’Archimède
   │
   ↑ frottement
   │
   ● centre de la bille
   │
   │
   │
   │
   │
   ↓ poids, dans le sens de +Oz
```

À la vitesse limite, le mouvement est rectiligne uniforme. L’accélération est nulle, donc la résultante des forces aussi. **La longueur de la flèche du poids est la somme de celles des deux flèches ascendantes.**

### Q4

#### Solution

La projection du bilan des forces sur $Oz$ à la vitesse limite donne

$$
\rho_b V_b g - \rho_h V_b g - \alpha\eta_C v_{\mathrm{lim}} = 0
$$

En remplaçant $V_b$ par $4\pi r^3/3$, on obtient

$$
\boxed{\alpha\eta_C v_{\mathrm{lim}} = \frac{4\pi r^3g(\rho_b-\rho_h)}{3}}
$$

### Q5

#### Solution

On isole la viscosité dans l’expression précédente.

$$
\eta_C = \frac{4\pi r^3g(\rho_b-\rho_h)}{3\alpha v_{\mathrm{lim}}}
$$

Avec $r=0{,}993\times10^{-3}\ \mathrm{m}$ et $v_{\mathrm{lim}}=5{,}37\times10^{-3}\ \mathrm{m\cdot s^{-1}}$, on trouve

$$
\boxed{\eta_C \simeq 0{,}089\ \mathrm{N\cdot m^{-2}\cdot s}}
$$

### Q6

#### Solution

L’écart normalisé s’écrit

$$
z = \frac{|\eta_C-\eta_{\mathrm{ref}}|}{u(\eta_C)}
$$

Avec la valeur de $\eta_C$ conservée avant arrondi, on obtient $z\simeq 1{,}2$. L’écart normalisé est inférieur à 2. **La viscosité mesurée est en accord avec la référence.**

### Q7

#### Solution

Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton projetée sur $Oz$ donne

$$
ma = mg - \rho_h V_b g - \alpha\eta_C v
$$

Après division par $m$, on obtient

$$
\boxed{a = g\left(1-\frac{\rho_h V_b}{m}\right)-\frac{\alpha\eta_C}{m}v}
$$

### Q8

#### Solution

L’accélération projetée est $a=\mathrm{d}v/\mathrm{d}t$. La masse de la bille vaut

$$
m = \frac{4}{3}\rho_b\pi r^3
$$

Dans l’expression de Q7, $\rho_hV_b/m$ se simplifie en $\rho_h/\rho_b$. En regroupant les termes, on obtient

$$
\boxed{\frac{\mathrm{d}v}{\mathrm{d}t}+\frac{3\alpha\eta_C}{4\rho_b\pi r^3}v = g\left(1-\frac{\rho_h}{\rho_b}\right)}
$$

### Q9

#### Solution

En utilisant la viscosité de référence, on obtient

$$
\tau = \frac{4\rho_b\pi r^3}{3\alpha\eta_{\mathrm{ref}}}
$$

$$
\boxed{\tau \simeq 2{,}4\times10^{-3}\ \mathrm{s}}
$$

À $5\tau$, la vitesse vaut une fraction $1-\mathrm{e}^{-5}$ de sa valeur limite, soit environ $99{,}3\ \%$.

Pendant ces $1{,}2\times10^{-2}\ \mathrm{s}$, la distance parcourue est au plus $5\tau v_{\mathrm{lim}}$, soit environ $6{,}5\times10^{-5}\ \mathrm{m}$. Cette distance est négligeable devant les $15\ \mathrm{cm}$ du tube. **La vitesse est pratiquement égale à sa valeur limite sur la quasi-totalité de la chute.**

## Bilan

L’identification du BBP repose sur la comparaison des spectres et la mesure du $pK_A$. Une décoloration en milieu très basique peut effacer le signal de la pastille. La pente de la droite de datation donne un âge d’environ 300 millions d’années pour la roche de Meymac. L’équilibre des forces à la vitesse limite donne une viscosité d’environ $0{,}089\ \mathrm{N\cdot m^{-2}\cdot s}$, en accord avec la référence.
