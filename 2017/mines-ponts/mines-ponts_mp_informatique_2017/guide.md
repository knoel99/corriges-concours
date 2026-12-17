# Mines-Ponts MP — Informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d455afb08aebdac08ba16cbffb40094d7f919c06#diff-adbdd515347773971666cf4ec58bc074199d77fd11437d0b31472fd56c788c7a) |

## Présentation du sujet

Épreuve d'informatique de la filière MP du concours Mines-Ponts 2017 (également posée au concours Centrale-Supélec cycle international, au concours Mines-Télécom et au concours commun TPE/EIVP) : **durée 3 h**, calculatrice et tout dispositif électronique interdits, **Caml seul langage de programmation autorisé** (les fonctions `empiler`, `depiler`, `longueur`, `inverse` sur les listes sont fournies ; sur les vecteurs, `vect_length` et l'accès `t.(k)`). L'énoncé fait 7 pages et comporte **27 questions** en deux parties.

- **Première partie — langages et automates (Q1–Q12)** : langages unaires $L(\alpha,\beta)=\{a^{k\alpha+\beta}\mid k\in\mathbb{N}\}$ sur l'alphabet $\{a\}$, automates finis unaires, automates « de la forme F » (un chemin initial puis un unique circuit), lemme de la progression contenue (Q10), et applications à la non-rationalité de $\{a^{u_n}\}$ (Q11) et $\{a^{n^2}\}$ (Q12). Notions mobilisées : déterminisation, automate émondé, chemins et circuits.
- **Seconde partie — algorithmique et programmation (Q13–Q27)** : calcul de $a^n$ dans un monoïde $(U,\times,e)$ en peu de multiplications ; « suites pour l'obtention de la puissance $n$ » ; algorithmes `par_division` et `par_decomposition_binaire` avec bornes en $\lfloor\log_2 n\rfloor$ ; suites ad hoc pour $n=3^k$ et $n=5^k$ ; programmation Caml (listes, vecteurs, références) ; énumération exhaustive d'une suite optimale.

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit moins de 7 minutes par question. La partie I est théorique mais courte (Q2 à Q8 se traitent sans justification, par lecture des figures et dessin d'automates ; Q1, Q9, Q10 sont des classiques de cours ; Q11–Q12 se résolvent en trois lignes une fois Q10 acquis). La partie II enchaîne calculs rapides (Q14, Q17, Q20, Q22, Q23) et écritures de fonctions Caml (Q15, Q18, Q19, Q21, Q24, Q25, Q27) : les questions de code rapportent vite si l'on écrit directement la récursion demandée. **Questions à ne pas manquer** : Q1, Q9, Q10, Q13 (cours), Q14 et Q17 (calculs mécaniques), Q15, Q18, Q19, Q21 (Caml directs), Q24–Q25 (tableaux), Q23 (contre-exemple chiffré).

## Première partie — Langages et automates

Cette partie étudie les langages unaires rationnels « en lasso » : un automate unaire déterministe émondé qui reconnaît un langage infini n'est jamais qu'un chemin qui boucle sur lui-même (forme F), et un tel automate reconnaît, à un nombre fini de mots près, une union finie de progressions arithmétiques de même période. C'est ce fait (Q9–Q10) qui fait tomber la non-rationalité de Q11–Q12.

**Rappel de cours.** Sur l'alphabet $\{a\}$, un chemin est une suite d'états $q_1,\dots,q_p$ telle que $q_i\to q_{i+1}$ existe pour tout $i$ ; un circuit est un chemin dont la dernière transition retourne au point de départ. Un automate est émondé si tout état est accessible depuis l'état initial et co-accessible vers un état final. Un langage non vide est rationnel ssi il est reconnu par un automate déterministe émondé. Par définition, $L(\alpha,\beta)=\{a^{k\alpha+\beta}\mid k\in\mathbb{N}\}$ est la progression arithmétique des longueurs $\beta+k\alpha$.

### Q1
> [!INDICATION]
> $L(\alpha,\beta)$ est l'ensemble des $a^{k\alpha+\beta}$ pour $k\in\mathbb{N}$ : discuter selon que $\alpha$ est nul ou non.

#### Solution
Si $\alpha\ge1$, les exposants $k\alpha+\beta$ sont deux à deux distincts, donc $L(\alpha,\beta)$ est infini. Si $\alpha=0$, tous les $k$ donnent le même mot $a^{\beta}$.

$$L(\alpha,\beta)\text{ fini}\iff\alpha=0$$

et dans ce cas :

$$\boxed{\operatorname{card}L(0,\beta)=1}$$

### Q2
> [!INDICATION]
> Lire un automate « en lasso » : la période du langage est la longueur du circuit, et le rang (décalage) est la distance de l'état initial à l'état final.

> [!INDICATION]
> Sur la figure, repérer l'état d'arrivée de l'arc de retour (il délimite le circuit) et l'état final, marqué par une flèche sortante.

#### Solution
Lecture de la figure de $A_1$ :

```text
0 → 1 → 2 → 3 → 4 → 1      (état initial 0, état final 2)
```

Le circuit $1\to2\to3\to4\to1$ a pour longueur 4. L'unique état final 2 est atteint après 2 transitions, puis de nouveau à chaque tour de circuit : les mots reconnus sont les $a^{4k+2}$.

$$\boxed{L(A_1)=L(4,2)}$$

soit $\alpha_1=4$ et $\beta_1=2$.

> [!PIEGE]
> L'arc de retour arrive dans l'état 1 et non dans l'état 0 : l'état 0 n'est pas sur le circuit, la période est 4 et non 5.

### Q3
> [!INDICATION]
> Deux branches partent de l'état initial : l'automate est non déterministe, et son langage est l'union des langages des deux branches.

> [!INDICATION]
> Lire chaque branche comme en Q2 : longueur de son circuit, nombre de transitions de l'état 0 à son état final.

#### Solution
Lecture de la figure de $A_2$ :

```text
0 → 1 et 0 → 4          (état initial 0)
1 → 2 → 3 → 1           (branche haute, état final 2)
4 → 5 → 6 → 5           (branche basse, état final 6)
```

- Branche haute : circuit $1\to2\to3\to1$ de longueur 3, état final 2 atteint après 2 transitions. Elle reconnaît $L(3,2)$.
- Branche basse : circuit $5\to6\to5$ de longueur 2, état final 6 atteint après 3 transitions. Elle reconnaît $L(2,3)$.

$$\boxed{L_2=L(3,2)\cup L(2,3)}$$

soit $(\alpha_2,\beta_2)=(3,2)$ et $(\alpha_3,\beta_3)=(2,3)$, ou l'inverse. $A_2$ n'est pas de la forme F : deux transitions partent de l'état 0 et il y a deux circuits.

### Q4
> [!INDICATION]
> Procédure de déterminisation : les états du nouvel automate sont des sous-ensembles d'états de l'ancien ; depuis un ensemble $S$, on lit $a$ vers l'ensemble de tous les successeurs des éléments de $S$.

> [!INDICATION]
> Construire les ensembles accessibles depuis $\{0\}$ étape par étape ; ne garder ensuite que les états co-accessibles vers un final (émondage).

#### Solution
Avec les transitions relevées en Q3, en partant de $\{0\}$ :

$$\{0\}\to\{1,4\}\to\{2,5\}\to\{3,6\}\to\{1,5\}\to\{2,6\}\to\{3,5\}\to\{1,6\}\to\{2,5\}$$

La dernière transition retombe sur $\{2,5\}$ : $A_3$ a huit états, un chemin $\{0\},\{1,4\}$ puis un circuit de longueur 6. Sont finals les ensembles qui contiennent 2 ou 6, états finals de $A_2$.

| État de $A_3$ | $\{0\}$ | $\{1,4\}$ | $\{2,5\}$ | $\{3,6\}$ | $\{1,5\}$ | $\{2,6\}$ | $\{3,5\}$ | $\{1,6\}$ |
|---|---|---|---|---|---|---|---|---|
| Distance à $\{0\}$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| Final | non | non | oui | oui | non | oui | non | oui |

L'automate est déterministe par construction. Tous ses états sont accessibles et chacun mène à un état final, puisque le circuit en contient : il est déjà émondé. Il est de la forme F, avec $r=2$ et $s=7$ ; la longueur de son circuit est $\operatorname{ppcm}(3,2)=6$.

> [!METHODE]
> Déterminiser un automate unaire non déterministe se fait « en largeur » depuis $\{q_0\}$ : chaque nouvel ensemble engendre au plus un successeur, le graphe des parties est donc lui-même un lasso dès qu'il boucle.

### Q5
> [!INDICATION]
> $A_3$ est de la forme F : la période commune $\alpha_4$ est la longueur de son circuit.

> [!INDICATION]
> Chaque état final du circuit, situé à $\beta$ transitions de l'état initial, fournit la progression $L(\alpha_4,\beta)$. Il y a quatre états finals.

#### Solution
Le circuit de $A_3$ a pour longueur 6, donc $\alpha_4=6$. Ses quatre états finals sont à distance 2, 3, 5 et 7 de l'état initial (tableau de Q4) : ce sont les valeurs de $\beta_4$, $\beta_5$, $\beta_6$ et $\beta_7$.

$$\boxed{L_3=L(6,2)\cup L(6,3)\cup L(6,5)\cup L(6,7)}$$

Contrôle avec $L_2$ : $L(3,2)$ fournit les longueurs 2, 5, 8, 11… et $L(2,3)$ les longueurs 3, 5, 7, 9… ; leur réunion commence par 2, 3, 5, 7, 8, 9, 11, 13, ce que donnent aussi les quatre progressions de période 6.

### Q6
> [!INDICATION]
> Forme F = un chemin suivi d'un circuit. $L(1,2)$ est l'ensemble des $a^n$ avec $n\ge2$ : quelle longueur pour le chemin, quelle longueur pour le circuit, et où placer l'état final ?

#### Solution
On prend un chemin de deux états $q_0,q_1$, puis l'état $q_2$ muni d'une boucle, seul état final : ici $r=s=2$.

```text
→ q0 → q1 → q2 ↺        (boucle : q2 → q2)
état final : q2
```

Le mot $a^n$ mène en $q_n$ si $n\le2$ et reste en $q_2$ au-delà : les mots reconnus sont les $a^n$ avec $n\ge2$.

> [!METHODE]
> Cas général : pour $L(\alpha,\beta)$ avec $\alpha\ge1$, un chemin de $\beta$ états, puis un circuit de $\alpha$ états dont le premier est l'unique état final.

### Q7
> [!INDICATION]
> Un automate de la forme F n'a qu'un seul circuit, donc une seule période. Prendre pour longueur du circuit une période commune aux deux langages : $\operatorname{ppcm}(2,5)=10$.

> [!INDICATION]
> Numéroter les états $q_0,q_1,\dots$ : $q_n$ est final si et seulement si $a^n$ est dans la réunion. Chercher à partir de quel rang la liste des longueurs reconnues se répète de 10 en 10 : c'est là que commence le circuit.

#### Solution
$L(2,3)$ contient les $a^n$ avec $n$ impair et $n\ge3$ ; $L(5,2)$ contient les $a^n$ avec $n\ge2$ et $n\equiv2\pmod5$. On prend un chemin $q_0,q_1$ puis un circuit de 10 états, de $q_2$ à $q_{11}$.

```text
→ q0 → q1 → q2 → q3 → q4 → q5 → q6 → q7 → q8 → q9 → q10 → q11
            ↑_______________________________________________|
transition de retour : q11 → q2
états finals : q2, q3, q5, q7, q9, q11
```

L'état $q_i$ du circuit est atteint par les mots de longueur $i+10k$. Les états $q_3$, $q_5$, $q_7$, $q_9$, $q_{11}$ portent les longueurs impaires à partir de 3 ; les états $q_2$ et $q_7$ portent les longueurs congrues à 2 modulo 5.

> [!PIEGE]
> Le circuit ne peut pas commencer en $q_0$ ni en $q_1$ : $a$ n'est pas reconnu alors que $a^{11}$ l'est. Un circuit de 10 états sans chemin initial reconnaîtrait des mots trop courts.

### Q8
> [!INDICATION]
> Garder les états et les transitions de l'automate de Q7 : un mot est dans l'intersection s'il arrive dans un état qui était final à la fois pour $L(2,3)$ et pour $L(5,2)$.

> [!INDICATION]
> Pour $\alpha$ et $\beta$ : la période est la longueur du circuit ; $\beta$ est le plus petit entier impair, au moins égal à 3, et congru à 2 modulo 5.

#### Solution
Dans l'automate de Q7, les états finals pour $L(2,3)$ sont $q_3,q_5,q_7,q_9,q_{11}$ et ceux pour $L(5,2)$ sont $q_2,q_7$. On garde les mêmes états et les mêmes transitions (chemin $q_0,q_1$, circuit de $q_2$ à $q_{11}$, retour de $q_{11}$ vers $q_2$), avec $q_7$ pour seul état final : il est atteint par les mots de longueur $7+10k$.

$$\boxed{L(2,3)\cap L(5,2)=L(10,7)}$$

soit $\alpha=10$ et $\beta=7$. Vérification : un entier impair et congru à 2 modulo 5 est congru à 7 modulo 10, et réciproquement ; le plus petit est 7.

### Q9
> [!INDICATION]
> Sur un alphabet à une lettre, un automate déterministe a au plus un successeur par état : le chemin partant de l'état initial est unique, ne s'arrête pas (le langage est infini) et finit par boucler (principe des tiroirs).

> [!INDICATION]
> L'automate étant émondé, tous ses états sont sur ce chemin bouclé : c'est la forme F. Pour l'infinité du langage : quels états finals peuvent être atteints une infinité de fois ?

#### Solution
Soit $\mathcal{A}$ déterministe émondé, de langage unaire infini $L$, d'état initial $q_0$. Chaque état a au plus un successeur. Si le chemin issu de $q_0$ s'arrêtait après $p$ transitions, aucun mot de longueur supérieure à $p$ ne serait lu et $L$ serait fini : on peut donc noter $q_n$ l'état atteint après lecture de $a^n$, pour tout $n\ge0$. Les états sont en nombre fini : soit $j$ le plus petit indice tel que $q_j$ soit égal à un état antérieur $q_i$, avec $i<j$. Les états $q_0,\dots,q_{j-1}$ sont distincts et la transition issue de $q_{j-1}$ mène en $q_i$. Par émondage, tout état est accessible depuis $q_0$, donc $\mathcal{A}$ est exactement le lasso $q_0\to\cdots\to q_{j-1}\to q_i$ : forme F avec $r=i$, $s=j-1$ (si $i=0$, $r=0$, chemin vide).

**CNS** : un automate de la forme F reconnaît un langage infini **ssi au moins un état final appartient au circuit** $q_r,\dots,q_s$. Les longueurs acceptées sont les distances de $q_0$ aux finals ; un final du chemin initial ne donne qu'un nombre fini de longueurs, tandis qu'un final $q_\nu$ du circuit donne toutes les longueurs $\nu+k(s-r+1)$, $k\in\mathbb{N}$.

> [!METHODE]
> Le « lemme du lasso » : sur un alphabet unaire, déterministe = au plus un chemin depuis l'état initial ; fini + infini ⇒ le chemin boucle et un final est sur la boucle.

### Q10
> [!INDICATION]
> Appliquer Q9 à un automate déterministe émondé de $L$, puis choisir un état final du circuit (il en existe un puisque $L$ est infini).

#### Solution
$L$ est rationnel et non vide : il est reconnu par un automate déterministe émondé, de la forme F d'après Q9 puisque $L$ est infini. Soit $\mu=s-r+1\ge1$ la longueur du circuit et $q_\nu$ un état final du circuit (il en existe un d'après Q9), à la distance $\nu$ de $q_0$. Alors $a^{\nu+k\mu}\in L$ pour tout $k\in\mathbb{N}$, avec $\mu\ge1$ et $\nu\ge0$. Les entiers $\alpha=\mu$ et $\beta=\nu$ conviennent :

$$\boxed{L(\mu,\nu)\subseteq L}$$

> [!METHODE]
> Q10 est le résultat central de la partie I : **tout langage unaire rationnel infini contient une progression arithmétique infinie**. C'est lui qui fait échouer Q11 et Q12.

### Q11
> [!INDICATION]
> Si $L$ était rationnel, Q10 fournirait $L(\mu,\nu)\subseteq L$. Comparer avec les écarts $d_n=u_{n+1}-u_n$, strictement croissants : au-delà d'un certain rang, tous les $d_n$ dépassent $\mu$.

> [!INDICATION]
> Prendre un élément de la progression $L(\mu,\nu)$ assez grand, et son successeur dans la progression : entre les deux se trouvent deux termes consécutifs de $(u_n)$ dont l'écart est $\le\mu$, contradiction.

#### Solution
Les écarts $d_n=u_{n+1}-u_n$ sont des entiers positifs ou nuls et strictement croissants, donc $d_n\ge n$ : la suite $(u_n)$ est croissante, strictement à partir du rang 1, et tend vers $+\infty$. En particulier $L$ est infini.

Supposons $L$ rationnel. Par Q10, $L(\mu,\nu)\subseteq L$ avec $\mu\ge1$. Soit $N=\mu+1$ : pour $n\ge N$, $d_n\ge n>\mu$. Choisissons $k$ avec $u_p:=\nu+k\mu\ge u_N$, et soit $q>p$ tel que $u_q=\nu+(k+1)\mu=u_p+\mu$. Alors $u_{q-1}\ge u_p$, donc $d_{q-1}=u_q-u_{q-1}\le\mu$, contredisant $d_{q-1}>\mu$ (car $q-1\ge N$). **Conclusion** : $L$ n'est pas rationnel.

> [!PIEGE]
> Ne pas se contenter d'écrire « les écarts croissants interdisent toute progression » : deux termes consécutifs de la progression ne sont pas forcément deux termes consécutifs de la suite $(u_n)$. L'argument décisif est l'inégalité $d_{q-1}\le\mu$ ci-dessus.

### Q12
> [!INDICATION]
> Le plus court : appliquer Q11 à $u_n=n^2$, en calculant $u_{n+1}-u_n$.

> [!INDICATION]
> Autre voie : si $L=\{a^{n^2}\}$ était rationnel, Q10 donnerait une infinité de carrés en progression arithmétique : $\nu+k\mu=x_k^2$. Écrire la différence de deux carrés consécutifs et factoriser.

#### Solution
Avec $u_n=n^2$, on a $u_{n+1}-u_n=2n+1$ : cette suite est positive et strictement croissante, donc Q11 s'applique et $L$ n'est pas rationnel.

Vérification directe à partir de Q10 : $L$ est infini ; s'il était rationnel, on aurait $\nu+k\mu=x_k^2$ pour tout $k$, où $(x_k)$ est une suite strictement croissante d'entiers naturels, donc de limite $+\infty$. Alors :

$$x_{k+1}^2-x_k^2=\mu$$

soit :

$$(x_{k+1}-x_k)(x_{k+1}+x_k)=\mu$$

Or $x_{k+1}-x_k\ge1$ et $x_{k+1}+x_k\to\infty$ : le membre de gauche tend vers $+\infty$, contradiction avec $\mu$ fixé. **Conclusion** : $L$ n'est pas rationnel.

## Seconde partie — Algorithmique et programmation (Caml)

Cette partie compte le nombre de multiplications nécessaires au calcul de $a^n$ dans un monoïde $(U,\times,e)$ quelconque : on définit des « suites pour l'obtention de la puissance $n$ » (exposants croissants, chaque exposant somme de deux exposants précédents), on encadre le nombre minimal $m$ de multiplications par $\lceil\log_2 n\rceil\le m\le 2\lfloor\log_2 n\rfloor$, puis on programme en Caml.

**Rappel de cours.** $a^0=e$ et $a^n=a^{n-1}\times a$ ; par associativité, $a^n=a^i\times a^j$ dès que $i+j=n$. Une suite pour la puissance $n$ est une suite strictement croissante $(n_0,\dots,n_r)$ d'entiers avec $n_0=1$, $n_r=n$ et $n_k=n_i+n_j$ pour deux indices $i,j<k$ ; elle correspond à $r$ multiplications. En Caml : les listes se construisent par `x :: l` et `l1 @ l2`, la longueur fournie est `longueur`, l'inversion fournie est `inverse` ; les vecteurs s'accèdent par `t.(k)`, `vect_length t` donne leur taille, `make_vect h v` crée un vecteur de $h$ fois `v` (`Array.make` en OCaml standard) ; `ref`, `:=`, `!` servent aux références ; `*.` est le produit de deux `float`.

### Q13
> [!INDICATION]
> Après $k$ multiplications, quel exposant maximal peut-on avoir calculé ? Au mieux, chaque multiplication double cet exposant maximal.

> [!INDICATION]
> Pour la famille qui atteint exactement la borne : penser aux puissances de 2 (carrés successifs).

#### Solution
Notons $M_k$ l'exposant maximal calculable après $k$ multiplications : $M_0=1$ et $M_{k+1}\le 2M_k$ (un produit $a^i\times a^j$ avec $i,j\le M_k$ donne $i+j\le 2M_k$). Donc $M_k\le 2^k$. Pour obtenir $a^n$ il faut $n\le 2^k$, d'où $k\ge\log_2 n$, et comme $k$ est entier, $k\ge\lceil\log_2 n\rceil$ :

$$k\ge\lceil\log_2 n\rceil$$

Pour $n=2^p$, la suite $(1,2,4,\dots,2^p)$ par carrés successifs a pour longueur $p+1$, soit exactement $p=\lfloor\log_2 n\rfloor=\lceil\log_2 n\rceil$ multiplications. La famille $n=2^p$ ($p\ge0$) est infinie et atteint exactement la borne.

> [!METHODE]
> Borne du « doublage » : toute chaîne de multiplications de $a^n$ vérifie $m\ge\lceil\log_2 n\rceil$ ; il y a égalité pour les $n=2^p$ (carrés successifs), mais pas seulement : $a^3$ s'obtient en $2=\lceil\log_2 3\rceil$ multiplications.

### Q14
> [!INDICATION]
> Appliquer la récurrence de l'énoncé : de $n$ on passe à $q=\lfloor n/2\rfloor$ ; si $n$ est pair on ajoute $n$, sinon on ajoute $2q$ puis $n$. Partir de $n=1$ (suite $(1)$).

#### Solution
- $n=15$ : $15\to7\to3\to1$, suite $(1,2,3,6,7,14,15)$, **longueur $7$** ;
- $n=16$ : $16\to8\to4\to2\to1$, suite $(1,2,4,8,16)$, **longueur $5$** ;
- $n=27$ : $27\to13\to6\to3\to1$, suite $(1,2,3,6,12,13,26,27)$, **longueur $8$** ;
- $n=125$ : $125\to62\to31\to15\to7\to3\to1$, suite $(1,2,3,6,7,14,15,30,31,62,124,125)$, **longueur $12$**.

### Q15
> [!INDICATION]
> Traduire la récurrence en Caml : cas de base `n = 1` → `[1]` ; sinon `q = n / 2`, on récupère la suite de `q`, et l'on concatène `[n]` (n pair) ou `[2*q; n]` (n impair).

#### Solution
```ocaml
let rec par_division n =
  if n = 1 then [1]
  else
    let q = n / 2 in
    let s = par_division q in
    if n mod 2 = 0 then s @ [n]
    else s @ [2 * q; n]
```

Exemple : `par_division 14` renvoie `[1; 2; 3; 6; 7; 14]`.

> [!PIEGE]
> `n / 2` est la division entière en Caml sur les `int` — pour $n>0$, c'est bien la partie entière par défaut demandée. Ne pas confondre avec la division des `float`, notée `/.`.

### Q16
> [!INDICATION]
> Récurrence sur le nombre de multiplications $m(n)$ : $m(n)\le m(\lfloor n/2\rfloor)+2$, et $\lfloor\log_2 n\rfloor=\lfloor\log_2\lfloor n/2\rfloor\rfloor+1$ pour $n\ge2$. Conclure par récurrence.

> [!INDICATION]
> Pour l'égalité une infinité de fois : chercher des $n$ dont toute la chaîne $n\to\lfloor n/2\rfloor\to\cdots$ est impaire (chaque niveau coûte alors 2 multiplications).

#### Solution
On a $m(1)=0$ et $m(n)\le m(\lfloor n/2\rfloor)+2$ pour $n\ge2$ (un carré $b\times b$, plus un $\times a$ si $n$ impair). Avec $\lfloor\log_2 n\rfloor=\lfloor\log_2\lfloor n/2\rfloor\rfloor+1$, la récurrence donne :

$$m(n)\le 2\lfloor\log_2 n\rfloor$$

Pour $n=2^p-1$ ($p\ge2$), la chaîne $2^p-1\to2^{p-1}-1\to\cdots\to3\to1$ ne contient que des impairs : 2 multiplications par niveau sur $p-1$ niveaux, donc

$$m(2^p-1)=2(p-1)$$

et $2(p-1)=2\lfloor\log_2(2^p-1)\rfloor$ puisque $\lfloor\log_2(2^p-1)\rfloor=p-1$.

La borne est atteinte pour une infinité de valeurs de $n$.

### Q17
> [!INDICATION]
> Écrire $n$ en binaire (bits de poids croissant, comme `binaire_inverse`). La suite contient les puissances $2,4,\dots,2^k$ (doublements) et, à chaque bit égal à 1, la somme partielle courante.

> [!INDICATION]
> Vérifier sur l'exemple $n=101$ de l'énoncé : bits $1,0,1,0,0,1,1$, sommes partielles $1,5,37,101$.

#### Solution
- $n=15=1+2+4+8$ : suite $(1,2,3,4,7,8,15)$, **longueur $7$** ;
- $n=16=2^4$ : suite $(1,2,4,8,16)$, **longueur $5$** ;
- $n=27=1+2+8+16$ : suite $(1,2,3,4,8,11,16,27)$, **longueur $8$** ;
- $n=125=1+4+8+16+32+64$ : suite $(1,2,4,5,8,13,16,29,32,61,64,125)$, **longueur $12$**.

### Q18
> [!INDICATION]
> Récursion : le premier élément de l'écriture binaire inverse est `n mod 2` ; on continue sur `n / 2`. Cas d'arrêt `n = 0` → liste vide.

#### Solution
```ocaml
let rec binaire_inverse n =
  if n = 0 then []
  else (n mod 2) :: binaire_inverse (n / 2)
```

Exemple : `binaire_inverse 101` renvoie `[1; 0; 1; 0; 0; 1; 1]`. Le dernier élément vaut toujours 1 pour $n\ge1$ (bit de poids fort).

### Q19
> [!INDICATION]
> Utiliser `binaire_inverse n`. Dérouler la boucle sur les bits de rang $\ge1$ en gardant deux accumulateurs : la puissance courante `p` (doublée à chaque rang) et la somme partielle `acc` (augmentée de `p` quand le bit vaut 1, et ajoutée à la suite).

> [!INDICATION]
> Attention au premier bit $c_0$ : la suite commence toujours par `[1]` ; si $c_0=1$, la somme partielle initiale vaut 1 (déjà présente), sinon elle vaut 0.

#### Solution
```ocaml
let par_decomposition_binaire n =
  let bits = binaire_inverse n in
  let k = longueur bits - 1 in
  let c0 = hd bits in
  let rec boucle reste j p acc suite =
    if j > k then suite
    else
      let suite = suite @ [p] in
      match reste with
      | [] -> suite
      | c :: r ->
          if c = 1 then
            if acc = 0 then boucle r (j + 1) (2 * p) p suite
            else boucle r (j + 1) (2 * p) (acc + p) (suite @ [acc + p])
          else boucle r (j + 1) (2 * p) acc suite
  in
  boucle (tl bits) 1 2 c0 [1]
```

Exemple : `par_decomposition_binaire 14` renvoie `[1; 2; 4; 6; 8; 14]`.

> [!PIEGE]
> Ne pas ajouter deux fois la même valeur : quand `acc = 0` et le bit vaut 1, la somme partielle devient $2^j$, qui vient d'être ajoutée comme puissance — on ne la rajoute pas.

### Q20
> [!INDICATION]
> Récurrence sur $k$ : passer de $3^k$ à $3^{k+1}$ en ajoutant deux éléments à la suite de $3^k$. Utiliser $3^{k+1}=2\cdot3^k+3^k$.

> [!INDICATION]
> Le dernier élément de la suite de $3^k$ est $3^k$ ; les deux nouveaux éléments sont $2\cdot3^k$ puis $3^{k+1}$, chacun somme de deux éléments déjà présents.

#### Solution
Si $S_k$ est une suite pour $3^k$ de longueur $2k+1$ et de dernier élément $3^k$, alors $S_k$ suivie de $2\cdot3^k$ et $3^{k+1}$ est une suite pour $3^{k+1}$, car $2\cdot3^k=3^k+3^k$ et $3^{k+1}=2\cdot3^k+3^k$. Longueur : $2k+1+2=2(k+1)+1$. Initialisation $S_0=(1)$ (longueur 1). Par récurrence, il existe une suite de longueur $2k+1$ pour $n=3^k$.

Pour $n=27=3^3$ : $S_3=(1,2,3,6,9,18,27)$, longueur $7=2\cdot3+1$ ; `par_division` donnait longueur $8$ (Q14) : la suite construite est strictement meilleure.

### Q21
> [!INDICATION]
> Traduire Q20 en Caml : `suite_3 0 = [1]` ; sinon, le dernier élément `m` de `suite_3 (k-1)` s'obtient par `hd (inverse s)` (fonction fournie `inverse`), et l'on concatène `[2*m; 3*m]`.

#### Solution
```ocaml
let rec suite_3 k =
  if k = 0 then [1]
  else
    let s = suite_3 (k - 1) in
    let m = hd (inverse s) in
    s @ [2 * m; 3 * m]
```

Exemple : `suite_3 3` renvoie `[1; 2; 3; 6; 9; 18; 27]`.

### Q22
> [!INDICATION]
> Même schéma que Q20, avec trois ajouts : $5^{k+1}=4\cdot5^k+5^k$, et $4m$ s'obtient depuis $m$ par deux doublements ($2m=m+m$, $4m=2m+2m$).

> [!INDICATION]
> Longueur : $3k+1$ pour $5^k$ ; vérifier sur $n=125=5^3$ et comparer à `par_division` (longueur 12, Q14).

#### Solution
Si $S_k$ est une suite pour $5^k$ de longueur $3k+1$ et de dernier élément $m=5^k$, alors $S_k$ suivie de $2m$, $4m$, $5m$ est une suite pour $5^{k+1}$ : $2m=m+m$, $4m=2m+2m$, $5m=4m+m$. Longueur : $3k+1+3=3(k+1)+1$. Initialisation $S_0=(1)$.

Pour $n=125=5^3$ : $(1,2,4,5,10,20,25,50,100,125)$, longueur $10=3\cdot3+1$ ; `par_division` donnait longueur $12$ (Q14) : la suite construite est strictement meilleure.

### Q23
> [!INDICATION]
> Construire « à la main » une suite courte pour $n=15$ : partir de $(1)$ et ajouter à chaque étape une somme de deux éléments déjà présents, strictement supérieure au dernier.

> [!INDICATION]
> Comparer la longueur obtenue (moins 1 = nombre de multiplications) à celles de Q14 et Q17 pour $n=15$. Que peut-on en déduire sur les deux algorithmes ?

#### Solution
La suite $(1,2,3,5,10,15)$ convient : $2=1+1$, $3=2+1$, $5=2+3$, $10=5+5$, $15=5+10$. Longueur $6$, soit $5$ multiplications. Or `par_division` et `par_decomposition_binaire` donnent tous deux des suites de longueur $7$ pour $n=15$ (Q14, Q17), soit $6$ multiplications. **Conclusion** : aucun des deux algorithmes étudiés n'est optimal en général.

### Q24
> [!INDICATION]
> Double balayage : pour `i` de 0 à `k-1`, pour `j` de `i` à `k-1`, tester si `t.(i) + t.(j) = t.(k)` ; renvoyer la première paire trouvée, dans l'ordre croissant.

> [!INDICATION]
> Le cas `i = j` est autorisé (exemple de l'énoncé : pour `k = 1`, renvoyer `[0; 0]`).

#### Solution
```ocaml
let chercher_indice t k =
  let valeur = t.(k) in
  let i_res = ref 0 in
  let j_res = ref 0 in
  let trouve = ref false in
  let i = ref 0 in
  while !i < k && !trouve = false do
    let j = ref !i in
    while !j < k && !trouve = false do
      if t.(!i) + t.(!j) = valeur then begin
        trouve := true;
        i_res := !i;
        j_res := !j
      end;
      j := !j + 1
    done;
    i := !i + 1
  done;
  [!i_res; !j_res]
```

Complexité : au plus $k(k+1)/2$ couples testés, donc

$$C(k)=O(k^2)$$

> [!METHODE]
> Comme le tableau est trié (suite croissante), on peut aussi faire une recherche à deux pointeurs (`i` qui monte, `j` qui descend) en $O(k)$ ; le double balayage en $O(k^2)$ suffit ici.

### Q25
> [!INDICATION]
> Mémoriser dans un vecteur `res` les valeurs $x^{T(k)}$ : `res.(0) <- x`, puis pour chaque `k`, retrouver les deux indices avec `chercher_indice t k` et poser `res.(k) <- res.(i) *. res.(j)`.

> [!INDICATION]
> Créer le vecteur avec `make_vect h 0.0` (ou `Array.make` en OCaml standard) ; renvoyer `res.(h-1)`.

#### Solution
```ocaml
let puissance x t =
  let h = vect_length t in
  let res = make_vect h 0.0 in
  res.(0) <- x;
  for k = 1 to h - 1 do
    let paire = chercher_indice t k in
    let i = hd paire in
    let j = hd (tl paire) in
    res.(k) <- res.(i) *. res.(j)
  done;
  res.(h - 1)
```

Complexité : $h-1$ appels à `chercher_indice`, chacun en $O(C(h))$, soit $O(h\,C(h))$ au total — $O(h^3)$ avec $C(k)=O(k^2)$ (et $O(h^2)$ si l'on prend la version à deux pointeurs de `chercher_indice`).

> [!PIEGE]
> `*.` (avec un point) est le produit des `float` ; ne pas utiliser `*` (produit des `int`). Le type de retour de `puissance` est `float`.

### Q26
> [!INDICATION]
> Énumération exhaustive en profondeur : une suite se prolonge par toute somme de deux de ses éléments, strictement supérieure au dernier élément et $\le n$ ; quand le dernier élément vaut $n$, la suite est complète.

> [!INDICATION]
> `suite_optimale` garde dans une référence la meilleure suite trouvée et lance `suite_optimale_rec` depuis `(1)` ; `suite_optimale_rec` est la fonction récursive d'exploration.

#### Solution
Principe : `suite_optimale n` initialise `meilleure := []` et appelle `suite_optimale_rec` sur la suite initiale `[1]` avec cette référence. `suite_optimale_rec` explore toutes les suites possibles : si le dernier élément vaut $n$, la suite est candidate (on met à jour `meilleure` si elle est plus courte) ; sinon, pour tout couple d'indices $(i,j)$, si $s=\text{suite}[i]+\text{suite}[j]$ vérifie $\text{dernier}<s\le n$, on explore `suite @ [s]`. Terminaison : le dernier élément croît strictement et reste $\le n$. Toutes les suites pour $n$ sont engendrées (c'est la définition même). Coût exponentiel en $n$.

### Q27
> [!INDICATION]
> Traduire le principe de Q26 : fonction auxiliaire `nieme` pour lire le $k$-ième élément d'une liste, récursion `suite_optimale_rec` sur la suite en cours, avec la référence `meilleure` en paramètre, boucles `for` sur les couples d'indices.

#### Solution
```ocaml
let rec nieme l k =
  if k = 0 then hd l
  else nieme (tl l) (k - 1)

let rec suite_optimale_rec n suite meilleure =
  let h = longueur suite in
  let dernier = nieme suite (h - 1) in
  if dernier = n then begin
    if !meilleure = [] || h < longueur !meilleure then
      meilleure := suite
  end
  else begin
    for i = 0 to h - 1 do
      for j = i to h - 1 do
        let s = nieme suite i + nieme suite j in
        if s > dernier && s <= n then
          suite_optimale_rec n (suite @ [s]) meilleure
      done
    done
  end

let suite_optimale n =
  let meilleure = ref [] in
  suite_optimale_rec n [1] meilleure;
  !meilleure
```

L'énoncé écrit « `suite_optimale_rec n` renvoie une liste » : on comprend que c'est `suite_optimale n` qui renvoie la suite, la fonction récursive recevant en plus la suite en cours de construction et la référence `meilleure`.

Exemple : `suite_optimale 15` renvoie une suite de longueur $6$, par exemple `[1; 2; 3; 5; 10; 15]` (Q23).

> [!PIEGE]
> Initialiser `meilleure` à `[]` (et tester `!meilleure = []`) et non à `[1]` : sinon aucune suite de longueur $\ge2$ ne serait jamais enregistrée.

## Bilan

**Méthodes à retenir**

- **Automates unaires** : un automate unaire déterministe émondé est un lasso (forme F) — Q9 ; lecture d'un lasso : période = longueur du circuit, rang = distance initial → final (Q2, Q6) ; un automate de la forme F reconnaît une union de progressions de même période portées par son circuit (Q7–Q8) ; déterminisation par les sous-ensembles (Q4).
- **Lemme clé (Q10)** : tout langage unaire rationnel infini contient $L(\mu,\nu)$ avec $\mu\ge1$, $\nu\ge0$. Conséquences : non-rationalité de $\{a^{u_n}\}$ à écarts strictement croissants (Q11, argument de l'écart $\le\mu$) et de $\{a^{n^2}\}$ (Q12, factorisation de $x_{k+1}^2-x_k^2$).
- **Chaînes de multiplications** : $\lceil\log_2 n\rceil\le m(n)\le 2\lfloor\log_2 n\rfloor$ (Q13, Q16) ; `par_division` atteint la borne haute sur les $n=2^p-1$ ; `par_decomposition_binaire` suit l'écriture binaire de $n$ (puissances de 2 + sommes partielles) ; suites ad hoc pour $3^k$ (longueur $2k+1$) et $5^k$ (longueur $3k+1$) ; aucun algorithme général étudié n'est optimal (Q23, $n=15$ en 5 multiplications).
- **Caml** : récursions sur listes (`::`, `@`, `longueur`, `inverse`, `hd`, `tl`), références (`ref`, `:=`, `!`), boucles `while`/`for`, vecteurs (`t.(k)`, `vect_length`, `make_vect`), produit de `float` (`*.`) ; double balayage en $O(k^2)$ (Q24), calcul de $x^n$ en $O(h\,C(h))$ (Q25), énumération exhaustive exponentielle (Q26–Q27).

**Pré-requis à revoir** : automates finis (déterminisation, émondage, langages rationnels), division euclidienne et parties entières, écriture binaire d'un entier, complexité (notations $O$), listes et vecteurs en Caml.

**Questions classiques transposables** : Q9–Q10 (lemme du lasso et progression contenue, base de nombreux exercices sur les langages unaires), Q11–Q12 (non-rationalité par écarts croissants ou carrés), Q13/Q16 (bornes $\log$ d'une chaîne de multiplications, exponentiation rapide), Q20/Q22 (suites ad hoc pour $a^k$ et $b^k$), Q24–Q25 (recherche d'indices dans un tableau trié, mémoïsation dans un vecteur), Q26–Q27 (backtracking exhaustif).