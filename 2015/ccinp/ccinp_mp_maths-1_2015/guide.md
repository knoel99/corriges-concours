# CCINP MP — Maths 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 1 (code MPMA102) du concours CCINP, filière MP, session 2015 : durée 4 heures, calculatrices interdites. Le sujet comporte **deux exercices et un problème indépendants**, soit 16 questions dans le texte extrait.

**Découpage et notions mobilisées** :

- **Exercice I (I.1)** : loi de Poisson, fonction génératrice $G_X(s) = \mathbb{E}(s^X)$, lecture de l'espérance et de la variance sur les dérivées de $G_X$ en 1 ;
- **Exercice II (II.1–II.3)** : série de fonctions $f_n(x) = e^{-nx} - 2e^{-2nx}$ sur $I = ]0,+\infty[$ — intégrabilité, convergence simple et séries géométriques, fonction somme, puis les théorèmes d'interversion somme/intégrale (convergence normale, domination) et leur **mise en défaut** ;
- **Problème (III.1–III.7)** : le théorème d'approximation de Weierstrass et ses hypothèses (segment, continuité, compacité) ; espaces normés, dimension finie, normes sur $\mathbb{R}[X]$ et non-équivalence en dimension infinie ; théorème des moments ; produit scalaire $L^2$ sur $\mathcal{C}([a,b])$ et décomposition orthogonale ; intégrales sur $[0,+\infty[$ à valeurs complexes, intégration par parties, changement de variable ; suite récurrente $u_{n+1} = g_x(u_n)$ et point fixe (préliminaire à une démonstration du théorème de Weierstrass via le théorème de Dini).

**Difficulté et gestion du temps** : compter environ 15–20 min pour l'Exercice I, 45 min pour l'Exercice II, le reste pour le problème. **Questions abordables à ne pas laisser passer** : I.1, II.1, II.3, III.1, III.2, III.3.a, III.4.a, III.6.a, III.7. Les questions III.3.b, III.4.b, III.5 et III.6.b–d demandent plus de recul (Weierstrass, fermeture, orthogonalité, partie imaginaire).

**Limite de la source** : le texte du sujet a été extrait du PDF sans OCR de la dernière page ; l'extraction s'arrête à la question III.7 (pied de page 3/4). La fin de la partie 3 (titre « Exemple via un théorème de Dini », annoncée par l'introduction : le théorème « sera démontré dans la dernière partie ») n'est pas présente dans le texte extrait : elle n'est pas traitée ici, et cette limite est signalée dans la revue.

**Rappels de cours utiles pour toute l'épreuve** : fonction génératrice $\mathbb{E}(X) = G_X'(1)$ et $V(X) = G_X''(1) + G_X'(1) - [G_X'(1)]^2$ ; convergence simple/normale d'une série de fonctions et théorèmes d'interversion (valables sous convergence normale ou domination, pas en général) ; théorème de Weierstrass (fonction continue sur un **segment**) ; en dimension finie toutes les normes sont équivalentes et tout sous-espace de dimension finie est fermé ; une fonction continue positive d'intégrale nulle sur un segment est nulle ; intégration par parties sur un intervalle non borné ; suite récurrente $u_{n+1} = g(u_n)$ avec $g$ croissante.

## Exercice I

### Q1
> [!INDICATION]
> Écrire la définition $G_X(s) = \mathbb{E}(s^X) = \sum s^k \mathbb{P}(X=k)$ et faire apparaître une série exponentielle.

> [!INDICATION]
> Pour l'espérance et la variance, dériver $G_X$ et évaluer en $s = 1$ ; penser à $\mathbb{E}(X(X-1)) = G_X''(1)$.

#### Solution

(I.1 — Soit $X \sim \mathcal{P}(\lambda)$, $\lambda > 0$.) Pour tout $s \in \mathbb{R}$, la fonction génératrice est $G_X(s) = \mathbb{E}(s^X) = \sum_{k=0}^{+\infty} s^k e^{-\lambda} \frac{\lambda^k}{k!}$. On reconnaît la série exponentielle :

$$
G_X(s) = e^{-\lambda} \sum_{k=0}^{+\infty} \frac{(\lambda s)^k}{k!}
$$

$$
\boxed{G_X(s) = e^{\lambda(s-1)}}
$$

$G_X$ est dérivable (série entière en $s$) :

$$
G_X'(s) = \lambda\, e^{\lambda(s-1)}
$$

$$
G_X''(s) = \lambda^2 e^{\lambda(s-1)}
$$

On lit les moments sur les dérivées en 1 : $\mathbb{E}(X) = G_X'(1)$ et $\mathbb{E}(X(X-1)) = G_X''(1)$, d'où $V(X) = G_X''(1) + G_X'(1) - [G_X'(1)]^2$. Ainsi

$$
\mathbb{E}(X) = G_X'(1)
$$

$$
\boxed{\mathbb{E}(X) = \lambda}
$$

$$
V(X) = \lambda^2 + \lambda - \lambda^2
$$

$$
\boxed{V(X) = \lambda}
$$

> [!METHODE]
> Pour toute variable aléatoire discrète, $\mathbb{E}(X) = G_X'(1)$ et $V(X) = G_X''(1) + G_X'(1) - [G_X'(1)]^2$ ; la fonction génératrice de $\mathcal{P}(\lambda)$ est $e^{\lambda(s-1)}$.

## Exercice II

**Rappel de cours** : une série de fonctions $\sum f_n$ converge simplement sur $I$ si pour chaque $x$ fixé la série numérique $\sum f_n(x)$ converge. Elle converge normalement si $\sum \sup_I |f_n|$ converge ; la convergence normale entraîne l'interversion somme/intégrale sur un intervalle où les $f_n$ sont intégrables, mais la réciproque est fausse. Ici les $f_n$ changent de signe (négatives au voisinage de 0, positives ensuite) : penser aux séries géométriques.

### Q2
> [!INDICATION]
> Intégrabilité de $f_n$ sur $]0,+\infty[$ : étudier séparément le voisinage de 0 (où $f_n$ a une limite finie) et l'infini (comparer à une exponentielle intégrable).

> [!INDICATION]
> Calculer l'intégrale de $e^{-nx}$ et celle de $2e^{-2nx}$ séparément, puis conclure pour la série des intégrales.

#### Solution

(II.1) Pour $n \geq 1$, $f_n$ est continue sur $I = ]0,+\infty[$. Au voisinage de $0$, $f_n(x) \to 1 - 2 = -1$ : $f_n$ est bornée au voisinage de $0$. À l'infini, $|f_n(x)| \leq e^{-nx} + 2e^{-2nx} \leq 3e^{-nx}$, et $e^{-nx}$ est intégrable sur $[1,+\infty[$. Les intégrales impropres convergent donc aux deux bornes : $f_n$ est intégrable sur $I$.

$$
\int_0^{+\infty} e^{-nx}\,dx = \frac{1}{n}
$$

$$
\int_0^{+\infty} 2e^{-2nx}\,dx = \frac{1}{n}
$$

Les deux intégrales valent $\frac{1}{n}$, donc

$$
\boxed{\int_0^{+\infty} f_n(x)\,dx = 0}
$$

$$
\boxed{\sum_{n=1}^{+\infty} \int_0^{+\infty} f_n(x)\,dx = 0}
$$

> [!METHODE]
> Primitive utile : $\int_0^{+\infty} e^{-ax}\,dx = \frac{1}{a}$ pour $a > 0$. Ici les deux termes se compensent exactement.

### Q3
> [!INDICATION]
> À $x$ fixé, poser $q = e^{-x}$ et reconnaître deux séries géométriques de raisons $q$ et $q^2$.

> [!INDICATION]
> Pour la somme, réduire au même dénominateur $(1-q)(1+q)$ ; pour l'intégrale de $S$, poser $u = e^x$ et décomposer en éléments simples.

#### Solution

(II.2) Soit $x > 0$ fixé et $q = e^{-x} \in ]0,1[$. Alors $f_n(x) = q^n - 2q^{2n}$, différence de deux séries géométriques de raisons $q$ et $q^2$ : la série $\sum f_n(x)$ converge, donc $\sum f_n$ converge simplement sur $I$, et

$$
S(x) = \sum_{n=1}^{+\infty} q^n - 2\sum_{n=1}^{+\infty} q^{2n}
$$

$$
S(x) = \frac{q}{1-q} - \frac{2q^2}{1-q^2}
$$

$$
S(x) = \frac{q(1+q) - 2q^2}{(1-q)(1+q)}
$$

$$
S(x) = \frac{q(1-q)}{(1-q)(1+q)}
$$

$$
\boxed{S(x) = \frac{q}{1+q}}
$$

$$
\boxed{S(x) = \frac{1}{1+e^x}}
$$

$S$ est continue sur $I$, tend vers $\frac{1}{2}$ en $0^+$ et est équivalente à $e^{-x}$ en $+\infty$ : elle est intégrable sur $I$. Par le changement de variable $u = e^x$ :

$$
\int_0^{+\infty} S(x)\,dx = \int_1^{+\infty} \frac{du}{u(1+u)}
$$

$$
\frac{1}{u(1+u)} = \frac{1}{u} - \frac{1}{1+u}
$$

$$
\int_1^{+\infty} \frac{du}{u(1+u)} = \left[\ln \frac{u}{1+u}\right]_1^{+\infty}
$$

$$
\boxed{\int_0^{+\infty} S(x)\,dx = \ln 2}
$$

En résumé (Q2 et Q3) :

$$
\boxed{\sum_{n=1}^{+\infty} \int_0^{+\infty} f_n(x)\,dx = 0}
$$

$$
\boxed{\int_0^{+\infty} S(x)\,dx = \ln 2}
$$

Les deux valeurs diffèrent : on ne peut pas intervertir somme et intégrale ici.

> [!PIEGE]
> Ne pas conclure à une interversion somme/intégrale : les résultats de II.1 et II.2 sont incompatibles, c'est précisément le contre-exemple demandé en II.3.

### Q4
> [!INDICATION]
> Série à termes positifs : raisonner par l'absurde en supposant qu'elle converge.

> [!INDICATION]
> Si elle convergeait, quel théorème permettrait d'intervertir somme et intégrale, et quelle contradiction avec II.1–II.2 en résulterait ?

#### Solution

(II.3) La série $\sum_{n \geq 1} \int_0^{+\infty} |f_n(x)|\,dx$ est à termes positifs. Si elle convergeait, la série $\sum |f_n|$ serait intégrable sur $I$ et le théorème de Fubini (convergence dominée) donnerait

$$
\int_0^{+\infty} S(x)\,dx = \sum_{n=1}^{+\infty} \int_0^{+\infty} f_n(x)\,dx
$$

ce qui contredit Q2–Q3 ($0 \neq \ln 2$). Donc

$$
\boxed{\sum_{n=1}^{+\infty} \int_0^{+\infty} |f_n(x)|\,dx = +\infty}
$$

La série diverge. (Aucun calcul n'était demandé ; on peut vérifier a posteriori que $\int_0^{+\infty} |f_n| = \frac{1}{2n}$, série harmonique divergente.)

> [!METHODE]
> En l'absence de convergence normale (ou de domination), l'interversion somme/intégrale peut être fausse : II.2–II.3 en sont le contre-exemple classique. Le signe changeant de $f_n$ (négative près de 0, positive au-delà de $\frac{\ln 2}{n}$) explique que $\int |f_n| > 0$ alors que $\int f_n = 0$.

## Problème — Partie 1 : Exemples et contre-exemples

**Rappel de cours** : le théorème de Weierstrass s'énonce sur un **segment** $[a,b]$ : toute fonction continue sur $[a,b]$ est limite uniforme de polynômes. Sur un intervalle non compact, ou pour une fonction sans prolongement continu aux bornes, l'énoncé tombe. Un sous-espace de dimension finie d'un espace normé est toujours fermé (complétude + équivalence des normes en dimension finie). Sur $\mathbb{R}[X]$ (dimension infinie), deux normes peuvent ne pas être équivalentes.

### Q5
> [!INDICATION]
> Que vaut $h(x) = 1/x$ quand $x \to 0^+$ ? Une limite uniforme de fonctions bornées sur $]0,1]$ est bornée.

> [!INDICATION]
> Un polynôme est une fonction continue sur $[0,1]$, donc bornée sur $]0,1]$ ; conclure par l'absurde.

#### Solution

(III.1) Raisonnons par l'absurde : si des polynômes $P_n$ convergeaient uniformément vers $h : x \mapsto \frac{1}{x}$ sur $]0,1]$, alors pour $n$ assez grand on aurait $\|h - P_n\|_{\infty,\,]0,1]} \leq 1$. Chaque $P_n$ étant continue sur $[0,1]$, elle y est bornée, disons $|P_n| \leq M$ sur $]0,1]$ ; on en déduirait $|h(x)| \leq M + 1$ pour tout $x \in ]0,1]$, absurde car $h(x) \to +\infty$ quand $x \to 0^+$.

$$
\boxed{h \text{ n'est pas limite uniforme de polynômes sur } ]0,1]}
$$

Analyse au regard du théorème de Weierstrass : celui-ci s'énonce sur un segment $[a,b]$ (compact) ; ici $]0,1]$ n'est pas compact et $h$, bien que continue sur $]0,1]$, n'admet aucun prolongement continu à $[0,1]$. L'hypothèse de compacité est donc essentielle.

> [!METHODE]
> Critère pratique : pour qu'une fonction soit limite uniforme de polynômes sur un intervalle $J$, il faut au moins qu'elle soit bornée sur $J$ et qu'elle admette un prolongement continu à l'adhérence de $J$ (nécessaire, pas suffisant en général).

### Q6
> [!INDICATION]
> Quelle est la dimension de $P_N$, espace des polynômes de degré $\leq N$ ? Que sait-on des sous-espaces de dimension finie d'un espace normé ?

> [!INDICATION]
> En dimension finie, toutes les normes sont équivalentes ; en déduire que $P_N$ est complet, puis fermé.

#### Solution

(III.2) $P_N$ est un sous-espace vectoriel de $\mathcal{C}([a,b],\mathbb{R})$, engendré par la famille libre $(x \mapsto x^k)_{0 \leq k \leq N}$ : $\dim P_N = N+1 < +\infty$. Tout sous-espace de dimension finie d'un espace normé est complet (en dimension finie, toutes les normes sont équivalentes), donc fermé dans $\mathcal{C}([a,b],\mathbb{R})$ muni de la norme de la convergence uniforme.

$$
\boxed{P_N \text{ est une partie fermée de } \mathcal{C}([a,b],\mathbb{R})}
$$

Conséquence : une fonction qui est limite uniforme sur $[a,b]$ d'une suite de polynômes de degré inférieur ou égal à un entier $N$ fixé est elle-même un polynôme de degré $\leq N$. **Piège** : si le degré des polynômes n'est pas borné (suite quelconque de polynômes), la limite peut être n'importe quelle fonction continue (Weierstrass) — ce n'est plus un polynôme en général.

### Q7
> [!INDICATION]
> Vérifier les trois axiomes d'une norme ; le point délicat est la séparation : que dire d'un polynôme nul sur $[-2,-1]$ ?

#### Solution

(III.3.a) Posons $N_1(P) = \sup_{x \in [-2,-1]} |P(x)|$. On a $N_1(P) \geq 0$, et si $N_1(P) = 0$ alors $P(x) = 0$ pour tout $x \in [-2,-1]$ ; comme $[-2,-1]$ est infini et qu'un polynôme non nul n'a qu'un nombre fini de racines, $P = 0$. De plus $N_1(\lambda P) = |\lambda|\,N_1(P)$ et, de $|P+Q| \leq |P| + |Q|$, on déduit $N_1(P+Q) \leq N_1(P) + N_1(Q)$ par passage au sup.

$$
\boxed{N_1 \text{ est une norme sur } \mathbb{R}[X]}
$$

($N_2$ est une norme par le même argument sur $[1,2]$.)

> [!PIEGE]
> La séparation utilise le fait que le segment de définition est **infini** : un polynôme nul sur une infinité de points est nul. Sur un ensemble fini, ce ne serait plus une norme.

### Q8
> [!INDICATION]
> Vérifier les raccords en $-1$ et en $1$ pour la continuité de $f$ sur $[-2,2]$, puis appliquer le théorème de Weierstrass pour l'existence de $(P_n)$.

> [!INDICATION]
> Sur $[-2,-1]$, $f$ égale $x^2$ : majorer $N_1(P_n - X^2)$ par la norme uniforme de $P_n - f$ sur $[-2,2]$. Faire de même sur $[1,2]$ avec $x^3$ et $N_2$.

> [!INDICATION]
> Conclure : la même suite a deux limites distinctes selon la norme. Que peut-on en dire sur l'équivalence de $N_1$ et $N_2$ sur $\mathbb{R}[X]$ ?

#### Solution

(III.3.b) Raccords : en $-1$, $x^2$ vaut $1$ et $f(-1) = 1$ ; en $1$, $f(1) = 1$ et $x^3$ vaut $1$. La fonction $f$ est donc continue sur $[-2,2]$. Son graphe est constitué de l'arc de parabole $y = x^2$ sur $[-2,-1]$, du segment horizontal $y = 1$ sur $[-1,1]$, et de l'arc de cubique $y = x^3$ sur $[1,2]$ :

```text
 y
 8 |                                        * (2, 8)
   |                                    _-'
 4 | * (-2, 4)                    _--'
   |   \                    _--'
 1 |    * (-1, 1) ----------* (1, 1)
   |                          \
 0 +----+------+--------------+-----+----> x
       -2     -1              1     2
```

D'après le théorème de Weierstrass appliqué à $f$ continue sur le segment $[-2,2]$, il existe une suite de polynômes $(P_n)$ convergeant uniformément vers $f$ sur $[-2,2]$. Sur $[-2,-1]$, $f(x) = x^2$, donc

$$
N_1(P_n - X^2) = \sup_{x \in [-2,-1]} |P_n(x) - x^2|
$$

$$
N_1(P_n - X^2) \leq \sup_{x \in [-2,2]} |P_n(x) - f(x)|
$$

$$
\sup_{x \in [-2,2]} |P_n(x) - f(x)| \xrightarrow[n \to \infty]{} 0
$$

$$
\boxed{(P_n) \text{ converge vers } X^2 \text{ dans } (\mathbb{R}[X], N_1)}
$$

Sur $[1,2]$, $f(x) = x^3$, donc

$$
N_2(P_n - X^3) = \sup_{x \in [1,2]} |P_n(x) - x^3|
$$

$$
N_2(P_n - X^3) \leq \sup_{x \in [-2,2]} |P_n(x) - f(x)|
$$

$$
\boxed{(P_n) \text{ converge vers } X^3 \text{ dans } (\mathbb{R}[X], N_2)}
$$

La même suite admet ainsi deux limites distinctes selon la norme choisie : sur l'espace de dimension infinie $\mathbb{R}[X]$, les normes $N_1$ et $N_2$ ne sont pas équivalentes (deux normes équivalentes auraient même limite). On identifie polynôme et fonction polynomiale associée, ce qui permet d'écrire $X^2$ et $X^3$ comme éléments de $\mathbb{R}[X]$.

> [!METHODE]
> Pour étudier la limite d'une suite de polynômes sous une norme sup sur un segment $J$, comparer d'abord à la norme uniforme sur un segment plus grand où la limite est connue (ici $[-2,2]$ avec $f$).

## Problème — Partie 2 : Application, un théorème des moments

**Rappel de cours** : le moment d'ordre $k$ de $f$ sur $[a,b]$ est $\int_a^b x^k f(x)\,dx$. Théorème de Weierstrass : les polynômes sont denses dans $\mathcal{C}([a,b])$ pour la norme uniforme. Si $g_n \to g$ uniformément sur $I$ et $f$ est bornée sur $I$, alors $f g_n \to f g$ uniformément (résultat admis par l'énoncé). Sur un segment, une fonction continue positive d'intégrale nulle est identiquement nulle. Dans un espace préhilbertien, la décomposition $E = F \oplus F^\perp$ exige $F$ fermé (et l'espace complet).

### Q9
> [!INDICATION]
> Décomposer $P$ sur la base $(X^k)$ et utiliser la linéarité de l'intégrale ; chaque moment est nul par hypothèse.

#### Solution

(III.4.a) Si $P = \sum_{k=0}^{d} a_k X^k$, la linéarité de l'intégrale donne

$$
\int_a^b P(x) f(x)\,dx = \sum_{k=0}^{d} a_k \int_a^b x^k f(x)\,dx
$$

et chaque moment $\int_a^b x^k f(x)\,dx$ est nul par hypothèse, donc

$$
\boxed{\int_a^b P(x) f(x)\,dx = 0}
$$

### Q10
> [!INDICATION]
> Approcher $f$ uniformément par des polynômes $g_n$ (Weierstrass) ; utiliser le résultat admis sur le produit par la fonction bornée $f$ : $f g_n \to f^2$ uniformément.

> [!INDICATION]
> Intervertir limite et intégrale (convergence uniforme sur un segment), utiliser III.4.a, et conclure sur $\int f^2 = 0$ avec $f^2$ continue positive.

#### Solution

(III.4.b) $f$ est continue sur le segment $[a,b]$, donc bornée. Par le théorème de Weierstrass, il existe une suite de polynômes $(g_n)$ convergeant uniformément vers $f$ sur $[a,b]$. D'après le résultat admis, $f g_n \to f^2$ uniformément sur $[a,b]$ ; la convergence uniforme autorise l'interversion limite/intégrale :

$$
\int_a^b f(x)^2\,dx = \lim_{n \to \infty} \int_a^b f(x) g_n(x)\,dx
$$

Or chaque $g_n$ est un polynôme, donc $\int_a^b f g_n = 0$ d'après Q9. Ainsi

$$
\boxed{\int_a^b f(x)^2\,dx = 0}
$$

La fonction $f^2$ étant continue et positive sur $[a,b]$, une intégrale nulle force $f^2 = 0$ sur $[a,b]$, puis

$$
\boxed{f = 0 \text{ sur } [a,b]}
$$

> [!METHODE]
> Argument standard du « théorème des moments » : moments tous nuls ⇒ intégrale contre tout polynôme nulle ⇒ par densité uniforme (Weierstrass) intégrale de $f^2$ nulle ⇒ $f = 0$. La compacité du segment est cruciale (comparer avec III.6.c–d sur $[0,+\infty[$).

### Q11
> [!INDICATION]
> Caractériser $F^\perp$ en prenant $P = X^k$ : ce sont les fonctions continues dont tous les moments sont nuls ; conclure avec III.4.b.

> [!INDICATION]
> $E = F \oplus F^\perp$ équivaudrait à $E = F$ ; exhiber une fonction continue sur $[a,b]$ qui n'est pas un polynôme.

#### Solution

(III.5) Par définition,

$$
F^\perp = \left\{ g \in E : \forall P \in F,\ \int_a^b g(x) P(x)\,dx = 0 \right\}
$$

En prenant $P = X^k$ pour tout $k \in \mathbb{N}$, $F^\perp$ est l'ensemble des fonctions continues sur $[a,b]$ dont tous les moments sont nuls ; d'après Q10, une telle fonction est nulle :

$$
\boxed{F^\perp = \{0\}}
$$

Si l'on avait $E = F \oplus F^\perp$, on aurait $E = F$ : toute fonction continue sur $[a,b]$ serait un polynôme, ce qui est faux (par exemple $x \mapsto e^x$ est continue et n'est pas un polynôme). Donc

$$
\boxed{E \neq F \oplus F^\perp}
$$

> [!PIEGE]
> Le produit scalaire $(f|g) = \int_a^b fg$ est bien défini positif sur $E = \mathcal{C}([a,b])$ (intégrale nulle d'une fonction continue positive ⇒ fonction nulle), mais $E$ n'est **pas complet** pour la norme $L^2$ associée : c'est un espace préhilbertien. Le théorème de projection orthogonale ne s'applique pas ; $F$ est dense dans $E$ (Weierstrass) mais non fermé, et $F^\perp = \{0\}$.

### Q12
> [!INDICATION]
> Existence de $I_n$ : majorer $|x^n e^{-(1-i)x}|$ par $x^n e^{-x}$ (car $|e^{ix}| = 1$) et conclure par comparaison avec une intégrale convergente.

> [!INDICATION]
> Intégration par parties avec $u = x^{n+1}$ et $dv = e^{-(1-i)x}dx$ ; vérifier que le crochet est nul aux deux bornes. Initialiser avec $I_0$.

#### Solution

(III.6.a) Existence : $|x^n e^{-(1-i)x}| = x^n e^{-x}$ puisque $|e^{ix}| = 1$ ; or $x \mapsto x^n e^{-x}$ est continue sur $[0,+\infty[$ et dominée par $C e^{-x/2}$ à l'infini, donc intégrable sur $[0,+\infty[$. Par comparaison, l'intégrale définissant $I_n$ est absolument convergente.

Relation de récurrence par intégration par parties ($u = x^{n+1}$, $dv = e^{-(1-i)x} dx$) ; le crochet $\left[-\frac{x^{n+1}}{1-i} e^{-(1-i)x}\right]_0^{+\infty}$ est nul aux deux bornes, donc

$$
I_{n+1} = \frac{n+1}{1-i}\, I_n
$$

Initialisation :

$$
I_0 = \int_0^{+\infty} e^{-(1-i)x}\,dx
$$

$$
I_0 = \frac{1}{1-i}
$$

Par récurrence, pour tout $n \in \mathbb{N}$ :

$$
\boxed{I_n = \frac{n!}{(1-i)^{n+1}}}
$$

> [!METHODE]
> Formule générale à retenir : pour $\operatorname{Re}(a) > 0$, $\int_0^{+\infty} x^n e^{-ax}\,dx = \frac{n!}{a^{n+1}}$ (par récurrence sur $n$ via une intégration par parties).

### Q13
> [!INDICATION]
> Évaluer $I_{4k+3}$ avec III.6.a ; calculer $(1-i)^2$ puis $(1-i)^4$.

> [!INDICATION]
> Si $(1-i)^{4k+4}$ est réel, que vaut la partie imaginaire de $I_{4k+3}$ ? L'exprimer comme une intégrale faisant intervenir $x^{4k} e^{-x} x^3 \sin x$.

#### Solution

(III.6.b) Soit $k \in \mathbb{N}$. D'après Q12,

$$
I_{4k+3} = \frac{(4k+3)!}{(1-i)^{4k+4}}
$$

Or

$$
(1-i)^2 = -2i
$$

$$
(1-i)^4 = -4
$$

Donc $(1-i)^{4k+4} = \left((1-i)^4\right)^{k+1} = (-4)^{k+1} \in \mathbb{R}$.

Ainsi $I_{4k+3}$ est réel, donc sa partie imaginaire est nulle :

$$
\operatorname{Im} I_{4k+3} = \int_0^{+\infty} x^{4k+3} e^{-x} \sin x\,dx
$$

$$
\boxed{\int_0^{+\infty} x^{4k} e^{-x} x^3 \sin x\,dx = 0}
$$

pour tout $k \in \mathbb{N}$.

> [!METHODE]
> Astuce : pour faire apparaître une intégrale réelle nulle, prendre la partie imaginaire d'une intégrale complexe dont le résultat est réel — ici grâce à $(1-i)^4 = -4$. L'exposant $4k+3$ est choisi pour que $(1-i)^{4k+4}$ soit réel.

### Q14
> [!INDICATION]
> Chercher $f$ sous la forme $e^{-\varphi(u)} \sin(\varphi(u))$ avec un changement de variable $x = \varphi(u)$ ramenant les moments $\int u^k f(u)\,du$ à l'intégrale de III.6.b.

> [!INDICATION]
> Le changement $x = u^{1/4}$ convient : $du = 4x^3 dx$ fait apparaître $x^{4k+3}$, exactement l'exposant de III.6.b.

#### Solution

(III.6.c) Posons, pour $u \in [0,+\infty[$,

$$
f(u) = e^{-u^{1/4}} \sin(u^{1/4})
$$

$f$ est continue sur $[0,+\infty[$ (composée de fonctions continues) et non nulle : par exemple $f((\pi/2)^4) = e^{-\pi/2} \neq 0$. Soit $k \in \mathbb{N}$ ; le changement de variable $x = u^{1/4}$ (soit $u = x^4$, $du = 4x^3\,dx$) donne

$$
\int_0^{+\infty} u^k f(u)\,du = \int_0^{+\infty} x^{4k} e^{-x} \sin x \cdot 4x^3\,dx
$$

$$
\int_0^{+\infty} u^k f(u)\,du = 4\int_0^{+\infty} x^{4k+3} e^{-x} \sin x\,dx
$$

D'après Q13, pour tout $k \in \mathbb{N}$ :

$$
\boxed{\int_0^{+\infty} u^k f(u)\,du = 0}
$$

Ainsi $f$ est continue, non nulle, et tous ses moments sont nuls.

> [!PIEGE]
> Vérifier la continuité en $0$ ($u^{1/4}$ est continue en $0^+$) et la non-nullité (exhiber une valeur non nulle). C'est le changement de variable en $x = u^{1/4}$ qui transforme « pour tout $k$ » en « exposants $4k+3$ ».

### Q15
> [!INDICATION]
> Raisonnement par l'absurde : si $P_n \to f$ uniformément sur $[0,+\infty[$, que peut-on dire de $P_n$ à partir d'un certain rang ($f$ est bornée) ?

> [!INDICATION]
> Un polynôme borné sur $[0,+\infty[$ est constant ; en déduire que $f$ serait constante, et trouver la contradiction.

#### Solution

(III.6.d) Raisonnons par l'absurde : supposons qu'il existe une suite de polynômes $(P_n)$ convergeant uniformément vers $f$ sur $[0,+\infty[$. Comme $|f(u)| \leq e^{-u^{1/4}} \leq 1$, $f$ est bornée sur $[0,+\infty[$ ; pour $n$ assez grand, $\|P_n - f\|_\infty \leq 1$, donc $P_n$ est bornée sur $[0,+\infty[$. Un polynôme borné sur $[0,+\infty[$ est constant. À partir d'un certain rang, $P_n = c_n$ est donc constante, et la limite uniforme $f$ serait constante — absurde, car $f(0) = 0$ et $f((\pi/2)^4) = e^{-\pi/2} \neq 0$.

$$
\boxed{f \text{ n'est pas limite uniforme de polynômes sur } [0,+\infty[}
$$

C'est cohérent avec Weierstrass : $[0,+\infty[$ n'est pas compact. (Le théorème des moments tombe aussi en défaut sur cet intervalle, comme le montre Q14.)

> [!METHODE]
> Sur un intervalle non borné, une limite uniforme de polynômes qui est bornée est nécessairement constante : les seuls polynômes bornés sur $[0,+\infty[$ sont les constantes. C'est l'obstruction qui fait que Weierstrass exige un segment.

## Problème — Partie 3 : Exemple via un théorème de Dini

**Rappel de cours** : pour une suite récurrente $u_{n+1} = g(u_n)$ avec $g$ continue et croissante sur un intervalle stable $I$, si $u_0 \in I$ et si $g(t) - t$ garde un signe constant sur $I$, la suite est monotone et bornée, donc convergente, et sa limite est un point fixe de $g$. Le théorème de Dini (admis, page suivante du sujet original) dira que si une suite de fonctions continues croît simplement vers une fonction continue sur un segment, la convergence est uniforme.

### Q16
> [!INDICATION]
> Étudier $g_x$ sur $I = ]-\infty, \sqrt{x}]$ : signe de $g_x(t) - t$, monotonie de $g_x$ (dérivée $1 - t$), image du point $\sqrt{x}$.

> [!INDICATION]
> Montrer par récurrence que la suite reste dans $I$, est croissante et majorée par $\sqrt{x}$ ; conclure sur la convergence.

> [!INDICATION]
> Passer à la limite dans la relation de récurrence : la limite $\ell$ vérifie $\ell = g_x(\ell)$ ; résoudre et retenir la racine positive.

#### Solution

(III.7) Soit $x \in [0,1]$ et $I = ]-\infty, \sqrt{x}]$. Sur $I$ :

$$
g_x(t) - t = \frac{x - t^2}{2} \geq 0
$$

et $g_x$ est croissante sur $I$, car $g_x'(t) = 1 - t \geq 0$ pour $t \leq \sqrt{x} \leq 1$. De plus

$$
g_x(\sqrt{x}) = \sqrt{x} + \frac{x - x}{2}
$$

$$
g_x(\sqrt{x}) = \sqrt{x}
$$

donc $g_x(I) \subset I$. Montrons par récurrence que $u_n \in I$ et $u_{n+1} \geq u_n$ : $u_0 = 0 \in I$ ; si $u_n \in I$, alors $u_{n+1} = g_x(u_n) \in g_x(I) \subset I$ et

$$
u_{n+1} - u_n = \frac{x - u_n^2}{2} \geq 0
$$

La suite $(u_n)$ est donc croissante et majorée par $\sqrt{x}$ : elle converge vers une limite $\ell \in [0, \sqrt{x}]$. En passant à la limite dans la relation de récurrence :

$$
\ell = \ell + \frac{x - \ell^2}{2}
$$

$$
\ell^2 = x
$$

Comme $\ell \geq 0$, on retient la racine positive ; pour tout $x \in [0,1]$ :

$$
\boxed{\lim_{n \to \infty} u_n = \sqrt{x}}
$$

(Chaque $u_n$ est un polynôme en $x$ : $u_1 = \frac{x}{2}$, $u_2 = x - \frac{x^2}{8}$, etc. — ce qui prépare l'approximation uniforme de $\sqrt{x}$ par des polynômes sur $[0,1]$.)

> [!METHODE]
> Suite récurrente $u_{n+1} = g(u_n)$ avec $g$ croissante sur un intervalle stable : la suite est monotone (signe de $g(t) - t$) et bornée, donc convergente vers un point fixe de $g$. C'est la méthode de Héron pour $\sqrt{x}$.

> [!PIEGE]
> Ne pas oublier de justifier que la suite reste dans le domaine où $g_x$ est définie et croissante ; le point fixe $-\sqrt{x}$ est à écarter car la suite est positive.

## Bilan

**Méthodes à retenir** :

- **Loi de Poisson** : $G_X(s) = e^{\lambda(s-1)}$, $\mathbb{E}(X) = G_X'(1) = \lambda$, $V(X) = G_X''(1) + G_X'(1) - [G_X'(1)]^2 = \lambda$ (Q1).
- **Séries de fonctions** : convergence simple par séries géométriques ($q = e^{-x}$) ; somme $S(x) = \frac{1}{1+e^x}$, $\int S = \ln 2$ ; l'interversion somme/intégrale échoue car $\sum \int |f_n| = +\infty$ — règle : exiger la convergence normale ou une domination (Q2–Q4).
- **Weierstrass et compacité** : le théorème exige un segment ; $1/x$ sur $]0,1]$ en est le contre-exemple ; un polynôme borné sur $[0,+\infty[$ est constant, donc aucune approximation uniforme de $f(u) = e^{-u^{1/4}}\sin(u^{1/4})$ sur $[0,+\infty[$ (Q5, Q15).
- **Espaces normés** : $P_N$ est fermé (dimension finie $N+1$) ; sur $\mathbb{R}[X]$, $N_1$ et $N_2$ ne sont pas équivalentes et la même suite converge vers $X^2$ ($N_1$) et $X^3$ ($N_2$) (Q6–Q8).
- **Théorème des moments** : moments nuls ⇒ $\int P f = 0$ pour tout polynôme ⇒ (Weierstrass) $\int f^2 = 0$ ⇒ $f = 0$ sur $[a,b]$ ; dans $\mathcal{C}([a,b])$ préhilbertien $L^2$, $F^\perp = \{0\}$ mais $E \neq F \oplus F^\perp$ (Q9–Q11).
- **Intégrales complexes et changement de variable** : $I_n = \frac{n!}{(1-i)^{n+1}}$ ; $(1-i)^4 = -4$ réel ⇒ $\int_0^{+\infty} x^{4k} e^{-x} x^3 \sin x\,dx = 0$ ; $x = u^{1/4}$ donne une fonction continue non nulle à moments tous nuls sur $[0,+\infty[$ (Q12–Q14).
- **Suites récurrentes** : $u_{n+1} = g_x(u_n)$, $g_x$ croissante sur $]-\infty,\sqrt{x}]$ stable ⇒ suite croissante majorée par $\sqrt{x}$, de limite $\sqrt{x}$ ; chaque $u_n$ est un polynôme en $x$ (Q16).

**Pré-requis à revoir** : fonction génératrice et moments ; convergence simple/normale et théorèmes d'interversion ; théorème de Weierstrass et compacité ; normes, dimension finie, équivalence des normes ; produit scalaire et projection orthogonale (Hilbert) ; intégration par parties sur $[0,+\infty[$, changements de variable ; suites récurrentes et points fixes.

**Questions classiques transposables à d'autres sujets** : Q1 (fonction génératrice de Poisson) ; Q2–Q4 (série de fonctions, interversion en défaut, contre-exemple de non-convergence normale) ; Q5 (Weierstrass sur un non-compact) ; Q6 (fermeture de $P_N$) ; Q8 (limite dépendant de la norme) ; Q10 (théorème des moments) ; Q12–Q14 (intégrale de Laplace complexe, moments nuls sur $[0,+\infty[$) ; Q15 (polynôme borné ⇒ constant) ; Q16 (Héron, point fixe).

**Limites** : l'extraction texte du sujet s'arrête à la question III.7 (pied de page 3/4) ; la fin de la partie 3 (application du théorème de Dini et démonstration du théorème de Weierstrass, annoncée par le titre de la partie et l'introduction) n'est pas dans le texte extrait et n'est pas traitée — voir la revue.
