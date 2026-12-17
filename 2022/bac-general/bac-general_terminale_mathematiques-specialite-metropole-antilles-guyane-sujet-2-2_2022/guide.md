# Bac général Terminale — Mathématiques (spécialité) — Métropole Antilles-Guyane sujet 2 (2) 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d8bad7c976f1558e75c371329cb9d7eefa7f25e9#diff-64ff1274315cf51653032cda9d2978204ace51ed76e8182eb88960a8dd60e5af) |

## Présentation du sujet

Le 12 mai 2022, les candidats disposaient de **4 heures** pour traiter **trois exercices au choix parmi quatre** (sujet 22-MATJ2ME1). Chaque exercice valait 7 points, le total étant ramené sur 20. La calculatrice avec mode examen actif ou sans mémoire était autorisée.

Ce guide traite les quatre exercices. Les numéros Q1 à Q40 permettent de retrouver chaque sous-question, avec son repère d’origine dans la solution.

- **Exercice 1, Q1 à Q10.** Du résultat d’un test à l’état de santé du coyote, il faut changer de groupe de référence. La partie B étudie plusieurs captures.
- **Exercice 2, Q11 à Q16.** Le QCM commence par la lecture du graphique d’une dérivée et se termine par trois questions sur les suites.
- **Exercice 3, Q17 à Q25.** La projection d’un point sur un plan permet de calculer des aires et des volumes dans un cube. La dernière question tient compte du rectificatif officiel.
- **Exercice 4, Q26 à Q40.** L’étude d’un polynôme et d’une fonction exponentielle permet de comparer deux trajectoires de balle de golf.

**Gestion du temps.** On peut réserver 10 minutes au choix des exercices, 70 minutes à chacun et 20 minutes à la relecture. Le QCM demande peu de rédaction. L’exercice 4 est le plus long, mais les questions sur les angles restent accessibles même si l’étude de $g$ a posé problème. Dans le cube, les coordonnées et l’aire de $EFG$ se lisent facilement.

## Exercice 1 — Probabilités (7 points)

On note $M$ l’événement « le coyote est malade » et $T$ l’événement « le test est positif ». Une barre désigne l’événement contraire.

## Partie A

**Rappel de cours.** Dans un arbre, chaque branche porte une probabilité calculée parmi les individus arrivés à son point de départ. On multiplie les probabilités le long d’un chemin. On additionne celles des chemins incompatibles qui réalisent l’événement cherché.

### Q1
> [!INDICATION]
> Placer d’abord la proportion de coyotes malades. À quel groupe s’applique le pourcentage de 95 % donné dans le texte ?

> [!INDICATION]
> Sur chacun des deux embranchements de droite, repérer si l’énoncé donne la branche du test positif ou celle du test négatif. Compléter à 1 au même nœud.

#### Solution

**1.** La proportion de malades vaut $0{,}70$, celle de non-malades vaut donc $0{,}30$. Parmi les malades, la probabilité d’un test négatif est $1-0{,}97$. Parmi les non-malades, celle d’un test positif est $1-0{,}95$.

```text
Départ
├── 0,70  Malade (M)
│   ├── 0,97  Test positif
│   └── 0,03  Test négatif
└── 0,30  Non malade
    ├── 0,05  Test positif
    └── 0,95  Test négatif
```

On vérifie que les deux branches partant de chacun des trois nœuds ont pour somme 1.

### Q2
> [!INDICATION]
> Le mot « et » impose deux conditions simultanées. Suivre le chemin qui les satisfait toutes les deux.

#### Solution

**2.** On suit le chemin « malade, test positif ». La seconde probabilité est calculée sachant que le coyote est malade.

$$
\begin{aligned}
P(M\cap T)&=P(M)P_M(T)\\
&=0{,}70\times 0{,}97\\
&=\boxed{0{,}679}.
\end{aligned}
$$

Dans l’ensemble de la population, **67,9 %** des coyotes sont donc à la fois malades et positifs au test.

### Q3
> [!INDICATION]
> Repérer toutes les feuilles « test positif ». Le chemin de la question précédente en atteint une. Quelle est l’autre possibilité ?

#### Solution

**3.** Un test positif peut aussi concerner un coyote indemne. Ce deuxième chemin a pour probabilité

$$
\begin{aligned}
P(\overline M\cap T)&=P(\overline M)P_{\overline M}(T)\\
&=0{,}30\times 0{,}05\\
&=0{,}015.
\end{aligned}
$$

Comme $M$ et $\overline M$ forment une partition, la formule des probabilités totales donne

$$
\begin{aligned}
P(T)&=P(M\cap T)+P(\overline M\cap T)\\
&=0{,}679+0{,}015\\
&=\boxed{0{,}694}.
\end{aligned}
$$

> [!METHODE]
> Un contrôle utile consiste à calculer également la probabilité d’un test négatif à partir des deux autres chemins. En additionnant les deux résultats, on doit retrouver 1.

### Q4
> [!INDICATION]
> Dans « malade sachant que le test est positif », la partie qui suit « sachant que » fixe le dénominateur. Quel résultat de la partie A lui correspond ?

#### Solution

**4.** Parmi les coyotes testés positifs, on cherche la proportion de malades. Par définition de la probabilité conditionnelle,

$$
\begin{aligned}
P_T(M)&=\frac{P(M\cap T)}{P(T)}\\
&=\frac{0{,}679}{0{,}694}\\
&\approx 0{,}978386.
\end{aligned}
$$

La valeur prédictive positive arrondie au millième est **0,978**.

> [!PIEGE]
> Les 97 % de l’énoncé concernent les tests positifs parmi les malades. Sur l’arbre, cette proportion se lit sur une branche. Pour obtenir la proportion des malades parmi les tests positifs, il faut tenir compte des deux chemins qui aboutissent à un test positif.

### Q5
> [!INDICATION]
> Pour un résultat négatif, quel état de santé rend le résultat correct ? Écrire la probabilité de cet état sachant que le test est négatif.

> [!INDICATION]
> Le dénominateur s’obtient par complément de la probabilité calculée en Q3. Le numérateur correspond à un seul chemin.

#### Solution

**5. a.** La **valeur prédictive négative** est la probabilité que le coyote soit indemne sachant que son test est négatif. Le groupe de référence a pour probabilité

$$
\begin{aligned}
P(\overline T)&=1-P(T)\\
&=0{,}306.
\end{aligned}
$$

Le chemin « non malade, test négatif » a pour probabilité $0{,}30\times 0{,}95$, soit $0{,}285$. On en déduit

$$
\begin{aligned}
P_{\overline T}(\overline M)&=\frac{P(\overline M\cap\overline T)}{P(\overline T)}\\
&=\frac{0{,}285}{0{,}306}\\
&\approx\boxed{0{,}931}.
\end{aligned}
$$

### Q6
> [!INDICATION]
> Former deux groupes selon le résultat du test. Comparer, dans chacun, la proportion de coyotes pour lesquels le test indique correctement l’état de santé.

#### Solution

**5. b.** On peut lire les probabilités sur un effectif théorique de 1 000 coyotes. Les quatre cases intérieures s’obtiennent en multipliant les probabilités des chemins par 1 000.

$$
\begin{array}{l|rr|r}
&\text{Test positif}&\text{Test négatif}&\text{Total}\\
\hline
\text{Malade}&679&21&700\\
\text{Non malade}&15&285&300\\
\hline
\text{Total}&694&306&1\,000
\end{array}
$$

Parmi les 694 tests positifs, 679 concernent des coyotes malades, soit environ **97,8 %**. Parmi les 306 tests négatifs, 285 concernent des coyotes indemnes, soit environ **93,1 %**.

**La valeur prédictive positive est la plus élevée.** Dans cette population, un test positif indique plus sûrement la présence de la maladie qu’un test négatif n’indique son absence.

## Partie B

**Rappel de cours.** Dans $n$ épreuves de Bernoulli indépendantes de même paramètre $p$, le nombre de succès suit la loi binomiale $\mathcal B(n\,;p)$. Pour compter les issues donnant exactement $k$ succès, on choisit les positions de ces succès.

### Q7
> [!INDICATION]
> Préciser ce que compte $X$. Identifier ensuite le nombre d’essais, le succès d’un essai et le rôle du tirage avec remise.

#### Solution

**1. a.** Chaque test est positif ou négatif. Puisque $X$ compte les tests positifs, la probabilité de succès est $p=P(T)$, soit $0{,}694$.

Les cinq captures sont assimilées à des tirages avec remise. Les épreuves de Bernoulli sont donc indépendantes et de même paramètre. Ainsi,

$$\boxed{X\sim\mathcal B(5\,;0{,}694)}.$$

> [!PIEGE]
> La probabilité de succès dépend de ce que l’on compte. Le paramètre $0{,}70$ conviendrait pour compter les coyotes malades.

### Q8
> [!INDICATION]
> Commencer par le cas où seul le premier test est positif. Combien de choix a-t-on pour la position de l’unique test positif ?

#### Solution

**1. b.** Notons $p_k$ la probabilité d’obtenir exactement $k$ tests positifs. Un test positif à une place fixée et quatre tests négatifs ont pour probabilité $p(1-p)^4$. Il y a cinq places possibles pour l’unique succès. D’où

$$
\begin{aligned}
p_1&=\binom51 p(1-p)^4\\
&=5\times 0{,}694\times 0{,}306^4\\
&\approx 0{,}030424.
\end{aligned}
$$

La probabilité d’obtenir **exactement un test positif est de 0,03** au centième.

### Q9
> [!INDICATION]
> Lister les valeurs possibles de $X$ à partir du seuil inclus. Faire le calcul avant d’arrondir, car la comparaison peut se jouer près de la moitié.

#### Solution

**1. c.** Il y a deux possibilités. Pour quatre succès, on choisit la place du seul échec. Pour cinq succès, tous les tests sont positifs.

$$
\begin{aligned}
p_4&=5\times 0{,}694^4\times 0{,}306\\
&\approx 0{,}354919,\\
p_5&=0{,}694^5\\
&\approx 0{,}160989.
\end{aligned}
$$

On additionne les probabilités de ces deux événements incompatibles.

$$p_4+p_5\approx 0{,}515908.$$

On obtient environ 51,6 %, ce qui dépasse une chance sur deux. **Le vétérinaire a raison.**

### Q10
> [!INDICATION]
> Pour un nombre de captures encore inconnu, quel est l’événement contraire de « au moins un test positif » ?

> [!INDICATION]
> Après avoir traduit le seuil par une inégalité sur une puissance, comparer deux rangs consécutifs pour prouver que le nombre retenu est minimal.

#### Solution

**2.** Soit $s_n$ la probabilité d’obtenir au moins un test positif en $n$ captures, toujours supposées indépendantes. Pour n’en obtenir aucun, les $n$ tests doivent tous être négatifs. Il vient

$$s_n=1-0{,}306^n.$$

On cherche le plus petit entier qui réalise $s_n>0{,}99$. Il faut donc que $0{,}306^n<0{,}01$. La fonction logarithme est strictement croissante sur les réels strictement positifs. On obtient successivement

$$n\ln(0{,}306)<\ln(0{,}01).$$

Comme $\ln(0{,}306)$ est négatif, la division inverse le sens de l’inégalité.

$$n>\frac{\ln(0{,}01)}{\ln(0{,}306)}.$$

Le quotient vaut environ $3{,}889$. On vérifie directement les deux entiers voisins.

$$
\begin{aligned}
s_3&=0{,}971347384\\
s_4&=0{,}991232299504.
\end{aligned}
$$

Il faut donc capturer **au minimum quatre coyotes**.

> [!METHODE]
> On peut aussi se passer de logarithme. Les puissances d’un nombre strictement compris entre 0 et 1 décroissent. Il suffit de calculer ces puissances jusqu’à la première qui passe strictement sous le seuil demandé.

## Exercice 2 — Fonctions numériques et suites (7 points)

Chaque question admet une seule réponse exacte. Seuls le numéro et la lettre étaient demandés. Une réponse fausse, multiple ou absente ne rapportait ni ne retirait de point.

**Rappel de cours.** Sur le graphique de $f'$, il faut distinguer trois informations.

- **L’ordonnée** donne le signe de $f'$ selon que la courbe est au-dessus ou au-dessous de l’axe horizontal. On en déduit les variations de $f$.
- **Les variations** de $f'$ renseignent sur la convexité ou la concavité de $f$.
- **La pente de la tangente** à la courbe de $f'$ en une abscisse donne la valeur de $f''$ à cette abscisse.

### Q11
> [!INDICATION]
> Pour repérer un extremum de $f$, chercher où l’ordonnée de la courbe donnée change de signe. Relever le signe de chaque côté.

#### Solution

**1. Réponse b.** La courbe de $f'$ coupe l’axe des abscisses en $-\frac12$. À gauche de ce point, la dérivée est positive. À droite, elle est négative. La fonction $f$ est donc d’abord croissante, puis décroissante.

**La fonction $f$ admet un maximum en $-\frac12$.** Au sommet de la courbe dessinée, d’abscisse $-\frac32$, la dérivée est encore positive et la fonction continue de croître.

### Q12
> [!INDICATION]
> Pour la convexité, suivre la courbe donnée de gauche à droite. Repérer l’abscisse où elle cesse de monter.

#### Solution

**2. Réponse a.** Une fonction dérivable est convexe sur un intervalle lorsque sa dérivée y est croissante. D’après le graphique, $f'$ croît jusqu’à $-\frac32$, puis décroît.

Ainsi **$f$ est convexe sur $]\!-\infty\,;-\frac32[$**. Elle est ensuite concave. La courbe de $f$ présente donc un point d’inflexion à l’abscisse $-\frac32$.

> [!PIEGE]
> Entre $-\frac32$ et $-\frac12$, la courbe donnée descend tout en restant au-dessus de l’axe. Sur cet intervalle, $f$ est à la fois croissante et concave.

### Q13
> [!INDICATION]
> Appliquer à $f'$ la propriété de la dérivée en un extremum intérieur. Quelle fonction donne la pente des tangentes au graphique ?

#### Solution

**3. Réponse c.** La fonction $f$ est deux fois dérivable sur $\mathbb R$. Par conséquent, $f'$ est dérivable en son maximum d’abscisse $-\frac32$. La tangente au graphique y est horizontale. Sa pente est la dérivée de $f'$ en ce point, d’où

$$\boxed{f''\left(-\frac32\right)=0}.$$

Le maximum donné par l’énoncé suffit ici, même sans le graphique.

### Q14
> [!INDICATION]
> Le théorème des gendarmes exige une condition sur les deux limites. Examiner ensuite ce qu’une suite croissante permet d’affirmer sur chacun de ses termes par rapport au premier.

#### Solution

**4. Réponse b.** Supposons $(u_n)$ croissante. Pour tout entier naturel $n$, on a $u_n\ge u_0$. D’après l’encadrement de départ, $v_n\ge u_n$. Par transitivité,

$$\boxed{v_n\ge u_0}.$$

Ainsi $u_0$ est bien un minorant de $(v_n)$ dans le cas proposé.

Pour voir pourquoi les limites 1 et 3 ne suffisent pas à conclure sur la convergence, prenons pour suites encadrantes les suites constantes de valeurs 1 et 3. Entre elles, la suite constante de valeur 2 converge. La suite de terme $2+(-1)^n$ oscille entre 1 et 3 et diverge.

> [!METHODE]
> Une limite ne fixe pas les premiers termes. Ici, on pourrait prendre les trois termes de rang zéro égaux à 0, puis les trois suites constantes de valeurs respectives 1, 2 et 3 à partir du rang 1. L’encadrement de départ resterait vrai.

### Q15
> [!INDICATION]
> Séparer les deux inégalités. La première compare deux termes consécutifs. Dans la seconde, chercher un majorant indépendant de $n$.

#### Solution

**5. Réponse b.** L’inégalité $u_n\le u_{n+1}$ assure la croissance à partir du rang 1. Pour tout $n\ge 1$, la quantité $1/n$ ne dépasse pas 1.

Comme $u_{n+1}\le 1/n$, tous les termes à partir de $u_2$ sont majorés par 1. C’est aussi le cas du terme $u_1$, qui ne dépasse pas le suivant.

D’après le **théorème de convergence monotone**, une suite croissante et majorée converge. Cette propriété à partir du rang 1 suffit, quelle que soit la valeur du premier terme $u_0$.

> [!PIEGE]
> Le majorant $1/n$ tend vers 0, mais rien n’impose que les termes soient positifs. La suite constante de valeur $-1$ vérifie les hypothèses. Cela exclut toute conclusion qui imposerait une limite égale à 0 ou à 1.

### Q16
> [!INDICATION]
> Écrire une deuxième fois l’encadrement au rang suivant. Quel nombre sépare les deux intervalles ouverts ainsi obtenus ?

#### Solution

**6. Réponse b.** L’encadrement au rang $n$ fournit une borne supérieure pour $u_n$. Au rang suivant, il fournit une borne inférieure pour $u_{n+1}$.

$$
\begin{aligned}
u_n&<n+1\\
n+1&<u_{n+1}.
\end{aligned}
$$

Par conséquent $u_n<u_{n+1}$ pour tout entier naturel $n$. **La suite est strictement croissante.**

Chaque terme se situe strictement entre deux entiers consécutifs et ne peut donc être entier. Enfin, comme $u_n>n$, la comparaison montre que la suite a pour limite $+\infty$. Elle n’a donc pas de limite finie.

## Exercice 3 — Géométrie dans l’espace (7 points)

La distance de $F$ au plan $(EGK)$ servira deux fois de hauteur, d’abord pour calculer une aire, puis pour déterminer un volume.

**Rappel de cours.** Un vecteur non nul est normal à un plan s’il est orthogonal à deux vecteurs non colinéaires de ce plan. Il donne à la fois les coefficients d’une équation cartésienne du plan et la direction de toute droite perpendiculaire à ce plan.

### Q17
> [!INDICATION]
> Partir de $A$ et compter les déplacements selon les arêtes orientées vers $B$, vers $D$ et vers $E$, dans cet ordre.

> [!INDICATION]
> Pour le milieu de $[BC]$, repérer la seule coordonnée qui change quand on va de $B$ à $C$.

#### Solution

**1.** On prend pour unité la longueur d’une arête du cube. Les trois vecteurs de base sont alors unitaires et deux à deux orthogonaux. Le repère est orthonormé.

Depuis $A$, on rejoint $E$ en montant d’une unité. Le déplacement de vecteur $\overrightarrow{AB}$ mène ensuite à $F$. Celui de vecteur $\overrightarrow{AD}$ mène enfin à $G$.

Enfin, les extrémités de $[BC]$ sont $B(1\,;0\,;0)$ et $C(1\,;1\,;0)$. En faisant la moyenne coordonnée par coordonnée, on trouve le milieu $K$.

$$
\begin{array}{c|ccc}
\text{Point} & x & y & z\\
\hline
E & 0 & 0 & 1\\
F & 1 & 0 & 1\\
G & 1 & 1 & 1\\
K & 1 & \frac12 & 0
\end{array}
$$

### Q18
> [!INDICATION]
> Choisir deux côtés du triangle $EGK$ ayant une origine commune et calculer leurs coordonnées par soustraction.

> [!INDICATION]
> Vérifier que leurs directions sont différentes, puis former les deux produits scalaires avec le vecteur proposé.

#### Solution

**2.** Pour obtenir les coordonnées d’un vecteur, on retranche celles du point de départ à celles du point d’arrivée. On obtient

$$
\begin{aligned}
\overrightarrow{EG}&=\begin{pmatrix}1\\1\\0\end{pmatrix}\\
\overrightarrow{EK}&=\begin{pmatrix}1\\ \frac12\\-1\end{pmatrix}.
\end{aligned}
$$

Les deux vecteurs ont pour première coordonnée 1. S’ils étaient colinéaires, le coefficient de proportionnalité serait donc 1. Or leurs cotes diffèrent. Ces vecteurs non colinéaires dirigent le plan $(EGK)$.

Dans un repère orthonormé, le produit scalaire est la somme des produits des coordonnées de même rang. Avec $\vec n(2\,;-2\,;1)$,

$$
\begin{aligned}
\vec n\cdot\overrightarrow{EG}&=2\times1-2\times1+1\times0\\
&=0,\\
\vec n\cdot\overrightarrow{EK}&=2\times1-2\times\frac12+1\times(-1)\\
&=0.
\end{aligned}
$$

Le vecteur $\vec n$ est non nul et orthogonal aux deux directions du plan. **Il est donc normal au plan $(EGK)$.**

### Q19
> [!INDICATION]
> Les coordonnées du vecteur normal donnent les coefficients de $x$, de $y$ et de $z$. Utiliser un point connu du plan pour déterminer le terme constant.

#### Solution

**3.** Tout plan de vecteur normal $\vec n$ a une équation de la forme

$$2x-2y+z+c=0.$$

On choisit $E(0\,;0\,;1)$ car deux de ses coordonnées sont nulles. En remplaçant, on trouve $1+c=0$, donc $c=-1$. L’équation du plan recherché est

$$\boxed{2x-2y+z-1=0}.$$

> [!METHODE]
> Pour contrôler les signes, remplacer les coordonnées des deux autres points. En $G$, le membre de gauche vaut $2-2+1-1$. En $K$, il vaut $2-1+0-1$. Les deux valeurs sont nulles.

### Q20
> [!INDICATION]
> Une droite est déterminée par un point et une direction. Quel vecteur déjà utilisé donne cette direction ?

#### Solution

**4.** La droite $(d)$ passe par $F(1\,;0\,;1)$. Une droite perpendiculaire au plan a pour direction celle de son vecteur normal $\vec n$.

Un point $X(x\,;y\,;z)$ appartient donc à $(d)$ s’il existe un réel $t$ tel que

$$\overrightarrow{FX}=t\vec n.$$

En ajoutant aux coordonnées de $F$ celles du vecteur $t\vec n$, on obtient, pour $t\in\mathbb R$,

$$
\boxed{
\begin{cases}
x=1+2t\\
y=-2t\\
z=1+t.
\end{cases}
}
$$

Le choix $t=0$ redonne bien le point $F$.

### Q21
> [!INDICATION]
> Le projeté appartient à deux objets géométriques déjà décrits. Utiliser la représentation paramétrique de l’un dans l’équation de l’autre.

> [!INDICATION]
> Regrouper les termes constants et les termes en $t$. Reporter ensuite la valeur du paramètre dans les trois lignes du système.

#### Solution

**5.** La perpendiculaire au plan issue de $F$ coupe le plan au projeté orthogonal $L$. Ses coordonnées vérifient donc à la fois le système de Q20 et l’équation de Q19. En substituant, on obtient

$$
\begin{aligned}
2(1+2t)-2(-2t)+(1+t)-1&=0\\
2+4t+4t+t&=0\\
2+9t&=0\\
t&=-\frac29.
\end{aligned}
$$

Les coordonnées de l’intersection sont alors données par

$$
\begin{aligned}
x_L&=1-\frac49\\
y_L&=\frac49\\
z_L&=1-\frac29.
\end{aligned}
$$

Ainsi,

$$\boxed{L\left(\frac59\,;\frac49\,;\frac79\right)}.$$

> [!PIEGE]
> Vérifier que les coordonnées annoncées satisfont l’équation du plan prouve seulement que le point appartient au plan. Il faut aussi établir que la droite qui le joint à $F$ est perpendiculaire au plan. Le calcul par intersection assure ces deux conditions.

### Q22
> [!INDICATION]
> Reprendre l’égalité vectorielle de Q20 avec le paramètre trouvé en Q21. Pour passer à une longueur, calculer une norme.

#### Solution

**6.** Pour le projeté, on a $\overrightarrow{FL}=-\frac29\vec n$. Le vecteur directeur a pour norme

$$
\begin{aligned}
\|\vec n\|&=\sqrt{2^2+(-2)^2+1^2}\\
&=3.
\end{aligned}
$$

La norme d’un multiple d’un vecteur fait intervenir la valeur absolue du coefficient. On en déduit

$$
\begin{aligned}
LF&=\left|-\frac29\right|\,\|\vec n\|\\
&=\frac29\times3\\
&=\boxed{\frac23}.
\end{aligned}
$$

> [!PIEGE]
> La valeur absolue du paramètre mesure la distance parcourue uniquement lorsque le vecteur directeur est de norme 1.

### Q23
> [!INDICATION]
> Observer le triangle $EFG$ dans la face carrée du haut. Quelle fraction de cette face occupe-t-il ?

> [!INDICATION]
> Avec ce triangle pour base, le sommet opposé est $K$. Comparer la cote de ce sommet à celle des points de la base.

#### Solution

**7.** Les arêtes $[EF]$ et $[FG]$ sont perpendiculaires et de longueur 1. Le triangle $EFG$ est donc rectangle en $F$. Son aire, en unités d’aire, vaut

$$
\begin{aligned}
\mathcal A(EFG)&=\frac{EF\times FG}{2}\\
&=\boxed{\frac12}.
\end{aligned}
$$

Le sommet $K$ a pour cote 0. Sa projection perpendiculaire sur la face de cote 1 est le milieu de $[FG]$. La distance de $K$ au plan de base vaut donc 1.

Le volume d’un tétraèdre vaut le tiers du produit de l’aire de sa base par la hauteur relative à cette base. En unités de volume,

$$
\begin{aligned}
V(EFGK)&=\frac13\mathcal A(EFG)\times 1\\
&=\frac13\times\frac12\\
&=\boxed{\frac16}.
\end{aligned}
$$

### Q24
> [!INDICATION]
> Changer de face de base dans la formule du volume. Quel segment calculé précédemment est perpendiculaire à la nouvelle base ?

#### Solution

**8.** Le tétraèdre reste le même. Avec $EGK$ comme base, le sommet opposé est désormais $F$. La hauteur est la distance de $F$ au plan $(EGK)$, donc la longueur $LF$.

$$V(EFGK)=\frac13\mathcal A(EGK)\times LF.$$

En multipliant par 3 puis en divisant par $LF$, on obtient

$$
\begin{aligned}
\mathcal A(EGK)&=\frac{3V(EFGK)}{LF}\\
&=\frac{3\times\frac16}{\frac23}\\
&=\frac12\times\frac32\\
&=\boxed{\frac34}.
\end{aligned}
$$

> [!METHODE]
> Quand une aire est difficile à calculer dans un plan oblique, chercher un solide dont elle est une face. Une autre face peut rendre le calcul du volume immédiat. Il reste à trouver la hauteur associée à la face qui intéresse.

### Q25
> [!INDICATION]
> En suivant le rectificatif, appeler $P$ le milieu de $[EG]$ et conserver $L$ pour le projeté. Relier les trois milieux dans le triangle $EGK$.

> [!INDICATION]
> Trouver le rapport des longueurs avec le théorème des milieux. En déduire le rapport des aires, puis examiner ce qui arrive à la hauteur issue de $F$.

#### Solution

**9.** Le rectificatif désigne par $P$ le milieu de $[EG]$. Le milieu de $[EK]$ est $M$. Celui de $[GK]$ est $N$.

Dans un triangle, le segment qui joint les milieux de deux côtés est parallèle au troisième et mesure la moitié de sa longueur. On obtient ici

$$
\begin{aligned}
PM&=\frac{GK}{2}\\
PN&=\frac{EK}{2}\\
MN&=\frac{EG}{2}.
\end{aligned}
$$

Le triangle $PMN$ est semblable au triangle $EGK$ avec un rapport de longueurs de $\frac12$. Les aires sont donc dans le rapport $\left(\frac12\right)^2$. Ainsi,

$$
\begin{aligned}
\mathcal A(PMN)&=\frac14\mathcal A(EGK)\\
&=\frac{3}{16}.
\end{aligned}
$$

Les deux triangles ont le même plan. La distance du sommet $F$ à ce plan reste $LF$. Finalement,

$$
\begin{aligned}
V(FPMN)&=\frac13\mathcal A(PMN)\times LF\\
&=\frac13\times\frac{3}{16}\times\frac23\\
&=\boxed{\frac1{24}}.
\end{aligned}
$$

> [!PIEGE]
> Un facteur $\frac18$ sur le volume supposerait que la hauteur soit elle aussi divisée par deux. Ici, seule l’aire de la base change. On peut vérifier le calcul en prenant directement le quart du volume trouvé en Q23.

## Exercice 4 — Fonctions numériques, fonction exponentielle (7 points)

On étudie sur $[0\,;+\infty[$ les fonctions

$$
\begin{aligned}
f(x)&=0{,}06(-x^2+13{,}7x)\\
g(x)&=(-0{,}15x+2{,}2)\mathrm e^{0{,}2x}-2{,}2.
\end{aligned}
$$

Les maximums et les zéros permettront de décrire le vol de la balle. Les dérivées donneront les angles au départ et à l’arrivée.

## Partie A — Études de deux fonctions

**Rappel de cours.** Le signe de la dérivée sur un intervalle donne le sens de variation de la fonction. Une dérivée qui passe du signe positif au signe négatif permet de repérer un maximum. Son abscisse et sa valeur répondent à deux questions différentes.

### Q26
> [!INDICATION]
> Repérer le terme de plus haut degré du polynôme. En cas de doute sur le signe, mettre $x^2$ en facteur.

#### Solution

**1. a.** L’expression de $f$ comporte un terme quadratique négatif et un terme linéaire positif. Pour $x>0$, on peut écrire

$$f(x)=0{,}06x^2\left(-1+\frac{13{,}7}{x}\right).$$

En $+\infty$, le facteur entre parenthèses tend vers $-1$. Comme $0{,}06x^2$ tend vers $+\infty$, le produit tend vers $-\infty$.

$$\boxed{\lim_{x\to+\infty}f(x)=-\infty}$$

### Q27
> [!INDICATION]
> La dérivée est une fonction affine. La mettre sous une forme qui permet de lire son signe de part et d’autre de son zéro.

#### Solution

**1. b.** On conserve le facteur constant en dérivant.

$$
\begin{aligned}
f'(x)&=0{,}06(-2x+13{,}7)\\
&=0{,}12(6{,}85-x).
\end{aligned}
$$

Le facteur $0{,}12$ est positif. La dérivée est donc strictement positive pour $x<6{,}85$, nulle en $6{,}85$ et strictement négative ensuite.

Ainsi **$f$ croît strictement sur $[0\,;6{,}85]$ et décroît strictement sur $[6{,}85\,;+\infty[$**. Cela justifie les deux flèches du tableau donné. L’ordonnée du sommet sera utilisée pour calculer la hauteur maximale.

### Q28
> [!INDICATION]
> Les deux termes du polynôme ont un facteur commun. Le faire apparaître avant de résoudre.

#### Solution

**1. c.** La factorisation donne

$$f(x)=0{,}06x(13{,}7-x).$$

Le facteur $0{,}06$ est non nul. Le produit s’annule lorsque $x$ est nul ou lorsque $13{,}7-x$ est nul. Les deux valeurs obtenues appartiennent au domaine.

$$\boxed{S=\{0\,;13{,}7\}}$$

> [!PIEGE]
> Diviser immédiatement par $x$ ferait perdre une solution. Pour une équation du second degré sans terme constant, penser au produit nul.

### Q29
> [!INDICATION]
> Examiner séparément la limite du facteur affine et celle de l’exponentielle. Le terme constant final intervient après le produit.

#### Solution

**2. a.** Quand $x$ tend vers $+\infty$, la quantité $0{,}2x$ tend vers $+\infty$, donc son exponentielle aussi. Le facteur affine a un coefficient directeur négatif. On a ainsi

$$
\begin{aligned}
\lim_{x\to+\infty}(-0{,}15x+2{,}2)&=-\infty\\
\lim_{x\to+\infty}\mathrm e^{0{,}2x}&=+\infty.
\end{aligned}
$$

Le produit tend vers $-\infty$. La soustraction de $2{,}2$ laisse cette limite inchangée.

$$\boxed{\lim_{x\to+\infty}g(x)=-\infty}$$

### Q30
> [!INDICATION]
> Repérer un produit de deux fonctions de $x$. Appliquer la formule de dérivation d’un produit et celle de la dérivée d’une exponentielle composée.

> [!INDICATION]
> Les deux termes de la dérivée contiennent le même facteur exponentiel. Le mettre en facteur avant de réduire le coefficient affine.

#### Solution

**2. b.** Posons $u(x)=-0{,}15x+2{,}2$ et $v(x)=\mathrm e^{0{,}2x}$. La dérivée de $\mathrm e^{w(x)}$ est $w'(x)\mathrm e^{w(x)}$. Ici,

$$
\begin{aligned}
u'(x)&=-0{,}15\\
v'(x)&=0{,}2\mathrm e^{0{,}2x}.
\end{aligned}
$$

La dérivée du terme constant est nulle. La formule du produit donne alors

$$
\begin{aligned}
g'(x)&=u'(x)v(x)+u(x)v'(x)\\
&=-0{,}15\mathrm e^{0{,}2x}+(-0{,}15x+2{,}2)\times0{,}2\mathrm e^{0{,}2x}\\
&=(-0{,}15-0{,}03x+0{,}44)\mathrm e^{0{,}2x}\\
&=\boxed{(-0{,}03x+0{,}29)\mathrm e^{0{,}2x}}.
\end{aligned}
$$

### Q31
> [!INDICATION]
> Un des facteurs de $g'$ garde le même signe sur tout l’intervalle. Étudier le signe de l’autre, puis compléter les deux extrémités du tableau.

> [!INDICATION]
> Conserver sous forme de fraction l’abscisse où la dérivée s’annule. Il faut ensuite calculer l’image de cette abscisse par la fonction de départ.

#### Solution

**2. c.** L’exponentielle est strictement positive pour tout réel. Le signe de $g'(x)$ est celui de $0{,}29-0{,}03x$. Ce facteur affine décroît et s’annule pour

$$
\begin{aligned}
x&=\frac{0{,}29}{0{,}03}\\
&=\frac{29}{3}.
\end{aligned}
$$

On a $g(0)=2{,}2\mathrm e^0-2{,}2$, donc $g(0)=0$. La limite en $+\infty$ a été obtenue en Q29. D’où le tableau de variations complet.

$$
\begin{array}{c|ccccc}
x & 0 & & \frac{29}{3} & & +\infty\\
\hline
g'(x) & + & + & 0 & - & \\
\hline
g(x) & 0 & \nearrow & g\left(\frac{29}{3}\right) & \searrow & -\infty
\end{array}
$$

La fonction est strictement croissante sur $[0\,;\frac{29}{3}]$ et strictement décroissante sur $[\frac{29}{3}\,;+\infty[$. À l’abscisse du maximum, le facteur affine de $g$ vaut $0{,}75$ et l’exposant vaut $\frac{29}{15}$. Ainsi,

$$
\begin{aligned}
g\left(\frac{29}{3}\right)&=0{,}75\mathrm e^{29/15}-2{,}2\\
&\approx 2{,}984385.
\end{aligned}
$$

Le **maximum de $g$ vaut environ $2{,}98$ au centième**.

### Q32
> [!INDICATION]
> Distinguer les deux intervalles de monotonie. La fonction s’annule déjà à une extrémité du domaine. Sur quel intervalle peut-il y avoir un autre zéro ?

> [!INDICATION]
> Justifier séparément l’existence et l’unicité. Pour l’arrondi, resserrer ensuite l’encadrement jusqu’à savoir de quel côté du milieu de deux centièmes se situe la racine.

#### Solution

**2. d.** Sur $[0\,;\frac{29}{3}]$, la fonction $g$ part de zéro et croît strictement. Elle ne s’annule donc plus sur cet intervalle après 0.

Sur la branche décroissante, le maximum est positif et la limite est $-\infty$. On peut choisir une borne finie où $g$ est négative. Par exemple, le facteur $-0{,}15x+2{,}2$ s’annule en $\frac{44}{3}$, d’où

$$g\left(\frac{44}{3}\right)=-2{,}2.$$

La fonction $g$ est dérivable, donc continue sur $[\frac{29}{3}\,;\frac{44}{3}]$. Comme les valeurs aux bornes sont de signes contraires, le théorème des valeurs intermédiaires assure l’existence d’une racine $\alpha$ dans cet intervalle. La stricte décroissance sur toute la seconde branche garantit son unicité.

Un balayage à la calculatrice donne les valeurs suivantes.

$$
\begin{array}{c|r}
x & \text{Valeur approchée de }g(x)\\
\hline
13{,}72 & 0{,}007966\\
13{,}724 & 0{,}000396\\
13{,}725 & -0{,}001498\\
13{,}73 & -0{,}010984
\end{array}
$$

La racine est strictement comprise entre $13{,}724$ et $13{,}725$. Elle est donc plus proche de $13{,}72$ que de $13{,}73$. L’unique solution non nulle vaut, au centième,

$$\boxed{\alpha\approx 13{,}72}.$$

> [!METHODE]
> À partir d’un encadrement par deux centièmes consécutifs, évaluer la fonction au milieu. Pour une fonction strictement monotone, son signe y permet de choisir l’arrondi. En partie B, l’énoncé retient ensuite une approximation au dixième pour les deux trajectoires.

## Partie B — Trajectoires d’une balle de golf

On travaille désormais sur $[0\,;13{,}7]$. L’énoncé fixe l’abscisse d’arrivée à $13{,}7$ pour les deux modèles. C’est un zéro exact de $f$ et une approximation du second zéro de $g$.

**Rappel de cours.** La dérivée d’une fonction en un point donne la pente de sa tangente. Si les deux axes ont la même unité, cette pente est la tangente de l’angle orienté avec l’horizontale. Ici, on cherche des angles aigus. On prend la pente au décollage et son opposé à l’atterrissage, puis on utilise la touche de tangente inverse en mode degrés.

### Q33
> [!INDICATION]
> Pour le modèle $f$, reprendre l’abscisse du sommet trouvée en Q27. Calculer son image, puis vérifier l’unité de l’axe vertical.

#### Solution

**1. a. Première modélisation.** La fonction $f$ atteint son maximum en $6{,}85$, valeur comprise dans l’intervalle de vol. Comme $13{,}7-6{,}85$ vaut aussi $6{,}85$, la forme factorisée donne

$$
\begin{aligned}
f(6{,}85)&=0{,}06\times 6{,}85\times(13{,}7-6{,}85)\\
&=2{,}81535.
\end{aligned}
$$

Cette ordonnée est exprimée en dizaines de yards. Pour obtenir des yards, on la multiplie par 10.

$$
\begin{aligned}
H_f&=10f(6{,}85)\\
&=\boxed{28{,}1535\ \text{yards}}.
\end{aligned}
$$

### Q34
> [!INDICATION]
> Reprendre l’expression de la dérivée de $f$ obtenue en partie A et y remplacer la variable par l’abscisse de départ.

#### Solution

**1. b.** On a $f'(x)=0{,}06(-2x+13{,}7)$. À l’origine,

$$
\begin{aligned}
f'(0)&=0{,}06\times 13{,}7\\
&=\boxed{0{,}822}.
\end{aligned}
$$

> [!METHODE]
> Une pente est un rapport entre une variation de hauteur et une variation de distance horizontale. Multiplier les deux grandeurs par 10 pour les exprimer en yards conserve ce rapport.

### Q35
> [!INDICATION]
> Le résultat précédent donne la tangente de l’angle. Chercher l’angle correspondant dans la première partie du tableau du sujet ou utiliser la calculatrice en degrés.

#### Solution

**1. c.** Notons $d_f$ l’angle de décollage de la balle pour ce modèle. Par définition,

$$\tan(d_f)=f'(0).$$

On cherche l’angle aigu dont la tangente vaut $0{,}822$. La colonne correspondante du tableau, ou la calculatrice, donne

$$d_f\approx 39{,}42^\circ.$$

L’angle de décollage vaut **environ $39{,}4^\circ$ au dixième**.

### Q36
> [!INDICATION]
> Chercher une symétrie de la parabole qui échange le point de départ et le point d’arrivée. Que deviennent les tangentes en ces deux points ?

#### Solution

**1. d.** Le sommet de la parabole a pour abscisse $6{,}85$. La droite verticale d’équation $x=6{,}85$ est donc son **axe de symétrie**. Les abscisses 0 et $13{,}7$ sont à égale distance de cet axe.

La symétrie échange les tangentes de départ et d’arrivée et conserve les angles. Leurs pentes sont opposées et les deux angles aigus avec l’horizontale sont égaux.

$$\boxed{a_f=d_f}$$

On retrouve cette propriété par le calcul, puisque $f'(13{,}7)=-0{,}822$.

### Q37
> [!INDICATION]
> Pour le modèle $g$, vérifier que le maximum de la partie A est bien atteint avant la chute. Reprendre sa valeur exacte pour effectuer la conversion.

#### Solution

**2. a. Seconde modélisation.** L’abscisse du maximum est $\frac{29}{3}$, soit environ $9{,}67$. Elle appartient bien à $[0\,;13{,}7]$. L’ordonnée maximale trouvée en Q31 est exprimée en dizaines de yards.

$$
\begin{aligned}
H_g&=10g\left(\frac{29}{3}\right)\\
&=10\left(0{,}75\mathrm e^{29/15}-2{,}2\right)\\
&\approx 29{,}84385\ \text{yards}.
\end{aligned}
$$

La balle atteint donc **environ 29,84 yards**.

> [!PIEGE]
> En multipliant la valeur déjà arrondie de la partie A par 10, on obtient 29,8 yards. Cette valeur convient au dixième. Pour donner le centième de yard, il faut repartir de l’expression exacte.

### Q38
> [!INDICATION]
> Reprendre la démarche de Q35 avec la pente de départ du second modèle. Dans le tableau fourni, utiliser cette fois le second groupe de lignes.

#### Solution

**2. b.** L’énoncé donne $g'(0)=0{,}29$. La tangente de l’angle de décollage $d_g$ est donc $0{,}29$. Le tableau du sujet donne

$$d_g\approx 16{,}17^\circ.$$

L’angle de décollage est **d’environ $16{,}2^\circ$ au dixième**. La pente au départ est plus faible que pour la parabole, ce qui concorde avec l’angle obtenu.

### Q39
> [!INDICATION]
> La balle descend au point d’arrivée. Relire la définition de l’angle d’atterrissage pour choisir le signe de la quantité à saisir sur la calculatrice.

#### Solution

**2. c.** À l’abscisse $13{,}7$ retenue par le sujet, la pente est négative. La tangente de l’angle d’atterrissage $a_g$ vaut donc $-g'(13{,}7)$. Avec la formule de Q30,

$$
\begin{aligned}
-g'(13{,}7)&=(0{,}03\times13{,}7-0{,}29)\mathrm e^{0{,}2\times13{,}7}\\
&=0{,}121\mathrm e^{2{,}74}\\
&\approx 1{,}873925.
\end{aligned}
$$

Avec la touche de tangente inverse de la calculatrice en mode degrés, on trouve

$$a_g\approx 61{,}91^\circ.$$

L’arrondi à l’unité est bien **$62^\circ$**. En utilisant directement la valeur approchée $1{,}87$ pour la tangente, on trouve environ $61{,}86^\circ$, ce qui donne le même arrondi.

## Partie C — Interrogation des modèles

La comparaison porte sur les quatre grandeurs mesurées chez les professionnels. On garde la convention de la partie B pour la portée.

### Q40
> [!INDICATION]
> Aligner les prédictions des deux modèles avec les observations en conservant les mêmes unités. Quel critère prend la même valeur dans les deux modèles ?

> [!INDICATION]
> Comparer les écarts absolus pour chaque autre grandeur. Examiner aussi l’ordre des deux angles chez les joueurs professionnels.

#### Solution

**Question unique.** L’abscisse d’arrivée de $13{,}7$ dizaines de yards correspond à une portée de 137 yards. On reporte les résultats précédents en gardant le dixième de degré pour les angles.

$$
\begin{array}{l|r|r|r}
\text{Grandeur} & \text{Moyenne} & f & g\\
\hline
\text{Décollage} & 24^\circ & 39{,}4^\circ & 16{,}2^\circ\\
\text{Hauteur (yards)} & 32 & 28{,}15 & 29{,}84\\
\text{Atterrissage} & 52^\circ & 39{,}4^\circ & 61{,}9^\circ\\
\text{Portée (yards)} & 137 & 137 & 137
\end{array}
$$

En comparant chaque prédiction à la moyenne observée, on obtient les écarts absolus suivants.

- Au décollage, l’écart est de $15{,}4^\circ$ pour la parabole et de $7{,}8^\circ$ pour le modèle exponentiel.
- Pour la hauteur maximale, les écarts respectifs sont de 3,85 et 2,16 yards.
- À l’atterrissage, ils sont de $12{,}6^\circ$ et $9{,}9^\circ$.

Les deux modèles donnent la même portée avec l’approximation imposée. Pour les trois autres grandeurs, les écarts sont tous plus faibles avec $g$. En particulier, les professionnels ont un angle d’atterrissage supérieur à l’angle de décollage. La symétrie de la parabole impose deux angles égaux, tandis que $g$ reproduit cette différence de pente.

**Le second modèle, celui de $g$, paraît donc le plus adapté.** Il sous-estime encore la hauteur maximale d’un peu plus de 2 yards et surestime l’angle d’atterrissage d’environ 10 degrés.

> [!METHODE]
> Comparer les écarts grandeur par grandeur évite d’additionner des degrés et des yards. Ici, tous les critères qui départagent les modèles conduisent au même choix.

## Bilan

- **Probabilités (Q4 à Q10).** Pour un test, préciser le groupe de référence avant d’écrire le quotient. Pour un seuil, passer par l’événement contraire et vérifier deux rangs consécutifs.
- **Fonctions et suites (Q11 à Q16).** Sur le graphique d’une dérivée, distinguer signe, variations et pente. Pour une suite encadrée, comparer les limites des bornes avant d’invoquer le théorème des gendarmes.
- **Géométrie (Q21 à Q25).** À chaque changement de base, identifier le sommet opposé. La distance de ce sommet au plan de la base donne la hauteur.
- **Étude de fonctions (Q27 à Q32).** Les variations séparent les intervalles sur lesquels chercher un zéro. Un changement de signe assure l’existence d’une racine pour une fonction continue. La stricte monotonie assure son unicité sur l’intervalle étudié.
- **Modélisation (Q33 à Q40).** Convertir les hauteurs, vérifier le signe des pentes et comparer les écarts grandeur par grandeur.

**Pour s’entraîner**, retrouver les valeurs prédictives à partir du tableau de Q6, puis calculer le volume de Q25 sans utiliser la valeur de la hauteur.
