# CCINP MP — Informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MP, session 2018 (MPIN007, jeudi 3 mai, 14 h – 18 h, **calculatrices interdites**). Le sujet comporte **trois parties indépendantes et 38 questions** :

- **Partie I — Logique et calcul des propositions (Q1–Q10)** : trois énigmes de boîtes à clés (jeu « Cherchez les Clés du Paradis ») traduites en formules du calcul propositionnel, simplifiées par l'algèbre de Boole, puis résolues ;
- **Partie II — Automates (Q11–Q19)** : résiduels, congruence de Nerode, automate minimal d'un langage régulier, puis algorithme de réduction (recherche des états équivalents) appliqué à un automate à 6 états et construction de l'automate minimal ;
- **Partie III — Algorithmique et programmation (Q20–Q38)** : chaîne de compression en trois couches — transformation de Burrows-Wheeler (CAML), codage par plages RLE (Python), codage de Huffman (Python).

**Notions du programme mobilisées** : calcul propositionnel (connecteurs, tables de vérité, formes simplifiées) ; langages réguliers, automates finis déterministes, résiduels et congruence de Nerode, automate minimal, accessibilité et réduction ; algorithmique sur les listes en CAML (récursivité, tri par insertion), complexité en nombre de comparaisons ; compression (BWT, RLE, Huffman) et structures d'arbre binaire en Python.

**Difficulté et gestion du temps** : 4 h pour 38 questions, les trois parties étant indépendantes — on peut les aborder dans l'ordre voulu. Questions rapides à ne pas manquer : Q1–Q2, Q5, Q11, Q13, Q15–Q16, Q20, Q26, Q34–Q36. Les questions de programmation (Q21–Q22, Q24–Q25, Q28, Q35–Q36) demandent de soigner la syntaxe CAML/Python. En Partie II, Q18 (trace de l'algorithme) est la plus longue ; la mener calmement avec un tableau.

**Limite de la source** : extraction texte du sujet ; les représentations graphiques demandées en Q17 et Q19 sont restituées en texte précis (table de transition, liste des flèches, schéma en bloc texte), aucune figure SVG n'étant produite dans ce lot.

## Partie I — Logique et calcul des propositions

Cette partie enchaîne trois petites énigmes (Q1–Q4, Q5–Q6, Q7–Q10) où il s'agit chaque fois de traduire des inscriptions en formules, de traduire l'affirmation de l'animateur (« vraies toutes les deux ou fausses toutes les deux »), de simplifier, puis de conclure sur le contenu des boîtes. **Rappel de cours** : les connecteurs usuels — $\lor$ (ou, « au moins une »), $\land$ (et), $\neg$ (non), $\Rightarrow$ (implication), $\Leftrightarrow$ (équivalence, « même valeur de vérité ») ; l'équivalence se développe par $(A \Leftrightarrow B) \equiv (A \land B) \lor (\neg A \land \neg B)$ ; lois de simplification : $P \land \neg P \equiv \bot$, $P \lor \neg P \equiv \top$, distributivité de $\land$ sur $\lor$. Une clé rouge dans la boîte $i$ s'écrit $\neg P_i$ si $P_i$ = « clé verte dans la boîte $i$ ».

**I.1 — Première épreuve (Q1–Q4).**

### Q1
> [!INDICATION]
> Repérer les propositions atomiques : $P_1$ et $P_2$. « Une au moins des deux » est une disjonction.

#### Solution
« Une au moins des deux boîtes contient une clé verte » se traduit par :

$$\boxed{P_1 \lor P_2}$$

### Q2
> [!INDICATION]
> « L'autre boîte » depuis la boîte 2, c'est la boîte 1. Une clé rouge = absence de clé verte.

#### Solution
« Il y a une clé rouge dans l'autre boîte » se traduit par :

$$\boxed{\neg P_1}$$

### Q3
> [!INDICATION]
> « Vraies toutes les deux ou fausses toutes les deux » est une équivalence entre les deux inscriptions. Poser $A_1$ et $A_2$, écrire $A_1 \Leftrightarrow A_2$, puis développer l'équivalence.

> [!INDICATION]
> Pour simplifier : distribuer $\land$ sur $\lor$, utiliser $P \land \neg P \equiv \bot$. Compter les occurrences de $P_1$ et $P_2$ à la fin.

#### Solution
Avec $A_1 = P_1 \lor P_2$ et $A_2 = \neg P_1$, l'affirmation de l'animateur s'écrit $A_1 \Leftrightarrow A_2$. Le développement $(A \Leftrightarrow B) \equiv (A \land B) \lor (\neg A \land \neg B)$ donne :

$$A_1 \land A_2 \equiv (P_1 \lor P_2) \land \neg P_1$$

$$\equiv (P_1 \land \neg P_1) \lor (P_2 \land \neg P_1)$$

$$\equiv \neg P_1 \land P_2$$

et :

$$\neg A_1 \land \neg A_2 \equiv \neg(P_1 \lor P_2) \land P_1$$

$$\equiv \neg P_1 \land \neg P_2 \land P_1 \equiv \bot$$

D'où, avec une seule occurrence de chaque $P_i$ :

$$\boxed{\neg P_1 \land P_2}$$

> [!METHODE]
> « Vraies toutes les deux ou fausses toutes les deux » se traduit toujours par $A \Leftrightarrow B$, et l'équivalence se simplifie bien par le développement $(A \land B) \lor (\neg A \land \neg B)$ — c'est le réflexe de cette partie.

### Q4
> [!INDICATION]
> Lire la formule simplifiée de Q3 comme une conjonction de deux faits sur les boîtes.

#### Solution
$\neg P_1 \land P_2$ signifie : boîte 1 = clé rouge, boîte 2 = clé verte. Pour continuer à coup sûr :

$$\boxed{\text{il faut choisir la boîte 2}}$$

**I.2 — Deuxième épreuve (Q5–Q6).**

### Q5
> [!INDICATION]
> Même démarche que Q1–Q2 : traduire chaque inscription à partir de $P_1$, $P_2$. « Clé rouge dans cette boîte » = $\neg P_1$.

#### Solution
- Boîte 1 : « clé rouge dans cette boîte, ou bien clé verte dans la boîte 2 » :

$$\boxed{\neg P_1 \lor P_2}$$

- Boîte 2 : « clé verte dans la boîte 1 » :

$$\boxed{P_1}$$

### Q6
> [!INDICATION]
> Même réflexe que Q3 : écrire l'équivalence des deux inscriptions et la développer.

#### Solution
Avec $B_1 = \neg P_1 \lor P_2$ et $B_2 = P_1$, l'affirmation s'écrit $B_1 \Leftrightarrow B_2$. Le développement donne :

$$B_1 \land B_2 \equiv (\neg P_1 \lor P_2) \land P_1 \equiv P_1 \land P_2$$

$$\neg B_1 \land \neg B_2 \equiv (P_1 \land \neg P_2) \land \neg P_1 \equiv \bot$$

Donc :

$$\boxed{P_1 \land P_2}$$

**Les deux boîtes contiennent une clé verte** : les deux choix font gagner ; on peut choisir indifféremment l'une ou l'autre.

**I.3 — Troisième épreuve (Q7–Q10).**

### Q7
> [!INDICATION]
> Introduire trois familles de propositions : $V_i$ (clé verte en $i$), $R_i$ (clé rouge en $i$), $E_i$ (boîte $i$ vide). Traduire chaque inscription.

#### Solution
- Boîte 1 : « la boîte 3 est vide » : $\boxed{I_1 = E_3}$
- Boîte 2 : « la clé rouge est dans la boîte 1 » : $\boxed{I_2 = R_1}$
- Boîte 3 : « cette boîte est vide » : $\boxed{I_3 = E_3}$

### Q8
> [!INDICATION]
> Traduire les trois règles de l'animateur par des implications indexées par le contenu de chaque boîte : si la boîte $i$ contient la clé verte, son inscription est vraie ; si elle contient la clé rouge, elle est fausse ; si elle est vide, elle est vraie.

> [!INDICATION]
> Ajouter la contrainte de structure : exactement une clé verte, une clé rouge, une boîte vide.

#### Solution
La formule synthétisant l'information de l'animateur est :

$$\bigwedge_{i=1}^{3}\Big( (V_i \Rightarrow I_i) \land (R_i \Rightarrow \neg I_i) \land (E_i \Rightarrow I_i) \Big)$$

accompagnée de « exactement un $V_i$, un $R_j$, un $E_k$ vrais, d'indices deux à deux distincts » :

$$\left(\bigvee_{i=1}^{3} V_i\right) \land \bigwedge_{i \neq j} \neg(V_i \land V_j) \land \left(\bigvee_{i=1}^{3} R_i\right) \land \bigwedge_{i \neq j} \neg(R_i \land R_j) \land \left(\bigvee_{i=1}^{3} E_i\right) \land \bigwedge_{i \neq j} \neg(E_i \land E_j)$$

### Q9
> [!INDICATION]
> Supposer $V_2$ et chaîner les implications de Q8 : que devient $R_1$ ? Que devient alors l'inscription de la boîte 1 ?

> [!INDICATION]
> Terminer par la contrainte de structure : avec la boîte 1 rouge et la boîte 2 verte, que contient la boîte 3 ?

#### Solution
Si $V_2$ est vraie, l'inscription de la boîte 2 est vraie : $I_2 = R_1$ est vraie, donc la boîte 1 contient la clé rouge. L'inscription de la boîte 1 (boîte rouge) est alors fausse : $\neg I_1$, soit $\neg E_3$. Mais boîte 1 = rouge et boîte 2 = verte impliquent boîte 3 = vide, donc $E_3$ vraie. Contradiction :

$$\boxed{\text{la clé verte n'est pas dans la boîte 2}}$$

> [!PIEGE]
> Ne pas oublier la règle de la boîte vide (inscription vraie) : c'est elle qui fournit la contradiction $E_3 \land \neg E_3$.

### Q10
> [!INDICATION]
> Tester les deux cas restants $V_3$ puis $V_1$. Le cas $V_3$ est-il compatible avec l'inscription de la boîte 3 ?

#### Solution
$V_3$ impliquerait $I_3 = E_3$ vraie, donc boîte 3 vide : contradiction avec $V_3$. Donc $V_1$ : $I_1 = E_3$ vraie, la boîte 3 est vide, et $I_3 = E_3$ vraie, conforme à la règle de la boîte vide. La boîte 2 contient la clé rouge, et son inscription $I_2 = R_1$ doit être fausse — ce qui est le cas puisque la boîte 1 contient la clé verte. Composition :

$$\boxed{\text{boîte 1 : clé verte ; boîte 2 : clé rouge ; boîte 3 : vide}}$$

Le choix gagnant est la **boîte 1**.

#### Compléments de cours — Partie I (calcul propositionnel)

**Traduction.** « Au moins un » → $\lor$ ; « les deux » → $\land$ ; « ni l'un ni l'autre » → $\neg(A \lor B)$ ; « exactement un » → $(A \lor B) \land \neg(A \land B)$ ; « si… alors… » → $A \Rightarrow B \equiv \neg A \lor B$ ; « …si et seulement si… » → $A \Leftrightarrow B$.

**Simplification.** $(A \Leftrightarrow B) \equiv (A \land B) \lor (\neg A \land \neg B)$ ; lois de De Morgan : $\neg(A \lor B) \equiv \neg A \land \neg B$, $\neg(A \land B) \equiv \neg A \lor \neg B$ ; distributivité ; $P \land \neg P \equiv \bot$. Pour Q3 et Q6, c'est le développement de l'équivalence qui fait apparaître la forme simplifiée en une occurrence de chaque variable.

**Vérification.** On peut toujours contrôler une simplification par une table de vérité (4 lignes pour deux variables).

## Partie II — Automates

Cette partie construit l'automate minimal d'un langage régulier : résiduels et congruence de Nerode (Q11–Q14), puis algorithme de réduction d'un automate donné (Q15–Q19). **Rappel de cours** : résiduel $u^{-1}L = \{v \in \Sigma^* : uv \in L\}$ ; $u \sim_L v \Leftrightarrow u^{-1}L = v^{-1}L$ ; $\delta^*$ extension de $\delta$ aux mots ($\delta^*(q,\Lambda) = q$, $\delta^*(q, m a) = \delta(\delta^*(q,m),a)$) ; $q^{-1}G = \{u : \delta^*(q,u) \in G\}$ ; un automate est accessible si tout état est atteignable depuis $q_0$, réduit si $p^{-1}F = q^{-1}F \Rightarrow p = q$. Fait admis par l'énoncé : si $\delta^*(q_0,u) = q$ alors $q^{-1}F = u^{-1}L$.

### Q11
> [!INDICATION]
> Appliquer la définition du résiduel à gauche : quels $v$ vérifient $av \in L$ ?

#### Solution
On teste les trois mots de $L = \{ab, ba, aab\}$ : $a\,v = ab$ donne $v = b$ ; $a\,v = ba$ est impossible ; $a\,v = aab$ donne $v = ab$. D'où :

$$\boxed{a^{-1}L = \{b,\, ab\}}$$

### Q12
> [!INDICATION]
> Pour l'équivalence : $u^{-1}L = u^{-1}L$ et la symétrie/transitivité viennent des propriétés de l'égalité des ensembles. Pour la compatibilité à droite : écrire $(uw)^{-1}L = \{x : uwx \in L\}$ et faire apparaître $wx \in u^{-1}L$.

#### Solution
**Équivalence.** réflexivité, symétrie et transitivité découlent immédiatement de celles de l'égalité des ensembles $u^{-1}L$.

**Compatibilité à droite.** Si $u^{-1}L = v^{-1}L$, alors pour tout $w$ et tout $x$ :

$$uwx \in L \Leftrightarrow wx \in u^{-1}L$$

$$(uw)^{-1}L = \{x : wx \in u^{-1}L\} = \{x : wx \in v^{-1}L\} = (vw)^{-1}L$$

Donc $uw \sim_L vw$ : $\sim_L$ est une congruence (compatible à droite).

### Q13
> [!INDICATION]
> Calculer $u^{-1}L$ en fonction de $|u|_a \mod 3$ : $w \in u^{-1}L \Leftrightarrow |uw|_a \equiv 0 \mod 3$. Le résiduel dépend-il de tout $u$, ou seulement d'un reste ?

#### Solution
$u^{-1}L = \{w : |w|_a \equiv -|u|_a \mod 3\}$, donc :

$$u \sim_L v \Leftrightarrow |u|_a \equiv |v|_a \pmod 3$$

- (i) $|b|_a = 0$, $|ab|_a = 1$ : $b \not\sim_L ab$ ;
- (ii) $|aba|_a = 2$, $|bab|_a = 1$ : $aba \not\sim_L bab$ ;
- (iii) $|abbaba|_a = |aaa|_a = 3 \equiv 0$ : $\boxed{abbaba \sim_L aaa}$.

### Q14
> [!INDICATION]
> Utiliser le fait admis : si $\delta^*(q_0,u) = q$ alors $u^{-1}L = q^{-1}F$. Combien de valeurs peut prendre $u^{-1}L$ quand $u$ parcourt $\Sigma^*$ ?

#### Solution
Soit $A = (Q,\Sigma,q_0,F,\delta)$ un automate fini déterministe reconnaissant $L$. Pour tout $u$, avec $q = \delta^*(q_0,u)$ : $u^{-1}L = q^{-1}F$. Donc :

$$Q_L = \{u^{-1}L : u \in \Sigma^*\} \subseteq \{q^{-1}F : q \in Q\}$$

$$\boxed{|Q_L| \leq |Q| < \infty}$$

L'automate minimal est bien fini.

### Q15
> [!INDICATION]
> Que vaut $\delta^*(p,\Lambda)$ ? Le mot vide $\Lambda$ appartient-il à $p^{-1}F$ ? À $q^{-1}F$ ?

#### Solution
$\delta^*(p,\Lambda) = p \in F$ donc $\Lambda \in p^{-1}F$ ; $\delta^*(q,\Lambda) = q \notin F$ donc $\Lambda \notin q^{-1}F$. Le mot vide (longueur 0) distingue $(p,q)$ : $p^{-1}F \neq q^{-1}F$, d'où $(p,q) \in N_0$.

### Q16
> [!INDICATION]
> Relire la boucle de construction de $N_{k+1}$ : d'où viennent les paires ajoutées à $N_{k+1}$ ? Que se passe-t-il si $N_k$ est vide ?

#### Solution
$N_{k+1}$ n'est construit qu'à partir des paires de $N_k$ (via les antécédents par un symbole). Si $N_i = \emptyset$, la boucle ne produit rien : $N_{i+1} = \emptyset$, et par récurrence $N_j = \emptyset$ pour tout $j > i$.

### Q17
> [!INDICATION]
> Dresser la table de transition à partir de la table de l'énoncé (ligne = symbole, colonne = état de départ), puis lister les flèches. Appliquer les conventions : flèche entrante sans étiquette sur 4, double cercle sur 2 et 5.

#### Solution
Table de transition ($q_0 = 4$, $F = \{2,5\}$) :

| $\delta$ | $a$ | $b$ |
|---|---|---|
| 1 | 2 | 1 |
| 2 | 4 | 3 |
| 3 | 6 | 2 |
| 4 | 5 | 1 |
| 5 | 1 | 6 |
| 6 | 6 | 2 |

```text
Flèches de l'automate A (état initial : 4 ; états finaux : 2 et 5, double cercle) :

  4 ──a──► 5        4 ──b──► 1        ──► 4   (flèche entrante sans étiquette)
  1 ──a──► 2        1 ──b──► 1   (boucle sur 1)
  2 ──a──► 4        2 ──b──► 3
  3 ──a──► 6        3 ──b──► 2
  5 ──a──► 1        5 ──b──► 6
  6 ──a──► 6   (boucle sur 6)     6 ──b──► 2
```

### Q18
> [!INDICATION]
> Initialiser $N_0$ avec les paires (final, non final). Pour chaque paire de $N_k$ et chaque symbole $a$, chercher les antécédents $r,s$ tels que $\delta(r,a)=p$, $\delta(s,a)=q$ : ce sont les nouvelles paires distinguées par un mot de longueur $k+1$. Noter dans $T$ la longueur du mot distinguant.

> [!INDICATION]
> S'arrêter quand un $N_k$ est vide (Q16). Les cases vides de $T$ sont les paires équivalentes.

#### Solution
$N_0 = \{(1,2),(2,3),(2,4),(2,6),(1,5),(3,5),(4,5),(5,6)\}$ (distinguées par $\Lambda$, $T = 0$).

En remontant les antécédents, $N_1 = \{(1,3),(1,6),(3,4),(4,6)\}$ (distinguées par un mot de longueur 1 : ex. $b$ distingue $(1,3)$ car $\delta(3,b)=2\in F$, $\delta(1,b)=1\notin F$). Puis $N_2 = \emptyset$ : arrêt.

Matrice de trace finale $T$ (longueur du plus court mot distinguant, vide sinon) :

| $T$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | – | 0 | 1 | – | 0 | 1 |
| **2** | 0 | – | 0 | 0 | – | 0 |
| **3** | 1 | 0 | – | 1 | 0 | – |
| **4** | – | 0 | 1 | – | 0 | 1 |
| **5** | 0 | – | 0 | 0 | – | 0 |
| **6** | 1 | 0 | – | 1 | 0 | – |

Cases vides : $(1,4)$, $(2,5)$, $(3,6)$. Classes d'équivalence :

$$\boxed{\{1,4\}, \qquad \{2,5\}, \qquad \{3,6\}}$$

> [!METHODE]
> Pour exécuter l'algorithme de réduction sans erreur : dresser la table de transition, calculer les antécédents de chaque état pour chaque symbole ($\mathrm{pre}_a(x)$, $\mathrm{pre}_b(x)$), puis propager les paires distinguées niveau par niveau en remplissant $T$.

> [!PIEGE]
> Ne pas confondre « distingué par un mot de longueur $k$ » et « ajouté à $N_k$ » : $N_k$ ne contient que les paires dont le plus court mot distinguant a pour longueur exactement $k$ ; une paire déjà dans un $N_i$ ($i \leq k$) n'est pas remise dans $N_{k+1}$.

### Q19
> [!INDICATION]
> Les états de l'automate minimal sont les classes de Q18. L'initial est la classe de $q_0 = 4$, le final la classe contenant $F$. Pour les transitions : suivre un représentant de la classe par un symbole et prendre la classe d'arrivée.

#### Solution
Classes : $A = \{1,4\}$, $B = \{2,5\}$, $C = \{3,6\}$. Initial : $A$ ; final : $B$. Transitions : $\delta(1,a) = 2 \in B$, $\delta(1,b) = 1 \in A$, $\delta(2,a) = 4 \in A$, $\delta(2,b) = 3 \in C$, $\delta(3,a) = 6 \in C$, $\delta(3,b) = 2 \in B$. D'où :

```text
Automate minimal (état initial A par flèche entrante ; B final, double cercle) :

        ┌──b──┐
        ▼     │           a
      ┌───┐   └────────► ┌─────┐
 ───► │ A │◄─────────── │((B))│◄────┐
      └───┘ ──a──►      └─────┘     │
                          │ b         │ b
                          ▼           │
                        ┌───┐         │
                        │ C │─────────┘
                        └─┬─┘
                      a ──┘ (boucle sur C)
```

 soit $A \xrightarrow{a} B$, $A \xrightarrow{b} A$, $B \xrightarrow{a} A$, $B \xrightarrow{b} C$, $C \xrightarrow{a} C$, $C \xrightarrow{b} B$.

#### Compléments de cours — Partie II (automates et langage régulier)

**Résiduels et Nerode.** $u^{-1}L = \{v : uv \in L\}$ ; $u \sim_L v \Leftrightarrow u^{-1}L = v^{-1}L$ est une congruence : $u \sim_L v \Rightarrow uw \sim_L vw$. Les classes de $\sim_L$ sont les états de l'automate minimal ; pour $L$ régulier, $u^{-1}L = q^{-1}F$ où $q = \delta^*(q_0,u)$, donc il y a au plus $|Q|$ classes : l'automate minimal est fini (Q14).

**Automate minimal.** $A_L = (Q_L, \Sigma, L, \{u^{-1}L : u \in L\}, \delta_L)$ avec $\delta_L(u^{-1}L, a) = a^{-1}(u^{-1}L)$. Il est accessible et réduit. **Réduction d'un automate donné** (Q15–Q18) : deux états $p,q$ sont équivalents s'ils ne sont distingués par aucun mot ; le mot vide distingue final/non-final ($N_0$) ; si $(\delta(r,a),\delta(s,a))$ est distingué par un mot $m$, alors $(r,s)$ est distingué par $a m$ — c'est la remontée des antécédents de l'algorithme 1. Les paires jamais distinguées forment les classes de $\sim_A$ ; l'automate minimal s'obtient en quotientant (Q19).

## Partie III — Algorithmique et programmation

Cette partie étudie une chaîne de compression en trois couches indépendantes : BWT (CAML, Q20–Q33), RLE (Python, Q34–Q36), Huffman (Python, Q37–Q38). **Rappel de cours** : BWT — on adjoint un marqueur de fin `|` inférieur à tout symbole, on construit la matrice des rotations circulaires de $\hat\mu$, on la trie lexicographiquement, et le codage est la dernière colonne ; décodage par reconstruction colonne par colonne grâce à la correspondance « $r$-ième occurrence dans la première colonne ↔ $r$-ième occurrence dans la dernière ». RLE — remplacer chaque plage de symboles identiques par le couple (effectif, symbole). Huffman — arbre binaire construit en fusionnant à chaque étape les deux nœuds de plus petit poids, branche gauche codée 0, branche droite 1.

**III.1 — Transformation de Burrows-Wheeler (Q20–Q33).**

### Q20
> [!INDICATION]
> Ajouter le marqueur `|` à la fin de $\mu$, puis décaler à droite successivement (le dernier symbole passe en tête). Il y a autant de lignes que de symboles dans $\hat\mu$.

#### Solution
$\hat\mu = \texttt{turlututu|}$ (10 symboles) ; les 10 lignes de $M$ :

```text
turlututu|
|turlututu
u|turlutut
tu|turlutu
utu|turlut
tutu|turlu
ututu|turl
lututu|tur
rlututu|tu
urlututu|t
```

### Q21
> [!INDICATION]
> Une permutation à droite déplace la tête de liste en queue. Écrire une fonction récursive qui « pousse » le premier élément jusqu'à la fin.

#### Solution
```ocaml
let rec circulaire l =
  match l with
  | [] -> []
  | [x] -> [x]
  | x :: r ->
      let rec deplace x = function
        | [] -> [x]
        | y :: s -> y :: deplace x s
      in
      deplace x r
```

(`circulaire [1;2;3] = [2;3;1]`.)

### Q22
> [!INDICATION]
> Itérer `circulaire` sur le mot : accumuler la ligne courante, passer à la suivante, s'arrêter après `List.length m` itérations. Penser au cas d'arrêt de la récursion.

#### Solution
```ocaml
let rec matrice_mot m =
  let rec aux courant n =
    if n <= 0 then []
    else courant :: aux (circulaire courant) (n - 1)
  in
  aux m (List.length m)
```

(`matrice_mot (mu @ ['|'])` construit la matrice $M$ de Q20.)

### Q23
> [!INDICATION]
> Trier les lignes de $M$ par ordre lexicographique, avec `|` inférieur à tout symbole. La matrice de permutation $P$ mémorise, pour chaque ligne triée, son indice d'origine dans $M$.

#### Solution
En triant (avec la convention $|$ minimal) :

$$\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ 2 & 8 & 9 & 4 & 1 & 6 & 3 & 10 & 5 & 7 \end{pmatrix}$$

$$M^* = \begin{pmatrix}
\texttt{|turlututu} \\
\texttt{lututu|tur} \\
\texttt{rlututu|tu} \\
\texttt{tu|turlutu} \\
\texttt{turlututu|} \\
\texttt{tutu|turlu} \\
\texttt{u|turlutut} \\
\texttt{urlututu|t} \\
\texttt{utu|turlut} \\
\texttt{ututu|turl}
\end{pmatrix}$$

> [!PIEGE]
> En CAML, `compare` sur les caractères place `'l'` (code 108) **avant** `'|'` (code 124) : pour la BWT, il faut une comparaison qui rende `|` minimal (poids négatif, voir Q28).

### Q24
> [!INDICATION]
> Tri par insertion récursif : `tri (x :: r) = insere x (tri r)`, où `insere` parcourt la liste triée jusqu'à la première place où l'élément convient. Cas de base : liste vide.

#### Solution
```ocaml
let rec insere x = function
  | [] -> [x]
  | y :: r -> if compare x y <= 0 then x :: y :: r else y :: insere x r

let rec tri = function
  | [] -> []
  | x :: r -> insere x (tri r)
```

### Q25
> [!INDICATION]
> Composition directe des deux fonctions précédentes. Attention à l'ordre de comparaison pour les listes de caractères (marqueur minimal).

#### Solution
```ocaml
let matrice_mot_triee m = tri (matrice_mot m)
```

(avec `compare` pour le tri générique de Q24 ; pour la BWT sur des `char list`, on remplace la comparaison par une comparaison lexicographique des mots où `|` est minimal — voir Q28.)

### Q26
> [!INDICATION]
> Deux permutations circulaires de $\hat\mu$ sont deux mots de quelle longueur ? Jusqu'où va la comparaison lexicographique dans le pire des cas ?

#### Solution
Deux rotations de $\hat\mu$ ont $k+1$ symboles ; la comparaison lexicographique s'arrête au plus tard après le dernier symbole :

$$\boxed{k+1 \text{ comparaisons de symboles au pire}}$$

### Q27
> [!INDICATION]
> Le tri par insertion compare au pire combien de paires parmi $n$ lignes ? Multiplier par le coût d'une comparaison de lignes (Q26).

#### Solution
Avec $n = k+1$ lignes : $\frac{n(n-1)}{2}$ comparaisons de lignes au pire, chacune coûtant au plus $n$ comparaisons de symboles :

$$\frac{(k+1)k}{2} \times (k+1) = \frac{k(k+1)^2}{2}$$

$$\boxed{O(k^3) \text{ comparaisons de symboles au pire}}$$

### Q28
> [!INDICATION]
> `codageBWT mu` = dernière colonne de $M^*$ : ajouter `'|'` à `mu`, construire `matrice_mot`, trier (ordre avec `|` minimal), puis prendre le dernier symbole de chaque ligne avec une fonction récursive.

#### Solution
```ocaml
let rec dernier = function
  | [] -> failwith "dernier : liste vide"
  | [x] -> x
  | _ :: r -> dernier r

let poids c = if c = '|' then -1 else Char.code c
let compare_symbole c1 c2 = compare (poids c1) (poids c2)

let rec compare_mot m1 m2 =
  match m1, m2 with
  | [], [] -> 0
  | [], _ -> -1
  | _, [] -> 1
  | c1 :: r1, c2 :: r2 ->
      let c = compare_symbole c1 c2 in
      if c <> 0 then c else compare_mot r1 r2

let codageBWT mu =
  let m = mu @ ['|'] in
  List.map dernier (tri_cmp compare_mot (matrice_mot m))
```

où `tri_cmp compare_mot` est le tri par insertion paramétré par la comparaison. Résultat :

$$\boxed{\mathrm{BWT}(\texttt{turlututu}) = \texttt{uruu|utttl}}$$

### Q29
> [!INDICATION]
> Les lignes de $M^*$ sont triées lexicographiquement : que donne le tri des premières lettres de toutes les lignes ?

#### Solution
La première colonne de $M^*$ est la liste triée des symboles de $\hat\mu$ (autant d'occurrences que dans $\hat\mu$). Pour $L = \texttt{edngvnea|}$ :

$$\boxed{\text{première colonne } F = \texttt{|adeegnnv}}$$

### Q30
> [!INDICATION]
> Propriété clé : la $r$-ième occurrence d'un symbole dans la dernière colonne correspond à la $r$-ième occurrence du même symbole dans la première colonne. En déduire la deuxième colonne. (Autre méthode : accoler à chaque préfixe de la première colonne le symbole de même rang dans la dernière, puis trier.)

#### Solution
Avec $L = \texttt{edngvnea|}$ et $F = \texttt{|adeegnnv}$, la correspondance occurrence par occurrence donne :

$$\boxed{\text{deuxième colonne de } M^* = \texttt{vna|nedge}}$$

> [!METHODE]
> C'est la propriété « LF » du BWT : occurrence par occurrence, première et dernière colonnes se répondent ; elle fonde tout le décodage (Q31–Q33).

### Q31
> [!INDICATION]
> Généraliser Q30 : à l'itération $n$, les lignes courantes sont des préfixes de longueur $n-1$ triés. Quels mots de longueur $n$ obtient-on en accolant à chaque préfixe le symbole de $L$ de même ligne ? Que donne leur tri ?

#### Solution
Le mot $L[i] :: \text{préfixe}_i$ est un sous-mot circulaire de longueur $n$ de $\hat\mu$ ; triés lexicographiquement, ces mots sont exactement les $n$ premières colonnes de $M^*$ dans l'ordre des lignes. La $n$-ième colonne est la dernière lettre des mots triés.

### Q32
> [!INDICATION]
> Itérer le principe de Q31 depuis les préfixes de longueur 1 (tri de $L$) jusqu'à la longueur de $\hat\mu$. Quelle ligne de $M^*$ est le mot original $\hat\mu$ ?

#### Solution
Algorithme : préfixes $\leftarrow \mathrm{tri}(L)$ ; répéter pour $n = 2, \dots, |\hat\mu|$ : préfixes $\leftarrow \mathrm{tri}(L[i] :: \text{préfixe}_i)$ ; la colonne $n$ est la dernière lettre des préfixes triés. À la fin, $M^*$ est reconstruite ; $\hat\mu$ est la ligne commençant par `|` (unique, donc la première) ; on retire le `|` pour obtenir $\mu$.

### Q33
> [!INDICATION]
> Appliquer l'algorithme de Q32 à $L = \texttt{edngvnea|}$ et lire la ligne commençant par `|`.

#### Solution
La reconstruction donne $M^*$ :

```text
|vendange
ange|vend
dange|ven
e|vendang
endange|v
ge|vendan
ndange|ve
nge|venda
vendange|
```

La ligne commençant par `|` est $\texttt{|vendange}$, donc :

$$\boxed{\mu = \texttt{vendange}}$$

(vérification : dernière colonne de $M^*$ = $\texttt{edngvnea|}$ ✓).

**III.2 — Codage par plages RLE (Q34–Q36).**

### Q34
> [!INDICATION]
> L'exemple `[(3,'a'),(1,'b'),(1,'a'),(2,'b')]` est une liste de couples (nombre, symbole). Donner le type Python correspondant.

#### Solution
$$\boxed{\texttt{list[tuple[int, str]]}}$$

### Q35
> [!INDICATION]
> Parcours itératif du mot en gardant le symbole courant et son compteur ; à chaque changement de symbole, émettre le couple (compte, symbole) et réinitialiser. Ne pas oublier le dernier couple après la boucle.

#### Solution
```python
def RLE(mot):
    code = []
    if mot == "":
        return code
    courant = mot[0]
    compte = 1
    for c in mot[1:]:
        if c == courant:
            compte += 1
        else:
            code.append((compte, courant))
            courant = c
            compte = 1
    code.append((compte, courant))
    return code
```

(`RLE("aaababb")` = `[(3,'a'),(1,'b'),(1,'a'),(2,'b')]` ✓)

### Q36
> [!INDICATION]
> Opération inverse : pour chaque couple $(n, c)$, concaténer $n$ fois le symbole $c$. Penser à construire une liste de chaînes puis `join`.

#### Solution
```python
def decodeRLE(codeRLE):
    mot = []
    for (n, c) in codeRLE:
        mot.append(n * c)
    return "".join(mot)
```

(`decodeRLE([(3,'a'),(1,'b'),(1,'a'),(2,'b')])` = `"aaababb"` ✓)

**III.3 — Codage de Huffman (Q37–Q38).**

### Q37
> [!INDICATION]
> Compter les occurrences de chaque symbole de $\texttt{turlututu}$. Initialiser $L$ avec les nœuds (symbole, poids) triés par poids croissant, $A$ vide.

> [!INDICATION]
> Tant que $L$ et $A$ ne forment pas un seul nœud : prendre les deux nœuds de plus petit poids (parmi les deux premiers de $L$ et les deux premiers de $A$), créer un nœud de poids somme, branche gauche = 0, droite = 1, l'insérer en fin de $A$. Dessiner l'arbre à chaque étape.

#### Solution
Effectifs : $u:4$, $t:3$, $r:1$, $l:1$. L'algorithme 2 fusionne successivement $r$ et $l$ (poids 2), puis ce nœud avec $t$ (poids 5), puis $u$ avec ce nœud (poids 9) :

```text
Étape 1 :                Étape 2 :                Étape 3 :

    (2)                      (5)                      (9)
   0/ \1                   0/  \1                   0/  \1
 r(1) l(1)               (2)   t(3)               u(4)  (5)
                        0/ \1                            0/ \1
                      r(1) l(1)                         (2)  t(3)
                                                      0/ \1
                                                    r(1) l(1)
```

Codes (gauche = 0, droite = 1) :

$$\boxed{u \mapsto 0, \qquad t \mapsto 11, \qquad r \mapsto 100, \qquad l \mapsto 101}$$

### Q38
> [!INDICATION]
> Si tous les poids de départ sont égaux, quelles fusions l'algorithme fait-il ? À quelles profondeurs se retrouvent les feuilles quand il y a $m$ symboles ?

#### Solution
Avec $m$ symboles de même effectif, les fusions se font entre poids égaux puis croissants de façon régulière : l'arbre obtenu est **quasi complet** — tout nœud interne a deux fils, et les feuilles occupent les deux derniers niveaux, aux profondeurs $\lfloor \log_2 m \rfloor$ et $\lceil \log_2 m \rceil$. Les codes ont des longueurs qui diffèrent d'au plus 1.

#### Compléments de cours — Partie III (compression)

**BWT (Burrows-Wheeler).** Codage : $\hat\mu = \mu|$ ; matrice $M$ des rotations circulaires de $\hat\mu$ ; $M^* = P M$ triée lexicographiquement ($|$ minimal) ; $\mathrm{BWT}(\mu)$ = dernière colonne de $M^*$. Propriété fondamentale du décodage : la $r$-ième occurrence d'un symbole $c$ dans la dernière colonne correspond à la $r$-ième occurrence de $c$ dans la première colonne (les rotations conservent l'ordre relatif des occurrences). On reconstruit ainsi $M^*$ colonne par colonne : préfixes de longueur 1 = symboles triés ; puis préfixes $\leftarrow$ tri de $L[i] :: \text{préfixe}_i$. Coût du tri de $M$ par insertion : $O(k^3)$ comparaisons de symboles (Q26–Q27). En CAML, la comparaison des caractères doit placer `'|'` avant tous les autres symboles.

**RLE (Run Length Coding).** Une plage de $n$ symboles identiques $c$ est remplacée par le couple $(n, c)$ ; type Python naturel : `list[tuple[int, str]]`. Codage et décodage sont des parcours itératifs linéaires (Q35–Q36).

**Huffman.** Nœuds initiaux (symbole, effectif) ; à chaque étape, fusion des deux nœuds de plus petits poids en un nœud de poids somme (gauche = 0, droite = 1) ; l'arbre final donne le code de chaque symbole par le chemin depuis la racine. Longueur moyenne du code : $\sum p_i \ell_i$. Si tous les effectifs sont égaux ($m$ symboles), l'arbre est quasi complet et les longueurs de code sont $\lfloor\log_2 m\rfloor$ ou $\lceil\log_2 m\rceil$ (Q38).

## Bilan

**Méthodes à retenir** :

- **Logique (Partie I)** : traduire « au moins un » en $\lor$, « clé rouge » en $\neg P_i$ ; « vraies toutes les deux ou fausses toutes les deux » = équivalence, à développer en $(A\land B)\lor(\neg A\land\neg B)$ puis simplifier (Q3, Q6) ; conclure en lisant la formule ou par l'absurde (Q9, Q10).
- **Automates (Partie II)** : résiduel $u^{-1}L = \{v: uv\in L\}$ ; $\sim_L$ congruence ; automate minimal fini car $u^{-1}L = q^{-1}F$ (Q14) ; algorithme de réduction : $N_0$ = paires final/non-final distinguées par $\Lambda$, puis remontée des antécédents, $T$ = longueur du plus court mot distinguant, classes = paires non distinguées (Q15–Q18) ; quotient pour l'automate minimal (Q19).
- **BWT (Q20–Q33)** : rotations de $\hat\mu$, tri lexicographique ($|$ minimal), codage = dernière colonne ; décodage par correspondance occurrence par occurrence entre première et dernière colonnes, reconstruction colonne par colonne ; tri de $M$ en $O(k^3)$ comparaisons de symboles. CAML : `circulaire`, `matrice_mot`, `tri` par insertion, `codageBWT` avec `dernier` récursif.
- **RLE (Q34–Q36)** : type `list[tuple[int, str]]` ; `RLE` et `decodeRLE` itératifs en Python.
- **Huffman (Q37–Q38)** : fusions des deux plus petits poids, branche gauche = 0 ; arbre quasi complet si effectifs égaux.

**Pré-requis à revoir** : calcul propositionnel (connecteurs, équivalence, lois de De Morgan) ; automates finis déterministes, $\delta^*$, langages réguliers, congruence de Nerode ; récursivité sur les listes en CAML et tri par insertion ; complexité en nombre de comparaisons ; parcours itératif de chaînes en Python ; arbres binaires.

**Questions classiques transposables à d'autres sujets** : Q3/Q6 (équivalence à simplifier), Q12 (congruence de Nerode), Q14 (finitude de l'automate minimal), Q18 (algorithme de réduction avec matrice $T$), Q26–Q27 (complexité du tri des rotations), Q29–Q33 (décodage BWT), Q35–Q36 (RLE aller-retour), Q37 (construction de l'arbre de Huffman étape par étape).

**Limites** : les représentations graphiques demandées en Q17 et Q19 sont restituées en texte précis (table de transition, liste des flèches, schémas en bloc texte) ; aucune figure SVG n'est produite dans ce lot, et aucune valeur non déductible du texte n'est inventée.
