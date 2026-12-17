# Mines-Ponts PC — Maths 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de mathématiques du concours Mines-Ponts 2015, filière PC (durée 3 h, calculatrice et ordinateur interdits) : le problème « Méthode de Stein », 6 pages, 5 parties et 22 questions.

- **Partie I — Préliminaires (Q1–Q3)** : la loi de Poisson $P_\lambda$ de paramètre $\lambda>0$ comme élément de $\mathcal P$, la distance $\operatorname{dist}$ sur $\mathcal P$, et la convergence des séries $\sum f(n)p_n$ pour $f$ bornée ;
- **Partie II — Caractérisation (Q4–Q6)** : l'identité de Stein $\sum\lambda f(n+1)p_n^{(\lambda)}=\sum n f(n)p_n^{(\lambda)}$ caractérise la loi de Poisson parmi les éléments de $\mathcal P$ ;
- **Partie III — Résolution de l'équation de Stein (Q7–Q9)** : résolution explicite de $\lambda f(n+1)-n f(n)=\tilde h(n)$ et bornitude des solutions ;
- **Partie IV — Propriété de Lipschitz (Q10–Q18)** : pour $f\in S_h$, la borne $\sup_{n\ge1}|\Delta f(n)|\le\frac{1-e^{-\lambda}}{\lambda}(\sup h-\inf h)$ ;
- **Partie V — Application probabiliste (Q19–Q22)** : si $S=\sum_{k=1}^n X_k$ avec $X_k\sim\mathcal B(r_k)$ indépendantes et $\lambda=\sum r_k$, alors $\operatorname{dist}(\mathrm{loi}(S),P_\lambda)\le\frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$.

Notions mobilisées : séries numériques et convergence absolue, équations récurrentes linéaires, probabilités discrètes, espérance et indépendance. **Limite de la source** : le texte extrait du PDF comporte des glyphes OCR dégradés ($\infty$ lu « Œ », $-$ lu « ≠ », $\ge$ lu « Ø », $\lambda$ lu « ⁄ », $\Delta$ non reconnu) ; les interprétations retenues sont consignées dans la revue.

## Partie I — Préliminaires

### Q1
#### Solution
La série $\sum_{n=0}^{+\infty}\frac{\lambda^n}{n!}$ converge et vaut $e^{\lambda}$. La condition d'appartenance à $\mathcal P$ s'écrit
$$c\sum_{n=0}^{+\infty}\frac{\lambda^{n}}{n!}=1$$
soit
$$c\,e^{\lambda}=1$$
$$
\boxed{c=e^{-\lambda}}$$

### Q2
#### Solution
Posons $P=(1-p,p,0,\ldots)$ et $Q=(1-q,q,0,\ldots)$. Pour $A\subset\mathbb N$, $P(A)$ ne dépend que de l'appartenance de $0$ et de $1$ à $A$ (les autres $p_n$ sont nuls) : $P(A)\in\{0,\,1-p,\,p,\,1\}$, et de même pour $Q(A)$. Les seules différences non nulles possibles sont celles pour $A=\{0\}$ et $A=\{1\}$, et comme $|(1-p)-(1-q)|=|p-q|$ :
$$|P(\{0\})-Q(\{0\})|=|p-q|$$
$$|P(\{1\})-Q(\{1\})|=|p-q|$$
$$
\boxed{\operatorname{dist}(P,Q)=|p-q|}$$

### Q3
#### Solution
Soit $M=\sup_{n\in\mathbb N}|f(n)|<+\infty$. Alors, pour tout $n$,
$$|f(n)p_n|\le M p_n$$
et la série $\sum M p_n=M$ converge puisque $\sum p_n=1$. Par comparaison, la série $\sum f(n)p_n$ est absolument convergente, donc convergente.

## Partie II — Caractérisation

Rappel : $P_\lambda=(p_n^{(\lambda)})_{n\ge0}$ avec $p_n^{(\lambda)}=e^{-\lambda}\frac{\lambda^n}{n!}$.

### Q4
#### Solution
Pour $n\ge1$, en simplifiant le quotient $\frac{n}{n!}=\frac{1}{(n-1)!}$ :
$$n\,p_n^{(\lambda)}=\lambda\,p_{n-1}^{(\lambda)}$$
En sommant pour $n\ge1$ et en réindexant $m=n-1$ :
$$\sum_{n=1}^{+\infty}n\,p_n^{(\lambda)}=\sum_{n=1}^{+\infty}\lambda\,p_{n-1}^{(\lambda)}$$
$$\sum_{n=1}^{+\infty}\lambda\,p_{n-1}^{(\lambda)}=\lambda\sum_{m=0}^{+\infty}p_m^{(\lambda)}$$
Comme $\sum_{m=0}^{+\infty}p_m^{(\lambda)}=1$, on obtient $\sum_{n=0}^{+\infty}n\,p_n^{(\lambda)}=\lambda$. Soit $M=\sup|f|$ : on a $|n f(n)p_n^{(\lambda)}|\le M\,n p_n^{(\lambda)}$ et $\sum n p_n^{(\lambda)}=\lambda<+\infty$, donc la série $\sum n f(n)p_n^{(\lambda)}$ est absolument convergente.

### Q5
#### Solution
La relation $n p_n^{(\lambda)}=\lambda p_{n-1}^{(\lambda)}$ (Q4) donne, pour tout $n\ge0$,
$$\lambda\,p_n^{(\lambda)}=(n+1)\,p_{n+1}^{(\lambda)}$$
Les deux séries de l'identité (1) sont absolument convergentes (Q4), donc on peut réindicer :
$$\sum_{n=0}^{+\infty}\lambda f(n+1)p_n^{(\lambda)}=\sum_{n=0}^{+\infty}(n+1)f(n+1)p_{n+1}^{(\lambda)}$$
$$\sum_{n=0}^{+\infty}(n+1)f(n+1)p_{n+1}^{(\lambda)}=\sum_{m=1}^{+\infty}m f(m)p_m^{(\lambda)}$$
et le terme d'indice $m=0$ de la dernière série est nul, donc
$$\sum_{m=1}^{+\infty}m f(m)p_m^{(\lambda)}=\sum_{m=0}^{+\infty}m f(m)p_m^{(\lambda)}$$
D'où l'identité (1).

### Q6
#### Solution
Appliquons l'identité satisfaite par $Q$ à $f=\mathbf 1_{\{k\}}$ pour $k\ge1$, qui est bornée :
$$\sum_{n=0}^{+\infty}\lambda\,\mathbf 1_{\{k\}}(n+1)q_n=\lambda q_{k-1}$$
$$\sum_{n=0}^{+\infty}n\,\mathbf 1_{\{k\}}(n)q_n=k q_k$$
donc, pour tout $k\ge1$,
$$\lambda q_{k-1}=k q_k$$
Par récurrence, $q_k=\frac{\lambda^k}{k!}q_0$. La condition $\sum_{k=0}^{+\infty}q_k=1$ s'écrit $q_0\,e^{\lambda}=1$, d'où $q_0=e^{-\lambda}$. Ainsi, pour tout $k\ge0$,
$$q_k=e^{-\lambda}\frac{\lambda^k}{k!}$$
$$
\boxed{q_k=p_k^{(\lambda)}}$$
Autrement dit $Q=P_\lambda$.

## Partie III — Résolution de l'équation de Stein

Rappel : $\tilde h(n)=h(n)-\sum_{k=0}^{+\infty}h(k)p_k^{(\lambda)}$ (série absolument convergente d'après Q3), et $S_h=\{f:\mathbb N\to\mathbb R\mid \lambda f(n+1)-n f(n)=\tilde h(n)\ \forall n\ge0\}$.

### Q7
#### Solution
Pour $n=0$, l'équation (2) s'écrit $\lambda f(1)=\tilde h(0)$ : elle ne fait pas intervenir $f(0)$. Réciproquement, pour tout réel $a$, la relation de récurrence détermine de proche en proche une unique suite $(f(n))_{n\ge1}$ telle que $f\in S_h$ avec $f(0)=a$. L'application $f\mapsto f(0)$ est donc une bijection de $S_h$ sur $\mathbb R$ : **$S_h$ possède une infinité d'éléments**.

Pour la formule (3), posons, pour $n\ge1$,
$$u_n=\frac{\lambda^n}{(n-1)!}f(n)$$
En multipliant (2) par $\frac{\lambda^n}{n!}$, on obtient
$$u_{n+1}=u_n+\frac{\lambda^n}{n!}\tilde h(n)$$
avec $u_1=\lambda f(1)=\tilde h(0)$. Il vient, pour $n\ge1$,
$$u_n=\sum_{k=0}^{n-1}\frac{\lambda^k}{k!}\tilde h(k)$$
soit, pour $n\ge1$,
$$
\boxed{f(n)=\frac{(n-1)!}{\lambda^n}\sum_{k=0}^{n-1}\frac{\lambda^k}{k!}\tilde h(k)}$$

### Q8
#### Solution
D'après Q3, la série $\sum_k \tilde h(k)p_k^{(\lambda)}$ converge absolument, et comme $\sum_k p_k^{(\lambda)}=1$ :
$$\sum_{k=0}^{+\infty}\tilde h(k)p_k^{(\lambda)}=0$$
Puisque $\frac{\lambda^k}{k!}=e^{\lambda}p_k^{(\lambda)}$ et que $\tilde h$ est bornée, la série $\sum_k \frac{\lambda^k}{k!}\tilde h(k)$ converge absolument et
$$\sum_{k=0}^{+\infty}\frac{\lambda^k}{k!}\tilde h(k)=e^{\lambda}\sum_{k=0}^{+\infty}\tilde h(k)p_k^{(\lambda)}$$
$$\sum_{k=0}^{+\infty}\frac{\lambda^k}{k!}\tilde h(k)=0$$
En retranchant cette somme nulle à la formule (3), on obtient, pour $n\ge1$,
$$
\boxed{f(n)=-\frac{(n-1)!}{\lambda^n}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}\tilde h(k)}$$

### Q9
#### Solution
Soit $M=\sup_n|\tilde h(n)|\le 2\sup|h|<+\infty$. D'après (4),
$$|f(n)|\le\frac{(n-1)!}{\lambda^n}\,M\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}$$
Or $\frac{\lambda^{n+j}}{(n+j)!}\le\frac{\lambda^n}{n!}\frac{\lambda^j}{j!}$, donc
$$\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}\le\frac{\lambda^n}{n!}\sum_{j=0}^{+\infty}\frac{\lambda^j}{j!}$$
Comme $\sum_{j=0}^{+\infty}\frac{\lambda^j}{j!}=e^{\lambda}$ :
$$\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}\le\frac{\lambda^n}{n!}e^{\lambda}$$
Ainsi, pour $n\ge1$,
$$|f(n)|\le M e^{\lambda}\frac{(n-1)!}{n!}$$
$$M e^{\lambda}\frac{(n-1)!}{n!}=\frac{M e^{\lambda}}{n}$$
et comme $n\ge1$ :
$$|f(n)|\le M e^{\lambda}$$
La fonction $f$ est donc bornée sur $\{n\ge1\}$, et $f(0)\in\mathbb R$ : **toute fonction $f\in S_h$ est bornée**.

## Partie IV — Propriété de Lipschitz

On note $\Delta f(n)=f(n+1)-f(n)$. Pour $h=\mathbf 1_{\{m\}}$, on a $\tilde h(k)=\mathbf 1_{\{k=m\}}-p_m^{(\lambda)}$.

### Q10
#### Solution
Pour $1\le n\le m$, les entiers $k\in\{0,\ldots,n-1\}$ vérifient $k<m$, donc $\tilde h(k)=-p_m^{(\lambda)}$. La formule (3) donne, pour $1\le n\le m$,
$$
\boxed{f_m(n)=-\frac{(n-1)!}{\lambda^n}\,p_m^{(\lambda)}\sum_{k=0}^{n-1}\frac{\lambda^k}{k!}}$$

### Q11
#### Solution
Pour $n>m$, tous les $k\ge n$ vérifient $k>m$, donc $\tilde h(k)=-p_m^{(\lambda)}$. La formule (4) donne
$$f_m(n)=-\frac{(n-1)!}{\lambda^n}\Big(-p_m^{(\lambda)}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}\Big)$$
soit, pour $n>m$,
$$
\boxed{f_m(n)=\frac{(n-1)!}{\lambda^n}\,p_m^{(\lambda)}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}}$$
qui est strictement positive. **Signe de $f_m(n)$ pour $n\ge1$** : d'après Q10, $f_m(n)<0$ pour $1\le n\le m$ ; d'après ce qui précède, $f_m(n)>0$ pour $n>m$.

### Q12
#### Solution
Posons
$$u_n=\frac{(n-1)!}{\lambda^n}\sum_{k=0}^{n-1}\frac{\lambda^k}{k!}$$
$$v_n=\frac{(n-1)!}{\lambda^n}\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}$$
De sorte que $f_m(n)=-p_m^{(\lambda)}u_n$ si $1\le n\le m$, et $f_m(n)=p_m^{(\lambda)}v_n$ si $n>m$.

**Cas $1\le n<m$.** Alors
$$\Delta f_m(n)=-p_m^{(\lambda)}(u_{n+1}-u_n)$$
et
$$u_{n+1}-u_n=\frac{(n-1)!}{\lambda^{n+1}}\sum_{k=0}^{n}(n-k)\frac{\lambda^k}{k!}$$
qui est strictement positive, donc $\Delta f_m(n)<0$.

**Cas $n>m$.** Alors
$$\Delta f_m(n)=p_m^{(\lambda)}(v_{n+1}-v_n)$$
et
$$\frac{v_{n+1}}{v_n}=\frac{n}{\lambda}\cdot\frac{\sum_{k=n+1}^{+\infty}\frac{\lambda^k}{k!}}{\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}}$$
Or
$$\lambda\sum_{k=n}^{+\infty}\frac{\lambda^k}{k!}-n\sum_{k=n+1}^{+\infty}\frac{\lambda^k}{k!}=\sum_{j=n+1}^{+\infty}(j-n)\frac{\lambda^j}{j!}$$
qui est strictement positive, donc $v_{n+1}<v_n$ et $\Delta f_m(n)<0$.

**Conclusion** : $\Delta f_m(n)<0$ pour tout $n\in\mathbb N\setminus\{0,m\}$.

### Q13
#### Solution
**Cas $m=0$.** On a $\tilde h(0)=1-p_0^{(\lambda)}=1-e^{-\lambda}$, et (2) en $n=0$ donne $\lambda f_0(1)=\tilde h(0)$, donc
$$
\boxed{f_0(1)=\frac{1-e^{-\lambda}}{\lambda}}$$
(autrement dit, pour l'élément de $S_{\mathbf 1_0}$ normalisé par $f_0(0)=0$, on a $\Delta f_0(0)=f_0(1)-f_0(0)=\frac{1-e^{-\lambda}}{\lambda}$).

**Cas $m>0$.** D'après Q10 en $n=m$ (avec $p_m^{(\lambda)}\frac{(m-1)!}{\lambda^m}=\frac{e^{-\lambda}}{m}$) :
$$f_m(m)=-\frac{e^{-\lambda}}{m}\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}$$
et d'après Q11 en $n=m+1$ (avec $p_m^{(\lambda)}\frac{m!}{\lambda^{m+1}}=\frac{e^{-\lambda}}{\lambda}$) :
$$f_m(m+1)=\frac{e^{-\lambda}}{\lambda}\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}$$
D'où, pour $m>0$,
$$
\boxed{\Delta f_m(m)=\frac{e^{-\lambda}}{\lambda}\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}+\frac{e^{-\lambda}}{m}\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}}$$

### Q14
#### Solution
D'après Q12, $\Delta f_m(n)<0$ pour $n\ge1$, $n\ne m$, et $\Delta f_m(m)>0$ (Q13).

**Cas $m\ge1$.** Pour $1\le n<m$, on a $|\Delta f_m(n)|=f_m(n)-f_m(n+1)=p_m^{(\lambda)}(u_{n+1}-u_n)$, donc
$$\sum_{n=1}^{m-1}|\Delta f_m(n)|=p_m^{(\lambda)}(u_m-u_1)$$
Comme $u_1>0$ et $v_{m+1}>0$, le membre de droite est majoré par $p_m^{(\lambda)}(u_m+v_{m+1})$, qui n'est autre que $\Delta f_m(m)$ (Q13). Pour $n>m$, on a $|\Delta f_m(n)|=f_m(n)-f_m(n+1)=p_m^{(\lambda)}(v_n-v_{n+1})$ et $v_n\to0$, donc
$$\sum_{n=m+1}^{+\infty}|\Delta f_m(n)|=p_m^{(\lambda)}v_{m+1}$$
majoré par $\Delta f_m(m)$. Ainsi chaque $|\Delta f_m(n)|$ ($n\ge1$) est majoré par $\Delta f_m(m)$ :
$$\sup_{n\ge1}|\Delta f_m(n)|=\Delta f_m(m)$$
Montrons que $\Delta f_m(m)\le\frac{1-e^{-\lambda}}{\lambda}$. En multipliant par $\lambda e^{\lambda}$ et en écrivant $e^{\lambda}-1=\sum_{k=1}^{m}\frac{\lambda^k}{k!}+\sum_{k=m+1}^{+\infty}\frac{\lambda^k}{k!}$, cette inégalité équivaut à
$$\frac{\lambda}{m}\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}\le\sum_{k=0}^{m}\frac{\lambda^k}{k!}$$
Si $\lambda\le m$, c'est évident. Si $\lambda>m$, on compare terme à terme (pour $0\le k\le m-1$) :
$$\frac{\lambda^k}{k!}\le\frac{\lambda^m}{m!}\Big(\frac{m}{\lambda}\Big)^{m-k}$$
d'où
$$\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}\le\frac{\lambda^m}{m!}\cdot\frac{m}{\lambda-m}$$
ce qui donne $(\lambda-m)\sum_{k=0}^{m-1}\frac{\lambda^k}{k!}\le m\frac{\lambda^m}{m!}$, c'est-à-dire l'inégalité voulue.

**Cas $m=0$.** La fonction $f_0$ est positive et décroissante sur $\{n\ge1\}$ (Q11–Q12) et tend vers $0$ d'après (4), donc
$$\sup_{n\ge1}|\Delta f_0(n)|\le\sum_{n=1}^{+\infty}\big(f_0(n)-f_0(n+1)\big)$$
et cette somme télescope : elle vaut $f_0(1)=\frac{1-e^{-\lambda}}{\lambda}$.

Pour tout $m\ge0$ :
$$
\boxed{\sup_{n\ge1}|\Delta f_m(n)|\le\frac{1-e^{-\lambda}}{\lambda}}$$

### Q15
#### Solution
On a $h^+(n)=h(n)-\inf_{k}h(k)$. Notons $N\sim P_\lambda$. Alors
$$\widetilde{h^+}(n)=h^+(n)-\mathbb E[h^+(N)]$$
$$\mathbb E[h^+(N)]=\mathbb E[h(N)]-\inf h$$
donc $\widetilde{h^+}(n)=\tilde h(n)$. L'équation de Stein pour $h^+$ est donc la même que pour $h$ :
$$
\boxed{S_h=S_{h^+}}$$

### Q16
#### Solution
On a $0\le h^+\le M':=\sup h-\inf h$. Fixons $n\ge1$. Pour $m\ge n$, Q10 donne $|f_m(n)|=p_m^{(\lambda)}u_n$, donc
$$\sum_{m=n}^{+\infty}h^+(m)|f_m(n)|\le M'\,u_n\sum_{m=n}^{+\infty}p_m^{(\lambda)}$$
Or $\sum_{m=n}^{+\infty}p_m^{(\lambda)}\le 1$, donc la queue de la série est majorée par $M'\,u_n<+\infty$. Les termes d'indice $m<n$ sont en nombre fini : la série $\sum_{m=0}^{+\infty}h^+(m)f_m(n)$ converge absolument.

### Q17
#### Solution
Définissons $f(n)=\sum_{m=0}^{+\infty}h^+(m)f_m(n)$ pour $n\ge1$, et $f(0)=0$. Les séries convergent absolument (Q16). Pour $n\ge1$, on peut sommer les équations de Stein des $f_m$ :
$$\lambda f(n+1)-n f(n)=\sum_{m=0}^{+\infty}h^+(m)\big(\lambda f_m(n+1)-n f_m(n)\big)$$
$$\sum_{m=0}^{+\infty}h^+(m)\big(\lambda f_m(n+1)-n f_m(n)\big)=\sum_{m=0}^{+\infty}h^+(m)\big(\mathbf 1_{\{m\}}(n)-p_m^{(\lambda)}\big)$$
$$\sum_{m=0}^{+\infty}h^+(m)\big(\mathbf 1_{\{m\}}(n)-p_m^{(\lambda)}\big)=h^+(n)-\mathbb E[h^+(N)]$$
Or $h^+(n)-\mathbb E[h^+(N)]=\widetilde{h^+}(n)=\tilde h(n)$. Pour $n=0$ : $\lambda f(1)=\sum_m h^+(m)\lambda f_m(1)=\sum_m h^+(m)\tilde h_m(0)=h^+(0)-\mathbb E[h^+(N)]=\tilde h(0)$. Donc
$$
\boxed{f\in S_h}$$

### Q18
#### Solution
Si $f,g\in S_h$, leur différence $d$ vérifie $\lambda d(n+1)=n d(n)$ pour tout $n\ge0$ ; en $n=0$ cela donne $d(1)=0$, donc $d(n)=0$ pour tout $n\ge1$. Ainsi $\Delta f(n)$ ($n\ge1$) ne dépend pas du choix de $f\in S_h$.

Prenons $f$ donné par Q17. Pour $n\ge1$ :
$$\Delta f(n)=\sum_{m=0}^{+\infty}h^+(m)\Delta f_m(n)$$
D'après Q12, $\Delta f_m(n)<0$ dès que $m\ne n$, donc
$$\Delta f(n)\le h^+(n)\Delta f_n(n)$$
D'après Q14 (avec $m=n\ge1$), $\Delta f_n(n)\le\frac{1-e^{-\lambda}}{\lambda}$, donc
$$\Delta f(n)\le\frac{1-e^{-\lambda}}{\lambda}\,h^+(n)$$
Comme $h^+(n)\le\sup h-\inf h$, on obtient
$$\Delta f(n)\le\frac{1-e^{-\lambda}}{\lambda}\Big(\sup_{k}h(k)-\inf_{k}h(k)\Big)$$
Pour la minoration, appliquons ce résultat à $h^-:=\sup h-h\ge0$ : comme $\widetilde{h^-}=-\tilde h$, la fonction $g=-f$ appartient à $S_{h^-}$, donc
$$-\Delta f(n)=\Delta g(n)$$
et par le résultat qui précède appliqué à $h^-$ (dont $\sup h^-=\sup h-\inf h$) :
$$\Delta f(n)\ge-\frac{1-e^{-\lambda}}{\lambda}\Big(\sup h-\inf h\Big)$$
Pour tout $n\ge1$ :
$$
\boxed{\left|\Delta f(n)\right|\le\frac{1-e^{-\lambda}}{\lambda}\left(\sup_{k\in\mathbb N}h(k)-\inf_{k\in\mathbb N}h(k)\right)}$$

## Partie V — Application probabiliste

### Q19
#### Solution
Comme $S=W_k+X_k$ et $X_k\in\{0,1\}$ : si $X_k=1$, alors $S=W_k+1$ ; si $X_k=0$, les deux membres sont nuls. Donc
$$X_k f(S)=X_k f(W_k+1)$$
De plus $W_k=\sum_{j\ne k}X_j$ est indépendante de $X_k$, d'où
$$\mathbb E\big(f(W_k)X_k\big)=\mathbb E(f(W_k))\,\mathbb E(X_k)$$
Comme $\mathbb E(X_k)=r_k$ :
$$\mathbb E\big(f(W_k)X_k\big)=r_k\,\mathbb E(f(W_k))$$

### Q20
#### Solution
Puisque $\lambda=\sum_{k=1}^n r_k$ et $S=\sum_{k=1}^n X_k$,
$$\mathbb E\big(\lambda f(S+1)-S f(S)\big)=\sum_{k=1}^{n}r_k\,\mathbb E(f(S+1))-\sum_{k=1}^{n}\mathbb E\big(X_k f(S)\big)$$
D'après Q19, $\mathbb E(X_k f(S))=\mathbb E(X_k f(W_k+1))$. Or $S+1=W_k+X_k+1$, donc $f(S+1)-f(W_k+1)=X_k\big(f(W_k+2)-f(W_k+1)\big)$. Il vient
$$
\boxed{\mathbb E\big(\lambda f(S+1)-S f(S)\big)=\sum_{k=1}^{n}r_k\,\mathbb E\Big[X_k\big(f(W_k+2)-f(W_k+1)\big)\Big]}$$

### Q21
#### Solution
Soit $A\subset\mathbb N$ et $h=\mathbf 1_A\in\mathcal F$. Pour $f_A\in S_{\mathbf 1_A}$, l'équation de Stein donne, en passant à l'espérance (les fonctions considérées sont bornées) :
$$\mathbb E\big(\lambda f_A(S+1)-S f_A(S)\big)=\mathbb E\big(\widetilde{\mathbf 1_A}(S)\big)$$
Or $\widetilde{\mathbf 1_A}(n)=\mathbf 1_A(n)-P_\lambda(A)$, donc
$$\mathbb E\big(\widetilde{\mathbf 1_A}(S)\big)=\mathbb P(S\in A)-P_\lambda(A)$$
Par définition de la distance,
$$\operatorname{dist}(\mathrm{loi}(S),P_\lambda)=\sup_{A\subset\mathbb N}\big|\mathbb P(S\in A)-P_\lambda(A)\big|$$
$$
\boxed{\operatorname{dist}(\mathrm{loi}(S),P_\lambda)=\sup_{A\subset\mathbb N}\left|\mathbb E\big(\lambda f_A(S+1)-S f_A(S)\big)\right|}$$

### Q22
#### Solution
D'après Q20 appliquée à $f_A$, puis Q19 appliquée aux fonctions $n\mapsto f_A(n+1)$ et $n\mapsto f_A(n+2)$ :
$$\mathbb E\big(\lambda f_A(S+1)-S f_A(S)\big)=\sum_{k=1}^{n}r_k\,\mathbb E\big(X_k\Delta f_A(W_k+1)\big)$$
$$\sum_{k=1}^{n}r_k\,\mathbb E\big(X_k\Delta f_A(W_k+1)\big)=\sum_{k=1}^{n}r_k^{2}\,\mathbb E\big(\Delta f_A(W_k+1)\big)$$
Comme $W_k+1\ge1$, l'inégalité (5) appliquée à $h=\mathbf 1_A$ (pour laquelle $\sup h-\inf h=1$) donne
$$\left|\Delta f_A(W_k+1)\right|\le\frac{1-e^{-\lambda}}{\lambda}$$
Donc
$$\left|\mathbb E\big(\lambda f_A(S+1)-S f_A(S)\big)\right|\le\frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^{n}r_k^{2}$$
et, en passant au supremum sur $A$ (Q21), pour tout $n$ :
$$
\boxed{\operatorname{dist}(\mathrm{loi}(S),P_\lambda)\le\frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^{n}r_k^{2}}$$

## Bilan

- **Préliminaires** : $c=e^{-\lambda}$ (série exponentielle) ; $\operatorname{dist}\big((1-p,p,0,\ldots),(1-q,q,0,\ldots)\big)=|p-q|$ ; convergence absolue de $\sum f(n)p_n$ par comparaison à $\sum p_n=1$.
- **Caractérisation de Poisson** : l'identité-clé $\lambda p_n^{(\lambda)}=(n+1)p_{n+1}^{(\lambda)}$ ; avec $f=\mathbf 1_{\{k\}}$, $\lambda q_{k-1}=k q_k$, d'où $q_k=q_0\lambda^k/k!$, et la normalisation donne $Q=P_\lambda$.
- **Équation de Stein** : $f(0)$ est libre ($S_h$ infini) ; le facteur sommant $u_n=\lambda^n f(n)/(n-1)!$ donne (3) ; le centrage $\sum_k\tilde h(k)p_k^{(\lambda)}=0$ donne (4) ; bornitude : $|f(n)|\le 2e^{\lambda}\sup|h|/n$ pour $n\ge1$.
- **Lipschitz** : pour $h=\mathbf 1_m$, $f_m=-p_m^{(\lambda)}u_n$ sur $[1,m]$ et $f_m=p_m^{(\lambda)}v_n$ au-delà ; $\Delta f_m<0$ hors de $\{0,m\}$ (monotonie de $u_n$ et $v_n$) ; $\sup_{n\ge1}|\Delta f_m(n)|=\Delta f_m(m)\le(1-e^{-\lambda})/\lambda$ ; par linéarité ($h^+$, $h^-$), $|\Delta f(n)|\le\frac{1-e^{-\lambda}}{\lambda}(\sup h-\inf h)$.
- **Application** : $\operatorname{dist}(\mathrm{loi}(S),P_\lambda)\le\frac{1-e^{-\lambda}}{\lambda}\sum_{k=1}^n r_k^2$ (borne de Stein pour une somme de Bernoulli indépendantes).
- **Limite de la source** : extraction texte à glyphes dégradés (voir la revue) ; aucune figure dans l'énoncé ; les 22 questions du texte extrait (Q1–Q22) sont toutes traitées.
