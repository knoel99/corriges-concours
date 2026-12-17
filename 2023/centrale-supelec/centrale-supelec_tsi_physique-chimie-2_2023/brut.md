# Centrale-Supélec TSI — Physique-chimie 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2bbe14bdad937f9bfe7157bce33fc33b7e303216#diff-eeaae268ebf26c3af084ed4fd0f0fd86a1bea8f37e5b4f49e94fd57db47544af) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. Elle étudie le tatouage à trois échelles : le mouvement du dermographe (Q1 à Q14), la composition et la production de pigments (Q15 à Q19), puis le dépôt d'énergie lumineuse et l'échauffement d'un grain de pigment (Q20 à Q38).

## Partie I — Le dermographe, machine à tatouer électrique

### I.A – Champ magnétique créé par une bobine

### Q1
#### Solution

On assimile l'enroulement infini à une nappe de courants azimutaux. Le plan perpendiculaire à l'axe passant par un point $M$ est un plan de symétrie des courants. Le champ magnétique, vecteur axial, est donc normal à ce plan en $M$. Les invariances par rotation autour de $Oz$ et par translation selon $Oz$ éliminent les dépendances en azimut et en $z$. En régime permanent, il reste seulement la distance $r$ à l'axe :

$$\boxed{\vec B(M)=B_z(r)\,\vec u_z}$$

Schéma en coupe pour un sens de courant choisi ; $\odot$ désigne un courant vers le lecteur, $\otimes$ un courant en sens opposé :

```text
       …  ⊙  ⊙  ⊙  ⊙  ⊙  …
                  M       base en M : ↑ u_r, ⊙ u_φ, → u_z
 axe   ──────────→─────────  z
           B intérieur
       …  ⊗  ⊗  ⊗  ⊗  ⊗  …
```

Le sens intérieur est celui du pouce de la main droite lorsque les doigts suivent le courant.

### Q2
#### Solution

On applique le théorème d'Ampère à un rectangle méridien dont un côté de longueur $h$ parcourt l'intérieur selon $+\vec u_z$ et dont le côté opposé est à l'extérieur. Les côtés radiaux ne contribuent pas ; le champ extérieur est nul par hypothèse. Pour l'orientation de Q1, le courant enlacé est $nhi$. Ainsi $hB_z(r)=\mu_0 nhi$, d'où, en tout point intérieur,

$$\boxed{\vec B=\mu_0 n i\,\vec u_z}$$

### Q3
#### Solution

```text
Bobine infinie                    Bobine finie
… ⊙  ⊙  ⊙  ⊙  ⊙ …                 ╭────────←────────╮
… ───────→───── …                 │  ⊙  ⊙  ⊙  ⊙  ⊙  │
… ───────→───── …                 ╰────────→────────╯
… ───────→───── …              ────────────→──────────── axe
… ⊗  ⊗  ⊗  ⊗  ⊗ …                 ╭────────→────────╮
                                  │  ⊗  ⊗  ⊗  ⊗  ⊗  │
                                  ╰────────←────────╯
```

**Bobine infinie :** les lignes intérieures sont droites, parallèles et équidistantes ; le champ y est uniforme, et il est nul à l'extérieur. **Bobine finie :** les lignes s'évasent aux extrémités et reviennent par l'extérieur. Le flux magnétique se conserve le long d'un tube de lignes, car $\nabla\cdot\vec B=0$ et aucun flux ne traverse sa paroi latérale. Quand le tube s'élargit, le champ moyen normal à sa section diminue. Dans une bobine assez longue, le champ est quasi uniforme dans la région centrale ; sur l'axe, son intensité diminue vers les extrémités. Le champ extérieur n'est pas identiquement nul et s'affaiblit à grande distance.

### I.B – Fonctionnement du dermographe simplifié

### Q4
#### Solution

Soit $P$ le palet et $G$ le milieu de la tige $OP$ de longueur $\ell$.

Le courant conventionnel va du pôle positif vers le pôle négatif dans le circuit extérieur, donc **de $O$ vers $P$** dans la tige. Dans le repère de la figure 2, on note $P_0$ la position du palet pour $\theta=0$.

```text
        ╭──────── −│+ ─────────────╮
        │                          │      ← u_x   ⊙ u_z
        ╰──╮                       │               ↓ u_y
          P₀ · · · · · · · · · · · O
           │                 θ  ╱
           │               ╱
           │        G ● ╱
           │      ╱    ↘ F_L
 palet P   ●  ↙ I
            ╲
             S               ⊗ B
```

La force élémentaire de Laplace est $\mathrm d\vec F=I\,\mathrm d\vec\ell\times\vec B$. Avec $\vec u_r$ dirigé de $O$ vers $P$ et $\vec u_\theta=\vec u_z\times\vec u_r$, la résultante est

$$\boxed{\vec F_{\mathrm L}=I\,\overrightarrow{OP}\times\vec B=IB\ell\,\vec u_\theta}$$

La répartition étant uniforme, on peut appliquer cette résultante en $G$. Elle entraîne la tige vers les $\theta$ croissants.

### I.B.1) Situation initiale

### Q5
#### Solution

Générateur débranché, le moment de Laplace est nul. À l'équilibre, le moment de rappel $-K\theta$ doit donc s'annuler :

$$\boxed{\theta(0^-)=0}$$

La partie mobile est dans sa position de repos, avec $\dot\theta(0^-)=0$.

### I.B.2) Mise sous tension (contact assuré)

### Q6
#### Solution

La tige subit la **force de Laplace** de Q4, le **couple de rappel** $-K\theta\,\vec u_z$ et les **actions de liaison**. La réaction du pivot parfait a un moment nul selon $Oz$ ; le contact sans frottement du palet n'exerce pas d'effort tangentiel à son déplacement. Le poids et les frottements sont négligés. Seuls les moments de Laplace et de rappel interviennent dans la rotation autour de $Oz$.

### Q7
#### Solution

À la distance $r$ du pivot, la force tangentielle élémentaire a pour intensité $IB\,\mathrm dr$. Son moment axial vaut $rIB\,\mathrm dr$. Le moment total de Laplace est donc

$$M_{\mathrm L}=\int_0^\ell IBr\,\mathrm dr=\frac{IB\ell^2}{2}.$$

Le théorème du moment cinétique donne $J\ddot\theta=M_{\mathrm L}-K\theta$. Ainsi,

$$\boxed{\ddot\theta+\omega_0^2\theta=A}$$

avec $\displaystyle \omega_0=\sqrt{K/J}$ et $\displaystyle A=\frac{IB\ell^2}{2J}$.

### Q8
#### Solution

D'après la force de Laplace, $IB\ell$ a la dimension d'une force. Donc $IB\ell^2$ a celle d'un moment, en $\mathrm{kg\,m^2\,s^{-2}}$. En divisant par $J$, en $\mathrm{kg\,m^2}$, on obtient

$$\boxed{[A]=\mathrm{T}^{-2}}$$

Ici $\mathrm T$ désigne la dimension d'un temps. C'est bien celle de $\ddot\theta$, l'angle en radians étant sans dimension.

### Q9
#### Solution

Posons $\theta_e=M_{\mathrm L}/K=IB\ell^2/(2K)$, angle d'équilibre sous tension. La solution est de la forme $\theta_e+C\cos(\omega_0t)+D\sin(\omega_0t)$. L'angle et la vitesse sont continus à la mise sous tension : $\theta(0)=\dot\theta(0)=0$. On obtient $C=-\theta_e$ et $D=0$, d'où

$$\boxed{\theta(t)=\theta_e[1-\cos(\omega_0t)]}.$$

### Q10
#### Solution

Si le contact était maintenu, le premier maximum serait $2\theta_e$. Pour atteindre $S$, il faut $2\theta_e\geq\theta_S$. Avec $B=\mu_0\mu_r nI$, la valeur limite de la raideur est donc

$$\boxed{K_{\mathrm{crit}}=\frac{\mu_0\mu_r nI^2\ell^2}{\theta_S}}.$$

Pour franchir $S$ avec une vitesse non nulle, il faut $K<K_{\mathrm{crit}}$ ; à l'égalité, la tige atteint juste $S$ à vitesse nulle. Avec $I\simeq1\,\mathrm A$, on trouve $B\simeq1{,}26\,\mathrm T$, puis

$$K_{\mathrm{crit}}\simeq 2{,}2\times10^{-2}\ \mathrm{N\,m\,rad^{-1}}.$$

**La raideur donnée, $7\times10^{-3}\ \mathrm{N\,m\,rad^{-1}}$, permet la rupture du contact.**

### Q11
#### Solution

Le premier passage en $S$ est sur la branche croissante de Q9. La condition $\theta(t_1)=\theta_S$ donne

$$\boxed{t_1=\frac{1}{\omega_0}\arccos\!\left(1-\frac{\theta_S}{\theta_e}\right)}.$$

Avec $\omega_0\simeq59{,}2\,\mathrm{rad\,s^{-1}}$ et $\theta_e\simeq0{,}0808\,\mathrm{rad}$, on obtient **$t_1\simeq 20{,}5\,\mathrm{ms}$**.

### I.B.3) Rupture du contact fermant le circuit

### Q12
#### Solution

Seul le couple de rappel conserve un moment axial non nul :

$$\ddot\theta+\omega_0^2\theta=0.$$

Il n'y a pas de choc à l'ouverture. À $t'=0$, l'angle vaut $\theta_S$ et la vitesse vaut $v_1=\theta_e\omega_0\sin(\omega_0t_1)>0$. La solution, jusqu'à la reprise du contact, est donc

$$\boxed{\theta(t')=\theta_S\cos(\omega_0t')+\frac{v_1}{\omega_0}\sin(\omega_0t')}.$$

### Q13
#### Solution

Hors contact, l'énergie mécanique se conserve. La tige revient donc en $S$ à la vitesse $-v_1$, puis retrace la phase alimentée jusqu'au repos à $\theta=0$. Entre les deux positions extrêmes, l'extrémité parcourt l'arc $\ell\theta_{\max}$. Son déplacement projeté sur la tangente initiale vaut $\ell\sin\theta_{\max}$, pratiquement égal à cet arc. Avec l'angle admis $0{,}096\,\mathrm{rad}$ :

$$\boxed{\text{Course de l'aiguille}\simeq 0{,}030\times0{,}096\ \mathrm m\simeq2{,}9\ \mathrm{mm}}.$$

### I.B.4) Résumé

### Q14
#### Solution

La courbe part de $\theta=0$ avec une tangente horizontale. Tant que le contact est assuré, elle est convexe sur la montée car $\theta\leq\theta_S<\theta_e$. À l'ouverture, la pente reste positive et continue, mais l'accélération devient $-\omega_0^2\theta<0$. La courbe passe par un maximum arrondi, redescend jusqu'à $\theta_S$, puis revient, contact rétabli, à $0$ avec une vitesse nulle. Le cycle se reproduit sans amortissement dans ce modèle.

**La courbe 1 de la figure 3 est la bonne.** Elle présente des bosses identiques, arrondies au sommet et au retour à zéro, avec changement de courbure aux passages par $\theta_S$. Les courbes 2 et 4 présentent des pointes, et la courbe 3 donne des excursions successives de durées différentes.

## Partie II — Les pigments du tatouage

### Q15
#### Solution

D'après la figure 4, les sites noirs du fer occupent les sommets et les centres de faces, soit $8/8+6/2=4$ ions par maille. Les sites clairs des ions oxyde occupent les milieux d'arêtes et le centre du cube, soit $12/4+1=4$ ions par maille. Le rapport fer/oxygène est donc $1:1$.

$$\boxed{\mathrm{FeO}}$$

### Q16
#### Solution

L'oxygène est à $-\mathrm{II}$ dans l'oxyde. Par neutralité de $\mathrm{FeO}$, **le fer est au degré d'oxydation $+\mathrm{II}$**.

### Q17
#### Solution

Pour $\mathrm{FeO(s)}+\mathrm{C(s)}=\mathrm{Fe(s)}+\mathrm{CO(g)}$, la loi de Hess fait intervenir les enthalpies de formation des produits moins celles des réactifs. Celles du fer et du carbone dans leur état standard de référence sont nulles. Ainsi,

$$\Delta_r H^\circ(298\,\mathrm K)=[-110-(-266)]\ \mathrm{kJ\,mol^{-1}}.$$

$$\boxed{\Delta_r H^\circ(298\,\mathrm K)=+156\ \mathrm{kJ\,mol^{-1}}}$$

La réaction directe est **endothermique**.

### Q18
#### Solution

À enthalpie standard de réaction constante, l'intégration de la loi de Van't Hoff entre $T_0$ et $T$ donne

$$
\ln\frac{K^\circ(T)}{K^\circ(T_0)}
=\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right).
$$

D'où

$$\boxed{K^\circ(T)=K^\circ(T_0)\exp\!\left[\frac{\Delta_r H^\circ}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right)\right]}.$$

### Q19
#### Solution

À $1300\,\mathrm K$,

$$
\ln K^\circ=\ln(7\times10^{-19})
+\frac{156000}{8{,}314}\left(\frac{1}{298}-\frac{1}{1300}\right)\simeq6{,}73.
$$

Ainsi **$K^\circ(1300\,\mathrm K)\simeq8{,}4\times10^2\gg1$** : la formation des produits est thermodynamiquement favorisée dans les conditions standard. Plus précisément, pour les solides purs et CO gaz parfait, le sens direct est favorisé tant que $p_{\mathrm{CO}}/p^\circ<K^\circ$.

## Partie III — Le détatouage par laser

### III.A – Absorption de l'énergie du laser par les pigments

### Q20
#### Solution

Dans le vide, dans la région de propagation sans charges ni courants :

- **Maxwell-Gauss :** $\nabla\cdot\vec E=0$ ;
- **Maxwell-flux** (ou Gauss magnétique) : $\nabla\cdot\vec B=0$ ;
- **Maxwell-Faraday :** $\nabla\times\vec E=-\partial_t\vec B$ ;
- **Maxwell-Ampère :** $\nabla\times\vec B=\mu_0\varepsilon_0\,\partial_t\vec E$.

En présence de sources, le second membre de Maxwell-Gauss est $\rho/\varepsilon_0$ et il faut ajouter $\mu_0\vec j$ au second membre de Maxwell-Ampère.

### Q21
#### Solution

Le rotationnel de Maxwell-Faraday et l'équation de Maxwell-Ampère donnent

$$\nabla\times(\nabla\times\vec E)=-\mu_0\varepsilon_0\,\partial_t^2\vec E.$$

Comme $\nabla\cdot\vec E=0$, le membre de gauche vaut $-\Delta\vec E$. Avec $c=1/\sqrt{\mu_0\varepsilon_0}$ :

$$\boxed{\Delta\vec E-\frac{1}{c^2}\,\partial_t^2\vec E=\vec 0}.$$

### Q22
#### Solution

Pour $\underline{\vec E}=E_0e^{j(\omega t-kx)}\vec u_y$, le laplacien multiplie le champ par $-k^2$ et la dérivée temporelle seconde le multiplie par $-\omega^2$. L'équation de Q21 impose $k^2=\omega^2/c^2$. Pour la propagation vers $+x$ :

$$\boxed{k=\omega/c}.$$

### Q23
#### Solution

En régime harmonique dans le milieu homogène considéré, on remplace $\varepsilon_0$ par $\varepsilon_0\varepsilon_r$. L'équation spatiale est donc

$$\Delta\underline{\vec E}+\mu_0\varepsilon_0\varepsilon_r\omega^2\underline{\vec E}=\vec 0.$$

En substituant l'onde plane, on trouve la relation complexe

$$\boxed{k^2=\varepsilon_r\frac{\omega^2}{c^2}}.$$

### Q24
#### Solution

Avec $k=k'-jk''$, le champ réel s'écrit

$$\vec E=E_0 e^{-k''x}\cos(\omega t-k'x)\,\vec u_y.$$

**L'amplitude décroît exponentiellement** si $k''>0$. Le flux moyen d'énergie de l'onde décroît comme $e^{-2k''x}$ : de l'énergie électromagnétique est **cédée au milieu absorbant**.

### Q25
#### Solution

Si $\varepsilon_r$ est réel positif, $k^2$ est réel. Sa partie imaginaire vaut $-2k'k''$ ; comme $k'>0$, il vient

$$\boxed{k''=0}.$$

L'onde se propage **sans absorption** à cette fréquence, avec $k'=\sqrt{\varepsilon_r}\,\omega/c$.

### Q26
#### Solution

Il faut minimiser l'absorption conjointe de l'eau, de la mélanine et de l'oxyhémoglobine sur le trajet jusqu'au pigment, alors que le $k''$ du pigment noir reste élevé. Pour une épaisseur $d$ de peau, on recherche une faible épaisseur optique $2k''_{\mathrm{peau}}d$.

Sur la figure 5, l'absorption de l'oxyhémoglobine chute vers $700\,\mathrm{nm}$, celle de la mélanine décroît quand la longueur d'onde augmente, et celle de l'eau remonte fortement vers $1300\,\mathrm{nm}$. **La fenêtre s'étend approximativement de $700$ à $1300\,\mathrm{nm}$, avec un compromis favorable entre $1000$ et $1250\,\mathrm{nm}$.**

À $1064\,\mathrm{nm}$, les coefficients des constituants sont de l'ordre de $1$ à $10\,\mathrm{cm^{-1}}$, contre $500\,\mathrm{cm^{-1}}$ pour le pigment noir.

### Q27
#### Solution

Sous lumière blanche, la couleur perçue résulte des radiations visibles peu absorbées. On retrouve ainsi, dans la figure 6, des teintes complémentaires des bandes les plus absorbées.

- **a. Jaune et orange.** L'absorption est maximale dans le bleu, vers $450\,\mathrm{nm}$.
- **b. Rouge, jusqu'au magenta.** L'absorption est forte dans le bleu-vert ou le vert, et faible dans le rouge.
- **c. Violet, vert et bleu.** Le violet P.V.23 absorbe surtout le vert, vers $520\,\mathrm{nm}$. Le vert P.G.7 et les bleus P.B.15a et P.B.15b absorbent fortement dans l'orange et le rouge, en épargnant davantage le bleu ou le vert.

### Q28
#### Solution

**Une même longueur d'onde n'est pas nécessairement absorbée par tous les pigments.** Il peut donc falloir plusieurs longueurs d'onde pour fragmenter les différentes encres, chacune devant rester suffisamment peu absorbée par les tissus traversés.

### Q29
#### Solution

Posons $\phi=\omega t-k'x$. La relation de structure $\underline{\vec B}=\underline{\vec k}\times\underline{\vec E}/\omega$ donne

$$\underline{\vec B}=\frac{E_0}{\omega}(k'-jk'')e^{-k''x}e^{j\phi}\,\vec u_z.$$

En prenant la partie réelle,

$$\vec B=\frac{E_0}{\omega}e^{-k''x}(k'\cos\phi+k''\sin\phi)\,\vec u_z.$$

Ainsi les deux vecteurs demandés sont

$$\boxed{\vec B_{0,1}=\frac{k'E_0}{\omega}\vec u_z}$$

$$\boxed{\vec B_{0,2}=\frac{k''E_0}{\omega}\vec u_z}.$$

### Q30
#### Solution

Le vecteur de Poynting réel est $\vec\Pi=\vec E\times\vec B/\mu_0$, dirigé selon $\vec u_x$ en moyenne. Sur une période, $\langle\cos^2\phi\rangle=1/2$ et $\langle\sin\phi\cos\phi\rangle=0$. Il reste

$$\boxed{\langle\vec\Pi(x)\rangle=\frac{k'E_0^2}{2\mu_0\omega}\,e^{-2k''x}\,\vec u_x}.$$

### Q31
#### Solution

Notons $\mathcal I(x)=\langle\vec\Pi(x)\rangle\cdot\vec u_x$. Pour un cylindre de section $S$, le flux latéral est nul. Sur une période, l'énergie électromagnétique stockée retrouve sa valeur initiale. La puissance moyenne absorbée est donc la puissance moyenne entrante moins la puissance moyenne sortante :

$$p_v(x)S\,\mathrm dx=S[\mathcal I(x)-\mathcal I(x+\mathrm dx)].$$

Ainsi $p_v(x)=-\mathrm d\mathcal I/\mathrm dx=2k''\mathcal I(x)$, soit

$$\boxed{p_v(x)=\frac{k'k''}{\omega\mu_0}\,e^{-2k''x}E_0^2}.$$

### Q32
#### Solution

Le rapport de la puissance volumique au fond du grain à celle à l'entrée vaut

$$\frac{p_v(L_p)}{p_v(0)}=e^{-2k''L_p}.$$

Or $2k''L_p=0{,}10$, d'où un rapport de $0{,}905$. **La diminution sur tout le pigment n'est que d'environ $9{,}5\,\%$** ; à la précision de l'étude, on prend $p_v(x)\simeq p_v(0)$.

### III.B – Destruction du pigment noir

### Q33
#### Solution

La loi de Fourier en géométrie unidimensionnelle est

$$\boxed{\vec j_{\mathrm{th}}=-\lambda_p\,\frac{\partial T}{\partial x}\,\vec u_x}.$$

$\vec j_{\mathrm{th}}$ est la densité de flux thermique en $\mathrm{W\,m^{-2}}$ et $\lambda_p$ la conductivité thermique en $\mathrm{W\,m^{-1}\,K^{-1}}$.

La température $T$ est en $\mathrm K$ et la position $x$ en $\mathrm m$. Le gradient est en $\mathrm{K\,m^{-1}}$ et le vecteur unitaire $\vec u_x$ est sans dimension. Le flux va du chaud vers le froid.

### Q34
#### Solution

Pour la tranche de volume $S\,\mathrm dx$, la variation d'énergie interne par unité de temps est la somme des puissances conductives entrante moins sortante et de la puissance laser déposée :

$$
\rho_p c_p S\,\mathrm dx\,\partial_tT
=S[j_{\mathrm{th},x}(x)-j_{\mathrm{th},x}(x+\mathrm dx)]+p_vS\,\mathrm dx.
$$

En divisant par le volume et en utilisant la loi de Fourier à $\lambda_p$ constante,

$$\boxed{\rho_p c_p\,\partial_tT=\lambda_p\,\partial_x^2T+p_v}.$$

La masse volumique est celle du pigment, notée $\rho_p$ dans les données.

### Q35
#### Solution

Après l'impulsion, $p_v=0$. Pour une variation de température sur une longueur caractéristique $d$, la comparaison des termes de l'équation de diffusion donne

$$\boxed{\tau_{\mathrm{diff}}\sim\frac{\rho_p c_p d^2}{\lambda_p}}.$$

Avec $d=L_p=1\,\mu\mathrm m$, on obtient $\tau_{\mathrm{diff}}\sim5\times10^{-8}\,\mathrm s$, soit **environ $50\,\mathrm{ns}$**.

### Q36
#### Solution

La durée d'impulsion, de l'ordre de $1\,\mathrm{ns}$, est très inférieure à $\tau_{\mathrm{diff}}$. **La diffusion est négligeable à l'échelle du grain pendant le tir**, mais elle assure ensuite son refroidissement.

### Q37
#### Solution

Pendant l'impulsion, on néglige le terme de conduction devant le dépôt laser :

$$\boxed{\rho_p c_p\,\partial_t T\simeq p_v}.$$

Le dépôt et la température initiale étant supposés uniformes, la montée en température est uniforme dans cette approximation.

### Q38
#### Solution

Soit $\mathcal F$ la fluence franchissant la face d'entrée du pigment. D'après Q31 et Q32, $p_v\simeq2k''\mathcal I(0)$. En intégrant pendant le tir, avec $\mathcal F=\int_{\mathrm{tir}}\mathcal I(0,t)\,\mathrm dt$, il vient

$$\boxed{T_f-T_i\simeq\frac{2k''\mathcal F}{\rho_p c_p}}.$$

En prenant la fluence annoncée à l'entrée du grain, $\mathcal F=5\,\mathrm{J\,cm^{-2}}=5\times10^4\,\mathrm{J\,m^{-2}}$. La capacité thermique volumique vaut $\rho_p c_p=2{,}5\times10^6\,\mathrm{J\,m^{-3}\,K^{-1}}$. L'élévation est donc d'environ $2{,}0\times10^3\,\mathrm K$. À partir de $30\,^\circ\mathrm C$ :

$$\boxed{T_f\simeq 2{,}03\times10^3\,^\circ\mathrm C\quad\text{soit environ }2{,}3\times10^3\,\mathrm K}.$$

Cet ordre de grandeur indique un échauffement considérable, non une température réelle précise : propriétés constantes, absence de changement d'état et maintien de l'intégrité du grain deviennent discutables. Si la fluence est mesurée avant la peau, seule sa fraction transmise au pigment doit être utilisée. L'énoncé souligne qu'en pratique la fragmentation peut être surtout électromécanique, par formation d'un plasma et d'une onde de choc.

## Bilan

Le seuil de mouvement du dermographe dépend du **maximum dynamique**, deux fois l'angle d'équilibre sous tension. Pour les pigments, l'élévation de température du four favorise la réduction endothermique de $\mathrm{FeO}$. Pour le détatouage, la relation décisive est $p_v=2k''\mathcal I$ : la perte de flux lumineux fournit la source de chaleur, que la diffusion n'a pas le temps d'évacuer pendant l'impulsion.
