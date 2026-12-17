# Agro-Véto BCPST — Maths 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## I — Évolution de Wright-Fisher

> [!INDICATION]
> Les probabilités de transition depuis un état forment une colonne. Cherchez d’abord les deux états absorbants, puis un troisième vecteur propre. Pour généraliser la conservation de la moyenne, reconnaissez une loi binomiale conditionnelle.

**1.** Pour $N=1$ les états 0 et 2 restent inchangés. Depuis l’état 1, le nombre de succès suit la loi binomiale de paramètres $2,1/2$. La formule des probabilités totales donne $V_{n+1}=MV_n$ avec
$$M=\begin{pmatrix}1&1/4&0\\0&1/2&0\\0&1/4&1\end{pmatrix}.$$

**2.** Les vecteurs $e_1,e_3$ sont propres pour 1 et $v=(-1,2,-1)^t$ est propre pour $1/2$. Le deuxième coefficient de $v$ garantit l’indépendance des trois vecteurs. Ainsi $M=PDP^{-1}$ avec $P=(e_1,e_3,v)$ et $D=\operatorname{diag}(1,1,1/2)$.

**3.** Puisque $e_2=(e_1+e_3+v)/2$, la colonne centrale de $M^n$ vaut $(e_1+e_3+2^{-n}v)/2$. Les deux autres colonnes restent fixes. En posant $h_n=(1-2^{-n})/2$, on obtient
$$M^n=\begin{pmatrix}1&h_n&0\\0&2^{-n}&0\\0&h_n&1\end{pmatrix}.$$

**4a–b.** Si $V_0=(p,q,r)^t$, alors $V_n=(p+h_nq,2^{-n}q,r+h_nq)^t$. Par conséquent $E(X_n)=2r+(2^{-n}+2h_n)q=2r+q=E(X_0)$. La probabilité d’être dans un état extrême vaut $1-2^{-n}q$, qui tend vers 1.

**5a–c.** $S_i$ est la moyenne d’une binomiale $\mathcal B(2N,i/(2N))$, donc $S_i=i$ (y compris aux extrémités). La formule de l’espérance totale donne $E(X_{n+1})=\sum_i iP(X_n=i)=E(X_n)$. Dans ce modèle le nombre moyen de copies de l’allèle A se conserve, bien que chaque population particulière puisse varier.

**6a–b.** Pour $1\le k\le 2N-1$, la probabilité conditionnelle cherchée vaut $(k/(2N))^{2N}+(1-k/(2N))^{2N}$. Les deux bases sont au moins $1/(2N)$. La somme est donc minorée par $c=2(1/(2N))^{2N}$. Les deux états extrêmes sont absorbants. En conditionnant sur l’état courant on trouve $u_{n+1}\ge u_n+c(1-u_n)$.

**6c–d.** $1-w_{n+1}=(1-\alpha)(1-w_n)$, d’où $w_n=1-(1-u_0)(1-\alpha)^n\to1$. Pour $\alpha=c\in(0,1)$, la récurrence précédente entraîne $1-u_n\le(1-u_0)(1-c)^n$. Ainsi $u_n\to1$. Comme les états extrêmes sont absorbants, la population finit presque sûrement par ne porter que l’un des deux allèles.

## II — Équilibre de Hardy-Weinberg

> [!INDICATION]
> Écrivez chaque effectif comme une somme d’indicatrices. Pour prouver la positivité stricte de la covariance en tant que matrice, demandez-vous comment une combinaison des effectifs pourrait prendre une valeur constante alors que trois populations homogènes sont possibles.

**7–8.** $N_1$ compte les succès de $N$ tirages indépendants de probabilité $p_1$ et suit $\mathcal B(N,p_1)$. Son espérance est $Np_1$ et sa variance $Np_1(1-p_1)$.

**9.** Le théorème central limite appliqué aux indicatrices indépendantes, de même loi et de variance $p_1(1-p_1)>0$, donne la limite $\int_a^b e^{-x^2/2}\,dx/\sqrt{2\pi}$. La loi limite continue ne charge aucune borne.

**10a–c.** $W$ est réelle symétrique par symétrie de la covariance. Le théorème spectral s’applique. Pour $v=(a,b)^t$, le développement de la variance donne $v^tWv=a^2V(N_1)+2ab\operatorname{Cov}(N_1,N_2)+b^2V(N_2)=V(aN_1+bN_2)\ge0$. Avec $v$ propre non nul, cela donne $\lambda\|v\|^2\ge0$.

**10d–e.** Si la variance s’annulait, $aN_1+bN_2$ serait constante presque sûrement. Les populations composées uniquement de types 1, 2 ou 3 ont chacune une probabilité strictement positive. La constante devrait donc valoir à la fois $aN,bN,0$, ce qui impose $a=b=0$. Toute valeur propre est strictement positive. Avec une matrice orthogonale $P$ de vecteurs propres et $D=\operatorname{diag}(\sqrt{\lambda_1},\sqrt{\lambda_2})$, on obtient $W=PD^2P^t$.

**11.** Pour $A=D^{-1}P^t$, le produit $AWA^t$ se réduit à $I_2$. Ainsi $V(Y_1)=V(Y_2)=1$ et $\operatorname{Cov}(Y_1,Y_2)=0$.

**12a–b.** $N_1+N_2=N-N_3$ a variance $Np_3(1-p_3)$. En retranchant les variances individuelles dans la formule de variance d’une somme et en utilisant $p_3=1-p_1-p_2$, on trouve $\operatorname{Cov}(N_1,N_2)=-Np_1p_2$.

**12c–d.** Le déterminant de $W$ vaut $N^2p_1p_2p_3$. Par la formule d’inversion en dimension deux,
$$W^{-1}=\frac1N\begin{pmatrix}1/p_1+1/p_3&1/p_3\\1/p_3&1/p_2+1/p_3\end{pmatrix}.$$
D’autre part $A^tA=PD^{-2}P^t=W^{-1}$. Posons $d_i=N_i-Np_i$. Alors $d_3=-d_1-d_2$ et
$$Y_1^2+Y_2^2=(d_1,d_2)W^{-1}(d_1,d_2)^t
=\frac{d_1^2}{Np_1}+\frac{d_2^2}{Np_2}+\frac{(d_1+d_2)^2}{Np_3}.$$

## III — Loi limite

> [!INDICATION]
> Commencez par la fonction de répartition de $Z^2$ en distinguant le signe de son argument. Lors de la convolution, déterminez entre quelles bornes les deux facteurs sont simultanément non nuls. La normalisation de la densité fixe la constante demandée.

**13.** Pour $t<0$, la fonction de répartition est nulle. Pour $t\ge0$, elle vaut $P(-\sqrt t\le Z\le\sqrt t)=2\Phi(\sqrt t)-1$. Elle est continue en 0. En dérivant sur $t>0$, on obtient $e^{-t/2}/\sqrt{2\pi t}$. Cette fonction est intégrable au voisinage de 0 et son intégrale donne la fonction de répartition. On peut affecter la valeur 0 en $t=0$.

**14.** $E(Z^2)=1$ par la variance du normal centré réduit. Si $\varphi$ est sa densité, $\varphi'=-x\varphi$ donne par intégration par parties $E(Z^4)=3\int x^2\varphi(x)\,dx=3$ sur la droite réelle. Le terme de bord $x^3\varphi(x)$ s’annule aux deux infinis. Ainsi $V(Z^2)=3-1=2$.

**15.** Pour $x>0$, poser $t=xu$ donne $h(x)=\int_0^1du/\sqrt{u(1-u)}=C$, indépendant de $x$.

**16a–b.** Pour $x>0$, les deux facteurs du produit de convolution ne contribuent que sur $0<t<x$. Leur produit est $e^{-x/2}/(2\pi\sqrt{t(x-t)})$, d’où la densité $Ce^{-x/2}/(2\pi)$. Elle est nulle pour $x<0$. Son intégrale totale vaut $C/\pi=1$, donc $C=\pi$. La somme suit la loi exponentielle de taux $1/2$, ou loi du chi-deux à deux degrés de liberté. Son espérance vaut 2 et sa variance 4.
