# BCE ECG — Maths approfondies (ESSEC-HEC) 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/097f87b02c143fcbe535efa64ae13bf48ede26df#diff-b3b4301ee268d239068a16573701429497e657f458531f7d41df9c26589db290) |

## Présentation du sujet

Épreuve de **Mathématiques approfondies (ESSEC-HEC)** du concours **BCE**, filière **ECG**, session **2023** (code sujet 282, jeudi 27 avril 2023, 4 heures, calculatrice interdite).

Le sujet, **34 questions en trois parties**, étudie le **problème des moments** $\mathcal{M}^*(J)$ : étant donnés une suite réelle $(u_k)_{k\in\mathbb{N}}$ avec $u_0 = 1$ et un intervalle $J$, on cherche une variable aléatoire $X$ admettant une densité $f$ continue sur $J$, nulle hors de $J$, et telle que $m_k(X) = E(X^k) = u_k$ pour tout $k$. Deux questions reviennent : à quelles conditions une solution existe-t-elle, et est-elle unique ?

- **Partie I (Q1)** : moments des lois uniforme et exponentielle ;
- **Partie II (Q2–Q17)**, problème de Stieltjes ($J = \mathbb{R}_+$) : conditions nécessaires portant sur les matrices $H_n$ et $G_n$, test en Python, puis non-unicité de la solution grâce à la fonction $g(x) = e^{-x^{1/4}}\sin(x^{1/4})$ ;
- **Partie III (Q18–Q34)**, problème de Hausdorff ($J = [0,1]$) : conditions nécessaires, test en Python, unicité parmi les densités de classe $C^1$ (polynômes de Bernstein), puis problème tronqué (fonction $G$ de deux variables).

**Notions mobilisées** : théorème de transfert, intégrales impropres (comparaison, intégration par parties, changement de variable), matrices symétriques et formes quadratiques, suites récurrentes matricielles, loi binomiale, inégalité des accroissements finis, formule de Taylor avec reste intégral, dérivées partielles, hessienne et extremums, Python (`numpy`).

**Difficulté et gestion du temps** : le sujet est long, mais les parties II et III sont largement indépendantes et beaucoup de questions donnent le résultat à établir. **Questions abordables à ne pas manquer** : Q1, Q2, Q9 à Q14 (calculs guidés), Q18, Q20, Q22, Q26, Q29 à Q31, Q33(b), Q33(c). Les questions les plus délicates sont Q7(b), Q16–Q17 (construire soi-même le contre-exemple), Q28 (penser à la loi binomiale), Q33(a) (dérivation à la main d'une intégrale à paramètre) et les deux programmes Python (Q8, Q24), qui demandent de bien gérer le décalage d'indices.

**Idée directrice** : presque toutes les conditions nécessaires s'obtiennent en écrivant qu'une intégrale d'une fonction positive contre la densité $f$ est positive.

## Partie I — Questions préliminaires

**Rappel de cours** : si $X$ a pour densité $f$, $X^k$ admet une espérance si et seulement si $\int_{-\infty}^{+\infty} x^kf(x)\,\mathrm{d}x$ converge absolument, et alors $E(X^k)$ est la valeur de cette intégrale (théorème de transfert). Pour tout $k \in \mathbb{N}$, $\Gamma(k+1) = \int_0^{+\infty} y^ke^{-y}\,\mathrm{d}y = k!$.

### Q1
> [!INDICATION]
> Écrire une densité de $X$ dans chaque cas, puis appliquer le théorème de transfert à $x \mapsto x^k$ : il faut justifier la convergence de l'intégrale avant de la calculer.

> [!INDICATION]
> Pour la loi exponentielle, se ramener à la fonction $\Gamma$ par le changement de variable affine $y = \lambda x$.

#### Solution
**(a)** Une densité de $X$ vaut $1$ sur $[0,1]$ et $0$ ailleurs. Pour tout $k \in \mathbb{N}$, la fonction $x \mapsto x^k$ est continue sur le segment $[0,1]$ : par le théorème de transfert, $X$ admet un moment d'ordre $k$ et

$$\boxed{m_k(X) = \int_0^1 x^k\,\mathrm{d}x = \frac{1}{k+1}}$$

**(b)** Une densité de $X$ est $f(x) = \lambda e^{-\lambda x}$ si $x \geq 0$, $f(x) = 0$ sinon. Soit $k \in \mathbb{N}$. La fonction $x \mapsto x^k\lambda e^{-\lambda x}$ est continue et positive sur $\mathbb{R}_+$, et négligeable devant $\frac{1}{x^2}$ en $+\infty$ (croissances comparées) : l'intégrale $\int_0^{+\infty} x^k \lambda e^{-\lambda x}\,\mathrm{d}x$ converge absolument, donc $X$ admet un moment d'ordre $k$. Le changement de variable affine $y = \lambda x$ donne

$$m_k(X) = \frac{1}{\lambda^k}\int_0^{+\infty} y^k e^{-y}\,\mathrm{d}y$$

et comme $\int_0^{+\infty} y^k e^{-y}\,\mathrm{d}y = \Gamma(k+1) = k!$ :

$$\boxed{m_k(X) = \frac{k!}{\lambda^k}}$$

## Partie II — Le problème de Stieltjes

**Rappel de cours** : une matrice symétrique réelle est diagonalisable et ses valeurs propres sont réelles. Si $AW = \lambda W$, alors ${}^tWAW = \lambda\|W\|^2$ : le signe de la forme quadratique $W \mapsto {}^tWAW$ donne celui des valeurs propres. Pour une intégrale impropre, on intègre par parties sur un segment $[0,A]$ puis on fait tendre $A$ vers $+\infty$ ; un changement de variable de classe $C^1$ strictement monotone conserve la nature de l'intégrale.

### Q2
> [!INDICATION]
> Appliquer la définition coefficient par coefficient : en ligne $i$ et colonne $j$, l'indice de $u$ vaut $i+j-2$ pour $H_n$ et $i+j-1$ pour $G_n$.

#### Solution
$$\boxed{H_3 = \begin{pmatrix} u_0 & u_1 & u_2 \\ u_1 & u_2 & u_3 \\ u_2 & u_3 & u_4 \end{pmatrix}}$$

$$\boxed{G_3 = \begin{pmatrix} u_1 & u_2 & u_3 \\ u_2 & u_3 & u_4 \\ u_3 & u_4 & u_5 \end{pmatrix}}$$

### Q3
> [!INDICATION]
> Pour (1), calculer d'abord la $i$-ième composante du vecteur colonne $H_nW$, puis multiplier à gauche par ${}^tW$.

> [!INDICATION]
> Pour (2), remplacer chaque $u_{i+j-2}$ par l'intégrale qui le définit (théorème de transfert) et reconnaître le produit de deux sommes.

#### Solution
La $i$-ième composante de $H_nW$ est $\sum_{j=1}^n u_{i+j-2}\alpha_j$. En multipliant à gauche par ${}^tW$ :

$${}^tW H_n W = \sum_{i=1}^n \alpha_i \sum_{j=1}^n u_{i+j-2}\,\alpha_j = \sum_{i=1}^n\sum_{j=1}^n \alpha_i\alpha_j u_{i+j-2}$$

ce qui est (1). Comme $X$ est solution de $\mathcal{M}^*(\mathbb{R}_+)$ et que $f$ est nulle hors de $\mathbb{R}_+$, le théorème de transfert donne, pour tout $k \in \mathbb{N}$ :

$$u_k = \int_0^{+\infty} x^k f(x)\,\mathrm{d}x$$

Toutes ces intégrales convergent ; par linéarité de l'intégrale, avec $x^{i+j-2} = x^{i-1}x^{j-1}$ :

$$\begin{aligned} {}^tW H_n W &= \int_0^{+\infty} \Big(\sum_{i=1}^n \alpha_i x^{i-1}\Big)\Big(\sum_{j=1}^n \alpha_j x^{j-1}\Big) f(x)\,\mathrm{d}x \\ &= \int_0^{+\infty} (P(x))^2 f(x)\,\mathrm{d}x \end{aligned}$$

ce qui est (2).

### Q4
> [!INDICATION]
> Prendre un vecteur propre $W$ associé à une valeur propre $\lambda$ et calculer ${}^tWH_nW$ de deux façons : avec $H_nW = \lambda W$, puis avec (2).

#### Solution
$H_n$ est symétrique réelle (son coefficient $u_{i+j-2}$ est symétrique en $i$ et $j$) : ses valeurs propres sont réelles. Soit $\lambda$ une valeur propre et $W \neq 0$ un vecteur propre associé. Alors ${}^tWH_nW = \lambda\,{}^tWW = \lambda\|W\|^2$. Or, d'après (2), ${}^tWH_nW$ est l'intégrale d'une fonction positive ($f \geq 0$), donc ${}^tWH_nW \geq 0$. Comme $\|W\|^2 > 0$ :

$$\boxed{\lambda = \frac{{}^tWH_nW}{\|W\|^2} \geq 0}$$

Toutes les valeurs propres de $H_n$ sont positives.

> [!METHODE]
> Pour étudier le signe des valeurs propres d'une matrice symétrique $A$, on étudie le signe de ${}^tWAW$ pour tout $W$ : c'est souvent plus simple que de chercher les valeurs propres.

### Q5
> [!INDICATION]
> Reprendre Q3 avec $u_{i+j-1}$ : un facteur $x$ supplémentaire apparaît dans l'intégrale. Où sert l'hypothèse $J = \mathbb{R}_+$ ?

#### Solution
Le même calcul qu'en Q3, avec $u_{i+j-1} = \int_0^{+\infty} x\,x^{i-1}x^{j-1}f(x)\,\mathrm{d}x$, donne pour tout $W$ :

$$\boxed{{}^tW G_n W = \int_0^{+\infty} x\,(P(x))^2 f(x)\,\mathrm{d}x \geq 0}$$

la positivité venant de $x \geq 0$ sur $\mathbb{R}_+$ et $f \geq 0$. La matrice $G_n$ est symétrique réelle ; si $\lambda$ est une valeur propre et $W \neq 0$ un vecteur propre associé, $\lambda\|W\|^2 = {}^tWG_nW \geq 0$, donc $\lambda \geq 0$. Toutes les valeurs propres de $G_n$ sont positives.

### Q6
> [!INDICATION]
> La seule matrice de petite taille où figure $u_3$ avec $u_1$ et $u_2$ est $G_2$. Exploiter ${}^tWG_2W \geq 0$ pour un vecteur $W$ bien choisi.

> [!INDICATION]
> Chercher $W = (a, b)$ qui rend ${}^tWG_2W$ le plus petit possible : c'est un trinôme du second degré en $a$ à $b$ fixé.

#### Solution
D'après Q5, ${}^tWG_2W \geq 0$ pour tout $W \in \mathcal{M}_{2,1}(\mathbb{R})$, avec $G_2 = \begin{pmatrix} \frac12 & \frac13 \\ \frac13 & u_3 \end{pmatrix}$. Pour $W = \begin{pmatrix} -2 \\ 3 \end{pmatrix}$ :

$$\begin{aligned} {}^tWG_2W &= 4u_1 - 12u_2 + 9u_3 \\ &= 2 - 4 + 9u_3 \\ &= 9u_3 - 2 \end{aligned}$$

Cette quantité étant positive :

$$\boxed{u_3 \geq \frac{2}{9}}$$

(C'est aussi la condition $\det(G_2) = \frac{u_3}{2} - \frac19 \geq 0$, le déterminant étant le produit des deux valeurs propres, positives.)

### Q7
> [!INDICATION]
> (a) Étudier les variations de $t \mapsto t^n\exp(-t^\theta)$ sur $\mathbb{R}_+$ et calculer son maximum.

> [!INDICATION]
> (b) Écrire $t^nf(t) = t^n\exp(-t^\theta) \times f(t)\exp(t^\theta)$ pour majorer $u_n$, puis élever à la puissance $-\frac{\theta}{n}$ et comparer à la série harmonique.

#### Solution
**(a)** Soit $n \in \mathbb{N}^*$ et $\varphi(t) = t^n\exp(-t^\theta)$ pour $t \geq 0$. On a $\varphi(0) = 0$ et, pour $t > 0$ :

$$\varphi'(t) = t^{n-1}\exp(-t^\theta)\,(n - \theta t^\theta)$$

Donc $\varphi$ croît sur $[0, t_0]$ et décroît sur $[t_0, +\infty[$, où $t_0 = \left(\frac{n}{\theta}\right)^{1/\theta}$. Son maximum vaut $\varphi(t_0) = \left(\frac{n}{\theta}\right)^{n/\theta} e^{-n/\theta}$, d'où pour tout $t \in \mathbb{R}_+$ :

$$\boxed{t^n\exp(-t^\theta) \leq \left(\frac{n}{\theta}\right)^{\frac{n}{\theta}}\exp\left(-\frac{n}{\theta}\right)}$$

**(b)** Posons $C = \int_0^{+\infty} f(t)\exp(t^\theta)\,\mathrm{d}t$. Comme $\exp(t^\theta) \geq 1$, on a $C \geq \int_0^{+\infty} f(t)\,\mathrm{d}t = 1$. Pour $n \geq 1$, d'après (a) :

$$u_n = \int_0^{+\infty} t^n f(t)\,\mathrm{d}t \leq C\left(\frac{n}{\theta}\right)^{\frac{n}{\theta}}\exp\left(-\frac{n}{\theta}\right)$$

De plus $u_n > 0$ : $t \mapsto t^nf(t)$ est continue et positive sur $\mathbb{R}_+$, et n'est pas identiquement nulle sur $]0,+\infty[$ (sinon $f$ serait nulle sur $]0,+\infty[$, d'intégrale nulle). En élevant à la puissance $\frac{\theta}{n} > 0$ puis en passant à l'inverse :

$$u_n^{-\theta/n} \geq \frac{\theta e}{n}\,C^{-\theta/n}$$

Comme $C \geq 1$ et $n \geq 1$, $C^{-\theta/n} \geq C^{-\theta}$, donc :

$$u_n^{-\theta/n} \geq \frac{\theta e\,C^{-\theta}}{n}$$

Le minorant est le terme général d'une série à termes positifs divergente (série harmonique, à une constante strictement positive près). Par comparaison :

$$\boxed{\text{la série } \sum_{n\geq1} (u_n)^{-\theta/n} \text{ diverge}}$$

> [!PIEGE]
> Avant d'écrire $(u_n)^{-\theta/n}$, il faut s'assurer que $u_n > 0$. Et le passage à l'inverse renverse le sens de l'inégalité.

### Q8
> [!INDICATION]
> Les indices Python commencent à 0 : le coefficient $(H_n)_{i,j} = u_{i+j-2}$ est rangé dans `H[i-1, j-1]`. Que doit donc valoir `H[i, j]` ?

> [!INDICATION]
> À chaque tour, la matrice `H` (de taille `m`) contient $H_n$ dans son coin supérieur gauche et des zéros ailleurs : combien de valeurs propres `eigvalsh` renvoie-t-elle, et lesquelles faut-il tester ?

#### Solution
`H[i, j]` doit valoir $u_{i+j}$. À l'étape `n`, on remplit la ligne et la colonne d'indice `n-1`, si bien que le bloc supérieur gauche de taille `n` est $H_n$, le reste étant nul. Les valeurs propres de `H` sont alors celles de $H_n$ et des zéros : on teste donc les `m` valeurs renvoyées.

```python
import numpy as np
import numpy.linalg as al

def test_stieltjes(U):
    N = len(U) - 1
    m = 1 + N // 2
    H = np.zeros((m, m))
    for n in range(1, m+1):
        for i in range(0, n):
            H[i, n-1] = U[i+n-1]
            H[n-1, i] = U[i+n-1]
        valp = al.eigvalsh(H)
        for k in range(0, m):
            if (valp[k] < 0):
                return 0
    return 1
```

Le plus grand indice utilisé est $2m - 2 = 2\lfloor N/2\rfloor \leq N$ : on ne sort pas du tableau `U`.

### Q9
> [!INDICATION]
> Majorer la valeur absolue de chaque fonction par $t^ne^{-t}$, dont l'intégrale sur $\mathbb{R}_+$ est connue.

#### Solution
Soit $n \in \mathbb{N}$. Les fonctions $t \mapsto t^ne^{-t}\sin(t)$ et $t \mapsto t^ne^{-t}\cos(t)$ sont continues sur $[0,+\infty[$ et majorées en valeur absolue par $t^ne^{-t}$. Or $\int_0^{+\infty} t^ne^{-t}\,\mathrm{d}t$ converge (elle vaut $\Gamma(n+1)$). Par comparaison, les deux intégrales convergent absolument, donc convergent.

### Q10
> [!INDICATION]
> Deux intégrations par parties successives sur $[0,A]$ font réapparaître l'intégrale de départ ; ou bien chercher directement une primitive de la forme $e^{-t}(a\sin t + b\cos t)$.

#### Solution
La fonction $t \mapsto -\frac12 e^{-t}(\sin t + \cos t)$ a pour dérivée $e^{-t}\sin t$. Donc, pour $A > 0$ :

$$\int_0^A e^{-t}\sin(t)\,\mathrm{d}t = \frac12 - \frac12 e^{-A}(\sin A + \cos A)$$

Comme $|e^{-A}(\sin A + \cos A)| \leq 2e^{-A}$ tend vers $0$ quand $A \to +\infty$ :

$$\boxed{S_0 = \frac12}$$

### Q11
> [!INDICATION]
> Dériver $t \mapsto e^{-t}\cos t$ et $t \mapsto e^{-t}\sin t$ : on reconnaît, au signe près, les fonctions qui apparaissent dans $S_{n+1} + T_{n+1}$ et $S_{n+1} - T_{n+1}$.

> [!INDICATION]
> Intégrer par parties sur $[0,A]$ en dérivant $t^{n+1}$, puis faire tendre $A$ vers $+\infty$.

#### Solution
On remarque que $\frac{\mathrm{d}}{\mathrm{d}t}\left(e^{-t}\cos t\right) = -e^{-t}(\sin t + \cos t)$ et $\frac{\mathrm{d}}{\mathrm{d}t}\left(e^{-t}\sin t\right) = -e^{-t}(\sin t - \cos t)$. Soit $A > 0$. Une intégration par parties sur le segment $[0,A]$ (fonctions de classe $C^1$) donne :

$$\int_0^A t^{n+1}e^{-t}(\sin t + \cos t)\,\mathrm{d}t = -A^{n+1}e^{-A}\cos A + (n+1)\int_0^A t^ne^{-t}\cos t\,\mathrm{d}t$$

Quand $A \to +\infty$, $A^{n+1}e^{-A}\cos A \to 0$ et les intégrales convergent (Q9), d'où :

$$\boxed{S_{n+1} + T_{n+1} = (n+1)T_n}$$

De même :

$$\int_0^A t^{n+1}e^{-t}(\sin t - \cos t)\,\mathrm{d}t = -A^{n+1}e^{-A}\sin A + (n+1)\int_0^A t^ne^{-t}\sin t\,\mathrm{d}t$$

et, en faisant tendre $A$ vers $+\infty$ :

$$\boxed{S_{n+1} - T_{n+1} = (n+1)S_n}$$

> [!PIEGE]
> L'intégration par parties se fait sur un segment $[0,A]$, pas directement sur $[0,+\infty[$ : on passe à la limite ensuite, en justifiant que le crochet tend vers $0$.

### Q12
> [!INDICATION]
> Additionner puis soustraire (3) et (4) pour isoler $S_{n+1}$ et $T_{n+1}$.

#### Solution
La demi-somme et la demi-différence de (3) et (4) donnent :

$$S_{n+1} = \frac{n+1}{2}(S_n + T_n)$$

$$T_{n+1} = \frac{n+1}{2}(-S_n + T_n)$$

soit, matriciellement :

$$\boxed{V_{n+1} = (n+1)MV_n \quad\text{avec}\quad M = \frac12\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}}$$

### Q13
> [!INDICATION]
> Récurrence sur $n$, en utilisant Q12 pour l'hérédité.

#### Solution
Par récurrence sur $n$. Pour $n = 0$ : $0!\,M^0V_0 = V_0$. Si $V_n = n!\,M^nV_0$, alors d'après Q12 :

$$V_{n+1} = (n+1)M\,n!\,M^nV_0 = (n+1)!\,M^{n+1}V_0$$

Donc, pour tout $n \in \mathbb{N}$ :

$$\boxed{V_n = n!\,M^nV_0}$$

### Q14
> [!INDICATION]
> Calculer $M^2$, puis $M^4 = (M^2)^2$ : on trouve un multiple de l'identité.

> [!INDICATION]
> Écrire $M^{4n+3} = (M^4)^nM^3$ et calculer $M^3V_0$ avec $V_0$ donné par Q10.

#### Solution
On calcule successivement :

$$M^2 = \frac14\begin{pmatrix} 0 & 2 \\ -2 & 0 \end{pmatrix} = \frac12\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$

$$\boxed{M^4 = (M^2)^2 = -\frac14 I_2}$$

Par ailleurs $M^3 = M^2M = \frac14\begin{pmatrix} -1 & 1 \\ -1 & -1 \end{pmatrix}$ et $V_0 = \begin{pmatrix} \frac12 \\ \frac12 \end{pmatrix}$ (Q10), donc $M^3V_0 = \begin{pmatrix} 0 \\ -\frac14 \end{pmatrix}$. D'après Q13 :

$$V_{4n+3} = (4n+3)!\,(M^4)^nM^3V_0 = (4n+3)!\left(-\frac14\right)^n\begin{pmatrix} 0 \\ -\frac14 \end{pmatrix}$$

La première composante donne, pour tout $n \in \mathbb{N}$ :

$$\boxed{S_{4n+3} = 0}$$

### Q15
> [!INDICATION]
> Vérifier les hypothèses du théorème de changement de variable : $t \mapsto t^4$ de classe $C^1$, strictement croissante, bijective de $]0,+\infty[$ sur lui-même. Que devient $x^ng(x)\,\mathrm{d}x$ ?

#### Solution
La fonction $g$ est continue sur $[0,+\infty[$ (la fonction $x \mapsto x^{1/4}$ l'est, y compris en $0$), donc $x \mapsto x^ng(x)$ aussi. La fonction $t \mapsto t^4$ est de classe $C^1$, strictement croissante et bijective de $]0,+\infty[$ sur $]0,+\infty[$ : le changement de variable $x = t^4$ est licite, les intégrales $\int_0^{+\infty} x^ng(x)\,\mathrm{d}x$ et $\int_0^{+\infty} t^{4n}e^{-t}\sin(t)\,4t^3\,\mathrm{d}t$ sont de même nature et égales en cas de convergence. La seconde converge (Q9) et vaut $4S_{4n+3}$. D'après Q14, pour tout $n \in \mathbb{N}$ :

$$\boxed{\int_0^{+\infty} x^ng(x)\,\mathrm{d}x = 4S_{4n+3} = 0}$$

### Q16
> [!INDICATION]
> La fonction $g$ change de signe mais tous ses « moments » sont nuls : l'ajouter à une fonction positive ne change donc aucune des intégrales.

> [!INDICATION]
> Choisir $g_1$ assez grande pour que $g_1 + g$ reste positive : penser au facteur $\exp(-x^{1/4})$ et à $1 + \sin \geq 0$.

#### Solution
Posons, pour $x \geq 0$ :

$$g_1(x) = \exp(-x^{1/4})$$

$$g_2(x) = g_1(x) + g(x) = \exp(-x^{1/4})\left(1 + \sin(x^{1/4})\right)$$

Ces fonctions sont continues sur $\mathbb{R}_+$, positives (car $1 + \sin \geq 0$) et distinctes : $g\left(\left(\frac{\pi}{2}\right)^4\right) = e^{-\pi/2} \neq 0$. Le changement de variable $x = t^4$ (comme en Q15) montre que $\int_0^{+\infty} x^ng_1(x)\,\mathrm{d}x$ converge et vaut :

$$\int_0^{+\infty} x^ng_1(x)\,\mathrm{d}x = 4\int_0^{+\infty} t^{4n+3}e^{-t}\,\mathrm{d}t = 4\,(4n+3)!$$

Par linéarité et Q15, $\int_0^{+\infty} x^ng_2(x)\,\mathrm{d}x$ converge et, pour tout $n \in \mathbb{N}$ :

$$\boxed{\int_0^{+\infty} x^ng_2(x)\,\mathrm{d}x = \int_0^{+\infty} x^ng_1(x)\,\mathrm{d}x = 4\,(4n+3)!}$$

### Q17
> [!INDICATION]
> Transformer $g_1$ et $g_2$ en densités en les divisant par leur intégrale commune (cas $n = 0$), puis comparer les moments et les lois des variables associées.

#### Solution
Pour $n = 0$, les deux intégrales valent $4 \times 3! = 24$. Les fonctions $f_1 = \frac{g_1}{24}$ et $f_2 = \frac{g_2}{24}$, prolongées par $0$ sur $]-\infty,0[$, sont donc deux densités, continues sur $\mathbb{R}_+$, nulles hors de $\mathbb{R}_+$. Deux variables $X_1$ et $X_2$ de densités $f_1$ et $f_2$ admettent des moments de tout ordre, égaux :

$$m_n(X_1) = m_n(X_2) = \frac{(4n+3)!}{6}$$

Elles sont toutes deux solutions de $\mathcal{M}^*(\mathbb{R}_+)$ pour la suite $u_n = \frac{(4n+3)!}{6}$ (on a bien $u_0 = 1$). Or elles n'ont pas la même loi : si leurs fonctions de répartition coïncidaient, on aurait $\int_0^x g(t)\,\mathrm{d}t = 0$ pour tout $x \geq 0$, donc $g = 0$ en dérivant, ce qui est faux.

**Conclusion** : le problème de Stieltjes peut admettre plusieurs solutions. Les moments ne déterminent pas la loi d'une variable à densité sur $\mathbb{R}_+$.

## Partie III — Le problème de Hausdorff

**Rappel de cours** : une fonction continue et positive sur un segment, d'intégrale nulle, est nulle sur ce segment. Si $Y$ suit la loi binomiale $\mathcal{B}(n,x)$, alors $E(Y) = nx$ et $V(Y) = nx(1-x)$. Si $h$ est de classe $C^1$ sur un segment et $|h'| \leq K$, alors $|h(x) - h(y)| \leq K|x-y|$. En un point critique d'une fonction de classe $C^2$ sur un ouvert, si les valeurs propres de la hessienne sont strictement positives, la fonction admet un minimum local.

### Q18
> [!INDICATION]
> Écrire $u_n$ comme une intégrale sur $[0,1]$ ; elle est positive. Pour l'inégalité stricte, raisonner par l'absurde avec la continuité de $f$ sur $[0,1]$ et $\int_0^1 f = 1$.

#### Solution
Par le théorème de transfert, $f$ étant nulle hors de $[0,1]$ :

$$u_n = \int_0^1 x^nf(x)\,\mathrm{d}x$$

La fonction $x \mapsto x^nf(x)$ est continue et positive sur $[0,1]$, donc $u_n \geq 0$. Si $u_n = 0$, cette fonction est nulle sur $[0,1]$, donc $f$ est nulle sur $]0,1]$, puis en $0$ par continuité : alors $\int_0^1 f = 0$, ce qui contredit $\int_0^1 f(x)\,\mathrm{d}x = 1$. Donc :

$$\boxed{u_n > 0 \text{ pour tout } n \in \mathbb{N}}$$

### Q19
> [!INDICATION]
> Remplacer $u_{i+k}$ par son intégrale et reconnaître une formule du binôme sous le signe intégral.

#### Solution
Par linéarité de l'intégrale et la formule du binôme :

$$\begin{aligned} \sum_{k=0}^j (-1)^k\binom{j}{k}u_{i+k} &= \int_0^1 x^i\Big(\sum_{k=0}^j \binom{j}{k}(-x)^k\Big)f(x)\,\mathrm{d}x \\ &= \int_0^1 x^i(1-x)^jf(x)\,\mathrm{d}x \end{aligned}$$

La fonction $x \mapsto x^i(1-x)^jf(x)$ est continue et positive sur $[0,1]$. Si son intégrale était nulle, elle serait nulle sur $[0,1]$, donc $f$ serait nulle sur $]0,1[$, puis sur $[0,1]$ par continuité : impossible, comme en Q18. Donc :

$$\boxed{\sum_{k=0}^j (-1)^k\binom{j}{k}u_{i+k} = \int_0^1 x^i(1-x)^jf(x)\,\mathrm{d}x > 0}$$

### Q20
> [!INDICATION]
> Appliquer (7) pour des couples $(i,j)$ tels que $i + j = 3$ : chacun donne une inégalité où figure $u_3$.

#### Solution
La relation (7) avec $(i,j) = (2,1)$ donne $u_2 - u_3 > 0$, soit $u_3 < \frac13$. Avec $(i,j) = (1,2)$ :

$$u_1 - 2u_2 + u_3 = u_3 - \frac16 > 0$$

Donc :

$$\boxed{u_3 \in \left]\frac16, \frac13\right[}$$

### Q21
> [!INDICATION]
> $f$ est continue sur un segment, donc bornée : en déduire une majoration de $u_n$ par un multiple de $\frac{1}{n+1}$, puis comparer à une série de Riemann.

> [!INDICATION]
> Pour $\alpha = 0$, chercher un contre-exemple parmi les lois de la question 1.

#### Solution
$f$ est continue sur le segment $[0,1]$, donc majorée par une constante $B$. Pour tout $n \in \mathbb{N}$ :

$$0 < u_n \leq B\int_0^1 x^n\,\mathrm{d}x = \frac{B}{n+1}$$

Pour $\alpha > 0$ et $n \geq 1$, on a donc $0 < \frac{u_n}{n^\alpha} \leq \frac{B}{n^{1+\alpha}}$, terme général d'une série de Riemann convergente ($1+\alpha > 1$). Par comparaison de séries à termes positifs :

$$\boxed{\text{pour tout } \alpha > 0,\ \sum_{n\geq1}\frac{u_n}{n^\alpha} \text{ converge}}$$

Pour $\alpha = 0$, l'affirmation est fausse en général : la loi uniforme sur $[0,1]$ (densité égale à $1$ sur $[0,1]$) est solution du problème pour $u_n = \frac{1}{n+1}$ (Q1), et la série $\sum \frac{1}{n+1}$ diverge.

### Q22
> [!INDICATION]
> Écrire la somme (8) pour $j = 0$ : elle ne contient qu'un terme.

#### Solution
Pour $j = 0$, la somme (8) se réduit au terme $k = 0$ :

$$\boxed{\Delta_{n,0} = u_n}$$

### Q23
> [!INDICATION]
> Écrire $\Delta_{n+1,j+1}$ et appliquer la formule de Pascal au coefficient binomial, ce qui coupe la somme en deux.

> [!INDICATION]
> Un changement d'indice dans la seconde somme fait apparaître $\Delta_{n+1,j}$, avec un signe moins.

#### Solution
Soit $n \in \mathbb{N}$ et $j \in \{0,\dots,n\}$. Par définition, $\Delta_{n+1,j+1} = \sum_{k=0}^{j+1}(-1)^k\binom{j+1}{k}u_{n+k-j}$. La formule de Pascal $\binom{j+1}{k} = \binom{j}{k} + \binom{j}{k-1}$ (avec $\binom{j}{j+1} = \binom{j}{-1} = 0$) donne :

$$\Delta_{n+1,j+1} = \sum_{k=0}^{j}(-1)^k\binom{j}{k}u_{n+k-j} + \sum_{k=1}^{j+1}(-1)^k\binom{j}{k-1}u_{n+k-j}$$

La première somme est $\Delta_{n,j}$. Dans la seconde, le changement d'indice $\ell = k-1$ donne :

$$\sum_{\ell=0}^{j}(-1)^{\ell+1}\binom{j}{\ell}u_{(n+1)+\ell-j} = -\Delta_{n+1,j}$$

D'où :

$$\boxed{\Delta_{n+1,j+1} = \Delta_{n,j} - \Delta_{n+1,j}}$$

### Q24
> [!INDICATION]
> La colonne 0 se remplit avec Q22, les autres avec (9), réécrite pour la ligne `k` et la colonne `j` : de quels coefficients déjà calculés `Delta[k, j]` dépend-il ?

> [!INDICATION]
> $(CH_k)$ échoue dès qu'un coefficient de la ligne `k` est négatif ou nul. Le test `info == -1` sert à ne retenir que le premier échec.

#### Solution
On remplit le tableau ligne par ligne : la colonne 0 avec Q22, les suivantes avec la relation (9), qui s'écrit `Delta[k, j] = Delta[k-1, j-1] - Delta[k, j-1]` pour $1 \leq j \leq k$. La condition $(CH_k)$ échoue dès qu'un coefficient de la ligne `k` est négatif ou nul ; on ne modifie `info` que s'il vaut encore `-1`, ce qui retient le plus petit `k` fautif.

```python
import numpy as np

def test_hausdorff(U):
    N = len(U) - 1
    Delta = np.zeros((N+1, N+1))
    info = -1
    for k in range(0, N+1):
        Delta[k, 0] = U[k]
        if ((Delta[k, 0] <= 0) and (info == -1)):
            info = k
        for j in range(1, k+1):
            Delta[k, j] = Delta[k-1, j-1] - Delta[k, j-1]
            if ((Delta[k, j] <= 0) and (info == -1)):
                info = k
    return (info, Delta)
```

> [!PIEGE]
> La condition $(CH_n)$ est une inégalité stricte : le test d'échec est `<= 0`, pas `< 0`. À l'inverse, en Q8, « positives » signifie « positives ou nulles » et le test d'échec est `< 0`.

### Q25
> [!INDICATION]
> Premier appel : la suite est celle des moments d'une loi qui résout le problème, que dit alors Q19 ? Second appel : seul $u_3$ change ; le comparer à l'intervalle de Q20 et chercher la première ligne du tableau qui en dépend.

#### Solution
Premier appel : $u_k = \frac{1}{k+1}$ est la suite des moments de la loi uniforme (Q1), dont la densité est adaptée à $\mathcal{M}^*([0,1])$. D'après Q19, tous les $\Delta_{n,j}$ sont strictement positifs (ici $\Delta_{n,j} = \int_0^1 x^{n-j}(1-x)^j\,\mathrm{d}x$, au moins de l'ordre de $10^{-4}$ pour $n \leq 10$, très au-dessus des erreurs d'arrondi) :

$$\boxed{V[0] = -1}$$

Second appel : seul $u_3 = 0{,}16$ change, donc les lignes 0, 1 et 2 restent strictement positives. Sur la ligne 3, $\Delta_{3,0} = 0{,}16 > 0$ et $\Delta_{3,1} = u_2 - u_3 > 0$, mais :

$$\Delta_{3,2} = u_1 - 2u_2 + u_3 = 0{,}16 - \frac16 < 0$$

(c'est la condition $u_3 > \frac16$ de Q20 qui est violée). La condition $(CH_3)$ est la première à échouer :

$$\boxed{W[0] = 3}$$

### Q26
> [!INDICATION]
> $h'$ est continue sur un segment : elle y est bornée. Conclure avec l'inégalité des accroissements finis.

#### Solution
$h = f_2 - f_1$ est de classe $C^1$ sur $[0,1]$ : $h'$ est continue sur le segment $[0,1]$, donc $|h'|$ y est majorée par une constante $K \geq 0$. L'inégalité des accroissements finis donne :

$$\boxed{\forall (x,y) \in [0,1]^2,\quad |h(x) - h(y)| \leq K|x-y|}$$

### Q27
> [!INDICATION]
> (a) Écrire $h(x) - E(h(Z_n))$ comme l'espérance de $h(x) - h(Z_n)$, puis utiliser l'inégalité triangulaire et Q26 ($Z_n$ est à valeurs dans $[0,1]$).

> [!INDICATION]
> (b) La variance de la variable $|Z_n - x|$ est positive : qu'en déduit-on avec la formule de Koenig-Huygens ?

#### Solution
**(a)** $Z_n$ prend un nombre fini de valeurs, toutes dans $[0,1]$ : $h(Z_n)$ et $|Z_n - x|$ admettent une espérance. Par linéarité, $h(x) - E(h(Z_n)) = E\big(h(x) - h(Z_n)\big)$. L'inégalité triangulaire, puis Q26 et la croissance de l'espérance donnent :

$$\boxed{|h(x) - E(h(Z_n))| \leq E\big(|h(x) - h(Z_n)|\big) \leq K\,E(|Z_n - x|)}$$

**(b)** La variance de $|Z_n - x|$ est positive, donc par la formule de Koenig-Huygens $\big(E(|Z_n-x|)\big)^2 \leq E\big((Z_n-x)^2\big)$. En prenant la racine carrée et en reportant dans (a) :

$$\boxed{|h(x) - E(h(Z_n))| \leq K\sqrt{E\big((Z_n-x)^2\big)}}$$

### Q28
> [!INDICATION]
> La question 27 vaut pour toute variable $Y_n$ à valeurs entre 0 et $n$. Les coefficients $\binom{n}{k}x^k(1-x)^{n-k}$ de $\widehat{h}_n(x)$ sont les probabilités d'une loi usuelle : laquelle ?

> [!INDICATION]
> Avec ce choix, $E(Z_n) = x$, donc $E((Z_n - x)^2)$ est une variance.

#### Solution
On choisit $Y_n$ de loi binomiale $\mathcal{B}(n,x)$. Par le théorème de transfert :

$$E(h(Z_n)) = \sum_{k=0}^n h\left(\frac{k}{n}\right)\binom{n}{k}x^k(1-x)^{n-k} = \widehat{h}_n(x)$$

De plus $E(Z_n) = \frac{nx}{n} = x$, donc :

$$E\big((Z_n-x)^2\big) = V(Z_n) = \frac{V(Y_n)}{n^2} = \frac{x(1-x)}{n}$$

Enfin $x(1-x) = \frac14 - \left(x - \frac12\right)^2 \leq \frac14$. D'après Q27(b) :

$$\boxed{|h(x) - \widehat{h}_n(x)| \leq K\frac{\sqrt{x(1-x)}}{\sqrt{n}} \leq \frac{K}{2\sqrt{n}}}$$

(Pour $x = 0$ ou $x = 1$, $Y_n$ est constante et les formules restent vraies.)

> [!METHODE]
> Lire une somme pondérée par des probabilités binomiales comme une espérance permet de majorer un écart par un écart-type : c'est la preuve probabiliste de l'approximation d'une fonction par ses polynômes de Bernstein.

### Q29
> [!INDICATION]
> Que vaut $\int_0^1 x^ph(x)\,\mathrm{d}x$ pour un entier $p$, sachant que $X_1$ et $X_2$ ont les mêmes moments ? Conclure par linéarité, $\widehat{h}_n$ étant polynomiale.

#### Solution
Pour tout $p \in \mathbb{N}$, comme $X_1$ et $X_2$ sont solutions du même problème :

$$\int_0^1 x^ph(x)\,\mathrm{d}x = m_p(X_2) - m_p(X_1) = u_p - u_p = 0$$

Or $\widehat{h}_n$ est une fonction polynomiale : $\widehat{h}_n(x) = \sum_{p=0}^n c_px^p$. Par linéarité :

$$\boxed{\int_0^1 \widehat{h}_n(x)h(x)\,\mathrm{d}x = \sum_{p=0}^n c_p\int_0^1 x^ph(x)\,\mathrm{d}x = 0}$$

### Q30
> [!INDICATION]
> Écrire $h^2 = h\,(h - \widehat{h}_n) + h\,\widehat{h}_n$, intégrer, puis utiliser Q29 et la majoration uniforme de Q28.

#### Solution
D'après Q29 puis Q28 :

$$\begin{aligned} \int_0^1 h^2(x)\,\mathrm{d}x &= \int_0^1 h(x)\big(h(x) - \widehat{h}_n(x)\big)\,\mathrm{d}x \\ &\leq \int_0^1 |h(x)|\,|h(x) - \widehat{h}_n(x)|\,\mathrm{d}x \\ &\leq \frac{K}{2\sqrt{n}}\int_0^1 |h(x)|\,\mathrm{d}x \end{aligned}$$

D'où :

$$\boxed{\int_0^1 h^2(x)\,\mathrm{d}x \leq \frac{K}{2\sqrt{n}}\int_0^1 |h(x)|\,\mathrm{d}x}$$

### Q31
> [!INDICATION]
> Faire tendre $n$ vers $+\infty$ dans Q30, puis utiliser qu'une fonction continue positive d'intégrale nulle est nulle.

#### Solution
Le membre de gauche ne dépend pas de $n$ et le majorant tend vers $0$ quand $n \to +\infty$ : $\int_0^1 h^2(x)\,\mathrm{d}x = 0$. Comme $h^2$ est continue et positive sur $[0,1]$, $h$ est nulle sur $[0,1]$ ; hors de $[0,1]$, $f_1$ et $f_2$ sont nulles. Donc :

$$\boxed{f_1 = f_2}$$

**Conclusion** : $X_1$ et $X_2$ ont la même loi. Le problème de Hausdorff admet au plus une solution (en loi) parmi les variables dont la densité adaptée est de classe $C^1$ sur $[0,1]$, contrairement au problème de Stieltjes (Q17).

### Q32
> [!INDICATION]
> Écrire $e^x - 1 - x$ avec la formule de Taylor avec reste intégral à l'ordre 1, puis encadrer l'intégrale en distinguant $x \geq 0$ et $x \leq 0$.

#### Solution
La formule de Taylor avec reste intégral à l'ordre 1 pour l'exponentielle donne, pour tout réel $x$ :

$$e^x - 1 - x = \int_0^x (x-t)e^t\,\mathrm{d}t$$

Si $x \in [0,1]$ : $0 \leq (x-t)e^t \leq e\,(x-t)$ sur $[0,x]$, donc $0 \leq e^x - 1 - x \leq \frac{e}{2}x^2$. Si $x \in [-1,0]$ : l'intégrale vaut $\int_x^0 (t-x)e^t\,\mathrm{d}t$ avec $0 \leq (t-x)e^t \leq t-x$, donc $0 \leq e^x - 1 - x \leq \frac{x^2}{2}$. Ainsi, avec $C = \frac{e}{2}$ :

$$\boxed{\forall x \in [-1,1],\quad 0 \leq e^x - 1 - x \leq Cx^2}$$

### Q33
> [!INDICATION]
> (a) Aucun théorème de dérivation sous l'intégrale n'est au programme : revenir au taux d'accroissement en $\alpha_1$ et majorer son écart à $R_{k+1}$ grâce à Q32, appliquée à $st$.

> [!INDICATION]
> (b) et (c) Dériver le quotient $\frac{R_k}{R_0}$ avec (10) et (11) ; pour (c), développer le produit sous l'intégrale et comparer à (12).

#### Solution
**(a)** Soit $(\alpha_1,\alpha_2) \in \mathbb{R}^2$ et $s$ un réel tel que $0 < |s| \leq 1$. Par linéarité de l'intégrale :

$$\frac{R_k(\alpha_1+s,\alpha_2) - R_k(\alpha_1,\alpha_2)}{s} - R_{k+1}(\alpha_1,\alpha_2) = \frac1s\int_0^1 t^k e^{\alpha_1t+\alpha_2t^2}\left(e^{st} - 1 - st\right)\mathrm{d}t$$

Pour $t \in [0,1]$, $st \in [-1,1]$, donc d'après Q32 : $0 \leq e^{st} - 1 - st \leq Cs^2t^2$. Par suite :

$$\left|\frac{R_k(\alpha_1+s,\alpha_2) - R_k(\alpha_1,\alpha_2)}{s} - R_{k+1}(\alpha_1,\alpha_2)\right| \leq C\,|s|\,R_{k+2}(\alpha_1,\alpha_2)$$

Le majorant tend vers $0$ quand $s \to 0$ : le taux d'accroissement a une limite. $R_k$ admet donc une dérivée partielle par rapport à sa première variable en tout point, et :

$$\boxed{\partial_1R_k(\alpha_1,\alpha_2) = R_{k+1}(\alpha_1,\alpha_2)}$$

**(b)** $R_0 > 0$ (intégrale sur $[0,1]$ d'une fonction continue strictement positive), donc $F_k = \frac{R_k}{R_0}$ admet des dérivées partielles. Avec $\partial_iR_k = R_{k+i}$ et $\partial_iR_0 = R_i$ (relations (10) et (11)) :

$$\begin{aligned} \partial_iF_k &= \frac{R_{k+i}R_0 - R_kR_i}{R_0^2} \\ &= \frac{R_{k+i}}{R_0} - \frac{R_k}{R_0}\times\frac{R_i}{R_0} \end{aligned}$$

soit :

$$\boxed{\partial_iF_k = F_{k+i} - F_kF_i}$$

**(c)** On note $F_i$, $F_k$, $R_k$ les valeurs en $(\alpha_1,\alpha_2)$. En développant le produit, par linéarité :

$$\int_0^1 (t^i - F_i)(t^k - F_k)e^{\alpha_1t+\alpha_2t^2}\,\mathrm{d}t = R_{k+i} - F_kR_i - F_iR_k + F_iF_kR_0$$

En divisant par $R_0$, on obtient $F_{k+i} - F_kF_i - F_iF_k + F_iF_k = F_{k+i} - F_kF_i$, d'où avec (12) :

$$\boxed{\partial_iF_k(\alpha_1,\alpha_2) = \frac{1}{R_0(\alpha_1,\alpha_2)}\int_0^1 \left(t^i - F_i(\alpha_1,\alpha_2)\right)\left(t^k - F_k(\alpha_1,\alpha_2)\right)e^{\alpha_1t+\alpha_2t^2}\,\mathrm{d}t}$$

> [!METHODE]
> La fonction $t \mapsto \frac{1}{R_0}e^{\alpha_1t+\alpha_2t^2}$ est une densité sur $[0,1]$ : $F_k$ est le moment d'ordre $k$ de cette loi, et la formule de (c) s'interprète comme une covariance. C'est ce qui explique la positivité obtenue en Q34.

### Q34
> [!INDICATION]
> (a) Calculer d'abord $\partial_1G$ et $\partial_2G$ avec (10) et (11) : ce sont des $F_k$ à une constante près.

> [!INDICATION]
> (b) Remplacer chaque coefficient de la hessienne par l'intégrale de Q33(c) : la somme double se regroupe en l'intégrale d'un carré. Pour l'inégalité stricte, un polynôme nul sur $[0,1]$ a tous ses coefficients nuls.

> [!INDICATION]
> (d) Que valent $u_1$ et $u_2$ en fonction de $F_1$ et $F_2$ sous l'hypothèse de l'énoncé ? En déduire le gradient de $G$ au point considéré.

#### Solution
**(a)** Comme $\partial_iR_0 = R_i$, on a $\partial_1G = \frac{R_1}{R_0} - u_1 = F_1 - u_1$ et $\partial_2G = F_2 - u_2$. Les dérivées secondes sont donc $\partial^2_{i,j}G = \partial_iF_j = F_{i+j} - F_iF_j$, continues car les $R_k$ le sont : $G$ est de classe $C^2$ et

$$\boxed{\nabla^2G(\alpha_1,\alpha_2) = \begin{pmatrix} \partial_1F_1(\alpha_1,\alpha_2) & \partial_2F_1(\alpha_1,\alpha_2) \\ \partial_1F_2(\alpha_1,\alpha_2) & \partial_2F_2(\alpha_1,\alpha_2) \end{pmatrix}}$$

Cette matrice est symétrique : $\partial_2F_1 = \partial_1F_2 = F_3 - F_1F_2$.

**(b)** Avec Q33(c), pour $v = \begin{pmatrix} v_1 \\ v_2 \end{pmatrix}$ :

$$\begin{aligned} {}^tv\,\nabla^2G(\alpha_1,\alpha_2)\,v &= \sum_{i=1}^2\sum_{j=1}^2 v_iv_j\,\partial_iF_j(\alpha_1,\alpha_2) \\ &= \frac{1}{R_0}\int_0^1 \big(v_1(t - F_1) + v_2(t^2 - F_2)\big)^2e^{\alpha_1t+\alpha_2t^2}\,\mathrm{d}t \end{aligned}$$

C'est l'intégrale d'une fonction continue et positive : elle est positive, et elle ne s'annule que si $v_1(t-F_1) + v_2(t^2-F_2) = 0$ pour tout $t \in [0,1]$. Ce polynôme en $t$ aurait alors une infinité de racines, donc tous ses coefficients seraient nuls : $v_2 = 0$ puis $v_1 = 0$. Donc, pour $v \neq 0$ :

$$\boxed{{}^tv\,\nabla^2G(\alpha_1,\alpha_2)\,v > 0}$$

**(c)** $\nabla^2G(\alpha_1,\alpha_2)$ est symétrique réelle, ses valeurs propres sont réelles. Si $\lambda$ est une valeur propre et $v \neq 0$ un vecteur propre associé, ${}^tv\,\nabla^2G(\alpha_1,\alpha_2)\,v = \lambda\|v\|^2 > 0$, donc :

$$\boxed{\lambda > 0}$$

**(d)** Sous l'hypothèse faite, le théorème de transfert donne :

$$u_1 = \int_0^1 t\,f(t)\,\mathrm{d}t = \frac{R_1(\alpha_1,\alpha_2)}{R_0(\alpha_1,\alpha_2)} = F_1(\alpha_1,\alpha_2)$$

$$u_2 = \int_0^1 t^2f(t)\,\mathrm{d}t = F_2(\alpha_1,\alpha_2)$$

Donc $\nabla G(\alpha_1,\alpha_2) = \begin{pmatrix} F_1 - u_1 \\ F_2 - u_2 \end{pmatrix} = 0$ : $(\alpha_1,\alpha_2)$ est un point critique de $G$, de classe $C^2$ sur l'ouvert $\mathbb{R}^2$. Comme les valeurs propres de la hessienne en ce point sont strictement positives (c) :

$$\boxed{G \text{ admet un minimum local en } (\alpha_1,\alpha_2)}$$

## Bilan

**Résultats à retenir** :

- **Partie I** : $m_k = \frac{1}{k+1}$ pour la loi uniforme sur $[0,1]$, $m_k = \frac{k!}{\lambda^k}$ pour la loi exponentielle (Q1).
- **Stieltjes** : les valeurs propres de $H_n$ et $G_n$ sont positives ; cette condition n'empêche pas la non-unicité, puisque $e^{-x^{1/4}}$ et $e^{-x^{1/4}}(1+\sin(x^{1/4}))$ ont les mêmes moments (Q2–Q17).
- **Hausdorff** : $\int_0^1 x^i(1-x)^jf > 0$ fournit les conditions (7) ; la solution est unique parmi les densités de classe $C^1$ (Q18–Q31) ; dans le problème tronqué, $G$ a une hessienne à valeurs propres strictement positives et un minimum local au point où $F_1 = u_1$ et $F_2 = u_2$ (Q32–Q34).

**Méthodes à retenir** :

- traduire une forme quadratique ${}^tWAW$ en intégrale d'un carré pour obtenir le signe des valeurs propres d'une matrice symétrique (Q3–Q5, Q34) ;
- intégrer par parties sur un segment puis passer à la limite ; justifier un changement de variable par son caractère $C^1$ et strictement monotone (Q10, Q11, Q15) ;
- utiliser « continue, positive, d'intégrale nulle, donc nulle » pour obtenir des inégalités strictes ou une égalité de fonctions (Q18, Q19, Q31, Q34) ;
- lire une somme binomiale comme une espérance et majorer par l'écart-type (Q27–Q28) ;
- dériver une intégrale à paramètre à la main, par majoration du taux d'accroissement (Q32–Q33) ;
- en Python, traduire soigneusement les indices mathématiques (qui commencent à 1) en indices de tableau (qui commencent à 0) (Q8, Q24).

**Pré-requis à revoir** : théorème de transfert et moments, fonction $\Gamma$, comparaison d'intégrales et de séries à termes positifs, réduction des matrices symétriques réelles, loi binomiale, formule de Taylor avec reste intégral, points critiques et hessienne d'une fonction de deux variables.
