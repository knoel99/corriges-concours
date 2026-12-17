# CCINP MP — Informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 14 h – 18 h, **calculatrices interdites**). Le sujet comporte **trois parties indépendantes et 37 questions** :

- **Partie I — Logique et calcul des propositions (Q1–Q7)** : un « comportement manichéen » (sur un même sujet de conversation, toutes les affirmations sont vraies, ou toutes sont fausses) traduit en formules du calcul des propositions, puis résolu par les lois de De Morgan et la distributivité (Q1–Q3) et par table de vérité (Q4–Q7) ;
- **Partie II — Algorithmique et programmation, Informatique pour tous (Q8–Q11, Python)** : la recherche dichotomique `position` — trace d'exécution, preuve par invariant de boucle, terminaison par variant, complexité dans le pire cas ;
- **Partie III — Automates et langages (Q12–Q37)** : représentations des mots/langages/automates en CaML récursif (option) et en Python itératif (Informatique pour tous), langages reconnus par E1 et E2, validité et reconnaissance d'un mot, puis l'opérateur de produit synchronisé $\parallel_S$ sur les mots, les langages et les automates, avec les preuves de Q35–Q37.

**Règles du sujet à respecter dans le code** : fonctions Python non récursives (sauf Q31) ; fonctions CaML récursives ou à auxiliaires récursives, sans `for`/`while`, sans références, sans exceptions.

**Difficulté et gestion du temps** : 4 h pour 37 questions, soit environ 6 minutes par question en moyenne. Les questions rapides et sûres : Q1–Q7 (logique), Q8, Q13–Q17 (code court), Q18, Q26, Q33. Les questions longues : Q9–Q11 (preuves de programme), Q27–Q29 (récurrences), Q36–Q37 (théorie des automates). Ne pas rester bloqué sur une preuve : avancer et y revenir.

**Questions abordables à ne pas manquer** : Q1–Q3 (traduction + De Morgan), Q6 (table de vérité), Q8 (trace), Q10 (variant $f-d$), Q13/Q16 (code 3 lignes), Q18 (expressions régulières), Q26 (synchronisation pas à pas), Q33 (produit émondé).

**Limite de la source** : les graphes des automates (Exemples III.1 à III.4) sont illisibles dans l'extraction texte ; mais les relations de transition $\gamma_1$ et $\gamma_2$ sont données explicitement en extension. Toutes les constructions (langages de Q18, émondage de Q33) se font depuis ces ensembles ; rien n'est inventé.

## Partie I — Logique et calcul des propositions

Cette partie traduit un énoncé en formules propositionnelles, puis élimine les cas contradictoires. **Rappel de cours** : les lois de De Morgan sont $\neg(A \vee B) = \neg A \wedge \neg B$ et $\neg(A \wedge B) = \neg A \vee \neg B$ ; la distributivité de $\wedge$ sur $\vee$ ; une équivalence $A \Leftrightarrow B$ signifie $(A \wedge B) \vee (\neg A \wedge \neg B)$ ; en résolution, on distingue les cas « toutes vraies » et « toutes fausses » et l'on écarte ceux qui mènent à une contradiction ($P \wedge \neg P$).

### Q1
> [!INDICATION]
> « Toutes les affirmations du même sujet sont de même nature » : que signifie cette phrase pour les valeurs de vérité de X1 et Z1 ?

> [!INDICATION]
> Traduire « X1 et Z1 sont toutes deux vraies, ou toutes deux fausses » avec $\wedge$, $\vee$, $\neg$.

#### Solution
Sur le premier sujet, X et Z ont des affirmations de même nature : ou toutes deux vraies, ou toutes deux fausses :

$$\boxed{(X_1 \wedge Z_1) \vee (\neg X_1 \wedge \neg Z_1)}$$

c'est-à-dire l'équivalence $X_1 \Leftrightarrow Z_1$.

> [!METHODE]
> « Même nature » (vérité/mensonge) se traduit toujours par une équivalence entre les formules.

### Q2
> [!INDICATION]
> Quelles variables propositionnelles X affirme-t-il, au total ? « Ou alors » est une disjonction.

> [!INDICATION]
> Z contredit quelle affirmation précise de X (« il ne s'y trouve pas » — « y » = la vallée) ?

#### Solution
X affirme que le village est dans la vallée, « ou alors dans les collines » (disjonction) ; Z affirme qu'il n'est pas dans la vallée :

$$\boxed{X_1 = V \vee C}$$

$$\boxed{Z_1 = \neg V}$$

> [!PIEGE]
> Ne pas lire « ou alors dans les collines » comme une seconde affirmation indépendante ($V \wedge C$) : « ou alors » exprime une alternative, donc $V \vee C$. Et « il ne s'y trouve pas » porte sur la vallée seule : $Z_1 = \neg V$, pas $\neg(V \vee C)$.

### Q3
> [!INDICATION]
> Poser la contrainte de Q1, puis distinguer les deux cas : X1 et Z1 vraies, puis fausses.

> [!INDICATION]
> Dans chaque cas, substituer X1 et Z1 (Q2), développer avec la distributivité et De Morgan, et repérer le cas qui contient une contradiction.

#### Solution
**Cas 1** : $X_1$ et $Z_1$ vraies, soit $(V \vee C) \wedge \neg V$. Par distributivité :

$$(V \wedge \neg V) \vee (C \wedge \neg V)$$

Le premier terme est faux, il reste $C \wedge \neg V$.

**Cas 2** : $X_1$ et $Z_1$ fausses, soit $\neg(V \vee C) \wedge \neg(\neg V)$. Par De Morgan, $\neg(V \vee C) = \neg V \wedge \neg C$, d'où :

$$(\neg V \wedge \neg C) \wedge V$$

qui vaut faux (contradiction $V \wedge \neg V$). Le cas 2 est impossible.

$$
\boxed{C = \text{vrai} \text{ et } V = \text{faux} \;:\; \textbf{le village se trouve dans les collines}}$$

### Q4
> [!INDICATION]
> Même lecture que Q1, avec trois formules cette fois : écrire « toutes vraies ou toutes fausses ».

#### Solution
Sur le second sujet, les trois affirmations X2, Y2, Z2 sont de même nature :

$$\boxed{(X_2 \wedge Y_2 \wedge Z_2) \vee (\neg X_2 \wedge \neg Y_2 \wedge \neg Z_2)}$$

### Q5
> [!INDICATION]
> X fait deux affirmations sur le second sujet : lesquelles, en fonction de G et D ?

> [!INDICATION]
> Y affirme une implication : réécrire $M \Rightarrow \neg D$ avec $\neg$ et $\vee$. Z affirme « tu as raison » (il reprend G) et « le milieu n'y conduit pas ».

#### Solution
$$\boxed{X_2 = G \wedge D}$$

$$\boxed{Y_2 = (M \Rightarrow \neg D) = \neg M \vee \neg D}$$

$$\boxed{Z_2 = G \wedge \neg M}$$

> [!PIEGE]
> L'implication $A \Rightarrow B$ vaut $\neg A \vee B$ : ne pas oublier de nier la conclusion en même temps que l'hypothèse.

### Q6
> [!INDICATION]
> Dresser la table de vérité des 8 affectations de (G, M, D) ; y lire X2, Y2, Z2 (Q5) et la contrainte de Q4.

> [!INDICATION]
> Quelles lignes satisfont la contrainte ? Quelle variable a la même valeur dans toutes ces lignes ?

#### Solution
| $G$ | $M$ | $D$ | $X_2 = G \wedge D$ | $Y_2 = \neg M \vee \neg D$ | $Z_2 = G \wedge \neg M$ | manichéen |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 | **1** |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 1 | 1 | **1** |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

Deux modèles satisfont la contrainte : $(G,M,D) = (0,1,1)$ et $(G,M,D) = (1,0,1)$. Dans les deux, $D = 1$ :

$$
\boxed{\textbf{Le chemin de droite conduit au village} \; (D = \text{vrai dans tout modèle})}$$

> [!METHODE]
> Quand une question demande « lequel prendre », chercher la variable vraie dans **tous** les modèles : ici c'est D, pas G ni M.

### Q7
> [!INDICATION]
> « Tous ont menti » se traduit par X2 = Y2 = Z2 = faux : relire la table de Q6.

#### Solution
« Les trois participants ont menti » signifie $X_2 = Y_2 = Z_2 = \text{faux}$, ce qui correspond exactement au premier modèle de la table de Q6 : $G = 0$, $M = 1$, $D = 1$.

$$
\boxed{\text{Oui : on peut prendre le chemin du milieu et celui de droite (mais pas celui de gauche)}}$$

## Partie II — Algorithmique et programmation (Informatique pour tous)

Cette partie étudie la recherche dichotomique `position` : exécution pas à pas, preuve de correction par invariant, terminaison par variant, complexité. **Rappel de cours** : un invariant de boucle est une propriété vraie avant la boucle et conservée par chaque itération, vraie donc en sortie ; un variant est un entier positif qui décroît strictement à chaque itération, ce qui garantit la terminaison ; la boucle `while (d < f)` maintient un intervalle $[d,f]$ contenant la position cherchée.

### Q8
> [!INDICATION]
> Exécuter la boucle à la main : à chaque tour, calculer m = d + (f-d)//2, la ligne affichée par print, puis la branche choisie.

> [!INDICATION]
> La fonction modifie-t-elle la liste p passée en paramètre ?

#### Solution
Exécution de `position(9, exemple)` avec `exemple = [1, 4, 7, 9, 12, 15]` :

- $d = 0$, $f = 5$ : $m = 0 + (5-0)//2 = 2$, affichage `9 0 2 5 1 7 15` ; comme $p[2] = 7 < 9$, on pose $d = m + 1 = 3$ ;
- $d = 3$, $f = 5$ : $m = 3 + (5-3)//2 = 4$, affichage `9 3 4 5 9 12 15` ; comme $9 < p[4] = 12$, on pose $f = m - 1 = 3$ ;
- $d = f = 3$ : la boucle s'arrête, la fonction renvoie `3`.

Affichages produits :

```
9 0 2 5 1 7 15
9 3 4 5 9 12 15
```

$$
\boxed{resultat = 3 \quad (\text{et } p_3 = 9)}$$

La liste `exemple` n'est jamais modifiée (aucune affectation dans `p`) :

$$
\boxed{exemple = [1,\, 4,\, 7,\, 9,\, 12,\, 15] \text{ (inchangée)}}$$

> [!PIEGE]
> Attention à `m = d + (f-d)//2` : la division entière porte sur $(f-d)$, pas sur $f$ seul ; et `f = d = m` (branche `else`) casse la boucle en posant les deux bornes égales.

### Q9
> [!INDICATION]
> Vérifier l'initialisation de l'invariant proposé, puis sa conservation dans chacune des trois branches (v < p[m], p[m] < v, égalité).

> [!INDICATION]
> Dans les branches de rétrécissement, utiliser la stricte croissance de p et l'existence d'un indice i de [d,f] avec p_i = v pour localiser i par rapport à m. Conclure en sortie de boucle (d = f = r).

#### Solution
Montrons que $P(d,f) :\ 0 \le d \le f \le n \wedge \exists i \in [d,f],\ p_i = v$ est un invariant.

**Initialisation** : $d = 0$, $f = n$ ; (iii) donne $\exists i \in [0,n],\ p_i = v$. ✓

**Conservation** : en entrant dans le corps, $d < f$ et $m = d + \lfloor(f-d)/2\rfloor$ vérifie $d \le m \le f-1$.

- Si $v < p_m$ : l'indice $i \in [d,f]$ avec $p_i = v$ vérifie $p_i < p_m$, donc $i < m$ (stricte croissance) ; ainsi $i \in [d, m-1]$ et $d \le m-1$. Nouvel intervalle $[d, m-1]$, avec $m-1 \le f-1 \le n$. ✓
- Si $p_m < v$ : on a $i > m$, donc $i \in [m+1, f]$ ; comme $m \le f-1$, $m+1 \le f$. Nouvel intervalle $[m+1, f]$. ✓
- Sinon $p_m = v$ : on pose $d = f = m$, et l'invariant tient avec $i = m \in [m,m]$, $0 \le m \le n$. ✓

**Conclusion** : en sortie, $\neg(d < f)$ et l'invariant donnent $d = f = r$. L'invariant fournit $i \in [r,r]$ avec $p_i = v$, donc $i = r$ :

$$
\boxed{v = p_r = p_{position(v,p)}}$$

> [!METHODE]
> Pour prouver qu'une boucle de dichotomie trouve la valeur : invariant « l'intervalle contient un indice solution », et stricte croissance pour localiser la solution par rapport au milieu.

### Q10
> [!INDICATION]
> Chercher un variant : quelle quantité entière décroît strictement à chaque itération ?

> [!INDICATION]
> Dans chaque branche, minorer la diminution de ce variant (utiliser d ≤ m ≤ f-1 tant que d < f).

#### Solution
$f - d$ est un variant. Tant que la boucle tourne, $d < f$ donc $f-d \ge 1$ et $d \le m \le f-1$ :

- si $v < p_m$ : nouveau $f-d = m-1-d \le f-d-2 < f-d$ ;
- si $p_m < v$ : nouveau $f-d = f-m-1 \le f-d-1 < f-d$ ;
- sinon : nouveau $f-d = 0 < f-d$.

L'entier $f-d$ décroît strictement d'au moins 1 par itération tout en valant $\ge 1$ en entrée d'itération : la boucle termine.

$$
\boxed{\text{La fonction } position \text{ termine quelles que soient } v \text{ et } p}$$

> [!METHODE]
> Terminaison d'une boucle sur un intervalle : le variant naturel est la longueur de l'intervalle $f-d$.

### Q11
> [!INDICATION]
> Quelles valeurs de v font tourner la boucle le plus longtemps ? (Penser au cas où v n'est pas dans p.)

> [!INDICATION]
> Montrer qu'à chaque itération (tant que f-d ≥ 2) l'écart f-d est au moins divisé par deux ; en déduire le nombre d'itérations, puis la complexité (chaque itération est en temps constant).

#### Solution
**Pire cas** : $v \notin \mathrm{codom}(p)$, par exemple $p = \langle 0, 1, \dots, n \rangle$ et $v = -1$ (ou $v = n+1$, ou toute valeur entre deux $p_i$ consécutifs) : la boucle tourne jusqu'à $d = f$.

**Complexité** : tant que $f-d \ge 2$, le nouvel écart vaut au plus $\lceil(f-d)/2\rceil - 1$ (branche $p_m < v$) ou $\lfloor(f-d)/2\rfloor - 1$ (branche $v < p_m$), donc au plus $(f-d)/2$ : l'intervalle est au moins réduit de moitié par itération. Nombre d'itérations $\le \lceil \log_2(n+1) \rceil + 1$, chacune en temps constant :

$$
\boxed{\text{pire cas : } O(\log n) \text{ pour une séquence de taille } n+1, \text{ soit } O(\log N),\ N = |p|}$$

> [!METHODE]
> Dichotomie = « couper en deux » : la taille de l'intervalle de recherche est divisée par deux à chaque tour, d'où le $O(\log N)$ ; le pire cas est atteint quand la valeur est absente (aucune sortie anticipée par la branche `else`).

## Partie III — Automates et langages

Cette partie enchaîne représentations des mots/langages/automates en CaML (récursif) et en Python (itératif), puis l'opérateur de synchronisation $\parallel_S$. **Rappel de cours** : un automate fini est un quintuplet $A = (Q, X, I, T, \gamma)$ avec $\gamma \subseteq Q \times X \times Q$ ; l'extension $\gamma^*$ aux mots est la fermeture réflexive et transitive ; $L(A) = \{m \in X^* \mid \exists i \in I, \exists d \in T, (i,m,d) \in \gamma^*\}$. Pour trouver $L(A)$ : écrire les équations $L_q = \bigcup_{(q,e,q') \in \gamma} e.L_{q'}$ (plus $\varepsilon$ si $q$ terminal) et éliminer (lemme d'Arden : $L = U \cup V.L$ avec $\varepsilon \notin V$ donne $L = V^*.U$).

### Q12
> [!INDICATION]
> Quels types CaML de base représentounit un symbole, un mot, un ensemble de symboles, un ensemble de mots ?

#### Solution
```ocaml
type alphabet = char list;;
type mot = char list;;
type langage = mot list;;
```

### Q13
> [!INDICATION]
> Fonction récursive sur le langage l : cas de base [], cas m :: q. Comment préfixer chaque mot en un seul parcours ?

#### Solution
```ocaml
let rec prefixer p l =
  match l with
  | [] -> []
  | m :: q -> (p @ m) :: prefixer p q;;
```

Un seul parcours du langage `l`.

> [!METHODE]
> « En un seul parcours » en fonctionnel = une récursion structurelle sur la liste, un appel par élément.

### Q14
> [!INDICATION]
> Compter les appels récursifs de prefixer : un par élément de l.

#### Solution
Un appel récursif par mot de `l`, soit exactement $|l|$ appels récursifs (hors coût de `p @ m`) :

$$
\boxed{|l| = O(|l|)}$$

### Q15
> [!INDICATION]
> En Python, quel type pour un symbole (str de taille 1), un mot, un alphabet, un langage ?

#### Solution
```python
# alphabet : str, ex. "abc"  |  mot : str, ex. "ab"  |  langage : list[str], ex. ["ab", ""]
```

### Q16
> [!INDICATION]
> Écrire une boucle for sur l, construire la liste des p + m.

#### Solution
```python
def prefixer(p, l):
    res = []
    for m in l:
        res.append(p + m)
    return res
```

### Q17
> [!INDICATION]
> Compter les itérations de la boucle for.

#### Solution
Une itération par mot de `l` :

$$
\boxed{|l| = O(|l|)}$$

### Q18
> [!INDICATION]
> Repérer d'abord les états puits non terminaux (D dans E1, H dans E2) : ils ne participent à aucun mot accepté. Quelles transitions restent utiles ?

> [!INDICATION]
> Écrire les équations de langages par état (lemme d'Arden) et éliminer pour obtenir une expression régulière.

#### Solution
**E1** : D est un puits non terminal ; états utiles A, B, C avec $(A,a,B)$, $(A,b,C)$, $(B,a,C)$, $(B,b,B)$, $(C,b,B)$. Avec $L_B = \varepsilon \cup b.L_B \cup a.L_C$, $L_C = b.L_B$, $L_A = a.L_B \cup b.L_C$ :

$$L_B = (b \cup ab)^*, \qquad L_A = a.L_B \cup b.L_C$$

$$
\boxed{L(E_1) = (a \cup bb)\,(b \cup ab)^*}$$

**E2** : H est un puits non terminal ; états utiles E, F, G avec $(E,a,F)$, $(E,c,G)$, $(F,b,G)$, $(G,a,G)$, $(G,c,F)$. Avec $L_G = \varepsilon \cup a.L_G \cup c.L_F$ et $L_F = b.L_G$ :

$$L_G = (a \cup cb)^*, \qquad L_E = c.L_G \cup a.L_F$$

$$
\boxed{L(E_2) = (c \cup ab)\,(a \cup cb)^*}$$

> [!PIEGE]
> Les graphes des exemples III.1/III.2 sont illisibles dans l'extraction texte : partir impérativement des ensembles $\gamma_1$, $\gamma_2$ donnés en extension, pas du dessin.

> [!METHODE]
> Langage d'un automate : éliminer les états puits, écrire $L_q = \bigcup e.L_{q'}$ (+ $\varepsilon$ si terminal), résoudre par Arden.

### Q19
> [!INDICATION]
> etat = int ; une transition est un triplet (origine, étiquette, destination) ; un automate est le quintuplet (Q, X, I, T, gamma). Traduire A=0, B=1, C=2, D=3.

#### Solution
```ocaml
type etat = int;;
type transition = etat * char * etat;;
type automate = etat list * alphabet * etat list * etat list * transition list;;

let expl_III_1 = (
  [0; 1; 2; 3],          (* Q : A=0, B=1, C=2, D=3 *)
  ['a'; 'b'; 'c'],       (* X *)
  [0],                   (* I *)
  [1],                   (* T *)
  [(0,'a',1); (0,'b',2); (0,'c',3);
   (1,'a',2); (1,'b',1); (1,'c',3);
   (2,'a',3); (2,'b',1); (2,'c',3);
   (3,'a',3); (3,'b',3); (3,'c',3)]
);;
```

### Q20
> [!INDICATION]
> La validité (définition III.2) exige I ⊆ Q, T ⊆ Q, et pour chaque transition (o,e,d) : o ∈ Q, e ∈ X, d ∈ Q. Un seul parcours de gamma suffit pour la dernière condition.

> [!INDICATION]
> Écrire des auxiliaires récursives membre (appartenance) et sous_ensemble, puis une récursion sur gamma.

#### Solution
```ocaml
let rec membre x l =
  match l with
  | [] -> false
  | t :: q -> (x = t) || membre x q;;

let rec sous_ensemble l1 l2 =
  match l1 with
  | [] -> true
  | x :: q -> membre x l2 && sous_ensemble q l2;;

let rec trans_ok q x gamma =
  match gamma with
  | [] -> true
  | (o, e, d) :: suite ->
      membre o q && membre e x && membre d q && trans_ok q x suite;;

let valider (q, x, i, t, gamma) =
  sous_ensemble i q && sous_ensemble t q && trans_ok q x gamma;;
```

### Q21
> [!INDICATION]
> Automate non déterministe : maintenir l'ensemble des états courants, initialisé à I ; à chaque lettre du mot, calculer les états accessibles en une transition.

> [!INDICATION]
> Un seul parcours du mot : récursion sur m, et à chaque lettre une seule passe sur gamma qui collecte les destinations des transitions (o, e, d) avec o dans l'ensemble courant. Conclure : un état courant est-il terminal ?

#### Solution
```ocaml
let rec un_pas gamma ens e =
  match gamma with
  | [] -> []
  | (o, e', d) :: q ->
      let r = un_pas gamma ens e q in
      if e' = e && membre o ens then d :: r else r;;

let rec avance gamma ens m =
  match m with
  | [] -> ens
  | e :: q -> avance gamma (un_pas gamma ens e) q;;

let rec touche_terminal t ens =
  match ens with
  | [] -> false
  | d :: q -> membre d t || touche_terminal t q;;

let accepter m (_, _, i, t, gamma) =
  touche_terminal t (avance gamma i m);;
```

> [!METHODE]
> Pour un automate non déterministe, la reconnaissance se fait par propagation d'ensembles d'états (construction de Thompson simplifiée), pas par un unique chemin.

### Q22
> [!INDICATION]
> Compter : combien d'appels de la fonction récursive sur le mot ? Combien d'appels de la passe sur gamma par lettre ?

#### Solution
`avance` : $|m|+1$ appels récursifs ; `un_pas` : $|\gamma|+1$ appels par lettre. Total :

$$
\boxed{(|m|+1)(|\gamma|+1) = O(|m| \cdot |\gamma|)}$$

### Q23
> [!INDICATION]
> Même représentation qu'en Q19, transposée en Python : tuples pour les transitions, listes pour Q, X, I, T, gamma.

#### Solution
```python
# etat = int ; transition = (origine, etiquette, destination) : tuple (int, str, int)
# automate = (Q, X, I, T, gamma) avec
#   Q, I, T : list[int] ; X : list[str] de taille 1 ; gamma : list[tuple[int, str, int]]
expl_III_1 = (
    [0, 1, 2, 3],            # Q : A=0, B=1, C=2, D=3
    ['a', 'b', 'c'],         # X
    [0],                     # I
    [1],                     # T
    [(0, 'a', 1), (0, 'b', 2), (0, 'c', 3),
     (1, 'a', 2), (1, 'b', 1), (1, 'c', 3),
     (2, 'a', 3), (2, 'b', 1), (2, 'c', 3),
     (3, 'a', 3), (3, 'b', 3), (3, 'c', 3)]
)
```

### Q24
> [!INDICATION]
> Tester I ⊆ Q et T ⊆ Q, puis parcourir gamma une seule fois en testant o ∈ Q, e ∈ X, d ∈ Q pour chaque transition.

#### Solution
```python
def valider(a):
    q, x, i, t, gamma = a
    for e in i:
        if e not in q:
            return False
    for e in t:
        if e not in q:
            return False
    for (o, e, d) in gamma:        # un seul parcours de gamma
        if o not in q or e not in x or d not in q:
            return False
    return True
```

### Q25
> [!INDICATION]
> Même idée qu'en CaML (Q21) : ensemble des états courants, une boucle sur chaque lettre de m, une passe sur gamma par lettre.

#### Solution
```python
def accepter(m, a):
    q, x, i, t, gamma = a
    ens = list(i)                  # ensemble des etats courants
    for e in m:                    # un seul parcours du mot m
        suiv = []
        for (o, et, d) in gamma:
            if et == e and o in ens:
                suiv.append(d)
        ens = suiv
    for d in ens:
        if d in t:
            return True
    return False
```

### Q26
> [!INDICATION]
> Appliquer les règles de la définition III.5 étape par étape : les deux mots commencent par a ∉ S (règle des deux x, union de deux branches) ; puis b ∈ S contre a ∉ S ; puis b contre b (symbole commun) ; enfin c contre d (deux x distincts, avec ε || d = d et c || ε = c).

#### Solution
Avec $S = \{b\}$, $m_1 = a.b.c$, $m_2 = a.b.d$ :

$$(a.b.c) \parallel_S (a.b.d) = a.\big((b.c) \parallel_S (a.b.d)\big) \cup a.\big((a.b.c) \parallel_S (b.d)\big)$$

Première branche : $(b.c) \parallel_S (a.b.d) = a.\big((b.c) \parallel_S (b.d)\big) = a.b.\big(c \parallel_S d\big)$ et $c \parallel_S d = c.d \cup d.c$, donc $\{a.a.b.c.d,\ a.a.b.d.c\}$. Seconde branche : $(a.b.c) \parallel_S (b.d) = a.\big((b.d) \parallel_S (b.c)\big) = \{a.b.d.c,\ a.b.c.d\}$. D'où :

$$
\boxed{(a.b.c) \parallel_{\{b\}} (a.b.d) = \{\,a.a.b.c.d,\ a.a.b.d.c\,\} = \{aabcd,\ aabdc\}}$$

> [!METHODE]
> Synchronisation sur S : les symboles de S doivent apparaître **aux mêmes positions** dans les deux mots (ils sont fusionnés) ; les symboles hors S s'intercalent librement en respectant l'ordre de chaque mot. Ici les deux b sont en position 2 dans les deux mots, et c, d s'intercalent après les deux a.

### Q27
> [!INDICATION]
> Récurrence sur |m1| + |m2| : traiter le cas m1 = m2 = ε, puis le cas où l'un est vide (règles ε || ε, (s.m) || ε = ∅, (x.m) || ε), puis le cas où les deux sont non vides (aucune règle ne produit ε).

#### Solution
Si $m_1 = m_2 = \varepsilon$ : $\varepsilon \parallel_S \varepsilon = \{\varepsilon\}$. Si $m_1 = \varepsilon \neq m_2$ : $\varepsilon \parallel_S (s.m) = \varnothing$ si $s \in S$, et $\varepsilon \parallel_S (x.m) = \{x.m\}$ si $x \notin S$ — jamais $\varepsilon$. Par commutativité, idem si $m_2 = \varepsilon$. Si les deux sont non vides, chaque règle produit $\varnothing$ ou des mots commençant par une lettre. D'où :

$$
\boxed{\varepsilon \in m_1 \parallel_S m_2 \;\Leftrightarrow\; (m_1 = \varepsilon \wedge m_2 = \varepsilon)}$$

### Q28
> [!INDICATION]
> Sens ⇐ immédiat par la règle du symbole commun. Sens ⇒ : si s.m ∈ m1 ||S m2, les mots ne peuvent pas être vides (sinon le langage ne contient pas de mot commençant par s ∈ S) ; tout mot de m1 ||S m2 commence par la première lettre de m1 ou celle de m2, donc ces deux lettres valent s, et la règle (s.m'1) ||S (s.m'2) = s.(m'1 ||S m'2) conclut.

#### Solution
(⇐) Si $m_1 = s.m'_1$, $m_2 = s.m'_2$, $m \in m'_1 \parallel_S m'_2$, alors $s.m \in s.(m'_1 \parallel_S m'_2) = m_1 \parallel_S m_2$.

(⇒) Si $s.m \in m_1 \parallel_S m_2$ : si l'un des mots est vide, le langage vaut $\{\varepsilon\}$, $\varnothing$ ou $\{x.m\}$ avec $x \notin S$ (règles avec $\varepsilon$) : aucun mot ne commence par $s \in S$. Donc $m_1 = a.m'_1$, $m_2 = b.m'_2$ non vides, et tout mot de $m_1 \parallel_S m_2$ commence par $a$ ou $b$ ; comme $s.m$ commence par $s$, $a = b = s$, d'où $m \in m'_1 \parallel_S m'_2$ par la règle du symbole commun. D'où :

$$
\boxed{s.m \in m_1 \parallel_S m_2 \;\Leftrightarrow\; \exists m'_1, m'_2,\ m_1 = s.m'_1 \wedge m_2 = s.m'_2 \wedge m \in m'_1 \parallel_S m'_2}$$

### Q29
> [!INDICATION]
> Sens ⇐ : si m1 = x.m'1 avec x ∉ S, la règle (x.m) ||S ε, la règle s contre x (par commutativité) et la première branche de la règle x1 contre x2 donnent toutes x.(...), donc x.m ∈ m1 ||S m2. Sens ⇒ : reprendre le raisonnement de Q28 ; si x est la première lettre de m1 (resp. m2), c'est la première (resp. seconde) disjonction qui conclut.

#### Solution
(⇐) Si $m_1 = x.m'_1$ et $m \in m'_1 \parallel_S m_2$, alors $x.m \in (x.m'_1) \parallel_S m_2$ (règle $(x.m) \parallel_S \varepsilon = x.(m \parallel_S \varepsilon)$ si $m_2 = \varepsilon$ ; règle $s$ contre $x$ par commutativité si $m_2$ commence par $s \in S$ ; branche $x_1.(m_1 \parallel_S (x_2.m_2))$ si $m_2$ commence par $y \notin S$). Symétriquement pour $m_2 = x.m'_2$.

(⇒) Si $x.m \in m_1 \parallel_S m_2$ : cas d'un mot vide traité comme en Q28 ; sinon $m_1 = a.m'_1$, $m_2 = b.m'_2$, tout mot commence par $a$ ou $b$, donc $x \in \{a,b\}$ avec $x \notin S$. Si $x = a$, les règles donnent $m \in m'_1 \parallel_S m_2$ ; si $x = b$, $m \in m_1 \parallel_S m'_2$. D'où :

$$
\boxed{x.m \in m_1 \parallel_S m_2 \;\Leftrightarrow\; \big(\exists m'_1,\ m_1 = x.m'_1 \wedge m \in m'_1 \parallel_S m_2\big) \vee \big(\exists m'_2,\ m_2 = x.m'_2 \wedge m \in m_1 \parallel_S m'_2\big)}$$

> [!METHODE]
> Q27–Q29 sont les lemmes de « dérivation » de la synchronisation : ε seulement si les deux mots sont vides ; un mot commençant par s ∈ S vient d'un symbole commun ; un mot commençant par x ∉ S vient d'un seul des deux mots. Ils servent à prouver Q36.

### Q30
> [!INDICATION]
> Traduire les 8 règles de la définition III.5 en cas du match sur (m1, m2) : ([],[]), ([], c::q), (c::q, []), puis les 4 cas selon l'appartenance de c1, c2 à s. Utiliser List.map pour préfixer.

> [!INDICATION]
> Chaque appel récursif doit consommer au moins une lettre d'un des deux mots (un seul parcours).

#### Solution
```ocaml
let rec appartient c s =
  match s with
  | [] -> false
  | t :: q -> (c = t) || appartient c q;;

let rec synchro_mot m1 m2 s =
  match m1, m2 with
  | [], [] -> [[]]
  | [], c :: q ->
      if appartient c s then []
      else List.map (fun m -> c :: m) (synchro_mot [] q s)
  | c :: q, [] ->
      if appartient c s then []
      else List.map (fun m -> c :: m) (synchro_mot q [] s)
  | c1 :: q1, c2 :: q2 ->
      if appartient c1 s then
        if appartient c2 s then
          if c1 = c2 then List.map (fun m -> c1 :: m) (synchro_mot q1 q2 s)
          else []
        else List.map (fun m -> c2 :: m) (synchro_mot (c1 :: q1) q2 s)
      else if appartient c2 s then
        List.map (fun m -> c1 :: m) (synchro_mot q1 (c2 :: q2) s)
      else
        (List.map (fun m -> c1 :: m) (synchro_mot q1 (c2 :: q2) s))
        @ (List.map (fun m -> c2 :: m) (synchro_mot (c1 :: q1) q2 s));;
```

### Q31
> [!INDICATION]
> Même structure qu'en Q30, avec des str : le mot vide est "", la tête est m[0], la queue m[1:]. (Seule question Python où la récursion est autorisée.)

#### Solution
```python
def synchro_mot(m1, m2, s):
    if m1 == "" and m2 == "":
        return [""]
    if m1 == "":
        c = m2[0]
        if c in s:
            return []
        return [c + m for m in synchro_mot("", m2[1:], s)]
    if m2 == "":
        c = m1[0]
        if c in s:
            return []
        return [c + m for m in synchro_mot(m1[1:], "", s)]
    c1, q1 = m1[0], m1[1:]
    c2, q2 = m2[0], m2[1:]
    if c1 in s:
        if c2 in s:
            if c1 == c2:
                return [c1 + m for m in synchro_mot(q1, q2, s)]
            return []
        return [c2 + m for m in synchro_mot(m1, q2, s)]
    if c2 in s:
        return [c1 + m for m in synchro_mot(q1, m2, s)]
    return ([c1 + m for m in synchro_mot(q1, m2, s)]
            + [c2 + m for m in synchro_mot(m1, q2, s)])
```

### Q32
> [!INDICATION]
> Définition III.6 : l1 ||S l2 = union des synchro_mot m1 m2 s. Double récursion : sur l1, et pour chaque m1 une auxiliaire récursive sur l2.

#### Solution
```ocaml
let rec synchro_lang l1 l2 s =
  match l1 with
  | [] -> []
  | m1 :: q1 ->
      let rec aux l2 =
        match l2 with
        | [] -> []
        | m2 :: q2 -> (synchro_mot m1 m2 s) @ (aux q2)
      in
      (aux l2) @ (synchro_lang q1 l2 s);;
```

### Q33
> [!INDICATION]
> Appliquer la définition III.7 : sur b ∈ S, les deux automates doivent avoir une transition en b (produit des destinations) ; sur a ou c, un seul bouge et l'autre reste (deux branches). Partir de (A,E), calculer les états accessibles, puis émondage : garder seulement les états qui mènent à (B,G).

> [!INDICATION]
> D et H sont des puits non terminaux de E1 et E2 : tout état du produit contenant D ou H est inutile.

#### Solution
États utiles de E1 : A, B, C ; de E2 : E, F, G. Le produit émondé a 8 états, initial $(A,E)$, terminal $(B,G)$ :

| état | $a$ | $b$ | $c$ |
|---|---|---|---|
| $(A,E)$ initial | $(B,E)$, $(A,F)$ | — | $(A,G)$ |
| $(B,E)$ | $(C,E)$, $(B,F)$ | — | $(B,G)$ |
| $(A,F)$ | $(B,F)$ | $(C,G)$ | — |
| $(A,G)$ | $(B,G)$, $(A,G)$ | — | $(A,F)$ |
| $(C,E)$ | $(C,F)$ | — | $(C,G)$ |
| $(B,F)$ | $(C,F)$ | $(B,G)$ | — |
| $(C,G)$ | $(C,G)$ | — | $(C,F)$ |
| $(C,F)$ | — | $(B,G)$ | — |

(Exemple : depuis $(A,E)$ sur $b$, $(A,b,C)$ et $(E,b,H)$ donnent $(C,H)$, puits non terminal, éliminé.)

> [!METHODE]
> Produit synchronisé : états = couples, initial = couple des initiaux, terminaux = couples de terminaux ; sur S les deux bougent ensemble, hors S un seul bouge. Émondage ensuite : accessibilité depuis l'initial + co-accessibilité d'un terminal.

### Q34
> [!INDICATION]
> Construire Q = couples de q1 et q2, I et T de même ; pour gammaA, pour chaque couple (o1,o2) et chaque symbole e de X, calculer les successeurs de o1 et o2 par e, puis appliquer la définition III.7 (les deux bougent si e ∈ S, sinon chacun bouge seul).

#### Solution
```ocaml
let rec successeurs gamma o e =
  match gamma with
  | [] -> []
  | (o', e', d) :: q ->
      if o = o' && e = e' then d :: successeurs gamma o e q
      else successeurs gamma o e q;;

let rec couples l1 l2 =
  match l1 with
  | [] -> []
  | a :: r -> (List.map (fun b -> (a, b)) l2) @ couples r l2;;

let rec synchro_auto a1 a2 s =
  let (q1, x, i1, t1, g1) = a1 in
  let (q2, _, i2, t2, g2) = a2 in
  let q = couples q1 q2 in
  let rec trans_par_etat etats =
    match etats with
    | [] -> []
    | (o1, o2) :: r ->
        let rec sur_alphabet alpha =
          match alpha with
          | [] -> []
          | e :: qx ->
              let s1 = successeurs g1 o1 e in
              let s2 = successeurs g2 o2 e in
              let tr =
                if appartient e s then
                  let rec deux_boucles l1 l2 =
                    match l1 with
                    | [] -> []
                    | d1 :: t1 ->
                        (List.map (fun d2 -> ((o1, o2), e, (d1, d2))) l2)
                        @ deux_boucles t1 l2
                  in deux_boucles s1 s2
                else
                  (List.map (fun d1 -> ((o1, o2), e, (d1, o2))) s1)
                  @ (List.map (fun d2 -> ((o1, o2), e, (o1, d2))) s2)
              in
              tr @ sur_alphabet qx
        in
        sur_alphabet x @ trans_par_etat r
  in
  (q, x, couples i1 i2, couples t1 t2, trans_par_etat q);;
```

### Q35
> [!INDICATION]
> Vérifier la définition III.2 point par point : fini, inclusions, relation de transition bien formée.

#### Solution
$Q_1 \times Q_2$ est fini ($|Q_1| \times |Q_2|$ éléments) ; $I_1 \times I_2 \subseteq Q_1 \times Q_2$ et $T_1 \times T_2 \subseteq Q_1 \times Q_2$ ; toute transition construite est $((o_1,o_2), e, (d_1,d_2))$ avec $(o_1,e,d_1) \in \gamma_1$ ou $o_1 = d_1$, et $(o_2,e,d_2) \in \gamma_2$ ou $o_2 = d_2$, donc :

$$\gamma_A \subseteq (Q_1 \times Q_2) \times X \times (Q_1 \times Q_2)$$

$$
\boxed{A_1 \parallel_S A_2 \text{ est un automate fini}}$$

### Q36
> [!INDICATION]
> Récurrence sur |m|. Initialisation m = ε : prendre m1 = m2 = ε. Hérédité : déplier une étape ((o1,o2), e, (p1,p2)) ∈ γA et appliquer l'hypothèse de récurrence à m' ; distinguer e ∈ S (les deux bougent, poser m1 = e.m'1, m2 = e.m'2) et e ∉ S (un seul bouge).

> [!INDICATION]
> Sens retour : utiliser Q27 (m = ε), Q28 (m commence par s ∈ S) et Q29 (m commence par x ∉ S) pour remonter la dérivation de m ∈ m1 ||S m2, et reconstruire le chemin dans le produit.

#### Solution
**Initialisation** ($m = \varepsilon$) : $((o_1,o_2), \varepsilon, (d_1,d_2)) \in \gamma_A^*$ ssi $o_1 = d_1$ et $o_2 = d_2$ ; avec $m_1 = m_2 = \varepsilon$, on a $\varepsilon \in \{\varepsilon\}$ et les deux conditions $(o_j, \varepsilon, d_j) \in \gamma_j^*$ ssi $o_j = d_j$ : l'équivalence tient.

**Hérédité (⇒)** : $((o_1,o_2), e.m', (d_1,d_2)) \in \gamma_A^*$ donne $(p_1,p_2)$ avec $((o_1,o_2),e,(p_1,p_2)) \in \gamma_A$ et $((p_1,p_2),m',(d_1,d_2)) \in \gamma_A^*$ ; par récurrence, il existe $m'_1, m'_2$ avec $m' \in m'_1 \parallel_S m'_2$, $(p_1,m'_1,d_1) \in \gamma_1^*$, $(p_2,m'_2,d_2) \in \gamma_2^*$. Si $e = s \in S$ : $(o_1,s,p_1) \in \gamma_1$ et $(o_2,s,p_2) \in \gamma_2$ ; poser $m_1 = s.m'_1$, $m_2 = s.m'_2$. Si $e = x \notin S$ : ou bien $(o_1,x,p_1) \in \gamma_1$, $p_2 = o_2$, et l'on pose $m_1 = x.m'_1$, $m_2 = m'_2$ ; ou bien $o_1 = p_1$, $(o_2,x,p_2) \in \gamma_2$, $m_1 = m'_1$, $m_2 = x.m'_2$. Dans chaque cas $m \in m_1 \parallel_S m_2$ et $(o_1,m_1,d_1) \in \gamma_1^*$, $(o_2,m_2,d_2) \in \gamma_2^*$.

**Hérédité (⇐)** : par récurrence sur la dérivation de $m \in m_1 \parallel_S m_2$. Si $m = \varepsilon$, Q27 donne $m_1 = m_2 = \varepsilon$, donc $o_1 = d_1$, $o_2 = d_2$ et $((o_1,o_2),\varepsilon,(d_1,d_2)) \in \gamma_A^*$. Si $m = s.m'$, Q28 donne $m_1 = s.m'_1$, $m_2 = s.m'_2$, $m' \in m'_1 \parallel_S m'_2$ ; on extrait $(o_1,s,p_1) \in \gamma_1$, $(p_1,m'_1,d_1) \in \gamma_1^*$ et de même $p_2$, d'où $((o_1,o_2),s,(p_1,p_2)) \in \gamma_A$ et par récurrence $((p_1,p_2),m',(d_1,d_2)) \in \gamma_A^*$. Si $m = x.m'$, $x \notin S$, Q29 donne deux sous-cas, traités avec la règle « un seul bouge » : par exemple $m_1 = x.m'_1$, $m' \in m'_1 \parallel_S m_2$, d'où $(o_1,x,p_1) \in \gamma_1$, $(p_1,m'_1,d_1) \in \gamma_1^*$, donc $((o_1,o_2),x,(p_1,o_2)) \in \gamma_A$ et par récurrence $((p_1,o_2),m',(d_1,d_2)) \in \gamma_A^*$. ∎

### Q37
> [!INDICATION]
> Double inclusion. (⊆) : un chemin acceptant dans le produit donne, par Q36, une décomposition m ∈ m1 ||S m2 avec des chemins acceptants dans A1 et A2. (⊇) : des mots acceptés m1 ∈ L(A1), m2 ∈ L(A2) avec m ∈ m1 ||S m2 donnent, par Q36 appliquée aux états initiaux et terminaux, un chemin acceptant dans le produit.

#### Solution
(⊆) Si $m \in L(A_1 \parallel_S A_2)$ : il existe $i_1 \in I_1$, $i_2 \in I_2$, $d_1 \in T_1$, $d_2 \in T_2$ avec $((i_1,i_2),m,(d_1,d_2)) \in \gamma_A^*$. Par Q36, il existe $m_1, m_2$ avec $m \in m_1 \parallel_S m_2$, $(i_1,m_1,d_1) \in \gamma_1^*$, $(i_2,m_2,d_2) \in \gamma_2^*$ : donc $m_1 \in L(A_1)$, $m_2 \in L(A_2)$, et $m \in L(A_1) \parallel_S L(A_2)$.

(⊇) Si $m \in L(A_1) \parallel_S L(A_2)$ : il existe $m_1 \in L(A_1)$, $m_2 \in L(A_2)$, $m \in m_1 \parallel_S m_2$ ; soient $i_1 \in I_1$, $d_1 \in T_1$ avec $(i_1,m_1,d_1) \in \gamma_1^*$ et $i_2 \in I_2$, $d_2 \in T_2$ avec $(i_2,m_2,d_2) \in \gamma_2^*$. Q36 donne $((i_1,i_2),m,(d_1,d_2)) \in \gamma_A^*$, donc $m \in L(A_1 \parallel_S A_2)$.

$$
\boxed{L(A_1 \parallel_S A_2) = L(A_1) \parallel_S L(A_2)}$$

> [!METHODE]
> C'est la propriété fondamentale du produit synchronisé : « le langage du produit est le produit (synchronisé) des langages » — la preuve passe toujours par le lemme de décomposition des chemins (Q36).

#### Compléments de cours — Partie III (automates et synchronisation)

**Automate fini et langage accepté.** $A = (Q, X, I, T, \gamma)$, $\gamma \subseteq Q \times X \times Q$ ; $\gamma^*$ est définie par réflexivité ($(q,\varepsilon,q) \in \gamma^*$) et transitivité ($(o, e.m, d) \in \gamma^*$ ssi $\exists q,\ (o,e,q) \in \gamma$ et $(q,m,d) \in \gamma^*$) ; $L(A) = \{m \mid \exists i \in I, d \in T, (i,m,d) \in \gamma^*\}$. États utiles : accessibles depuis I et co-accessibles à T ; un automate émondé ne contient que des états utiles.

**Équations de langages et lemme d'Arden.** Pour chaque état $q$, $L_q = \bigcup_{(q,e,q') \in \gamma} e.L_{q'}$, plus $\varepsilon$ si $q \in T$. Si $L = U \cup V.L$ avec $\varepsilon \notin V$, alors $L = V^*.U$ (lemme d'Arden) — c'est ce qui a servi en Q18 ($L_B = \varepsilon \cup (b \cup ab).L_B$ donne $L_B = (b \cup ab)^*$).

**Synchronisation de mots (définition III.5).** Sur $S \subseteq X$ : les symboles de $S$ se comportent comme des rendez-vous (ils doivent être consommés simultanément dans les deux mots, et des symboles de S distincts sont incompatibles) ; les symboles de $X \setminus S$ sont privés (consommés par un seul mot, en intercalant librement). Les lemmes Q27–Q29 caractérisent les mots de $m_1 \parallel_S m_2$ par leur première lettre, ce qui sert aux récurrences de Q36.

**Produit synchronisé d'automates (définition III.7).** $A_1 \parallel_S A_2 = (Q_1 \times Q_2, X, I_1 \times I_2, T_1 \times T_2, \gamma_A)$ avec, sur $s \in S$, $((o_1,o_2),s,(d_1,d_2)) \in \gamma_A$ ssi $(o_1,s,d_1) \in \gamma_1$ et $(o_2,s,d_2) \in \gamma_2$ ; sur $x \notin S$, même condition avec l'un des deux états qui reste fixe. Le produit de deux automates déterministes peut être non déterministe (deux branches « qui bouge » sur une lettre privée).

**Programmation.** En CaML (option) : récursivité obligatoire, pas de `for`/`while`, références ni exceptions ; `List.map`, `@`, `::` sont les outils usuels. En Python (Informatique pour tous) : itératif, sauf Q31 où la récursion est explicitement demandée ; un seul parcours de la structure parcourue (un appel/itération par élément).

## Bilan

**Méthodes à retenir** :

- **Logique (Partie I)** : « même nature vérité/mensonge » = équivalence entre formules ; résolution par disjonction de cas (toutes vraies / toutes fausses), De Morgan, distributivité ; table de vérité pour les petites variables, et recherche de la variable vraie dans **tous** les modèles pour conclure pratiquement (Q1–Q7).
- **Preuves de programmes (Partie II)** : invariant de boucle pour la correction ($0 \le d \le f \le n \wedge \exists i \in [d,f], p_i = v$), variant $f-d$ pour la terminaison, réduction de moitié de l'intervalle pour la complexité $O(\log n)$ (Q8–Q11).
- **Automates (Partie III)** : représentations des mots/langages/automates en CaML et Python ; langages par équations d'états + lemme d'Arden ($L(E_1) = (a \cup bb)(b \cup ab)^*$, $L(E_2) = (c \cup ab)(a \cup cb)^*$) ; validité = inclusions + transitions bien formées, en un parcours de $\gamma$ ; reconnaissance par propagation d'ensembles d'états, un parcours du mot, $O(|m| \cdot |\gamma|)$ (Q12–Q25).
- **Synchronisation** : définition III.5 lue comme « symboles de S = rendez-vous, symboles hors S = privés » ; lemmes de première lettre (Q27–Q29) ; produit d'automates (Q33–Q34) et propriété $L(A_1 \parallel_S A_2) = L(A_1) \parallel_S L(A_2)$ prouvée via le lemme de décomposition des chemins (Q35–Q37).

**Pré-requis à revoir** : calcul des propositions (tables de vérité, De Morgan, formes normales), preuves par invariant/variant, récurrence structurelle en CaML fonctionnel, automates finis (déterministes et non déterministes), langages rationnels et expressions régulières, produits d'automates.

**Questions classiques transposables** : Q3 (résolution par cas), Q6 (table de vérité + modèles), Q9–Q10 (invariant/variant de dichotomie), Q11 (complexité logarithmique), Q18 (Arden), Q20/Q24 (validité en un parcours), Q21/Q25 (reconnaissance par ensembles d'états), Q26 (synchronisation pas à pas), Q33 (produit émondé), Q36–Q37 (décomposition des chemins et langage du produit).

**Limites** : les graphes des Exemples III.1 à III.4 sont illisibles dans l'extraction texte ; tous les résultats sur E1 et E2 sont établis depuis les ensembles de transitions $\gamma_1$, $\gamma_2$ donnés explicitement dans l'énoncé. La revue détaille les conventions prises (lecture de « ou alors » en disjonction pour Q2 ; lecture de « tu as raison » comme affirmation de G dans Z2, sachant que la lecture Z2 = ¬M seule donne les mêmes modèles en Q6–Q7).
