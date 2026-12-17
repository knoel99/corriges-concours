# Mines-Ponts MP — Informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment détecter un motif sans reprendre la comparaison depuis son début à chaque position du texte ? Les quatre parties construisent la réponse : la partie I mesure le coût des comparaisons répétées ; la partie II étudie un automate qui sait où reprendre ; la partie III calcule ces reprises à partir des lettres du motif ; la partie IV partage le travail entre plusieurs motifs.

**Repères pour les 3 heures.** Les Q1 à Q6 mobilisent surtout les listes et les indices. La partie II en est indépendante : Q7 à Q10 et Q12–Q13 restent accessibles même si l'analyse du pire cas de Q6 a posé problème. Réserver du temps à Q16 et Q18 : la première explique *quels* replis essayer, la seconde explique *combien* on en essaie au total. Une répartition possible est de consacrer 25 minutes à la partie I, 40 à la partie II, 65 à la partie III, 40 à la partie IV et 10 à la relecture.

**Conventions.** Les mots sont des listes de codes entiers, les codes commencent à 0, mais la première lettre du texte est à la position 1. Les programmes sont en Caml (syntaxe OCaml) ; `lambda` est donnée. La figure de $A_1$ est doublée d'une table exploitable. Ce n'est pas le cas de celle de $A_2$ : en Q21, on distinguera les chemins lisibles des informations graphiques perdues.

## Partie I — Recherche naïve d'un motif

Une occurrence donne la **fin** d'une fenêtre de $k$ lettres. Pour écrire le programme, il sera plus commode de déplacer le **début** de cette fenêtre, autrement dit de passer d'une liste à sa queue.

### Q1
> [!INDICATION]
> Dessiner deux fenêtres de même longueur, la seconde décalée d'une seule case. Quelles contraintes cela impose-t-il aux lettres de la zone commune ?

> [!INDICATION]
> Essayer un motif construit avec une seule lettre et vérifier l'inégalité sur les indices, pas seulement sur le dessin.

#### Solution

Dans `aaaa`, le motif `aaa` occupe les positions 1 à 3 puis 2 à 4. Les fins sont donc 3 et 4, et le début de la deuxième fenêtre est 2. On a bien $3<4$ et $3>2$. **Deux occurrences peuvent se chevaucher**, même sur plus d'une lettre.

> [!METHODE]
> Pour construire des exemples où de nombreuses comparaisons de lettres doivent réussir simultanément, essayer d'abord un mot constant. Toute contrainte d'égalité entre deux de ses lettres est satisfaite.

### Q2
> [!INDICATION]
> Compter d'abord les positions de fin admissibles, sans tenir compte des lettres. Chercher ensuite si toutes ces positions peuvent servir dans un même texte.

#### Solution

À la fin d'une occurrence, on doit avoir déjà lu $k$ lettres. La première fin admissible est donc $k$, et la dernière est $n$. Cet intervalle d'entiers, bornes comprises, contient $n-k+1$ positions.

Il reste à établir que le maximum n'est pas plus petit que ce décompte. Choisissons une lettre $a$, ce qui est possible puisque l'alphabet est non vide. Dans $a^n$, les $k$ dernières lettres de chaque préfixe de longueur au moins $k$ forment $a^k$. Toutes les fins admissibles sont donc obtenues avec **le même motif et le même texte** :

$$\boxed{N_{\max}=n-k+1}$$

> [!PIEGE]
> Diviser $n$ par $k$ reviendrait à interdire les chevauchements. Rien dans la définition d'une occurrence n'impose de réserver ses lettres à un seul exemplaire du motif.

### Q3
> [!INDICATION]
> Utiliser les deux constructeurs d'une liste. Quelle quantité peut-on transmettre à l'appel récursif pour ne plus avoir d'addition à faire à son retour ?

#### Solution

On garde dans `n` le nombre de maillons déjà retirés. Le type de leurs éléments n'intervient jamais, d'où le type polymorphe demandé.

```ocaml
let longueur l =
  let rec compte n = function
    | [] -> n
    | _ :: suite -> compte (n + 1) suite
  in
  compte 0 l
```

Le nombre de maillons restant à visiter diminue de 1 par appel. Il y a $n$ passages dans le cas non vide, puis un passage dans le cas vide : le temps est **$\Theta(n+1)$**, donc linéaire. L'appel à `compte` étant terminal, sa pile a une taille constante.

### Q4
> [!INDICATION]
> Les deux listes n'ont pas des rôles symétriques. Se demander laquelle peut être épuisée sans que le test échoue.

#### Solution

Un motif épuisé a été entièrement vérifié : on répond vrai, même s'il reste du texte. Si seul le texte est épuisé, il manquait des lettres. Sinon, on doit vérifier l'égalité des têtes et poursuivre sur les queues.

```ocaml
let rec prefixe (s : int list) t =
  match s, t with
  | [], _ -> true
  | _ :: _, [] -> false
  | a :: xs, b :: ys -> a = b && prefixe xs ys
```

Le `&&` évite l'appel récursif en cas de différence. Le meilleur cas est constant. Dans le pire cas, on lit toute la liste la plus courte ; on l'observe, par exemple, sur deux listes ne contenant que des zéros. Le coût est **$\Theta(1+\min(k,n))$** dans le pire cas.

> [!PIEGE]
> Même si les mots d'entrée sont non vides, une queue passée à l'appel récursif peut être vide. En particulier, `prefixe [] []` doit valoir `true`.

### Q5
> [!INDICATION]
> Chaque queue successive de `t` est un point de départ possible. Il n'est pas nécessaire de construire la sous-liste des $k$ lettres à comparer.

> [!INDICATION]
> Associer à la première queue examinée, qui est `t` tout entier, la fin qu'aurait une occurrence commençant en position 1. Faire évoluer ce nombre en même temps que la queue.

#### Solution

Si le suffixe examiné commence en $d$, une réussite de `prefixe` signifie que la position à rendre est $d+k-1$. Au départ, cette valeur est $k$ ; après suppression d'une tête du texte, elle augmente de 1. On n'a donc besoin que d'un seul calcul de longueur.

```ocaml
let recherche_naive s t =
  let rec cherche fin reste =
    match reste with
    | [] -> []
    | _ :: suite ->
        if prefixe s reste then fin :: cherche (fin + 1) suite
        else cherche (fin + 1) suite
  in
  cherche (longueur s) t
```

Dans l'exemple `aaa` et `aaaa`, les deux premières réussites insèrent respectivement 3 et 4. Les deux derniers suffixes sont trop courts, ce que `prefixe` détecte sans test de longueur séparé. L'insertion par `::` devant les réponses aux départs suivants donne une liste croissante.

> [!PIEGE]
> Même en cas de succès, on décale le départ **d'une seule lettre**. Décaler de la longueur du motif perdrait la seconde occurrence de cet exemple. La mention `string` dans la signature de Q5 ne change pas la représentation imposée : on utilise `int list`.

### Q6
> [!INDICATION]
> Distinguer le coût payé une fois, avant la recherche, de celui payé pour chaque suffixe du texte.

> [!INDICATION]
> Pour vérifier la précision de la borne, trouver deux mots qui font durer chaque test de préfixe aussi longtemps que la longueur du suffixe le permet.

#### Solution

Le calcul initial de `longueur s` coûte $\Theta(k)$. Sur un suffixe du texte de longueur $\ell$, le test fait au plus $\min(k,\ell)$ comparaisons ; le reste du traitement coûte un temps constant par suffixe. Comme les mots sont non vides, une borne du pire cas est donc donnée, à facteur constant près, par :

$$k+\sum_{\ell=1}^n\min(k,\ell).$$

Cette expression donne aussi une borne inférieure pour le pire cas : sur $a^k$ et $a^n$, le test ne s'arrête jamais à cause d'une différence. Il lit exactement la longueur de la plus courte des deux listes qu'il compare.

- Si $k\le n$, les termes de la somme croissent de 1 à $k$, puis valent tous $k$. La somme vaut $nk-k(k-1)/2$, comprise entre $nk/2$ et $nk$.
- Si $k>n$, la somme vaut $n(n+1)/2$. Le programme a aussi payé la lecture initiale des $k$ lettres du motif.

Le résultat usuel est **$\Theta(nk)$ pour $k\le n$**, et le résultat uniforme pour ce code est $\Theta(k+n\min(k,n))$.

> [!METHODE]
> Une majoration du nombre d'appels, multipliée par le pire coût d'un appel, donne une borne supérieure. Pour annoncer un pire cas *atteint en ordre de grandeur*, vérifier que ces appels peuvent être coûteux sur une seule et même entrée.

## Partie II — Automates finis déterministes à repli

Une transition consomme une lettre ; un repli change d'état **sans consommer** la lettre en attente. L'idée de cette partie est de remplacer à l'avance chaque recherche de transition par un accès unique à une table.

### Q7
> [!INDICATION]
> Chercher une quantité entière qui diminue strictement à chaque repli, sauf dans un état où la recherche d'une transition réussit à coup sûr.

#### Solution

Tant que $q$ est non nul, $\rho(q)<q$. En partant de l'état de numéro $q$, il ne peut donc pas y avoir plus de $q$ diminutions avant d'atteindre 0. La transition sur toute lettre $\alpha$ étant définie en 0, un exposant convenable existe. Comme $\rho(0)=0$, tout exposant assez grand convient aussi ; par exemple, $q+1$ convient si la seule question est l'existence d'un exposant strictement positif.

Pour **lire** le mot, on minimise sur les exposants $j\ge 0$. Ce point se contrôle sur la marche de `ababa` donnée dans le sujet : après le premier `a`, la transition sur `b` est disponible en 1 et on la prend depuis 1. Imposer un repli préalable changerait le résultat.

### Q8
> [!INDICATION]
> Ne modifier que les cases vides de la table de $A_1$. Pour remplir une case, garder la même colonne et suivre les replis jusqu'à une case renseignée.

#### Solution

Par exemple, pour lire `b` en 3, on se replie en 1, d'où `b` mène à 2. Pour lire `a` en 3, le passage en 1 ne suffit pas : on se replie ensuite en 0, d'où `a` mène à 1. En appliquant cette lecture aux cases manquantes, on obtient :

| État | $a$ | $b$ |
|---|---:|---:|
| 0 | 1 | 0 |
| 1 | 1 | 2 |
| 2 | 3 | 0 |
| 3 | 1 | 2 |

On conserve 0 comme état initial et **3 comme seul état final**. Cette table étant complète, les valeurs du tableau de repli de $A_1$ peuvent rester inchangées sans influer sur aucune lecture.

### Q9
> [!INDICATION]
> Étiqueter chaque état par ce que l'on sait des dernières lettres lues. Vérifier en particulier si l'on reste nécessairement dans l'état final après y être entré.

#### Solution

Les états 0 à 3 mémorisent respectivement le plus long suffixe déjà lu parmi $\varepsilon$, `a`, `ab`, `aba`. Ainsi, en 2, lire `a` achève `aba` et mène en 3, tandis que lire `b` ne laisse subsister aucun suffixe non vide de cette liste. Les autres lignes de Q8 se lisent de la même façon.

Seul 3 est final : **le mot doit se terminer par `aba`**. Par exemple, `ababa` est accepté, mais `abab` ne l'est pas, bien que `aba` y apparaisse.

### Q10
> [!INDICATION]
> Repérer tous les objets modifiables. Après une simple copie du tableau extérieur des transitions, que se passerait-il si l'on changeait le contenu d'une ligne ?

#### Solution

On peut utiliser directement `Array.copy` pour les tableaux de booléens et d'entiers. Pour la table des transitions, il faut fabriquer un tableau extérieur **et** y placer des copies des lignes. Voici le type de l'énoncé avec `vect` écrit comme un synonyme de `array` :

```ocaml
type 'a vect = 'a array

type afdr = {
  final : bool vect;
  transition : int vect vect;
  repli : int vect
}

let copie_vect = Array.copy

let copie_afdr a =
  { final = copie_vect a.final;
    transition = Array.map copie_vect a.transition;
    repli = copie_vect a.repli }
```

`Array.map` construit un tableau dont la ligne d'indice `q` est le résultat de `copie_vect a.transition.(q)`. Les derniers éléments atteints par les copies sont des entiers ou des booléens ; il n'y a plus de sous-structure modifiable à copier.

> [!METHODE]
> Un test de copie profonde consiste à envisager la modification `b.transition.(1).(0) <- ...` sur la copie. Si l'entrée change, la copie d'une des dimensions a été oubliée.

### Q11
> [!INDICATION]
> Deux cases vides de lignes différentes peuvent demander en fin de compte le même calcul. Chercher un ordre de remplissage qui évite de parcourir plusieurs fois la même chaîne de replis.

> [!INDICATION]
> Comparer le numéro de la ligne à compléter au numéro de la ligne consultée après le premier repli.

#### Solution

Notons $D(q,c)$ la destination effective après consommation du symbole de code $c$. Si la transition directe existe, elle donne $D(q,c)$. Sinon, la lettre n'est pas consommée par le repli ; la réponse est donc $D(\rho(q),c)$. On connaît déjà cette seconde valeur lorsqu'on traite les lignes dans l'ordre des numéros croissants.

```ocaml
let enleve_repli a =
  let b = copie_afdr a in
  let d = b.transition in
  for q = 1 to Array.length b.final - 1 do
    for c = 0 to lambda - 1 do
      if d.(q).(c) = -1 then
        d.(q).(c) <- d.(b.repli.(q)).(c)
    done
  done;
  b
```

**Invariant.** Avant de traiter $q$, toutes les lignes de numéro inférieur donnent les destinations effectives. C'est vrai pour la ligne 0 par définition de l'AFDR. Pour une case vide de $q$, l'affectation lit une ligne couverte par l'invariant ; pour une case déjà renseignée, il n'y a rien à changer. L'invariant s'étend donc à $q$. À la fin, chaque lettre mène au même état qu'auparavant, ce qui assure l'égalité des langages pour les mêmes états finals.

La copie coûte $\Theta(k\lambda)$ et la double boucle visite $(k-1)\lambda$ cases à coût constant. Le coût total est **$\Theta(k\lambda)$**.

> [!PIEGE]
> Il faut lire la case de repli dans la **copie en cours de complétion**. Dans la table d'entrée, cette case peut encore contenir `-1`.

### Q12
> [!INDICATION]
> Le calcul sur le préfixe suivant doit-il repartir de l'état initial ? Identifier l'information suffisante pour le poursuivre en un seul pas.

#### Solution

On conserve l'état courant, initialement 0. On parcourt les lettres du mot avec un compteur des lettres lues. Pour chaque nouvelle lettre, on incrémente le compteur et on avance dans l'automate par sa transition. Si l'état que l'on **vient d'atteindre** est final, on met le compteur en tête d'une liste initialement vide. À la fin du mot, on renverse cette liste.

Après le traitement de $i$ lettres, l'état est, par construction, celui atteint sur le préfixe de longueur $i$. On enregistre donc toutes les longueurs voulues et seulement elles. La première longueur testée est 1, même si 0 est un état final. Les indices sont rencontrés dans l'ordre croissant, stockés dans l'ordre décroissant, puis rendus dans l'ordre croissant. Le coût est **$O(n)$**, renversement inclus.

### Q13
> [!INDICATION]
> Dans l'appel auxiliaire, distinguer l'état *avant* la lecture de la tête et l'indice de cette tête. Mettre à jour la liste des réponses avec l'état *après* la transition.

#### Solution

On choisit `i` égal à l'indice, compté depuis 1, de la prochaine lettre à traiter. `q` est l'état courant et `acc` contient en ordre inverse les indices déjà retenus.

```ocaml
let occurrences a liste =
  let rec lire i q acc = function
    | [] -> List.rev acc
    | c :: suite ->
        let p = a.transition.(q).(c) in
        let acc' = if a.final.(p) then i :: acc else acc in
        lire (i + 1) p acc' suite
  in
  lire 1 0 [] liste
```

Il y a un seul accès à une case de transition et un test de booléen par lettre. Si $r$ positions sont acceptées, le renversement coûte $O(r)$ et $r\le n$. Le coût total est **$\Theta(n)$ pour $n\ge 1$**. Il n'y a pas de terme en $k$ ou en $\lambda$ : on ne recopie ni ne parcourt la table complète à cette question.

> [!METHODE]
> Sur une liste chaînée, accumuler par `::` puis renverser une seule fois permet un temps linéaire. Ajouter chaque indice par la droite en recopiant la liste courante pourrait prendre un temps quadratique.

## Partie III — Automate de Knuth–Morris–Pratt

L'état $i$ correspond maintenant au préfixe $P_i$ de longueur $i$ du motif. Son repli est la longueur du plus long **bord** de $P_i$, c'est-à-dire d'un préfixe propre de $P_i$ qui en soit aussi suffixe. Pour un préfixe non vide, le mot vide est toujours un bord possible.

### Q14
> [!INDICATION]
> Écrire un préfixe par ligne, depuis le mot vide jusqu'au motif entier. Pour chaque préfixe non vide, comparer ses suffixes propres aux préfixes du motif.

#### Solution

Les transitions qui progressent d'un état épellent `ababc`. Seule la racine reçoit par ailleurs des boucles pour les lettres qui ne commencent pas le motif. Voici l'**AFDR**, avant toute complétion :

| État | Préfixe | $a$ | $b$ | $c$ | Repli |
|---|---|---:|---:|---:|---:|
| 0 | $\varepsilon$ | 1 | 0 | 0 | 0 |
| 1 | `a` | — | 2 | — | 0 |
| 2 | `ab` | 3 | — | — | 0 |
| 3 | `aba` | — | 4 | — | 1 |
| 4 | `abab` | — | — | 5 | 2 |
| 5 | `ababc` | — | — | — | 0 |

L'état initial est 0 et **seul 5 est final**. À titre de contrôle, `abab` a pour plus long bord `ab`, de longueur 2. En revanche, aucun préfixe propre non vide de `ababc` ne finit par `c`, d'où le repli nul de 5.

### Q15
> [!INDICATION]
> Distinguer ce que signifie « l'état final a été visité » de ce que signifie « l'état est final à la fin de la lecture ».

#### Solution

Après lecture d'un mot, l'état est la longueur du plus long préfixe du motif qui soit suffixe du mot lu. En effet, lorsque ce préfixe peut être prolongé par la nouvelle lettre, la transition directe effectue ce prolongement ; sinon les replis essaient des suffixes qui sont encore des préfixes du motif, du plus long au plus court.

Être dans l'état $k$ signifie donc que le motif entier est suffixe du mot. Le langage est **$\Sigma^*s$**. C'est en testant l'état final **à chaque position du texte**, et non pas seulement à la dernière, qu'on détectera toutes les occurrences.

### Q16
> [!INDICATION]
> Tester séparément le premier indice de la formule. Comparer la définition d'un préfixe *propre* avec la destination de la première transition du motif.

> [!INDICATION]
> Pour les indices suivants, prendre un bord non vide du nouveau préfixe et lui enlever sa dernière lettre. Où se trouve le mot restant parmi les bords de l'ancien préfixe ?

#### Solution

**Exception nécessaire.** Le seul bord de $P_1$ est le mot vide : $\rho(1)=0$. Or $\rho(0)=0$ et tous les replis successifs de 0 valent 0. Le membre droit de la formule demandée vaut donc $\delta(0,u_1)$, c'est-à-dire 1. On ne peut pas prouver l'assertion pour $i=1$ ; on traite cet indice par initialisation.

Soit désormais $i\ge 2$. Il faut montrer à la fois que les essais successifs n'oublient aucun candidat et que le premier succès donne le meilleur.

**1. Énumération des candidats.** Le plus long bord de $P_{i-1}$ a pour longueur $r=\rho(i-1)$. Si $r>0$, tout bord plus court est aussi un suffixe de $P_r$, car $P_r$ occupe les $r$ dernières places de $P_{i-1}$. Il est également préfixe de $P_r$. Réciproquement, tout bord de $P_r$ est bord de $P_{i-1}$. On peut répéter le raisonnement : partir de $r$ et suivre ses replis jusqu'à 0 énumère **toutes** les longueurs de bords de $P_{i-1}$ par ordre strictement décroissant.

**2. Test de prolongement.** Si $P_{h+1}$ est un bord non vide de $P_i$, enlever sa dernière lettre montre que $P_h$ est bord de $P_{i-1}$ et que $u_{h+1}=u_i$. Le bord est propre, donc $h<i-1$. Réciproquement, ces conditions permettent de prolonger $P_h$ et donnent bien un bord propre de $P_i$.

**3. Lecture de la transition.** En un état candidat $h>0$, le test de prolongement réussit précisément lorsque la transition directe sur $u_i$ est définie, et sa destination est alors $h+1$. En 0, deux issues sont possibles : la lettre commence le motif et on obtient 1 ; sinon aucun bord ne se prolonge et la boucle donne 0. L'ordre des essais garantit la maximalité du résultat. Pour le plus petit exposant convenable $j\ge 0$, la formule corrigée est donc :

$$\boxed{\rho(i)=\delta\bigl(\rho^j(\rho(i-1)),u_i\bigr)\qquad(2\le i\le k)}$$

> [!PIEGE]
> Partir de l'état $i-1$ au lieu de son repli ferait réussir à coup sûr la transition sur $u_i$ : on obtiendrait $i$, longueur du préfixe entier, et non celle d'un bord propre.

### Q17
> [!INDICATION]
> Séparer l'écriture des transitions directes, qui se lisent sur le motif, du calcul des replis, qui utilise les transitions déjà écrites.

> [!INDICATION]
> Repérer les deux replis connus sans boucle de calcul. Si les lettres sont consultées par indice, choisir une représentation de travail donnant un accès constant.

#### Solution

On convertit une fois la liste en tableau `u`. La lettre mathématique $u_i$ se trouve alors en `u.(i - 1)`. Les lignes de `d` sont distinctes ; toutes leurs cases sont initialement absentes. La ligne 0 devient totale, avec une transition particulière sur la première lettre du motif.

```ocaml
let automate_kmp s =
  let u = Array.of_list s in
  let k = Array.length u in
  let d = Array.init (k + 1) (fun _ -> Array.make lambda (-1)) in
  let r = Array.make (k + 1) 0 in
  let f = Array.make (k + 1) false in
  Array.fill d.(0) 0 lambda 0;
  for i = 1 to k do
    d.(i - 1).(u.(i - 1)) <- i
  done;
  for i = 2 to k do
    let c = u.(i - 1) in
    let p = ref r.(i - 1) in
    while d.(!p).(c) = -1 do
      p := r.(!p)
    done;
    r.(i) <- d.(!p).(c)
  done;
  f.(k) <- true;
  { final = f; transition = d; repli = r }
```

Dans la seconde boucle, `p` parcourt les candidats de Q16. On ne consulte que des valeurs de `r` déjà construites. En particulier, pour un motif de longueur 1, la seconde boucle est vide : le repli de l'état final reste bien 0.

> [!PIEGE]
> `Array.make (k + 1) (Array.make lambda (-1))` placerait **la même ligne mutable** dans toutes les cases du tableau extérieur. `Array.init` fait ici une allocation de ligne pour chaque état.

### Q18
> [!INDICATION]
> Évaluer la variation du numéro d'état lors d'un essai infructueux, puis lors de la transition directe qui réussit.

> [!INDICATION]
> Écrire une majoration de $j_i$ comportant une différence entre deux valeurs consécutives de $\rho$. Regarder ce qui subsiste à la sommation.

#### Solution

Pour $i\ge 2$, on part de $\rho(i-1)$. Pendant chacun des $j_i$ échecs, l'état courant n'est pas 0 : la ligne 0 ne peut pas échouer. Son numéro diminue donc d'au moins 1. Au premier essai qui réussit, l'état $p_i$ vérifie :

$$p_i\le \rho(i-1)-j_i.$$

Depuis $p_i$, une transition KMP avance d'un état, sauf pour une boucle en 0 qui n'avance pas. Sa destination, égale à $\rho(i)$ par Q16, est donc au plus $p_i+1$. On en déduit :

$$\rho(i)\le \rho(i-1)+1-j_i.$$

Pour $i=1$, le premier essai a lieu en 0 et réussit immédiatement, donc $j_1=0$. Comme $\rho(1)=0$, l'inégalité est vraie aussi dans ce cas, **sans utiliser la formule erronée au premier indice**.

Isolons maintenant le nombre d'essais infructueux :

$$j_i\le 1+\rho(i-1)-\rho(i).$$

À la sommation, chaque terme intérieur $\rho(i)$ est retranché puis ajouté. Il reste $k$ fois le terme 1, le terme initial nul et le terme final retranché :

$$\boxed{\sum_{i=1}^k j_i\le k-\rho(k)}$$

La somme est donc en **$O(k)$**, même si une des chaînes de replis peut, isolément, être longue.

> [!METHODE]
> C'est une analyse amortie : la longueur du bord peut augmenter d'au plus 1 par nouvelle lettre. Les diminutions de cette longueur financent les parcours de replis. On borne ainsi un coût total, sans supposer que chaque itération a un coût constant.

### Q19
> [!INDICATION]
> Faire deux comptes séparés : le nombre de cases qu'il faut matérialiser et le nombre de fois où le corps du `while` est exécuté.

#### Solution

La table possède $k+1$ lignes de $\lambda$ cases. Les remplir de `-1` coûte déjà $\Theta((k+1)\lambda)$. La conversion en tableau du motif et la préparation des deux tableaux de taille $k+1$ coûtent $O(k)$. La mise à zéro de la ligne initiale ajoute $O(\lambda)$ ; la pose des transitions qui épellent le motif coûte $O(k)$.

Dans la seconde boucle, il y a un travail constant par indice, auquel s'ajoutent les passages dans le `while`. Q18 majore leur nombre total par $k$. Le calcul proprement dit des replis est donc linéaire en $k$, et non quadratique. Comme $k$ et $\lambda$ sont au moins égaux à 1 :

$$\boxed{T_{\texttt{automate\_kmp}}=\Theta(k\lambda)}$$

> [!PIEGE]
> Le coût $\Theta(k\lambda)$ dépend du type `afdr` imposé, même si beaucoup de cases contiennent `-1`. Inversement, relire la $i$-ème lettre par un parcours de liste depuis sa tête à chaque itération introduirait un surcoût que l'analyse des replis ne couvre pas.

### Q20
> [!INDICATION]
> Reformuler « il y a une occurrence finissant en $y$ » en une propriété du seul préfixe du texte de longueur $y$. Identifier alors la fonction de la partie II qui fournit tous les indices voulus.

#### Solution

Le facteur qui se termine en $y$ est égal au motif si et seulement si le préfixe de longueur $y$ se termine par ce motif. C'est exactement le critère d'acceptation de Q15. Il suffit donc de construire l'AFDR, de le rendre complet et d'appliquer le parcours de Q13 :

```ocaml
let recherche_kmp s t =
  occurrences (enleve_repli (automate_kmp s)) t
```

Le résultat a le type `int list` et contient les **indices de fin croissants**. Le coût de l'AFDR et celui de sa complétion sont chacun en $\Theta(k\lambda)$. Le texte n'est ensuite lu qu'une fois :

$$\boxed{T_{\texttt{recherche\_kmp}}=\Theta(k\lambda+n)}$$

Pour un alphabet fixé, on passe du pire cas multiplicatif $\Theta(nk)$ de Q6, lorsque $k\le n$, à un coût additif linéaire en $k+n$. Si $\lambda$ est grand, il ne faut pas négliger le prix de la table. Si plusieurs textes sont à examiner pour **le même motif**, cette table complète peut être construite une seule fois.

## Partie IV — Ensemble de motifs et automates à repli arborescents

Pour un motif, les préfixes formaient un chemin. Pour un dictionnaire, ils forment un arbre : un préfixe commun à deux mots ne doit correspondre qu'à un état. Il reste à gérer les suffixes qui permettent de passer d'une branche à l'autre.

### Q21
> [!INDICATION]
> Distinguer les informations que porte un chemin étiqueté de celles que porte le contour d'un état. Quelles informations faut-il encore pour traiter une lettre qui ne prolonge pas ce chemin ?

#### Solution

La disposition du dessin extrait permet de dresser la correspondance suivante pour les chemins issus de 0 :

| État atteint | Mot lu sur le chemin |
|---|---|
| 1 | `a` |
| 2 | `b` |
| 3 | `aa` |
| 4 | `ab` |
| 5 | `ba` |

Cela ne dit pas quels états sont finals. Par exemple, changer uniquement le marquage final de 3 change l'acceptation de `aa` sans rien changer aux lettres ni aux numéros visibles. Les flèches de repli manquent également ; elles interviennent pour les lectures qui ne suivent pas exclusivement ces chemins.

**Méthode avec le dessin complet :** relever les doubles cercles et les destinations de repli, puis compléter les deux colonnes comme en Q8. Si les replis correspondent aux plus longs suffixes propres présents dans l'arbre, l'état courant désigne le plus long suffixe du texte lu figurant parmi ces préfixes, racine comprise. **Sous cette condition, et si les trois feuilles sont exactement les états finals**, on reconnaît les mots qui se terminent par `aa`, `ab` ou `ba`. Le texte fourni ne permet pas de transformer cette conclusion conditionnelle en description certaine de $L(A_2)$.

### Q22
> [!INDICATION]
> Faire partir les trois mots de la même racine et superposer leurs débuts tant qu'ils sont identiques.

> [!INDICATION]
> Pour choisir le repli d'un nœud, chercher ce qui reste utilisable à la fin de son étiquette si l'on ne peut pas poursuivre directement. Tester ce choix après la lecture de `bab`.

#### Solution

Les préfixes à représenter sont le mot vide, `b`, `ba`, `bc`, `baa` et `bab`. On les numérote par profondeur croissante. Les états associés aux trois mots demandés sont finals : dans cet exemple, aucun autre préfixe de l'arbre ne se termine par l'un de ces mots.

| État | Préfixe | $a$ | $b$ | $c$ | Repli |
|---|---|---:|---:|---:|---:|
| 0 | $\varepsilon$ | 0 | 1 | 0 | 0 |
| 1 | `b` | 2 | — | 3 | 0 |
| 2 | `ba` | 4 | 5 | — | 0 |
| 3 | `bc` | — | — | — | 0 |
| 4 | `baa` | — | — | — | 0 |
| 5 | `bab` | — | — | — | 1 |

**État initial : 0. États finals : 3, 4, 5.** Chaque transition directe d'un état non nul mène bien à un numéro strictement plus grand.

Pour contrôler le seul repli non nul, lire `babc`. Après `bab`, on est en 5. Son dernier `b` peut encore commencer un motif : le repli en 1 le conserve. Le `c` suivant mène alors en 3, ce qui détecte correctement le suffixe `bc`.

### Q23
> [!INDICATION]
> Traiter la tête du dictionnaire avec la fonction déjà écrite. Quelles opérations sur les listes peut-on s'épargner grâce aux deux libertés données sur le résultat ?

#### Solution

L'ordre global et l'élimination des doublons ne sont pas demandés. On concatène donc la liste obtenue pour le premier motif avec la réponse pour le reste du dictionnaire.

```ocaml
let rec recherche_dictionnaire_kmp motifs t =
  match motifs with
  | [] -> []
  | s :: autres ->
      let ici = recherche_kmp s t in
      ici @ recherche_dictionnaire_kmp autres t
```

Si deux motifs se terminent à la même position, les deux entiers égaux sont ainsi conservés, ce qui est permis.

Notons $m=|S|$ et $L$ la somme des longueurs des motifs. La somme des coûts de préparation est en $O(\lambda L)$. La somme des coûts de lecture est en $O(mn)$, car le texte complet est lu pour chaque motif. En Caml, `@` recopie son opérande **gauche** : ici, chaque liste `ici` n'est recopiée qu'une fois, et elle contient au plus $n$ positions. Le coût des concaténations est donc couvert par $O(mn)$. Avec $L\le mk$, on obtient :

$$\boxed{T=O\bigl(m(k\lambda+n)\bigr)}$$

> [!PIEGE]
> Dans une variante avec accumulateur, écrire `acc @ ici` recopierait toutes les positions déjà accumulées à chaque nouveau motif. La borne sur la concaténation ne se justifierait plus de la même façon.

### Q24
> [!INDICATION]
> Chercher quelle information unique, après lecture d'un préfixe du texte, pourrait être utile à tous les motifs. Relier cette information aux nœuds de l'arbre de Q22.

> [!INDICATION]
> Pour un fils étiqueté par une dernière lettre $c$, reprendre le raisonnement de Q16 depuis le repli de son père. Choisir un ordre qui rende la transition nécessaire déjà disponible.

> [!INDICATION]
> Distinguer deux questions de sortie : « au moins un motif finit-il ici ? » et « quels sont tous les motifs qui finissent ici ? ». Un motif peut être suffixe d'un autre mot de l'arbre, même si le dictionnaire est sans relations de préfixe.

#### Solution

**Construire les états.** On insère chaque motif lettre par lettre dans un arbre enraciné au mot vide, en réutilisant chaque arête déjà créée. Un nœud représente un préfixe distinct et porte une marque `terminal` s'il représente un motif entier. S'il y a $M$ nœuds, chaque lettre insérée ayant créé au plus un nœud, on a $M\le 1+L$ avec les notations de Q23.

**Construire les replis sans comparer des chaînes entières.** Le repli voulu pour un nœud est le plus long suffixe propre de son étiquette qui existe dans l'arbre. Numérotons les états en largeur : le repli, de profondeur strictement inférieure, aura un numéro plus petit. On prépare en même temps la table complète $D$ :

- En 0, garder les vraies arêtes vers les fils et mettre une boucle en 0 pour toute lettre absente. Initialiser à 0 le repli de chaque fils de la racine.
- Traiter ensuite les nœuds non nuls $q$ par profondeur croissante. S'il existe une arête de l'arbre $q\xrightarrow{c}v$, on garde $v$ comme destination directe. Pour trouver le repli de $v$, on cherche à prolonger par $c$ un suffixe propre de l'étiquette de $q$. La table complète résume déjà ces essais : on affecte $\rho(v)=D(\rho(q),c)$.
- S'il n'y a pas de fils sur $c$, on complète la case par $D(q,c)=D(\rho(q),c)$. Dans les deux cas, la ligne de $\rho(q)$ est prête avant celle de $q$.

**Préparer les sorties.** Un état ne doit pas uniquement signaler que son étiquette est un motif ; il doit signaler aussi qu'un **suffixe** de cette étiquette est un motif. On pose donc la racine non finale et, dans l'ordre des profondeurs, pour chaque autre nœud :

$$\mathrm{final}(q)=\mathrm{terminal}(q)\ \lor\ \mathrm{final}(\rho(q)).$$

Par exemple, pour le dictionnaire constitué de `a` et `bac`, lire `ba` laisse dans le nœud `ba`, qui n'est pas terminal. Pourtant `a` vient de finir. Le repli de `ba` vers `a` transmet l'information. Cet exemple satisfait même l'hypothèse facultative qu'aucun motif n'est préfixe d'un autre.

**Lire le texte.** L'invariant est que l'état désigne le plus long suffixe du texte déjà lu qui soit présent dans l'arbre. Une vraie arête prolonge ce suffixe ; à défaut, la transition héritée du repli essaie les candidats plus courts. On conserve ainsi l'invariant après chaque lettre. Il suffit alors de relever les positions où l'état est final, comme en Q13. Chaque position est émise une seule fois si l'on veut l'union des occurrences.

**Coût et difficultés.** Avec un tableau de $\lambda$ destinations par état, les insertions coûtent $O(L+M\lambda)$, initialisation comprise. Le parcours en largeur examine chaque case une fois. Il faut conserver la distinction entre vrais fils et transitions ajoutées : seuls les vrais fils sont à insérer dans la file du parcours. Le stockage de l'automate est en $O(M\lambda)$ et, pour les positions de fin distinctes, le temps total est :

$$\boxed{O(L+M\lambda+n)}$$

Pour $m$ motifs non vides de longueur au plus $k$, c'est **$O(mk\lambda+n)$**. Le gain sur Q23 est la disparition du facteur $m$ devant $n$ ; les préfixes partagés peuvent aussi réduire le nombre de lignes de table.

Si l'on veut produire un résultat **pour chaque motif** finissant à chaque position, un booléen ne suffit plus. On peut mémoriser, par état, le prochain nœud terminal sur sa chaîne de replis. On émet le nœud courant s'il est terminal, puis on suit ces liens de sortie : chaque visite supplémentaire rend effectivement un motif. Le coût de lecture devient $O(n+z)$ pour $z$ couples (motif, position) produits. Le terme en $z$ est alors inévitable.

## Bilan

Trois réflexes permettent de retrouver l'essentiel du problème :

- **Fixer le sens d'un indice.** Un départ se décale sur les queues de liste ; une fin se lit sur la longueur du préfixe du texte. Cette distinction justifie aussi bien le compteur de Q5 que le test après transition de Q13.
- **Fixer le sens d'un état.** Il représente l'information encore utile à la fin du texte déjà lu : le plus long suffixe qui soit un préfixe candidat. Cela détermine les replis et explique pourquoi un repli ne doit jamais consommer la lettre en attente.
- **Séparer les coûts.** La préparation paie les cases de table ; les diminutions de longueur bornent le travail total de calcul des replis ; le parcours paie les lettres du texte et, si nécessaire, les résultats effectivement émis.

Pour vérifier une implémentation, un motif d'une lettre teste l'initialisation, un motif constant teste les chevauchements et un dictionnaire où un motif est suffixe d'un préfixe non terminal teste la propagation des sorties.
