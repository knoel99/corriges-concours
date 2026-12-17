# ENS MP — Informatique 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve commune aux ENS de Paris, Lyon et Cachan, en filière MP (groupe I), dure quatre heures. Ses 30 questions étudient des automates à compteurs naturels et deux problèmes de décision, la couverture d'une cible et la finitude de l'ensemble des configurations accessibles. Les algorithmes sont en pseudo-code. Les coûts sont donnés dans le pire cas, en opérations arithmétiques ou scalaires, sauf mention contraire.

Un chemin de $k$ transitions induit une promenade de longueur $k+1$. La notation $x\prec y$ désigne la domination coordonnée par coordonnée avec au moins une inégalité stricte.

## Partie I — Systèmes d’addition de vecteurs

### Q1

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

### Q2

#### Solution

Une excursion de $A$ à $B$ puis à $A$ s'écrit $t_2t_4^jt_3$. Elle consomme une unité du premier compteur. La somme des deuxième et troisième compteurs vaut toujours 1, donc $j\le 1$. Seule $t_4$ augmente le quatrième compteur. L'ensemble cherché est formé **des 12 quadruplets naturels** $(a,b,c,d)$ satisfaisant les trois conditions suivantes.

$$a\le 2$$

$$b+c=1$$

$$d\le 2-a$$

Pour réaliser chacun d'eux, exécuter $d$ blocs $t_1t_2t_4t_3$, puis $2-a-d$ blocs $t_2t_3$, et terminer par $t_1$ si $c=1$.

### Q3

#### Solution

Depuis $(A,(a,b,0,0))$, la somme des deuxième et troisième compteurs reste $b$. Il y a au plus $a$ excursions, et chacune contient au plus $b$ applications de $t_4$. Ainsi **$d\le ab$**. Si $b=0$, le chemin vide atteint l'unique valeur possible $d=0$.

Si $b>0$, écrire $d=qb+r$ avec $0\le r<b$. Exécuter $q$ blocs $t_1^bt_2t_4^bt_3$. Chaque bloc consomme une unité du premier compteur, restaure les deuxième et troisième et produit $b$ unités au quatrième. Si $r>0$, on a $q<a$ et on ajoute le bloc $t_1^rt_2t_4^rt_3$, qui produit $r$ unités. Cela réalise **tout $d$ entre 0 et $ab$** avec retour en $A$.

### Q4

#### Solution

La boucle $t_5$ en $C$ a pour mise à jour $(-1,1,1,0,0)$ et $t_6$ mène de $C$ à $A$ avec mise à jour nulle. Après $h$ tours de la boucle, où $0\le h\le a$, l'entrée en $A$ se fait au vecteur $(a-h,h,b+h,0,0)$. Sur les quatre dernières coordonnées, les transitions entre $A$ et $B$ sont celles de $\mathcal S_{\mathrm{mult}}$.

La Q3 donne toutes les valeurs de sortie entre 0 et $h(b+h)$. Ce produit est croissant en $h$ et le choix $h=a$ réalise tout l'intervalle maximal.

$$\boxed{f(a,b)=a(a+b)}$$

### Q5

#### Solution

Posons $M=b+c$. Au cours du calcul, la somme des deuxième et troisième compteurs reste $M$ et le premier compteur décroît de 1 à chaque entrée en $B$. Chaque séjour en $B$ produit au plus $M$ unités au quatrième compteur. Chaque application de $t_4$ consomme une unité du troisième compteur, que rien ne réapprovisionne pendant le séjour. Ainsi, en $A$ comme en $B$, les coordonnées $(a',b',c',d')$ vérifient

$$a'\le a$$

$$b'+c'=M$$

$$d\le d'$$

$$d'\le d+aM$$

**L'ensemble demandé est fini pour tout quadruplet initial.**

### Q6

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

### Q7

#### Solution

Pour chaque boucle $s\xrightarrow{u}s$, créer un état distinct $m$ et la remplacer par $s\xrightarrow{u}m\xrightarrow{0}s$. La première transition est admissible exactement lorsque la boucle l'est, et la seconde conserve les compteurs. En développant ou en contractant ces blocs, on retrouve exactement les calculs dont les extrémités sont des états d'origine. Cela donne la réduction de (P1), avec le même état acceptant.

Toute configuration accessible en un état auxiliaire a pour successeur immédiat une configuration accessible en un état d'origine avec les mêmes compteurs. Chaque état auxiliaire est attaché à une seule boucle et il y en a un nombre fini. **La finitude des configurations accessibles est conservée**, ce qui donne la réduction de (P2). La construction coûte $O(|S|+n|T|)$, auquel s'ajoute un appel au solveur correspondant.

### Q8

#### Solution

Après la Q7, tout changement d'état $s\xrightarrow{u}s'$ vérifie $s\ne s'$. Ajouter une coordonnée par état et coder $(s,x)$ par $(x,e_s)$, où $e_s$ est le vecteur unité de l'état $s$. Remplacer chaque transition par le vecteur $(u,e_{s'}-e_s)$.

À partir d'un codage valide, une transition est admissible exactement lorsque le jeton d'état est en $s$ et que les compteurs mis à jour sont naturels. Elle déplace le jeton vers $s'$ et conserve la forme du codage. Par récurrence, **les configurations accessibles se correspondent bijectivement**. Ainsi (P2) se ramène à (P2′), et (P1) à la couverture de $(0,e_{s_{\mathrm{Acc}}})$ dans (P1′). Pour $q$ états et $t$ transitions après la Q7, former l'instance coûte $O((n+q)(1+t))$, hors appel au solveur.

## Partie II — Atteignabilité d’un état acceptant

### Q9

#### Solution

Pour $Y\ge 1$, prendre $x=0$, $y=(Y,\ldots,Y)$ et $T=\{e_1,\ldots,e_n\}$. On atteint $y$ en répétant chaque transition $Y$ fois. Chaque transition accroît de 1 la somme des coordonnées. Pour toute solution, cette somme est au moins $nY$. **Chaque promenade vers une solution a donc au moins $nY+1$ configurations.**

### Q10

#### Solution

1. La translation par $\Delta$ conserve les mises à jour. Sur $I$, elle augmente ou conserve chaque coordonnée. Elle préserve donc l'admissibilité et la couverture sur $I$.
2. Avec $\Delta=x_\alpha-x_\beta$, le point $x_\beta+\Delta$ vaut $x_\alpha$. On conserve les transitions jusqu'à $x_\alpha$, puis celles strictement après $x_\beta$, appliquées à partir de ce point. Si $\alpha=0$, la promenade commence toujours en $x_0$. Sur $I$, la partie translatée conserve les projections d'origine, puisque $\Delta_I=0$. **La nouvelle promenade est $I$-admissible et $I$-couvrante.**

### Q11

#### Solution

Pour $r$ entier positif, il y a $r^{|I|}$ projections possibles dans la boîte. Dès qu'une projection se répète, supprimer le bloc de transitions entre ses deux occurrences, comme en Q10. La translation de la fin conserve chaque projection sur $I$, donc aussi la borne et la projection finale. Cette opération s'applique indépendamment de la couverture.

La longueur décroît à chaque effacement. À la fin, les projections sont distinctes. Il reste au plus $r^{|I|}$ configurations et **strictement moins de $r^{|I|}$ transitions**. Le chemin est un sous-chemin de $c$ et la projection finale est inchangée, ce qui préserve la couverture si elle était vérifiée. Pour un seuil réel, le même décompte donne cette borne avec $\lceil r
ceil$ à la place de $r$.

### Q12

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

### Q13

#### Solution

Sur l'ensemble vide de coordonnées, toute configuration est admissible et couvre la cible. Le chemin vide donne la promenade minimale, qui contient une configuration. Ainsi **$F(0)=1$**.

### Q14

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

### Q15

#### Solution

Écrivons $d=|I|$, $p=\operatorname{pic}(T)$, $Y=\max(y)$ et $h=f(I')$. Alors $h\ge 1$ et $r=ph+Y>Y$. Si le préfixe avant la sortie contient un point $I$-couvrant, on s'arrête à ce point et la Q11 donne au plus $r^d-1$ transitions, ce qui suffit.

Sinon, pour $l>0$, les projections du préfixe jusqu'à $x_{l-1}$ évitent $y_I$, qui appartient à la boîte. Après suppression des répétitions, il reste au plus $r^d-1$ configurations. Remettre la transition de sortie donne au plus $r^d-1$ transitions au total jusqu'à une configuration de projection $(x_l)_I$. Pour $l=0$, cette configuration est déjà le point de départ.

Appliquer $(\star)$ sur $I'$ à la fin du chemin d'origine, à partir de $x_l$. Cela donne un sous-chemin de longueur au plus $h-1$. Le rejouer depuis la nouvelle configuration de sortie conserve ses projections sur $I'$. Sur $I\setminus I'$, les valeurs partent d'au moins $r$ et perdent au plus $p(h-1)$, à tout instant. Elles restent donc au moins égales à $Y$. Le sous-chemin assemblé est admissible et couvrant sur $I$, de longueur au plus **$r^d+h-2$**.

### Q16

#### Solution

Soit $I$ non vide, $h=f_{\subset}(I)$ et $R=ph+Y$ avec les notations précédentes. Si toutes les projections restent dans la boîte de seuil $R$, la Q11 donne au plus $R^{|I|}-1$ transitions.

Sinon, à la première sortie, soit $I'$ l'ensemble strict des coordonnées de $I$ qui sont encore en dessous de $R$. L'argument de la Q15 s'applique avec ce seuil, car $R\ge p f(I')+Y$. On peut s'arrêter si le préfixe couvre déjà $I$. Dans l'autre cas, le préfixe raccourci avec sa transition de sortie coûte au plus $R^{|I|}-1$ transitions, et $(\star)$ donne une fin d'au plus $h-1$ transitions. Si la sortie est à la configuration finale, la fin est vide. On obtient dans tous les cas **un sous-chemin de longueur strictement inférieure à $R^{|I|}+h-1$**. Le cas $I=\varnothing$, pour lequel $f_{\subset}(I)$ n'est pas défini, se traite par le chemin vide.

### Q17

#### Solution

Posons $B=(p+2)Y$. Pour $m\ge 1$, supposons $A=F(m-1)$ fini et utilisons le seuil $R=pA+Y$. Soit un départ d'où existe une promenade admissible et couvrante sur $I$, avec $|I|=m$. Si son chemin reste dans la boîte, la Q11 le raccourcit à moins de $R^m$ transitions.

Sinon, raccourcir le préfixe borné jusqu'à la première sortie, puis remettre l'arête de sortie si elle existe. Cela coûte au plus $R^m$ transitions et préserve la projection du point de sortie sur $I$. Les coordonnées encore basses constituent un sous-ensemble strict $I'$ de $I$. Depuis le nouveau point de sortie, une couverture admissible sur $I'$ existe, car le suffixe initial peut être translaté. Par définition de $A$, il existe donc une fin d'au plus $A-1$ transitions. Sur les autres coordonnées, la perte est au plus $p(A-1)$, d'où admissibilité et couverture sur tout $I$. En comptant les configurations et en incluant les ensembles de cardinal inférieur, on obtient

$$F(m)\le (pA+Y)^m+A$$

Or $BA-R\ge A$ puisque $p,Y,A\ge1$. Pour des entiers $BA\ge R\ge 1$, on a $(BA)^m-R^m\ge BA-R$, donc

$$F(m)\le (BA)^m$$

La base $F(0)=1$ et l'inégalité $m(m!+1)\le(m+1)!$ donnent par récurrence

$$\boxed{F(n)\le \big((p+2)Y\big)^{(n+1)!}}$$

### Q18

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

## Partie III — Chemins

### Q19

#### Solution

Prendre un cycle orienté de quatre sommets distincts, d'arcs $a,b,c,d$ dans cet ordre. Notons $\mathbf 1_a$ la fonction de comptage valant 1 sur $a$ et 0 sur les autres arcs, et de même pour les autres arcs.

1. $\mathbf 1_a$ et $\mathbf 1_c$ sont les images des chemins d'un seul arc. Le support de leur somme comporte deux arcs disjoints et ne peut être parcouru sans emprunter un arc de comptage nul.
2. La somme $\mathbf 1_a+\mathbf 1_c$ et, de même, $\mathbf 1_b+\mathbf 1_d$ ne sont pas des images de chemins. Leur somme est l'image d'un tour complet.
3. Les chemins $abcd$ et $bcda$ sont distincts et ont la même image, égale à 1 sur chaque arc.

### Q20

#### Solution

Choisir un sommet commun $v$. Faire commencer le chemin fermé $c_2$ en $v$ par permutation circulaire de ses arcs, puis l'insérer à une occurrence de $v$ dans $c_1$. Pour un chemin fermé vide, l'insertion laisse $c_1$ inchangé. **Les extrémités sont celles de $c_1$ et les comptages s'additionnent.**

### Q21

#### Solution

Le support est connexe, puisque parcourir le chemin relie tous ses sommets incidents dans le graphe non orienté associé. Le support d'un chemin vide est vide et vérifie la définition de connexité par quantification sur les sommets.

Pour un sommet $t$, notons $D_t(\mathcal I)$ la somme des comptages d'entrée moins celle des comptages de sortie. Si le chemin visite successivement $s_0,\ldots,s_k$, chaque visite intermédiaire donne une entrée et une sortie. Il reste

$$D_t(\mathcal I_c)=\mathbf 1_{t=s'}-\mathbf 1_{t=s}$$

C'est le bilan nul dans (II), et dans (III) le bilan vaut $-1$ en $s$, $1$ en $s'$ et $0$ ailleurs.

### Q22

#### Solution

La nécessité est la Q21. Pour la réciproque, si l'image est nulle et que les conditions sont satisfaites, l'existence de $s$ permet de prendre un chemin vide en ce sommet.

Pour une image non nulle, prendre un multigraphe ayant $\mathcal I(a)$ copies de chaque arc $a$. Dans le cas équilibré, partir d'un sommet incident et suivre les copies encore libres jusqu'au blocage. Le point de blocage est le départ. En effet, en tout autre point final, le chemin en cours aurait utilisé une entrée de plus qu'une sortie, ce qui laisse une sortie libre par équilibre des degrés. On a donc un circuit. En le retirant, les degrés résiduels restent équilibrés. S'il reste des arcs, la connexité du support assure qu'un arc libre rencontre un sommet du circuit. L'équilibre résiduel permet de partir de ce sommet pour former un circuit supplémentaire, puis de l'insérer par la Q20. La répétition de cette opération épuise les copies.

Si $s\ne s'$, ajouter une copie artificielle $s'\to s$, ce qui équilibre tous les sommets et préserve la connexité. Dans le circuit obtenu, commencer juste après cette copie et la supprimer. Le chemin ainsi obtenu va de $s$ à $s'$ et a exactement l'image prescrite. **Les conditions sont suffisantes.**

### Q23

#### Solution

Sur les entiers, chaque inégalité stricte de la deuxième série équivaut à relever le second membre de 1. Chaque égalité de la troisième série équivaut à deux inégalités opposées. Il suffit donc de former

$$\mathcal B=\begin{pmatrix} B_0\\ B_1\\ B_2\\ -B_2\end{pmatrix}$$

$$b=\begin{pmatrix} b_0\\ b_1+\mathbf 1\\ b_2\\ -b_2\end{pmatrix}$$

et de **répondre oui si et seulement si $\mathrm{SOL}^{+}(\mathcal B,b)$ renvoie un vecteur**. La construction coûte $O(N(1+\alpha))$ opérations scalaires pour $4N$ lignes et $\alpha$ colonnes. Si le solveur est réalisé par énumération, on choisit un entier $D\ge C$ et une borne entière $\beta\ge\max(2,\alpha)$ pour les valeurs absolues des coefficients et des seconds membres. Pour $L_0$ lignes et $m$ colonnes, il suffit d'essayer les vecteurs de $[0,\beta^{DL_0}-1]^m$, soit $\beta^{DL_0m}$ candidats à vérifier en $O(1+L_0(1+m))$ chacun. Ici on a $L_0=4N$ et $m=\alpha$.

### Q24

#### Solution

Poser $m=|A'|$ et attribuer à chaque arc de $A'$ un comptage $x_a=1+z_a$, avec $z_a\in\mathbb N$. Les arcs hors de $A'$ ont comptage nul. Comme $G'$ est connexe avec au moins un arc, ses sommets sont exactement ceux incidents à $A'$. Le support ainsi imposé est donc $G'$.

Former un système pour des extrémités confondues, et un pour chaque couple ordonné $(s,s')$ de sommets distincts de $S'$. Pour le premier système, imposer le bilan nul en tout sommet de $S'$. Pour les autres, imposer les bilans $-1$ en $s$, $1$ en $s'$ et $0$ ailleurs. Ajouter à chaque système $\mathcal B x\ge b$ et effectuer la substitution $x=\mathbf 1+z$, avec colonnes ordonnées suivant $\rho$. Dédoubler les égalités de bilan, puis appeler $\mathrm{SOL}^{+}$ comme en Q23.

D'après les Q21 et Q22, **le chemin voulu existe si et seulement si au moins un appel réussit**. Les bilans hors de $S'$ sont nuls automatiquement. Pour $q=|S'|$, on forme au plus $q^2$ systèmes de $\alpha+2q$ lignes et $m$ colonnes, chacun en $O(m(\alpha+q))$ opérations. Si $U$ majore 1 et les valeurs absolues de $\mathcal B$ et $b$, on peut utiliser $\beta=(m+1)U+1$ dans le coût d'énumération de la Q23.

## Partie IV — Problème de finitude

### Q25

#### Solution

La translation par $\Delta$ conserve toutes les différences consécutives, donc les transitions. Si $x_l\prec x_k$, la différence $(x_k+\Delta)-(x_l+\Delta)$ est toujours non négative et non nulle. **La promenade translatée est auto-couvrante.**

### Q26

#### Solution

Soient $L=\operatorname{taille}(T)$ et $U=\|T\|_{\max}$. Garder comme arcs les transitions étiquetées effectivement utilisées dans le pseudo-calcul témoin. Deux transitions distinctes entre les mêmes états gardent chacune leur étiquette. Ce support est connexe et rencontre tous les états de $S$, puisque le témoin les visite et possède au moins une transition. Notons $m$ le nombre d'arcs retenus et $u_e$ la mise à jour de l'arc $e$.

Choisir une coordonnée $i$ où $x_k$ est strictement supérieur à $x_0$. Pour les multiplicités $x_e=1+z_e$ avec $z_e\in\mathbb N$, imposer les bilans de la Q21 pour les extrémités $s_0,s_k$, et la condition suivante sur la somme des étiquettes.

$$\sum_e x_e u_e \succeq e_i$$

Le témoin fournit une solution. Après substitution et dédoublement des bilans, il y a $n+2|S|$ inégalités. Les valeurs absolues des coefficients et des seconds membres sont au plus $1+m\max(1,U)$. Pour $r$ entier positif, on a $|S|\le r^n$ et $m\le r^{2n}|T|$. La définition de $L$ donne $2^L\ge 1+|T|\max(1,U)$ pour $T$ non vide. Ainsi $\beta=r^{2n}2^L$ est une borne convenable, au moins égale à $m$.

Le résultat admis avant la Q23 fournit des multiplicités $x_e\le\beta^{C(n+2|S|)}$. La preuve eulérienne de la Q22 s'applique aux arcs étiquetés. Si les extrémités coïncident, le circuit peut partir de $s_0$, qui est incident au support. On obtient un pseudo-calcul qui part de $(s_0,x_0)$, se termine en $s_k$ et dont le déplacement domine $e_i$. Sa longueur en transitions est au plus $m\beta^{C(n+2|S|)}$. Pour conserver des bornes entières, fixons un entier $D\ge C$. On peut prendre

$$\boxed{\mathcal F(n,r,L)=(r^{2n}2^L)^{D(2r^{2n}+n+1)}}$$

En particulier $k'\le\mathcal F(n,r,L)$. Si $T$ est vide, aucun témoin à déplacement strict n'existe.

### Q27

#### Solution

Choisir $l<k$ avec $x_l\prec x_k$. Raccourcir le préfixe jusqu'à $x_l$ par la Q11. On garde sa projection finale et on utilise strictement moins de $r^{|I|}$ transitions.

Pour le suffixe, prendre pour états les projections sur $I$ des points de $x_l,\ldots,x_k$. Autoriser les transitions de $T$ compatibles avec ces projections. Le graphe est connexe et le suffixe satisfait les hypothèses de Q26. Tout pseudo-calcul obtenu en partant de $x_l$ suit dans ses coordonnées $I$ les états de contrôle, par récurrence sur les transitions. Il est donc $I$-$r$-admissible. La Q26 fournit un suffixe d'au plus $\mathcal F(n,r,L)$ transitions et à déplacement strictement positif pour l'ordre $\prec$.

Rejouer ce suffixe depuis le nouveau point de raccordement. La translation est nulle sur $I$ et conserve la croissance stricte (Q25). En comptant les configurations, la promenade obtenue a une longueur d'au plus **$r^{|I|}+\mathcal F(n,r,L)$**.

### Q28

#### Solution

Avec $I=\varnothing$, l'admissibilité est automatique. Si une promenade auto-couvrante existe, extraire un segment dont le déplacement est non négatif et non nul, puis le translater pour le faire partir de la configuration initiale. Appliquer la Q26 avec $r=1$, un unique état (la projection vide) et toutes les transitions de $T$ en boucle. Il en résulte un témoin d'au plus $\mathcal F(n,1,L)$ transitions. En l'absence de témoin la valeur par défaut est 0. Ainsi

$$\boxed{G(0)\le 1+\mathcal F(n,1,L)}$$

### Q29

#### Solution

Posons $h=g_{\subset}(I)$ et $p=\operatorname{pic}(T)$. Si $h=0$, aucun témoin ne peut exister, puisque $g(\varnothing)=0$. Si $p=0$, toute transition est non négative. Une transition non nulle suffit à réaliser la croissance en un pas depuis tout départ $I$-admissible. Ainsi $g(I)$ vaut 2 dans ce cas, et 0 si toutes les transitions sont nulles.

Supposons maintenant $p\ge 1$ et $h>0$. On a $h\ge 2$. Fixer $r=ph$. Une promenade auto-couvrante qui reste dans la boîte se raccourcit par la Q27. Sinon, noter $j$ l'indice de la première sortie. Raccourcir le préfixe jusqu'à $x_{j-1}$ par la Q11, puis remettre la transition de sortie. On atteint ainsi un point de même projection sur $I$ que $x_j$ en au plus $r^{|I|}$ transitions. Pour $j=0$, le préfixe est vide.

Soit $I'\subsetneq I$ l'ensemble des coordonnées encore inférieures à $r$. Une promenade $I'$-admissible et auto-couvrante existe depuis $x_j$. En effet, suivre la promenade initiale jusqu'à $x_k$ puis, pour un témoin $x_l\prec x_k$, rejouer le segment de $x_l$ à $x_k$ depuis $x_k$. Ce segment est translaté par un vecteur non négatif et son déplacement est strict pour $\prec$. Il assure l'auto-couverture même si $l<j$.

On peut donc choisir depuis $x_j$ un témoin pour $I'$ d'au plus $h$ configurations. Le rejouer depuis le nouveau point de sortie conserve l'admissibilité sur $I'$. Sur $I\setminus I'$, les compteurs partent d'au moins $r$ et perdent au plus $p(h-1)$, donc restent non négatifs. La croissance stricte est conservée dans toutes les coordonnées. Au total, il y a au plus $r^{|I|}+h$ configurations. Comme $\mathcal F(n,r,L)\ge r\ge h$, les deux cas donnent

$$\boxed{g(I)\le r^{|I|}+\mathcal F(n,r,L)}$$

### Q30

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

## Bilan

Un jeton d'état ramène les deux problèmes des SAVE à ceux des SAV. La couverture se décide en bornant la longueur d'un témoin grâce à la suppression des répétitions projetées. Pour la finitude, l'équivalence admise ramène la décision à la recherche d'une croissance stricte sur une même promenade. La compression des parcours à projection bornée s'appuie alors sur les bilans eulériens et sur la borne de solutions entières admise dans le sujet.
