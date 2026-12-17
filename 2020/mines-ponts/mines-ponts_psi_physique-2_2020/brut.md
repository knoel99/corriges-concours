# Mines-Ponts PSI — Physique 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 h, sans calculatrice. Les Q1 à Q17 étudient la formation d'une onde acoustique stationnaire, puis la force moyenne qui permet la lévitation d'une petite bille. Les Q18 à Q25 portent sur l'alimentation du transducteur : onduleur en pont, spectre de Fourier et filtrage inductif.

## Partie I — La lévitation grâce à une onde sonore

On oriente $z$ vers le haut. On note $g$ la norme de l'accélération de la pesanteur, $k=\omega/c$ le nombre d'onde et $\lambda=2\pi/k$ la longueur d'onde.

### Q1
#### Solution

L'approximation acoustique est une **linéarisation autour de l'état de repos**. Les rapports $|p_1|/P_0$, $|\mu_1|/\mu_0$ et $|v_1|/c$ sont petits devant 1. Le déplacement d'une particule fluide est petit devant l'échelle de variation spatiale du champ. On conserve les termes du premier ordre en perturbation, pas leurs produits. Le caractère isentropique de l'évolution est une hypothèse thermodynamique supplémentaire.

### Q2
#### Solution

La dérivée suivant la particule donne, en géométrie unidimensionnelle,

$$a_z=\partial_t v_1+v_1\partial_z v_1.$$

Le terme convectif est du deuxième ordre. Ainsi, **au premier ordre**,

$$\boxed{\vec a=\partial_t v_1\,\hat e_z}.$$

### Q3
#### Solution

Avec la masse $\mu_0\,\mathrm d\tau$ prescrite, les forces verticales par unité de volume sont $-\partial_z P$ pour la pression et $-\mu_0g$ pour le poids. On a donc

$$\mu_0\partial_t v_1=-P_0'(z)-\partial_zp_1-\mu_0g.$$

Au repos, **l'équilibre hydrostatique** donne $P_0'(z)=-\mu_0g$. Par soustraction,

$$\boxed{\mu_0\partial_t v_1=-\partial_zp_1}.$$

### Q4
#### Solution

Dans $\partial_t\mu+\partial_z(\mu v)=0$, on néglige le produit $\mu_1v_1$. D'où la **conservation de la masse linéarisée** :

$$\boxed{\partial_t\mu_1+\mu_0\partial_z v_1=0}.$$

La définition $\chi_S=\mu^{-1}(\partial\mu/\partial P)_S$ donne, pour les perturbations acoustiques autour de l'état local de repos,

$$\boxed{\mu_1=\mu_0\chi_S p_1}.$$

### Q5
#### Solution

La Q4 donne $\partial_t p_1=-\chi_S^{-1}\partial_z v_1$. En dérivant la relation de Q3 par rapport au temps, il vient

$$\mu_0\partial_t^2 v_1=\chi_S^{-1}\partial_z^2 v_1.$$

C'est **l'équation de d'Alembert unidimensionnelle** :

$$\boxed{\partial_z^2 v_1-\frac{1}{c^2}\partial_t^2 v_1=0}$$

avec

$$\boxed{c=\frac{1}{\sqrt{\mu_0\chi_S}}}.$$

### Q6
#### Solution

La diffusivité thermique est $D=\kappa/(\mu_0c_p)$. La durée de diffusion sur une longueur d'onde est de l'ordre de $\lambda^2/D$. Pour négliger les échanges thermiques pendant une période, il faut $\lambda^2/D\gg 1/f$. Avec $\lambda=c/f$, cela impose $f\ll f_{\max}$, où, en ordre de grandeur,

$$\boxed{f_{\max}\sim\frac{\mu_0c_pc^2}{\kappa}}.$$

On obtient $D=2{,}5\times10^{-5}\ \mathrm{m^2\,s^{-1}}$ et $f_{\max}\sim4{,}6\times10^9\ \mathrm{Hz}$. **À $20\ \mathrm{kHz}$, l'hypothèse d'adiabaticité est largement satisfaite.**

### Q7
#### Solution

L'intégration de $\dot z_m=U_m\sin(\omega t)$, avec une position moyenne $h$, donne

$$z_m(t)=h-\frac{U_m}{\omega}\cos(\omega t).$$

L'amplitude est donc

$$\boxed{Z_m=\frac{U_m}{2\pi f}\simeq8{,}0\times10^{-7}\ \mathrm m}.$$

### Q8
#### Solution

L'imperméabilité de la membrane impose l'égalité des vitesses normales du fluide et de la membrane en $z=z_m(t)$. En développant la vitesse autour de $h$, la correction $(z_m-h)\partial_zv_1(h,t)$ est d'ordre deux. De fait, $kZ_m=U_m/c\simeq2{,}9\times10^{-4}$. Au premier ordre,

$$\boxed{v_1(h,t)\simeq u_m(t)}.$$

### Q9
#### Solution

En régime harmonique, la dépendance spatiale est une combinaison de $\cos(kz)$ et de $\sin(kz)$. La paroi fixe impose $v_1(0,t)=0$, ce qui ne laisse que le sinus spatial. La condition en $h$ fixe le coefficient et la phase temporelle :

$$\boxed{v_1(z,t)=A\sin(kz)\sin(\omega t)},\qquad A=\frac{U_m}{\sin(kh)}.$$

Cette solution vaut pour $\sin(kh)\ne0$. L'amplitude de vitesse à un ventre est

$$\boxed{V_1=\frac{U_m}{|\sin(\omega h/c)|}}.$$

C'est le maximum dans la cavité si elle contient un ventre. Si $h<\lambda/4$, le maximum sur le seul segment $[0,h]$ est $U_m$.

### Q10
#### Solution

Les ventres de vitesse correspondent à $|\sin(kz)|=1$, soit

$$\boxed{z_n=(2n+1)\frac{\lambda}{4}}$$

pour les entiers $n\ge0$ tels que $z_n\le h$. L'onde est **stationnaire** : le réflecteur est un nœud de vitesse, le premier ventre en est distant de $\lambda/4$, et deux ventres successifs sont distants de $\lambda/2$.

À $h$ fixé, l'expression de $V_1$ diverge lorsque $\sin(kh)$ s'annule, soit aux pulsations de résonance

$$\boxed{\omega_n=\frac{n\pi c}{h}},\qquad n=1,2,\ldots$$

Il n'existe pas de réponse harmonique forcée d'amplitude finie à la résonance exacte dans ce modèle. Les pertes visqueuses et thermiques, les fuites latérales, la réflexion imparfaite et les effets non linéaires limitent l'amplitude réelle.

### Q11
#### Solution

En intégrant $\partial_zp_1=-\mu_0\partial_t v_1$ et en utilisant Q4 pour fixer la partie uniforme, on obtient la surpression de moyenne nulle :

$$\boxed{p_1(z,t)=\mu_0 c A\cos(kz)\cos(\omega t)}.$$

Notons $\mathcal V=4\pi a^3/3$ le volume de la bille. Pour $a\ll\lambda$, la résultante des forces de pression est $-\mathcal V\,\partial_z P\,\hat e_z$, le gradient étant évalué au centre. Ainsi,

$$\boxed{\vec F\simeq\mu_0\mathcal V\big[g+\omega A\sin(kz)\cos(\omega t)\big]\hat e_z}.$$

La partie acoustique a une moyenne nulle ; pour la pression **totale**,

$$\boxed{\langle\vec F\rangle=\mu_0g\mathcal V\,\hat e_z}.$$

Il ne reste que la poussée d'Archimède, qui existait sans onde. **Le modèle linéaire n'explique pas la lévitation acoustique.**

### Q12
#### Solution

Le nombre de Mach au ventre est $V_1/c\simeq0{,}15$. De même, d'après Q4 et Q11, le maximum de $|\mu_1|/\mu_0$ vaut $V_1/c$. Ces rapports ne sont plus très petits devant 1. La surpression de crête atteint $\mu_0cV_1\simeq2{,}0\times10^4\ \mathrm{Pa}$. **Il faut tenir compte des corrections non linéaires**, en particulier pour une force dont la contribution acoustique du premier ordre est nulle en moyenne.

### Q13
#### Solution

Le produit $\mu_0^\ell V_1^q$ doit avoir la dimension d'une pression. Les dimensions de masse et de temps imposent respectivement **$\ell=1$ et $q=2$**, ce qui donne bien la dimension $M L^{-1}T^{-2}$.

Le terme en $\cos(2\omega t)$ disparaît à la moyenne :

$$\langle p_2\rangle=\frac{\mu_0 V_1^2}{4}\cos(2kz).$$

Posons $B=\mu_0 kV_1^2/2$, force par unité de volume. En prenant l'opposé du gradient de la pression moyenne, il vient

$$\boxed{\langle F_z\rangle(z)=\mathcal V\big[\mu_0g+B\sin(2kz)\big]}.$$

La **force de radiation** seule est $\mathcal V B\sin(2kz)\,\hat e_z$ ; le terme constant est la poussée hydrostatique.

### Q14
#### Solution

L'équilibre avec le poids de la bille impose

$$\sin(2kz_e)=\eta,\qquad \eta=\frac{(\mu_b-\mu_0)g}{B}.$$

Sur une période spatiale de la force, il existe des intersections si $|\eta|\le1$. Pour une bille plus dense que l'air, la masse volumique limite est donc

$$\boxed{\mu_{b,\max}=\mu_0+\frac{\mu_0\omega V_1^2}{2cg}}.$$

Si l'on néglige la poussée d'Archimède devant le poids, seul le second terme subsiste. Le diagramme de variation ci-dessous représente la force moyenne après retrait de sa valeur hydrostatique et normalisation :

| $z$ | $0$ | | $\lambda/8$ | | $\lambda/4$ | | $3\lambda/8$ | | $\lambda/2$ |
|---|---|---|---|---|---|---|---|---|---|
| $(\langle F_z\rangle/\mathcal V-\mu_0g)/B$ | $0$ | ↗ | $1$ | ↘ | $0$ | ↘ | $-1$ | ↗ | $0$ |

La droite horizontale d'ordonnée $\eta$ coupe la courbe, pour $0<\eta<1$, une fois en montée et une fois en descente. **L'équilibre est stable sur la branche descendante** : un déplacement vers le haut y rend la résultante totale négative. Il est instable sur la branche montante. À la limite $\eta=1$, le contact est tangent et il n'y a plus de rappel linéaire ni de stabilité des deux côtés.

### Q15
#### Solution

Avec $\lambda=c/f=1{,}7\times10^{-2}\ \mathrm m$ et en prenant $g=9{,}81\ \mathrm{m\,s^{-2}}$, la formule de Q14 donne

$$\boxed{\mu_{b,\max}\simeq5{,}7\times10^4\ \mathrm{kg\,m^{-3}}}.$$

À rayon fixé, la masse limite est

$$\boxed{m_{b,\max}(a)=\frac{4\pi}{3}a^3\mu_{b,\max}}.$$

Le sujet ne fixe pas le rayon maximal compatible avec $a\ll\lambda$. **À titre d'estimation**, en prenant un rayon de l'ordre de $\lambda/10$, soit $1{,}7\ \mathrm{mm}$, on trouve $m_{b,\max}\sim1{,}2\ \mathrm g$. La densité limite est très élevée, même par rapport à celle des métaux usuels ; la taille imposée aux objets limite toutefois leur masse. L'estimation de masse dépend du cube du rayon choisi.

### Q16
#### Solution

Pour des objets identiques occupant des niveaux stables consécutifs, l'équation d'équilibre et le signe de la pente se reproduisent avec le pas

$$\boxed{d=\frac{\pi}{k}=\frac{\lambda}{2}\simeq8{,}5\ \mathrm{mm}}.$$

Il y a **un niveau stable par demi-longueur d'onde**. Si $z_s$ est le premier, le nombre de niveaux accessibles est $1+\lfloor(h-z_s)/d\rfloor$ pour $h\ge z_s$, et zéro sinon, hors contact avec la membrane.

Ici $|\sin(kh)|=U_m/V_1=2{,}0\times10^{-3}$ : $h$ est très proche d'un multiple $nd$ de $d$. Le premier niveau stable est compris entre $d/4$ et $d/2$ pour une bille plus dense que l'air ; la très faible désadaptation de $h$ ne change donc pas le décompte par rapport à $h=nd$. À raison d'un objet par niveau,

$$\boxed{N_{\max}=\left\lfloor\frac{2h}{\lambda}+\frac12\right\rfloor\simeq\frac{2h}{\lambda}\quad\text{pour ce réglage}}.$$

### Q17
#### Solution

Au voisinage d'une position stable, posons $z=z_s+\xi$. La force constante compense le poids ; à l'ordre un en $\xi$,

$$\mu_b\mathcal V\ddot\xi=2kB\mathcal V\cos(2kz_s)\,\xi.$$

Comme $\cos(2kz_s)<0$, le mouvement est harmonique dans le modèle sans amortissement :

$$\boxed{\widetilde\omega^2=-\frac{\mu_0}{\mu_b}k^2V_1^2\cos(2kz_s)}.$$

En éliminant $z_s$ par Q14, on obtient aussi

$$\boxed{\widetilde\omega=kV_1\sqrt{\frac{\mu_0}{\mu_b}}\,(1-\eta^2)^{1/4}}.$$

## Partie II — Alimentation du transducteur

### Q18
#### Solution

Le montage est un **onduleur de tension monophasé en pont complet** : il transforme une alimentation continue en tension alternative. Deux applications sont les variateurs de vitesse des moteurs à courant alternatif et les alimentations sans interruption à batterie.

### Q19
#### Solution

On repère les bras 1 à gauche et 2 à droite, les interrupteurs primés en bas, et on prend $u=V_{\rm gauche}-V_{\rm droite}$ entre les points milieux, le rail supérieur étant à $+E$ par rapport au rail inférieur. Voici les deux commandes sans commutation supplémentaire à l'intérieur des paliers. Chaque quadruplet est dans l'ordre **$(K_1,K_2,K'_1,K'_2)$**, avec $1$ pour fermé.

| Intervalle modulo $T$ | $u$ | Séquence A | Séquence B |
|---|---:|---|---|
| $[-t_0,t_0[$ | $0$ | $(1,1,0,0)$ | $(0,0,1,1)$ |
| $[t_0,T/2-t_0[$ | $+E$ | $(1,0,0,1)$ | $(1,0,0,1)$ |
| $[T/2-t_0,T/2+t_0[$ | $0$ | $(0,0,1,1)$ | $(1,1,0,0)$ |
| $[T/2+t_0,T-t_0[$ | $-E$ | $(0,1,1,0)$ | $(0,1,1,0)$ |

En inversant la référence de tension entre les points milieux, on échange les deux diagonales actives. **Dans chaque bras, les interrupteurs sont complémentaires** : les fermer ensemble court-circuiterait la source. Puisque chacun est fermé $T/2$, leurs temps de fermeture, disjoints, couvrent la période. On assure ainsi également un chemin au courant d'une charge inductive.

### Q20
#### Solution

Avec l'origine choisie au centre d'un palier nul, $u(-t)=-u(t)$ : **la moyenne et les coefficients de cosinus sont nuls**. En outre, $u(t+T/2)=-u(t)$. Or un harmonique de rang pair se reproduit à l'identique après $T/2$ : ses deux demi-périodes apportent des contributions opposées au calcul du coefficient. **Tous les rangs pairs sont absents.**

### Q21
#### Solution

On peut supprimer le premier harmonique parasite, de rang 3, tout en conservant un fondamental important. Il suffit de choisir $3\alpha=\pi/2$, soit

$$\boxed{t_0=T/12}.$$

Pour ce choix, les coefficients signés sont

$$\begin{aligned}
b_1&=\frac{2\sqrt3 E}{\pi},\\
b_5&=-\frac{b_1}{5},\\
b_7&=-\frac{b_1}{7}.
\end{aligned}$$

Les premières amplitudes parasites restantes valent **20 % et 14 %** de l'amplitude du fondamental : la suppression du rang 3 ne suffit pas à rendre la tension sinusoïdale.

### Q22
#### Solution

La durée totale où $u^2=E^2$ est $T-4t_0$ ; ailleurs $u^2=0$. Pour $0\le t_0<T/4$,

$$\boxed{U=E\sqrt{1-\frac{4t_0}{T}}}.$$

Le fondamental est sinusoïdal, d'où

$$\boxed{U_f=\frac{2\sqrt2 E}{\pi}\cos\!\left(\frac{2\pi t_0}{T}\right)}.$$

Pour $t_0=T/12$, $U^2=2E^2/3$ et $U_f^2=6E^2/\pi^2$. Ainsi,

$$\boxed{\tau=\sqrt{\frac{\pi^2}{9}-1}\simeq0{,}31}.$$

Pour le créneau sans palier nul, $U=E$ et $U_f=2\sqrt2 E/\pi$, donc

$$\boxed{\tau_0=\sqrt{\frac{\pi^2}{8}-1}\simeq0{,}48}.$$

La distorsion passe de **48 % à 31 %**.

### Q23
#### Solution

Dans le circuit série, $u=ri+L\,\mathrm di/\mathrm dt$ et $u_r=ri$. Pour une pulsation d'essai $\Omega$, le diviseur de tension donne

$$\underline H(j\Omega)=\frac{r}{r+jL\Omega}.$$

Il s'agit d'un **passe-bas du premier ordre**, de gain statique 1, dont le gain en module vaut $1/\sqrt2$ à la pulsation

$$\boxed{\omega_c=\frac rL}.$$

### Q24
#### Solution

Par superposition, chaque composante de rang $n=2p+1$ subit le gain et le déphasage du filtre à la pulsation $n\omega$. En régime périodique établi,

$$\boxed{u_r(t)=\sum_{p=0}^{\infty}\frac{b_n}{\sqrt{1+(n\omega/\omega_c)^2}}\,\sin\!\left(n\omega t-\arctan\frac{n\omega}{\omega_c}\right),\quad n=2p+1}.$$

### Q25
#### Solution

Notons $A_n$ l'amplitude positive du rang $n$ en sortie. Pour $\omega_c=\omega$ et $t_0=T/12$,

$$\begin{aligned}
A_1&=\frac{\sqrt6 E}{\pi},\\
\frac{A_5}{A_1}&=\frac{\sqrt2}{5\sqrt{26}}=\frac{1}{5\sqrt{13}},\\
\frac{A_7}{A_1}&=\frac{\sqrt2}{7\sqrt{50}}=\frac{1}{35}.
\end{aligned}$$

Les rangs 5 et 7 ne représentent plus que **5,5 % et 2,9 %** du fondamental. En ne conservant que celui-ci,

$$\boxed{u_r(t)\simeq\frac{\sqrt6 E}{\pi}\sin\!\left(\omega t-\frac{\pi}{4}\right)}.$$

Chronogramme sur une période, en abscisse commune ; les repères de la sinusoïde sont ceux de l'approximation :

| $t/T$ | $1/12$ à $5/12$ | $5/12$ à $7/12$ | $7/12$ à $11/12$ | $11/12$ à $13/12$ |
|---|---|---|---|---|
| $u$ | $+E$ | $0$ | $-E$ | $0$ |
| $u_r$ approché | Zéro montant à $1/8$, maximum à $3/8$ | Positif, décroissant | Zéro descendant à $5/8$, minimum à $7/8$ | Négatif, croissant |

La sortie réelle est continue ; sur chaque palier, elle tend exponentiellement vers la valeur de $u$.

## Bilan

L'onde stationnaire fixe les sites de piégeage, mais seule la pression du deuxième ordre fournit une force acoustique moyenne. Sa valeur détermine l'équilibre, sa pente la stabilité et la pulsation des petites oscillations. Dans l'alimentation, la commande du pont supprime le rang 3 ; l'inductance atténue ensuite les rangs supérieurs au prix d'une atténuation et d'un déphasage connus du fondamental.
