# École polytechnique — Composition mathématique 1863 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Deux cercles sont donnés. Un point mobile du premier définit une tangente à ce cercle et une corde de contact au second. Il s’agit d’étudier leur point d’intersection, puis les changements de forme du lieu lorsque les deux cercles se déplacent. L’énoncé distingue trois tâches, sans les numéroter. Une élimination fournit la courbe algébrique, mais le tracé permet de distinguer les branches atteintes par une construction réelle et les points ajoutés par l’élimination.

## Composition mathématique

L’axe des centres organise les symétries. La position de l’axe radical par rapport au premier cercle décide ensuite du nombre de branches, de la présence d’un point double et du cas de décomposition.

### Équation du lieu

> [!INDICATION]
> Pour un cercle de centre $O'$, si $A$ et un point de contact $T$ sont donnés, écrire la perpendicularité de $AT$ et de $O'T$. En déduire une seule équation pour les deux points de contact.

> [!INDICATION]
> Choisir la droite des centres comme axe horizontal. Soustraire les équations des deux droites qui doivent passer par le point cherché.

#### Solution

Supposons d’abord les centres distincts. Prenons le centre de $C$ pour origine, la direction du centre de $C'$ pour axe horizontal et le rayon de $C$ pour unité. Ainsi $C$ est le cercle unité, et $C'$ a pour centre $(d,0)$, avec $d>0$, et pour rayon $r>0$. Posons

$$s=\frac{1+d^2-r^2}{2d}.$$

La droite $x=s$ est l’axe radical, c’est-à-dire la droite des points dont les puissances par rapport aux deux cercles sont égales. Écrivons $A=(t,v)$ avec $t^2+v^2=1$, et $M=(x,y)$. La tangente à $C$ en $A$ a pour équation $tx+vy=1$. Si $T$ est un point de tangence sur $C'$, la perpendicularité de $AT$ et du rayon $O'T$ donne $(A-O')\cdot(T-O')=r^2$. Les deux points de contact vérifient donc la même équation de droite. Pour $M$ elle s’écrit $(t-d)(x-d)+vy=r^2$.

En soustrayant les deux équations, on trouve $x=2s-t$. Ainsi les abscisses de $A$ et de $M$ sont symétriques par rapport à l’axe radical. Pour $-1<t<1$, la tangente à $C$ donne

$$x=2s-t,\qquad y=\frac{1-2st+t^2}{v},\qquad v=\pm\sqrt{1-t^2}.$$

D’où l’équation cartésienne de la courbe algébrique,

$$\boxed{\bigl[1-(2s-x)^2\bigr]y^2=(x^2-2sx+1)^2.}$$

Réciproquement, dès que $|2s-x|<1$, les deux choix de $v$ et la paramétrisation donnent exactement les points de cette équation. La construction avec **deux tangentes réelles distinctes** exige de plus $|A-O'|^2-r^2=2d(s-t)>0$, soit $t<s$. Pour $A$ intérieur à $C'$, l’équation de la corde de contact conserve un sens algébrique (la polaire), mais il n’y a pas de points de contact réels.

### Forme et décomposition

> [!INDICATION]
> Dans la paramétrisation, observer séparément le dénominateur, le numérateur et leurs zéros communs. Ceux-ci signalent le cas où l’équation peut se décomposer.

> [!INDICATION]
> Dans le cas où le numérateur change de signe, étudier aussi la pente des deux branches au point où elles se rencontrent.

#### Solution

Il suffit de discuter $s\ge0$ pour la forme de la courbe, car remplacer $(s,t,x)$ par $(-s,-t,-x)$ produit son image par symétrie. Notons

$$G(t)=\frac{1-2st+t^2}{\sqrt{1-t^2}},\qquad -1<t<1.$$

Les deux branches paramétrées sont $y=G(t)$ et $y=-G(t)$ à l’abscisse $x=2s-t$. Les variations et la courbure se lisent sur

$$G'(t)=\frac{3t-t^3-2s}{(1-t^2)^{3/2}},\qquad G''(t)=\frac{3(1-2st+t^2)}{(1-t^2)^{5/2}}.$$

**Cercles sécants, $|s|<1$.** Le numérateur $(t-s)^2+1-s^2$ reste strictement positif. Les deux branches sont séparées par l’axe horizontal et symétriques par rapport à lui. La branche positive tend vers $+\infty$ aux deux bords. Elle est strictement convexe et présente un unique minimum, puisque $3t-t^3$ augmente de $-2$ à $2$ sur $(-1,1)$. Les deux droites $x=2s-1$ et $x=2s+1$ sont asymptotes. Si $s=0$, la courbe est également symétrique par rapport à l’axe vertical. Pour deux tangentes réelles à $C'$, on retient sur chaque branche seulement $t<s$, avec le point de contact en limite à $t=s$.

**Cercles tangents, $|s|=1$.** Pour $s=1$, en utilisant $t=2-x$, l’équation se factorise en

$$(1-t)\bigl[(1+t)y^2-(1-t)^3\bigr]=0.$$

Le facteur $1-t$ donne la tangente commune $x=1$. L’autre facteur donne une **cissoïde**. En posant $u=1-t=x-1$, son équation est $y^2=u^3/(2-u)$, pour $0\le u<2$. Elle présente un rebroussement en $(1,0)$, de tangente horizontale, et une asymptote verticale $x=3$. La droite $x=1$ apparaît parce que les deux équations de droites coïncident pour $A=(1,0)$. Si l’on exige un point d’intersection unique, cette droite reste une composante de l’équation éliminée. La cissoïde en est la branche décrite par les positions voisines. Pour $s=-1$, la figure algébrique est l’image par symétrie. Avec $d>0$ et $s=-1$, $C$ est contenu dans $C'$ et aucune position voisine de $A$ ne fournit deux tangentes réelles.

**Cercles sans intersection, $|s|>1$.** Prenons $s>1$. Des deux zéros $t_\pm=s\pm\sqrt{s^2-1}$ du numérateur, seul $t_-$ appartient à $(-1,1)$. La fonction $G$ décroît strictement de $+\infty$ à $-\infty$ car $3t-t^3<2<2s$. Les branches ont toujours les deux asymptotes verticales et se coupent sur l’axe horizontal pour $t=t_-$. Leurs pentes à ce point, $-G'(t_-)$ et $G'(t_-)$, sont distinctes et non nulles. Chaque branche y a un **point d’inflexion** puisque $G''$ change de signe. À $t=t_+>1$, l’équation cartésienne admet également le point isolé $y=0$. En dehors de l’intervalle $[-1,1]$, son membre gauche est négatif ou nul et son membre droit positif ou nul, donc seule l’annulation du numérateur peut donner un point réel. Ce point isolé ne correspond à aucun $A$ réel. Si $s>1$, tout $A$ de $C$ est extérieur à $C'$. Si $s<-1$, tout $A$ est intérieur et seule la prolongation par les polaires décrit les branches.

![Figure 1 — Les branches de la courbe algébrique selon la position de l’axe radical. À droite, le point de croisement est un point d’inflexion de chaque branche.](figures/trois-positions.svg)

Pour $s^2\ne1$, les polynômes $1-t^2$ et $1-2st+t^2$ n’ont aucune racine commune, donc aucune composante verticale ne se détache. Les deux branches ne sont pas non plus deux facteurs polynomiaux en $t,y$. Une factorisation du second degré en $y$ fournirait une racine rationnelle en $t$, et par conséquent une racine carrée rationnelle de $1-t^2$. C’est impossible, car le carré d’une fraction rationnelle a des zéros et des pôles d’ordre pair, tandis que $1-t^2$ a deux zéros simples. Ainsi **la décomposition en droite et cissoïde a lieu exactement pour les cercles tangents à centres distincts**.

**Centres confondus.** Si $d=0$ et $r\ne1$, les deux droites ont le même vecteur normal $A$ mais les seconds membres $1$ et $r^2$ diffèrent. Aucune intersection finie n’existe. Si les cercles coïncident, pour tout $A$ la tangente et la polaire coïncident et la construction ne détermine aucun $M$ unique.

### Tangence aux intersections des cercles

> [!INDICATION]
> Si $A$ est un point commun aux deux cercles, quelle est son abscisse et vers quel point tend $M$ ? Comparer les pentes au moyen du paramètre $t$.

#### Solution

Pour $|s|<1$, les points communs sont $B_\pm=(s,\pm\sqrt{1-s^2})$. À $t=s$, on a $M=B_\pm$. Pour la branche qui correspond à $v=\pm\sqrt{1-t^2}$, le vecteur dérivé de $M(t)$ est $(-1,\pm G'(t))$. Or $G'(s)=s/\sqrt{1-s^2}$. Le vecteur dérivé en $B_\pm$ est donc perpendiculaire au rayon $(s,\pm\sqrt{1-s^2})$. **La tangente à la branche est la tangente à $C$ en ce point.** La même tangente est obtenue par passage à la limite du côté où les deux tangentes à $C'$ sont réelles.

Lorsque $|s|=1$, les points d’intersection se confondent et les deux cercles ont pour tangente commune la composante rectiligne de la quartique. Au contact, la cissoïde présente un rebroussement de tangente perpendiculaire à cette droite. La distinction des deux composantes précise ce que devient la tangence dans ce cas dégénéré.

> [!JURY]
> Le compte rendu de 1863 invite à suivre les branches lorsque les cercles passent de la séparation à la tangence puis à l’intersection. Au point double de la courbe, il faut examiner la pente de chaque branche. La seule présence d’un carré en posant $y=0$ ne donne pas la direction des tangentes.

## Bilan

Une fois l’abscisse du point mobile conservée comme paramètre, les trois régimes se distinguent par les zéros d’un seul trinôme. Il faut garder la condition d’existence des tangentes réelles au moment de revenir à la construction. Le cas de tangence entre les cercles montre aussi pourquoi une élimination peut ajouter une droite entière : deux équations indépendantes deviennent identiques pour un paramètre exceptionnel.
