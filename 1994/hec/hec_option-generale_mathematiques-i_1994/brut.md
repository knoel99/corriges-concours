# HEC Option générale — Mathématiques I 1994 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème établit un développement de $\ln(n!)$ en puissances de $1/n$, avec une borne explicite du reste à chaque ordre. La partie I prépare les majorations, la partie II construit le reste comme queue d’une série, la partie III détermine les corrections successives et la partie IV calcule leurs coefficients en Pascal. Les repères Q1 à Q24 distinguent les sous-questions ; le numéro du sujet est rappelé dans chaque solution.

## Partie I

### Q1
#### Solution

**I.1.** Comme $(1-t)\sum_{i=0}^{p+1}t^i=1-t^{p+2}$, on obtient, pour $t\ne1$,
$$\frac{1}{1-t}=\sum_{i=0}^{p+1}t^i+\frac{t^{p+2}}{1-t}.$$

L’intégration entre $0$ et $1/k$, pour $k\ge2$, donne
$$-\ln(1-1/k)=\sum_{i=1}^{p+2}\frac{1}{ik^i}+\int_0^{1/k}\frac{t^{p+2}}{1-t}\,dt.$$

Sur cet intervalle, $1/(1-t)\le2$. L’intégrale est donc positive et majorée par $2/((p+3)k^{p+3})$. En notant $a(k)$ son produit par $k^{p+3}$, il vient
$$\boxed{-\ln(1-1/k)=\sum_{i=1}^{p+2}\frac{1}{ik^i}+\frac{a(k)}{k^{p+3}}},\qquad 0\le a(k)\le\frac{2}{p+3}.$$

### Q2
#### Solution

**I.2.** La série de terme général $M/k^{p+2}$ converge puisque $p+2>1$. Par comparaison, $\sum_{k\ge2}z_k$ converge absolument. Pour $i\ge2$, la décroissance de $t\mapsto t^{-(p+2)}$ donne
$$\frac{1}{i^{p+2}}\le\int_{i-1}^i\frac{dt}{t^{p+2}}.$$

Ainsi, pour $n\ge1$ et $m\ge n+1$,
$$\begin{aligned}
\sum_{i=n+1}^m\frac{1}{i^{p+2}}
&\le\int_n^m\frac{dt}{t^{p+2}}\\
&=\frac{n^{-(p+1)}-m^{-(p+1)}}{p+1}\\
&\le\frac{1}{(p+1)n^{p+1}}.
\end{aligned}$$
Par passage à la limite et inégalité triangulaire,
$$\boxed{\left|\sum_{k=n+1}^{\infty}z_k\right|\le\frac{M}{(p+1)n^{p+1}}}.$$

## Partie II — Une première approximation de $\ln(n!)$

### Q3
#### Solution

**II.1 (a).** En sommant la définition de $v_k$ de $2$ à $n$, la relation de Chasles donne
$$\boxed{\ln(n!)=\sum_{k=2}^n v_k+\int_1^n\ln t\,dt}.$$
Une primitive de $\ln t$ sur $]0,+\infty[$ est $t\ln t-t$, d’où
$$\boxed{\int_1^n\ln t\,dt=n\ln n-n+1}.$$

### Q4
#### Solution

**II.1 (b).** Le changement de variable $t=k-u$ donne
$$v_k=\int_0^1\bigl(\ln k-\ln(k-u)\bigr)\,du.$$
Posons $f(u)=\ln k-\ln(k-u)$. On a $f(0)=0$ et $f'(u)=1/(k-u)$. En intégrant par parties avec la primitive $u-\tfrac12$ de $1$, on trouve
$$\boxed{v_k=\frac12\bigl(\ln k-\ln(k-1)\bigr)-w_k},\qquad
w_k=\int_0^1\frac{u-\tfrac12}{k-u}\,du.$$

### Q5
#### Solution

**II.1 (c).** La somme des différences $\ln k-\ln(k-1)$ vaut $\ln n$. En reportant le résultat de II.1 (b) dans celui de II.1 (a), on obtient
$$\boxed{\ln(n!)=n\ln n-n+\tfrac12\ln n+1-\sum_{k=2}^n w_k}.$$

### Q6
#### Solution

**II.2.** La primitive $(u^2-u)/2$ de $u-\tfrac12$ est nulle en $0$ et en $1$. Une intégration par parties donne donc
$$\boxed{w_k=\frac12\int_0^1\frac{u-u^2}{(k-u)^2}\,du}.$$
Comme $u-u^2\ge0$ sur $[0,1]$, que $k-u\ge k-1$ et que l’intégrale de $u-u^2$ sur $[0,1]$ vaut $1/6$, il vient
$$\boxed{0\le w_k\le\frac{1}{12(k-1)^2}}.$$
La série $\sum_{k\ge2}w_k$ converge par comparaison. Sa queue $\varepsilon_n=\sum_{k=n+1}^{\infty}w_k$ tend donc vers zéro.

### Q7
#### Solution

**II.3.** On soustrait la queue $\varepsilon_n$ à la somme totale admise $1-\tfrac12\ln(2\pi)$ pour obtenir $\sum_{k=2}^n w_k$. D’après II.1 (c), en posant
$$L_n=\left(n+\tfrac12\right)\ln n-n+\tfrac12\ln(2\pi),$$
on trouve
$$\boxed{\ln(n!)=L_n+\varepsilon_n}\tag{1}$$
pour tout $n\ge1$, la somme partielle étant vide si $n=1$.

### Q8
#### Solution

**II.4.** Pour $n\ge2$, par II.2 puis par I.2 appliquée avec $p=0$ au rang $n-1$,
$$\begin{aligned}
0\le\varepsilon_n
&\le\frac1{12}\sum_{j=n}^{\infty}\frac1{j^2}\\
&\le\frac{1}{12(n-1)}.
\end{aligned}$$

## Partie III — Une approximation générale de $\ln(n!)$

### Q9
#### Solution

**III.1.** Notons $\Delta u_k=u_{k-1}-u_k$ pour $k\ge2$. D’après (1) et $\ln(k!)-\ln((k-1)!)=\ln k$,
$$\begin{aligned}
\Delta\varepsilon_k
&=L_k-L_{k-1}-\ln k\\
&=-\left(k-\tfrac12\right)\ln(1-1/k)-1.
\end{aligned}$$

Posons $x=1/k$. On multiplie le développement de $-\ln(1-x)$ de I.1 par $x^{-1}-\tfrac12$, puis on retranche $1$. Les coefficients constant et linéaire sont nuls. Celui de $x^{i+1}$, pour $1\le i\le p$, vaut
$$b_i=\frac{1}{i+2}-\frac{1}{2(i+1)}=\frac{i}{2(i+1)(i+2)}.$$
Il reste
$$\boxed{\Delta\varepsilon_k=\sum_{i=1}^p\frac{b_i}{k^{i+1}}+\frac{d(k)}{k^{p+2}}},\tag{2}$$
où $d(k)=(1-\tfrac{1}{2k})a(k)-1/(2(p+2))$. Ce nombre est compris entre $-1/(2(p+2))$ et $2/(p+3)$, donc $|d(k)|\le1$.

### Q10
#### Solution

**III.2 (a).** La somme géométrique finie donne, pour $x=1/k$,
$$\frac{1}{1-x}=1+x+\frac{x^2}{1-x}.$$
Ainsi
$$\boxed{\frac{1}{1-1/k}=1+\frac1k+\frac{g(k)}{k^2}},\qquad g(k)=\frac{1}{1-1/k}.$$
Pour $k\ge2$, on a $0\le g(k)\le2$.

### Q11
#### Solution

**III.2 (b).** Pour $p=1$ et $r_k=\varepsilon_k-c_1/k$, la question précédente et (2) donnent
$$\Delta r_k=\frac{1/12-c_1}{k^2}+\frac{d(k)-c_1g(k)}{k^3}.$$
La borne demandée impose $k^2\Delta r_k\to0$, donc $\boxed{c_1=1/12}$. Réciproquement, ce choix assure
$$|\Delta r_k|\le\frac{1+2/12}{k^3}=\frac{7}{6k^3}.$$
Par I.2 avec $p=1$, la série des différences converge absolument et
$$\boxed{\left|\sum_{k=n+1}^{\infty}\Delta r_k\right|\le\frac{7}{12n^2}}\qquad(n\ge1).$$

### Q12
#### Solution

**III.2 (c).** Pour $m>n$, on a $\sum_{k=n+1}^m\Delta r_k=r_n-r_m$. Or $r_m\to0$ puisque $\varepsilon_m\to0$ et $c_1/m\to0$. La somme infinie vaut donc $r_n$. En posant $\theta_1(n)=n^2r_n$, on obtient, pour $n\ge1$,
$$\boxed{\ln(n!)=L_n+\frac{1}{12n}+\frac{\theta_1(n)}{n^2}},\qquad |\theta_1(n)|\le\frac7{12}.$$

### Q13
#### Solution

**III.3 (a).** Notons $x=1/k$ et $h=(1-x)^{-1}$. La somme géométrique donne
$$h=1+x+x^2+x^3g_1(k),\qquad g_1(k)=h.$$
De $h=1+xh$, on déduit
$$\begin{aligned}
h^2&=1+2xh+x^2h^2\\
&=1+2x+x^2(2h+h^2).
\end{aligned}$$
Ainsi $(1-1/k)^{-2}=1+2/k+g_2(k)/k^2$ avec $g_2(k)=2h+h^2$. Puisque $1\le h\le2$,
$$\boxed{0\le g_1(k)\le2,\qquad 0\le g_2(k)\le8}.$$

### Q14
#### Solution

**III.3 (b).** Les développements de III.3 (a) donnent
$$\frac1{k-1}-\frac1k=\frac1{k^2}+\frac1{k^3}+\frac{g_1(k)}{k^4},$$
$$\frac1{(k-1)^2}-\frac1{k^2}=\frac2{k^3}+\frac{g_2(k)}{k^4}.$$
Avec $r_k=\varepsilon_k-1/(12k)-c_2/k^2$ et (2) à l’ordre $p=2$, il vient
$$\boxed{\Delta r_k=-\frac{2c_2}{k^3}+\frac{d(k)-g_1(k)/12-c_2g_2(k)}{k^4}}.$$
Le numérateur du dernier terme est borné. Pour avoir $k^3\Delta r_k\to0$, il faut $\boxed{c_2=0}$. Ce choix donne bien $|\Delta r_k|\le7/(6k^4)$.

### Q15
#### Solution

**III.3 (c).** Comme $r_m\to0$, la somme des différences de $k=n+1$ à l’infini vaut $r_n$. D’après I.2 avec $p=2$, on a $|r_n|\le7/(18n^3)$. En posant $\theta_2(n)=n^3r_n$, il vient
$$\boxed{\ln(n!)=L_n+\frac1{12n}+\frac{\theta_2(n)}{n^3}},\qquad |\theta_2(n)|\le\frac7{18}\qquad(n\ge1).$$

### Q16
#### Solution

**III.4.** Désormais $p\ge1$. La matrice $A$ est triangulaire inférieure, de diagonale
$$\boxed{a_{i,i}=\binom{i}{i-1}=i}\qquad(1\le i\le p).$$
Chaque ligne détermine donc une nouvelle inconnue. Le système a une unique solution, donnée successivement par
$$\boxed{c_i=\frac{b_i-\sum_{j=1}^{i-1}a_{i,j}c_j}{i}}\qquad(1\le i\le p).$$

### Q17
#### Solution

**III.5 (a).** Fixons $1\le q\le p$. Posons $x=1/k$, $s=p-q+1$ et $D=q(q+1)\cdots(p+1)$. La dérivée d’ordre $\ell\ge1$ de $f(t)=(1-t)^{-q}$ est
$$f^{(\ell)}(t)=q(q+1)\cdots(q+\ell-1)(1-t)^{-q-\ell}.$$
La formule de Taylor en $0$ à l’ordre $s$, avec reste intégral, donne
$$(1-x)^{-q}=1+\sum_{\ell=1}^{s}\binom{q+\ell-1}{\ell}x^\ell
+\frac{D}{s!}\int_0^x\frac{(x-t)^s}{(1-t)^{p+2}}\,dt.$$
Puisque $1-t\ge1-1/k$, le changement $u=x-t$ donne
$$0\le\int_0^x\frac{(x-t)^s}{(1-t)^{p+2}}\,dt
\le\left(\frac{k}{k-1}\right)^{p+2}\int_0^x u^s\,du.$$
Le dernier majorant est au plus $2^{p+2}x^{s+1}/(s+1)$. Comme $D/(s+1)!=\binom{p+1}{q-1}$, on obtient
$$\boxed{(1-1/k)^{-q}=1+\sum_{\ell=1}^{p-q+1}\binom{q+\ell-1}{\ell}\frac{1}{k^\ell}
+\frac{g_q(k)}{k^{p-q+2}}},$$
avec $0\le g_q(k)\le 2^{p+2}\binom{p+1}{q-1}$.

### Q18
#### Solution

**III.5 (b).** Notons $s_k=\sum_{q=1}^p c_q/k^q$. Alors
$$s_{k-1}-s_k=\sum_{q=1}^p\frac{c_q}{k^q}\bigl((1-1/k)^{-q}-1\bigr).$$
Dans le développement précédent, le terme d’indice $\ell$ donne une puissance $k^{-(q+\ell)}$. En posant $i=q+\ell-1$, on a $q\le i\le p$ et $\binom{q+\ell-1}{\ell}=\binom{i}{q-1}$. Les restes ont tous le dénominateur $k^{p+2}$. Ainsi
$$\boxed{s_{k-1}-s_k=\sum_{i=1}^p\frac{\beta_i}{k^{i+1}}+\frac{\sum_{q=1}^p c_qg_q(k)}{k^{p+2}}},$$
avec $\beta_i=\sum_{q=1}^i a_{i,q}c_q$.

### Q19
#### Solution

**III.5 (c).** Le système $AC=B$, où $C$ est le vecteur des $c_q$, impose $\beta_i=b_i$. Par différence avec (2), pour $r_k=\varepsilon_k-s_k$,
$$\Delta r_k=\frac{d(k)-\sum_{q=1}^p c_qg_q(k)}{k^{p+2}}.$$
Avec $m_p=\max_{1\le q\le p}|c_q|$, la formule du binôme donne
$$\begin{aligned}
\left|\sum_{q=1}^p c_qg_q(k)\right|
&\le m_p2^{p+2}\sum_{q=1}^p\binom{p+1}{q-1}\\
&\le m_p2^{p+2}2^{p+1}.
\end{aligned}$$
Puisque $|d(k)|\le1$, on a bien
$$\boxed{|\Delta r_k|\le\frac{M_p}{k^{p+2}}},\qquad M_p=1+2^{2p+3}m_p.$$

### Q20
#### Solution

**III.5 (d).** À $p$ fixé, $\varepsilon_m$ et $s_m$ tendent vers zéro. Donc $r_n=\sum_{k=n+1}^{\infty}\Delta r_k$. D’après I.2,
$$|r_n|\le\frac{M_p}{(p+1)n^{p+1}}.$$
En posant $\theta_p(n)=n^{p+1}r_n$, on obtient pour tout $n\ge1$
$$\boxed{\ln(n!)=\left(n+\tfrac12\right)\ln n-n+\tfrac12\ln(2\pi)
+\sum_{q=1}^p\frac{c_q}{n^q}+\frac{\theta_p(n)}{n^{p+1}}},$$
où $|\theta_p(n)|\le M_p/(p+1)$.

## Partie IV — Étude d’un algorithme

On compte d’abord les opérations arithmétiques servant au calcul des valeurs, hors adressage et gestion des boucles.

### Q21
#### Solution

**IV.1.** La formule de $b_i$ donne la procédure suivante :

```pascal
procedure SecondMembre(var B: vecteur);
var i: integer;
begin
  for i := 1 to p do
    B[i] := i / (2.0 * (i + 1) * (i + 2))
end;
```

Deux additions, deux multiplications et une division par composante donnent un coût de $\boxed{5p}$.

### Q22
#### Solution

**IV.2.** La procédure `Coefficients` **construit la matrice $A$ du système**. Elle initialise la première ligne, écrit $1$ en première colonne, $i$ sur la diagonale et $0$ au-dessus. Pour $2\le j<i$, la récurrence de Pascal donne
$$\binom{i-1}{j-2}+\binom{i-1}{j-1}=\binom{i}{j-1},$$
ce qui justifie les valeurs intérieures par récurrence sur $i$.

Chaque ligne $i\ge2$ nécessite $i-2$ additions de coefficients, d’où le coût
$$\boxed{\frac{(p-1)(p-2)}{2}\sim\frac{p^2}{2}}.$$

### Q23
#### Solution

**IV.3.** On résout le système par substitution dans l’ordre croissant des lignes :

```pascal
procedure Approximation(A: matrice; B: vecteur; var C: vecteur);
var i, j: integer;
    s: real;
begin
  for i := 1 to p do
  begin
    s := B[i];
    for j := 1 to i - 1 do
      s := s - A[i,j] * C[j];
    C[i] := s / A[i,i]
  end
end;
```

Si les $i-1$ premières composantes sont correctes, la boucle intérieure retranche exactement $\sum_{j=1}^{i-1}a_{i,j}c_j$ à $b_i$. La division applique alors la formule de III.4, y compris pour $i=1$ avec une somme vide. Chaque ligne coûte $2(i-1)+1$ opérations, soit au total $\boxed{p^2}$.

### Q24
#### Solution

**IV.4.** Avec les procédures ci-dessus, le coût total est
$$T(p)=5p+\frac{(p-1)(p-2)}2+p^2.$$
Ainsi
$$\boxed{T(p)\sim\tfrac32p^2}.$$

Si l’on compte aussi chaque opération d’indice *explicitement écrite*, sans mutualiser les expressions répétées, la mise à jour intérieure de `Coefficients` comprend en outre trois soustractions d’indices. Sous cette convention, les coûts de IV.2 et du total sont respectivement équivalents à $2p^2$ et $3p^2$ ; les calculs des bornes de boucles n’ajoutent que $O(p)$ opérations.

## Bilan

Le premier terme correctif est $1/(12n)$ et celui en $1/n^2$ est nul : l’erreur après la première correction est majorée en valeur absolue par $7/(18n^3)$. À l’ordre général $p$, l’identification des différences successives détermine un système triangulaire ; sa résolution fournit les coefficients d’une approximation d’erreur $O(n^{-(p+1)})$ à $p$ fixé.
