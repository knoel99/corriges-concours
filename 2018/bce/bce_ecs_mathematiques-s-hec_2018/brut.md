# BCE ECS — Mathématiques S (HEC) 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve du 30 avril 2018 (4 h, sans calculatrice) établit la formule sommatoire de Poisson pour une gaussienne, puis l’applique à un jeu de pile ou face. Le préliminaire et les parties I à III calculent une intégrale à paramètre et reconstruisent une fonction périodique à partir de ses coefficients. La partie IV détermine lequel des deux joueurs est avantagé.

## Préliminaire

### Q1
#### Solution

**a)** Pour tout $k\in\mathbb N$, la fonction $t\mapsto t^ke^{-t^2}$ est continue sur $[0,+\infty[$. À l’infini, $t^{k+2}e^{-t^2}\to0$ par croissances comparées. L’intégrande est donc négligeable devant $1/t^2$, intégrable sur $[1,+\infty[$. **L’intégrale $A_k$ converge.**

**b)** Par symétrie de la densité normale centrée réduite,
$$\frac{1}{\sqrt{2\pi}}\int_0^{+\infty}e^{-s^2/2}\,ds=\frac12.$$
Le changement de variable $s=\sqrt2\,t$ donne $A_0=\sqrt\pi/2$. La primitive $-\frac12e^{-t^2}$ de $te^{-t^2}$ donne $A_1=1/2$. Enfin, une intégration par parties donne
$$A_2=\left[-\frac{t}{2}e^{-t^2}\right]_0^{+\infty}+\frac12 A_0.$$
Le terme de bord est nul, d’où
$$\boxed{(A_0,A_1,A_2)=\left(\frac{\sqrt\pi}{2},\frac12,\frac{\sqrt\pi}{4}\right).}$$

### Q2
#### Solution

Pour $x\in\mathbb R$ et $t\ge0$,
$$\begin{aligned}
|e^{-t^2}\cos(2xt)|&\le e^{-t^2},\\
|te^{-t^2}\sin(2xt)|&\le te^{-t^2}.
\end{aligned}$$
Les majorants ont pour intégrales $A_0$ et $A_1$. **Les deux intégrales, notées respectivement $F(x)$ et $G(x)$, convergent absolument.**

## Partie I — Calcul d’une fonction auxiliaire

### Q3
#### Solution

**a)** Pour $u\ne0$, la formule de Taylor-Lagrange à l’ordre zéro donne $\sin u=u\cos\xi$ pour un $\xi$ compris entre $0$ et $u$. Ainsi **$|\sin u|\le |u|$**, également pour $u=0$.

**b)** Posons $a=(u+v)/2$ et $b=(v-u)/2$. En retranchant les formules d’addition de $\cos(a-b)$ et $\cos(a+b)$, on obtient
$$\boxed{\cos u-\cos v=2\sin\left(\frac{u+v}{2}\right)\sin\left(\frac{v-u}{2}\right).}$$

**c)** Les deux résultats précédents donnent $|\cos u-\cos v|\le |u-v|$. Appliqués à $u=2xt$ et $v=2yt$, ils entraînent
$$|F(x)-F(y)|\le 2A_1|x-y|.$$
Comme $2A_1=1$, **$F$ est lipschitzienne et donc continue sur $\mathbb R$.**

### Q4
#### Solution

**a)** La formule de Taylor-Lagrange à l’ordre un donne, pour $u\ne0$, $\sin u=u-\frac{u^2}{2}\sin\xi$, où $\xi$ est entre $0$ et $u$. Par conséquent, pour tout réel $u$,
$$\boxed{|u-\sin u|\le\frac{u^2}{2}.}$$

**b)** Posons $a=2xt$, $b=2ht$ et $R=F(x+h)-F(x)+2hG(x)$. En développant $\cos(a+b)$, on trouve
$$R=\int_0^{+\infty}e^{-t^2}\bigl((\cos b-1)\cos a+(b-\sin b)\sin a\bigr)\,dt.$$
L’inégalité triangulaire et $1-\cos b\ge0$ donnent la majoration demandée :
$$|R|\le\int_0^{+\infty}e^{-t^2}\bigl(|(b-\sin b)\sin a|+(1-\cos b)|\cos a|\bigr)\,dt.$$

**c)** On a $1-\cos b=2\sin^2(b/2)\le b^2/2$ d’après Q3.a. Avec Q4.a, la parenthèse du majorant est au plus $b^2$. Ainsi $|R|\le4A_2h^2$, soit
$$\boxed{|F(x+h)-F(x)+2hG(x)|\le\sqrt\pi\,h^2.}$$

### Q5
#### Solution

**a)** Pour $h\ne0$, Q4.c donne
$$\left|\frac{F(x+h)-F(x)}{h}+2G(x)\right|\le\sqrt\pi\,|h|.$$
En faisant tendre $h$ vers zéro, on obtient la dérivabilité en tout $x$ et **$F'=-2G$.**

**b)** En intégrant par parties sur un segment puis en passant à la limite,
$$G(x)=\left[-\frac12e^{-t^2}\sin(2xt)\right]_0^{+\infty}+x\int_0^{+\infty}e^{-t^2}\cos(2xt)\,dt.$$
Le terme de bord est nul. Donc $G(x)=xF(x)$ et
$$\boxed{F'(x)=-2xF(x).}$$

**c)** La dérivée de $x\mapsto e^{x^2}F(x)$ est nulle sur $\mathbb R$. Cette fonction est constante, de valeur $F(0)=A_0$. Ainsi
$$\boxed{F(x)=\frac{\sqrt\pi}{2}e^{-x^2}.}$$

## Partie II — Fonction de Dirichlet

### Q6
#### Solution

**a)** Sur $\mathcal D=\mathbb R\setminus 2\pi\mathbb Z$, le quotient définissant $\varphi_n$ est continu car son dénominateur ne s’annule pas. Comme $\sin z\sim z$ en zéro,
$$\lim_{u\to0}\frac{\sin((n+\tfrac12)u)}{2\sin(u/2)}=n+\frac12.$$

**b)** Lorsque $u$ est remplacé par $u+2\pi$, les deux sinus changent de signe. Le quotient est donc $2\pi$-périodique sur $\mathcal D$. Il se prolonge continûment sur $\mathbb R$ en posant
$$\boxed{\varphi_n(2k\pi)=n+\frac12\quad(k\in\mathbb Z).}$$

**c)** Sur $\mathcal D$, c’est le quotient de deux fonctions impaires. Les valeurs du prolongement étant les mêmes en $2k\pi$ et $-2k\pi$, **$\varphi_n$ est paire sur $\mathbb R$.**

### Q7
#### Solution

**a)** Si $u\in2\pi\mathbb Z$, la somme vaut $n$. Sinon, c’est une somme géométrique :
$$\begin{aligned}
\sum_{k=1}^n e^{iku}
&=e^{iu}\frac{1-e^{inu}}{1-e^{iu}}\\
&=e^{i(n+1)u/2}\frac{\sin(nu/2)}{\sin(u/2)}.
\end{aligned}$$
Pour $n=0$, la somme est vide et vaut zéro.

**b)** Sur $\mathcal D$, on prend la partie réelle. La formule
$$2\sin(nu/2)\cos((n+1)u/2)=\sin((n+\tfrac12)u)-\sin(u/2)$$
donne, puis par continuité sur tout $\mathbb R$,
$$\boxed{\sum_{k=1}^n\cos(ku)=\varphi_n(u)-\frac12.}$$

**c)** Pour $k\ge1$ entier, l’intégrale de $\cos(ku)$ sur $[0,2\pi]$ est nulle. Il reste le terme constant $1/2$, d’où
$$\boxed{\int_0^{2\pi}\varphi_n(u)\,du=\pi.}$$

### Q8
#### Solution

Soit $P$ une primitive de $\psi$. La fonction $J(x)=P(x+T)-P(x)$ a pour dérivée $\psi(x+T)-\psi(x)$, nulle par périodicité. Ainsi $J(x)=J(0)$, soit
$$\boxed{\int_x^{x+T}\psi(u)\,du=\int_0^T\psi(u)\,du.}$$

## Partie III — Formule sommatoire de Poisson

### Q9
#### Solution

**a)** Fixons $\theta>0$ et $x\in\mathbb R$. Pour $k$ assez grand, $2k\pi-|x|\ge k\pi$. Les deux termes $f(x\pm2k\pi)$ sont donc majorés par $e^{-\theta\pi^2k^2}$, lui-même majoré par $e^{-\theta\pi^2k}$ pour $k\ge1$. **Les deux séries convergent** par comparaison à une série géométrique.

**b)** On peut écrire $H(x)=\sum_{k\in\mathbb Z}f(x+2k\pi)$, la somme étant absolument convergente. La parité de $f$ et le changement d’indice $k\mapsto-k$ donnent $H(-x)=H(x)$. En dérivant cette identité, puisque $H$ est de classe $C^1$ par hypothèse, on obtient **$H$ paire et $H'$ impaire**. Le changement d’indice $k\mapsto k+1$ donne aussi $H(x+2\pi)=H(x)$.

### Q10
#### Solution

**a)** Dans chaque terme de $H_N(x)=\sum_{k=-N}^N f(x+2k\pi)$, posons $u=x+2k\pi$. Comme $n$ est entier, $\cos(nx)=\cos(nu)$. Les intervalles obtenus sont contigus, donc
$$\boxed{\int_0^{2\pi}H_N(x)\cos(nx)\,dx=\int_{-2N\pi}^{2(N+1)\pi} f(u)\cos(nu)\,du.}$$

**b)** La fonction $u\mapsto f(u)\cos(nu)$ est paire et absolument intégrable sur $\mathbb R$, car elle est majorée en valeur absolue par la gaussienne $f$. En faisant tendre les deux bornes vers les infinis respectifs, il vient
$$\lim_{N\to\infty}\int_0^{2\pi}H_N(x)\cos(nx)\,dx=2\int_0^{+\infty}f(u)\cos(nu)\,du.$$

**c)** **La majoration imprimée est fausse**, même pour $x=2\pi$. Posons $b_k=e^{-4\theta\pi^2 k^2}$. En ce point, le reste vaut
$$\begin{aligned}
H(2\pi)-H_N(2\pi)
&=\sum_{k=N+1}^{\infty}(b_{k+1}+b_{k-1})\\
&=2\sum_{k=N+1}^{\infty}b_k+b_N-b_{N+1}.
\end{aligned}$$
Or $b_N>b_{N+1}$. Une borne correcte, suffisante pour la suite, découle de $|x\pm2k\pi|\ge2(k-1)\pi$ pour $x\in[0,2\pi]$ et $k\ge1$ :
$$\boxed{0\le H(x)-H_N(x)\le2\sum_{j=N}^{\infty}b_j\qquad(0\le x\le2\pi).}$$

**d)** Cette dernière borne tend vers zéro indépendamment de $x$ sur le segment. L’erreur sur l’intégrale contre $\cos(nx)$ est donc au plus $4\pi\sum_{j=N}^\infty b_j$, qui tend vers zéro. La limite de b) est bien l’intégrale de $H(x)\cos(nx)$. Avec $t=\sqrt\theta\,u$ et Q5.c, on obtient
$$\begin{aligned}
\int_0^{2\pi}H(x)\cos(nx)\,dx
&=2\int_0^{+\infty}f(u)\cos(nu)\,du\\
&=\frac2{\sqrt\theta}F\left(\frac{n}{2\sqrt\theta}\right)\\
&=\sqrt{\frac\pi\theta}\exp\left(-\frac{n^2}{4\theta}\right).
\end{aligned}$$

### Q11
#### Solution

Fixons $x\in[0,2\pi]$. Notons $a_n$ l’intégrale calculée en Q10.d et $S_N(x)=a_0+2\sum_{n=1}^Na_n\cos(nx)$.

**a)** En insérant les intégrales définissant les $a_n$, puis en utilisant la formule du produit de deux cosinus et Q7.b, on trouve
$$\begin{aligned}
S_N(x)
&=\int_0^{2\pi}H(u)\left[1+\sum_{n=1}^N\bigl(\cos(n(u+x))+\cos(n(u-x))\bigr)\right]du\\
&=\int_0^{2\pi}H(u)\varphi_N(u+x)\,du+\int_0^{2\pi}H(u)\varphi_N(u-x)\,du.
\end{aligned}$$

**b)** Posons respectivement $v=u+x$ et $v=u-x$. Les intégrandes transformés $H(v-x)\varphi_N(v)$ et $H(v+x)\varphi_N(v)$ sont $2\pi$-périodiques. Par Q8, on peut intégrer chacun sur $[0,2\pi]$, d’où
$$S_N(x)=\int_0^{2\pi}\frac{H(v+x)+H(v-x)}{2\sin(v/2)}\sin\left((N+\tfrac12)v\right)\,dv.$$
Aux extrémités, le produit s’interprète par continuité, à l’aide de $\varphi_N$.

**c)** À l’intérieur du segment, le dénominateur de $K_x$ est non nul. Par parité de $H$, son numérateur s’écrit $D_x(v)=H(x+v)+H(x-v)-2H(x)$. Les développements à l’ordre un en $x$ donnent $D_x(v)=o(v)$ en zéro, tandis que $2\sin(v/2)\sim v$. La limite est donc zéro. En posant $w=v-2\pi$, on a $D_x(v)=D_x(w)$ par périodicité et $2\sin(v/2)\sim-w$ lorsque $w\to0$. La limite en $2\pi$ est aussi zéro. **$K_x$ est continue sur $[0,2\pi]$.**

**d)** D’après Q7.c, l’intégrale de $2H(x)\varphi_N(v)$ sur le segment vaut $2\pi H(x)$. En la retranchant dans b), on obtient
$$\boxed{S_N(x)-2\pi H(x)=\int_0^{2\pi}K_x(v)\sin\left((N+\tfrac12)v\right)\,dv.}$$

### Q12
#### Solution

**a)** Pour $\lambda>0$, une intégration par parties donne
$$\int_0^1g(t)\sin(\lambda t)\,dt
=\left[-\frac{g(t)\cos(\lambda t)}{\lambda}\right]_0^1
+\frac1\lambda\int_0^1g'(t)\cos(\lambda t)\,dt.$$
La valeur absolue est majorée par $(|g(0)|+|g(1)|+\int_0^1|g'(t)|\,dt)/\lambda$. **La limite est nulle.**

**b)** Le résultat admis pour une fonction continue s’applique à $K_x$ sur $[0,2\pi]$, avec $\lambda=N+1/2$. Par Q11.d, $S_N(x)\to2\pi H(x)$. En remplaçant les $a_n$ par leur valeur de Q10.d et en divisant par $2\pi$, il vient, pour $\theta>0$ et $x\in[0,2\pi]$,
$$\boxed{\frac{1}{\sqrt{\pi\theta}}\left(\frac12+\sum_{n=1}^{\infty}e^{-n^2/(4\theta)}\cos(nx)\right)=\sum_{k\in\mathbb Z}e^{-\theta(x+2k\pi)^2}.}$$
La série de gauche converge absolument par comparaison à une série géométrique. La somme de droite est exactement $f(x)+\sum_{k=1}^\infty f(x+2k\pi)+\sum_{k=1}^\infty f(x-2k\pi)$.

## Partie IV — Une application probabiliste de la formule sommatoire de Poisson

### Q13
#### Solution

**a)** Au changement de main, le nouveau bloc comporte deux lancers de plus et commence à son premier lancer. Le test complété est :

```scilab
if j > s then
    v = -v;
    s = s + 2;
    j = 1;
end
```

**b)** À la sortie de la boucle, **`i` est le rang du premier Pile**, donc le nombre total de lancers effectués, lancer gagnant inclus.

**c)** **`v` désigne le joueur qui a la main** : `1` pour A et `-1` pour B. À la sortie, il désigne le vainqueur.

**d)** Initialiser `nA = 1;` avant le `while`, car A effectue le premier lancer. À la fin du corps du `while`, **après** le test de changement de main, insérer :

```scilab
if v == 1 then
    nA = nA + 1;
end
```

Chaque entrée dans la boucle rend nécessaire un nouveau lancer, attribué au joueur indiqué par la valeur mise à jour de `v`. Après la boucle, ajouter `disp(nA);`.

**e)** Pour un entier $M\ge1$, on simule $M$ parties indépendantes :

```scilab
function freq = estimeA(p, M)
    gains = 0;
    for r = 1:M
        if jeu(p) == 1 then
            gains = gains + 1;
        end
    end
    freq = gains / M;
endfunction
```

La fréquence retournée approche la probabilité de victoire de A pour $M$ grand, par la loi des grands nombres. Les affichages de `jeu` peuvent être supprimés pour ces répétitions.

### Q14
#### Solution

**a)** Posons $q=1-p$ et $T=X+Y$. Par indépendance, la probabilité de n’avoir aucun Pile au cours des $m$ premiers lancers est $q^m$. Sa limite est nulle, donc la partie se termine presque sûrement : **$P_p(H\cup K)=1$.** Pour $m\ge1$, il faut $m-1$ Faces puis un Pile pour avoir $T=m$. Ainsi
$$\boxed{P_p(T=m)=q^{m-1}p.}$$
**$X+Y$ suit la loi géométrique de paramètre $p$ sur $\{1,2,\ldots\}$.**

**b)** Si le premier lancer donne Pile, A gagne. Donc $p\le P_p(H)\le1$ et, par encadrement,
$$\boxed{\lim_{p\to1}P_p(H)=1.}$$

### Q15
#### Solution

**a)** Le bloc numéro $m\ge1$ a pour longueur $2m-1$. Comme la somme des $m$ premiers entiers impairs vaut $m^2$, ses rangs vont de $(m-1)^2+1$ à $m^2$ inclus. A joue les blocs $m=2n+1$. Tous leurs rangs sont possibles puisque les Faces précédentes ont une probabilité strictement positive. On obtient même l’égalité
$$\boxed{I=\bigcup_{n\ge0}\{4n^2+1,\ldots,4n^2+4n+1\}.}$$

**b)** Pour des entiers $0\le a<b$, la probabilité que le premier Pile tombe entre les rangs $a+1$ et $b$ inclus est $q^a-q^b$. Les blocs étant disjoints, on en déduit pour A
$$\boxed{P_p(H)=\sum_{n=0}^{\infty}\left(q^{4n^2}-q^{(2n+1)^2}\right).}$$
Les blocs de B vont du rang $(2n+1)^2+1$ au rang $(2n+2)^2$, d’où
$$\boxed{P_p(K)=\sum_{n=0}^{\infty}\left(q^{(2n+1)^2}-q^{(2n+2)^2}\right).}$$

### Q16
#### Solution

**a)** Prenons $x=\pi$ et $\theta=-1/(4\ln q)>0$ dans Q12.b. Alors $e^{-1/(4\theta)}=q$ et $\cos(n\pi)=(-1)^n$. En isolant le terme d’indice zéro, on obtient
$$\sum_{n=0}^{\infty}(-1)^nq^{n^2}-\frac12
=\sqrt{\pi\theta}\sum_{k\in\mathbb Z}e^{-\theta(\pi+2k\pi)^2}.$$
Le membre de droite est strictement positif. Par conséquent,
$$\boxed{\sum_{n=0}^{\infty}(-1)^n(1-p)^{n^2}>\frac12.}$$

**b)** Le regroupement par paires de cette série absolument convergente donne exactement $P_p(H)$ d’après Q15.b. Comme $H$ et $K$ sont disjoints et de réunion presque certaine,
$$\boxed{P_p(H)>\frac12>P_p(K).}$$
**Le jeu est strictement favorable à A pour toute valeur de $p\in]0,1[$.**

## Bilan

Le calcul de $F$ fournit les coefficients en cosinus de la gaussienne périodisée ; le noyau $\varphi_N$ permet de retrouver cette fonction à partir de ses coefficients. En $x=\pi$, la formule obtenue exprime l’écart $P_p(H)-1/2$ comme une somme de termes strictement positifs.
