# CCINP MP — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2022 (épreuve mutualisée avec E3A-Polytech, MP7IN ; **durée 4 h**, calculatrices interdites). Trois parties indépendantes, **41 questions** :

- **Partie I — Automates (Q1–Q6)** : on « augmente » un automate fini non déterministe $A = (Q, \Sigma, I, \delta, F)$ d'un sous-ensemble d'états $O$ et l'on s'intéresse aux calculs « réussis au seuil $s$ » : toute fenêtre de $s+1$ états consécutifs doit rencontrer $O$. Notions mobilisées : automates finis non déterministes, langages, produits cartésiens d'ensembles d'états, preuve d'égalité de langages par invariant.
- **Partie II — Autour des tas (Q7–Q19, Python — Informatique Pour Tous)** : arbres enracinés codés par couples `(racine, liste des fils)`, arbres binomiaux (définition récursive), tas binomiaux et signatures, insertion avec propagation de retenue. Notions mobilisées : récursivité, listes, tuples, complexité en fonction de $|T|$ (taille, pas longueur de la liste).
- **Partie III — Autour de l'énumération des fractions positives (Q20–Q41, OCaml, fonctionnel uniquement : pas de boucles, pas de références)** : arbre de Calkin-Wilf, parcours en largeur, suite diatomique de Stern, chemins codés par des listes de directions. Notions mobilisées : arithmétique (pgcd, parties entières), récurrence (simple, forte, sur plusieurs indices), types récursifs, listes, bijections et dénombrement.

**Automate de la figure 1** (Q1–Q3) : $Q = \{q_0,q_1,q_2\}$, $\Sigma = \{a,b\}$, $I = \{q_0\}$, $F = \{q_2\}$ ; d'après la figure (extraction texte) : boucles `a` sur les trois états, transitions `b` de $q_0$ vers $q_1$ puis de $q_1$ vers $q_2$ (table : $\delta(q_0,a)=\{q_0\}, \delta(q_0,b)=\{q_1\}, \delta(q_1,a)=\{q_1\}, \delta(q_1,b)=\{q_2\}, \delta(q_2,a)=\{q_2\}, \delta(q_2,b)=\emptyset$), donc $L(A) = a^*\,b\,a^*\,b\,a^*$. **Rappel de cours** : un mot est reconnu s'il existe un calcul de $I$ vers $F$ dont les étiquettes concaténées forment le mot ; ici chaque lettre a au plus un successeur, donc à chaque mot correspond au plus un calcul.

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 minutes par question en moyenne — avancer sans s'arrêter, et soigner la rédaction (clarté, précision, concision exigées par l'énoncé). Les questions de code (Q7, Q8, Q10, Q12, Q15, Q16, Q23, Q24, Q33, Q37–Q39) et les questions de calcul direct (Q1, Q3, Q14, Q20, Q27, Q32) rapportent vite des points : **questions abordables à ne pas manquer** : Q1–Q4, Q7–Q11, Q13–Q15, Q20–Q24, Q26, Q27, Q31–Q33. Les démonstrations plus délicates (Q6, Q22, Q25, Q28, Q29, Q34, Q41) demandent une récurrence bien posée.

**Limite de la source** : la figure 1 est partiellement illisible dans l'extraction texte ; la table de transitions retenue est la lecture cohérente avec les énoncés de Q1–Q3 (réponses fermées simples) ; la limite est signalée dans la revue. Les figures 2 et 3 (Partie II) sont décrites en texte dans les solutions.

## Partie I — Automates

**Rappel de cours.** Un automate fini non déterministe est $A = (Q, \Sigma, I, \delta, F)$ avec $\delta : Q \times \Sigma \to \mathcal{P}(Q)$. Un calcul est une suite d'états $q_0 \cdots q_n$ telle que $q_{i+1} \in \delta(q_i, a_i)$ ; le mot $a_0 \cdots a_{n-1}$ est reconnu si $q_0 \in I$ et $q_n \in F$. Ici, « calcul réussi au seuil $s$ » ajoute la condition iii) : pour tout $i$ tel que $i + s \leq n$, la fenêtre $\{q_i, \dots, q_{i+s}\}$ rencontre $O$ — autrement dit, **aucun bloc de $s+1$ états consécutifs n'est entirely hors de $O$**, ou encore tout bloc maximal d'états hors de $O$ a une longueur $\leq s$. Cette reformulation est la clé de Q4, Q5 et Q6.

### Q1
> [!INDICATION]
> Avec $O = \{q_0\}$ au seuil 2, toute fenêtre de 3 états consécutifs doit contenir $q_0$. Se demander : une fois qu'on a quitté $q_0$ (par un `b`), peut-on retrouver $q_0$ ?

> [!INDICATION]
> Si le calcul contient trois états consécutifs hors de $q_0$ après le départ, il échoue. Quelles longueurs de calcul terminant en $q_2$ restent possibles ?

#### Solution
Un calcul réussi au seuil 2 pour $O = \{q_0\}$ doit rencontrer $q_0$ dans toute fenêtre de 3 états consécutifs ; comme on ne revient jamais en $q_0$ après l'avoir quitté (aucune transition n'y entre), le calcul doit s'achever au premier $q_2$ atteint, c'est-à-dire avec le mot $a^i\,b\,b$ :

$$\boxed{L_2(A_{\{q_0\}}) = \{a^i\,b^2 : i \in \mathbb{N}\} = a^*\,b\,b}$$

> [!METHODE]
> Pour lire $L_s(AO)$ sur un petit automate : lister les calculs de $I$ vers $F$ (ici $a^i b a^j b a^k$), puis appliquer la condition des fenêtres à la suite des états, en traduisant « toute fenêtre de $s+1$ états rencontre $O$ » par des inégalités sur les indices des états de $O$.

### Q2
> [!INDICATION]
> Écrire le calcul associé à un mot $a^i b a^j b a^k$ de $L(A)$ : quels sont les indices des états égaux à $q_1$ ?

> [!INDICATION]
> Au seuil 2 avec $O = \{q_1\}$ : la fenêtre des indices 0,1,2 doit contenir un $q_1$ (borne sur $i$), et la dernière fenêtre de 3 états doit contenir le dernier $q_1$ (borne sur $k$). Les écarts entre $q_1$ successifs ne posent pas problème : pourquoi ?

#### Solution
Soit $a^i\,b\,a^j\,b\,a^k$ un mot de $L(A)$ (calcul $q_0^{i+1}\,q_1^{j+1}\,q_2^{k+1}$, longueur $n = i+j+k+2$). Les indices des $q_1$ sont $i+1, \dots, i+j+1$. La fenêtre $\{q_0,q_1,q_2\}$ (indices 0 à 2) doit contenir un indice de $O$ :

$$i + 1 \leq 2 \quad\text{donc}\quad i \leq 1$$

La dernière fenêtre $\{q_{n-2},q_{n-1},q_n\}$ doit contenir un indice de $O$, le dernier étant $i+j+1$ :

$$i + j + 1 \geq n - 2 = i + j + k \quad\text{donc}\quad k \leq 1$$

Les écarts entre indices $q_1$ successifs valent 1, compatibles avec le seuil 2. Réciproquement, si $i \leq 1$ et $k \leq 1$, toute fenêtre de 3 états contient un $q_1$. Donc :

$$\boxed{L_2(A_{\{q_1\}}) = \{a^i\,b\,a^j\,b\,a^k : i \in \{0,1\},\ j \geq 0,\ k \in \{0,1\}\} = (\varepsilon \cup \{a\})\,b\,a^*\,b\,(\varepsilon \cup \{a\})}$$

> [!PIEGE]
> Ne pas oublier la fenêtre initiale (borne sur $i$) : même si le calcul « passe souvent par $q_1$ », un long préfixe de $q_0$ fait échouer les premières fenêtres.

### Q3
> [!INDICATION]
> Avec $O = \emptyset$, aucune fenêtre ne peut rencontrer $O$ : quelles longueurs de calcul restent possibles ? Compter ensuite les mots de cette longueur menant de $q_0$ à $q_2$.

> [!INDICATION]
> Les mots de longueur $n$ menant de $q_0$ à $q_2$ dans cet automate sont exactement ceux qui contiennent deux `b` ; utiliser la formule du bâton de hockey $\sum_{n} \binom{n}{2} = \binom{s}{3}$.

#### Solution
Pour $O = \emptyset$, la condition iii) ne peut être satisfaite par aucune fenêtre ; un calcul est donc réussi ssi il n'existe aucune fenêtre, c'est-à-dire $n \leq s-1$, avec $q_0 \in I$ (automatique) et $q_n \in F = \{q_2\}$. Les mots de longueur $n$ menant de $q_0$ à $q_2$ sont exactement ceux qui comportent deux $b$ (les $a$ ailleurs), soit $\binom{n}{2}$ mots (pour $n \geq 2$). Ainsi :

$$|L_s(A_\emptyset)| = \sum_{n=2}^{s-1} \binom{n}{2} = \binom{s}{3}$$

$$\boxed{|L_s(A_\emptyset)| = \binom{s}{3} = \frac{s(s-1)(s-2)}{6}}$$

(vérifié : $s = 3$ donne 1 mot, « bb » ; $s = 4$ donne 4 mots.)

### Q4
> [!INDICATION]
> Un calcul réussi qui ne passe par aucun état de $O$ ne peut contenir aucune fenêtre de $s+1$ états : que vaut alors sa longueur ? Combien de mots de longueur $\leq s-1$ sur $\{a,b\}$ existe-t-il ?

#### Solution
Un calcul réussi au seuil $s$ ne passant par aucun état de $O$ n'admet aucune fenêtre de $s+1$ états (qui serait dépourvue de $O$), donc sa longueur vérifie $n \leq s-1$. Ce sont des mots de longueur au plus $s-1$ sur $\Sigma = \{a,b\}$, soit au plus :

$$\boxed{\sum_{n=0}^{s-1} 2^n = 2^s - 1 < 2^s \ \text{calculs}}$$

> [!METHODE]
>Dès qu'une condition porte sur « toutes les fenêtres de taille $s+1$ », penser « blocs maximaux » : un calcul évitant $O$ est forcément court (longueur $< s$), donc leur nombre est majoré par $|\Sigma|^s$.

### Q5
> [!INDICATION]
> Traduire la condition iii) sur les indices $i_0 < \dots < i_k$ des états de $O$ : la fenêtre commençant en 0 borne $i_0$ ; la fenêtre commençant en $l-s$ borne $i_k$.

> [!INDICATION]
> Pour l'écart entre deux indices successifs $i_j$ et $i_{j+1}$ : considérer la fenêtre qui commence juste après $i_j$, en $i_j + 1$.

#### Solution
i) La fenêtre $\{q_0, \dots, q_s\}$ doit rencontrer $O$, donc :

$$\boxed{i_0 \leq s}$$

ii) La fenêtre $\{q_{l-s}, \dots, q_l\}$ (qui existe dès que $l \geq s$) doit rencontrer $O$, donc :

$$\boxed{l - s \leq i_k \leq l}$$

iii) Pour $j \in \llbracket 0, k-1 \rrbracket$, la fenêtre $\{q_{i_j+1}, \dots, q_{i_j+1+s}\}$ ne contient pas $q_{i_j}$ et doit rencontrer $O$ ; le prochain indice de $O$ est $i_{j+1}$, d'où :

$$\boxed{i_{j+1} - i_j \leq s + 1}$$

> [!PIEGE]
> L'écart maximal est $s+1$, pas $s$ : avec $O$ aux indices 0 et $s+1$, la fenêtre $[1, s+1]$ rencontre bien $O$ en $s+1$. La fenêtre qui compte est celle qui démarre **après** l'indice $i_j$.

### Q6
> [!INDICATION]
> Il faut « se souvenir » du nombre d'états consécutifs hors de $O$ qu'on vient de lire. Ajouter une seconde composante $j \in \llbracket 0, s \rrbracket$ à chaque état : $Q' = Q \times \llbracket 0, s \rrbracket$, soit $(s+1)p$ états.

> [!INDICATION]
> Transition depuis $(q, j)$ vers $q' \in \delta(q, a)$ : si $q' \in O$, repartir à $j = 0$ ; sinon, passer à $j+1$ si $j < s$, et interdire la transition si $j = s$ (un $(s+1)$-ième état hors de $O$ consécutif). Quels états initiaux et finaux ?

> [!INDICATION]
> Initiaux : $(q, 0)$ si $q \in I \cap O$, $(q, 1)$ si $q \in I \setminus O$. Finaux : tous les $(q, j)$ avec $q \in F$. Justifier par un invariant : $j$ = longueur du suffixe d'états hors de $O$ (tronqué à $s$).

#### Solution
Soit $p = |Q|$. On construit $A_s = (Q_s, \Sigma, I_s, \delta_s, F_s)$ avec :

- $Q_s = Q \times \llbracket 0, s \rrbracket$, de cardinal $(s+1)p$ ;
- $I_s = \{(q, 0) : q \in I \cap O\} \cup \{(q, 1) : q \in I \setminus O\}$ (vide si $s = 0$) ;
- pour $(q, j) \in Q_s$ et $a \in \Sigma$ :

$$\delta_s((q,j), a) = \{(q', 0) : q' \in \delta(q,a) \cap O\} \cup \{(q', j+1) : q' \in \delta(q,a) \setminus O,\ j < s\}$$

- $F_s = F \times \llbracket 0, s \rrbracket$.

**Justification.** Invariant : après lecture d'un préfixe menant à $q$, $A_s$ est dans un état $(q, j)$ où $j$ est la longueur du plus long suffixe du calcul formé d'états hors de $O$ (0 si $q \in O$), dès qu'elle est $\leq s$. Une transition n'est définie que si ce suffixe reste $\leq s$ : un bloc de $s+1$ états hors de $O$ est exactement une fenêtre de $s+1$ états évitant $O$. Un calcul $q_0 \cdots q_n$ est donc accepté ssi $q_0 \in I$, $q_n \in F$ et toute fenêtre de $s+1$ états rencontre $O$ (si $n < s$, il n'y a pas de fenêtre et tout calcul vers $F$ est accepté, ce que permet $j \leq n+1 \leq s$). Donc :

$$\boxed{L(A_s) = L_s(AO)}$$

> [!METHODE]
> Pour reconnaître une contrainte « locale » (fenêtres de taille bornée), on fait de l'automate un **automate à mémoire bornée** : l'état mémorise le nombre d'états consécutifs hors de $O$ depuis le dernier état de $O$. C'est la construction standard de produit avec un compteur borné.

#### Compléments de cours — Partie I (automates et langages)

**Automate fini non déterministe.** $A = (Q, \Sigma, I, \delta, F)$, $\delta(q,a) \subseteq Q$. Un mot $w = a_0 \cdots a_{n-1}$ est reconnu s'il existe $q_0 \in I$, $q_n \in F$ et $q_{i+1} \in \delta(q_i, a_i)$ pour tout $i$. Le langage $L(A)$ est l'ensemble des mots reconnus.

**Produit avec un compteur borné.** Pour imposer que toute fenêtre de $s+1$ états rencontre $O$, on suit en parallèle la longueur du suffixe courant d'états hors de $O$, tronquée à $s$ : états $Q \times \llbracket 0,s\rrbracket$. C'est exactement la construction de Q6.

**Égalité de langages.** Pour montrer $L(A') = L_s(AO)$, on montre les deux inclusions via l'invariant de la construction : un calcul de $A'$ existe ssi le calcul de $A$ correspondant satisfait la condition des fenêtres, avec mêmes états initial et final.

## Partie II — Autour des tas

**Rappel de cours.** Un arbre enraciné non vide est codé par `(r, [t0, ..., tn-1])` (racine, liste ordonnée des fils) ; l'arbre vide est `None`. En Python, un couple se construit par `(r, liste)` et se déconstruit par `a[0]`, `a[1]`. **Arbre binomial d'ordre $k$** (définition 6) : $a_0 = (r, [])$ ; $a_k = (r, [t_0,\dots,t_{n-1}])$ avec $t_{n-1}$ d'ordre $k-1$, $(r, [t_0,\dots,t_{n-2}])$ d'ordre $k-1$, et $\mathrm{Racine}(t_{n-1}) \geq r$. Conséquences : $k$ fils (Q9), $2^k$ nœuds (Q11). **Tas binomial** : liste indicée par l'ordre, case $i$ = `None` ou arbre d'ordre $i$, dernière case non vide. **Complexité en fonction de $|T|$** : utiliser $k = \lfloor \log_2 |T| \rfloor$ (Q14), pas la longueur de la liste.

### Q7
> [!INDICATION]
> Le codage est `(r, liste_des_fils)` pour un arbre non vide et `None` pour l'arbre vide : `Vide` teste `None`, `Racine` et `Fils` lisent les deux composantes du couple.

#### Solution

```python
def Vide(a):
    return a is None

def Racine(a):
    return a[0]

def Fils(a):
    return a[1]
```

### Q8
> [!INDICATION]
> Relire la définition 6 : dans $a_k = (r, [t_0, \dots, t_{n-1}])$, le **dernier** fils $t_{n-1}$ doit avoir une racine $\geq r$, et le reste $(r, [t_0,\dots,t_{n-2}])$ doit être l'autre arbre binomial d'ordre $k-1$.

> [!INDICATION]
> On doit donc choisir comme racine le minimum des deux racines, et adjoindre l'autre arbre en **dernier** fils de la liste.

#### Solution
D'après la définition 6, $a_k = (r, [t_0, \dots, t_{n-1}])$ exige : $t_{n-1}$ arbre binomial d'ordre $k-1$, $(r, [t_0, \dots, t_{n-2}])$ arbre binomial d'ordre $k-1$, et $\mathrm{Racine}(t_{n-1}) \geq r$. On choisit donc pour racine le minimum des deux racines et l'on adjoints l'autre arbre comme dernier fils :

```python
def ArbreBinomial(a1, a2):
    if Racine(a1) <= Racine(a2):
        return (Racine(a1), Fils(a1) + [a2])
    else:
        return (Racine(a2), Fils(a2) + [a1])
```

> [!PIEGE]
> C'est l'arbre de plus **grande** racine qui devient le dernier fils (sa racine doit être $\geq r$) : la racine de l'arbre résultat est le **minimum** des deux racines. (Sur la figure 3 : racine 0, fils 1, 2, 4, avec 4 dernier fils et $4 \geq 0$.)

### Q9
> [!INDICATION]
> Récurrence sur $k$ : au rang $k$, la définition 6 fait apparaître un arbre d'ordre $k-1$ (le « reste » sans le dernier fils), auquel on applique l'hypothèse de récurrence.

#### Solution
Montrons par récurrence sur $k$ que la racine d'un arbre binomial d'ordre $k$ a exactement $k$ fils. Pour $k = 0$, $a_0 = (r, [])$ a 0 fils. Soit $a_k = (r, [t_0, \dots, t_{n-1}])$ d'ordre $k \geq 1$ : par définition, $(r, [t_0, \dots, t_{n-2}])$ est d'ordre $k-1$, donc par hypothèse de récurrence il a $k-1$ fils, soit $n-1 = k-1$, d'où $n = k$.

### Q10
> [!INDICATION]
> Q9 donne l'ordre en fonction du nombre de fils de la racine ; `Fils(a)` renvoie la liste des fils.

#### Solution

```python
def Ordre(a):
    return len(Fils(a))
```

### Q11
> [!INDICATION]
> Récurrence sur $k$ : compter les nœuds de $a_k$ en séparant la racine, les $k-1$ premiers fils (qui forment avec la racine un arbre d'ordre $k-1$) et le dernier fils (d'ordre $k-1$).

#### Solution
Pour $k = 0$ : $|a_0| = 1 = 2^0$. Soit $a_k = (r, [t_0, \dots, t_{k-1}])$ d'ordre $k \geq 1$ : $(r, [t_0, \dots, t_{k-2}])$ et $t_{k-1}$ sont d'ordre $k-1$. Les nœuds de $a_k$ sont la racine, les nœuds des $k-1$ premiers fils (avec la racine, un arbre d'ordre $k-1$ : $2^{k-1}$ nœuds dont la racine, soit $2^{k-1}-1$ hors la racine) et ceux de $t_{k-1}$ ($2^{k-1}$ par hypothèse de récurrence). Au total :

$$|a_k| = 1 + (2^{k-1} - 1) + 2^{k-1} = 2^k$$

### Q12
> [!INDICATION]
> Traduire récursivement la définition 6 : si `a` a `n` fils, le dernier fils doit être un arbre binomial **d'ordre n-1** de racine $\geq$ celle de `a`, et `(Racine(a), fils[:-1])` doit être un arbre binomial. Le test d'ordre se fait avec `Ordre` (Q10).

> [!INDICATION]
> Le cas de base est l'arbre réduit à sa racine (`n = 0`). Que renvoyer pour `None` ?

#### Solution

```python
def EstUnArbreBinomial(a):
    if Vide(a):
        return False
    fils = Fils(a)
    n = len(fils)
    if n == 0:
        return True
    dernier = fils[-1]
    if Vide(dernier) or Racine(dernier) < Racine(a):
        return False
    if not EstUnArbreBinomial(dernier) or Ordre(dernier) != n - 1:
        return False
    return EstUnArbreBinomial((Racine(a), fils[:-1]))
```

> [!PIEGE]
> `None` n'est pas un arbre binomial (définition 6 : arbre **non vide**) : renvoyer `False`. Et ne pas oublier le test `Ordre(dernier) = n-1` : deux arbres d'ordre 0 accolés ne forment pas un arbre d'ordre 1.

### Q13
> [!INDICATION]
> Un tas est un ensemble d'arbres indicés par leur ordre, avec des « trous » (arbres vides) : une liste Python convient, indexée par l'ordre.

#### Solution
Un tas $T = \{a_0, \dots, a_k\}$ est codé par une **liste Python de longueur $k+1$** : `T[i]` vaut `None` (arbre vide) ou un arbre binomial d'ordre $i$ ; en particulier `T[k]` est non vide.

### Q14
> [!INDICATION]
> Chaque arbre non vide d'ordre $i$ contient $2^i$ nœuds (Q11) : la signature $(s_i)$ donne $|T|$ comme un nombre écrit en binaire. Encadrer cette somme (dernier bit = 1).

#### Solution
D'après Q11, avec la signature $(s_0, \dots, s_k)$ :

$$|T| = \sum_{i=0}^{k} s_i\,2^i$$

Comme $s_k = 1$ et $s_i \leq 1$ :

$$2^k \leq |T| \leq \sum_{i=0}^{k} 2^i = 2^{k+1} - 1 < 2^{k+1}$$

Donc :

$$\boxed{k = \lfloor \log_2 |T| \rfloor}$$

> [!METHODE]
> La signature d'un tas binomial est exactement l'écriture binaire de $|T|$ (bit de rang $i$ = case $i$). C'est le principe des représentations binaires des entiers, appliqué aux tailles des arbres.

### Q15
> [!INDICATION]
> Montrer d'abord (récurrence) que dans un arbre binomial construit par `ArbreBinomial`, la racine est le minimum de l'arbre. Le minimum du tas est alors le minimum des racines des arbres non vides.

> [!INDICATION]
> Compter le nombre d'arbres non vides : au plus $k+1$, et exprimer $k$ en fonction de $|T|$ (Q14).

#### Solution
Dans un arbre binomial, la racine est le minimum de l'arbre (récurrence : racine = min des deux racines des deux sous-arbres, qui sont leurs minima). Le minimum du tas est donc le minimum des racines des arbres non vides :

```python
def MinimumTas(T):
    m = None
    for a in T:
        if not Vide(a):
            r = Racine(a)
            if m is None or r < m:
                m = r
    return m
```

**Complexité** : au plus $k+1$ arbres non vides, avec $k = \lfloor \log_2 |T| \rfloor$, donc $O(k+1) = O(\log_2 |T|)$.

### Q16
> [!INDICATION]
> Traduire ligne à ligne l'algorithme 1 : `a` est l'arbre « en cours » (d'ordre 0 au départ, contenant p), la boucle parcourt les cases du tas, fusionne par `ArbreBinomial` quand la case est occupée, s'arrête quand `a` est vide ou quand le tas est épuisé ; à la fin, si `a` est non vide, l'ajouter au tas (`append`).

> [!INDICATION]
> Attention : `k` est fixé au début (longueur initiale du tas) ; à chaque fusion, `a` et `T[i]` sont tous deux d'ordre `i`.

#### Solution

```python
def Insertion(p, T):
    k = len(T) - 1
    a = (p, [])                          # arbre binomial d'ordre 0 contenant p
    i = 0
    while i < k + 1 and not Vide(a):
        if Vide(T[i]):
            T[i] = a
            a = None
        else:
            a = ArbreBinomial(a, T[i])   # étape (***), supposée en temps constant
            T[i] = None
        i = i + 1
    if not Vide(a):
        T.append(a)
    return T
```

> [!PIEGE]
> Ne pas recalculer `k` dans la boucle : si le tas s'allonge (`append`), la condition d'arrêt porte sur la longueur **initiale**.

### Q17
> [!INDICATION]
> À chaque itération, soit `a` est déposé dans une case (la boucle s'arrête), soit une case est vidée : la boucle tourne au plus $k+1$ fois. Conclure avec $k$ en fonction de $|T|$ (Q14) et l'hypothèse « (***) en temps constant ».

#### Solution
La boucle s'exécute au plus $k+1$ fois (chaque itération vide une case ou dépose `a`), chaque itération est en $O(1)$ ((***) supposée constante), et le `append` final est en $O(1)$ amorti. Avec $k = \lfloor \log_2 |T| \rfloor$ :

$$\boxed{\text{complexité de Insertion} = O(k+1) = O(\log_2 |T|)}$$

### Q18
> [!INDICATION]
> La signature est l'écriture binaire de $|T|$ (Q14) ; insérer $p$, c'est ajouter 1 à ce nombre : décrire la propagation de la retenue (les 1 de poids faibles passent à 0, le premier 0 passe à 1).

#### Solution
Si $j$ est le plus petit indice tel que $s_j = 0$ (avec $j = k+1$ si tous les $s_i$ valent 1), la signature du tas résultant est :

$$s'_i = 0 \text{ pour } i < j, \qquad s'_j = 1, \qquad s'_i = s_i \text{ pour } i > j$$

c'est-à-dire l'écriture binaire de $|T| + 1$ (éventuellement sur $k+2$ bits).

### Q19
> [!INDICATION]
> Un invariant utile : au début de l'itération d'indice `i`, `a` est d'ordre `i` (ou vide) et contient exactement $p$ plus les valeurs des cases `T[0..i-1]` initiales ; les cases non encore vues sont intactes et valides.

#### Solution
**Invariant de boucle** (au début de chaque itération d'indice $i$) : `a` est `None` ou un arbre binomial d'ordre $i$ ; les valeurs contenues dans `a` et dans `T[0..i-1]` sont exactement les valeurs initiales de `T[0..i-1]` plus $p$ ; chaque case `T[j]` contient `None` ou un arbre binomial d'ordre $j$ ; les cases `T[i..k]` sont inchangées. En sortie, `T` est un tas binomial contenant les valeurs initiales plus $p$ : correction prouvée.

#### Compléments de cours — Partie II (arbres binomiaux et tas)

**Arbre binomial.** $B_0$ = un nœud ; $B_k$ = racine + fils $B_{k-1}, B_{k-2}, \dots, B_0$ (ici : « reste » d'ordre $k-1$ + dernier fils d'ordre $k-1$, racine du dernier fils $\geq$ racine). Propriétés : $k$ fils, $2^k$ nœuds, racine = minimum si on construit par `ArbreBinomial` (min des deux racines à chaque fusion).

**Tas binomial.** Liste `T` indicée par l'ordre ; case $i$ = `None` ou $B_i$ ; dernière case non vide. La signature $(s_i)$ est l'écriture binaire de $|T|$ : $2^k \leq |T| < 2^{k+1}$, $k = \lfloor\log_2 |T|\rfloor$. Le minimum se lit sur les racines des cases non vides : $O(\log |T|)$.

**Insertion.** Poser l'élément dans un $B_0$, puis propager comme une retenue binaire : fusionner tant que la case est occupée (chaque fusion est supposée $O(1)$), déposer dans la première case vide, éventuellement agrandir le tas. Complexité $O(\log |T|)$. Invariant : à l'itération $i$, l'arbre « en cours » est d'ordre $i$ et contient l'élément plus les valeurs des cases déjà vidées.

## Partie III — Autour de l'énumération des fractions positives

**Rappel de cours.** Arbre de Calkin-Wilf : racine $1/1$ ; fils gauche de $n/d$ = $n/(n+d)$, fils droit = $(n+d)/d$. Parcours en largeur de gauche à droite : la suite $(v_i)$ vaut $v_0 = 0$ puis les nœuds de l'arbre dans ce parcours. **Suite diatomique de Stern** : $s_0 = 0$, $s_1 = 1$, $s_{2i} = s_i$, $s_{2i+1} = s_i + s_{i+1}$. En OCaml fonctionnel : récursion (`let rec`), filtrage (`match`), pas de boucles ni références ; `failwith` pour signaler une précondition fausse ; les records `{n = ...; d = ...}` se lisent par `f.n`, `f.d`.

### Q20
> [!INDICATION]
> Appliquer la règle des fils niveau par niveau, à partir de la racine 1/1 au niveau 0, jusqu'au niveau 3.

#### Solution

```
niveau 0 :                     1/1
niveau 1 :            1/2               2/1
niveau 2 :       1/3     3/2       2/3       3/1
niveau 3 :    1/4  4/3  3/5  5/2  2/5  5/3  3/4  4/1
```

> [!PIEGE]
> Fils gauche de $n/d$ : $n/(n+d)$ (le dénominateur augmente) ; fils droit : $(n+d)/d$ (le numérateur augmente). Ne pas inverser.

### Q21
> [!INDICATION]
> Un arbre binaire avec une valeur (fraction) à chaque nœud et deux sous-arbres : un constructeur pour le cas vide, un constructeur avec trois arguments pour le nœud.

#### Solution

```ocaml
type arbre = Vide | Noeud of fraction * arbre * arbre
```

### Q22
> [!INDICATION]
> Récurrence sur le niveau de l'arbre. Au rang $k+1$, utiliser l'identité $n \wedge (n+d) = n \wedge d$ (et sa symétrique).

#### Solution
Récurrence sur le niveau $k$ : au niveau 0, $1 \wedge 1 = 1$. Si $n/d$ (niveau $k$) vérifie $n \wedge d = 1$, ses fils $n/(n+d)$ et $(n+d)/d$ vérifient :

$$n \wedge (n+d) = n \wedge d = 1 \qquad (n+d) \wedge d = n \wedge d = 1$$

Donc tous les nœuds sont irréductibles.

> [!METHODE]
> Propriété clé de l'arbre de Calkin-Wilf : $p \wedge (p+q) = p \wedge q$. Elle sert en Q22, Q25, Q28 et dans la fonction `chemin` (Q37).

### Q23
> [!INDICATION]
> Algorithme d'Euclide récursif : $\mathrm{pgcd}(a, 0) = a$ et $\mathrm{pgcd}(a, b) = \mathrm{pgcd}(b, a \bmod b)$ pour $b > 0$. Signature `int * int -> int` : un seul argument, un couple.

#### Solution

```ocaml
let rec pgcd (a, b) =
  if b = 0 then a
  else pgcd (b, a mod b)
```

### Q24
> [!INDICATION]
> Vérifier la précondition ($n > 0$, $d > 0$), calculer $g = n \wedge d$ avec `pgcd`, renvoyer le record réduit. La signature `int -> int -> fraction` est currifiée : deux arguments séparés.

#### Solution

```ocaml
let fraction n d =
  if n <= 0 || d <= 0 then
    failwith "fraction : n et d doivent etre strictement positifs"
  else
    let g = pgcd (n, d) in
    { n = n / g; d = d / g }
```

### Q25
> [!INDICATION]
> Égalité de deux fils gauches : $\frac{k}{k+l} = \frac{n}{n+d}$. Produits en croix, simplifier, conclure que $k/l = n/d$ ; utiliser l'irréductibilité (Q22) pour passer de l'égalité des fractions à l'égalité des couples.

> [!INDICATION]
> Même démarche pour les fils droits : $\frac{k+l}{l} = \frac{n+d}{d}$ conduit à la même équation $kd = nl$.

#### Solution
Fils gauches égaux : $\frac{k}{k+l} = \frac{n}{n+d}$ donne $k(n+d) = n(k+l)$, soit $kd = nl$, donc $\frac{k}{l} = \frac{n}{d}$ ; les fractions étant irréductibles (Q22), $k = n$ et $l = d$. Fils droits égaux : $\frac{k+l}{l} = \frac{n+d}{d}$ donne $d(k+l) = l(n+d)$, soit à nouveau $dk = nl$, d'où la même conclusion.

> [!METHODE]
> Dans l'arbre de Calkin-Wilf, la valeur d'un nœud détermine ses coordonnées : deux nœuds ayant un même fils (gauche ou droit) sont égaux. C'est l'injectivité « locale » qui fonde Q29.

### Q26
> [!INDICATION]
> Récurrence sur $k$ : un fils gauche de $n/d$ est $n/(n+d)$ ; itérer. Pour les fils droits, le sujet demande seulement le résultat : $N + k$.

#### Solution
Récurrence sur $j$ : après $j$ fils gauches de $N = n/d$, le nœud vaut $n/(d + jn)$. Pour $j = k$ :

$$\boxed{\text{suite de } k \text{ fils gauches de } N : \quad \frac{N}{1 + kN} = \frac{n}{d + kn}}$$

Suite de $k$ fils droits de $N$ (sans démonstration, par convention du sujet) : $N + k = \frac{n + kd}{d}$.

### Q27
> [!INDICATION]
> Écrire les niveaux de l'arbre de Q20 et les lire de gauche à droite, niveau par niveau, après $v_0 = 0$.

#### Solution
$$\boxed{v_0 = 0,\ v_1 = \tfrac{1}{1},\ v_2 = \tfrac{1}{2},\ v_3 = \tfrac{2}{1},\ v_4 = \tfrac{1}{3},\ v_5 = \tfrac{3}{2},\ v_6 = \tfrac{2}{3},\ v_7 = \tfrac{3}{1}}$$

($v_8 = 1/4$.)

### Q28
> [!INDICATION]
> Récurrence sur $n + d$. Au rang $n+d$, distinguer $n < d$ et $n > d$ : exhiber le parent de $n/d$ (fraction irréductible de somme strictement plus petite) et vérifier que $n/d$ en est bien le fils gauche (si $n<d$) ou droit (si $n>d$).

#### Solution
Récurrence sur $n+d$ : si $n+d = 2$, c'est $1/1$, racine. Si $n < d$ : $n/(d-n)$ est irréductible de somme $d < n+d$, donc dans l'arbre (hypothèse de récurrence), et son fils gauche est $\frac{n}{n+(d-n)} = \frac{n}{d}$. Si $n > d$ : $(n-d)/d$ est irréductible de somme $n < n+d$, donc dans l'arbre, et son fils droit est $\frac{(n-d)+d}{d} = \frac{n}{d}$.

> [!PIEGE]
> Ne pas oublier de vérifier l'irréductibilité du parent (elle se déduit de $n \wedge (d-n) = n \wedge d$) : l'hypothèse de récurrence ne s'applique qu'aux fractions irréductibles.

### Q29
> [!INDICATION]
> Supposons deux nœuds distincts de même valeur, de profondeur minimale. Un fils gauche est toujours $< 1$, un fils droit toujours $> 1$ : que se passe-t-il si l'un est fils gauche et l'autre fils droit ?

> [!INDICATION]
> S'ils sont tous deux fils gauches (ou droits), appliquer Q25 aux parents.

#### Solution
Fils gauche $n/(n+d) < 1$ et fils droit $(n+d)/d > 1$ : deux nœuds de même valeur sont donc tous deux fils gauches ou tous deux fils droits (la valeur 1 n'est que la racine). S'ils sont fils gauches de parents distincts, ces parents ont le même fils gauche, donc sont égaux par Q25 — contradiction. Idem pour les fils droits. Aucune fraction n'apparaît deux fois.

### Q30
> [!INDICATION]
> Q28 = surjectivité de l'énumération, Q29 = injectivité. Conclure.

#### Solution
Q28 : tout élément de $\mathbb{Q}_+$ apparaît parmi les $v_i$ ($i \geq 1$). Q29 : deux nœuds distincts ont des valeurs distinctes. L'application $i \mapsto v_i$ est donc une bijection de $\mathbb{N}^*$ sur $\mathbb{Q}_+$ ; avec la convention $v_0 = 0$, la suite $(v_i)_{i\in\mathbb{N}}$ énumère $\mathbb{Q}_+$ (bijection annoncée de $\mathbb{N}$ sur $\mathbb{Q}_+$, au terme initial $v_0 = 0$ près). $\mathbb{Q}_+$ est dénombrable.

### Q31
> [!INDICATION]
> Montrer par récurrence sur le niveau $k$ que le niveau $k$ est formé des $v_{2^k}, \dots, v_{2^{k+1}-1}$ : le parcours en largeur place les fils du $j$-ième nœud du niveau $k$ aux rangs $2j$ et $2j+1$ du niveau $k+1$.

#### Solution
Récurrence sur $k$ : niveau 0 = $v_1$. Si le niveau $k$ est $v_{2^k}, \dots, v_{2^{k+1}-1}$, le $j$-ième nœud $v_{2^k+j}$ a pour fils les nœuds de rangs $2j$ et $2j+1$ du niveau $k+1$, c'est-à-dire $v_{2^{k+1}+2j} = v_{2(2^k+j)}$ et $v_{2(2^k+j)+1}$. Donc :

$$\boxed{\text{fils gauche de } v_i = v_{2i}, \qquad \text{fils droit de } v_i = v_{2i+1} \quad (i \geq 1)}$$

> [!METHODE]
> Numérotation « tas » d'un arbre binaire complet parcouru en largeur : les fils du nœud $i$ (racine = 1) sont $2i$ et $2i+1$. Incontournable pour relier arbre et suite.

### Q32
> [!INDICATION]
> Appliquer les deux relations $s_{2i} = s_i$ et $s_{2i+1} = s_i + s_{i+1}$ dans l'ordre des indices, à partir de $s_0 = 0$, $s_1 = 1$.

#### Solution

$$\boxed{s_0, \dots, s_9 = 0,\ 1,\ 1,\ 2,\ 1,\ 3,\ 2,\ 3,\ 1,\ 4}$$

### Q33
> [!INDICATION]
> Traduire directement la définition 11 en récursion : cas $i = 0$, $i = 1$, puis selon la parité de $i$. Penser à `i / 2` (division entière) et `i mod 2`.

#### Solution

```ocaml
let rec stern i =
  if i = 0 then 0
  else if i = 1 then 1
  else if i mod 2 = 0 then stern (i / 2)
  else stern (i / 2) + stern (i / 2 + 1)
```

### Q34
> [!INDICATION]
> Récurrence forte sur $m$. Pour $m = 2i$ ou $2i+1$ ($i \geq 1$, $i < m$), utiliser Q31 (fils de $v_i$) et l'hypothèse $v_i = s_i/s_{i+1}$, puis les relations de définition de Stern.

#### Solution
Initialisation : $v_0 = 0 = s_0/s_1$, $v_1 = 1 = s_1/s_2$. Pour $m = 2i$ (resp. $2i+1$), $i \geq 1$ :

$$v_{2i} = \frac{v_i}{1+v_i} = \frac{s_i}{s_i + s_{i+1}} = \frac{s_{2i}}{s_{2i+1}} \qquad v_{2i+1} = 1 + v_i = \frac{s_i+s_{i+1}}{s_{i+1}} = \frac{s_{2i+1}}{s_{2i+2}}$$

$$\boxed{\forall i \in \mathbb{N},\quad v_i = \frac{s_i}{s_{i+1}}}$$

### Q35
> [!INDICATION]
> Si $v_i$ et $v_{i+1}$ sont frères, $v_i$ est le fils gauche d'un nœud $N = n/d$ : $v_i = n/(n+d) < 1$, donc $\lfloor v_i \rfloor = 0$. Calculer $f(v_i) = 1/(1 - v_i)$ et reconnaître le fils droit de $N$.

#### Solution
$v_i = \frac{n}{n+d} < 1$ donc $\lfloor v_i\rfloor = 0$, et :

$$f(v_i) = \frac{1}{1 - \frac{n}{n+d}} = \frac{n+d}{d} = v_{i+1}$$

$$\boxed{v_{i+1} = f(v_i)}$$

### Q36
> [!INDICATION]
> Le nœud le plus à droite de la profondeur $k$ s'obtient par $k$ fils droits depuis la racine 1/1 (Q26) : c'est un entier $k+1$, donc $\lfloor v_i \rfloor = v_i$. Le successeur est le nœud le plus à gauche de la profondeur $k+1$ : $k+1$ fils gauches depuis la racine (Q26).

#### Solution
$v_i = 1 + k$ (entier), $v_{i+1} = \frac{1}{1+(k+1)} = \frac{1}{k+2}$, et :

$$f(v_i) = \frac{1}{1 + 2(k+1) - (k+1)} = \frac{1}{k+2} = v_{i+1}$$

$$\boxed{v_{i+1} = f(v_i)}$$

### Q37
> [!INDICATION]
> Remonter de $n/d$ vers la racine : si $n < d$, le nœud est un fils gauche et son parent est $n/(d-n)$ ; si $n > d$, c'est un fils droit et le parent est $(n-d)/d$. Construire la liste à l'envers, puis utiliser `rev`.

#### Solution

```ocaml
let rec chemin_aux f =
  if f.n = 1 && f.d = 1 then []
  else if f.n < f.d then G :: chemin_aux { n = f.n; d = f.d - f.n }
  else D :: chemin_aux { n = f.n - f.d; d = f.d }

let chemin f = rev (chemin_aux f)
```

> [!PIEGE]
> Le test d'arrêt est la racine $1/1$ (et pas $n = d$ en général) ; reconstruire les fractions avec le record `{n = ...; d = ...}` pour préserver l'invariant d'irréductibilité.

### Q38
> [!INDICATION]
> Partir de la racine `{n=1; d=1}` et appliquer les déplacements un à un : `G` envoie $n/d$ sur $n/(n+d)$, `D` sur $(n+d)/d$. Fonction auxiliaire récursive sur la liste de directions.

#### Solution

```ocaml
let rec noeud_aux f dirs =
  match dirs with
  | [] -> f
  | G :: q -> noeud_aux { n = f.n; d = f.n + f.d } q
  | D :: q -> noeud_aux { n = f.n + f.d; d = f.d } q

let noeud dirs = noeud_aux { n = 1; d = 1 } dirs
```

(Vérification : `noeud [D;D;G;D]` = 7/4.)

### Q39
> [!INDICATION]
> Les ancêtres communs à deux nœuds sont les nœuds dont le chemin est un préfixe commun des deux chemins (Q37). Le premier ancêtre commun = plus long préfixe commun ; le nœud correspondant s'obtient par `noeud` (Q38).

#### Solution

```ocaml
let rec prefixe_commun c1 c2 =
  match c1, c2 with
  | x :: q1, y :: q2 when x = y -> x :: prefixe_commun q1 q2
  | _ -> []

let ancetre f1 f2 = noeud (prefixe_commun (chemin f1) (chemin f2))
```

### Q40
> [!INDICATION]
> Dans le parcours en largeur, si $v_i$ et $v_{i+1}$ (profondeur $k$) ont pour premier ancêtre commun $v_p$ à $k'$ niveaux au-dessus et ne sont pas frères, alors $v_i$ est le nœud **le plus à droite** du sous-arbre gauche de $v_p$ au niveau $k$, et $v_{i+1}$ le **plus à gauche** du sous-arbre droit.

> [!INDICATION]
> Le chemin « le plus à droite » ne contient que des `D`, « le plus à gauche » que des `G`. Donner les deux listes (longueur $k'$), avec la première direction qui diverge.

#### Solution
Chemin de $v_p$ à $v_i$ (dernier nœud à droite du sous-arbre gauche) : un `G` suivi de $k'-1$ `D`. Chemin de $v_p$ à $v_{i+1}$ (premier nœud à gauche du sous-arbre droit) : un `D` suivi de $k'-1$ `G` :

$$\boxed{[G; D; \dots; D] \ (k' \text{ termes}) \qquad [D; G; \dots; G] \ (k' \text{ termes})}$$

(Exemple : $v_5 = 3/2$ et $v_6 = 2/3$, ancêtre commun la racine, chemins `[G;D]` et `[D;G]`.)

### Q41
> [!INDICATION]
> Poser $v_p = n/d$ et $a = n+d$. D'après Q40, $v_i$ vaut $n/a$ puis $k'-1$ fois « +1 » (fils droit), et $v_{i+1}$ vaut $a/d$ puis $k'-1$ fils gauches (formule de Q26).

> [!INDICATION]
> Calculer $\lfloor v_i \rfloor$ (utiliser $0 < n/a < 1$), puis $f(v_i)$, et comparer avec l'expression de $v_{i+1}$ : les dénominateurs $k'a - n$ et $d + (k'-1)a$ sont égaux.

#### Solution
Avec $v_p = n/d$, $a = n+d$ : $v_i = \frac{n}{a} + (k'-1)$, donc $\lfloor v_i \rfloor = k'-1$ car $0 < n/a < 1$, d'où :

$$f(v_i) = \frac{1}{1 + 2(k'-1) - v_i} = \frac{a}{k'a - n}$$

et $v_{i+1} = \frac{a/d}{1 + (k'-1)a/d} = \frac{a}{d + (k'-1)a}$. Or $k'a - n = (k'-1)n + k'd = d + (k'-1)a$, donc :

$$\boxed{v_{i+1} = f(v_i)}$$

#### Compléments de cours — Partie III (Calkin-Wilf, Stern, chemins)

**Arbre de Calkin-Wilf.** Racine $1/1$ ; fils de $n/d$ : gauche $n/(n+d)$ ($< 1$), droit $(n+d)/d$ ($> 1$). Tout rationnel positif irréductible y apparaît exactement une fois (Q28, Q29). Le parcours en largeur donne la suite $(v_i)$ : $v_0 = 0$, puis numérotation « tas » : fils de $v_i$ = $v_{2i}, v_{2i+1}$ (Q31). **Suite de Stern** : $s_0=0$, $s_1=1$, $s_{2i}=s_i$, $s_{2i+1}=s_i+s_{i+1}$, et $v_i = s_i/s_{i+1}$ (Q34).

**Chemins.** Le chemin de la racine à $n/d$ se lit en remontant : parent de $n/d$ = $n/(d-n)$ si $n<d$ (le nœud est fils gauche), $(n-d)/d$ si $n>d$ (fils droit). Le premier ancêtre commun de deux nœuds est le plus long préfixe commun de leurs chemins.

**Successeur dans l'énumération.** Pour tout $i$, $v_{i+1} = f(v_i)$ avec $f(x) = \frac{1}{1 + 2\lfloor x\rfloor - x}$ : si $v_i$ est fils gauche, $\lfloor v_i\rfloor = 0$ et $f(v_i) = 1/(1-v_i)$ = son frère droit (Q35) ; si $v_i$ est le dernier nœud à droite du niveau $k$, $v_i = k+1$ entier et $f(v_i) = 1/(k+2)$ = premier nœud du niveau $k+1$ (Q36) ; sinon, via le premier ancêtre commun et les chemins `[G;D;…;D]` / `[D;G;…;G]` (Q40, Q41).

## Bilan

**Méthodes à retenir** :

- **Automates augmentés** : la condition « toute fenêtre de $s+1$ états rencontre $O$ » équivaut à « tout bloc maximal d'états hors de $O$ a une longueur $\leq s$ » ; elle se lit sur les indices des états de $O$ (Q5 : $i_0 \leq s$, $i_k \geq l-s$, écarts $\leq s+1$) et se reconnaît par un automate à mémoire bornée $Q \times \llbracket 0,s\rrbracket$ (Q6). Un calcul évitant $O$ est court : au plus $2^s - 1$ tels calculs (Q4). Sur l'exemple : $L_2(A_{\{q_0\}}) = a^*bb$, $L_2(A_{\{q_1\}}) = (\varepsilon+a)ba^*b(\varepsilon+a)$, $|L_s(A_\emptyset)| = \binom{s}{3}$.
- **Tas binomiaux (Python)** : codage `(r, fils)`/`None` ; `ArbreBinomial` = min des racines en racine, autre arbre en dernier fils ; ordre = nombre de fils, taille $2^k$ ; tas = liste indicée par l'ordre, signature = binaire de $|T|$, $k = \lfloor\log_2|T|\rfloor$ ; minimum en $O(\log|T|)$ ; insertion par retenue binaire en $O(\log|T|)$ (Q16–Q18).
- **Calkin-Wilf et Stern (OCaml fonctionnel)** : irréductibilité ($p \wedge (p+q) = p \wedge q$), unicité (Q25), surjectivité par récurrence sur $n+d$ (Q28) → bijection (Q30) ; fils de $v_i$ = $v_{2i}, v_{2i+1}$ (Q31) ; $v_i = s_i/s_{i+1}$ (Q34) ; chemins par remontée vers la racine (Q37–Q39) ; successeur $v_{i+1} = f(v_i)$ dans les trois cas (Q35, Q36, Q41).

**Pré-requis à revoir** : automates finis non déterministes et langages reconnus ; récurrence (simple et forte) ; listes et tuples Python, complexité en $O(\log n)$ ; types récursifs et récursion en OCaml, `match`, records ; arithmétique (pgcd, partie entière) ; arbres binaires et parcours en largeur.

**Questions classiques transposables à d'autres sujets** : Q3 (dénombrement par somme de coefficients binomiaux), Q4–Q6 (contrainte de fenêtres → automate à mémoire bornée), Q9/Q11 (récurrence sur la définition d'arbre binomial), Q14/Q18 (signature = binaire de la taille, retenue), Q22/Q25/Q28/Q29 (propriétés arithmétiques de l'arbre de Calkin-Wilf), Q31 (numérotation tas d'un arbre binaire), Q34 (lien suite de Stern / fractions), Q37–Q41 (chemins, ancêtre commun, successeur).

**Limites** : la figure 1 (Partie I) est partiellement illisible dans l'extraction texte ; la table de transitions retenue (boucles `a` sur $q_0,q_1,q_2$, `b` : $q_0 \to q_1 \to q_2$) est la lecture cohérente avec les énoncés de Q1–Q3 ; la limite est signalée dans la revue. Les figures 2 et 3 (Partie II) sont décrites en texte.
