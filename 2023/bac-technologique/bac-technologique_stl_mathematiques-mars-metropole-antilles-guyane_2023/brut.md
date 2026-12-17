# Bac technologique STL — Mathématiques (mars) — Métropole — Antilles-Guyane 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70f8a4edaf8bb020907689ca1df833852002238e#diff-dec49f980f0efbd0ee51d76da8912f98cc7667a187be439271e2c9a7fff8da84) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-Chimie et Mathématiques » du baccalauréat technologique STL, session 2023 (épreuve du lundi 20 mars 2023, Métropole–Antilles-Guyane, code 23-TLPCMAME1). Durée 3 heures, calculatrice avec mode examen autorisée, un document réponse de trois schémas (DR1, DR2, DR3) à rendre avec la copie. L'épreuve est notée sur 20 : physique-chimie pour 14 points, mathématiques pour 6 points.

Quatre exercices, trente-quatre questions :

- **Exercice 1 (5 points, physique-chimie et mathématiques)** : étude de la vidéo du mouvement d'une voiture miniature en roue libre. Lecture graphique, modélisation par une fonction polynôme du second degré, dérivation, vitesse et accélération, deuxième loi de Newton, travail d'une force constante et théorème de l'énergie cinétique.
- **Exercice 2 (5 points, physique-chimie)** : production de dihydrogène par électrolyse de l'eau. Récepteur électrique et conversion d'énergie, équations de réaction aux électrodes, lecture de la caractéristique tension-intensité, puissance, énergie et rendement.
- **Exercice 3 (4 points, mathématiques)** : quatre questions indépendantes — calcul d'image, dérivation d'un produit, propriétés de la fonction ln, équation différentielle $y' = 3y - 12$.
- **Exercice 4 (6 points, physique-chimie)** : vérification de la présence d'un conservateur (benzoate de sodium) dans une boisson gazeuse. Groupe caractéristique, diagramme de prédominance, réaction acide-base, extraction liquide-liquide et rendement.

Les questions sont directes et proches du cours ; les applications numériques demandent des chiffres significatifs cohérents avec les données.

## Exercice 1 — Mouvement d'une voiture miniature (5 points)

### Q1
#### Solution
Sur la figure 1, la position $x$ du centre de masse augmente jusqu'à $t = 0{,}5$ s. Pour des intervalles de temps égaux de $0{,}1$ s, les écarts entre les positions successives diminuent. À partir de $0{,}5$ s, les points sont alignés horizontalement vers $0{,}18$ m.

La vitesse, qui correspond à la pente de la courbe $x(t)$, est donc **décroissante jusqu'à l'arrêt**, puis **nulle**. Le mouvement est rectiligne décéléré sous l'effet des frottements.

### Q2
#### Solution
La vitesse moyenne entre $t_0 = 0$ et $t = 0{,}1$ s est le rapport de la distance parcourue par la durée du parcours :

$$v_{moy} = \frac{x(0{,}1) - x(0)}{0{,}1 - 0}$$

Sur la figure 1, on lit $x(0) = 0$ m et $x(0{,}1) \approx 0{,}06$ m, d'où :

$$\boxed{v_{moy} \approx \frac{0{,}06}{0{,}1} = 0{,}6\ \text{m·s}^{-1}}$$

### Q3
#### Solution
La fonction $x$ est un polynôme, dérivable sur $\mathbb{R}$. Avec $x(t) = -0{,}58\,t^2 + 0{,}65\,t$ :

$$\boxed{x'(t) = -1{,}16\,t + 0{,}65}$$

### Q4
#### Solution
$$\boxed{x'(0) = -1{,}16 \times 0 + 0{,}65 = 0{,}65\ \text{m·s}^{-1}}$$

### Q5
#### Solution
$x'(t)$ est la vitesse instantanée $v(t)$ de la voiture à l'instant $t$ (dérivée de la position par rapport au temps). Donc :

$$\boxed{x'(0) = v_0 = 0{,}65\ \text{m·s}^{-1}\ \text{est la vitesse initiale de la voiture}}$$

### Q6
#### Solution
L'accélération est la dérivée de la vitesse : $a(t) = x''(t)$. Or $x'(t) = -1{,}16\,t + 0{,}65$ est une fonction affine, de dérivée constante :

$$\boxed{a = x''(t) = -1{,}16\ \text{m·s}^{-2} \approx -1{,}2\ \text{m·s}^{-2}}$$

L'accélération est constante et **négative** : son sens est opposé au sens du mouvement (l'axe $(Ox)$ étant orienté dans le sens du mouvement). La vitesse diminue donc au cours du temps : c'est la traduction du freinage de la voiture par les forces de frottement.

### Q7
#### Solution
Système : voiture, assimilée à son centre de masse $G$, de masse $m = 0{,}040$ kg. Référentiel du sol (galiléen). Bilan des forces :

- le poids $\overrightarrow{P}$, vertical, vers le bas, appliqué en $G$, de valeur $P = mg$ ;
- la réaction normale $\overrightarrow{R}$ du support, verticale, vers le haut, appliquée en $G$ (le contact est modélisé au centre de masse, sans souci d'échelle) ;
- l'ensemble des forces de frottement $\overrightarrow{F}$, horizontal, opposé au sens du mouvement (dirigé selon les $x$ décroissants), appliqué en $G$.

Schéma (le mouvement est vers la droite, axe $(Ox)$ horizontal) :

```text
                         sens du mouvement (axe x) →
                 R (réaction normale)
                 ↑
                 │
        F ←──────G
                 │
                 ↓
                 P (poids)
```

Le mouvement étant rectiligne horizontal, $\overrightarrow{P}$ et $\overrightarrow{R}$ se compensent : $R = mg = 0{,}040 \times 9{,}8 \approx 0{,}39$ N.

### Q8
#### Solution
Dans le référentiel du sol (galiléen), la deuxième loi de Newton appliquée au système de masse $m$ constante s'écrit :

$$\overrightarrow{P} + \overrightarrow{R} + \overrightarrow{F} = m\,\overrightarrow{a}$$

Sur l'axe horizontal $(Ox)$ orienté dans le sens du mouvement, le poids et la réaction normale ont une composante nulle. La force de frottement est dirigée vers les $x$ décroissants. Sa composante vaut donc $-F$, où $F$ est son intensité positive.

La projection de la deuxième loi de Newton donne, avec l'accélération algébrique $a$ de la question 6,

$$-F = m \times a$$

d'où

$$\boxed{F = -m \times a}$$

### Q9
#### Solution
Avec $m = 0{,}040$ kg et $a = -1{,}16$ m·s⁻² :

$$F = -0{,}040 \times (-1{,}16) = 4{,}64 \times 10^{-2}\ \text{N}$$

$$\boxed{F \approx 4{,}6 \times 10^{-2}\ \text{N}}$$

La force de frottement, dirigée selon les $x$ décroissants, a une intensité $4{,}6 \times 10^{-2}$ N.

### Q10
#### Solution
Le travail de la force constante $\overrightarrow{F}$ entre le point de départ $O$ et le point d'arrêt $A$ s'écrit $W(\overrightarrow{F}) = \overrightarrow{F} \cdot \overrightarrow{OA}$.

La voiture parcourt la distance $d$ de $O$ à $A$ dans le sens de l'axe $(Ox)$. La force de frottement est opposée au déplacement. L'angle entre les deux vecteurs vaut $180^\circ$ et son cosinus vaut $-1$.

$$W(\overrightarrow{F}) = F \times d \times \cos(180^\circ)$$

$$\boxed{W(\overrightarrow{F}) = -F \times d}$$

Le travail des frottements est négatif (travail résistant), car la force s'oppose au mouvement.

### Q11
#### Solution
Entre $t_0 = 0$ et $t_f = 0{,}5$ s (vitesse considérée nulle), le théorème de l'énergie cinétique donne :

$$\Delta E_c = E_c(t_f) - E_c(t_0) = W(\overrightarrow{F})$$

Énergie cinétique initiale, avec $v_0 = x'(0) = 0{,}65$ m·s⁻¹ :

$$E_c(t_0) = \frac{1}{2}\,m\,v_0^2 = \frac{1}{2} \times 0{,}040 \times 0{,}65^2$$

$$E_c(t_0) = 8{,}45 \times 10^{-3}\ \text{J}$$

Énergie cinétique finale nulle ($v(t_f) = 0$) :

$$E_c(t_f) = 0\ \text{J}$$

D'où $\Delta E_c = 0 - 8{,}45 \times 10^{-3} = -8{,}45 \times 10^{-3}$ J. En égalant avec $W(\overrightarrow{F}) = -F \times d$ :

$$-F \times d = -8{,}45 \times 10^{-3}$$

$$d \approx \frac{8{,}45 \times 10^{-3}}{4{,}6 \times 10^{-2}}\ \text{m}$$

$$\boxed{d \approx 0{,}18\ \text{m}}$$

**Confrontation avec la figure 1**

Sur la figure 1, la position passe de $0$ à un palier vers $0{,}18$ m à partir de $0{,}5$ s. La distance calculée est donc en accord avec la lecture graphique.

Le modèle donne bien $x(0{,}5) = -0{,}58 \times 0{,}5^2 + 0{,}65 \times 0{,}5 = 0{,}18$ m. Sa dérivée vaut encore $0{,}07$ m·s⁻¹ à cet instant. La vitesse finale nulle est l'approximation demandée par l'énoncé.

## Exercice 2 — Électrolyse de l'eau (5 points)

### Q1
#### Solution
L'électrolyseur est un dipôle qui **reçoit** de l'énergie électrique. Ici, le courant entre par la borne de potentiel le plus élevé. En convention récepteur, les flèches de tension $U$ et de courant $I$ sont de sens opposés.

Il ne fournit pas d'énergie au circuit, il en consomme : c'est un **récepteur électrique**, qui convertit une partie de l'énergie électrique reçue en énergie chimique (elle est stockée dans les produits formés, le dihydrogène et le dioxygène), le reste étant dissipé sous forme d'énergie thermique notamment par effet Joule.

Schéma de la conversion énergétique :

```text
                      ┌──────────────────┐
Énergie électrique    │   Électrolyseur  │ → Énergie chimique stockée
reçue (U, I) ────────►│   (récepteur)    │   (formation de H₂ et O₂)
                      └──────────────────┘ → Énergie thermique dissipée
                                              (effet Joule, pertes)
```

### Q2
#### Solution
Sur le DR1, le **courant** sort de la borne positive du générateur et revient à sa borne négative. Dans les fils métalliques, les **électrons** circulent en sens inverse.

```text
                     Fil de gauche                Fil de droite
Courant I       électrode 1 → A → borne −     borne + → électrode 2
Électrons       borne − → A → électrode 1     électrode 2 → borne +
```

Les électrodes 1 et 2 se trouvent respectivement sous les tubes 1 et 2. La lettre A désigne l'ampèremètre. Dans la solution, les ions assurent le passage du courant de droite à gauche. On n'y trace pas de flèche d'électrons.

### Q3
#### Solution
L'électrode reliée à la borne négative du générateur reçoit des électrons ; le dégagement gazeux observé dans le tube 1 est le dihydrogène, produit par la réduction des ions hydrogène du couple $\mathrm{H^+}/\mathrm{H_2}$. L'équation de la réaction est :

$$\boxed{2\,\mathrm{H^+}(aq) + 2\,e^- \longrightarrow \mathrm{H_2}(g)}$$

### Q4
#### Solution
Cette électrode, reliée à la borne négative du générateur, est le siège d'une **réduction** (gain d'électrons, établi à la question précédente). Par définition, l'électrode où se produit la réduction lors d'une électrolyse est la **cathode**. L'électrode reliée à la borne négative est donc la **cathode** du dispositif.

### Q5
#### Solution
L'électrolyse de l'eau acidifiée décompose l'eau en dihydrogène et dioxygène. Les deux demi-équations (réduction à la cathode : $2\,\mathrm{H^+} + 2\,e^- \to \mathrm{H_2}$ ; oxydation à l'anode : $2\,\mathrm{H_2O} \to \mathrm{O_2} + 4\,\mathrm{H^+} + 4\,e^-$) se combinent en multipliant la première par 2, les électrons se compensant. L'équation globale de la réaction est :

$$\boxed{2\,\mathrm{H_2O}(l) \longrightarrow 2\,\mathrm{H_2}(g) + \mathrm{O_2}(g)}$$

### Q6
#### Solution
Sur la caractéristique tension-intensité, le point d'abscisse $I = 500$ mA se situe à mi-hauteur entre les graduations 6 V et 7 V. On lit donc

$$\boxed{U \approx 6{,}5\ \text{V}}$$

### Q7
#### Solution
La puissance électrique reçue par l'électrolyseur est $P = U \times I$. On utilise $U \approx 6{,}5$ V et $I = 500\ \text{mA} = 0{,}500\ \text{A}$.

$$\boxed{P \approx 6{,}5 \times 0{,}500 = 3{,}25\ \text{W}}$$

### Q8
#### Solution
Pendant $\Delta t = 2\ \text{min} = 120\ \text{s}$, la puissance est constante. L'énergie électrique reçue vaut donc

$$E = P \times \Delta t \approx 3{,}25 \times 120\ \text{J}$$

$$\boxed{E \approx 390\ \text{J} \approx 400\ \text{J}}$$

### Q9
#### Solution
**Énergie chimique emmagasinée** : la donnée indique 11 J pour 1,0 mL de dihydrogène formé. Pour 20 mL formés :

$$E_{\text{chim}} = 20 \times 11 = 220\ \text{J}$$

**Rendement** de l'électrolyseur, rapport de l'énergie utile (chimique) à l'énergie électrique reçue :

$$\eta = \frac{E_{\text{chim}}}{E_{\text{élec}}} \approx \frac{220}{390}$$

$$\boxed{\eta \approx 56\ \%}$$

**Commentaire** : le rendement de cet électrolyseur de laboratoire (≈ 56 %) est nettement inférieur à celui des électrolyses industrielles de l'eau (75 à 90 %). Les pertes par effet Joule dans l'électrolyte et les électrodes peuvent contribuer à l'écart.

## Exercice 3 — Mathématiques (4 points)

Les quatre questions sont indépendantes.

### Q1
#### Solution
Pour $x = 0$ :

$$f(0) = (3 \times 0 + 5)\,e^{0}$$

$$f(0) = 5 \times 1 = 5$$

$$\boxed{f(0) = 5\ \text{est bien un nombre entier}}$$

### Q2
#### Solution
Sur $[0\,;+\infty[$, $f$ est le produit de deux fonctions. Le premier facteur est la fonction affine $u(x) = x - 5$ (dérivable, de dérivée $u'(x) = 1$).

L'autre facteur est la fonction $v(x) = e^{3x}$ (dérivable, de dérivée $v'(x) = 3\,e^{3x}$). D'après la règle de dérivation d'un produit $(uv)' = u'v + uv'$ :

$$f'(x) = 1 \times e^{3x} + (x - 5) \times 3\,e^{3x}$$

$$f'(x) = \left(1 + 3x - 15\right)e^{3x}$$

$$\boxed{f'(x) = (3x - 14)\,e^{3x}}$$

pour tout $x$ de l'intervalle $[0\,;+\infty[$.

### Q3
#### Solution
On décompose 25 et 8 en facteurs premiers. Pour $u,v>0$ et $n$ entier, on utilise $\ln(u/v) = \ln(u) - \ln(v)$ et $\ln(u^n) = n\,\ln(u)$.

$$A = \ln\left(\frac{25}{8}\right) = \ln(25) - \ln(8)$$

$$\ln(25) = \ln(5^2) = 2\,\ln(5)$$

$$\ln(8) = \ln(2^3) = 3\,\ln(2)$$

En reportant :

$$\boxed{A = -3\,\ln(2) + 2\,\ln(5)}$$

($a = -3$ et $b = 2$.)

### Q4
#### Solution
L'équation différentielle $(E)$ : $y' = 3y - 12$ se met sous la forme $y' = 3y - 12 = 3(y - 4)$.

Ses solutions sont la somme de la solution générale de l'équation homogène $y' = 3y$ (les fonctions $x \mapsto C\,e^{3x}$, $C$ réel) et d'une solution particulière constante : $y = 4$ (en effet $0 = 3 \times 4 - 12$).

Les solutions de $(E)$ sont donc les fonctions :

$$y(x) = C\,e^{3x} + 4 \quad (C \in \mathbb{R})$$

La condition $f(0) = 8$ donne :

$$C\,e^{0} + 4 = 8$$

$$C = 4$$

$$\boxed{f(x) = 4\,e^{3x} + 4}$$

**Vérification** : $f'(x) = 12\,e^{3x}$ et $3f(x) - 12 = 12\,e^{3x} + 12 - 12 = 12\,e^{3x}$, donc $f' = 3f - 12$ ; et $f(0) = 4 + 4 = 8$. La fonction convient.

## Exercice 4 — L'acide benzoïque, conservateur alimentaire (6 points)

### Q1
#### Solution
Sur la formule topologique de l'acide benzoïque (document réponse DR2), le groupe caractéristique à entourer est le groupe **carboxyle** $-\mathrm{COOH}$, porté par le cycle benzénique : un atome de carbone lié par double liaison à un atome d'oxygène et lié à un groupe hydroxyle $-\mathrm{OH}$. C'est le groupe caractéristique de la fonction **acide carboxylique**.

### Q2
#### Solution
L'ion benzoate est la base conjuguée de l'acide benzoïque. Il s'obtient en retirant le proton acide du groupe carboxyle. On conserve l'hexagone du DR2 et ses trois doubles liaisons alternées. Dans le groupe carboxyle, on conserve la double liaison avec l'oxygène du haut et on remplace le groupe $\mathrm{OH}$ du bas par $\mathrm{O^-}$.

```text
       ______            O
      ╱ ____ ╲          ╱╱
     ╱        ╲        ╱╱
    ⟨          ⟩──────⟨
     ╲ ╲    ╱ ╱        ╲
      ╲ ╲  ╱ ╱          ╲
       ‾‾‾‾‾‾            O⁻
```

La formule condensée est $\mathrm{C_6H_5COO^-}$ et la formule brute est $\mathrm{C_7H_5O_2^-}$.

### Q3
#### Solution
Le couple acide benzoïque / ion benzoate a un $pK_a = 4{,}2$ : les deux espèces sont en quantités égales à $pH = pK_a$, l'acide prédomine pour $pH < pK_a$ et la base conjuguée pour $pH > pK_a$. Diagramme de prédominance :

```text
    acide benzoïque                ion benzoate
    C₆H₅COOH                       C₆H₅COO⁻
 ──────────────────────┬─────────────────────► pH
                       │
                   pKa = 4,2
```

### Q4
#### Solution
L'équation donnée, $\mathrm{C_6H_5COO^-}(aq) + \mathrm{H_3O^+}(aq) \to \mathrm{C_6H_5COOH}(aq) + \mathrm{H_2O}(l)$, fait réagir les **ions benzoate** avec des ions oxonium : c'est la réaction d'un acide (ici l'acide chlorhydrique, qui apporte les ions $\mathrm{H_3O^+}$) sur la base conjuguée. Elle produit de l'acide benzoïque $\mathrm{C_6H_5COOH}$.

C'est donc la transformation de l'**expérience (1)** : dans une solution de benzoate de sodium, on ajoute quelques gouttes d'acide chlorhydrique concentré ; les ions benzoate réagissent avec les ions $\mathrm{H_3O^+}$ et l'acide benzoïque formé, peu soluble dans l'eau, précipite — d'où le solide blanc observé.

Dans l'expérience (2), l'acide benzoïque solide réagit avec les ions hydroxyde $\mathrm{HO^-}$ de la soude. Il se forme des ions benzoate solubles et de l'eau, ce qui explique la disparition du solide.

### Q5
#### Solution
L'étape 2 consiste à ajouter de l'acide chlorhydrique jusqu'à amener le $pH$ de la boisson à environ 2. Comme $2 < pK_a = 4{,}2$, le diagramme de prédominance indique que l'**acide benzoïque** $\mathrm{C_6H_5COOH}$ est l'espèce prédominante du couple : les ions benzoate $\mathrm{C_6H_5COO^-}$ présents dans la boisson (conservateur E211) sont très majoritairement protonés en acide benzoïque, espèce neutre et peu soluble dans l'eau. C'est cette espèce moléculaire que l'on pourra ensuite extraire à l'aide d'un solvant organique.

### Q6
#### Solution
Pour réaliser une extraction liquide-liquide efficace, on cherche un solvant **non miscible** à l'eau, pour obtenir deux phases distinctes entre lesquelles la substance se répartit, et dans lequel l'acide benzoïque est plus soluble que dans l'eau. Or les données indiquent que l'éthanol est **miscible** à l'eau : le mélange boisson-éthanol ne formerait qu'une seule phase, aucune séparation ne serait possible. L'éther éthylique, en revanche, est **non miscible** à l'eau et l'acide benzoïque y est **très soluble** : c'est le solvant extracteur adapté.

### Q7
#### Solution
À l'issue de la décantation (étape 6), l'ampoule contient deux phases (document réponse DR3), identifiées par leurs densités :

- en **haut**, la **phase organique** (éther éthylique, densité $0{,}71 < 1$) : la moins dense. Elle contient l'acide benzoïque extrait, très soluble dans l'éther ; c'est elle qu'on recueille dans l'erlenmeyer ;
- en **bas**, la **phase aqueuse** $S$ (essentiellement l'eau de la boisson, densité $1{,}0$) : la plus dense, recueillie dans le bécher.

```text
   │  phase organique (éther, d = 0,71) + acide benzoïque
   ├─────────────────── interface
   │  phase aqueuse S (eau, d = 1,0)
   ▼  robinet
```

### Q8
#### Solution
On mesure la **température de fusion** du solide blanc, par exemple sur un banc Kofler ou dans un tube capillaire chauffé lentement. Une fusion nette vers $\theta_f = 122{,}4$ °C, à la précision expérimentale près, est compatible avec la présence d'acide benzoïque pur.

### Q9
#### Solution
La quantité de matière d'ions benzoate dans les 500 mL de boisson, à la concentration $C = 4{,}0 \times 10^{-4}$ mol·L⁻¹ :

$$n = C \times V = 4{,}0 \times 10^{-4} \times 0{,}500$$

$$n = 2{,}0 \times 10^{-4}\ \text{mol}$$

Pour le calcul théorique, on suppose la protonation et l'extraction totales. Une mole d'ions benzoate donne une mole d'acide benzoïque. Avec $M = 122$ g·mol⁻¹, on obtient

$$m_{\text{th}} = n \times M = 2{,}0 \times 10^{-4} \times 122$$

$$m_{\text{th}} = 2{,}44 \times 10^{-2}\ \text{g}$$

$$\boxed{m_{\text{th}} \approx 24\ \text{mg}}$$

### Q10
#### Solution
Le rendement de l'extraction est le rapport de la masse réellement extraite sur la masse théorique :

$$r = \frac{m_{\text{extraite}}}{m_{\text{théorique}}} \approx \frac{10{,}0}{24}$$

$$\boxed{r \approx 0{,}42\ \text{soit environ } 42\ \%}$$

**Commentaire** : le rendement est modéré. Une partie de l'acide benzoïque est restée dans la phase aqueuse (il n'est que *peu* soluble dans l'eau, pas strictement insoluble) et l'extraction n'a été réalisée qu'une fois, avec un seul volume d'éther. Des pertes ont pu se produire lors des transferts et de la décantation. Plusieurs extractions successives avec des fractions d'éther augmenteraient le rendement (le rendement global serait d'autant meilleur).

## Bilan

- **Exercice 1 (mécanique)** : vitesse décroissante jusqu'à l'arrêt, puis nulle ; $v_{moy} \approx 0{,}6$ m·s⁻¹ entre 0 et 0,1 s ; $x'(t) = -1{,}16\,t + 0{,}65$ (vitesse instantanée), $x'(0) = v_0 = 0{,}65$ m·s⁻¹.

  Accélération constante $a = -1{,}16$ m·s⁻². La projection de la deuxième loi de Newton sur $(Ox)$ donne $F = -m \times a$, soit $F \approx 4{,}6 \times 10^{-2}$ N.

  Travail résistant $W(\overrightarrow{F}) = -F\,d$ ; théorème de l'énergie cinétique → $d \approx 0{,}18$ m, conforme à la figure 1.
- **Exercice 2 (électrolyse)** : l'électrolyseur est un récepteur (énergie électrique → chimique + thermique) ; à la cathode (électrode reliée à la borne −), $2\,\mathrm{H^+} + 2\,e^- \to \mathrm{H_2}$ ; équation globale $2\,\mathrm{H_2O} \to 2\,\mathrm{H_2} + \mathrm{O_2}$.

  À $I = 500$ mA, on lit $U \approx 6{,}5$ V, d'où $P \approx 3{,}25$ W et $E \approx 390$ J en 2 min. Pour 20 mL de dihydrogène, $E_{\text{chim}} = 220$ J. Le rendement $\eta \approx 56\ \%$ est inférieur aux 75–90 % de l'électrolyse industrielle.
- **Exercice 3 (mathématiques)** : $f(0) = 5$ ; $f'(x) = (3x-14)\,e^{3x}$ par dérivation d'un produit ; $A = \ln(25/8) = -3\ln 2 + 2\ln 5$ ; solution de $y' = 3y - 12$ vérifiant $f(0) = 8$ : $f(x) = 4\,e^{3x} + 4$.
- **Exercice 4 (chimie)** : groupe carboxyle $-\mathrm{COOH}$ ; ion benzoate $\mathrm{C_6H_5COO^-}$ ; prédominance autour de $pK_a = 4{,}2$.

  L'équation donnée modélise l'expérience (1) (précipitation de l'acide benzoïque par acidification) ; acidification à $pH \approx 2$ pour transformer les ions benzoate en acide benzoïque ; éther (non miscible à l'eau, très bon solvant de l'acide) plutôt qu'éthanol (miscible) ; phase organique (éther, $d = 0{,}71$) au-dessus de la phase aqueuse ($d = 1{,}0$).

  Identification par la température de fusion ($122{,}4$ °C) ; masse théorique $m_{\text{th}} \approx 24$ mg ($n = 2{,}0 \times 10^{-4}$ mol), rendement $10{,}0/24 \approx 42\ \%$.
