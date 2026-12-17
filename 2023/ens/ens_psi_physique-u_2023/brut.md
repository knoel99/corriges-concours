# ENS PSI — Physique U 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9ebdfc967cdc1160af846ebfd1672b6eb6023fb2#diff-258bc87d4dcc628629ba7e21fdfafd44eb165cee74629afa031b6bea1b2babd6) |

## Présentation du sujet

Le sujet **Boîte à photons et boîte à électrons** comporte 71 questions en six heures, sans calculatrice. La première partie utilise des nanotubes de carbone pour étudier la quantification de la charge (Q1 à Q17) puis les interférences électroniques (Q18 à Q37). Les équations de Maxwell conduisent ensuite au modèle d'une ligne coaxiale (Q38 à Q52), puis à celui d'un résonateur micro-onde (Q53 à Q64). La phase de l'onde transmise sert enfin à mesurer une variation d'occupation électronique (Q65 à Q71).

On note $e$ la charge élémentaire positive et $-e$ la charge de l'électron. Les résultats numériques sont arrondis à un chiffre significatif, sauf en Q14 où deux chiffres sont demandés. Les lectures graphiques intermédiaires sont conservées pour les calculs.

## Partie 1 — Boîte à électrons

## 1.1 Îlot capacitif

### Q1
#### Solution
Pour chaque indice $i$ parmi $1,2,g$, l'armature côté source porte $q_i=C_i(V_i-V)$. À tension imposée, le travail de la source vaut $V_iq_i$ à une constante de référence près. On obtient

$$E_{\mathrm{el}}=\sum_i\left[\frac{C_i}{2}(V_i-V)^2-V_iC_i(V_i-V)\right].$$

Les termes croisés s'annulent. La capacité totale de l'îlot est le coefficient de $V^2/2$.

$$\boxed{C=C_1+C_2+C_g}$$

$$\boxed{E_{\mathrm{el}}=\frac{CV^2}{2}-\frac12\sum_i C_iV_i^2}$$

### Q2
#### Solution
L'îlot porte les charges opposées aux $q_i$. Par conséquent,

$$Q=CV-\sum_i C_iV_i.$$

Avec $Q=-Ne$, on trouve

$$V=\frac{\sum_i C_iV_i-Ne}{C}.$$

En reportant dans l'énergie de Q1, on retrouve (1.1) avec

$$\boxed{U=\frac{e^2}{2C}}$$

$$\boxed{E_{\mathrm{el}}(N)=U\left(N-\frac{\sum_i C_iV_i}{e}\right)^2-\frac12\sum_i C_iV_i^2.}$$

### Q3
#### Solution
À tensions données, le dernier terme de (1.1) a la même valeur pour tous les entiers $N$. Il disparaît dans chaque différence d'énergie entre états de charge. On retient donc, en posant $n_g=\sum_i C_iV_i/e$,

$$\boxed{F_N=U(N-n_g)^2.}$$

### Q4
#### Solution
Les deux contacts étant à la masse, $n_g=C_gV_g/e$. À l'équilibre à température nulle, l'état sélectionné minimise $F_N$. Les paraboles de même courbure, centrées en $V_g=Ne/C_g$, se croisent à mi-distance de deux centres voisins. **L'occupation est l'entier le plus proche de $n_g$.** Pour $p=e/C_g$, l'escalier est le suivant.

```text
occupation
 N+1 │                        ┌──────────
   N │           ┌────────────┘
 N−1 │───────────┘
     └───────────┬────────────┬──────────→ Vg
             (N−½)p        (N+½)p
```

Aux seuils, les deux occupations voisines sont dégénérées. Entre eux, la largeur du palier vaut $p$.

### Q5
#### Solution
Seuls les contacts 1 et 2 échangent des électrons avec l'îlot. Quand un contact cède un électron, sa charge augmente de $e$, donc son énergie varie de $+eV_i$. L'échange inverse donne le signe opposé.

- **Du contact 1 vers l'îlot**, l'occupation passe à $N+1$ et la variation d'énergie des électrodes vaut $+eV_1$.
- **Du contact 2 vers l'îlot**, l'occupation passe à $N+1$ et la variation vaut $+eV_2$.
- **De l'îlot vers le contact 1**, l'occupation passe à $N-1$ et la variation vaut $-eV_1$.
- **De l'îlot vers le contact 2**, l'occupation passe à $N-1$ et la variation vaut $-eV_2$.

### Q6
#### Solution
On note $+$ l'entrée sur l'îlot et $-$ la sortie. Les variations de $F_N$ sont respectivement $U[1+2(N-n_g)]$ et $U[1-2(N-n_g)]$. Avec les contributions de Q5, les quatre bilans sont

$$\boxed{\Delta E_{1,+}=U[1+2(N-n_g)]+eV_1}$$

$$\boxed{\Delta E_{2,+}=U[1+2(N-n_g)]+eV_2}$$

$$\boxed{\Delta E_{1,-}=U[1-2(N-n_g)]-eV_1}$$

$$\boxed{\Delta E_{2,-}=U[1-2(N-n_g)]-eV_2.}$$

### Q7
#### Solution
La masse impose **$V_2=0$**. Posons $\alpha_i=C_i/C$, $x=eV_1$ et $y=eV_g$. Alors

$$2Un_g=\alpha_1 x+\alpha_g y.$$

À température nulle, le blocage strict exige quatre coûts positifs. Pour le contact 2, les coûts sont $U$ plus ou moins $2UN-\alpha_g y-\alpha_1x$. Pour le contact 1, il faut remplacer $-\alpha_1x$ dans cette combinaison par $(1-\alpha_1)x$. On obtient, pour le contact 2,

$$\boxed{x>\frac{(2N-1)U-\alpha_g y}{\alpha_1}}$$

$$\boxed{x<\frac{(2N+1)U-\alpha_g y}{\alpha_1}}$$

et pour le contact 1,

$$\boxed{x>\frac{\alpha_g y-(2N+1)U}{1-\alpha_1}}$$

$$\boxed{x<\frac{\alpha_g y-(2N-1)U}{1-\alpha_1}.}$$

Les égalités délimitent les seuils de transfert.

### Q8
#### Solution
À polarisation nulle, les valeurs extrêmes de $\alpha_g y$ sont $(2N-1)U$ et $(2N+1)U$.

Au sommet supérieur, $\alpha_g y+\alpha_1x$ atteint la borne haute tandis que $\alpha_g y-(1-\alpha_1)x$ atteint la borne basse. Leur différence vaut $x$. Le sommet inférieur s'en déduit par symétrie centrale. Ainsi la demi-hauteur $H$ et la largeur $W$ en volts sont

$$\boxed{H=\frac{2U}{e}}$$

$$\boxed{W=\frac{2U}{e\alpha_g}}$$

avec $W=e/C_g$.

### Q9
#### Solution
Pour une occupation $m$, le bord gauche sur l'axe est en $a_m=(m-1/2)W$. Les pentes sont $-\alpha_g/\alpha_1$ et $\alpha_g/(1-\alpha_1)$. Le tracé ci-dessous illustre le cas $\alpha_1=1/2$.

```text
 V1
  ↑
 H│      ◆           ◆           ◆
  │    /   \       /   \       /   \
  │  /       \   /       \   /       \
 0├◆    N−1    ◆     N     ◆    N+1    ◆──→ Vg
  │  \       /   \       /   \       /
  │    \   /       \   /       \   /
−H│      ◆           ◆           ◆
```

**Tracé général.** Pour chaque occupation représentée, relier dans l'ordre les points suivants de coordonnées $(V_g,V_1)$ et refermer le contour.

- La pointe gauche est en $(a_m,0)$.
- Le sommet supérieur est en $(a_m+(1-\alpha_1)W,H)$.
- La pointe droite est en $(a_m+W,0)$.
- Le sommet inférieur est en $(a_m+\alpha_1 W,-H)$.

### Q10
#### Solution
L'état de plus basse énergie à $N$ électrons occupe les $N$ premiers états. À la constante de Q3 près,

$$\boxed{E_N=U(N-n_g)^2+\epsilon_1+\cdots+\epsilon_N.}$$

Pour chacun des deux contacts $i$, on obtient

$$\boxed{\Delta E_{i,+}=U[1+2(N-n_g)]+eV_i+\epsilon_{N+1}}$$

$$\boxed{\Delta E_{i,-}=U[1-2(N-n_g)]-eV_i-\epsilon_N.}$$

### Q11
#### Solution
D'après Q10, les deux combinaisons $\alpha_g y+\alpha_1x$ et $\alpha_g y-(1-\alpha_1)x$ doivent rester dans le même intervalle. Ses bornes sont $(2N-1)U+\epsilon_N$ et $(2N+1)U+\epsilon_{N+1}$. Sa longueur est

$$D_N=2U+\epsilon_{N+1}-\epsilon_N.$$

Les pentes sont inchangées. La demi-hauteur vaut $D_N/e$ et la largeur $D_N/(e\alpha_g)$. Comme $\epsilon_{2k+1}=\epsilon_{2k}$, **les petits diamants sont pairs** avec l'indexation du sujet. Les impairs ont pour énergie d'addition $2U+\delta\epsilon$.

```text
 eV1
  ↑
  │                ◆                         ◆   2U + δε
  │              /   \                     /   \   ↕ δε
  │     ◆      /       \        ◆        /       \ 2U
  │   /   \  /           \    /   \    /           \
 0├─◆  2k  ◆    2k+1      ◆ 2k+2   ◆     2k+3       ◆─→ eαg Vg
  │   \   /  \           /    \   /    \           /
  │     ◆      \       /        ◆        \       /
  │              \   /                     \   /
  │                ◆                         ◆
```

Le dessin est schématique pour $\alpha_1=1/2$. Pour toute autre valeur, on applique la construction de Q9 avec les nouvelles dimensions et le nouveau bord gauche.

### Q12
#### Solution
Dans le modèle des transferts à un électron à température nulle, chaque premier transfert coûte de l'énergie à l'intérieur du diamant. Le courant stationnaire est donc bloqué.

$$\boxed{I=0}$$

### Q13
#### Solution
Dans le modèle de paliers proposé, $I$ est constant dans chaque cellule. En balayant $V_1$ à $V_g$ fixé, on ne relève des sauts qu'aux seuils. **La conductance différentielle est nulle sur les plateaux et présente des pics le long des frontières.** La température et la résolution expérimentale élargissent ces lignes.

### Q14
#### Solution
Sur la figure 1.2, à polarisation nulle, les cinq croisements successifs se lisent vers 1,286 V, 1,3025 V, 1,313 V, 1,324 V et 1,3345 V de grille.

On lit un grand intervalle de largeur $w_G\simeq16{,}5\,\mathrm{mV}$ puis trois petits de largeur moyenne $w\simeq10{,}7\,\mathrm{mV}$. Le grand intervalle indique un saut $\delta\epsilon$, suivi de quatre niveaux dont les énergies sont compatibles avec une **dégénérescence d'ordre quatre**. La figure permet d'identifier un groupe, sans établir la répétition indéfinie du motif.

On suit les deux familles de traits de $-2$ à $+2\,\mathrm{mV}$ en ordonnée. Leurs décalages horizontaux respectifs sont d'environ $+9{,}5$ et $-2{,}5\,\mathrm{mV}$. On en tire les pentes $s_+\simeq0{,}42$ et $s_-\simeq-1{,}6$. Par Q9 et Q11,

$$C_g=\frac{e}{w}$$

$$C_1=\frac{C_g}{|s_-|}$$

$$C_2=C_g\left(\frac{1}{s_+}-1\right).$$

On utilise ensuite $U=e^2/(2C)$ et le rapport des largeurs,

$$\delta\epsilon=2U\left(\frac{w_G}{w}-1\right).$$

Avec $e\simeq1{,}602\times10^{-19}\,\mathrm C$, on obtient les estimations suivantes à deux chiffres significatifs.

$$\boxed{C_g\simeq15\,\mathrm{aF}}$$

$$\boxed{C_1\simeq9{,}4\,\mathrm{aF}}$$

$$\boxed{C_2\simeq21\,\mathrm{aF}}$$

$$\boxed{U\simeq1{,}8\,\mathrm{meV}}$$

$$\boxed{\delta\epsilon\simeq1{,}9\,\mathrm{meV}}$$

Le second chiffre reste incertain en raison de l'épaisseur des crêtes, surtout pour la pente négative. La demi-hauteur des petits diamants, environ $3{,}6\,\mathrm{mV}$, dépasse déjà la fenêtre de la figure.

### Q15
#### Solution
Le rayon du nanotube et l'épaisseur d'oxyde sont de quelques nanomètres. La largeur de la grille vaut environ $100\,\mathrm{nm}$ et les longueurs du tube et de la grille sont micrométriques. Hors des extrémités, les lignes de champ rencontrent essentiellement la portion de grille proche du tube. On peut **calculer une capacité par unité de longueur avec un cylindre et un plan infinis**, puis la multiplier par la longueur de recouvrement, prise égale à la largeur $l$ de la grille pour un tube qui la traverse.

### Q16
#### Solution
Dans le diélectrique homogène de permittivité $\varepsilon$, l'équation de Poisson donne $\Delta V=0$ à l'extérieur des conducteurs. À l'équilibre, les cylindres sont équipotentiels. On impose leurs charges par unité de longueur, opposées dans le problème à deux cylindres, et on prend le potentiel nul à l'infini transverse.

Pour montrer l'unicité, considérons la différence $u$ de deux potentiels qui ont les mêmes conditions aux limites et les mêmes charges sur les cylindres. On a $\Delta u=0$. Sur chaque cylindre, $u$ est constante et le flux de $\nabla u$ est nul d'après Gauss, puisque les charges sont les mêmes. Sur un éventuel plan à la masse, $u=0$.

Pour $\eta>0$, posons $g(s)=[\max(s-\eta,0)]^2$. On applique le théorème de la divergence à $g(u)\nabla u$ sur une section tronquée $\Omega$ assez grande pour que $|u|<\eta$ sur son bord lointain. Comme $\Delta u=0$,

$$\int_\Omega g'(u)|\nabla u|^2\,\mathrm dS=\oint_{\partial\Omega}g(u)\,\partial_n u\,\mathrm dl.$$

Le membre de droite est nul. En effet, $g(u)$ s'annule sur le bord lointain et sur le plan, et il est constant sur chaque cylindre, où le flux est nul.

Comme $g'(u)>0$ là où $u>\eta$, le gradient s'y annule. En appliquant le même raisonnement à $-u$ et en prenant $\eta$ arbitrairement petit, on obtient $\nabla u=0$ partout, par continuité. La condition à l'infini fixe $u=0$.

Pour les deux cylindres, réfléchir le potentiel par rapport au plan médian puis changer son signe préserve les charges et les autres conditions. L'unicité impose donc un potentiel antisymétrique et **nul sur le plan médian**. Sa restriction au demi-espace contenant le cylindre réel satisfait alors toutes les conditions du problème cylindre-plan. L'unicité dans ce demi-espace établit l'égalité demandée.

### Q17
#### Solution
Pour une même charge sur le fil réel, les potentiels des deux fils sont opposés. La tension fil-plan est la moitié de la tension entre les deux fils, d'où, en notant $a$ la distance de l'axe au plan,

$$\boxed{C_{\mathrm{fil-plan}}=2C_{2\,\mathrm{fils}}(2a).}$$

Avec la formule (1.2) telle qu'imprimée,

$$C_g^{(1.2)}=\frac{2\varepsilon_0\varepsilon_r l}{\operatorname{arccosh}(a/r)}.$$

La valeur de $\operatorname{arccosh}(2)$ fournie par le sujet invite à prendre $a\simeq h$. Si $h$ est l'épaisseur séparant le plan de la surface du tube, la distance axe-plan vaut $a=h+r$ et le rapport $a/r$ est voisin de 3. Les deux lectures donnent le même ordre de grandeur.

Pour $l\simeq100\,\mathrm{nm}$ et $\varepsilon_r\simeq9$, on en déduit

$$\boxed{C_g^{(1.2)}\simeq 1\times10^{-17}\,\mathrm F.}$$

L'ordre de grandeur concorde avec Q14. La formule imprimée omet un facteur $\pi$ dans le modèle homogène. Pour le vérifier, plaçons deux fils fictifs de charges linéiques $\pm\lambda$ aux cotes $\pm d$, avec $d=\sqrt{a^2-r^2}$.

À distance $s$ d'un fil positif, le théorème de Gauss donne un champ radial $\lambda/(2\pi\varepsilon_0\varepsilon_r s)$. En intégrant et en superposant les deux potentiels, on obtient, pour des distances $s_\pm$ aux deux fils,

$$V=\frac{\lambda}{2\pi\varepsilon_0\varepsilon_r}\ln\frac{s_-}{s_+}.$$

Sur le cercle de centre à la cote $a$ et de rayon $r$, on a $s_-/s_+=(a+d)/r$. Le logarithme vaut donc $\operatorname{arccosh}(a/r)$.

La capacité $\lambda l/V$ du modèle homogène vaut alors $\pi$ fois la valeur issue de (1.2), soit environ **$4\times10^{-17}\,\mathrm F$** si $a/r\simeq2$ et **$3\times10^{-17}\,\mathrm F$** si $a/r\simeq3$.

## 1.2 Régime cohérent

### Q18
#### Solution
Les fonctions $\psi_1$ et $\psi_2$ décrivent les côtés gauche et droit. Chacune contient une onde entrante et une onde sortante. Pour $\psi=Ae^{-ikx}+Be^{ikx}$, les termes croisés de $\psi^*\partial_x\psi$ sont réels. On a donc

$$\operatorname{Im}(\psi^*\partial_x\psi)=k(|B|^2-|A|^2).$$

Les composantes suivant $x$ du courant de charge de (1.6), avec les exponentielles imprimées en (1.4), sont

$$\boxed{J_1=\frac{e\hbar k}{m_e}(|A_1|^2-|B_1|^2)}$$

$$\boxed{J_2=\frac{e\hbar k}{m_e}(|B_2|^2-|A_2|^2).}$$

Le facteur temporel $e^{-iEt/\hbar}$ résulte de (1.3) pour un état stationnaire d'énergie $E$. Avec cette convention, les flèches de la figure 1.3 correspondent à $k<0$ dans (1.4). On notera $\kappa=-k>0$ le nombre d'onde d'une particule allant vers la droite.

### Q19
#### Solution
La conservation locale de la charge impose

$$\boxed{\partial_t\rho+\nabla\cdot\mathbf J=0.}$$

En régime stationnaire unidimensionnel, $\partial_x J=0$. Il n'y a pas d'accumulation au diffuseur, donc

$$\boxed{J_1=J_2.}$$

### Q20
#### Solution
À nombre d'onde non nul identique dans les deux contacts, Q18 et Q19 donnent

$$|A_1|^2+|A_2|^2=|B_1|^2+|B_2|^2.$$

En écrivant $\psi_s=S\psi_e$, on en déduit pour tout vecteur $a$ d'entrée

$$a^\dagger(S^\dagger S-I_2)a=0.$$

La matrice entre parenthèses est hermitienne. En prenant les deux vecteurs de base, on annule ses éléments diagonaux. Leur somme puis la combinaison de coefficients $1$ et $i$ annulent respectivement la partie réelle et la partie imaginaire de l'élément hors diagonale. Ainsi

$$\boxed{S^\dagger S=I_2.}$$

La matrice étant carrée, $S^\dagger$ est son inverse, donc également

$$\boxed{SS^\dagger=I_2.}$$

### Q21
#### Solution
Avec la notation de (1.7),

$$S=\begin{pmatrix}r&\tau'\\ \tau&r'\end{pmatrix}.$$

La première colonne donne $|r|^2+|\tau|^2=1$. La première ligne donne $|r|^2+|\tau'|^2=1$. En utilisant aussi la deuxième colonne, on trouve

$$\boxed{|\tau|=|\tau'|}$$

$$\boxed{|r|=|r'|.}$$

L'orthogonalité des colonnes s'écrit

$$r^*\tau'+\tau^*r'=0.$$

Pour une incidence à gauche seule, les rapports des modules des courants réfléchi et transmis au courant incident se déduisent de Q18. Les vitesses ont même module des deux côtés, d'où

$$\boxed{R=|r|^2}$$

$$\boxed{T=|\tau|^2}$$

et $R+T=1$. Les mêmes probabilités valent dans l'autre sens.

### Q22
#### Solution
Pour $\mathbf r_r(t)=\mathbf r(-t)$, la vitesse devient $-\dot{\mathbf r}(-t)$ et l'accélération devient $\ddot{\mathbf r}(-t)$. Le champ électrique statique ne dépend que de la position. L'équation initiale évaluée à $-t$ fournit donc

$$m\ddot{\mathbf r}_r(t)=q\mathbf E(\mathbf r_r(t)).$$

**Le mouvement est invariant par renversement du temps** puisque la dérivée seconde et la force électrostatique sont inchangées au même point.

### Q23
#### Solution
À champ magnétique imposé, la force $q\mathbf v\times\mathbf B$ change de signe quand la vitesse s'inverse, alors que l'accélération conserve son signe. **Le mouvement à champ fixé n'est en général pas invariant.**

Si l'on renverse également les mouvements des porteurs du solénoïde, le courant s'inverse et le champ magnétique aussi. Le produit vectoriel retrouve alors sa valeur initiale.

$$q(-\mathbf v)\times(-\mathbf B)=q\mathbf v\times\mathbf B.$$

**Le renversement du système complet associe les expériences à champs opposés.**

### Q24
#### Solution
L'équation de Schrödinger est du premier ordre en temps et comporte $i$, tandis que l'équation de Newton pour la position est du second ordre. Pour le potentiel réel donné, l'opérateur $H$ commute avec la conjugaison. En conjuguant à l'instant $s$,

$$-i\hbar\,\partial_s\psi^*(x,s)=H\psi^*(x,s).$$

La dérivation de $\psi_r(x,t)=\psi^*(x,-t)$ apporte un signe moins. En évaluant l'égalité précédente en $s=-t$, on trouve

$$\boxed{i\hbar\,\partial_t\psi_r=H\psi_r.}$$

### Q25
#### Solution
La conjugaison échange les exponentielles spatiales opposées. L'état renversé a pour entrée $\psi_s^*$ et pour sortie $\psi_e^*$. L'invariance impose la même matrice de diffusion, donc

$$\psi_e^*=S\psi_s^*.$$

En conjuguant (1.5) puis en substituant pour toute entrée, on obtient

$$\boxed{SS^*=I_2.}$$

Ainsi $S^*=S^{-1}$. Par unitarité, $S^*=S^\dagger$, ce qui donne

$$\boxed{S^{\mathsf T}=S.}$$

En particulier $\tau'=\tau$.

### Q26
#### Solution
On choisit $\theta$ tel que $\tau=i\sqrt T\,e^{i\theta}$ et l'on écrit $r=\sqrt{1-T}\,e^{i(\theta+\eta)}$. Pour $T>0$, l'orthogonalité $r^*\tau+\tau^*r'=0$ donne $r'=e^{2i\theta}r^*$. Par suite,

$$\boxed{S=e^{i\theta}\begin{pmatrix}\sqrt{1-T}\,e^{i\eta}&i\sqrt T\\ i\sqrt T&\sqrt{1-T}\,e^{-i\eta}\end{pmatrix}.}$$

À transmission nulle, les deux phases de réflexion peuvent être choisies indépendamment comme $\theta+\eta$ et $\theta-\eta$. À transmission unité, $\eta$ est sans effet. La matrice (1.8) correspond aux deux angles nuls.

### Q27
#### Solution
Écrivons le facteur spatial d'un aller sous la forme $e^{i\phi(x)}$. Dans (1.4), il s'agit de $e^{-ikx}$, d'où

$$\boxed{\frac{\mathrm d\phi}{\mathrm dx}=-k}$$

Ainsi $\phi(x)-\phi(0)=-kx$. Pour un aller entre $0$ et $L$,

$$\boxed{\Delta\phi=-kL.}$$

Le résultat s'écrit aussi $\Delta\phi=\kappa L$. La phase du retour est identique, car le sens du vecteur d'onde et celui du déplacement s'inversent simultanément.

### Q28
#### Solution
On rapporte les amplitudes à l'entrée en $x=0$ et à la sortie en $x=L$.

Posons $p=e^{i\kappa L}$ et $R_j=1-T_j$. Le trajet direct comporte deux transmissions $i\sqrt{T_j}$ et une traversée de la cavité. Il donne $-\sqrt{T_1T_2}\,p$. Chaque aller-retour supplémentaire multiplie ce terme par $\sqrt{R_1R_2}\,p^2$, car les réflexions de (1.8) sont réelles positives. Le nombre $m$ d'allers-retours parcourt les entiers naturels, zéro compris.

$$\boxed{\tau_{\mathrm{tot}}=-\sqrt{T_1T_2}\,p\sum_{m\in\mathbb{N}}\big(\sqrt{R_1R_2}\,p^2\big)^m.}$$

### Q29
#### Solution
Pour $\sqrt{R_1R_2}<1$, la somme donne

$$\boxed{\tau_{\mathrm{tot}}=\frac{-\sqrt{T_1T_2}\,e^{i\kappa L}}{1-\sqrt{R_1R_2}\,e^{2i\kappa L}}.}$$

En multipliant le dénominateur par son conjugué,

$$\boxed{T(k)=\frac{T_1T_2}{1+R_1R_2-2\sqrt{R_1R_2}\cos(2\kappa L)}.}$$

C'est la transmission d'un **interféromètre de Fabry-Pérot** à deux miroirs partiellement réfléchissants. Si un contact est totalement fermé, aucun courant ne traverse le système.

### Q30
#### Solution
Pour deux réflecteurs partiels, le maximum est atteint quand tous les trajets transmis sont en phase. La phase d'aller-retour est alors un multiple de $2\pi$.

$$\boxed{\kappa_m L=m\pi}$$

L'entier $m$ repère une résonance. Si un contact est parfaitement transparent, la modulation disparaît.

### Q31
#### Solution
Deux modes consécutifs sont séparés de $\Delta\kappa=\pi/L$. Comme $E=\hbar\omega$ et que la vitesse de groupe $v_g=\mathrm d\omega/\mathrm d\kappa$ est supposée constante,

$$\Delta E=\hbar v_g\frac{\pi}{L}.$$

Ainsi

$$\boxed{\Delta E=\frac{hv_g}{2L}.}$$

### Q32
#### Solution
Le potentiel électrostatique ajoute à la dispersion sans grille une énergie $-e\alpha_GV_G$. À énergie totale $E$ fixée, le nombre d'onde est donc celui associé, sans grille, à $E+e\alpha_GV_G$. Si $E_*$ repère une résonance de référence à grille nulle, les résonances sont données par

$$\boxed{E+e\alpha_GV_G=E_*+m\Delta E.}$$

Une variation de grille de $\Delta E/(e\alpha_G)$ balaie une période à énergie fixée.

### Q33
#### Solution
On note $E_m$ une énergie de résonance à grille fixée. L'identité $1-\cos(2u)=2\sin^2u$ donne pour deux contacts identiques

$$\boxed{T(E)=\frac{T_0^2}{T_0^2+4(1-T_0)\sin^2\!\left(\pi\frac{E-E_m}{\Delta E}\right)}.}$$

Pour $0<T_0<1$, les maxima de période $\Delta E$ valent **exactement 1**, même pour des contacts très peu transparents. À mi-distance des résonances,

$$T_{\min}=\left(\frac{T_0}{2-T_0}\right)^2.$$

Voici les deux courbes schématisées sur une période. Le minimum se trouve en $M_m=E_m+\Delta E/2$. Le creux de gauche est rehaussé pour le distinguer de l'axe.

```text
 T(E)        T₀ = 1/5              T(E)        T₀ = 4/5
 1    ┤●                   ●       1    ┤●                   ●
      ││                   │            │ ╲                 ╱
      │ ╲                 ╱             │   ╲             ╱
 1/81 ┤  ╰────────●────────╯        4/9  ┤     ╰────●────╯
 0    └┬─────────┬─────────┬──→ E  0    └┬─────────┬─────────┬──→ E
       Eₘ        Mₘ        Eₘ₊₁         Eₘ        Mₘ        Eₘ₊₁
```

Les pics se resserrent quand $T_0$ diminue. À la résonance, les amplitudes réfléchies se compensent et tout le flux est transmis.

### Q34
#### Solution
Notons $G_0=2e^2/h$. Les résistances classiques en série s'ajoutent, d'où

$$\frac1{G_{\mathrm{cl}}}=\frac1{G_0T_1}+\frac1{G_0T_2}.$$

Donc

$$\boxed{G_{\mathrm{cl}}=G_0\frac{T_1T_2}{T_1+T_2}.}$$

La conductance cohérente $G_{\mathrm{coh}}=G_0T(k)$ oscille avec l'énergie. En prenant la transmission de Q29, pour deux contacts de transmission non nulle,

$$\frac{G_{\mathrm{coh}}}{G_{\mathrm{cl}}}=\frac{T_1+T_2}{1+R_1R_2-2\sqrt{R_1R_2}\cos(2\kappa L)}.$$

Pour des contacts identiques, la valeur classique est $G_0T_0/2$, tandis que le maximum cohérent vaut $G_0$. À faible transparence, le minimum cohérent, voisin de $G_0T_0^2/4$, est inférieur à la valeur classique.

### Q35
#### Solution
La moyenne des termes d'interférence s'annule. Chaque tour multiplie la probabilité par $R_1R_2$. On en déduit

$$T_{\mathrm{inc}}=\frac{T_1T_2}{1-R_1R_2}.$$

Après substitution,

$$G_{\mathrm{inc}}=G_0\frac{T_1T_2}{T_1+T_2-T_1T_2}.$$

Pour $T_1$ et $T_2$ très petits, le produit est négligeable devant la somme. On retrouve **$G_{\mathrm{inc}}\simeq G_{\mathrm{cl}}$**. Pour perdre les interférences, on peut augmenter la distance entre diffuseurs jusqu'à rendre l'aller-retour long devant la longueur de cohérence, ou élargir le spectre incident de façon à moyenner de nombreuses phases.

### Q36
#### Solution
En polarisation symétrique, les contacts sondent deux énergies écartées de $eV$. D'après (1.9), la conductance normalisée est la moyenne des transmissions correspondantes,

$$\frac{G}{4e^2/h}=\frac{T(e\alpha_G V_G+eV/2)+T(e\alpha_G V_G-eV/2)}2.$$

D'après Q32, les deux transmissions sont maximales sur deux familles de droites,

$$V=\pm2\left(\frac{E_*+m\Delta E}{e}-\alpha_GV_G\right).$$

Leurs pentes sont opposées. Les deux termes s'échangent sous $V\mapsto -V$, donc **la carte idéale est paire en polarisation**. Aux croisements de deux maxima, la conductance peut atteindre $4e^2/h$, borne blanche de la figure 1.4. Un maximum accompagné d'une très faible transmission donne environ la moitié de cette valeur.

À polarisation nulle, on distingue des taches claires vers $0{,}8$, $1{,}1$ et $1{,}5\,\mathrm V$ de grille. Près du pointillé supérieur, elles sont décalées, notamment vers $0{,}6$ et $0{,}95\,\mathrm V$. Les zones claires et sombres alternent en damier. Le contraste et les espacements sont irréguliers, mais les maxima larges et décalés correspondent aux interférences prévues. On ne distingue plus les fines lignes de seuil qui encadrent les zones de blocage de la figure 1.2.

### Q37
#### Solution
À grille fixée, l'argument de chaque transmission se déplace en valeur absolue de $e\Delta V/2$ lorsque la tension varie de $\Delta V$. Une période complète vérifie donc

$$e\Delta V=2\Delta E.$$

Avec Q31 et $v_g=v_F$, la flèche entre les pointillés donne, en énergie,

$$\boxed{e\Delta V=\frac{hv_F}{L}.}$$

Vers $V_G=0{,}95\,\mathrm V$, les deux zones claires voisines des pointillés sont séparées par une zone sombre. On lit une période verticale en prenant l'écart des pointillés, situés vers $+3{,}7$ et $-3{,}7\,\mathrm{mV}$, soit environ $7{,}5\,\mathrm{mV}$.

Avec $v_F=8\times10^5\,\mathrm{m\,s^{-1}}$ et $h$ en $\mathrm{J\,s}$,

$$L=\frac{hv_F}{e\Delta V}$$

$$\boxed{L\simeq4\times10^{-7}\,\mathrm m}$$

$$\boxed{\Delta E\simeq4\,\mathrm{meV}.}$$

La température caractéristique $\Delta E/k_{\mathrm B}$ vaut environ $4\times10^1\,\mathrm K$. À température ambiante, l'agitation thermique couvre plusieurs intervalles. **Pour bien résoudre les résonances, il faut travailler très au-dessous de cette température caractéristique.** La température de la mesure n'est pas indiquée.

## Partie 2 — Boîte à photons

## 2.1 Guide d'onde électromagnétique

On adopte la convention temporelle $e^{j\omega t}$ de l'énoncé et $\varepsilon=\varepsilon'-j\varepsilon''$. Les amplitudes complexes des champs, tensions et courants sont des amplitudes de crête. On note $\rho$ la distance à l'axe et $\varphi$ l'azimut.

### Q38
#### Solution
L'homogénéité et l'absence de charges libres donnent $\nabla\cdot\mathbf E=0$. La conservation du flux magnétique impose $\nabla\cdot\mathbf H=0$. En prenant le rotationnel de la loi de Faraday, puis en utilisant Maxwell-Ampère sans courant libre,

$$\nabla\times(\nabla\times\mathbf E)=-\mu\varepsilon\,\partial_t^2\mathbf E.$$

Le membre de gauche est $-\Delta\mathbf E$. En commençant par Maxwell-Ampère, on obtient de même l'équation de $\mathbf H$. Pour chacun des deux champs $\mathbf F$,

$$\boxed{\Delta\mathbf F-\mu\varepsilon\,\partial_t^2\mathbf F=\mathbf 0.}$$

C'est l'équation de d'Alembert de célérité $1/\sqrt{\mu\varepsilon'}$ si le milieu est sans pertes. Avec la permittivité complexe, l'écriture est formelle en régime harmonique et signifie

$$\boxed{\Delta\mathbf F+\omega^2\mu\varepsilon\,\mathbf F=\mathbf 0.}$$

### Q39
#### Solution
Pour un mode TEM, la partie transverse de $\nabla\times\mathbf E$ vaut $\mathbf u_z\times\partial_z\mathbf E$. Il en va de même pour $\mathbf H$. Les deux lois de rotationnel donnent donc

$$\mathbf u_z\times\partial_z\mathbf E=-j\omega\mu\mathbf H,$$

$$\mathbf u_z\times\partial_z\mathbf H=j\omega\varepsilon\mathbf E.$$

En dérivant et en utilisant le double produit vectoriel sur un vecteur transverse, on obtient $\partial_z^2\mathbf F=-\omega^2\mu\varepsilon\mathbf F$. La solution à la pulsation $\omega$ est

$$\boxed{\mathbf F=\mathbf F_+(\rho,\varphi)e^{-\gamma z}+\mathbf F_-(\rho,\varphi)e^{\gamma z}}$$

avec la relation de dispersion

$$\boxed{\gamma^2=-\omega^2\mu\varepsilon.}$$

On choisit $\gamma=j\omega\sqrt{\mu\varepsilon}$ de partie réelle positive ou nulle et de partie imaginaire positive. Les profils sont liés par

$$\mathbf H_\pm=\pm\sqrt{\frac{\varepsilon}{\mu}}\,\mathbf u_z\times\mathbf E_\pm.$$

Maxwell-Gauss impose aussi une divergence transverse nulle pour les profils électriques. La projection de Faraday selon $z$ impose que leur rotationnel ait une composante longitudinale nulle. Les conditions aux parois fixeront la dépendance transverse.

### Q40
#### Solution
La section coaxiale et l'excitation entre conducteurs sont axisymétriques. Les composantes dans la base cylindrique sont indépendantes de $\varphi$. Les composantes longitudinales sont nulles pour le mode TEM. Dans l'ordre $\rho,\varphi,z$, la loi de Faraday donne

$$-\partial_z E_\varphi=-j\omega\mu H_\rho,$$

$$\partial_z E_\rho=-j\omega\mu H_\varphi,$$

$$\frac1\rho\partial_\rho(\rho E_\varphi)=0.$$

La loi de Maxwell-Ampère donne

$$-\partial_z H_\varphi=j\omega\varepsilon E_\rho,$$

$$\partial_z H_\rho=j\omega\varepsilon E_\varphi,$$

$$\frac1\rho\partial_\rho(\rho H_\varphi)=0.$$

### Q41
#### Solution
Les deux équations longitudinales montrent que $\rho E_\varphi$ et $\rho H_\varphi$ sont indépendants de $\rho$ entre les conducteurs. L'axisymétrie exclut aussi une dépendance en $\varphi$. Il existe donc deux fonctions $f$ et $g$ telles que

$$\boxed{E_\varphi(\rho,z)=\frac{f(z)}{\rho}}$$

$$\boxed{H_\varphi(\rho,z)=\frac{g(z)}{\rho}.}$$

### Q42
#### Solution
Le champ électrique tangentiel est nul à la surface des conducteurs supposés parfaits. Ainsi $E_\varphi(a,z)=0$ et $E_\varphi(b,z)=0$. Par Q41, $f$ est identiquement nulle. La première équation de Q40 impose alors $H_\rho=0$ pour $\omega\ne0$. Les seuls champs restants sont **électrique radial et magnétique orthoradial**, avec

$$\boxed{\partial_z E_\rho=-j\omega\mu H_\varphi}$$

$$\boxed{\partial_z H_\varphi=-j\omega\varepsilon E_\rho}$$

et $\partial_\rho(\rho H_\varphi)=0$.

### Q43
#### Solution
En utilisant $H_\varphi=g(z)/\rho$, la seconde relation de Q42 fixe

$$E_\rho=-\frac{g'(z)}{j\omega\varepsilon\rho}.$$

On peut donc écrire

$$\boxed{E_\rho=\frac{h(z)}{\rho}.}$$

En remplaçant dans les deux équations, on trouve

$$\boxed{h'=-j\omega\mu g}$$

$$\boxed{g'=-j\omega\varepsilon h.}$$

### Q44
#### Solution
Posons $\Lambda=\ln(b/a)$. À $z$ fixé, le champ transverse dérive d'un potentiel dans la section. La tension du conducteur central par rapport à l'extérieur est l'intégrale de $E_\rho$ de $a$ à $b$.

Le courant compté selon $+z$ vaut la circulation de $\mathbf H$ autour de l'âme, car le déplacement électrique est transverse et le conducteur est parfait. Il vient

$$\boxed{V(z)=\Lambda h(z)}$$

$$\boxed{I(z)=2\pi g(z).}$$

Le système de Q43 devient

$$\boxed{\frac{\mathrm dV}{\mathrm dz}=-j\omega\frac{\mu\Lambda}{2\pi}I}$$

$$\boxed{\frac{\mathrm dI}{\mathrm dz}=-j\omega\frac{2\pi\varepsilon}{\Lambda}V.}$$

### Q45
#### Solution
Pour l'onde se propageant vers les $z$ croissants, la tension et le courant sont proportionnels à $e^{-\gamma z}$. Les résultats de Q41 à Q44 donnent dans le diélectrique

$$\boxed{\mathbf E(\rho,z)=\frac{V_0}{\rho\Lambda}e^{-\gamma z}\mathbf u_\rho}$$

$$\boxed{\mathbf H(\rho,z)=\frac{I_0}{2\pi\rho}e^{-\gamma z}\mathbf u_\varphi.}$$

Les amplitudes ne sont pas indépendantes. La première équation de Q44 impose

$$\frac{V_0}{I_0}=\frac{\Lambda}{2\pi}\sqrt{\frac{\mu}{\varepsilon}}.$$

### Q46
#### Solution
La moyenne du carré d'un champ réel sinusoïdal vaut la moitié du carré du module de son amplitude complexe. Notons

$$\mathcal E=\iint_S\mathbf E\cdot\mathbf E^*\,\mathrm dS,$$

$$\mathcal H=\iint_S\mathbf H\cdot\mathbf H^*\,\mathrm dS.$$

Dans le modèle non dispersif retenu pour le stockage, les densités instantanées sont $\varepsilon'|\mathbf E_{\text{réel}}|^2/2$ et $\mu|\mathbf H_{\text{réel}}|^2/2$. Les énergies moyennes par unité de longueur sont donc

$$W_e=\frac{\varepsilon'}4\mathcal E,$$

$$W_m=\frac{\mu}4\mathcal H.$$

Le courant de déplacement vérifie

$$j\omega\mathbf D=(\omega\varepsilon''+j\omega\varepsilon')\mathbf E.$$

Seule la partie en phase contribue à la puissance active, d'où

$$P_d=\frac{\omega\varepsilon''}2\mathcal E.$$

Pour les dipôles linéiques soumis aux amplitudes $V$ et $I$, les mêmes moyennes valent

$$W_e=\frac14 C_\ell|V|^2,$$

$$W_m=\frac14 L_\ell|I|^2,$$

$$P_d=\frac12 G_\ell|V|^2.$$

On identifie ainsi

$$\boxed{C_\ell=\frac{\varepsilon'\mathcal E}{|V|^2}}$$

$$\boxed{L_\ell=\frac{\mu\mathcal H}{|I|^2}}$$

$$\boxed{G_\ell=\frac{\omega\varepsilon''\mathcal E}{|V|^2}.}$$

Pour un tronçon de longueur $\mathrm dz$, la résistance de fuite vaut $1/(G_\ell\,\mathrm dz)$. La résistance série de Q48 décrit les pertes dans les conducteurs.

### Q47
#### Solution
L'élément de surface est $\mathrm dS=\rho\,\mathrm d\rho\,\mathrm d\varphi$. Après multiplication par le carré du profil radial, il reste à intégrer $\mathrm d\rho/\rho$ entre $a$ et $b$. En utilisant les champs à l'abscisse considérée,

$$\mathcal E=\frac{2\pi}{\Lambda}|V|^2,$$

$$\mathcal H=\frac{\Lambda}{2\pi}|I|^2.$$

Il en résulte

$$\boxed{C_\ell=\frac{2\pi\varepsilon'}{\Lambda}}$$

$$\boxed{L_\ell=\frac{\mu\Lambda}{2\pi}}$$

$$\boxed{G_\ell=\frac{2\pi\omega\varepsilon''}{\Lambda}.}$$

Le système de Q44 donne alors directement les **équations des télégraphistes** en régime sinusoïdal, ici sans pertes dans les conducteurs,

$$\boxed{V'=-j\omega L_\ell I}$$

$$\boxed{I'=-(G_\ell+j\omega C_\ell)V.}$$

### Q48
#### Solution
Introduisons les coefficients linéiques

$$Z_s=R_\ell+j\omega L_\ell,$$

$$Y_p=G_\ell+j\omega C_\ell.$$

Les équations $V'=-Z_s I$ et $I'=-Y_p V$ se découplent par dérivation. La tension et le courant vérifient chacun l'équation $F''=Z_sY_pF$. La constante $\gamma=\alpha+j\beta$ est donnée par

$$\boxed{\gamma=\sqrt{(R_\ell+j\omega L_\ell)(G_\ell+j\omega C_\ell)}}$$

avec $\alpha\geq0$ et $\beta>0$ pour une ligne passive à fréquence positive. Les solutions générales sont

$$\boxed{V(z)=V_0^+e^{-\gamma z}+V_0^-e^{\gamma z}}$$

$$\boxed{I(z)=I_0^+e^{-\gamma z}+I_0^-e^{\gamma z}.}$$

Ici les amplitudes de courant sont algébriques suivant $+z$. Par la première équation,

$$I_0^\pm=\pm\frac{\gamma}{Z_s}V_0^\pm.$$

### Q49
#### Solution
Posons $r=R_\ell/(\omega L_\ell)$ et $g=G_\ell/(\omega C_\ell)$, tous deux petits devant un. Sur la branche de Q48,

$$\gamma=j\omega\sqrt{L_\ell C_\ell}\sqrt{(1-jr)(1-jg)}.$$

En négligeant les termes d'ordre deux,

$$\gamma\simeq j\omega\sqrt{L_\ell C_\ell}\left(1-\frac{j}{2}(r+g)\right).$$

On en déduit

$$\boxed{\alpha\simeq\frac12\left(R_\ell\sqrt{\frac{C_\ell}{L_\ell}}+G_\ell\sqrt{\frac{L_\ell}{C_\ell}}\right)}$$

$$\boxed{\beta\simeq\omega\sqrt{L_\ell C_\ell}.}$$

La vitesse de phase $v=\omega/\beta$ vaut donc

$$\boxed{v\simeq\frac{1}{\sqrt{L_\ell C_\ell}}.}$$

Pour le coaxial homogène, on retrouve $1/\sqrt{\mu\varepsilon'}$.

### Q50
#### Solution
Le rapport tension sur courant d'une onde directe vaut $Z_s/\gamma$. L'impédance caractéristique est donc

$$\boxed{Z_0=\sqrt{\frac{R_\ell+j\omega L_\ell}{G_\ell+j\omega C_\ell}}.}$$

En appliquant Q48 aux deux sens,

$$\boxed{I(z)=\frac{V_0^+e^{-\gamma z}-V_0^-e^{\gamma z}}{Z_0}.}$$

Sans pertes, $Z_0=\sqrt{L_\ell/C_\ell}$. La section coaxiale donne bien

$$\boxed{Z_0=\frac{\ln(b/a)}{2\pi}\sqrt{\frac{\mu}{\varepsilon'}}.}$$

### Q51
#### Solution
Le courant est orienté vers la charge en $z=0$. L'impédance terminale est $Z_L=V(0)/I(0)$, soit

$$Z_L=Z_0\frac{V_0^++V_0^-}{V_0^+-V_0^-}.$$

Pour une onde incidente non nulle, le coefficient de réflexion en tension $\Gamma=V_0^-/V_0^+$ s'écrit

$$\boxed{\Gamma=\frac{Z_L-Z_0}{Z_L+Z_0}.}$$

On retrouve la forme du **coefficient de Fresnel du champ électrique à incidence normale**, exprimé avec les impédances d'onde. L'adaptation $Z_L=Z_0$ supprime la réflexion.

### Q52
#### Solution
À $z=-l$, on a

$$Z_e=Z_0\frac{e^{\gamma l}+\Gamma e^{-\gamma l}}{e^{\gamma l}-\Gamma e^{-\gamma l}}.$$

En remplaçant $\Gamma$ par le résultat de Q51, on trouve

$$Z_e=Z_0\frac{Z_L\cosh(\gamma l)+Z_0\sinh(\gamma l)}{Z_0\cosh(\gamma l)+Z_L\sinh(\gamma l)}.$$

Après division par $\cosh(\gamma l)$, on obtient (2.7),

$$\boxed{Z_e=Z_0\frac{Z_L+Z_0\tanh(\gamma l)}{Z_0+Z_L\tanh(\gamma l)}.}$$

Si $\cosh(\gamma l)=0$, la forme précédente en $\cosh$ et $\sinh$ donne directement $Z_e=Z_0^2/Z_L$. À ces fréquences, un circuit ouvert est vu comme un court-circuit et réciproquement.

## 2.2 Résonateur micro-onde

### Q53
#### Solution
**Oui, pour le mode TEM ou quasi-TEM.** Si la section est petite devant la longueur d'onde et si les modes supérieurs sont négligeables, une tension entre la piste et la masse ainsi qu'un courant de ligne restent définissables. Sur un substrat au contact de l'air, on utilise en général une permittivité effective.

Les champs transverses ne suivent plus le profil coaxial en $1/\rho$. On recalcule les quatre paramètres linéiques avec la nouvelle géométrie. Les équations des télégraphistes et les expressions de $\gamma$, $Z_0$ et $Z_e$ restent utilisables dans ce modèle.

### Q54
#### Solution
Une longueur finie ne fixe pas la terminaison. L'expression (2.8) suppose que la ligne est **ouverte à son extrémité distante**. En faisant tendre $Z_L$ vers l'infini dans (2.7), pour $l=L_0$,

$$Z_e=Z_0\coth(\gamma L_0).$$

Comme $\tanh(jx)=j\tan x$, la formule d'addition de la tangente hyperbolique donne

$$\boxed{Z_e=Z_0\frac{1+j\tan(\beta L_0)\tanh(\alpha L_0)}{\tanh(\alpha L_0)+j\tan(\beta L_0)}.}$$

### Q55
#### Solution
Pour le résonateur isolé, on prend les deux extrémités ouvertes et on détermine les modes sans pertes. Le courant s'annule en $-L_0$ et en $0$. Par Q47, la dérivée spatiale de la tension s'annule aux mêmes points, qui sont des ventres de tension.

En prenant l'origine à droite, les profils possibles sont

$$V(z)=V_a\cos(\beta z),$$

$$I(z)=-j\frac{V_a}{Z_0}\sin(\beta z).$$

La condition à gauche est $\sin(\beta L_0)=0$. En numérotant les modes oscillants à partir de $n=0$, on obtient

$$\boxed{\lambda_n=\frac{2L_0}{n+1}}$$

$$\boxed{\omega_n=\frac{(n+1)\pi v}{L_0}.}$$

Le fondamental est une demi-onde de pulsation $\omega_0=\pi v/L_0$.

### Q56
#### Solution
Avec $\omega=\omega_0+\Delta\omega$ et $\beta\simeq\omega/v$, on trouve

$$\tan(\beta L_0)\simeq\pi\frac{\Delta\omega}{\omega_0}.$$

Les pertes faibles imposent $\alpha L_0\ll1$, donc $\tanh(\alpha L_0)\simeq\alpha L_0$. Dans (2.8), le produit de ces deux petits termes est négligeable devant un au numérateur. Au dénominateur, on conserve les deux contributions du premier ordre.

$$\boxed{Z_e\simeq\frac{Z_0}{\alpha L_0+j\pi\Delta\omega/\omega_0}.}$$

Les paramètres de ligne sont évalués à la résonance, avec $Z_0$ pris réel à l'ordre dominant.

### Q57
#### Solution
Les trois branches sont en parallèle, donc

$$\frac1{Z_e^{\mathrm{RLC}}}=\frac1R+j\left(\omega C-\frac1{\omega L}\right).$$

L'annulation de la partie imaginaire donne la pulsation propre. En mettant $1/R$ en facteur puis en inversant, on obtient

$$Z_e^{\mathrm{RLC}}=\frac{A}{1+jB\left(\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\right)}$$

avec

$$\boxed{A=R}$$

$$\boxed{\omega_0=\frac1{\sqrt{LC}}}$$

$$\boxed{B=RC\omega_0.}$$

### Q58
#### Solution
Au premier ordre,

$$\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}\simeq2\frac{\Delta\omega}{\omega_0}.$$

L'admittance du RLC devient

$$Y_{\mathrm{RLC}}\simeq\frac1R+2jC\Delta\omega.$$

Celle de la ligne issue de Q56 est

$$Y_e\simeq\frac{\alpha L_0}{Z_0}+j\frac{\pi}{Z_0\omega_0}\Delta\omega.$$

On peut donc **modéliser localement la ligne par un RLC parallèle**. On identifie $C=\pi/(2Z_0\omega_0)$ et on utilise $L=1/(C\omega_0^2)$. Avec la vitesse et l'impédance de la ligne sans pertes, il vient

$$\boxed{R=\frac{Z_0}{\alpha L_0}}$$

$$\boxed{C=\frac{C_\ell L_0}{2}}$$

$$\boxed{L=\frac{2L_\ell L_0}{\pi^2}.}$$

### Q59
#### Solution
À résonance, la tension efficace $V_{\mathrm{rms}}$ est commune aux trois branches. L'énergie électrique moyenne vaut $CV_{\mathrm{rms}}^2/2$. L'énergie magnétique moyenne $V_{\mathrm{rms}}^2/(2L\omega_0^2)$ lui est égale. La puissance perdue vaut $V_{\mathrm{rms}}^2/R$. Par (2.10),

$$\boxed{Q_{\mathrm{int}}=\omega_0 RC.}$$

D'après Q58, avec $Z_0C_\ell=1/v$ et $\beta_0=\omega_0/v$,

$$\boxed{Q_{\mathrm{int}}\simeq\frac{\beta_0}{2\alpha}.}$$

### Q60
#### Solution
Notons $n_\gamma$ le nombre de photons. L'énergie totale moyenne est la somme des deux contributions de Q59, d'où

$$CV_{\mathrm{rms}}^2=\hbar\omega_0\left(n_\gamma+\frac12\right).$$

Par conséquent,

$$\boxed{V_{\mathrm{rms}}(n_\gamma)=\sqrt{\frac{\hbar\omega_0}{2C}(2n_\gamma+1)}}$$

et pour le vide,

$$\boxed{V_{\mathrm{rms}}^0=\sqrt{\frac{\hbar\omega_0}{2C}}.}$$

### Q61
#### Solution
La piste de la ligne extérieure et celle du résonateur se font face sans contact galvanique. Le champ électrique dans l'entrefer réalise une **capacité de couplage** $C_\kappa$ en série avec la ligne extérieure. Son impédance est

$$\boxed{Z_\kappa=\frac1{j\omega C_\kappa}.}$$

On note désormais $Z_0$ l'impédance réelle de la ligne extérieure adaptée, comme sur la figure 2.3.

### Q62
#### Solution
Posons $X=1/(\omega C_\kappa)$, de sorte que $Z_\kappa=-jX$. La branche de sortie a pour admittance

$$Y_{\mathrm{sortie}}=\frac{Z_0}{Z_0^2+X^2}+j\frac{X}{Z_0^2+X^2}.$$

En identifiant chaque terme à l'admittance d'une branche parallèle, on trouve

$$\boxed{\widetilde Z_0=\frac{Z_0^2+X^2}{Z_0}}$$

$$\boxed{\widetilde Z_\kappa=-j\frac{Z_0^2+X^2}{X}.}$$

La seconde branche est capacitive, de capacité équivalente

$$\boxed{\widetilde C_\kappa(\omega)=\frac{C_\kappa}{1+(\omega Z_0C_\kappa)^2}.}$$

### Q63
#### Solution
Pour un seul port, l'équation de résonance en phase est

$$\omega_r\left[C+\widetilde C_\kappa(\omega_r)\right]-\frac1{\omega_r L}=0.$$

Au voisinage du mode, les valeurs $Z_0=50\,\Omega$ et $X\simeq8\,\mathrm{k\Omega}$ donnent $Z_0/X\simeq6\times10^{-3}$. Son carré est négligeable devant un, donc $\widetilde C_\kappa\simeq C_\kappa$. La nouvelle fréquence est

$$\boxed{f_r\simeq\frac{1}{2\pi\sqrt{L(C+C_\kappa)}}.}$$

**La fréquence diminue.** Si $C_\kappa$ est petite devant $C$, la variation relative vaut au premier ordre $-C_\kappa/(2C)$.

### Q64
#### Solution
Les parties réelles des admittances des ports sont positives. Une fraction de l'énergie s'échappe vers chaque ligne. En définissant chaque facteur de qualité à partir de la même énergie stockée et de la puissance perdue par la voie correspondante, on obtient

$$\boxed{\frac1{Q_{\text{chargé}}}=\frac1{Q_{\mathrm{int}}}+\frac1{Q_{\text{entrée}}}+\frac1{Q_{\mathrm{sortie}}}.}$$

**Le couplage réduit le facteur de qualité par rapport à celui du mode limité aux pertes internes et élargit la résonance.**

## 2.3 Électromètre ultra-sensible

On note $C$ la capacité du mode de référence, ports compris si leur apport est retenu. La pulsation $\omega_0$ est celle du résonateur en l'absence de capacité quantique. Le facteur de qualité $Q$ inclut les pertes par les ports.

### Q65
#### Solution
Les deux réservoirs ont le même potentiel et n'imposent donc aucune polarisation continue. Comme $\Gamma\gg\omega_0$, le temps de relaxation $1/\Gamma$ est très court devant $1/\omega_0$. L'occupation suit son équilibre instantané. On peut définir à température fixée la réponse thermodynamique

$$\chi=\left(\frac{\partial\langle n\rangle}{\partial\mu}\right)_T.$$

Le nombre d'électrons est sans dimension et $\mu$ est une énergie. L'unité de $e^2\chi$ est $\mathrm{C^2/J}$, soit $\mathrm{C/V}$ ou le farad. Avec $\mathrm d\mu=e\,\mathrm dV$, la capacité quantique est

$$\boxed{C_q=e^2\chi.}$$

### Q66
#### Solution
Posons $u=\alpha_r^2 C_q/C$. La capacité totale devient $C(1+u)$ à inductance inchangée. La nouvelle pulsation est $\omega_q=\omega_0/\sqrt{1+u}$. En comptant la variation dans le sens final moins initial,

$$\boxed{\Delta\omega=\omega_0\left[(1+u)^{-1/2}-1\right].}$$

Pour $|u|\ll1$,

$$\boxed{\Delta\omega\simeq-\frac{\omega_0\alpha_r^2 C_q}{2C}.}$$

La variation de fréquence en hertz est $\Delta f=\Delta\omega/(2\pi)$. Elle est négative pour $C_q>0$.

### Q67
#### Solution
On note $R_t$ la résistance parallèle totale, supposée constante pour cette petite perturbation réactive. Le facteur de qualité chargé de référence vaut $Q=\omega_0R_t C$. En l'absence de capacité quantique, l'impédance à $\omega_0$ est réelle positive et $\phi_0=0$.

Après couplage, à la même pulsation, les termes réactifs de la bobine et du condensateur initial se compensent encore. Il reste

$$Y_q(\omega_0)=\frac1{R_t}+j\omega_0\alpha_r^2 C_q.$$

L'impédance étant l'inverse de l'admittance, la phase mesurée vaut

$$\boxed{\phi(\omega_0)=-\arctan\left(Q\frac{\alpha_r^2 C_q}{C}\right).}$$

La variation $\delta\phi=\phi(\omega_0)-\phi_0$ est donc égale à cette phase. Pour $|Qu|\ll1$, en radians,

$$\boxed{\delta\phi\simeq-Q\frac{\alpha_r^2 C_q}{C}.}$$

**Un grand facteur de qualité accroît la sensibilité en phase** à une petite variation de capacité. La plage linéaire en capacité se rétrécit en contrepartie.

### Q68
#### Solution
Pour une capacité totale $C_t$, la courbe à tracer est

$$\phi_{C_t}(\omega)=-\arctan\left[R_t\left(\omega C_t-\frac{1}{\omega L}\right)\right].$$

La susceptance est strictement croissante. La phase décroît de $+\pi/2$ à $-\pi/2$ et s'annule à $1/\sqrt{LC_t}$. Pour $C_q>0$, la courbe avec l'îlot (cercles vides) se situe sous celle de référence (points pleins) et s'annule plus tôt, en $\omega_q$. Voici un agrandissement autour des deux résonances.

```text
  φ   ↑
 +π/2 │
      │●●●●●●●●●●●●●●●●●
      │     ○○○○○○○○    ●●●●●●●●
      │             ○○○○        ●●●●
      │                 ○○○         ●●●
      │                    ○           ●
      │                     ○○          ●●
      │                       ○           ●
    0 ┼────────────────────────○───────────●────────────────────────→ ω
      │                         ○          │●
      │                          ○○        │ ●●
      │                            ○       │ δφ●
      │                             ○○○    │    ●●●
      │                                ○○○○↓       ●●●●
      │                                    ○○○○○○○○    ●●●●●●●●
      │                                            ○○○○○○○○○○○○●●●●●
 −π/2 │
                              ωq          ω₀
```

La flèche verticale à $\omega_0$ va du point de phase nulle à la phase de la courbe chargée. Elle indique **$\delta\phi<0$**. Le décalage horizontal entre les passages par zéro est la variation de pulsation.

### Q69
#### Solution
Dans le domaine linéaire, la variation de l'occupation moyenne vérifie

$$\mathrm d\langle n\rangle=\frac{C_q}{e}\,\mathrm dV_{\text{îlot}}.$$

Le bras de levier donne $V_{\text{îlot,rms}}=\alpha_r V_{\mathrm{rms}}$. Pour $C_q$ constant sur l'excursion, la variation efficace du nombre d'électrons, notée $n$ dans la question, vaut

$$\boxed{n=\frac{C_q\alpha_r V_{\mathrm{rms}}}{e}.}$$

Si la tension est exprimée directement sur l'îlot, la même relation s'écrit $n=C_q V_{\text{îlot,rms}}/e$. Une occupation absolue demanderait en plus une valeur de référence.

### Q70
#### Solution
Au voisinage de $C_q=0$, la résolution angulaire est $\Delta\phi=\pi/18000$ en radians. D'après Q67,

$$\Delta C_q\simeq\frac{C\,\Delta\phi}{Q\alpha_r^2}.$$

Avec $C=75\,\mathrm{pF}$, $Q=13000$ et $\alpha_r^2=0{,}1$, on obtient

$$\boxed{\Delta C_q\simeq1\times10^{-17}\,\mathrm F.}$$

À $200$ photons, la tension du résonateur est donnée par

$$V_{\mathrm{rms}}=V_{\mathrm{rms}}^0\sqrt{2n_\gamma+1}.$$

Avec $V_{\mathrm{rms}}^0=2\,\mu\mathrm V$, il vient $V_{\mathrm{rms}}\simeq4\times10^{-5}\,\mathrm V$. Enfin, à tension efficace fixée,

$$\Delta n=\frac{\alpha_r V_{\mathrm{rms}}}{e}\,\Delta C_q.$$

Pour $\alpha_r=\sqrt{0{,}1}$, on trouve sur l'îlot

$$\boxed{\Delta n\simeq8\times10^{-4}\ \text{électron}.}$$

### Q71
#### Solution
**Oui.** Supposons que l'îlot contienne $N+1$ électrons avec la probabilité $p$. Le reste du temps, il en contient $N$. Son occupation moyenne vaut

$$\langle n\rangle=N+p.$$

Une variation $\delta p$ de probabilité, aussi petite soit-elle, modifie l'occupation moyenne de $\delta p$. Les échanges rapides permettent de sonder cette moyenne par la réponse en phase. Chaque transfert élémentaire conserve une charge de module $e$. **La résolution porte sur une variation de moyenne et n'implique aucune division de l'électron.**

## Bilan

Le blocage de Coulomb sélectionne un nombre entier d'électrons. Dans le régime cohérent, la phase d'aller-retour sélectionne des énergies de transmission maximale. La ligne ouverte constitue à son tour un résonateur dont la phase est sensible à la capacité de l'îlot. Avec les données du sujet, une résolution de $10^{-17}\,\mathrm F$ correspond à une variation d'occupation moyenne d'environ $8\times10^{-4}$ électron.
