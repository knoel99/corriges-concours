# X MP — Informatique (option) 2006 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Dictionnaires » dure quatre heures et se déroule sans calculatrice. Elle comporte quinze questions en six parties. Les mots sont d'abord représentés par des listes, puis les dictionnaires par des tries tabulés et binaires. Après leur comparaison et leur conversion, ces structures servent à énumérer les mots d'un chevalet et les anagrammes en plusieurs mots.

Les trois premières parties construisent deux représentations qui partagent les préfixes. La quatrième fait entrer en jeu le coût d'initialisation des tableaux et le nombre de frères balayés. Les deux dernières exploitent la même idée de parcours contraint. En Q15, il faut aussi décider où couper la phrase.

Commencer par fixer le sens de lecture des listes en Q1–Q2. Les Q4–Q6 et Q8–Q10 répètent ensuite les mêmes opérations dans deux structures. Les mettre en regard facilite les conversions. Dans cette épreuve de quatre heures, réserver du temps aux bornes de la Q11 et à la preuve que les parcours des Q14–Q15 énumèrent toutes les solutions sans répétition.

**Langage choisi — Caml Light.** La constante `n_alphabet` désigne $N$, le cardinal de l'alphabet, et `lettre` est la primitive d'affichage de l'énoncé. Dans les dictionnaires, l'indice 0 code le marqueur terminal écrit `$` dans le sujet.

## Partie I — Mots

**Rappel de cours.** En Caml, `c :: suite` se construit en temps constant. Pour un préfixe représenté en DG, cette opération ajoute donc une lettre à sa droite dans le mot. Un appel récursif est terminal si l'appelant peut en renvoyer le résultat immédiatement.

### Q1

> [!INDICATION]
> Sur la liste DG, quelle partie faut-il écrire entre l'entrée dans le premier appel et l'impression de la tête ? Où placer le passage à la ligne pour qu'il n'ait lieu qu'une fois ?

#### Solution

La tête d'une liste DG représente la dernière lettre. On écrit le reste avant la tête, puis on passe à la ligne une fois le mot entier écrit.

```ocaml
type mot == int list;;

let rec ecrireDG = function
  | [] -> ()
  | c :: suite ->
      ecrireDG suite;
      lettre c;;

let imprimer u =
  ecrireDG u;
  lettre (-1);;
```

Sur la liste `[1; 2; 3]`, les appels descendent jusqu'à la liste vide. Le premier retour écrit 3, puis viennent 2 et 1. Remonter la pile fournit ainsi exactement l'ordre d'impression. Une liste vide en entrée donne un simple retour à la ligne.

### Q2

> [!INDICATION]
> Chercher un invariant reliant la partie déjà lue à une liste auxiliaire. Quelle opération sur la tête de cette liste permet d'avancer sans recopier le résultat intermédiaire ?

#### Solution

L'accumulateur contient la partie déjà lue dans l'ordre inverse. Le traitement de la tête maintient cet invariant en temps constant.

```ocaml
let inverseDe u =
  let rec retourner resultat = function
    | [] -> resultat
    | c :: suite -> retourner (c :: resultat) suite
  in
  retourner [] u;;
```

**La même fonction convertit dans les deux sens.** Son temps est linéaire en la longueur de la liste.

> [!METHODE]
> Pour vérifier l'accumulateur, dérouler deux appels. Après la lecture de 1 puis de 2, il vaut `[2; 1]` et l'appel suivant ne reçoit plus ces deux éléments dans la liste à lire. Arrivé à la liste vide, tout le travail est accompli. L'appel récursif est terminal, à la différence de celui de `ecrireDG`.

## Partie II — Dictionnaires

**Rappel de cours.** Chaque préfixe distinct du dictionnaire a son nœud et chaque terminaison ajoute une feuille. Un caractère de terminaison distinct des lettres permet de reconnaître un mot même si son chemin se prolonge vers d'autres mots. Dans la version tabulée, `VideT` désigne une case inoccupée et une feuille est un nœud bien présent.

### Q3

> [!INDICATION]
> Isoler la situation sans aucun mot et celle où le premier caractère du chemin est déjà le marqueur terminal.

> [!INDICATION]
> Pour la réciproque, considérer les étiquettes des chemins vers les feuilles. Pourquoi suffit-il de regarder ces chemins pour retrouver l'arbre entier ?

#### Solution

**a)** Le dictionnaire vide est `VideT`. Le dictionnaire réduit au mot vide a une racine dont seule la case 0 est occupée, par une feuille. Une feuille est un `NoeudT` dont toutes les cases valent `VideT`.

```ocaml
type dictTab = VideT | NoeudT of dictTab vect;;

let nouveauTableau () = make_vect (n_alphabet + 1) VideT;;

let feuilleT () = NoeudT (nouveauTableau ());;

let estTerminal fils =
  match fils.(0) with
  | VideT -> false
  | NoeudT _ -> true;;
```

**b)** On considère les arbres finis de l'implantation, avec $N+1$ cases par nœud et sans partage de nœuds. Les indices assurent que les arêtes issues d'un même nœud ont des étiquettes distinctes. Dans le trie d'un dictionnaire, chaque feuille termine un mot et provient d'une arête d'indice 0. Réciproquement, toute arête d'indice 0 aboutit à une feuille.

Supposons cette propriété. Dans l'arbre non vide, chaque chemin de la racine vers une feuille porte une suite de lettres de l'alphabet, éventuellement vide, suivie du marqueur terminal. On prend pour dictionnaire l'ensemble des mots ainsi obtenus. Par finitude, tout nœud est sur un tel chemin. Le trie obtenu en partageant les préfixes de ces mots est donc l'arbre initial. Pour `VideT`, la propriété est vacuement vraie et le dictionnaire est vide. **La propriété caractérise la cohérence.**

Le cas limite qui distingue les deux représentations de a) est une racine dont toutes les cases sont vides. Cette racine serait elle-même une feuille sans père. Elle viole donc la propriété de b). En revanche, un nœud préfixe peut au même moment posséder une case 0 et des cases positives occupées.

Par exemple, pour le dictionnaire contenant `a` et `ab`, le tableau associé à `a` a une case 0 occupée et un fils d'indice correspondant à `b`. Les deux fins de mot sont à deux endroits distincts.

### Q4

> [!INDICATION]
> Associer à chaque appel le chemin déjà parcouru. Comparer le rôle de la case 0 à celui des cases d'indice positif.

> [!INDICATION]
> Choisir le sens de représentation du préfixe qui permet d'ajouter une lettre sans parcourir la liste.

#### Solution

On parcourt les fils d'indice positif en maintenant le préfixe en DG. La présence du fils 0 déclenche l'affichage de ce préfixe.

```ocaml
let imprimerDictTab d =
  let rec parcourir prefixe = function
    | VideT -> ()
    | NoeudT fils ->
        (if estTerminal fils then imprimer prefixe);
        for c = 1 to n_alphabet do
          parcourir (c :: prefixe) fils.(c)
        done
  in
  parcourir [] d;;
```

L'invariant du parcours est que `prefixe` code en DG le chemin emprunté jusque-là. Le test terminal est effectué à l'entrée dans le nœud, avant les extensions. En particulier, si le mot vide appartient au dictionnaire, il est affiché sur une ligne vide.

> [!PIEGE]
> Un appel à `lettre 0` écrit un espace. Dans ce parcours, la présence de la case 0 est un test de fin et n'entraîne aucune impression d'espace.

### Q5

> [!INDICATION]
> Suivre le mot dans son ordre naturel. Que faut-il encore vérifier si la liste à lire est vide et que le nœud courant existe ?

#### Solution

Une liste GD donne directement le prochain indice à suivre. Lorsque toutes les lettres ont été consommées, il reste à tester le marqueur terminal.

```ocaml
let rec estDansDictTab u = function
  | VideT -> false
  | NoeudT fils ->
      match u with
      | [] -> estTerminal fils
      | c :: suite -> estDansDictTab suite fils.(c);;
```

Supposons que `ab` appartienne au dictionnaire et que `a` en soit absent. Le premier appel pour le mot `a` trouve bien un fils à la racine. L'appel suivant a une liste vide et doit quand même examiner la case 0. C'est elle qui distingue un mot du dictionnaire d'un simple préfixe.

### Q6

> [!INDICATION]
> Réutiliser le chemin de la Q5. Repérer ce qui doit être créé quand une case est vide.

> [!INDICATION]
> Quand un appel part d'un sous-arbre vide, comment le père récupère-t-il l'adresse du nouveau sous-arbre ?

#### Solution

On crée les nœuds manquants sur le chemin demandé et, au besoin, la feuille terminale. Chaque appel rend la racine du sous-arbre modifié pour permettre son rattachement.

```ocaml
let rec ajoutADictTab u d =
  match d with
  | VideT -> ajoutADictTab u (NoeudT (nouveauTableau ()))
  | NoeudT fils ->
      (match u with
       | [] ->
           if not (estTerminal fils) then fils.(0) <- feuilleT ()
       | c :: suite ->
           let enfant = ajoutADictTab suite fils.(c) in
           fils.(c) <- enfant);
      d;;
```

Les autres branches restent intactes. L'insertion d'un mot déjà présent conserve ses nœuds.

L'appel sur un nœud nouvellement créé traite la même liste. Il installe ensuite une feuille terminale si le suffixe est vide, ou crée le chemin restant. À l'issue de l'appel, ce nœud possède au moins un fils. Quand on insère le mot vide à partir de `VideT`, on obtient deux nœuds, la racine et sa feuille terminale.

> [!METHODE]
> Conserver la valeur rendue par l'insertion. Une case contenant `VideT` devient occupée seulement si la racine nouvellement produite est affectée à cette case. Au niveau extérieur, la même règle vaut pour la racine du dictionnaire.

## Partie III — Dictionnaire binaire

**Rappel de cours.** Dans le codage « premier fils, frère suivant », une chaîne de liens droits donne tous les enfants d'un même nœud du trie. Prendre un lien gauche ouvre la chaîne des enfants du frère choisi. Pour les recherches de cette partie, le rang d'une étiquette dans sa chaîne est quelconque.

### Q7

> [!INDICATION]
> Chercher quelles informations posséderaient les trois champs de la racine si on la gardait dans le codage binaire.

#### Solution

La racine du trie n'a pas d'arête entrante, donc pas d'étiquette. Elle n'a pas non plus de frère. Son premier enfant fournit à lui seul l'accès à toute la forêt des enfants, reliés par les liens droits. On prend donc cette forêt comme représentation binaire du dictionnaire.

```ocaml
type dictBin = VideB | NoeudB of dictBin * int * dictBin;;
```

**Le dictionnaire vide est `VideB`. Le dictionnaire réduit au mot vide est `NoeudB (VideB, 0, VideB)`.** En général, un nœud d'étiquette 0 peut avoir un frère droit. Son fils gauche est vide.

Pour reconstruire la racine logique, on peut repartir de la chaîne binaire initiale et faire de chacun de ses frères un enfant d'une racine sans étiquette. L'information de la racine est donc implicite. La chaîne initiale peut commencer par 0, par exemple si le dictionnaire contient le mot vide et que ce terminal a été rangé en premier.

### Q8

> [!INDICATION]
> Comparer le préfixe associé aux deux appels récursifs, du côté des enfants et du côté des frères.

> [!INDICATION]
> Que fait un appel sur un marqueur terminal s'il reste des frères à visiter ?

#### Solution

Le fils gauche prolonge le préfixe avec l'étiquette du nœud visité, tandis que le fils droit conserve le préfixe. Un nœud d'étiquette 0 déclenche l'affichage.

```ocaml
let imprimerDictBin d =
  let rec parcourir prefixe = function
    | VideB -> ()
    | NoeudB (gauche, c, droite) ->
        (if c = 0 then imprimer prefixe
         else parcourir (c :: prefixe) gauche);
        parcourir prefixe droite
  in
  parcourir [] d;;
```

Si un terminal est suivi à droite d'un nœud de lettre `b`, les deux nœuds partent du même préfixe. Le premier fait afficher ce préfixe. Le second ouvre les chemins des mots qui prolongent ce préfixe d'abord par `b`. Le parcours respecte l'ordre des frères fourni par la structure, qui peut différer de l'ordre alphabétique.

### Q9

> [!INDICATION]
> Raisonner comme pour la recherche d'une valeur dans une liste non triée. Identifier la chaîne qui joue le rôle de cette liste.

> [!INDICATION]
> À quel moment avance-t-on dans le mot ? Quelle étiquette cherche-t-on ensuite quand le mot est épuisé ?

#### Solution

On balaie les frères jusqu'à l'étiquette voulue, y compris sur le dernier niveau où l'on cherche 0.

```ocaml
let rec estDansDictBin u = function
  | VideB -> false
  | NoeudB (gauche, c, droite) ->
      match u with
      | [] ->
          if c = 0 then true else estDansDictBin [] droite
      | lettre_voulue :: suite ->
          if c = lettre_voulue then estDansDictBin suite gauche
          else estDansDictBin u droite;;
```

Le balayage d'une chaîne non triée s'arrête quand on trouve l'étiquette recherchée ou quand la chaîne est épuisée.

> [!PIEGE]
> Une étiquette supérieure à l'indice recherché ne permet pas d'arrêter la recherche. Le prochain frère peut avoir n'importe quel indice encore absent de la partie de chaîne parcourue. Si l'étiquette recherchée est trouvée, ses éventuels frères portent des étiquettes différentes et la recherche peut alors se concentrer sur ses enfants.

### Q10

> [!INDICATION]
> Reprendre les mêmes déplacements que pour l'appartenance, puis décider quoi faire quand il n'y a plus de frères.

> [!INDICATION]
> Écrire séparément le constructeur du chemin d'un suffixe qui ne partage aucun sommet avec le dictionnaire courant.

#### Solution

On suit le même chemin qu'en Q9. À la fin d'une chaîne de frères sans correspondance, on ajoute la branche du suffixe manquant.

```ocaml
let rec chaineBin = function
  | [] -> NoeudB (VideB, 0, VideB)
  | c :: suite -> NoeudB (chaineBin suite, c, VideB);;

let rec ajoutADictBin u d =
  match d with
  | VideB -> chaineBin u
  | NoeudB (gauche, c, droite) ->
      match u with
      | [] ->
          if c = 0 then d
          else NoeudB (gauche, c, ajoutADictBin [] droite)
      | lettre_voulue :: suite ->
          if c = lettre_voulue then
            NoeudB (ajoutADictBin suite gauche, c, droite)
          else
            NoeudB (gauche, c, ajoutADictBin u droite);;
```

L'insertion n'ajoute aucun doublon à une chaîne de frères. Le résultat partage les sous-arbres inchangés et contient exactement les anciens mots et le mot ajouté.

À une lettre reconnue, la reconstruction change le champ gauche et réutilise le champ droit. À une lettre différente, elle change le champ droit et réutilise le gauche. Quand on rencontre le marqueur 0 recherché, la chaîne existante suffit. Ajouter un mot plus court qu'un mot déjà présent consiste à ajouter un marqueur au niveau du dernier préfixe, en préservant les prolongements déjà enregistrés.

## Partie IV — Comparaison des coûts ; conversion de représentations

**Rappel de cours.** Séparer le coût d'une opération élémentaire et le nombre de fois où elle est effectuée. Consulter une case est constant. Créer un tableau initialisé coûte un temps proportionnel à sa taille. Pour compter les sommets, distinguer les préfixes partagés des feuilles terminales.

### Q11

> [!INDICATION]
> Mettre en correspondance les nœuds ordinaires et les préfixes distincts. Comparer ensuite ces préfixes aux mots eux-mêmes et aux occurrences de préfixes parmi les mots.

> [!INDICATION]
> Pour faire intervenir le cardinal de l'alphabet, isoler les préfixes de longueur 1. Pour l'insertion, compter combien de tableaux neufs il faut initialiser.

#### Solution

**a)** Posons $M=n^5$. Pour un dictionnaire non vide, $S$ compte la racine, les sommets des préfixes non vides et les $M$ feuilles terminales. Si $P$ est le nombre de préfixes distincts, préfixe vide compris, on a

$$S=P+M$$

Chaque mot est lui-même un préfixe distinct. Un mot de longueur maximale fournit au moins $1+\lceil n\rceil$ préfixes. On en déduit

$$\boxed{n^5+\max\bigl(n^5,1+\lceil n\rceil\bigr)\le S}$$

Les mots ont au total $nM$ occurrences de préfixes non vides. Parmi elles, au moins $M-1$ sont de longueur 1, puisqu'un seul mot peut être vide. Il existe au plus $N$ préfixes distincts de longueur 1. En retranchant les répétitions forcées, puis en ajoutant la racine et les feuilles, on obtient

$$\boxed{S\le 1+n^5+n^6-\max(0,n^5-1-N)}$$

La représentation tabulée utilise $S$ tableaux, soit $(N+1)S$ cases. La représentation binaire utilise $S-1$ nœuds de trois champs chacun, car la racine a été supprimée. **La mémoire est en $\Theta((N+1)S)$ en tabulé et en $\Theta(S)$ en binaire.** Les deux coûts sont linéaires en $S$ à alphabet fixé. Pour le dictionnaire vide, chaque représentation se réduit à son constructeur vide.

**b)** Soit $A$ le nombre de tableaux créés lors de l'insertion tabulée, feuille terminale comprise. Avec les algorithmes précédents, les coûts sont les suivants.

| Opération | Tabulé | Binaire à frères non triés |
|---|---|---|
| Appartenance | $\Theta(\ell+1)$ au pire | $O((N+1)(\ell+1))$ au pire |
| Insertion | $\Theta(\ell+1+(N+1)A)$ | $O((N+1)(\ell+1))$ au pire |

L'accès tabulé est direct. Comme $A$ est au plus $\ell+2$, le pire cas de l'insertion tabulée est en $\Theta((N+1)(\ell+1))$. Pour un mot non vide dont la première lettre est absente à la racine, on crée $\ell+1$ tableaux, feuille comprise. En binaire, à chacun des $\ell+1$ niveaux possibles, on inspecte au plus $N+1$ frères. L'insertion reconstruit les nœuds inspectés et, si nécessaire, construit le suffixe manquant en temps linéaire en sa longueur.

Pour visualiser la borne mémoire, considérer un trie dont beaucoup de sommets ont un enfant unique. Son tableau contient alors essentiellement des cases inoccupées, tandis que le codage binaire consacre seulement trois champs à chaque nœud. Dans une chaîne dense, si la bonne étiquette arrive en dernier, on examine toute la chaîne même si la lettre est présente.

La borne d'insertion tabulée distingue un mot déjà présent, pour lequel $A=0$, d'un mot sans préfixe commun avec le dictionnaire au-delà de la racine. Dans le second cas, le coût des nouveaux tableaux peut dominer. En binaire, un suffixe neuf se construit avec un nœud de taille constante par lettre et un terminal.

### Q12

> [!INDICATION]
> Dans un tableau donné, quelle suite d'indices correspond à la chaîne des frères ?

> [!INDICATION]
> Distinguer l'appel qui convertit les descendants d'une case et l'appel qui traite le reste du tableau.

#### Solution

Pour chaque tableau, on construit la chaîne de ses cases occupées. Le contenu de chaque case fournit le fils gauche et les cases occupées suivantes fournissent le fils droit.

```ocaml
let tabVersBin d =
  let rec convertir = function
    | VideT -> VideB
    | NoeudT fils -> freres fils 0
  and freres fils i =
    if i > n_alphabet then VideB
    else
      match fils.(i) with
      | VideT -> freres fils (i + 1)
      | NoeudT _ ->
          let gauche = if i = 0 then VideB else convertir fils.(i) in
          let droite = freres fils (i + 1) in
          NoeudB (gauche, i, droite)
  in
  convertir d;;
```

La chaîne initiale représente les enfants de la racine. À chaque niveau, les mêmes étiquettes et descendants sont présents.

Pour suivre la conversion, prendre un tableau dont seules les cases 0 et 2 sont occupées. Sa chaîne binaire commence par un nœud d'étiquette 0 et continue à droite par un nœud d'étiquette 2. Les descendants du second viennent du tableau de la case 2 et se trouvent sous son lien gauche. L'ordre croissant produit par cet algorithme est un choix de conversion. Les fonctions des Q9–Q10 fonctionnent aussi dans d'autres ordres.

### Q13

> [!INDICATION]
> Construire un seul tableau pour une chaîne de frères et utiliser les étiquettes comme indices.

> [!INDICATION]
> Distinguer la conversion du fils gauche d'un nœud d'étiquette 0 et la valeur que sa case doit recevoir.

#### Solution

Chaque chaîne de frères non vide fournit un tableau. Un frère d'étiquette 0 donne une feuille tabulée. Pour toute autre étiquette, la case contient la conversion du fils gauche.

```ocaml
let binVersTab d =
  let rec convertir foret =
    match foret with
    | VideB -> VideT
    | NoeudB _ ->
        let fils = nouveauTableau () in
        remplir fils foret;
        NoeudT fils
  and remplir fils = function
    | VideB -> ()
    | NoeudB (gauche, i, droite) ->
        let enfant = if i = 0 then feuilleT () else convertir gauche in
        fils.(i) <- enfant;
        remplir fils droite
  in
  convertir d;;
```

Les étiquettes distinctes des frères assurent que chaque case est remplie au plus une fois. Les mots reconnus sont donc conservés par la conversion.

> [!METHODE]
> Raisonner par chaîne de frères complète. Pendant le remplissage, seules les cases des frères déjà traités ont été remplies. Pour une étiquette positive, on applique le même raisonnement à la chaîne de ses enfants. Le terminal requiert une construction directe, car son lien gauche vide ne représente aucun enfant.

Un aller-retour qui commence par un dictionnaire binaire peut réordonner ses frères. Les cases du tableau conservent leurs étiquettes et le dictionnaire reconnu reste identique.

## Partie V — Le mot le plus long

**Rappel de cours.** Un tableau d'effectifs décrit un multiensemble sur un alphabet indexé. Dans un parcours avec retour arrière, la décision prise avant un appel récursif doit être annulée au retour. Les différents sous-arbres partent alors du même état de leur père.

### Q14

> [!INDICATION]
> Si une lettre est disponible plusieurs fois, faut-il distinguer ses exemplaires pendant le parcours du trie ?

> [!INDICATION]
> Décrire le stock à l'entrée et à la sortie d'un appel sur un préfixe. Inclure dans le coût les caractères effectivement affichés.

#### Solution

On choisit le trie tabulé. Un tableau de compteurs représente les lettres encore disponibles. Avant une descente, on retire une occurrence de la lettre choisie. Le retour restaure le compteur. On émet le préfixe courant à chaque marqueur terminal rencontré.

```ocaml
let compterLettres u =
  let disponibles = make_vect (n_alphabet + 1) 0 in
  let rec compter longueur = function
    | [] -> longueur
    | c :: suite ->
        disponibles.(c) <- disponibles.(c) + 1;
        compter (longueur + 1) suite
  in
  let longueur = compter 0 u in
  (disponibles, longueur);;

let pourChaqueLettre fils disponibles traiter =
  for c = 1 to n_alphabet do
    let suivant = fils.(c) in
    match suivant with
    | VideT -> ()
    | NoeudT _ ->
        if disponibles.(c) > 0 then begin
          disponibles.(c) <- disponibles.(c) - 1;
          traiter c suivant;
          disponibles.(c) <- disponibles.(c) + 1
        end
  done;;

let parcourirMotsDans d u emettre =
  let (disponibles, longueur) = compterLettres u in
  let rec parcourir prefixe reste = function
    | VideT -> ()
    | NoeudT fils ->
        (if estTerminal fils then emettre prefixe);
        if reste > 0 then
          pourChaqueLettre fils disponibles
            (fun c suivant -> parcourir (c :: prefixe) (reste - 1) suivant)
  in
  parcourir [] longueur d;;

let imprimerMotsDans d u = parcourirMotsDans d u imprimer;;

let listerMotsDans d u =
  let mots = ref [] in
  parcourirMotsDans d u
    (fun prefixe -> mots := inverseDe prefixe :: !mots);
  inverseDe (!mots);;
```

`imprimerMotsDans` suit les signatures d'affichage du sujet. `listerMotsDans` fournit la liste de mots GD pour la lecture littérale de la demande. Un mot est obtenu si et seulement si son chemin jusqu'au terminal respecte les compteurs. Chaque chemin est exploré une seule fois. Si la racine a un terminal, le mot vide est émis. Pour isoler les mots les plus longs, on conserve la longueur maximale rencontrée et tous les mots qui l'atteignent.

Soient $m$ le nombre de lettres fournies, $P$ le nombre de sommets ordinaires visités et $L$ le nombre de caractères imprimés, fins de ligne comprises. Le temps $T$ vérifie

$$\boxed{T\in O\bigl(N+m+(N+1)P+L\bigr)}$$

Si $S$ désigne le nombre de sommets du trie fourni, on a $P\le S$. En distinguant provisoirement les exemplaires d'une même lettre, on obtient aussi la borne

$$P\le \sum_{k=0}^{m}\frac{m!}{(m-k)!}$$

L'espace auxiliaire de l'affichage est en $O(N+m)$.

Un stock contenant deux `a` et un `b` autorise par exemple le préfixe `aa`. Après sa visite, les deux occurrences de `a` sont de nouveau disponibles pour les autres chemins de la racine. La boucle considère une étiquette une seule fois à chacun des nœuds. Deux occurrences interchangeables d'une lettre n'engendrent donc pas deux parcours identiques.

Même après avoir épuisé le stock à un nœud, il faut tester la présence du terminal. Pour la borne en nombre de préfixes, à profondeur $k$, on peut sélectionner successivement $k$ exemplaires parmi les $m$ initiaux. Ce comptage majore le nombre de chemins car il distingue même les exemplaires de même indice. Il permet de rendre la borne indépendante de la taille du dictionnaire.

## Partie VI — Anagrammes

**Rappel de cours.** Une énumération se justifie dans les deux sens. Chaque résultat affiché doit satisfaire les contraintes et chaque résultat attendu doit correspondre à un chemin de décisions. Pour borner le temps, compter aussi les chemins qui s'arrêtent avant de produire une réponse.

### Q15

> [!INDICATION]
> À un préfixe qui est un mot, distinguer les deux décisions possibles sur la frontière du mot courant.

> [!INDICATION]
> Pour prouver la terminaison, chercher ce que chaque retour à la racine oblige à faire avant le retour suivant.

> [!INDICATION]
> Borner les états en décrivant, parmi les lettres déjà tirées, l'ordre choisi et les emplacements possibles des séparateurs.

#### Solution

On énumère les suites ordonnées de mots **non vides**. En autorisant des facteurs vides, toute décomposition pourrait engendrer une infinité de suites lorsque le dictionnaire contient le mot vide. Pour une entrée vide, on affiche la décomposition vide sur une ligne.

Le parcours maintient les compteurs du chevalet et la phrase en ordre inverse, codes d'espacement compris. À une fin de mot non vide, on affiche la phrase si le stock est épuisé. Sinon, on essaie un nouveau mot à la racine. Le parcours essaie aussi de prolonger le mot courant quand il reste des lettres.

```ocaml
let imprimerAnagrammes d u =
  let (disponibles, longueur) = compterLettres u in
  let rec chercher phrase reste mot_commence = function
    | VideT -> ()
    | NoeudT fils ->
        (match (mot_commence, estTerminal fils) with
         | (true, true) ->
             if reste = 0 then begin
               ecrireDG phrase;
               lettre (-1)
             end else
               chercher (0 :: phrase) reste false d
         | _ -> ());
        if reste > 0 then
          pourChaqueLettre fils disponibles
            (fun c suivant -> chercher (c :: phrase) (reste - 1) true suivant)
  in
  if longueur = 0 then lettre (-1)
  else chercher [] longueur false d;;
```

Chaque choix de lettre consomme une occurrence. Chaque retour à la racine clôt un mot du dictionnaire déjà commencé. La succession de ces choix engendre toutes les suites admissibles, chacune une seule fois. Chaque séparateur affiché se trouve entre deux mots.

Soient $E$ le nombre d'états visités et $L$ la longueur totale de l'affichage. Le temps $T$ vérifie

$$\boxed{T\in O\bigl(N+m+(N+1)E+L\bigr)}$$

Un état est déterminé par l'ordre de ses $k$ lettres consommées et par la présence ou l'absence d'une coupure après chacune. En distinguant les exemplaires de lettres, on borne le nombre d'états par

$$E\le \sum_{k=0}^{m}2^k\frac{m!}{(m-k)!}$$

Cette somme est au plus $2^{m+1}m!$. Pour $R$ réponses et $m>0$, on a $L\le 2mR$. L'espace auxiliaire est en $O(N+m)$ puisque chaque appel sur une branche consomme une lettre ou clôt un mot non vide.

Avec le dictionnaire constitué de `a` et de `aa` et le chevalet `aa`, le premier `a` conduit à un préfixe terminal. La branche qui coupe à cet endroit affiche `a a`. Au retour, la branche d'extension affiche `aa`. Chacune utilise exactement les deux lettres. Le compteur de `a` est restauré entre les branches. Un terminal à la racine resterait sans effet, puisque `mot_commence` y est faux.

Pour retrouver le chemin d'une phrase donnée, suivre ses lettres dans l'ordre et choisir le retour à la racine précisément aux frontières entre ses mots. Ceci donne un chemin unique. Chaque redémarrage exige qu'au moins une lettre ait été consommée depuis le précédent. Ainsi, une branche a au plus $m$ choix de lettre et au plus $m-1$ redémarrages pour une entrée non vide.

Dans la somme qui borne $E$, le terme pour $k$ contient un facteur pour l'ordre et un facteur pour les coupures. En posant $j=m-k$, on peut en extraire $2^m m!$. Il reste une somme de termes $2^{-j}/j!$, majorée par la somme géométrique de raison $1/2$. L'ordre des mots fait partie de la réponse. Lorsque les lettres sont toutes distinctes et que tous leurs mots non vides sont admis, les $m!$ permutations se combinent avec les $2^{m-1}$ choix de coupures entre lettres. L'explosion du nombre de résultats peut donc être imposée par la seule sortie.

## Bilan

L'accès direct du trie tabulé accélère le test d'appartenance au prix d'un tableau par sommet. Le codage binaire économise ces tableaux et remplace l'indexation par le balayage des frères. La recherche au chevalet et les anagrammes parcourent les préfixes compatibles avec les multiplicités des lettres. Dans les anagrammes, chaque fin de mot ouvre aussi le choix d'un redémarrage à la racine.

**À revoir.** Les listes et la récursion terminale en Q1–Q2, le codage d'un arbre par premier enfant et frère suivant en Q7–Q10, et la différence entre lecture d'une case et allocation d'un tableau en Q11.

**À réutiliser.** Pour toute recherche par préfixe, commencer par identifier ce que représente l'appel récursif. Pour une recherche avec ressources limitées, préciser l'état avant l'appel, ce que l'on consomme et ce qu'il faut rétablir au retour. Pour une énumération, exprimer le coût en fonction des états explorés et du volume des réponses. Les Q13 à Q15 permettent de travailler ces trois réflexes.
