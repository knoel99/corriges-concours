# Bac général Terminale — Mathématiques (spécialité) — Antilles, Guyane jour 2 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/10187b0cf6064151d7be4e84b3bca9ee1dd1704a#diff-158546585bcb0530c1caf11e025d865ab688365c31a35eb9c87a19b691d3468f) |

## Présentation du sujet

L’épreuve dure quatre heures. Les quatre exercices sont à traiter et la calculatrice est autorisée dans les conditions précisées par l’énoncé.

- **Exercice 1**. Le réseau de relais donne lieu à un arbre de probabilités, à des calculs sur une loi binomiale et une moyenne, puis à l’étude d’une suite définie par récurrence. Les trois parties sont indépendantes.
- **Exercice 2**. Le calcul d’une aire et d’un volume introduit l’étude du tétraèdre. Une normale, une intersection et un angle permettent ensuite de vérifier le critère d’adaptation aux débutants.
- **Exercice 3**. Quatre affirmations à justifier mobilisent les équations différentielles, la convexité et les limites.
- **Exercice 4**. Une lecture graphique prépare l’étude d’une dérivée, la recherche d’un extremum et la détermination d’une valeur moyenne.

L’arbre de l’exercice 1 et les premières questions de géométrie sont accessibles par des calculs directs. Garder davantage de temps pour l’inégalité de Bienaymé-Tchebychev et la recherche du maximum dans l’exercice 4, où plusieurs résultats doivent être reliés. Une première lecture des quatre exercices permet de commencer par ceux dont les méthodes sont familières.

## Exercice 1 (6 points)

## Partie A

On suit un même message sur deux relais. Dans un arbre pondéré, les poids sortant d’un même nœud s’additionnent à $1$. Le produit des poids le long d’un chemin donne la probabilité de l’intersection correspondante.

### Q1

> [!INDICATION]
> Distinguer les événements qui concernent le premier relais de ceux qui concernent le deuxième. Pour chaque nœud, utiliser la branche complémentaire dès que le premier poids est connu.

#### Solution

Le premier embranchement traduit l’état du message au premier relais. D’après l’énoncé, $A_1$ a pour probabilité $0{,}96$. Le poids restant vaut donc $0{,}04$. Au deuxième embranchement, on utilise la probabilité de rester sans erreur si le message était intact et la probabilité de correction s’il comportait des erreurs.

- **Vers $A_1$**, de poids $0{,}96$
  - Vers $A_2$, de poids $0{,}94$.
  - Vers $\overline{A_2}$, de poids $0{,}06$.
- **Vers $\overline{A_1}$**, de poids $0{,}04$
  - Vers $A_2$, de poids $0{,}35$.
  - Vers $\overline{A_2}$, de poids $0{,}65$.

### Q2

> [!INDICATION]
> Recenser les chemins qui se terminent par $A_2$. Calculer le poids de chacun en multipliant les poids de ses branches.

#### Solution

Un message reçu sans erreur au deuxième relais peut soit avoir été reçu sans erreur au premier, soit avoir été reçu avec des erreurs au premier puis corrigé. Comme ces deux situations sont disjointes, la formule des probabilités totales donne

$$
\begin{aligned}
P(A_2) &= P(A_1\cap A_2)+P(\overline{A_1}\cap A_2)\\
       &= 0{,}96\times 0{,}94+0{,}04\times 0{,}35\\
       &= 0{,}9024+0{,}014.
\end{aligned}
$$

$$
\boxed{P(A_2)=0{,}9164}
$$

### Q3

> [!INDICATION]
> Dans une probabilité conditionnelle, repérer l’événement qui détermine le groupe de messages étudié. Quels chemins contribuent au numérateur et au dénominateur ?

#### Solution

Ici, $A_2$ est l’événement sachant lequel on calcule la probabilité. Le dénominateur rassemble donc tous les messages reçus sans erreur au deuxième relais. Au numérateur, on prend seulement le chemin qui passe par $\overline{A_1}$ et aboutit à $A_2$.

$$
\begin{aligned}
P_{A_2}(\overline{A_1}) &= \frac{P(\overline{A_1}\cap A_2)}{P(A_2)}\\
                        &= \frac{0{,}04\times 0{,}35}{0{,}9164}.
\end{aligned}
$$

$$
\boxed{P_{A_2}(\overline{A_1})\approx 0{,}0153}
$$

**Parmi les messages reçus sans erreur au deuxième relais, environ 1,53 % comportaient des erreurs lors de leur réception par le premier relais.**

> [!METHODE]
> Pour interpréter $P_B(A)$, commencer par « parmi les cas où $B$ est réalisé », puis préciser la part de ces cas où $A$ est aussi réalisé.

## Partie B

Chaque série de tests fournit un nombre de résultats positifs. Une loi binomiale compte les succès dans un nombre fixé d’épreuves de Bernoulli indépendantes qui ont la même probabilité de succès.

### Q1a

> [!INDICATION]
> Appliquer la formule de la loi binomiale au nombre exact de résultats positifs demandé. Le coefficient binomial compte les choix possibles de leurs positions dans la série.

#### Solution

Le succès est l’obtention d’un test positif, de probabilité $0{,}04$. Pour un choix fixé des quatre positions positives, il y a quatre facteurs $0{,}04$ et quarante-six facteurs $0{,}96$. On multiplie par le nombre de choix de ces positions.

$$
P(X=4)=\binom{50}{4}(0{,}04)^4(0{,}96)^{46}.
$$

**La probabilité d’obtenir exactement quatre tests positifs est $0{,}09$ à $10^{-2}$ près.**

### Q1b

> [!INDICATION]
> Écrire l’événement contraire d’« au moins un test positif ». Sa probabilité se calcule directement.

#### Solution

L’événement contraire est $X=0$. Les cinquante tests sont alors négatifs, ce qui donne par indépendance

$$
P(X=0)=(0{,}96)^{50}.
$$

$$
\begin{aligned}
P(X\geq 1) &= 1-(0{,}96)^{50}\\
           &\approx 0{,}87.
\end{aligned}
$$

**La probabilité demandée vaut donc $0{,}87$ à $10^{-2}$ près.**

### Q1c

> [!INDICATION]
> Écrire les deux formules du cours pour une variable de loi $\mathcal B(n,p)$, puis remplacer les paramètres.

#### Solution

L’espérance d’un décompte binomial est $np$. La variance vaut $np(1-p)$.

$$
\begin{aligned}
E(X) &= 50\times 0{,}04\\
     &= 2.
\end{aligned}
$$

$$
\begin{aligned}
V(X) &= 50\times 0{,}04\times (1-0{,}04)\\
     &= 1{,}92.
\end{aligned}
$$

**Sur de nombreux échantillons de cinquante tests, le nombre moyen de tests positifs est de $2$ selon ce modèle. La variance du décompte vaut $1{,}92$.**

### Q2a

> [!INDICATION]
> Calculer l’espérance et la variance de la somme des $X_i$. Appliquer ensuite les règles de multiplication d’une variable aléatoire par une constante.

#### Solution

Posons $S=X_1+\dots+X_{25}$. La linéarité de l’espérance donne $E(S)=25\times 2$. Pour la variance, c’est l’indépendance des $X_i$ qui permet d’écrire $V(S)=25\times 1{,}92$.

Comme $M=\frac{S}{25}$, on divise l’espérance par $25$ et la variance par $25^2$.

$$
\begin{aligned}
E(M) &= \frac{25\times 2}{25}\\
     &= 2.
\end{aligned}
$$

$$
\begin{aligned}
V(M) &= \frac{25\times 1{,}92}{25^2}\\
     &= 0{,}0768.
\end{aligned}
$$

> [!METHODE]
> Le facteur d’échelle d’une variable entre au carré dans sa variance. Pour une moyenne de $n$ variables indépendantes de même variance, ce carré se combine avec le facteur $n$ de la somme.

### Q2b

> [!INDICATION]
> Calculer la distance de $7$ à l’espérance de $M$. Écrire l’intervalle ouvert de ce rayon centré sur l’espérance.

> [!INDICATION]
> Utiliser la positivité de $M$ pour comparer cet intervalle à l’événement demandé, puis appliquer l’inégalité au complémentaire de l’intervalle.

#### Solution

L’écart entre $2$ et $7$ vaut $5$. L’intervalle ouvert centré en $2$ de rayon $5$ est $]-3\,;\,7[$.

Comme $M$ est une moyenne de décomptes, elle prend des valeurs positives ou nulles. La condition $M<7$ est donc équivalente à $|M-2|<5$.

L’inégalité de Bienaymé-Tchebychev majore la probabilité d’un écart à l’espérance d’au moins $5$ par $\frac{V(M)}{5^2}$.

$$
P(|M-2|\geq 5)\leq \frac{0{,}0768}{5^2}.
$$

Cette borne vaut $0{,}003072$. En passant au complémentaire, on obtient

$$
P(M<7)\geq 0{,}996928.
$$

**Cette borne est strictement supérieure à $0{,}99$, donc la probabilité demandée aussi.**

## Partie C

On étudie l’évolution de la probabilité de recevoir un message intact. La récurrence fournit le rang suivant à partir du rang actuel. Le contrôle des différences successives permet ensuite d’appliquer le théorème de convergence des suites monotones.

### Q1

> [!INDICATION]
> Initialiser au rang $1$. Pour l’hérédité, écrire deux fois la relation de l’énoncé à des rangs consécutifs, puis les soustraire.

#### Solution

Au rang $1$, on calcule le premier terme fourni par la relation.

$$
\begin{aligned}
p_2 &= 0{,}59\times 0{,}96+0{,}35\\
    &= 0{,}9164.
\end{aligned}
$$

On a bien $p_2\leq p_1$. Supposons maintenant $p_{n+1}\leq p_n$ pour un entier $n\geq 1$. La soustraction des relations pour $p_{n+2}$ et $p_{n+1}$ élimine la constante $0{,}35$.

$$
p_{n+2}-p_{n+1}=0{,}59(p_{n+1}-p_n).
$$

Le facteur $0{,}59$ est positif. D’après l’hypothèse de récurrence, la différence à droite est négative ou nulle. Ainsi $p_{n+2}\leq p_{n+1}$, ce qui établit l’hérédité. **On a donc $p_{n+1}\leq p_n$ pour tout entier $n\geq 1$.**

### Q2

> [!INDICATION]
> Associer le sens de variation déjà obtenu à une borne fournie par l’interprétation de $p_n$.

#### Solution

La question précédente établit la décroissance. Comme $p_n$ est une probabilité, $p_n\geq 0$ pour tout $n$. Une suite décroissante et minorée converge. **La suite $(p_n)$ est donc convergente.**

### Q3

> [!INDICATION]
> Nommer la limite, puis passer à la limite des deux côtés de la relation de récurrence. Le décalage d’un rang conserve la limite.

#### Solution

Notons $\ell$ la limite de $(p_n)$. La suite décalée a la même limite. En passant à la limite dans la relation, on obtient

$$
\ell=0{,}59\ell+0{,}35.
$$

En regroupant les termes en $\ell$, on trouve $0{,}41\ell=0{,}35$. La valeur exacte est

$$
\boxed{\ell=\frac{35}{41}}
$$

**Pour un rang très grand, la probabilité de recevoir un message sans erreur est proche de 85,37 %.**

## Exercice 2 (5 points)

## Partie A

On prend le triangle $ABC$ comme base du tétraèdre. En repère orthonormé, la distance entre deux points se calcule à partir de la norme du vecteur qui les relie. Le projeté orthogonal d’un point sur un plan est le pied de la perpendiculaire menée depuis ce point.

### Q1a

> [!INDICATION]
> Comparer les deux côtés issus de $C$ en calculant les normes de $\overrightarrow{AC}$ et $\overrightarrow{BC}$.

#### Solution

Le point $A$ est l’origine. Pour obtenir un vecteur entre deux points, on retranche les coordonnées du point de départ à celles du point d’arrivée.

$$
\overrightarrow{AC}=\begin{pmatrix}\frac94\\3\\0\end{pmatrix}
$$

$$
\overrightarrow{BC}=\begin{pmatrix}-\frac94\\3\\0\end{pmatrix}
$$

Les deux vecteurs ont des coordonnées de mêmes carrés. Ainsi, les longueurs $AC$ et $BC$ sont toutes les deux égales à

$$
\sqrt{\left(\frac94\right)^2+3^2}=\frac{15}{4}.
$$

**Les deux côtés issus de $C$ ont la même longueur, donc $ABC$ est isocèle en $C$.**

### Q1b

> [!INDICATION]
> Prendre $[AB]$ pour base. Repérer le point de ce segment qui a la même abscisse que $C$.

#### Solution

Le milieu $I$ de $[AB]$ a pour coordonnées $(\frac94\,;\,0\,;\,0)$. Le segment $[IC]$ est parallèle à l’axe des ordonnées et $[AB]$ est porté par l’axe des abscisses.

Le triangle a donc pour hauteur issue de $C$ le segment $[CI]$, de longueur $3\,\mathrm m$. Sa base $[AB]$ a pour longueur $\frac92\,\mathrm m$.

$$
\begin{aligned}
\mathcal A_{ABC} &= \frac12\times\frac92\times 3\,\mathrm{m}^2\\
                 &= \frac{27}{4}\,\mathrm{m}^2.
\end{aligned}
$$

**L’aire est $6{,}75\,\mathrm{m}^2$.**

### Q2a

> [!INDICATION]
> Vérifier que les trois points satisfont l’équation proposée. Quelle propriété de ces points permet d’identifier le plan par cette seule vérification ?

#### Solution

Les cotes de $A$, $B$ et $C$ sont toutes nulles. Le plan d’équation $z=0$ contient donc ces points.

La droite $(AB)$ est l’axe des abscisses. Le point $C$ a une ordonnée non nulle, donc les trois points sont non alignés. Ils déterminent un unique plan. **Le plan $(ABC)$ a bien pour équation $z=0$.**

### Q2b

> [!INDICATION]
> Vérifier séparément que $H$ appartient au plan et que le vecteur $\overrightarrow{HD}$ est normal à ce plan.

#### Solution

Le point $H$ a une cote nulle, donc il appartient à $(ABC)$. Les deux premières coordonnées de $D$ et $H$ sont égales et leurs cotes diffèrent de $3$.

$$
\overrightarrow{HD}=3\vec k.
$$

Dans le repère orthonormé, le plan $z=0$ a pour directions $\vec i$ et $\vec j$. Le vecteur $\vec k$ est perpendiculaire à ces deux directions. La droite $(HD)$ est ainsi perpendiculaire à $(ABC)$.

**Le point $H$ est le projeté orthogonal de $D$ sur $(ABC)$.**

### Q3

> [!INDICATION]
> Choisir la base dont l’aire a déjà été calculée. Utiliser la distance de $D$ à son projeté sur cette base pour obtenir la hauteur.

#### Solution

En prenant $ABC$ pour base, on connaît son aire $\frac{27}{4}\,\mathrm{m}^2$. Le projeté orthogonal calculé à la question précédente donne la hauteur $DH$, qui mesure $3\,\mathrm m$. La formule du volume donne

$$
\begin{aligned}
V &= \frac13\times\frac{27}{4}\times 3\,\mathrm{m}^3\\
  &= 6{,}75\,\mathrm{m}^3.
\end{aligned}
$$

**Le volume du module est de $6{,}75\,\mathrm{m}^3$.**

## Partie B

On construit une droite normale à une face puis son intersection avec le plan de la base. Pour établir qu’un vecteur non nul est normal à un plan, il suffit de vérifier qu’il est orthogonal à deux directions non colinéaires du plan.

### Q1a

> [!INDICATION]
> Calculer les produits scalaires avec deux vecteurs issus de $B$. Vérifier d’abord que ces deux vecteurs définissent bien deux directions distinctes.

#### Solution

Les coordonnées utiles sont

$$
\overrightarrow{BC}=\begin{pmatrix}-\frac94\\3\\0\end{pmatrix}
$$

$$
\overrightarrow{BD}=\begin{pmatrix}-3\\1\\3\end{pmatrix}
$$

Le premier vecteur est non nul et sa cote est nulle. Le second a une cote non nulle. Ils sont donc non colinéaires et donnent deux directions du plan $(BCD)$. Avec $\vec n$ de coordonnées $(4\,;\,3\,;\,3)$, on trouve

$$
\begin{aligned}
\vec n\cdot\overrightarrow{BC} &= 4\left(-\frac94\right)+3\times 3\\
                               &= 0.
\end{aligned}
$$

$$
\begin{aligned}
\vec n\cdot\overrightarrow{BD} &= 4(-3)+3\times 1+3\times 3\\
                               &= 0.
\end{aligned}
$$

**Le vecteur $\vec n$ est normal au plan $(BCD)$.**

### Q1b

> [!INDICATION]
> Lire les coefficients de $x$, $y$ et $z$ dans les coordonnées du vecteur normal. Utiliser un point du plan pour trouver le terme constant.

#### Solution

Un vecteur normal de coordonnées $(a\,;\,b\,;\,c)$ permet d’écrire l’équation du plan sous la forme $ax+by+cz+d=0$. Ici, on part de $4x+3y+3z+d=0$. Le point $B$ appartient au plan et ses coordonnées rendent le calcul immédiat.

$$
4\times\frac92+d=0.
$$

On trouve $d=-18$. **Une équation cartésienne du plan est donc la suivante.**

$$
\boxed{4x+3y+3z-18=0}
$$

### Q1c

> [!INDICATION]
> Prendre comme point de départ $D$. Quel vecteur donne la direction d’une droite orthogonale à $(BCD)$ ?

#### Solution

Le vecteur normal $\vec n$ dirige $\Delta$. Un point $M$ de cette droite vérifie donc

$$
\overrightarrow{DM}=t\vec n.
$$

On ajoute les composantes de $t\vec n$ aux coordonnées de $D$.

$$
\boxed{\begin{cases}
x=\frac32+4t\\
y=1+3t\\
z=3+3t
\end{cases}}
$$

Le paramètre $t$ parcourt $\mathbb R$.

### Q2

> [!INDICATION]
> Dans la représentation paramétrique, utiliser la coordonnée imposée par le plan $(ABC)$ pour déterminer $t$.

#### Solution

Un point de $\Delta$ a pour cote $3+3t$. Son appartenance à $(ABC)$ impose

$$
3+3t=0.
$$

On obtient $t=-1$. Pour cette valeur du paramètre, l’abscisse vaut $\frac32-4$ et l’ordonnée vaut $1-3$. **Le point d’intersection est $L(-\frac52\,;\,-2\,;\,0)$.**

### Q3

> [!INDICATION]
> Identifier le triangle rectangle qui contient l’angle $\widehat{LDH}$. Calculer d’abord les longueurs $DH$ et $HL$.

> [!INDICATION]
> Calculer le cosinus de l’angle dans ce triangle et le comparer exactement au cosinus de $60^\circ$.

#### Solution

Les points $H$ et $L$ appartiennent au plan $(ABC)$. Puisque $(DH)$ est perpendiculaire à ce plan, elle est perpendiculaire à $(HL)$.

Le triangle $DHL$ est rectangle en $H$ et on connaît $DH=3\,\mathrm m$. Pour calculer $HL$, on utilise les écarts d’abscisse et d’ordonnée, égaux à $-4$ et $-3$.

$$
\begin{aligned}
HL &= \sqrt{(-4)^2+(-3)^2}\,\mathrm m\\
   &= 5\,\mathrm m.
\end{aligned}
$$

Le théorème de Pythagore donne $DL=\sqrt{34}\,\mathrm m$. Le côté adjacent à l’angle en $D$ est $[DH]$, et son hypoténuse est $[DL]$.

$$
\cos(\widehat{LDH})=\frac{3}{\sqrt{34}}.
$$

On a $34<36$, d’où $\sqrt{34}<6$. Ainsi $\cos(\widehat{LDH})>\frac12$. Comme $\cos(60^\circ)=\frac12$ et que le cosinus est strictement décroissant sur $[0^\circ\,;\,180^\circ]$, on en déduit **$\widehat{LDH}<60^\circ$. Le module est adapté aux débutants.**

> [!METHODE]
> Une comparaison exacte des cosinus permet de décider une inégalité stricte même avec un angle proche du seuil. Ici, la calculatrice donnerait environ $59{,}04^\circ$.

## Exercice 3 (4 points)

Chaque affirmation appelle un verdict et une justification. Pour une propriété sur tout un intervalle, un contre-exemple suffit à établir qu’elle est fausse.

### Q1a

> [!INDICATION]
> Résoudre d’abord l’équation différentielle avec la condition initiale. Calculer ensuite l’ordonnée de la courbe à l’abscisse annoncée.

#### Solution

Une équation de la forme $y'=ay$ admet pour solutions les fonctions $x\mapsto C\mathrm e^{ax}$ avec $C$ réel. Ici, $a=-2$. Comme $f(0)=1$, on a $C=1$.

On évalue la fonction à l’abscisse donnée dans l’affirmation.

$$
\begin{aligned}
f(\ln 2) &= \mathrm e^{-2\ln 2}\\
         &= \bigl(\mathrm e^{\ln 2}\bigr)^{-2}\\
         &= \frac14.
\end{aligned}
$$

**L’affirmation 1 est fausse.** Le point de la courbe d’abscisse $\ln 2$ a pour ordonnée $\frac14$. L’ordonnée annoncée est $\frac12$.

### Q1b

> [!INDICATION]
> Relier la position d’une courbe par rapport à ses tangentes à la convexité de la fonction. Calculer la dérivée seconde et étudier son signe sur l’intervalle donné.

#### Solution

Les dérivées sont

$$
f'(x)=1+\sin x.
$$

$$
f''(x)=\cos x.
$$

Sur $[\frac{\pi}{2}\,;\,\pi]$, le cosinus est négatif ou nul. La fonction $f$ est donc concave et sa courbe se situe sous ses tangentes sur cet intervalle.

En $\pi$, on a $f'(\pi)=1$ et $f(\pi)=\pi+1$. La tangente a donc pour équation $y=x+1$.

Pour tout $x\in[\frac{\pi}{2}\,;\,\pi[$, la propriété $\cos x>-1$ donne $f(x)<x+1$. **L’affirmation 2 est fausse.**

> [!METHODE]
> Une fonction dérivable convexe a sa courbe au-dessus de ses tangentes. Pour une fonction concave, les tangentes donnent des majorations.

### Q1c

> [!INDICATION]
> Encadrer le terme contenant le sinus avec deux fonctions dont les limites sont connues. Revenir à la définition d’une asymptote horizontale.

#### Solution

Le sinus est compris entre $-1$ et $1$. En divisant par $x>0$, on obtient

$$
\left|\frac{\sin x}{x}\right|\leq\frac1x.
$$

Comme $\frac1x$ tend vers $0$ en $+\infty$, le théorème d’encadrement donne

$$
\lim_{x\to+\infty}\frac{\sin x}{x}=0.
$$

En ajoutant $1$, on obtient une limite finie égale à $1$ pour $f$. **L’affirmation 3 est vraie. La droite $y=1$ est asymptote horizontale en $+\infty$.**

### Q2

> [!INDICATION]
> Dériver la fonction proposée, puis substituer la fonction et sa dérivée dans le membre de gauche de l’équation.

#### Solution

Pour vérifier qu’une fonction est solution, on contrôle l’égalité de l’équation pour tout $x$ du domaine. La dérivée de $\mathrm e^{3x}$ vaut $3\mathrm e^{3x}$. Par conséquent,

$$
f'(x)=2-3\mathrm e^{3x}.
$$

En substituant, les deux termes exponentiels se compensent.

$$
\begin{aligned}
f'(x)-3f(x) &= 2-3\mathrm e^{3x}-3(2x-\mathrm e^{3x})\\
            &= 2-6x.
\end{aligned}
$$

**L’affirmation 4 est vraie.**

## Exercice 4 (5 points)

## Partie A — Étude d’un premier cas particulier

Les variations de la primitive se déduisent du signe de $f_2$. Pour reconnaître les dérivées de $f_2$, on observe ses variations et sa convexité.

### Q1

> [!INDICATION]
> Identifier la dérivée de $F_2$. Sur le graphique, relever les intersections de la courbe pleine avec l’axe des abscisses, puis observer sa position entre ces intersections.

#### Solution

La dérivée de $F_2$ est $f_2$. Le signe qui compte est celui de l’ordonnée de la courbe $\mathcal C_2$.

Sur le graphique de la page 7, la courbe coupe l’axe horizontal en deux points d’abscisses $a$ et $b$. À la précision du dessin, ces abscisses valent environ $0{,}3$ et $2{,}5$ dans cet ordre.

- **Sur $]0\,;\,a]$**, $F_2$ est décroissante, car $f_2$ est négative à l’intérieur.
- **Sur $[a\,;\,b]$**, $F_2$ est croissante, car $f_2$ est positive à l’intérieur.
- **Sur $[b\,;\,3]$**, $F_2$ est décroissante, car $f_2$ est négative à l’intérieur.

La courbe pleine fournit donc un minimum local de $F_2$ en $a$ et un maximum local en $b$, par les changements de signe de sa dérivée.

> [!PIEGE]
> Le signe de $f_2$ se lit par rapport à l’axe horizontal. La pente de $\mathcal C_2$ sert à lire le signe de $f_2'$.

### Q2

> [!INDICATION]
> Repérer où la courbe monte, puis où elle descend. Rechercher une courbe candidate dont l’ordonnée change de signe au point où la tangente est horizontale.

> [!INDICATION]
> Utiliser le point d’inflexion $A$ et sa tangente pour repérer le changement de convexité. Quel signe la dérivée seconde doit-elle avoir de chaque côté de $A$ ?

#### Solution

Au début, $\mathcal C_2$ monte. Elle atteint un maximum entre $0$ et $1$, puis elle descend. La dérivée $f_2'$ est donc d’abord positive, nulle au maximum de $f_2$, puis négative. **La courbe 1 représente $f_2'$.**

Avant $A$, $\mathcal C_2$ est concave. Après $A$, elle est convexe. Cela correspond à une dérivée seconde négative puis positive, avec un changement de signe entre $1$ et $2$. **La courbe 2 représente $f_2''$.**

Les formules donnent un contrôle de cette lecture. En dérivant l’expression de $f_2$, on trouve

$$
f_2'(x)=-1-\frac{2\ln x}{x^2}.
$$

$$
f_2''(x)=\frac{2(2\ln x-1)}{x^3}.
$$

Le zéro de la dérivée seconde est $\sqrt{\mathrm e}$, entre $1$ et $2$. La courbe 3 coupe l’axe horizontal après $2$, ce qui l’écarte pour $f_2''$.

## Partie B — Étude d’un second cas particulier

L’étude de $f_1'$ combine limites et variations. Elle sert à déterminer le signe de $f_1'$, puis à encadrer l’abscisse du maximum de $f_1$.

### Q1a

> [!INDICATION]
> Dériver le terme $1-x$, puis appliquer la règle du quotient au terme contenant le logarithme. Simplifier le premier produit du numérateur.

#### Solution

Dans le quotient, le numérateur est $1+\ln x$ et sa dérivée est $\frac1x$. Le dénominateur est $x$ et sa dérivée vaut $1$. La règle du quotient, valable ici sur $]0\,;\,+\infty[$, donne

$$
\begin{aligned}
f_1'(x) &= -1+\frac{(1/x)x-(1+\ln x)}{x^2}\\
        &= -1+\frac{1-(1+\ln x)}{x^2}.
\end{aligned}
$$

$$
\boxed{f_1'(x)=-1-\frac{\ln x}{x^2}}
$$

### Q1b

> [!INDICATION]
> Faire apparaître le quotient $\frac{\ln x}{x}$ pour utiliser une limite de croissance comparée.

#### Solution

On écrit

$$
\frac{\ln x}{x^2}=\frac{\ln x}{x}\times\frac1x.
$$

En $+\infty$, le premier facteur tend vers $0$ par croissance comparée et le deuxième tend aussi vers $0$. Le quotient de l’expression de $f_1'$ tend donc vers $0$.

$$
\boxed{\lim_{x\to+\infty}f_1'(x)=-1}
$$

### Q2a

> [!INDICATION]
> Étudier le signe de $2\ln x-1$ en utilisant les variations du logarithme. Évaluer ensuite $f_1'$ au point où $f_1''$ s’annule.

#### Solution

La dérivée de $f_1'$ est $f_1''$. Sur $]0\,;\,+\infty[$, le dénominateur $x^3$ est positif, donc la dérivée seconde a le signe du numérateur.

L’équation $2\ln x-1=0$ revient à $\ln x=\frac12$ et a pour solution $\sqrt{\mathrm e}$. Comme le logarithme est strictement croissant, le signe de $f_1''$ est négatif avant $\sqrt{\mathrm e}$ et positif après.

**La fonction $f_1'$ décroît strictement sur $]0\,;\,\sqrt{\mathrm e}]$ et croît strictement sur $[\sqrt{\mathrm e}\,;\,+\infty[$.** Son extremum est donc un minimum. On utilise $\ln(\sqrt{\mathrm e})=\frac12$ et $(\sqrt{\mathrm e})^2=\mathrm e$.

$$
\boxed{f_1'(\sqrt{\mathrm e})=-1-\frac{1}{2\mathrm e}}
$$

### Q2b

> [!INDICATION]
> Écrire le terme variable comme un produit avec $-\ln x$. Déterminer les limites des deux facteurs à droite de $0$.

#### Solution

Pour $x>0$, on a

$$
f_1'(x)=-1+(-\ln x)\frac1{x^2}.
$$

En $0^+$, $-\ln x$ tend vers $+\infty$. Le deuxième facteur, $\frac1{x^2}$, tend aussi vers $+\infty$.

Le produit tend vers $+\infty$ et l’ajout de la constante $-1$ conserve cette limite.

$$
\boxed{\lim_{x\to 0^+}f_1'(x)=+\infty}
$$

### Q2c

> [!INDICATION]
> Sur la partie décroissante du tableau de variations de $f_1'$, vérifier les hypothèses du théorème des valeurs intermédiaires.

> [!INDICATION]
> Contrôler le signe de $f_1'$ sur la partie croissante. Une fois le signe établi partout, en déduire les variations de $f_1$.

#### Solution

La fonction $f_1'$ est continue sur $]0\,;\,+\infty[$. Sa limite en $0^+$ est $+\infty$, donc elle est positive assez près de $0$. Sa valeur en $\sqrt{\mathrm e}$ est négative.

Le théorème des valeurs intermédiaires donne un zéro entre un point où la dérivée est positive et $\sqrt{\mathrm e}$. La décroissance stricte sur $]0\,;\,\sqrt{\mathrm e}]$ assure l’unicité sur cet intervalle.

Sur $[\sqrt{\mathrm e}\,;\,+\infty[$, le logarithme est positif et l’expression de $f_1'$ est strictement négative. On a donc un unique zéro $\alpha$ sur $]0\,;\,+\infty[$.

La dérivée de $f_1$ est positive sur $]0\,;\,\alpha[$ et négative sur $]\alpha\,;\,+\infty[$. **La fonction $f_1$ croît jusqu’en $\alpha$, puis décroît. Son maximum est atteint en $\alpha$.**

### Q2d

> [!INDICATION]
> Déterminer le signe de $d(u)$ tant que $u$ est à gauche de $\alpha$. Choisir un pas égal à la précision demandée.

#### Solution

Pour $x>0$, la fonction $d$ renvoie la valeur $f_1'(x)$. Elle est positive à gauche de $\alpha$, nulle en $\alpha$ et négative à droite. Il faut donc avancer tant que le test répond que $u$ est à gauche de la racine.

```python
from math import log as ln


def d(x):
    return -1 - ln(x) / x**2


def alpha():
    u = 0.5
    while d(u) > 0:
        u = u + 0.01
    return u
```

Pour vérifier le dernier pas, on évalue $d(0{,}65)\approx 0{,}0196$ et $d(0{,}66)\approx -0{,}0461$. La racine $\alpha$ est donc strictement comprise entre $0{,}65$ et $0{,}66$.

En partant de $0{,}50$, les pas successifs conduisent à $0{,}65$, puis à $0{,}66$, où le test devient faux. **Le programme renvoie environ $0{,}66$, avec une erreur inférieure à $10^{-2}$.**

> [!METHODE]
> Un balayage à pas fixe encadre la racine par la dernière valeur pour laquelle le test est vrai et la première pour laquelle il est faux. La largeur de cet encadrement est le pas.

## Partie C — $k$ quelconque

La famille s’écrit comme la somme d’un polynôme et d’un multiple de $h$. La linéarité de l’intégrale permet de calculer la valeur moyenne pour tout $k$ à partir de deux intégrales.

### Q1

> [!INDICATION]
> Dériver le carré en identifiant la fonction intérieure, puis comparer le résultat à $h(x)$.

#### Solution

Si $u$ est dérivable, la dérivée de $\frac12 u^2$ est $uu'$. Ici, $u(x)=1+\ln x$ et $u'(x)=\frac1x$. Pour $x>0$,

$$
\begin{aligned}
H'(x) &= (1+\ln x)\frac1x\\
      &= h(x).
\end{aligned}
$$

**La fonction $H$ est donc une primitive de $h$ sur $]0\,;\,+\infty[$.**

### Q2

> [!INDICATION]
> Exprimer la valeur moyenne à l’aide d’une intégrale. Quel est l’effet du facteur $\frac1{\mathrm e-1}$ sur l’annulation de la moyenne ?

> [!INDICATION]
> Intégrer séparément $1-x$ et $kh(x)$. Réutiliser la primitive de $h$ pour isoler $k$ dans l’équation.

#### Solution

Pour une fonction continue sur $[a\,;\,b]$, la valeur moyenne est $\frac1{b-a}\int_a^b f(x)\,\mathrm dx$. La longueur de l’intervalle est $\mathrm e-1>0$. La moyenne de $f_k$ est donc nulle exactement lorsque son intégrale sur $[1\,;\,\mathrm e]$ est nulle.

Pour le terme polynomial,

$$
\begin{aligned}
\int_1^{\mathrm e}(1-x)\,\mathrm dx
&= \left[x-\frac{x^2}{2}\right]_1^{\mathrm e}\\
&= \mathrm e-\frac{\mathrm e^2}{2}-\frac12\\
&= -\frac{(\mathrm e-1)^2}{2}.
\end{aligned}
$$

Pour le terme contenant $h$, on a $H(\mathrm e)=2$ et $H(1)=\frac12$.

$$
\begin{aligned}
\int_1^{\mathrm e} h(x)\,\mathrm dx &= H(\mathrm e)-H(1)\\
                                   &= \frac32.
\end{aligned}
$$

Par linéarité, l’annulation de l’intégrale impose donc

$$
-\frac{(\mathrm e-1)^2}{2}+\frac32 k=0.
$$

Cette équation affine a une unique solution, qui est strictement positive puisque $\mathrm e>1$.

$$
\boxed{k=\frac{(\mathrm e-1)^2}{3}}
$$

**Il existe bien une unique valeur admissible de $k$ qui donne une valeur moyenne nulle.**

## Bilan

- Dans un arbre, multiplier les poids sur chaque chemin et additionner les probabilités des chemins disjoints qui réalisent l’événement demandé. Pour une moyenne de variables indépendantes, repérer le carré du facteur qui intervient dans la variance.
- En géométrie dans l’espace, justifier une projection par l’appartenance au plan et l’orthogonalité. Pour une intersection droite-plan, remplacer les coordonnées par leurs expressions en fonction du paramètre.
- Pour relier convexité et tangentes, déterminer le signe de la dérivée seconde sur l’intervalle précis. Quand une fonction est proposée comme solution d’une équation différentielle, la substitution suffit à la vérifier.
- Pour prouver l’unicité d’un zéro, combiner la continuité, un changement de signe et la stricte monotonie, puis contrôler le domaine restant. Pour une valeur moyenne nulle, résoudre l’équation d’annulation de l’intégrale.
