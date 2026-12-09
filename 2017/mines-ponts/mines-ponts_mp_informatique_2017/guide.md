# Mines-Ponts MP — Informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de la filière MP du concours Mines-Ponts 2017 (également posée au concours Centrale-Supélec cycle international, au concours Mines-Télécom et au concours commun TPE/EIVP) : **durée 3 h**, calculatrice et tout dispositif électronique interdits, **Caml seul langage de programmation autorisé** (les fonctions `empiler`, `depiler`, `longueur`, `inverse` sur les listes sont fournies ; sur les vecteurs, `vect_length` et l'accès `t.(k)`). L'énoncé fait 7 pages et comporte **27 questions** en deux parties.

- **Première partie — langages et automates (Q1–Q12)** : langages unaires $L(\alpha,\beta)=\{a^{k\alpha+\beta}\mid k\in\mathbb{N}\}$ sur l'alphabet $\{a\}$, automates finis unaires, automates « de la forme F » (un chemin initial puis un unique circuit), lemme de la progression contenue (Q10), et applications à la non-rationalité de $\{a^{u_n}\}$ (Q11) et $\{a^{n^2}\}$ (Q12). Notions mobilisées : déterminisation, automate émondé, chemins et circuits.
- **Seconde partie — algorithmique et programmation (Q13–Q27)** : calcul de $a^n$ dans un monoïde $(U,\times,e)$ en peu de multiplications ; « suites pour l'obtention de la puissance $n$ » ; algorithmes `par_division` et `par_decomposition_binaire` avec bornes en $\lfloor\log_2 n\rfloor$ ; suites ad hoc pour $n=3^k$ et $n=5^k$ ; programmation Caml (listes, vecteurs, références) ; énumération exhaustive d'une suite optimale.

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6 minutes par question. La partie I est théorique mais courte (Q1, Q9, Q10 sont des classiques de cours ; Q11–Q12 se résolvent en trois lignes une fois Q10 acquis). La partie II enchaîne calculs rapides (Q14, Q17, Q20, Q22, Q23) et écritures de fonctions Caml (Q15, Q18, Q19, Q21, Q24, Q25, Q27) : les questions de code rapportent vite si l'on écrit directement la récursion demandée. **Questions à ne pas manquer** : Q1, Q9, Q10, Q13 (cours), Q14 et Q17 (calculs mécaniques), Q15, Q18, Q19, Q21 (Caml directs), Q24–Q25 (tableaux), Q23 (contre-exemple chiffré).

**Limite de la source** : `sujet.txt` est une extraction texte du PDF sans OCR ; les dessins des automates $\mathcal{A}_\alpha$ (Q2) et $\mathcal{A}_\beta$ (Q3) sont des images dont seuls les états et leur disposition sont lisibles. Pour les questions qui s'y appuient (Q2 à Q5), la méthode de lecture est donnée et la réponse sous forme paramétrique ; aucune valeur non lisible n'est inventée (limite signalée dans la revue).

## Première partie — Langages et automates

Cette partie étudie les langages unaires rationnels « en lasso » : un automate unaire déterministe émondé n'est jamais qu'un chemin qui boucle sur lui-même (forme F), et un tel automate reconnaît exactement une union finie de progressions arithmèses de même période. C'est ce fait (Q9–Q10) qui fait tomber la non-rationalité de Q11–Q12.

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
> Sur le dessin, les cinq états $0,1,2,3,4$ sont alignés en chaîne ; l'arc de retour ferme un circuit du type $k\to\cdots\to4\to k$. Exprimer la longueur de ce circuit et la distance à l'état final en fonction de $k$.

#### Solution
Si l'arc de retour va de l'état $4$ vers l'état $k$ et si l'état final est l'état $4$, le circuit $k\to k+1\to\cdots\to4\to k$ comporte $5-k$ transitions et l'état final est à la distance $4$ de l'état initial, donc :

$$L(\mathcal{A}_\alpha)=L(5-k,\,4)$$

**Limite** : l'arc de retour et le double cercle de l'état final figurent sur une image non extraite en texte ; les valeurs numériques exactes du couple $(\alpha,\beta)$ ne sont pas lisibles dans la source texte et ne sont pas inventées ici (voir revue).

### Q3
> [!INDICATION]
> Deux branches partent de l'état initial : l'automate est non déterministe, et son langage est l'union des langages des deux branches.

> [!INDICATION]
> Chaque branche (une chaîne de trois transitions, refermée par un arc de retour sur la figure) est un lasso : appliquer la lecture de Q2 à chaque branche.

#### Solution
D'après le dessin, $\mathcal{A}_\beta$ a deux branches issues de l'état initial $0$ : $0\to1\to2\to3$ et $0\to4\to5\to6$. Il est non déterministe (deux transitions $a$ depuis $0$), ce qui est cohérent avec l'affirmation de l'énoncé : $\mathcal{A}_\beta$ n'est pas de la forme F. Si la branche haute a pour arc de retour $3\to u$ avec état final $3$, elle reconnaît $L(3-u,\,3)$ ; si la branche basse a pour arc $6\to v$ avec état final $6$, elle reconnaît $L(6-v,\,6)$. D'où :

$$L=L(3-u,\,3)\ \cup\ L(6-v,\,6)$$

**Limite** : arcs de retour et états finals non lisibles en texte → réponse paramétrique (voir revue).

### Q4
> [!INDICATION]
> Procédure de déterminisation : les états du nouvel automate sont des sous-ensembles d'états de l'ancien ; depuis un ensemble $S$, on lit $a$ vers l'ensemble de tous les successeurs des éléments de $S$.

> [!INDICATION]
> Construire les ensembles accessibles depuis $\{0\}$ étape par étape ; ne garder ensuite que les états co-accessibles vers un final (émondage).

#### Solution
On pose $\delta'(S,a)=\bigcup_{q\in S}\delta(q,a)$, état initial $\{0\}$, et états finals les sous-ensembles contenant un état final de $\mathcal{A}_\beta$. D'après la disposition des branches sur le dessin, les premiers ensembles accessibles sont $\{0\}\xrightarrow{a}\{1,4\}\xrightarrow{a}\{2,5\}\xrightarrow{a}\{3,6\}\xrightarrow{a}\cdots$, la suite du graphe dépendant des arcs de retour de la figure. Après émondage, l'énoncé annonce que l'automate obtenu est de la forme F : un lasso d'ensembles.

> [!METHODE]
> Déterminiser un automate unaire non déterministe se fait « en largeur » depuis $\{q_0\}$ : chaque nouvel ensemble engendre au plus un successeur, le graphe des parties est donc lui-même un lasso dès qu'il boucle.

### Q5
> [!INDICATION]
> $\mathcal{A}_\gamma$ est un lasso : soit $\mu$ la longueur de son circuit. Quels états du circuit sont finals, et à quelles distances de l'état initial ?

> [!INDICATION]
> Chaque état final du circuit à la distance $\nu_i$ contribue la progression $L(\mu,\nu_i)$ ; l'énoncé remarque que l'union de ces progressions se réduit à un seul $L(\mu,\nu)$.

#### Solution
Le langage reconnu par $\mathcal{A}_\gamma$ est l'union des $L(\mu,\nu_i)$ sur tous les états finals du circuit situés aux distances $\nu_i$ de l'état initial, union que l'énoncé dit égale à un seul langage $L(\mu,\nu)$. Les valeurs de $\mu$ et des $\nu_i$ se lisent sur le dessin de $\mathcal{A}_\gamma$ (image non lisible en texte — voir revue).

### Q6
> [!INDICATION]
> Forme F = un chemin suivi d'un circuit. Pour reconnaître $L(\alpha,\beta)$ : quelle longueur pour le chemin, quelle longueur pour le circuit, et où placer l'unique état final ?

#### Solution
On prend $\beta+\alpha$ états $q_0,\dots,q_{\beta+\alpha-1}$, les transitions $q_i\to q_{i+1}$ pour $0\le i<\beta+\alpha-1$, la transition de bouclage $q_{\beta+\alpha-1}\to q_\beta$, l'état initial $q_0$ et l'unique état final $q_\beta$ (ici $r=\beta$, $s=\beta+\alpha-1$ ; si $\beta=0$, le chemin est vide, $r=0$).

```text
q0 → q1 → … → qβ−1 → qβ → qβ+1 → … → qβ+α−1
                     ↑________________________|
        qβ = unique état final (double cercle)
```

Les chemins acceptés ont pour longueurs $\beta+k\alpha$, $k\in\mathbb{N}$ : c'est bien $L(\alpha,\beta)$.

### Q7
> [!INDICATION]
> Un automate de la forme F n'a qu'un seul circuit, donc une seule période $\mu$ : toutes les progressions qu'il reconnaît sont de la forme $L(\mu,\nu_i)$. Ramener $L(\alpha,\beta)$ et $L(\gamma,\delta)$ à une période commune.

> [!INDICATION]
> Période commune naturelle : $m=\operatorname{ppcm}(\alpha,\gamma)$. Quels rangs déclarer finals sur un circuit de $m$ états ?

#### Solution
Avec $m=\operatorname{ppcm}(\alpha,\gamma)$, on prend un circuit de $m$ états (chemin vide, $r=0$) et on déclare finals les états de rang $\nu$ tel que $\nu\equiv\beta+t\alpha\pmod m$ ou $\nu\equiv\delta+s\gamma\pmod m$. Cas usuel $\alpha=\gamma$ : un circuit de $\alpha$ états et deux finals aux rangs $\beta$ et $\delta$ :

```text
q0 → q1 → … → qα−1 ↺   (circuit de longueur α : qα−1 → q0)
états finals : qβ et qδ
```

### Q8
> [!INDICATION]
> S'inspirer de Q7 pour décrire l'automate. Pour l'égalité demandée : chercher deux progressions de même période dont l'union n'en fait qu'une — penser aux rangs congrus modulo la période.

#### Solution
(a) Circuit de longueur $m=\operatorname{ppcm}(\alpha,\gamma)$, états finals aux rangs congrus à $\beta+t\alpha$ et $\delta+s\gamma$ modulo $m$ (comme en Q7).

(b) Pour $\alpha\ge1$, $\beta\ge0$, $k\ge1$ :

$$L(\alpha,\beta)\ \cup\ L(\alpha,\beta+k\alpha)=L(\alpha,\beta)$$

car $\beta+k\alpha\equiv\beta\pmod\alpha$. Exemple numérique :

$$L(3,1)\ \cup\ L(3,4)=L(3,1)$$

### Q9
> [!INDICATION]
> Sur un alphabet à une lettre, un automate déterministe a au plus un successeur par état : le chemin partant de l'état initial est unique et finit par boucler (pigeonhole).

> [!INDICATION]
> L'automate étant émondé, tous ses états sont sur ce chemin bouclé : c'est la forme F. Pour l'infinité du langage : quels états finals peuvent être atteints une infinité de fois ?

#### Solution
Soit $\mathcal{A}$ déterministe émondé, de langage unaire infini. La suite $q_0,\delta(q_0,a),\delta^2(q_0,a),\dots$ est un chemin ; il existe $i<j$ avec $q_i=q_j$, les états $q_0,\dots,q_{j-1}$ étant distincts et $q_{j-1}\to q_i$. Par émondage, tout état est accessible depuis $q_0$, donc $\mathcal{A}$ est exactement le lasso $q_0\to\cdots\to q_{j-1}\to q_i$ : forme F avec $r=i$, $s=j-1$ (si $i=0$, $r=0$, chemin vide).

**CNS** : un automate de la forme F reconnaît un langage infini **ssi au moins un état final appartient au circuit** $q_r,\dots,q_s$. Les longueurs acceptées sont les distances de $q_0$ aux finals ; un final du chemin initial ne donne qu'un nombre fini de longueurs, tandis qu'un final $q_\nu$ du circuit donne toutes les longueurs $\nu+k(s-r+1)$, $k\in\mathbb{N}$.

> [!METHODE]
> Le « lemme du lasso » : sur un alphabet unaire, déterministe = au plus un chemin depuis l'état initial ; fini + infini ⇒ le chemin boucle et un final est sur la boucle.

### Q10
> [!INDICATION]
> Appliquer Q9 à un automate déterministe émondé de $L$, puis choisir un état final du circuit (il en existe un puisque $L$ est infini).

#### Solution
Soit $\mu=s-r+1\ge1$ la longueur du circuit et $q_\nu$ un état final du circuit, à la distance $\nu$ de $q_0$. Alors $a^{\nu+k\mu}\in L$ pour tout $k\in\mathbb{N}$, avec $\mu\ge1$ et $\nu\ge0$, donc :

$$\boxed{L(\mu,\nu)\subseteq L}$$

> [!METHODE]
> Q10 est le résultat central de la partie I : **tout langage unaire rationnel infini contient une progression arithmétique infinie**. C'est lui qui fait échouer Q11 et Q12.

### Q11
> [!INDICATION]
> Si $L$ était rationnel, Q10 fournirait $L(\mu,\nu)\subseteq L$. Comparer avec les écarts $d_n=u_{n+1}-u_n$, strictement croissants : au-delà d'un certain rang, tous les $d_n$ dépassent $\mu$.

> [!INDICATION]
> Prendre un élément de la progression $L(\mu,\nu)$ assez grand, et son successeur dans la progression : l'écart entre deux $u$ consécutifs entre eux est $\le\mu$, contradiction.

#### Solution
Supposons $L=\{a^{u_n}\}$ rationnel. Par Q10, $L(\mu,\nu)\subseteq L$ avec $\mu\ge1$. Les écarts $d_n=u_{n+1}-u_n\ge1$ sont strictement croissants, donc $d_n\ge d_0+n\to\infty$ : il existe $N$ tel que $d_n>\mu$ pour $n\ge N$. Comme $u_n\to\infty$, choisissons $k$ avec $u_p:=\nu+k\mu\ge u_N$, et soit $q>p$ tel que $u_q=\nu+(k+1)\mu=u_p+\mu$. Alors $u_{q-1}\ge u_p$, donc $d_{q-1}=u_q-u_{q-1}\le\mu$, contredisant $d_{q-1}>\mu$ (car $q-1\ge N$). **Conclusion** : $L$ n'est pas rationnel.

> [!PIEGE]
> Ne pas écrire « les écarts croissants interdisent toute progression » : une progression peut se cacher dans une suite à écarts croissants si on ne regarde pas les bons indices. L'argument décisif est l'inégalité $d_{q-1}\le\mu$ ci-dessus.

### Q12
> [!INDICATION]
> Si $L=\{a^{n^2}\}$ était rationnel, Q10 donnerait une infinité de carrés en progression arithmétique : $\nu+k\mu=x_k^2$. Écrire la différence de deux carrés consécutifs et factoriser.

#### Solution
Supposons $L$ rationnel. Par Q10, $\nu+k\mu=x_k^2$ pour tout $k$, avec $x_k\in\mathbb{N}$ strictement croissante et $x_k\to\infty$. Alors :

$$x_{k+1}^2-x_k^2=\mu$$

soit :

$$(x_{k+1}-x_k)(x_{k+1}+x_k)=\mu$$

Or $x_{k+1}-x_k\ge1$ et $x_{k+1}+x_k\to\infty$ : le membre de gauche tend vers $+\infty$, contradiction avec $\mu$ fixé. **Conclusion** : $L$ n'est pas rationnel.

## Seconde partie — Algorithmique et programmation (Caml)

Cette partie compte le nombre de multiplications nécessaires au calcul de $a^n$ dans un monoïde $(U,\times,e)$ quelconque : on définit des « suites pour l'obtenir de la puissance $n$ » (exposants croissants, chaque exposant somme de deux exposants précédents), on borne leur longueur par $\lceil\log_2 n\rceil\le\ell-1\le 2\lfloor\log_2 n\rfloor$, puis on programme en Caml.

**Rappel de cours.** $a^0=e$ et $a^n=a^{n-1}\times a$ ; par associativité, $a^n=a^i\times a^j$ dès que $i+j=n$. Une suite pour la puissance $n$ est une suite strictement croissante $(n_0,\dots,n_r)$ d'entiers avec $n_0=1$, $n_r=n$ et $n_k=n_i+n_j$ pour deux indices $i,j<k$ ; elle correspond à $r$ multiplications. En Caml : les listes se construisent par `x :: l` et `l1 @ l2`, la longueur fournie est `longueur`, l'inversion fournie est `inverse` ; les vecteurs s'accèdent par `t.(k)`, `vect_length t` donne leur taille, `make_vect h v` crée un vecteur de $h$ fois `v` (`Array.make` en OCaml standard) ; `ref`, `:=`, `!` servent aux références ; `*.` est le produit de deux `float`.

### Q13
> [!INDICATION]
> Après $k$ multiplications, quel exposant maximal peut-on avoir calculé ? Au mieux, chaque multiplication double cet exposant maximal.

> [!INDICATION]
> Pour la famille qui atteint exactement la borne : penser aux puissances de 2 (carrés successifs).

#### Solution
Notons $M_k$ l'exposant maximal calculable après $k$ multiplications : $M_0=1$ et $M_{k+1}\le 2M_k$ (un produit $a^i\times a^j$ avec $i,j\le M_k$ donne $i+j\le 2M_k$). Donc $M_k\le 2^k$. Pour obtenir $a^n$ il faut $n\le 2^k$, d'où $k\ge\log_2 n$, et comme $k$ est entier, $k\ge\lceil\log_2 n\rceil$ (donc a fortiori $k\ge\lfloor\log_2 n\rfloor$) :

$$k\ge\lceil\log_2 n\rceil$$

Pour $n=2^p$, la suite $(1,2,4,\dots,2^p)$ par carrés successifs a pour longueur $p+1$, soit exactement $p=\lfloor\log_2 n\rfloor=\lceil\log_2 n\rceil$ multiplications. La famille $n=2^p$ ($p\ge0$) est infinie et atteint exactement la borne.

> [!METHODE]
> Borne du « doublage » : toute chaîne de multiplications de $a^n$ vérifie $m\ge\lceil\log_2 n\rceil$ ; égalité seulement pour les $n=2^p$ (par unicité du chemin de doublage).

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
> `n / 2` est la division entière (floor) en Caml sur les `int` — c'est bien la partie entière par défaut demandée. Ne pas confondre avec la division réelle `/` des `float`.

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
> Écrire $n$ en binaire (bits de poids croissant, comme `binaire_inverse`). La suite contient les puissances $2,4,\dots,2^k$ (doublings) et, à chaque bit égal à 1, la somme partielle courante.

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
> Même schéma que Q20, avec trois ajouts : $5^{k+1}=4\cdot5^k+5^k$, et $4m$ s'obtient depuis $m$ par deux doublings ($2m=m+m$, $4m=2m+2m$).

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
  let val = t.(k) in
  let i_res = ref 0 in
  let j_res = ref 0 in
  let trouve = ref false in
  let i = ref 0 in
  while !i < k && !trouve = false do
    let j = ref !i in
    while !j < k && !trouve = false do
      if t.(!i) + t.(!j) = val then begin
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
> Traduire le principe de Q26 : fonction auxiliaire `nieme` pour lire le $k$-ième élément d'une liste, récursion `explore` avec la référence `meilleure`, boucles `for` sur les couples d'indices.

#### Solution
```ocaml
let rec nieme l k =
  if k = 0 then hd l
  else nieme (tl l) (k - 1)

let rec suite_optimale_rec n =
  let meilleure = ref [] in
  let rec explore suite =
    let h = longueur suite in
    let dernier = nieme suite (h - 1) in
    if dernier = n then begin
      if !meilleure = [] || longueur suite < longueur !meilleure then
        meilleure := suite
    end
    else begin
      for i = 0 to h - 1 do
        for j = i to h - 1 do
          let s = nieme suite i + nieme suite j in
          if s > dernier && s <= n then explore (suite @ [s])
        done
      done
    end
  in
  explore [1];
  !meilleure

let suite_optimale n = suite_optimale_rec n
```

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

**Questions classiques transposables** : Q9–Q10 (lemme du lasso et progression contenue, base de nombreux exercices sur les langages unaires), Q11–Q12 (non-rationalité par « gaps » croissants ou carrés), Q13/Q16 (bornes $\log$ d'une chaîne de multiplications, exponentiation rapide), Q20/Q22 (suites ad hoc pour $a^k$ et $b^k$), Q24–Q25 (recherche d'indices dans un tableau trié, mémoïsation dans un vecteur), Q26–Q27 (backtracking exhaustif).

**Limites** : les figures des automates $\mathcal{A}_\alpha$ (Q2) et $\mathcal{A}_\beta$ (Q3), donc aussi les valeurs exactes de Q4–Q5, ne sont pas lisibles dans l'extraction texte du sujet → méthodes et réponses paramétriques, aucune valeur inventée ; la revue détaille ces limites et les points à vérifier sur le PDF original.
