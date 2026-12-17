# HEC Option générale — Mathématiques I 1979 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Partie I

Notons $c=(a+b)/2$ et $L=b-a$.

### Question 1.a

La tangente en $(c,f(c))$ a pour coefficient directeur $f'(c)$. Son équation est $y=\tau(x)$ avec

$$\boxed{\tau(x)=f(c)+(x-c)f'(c).}$$

### Question 1.b

Le terme $x-c$ est impair autour de $c$, donc son intégrale sur $[a,b]$ est nulle. Il reste

$$\boxed{\int_a^b\tau(x)\,dx=L f(c).}$$

### Question 2

Comme $f''\geq 0$ sur $]a,b[$, $f'$ y est croissante au sens large. Ainsi $\psi'(x)=f'(x)-f'(c)$ est négative ou nulle à gauche de $c$ et positive ou nulle à droite. Par continuité jusqu'aux bornes, $\psi$ décroît sur $[a,c]$ puis croît sur $[c,b]$. Son minimum vaut $\psi(c)=0$. Donc **$\psi(x)\geq 0$ sur tout l'intervalle**.

### Question 3.a

Sa pente est $m=(f(b)-f(a))/L$. En imposant la valeur en $a$, on obtient

$$\boxed{\delta(x)=f(a)+m(x-a).}$$

### Question 3.b

Il existe $d\in ]a,b[$ tel que $f'(d)=m$. La dérivée $\theta'=f'-m$ est donc négative ou nulle sur $]a,d[$ et positive ou nulle sur $]d,b[$. Ainsi $\theta$ décroît sur $[a,d]$ puis croît sur $[d,b]$. Comme $\theta(a)=\theta(b)=0$, **$\theta(x)\leq 0$**.

### Question 3.c

En intégrant l'expression de la question 3.a, on trouve

$$\int_a^b\delta(x)\,dx=L f(a)+mL^2/2=\boxed{\frac{L}{2}(f(a)+f(b)).}$$

### Question 4

La comparaison $\tau\leq f\leq\delta$ donne **$J\leq I\leq K$**, donc aussi $J\leq K$. Pour $f(x)=1/x$ sur $[1,3]$, on a $f''(x)=2/x^3>0$. Le milieu vaut 2, l'intégrale vaut $\ln 3$ et les deux bornes sont $2f(2)=1$ et $f(1)+f(3)=4/3$. D'où

$$\boxed{1\leq\ln 3\leq 4/3.}$$

## Partie II

### Question 1

Pour $x\ne c$, la condition $\varphi(x)=0$ fixe $\lambda=\psi(x)/(x-c)^2$. Comme $\varphi(c)=\varphi(x)=0$, Rolle donne un $z$ strictement entre $c$ et $x$ tel que $\varphi'(z)=0$. Or $\varphi'(c)=0$. Une seconde application sur le segment d'extrémités $c,z$ donne un $v_0$ intérieur avec $0=\varphi''(v_0)=f''(v_0)-2\lambda$. Ainsi **$\lambda=f''(v_0)/2$** et $\psi(x)=(x-c)^2f''(v_0)/2$. Sous l'hypothèse de la partie I, cette expression est positive ou nulle, et $\psi(c)=0$.

### Question 2.a

Pour $x\ne c$, la borne sur $|f''|$ dans la formule précédente donne

$$\boxed{|f(x)-f(c)-(x-c)f'(c)|\leq \frac{M_2}{2}(x-c)^2.}$$

Pour $x=c$ les deux membres sont nuls.

### Question 2.b

On a $\int_a^b(x-c)^2\,dx=L^3/12$. L'inégalité triangulaire et I.1.b donnent donc

$$\boxed{\left|\int_a^b f(x)\,dx-Lf(c)\right|\leq M_2 L^3/24.}$$

Pour $f(x)=Ax^2+Bx+C$ avec $A\ne0$, l'écart signé vaut $A L^3/12=f'' L^3/24$. Le choix $M_2=2|A|$ donne l'égalité en valeur absolue.

## Partie III

### Question 1.a

Posons $E(f)=\int_a^b f(x)\,dx-Lf(c)-L^2(f'(b)-f'(a))/24$. Pour $f=1$, l'intégrale vaut $L$, le rectangle aussi, et la dérivée est nulle. **$E(1)=0$.**

### Question 1.b

L'intégrale de $x$ vaut $(b^2-a^2)/2=Lc$ et $f'(b)-f'(a)=0$. **$E(x)=0$.**

### Question 1.c

Pour $x^2$, l'écart au rectangle vaut $L^3/12$. Comme $f'(b)-f'(a)=2L$, la correction est $L^3/12$. **$E(x^2)=0$.**

### Question 1.d

Sur l'intervalle centré, seuls $c^3$ et $3ct^2$ contribuent à l'intégrale de $(c+t)^3$. L'écart au rectangle vaut donc $3cL^3/12=cL^3/4$. La différence des pentes vaut $3(b^2-a^2)=6cL$, ce qui donne la même correction. **$E(x^3)=0$.** Par linéarité, **$E(P)=0$ pour tout polynôme de degré au plus 3**.

### Question 2.a

Les termes contenant une dérivée de $\alpha$ d'ordre 1 à 4 s'annulent deux à deux dans la dérivée du produit alterné. Comme $\alpha^{(5)}=0$, il reste $\beta'(t)=\alpha(t)g^{(5)}(t)$. En $u$, seule la dérivée quatrième de $\alpha$ subsiste et vaut 1, donc $\beta(u)=g(u)$. En 0, l'imparité donne $g(0)=g''(0)=g^{(4)}(0)=0$ et $\beta(0)=ug'(0)+u^3g'''(0)/6$. En intégrant de 0 à $u$, on obtient

$$\boxed{g(u)=ug'(0)+\frac{u^3}{6}g'''(0)+\frac1{24}\int_0^u (u-t)^4 g^{(5)}(t)\,dt.}$$

### Question 2.b

Pour $p(t)=(u-t)^2/2$, la dérivée de $p g^{(4)}-p'g'''+p''g''$ est $p g^{(5)}$. Les valeurs aux bornes sont $g''(u)$ et $ug'''(0)$ puisque $g^{(4)}(0)=g''(0)=0$. D'où

$$\boxed{g''(u)=ug'''(0)+\frac12\int_0^u(u-t)^2 g^{(5)}(t)\,dt.}$$

### Question 2.c

En retranchant $u^2g''(u)/6$ à $g(u)-ug'(0)$, les termes en $g'''(0)$ se compensent. Le résultat est $-\frac1{24}\int_0^u (u-t)^2(u^2+2ut-t^2)g^{(5)}(t)\,dt$. Pour $t=us$, $0\leq s\leq1$, le second facteur vaut $u^2(1+2s-s^2)\geq0$. Le noyau garde donc son signe, même si les bornes d'intégration sont inversées. Par suite,

$$\left|g(u)-ug'(0)-\frac{u^2}{6}g''(u)\right|\leq \frac{N_5}{24}\left|\int_0^u(u-t)^2(u^2+2ut-t^2)\,dt\right|.$$

L'intégrale vaut $u^5\int_0^1(1-4s^2+4s^3-s^4)\,ds=7u^5/15$, formule également vraie pour $u=0$. La borne est donc **$7N_5|u|^5/360$**.

### Question 3

La transcription imprime $-1$ en borne inférieure. Cela peut sortir du domaine de $f$, et ne donne généralement pas de fonction impaire. La borne qui convient est $-u$. Posons $h=L/2$ et $g(u)=\int_{-u}^u f(c+t)\,dt$ pour $|u|\leq h$. Cette fonction est impaire, $g(h)=\int_a^b f$, $g'(u)=f(c+u)+f(c-u)$, $g''(u)=f'(c+u)-f'(c-u)$ et $g^{(5)}(u)=f^{(4)}(c+u)+f^{(4)}(c-u)$. On peut donc prendre $N_5=2M_4$. En appliquant 2.c en $h$, avec $g'(0)=2f(c)$, on trouve

$$\boxed{\left|\int_a^b f(x)\,dx-Lf(c)-\frac{L^2}{24}\bigl(f'(b)-f'(a)\bigr)\right|\leq \frac{7M_4L^5}{5760}.}$$

Pour tout polynôme de degré au plus 3, la dérivée quatrième est nulle. L'erreur vaut donc zéro, comme en III.1.
