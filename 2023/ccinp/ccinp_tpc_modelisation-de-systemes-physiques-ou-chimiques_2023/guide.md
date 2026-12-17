# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a8d12009b92dc4c218bde03c3a3c1b5627fbb091#diff-90d4f5bb8e12d1f4d7d2b7dbb951acf4b6672ee840d4e45a53c3c2b2bafc06ae) |

## Présentation du sujet

Le **Kairlin®**, composite biosourcé à base de fibres de lin et d'acide polylactique (PLA), était initialement destiné à la construction de voiliers de course. Le sujet étudie son utilisation comme isolant thermique et phonique du bâtiment.

L'épreuve TPC7MO dure **4 h**, calculatrices autorisées. Ses **42 questions** se répartissent en trois parties indépendantes.

- **I — Performances thermiques (Q1–Q15)**. Après le calcul de la résistance d'un panneau, on suit sa mise en température par différences finies.
- **II — Performances acoustiques (Q16–Q29)**. On détermine la transmission du son à travers une plaque mobile, puis on confronte le modèle à des mesures.
- **III — Fabrication du Kairlin® (Q30–Q42)**. On estime la composition du matériau par traitement d'image, puis on étudie la cinétique de polymérisation du lactide et le coût énergétique de la fabrication.

Les trois programmes Python sont à compléter ou à interpréter. L'annexe rappelle les opérations utiles de NumPy. Pour gérer le temps, on peut avancer rapidement sur les lignes isolées des Q9–Q13 et Q31–Q34 et réserver davantage de temps aux signes des ondes en Q20–Q25 et aux lectures de courbes.

## Partie I — Étude des performances thermiques

On détermine d'abord le profil de température stationnaire. Il servira de référence pour interpréter les profils calculés pendant le régime transitoire.

**I.1 — Étude analytique du régime stationnaire**

### Q1
> [!INDICATION]
> Quelles symétries ou invariances la géométrie de la paroi suggère-t-elle ? Quelles grandeurs seront uniformes dans un plan parallèle à la paroi ?

> [!INDICATION]
> Penser « plaque infinie ». Quelles directions de l'espace disparaissent du problème ?

#### Solution
La modélisation unidimensionnelle selon $x$ repose sur les hypothèses suivantes.

- Les deux dimensions latérales de la paroi sont grandes devant son épaisseur $L$ (plaque « infinie »). Loin des bords, les températures imposées sur chaque face étant uniformes, on admet l'invariance par translation selon $y$ et $z$. Ainsi, la température est uniforme dans tout plan parallèle à la paroi, donc $T = T(x,t)$.
- Le matériau est homogène et isotrope, de conductivité thermique $\lambda$ uniforme.
- Le transfert thermique se fait uniquement par conduction selon $x$ (pas d'effet de bord, pas de source interne).

### Q2
> [!INDICATION]
> En régime stationnaire, quelle dérivée de l'équation (1) s'annule ? Que reste-t-il à intégrer ?

#### Solution
En régime permanent, $\partial T/\partial t = 0$. Comme $\lambda/(\rho c_p)>0$, l'équation (1) se réduit à

$$
\frac{\mathrm{d}^2 T}{\mathrm{d}x^2}=0.
$$

La dérivée $\mathrm{d}T/\mathrm{d}x$ est constante, égale à $A$. Une seconde intégration donne

$$
\boxed{T(x)=Ax+B}.
$$

### Q3
> [!INDICATION]
> Écrire les deux conditions aux limites pour déterminer les constantes de Q2.

#### Solution
Les conditions aux limites $T(0) = T_{\text{int}}$ et $T(L) = T_{\text{ext}}$ donnent

$$
\begin{aligned}
B &= T_{\text{int}},\\
A &= \frac{T_{\text{ext}}-T_{\text{int}}}{L}.
\end{aligned}
$$

$$
\boxed{T(x) = T_{\text{int}} + \left(T_{\text{ext}} - T_{\text{int}}\right)\frac{x}{L}}
$$

> [!METHODE]
> Vérifier les deux extrémités du profil affine. Ici la température doit décroître de $20\,^\circ\mathrm{C}$ à $5\,^\circ\mathrm{C}$ quand $x$ augmente.

### Q4
> [!INDICATION]
> Penser à l'analogie avec la loi d'Ohm. À écart de température fixé, que signifie une grande résistance ?

> [!INDICATION]
> Dériver le profil de Q3 et calculer le flux de la densité de courant thermique à travers la section orientée vers l'extérieur.

#### Solution
La **résistance thermique** est l'analogue thermique de la résistance électrique. C'est le rapport de l'écart de température $\Delta T=T_{\text{int}}-T_{\text{ext}}$ au flux thermique $\Phi$ traversant la paroi. Plus elle est grande, moins la paroi laisse passer de chaleur à écart de température fixé.

D'après Q3 et la loi de Fourier, la densité de courant thermique est uniforme sur la section. En orientant celle-ci selon $+\vec e_x$, on obtient

$$
\begin{aligned}
\Phi &= -\lambda S\,\frac{\mathrm{d}T}{\mathrm{d}x}\\
&= \frac{\lambda S}{L}\left(T_{\text{int}}-T_{\text{ext}}\right).
\end{aligned}
$$

Il vient donc

$$
\boxed{R_{\text{th}} = \frac{\Delta T}{\Phi} = \frac{L}{\lambda S}}.
$$

> [!PIEGE]
> Le gradient est négatif et le flux vers l'extérieur positif. Le signe moins de la loi de Fourier est essentiel.

### Q5
> [!INDICATION]
> Isoler l'épaisseur dans la résistance de Q4 en gardant la surface du panneau.

#### Solution
Pour $S=1{,}0\,\mathrm{m^2}$ et $R_{\text{th}}=3{,}2\,\mathrm{K\,W^{-1}}$, on trouve

$$
\begin{aligned}
L &= R_{\text{th}}\,\lambda S\\
&= 3{,}2\times 3{,}7\times 10^{-2}\times 1{,}0\,\mathrm m\\
&= 0{,}1184\,\mathrm m.
\end{aligned}
$$

Il faut donc une épaisseur d'environ **12 cm**.

> [!PIEGE]
> La résistance du panneau s'exprime en $\mathrm{K\,W^{-1}}$. Le code Python 1 étudie ensuite une épaisseur fixée à $10\,\mathrm{cm}$ par sa ligne 8.

**I.2 — Étude numérique du régime transitoire**

### Q6
> [!INDICATION]
> Les deux extrémités de l'intervalle $[0,L]$ font partie des $N_x$ points. Combien y a-t-il de pas entre elles ?

#### Solution
Les $N_x$ points régulièrement espacés sur $[0,L]$ définissent $N_x-1$ intervalles. Le pas spatial est

$$
\boxed{\mathrm{d}x = \frac{L}{N_x-1}}.
$$

Comme $x_0=0$, l'abscisse du point d'indice $i$ pour $0\leq i\leq N_x-1$ est

$$
\boxed{x_i = i\,\mathrm{d}x}.
$$

### Q7
> [!INDICATION]
> À date fixée, écrire la différence avant qui approche la dérivée spatiale au point $i$, puis au point $i+1$.

> [!INDICATION]
> Appliquer la même opération aux deux quotients obtenus.

#### Solution
Notons $D_i^n=(T_{i+1}^n-T_i^n)/\mathrm{d}x$ la différence avant approchant la dérivée spatiale en $(x_i,t_n)$. En appliquant de nouveau la différence avant, pour $0\le i\le N_x-3$, on obtient

$$
\begin{aligned}
\frac{\partial^2 T}{\partial x^2}(x_i,t_n)
&\simeq \frac{D_{i+1}^n-D_i^n}{\mathrm{d}x}\\
&= \frac{(T_{i+2}^n-T_{i+1}^n)-(T_{i+1}^n-T_i^n)}{(\mathrm{d}x)^2}\\
&= \boxed{\frac{T_{i+2}^n-2T_{i+1}^n+T_i^n}{(\mathrm{d}x)^2}}.
\end{aligned}
$$

> [!PIEGE]
> Les deux différences sont prises vers les indices croissants. Le schéma centré sur $i$ ne sera introduit qu'après la Q8.

### Q8
> [!INDICATION]
> Dans l'équation (2), remplacer la dérivée temporelle par la différence avant et la dérivée spatiale seconde par le résultat de Q7. Isoler la température à la date suivante.

#### Solution
L'équation (2) discrétisée s'écrit

$$
\frac{T_i^{n+1}-T_i^n}{\mathrm{d}t}
=k_{\text{th}}\frac{T_{i+2}^n-2T_{i+1}^n+T_i^n}{(\mathrm{d}x)^2}.
$$

En multipliant par $\mathrm{d}t$ et en isolant $T_i^{n+1}$, on trouve

$$
\boxed{T_i^{n+1}=T_i^n+K\left(T_{i+2}^n-2T_{i+1}^n+T_i^n\right)}
$$

avec

$$
\boxed{K=\frac{k_{\text{th}}\,\mathrm{d}t}{(\mathrm{d}x)^2}}.
$$

La diffusivité $k_{\text{th}}=\lambda/(\rho c_p)$ s'exprime en $\mathrm{m^2\,s^{-1}}$, donc $K$ est sans dimension.

> [!METHODE]
> Le code Python 1 conserve ce même coefficient $K$ mais adopte la relation (3) admise, centrée sur $i$. C'est un **schéma explicite**. La température au pas $n+1$ se calcule uniquement à partir des valeurs au pas $n$.

### Q9
> [!INDICATION]
> Transcrire le pas de Q6 avec les noms des variables du code Python 1.

#### Solution
À la ligne 21, on écrit

```python
dx = L / (Nx - 1)
```

### Q10
> [!INDICATION]
> Repérer la variable de la ligne 7 et traduire le coefficient obtenu en Q8.

#### Solution
À la ligne 24, on écrit

```python
K = kth * dt / dx**2
```

> [!METHODE]
> Avec les paramètres du code, on a $\mathrm{d}t=9\,600\,\mathrm s$ et $\mathrm{d}x=0{,}025\,\mathrm m$. On retrouve $K\simeq 0{,}291$.

### Q11
> [!INDICATION]
> Dans `T[i, n]`, quel indice repère la position ? Consulter l'exemple de modification d'une ligne dans l'annexe.

#### Solution
La première ligne correspond à $x=0$. Il faut y imposer la température intérieure à toutes les dates, y compris à $t=0$. La ligne 28 est donc

```python
T[0, :] = Tint
```

La dernière ligne reste à `Text`, valeur déjà affectée à tout le tableau à la ligne 27.

### Q12
> [!INDICATION]
> Pour quels indices les deux voisins de la relation (3) existent-ils ? Tenir compte de la borne exclue de `range`.

#### Solution
La relation (3) fait intervenir $T_{i-1}^n$ et $T_{i+1}^n$. Elle ne s'applique qu'aux points **intérieurs**, d'indices $1$ à $N_x-2$ inclus. La ligne 32 s'écrit donc

```python
for i in range(1, Nx - 1):
```

> [!PIEGE]
> En Python, `T[-1, n]` désigne la dernière ligne. Un départ à l'indice zéro introduirait un voisin fictif de l'autre côté du panneau.

### Q13
> [!INDICATION]
> Traduire la relation (3) dans le tableau à deux indices. À quelle colonne appartiennent les trois températures utilisées pour le calcul ?

#### Solution
À la ligne 33, les trois températures du membre de droite sont lues dans la colonne `n`. On écrit le résultat dans la colonne suivante.

```python
T[i, n + 1] = (1 - 2*K) * T[i, n] + K * (T[i + 1, n] + T[i - 1, n])
```

> [!METHODE]
> Si les trois températures sont égales, la valeur calculée doit être la même. Les coefficients de la relation (3) ont bien pour somme $1$.

### Q14
> [!INDICATION]
> Repérer le profil initial de la figure 5, puis suivre le réchauffement en un même point intérieur, par exemple au milieu du panneau.

#### Solution
À $t=0$, l'isolant est à $T_{\text{ext}}$ partout sauf en $x=0$ où $T=T_{\text{int}}$. C'est la courbe à points ronds de la figure 5, repérée par $t_3$.

L'isolant se réchauffe. À $x=5\,\mathrm{cm}$, on lit ensuite environ $7{,}3\,^\circ\mathrm{C}$ sur la courbe à croix et $10{,}8\,^\circ\mathrm{C}$ sur la courbe en tirets. Ainsi, avec les étiquettes de la figure,

$$
\boxed{t_3<t_1<t_2}.
$$

> [!PIEGE]
> La légende de la figure 5 emploie les indices 1, 2 et 3 comme étiquettes de courbes. Ils n'ont pas ici le sens chronologique des indices du maillage de la figure 3.

### Q15
> [!INDICATION]
> Comparer la forme du dernier profil à celle obtenue en Q2. Quelle température prévoit la Q3 à mi-épaisseur ?

#### Solution
D'après Q2, le profil stationnaire est affine. À $t_2$, la courbe en tirets de la figure 5 est proche de la droite joignant les températures imposées aux deux faces. Sa faible courbure traduit, d'après l'équation (1), une évolution lente de la température.

Le régime permanent est donc **approché**. Il subsiste au centre un écart d'environ $1{,}7\,^\circ\mathrm{C}$ entre les $12{,}5\,^\circ\mathrm{C}$ prévus par Q3 et les $10{,}8\,^\circ\mathrm{C}$ lus sur la figure.

> [!METHODE]
> Pour vérifier le mot « pratiquement », comparer les températures à l'intérieur de la plaque. Les deux extrémités sont déjà à leur valeur définitive dès le début de la simulation.

## Partie II — Étude des performances acoustiques

On relie la surpression à la vitesse de l'air pour chaque sens de propagation. On pourra ainsi calculer le mouvement de la paroi et comparer l'affaiblissement prévu aux mesures de la figure 8.

**II.1 — Modélisation de la propagation des ondes acoustiques**

### Q16
> [!INDICATION]
> Comparer chaque perturbation à une grandeur caractéristique de même dimension. Quelle vitesse sert de référence lorsque l'air est initialement au repos ?

#### Solution
La surpression et la variation de masse volumique sont petites devant les valeurs au repos. La vitesse vibratoire est petite devant la célérité du son. On suppose donc

$$
\boxed{\begin{aligned}
|P_1| &\ll P_a,\\
|\rho_1| &\ll \rho_a,\\
|v_1| &\ll c.
\end{aligned}}
$$

Ces inégalités permettent de négliger les produits de perturbations lors de la linéarisation des équations.

### Q17
> [!INDICATION]
> Quelle est la dimension de la compressibilité isentropique d'après sa définition ?

> [!INDICATION]
> Exprimer la dimension de $\rho_a^\alpha\chi_S^\beta$ en fonction de la masse, de la longueur et du temps, puis identifier les exposants.

#### Solution
La compressibilité $\chi_S$ est homogène à l'inverse d'une pression. En notant $\mathsf M$, $\mathsf L$ et $\mathsf T$ les dimensions de masse, de longueur et de temps, on obtient

$$
\begin{aligned}
\left[\rho_a\right] &= \mathsf M\,\mathsf L^{-3},\\
\left[\chi_S\right] &= \mathsf M^{-1}\mathsf L\,\mathsf T^2,\\
\left[\rho_a^\alpha\chi_S^\beta\right] &= \mathsf M^{\alpha-\beta}\mathsf L^{-3\alpha+\beta}\mathsf T^{2\beta}.
\end{aligned}
$$

L'identification avec $[c]=\mathsf L\,\mathsf T^{-1}$ impose

$$
\begin{cases}
\alpha-\beta=0,\\
-3\alpha+\beta=1,\\
2\beta=-1.
\end{cases}
$$

On trouve $\boxed{\alpha=\beta=-1/2}$. La forme imposée par l'énoncé donne alors

$$
\boxed{c = \frac{1}{\sqrt{\rho_a\,\chi_S}}}.
$$

> [!METHODE]
> Une analyse dimensionnelle fixe les exposants. Un éventuel facteur numérique sans dimension ne peut être déterminé que par une autre information, ici la forme admise de $c$.

### Q18
> [!INDICATION]
> Utiliser le résultat de Q17 pour former un produit homogène à une pression, puis diviser par une vitesse.

#### Solution
D'après Q17, $\rho_a c^2=1/\chi_S$ est homogène à une pression. En divisant par $c$, on voit que $\rho_a c$ est homogène à un rapport pression sur vitesse. L'unité commune est

$$
\boxed{\mathrm{Pa\,s\,m^{-1}}=\mathrm{kg\,m^{-2}\,s^{-1}}}.
$$

### Q19
> [!INDICATION]
> Pour chacun des arguments $t-x/c$ et $t+x/c$, déterminer le sens de propagation et choisir le signe correspondant dans l'équation (5).

#### Solution
D'après (5), $P_i=+\rho_a c\,v_i$ pour l'onde directe d'argument $t-x/c$ et $P_r=-\rho_a c\,v_r$ pour l'onde rétrograde d'argument $t+x/c$. L'air étant initialement au repos, $v(x,t)=v_1(x,t)$. La somme des deux vitesses donne

$$
\boxed{v_1(x,t) = \frac{1}{\rho_a c}\left[P_i\!\left(t - \frac{x}{c}\right) - P_r\!\left(t + \frac{x}{c}\right)\right]}.
$$

> [!PIEGE]
> La relation (5) s'applique séparément à chaque onde progressive. La superposition des deux ondes n'a généralement pas pour impédance $\rho_a c$.

**II.2 — Réflexion et transmission des ondes acoustiques**

### Q20
> [!INDICATION]
> Suivre un point de phase constante pour chacune des deux ondes.

> [!INDICATION]
> Distinguer le signe devant $kx$ du signe qui relie la vitesse à la surpression.

#### Solution
L'onde réfléchie se propage vers les $x$ décroissants. À phase $\omega t+kx$ constante, on a $\mathrm{d}x/\mathrm{d}t=-\omega/k=-c$. L'équation (5) donne donc $\underline v_r=-\underline P_r/Z$, soit

$$
\boxed{\underline v_r(x,t)=-\frac{\underline r P_0}{Z}\exp\!\left[\mathrm i(\omega t+kx)\right]}.
$$

L'onde transmise se propage vers les $x$ croissants. À phase $\omega t-kx$ constante, on a $\mathrm{d}x/\mathrm{d}t=+\omega/k=+c$. Cette fois, $\underline v_t=+\underline P_t/Z$, soit

$$
\boxed{\underline v_t(x,t)=\frac{\underline t P_0}{Z}\exp\!\left[\mathrm i(\omega t-kx)\right]}.
$$

> [!METHODE]
> Les coefficients $\underline r$ et $\underline t$ sont complexes. Leur argument tient compte du déphasage éventuel par rapport à l'onde incidente.

### Q21
> [!INDICATION]
> Repérer les ondes présentes à gauche de la plaque sur la figure 6. Additionner leurs contributions pour chaque grandeur.

#### Solution
Dans le milieu 1, les ondes incidente et réfléchie se superposent. À chaque position et à chaque instant,

$$
\boxed{\begin{aligned}
\underline P_1(x,t)&=\underline P_i(x,t)+\underline P_r(x,t),\\
\underline v_1(x,t)&=\underline v_i(x,t)+\underline v_r(x,t).
\end{aligned}}
$$

> [!PIEGE]
> Le signe moins associé au sens de propagation est déjà inclus dans l'expression de $\underline v_r$ obtenue en Q20.

### Q22
> [!INDICATION]
> Isoler la plaque entière. Quel est le sens de la force de pression exercée sur chacune des faces ?

> [!INDICATION]
> Relier la vitesse de la plaque à celle de l'air sur sa face droite et utiliser $m=\sigma S$.

#### Solution
Sur l'axe $x$, la force de pression de l'air de gauche vaut $S(P_a+P_1)$ et celle de l'air de droite vaut $-S(P_a+P_2)$. Les contributions de la pression au repos se compensent. La plaque est imperméable, donc sa vitesse est celle de l'air à son contact, soit $v_2(0,t)$ au premier ordre.

Pour une masse $m=\sigma S$, la deuxième loi de Newton projetée sur $x$ donne, en notation complexe,

$$
\sigma S\,\frac{\mathrm d\underline v_2}{\mathrm dt}(0,t)
=S\bigl(\underline P_1(0,t)-\underline P_2(0,t)\bigr).
$$

Après division par $S$,

$$
\boxed{\sigma\,\frac{\mathrm d\underline v_2}{\mathrm dt}(0,t)
=\underline P_1(0,t)-\underline P_2(0,t)}.
$$

En utilisant Q21 et le fait que seule l'onde transmise existe dans le milieu 2, on retrouve l'équation (6).

$$
\boxed{\sigma\,\frac{\mathrm d\underline v_t}{\mathrm dt}(0,t)
=\underline P_i(0,t)+\underline P_r(0,t)-\underline P_t(0,t)}.
$$

> [!METHODE]
> Une différence de pression peut accélérer la paroi. Imposer l'égalité des pressions sur ses deux faces reviendrait à annuler cette accélération.

### Q23
> [!INDICATION]
> Évaluer les ondes en $x=0$. Quel facteur apparaît en dérivant l'exponentielle temporelle ?

#### Solution
En $x=0$, toutes les ondes ont le facteur commun $P_0\exp(\mathrm i\omega t)$. La vitesse transmise vaut ce facteur multiplié par $\underline t/Z$. Sa dérivée temporelle s'obtient en la multipliant par $\mathrm i\omega$. En simplifiant (6) par le facteur commun, on trouve

$$
\mathrm i\omega\sigma\,\frac{\underline t}{Z}=1+\underline r-\underline t.
$$

En regroupant les termes en $\underline t$, on obtient la relation (7).

$$
\boxed{\underline t\left(1+\mathrm i\frac{\omega\sigma}{Z}\right)=1+\underline r}.
$$

### Q24
> [!INDICATION]
> Reprendre les vitesses de Q20 en $x=0$ et simplifier leur relation de continuité par le facteur commun.

#### Solution
En $x=0$, la continuité de la vitesse s'écrit

$$
\frac{P_0}{Z}\exp(\mathrm i\omega t)(1-\underline r)
=\frac{P_0}{Z}\exp(\mathrm i\omega t)\,\underline t.
$$

Le signe moins provient de la vitesse de l'onde réfléchie. Il vient donc

$$
\boxed{1-\underline r=\underline t}.
$$

### Q25
> [!INDICATION]
> Éliminer le coefficient de réflexion entre (7) et (8), puis ramener le terme constant du dénominateur à l'unité.

#### Solution
D'après (8), $\underline r=1-\underline t$. En reportant dans (7), on obtient

$$
\begin{aligned}
\underline t\left(1+\mathrm i\frac{\omega\sigma}{Z}\right)&=2-\underline t,\\
\underline t\left(2+\mathrm i\frac{\omega\sigma}{Z}\right)&=2.
\end{aligned}
$$

En posant $\omega_c=2Z/\sigma$, on trouve

$$
\boxed{\underline t = \frac{2Z}{2Z+\mathrm i\sigma\omega}
=\frac{1}{1+\mathrm i\omega/\omega_c}}.
$$

> [!METHODE]
> Vérifier la limite d'une paroi de masse surfacique négligeable. Lorsque $\sigma$ tend vers zéro, $\underline t$ tend vers 1 et $\underline r$ vers 0.

### Q26
> [!INDICATION]
> Calculer le module au carré du coefficient de Q25, puis utiliser la définition de l'indice d'affaiblissement.

> [!INDICATION]
> Remplacer la pulsation par son expression en fonction de la fréquence. Comment évolue la fraction de puissance transmise ?

#### Solution
Les deux milieux étant de même nature, le rapport des puissances transmise et incidente vaut

$$
\frac{I_t}{I_i}=|\underline t|^2=\frac{1}{1+(\omega/\omega_c)^2}.
$$

Comme $\omega=2\pi f$ et $\omega_c=2Z/\sigma$, l'indice d'affaiblissement en décibels est

$$
\boxed{R_{\mathrm{dB}}(f)=10\log_{10}\!\left[1+\left(\frac{\pi\sigma f}{Z}\right)^2\right]}.
$$

Cet indice croît avec $f$ pour $f\geq 0$. La fraction de puissance transmise décroît donc avec la fréquence. **La paroi transmet mieux les basses fréquences.**

> [!PIEGE]
> L'affaiblissement utilise le rapport $I_i/I_t$. Aux basses fréquences, $|\underline t|^2$ tend vers 1 et l'affaiblissement tend vers $0\,\mathrm{dB}$.

**II.3 — Analyse des résultats expérimentaux**

### Q27
> [!INDICATION]
> Consulter l'exemple d'extraction d'une colonne dans l'annexe. Quel indice est fixé dans `data[:, j]` ?

#### Solution
Dans `data[:, j]`, les deux-points sélectionnent toutes les lignes et `j` désigne la colonne, les indices commençant à zéro. Le code Python 2 extrait ainsi trois tableaux de même longueur.

- Ligne 5, `f = data[:, 0]` extrait les fréquences.
- Ligne 6, `Ie = data[:, 1]` extrait les intensités émises.
- Ligne 7, `Ir = data[:, 2]` extrait les intensités reçues après transmission.

### Q28
> [!INDICATION]
> Identifier les tableaux qui correspondent à $I_i$ et $I_t$. Quelle fonction de l'annexe calcule un logarithme décimal ?

#### Solution
La division de `Ie` par `Ir` puis le logarithme décimal s'effectuent terme à terme. À la ligne 9, on écrit

```python
RdB = 10 * np.log10(Ie / Ir)
```

> [!PIEGE]
> Dans le code, `Ir` désigne ce que mesure le récepteur dans le milieu 2. Il s'agit bien de l'intensité transmise.

### Q29
> [!INDICATION]
> Lire l'ordonnée aux deux extrémités de la figure 8. Comparer le sens de variation à celui obtenu en Q26.

#### Solution
**Non.** Quand la fréquence passe de $400$ à $4\,000\,\mathrm{Hz}$, l'indice d'affaiblissement de la figure 8 décroît d'environ $3{,}3$ à $1{,}2\,\mathrm{dB}$. Le modèle de Q26 prévoit au contraire un indice croissant. Il ne reproduit donc pas la tendance expérimentale sur cette plage de fréquences.

## Partie III — Étude de la fabrication du Kairlin®

On distingue les fibres de lin du PLA par transmission de la lumière. Leurs proportions serviront au calcul de l'énergie grise, après l'étude de la durée de polymérisation.

**III.1 — Étude macroscopique du matériau**

### Q30
> [!INDICATION]
> Sur les deux courbes de la figure 10, relever les transmittances à chacune des deux longueurs d'onde proposées. Attention aux échelles des ordonnées.

> [!INDICATION]
> Comparer les intensités transmises par les deux constituants pour un même éclairement incident.

#### Solution
À $300\,\mathrm{nm}$, la figure 10 donne une transmittance d'environ $89\,\%$ pour le PLA et $1\,\%$ pour le lin. À $700\,\mathrm{nm}$, on lit respectivement environ $91\,\%$ et $3{,}5\,\%$.

Le PLA transmet presque autant de lumière dans les deux cas, tandis que le lin en transmet nettement moins à $300\,\mathrm{nm}$. Le rapport des intensités transmises par le PLA et par le lin vaut environ $89$ à cette longueur d'onde, contre $26$ à $700\,\mathrm{nm}$. On choisit donc **la source à 300 nm**.

**L'élément le plus sombre est celui de transmittance la plus faible**, donc la fibre de lin.

> [!PIEGE]
> Le graphique du PLA contient aussi une petite courbe d'absorbance. Seule la courbe principale donne la transmittance du PLA en pourcentage.

### Q31
> [!INDICATION]
> Reprendre la signature de la ligne 4. Examiner en particulier le cas où la valeur du pixel est égale au seuil.

#### Solution
Le test est strict. Un pixel de valeur égale au seuil devient noir.

```python
def seuil(Vpixel: int, Vseuil: int = 100) -> int:
    if Vpixel > Vseuil:
        return 255            # pixel blanc
    else:
        return 0              # pixel noir
```

> [!METHODE]
> L'appel `seuil(image[i, j])` utilise la valeur par défaut 100. On peut aussi tester un autre seuil en passant un second argument.

### Q32
> [!INDICATION]
> Combien de pixels contient chacune des lignes du tableau ?

#### Solution
À la ligne 15, le nombre de pixels est le produit des deux dimensions de l'image.

```python
nb_pixels = nb_lignes * nb_colonnes
```

### Q33
> [!INDICATION]
> La ligne 20 fournit déjà le résultat du seuillage. Dans quelle case du tableau faut-il l'écrire ?

#### Solution
À la ligne 21, on remplace le pixel courant dans le tableau reçu en argument.

```python
image[i, j] = valeur
```

> [!PIEGE]
> La fonction modifie l'image en place. Pour conserver les niveaux de gris d'origine, il faudrait lui transmettre une copie du tableau.

### Q34
> [!INDICATION]
> Si l'image contient $N_b$ pixels blancs, quelle est la somme des valeurs de tous les pixels après seuillage ?

#### Solution
Chaque pixel noir contribue pour 0 et chaque pixel blanc pour 255. La somme vaut donc $255\,N_b$, où $N_b$ est le nombre de pixels blancs. La ligne 23 s'écrit

```python
Pourcentage = 100 * somme / (255 * nb_pixels)
```

> [!METHODE]
> Sur une image toute blanche, le résultat doit être 100. D'après Q30, les pixels blancs correspondent au PLA. Pour obtenir la teneur en lin, on prend le complément à 100 du pourcentage renvoyé.

### Q35
> [!INDICATION]
> Compter les appels à `seuil` dans les deux boucles imbriquées. Quel est le coût d'un appel ?

#### Solution
Le code balaie chaque pixel une seule fois et lui applique `seuil`, qui s'exécute en temps constant. Le nombre d'itérations est exactement `nb_lignes * nb_colonnes`. Les autres opérations de chaque itération ont aussi un coût constant. Le temps d'exécution est donc **linéaire en nombre de pixels**, d'ordre

$$
\boxed{\Theta\!\left(\mathtt{nb\_lignes}\times\mathtt{nb\_colonnes}\right)}.
$$

### Q36
> [!INDICATION]
> Assimiler les fractions de surface mesurées sur une coupe représentative aux fractions de volume. Appliquer ensuite la relation entre masse, masse volumique et volume à chaque constituant.

#### Solution
On suppose la coupe représentative du composite et on assimile la fraction surfacique de lin à sa fraction volumique. Pour $V=1{,}0\,\mathrm{m^3}$, les fibres occupent $0{,}42\,\mathrm{m^3}$ et le PLA $0{,}58\,\mathrm{m^3}$. Les masses sont donc

$$
\begin{aligned}
m_{\text{fibres}} &= \rho_{\text{lin}}\times 0{,}42\,V\\
&= 1{,}4\times 10^3\times 0{,}42\,\mathrm{kg}\\
&= \boxed{588\,\mathrm{kg}},\\
m_{\text{PLA}} &= \rho_{\text{PLA}}\times 0{,}58\,V\\
&= 1{,}2\times 10^3\times 0{,}58\,\mathrm{kg}\\
&= \boxed{696\,\mathrm{kg}}.
\end{aligned}
$$

À deux chiffres significatifs, on obtient environ **590 kg de lin et 700 kg de PLA**.

> [!METHODE]
> La masse totale vaut $1\,284\,\mathrm{kg}$ pour un mètre cube, en accord avec la masse volumique de $1{,}3\times10^3\,\mathrm{kg\,m^{-3}}$ indiquée en partie I.

**III.2 — Étude de la fabrication du polymère**

### Q37
> [!INDICATION]
> Quelle concentration reste constante à l'équilibre ? Écrire l'équation satisfaite par l'écart à cette concentration.

> [!INDICATION]
> Résoudre l'équation homogène du premier ordre en utilisant la concentration initiale en lactide.

#### Solution
Posons $u(t)=[M](t)-[M]_{\text{éq}}$. La concentration d'équilibre étant constante, l'équation (10) devient

$$
u'(t)=-k\,u(t).
$$

La solution vérifiant $u(0)=[M]_0-[M]_{\text{éq}}$ est $u(t)=u(0)\exp(-kt)$. On en déduit

$$
\boxed{[M](t)=[M]_{\text{éq}}+\bigl([M]_0-[M]_{\text{éq}}\bigr)\exp(-kt)}.
$$

> [!METHODE]
> Contrôler la valeur initiale et la limite à temps long. Comme $k>0$, l'exponentielle passe de 1 à 0 et $[M](t)$ tend vers $[M]_{\text{éq}}$.

### Q38
> [!INDICATION]
> Traduire la conversion demandée en une valeur de $X(t_{95})$. Isoler l'exponentielle avant de prendre le logarithme.

> [!INDICATION]
> Comparer la conversion demandée à la limite de $X(t)$ lorsque $t$ tend vers l'infini.

#### Solution
Posons $a=[M]_{\text{éq}}/[M]_0$. L'expression du taux de conversion donne

$$
\begin{aligned}
0{,}95&=(1-a)\left(1-\exp(-kt_{95})\right),\\
\exp(-kt_{95})&=\frac{0{,}05-a}{1-a}.
\end{aligned}
$$

La conversion limite vaut $1-a$. Pour atteindre $95\,\%$ en un temps fini, il faut donc $a<0{,}05$. Sous cette condition, le logarithme népérien donne

$$
\boxed{t_{95}=\frac{1}{k}\ln\!\left(
\frac{1-[M]_{\text{éq}}/[M]_0}{0{,}05-[M]_{\text{éq}}/[M]_0}
\right)}.
$$

> [!PIEGE]
> Si $a=0{,}05$, la conversion tend vers $95\,\%$ sans l'atteindre en temps fini. Pour $a>0{,}05$, la conversion limite est inférieure à la valeur visée.

### Q39
> [!INDICATION]
> Utiliser les constantes de l'équation (10). Dans quelle unité est obtenue la durée ? Repérer ensuite le niveau $X=0{,}95$ sur la figure 12.

#### Solution
Avec $[M]_0=1{,}2\,\mathrm{mol\,L^{-1}}$ et $[M]_{\text{éq}}=1{,}8\times10^{-2}\,\mathrm{mol\,L^{-1}}$, on trouve $a=0{,}015$. La condition de Q38 est remplie. Pour $k=4{,}6\times10^{-5}\,\mathrm{s^{-1}}$,

$$
\begin{aligned}
t_{95}&=\frac{1}{4{,}6\times10^{-5}}\ln\!\left(\frac{0{,}985}{0{,}035}\right)\,\mathrm s\\
&\simeq 7{,}25\times10^4\,\mathrm s\\
&\simeq \boxed{20{,}2\,\mathrm h}.
\end{aligned}
$$

**Oui**, cette durée est compatible avec la figure 12. Les points ronds indiquent une conversion proche de $0{,}95$ vers $20\,\mathrm h$. Les concentrations initiales des différentes séries ne sont pas précisées, ce qui empêche d'attribuer avec certitude une courbe à la concentration étudiée.

> [!METHODE]
> Pour convertir en heures une durée obtenue en secondes, diviser par $3\,600$. Mieux vaut conserver les chiffres de la calculatrice jusqu'à cette dernière opération.

**III.3 — Calcul de l’énergie grise volumique du Kairlin®**

### Q40
> [!INDICATION]
> Utiliser la puissance électrique du chauffe-ballon en kilowatts et la durée de chauffage donnée en heures.

#### Solution
En assimilant la dépense énergétique de la synthèse à celle du chauffage, on trouve pour les $20\,\mathrm h$ de fonctionnement

$$
\begin{aligned}
E &= P\,\Delta t\\
&= 0{,}050\,\mathrm{kW}\times20\,\mathrm h\\
&= \boxed{1{,}0\,\mathrm{kWh}}.
\end{aligned}
$$

### Q41
> [!INDICATION]
> Le volume donné est celui du mélange réactionnel. Combien de mètres cubes représente un millilitre ?

#### Solution
Le volume de mélange réactionnel est $V=50\,\mathrm{mL}=5{,}0\times10^{-5}\,\mathrm{m^3}$. L'énergie de synthèse par unité de volume vaut donc

$$
\begin{aligned}
E_{g,\text{PLA}}&=\frac{E}{V}\\
&=\frac{1{,}0}{5{,}0\times10^{-5}}\,\mathrm{kWh\,m^{-3}}\\
&=\boxed{2{,}0\times10^4\,\mathrm{kWh\,m^{-3}}}.
\end{aligned}
$$

> [!PIEGE]
> Un litre représente $10^{-3}\,\mathrm{m^3}$ et un millilitre $10^{-6}\,\mathrm{m^3}$. Il faut rapporter l'énergie au volume exprimé en mètres cubes.

### Q42
> [!INDICATION]
> Dans un mètre cube de composite, quelle énergie revient à chacun des volumes déterminés en Q36 ?

> [!INDICATION]
> Appliquer la réduction industrielle avant de situer le matériau parmi les isolants du tableau.

#### Solution
L'énergie grise volumique du composite est la moyenne des énergies grises volumiques des constituants, pondérée par leurs fractions volumiques (Q36). Pour le lin, on utilise la valeur $40\,\mathrm{kWh\,m^{-3}}$ donnée dans la question. Le tableau indique $30\,\mathrm{kWh\,m^{-3}}$ pour les fibres de lin prises comme isolant de référence.

$$
\begin{aligned}
E_{g,\text{Kairlin}} &= 0{,}42\, E_{g,\text{lin}} + 0{,}58\, E_{g,\text{PLA}}\\
&= (0{,}42\times40+0{,}58\times20\,000)\,\mathrm{kWh\,m^{-3}}\\
&= \boxed{11\,616{,}8\,\mathrm{kWh\,m^{-3}}}.
\end{aligned}
$$

En appliquant le facteur de réduction annoncé à la dépense du composite, on obtient à l'échelle industrielle

$$
\begin{aligned}
E_{g,\text{ind}}&\simeq\frac{E_{g,\text{Kairlin}}}{15}\\
&\simeq\boxed{774\,\mathrm{kWh\,m^{-3}}}.
\end{aligned}
$$

Cette valeur se situe **entre celles des polyesters et du polystyrène extrudé** (respectivement 600 et 850 en $\mathrm{kWh\,m^{-3}}$). Elle reste supérieure à celle de la laine de verre (250) et inférieure à celle de la mousse de polyuréthane (1 100).

> [!METHODE]
> La synthèse du PLA représente presque toute la dépense de laboratoire. La comparaison avec le tableau porte sur un même volume d'isolant. Elle ne compare pas des parois de même résistance thermique.

## Bilan

- **Diffusion thermique (Q1–Q15).** Déterminer le profil stationnaire donne un moyen de contrôler la simulation. Pour compléter un schéma numérique, compter les intervalles, repérer les bords imposés et distinguer les indices d'espace et de temps.
- **Acoustique (Q16–Q29).** Déterminer le sens de propagation avant de relier vitesse et surpression. La continuité de la vitesse et la différence des forces de pression donnent deux relations distinctes. Le sens de variation de l'affaiblissement suffit ici à confronter le modèle à l'expérience.
- **Composition et fabrication (Q30–Q42).** Identifier le constituant associé aux pixels blancs avant d'interpréter une proportion. Pour la cinétique, travailler sur l'écart à l'équilibre et contrôler que la conversion demandée est accessible. Pour l'énergie grise, exprimer toutes les contributions par unité de volume avant de les pondérer.
