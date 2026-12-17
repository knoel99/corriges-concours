# Bac technologique STL — Mathématiques (septembre) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e0f52cdc291f9b5e2ce7233948bd45f5e7812e4b#diff-18918ebf8e21956522722ac0e2d6cdb919116436924ca207409f983c5a74aa3b) |

## Présentation du sujet

Épreuve d'enseignement de spécialité **Physique-Chimie et Mathématiques** de la filière Sciences et technologies de laboratoire (STL), session de septembre 2024 (mercredi 11 septembre 2024, durée 3 h, calculatrice avec mode examen actif autorisée). Notation : **Physique-Chimie 14/20**, **Mathématiques 6/20**. Le sujet comporte quatre exercices, tous obligatoires, et un document réponse DR1 (page 9) à rendre avec la copie :

- **Exercice 1 — Le pentaoxyde de diazote** (5 points, physique-chimie et mathématiques) : cinétique d'une décomposition (ordre 0 écarté, ordre 1 compatible avec les mesures), détermination de la constante de vitesse à partir de la pente de la droite de DR1, équation différentielle $y' + ky = 0$, temps de demi-réaction ;
- **Exercice 2 — Vitesse de sédimentation d'une hématie** (6 points, physique-chimie) : seconde loi de Newton avec frottement linéaire et poussée d'Archimède, vitesse limite, ordre de grandeur de la durée de sédimentation, intérêt de l'ultracentrifugation ;
- **Exercice 3 — Questions indépendantes de mathématiques** (4 points) : image d'un nombre par une exponentielle, équation en logarithme, recherche de primitives et calcul d'une intégrale ;
- **Exercice 4 — Les éthylotests** (5 points, physique-chimie) : oxydoréduction (permanganate puis dichromate), nombres d'oxydation, demi-équations électroniques et stœchiométrie du test au seuil de 0,50 g·L⁻¹ d'alcoolémie.

**Difficulté et longueur** : épreuve très abordable, guidée pas à pas ; les questions de calcul direct (Ex1 Q1, Q10 ; Ex2 Q6, Q7 ; Ex3 en entier ; Ex4 Q7 à Q9) rapportent vite des points et ne doivent rien laisser passer.

## Exercice 1 — Le pentaoxyde de diazote (5 points)

### Q1
#### Solution
La quantité initiale de pentaoxyde de diazote s'obtient par la masse molaire moléculaire $M(N_2O_5) = 2M(N) + 5M(O)$ :

$$M(N_2O_5) = 2\times 14 + 5\times 16 = 108\ \text{g}\cdot\text{mol}^{-1}$$

$$
\begin{aligned}
n_0 &= \frac{m}{M(N_2O_5)} \\
&= \frac{4{,}4}{108}\ \text{mol} \\
&\approx 4{,}07\times 10^{-2}\ \text{mol} \\
&= 40{,}7\ \text{mmol}
\end{aligned}
$$

Le réacteur a un volume $V = 1{,}0$ L, donc :

$$[\mathrm{N_2O_5}]_0 = \frac{n_0}{V} \approx \frac{40{,}7\ \text{mmol}}{1{,}0\ \text{L}} \approx 41\ \text{mmol}\cdot\text{L}^{-1}$$

### Q2
#### Solution
Pour une cinétique d'ordre 0, la vitesse volumique de disparition est constante au cours du temps : la concentration $[\mathrm{N_2O_5}]_t$ décroîtrait donc **linéairement** (les points expérimentaux seraient alignés sur une droite décroissante).

Or les points de la page 2 **ne sont pas alignés**. Sur deux intervalles de 16 min, la concentration passe d'environ 41 à 16 mmol·L⁻¹ entre 0 et 16 min, puis d'environ 7,5 à 2,8 mmol·L⁻¹ entre 28 et 44 min. La baisse est donc bien plus rapide au début.

**L'hypothèse d'ordre 0 est donc écartée** : la vitesse de disparition n'est pas constante.

### Q3
#### Solution
Avec $f(t) = 41\times e^{-kt}$, la fonction est dérivable sur $[0\,;\,44]$ et :

$$
\begin{aligned}
f'(t) &= 41\times(-k)\,e^{-kt} \\
&= -k\times 41\,e^{-kt} \\
&= -k\,f(t)
\end{aligned}
$$

donc $f'(t) + k\,f(t) = 0$ : **$f$ est bien solution de l'équation différentielle** $y' + ky = 0$.

De plus :

$$f(0) = 41\times e^{0} = 41$$

**La condition initiale est vérifiée.** Les solutions de l'équation sont de la forme $t\mapsto C e^{-kt}$, et la condition initiale impose $C=41$. La solution est donc unique.

### Q4
#### Solution
Pour tout $t$ de $[0\,;\,44]$, les deux facteurs de $f(t) = 41\,e^{-kt}$ sont strictement positifs. On peut donc appliquer la propriété du logarithme d'un produit.

$$\ln\bigl(f(t)\bigr) = \ln\bigl(41\,e^{-kt}\bigr) = \ln(41) + \ln\bigl(e^{-kt}\bigr)$$

Or $\ln\bigl(e^{-kt}\bigr) = -kt$, d'où :

$$\boxed{\ln\bigl(f(t)\bigr) = -kt + \ln(41)}$$

### Q5
#### Solution
D'après la question 4, si la cinétique est d'ordre 1, alors $\ln\bigl([\mathrm{N_2O_5}]_t\bigr) = -kt + \ln(41)$ : le logarithme de la concentration est une **fonction affine du temps**, dont la représentation graphique est une droite de coefficient directeur $-k$ et d'ordonnée à l'origine $\ln(41)$.

Sur le document réponse DR1 (page 9), les six points $(t\,;\,\ln[\mathrm{N_2O_5}]_t)$ sont **presque alignés** sur la droite décroissante tracée, d'ordonnée à l'origine voisine de $3{,}71$. **L'hypothèse d'une cinétique d'ordre 1 est donc compatible avec les données expérimentales.**

### Q6
#### Solution
Sur la droite de DR1, on choisit les points $A$ et $B$ d'abscisses respectives 12 et 28 min. À l'aide du quadrillage, on lit $y_A \approx 3{,}0$ et $y_B \approx 2{,}0$. On en déduit le coefficient directeur

$$
\begin{aligned}
a &= \frac{y_B-y_A}{t_B-t_A} \\
&\approx \frac{2{,}0-3{,}0}{28-12} \\
&= -0{,}0625\ \text{min}^{-1}.
\end{aligned}
$$

### Q7
#### Solution
D'après la question 4, le coefficient directeur de la droite représentant $\ln\bigl([\mathrm{N_2O_5}]_t\bigr)$ en fonction de $t$ vaut $-k$.

$$k = -a \approx 0{,}0625\ \text{min}^{-1}$$

$$\boxed{k \approx 0{,}063\ \text{min}^{-1}}$$

### Q8
#### Solution
La concentration initiale est exprimée en mmol·L⁻¹. L'ordonnée cherchée sur DR1 est donc

$$
\begin{aligned}
\ln\left(\frac{[\mathrm{N_2O_5}]_0}{2}\right)
&= \ln\left(\frac{41}{2}\right) \\
&= \ln(20{,}5) \\
&\approx 3{,}02.
\end{aligned}
$$

**Résolution graphique de $f(t) = 20{,}5$ sur DR1.** On trace l'horizontale d'ordonnée $3{,}02$, juste au-dessus de la graduation $3{,}00$, jusqu'à la droite. De ce point, on abaisse la verticale sur l'axe des temps. On lit, un peu avant la graduation 12,

$$\boxed{t \approx 11{,}5\ \text{min}}$$

Les deux traits de construction doivent rester visibles sur DR1.

### Q9
#### Solution
Le temps de demi-réaction $t_{1/2}$ est défini par $f(t_{1/2}) = \dfrac{[\mathrm{N_2O_5}]_0}{2}$, c'est-à-dire $f(t_{1/2}) = \dfrac{41}{2} = 20{,}5$ :

$$[\mathrm{N_2O_5}]_0\times e^{-k\,t_{1/2}} = \frac{[\mathrm{N_2O_5}]_0}{2}$$

En divisant par $[\mathrm{N_2O_5}]_0 > 0$ :

$$e^{-k\,t_{1/2}} = \frac{1}{2}$$

En appliquant ln :

$$-k\,t_{1/2} = \ln\left(\frac{1}{2}\right) = -\ln(2)$$

$$\boxed{t_{1/2} = \frac{\ln(2)}{k}}$$

### Q10
#### Solution
Avec $k \approx 0{,}063\ \text{min}^{-1}$ et $\ln(2) \approx 0{,}693$ :

$$t_{1/2} = \frac{\ln(2)}{k} \approx \frac{0{,}693}{0{,}063} \approx 11\ \text{min}$$

**Le temps de demi-réaction vaut environ 11 min.**

### Q11
#### Solution
À la question 8, la résolution graphique de $f(t) = 20{,}5$ sur DR1 donne $t \approx 11{,}5$ min. À la question 10, le calcul avec $k \approx 0{,}063\ \text{min}^{-1}$ donne $t_{1/2} \approx 11$ min.

Or $20{,}5 = \dfrac{41}{2} = \dfrac{[\mathrm{N_2O_5}]_0}{2}$ : le temps cherché à la question 8 **est** le temps de demi-réaction. **Les deux résultats sont compatibles** compte tenu de la précision de la lecture graphique et de la valeur approchée de $k$.

## Exercice 2 — Vitesse de sédimentation d'une hématie (6 points)

### Q1
#### Solution
La troisième force est **le poids** $\vec{P}$ de l'hématie (action de la Terre, modélisée par le champ de pesanteur $\vec{g} = g\,\vec{k}$, vertical descendant) :

$$\vec{P} = m\,\vec{g} = m\,g\,\vec{k}$$

C'est lui qui est à l'origine de la chute.

### Q2
#### Solution
Seconde loi de Newton appliquée au point matériel $G$ de masse $m$, dans le référentiel terrestre supposé galiléen :

$$m\,\vec{a} = \vec{P} + \vec{F_f} + \vec{P_A}$$

soit, avec $\vec{P} = m\,g\,\vec{k}$, $\vec{F_f} = -k\,\vec{v}$ et $\vec{P_A} = -\dfrac{4}{3}\pi r^3 \mu_P\, g\,\vec{k}$ :

$$\boxed{m\,\vec{a} = m\,g\,\vec{k} - k\,\vec{v} - \frac{4}{3}\pi r^3\,\mu_P\, g\,\vec{k}}$$

### Q3
#### Solution
En régime permanent, la chute est rectiligne et la norme de la vitesse est constante ($v = v_{lim}$), donc le vecteur vitesse est constant et **l'accélération est nulle** : $\vec{a} = \vec{0}$.

La relation de la question 2 se simplifie en un équilibre des forces :

$$\boxed{\vec{P} + \vec{F_f} + \vec{P_A} = \vec{0}}$$

### Q4
#### Solution
L'axe $(O,\vec{k})$ est vertical **dirigé vers le bas** ; le mouvement est une chute, donc $\vec{v} = v\,\vec{k}$ avec $v > 0$.

- **Poids** : dirigé vers le bas, dans le sens de $\vec{k}$ : coordonnée $+m\,g$ ;
- **Poussée d'Archimède** : $\vec{P_A} = -\dfrac{4}{3}\pi r^3 \mu_P\, g\,\vec{k}$, dirigée vers le haut : coordonnée $-\dfrac{4}{3}\pi r^3\,\mu_P\, g$ ;
- **Frottement fluide** : $\vec{F_f} = -k\,\vec{v} = -k\,v\,\vec{k}$, opposé au mouvement donc vers le haut : coordonnée $-k\,v$ (soit $-k\,v_{lim}$ en régime permanent).

### Q5
#### Solution
Schéma sans souci d'échelle, en projection sur l'axe vertical (hématie modélisée par le point $G$, chute vers le bas) :

```text
        ↑  P_A  (poussée d'Archimède)
        │
        ↑  F_f  (frottement fluide)
        │
        ● G     (hématie)
        │
        ↓  P    (poids)
```

Légende : le poids $\vec{P}$ part du point $G$ vers le bas ; la poussée d'Archimède $\vec{P_A}$ et le frottement $\vec{F_f}$ partent de $G$ vers le haut. En régime permanent, d'après la question 3, le poids est opposé à la somme des deux autres forces.

$$\vec{P} = -\bigl(\vec{F_f} + \vec{P_A}\bigr)$$

### Q6
#### Solution
On remplace chaque grandeur par sa valeur dans l'expression donnée :

$$v_{lim} = \frac{4\pi r^3\, g\,(\mu_H - \mu_P)}{3k}$$

$$v_{lim} = \frac{4\pi\times\left(2{,}0\times 10^{-6}\right)^3\times 9{,}8\times(1300 - 1060)}{3\times 4{,}9\times 10^{-8}}\ \text{m}\cdot\text{s}^{-1}$$

Avec $r^3 = \left(2{,}0\times 10^{-6}\ \text{m}\right)^3 = 8{,}0\times 10^{-18}\ \text{m}^3$ et $\mu_H - \mu_P = 240\ \text{kg}\cdot\text{m}^{-3}$ :

$$v_{lim} = \frac{4\pi\times 8{,}0\times 10^{-18}\times 9{,}8\times 240}{1{,}47\times 10^{-7}}\ \text{m}\cdot\text{s}^{-1}$$

$$v_{lim} \approx \frac{2{,}36\times 10^{-13}}{1{,}47\times 10^{-7}}\ \text{m}\cdot\text{s}^{-1}$$

$$\boxed{v_{lim} \approx 1{,}6\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}}$$

(valeur cohérente avec l'ordre de grandeur $2\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$ pris pour la suite).

### Q7
#### Solution
À vitesse limite constante, le mouvement est rectiligne uniforme. Pour la suite, l'énoncé impose de prendre $v_{lim} = 2\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$.

$$d = v_{lim}\times\Delta t = 2\times 10^{-6}\times 3600\ \text{m}$$

$$\boxed{d = 7{,}2\times 10^{-3}\ \text{m} = 7{,}2\ \text{mm}}$$

(1 h = 3600 s).

### Q8
#### Solution
En 1 h, une hématie ayant atteint sa vitesse limite parcourt environ 7,2 mm. Cette distance est **du même ordre de grandeur que les 5 mm** indiqués pour une mesure avec une incertitude minimale.

**La durée d'examen $\tau = 1$ h est donc pertinente** : les hématies ont le temps de sédimenter suffisamment pour que la hauteur de plasma soit mesurable avec précision.

### Q9
#### Solution
D'après l'expression donnée, la vitesse limite d'ultracentrifugation est **proportionnelle à $a$** :

$$v_{lim,u} = \frac{4\pi r^3\, a\,(\mu_H - \mu_P)}{3k}$$

Plus la norme $a$ de l'accélération est grande, plus $v_{lim,u}$ est grande : les hématies sédimentent plus vite. À distance à parcourir fixée (5 mm), la durée nécessaire est donc **d'autant plus courte que $a$ est grand** : l'ultracentrifugation permet de **réduire la durée de l'examen** tout en conservant une mesure exploitable.

## Exercice 3 — Questions indépendantes de mathématiques (4 points)

### Q1
#### Solution
On remplace $x$ par 0 dans l'expression de $f$, en se rappelant que $e^0 = 1$ :

$$
\begin{aligned}
f(0) &= 3\,e^{5\times 0} + 1 \\
&= 3\,e^{0} + 1 \\
&= 3\times 1 + 1
\end{aligned}
$$

$$\boxed{f(0) = 4}$$

### Q2
#### Solution
Sur l'intervalle $\left]-\dfrac{1}{2}\,;\,+\infty\right[$, on a $2x + 1 > 0$, donc le logarithme est bien défini. Pour tout réel strictement positif $a$, $\ln(a) = 7$ équivaut à $a = e^{7}$ :

$$
\begin{aligned}
\ln(2x+1) = 7 &\iff 2x + 1 = e^{7} \\
&\iff 2x = e^{7} - 1 \\
&\iff x = \frac{e^{7} - 1}{2}
\end{aligned}
$$

Comme $e^{7} > e^0 = 1$, la solution $x = \dfrac{e^{7}-1}{2} > 0$ appartient bien à $\left]-\dfrac{1}{2}\,;\,+\infty\right[$. **L'équation admet une unique solution** :

$$\boxed{x = \frac{e^{7} - 1}{2} \approx 548}$$

### Q3
#### Solution
On choisit pour primitives respectives de $x^2$ et de $x$ les fonctions $x\mapsto \dfrac{x^3}{3}$ et $x\mapsto \dfrac{x^2}{2}$. En multipliant la première par 9 et la seconde par 10, puis en les additionnant, on obtient la fonction $G$ définie sur $\mathbb{R}$ par

$$\boxed{G(x) = 3x^3 + 5x^2}$$

Elle est dérivable sur $\mathbb{R}$ et $G'(x) = 9x^2 + 10x = g(x)$ : **c'est une primitive de $g$ sur $\mathbb{R}$** (les primitives générales s'en déduisent en ajoutant une constante).

### Q4
#### Solution
$F$ étant une primitive de $f$ sur $\mathbb{R}$, le théorème fondamental de l'analyse donne :

$$\int_0^1 f(x)\,dx = \bigl[F(x)\bigr]_0^1 = F(1) - F(0)$$

$$
\begin{aligned}
F(1) &= 1^3 + 7\times 1 = 8 \\
F(0) &= 0^3 + 7\times 0 = 0
\end{aligned}
$$

$$\boxed{\int_0^1 f(x)\,dx = 8 - 0 = 8}$$

## Exercice 4 — Les éthylotests (5 points)

### Q1
#### Solution
L'équation de la transformation fait apparaître des **ions hydrogène $H^+(aq)$ parmi les réactifs**.

$$4\ \mathrm{MnO_4^-(aq)} + 12\ \mathrm{H^+(aq)} + 5\ \mathrm{CH_3CH_2OH(aq)} \rightarrow 4\ \mathrm{Mn^{2+}(aq)} + 11\ \mathrm{H_2O(l)} + 5\ \mathrm{CH_3COOH(aq)}$$

La réaction consomme 12 ions $H^+$ pour 4 ions permanganate. **L'acide sulfurique fournit les ions $H^+$ nécessaires** à l'oxydation de l'éthanol selon cette équation.

### Q2
#### Solution
Les ions permanganate $\mathrm{MnO_4^-(aq)}$ sont **violets**. Lors d'un test positif, ils sont totalement consommés. Les ions manganèse $\mathrm{Mn^{2+}(aq)}$ et l'acide éthanoïque formés sont **incolores**.

**La teinte passe du violet à l'incolore** : la couleur violette de la solution disparaît.

### Q3
#### Solution
**Dans l'ion manganèse** $\mathrm{Mn^{2+}}$, ion monoatomique, le nombre d’oxydation (n.o.) du manganèse est égal à la charge de l'ion exprimée en unités de charge élémentaire.

$$\text{n.o.}(\mathrm{Mn}) = +2$$

**Dans l'ion permanganate** $\mathrm{MnO_4^-}$, en notant $x$ le n.o. du manganèse et sachant que l'oxygène y est à $-2$, on écrit que la somme des nombres d'oxydation des atomes est égale à la charge de l'ion exprimée en unités de charge élémentaire.

$$x + 4\times(-2) = -1$$

$$x = -1 + 8 = +7$$

### Q4
#### Solution
Au cours d'un test positif, le manganèse passe du n.o. $+7$ (dans $\mathrm{MnO_4^-}$) au n.o. $+2$ (dans $\mathrm{Mn^{2+}}$) : **son nombre d'oxydation diminue**, l'élément manganèse **capte des électrons**.

**Il s'agit d'une réduction** : l'ion permanganate est l'oxydant du couple $\mathrm{MnO_4^-(aq)}/\mathrm{Mn^{2+}(aq)}$.

### Q5
#### Solution
Les cristaux jaunes de dichromate de potassium contiennent les ions dichromate $\mathrm{Cr_2O_7^{2-}}$, **jaunes**, oxydant du couple $\mathrm{Cr_2O_7^{2-}(aq)}/\mathrm{Cr^{3+}(aq)}$.

Au contact de l'éthanol (le réducteur), les ions dichromate sont réduits en ions chrome(III) $\mathrm{Cr^{3+}(aq)}$, qui sont **verts** (l'équation de la transformation est donnée page 8).

**Le changement de coloration du jaune au vert traduit la réduction des ions dichromate par l'éthanol expiré** : plus la coloration verte progresse dans le tube, plus la quantité d'éthanol dans l'air expiré est grande.

### Q6
#### Solution
Dans la transformation, l'ion dichromate est réduit en ion chrome(III). On écrit la demi-équation électronique en équilibrant les atomes de chrome, l'oxygène et l'hydrogène par l'eau et les ions $H^+$, puis les charges par les électrons :

$$\mathrm{Cr_2O_7^{2-}(aq)} + 14\ \mathrm{H^+(aq)} + 6\ e^- = 2\ \mathrm{Cr^{3+}(aq)} + 7\ \mathrm{H_2O(l)}$$

Vérification des charges : à gauche $-2 + 14 - 6 = +6$ ; à droite $2\times(+3) = +6$. On retrouve la stœchiométrie de l'équation globale (2 ions dichromate captent $2\times 6 = 12$ électrons, que libèrent les 3 molécules d'éthanol à raison de 4 électrons chacune).

### Q7
#### Solution
D'après les données de l'énoncé, une alcoolémie de $0{,}50\ \text{g}\cdot\text{L}^{-1}$ correspond à une concentration massique de l'éthanol dans l'air expiré de $0{,}25\ \text{mg}\cdot\text{L}^{-1}$.

Pour un litre d'air expiré, la masse d'éthanol est $m_1 = 0{,}25\ \text{mg} = 2{,}5\times 10^{-4}\ \text{g}$, d'où :

$$n_1 = \frac{m_1}{M_1} = \frac{2{,}5\times 10^{-4}}{46{,}0}\ \text{mol}$$

$$\boxed{n_1 \approx 5{,}4\times 10^{-6}\ \text{mol}}$$

### Q8
#### Solution
D'après l'équation de la transformation :

$$2\ \mathrm{Cr_2O_7^{2-}(aq)} + 3\ \mathrm{CH_3CH_2OH(aq)} + 16\ \mathrm{H^+(aq)} \rightarrow 4\ \mathrm{Cr^{3+}(aq)} + 3\ \mathrm{CH_3COOH(aq)} + 11\ \mathrm{H_2O(l)}$$

les réactifs consommés le sont dans la proportion $\dfrac{n_2}{n_1} = \dfrac{2}{3}$ (stœchiométrie : 2 ions dichromate pour 3 molécules d'éthanol). Donc :

$$n_2 = \frac{2}{3}\times n_1 \approx \frac{2}{3}\times 5{,}4\times 10^{-6}\ \text{mol}$$

$$\boxed{n_2 \approx 3{,}6\times 10^{-6}\ \text{mol}}$$

### Q9
#### Solution
Une mole de dichromate de potassium $\mathrm{K_2Cr_2O_7}$ apporte une mole d'ions $\mathrm{Cr_2O_7^{2-}}$. La quantité minimale de sel est donc $n_2$.

$$m_2 = n_2\times M_2 \approx 3{,}6\times 10^{-6}\times 294\ \text{g}$$

$$m_2 \approx 1{,}1\times 10^{-3}\ \text{g} = 1{,}1\ \text{mg}$$

**Il faut environ 1,1 mg de dichromate de potassium** dans le tube pour détecter une alcoolémie au seuil limite de 0,50 g·L⁻¹.

## Bilan

- **Exercice 1 (cinétique, 5 points)** : l'alignement ou non des points expérimentaux teste l'ordre 0 ; l'alignement des points $(t\,;\ln[\mathrm{N_2O_5}]_t)$ teste l'ordre 1, dont le modèle est $f(t) = [\mathrm{N_2O_5}]_0\,e^{-kt}$. Le coefficient directeur de la droite de DR1 vaut $-k \approx -0{,}063\ \text{min}^{-1}$ ; le temps de demi-réaction vaut $t_{1/2} = \ln(2)/k \approx 11$ min, valeur compatible avec les 11,5 min lues sur DR1 en résolvant $f(t) = [\mathrm{N_2O_5}]_0/2$.
- **Exercice 2 (mécanique, 6 points)** : bilan des forces (poids, poussée d'Archimède, frottement linéaire), seconde loi de Newton $m\vec{a} = \vec{P} + \vec{F_f} + \vec{P_A}$, simplifiée en $\vec{P} + \vec{F_f} + \vec{P_A} = \vec{0}$ en régime permanent ; $v_{lim} \approx 1{,}6\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$. Avec la valeur de $2\times 10^{-6}\ \text{m}\cdot\text{s}^{-1}$ imposée ensuite, on obtient 7,2 mm en 1 h, du même ordre de grandeur que les 5 mm visés. L'ultracentrifugation accélère la sédimentation car $v_{lim,u}$ est proportionnelle à $a$.
- **Exercice 3 (maths, 4 points)** : $f(0) = 4$ ; $\ln(2x+1) = 7$ a pour unique solution $x = (e^7 - 1)/2$ ; une primitive de $g(x) = 9x^2 + 10x$ est $G(x) = 3x^3 + 5x^2$ ; $\displaystyle\int_0^1 (3x^2+7)\,dx = 8$.
- **Exercice 4 (chimie, 5 points)** : l'acide sulfurique fournit les ions $H^+$ consommés ; violet → incolore (permanganate réduit, n.o. du manganèse de +7 à +2 : réduction) ; jaune → vert (dichromate réduit en chrome(III), demi-équation $\mathrm{Cr_2O_7^{2-}} + 14\,H^+ + 6\,e^- = 2\,\mathrm{Cr^{3+}} + 7\,H_2O$) ; au seuil de 0,50 g·L⁻¹ : $n_1 \approx 5{,}4\times 10^{-6}$ mol d'éthanol par litre d'air, $n_2 = \frac{2}{3}n_1 \approx 3{,}6\times 10^{-6}$ mol de dichromate, soit $m_2 \approx 1{,}1$ mg de dichromate de potassium.
