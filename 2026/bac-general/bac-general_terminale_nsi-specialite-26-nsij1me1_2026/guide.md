# Bac général Terminale — NSI (spécialité) — 26-NSIJ1ME1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c7aebb65a1f9741de6f7f7aaccda1f585dc901a#diff-454b686c6ba4d1278a529decf8dba425c15c145b4994270468e46b8f2f946430) |

## Présentation du sujet

L’épreuve du 16 juin 2026 dure 3 h 30, sans calculatrice. Les trois exercices sont indépendants et obligatoires. Pour chacun, la numérotation repart à Q1.

| Exercice | Points | Travail demandé |
|---|---:|---|
| 1 · Réseau d’un lycée | 6 | Délimiter un sous-réseau IPv4, comparer des itinéraires RIP et OSPF, expliquer la protection des échanges. |
| 2 · Recto-Verso | 6 | Coder un plateau en binaire, calculer les effets des coups par XOR et parcourir le graphe des configurations. |
| 3 · Plateforme de débat | 8 | Parcourir un arbre d’arguments, évaluer ses sous-arbres par récursivité, puis interroger et modifier des tables liées. |

Les premières questions de chaque exercice mobilisent des définitions et des calculs courts. Gardez du temps pour justifier le chemin OSPF, vérifier la récursion et relire les jointures SQL. Vous pouvez consacrer 55 minutes à chacun des deux premiers exercices, 1 h 20 au troisième et 20 minutes à la relecture.

## Exercice 1 — Partie A · Configuration IP du site3

**Rappel de cours.** Une adresse IPv4 comporte quatre octets, soit 32 bits. Le masque `/n` commence par $n$ bits à 1. Pour les sous-réseaux de cet exercice, les bits hôte tous à 0 donnent l’adresse du réseau et les bits hôte tous à 1 donnent l’adresse de diffusion.

### Q1

> [!INDICATION]
> Décomposez chaque octet à l’aide des poids 128, 64, 32, 16, 8, 4, 2 et 1. Écrivez aussi les zéros en tête quand ils sont nécessaires.

#### Solution

Les bits à 1 de 172 ont pour poids 128, 32, 8 et 4. Pour 240, ces poids sont 128, 64, 32 et 16. Le masque comporte aussi deux octets pleins et un octet nul.

```text
Adresse IP : 10101100.00010000.00100000.00001111
Masque     : 11111111.11111111.11110000.00000000
```

### Q2

> [!INDICATION]
> Comptez les bits à 1 dans le masque puis déduisez-en le nombre de bits réservés à l’hôte.

> [!INDICATION]
> Dans le troisième octet, conservez le préfixe et faites varier les quatre bits restants. Cherchez les deux adresses réservées avant de donner les bornes utilisables.

#### Solution

Le masque conserve deux octets et les quatre bits de poids fort du troisième. Celui-ci commence donc par `0010` et varie de `00100000` à `00101111`, soit de 32 à 47. Il reste 12 bits d’hôte, dont les huit bits du dernier octet.

| Borne ou adresse réservée | Adresse |
|---|---|
| Adresse réseau | `172.16.32.0` |
| Première adresse utilisable | `172.16.32.1` |
| Dernière adresse utilisable | `172.16.47.254` |
| Adresse de diffusion | `172.16.47.255` |

On retire les deux adresses réservées du nombre total de combinaisons sur 12 bits.

$$\boxed{2^{12} - 2 = 4094}$$

La passerelle utilise la dernière des **4 094 adresses attribuables**. Les 4 093 autres vont de `172.16.32.1` à `172.16.47.253`.

### Q3

> [!INDICATION]
> Une machine doit pouvoir joindre directement sa passerelle. Comparez l’adresse configurée et celle du test à la plage trouvée en Q2, puis utilisez la convention du lycée.

#### Solution

La valeur `172.16.48.254` est en dehors du site3, dont le troisième octet est compris entre 32 et 47. L’adresse `172.16.47.254` appartient à ce sous-réseau, est joignable et correspond à la dernière adresse utilisable. Il faut donc **remplacer la ligne par `gateway 172.16.47.254`**.

Les destinations locales sont directement joignables. Pour les autres, l’hôte remet les paquets à la passerelle.

### Q4

> [!INDICATION]
> Faites varier les deux derniers bits de l’adresse. Identifiez les valeurs extrêmes réservées.

#### Solution

Un préfixe `/30` laisse deux bits d’hôte. L’adresse `192.168.0.8` se termine par les bits `00`, réservés à l’identification du réseau. La diffusion est `192.168.0.11`, dont les derniers bits sont `11`. Les deux valeurs intermédiaires donnent **`192.168.0.9/30` pour R2 et `192.168.0.10/30` pour R4**, ou l’affectation inverse.

## Exercice 1 — Partie B · Routage dynamique

**Rappel de cours.** Dans RIP, chaque liaison traversée ajoute une unité au coût du chemin. Dans le modèle OSPF du sujet, on additionne les coûts des liaisons traversées. Chaque coût dépend du débit de la liaison.

### Q5

> [!INDICATION]
> Lisez la liste des routeurs en vous arrêtant au routeur demandé. Comptez les transitions entre routeurs successifs.

#### Solution

La trace donne le chemin **R2 → R3 → R4 → R5**. Les trois transitions entre routeurs donnent un **coût RIP de 3**.

### Q6

> [!INDICATION]
> Utilisez la liaison étudiée en Q4 pour chercher un itinéraire plus court. Que devrait choisir RIP si tous les liens sont disponibles et connus des routeurs ?

#### Solution

En empruntant la liaison directe R2–R4 puis R4–R5, le chemin **R2 → R4 → R5** coûterait 2. RIP devrait choisir ce trajet s’il est disponible et connu. Le trajet observé passe par R3 et coûte 3. Une cause possible est **l’indisponibilité du lien R2–R4**, par exemple à la suite de la mise hors service d’une interface.

### Q7

> [!INDICATION]
> Examinez comment varie le quotient lorsque son dénominateur augmente. Rappelez-vous quel type de chemin un protocole de routage privilégie.

#### Solution

On cherche à **maximiser le débit et à minimiser le coût**. Plus le débit au dénominateur augmente, plus le coût diminue.

### Q8

> [!INDICATION]
> Sur le schéma du réseau, repérez le routeur du site4 et celui qui ouvre l’accès à Internet. Convertissez ensuite les trois débits en bit/s.

> [!INDICATION]
> Comparez les coûts cumulés. Examinez notamment si une liaison directe coûte moins cher qu’un détour par deux liaisons en fibre.

#### Solution

La figure 1 du PDF rattache le site4 à R2 et relie Internet à R5. Pour obtenir le coût d’une liaison, on divise $10^8$ par son débit exprimé en bit/s.

| Type de liaison | Débit en bit/s | Coût |
|---|---:|---:|
| Ethernet | 10 000 000 | 10 |
| Fast Ethernet | 100 000 000 | 1 |
| Fibre optique | 4 000 000 000 | 0,025 |

Un trajet qui quitte R2 par R3 ou R4 a un coût d’au moins 10. En quittant R2 vers R1, on dépense 1. Depuis R1, la liaison vers R4 coûte 1, tandis que R1 → R3 → R4 coûte 0,05. R5 est ensuite atteint par la fibre R4–R5, qui coûte 0,025.

Le chemin est **site4 → R2 → R1 → R3 → R4 → R5 → Internet**.

$$C = 1 + 3 \times 0{,}025$$

$$\boxed{C = 1{,}075}$$

L’énoncé donne les débits des liaisons entre les routeurs du lycée. Le résultat chiffre donc la portion R2–R5. Les deux liaisons d’extrémité, communes aux chemins comparés, ont un coût non renseigné.

> [!METHODE]
Comparez d’abord les coûts cumulés des chemins qui atteignent le même routeur. Si ces chemins se poursuivent par les mêmes liaisons, celui qui arrive au moindre coût donne aussi le meilleur total.

## Exercice 1 — Partie C · Sécurisation des échanges

**Rappel de cours.** En chiffrement symétrique, les deux correspondants utilisent un secret commun. Le chiffrement asymétrique repose sur une paire de clés, l’une publique et l’autre privée. Pour un échange confidentiel, le destinataire garde la clé de déchiffrement secrète.

### Q9

> [!INDICATION]
> Demandez-vous comment Alice et Bob pourraient convenir d’un secret si leur premier échange passe par un réseau déjà surveillé. Examinez l’intérêt d’une clé qu’on peut diffuser ouvertement.

#### Solution

**Ils peuvent préférer un chiffrement asymétrique avec des clés publiques authentifiées.** Un chiffrement symétrique convient s’ils disposent déjà d’un secret partagé de manière sûre. L’énoncé fait débuter la conversation après l’arrivée du pirate et ne donne aucun secret partagé. Alice peut chiffrer pour Bob avec la clé publique de Bob. Bob déchiffre avec sa clé privée. Pour répondre, Bob utilise la clé publique d’Alice et elle déchiffre avec sa propre clé privée.

Un certificat vérifié permet d’associer la clé publique au bon correspondant. Cette authentification évite de chiffrer avec une clé substituée.

### Q10

> [!INDICATION]
> Pour comparer HTTP et HTTPS, posez trois questions. Qui peut lire le contenu ? Une modification est-elle détectable ? Comment le client vérifie-t-il l’identité du serveur ?

#### Solution

**HTTPS transporte HTTP dans une connexion protégée par TLS.** Le chiffrement rend le contenu illisible à un observateur du réseau. Le contrôle d’intégrité détecte la modification des données en transit. Le certificat du serveur, vérifié par le client, sert à authentifier le serveur. En HTTP simple, ces protections ne sont pas fournies par le protocole.

TLS combine des mécanismes à clé publique à l’établissement de la connexion et un chiffrement symétrique des données avec les clés de session.

## Exercice 2 — Partie A · Représentation binaire des configurations

**Rappel de cours.** Quand un mot binaire est lu comme un entier, le bit le plus à droite a pour poids 1. Chaque déplacement d’une place vers la gauche double le poids. Le XOR appliqué à deux bits indique s’ils diffèrent. Appliqué à l’état d’un jeton et à un bit de commande, il retourne le jeton précisément quand la commande vaut 1.

### Q1

> [!INDICATION]
> Comptez les états d’un jeton puis appliquez le principe multiplicatif à l’ensemble du plateau.

#### Solution

Chacun des neuf jetons offre deux choix indépendants. Le principe multiplicatif donne **512 configurations**.

$$2^9 = 512$$

### Q2

> [!INDICATION]
> Recopiez le plateau de la figure 1 sous forme de trois lignes de bits. Barrez chaque bit que le premier coup doit inverser et écrivez sa nouvelle valeur.

> [!INDICATION]
> Reprenez le résultat de chaque coup pour jouer le suivant. Suivez séparément les jetons qui appartiennent à la fois à une ligne choisie et à la colonne choisie.

#### Solution

La figure 1 (page 6 du PDF) donne `001`, `001`, `110` en lisant de haut en bas. Chaque coup inverse les trois bits de la ligne ou colonne choisie.

| Étape | Ligne 1 | Ligne 2 | Ligne 3 |
|---|:---:|:---:|:---:|
| Départ | `001` | `001` | `110` |
| Après « ligne 1 » | `110` | `001` | `110` |
| Après « ligne 2 » | `110` | `110` | `110` |
| Après « colonne 2 » | `100` | `100` | `100` |

Dans la colonne 2, les deux premières cases sont retournées deux fois et retrouvent leur valeur initiale 0. La troisième passe de 1 à 0 au dernier coup. Au total, il reste six cases sur leur face Verso. **La victoire n’est pas atteinte.**

### Q3

> [!INDICATION]
> Reprenez le plateau de départ de Q2. Concaténez les lignes et numérotez les positions à partir de 0 en partant de la droite.

#### Solution

On lit `001001110`. Le bit le plus à droite a le rang 0, si bien que les quatre bits à 1 occupent les rangs 6, 3, 2 et 1. La somme de leurs poids donne l’entier demandé.

$$n = 2^6 + 2^3 + 2^2 + 2^1$$

On additionne 64, 8, 4 et 2.

$$\boxed{n = 78}$$

> [!PIEGE]
> Le nombre 67 correspond au plateau utilisé dans la figure 2. Q2 et Q3 portent sur la figure 1.

### Q4

> [!INDICATION]
> Gardez dans une variable la valeur des bits déjà lus. Que devient cette valeur quand on ajoute un 0 à droite ? Comment traiter ensuite le cas d’un 1 ?

#### Solution

```python
def representant(bits):
    entier = 0
    for bit in bits:
        entier = 2 * entier + bit
    return entier
```

L’accumulateur contient la valeur du préfixe déjà lu. Le doublement décale ses bits vers la gauche et l’addition place le bit suivant à droite. Avec `[1, 0, 1]`, l’accumulateur passe par 1, 2 puis 5.

### Q5

> [!INDICATION]
> Utilisez un seul indice pour lire dans les deux listes. La fonction `xor` traite la paire de bits à cette position.

#### Solution

```python
def xor_etendu(l_x, l_y):
    resultat = []
    for i in range(len(l_x)):
        resultat.append(xor(l_x[i], l_y[i]))
    return resultat
```

Les longueurs égales permettent d’utiliser le même indice dans les deux listes et d’ajouter un bit résultat à chaque itération.

### Q6

> [!INDICATION]
> Repérez les changements de représentation. La fonction reçoit un entier, le XOR étendu opère sur des listes, et le résultat doit contenir des entiers.

> [!INDICATION]
> Parcourez le dictionnaire des coups et appliquez chacun à la même configuration de départ. Décidez où la liste des voisins doit être renvoyée.

#### Solution

```python
def configurations_suivantes(config):
    config_bin = binaire(config)
    voisins = []
    for nom in coups_possibles:
        coup = coups_possibles[nom]
        suivante = xor_etendu(config_bin, coup)
        voisins.append(representant(suivante))
    return voisins
```

Par exemple, avec 67 et le coup « ligne 1 », le XOR de `001000011` avec `111000000` donne `110000011`, qui représente 387. On recommence à partir de `config_bin` pour les autres coups. Chacun des huit entiers renvoyés correspond ainsi à un coup joué depuis le plateau initial.

> [!PIEGE]
> Placez `return voisins` après la boucle, de façon à accumuler les huit voisins avant de rendre le résultat.

## Exercice 2 — Partie B · Graphe des configurations

**Rappel de cours.** Le dictionnaire d’adjacence associe chaque sommet à la liste de ses voisins. Un parcours depuis un sommet permet de déterminer les sommets accessibles. La distance à un sommet est la longueur du plus court chemin qui y mène, ici en nombre de coups.

### Q7

> [!INDICATION]
> Imaginez que vous jouez deux fois le coup qui a mené de $x$ à $y$. Que se passe-t-il pour chaque jeton choisi ?

#### Solution

Le même coup est autorisé depuis $y$. Chaque jeton qu’il choisit est retourné une deuxième fois et revient à sa face initiale. Les autres jetons gardent leur face. En termes de bits, appliquer deux fois le même masque par XOR revient à appliquer un masque nul. **On revient donc de $y$ à $x$ en un coup**, ce qui donne l’arête inverse.

### Q8

> [!INDICATION]
> Pour la matrice, déterminez le nombre de cases à partir du nombre de sommets. Pour le dictionnaire, comptez les clés et les valeurs entières contenues dans les listes.

#### Solution

La matrice réserve une case à chaque couple ordonné de sommets. Elle stocke donc **262 144 entiers**, chacun valant 0 ou 1.

$$512^2 = 2^{18}$$

Chaque configuration a huit voisins distincts. En effet, deux coups distincts diffèrent sur au moins une case et donnent des résultats différents sur cette case. Le dictionnaire stocke un entier par clé et huit entiers dans sa liste de voisins. Il suffit donc de **4 608 entiers**.

$$512 + 512 \times 8 = 4608$$

Le dictionnaire est avantageux ici, car les listes contiennent seulement les liens effectifs et le graphe a peu de voisins par sommet.

### Q9

> [!INDICATION]
> À l’entrée de la fonction, marquez le sommet courant. Le dictionnaire donne ensuite les candidats à un appel récursif.

> [!INDICATION]
> Identifiez les deux arguments qui restent les mêmes lors de l’appel récursif et celui qui change.

#### Solution

```python
def parcours_profondeur(graphe, configuration, vus):
    vus.append(configuration)
    for s in graphe[configuration]:
        if s not in vus:
            parcours_profondeur(graphe, s, vus)
```

Le marquage a lieu avant l’exploration des voisins. Ainsi, si un voisin mène en retour au sommet courant, celui-ci est déjà dans `vus`. Tous les appels partagent la même liste, qui recueille les sommets découverts par les différentes branches de l’exploration.

### Q10

> [!INDICATION]
> Déterminez comment la victoire est représentée en binaire. Quel test faut-il faire après le parcours lancé depuis 4 ?

#### Solution

Le plateau victorieux est codé par `111111111`, soit 511. On construit le dictionnaire des voisins et on lance le parcours avec une liste `vus` vide et la configuration 4 comme départ.

```python
graphe = {config: configurations_suivantes(config) for config in range(512)}
vus = []
parcours_profondeur(graphe, 4, vus)
victoire = representant([1] * 9)
print(victoire not in vus)
```

Le parcours visite 128 configurations et n’atteint pas 511. Le test affiche `True`. Puisque le parcours examine tous les sommets accessibles depuis 4, **cette configuration est perdante**.

### Q11

> [!INDICATION]
> Cherchez un parcours qui explore d’abord les sommets à un coup, puis ceux à deux coups, et ainsi de suite.

#### Solution

On choisit le **parcours en largeur**. Sa file donne la priorité aux sommets découverts le plus tôt. On explore le sommet de départ à distance 0, puis ses voisins à distance 1, puis les nouveaux sommets à distance 2, etc. Comme chaque lien représente un coup, la première découverte du plateau tout Recto donne le minimum recherché.

Pour retrouver la suite des coups, on mémorise à la découverte de chaque sommet son prédécesseur. On remonte ainsi de la victoire jusqu’au départ, puis on inverse l’ordre du chemin.

## Exercice 3 — Partie A · Structure arborescente des arguments

**Rappel de cours.** Les enfants d’un nœud sont ses descendants immédiats. Une feuille est un nœud sans enfant. Pour calculer une valeur sur un sous-arbre, on combine souvent une information locale au nœud et des résultats calculés récursivement sur ses enfants.

### Q1

> [!INDICATION]
> Cherchez le terme qui désigne un nœud de départ sans parent.

#### Solution

Le point de départ du débat est **la racine**. Il s’agit de l’affirmation à partir de laquelle se développent tous les arguments du débat.

### Q2

> [!INDICATION]
> Rappelez-vous la limite imposée au nombre d’enfants d’un nœud d’arbre binaire. Comptez les arguments directement rattachés au sujet dans la figure 1.

#### Solution

**Un arbre de débat peut être non binaire.** Dans un arbre binaire, chaque nœud a au plus deux enfants. Dans le débat illustré sur la page 11 du PDF, quatre arguments sont directement associés au sujet. Les étiquettes `pour` et `contre` décrivent la relation à l’affirmation défendue ou attaquée. Plusieurs enfants peuvent avoir la même étiquette.

### Q3

> [!INDICATION]
> Lisez dans le constructeur chaque affectation à `self`. Pour la liste, indiquez aussi ce qu’elle contiendra quand des arguments auront été ajoutés.

#### Solution

| Attribut | Type | Contenu initial |
|---|---|---|
| `contenu` | `str` | La phrase passée au constructeur |
| `sorte` | `str` | La chaîne vide |
| `arguments` | `list` d’objets `Affirmation` | La liste vide |
| `nb_likes` | `int` | 0 |
| `nb_dislikes` | `int` | 0 |

`phrase` est le paramètre qui fournit la valeur initiale de `contenu`.

### Q4

> [!INDICATION]
> Retrouvez la valeur de `sorte` fixée par le constructeur avant tout rattachement. Identifiez ensuite à quel objet appartient la liste qui doit recevoir l’argument.

#### Solution

```python
assert argument.sorte == ""
self.arguments.append(argument)
argument.sorte = "pour"
```

L’assertion vérifie la précondition donnée. La liste du parent `self` reçoit ensuite l’objet `argument`, dont la sorte enregistre qu’il vient soutenir ce parent.

### Q5

> [!INDICATION]
> Parcourez la liste des enfants de `self`. À quel test doit satisfaire un enfant pour être compté ?

#### Solution

```python
def nb_contre(self):
    nombre = 0
    for argument in self.arguments:
        if argument.sorte == "contre":
            nombre += 1
    return nombre
```

Chaque élément de `self.arguments` est directement rattaché à l’affirmation. Une boucle sur cette liste suffit. Le compteur reste à 0 lorsque la liste est vide.

### Q6

> [!INDICATION]
> Trouvez la valeur de `m` à l’entrée de la méthode, puis observez à quelle condition une valeur renvoyée par un enfant peut la remplacer.

#### Solution

**`mystere` renvoie le plus grand nombre d’arguments contre directement rattachés à un même nœud du sous-arbre de `self`, `self` inclus.**

Une feuille renvoie 0. À un nœud interne, la boucle compare le compte local au maximum de chaque sous-arbre enfant.

### Q7

> [!INDICATION]
> Écrivez mentalement le score d’une affirmation sans argument. Ce score fournit l’initialisation de l’accumulateur.

> [!INDICATION]
> Parcourez la liste des enfants. Pour chacun, choisissez le signe devant le résultat de son appel récursif selon sa sorte.

#### Solution

```python
def evaluation(self):
    total = self.nb_likes - self.nb_dislikes
    for arg in self.arguments:
        if arg.sorte == "pour":
            total = total + arg.evaluation()
        else:
            total = total - arg.evaluation()
    return total
```

Seuls `pour` et `contre` sont possibles pour un argument rattaché. Le calcul commence par le score local puis tient compte du score entier de chaque sous-arbre. Une feuille renvoie son nombre de likes diminué de son nombre de dislikes, puisque la boucle y est vide.

> [!METHODE]
> Pour contrôler une méthode récursive sur un arbre, commencez par une feuille, puis testez un nœud avec un seul enfant. Ici, un enfant de sorte `contre` dont l’évaluation est négative augmente le score de son parent, puisqu’on soustrait son évaluation.

## Exercice 3 — Partie B · Base de données des utilisateurs et de leurs contributions

**Rappel de cours.** Une clé primaire identifie une ligne de façon unique. Dans ce schéma, toute valeur de clé étrangère différente de `NULL` doit correspondre à une clé primaire de la table référencée. Les valeurs de ces clés servent à relier les tables dans une clause `JOIN ... ON`, et les conditions de `WHERE` sélectionnent les lignes à retenir ou à modifier.

### Q8

> [!INDICATION]
> Pour chaque proposition, demandez-vous si elle concerne la gestion des données et de leurs accès, l’infrastructure électrique ou le protocole web.

#### Solution

Les réponses sont **a), c) et d)**. Le SGBD gère les droits d’accès aux données et coordonne les opérations de plusieurs utilisateurs. Il contribue aussi à la durabilité des données et à leur récupération après une panne matérielle, avec des mécanismes adaptés comme des sauvegardes sur un support distinct. L’alimentation électrique relève de l’infrastructure et les connexions HTTPS relèvent ici du serveur web.

### Q9

> [!INDICATION]
> Parmi les attributs de `utilisateur` dans le schéma, repérez celui qui pourrait être à la fois obligatoire et distinct pour tous les comptes.

#### Solution

**`email` pourrait servir de clé primaire** si la plateforme exigeait une adresse renseignée et unique par compte. Le nom et le prénom peuvent être partagés par plusieurs utilisateurs.

### Q10

> [!INDICATION]
Traduisez « 50 likes ou plus » en condition, puis déterminez le rôle de la fonction d’agrégation rappelée dans le sujet.

#### Solution

```sql
SELECT COUNT(*)
FROM affirmation
WHERE nb_likes >= 50;
```

`COUNT(*)` compte les lignes retenues par le filtre, y compris celles qui ont exactement 50 likes.

### Q11

> [!INDICATION]
> Repérez où sont stockés d’un côté les contenus et leurs likes, et de l’autre le prénom et le nom. Utilisez le schéma pour trouver la relation entre les deux tables.

> [!INDICATION]
> Après la jointure, combinez les trois filtres demandés. Dans `SELECT`, conservez les deux attributs attendus en sortie.

#### Solution

```sql
SELECT affirmation.contenu, affirmation.nb_likes
FROM affirmation
JOIN utilisateur ON affirmation.auteur = utilisateur.pseudo
WHERE affirmation.sorte = 'sujet'
  AND utilisateur.prenom = 'Pierre'
  AND utilisateur.nom = 'Durand';
```

`auteur` référence le `pseudo`. La jointure écarte les affirmations dont l’auteur vaut `NULL` et associe les autres au compte de leur auteur. Le filtre garde les sujets de tous les comptes dont le prénom est Pierre et le nom Durand. La requête renvoie deux colonnes pour chaque sujet retenu.

### Q12

> [!INDICATION]
> Donnez un rôle à chacun des alias de la table `affirmation`. Que doit indiquer la clé étrangère de l’affirmation qui est une réponse ?

> [!INDICATION]
> Vérifiez les noms de colonnes utilisés par `ON` dans le schéma. Interprétez ensuite séparément les deux conditions de `WHERE`.

#### Solution

La requête cherche **les couples de contenus formés par une affirmation et un argument contre qui lui répond directement, lorsque l’argument a au moins deux fois autant de likes que l’affirmation visée**. L’alias `aff` désigne l’affirmation visée et `rep` désigne la réponse.

Le SGBD rejette la requête imprimée, car `affirmation_repondue` et `id_affirmation` sont absents du schéma. Voici la requête avec les noms définis dans la figure 2.

```sql
SELECT aff.contenu, rep.contenu
FROM affirmation AS aff
JOIN affirmation AS rep ON rep.aff_repondue = aff.id_aff
WHERE rep.nb_likes >= 2 * aff.nb_likes
  AND rep.sorte = 'contre';
```

> [!METHODE]
> Dans une autojointure, donnez un rôle distinct à chaque alias. Lisez d’abord `ON` pour savoir quelles paires sont formées, puis lisez `WHERE` pour savoir lesquelles sont retenues.

### Q13

> [!INDICATION]
> Identifiez ce qui constitue une nouvelle ligne et ce qui relève d’un compteur déjà présent. Relisez le schéma pour placer chaque valeur dans la bonne colonne.

#### Solution

```sql
INSERT INTO reaction (aff_reagie, utilisateur, sorte)
VALUES (108, 'i<3descartes', 'like');

UPDATE affirmation
SET nb_likes = nb_likes + 1
WHERE id_aff = 108;
```

L’`INSERT` enregistre la réaction. L’`UPDATE` ajoute 1 au compteur courant de la seule affirmation visée par son identifiant.

### Q14

> [!INDICATION]
Suivez la clé étrangère `reaction.utilisateur`. Que doit vérifier cette référence après chaque suppression ?

#### Solution

La colonne `reaction.utilisateur` référence `utilisateur.pseudo`. Une réaction doit donc renvoyer à un compte existant. Supprimer d’abord le compte rendrait la référence orpheline et violerait cette contrainte. La procédure retire les réactions avant d’effacer le compte.

### Q15

> [!INDICATION]
> Distinguez une modification de colonne et deux suppressions de lignes. Choisissez la colonne qui désigne le compte dans chacune des trois tables.

> [!INDICATION]
> Placez les opérations sur les tables qui référencent le compte avant la suppression de la ligne référencée.

#### Solution

```sql
UPDATE affirmation
SET auteur = NULL
WHERE auteur = 'i<3rgpd';

DELETE FROM reaction
WHERE utilisateur = 'i<3rgpd';

DELETE FROM utilisateur
WHERE pseudo = 'i<3rgpd';
```

La première requête dissocie du compte les affirmations concernées. La deuxième enlève ses réactions. Ces opérations conservent les compteurs de likes et de dislikes conformément à la procédure. La dernière requête efface la ligne du compte après avoir traité les lignes qui la référencent.

> [!PIEGE]
> `NULL` s’écrit sans guillemets. Avant chaque `UPDATE` ou `DELETE`, vérifiez que `WHERE` cible bien le pseudo demandé dans la colonne de la table concernée.

## Bilan

- **Réseaux.** Pour un calcul IPv4, repérez les bits variables, puis les adresses réservées et la plage utilisable. Pour un itinéraire, écrivez le coût de chaque lien selon le protocole avant de comparer les sommes. Expliquez HTTPS en nommant la confidentialité, l’intégrité et l’authentification.
- **Binaire et graphes.** Une fois les poids des bits et le XOR maîtrisés, tracez un coup depuis un petit exemple. Servez-vous de la profondeur pour vérifier l’accessibilité et de la largeur pour obtenir un minimum de coups. Les questions 6, 9 et 11 de l’exercice 2 reprennent ces trois gestes.
- **Arbres et SQL.** Vérifiez une récursion à la feuille avant de la suivre de nœud en nœud. Pour écrire une jointure ou des modifications, appuyez-vous d’abord sur les clés du schéma. L’autojointure de Q12 et l’effacement de Q15 dans l’exercice 3 donnent deux applications de cette lecture.
