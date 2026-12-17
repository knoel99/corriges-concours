# CCINP MP — Informatique 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2019 (épreuve spécifique MP, code MPIN007, jeudi 2 mai, 14 h – 18 h, durée 4 h, **calculatrices interdites**). Le sujet comporte **trois parties indépendantes et 37 questions** :

- **Partie I — Inversions de permutations (Q1 à Q10, Python « Informatique pour tous »)** : lien entre le nombre d'inversions d'une permutation et le tri à bulles, puis la table d'inversions, qui caractérise la permutation (bijection $S_n \to E_n$).
- **Partie II — Automates et langages rationnels (Q11 à Q18)** : racine carrée d'un langage rationnel (exemples concrets, clôture), modification d'un automate, construction de l'automate de Glushkov et déterminisation.
- **Partie III — Mots sans facteur carré (Q19 à Q37, OCaml)** : définitions de la combinatoire des mots, algorithme naïf, puis algorithme de Main-Lorentz (diviser pour régner + tables de préfixes/suffixes communs).

**Notions du programme mobilisées** : Python (listes, boucles, complexité) ; OCaml (récursion sur les listes, tableaux, complexité) ; théorie des automates finis déterministes, langages rationnels et expressions rationnelles ; combinatoire des mots (facteurs, carrés, lcp/lcs).

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question. Les parties I et III sont très guidées (les fonctions demandées s'enchaînent) ; la partie II demande plus d'initiative (Q14, Q16). **Questions abordables à ne pas manquer** : Q1, Q2, Q5, Q7, Q9, Q10, Q11–Q12, Q19–Q21, Q23, Q26, Q29, Q31. **Questions plus délicates** : Q3 et Q8 (rédaction de preuves), Q30 (lemme des carrés centrés), Q32 (déroulé d'algorithme), Q36–Q37 (récursion et complexité).

**Limite de la source** : l'extraction texte du sujet contient des caractères de contrôle à la place des symboles $*$, $\sqrt{\phantom{L}}$, $\cap$, $\subset$, $\lfloor\ \rfloor$ (décodés ici) ; le graphe de l'automate $A$ de la partie II est illisible — seule Q13 s'y rapporte, et sa réponse ne dépend pas des transitions exactes.

## Partie I — Inversions de permutations (Informatique pour tous)

Cette partie relie le nombre d'inversions d'une permutation au nombre d'échanges du tri à bulles (Q1–Q4), puis introduit la table d'inversions (Q5–Q8) et sa traduction en Python (Q9–Q10). **Rappel de cours** : une permutation de taille $n$ est une bijection de $\{0,\dots,n-1\}$ dans lui-même, représentée par la liste $(\sigma_0,\dots,\sigma_{n-1})$ ; $(i,j)$ avec $i<j$ est une inversion si $\sigma_i > \sigma_j$. Le tri à bulles échange deux éléments adjacents désordonnés ; une liste triée a 0 inversion.

### Q1
> [!INDICATION]
> Revenir à la définition : pour chaque $i$, chercher tous les $j > i$ tels que $\sigma_j < \sigma_i$.

> [!INDICATION]
> $\sigma = 140253$ se lit $\sigma_0=1$, $\sigma_1=4$, $\sigma_2=0$, $\sigma_3=2$, $\sigma_4=5$, $\sigma_5=3$ ; dresser la liste des couples $(i,j)$ trouvés.

#### Solution
En parcourant les $i$ de 0 à 5 : $i=0$ ($\sigma_0=1$) donne $j=2$ ; $i=1$ ($\sigma_1=4$) donne $j=2,3,5$ ; $i=2,3$ ne donnent rien ; $i=4$ ($\sigma_4=5$) donne $j=5$.

$$\boxed{\mathrm{Inv}(\sigma) = \{(0,2),\ (1,2),\ (1,3),\ (1,5),\ (4,5)\}}$$

$$\boxed{\mathrm{inv}(\sigma) = 5}$$

### Q2
> [!INDICATION]
> Traduire fidèlement les deux boucles imbriquées de l'algorithme 1 ; attention aux bornes incluses des boucles décroissantes.

> [!INDICATION]
> En Python, une boucle « de $a$ à $b$ (bornes incluses), pas $-1$ » se traduit par `range(a, b - 1, -1)` ; l'échange de deux éléments se fait par `L[j], L[j-1] = L[j-1], L[j]`.

#### Solution
```python
def tri_bulle(L):
    n = len(L)
    for i in range(n - 1, 0, -1):              # i de n-1 à 1
        for j in range(n - 1, n - i - 1, -1):  # j de n-1 à n-i
            if L[j] < L[j - 1]:
                L[j], L[j - 1] = L[j - 1], L[j]
    return L
```

> [!PIEGE]
> `range(n - 1, n - i - 1, -1)` : le stop de `range` est exclu, donc `n - i - 1` pour inclure la borne `n - i`. Une erreur d'indice ici change tout le déroulement du tri.

### Q3
> [!INDICATION]
> Un échange ne concerne que les deux positions adjacentes $j-1$ et $j$ : examiner d'abord la paire $(j-1, j)$, puis l'effet sur les paires formées avec une troisième position $k$.

#### Solution
Avant l'échange, $(j-1, j)$ est une inversion car $L[j] < L[j-1]$ ; après l'échange, elle ne l'est plus : cette paire perd exactement une inversion. Pour $k \notin \{j-1,j\}$, les deux valeurs échangées restent du même côté de $k$, donc le nombre d'inversions entre $k$ et ces deux positions vaut avant comme après $[L[k] > L[j-1]] + [L[k] > L[j]]$. Aucune autre paire n'est modifiée. **La nouvelle liste a exactement une inversion de moins.**

> [!METHODE]
> Échange de deux éléments adjacents = variation de $\pm 1$ du nombre d'inversions ; le signe est $-$ précisément quand on échange un couple désordonné (c'est le cas ici).

### Q4
> [!INDICATION]
> Reprendre `tri_bulle` en ajoutant un compteur d'échanges ; conclure avec Q3 et le fait qu'une liste triée a 0 inversion.

#### Solution
Chaque échange diminue le nombre d'inversions d'exactement 1 (Q3), et la liste triée finale en a 0 : le nombre total d'échanges égale donc $\mathrm{inv}(\sigma)$.

```python
def nombre_inversions(L):
    L = L[:]                     # copie : on ne modifie pas la liste appelante
    n = len(L)
    c = 0
    for i in range(n - 1, 0, -1):
        for j in range(n - 1, n - i - 1, -1):
            if L[j] < L[j - 1]:
                L[j], L[j - 1] = L[j - 1], L[j]
                c = c + 1
    return c
```

### Q5
> [!INDICATION]
> Appliquer la définition de la table d'inversions : $\alpha_i$ compte les $j > i$ tels que $\sigma_j < \sigma_i$.

> [!INDICATION]
> Vérifier le résultat en comparant la somme des $\alpha_i$ avec le nombre d'inversions trouvé en Q1.

#### Solution
$\alpha_0 = 1$ (seul $\sigma_2 = 0 < 1$), $\alpha_1 = 3$ ($0, 2, 3 < 4$), $\alpha_2 = 0$, $\alpha_3 = 0$, $\alpha_4 = 1$ ($\sigma_5 = 3 < 5$), $\alpha_5 = 0$ :

$$\boxed{\mathrm{Tab}_{\sigma} = (1,\ 3,\ 0,\ 0,\ 1,\ 0)}$$

Somme $= 5 = \mathrm{inv}(\sigma)$ : cohérent avec Q1.

### Q6
> [!INDICATION]
> Majorer $\alpha_i$ : c'est le cardinal d'une partie de quel ensemble, et quel est le cardinal de cet ensemble ?

#### Solution
$\alpha_i$ est le cardinal d'une partie de $\{i+1, \dots, n-1\}$, qui a $n-1-i$ éléments, donc $0 \leq \alpha_i \leq n-1-i$. Or la composante d'indice $i$ de $E_n = \prod_{k=1}^n \{0,\dots,n-k\}$ varie précisément dans $\{0,\dots,n-1-i\}$ (prendre $k = i+1$). Donc :

$$\boxed{\mathrm{Tab}_{\sigma} \in E_n}$$

### Q7
> [!INDICATION]
> Quelles sont les valeurs $\sigma_j$ (pour $j \geq 1$) strictement inférieures à $\sigma_0$, sachant que $\sigma$ énumère $\{0,\dots,n-1\}$ ?

#### Solution
Les $\{\sigma_1,\dots,\sigma_{n-1}\}$ sont exactement $\{0,\dots,n-1\}\setminus\{\sigma_0\}$ ; celles $< \sigma_0$ sont $\{0,\dots,\sigma_0-1\}$, au nombre de $\sigma_0$. Donc :

$$\boxed{\sigma_0 = \mathrm{Tab}_{\sigma}[0]}$$

### Q8
> [!INDICATION]
> Montrer que Tab est injective, puis comparer les cardinaux de $S_n$ et de $E_n$.

> [!INDICATION]
> Pour l'injectivité : si $\mathrm{Tab}_\sigma = \mathrm{Tab}_\tau$, reconstruire $\sigma$ et $\tau$ élément par élément — $\sigma_i$ est la valeur d'indice $\alpha_i$ parmi les valeurs non encore utilisées par $\sigma_0,\dots,\sigma_{i-1}$.

#### Solution
$\mathrm{Tab}_\sigma = \mathrm{Tab}_\tau = (\alpha_i)$. Par Q7, $\sigma_0 = \alpha_0 = \tau_0$. Par récurrence, si $\sigma_j = \tau_j$ pour $j < i$, les valeurs utilisées $U$ sont les mêmes, et $\sigma_i$ comme $\tau_i$ est l'élément d'indice $\alpha_i$ de $\{0,\dots,n-1\}\setminus U$ (trié) : donc $\sigma_i = \tau_i$. Tab est injective. Or $|S_n| = n!$ et le produit vaut $n \cdot (n-1) \cdots 1$ :

$$|E_n| = \prod_{k=1}^{n}(n-k+1)$$

$$|E_n| = n!$$

Une injection entre ensembles finis de même cardinal est une bijection :

$$\boxed{\mathrm{Tab} : S_n \to E_n \text{ est bijective}}$$

> [!METHODE]
> Pour montrer qu'une application entre ensembles finis est bijective : injective + cardinaux égaux. Ici, la clé est la **reconstruction** de la permutation à partir de sa table.

### Q9
> [!INDICATION]
> Double boucle sur les couples $(i, j)$ avec $0 \leq i < j \leq n-1$, en incrémentant `T[i]` quand `L[j] < L[i]`.

#### Solution
```python
def permutation_vers_table(L):
    n = len(L)
    T = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if L[j] < L[i]:
                T[i] = T[i] + 1
    return T
```

Complexité $O(n^2)$. Test : `[1,4,0,2,5,3]` → `[1, 3, 0, 0, 1, 0]` (Q5).

### Q10
> [!INDICATION]
> Inverser la reconstruction de Q8 : maintenir la liste triée des valeurs non encore employées ; $\sigma_i$ est la valeur d'indice $\alpha_i$ dans cette liste, qu'on retire ensuite (`pop`).

#### Solution
```python
def table_vers_permutation(L):
    n = len(L)
    dispo = list(range(n))       # valeurs disponibles, toujours triées
    P = [0] * n
    for i in range(n):
        P[i] = dispo.pop(L[i])
    return P
```

Test : `[1, 3, 0, 0, 1, 0]` → `[1, 4, 0, 2, 5, 3]`. Complexité $O(n^2)$ (le `pop` décale). C'est bien l'inverse de Q9, puisque Tab est bijective (Q8).

> [!PIEGE]
> Ne pas confondre l'indice `L[i]` (nombre de valeurs plus petites restantes) et la valeur elle-même : `dispo.pop(L[i])` prend la valeur d'indice `L[i]`, pas la valeur `L[i]`.

#### Compléments de cours — Partie I (inversions, tri à bulles, table d'inversions)

**Inversions et tri à bulles.** Le tri à bulles échange des éléments adjacents désordonnés ; chaque échange fait varier le nombre d'inversions de $\pm 1$ (Q3), de sorte que le nombre total d'échanges jusqu'à la liste triée (0 inversion) égale exactement $\mathrm{inv}(\sigma)$ (Q4). C'est un invariant classique : le tri à bulles « compte » les inversions.

**Table d'inversions.** $\mathrm{Tab}_\sigma[i] = \alpha_i = \#\{j > i : \sigma_j < \sigma_i\}$. Propriétés : $\alpha_i \in \{0,\dots,n-1-i\}$ (Q6), $\alpha_0 = \sigma_0$ (Q7), $\sum_i \alpha_i = \mathrm{inv}(\sigma)$, et $\mathrm{Tab} : S_n \to E_n$ est bijective (Q8) : la donnée des $\alpha_i$ reconstruit $\sigma$ (Q10), $\sigma_i$ étant la valeur d'indice $\alpha_i$ parmi les valeurs non encore utilisées. $|E_n| = n!$ se retrouve ainsi égal à $|S_n|$.

## Partie II — Théorie des automates et des langages rationnels

Cette partie étudie la racine carrée $\sqrt{L} = \{u : uu \in L\}$ d'un langage (Q11–Q12, Q16–Q18) et deux constructions d'automates (Q13, Q14–Q15). **Rappel de cours** : automate déterministe $A = (Q, \Sigma, q_0, F, \delta)$, application étendue $\delta^*$ aux mots avec $\delta^*(q, vw) = \delta^*(\delta^*(q,v), w)$ (admis) ; langages rationnels = clôture de $\emptyset$ et des singletons $\{a\}$ par $\cup$, $\cap$, concaténation et étoile (définition 5) ; théorème 1 : rationnel ssi reconnu par un automate fini déterministe. Par définition 8, $A_{q',F'} = (Q, \Sigma, q', F', \delta)$ a le même graphe que $A$. L'automate de Glushkov d'une expression linéarisée $L'$ a un état par occurrence de lettre plus l'état initial $q_0$, une transition $x \xrightarrow{y} y$ par facteur $xy$ de longueur 2 de $L'$, $\mathrm{Init}(L')$ comme transitions initiales et $\mathrm{Der}(L')$ comme états finaux.

### Q11
> [!INDICATION]
> $u \in \sqrt{L}$ ssi $uu \in a^*b^*$, c'est-à-dire $uu$ ne contient pas le facteur $ba$. Que vaut $u$ si $uu$ ne contient pas $ba$ ?

> [!INDICATION]
> Si $u = a^p b^q$, écrire $uu = a^p b^q a^p b^q$ et discuter selon que $p = 0$ ou $q = 0$.

#### Solution
Si $u$ contient $ba$, alors $uu$ contient $ba$ : $u \notin \sqrt{L}$. Sinon $u = a^p b^q$ et $uu = a^p b^q a^p b^q \in a^*b^*$ ssi $q = 0$ ou $p = 0$. Donc :

$$\boxed{\sqrt{a^*b^*} = a^* \cup b^*}$$

### Q12
> [!INDICATION]
> Caractériser les mots de $b^*a^*b^*$ : ce sont les mots sans facteur $aba$ (au plus un bloc de $a$). Que se passe-t-il si $u$ contient $aba$ ?

> [!INDICATION]
> Si $u = b^i a^j b^k$, écrire $uu$ et discuter selon que $j = 0$ ou $i = k = 0$.

#### Solution
Si $u$ contient $aba$, $uu$ contient $aba$ : $u \notin \sqrt{L}$. Sinon $u = b^i a^j b^k$ et $uu = b^i a^j b^{k+i} a^j b^k$ est dans $b^*a^*b^*$ ssi $j = 0$ ou ($i = 0$ et $k = 0$). Donc :

$$\boxed{\sqrt{b^*a^*b^*} = a^* \cup b^*}$$

### Q13
> [!INDICATION]
> Par définition 8, $L_{q',F'}$ est reconnu par l'automate $(Q, \Sigma, q', F', \delta)$ : mêmes transitions que $A$, nouvel état initial, nouveaux états finaux.

#### Solution
$$\boxed{A_{3,\{1\}} = (Q,\ \Sigma,\ 3,\ \{1\},\ \delta)}$$

Sur le graphe de $A$, on déplace la flèche initiale sur l'état 3 et on marque l'état 1 seul final. (Le graphe de la figure est partiellement illisible dans la source texte ; la construction ne dépend pas des transitions exactes.)

### Q14
> [!INDICATION]
> Linéarisé : numéroter les occurrences des lettres de l'expression de gauche à droite, chacune avec son propre indice.

> [!INDICATION]
> Premiers de longueur 1 : première lettre de tout mot de $L'$ (regarder le début de l'expression). Derniers : dernière lettre (regarder la fin : $b_3 a_4^*$). Facteurs de longueur 2 : parcourir l'expression en listant, pour chaque lettre, ce qui peut suivre.

> [!INDICATION]
> Automate de Glushkov : un état par lettre linéarisée, plus $q_0$ ; transition $x \xrightarrow{y} y$ pour chaque facteur $xy$ de longueur 2 ; état initial $q_0$ avec transition vers $\mathrm{Init}(L')$ ; états finaux = $\mathrm{Der}(L')$.

#### Solution
L'expression $a(a + ba^*b)^*ba^*$ se linéarise en numérotant les occurrences de gauche à droite :

$$L' = a_1\,(a_2 + b_1 a_3^* b_2)^*\, b_3\, a_4^*$$

Tout mot de $L'$ commence par $a_1$ et se termine par $b_3$ ou $a_4$ :

$$\boxed{\mathrm{Init}(L') = \{a_1\}}$$

$$\boxed{\mathrm{Der}(L') = \{b_3, a_4\}}$$

Facteurs de longueur 2 (en parcourant l'expression) : après $a_1$ : $a_2, b_1, b_3$ ; après $a_2$ : $a_2, b_1, b_3$ ; après $b_1$ : $a_3$ ; après $a_3$ : $a_3, b_2$ ; après $b_2$ : $a_2, b_1, b_3$ ; après $b_3$ : $a_4$ ; après $a_4$ : $a_4$. D'où 14 couples, et l'automate de Glushkov $G$ à 8 états ($q_0$ + 7 lettres) :

| depuis | étiquette | arrivée |
|---|---|---|
| $q_0$ | $a_1$ | $a_1$ |
| $a_1$ | $a_2$, $b_1$, $b_3$ | $a_2$, $b_1$, $b_3$ |
| $a_2$ | $a_2$, $b_1$, $b_3$ | $a_2$, $b_1$, $b_3$ |
| $b_1$ | $a_3$ | $a_3$ |
| $a_3$ | $a_3$, $b_2$ | $a_3$, $b_2$ |
| $b_2$ | $a_2$, $b_1$, $b_3$ | $a_2$, $b_1$, $b_3$ |
| $b_3$ | $a_4$ | $a_4$ |
| $a_4$ | $a_4$ | $a_4$ |

États finaux : $b_3$ et $a_4$ ; état initial : $q_0$.

> [!PIEGE]
> Le dernier $ba^*$ de l'expression est **obligatoire** : tout mot se termine par $b_3 a_4^k$, donc un mot ne peut pas se terminer par $a_2$ ou $b_2$ — ne pas les mettre dans $\mathrm{Der}(L')$.

### Q15
> [!INDICATION]
> Un automate est déterministe si chaque état a au plus une transition sortante par lettre. Vérifier cette propriété sur chaque état de $G$ ; que devient la construction par sous-ensembles ?

#### Solution
Chaque état de $G$ a des transitions sortantes d'étiquettes toutes distinctes ($a_1$, $a_2$, $b_2$ ont chacune les trois étiquettes $a_2, b_1, b_3$ ; $a_3$ a $a_3, b_2$ ; etc.). $G$ est donc **déjà déterministe** ; la déterminisation par sous-ensembles ne produit que des singletons :

$$\boxed{\text{l'automate déterminisé est $G$ lui-même (8 états)}}$$

> [!METHODE]
> L'automate de Glushkov n'est pas toujours déterministe ; ici, chaque position est suivie de lettres distinctes, ce qui rend $G$ déterministe « gratuitement ».

### Q16
> [!INDICATION]
> Écrire $\delta^*(q_0, uu)$ grâce à la propriété admise $\delta^*(q, vw) = \delta^*(\delta^*(q,v), w)$, avec $v = w = u$.

> [!INDICATION]
> Poser $q = \delta^*(q_0, u)$ ; exprimer « $uu$ accepté » et « $q = \delta^*(q_0,u)$ » avec les langages $L_{q,F}$ et $L_{q_0,\{q\}}$.

#### Solution
$$\delta^*(q_0, uu) = \delta^*(\delta^*(q_0, u), u)$$

Avec $q = \delta^*(q_0, u)$ : $uu \in L$ ssi $\delta^*(q, u) \in F$ ssi $u \in L_{q,F}$, et $q = \delta^*(q_0,u)$ ssi $u \in L_{q_0,\{q\}}$. D'où :

$$\boxed{u \in \sqrt{L} \iff \exists q \in Q,\ u \in L_{q_0,\{q\}} \cap L_{q,F}}$$

### Q17
> [!INDICATION]
> D'après Q16, $\sqrt{L}$ s'écrit comme une union finie (sur $q \in Q$) d'intersections de langages reconnus par des automates finis.

> [!INDICATION]
> Conclure avec le théorème 1 (reconnu par automate fini déterministe = rationnel) et la définition 5 (stabilité par $\cap$ et $\cup$ finie).

#### Solution
$$\sqrt{L} = \bigcup_{q \in Q} \left( L_{q_0,\{q\}} \cap L_{q,F} \right)$$

Chaque $L_{q_0,\{q\}}$ et $L_{q,F}$ est reconnu par un automate fini déterministe ($A_{q_0,\{q\}}$, $A_{q,F}$), donc est rationnel (théorème 1) ; les rationnels sont stables par intersection et union finie (définition 5), et $Q$ est fini. Donc :

$$\boxed{\sqrt{L} \text{ est rationnel}}$$

> [!METHODE]
> Pour montrer qu'un langage construit à partir de rationnels est rationnel : l'écrire avec $\cup$, $\cap$, concaténation, étoile à partir de langages reconnus par des automates, puis invoquer le théorème 1 + la définition 5. Ici, l'astuce est l'union sur les états $q$ (Q16).

#### Compléments de cours — Partie II (automates, rationnels, racine carrée, Glushkov)

**Modification d'un automate.** $A_{q',F'} = (Q, \Sigma, q', F', \delta)$ a le même graphe que $A$ : $L_{q',F'}$ est l'ensemble des mots qui mènent de $q'$ à un état de $F'$ (Q13). C'est l'ingrédient qui permet d'exprimer la racine carrée (Q16) : lire $uu$ en deux fois, en passant par l'état intermédiaire $q = \delta^*(q_0, u)$.

**Racine carrée.** $\sqrt{L} = \{u : uu \in L\}$ et $L^2 = \{uu : u \in L\}$. On a toujours $\sqrt{L^2} \subset L$ (Q18) ; en revanche $\sqrt{L}$ n'est pas en général inclus dans $L$ (exemples Q11–Q12). Si $L$ est rationnel, $\sqrt{L}$ l'est aussi (Q17) : $\sqrt{L} = \bigcup_{q \in Q} (L_{q_0,\{q\}} \cap L_{q,F})$, union finie d'intersections de rationnels.

**Automate de Glushkov.** Pour une expression rationnelle, on linéarise (une lettre distincte par occurrence, Q14), puis $G$ a un état par lettre occurrence plus $q_0$ ; transitions $x \xrightarrow{y} y$ pour chaque facteur $xy$ de longueur 2 d'un mot de $L'$ ; initial $q_0 \xrightarrow{a} a$ pour $a \in \mathrm{Init}(L')$ ; finaux $\mathrm{Der}(L')$. $G$ reconnaît $L$ et a au plus $|L'| + 1$ états ; il n'est pas toujours déterministe (Q15 : ici il l'est, car chaque position est suivie de lettres distinctes), et on le déterminise par sous-ensembles si besoin.

### Q18
> [!INDICATION]
> $u \in \sqrt{L^2}$ signifie $uu \in L^2 = \{vv : v \in L\}$ : il existe $v \in L$ avec $uu = vv$. Que peut-on en déduire sur $u$ et $v$ ?

#### Solution
De $uu = vv$ : $2|u| = 2|v|$ donc $|u| = |v|$, puis en comparant les $|u|$ premiers caractères, $u = v \in L$. Donc :

$$\boxed{\sqrt{L^2} \subset L}$$

## Partie III — Algorithmique des mots sans facteur carré

Cette partie construit en OCaml des fonctions sur les listes de lettres (Q19–Q20), teste l'algorithme naïf de détection de répétitions (Q21–Q28), puis présente l'algorithme de Main-Lorentz (Q29–Q37). **Rappel de cours** : un mot $w = w_0 \dots w_{n-1}$ a pour longueur $|w| = n$ ; $w[i,j]$ est le facteur $w_i \dots w_j$ ($\varepsilon$ si $j < i$) ; $w$ est un carré s'il existe $x$ avec $w = xx$ ; une répétition est un facteur carré non vide. $\mathrm{lcp}(u,v)$ (resp. $\mathrm{lcs}(u,v)$) est le plus long préfixe (resp. suffixe) commun. En OCaml, une liste de lettres se représente par `'a list` ; la récursion structurelle (`match l with [] -> ... | t :: q -> ...`) est le ressort standard. **Complexités** : comparer deux listes de longueur $m$ coûte au plus $m$ comparaisons d'éléments ; l'algorithme 2 (table `pref`) coûte $O(|u|)$ comparaisons de caractères.

### Q19
> [!INDICATION]
> Récursion structurelle sur la liste : le cas `[]` vaut 0, le cas `t :: q` ajoute 1 à la longueur de `q`.

#### Solution
```ocaml
let rec longueur l =
  match l with
  | [] -> 0
  | _ :: q -> 1 + longueur q
```

### Q20
> [!INDICATION]
> Deux compteurs à faire décroître dans la récursion : d'abord sauter `k` éléments sans rien prendre, puis prendre `lg` éléments.

#### Solution
```ocaml
let rec sous_liste l k lg =
  match l with
  | [] -> []
  | t :: q ->
      if k > 0 then sous_liste q (k - 1) lg
      else if lg > 0 then t :: sous_liste q 0 (lg - 1)
      else []
```

### Q21
> [!INDICATION]
> Chercher un facteur de la forme $xx$ avec $x \neq \varepsilon$ : commencer par les facteurs de longueur 2 (deux lettres égales consécutives), puis de longueur 4, etc.

#### Solution
1. `aabfa` : contient $aa$ → **oui** ;
2. `abfdanq` : lettres toutes distinctes → **non** ;
3. `ababa` : contient $abab = (ab)^2$ → **oui** ;
4. `avba` : aucun facteur carré (facteurs de longueur 2 tous distincts, `avba` $= av\cdot ba$ avec $av \neq ba$) → **non**.

### Q22
> [!INDICATION]
> Avec deux lettres, examiner les quatre premières lettres de $w$ : ou bien deux consécutives sont égales, ou bien elles alternent strictement.

> [!INDICATION]
> Dans le cas alterné, $w_0 w_1 w_2 w_3 = (w_0 w_1)^2$ ; dans l'autre cas, $w_i w_{i+1} = x^2$ avec $|x| = 1$. Et si $w$ n'a qu'une seule lettre ?

#### Solution
Si $w$ n'utilise qu'une lettre, $w = a^n$ contient $aa$ dès que $n \geq 2$. Sinon, sur $\{a,b\}$, prenons $w_0 w_1 w_2 w_3$. Si $w_i = w_{i+1}$ pour un $i \in \{0,1,2\}$, le facteur $w_i w_{i+1}$ est un carré. Sinon $w_0 \neq w_1$, $w_1 \neq w_2$, $w_2 \neq w_3$, ce qui force $w_2 = w_0$ et $w_3 = w_1$ : le facteur $w_0 w_1 w_2 w_3 = (w_0 w_1)^2$ est un carré. Dans tous les cas, $w$ contient une répétition dès que $|w| \geq 4$.

> [!METHODE]
> Sur un alphabet de taille $k$, tout mot assez long contient un carré (pigeonhole) ; ici $k = 2$ et 4 lettres suffisent.

### Q23
> [!INDICATION]
> $w$ est un carré ssi $|w|$ est pair et les deux moitiés de $w$ sont égales ; utiliser `longueur` et `sous_liste` (Q19–Q20).

#### Solution
```ocaml
let estCarre w =
  let n = longueur w in
  if n mod 2 <> 0 then false
  else
    let m = n / 2 in
    sous_liste w 0 m = sous_liste w m m
```

### Q24
> [!INDICATION]
> Compter uniquement les comparaisons de lettres : `longueur` et `sous_liste` n'en font aucune ; l'égalité de deux listes de longueur $m$ en fait au plus $m$. Quelle est la valeur de $m$ ici ?

#### Solution
Seule `sous_liste w 0 m = sous_liste w m m` compare des lettres : deux listes de longueur $m = n/2$, soit au plus $\lfloor n/2 \rfloor$ comparaisons :

$$\boxed{O(n) \text{ comparaisons de lettres}}$$

> [!PIEGE]
> La question porte sur les **comparaisons de lettres**, pas sur le coût total : les appels à `longueur` et `sous_liste` sont en $O(n)$ opérations structurelles mais 0 comparaison de lettres.

### Q25
> [!INDICATION]
> Faire glisser une fenêtre de longueur $2m$ sur $w$ (de la position 0 jusqu'à $n - 2m$) et tester à chaque fois si la fenêtre est un carré avec `estCarre`.

> [!INDICATION]
> Implémenter le glissement en appelant récursivement sur le suffixe `sous_liste w 1 (n - 1)` ; s'arrêter quand la fenêtre dépasse la fin du mot.

#### Solution
```ocaml
let rec contientRepetitionAux w m =
  let n = longueur w in
  if n < 2 * m then false
  else
    estCarre (sous_liste w 0 (2 * m))
    || contientRepetitionAux (sous_liste w 1 (n - 1)) m
```

### Q26
> [!INDICATION]
> Si $xx$ est un facteur de $w$, comparer les longueurs : $2|x| = |xx| \leq |w|$.

#### Solution
$2|x| \leq n$ donne $|x| \leq n/2$, et comme $|x|$ est entier :

$$\boxed{|x| \leq \lfloor n/2 \rfloor}$$

### Q27
> [!INDICATION]
> D'après Q26, il suffit de tester les $m$ de 1 à $\lfloor n/2 \rfloor$ avec `contientRepetitionAux` ; écrire une boucle récursive auxiliaire sur $m$. Pourquoi démarre-t-on à $m = 1$ ?

#### Solution
Une répétition exige $x \neq \varepsilon$ (définition 12), donc $m \geq 1$. En OCaml, `n / 2` est la division entière ($\lfloor n/2 \rfloor$) :

```ocaml
let contientRepetition w =
  let n = longueur w in
  let rec aux m =
    if m > n / 2 then false
    else contientRepetitionAux w m || aux (m + 1)
  in
  aux 1
```

### Q28
> [!INDICATION]
> Pour $m$ fixé, combien de fenêtres de longueur $2m$ sont examinées, et quel coût (en comparaisons de lettres) pour chacune ?

> [!INDICATION]
> Sommer sur $m$ de 1 à $\lfloor n/2 \rfloor$ et évaluer l'ordre de grandeur de la somme.

#### Solution
Pour $m$ fixé : $n - 2m + 1$ fenêtres, chacune testée en au plus $m$ comparaisons (Q24). Total au plus :

$$\sum_{m=1}^{\lfloor n/2 \rfloor} m\,(n - 2m + 1) \sim \frac{n^3}{24}$$

$$\boxed{O(n^3) \text{ comparaisons de caractères}}$$

> [!PIEGE]
> Ne pas oublier que `contientRepetitionAux` teste **toutes les fenêtres** de longueur $2m$ (coût $m$ chacune), pas une seule : d'où le facteur $n - 2m + 1$, puis la somme sur $m$ qui donne le $n^3$.

### Q29
> [!INDICATION]
> Comparer $u$ et $v$ lettre à lettre jusqu'à la première différence ; le lcp est le préfixe commun.

#### Solution
$u = abababaa$, $v = ababaaa$ : les 5 premières lettres coïncident ($ababa$), la 6e diffère ($b$ vs $a$) :

$$\boxed{\mathrm{lcp}(u, v) = ababa \ \text{(longueur 5)}}$$

### Q30
> [!INDICATION]
> Sens direct : si $u = u'ww'$, $v = w''v''$ avec $w = w'w'' \neq \varepsilon$, choisir $i = |u| - |w|$ et minorer séparément $\mathrm{lcp}(u[i,|u|-1], v)$ et $\mathrm{lcs}(u[0,i-1], u)$ en fonction de $|w'|$ et $|w''|$.

> [!INDICATION]
> Sens réciproque : poser $m = |u|-i$, $a = \mathrm{lcp}(u[i,|u|-1], v)$, $b = \mathrm{lcs}(u[0,i-1], u)$ avec $a + b \geq m$ ; distinguer $b \geq m$ et $b < m$, et exhiber le carré dans chaque cas (penser au suffixe $C$ de longueur $b$ et au préfixe de $v$ de longueur $a$).

#### Solution
**Sens direct.** Avec $i = |u| - |w|$, on a $u = u'w'w''w'$, donc $u[i,|u|-1] = w''w'$ et $u[0,i-1] = u'w'$. Alors $\mathrm{lcp}(u[i,|u|-1], v) = \mathrm{lcp}(w''w', w''v'') \geq |w''|$ et $\mathrm{lcs}(u[0,i-1], u) \geq |w'|$ (les deux mots se terminent par $w'$), d'où la somme $\geq |u| - i$ puisque $|w'| + |w''| = |w| = |u| - i$.

**Sens réciproque.** Soit $i$ avec $a + b \geq m$. Notons $A = u[i,|u|-1]$. Si $b \geq m$, le suffixe de longueur $m$ de $u[0,i-1]$ égale $A$, donc $u[i-m,i-1] = A$ et $u$ contient le carré $AA$. Si $b < m$, posons $t = m - b \leq a$ ; le suffixe $C$ de $u$ de longueur $b$ vérifie $C = u[i-b,i-1] = u[|u|-b,|u|-1]$, on écrit $A = A'C$ avec $|A'| = t$, et comme $t \leq a$, $v$ commence par $A'$ : $uv$ contient $(CA')^2$ en position $i-b$, de demi-longueur $m$, centré en $|u|-b \leq |u|$. Dans les deux cas, $uv$ contient un carré centré sur $u$.

> [!METHODE]
> C'est le lemme fondamental de Main-Lorentz : un carré qui chevauche la coupe $u|v$ se détecte en $O(1)$ par couple $(i, \text{tables})$, grâce à $\mathrm{lcs}(u[0,i-1], u) + \mathrm{lcp}(u[i,|u|-1], v) \geq |u| - i$. L'astuce du sens direct est le choix $i = |u| - |w|$.

### Q31
> [!INDICATION]
> $\mathrm{pref}_u[i] = \mathrm{lcp}(u[i,|u|-1], u)$ : comparer le suffixe de $u$ commençant en $i$ avec $u$ ; $\mathrm{pref}_{u,v}[i] = \mathrm{lcp}(u[i,|u|-1], v)$ : comparer ce même suffixe avec $v$.

#### Solution
Avec $u = aabbba$ et $v = abbaab$, on trouve lettre à lettre :

$$\boxed{\mathrm{pref}_u = [6,\ 1,\ 0,\ 0,\ 0,\ 1]}$$

$$\boxed{\mathrm{pref}_{u,v} = [1,\ 3,\ 0,\ 0,\ 0,\ 1]}$$

### Q32
> [!INDICATION]
> Dérouler l'algorithme 2 en conservant le couple $(f, g)$ courant : à chaque $i$, déterminer dans quelle branche on tombe ($i < g$ et $\mathrm{pref}[i-f] < g-i$, ou $> g-i$, ou sinon avec la boucle `tant que`).

> [!INDICATION]
> Ici $u = aaabaaabaaab$ a pour motif $aaab$ ; après le « grand » calcul en $i = 4$ (qui pousse $g$ à 12), les suivants se lisent dans le tableau par $\mathrm{pref}[i-f]$ vs $g-i$.

#### Solution
| $i$ | $f$ | $g$ | $\mathrm{pref}[i]$ |
|---|---|---|---|
| 0 | — | 0 | 12 |
| 1 | 1 | 3 | 2 |
| 2 | 1 | 3 | 1 |
| 3 | 3 | 3 | 0 |
| 4 | 4 | 12 | 8 |
| 5 | 4 | 12 | 2 |
| 6 | 4 | 12 | 1 |
| 7 | 4 | 12 | 0 |
| 8 | 4 | 12 | 4 |
| 9 | 4 | 12 | 2 |
| 10 | 4 | 12 | 1 |
| 11 | 4 | 12 | 0 |

$$\boxed{\mathrm{pref} = [12,\ 2,\ 1,\ 0,\ 8,\ 2,\ 1,\ 0,\ 4,\ 2,\ 1,\ 0]}$$

> [!PIEGE]
> La troisième branche (sinon) est aussi celle du cas $i < g$ et $\mathrm{pref}[i-f] = g-i$ : elle relance la boucle `tant que` à partir de $g$, ce qui fait la linéarité de l'algorithme. Ne pas oublier de mettre à jour $(f, g) \leftarrow (i, \max(g, i))$ dans cette branche.

### Q33
> [!INDICATION]
> Un suffixe commun de $u[0,i]$ et de $u$ devient un préfixe commun après renversement des deux mots : appliquer l'algorithme 2 au mot renversé, puis retourner le tableau.

#### Solution
$$\mathrm{suff}_u[i] = \mathrm{pref}_{\mathrm{rev}(u)}[\,|u|-1-i\,]$$

```ocaml
let suff u =
  let n = longueur u in
  let ru = renverse u in
  let p = algorithme2 ru in           (* algorithme 2 appliqué à ru *)
  let s = Array.make n 0 in
  for i = 0 to n - 1 do
    s.(i) <- p.(n - 1 - i)
  done;
  s
```

### Q34
> [!INDICATION]
> Traduire la condition de Q30 avec les tables : $\mathrm{lcp}(u[i,|u|-1], v) = \mathrm{pref}_{u,v}[i]$ et $\mathrm{lcs}(u[0,i-1], u) = \mathrm{suff}_u[i-1]$ (avec $\mathrm{suff}_u[-1] = 0$ pour $i = 0$) ; il reste à tester s'il existe $i$ avec la somme $\geq |u| - i$.

#### Solution
```ocaml
let carre_centre_sur_u u v =
  let n = longueur u in
  let puv = tabpref u v in            (* donné, O(|u|) comparaisons *)
  let su  = suff u in                 (* Q33 *)
  let rec test i =
    if i >= n then false
    else
      let b = if i = 0 then 0 else su.(i - 1) in
      b + puv.(i) >= n - i || test (i + 1)
  in
  test 0
```

### Q35
> [!INDICATION]
> Additionner les coûts : `tabpref` est en $O(|u|)$ (admis), `suff` en $O(|u|)$ (Q33), et la boucle `test` parcourt $|u|$ indices en temps constant chacun.

#### Solution
$$\boxed{O(|u|) \text{ comparaisons de caractères}}$$

> [!METHODE]
> C'est tout l'intérêt des tables de préfixes : tester **tous** les centres $i$ possibles en temps linéaire au total, au lieu de recalculer chaque lcp/lcs.

### Q36
> [!INDICATION]
> Diviser pour régner : couper $w$ en deux moitiés $u$ et $v$ ; une répétition de $w$ est entièrement dans $u$, entièrement dans $v$, ou traverse la coupe — auquel cas c'est un carré centré sur $u$ ou sur $v$ dans $uv$.

> [!INDICATION]
> Écrire la récursion avec `sous_liste` pour extraire les deux moitiés, et appeler Q34 plus sa version symétrique (carré centré sur $v$ : $\exists j,\ \mathrm{lcs}(v[0,j-1], u) + \mathrm{lcp}(v, v[j,|v|-1]) \geq |v| - j$).

#### Solution
```ocaml
let rec main_lorentz w =
  let n = longueur w in
  if n < 2 then false
  else
    let m = n / 2 in
    let u = sous_liste w 0 m in
    let v = sous_liste w m (n - m) in
    main_lorentz u
    || main_lorentz v
    || carre_centre_sur_u u v
    || carre_centre_sur_v u v
```

Toute répétition $xx$ de $w$ a son centre dans $u$ ou dans $v$ si elle traverse la coupe : elle est alors détectée par l'un des deux tests de carrés centrés (Q30 et son symétrique). Réciproquement, tout carré centré détecté est bien un facteur de $w$. L'algorithme est donc correct.

### Q37
> [!INDICATION]
> Écrire la récurrence sur le coût $T(n)$ : deux appels récursifs sur des moitiés, plus le coût des tables et des tests au nœud courant (Q35).

> [!INDICATION]
> Résoudre la récurrence (arbre de récursion : combien de niveaux, quel coût par niveau ?).

#### Solution
Au nœud racine, les tables `pref`/`suff` pour $u$ et $v$ coûtent $O(|u| + |v|) = O(n)$ comparaisons (Q35), d'où :

$$T(n) = 2\,T(n/2) + O(n)$$

L'arbre de récursion a $\log_2 n$ niveaux, chacun de coût total $O(n)$ :

$$\boxed{T(n) = O(n \log n) \text{ comparaisons de caractères}}$$

> [!METHODE]
> Main-Lorentz bat l'algorithme naïf $O(n^3)$ (Q28) d'un facteur $n^2/\log n$ : la détection des carrés qui traversent la coupe passe de $O(n^2)$ (toutes les positions × longueur) à $O(n)$ grâce aux tables de préfixes.

#### Compléments de cours — Partie III (carrés, lcp/lcs, Main-Lorentz)

**Carrés et répétitions.** $w$ est un carré s'il existe $x$ avec $w = xx$ (Q23) ; une répétition est un facteur carré non vide (définition 12). Toute répétition $xx$ d'un mot de longueur $n$ vérifie $|x| \leq \lfloor n/2 \rfloor$ (Q26), ce qui borne les longueurs à tester dans l'algorithme naïf (Q27–Q28, $O(n^3)$ comparaisons).

**lcp, lcs et tables de préfixes.** $\mathrm{lcp}(u,v)$ = plus long préfixe commun, $\mathrm{lcs}(u,v)$ = plus long suffixe commun. La table $\mathrm{pref}_u[i] = \mathrm{lcp}(u[i,|u|-1], u)$ se calcule par l'algorithme 2 en $O(|u|)$ comparaisons (Q32 : déroulé pas à pas) ; $\mathrm{pref}_{u,v}[i] = \mathrm{lcp}(u[i,|u|-1], v)$ se calcule de même (fonction `tabpref` admise) ; $\mathrm{suff}_u[i] = \mathrm{lcs}(u[0,i], u)$ s'obtient en appliquant l'algorithme 2 au mot renversé (Q33).

**Lemme des carrés centrés (Q30).** $uv$ contient un carré centré sur $u$ ssi $\exists i \in \{0,\dots,|u|-1\}$ tel que $\mathrm{lcs}(u[0,i-1], u) + \mathrm{lcp}(u[i,|u|-1], v) \geq |u| - i$. Avec les tables, chaque $i$ se teste en $O(1)$, donc tous les centres en $O(|u|)$ (Q34–Q35). C'est ce lemme qui rend le « diviser pour régner » de Main-Lorentz linéaire par niveau, d'où $T(n) = O(n \log n)$ (Q36–Q37).

## Bilan

**Méthodes à retenir**

- **Inversions et tri à bulles** : un échange adjacent d'éléments désordonnés fait baisser le nombre d'inversions d'exactement 1 (Q3) → comptage par `nombre_inversions` (Q4). La table d'inversions $\alpha_i = \#\{j>i : \sigma_j < \sigma_i\}$ caractérise la permutation : $\mathrm{Tab} : S_n \to E_n$ bijective (Q6–Q8), ce qui donne les conversions Python (Q9–Q10) — $\sigma_i$ = valeur d'indice $\alpha_i$ parmi les valeurs restantes.
- **Automates et rationnels** : $A_{q',F'}$ = même graphe, initial/fineaux changés (Q13) ; racine carrée $\sqrt{L} = \bigcup_{q \in Q}(L_{q_0,\{q\}} \cap L_{q,F})$ (Q16), d'où la stabilité des rationnels par $\sqrt{\phantom{L}}$ (Q17) et $\sqrt{L^2} \subset L$ (Q18). Automate de Glushkov : linéarisé, $\mathrm{Init}$/Der/Trans (facteurs de longueur 2), un état par lettre (Q14) ; vérifier s'il est déjà déterministe (Q15).
- **Mots sans facteur carré** : définitions (carré, facteur, répétition) et fonctions de base OCaml `longueur`, `sous_liste` (Q19–Q20) ; borne $|x| \leq \lfloor n/2 \rfloor$ (Q26) ; algorithme naïf $O(n^3)$ (Q25–Q28) ; Main-Lorentz $O(n \log n)$ (Q36–Q37) fondé sur le lemme des carrés centrés (Q30) et les tables $\mathrm{pref}_{u,v}$, $\mathrm{suff}_u$ calculées en $O(|u|)$ par l'algorithme 2 (Q31–Q35).

**Pré-requis à revoir** : récursion et complexité en Python/OCaml ; automates déterministes, $\delta^*$, langages rationnels et théorème 1 ; expressions rationnelles, linéarisé, automate de Glushkov ; lcp/lcs, table `pref` (algorithme 2), diviser pour régner et théorème maître.

**Questions classiques transposables à d'autres sujets** : Q3 (effet d'un échange adjacent), Q8 (bijection par reconstruction + cardinaux), Q11–Q12 (racine carrée d'expressions simples), Q16–Q17 (clôture des rationnels, union sur les états), Q22 (pigeonhole sur 2 lettres), Q30 (lemme lcp/lcs des carrés centrés), Q32 (déroulé d'algorithme avec état courant $(f,g)$), Q36–Q37 (récurrence $T(n) = 2T(n/2) + O(n)$).

**Limites** : le graphe de l'automate $A$ de la partie II est illisible dans l'extraction texte ; seule Q13 y fait référence, et sa réponse (initial 3, final $\{1\}$, mêmes transitions) ne dépend pas des transitions exactes. Les caractères de contrôle de la source (à la place de $*$, $\sqrt{\phantom{L}}$, $\cap$, $\subset$, $\lfloor\ \rfloor$) ont été décodés ; la revue détaille ces points.
