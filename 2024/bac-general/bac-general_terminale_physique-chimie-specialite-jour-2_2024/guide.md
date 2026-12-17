# Bac général Terminale — Physique-chimie (spécialité) — jour 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/daacd2e9afd65fe9747559e2766e4894b13625e6#diff-be3f68b161edb4a092c5e7f54733fbf9db336e29e60c4739a25ac0f0f84b5a7d) |

## Présentation du sujet

Cette épreuve du 20 juin 2024 dure 3 h 30. La calculatrice en mode examen ou sans mémoire est autorisée. L’annexe de la page 11, consacrée à la pile lithium-soufre, est à rendre avec la copie.

- **Autour du basket-ball (11 points, 16 questions).** On part de la deuxième loi de Newton pour calculer la trajectoire d’un lancer-franc. Un programme teste ensuite si le ballon entre par le dessus et évite l’arceau. Les deux volets suivants font appel au bilan d’énergie lors du rebond et au niveau sonore du sifflet.
- **Un champignon parfumé (4 points, 8 questions).** La synthèse du cinnamate de méthyle fait travailler la lecture de formules topologiques, le choix du solvant, la stœchiométrie d’un lavage et le rendement.
- **Batterie Lithium - Soufre (5 points, 8 questions).** Les demi-équations expliquent ce qui circule dans une pile et permettent de calculer une capacité massique.

Les débuts des trois exercices proposent des applications directes du cours. Prévoir environ 1 h 40 pour le basket, 40 min pour la synthèse et 55 min pour la pile laisse 15 min pour vérifier les calculs et l’annexe. Les questions sur le sifflet, le lavage et la capacité du soufre demandent chacune plusieurs étapes.

## Exercice 1 — Autour du basket-ball (11 points)

### 1. Étude d’une trajectoire idéale

**Première modélisation**

On décrit le ballon par son centre de masse $M$. Les équations horaires partent de l’accélération et sont fixées par la position et la vitesse au lâcher.

### Q1

> [!INDICATION]
> Choisir le système et faire le bilan des forces une fois le ballon séparé de la main. Lire le sens des axes sur la figure 1.

#### Solution

Le système est le ballon après le lâcher, dans le référentiel terrestre supposé galiléen. Les actions de l’air sont négligées. Le poids est la seule force extérieure du modèle. La deuxième loi de Newton s’écrit donc

$$
m\vec a=m\vec g
$$

On simplifie par la masse du ballon. Le vecteur $\vec g$ est vertical et dirigé vers le bas. L’axe $Ox$ est horizontal et l’axe $Oy$ est orienté vers le haut.

$$
\boxed{\vec a(t)=\begin{pmatrix}0\\-g\end{pmatrix}}
$$

### Q2

> [!INDICATION]
> Prendre une primitive de chaque coordonnée de l’accélération. Pour fixer les constantes, projeter la flèche de vitesse initiale sur les axes.

#### Solution

L’accélération horizontale est la dérivée de $v_x$ et l’accélération verticale celle de $v_y$. La première est nulle, donc $v_x$ est constante. La seconde vaut $-g$, donc $v_y$ décroît linéairement avec le temps.

Au lâcher, l’angle $\alpha$ est mesuré depuis l’horizontale. Le côté adjacent donne $v_x(0)=v_0\cos\alpha$. Le côté opposé donne $v_y(0)=v_0\sin\alpha$. En utilisant ces valeurs initiales, on obtient

$$
\boxed{\vec v(t)=\begin{pmatrix}v_0\cos\alpha\\v_0\sin\alpha-gt\end{pmatrix}}
$$

> [!METHODE]
> Dans une projection, le cosinus correspond à l’axe à partir duquel l’angle est mesuré. Pour contrôler les constantes d’intégration, évaluer l’expression de la vitesse à l’instant initial.

### Q3

> [!INDICATION]
> Relier chaque vitesse à la dérivée d’une coordonnée. Chercher sur la figure la position du centre du ballon au moment où il quitte la main.

#### Solution

Puisque $v_x$ est constante, sa primitive conduit à un terme linéaire en $t$. Pour l’ordonnée, le terme $-gt$ de la vitesse conduit au terme $-gt^2/2$ de la position.

Sur la figure 1, $M$ est à la verticale de l’origine à l’instant du lâcher. On a donc $x(0)=0$ et $y(0)=H_m$. Le vecteur position a pour coordonnées

$$
\boxed{\overrightarrow{OM}(t)=\begin{pmatrix}v_0t\cos\alpha\\H_m+v_0t\sin\alpha-\dfrac12gt^2\end{pmatrix}}
$$

### Q4

> [!INDICATION]
> Isoler le temps dans l’équation horaire qui dépend de lui de façon linéaire. Utiliser ensuite cette expression dans l’autre équation.

#### Solution

La composante horizontale de la vitesse est non nulle pour le tir considéré. On peut donc résoudre l’équation en $x$ pour obtenir le temps auquel le ballon passe à l’abscisse $x$.

$$
t=\frac{x}{v_0\cos\alpha}
$$

Dans l’expression de $y(t)$, le terme linéaire se simplifie par $v_0$. Le rapport du sinus au cosinus donne la tangente. Le terme quadratique apporte le facteur $1/(v_0^2\cos^2\alpha)$.

$$
\boxed{y(x)=-\frac{g}{2v_0^2\cos^2\alpha}x^2+x\tan\alpha+H_m}
$$

Le coefficient de $x^2$ est négatif, ce qui donne une parabole tournée vers le bas.

### Q5

> [!INDICATION]
> Traduire le passage par le centre de l’arceau avec les coordonnées de $C$. Identifier la grandeur inconnue dans l’équation obtenue.

> [!INDICATION]
> Isoler le carré de la vitesse initiale. Examiner le signe du terme placé sous la racine.

#### Solution

Le point $C$ est à l’abscisse $L$ et à la hauteur $H_a$. En imposant $y(L)=H_a$, puis en regroupant les termes qui ne dépendent pas de $v_{0c}$, on obtient

$$
L\tan\alpha+H_m-H_a=\frac{gL^2}{2v_{0c}^2\cos^2\alpha}
$$

Le membre de droite est strictement positif pour une vitesse finie. L’angle doit donc vérifier $L\tan\alpha>H_a-H_m$. Géométriquement, à l’abscisse de l’arceau, la tangente à la trajectoire au point de départ doit passer au-dessus de $C$ pour laisser place à la chute due à la pesanteur.

En isolant $v_{0c}^2$ puis en prenant la racine positive, on trouve

$$
\boxed{v_{0c}=\sqrt{\frac{gL^2}{2\cos^2\alpha\left(L\tan\alpha+H_m-H_a\right)}}}
$$

### Q6

> [!INDICATION]
> Utiliser la formule de Q5 avec les données du lancer-franc. Vérifier le mode angulaire de la calculatrice.

#### Solution

On substitue les données du lancer-franc en réglant la calculatrice en degrés.

$$
v_{0c}=\sqrt{\frac{9{,}8\times 4{,}6^2}{2\cos^2(49{,}5^\circ)\left(4{,}6\tan(49{,}5^\circ)+2{,}30-3{,}05\right)}}
$$

$$
\boxed{v_{0c}\simeq 7{,}3\,\mathrm{m\,s^{-1}}}
$$

Sous la racine, le quotient est homogène à une accélération multipliée par une longueur, soit à une vitesse au carré.

### Q7

> [!INDICATION]
> Utiliser le zoom de la figure 2-b et projeter le point le plus bas de la courbe sur les deux axes.

#### Solution

Sur la figure 2-b, l’abscisse du minimum est **proche de $55^\circ$**. L’ordonnée est **voisine de $5{,}32\,\mathrm{m\,s^{-1}}$**. Le fond de la courbe est assez plat, ce qui limite la précision de la lecture de l’angle.

Au lancer-franc, l’angle optimal est voisin de $49{,}5^\circ$ et la vitesse minimale vaut environ $7{,}3\,\mathrm{m\,s^{-1}}$. Près du panier, la vitesse requise est plus faible et l’angle optimal est plus grand, car le même dénivelé de $0{,}75\,\mathrm m$ est franchi sur une distance horizontale réduite.

### Q8

> [!INDICATION]
> Remplacer la tangente par un rapport de fonctions trigonométriques avant de chercher la limite. Que devient la composante horizontale de la vitesse pour un tir vertical ?

#### Solution

La tangente croît quand l’angle s’approche de $90^\circ$. Pour connaître le comportement de l’ensemble du dénominateur, on simplifie le produit qui la contient.

$$
\cos^2\alpha\,\tan\alpha=\cos\alpha\sin\alpha
$$

$$
\cos^2\alpha\left(L\tan\alpha+H_m-H_a\right)=L\cos\alpha\sin\alpha+(H_m-H_a)\cos^2\alpha
$$

Lorsque $\alpha$ se rapproche de $90^\circ$ par valeurs inférieures, le facteur de gauche tend vers zéro en restant positif, et $gL^2$ reste positif. **La vitesse nécessaire tend vers $+\infty$. La droite $\alpha=90^\circ$ est une asymptote verticale.**

À exactement $90^\circ$, la composante horizontale de la vitesse initiale serait nulle. Comme l’accélération horizontale est nulle, le ballon resterait à la verticale du point de lâcher.

### Deuxième modélisation

Un passage du centre du ballon par $C$ peut se produire sur la branche montante de la trajectoire. Le programme examine les positions calculées jusqu’à $C$ pour prendre en compte le sens de passage et la taille du ballon.

### Q9

> [!INDICATION]
> Repérer le tableau qui contient les hauteurs. Quel résumé de ce tableau permet de savoir si un point est plus haut que le niveau de l’arceau ?

#### Solution

La hauteur du point d’indice `i` est `y[i]`. La proposition attendue à la ligne 82 est

```python
max(y) < Ha
```

Si la hauteur échantillonnée la plus grande est strictement inférieure à `Ha`, tous les points calculés sont en dessous du niveau de l’arceau. Le programme affiche alors le message d’échec prévu.

> [!PIEGE]
> Si le point $C$ figure exactement dans le tableau, un maximum égal à $H_a$ échappe au test strict. Le passage au-dessus exige qu’au moins une hauteur avant $C$ soit strictement supérieure à $H_a$.

### Q10

> [!INDICATION]
> Identifier le point fixe correspondant aux coordonnées `L-Ra` et `Ha` dans la fonction `d_bord`.

> [!INDICATION]
> Suivre la valeur du booléen lorsqu’un point satisfait la comparaison de la ligne 91. Que se passe-t-il aux itérations suivantes ?

#### Solution

Le point du bord avant situé dans le plan du tir a pour coordonnées $(L-R_a,H_a)$. La formule de la distance entre ce bord et le centre du ballon vaut

$$
d_{\mathrm{bord}}(x,y)=\sqrt{(L-R_a-x)^2+(H_a-y)^2}
$$

À la ligne 89, `test = False` signifie qu’aucun recouvrement de l’arceau par le ballon n’a encore été détecté. La boucle examine les `Nx` positions échantillonnées. Le test `d_bord(x[i], y[i]) < Rb` est vrai dès que le bord avant est à l’intérieur du ballon à la position d’indice `i`. La ligne 92 affecte alors `True` à `test`. Cette valeur est conservée jusqu’à la fin de la boucle.

**Un seul point vérifiant la comparaison suffit donc à signaler l’échec de la condition 2.**

> [!METHODE]
> Le booléen enregistre l’existence d’au moins un point problématique. Le contrôle porte sur les positions échantillonnées. Une distance exactement égale au rayon décrit une tangence et échappe à la comparaison stricte.

### Q11

> [!INDICATION]
> Placer sur une même échelle le seuil donné par le programme et les deux bornes du conseil. Relire ce que signifie le mot « minimal » ici.

#### Solution

L’angle minimal admissible dans la simulation est voisin de $45^\circ$. Le site recommande une plage qui commence à $47^\circ$ et finit à $55^\circ$. Elle se situe entièrement au-dessus du seuil du modèle. **La recommandation est donc cohérente avec le résultat de la simulation.**

Le seuil de $45^\circ$ vient des contraintes d’entrée et de dégagement de l’arceau. L’angle de $49{,}5^\circ$ donné en Q6 est une valeur approchée de l’angle qui minimise la vitesse dans la première modélisation. Les deux valeurs répondent à des critères différents.

### 2. Étude du dribble et du rebond du ballon

L’énergie cinétique dépend de la vitesse et l’énergie potentielle de pesanteur dépend de l’altitude. Leur somme, l’énergie mécanique, permet de mesurer la perte d’énergie au rebond.

### Q12

> [!INDICATION]
> Traduire « lâché sans vitesse initiale » en une propriété de l’une des courbes au temps zéro.

> [!INDICATION]
> Chercher l’énergie qui suit la hauteur du ballon, puis vérifier la relation entre les trois courbes.

#### Solution

L’énergie cinétique du ballon vaut

$$
E_{\mathrm c}=\frac12 mv^2
$$

Elle est donc nulle au lâcher et augmente pendant la chute, puisque le ballon prend de la vitesse. **La courbe 3 représente l’énergie cinétique.**

Pour une altitude de référence $y_{\text{réf}}$ fixe, l’énergie potentielle de pesanteur s’écrit

$$
E_{\mathrm{pp}}=mg(y-y_{\text{réf}})
$$

Elle diminue lorsque le ballon se rapproche du sol et remonte ensuite. Sur le graphique, le minimum de la courbe 2 se situe vers $0{,}47\,\mathrm s$, au niveau du rebond. **La courbe 2 représente l’énergie potentielle de pesanteur.**

L’énergie mécanique est la somme des deux autres énergies.

$$
E_{\mathrm m}=E_{\mathrm c}+E_{\mathrm{pp}}
$$

Au lâcher, les courbes 1 et 2 coïncident à la précision de lecture, car la courbe 3 est nulle. **La courbe 1 représente l’énergie mécanique.**

### Q13

> [!INDICATION]
> Relever le niveau de la courbe d’énergie mécanique sur chacun des paliers de part et d’autre du rebond.

#### Solution

La courbe 1 présente un palier voisin de $6{,}1\,\mathrm J$ avant le rebond et un second palier autour de $3{,}6\,\mathrm J$ après celui-ci. On prend l’énergie perdue comme une quantité positive.

$$
E_{\mathrm{perdue}}=E_{\text{m, avant}}-E_{\text{m, après}}
$$

$$
\boxed{E_{\mathrm{perdue}}\simeq 2{,}5\,\mathrm J}
$$

> [!METHODE]
> Prendre des points représentatifs des deux paliers évite de mesurer pendant la phase de variation de la courbe. La dispersion des points justifie une différence approchée.

### Q14

> [!INDICATION]
> Examiner la pente de la courbe d’énergie mécanique loin du rebond. Relier une éventuelle baisse au travail des forces dissipatives.

#### Solution

En vol, le poids convertit l’énergie potentielle en énergie cinétique ou inversement, tout en conservant leur somme. Une baisse nette de cette somme signalerait un travail négatif des frottements.

La courbe d’énergie mécanique est presque horizontale pendant chacune des phases de vol, compte tenu de la dispersion des mesures. **Le travail des frottements de l’air y est négligeable à la précision de l’expérience.**

### Q15

> [!INDICATION]
> Comparer l’énergie au départ et au point le plus haut après le rebond. Quelle est la vitesse à ce point du mouvement vertical ?

> [!INDICATION]
> Dans le cas limite, le ballon revient juste à sa hauteur de départ. Repérer les termes du bilan énergétique qui se compensent alors.

#### Solution

On néglige les frottements pendant le vol et on conserve la perte de $2{,}5\,\mathrm J$ au rebond. On note $h$ la hauteur de départ et $h_{\max}$ la hauteur maximale après le rebond. À cette hauteur maximale, la vitesse est nulle.

$$
\frac12 mv_i^2+mgh-E_{\mathrm{perdue}}=mgh_{\max}
$$

Pour la vitesse minimale recherchée, $h_{\max}$ vaut $h$. Les termes d’énergie potentielle se simplifient. L’énergie cinétique fournie par la main doit alors exactement couvrir la perte au rebond.

$$
\frac12 mv_{\min}^2=E_{\mathrm{perdue}}
$$

$$
v_{\min}=\sqrt{\frac{2E_{\mathrm{perdue}}}{m}}
$$

Avec $m=0{,}600\,\mathrm{kg}$, on obtient

$$
\boxed{v_{\min}\simeq 2{,}9\,\mathrm{m\,s^{-1}}}
$$

La vitesse est initialement dirigée vers le bas, conformément au geste du dribble.

### 3. Entendre l’arbitre lors d’un match

La propagation utilisée est celle d’une source ponctuelle dans un milieu sans obstacle et non absorbant. L’intensité décroît comme l’inverse du carré de la distance. Le décibel traduit ensuite un rapport d’intensités par un logarithme décimal.

### Q16

> [!INDICATION]
> Fixer le niveau minimal du sifflet chez le joueur le plus éloigné à partir du bruit ambiant et du critère d’audibilité.

> [!INDICATION]
> Comparer les intensités aux deux distances en faisant un quotient. Transformer ce quotient en différence de niveaux à l’aide du logarithme.

#### Solution

Comme tous les joueurs doivent distinguer le sifflet, le joueur à $20\,\mathrm m$ doit recevoir un niveau supérieur d’au moins $3\,\mathrm{dB}$ au bruit ambiant. Le niveau minimal du sifflet à cette distance est donc $83\,\mathrm{dB}$.

On note $L_1$ le niveau du sifflet au point le plus éloigné et $L_2$ celui au banc.

La puissance $P$ est commune aux deux calculs d’intensité et se simplifie dans le quotient.

$$
\frac{I_2}{I_1}=\left(\frac{d_1}{d_2}\right)^2
$$

$$
\frac{I_2}{I_1}=400
$$

En soustrayant les niveaux, l’intensité de référence $I_0$ se simplifie elle aussi.

$$
L_2-L_1=10\log\!\left(\frac{I_2}{I_1}\right)
$$

$$
L_2-L_1\simeq 26\,\mathrm{dB}
$$

Le niveau minimal au banc vaut ainsi environ $109\,\mathrm{dB}$. La figure 5 indique un seuil de danger de $90\,\mathrm{dB}$, inférieur à ce niveau minimal. **Dans le modèle du sujet, le remplaçant doit porter des protections auditives.**

> [!METHODE]
> Pour la même source, un rapport de distances de 10 donne un rapport d’intensités de 100, soit un écart de $20\,\mathrm{dB}$.

## Exercice 2 — Un champignon parfumé (4 points)

### 1. Étude des réactifs de la synthèse du cinnamate de méthyle

Dans le nom, la terminaison renseigne sur la fonction principale et les indices localisent les liaisons multiples et les substituants.

### Q1

> [!INDICATION]
> Repérer dans « acide 3-phénylprop-2-énoïque » la partie du nom qui désigne la fonction chimique.

#### Solution

La forme « acide … oïque » désigne un **acide carboxylique**. Son groupe caractéristique, le carboxyle $\mathrm{-COOH}$, associe un oxygène doublement lié et un groupe hydroxyle sur le même carbone. Les éléments « phényl » et « én » renseignent respectivement sur le substituant et sur la double liaison de la chaîne.

### Q2

> [!INDICATION]
> Comparer les trois environnements du carbone doublement lié à l’oxygène. Chercher celui qui correspond à la fonction de Q1.

#### Solution

Dans A, le carbone du carbonyle est directement lié à $\mathrm{OH}$, ce qui forme le carboxyle. En numérotant à partir de ce carbone, la double liaison est entre les carbones 2 et 3 et le phényle est fixé au carbone 3. **Le composé A est l’acide cinnamique.**

Le carbone du carbonyle de B est lié à deux autres carbones, ce qui correspond à une cétone. Dans C, il est lié à un oxygène portant une chaîne carbonée, ce qui correspond à un ester.

### 2. Synthèse du cinnamate de méthyle à partir du chlorure de cinnamoyle

On conserve le même squelette cinnamique lors du passage au cinnamate de méthyle. La synthèse forme aussi du chlorure d’hydrogène, qui est ensuite éliminé lors du lavage.

### Q3

> [!INDICATION]
> Comparer le chlorure de cinnamoyle et le cinnamate de méthyle au niveau du carbone voisin de l’oxygène doublement lié.

#### Solution

Dans le réactif, le carbone du carbonyle est lié au chlore. Dans le produit, ce même carbone est lié à un groupe méthoxy $\mathrm{-OCH_3}$ provenant du méthanol. Le chlore se retrouve dans le chlorure d’hydrogène. **Le remplacement d’un groupe par un autre caractérise une substitution.**

### Q4

> [!INDICATION]
> Associer une protection à chaque risque lié aux produits, puis examiner les opérations de chauffage et de lavage.

#### Solution

Le tableau signale le dichlorométhane comme nocif ou irritant et dangereux pour la santé. **Blouse, lunettes et gants compatibles avec les produits** protègent contre les projections et les contacts. **Le travail sous hotte** limite l’exposition aux vapeurs des solvants et au chlorure d’hydrogène formé.

Le méthanol est inflammable. On utilise donc un chauffage électrique pour le reflux, avec un montage ouvert à l’atmosphère.

Après refroidissement, le lavage à l’hydrogénocarbonate produit un gaz. Si le lavage est réalisé à l’ampoule à décanter, il faut **éventer régulièrement l’ampoule sous la hotte**, en dirigeant son ouverture à l’écart des personnes, afin de limiter la surpression.

### Q5

> [!INDICATION]
> Dans le tableau, chercher la colonne qui satisfait à la fois les deux critères de solubilité des réactifs.

#### Solution

Le chlorure de cinnamoyle et le méthanol sont tous deux solubles dans le dichlorométhane. **Ce solvant place donc les deux réactifs dans une même phase.** L’eau dissout peu le chlorure de cinnamoyle. Dans l’éther de pétrole, c’est le méthanol qui est insoluble.

### Q6

> [!INDICATION]
> Dans les deux couples, identifier l’espèce qui cède un proton et celle qui le capte. Faire le lien entre l’un des produits et les bulles.

#### Solution

Dans le couple $\mathrm{H_3O^+/H_2O}$, l’ion oxonium cède un proton et donne une molécule d’eau. L’ion hydrogénocarbonate joue le rôle de base. Sa protonation conduit à du dioxyde de carbone et à une molécule d’eau. On obtient

$$
\boxed{\mathrm{H_3O^+(aq)}+\mathrm{HCO_3^-(aq)}\longrightarrow\mathrm{CO_2(aq)}+2\,\mathrm{H_2O(l)}}
$$

Les charges des deux ions se compensent. Le coefficient 2 devant l’eau assure la conservation des atomes. **L’effervescence provient du dioxyde de carbone qui s’échappe en phase gazeuse.**

### Q7

> [!INDICATION]
> Calculer les quantités de matière initiales des deux réactifs. Pour le méthanol, utiliser sa masse volumique pour passer du volume à la masse.

> [!INDICATION]
> Partir du réactif limitant et suivre les coefficients stœchiométriques jusqu’aux ions hydrogénocarbonate ajoutés.

#### Solution

La masse du chlorure de cinnamoyle est déjà donnée en grammes, unité compatible avec sa masse molaire en $\mathrm{g\,mol^{-1}}$.

$$
n_{\mathrm{chlorure}}=\frac{m_{\mathrm{chlorure}}}{M_{\mathrm{chlorure}}}
$$

$$
n_{\mathrm{chlorure}}\simeq 5{,}0\times10^{-2}\,\mathrm{mol}
$$

Pour le méthanol, on obtient la masse en multipliant la masse volumique par $4{,}0\,\mathrm{mL}$.

$$
n_{\text{méthanol}}=\frac{\rho V_{\text{méthanol}}}{M_{\text{méthanol}}}
$$

$$
n_{\text{méthanol}}\simeq 9{,}9\times10^{-2}\,\mathrm{mol}
$$

L’équation de synthèse prévoit la consommation d’une mole de méthanol par mole de chlorure de cinnamoyle. **Le chlorure est le réactif limitant.** Si la transformation est totale, chaque mole de chlorure consommée donne une mole de $\mathrm{HCl}$. Dans l’eau, chaque mole de $\mathrm{HCl}$ donne une mole de $\mathrm{H_3O^+}$, qui consomme une mole de $\mathrm{HCO_3^-}$ lors du lavage.

Le volume minimal correspond à la quantité d’hydrogénocarbonate exactement nécessaire dans ce bilan. La concentration $c$ de la solution est $0{,}50\,\mathrm{mol\,L^{-1}}$.

$$
V_{\min}=\frac{n_{\mathrm{chlorure}}}{c}
$$

$$
\boxed{V_{\min}\simeq 0{,}10\,\mathrm L}
$$

Cela représente environ $100\,\mathrm{mL}$ de solution.

> [!PIEGE]
> Le choix du réactif limitant se fait avec les quantités de matière divisées par leurs coefficients stœchiométriques. Ici, les deux coefficients valent un, ce qui permet la comparaison directe des quantités.

### Q8

> [!INDICATION]
> Utiliser le réactif limitant pour calculer la masse maximale d’ester, puis comparer cette masse à celle du produit isolé.

#### Solution

Une mole de chlorure de cinnamoyle consommée produit une mole d’ester. On calcule la masse théorique d’ester à partir de la quantité initiale de chlorure.

$$
m_{\mathrm{th}}=n_{\mathrm{chlorure}}M_{\mathrm{cinnamate}}
$$

$$
m_{\mathrm{th}}\simeq 8{,}1\,\mathrm g
$$

Calculons le rendement en divisant la masse récupérée, supposée pure, par cette masse théorique.

$$
\eta=\frac{m_{\mathrm{produit}}}{m_{\mathrm{th}}}
$$

$$
\boxed{\eta\simeq 77\,\%}
$$

Cette valeur est supérieure aux $40\,\%$ obtenus dans les conditions données pour la synthèse à partir de l’acide cinnamique. Le rendement porte sur le produit isolé expérimentalement. Des pertes lors du lavage, des transferts ou de la filtration peuvent l’abaisser même avec une réaction totale.

## Exercice 3 — Batterie Lithium - Soufre (5 points)

### 1. Le lithium

Une oxydation correspond à une perte d’électrons. Une demi-équation fait apparaître la quantité d’électrons échangée par une espèce, tandis que l’équation complète fixe les proportions entre réactifs et produits.

### Q1

> [!INDICATION]
> Comparer le lithium solide et l’ion lithium. Placer l’électron du côté qui assure la conservation de la charge.

#### Solution

Le lithium métallique est neutre et l’ion lithium porte une charge élémentaire positive. La demi-équation d’oxydation est

$$
\mathrm{Li(s)}\longrightarrow\mathrm{Li^+(aq)}+\mathrm{e^-}
$$

L’électron apparaît du côté des produits. **Le lithium solide s’oxyde en cédant un électron. Il joue le rôle de réducteur.**

### Q2

> [!INDICATION]
> Relier la quantité de lithium consommée à la quantité de dihydrogène formée à partir des coefficients de l’équation.

> [!INDICATION]
> Pour le volume de gaz, utiliser la donnée qui correspond à la température et à la pression indiquées.

#### Solution

La masse de lithium correspond à une quantité de matière

$$
n(\mathrm{Li})=\frac{m}{M(\mathrm{Li})}
$$

L’équation du sujet donne une mole de dihydrogène pour deux moles de lithium consommées.

$$
n(\mathrm{H_2})=\frac{n(\mathrm{Li})}{2}
$$

À $20\,^\circ\mathrm C$ et à pression atmosphérique, la relation avec le volume molaire est

$$
V(\mathrm{H_2})=n(\mathrm{H_2})V_m
$$

$$
V(\mathrm{H_2})=\frac{mV_m}{2M(\mathrm{Li})}
$$

En utilisant $m=0{,}5\,\mathrm g$, on trouve environ $0{,}88\,\mathrm L$. L’arrondi à un chiffre significatif donne

$$
\boxed{V(\mathrm{H_2})\simeq 0{,}9\,\mathrm L}
$$

**Un électrolyte anhydre évite que l’eau réagisse avec l’électrode de lithium.** Une telle réaction consommerait du lithium, dégagerait de la chaleur et produirait du dihydrogène inflammable.

### 2. La batterie lithium – soufre

Pendant la décharge, le téléphone ferme le circuit extérieur. Des réactions aux électrodes y mettent les électrons en circulation. Les ions présents dans l’électrolyte transportent la charge à l’intérieur de la pile.

### Q3

> [!INDICATION]
> Sur l’annexe, repérer l’électrode qui fournit les électrons au circuit extérieur et celle qui les reçoit. Écrire les demi-équations dans les sens correspondants.

#### Solution

La pile se décharge. Les électrons sortent par le pôle négatif, qui est l’électrode de lithium. C’est l’anode, siège de l’oxydation.

$$
\boxed{\mathrm{Li(s)}\longrightarrow\mathrm{Li^+}+\mathrm{e^-}}
$$

Les électrons arrivent à l’électrode de soufre, pôle positif. C’est la cathode, siège de la réduction. Un ion sulfure porte deux charges négatives, ce qui fixe le nombre d’électrons à faire apparaître comme réactifs.

$$
\boxed{\mathrm{S(s)}+2\,\mathrm{e^-}\longrightarrow\mathrm{S^{2-}}}
$$

### Q4

> [!INDICATION]
> Utiliser les signes des bornes pour tracer le courant conventionnel dans les fils. En déduire le sens de déplacement des porteurs de charge négative.

> [!INDICATION]
> Dans l’électrolyte, partir du côté où chaque ion est produit et tenir compte du signe de sa charge.

#### Solution

Le courant conventionnel va du pôle positif au pôle négatif dans le circuit extérieur, et les électrons se déplacent en sens opposé. Les cations se dirigent vers le côté cathode et les anions vers le côté anode dans l’électrolyte.

| Flèche à ajouter | Sens sur la figure 1 de l’annexe |
| --- | --- |
| **Courant conventionnel dans les fils** | **Soufre (+) → téléphone → lithium (−)**, de gauche à droite dans la branche du haut. |
| **Électrons dans les fils** | **Lithium (−) → téléphone → soufre (+)**, de droite à gauche dans la branche du haut. |
| **Ions $\mathrm{Li^+}$ dans l’électrolyte** | **De droite à gauche**, du côté lithium vers le côté soufre. |
| **Ions $\mathrm{S^{2-}}$ dans l’électrolyte** | **De gauche à droite**, du côté soufre vers le côté lithium. |

### Q5

> [!INDICATION]
> Déterminer combien d’ions lithium compensent la charge d’un ion sulfure pour assurer la neutralité du solide. Additionner ensuite les demi-équations en équilibrant d’abord les électrons.

#### Solution

Pour chaque ion sulfure de charge $-2e$, deux ions lithium de charge $+e$ entrent dans le précipité.

$$
2\,\mathrm{Li^+}+\mathrm{S^{2-}}\longrightarrow\mathrm{Li_2S(s)}
$$

La réduction d’un atome de soufre consomme les électrons libérés par deux atomes de lithium. On multiplie donc l’oxydation du lithium par deux. En additionnant les demi-équations, les électrons se simplifient et on obtient les ions en solution dans l’électrolyte.

$$
2\,\mathrm{Li(s)}+\mathrm{S(s)}\longrightarrow 2\,\mathrm{Li^+}+\mathrm{S^{2-}}
$$

L’ajout de la précipitation à ce bilan fait disparaître les ions intermédiaires de l’équation globale.

$$
\boxed{2\,\mathrm{Li(s)}+\mathrm{S(s)}\longrightarrow\mathrm{Li_2S(s)}}
$$

### Q6

> [!INDICATION]
> Isoler la durée dans la relation donnée. Choisir une unité de courant compatible avec une charge exprimée en milliampères-heures.

#### Solution

À courant constant, la charge débitée est proportionnelle à la durée.

$$
Q=I\Delta t
$$

$$
\Delta t=\frac QI
$$

La capacité est exprimée en $\mathrm{mAh}$. Avec $I=550\,\mathrm{mA}$, le quotient est directement en heures.

$$
\boxed{\Delta t\simeq 6{,}4\,\mathrm h}
$$

### Q7

> [!INDICATION]
> Passer de la capacité par gramme à la capacité totale pour retrouver la masse. Raisonner ensuite sur la charge disponible pour un seul gramme de matière active.

#### Solution

La capacité massique est la capacité divisée par la masse de matière active. La masse cherchée s’écrit donc

$$
m_{\mathrm{active}}=\frac{Q}{Q_{\mathrm{massique}}}
$$

Le quotient de $3\,500\,\mathrm{mAh}$ par $300\,\mathrm{mAh\,g^{-1}}$ vaut environ $11{,}7\,\mathrm g$.

$$
\boxed{m_{\mathrm{active}}\simeq 12\,\mathrm g}
$$

Si on divise la durée totale par cette masse avant arrondi, on obtient le même calcul qu’en divisant directement la capacité massique par le courant.

$$
\frac{\Delta t}{m_{\mathrm{active}}}=\frac{Q_{\mathrm{massique}}}{I}
$$

$$
\boxed{\frac{\Delta t}{m_{\mathrm{active}}}\simeq 0{,}55\,\mathrm{h\,g^{-1}}}
$$

La durée correspondante est **d’environ 33 min par gramme de matière active** pour le courant choisi.

### Q8

> [!INDICATION]
> Partir de la demi-équation du soufre et compter combien de moles d’électrons sont échangées pour une mole de soufre. Utiliser la charge d’une mole d’électrons pour obtenir la charge totale.

> [!INDICATION]
> Ramener la charge à un gramme de soufre, puis la convertir dans l’unité utilisée en Q7. Réutiliser le même courant pour la comparaison.

#### Solution

Une masse $m_{\mathrm S}$ de soufre correspond à $m_{\mathrm S}/M(\mathrm S)$ moles de soufre. La demi-équation de réduction donne deux moles d’électrons par mole de soufre. La capacité théorique, en coulombs, vaut

$$
Q=\frac{2Fm_{\mathrm S}}{M(\mathrm S)}
$$

La masse est exprimée en grammes. En divisant par cette masse, on trouve la capacité massique.

$$
Q_{\mathrm{massique,S}}=\frac{2F}{M(\mathrm S)}
$$

$$
Q_{\mathrm{massique,S}}\simeq 6{,}01\times10^3\,\mathrm{C\,g^{-1}}
$$

Puisque $1\,\mathrm{mAh}$ représente $3{,}6\,\mathrm C$, on divise la valeur en coulombs par $3{,}6$.

$$
\boxed{Q_{\mathrm{massique,S}}\simeq 1{,}67\times10^3\,\mathrm{mAh\,g^{-1}}}
$$

À $550\,\mathrm{mA}$, la durée ramenée à un gramme s’obtient comme en Q7.

$$
\frac{\Delta t_{\mathrm{Li-S}}}{m_{\mathrm S}}=\frac{Q_{\mathrm{massique,S}}}{I}
$$

$$
\boxed{\frac{\Delta t_{\mathrm{Li-S}}}{m_{\mathrm S}}\simeq 3{,}0\,\mathrm{h\,g^{-1}}}
$$

Le quotient des deux capacités massiques vaut environ 5,6, et le même facteur s’applique aux durées par gramme au courant choisi. Cette comparaison porte sur **un gramme de soufre actif** et **un gramme de matière active lithium-ion**. Pour passer à l’autonomie d’un téléphone, il faudrait la capacité de la batterie complète au courant considéré. La durée de vie en cycles intervient aussi dans le choix de la technologie.

## Bilan

- **Trajectoire.** Poser le bilan des forces, intégrer deux fois avec les conditions initiales, puis éliminer le temps. Pour viser un point donné, utiliser ses deux coordonnées et vérifier que la vitesse obtenue est réelle.
- **Énergie et acoustique.** Pour mesurer une perte au rebond, comparer les deux paliers d’énergie mécanique. Pour comparer deux niveaux du même son, former le quotient des intensités avant de prendre le logarithme.
- **Synthèse.** Partir des coefficients stœchiométriques et des quantités initiales pour identifier le réactif limitant. Il donne à la fois la quantité maximale de produit et, par l’intermédiaire de la réaction de lavage, la quantité de base nécessaire.
- **Pile.** Équilibrer masse et charge dans les demi-équations, suivre les électrons dans le circuit extérieur et les ions dans l’électrolyte. Pour une autonomie donnée à courant constant, garder les unités de charge et de courant cohérentes.
