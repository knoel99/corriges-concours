# X MP — Informatique (option) 2006 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Dictionnaires » dure quatre heures et se déroule sans calculatrice. Elle comporte quinze questions en six parties. Les mots sont d'abord représentés par des listes, puis les dictionnaires par des tries tabulés et binaires. Après leur comparaison et leur conversion, ces structures servent à énumérer les mots d'un chevalet et les anagrammes en plusieurs mots.

**Langage choisi — Caml Light.** La constante `n_alphabet` désigne $N$, le cardinal de l'alphabet, et `lettre` est la primitive d'affichage de l'énoncé. Dans les dictionnaires, l'indice 0 code le marqueur terminal écrit `$` dans le sujet.

## Partie I — Mots

### Q1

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

### Q2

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

## Partie II — Dictionnaires

### Q3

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

### Q4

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

### Q5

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

### Q6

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

## Partie III — Dictionnaire binaire

### Q7

#### Solution

La racine du trie n'a pas d'arête entrante, donc pas d'étiquette. Elle n'a pas non plus de frère. Son premier enfant fournit à lui seul l'accès à toute la forêt des enfants, reliés par les liens droits. On prend donc cette forêt comme représentation binaire du dictionnaire.

```ocaml
type dictBin = VideB | NoeudB of dictBin * int * dictBin;;
```

**Le dictionnaire vide est `VideB`. Le dictionnaire réduit au mot vide est `NoeudB (VideB, 0, VideB)`.** En général, un nœud d'étiquette 0 peut avoir un frère droit. Son fils gauche est vide.

### Q8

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

### Q9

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

### Q10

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

## Partie IV — Comparaison des coûts ; conversion de représentations

### Q11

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

### Q12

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

### Q13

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

## Partie V — Le mot le plus long

### Q14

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

## Partie VI — Anagrammes

### Q15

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

## Bilan

L'accès direct du trie tabulé accélère le test d'appartenance au prix d'un tableau par sommet. Le codage binaire économise ces tableaux et remplace l'indexation par le balayage des frères. La recherche au chevalet et les anagrammes parcourent les préfixes compatibles avec les multiplicités des lettres. Dans les anagrammes, chaque fin de mot ouvre aussi le choix d'un redémarrage à la racine.
