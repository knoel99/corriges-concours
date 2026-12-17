# HEC Option générale — Mathématiques II 1992 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On tire des boules jusqu'à la première noire. Chaque tirage blanc augmente le nombre de blanches, sans modifier le nombre $b$ de noires. La partie I étudie l'arrêt et son rang moyen pour un ajout constant de $a$ blanches. La partie II détermine, pour un renforcement variable, quand il existe une probabilité positive de ne jamais s'arrêter. Les repères I.1 a) à II.2 d) correspondent à la numérotation du sujet.

## Partie I

### Q1
#### Solution

**I.1 a)** Lorsque $a=b$, après $k$ tirages blancs, l'urne contient $(k+1)b$ blanches et $b$ noires. La probabilité d'obtenir $n-1$ blanches de suite est donc
$$\prod_{j=1}^{n-1}\frac{j}{j+1}=\frac1n,$$
y compris pour $n=1$ par convention du produit vide. Conditionnellement à ces tirages blancs, la probabilité de tirer une noire au rang $n$ vaut $1/(n+1)$. Ainsi
$$\boxed{p_n=\mathbb P(X=n)=\frac{1}{n(n+1)}}.$$

### Q2
#### Solution

**I.1 b)** En écrivant la fraction sous la forme $\alpha/n+\beta/(n+1)$ et en multipliant par $n(n+1)$, on obtient $1=(\alpha+\beta)n+\alpha$. L'identification donne $\alpha=1$ et $\beta=-1$ :
$$\boxed{\frac{1}{n(n+1)}=\frac1n-\frac{1}{n+1}}.$$

### Q3
#### Solution

**I.1 c)** La somme télescopique donne
$$\sum_{k=1}^n p_k=1-\frac{1}{n+1}.$$
Par passage à la limite,
$$\boxed{\sum_{n=1}^{\infty}p_n=1}.$$
En particulier, $\mathbb P(X=0)=0$.

### Q4
#### Solution

**I.1 d)** Le terme $np_n$ vaut $1/(n+1)$. La série harmonique décalée diverge : **$X$ n'admet pas d'espérance finie.**

### Q5
#### Solution

**I.2** Posons $A_0=\Omega$. Sur $A_k$, l'urne contient $b+ka$ blanches et $b$ noires avant le tirage suivant. Par la formule des probabilités composées,
$$\boxed{\mathbb P(A_n)=\prod_{k=0}^{n-1}\frac{b+ka}{2b+ka}}.$$

### Q6
#### Solution

**I.3 a)** Pour $x_k\ge0$, le développement du produit contient $1$, tous les termes $x_k$, puis des termes positifs ou nuls. Donc
$$\prod_{k=0}^{n-1}(1+x_k)\ge 1+\sum_{k=0}^{n-1}x_k.$$
En prenant $x_k=b/(b+ka)$ et en utilisant $b+ka\le\max(a,b)(k+1)$, on obtient
$$\begin{aligned}
\frac{1}{\mathbb P(A_n)}
&\ge 1+\sum_{k=0}^{n-1}\frac{b}{b+ka}\\
&\ge 1+\frac{b}{\max(a,b)}\sum_{j=1}^n\frac1j.
\end{aligned}$$
Le dernier membre tend vers $+\infty$. Ainsi $\boxed{\mathbb P(A_n)\longrightarrow0}$.

### Q7
#### Solution

**I.3 b)** L'apparition d'une noire à l'un des $n$ premiers tirages est le complémentaire de $A_n$. Les rangs d'arrêt étant incompatibles deux à deux,
$$\sum_{k=1}^n\mathbb P(X_a=k)=1-\mathbb P(A_n).$$
D'après I.3 a),
$$\boxed{\sum_{k=1}^{\infty}\mathbb P(X_a=k)=1}.$$
Ainsi $\mathbb P(X_a=0)=0$. L'événement $A_n$ est la réunion disjointe de $\{X_a>n\}$ et de $\{X_a=0\}$. Par conséquent, pour tout $n\ge0$, $r_n(a)=\mathbb P(A_n)$ ; en particulier $r_0(a)=1$.

### Q8
#### Solution

**I.4 a)** Posons $S_n=\sum_{j=1}^n jp_j$. Dans la somme des $\mathbb P(Y>k)$ pour $0\le k<m$, chaque masse $p_j$ est comptée $\min(j,m)$ fois. Ainsi
$$\sum_{k=0}^{m-1}\mathbb P(Y>k)=S_m+m\sum_{j>m}p_j.$$
En notant $E_n$ la somme arrêtée à $k=n$, cela donne
$$\boxed{E_n=S_n+(n+1)\sum_{j>n}p_j}.$$
Pour une troncature arrêtée à $k=n-1$, l'expression est $S_n+n\sum_{j>n}p_j$.

### Q9
#### Solution

**I.4 b)** La suite $(E_n)$ est croissante, chaque terme ajouté étant une probabilité. Si $Y$ admet une espérance, le comptage précédent et $\min(j,n+1)\le j$ donnent
$$E_n\le\sum_{j=1}^{\infty}jp_j=\mathbb E(Y).$$
**La suite $(E_n)$ converge** par croissance et majoration. L'inégalité n'est pas nécessairement stricte.

### Q10
#### Solution

**I.4 c)** La formule de I.4 a) donne
$$\boxed{p_1+2p_2+\cdots+np_n\le E_n}.$$
Si $(E_n)$ converge, les sommes $S_n$ sont donc majorées. Comme elles sont croissantes, la série $\sum_{n\ge1}np_n$ converge : **$Y$ admet une espérance.**

### Q11
#### Solution

**I.4 d)** Sous l'une des hypothèses équivalentes, on a $S_n\le E_n\le\mathbb E(Y)$ et $S_n\to\mathbb E(Y)$. Par encadrement,
$$\boxed{\mathbb E(Y)=\sum_{k=0}^{\infty}\mathbb P(Y>k)}\tag{1}$$

### Q12
#### Solution

**I.5 a)** Pour $k\ge0$, le facteur
$$\frac{b+ka}{2b+ka}=1-\frac{b}{2b+ka}$$
est positif et croissant au sens large en $a$. En comparant les produits de I.2, on obtient, pour $a_1\le a_2$ et tout $n\ge0$,
$$\boxed{r_n(a_1)\le r_n(a_2)}.$$
Or $r_n(b)=1/(n+1)$ par télescopage. Pour $a\ge b$, la série $\sum_{n\ge0}r_n(a)$ **diverge** par comparaison avec la série harmonique.

### Q13
#### Solution

**I.5 b)** Comme $X_a$ est à valeurs dans $\mathbb N^*$ presque sûrement, on peut appliquer I.4, quitte à modifier $X_a$ sur l'événement négligeable $\{X_a=0\}$. La divergence établie en I.5 a) prouve que **$X_a$ n'admet pas d'espérance finie pour $a\ge b$.**

### Q14
#### Solution

**I.6 a)** Supposons $1\le a<b$ et abrégeons $r_n(a)$ en $r_n$. Par I.2,
$$\boxed{r_{n+1}=\frac{b+na}{2b+na}\,r_n}.$$
On en tire
$$(n+1)r_{n+1}-nr_n=\frac{b-n(b-a)}{2b+na}\,r_n.$$
Cette différence est strictement négative pour $n>b/(b-a)$. La suite $(nr_n)$, finalement décroissante et minorée par $0$, **converge vers une limite $\ell\ge0$.**

### Q15
#### Solution

**I.6 b)** Si $\ell\ne0$, alors $\ell>0$. La décroissance stricte à partir d'un certain rang donne $nr_n>\ell$ à partir de ce rang. Ainsi
$$r_n>\frac{\ell}{n}.$$
La série des $r_n$ divergerait par comparaison harmonique. **Si $\ell\ne0$, $X_a$ n'admet donc pas d'espérance finie.**

### Q16
#### Solution

**I.6 c)** La récurrence donne $(2b+ak)r_{k+1}=(b+ak)r_k$. En isolant $ak(r_{k+1}-r_k)$ puis en ajoutant $ar_{k+1}$, on obtient pour tout $k\ge0$
$$\boxed{a(k+1)r_{k+1}-ak r_k=(a-2b)r_{k+1}+br_k}.\tag{2}$$

### Q17
#### Solution

**I.6 d)** Posons $R_n=\sum_{k=0}^n r_k$. En sommant (2) de $k=0$ à $k=n$, le membre de gauche se réduit à $a(n+1)r_{n+1}$. Comme $\sum_{k=0}^n r_{k+1}=R_n-1+r_{n+1}$, il vient
$$(b-a)R_n=2b-a-(an+2b)r_{n+1}.$$
Or $r_{n+1}\to0$ et $(n+1)r_{n+1}\to\ell$. Puisque $b-a>0$, $R_n$ admet une limite finie. D'après I.4, $X_a$ admet donc une espérance. La contraposée de I.6 b) impose $\ell=0$. La même identité et (1) donnent alors
$$\boxed{\mathbb E(X_a)=\frac{2b-a}{b-a}\qquad(1\le a<b)}.$$

## Partie II

### Q18
#### Solution

**II.1 a)** Posons $q_0=1$. Après $k$ tirages blancs, la probabilité conditionnelle d'une nouvelle blanche vaut $u_k/(b+u_k)$. Comme $u_0=b$,
$$\boxed{q_n=\prod_{k=0}^{n-1}\frac{u_k}{b+u_k}
=\frac12\prod_{k=1}^{n-1}\frac{u_k}{b+u_k}}.$$

### Q19
#### Solution

**II.1 b)** Chaque quotient $q_{n+1}/q_n=u_n/(b+u_n)$ appartient à $]0,1[$. La suite est strictement décroissante, positive et $q_1=1/2$. **Elle converge vers un nombre $L\in[0,1/2]$.**

### Q20
#### Solution

**II.1 c)** Une noire apparaît au rang $n$ sur $A_{n-1}\setminus A_n$, donc $p_n=q_{n-1}-q_n$. En sommant puis en passant à la limite,
$$\sum_{k=1}^np_k=1-q_n,$$
$$\boxed{\sum_{n=1}^{\infty}p_n=1-L}.$$
Ainsi $L$ est la probabilité de ne jamais obtenir de noire.

### Q21
#### Solution

**II.1 d)** Le produit de II.1 a) donne
$$\ln\frac1{q_n}=\sum_{k=0}^{n-1}\ln\left(1+\frac{b}{u_k}\right).$$
Pour $0\le x\le1$, l'intégration de $1/2\le1/(1+t)\le1$ sur $[0,x]$ donne $x/2\le\ln(1+x)\le x$. Puisque $u_k\ge b$,
$$\frac b2\sum_{k=0}^{n-1}\frac1{u_k}\le\ln\frac1{q_n}\le b\sum_{k=0}^{n-1}\frac1{u_k}.$$
La suite des logarithmes converge si la série $\sum 1/u_k$ converge et tend vers $+\infty$ si celle-ci diverge. Ainsi
$$\boxed{L=0\ \Longleftrightarrow\ \sum_{k=0}^{\infty}\frac1{u_k}\ \text{diverge}}.$$

### Q22
#### Solution

**II.1 e)**

- Si $u_n=b+na$, on remet chaque blanche avec $a$ blanches supplémentaires. Comme $1/u_n\sim 1/(an)$, la série des inverses diverge : **une noire apparaît presque sûrement.**
- Si $u_n=ba^n$, avec $a\ge2$, le nombre de blanches est multiplié par $a$ à chaque tirage blanc : après le $n$-ième, on ajoute $b(a-1)a^{n-1}$ blanches en plus de la boule remise. La série des $1/u_n$ est géométrique convergente : **il y a une probabilité strictement positive de ne jamais tirer de noire.**

### Q23
#### Solution

**II.2 a)** En substituant $u_k=ba^k$, on trouve
$$\boxed{q_n(a)=\prod_{k=0}^{n-1}\frac{1}{1+a^{-k}}}.$$
La limite $L(a)$ est strictement positive d'après II.1 e).

### Q24
#### Solution

**II.2 b)** Posons $B_n=1/((a-1)a^{n-1})$ pour $n\ge1$. Pour $p\ge1$, la somme géométrique vaut
$$\sum_{k=n}^{n+p-1}a^{-k}=B_n(1-a^{-p})\le B_n.$$
Sur $[0,1]$, l'exponentielle est au-dessus de sa tangente en $0$ et au-dessous de la corde joignant les points d'abscisses $0$ et $1$. Comme $e-1<2$,
$$1+x\le e^x\le1+2x.$$
Le quotient $q_n(a)/q_{n+p}(a)$ est le produit des $1+a^{-k}$ pour $n\le k<n+p$. Par la première inégalité, puis par la seconde puisque $B_n\le1$,
$$1\le\frac{q_n(a)}{q_{n+p}(a)}\le\exp(B_n)\le1+2B_n.$$
En faisant tendre $p$ vers l'infini, on obtient $q_n(a)-L(a)\le2L(a)B_n\le B_n$. La stricte décroissance donne $q_n(a)>L(a)$. Ainsi
$$\boxed{0<q_n(a)-L(a)\le\frac{1}{(a-1)a^{n-1}}}.\tag{3}$$

### Q25
#### Solution

**II.2 c)** On part de $q_1=1/2$. Au rang $n$, `t` vaut $a^{-n}$ et `borne` vaut $B_n$. Le programme affiche les produits successifs, y compris le premier pour lequel la borne est strictement inférieure à $\varepsilon$.

```pascal
program Urne(input, output);
var
  a, n: integer;
  eps, q, t, borne: real;
begin
  readln(a, eps);
  n := 1;
  q := 0.5;
  t := 1.0 / a;
  borne := 1.0 / (a - 1);
  while borne >= eps do
  begin
    writeln(n:4, ' ', q:12:9);
    q := q / (1.0 + t);
    t := t / a;
    borne := borne / a;
    n := n + 1
  end;
  writeln(n:4, ' ', q:12:9)
end.
```

Pour $a=2$ et $\varepsilon=10^{-4}$, le rang d'arrêt est $15$. Le produit $q_{15}(2)$ vaut environ $0{,}209724$ et $B_{15}=2^{-14}$. Il en résulte $0{,}20966<L(2)<0{,}20973$, d'où
$$\boxed{L(2)\simeq0{,}2097\ \text{à }10^{-4}\text{ près}}.$$

### Q26
#### Solution

**II.2 d)** Pour $1\le a_1\le a_2$, chaque facteur $1/(1+a_1^{-k})$ est inférieur ou égal au facteur correspondant pour $a_2$. Donc $q_n(a_1)\le q_n(a_2)$. Par passage à la limite, **la suite $(L(a))_{a\ge2}$ est croissante.** En prenant $n=1$ dans (3), on a
$$0<\frac12-L(a)\le\frac1{a-1}.$$
Ainsi $\boxed{\displaystyle\lim_{a\to\infty}L(a)=\frac12}$.

## Bilan

Pour un renforcement constant, l'arrêt est presque sûr pour tout $a$, mais son rang n'a une espérance finie que pour $a<b$. Pour un renforcement variable, le critère d'arrêt presque sûr est la divergence de $\sum 1/u_n$. Le renforcement géométrique donne au contraire une probabilité positive de non-arrêt, que (3) permet d'approcher avec une erreur contrôlée.
