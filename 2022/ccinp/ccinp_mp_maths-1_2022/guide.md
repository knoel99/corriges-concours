# CCINP MP — Maths 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Mathématiques 1 du concours CCINP, filière MP, session 2022 (durée 4 h, **calculatrices interdites**). Le sujet comporte un **exercice** et un **problème** largement indépendants, soit **27 questions** :

- **Exercice (Q1–Q6)** — « M. Toutlemonde a oublié le code de sa porte » : loi géométrique (fonction génératrice, espérance), probabilité de succès d'un essai, loi du nombre d'essais selon que le tirage se fait sans remise (loi uniforme) ou avec remise (loi géométrique), puis deux questions Python (simulation de la recherche du code, cryptage par $c\mapsto(c+5)\bmod 10$) ;
- **Problème — Intégrales de Fresnel (Q7–Q27)**, en trois parties :
  - **Partie I (Q7–Q14)** : étude de $H(x)=\int_0^x e^{it^2}\,dt$ — régularité, parité, série entière, changement de variable $u=t^2$, intégration par parties, convergence de $\int_0^{+\infty}e^{it^2}\,dt$, méthodes des rectangles en Python ;
  - **Partie II (Q15–Q21)** : calcul des intégrales de Fresnel via $g(x)=\int_{-\infty}^{+\infty}\frac{e^{-x^2(t^2-i)}}{t^2-i}\,dt$ — convergence dominée, dérivation sous le signe intégral, décomposition en éléments simples de $\frac{1}{X^2-i}$, valeur de $g(0)$, puis valeurs de $\int_0^{+\infty}e^{it^2}\,dt$, $\int_0^{+\infty}\cos t^2\,dt$, $\int_0^{+\infty}\sin t^2\,dt$ ;
  - **Partie III (Q22–Q27)** : étude de $S(x)=\sum_{n\ge1}\frac{e^{inx}}{n}$ sur $]0,2\pi[$ — transformation d'Abel, somme géométrique, comparaison série/intégrale, limite de $I(x)=x\int_1^{+\infty}\frac{e^{itx}}{t}\,dt$ et équivalent de $S(x)$ en $0^+$.

**Notions du programme mobilisées** : probabilités discrètes (loi géométrique, fonction génératrice $\mathbb{E}(z^X)$) ; séries entières (exponentielle) et intégration terme à terme ; intégrales à borne variable, IPP, critère de Cauchy pour les intégrales généralisées ; théorèmes de convergence dominée et de dérivation sous le signe $\int$ ; décomposition en éléments simples dans $\mathbb{C}(X)$ ; transformation d'Abel (sommation par parties) ; comparaison série/intégrale ; algorithmique Python (boucles `while`, fonctions, nombres complexes `1j`).

**Difficulté et gestion du temps** : 4 h pour 27 questions, soit environ 9 minutes par question en moyenne. Les questions courtes et très classiques (Q2–Q4, Q8, Q15, Q22, Q23) doivent être enchaînées sans s'arrêter ; les quatre questions Python (Q5, Q6, Q13, Q14) sont rapides et rapportent des points sûrs. Les questions plus délicates sont Q11–Q12 (IPP sur une intégrale singulière en 0 — penser à couper en $2\pi$), Q17–Q18 (théorèmes d'intégration sous le signe somme), Q20 (DES dans $\mathbb{C}(X)$ et intégrales de $\frac{1}{t^4+1}$), Q25–Q27 (Abel et comparaisons). **Questions abordables à ne pas manquer** : Q1–Q4, Q6, Q8–Q10, Q13–Q15, Q19, Q22–Q24.

**Limite de la source** : extraction texte de l'énoncé ; quelques formules (Q10, Q11, Q20, Q21, Q25) y sont partiellement illisibles et ont été restituées par le calcul, avec cohérence interne des résultats (voir la revue). Aucune figure.

## Exercice — Deviner un code à 4 chiffres

**Rappel de cours.** Loi géométrique de paramètre $p\in\,]0,1[$ sur $\mathbb{N}^*$ : $\mathbb{P}(X=k)=(1-p)^{k-1}p$ ; fonction génératrice $G_X(z)=\mathbb{E}(z^X)=\sum_k\mathbb{P}(X=k)z^k$, définie au voisinage de 1, avec $\mathbb{E}(X)=G_X'(1)$ (et plus généralement $\mathbb{E}(X(X-1)\cdots(X-k+1))=G_X^{(k)}(1)$). Loi uniforme sur $\{1,\dots,N\}$ : $\mathbb{P}(X=k)=\frac1N$ et $\mathbb{E}(X)=\frac{N+1}{2}$.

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

On dérive : $G_X'(z)=\frac{p}{(1-(1-p)z)^2}$, d'où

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
Par symétrie des $10^4$ codes, la position $X$ du bon code est uniforme sur $\{1,\dots,10^4\}$ :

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

**Rappels de cours.** Théorème fondamental de l'analyse : si $f$ est continue, $x\mapsto\int_0^x f$ est $C^1$ de dérivée $f$. Série entière de l'exponentielle : $e^z=\sum\frac{z^n}{n!}$ (rayon $+\infty$), intégrable terme à terme sur tout segment. Intégration par parties sur $[a,b]$ avec $a>0$ pour des intégrales singulières en 0. Critère de Cauchy pour les intégrales généralisées : $\int_a^{+\infty}f$ converge ssi $\forall\varepsilon>0,\exists A,\forall x_2>x_1>A,\left|\int_{x_1}^{x_2}f\right|\le\varepsilon$. Méthode des rectangles : $\int_a^b f\approx\frac{b-a}{n}\sum_{k=0}^{n-1}f(a+kh)$.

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
$u=t^2$, $t=\sqrt u$, $dt=\frac{du}{2\sqrt u}$, et $u$ parcourt $[0,x^2]$ :

$$
\boxed{H(x)=\int_0^{x^2}\frac{e^{iu}}{2\sqrt u}\,du\qquad(x>0)}
$$

> [!PIEGE]
> Le Jacobien est $\frac{1}{2\sqrt u}$, pas $\frac{1}{2u}$ : poser $u=t^2$ donne $dt=\frac{du}{2t}=\frac{du}{2\sqrt u}$.

### Q11
> [!INDICATION]
> Partir de Q10 et écrire $H(x)-H(2\pi)$ comme intégrale sur $[2\pi,x^2]$ (licite car $x^2>2\pi$), puis intégrer par parties en écrivant $e^{iu}=\frac{1}{i}\frac{d}{du}(e^{iu})$.

> [!INDICATION]
> Le bord inférieur fait intervenir $e^{2\pi i}=1$ ; le reste est une intégrale de $\frac{e^{iu}}{u^{3/2}}$.

#### Solution
Pour $x>2\pi$ (i.e. $x^2>4\pi^2>2\pi$) :

$$
H(x)-H(2\pi)=\int_{2\pi}^{x^2}\frac{e^{iu}}{2\sqrt u}\,du
$$

IPP avec $v=\frac{1}{2\sqrt u}$, $dw=e^{iu}du$, $w=\frac{e^{iu}}{i}$ :

$$
H(x)-H(2\pi)=\left[\frac{e^{iu}}{2i\sqrt u}\right]_{2\pi}^{x^2}+\frac{1}{4i}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du
$$

$$
\boxed{H(x)-H(2\pi)=-\frac{i\,e^{ix^2}}{2x}+\frac{i}{2\sqrt{2\pi}}-\frac{i}{4}\int_{2\pi}^{x^2}\frac{e^{iu}}{u^{3/2}}\,du}
$$

> [!PIEGE]
> On ne peut pas intégrer par parties directement sur $[0,x^2]$ : le bord en $u=0$ de $\frac{e^{iu}}{2i\sqrt u}$ n'existe pas. C'est pourquoi on coupe en $2\pi$ (d'où la condition $x^2>2\pi$).

### Q12
> [!INDICATION]
> Reprendre le calcul de Q11 entre $x_1^2$ et $x_2^2$ (avec $x_2>x_1>2\pi$) pour majorer $|H(x_2)-H(x_1)|$ par une quantité qui tend vers 0 quand $x_1\to+\infty$.

> [!INDICATION]
> Conclure avec le critère de Cauchy pour les intégrales généralisées.

#### Solution
Le même IPP sur $[x_1^2,x_2^2]$ donne, avec $|e^{iu}|=1$ :

$$
|H(x_2)-H(x_1)|\le\frac{1}{2x_1}+\frac{1}{2x_2}+\frac14\int_{x_1^2}^{x_2^2}u^{-3/2}\,du
$$

$$
|H(x_2)-H(x_1)|\le\frac{1}{2x_1}+\frac{1}{2x_2}+\frac12\left(\frac{1}{x_1}-\frac{1}{x_2}\right)=\frac{1}{x_1}\xrightarrow[x_1\to+\infty]{}0
$$

Par le critère de Cauchy, $H(x)$ a une limite quand $x\to+\infty$ :

$$
\boxed{\int_0^{+\infty}e^{it^2}\,dt\text{ converge}}
$$

> [!METHODE]
> Pour prouver la convergence d'une intégrale généralisée oscillante : IPP pour faire apparaître un reste absolument convergent ($\int u^{-3/2}$) plus un bord qui tend vers 0, puis critère de Cauchy.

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

**Rappels de cours.** $|e^z|=e^{\operatorname{Re}z}$, $|z|=\sqrt{(\operatorname{Re}z)^2+(\operatorname{Im}z)^2}$. Théorème de convergence dominée : si $f_n\to f$ p.p. et $|f_n|\le g$ intégrable, alors $\int f_n\to\int f$. Théorème de dérivation sous le signe $\int$ : si $\frac{\partial f}{\partial x}$ est dominée (localement en $x$) par une fonction intégrable en $t$, alors $\frac{d}{dx}\int f=\int\frac{\partial f}{\partial x}$. Décomposition en éléments simples dans $\mathbb{C}(X)$ : racines de $X^2-i$. Valeur admise : $\int_{-\infty}^{+\infty}e^{-t^2}\,dt=\sqrt\pi$. Changement de variable $u=xt$ dans une intégrale gaussienne.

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
$f(x,-t)=f(x,t)$, donc $g(x)=2\int_0^{+\infty}f(x,t)\,dt$. D'après Q15,

$$
|f(x,t)|=\frac{e^{-x^2t^2}}{\sqrt{t^4+1}}\le\frac{1}{\sqrt{t^4+1}}
$$

intégrable sur $[0,+\infty[$ (équivalent à $1/t^2$). Si $x_n\to x$, $f(x_n,t)\to f(x,t)$ pour tout $t$ et la domination est indépendante de $n$ : par convergence dominée, $g(x_n)\to g(x)$.

$$
\boxed{g\text{ est définie et continue sur }\mathbb{R}}
$$

### Q17
> [!INDICATION]
> Appliquer le théorème de convergence dominée à $f(x_n,t)$ avec la domination de Q16 ; la limite simple est nulle pour $t\neq0$.

> [!INDICATION]
> Pour la limite en $-\infty$, utiliser la parité de $g$ (qui vient de celle de $f$ en $t$).

#### Solution
Pour $t\neq0$, $e^{-x_n^2t^2}\to0$ donc $f(x_n,t)\to0$ ; comme $|f(x_n,t)|\le\frac{1}{\sqrt{t^4+1}}$ intégrable, la convergence dominée donne

$$
\lim_{n}g(x_n)=\int_{-\infty}^{+\infty}0\,dt=0
$$

pour toute suite $x_n\to+\infty$, d'où $\lim_{x\to+\infty}g(x)=0$. La parité $g(-x)=g(x)$ donne aussi

$$
\boxed{\lim_{x\to+\infty}g(x)=\lim_{x\to-\infty}g(x)=0}
$$

> [!METHODE]
> Pour la limite en l'infini d'une intégrale dépendant d'un paramètre : convergence dominée avec une domination indépendante du paramètre, et limite simple nulle presque partout.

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

intégrable en $t$. Donc $g$ est $C^1$ sur $\mathbb{R}^*$ et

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
> Pour $g(0)$, utiliser plutôt $\frac{1}{t^2-i}=\frac{t^2+i}{t^4+1}$ et les intégrales de $\frac{1}{t^4+1}$ et $\frac{t^2}{t^4+1}$ (obtenues via $\frac{t^2\pm\sqrt2 t+1}{t^4+1}=\frac{1}{t^2\mp\sqrt2 t+1}$ et un arctangente).

#### Solution
Avec $a=\frac{1+i}{\sqrt2}$ (vérifier $a^2=i$) :

$$
\boxed{\frac{1}{X^2-i}=\frac{1-i}{2\sqrt2}\left(\frac{1}{X-\frac{1+i}{\sqrt2}}-\frac{1}{X+\frac{1+i}{\sqrt2}}\right)}
$$

L'énoncé admet ensuite une décomposition réelle faisant intervenir $X^4+1=(X^2-\sqrt2 X+1)(X^2+\sqrt2 X+1)$. On retient $\frac{1}{X^2-i}=\frac{X^2+i}{X^4+1}$. Alors $\frac{t^2-\sqrt2 t+1}{t^4+1}=\frac{1}{t^2+\sqrt2 t+1}$ et, par $u=\sqrt2 t+1$ :

$$
\int_{-\infty}^{+\infty}\frac{t^2-\sqrt2 t+1}{t^4+1}\,dt=\int_{-\infty}^{+\infty}\frac{dt}{(t+\frac{1}{\sqrt2})^2+\frac12}=\pi\sqrt2
$$

$$
\boxed{\int_{-\infty}^{+\infty}\frac{t^2-\sqrt2 t+1}{t^4+1}\,dt=\pi\sqrt2}
$$

Par symétrie $t\mapsto-t$, $\int_{-\infty}^{+\infty}\frac{t^2+\sqrt2 t+1}{t^4+1}\,dt=\pi\sqrt2$. Comme $t^2+1$ est la demi-somme des deux numérateurs, $\int\frac{t^2+1}{t^4+1}=\pi\sqrt2$, et par $t\mapsto1/t$ les deux intégrales $\int\frac{dt}{t^4+1}$ et $\int\frac{t^2 dt}{t^4+1}$ sont égales :

$$
\boxed{\int_{-\infty}^{+\infty}\frac{dt}{t^4+1}=\int_{-\infty}^{+\infty}\frac{t^2\,dt}{t^4+1}=\frac{\pi\sqrt2}{2}}
$$

Enfin :

$$
g(0)=\int_{-\infty}^{+\infty}\frac{dt}{t^2-i}=\int_{-\infty}^{+\infty}\frac{t^2+i}{t^4+1}\,dt
$$

$$
\boxed{g(0)=\frac{\pi\sqrt2}{2}+i\frac{\pi\sqrt2}{2}=\frac{(1+i)\pi}{\sqrt2}}
$$

> [!METHODE]
> Pour $\int_{-\infty}^{+\infty}\frac{dt}{t^4+1}$ : soit DES réelle avec $t^4+1=(t^2+\sqrt2t+1)(t^2-\sqrt2t+1)$ et arctangentes, soit le truc $t\mapsto1/t$ qui échange $\frac{1}{t^4+1}$ et $\frac{t^2}{t^4+1}$ après division par $t^2$ (forme $d(t-1/t)$).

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

Cette partie établit la convergence de $S(x)=\sum_{n\ge1}\frac{e^{inx}}{n}$ sur $]0,2\pi[$ par la transformation d'Abel (Q22–Q24), puis compare $S(x)$ à une intégrale (Q25) pour trouver un équivalent en $0^+$ (Q26–Q27).

**Rappels de cours.** Transformation d'Abel (sommation par parties) : $\sum a_n(b_n-b_{n-1})=\sum(a_n-a_{n+1})b_n+a_{N+1}b_N-a_1b_0$. Si $(a_n)$ positive décroissante de limite nulle et $(b_n)$ bornée, alors $\sum a_n(b_n-b_{n-1})$ converge (critère d'Abel/Dirichlet). Somme géométrique : $\sum_{k=1}^n r^k=r\frac{1-r^n}{1-r}$ pour $r\neq1$, et $|1-e^{ix}|=2|\sin(x/2)|$. Comparaison série/intégrale : si $|u_k-\int_k^{k+1}v(t)dt|\le\frac{C}{k^2}$, alors $|\sum u_k-\int v|$ est bornée. Croissance comparée : $x\ln x\to0$ en $0^+$.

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
> Appliquer Q22 avec $a_n=\frac1n$ et $b_n=\sum_{k=1}^n e^{ikx}$ (et $b_0=0$) : vérifier que $b_n-b_{n-1}=e^{inx}$.

> [!INDICATION]
> Q23 borne $|b_n|$ par $\frac{1}{\sin(x/2)}$ pour $x\in\,]0,2\pi[$ : la suite $(b_n)$ est bornée.

#### Solution
Pour $x\in\,]0,2\pi[$, $\sin(x/2)>0$ et

$$
|b_n|=\left|e^{i(n+1)x/2}\frac{\sin(nx/2)}{\sin(x/2)}\right|\le\frac{1}{\sin(x/2)}
$$

La suite $(b_n)$ est bornée, $(a_n)=(\frac1n)$ est positive décroissante de limite nulle, donc Q22 s'applique :

$$
\boxed{S(x)=\sum_{n=1}^{+\infty}\frac{e^{inx}}{n}\text{ est définie pour tout }x\in\,]0,2\pi[}
$$

### Q25
> [!INDICATION]
> Remarquer que $\frac{e^{i(k+1)x}-e^{ikx}}{ikx}=\frac{e^{ix}-1}{ix}\cdot\frac{e^{ikx}}{k}$, puis sommer l'inégalité admise de $k=1$ à $N$ (les morceaux d'intégrale se recollent).

> [!INDICATION]
> Majorer $\sum_{k\ge1}\frac{3}{4k^2}$ par $\frac{\pi^2}{8}$ et passer à la limite $N\to+\infty$.

#### Solution
En sommant l'inégalité admise :

$$
\left|\frac{e^{ix}-1}{ix}\sum_{k=1}^{N}\frac{e^{ikx}}{k}-\int_1^{N+1}\frac{e^{itx}}{t}\,dt\right|\le\sum_{k=1}^{N}\frac{3}{4k^2}\le\frac{\pi^2}{8}
$$

À la limite $N\to+\infty$ (Q24 pour la série, IPP pour l'intégrale) :

$$
\boxed{\exists C>0\ (C=\tfrac{\pi^2}{8}),\ \forall x\in\,]0,2\pi[\ :\ \left|\frac{e^{ix}-1}{ix}\,S(x)-\int_1^{+\infty}\frac{e^{itx}}{t}\,dt\right|\le C}
$$

### Q26
> [!INDICATION]
> Par le changement $u=tx$, montrer $I(x)=x\int_x^{+\infty}\frac{e^{iu}}{u}\,du$.

> [!INDICATION]
> Couper en $\int_x^1+\int_1^{+\infty}$ ; sur $]0,1]$ écrire $e^{iu}=1+(e^{iu}-1)$ avec $|e^{iu}-1|\le u$ ; conclure avec $x\ln x\to0$.

#### Solution
$$
I(x)=x\int_1^{+\infty}\frac{e^{itx}}{t}\,dt=x\int_x^{+\infty}\frac{e^{iu}}{u}\,du
$$

$\int_1^{+\infty}\frac{e^{iu}}{u}\,du$ converge (IPP), donc $x\int_1^{+\infty}\to0$. Et

$$
\int_x^1\frac{e^{iu}}{u}\,du=\int_x^1\frac{du}{u}+\int_x^1\frac{e^{iu}-1}{u}\,du=-\ln x+O(1)
$$

donc $x\int_x^1\frac{e^{iu}}{u}\,du=-x\ln x+O(x)\to0$. D'où

$$
\boxed{\lim_{x\to0^+}I(x)=0}
$$

> [!PIEGE]
> La majoration naïve $|I(x)|\le x\int_x^{+\infty}\frac{du}{u}$ est divergente : il faut exploiter l'oscillation de $e^{iu}$ (ou le développement $e^{iu}=1+O(u)$) près de 0.

### Q27
> [!INDICATION]
> $\frac{e^{ix}-1}{ix}\to1$ quand $x\to0^+$ (taux d'accroissement de l'exponentielle).

> [!INDICATION]
> Q25 donne $\frac{e^{ix}-1}{ix}S(x)=\frac{I(x)}{x}+O(1)$ ; or $\frac{I(x)}{x}=\int_x^{+\infty}\frac{e^{iu}}{u}\,du=-\ln x+O(1)$ d'après Q26. Conclure.

#### Solution
$$
\frac{e^{ix}-1}{ix}\xrightarrow[x\to0^+]{}1
$$

Q25 s'écrit $\frac{e^{ix}-1}{ix}S(x)=\frac{I(x)}{x}+O(1)$ avec $\frac{I(x)}{x}\sim-\ln x\to+\infty$ (Q26). Comme $\frac{e^{ix}-1}{ix}\to1$ :

$$
\boxed{S(x)\sim\frac{I(x)}{x}\sim-\ln x\qquad(x\to0^+)}
$$

> [!METHODE]
> En $0^+$, la série $S(x)=\sum\frac{e^{inx}}{n}$ diverge comme $-\ln x$ : c'est le même ordre de grandeur que la série harmonique tronquée à $N\sim1/x$, cohérent avec $\sum_{n\le N}\frac1n\sim\ln N$.

## Bilan

**Méthodes à retenir** :

- **Probabilités** : fonction génératrice d'une loi géométrique $G(z)=\frac{pz}{1-(1-p)z}$, $\mathbb{E}(X)=G'(1)=\frac1p$ ; tirage sans remise parmi $N$ codes → loi uniforme, $\mathbb{E}(X)=\frac{N+1}{2}$ ; tirage avec remise → loi géométrique, $\mathbb{E}(X)=N$ (Q1–Q4) ; Python : boucle `while` avec compteur d'essais, cryptage par compréhension de liste (Q5–Q6).
- **Intégrales à borne variable et généralisées** : $H'=e^{ix^2}$ (TFA), parité, série entière intégrée terme à terme ; changement de variable $u=t^2$ ; IPP en coupant en $2\pi$ pour éviter la singularité en 0, puis $|H(x_2)-H(x_1)|\le\frac1{x_1}$ et critère de Cauchy → convergence de $\int_0^{+\infty}e^{it^2}dt$ (Q7–Q12) ; méthode des rectangles `I(f,a,b,n)` et `H(x,n)` (Q13–Q14).
- **Théorèmes d'intégration sous le signe somme** : convergence dominée (domination par $\frac{1}{\sqrt{t^4+1}}$, limite simple nulle en $\pm\infty$) pour $g$ définie, continue, de limite nulle (Q16–Q17) ; dérivation sous le signe $\int$ sur $\mathbb{R}^*$ avec domination $C e^{-ct^2}$, donnant $g'(x)=-2\sqrt\pi e^{ix^2}$ via $\int e^{-x^2t^2}dt=\frac{\sqrt\pi}{x}$ (Q18–Q19) ; DES dans $\mathbb{C}(X)$ de $\frac{1}{X^2-i}$ et intégrales de $\frac{1}{t^4+1}$ (Q20) ; raccordement $g(x)=g(0)-2\sqrt\pi H(x)$ et valeurs de Fresnel $\frac{(1+i)\sqrt{2\pi}}{4}$, $\frac{\sqrt{2\pi}}{4}$ (Q21).
- **Séries de fonctions** : transformation d'Abel (lemme d'Abel) + somme géométrique bornée par $\frac{1}{\sin(x/2)}$ → convergence de $S$ sur $]0,2\pi[$ (Q22–Q24) ; comparaison terme à terme série/intégrale $\frac{e^{ikx}}{k}\approx\int_k^{k+1}\frac{e^{itx}}{t}dt$ à $\frac{3}{4k^2}$ près (Q25) ; $I(x)\to0$ et $S(x)\sim-\ln x$ en $0^+$ (Q26–Q27).

**Pré-requis à revoir** : lois usuelles discrètes et fonctions génératrices ; séries entières et intégration terme à terme ; IPP et critère de Cauchy pour les intégrales généralisées ; convergence dominée et dérivation sous le signe $\int$ (hypothèses de domination) ; DES dans $\mathbb{C}(X)$ ; transformation d'Abel ; bases de Python (`while`, `input`, compréhensions, `cmath.exp`).

**Questions classiques transposables à d'autres sujets** : Q1/Q4 (loi géométrique et espérance $1/p$), Q11–Q12 (IPP + Cauchy pour une intégrale oscillante, ex. $\int_0^{+\infty}\frac{\sin t}{t}dt$), Q17 (limite d'une intégrale dépendant d'un paramètre par CD), Q19 (intégrale gaussienne avec paramètre), Q20 (intégrales de $\frac{1}{t^4+1}$), Q22 (lemme d'Abel), Q25–Q27 (comparaison série/intégrale et équivalent en un bord).

**Limites de la source** : extraction texte sans OCR des formules ; les énoncés de Q10, Q11, Q20, Q21, Q25 ont été restitués par le calcul (les résultats sont cohérents entre eux et avec les valeurs classiques des intégrales de Fresnel) — voir la revue. Aucune figure dans le sujet.
