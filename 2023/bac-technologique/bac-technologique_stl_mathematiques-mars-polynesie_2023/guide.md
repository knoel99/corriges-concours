# Bac technologique STL — Mathématiques (mars) — Polynésie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aff5a42082b564365a5cc2edc5f38a9ee212c258#diff-15b1aed45d5985cfde6a4c4b1bf8e45968bd917f4e5092352af12e6fe56d7f8d) |

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-chimie et mathématiques » du baccalauréat technologique STL, session 2023, Polynésie (mars), épreuve 23-TLPCMAPO1 : 3 h, coefficient 16, calculatrice autorisée avec mode examen actif ou sans mémoire (type collège). Physique-chimie : 14/20 points ; mathématiques : 6/20.

**Découpage et notions mobilisées — 34 questions** :

- **Exercice 1 (Q1–Q8, 4 points, physique-chimie et mathématiques)** : chute verticale d'une bille dans une huile alimentaire. Lecture d'une courbe $v(t)$, bilan des forces, deuxième loi de Newton, équation différentielle linéaire du premier ordre $y' = -27{,}7y + 9{,}81$, résolution, condition initiale, limite, analyse critique du modèle. C'est le seul exercice où les mathématiques et la physique dialoguent : on y retrouve exactement le programme de maths (équations différentielles $y' = ay + b$, limites d'exponentielles) au service d'un modèle physique.
- **Exercice 2 (Q1–Q10, 6 points, physique-chimie)** : silicium et molécules (théorie VSEPR, chiralité, groupes caractéristiques, règles de Cahn, Ingold et Prelog), puis cellule photovoltaïque (caractéristique d'une source réelle, puissance maximale, lecture d'un programme Python, rendement).
- **Exercice 3 (Q1–Q5, 4 points, mathématiques)** : étude complète de $f(x) = x\,e^{0{,}02x} - 10\,000$ sur $[0\,;\,+\infty[$ — limite, dérivée, variations, vérité d'une affirmation, choix d'un algorithme Python.
- **Exercice 4 (Q1–Q11, 6 points, physique-chimie)** : pile Daniell (polarité, demi-équations, pont salin, réactif limitant, capacité), pile alcaline Power+ (durée de fonctionnement, capacité), bloc de piles et performances d'une voiture télécommandée (autonomie, bilan d'énergie).

**Difficulté et gestion du temps** : sujet équilibré, très accessible si l'on reste méthodique. Les questions de cours (exercice 2, Q1, Q2, Q4 et Q7, puis exercice 4, Q1 à Q3, Q6 et Q7) rapportent vite des points et ne demandent aucun calcul : les traiter d'abord. Les applications numériques (exercice 2, Q8 et Q10, puis exercice 4, Q4, Q5 et Q8 à Q11) exigent de soigner les unités et les chiffres significatifs. Les questions graphiques (exercice 1, Q2 et Q8, puis exercice 4, Q8 et Q9) se lisent avec précision : plateau, ordonnée, chute brutale. Enfin, dans l'exercice 3, Q4 (affirmation à juger) et Q5 (choix d'algorithme) sont des classiques de l'épreuve : un contre-exemple suffit pour l'une, une comparaison des quatre fonctions pour l'autre.

## Exercice 1 — Chute verticale dans un fluide visqueux

Cette partie confronte un modèle théorique (deuxième loi de Newton) à une expérience (pointage vidéo). **Rappel de cours** : dans un référentiel galiléen, $\sum \vec{F} = m\vec{a}$ ; pour une équation différentielle $y' = a\,y + b$ ($a \neq 0$), les solutions sont $y(t) = C\,e^{at} - \frac{b}{a}$, et la condition initiale fixe $C$. Une vitesse limite apparaît quand l'accélération s'annule, c'est-à-dire quand la résultante des forces s'annule.

### Q1

> [!INDICATION]
> Comparez l'allure de la courbe expérimentale à celle qu'imposerait une chute libre, où la vitesse serait proportionnelle au temps.

> [!INDICATION]
> Regardez ce qui se passe pour $t$ grand : la courbe continue-t-elle de monter ?

#### Solution

En chute libre, la bille ne subirait que son poids et sa vitesse vérifierait $v(t) = g\,t$ : elle croîtrait linéairement, sans borne. Or la figure 1 montre une croissance qui s'arrête : à partir de $t \approx 0{,}15$ s, les points forment un plateau horizontal (régime permanent), et la vitesse se stabilise autour de 0,28 m·s⁻¹.

La vitesse cessant d'augmenter, la résultante des forces finit par s'annuler : le fluide exerce sur la bille une force de frottement qui compense le poids. **La chute n'est donc pas libre.**

> [!METHODE]
> Pour une chute verticale **sans vitesse initiale** dans un champ de pesanteur uniforme, la chute libre impose $v(t)=gt$. Un plateau de vitesse indique que d'autres forces interviennent.

### Q2

> [!INDICATION]
> En régime permanent, la vitesse est constante : c'est l'ordonnée du plateau.

#### Solution

En régime permanent, la vitesse est constante : on lit l'ordonnée du plateau de la figure 1.

$$\boxed{v_{\text{lim}} \approx 0{,}28\ \mathrm{m\cdot s^{-1}}}$$

Une petite graduation verticale vaut 0,01 m·s⁻¹. À partir de 0,15 s environ, les points oscillent autour de 0,28 m·s⁻¹, juste en dessous de 0,30 m·s⁻¹.

> [!PIEGE]
> Ne pas confondre la valeur du plateau avec la valeur asymptotique du modèle théorique (0,354 m·s⁻¹) : la question demande une **lecture graphique**, pas un calcul.

### Q3

> [!INDICATION]
> Faites le bilan des forces : l'énoncé ne modélise qu'une action du fluide, le frottement visqueux.

> [!INDICATION]
> Écrivez la deuxième loi de Newton sous forme vectorielle, sans projeter encore.

#### Solution

Dans le référentiel du laboratoire supposé galiléen, le système {bille} de masse $m$ est soumis à deux forces : son poids $\vec{P} = m\vec{g}$ et la force de frottement fluide $\vec{f} = -6\pi\eta r\,\vec{v}$. La deuxième loi de Newton s'écrit :

$$m\,\vec{a} = \vec{P} + \vec{f}$$

soit, en explicitant les forces :

$$m\,\vec{a} = m\,\vec{g} - 6\pi\eta r\,\vec{v}$$

> [!METHODE]
> Toujours écrire $\sum \vec{F} = m\vec{a}$ avant de projeter : on évite ainsi d'oublier une force ou de mélanger les signes.

### Q4

> [!INDICATION]
> L'axe $(Oy)$ est descendant : le poids est selon $+\vec{u_y}$, le frottement selon $-\vec{v}$, donc selon $-\vec{u_y}$ puisque la bille descend.

> [!INDICATION]
> La composante de l'accélération sur $(Oy)$ est $\frac{\mathrm{d}v}{\mathrm{d}t}$.

#### Solution

L'axe $(Oy)$ est vertical descendant, donc $\vec{g} = g\,\vec{u_y}$ et $\vec{v} = v(t)\,\vec{u_y}$ (la bille descend, $v > 0$ pour $t > 0$).

L'accélération vaut $\vec{a} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\vec{u_y}$. En projetant la relation de la question 3 sur $(Oy)$ :

$$m\,\frac{\mathrm{d}v}{\mathrm{d}t} = m\,g - 6\pi\eta r\,v$$

En divisant les deux membres par $m$ (non nul) :

$$\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{6\pi\eta r}{m}\,v + g$$

c'est-à-dire l'égalité demandée, le coefficient $\frac{6\pi\eta r}{m}$ étant positif.

> [!PIEGE]
> Si l'on orientait $(Oy)$ vers le haut, les projections du poids et du frottement changeraient de signe, tout comme celle de l'accélération, qui vaudrait alors $-\frac{\mathrm{d}v}{\mathrm{d}t}$. L'équation vérifiée par la valeur de la vitesse $v$ resterait la même.

### Étude mathématique de la vitesse

### Q5

> [!INDICATION]
> C'est une équation linéaire du premier ordre à second membre constant : cherchez d'abord les solutions de l'équation sans second membre, puis une solution particulière constante.

#### Solution

L'équation $(E)$ s'écrit $y' = -27{,}7\,y + 9{,}81$. L'équation homogène $y' = -27{,}7\,y$ a pour solutions $y_h(t) = C\,e^{-27{,}7t}$, avec $C$ réel quelconque.

Une solution particulière constante $y_p$ vérifie $0 = -27{,}7\,y_p + 9{,}81$, soit $y_p = \frac{9{,}81}{27{,}7}$.

L'ensemble des solutions de $(E)$ est la somme de la solution générale de l'équation homogène et d'une solution particulière :

$$\boxed{y(t) = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}}$$

avec $C \in \mathbb{R}$.

> [!METHODE]
> Pour $y'=ay+b$ avec $a\ne 0$, la solution générale est $y(t) = C\,e^{at} - \frac{b}{a}$. Ici $a = -27{,}7$ et $b = 9{,}81$, d'où immédiatement $y = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}$.

### Q6

> [!INDICATION]
> Utilisez la condition initiale pour déterminer la constante $C$, puis vérifiez que la fonction obtenue satisfait bien $(E)$ et $v(0) = 0$.

#### Solution

La condition $v(0) = 0$ impose $C + \frac{9{,}81}{27{,}7} = 0$, soit $C = -\frac{9{,}81}{27{,}7}$. L'unique solution vérifiant cette condition initiale est donc :

$$\boxed{v(t) = \frac{9{,}81}{27{,}7}\left(1 - e^{-27{,}7t}\right)}$$

Vérification : $v(0) = \frac{9{,}81}{27{,}7}(1 - 1) = 0$, et $v'(t) = 9{,}81\,e^{-27{,}7t}$ redonne bien $v' = -27{,}7\,v + 9{,}81$.

> [!PIEGE]
> La bille est lâchée sans vitesse initiale. C'est donc $v(0)$ qui est nul. L'équation donne au contraire $v'(0)=9{,}81\ \mathrm{m\cdot s^{-2}}$.

### Q7

> [!INDICATION]
> Utilisez la limite de $e^{-kt}$ quand $t \to +\infty$ pour $k > 0$.

#### Solution

Comme $27{,}7 > 0$, on a $\lim_{t\to+\infty} e^{-27{,}7t} = 0$, donc :

$$\boxed{\lim_{t\to+\infty} v(t) = \frac{9{,}81}{27{,}7} \approx 0{,}354\ \mathrm{m\cdot s^{-1}}}$$

### Analyse du modèle obtenu

### Q8

> [!INDICATION]
> Comparez les deux valeurs en termes d'ordre de grandeur, pas d'égalité exacte.

> [!INDICATION]
> Quelles actions le modèle a-t-il ignorées ? La valeur de $\eta$ est-elle certaine ?

#### Solution

La limite du modèle vaut environ $0{,}354$ m·s⁻¹ et l'estimation graphique $0{,}28$ m·s⁻¹. Ces deux valeurs sont du même ordre de grandeur (quelques $10^{-1}$ m·s⁻¹).

Le modèle surestime la vitesse mesurée d'environ 26 %. Deux hypothèses peuvent expliquer cet écart.

- **La poussée d'Archimède est négligée** dans le bilan des forces. Cette poussée verticale ascendante diminue le poids apparent de la bille et donc sa vitesse limite.
- **La viscosité retenue** ($\eta = 80$ mPa·s) est une valeur parmi les valeurs courantes, comprises entre 60 et 100 mPa·s. Comme $v_{\text{lim}} = \frac{mg}{6\pi\eta r}$ varie comme $1/\eta$, une huile de viscosité voisine de 100 mPa·s donnerait $v_{\text{lim}} \approx 0{,}28$ m·s⁻¹, très proche de la lecture graphique.

> [!METHODE]
> « Vérifier la cohérence de l'ordre de grandeur » : on ne cherche pas l'égalité, mais la puissance de dix. L'écart se justifie ensuite par les hypothèses simplificatrices du modèle.

#### Compléments de cours — Exercice 1 (modélisation et équations différentielles)

**Bilan des forces et deuxième loi de Newton.** Pour un système de masse constante dans un référentiel galiléen, $m\vec{a} = \sum \vec{F}$. La projection sur un axe judicieusement orienté transforme cette relation vectorielle en une équation scalaire. Ici, l'axe descendant $(Oy)$ conduit à $m\frac{\mathrm{d}v}{\mathrm{d}t} = mg - 6\pi\eta r\,v$, c'est-à-dire à une équation différentielle linéaire du premier ordre.

**Équation différentielle $y' = ay + b$.** Pour $a\ne 0$, la solution générale est $y(t) = C\,e^{at} - \frac{b}{a}$. La constante $C$ est fixée par la condition initiale.

Pour $a < 0$, la solution tend vers $-\frac{b}{a}$. Le temps caractéristique $\tau = -\frac{1}{a}$ donne l'ordre de grandeur de la durée du régime transitoire. Ici $\tau = \frac{1}{27{,}7} \approx 36$ ms, ce qui est cohérent avec le plateau observé dès 0,15 s.

**Vitesse limite.** Quand $t \to +\infty$, l'accélération tend vers 0 et la résultante des forces s'annule : $mg = 6\pi\eta r\,v_{\text{lim}}$, d'où $v_{\text{lim}} = \frac{mg}{6\pi\eta r}$. Une viscosité plus élevée donnerait donc une vitesse limite plus faible.

**Limites et croissances comparées.** $\lim_{t\to+\infty} e^{-kt} = 0$ pour $k > 0$ ; plus généralement, l'exponentielle l'emporte sur toute puissance : $x^n e^{\lambda x} \to +\infty$ pour $\lambda > 0$, et $x^n e^{\lambda x} \to 0$ pour $\lambda < 0$. Ces règles serviront aussi à l'exercice 3.

## Exercice 2 — Le silicium dans les molécules organiques et dans les panneaux photovoltaïques

Deux mondes se rencontrent : la chimie moléculaire (VSEPR, stéréochimie, groupes caractéristiques) et la physique des semi-conducteurs (caractéristique d'un générateur, rendement). **Rappel de cours** : un atome central lié à $n$ atomes et portant $m$ doublets non liants a pour type $\mathrm{AX_nE_m}$ ; les géométries usuelles sont linéaire, triangulaire plane, tétraédrique, coudée, pyramidale à base triangulaire. Un atome tétraédrique est un centre stéréogène s'il porte quatre groupes différents. Le rendement d'une cellule est le rapport de la puissance électrique produite à la puissance lumineuse reçue.

### Silicium et structure spatiale de molécules

### Q1

> [!INDICATION]
> Comptez les doublets liants et les doublets non liants autour du silicium ; en déduire le type VSEPR $\mathrm{AX_nE_m}$.

> [!INDICATION]
> Comparez avec la géométrie d'un atome de carbone lié à quatre atomes.

#### Solution

Dans la molécule de trichlorosilane $\mathrm{SiHCl_3}$, l'atome de silicium est lié à quatre atomes (un H et trois Cl) par quatre doublets liants, et ne porte aucun doublet non liant. Le type VSEPR est donc $\mathrm{AX_4E_0}$ : la répulsion entre quatre doublets liants impose une géométrie **tétraédrique**, avec des angles de liaison voisins de 109,5°.

C'est aussi la géométrie d'un atome de carbone formant quatre liaisons simples, comme dans le méthane. Le silicium, situé dans la même colonne que le carbone, partage d'ailleurs sa tétravalence.

> [!METHODE]
> Pour déterminer le type VSEPR, comptez les atomes directement liés à l'atome central et les doublets non liants de celui-ci. Une liaison multiple ne compte que pour une seule direction.

### Q2

> [!INDICATION]
> Cherchez si l'atome central porte quatre groupes différents, et si la molécule possède un plan de symétrie.

#### Solution

Une molécule est chirale si elle n'est pas superposable à son image dans un miroir. Ici, l'atome de silicium porte **trois atomes de chlore identiques** : il ne peut donc pas être un centre stéréogène. La molécule possède de plus des plans de symétrie (tout plan contenant l'axe Si–H et un atome de chlore échange les deux autres).

La molécule de trichlorosilane est donc **achirale**.

> [!PIEGE]
> La géométrie tétraédrique seule ne permet pas de conclure à la chiralité. Dans le cas du trichlorosilane, la présence d'un plan de symétrie suffit à trancher.

### Q3

> [!INDICATION]
> Repérez les atomes d'oxygène de A. Examinez les liaisons qu'ils forment et les atomes voisins pour identifier deux fonctions.

#### Solution

La molécule A comporte notamment :

- le groupe **hydroxyle** $\mathrm{-OH}$, porté par le carbone terminal de gauche ($\mathrm{HO{-}CH_2{-}}$) : fonction **alcool** (alcool primaire) ;
- le groupe **carbonyle** $\mathrm{C{=}O}$, dans la chaîne de droite ($\mathrm{-CH_2{-}C({=}O){-}CH_3}$) : fonction **cétone**.

> [!METHODE]
> « Repérer un groupe caractéristique » = isoler le motif d'atomes qui définit la famille de composés, puis nommer la fonction associée (alcool, aldéhyde, cétone, acide carboxylique, ester, amine, amide…).

### Q4

> [!INDICATION]
> Donnez la définition en deux conditions : géométrie de l'atome et nature de ses substituants.

#### Solution

Un atome de carbone asymétrique est un atome de carbone **tétraédrique** (lié à quatre atomes) qui porte **quatre groupes d'atomes tous différents**. Il constitue alors un centre stéréogène. L'échange de deux substituants inverse la configuration de ce centre. Si la molécule possède d'autres centres asymétriques, on peut ainsi obtenir un diastéréoisomère.

> [!PIEGE]
> Ne pas confondre « carbone asymétrique » (quatre groupes différents) et « carbone tétraédrique » (quatre liaisons simples) : un carbone peut être tétraédrique sans être asymétrique (exemple : le carbone du méthane).

### Q5

> [!INDICATION]
> Classez d'abord par le numéro atomique de l'atome directement lié au silicium ; en cas d'égalité, examinez les atomes suivants.

> [!INDICATION]
> Attention : le groupe de droite est lié au silicium **par son oxygène**.

#### Solution

On compare d'abord les **numéros atomiques des atomes directement liés** au silicium. L'oxygène ($Z=8$) est prioritaire sur le carbone ($Z=6$). Pour départager les trois carbones, on compare, par numéro atomique décroissant, leurs voisins autres que Si. La première différence fixe la priorité.

Sur le dessin, le carbone à l'extrémité du coin plein porte trois groupes méthyle. Il appartient donc à un groupe **tert-butyle**. Par ordre de priorité décroissante, on obtient les quatre groupes suivants.

1. $\mathrm{{-}O{-}CH_2{-}C({=}O){-}CH_3}$, lié au silicium par O.
2. $\mathrm{{-}CH_2OH}$, dont le premier C est lié à (O, H, H).
3. $\mathrm{{-}C(CH_3)_3}$, dont le premier C est lié à (C, C, C).
4. $\mathrm{{-}CH_3}$, dont le C est lié à (H, H, H).

Entre les trois derniers groupes, le premier voisin suffit à conclure puisque $Z(\mathrm{O})>Z(\mathrm{C})>Z(\mathrm{H})$.

> [!PIEGE]
> Dans la formule topologique, chaque extrémité de trait sans symbole désigne un carbone. Il faut compter les trois branches du groupe en avant du plan.

### Q6

> [!INDICATION]
> Dans une représentation de Cram, repérez le groupe de priorité 4 : est-il en coin plein (vers l'avant) ou en pointillé (vers l'arrière) ?

> [!INDICATION]
> Groupe 4 à l'arrière : le sens de parcours $1 \to 2 \to 3$ donne directement la configuration.

#### Solution

On applique la méthode utilisée pour un atome de carbone asymétrique. Dans la représentation de Cram, le groupe de priorité 4 ($\mathrm{-CH_3}$) est en **pointillé**, donc dirigé vers l'arrière : la configuration se lit directement sur la projection des trois autres groupes.

Les groupes 1, 2 et 3 se projettent respectivement en haut à droite, en haut à gauche et en bas à gauche (tert-butyle en avant). En parcourant $1 \to 2 \to 3$, on tourne dans le sens **antihoraire** ; le groupe 4 étant vers l'arrière, la configuration absolue de l'atome de silicium est :

$$\boxed{S}$$

> [!METHODE]
> Si le groupe 4 est à l'arrière, le parcours $1\to 2\to 3$ donne $R$ dans le sens horaire et $S$ dans le sens antihoraire. Si le groupe 4 pointe vers l'observateur, il faut inverser cette lecture une seule fois.

### Structure cristalline des cellules en silicium d’un panneau photovoltaïque

### Q7

> [!INDICATION]
> Une source idéale de tension délivre une tension indépendante de l'intensité. Que montre la caractéristique $U(I)$ du panneau ?

#### Solution

La caractéristique tension-intensité du panneau montre que la tension $U$ **diminue fortement quand l'intensité $I$ augmente** : elle passe d'environ 2,17 V à très faible intensité à 0,11 V pour $I = 0{,}536$ A. Une source idéale de tension délivrerait une tension constante, indépendante de l'intensité débitée.

La tension dépendant de l'intensité, on conclut que **ce n'est pas une source idéale de tension**.

> [!PIEGE]
> Ne pas confondre source idéale de tension ($U$ constant) et source idéale de courant ($I$ constant). La caractéristique du panneau n'est ni l'une ni l'autre : c'est une source réelle, dont la tension chute quand le courant augmente.

### Q8

> [!INDICATION]
> La puissance délivrée est le produit $U \times I$ : calculez-le pour les couples de mesures, ou lisez le maximum sur la courbe $P(U)$.

#### Solution

La puissance délivrée est $P_e = U \times I$. En calculant ce produit pour chaque couple de mesures (ou en lisant la courbe $P(U)$, dont le maximum est voisin de 0,8 W), le maximum est atteint pour :

$$U \approx 1{,}61\ \mathrm{V}$$

$$I \approx 0{,}496\ \mathrm{A}$$

soit :

$$\boxed{P_e \approx 0{,}80\ \mathrm{W}}$$

Les valeurs voisines donnent 0,77 W (1,806 V ; 0,427 A) et 0,69 W (1,905 V ; 0,364 A), nettement en dessous : le maximum est bien isolé.

> [!METHODE]
> Pour maximiser un produit de deux listes de mesures, calculer terme à terme (c'est ce que fait le programme de la question 9) est plus sûr qu'une lecture graphique : la précision est celle des mesures.

### Q9

> [!INDICATION]
> Cherchez l'instruction située dans la boucle `for` qui construit la liste `Pe`.

#### Solution

La ligne du programme qui calcule les valeurs successives de la puissance électrique est la ligne 9, à l'intérieur de la boucle :

```python
Pe.append(U[k]*I[k])
```

> [!PIEGE]
> La ligne 7 (`Pe=[]`) crée la liste vide, et la ligne 8 (`for k in range(len(U)):`) organise le parcours : seule la ligne 9 effectue le calcul demandé.

### Q10

> [!INDICATION]
> Le rendement est le rapport de la puissance électrique maximale à la puissance lumineuse reçue. La puissance reçue s'obtient en multipliant l'éclairement par l'aire de la cellule (attention aux unités).

#### Solution

L'aire de la cellule vaut :

$$
\begin{aligned}
S &= 9{,}7\ \mathrm{cm}\times 7{,}6\ \mathrm{cm}\\
  &= 73{,}72\ \mathrm{cm^2}\\
  &= 7{,}372\times 10^{-3}\ \mathrm{m^2}.
\end{aligned}
$$

La puissance lumineuse reçue, sous un éclairement énergétique de 900 W·m⁻², vaut :

$$
\begin{aligned}
P_{\text{reçue}} &= 900 \times 7{,}372\times 10^{-3}\ \mathrm{W}\\
                 &= 6{,}6348\ \mathrm{W}.
\end{aligned}
$$

Le rendement de la cellule est le rapport de la puissance électrique maximale à la puissance reçue :

$$
\begin{aligned}
\eta &= \frac{P_e}{P_{\text{reçue}}}\\
     &= \frac{1{,}61\times 0{,}496}{6{,}6348}\\
     &\approx 0{,}12.
\end{aligned}
$$

$$\boxed{\eta \approx 12\ \%}$$

Cette valeur tombe dans la plage 11–18 % des cellules **polycristallines (mc-Si)** ; elle est trop faible pour une cellule monocristalline (13–21 %) et trop élevée pour une cellule amorphe (6–8 %). La cellule est donc probablement une cellule polycristalline.

> [!METHODE]
> Un rendement se calcule toujours « utile / reçu » : ici puissance électrique produite / puissance lumineuse incidente. Convertir l'aire en m² avant de multiplier par l'éclairement en W·m⁻².

#### Compléments de cours — Exercice 2 (molécules et photovoltaïque)

**Théorie VSEPR.** Autour d'un atome central, les doublets (liants et non liants) se disposent de façon à minimiser leurs répulsions. Les types usuels : $\mathrm{AX_2}$ linéaire (180°), $\mathrm{AX_3}$ triangulaire plane (120°), $\mathrm{AX_4}$ tétraédrique (109,5°), $\mathrm{AX_3E}$ pyramidale à base triangulaire, $\mathrm{AX_2E_2}$ coudée. Le silicium, tétravalent comme le carbone, donne les mêmes géométries de base.

**Chiralité.** Une molécule est chirale si elle n'est pas superposable à son image miroir. Le cas le plus fréquent est celui d'un atome tétraédrique portant quatre groupes différents (centre stéréogène). La présence d'un plan de symétrie (molécule superposable à son miroir) suffit à établir l'achiralité : c'est le cas du trichlorosilane, dont trois substituants sont identiques.

**Groupes caractéristiques.** Les familles se reconnaissent à un motif : $\mathrm{-OH}$ (alcool), $\mathrm{C{=}O}$ (aldéhyde, cétone, acide, ester selon l'environnement), $\mathrm{C{=}C}$ (alcène), $\mathrm{-COOH}$ (acide carboxylique), $\mathrm{-COO{-}}$ (ester). Dans la molécule A, le groupe hydroxyle définit un alcool primaire et le groupe carbonyle en chaîne une cétone.

**Règles de Cahn, Ingold et Prelog.** Classement des substituants par numéro atomique décroissant de l'atome directement lié, puis, en cas d'égalité, couche par couche ; une liaison double compte comme deux liaisons et une liaison triple comme trois. La configuration absolue se lit en plaçant le groupe de priorité 4 vers l'arrière : sens horaire $1\to2\to3$ = $R$, antihoraire = $S$.

**Caractéristique d'un générateur.** Le modèle $U=E-rI$ avec $E$ et $r$ constants donnerait une droite. La caractéristique du panneau est courbe. Pour trouver son point de puissance maximale, on compare donc les produits $UI$ mesurés ou on lit le sommet de la courbe $P(U)$.

**Rendement d'une cellule.** $\eta = \frac{P_{\text{électrique max}}}{E_{\text{éclairement}} \times S}$ ; il dépend de la technologie : amorphe (6–8 %), polycristalline (11–18 %), monocristalline (13–21 %). La détermination de la technologie se fait donc par encadrement du rendement calculé.

## Exercice 3 — Étude d'une fonction (mathématiques)

Étude classique d'une fonction auxiliaire : limite, dérivée, variations, exploitation du tableau de variations pour juger une affirmation, puis lecture d'algorithme. **Rappel de cours** : limites d'un produit, dérivation d'un produit et d'une composée, signe d'un produit de facteurs et recherche de seuil.

### Q1

> [!INDICATION]
> Déterminez séparément la limite de chacun des facteurs du produit $x\,e^{0{,}02x}$.

#### Solution

Lorsque $x\to+\infty$, les deux facteurs $x$ et $e^{0{,}02x}$ tendent vers $+\infty$. Leur produit tend donc vers $+\infty$. Soustraire la constante $10\,000$ ne change pas cette limite.

$$\boxed{\lim_{x\to+\infty} f(x) = +\infty}$$

> [!METHODE]
> Commencez par examiner les limites des deux facteurs. Ici, elles suffisent pour conclure. Les croissances comparées seraient utiles pour un produit comme $x\,e^{-0{,}02x}$, où l'un des facteurs tend vers zéro et l'autre vers $+\infty$.

### Q2

> [!INDICATION]
> Le premier terme de $f$ est un produit. Appliquez $(uv)' = u'v + uv'$, avec $v(x) = e^{0{,}02x}$ (composée).

> [!INDICATION]
> Factorisez ensuite par $e^{0{,}02x}$ pour faire apparaître le facteur $(0{,}02x + 1)$.

#### Solution

Le premier terme de $f$ est le produit des fonctions $u(x) = x$ et $v(x) = e^{0{,}02x}$, dérivables sur $[0\,;\,+\infty[$. La dérivée de la constante $-10\,000$ est nulle. On applique donc la règle $(uv)' = u'v + uv'$.

$$f'(x) = 1 \cdot e^{0{,}02x} + x \cdot 0{,}02\,e^{0{,}02x}$$

soit, en factorisant par $e^{0{,}02x}$ :

$$\boxed{f'(x) = (0{,}02x + 1)\,e^{0{,}02x}}$$

L'énoncé de la question 2 (page 9) comporte une coquille. Il manque le $x$ dans l'exposant de l'exponentielle de la dérivée. La définition de $f$ et le programme Python donnent bien l'exposant $0{,}02x$.

> [!PIEGE]
> Le facteur $0{,}02$ dans la dérivée de $e^{0{,}02x}$ vient de la dérivation de l'exposant $0{,}02x$.

### Q3

> [!INDICATION]
> Étudiez le signe de chaque facteur de $f'(x)$ pour $x \geq 0$.

#### Solution

Pour tout $x \geq 0$, on a $0{,}02x + 1 \geq 1 > 0$ et $e^{0{,}02x} > 0$ : le produit est strictement positif. Donc $f'(x) > 0$ sur $[0\,;\,+\infty[$ et :

$$\boxed{f \text{ est strictement croissante sur } [0\,;\,+\infty[}$$

> [!METHODE]
> Une exponentielle est toujours strictement positive : le signe de $f'$ est donc celui du facteur affine $(0{,}02x + 1)$.

### Q4

> [!INDICATION]
> Une affirmation « tout $x$ de l'intervalle… » se réfute par un seul contre-exemple. Testez une valeur simple, par exemple $x = 1000$, et comparez $f(1000)$ à 0.

#### Solution

L'affirmation est **fausse**. Il suffit d'un contre-exemple : pour $x = 1000$,

$$f(1000) = 1000\,e^{20} - 10\,000$$

À la calculatrice, $f(1000) \approx 4{,}85\times 10^{11}>0$. Le nombre $1000$ appartient à l'intervalle considéré et son image est **strictement positive**.

> [!PIEGE]
> Le signe de $f(0)$ ne renseigne pas sur toutes les autres valeurs. Même pour une fonction strictement croissante, il faut vérifier qu'une image devient positive sur l'intervalle considéré.

### Q5

> [!INDICATION]
> Comparez ce que renvoie chaque fonction : une valeur de $f$, un entier, la dernière valeur calculée, ou le résultat d'un seul test.

#### Solution

La fonction qui convient est la fonction **B**.

- **A** renvoie $n\,e^{0{,}02n} - 10\,000$ pour $n = 0$, c'est-à-dire $f(0) = -10\,000$ : ce n'est pas un entier dont l'image est positive ;
- **B** part de $n=0$ et incrémente $n$ tant que $f(n)<0$. L'instruction `return n`, placée après la boucle, renvoie le premier entier vérifiant $f(n)\geq 0$. L'arrêt est assuré puisque $f(1000)>0$.
- **C** parcourt $n$ de 0 à 999 sans arrêt anticipé et renvoie la dernière valeur calculée, $f(999)$, et non l'entier cherché ;
- **D** n'effectue qu'un seul test (une instruction `if`, pas de boucle) : elle renvoie $n = 1$ sans avoir cherché.

$$\boxed{\text{La fonction B}}$$

On vérifie que $f(196)\approx -121{,}5$ et $f(197)\approx 129{,}5$. Comme $f$ est strictement croissante, le premier entier trouvé est bien **197**, et son image est strictement positive.

> [!METHODE]
> Pour un algorithme de recherche de seuil, la structure canonique est : initialiser, **boucler tant que** la condition n'est pas atteinte, incrémenter à chaque tour, renvoyer la variable de boucle. La boucle `while` de B est exactement cette structure.

#### Compléments de cours — Exercice 3 (analyse et algorithmique)

**Croissances comparées.** En $+\infty$, l'exponentielle domine toute puissance : pour $\lambda > 0$, $x^n e^{\lambda x} \to +\infty$ et $\frac{e^{\lambda x}}{x^n} \to +\infty$. Pour le produit de la question 1, la règle sur les limites d'un produit suffit.

**Dérivation.** $(uv)' = u'v + uv'$ ; $(e^{u})' = u'\,e^{u}$. La dérivée de $x \mapsto e^{0{,}02x}$ est donc $x \mapsto 0{,}02\,e^{0{,}02x}$. Factoriser la dérivée permet d'étudier son signe facteur par facteur.

**Variations et recherche de seuil.** Une dérivée strictement positive sur un intervalle donne une fonction strictement croissante sur cet intervalle. Pour vérifier qu'un entier naturel $n>0$ est le premier dont l'image est positive ou nulle, il suffit alors de vérifier que $f(n-1)<0$ et $f(n)\geq 0$.

**Lecture d'algorithme.** Distinguer les rôles : initialisation, boucle (`for` bornée ou `while` conditionnelle), mise à jour, valeur renvoyée. Dans C, la boucle `for` met à jour la variable `f` et c'est `return f` qui renvoie sa dernière valeur. Dans D, le test `if` ne provoque qu'une seule incrémentation.

## Exercice 4 — Piles électrochimiques et alimentation d'une voiture télécommandée

Trois blocs : la pile Daniell de laboratoire (électrochimie), la pile alcaline du commerce (durée de vie, capacité) et le bloc de piles alimentant un jouet (énergie et puissance). **Rappel de cours** : à l'anode (pôle négatif) a lieu l'oxydation, à la cathode (pôle positif) la réduction ; la réaction de pile est la somme des demi-équations ; la capacité $Q = I\,t$ s'exprime en coulombs (1 Ah = 3 600 C) ; l'énergie électrique transférée vaut $E = U\,I\,\Delta t$.

### Étude d’une pile Daniell

### Q1

> [!INDICATION]
> Un voltmètre affiche une valeur positive quand sa borne « V » est reliée au pôle positif. Regardez à quelle électrode la borne « V » est connectée sur le schéma.

#### Solution

Le voltmètre affiche une tension positive $U_0 = +1{,}102$ V. Or un voltmètre n'indique une valeur positive que si sa borne « V » (borne positive) est reliée au pôle positif du générateur. Sur le schéma, la borne « V » est reliée à la lame de cuivre et la borne « COM » à la lame de zinc :

$$\boxed{\text{La lame de cuivre est le pôle positif, la lame de zinc le pôle négatif}}$$

Ce résultat est cohérent avec les couples en présence : le zinc, plus réducteur que le cuivre, s'oxyde (il fournit les électrons, pôle négatif), tandis que les ions $\mathrm{Cu^{2+}}$ se réduisent sur la lame de cuivre (pôle positif).

> [!METHODE]
> Deux justifications se complètent : la convention du voltmètre (lecture positive) et le raisonnement chimique (l'espèce la plus réductrice s'oxyde à l'anode, pôle négatif). Les donner toutes les deux sécurise la réponse.

### Q2

> [!INDICATION]
> L'anode est le siège de l'oxydation (perte d'électrons), la cathode celui de la réduction (gain d'électrons). Écrivez chaque demi-équation en équilibrant les charges avec des électrons.

> [!INDICATION]
> Additionnez ensuite les deux demi-équations pour éliminer les électrons.

#### Solution

À l'anode (pôle négatif, oxydation), le zinc s'oxyde :

$$\mathrm{Zn(s)} \longrightarrow \mathrm{Zn^{2+}(aq)} + 2\,\mathrm{e^-}$$

À la cathode (pôle positif, réduction), les ions cuivre(II) se réduisent :

$$\mathrm{Cu^{2+}(aq)} + 2\,\mathrm{e^-} \longrightarrow \mathrm{Cu(s)}$$

En additionnant les deux demi-équations (les électrons s'éliminent), la réaction d'oxydoréduction modélisant la transformation au sein de la pile est :

$$\boxed{\mathrm{Zn(s)} + \mathrm{Cu^{2+}(aq)} \longrightarrow \mathrm{Zn^{2+}(aq)} + \mathrm{Cu(s)}}$$

> [!PIEGE]
> Ne pas inverser anode et cathode : l'anode est toujours le siège de l'oxydation, quelle que soit la pile. Dans une pile qui débite, l'anode est le pôle négatif.

### Q3

> [!INDICATION]
> Les ions du pont salin migrent pour compenser les charges créées : du côté où des cations apparaissent, les anions se déplacent ; du côté où des cations disparaissent, les cations se déplacent.

#### Solution

Dans le pont salin, les ions migrent pour assurer l'électroneutralité des deux demi-piles :

- du côté de l'anode (zinc), des ions $\mathrm{Zn^{2+}}$ sont formés : la solution s'enrichit en cations, les ions **nitrate** $\mathrm{NO_3^-}$ y migrent donc ;
- du côté de la cathode (cuivre), des ions $\mathrm{Cu^{2+}}$ sont consommés : la solution s'appauvrit en cations, les ions **ammonium** $\mathrm{NH_4^+}$ y migrent donc.

$$\boxed{\mathrm{NH_4^+} \text{ migre vers la demi-pile de cuivre (cathode)}}$$

$$\boxed{\mathrm{NO_3^-} \text{ migre vers la demi-pile de zinc (anode)}}$$

> [!METHODE]
> Règle simple : le pont salin « apporte » au compartiment ce qui lui manque. Cations consommés côté cathode → les cations du pont y vont ; cations produits côté anode → les anions du pont y vont.

### Q4

> [!INDICATION]
> Calculez les quantités de matière des deux réactifs : le zinc métallique et les ions $\mathrm{Cu^{2+}}$ de la solution. Le cuivre métallique est un produit, pas un réactif.

> [!INDICATION]
> Comparez entre eux les rapports $n_i/\nu_i$, où $\nu_i$ est le coefficient stœchiométrique du réactif $i$ (égal à 1 pour chacun des deux réactifs ici).

#### Solution

Les quantités de matière initiales sont :

$$n_0(\mathrm{Zn}) = \frac{50{,}2}{65{,}4} \approx 0{,}768\ \mathrm{mol}$$

$$
\begin{aligned}
n_0(\mathrm{Cu^{2+}}) &= C_0\,V_0\\
 &= 1{,}0\times 10^{-2} \times 20\times 10^{-3}\ \mathrm{mol}\\
 &= 2{,}0\times 10^{-4}\ \mathrm{mol}.
\end{aligned}
$$

La réaction $\mathrm{Zn} + \mathrm{Cu^{2+}} \to \mathrm{Zn^{2+}} + \mathrm{Cu}$ consomme les deux réactifs dans les mêmes proportions. La solution de sulfate de zinc contient initialement autant d'ions $\mathrm{Zn^{2+}}$ que la solution de sulfate de cuivre contient d'ions $\mathrm{Cu^{2+}}$. La lame de cuivre contient déjà $n_0(\mathrm{Cu}) = 62{,}8/63{,}5$ mol de cuivre.

Le tableau donne les quantités de matière en mol pour un avancement $x$ exprimé en mol.

$$
\begin{array}{c|cccc}
\text{État} & \mathrm{Zn} & \mathrm{Cu^{2+}} & \mathrm{Zn^{2+}} & \mathrm{Cu}\\ \hline
\text{Initial} & n_0(\mathrm{Zn}) & 2{,}0\times 10^{-4} & 2{,}0\times 10^{-4} & n_0(\mathrm{Cu})\\
\text{À l'avancement }x & n_0(\mathrm{Zn})-x & 2{,}0\times 10^{-4}-x & 2{,}0\times 10^{-4}+x & n_0(\mathrm{Cu})+x
\end{array}
$$

Le zinc permettrait un avancement d'environ $0{,}768$ mol, alors que les ions cuivre(II) sont épuisés dès que $x$ atteint $2{,}0\times 10^{-4}$ mol.

$$\boxed{\text{Réactif limitant : } \mathrm{Cu^{2+}}}$$

La masse initiale de la lame de cuivre n'intervient pas dans la recherche du réactif limitant, car le cuivre métallique est un produit.

> [!PIEGE]
> La masse de la lame de cuivre (62,8 g) est une donnée piège : elle ne participe pas au calcul du réactif limitant, car Cu(s) est produit et non consommé. Seuls comptent Zn(s) et Cu²⁺(aq).

### Q5

> [!INDICATION]
> Chaque ion $\mathrm{Cu^{2+}}$ échange deux électrons : la quantité d'électrons vaut $2x_{\max}$. La charge totale s'obtient en multipliant par la charge d'une mole d'électrons, $N_A\,e$.

#### Solution

L'avancement maximal vaut $x_{\max} = 2{,}0\times 10^{-4}$ mol ; chaque ion $\mathrm{Cu^{2+}}$ échange deux électrons, donc :

$$n(\mathrm{e^-}) = 2\,x_{\max} = 4{,}0\times 10^{-4}\ \mathrm{mol}$$

La capacité de la pile est la charge totale transférable :

$$Q_D = n(\mathrm{e^-})\,N_A\,e$$

$$Q_D = 4{,}0\times 10^{-4} \times 6{,}02\times 10^{23} \times 1{,}60\times 10^{-19}$$

$$\boxed{Q_D \approx 38{,}5\ \mathrm{C}}$$

Commentaire : cette capacité est très faible, environ 11 mAh, à comparer aux 2 000 à 3 000 mAh d'une pile alcaline. Le faible volume de solution et sa faible concentration en ions cuivre(II) limitent la charge disponible. La stabilité de la tension de la pile Daniell explique son emploi comme **pile étalon**.

> [!METHODE]
> La capacité d'une pile se calcule à partir de la quantité d'électrons échangeables par la relation $Q = n(\mathrm{e^-})\,N_A\,e$. Les valeurs arrondies de l'énoncé donnent $N_A\,e = 96\,320\ \mathrm{C\cdot mol^{-1}}$.

### Étude d’une pile alcaline Power+

### Q6

> [!INDICATION]
> Relisez la phrase de l'énoncé sur les proportions de $\mathrm{MnO_2}$ et de zinc.

#### Solution

L'énoncé indique que l'on utilise plus de dioxyde de manganèse qu'il n'est nécessaire pour consommer tout le zinc. Le zinc est donc épuisé avant le $\mathrm{MnO_2}$ : le réactif limitant de la pile alcaline est le **zinc** $\mathrm{Zn}$.

### Q7

> [!INDICATION]
> L'oxydant est l'espèce qui est réduite ; le réducteur est l'espèce qui est oxydée. Appuyez-vous sur les couples donnés.

#### Solution

Les couples mis en jeu sont $\mathrm{ZnO/Zn}$ et $\mathrm{MnO_2/MnO(OH)}$. Dans une pile, l'oxydant est l'espèce qui est réduite et le réducteur l'espèce qui est oxydée.

$$\boxed{\text{Oxydant : } \mathrm{MnO_2}}$$

$$\boxed{\text{Réducteur : } \mathrm{Zn}}$$

Le zinc s'oxyde en $\mathrm{ZnO}$ (il cède des électrons) et le dioxyde de manganèse se réduit en $\mathrm{MnO(OH)}$ (il capte ces électrons).

> [!PIEGE]
> L'oxydant est du côté « oxydant » du couple, mais il est **réduit** pendant le fonctionnement : oxydant ≠ espèce oxydée.

### Q8

> [!INDICATION]
> La chute brutale est le décrochement net de la courbe : repérez l'abscisse où il se produit.

#### Solution

Avec la résistance de $10\ \Omega$, l'intensité passe brutalement d'environ 50 mA à 27 h à environ 16 mA à 27,5 h. On retient l'instant de la dernière mesure avant cette chute.

$$\boxed{t \approx 27\ \mathrm{h}}$$

> [!METHODE]
> La chute brutale marque l'épuisement : au-delà, la pile ne débite plus qu'un courant résiduel. On retient l'abscisse de la chute, pas le début de la décroissance lente.

### Q9

> [!INDICATION]
> La pente varie au cours de la décharge. Découpez la durée de fonctionnement en trois intervalles de même longueur et lisez l'intensité au milieu de chacun.

> [!INDICATION]
> La capacité est le produit de l'intensité moyenne par la durée de fonctionnement trouvée à la question 8.

#### Solution

La décroissance s'accélère en fin de décharge. Pour estimer l'intensité moyenne sur 27 h, on lit la courbe au milieu de trois intervalles de 9 h. À 4,5 h, 13,5 h et 22,5 h, on relève respectivement environ 116, 108 et 82 mA.

$$I_{\text{moy}} \approx \frac{116+108+82}{3}\ \mathrm{mA}$$

$$\boxed{I_{\text{moy}} \approx 102\ \mathrm{mA} = 0{,}102\ \mathrm{A}}$$

La capacité de la pile est $Q_{P+} = I_{\text{moy}} \times t$ :

$$Q_{P+} \approx 0{,}102 \times 27 \times 3\,600\ \mathrm{C}$$

$$\boxed{Q_{P+} \approx 9{,}9\times 10^{3}\ \mathrm{C}}$$

Cela représente environ 2 750 mAh, dans la plage de 2 000 à 3 000 mAh indiquée pour une pile alcaline.

> [!PIEGE]
> Le choix des unités détermine l'unité de charge. En ampères et secondes, on obtient des coulombs. En milliampères et heures, le même calcul donne $102\ \mathrm{mA}\times27\ \mathrm{h}=2\,754\ \mathrm{mAh}$.

### Alimentation d’une voiture radiocommandée et étude des performances

### Q10

> [!INDICATION]
> Les piles en série ont la même capacité qu'une seule pile. La durée se déduit de $Q = I\,t$.

#### Solution

Les piles du bloc sont montées en série : la capacité du bloc est celle d'une seule pile, $Q_B = 10\,000$ C, et l'intensité débitée est $I = 600$ mA $= 0{,}600$ A. La durée d'utilisation maximale est :

$$t_{\max} = \frac{Q_B}{I}$$

$$t_{\max} = \frac{10\,000}{0{,}600} \approx 1{,}67\times 10^{4}\ \mathrm{s}$$

$$\boxed{t_{\max} \approx 4{,}6\ \mathrm{h} \approx 4\ \mathrm{h}\ 38\ \mathrm{min}}$$

Commentaire : l'autonomie est de quelques heures, cohérente avec l'usage d'un jouet ; elle reste limitée car le moteur consomme un courant important (600 mA).

> [!METHODE]
> En série, les tensions s'ajoutent mais la capacité ne s'additionne pas : c'est le courant qui traverse toutes les piles, et chacune ne peut fournir que sa propre charge. C'est pourquoi l'énoncé assimile la capacité du bloc à celle d'une pile.

### Q11

> [!INDICATION]
> Comment relier la puissance électrique à la tension et à l'intensité, puis l'énergie fournie à la durée du test ?

> [!INDICATION]
> Utilisez le départ à l'arrêt pour relier l'énergie reçue à la vitesse finale. Pour confronter le modèle à la distance mesurée, estimez aussi la vitesse au bout de 6 s.

#### Solution

On suppose l'intensité constante et on assimile la tension du bloc en fonctionnement à sa tension à vide $U_0$. L'énergie transférée pendant la durée $\Delta t$ est alors le produit de la puissance électrique $P = U_0\,I$ par cette durée.

$$\boxed{E = U_0\,I\,\Delta t}$$

Application numérique :

$$E = 9{,}23 \times 0{,}600 \times 12$$

$$\boxed{E \approx 66\ \mathrm{J}}$$

La voiture part du repos. Si toute cette énergie est convertie en énergie cinétique, sa vitesse finale $v$ vérifie $\frac{1}{2}m v^2 = E$. On en déduit l'expression de la vitesse finale.

$$v = \sqrt{\frac{2E}{m}}$$

$$v = \sqrt{\frac{2 \times 9{,}23 \times 0{,}600 \times 12}{0{,}741}}$$

$$\boxed{v \approx 13{,}4\ \mathrm{m\cdot s^{-1}} \approx 48\ \mathrm{km\cdot h^{-1}}}$$

La vitesse moyenne mesurée vaut $d/\Delta t = 9{,}0/12 = 0{,}75$ m·s⁻¹. Pour comparer cette mesure au modèle, il faut tenir compte de l'évolution de la vitesse.

À puissance constante et avec une conversion intégrale, la voiture aurait acquis la moitié de son énergie cinétique finale au bout de 6 s. Sa vitesse vaudrait déjà $v/\sqrt{2}\approx 9{,}5$ m·s⁻¹ et continuerait à augmenter. Elle parcourrait donc plus de 50 m pendant les six dernières secondes, alors que la distance totale mesurée est de 9,0 m.

L'hypothèse de conversion **intégrale** est irréaliste. Une partie de l'énergie est dissipée, notamment par frottement et par effet Joule.

> [!PIEGE]
> Les 13,4 m·s⁻¹ correspondent à une vitesse finale théorique. Les 0,75 m·s⁻¹ obtenus avec la distance et la durée représentent une vitesse moyenne. Leur seule différence ne suffit pas pour écarter le modèle.

#### Compléments de cours — Exercice 4 (électrochimie et énergie)

**Pile et demi-équations.** Une pile convertit de l'énergie chimique en énergie électrique par une réaction d'oxydoréduction. À l'anode (pôle négatif), l'espèce la plus réductrice s'oxyde ; à la cathode (pôle positif), l'oxydant est réduit. La réaction de pile est la somme des demi-équations, après équilibrage du nombre d'électrons. Dans la pile Daniell : $\mathrm{Zn} \to \mathrm{Zn^{2+}} + 2e^-$ et $\mathrm{Cu^{2+}} + 2e^- \to \mathrm{Cu}$.

**Pont salin.** Il ferme le circuit ionique et maintient l'électroneutralité : les anions migrent vers le compartiment anodique (où des cations sont produits), les cations vers le compartiment cathodique (où des cations sont consommés).

**Réactif limitant.** Comparer les rapports $n_i/\nu_i$ (quantité de matière sur coefficient stœchiométrique) : le plus petit désigne le réactif limitant. On ne compare que les réactifs consommés, ici le zinc et les ions cuivre(II).

**Capacité et énergie d'une pile.** La capacité est la charge totale que la pile peut fournir : $Q = n(\mathrm{e^-})\,N_A\,e = I_{\text{moy}}\,t$. Elle s'exprime en coulombs, ou en ampères-heures (1 Ah = 3 600 C). L'énergie transférée vaut $E = U\,I\,\Delta t$ ; pour un bloc de piles en série, les tensions s'ajoutent et la capacité reste celle d'un élément. Un bilan d'énergie permet de remonter à une vitesse ou à une durée, à condition de discuter les pertes (frottements, effet Joule, rendement du moteur).

**Lecture d'une courbe de décharge.** Dans l'essai sur résistance de cet exercice, la pile débite un courant qui décroît lentement pendant la plus grande partie de sa vie, puis chute brutalement en fin de décharge. La durée de fonctionnement se lit à la chute brutale ; la capacité se déduit de l'intensité moyenne par $Q = I_{\text{moy}}\,t$. La cohérence avec la plage de capacités indiquée est un bon contrôle du résultat.

## Bilan

**Méthodes à retenir** :

- **Modélisation physique et équation différentielle** : bilan des forces, projection sur l'axe imposé, équation $y' = ay + b$ résolue par « homogène + particulière », condition initiale, limite ; discussion critique du modèle (forces négligées, incertitude des données) (exercice 1, Q1 à Q8).
- **Chimie moléculaire** : VSEPR (compter les voisins et les doublets non liants de l’atome central, type $\mathrm{AX_nE_m}$), chiralité (quatre groupes différents, plans de symétrie), groupes caractéristiques et fonctions, règles CIP et configuration $R/S$ (exercice 2, Q1 à Q6).
- **Physique des générateurs** : caractéristique $U(I)$ d'une source réelle, puissance $P = UI$ et son maximum, lecture d'un programme Python de calcul, rendement et identification d'une technologie (exercice 2, Q7 à Q10).
- **Analyse** : limite d'un produit, dérivée d'un produit et d'une composée, signe de la dérivée, réfutation d'une affirmation par contre-exemple, lecture d'algorithme (exercice 3, Q1 à Q5).
- **Électrochimie et énergie** : polarité (convention du voltmètre + raisonnement chimique), demi-équations et réaction de pile, sens de migration dans le pont salin, réactif limitant, capacité $Q = n(\mathrm{e^-})N_A e = I_{\text{moy}}\,t$, énergie $E = U\,I\,\Delta t$ et discussion des pertes (exercice 4, Q1 à Q11).

**Prérequis à revoir** : équations différentielles linéaires du premier ordre ; limites et croissances comparées ; dérivation ; théorie VSEPR et stéréochimie ; oxydoréduction (demi-équations, couples, pont salin) ; unités d'énergie et de charge (J, C, Ah) ; lecture de graphiques et chiffres significatifs.

**Questions classiques transposables** : exercice 1, Q3 à Q6 (modèle de chute avec frottement, équation $y' = ay + b$), exercice 2, Q1 et Q2 (VSEPR et chiralité), Q5 et Q6 (CIP et configuration), Q8 à Q10 (puissance maximale et rendement d'un panneau), exercice 3, Q4 et Q5 (affirmation et algorithme de seuil), exercice 4, Q4 et Q5 (réactif limitant et capacité d'une pile), Q10 et Q11 (autonomie et bilan d'énergie).
