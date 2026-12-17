# Mines-Ponts MP — Physique 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7b1f78f9583330173f57cc33db1fbceaa06b4cf5#diff-6dd5948a0db2007938ecd6c467b870f3b125604d9bde5b841c3240484a5e6b1a) |

## Présentation du sujet

Épreuve de Physique II, filière MP, session 2022 du concours commun Mines-Ponts (durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 8 pages, formulaire compris). Le problème, « À propos des araignées », comporte **trois parties indépendantes et 20 questions**, sur un thème faussement ludique mais très classique dans les notions exigées :

- **Partie I — Des araignées volantes** (Q1 à Q8) : électrostatique de l'atmosphère et des systèmes de charges. Notions mobilisées : ordre de grandeur et analyse dimensionnelle, théorème de Gauss à la surface d'un conducteur, potentiel et énergie d'interaction d'une distribution discrète de charges, équilibre et stabilité d'un système à un degré de liberté (conservation de l'énergie, petites oscillations), équation de Laplace en coordonnées polaires et effet de pointe ;
- **Partie II — Propriétés mécaniques des fils d'araignée** (Q9 à Q14) : statique et dynamique du fil élastique. Notions mobilisées : loi de Hooke et module de Young (dimension, ressort équivalent), équilibre d'un fil en V et loi de puissance, énergie élastique et conservation de l'énergie, pendule simple et tension maximale, association de ressorts en parallèle ;
- **Partie III — Produire de la musique avec des fils d'araignée** (Q15 à Q20) : ondes transverses sur une corde. Notions mobilisées : théorème de la résultante cinétique sur un élément de fil, équation de d'Alembert et célérité, ondes progressives et stationnaires, conditions aux limites, relation de dispersion d'une corde raide et inharmonicité.

**Difficulté et gestion du temps** — 3 h pour 20 questions, soit environ 9 minutes par question. Les questions de cours (Q2, Q9, Q15 à Q17) et les applications numériques directes (Q1, Q6, Q19) sont rapides. Prévoir davantage de temps pour Q3 (sommation discrète), Q4 (petites oscillations), Q7–Q8 (Laplace en polaires), Q10 (loi de puissance), Q12 (maximum de puissance) et Q20 (dispersion).

**Questions à ne pas manquer** — Q2 (Gauss au sol), Q9 (dimension de $E$), Q13 (tension maximale), Q16 (célérité), Q18 (ondes stationnaires), Q19 (régime élastique).

## Partie I — Des araignées volantes

Cette partie enchaîne un modèle d'électrostatique atmosphérique (Q1–Q2), l'étude d'un éventail de fils chargés (Q3–Q6) et l'effet de pointe (Q7–Q8).

**Rappel de cours** — Théorème de Gauss sur un cylindre à cheval sur la surface du conducteur, potentiel créé par une charge ponctuelle $V = q/(4\pi\varepsilon_0 r)$, énergie d'interaction $U = \frac{1}{2}\sum q_iV_i$, conservation de l'énergie mécanique et équation de Laplace en coordonnées polaires.

### Q1
> [!INDICATION]
> Modéliser l'araignée par une boule de diamètre de l'ordre de quelques mm et de masse volumique proche de celle de l'eau (donnée dans le formulaire).

> [!INDICATION]
> Prendre un diamètre représentatif (par exemple 4 mm), calculer le volume $\frac{4}{3}\pi r^3$ puis la masse $m_g = \rho V$.

#### Solution
Schématisation sphérique : diamètre $d \approx 4$ mm (taille annoncée 2–7 mm), rayon $r \approx 2$ mm, masse volumique $\rho \approx \rho_e = 1{,}0\times10^3$ kg/m³ :

$$m_g \approx \rho\,\frac{4}{3}\pi r^3$$

$$\boxed{m_g \approx 1{,}0\times10^3 \times \frac{4}{3}\pi \times (2\times10^{-3})^3\ \text{kg} \approx 3\times10^{-5}\ \text{kg}}$$

Pour les diamètres extrêmes de 2 et 7 mm, on obtient respectivement $4\times10^{-6}$ kg et $2\times10^{-4}$ kg.

> [!METHODE]
> Ici, $g$ est un indice dans la notation $m_g$. Le poids $m_g g$, exprimé en newtons, interviendra à la Q6. La masse varie comme le cube du diamètre choisi.

### Q2
> [!INDICATION]
> Relier le champ juste au-dessus du sol à la densité surfacique de charge du sol par le théorème de Gauss (petit cylindre à cheval sur la surface du conducteur).

> [!INDICATION]
> Calculer la différence de potentiel en intégrant le champ uniforme entre le sol et l'ionosphère. Comparer à la valeur mesurée de 360 kV.

#### Solution
On applique le théorème de Gauss à un petit cylindre à cheval sur le sol conducteur. Le champ est nul dans le sol et tangent à la paroi latérale. Sur la face supérieure, la normale sortante est dirigée vers le haut et le champ vers le bas. Pour une aire de base $S$, le flux vaut donc $-E_0S=\sigma S/\varepsilon_0$.

$$\sigma = -\varepsilon_0 E_0 \approx -8{,}9\times10^{-12}\times120\ \text{C}\cdot\text{m}^{-2}$$

$$\boxed{\sigma \approx -1\ \text{nC}\cdot\text{m}^{-2}}$$

Tension prédite par le modèle plan : $U_{\text{modèle}} = E_0z_0 = 7{,}2\ \text{MV}\approx 7\ \text{MV}$, contre 360 kV mesurés (facteur 20). Le champ moyen sur 60 km vaut $360\ \text{kV}/60\ \text{km} = 6$ V/m, contre 120 V/m au sol. Cette mesure exclut un champ uniforme et ne suffit pas à déterminer son profil avec l'altitude.

> [!PIEGE]
> Ne pas confondre le champ au sol ($E_0 = 120$ V/m) et le champ moyen sur l'épaisseur de l'atmosphère ; c'est précisément ce que la mesure de 360 kV révèle.

### Q3
> [!INDICATION]
> Les $2n$ charges sont sur un cercle de rayon $L\sin\alpha$ ; écrire la distance entre deux charges quelconques (corde du cercle) en fonction de leur écart d'indice.

> [!INDICATION]
> Pour sommer le potentiel en une charge, regrouper les points symétriques par rapport au diamètre passant par cette charge (ils sont à même distance), et isoler le point diamétralement opposé.

> [!INDICATION]
> L'énergie du système total s'obtient par $U = \frac{1}{2}\sum_i q_iV_i$ (chaque paire comptée deux fois sinon). L'équilibre sans champ extérieur minimise $U(\alpha)$.

#### Solution
Les charges $A_k$ sont aux angles $\theta_k = \pi k/n$ sur le cercle de rayon $R = L\sin\alpha$. Distance entre deux charges :

$$d_{kl} = 2L\sin\alpha\,\sin\frac{\pi|k-l|}{2n}$$

Potentiel en $A_1$ (regroupement des couples symétriques et du point opposé $A_{1+n}$ à distance $2R$) :

$$
\begin{aligned}
V &= \frac{q}{4\pi\varepsilon_0}\sum_{j=1}^{2n-1}\frac{1}{2L\sin\alpha\,\sin\frac{\pi j}{2n}}\\
&= \frac{q}{8\pi\varepsilon_0 L\sin\alpha}\left[1 + 2\sum_{k=1}^{n-1}\frac{1}{\sin\frac{\pi k}{2n}}\right].
\end{aligned}
$$

Par identification :

$$\boxed{p = 8}$$

$$\boxed{G(n) = 1 + 2\sum_{k=1}^{n-1}\frac{1}{\sin\frac{\pi k}{2n}}}$$

L'autre écriture de $G(n)-1$ dans l'énoncé se retrouve par le changement d'indice $k\mapsto n-k$, qui transforme la somme des inverses des cosinus en celle des inverses des sinus.

Vérification : $G(3) = 5 + 4/\sqrt{3} \approx 7{,}31 \approx 38/(3\sqrt{3})$, valeur donnée par l'énoncé.

En sommant les énergies $qV$ sur les $2n$ charges, on compte deux fois chaque paire. L'énergie d'interaction sans champ extérieur vaut donc

$$U = \frac{1}{2}(2n)qV$$

$$\boxed{U(\alpha) = \frac{nq^2G(n)}{8\pi\varepsilon_0 L\sin\alpha}}$$

Sans champ extérieur, l'équilibre minimise $U \propto 1/\sin\alpha$ : $\alpha_{\text{eq}} = \pi/2$, **éventail plat et horizontal**.

> [!METHODE]
> Sommation discrète de potentiels : exploiter systématiquement les symétries de la distribution (ici le cercle régulier) avant de sommer.

> [!PIEGE]
> Le facteur $\frac{1}{2}$ dans $U = \frac{1}{2}\sum q_iV_i$ évite de compter chaque paire deux fois.

### Q4
> [!INDICATION]
> Une seule coordonnée $\alpha(t)$ décrit le mouvement. Repérer le plan et le centre de la trajectoire du milieu d'un fil. En déduire l'énergie cinétique des $2n$ masses, puis dériver l'énergie mécanique en utilisant $U(\alpha)$ de Q3.

> [!INDICATION]
> Poser $\alpha = \pi/2 + \varepsilon$ et linéariser l'équation du mouvement. Que dit le signe du coefficient de $\varepsilon$ sur la stabilité de l'équilibre ?

#### Solution
À azimut fixe, le milieu de chaque fil décrit un arc de cercle de centre $S$ et de rayon $L/2$ dans un plan vertical. Sa vitesse a pour module $(L/2)|\dot\alpha|$. L'énergie cinétique totale vaut donc

$$E_c = 2n \times \frac{1}{2}m\left(\frac{L}{2}\dot\alpha\right)^2 = \frac{nmL^2}{4}\dot\alpha^2.$$

Le point $S$ est fixe et les fils sont inextensibles. Les liaisons idéales ne travaillent donc pas. En dérivant l'énergie mécanique constante $E_c+U(\alpha)$ avec le potentiel de Q3, on obtient

$$\dot\alpha\left(\frac{nmL^2}{2}\ddot\alpha-\frac{nq^2G(n)\cos\alpha}{8\pi\varepsilon_0 L\sin^2\alpha}\right)=0.$$

On simplifie par $\dot\alpha$ pendant le mouvement et on prolonge par continuité aux points de rebroussement.

$$\boxed{\ddot\alpha = \frac{q^2 G(n)\cos\alpha}{4\pi\varepsilon_0 m L^3\sin^2\alpha}}$$

On retrouve l'équilibre $\alpha_{\text{eq}} = \pi/2$. En posant $\alpha = \pi/2+\varepsilon$, on a au premier ordre $\sin\alpha \approx 1$ et $\cos\alpha \approx -\varepsilon$. Il vient

$$\ddot\varepsilon = -\frac{q^2G(n)}{4\pi\varepsilon_0mL^3}\varepsilon$$

avec $\omega^2 = \dfrac{q^2G(n)}{4\pi\varepsilon_0mL^3}$. L'équilibre est **stable** ; période :

$$\boxed{T = 2\pi\sqrt{\frac{4\pi\varepsilon_0mL^3}{q^2G(n)}}}$$

> [!METHODE]
> Pour un système conservatif à un degré de liberté, exprimer $E_c$ en fonction de $\alpha,\dot\alpha$ et $U$ en fonction de $\alpha$, puis dériver leur somme par rapport au temps. Ici, $U''(\pi/2)>0$ confirme la stabilité.

### Q5
> [!INDICATION]
> Choisir l'axe vertical vers le haut et le potentiel extérieur nul en $S$. Quelle est la cote de chaque charge ? Ajouter l'énergie due au champ terrestre à celle de Q3, puis chercher l'équilibre.

> [!INDICATION]
> Déterminer le signe de $q$ pour une force ascendante. Étudier ensuite la monotonie des deux membres de l'équation d'équilibre en isolant les termes qui dépendent de l'angle.

> [!INDICATION]
> Application numérique : isoler $|q|$ dans la condition d'équilibre avec $\alpha = 30^\circ$, $n = 3$, $G(3) \approx 38/(3\sqrt{3})$, $L = 1$ m, $E_0 = 120$ V/m.

#### Solution
Le champ $\vec E=-E_0\hat e_z$ dérive du potentiel $E_0 z$ nul en $S$. Chaque charge est à la cote $L\cos\alpha$. On ajoute à l'énergie des paires le terme extérieur de chacune des $2n$ charges, sans facteur $1/2$.

$$U_{\text{tot}}(\alpha) = \frac{nq^2G(n)}{8\pi\varepsilon_0L\sin\alpha} + 2nqE_0L\cos\alpha$$

Condition d'équilibre $dU_{\text{tot}}/d\alpha = 0$ :

$$\frac{q^2G(n)\cos\alpha}{8\pi\varepsilon_0L\sin^2\alpha} = -2qE_0L\sin\alpha$$

Pour une force ascendante dans ce champ descendant, $q=-|q|$. On en déduit

$$\boxed{\tan\alpha\,\sin^2\alpha = \frac{|q|G(n)}{16\pi\varepsilon_0E_0L^2}}$$

Sur $]0,\pi/2[$, le produit $\tan\alpha\,\sin^2\alpha$ croît strictement de zéro à l'infini.

À $k$ fixé, $\pi k/(2n)$ diminue quand $n$ augmente, donc son sinus diminue aussi sur cet intervalle. Chaque terme de la somme de Q3 augmente et un terme positif s'ajoute à chaque passage de $n$ à $n+1$. Ainsi $G(n)$ croît.

L'éventail s'ouvre donc davantage quand $|q|$ ou $n$ augmente. Il se resserre quand $L$ ou $E_0$ augmente. Numériquement, pour les six fils de longueur 1 m et $\alpha=30^\circ$, on obtient

$$|q| = \frac{16\pi\varepsilon_0 E_0 L^2\sin^3\alpha}{G(n)\cos\alpha}$$

$$|q| \approx \frac{16\pi \times 8{,}9\times10^{-12} \times 120 \times (0{,}5)^3}{7{,}3 \times 0{,}866} \approx 1{,}1\times10^{-9}\ \text{C}$$

$$\boxed{q \approx -1\ \text{nC}}$$

> [!PIEGE]
> Le signe de $q$ compte : pour soulever l'araignée, la force $q\vec E$ sur les charges doit être ascendante, donc $q < 0$ (le champ est descendant).

### Q6
> [!INDICATION]
> Distinguer les forces extérieures des répulsions entre les charges. Évaluer d'abord la force exercée par le champ terrestre sur un seul fil.

> [!INDICATION]
> Comparer la force totale au poids des plus petites araignées (Q1, diamètre 2 mm), puis le nombre de fils nécessaire au nombre observé.

#### Solution
Les répulsions entre charges sont internes au système. Le champ terrestre exerce sur les $2n$ charges une force résultante ascendante de module $F=2n|q|E_0$. Cette force est transmise à l'araignée par les fils à l'équilibre. Pour $|q|=1$ nC par fil,

$$f=|q|E_0=1{,}2\times10^{-7}\ \text{N}\approx 1\times10^{-7}\ \text{N}.$$

Les six fils de Q5 fournissent donc environ $7\times10^{-7}$ N. Pour les plus petites araignées (Q1, diamètre 2 mm), le poids est $m_g g\approx 4\times10^{-5}$ N. Au décollage, en négligeant le poids des fils, leur nombre $N$ doit vérifier

$$N > \frac{m_g g}{|q|E_0} \approx \frac{4\times10^{-5}}{1{,}2\times10^{-7}}.$$

$$\boxed{N_{\min}\approx 3\times10^{2}\ \text{fils}}$$

**Commentaire** : 30 fils donnent $F \approx 4\times10^{-6}$ N, dix fois trop peu : à $E_0 = 120$ V/m, la force électrique seule ne soulève pas l'araignée. Le décollage exige un champ très supérieur localement (effet de pointe, Q7–Q8) et/ou les courants ascendants.

### Q7
> [!INDICATION]
> Appliquer le théorème de Gauss à un petit secteur angulaire. Exprimer les composantes du champ à l'aide du gradient du formulaire.

> [!INDICATION]
> Soustraire la valeur commune du potentiel sur les deux faces avant de séparer les variables. Pour l'équation radiale, essayer un changement de variable logarithmique et examiner le comportement au sommet.

#### Solution
Dans l'air sans charge, le flux du champ électrique à travers un petit secteur cylindrique de hauteur unité, entre $r$ et $r+dr$ et entre $\theta$ et $\theta+d\theta$, est nul.

Les deux arcs ont pour longueurs $r\,d\theta$ et $(r+dr)\,d\theta$, les deux côtés radiaux pour longueur $dr$. En divisant le bilan de flux par $dr\,d\theta$, on obtient à la limite

$$\partial_r(rE_r)+\partial_\theta E_\theta=0.$$

Avec $E_r=-\partial_r V$ et $E_\theta=-\partial_\theta V/r$ d'après le gradient du formulaire, on retrouve l'équation de Laplace

$$\Delta V = \frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial V}{\partial r}\right) + \frac{1}{r^2}\frac{\partial^2 V}{\partial\theta^2} = 0$$

Pour imposer des valeurs nulles sur les deux faces, on sépare les variables dans $V-V_0=f(r)g(\theta)$. Les deux termes ci-dessous dépendent de variables différentes et sont donc constants.

$$\frac{r^2 f''+rf'}{f}=-\frac{g''}{g}=\lambda.$$

L'équation angulaire $g''+\lambda g=0$ est assortie des conditions $g(0)=g(\varphi)=0$. En multipliant par $g$ et en intégrant par parties pour une solution réelle non nulle, on trouve

$$\lambda\int_0^\varphi g^2\,d\theta=\int_0^\varphi (g')^2\,d\theta>0.$$

On pose donc $\lambda=\omega^2$ avec $\omega>0$. À un facteur près, $g(\theta)=\sin(\omega\theta)$, et $\sin(\omega\varphi)=0$ impose

$$\boxed{\omega_n=\frac{n\pi}{\varphi},\qquad n\in\mathbb N^*.}$$

L'équation radiale est $r^2 f''+rf'-\omega_n^2 f=0$. En posant $r=r_0 e^u$ avec $r_0>0$ et $F(u)=f(r_0e^u)$, on obtient $F''=r^2 f''+rf'=\omega_n^2 F$.

Les deux solutions indépendantes de l'équation radiale sont donc $r^{\omega_n}$ et $r^{-\omega_n}$. La seconde est exclue car le potentiel reste fini au sommet.

Par superposition des modes réguliers, avec $\tilde V=V_0$, on obtient

$$\boxed{V(r,\theta) = \tilde V + \sum_{n=1}^{+\infty} a_n\, r^{n\pi/\varphi}\sin\frac{n\pi\theta}{\varphi}}$$

> [!METHODE]
> Laplace en polaires + séparation : les conditions aux limites homogènes quantifient la constante de séparation ; l'équation d'Euler $r^2f''+rf'-\omega^2f=0$ a pour solutions $r^{\pm\omega}$.

### Q8
> [!INDICATION]
> Ne garder que le terme $n=1$, calculer $\vec E = -\overrightarrow{\mathrm{grad}}\,V$ en polaires (composantes $E_r = -\partial_rV$, $E_\theta = -\frac{1}{r}\partial_\theta V$) et son module.

> [!INDICATION]
> Le champ diverge en $r \to 0$ si l'exposant de $r$ dans le module est négatif : traduire en condition sur $\varphi$ et interpréter géométriquement.

#### Solution
Avec $a=a_1\ne 0$, le terme dominant donne $V \approx \tilde V + a\,r^{\pi/\varphi}\sin\frac{\pi\theta}{\varphi}$. Par le gradient en polaires,

$$E_r = -\frac{\partial V}{\partial r} = -a\frac{\pi}{\varphi}\,r^{\pi/\varphi-1}\sin\frac{\pi\theta}{\varphi}$$

$$E_\theta = -\frac{1}{r}\frac{\partial V}{\partial\theta} = -a\frac{\pi}{\varphi}\,r^{\pi/\varphi-1}\cos\frac{\pi\theta}{\varphi}$$

$$\boxed{|\vec E(M)| = \frac{\pi|a|}{\varphi}r^{\pi/\varphi-1}}$$

Divergence en $r\to0$ si $\frac{\pi}{\varphi}-1 < 0$ :

$$\boxed{\varphi > \pi}$$

L'air occupe alors un angle rentrant. L'angle du conducteur, $2\pi-\varphi$, est inférieur à $\pi$. Cette arête saillante concentre le champ électrique, c'est l'**effet de pointe**.

> [!PIEGE]
> L'angle $\varphi$ est mesuré dans l'air. Même un angle obtus du métal, par exemple $2\pi/3$, laisse à l'air un angle $4\pi/3$ qui vérifie la condition de divergence.

#### Compléments de cours — Partie I (électrostatique atmosphérique, éventail de charges, effet de pointe)

**Champ atmosphérique et modèle plan.** Au sol, par temps clair, $\vec E = -E_0\hat e_z$ avec $E_0 \approx 120$ V/m. La relation de passage à la surface du sol (Gauss) donne $\sigma = -\varepsilon_0E_0 \approx -1$ nC/m². Le modèle « condensateur plan » (champ uniforme jusqu'à l'ionosphère à $z_0 = 60$ km) prédit $U = E_0z_0 = 7{,}2$ MV, alors que la mesure donne 360 kV. La différence montre que la valeur du champ au sol ne peut pas être utilisée sur toute l'épaisseur de l'atmosphère.

**Distribution discrète de charges sur un cercle.** Pour $2n$ charges $q$ régulièrement réparties sur un cercle de rayon $R = L\sin\alpha$, la distance entre les charges d'indices $k,l$ est la corde $d_{kl} = 2R\sin(\pi|k-l|/(2n))$. Le potentiel en une charge se somme en regroupant les paires symétriques par rapport au diamètre passant par cette charge.

L'énergie totale vaut $U = \frac{1}{2}\sum_i q_iV_i = nqV$ (facteur $\frac{1}{2}$ anti-double-comptage). Ici $U(\alpha) = nq^2G(n)/(8\pi\varepsilon_0L\sin\alpha)$ avec $G(n) = 1 + 2\sum_{k=1}^{n-1}1/\sin(\pi k/(2n))$ ; sans champ extérieur, l'équilibre est l'éventail plat $\alpha = \pi/2$.

Avec le champ terrestre, l'équilibre est donné par $\tan\alpha\sin^2\alpha = |q|G(n)/(16\pi\varepsilon_0E_0L^2)$ : la répulsion ouvre l'éventail, le champ le referme.

**Petites oscillations d'un système à un degré de liberté.** Lorsque $E_c=J\dot\alpha^2/2$ avec $J$ constant, la conservation de l'énergie donne $J\ddot\alpha=-U'(\alpha)$. Au voisinage d'un minimum de courbure positive, la linéarisation donne $\omega^2=U''(\alpha_{\text{eq}})/J$.

Ici $J=nmL^2/2$, d'où $\omega^2 = q^2G(n)/(4\pi\varepsilon_0mL^3)$ et $T=2\pi/\omega$.

**Effet de pointe.** Dans un coin d'air d'angle $\varphi$, $V = \tilde V + \sum a_n r^{n\pi/\varphi}\sin(n\pi\theta/\varphi)$. Si $a_1\ne 0$, le terme $n=1$ domine près du sommet et $|\vec E| \propto r^{\pi/\varphi-1}$ diverge quand $\varphi > \pi$ : le champ est très intense au voisinage d'une pointe conductrice — c'est pourquoi les araignées décollent de préférence depuis le sommet des arbres ou un mât.

## Partie II — Propriétés mécaniques des fils d'araignée

Cette partie passe de la loi de Hooke du fil (Q9–Q11) aux applications : araignée catapulte (Q12) et pendule de Spiderman (Q13–Q14). **Rappel de cours** : loi de Hooke $\Delta\ell/\ell_0 = F/(ES_0)$, dimension d'une contrainte $[E] = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ (Pa) ; ressort équivalent $k = ES_0/\ell_0$ ; équilibre d'un point soumis à deux tensions et un poids ; conservation de l'énergie mécanique du pendule ($T = 3mg$ au plus bas) ; ressorts en parallèle $k_{\text{eq}} = \sum k_i$.

### Q9
> [!INDICATION]
> Quelle est la dimension de l'allongement relatif ? Comparer ensuite la relation entre force et allongement à la loi d'un ressort.

#### Solution
Dans la loi de Hooke, $\Delta\ell/\ell_0=F/(ES_0)$ est sans dimension. Il vient $[E]=[F]/[S_0]$.

$$\boxed{[E] = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}}$$

Le module de Young a la dimension d'une pression. Il s'exprime en pascals ($1\ \text{Pa}=1\ \text{N}\cdot\text{m}^{-2}$).

On identifie ensuite $F=(ES_0/\ell_0)\Delta\ell$ à $F=k\Delta\ell$, d'où

$$\boxed{k = \frac{ES_0}{\ell_0}}$$

### Q10
> [!INDICATION]
> Appeler $\beta$ l'angle de chaque segment avec l'horizontale. Exprimer la longueur $\ell$ d'un segment par le théorème de Pythagore, puis l'allongement total et $\sin\beta$. Projeter les forces sur la verticale en $C$.

> [!INDICATION]
> Pour $h\ll\ell_0$, développer $\ell$ à l'ordre 2 en $h/\ell_0$. Éliminer la tension entre la loi de Hooke et la condition d'équilibre.

#### Solution
$\ell = \sqrt{(\ell_0/2)^2 + h^2} \approx \dfrac{\ell_0}{2} + \dfrac{h^2}{\ell_0}$, donc $\Delta\ell=2\ell-\ell_0 \approx \dfrac{2h^2}{\ell_0}$ et $\sin\beta=h/\ell \approx \dfrac{2h}{\ell_0}$.

La tension vaut $T=ES_0\Delta\ell/\ell_0\approx 2ES_0 h^2/\ell_0^2$. Les composantes horizontales des tensions se compensent. L'équilibre vertical impose $2T\sin\beta=mg$, d'où

$$8ES_0\frac{h^3}{\ell_0^3} \approx mg$$

$$\boxed{h \approx \left(\frac{mg\ell_0^3}{8ES_0}\right)^{1/3}}$$

On obtient la **loi de puissance $h\propto m^{1/3}$**.

> [!METHODE]
> Fil en V chargé en son milieu : poser la géométrie exacte, développer au premier ordre non trivial en $h$ (ici l'ordre 2), puis éliminer la tension entre Hooke et l'équilibre statique. La loi de puissance naît de l'exposant 3.

> [!PIEGE]
> Ne pas écrire $T = mg/2$ : la tension dépend de $h$ via la géométrie, c'est tout le problème.

### Q11
> [!INDICATION]
> Prendre le logarithme de la loi de Q10 en utilisant les unités de référence des axes de la figure 5. Comparer la pente attendue à celle que donnent deux points éloignés de la droite.

> [!INDICATION]
> À l'abscisse zéro, la masse vaut 1 mg. Multiplier l'ordonnée correspondante par trois pour retrouver le cube de la hauteur en centimètres à l'aide de la figure 9. Remonter à $k$ puis à $E$.

#### Solution
Avec $k=ES_0/\ell_0$ (Q9), la loi de Q10 s'écrit $h^3 \approx mg\ell_0^2/(8k)$. Pour lire la figure 5, on pose $m_0=1\ \text{mg}$ et $h_0=1\ \text{cm}$. En coordonnées $x=\ln(m/m_0)$ et $y=\ln(h/h_0)$, on attend une droite

$$y \approx \frac{x}{3}+b,$$

$$b=\frac{1}{3}\ln\left(\frac{m_0g\ell_0^2}{8kh_0^3}\right).$$

Les points sont alignés. On lit environ $(0\,;\,-0{,}31)$ et $(3\,;\,0{,}68)$ aux extrémités de la droite. La pente mesurée vaut

$$\frac{0{,}68-(-0{,}31)}{3-0}\approx 0{,}33.$$

Elle est **compatible avec la pente $1/3$** prévue. À l'origine, $3b\approx -0{,}93$. Sur la figure 9, l'abscisse correspondant à cette valeur du logarithme est voisine de $0{,}39$. Ainsi, pour $m=m_0$, on a $(h/h_0)^3\approx e^{3b}\approx 0{,}39$.

On en déduit, avec $\ell_0=5\ \text{cm}$ et $a=5\ \mu\text{m}$,

$$\boxed{k \approx \frac{m_0g\ell_0^2}{8h_0^3 e^{3b}} \approx 8\times10^{-3}\ \text{N}\cdot\text{m}^{-1}}$$

$$\boxed{E=\frac{k\ell_0}{\pi a^2}\approx 5\times10^6\ \text{Pa}=5\ \text{MPa}.}$$

> [!PIEGE]
> La pente est le rapport des différences d'ordonnées et d'abscisses logarithmiques. Pour calculer $k$ en unités SI, on utilise $m_0=10^{-6}$ kg et $h_0^3=10^{-6}$ m³.

### Q12
> [!INDICATION]
> Comparer l'énergie élastique au lâcher et l'énergie cinétique au passage à l'équilibre. À quel instant la force de rappel est-elle maximale ?

> [!INDICATION]
> Exprimer la force et la vitesse au même instant à l'aide de la solution de l'oscillateur harmonique. Maximiser leur produit, puis comparer la masse de muscle requise à la masse de l'araignée.

#### Solution
On note $k$ la raideur équivalente de la toile ramenée à un seul ressort et $\Delta\ell$ l'écart initial à l'équilibre. Si l'on distingue les deux ressorts identiques de la figure 6, chacun de raideur $k_0$, leurs forces de rappel s'ajoutent et $k=2k_0$.

La force de rappel est maximale au lâcher. La vitesse est maximale au passage à l'équilibre, où toute l'énergie élastique est devenue cinétique. Ainsi

$$k\Delta\ell=ma_{\max},$$

$$\frac12 k(\Delta\ell)^2=\frac12 mv_{\max}^2.$$

Avec $m=7$ mg, $v_{\max}=3$ m/s et $a_{\max}=800$ m/s², on obtient

$$\boxed{\Delta\ell=\frac{v_{\max}^2}{a_{\max}}\approx 1\ \text{cm}}$$

$$\boxed{k=\frac{ma_{\max}^2}{v_{\max}^2}\approx 0{,}5\ \text{N/m}.}$$

Dans la représentation à deux ressorts, chacun a donc pour raideur $k_0=ma_{\max}^2/(2v_{\max}^2)$.

Pendant le retour à l'équilibre, l'écart $x$ vérifie $m\ddot x=-kx$ avec $x(0)=\Delta\ell$ et $\dot x(0)=0$.

En posant $\omega=\sqrt{k/m}$, on a $x(t)=\Delta\ell\cos(\omega t)$ et $\dot x(t)=-v_{\max}\sin(\omega t)$. La puissance reçue par l'araignée vaut

$$P(t)=-kx\dot x=\frac{ma_{\max}v_{\max}}{2}\sin(2\omega t).$$

Le maximum est atteint pour $\omega t=\pi/4$, avant le passage à l'équilibre.

$$\boxed{P_{\max}=\frac{ma_{\max}v_{\max}}{2}\approx 8\ \text{mW}}$$

Avec la puissance massique musculaire $\mathcal P=326\ \text{W}\cdot\text{kg}^{-1}$, la masse minimale de muscle nécessaire pour fournir directement cette puissance serait

$$m_{\text{muscle}}=\frac{P_{\max}}{\mathcal P}\approx \frac{8{,}4\times10^{-3}}{326}\ \text{kg}.$$

$$\boxed{m_{\text{muscle}}\approx 3\times10^{-5}\ \text{kg}=30\ \text{mg}.}$$

Il faudrait près de quatre fois la masse totale de l'araignée. **Les muscles seuls ne peuvent pas fournir cette puissance instantanée.** La toile stocke l'énergie du travail musculaire pendant la mise en tension et la restitue en un temps très court.

> [!METHODE]
> Pour un ressort qui accélère une masse, le bilan d'énergie et la force maximale donnent deux équations pour $\Delta\ell$ et $k$. La puissance s'annule aussi bien au départ, où la vitesse est nulle, qu'au passage à l'équilibre, où la force s'annule.

### Q13
> [!INDICATION]
> Pendule simple : écrire le théorème de la résultante cinétique (TRC) sur la masse en projection tangente et normale, avec $\theta$ angle depuis la verticale descendante et $\theta(0) = \pi/2$, $\dot\theta(0) = 0$.

> [!INDICATION]
> Utiliser la conservation de l'énergie pour relier $\dot\theta$ à $\theta$, puis éliminer la vitesse dans la projection normale. Pour quel angle la tension est-elle maximale ?

#### Solution
L'angle $\theta$ est mesuré depuis la verticale descendante. Le départ a lieu pour $\theta(0)=\pi/2$ et $\dot\theta(0)=0$. Les projections du TRC sur la tangente et sur la normale orientée vers le point d'attache donnent

$$m\ell\ddot\theta = -mg\sin\theta$$

$$T - mg\cos\theta = m\ell\dot\theta^2$$

La tension ne travaille pas. L'énergie mécanique se conserve, donc $\frac{1}{2}m\ell^2\dot\theta^2 - mg\ell\cos\theta = 0$. En reportant $\dot\theta^2 = \frac{2g}{\ell}\cos\theta$ dans l'équation normale, on trouve

$$T = 3mg\cos\theta.$$

La tension est maximale au point le plus bas, pour $\theta=0$.

$$\boxed{T_{\max} = 3mg = 2250\ \text{N} \approx 2\times10^{3}\ \text{N}}$$

> [!METHODE]
> Tension maximale d'un pendule largué à l'horizontale : $T_{\max} = 3mg$ (résultat classique, à savoir retrouver par l'énergie : $v^2 = 2g\ell$ au plus bas, $T = mg + mv^2/\ell$).

### Q14
> [!INDICATION]
> Comparer les allongements des ressorts en parallèle. Comment obtenir la force totale à partir de la force exercée par chacun ?

> [!INDICATION]
> Répartir la tension maximale de Q13 entre les filaments identiques. Imposer la limite d'allongement à chacun, puis comparer la somme des sections des filaments à la section du faisceau.

#### Solution
Les $N$ ressorts subissent le même allongement $\Delta\ell$. La somme des forces vaut $Nk\Delta\ell$, d'où

$$\boxed{k_{\text{eq}} = Nk}$$

Les filaments se partagent la charge à parts égales. La déformation relative de chacun, de section $S=\pi a^2$, ne doit pas dépasser 1 %. D'après la loi de Hooke,

$$\frac{T_{\max}}{NE\pi a^2}\leq 0{,}01.$$

Avec $E=10\ \text{MPa}=10^7\ \text{Pa}$ et $a=5\ \mu\text{m}$, on conserve la valeur non arrondie $T_{\max}=2250\ \text{N}$ de Q13.

$$N\geq\frac{T_{\max}}{0{,}01\,E\pi a^2}\approx 2{,}86\times10^8.$$

Le plus petit entier satisfaisant cette inégalité est donc, à un chiffre significatif,

$$\boxed{N_{\min}\approx 3\times10^8\ \text{filaments}.}$$

Même sans espace entre les filaments, la section d'un faisceau circulaire doit atteindre $N_{\min}\pi a^2$. Le diamètre minimal correspondant vaut

$$\boxed{d_{\min}=2a\sqrt{N_{\min}}\approx 0{,}17\ \text{m}\approx 0{,}2\ \text{m}.}$$

**Ce diamètre est incompatible avec les films.** Même en négligeant les interstices, le diamètre requis dépasse d'un facteur voisin de 17 le centimètre annoncé.

> [!PIEGE]
> La section de soie croît comme $N$ et le diamètre à compacité fixée comme $\sqrt{N}$. Les interstices augmentent le diamètre nécessaire par rapport à la borne calculée.

#### Compléments de cours — Partie II (loi de Hooke, fil en V, pendule, faisceaux de filaments)

**Loi de Hooke d'un fil.** $\Delta\ell/\ell_0 = F/(ES_0)$ : $E$ est homogène à une contrainte et s'exprime en pascals ; le fil équivaut à un ressort $k = ES_0/\ell_0$. Un faisceau de $N$ filaments identiques en parallèle a pour raideur $Nk$ et pour section totale de soie $N\pi a^2$.

**Fil en V chargé en son milieu.** Géométrie : $\ell = \sqrt{(\ell_0/2)^2+h^2}$. Pour $h \ll \ell_0$, $\Delta\ell \approx 2h^2/\ell_0$ et $\sin\beta \approx 2h/\ell_0$.

Avec $T = ES_0\Delta\ell/\ell_0$ et $2T\sin\beta = mg$, on obtient $h^3 \approx mg\ell_0^3/(8ES_0)$ : **loi de puissance $h \propto m^{1/3}$**, lisible comme une pente 1/3 en log-log.

**Araignée catapulte.** L'énergie élastique $\frac{1}{2}k(\Delta\ell)^2 = \frac{1}{2}mv_{\max}^2$ et la force maximale $k\Delta\ell = ma_{\max}$ donnent $\Delta\ell = v_{\max}^2/a_{\max}$ et $k = ma_{\max}^2/v_{\max}^2$.

La force et la vitesse atteignent leurs maxima à des instants différents. La puissance maximale vaut $P_{\max}=ma_{\max}v_{\max}/2$. La masse de muscle requise $P_{\max}/\mathcal P$ dépasse la masse de l'araignée.

**Pendule de Spiderman.** Lancé de l'horizontale sans vitesse, il atteint le bas avec $v^2 = 2g\ell$ ; la tension y vaut $T = mg + mv^2/\ell = 3mg$ : c'est le maximum. Application : $T_{\max} = 2250$ N pour $m = 75$ kg.

## Partie III — Produire de la musique avec des fils d'araignée

Cette partie établit l'équation des ondes transverses sur un fil tendu (Q15–Q18), en déduit les modes propres et la tension nécessaire (Q19), puis affine avec la raideur (Q20).

**Rappel de cours** : TRC sur un élément de fil de masse $\mu\,dx$ ; pour les faibles pentes, $\sin\alpha \approx \partial z/\partial x$ et la norme de la tension est uniforme ; équation de d'Alembert $\partial^2_t z = c^2\partial^2_x z$ avec $c = \sqrt{T/\mu}$, solutions $f(x-ct)+g(x+ct)$.

Extrémités fixes en régime sinusoïdal $\Rightarrow$ ondes stationnaires $k_p = p\pi/\ell$ ; corde raide : terme de flexion $\propto EI\,\partial^4_x z$ avec $I = \pi a^4/4$.

### Q15
> [!INDICATION]
> Exprimer $ds$, $\cos\alpha$, $\sin\alpha$ géométriquement en fonction de $dx$ et $\partial z/\partial x$, puis linéariser à l'ordre 1 (faible pente).

> [!INDICATION]
> Le mouvement est purement transverse. Que donne le théorème de la résultante cinétique (TRC) en projection sur $\hat e_x$ ? Pour calculer la norme, comparer les ordres de grandeur de $T_z^2$ et $T_x^2$.

#### Solution
$$ds = \sqrt{dx^2 + dz^2} = dx\sqrt{1+\left(\frac{\partial z}{\partial x}\right)^2}$$

$$\cos\alpha = \frac{dx}{ds} = \frac{1}{\sqrt{1+(\partial z/\partial x)^2}}$$

$$\sin\alpha = \frac{dz}{ds} = \frac{\partial z/\partial x}{\sqrt{1+(\partial z/\partial x)^2}}$$

À l'ordre 1 : $ds \approx dx$, $\cos\alpha \approx 1$, $\sin\alpha \approx \partial z/\partial x$.

Le mouvement est transverse, donc l'accélération selon $\hat e_x$ est nulle. Le TRC sur $[x,x+dx]$ donne $T_x(x+dx,t)-T_x(x,t)=0$, soit

$$\boxed{\frac{\partial T_x}{\partial x} = 0}$$

Comme $T_z$ est du premier ordre en la pente, $T_z^2$ est du deuxième ordre dans $T^2=T_x^2+T_z^2$. On a donc $T\approx T_x$.

Ainsi, à chaque instant, la norme $T$ est **uniforme le long du fil** au premier ordre. Comme les extrémités sont fixes et que $ds-dx$ est du deuxième ordre en la pente, la longueur du fil ne varie pas au premier ordre. On conserve donc pour $T$ la tension élastique d'équilibre, constante dans le temps.

> [!METHODE]
> Corde vibrante : toujours commencer par le TRC sur un élément $dx$ en projection sur les deux axes ; l'axe de la corde donne l'uniformité de $T_x$, l'axe transverse donne l'équation du mouvement.

### Q16
> [!INDICATION]
> Projection du TRC sur $\hat e_z$ avec $T_z \approx T\partial z/\partial x$ et $T$ uniforme : faire apparaître $\partial^2 z/\partial x^2$ et $\partial^2 z/\partial t^2$. Identifier $c^2$.

#### Solution
La projection du TRC sur $\hat e_z$ donne

$$T_z(x+dx,t) - T_z(x,t) = \mu\,dx\,\frac{\partial^2 z}{\partial t^2}$$

On divise par $dx$ puis on passe à la limite avec $T_z\approx T\,\partial z/\partial x$. Il vient

$$\frac{\partial}{\partial x}\left(T\frac{\partial z}{\partial x}\right) = \mu\frac{\partial^2z}{\partial t^2}$$

Comme $T$ est uniforme, on obtient

$$\boxed{\frac{\partial^2 z}{\partial t^2} = c^2\frac{\partial^2 z}{\partial x^2}}$$

$$\boxed{c = \sqrt{\frac{T}{\mu}}}$$

$c$ est la **célérité des ondes transverses** sur le fil.

### Q17
> [!INDICATION]
> Dériver deux fois $f(x-ct)$ et $g(x+ct)$ par rapport à $t$ et à $x$ (dérivées de fonctions composées) et vérifier l'équation de d'Alembert. Interpréter le signe de $ct$.

#### Solution
Pour $u=x-ct$ et $v=x+ct$, on calcule

$$\frac{\partial^2 z}{\partial t^2} = c^2 f''(u) + c^2 g''(v)$$

$$\frac{\partial^2 z}{\partial x^2} = f''(u) + g''(v)$$

L'équation est vérifiée. $f(x-ct)$ se propage vers les $x$ croissants à la vitesse $c$ et $g(x+ct)$ vers les $x$ décroissants.

### Q18
> [!INDICATION]
> Traduire l'immobilité des deux extrémités par des conditions sur le déplacement complexe $\underline z(x,t)$ à tout instant.

> [!INDICATION]
> Exploiter d'abord la condition en $x=0$ pour relier $\underline A$ et $\underline B$, puis celle en $x=\ell$ pour sélectionner les nombres d'onde. Comment se répartissent les nœuds ?

#### Solution
Les extrémités du fil sont fixes, donc $\underline z(0,t)=\underline z(\ell,t)=0$ à tout instant. Pour

$$\underline z(x,t)=\underline A e^{j(\omega t-kx)}+\underline B e^{j(\omega t+kx)},$$

la première condition impose $\underline A+\underline B=0$, soit

$$\boxed{\underline B=-\underline A}.$$

En $x=\ell$, il vient $\underline A(e^{-jk\ell}-e^{jk\ell})=-2j\underline A\sin(k\ell)=0$. Pour un mode non nul, il faut $\sin(k\ell)=0$ et $k\ne 0$. On obtient

$$\boxed{k_p=\frac{p\pi}{\ell},\quad p\in\mathbb N^*}.$$

La substitution dans l'équation de Q16 donne $\omega^2=c^2k^2$. Pour les pulsations positives,

$$\boxed{\omega_p=ck_p=\frac{p\pi c}{\ell}}.$$

Ce sont des **ondes stationnaires**. Les deux ondes de même amplitude se propagent en sens opposés et leur somme $\underline z(x,t)=-2j\underline A\sin(k_px)e^{j\omega_p t}$ possède des nœuds fixes aux zéros du sinus.

> [!PIEGE]
> Ne pas oublier que $\omega = ck$ relie pulsation et nombre d'onde : les $\omega$ permis sont quantifiés par les $k$ permis.

### Q19
> [!INDICATION]
> Utiliser le mode fondamental de Q18 pour exprimer la célérité à partir de la fréquence et de la longueur $\ell=\frac{1}{3}\ \text{m}$. Relier ensuite cette célérité à la tension en convertissant la masse linéique en kg/m.

> [!INDICATION]
> Comparer la tension trouvée à la limite du régime élastique $T_e \approx 10$ N et conclure.

#### Solution
D'après Q18, $f_1=c/(2\ell)$, et Q16 donne $T=\mu c^2$.

Avec $\ell=\frac{1}{3}\ \text{m}$, $f_1=300\ \text{Hz}$ et $\mu=0{,}5\ \text{mg/m}=5\times10^{-7}\ \text{kg/m}$, on trouve $c=2\ell f_1=200\ \text{m/s}$.

$$T=4\ell^2f_1^2\mu=5\times10^{-7}\times 200^2\ \text{N}.$$

$$\boxed{T=2\times10^{-2}\ \text{N}\ll T_e\approx 10\ \text{N}}$$

**La note de 300 Hz est donc accessible dans le régime élastique** de la corde.

> [!PIEGE]
> $\mu = 0{,}5$ mg/m $= 5\times10^{-7}$ kg/m : piège d'unité classique (mg, pas g).

### Q20
> [!INDICATION]
> Injecter une onde progressive sinusoïdale dans l'équation (2). Reconnaître une équation du second degré en $k^2$ et sélectionner la racine adaptée à une onde qui se propage.

> [!INDICATION]
> Reprendre les modes de Q18 et factoriser le terme qui correspond à la corde idéale. Identifier le coefficient $B$ de la formule (3).

> [!INDICATION]
> Comparer les coefficients $B$ à tension et longueur fixées, puis rapporter chaque fréquence propre à l'harmonique correspondant de la fondamentale. Qu'apprend-on ainsi sur les fréquences et sur les amplitudes ?

#### Solution
Pour $\underline z=e^{j(\omega t-kx)}$, les dérivées secondes en temps et en espace multiplient l'onde par $-\omega^2$ et $-k^2$, et la dérivée quatrième en espace par $k^4$. L'équation (2) devient

$$-\mu\omega^2 + Tk^2 + \frac{E\pi a^4}{4}k^4 = 0$$

$$\boxed{\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4}$$

Pour obtenir $k$ en fonction de $\omega$, posons $D=E\pi a^4/4$ et $X=k^2$. L'équation $DX^2+TX-\mu\omega^2=0$ a une seule racine positive pour $\omega>0$. Le nombre d'onde du mode propagatif est donc

$$\boxed{k(\omega)=\sqrt{\frac{\sqrt{T^2+4D\mu\omega^2}-T}{2D}}}.$$

Avec la même forme sinusoïdale qu'en Q18, les extrémités fixes imposent toujours $k_n=n\pi/\ell$. En posant $\omega_n=2\pi f_n$, on obtient

$$(2\pi f_n)^2 = \frac{T}{\mu}\frac{n^2\pi^2}{\ell^2}\left(1 + \frac{E\pi a^4}{4T}\frac{n^2\pi^2}{\ell^2}\right)$$

$$\boxed{f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}}$$

$$\boxed{B = \frac{\pi^3Ea^4}{4T\ell^2}}$$

Le coefficient $B$ est constant pour une corde et une tension données. C'est $Bn^2$ qui croît avec le rang $n$. Pour $n>1$, le rapport

$$\frac{f_n}{nf_1}=\sqrt{\frac{1+Bn^2}{1+B}}=\sqrt{1+(n^2-1)\frac{B}{1+B}}$$

est supérieur à 1 et croît avec $B$. Le partiel de rang $n$ est donc plus aigu que l'harmonique $nf_1$.

À $T$ et $\ell$ fixés, $B$ est proportionnel à $Ea^4$. Le rapport des coefficients vaut

$$\frac{B_{\text{araignée}}}{B_{\text{classique}}} = \frac{6{,}0}{2{,}5}\times\left(\frac{350}{400}\right)^4 \approx 1{,}4$$

**La corde en soie présente une inharmonicité plus marquée.** Son coefficient $B$ est environ 40 % plus élevé. Les fréquences absolues dépendent aussi de la masse linéique $\mu$. Les pics intenses à haute fréquence sont une observation rapportée dans l'énoncé. La relation de dispersion donne les fréquences des modes, sans en prédire les amplitudes.

> [!METHODE]
> Corde raide : la dispersion $\omega^2 = c^2k^2 + \frac{EI}{\mu}k^4$ ($I = \pi a^4/4$) décale chaque partiel vers le haut d'autant plus que $n$ est grand ; c'est l'inharmonicité, mesurée à longueur fixée par $B \propto EI/T \propto Ea^4/T$.

#### Compléments de cours — Partie III (ondes sur une corde, corde raide)

**Corde vibrante idéale.** Pour un fil de masse linéique $\mu$ sous tension $T$, le TRC sur un élément $dx$ donne, au premier ordre en pente, une tension uniforme et $\mu\partial^2_t z = T\partial^2_x z$. C'est l'équation de d'Alembert avec $c = \sqrt{T/\mu}$.

Solutions de d'Alembert $z = f(x-ct) + g(x+ct)$. Extrémités fixes $z(0,t)=z(\ell,t)=0$ en régime sinusoïdal, d'où les ondes stationnaires de nombre d'onde $k_p = p\pi/\ell$, $\omega_p = p\pi c/\ell$, $f_p = pc/(2\ell)$.

La fondamentale $f_1 = c/(2\ell)$ sert de base au calcul de la tension (Q19 : $T = 4\ell^2f^2\mu$).

**Corde raide (flexion).** Le terme de flexion ajoute le terme $\frac{E\pi a^4}{4}\partial^4_xz$ dans l'équation, d'où la dispersion $\omega^2 = \frac{T}{\mu}k^2 + \frac{E\pi a^4}{4\mu}k^4$.

Les fréquences propres deviennent $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$ avec $B = \pi^3Ea^4/(4T\ell^2)$. Le décalage par rapport aux multiples de la fondamentale croît avec le rang du mode. L'intensité des pics dépend notamment de l'excitation de la corde.

## Bilan

**Méthodes à retenir**

- Électrostatique : Gauss à la surface d'un conducteur ($\sigma = \varepsilon_0 E_z$) ; potentiel/énergie d'une distribution discrète avec regroupement par symétrie ($U = \frac{1}{2}\sum q_iV_i$) ; équilibre et stabilité par $U(\alpha)$, petites oscillations par conservation de l'énergie ; Laplace en polaires et effet de pointe ($|\vec E| \propto r^{\pi/\varphi-1}$ diverge si $\varphi > \pi$) — Q1–Q8.
- Mécanique du fil — Hooke ($E$ en Pa, $k=ES_0/\ell_0$), fil en V et loi de puissance $h\propto m^{1/3}$ (pente $1/3$ en coordonnées logarithmiques). Pour la catapulte, $\Delta\ell=v_{\max}^2/a_{\max}$ et $P_{\max}=ma_{\max}v_{\max}/2$ (Q9–Q12).
- Pendule lâché à l'horizontale ($T_{\max}=3mg$) et ressorts en parallèle ($k_{\text{eq}}=Nk$, $d\ge 2a\sqrt{N}$ pour un faisceau circulaire) — Q13–Q14.
- Ondes : TRC sur un élément de fil ($T$ uniforme, d'Alembert, $c = \sqrt{T/\mu}$), ondes stationnaires ($k_p = p\pi/\ell$), corde raide (dispersion, $f_n = \frac{nc}{2\ell}\sqrt{1+Bn^2}$, $B = \pi^3Ea^4/(4T\ell^2)$) — Q15–Q20.

**Pré-requis à revoir** : théorème de Gauss et relation de passage ; énergie d'interaction de charges discrètes ; énergie mécanique et petites oscillations ; équation de Laplace en coordonnées curvilignes ; loi de Hooke et ressorts ; pendule simple et conservation de l'énergie ; équation de d'Alembert, ondes stationnaires, dispersion.

**Questions classiques transposables à d'autres sujets** : Q2 (modèle condensateur plan de l'atmosphère), Q3–Q4 (distribution circulaire de charges et oscillations), Q7–Q8 (Laplace en polaires, effet de pointe — même méthode pour une sphère, un cylindre...), Q10 (loi de puissance d'un fil en V), Q13 (tension max $3mg$), Q16–Q18 (corde vibrante, ondes stationnaires), Q19 (tension d'une corde de musique $T = 4\ell^2f^2\mu$), Q20 (inharmonicité d'une corde raide).

**Résultats numériques de référence**

- Q1 à Q3 — $m_g\approx 3\times10^{-5}$ kg pour un diamètre de 4 mm, $\sigma\approx -1$ nC/m², $U_{\text{modèle}}\approx 7$ MV contre 360 kV, $p=8$ et $G(3)\approx 7{,}3$.
- Q4 à Q8 — $T_{\text{osc}}=2\pi\sqrt{4\pi\varepsilon_0mL^3/(q^2G(n))}$, $q\approx -1$ nC, $f_{\text{fil}}\approx 10^{-7}$ N, $N_{\min}\approx 3\times10^2$. Pour $a_1\ne0$, le champ diverge si $\varphi>\pi$.
- Q11 — $k\approx 8\times10^{-3}$ N/m et $E\approx 5$ MPa.
- Q12 — $\Delta\ell\approx 1$ cm, $k\approx 0{,}5$ N/m, $P_{\max}\approx 8$ mW et $m_{\text{muscle}}\approx 30$ mg, soit davantage que la masse totale de l'araignée.
- Q13 et Q14 — $T_{\max}=2250$ N avant arrondi, $N_{\min}\approx 3\times10^8$ et $d_{\min}\approx 0{,}2$ m.
- Q19 et Q20 — $T(300\ \text{Hz})=2\times10^{-2}$ N, en régime élastique. Le rapport $B_{\text{araignée}}/B_{\text{classique}}\approx 1{,}4$ indique une inharmonicité plus forte pour la soie.
