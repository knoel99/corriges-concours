# CCINP MP — Maths 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 1 (code MPMA102) du concours CCINP, filière MP, session 2015 : durée 4 heures, calculatrices interdites. Le sujet comporte deux exercices et un problème indépendants :

- **Exercice I** : fonction génératrice d'une loi de Poisson, espérance et variance ;
- **Exercice II** : série de fonctions $f_n(x) = e^{-nx} - 2e^{-2nx}$ sur $I = ]0,+\infty[$ — intégrabilité, intégrales, convergence simple, fonction somme, et un contre-exemple à l'interversion somme/intégrale ;
- **Problème** : autour du théorème d'approximation de Weierstrass — contre-exemple sur un ouvert (III.1), fermeture de $P_N$ et dépendance de la limite selon la norme (III.2, III.3), théorème des moments (III.4, III.5), moments sur $[0,+\infty[$ et changement de variable (III.6), puis suite récurrente $u_{n+1} = u_n + \frac{1}{2}(x - u_n^2)$ préliminaire à la démonstration du théorème de Weierstrass par le théorème de Dini (III.7).

**Limite de la source** : le texte du sujet a été extrait du PDF ; l'extraction s'arrête à la question III.7 (pied de page 3/4). La fin de la partie 3 (titre « Exemple via un théorème de Dini », annoncée par l'introduction : le théorème « sera démontré dans la dernière partie ») n'est pas présente dans le texte extrait : elle n'est pas traitée ici, et cette limite est signalée dans la revue. Toutes les questions figurant dans le texte extrait (I.1, II.1 à II.3, III.1 à III.7) sont traitées ci-dessous, dans l'ordre du sujet.

## Exercice I

### Q1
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

## Exercice II

### Q2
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

### Q3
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

Les deux valeurs diffèrent : on ne peut pas intervertir somme et intégrale ici (voir Q4).

### Q4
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

## Problème — Partie 1 : Exemples et contre-exemples

### Q5
#### Solution

(III.1) Raisonnons par l'absurde : si des polynômes $P_n$ convergeaient uniformément vers $h : x \mapsto \frac{1}{x}$ sur $]0,1]$, alors pour $n$ assez grand on aurait $\|h - P_n\|_{\infty,\,]0,1]} \leq 1$. Chaque $P_n$ étant continue sur $[0,1]$, elle y est bornée, disons $|P_n| \leq M$ sur $]0,1]$ ; on en déduirait $|h(x)| \leq M + 1$ pour tout $x \in ]0,1]$, absurde car $h(x) \to +\infty$ quand $x \to 0^+$.

$$
\boxed{h \text{ n'est pas limite uniforme de polynômes sur } ]0,1]}
$$

Analyse au regard du théorème de Weierstrass : celui-ci s'énonce sur un segment $[a,b]$ (compact) ; ici $]0,1]$ n'est pas compact et $h$, bien que continue sur $]0,1]$, n'admet aucun prolongement continu à $[0,1]$. L'hypothèse de compacité est donc essentielle.

### Q6
#### Solution

(III.2) $P_N$ est un sous-espace vectoriel de $\mathcal{C}([a,b],\mathbb{R})$, engendré par la famille libre $(x \mapsto x^k)_{0 \leq k \leq N}$ : $\dim P_N = N+1 < +\infty$. Tout sous-espace de dimension finie d'un espace normé est complet (en dimension finie, toutes les normes sont équivalentes), donc fermé dans $\mathcal{C}([a,b],\mathbb{R})$ muni de la norme de la convergence uniforme.

$$
\boxed{P_N \text{ est une partie fermée de } \mathcal{C}([a,b],\mathbb{R})}
$$

Conséquence : une fonction qui est limite uniforme sur $[a,b]$ d'une suite de polynômes de degré inférieur ou égal à un entier $N$ fixé est elle-même un polynôme de degré $\leq N$.

### Q7
#### Solution

(III.3.a) Posons $N_1(P) = \sup_{x \in [-2,-1]} |P(x)|$. On a $N_1(P) \geq 0$, et si $N_1(P) = 0$ alors $P(x) = 0$ pour tout $x \in [-2,-1]$ ; comme $[-2,-1]$ est infini et qu'un polynôme non nul n'a qu'un nombre fini de racines, $P = 0$. De plus $N_1(\lambda P) = |\lambda|\,N_1(P)$ et, de $|P+Q| \leq |P| + |Q|$, on déduit $N_1(P+Q) \leq N_1(P) + N_1(Q)$ par passage au sup.

$$
\boxed{N_1 \text{ est une norme sur } \mathbb{R}[X]}
$$

($N_2$ est une norme par le même argument sur $[1,2]$.)

### Q8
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

La même suite admet ainsi deux limites distinctes selon la norme choisie : sur l'espace de dimension infinie $\mathbb{R}[X]$, les normes $N_1$ et $N_2$ ne sont pas équivalentes.

## Problème — Partie 2 : Application, un théorème des moments

### Q9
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

### Q11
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

Interprétation : la décomposition orthogonale $E = F \oplus F^\perp$ vaut lorsque $F$ est fermé dans un espace de Hilbert ; ici $E$ muni du produit scalaire $L^2$ n'est pas complet (espace préhilbertien) et $F$ n'y est pas fermé — Weierstrass montre même que $F$ est dense dans $E$.

### Q12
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

### Q13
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

### Q14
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

### Q15
#### Solution

(III.6.d) Raisonnons par l'absurde : supposons qu'il existe une suite de polynômes $(P_n)$ convergeant uniformément vers $f$ sur $[0,+\infty[$. Comme $|f(u)| \leq e^{-u^{1/4}} \leq 1$, $f$ est bornée sur $[0,+\infty[$ ; pour $n$ assez grand, $\|P_n - f\|_\infty \leq 1$, donc $P_n$ est bornée sur $[0,+\infty[$. Un polynôme borné sur $[0,+\infty[$ est constant. À partir d'un certain rang, $P_n = c_n$ est donc constante, et la limite uniforme $f$ serait constante — absurde, car $f(0) = 0$ et $f((\pi/2)^4) = e^{-\pi/2} \neq 0$.

$$
\boxed{f \text{ n'est pas limite uniforme de polynômes sur } [0,+\infty[}
$$

C'est cohérent avec Weierstrass : $[0,+\infty[$ n'est pas compact. (Le théorème des moments tombe aussi en défaut sur cet intervalle, comme le montre Q14.)

## Problème — Partie 3 : Exemple via un théorème de Dini

### Q16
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

## Bilan

- **Exercice I (loi de Poisson)** : $G_X(s) = e^{\lambda(s-1)}$, $\mathbb{E}(X) = G_X'(1) = \lambda$, $V(X) = G_X''(1) + G_X'(1) - [G_X'(1)]^2 = \lambda$.
- **Exercice II (série de fonctions)** : $\int_0^{+\infty} f_n = 0$ pour tout $n$, mais $S(x) = \sum f_n(x) = \frac{1}{1+e^x}$ avec $\int_0^{+\infty} S = \ln 2$ : l'interversion somme/intégrale est interdite car $\sum \int |f_n| = +\infty$ (pas de convergence normale ; on a en fait $\int_0^{+\infty} |f_n| = \frac{1}{2n}$).
- **Partie 1** : Weierstrass exige un segment (compact) — $h : x \mapsto 1/x$ sur $]0,1]$ n'est pas uniformément approchable par des polynômes (non bornée) ; $P_N$ est fermé dans $\mathcal{C}([a,b])$ (dimension finie) ; sur $\mathbb{R}[X]$, $N_1$ et $N_2$ conduisent à des limites différentes ($X^2$ et $X^3$) : normes non équivalentes en dimension infinie.
- **Partie 2 (moments)** : $\int_a^b P f = 0$ pour tout polynôme $P$ ; Weierstrass + convergence uniforme du produit par la fonction bornée $f$ donnent $\int f^2 = 0$, donc $f = 0$ ; dans $E = \mathcal{C}([a,b])$ muni du produit scalaire $L^2$, $F^\perp = \{0\}$ mais $E \neq F \oplus F^\perp$ ($E$ non complet, $F$ non fermé, dense).
- **Partie 3** : $I_n = \frac{n!}{(1-i)^{n+1}}$ (intégration par parties) ; $(1-i)^4 = -4$ réel, donc $\int_0^{+\infty} x^{4k} e^{-x} x^3 \sin x\,dx = 0$ ; $f(u) = e^{-u^{1/4}} \sin(u^{1/4})$ est continue, non nulle, à moments tous nuls (changement $x = u^{1/4}$), et n'est pas limite uniforme de polynômes sur $[0,+\infty[$ (un polynôme borné sur $[0,+\infty[$ est constant) ; suite de III.7 : croissante, majorée par $\sqrt{x}$, de limite $\sqrt{x}$.
- **Limite de la source** : l'extraction texte du PDF s'arrête à la question III.7 (page 3/4) ; la fin de la partie 3 (théorème de Dini et démonstration du théorème de Weierstrass, annoncée par le titre de la partie et l'introduction) n'est pas dans le texte extrait et n'est pas traitée — voir la revue.
