# CCINP TSI — Modélisation 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Trois parties indépendantes sur le stabilisateur d'images Slick, 17 questions. **Partie I — Capteur MEMS** : oscillateur masse-ressorts-amortisseurs ($\ddot x+\frac{2\mu}{m_4}\dot x+\frac{2k}{m_4}x=-a$), filtrage passe-bas valable pour $f\ll f_0=\frac1{2\pi}\sqrt{2k/m_4}$, pont capacitif différentiel ($\frac{C_1-C_2}{C_1+C_2}=\frac xd$), lien accélération-tension $a=-\frac{2kd}{m_4}\frac{v_3-V_s/2}{V_1\sin\omega t}$. **Partie II — Orientation de la caméra** : matrices de rotation et angles de Cardan (exemple $(\varphi,\theta,\psi)=(\frac\pi2,\frac\pi4,\frac{3\pi}4)$, blocage de Cardan à $\theta=\frac\pi2$), quaternions comme matrices 4×4 de H (dim 4, $E_1^2=-I_4$, $E_1E_2=E_3$, $N(Q)$, $Q^TQ^T=N(Q)I_4$, $|\det Q|=N(Q)^2$, $u_Q(M)=QMQ^T$, exemple $Q=\frac{I_4+E_1+E_2-E_3}{2}$ d'axe $E_1+E_2-E_3$). **Partie III — Matériau du bras 1** : poutre encastrée ($M_f(x)=-F(L-x)$, $v(L)=-\frac{FL^3}{3EI}$, raideur $K=\frac{3EI}{L^3}$), tube rectangulaire ($I\approx\frac{(3b+h)h^2e}{6}$, $m\approx2\rho e(b+h)L$), indice de performance $I_p=\frac E\rho$ (diagramme log-log, droite de pente 1, meilleure ordonnée à l'origine → carbures). Durée : 3 h.

---

# Partie I — Étude du capteur d'accélération

## Q1

a) TRD sur la partie mobile 4 selon $\vec x_0$ : $m_4\ddot x_4=-2k(x_4-x_3)-2\mu(\dot x_4-\dot x_3)$. Avec $x=x_4-x_3$ et $a=\ddot x_3$ : $\ddot x+\frac{2\mu}{m_4}\dot x+\frac{2k}{m_4}x=-a(t)$.
b) (2) valable si $a(t)$ varie lentement devant la pulsation propre : $f\ll f_0=\frac1{2\pi}\sqrt{\frac{2k}{m_4}}$ (régime quasi-statique du capteur).

## Q2

a) Loi des nœuds en $v_3$ : $C_1(\dot v_1-\dot v_3)+C_2(\dot v_2-\dot v_3)=\frac{V_s-v_3}{R}$.
b) Avec $v_1=\frac{V_s}2+V_1\sin\omega t$, $v_2=\frac{V_s}2-V_1\sin\omega t$ : $\dot v_3+\frac{v_3}{\tau}=\frac{C_1-C_2}{C_1+C_2}V_1\omega\cos\omega t+\frac{V_s}{2\tau}$ avec $\tau=\frac{R(C_1+C_2)}2$.

## Q3

a) Condensateurs plans : $C_1=\frac{\varepsilon S}{d-x}$, $C_2=\frac{\varepsilon S}{d+x}$ → $\frac{C_1-C_2}{C_1+C_2}=\frac xd$.
b) D'après (4), $v_3-\frac{V_s}2=V_1\frac xd\sin\omega t$ → $x=\frac{d(v_3-V_s/2)}{V_1\sin\omega t}$ ; avec (2), $a=-\frac{2k}{m_4}x=-\frac{2kd}{m_4}\frac{v_3(t)-V_s/2}{V_1\sin\omega t}$.

---

# Partie II — Représentation mathématique de l'orientation

## II.1 — Angles de Cardan

### Q4

$R$ est la matrice de passage entre deux bases orthonormées directes : $R$ est orthogonale et $\det R=+1$ → $R\in SO_3(\mathbb R)$.

### Q5

a) $A^TA=I_3$ et $\det A=1$ (vérification) → $A$ est une matrice de rotation.
b) De la formule de R : $-\sin\theta=A_{31}=-\frac{\sqrt2}2$ ; $\cos\theta\sin\psi=A_{32}=\frac12$, $\cos\theta\cos\psi=A_{33}=\frac12$ → $\psi=\frac{3\pi}4$, $\cos\theta=\frac{\sqrt2}2$ → $\theta=\frac\pi4$ ; $\cos\varphi\cos\theta=A_{11}=0$ → $\varphi=\frac\pi2$ (unique dans $[-\frac\pi2,\frac\pi2]$). D'où $(\varphi,\theta,\psi)=(\frac\pi2,\frac\pi4,\frac{3\pi}4)$.

### Q6

a) $B^TB=I_3$, $\det B=1$ → rotation.
b) Avec $-\sin\theta=B_{31}=0$... ici $B_{31}=-1$ → $\theta=\frac\pi2$ ; il reste $\sin(\psi-\varphi)=1$ et $\cos(\psi-\varphi)=0$ : seul $\psi-\varphi=\frac\pi2$ est déterminé.
c) **Blocage de Cardan** : à $\theta=\pm\frac\pi2$, un degré de liberté est perdu ($\varphi$ et $\psi$ ne sont plus indépendants) → singularité pour le redressement de la caméra (perte d'unicité, mouvements incontrôlés possibles).

## II.2 — Quaternions

### Q7

H est l'ensemble des matrices de la forme $M(a,b,c,d)$ : stable par combinaison linéaire (les coefficients s'ajoutent) → sous-espace vectoriel de $E=M_4(\mathbb R)$.

### Q8

Si $\lambda_0I_4+\lambda_1E_1+\lambda_2E_2+\lambda_3E_3=0$, la matrice nulle impose $\lambda_i=0$ (les $E_i$ ont des 1 à des positions disjointes) → famille libre ; c'est une base de H, $\dim H=4$.

### Q9

a) $E_1I_4=E_1$ ; $E_1^2=-I_4$ ; $E_1E_2=E_3$ ; $E_1E_3=-E_2$.
b) La table de multiplication (complétée) ne fait intervenir que des éléments de H → H stable par produit.

### Q10

a) $Q^T=aI_4-bE_1-cE_2-dE_3\in H$ ; coordonnées $(a,-b,-c,-d)$.
b) $QQ^T=(aI_4+\vec v)(aI_4-\vec v)=a^2I_4-\vec v^2=(a^2+b^2+c^2+d^2)I_4=N(Q)I_4$ (les termes croisés s'annulent : $E_iE_j=-E_jE_i$).
c) $\det(QQ^T)=\det(Q)^2=N(Q)^4$ → $|\det Q|=N(Q)^2$ : $p=2$.
d) $Q$ inversible ssi $\det Q\ne0$ ssi $N(Q)\ne0$ (les quaternions non nuls ne sont pas tous inversibles : ceux avec $N(Q)=0$, c'est-à-dire $Q=0$... en fait $N(Q)=0\Rightarrow Q=0$ sur $\mathbb R$, donc tout quaternion non nul est inversible).

### Q11

a) $u_Q$ est linéaire (produits matriciels) et $u_Q(M)\in H$ (stabilité, Q9-Q10) → endomorphisme de H.
b) $u_Q(I_4)=QQ^T=N(Q)I_4=I_4$ (Q unitaire) et $u_Q(Q)=QQ^TQ=Q$ → $I_4$ et $Q$ vecteurs propres de valeur propre $1$.
c) Si $Q=aI_4+\vec v$ avec $\vec v=bE_1+cE_2+dE_3\ne0$ : $Q'=\vec v$ est vecteur propre de $u_Q$ pour la valeur 1 ($u_Q(\vec v)=Q\vec v Q^T=\vec v$ car $\vec v$ commute avec... résultat classique) ; $Q'\in\mathrm{Vect}(E_1,E_2,E_3)$.

### Q12

a) $N(Q)=\frac14(1+1+1+1)=1$ ✓. Première colonne de $A_Q$ : $u_Q(I_4)=I_4$ → $(1,0,0,0)^T$.
b) Matrice complète : $A_Q=\begin{pmatrix}1&0&0&0\\0&0&1&0\\0&0&0&-1\\0&-1&0&0\end{pmatrix}$ (les $*$ valent 0, 1, 0, −1, −1, 0 selon les positions).
c) $F=\mathrm{Vect}(E_1,E_2,E_3)$ est stable (les colonnes 2-4 n'ont que des zéros en première ligne) ; matrice de $f$ dans $(E_1,E_2,E_3)$ : $\begin{pmatrix}0&1&0\\0&0&-1\\-1&0&0\end{pmatrix}$.
d) L'axe de la rotation B est le vecteur propre de $f$ pour la valeur 1 : $f(v)=v$ donne $v\propto E_1+E_2-E_3$ (partie vectorielle de Q).

---

# Partie III — Optimisation du matériau du bras 1

### Q13

a) Moment fléchissant : $M_f(x)=-F(L-x)$.
b) Relation poutre : $EI\,v''(x)=M_f(x)$ ; conditions à l'encastrement : $v(0)=0$ et $v'(0)=0$.
c) $v(x)=-\frac{F}{EI}\left(\frac{Lx^2}{2}-\frac{x^3}{6}\right)$ ; $v(L)=-\frac{FL^3}{3EI}$.

### Q14

$K=\frac{F}{|v(L)|}=\frac{3EI}{L^3}$.

### Q15

a) $I=\frac{bh^3-(b-2e)(h-2e)^3}{12}$.
b) En développant et en ne gardant que les termes en $e$ (premier ordre) : $I\approx\frac{(3b+h)h^2e}{6}$.

### Q16

$I=\frac{KL^3}{3E}$ et $e=\frac{6I}{(3b+h)h^2}=\frac{2KL^3}{(3b+h)h^2E}$ ; alors $m=2\rho e(b+h)L=\frac{4K L^4(b+h)}{(3b+h)h^2}\times\frac{\rho}{E}$. D'où $\alpha=4$, $f(\rho,E)=\frac{\rho}{E}=\frac1{I_p}$, $g(b,h,L,K)=\frac{KL^4(b+h)}{(3b+h)h^2}$.

### Q17

En log-log : $\log E=\log\rho+\log I_p$ → les matériaux sont sur des droites de pente 1 ; le meilleur indice de performance est la **plus grande ordonnée à l'origine**. Sur la figure 11, ce sont les **carbures** (bore, silicium, tungstène) qui dominent ; compte tenu des contraintes (limite élastique > 140 MPa, résistance à l'eau et aux UV), on retient par exemple le **carbure de silicium** (ou, parmi les métaux, un alliage de magnésium).

---

## Bilan

- Partie I : $m_4\ddot x=-2k x-2\mu\dot x-m_4a$ → $\ddot x+\frac{2\mu}{m_4}\dot x+\frac{2k}{m_4}x=-a$ ; validité de $a\approx-\frac{2k}{m_4}x$ pour $f\ll\frac1{2\pi}\sqrt{2k/m_4}$ ; pont capacitif : $\frac{C_1-C_2}{C_1+C_2}=\frac xd$, $\tau=\frac{R(C_1+C_2)}2$, $a=-\frac{2kd}{m_4}\frac{v_3-V_s/2}{V_1\sin\omega t}$.
- Partie II : $R\in SO_3$ ; Cardan : $(\frac\pi2,\frac\pi4,\frac{3\pi}4)$, blocage à $\theta=\frac\pi2$ ; quaternions : $\dim H=4$, $E_1^2=-I_4$, $E_1E_2=E_3$, $E_1E_3=-E_2$, $Q^TQ^T=N(Q)I_4$, $|\det Q|=N(Q)^2$, $u_Q(M)=QMQ^T$, exemple $Q=\frac{I_4+E_1+E_2-E_3}2$ : $A_Q$ avec axe $E_1+E_2-E_3$.
- Partie III : $M_f=-F(L-x)$, $EI v''=M_f$, $v(L)=-\frac{FL^3}{3EI}$, $K=\frac{3EI}{L^3}$, $I\approx\frac{(3b+h)h^2e}{6}$, $m\approx2\rho e(b+h)L$, $m=4\frac{KL^4(b+h)}{(3b+h)h^2}\frac{\rho}{E}$ → maximiser $I_p=\frac E\rho$ ; diagramme log-log : droite de pente 1, plus grande ordonnée à l'origine → carbure de silicium/bore.
- Pièges : signe de $-a(t)$ dans (1) (Q1a) ; $\tau=\frac{R(C_1+C_2)}2$ et non $R(C_1+C_2)$ (Q2b) ; $C_1$ diminue quand $x$ augmente (Q3a) ; blocage de Cardan à $\theta=\pm\pi/2$ (Q6) ; $N(Q)=0\Rightarrow Q=0$ donc tout quaternion non nul est inversible (Q10d).
