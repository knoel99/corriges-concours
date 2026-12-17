# CCINP MP — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e90927a7fb1603604a1a181931338280ded06ca5#diff-1adb2127eab369cf530fe6ff9c8cab743b55c7c6947c3fe80c392acb5d54a1f2) |

## Présentation du sujet

Épreuve de Mathématiques 1 du concours CCINP, filière MP, session 2022 (durée 4 h, **calculatrices interdites**). Le sujet comporte un **exercice** et un **problème** largement indépendants, soit **27 questions** :

- **Exercice (Q1–Q6)** — « M. Toutlemonde a oublié le code de sa porte » : loi géométrique (fonction génératrice, espérance), probabilité de succès d'un essai, loi du nombre d'essais selon que le tirage se fait sans remise (loi uniforme) ou avec remise (loi géométrique), puis deux questions Python (simulation de la recherche du code, cryptage par $c\mapsto(c+5)\bmod 10$) ;
- **Problème — Intégrales de Fresnel (Q7–Q27)**, en trois parties :
  - **Partie I (Q7–Q14)** : étude de $H(x)=\int_0^x e^{it^2}\,dt$ — régularité, parité, série entière, changement de variable $u=t^2$, intégration par parties, convergence de $\int_0^{+\infty}e^{it^2}\,dt$, méthodes des rectangles en Python ;
  - **Partie II (Q15–Q21)** : calcul des intégrales de Fresnel via $g(x)=\int_{-\infty}^{+\infty}\frac{e^{-x^2(t^2-i)}}{t^2-i}\,dt$ — convergence dominée, dérivation sous le signe intégral, décomposition en éléments simples de $\frac{1}{X^2-i}$, valeur de $g(0)$, puis valeurs de $\int_0^{+\infty}e^{it^2}\,dt$, $\int_0^{+\infty}\cos t^2\,dt$, $\int_0^{+\infty}\sin t^2\,dt$ ;
  - **Partie III (Q22–Q27)** : étude de $S(x)=\sum_{n\ge1}\frac{e^{inx}}{\sqrt n}$ sur $]0,2\pi[$ — transformation d'Abel, somme géométrique, comparaison série/intégrale, limite de $I(x)=\sqrt x\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt$ et équivalent de $S(x)$ en $0^+$.

**Notions du programme mobilisées** : probabilités discrètes (loi géométrique, fonction génératrice $\mathbb{E}(z^X)$) ; séries entières (exponentielle) et intégration terme à terme ; intégrales à borne variable, IPP, intégrales généralisées (intégrabilité, changement de variable) ; théorèmes de convergence dominée et de dérivation sous le signe $\int$ ; décomposition en éléments simples dans $\mathbb{C}(X)$ ; transformation d'Abel (sommation par parties) ; comparaison série/intégrale ; algorithmique Python (boucles `while`, fonctions, nombres complexes `1j`).

**Difficulté et gestion du temps** : 4 h pour 27 questions, soit environ 9 minutes par question en moyenne. Les questions courtes et très classiques (Q2–Q4, Q8, Q15, Q22, Q23) doivent être enchaînées sans s'arrêter ; les quatre questions Python (Q5, Q6, Q13, Q14) sont rapides et rapportent des points sûrs. Les questions plus délicates sont Q11–Q12 (IPP sur une intégrale singulière en 0 — penser à couper en $2\pi$), Q17–Q18 (théorèmes d'intégration sous le signe somme), Q20 (DES dans $\mathbb{C}(X)$, intégrales en arctangente, regroupement des termes logarithmiques), Q25–Q27 (comparaison série/intégrale et retour à la partie I). **Questions abordables à ne pas manquer** : Q1–Q4, Q6, Q8–Q10, Q13–Q15, Q19, Q22–Q24.

**Source** : énoncé officiel de la banque (PDF), formules relues sur l'original. Aucune figure.

## Exercice — Deviner un code à 4 chiffres

**Rappel de cours.** Loi géométrique de paramètre $p\in\,]0,1[$ sur $\mathbb{N}^*$ : $\mathbb{P}(X=k)=(1-p)^{k-1}p$ ; fonction génératrice $G_X(z)=\mathbb{E}(z^X)=\sum_k\mathbb{P}(X=k)z^k$, de rayon de convergence au moins 1 ; $X$ est d'espérance finie si et seulement si $G_X$ est dérivable en 1, et alors $\mathbb{E}(X)=G_X'(1)$. Loi uniforme sur $\{1,\dots,N\}$ : $\mathbb{P}(X=k)=\frac1N$ et $\mathbb{E}(X)=\frac{N+1}{2}$.

### Q1
> [!INDICATION]
> Écrire la fonction génératrice $G_X(z)=\mathbb{E}(z^X)$ comme une somme de série géométrique en la raison $(1-p)z$.

> [!INDICATION]
> L'espérance s'obtient par dérivation de $G_X$ évaluée en $z=1$ : calculer $G_X'(1)$.

#### Solution
Pour $k\ge1$, $\mathbb{P}(X=k)=(1-p)^{k-1}p$, donc

$$
G_X(z)=\sum_{k=1}^{+\infty}(1-p)^{k-1}p\,z^k
$$

$$
\boxed{G_X(z)=\frac{pz}{1-(1-p)z}\qquad\left(|z|<\frac{1}{1-p}\right)}
$$

Le rayon de convergence $\frac{1}{1-p}$ est strictement supérieur à 1, donc $G_X$ est dérivable en 1 : $X$ est d'espérance finie et $\mathbb{E}(X)=G_X'(1)$. Or $G_X'(z)=\frac{p}{(1-(1-p)z)^2}$, d'où

$$
\boxed{\mathbb{E}(X)=G_X'(1)=\frac{1}{p}}
$$

### Q2
> [!INDICATION]
> Compter le nombre total de codes possibles (4 chiffres de 0 à 9), tous équiprobables.

#### Solution
Il y a $10^4$ codes possibles :

$$
\boxed{p=\frac{1}{10^4}=10^{-4}}
$$

### Q3
> [!INDICATION]
> Sans remise, chaque code non encore testé a la même probabilité d'être le prochain : reconnaître la loi de la position du bon code dans l'ordre des essais.

> [!INDICATION]
> Pour une loi uniforme sur $\{1,\dots,N\}$, $\mathbb{E}(X)=\frac{N+1}{2}$.

#### Solution
Notons $N=10^4$. Sachant que les $j-1$ premiers essais ont échoué, il reste $N-j+1$ codes équiprobables, dont le bon : le $j$-ième essai échoue avec la probabilité $\frac{N-j}{N-j+1}$ et réussit avec la probabilité $\frac{1}{N-j+1}$. Par la formule des probabilités composées (produit télescopique), pour $k\in\{1,\dots,N\}$ :

$$
\mathbb{P}(X=k)=\frac{N-1}{N}\times\frac{N-2}{N-1}\times\cdots\times\frac{N-k+1}{N-k+2}\times\frac{1}{N-k+1}=\frac{1}{N}
$$

$X$ suit donc la loi uniforme sur $\{1,\dots,10^4\}$ :

$$
\forall k\in\{1,\dots,10^4\},\quad \mathbb{P}(X=k)=\frac{1}{10^4}
$$

$$
\boxed{\mathbb{E}(X)=\frac{1}{10^4}\sum_{k=1}^{10^4}k=\frac{10^4+1}{2}=5000{,}5}
$$

> [!PIEGE]
> Ne pas confondre avec la loi géométrique : ici il n'y a pas d'indépendance entre les essais (on ne retente jamais un code déjà testé), la loi est uniforme, d'espérance moitié de $10^4$, pas $10^4$.

### Q4
> [!INDICATION]
> Avec remise, les essais sont indépendants, de probabilité de succès constante $p$ (Q2) : reconnaître la loi géométrique.

> [!INDICATION]
> Réutiliser le résultat de Q1.

#### Solution
$X$ suit la loi géométrique de paramètre $p=10^{-4}$ :

$$
\forall k\ge1,\quad \mathbb{P}(X=k)=(1-10^{-4})^{k-1}\,10^{-4}
$$

$$
\boxed{\mathbb{E}(X)=\frac{1}{p}=10^4=10000}
$$

> [!METHODE]
> Tirage avec remise → géométrique (espérance $1/p$) ; tirage sans remise parmi $N$ objets → uniforme sur $\{1,\dots,N\}$ (espérance $(N+1)/2$). Le « sans remise » divise l'espérance par 2 environ.

### Q5
> [!INDICATION]
> $k$ doit compter les essais : initialiser $k$ à 1 (le premier code saisi est le premier essai), et incrémenter $k$ à chaque nouvel essai.

> [!INDICATION]
> La boucle `while` doit se poursuivre tant que le code saisi `n` est différent du `code` cherché, et chaque tour doit relire un nouveau code.

#### Solution
```python
code = 4714
n = int(input('Taper un code à 4 chiffres : '))
k = 1
while n != code:
    n = int(input('Taper un code à 4 chiffres : '))
    k = k + 1
print('Vous avez trouvé le code en ' + str(k) + ' essais.')
```

> [!PIEGE]
> Ne pas incrémenter `k` avant la boucle sans précaution : si le premier code saisi est le bon, la boucle ne tourne pas et il faut afficher « 1 essai » — d'où l'initialisation `k = 1`.

### Q6
> [!INDICATION]
> Parcourir la liste `m` et remplacer chaque chiffre `c` par `(c + 5) % 10` : penser à une compréhension de liste (list comprehension).

#### Solution
```python
def crypte(m):
    return [(c + 5) % 10 for c in m]
```

Vérification : `crypte([4,7,1,4])` renvoie `[9,2,6,9]`, conforme à l'exemple de l'énoncé (4714 crypté en 9269).

## Problème — Intégrales de Fresnel

## Partie I — Intégrales fonctions de leur borne

Cette partie enchaîne l'étude de la fonction $H(x)=\int_0^x e^{it^2}\,dt$ (Q7–Q10) et la preuve de la convergence de l'intégrale de Fresnel $\int_0^{+\infty}e^{it^2}\,dt$ (Q11–Q12), avant deux questions Python (Q13–Q14).

**Rappels de cours.** Théorème fondamental de l'analyse : si $f$ est continue, $x\mapsto\int_0^x f$ est $C^1$ de dérivée $f$. Série entière de l'exponentielle : $e^z=\sum\frac{z^n}{n!}$ (rayon $+\infty$), intégrable terme à terme sur tout segment. Intégration par parties sur $[a,b]$ avec $a>0$ pour des intégrales singulières en 0. Intégrales généralisées : $\int_a^{+\infty}f$ converge si et seulement si $x\mapsto\int_a^x f$ a une limite finie en $+\infty$ ; c'est le cas dès que $f$ est intégrable sur $[a,+\infty[$ (par exemple $|f(u)|\le\frac{1}{u^{\alpha}}$ avec $\alpha>1$). Changement de variable par une bijection strictement croissante de classe $C^1$. Méthode des rectangles : $\int_a^b f\approx\frac{b-a}{n}\sum_{k=0}^{n-1}f(a+kh)$.

### Q7
> [!INDICATION]
> $H$ est une primitive de $t\mapsto e^{it^2}$ : appliquer le théorème fondamental de l'analyse.

> [!INDICATION]
> Pour la classe $C^\infty$ : raisonner par récurrence, la dérivée de $H$ étant elle-même $C^\infty$.

#### Solution
$t\mapsto e^{it^2}$ est continue sur $\mathbb{R}$, donc $H$ est $C^1$ sur $\mathbb{R}$ et

$$
H'(x)=e^{ix^2}
$$

La fonction $x\mapsto e^{ix^2}$ est $C^\infty$ ; par récurrence (si $H\in C^k$ alors $H^{(k)}=(e^{ix^2})^{(k-1)}\in C^\infty$, donc $H\in C^{k+1}$) :

$$
\boxed{H\in C^\infty(\mathbb{R}),\qquad H'(x)=e^{ix^2}}
$$

### Q8
> [!INDICATION]
> Exprimer $H(-x)$ par le changement de variable $u=-t$ dans l'intégrale.

#### Solution
$$
H(-x)=\int_0^{-x}e^{it^2}\,dt=-\int_0^{x}e^{iu^2}\,du=-H(x)
$$

$$
\boxed{H\text{ est impaire}}
$$

### Q9
> [!INDICATION]
> Écrire $e^{it^2}$ comme série entière en $t$ (exponentielle de $it^2$) et préciser son rayon.

> [!INDICATION]
> Intégrer terme à terme entre 0 et $x$, ce qui est licite sur tout segment car le rayon est infini.

#### Solution
$$
e^{it^2}=\sum_{n=0}^{+\infty}\frac{i^n t^{2n}}{n!}
$$

(série entière de rayon $+\infty$). Par intégration terme à terme :

$$
\boxed{H(x)=\sum_{n=0}^{+\infty}\frac{i^n\,x^{2n+1}}{n!\,(2n+1)}\quad\text{sur }\mathbb{R}\text{ tout entier}}
$$

### Q10
> [!INDICATION]
> Pour $x>0$, poser $u=t^2$ dans $H(x)=\int_0^x e^{it^2}\,dt$ ; attention à l'expression de $dt$ en fonction de $du$.

#### Solution
$u\mapsto\sqrt u$ est une bijection strictement croissante de classe $C^1$ de $]0,x^2]$ sur $]0,x]$ : le changement de variable $t=\sqrt u$, $dt=\frac{du}{2\sqrt u}$, est licite, et l'intégrale obtenue (généralisée en 0) converge :

$$
\boxed{H(x)=\frac12\int_0^{x^2}\frac{e^{iu}}{\sqrt u}\,du\qquad(x>0)}
$$

> [!PIEGE]
> Le Jacobien est $\frac{1}{2\sqrt u}$, pas $\frac{1}{2u}$ : poser $u=t^2$ donne $dt=\frac{du}{2t}=\frac{du}{2\sqrt u}$.

### Q11
> [!INDICATION]
> Appliquer Q10 en $x$ et en $\sqrt{2\pi}$ : $H(x)-H(\sqrt{2\pi})$ est une intégrale sur $[2\pi,x^2]$ (l'hypothèse $x>4\pi^2$ assure largement $x^2>2\pi$), puis intégrer par parties en écrivant $e^{iu}=\frac{1}{i}\frac{d}{du}(e^{iu})$.

> [!INDICATION]
> Le bord inférieur fait intervenir $e^{2\pi i}=1$ ; le reste est une intégrale de $\frac{e^{iu}}{u^{3/2}}$.

#### Solution
Soit $x>4\pi^2$ ; en particulier $x>\sqrt{2\pi}$, donc $x^2>2\pi$. Par Q10 en $x$ et en $\sqrt{2\pi}$ (relation de Chasles) :

$$
H(x)-H(\sqrt{2\pi})=\frac12\int_{2\pi}^{x^2}\frac{e^{iu}}{\sqrt u}\,du
$$

IPP sur le segment $[2\pi,x^2]$ : on dérive $u\mapsto\frac{1}{2\sqrt u}$ et on primitive $u\mapsto e^{iu}$ en $u\mapsto\frac{e^{iu}}{i}$ :

$$
H(x)-H(\sqrt{2\pi})=\left[\frac{e^{iu}}{2i\sqrt u}\right]_{2\pi}^{x^2}+\frac{1}{4i}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du
$$

Avec $\frac1i=-i$, $\sqrt{x^2}=x$ et $e^{2i\pi}=1$ :

$$
\boxed{H(x)-H(\sqrt{2\pi})=-i\,\frac{e^{ix^2}}{2x}+\frac{i}{2\sqrt{2\pi}}-\frac{i}{4}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du}
$$

> [!PIEGE]
> On ne peut pas intégrer par parties directement sur $[0,x^2]$ : le bord en $u=0$ de $\frac{e^{iu}}{2i\sqrt u}$ n'existe pas. C'est pourquoi on coupe en $u=2\pi$, c'est-à-dire en $t=\sqrt{2\pi}$ : c'est $H(\sqrt{2\pi})$, et non $H(2\pi)$, qui vaut $\frac12\int_0^{2\pi}\frac{e^{iu}}{\sqrt u}\,du$.

### Q12
> [!INDICATION]
> Faire tendre $x$ vers $+\infty$ dans l'égalité de Q11 : que devient le terme $\frac{e^{ix^2}}{2x}$ ?

> [!INDICATION]
> Montrer que $u\mapsto\frac{e^{iu}}{u^{3/2}}$ est intégrable sur $[2\pi,+\infty[$ (son module vaut $\frac{1}{u^{3/2}}$, Riemann) : l'intégrale de Q11 a donc une limite finie.

#### Solution
Quand $x\to+\infty$ dans Q11 : d'une part $\left|\frac{e^{ix^2}}{2x}\right|=\frac{1}{2x}\to0$ ; d'autre part $\left|\frac{e^{iu}}{u^{3/2}}\right|=\frac{1}{u^{3/2}}$, intégrable sur $[2\pi,+\infty[$ (Riemann, $\frac32>1$), donc $\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du$ a une limite finie. Ainsi

$$
\lim_{x\to+\infty}H(x)=H(\sqrt{2\pi})+\frac{i}{2\sqrt{2\pi}}-\frac{i}{4}\int_{2\pi}^{+\infty}\frac{e^{iu}}{u^{3/2}}\,du
$$

$H(x)=\int_0^x e^{it^2}\,dt$ a une limite finie quand $x\to+\infty$, ce qui est la définition de la convergence :

$$
\boxed{\int_0^{+\infty}e^{it^2}\,dt\text{ converge}}
$$

> [!METHODE]
> Pour prouver la convergence d'une intégrale généralisée oscillante : IPP pour faire apparaître un reste absolument convergent ($\int u^{-3/2}$) plus un terme de bord qui a une limite. L'intégrale converge sans que $t\mapsto e^{it^2}$ soit intégrable sur $[0,+\infty[$ (son module vaut 1).

### Q13
> [!INDICATION]
> Couper $[a,b]$ en $n$ intervalles de largeur $h=\frac{b-a}{n}$ et sommer $h\,f(a+kh)$ pour $k=0,\dots,n-1$ (rectangles à gauche).

#### Solution
```python
def I(f, a, b, n):
    h = (b - a) / n
    S = 0
    for k in range(n):
        S = S + f(a + k * h)
    return h * S
```

(La variante « rectangles à droite », `f(a + (k+1)*h)`, est également acceptée.)

### Q14
> [!INDICATION]
> $H(x)=\int_0^x e^{it^2}\,dt$ : appeler `I` de Q13 avec la fonction $t\mapsto e^{it^2}$, soit `exp(1j*t**2)`, sur $[0,x]$, avec `n` rectangles.

#### Solution
```python
from cmath import exp

def H(x, n):
    return I(lambda t: exp(1j * t**2), 0, x, n)
```

> [!PIEGE]
> En Python, le nombre complexe $i$ s'écrit `1j`, et `exp` du module `cmath` gère les complexes : `exp(1j*t**2)` vaut bien $e^{it^2}$.

## Partie II — Calcul des intégrales de Fresnel

Cette partie calcule les intégrales de Fresnel par une fonction auxiliaire $g(x)=\int_{-\infty}^{+\infty}\frac{e^{-x^2(t^2-i)}}{t^2-i}\,dt$ : on montre que $g$ tend vers 0 en $\pm\infty$ (Q17), qu'elle est dérivable avec $g'(x)=-2\sqrt\pi e^{ix^2}$ (Q18–Q19), puis on relie $g$ à $H$ par la valeur de $g(0)$ (Q20–Q21).

**Rappels de cours.** $|e^z|=e^{\operatorname{Re}z}$, $|z|=\sqrt{(\operatorname{Re}z)^2+(\operatorname{Im}z)^2}$. Théorème de convergence dominée : si $(f_n)$ converge simplement vers $f$ sur l'intervalle $I$ et si $|f_n|\le\varphi$ avec $\varphi$ intégrable sur $I$, alors $\int_I f_n\to\int_I f$. Théorème de dérivation sous le signe $\int$ : si $\frac{\partial f}{\partial x}$ est dominée (localement en $x$) par une fonction intégrable en $t$, alors $\frac{d}{dx}\int f=\int\frac{\partial f}{\partial x}$. Décomposition en éléments simples dans $\mathbb{C}(X)$ : racines de $X^2-i$. Valeur admise : $\int_{-\infty}^{+\infty}e^{-t^2}\,dt=\sqrt\pi$. Changement de variable $u=xt$ dans une intégrale gaussienne.

### Q15
> [!INDICATION]
> Utiliser $|e^z|=e^{\operatorname{Re}z}$ pour le module de l'exponentielle, et la définition du module pour $t^2-i$.

#### Solution
$$
\left|e^{-x^2(t^2-i)}\right|=e^{\operatorname{Re}(-x^2(t^2-i))}=e^{-x^2t^2}
$$

$$
\boxed{|t^2-i|=\sqrt{t^4+1}}
$$

### Q16
> [!INDICATION]
> Remarquer la parité de $f(x,t)$ en $t$ pour se ramener à $[0,+\infty[$.

> [!INDICATION]
> Dominer $|f(x,t)|$ par une fonction intégrable indépendante de $x$ (utiliser Q15), puis conclure par convergence dominée pour la continuité.

#### Solution
Pour tout $x$, $t\mapsto f(x,t)$ est continue sur $\mathbb{R}$ ($t^2-i$ ne s'annule pas) et paire : $f(x,-t)=f(x,t)$, donc $g(x)=2\int_0^{+\infty}f(x,t)\,dt$ sous réserve de convergence. D'après Q15,

$$
|f(x,t)|=\frac{e^{-x^2t^2}}{\sqrt{t^4+1}}\le\frac{1}{\sqrt{t^4+1}}
$$

intégrable sur $[0,+\infty[$ (équivalent à $1/t^2$). Si $x_n\to x$, $f(x_n,t)\to f(x,t)$ pour tout $t$ et la domination est indépendante de $n$ : par convergence dominée, $g(x_n)\to g(x)$.

$$
\boxed{g\text{ est définie et continue sur }\mathbb{R}}
$$

### Q17
> [!INDICATION]
> Appliquer le théorème de convergence dominée à $f(x_n,t)$ sur $]0,+\infty[$ (parité, Q16) avec la domination de Q16 ; la limite simple y est nulle, alors qu'en $t=0$ la suite $(f(x_n,0))$ ne converge pas.

> [!INDICATION]
> Pour la limite en $-\infty$, utiliser la parité de $g$ (qui vient de celle de $f$ en $t$).

#### Solution
Par parité (Q16), $g(x_n)=2\int_0^{+\infty}f(x_n,t)\,dt$. Pour tout $t>0$, $|f(x_n,t)|=\frac{e^{-x_n^2t^2}}{\sqrt{t^4+1}}\to0$ : convergence simple vers 0 sur $]0,+\infty[$ (en $t=0$, $f(x_n,0)=i\,e^{ix_n^2}$ ne tend pas vers 0, d'où le choix de l'intervalle ouvert). Comme $|f(x_n,t)|\le\frac{1}{\sqrt{t^4+1}}$, intégrable sur $]0,+\infty[$ et indépendante de $n$, la convergence dominée donne

$$
\lim_{n}g(x_n)=2\int_0^{+\infty}0\,dt=0
$$

pour toute suite $x_n\to+\infty$, d'où $\lim_{x\to+\infty}g(x)=0$. La parité $g(-x)=g(x)$ donne aussi

$$
\boxed{\lim_{x\to+\infty}g(x)=\lim_{x\to-\infty}g(x)=0}
$$

> [!METHODE]
> Pour la limite en l'infini d'une intégrale dépendant d'un paramètre : convergence dominée avec une domination indépendante du paramètre, et limite simple nulle sur l'intervalle d'intégration (quitte à retirer un point où la convergence simple échoue).

### Q18
> [!INDICATION]
> Calculer $\frac{\partial f}{\partial x}$ et vérifier les hypothèses du théorème de dérivation sous le signe $\int$ sur tout segment $[a,b]\subset\mathbb{R}^*$ : domination de la dérivée partielle par $C\,e^{-c t^2}$.

> [!INDICATION]
> La domination uniforme échoue en $x=0$ (ce qui explique $\mathbb{R}^*$ et non $\mathbb{R}$).

#### Solution
$\frac{\partial f}{\partial x}(x,t)=-2x(t^2-i)f(x,t)=-2x\,e^{-x^2(t^2-i)}$. Sur $[a,b]\subset\mathbb{R}^*$, avec $a_0=\min(|a|,|b|)>0$ et $M=\max(|a|,|b|)$ :

$$
\left|\frac{\partial f}{\partial x}(x,t)\right|=2|x|e^{-x^2t^2}\le 2M\,e^{-a_0^2t^2}
$$

intégrable en $t$. De plus, pour tout $t$, $x\mapsto f(x,t)$ est $C^1$ ; pour tout $x$, $t\mapsto f(x,t)$ est intégrable (Q16) et $t\mapsto\frac{\partial f}{\partial x}(x,t)$ est continue. Par le théorème de dérivation sous le signe $\int$ (domination sur tout segment), $g$ est $C^1$ sur $]-\infty,0[$ et sur $]0,+\infty[$, donc sur $\mathbb{R}^*$, et

$$
g'(x)=-2x\int_{-\infty}^{+\infty}e^{-x^2(t^2-i)}\,dt
$$

### Q19
> [!INDICATION]
> Dans l'intégrale de Q18, séparer $e^{ix^2}$ et calculer $\int_{-\infty}^{+\infty}e^{-x^2t^2}\,dt$ par le changement $u=xt$ et la valeur admise $\int e^{-t^2}dt=\sqrt\pi$.

#### Solution
$$
\int_{-\infty}^{+\infty}e^{-x^2(t^2-i)}\,dt=e^{ix^2}\int_{-\infty}^{+\infty}e^{-x^2t^2}\,dt
$$

$$
\int_{-\infty}^{+\infty}e^{-x^2t^2}\,dt=\frac1x\int_{-\infty}^{+\infty}e^{-u^2}\,du=\frac{\sqrt\pi}{x}
$$

$$
\boxed{\forall x>0,\quad g'(x)=-2x\cdot e^{ix^2}\cdot\frac{\sqrt\pi}{x}=-2\sqrt\pi\,e^{ix^2}}
$$

### Q20
> [!INDICATION]
> Les racines de $X^2-i$ sont $\pm e^{i\pi/4}=\pm\frac{1+i}{\sqrt2}$ ; décomposer $\frac{1}{(X-a)(X+a)}$.

> [!INDICATION]
> Pour l'intégrale : forme canonique $t^2-\sqrt2\,t+1=\left(t-\frac{\sqrt2}{2}\right)^2+\frac12$ et primitive en arctangente ; l'autre intégrale s'en déduit par $t\mapsto-t$.

> [!INDICATION]
> Pour $g(0)$ : intégrer la décomposition admise, en regroupant les deux termes en $\frac{2t\mp\sqrt2}{t^2\mp\sqrt2\,t+1}$ (non intégrables séparément) ; leur différence a pour primitive un logarithme de limite nulle en $\pm\infty$.

#### Solution
Avec $a=\frac{1+i}{\sqrt2}$ (vérifier $a^2=i$) :

$$
\boxed{\frac{1}{X^2-i}=\frac{1-i}{2\sqrt2}\left(\frac{1}{X-\frac{1+i}{\sqrt2}}-\frac{1}{X+\frac{1+i}{\sqrt2}}\right)}
$$

**Première intégrale.** $t^2-\sqrt2\,t+1=\left(t-\frac{\sqrt2}{2}\right)^2+\frac12$ ne s'annule pas : $t\mapsto\frac{1}{t^2-\sqrt2\,t+1}$ est continue sur $\mathbb{R}$, équivalente à $\frac{1}{t^2}$ en $\pm\infty$, donc intégrable. Une primitive est $t\mapsto\sqrt2\arctan(\sqrt2\,t-1)$ :

$$
\int_{-\infty}^{+\infty}\frac{dt}{t^2-\sqrt2\,t+1}=\left[\sqrt2\arctan(\sqrt2\,t-1)\right]_{-\infty}^{+\infty}=\sqrt2\left(\frac\pi2+\frac\pi2\right)
$$

$$
\boxed{\int_{-\infty}^{+\infty}\frac{dt}{t^2-\sqrt2\,t+1}=\pi\sqrt2}
$$

**Deuxième intégrale.** Le changement de variable $t\mapsto-t$ échange les deux trinômes :

$$
\boxed{\int_{-\infty}^{+\infty}\frac{dt}{t^2+\sqrt2\,t+1}=\pi\sqrt2}
$$

**Valeur de $g(0)$.** $g(0)=\int_{-\infty}^{+\infty}\frac{dt}{t^2-i}$ ; on intègre la décomposition admise. Les termes en $\frac{2t\mp\sqrt2}{t^2\mp\sqrt2\,t+1}$ ne sont pas intégrables séparément (équivalents à $\frac2t$) : on les regroupe.

$$
\frac{2t-\sqrt2}{t^2-\sqrt2\,t+1}-\frac{2t+\sqrt2}{t^2+\sqrt2\,t+1}=\frac{2\sqrt2\,(t^2-1)}{t^4+1}
$$

Cette différence est intégrable sur $\mathbb{R}$ (continue, dominée par $\frac{1}{t^2}$ en $\pm\infty$) et a pour primitive $t\mapsto\ln\frac{t^2-\sqrt2\,t+1}{t^2+\sqrt2\,t+1}$, de limite $\ln1=0$ en $+\infty$ comme en $-\infty$ :

$$
\int_{-\infty}^{+\infty}\left(\frac{2t-\sqrt2}{t^2-\sqrt2\,t+1}-\frac{2t+\sqrt2}{t^2+\sqrt2\,t+1}\right)dt=0
$$

Par linéarité (trois fonctions intégrables) :

$$
g(0)=\frac{1-i}{4}\left(\frac{\sqrt2}{2}\times0+i\,\pi\sqrt2+i\,\pi\sqrt2\right)=\frac{(1-i)\,i\,\pi\sqrt2}{2}
$$

$$
\boxed{g(0)=\frac{(1+i)\,\pi\sqrt2}{2}=\frac{(1+i)\pi}{\sqrt2}}
$$

> [!METHODE]
> Fraction $\frac{1}{at^2+bt+c}$ sans racine réelle : forme canonique puis arctangente. Avant d'intégrer une décomposition terme à terme sur $\mathbb{R}$, vérifier l'intégrabilité de chaque terme : ici les termes en $\frac{u'}{u}$ ne sont intégrables que regroupés.

### Q21
> [!INDICATION]
> Q19 s'écrit $g'(x)=-2\sqrt\pi H'(x)$ pour $x>0$ : intégrer entre 0 et $x$ (g est continue en 0 d'après Q16) pour exprimer $g(x)$ avec $g(0)$ et $H(x)$.

> [!INDICATION]
> Faire tendre $x\to+\infty$ avec Q17 ($g(x)\to0$) et Q12 ($H(x)$ converge) pour obtenir $\int_0^{+\infty}e^{it^2}\,dt$ ; prendre parties réelle et imaginaire.

#### Solution
Pour $x>0$, $g(x)+2\sqrt\pi H(x)$ est constante, égale à $g(0)$ par continuité en 0 :

$$
\boxed{\forall x>0,\quad g(x)=\frac{(1+i)\pi}{\sqrt2}-2\sqrt\pi\,H(x)}
$$

Quand $x\to+\infty$ : $0=\frac{(1+i)\pi}{\sqrt2}-2\sqrt\pi C$ avec $C=\int_0^{+\infty}e^{it^2}\,dt$, donc

$$
\boxed{\int_0^{+\infty}e^{it^2}\,dt=C=\frac{(1+i)\sqrt{2\pi}}{4}}
$$

$$
\boxed{\int_0^{+\infty}\cos(t^2)\,dt=\int_0^{+\infty}\sin(t^2)\,dt=\frac{\sqrt{2\pi}}{4}=\sqrt{\frac{\pi}{8}}}
$$

> [!PIEGE]
> On ne peut pas évaluer $g(0)+2\sqrt\pi H(0)$ « directement » : il faut d'abord justifier que $g$ est continue en 0 (Q16) pour raccorder la constante sur $]0,+\infty[$ à la valeur en 0.

## Partie III — Étude d'une série de fonctions

Cette partie établit la convergence de $S(x)=\sum_{n\ge1}\frac{e^{inx}}{\sqrt n}$ sur $]0,2\pi[$ par la transformation d'Abel (Q22–Q24), puis compare $S(x)$ à une intégrale (Q25) pour trouver un équivalent en $0^+$ (Q26–Q27).

**Rappels de cours.** Transformation d'Abel (sommation par parties) : $\sum a_n(b_n-b_{n-1})=\sum(a_n-a_{n+1})b_n+a_{N+1}b_N-a_1b_0$. Si $(a_n)$ positive décroissante de limite nulle et $(b_n)$ bornée, alors $\sum a_n(b_n-b_{n-1})$ converge (critère d'Abel/Dirichlet). Somme géométrique : $\sum_{k=1}^n r^k=r\frac{1-r^n}{1-r}$ pour $r\neq1$, et $|1-e^{ix}|=2|\sin(x/2)|$. Comparaison série/intégrale : si $\left|u_k-\int_k^{k+1}v(t)\,dt\right|\le w_k$ avec $\sum w_k$ convergente (ici série de Riemann d'exposant $\frac32>1$), alors $\left|\sum_{k=1}^N u_k-\int_1^{N+1}v\right|\le\sum_{k\ge1}w_k$ pour tout $N$.

### Q22
> [!INDICATION]
> Majorer $|\sum_{n=1}^N(a_n-a_{n+1})b_n|$ en remplaçant $|b_n|$ par $M=\sup|b_n|$ ; faire apparaître une somme télescopique.

> [!INDICATION]
> Montrer que $a_{N+1}b_N\to0$, puis conclure sur la somme partielle de gauche grâce à l'identité admise.

#### Solution
Avec $M=\sup_n|b_n|$ :

$$
\sum_{n=1}^{N}|a_n-a_{n+1}|\,|b_n|\le M\sum_{n=1}^{N}(a_n-a_{n+1})=M(a_1-a_{N+1})\le Ma_1
$$

Donc $\sum(a_n-a_{n+1})b_n$ converge absolument. Comme $a_{N+1}b_N\to0$, l'identité admise

$$
\sum_{n=1}^{N}a_n(b_n-b_{n-1})=\sum_{n=1}^{N}(a_n-a_{n+1})b_n+a_{N+1}b_N-a_1b_0
$$

donne la convergence de $\sum a_n(b_n-b_{n-1})$ :

$$
\boxed{\sum_{n\ge1}a_n(b_n-b_{n-1})\text{ converge}}
$$

> [!METHODE]
> C'est le lemme d'Abel : c'est l'outil systématique pour la convergence des séries semi-convergentes $\sum a_n e^{inx}$ avec $a_n$ décroissante vers 0.

### Q23
> [!INDICATION]
> Somme géométrique de raison $e^{ix}\neq1$ (car $x\in\,]0,2\pi[$) : $\sum_{k=1}^n e^{ikx}=e^{ix}\frac{1-e^{inx}}{1-e^{ix}}$.

> [!INDICATION]
> Mettre $1-e^{ix}$ et $1-e^{inx}$ sous forme canonique avec des sinus (facteur $e^{i\cdot/2}$).

#### Solution
$$
\sum_{k=1}^{n}e^{ikx}=e^{ix}\,\frac{1-e^{inx}}{1-e^{ix}}=e^{ix}\,\frac{-2i\,e^{inx/2}\sin(nx/2)}{-2i\,e^{ix/2}\sin(x/2)}
$$

$$
\boxed{\sum_{k=1}^{n}e^{ikx}=e^{i(n+1)x/2}\,\frac{\sin(nx/2)}{\sin(x/2)}}
$$

### Q24
> [!INDICATION]
> Appliquer Q22 avec $a_n=\frac{1}{\sqrt n}$ et $b_n=\sum_{k=1}^n e^{ikx}$ (et $b_0=0$) : vérifier que $b_n-b_{n-1}=e^{inx}$.

> [!INDICATION]
> Q23 borne $|b_n|$ par $\frac{1}{\sin(x/2)}$ pour $x\in\,]0,2\pi[$ : la suite $(b_n)$ est bornée.

#### Solution
Pour $x\in\,]0,2\pi[$, $\sin(x/2)>0$ et

$$
|b_n|=\left|e^{i(n+1)x/2}\frac{\sin(nx/2)}{\sin(x/2)}\right|\le\frac{1}{\sin(x/2)}
$$

La suite $(b_n)$ est bornée, $(a_n)=\left(\frac{1}{\sqrt n}\right)$ est positive décroissante de limite nulle, donc Q22 s'applique à $\sum a_n(b_n-b_{n-1})=\sum\frac{e^{inx}}{\sqrt n}$ :

$$
\boxed{S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{\sqrt n}\text{ est définie pour tout }x\in\,]0,2\pi[}
$$

### Q25
> [!INDICATION]
> Remarquer que $\frac{e^{i(k+1)x}-e^{ikx}}{ix\sqrt k}=\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{\sqrt k}$, puis sommer l'inégalité admise de $k=1$ à $N$ (les morceaux d'intégrale se recollent).

> [!INDICATION]
> $\sum\frac{1}{k^{3/2}}$ est une série de Riemann convergente : sa somme fournit une constante indépendante de $x$ et de $N$. Passer ensuite à la limite $N\to+\infty$ (Q24 pour la série ; pour l'intégrale, le changement $t=\frac{u^2}{x}$ ramène à Q12).

#### Solution
Soient $x\in\,]0,2\pi[$ et $k\ge1$. L'inégalité admise s'écrit

$$
\left|\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{\sqrt k}-\int_k^{k+1}\frac{e^{itx}}{\sqrt t}\,dt\right|\le\frac{1}{4k^{3/2}}
$$

En sommant de $k=1$ à $N$ (relation de Chasles, inégalité triangulaire) :

$$
\left|\frac{e^{ix}-1}{ix}\sum_{k=1}^{N}\frac{e^{ikx}}{\sqrt k}-\int_1^{N+1}\frac{e^{itx}}{\sqrt t}\,dt\right|\le\sum_{k=1}^{N}\frac{1}{4k^{3/2}}\le C
$$

où $C=\frac14\sum_{k=1}^{+\infty}\frac{1}{k^{3/2}}>0$ (série de Riemann convergente, $\frac32>1$) ne dépend ni de $x$ ni de $N$. Quand $N\to+\infty$ : la somme partielle tend vers $S(x)$ (Q24), et $\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt$ converge car le changement de variable $t=\frac{u^2}{x}$ (bijection strictement croissante de classe $C^1$ de $[\sqrt x,+\infty[$ sur $[1,+\infty[$, $\sqrt t=\frac{u}{\sqrt x}$, $dt=\frac{2u}{x}\,du$) la ramène à $\frac{2}{\sqrt x}\int_{\sqrt x}^{+\infty}e^{iu^2}\,du$, convergente d'après Q12. À la limite :

$$
\boxed{\forall x\in\,]0,2\pi[,\quad\left|\frac{e^{ix}-1}{ix}\,S(x)-\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt\right|\le C\qquad\text{avec }C=\frac14\sum_{k=1}^{+\infty}\frac{1}{k^{3/2}}}
$$

### Q26
> [!INDICATION]
> Faire le changement de variable $t=\frac{u^2}{x}$ pour faire apparaître $e^{iu^2}$ : on retrouve la fonction $H$ de la partie I.

> [!INDICATION]
> On obtient $I(x)=2\int_{\sqrt x}^{+\infty}e^{iu^2}\,du$ ; conclure avec la continuité de $H$ en 0 et la valeur de l'intégrale de Fresnel (Q21).

#### Solution
Le changement de variable $t=\frac{u^2}{x}$ de Q25 ($\sqrt t=\frac{u}{\sqrt x}$, $dt=\frac{2u}{x}\,du$, $e^{itx}=e^{iu^2}$) donne

$$
\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt=\frac{2}{\sqrt x}\int_{\sqrt x}^{+\infty}e^{iu^2}\,du
$$

Donc, en notant $L=\int_0^{+\infty}e^{iu^2}\,du$ (Q12) :

$$
I(x)=2\int_{\sqrt x}^{+\infty}e^{iu^2}\,du=2\left(L-H(\sqrt x)\right)
$$

$H$ est continue en 0 et $H(0)=0$, donc $H(\sqrt x)\to0$ quand $x\to0^+$. Avec la valeur de $L$ (Q21) :

$$
\boxed{\lim_{x\to0^+}I(x)=2\int_0^{+\infty}e^{iu^2}\,du=\frac{(1+i)\sqrt{2\pi}}{2}=(1+i)\sqrt{\frac{\pi}{2}}}
$$

> [!PIEGE]
> La majoration $|I(x)|\le\sqrt x\int_1^{+\infty}\frac{dt}{\sqrt t}$ ne donne rien (intégrale divergente) : l'intégrale n'est que semi-convergente, il faut la transformer par changement de variable et non la majorer en module.

### Q27
> [!INDICATION]
> $\frac{e^{ix}-1}{ix}\to1$ quand $x\to0^+$ (taux d'accroissement de l'exponentielle).

> [!INDICATION]
> Multiplier l'inégalité de Q25 par $\sqrt x$ : $\sqrt x\int_1^{+\infty}\frac{e^{itx}}{\sqrt t}\,dt=I(x)$ et $C\sqrt x\to0$. En déduire la limite de $\sqrt x\,S(x)$.

#### Solution
Comme $e^{ix}=1+ix+o(x)$ quand $x\to0$ :

$$
\frac{e^{ix}-1}{ix}\xrightarrow[x\to0^+]{}1
$$

Notons $\ell=(1+i)\sqrt{\frac{\pi}{2}}\neq0$ la limite de Q26. L'inégalité de Q25 multipliée par $\sqrt x$ donne

$$
\left|\frac{e^{ix}-1}{ix}\,\sqrt x\,S(x)-I(x)\right|\le C\sqrt x\xrightarrow[x\to0^+]{}0
$$

Donc $\frac{e^{ix}-1}{ix}\,\sqrt x\,S(x)\to\ell$, puis $\sqrt x\,S(x)\to\ell$. Comme $\ell\neq0$ :

$$
\boxed{S(x)\underset{x\to0^+}{\sim}\frac{\ell}{\sqrt x}=(1+i)\sqrt{\frac{\pi}{2x}}}
$$

> [!METHODE]
> En $0^+$, $|S(x)|\sim\sqrt{\frac{\pi}{x}}$ : même ordre de grandeur que la somme $\sum_{n\le N}\frac{1}{\sqrt n}\sim2\sqrt N$ tronquée à $N\sim\frac1x$. Pour obtenir un équivalent, il suffit d'une limite non nulle de $\sqrt x\,S(x)$.

## Bilan

**Méthodes à retenir** :

- **Probabilités** : fonction génératrice d'une loi géométrique $G(z)=\frac{pz}{1-(1-p)z}$, $\mathbb{E}(X)=G'(1)=\frac1p$ ; tirage sans remise parmi $N$ codes → loi uniforme, $\mathbb{E}(X)=\frac{N+1}{2}$ ; tirage avec remise → loi géométrique, $\mathbb{E}(X)=N$ (Q1–Q4) ; Python : boucle `while` avec compteur d'essais, cryptage par compréhension de liste (Q5–Q6).
- **Intégrales à borne variable et généralisées** : $H'=e^{ix^2}$ (TFA), parité, série entière intégrée terme à terme ; changement de variable $u=t^2$ ; IPP en coupant en $u=2\pi$ pour éviter la singularité en 0, reste $\int\frac{e^{iu}}{u^{3/2}}du$ absolument convergent → convergence de $\int_0^{+\infty}e^{it^2}dt$ (Q7–Q12) ; méthode des rectangles `I(f,a,b,n)` et `H(x,n)` (Q13–Q14).
- **Théorèmes d'intégration sous le signe somme** : convergence dominée (domination par $\frac{1}{\sqrt{t^4+1}}$, limite simple nulle en $\pm\infty$) pour $g$ définie, continue, de limite nulle (Q16–Q17) ; dérivation sous le signe $\int$ sur $\mathbb{R}^*$ avec domination $C e^{-ct^2}$, donnant $g'(x)=-2\sqrt\pi e^{ix^2}$ via $\int e^{-x^2t^2}dt=\frac{\sqrt\pi}{x}$ (Q18–Q19) ; DES dans $\mathbb{C}(X)$ de $\frac{1}{X^2-i}$, intégrales $\int_{-\infty}^{+\infty}\frac{dt}{t^2\mp\sqrt2\,t+1}=\pi\sqrt2$ et $g(0)=\frac{(1+i)\pi}{\sqrt2}$ (Q20) ; raccordement $g(x)=g(0)-2\sqrt\pi H(x)$ et valeurs de Fresnel $\frac{(1+i)\sqrt{2\pi}}{4}$, $\frac{\sqrt{2\pi}}{4}$ (Q21).
- **Séries de fonctions** : transformation d'Abel (lemme d'Abel) + somme géométrique bornée par $\frac{1}{\sin(x/2)}$ → convergence de $S$ sur $]0,2\pi[$ (Q22–Q24) ; comparaison terme à terme série/intégrale, à $\frac{1}{4k^{3/2}}$ près (Q25) ; changement de variable $t=\frac{u^2}{x}$ ramenant à l'intégrale de Fresnel : $I(x)\to(1+i)\sqrt{\frac{\pi}{2}}$ et $S(x)\sim(1+i)\sqrt{\frac{\pi}{2x}}$ en $0^+$ (Q26–Q27).

**Pré-requis à revoir** : lois usuelles discrètes et fonctions génératrices ; séries entières et intégration terme à terme ; IPP, changement de variable et intégrabilité pour les intégrales généralisées ; convergence dominée et dérivation sous le signe $\int$ (hypothèses de domination) ; DES dans $\mathbb{C}(X)$ ; transformation d'Abel ; bases de Python (`while`, `input`, compréhensions, `cmath.exp`).

**Questions classiques transposables à d'autres sujets** : Q1/Q4 (loi géométrique et espérance $1/p$), Q11–Q12 (IPP pour une intégrale oscillante, ex. $\int_0^{+\infty}\frac{\sin t}{t}dt$), Q17 (limite d'une intégrale dépendant d'un paramètre par CD), Q19 (intégrale gaussienne avec paramètre), Q20 (intégrales en arctangente), Q22 (lemme d'Abel), Q25–Q27 (comparaison série/intégrale et équivalent en un bord).

**Source** : énoncé officiel (PDF), formules relues sur l'original. Aucune figure dans le sujet.
