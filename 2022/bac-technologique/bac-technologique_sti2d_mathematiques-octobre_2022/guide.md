# Bac technologique STI2D — Mathématiques (octobre) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/79d064b2ce67394d95b5689555d1b88d22ebe129#diff-2773350464a35e10e27f625a49b307f16685d425db7bc8737cab4e3885b48f26) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques (22-2DPCMANC1) dure trois heures. Le sujet compte treize pages numérotées, dont le document réponse de l’exercice 2, à joindre à la copie. La calculatrice avec mode examen actif et la calculatrice sans mémoire de type collège sont autorisées.

- **Exercice 1 (4 points).** Le bilan des forces explique l’évolution de la vitesse du parachutiste. Une équation différentielle et un calcul de seuil permettent ensuite d’évaluer l’annonce de la brochure.
- **Exercice 2 (6 points).** Les demi-équations identifient les gaz formés par électrolyse. La lecture d’une pente et le calcul des puissances caractérisent le fonctionnement de l’électrolyseur.
- **Exercice 3 (4 points).** Le QCM sur le refroidissement d’une pièce d’acier mobilise dérivation, limite, logarithme et balayage en Python. Le candidat choisit quatre questions parmi les six et indique une seule réponse pour chacune. Les six réponses sont expliquées ici.
- **Exercice 4 (6 points).** Le candidat choisit A, sur les fréquences radio et les dimensions d’une antenne, ou B, sur les pertes thermiques de deux maisons. Les deux variantes sont corrigées.

Les conversions de l’exercice 1, les mesures électriques de l’exercice 2 et les questions de dérivée et de limite du QCM peuvent être traitées rapidement. Pour l’exercice 4, le choix peut se faire dès la première lecture en repérant les documents et les unités à exploiter. Réservez du temps aux lectures graphiques et au report des réponses sur la page 13. Pour travailler avec ce corrigé, cherchez d’abord chaque question puis utilisez les indications l’une après l’autre si nécessaire.

## Exercice 1 — Validité des informations d’une brochure (4 points)

Les flèches des deux schémas donnent le sens et l’intensité relative des forces. Dans le modèle qui suit, une équation différentielle décrit la vitesse et le logarithme permet de dater le franchissement d’un seuil.

### Q1

> [!INDICATION]
> Isoler le parachutiste. Appliquer le principe fondamental de la dynamique rappelé dans l’énoncé en recensant les forces extérieures.

#### Solution

Le système est le parachutiste. Lors de la chute étudiée, il est soumis à son poids $\vec P$ vers le bas et au frottement de l’air $\vec f$ vers le haut. Le référentiel d’étude est supposé galiléen, donc la somme vectorielle de ces forces donne

$$\boxed{m\vec a=\vec P+\vec f}$$

> [!METHODE]
> Écrire d’abord le bilan vectoriel. Après avoir orienté un axe, les projections donnent le signe de l’accélération. Sur un axe vertical orienté vers le bas, le poids contribue positivement et le frottement négativement.

### Q2

> [!INDICATION]
> Comparer les longueurs des deux flèches dans chaque schéma. Mettre en relation le sens de la résultante et celui du mouvement.

#### Solution

Dans les deux situations, le parachutiste se déplace vers le bas. Dans la situation 1, la flèche du poids est plus longue que celle du frottement. La résultante et l’accélération sont dirigées vers le bas. **La vitesse augmente.**

Dans la situation 2, les deux flèches ont la même longueur. Comme les forces ont des sens opposés, leur somme est nulle. L’accélération est alors nulle et **la vitesse est constante**.

### Q3

> [!INDICATION]
> Chercher la valeur constante de $v$ qui annulerait le second membre de l’équation différentielle.

> [!INDICATION]
> Prendre comme inconnue l’écart entre $v$ et cette valeur constante. Résoudre l’équation obtenue, puis utiliser la vitesse au largage pour fixer la constante d’intégration.

#### Solution

Notons $v_\ast$ la solution constante de l’équation. Sa dérivée étant nulle, elle vérifie

$$0=-0{,}16v_\ast+9{,}81$$

$$v_\ast=\frac{981}{16}$$

Posons $w(t)=v(t)-v_\ast$. Comme $v_\ast$ est constant, on a $w'(t)=v'(t)$. La substitution donne

$$w'(t)=-0{,}16w(t)$$

**Rappel de cours.** Les solutions de $y'=ay$ sont les fonctions de la forme $t\mapsto K\mathrm e^{at}$, où $K$ est une constante réelle. On a donc $w(t)=K\mathrm e^{-0{,}16t}$ et $w(0)=K$. La condition $v(0)=0$ fixe

$$K=-\frac{981}{16}$$

En ajoutant $v_\ast$ à $w(t)$, on obtient pour tout $t\geq 0$

$$\boxed{v(t)=\frac{981}{16}\left(1-\mathrm e^{-0{,}16t}\right)}$$

> [!METHODE]
> Pour une équation de la forme $y'=ay+b$, avec $a\ne 0$, la solution constante vaut $-b/a$. L’écart à cette valeur vérifie une équation sans terme constant. On retrouve la même démarche en étudiant un écart de température à l’exercice 3.

### Q4

> [!INDICATION]
> Exprimer en mètres la distance parcourue en une heure à cette vitesse. Diviser par la durée de cette heure en secondes.

#### Solution

À cette vitesse, on parcourt $200\times 1\,000$ mètres en $3\,600$ secondes. La vitesse exprimée en mètres par seconde est donc

$$v_{200}=\frac{200\times 1\,000}{3\,600}\,\mathrm{m}\cdot\mathrm{s}^{-1}$$

$$v_{200}=\frac{500}{9}\,\mathrm{m}\cdot\mathrm{s}^{-1}$$

$$\boxed{v_{200}\approx55{,}6\,\mathrm{m}\cdot\mathrm{s}^{-1}}$$

> [!METHODE]
> Pour passer des kilomètres par heure aux mètres par seconde, on divise par $3{,}6$. Garder la fraction exacte facilite le calcul du seuil à la question suivante.

### Q5

> [!INDICATION]
> Chercher à quel instant la vitesse du modèle est égale à la valeur convertie en Q4.

> [!INDICATION]
> Isoler l’exponentielle et prendre le logarithme. Étudier le signe de la dérivée pour vérifier que l’instant trouvé correspond au premier passage par le seuil.

#### Solution

En dérivant l’expression obtenue en Q3, on a

$$v'(t)=9{,}81\mathrm e^{-0{,}16t}$$

L’exponentielle est positive pour tout réel. La vitesse est donc strictement croissante et le seuil peut être atteint au plus une fois. L’équation à résoudre est

$$\frac{981}{16}\left(1-\mathrm e^{-0{,}16t}\right)=\frac{500}{9}$$

On divise par $981/16$ puis on isole l’exponentielle.

$$\mathrm e^{-0{,}16t}=\frac{829}{8\,829}$$

Le quotient est strictement positif, ce qui permet d’appliquer le logarithme népérien.

$$-0{,}16t=\ln\left(\frac{829}{8\,829}\right)$$

$$t=\frac{1}{0{,}16}\ln\left(\frac{8\,829}{829}\right)$$

On trouve **environ $14{,}8\,\mathrm s$**. Cette durée est inférieure à $40\,\mathrm s$. **Le modèle valide l’indication de la brochure.**

## Exercice 2 — Détermination expérimentale du rendement énergétique de l’électrolyse de l’eau (6 points)

Les branchements du document réponse identifient les électrodes. On exploite ensuite une droite d’ajustement et deux mesures électriques. Le rendement compare la puissance utile à la puissance reçue.

### Q1

> [!INDICATION]
> Repérer les deux bornes du générateur et suivre chaque fil jusqu’à l’électrode correspondante. Rappeler la convention d’orientation du courant dans les fils métalliques.

#### Solution

Dans le circuit extérieur au générateur, le courant conventionnel est orienté de la borne positive vers la borne négative. Les électrons, chargés négativement, se déplacent en sens inverse dans les fils.

| Fil du schéma 1 | Courant conventionnel | Déplacement des électrons |
|---|---|---|
| À gauche, du côté de la sortie A | De la borne positive à l’électrode A | De A à la borne positive |
| À droite, du côté de la sortie B | De l’électrode B à la borne négative | De la borne négative à B |

On trace **une flèche pour chaque sens sur chacun des deux fils**. La membrane de l’électrolyseur est indiquée comme échangeuse de protons $\mathrm H^+$.

### Q2

> [!INDICATION]
> Déterminer si la borne négative fournit ou reçoit les électrons. Chercher ensuite sur quel côté de chaque demi-équation les électrons apparaissent.

#### Solution

La borne négative fournit les électrons à l’électrode à laquelle elle est reliée. Cette électrode est la cathode. La réaction qui y a lieu consomme des électrons et constitue donc une réduction. On reconnaît **la demi-équation n° 2**.

$$2\,\mathrm H^+(\mathrm{aq})+2\,\mathrm e^- \longrightarrow \mathrm{H_2}(\mathrm g)$$

> [!METHODE]
> Une réduction consomme des électrons, placés parmi les réactifs. Une oxydation en produit, placés parmi les produits. La cathode est le siège de la réduction et l’anode celui de l’oxydation.

### Q3

> [!INDICATION]
> Associer chacune des sorties à sa borne du générateur sur le schéma. Lire ensuite le produit gazeux de la demi-équation correspondante.

#### Solution

À gauche, la sortie A est du côté de l’électrode positive. La demi-équation d’oxydation n° 1 produit du dioxygène. On coche **$\mathrm{O_2}$ à la sortie A**.

À droite, la sortie B est du côté de l’électrode négative. La demi-équation de réduction n° 2 produit du dihydrogène. On coche **$\mathrm{H_2}$ à la sortie B**.

### Q4

> [!INDICATION]
> Pour additionner les deux demi-équations, faire apparaître le même nombre d’électrons dans chacune.

> [!INDICATION]
> Appliquer le coefficient multiplicateur à toutes les espèces de la demi-équation modifiée. Repérer les espèces présentes des deux côtés après addition.

#### Solution

L’anode produit quatre électrons selon la demi-équation

$$2\,\mathrm{H_2O}(\ell)\longrightarrow \mathrm{O_2}(\mathrm g)+4\,\mathrm H^+(\mathrm{aq})+4\,\mathrm e^-$$

La demi-équation n° 2 consomme deux électrons. On la multiplie par deux, ce qui donne

$$4\,\mathrm H^+(\mathrm{aq})+4\,\mathrm e^-\longrightarrow 2\,\mathrm{H_2}(\mathrm g)$$

Après addition, quatre ions $\mathrm H^+$ et quatre électrons figurent à la fois parmi les réactifs et parmi les produits. Ils se simplifient et il reste

$$\boxed{2\,\mathrm{H_2O}(\ell)\longrightarrow 2\,\mathrm{H_2}(\mathrm g)+\mathrm{O_2}(\mathrm g)}$$

On vérifie que chaque membre contient quatre atomes d’hydrogène et deux atomes d’oxygène. L’équation prévoit deux moles de dihydrogène par mole de dioxygène.

### Q5

> [!INDICATION]
> Choisir deux points suffisamment éloignés sur la droite en pointillés. Lire le volume et le temps associés à chacun.

> [!INDICATION]
> Calculer la variation de l’ordonnée par unité d’abscisse. Les unités des axes donnent l’unité du quotient.

#### Solution

Notons $V_1$ et $V_2$ les volumes lus aux instants $t_1$ et $t_2$. La pente de la droite d’ajustement vaut

$$a=\frac{V_2-V_1}{t_2-t_1}$$

Le premier point peut être pris près de l’origine. Pour le second, on lit environ $16\,\mathrm{mL}$ vers $140\,\mathrm s$. On obtient

$$a\approx\frac{16-0}{140-0}\,\mathrm{mL}\cdot\mathrm{s}^{-1}$$

$$\boxed{a\approx 0{,}11\,\mathrm{mL}\cdot\mathrm{s}^{-1}}$$

La pente estime le débit de production de dihydrogène dans les conditions de l’expérience.

> [!PIEGE]
> Le graphique contient des croix pour les mesures et une droite en pointillés pour l’ajustement. Pour calculer la pente demandée, relever deux points de la droite. Des points éloignés rendent l’estimation moins sensible à une petite erreur de lecture.

### Q6

> [!INDICATION]
> Repérer le chemin parcouru par le courant de l’électrolyseur et les deux points entre lesquels on mesure la tension.

#### Solution

L’ampèremètre doit être traversé par le même courant que l’électrolyseur. On le place en série dans le circuit principal, donc on inscrit **A dans le cercle de gauche**.

Le voltmètre mesure la différence de potentiel entre les deux bornes de l’électrolyseur. On le place en dérivation sur ces bornes, donc on inscrit **V dans le cercle du bas**.

### Q7

> [!INDICATION]
> Rappeler la relation entre la puissance électrique reçue, la tension aux bornes d’un récepteur et l’intensité qui le traverse.

#### Solution

En courant continu, la puissance électrique reçue par l’électrolyseur est

$$P_g=UI$$

La tension est donnée en volts et l’intensité en ampères. Leur produit s’exprime en watts.

$$P_g=1{,}85\times 1{,}14\,\mathrm W$$

La valeur du produit est $2{,}109\,\mathrm W$. Aux trois chiffres significatifs des données, on écrit

$$\boxed{P_g\approx 2{,}11\,\mathrm W}$$

### Q8

> [!INDICATION]
> Identifier la puissance utile et la puissance reçue par l’électrolyseur. Former leur rapport puis l’exprimer en pourcentage.

#### Solution

La puissance utile $P_e$ vaut $1{,}44\,\mathrm W$. On utilise pour $P_g$ la valeur avant arrondi obtenue en Q7.

$$\eta=\frac{P_e}{P_g}$$

$$\eta\approx\frac{1{,}44}{2{,}109}$$

Le rapport est sans unité. En multipliant sa valeur numérique par $100$, on obtient

$$\boxed{\eta\approx 68{,}3\,\%}$$

> [!METHODE]
> Pour un rendement, placer la grandeur utile au numérateur et la grandeur reçue au dénominateur. Les deux grandeurs doivent être de même nature et exprimées dans la même unité.

### Q9

> [!INDICATION]
> Situer le rendement calculé par rapport aux deux bornes de la plage industrielle.

#### Solution

Le rendement calculé, $68{,}3\,\%$, se situe entre $60\,\%$ et $75\,\%$. **Il est donc comparable aux rendements industriels indiqués par le sujet.**

## Exercice 3 — Loi de refroidissement de Newton (4 points)

Le modèle relie la dérivée de la température à l’écart avec l’air ambiant. Dans le QCM, les questions sont indépendantes et l’expression de $\theta$ est donnée à partir de Q2. Sur la copie d’examen, quatre lettres suffisent, à raison d’une seule par question choisie.

### Q1

> [!INDICATION]
> Remplacer $A$ et $\alpha$ par leurs valeurs, puis distribuer le coefficient de proportionnalité sur les deux termes de la parenthèse.

#### Solution

La loi de Newton avec une température ambiante de $20\,^\circ\mathrm C$ et un coefficient $-0{,}1$ s’écrit

$$y'=-0{,}1(y-20)$$

En développant le produit, le terme constant est positif.

$$\boxed{y'=-0{,}1y+2}$$

**Réponse c.**

### Q2

> [!INDICATION]
> Le coefficient directeur de la tangente s’obtient avec le nombre dérivé. Dériver la fonction avant de remplacer $t$ par l’abscisse donnée.

#### Solution

**Rappel de cours.** La dérivée de $t\mapsto \mathrm e^{at}$ est $t\mapsto a\mathrm e^{at}$. La dérivée du terme constant $20$ est nulle. On obtient

$$\theta'(t)=-58\mathrm e^{-0{,}1t}$$

À l’instant $10$, l’exposant vaut $-1$. La pente de la tangente au point d’abscisse $10$ est donc

$$\boxed{\theta'(10)=-\frac{58}{\mathrm e}}$$

**Réponse a.**

> [!PIEGE]
> Utiliser $\theta'(10)$ pour la pente. La valeur $\theta(10)$ donne l’ordonnée du point de tangence.

### Q3

> [!INDICATION]
> Déterminer le signe de la dérivée sur tout l’intervalle d’étude. Quel est le signe d’une exponentielle réelle ?

#### Solution

On dérive la fonction donnée.

$$\theta'(t)=-58\mathrm e^{-0{,}1t}$$

Pour tout $t\geq 0$, le facteur exponentiel est strictement positif et le coefficient $-58$ est négatif. La dérivée est donc strictement négative sur tout l’intervalle. **Réponse b. La température décroît.**

### Q4

> [!INDICATION]
> Étudier le comportement du terme exponentiel lorsque son exposant tend vers $-\infty$.

#### Solution

L’exposant $-0{,}1t$ tend vers $-\infty$ quand $t$ tend vers $+\infty$. Le terme $580\mathrm e^{-0{,}1t}$ tend donc vers zéro. Il reste

$$\boxed{\lim_{t\to+\infty}\theta(t)=20}$$

**Réponse a.** La température de la pièce en acier tend vers celle de l’air ambiant, $20\,^\circ\mathrm C$.

### Q5

> [!INDICATION]
> Lire ce que représentent les deux variables au début de la boucle. À quel moment faut-il tester une minute supplémentaire ?

#### Solution

La variable `t` contient le nombre de minutes écoulées. La variable `Temperature` contient la température calculée à cet instant. Tant que cette température est supérieure à $40\,^\circ\mathrm C$, le programme ajoute une minute et recalcule la température. **La ligne 6 correspond à la réponse b.**

```python
from math import exp

def duree_d_attente():
    t = 0
    Temperature = 600
    while Temperature > 40:
        t = t + 1
        Temperature = 580 * exp(-0.1 * t) + 20
    return t
```

À $33$ minutes, la température est encore d’environ $41{,}4\,^\circ\mathrm C$. À $34$ minutes, elle est d’environ $39{,}4\,^\circ\mathrm C$. Comme la température décroît, **$34$ minutes** est le premier entier satisfaisant le critère.

> [!PIEGE]
> Le test de la boucle la fait s’arrêter dès que la température est inférieure ou égale à $40\,^\circ\mathrm C$. Ici, le seuil est franchi entre deux minutes entières. La minute renvoyée donne donc aussi une température strictement inférieure à $40\,^\circ\mathrm C$.

### Q6

> [!INDICATION]
> Soustraire la température ambiante, puis diviser par le coefficient qui multiplie l’exponentielle.

> [!INDICATION]
> Appliquer le logarithme aux deux membres positifs. Vérifier le sens de l’inégalité lors de la dernière division.

#### Solution

L’inéquation s’écrit

$$580\mathrm e^{-0{,}1t}+20\leq 40$$

En soustrayant $20$ puis en divisant par $580$, qui est positif, on obtient

$$\mathrm e^{-0{,}1t}\leq\frac{1}{29}$$

Le logarithme népérien est strictement croissant sur $]0\,;\,+\infty[$.

$$-0{,}1t\leq\ln\left(\frac{1}{29}\right)$$

En divisant par $-0{,}1$, on inverse le sens de l’inégalité.

$$t\geq -10\ln\left(\frac{1}{29}\right)$$

Le seuil vaut $10\ln(29)$, soit environ $33{,}67$ minutes, et appartient à $[0\,;\,+\infty[$. L’inégalité large inclut le seuil dans l’ensemble solution.

$$\boxed{S=\left[-10\ln\left(\frac{1}{29}\right)\,;\,+\infty\right[}$$

**Réponse b.**

## Exercice 4 – A — Carte RFID (6 points)

Les documents donnent les bandes de fréquences, des critères d’usage et le modèle de l’antenne demi-onde. Les longueurs et les fréquences doivent être ramenées au même système d’unités avant de comparer une longueur de fil à un périmètre.

### Q1

> [!INDICATION]
> Placer chaque fréquence du document 1 entre deux bornes successives du document 2. Convertir les unités lorsque les deux bornes sont exprimées avec des préfixes différents.

#### Solution

Pour chaque fréquence, le nom du domaine se lit dans la case comprise entre les deux bornes qui l’encadrent.

| Fréquence | Bornes du domaine | Domaine |
|---|---|---|
| $135\,\mathrm{kHz}$ | $30$ à $300\,\mathrm{kHz}$ | **BF**, basses fréquences |
| $13{,}56\,\mathrm{MHz}$ | $3$ à $30\,\mathrm{MHz}$ | **HF**, hautes fréquences |
| $433\,\mathrm{MHz}$ | $300\,\mathrm{MHz}$ à $3\,\mathrm{GHz}$ | **UHF**, ultra hautes fréquences |

Pour la dernière ligne, $3\,\mathrm{GHz}$ correspond à $3\,000\,\mathrm{MHz}$, ce qui permet de comparer directement les valeurs numériques.

### Q2

> [!INDICATION]
> Comparer la colonne de $135\,\mathrm{kHz}$ à celle de $433\,\mathrm{MHz}$ pour la distance de lecture et les performances dans différents milieux.

#### Solution

1. **La distance de lecture visée varie selon l’usage.** Le document 1 annonce au plus $0{,}5\,\mathrm m$ à $135\,\mathrm{kHz}$ et de $3$ à $6\,\mathrm m$ à $433\,\mathrm{MHz}$. Cette dernière fréquence est adaptée aux lectures à plusieurs mètres.
2. **La fréquence doit aussi convenir au milieu.** Le document indique que le métal et les liquides perturbent peu les performances à $135\,\mathrm{kHz}$. Les performances à $433\,\mathrm{MHz}$ sont dégradées en milieu métallique ou aqueux. Le choix de la bande dépend donc aussi de ce qui entoure la carte et le lecteur.

### Q3

> [!INDICATION]
> Utiliser la relation entre la fréquence, la longueur d’onde et la célérité. Mettre d’abord la fréquence en hertz.

#### Solution

**Rappel de cours.** La longueur d’onde est la distance parcourue en une période. Si la période vaut $1/f$, la longueur d’onde vaut

$$\lambda=\frac{c}{f}$$

Le préfixe kilo indique un facteur $10^3$.

$$f=135\times 10^3\,\mathrm{Hz}$$

Avec $c$ en mètres par seconde et $f$ en hertz, le quotient s’exprime en mètres.

$$\lambda=\frac{3\times 10^8}{135\times 10^3}\,\mathrm m$$

$$\boxed{\lambda\approx 2{,}22\times10^3\,\mathrm m}$$

### Q4

> [!INDICATION]
> Faire le tour du rectangle et compter combien de fois chaque dimension intervient.

#### Solution

Le rectangle a deux côtés de longueur $a$ et deux côtés de largeur $b$. Son périmètre est

$$p=2(a+b)$$

$$p=2(6{,}5+4{,}5)\,\mathrm{cm}$$

On obtient **$22\,\mathrm{cm}$**, soit $0{,}22\,\mathrm m$. Cette dernière unité permet de calculer le nombre de tours avec une longueur d’antenne exprimée en mètres.

### Q5

> [!INDICATION]
> Utiliser le document 3 pour passer de la longueur d’onde à la longueur de fil de l’antenne demi-onde.

> [!INDICATION]
> Exprimer la longueur de fil utilisée en $N$ tours, en prenant le périmètre comme longueur d’un tour.

#### Solution

La longueur de fil $L$ d’une antenne demi-onde est donnée par

$$L=\frac{\lambda}{2}$$

Dans le modèle du sujet, $N$ tours correspondent à une longueur de fil $Np$, où $p$ est le périmètre du rectangle. Le nombre de tours vaut donc

$$N=\frac{\lambda}{2p}$$

On utilise l’expression de $\lambda$ avant arrondi et $p=0{,}22\,\mathrm m$.

$$N=\frac{3\times 10^8}{2\times 135\times 10^3\times 0{,}22}$$

$$N\approx 5\,050{,}5$$

Il faut **environ $5\,050$ tours**. Si l’on compte uniquement des tours entiers et que l’on veut atteindre au moins la longueur $L$, le minimum est **$5\,051$ tours**.

> [!PIEGE]
> Le quotient compare deux longueurs. Le périmètre doit être en mètres lorsque la longueur d’onde est en mètres.

### Q6

> [!INDICATION]
> À célérité fixée, observer l’effet d’une hausse de la fréquence sur la longueur d’onde, puis sur la longueur du fil demi-onde.

#### Solution

Comme $\lambda=c/f$, augmenter $f$ réduit la longueur d’onde. À $13{,}56\,\mathrm{MHz}$, on utilise la valeur de $22\,\mathrm m$ donnée par l’énoncé. L’antenne demi-onde demande alors

$$L=\frac{22}{2}\,\mathrm m$$

$$L=11\,\mathrm m$$

Sur le même rectangle, cela correspond à $11/0{,}22$ tours, soit environ $50$ tours. **Augmenter la fréquence permet d’utiliser un fil plus court et de réduire le nombre de tours.**

## Exercice 4 – B — Rénovation énergétique (6 points)

La courbe pleine correspond à la maison non rénovée et la courbe en pointillés à la maison rénovée. Les écarts entre deux lectures d’une même courbe permettent d’estimer l’énergie échangée, puis le flux thermique moyen sur une durée donnée.

### Q1

> [!INDICATION]
> Comparer les températures intérieure et extérieure. Dans quel sens se fait le transfert thermique spontané ?

#### Solution

L’air intérieur est initialement plus chaud que l’air extérieur à $0\,^\circ\mathrm C$. **Il y a transfert thermique de l’intérieur vers l’extérieur.** Après la coupure du chauffage, les maisons continuent à céder de l’énergie par leurs parois et leurs échanges avec l’air. Cette perte se traduit par une diminution de la température intérieure.

### Q2

> [!INDICATION]
> Suivre la courbe pleine. Lire les températures à l’origine et au bout des deux jours, puis calculer la variation de température de la maison.

> [!INDICATION]
> Utiliser la capacité thermique pour passer de la variation de température à l’énergie reçue par la maison.

#### Solution

Sur la courbe pleine, la maison non rénovée passe d’environ $19\,^\circ\mathrm C$ à environ $0{,}8\,^\circ\mathrm C$. **Rappel de cours.** La différence de deux températures a la même valeur numérique lorsqu’elle est exprimée en kelvins ou en degrés Celsius. On obtient

$$\Delta T\approx -18{,}2\,\mathrm K$$

En comptant positivement l’énergie reçue par la maison, la quantité d’énergie échangée s’écrit

$$Q=C\Delta T$$

$$Q\approx 60\times(-18{,}2)\,\mathrm{MJ}$$

$$\boxed{Q\approx -1{,}1\times 10^3\,\mathrm{MJ}}$$

Ce résultat est une estimation, car les températures sont lues sur la courbe.

### Q3

> [!INDICATION]
> Reprendre la convention de signe de Q2. Déterminer ce que signifie un signe négatif pour l’énergie reçue par le système.

#### Solution

La maison est le système étudié et le transfert compté positivement est celui qui entre dans la maison. **Le signe négatif indique un transfert net vers l’extérieur.** La maison cède une énergie d’environ $1{,}1\times10^3\,\mathrm{MJ}$ pendant ces deux jours.

### Q4

> [!INDICATION]
> Remplacer la capacité thermique, l’écart de température et la durée par leurs unités. Simplifier les unités dans le produit et le quotient.

#### Solution

La capacité $C$ s’exprime en joules par kelvin. La variation $\Delta T$ peut être exprimée en kelvins et $\Delta t$ en secondes. L’unité de $\phi$ est donc

$$[\phi]=\frac{(\mathrm{J}\cdot\mathrm{K}^{-1})\,\mathrm K}{\mathrm s}$$

$$[\phi]=\mathrm{J}\cdot\mathrm{s}^{-1}$$

Un joule par seconde correspond à un watt. **Le flux thermique s’exprime en watts**, puisqu’il représente un transfert d’énergie par unité de temps.

### Q5

> [!INDICATION]
> Lire maintenant la température à un jour sur la courbe pleine. Convertir la capacité thermique en joules par kelvin et la durée en secondes.

#### Solution

La température passe d’environ $19\,^\circ\mathrm C$ à environ $4\,^\circ\mathrm C$ durant la première journée, d’où

$$\Delta T\approx -15\,\mathrm K$$

Une journée de $24$ heures dure $86\,400$ secondes. La capacité thermique vaut $60\times 10^6\,\mathrm{J}\cdot\mathrm{K}^{-1}$. Le flux moyen vaut donc

$$\phi=\frac{C\Delta T}{\Delta t}$$

$$\phi\approx\frac{60\times 10^6\times(-15)}{86\,400}\,\mathrm W$$

$$\boxed{\phi\approx -10{,}4\,\mathrm{kW}}$$

> [!METHODE]
> Pour calculer le flux thermique moyen, multiplier la variation de température $\Delta T$ par la capacité thermique $C$ de la maison, puis diviser l’énergie obtenue par la durée $\Delta t$ de l’intervalle.

### Q6

> [!INDICATION]
> Comparer l’écart entre l’intérieur et l’extérieur au début et à la fin de la période sans chauffage. Relier cet écart à l’intensité du transfert.

#### Solution

À isolation donnée, l’intensité du transfert vers l’extérieur augmente avec l’écart de température entre les deux milieux. Ici, la température extérieure reste à $0\,^\circ\mathrm C$ et la température intérieure baisse. L’écart de température se réduit, ce qui explique que **la puissance thermique perdue diminue au cours du temps**. Avec la convention de Q2, le flux est négatif et se rapproche de zéro.

> [!PIEGE]
> Dans la formule du flux moyen, $\Delta T$ compare deux instants pour la même maison. Pour expliquer l’évolution des déperditions, on compare les températures intérieure et extérieure à un même instant.

### Q7

> [!INDICATION]
> Chercher la température d’équilibre si l’air extérieur reste à $0\,^\circ\mathrm C$ et si chaque maison reste sans chauffage.

> [!INDICATION]
> Pour chiffrer le prolongement de la courbe, essayer un refroidissement exponentiel comme dans l’exercice 3. Estimer le facteur de décroissance sur deux jours en lisant le graphique.

#### Solution

À mesure que les maisons se refroidissent, leur température se rapproche de celle de l’air extérieur. Le graphique fournit deux jours de mesures. Pour estimer les températures au jour 15, on prolonge la tendance en supposant, comme dans la loi de Newton, que la déperdition reste proportionnelle à l’écart avec l’extérieur.

Comme l’extérieur est à $0\,^\circ\mathrm C$, la température en degrés Celsius à l’instant $j$ exprimé en jours est modélisée sous la forme

$$T(j)=T(0)\mathrm e^{-kj}$$

Le coefficient $k$ est positif et dépend de la maison. Le facteur de décroissance sur deux jours, noté $r$, se déduit des valeurs lues.

$$r=\frac{T(2)}{T(0)}$$

Sur quinze jours, soit $15/2$ fois cette durée, on obtient

$$T(15)=T(0)r^{15/2}$$

La maison non rénovée passe d’environ $19\,^\circ\mathrm C$ à $0{,}8\,^\circ\mathrm C$ en deux jours, ce qui donne une température quasiment nulle au jour 15. Pour la maison rénovée, on part aussi d’environ $19\,^\circ\mathrm C$ et on lit environ $11{,}5\,^\circ\mathrm C$ au bout de deux jours. L’extrapolation donne

$$T(15)\approx 19\left(\frac{11{,}5}{19}\right)^{15/2}\,^\circ\mathrm C$$

On obtient un ordre de grandeur d’un demi-degré pour la maison rénovée. **Après quinze jours, les deux températures sont proches de $0\,^\circ\mathrm C$**, celle de la maison rénovée restant légèrement plus élevée dans ce modèle.

## Bilan

- **Modéliser une évolution.** Avec une équation différentielle à terme constant, chercher la valeur d’équilibre et étudier l’écart à cette valeur. La dérivée renseigne sur le sens de variation et le logarithme donne l’instant de franchissement d’un seuil. Pour un résultat en minutes entières, vérifier les deux entiers qui encadrent cet instant.
- **Exploiter une expérience.** Une pente s’exprime dans l’unité de l’ordonnée divisée par celle de l’abscisse. Distinguer la puissance électrique reçue et la puissance utile avant de calculer un rendement, et conserver les valeurs avant arrondi dans le quotient.
- **Choisir des unités cohérentes.** Revoir les conversions de fréquence et de longueur pour une antenne. Pour une énergie thermique, exprimer l’écart en kelvins et garder une convention de signe explicite. Le passage de l’énergie au flux demande une durée en secondes.
- **Interpréter une courbe avant de la prolonger.** Lire la légende, choisir les instants demandés et distinguer les températures observées d’une estimation dépendant d’un modèle.
