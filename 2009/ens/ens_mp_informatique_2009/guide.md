# ENS MP — Informatique 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve commune aux ENS de Paris, Lyon et Cachan, filière MP (groupe I), dure quatre heures sans calculatrice. « Rotations et repliages de mots » propose 26 questions en deux parties indépendantes.

- **Q1.1 à Q1.14 — Rotation de mots et minimalité.** L'ordre lexicographique conduit à des tests sur les rotations et les fins propres. Il sert ensuite à énumérer les mots minimaux, à passer au suivant et à factoriser un mot en blocs ordonnés. Les notions mobilisées sont les comparaisons de tableaux, les arbres de préfixes, les invariants de boucle et les preuves par récurrence.
- **Q2.1 à Q2.12 — Repliage de mots.** Une construction récursive devient une règle de lecture des bits. On la représente par des automates avant d'étudier les pas unitaires de la courbe du dragon avec les nombres complexes et la parité.

Réserver du temps aux deux parties. Q1.1–Q1.2, Q1.6 et Q2.1 fournissent des points d'appui abordables. Q1.12 et Q2.11 requièrent des preuves en plusieurs étapes, auxquelles on peut revenir après avoir traité les autres sous-sections. Les indications sont proposées avant les solutions pour permettre une nouvelle tentative.

## Partie 1 — Rotation de mots et minimalité

**Rappel de cours.** Pour comparer deux mots, examiner leur plus long préfixe commun. S'il reste une lettre de chaque côté, elle décide de l'ordre. Si un seul mot est épuisé, celui-ci est le plus petit. L'énoncé appelle *début* un préfixe propre non vide et *fin* un suffixe propre non vide. La distinction compte dans les preuves qui comparent un mot à l'une de ses fins.

### Q1.1

> [!INDICATION]
> Ramener le cas du préfixe propre au premier écart en ajoutant un symbole de fin ordonné avec les lettres.

> [!INDICATION]
> Pour la transitivité stricte, regarder le plus petit des deux indices qui décident des comparaisons successives.

#### Solution

Adjoignons à l'alphabet un symbole $\bot$ inférieur à toute lettre, puis prolongeons chaque mot par une infinité de $\bot$. Deux mots distincts se comparent au premier indice où leurs prolongements diffèrent. Si l'un est préfixe propre de l'autre, la première divergence oppose $\bot$ à une lettre. On retrouve donc la définition du sujet.

La relation stricte compare exactement dans un sens deux mots distincts. Notons $i$ l'indice de la première divergence pour $u<v$. Pour $v<w$, notons cet indice $j$. Les trois prolongements coïncident avant $\min(i,j)$.

À cet indice, la lettre de $u$ est inférieure à celle de $w$, soit par l'une des comparaisons, soit par transitivité sur l'alphabet augmenté si $i=j$. D'où $u<w$. L'ajout des cas d'égalité donne une relation réflexive, antisymétrique, transitive et totale.

**Le plus petit mot est $\varepsilon$. Il n'existe pas de plus grand mot**, car tout mot est un préfixe propre du mot obtenu en lui ajoutant une lettre.

```text
CompareLex(u, v)
    m ← min(Longueur(u), Longueur(v))
    Pour i de 0 à m − 1
        signe ← CompareLettres(u[i], v[i])
        Si signe ≠ 0
            Retourner signe
    Retourner CompareEntiers(Longueur(u), Longueur(v))

EstPlusPetit(u, v)
    Retourner CompareLex(u, v) < 0
```

Une comparaison renvoie un signe négatif, nul ou positif selon l'ordre de ses arguments. La boucle renvoie le signe du premier écart. Si le plus court mot est épuisé sans écart, les longueurs tranchent. Le coût est **$O(1+\min(|u|,|v|))$**, borne atteinte dans le pire cas par des mots dont l'un est préfixe de l'autre.

> [!METHODE]
> La sentinelle sert à la preuve. Le tableau reste fini dans le programme. La comparaison de $a$ à $ab$ teste l'épuisement d'un mot. Celle de $ab$ à $aa$ teste le premier écart. Le mot vide exerce directement le cas où la boucle n'a aucun tour.

## 1.1 Tests de minimalité

Une coupure non triviale de $u$ met sa fin au début d'une rotation. Les questions suivantes établissent quand on peut décider du résultat sans lire la seconde partie de cette rotation.

### Q1.2

> [!INDICATION]
> Numéroter les coupures par l'indice de la première lettre déplacée en tête. Chercher, pour chaque position du résultat, l'indice correspondant dans le mot de départ.

#### Solution

```text
EstMinimal1(u)
    n ← Longueur(u)
    Si n = 0
        Retourner faux
    r ← tableau de longueur n
    minimal ← vrai
    Pour k de 1 à n − 1
        Pour j de 0 à n − 1
            r[j] ← u[(j + k) modulo n]
        inferieur ← EstPlusPetit(u, r)
        minimal ← minimal et inferieur
    Retourner minimal
```

La coupure à l'indice $k$ donne exactement la rotation stockée dans $r$. L'algorithme teste les $n-1$ coupures, même si une comparaison précédente a échoué. Le résultat est donc vrai exactement lorsque le mot est non vide et strictement inférieur à chacune de ses rotations. Le coût au pire est **$\Theta(n^2)$**. En réutilisant le tableau $r$, l'espace auxiliaire est $O(n)$.

> [!PIEGE]
> La rotation d'une position non nulle peut produire exactement le mot de départ. Le test est strict, si bien qu'une seule égalité suffit à refuser un mot. Par exemple, la coupure centrale de $abab$ donne encore $abab$. Une lettre passe, car aucune coupure non triviale n'est possible.

### Q1.3

> [!INDICATION]
> Écrire le même mot de deux façons, en faisant apparaître le bloc commun à gauche dans une écriture et à droite dans l'autre.

> [!INDICATION]
> Appliquer la minimalité aux deux rotations obtenues en déplaçant ce bloc. Examiner aussi des mots de longueur 2 pour la réciproque.

#### Solution

Soit $v$ un début qui est aussi une fin de $u$. Écrivons $u=vx=yv$. Les mots $x$ et $y$ sont non vides et de même longueur. Appliquons la minimalité supposée à la rotation de $yv$.

On obtient $vx<vy$, donc $x<y$. La rotation de $vx$ donnerait $yv<xv$. Comme les deux préfixes $y$ et $x$ ont même longueur, le suffixe commun ne change pas l'ordre.

Il en résulte $y<x$. Il y a contradiction.

**La réciproque est fausse.** Le mot $ba$ n'a aucun début qui soit une fin et sa rotation $ab$ lui est strictement inférieure.

> [!METHODE]
> Le même bloc commun peut chevaucher une partie de sa seconde occurrence. Écrire les deux décompositions $vx$ et $yv$ évite de supposer les occurrences disjointes. Pour annuler le suffixe dans une comparaison, la longueur commune de $x$ et de $y$ est importante.

### Q1.4

> [!INDICATION]
> Écrire chaque rotation comme une fin de $u$ suivie du bloc déplacé. Repérer où survient la première divergence.

> [!INDICATION]
> Dans le sens direct, utiliser Q1.3 pour traiter le cas où la fin ressemble au début du mot.

#### Solution

Soit $v$ une fin de $u$ et écrivons $u=wv$. Si $u$ est minimal, $u<vw$.

D'après Q1.3, $v$ ne peut être un préfixe de $u$. La première divergence entre $u$ et $vw$ survient donc dans les $|v|$ premières lettres. Elle donne aussi $u<v$.

Réciproquement, supposons $u<v$ pour toute fin $v$ de $u$. Comme $v$ est plus court que $u$, cette inégalité exige un premier écart avant la fin de $v$.

Le même écart donne $u<vw$. Ainsi **un mot non vide est minimal si et seulement s'il est strictement inférieur à toutes ses fins**.

> [!PIEGE]
> Les exemples $ab$ et $aba$ montrent deux situations. Dans le premier, la fin $b$ donne immédiatement un écart. Dans le second, la fin $a$ est épuisée avant tout écart. Une rotation prolonge cette fin, donc on ne peut pas identifier en général une comparaison à une fin et la comparaison à sa rotation.

### Q1.5

> [!INDICATION]
> Comparer les lettres par indices, en faisant coïncider le début du mot et le début de la fin à tester.

> [!INDICATION]
> Compter séparément le nombre maximal de comparaisons pour chaque coupure. Chercher une même entrée qui fait atteindre ces maxima dans les deux boucles.

#### Solution

La fonction auxiliaire compare $u$ à sa fin commençant en $k$, sans la recopier. Elle renvoie faux si cette fin s'épuise sans divergence, car la fin est alors un préfixe propre de $u$.

```text
EstAvantFin(u, k)
    Pour j de 0 à Longueur(u) − k − 1
        signe ← CompareLettres(u[j], u[j + k])
        Si signe ≠ 0
            Retourner signe < 0
    Retourner faux

EstMinimal2(u)
    n ← Longueur(u)
    Si n = 0
        Retourner faux
    minimal ← vrai
    Pour k de 1 à n − 1
        inferieur ← EstAvantFin(u, k)
        minimal ← minimal et inferieur
    Retourner minimal
```

La correction découle de Q1.4. Comptons une comparaison à trois issues par paire de lettres examinée. Pour chaque coupure, le premier test en fait au plus $n$ et le second au plus $n-k$. Dans nos deux boucles exhaustives, un mot constant atteint tous ces maxima. Pour $n\ge 1$, on obtient les comptes au pire suivants.

$$C_1(n)=n(n-1)$$

$$C_2(n)=\frac{n(n-1)}2$$

**Le gain est de $n(n-1)/2$ comparaisons au pire**, soit un facteur deux pour $n\ge 2$. Les deux tests ne comparent aucune lettre pour les longueurs 0 et 1.

> [!METHODE]
> Le test s'arrête au premier écart dans chaque comparaison. Il visite cependant toutes les coupures. Ce choix rend une entrée constante simultanément défavorable à chaque comparaison. Avec une sortie au premier échec de minimalité, il faudrait reprendre la justification du pire cas exact. La complexité asymptotique ne dit pas à elle seule combien de comparaisons une version économise.

## 1.2 Énumération des mots minimaux

On cherchera d'abord des règles de construction et de décomposition. Leur combinaison fournit une stratégie d'énumération. Le successeur direct repose ensuite sur une autre représentation, où le mot est répété jusqu'à remplir le tableau.

### Q1.6

> [!INDICATION]
> Prendre les extrêmes dans l'alphabet, puis examiner si un mot minimal plus long pourrait commencer par la plus grande lettre.

#### Solution

Soient $\alpha$ et $\omega$ la plus petite et la plus grande lettre de l'alphabet. La lettre $\alpha$, vue comme un mot, est inférieure ou égale à tout mot non vide et elle est minimale. Tout mot qui commence par une lettre inférieure à $\omega$ est inférieur à $\omega$. Un mot minimal de longueur supérieure à 1 ne peut commencer par $\omega$. Si une lettre plus petite apparaît dans le mot, une rotation commençant par cette lettre serait inférieure. Sinon le mot est constant, donc égal à chacune de ses rotations.

**Les extrêmes sont les mots d'une lettre $\alpha$ et $\omega$.**

> [!PIEGE]
> Dans Q1.1, prolonger un mot permettait toujours de trouver un mot plus grand. Le prolongement doit ici rester dans l'ensemble des mots minimaux. Vérifier cette condition avant de transposer un argument d'ordre à un sous-ensemble.

### Q1.7

> [!INDICATION]
> Classer les fins de $vw$ selon qu'elles commencent dans $v$ ou dans $w$.

> [!INDICATION]
> Dans la comparaison avec $w$, traiter à part le cas où $v$ en est un préfixe. Annuler ensuite un préfixe commun.

#### Solution

Montrons d'abord que $vw<w$. Si $v$ et $w$ diffèrent avant l'épuisement de $v$, le premier écart donne directement cette inégalité.

Sinon $v$ est un préfixe propre de $w$, puisque $v<w$. Écrivons $w=vt$. La minimalité de $w$ donne $w<t$ par Q1.4.

L'ajout du préfixe $v$ donne $vw<vt$, c'est-à-dire $vw<w$.

Tout suffixe non vide de $w$ est supérieur ou égal à $w$. Cela traite les fins de $vw$ qui commencent dans le second facteur. Toute autre fin est de la forme $rw$, où $r$ est une fin de $v$.

On a $v<r$ par Q1.4 et l'écart intervient avant l'épuisement de $r$. Il donne $vw<rw$. Par Q1.4, **$vw$ est minimal**.

> [!PIEGE]
> De $v<w$, on ne peut pas conclure en général que $vx<wx$ après ajout d'un suffixe commun. Exemple avec $v=a$, $w=aa$ et $x=b$. Un premier écart déjà présent est conservé par l'ajout, alors qu'un ordre dû à un préfixe peut être inversé.

### Q1.8

> [!INDICATION]
> Choisir la coupure en fonction de l'ordre sur les fins de $u$. Une fin d'une fin est encore une fin de $u$.

> [!INDICATION]
> Pour tester le facteur gauche, prolonger chacune de ses fins par le facteur droit. Si cette fin est aussi un préfixe, essayer de supprimer le début commun.

#### Solution

Soit $w$ la plus petite fin de $u$ et écrivons $u=vw$. Toute fin de $w$ est une fin de $u$ distincte de $w$ et lui est donc strictement supérieure.

Par Q1.4, $w$ est minimal. Le préfixe propre $v$ vérifie $v<u$. Par Q1.4, on a $u<w$. Ainsi $v<w$.

Soit $r$ une fin de $v$. Comme $rw$ est une fin de $u$, on a $vw<rw$.

Si $r$ n'est pas préfixe de $v$, le premier écart donne $v<r$. Dans l'autre cas, écrivons $v=rs$ avec $s$ non vide.

En annulant le préfixe commun $r$ dans $rsw<rw$, on trouve $sw<w$. Or $sw$ est une fin de $u$, en contradiction avec le choix de $w$.

Ainsi $v$ est minimal par Q1.4. **La factorisation $u=vw$ possède les propriétés demandées.**

> [!METHODE]
> Le suffixe choisi est extrémal dans l'ordre à établir. Le mot $sw$ intervient comme témoin lorsque le premier écart ne permet pas de conclure. Il est plus long que $w$ mais débute après le premier caractère de $u$, donc appartient encore à l'ensemble dont $w$ est le minimum.

### Q1.9

> [!INDICATION]
> Partir des lettres et combiner deux mots déjà obtenus, en utilisant les deux sens de la propriété de décomposition.

> [!INDICATION]
> Prévoir qu'une même sortie puisse être engendrée par plusieurs découpages. Un arbre de préfixes permet de marquer un mot et de retrouver ensuite l'ordre lexicographique.

#### Solution

On conserve les mots découverts dans une liste chaînée extensible $L$ et dans un arbre de préfixes. Chaque lettre est stockée avec son rang dans la liste $A$. Dans l'arbre, ce rang indexe directement le tableau des arêtes sortantes. La primitive `MarquerSiNouveau` suit les lettres du mot depuis la racine, crée les sommets manquants et marque le sommet d'arrivée s'il ne l'était pas. Elle renvoie vrai exactement dans ce dernier cas et mémorise le mot au sommet marqué.

```text
EnumMinimaux(A, n)
    Créer une liste chaînée L vide et un arbre de préfixes vide
    Pour chaque lettre α de A, dans l'ordre donné
        MarquerSiNouveau([α])
        Ajouter [α] en queue de L

    x ← premier maillon de L
    Tant que x existe
        Pour chaque maillon y depuis le début de L jusqu'à x exclu
            Si Longueur(x.mot) + Longueur(y.mot) ≤ n
                Si EstPlusPetit(x.mot, y.mot)
                    w ← Concat(x.mot, y.mot)
                Sinon
                    w ← Concat(y.mot, x.mot)
                Si MarquerSiNouveau(w)
                    Ajouter w en queue de L
        x ← maillon suivant de x

    Retourner la liste des mots marqués en parcours préfixe de l'arbre,
        en visitant les enfants dans l'ordre de A
```

L'entrée vérifie $n>0$. Tout mot ajouté a longueur au plus $n$ et est minimal par Q1.7 ou parce qu'il s'agit d'une lettre. Un mot n'est ajouté qu'une fois, donc la boucle termine et examine toute paire de mots distincts de la liste finale lorsque son second maillon est traité. Par récurrence sur la longueur, tout mot $n$-minimal finit dans $L$. Pour un mot de longueur au moins 2, les deux facteurs de Q1.8 sont plus courts et figurent donc dans $L$. Leur paire engendre le mot. Le parcours de l'arbre visite un mot avant ses prolongements et, sinon, range les mots selon leur première lettre différente. **La liste renvoyée est exhaustive, sans doublon et triée.**

Avec $M=M(n)$, les $O(M^2)$ paires coûtent chacune $O(n)$ hors initialisation des sommets. Il y a au plus $1+nM$ sommets. L'initialisation et le parcours des tableaux de fils coûtent $O(nM|A|)$, absorbé puisque $|A|\le M$.

**Le temps est $O(nM(n)^2)$.**

> [!METHODE]
> L'arbre distingue l'existence d'un chemin de l'appartenance à la sortie. Un sommet peut préexister parce qu'il représente un préfixe et devenir marqué seulement lorsqu'on le découvre comme mot minimal. Marquer avant d'ajouter en queue garantit l'unicité des maillons. Pour le tri, émettre un sommet marqué avant ses descendants reproduit le cas du préfixe propre.

### Q1.10

> [!INDICATION]
> Écarter les mots constants, puis regarder ce qu'une rotation impose pour la première lettre et ce qu'un bord interdit pour la dernière.

> [!INDICATION]
> Pour la borne inférieure, faire varier les longueurs de deux blocs constants successifs. Pour la borne supérieure, compter les positions qui restent libres entre les deux lettres imposées.

#### Solution

Un mot minimal de longueur au moins 2 contient les deux lettres, car un mot constant de cette longueur est égal à une rotation. Il commence par $a$, sinon une rotation qui commence par $a$ serait plus petite. Il finit par $b$, sinon $a$ serait à la fois un début et une fin, ce qu'exclut Q1.3.

En se limitant aux mots de cette forme et en appliquant le test des fins, on obtient le tableau suivant.

| Longueur exacte | Mots minimaux de cette longueur | $M(n)$ |
| --- | --- | ---: |
| 1 | `a`, `b` | 2 |
| 2 | `ab` | 3 |
| 3 | `aab`, `abb` | 5 |
| 4 | `aaab`, `aabb`, `abbb` | 8 |
| 5 | `aaaab`, `aaabb`, `aabab`, `aabbb`, `ababb`, `abbbb` | 14 |

Parmi les candidats de longueur au moins 2 jusqu'à 5, les seuls rejetés sont `abab`, `abaab` et `abbab`. Ils sont respectivement supérieurs aux fins `ab`, `aab` et `ab`. Pour les autres, les fins qui commencent par $b$ sont supérieures, et la comparaison avec chaque fin qui commence par $a$ donne aussi un écart favorable avant sa fin.

Pour $i,j\ge 1$, le mot $a^i b^j$ est minimal. Une fin qui commence par $a$ compte moins de $a$ initiaux, et une fin qui commence par $b$ est supérieure dès la première lettre.

Il y a $\ell-1$ tels mots de longueur exacte $\ell$. À l'inverse, la première et la dernière lettre imposées laissent au plus $2^{\ell-2}$ candidats de longueur $\ell$. En sommant de 2 à $n$ et en ajoutant les deux lettres, on obtient les bornes demandées.

$$\boxed{2+\frac{n(n-1)}2\le M(n)}$$

$$\boxed{M(n)\le 2^{n-1}+1}$$

> [!METHODE]
> Le comptage se fait sans construire toutes les rotations. Pour la borne basse, à longueur $\ell$ fixée le nombre de $a$ initiaux détermine entièrement un mot du type choisi. Pour la borne haute, on accepte provisoirement tous les choix internes. L'écart entre ces deux comptages vient des candidats que la condition sur les fins élimine ou qui sortent de la famille à deux blocs.

### Q1.11

> [!INDICATION]
> Observer le contenu de la case 0 avant et après le remplissage. Cette case fournit une borne à la recherche effectuée de droite à gauche.

#### Solution

La taille $m$ du mot de départ vérifie $1\le m\le n$. La boucle de remplissage recopie chaque lettre depuis les $m$ premières cases et n'y touche pas. L'entrée exclut le mot $b$. D'après Q1.10 et le cas du mot d'une lettre, le mot $u$ commence par $a$.

La recherche du dernier $a$ s'arrête donc au plus tard à l'indice 0. Elle renvoie **$q=p+1$ dans l'intervalle $[1,n]$**.

Le remplissage et le balayage coûtent au plus $O(n)$ au total. Le choix $u=a$ entraîne $n-1$ écritures. Le coût au pire est donc **$\Theta(n)$**.

> [!METHODE]
> Dans la boucle de remplissage, tout indice lu par le modulo appartient au bloc source. Ce bloc demeure intact et peut donc servir plusieurs fois. Dans le balayage, la dernière case de la plage n'a pas besoin d'une vérification spéciale de dépassement puisque la case d'indice 0 satisfait déjà la condition d'arrêt.

### Q1.12

> [!INDICATION]
> Comparer le prolongement périodique de $u$ à chacune de ses queues. Utiliser la minimalité de $u$ sur un seul bloc de longueur $|u|$.

> [!INDICATION]
> Dans une fin du résultat, repérer où apparaît la lettre modifiée. Pour la propriété de successeur, comparer d'abord un candidat avec le tableau rempli avant la modification.

> [!INDICATION]
> Si un candidat est entre $u$ et le tableau avant modification, regarder sa fin obtenue en supprimant un bloc de longueur $|u|$.

#### Solution

Notons $X=u^\infty$ le mot périodique infini de période $m=|u|$. On note $t$ son préfixe de longueur $n$.

L'indice $p$ de l'algorithme est celui du dernier $a$ de $t$. Avec la notation $X[0:p]$ pour les $p$ premières lettres, le résultat est $v=X[0:p]b$.

Pour tout $j\ge 1$, le mot $X$ est lexicographiquement inférieur ou égal à sa queue commençant en $j$. En effet, si $m$ divise $j$, les deux mots sont égaux.

Sinon, leurs $m$ premières lettres forment respectivement $u$ et une rotation strictement supérieure.

Comparons $v$ à sa fin commençant en $j$, pour $1\le j\le p$. Tant qu'on n'atteint pas la dernière lettre de cette fin, on compare la même paire que dans $X$ et sa queue. Si un écart apparaît avant cette dernière lettre, il donne l'inégalité voulue. Sinon, pour les mots périodiques la comparaison à cet endroit impose $X[p-j]\le X[p]$.

Comme $X[p]=a$, on a $X[p-j]=a$. Dans la fin de $v$, la lettre de droite est désormais $b$. On obtient donc $v<v[j:p+1]$ dans les deux cas.

Ainsi $v$ est minimal et sa longueur est au plus $n$.

Le mot $u$ est un préfixe de $t$. On obtient $t<v$ au premier écart, qui survient à l'indice $p$.

Il en résulte $u<v$. Soit $w$ un mot de longueur au plus $n$ tel que $w>t$.

Au premier écart en un indice $r$, on lit $t[r]=a$ et $w[r]=b$. Comme $p$ est la dernière position d'un $a$, on a $r\le p$.

Si $r<p$, alors $w>v$. Si $r=p$, alors $v$ est préfixe de $w$. Il s'ensuit $w\ge v$.

Il reste à exclure les mots $w$ vérifiant $u<w\le t$. Un tel mot a longueur strictement supérieure à $m$ et commence par $u$.

Si $w$ est préfixe de $t$, la périodicité rend sa fin commençant en $m$ égale à son préfixe de même longueur. Si $w$ et $t$ diffèrent, leur premier écart est en un indice $r\ge m$.

À ce rang, $w[r]<X[r]$. Comparons $w[m:|w|]$ et $w$. Avant l'indice $r-m$, la périodicité donne l'égalité.

À cet indice, on lit $w[r]$ dans la fin et $w[r-m]=X[r]$ dans $w$. La fin est donc plus petite dans les deux cas. Q1.4 exclut $w$.

**Le mot $v$ est bien le plus petit $n$-minimal strictement supérieur à $u$.**

> [!METHODE]
> Essayer avec $u=ab$ et $n=5$. Le tableau périodique contient $ababa$ et l'augmentation donne $ababb$.
>
> Le candidat $abab$, compris entre $u$ et le tableau avant modification, possède la fin $ab$ qui l'exclut. Dans la preuve générale, séparer trois obligations permet de contrôler ce raisonnement. La modification doit produire un mot minimal, elle doit augmenter le mot, puis la comparaison doit exclure tout mot minimal intermédiaire.

## 1.3 Factorisation en mots minimaux

**Rappel de cours.** Une pile donne accès en temps constant au dernier élément inséré. L'invariant décrit le contenu de la pile à une étape précise et permet de distinguer l'existence d'une sortie correcte de son unicité.

### Q1.13

> [!INDICATION]
> Ajouter les lettres une à une. Dès que deux facteurs adjacents apparaissent dans l'ordre qui viole la condition, appliquer Q1.7.

> [!INDICATION]
> Identifier la seule frontière où un nouvel écart d'ordre peut se produire. Choisir une structure qui donne accès à cette frontière.

#### Solution

```text
Factorise(u)
    P ← pile vide
    Pour chaque lettre α de u, de gauche à droite
        x ← [α]
        Tant que P est non vide et EstPlusPetit(Sommet(P), x)
            f ← Dépiler(P)
            x ← Concat(f, x)
        Empiler(P, x)
    Retourner les mots de P du fond vers le sommet
```

Avant chaque nouvelle lettre, la pile, lue du fond au sommet, forme une factorisation minimale du préfixe déjà lu. Pendant la boucle intérieure, on a la pile restante suivie du mot minimal $x$. Leur produit est le nouveau préfixe. Une fusion conserve ce produit et la minimalité de $x$ par Q1.7. La pile restante reste ordonnée. À l'arrêt, elle est vide ou son sommet est supérieur ou égal à $x$. Empiler $x$ rétablit donc l'invariant, ce qui prouve la correction.

Soit $N=|u|$. Il y a $N$ empilements, au plus $N-1$ fusions et, par lettre, au plus un test final qui arrête la boucle. Une comparaison ou une concaténation coûte $O(N)$. Le temps est **$O(N^2)$ au pire**.

Sur un alphabet comportant deux lettres $a<b$, cette borne est atteinte sur $a^{N-1}b$, car le dernier tour recopie des mots de toutes les tailles de 2 à $N$. Sur un alphabet d'une seule lettre, aucune fusion n'a lieu et le temps est $\Theta(N)$.

> [!METHODE]
> Pour $u=aababb$, les deux premières lettres restent d'abord dans deux cases de la pile, car elles sont égales. L'arrivée du premier $b$ donne d'abord $ab$, puis $aab$ en remontant d'un cran. Cet exemple illustre qu'une fusion peut créer une nouvelle paire à comparer, toujours avec le facteur que l'on vient de construire.

### Q1.14

> [!INDICATION]
> Chercher une propriété qui désigne le dernier facteur sans supposer connue la factorisation.

> [!INDICATION]
> Une fin du mot commence à l'intérieur d'un facteur ou à son début. La portion de ce facteur permet de comparer cette fin au dernier facteur.

#### Solution

L'existence est donnée par Q1.13. Soit $u=u_0\cdots u_{p-1}$ une factorisation minimale, et soit $f=u_{p-1}$. Tout suffixe non vide $s$ de $u$ commence dans un certain facteur $u_j$.

Notons $r$ le suffixe non vide de $u_j$ lu au début de $s$. On écrit alors $s=r u_{j+1}\cdots u_{p-1}$.

On a $f\le u_j$ par décroissance, $u_j\le r$ par Q1.4 ou par égalité, puis $r\le s$ par la règle du préfixe. Donc $f\le s$. Comme $f$ est lui-même suffixe, **le dernier facteur est le plus petit suffixe non vide de $u$**.

Deux factorisations minimales de $u$ possèdent par conséquent le même dernier facteur. En le supprimant, on obtient deux factorisations minimales du même préfixe, ou le mot vide avec aucune pièce à factoriser. La récurrence sur la longueur prouve **l'unicité**.

> [!PIEGE]
> Le suffixe dans cette preuve est seulement supposé non vide. Quand $u$ est lui-même minimal, l'unique facteur est $u$ en entier. Si on cherchait le dernier facteur parmi les fins propres, ce cas serait perdu.

## Partie 2 — Repliage de mots

Le renversement du sujet combine deux opérations qui commutent, la lecture de droite à gauche et l'échange des lettres $a$ et $b$. La lettre centrale appartient à un bloc distinct. Identifier son indice avant de séparer les lettres paires et impaires.

### Q2.1

> [!INDICATION]
> Exprimer la nouvelle taille en fonction de l'ancienne. Pour remplir la moitié droite, associer chaque case à son indice miroir dans le tableau précédent.

#### Solution

Le renversement inverse l'ordre des lettres et échange $a$ et $b$. De la construction de $u_{n+1}$ à partir de $u_n$, on déduit par récurrence $\lvert u_n\rvert=2^n-1$.

```text
NiemeRepliage(n)
    u ← tableau vide
    Pour k de 1 à n
        m ← Longueur(u)
        v ← tableau de longueur 2m + 1
        v[m] ← a
        Pour j de 0 à m − 1
            v[j] ← u[j]
            v[m + 1 + j] ← lettre opposée à u[m − 1 − j]
        u ← v
    Retourner u
```

Le tableau au terme du tour $k$ est $u_k$ par construction. Pour $n=0$, la boucle restitue le mot vide. La taille des tableaux produits est $2^k-1$ au tour $k$ et leur remplissage est linéaire en leur taille. En sommant, le temps est **$\Theta(2^n)$**, de même que l'espace occupé en incluant le résultat explicite.

> [!METHODE]
> Calculer les trois premières sorties permet de contrôler les indices. Le mot vide donne $a$ au premier tour, puis $aab$. Le premier symbole du bloc renversé du tour suivant provient de la dernière lettre de $aab$ après échange. Pour le temps, la somme des tailles est géométrique et reste du même ordre que le dernier tableau.

## 2.1 Une caractérisation alternative

**Rappel de cours.** Dans un mot de longueur impaire $\ell$, la position miroir de $j$ est $\ell-1-j$. Pour extraire les lettres d'une parité donnée après déplacement d'un bloc, tenir compte à la fois de ce miroir et de l'indice de départ du bloc.

### Q2.2

> [!INDICATION]
> Pour $n\ge 1$, séparer la contribution de $u_n$, celle du $a$ central et celle du bloc renversé. Repérer la parité de leurs positions.

> [!INDICATION]
> Traiter les rangs les plus petits avant de vérifier le raccord des deux alternances.

#### Solution

Notons $I(w)$ et $P(w)$ les sous-mots constitués des lettres d'indices impairs et pairs, lues dans l'ordre. Pour $n\ge 1$, la longueur de $u_n$ est impaire. L'indice du $a$ central de $u_{n+1}$ est donc impair. Le bloc renversé commence à un indice pair et le miroir interne conserve la parité des indices. On a alors

$$I(u_{n+1})=I(u_n)\,a\,\overline{I(u_n)}$$

$$P(u_{n+1})=P(u_n)\,\overline{P(u_n)}$$

On a $I(u_1)=\varepsilon$ et la première relation donne par récurrence **$I(u_{n+1})=u_n$** pour tout $n\ge 0$. Pour les indices pairs, $P(u_1)=a$ et $P(u_2)=ab$.

Pour $n\ge 2$, la longueur de $P(u_n)$ est $2^{n-1}$, donc paire. Si ce mot alterne en commençant par $a$, il finit par $b$ et son renversé alterne aussi en commençant par $a$.

La seconde relation donne donc, par récurrence, **l'alternance commençant par $a$**.

```text
NiemeRepliageBis(n)
    u ← tableau vide
    Pour k de 1 à n
        m ← Longueur(u)
        v ← tableau de longueur 2m + 1
        Pour j de 0 à m
            v[2j] ← a si j est pair, b sinon
        Pour j de 0 à m − 1
            v[2j + 1] ← u[j]
        u ← v
    Retourner u
```

Les deux boucles placent exactement les sous-mots pair et impair caractérisés ci-dessus. Le temps total est $\Theta(2^n)$ pour la sortie explicite.

> [!METHODE]
> Le raccord des blocs pairs mérite un contrôle. Avec une longueur paire, une alternance qui commence par $a$ finit par $b$. La lecture inverse commence donc par $b$ et l'échange des lettres redonne un premier $a$. L'alternance se prolonge à la jonction. Le passage de $u_1$ à $u_2$ traite le seul raccord de longueur 1 séparément.

## 2.2 Repliages infinis

**Rappel de cours.** La division entière par 2 supprime le bit de poids faible et le reste modulo 4 donne les deux bits de poids faibles. Dans un automate déterministe complet, chaque état dispose d'une transition pour chaque bit. Sa signification décrit le préfixe déjà lu, alors que son caractère final indique si ce préfixe serait accepté comme mot entier.

### Q2.3

> [!INDICATION]
> Lorsque l'indice est impair, en déduire un plus petit indice qui désigne la même lettre. Quand il est pair, chercher l'information utile dans son reste modulo un petit entier.

#### Solution

Comme les $u_n$ sont des préfixes du mot infini, Q2.2 donne $u_\infty[2j+1]=u_\infty[j]$. À l'indice $2j$, la lettre est $a$ si $j$ est pair. Sinon la lettre est $b$.

```text
RepliageInfini(i)
    Tant que i est impair
        i ← quotient entier de i par 2
    Si i modulo 4 = 0
        Retourner a
    Retourner b
```

Chaque division retire un bit de poids faible égal à 1 et préserve la lettre cherchée. Le premier indice pair est atteint après au plus la longueur binaire de l'entrée, puis son reste modulo 4 indique la lettre. **Le temps est $O(1+\log(i+1))$** dans le modèle d'opérations élémentaires du sujet. Les indices de la forme $2^r-1$ atteignent un nombre de divisions égal à $r$.

> [!METHODE]
> Pour $i=11$, écrit $1011$ dans l'ordre habituel, les deux derniers bits sont retirés successivement. L'indice devient 5, puis 2. La décision se lit alors sur $2\bmod 4$. Le nombre de divisions dépend de la longueur du bloc de 1 à droite, ce qui explique pourquoi de nombreux indices demandent un temps constant malgré la borne logarithmique.

### Q2.4

> [!INDICATION]
> Simuler Q2.3 en lisant un bit à la fois. Se demander quel bit peut décider du résultat et comment reconnaître que l'écriture entière est canonique.

#### Solution

Les représentations sont canoniques. Un entier strictement positif a un bit de poids fort égal à 1 et l'entier 0 est représenté par $\varepsilon$. En lisant depuis les poids faibles, Q2.3 élimine les 1 initiaux puis décide d'après le bit qui suit le premier 0. Un bit au-delà de l'écriture vaut implicitement 0.

Si le mot est entièrement constitué de 1, la lettre vaut $a$. S'il contient un 0, la représentation canonique exige qu'un 1 termine le mot. La lettre vaut $a$ exactement si le premier 0 est immédiatement suivi d'un 0. Avec $B=\{0,1\}$, le langage accepté est donc

$$L_{\mathrm{faibles}}=1^*\cup 1^*00B^*1$$

**Automate déterministe**, sous forme de table de transitions. La flèche marque l'état initial et l'astérisque un état final.

| État | Sur 0 | Sur 1 |
| --- | --- | --- |
| → I* | P | I |
| P | Z | D |
| Z | Z | U |
| U* | Z | U |
| D | D | D |

I n'a encore lu que des 1. P vient de lire le premier 0. Après avoir vu les deux 0 consécutifs requis, Z et U mémorisent le dernier bit lu, respectivement 0 et 1. D est un puits. Ces états acceptent exactement le langage annoncé.

> [!PIEGE]
> Un automate peut décider assez tôt quelle lettre correspond à l'entier mais devoir continuer pour vérifier la forme de son écriture. Le mot $001$ est une écriture canonique dans cet ordre. Le mot $00$ représente aussi numériquement zéro si l'on autorise les zéros superflus, alors que la convention de l'épreuve représente zéro par le mot vide.

### Q2.5

> [!INDICATION]
> Décrire la condition de Q2.4 après lecture en sens inverse. Imaginer les informations à conserver si un nouveau 0 venait remplacer le dernier 0 rencontré.

#### Solution

Lire les poids forts d'abord revient à renverser les mots acceptés en Q2.4. En particulier, les mots qui comportent un 0 commencent par 1 et leur 0 le plus à droite est précédé immédiatement d'un 0. Le langage est

$$L_{\mathrm{forts}}=1^*\cup 1B^*00\,1^*$$

**Automate déterministe** dans le nouvel ordre des bits.

| État | Sur 0 | Sur 1 |
| --- | --- | --- |
| → I* | D | V1 |
| V1* | F0 | V1 |
| F1 | F0 | F1 |
| V0* | V0 | V1 |
| F0 | V0 | F1 |
| D | D | D |

I accepte le mot vide et envoie un 0 initial au puits D. Après un 1 initial, le chiffre de l'état indique le dernier bit lu. La lettre V signifie que le dernier 0 lu était précédé d'un 0 ou qu'aucun 0 n'a encore été lu. F signifie que le dernier 0 était précédé d'un 1. Lire un 1 conserve cette propriété. Lire un 0 la met à jour d'après le bit précédent. On accepte précisément les états V et l'état initial.

> [!METHODE]
> Tester la paire de mots $100$ et $110$ dans la table. À partir de l'état atteint après le premier 1, deux 0 consécutifs conduisent à un état final. Une arrivée en 0 juste après un 1 conduit à un état non final. Les suites de 1 suivantes gardent cette distinction jusqu'à l'apparition d'un nouveau 0.

### Q2.6

> [!INDICATION]
> Étudier les changements de bits provoqués par la retenue lors d'une incrémentation. Utiliser un masque pour isoler le bit qui passe de 0 à 1.

> [!INDICATION]
> Pour viser le bit voisin, transposer un déplacement de bit en une des opérations autorisées. Examiner les débordements.

#### Solution

Soit $j$ la position du premier 0 de $i$ en partant des poids faibles, s'il existe parmi les $k$ bits. L'incrément transforme ce 0 en 1, annule les 1 moins significatifs et préserve les bits plus significatifs. Le masque `et(non(i), incr(i))` isole donc exactement le bit $j$. Quand les bits de $i$ valent tous 1, le masque est nul. Son double, modulo $2^k$, teste la position suivante.

Si $j=k-1$, ce double est nul, ce qui correspond bien au 0 implicite au-delà du bit de poids fort.

La fonction booléenne demandée est donc **`estnul(et(i, double(et(non(i), incr(i)))))`**. Elle ne compose que les primitives autorisées et effectue un nombre constant d'appels à celles-ci.

> [!PIEGE]
> Il faut conserver l'arithmétique modulo $2^k$ jusqu'au bout. Sur quatre bits, l'incrément de $0111$ vaut $1000$. Le masque vaut alors $1000$ et son double est $0000$. Dans ce test, le bit suivant est un zéro implicite, comme dans la lecture de Q2.3.

## 2.3 Repliages et géométrie

**Rappel de cours.** Un vecteur du plan s'écrit sous forme complexe. La multiplication par $\mathrm i$ fait tourner ce vecteur de $\pi/2$. Pour effectuer une rotation de centre $c$ sur un point, on applique la multiplication au déplacement depuis $c$, puis on revient aux coordonnées d'origine. Dans cette sous-section, travailler sur les vecteurs successifs rend les relations entre portions du tracé plus simples à contrôler.

### Q2.7

> [!INDICATION]
> Maintenir deux variables d'état, dont l'une encode le prochain déplacement. Écrire un invariant juste avant chaque appel à la primitive de tracé.

#### Solution

Notons $\mathrm i$ l'unité imaginaire et posons $d_j=z_{j+1}-z_j$. L'algorithme conserve le sommet courant et le vecteur du segment à tracer. Il utilise la fonction $\varphi$ du sujet. Celle-ci renvoie $\mathrm i$ pour la lettre a et $-\mathrm i$ pour la lettre b.

```text
TraceCourbe(n)
    z ← 0
    d ← 1
    Pour j de 0 à n − 1
        suivant ← z + d
        TraceLigne(Re(z), Im(z), Re(suivant), Im(suivant))
        z ← suivant
        Si j < n − 1
            d ← φ(RepliageInfini(j)) × d
```

À l'entrée du tour $j$, les variables valent $z_j$ et $d_j$. Le segment tracé relie donc $z_j$ à $z_{j+1}$. La mise à jour du vecteur applique ensuite la récurrence du sujet.

**Le dernier segment atteint $z_n$**, et si $n=0$ aucun segment n'est tracé.

> [!METHODE]
> Si l'on préfère se passer des complexes dans le pseudo-code, garder deux coordonnées pour le vecteur. Le virage codé par $a$ envoie $(d_x,d_y)$ sur $(-d_y,d_x)$. Celui codé par $b$ l'envoie sur $(d_y,-d_x)$. Dans les deux versions, le virage est calculé après avoir affiché le segment courant.

### Q2.8

> [!INDICATION]
> Identifier les virages du premier bloc, du milieu et du second bloc. Apparier les pas du second bloc avec ceux du premier en partant du milieu.

> [!INDICATION]
> Distinguer le sens des vecteurs $d_j$ du sens dans lequel on parcourt le morceau qui sert à construire la copie.

#### Solution

Écrivons $p=2^k$ et notons $\rho_j=\varphi(u_\infty[j])$, de sorte que $d_{j+1}=\rho_j d_j$. Les $2p-1$ premiers virages forment $u_{k+1}=u_k a\overline{u_k}$. Le virage central donne $d_p=\mathrm i\,d_{p-1}$.

Ensuite, pour $0\le j<p-1$, le virage de rang $p+j$ est l'inverse de celui de rang $p-2-j$. En partant de l'égalité centrale, une récurrence en déduit

$$d_{p+j}=\mathrm i\,d_{p-1-j}$$

pour $0\le j<p$. En sommant ces vecteurs, on obtient pour $0\le j\le p$

$$z_{p+j}=z_p-\mathrm i\,(z_{p-j}-z_p)$$

La seconde portion est donc **l'image de la première par la rotation de centre $z_p$ et d'angle $-\pi/2$**. On parcourt la première portion de $z_p$ vers $z_0$. Son image est alors orientée de $z_p$ vers $z_{2p}$.

> [!METHODE]
> Pour $p=1$, le premier pas va de $0$ à $1$. Le suivant va de $1$ à $1+\mathrm i$.
>
> La rotation centrée en $1$ doit envoyer l'origine sur le point $1+\mathrm i$. Cet exemple fixe le signe avant la preuve. Dans la récurrence, on compare $d_{p+j}$ à $d_{p-1-j}$. Pour les sommets, les indices appariés sont $p+j$ et $p-j$.

### Q2.9

> [!INDICATION]
> Regrouper les pas deux par deux et exprimer le vecteur entre deux sommets pairs en fonction du premier pas du groupe.

> [!INDICATION]
> Passer au groupe suivant en utilisant successivement l'alternance des lettres paires et la règle des lettres impaires.

#### Solution

Pour $n\ge 0$, posons $s_n=(-1)^n$ et $e_n=z_{2n+2}-z_{2n}$. L'alternance des lettres d'indices pairs donne $d_{2n+1}=s_n\mathrm i\,d_{2n}$. Le virage suivant est codé par la lettre d'indice $n$ de $u_\infty$, d'après la propriété des indices impairs.

Avec $\rho_n$ défini en Q2.8, il vient

$$e_n=(1+s_n\mathrm i)d_{2n}$$

$$d_{2n+2}=\rho_n s_n\mathrm i\,d_{2n}$$

Comme $s_{n+1}=-s_n$ et $(1-s_n\mathrm i)s_n\mathrm i=1+s_n\mathrm i$, on obtient $e_{n+1}=\rho_n e_n$. Or $e_0=1+\mathrm i$ et $d_0=1$. La récurrence commune donne $e_n=(1+\mathrm i)d_n$.

En sommant à partir de $z_0=0$, on trouve

$$\boxed{z_{2n}=(1+\mathrm i)z_n}$$

**La similitude demandée est $z\mapsto z/(1+\mathrm i)$**, de centre l'origine, de rapport $1/\sqrt 2$ et d'angle $-\pi/4$. En itérant la relation à partir de $z_1=1$, pour tout entier $k\ge 0$,

$$\boxed{z_{2^k}=(1+\mathrm i)^k}$$

> [!METHODE]
> Le vecteur $e_n$ est la diagonale formée par deux pas perpendiculaires. Pour comparer deux diagonales successives, le coefficient $s_n$ de l'alternance change de signe à chaque groupe. En remplaçant $e_{n+1}$ par son expression en fonction de $d_{2n+2}$, l'identité algébrique fait disparaître ce changement de signe et il reste le même virage que pour $d_n$.

### Q2.10

> [!INDICATION]
> Colorier le quadrillage selon la parité de la somme des coordonnées. Comparer ensuite la parité des indices de deux pas incidents lors des deux passages.

#### Solution

Chaque multiplication par $\mathrm i$ ou $-\mathrm i$ fait changer d'axe. Comme $d_0=1$, chaque $d_j$ est horizontal unitaire pour $j$ pair. Pour un indice impair, le vecteur est vertical unitaire. Les sommets sont donc dans $\mathbb Z[\mathrm i]$. À chaque pas, la parité de la somme des coordonnées change et cette somme vaut 0 au départ. Ainsi

$$\operatorname{Re}(z_j)+\operatorname{Im}(z_j)\equiv j\pmod{2}$$

**Deux indices d'un point de contact ont la même parité.** Supposons $n>0$ et $z_{n-1}=z_{m+1}$. Comme $z_n=z_m$, on obtiendrait

$$d_{n-1}=-d_m$$

Or $n-1$ et $m$ sont de parités contraires, donc ces deux vecteurs sont portés par des axes perpendiculaires. D'où **$z_{n-1}\ne z_{m+1}$**.

> [!PIEGE]
> On utilise deux faits distincts. La couleur d'un sommet livre la parité de son indice, alors que l'orientation d'un pas dépend de la parité de son indice de départ. Pour le pas entrant au sommet $z_n$, l'indice de départ est $n-1$.

### Q2.11

> [!INDICATION]
> Supposer qu'un indice positif ramène à l'origine. La parité, puis la similitude, permettent de réduire cet indice.

> [!INDICATION]
> Pour étudier deux passages par un même point, examiner ce qu'impliquerait l'égalité de leurs deux voisins entrants ou de leurs deux voisins sortants.

> [!INDICATION]
> Si un pas orienté se répétait, exprimer son vecteur à l'échelle de Q2.9. Choisir le bout du pas dont l'indice est pair.

#### Solution

Supposons $z_j=0$ pour $j>0$. Q2.10 impose que $j$ soit pair et Q2.9 donne $z_{j/2}=0$. En divisant jusqu'à un indice impair, on contredit Q2.10. **Un point de contact ne peut donc avoir d'indice nul.**

Montrons qu'un segment orienté ne peut se répéter. Les relations de Q2.9 donnent, en posant $\epsilon_r=r\bmod 2$,

$$d_{2r}=\mathrm i^{\epsilon_r}d_r$$

$$d_{2r+1}=\mathrm i^{1-\epsilon_r}d_r$$

En effet, $d_{2r}$ s'obtient en divisant $(1+\mathrm i)d_r$ par $1+(-1)^r\mathrm i$. Le vecteur suivant vaut $(-1)^r\mathrm i\,d_{2r}$.

Supposons qu'un segment orienté se répète et choisissons deux départs $j<l$ avec $l$ minimal. On a $z_j=z_l$ et $d_j=d_l$. Les deux indices ont la même parité par Q2.10.

- Si $j=2r$ et $l=2s$, les départs égaux et Q2.9 donnent $z_r=z_s$. Donc $r$ et $s$ ont la même parité.

  L'égalité des vecteurs $d_{2r}$ et $d_{2s}$ implique alors $d_r=d_s$.
- Si $j=2r+1$ et $l=2s+1$, les arrivées sont aussi égales. Q2.9 donne $z_{r+1}=z_{s+1}$, donc $r$ et $s$ ont la même parité.

  L'égalité de $d_{2r+1}$ et $d_{2s+1}$ implique $d_r=d_s$. En retranchant ces vecteurs aux arrivées, on obtient $z_r=z_s$.

Dans les deux cas, le segment orienté se répète déjà aux départs $r<s<l$, contradiction.

Au point de contact $z=z_n=z_m$, les deux vecteurs entrants sont unitaires et portés par le même axe puisque $n$ et $m$ ont même parité. S'ils étaient égaux, le segment orienté d'arrivée serait répété. Ils sont donc opposés. Il en va de même pour les deux vecteurs sortants, portés par l'autre axe. Les segments $[z_{n-1},z_{m-1}]$ et $[z_{n+1},z_{m+1}]$ ont ainsi le même milieu $z$, la même longueur 2 et sont perpendiculaires.

**Ce sont les diagonales d'un carré de centre $z$.**

> [!METHODE]
> Pour imaginer la descente, grouper visuellement les arêtes par paires. Un pas de rang pair est la première arête du groupe, et son départ est déjà un sommet pair. Un pas de rang impair en est la seconde arête, et c'est son arrivée qui a un indice pair. En partant de ce bout, la similitude renvoie le groupe à un pas du tracé initial. Le calcul avec les vecteurs garantit qu'un même pas répété donnerait une répétition à cette échelle aussi.

### Q2.12

> [!INDICATION]
> Examiner les quatre voisins à un point de contact. Pour un point qui n'est pas un sommet du quadrillage, regarder quelles intersections sont possibles entre deux arêtes unitaires.

#### Solution

D'après Q2.11, à chaque point de contact les quatre voisins des deux passages sont distincts. Si un segment élémentaire était parcouru deux fois, dans le même sens ou dans des sens contraires, l'un de ses bouts serait un point de contact partageant le même voisin lors de deux passages. Cette contradiction prouve **l'unicité du parcours de chaque segment**.

Deux arêtes unitaires distinctes du quadrillage ne se rencontrent qu'en un sommet, si elles se rencontrent. Tout point intérieur à un segment est donc visité une fois. L'origine ne revient pas d'après Q2.11. Pour un autre sommet visité, chaque passage utilise deux arêtes distinctes et il n'y a que quatre arêtes incidentes possibles. Elles ne peuvent être réutilisées. **Il y a au plus deux passages par point.**

> [!METHODE]
> Compter les passages localement. En un sommet autre que l'origine, il faut une arête pour arriver et une autre pour partir. Puisque le tracé dispose de quatre arêtes à ce sommet et que chacune ne sert qu'une fois, deux passages consomment déjà toutes les possibilités. À l'intérieur des arêtes, le raisonnement porte sur les intersections du quadrillage et non sur ce comptage.

## Bilan

- **Mots minimaux.** Refaire la preuve de Q1.4 avant de reprendre l'énumération, le successeur ou la factorisation. S'entraîner à distinguer une comparaison décidée par un écart d'une comparaison décidée par la longueur. Pour la factorisation, retrouver sur un exemple le dernier facteur en listant les suffixes non vides.
- **Algorithmique.** Pour chaque boucle écrite, identifier la propriété conservée et ce qui progresse vers l'arrêt. Pour rapprocher deux complexités, compter les comparaisons de lettres, les copies de tableaux et les parcours de structure selon les opérations réellement exécutées.
- **Automates.** Refaire les deux tables en vérifiant le mot vide, les écritures composées uniquement de 1, puis les cas où le premier 0 de poids faible est suivi de 0 ou de 1. Décrire en une phrase ce que mémorise chaque état avant de choisir les transitions.
- **Courbe du dragon.** Retrouver la similitude entre les sommets pairs en partant des vecteurs, puis vérifier la descente des segments orientés. La coloration du quadrillage et les arguments de descente sur un indice se réemploient dans d'autres problèmes de chemins discrets.
