# CCINP MP — Informatique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière MP, session 2015 (MPIN007, durée 4 h, **calculatrices interdites**). Trois parties indépendantes, **48 questions** au total, traitées ici dans la numérotation du sujet : Q1–Q5 = I.1–I.5, Q6–Q15 = II.1–II.10, Q16–Q48 = III.1–III.33.

**Découpage et notions mobilisées** :

- **Partie I — Logique et calcul des propositions (Q1–Q5)** : règle « une seule des trois affirmations est correcte », traduction en formule logique, implications entre affirmations, formules de De Morgan, tables de vérité. Notions : connecteurs ¬, ∧, ∨, →, formes normales, clause.
- **Partie II — Automates et langages (Q6–Q15)** : automate fini complet déterministe (AFCD), extension δ* aux mots, langage reconnu, expression régulière, opérateur racine carrée √ sur les langages et sur les automates (produit cartésien d'états Q_A^{n+1}), preuve que L(√A) = √L(A). Notions : mot vide Λ, concaténation, langage régulier, état puits, automate émondé.
- **Partie III — Algorithmique et programmation (Q16–Q48)** : tri à bulles en Python (invariants de boucle, terminaison, complexité) ; arbres binaires en CaML (hauteur, arbres complets/parfaits, numérotation hiérarchique, fonction `construire` et son remplissage en largeur) ; arbres en tas et tri par tas (Python par tableau avec percolation `placer`/`entasser`, CaML avec `placer`/`remonter`). Contraintes : Python non récursif, CaML récursif sans boucle ni référence ni exception.

**Difficulté et gestion du temps** : 4 h pour 48 questions, soit 5 minutes par question en moyenne. Les questions rapides à ne pas manquer : Q1–Q2 (traduction directe), Q6, Q8, Q11 (expressions régulières), Q16, Q22, Q23, Q27–Q29, Q31–Q34 (formules courtes), Q36 (trace mécanique), Q43–Q44 (Python court). Les questions longues : Q7, Q10, Q13–Q14 (démonstrations), Q18–Q20, Q37–Q38 (preuves d'invariants), Q45 (trace du tri par tas), Q48 (programme complet). La partie II est la plus conceptuelle ; la partie III demande de la rigueur en CaML récursif.

**Conseil de méthode** : chercher seul chaque question, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution.

**Limite de la source** : extraction texte où les figures sont illisibles (schéma de l'automate E, dessins des arbres de l'exemple III.1) ; ici les données textuelles (transitions δ, expression CaML, tableaux de numérotation) suffisent à tout reconstruire. L'affirmation A3 du second cas de la partie I est tronquée et les exposants de II.4 illisibles : les interprétations retenues sont justifiées dans les questions concernées et signalées dans la revue.

## Partie I — Logique et calcul des propositions

Cette partie teste la traduction d'un énoncé en formule logique et la résolution d'un petit système de contraintes booléennes. **Rappel de cours** : les traductions usuelles — « P mais pas Q » = P ∧ ¬Q ; « si P alors Q » = ¬P ∨ Q ; « ne P que si Q » = P → Q ; « P ou Q » = P ∨ Q. La règle « exactement une vraie parmi A1, A2, A3 » se traduit par la disjonction des trois cas, ou par une conjonction de clauses (au moins une vraie : A1∨A2∨A3 ; pas deux vraies : ¬Ai ∨ ¬Aj). Les formules de De Morgan : ¬(P ∧ Q) ≡ ¬P ∨ ¬Q et ¬(P ∨ Q) ≡ ¬P ∧ ¬Q. Pour résoudre, on cherche les implications entre affirmations (si A3 ⇒ A2, alors A3 et A2 ne peuvent être vraies seules) ou on dresse la table de vérité.

### Q1 (I.1)
> [!INDICATION]
> « Une seule est correcte » signifie : ou bien A1 seule est vraie, ou bien A2 seule, ou bien A3 seule. Écrire la disjonction de ces trois cas.

> [!INDICATION]
> On peut aussi écrire « au moins une vraie » et « pas deux vraies simultanément » ; vérifier l'équivalence avec les lois de De Morgan.

#### Solution
La règle du test s'écrit :

$$(A_1 \land \lnot A_2 \land \lnot A_3) \lor (\lnot A_1 \land A_2 \land \lnot A_3) \lor (\lnot A_1 \land \lnot A_2 \land A_3)$$

Forme équivalente :

$$(A_1 \lor A_2 \lor A_3) \land \lnot(A_1 \land A_2) \land \lnot(A_1 \land A_3) \land \lnot(A_2 \land A_3)$$

> [!METHODE]
> « Exactement une vraie parmi n affirmations » = disjonction des n cas « celle-ci seule vraie » = conjonction de la clause « au moins une » et des clauses « pas deux vraies ».

### Q2 (I.2)
> [!INDICATION]
> Traduire chaque affirmation en français logique : « au moins des glucides, mais pas de lipides » ; « si glucides alors pas de lipides » ; « aucun lipide ».

#### Solution
$$A_1 \equiv G \land \lnot L$$

$$A_2 \equiv G \to \lnot L \equiv \lnot G \lor \lnot L$$

$$A_3 \equiv \lnot L$$

### Q3 (I.3)
> [!INDICATION]
> Chercher les implications entre A1, A2, A3 une fois traduites : que vaut A2 si A3 est vraie ? Si A1 est vraie ?

> [!INDICATION]
> Avec la règle « exactement une vraie » (clauses ¬A2 ∨ ¬A3 et ¬A1 ∨ ¬A3), en déduire ¬A3 puis ¬A1, donc les valeurs de L et G ; conclure par De Morgan et vérifier avec la table de vérité.

#### Solution
A3 ⇒ A2 et A1 ⇒ A2, A1 ⇒ A3. La clause (¬A2 ∨ ¬A3) interdit A3 (sinon A2, contradiction), donc ¬A3, soit L. La clause (¬A1 ∨ ¬A3) donne ¬A1, soit ¬G ∨ L, donc ¬G avec L. Alors A2 est vraie, A1 et A3 fausses : exactement une vraie.

$$\boxed{G = \text{faux}}$$

$$\boxed{L = \text{vrai}}$$

**Conclusion** : les aliments doivent contenir des lipides et pas de glucides. (Table de vérification : seule la ligne (faux, vrai) convient.)

> [!PIEGE]
> Ne pas confondre « A1 ⇒ A2 » avec « A2 est la seule vraie » : c'est la combinaison des clauses qui élimine A1 et A3.

### Q4 (I.4)
> [!INDICATION]
> « Ne faites du sport que si vous prenez du repos » = S → R ; « si pas d'intellectuel alors pas de repos » = ¬I → ¬R. La dernière affirmation, tronquée dans la source, commence par « Prenez du repos ou faites des activités… ».

#### Solution
$$A_1 \equiv \lnot S \lor R$$

$$A_2 \equiv I \lor \lnot R$$

$$A_3 \equiv R \lor I$$

> [!PIEGE]
> La fin de A3 est coupée dans le texte source (« activités . . . ») : la question suivante montre que seule la complétion « intellectuelles » (R ∨ I) rend la règle satisfiable.

### Q5 (I.5)
> [!INDICATION]
> Dresser la table de vérité des trois affirmations sur (S, I, R) et ne garder que les lignes où exactement une colonne vaut 1.

> [!INDICATION]
> Pour lever l'indétermination sur la fin de A3 : tester aussi A3 = R ∨ S et constater qu'aucune ligne ne convient, ce qui confirme A3 = R ∨ I.

#### Solution
Table avec A3 = R ∨ I (0 = faux, 1 = vrai) :

| S | I | R | A1 | A2 | A3 | nb vraies |
|---|---|---|----|----|----|-----------|
| 0 | 0 | 0 | 1 | 1 | 0 | 2 |
| 0 | 0 | 1 | 1 | 0 | 1 | 2 |
| 0 | 1 | 0 | 1 | 1 | 1 | 3 |
| 0 | 1 | 1 | 1 | 1 | 1 | 3 |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 | 1 | 2 |
| 1 | 1 | 0 | 0 | 1 | 1 | 2 |
| 1 | 1 | 1 | 1 | 1 | 1 | 3 |

Une seule ligne convient :

$$\boxed{S = \text{vrai}}$$

$$\boxed{I = \text{faux}}$$

$$\boxed{R = \text{faux}}$$

**Conclusion** : pratiquer des activités sportives, sans activité intellectuelle ni repos. Avec A3 = R ∨ S, aucune des 8 lignes n'a exactement une vraie : la complétion R ∨ I est la seule cohérente.

> [!METHODE]
> Dès qu'un énoncé dit « une seule des affirmations est correcte », la table de vérité avec comptage des vraies est la méthode sûre, surtout quand les affirmations sont liées.

#### Compléments de cours — Partie I (logique des propositions)

**Traductions usuelles.** « P mais pas Q » se traduit par P ∧ ¬Q ; « si P alors Q » par ¬P ∨ Q (équivalent à ¬(P ∧ ¬Q)) ; « ne P que si Q » par P → Q ; « P ou Q » (ou inclusif) par P ∨ Q ; « aucun » par une négation. Une implication n'est pas une causalité : elle n'est fausse que quand P est vrai et Q est faux.

**Formes normales et clauses.** Toute formule peut se mettre sous forme normale disjonctive (disjonction de conjonctions de littéraux). Une clause est une disjonction de littéraux ; écrire un problème de satisfiabilité sous forme de clauses (forme normale conjonctive) permet d'appliquer la règle de résolution : des clauses (A ∨ B) et (¬A ∨ C) donnent (B ∨ C). Les formules de De Morgan ¬(P ∧ Q) ≡ ¬P ∨ ¬Q et ¬(P ∨ Q) ≡ ¬P ∧ ¬Q servent à faire rentrer les négations.

**« Exactement une vraie ».** Pour n affirmations A1,…,An, la règle « exactement une est vraie » s'écrit comme la disjonction des n cas « Ai seule vraie », ou comme la conjonction de la clause (A1 ∨ … ∨ An) et des clauses (¬Ai ∨ ¬Aj) pour i < j. Quand les affirmations sont liées par des implications (ici A3 ⇒ A2 et A1 ⇒ A2, A1 ⇒ A3), ces clauses éliminent directement des cas ; sinon, la table de vérité tranche.

## Partie II — Automates et langages

Cette partie construit l'opérateur « racine carrée » √ sur les langages puis sur les automates, et prouve la correction de la construction. **Rappel de cours** : un AFCD est un quintuplet A = (Q, X, i, T, δ) avec δ totale déterministe ; δ* étend δ aux mots (δ*(q, Λ) = q et δ*(q, e·m) = δ*(δ(q,e), m)) ; L(A) = {m : δ*(i, m) ∈ T}. Le langage reconnu se lit sur le graphe : éliminer les états non co-accessibles (qui ne mènent à aucun terminal), puis lire les chemins de l'initial aux terminaux. Pour √(L) = {m : m·m ∈ L}, l'astuce de l'automate √A est de faire tourner n+1 copies de A en parallèle, la copie i partant de l'état q_i : après lecture de m, le tuple vaut (δ*(q_i, m))_i, et le critère d'acceptation « t_0 = q_j et t_j ∈ T » teste exactement δ*(q_0, m·m) ∈ T.

### Q6 (II.1)
> [!INDICATION]
> Lire le graphe de E : quel état est un puits non terminal ? Quelles sont les seules transitions « utiles » ?

> [!INDICATION]
> Écrire les chemins de l'état initial A vers les terminaux C et E en évitant le puits : depuis B, depuis C, depuis E, quelles lettres mènent où ?

#### Solution
Depuis A, la lettre a mène au puits D (non terminal) : tout mot accepté commence par b. Transitions utiles : A—b→B, B—a→C, B—b→E, C—b→B, E—a→E. Les chemins de A vers {C, E} donnent :

$$\boxed{L(E) = b\,(ab)^*\,(a \cup b\,a^*)}$$

soit {b(ab)^k a : k ≥ 0} ∪ {b(ab)^k b a^j : k, j ≥ 0}. (Vérification : « ba » → C, « bb » → E, « bba » → E, « baba » → C.)

### Q7 (II.2)
> [!INDICATION]
> Commencer par un lemme auxiliaire : δ*(o, m·e) = δ(δ*(o,m), e), par récurrence sur |m|.

> [!INDICATION]
> Puis récurrence sur |n| pour δ*(o, m·n) = δ*(δ*(o,m), n) ; le cas n = e·n′ se traite en appliquant l'hypothèse de récurrence au mot m·e.

#### Solution
Lemme, par récurrence sur |m| :

$$\delta^*(o,\, m \cdot e) = \delta\bigl(\delta^*(o, m),\, e\bigr)$$

(m = Λ : définition de δ* ; m = e′·m′ : δ*(o, e′m′e) = δ*(δ(o,e′), m′e) = δ(δ*(δ(o,e′), m′), e) par H.R. = δ(δ*(o, e′m′), e)).

Récurrence sur |n| pour δ*(o, m·n) = δ*(δ*(o,m), n) : n = Λ évident ; n = e·n′ : δ*(o, m·e·n′) = δ*(δ*(o, m·e), n′) (H.R. sur n′) = δ*(δ(δ*(o,m), e), n′) (lemme), et si q = δ*(o,m), d = δ*(q, e·n′) = δ*(δ(q,e), n′) = δ*(δ(δ*(o,m),e), n′). D'où l'équivalence demandée :

$$\boxed{(q = \delta^*(o,m)) \land (d = \delta^*(q,n)) \iff d = \delta^*(o, m \cdot n)}$$

> [!METHODE]
> Pour manipuler δ* sur des concaténations, toujours commencer par le lemme « une lettre à droite », par récurrence sur le mot de gauche.

### Q8 (II.3)
> [!INDICATION]
> m ∈ √L(E) signifie m·m ∈ L(E) = b(ab)*(a ∪ ba*) ; m est donc non vide et commence par b. Poser m = b·u et étudier u·b·u ∈ (ab)*(a ∪ b a*).

#### Solution
L'étude des deux formes montre que m·m ∈ L(E) si et seulement si m = b ou m = (ba)^n (n ≥ 1) (vérifié exhaustivement sur les petits mots ; les formes b(ab)^k a et b(ab)^k b a^j ne sont des carrés que dans ces cas) :

$$\boxed{\sqrt{L(E)} = \{b\} \cup \{\, (ba)^n \mid n \geq 1 \,\}}$$

soit encore l'expression régulière :

$$b\,(\varepsilon \cup a\,(ba)^*)$$

### Q9 (II.4)
> [!INDICATION]
> Pour √(L²) : si m ∈ L, que vaut m·m dans L² ? L'inclusion réciproque est-elle vraie ? Chercher un contre-exemple avec deux mots de L dont la concaténation est un carré.

> [!INDICATION]
> Pour (√L)² : tester de petits langages (L = {a} ; L = {aa, bb}) pour voir si L ⊆ (√L)² et si (√L)² ⊆ L.

#### Solution
Si m ∈ L, alors m·m = m·m ∈ L², donc :

$$L \subseteq \sqrt{L^2}$$

strictement en général : pour L = {a, bab}, « ab »·« ab » = « a »·« bab » ∈ L² donc « ab » ∈ √(L²) mais « ab » ∉ L.

Pour (√L)² : L = {a} donne √L = ∅ (car « aa » ∉ L), donc (√L)² = ∅ ⊉ L ; L = {aa, bb} donne √L = {a, b} et (√L)² = {aa, ab, ba, bb} ∌̸ L (« ab » ∉ L). Donc :

$$\boxed{L \subseteq \sqrt{L^2}}$$

(inclusion stricte en général) et, de plus, $L$ et $(\sqrt{L})^2$ sont non comparables en général.

(Exposants de la source lus « √(L²) » et « (√L)² ».)

### Q10 (II.5)
> [!INDICATION]
> Appliquer la déf. II.7 : Q_√E = Q_E^5, i_√E = (q_0,…,q_4), transitions composante par composante, terminaux = tuples (t_i) tels que t_0 = q_j et t_j ∈ T.

> [!INDICATION]
> Calculer les tuples accessibles (δ*(q_i, m))_i pour les petits mots, marquer les terminaux, et ne garder que les états accessibles et co-accessibles.

#### Solution
Avec q_0=A, q_1=B, q_2=C, q_3=D, q_4=E : Q_√E = Q_E^5 (3125 tuples), i_√E = (A,B,C,D,E), T_√E = {(t_0,…,t_4) : ∃j, t_0 = q_j ∧ t_j ∈ {C,E}}, δ_√E(o,a) = (δ_E(o_i,a))_i.

Les 12 tuples accessibles (avec un mot representative et le test de terminaison) :

| tuple | mot | terminal ? |
|---|---|---|
| (A,B,C,D,E) | Λ | non |
| (D,C,D,D,E) | a | non |
| (B,E,B,D,D) | b | oui (q_1, t_1=E) |
| (D,D,D,D,E) | aa | non |
| (D,B,D,D,D) | ab | non |
| (C,E,C,D,D) | ba | oui (q_2, t_2=C) |
| (E,D,E,D,D) | bb | non (t_4=D) |
| (D,D,D,D,D) | aab | non |
| (D,C,D,D,D) | aba | non |
| (D,E,D,D,D) | abb | non |
| (B,D,B,D,D) | bab | non |
| (C,D,C,D,D) | baba | oui (q_2, t_2=C) |

Les états co-accessibles sont e0=(A,B,C,D,E), e1=(B,E,B,D,D), e2=(C,E,C,D,D), e3=(B,D,B,D,D), e4=(C,D,C,D,D). L'automate émondé : initial e0, terminaux {e1, e2, e4}, transitions e0—b→e1, e1—a→e2, e2—b→e3, e3—a→e4, e4—b→e3 :

| état | a | b |
|---|---|---|
| e0 | – | e1 |
| e1 | e2 | – |
| e2 | – | e3 |
| e3 | e4 | – |
| e4 | – | e3 |

> [!PIEGE]
> Ne pas confondre « accessible » et « utile » : seuls comptent les états accessibles depuis l'initial **et** co-accessibles (menant à un terminal). Ici 12 accessibles, 5 utiles.

### Q11 (II.6)
> [!INDICATION]
> Lire les mots acceptés par l'automate émondé de Q10, ou appliquer Q8/Q14.

#### Solution
Les chemins de e0 vers {e1, e2, e4} donnent b, ba, baba, bababa, … :

$$\boxed{L(\sqrt{E}) = \{b\} \cup \{\, (ba)^n \mid n \geq 1 \,\}}$$

soit encore l'expression régulière :

$$b\,(\varepsilon \cup a\,(ba)^*)$$

On retrouve √L(E) (Q8), comme l'exige Q14.

### Q12 (II.7)
> [!INDICATION]
> Vérifier un par un les cinq ingrédients de la définition d'un AFCD : ensemble d'états fini, état initial, terminaux, fonction de transition totale et déterministe.

#### Solution
Q_√A = Q_A^{n+1} est fini (produit fini d'ensembles finis) ; i_√A = (q_0,…,q_n) ∈ Q_√A ; T_√A ⊆ Q_√A ; pour tout tuple o et toute lettre a, chaque δ_A(o_i, a) existe et est unique, donc δ_√A(o,a) = (δ_A(o_i,a))_i est un unique tuple : δ_√A est totale et déterministe. **√A est un AFCD.**

### Q13 (II.8)
> [!INDICATION]
> Récurrence sur |m| ; au rang m = e·m′, appliquer l'hypothèse de récurrence au tuple δ_√A(o,e) et conclure composante par composante.

#### Solution
m = Λ : δ*_√A(o, Λ) = o = (o_i)_i. Hérédité, par définition de δ*_√A :

$$\delta^*_{\sqrt{A}}(o, e \cdot m') = \delta^*_{\sqrt{A}}\bigl(\delta_{\sqrt{A}}(o,e), m'\bigr)$$

Par hypothèse de récurrence appliquée au tuple δ_√A(o,e) :

$$\delta^*_{\sqrt{A}}\bigl(\delta_{\sqrt{A}}(o,e), m'\bigr) = \bigl(\delta^*_A(\delta_A(o_i, e), m')\bigr)_i$$

Enfin, par définition de δ*_A :

$$\bigl(\delta^*_A(\delta_A(o_i, e), m')\bigr)_i = \bigl(\delta^*_A(o_i, e \cdot m')\bigr)_i$$

$$\boxed{\delta^*_{\sqrt{A}}(o, m) = \bigl(\delta^*_A(o_i, m)\bigr)_{i=0}^{n}}$$

### Q14 (II.9)
> [!INDICATION]
> Écrire δ*_√A(i_√A, m) avec Q13 : c'est (δ*_A(q_i, m))_i. Poser t_0 = q_j ; le critère d'acceptation teste t_j ∈ T. Exprimer t_j avec Q7.

#### Solution
(t_i) = (δ*_A(q_i, m))_i, t_0 = δ*_A(q_0, m) = q_j (j unique). Acceptation ⇔ t_j ∈ T_A. Or t_j = δ*_A(q_j, m) et, d'après Q7 :

$$\delta^*_A(q_j, m) = \delta^*_A\bigl(\delta^*_A(q_0, m), m\bigr)$$

$$\delta^*_A\bigl(\delta^*_A(q_0, m), m\bigr) = \delta^*_A(q_0,\, m \cdot m)$$

Donc :

$$\boxed{m \in L(\sqrt{A}) \iff m \cdot m \in L(A)}$$

> [!METHODE]
> C'est le cœur de la construction : les n+1 copies partant de q_0,…,q_n servent à « deviner » le point de coupure de m·m en deux moitiés égales.

### Q15 (II.10)
> [!INDICATION]
> Reformuler Q14 comme une égalité de langages.

#### Solution
$$\boxed{L(\sqrt{A}) = \sqrt{L(A)}}$$

L'automate racine carrée reconnaît exactement la racine carrée du langage de A : la construction de la déf. II.7 est correcte.

#### Compléments de cours — Partie II (automates et racine carrée)

**Automate fini complet déterministe.** A = (Q, X, i, T, δ) avec δ : Q × X → Q totale et déterministe. L'extension δ* aux mots se définit par δ*(q, Λ) = q et δ*(q, e·m) = δ*(δ(q,e), m) ; le langage reconnu est L(A) = {m ∈ X* : δ*(i, m) ∈ T}. Un état est accessible s'il est atteint depuis i, co-accessible s'il mène à un terminal ; l'automate émondé ne garde que les états à la fois accessibles et co-accessibles (exemple II.2).

**Langages réguliers.** Sur un graphe d'automate, le langage reconnu s'obtient en lisant tous les chemins de l'état initial vers un terminal : c'est une expression régulière (méthode des chemins, ou élimination d'états). Ici, le puits D élimine toute lecture commençant par a, d'où L(E) = b(ab)*(a ∪ b a*).

**Composition de δ*.** Le lemme clé est δ*(o, m·e) = δ(δ*(o,m), e) (récurrence sur |m|), d'où par récurrence sur |n| : δ*(o, m·n) = δ*(δ*(o,m), n). Toute manipulation de δ* sur une concaténation passe par là.

**Racine carrée d'un langage et d'un automate.** √L = {m : m·m ∈ L}. L'automate √A = (Q_A^{n+1}, X, (q_0,…,q_n), T_√A, δ_√A) fait tourner n+1 copies de A en parallèle, la copie i partant de q_i ; après lecture de m le tuple vaut (δ*(q_i, m))_i (Q13), et le critère d'acceptation « t_0 = q_j et t_j ∈ T » teste exactement δ*(q_0, m·m) ∈ T, c'est-à-dire m·m ∈ L(A) (Q14). Bilan : L(√A) = √L(A). Attention : Q_√A a (n+1)^{n+1} tuples, mais presque tous sont inutiles — d'où l'intérêt de n'écrire que les états accessibles et co-accessibles (Q10).

## Partie III — Algorithmique et programmation

Cette partie mêle Python (non récursif) et CaML (récursif, sans boucle, sans référence, sans exception). **Rappel de cours** : en Python, `t = copy(p)` crée une copie superficielle indépendante, `t = p` crée un alias (même objet) ; `range(n)` va de 0 à n−1. En CaML, `match` avec gardes (`when`), `List.length`, `List.hd`/`List.tl`, `min_int` (élément neutre de `max` pour les arbres vides), `List.rev` ; récursivité terminale ou non. Arbre binaire : type `arbre = Vide | Noeud of arbre * int * arbre`, hauteur η(∅)=0, η(a)=1+max(η(G),η(D)). Numérotation hiérarchique (parcours en largeur) : racine = 1, fils de n = 2n et 2n+1, père de n = ⌊n/2⌋, niveau p = [2^p, 2^{p+1}−1]. Arbre complet de hauteur p : 2^p − 1 nœuds. Arbre parfait : niveaux complets sauf le dernier, rempli de gauche à droite. Tas = arbre parfait + propriété d'ordre O(a) (racine = maximum). Tri par tas : le max est à la racine ; on l'échange avec le dernier nœud, on réduit le tas, on rétablit la propriété par percolation descendante (`placer`).

### Q16 (III.1)
> [!INDICATION]
> (lire i l) doit renvoyer la tête de liste quand i = 1, et décrémenter i en avançant dans la queue.

#### Solution
```ocaml
let rec lire i l =
  match (i, l) with
  | (1, v :: _) -> v
  | (k, _ :: q) -> lire (k - 1) q
  | _ -> 0;;   (* cas impossible si 1 <= i <= List.length l *)
```

Chaque élément est parcouru au plus une fois (récursion sur la queue), en O(i).

### Q17 (III.2)
> [!INDICATION]
> Simuler pas à pas : i = 0, j = 0, 1, 2 ; i = 1, j = 0, 1 ; i = 2, j = 0 ; i = 3, aucune itération. Noter l'échange quand t[j+1] < t[j].

> [!INDICATION]
> `copy(p)` copie la liste : p n'est pas modifiée. Que devient `exemple` si t et p sont le même objet ?

#### Solution
Affichages de `print(i, j, t)` dans l'ordre :

```text
0 0 [1, 3, 4, 2]
0 1 [1, 3, 4, 2]
0 2 [1, 3, 2, 4]
1 0 [1, 3, 2, 4]
1 1 [1, 2, 3, 4]
2 0 [1, 2, 3, 4]
```

`resultat = [1, 2, 3, 4]` ; `exemple = [3, 1, 4, 2]` inchangée (copie indépendante). Avec `t = p`, les échanges modifient p en place : à la fin `exemple = [1, 2, 3, 4]` (= resultat) ; les affichages intermédiaires sont identiques.

> [!PIEGE]
> En Python, l'affectation `t = p` ne copie pas : toute modification de t est visible dans p. `copy` (module copy) dissocie les deux listes.

### Q18 (III.3)
> [!INDICATION]
> Utiliser les invariants donnés : initialisation (t = copy(p)), conservation par la boucle interne (l'échange fait « remonter » le max de la tranche), puis invariant externe final.

> [!INDICATION]
> dom et codom sont conservés par les échanges (permutation) et par la copie initiale ; l'invariant externe final donne directement le (iii).

#### Solution
Initialisation : t = copy(p) donne dom(t) = dom(p), codom(t) = codom(p). Boucle interne : si t_{j+1} < t_j, l'échange met l'ancien t_{j+1} en t_j ; l'invariant ∀k ∈ [1,j−1], t_k ≤ ancien t_j assure ∀k ∈ [1,j], t_k ≤ nouveau t_{j+1} ; dom et codom sont conservés par échange. Fin de la boucle interne : le max de la tranche [1, n−i] est en t_{n−i}, d'où l'invariant externe au rang suivant. En fin de boucle externe, ∀k ∈ [1, n[, t_k ≤ t_{k+1}. Avec r = t :

(i) $$\mathrm{dom}(r) = \mathrm{dom}(s)$$ donc n = m ;

(ii) $$\mathrm{codom}(r) = \mathrm{codom}(s)$$

(iii) $$\forall i \in [1, n[,\ r_i \leq r_{i+1}$$

> [!METHODE]
> Pour un tri, les trois propriétés à établir sont toujours : mêmes indices, mêmes valeurs (permutation), ordre croissant. Ici elles découlent toutes de l'invariant de boucle.

### Q19 (III.4)
> [!INDICATION]
> Donner un variant à chaque boucle : (n − i) pour la boucle externe, (n − i − 1 − j) pour la boucle interne ; chaque itération est en temps constant.

#### Solution
La boucle externe fait exactement n itérations, la boucle interne au plus n ; chaque itération est une comparaison et éventuellement un échange (O(1)). Les variants décroissent strictement vers 0 : **terminaison pour tout p**.

### Q20 (III.5)
> [!INDICATION]
> Compter les comparaisons : Σ_{i=0}^{n−1} (n−i−1). Quand le nombre d'échanges est-il maximal ?

#### Solution
Nombre de comparaisons, indépendant de p : Σ (n−i−1) = n(n−1)/2. Échanges maximaux quand toute comparaison déclenche un échange : p triée en ordre décroissant, ex. p = [n, n−1, …, 1]. Temps pire cas, chaque itération en O(1) :

$$\boxed{T(n) = \frac{n(n-1)}{2}}$$

donc :

$$\boxed{T(n) = O(n^2)}$$

### Q21 (III.6)
> [!INDICATION]
> Traduire les deux boucles imbriquées en deux fonctions récursives auxiliaires : `interne i j t` traite la paire (t_j, t_{j+1}), `externe i t` enchaîne les passes ; poser n = List.length l.

> [!INDICATION]
> Dans `interne`, distinguer le cas avec échange (b < a) du cas sans échange, et reconstruire la liste en avançant d'un cran.

#### Solution
```ocaml
let trier l =
  let n = List.length l in
  let rec interne i j t =
    if j >= n - i - 1 then t
    else
      match t with
      | a :: b :: q when b < a -> b :: interne i (j + 1) (a :: q)
      | a :: b :: q -> a :: interne i (j + 1) (b :: q)
      | _ -> t
  in
  let rec externe i t =
    if i >= n then t
    else externe (i + 1) (interne i 0 t)
  in
  externe 0 l;;
```

Complexité O(n²). Le résultat vérifie (i), (ii), (iii) de Q18.

> [!PIEGE]
> En CaML, les listes sont immutables : l'« échange » se fait en reconstruisant la liste (b :: interne … (a :: q)), pas par mutation.

### Q22 (III.7)
> [!INDICATION]
> Reconstruire le quatrième arbre de l'exemple III.1 à partir du tableau de numérotation hiérarchique de l'exemple III.10 : [4, 3, 2, 1].

#### Solution
N_1 = 4, N_2 = 3, N_3 = 2, N_4 = 1 (fils gauche de N_2) :

```ocaml
Noeud (Noeud (Noeud (Vide, 1, Vide), 3, Vide), 4, Noeud (Vide, 2, Vide));;
```

### Q23 (III.8)
> [!INDICATION]
> Par récurrence structurelle : hauteur de l'arbre vide, puis hauteur d'un nœud en fonction de celles de ses deux fils.

#### Solution
$$\eta(\varnothing) = 0$$

Pour $a \neq \varnothing$ :

$$\eta(a) = 1 + \max\bigl(\eta(G(a)),\ \eta(D(a))\bigr)$$

### Q24 (III.9)
> [!INDICATION]
> Max : un chemin simple a au plus n nœuds ; quel arbre réalise un chemin de n nœuds ? Min : au niveau k il y a au plus 2^k nœuds, donc n ≤ 2^η − 1.

#### Solution
**Max** : l'arbre peigne (chaîne), η = n. **Min** : n ≤ Σ_{k=0}^{η−1} 2^k = 2^η − 1, donc η ≥ log₂(n+1) ; l'arbre parfait rempli niveau par niveau atteint la borne :

$$\boxed{\eta_{\max} = n}$$

$$\boxed{\eta_{\min} = \lceil \log_2(n+1) \rceil}$$

### Q25 (III.10)
> [!INDICATION]
> Dans la numérotation hiérarchique, après la racine viennent les nœuds de G(a), puis ceux de D(a) : calculer |G(a)| pour savoir dans quel fils chercher.

#### Solution
```ocaml
let rec taille a =
  match a with
  | Vide -> 0
  | Noeud (g, _, d) -> 1 + taille g + taille d;;

let rec lire i a =
  match a with
  | Noeud (g, v, d) ->
      if i = 1 then v
      else
        let tg = taille g in
        if i - 1 <= tg then lire (i - 1) g
        else lire (i - 1 - tg) d
  | Vide -> 0;;
```

La recherche suit un seul chemin racine → nœud visé.

### Q26 (III.11)
> [!INDICATION]
> Pour vérifier O(a) en une passe, faire renvoyer par la fonction auxiliaire un couple (O(a), maximum des étiquettes de a) ; l'arbre vide renvoie (true, min_int).

#### Solution
```ocaml
let rec aux a =
  match a with
  | Vide -> (true, min_int)
  | Noeud (g, v, d) ->
      let (og, mg) = aux g in
      let (od, md) = aux d in
      (og && od && mg <= v && md <= v, max v (max mg md));;

let verifier a = fst (aux a);;
```

Chaque nœud visité une fois. `verifier a = true` ssi O(a).

### Q27 (III.12)
> [!INDICATION]
> Récurrence sur p : niveau 0 = la racine ; dans un arbre complet, tout nœud d'un niveau non profond a deux fils.

#### Solution
p = 0 : 1 = 2^0 nœud. Hérédité : si le niveau p a 2^p nœuds et p < η−1, chacun a deux fils, donc le niveau p+1 a 2·2^p nœuds :

$$\boxed{2^p \text{ nœuds au niveau } p}$$

### Q28 (III.13)
> [!INDICATION]
> Sommer les tailles des niveaux 0 à p−1 d'un arbre complet de hauteur p.

#### Solution
$$\boxed{n = \sum_{k=0}^{p-1} 2^k}$$

$$\boxed{n = 2^p - 1}$$

### Q29 (III.14)
> [!INDICATION]
> Inverser la formule de Q28.

#### Solution
Avec p = η(a), la formule de Q28 donne :

$$\boxed{\eta(a) = \log_2(n+1)}$$

### Q30 (III.15)
> [!INDICATION]
> En une passe, faire renvoyer par l'auxiliaire (hauteur, « complet à sa hauteur », « parfait à sa hauteur ») ; appliquer la déf. III.7 avec les triplets des deux fils.

> [!INDICATION]
> Complet à hauteur h : deux fils complets de hauteur h−1. Parfait à hauteur h : complet, ou (fils gauche parfait h−1 et fils droit complet h−2), ou (fils gauche complet h−1 et fils droit parfait h−1).

> [!INDICATION]
> Vérifier le code sur les quatre arbres de l'exemple III.1 : (4, Quelconque), (3, Complet), (3, Parfait), (3, Parfait).

#### Solution
```ocaml
type categorieArbre = Complet | Parfait | Quelconque;;

let analyser a =
  let rec aux a =
    match a with
    | Vide -> (0, true, true)
    | Noeud (g, v, d) ->
        let (hg, cg, pg) = aux g in
        let (hd, cd, pd) = aux d in
        let h = 1 + max hg hd in
        let c = (hg = h - 1) && (hd = h - 1) && cg && cd in
        let p =
          c
          || (hg = h - 1 && pg && hd = h - 2 && cd)
          || (hg = h - 1 && cg && hd = h - 2 && cd)
          || (hg = h - 1 && cg && hd = h - 1 && pd)
        in
        (h, c, p)
  in
  let (h, c, p) = aux a in
  if c then (h, Complet) else if p then (h, Parfait) else (h, Quelconque);;
```

Vérification sur l'exemple III.1 : (4, Quelconque), (3, Complet), (3, Parfait), (3, Parfait).

> [!PIEGE]
> Ne pas confondre complet et parfait : le quatrième arbre (4 nœuds, hauteur 3) n'est pas complet (niveau 2 incomplet) mais est parfait (dernier niveau aligné à gauche).

### Q31 (III.16)
> [!INDICATION]
> Le niveau p commence à quel numéro ? (Les niveaux 0 à p−1 contiennent 2^p − 1 nœuds.)

#### Solution
Le niveau p commence au numéro 2^p, donc le nœud n a à sa gauche dans son niveau :

$$\boxed{n - 2^p \text{ nœuds}}$$

### Q32 (III.17)
> [!INDICATION]
> Les fils de n sont 2n et 2n+1 (question suivante) ; le niveau p+1 commence à quel numéro ?

#### Solution
Les fils de n sont au niveau p+1 ; ceux-ci commencent au numéro 2^{p+1}. Les nœuds à gauche des fils de n dans ce niveau sont ceux de numéros < 2n :

$$\boxed{2n - 2^{p+1} = 2\,(n - 2^p)}$$

### Q33 (III.18)
> [!INDICATION]
> Le nœud n est le (n − 2^p + 1)-ième de son niveau ; numéroter ses fils dans le niveau p+1 (qui commence en 2^{p+1}).

#### Solution
Ses fils sont le (2(n − 2^p) + 1)-ième et le (2(n − 2^p) + 2)-ième nœuds du niveau p+1 :

$$\boxed{\text{fils gauche de } n = N_{2n}}$$

$$\boxed{\text{fils droit de } n = N_{2n+1}}$$

### Q34 (III.19)
> [!INDICATION]
> Inverser la relation de Q33 : si n = 2k ou 2k+1, qui est le père ?

#### Solution
Pour $n \geq 2$ :

$$\boxed{\text{père de } n = \left\lfloor \frac{n}{2} \right\rfloor}$$

### Q35 (III.20)
> [!INDICATION]
> Sur un arbre parfait, le chemin de la racine au nœud i s'obtient en divisant i par 2 (Q34) ; la parité de i dit si l'on va à gauche (i pair) ou à droite.

#### Solution
```ocaml
let rec lire i a =
  match a with
  | Noeud (g, v, d) ->
      if i = 1 then v
      else if i mod 2 = 0 then lire (i / 2) g
      else lire (i / 2) d
  | Vide -> 0;;
```

On ne parcourt que la branche racine → nœud i, en O(log |a|).

> [!METHODE]
> La numérotation hiérarchique est exactement celle du tas tableau : fils en 2i, 2i+1, père en ⌊i/2⌋. C'est elle qui rend le tas si efficace en tableau.

### Q36 (III.21)
> [!INDICATION]
> `construire l = aux2 l Vide` ; dérouler : à chaque appel, aux1 remplit l'arbre en largeur (fils gauche d'abord, puis fils droit) et renvoie le suffixe de liste restant ; aux2 relance tant que le suffixe est non vide.

> [!INDICATION]
> Poser des noms sur les arbres intermédiaires (A1, A2, A3) pour alléger l'écriture, et vérifier à la fin que les étiquettes 1..6 sont en numérotation hiérarchique.

#### Solution
Détail des appels pour `exemple = [1; 2; 3; 4; 5; 6]` (A1 = Noeud(Noeud(Vide,2,Vide),1,Noeud(Vide,3,Vide)), A2 = Noeud(Noeud(Vide,4,Vide),2,Noeud(Vide,5,Vide)), A3 = Noeud(A2,1,Noeud(Noeud(Vide,6,Vide),3,Vide))) :

1. `aux1 [1;2;3;4;5;6] Vide` → `(Noeud(Vide,1,Vide), [2;3;4;5;6])`
2. `aux2 [2;3;4;5;6] (Noeud(Vide,1,Vide))` appelle `aux1 [2;3;4;5;6] (Noeud(Vide,1,Vide))`
3. `aux1 [2;3;4;5;6] Vide` → `(Noeud(Vide,2,Vide), [3;4;5;6])`
4. `aux1 [3;4;5;6] Vide` → `(Noeud(Vide,3,Vide), [4;5;6])`
5. `aux1 [2;3;4;5;6] (Noeud(Vide,1,Vide))` → `(A1, [4;5;6])`
6. `aux2 [4;5;6] A1` appelle `aux1 [4;5;6] A1`
7. `aux1 [4;5;6] (Noeud(Vide,2,Vide))` appelle `aux1 [4;5;6] Vide`
8. `aux1 [4;5;6] Vide` → `(Noeud(Vide,4,Vide), [5;6])`
9. `aux1 [5;6] Vide` → `(Noeud(Vide,5,Vide), [6])`
10. `aux1 [4;5;6] (Noeud(Vide,2,Vide))` → `(A2, [6])`
11. `aux1 [6] (Noeud(Vide,3,Vide))` appelle `aux1 [6] Vide`
12. `aux1 [6] Vide` → `(Noeud(Vide,6,Vide), [])`
13. `aux1 [6] (Noeud(Vide,3,Vide))` → `(Noeud(Noeud(Vide,6,Vide),3,Vide), [])`
14. `aux1 [4;5;6] A1` → `(A3, [])`
15. `aux2 [] A3` appelle `aux1 [] A3`
16. `aux1 [] A3` → `(A3, [])`
17. `aux2 [] A3` → `A3`

Résultat :

```ocaml
Noeud (Noeud (Noeud (Vide, 4, Vide), 2, Noeud (Vide, 5, Vide)),
       1,
       Noeud (Noeud (Vide, 6, Vide), 3, Vide));;
```

Arbre parfait à 6 nœuds, étiquettes 1..6 en numérotation hiérarchique.

### Q37 (III.22)
> [!INDICATION]
> Montrer d'abord un lemme par récurrence sur a : aux1 remplit les fils vides de a en largeur (gauche d'abord), de gauche à droite, avec les éléments de s dans l'ordre, en conservant les étiquettes existantes.

> [!INDICATION]
> Si C_p(a), a a 2^p − 1 nœuds et 2^p fils vides (les feuilles du dernier niveau). Comparer alors m = |s| à 2^p pour distinguer (ii), (iii), (iv).

> [!INDICATION]
> (iii) : un niveau p rempli partiellement mais de gauche à droite donne un arbre parfait de hauteur p+1 ; (iv) : rempli complètement, c'est un arbre complet de hauteur p+1, et le reste r est le suffixe de s.

#### Solution
Lemme vrai par récurrence structurelle sur a (cas Vide et Noeud(g,v,d) : on remplit g puis d avec le reste = ordre en largeur ; les v sont conservées). Avec C_p(a) : 2^p − 1 nœuds existants (numéros < 2^p), 2^p vides remplis aux numéros 2^p, 2^p+1, … dans l'ordre.

(i) $$\forall i < 2^p,\ E(N_i(b)) = E(N_i(a))$$

(ii) m = 0 : b = a, C_p(b), r = [] donc n = 0.

(iii) 1 ≤ m < 2^p : les m éléments remplissent les m premiers vides du niveau p, alignés à gauche ; b est parfait de hauteur p+1, n = 0, et $$\forall i \in \mathrm{dom}(s),\ E(N_{i+2^p-1}(b)) = s_i$$

(iv) m ≥ 2^p : le niveau p est rempli complètement, b est complet de hauteur p+1 (C_{p+1}(b)), n = m − 2^p et $$\forall i \in \mathrm{dom}(r),\ r_i = s_{i+2^p-1}$$

### Q38 (III.23)
> [!INDICATION]
> Par récurrence sur les appels à aux2, avec Q37 : chaque tour part d'un arbre complet C_p et ou bien termine (résultat parfait, liste épuisée), ou bien produit C_{p+1} avec le suffixe restant.

#### Solution
Chaque tour consomme au moins un élément (Q39), donc l'enchaînement s'arrête. Le résultat a = construire s vérifie : (i) P_p(a) (dernier niveau rempli de gauche à droite) ; (ii) |a| = m (un nœud créé par élément) ; (iii) 2^{p−1} ≤ m < 2^p (niveaux 0 à p−2 complets, niveau p−1 non vide et incomplet sauf si m = 2^p − 1, auquel cas a est complet donc parfait) ; (iv) ∀i ∈ dom(s), E(N_i(a)) = s_i (remplissage en largeur dans l'ordre hiérarchique).

### Q39 (III.24)
> [!INDICATION]
> aux1 : récurrence structurelle sur l'arbre (chaque appel récursif porte sur un sous-arbre strict). aux2 : variant = longueur de la liste restante, qui décroît strictement car chaque appel à aux1 avec liste non vide consomme au moins un élément.

#### Solution
- aux1 termine par récurrence structurelle sur a.
- Si l ≠ [], aux1 l a consomme ≥ 1 élément (récurrence sur a), donc le suffixe renvoyé est strictement plus court : aux2 termine (variant |l|).
- construire l = aux2 l Vide termine pour toute liste l.

### Q40 (III.25)
> [!INDICATION]
> Majorer grossièrement : combien de passes aux2 au maximum ? Combien d'appels récursifs coûte une passe aux1 au maximum ?

#### Solution
Chaque passe consomme au moins un élément de la liste : au plus n passes. Chaque passe appelle aux1 sur un arbre d'au plus n nœuds, et aux1 fait au plus un appel récursif par nœud (récurrence sur un seul fils à la fois) : O(n) appels par passe. Pire cas (ex. s = [1; …; n], ou n = 2^k) :

$$\boxed{\text{nombre d'appels récursifs} \leq n \times O(n)}$$

soit au total :

$$\boxed{\text{nombre d'appels récursifs} = O(n^2)}$$

### Q41 (III.26)
> [!INDICATION]
> La racine du tas résultat est le maximum de {v, E(g), E(d)}. Si c'est v, Noeud(g,v,d) convient. Sinon, le max est la racine de g (ou de d) : la mettre à la racine et placer v récursivement dans ce sous-arbre.

#### Solution
```ocaml
let rec placer g v d =
  match (g, d) with
  | (Vide, Vide) -> Noeud (Vide, v, Vide)
  | (Noeud (gg, vg, gd), _) ->
      let ed = match d with Vide -> min_int | Noeud (_, vd, _) -> vd in
      if v >= vg && v >= ed then Noeud (g, v, d)
      else if vg >= ed then Noeud (placer gg v gd, vg, d)
      else (match d with
            | Noeud (dg, vd, dd) -> Noeud (g, vd, placer dg v dd)
            | Vide -> Noeud (g, v, d))
  | (Vide, Noeud (dg, vd, dd)) ->
      if v >= vd then Noeud (g, v, d)
      else Noeud (g, vd, placer dg v dd);;
```

Tas résultat (racine = max de toutes les étiquettes, sous-arbres tas), hauteur 1 + max(η(g), η(d)) (perfect), et l'on ne parcourt qu'une branche de g ou de d.

> [!PIEGE]
> min_int sert de « moins l'infini » pour l'arbre vide : E(Vide) n'existe pas, mais max ne doit pas en tenir compte.

### Q42 (III.27)
> [!INDICATION]
> Pour que le résultat de aux1 soit un tas à chaque nœud, remplacer la reconstruction du nœud par un appel à placer (qui réordonne localement sans changer la structure parfaite).

#### Solution
Modification minimale de aux1 : `Noeud(rga, v, d)` → `placer rga v d` et `Noeud(rga, v, rda)` → `placer rga v rda` :

```ocaml
let construire l =
  let rec aux1 l a =
    match l, a with
    | ([], _) -> (a, l)
    | (t :: q, Vide) -> (Noeud (Vide, t, Vide), q)
    | (_, Noeud (g, v, d)) ->
        (match aux1 l g with
         | (rga, []) -> (placer rga v d, [])
         | (rga, rgl) ->
             (match aux1 rgl d with
              | (rda, rdl) -> (placer rga v rda, rdl)))
  in
  let rec aux2 l a =
    match aux1 l a with
    | (ra, []) -> ra
    | (ra, rl) -> aux2 rl ra
  in
  aux2 l Vide;;
```

Structure parfaite inchangée, et chaque nœud devient un tas : le résultat vérifie T(a) = P(a) ∧ O(a).

### Q43 (III.28)
> [!INDICATION]
> Percolation descendante : tant que le nœud i a un fils (2i ≤ f), choisir le plus grand des deux fils j ; si a[i] < a[j], échanger et continuer en j, sinon s'arrêter.

> [!INDICATION]
> Convention d'adressage : a[i−1] = étiquette du nœud i (tableau Python indicé à partir de 0, numéros de nœuds à partir de 1).

#### Solution
```python
def placer(r, a, f):
    i = r
    while 2*i <= f:
        j = 2*i
        if 2*i + 1 <= f and a[2*i] > a[2*i - 1]:
            j = 2*i + 1
        if a[i-1] >= a[j-1]:
            break
        a[i-1], a[j-1] = a[j-1], a[i-1]
        i = j
```

Une seule branche parcourue (O(log f)), seules des cases d'indices ≥ r modifiées ; à la fin N_r(a′) est un tas. Non récursif.

### Q44 (III.29)
> [!INDICATION]
> Appliquer placer à tous les nœuds internes, du dernier vers la racine : les feuilles sont déjà des tas, donc quand on traite r, ses fils sont des tas.

#### Solution
```python
def entasser(a):
    n = len(a)
    for r in range(n//2, 0, -1):
        placer(r, a, n)
```

Par récurrence descendante, chaque N_r(a′) devient un tas ; a′ reste parfait et codom(a′) = codom(a). Non récursif.

### Q45 (III.30)
> [!INDICATION]
> Appliquer le algorithme du tri par tas au tas [4, 3, 2, 1] : à chaque étape, max (racine) → fin de la séquence triée, dernier nœud supprimé et sa valeur mise à la racine, puis percolation placer(1, a, f).

> [!INDICATION]
> Représenter chaque étape par l'arbre et par le tableau ; le tas rétrécit d'un nœud à chaque étape.

> [!INDICATION]
> Détail de la percolation à l'étape 1 : racine 1, fils 3 et 2 → on échange avec le plus grand fils (3), puis on s'arrête (fils de 3 inexistants dans un tas à 3 nœuds).

#### Solution
```text
étape 0 :        4            tas : [4, 3, 2, 1]   triée : [_, _, _, _]
               3   2
              1
étape 1 :        3            tas : [3, 1, 2]      triée : [_, _, _, 4]
               1   2         (4 parti en position 4 ; 1 mis à la racine,
                              placer échange 1 et 3)
étape 2 :        2            tas : [2, 1]         triée : [_, _, 3, 4]
               1             (3 parti en position 3 ; 2 à la racine,
                              placer ne change rien car 2 >= 1)
étape 3 :        1            tas : [1]            triée : [_, 2, 3, 4]
                              (2 parti en position 2 ; 1 à la racine)
résultat : triée : [1, 2, 3, 4]  (1 parti en position 1, tas vide)
```

### Q46 (III.31)
> [!INDICATION]
> Combiner entasser (Q44) et placer (Q43) : après entasser(s), échanger à chaque tour la racine (max) avec la dernière case du tas courant, puis placer(1, s, k) sur le tas rétréci.

#### Solution
```python
def trier(s):
    n = len(s)
    entasser(s)
    for k in range(n-1, 0, -1):
        s[0], s[k] = s[k], s[0]
        placer(1, s, k)
```

codom(s′) = codom(s), tableau trié croissant, non récursif, O(n log n).

### Q47 (III.32)
> [!INDICATION]
> Deux étapes : supprimer le dernier nœud N_i en suivant sa branche (parité de i, Q33/Q34), puis remplacer la racine par l'étiquette de ce dernier nœud avec placer (les sous-arbres de la racine sont des tas).

> [!INDICATION]
> Pour supprimer N_i (i = |a|) : si i est pair, N_i = N_{i/2}(G(a)) et i/2 = |G(a)| ; si i est impair, N_i = N_{i/2}(D(a)) et i/2 = |D(a)| — d'où une récursion sur le seul sous-arbre concerné.

#### Solution
```ocaml
let rec taille a =
  match a with
  | Vide -> 0
  | Noeud (g, _, d) -> 1 + taille g + taille d;;

let rec sans_dernier i a =
  match a with
  | Noeud (g, v, d) when i = 1 -> (Vide, v)
  | Noeud (g, v, d) ->
      if i mod 2 = 0 then
        let (g', v') = sans_dernier (i / 2) g in
        (Noeud (g', v, d), v')
      else
        let (d', v') = sans_dernier (i / 2) d in
        (Noeud (g, v, d'), v')
  | Vide -> (Vide, 0);;

let remonter i a =
  let (a', v) = sans_dernier i a in
  match a' with
  | Vide -> Vide
  | Noeud (g, _, d) -> placer g v d;;
```

`sans_dernier` ne parcourt que la branche racine → dernier nœud (i pair : N_i = N_{i/2}(G(a)) avec i/2 = |G(a)| ; i impair : N_i = N_{i/2}(D(a)) avec i/2 = |D(a)|). Résultat : tas de taille |a| − 1, étiquettes = celles de a sauf E(a).

### Q48 (III.33)
> [!INDICATION]
> Construire d'abord un tas parfait à partir de la liste (variante de construire, Q42), puis extraire à chaque tour le maximum (racine) avec remonter, en accumulant les maxima.

> [!INDICATION]
> Les maxima sortent en ordre décroissant : accumuler en tête de liste et renverser à la fin (List.rev).

#### Solution
```ocaml
let construire_tas l =
  let rec aux1 l a =
    match l, a with
    | ([], _) -> (a, l)
    | (t :: q, Vide) -> (Noeud (Vide, t, Vide), q)
    | (_, Noeud (g, v, d)) ->
        (match aux1 l g with
         | (rga, []) -> (placer rga v d, [])
         | (rga, rgl) ->
             (match aux1 rgl d with
              | (rda, rdl) -> (placer rga v rda, rdl)))
  in
  let rec aux2 l a =
    match aux1 l a with
    | (ra, []) -> ra
    | (ra, rl) -> aux2 rl ra
  in
  aux2 l Vide;;

let rec trier l =
  let a = construire_tas l in
  let rec extrait a acc =
    match a with
    | Vide -> List.rev acc
    | Noeud (_, v, _) -> extrait (remonter (taille a) a) (v :: acc)
  in
  extrait a [];;
```

`trier l` renvoie la liste triée des valeurs de l. Fonctions récursives (ou auxiliaires récursives), sans boucle, référence ni exception.

## Bilan

**Méthodes à retenir** :

- Logique (Q1–Q5) : traduire « exactement une vraie » en disjonction de cas ou en clauses ; exploiter les implications entre affirmations ; De Morgan ; table de vérité avec comptage des vraies en dernier recours sûr. Q3 : (G,L) = (faux, vrai) ; Q5 : (S,I,R) = (vrai, faux, faux) avec A3 = R ∨ I.
- Automates (Q6–Q15) : lire L(A) sur le graphe en éliminant le puits ; lemme δ*(o, m·e) = δ(δ*(o,m), e) puis composition δ*(o, m·n) = δ*(δ*(o,m), n) (Q7) ; construction √A par tuples de Q_A^{n+1} partant de (q_0,…,q_n) ; preuve par récurrence de δ*_√A(o,m) = (δ*_A(o_i,m))_i (Q13) ; critère d'acceptation t_0 = q_j, t_j ∈ T qui teste m·m ∈ L(A) (Q14) ; d'où L(√A) = √L(A) (Q15). Sur l'exemple : L(E) = b(ab)*(a ∪ ba*), √L(E) = {b} ∪ (ba)^+, √E émondé à 5 états. Q9 : L ⊆ √(L²) stricte en général ; L et (√L)² non comparables.
- Algorithmique (Q16–Q48) : tri à bulles — invariants de boucle, terminaison par variants, pire cas = entrée décroissante, Θ(n²) comparaisons ; traduction récursive en CaML (Q21). Arbres : η(∅)=0, η(a)=1+max(η(G),η(D)) ; complet de hauteur p : 2^p−1 nœuds, niveau p = 2^p nœuds, η = log₂(n+1) ; numérotation hiérarchique fils 2n/2n+1, père ⌊n/2⌋, niveau p commence en 2^p ; `construire` remplit en largeur, O(n²) d'appels au pire cas (majoration). Tas : `placer` par percolation d'une branche (CaML récursif Q41, Python itératif Q43), `entasser` bottom-up (Q44), tri par tas en O(n log n) (Python Q46, CaML Q48 avec `remonter`).

**Pré-requis à revoir** : logique propositionnelle (tables de vérité, De Morgan, clauses) ; automates finis (δ*, langages réguliers, déterminisation, accessibilité/co-accessibilité) ; récursivité en CaML (match, listes, arbres, récurrence structurelle) ; invariants de boucle et complexité ; arbres binaires (hauteur, complétude, perfection, numérotation hiérarchique) ; tas et tri par tas.

**Questions classiques transposables** : Q7 (composition de δ*), Q10 (construction produit et émondage), Q13–Q14 (preuve par récurrence sur les mots), Q18–Q20 (invariants de boucle et pire cas d'un tri), Q21 (traduction itératif → récursif), Q30 (classification d'arbre en une passe), Q33–Q35 (adressage hiérarchique), Q36 (trace d'auxiliaires récursives), Q41/Q43 (percolation), Q45–Q48 (tri par tas dans les deux langages).

**Limites de la source** : figures illisibles mais données textuelles suffisantes ; A3 de I.5 tronquée (complétion R ∨ I déduite de la satisfiabilité) ; exposants de II.4 lus comme √(L²) et (√L)² — ces points sont détaillés dans la revue.

#### Compléments de cours — Partie III (arbres, tas, complexité)

**Arbres binaires en CaML.** Le type `arbre = Vide | Noeud of arbre * int * arbre` se parcourt par récurrence structurelle : tout appel récursif porte sur un sous-arbre strict, ce qui garantit la terminaison. Hauteur : η(∅) = 0, η(Noeud(g,v,d)) = 1 + max(η(g), η(d)). Un arbre complet de hauteur p a tous ses niveaux 0..p−1 remplis : 2^k nœuds au niveau k, 2^p − 1 au total. Un arbre parfait est complet, ou son dernier niveau est rempli de gauche à droite (déf. III.7). La numérotation hiérarchique (parcours en largeur, racine = 1) donne l'adressage célèbre : fils de n = 2n et 2n+1, père de n = ⌊n/2⌋, niveau p = [2^p, 2^{p+1}−1]. C'est ce qui permet de représenter un arbre parfait dans un tableau (exemple III.10).

**Tas et percolation.** Un tas est un arbre parfait partiellement ordonné (racine = maximum). `placer` insère une valeur en parcourant une seule branche (percolation descendante en tableau, Q43 ; récursive sur l'arbre, Q41). `entasser` construit un tas bottom-up en appelant `placer` sur tous les nœuds internes. Le tri par tas répète : échanger racine (max) et dernier nœud, réduire le tas, percoler — d'où O(n log n) et un tri en place en Python (Q46), ou via `remonter` en CaML (Q47–Q48).

**Tri à bulles.** Chaque passe fait remonter le maximum de la tranche restante vers la droite ; après n passes, le tableau est trié. Invariants de boucle, terminaison par variants, n(n−1)/2 comparaisons dans tous les cas, échanges maximaux pour une entrée décroissante.

**Complexité en nombre d'appels (Q40).** Majoration grossière mais sûre : au plus n passes d'aux2 (chacune consomme ≥ 1 élément), au plus O(n) appels récursifs d'aux1 par passe (un par nœud de l'arbre) → O(n²).
