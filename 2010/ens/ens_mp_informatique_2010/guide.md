# ENS MP — Informatique 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve commune aux ENS de Paris, Lyon et Cachan, en filière MP (groupe I), dure quatre heures. Ses 30 questions étudient des automates à compteurs naturels et deux problèmes de décision, la couverture d'une cible et la finitude de l'ensemble des configurations accessibles. Les algorithmes sont en pseudo-code. Les coûts sont donnés dans le pire cas, en opérations arithmétiques ou scalaires, sauf mention contraire.

Un chemin de $k$ transitions induit une promenade de longueur $k+1$. La notation $x\prec y$ désigne la domination coordonnée par coordonnée avec au moins une inégalité stricte.

La partie I (Q1 à Q8) fait manipuler les SAVE avant de les coder comme systèmes sans états. La partie II (Q9 à Q18) construit une borne pour la recherche d'une couverture. La partie III (Q19 à Q24) relie les comptages de chemins aux critères eulériens et aux systèmes d'inéquations. La partie IV (Q25 à Q30) utilise ces outils pour obtenir une borne de recherche d'un témoin d'infinitude.

En quatre heures, traiter d'emblée les vérifications et constructions courtes telles que Q1 à Q3, Q9 à Q10 et Q19 à Q21. Les parties II et III peuvent être commencées indépendamment des autres. Garder du temps pour les comptages des Q15 à Q17 et Q26 à Q29. Pour chaque algorithme, réserver quelques lignes pour son invariant ou sa preuve de correction, puis pour le coût en fonction des paramètres pertinents.

## Partie I — Systèmes d’addition de vecteurs

Un SAVE est un automate fini muni de compteurs naturels. **Rappel de cours.** Un invariant est une propriété vraie au départ et préservée par chaque transition. Un parcours en largeur visite les sommets accessibles d'un graphe, à condition de marquer ceux déjà découverts. Ces deux outils s'associent ici pour borner puis parcourir l'ensemble des configurations.

### Q1

> [!INDICATION]
> Séparer les vérifications qui portent sur un vecteur de celles qui portent sur une paire consécutive. Que reste-t-il à vérifier dans une séquence d'une seule configuration ?

#### Solution

```text
est_calcul(T, s[0..k], x[0..k]) :
    pour j de 0 à k :
        si x[j] possède une coordonnée négative :
            renvoyer faux
    pour j de 0 à k − 1 :
        trouvé ← faux
        pour chaque (p, u, q) dans T :
            si p = s[j] et q = s[j+1] et x[j] + u = x[j+1] :
                trouvé ← vrai
                sortir de cette boucle
        si non trouvé :
            renvoyer faux
    renvoyer vrai
```

Les données sont des configurations de l'automate. Le premier test vérifie leur admissibilité, le second vérifie chaque pas. Pour $k=0$, le pseudo-code applique la convention d'une exécution dont l'unique configuration est admissible. Si on applique à la lettre la définition par quantification sur les seuls pas, insérer au début `si k = 0 : renvoyer vrai`, puisque le test des pas est alors vide. **Temps** $O(n(k+1)+kn|T|)$, pour des états identifiés par des entiers.

> [!METHODE]
> Quand on vous demande de vérifier un calcul donné, les configurations sont déjà fixées. À chaque pas, la seule inconnue est la transition qui le justifie. L'algorithme résout ainsi une série de recherches locales indépendantes. Dans une question d'accessibilité, comme en Q6, les configurations intermédiaires seront elles-mêmes à découvrir.

### Q2

> [!INDICATION]
> Chercher une somme de compteurs que les quatre transitions laissent invariante. Puis suivre les variations du premier compteur quand le chemin quitte $A$.
>
> Pour prouver l'égalité d'ensembles, construire un chemin qui produit un quadruplet vérifiant les contraintes trouvées.

#### Solution

Une excursion de $A$ à $B$ puis à $A$ s'écrit $t_2t_4^jt_3$. Elle consomme une unité du premier compteur. La somme des deuxième et troisième compteurs vaut toujours 1, donc $j\le 1$. Seule $t_4$ augmente le quatrième compteur. L'ensemble cherché est formé **des 12 quadruplets naturels** $(a,b,c,d)$ satisfaisant les trois conditions suivantes.

$$a\le 2$$

$$b+c=1$$

$$d\le 2-a$$

Pour réaliser chacun d'eux, exécuter $d$ blocs $t_1t_2t_4t_3$, puis $2-a-d$ blocs $t_2t_3$, et terminer par $t_1$ si $c=1$.

On peut lire les trajets de la figure en blocs. Les $t_1$ sont possibles seulement en $A$. Tout passage en $B$ est suivi d'un retour $t_3$, puisque le point d'arrivée demandé est en $A$. Dans un séjour en $B$, on choisit de produire une unité ou de revenir aussitôt. La dernière éventuelle boucle $t_1$ sert uniquement à régler la répartition entre les deux compteurs dont la somme est constante.

### Q3

> [!INDICATION]
> Trouver une borne sur le gain d'un seul séjour en $B$, puis sur le nombre de séjours.
>
> Pour construire un témoin de gain fixé, effectuer une division euclidienne par le gain maximal d'un séjour. Écrire séparément le cas où ce diviseur est nul.

#### Solution

Depuis $(A,(a,b,0,0))$, la somme des deuxième et troisième compteurs reste $b$. Il y a au plus $a$ excursions, et chacune contient au plus $b$ applications de $t_4$. Ainsi **$d\le ab$**. Si $b=0$, le chemin vide atteint l'unique valeur possible $d=0$.

Si $b>0$, écrire $d=qb+r$ avec $0\le r<b$. Exécuter $q$ blocs $t_1^bt_2t_4^bt_3$. Chaque bloc consomme une unité du premier compteur, restaure les deuxième et troisième et produit $b$ unités au quatrième. Si $r>0$, on a $q<a$ et on ajoute le bloc $t_1^rt_2t_4^rt_3$, qui produit $r$ unités. Cela réalise **tout $d$ entre 0 et $ab$** avec retour en $A$.

> [!METHODE]
> Pour une inclusion, une borne suffit. Pour l'autre, la division euclidienne sépare les séjours à gain maximal du séjour partiel. Une fois le cycle élémentaire écrit, vérifier les compteurs à la fin de chaque séjour permet de justifier qu'on peut réutiliser le même cycle.

### Q4

> [!INDICATION]
> Isoler le passage en $C$. Quelles coordonnées sont modifiées avant la première entrée en $A$ ?
>
> Dans le sous-graphe entre $A$ et $B$, ignorer la coordonnée laissée fixe et comparer les quatre mises à jour avec celles de la Q3.

#### Solution

La boucle $t_5$ en $C$ a pour mise à jour $(-1,1,1,0,0)$ et $t_6$ mène de $C$ à $A$ avec mise à jour nulle. Après $h$ tours de la boucle, où $0\le h\le a$, l'entrée en $A$ se fait au vecteur $(a-h,h,b+h,0,0)$. Sur les quatre dernières coordonnées, les transitions entre $A$ et $B$ sont celles de $\mathcal S_{\mathrm{mult}}$.

La Q3 donne toutes les valeurs de sortie entre 0 et $h(b+h)$. Ce produit est croissant en $h$ et le choix $h=a$ réalise tout l'intervalle maximal.

$$\boxed{f(a,b)=a(a+b)}$$

> [!PIEGE]
> Le dessin permet de quitter $C$ après un nombre quelconque de tours admissibles. Pour calculer une borne, considérer tous ces choix. Pour obtenir chaque résultat sous la borne, chercher ensuite un seul choix de ce nombre de tours qui permette de réutiliser toute la construction de Q3.

### Q5

> [!INDICATION]
> Borner le nombre de passages en $B$ et ce qu'un de ces passages peut ajouter au dernier compteur. Adapter l'invariant de Q2 à une valeur initiale quelconque du troisième compteur.

#### Solution

Posons $M=b+c$. Au cours du calcul, la somme des deuxième et troisième compteurs reste $M$ et le premier compteur décroît de 1 à chaque entrée en $B$. Chaque séjour en $B$ produit au plus $M$ unités au quatrième compteur. Chaque application de $t_4$ consomme une unité du troisième compteur, que rien ne réapprovisionne pendant le séjour. Ainsi, en $A$ comme en $B$, les coordonnées $(a',b',c',d')$ vérifient

$$a'\le a$$

$$b'+c'=M$$

$$d\le d'$$

$$d'\le d+aM$$

**L'ensemble demandé est fini pour tout quadruplet initial.**

Dans un système à nombre fini de compteurs naturels, des bornes sur chaque compteur donnent un nombre fini de configurations. Dans un graphe fini, le marquage garantit l'arrêt de l'exploration même en présence de cycles. Le retour immédiat de $B$ à $A$ coûte une unité du premier compteur, et une boucle en $A$ consomme une unité du deuxième. L'argument de finitude repose sur l'ensemble des configurations, la notion dont on a besoin pour Q6.

### Q6

> [!INDICATION]
> Parcourir le graphe des configurations accessibles depuis le départ. Utiliser les bornes de Q5 pour choisir des indices de tableau et repérer les revisites.
>
> Avant de compter les cases, déterminer quels compteurs se déduisent des autres.

#### Solution

On travaille dans $\mathcal S_{\mathrm{mult}}$. Posons $M=b+c$ et $N=a+b+c+d$. On utilise un tableau booléen indexé par l'état, le premier compteur $a'$, le troisième $c'$ et l'écart $d'-d$. Le deuxième compteur se déduit de $c'$.

```text
accessibles_en_A(a, b, c, d) :
    initialiser tous les indices comme non marqués
    départ ← (A, (a, b, c, d))
    marquer départ et l'enfiler
    résultat ← liste vide
    tant que la file n'est pas vide :
        (s, v) ← défiler
        si s = A :
            ajouter v en tête de résultat
        pour chaque transition (s, u, s') issue de s :
            w ← v + u
            si w est admissible et (s', w) non marqué :
                marquer (s', w) et l'enfiler
    renvoyer résultat
```

Les sommets marqués sont accessibles. Réciproquement, par récurrence sur la longueur d'un calcul, tout sommet accessible est marqué lorsque son prédécesseur est traité. La Q5 garantit la validité de l'indexation. Le marquage assure que la liste représente l'ensemble demandé sans doublon. Le tableau contient $2(a+1)(M+1)(aM+1)$ cases. Avec au plus deux transitions sortantes par sommet, le temps d'initialisation et de parcours est **$O((N+1)^4)$**.

> [!METHODE]
> Le marquage se fait à l'enfilement. Sinon, deux prédécesseurs peuvent placer le même sommet dans la file avant qu'il soit traité. Pour obtenir le coût en fonction de $N$, compter une dimension par indice du tableau. L'écart $d'-d$ a une plage quadratique, tandis que chacun des deux indices de compteurs conservés a une plage linéaire.

### Q7

> [!INDICATION]
> Une boucle peut passer par un état auxiliaire. Chercher où placer sa mise à jour et vérifier quelles exécutions sont possibles depuis le nouvel état.
>
> Après avoir traité les états d'origine, examiner le nombre de configurations accessibles dans les nouveaux états.

#### Solution

Pour chaque boucle $s\xrightarrow{u}s$, créer un état distinct $m$ et la remplacer par $s\xrightarrow{u}m\xrightarrow{0}s$. La première transition est admissible exactement lorsque la boucle l'est, et la seconde conserve les compteurs. En développant ou en contractant ces blocs, on retrouve exactement les calculs dont les extrémités sont des états d'origine. Cela donne la réduction de (P1), avec le même état acceptant.

Toute configuration accessible en un état auxiliaire a pour successeur immédiat une configuration accessible en un état d'origine avec les mêmes compteurs. Chaque état auxiliaire est attaché à une seule boucle et il y en a un nombre fini. **La finitude des configurations accessibles est conservée**, ce qui donne la réduction de (P2). La construction coûte $O(|S|+n|T|)$, auquel s'ajoute un appel au solveur correspondant.

Le choix de placer $u$ sur le premier arc rend l'état auxiliaire immédiatement quittable. Cela donne une application simple des configurations auxiliaires vers les configurations d'origine. À configuration d'origine fixée, il y a au plus une préimage par état auxiliaire, puisque le vecteur des compteurs est conservé au second pas.

### Q8

> [!INDICATION]
> Ajouter des coordonnées dont la somme vaut 1. Un vecteur unité peut mémoriser l'état du SAVE.
>
> Examiner ce que provoque une soustraction sur une coordonnée qui vaut zéro. Relire ensuite la transition qui ferait d'un état son propre successeur.

#### Solution

Après la Q7, tout changement d'état $s\xrightarrow{u}s'$ vérifie $s\ne s'$. Ajouter une coordonnée par état et coder $(s,x)$ par $(x,e_s)$, où $e_s$ est le vecteur unité de l'état $s$. Remplacer chaque transition par le vecteur $(u,e_{s'}-e_s)$.

À partir d'un codage valide, une transition est admissible exactement lorsque le jeton d'état est en $s$ et que les compteurs mis à jour sont naturels. Elle déplace le jeton vers $s'$ et conserve la forme du codage. Par récurrence, **les configurations accessibles se correspondent bijectivement**. Ainsi (P2) se ramène à (P2′), et (P1) à la couverture de $(0,e_{s_{\mathrm{Acc}}})$ dans (P1′). Pour $q$ états et $t$ transitions après la Q7, former l'instance coûte $O((n+q)(1+t))$, hors appel au solveur.

> [!PIEGE]
> Une boucle donnerait une mise à jour nulle sur la partie du vecteur qui code l'état. Ce zéro laisserait appliquer cette transition depuis n'importe quel état si les compteurs le permettent. La suppression préalable des boucles rend le test de l'état d'origine effectif.

## Partie II — Atteignabilité d’un état acceptant

On relâche l'admissibilité et la couverture en ne contrôlant qu'un ensemble $I$ de coordonnées. **Rappel de cours.** L'addition composante par composante est compatible avec l'ordre produit. Une fois les projections bornées, le principe des tiroirs impose une répétition si le chemin est trop long. La difficulté est de gérer les coordonnées qui sortent de la boîte en cours de chemin.

### Q9

> [!INDICATION]
> Choisir des transitions qui font progresser une seule coordonnée à la fois et une cible qui exige un gain dans chacune.

#### Solution

Pour $Y\ge 1$, prendre $x=0$, $y=(Y,\ldots,Y)$ et $T=\{e_1,\ldots,e_n\}$. On atteint $y$ en répétant chaque transition $Y$ fois. Chaque transition accroît de 1 la somme des coordonnées. Pour toute solution, cette somme est au moins $nY$. **Chaque promenade vers une solution a donc au moins $nY+1$ configurations.**

> [!METHODE]
> Pour prouver une borne inférieure sur tous les chemins, chercher une quantité qui augmente d'au plus une unité à chaque transition. Comparer sa valeur au départ à sa plus petite valeur dans l'ensemble des solutions.

### Q10

> [!INDICATION]
> Une promenade est déterminée par son point de départ et la suite des différences consécutives. Comparer ces différences avant et après translation.
>
> Pour recoller après une répétition projetée, chercher un décalage qui ramène le point de reprise sur le point de coupure.

#### Solution

1. La translation par $\Delta$ conserve les mises à jour. Sur $I$, elle augmente ou conserve chaque coordonnée. Elle préserve donc l'admissibilité et la couverture sur $I$.
2. Avec $\Delta=x_\alpha-x_\beta$, le point $x_\beta+\Delta$ vaut $x_\alpha$. On conserve les transitions jusqu'à $x_\alpha$, puis celles strictement après $x_\beta$, appliquées à partir de ce point. Si $\alpha=0$, la promenade commence toujours en $x_0$. Sur $I$, la partie translatée conserve les projections d'origine, puisque $\Delta_I=0$. **La nouvelle promenade est $I$-admissible et $I$-couvrante.**

Les deux points aux extrémités du morceau supprimé peuvent différer dans les coordonnées hors de $I$. La translation règle ce décalage dans l'espace complet, même lorsqu'il est non nul. Sur $I$ elle vaut zéro dans la seconde sous-question. C'est ce qui permet de supprimer un bloc sans modifier la suite des projections qui restent.

### Q11

> [!INDICATION]
> Compter les projections possibles des configurations, puis appliquer le principe des tiroirs à une promenade trop longue. Comment l'effacement modifie-t-il sa projection finale ?

#### Solution

Pour $r$ entier positif, il y a $r^{|I|}$ projections possibles dans la boîte. Dès qu'une projection se répète, supprimer le bloc de transitions entre ses deux occurrences, comme en Q10. La translation de la fin conserve chaque projection sur $I$, donc aussi la borne et la projection finale. Cette opération s'applique indépendamment de la couverture.

La longueur décroît à chaque effacement. À la fin, les projections sont distinctes. Il reste au plus $r^{|I|}$ configurations et **strictement moins de $r^{|I|}$ transitions**. Le chemin est un sous-chemin de $c$ et la projection finale est inchangée, ce qui préserve la couverture si elle était vérifiée. Pour un seuil réel, le même décompte donne cette borne avec $\lceil r
ceil$ à la place de $r$.

> [!METHODE]
> Garder à part le nombre de configurations et le nombre de transitions. Une promenade aux projections toutes distinctes peut atteindre le nombre total de cases de la boîte. Elle utilise alors exactement une transition de moins.

### Q12

> [!INDICATION]
> Procéder par exploration en profondeur avec un budget de transitions. À chaque appel, décider d'abord si s'arrêter à la configuration courante suffit.

#### Solution

La fonction suivante cherche un témoin. Pour obtenir le booléen demandé, tester si son appel sur $(x,k)$ renvoie un vecteur.

```text
chercher(z, h) :
    si y ≼ z :
        renvoyer z
    si h = 0 :
        renvoyer false
    pour chaque u dans T :
        w ← z + u
        si w est admissible :
            témoin ← chercher(w, h − 1)
            si témoin ≠ false :
                renvoyer témoin
    renvoyer false
```

Par récurrence sur $h$, la fonction trouve une cible couverte si le chemin vide convient ou si une première transition admissible permet de terminer en au plus $h-1$ pas. Réciproquement tout témoin rendu provient d'un tel chemin. Pour $t=|T|$, le temps est **$O(n\sum_{j=0}^k t^j)$**, en comptant aussi les essais rejetés et avec $t^0=1$.

Pour un appel de profondeur restante $h$, les réponses positives issues de transitions correspondent toutes à un problème de même forme avec un budget diminué de 1. Une mise à jour inadmissible ne crée pas d'appel récursif. Pour le temps, on la compte tout de même comme une tentative de fils. Le niveau $j$ a donc au plus $|T|^j$ tentatives, même si certains préfixes conduisent à la même configuration.

### Q13

> [!INDICATION]
> Que deviennent les tests d'admissibilité et de couverture lorsqu'ils sont tous deux adossés à une quantification sur l'ensemble vide ?

#### Solution

Sur l'ensemble vide de coordonnées, toute configuration est admissible et couvre la cible. Le chemin vide donne la promenade minimale, qui contient une configuration. Ainsi **$F(0)=1$**.

Le chemin vide ne comporte aucun pas et sa promenade comporte le point initial. Cette convention explique la valeur de départ des récurrences en Q17 et en Q30. Pour les instances sans promenade admissible et couvrante, la valeur de $M$ est fixée à zéro par une autre convention.

### Q14

> [!INDICATION]
> Étudier séparément une cible nulle et l'absence de toute mise à jour négative. Dans le second cas, regarder ce qu'il suffit de pouvoir faire sur chaque coordonnée déficitaire.

#### Solution

Posons $Y=\max(y)$ et $p=\operatorname{pic}(T)$. Si $Y=0$, toute configuration initiale admissible couvre la cible. Pour chaque $I$, une configuration $I$-admissible se couvre par le chemin vide et une configuration initiale hors du domaine admissible ne fournit aucune promenade. Dans ce cas **$F(n)=1$**.

Si $p=0$, les transitions sont toutes à coordonnées non négatives. Une coordonnée initialement déficitaire doit pouvoir être augmentée. Réciproquement, pour chaque coordonnée déficitaire, répéter une transition qui l'augmente remédie au déficit sans défaire les gains précédents.

```text
décider_cas_dégénéré(T, x, y) :
    pour i de 1 à n :
        si x(i) < y(i) et aucune transition u de T ne vérifie u(i) > 0 :
            renvoyer faux
    renvoyer vrai
```

Le coût est $O(n(1+|T|))$. Pour n'importe quel $I$ et tout départ $I$-admissible pour lequel une couverture existe, au plus $Y$ répétitions par coordonnée suffisent, soit au plus $|I|Y$ transitions.

$$\boxed{F(n)\le 1+nY}$$

> [!METHODE]
> Quand toutes les mises à jour sont positives ou nulles, les différents objectifs peuvent être poursuivis l'un après l'autre. Une transition qui résout un déficit ne peut pas en créer de nouveau. Avec des mises à jour négatives, ce raisonnement devra être remplacé par un contrôle des pertes.

### Q15

> [!INDICATION]
> Au premier franchissement du seuil, raccourcir séparément ce qui précède la sortie et ce qui la suit.
>
> Sur une coordonnée devenue grande, borner la perte pendant le suffixe. Dans la boîte, chercher une projection qui permettrait de terminer le chemin immédiatement si elle était visitée.

#### Solution

Écrivons $d=|I|$, $p=\operatorname{pic}(T)$, $Y=\max(y)$ et $h=f(I')$. Alors $h\ge 1$ et $r=ph+Y>Y$. Si le préfixe avant la sortie contient un point $I$-couvrant, on s'arrête à ce point et la Q11 donne au plus $r^d-1$ transitions, ce qui suffit.

Sinon, pour $l>0$, les projections du préfixe jusqu'à $x_{l-1}$ évitent $y_I$, qui appartient à la boîte. Après suppression des répétitions, il reste au plus $r^d-1$ configurations. Remettre la transition de sortie donne au plus $r^d-1$ transitions au total jusqu'à une configuration de projection $(x_l)_I$. Pour $l=0$, cette configuration est déjà le point de départ.

Appliquer $(\star)$ sur $I'$ à la fin du chemin d'origine, à partir de $x_l$. Cela donne un sous-chemin de longueur au plus $h-1$. Le rejouer depuis la nouvelle configuration de sortie conserve ses projections sur $I'$. Sur $I\setminus I'$, les valeurs partent d'au moins $r$ et perdent au plus $p(h-1)$, à tout instant. Elles restent donc au moins égales à $Y$. Le sous-chemin assemblé est admissible et couvrant sur $I$, de longueur au plus **$r^d+h-2$**.

Le raccourcissement avant la sortie doit conserver la **projection de raccordement sur tout $I$**, afin que la transition de sortie conserve son effet. Après la sortie, le sous-chemin fourni par $(\star)$ ne contrôle directement que les petites coordonnées. Les grandes ont une réserve initiale calculée pour absorber le coût du raccourcissement. L'unité gagnée dans le décompte vient de la séparation entre arrêt anticipé et boîte contenant une projection jamais visitée.

### Q16

> [!INDICATION]
> Choisir un seuil qui convienne quelle que soit la partie stricte $I'$ rencontrée à la sortie. Si aucune sortie ne se produit, quelle question s'applique directement ?

#### Solution

Soit $I$ non vide, $h=f_{\subset}(I)$ et $R=ph+Y$ avec les notations précédentes. Si toutes les projections restent dans la boîte de seuil $R$, la Q11 donne au plus $R^{|I|}-1$ transitions.

Sinon, à la première sortie, soit $I'$ l'ensemble strict des coordonnées de $I$ qui sont encore en dessous de $R$. L'argument de la Q15 s'applique avec ce seuil, car $R\ge p f(I')+Y$. On peut s'arrêter si le préfixe couvre déjà $I$. Dans l'autre cas, le préfixe raccourci avec sa transition de sortie coûte au plus $R^{|I|}-1$ transitions, et $(\star)$ donne une fin d'au plus $h-1$ transitions. Si la sortie est à la configuration finale, la fin est vide. On obtient dans tous les cas **un sous-chemin de longueur strictement inférieure à $R^{|I|}+h-1$**. Le cas $I=\varnothing$, pour lequel $f_{\subset}(I)$ n'est pas défini, se traite par le chemin vide.

> [!PIEGE]
> Le seuil est choisi avant de connaître $I'$. À la sortie, vérifier qu'il est au moins aussi grand que celui requis pour l'argument de Q15. L'argument se prolonge jusqu'à une sortie au dernier point, avec un suffixe de longueur nulle en transitions.

### Q17

> [!INDICATION]
> Induire sur le nombre de coordonnées contrôlées. Après la sortie de la boîte, quelle longueur peut-on garantir si le suffixe peut être choisi librement ?
>
> Pour l'estimation numérique, comparer le seuil à un multiple de la borne au rang précédent. Exploiter la marge entre les deux avant d'élever à la puissance $m$.

#### Solution

Posons $B=(p+2)Y$. Pour $m\ge 1$, supposons $A=F(m-1)$ fini et utilisons le seuil $R=pA+Y$. Soit un départ d'où existe une promenade admissible et couvrante sur $I$, avec $|I|=m$. Si son chemin reste dans la boîte, la Q11 le raccourcit à moins de $R^m$ transitions.

Sinon, raccourcir le préfixe borné jusqu'à la première sortie, puis remettre l'arête de sortie si elle existe. Cela coûte au plus $R^m$ transitions et préserve la projection du point de sortie sur $I$. Les coordonnées encore basses constituent un sous-ensemble strict $I'$ de $I$. Depuis le nouveau point de sortie, une couverture admissible sur $I'$ existe, car le suffixe initial peut être translaté. Par définition de $A$, il existe donc une fin d'au plus $A-1$ transitions. Sur les autres coordonnées, la perte est au plus $p(A-1)$, d'où admissibilité et couverture sur tout $I$. En comptant les configurations et en incluant les ensembles de cardinal inférieur, on obtient

$$F(m)\le (pA+Y)^m+A$$

Or $BA-R\ge A$ puisque $p,Y,A\ge1$. Pour des entiers $BA\ge R\ge 1$, on a $(BA)^m-R^m\ge BA-R$, donc

$$F(m)\le (BA)^m$$

La base $F(0)=1$ et l'inégalité $m(m!+1)\le(m+1)!$ donnent par récurrence

$$\boxed{F(n)\le \big((p+2)Y\big)^{(n+1)!}}$$

> [!PIEGE]
> Un minimum pris sur tous les chemins disponibles ne contrôle pas les sous-chemins d'un chemin imposé. La propriété $(\star)$ est donc une hypothèse propre à Q15–16. En Q17, après le raccordement, la projection intacte garantit l'existence d'un suffixe couvrant sur les petites coordonnées. On peut alors en choisir un de longueur minimale parmi tous les suffixes possibles depuis cette configuration.

### Q18

> [!INDICATION]
> Réutiliser la recherche bornée et conserver le vecteur qui déclenche son succès. Choisir le nombre de transitions à essayer à partir d'une borne sur la longueur des promenades.

#### Solution

On utilise la fonction de la Q12, qui renvoie un témoin.

```text
couvrir(T, x, y) :
    si y ≼ x :
        renvoyer x
    si T est vide :
        renvoyer false
    p ← pic(T)
    Y ← max(y)
    si p = 0 :
        k ← n × Y
    sinon :
        k ← ((p + 2) × Y)^((n + 1)!) − 1
    renvoyer chercher(x, k)
```

Après le premier test, $Y>0$. Les Q14 et Q17 garantissent que si une couverture existe, un témoin a au plus $k$ transitions. La Q12 assure la correction du résultat. Pour $t=|T|$, le temps est $O(n(1+t)+n\sum_{j=0}^k t^j)$ opérations scalaires, auquel s'ajoute le calcul de $k$. Dans le second cas, on peut calculer cette borne en $O(n+\log((n+1)!))$ multiplications avec une exponentiation binaire. En coût binaire, les coordonnées et la profondeur manipulées pendant la recherche tiennent sur $O(\log(2+\|x\|_\infty+Y+k(1+\|T\|_{\max})))$ bits.

Le maximum de longueur concerne seulement les promenades les plus courtes, pour les départs depuis lesquels une couverture existe. C'est suffisant pour la recherche. Une fois la borne fixée, le retour d'échec signifie que tous les préfixes admissibles possibles dans la limite ont été traités.

## Partie III — Chemins

On cherche à reconnaître les fonctions de comptage de chemins dans un graphe orienté. **Rappel de cours.** Un parcours eulérien traverse chaque arc une seule fois. Ici, un arc de comptage $k$ fournit $k$ copies. Les degrés du multigraphe obtenu se lisent donc comme des sommes de comptages, qui deviennent des équations linéaires.

### Q19

> [!INDICATION]
> Essayer un cycle orienté dont deux arcs non consécutifs ont des extrémités disjointes. Pour la dernière demande, faire varier l'origine d'un parcours du cycle.

#### Solution

Prendre un cycle orienté de quatre sommets distincts, d'arcs $a,b,c,d$ dans cet ordre. Notons $\mathbf 1_a$ la fonction de comptage valant 1 sur $a$ et 0 sur les autres arcs, et de même pour les autres arcs.

1. $\mathbf 1_a$ et $\mathbf 1_c$ sont les images des chemins d'un seul arc. Le support de leur somme comporte deux arcs disjoints et ne peut être parcouru sans emprunter un arc de comptage nul.
2. La somme $\mathbf 1_a+\mathbf 1_c$ et, de même, $\mathbf 1_b+\mathbf 1_d$ ne sont pas des images de chemins. Leur somme est l'image d'un tour complet.
3. Les chemins $abcd$ et $bcda$ sont distincts et ont la même image, égale à 1 sur chaque arc.

L'image est un comptage et oublie l'ordre des arcs. On peut donc additionner deux fonctions même lorsqu'on ne peut pas concaténer les chemins dont elles proviennent. Dessiner le support non orienté aide à vérifier les impossibilités des deux premiers exemples.

### Q20

> [!INDICATION]
> Un chemin fermé peut être parcouru en faisant commencer la suite de ses arcs à un autre sommet qu'il visite. Chercher le lieu où raccorder les deux parcours.

#### Solution

Choisir un sommet commun $v$. Faire commencer le chemin fermé $c_2$ en $v$ par permutation circulaire de ses arcs, puis l'insérer à une occurrence de $v$ dans $c_1$. Pour un chemin fermé vide, l'insertion laisse $c_1$ inchangé. **Les extrémités sont celles de $c_1$ et les comptages s'additionnent.**

> [!METHODE]
> Représenter le chemin principal comme un préfixe et un suffixe qui se rencontrent au sommet choisi. L'insertion d'un détour fermé à cette jonction maintient la compatibilité des arcs et ajoute ses comptages au total.

### Q21

> [!INDICATION]
> Étudier ce qui se passe au passage par un sommet intérieur, puis aux extrémités. Pour la connexité, suivre l'ordre dans lequel les arcs sont visités.

#### Solution

Le support est connexe, puisque parcourir le chemin relie tous ses sommets incidents dans le graphe non orienté associé. Le support d'un chemin vide est vide et vérifie la définition de connexité par quantification sur les sommets.

Pour un sommet $t$, notons $D_t(\mathcal I)$ la somme des comptages d'entrée moins celle des comptages de sortie. Si le chemin visite successivement $s_0,\ldots,s_k$, chaque visite intermédiaire donne une entrée et une sortie. Il reste

$$D_t(\mathcal I_c)=\mathbf 1_{t=s'}-\mathbf 1_{t=s}$$

C'est le bilan nul dans (II), et dans (III) le bilan vaut $-1$ en $s$, $1$ en $s'$ et $0$ ailleurs.

Une boucle contribue une fois au degré entrant et une fois au degré sortant de son sommet. Plus généralement, même si un sommet revient plusieurs fois, les contributions intermédiaires se compensent terme à terme. Le signe du bilan dépend du sens choisi, ici **entrées moins sorties**.

### Q22

> [!INDICATION]
> Remplacer chaque arc par autant de copies que son comptage. Dans le cas équilibré, suivre des copies distinctes jusqu'à être bloqué et utiliser le bilan au point de blocage.
>
> Pour des extrémités différentes, ajouter temporairement une copie qui rétablit l'équilibre. Réfléchir au point où couper le circuit obtenu.

#### Solution

La nécessité est la Q21. Pour la réciproque, si l'image est nulle et que les conditions sont satisfaites, l'existence de $s$ permet de prendre un chemin vide en ce sommet.

Pour une image non nulle, prendre un multigraphe ayant $\mathcal I(a)$ copies de chaque arc $a$. Dans le cas équilibré, partir d'un sommet incident et suivre les copies encore libres jusqu'au blocage. Le point de blocage est le départ. En effet, en tout autre point final, le chemin en cours aurait utilisé une entrée de plus qu'une sortie, ce qui laisse une sortie libre par équilibre des degrés. On a donc un circuit. En le retirant, les degrés résiduels restent équilibrés. S'il reste des arcs, la connexité du support assure qu'un arc libre rencontre un sommet du circuit. L'équilibre résiduel permet de partir de ce sommet pour former un circuit supplémentaire, puis de l'insérer par la Q20. La répétition de cette opération épuise les copies.

Si $s\ne s'$, ajouter une copie artificielle $s'\to s$, ce qui équilibre tous les sommets et préserve la connexité. Dans le circuit obtenu, commencer juste après cette copie et la supprimer. Le chemin ainsi obtenu va de $s$ à $s'$ et a exactement l'image prescrite. **Les conditions sont suffisantes.**

> [!METHODE]
> Après un premier circuit, les arcs encore libres forment un nouveau graphe équilibré. La connexité utilisée pour poursuivre est celle du support initial. Pour le cas fermé, les conditions n'imposent pas le sommet de départ si celui qu'on a nommé est isolé. Un sommet incident au support suffit à l'existence demandée.

### Q23

> [!INDICATION]
> Ramener les contraintes strictes et les égalités à des inégalités larges. Exploiter l'intégralité des produits matrice-vecteur.

#### Solution

Sur les entiers, chaque inégalité stricte de la deuxième série équivaut à relever le second membre de 1. Chaque égalité de la troisième série équivaut à deux inégalités opposées. Il suffit donc de former

$$\mathcal B=\begin{pmatrix} B_0\\ B_1\\ B_2\\ -B_2\end{pmatrix}$$

$$b=\begin{pmatrix} b_0\\ b_1+\mathbf 1\\ b_2\\ -b_2\end{pmatrix}$$

et de **répondre oui si et seulement si $\mathrm{SOL}^{+}(\mathcal B,b)$ renvoie un vecteur**. La construction coûte $O(N(1+\alpha))$ opérations scalaires pour $4N$ lignes et $\alpha$ colonnes. Si le solveur est réalisé par énumération, on choisit un entier $D\ge C$ et une borne entière $\beta\ge\max(2,\alpha)$ pour les valeurs absolues des coefficients et des seconds membres. Pour $L_0$ lignes et $m$ colonnes, il suffit d'essayer les vecteurs de $[0,\beta^{DL_0}-1]^m$, soit $\beta^{DL_0m}$ candidats à vérifier en $O(1+L_0(1+m))$ chacun. Ici on a $L_0=4N$ et $m=\alpha$.

> [!METHODE]
> Empiler les lignes représente une conjonction de contraintes. Compter les lignes après transformation est important car la borne de taille d'un témoin croît exponentiellement avec ce nombre. Choisir $\beta$ après les translations des seconds membres, qui peuvent accroître leur valeur absolue.

### Q24

> [!INDICATION]
> Donner une variable à chaque arc du support imposé et l'obliger à être utilisé. Écrire les bilans de la Q21 pour des extrémités fixées.
>
> Les origines et extrémités ne sont pas précisées. Chercher combien de systèmes suffisent pour traiter tous les bilans possibles.

#### Solution

Poser $m=|A'|$ et attribuer à chaque arc de $A'$ un comptage $x_a=1+z_a$, avec $z_a\in\mathbb N$. Les arcs hors de $A'$ ont comptage nul. Comme $G'$ est connexe avec au moins un arc, ses sommets sont exactement ceux incidents à $A'$. Le support ainsi imposé est donc $G'$.

Former un système pour des extrémités confondues, et un pour chaque couple ordonné $(s,s')$ de sommets distincts de $S'$. Pour le premier système, imposer le bilan nul en tout sommet de $S'$. Pour les autres, imposer les bilans $-1$ en $s$, $1$ en $s'$ et $0$ ailleurs. Ajouter à chaque système $\mathcal B x\ge b$ et effectuer la substitution $x=\mathbf 1+z$, avec colonnes ordonnées suivant $\rho$. Dédoubler les égalités de bilan, puis appeler $\mathrm{SOL}^{+}$ comme en Q23.

D'après les Q21 et Q22, **le chemin voulu existe si et seulement si au moins un appel réussit**. Les bilans hors de $S'$ sont nuls automatiquement. Pour $q=|S'|$, on forme au plus $q^2$ systèmes de $\alpha+2q$ lignes et $m$ colonnes, chacun en $O(m(\alpha+q))$ opérations. Si $U$ majore 1 et les valeurs absolues de $\mathcal B$ et $b$, on peut utiliser $\beta=(m+1)U+1$ dans le coût d'énumération de la Q23.

Remplacer un entier positif par 1 plus un entier naturel force sa positivité sans ajouter une ligne par arc. Cela conserve la connexité du support exigée par Q22. En revanche, la substitution translate les seconds membres. L'estimation de $\beta$ vient d'une somme d'au plus $m$ coefficients sur chaque ligne.

## Partie IV — Problème de finitude

L'équivalence admise dans l'énoncé permet de chercher une promenade auto-couvrante pour décider de l'infinitude. **Rappel de cours.** Si une suite de mises à jour est admissible depuis $x$, elle le reste depuis $x+\Delta$ pour tout décalage non négatif. Cette monotonie permet de répéter un segment dont le déplacement est non négatif.

### Q25

> [!INDICATION]
> Exprimer l'auto-couverture par une différence de deux vecteurs. Comparer cette différence avant et après translation.

#### Solution

La translation par $\Delta$ conserve toutes les différences consécutives, donc les transitions. Si $x_l\prec x_k$, la différence $(x_k+\Delta)-(x_l+\Delta)$ est toujours non négative et non nulle. **La promenade translatée est auto-couvrante.**

> [!PIEGE]
> La croissance stricte pour l'ordre produit exige un gain dans au moins une coordonnée, avec des gains positifs ou nuls partout ailleurs. Une translation conserve ce test. Pour préserver aussi l'admissibilité sur des coordonnées données, il faut contrôler la translation sur ces coordonnées.

### Q26

> [!INDICATION]
> Retenir d'abord les arcs utilisés par le témoin et écrire un système dont les variables sont leurs multiplicités.
>
> Exiger un gain d'au moins 1 sur une coordonnée où le témoin croît et un gain non négatif ailleurs. Combien de lignes faut-il pour imposer en plus les extrémités du parcours ?

#### Solution

Soient $L=\operatorname{taille}(T)$ et $U=\|T\|_{\max}$. Garder comme arcs les transitions étiquetées effectivement utilisées dans le pseudo-calcul témoin. Deux transitions distinctes entre les mêmes états gardent chacune leur étiquette. Ce support est connexe et rencontre tous les états de $S$, puisque le témoin les visite et possède au moins une transition. Notons $m$ le nombre d'arcs retenus et $u_e$ la mise à jour de l'arc $e$.

Choisir une coordonnée $i$ où $x_k$ est strictement supérieur à $x_0$. Pour les multiplicités $x_e=1+z_e$ avec $z_e\in\mathbb N$, imposer les bilans de la Q21 pour les extrémités $s_0,s_k$, et la condition suivante sur la somme des étiquettes.

$$\sum_e x_e u_e \succeq e_i$$

Le témoin fournit une solution. Après substitution et dédoublement des bilans, il y a $n+2|S|$ inégalités. Les valeurs absolues des coefficients et des seconds membres sont au plus $1+m\max(1,U)$. Pour $r$ entier positif, on a $|S|\le r^n$ et $m\le r^{2n}|T|$. La définition de $L$ donne $2^L\ge 1+|T|\max(1,U)$ pour $T$ non vide. Ainsi $\beta=r^{2n}2^L$ est une borne convenable, au moins égale à $m$.

Le résultat admis avant la Q23 fournit des multiplicités $x_e\le\beta^{C(n+2|S|)}$. La preuve eulérienne de la Q22 s'applique aux arcs étiquetés. Si les extrémités coïncident, le circuit peut partir de $s_0$, qui est incident au support. On obtient un pseudo-calcul qui part de $(s_0,x_0)$, se termine en $s_k$ et dont le déplacement domine $e_i$. Sa longueur en transitions est au plus $m\beta^{C(n+2|S|)}$. Pour conserver des bornes entières, fixons un entier $D\ge C$. On peut prendre

$$\boxed{\mathcal F(n,r,L)=(r^{2n}2^L)^{D(2r^{2n}+n+1)}}$$

En particulier $k'\le\mathcal F(n,r,L)$. Si $T$ est vide, aucun témoin à déplacement strict n'existe.

> [!METHODE]
> Le résultat sur les solutions entières fournit de petits comptages, donc une petite longueur. Le critère eulérien redonne ensuite un ordre pour les arcs. Ces deux étapes jouent des rôles distincts. Dans le système, deux arcs parallèles peuvent avoir des mises à jour différentes et reçoivent chacun une variable. Dans la reconstruction, le sommet de contrôle détermine déjà la projection sur $I$ de toute configuration atteinte.

### Q27

> [!INDICATION]
> Partager la promenade à l'indice qui sert de témoin de croissance. Raccourcir le préfixe par effacement et traiter le suffixe sur le graphe des projections visitées.

#### Solution

Choisir $l<k$ avec $x_l\prec x_k$. Raccourcir le préfixe jusqu'à $x_l$ par la Q11. On garde sa projection finale et on utilise strictement moins de $r^{|I|}$ transitions.

Pour le suffixe, prendre pour états les projections sur $I$ des points de $x_l,\ldots,x_k$. Autoriser les transitions de $T$ compatibles avec ces projections. Le graphe est connexe et le suffixe satisfait les hypothèses de Q26. Tout pseudo-calcul obtenu en partant de $x_l$ suit dans ses coordonnées $I$ les états de contrôle, par récurrence sur les transitions. Il est donc $I$-$r$-admissible. La Q26 fournit un suffixe d'au plus $\mathcal F(n,r,L)$ transitions et à déplacement strictement positif pour l'ordre $\prec$.

Rejouer ce suffixe depuis le nouveau point de raccordement. La translation est nulle sur $I$ et conserve la croissance stricte (Q25). En comptant les configurations, la promenade obtenue a une longueur d'au plus **$r^{|I|}+\mathcal F(n,r,L)$**.

Le préfixe peut perdre ou gagner sur des coordonnées hors de $I$ lors du raccourcissement. Le nouveau suffixe est donc translaté d'autant. Sa projection sur $I$ continue de suivre les états du graphe et le déplacement complet entre ses extrémités reste le même. Ces deux vérifications établissent ensemble la propriété attendue.

### Q28

> [!INDICATION]
> Sur l'ensemble vide, combien d'états de contrôle projetés faut-il utiliser ? Chercher d'abord un segment à déplacement strict dans une promenade témoin.

#### Solution

Avec $I=\varnothing$, l'admissibilité est automatique. Si une promenade auto-couvrante existe, extraire un segment dont le déplacement est non négatif et non nul, puis le translater pour le faire partir de la configuration initiale. Appliquer la Q26 avec $r=1$, un unique état (la projection vide) et toutes les transitions de $T$ en boucle. Il en résulte un témoin d'au plus $\mathcal F(n,1,L)$ transitions. En l'absence de témoin la valeur par défaut est 0. Ainsi

$$\boxed{G(0)\le 1+\mathcal F(n,1,L)}$$

Sur aucune coordonnée on n'impose une borne ni même la non-négativité. La seule condition restante est l'existence d'un gain non négatif et non nul sur le vecteur complet. La translation recentre ce gain à n'importe quel départ. On peut donc obtenir une borne uniforme indépendante des valeurs initiales.

### Q29

> [!INDICATION]
> Essayer un seuil proportionnel au coût maximal d'une transition et à la longueur disponible pour un ensemble strict de coordonnées.
>
> Si la sortie de la boîte se produit après le début du segment croissant, prolonger la promenade jusqu'à disposer d'un segment croissant entièrement après la sortie.

#### Solution

Posons $h=g_{\subset}(I)$ et $p=\operatorname{pic}(T)$. Si $h=0$, aucun témoin ne peut exister, puisque $g(\varnothing)=0$. Si $p=0$, toute transition est non négative. Une transition non nulle suffit à réaliser la croissance en un pas depuis tout départ $I$-admissible. Ainsi $g(I)$ vaut 2 dans ce cas, et 0 si toutes les transitions sont nulles.

Supposons maintenant $p\ge 1$ et $h>0$. On a $h\ge 2$. Fixer $r=ph$. Une promenade auto-couvrante qui reste dans la boîte se raccourcit par la Q27. Sinon, noter $j$ l'indice de la première sortie. Raccourcir le préfixe jusqu'à $x_{j-1}$ par la Q11, puis remettre la transition de sortie. On atteint ainsi un point de même projection sur $I$ que $x_j$ en au plus $r^{|I|}$ transitions. Pour $j=0$, le préfixe est vide.

Soit $I'\subsetneq I$ l'ensemble des coordonnées encore inférieures à $r$. Une promenade $I'$-admissible et auto-couvrante existe depuis $x_j$. En effet, suivre la promenade initiale jusqu'à $x_k$ puis, pour un témoin $x_l\prec x_k$, rejouer le segment de $x_l$ à $x_k$ depuis $x_k$. Ce segment est translaté par un vecteur non négatif et son déplacement est strict pour $\prec$. Il assure l'auto-couverture même si $l<j$.

On peut donc choisir depuis $x_j$ un témoin pour $I'$ d'au plus $h$ configurations. Le rejouer depuis le nouveau point de sortie conserve l'admissibilité sur $I'$. Sur $I\setminus I'$, les compteurs partent d'au moins $r$ et perdent au plus $p(h-1)$, donc restent non négatifs. La croissance stricte est conservée dans toutes les coordonnées. Au total, il y a au plus $r^{|I|}+h$ configurations. Comme $\mathcal F(n,r,L)\ge r\ge h$, les deux cas donnent

$$\boxed{g(I)\le r^{|I|}+\mathcal F(n,r,L)}$$

> [!PIEGE]
> La portion originale après la sortie peut avoir perdu le point de comparaison qui prouvait l'auto-couverture. La répétition du segment de croissance depuis son propre point final crée un nouveau témoin. Elle est licite sur les coordonnées déjà contrôlées puisque la translation entre les deux points de départ est non négative.

### Q30

> [!INDICATION]
> Bâtir un majorant calculable en fonction du nombre de coordonnées. Avec cette limite, explorer les chemins admissibles en conservant les configurations rencontrées sur le chemin courant.

#### Solution

Si $T$ est vide, l'ensemble accessible est réduit à $x$. Si $p=0$, il est infini exactement lorsqu'une transition est non nulle. Supposons $p\ge 1$. Avec $L=\operatorname{taille}(T)$, calculer les bornes entières suivantes.

$$H_0=1+\mathcal F(n,1,L)$$

$$R_m=pH_{m-1}$$

$$H_m=R_m^m+\mathcal F(n,R_m,L)$$

Pour $1\le m\le n$, $H_m\ge H_{m-1}$. Comme $\mathcal F$ est croissante en son deuxième argument, les Q28 et Q29 donnent par récurrence $G(m)\le H_m$. Poser $K=H_n-1$.

```text
détecter(z, h, ancêtres) :
    si un v de ancêtres vérifie v ≺ z :
        renvoyer vrai
    si h = 0 :
        renvoyer faux
    pour chaque u dans T :
        w ← z + u
        si w est admissible :
            si détecter(w, h − 1, ancêtres suivi de z) :
                renvoyer vrai
    renvoyer faux
```

Lancer `détecter(x, K, liste vide)` dans le cas $p\ge 1$. La recherche examine toutes les promenades admissibles jusqu'à $K$ transitions et trouve exactement celles dont un point final domine strictement un ancêtre. La borne garantit un tel témoin s'il en existe un sans limite de longueur. **L'équivalence admise en partie IV prouve la décision de l'infinitude.**

Pour $t=|T|$, le temps de recherche est $O(n(K+1)\sum_{j=0}^{K}t^j)$ opérations scalaires. Le calcul de $p$ et de $L$ se fait par balayage des transitions. Les puissances de la récurrence se calculent par exponentiation binaire, en un nombre de multiplications logarithmique en chacun des exposants. Pendant la recherche, les compteurs ont $O(\log(2+\|x\|_\infty+K\|T\|_{\max}))$ bits.

> [!METHODE]
> Deux explorations peuvent arriver à la même configuration avec des ancêtres différents. Le test de croissance stricte dépend de ce contexte. Il faut retrouver les configurations de la branche courante pendant la recherche et les retirer en remontant. Un marquage par configuration seule, suffisant pour la Q6, ne réalise pas ce test.

## Bilan

Un jeton d'état ramène les deux problèmes des SAVE à ceux des SAV. La couverture se décide en bornant la longueur d'un témoin grâce à la suppression des répétitions projetées. Pour la finitude, l'équivalence admise ramène la décision à la recherche d'une croissance stricte sur une même promenade. La compression des parcours à projection bornée s'appuie alors sur les bilans eulériens et sur la borne de solutions entières admise dans le sujet.

Pour reprendre le sujet, refaire Q11, Q22 et Q29 en posant à chaque fois les données conservées au raccordement. Dans la couverture, une coordonnée qui franchit le seuil dispose d'assez de réserve pour le suffixe. Dans la finitude, il faut en plus conserver un déplacement non nul et non négatif sur le vecteur complet. Sur un autre problème de graphe, Q6 et Q30 donnent deux exemples de données à mémoriser pendant une exploration, selon que la propriété dépend du sommet seul ou de la branche qui y mène.
