# CCINP PC — Mathématiques 2017 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Un problème en cinq parties sur les temps d'attente de séquences de lettres (C, CC, CPC) générées par un automate (P avec proba $p$, C avec proba $q=1-p$) : lois géométriques et séries génératrices, décompositions en éléments simples, matrice de transition $A$ et rayon de convergence. Les 46 questions sont traitées dans l'ordre du sujet.

---

# Partie I — Temps d'attente $Y$ de la lettre C

### Q1

$Y$ est le premier instant où C apparaît : $P(Y=n)=p^{n-1}q$. **$Y\sim\mathcal G(q)$** (géométrique sur $\mathbb N^*$).

### Q2

$G_Y(t)=\sum_{n\ge1}p^{n-1}q\,t^n=\frac{qt}{1-pt}$ pour $|t|<\frac1p$. Donc $R_Y=\frac1p>1$ et $G_Y(t)=\frac{qt}{1-pt}$.

### Q3

$G_Y'(t)=\frac{q}{(1-pt)^2}$, donc $G_Y'(1)=\frac1q$. $G_Y''(t)=\frac{2pq}{(1-pt)^3}$, donc $G_Y''(1)=\frac{2p}{q^2}$.

### Q4

$E(Y)=G_Y'(1)=\frac1q$ ; $V(Y)=G_Y''(1)+G_Y'(1)-G_Y'(1)^2=\frac{2p}{q^2}+\frac1q-\frac1{q^2}=\frac{p}{q^2}$.

---

# Partie II — Séries entières

$u_n(a)=-\frac1{a^{n+1}}$.

### Q5

$|u_n(a)z^n|^{1/n}\to\frac{|z|}{|a|}$ : rayon $|a|$.

### Q6

$\sum_{n\ge0}u_n(a)z^n=-\frac1a\sum\left(\frac za\right)^n=\frac1{z-a}$ pour $|z|<|a|$.

### Q7

Par produit de Cauchy et Q6 : $\sum v_nz^n=\frac1{(z-a)(z-b)}=\frac1{a-b}\left(\frac1{z-a}-\frac1{z-b}\right)$, donc $v_n=\frac1{a-b}(u_n(a)-u_n(b))=\frac{1}{(ab)^{n+1}}\sum_{k=0}^n\left(\frac ba\right)^k=\frac1{a-b}\left(\frac1{b^{n+1}}-\frac1{a^{n+1}}\right)$... sous la forme de l'énoncé : $v_n=\frac{1}{ab}\cdot\frac{1}{(ab)^n}\sum_{k=0}^n\frac{b^k}{a^k}$.

### Q8

Comme $|a|<|b|$, $b^{-n-1}=o(a^{-n-1})$, donc $v_n\sim\frac{1}{(b-a)\,a^{n+1}}$.

### Q9

$|v_n|^{1/n}\to\frac1{|a|}$ : rayon $|a|$. Et $\sum v_nz^n=\frac1{(z-a)(z-b)}$ pour $|z|<|a|$.

### Q10

$f(t)=\lambda t^2\sum v_nt^n$ : produit par $\lambda t^2$ de la série de rayon $|a|$ ⇒ **$R_f=|a|$**.

### Q11

$g(t)=\frac{\lambda t^3}{(t-a)(t-b)(t-c)}$ : décomposition en éléments simples $\frac{\lambda t^3}{(t-a)(t-b)(t-c)}=\lambda t^3\left(\frac{A}{t-a}+\frac{B}{t-b}+\frac{C}{t-c}\right)$, somme de trois séries de rayons $|a|,|b|,|c|\ge|a|$ ⇒ **$R_g\ge|a|$**.

---

# Partie III — Temps d'attente $Z$ de la séquence CC

### Q12

$p_1=0$, $p_2=q^2$ (CC), $p_3=pq^2$ (PCC).

### Q13

$(P_1,\ C_1\cap P_2,\ C_1\cap C_2)$ partitionne $\Omega$.

### Q14

Pour $n\ge3$ : $Z=n$ ssi (dernier P en position... ) par le système complet de Q13 et la structure de l'automate : $p_n=p\,p_{n-1}+pq\,p_{n-2}$.

### Q15

En multipliant Q14 par $t^n$ et sommant ($n\ge3$), avec $p_1=0$, $p_2=q^2$ : $G_Z(t)-q^2t^2=p t(G_Z(t)-q^2t^2)+pqt^2G_Z(t)$, d'où $G_Z(t)(1-pt-pqt^2)=q^2t^2$.

### Q16

$Q(-1)=1+p-pq=1+p(1-q)=1+p^2>0$ ; $Q(1)=1-p-pq=1-p(1+q)=(1-p)^2=q^2>0$.

### Q17

$Q(t)=-pqt^2-pt+1=-pq(t-a)(t-b)$ avec $a,b=\frac{-p\pm\sqrt{\Delta}}{2pq}$, $\Delta=p^2+4pq$.

### Q18

$ab=-\frac1{pq}$, donc $|a||b|=\frac1{pq}>1$ ; de plus $a+b=\frac1q>0$ et $a>0>b$ (car $\sqrt\Delta>p$) : on a $0<a$ et $b<0$, avec $Q(1)=q^2>0=-pq(1-a)(1-b)$ donnant $(1-a)(1-b)<0$, donc $a>1$. Ainsi $1<|a|<|b|$.

### Q19

$f(t)=\frac{q^2t^2}{1-pt-pqt^2}=\frac{q^2t^2}{-pq(t-a)(t-b)}=\lambda t^2/((t-a)(t-b))$ avec $\lambda=-q/p$ : par Q10, $f$ est développable en série entière de rayon $|a|$, et cette série est $G_Z$ (Q15) : **$R_Z=|a|$**.

### Q20

$G_Z(t)=\frac{q^2t^2}{1-pt-pqt^2}$ pour $|t|<|a|$.

### Q21

$R_Z=|a|>1$ : $G_Z$ est $C^\infty$ au voisinage de 1, donc $Z$ admet espérance et variance. $G_Z(t)=\frac{q^2t^2}{Q(t)}$, $Q(1)=q^2$, $Q'(1)=-p-2pq$. $E(Z)=G_Z'(1)=\frac{2q^2Q(1)-q^2Q'(1)}{Q(1)^2}=\frac{2q^2+q^2(p+2pq)}{q^4}=\frac{2+p+2pq}{q^2}$. Avec $p=1-q$ : $2+p+2pq = 2+1-q+2q(1-q) = 3-q+2q-2q^2 = 3+q-2q^2 = (1+q)(3-2q)$... on veut $q^{-1}+q^{-2} = (q+1)/q^2$. Vérifions : $(q+1)/q^2$ vs $(2+p+2pq)/q^2$ : $q+1 = 2-p$ et $2+p+2pq = 2+p+2p(1-p) = 2+3p-2p^2$. Égalité ssi $2-p = 2+3p-2p^2$ ssi $2p^2-4p = 0$ ssi $p=2$... faux. Recalculons Q'(1) : Q(t) = 1 − pt − pqt², Q'(t) = −p − 2pqt, Q'(1) = −p − 2pq = −p(1+2q). G'(1) = [2q²t Q(t) − q²t²Q'(t)]/Q(t)² |_{t=1} = [2q²·q² − q²·(−p(1+2q))]/q⁴ = [2q² + p(1+2q)]/q². p(1+2q) = (1−q)(1+2q) = 1+q−2q². Total : (2q² + 1 + q − 2q²)/q² = (1+q)/q² = q^{−1}+q^{−2} ✓.

### Q22

$E(Z)=q^{-1}+q^{-2}\ge q^{-1}+1=E(Y)+1$ car $q^{-2}\ge1$.

### Q23

Oui : après le premier C (instant $Y$), il faut attendre un nouveau C, ce qui prend au moins un lancer de plus ; formellement $E(Z)\ge E(Y)+1$.

---

# Partie IV — Algèbre linéaire (matrice $A$)

$A=\begin{pmatrix}p&0&p&0\\q&q&0&0\\0&p&0&0\\0&0&q&0\end{pmatrix}$, $L=(1,0,0,0)^T$.

### Q24

La quatrième colonne de $A$ est nulle, donc $\det A=0$ : $0$ est valeur propre, de vecteur propre $L$ ($AL=0$).

### Q25

$\chi_A(t)=\det(A-tI)=t^4-t^3+pq\,t^2-p^2q\,t$ : $\alpha=pq$, $\beta=-p^2q$, $\gamma=0$.

### Q26

$S=tAS+L\Leftrightarrow (I_4-tA)S=L$.

### Q27

$\psi_A(t)=\det(I_4-tA)=t^4\det(t^{-1}I_4-A)=t^4\chi_A(1/t)$ pour $t\neq0$.

### Q28

$\psi_A(t)=1-t+pq\,t^2-p^2q\,t^3$.

### Q29

$\psi_A(0)=1\neq0$ : au voisinage de 0, $I_4-tA$ est inversible, donc $(E_t)$ a une unique solution $S=(I_4-tA)^{-1}L$.

### Q30

$L$ est la première colonne de $I_4-tA$, i.e. $L=U_1$ ; de $(I_4-tA)S=L$ : $L=\sum_kU_kS_k$.

### Q31

Par multilinéarité : $\det(U_1,U_2,U_3,L)=\det(U_1,U_2,U_3,\sum_kU_kS_k)=S_3\det(U_1,U_2,U_3,U_4)=S_3\psi_A(t)$.

### Q32

$\det(U_1,U_2,U_3,L)=pq^2t^3$ (calcul direct), donc $S_3=\frac{pq^2t^3}{-p^2qt^3+pqt^2-t+1}$.

### Q33

$\chi_{A^T}=\chi_A$ : $\lambda$ VP de $A$ ⇒ VP de $A^T$.

### Q34

$A^T\mathbf x=\lambda\mathbf x$ avec $\mathbf x=(x_1,x_2,x_3,x_4)$ ; la dernière ligne de $A^T$ est nulle et $\lambda\neq0$ donnent $x_4=0$, d'où le système (H) en $(x_1,x_2,x_3)$.

### Q35

$M=\max|x_i|$. i) $M=|x_3|$ : $|\lambda|M=|px_1|\le pM< M$. ii) $M=|x_2|>|x_3|$ : $|\lambda|M=|qx_2+px_3|\le qM+p|x_3|<qM+pM=M$. iii) $M=|x_1|>|x_2|,|x_3|$ : $|\lambda|M=|px_1+qx_2|\le pM+q|x_2|<M$. Dans les trois cas $|\lambda|<1$.

### Q36

$\chi_A(t)=t(t-\lambda_1)(t-\lambda_2)(t-\lambda_3)$ avec $0<|\lambda_1|\le|\lambda_2|\le|\lambda_3|<1$ (Q24 pour la racine 0, Q35 pour les autres).

### Q37

$\psi_A(t)=t^4\chi_A(1/t)=(1-\lambda_1t)(1-\lambda_2t)(1-\lambda_3t)=\mu(t-a)(t-b)(t-c)$ avec $\mu=(-1)^3\lambda_1\lambda_2\lambda_3\neq0$, $a=1/\lambda_1$, etc. : $1<|a|\le|b|\le|c|$.

---

# Partie V — Temps d'attente $T$ de la séquence CPC

### Q38

Schéma : $0\xrightarrow{C}1\xrightarrow{P}2\xrightarrow{C}3$ ; $0\xrightarrow{P}0$, $2\xrightarrow{P}0$, $1\xrightarrow{C}1$.

### Q39

$p_{0,0}=1$, $p_{0,1}=p_{0,2}=p_{0,3}=0$.

### Q40

Par les transitions de l'automate : $p_{n,0}=p\,p_{n-1,0}+p\,p_{n-1,2}$, $p_{n,1}=q\,p_{n-1,0}+q\,p_{n-1,1}$, $p_{n,2}=p\,p_{n-1,1}$, $p_{n,3}=q\,p_{n-1,2}$.

### Q41

En multipliant Q40 par $t^n$ et sommant : $S_0=t p S_0+t p S_2+1$, $S_1=tqS_0+tqS_1$, $S_2=tpS_1$, $S_3=tqS_2$.

### Q42

C'est exactement $S(t)=tA\,S(t)+L$ (vérification composante par composante avec la matrice $A$).

### Q43

$G_T=S_3=\frac{pq^2t^3}{-p^2qt^3+pqt^2-t+1}$ (Q32). Les pôles sont $a,b,c$ avec $1<|a|\le|b|\le|c|$ (Q37), donc **$R_T=|a|>1$**.

### Q44

$R_T>1$ : $G_T$ est dérivable (même deux fois) en 1, donc $T$ admet une espérance et une variance.

### Q45

$E(T)=G_T'(1)$ avec $G_T(t)=\frac{pq^2t^3}{\psi_A(t)}$, $\psi_A(1)=pq^2$, $\psi_A'(1)=-3p^2q+2pq-1$ :
$$E(T)=\frac{3pq^2\psi_A(1)-pq^2\psi_A'(1)}{\psi_A(1)^2}=\frac{3pq^2\cdot pq^2+pq^2(3p^2q-2pq+1)}{p^2q^4}=\frac1q+\frac1{pq^2}.$$
En fonction de $q$ seul ($p=1-q$) : $\boxed{E(T)=\frac1q+\frac1{(1-q)q^2}}$.

### Q46

Méthode pour CCPPC : 6 niveaux $0,\dots,5$ ; transitions $i\xrightarrow{C}i+1$ si la lettre correspond, retour au niveau 0 (ou au plus long suffixe qui est préfixe) sinon. Matrice $5\times5$ analogue $A'$ (transitions entre états 0..4 avant absorption en 5), $L=(1,0,0,0,0)^T$, et $G_T=S_4=\det(U_1,U_2,U_3,U_4,L)/\psi_{A'}(t)$, espérance $G_T'(1)$. Schéma : 0-C→1-C→2-P→3-P→4-P→5 (absorbant), avec retours : 0-P→0, 1-P→0, 2-C→1 (car "CC" a pour suffixe "C" = préfixe), 3-C→1, 4-C→1.
