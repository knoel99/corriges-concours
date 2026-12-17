# X-ENS MP — Informatique A 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment prouver qu'un programme peut dépasser toutes les bornes alors qu'on ne peut observer qu'un calcul fini ? Cette question mène de la lecture de deux petits automates à la construction d'un algorithme de décision. L'épreuve 10.04M est commune aux ENS de Paris, Lyon et Cachan en MP (groupe I). Elle comporte **30 questions en quatre heures**, sans calculatrice.

| Partie | Objectif | Outils principaux |
|---|---|---|
| I · Q1 à Q8 | Comprendre la multiplication faible et supprimer les états de contrôle | Invariants, dénombrement, codage |
| II · Q9 à Q18 | Atteindre ou dépasser un vecteur cible | Projection, récurrence, recherche bornée |
| III · Q19 à Q24 | Savoir quels effectifs de passages forment un chemin | Graphes orientés, bilans, inégalités entières |
| IV · Q25 à Q30 | Détecter une infinité de configurations accessibles | Translation, témoins courts, parcours en profondeur |

**Organisation des quatre heures.** On peut prévoir 50 minutes pour la première partie, 75 pour la deuxième, 45 pour la troisième et 60 pour la dernière, puis 10 minutes de relecture. Les questions Q1 à Q5, Q9 à Q13 et Q19 à Q21 donnent des points d'entrée indépendants. Si la borne de Q17 résiste, son résultat permet d'aborder Q18. La partie III est indépendante de la II et sert directement à Q26.

**Difficulté principale.** Une même opération, effacer un tronçon de calcul, peut préserver le but en partie II et le détruire en partie IV. À chaque transformation, préciser ce qu'elle conserve et sur quelles coordonnées. La comparaison de Q11 et Q27 donne un bon test de compréhension.

Le sujet autorise un pseudo-code précis et demande pour chaque algorithme une preuve de correction et un coût dans le pire cas. On écrit les vecteurs en ligne. On note $[n]$ l'ensemble des indices de 1 à $n$, et $m$ le nombre de transitions du système considéré. On compte à coût unitaire les opérations arithmétiques élémentaires, les comparaisons d'entiers et les accès aux cases.

## Partie I — Systèmes d'addition de vecteurs

Dans un système d'addition de vecteurs avec états (SAVE), un sommet indique où se trouve le programme et chaque compteur représente un entier naturel. On étudie d'abord les valeurs atteignables, puis on remplace la mémoire de l'état par des compteurs supplémentaires.

**Rappel de cours — invariant.** Pour prouver qu'une quantité est constante tout au long d'un calcul, on évalue sa valeur initiale, puis sa variation sur chaque type de pas. Une quantité linéaire de coefficients $w$ varie de $w\cdot u$ sous l'effet d'une mise à jour $u$. Un invariant donne une condition nécessaire. L'existence d'un calcul qui atteint chaque valeur annoncée demande un argument supplémentaire.

### Q1
> [!INDICATION]
> Séparer le contrôle des valeurs des compteurs de la vérification des arcs.

> [!INDICATION]
> Si deux configurations successives sont connues, quelle mise à jour pourrait les relier ?

#### Solution

Dans un pseudo-calcul, les compteurs peuvent être négatifs. Pour un calcul, un seul passage par une valeur interdite suffit à invalider le mot. Par exemple, les mises à jour $-1$ puis $+1$ depuis zéro rétablissent la valeur initiale, mais le premier pas échoue.

Soit $\mathcal S=(S,T,n)$ le SAVE fourni. Les couples donnés sont déjà des configurations, donc leurs états appartiennent à $S$. Pour chaque pas, il faut reconnaître la mise à jour et contrôler l'admissibilité des deux extrémités.

```text
Calcul((S,T,n), (s₀,x₀), …, (sₖ,xₖ))
    si k = 0 alors renvoyer vrai
    si une composante de x₀ est négative alors renvoyer faux
    pour j de 1 à k
        si une composante de xⱼ est négative alors renvoyer faux
        u ← xⱼ − xⱼ₋₁
        si (sⱼ₋₁,u,sⱼ) est absent de T alors renvoyer faux
    renvoyer vrai
```

Après l'itération $j$, les $j$ premiers pas ont été vérifiés exactement au sens de $\vdash_{\mathrm{adm}}$. Pour $k=0$, la condition du texte sur les pas est vide. Si l'on exige aussi l'admissibilité d'une configuration isolée, il suffit de supprimer la première ligne de test.

La recherche séquentielle d'un triplet coûte $O(nm)$. Le **temps total** est $O(1+kn(m+1))$.

> [!METHODE]
> Pour un test séquentiel, formuler ce que signifie arriver jusqu'au tour suivant. Ici, tout le préfixe déjà lu est un calcul. La vérification du dernier pas suffit pour étendre cette propriété.

### Q2
> [!INDICATION]
> Examiner la somme des deux compteurs centraux et les moments où le premier compteur change.

> [!INDICATION]
> Dessiner un aller-retour de $A$ à $A$ via $B$. Pendant la visite en $B$, quel compteur limite le nombre de tours de boucle ?

#### Solution

Dans $\mathcal S_{\mathrm{mult}}$, on lit les transitions suivantes.

| Transition | Trajet | Mise à jour |
|---|---|---|
| $t_1$ | $A\to A$ | $(0,-1,1,0)$ |
| $t_2$ | $A\to B$ | $(-1,0,0,0)$ |
| $t_3$ | $B\to A$ | $(0,0,0,0)$ |
| $t_4$ | $B\to B$ | $(0,1,-1,1)$ |

À partir de $(2,1,0,0)$ en $A$, la somme des compteurs 2 et 3 reste égale à 1. Après $i$ visites en $B$, le premier compteur vaut $2-i$. Chaque visite permet au plus un $t_4$, puisque ce pas consomme une unité du compteur 3. On obtient **les douze quadruplets** suivants, en regroupant les deux choix de $(b,c)$.

| $a$ | $(b,c)$ | $d$ |
|---|---|---|
| 2 | $(1,0)$ ou $(0,1)$ | 0 |
| 1 | $(1,0)$ ou $(0,1)$ | 0 ou 1 |
| 0 | $(1,0)$ ou $(0,1)$ | 0, 1 ou 2 |

En effet, pour $i=2-a$, le mot $(t_1t_2t_4t_3)^d(t_2t_3)^{i-d}$ réalise la ligne voulue avec $(b,c)=(1,0)$. Un dernier $t_1$ fournit l'autre choix.

**Vérification sur un cas.** Pour atteindre $(0,0,1,1)$, il faut deux entrées en $B$ et un seul tour de la boucle qui augmente le dernier compteur. Voici les retours successifs en $A$.

| Étape | Vecteur au retour en $A$ |
|---|---|
| Départ | $(2,1,0,0)$ |
| $t_1t_2t_4t_3$ | $(1,1,0,1)$ |
| $t_2t_3$ | $(0,1,0,1)$ |
| $t_1$ | $(0,0,1,1)$ |

> [!PIEGE]
> Le calcul peut s'arrêter dès que le programme revient en $A$, et même dès le départ. Imposer l'épuisement du premier compteur ferait perdre les deux premières lignes du tableau des solutions.

### Q3
> [!INDICATION]
> Pour une égalité d'ensembles, commencer par majorer ce que peut produire une visite en $B$.

> [!INDICATION]
> Pour l'autre inclusion, préparer en $A$ exactement la quantité que l'on veut rendre en $B$. Examiner les compteurs centraux au retour.

#### Solution

Depuis $(a,b,0,0)$, la somme des compteurs 2 et 3 vaut toujours $b$. Chaque entrée en $B$ consomme une unité du premier compteur. Il y a au plus $a$ entrées et chacune permet au plus $b$ applications de $t_4$. Ainsi $d\le ab$.

Réciproquement, pour tout entier $d$ entre 0 et $ab$, choisir $a$ entiers $h_j$ entre 0 et $b$ de somme $d$, en prenant à chaque fois le minimum de $b$ et du reste à distribuer. Le bloc

$$
t_1^{h_j}\,t_2\,t_4^{h_j}\,t_3
$$

part de $A$, y revient, restaure les compteurs 2 et 3, diminue le premier de 1 et ajoute $h_j$ au dernier. La concaténation est admissible et aboutit à $(0,b,0,d)$. Si $a=0$, le mot vide suffit. Si $b=0$, tous les $h_j$ sont nuls. **Les valeurs possibles sont exactement les entiers de 0 à $ab$.**

Pour $a=3$ et $b=4$, une production de 9 s'obtient par trois blocs de quantités 4, 4 et 1. Plus généralement, après $j$ blocs choisis par la règle du minimum, il reste à produire $\max(0,d-jb)$. Le reste s'annule au plus tard à la fin du dernier bloc. C'est ce qui permet de conclure pour chaque entier de l'intervalle.

> [!METHODE]
> Un calcul faible d'une fonction doit permettre toutes les sorties jusqu'au maximum annoncé. Construire un calcul qui réalise ce seul maximum laisse ouverte la possibilité de valeurs manquantes.

### Q4
> [!INDICATION]
> Isoler la portion du calcul qui précède la première visite en $A$.

> [!INDICATION]
> Numéroter les cinq compteurs. Après le changement d'état, sur quels indices reconnaît-on le système précédent ?

#### Solution

En $C$, la boucle $t_5$ ajoute $(-1,1,1,0,0)$. La transition $t_6$ mène de $C$ à $A$ sans modification. Après $h$ boucles, avec $0\le h\le a$, l'entrée en $A$ se fait avec

$$
(a-h,h,b+h,0,0).
$$

Le premier compteur est ensuite inchangé. Sur les quatre derniers, on retrouve Q3 avec les entrées $h$ et $b+h$. Pour ce choix de $h$, on atteint exactement les valeurs de 0 à $h(b+h)$. Ces intervalles sont emboîtés, et $h=a$ est permis. Donc

$$
\boxed{f(a,b)=a(a+b)}.
$$

Par exemple, pour $a=2$ et $b=3$, il y a trois choix de $h$. Ils donnent respectivement les intervalles entiers $[0,0]$, $[0,4]$ et $[0,10]$. Le premier compteur du système à cinq compteurs peut conserver une valeur inutilisée. Chaque entrée en $B$ diminue désormais le deuxième compteur d'une unité.

### Q5
> [!INDICATION]
> Reprendre les bornes de Q2 en autorisant un troisième et un quatrième compteurs initialement non nuls.

#### Solution

**Non, pour toute configuration initiale l'ensemble est fini.** Posons $M=b+c$. Les deux compteurs centraux gardent pour somme $M$. Chaque entrée en $B$ diminue le premier compteur d'une unité, donc il y a au plus $a$ visites. Le dernier compteur augmente d'au plus $M$ par visite. Les quadruplets de retour en $A$ appartiennent donc à l'ensemble fini

$$
[0,a]\times\{(M-h,h)\mid h\in[0,M]\}\times[d,d+aM].
$$

On peut préciser le dénombrement. Choisir le premier compteur, le troisième et le dernier détermine le deuxième par conservation de la somme. On obtient donc au plus $(a+1)(M+1)(aM+1)$ quadruplets. Il reste à savoir lesquels satisfont aussi les contraintes d'ordre des transitions.

### Q6
> [!INDICATION]
> Compter séparément les entrées en $B$ et les applications de la boucle en $B$. En déduire quelles coordonnées du résultat sont déjà fixées.

> [!INDICATION]
> Pour minimiser le troisième compteur à la fin, utiliser en priorité les unités qu'il contient déjà. Comment réaliser ensuite une valeur plus grande ?

#### Solution

**Choix de la représentation.** Un parcours du graphe fini des configurations conviendrait. Ici, on peut déterminer en plus l'intervalle exact des valeurs restantes pour chaque paire de compteurs fixés. Cela évite de mémoriser les configurations en $B$.

On considère $\mathcal S_{\mathrm{mult}}$, avec $M=b+c$. Fixons le nombre $i$ de visites en $B$ et le nombre total $e$ de pas $t_4$. D'après Q5, on peut borner $i$ par $a$. Pour chaque choix, $e$ est compris entre 0 et $iM$. Le compteur 3 a perdu $e$ unités et n'a pu gagner des unités que par $t_1$. Sa valeur finale $h$ appartient donc à $[\max(0,c-e),M]$.

Tout cet intervalle est réalisable. Répartissons $e$ en $i$ entiers naturels au plus égaux à $M$, comme en Q3. Pour produire une quantité $v$, notons $z$ la valeur du compteur 3 avant la visite. En $A$, portons ce compteur à $\max(z,v)$ par des pas $t_1$. Exécutons ensuite $t_2t_4^vt_3$. Il reste $\max(0,z-v)$ sur ce compteur. Après les $i$ visites il reste donc $\max(0,c-e)$. Des pas $t_1$ permettent d'atteindre tout $h$ voulu.

```text
Retours(a,b,c,d)
    M ← b + c
    R ← liste vide
    pour i de 0 à a
        pour e de 0 à i M
            pour h de max(0,c−e) à M
                ajouter en tête de R le quadruplet (a−i,M−h,h,d+e)
    renvoyer R
```

Chaque quadruplet détermine $i,e,h$, donc la liste représente **exactement l'ensemble demandé, sans doublon**. Pour $N=a+b+c+d$, le temps est $O((a+1)(aM+1)(M+1))$, donc $O((N+1)^4)$. Prenons $a=\lfloor N/2\rfloor$, $b=N-a$ et les deux derniers compteurs nuls. Pour la moitié supérieure des indices $i$, il y a $\Theta(N^2)$ choix de $e$. Chacun donne $\Theta(N)$ choix de $h$. Le **pire cas est en $\Theta(N^4)$**.

**Exemple.** Depuis $(2,1,3,0)$, prenons deux visites et cinq applications de $t_4$. Le stock central total vaut 4. Pour produire quatre unités pendant la première visite, on complète d'abord le troisième compteur de 3 à 4. Après restitution en $B$, il vaut zéro. On recommence avec une unité pendant la deuxième visite. Au retour, les quatre unités sont sur le deuxième compteur, et on peut en transférer de zéro à quatre vers le troisième.

> [!PIEGE]
> Avec zéro visite, le dernier compteur n'a pas changé, mais le troisième peut encore augmenter par des pas $t_1$. La boucle sur $h$ doit donc balayer tout l'intervalle autorisé, même pour $i=0$.

### Q7
> [!INDICATION]
> Scinder chaque boucle en un détour dont il est impossible de s'échapper.

> [!INDICATION]
> Pour l'infinitude, examiner aussi les calculs qui s'arrêtent au milieu du détour.

#### Solution

Pour chaque auto-transition $t$ de mise à jour $u$ en $s$, créer un état privé. En le notant $q_t$, remplacer la boucle par les deux transitions $s\xrightarrow{u}q_t$ puis $q_t\xrightarrow{0}s$.

Garder tous les autres arcs, l'état initial et l'état acceptant. Un pas de boucle admissible se développe en ces deux pas admissibles. Réciproquement, tout calcul entre anciens états se contracte en un calcul initial, car la seule sortie de $q_t$ ramène en $s$ sans modification. Cela préserve **(P1)**.

Toute configuration accessible en $q_t$ donne en un pas une configuration accessible de même vecteur en $s$. Comme il y a un nombre fini d'états privés, la finitude sur les anciens états équivaut à la finitude sur tous les états. Cela préserve **(P2)**.

Avec $\sigma=|S|$ et $b_0$ boucles, la construction coûte $O(\sigma+nm)$. On appelle ensuite l'algorithme restreint sur $\sigma+b_0$ états et $m+b_0$ transitions de même dimension.

> [!METHODE]
> Une réduction transforme toutes les instances en préservant la réponse dans les deux sens. Pour une question de finitude, vérifier aussi les configurations ajoutées par la transformation. Une infinité d'entre elles pourrait sinon apparaître sans équivalent dans le système de départ.

### Q8
> [!INDICATION]
> Réserver une coordonnée à chaque état. Chercher un codage qui garantisse qu'un seul état est actif.

> [!INDICATION]
> Pour tester l'état de départ d'un arc, utiliser l'interdiction de rendre un compteur négatif. Pourquoi Q7 est-elle utile ?

#### Solution

Après Q7, numérotons les $q$ états et associons à chacun le vecteur unité $e_s$ correspondant dans $\mathbb N^q$. Codons $(s,x)$ par $(x,e_s)$. À chaque transition $s\xrightarrow{u}t$ associons dans le SAV le vecteur

$$
(u,e_t-e_s).
$$

Le dernier bloc reste naturel de somme 1. Comme $s\ne t$, le retrait en $s$ exige que ce bloc soit $e_s$. Il devient alors $e_t$. Les $n$ premières composantes imposent exactement l'admissibilité de $x+u$. Par récurrence, **les configurations accessibles sont en bijection par le codage**.

Pour **(P1)**, demander à **(P1′)** la couverture de $(0_n,e_{s_{\mathrm{Acc}}})$ depuis la configuration codée. En effet, le dernier bloc ne peut dominer le vecteur unité demandé qu'en lui étant égal. Pour **(P2)**, appliquer **(P2′)** depuis cette même configuration initiale codée. Avec $m'$ transitions après Q7, le coût supplémentaire de construction est $O((m'+1)(n+q))$, avant l'appel en dimension $n+q$.

**Lecture du codage.** Pour deux états $A,B$, le passage du premier au second ajoute $(-1,1)$ au bloc de contrôle. Depuis $(1,0)$ il conduit à $(0,1)$. Depuis $(0,1)$ il rendrait la première coordonnée négative. La même addition vérifie donc la garde et modifie l'état.

> [!PIEGE]
> Une boucle en $A$ donnerait une mise à jour nulle du bloc de contrôle, autorisée même depuis $B$. C'est précisément le défaut que supprime Q7.

## Partie II — Atteignabilité d'un état acceptant

On cherche à couvrir $y$, donc à atteindre un vecteur qui le domine coordonnée par coordonnée. La difficulté vient des positions intermédiaires, qui doivent aussi être admissibles. La preuve va borner le nombre de pas à essayer, indépendamment des valeurs de départ.

**Rappel de cours — projection et ordre produit.** Sur $I$, on ne regarde que les coordonnées d'indices dans $I$. Une promenade $I$-admissible peut prendre des valeurs négatives ailleurs. Elle est $I$-couvrante si sa dernière projection domine $y_I$. Elle est $I$-$r$-admissible si toutes ses projections restent dans la boîte des valeurs naturelles strictement inférieures à $r$.

Un sous-chemin au sens du sujet s'obtient en supprimant des transitions en conservant l'ordre des autres. Les transitions conservées ne sont pas nécessairement consécutives.

On pose $p=\operatorname{pic}(T)$ et $Y=\max(y)$, avec $p=0$ si le système est vide. Une transition fait perdre au plus $p$ unités à chaque coordonnée. Un chemin de $k$ transitions induit une promenade de $k+1$ configurations. On compte les longueurs de $M$, $f$ et $F$ en configurations.

### Q9
> [!INDICATION]
> Chercher des transitions pour lesquelles un pas ne fait progresser qu'une seule coordonnée et d'une quantité limitée.

#### Solution

Soit $h\ge1$ entier. Prenons $T=\{e_1,\ldots,e_n\}$, $x=0_n$ et $y=(h,\ldots,h)$. Chaque pas augmente la somme des composantes de 1. Toute solution a une somme au moins égale à $nh$. En appliquant chaque $e_i$ exactement $h$ fois, on atteint $y$. La **longueur minimale d'une promenade solution** est donc

$$
\boxed{nh+1}.
$$

Elle dépasse bien $n\max(y)$.

> [!METHODE]
> Pour obtenir une borne inférieure sur le nombre de pas, choisir une quantité dont on connaît la variation maximale en un pas et l'écart minimal à combler. La somme fonctionne ici parce que chaque transition n'améliore qu'un compteur.

### Q10
> [!INDICATION]
> Comparer deux différences successives avant et après une translation.

> [!INDICATION]
> Pour supprimer un tronçon, repérer le premier point du suffixe qui doit se confondre avec la fin du préfixe.

#### Solution

**1.** La translation par $\Delta$ conserve les différences successives, donc les transitions. Sur $I$, elle ne diminue aucune composante. Elle préserve ainsi la non-négativité à chaque rang et la domination de $y_I$ au dernier rang.

**2.** Prenons $\Delta=x_\alpha-x_\beta$. Sa restriction à $I$ est nulle et $x_\beta+\Delta=x_\alpha$. Le suffixe translaté se raccorde donc au préfixe au point $x_\alpha$, même si $\alpha=0$. Sur $I$, toutes les valeurs conservées sont inchangées, y compris la dernière. **On peut supprimer les pas de rangs $\alpha+1$ à $\beta$** sans perdre ni l'admissibilité ni la couverture sur $I$.

**Exemple de raccordement.** Sur la seule première coordonnée, les vecteurs $(2,7)$ et $(2,3)$ ont la même projection. Si l'on supprime le tronçon qui va du premier au second, le pas qui menait ensuite à $(3,1)$ part désormais de $(2,7)$ et mène à $(3,5)$. Toutes les positions du suffixe ont subi la translation $(0,4)$. La projection utile est inchangée.

> [!PIEGE]
> Recoller la liste des vecteurs sans la translater pourrait introduire une différence qui n'appartient pas à $T$. Ce sont les transitions du suffixe que l'on conserve.

### Q11
> [!INDICATION]
> Dénombrer les projections autorisées. Que peut-on faire dès qu'une même projection est vue deux fois ?

> [!INDICATION]
> Après tous les effacements, passer du nombre de configurations au nombre de transitions.

#### Solution

Pour un seuil entier $r>0$, il existe $r^{|I|}$ projections possibles dans la boîte $[0,r-1]^I$. Tant qu'une projection se répète, effaçons le tronçon correspondant par Q10. Le raccordement de Q10 ne requiert aucune hypothèse de couverture. Chaque suppression diminue la longueur et conserve les projections restantes, donc la contrainte de boîte et la projection finale. Le chemin obtenu est une sous-suite de $c$.

Il reste au plus $r^{|I|}$ configurations, d'où

$$
\boxed{|c'|<r^{|I|}}.
$$

L'égalité des projections finales conserve toute couverture sur $I$. Si $I$ est vide, le chemin vide convient.

Si $r$ désigne un réel quelconque, il faut remplacer $r$ par $\lceil r\rceil$ dans le dénombrement. Pour $r=6/5$ en dimension 2, le chemin $e_1e_2$ depuis zéro reste dans la boîte sur les deux coordonnées. Conserver la fin $(1,1)$ exige deux pas, alors que $r^2<2$.

> [!METHODE]
> C'est le principe des tiroirs appliqué à un chemin. S'il y a davantage de positions que de projections possibles, un effacement est possible. La quantité qui décroît strictement est le nombre de pas, même si les coordonnées que l'on ne surveille pas peuvent augmenter.

### Q12
> [!INDICATION]
> Faire porter la récurrence sur le budget restant. Traiter séparément la possibilité de s'arrêter maintenant.

> [!INDICATION]
> Ne prolonger un chemin que si la configuration suivante est admissible. Quel ordre donner au test de réussite et au test du budget ?

#### Solution

La fonction suivante retourne un témoin ou la valeur `faux`. Le test demandé consiste à vérifier que `Chercher(x,k)` a rendu un témoin.

```text
Chercher(z,h)
    si z domine y composante par composante alors renvoyer z
    si h = 0 alors renvoyer faux
    pour u dans T
        w ← z + u
        si toutes les composantes de w sont positives ou nulles
            réponse ← Chercher(w,h−1)
            si réponse ≠ faux alors renvoyer réponse
    renvoyer faux
```

Pour un budget nul, seule la configuration courante est possible. Pour un budget positif, tout chemin non vide commence par l'un des pas admissibles examinés, puis dispose d'au plus $h-1$ pas. La récurrence sur $h$ prouve **la terminaison et l'exactitude du test**.

En sommant sur les profondeurs $j$ de 0 à $k$, posons

$$
W_m(k)=\sum_j m^j.
$$

On teste au plus $m^j$ prolongements de longueur $j$, rejets compris. Le temps est **$O(nW_m(k))$**, avec $W_0(k)=1$ et $W_1(k)=k+1$.

Pour $T=\{(1,-1),(-1,2)\}$, $x=(0,1)$ et $y=(0,2)$, le premier pas admissible est forcé. Il donne $(1,0)$, puis le second donne $(0,2)$. Avec un budget de deux pas, le dernier appel reçoit zéro et doit reconnaître le succès.

> [!PIEGE]
> Une suite de mises à jour dont la somme convient peut passer par des valeurs négatives. Dans cet exemple, l'ordre inverse des deux pas donne le même résultat final, mais passe par $(-1,3)$. Tester uniquement l'extrémité ferait accepter cet ordre interdit.

### Q13
> [!INDICATION]
> Relire ce que mesure $M$ et dans quel cas la convention de valeur nulle s'applique.

#### Solution

**Rappel de cours — minimum et maximum.** Pour un départ fixé, $M(I,x)$ est la longueur de la plus courte promenade admissible et couvrante sur $I$. Par convention il vaut zéro en cas d'impossibilité. Ensuite $f(I)$ prend le maximum sur les départs entiers, puis $F(j)$ le maximum pour au plus $j$ coordonnées surveillées.

Sur l'ensemble vide, toute configuration satisfait les deux conditions. Le chemin vide donne une promenade d'une configuration, la plus courte possible. Ainsi $M(\varnothing,x)=1$ pour tout $x$ et

$$
\boxed{F(0)=1}.
$$

> [!PIEGE]
> Un chemin vide décrit un calcul possible qui ne fait aucun pas. La valeur zéro de $M$ code l'absence de tout calcul satisfaisant les contraintes.

### Q14
> [!INDICATION]
> Distinguer les deux facteurs du produit nul. Pour le pic, relire la définition qui ne retient que la partie négative des mises à jour.

> [!INDICATION]
> Pour chaque déficit, se demander si une transition qui le corrige peut défaire le travail effectué sur une autre coordonnée.

#### Solution

Si $Y=0$, $x$ couvre déjà la cible. Sinon, $p=0$ et toutes les transitions sont positives ou nulles composante par composante.

```text
CasSimple(T,x,y)
    si y est nul alors renvoyer vrai
    pour i de 1 à n
        si x(i) < y(i) et aucun u de T ne vérifie u(i) > 0
            renvoyer faux
    renvoyer vrai
```

Une coordonnée déficitaire sans transition qui l'augmente ne peut être couverte. Inversement, pour chaque déficit initial, répéter une transition favorable autant de fois que le déficit. Chaque répétition apporte au moins une unité sans rien retirer aux autres compteurs. Le test est donc exact et coûte **$O(n(m+1))$**.

Pour toute partie $I$, un départ négatif sur $I$ donne $M(I,x)=0$. Pour les autres départs ayant une solution, on peut se limiter aux déficits sur $I$. En majorant par la somme sur les $n$ coordonnées et en comptant la configuration initiale, on obtient

$$
\boxed{F(n)\le 1+\sum_i y(i)}.
$$

Si $Y=0$, on a précisément $F(n)=1$.

**Pourquoi le majorant est uniforme.** Le maximum définissant $f(I)$ porte aussi sur des départs entiers arbitrairement grands en valeur absolue. Un départ négatif sur une coordonnée surveillée est d'emblée interdit, et un grand départ positif réduit le déficit. Dans le seul cas où une solution doit être construite, le travail sur un indice $i$ ne réclame donc jamais plus de $y(i)$ pas.

### Q15
> [!INDICATION]
> Découper le calcul au rang $\ell$. Avant la sortie, raisonner sur les répétitions de projections. Après la sortie, isoler les coordonnées pour lesquelles il faut encore contrôler les valeurs.

> [!INDICATION]
> Pour gagner un pas dans le préfixe, chercher une projection de la boîte qui permettrait de s'arrêter immédiatement si elle était présente.

> [!INDICATION]
> Sur les coordonnées sorties de la boîte, comparer la perte maximale pendant le suffixe raccourci à la réserve initiale.

#### Solution

La propriété $(\star)$ sur un ensemble d'indices demande de pouvoir extraire du mot donné, sans changer l'ordre de ses lettres, un témoin en au plus $f(I)-1$ pas pour cet ensemble $I$. Dans cette question, on la connaît sur $I'$ seulement. Il faut donc répartir les contraintes entre le préfixe et le suffixe.

De Q15 à Q17, on suppose $pY\ge1$. Notons $d=|I|$, $h=f(I')$ et $r=ph+Y$. On a $h\ge1$ en prenant pour départ $y$. Comme $p\ge1$, la projection $y_I$ appartient à la boîte $[0,r-1]^I$.

Si un préfixe s'arrêtant avant $\ell$ couvre déjà $I$, Q11 le réduit à au plus $r^d-1$ pas, ce qui suffit. Sinon, **la projection $y_I$ manque avant la sortie**. Après suppression des répétitions sur $x_0,\ldots,x_{\ell-1}$, il reste au plus $r^d-1$ configurations. En gardant le pas de sortie, on atteint en au plus $r^d-1$ pas un vecteur de même projection sur $I$ que $x_\ell$. Pour $\ell=0$, ce préfixe est vide.

Le suffixe issu de $x_\ell$ est admissible et couvrant sur $I'$. Par $(\star)$, on en extrait au plus $h-1$ pas. On les rejoue au nouveau point de sortie, identique sur $I$. Sur chaque coordonnée de $I\setminus I'$, la valeur reste à tout instant au moins égale à

$$
r-p(h-1)=Y+p.
$$

Ces coordonnées restent donc admissibles et couvrent leur cible à la fin. Les deux extractions respectent l'ordre des pas de $c$. Au total,

$$
\boxed{|c'|\le r^d+f(I')-2}.
$$

**Vérification du décompte.** Une fois les projections répétées effacées, s'il reste $b$ configurations avant la sortie, il faut $b-1$ pas pour les parcourir et un pas pour sortir. On compte donc $b$ pas jusqu'à la sortie incluse. Le fait que la projection cible soit absente économise exactement la place dont on a besoin.

> [!PIEGE]
> Appliquer uniquement Q11 au préfixe, puis ajouter le pas de sortie, donne un pas de trop. Le cas d'une couverture anticipée est ce qui permet d'exclure la projection cible du dénombrement restant.

### Q16
> [!INDICATION]
> La partie stricte sur laquelle on travaillera n'est connue qu'au moment de la sortie. Comment choisir un seuil valable avant de connaître cette partie ?

> [!INDICATION]
> Distinguer trois situations selon que la sortie ne se produit jamais, se produit au dernier rang ou laisse un suffixe non vide.

#### Solution

Supposons $I$ non vide. Notons $H=f_{\subset}(I)$ le maximum de $f$ sur ses parties strictes. Posons $R=pH+Y$ et $d=|I|$. Si la promenade reste dans la boîte de seuil $R$, Q11 donne au plus $R^d-1$ pas.

Sinon, soit $\ell$ le premier rang de sortie. Notons $J$ l'ensemble des indices de $I$ pour lesquels $x_\ell(i)<R$. C'est une partie stricte de $I$. Le raisonnement de Q15 avec le seuil uniforme $R$ permet de conclure avant la sortie ou de la conserver en au plus $R^d-1$ pas. Pour le suffixe, $(\star)$ sur $J$ fournit au plus $f(J)-1$ pas, donc au plus $H-1$. Le seuil $R$ suffit puisque les grandes coordonnées perdent au plus $p(H-1)$. Si la sortie est finale, il suffit de garder le suffixe vide.

On obtient dans tous les cas un sous-chemin admissible et couvrant sur $I$, avec

$$
\boxed{|c'|<\bigl(pf_{\subset}(I)+Y\bigr)^{|I|}+f_{\subset}(I)-1}.
$$

La promenade correspondante a une longueur au plus égale au membre de droite. Pour $I=\varnothing$, le chemin vide convient directement, sans définir de maximum sur une famille vide.

**Pourquoi revenir à la preuve de Q15 ?** Dans Q15, le seuil était ajusté à une partie $I'$ déjà connue. Ici, $J$ est défini par la sortie au seuil commun $R$. Ainsi $R$ peut dépasser le seuil calculé avec $f(J)$. Le préfixe peut avoir franchi ce seuil inférieur bien avant $\ell$. Le dénombrement se fait donc dès le départ avec $R$, et la majoration de la perte sur le suffixe reste valable.

### Q17
> [!INDICATION]
> Pour majorer un minimum, a-t-on besoin que le témoin court provienne du mot initial par effacement ?

> [!INDICATION]
> Après la première sortie, utiliser l'ancien suffixe pour prouver une existence et la récurrence pour choisir un nouveau suffixe.

> [!INDICATION]
> Chercher ensuite une constante qui permette de majorer la récurrence par une seule puissance à chaque rang.

#### Solution

Raisonnons par récurrence sur le nombre de coordonnées. Supposons $D=F(j-1)$ fini, avec $1\le j\le n$, et fixons $I$ de cardinal $j$. Posons $R=pD+Y$.

S'il existe une promenade admissible et couvrante sur $I$, considérons-en une. Sans sortie de la boîte, Q11 donne au plus $R^j$ configurations. Sinon, raccourcissons le préfixe avant la première sortie par Q11, puis conservons le pas de sortie. Il faut au plus $R^j$ pas, et la projection de sortie sur $I$ est conservée. Si le départ est déjà hors de la boîte, on garde le préfixe vide.

Sur les coordonnées $J$ de $I$ encore sous le seuil, le suffixe initial certifie l'existence d'une solution. **Choisissons une promenade minimale sur $J$**, qui peut utiliser de nouvelles transitions. Elle coûte au plus $D$ configurations car $J$ est strictement inclus dans $I$. Après translation au nouveau départ, les autres coordonnées de $I$ restent au moins à $R-p(D-1)$, donc couvrent leur cible. On n'a utilisé aucune hypothèse $(\star)$.

Ce majorant uniforme sur les minima entiers garantit l'existence de leur maximum. Il vaut aussi pour les parties de taille inférieure. Ainsi

$$
F(j)\le (pD+Y)^j+D.
$$

Posons $B=(p+2)Y$. Comme $D\ge1$, on peut absorber le terme $D$ en ajoutant $D$ à la base de la puissance, par le binôme. Or $pD+Y+D\le BD$. On obtient $F(j)\le (BD)^j$.

Par Q13, $F(0)\le B$. Si $F(j-1)\le B^{j!}$, l'exposant suivant est au plus $j(1+j!)$. Il ne dépasse pas $(j+1)!$ puisque $j\le j!$. Finalement,

$$
\boxed{F(n)\le \bigl((p+2)Y\bigr)^{(n+1)!}}.
$$

**Pourquoi $(\star)$ mérite une attention particulière.** Prenons $T=\{-1,1,2\}$ et la cible 2. Depuis 0 ou 1, le pas de valeur 2 suffit. Dès 2, on peut s'arrêter immédiatement. Les départs négatifs sont interdits. On a donc $f(\{1\})=2$. Pourtant la promenade qui part de 0 et utilise deux pas de valeur 1 ne contient aucun sous-chemin d'au plus un pas couvrant la cible. Le chemin optimal peut faire appel à une transition absente du mot initial.

**Détail sur l'exposant.** À l'étape $j$, la prise de puissance multiplie l'exposant précédent augmenté de 1 par $j$. La différence entre $(j+1)!$ et $j(1+j!)$ vaut $j!-j$. Elle est positive ou nulle dès $j=1$, d'où la place disponible pour itérer la majoration.

> [!METHODE]
> Distinguer deux objectifs de preuve. Pour extraire un sous-chemin, il faut respecter les transitions disponibles et leur ordre. Pour borner la longueur du meilleur témoin, toute construction admissible à partir du même départ convient.

### Q18
> [!INDICATION]
> Reprendre la recherche bornée en conservant le vecteur qui déclenche le succès.

> [!INDICATION]
> Vérifier le domaine de la majoration de Q17 et l'unité du budget de Q12.

#### Solution

On reprend la fonction de Q12, qui conserve le vecteur trouvé.

```text
Couverture(T,x,y)
    calculer p et Y
    si Y = 0 alors renvoyer x
    si p = 0
        z ← x
        pour i de 1 à n
            si z(i) < y(i)
                chercher u dans T tel que u(i) > 0
                si la recherche échoue alors renvoyer faux
                z ← z + (y(i) − z(i)) u
        renvoyer z
    K ← ((p+2) Y)^((n+1)!) − 1
    renvoyer Chercher(x,K)
```

Quand $p=0$, la mise à jour groupée représente des répétitions admissibles et le raisonnement de Q14 s'applique. Sinon, après le test de $Y$, Q17 garantit que toute instance positive possède un témoin en au plus $K$ **transitions**. Q12 trouve donc une solution si et seulement s'il en existe une.

Le calcul de $p,Y$ coûte $O(n(m+1))$. Le cas sans perte demande en plus $O(nm+n^2)$ opérations. Dans le cas général, le **temps de recherche est $O(nW_m(K))$**, qui absorbe le calcul de la borne par multiplications successives puisque $m\ge1$.

Pour $m\ge2$, la somme géométrique $W_m(K)$ est au plus $2m^K$. Même avec un nombre modeste de transitions, la profondeur garantie peut donc rendre cette recherche très coûteuse. L'intérêt de la borne est de donner une date d'arrêt certaine aussi pour les instances négatives.

> [!PIEGE]
> Dans le cas sans perte, ajouter une unique fois un vecteur favorable peut laisser un déficit. Le coefficient utilisé dans le pseudo-code garantit assez de répétitions, même si l'augmentation par pas n'est que d'une unité.

## Partie III — Chemins

On passe des chemins aux nombres de passages, puis on cherche à faire le trajet inverse. La réponse permet de traiter une contrainte de chemin en résolvant un système d'inéquations.

**Rappel de cours — graphe orienté.** Les degrés entrants et sortants comptent ici les passages avec multiplicité. Une boucle contribue une fois à chacun. Deux sommets appartiennent à la même composante connexe s'ils peuvent être reliés en oubliant l'orientation. Cette notion diffère de la forte connexité, qui exige un trajet orienté dans chaque sens.

L'image $\mathcal I_c$ compte les passages de $c$ sur chaque arc. Le support d'une fonction de comptage est formé des arcs de multiplicité non nulle et de leurs sommets incidents. La connexité se teste en oubliant l'orientation.

### Q19
> [!INDICATION]
> Chercher un graphe très petit dans lequel les lettres d'un mot de chemin doivent alterner.

> [!INDICATION]
> Comparer les effectifs des deux lettres puis faire varier le point de départ d'un circuit.

#### Solution

Prenons **deux sommets $u,v$ et les deux arcs opposés**. Notons $a$ l'arc de $u$ vers $v$. L'arc $b$ revient de $v$ à $u$. Écrivons les images dans l'ordre $(a,b)$. Dans tout chemin non vide, les lettres alternent, donc leurs effectifs diffèrent d'au plus 1.

1. Les chemins $a$ et $aba$ ont pour images $(1,0)$ et $(2,1)$. La somme $(3,1)$ est impossible.
2. Ni $(2,0)$ ni $(0,2)$ n'est réalisable, alors que leur somme $(2,2)$ est l'image de $abab$.
3. Les chemins distincts $ab$ et $ba$ ont la même image $(1,1)$.

> [!METHODE]
> Une fonction de comptage oublie l'ordre des arcs. Avant d'additionner deux images, se demander si les deux parcours peuvent être raccordés. Dans le deuxième exemple, l'alternance devient possible une fois les deux collections d'arcs réunies.

### Q20
> [!INDICATION]
> À quel endroit du premier chemin peut-on insérer un circuit sans changer les extrémités ?

> [!INDICATION]
> Le deuxième chemin est fermé. Chercher comment changer son point de départ en conservant toutes ses occurrences d'arcs.

#### Solution

Soit $v$ un sommet commun. Écrivons $c_1=ab$ en coupant en $v$, puis $c_2=de$ en coupant aussi en $v$. Comme $c_2$ est fermé, $ed$ est un chemin fermé de $v$ à $v$. Ainsi

$$
\boxed{c=aedb}
$$

a les mêmes extrémités que $c_1$. Chaque occurrence d'arc des deux chemins est utilisée une fois, d'où $\mathcal I_c=\mathcal I_{c_1}+\mathcal I_{c_2}$. Les morceaux vides sont autorisés.

Dans la décomposition $c_2=de$, le morceau $d$ va du départ initial vers $v$, puis $e$ ramène au départ initial. En lisant $e$ avant $d$, on suit chaque arc dans son sens d'origine. On a seulement choisi d'ouvrir le circuit en un autre sommet.

### Q21
> [!INDICATION]
> Pour la connexité, suivre l'ordre des occurrences des sommets. Pour les bilans, regarder une visite intérieure au chemin.

> [!INDICATION]
> Écrire la contribution du pas de $v_{i-1}$ à $v_i$ au bilan d'un sommet fixé.

#### Solution

**(I)** Deux sommets quelconques du support apparaissent sur le chemin. En suivant le tronçon entre leurs occurrences, éventuellement en sens inverse, on les relie dans le support non orienté. Pour le chemin vide, la condition est vide.

Pour un sommet $t$, notons $D_t(\mathcal I)$ la somme des multiplicités des arcs entrants moins celle des arcs sortants. Notons $\delta_{t,v}$ le symbole de Kronecker, égal à 1 si $t=v$ et à 0 sinon. Chaque pas contribue à l'arrivée et au départ avec des signes opposés. Par télescopage,

$$
D_t(\mathcal I_c)=\delta_{t,s'}-\delta_{t,s}.
$$

**(II)** Si $s=s'$, tous les bilans sont nuls.

**(III)** Si $s\ne s'$, le bilan vaut $-1$ en $s$, $+1$ en $s'$ et zéro ailleurs.

Si les sommets sont $v_0,\ldots,v_k$, la somme des contributions des pas de 1 à $k$ s'écrit

$$
D_t(\mathcal I_c)=\sum_i\bigl(\delta_{t,v_i}-\delta_{t,v_{i-1}}\bigr).
$$

Chaque terme intérieur apparaît une fois avec chaque signe. Sur le chemin $u,v,u,v$, on compte en $u$ une entrée et deux sorties. Le signe du bilan au départ est ainsi fixé, même si l'on repasse par ce sommet.

> [!PIEGE]
> Garder la convention « entrées moins sorties » dans toute la suite. La renverser uniquement dans les équations donnerait les extrémités dans l'ordre inverse.

### Q22
> [!INDICATION]
> Remplacer les multiplicités demandées par des copies d'arcs que l'on pourra barrer une à une.

> [!INDICATION]
> Partir du sommet convenable et avancer jusqu'à épuisement des possibilités locales. Étudier le bilan restant au point de blocage.

> [!INDICATION]
> S'il reste des arcs, chercher où utiliser la connexité puis Q20.

#### Solution

La nécessité résulte de Q21. Pour la réciproque, si $\mathcal I$ est nulle, le chemin vide en un sommet de $S$ convient. Si $S$ est vide, ni un chemin ni le couple exigé n'existent.

Sinon, remplaçons chaque arc par $\mathcal I(a)$ copies distinctes. Si les bilans sont nuls, choisissons pour départ et arrivée un même sommet du support. Sinon les bilans imposent $s$ et $s'$.

Partons de $s$ et prenons des copies sortantes inutilisées jusqu'au blocage en $v$. Par Q21, le bilan des copies restantes en $v$ vaut $\delta_{v,s'}-1$. Si $v\ne s'$, il reste donc plus de sorties que d'entrées en $v$, contradiction. Le blocage a lieu en $s'$ et les copies restantes sont équilibrées.

S'il reste des copies, la connexité du support initial fournit un sommet du chemin déjà construit incident à une copie restante. L'équilibre lui assure une sortie. En repartant de ce sommet avec les seules copies restantes, le même raisonnement fournit un circuit non vide. On l'insère par Q20. Chaque insertion consomme au moins une copie, donc on finit par les utiliser toutes. En oubliant leurs numéros, **on obtient un chemin d'image $\mathcal I$**.

Si $L_c$ désigne la somme des multiplicités, une réalisation avec listes de sorties et relecture du chemin à chaque insertion coûte $O(|S|+|A|+(L_c+1)^2)$ opérations.

**Exemple d'insertion.** Considérons les arcs $u\to v$ et $v\to w$. Ajoutons les deux arcs $v\to z$ et $z\to v$, tous les arcs ayant multiplicité 1. Un premier essai peut suivre $u,v,w$ et se bloquer. Les deux arcs restants forment le circuit $v,z,v$. Son insertion en $v$ donne $u,v,z,v,w$. Il n'a fallu annuler aucun des passages du premier essai.

> [!PIEGE]
> Les bilans seuls seraient satisfaits par deux circuits disjoints. La connexité garantit que, tant qu'il reste des arcs, une composante encore inutilisée touche le trajet déjà construit. Pour une image nulle, aucun sommet n'est incident au support et le chemin vide demande un traitement séparé.

### Q23
> [!INDICATION]
> Ramener toutes les lignes au seul sens d'inégalité accepté par la procédure.

> [!INDICATION]
> Utiliser le fait que les valeurs prises sont entières. Combien d'inégalités faut-il pour garantir une égalité ?

#### Solution

On interprète les inégalités matricielles ligne par ligne. Pour des entiers, une inégalité stricte équivaut à une inégalité large avec second membre augmenté de 1. Une égalité équivaut aux deux inégalités opposées. Construisons

$$
\mathcal B=\begin{pmatrix}
\mathcal B_0\\
\mathcal B_1\\
\mathcal B_2\\
-\mathcal B_2
\end{pmatrix}
$$

et

$$
b=\begin{pmatrix}
b_0\\
b_1+\mathbf 1\\
b_2\\
-b_2
\end{pmatrix}.
$$

**Renvoyer vrai si et seulement si $\mathrm{SOL}^{+}(\mathcal B,b)$ fournit un vecteur.** Les transformations sont réversibles sur $\mathbb N^\alpha$. Si le signe strict désigne l'ordre produit avec au moins une composante strictement supérieure, on essaie de renforcer une seule ligne de $\mathcal B_1$ à la fois, en gardant les autres larges, et on prend la disjonction des $N$ réponses.

Pour chiffrer les appels, on majore la constante admise $C$ par un entier, toujours noté $C$. Pour $h$ lignes et $a$ inconnues, choisir $\beta$ au moins égal à 2, à $a$ et aux modules des coefficients et seconds membres. Un coût possible pour $\mathrm{SOL}^{+}$, par énumération de la boîte garantie dans le sujet, est

$$
\mathcal C(h,a,\beta)=O\bigl((h+1)(a+1)\beta^{Cha}\bigr).
$$

En effet il y a au plus $\beta^{Cha}$ vecteurs à tester et chaque test évalue $h$ produits scalaires. Ici la construction coûte $O(N(\alpha+1))$, suivie d'un appel de coût $\mathcal C(4N,\alpha,\beta)$ pour la lecture ligne par ligne.

**Rappel de cours — intégralité.** Sur les réels, une quantité peut être strictement supérieure à 3 sans atteindre 4. Sur les entiers, ces deux seuils décrivent la même exigence si le premier est strict et le second large. La translation de la borne fonctionne aussi pour une ligne à coefficients négatifs, puisque sa valeur reste entière.

Pour comprendre le coût, chaque inconnue dispose d'au plus $\beta^{Ch}$ valeurs dans la boîte. Les choix sont indépendants avant le test des contraintes. C'est la raison de la multiplication des exposants par le nombre d'inconnues.

### Q24
> [!INDICATION]
> Fixer provisoirement les deux extrémités et associer une inconnue à chaque arc autorisé.

> [!INDICATION]
> Quelles contraintes assurent que le support obtenu est exactement le sous-graphe prescrit ?

#### Solution

Posons $q=|S'|$ et $a=|A'|$. On indexe les inconnues par les arcs de $A'$ selon $\rho$. Les arcs hors de $A'$ ont multiplicité nulle. Le graphe $G'$ étant connexe avec au moins un arc, tout sommet de $S'$ est incident à un arc de $A'$.

```text
CheminContraint(G′, B, b)
    pour chaque couple (s,s′) de S′ × S′
        imposer Bx ≥ b
        imposer x(e) ≥ 1 pour chaque arc e de A′
        pour chaque sommet t de S′
            imposer Dₜ(x) = indicatrice(t = s′) − indicatrice(t = s)
        remplacer chaque égalité par deux inégalités
        si SOL⁺ sur ce système fournit un vecteur alors renvoyer vrai
    renvoyer faux
```

On forme un nouveau système à chaque couple. Un chemin convenable fournit une solution pour ses extrémités par Q21. Réciproquement, une solution a **exactement le support $G'$** par la positivité imposée. La connexité et les bilans permettent d'appliquer Q22, et l'image obtenue vérifie la contrainte initiale.

Chaque système a $h=\alpha+a+2q$ lignes. Avec un même $\beta$ majorant 2, $a$ et les modules des données, le coût des $q^2$ essais est

$$
O\bigl(q^2(ha+\mathcal C(h,a,\beta))\bigr).
$$

**Vérification de la construction.** Une colonne de la matrice des bilans porte $-1$ à l'origine et $+1$ à l'extrémité. Pour une boucle, ces contributions s'annulent sur la même ligne. Sa multiplicité intervient encore dans les contraintes de positivité et dans celles de $\mathcal B$.

> [!PIEGE]
> Autoriser une multiplicité nulle sur un arc de $A'$ pourrait faire disparaître un arc indispensable à la connexité. La borne inférieure sur chaque inconnue permet de réutiliser la connexité donnée, sans devoir la traduire en inégalités.

## Partie IV — Problème de finitude

Un calcul qui atteint une configuration strictement supérieure à l'une de ses positions antérieures contient une suite de transitions réutilisable. Il reste à borner la longueur nécessaire pour la trouver.

**Rappel de cours — croissance stricte pour l'ordre produit.** Écrire $u\prec v$ signifie que $v$ domine $u$ et qu'au moins une coordonnée augmente. Par exemple $(1,3)\prec(1,4)$, tandis que $(1,3)$ et $(2,2)$ sont incomparables. L'égalité de deux configurations peut correspondre à une boucle sans croissance.

On note $L=\operatorname{taille}(T)$, avec $L=0$ pour le système vide. L'auto-couverture exige qu'un terme antérieur soit dominé par le dernier, avec au moins une inégalité stricte. Elle porte sur **toutes** les coordonnées, même lorsque l'admissibilité ne porte que sur $I$. Les longueurs de $N$, $g$ et $G$ comptent les configurations.

### Q25
> [!INDICATION]
> Écrire l'auto-couverture à l'aide d'une différence de deux termes. Quel est l'effet d'une translation sur cette différence ?

#### Solution

Soit $\ell<k$ tel que $x_\ell\prec x_k$. La translation conserve les différences successives et le gain final

$$
(x_k+\Delta)-(x_\ell+\Delta)=x_k-x_\ell.
$$

Ce gain est positif ou nul composante par composante et non nul. **La même paire d'indices atteste l'auto-couverture** pour tout $\Delta\in\mathbb Z^n$.

> [!PIEGE]
> Cette propriété concerne l'ordre entre deux positions de la même promenade. Une translation peut conserver cette comparaison et rendre certaines positions négatives. L'admissibilité se vérifie à part.

### Q26
> [!INDICATION]
> Séparer les états, qui enregistrent les coordonnées de $I$, des étiquettes, qui décrivent le mouvement sur les $n$ coordonnées.

> [!INDICATION]
> Fixer le support du pseudo-calcul donné et une coordonnée de gain strict. Quelles contraintes linéaires sur les effectifs traduisent les bilans et le gain ?

> [!INDICATION]
> Pour limiter le nombre de lignes, changer d'inconnues afin que leur seule non-négativité conserve tous les arcs du support.

#### Solution

**Objectif.** Le nombre d'états est borné, mais le pseudo-calcul peut repasser très souvent par le même état. Effacer un tel détour conserve sa projection sur $I$ et peut modifier le gain sur les autres coordonnées. Q22 permet de choisir de nouvelles multiplicités et de réordonner les transitions.

Ne gardons que les transitions effectivement utilisées par le pseudo-calcul, en distinguant les triplets $(s,u,t)$ de mêmes extrémités mais d'étiquettes différentes. Leur support est connexe et contient tout $S$. Notons $q=|S|$, $a$ le nombre de triplets retenus et $u_e$ l'étiquette de l'arc $e$. Pour un seuil entier $r\ge1$,

$$
q\le r^n,
$$

$$
a\le r^{2n}m.
$$

**Codage des passages.** Fixons une coordonnée $j$ où le gain initial est strictement positif. Pour garder le support, écrivons la multiplicité de chaque arc sous la forme $1+z_e$ avec $z_e$ naturel. Imposons à chaque sommet $t$ le bilan

$$
D_t(\mathbf 1+z)=\delta_{t,s_k}-\delta_{t,s_0}
$$

où $\delta$ est le symbole de Kronecker. Imposons en outre

$$
\sum_e(1+z_e)u_e\succeq e_j.
$$

Les multiplicités initiales fournissent une solution. Réciproquement, Q22 s'applique aux arcs étiquetés, puisque sa preuve distingue déjà les copies. Si les deux extrémités coïncident, on démarre le circuit en $s_0$, qui appartient au support. Toute solution redonne ainsi un chemin de $s_0$ à $s_k$ dont le gain domine $e_j$. En partant de $x_0$, c'est le pseudo-calcul exigé au point **3**. À chaque rang, l'état est la projection du vecteur sur $I$ par la règle de transition de $\mathcal S$.

**Borne du point 4.** Après dédoublement des égalités, il y a $H=2q+n$ lignes. Posons $M=\lVert T\rVert_{\max}$. Le gain strict implique $M\ge1$ et $m\ge1$. Après transfert des termes constants, les modules des coefficients et seconds membres sont au plus $1+aM$. La définition de la taille donne $2^L\ge(1+M)^m$, et le binôme donne $(1+M)^m\ge1+mM$. On peut donc prendre

$$
\beta=r^{2n}2^L,
$$

puisque $1+aM\le r^{2n}(1+mM)$ et que cette borne couvre aussi $a$. Par le résultat admis sur les inéquations, on peut choisir tous les $z_e$ strictement inférieurs à $\beta^{CH}$. La longueur du chemin est donc au plus $a\beta^{CH}$. Comme $a\le\beta$ et $H\le 2r^{2n}+n$, le choix suivant convient, avec la constante entière de Q23.

$$
\boxed{\mathcal F(n,r,L)=\bigl(r^{2n}2^L\bigr)^{C(2r^{2n}+n+1)}}.
$$

**Détail de la dernière majoration.** Le facteur $a$ devant la puissance peut être remplacé par $\beta$. L'exposant devient alors $1+CH$. Comme $C>1$, passer de $H$ à $H+1$ dans l'exposant multiplié par $C$ absorbe cette unité. C'est l'origine du dernier terme dans la formule de $\mathcal F$.

**Rôle des projections.** Si l'état courant vaut $s$ et si le vecteur courant a pour projection $s$, une transition d'étiquette $u$ fait passer cette projection à $s+u_I$. C'est précisément l'état d'arrivée imposé par le SAVE. L'égalité initiale entre état et projection suffit donc pour tout le trajet reconstruit.

**Pourquoi compter les étiquettes séparément ?** Pour $I=\{1\}$ en dimension 2, les mises à jour $(0,1)$ et $(0,-1)$ laissent le même état projeté. Pourtant, l'une crée le gain que l'autre peut annuler. Les confondre empêcherait de calculer le gain en seconde coordonnée.

| Origine des contraintes | Nombre de lignes | Effet recherché |
|---|---|---|
| Bilans pour les $q$ sommets | $2q$ | Imposer le départ et l'arrivée |
| Gain total | $n$ | Ne rien perdre au total, gagner en $j$ |
| Changement de variable par arc | 0 | Garder toutes les multiplicités strictement positives |

> [!METHODE]
> Pour appliquer la borne admise, contrôler séparément le nombre de variables, le nombre de lignes et la taille des coefficients, second membre compris. Ajouter une unité à toutes les multiplicités évite des lignes, mais modifie les termes constants.

### Q27
> [!INDICATION]
> Choisir un rang antérieur qui témoigne de l'auto-couverture. Les deux morceaux du chemin doivent-ils conserver la même information ?

> [!INDICATION]
> Au point de raccordement, comparer la projection obtenue à celle de l'ancien départ du segment de gain.

#### Solution

Fixons $\ell<k$ tel que $x_\ell\prec x_k$. Par Q11, on atteint depuis $x_0$ en au plus $r^{|I|}-1$ pas une configuration $z$ de même projection sur $I$ que $x_\ell$, en restant dans la boîte sur $I$.

Prenons pour états les projections sur $I$ des configurations de $x_\ell$ à $x_k$, et pour transitions tous les triplets compatibles avec la règle de Q26 sur ces états. Le tronçon initial passe par chaque état retenu, donc le graphe est connexe. Traduisons ce tronçon par $z-x_\ell$. Les projections ne changent pas et le gain reste strict par Q25.

La question 26 fournit depuis $z$ un nouveau tronçon de gain strict en au plus $\mathcal F(n,r,L)$ pas. Comme les états suivent les projections, celles-ci restent dans la boîte. En raccordant au préfixe, la dernière configuration domine strictement $z$. En comptant la configuration initiale, on obtient **une promenade de longueur au plus**

$$
\boxed{r^{|I|}+\mathcal F(n,r,L)}.
$$

**Exemple de perte du témoin.** Pour $I=\{1\}$, le pas $(0,1)$ depuis $(0,0)$ constitue à lui seul une auto-couverture. Les deux projections sont identiques. Un effacement fondé uniquement sur la répétition des projections supprimerait le seul pas et détruirait la croissance stricte. C'est pourquoi Q11 ne sert que sur le préfixe.

Dans le décompte final, le point de raccordement appartient aux deux morceaux et ne doit être compté qu'une fois. Additionner les nombres de transitions, puis ajouter 1, évite cette difficulté.

### Q28
> [!INDICATION]
> Lorsqu'aucune coordonnée n'est surveillée pour l'admissibilité, que peut-on faire du préfixe situé avant le gain strict ?

> [!INDICATION]
> Représenter les projections sur l'ensemble vide par un graphe à un seul sommet.

#### Solution

Si aucun témoin n'existe, $G(0)=0$. Sinon, pour $I=\varnothing$, on peut isoler le tronçon de gain strict et le translater à n'importe quel départ sans contrainte d'admissibilité. Sa projection est l'unique état vide, même avec $r=1$. On applique directement Q26 à cet état et on compte la configuration initiale. Ainsi

$$
\boxed{G(0)\le 1+\mathcal F(n,1,L)}.
$$

> [!PIEGE]
> L'ensemble vide supprime les contraintes de non-négativité intermédiaires. La comparaison stricte qui définit l'auto-couverture porte toujours sur le vecteur complet. Le chemin vide ne peut donc jamais fournir à lui seul ce témoin.

### Q29
> [!INDICATION]
> Faire comme en Q17 une première sortie de boîte, mais vérifier que l'on dispose encore d'une auto-couverture depuis le point de sortie.

> [!INDICATION]
> Il se peut que le rang qui témoigne du gain ait été dépassé. Que se passe-t-il si l'on rejoue le segment de gain depuis sa propre fin ?

> [!INDICATION]
> Choisir le seuil pour que les coordonnées hautes supportent les pertes de tout le nouveau témoin sur les coordonnées basses.

#### Solution

Comme pour les fonctions de couverture, $N(I,x)$ est un minimum, avec la valeur zéro quand il n'existe aucun témoin. La fonction $g(I)$ prend le maximum sur les départs. Pour utiliser la récurrence sur une partie stricte, il faut d'abord fournir au moins un témoin depuis le bon point de départ.

Pour $I$ non vide, notons $H=g_{\subset}(I)$ le maximum de $g$ sur les parties strictes de $I$. Posons $d=|I|$. Si $H=0$, il n'existe aucun témoin même sur l'ensemble vide, donc $g(I)=0$. Si $p=0$ et qu'une transition est non nulle, elle est applicable depuis tout départ admissible sur $I$ et donne un gain strict. Le minimum vaut alors deux configurations pour chacun de ces départs, donc $g(I)=2$. Si toutes les transitions sont nulles, $g(I)=0$.

Supposons désormais $p>0$ et $H>0$. Un témoin compte au moins deux configurations, donc le seuil $r=pH$ vaut au moins 2. Soit $x_0,\ldots,x_k$ une promenade $I$-admissible auto-couvrante, avec $x_\ell\prec x_k$. Si elle reste dans la boîte sur $I$, Q27 s'applique.

Sinon, soit $h$ le premier rang de sortie. En réduisant par Q11 le préfixe qui précède la sortie puis en conservant le pas de sortie, on atteint en au plus $r^d$ pas un vecteur $z$ ayant la même projection sur $I$ que $x_h$. Si $h=0$, on prend directement $z=x_0$. Notons $J$ l'ensemble des indices de $I$ pour lesquels $x_h(i)<r$. C'est une partie stricte de $I$. **Il existe un témoin depuis $x_h$**, même si $h>\ell$. En effet, suivons la fin jusqu'à $x_k$, puis rejouons le tronçon allant de $x_\ell$ à $x_k$ en translatant ses configurations du gain $\Delta=x_k-x_\ell$. Ce gain est non négatif sur chaque coordonnée et strictement positif sur au moins une. On reste admissible sur $I$ et on termine strictement au-dessus de $x_k$.

Il existe donc depuis $x_h$ un témoin minimal sur $J$ de longueur au plus $H$. Traduisons-le par $z-x_h$. Q25 conserve l'auto-couverture et les projections sur $J$ sont inchangées. Les coordonnées de $I\setminus J$ restent au moins à $r-p(H-1)$, donc non négatives. La longueur totale est au plus $r^d+H$. Comme $\mathcal F(n,r,L)\ge r$ et $r\ge H$, les deux cas donnent

$$
\boxed{g(I)\le (pH)^{|I|}+\mathcal F(n,pH,L)}.
$$

La borne uniforme prouve aussi l'existence du maximum, par récurrence à partir de Q28.

**Cas où la sortie coupe le segment de gain.** Sur une coordonnée, considérons les valeurs successives $0,4,2$. Elles attestent une croissance entre 0 et 2. Avec un seuil de 3, la sortie se produit en 4 et le suffixe $4,2$ ne croît plus. Depuis 2, on peut répéter les deux mises à jour $+4$ et $-2$. La suite issue de la sortie est alors $4,2,6,4$, et sa fin domine strictement le 2 intermédiaire. Cet exemple illustre le raccordement, indépendamment du choix du seuil de la preuve.

> [!METHODE]
> Utiliser deux fois la translation avec des objectifs distincts. La première répétition établit qu'un témoin existe après la sortie. La deuxième translation place un témoin court au bout du préfixe raccourci.

### Q30
> [!INDICATION]
> Transformer la borne par récurrence en une suite de nombres calculables avant le parcours.

> [!INDICATION]
> Pour vérifier l'auto-couverture, à quelles configurations déjà rencontrées le nœud courant peut-il être comparé ?

> [!INDICATION]
> Vérifier qu'un retour à l'identique ne déclenche pas de réponse positive.

#### Solution

Si $p=0$, toute transition non nulle se répète indéfiniment avec un gain strict à chaque pas. S'il n'en existe aucune, seul $x$ est accessible.

Pour $p>0$, on calcule les majorants entiers suivants.

$$
U_0=1+\mathcal F(n,1,L).
$$

Pour $j$ de 1 à $n$, on pose

$$
U_j=(pU_{j-1})^j+\mathcal F(n,pU_{j-1},L).
$$

Par Q28 et Q29, $G(j)\le U_j$ par récurrence. En effet la formule est croissante en la borne précédente et $U_j\ge U_{j-1}$. Elle majore aussi le cas où le maximum sur les parties strictes est nul.

```text
Infini(T,x)
    si toutes les transitions sont non négatives
        renvoyer (il existe une transition non nulle)
    calculer p, L et U₀, …, Uₙ
    renvoyer Explorer(x, Uₙ−1, liste vide)

Explorer(z,h,ancêtres)
    si un vecteur v parmi les ancêtres vérifie v ≼ z et v ≠ z
        renvoyer vrai
    si h = 0 alors renvoyer faux
    pour u dans T
        w ← z + u
        si w est non négatif sur toutes les coordonnées
            si Explorer(w, h−1, ajouter_en_tête(z,ancêtres))
                renvoyer vrai
    renvoyer faux
```

La liste est propre à la branche. Le budget décroît à chaque appel et le nombre de successeurs est fini. Un succès fournit une promenade admissible auto-couvrante. Réciproquement, si l'ensemble accessible est infini, l'équivalence de Karp et Miller admise dans le sujet assure l'existence d'un tel témoin. Sa longueur minimale est au plus $U_n$ configurations. L'exploration jusqu'à $U_n-1$ transitions le détecte donc. **L'algorithme décide (P2′)**.

Le test initial coûte $O(n(m+1))$. Dans le cas général, on examine au plus $W_m(U_n-1)$ nœuds ou tentatives, avec au plus $U_n$ comparaisons de vecteurs par nœud. Le temps d'exploration est

$$
\boxed{O\bigl(nU_n W_m(U_n-1)\bigr)}.
$$

La lecture des données et le calcul des bornes s'y absorbent pour $m\ge1$, par exemple en calculant les puissances par élévations au carré successives.

**Pourquoi la comparaison doit rester sur une seule branche.** Prenons $x=(1,0)$ et les deux transitions $(-1,0)$ et $(-1,1)$. Les configurations filles $(0,0)$ et $(0,1)$ sont comparables. Aucune ne possède de successeur, et il n'y a que trois configurations accessibles. Comparer la deuxième fille à la première conduirait donc à une réponse fausse.

**Pourquoi un gain strict suffit.** Lors d'un succès du test, le gain depuis l'ancêtre trouvé est un vecteur non nul à composantes positives ou nulles. Rejouer le segment ajoute encore ce vecteur et les valeurs intermédiaires augmentent au sens large. Les répétitions restent admissibles et donnent des extrémités toutes distinctes. L'implication réciproque est précisément le sens du résultat admis de Karp et Miller dont on a besoin pour la complétude de la recherche.

## Bilan

**Les deux décisions.** Pour savoir si l'état acceptant est atteignable, Q7 et Q8 transforment le problème en une couverture que Q18 décide. Pour savoir si l'ensemble des configurations accessibles est infini, les mêmes réductions conduisent à la recherche d'une auto-couverture en Q30.

| Question à se poser | Couverture | Auto-couverture |
|---|---|---|
| À quoi compare-t-on la fin ? | À une cible donnée | À un terme antérieur du même calcul |
| Que doit préserver le raccourcissement ? | Les valeurs utiles pour la cible | Un gain global non négatif et non nul |
| Que faire dans la boîte ? | Effacer les répétitions de projections | Séparer le préfixe et le segment de gain |
| Que faire à la première sortie ? | Raccourcir la suite sur les petites coordonnées | Garantir d'abord un nouveau témoin depuis la sortie |

**Méthodes à retenir.** Dans un programme à compteurs, chercher une quantité conservée et une quantité qui borne le nombre de passages. Pour un chemin, repérer ce qui est déterminé par l'ordre des arcs et ce qui dépend uniquement de leurs effectifs. Dans une recherche bornée, relier précisément le budget de l'algorithme à la longueur du témoin démontrée sur le papier.

**Pour s'entraîner.** Refaire Q6 avec un troisième compteur initialement positif. Puis retrouver, sans les formules, la place de l'unité gagnée en Q15 et la raison de rejouer le segment de gain en Q29. Les prérequis à revoir en priorité sont les invariants, le principe des tiroirs, la récurrence sur une dimension et les bilans de degrés dans les graphes orientés.
