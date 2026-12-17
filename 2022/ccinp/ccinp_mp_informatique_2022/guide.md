# CCINP MP — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6be05f90fb0979057aaed98c19456395434be370#diff-bdd7f81d2e32241e86eeee3d131837f25bb53182d8da34186fbd66a9fa9d7628) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2022 (épreuve mutualisée avec E3A-Polytech, MP7IN ; **durée 4 h**, calculatrices interdites). Trois parties indépendantes, **41 questions** :

- **Partie I — Automates (Q1–Q6)** : on « augmente » un automate fini non déterministe $A = (Q, \Sigma, I, \delta, F)$ d'un sous-ensemble d'états $O$ et l'on s'intéresse aux calculs « réussis au seuil $s$ » : toute fenêtre de $s+1$ états consécutifs doit rencontrer $O$. Notions mobilisées : automates finis non déterministes, langages, produits cartésiens d'ensembles d'états, preuve d'égalité de langages par invariant.
- **Partie II — Autour des tas (Q7–Q19, Python — Informatique Pour Tous)** : arbres enracinés codés par couples `(racine, liste des fils)`, arbres binomiaux (définition récursive), tas binomiaux et signatures, insertion avec propagation de retenue. Notions mobilisées : récursivité, listes, tuples, complexité en fonction de $|T|$ (taille, pas longueur de la liste).
- **Partie III — Autour de l'énumération des fractions positives (Q20–Q41, OCaml, fonctionnel uniquement : pas de boucles, pas de références)** : arbre de Calkin-Wilf, parcours en largeur, suite diatomique de Stern, chemins codés par des listes de directions. Notions mobilisées : arithmétique (pgcd, parties entières), récurrence (simple, forte, sur plusieurs indices), types récursifs, listes, bijections et dénombrement.

**Automate de la figure 1** (Q1–Q3) : $Q = \{q_0,q_1,q_2\}$, $\Sigma = \{a,b\}$, $I = \{q_0\}$, $F = \{q_2\}$.
Les deux transitions de $q_0$ vers $q_1$ puis de $q_1$ vers $q_2$ portent la lettre `a`. Seuls $q_0$ et $q_2$ ont une boucle, étiquetée `b`.

**Rappel de cours** : un mot est reconnu s'il existe un calcul de $I$ vers $F$ dont les étiquettes concaténées forment le mot. Ici, chaque mot reconnu $b^i\,aa\,b^j$ détermine un unique calcul depuis $q_0$ et réciproquement. On désigne donc chaque calcul par son mot en Q1–Q3.

**Difficulté et gestion du temps** : 4 h pour 41 questions, soit environ 5–6 minutes par question en moyenne — avancer sans s'arrêter, et soigner la rédaction (clarté, précision, concision exigées par l'énoncé). Les questions de code (Q7, Q8, Q10, Q12, Q15, Q16, Q23, Q24, Q33, Q37–Q39) et les questions de calcul direct (Q1, Q3, Q14, Q20, Q27, Q32) rapportent vite des points : **questions abordables à ne pas manquer** : Q1–Q4, Q7–Q11, Q13–Q15, Q20–Q24, Q26, Q27, Q31–Q33. Les démonstrations plus délicates (Q6, Q22, Q26, Q28, Q31, Q34) demandent une récurrence bien posée.

## Partie I — Automates

**Rappel de cours.** Un automate fini non déterministe est $A = (Q, \Sigma, I, \delta, F)$ avec $\delta : Q \times \Sigma \to \mathcal{P}(Q)$.
Un calcul est une suite d'états $q_0 \cdots q_n$ telle que $q_{i+1} \in \delta(q_i, a_i)$ ; le mot $a_0 \cdots a_{n-1}$ est reconnu si $q_0 \in I$ et $q_n \in F$.
Ici, « calcul réussi au seuil $s$ » ajoute la condition iii) : pour tout $i$ tel que $i + s \leq n$, la fenêtre $\{q_i, \dots, q_{i+s}\}$ rencontre $O$ —
autrement dit, **aucun bloc de $s+1$ états consécutifs n'est entièrement hors de $O$**, ou encore tout bloc maximal d'états hors de $O$ a une longueur $\leq s$. Cette reformulation est la clé de Q4, Q5 et Q6.

### Q1
> [!INDICATION]
> Avec $O = \{q_0\}$ au seuil 2, toute fenêtre de 3 états consécutifs doit contenir $q_0$. Se demander : une fois qu'on a quitté $q_0$ (par un `a`), peut-on retrouver $q_0$ ?

> [!INDICATION]
> Après le départ de $q_0$, combien d'états peut-on encore visiter, en comptant les répétitions ?

#### Solution
Dès qu'on quitte $q_0$, on passe par $q_1$ puis $q_2$.
Toute boucle supplémentaire en $q_2$ créerait la fenêtre $(q_1,q_2,q_2)$ qui évite $q_0$. En revanche, on peut boucler autant de fois qu'on le souhaite en $q_0$ avant de le quitter.

$$\boxed{L_2(A_{\{q_0\}}) = \{b^i\,aa \mid i \in \mathbb{N}\}}$$

> [!METHODE]
> Pour lire $L_s(A_O)$ sur un petit automate : lister les calculs de $I$ vers $F$ (ici $b^i aa b^j$),
> puis appliquer la condition des fenêtres à la suite des états, en traduisant « toute fenêtre de $s+1$ états rencontre $O$ » par des inégalités sur les indices des états de $O$.

### Q2
> [!INDICATION]
> Écrire la suite des états visités en lisant $b^i\,aa\,b^j$. À quelle position apparaît $q_1$ ?

> [!INDICATION]
> Compter les états qui précèdent et ceux qui suivent la visite de $q_1$. Quand l'un de ces blocs contient-il une fenêtre entière de trois états ?

#### Solution
Le mot $b^i\,aa\,b^j$ correspond au calcul $q_0^{i+1}\,q_1\,q_2^{j+1}$. Les deux blocs qui évitent $q_1$ ont pour longueurs $i+1$ et $j+1$.

Toute fenêtre de trois états contient donc $q_1$ si et seulement si chacun de ces blocs a au plus deux états, soit $i,j \in \{0,1\}$.

$$\boxed{L_2(A_{\{q_1\}}) = \{aa,\,baa,\,aab,\,baab\}}$$

> [!PIEGE]
> La boucle en $q_0$ se parcourt $i$ fois, mais le calcul visite $q_0$ dès le départ. Le premier bloc compte donc $i+1$ états.

### Q3
> [!INDICATION]
> Avec $O = \emptyset$, aucune fenêtre ne peut rencontrer $O$ : quelles longueurs de calcul restent possibles ? Compter ensuite les mots de cette longueur menant de $q_0$ à $q_2$.

> [!INDICATION]
> Pour un mot de longueur $n$, les deux lettres $a$ sont consécutives. Combien de positions sont possibles pour la première ?

#### Solution
Pour $O = \emptyset$, un calcul de $q_0$ à $q_2$ est réussi si et seulement s'il ne contient aucune fenêtre de $s+1$ états. Sa longueur en transitions vérifie donc $n < s$.

Pour une longueur fixée $n \geq 2$, les mots $b^i\,aa\,b^j$ vérifient $i+j=n-2$.
Il y a $n-1$ choix pour $i$, chacun déterminant $j$.

Pour $s \geq 3$, on somme donc les entiers de $1$ à $s-2$.

$$
\boxed{|L_s(A_\emptyset)| =
\begin{cases}
0 & \text{si } s \leq 2,\\
\dfrac{(s-2)(s-1)}{2} & \text{si } s \geq 3.
\end{cases}}
$$

Pour $s=3$, seul $aa$ convient. Pour $s=4$, on obtient trois mots, $aa$, $baa$ et $aab$.

### Q4
> [!INDICATION]
> Un calcul de longueur $n$ visite $n+1$ états. Quand la première fenêtre de $s+1$ états existe-t-elle ?

#### Solution
Un calcul réussi évitant $O$ comporte au plus $s$ états, soit $\boxed{n \leq s-1}$ transitions. Il n'en existe aucun si $s=0$.

Le nombre de tels calculs, comptés comme suites d'états, est donc majoré par $\displaystyle\sum_{r=1}^{s}|Q\setminus O|^r$.

> [!METHODE]
> La figure 1 ne concerne que les Q1 à Q3. Dans un automate non déterministe, plusieurs calculs peuvent lire le même mot. Pour majorer le nombre de calculs, on peut compter toutes les suites de longueurs admissibles sur $Q\setminus O$.

### Q5
> [!INDICATION]
> Compter les états hors de $O$ avant l'indice $i_0$ puis après l'indice $i_k$.

> [!INDICATION]
> Combien d'états y a-t-il strictement entre les indices $i_j$ et $i_{j+1}$ ?

#### Solution
Tout bloc d'états consécutifs hors de $O$ contient au plus $s$ états, y compris lorsque $l < s$.

i) Avant la première visite, le bloc a $i_0$ états, donc

$$\boxed{i_0 \leq s}$$

ii) Après la dernière visite, il reste $l-i_k$ états, donc

$$\boxed{l - s \leq i_k \leq l}$$

iii) Pour $j \in \llbracket 0,k-1\rrbracket$, il y a $i_{j+1}-i_j-1$ états entre deux visites successives, d'où

$$\boxed{i_{j+1} - i_j \leq s + 1}$$

> [!PIEGE]
> L'écart maximal est $s+1$. Par exemple, si le calcul visite $O$ aux indices 0 et $s+1$ seulement, les $s$ états intermédiaires ne suffisent pas à former une fenêtre interdite.

### Q6
> [!INDICATION]
> Quelle information faut-il ajouter à l'état courant pour repérer un bloc de $s+1$ états consécutifs hors de $O$ ?

> [!INDICATION]
> Suivre la longueur du bloc courant hors de $O$. Quand faut-il réinitialiser ce compteur ou refuser une transition ?

> [!INDICATION]
> Ne pas oublier l'état initial dans le décompte. Examiner en particulier le cas $s=0$, puis justifier le rôle du compteur par récurrence sur les préfixes du calcul.

#### Solution
Soit $p = |Q|$. On construit $A_s = (Q_s, \Sigma, I_s, \delta_s, F_s)$ avec :

- $Q_s = Q \times \llbracket 0, s \rrbracket$, de cardinal $(s+1)p$ ;
- $I_s = \{(q, 0) : q \in I \cap O\} \cup \{(q, 1) : q \in I \setminus O,\ s \geq 1\}$ ;
- pour $(q, j) \in Q_s$ et $a \in \Sigma$ :

$$\delta_s((q,j), a) = \{(q', 0) : q' \in \delta(q,a) \cap O\} \cup \{(q', j+1) : q' \in \delta(q,a) \setminus O,\ j < s\}$$

- $F_s = F \times \llbracket 0, s \rrbracket$.

**Justification.** À chaque préfixe d'un calcul de $A$ partant de $I$, on associe le nombre $j$ d'états consécutifs hors de $O$ à la fin de ce préfixe.

Au départ, $j$ vaut 0 si l'état initial appartient à $O$ et 1 sinon. La définition de $I_s$ exclut la seconde possibilité lorsque $s=0$.

À chaque transition, une visite de $O$ remet le compteur à 0. Sinon, on augmente le compteur de 1, sauf s'il vaut déjà $s$, auquel cas on interdit la transition. Par récurrence, le calcul se prolonge dans $A_s$ avec ce compteur exact si et seulement si aucun de ses préfixes ne se termine par $s+1$ états hors de $O$.

Cette condition équivaut à iii), car chaque fenêtre est le suffixe d'un préfixe. La projection sur la première composante conserve les transitions et leurs étiquettes, et $F_s$ impose exactement la condition finale de $A$. On reconnaît donc les mots lus par les calculs réussis.

$$\boxed{L(A_s) = L_s(A_O)}$$

> [!METHODE]
> Pour reconnaître une contrainte « locale » (fenêtres de taille bornée), on fait de l'automate un **automate à mémoire bornée** : l'état mémorise le nombre d'états consécutifs hors de $O$ depuis le dernier état de $O$. C'est la construction standard de produit avec un compteur borné.

#### Compléments de cours — Partie I (automates et langages)

**Automate fini non déterministe.** $A = (Q, \Sigma, I, \delta, F)$, $\delta(q,a) \subseteq Q$.
Un mot $w = a_0 \cdots a_{n-1}$ est reconnu s'il existe $q_0 \in I$, $q_n \in F$ et $q_{i+1} \in \delta(q_i, a_i)$ pour tout $i$. Le langage $L(A)$ est l'ensemble des mots reconnus.

**Produit avec un compteur borné.** Pour imposer que toute fenêtre de $s+1$ états rencontre $O$, on suit en parallèle la longueur du suffixe courant d'états hors de $O$ et on interdit tout dépassement de $s$ : états $Q \times \llbracket 0,s\rrbracket$. C'est exactement la construction de Q6.

**Égalité de langages.** Pour montrer $L(A') = L_s(A_O)$, on montre les deux inclusions via l'invariant de la construction : tout calcul acceptant de $A'$ se projette sur un calcul réussi de $A_O$, et tout calcul réussi de $A_O$ donne un calcul acceptant de $A'$ de même étiquette.

## Partie II — Autour des tas

**Rappel de cours.** Un arbre enraciné non vide est codé par `(r, [t0, ..., tn-1])` (racine, liste ordonnée des fils) ; l'arbre vide est `None`. En Python, un couple se construit par `(r, liste)` et se déconstruit par `a[0]`, `a[1]`.

**Arbre binomial d'ordre $k$** (définition 6) : $a_0 = (r, [])$ ; $a_k = (r, [t_0,\dots,t_{n-1}])$
avec $t_{n-1}$ d'ordre $k-1$, $(r, [t_0,\dots,t_{n-2}])$ d'ordre $k-1$, et $\mathrm{Racine}(t_{n-1}) \geq r$.
Conséquences : $k$ fils (Q9), $2^k$ nœuds (Q11).

**Tas binomial** : liste indicée par l'ordre, case $i$ = `None` ou arbre d'ordre $i$, dernière case non vide. **Complexité en fonction de $|T|$** : utiliser $k = \lfloor \log_2 |T| \rfloor$ (Q14), pas la longueur de la liste.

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
> Comparer les deux racines. Laquelle peut devenir la racine du dernier fils sans violer l'inégalité de la définition 6 ?

#### Solution
D'après la définition 6, $a_k = (r, [t_0, \dots, t_{n-1}])$ exige : $t_{n-1}$ arbre binomial d'ordre $k-1$, $(r, [t_0, \dots, t_{n-2}])$ arbre binomial d'ordre $k-1$, et $\mathrm{Racine}(t_{n-1}) \geq r$. On choisit donc pour racine le minimum des deux racines et l'on adjoint l'autre arbre comme dernier fils :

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
Montrons par récurrence sur $k$ que la racine d'un arbre binomial d'ordre $k$ a exactement $k$ fils. Pour $k = 0$, $a_0 = (r, [])$ a 0 fils.
Soit $a_k = (r, [t_0, \dots, t_{n-1}])$ d'ordre $k \geq 1$ : par définition, $(r, [t_0, \dots, t_{n-2}])$ est d'ordre $k-1$,
donc par hypothèse de récurrence il a $k-1$ fils, soit $n-1 = k-1$, d'où $n = k$.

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
Pour $k = 0$ : $|a_0| = 1 = 2^0$.
Soit $a_k = (r, [t_0, \dots, t_{k-1}])$ d'ordre $k \geq 1$ : $(r, [t_0, \dots, t_{k-2}])$ et $t_{k-1}$ sont d'ordre $k-1$.
Les nœuds de $a_k$ sont la racine, les nœuds des $k-1$ premiers fils (avec la racine, un arbre d'ordre $k-1$ : $2^{k-1}$ nœuds dont la racine, soit $2^{k-1}-1$ hors la racine)
et ceux de $t_{k-1}$ ($2^{k-1}$ par hypothèse de récurrence). Au total :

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
> `None` n'est pas un arbre binomial. Sans le contrôle de l'ordre du dernier fils, on accepterait à tort `(1, [(2, []), (3, [])])`. Ses deux fils sont d'ordre 0 alors que le second devrait être d'ordre 1.

### Q13
> [!INDICATION]
> Quelle structure Python permet d'accéder directement à la case d'indice $i$ et de conserver les cases vides ?

#### Solution
Un tas $T = \{a_0, \dots, a_k\}$ est codé par une **liste Python de longueur $k+1$** : `T[i]` vaut `None` (arbre vide) ou un arbre binomial d'ordre $i$ ; en particulier `T[k]` est non vide.

### Q14
> [!INDICATION]
> Chaque arbre non vide d'ordre $i$ contient $2^i$ nœuds (Q11) : la signature $(s_i)$ donne $|T|$ comme un nombre écrit en binaire. Encadrer cette somme (dernier bit = 1).

#### Solution
D'après Q11, avec la signature $(s_0, \dots, s_k)$ :

$$|T| = \sum_{i=0}^{k} s_i\,2^i$$

Comme $s_k = 1$ et $s_i \leq 1$ :

$$
\begin{aligned}
2^k &\leq |T|\\
    &\leq \sum_{i=0}^{k} 2^i\\
    &= 2^{k+1}-1\\
    &< 2^{k+1}.
\end{aligned}
$$

Donc :

$$\boxed{k = \lfloor \log_2 |T| \rfloor}$$

> [!METHODE]
> La signature d'un tas binomial est exactement l'écriture binaire de $|T|$ (bit de rang $i$ = case $i$). C'est le principe des représentations binaires des entiers, appliqué aux tailles des arbres.

### Q15
> [!INDICATION]
> Montrer d'abord par récurrence où se trouve le minimum dans chaque arbre binomial. Quelles valeurs suffit-il alors de comparer ?

> [!INDICATION]
> Compter les cases visitées, y compris les cases vides, puis utiliser Q14.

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

**Complexité.** La boucle visite les $k+1$ cases, même vides, et effectue un travail constant par case. Comme $k = \lfloor \log_2 |T| \rfloor$ (Q14), son coût est en $O(\log_2 |T|)$.

### Q16
> [!INDICATION]
> Traduire ligne à ligne l'algorithme 1 : `a` est l'arbre « en cours » (d'ordre 0 au départ, contenant p), la boucle parcourt les cases du tas, fusionne par `ArbreBinomial` quand la case est occupée, s'arrête quand `a` est vide ou quand le tas est épuisé ; à la fin, si `a` est non vide, l'ajouter au tas (`append`).

> [!INDICATION]
> Attention, `k` est le dernier indice du tas initial. À chaque fusion, `a` et `T[i]` sont tous deux d'ordre `i`.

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
> La longueur de `T` reste égale à `k + 1` pendant toute la boucle. Si toutes les cases étaient occupées, il reste un arbre à ajouter après la boucle.

### Q17
> [!INDICATION]
> Dans quel cas la retenue se propage-t-elle jusqu'à la dernière case ? Utiliser Q14 et l'hypothèse de coût constant pour l'étape `(***)`.

#### Solution
La boucle parcourt au plus $k+1$ cases. Chaque itération coûte un temps constant sous l'hypothèse de l'énoncé sur l'étape `(***)`. L'éventuel `append` final coûte au pire $O(k+1)$ si la liste doit être recopiée.

Quand toutes les cases sont occupées, la boucle effectue exactement $k+1$ fusions. Avec $k = \lfloor \log_2 |T| \rfloor$ (Q14), on obtient dans le pire cas

$$\boxed{\Theta(k+1) = \Theta(\log_2 |T|)}$$

Avec la concaténation de listes de Q8, une fusion à l'indice $i$ copie $i+1$ références. Sans l'hypothèse de coût constant, une propagation complète coûte donc $\sum_{i=0}^{k}(i+1) = (k+1)(k+2)/2$ copies, soit un temps quadratique en $k+1$.

### Q18
> [!INDICATION]
> Interpréter l'insertion comme l'addition de 1 à la taille du tas (Q14). Jusqu'où va la retenue si les premières cases sont toutes occupées ?

#### Solution
Si $j$ est le plus petit indice tel que $s_j = 0$ (avec $j = k+1$ si tous les $s_i$ valent 1), la signature du tas résultant est :

$$
s'_i =
\begin{cases}
0 & \text{si } i < j,\\
1 & \text{si } i = j,\\
s_i & \text{si } j < i \leq k,
\end{cases}
\qquad 0 \leq i \leq \max(k,j),
$$

c'est-à-dire l'écriture binaire de $|T| + 1$ (éventuellement sur $k+2$ bits).

### Q19
> [!INDICATION]
> Distinguer les cases déjà traitées de celles qui restent à parcourir. Où se trouvent les valeurs initiales et la nouvelle valeur $p$ tant que la retenue se propage ? Et dès qu'elle est déposée ?

#### Solution
**Invariant de boucle.** Avant chaque test, $0\leq i\leq k+1$ et les cases `T[i:]` sont inchangées. Deux situations sont possibles.

- Si `a` est non vide, c'est un arbre binomial d'ordre $i$ contenant $p$ et toutes les valeurs initiales de `T[:i]`, avec leurs multiplicités. Les cases de `T[:i]` sont vides.
- Si `a` est vide, la retenue a été déposée dans `T[i-1]` avec $i\geq 1$. Cette case contient un arbre d'ordre $i-1$ regroupant les mêmes valeurs, et les cases précédentes sont vides.

À la sortie de la boucle, si `a` est vide, `T` est déjà le tas attendu. Sinon $i=k+1$ et c'est `T.append(a)` qui place l'arbre d'ordre $k+1$ dans la nouvelle dernière case.

#### Compléments de cours — Partie II (arbres binomiaux et tas)

**Arbre binomial.** $B_0$ = un nœud ; $B_k$ = racine + fils $B_0, B_1, \dots, B_{k-1}$ (ici : « reste » d'ordre $k-1$ + dernier fils d'ordre $k-1$, racine du dernier fils $\geq$ racine).
Propriétés : $k$ fils, $2^k$ nœuds, racine = minimum si on construit par `ArbreBinomial` (min des deux racines à chaque fusion).

**Tas binomial.** Liste `T` indicée par l'ordre ; case $i$ = `None` ou $B_i$ ; dernière case non vide.
La signature $(s_i)$ est l'écriture binaire de $|T|$ : $2^k \leq |T| < 2^{k+1}$, $k = \lfloor\log_2 |T|\rfloor$. Le minimum se lit sur les racines des cases non vides : $O(\log |T|)$.

**Insertion.** Poser l'élément dans un $B_0$, puis propager comme une retenue binaire : fusionner tant que la case est occupée (chaque fusion est supposée $O(1)$), déposer dans la première case vide, éventuellement agrandir le tas. Complexité $O(\log |T|)$. Invariant : à l'itération $i$, l'arbre « en cours » est d'ordre $i$ et contient l'élément plus les valeurs des cases déjà vidées.

## Partie III — Autour de l'énumération des fractions positives

**Rappel de cours.** Arbre de Calkin-Wilf : racine $1/1$ ; fils gauche de $n/d$ = $n/(n+d)$, fils droit = $(n+d)/d$. Parcours en largeur de gauche à droite : la suite $(v_i)$ vaut $v_0 = 0$ puis les nœuds de l'arbre dans ce parcours.

**Suite diatomique de Stern** : $s_0 = 0$, $s_1 = 1$, $s_{2i} = s_i$, $s_{2i+1} = s_i + s_{i+1}$. En OCaml fonctionnel : récursion (`let rec`), filtrage (`match`), pas de boucles ni références ; `failwith` pour signaler une précondition fausse ; les records `{n = ...; d = ...}` se lisent par `f.n`, `f.d`.

### Q20
> [!INDICATION]
> Appliquer la règle des fils niveau par niveau, à partir de la racine 1/1 au niveau 0, jusqu'au niveau 3.

#### Solution

```
niveau 0 :                       1/1
                      /                       \
niveau 1 :           1/2                     2/1
                /           \           /           \
niveau 2 :     1/3         3/2         2/3         3/1
             /     \     /     \     /     \     /     \
niveau 3 :  1/4   4/3   3/5   5/2   2/5   5/3   3/4   4/1
```

> [!PIEGE]
> Fils gauche de $n/d$ : $n/(n+d)$ (le dénominateur augmente) ; fils droit : $(n+d)/d$ (le numérateur augmente). Ne pas inverser.

### Q21
> [!INDICATION]
> En OCaml, les arguments d'un constructeur sont évalués avant de construire le nœud. Comment différer le calcul de chaque fils pour éviter de construire une infinité de nœuds ?

#### Solution

```ocaml
type fraction = { n : int; d : int }
type arbre = Noeud of fraction * (unit -> arbre) * (unit -> arbre)
```

Chaque fils est donné par une fonction que l'on appelle avec `()` pour obtenir le sous-arbre correspondant. Ainsi, on peut décrire l'arbre infini sans construire d'avance tous ses niveaux.

### Q22
> [!INDICATION]
> Récurrence sur le niveau de l'arbre. Au rang $k+1$, utiliser l'identité $n \wedge (n+d) = n \wedge d$ (et sa symétrique).

#### Solution
Récurrence sur le niveau $k$ : au niveau 0, $1 \wedge 1 = 1$.
Si $n/d$ (niveau $k$) vérifie $n \wedge d = 1$, ses fils $n/(n+d)$ et $(n+d)/d$ vérifient :

$$
\begin{aligned}
n \wedge (n+d) &= n \wedge d = 1,\\
(n+d) \wedge d &= n \wedge d = 1.
\end{aligned}
$$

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
> Après avoir vérifié la positivité des deux arguments, calculer leur PGCD. Dans quel cas renvoyer directement l'enregistrement ? Sinon, sur quelles valeurs rappeler `fraction` ?

#### Solution

```ocaml
let rec fraction n d =
  if n <= 0 || d <= 0 then
    failwith "fraction : n et d doivent etre strictement positifs"
  else
    let g = pgcd (n, d) in
    if g = 1 then { n = n; d = d }
    else fraction (n / g) (d / g)
```

L'unique appel récursif éventuel porte sur deux entiers strictement positifs et premiers entre eux, puisque l'on a divisé les deux arguments par leur PGCD.

### Q25
> [!INDICATION]
> Égalité de deux fils gauches : $\frac{k}{k+l} = \frac{n}{n+d}$. Produits en croix, simplifier, conclure que $k/l = n/d$ ; utiliser l'irréductibilité (Q22) pour passer de l'égalité des fractions à l'égalité des couples.

> [!INDICATION]
> Même démarche pour les fils droits : $\frac{k+l}{l} = \frac{n+d}{d}$ conduit à la même équation $kd = nl$.

#### Solution
Fils gauches égaux : $\frac{k}{k+l} = \frac{n}{n+d}$ donne $k(n+d) = n(k+l)$, soit $kd = nl$, donc $\frac{k}{l} = \frac{n}{d}$ ; les fractions étant irréductibles (Q22), $k = n$ et $l = d$.
Fils droits égaux : $\frac{k+l}{l} = \frac{n+d}{d}$ donne $d(k+l) = l(n+d)$, soit à nouveau $dk = nl$, d'où la même conclusion.

> [!METHODE]
> La valeur d'un fils et son côté déterminent la valeur du parent. Il reste à démontrer en Q29 qu'une même valeur ne peut pas occuper deux positions distinctes dans l'arbre.

### Q26
> [!INDICATION]
> Suivre le dénominateur après chaque déplacement à gauche. Pour les déplacements à droite, quelle quantité ajoute-t-on à la valeur du nœud à chaque étape ?

#### Solution
Pour $j=0$, la valeur de départ $N=n/d$ vaut bien $n/(d+0n)$. Si, après $j$ déplacements à gauche, on atteint $n/(d+jn)$, son fils gauche vaut

$$\frac{n}{n+(d+jn)}=\frac{n}{d+(j+1)n}.$$

Par récurrence, pour $j=k$, on obtient

$$\boxed{\text{suite de } k \text{ fils gauches de } N : \quad \frac{N}{1 + kN} = \frac{n}{d + kn}}$$

Suite de $k$ fils droits de $N$ (sans démonstration, par convention du sujet) : $N + k = \frac{n + kd}{d}$.

### Q27
> [!INDICATION]
> Écrire les niveaux de l'arbre de Q20 et les lire de gauche à droite, niveau par niveau, après $v_0 = 0$.

#### Solution
$$\boxed{(v_0,\dots,v_7) = \left(0,\ 1,\ \tfrac{1}{2},\ 2,\ \tfrac{1}{3},\ \tfrac{3}{2},\ \tfrac{2}{3},\ 3\right)}$$

($v_8 = 1/4$.)

### Q28
> [!INDICATION]
> Récurrence sur $n + d$. Au rang $n+d$, distinguer $n < d$ et $n > d$ : exhiber le parent de $n/d$ (fraction irréductible de somme strictement plus petite)
> et vérifier que $n/d$ en est bien le fils gauche (si $n<d$) ou droit (si $n>d$).

#### Solution
Récurrence forte sur $n+d$ pour les fractions irréductibles : si $n+d = 2$, c'est $1/1$, racine. Pour $n+d>2$, l'irréductibilité exclut $n=d$.

Si $n < d$ : $n/(d-n)$ est irréductible de somme $d < n+d$, donc dans l'arbre (hypothèse de récurrence), et son fils gauche est $\frac{n}{n+(d-n)} = \frac{n}{d}$.

Si $n > d$ : $(n-d)/d$ est irréductible de somme $n < n+d$, donc dans l'arbre, et son fils droit est $\frac{(n-d)+d}{d} = \frac{n}{d}$.

> [!PIEGE]
> Ne pas oublier de vérifier l'irréductibilité du parent (elle se déduit de $n \wedge (d-n) = n \wedge d$) : l'hypothèse de récurrence ne s'applique qu'aux fractions irréductibles.

### Q29
> [!INDICATION]
> S'il existe deux nœuds distincts de même valeur, choisir une telle paire dont la somme des profondeurs est minimale. Que dit la comparaison de leur valeur avec 1 ?

> [!INDICATION]
> Appliquer Q25 aux parents. Pourquoi formeraient-ils une nouvelle paire de nœuds distincts contredisant la minimalité ?

#### Solution
Un fils gauche a une valeur strictement inférieure à 1 et un fils droit une valeur strictement supérieure à 1. Seule la racine vaut 1.

Supposons qu'il existe deux nœuds distincts de même valeur et choisissons une telle paire dont la somme des profondeurs est minimale. Ces nœuds sont tous deux fils gauches ou tous deux fils droits. Leurs parents sont donc distincts, puisqu'un parent n'a qu'un fils de chaque côté.

D'après Q25, ces deux parents ont la même valeur. Or la somme de leurs profondeurs est inférieure de deux à celle de la paire choisie, ce qui contredit sa minimalité. Ainsi, aucune fraction n'apparaît deux fois.

### Q30
> [!INDICATION]
> Quel ensemble les nœuds de l'arbre énumèrent-ils d'après Q28 et Q29 ? Quel est le rôle du terme initial ?

#### Solution
Le parcours en largeur visite chaque nœud une fois, chaque niveau étant fini. D'après Q28 et Q29, l'application $i\mapsto v_i$ est donc une bijection de $\mathbb{N}^*$ sur les rationnels strictement positifs $\mathbb{Q}_+^*$.

Aucun nœud ne vaut 0. En ajoutant $v_0=0$, on obtient bien **une bijection de $\mathbb{N}$ sur $\mathbb{Q}_+$**. Ainsi $\mathbb{Q}_+$ est dénombrable.

### Q31
> [!INDICATION]
> Montrer par récurrence sur le niveau $k$ que le niveau $k$ est formé des $v_{2^k}, \dots, v_{2^{k+1}-1}$ :
> le parcours en largeur place les fils du nœud de rang $j$ (à partir de 0) du niveau $k$ aux rangs $2j$ et $2j+1$ du niveau $k+1$.

#### Solution
Récurrence sur $k$ : niveau 0 = $v_1$.
Si le niveau $k$ est $v_{2^k}, \dots, v_{2^{k+1}-1}$, le suivant commence à l'indice $2^{k+1}$ et contient deux fois plus de nœuds, soit $2^{k+1}$. Son dernier indice est donc $2^{k+2}-1$.

Les positions dans chaque niveau sont comptées à partir de 0. Le nœud $v_{2^k+j}$ de rang $j$ a pour fils les nœuds de rangs $2j$ et $2j+1$ du niveau $k+1$,
c'est-à-dire $v_{2^{k+1}+2j} = v_{2(2^k+j)}$ et $v_{2(2^k+j)+1}$. Ainsi, pour tout $i\geq 1$,

$$
\boxed{\begin{aligned}
\text{fils gauche de } v_i &= v_{2i},\\
\text{fils droit de } v_i &= v_{2i+1}.
\end{aligned}}
$$

> [!METHODE]
> Numérotation « tas » d'un arbre binaire complet parcouru en largeur : les fils du nœud $i$ (racine = 1) sont $2i$ et $2i+1$. Incontournable pour relier arbre et suite.

### Q32
> [!INDICATION]
> Appliquer les deux relations $s_{2i} = s_i$ et $s_{2i+1} = s_i + s_{i+1}$ dans l'ordre des indices, à partir de $s_0 = 0$, $s_1 = 1$.

#### Solution

$$\boxed{(s_0,\dots,s_9) = (0,\ 1,\ 1,\ 2,\ 1,\ 3,\ 2,\ 3,\ 1,\ 4)}$$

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
> Récurrence forte sur $m$.
> Pour $m = 2i$ ou $2i+1$ ($i \geq 1$, $i < m$), utiliser Q31 (fils de $v_i$) et l'hypothèse $v_i = s_i/s_{i+1}$, puis les relations de définition de Stern.

#### Solution
On raisonne par récurrence forte. On a $v_0 = 0 = s_0/s_1$ et $v_1 = 1 = s_1/s_2$. Pour $m\geq 2$, écrire $m=2i$ ou $m=2i+1$.

Comme $1\leq i<m$, l'hypothèse de récurrence donne $v_i=s_i/s_{i+1}$. On applique Q31 puis les relations de Stern.

$$
\begin{aligned}
v_{2i} &= \frac{v_i}{1+v_i}\\
       &= \frac{s_i}{s_i + s_{i+1}}\\
       &= \frac{s_{2i}}{s_{2i+1}},\\[4pt]
v_{2i+1} &= 1 + v_i\\
         &= \frac{s_i+s_{i+1}}{s_{i+1}}\\
         &= \frac{s_{2i+1}}{s_{2i+2}}.
\end{aligned}
$$

$$\boxed{\forall i \in \mathbb{N},\quad v_i = \frac{s_i}{s_{i+1}}}$$

### Q35
> [!INDICATION]
> Dans quel ordre les deux enfants d'un même nœud sont-ils visités ? En déduire la partie entière du premier, puis calculer son image par $f$.

#### Solution
Notons $n/d$ le parent commun. Le parcours visite le fils gauche $v_i$ juste avant le fils droit $v_{i+1}$. Ainsi $v_i = \frac{n}{n+d} < 1$, donc $\lfloor v_i\rfloor = 0$ et

$$
\begin{aligned}
f(v_i) &= \frac{1}{1 - \frac{n}{n+d}}\\
     &= \frac{n+d}{d}\\
     &= v_{i+1}
\end{aligned}
$$

$$\boxed{v_{i+1} = f(v_i)}$$

### Q36
> [!INDICATION]
> Où se trouve le successeur du dernier nœud d'un niveau ? Utiliser Q26 à partir de la racine pour calculer les valeurs de ces deux nœuds.

#### Solution
Depuis la racine, on atteint $v_i$ en suivant $k$ fois le fils droit. Son successeur est le premier nœud du niveau suivant, obtenu en suivant $k+1$ fois le fils gauche. D'après Q26, $v_i = 1 + k$ est entier et $v_{i+1} = \frac{1}{1+(k+1)} = \frac{1}{k+2}$. Ainsi

$$
\begin{aligned}
f(v_i) &= \frac{1}{1 + 2(k+1) - (k+1)}\\
     &= \frac{1}{k+2}\\
     &= v_{i+1}
\end{aligned}
$$

$$\boxed{v_{i+1} = f(v_i)}$$

### Q37
> [!INDICATION]
> Remonter de $n/d$ vers la racine : si $n < d$, le nœud est un fils gauche et son parent est $n/(d-n)$ ; si $n > d$, c'est un fils droit et le parent est $(n-d)/d$. Construire la liste à l'envers, puis utiliser `rev`.

#### Solution

```ocaml
type direction = G | D

let rec chemin_aux f =
  if f.n = 1 && f.d = 1 then []
  else if f.n < f.d then G :: chemin_aux (fraction f.n (f.d - f.n))
  else D :: chemin_aux (fraction (f.n - f.d) f.d)

let chemin f = rev (chemin_aux f)
```

> [!PIEGE]
> Comme les fractions sont irréductibles, $n=d$ équivaut ici à $n=d=1$. À chaque remontée, la somme $n+d$ diminue strictement. L'énoncé impose de construire le parent avec `fraction` et autorise la fonction `rev` pour remettre les directions dans l'ordre.

### Q38
> [!INDICATION]
> Partir de la racine `fraction 1 1` et appliquer les déplacements un à un : `G` envoie $n/d$ sur $n/(n+d)$, `D` sur $(n+d)/d$. Fonction auxiliaire récursive sur la liste de directions.

#### Solution

```ocaml
let rec noeud_aux f dirs =
  match dirs with
  | [] -> f
  | G :: q -> noeud_aux (fraction f.n (f.n + f.d)) q
  | D :: q -> noeud_aux (fraction (f.n + f.d) f.d) q

let noeud dirs = noeud_aux (fraction 1 1) dirs
```

(Vérification : `noeud [D;D;G;D]` = 7/4.)

### Q39
> [!INDICATION]
> Les chemins des ancêtres communs sont les préfixes communs des deux chemins (Q37). Quelle longueur de préfixe choisir pour atteindre l'ancêtre le plus profond avec `noeud` (Q38) ?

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
> Dans le parcours en largeur, si $v_i$ et $v_{i+1}$ (profondeur $k$) ont pour premier ancêtre commun $v_p$ à $k'$ niveaux au-dessus et ne sont pas frères,
> alors $v_i$ est le nœud **le plus à droite** du sous-arbre gauche de $v_p$ au niveau $k$, et $v_{i+1}$ le **plus à gauche** du sous-arbre droit.

> [!INDICATION]
> Le chemin « le plus à droite » ne contient que des `D`, « le plus à gauche » que des `G`. Donner les deux listes (longueur $k'$), avec la première direction qui diverge.

#### Solution
Chemin de $v_p$ à $v_i$ (dernier nœud à droite du sous-arbre gauche) : un `G` suivi de $k'-1$ `D`. Chemin de $v_p$ à $v_{i+1}$ (premier nœud à gauche du sous-arbre droit) : un `D` suivi de $k'-1$ `G` :

$$\boxed{[G; D; \dots; D] \ (k' \text{ termes}) \qquad [D; G; \dots; G] \ (k' \text{ termes})}$$

(Exemple : $v_5 = 3/2$ et $v_6 = 2/3$, ancêtre commun la racine, chemins `[G;D]` et `[D;G]`.)

### Q41
> [!INDICATION]
> Poser $v_p = n/d$ et $a = n+d$. D'après Q40, $v_i$ vaut $n/a$ puis $k'-1$ fois « +1 » (fils droit),
> et $v_{i+1}$ vaut $a/d$ puis $k'-1$ fils gauches (formule de Q26).

> [!INDICATION]
> Calculer $\lfloor v_i \rfloor$ (utiliser $0 < n/a < 1$), puis $f(v_i)$, et comparer avec l'expression de $v_{i+1}$ : les dénominateurs $k'a - n$ et $d + (k'-1)a$ sont égaux.

#### Solution
Avec $v_p = n/d$, $a = n+d$ : $v_i = \frac{n}{a} + (k'-1)$, donc $\lfloor v_i \rfloor = k'-1$ car $0 < n/a < 1$, d'où :

$$f(v_i) = \frac{1}{1 + 2(k'-1) - v_i} = \frac{a}{k'a - n}$$

et $v_{i+1} = \frac{a/d}{1 + (k'-1)a/d} = \frac{a}{d + (k'-1)a}$. Or $k'a - n = (k'-1)n + k'd = d + (k'-1)a$, donc :

$$\boxed{v_{i+1} = f(v_i)}$$

#### Compléments de cours — Partie III (Calkin-Wilf, Stern, chemins)

**Arbre de Calkin-Wilf.** Racine $1/1$ ; fils de $n/d$ : gauche $n/(n+d)$ ($< 1$), droit $(n+d)/d$ ($> 1$). Tout rationnel strictement positif sous forme irréductible y apparaît exactement une fois (Q28, Q29).
Le parcours en largeur donne la suite $(v_i)$ : $v_0 = 0$, puis numérotation « tas » : pour $i\geq 1$, fils de $v_i$ = $v_{2i}, v_{2i+1}$ (Q31).

**Suite de Stern** : $s_0=0$, $s_1=1$, $s_{2i}=s_i$, $s_{2i+1}=s_i+s_{i+1}$, et $v_i = s_i/s_{i+1}$ (Q34).

**Chemins.** Le chemin de la racine à $n/d$ se lit en remontant : parent de $n/d$ = $n/(d-n)$ si $n<d$ (le nœud est fils gauche), $(n-d)/d$ si $n>d$ (fils droit). Le premier ancêtre commun de deux nœuds est le nœud atteint en suivant le plus long préfixe commun de leurs chemins.

**Successeur dans l'énumération.** Pour tout $i\geq 1$, $v_{i+1} = f(v_i)$ avec $f(x) = \frac{1}{1 + 2\lfloor x\rfloor - x}$ : si $v_i$ est fils gauche, $\lfloor v_i\rfloor = 0$ et $f(v_i) = 1/(1-v_i)$ = son frère droit (Q35) ;
si $v_i$ est le dernier nœud à droite du niveau $k$, $v_i = k+1$ entier et $f(v_i) = 1/(k+2)$ = premier nœud du niveau $k+1$ (Q36) ; sinon, via le premier ancêtre commun et les chemins `[G;D;…;D]` / `[D;G;…;G]` (Q40, Q41).

## Bilan

**Méthodes à retenir** :

- **Automates augmentés** : la condition « toute fenêtre de $s+1$ états rencontre $O$ » équivaut à « tout bloc maximal d'états hors de $O$ a une longueur $\leq s$ » ;
  elle se lit sur les indices des états de $O$ (Q5 : $i_0 \leq s$, $i_k \geq l-s$, écarts $\leq s+1$) et se reconnaît par un automate à mémoire bornée $Q \times \llbracket 0,s\rrbracket$ (Q6).
  Un calcul réussi évitant $O$ a au plus $s-1$ transitions (Q4).
  Sur l'exemple, $L_2(A_{\{q_0\}}) = b^*aa$ et $L_2(A_{\{q_1\}}) = \{aa,baa,aab,baab\}$. Pour $O=\emptyset$, le cardinal est nul si $s\leq 2$ et vaut $(s-2)(s-1)/2$ sinon.
- **Tas binomiaux (Python)** : codage `(r, fils)`/`None` ; `ArbreBinomial` = min des racines en racine, autre arbre en dernier fils ; ordre = nombre de fils, taille $2^k$ ; tas = liste indicée par l'ordre, signature = binaire de $|T|$, $k = \lfloor\log_2|T|\rfloor$ ; minimum en $O(\log|T|)$ ; insertion par retenue binaire en $O(\log|T|)$ si les fusions sont à coût constant (Q16–Q18).
- **Calkin-Wilf et Stern (OCaml fonctionnel)** : irréductibilité ($p \wedge (p+q) = p \wedge q$), unicité (Q25, Q29), surjectivité par récurrence sur $n+d$ (Q28) → bijection (Q30) ; pour $i\geq 1$, fils de $v_i$ = $v_{2i}, v_{2i+1}$ (Q31) ;
  $v_i = s_i/s_{i+1}$ (Q34) ; chemins par remontée vers la racine (Q37–Q39) ; pour $i\geq 1$, successeur $v_{i+1} = f(v_i)$ dans les trois cas (Q35, Q36, Q41).

**Pré-requis à revoir** : automates finis non déterministes et langages reconnus ; récurrence (simple et forte) ; listes et tuples Python, complexité en $O(\log n)$ ; types récursifs et récursion en OCaml, `match`, records ; arithmétique (pgcd, partie entière) ; arbres binaires et parcours en largeur.

**Questions classiques transposables à d'autres sujets** : Q3 (dénombrement par somme d'entiers consécutifs), Q4–Q6 (contrainte de fenêtres → automate à mémoire bornée), Q9/Q11 (récurrence sur la définition d'arbre binomial), Q14/Q18 (signature = binaire de la taille, retenue), Q22/Q25/Q28/Q29 (propriétés arithmétiques de l'arbre de Calkin-Wilf), Q31 (numérotation tas d'un arbre binaire), Q34 (lien suite de Stern / fractions), Q37–Q41 (chemins, ancêtre commun, successeur).
