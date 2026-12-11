# Bac technologique STL — Mathématiques (mars) — Polynésie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité « Physique-chimie et mathématiques » du baccalauréat technologique STL, session 2023, Polynésie (mars), épreuve 23-TLPCMAPO1 : 3 h, coefficient 16, calculatrice à mode examen actif autorisée. Le libellé « Mathématiques » du registre désigne cette épreuve commune ; les quatre exercices sont corrigés en entier. Physique-chimie : 14/20 points ; mathématiques : 6/20.

**Découpage et notions mobilisées — 34 questions** :

- **Exercice 1 (Q1–Q8, 4 points, physique-chimie et mathématiques)** : chute verticale d'une bille dans une huile alimentaire. Lecture d'une courbe $v(t)$, bilan des forces, deuxième loi de Newton, équation différentielle linéaire du premier ordre $y' = -27{,}7y + 9{,}81$, résolution, condition initiale, limite, analyse critique du modèle. C'est le seul exercice où les mathématiques et la physique dialoguent : on y retrouve exactement le programme de maths (équations différentielles $y' = ay + b$, limites d'exponentielles) au service d'un modèle physique.
- **Exercice 2 (Q9–Q18, 6 points, physique-chimie)** : silicium et molécules (théorie VSEPR, chiralité, groupes caractéristiques, règles de Cahn, Ingold et Prelog), puis cellule photovoltaïque (caractéristique d'une source réelle, puissance maximale, lecture d'un programme Python, rendement).
- **Exercice 3 (Q19–Q23, 4 points, mathématiques)** : étude complète de $f(x) = x\,e^{0{,}02x} - 10\,000$ sur $[0\,;\,+\infty[$ — limite, dérivée, variations, vérité d'une affirmation, choix d'un algorithme Python.
- **Exercice 4 (Q24–Q34, 6 points, physique-chimie)** : pile Daniell (polarité, demi-équations, pont salin, réactif limitant, capacité), pile alcaline Power+ (durée de fonctionnement, capacité), bloc de piles et performances d'une voiture télécommandée (autonomie, bilan d'énergie).

**Difficulté et gestion du temps** : sujet équilibré, très accessible si l'on reste méthodique. Les questions de cours (Q9, Q10, Q12, Q15, Q24, Q25, Q26, Q29, Q30) rapportent vite des points et ne demandent aucun calcul : les traiter d'abord. Les applications numériques (Q16, Q18, Q27, Q28, Q31–Q34) exigent de soigner les unités et les chiffres significatifs. Les questions graphiques (Q2, Q8, Q31, Q32) se lisent avec précision : plateau, ordonnée, chute brutale. Enfin, Q22 (affirmation à juger) et Q23 (choix d'algorithme) sont des classiques de l'épreuve : un contre-exemple suffit pour l'une, une comparaison des quatre fonctions pour l'autre.

**Limite de la source** : la version texte du sujet (`sujet.txt`) est corrompue par l'extraction (signe « − » de l'équation $(E)$ omis, exposant $0{,}02x$ de l'exercice 3 effacé) et ne contient pas les figures. Le corrigé s'appuie sur le sujet PDF de la même épreuve, présent dans le même dossier : figures, molécules et courbes y ont été lues directement, sans rien inventer. Les lectures graphiques sont données avec leur précision.

## Exercice 1 — Chute verticale dans un fluide visqueux

Cette partie confronte un modèle théorique (deuxième loi de Newton) à une expérience (pointage vidéo). **Rappel de cours** : dans un référentiel galiléen, $\sum \vec{F} = m\vec{a}$ ; pour une équation différentielle $y' = a\,y + b$ ($a \neq 0$), les solutions sont $y(t) = C\,e^{at} - \frac{b}{a}$, et la condition initiale fixe $C$. Une vitesse limite apparaît quand l'accélération s'annule, c'est-à-dire quand la résultante des forces s'annule.

### Q1

> [!INDICATION]
> Comparez l'allure de la courbe expérimentale à celle qu'imposerait une chute libre, où la vitesse serait proportionnelle au temps.

> [!INDICATION]
> Regardez ce qui se passe pour $t$ grand : la courbe continue-t-elle de monter ?

#### Solution

En chute libre, la bille ne subirait que son poids et sa vitesse vérifierait $v(t) = g\,t$ : elle croîtrait linéairement, sans borne. Or la figure 1 montre une croissance qui s'arrête : à partir de $t \approx 0{,}15$ s, les points forment un plateau horizontal (régime permanent), et la vitesse se stabilise autour de 0,27 m·s⁻¹.

La vitesse cessant d'augmenter, la résultante des forces finit par s'annuler : le fluide exerce sur la bille une force de frottement qui compense le poids. **La chute n'est donc pas libre.**

> [!METHODE]
> Pour montrer qu'un mouvement n'est pas libre, il suffit de montrer que la vitesse n'est pas de la forme $gt$ : un plateau (vitesse limite) ou une accélération inférieure à $g$ trahissent l'existence d'autres forces.

### Q2

> [!INDICATION]
> En régime permanent, la vitesse est constante : c'est l'ordonnée du plateau.

#### Solution

En régime permanent, la vitesse est constante : on lit l'ordonnée du plateau de la figure 1.

$$\boxed{v_{\text{lim}} \approx 0{,}27\ \mathrm{m\cdot s^{-1}}}$$

Les points du plateau sont compris entre 0,25 et 0,29 m·s⁻¹ ; l'ordre de grandeur est $3\times 10^{-1}$ m·s⁻¹. La lecture graphique justifie un chiffre après la virgule, pas davantage.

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

L'axe $(Oy)$ est vertical descendant, donc $\vec{g} = g\,\vec{u_y}$ et $\vec{v} = v(t)\,\vec{u_y}$ (la bille descend, $v > 0$). L'accélération vaut $\vec{a} = \frac{\mathrm{d}v}{\mathrm{d}t}\,\vec{u_y}$. En projetant la relation de la question 3 sur $(Oy)$ :

$$m\,\frac{\mathrm{d}v}{\mathrm{d}t} = m\,g - 6\pi\eta r\,v$$

En divisant les deux membres par $m$ (non nul) :

$$\frac{\mathrm{d}v}{\mathrm{d}t} = -\frac{6\pi\eta r}{m}\,v + g$$

c'est-à-dire l'égalité demandée, le coefficient $\frac{6\pi\eta r}{m}$ étant positif.

> [!PIEGE]
> Si l'on orientait $(Oy)$ vers le haut, le poids deviendrait $-mg$ et le frottement $+6\pi\eta r\,v$ : on obtiendrait une équation de signe opposé. Le choix de l'axe de l'énoncé est donc à respecter scrupuleusement.

### Q5

> [!INDICATION]
> C'est une équation linéaire du premier ordre à second membre constant : cherchez d'abord les solutions de l'équation sans second membre, puis une solution particulière constante.

#### Solution

L'équation $(E)$ s'écrit $y' = -27{,}7\,y + 9{,}81$. L'équation homogène $y' = -27{,}7\,y$ a pour solutions $y_h(t) = C\,e^{-27{,}7t}$, avec $C$ réel quelconque. Une solution particulière constante $y_p$ vérifie $0 = -27{,}7\,y_p + 9{,}81$, soit $y_p = \frac{9{,}81}{27{,}7}$.

L'ensemble des solutions de $(E)$ est la somme de la solution générale de l'équation homogène et d'une solution particulière :

$$\boxed{y(t) = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}}$$

avec $C \in \mathbb{R}$.

> [!METHODE]
> Équation $y' = ay + b$ : solution générale $y(t) = C\,e^{at} - \frac{b}{a}$. Ici $a = -27{,}7$ et $b = 9{,}81$, d'où immédiatement $y = C\,e^{-27{,}7t} + \frac{9{,}81}{27{,}7}$.

### Q6

> [!INDICATION]
> Utilisez la condition initiale pour déterminer la constante $C$, puis vérifiez que la fonction obtenue satisfait bien $(E)$ et $v(0) = 0$.

#### Solution

La condition $v(0) = 0$ impose $C + \frac{9{,}81}{27{,}7} = 0$, soit $C = -\frac{9{,}81}{27{,}7}$. L'unique solution vérifiant cette condition initiale est donc :

$$\boxed{v(t) = \frac{9{,}81}{27{,}7}\left(1 - e^{-27{,}7t}\right)}$$

Vérification : $v(0) = \frac{9{,}81}{27{,}7}(1 - 1) = 0$, et $v'(t) = 9{,}81\,e^{-27{,}7t}$ redonne bien $v' = -27{,}7\,v + 9{,}81$.

> [!PIEGE]
> Une condition initiale sur $v$ (et non sur $v'$) détermine toujours la constante de la solution **générale** ; ne pas oublier de la reporter avant de conclure.

### Q7

> [!INDICATION]
> Utilisez la limite de $e^{-kt}$ quand $t \to +\infty$ pour $k > 0$.

#### Solution

Comme $27{,}7 > 0$, on a $\lim_{t\to+\infty} e^{-27{,}7t} = 0$, donc :

$$\boxed{\lim_{t\to+\infty} v(t) = \frac{9{,}81}{27{,}7} \approx 0{,}354\ \mathrm{m\cdot s^{-1}}}$$

### Q8

> [!INDICATION]
> Comparez les deux valeurs en termes d'ordre de grandeur, pas d'égalité exacte.

> [!INDICATION]
> Quelles actions le modèle a-t-il ignorées ? La valeur de $\eta$ est-elle certaine ?

#### Solution

La limite du modèle vaut $0{,}354$ m·s⁻¹ et l'estimation graphique $0{,}27$ m·s⁻¹ : les deux valeurs sont du même ordre de grandeur (quelques $10^{-1}$ m·s⁻¹). L'ordre de grandeur est donc cohérent, ce qui valide la structure du modèle.

L'écart (environ 30 %) s'explique par deux causes :

- **la poussée d'Archimède est négligée** : le fluide exerce aussi une poussée verticale ascendante, qui diminue le poids apparent de la bille et donc la vitesse limite réelle. C'est la principale limite du modèle ;
- **la viscosité retenue est conventionnelle** ($\eta = 80$ mPa·s), alors que l'huile réelle a une viscosité comprise entre 60 et 100 mPa·s. Comme $v_{\text{lim}} = \frac{mg}{6\pi\eta r}$ varie comme $1/\eta$, une huile de viscosité voisine de 100 mPa·s donnerait $v_{\text{lim}} \approx 0{,}28$ m·s⁻¹, très proche de la lecture graphique.

> [!METHODE]
> « Vérifier la cohérence de l'ordre de grandeur » : on ne cherche pas l'égalité, mais la puissance de dix. L'écart se justifie ensuite par les hypothèses simplificatrices du modèle.

#### Compléments de cours — Exercice 1 (modélisation et équations différentielles)

**Bilan des forces et deuxième loi de Newton.** Pour un système de masse constante dans un référentiel galiléen, $m\vec{a} = \sum \vec{F}$. La projection sur un axe judicieusement orienté transforme cette relation vectorielle en une équation scalaire. Ici, l'axe descendant $(Oy)$ conduit à $m\frac{\mathrm{d}v}{\mathrm{d}t} = mg - 6\pi\eta r\,v$, c'est-à-dire à une équation différentielle linéaire du premier ordre.

**Équation différentielle $y' = ay + b$.** La solution générale est $y(t) = C\,e^{at} - \frac{b}{a}$ ; elle décrit une évolution exponentielle vers la valeur asymptotique $-\frac{b}{a}$. La constante $C$ est fixée par la condition initiale. Pour $a < 0$, la solution tend vers $-\frac{b}{a}$ : c'est le régime permanent. Le temps caractéristique $\tau = -\frac{1}{a}$ donne l'ordre de grandeur de la durée du régime transitoire : ici $\tau = \frac{1}{27{,}7} \approx 36$ ms, cohérent avec le plateau atteint dès 0,15 s.

**Vitesse limite.** Quand $t \to +\infty$, l'accélération tend vers 0 et la résultante des forces s'annule : $mg = 6\pi\eta r\,v_{\text{lim}}$, d'où $v_{\text{lim}} = \frac{mg}{6\pi\eta r}$. Cette formule, dite de Stokes, montre que la vitesse limite diminue quand la viscosité augmente — ce qui explique l'écart observé à la question 8.

**Limites et croissances comparées.** $\lim_{t\to+\infty} e^{-kt} = 0$ pour $k > 0$ ; plus généralement, l'exponentielle l'emporte sur toute puissance : $x^n e^{\lambda x} \to +\infty$ pour $\lambda > 0$, et $x^n e^{\lambda x} \to 0$ pour $\lambda < 0$. Ces règles serviront aussi à l'exercice 3.

## Exercice 2 — Le silicium dans les molécules organiques et dans les panneaux photovoltaïques

Deux mondes se rencontrent : la chimie moléculaire (VSEPR, stéréochimie, groupes caractéristiques) et la physique des semi-conducteurs (caractéristique d'un générateur, rendement). **Rappel de cours** : un atome central entouré de $n$ doublets liants et $m$ doublets non liants a pour type $\mathrm{AX_nE_m}$ ; les géométries usuelles sont linéaire, triangulaire plane, tétraédrique, coudée, pyramidale à base triangulaire. Un atome est un centre stéréogène s'il porte quatre groupes différents. Le rendement d'une cellule est le rapport de la puissance électrique produite à la puissance lumineuse reçue.

### Q9

> [!INDICATION]
> Comptez les doublets liants et les doublets non liants autour du silicium ; en déduire le type VSEPR $\mathrm{AX_nE_m}$.

> [!INDICATION]
> Comparez avec la géométrie d'un atome de carbone lié à quatre atomes.

#### Solution

Dans la molécule de trichlorosilane $\mathrm{SiHCl_3}$, l'atome de silicium est lié à quatre atomes (un H et trois Cl) par quatre doublets liants, et ne porte aucun doublet non liant. Le type VSEPR est donc $\mathrm{AX_4E_0}$ : la répulsion entre quatre doublets liants impose une géométrie **tétraédrique**, avec des angles de liaison voisins de 109,5°.

C'est exactement la géométrie d'un atome de carbone tétrasubstitué dans les molécules organiques (carbone $sp^3$, comme dans le méthane) : la géométrie autour du silicium est **identique** à celle d'un carbone tétraédrique. Le silicium, situé dans la même colonne que le carbone, partage d'ailleurs sa tétravalence.

> [!METHODE]
> VSEPR en trois temps : compter les doublets liants (une liaison simple = un doublet), compter les doublets non liants de l'atome central, en déduire le type, puis la géométrie.

### Q10

> [!INDICATION]
> Cherchez si l'atome central porte quatre groupes différents, et si la molécule possède un plan de symétrie.

#### Solution

Une molécule est chirale si elle n'est pas superposable à son image dans un miroir. Ici, l'atome de silicium porte **trois atomes de chlore identiques** : il ne peut donc pas être un centre stéréogène. La molécule possède de plus des plans de symétrie (tout plan contenant l'axe Si–H et un atome de chlore échange les deux autres).

La molécule de trichlorosilane est donc **achirale**.

> [!PIEGE]
> Une molécule peut être tétraédrique et achirale : la géométrie tétraédrique est une condition nécessaire mais pas suffisante. Il faut que les quatre substituants soient différents.

### Q11

> [!INDICATION]
> Parcourez la formule de A et repérez les associations d'atomes caractéristiques : un groupe porteur d'un O lié à H, un groupe porteur d'un O doublement lié à C.

#### Solution

La molécule A comporte notamment :

- le groupe **hydroxyle** $\mathrm{-OH}$, porté par le carbone terminal de gauche ($\mathrm{HO{-}CH_2{-}}$) : fonction **alcool** (alcool primaire) ;
- le groupe **carbonyle** $\mathrm{C{=}O}$, dans la chaîne de droite ($\mathrm{-CH_2{-}C({=}O){-}CH_3}$) : fonction **cétone**.

> [!METHODE]
> « Repérer un groupe caractéristique » = isoler le motif d'atomes qui définit la famille de composés, puis nommer la fonction associée (alcool, aldéhyde, cétone, acide carboxylique, ester, amine, amide…).

### Q12

> [!INDICATION]
> Donnez la définition en deux conditions : géométrie de l'atome et nature de ses substituants.

#### Solution

Un atome de carbone asymétrique est un atome de carbone **tétraédrique** (lié à quatre atomes) qui porte **quatre groupes d'atomes tous différents**. Il constitue alors un centre stéréogène : l'échange de deux de ses substituants donne une molécule non superposable à la première (son énantiomère).

> [!PIEGE]
> Ne pas confondre « carbone asymétrique » (quatre groupes différents) et « carbone tétraédrique » (quatre liaisons simples) : un carbone peut être tétraédrique sans être asymétrique (exemple : le carbone du méthane).

### Q13

> [!INDICATION]
> Classez d'abord par le numéro atomique de l'atome directement lié au silicium ; en cas d'égalité, examinez les atomes suivants.

> [!INDICATION]
> Attention : le groupe de droite est lié au silicium **par son oxygène**.

#### Solution

Règles de Cahn, Ingold et Prelog : on classe les quatre groupes selon le **numéro atomique décroissant de l'atome directement lié** au silicium ; en cas d'égalité, on passe à la couche d'atomes suivante, les liaisons multiples comptant double.

Les quatre groupes portés par Si dans la molécule A sont : $\mathrm{-O{-}CH_2{-}C({=}O){-}CH_3}$ (liaison par un O), $\mathrm{-CH_2OH}$ (liaison par un C qui porte O, H, H), $\mathrm{-CH_2CH_3}$ (liaison par un C qui porte C, H, H) et $\mathrm{-CH_3}$ (liaison par un C qui porte H, H, H). D'où :

1. $\mathrm{-O{-}CH_2{-}C({=}O){-}CH_3}$ : atome lié O ($Z = 8$) ;
2. $\mathrm{-CH_2OH}$ : C lié à (O, H, H) ;
3. $\mathrm{-CH_2CH_3}$ : C lié à (C, H, H) ;
4. $\mathrm{-CH_3}$ : C lié à (H, H, H).

$$\boxed{1 > 2 > 3 > 4}$$

> [!PIEGE]
> Le classement porte sur l'atome **directement lié** au centre stéréogène, pas sur le groupe entier : c'est pour cela que le groupe porteur de l'oxygène passe devant ceux qui commencent par un carbone, même s'ils sont plus longs.

### Q14

> [!INDICATION]
> Dans une représentation de Cram, repérez le groupe de priorité 4 : est-il en trait plein (vers l'avant) ou en pointillé (vers l'arrière) ?

> [!INDICATION]
> Groupe 4 à l'arrière : le sens de parcours $1 \to 2 \to 3$ donne directement la configuration.

#### Solution

On applique la méthode utilisée pour un atome de carbone asymétrique. Dans la représentation de Cram, le groupe de priorité 4 ($\mathrm{-CH_3}$) est en **pointillé**, donc dirigé vers l'arrière : la configuration se lit directement sur la projection des trois autres groupes.

Les groupes 1, 2 et 3 se projettent respectivement à droite, à gauche et en bas à gauche (en avant). En parcourant $1 \to 2 \to 3$, on tourne dans le sens **antihoraire** ; le groupe 4 étant vers l'arrière, la configuration absolue de l'atome de silicium est :

$$\boxed{S}$$

> [!METHODE]
> Configuration $R$/$S$ : groupe 4 derrière → horaire = $R$, antihoraire = $S$. Si le groupe 4 est devant, on inverse le résultat (ou on échange deux groupes pour le placer derrière, en inversant une seconde fois).

### Q15

> [!INDICATION]
> Une source idéale de tension délivre une tension indépendante de l'intensité. Que montre la caractéristique $U(I)$ du panneau ?

#### Solution

La caractéristique tension-intensité du panneau montre que la tension $U$ **diminue fortement quand l'intensité $I$ augmente** : elle passe d'environ 2,17 V à très faible intensité à 0,11 V pour $I = 0{,}536$ A. Une source idéale de tension délivrerait une tension constante, indépendante de l'intensité débitée.

La tension dépendant de l'intensité, le panneau se comporte comme une source réelle, avec une résistance interne non nulle : **ce n'est pas une source idéale de tension**.

> [!PIEGE]
> Ne pas confondre source idéale de tension ($U$ constant) et source idéale de courant ($I$ constant). La caractéristique du panneau n'est ni l'une ni l'autre : c'est une source réelle, dont la tension chute quand le courant augmente.

### Q16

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
> Pour maximiser un produit de deux listes de mesures, calculer terme à terme (c'est ce que fait le programme de la question 17) est plus sûr qu'une lecture graphique : la précision est celle des mesures.

### Q17

> [!INDICATION]
> Cherchez l'instruction située dans la boucle `for` qui construit la liste `Pe`.

#### Solution

La ligne du programme qui calcule les valeurs successives de la puissance électrique est la ligne 9, à l'intérieur de la boucle :

```python
Pe.append(U[k]*I[k])
```

> [!PIEGE]
> La ligne 7 (`Pe=[]`) crée la liste vide, et la ligne 8 (`for k in range(len(U)):`) organise le parcours : seule la ligne 9 effectue le calcul demandé.

### Q18

> [!INDICATION]
> Le rendement est le rapport de la puissance électrique maximale à la puissance lumineuse reçue. La puissance reçue s'obtient en multipliant l'éclairement par l'aire de la cellule (attention aux unités).

#### Solution

L'aire de la cellule vaut :

$$S = 9{,}7 \times 7{,}6 = 73{,}72\ \mathrm{cm^2} = 7{,}372\times 10^{-3}\ \mathrm{m^2}$$

La puissance lumineuse reçue, sous un éclairement énergétique de 900 W·m⁻², vaut :

$$P_{\text{reçue}} = 900 \times 7{,}372\times 10^{-3} \approx 6{,}63\ \mathrm{W}$$

Le rendement de la cellule est le rapport de la puissance électrique maximale à la puissance reçue :

$$\eta = \frac{P_e}{P_{\text{reçue}}} = \frac{0{,}80}{6{,}63} \approx 0{,}12$$

$$\boxed{\eta \approx 12\ \%}$$

Cette valeur tombe dans la plage 11–18 % des cellules **polycristallines (mc-Si)** ; elle est trop faible pour une cellule monocristalline (13–21 %) et trop élevée pour une cellule amorphe (6–8 %). La cellule est donc probablement une cellule polycristalline.

> [!METHODE]
> Un rendement se calcule toujours « utile / reçu » : ici puissance électrique produite / puissance lumineuse incidente. Convertir l'aire en m² avant de multiplier par l'éclairement en W·m⁻².

#### Compléments de cours — Exercice 2 (molécules et photovoltaïque)

**Théorie VSEPR.** Autour d'un atome central, les doublets (liants et non liants) se disposent de façon à minimiser leurs répulsions. Les types usuels : $\mathrm{AX_2}$ linéaire (180°), $\mathrm{AX_3}$ triangulaire plane (120°), $\mathrm{AX_4}$ tétraédrique (109,5°), $\mathrm{AX_3E}$ pyramidale à base triangulaire, $\mathrm{AX_2E_2}$ coudée. Le silicium, tétravalent comme le carbone, donne les mêmes géométries de base.

**Chiralité.** Une molécule est chirale si elle n'est pas superposable à son image miroir. Le cas le plus fréquent est celui d'un atome tétraédrique portant quatre groupes différents (centre stéréogène). La présence d'un plan de symétrie (molécule superposable à son miroir) suffit à établir l'achiralité : c'est le cas du trichlorosilane, dont trois substituants sont identiques.

**Groupes caractéristiques.** Les familles se reconnaissent à un motif : $\mathrm{-OH}$ (alcool), $\mathrm{C{=}O}$ (aldéhyde, cétone, acide, ester selon l'environnement), $\mathrm{C{=}C}$ (alcène), $\mathrm{-COOH}$ (acide carboxylique), $\mathrm{-COO{-}}$ (ester). Dans la molécule A, le groupe hydroxyle définit un alcool primaire et le groupe carbonyle en chaîne une cétone.

**Règles de Cahn, Ingold et Prelog.** Classement des substituants par numéro atomique décroissant de l'atome directement lié, puis, en cas d'égalité, couche par couche ; les liaisons multiples sont dédoublées. La configuration absolue se lit en plaçant le groupe de priorité 4 vers l'arrière : sens horaire $1\to2\to3$ = $R$, antihoraire = $S$.

**Caractéristique d'un générateur.** Une source réelle de tension est modélisée par une f.é.m. $E$ en série avec une résistance interne $r$ : $U = E - rI$. La tension décroît quand l'intensité augmente ; la puissance délivrée $P = UI = EI - rI^2$ passe par un maximum pour $I = \frac{E}{2r}$, qui correspond au point de fonctionnement optimal du panneau. Une cellule photovoltaïque a le même comportement : sa caractéristique $P(U)$ présente un maximum (le « point de puissance maximale »).

**Rendement d'une cellule.** $\eta = \frac{P_{\text{électrique max}}}{E_{\text{éclairement}} \times S}$ ; il dépend de la technologie : amorphe (6–8 %), polycristalline (11–18 %), monocristalline (13–21 %). La détermination de la technologie se fait donc par encadrement du rendement calculé.

## Exercice 3 — Étude d'une fonction (mathématiques)

Étude classique d'une fonction auxiliaire : limite, dérivée, variations, exploitation du tableau de variations pour juger une affirmation, puis lecture d'algorithme. **Rappel de cours** : croissances comparées, dérivation d'un produit et d'une composée, signe d'un produit de facteurs, théorème des valeurs intermédiaires pour une fonction continue strictement monotone.

### Q19

> [!INDICATION]
> Utilisez les croissances comparées : l'exponentielle l'emporte sur toute puissance de $x$.

#### Solution

Pour $x > 0$, $f(x) = x\,e^{0{,}02x} - 10\,000$. Par croissances comparées, $x\,e^{0{,}02x}$ tend vers $+\infty$ quand $x \to +\infty$, et la constante $-10\,000$ est négligeable devant ce terme :

$$\boxed{\lim_{x\to+\infty} f(x) = +\infty}$$

> [!METHODE]
> Pour un produit $x^n e^{\lambda x}$ avec $\lambda > 0$ : la limite en $+\infty$ est $+\infty$ ; avec $\lambda < 0$ : la limite est 0. Ici $\lambda = 0{,}02 > 0$ et $n = 1$.

### Q20

> [!INDICATION]
> $f$ est un produit de deux fonctions : appliquez $(uv)' = u'v + uv'$, avec $v(x) = e^{0{,}02x}$ (composée).

> [!INDICATION]
> Factorisez ensuite par $e^{0{,}02x}$ pour faire apparaître le facteur $(0{,}02x + 1)$.

#### Solution

La fonction $f$ est dérivable sur $[0\,;\,+\infty[$ comme produit et composée de fonctions dérivables. Avec $u(x) = x$ et $v(x) = e^{0{,}02x}$, la règle $(uv)' = u'v + uv'$ donne :

$$f'(x) = 1 \cdot e^{0{,}02x} + x \cdot 0{,}02\,e^{0{,}02x}$$

soit, en factorisant par $e^{0{,}02x}$ :

$$\boxed{f'(x) = (0{,}02x + 1)\,e^{0{,}02x}}$$

> [!PIEGE]
> La dérivée de $e^{0{,}02x}$ est $0{,}02\,e^{0{,}02x}$ (dérivée de la composée), et non $e^{0{,}02x}$ : c'est l'erreur la plus fréquente de cette question.

### Q21

> [!INDICATION]
> Étudiez le signe de chaque facteur de $f'(x)$ pour $x \geq 0$.

#### Solution

Pour tout $x \geq 0$, on a $0{,}02x + 1 \geq 1 > 0$ et $e^{0{,}02x} > 0$ : le produit est strictement positif. Donc $f'(x) > 0$ sur $[0\,;\,+\infty[$ et :

$$\boxed{f \text{ est strictement croissante sur } [0\,;\,+\infty[}$$

> [!METHODE]
> Une exponentielle est toujours strictement positive : le signe de $f'$ est donc celui du facteur affine $(0{,}02x + 1)$.

### Q22

> [!INDICATION]
> Une affirmation « tout $x$ de l'intervalle… » se réfute par un seul contre-exemple. Testez une valeur simple, par exemple $x = 1000$, et comparez $f(1000)$ à 0.

#### Solution

L'affirmation est **fausse**. Il suffit d'un contre-exemple : pour $x = 1000$,

$$f(1000) = 1000\,e^{20} - 10\,000$$

Or $e^{20} \approx 4{,}85\times 10^{8}$, donc $1000\,e^{20}$ est de l'ordre de $10^{11}$, très supérieur à $10\,000$ : $f(1000) > 0$. Le nombre réel $1000$, compris entre 0 et 1000, a donc une image **positive** ; l'affirmation est réfutée.

On peut préciser : $f$ est continue et strictement croissante, $f(0) = -10\,000 < 0$ et $f(1000) > 0$ ; le théorème des valeurs intermédiaires donne une unique racine $\alpha \in [0\,;\,1000]$, et $f(x) \geq 0$ pour tout $x \geq \alpha$.

> [!PIEGE]
> Ne pas confondre « $f$ est négative au début de l'intervalle » ($f(0) = -10\,000$) et « $f$ est négative sur tout l'intervalle » : la stricte croissance de $f$ fait traverser zéro à la courbe, ce que confirme $f(1000) > 0$.

### Q23

> [!INDICATION]
> Comparez ce que renvoie chaque fonction : une valeur de $f$, un entier, la dernière valeur calculée, ou le résultat d'un seul test.

#### Solution

La fonction qui convient est la fonction **B**.

- **A** renvoie $n\,e^{0{,}02n} - 10\,000$ pour $n = 0$, c'est-à-dire $f(0) = -10\,000$ : ce n'est pas un entier dont l'image est positive ;
- **B** incrémente $n$ tant que $f(n) < 0$ et s'arrête au premier entier $n$ tel que $f(n) \geq 0$, qu'elle renvoie : c'est exactement le plus petit entier dont l'image par $f$ est positive ;
- **C** parcourt $n$ de 0 à 999 sans condition d'arrêt et renvoie la dernière valeur calculée, $f(999)$, et non l'entier cherché ;
- **D** n'effectue qu'un seul test (une instruction `if`, pas de boucle) : elle renvoie $n = 1$ sans avoir cherché.

$$\boxed{\text{La fonction B}}$$

> [!METHODE]
> Pour un algorithme de recherche de seuil, la structure canonique est : initialiser, **boucler tant que** la condition n'est pas atteinte, incrémenter à chaque tour, renvoyer la variable de boucle. La boucle `while` de B est exactement cette structure.

#### Compléments de cours — Exercice 3 (analyse et algorithmique)

**Croissances comparées.** En $+\infty$, l'exponentielle domine toute puissance : pour $\lambda > 0$, $x^n e^{\lambda x} \to +\infty$ et $\frac{e^{\lambda x}}{x^n} \to +\infty$. C'est ce qui permet de conclure $\lim_{x\to+\infty} f(x) = +\infty$ malgré le terme constant négatif.

**Dérivation.** $(uv)' = u'v + uv'$ ; $(e^{u})' = u'\,e^{u}$. La dérivée de $x \mapsto e^{0{,}02x}$ est donc $x \mapsto 0{,}02\,e^{0{,}02x}$. Factoriser la dérivée permet d'étudier son signe facteur par facteur.

**Tableau de variations et TVI.** Une dérivée strictement positive donne une fonction strictement croissante. Si de plus $f$ est continue, $f(0) < 0$ et $f(1000) > 0$, le théorème des valeurs intermédiaires assure l'existence d'une unique racine $\alpha \in [0\,;\,1000]$ ; le signe de $f$ change une seule fois, en $\alpha$. Cette analyse explique pourquoi l'affirmation de la question 22 est fausse, et pourquoi le plus petit entier cherché à la question 23 existe (il vaut $\lceil \alpha \rceil$).

**Lecture d'algorithme.** Distinguer les rôles : initialisation, boucle (`for` bornée ou `while` conditionnelle), mise à jour, valeur renvoyée. Une fonction qui renvoie une **valeur de $f$** ne répond pas à une question sur un **entier** ; une boucle `for` sans test renvoie la dernière valeur parcourue ; une instruction `if` unique n'effectue qu'un seul pas.

## Exercice 4 — Piles électrochimiques et alimentation d'une voiture télécommandée

Trois blocs : la pile Daniell de laboratoire (électrochimie), la pile alcaline du commerce (durée de vie, capacité) et le bloc de piles alimentant un jouet (énergie et puissance). **Rappel de cours** : à l'anode (pôle négatif) a lieu l'oxydation, à la cathode (pôle positif) la réduction ; la réaction de pile est la somme des demi-équations ; la capacité $Q = I\,t$ s'exprime en coulombs (1 Ah = 3 600 C) ; l'énergie électrique transférée vaut $E = U\,I\,\Delta t$.

### Q24

> [!INDICATION]
> Un voltmètre affiche une valeur positive quand sa borne « V » est reliée au pôle positif. Regardez à quelle électrode la borne « V » est connectée sur le schéma.

#### Solution

Le voltmètre affiche une tension positive $U_0 = +1{,}102$ V. Or un voltmètre n'indique une valeur positive que si sa borne « V » (borne positive) est reliée au pôle positif du générateur. Sur le schéma, la borne « V » est reliée à la lame de cuivre et la borne « COM » à la lame de zinc :

$$\boxed{\text{La lame de cuivre est le pôle positif, la lame de zinc le pôle négatif}}$$

Ce résultat est cohérent avec les couples en présence : le zinc, plus réducteur que le cuivre, s'oxyde (il fournit les électrons, pôle négatif), tandis que les ions $\mathrm{Cu^{2+}}$ se réduisent sur la lame de cuivre (pôle positif).

> [!METHODE]
> Deux justifications se complètent : la convention du voltmètre (lecture positive) et le raisonnement chimique (l'espèce la plus réductrice s'oxyde à l'anode, pôle négatif). Les donner toutes les deux sécurise la réponse.

### Q25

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

### Q26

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

### Q27

> [!INDICATION]
> Calculez les quantités de matière des deux réactifs : le zinc métallique et les ions $\mathrm{Cu^{2+}}$ de la solution. Le cuivre métallique est un produit, pas un réactif.

> [!INDICATION]
> Comparez les rapports $n_i/\nu_i$ aux coefficients stœchiométriques (tous égaux à 1 ici).

#### Solution

Les quantités de matière initiales sont :

$$n(\mathrm{Zn}) = \frac{50{,}2}{65{,}4} \approx 0{,}768\ \mathrm{mol}$$

$$n(\mathrm{Cu^{2+}}) = C_0\,V_0 = 1{,}0\times 10^{-2} \times 20\times 10^{-3} = 2{,}0\times 10^{-4}\ \mathrm{mol}$$

La réaction $\mathrm{Zn} + \mathrm{Cu^{2+}} \to \mathrm{Zn^{2+}} + \mathrm{Cu}$ consomme les deux réactifs dans un rapport 1:1. Le tableau d'avancement (quantités en mol) s'écrit :

| État | Zn | Cu²⁺ | Zn²⁺ | Cu |
|---|---|---|---|---|
| Initial | 0,768 | 2,0×10⁻⁴ | 0 | lame |
| Final (Cu²⁺ limitant) | 0,768 − 2,0×10⁻⁴ | 0 | 2,0×10⁻⁴ | 2,0×10⁻⁴ |

Les rapports $n(\mathrm{Zn})/1 \approx 0{,}768$ et $n(\mathrm{Cu^{2+}})/1 = 2{,}0\times 10^{-4}$ montrent que les ions $\mathrm{Cu^{2+}}$ sont en net défaut :

$$\boxed{\text{Réactif limitant : } \mathrm{Cu^{2+}}}$$

La masse de la lame de cuivre ne sert pas : le cuivre métallique est un produit de la réaction.

> [!PIEGE]
> La masse de la lame de cuivre (62,8 g) est une donnée piège : elle ne participe pas au calcul du réactif limitant, car Cu(s) est produit et non consommé. Seuls comptent Zn(s) et Cu²⁺(aq).

### Q28

> [!INDICATION]
> Chaque ion $\mathrm{Cu^{2+}}$ échange deux électrons : la quantité d'électrons vaut $2x_{\max}$. La charge totale s'obtient en multipliant par la charge d'une mole d'électrons, $N_A\,e$.

#### Solution

L'avancement maximal vaut $x_{\max} = 2{,}0\times 10^{-4}$ mol ; chaque ion $\mathrm{Cu^{2+}}$ échange deux électrons, donc :

$$n(\mathrm{e^-}) = 2\,x_{\max} = 4{,}0\times 10^{-4}\ \mathrm{mol}$$

La capacité de la pile est la charge totale transférable :

$$Q_D = n(\mathrm{e^-})\,N_A\,e$$

$$Q_D = 4{,}0\times 10^{-4} \times 6{,}02\times 10^{23} \times 1{,}60\times 10^{-19}$$

$$\boxed{Q_D \approx 38{,}5\ \mathrm{C}}$$

Commentaire : cette capacité est très faible, environ 11 mAh, à comparer aux 2 000 à 3 000 mAh d'une pile alcaline. Avec des solutions diluées et de faible volume, la pile Daniell de laboratoire ne peut débiter que très peu d'énergie ; elle servait de **pile étalon** (source de tension stable), pas de source d'énergie.

> [!METHODE]
> La capacité d'une pile se calcule par le nombre de moles d'électrons échangeables : $Q = n(\mathrm{e^-})\,N_A\,e$, avec $N_A\,e \approx 96\,500$ C·mol⁻¹ (constante de Faraday).

### Q29

> [!INDICATION]
> Relisez la phrase de l'énoncé sur les proportions de $\mathrm{MnO_2}$ et de zinc.

#### Solution

L'énoncé indique que l'on utilise plus de dioxyde de manganèse qu'il n'est nécessaire pour consommer tout le zinc. Le zinc est donc épuisé avant le $\mathrm{MnO_2}$ : le réactif limitant de la pile alcaline est le **zinc** $\mathrm{Zn}$.

### Q30

> [!INDICATION]
> L'oxydant est l'espèce qui est réduite ; le réducteur est l'espèce qui est oxydée. Appuyez-vous sur les couples donnés.

#### Solution

Les couples mis en jeu sont $\mathrm{ZnO/Zn}$ et $\mathrm{MnO_2/MnO(OH)}$. Dans une pile, l'oxydant est l'espèce qui est réduite et le réducteur l'espèce qui est oxydée.

$$\boxed{\text{Oxydant : } \mathrm{MnO_2}}$$

$$\boxed{\text{Réducteur : } \mathrm{Zn}}$$

Le zinc s'oxyde en $\mathrm{ZnO}$ (il cède des électrons) et le dioxyde de manganèse se réduit en $\mathrm{MnO(OH)}$ (il capte ces électrons).

> [!PIEGE]
> L'oxydant est du côté « oxydant » du couple, mais il est **réduit** pendant le fonctionnement : oxydant ≠ espèce oxydée.

### Q31

> [!INDICATION]
> La chute brutale est le décrochement net de la courbe : repérez l'abscisse où il se produit.

#### Solution

La courbe $I(t)$ de la pile Power+ reliée à $10\ \Omega$ présente une décroissance lente puis une **chute brutale** entre $t = 27$ h et $t = 28$ h : l'intensité passe d'environ 50 mA à environ 17 mA. La durée de fonctionnement de la pile est donc :

$$\boxed{t \approx 28\ \mathrm{h}}$$

> [!METHODE]
> La chute brutale marque l'épuisement : au-delà, la pile ne débite plus qu'un courant résiduel. On retient l'abscisse de la chute, pas le début de la décroissance lente.

### Q32

> [!INDICATION]
> Pour une intensité à peu près linéaire entre deux valeurs, la moyenne est la demi-somme des valeurs initiale et finale (ou l'ordonnée du milieu de la courbe).

> [!INDICATION]
> La capacité est le produit de l'intensité moyenne par la durée de fonctionnement trouvée à la question 31.

#### Solution

Sur l'intervalle $[0\,;\,28\ \mathrm{h}]$, l'intensité décroît à peu près linéairement de 125 mA à 50 mA ; l'intensité moyenne est voisine de :

$$\boxed{I_{\text{moy}} \approx 90\ \mathrm{mA} = 0{,}090\ \mathrm{A}}$$

La capacité de la pile est $Q_{P+} = I_{\text{moy}} \times t$ :

$$Q_{P+} = 0{,}090 \times 28 \times 3\,600$$

$$\boxed{Q_{P+} \approx 9{,}1\times 10^{3}\ \mathrm{C} \approx 2\,500\ \mathrm{mAh}}$$

Commentaire : cette valeur tombe dans la plage constructeur annoncée (2 000 à 3 000 mAh) : la lecture graphique et le modèle $Q = I\,t$ sont cohérents.

> [!PIEGE]
> Convertir la durée en secondes avant de multiplier par l'intensité en ampères : $Q = I\,t$ n'est valable qu'en unités SI (A·s = C). Une capacité en mAh s'obtient en gardant les heures : $90\ \mathrm{mA} \times 28\ \mathrm{h} = 2\,520$ mAh.

### Q33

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

### Q34

> [!INDICATION]
> L'énergie électrique transférée est le produit de la puissance $U_0 I$ par la durée $\Delta t$.

> [!INDICATION]
> Si toute cette énergie devient de l'énergie cinétique, $\frac{1}{2}mv^2 = E$ : isolez $v$. Comparez ensuite la valeur obtenue à la vitesse moyenne réelle $d/\Delta t$.

#### Solution

L'énergie électrique transférée par le bloc pendant la durée $\Delta t$ est le produit de la puissance électrique $P = U_0\,I$ par la durée :

$$\boxed{E = U_0\,I\,\Delta t}$$

Application numérique :

$$E = 9{,}23 \times 0{,}600 \times 12$$

$$\boxed{E \approx 66\ \mathrm{J}}$$

Si toute cette énergie est convertie en énergie cinétique, alors $\frac{1}{2}m v^2 = E$, donc :

$$v = \sqrt{\frac{2E}{m}}$$

$$v = \sqrt{\frac{2 \times 66{,}5}{0{,}741}} \approx 13{,}4\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v \approx 13{,}4\ \mathrm{m\cdot s^{-1}} \approx 48\ \mathrm{km\cdot h^{-1}}}$$

Commentaire : cette vitesse est très supérieure à la vitesse moyenne réelle du test, $d/\Delta t = 9{,}0/12 = 0{,}75$ m·s⁻¹. L'hypothèse d'une conversion **intégrale** de l'énergie électrique en énergie cinétique est donc irréaliste : une grande partie de l'énergie est dissipée (frottements, pertes Joule, rendement du moteur). La valeur calculée est une borne supérieure, pas une vitesse attendue.

> [!PIEGE]
> Ne pas présenter 13,4 m·s⁻¹ comme « la » vitesse de la voiture : c'est la vitesse maximale compatible avec l'hypothèse (irréaliste) de conversion intégrale. Le commentaire critique fait partie de la note.

#### Compléments de cours — Exercice 4 (électrochimie et énergie)

**Pile et demi-équations.** Une pile convertit de l'énergie chimique en énergie électrique par une réaction d'oxydoréduction. À l'anode (pôle négatif), l'espèce la plus réductrice s'oxyde ; à la cathode (pôle positif), l'oxydant est réduit. La réaction de pile est la somme des demi-équations, après équilibrage du nombre d'électrons. Dans la pile Daniell : $\mathrm{Zn} \to \mathrm{Zn^{2+}} + 2e^-$ et $\mathrm{Cu^{2+}} + 2e^- \to \mathrm{Cu}$.

**Pont salin.** Il ferme le circuit ionique et maintient l'électroneutralité : les anions migrent vers le compartiment anodique (où des cations sont produits), les cations vers le compartiment cathodique (où des cations sont consommés).

**Réactif limitant.** Comparer les rapports $n_i/\nu_i$ (quantité de matière sur coefficient stœchiométrique) : le plus petit désigne le réactif limitant. Attention aux espèces qui figurent dans l'équation mais ne sont pas des réactifs « dosables » (ici la lame de cuivre, produit de la réaction).

**Capacité et énergie d'une pile.** La capacité est la charge totale que la pile peut fournir : $Q = n(\mathrm{e^-})\,N_A\,e = I\,t$. Elle s'exprime en coulombs, ou en ampères-heures (1 Ah = 3 600 C). L'énergie transférée vaut $E = U\,I\,\Delta t$ ; pour un bloc de piles en série, les tensions s'ajoutent et la capacité reste celle d'un élément. Un bilan d'énergie permet de remonter à une vitesse ou à une durée, à condition de discuter les pertes (frottements, effet Joule, rendement du moteur).

**Lecture d'une courbe de décharge.** Une pile réelle débite un courant qui décroît lentement pendant la plus grande partie de sa vie, puis chute brutalement en fin de décharge. La durée de fonctionnement se lit à la chute brutale ; la capacité se déduit de l'intensité moyenne par $Q = I_{\text{moy}}\,t$. La cohérence avec la capacité constructeur est un bon contrôle du résultat.

## Bilan

**Méthodes à retenir** :

- **Modélisation physique et équation différentielle** : bilan des forces, projection sur l'axe imposé, équation $y' = ay + b$ résolue par « homogène + particulière », condition initiale, limite ; discussion critique du modèle (forces négligées, incertitude des données) (Q1–Q8).
- **Chimie moléculaire** : VSEPR (compter doublets liants et non liants, type $\mathrm{AX_nE_m}$), chiralité (quatre groupes différents, plans de symétrie), groupes caractéristiques et fonctions, règles CIP et configuration $R/S$ (Q9–Q14).
- **Physique des générateurs** : caractéristique $U(I)$ d'une source réelle, puissance $P = UI$ et son maximum, lecture d'un programme Python de calcul, rendement et identification d'une technologie (Q15–Q18).
- **Analyse** : croissances comparées, dérivée d'un produit et d'une composée, signe de la dérivée, TVI, réfutation d'une affirmation par contre-exemple, lecture d'algorithme (Q19–Q23).
- **Électrochimie et énergie** : polarité (convention du voltmètre + raisonnement chimique), demi-équations et réaction de pile, sens de migration dans le pont salin, réactif limitant, capacité $Q = n(\mathrm{e^-})N_A e = I\,t$, énergie $E = U\,I\,\Delta t$ et discussion des pertes (Q24–Q34).

**Prérequis à revoir** : équations différentielles linéaires du premier ordre ; limites et croissances comparées ; dérivation ; théorie VSEPR et stéréochimie ; oxydoréduction (demi-équations, couples, pont salin) ; unités d'énergie et de charge (J, C, Ah) ; lecture de graphiques et chiffres significatifs.

**Questions classiques transposables** : Q3–Q6 (modèle de chute avec frottement, équation $y' = ay + b$), Q9–Q10 (VSEPR et chiralité), Q13–Q14 (CIP et configuration), Q16–Q18 (puissance maximale et rendement d'un panneau), Q22–Q23 (affirmation et algorithme de seuil), Q27–Q28 (réactif limitant et capacité d'une pile), Q33–Q34 (autonomie et bilan d'énergie).

**Limites de la source** : la version texte du sujet omet le signe « − » de l'équation $(E)$ et l'exposant $0{,}02x$ de l'exercice 3, et ne contient ni les figures ni les formules développées. Ces points ont été rétablis d'après le sujet PDF de la même épreuve (figure 1, caractéristique $U(I)$, courbe $P(U)$, molécule A, courbe $I(t)$), sans rien inventer ; les lectures graphiques (0,27 m·s⁻¹, 1,61 V et 0,496 A, 28 h et 90 mA) sont données avec leur précision de lecture.
