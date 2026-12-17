# CCINP TSI — Modélisation 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/735977a17706e165ecfb278dda66f43446dabe92#diff-dd1e8093805e0c18f413d7cc06f484a364a145dbe2f5eee9800f142ae5903f1a) |

## Présentation du sujet

Épreuve spécifique de modélisation de la filière TSI (TSI3MO), session 2020, durée 3 heures, calculatrice interdite. Le sujet, inspiré d'une thèse sur la récupération d'énergie mécanique pour vêtements autonomes connectés, porte sur un **générateur inertiel toroïdal** : une bille magnétique qui roule dans un tore et alimente des bobines par induction. **Trois parties indépendantes** (elles peuvent être traitées dans l'ordre de votre choix), **47 questions** au total.

- **Partie I (Q1 à Q3)** — présentation : analyse de l'accélération humaine en course à pied (lecture de spectres FFT, longueur de foulée, amplitude angulaire du balancier des bras). Partie courte, faite surtout de lecture de courbes et d'une relation cinématique.
- **Partie II (Q4 à Q18)** — principe de la conversion d'énergie : dipôle magnétique se déplaçant sur l'axe d'une bobine (flux, force électromotrice induite, loi de Lenz, courant, puissance électrique, coefficient d'amortissement), étude de la fonction puissance (parité, dérivée, maximum, asymptote, tableau de variation), calcul intégral de l'énergie totale produite par un passage de bille (changement de variable, intégrales de Wallis), puis couple d'induction et positions d'équilibre de la bille. C'est la partie la plus calculatoire.
- **Partie III (Q19 à Q47)** — comportement mécanique du générateur toroïdal : cinématique (mouvement d'excitation du bras, roulement sans glissement de la bille dans le tore, torseurs cinématique/cinétique, moment dynamique), moment d'inertie de la bille (coordonnées sphériques, jacobien), régression linéaire par les moindres carrés (point critique, hessienne, Cauchy-Schwarz, coefficient de corrélation), conditions de roulement sans glissement (modèle de Coulomb), modélisation de la force du rail ferromagnétique, énergie cinétique/potentielle et équation du mouvement.

Notions du programme mobilisées : champ et flux d'un dipôle magnétique, loi de Faraday, loi de Lenz, puissance de Joule ; étude de fonctions (parité, variations, équivalents, asymptotes) ; calcul intégral (changement de variable, intégration par parties, intégrales de Wallis) ; énergie potentielle et couple d'un dipôle dans un champ magnétique ; cinématique du solide (torseurs, composition des mouvements, roulement sans glissement) ; moment d'inertie, coordonnées sphériques et déterminant jacobien ; moments cinétique et dynamique ; théorème de l'énergie cinétique ; statistiques (moindres carrés, matrice hessienne, inégalité de Cauchy-Schwarz, coefficient de corrélation linéaire) ; modèle de frottement de Coulomb.

Questions abordables à ne pas laisser passer : Q4, Q7, Q9, Q10, Q13, Q14, Q19, Q20, Q23, Q26, Q31, Q32, Q34, Q38. Questions plus techniques : Q8, Q12, Q15-Q16 (intégrales), Q24-Q25 (jacobien), Q28-Q30 (torseurs), Q35-Q36 (Cauchy-Schwarz, hessienne), Q40-Q41 (Coulomb), Q44-Q47 (énergies). Gestion du temps : compter environ une heure par partie, en commençant par celle où vous êtes le plus à l'aise ; le sujet autorise à admettre un résultat pour poursuivre.

## Partie I — Présentation du générateur inertiel toroïdal

Rappel de cours : un spectre obtenu par transformée de Fourier rapide (FFT) représente l'amplitude des composantes fréquentielles d'un signal temporel : l'amplitude d'une raie se lit en ordonnée (ici en g, avec 1 g = 9,81 m·s⁻²) et sa fréquence en abscisse (en Hz). Si un phénomène périodique de fréquence $f$ déplace un corps à la vitesse $v$, la distance parcourue entre deux événements périodiques vaut $L = v/f$. Un mouvement périodique s'approche à l'ordre 1 par une sinusoïde $\phi_m\sin(\omega t)$ avec $\omega = 2\pi f$.

### Q1

> [!INDICATION]
> Sur un spectre FFT, que lit-on en ordonnée et en abscisse ? Appliquer cela aux trois courbes (bras, poitrine, hanche) de la figure 4.

> [!INDICATION]
> L'énoncé précise que les pics d'accélération temporels correspondent aux impacts des pas : à quelle fréquence se trouve nécessairement la raie dominante de chaque spectre ?

#### Solution

Sur le spectre FFT de chaque membre (bras, poitrine, hanche) de la figure 4, l'amplitude maximale des raies d'accélération se lit en ordonnée, en g, et la fréquence associée en abscisse, en Hz.

D'après l'énoncé, les pics d'accélération temporels correspondent aux impacts des pas (1 g = 9,81 m·s⁻²) : la raie dominante de chaque spectre est donc à la fréquence des impacts de pas, soit $f_{pas} \approx 2{,}5$ Hz (valeur cohérente avec la fréquence d'excitation $f = 2{,}5$ Hz retenue en Q19). L'amplitude maximale des raies est de l'ordre de quelques g (impacts au sol, échelle 1 g = 9,81 m·s⁻²).

Lecture de la figure 4 (valeurs approchées, à la précision du tracé) : raie la plus haute d'environ **7,5 g** pour le bras, **5 g** pour la poitrine et **6,5 à 7 g** pour la hanche, dans les trois cas à la même fréquence, comprise entre 2,5 et 3 Hz.

> [!METHODE]
> Lecture d'un spectre : toujours commencer par repérer la raie dominante (amplitude maximale), puis lire son amplitude et sa fréquence ; c'est elle qui porte l'information physique (ici la fréquence des pas).

### Q2

> [!INDICATION]
> Entre un appui du pied gauche et l'appui suivant du pied droit, combien de temps s'écoule-t-il en fonction de la fréquence des impacts de pas trouvée en Q1 ?

> [!INDICATION]
> Pendant ce temps, quelle distance le coureur parcourt-il à la vitesse $v$ ? Penser à $L = vT$. Convertir $v = 6{,}4$ km·h⁻¹ en m·s⁻¹.

#### Solution

Entre un appui du pied gauche et l'appui suivant du pied droit, il s'écoule une période des impacts de pas, de durée $T = 1/f_{pas}$. Pendant ce temps, le coureur, qui avance à la vitesse constante $v$, parcourt au sol la longueur de foulée $L$ :

$$L = vT = \frac{v}{f_{pas}}.$$

Application numérique : $v = 6{,}4\ \mathrm{km\cdot h^{-1}} = \frac{6{,}4}{3{,}6}\ \mathrm{m\cdot s^{-1}} \approx 1{,}78\ \mathrm{m\cdot s^{-1}}$ et $f_{pas} \approx 2{,}5$ Hz, donc

$$L = \frac{1{,}78}{2{,}5} \approx 0{,}71\ \mathrm{m}.$$

$$\boxed{L \approx 0{,}71\ \mathrm{m}}$$

**Cohérence** : une distance d'environ 0,7 m entre deux appuis alternés, en course lente à 6,4 km·h⁻¹, est un ordre de grandeur tout à fait usuel pour un pas de course à pied : la valeur est cohérente.

### Q3

> [!INDICATION]
> Sur les kinogrammes stylisés (figure 3), mesurer l'écart angulaire maximal du bras par rapport à la verticale (axe du buste) au cours du cycle : c'est l'amplitude angulaire, à 10° près.

> [!INDICATION]
> Pour justifier le choix des mouvements de balancier : quelles sont leur amplitude, leur fréquence, leur périodicité ? Pourquoi un récupérateur inertiel (énergie cinétique de la partie mobile) s'en accommode-t-il bien ? Que dit le document 1 sur le format toroïdal ?

#### Solution

Sur les kinogrammes stylisés de la figure 3, l'amplitude angulaire du mouvement des bras se lit comme l'écart angulaire maximal du bras par rapport à la verticale (axe du buste) au cours du cycle de course. Lecture à 10° près : le bras oscille d'environ $\pm 30°$ autour de la verticale, soit

$$\boxed{\phi_m \approx 30° \approx 0{,}52\ \mathrm{rad}\quad(\text{à }10°\text{ près})}$$

**Justification du choix d'exploiter les mouvements de balancier des membres** : pendant la course, les membres exécutent des mouvements de balancier périodiques, de grande amplitude angulaire et de basse fréquence (quelques Hz). Un récupérateur inertiel convertit l'énergie cinétique de sa partie mobile, proportionnelle à sa masse et au carré de sa vitesse : les balanciers offrent de grandes amplitudes à basse fréquence, bien adaptés à un générateur porté au bras, au poignet ou au pied. Le format toroïdal exploite directement la rotation des articulations ; il est plus polyvalent que les générateurs résonants unidirectionnels (document 1).

> [!PIEGE]
> Ne pas confondre amplitude angulaire (écart maximal à la verticale, ici ≈ 30°) et écart total crête à crête (≈ 60°) : la question demande l'amplitude du mouvement.

## Partie II — Principe de la conversion d'énergie

Rappel de cours : un dipôle magnétique de moment $\vec m$ placé en G crée en M ($\vec{GM} = r\vec e_r$) le champ $\vec B(M) = \frac{\mu_0}{4\pi r^3}\left(3(\vec m\cdot\vec e_r)\vec e_r - \vec m\right)$. Le flux de $\vec B$ à travers une spire est maximal quand $\vec m$ est aligné avec l'axe de la spire. Dans un circuit fermé de résistance $R_c$, une variation de flux $\Phi$ induit une f.e.m. $e = -\frac{d(N\Phi)}{dt}$ (loi de Faraday) et un courant $I = e/R_c$ ; par la loi de Lenz, ce courant s'oppose à la variation de flux. La puissance dissipée par effet Joule vaut $P = R_cI^2 = e^2/R_c$. Pour l'étude de fonction : parité, dérivée, équivalent en $\pm\infty$ ($z^p$ domine), critère de Riemann (convergence si l'exposant $> 1$), tableau de variation. Pour les intégrales : changement de variable bijectif $C^1$, intégration par parties $\int u'v = [uv] - \int uv'$, et les intégrales de Wallis $W_n = \int_0^{\pi/2}\cos^{2n}u\,du$ vérifient $W_{n+1} = \frac{2n+1}{2n+2}W_n$.

**II.1 — Principe du couplage électromécanique.** La bille magnétique est modélisée par un dipôle de moment $\vec m$ au point G, se déplaçant sur l'axe $\vec e_z$ d'une bobine plate de N spires, de centre O, de rayon $R_b$, de résistance $R_c$. Pour le flux maximal, $\vec m$ est colinéaire à $\vec e_z$ et de même sens :

$$\Phi(z) = \frac{\mu_0 m R_b^2}{2(z^2+R_b^2)^{3/2}}.$$

### Q4

> [!INDICATION]
> Quand la bille se déplace, quelle grandeur varie au cours du temps ? Penser à la loi de Faraday dans un circuit fermé.

> [!INDICATION]
> Loi de Lenz : le courant induit s'oppose à la variation de flux. Distinguer le cas où la bille se rapproche (flux croissant) et celui où elle s'éloigne (flux décroissant), et en déduire le signe de I.

#### Solution

Lorsque la bille se déplace, sa cote $z$ varie, donc le flux $\Phi(z)$ embrassé par chaque spire varie au cours du temps. Par la **loi de Faraday**, il apparaît aux bornes de la bobine (circuit fermé) une force électromotrice induite $e = -N\,\frac{d\Phi}{dt}$, qui fait circuler un **courant induit** $I = e/R_c$ dans le circuit de résistance $R_c$. L'origine du courant est donc la variation temporelle du flux magnétique embrassé (déplacement du dipôle dans le champ de la bobine).

D'après la **loi de Lenz**, le courant induit s'oppose à la cause qui lui donne naissance, c'est-à-dire à la variation de flux :

- si la bille **se rapproche** de la bobine, le flux augmente : le champ créé par le courant induit s'oppose au champ de la bille, le courant est dirigé selon $-\vec e_\phi$ ($I < 0$) ;
- si la bille **s'éloigne**, le flux diminue : $I > 0$, selon $+\vec e_\phi$.

> [!METHODE]
> Pour le signe du courant induit, raisonner toujours avec Lenz : le courant induit crée un champ qui s'oppose à la variation du flux inducteur, pas au flux lui-même.

### Q5

> [!INDICATION]
> Écrire la f.e.m. induite des N spires par Faraday : $e_{ind} = -N\frac{d\Phi}{dt}$, et utiliser la chaîne $\frac{d\Phi}{dt} = \Phi'(z)\dot z$ avec $\dot z = -v$. Dériver $\Phi(z)$.

> [!INDICATION]
> Le circuit étant fermé sur la résistance $R_c$, appliquer la loi d'Ohm ($I = e/R_c$), puis exprimer la puissance électrique extraite par effet Joule ($P_e = R_cI^2 = e^2/R_c$). Retrouver la forme $A\frac{z^2}{(z^2+R_b^2)^5}$.

#### Solution

La bille se déplace à vitesse constante $\dot z = -v$ avec $v > 0$. La force électromotrice induite dans les N spires confondues est, par la loi de Faraday :

$$e_{ind} = -N\frac{d\Phi}{dt} = -N\,\Phi'(z)\,\dot z = N v\,\Phi'(z).$$

Le calcul de $\Phi'(z)$ donne

$$\Phi'(z) = \frac{\mu_0 m R_b^2}{2}\times\left(-\frac{3}{2}\right)(z^2+R_b^2)^{-5/2}\times 2z = -\frac{3\mu_0 m R_b^2 z}{2(z^2+R_b^2)^{5/2}},$$

d'où

$$\boxed{e_{ind}(z) = -\frac{3N\mu_0 m R_b^2 v\,z}{2(z^2+R_b^2)^{5/2}}}$$

Par la loi d'Ohm, le courant induit dans le circuit fermé est

$$I = \frac{e_{ind}}{R_c} = -\frac{3N\mu_0 m R_b^2 v\,z}{2R_c(z^2+R_b^2)^{5/2}},$$

et la **puissance électrique extraite** (dissipée par effet Joule dans $R_c$) est

$$P_e = R_c I^2 = \frac{e_{ind}^2}{R_c} = \frac{9N^2\mu_0^2 m^2 R_b^4 v^2}{4R_c}\cdot\frac{z^2}{(z^2+R_b^2)^5}.$$

$$\boxed{P_e(z) = A\,\frac{z^2}{(z^2+R_b^2)^5}\quad\text{avec}\quad A = \frac{9N^2\mu_0^2 m^2 R_b^4 v^2}{4R_c}}$$

ce qui est bien la forme admise en II.3 (avec $A = 6{,}52\times10^{-14}\ \mathrm{N\cdot m^9\cdot s^{-1}}$).

### Q6

> [!INDICATION]
> En régime quasi statique, l'énergie mécanique prélevée est convertie en énergie électrique : écrire $P_m = -P_e$ avec $P_m = -c_e v^2$ pour exprimer $c_e$ en fonction de $P_e$ et $v$.

> [!INDICATION]
> Exprimer $c_e$ avec $\Phi'(z)$ (on doit trouver $c_e = \frac{N^2}{R_c}\Phi'(z)^2$). Pour maximiser : quels paramètres augmenter/diminuer, et à quelle position placer la bobine (penser à Q8) ?

#### Solution

En régime quasi statique, l'énergie mécanique prélevée est entièrement convertie en énergie électrique dissipée dans $R_c$ : $P_m = -P_e$. Avec $P_m = -c_e v^2$, on obtient

$$c_e = \frac{P_e}{v^2} = \frac{N^2}{R_c}\,\Phi'(z)^2 = \frac{9N^2\mu_0^2 m^2 R_b^4}{4R_c}\cdot\frac{z^2}{(z^2+R_b^2)^5}.$$

$$\boxed{c_e(z) = \frac{N^2}{R_c}\left(\frac{d\Phi}{dz}\right)^{2} = \frac{9N^2\mu_0^2 m^2 R_b^4 z^2}{4R_c(z^2+R_b^2)^5}}$$

**Pourquoi et comment maximiser $c_e$** : le freinage de la bille provient de la force de Laplace due au champ créé par le courant induit ; ce courant est d'autant plus intense que la variation de flux $d\Phi/dt$ est grande et que la résistance $R_c$ est faible. On maximise donc $c_e$ en prenant un moment magnétique $m$ grand, un nombre de spires N grand, une résistance $R_c$ faible, et un rayon de bobine $R_b$ petit ; à vitesse donnée, la puissance récupérée $P_e = c_ev^2$ est alors plus grande. À paramètres fixés, $c_e$ est maximal quand la bille est à la distance $R_b/2$ du plan de la bobine (même maximisation qu'en Q8) :

$$c_{e,\max} = \frac{576}{3125}\,\frac{N^2\mu_0^2 m^2}{R_c R_b^4}\quad\text{atteint en}\quad z = \pm\frac{R_b}{2}.$$

**II.3 — Étude de l'énergie électrique produite.** Pour une bille à vitesse constante $v > 0$, la puissance électrique produite est $P_e(z) = A\frac{z^2}{(z^2+R_b^2)^5}$, avec $A = 6{,}52\times10^{-14}\ \mathrm{N\cdot m^9\cdot s^{-1}}$.

### Q7

> [!INDICATION]
> Calculer $P_e(-z)$ et conclure sur la parité.

> [!INDICATION]
> Que peut-on en déduire pour les variations de $P_e$ sur $\mathbb{R}$ et pour l'allure de sa courbe ?

#### Solution

$$P_e(-z) = A\frac{(-z)^2}{((-z)^2+R_b^2)^5} = A\frac{z^2}{(z^2+R_b^2)^5} = P_e(z).$$

$P_e$ est **paire**. On en déduit que ses variations sur $\mathbb{R}$ se déduisent de celles sur $\mathbb{R}_+$ par symétrie par rapport à l'axe des ordonnées : il suffit de l'étudier sur $[0,+\infty[$, et sa courbe est symétrique par rapport à cet axe.

### Q8

> [!INDICATION]
> Dériver $P_e(z) = A z^2 (z^2+R_b^2)^{-5}$ (dérivée d'un produit). Mettre en facteur pour faire apparaître un signe simple.

> [!INDICATION]
> Sur $\mathbb{R}_+$, discuter le signe de la dérivée, en déduire les variations et le maximum global en $R_b/2$. Calculer sa valeur en utilisant $5^5 = 3125$.

#### Solution

En dérivant (dérivée d'un quotient) :

$$
\begin{aligned}
\frac{dP_e}{dz} &= A\,\frac{2z(z^2+R_b^2)^5 - z^2\times 5(z^2+R_b^2)^4\times 2z}{(z^2+R_b^2)^{10}}\\
&= \frac{2Az(R_b^2-4z^2)}{(z^2+R_b^2)^6}.
\end{aligned}
$$

$$\boxed{\frac{dP_e}{dz} = \frac{2Az(R_b^2-4z^2)}{(z^2+R_b^2)^6}}$$

Sur $\mathbb{R}_+$ ($z > 0$), le signe de $\frac{dP_e}{dz}$ est celui de $R_b^2-4z^2$ :

- $\frac{dP_e}{dz} > 0$ pour $0 < z < R_b/2$ : $P_e$ est croissante ;
- $\frac{dP_e}{dz} = 0$ pour $z = R_b/2$ ;
- $\frac{dP_e}{dz} < 0$ pour $z > R_b/2$ : $P_e$ est décroissante.

$P_e$ admet donc un **maximum global sur $\mathbb{R}_+$** en $z = R_b/2$. Sa valeur :

$$P_e\left(\frac{R_b}{2}\right) = A\,\frac{R_b^2/4}{(R_b^2/4+R_b^2)^5} = A\,\frac{R_b^2/4}{(5R_b^2/4)^5} = \frac{4^4}{5^5}\,\frac{A}{R_b^8} = \frac{256}{3125}\,\frac{A}{R_b^8}\quad(\text{car }5^5=3125).$$

$$\boxed{\max_{\mathbb{R}_+}P_e = \frac{256A}{3125R_b^8}\ \text{atteint en}\ z=\frac{R_b}{2}}$$

> [!METHODE]
> Pour maximiser une fonction de la forme $z^2/(z^2+R_b^2)^5$, poser $u = z^2$ ou dériver directement : le maximum est en $z^2 = R_b^2/4$, pas en $z=0$ ni à l'infini.

### Q9

> [!INDICATION]
> Donner un équivalent de $P_e(z)$ quand $z\to+\infty$ (le terme dominant au dénominateur est $z^2$).

> [!INDICATION]
> Quelle est la limite ? Quelle conséquence graphique (asymptote) ?

#### Solution

Au voisinage de $+\infty$, $z^2+R_b^2 \sim z^2$, donc

$$P_e(z) = \frac{Az^2}{(z^2+R_b^2)^5} \underset{+\infty}{\sim} \frac{Az^2}{z^{10}} = \frac{A}{z^8}\xrightarrow[z\to+\infty]{}0.$$

$$\boxed{\lim_{z\to+\infty}P_e(z) = 0}$$

On en déduit que la courbe représentative de $P_e$ admet une **asymptote horizontale d'équation $y = 0$** (l'axe des abscisses) au voisinage de $+\infty$ — et aussi de $-\infty$ par parité (Q7).

### Q10

> [!INDICATION]
> Assembler Q7 (parité), Q8 (variations sur $\mathbb{R}_+$) et Q9 (asymptote) pour dresser le tableau de variation sur $\mathbb{R}_+$.

> [!INDICATION]
> Où sont les tangentes horizontales ? Tracer l'allure sur $\mathbb{R}$ entier en utilisant la parité.

#### Solution

Tableau de variation sur $\mathbb{R}_+$ (assemblé des Q7-Q9) :

```text
z        0                   Rb/2                +∞
Pe'(z)   0        +          0         −
Pe       0   ↗   256A/(3125 Rb⁸)   ↘   0  (asymptote y = 0)
```

Tangentes horizontales : en $z = 0$ (origine, où $P_e'(0) = 0$) et au sommet $z = R_b/2$. Par parité, le graphe sur $\mathbb{R}$ est symétrique par rapport à l'axe des ordonnées, avec la même asymptote $y=0$ en $\pm\infty$. Allure :

```text
 Pe
 │        ╭──╮  ← maximum 256A/(3125 Rb⁸) en z = Rb/2
 │       ╱    ╲
 │      ╱      ╲______________  y = 0 (asymptote horizontale)
 └──────┼──────────────────────────→ z
        0       Rb/2
(symétrique par rapport à l'axe des ordonnées)
```

On rappelle $P_e(z) = A\frac{z^2}{(z^2+R_b^2)^5}$ et on pose $I_n = \int_0^{+\infty}\frac{dz}{(z^2+R_b^2)^n}$ pour $n\in\mathbb{N}^*$.

### Q11

> [!INDICATION]
> Donner un équivalent de $P_e(z)$ en $\pm\infty$, puis utiliser le critère de Riemann sur les intégrales de $|z|^{-p}$ à l'infini.

> [!INDICATION]
> Ne pas oublier que $P_e$ est continue (et positive) sur $\mathbb{R}$ : il ne reste qu'à traiter le voisinage de l'infini.

#### Solution

$P_e$ est continue sur $\mathbb{R}$ (son dénominateur ne s'annule jamais). D'après Q9 et la parité, au voisinage de $\pm\infty$ :

$$P_e(z) \sim \frac{A}{z^8},$$

et les intégrales de Riemann $\int_1^{+\infty}\frac{dz}{z^8}$ et $\int_{-\infty}^{-1}\frac{dz}{z^8}$ convergent (exposant $8 > 1$). Par comparaison (intégrande positif), l'intégrale impropre définissant $E_e^T$ converge :

$$\boxed{\int_{-\infty}^{+\infty}P_e(z)\,dz\ \text{est convergente}}$$

### Q12

> [!INDICATION]
> Poser $z = R_b\tan u$ : quelles sont les nouvelles bornes quand $z$ va de 0 à $+\infty$ ? Justifier le changement de variable (bijection $C^1$ strictement monotone, passage à la limite sur $[0,A]$).

> [!INDICATION]
> Exprimer $dz$ et $z^2+R_b^2$ en fonction de $u$ et $\cos u$, puis simplifier.

#### Solution

Posons $z = R_b\tan u$. L'application $u \mapsto R_b\tan u$ est une bijection strictement croissante et de classe $C^1$ de $[0,\pi/2[$ sur $[0,+\infty[$ ; on applique le changement de variables sur $[0,A]$ puis on fait tendre $A\to+\infty$ (les intégrales sont convergentes), avec $u = \arctan(z/R_b)$ :

$$dz = \frac{R_b\,du}{\cos^2 u},\qquad z^2+R_b^2 = R_b^2\tan^2u+R_b^2 = \frac{R_b^2}{\cos^2 u}.$$

Il vient

$$I_n = \int_0^{\pi/2}\frac{R_b\,du/\cos^2u}{R_b^{2n}/\cos^{2n}u} = \frac{1}{R_b^{2n-1}}\int_0^{\pi/2}(\cos u)^{2(n-1)}\,du.$$

$$\boxed{I_n = \frac{1}{R_b^{2n-1}}\int_0^{\pi/2}(\cos u)^{2(n-1)}\,du}$$

> [!METHODE]
> Devant $\int dz/(z^2+a^2)^n$, le réflexe est $z = a\tan u$, qui fait apparaître des puissances de cosinus (intégrales de Wallis).

### Q13

> [!INDICATION]
> Écrire $W_{n+1} = \int_0^{\pi/2}\cos^{2n+1}u\cdot\cos u\,du$ et intégrer par parties (choisir $v' = \cos u$).

> [!INDICATION]
> Le crochet est nul aux bornes ; remplacer $\sin^2u$ par $1-\cos^2u$ et faire apparaître $W_n$ et $W_{n+1}$ pour conclure.

#### Solution

On écrit $W_{n+1} = \int_0^{\pi/2}\cos^{2n+1}u\cdot\cos u\,du$ et on intègre par parties sur le segment $[0,\pi/2]$, où les deux fonctions utilisées sont de classe $C^1$, avec $v' = \cos u$, $v = \sin u$, $w = \cos^{2n+1}u$, $w' = -(2n+1)\cos^{2n}u\sin u$ :

$$W_{n+1} = \Big[\cos^{2n+1}u\sin u\Big]_0^{\pi/2} + (2n+1)\int_0^{\pi/2}\cos^{2n}u\sin^2u\,du.$$

Le crochet est nul (nul en $u=0$ et en $u=\pi/2$). Avec $\sin^2u = 1-\cos^2u$ :

$$W_{n+1} = (2n+1)\int_0^{\pi/2}\cos^{2n}u(1-\cos^2u)\,du = (2n+1)(W_n - W_{n+1}),$$

d'où $(2n+2)W_{n+1} = (2n+1)W_n$, soit

$$\boxed{W_{n+1} = \frac{2n+1}{2n+2}\,W_n}$$

### Q14

> [!INDICATION]
> Calculer $W_0$ directement, puis appliquer la récurrence de Q13 n fois.

> [!INDICATION]
> Exprimer le produit $\frac{2n-1}{2n}\cdots\frac12$ avec des factorielles : multiplier haut et bas par le produit des entiers pairs $2\times4\times\cdots\times2n = 2^n n!$.

#### Solution

$W_0 = \int_0^{\pi/2}du = \frac{\pi}{2}$. Par récurrence avec Q13 :

$$W_n = \frac{2n-1}{2n}\cdot\frac{2n-3}{2n-2}\cdots\frac{1}{2}\,W_0 = \frac{(2n-1)(2n-3)\cdots1}{(2n)(2n-2)\cdots2}\cdot\frac{\pi}{2}.$$

Le dénominateur, produit des $n$ premiers entiers pairs, vaut $2^n n!$ ; en multipliant numérateur et dénominateur par ce même produit, le numérateur devient $(2n)!$, donc

$$\frac{(2n-1)(2n-3)\cdots1}{(2n)(2n-2)\cdots2} = \frac{(2n)!}{(2^n n!)^2} = \frac{(2n)!}{2^{2n}(n!)^2},$$

et finalement

$$\boxed{W_n = \frac{(2n)!}{2^{2n+1}(n!)^2}\,\pi}$$

### Q15

> [!INDICATION]
> Utiliser la parité de $P_e$ pour n'intégrer que sur $\mathbb{R}_+$, puis décomposer $z^2 = (z^2+R_b^2) - R_b^2$ pour faire apparaître $I_4$ et $I_5$.

> [!INDICATION]
> Appliquer le résultat de Q12 à $I_4$ et $I_5$ pour exprimer $E_e^T$ avec $W_3$ et $W_4$.

#### Solution

Par parité de $P_e$ (Q7) :

$$E_e^T = \int_{-\infty}^{+\infty}P_e(z)\,dz = 2A\int_0^{+\infty}\frac{z^2}{(z^2+R_b^2)^5}\,dz.$$

Comme $z^2 = (z^2+R_b^2)-R_b^2$,

$$\frac{z^2}{(z^2+R_b^2)^5} = \frac{1}{(z^2+R_b^2)^4} - \frac{R_b^2}{(z^2+R_b^2)^5},$$

d'où

$$E_e^T = 2A\left(I_4 - R_b^2 I_5\right) = 2A I_4 - 2A R_b^2 I_5.$$

D'après Q12, $I_n = \frac{1}{R_b^{2n-1}}W_{n-1}$, donc $I_4 = \frac{W_3}{R_b^7}$ et $I_5 = \frac{W_4}{R_b^9}$ ; ainsi

$$E_e^T = 2A\left(\frac{W_3}{R_b^7} - \frac{R_b^2 W_4}{R_b^9}\right) = \frac{2A}{R_b^7}(W_3-W_4).$$

$$\boxed{E_e^T = 2A(I_4-R_b^2I_5) = \frac{2A}{R_b^7}(W_3-W_4)}$$

### Q16

> [!INDICATION]
> Calculer $W_3$ avec la formule de Q14 (ou la récurrence de Q13 depuis $W_0$), et l'écrire comme produit de $\pi$ et d'une fraction irréductible.

> [!INDICATION]
> Exprimer $W_4$ en fonction de $W_3$ (récurrence Q13), puis assembler avec Q15 pour obtenir $E_e^T$.

#### Solution

Par Q14 (ou directement par la récurrence de Q13) :

$$W_3 = \frac{6!}{2^7(3!)^2}\,\pi = \frac{720}{128\times 36}\,\pi = \frac{5}{32}\,\pi.$$

$$\boxed{W_3 = \frac{5}{32}\,\pi}\quad(\text{fraction irréductible }5/32)$$

Puis $W_4 = \frac{7}{8}W_3 = \frac{35}{256}\pi$, donc $W_3-W_4 = \frac{40-35}{256}\pi = \frac{5\pi}{256}$, et d'après Q15 :

$$E_e^T = \frac{2A}{R_b^7}\times\frac{5\pi}{256} = \frac{5A\pi}{128R_b^7}.$$

$$\boxed{E_e^T = \frac{5A\pi}{128R_b^7}}$$

**II.4 — Couple d'induction.** Le courant induit dans la bobine crée au point G le champ

$$\vec B_{ind}(G) = \frac{\mu_0 I R_b^2}{2(R_b^2+z^2)^{3/2}}\,\vec e_z,$$

et la bille subit le couple d'induction $\vec C_{ind}(G) = \vec m\wedge\vec B_{ind}(G)$ et l'énergie potentielle $E_p = -\vec m\cdot\vec B_{ind}(G)$.

### Q17

> [!INDICATION]
> Écrire $E_p(\beta) = -mB_{ind}\cos\beta$ et chercher les positions d'équilibre ($dE_p/d\beta = 0$).

> [!INDICATION]
> Pour la stabilité, étudier le signe de la dérivée seconde (minimum = stable, maximum = instable) ; discuter selon le signe de I, et relier à la loi de Lenz.

#### Solution

Avec $\beta = (\vec e_z,\vec m)$ :

$$E_p(\beta) = -mB_{ind}\cos\beta,\qquad B_{ind} = \frac{\mu_0 I R_b^2}{2(R_b^2+z^2)^{3/2}}.$$

Les positions d'équilibre vérifient $\frac{dE_p}{d\beta} = mB_{ind}\sin\beta = 0$, soit

$$\boxed{\beta = 0\ \text{ou}\ \pi\quad(\text{mod }2\pi)}$$

La stabilité se lit sur $\frac{d^2E_p}{d\beta^2} = mB_{ind}\cos\beta$ :

- si $I > 0$ : $\beta = 0$ est un minimum de $E_p$ → **équilibre stable** ; $\beta = \pi$ est un maximum → équilibre instable ;
- si $I < 0$ : c'est l'inverse ($\beta = \pi$ stable).

$$\boxed{\text{Stable : }\beta=0\text{ si }I>0,\quad \beta=\pi\text{ si }I<0}$$

Cohérence avec la loi de Lenz : quand la bille s'éloigne ($I>0$), $\vec m$ s'aligne sur $\vec e_z$ ; quand elle se rapproche ($I<0$), $\vec m$ s'oriente selon $-\vec e_z$ pour s'opposer à l'augmentation de flux.

> [!METHODE]
> Pour un dipôle dans un champ magnétique, l'énergie potentielle $E_p = -\vec m\cdot\vec B$ est minimale à l'alignement : l'équilibre stable est toujours l'alignement de $\vec m$ avec le champ local $\vec B_{ind}$.

### Q18

> [!INDICATION]
> Calculer $\vec C_{ind} = \vec m\wedge\vec B_{ind}$ : norme en fonction de $\beta$ ($mB_{ind}|\sin\beta|$), direction (perpendiculaire au plan $(\vec e_z,\vec m)$, couple de rappel).

> [!INDICATION]
> Dans la position d'équilibre stable, que vaut le couple ? Une bille qui roule garde-t-elle une orientation $\beta$ constante ?

#### Solution

$$\vec C_{ind}(G) = \vec m\wedge\vec B_{ind}(G),$$

de norme

$$\|\vec C_{ind}\| = mB_{ind}|\sin\beta| = \frac{\mu_0 I m R_b^2}{2(R_b^2+z^2)^{3/2}}\,|\sin\beta|,$$

dirigé perpendiculairement au plan $(\vec e_z,\vec m)$, dans le sens qui ramène $\vec m$ vers $\vec B_{ind}$ (couple de rappel vers l'alignement) :

$$\boxed{\vec C_{ind}(G) = -mB_{ind}\sin\beta\,\vec e_y = -\frac{\mu_0 I m R_b^2}{2(R_b^2+z^2)^{3/2}}\,\sin\beta\,\vec e_y}$$

(axes de la figure 6 : $\vec m = m(\cos\beta\,\vec e_z+\sin\beta\,\vec e_x)$ et $\vec e_x\wedge\vec e_z = -\vec e_y$ ; $\beta$ étant compté positivement autour de $\vec e_y$, on retrouve le couple de rappel $-\frac{dE_p}{d\beta}$ ; dans la norme ci-dessus, $I$ est à prendre en valeur absolue).

Dans une position d'équilibre ($\sin\beta = 0$), le couple d'induction est nul. Mais la bille ne peut **pas** à la fois y rester et rouler : rester à l'équilibre impose $\beta$ constant, alors que rouler sur l'induit fait tourner la bille sur elle-même, donc son axe polaire ($\beta$ varie sans cesse). Dès que $\beta$ quitte $0$ ou $\pi$, le couple $-mB_{ind}\sin\beta$ réapparaît et, selon le signe de $\sin\beta$, freine ou accélère la rotation ; de plus, la position stable bascule de $\pi$ à $0$ quand $I$ change de signe au passage de la bobine (Q4). **Non** : la vitesse de roulement ne peut pas rester constante, le couple d'induction perturbe le roulement (jusqu'au glissement, cf. III.5).

## Partie III — Comportement mécanique du générateur

Rappel de cours : le torseur cinématique d'un solide $S_1$ par rapport à un référentiel $\mathcal R_0$ est noté $\{V_{1/0}\}$ ; en liaison pivot d'axe $(O_0,\vec z)$, $\vec\Omega(1/0) = \dot\phi\vec z$ et $\vec V(O\in 1/0)$ s'obtient en dérivant la position du centre dans $\mathcal R_0$. Composition des mouvements : $\vec\Omega(2/0) = \vec\Omega(2/1)+\vec\Omega(1/0)$ et $\vec V(G\in2/0) = \vec V(G\in2/1) + \vec V(O\in1/0) + \vec\Omega(1/0)\wedge\vec{OG}$. Roulement sans glisser en I : $\vec V(I\in2/1) = \vec 0 = \vec V(G\in2/1) + \vec\Omega(2/1)\wedge\vec{GI}$. Moment cinétique en G (centre de masse) : $\vec\sigma(G,2/0) = \mathcal I_2(G)\cdot\vec\Omega(2/0)$ ; moment dynamique : $\vec\delta(G,2/0) = \frac{d\vec\sigma}{dt}\big|_{\mathcal R_0}$. Coordonnées sphériques : $x = \rho\cos\alpha\sin\beta$, $y = \rho\sin\alpha\sin\beta$, $z = \rho\cos\beta$, jacobien $\det J = -\rho^2\sin\beta$. Théorème de l'énergie cinétique dans un référentiel galiléen : $\frac{dE_c}{dt} = \sum\mathcal P_{ext}$.

**III.1 — Mouvement d'excitation.** Le bâti $S_1$ est en liaison pivot d'axe $(O_0,\vec z_1)$ par rapport au référentiel galiléen $\mathcal R_0 = (O_0,\vec x_0,\vec y_0,\vec z_0)$ du coureur (translation rectiligne à vitesse constante selon $\vec x_0$) ; $\vec{O_0O} = -\ell\,\vec y_1$ avec $\ell > 0$ ; $\phi = (\vec x_0,\vec x_1) = (\vec y_0,\vec y_1)$ ; $\vec g = -g\vec y_0$.

### Q19

> [!INDICATION]
> Le bras a un mouvement de balancier périodique pendant la course : à l'ordre 1, lequel ? Donner $\omega$ en fonction de $f = 2{,}5$ Hz.

> [!INDICATION]
> L'amplitude $\phi_m$ est celle lue en Q3 sur les kinogrammes (figure 3) : environ 30°.

#### Solution

Pendant la course, le bras exécute un mouvement de balancier **périodique**, de période la période des pas $T = 1/f$ avec $f = 2{,}5$ Hz. À l'ordre 1, on le modélise par une sinusoïde :

$$\phi(t) = \phi_m\sin(\omega t),\qquad \omega = 2\pi f = 5\pi \approx 15{,}7\ \mathrm{rad\cdot s^{-1}}.$$

L'amplitude angulaire $\phi_m$ est celle déterminée en Q3 (lecture des kinogrammes, figure 3) : $\phi_m \approx 30° \approx 0{,}52$ rad (à 10° près).

$$\boxed{\phi(t) = \phi_m\sin(5\pi t),\quad \phi_m \approx 0{,}5\ \mathrm{rad}\ (\approx 30°),\quad \omega = 5\pi \approx 15{,}7\ \mathrm{rad\cdot s^{-1}}}$$

### Q20

> [!INDICATION]
> $S_1$ est en liaison pivot d'axe $(O_0,\vec z_1)$ : quel est son vecteur rotation ? Pour la vitesse de O, dériver $\vec{O_0O} = -\ell\vec y_1$ dans $\mathcal R_0$ (formule $\frac{d\vec u}{dt}\big|_{\mathcal R_0} = \vec\Omega\wedge\vec u$).

#### Solution

$S_1$ étant en liaison pivot d'axe $(O_0,\vec z_1)$ avec $\mathcal R_0$ :

$$\vec\Omega(1/0) = \dot\phi\,\vec z_1.$$

La vitesse du point O (point de $S_1$) s'obtient en dérivant $\vec{O_0O} = -\ell\vec y_1$ dans $\mathcal R_0$ (formule de dérivation d'un vecteur tournant) :

$$\vec V(O\in 1/0) = -\ell\,\vec\Omega(1/0)\wedge\vec y_1 = -\ell\dot\phi\,\vec z_1\wedge\vec y_1 = \ell\dot\phi\,\vec x_1.$$

Les éléments de réduction au point O du torseur cinématique sont donc

$$\boxed{\{V_{1/0}\}_{O} = \begin{pmatrix}\dot\phi\,\vec z_1\\ \ell\dot\phi\,\vec x_1\end{pmatrix}}$$

> [!METHODE]
> Dans une liaison pivot d'axe fixe, le vecteur rotation est $\dot\phi$ selon l'axe, et la vitesse d'un point du solide s'obtient par $\vec V = \vec\Omega\wedge\vec{AM}$ (A sur l'axe).

**III.2 — Comportement cinématique de la bille dans le tore.** La bille $S_2$ (centre G, rayon $R_b$, masse $m_b$) roule sans glisser dans le tore de centre O engendré par un cercle de rayon $R_b$ tournant autour de l'axe $(O,\vec z_1)$ à la distance $R > R_b$. Position : $\theta = (\vec x_1,\vec x_b)$, $\vec{OG} = R\vec x_b$, $\vec{GI} = R_b\vec x_b$ au contact.

### Q21

> [!INDICATION]
> Dériver $\vec{OG} = R\vec x_b$ dans $\mathcal R_1$ pour obtenir $\vec V(G\in2/1)$ (faire apparaître $\vec y_b = \vec z_1\wedge\vec x_b$).

> [!INDICATION]
> Roulement sans glisser en I : écrire $\vec V(I\in2/1) = \vec V(G\in2/1) + \vec\Omega(2/1)\wedge\vec{GI} = \vec 0$ avec $\vec{GI} = R_b\vec x_b$, et en déduire $\omega_{2/1}$.

#### Solution

Avec $\vec x_b = \cos\theta\,\vec x_1 + \sin\theta\,\vec y_1$, en dérivant dans $\mathcal R_1$ :

$$\vec V(G\in 2/1) = \frac{d}{dt}\bigg|_{\mathcal R_1}(R\vec x_b) = R\dot\theta\,\vec y_b,\qquad \vec y_b = \vec z_1\wedge\vec x_b = -\sin\theta\,\vec x_1+\cos\theta\,\vec y_1.$$

La condition de roulement sans glisser au point I, $\vec V(I\in 2/1) = \vec 0$, s'écrit

$$\vec 0 = \vec V(G\in 2/1) + \vec\Omega(2/1)\wedge\vec{GI} = R\dot\theta\,\vec y_b + \omega_{2/1}\vec z_1\wedge R_b\vec x_b = (R\dot\theta + R_b\omega_{2/1})\vec y_b,$$

d'où

$$\boxed{\omega_{2/1} = -\frac{R}{R_b}\dot\theta,\qquad \vec V(G\in 2/1) = R\dot\theta\,\vec y_b}$$

> [!PIEGE]
> Le roulement sans glisser au point de contact I s'écrit $\vec V(I\in 2/1) = \vec 0$, pas $\vec V(I\in 2/0) = \vec 0$ ; et le signe de $\omega_{2/1}$ dépend du sens choisi pour $\vec{GI}$.

### Q22

> [!INDICATION]
> Quelle est la direction de la translation de G dans le tore ? Les bobines étant réparties sur le tore, que devient le flux dans chaque bobine quand la bille avance ?

> [!INDICATION]
> La conversion est maximale si $\vec m$ est aligné avec l'axe de la bobine. Sachant que la bille roule (rotation propre autour de $\vec z_1$), quelle orientation de $\vec m$ permet de balayer le plan du tore ? Comment maximiser (m, N, vitesse de passage) ?

#### Solution

Le champ de vitesses $\{V_{2/1}\}_{G} = \{\omega_{2/1}\vec z_1\,;\,R\dot\theta\vec y_b\}$ comporte une **translation de G selon la tangente $\vec y_b$ au tore**, à la vitesse $R\dot\theta$ : la bille traverse donc successivement les bobines réparties sur le tore (bobinages d'axes tangents), et le flux embrassé par chaque bobine varie avec $\theta$. Le mouvement relatif de la bille dans le tore est **adapté** à la conversion d'énergie.

La conversion est maximale si l'axe polaire $\vec m$ de la bille est aligné avec l'axe de la bobine, c'est-à-dire avec la tangente $\vec y_b$ au passage de la bobine. Comme la bille roule sans glisser, elle tourne sur elle-même autour de $\vec z_1$ à la vitesse $\omega_{2/1} = -(R/R_b)\dot\theta$ : si $\vec m$ est dans le plan du tore (perpendiculaire à $\vec z_1$), cette rotation propre balaye $\vec m$ dans ce plan et l'amène périodiquement dans l'alignement de la tangente.

**Pour maximiser la conversion** : orienter $\vec m$ dans le plan du tore ($\vec m\perp\vec z_1$) de sorte qu'il soit aligné avec l'axe de la bobine au passage de celle-ci (flux maximal), et maximiser le moment $m$, le nombre de spires N et la vitesse de passage $R\dot\theta$ (la puissance extraite croît avec $m$, $N$ et $v^2$, cf. Q6).

**III.3 — Moment d'inertie de la bille.** On note $\rho = GM$, $\alpha = (\vec x_1,\vec{GP})$ et $\beta = (\vec z_1,\vec{GM})$ (coordonnées sphériques de M dans le repère $(G,\vec x_1,\vec y_1,\vec z_1)$).

### Q23

> [!INDICATION]
> P est le projeté orthogonal de M sur le plan $(G,\vec x_1,\vec y_1)$ : dans le triangle rectangle GMP, exprimer $GP$ et la cote $z$ en fonction de $\rho$ et $\beta$.

> [!INDICATION]
> Dans le plan, projeter GP selon $\vec x_1$ et $\vec y_1$ avec l'angle $\alpha$.

#### Solution

P est le projeté orthogonal de M sur le plan $(G,\vec x_1,\vec y_1)$. Par définition de $\beta = (\vec z_1,\vec{GM})\in[0,\pi]$ : $z = \vec{GM}\cdot\vec z_1 = \rho\cos\beta$ et, dans le triangle GPM rectangle en P, $GP = \rho\sin\beta \geqslant 0$. Puis, dans le plan, $\alpha = (\vec x_1,\vec{GP})$ donne $x = GP\cos\alpha$ et $y = GP\sin\alpha$. Finalement :

$$\boxed{x = \rho\cos\alpha\sin\beta,\quad y = \rho\sin\alpha\sin\beta,\quad z = \rho\cos\beta}$$

### Q24

> [!INDICATION]
> Calculer les neuf dérivées partielles de $(x,y,z)$ par rapport à $(\rho,\alpha,\beta)$ et assembler la matrice jacobienne.

> [!INDICATION]
> Calculer le déterminant (développement selon une ligne/colonne) et faire apparaître $\sin^2\beta+\cos^2\beta = 1$.

#### Solution

La matrice jacobienne $J = \frac{\partial(x,y,z)}{\partial(\rho,\alpha,\beta)}$ vaut

$$J = \begin{pmatrix}
\cos\alpha\sin\beta & -\rho\sin\alpha\sin\beta & \rho\cos\alpha\cos\beta\\
\sin\alpha\sin\beta & \rho\cos\alpha\sin\beta & \rho\sin\alpha\cos\beta\\
\cos\beta & 0 & -\rho\sin\beta
\end{pmatrix}.$$

En développant le déterminant selon la première colonne, les trois mineurs donnent respectivement $-\rho^2\cos\alpha\sin^2\beta$, $\rho^2\sin\alpha\sin^2\beta$ et $-\rho^2\sin\beta\cos\beta$, d'où

$$
\begin{aligned}
\det J &= -\rho^2\sin\beta\left(\cos^2\alpha\sin^2\beta + \sin^2\alpha\sin^2\beta + \cos^2\beta\right)\\
&= -\rho^2\sin\beta\left(\sin^2\beta+\cos^2\beta\right).
\end{aligned}
$$

$$\boxed{\det J = -\rho^2\sin\beta}$$

> [!METHODE]
> Le jacobien des coordonnées sphériques vaut $-\rho^2\sin\beta$ (valeur absolue $\rho^2\sin\beta$ sur $[0,\pi]$) : c'est le volume élémentaire $dV = \rho^2\sin\beta\,d\rho\,d\alpha\,d\beta$.

### Q25

> [!INDICATION]
> Exprimer $d(M,G\vec z_1)^2 = x^2+y^2$ en coordonnées sphériques, et $|\det J|$. Quelles sont les bornes d'intégration de la bille (boule de rayon $R_b$) ?

> [!INDICATION]
> Séparer les trois intégrales simples (en $\rho$, $\alpha$, $\beta$) pour conclure.

#### Solution

La distance à l'axe $(G,\vec z_1)$ vaut $d(M,G\vec z_1)^2 = x^2+y^2 = \rho^2\sin^2\beta$, et $|\det J| = \rho^2\sin\beta$ (car $\sin\beta \geq 0$ sur $[0,\pi]$). Les bornes de la bille (boule de rayon $R_b$) sont $\rho\in[0,R_b]$, $\alpha\in[0,2\pi]$, $\beta\in[0,\pi]$. Ainsi

$$I(G,\vec z_1) = \xi\int_0^{R_b}\!\!\int_0^{2\pi}\!\!\int_0^{\pi}\rho^2\sin^2\beta\cdot\rho^2\sin\beta\;d\beta\,d\alpha\,d\rho = \xi\cdot\frac{R_b^5}{5}\cdot 2\pi\int_0^{\pi}\sin^3\beta\,d\beta.$$

$$\boxed{I(G,\vec z_1) = \frac{2\pi\xi R_b^5}{5}\int_0^{\pi}\sin^3\beta\,d\beta}$$

### Q26

> [!INDICATION]
> Utiliser les formules d'Euler $\sin x = \frac{e^{ix}-e^{-ix}}{2i}$ et développer le cube $(e^{ix}-e^{-ix})^3$.

> [!INDICATION]
> Regrouper les termes pour faire apparaître $\sin x$ et $\sin 3x$.

#### Solution

Formules d'Euler : $\sin x = \frac{e^{ix}-e^{-ix}}{2i}$. Alors

$$
\begin{aligned}
\sin^3x &= \frac{(e^{ix}-e^{-ix})^3}{(2i)^3} = \frac{e^{3ix}-3e^{ix}+3e^{-ix}-e^{-3ix}}{-8i}\\
&= \frac{3(e^{ix}-e^{-ix})-(e^{3ix}-e^{-3ix})}{8i}.
\end{aligned}
$$

En réexprimant avec des sinus :

$$\boxed{\sin^3x = \frac{3\sin x-\sin 3x}{4}}$$

### Q27

> [!INDICATION]
> Injecter Q26 dans l'intégrale de Q25 et primitiver ($\int\sin$ et $\int\sin3\beta$ sur $[0,\pi]$).

> [!INDICATION]
> Exprimer la masse volumique $\xi$ en fonction de la masse $m_b$ de la bille (volume $\frac43\pi R_b^3$) pour conclure.

#### Solution

D'après Q25 et Q26 :

$$
\begin{aligned}
I(G,\vec z_1) &= \frac{2\pi\xi R_b^5}{5}\int_0^{\pi}\frac{3\sin\beta-\sin3\beta}{4}\,d\beta\\
&= \frac{2\pi\xi R_b^5}{20}\left[-3\cos\beta+\frac{\cos3\beta}{3}\right]_0^{\pi}\\
&= \frac{\pi\xi R_b^5}{10}\left(6-\frac{2}{3}\right) = \frac{8\pi\xi R_b^5}{15}.
\end{aligned}
$$

La masse de la bille homogène est $m_b = \xi\cdot\frac{4}{3}\pi R_b^3$, donc $\xi = \frac{3m_b}{4\pi R_b^3}$, et

$$I(G,\vec z_1) = \frac{8\pi R_b^5}{15}\cdot\frac{3m_b}{4\pi R_b^3} = \frac{2}{5}m_bR_b^2.$$

$$\boxed{I(G,\vec z_1) = \frac{2}{5}m_bR_b^2}$$

**III.4 — Comportement dynamique de la bille.** Le tenseur d'inertie de la bille en G est $\mathcal I_2(G) = \frac{2}{5}m_bR_b^2\,\mathrm{Id}$ dans toute base orthonormée directe.

### Q28

> [!INDICATION]
> Composition des mouvements : ajouter les vecteurs rotation, et pour la vitesse de G, écrire $\vec V(G\in2/0) = \vec V(G\in2/1) + \vec V(G\in1/0)$ avec $\vec V(G\in1/0) = \vec V(O\in1/0) + \vec\Omega(1/0)\wedge\vec{OG}$.

#### Solution

Par composition des mouvements :

$$\vec\Omega(2/0) = \vec\Omega(2/1)+\vec\Omega(1/0) = \left(\dot\phi-\frac{R}{R_b}\dot\theta\right)\vec z_1,$$

et, avec $\vec V(G\in 1/0) = \vec V(O\in 1/0) + \vec\Omega(1/0)\wedge\vec{OG} = \ell\dot\phi\,\vec x_1 + R\dot\phi\,\vec y_b$ (Q20) :

$$\vec V(G\in 2/0) = \vec V(G\in 2/1)+\vec V(G\in 1/0) = \ell\dot\phi\,\vec x_1 + R(\dot\theta+\dot\phi)\vec y_b.$$

$$\boxed{\{V_{2/0}\}_{G} = \begin{pmatrix}\left(\dot\phi-\frac{R}{R_b}\dot\theta\right)\vec z_1\\ \ell\dot\phi\,\vec x_1+R(\dot\theta+\dot\phi)\vec y_b\end{pmatrix}}$$

### Q29

> [!INDICATION]
> Le moment cinétique en G vaut $\vec\sigma(G,2/0) = \mathcal I_2(G)\cdot\vec\Omega(2/0)$ (tenseur isotropique de la bille) ; le torseur cinétique a pour résultante la quantité de mouvement $m_b\vec V(G,2/0)$.

#### Solution

Le moment cinétique au point G (G centre de masse, tenseur isotropique) :

$$\vec\sigma(G,2/0) = \mathcal I_2(G)\cdot\vec\Omega(2/0) = \frac{2}{5}m_bR_b^2\left(\dot\phi-\frac{R}{R_b}\dot\theta\right)\vec z_1.$$

Le torseur cinétique au point G a pour éléments la quantité de mouvement $\vec p = m_b\vec V(G,2/0)$ et le moment cinétique :

$$\boxed{\{\mathcal C_{2/0}\}_{G} = \begin{pmatrix}m_b\left(\ell\dot\phi\,\vec x_1+R(\dot\theta+\dot\phi)\vec y_b\right)\\ \frac{2}{5}m_bR_b^2\left(\dot\phi-\frac{R}{R_b}\dot\theta\right)\vec z_1\end{pmatrix}}$$

### Q30

> [!INDICATION]
> Le moment dynamique est la dérivée du moment cinétique dans le référentiel galiléen $\mathcal R_0$ ; remarquer que $\vec z_1$ est fixe dans $\mathcal R_0$.

#### Solution

L'axe $\vec z_1$ du pivot est fixe dans $\mathcal R_0$ (la rotation de $S_1$ se fait autour de $\vec z_1$), donc en dérivant dans $\mathcal R_0$ :

$$\vec\delta(G,2/0) = \frac{d\vec\sigma(G,2/0)}{dt}\bigg|_{\mathcal R_0} = \frac{2}{5}m_bR_b^2\left(\ddot\phi-\frac{R}{R_b}\ddot\theta\right)\vec z_1.$$

$$\boxed{\vec\delta(G,2/0) = \frac{2}{5}m_bR_b^2\left(\ddot\phi-\frac{R}{R_b}\ddot\theta\right)\vec z_1}$$

**III.5 — Étude des conditions de roulement de la bille.**

**III.5.1 — Estimation du coefficient de frottement (régression linéaire).** On dispose de n mesures $(x_i,y_i)$ du couple (effort normal, effort tangentiel) ; on cherche $Y = aX+b$ minimisant $D(a,b) = \sum_{i=1}^n (y_i-ax_i-b)^2$ (moindres carrés). Notations : $\bar x = \frac1n\sum x_i$, $\bar y = \frac1n\sum y_i$, $m_x = \frac1n\sum x_i^2$, $m_y = \frac1n\sum y_i^2$, $e = \frac1n\sum x_iy_i$. Rappel de cours : un point critique d'une fonction $C^1$ s'obtient en annulant ses dérivées partielles ; une matrice symétrique réelle est diagonalisable (théorème spectral) et det/trace sont invariants par similitude ; si les deux valeurs propres de la hessienne en un point critique sont strictement positives, ce point est un minimum (résultat admis par l'énoncé) ; inégalité de Cauchy-Schwarz : $(\sum u_iv_i)^2 \leqslant (\sum u_i^2)(\sum v_i^2)$, avec égalité ssi $(u_i)$ et $(v_i)$ liés.

### Q31

> [!INDICATION]
> Annuler $\frac{\partial D}{\partial a}$ et $\frac{\partial D}{\partial b}$ : faire apparaître $\bar x$, $\bar y$, $m_x$, $e$.

> [!INDICATION]
> Résoudre le système linéaire 2×2 en (a,b) ; l'unicité vient de $m_x - \bar x^2 > 0$ (Q35).

#### Solution

$D$ est polynomiale en $(a,b)$. Les dérivées partielles s'annulent en un point critique :

$$
\begin{aligned}
\frac{\partial D}{\partial a} = -2\sum_{i=1}^n x_i(y_i-ax_i-b) &= 0 \iff e - a\,m_x - b\,\bar x = 0,\\
\frac{\partial D}{\partial b} = -2\sum_{i=1}^n (y_i-ax_i-b) &= 0 \iff \bar y - a\,\bar x - b = 0.
\end{aligned}
$$

La seconde équation donne $b = \bar y - a\bar x$ ; en reportant dans la première :

$$a(m_x-\bar x^2) = e-\bar x\bar y.$$

Comme $m_x-\bar x^2 > 0$ (prouvé en Q35), le système a une unique solution, le point critique $(\hat a,\hat b)$ :

$$\boxed{\hat a = \frac{e-\bar x\bar y}{m_x-\bar x^2},\qquad \hat b = \bar y-\hat a\bar x}$$

### Q32

> [!INDICATION]
> $D$ est polynomiale donc $C^2$ : que dit le théorème de Schwarz sur les dérivées croisées ? En déduire que H est symétrique réelle, puis conclure avec le théorème spectral.

#### Solution

$D$ est une fonction polynomiale, donc de classe $C^2$ sur $\mathbb{R}^2$. D'après le **théorème de Schwarz**, $\frac{\partial^2D}{\partial a\partial b} = \frac{\partial^2D}{\partial b\partial a}$ en tout point : la matrice hessienne $H(a,b)$ est **symétrique réelle**. Toute matrice symétrique réelle est diagonalisable dans une base orthonormée (théorème spectral) : $H(a,b)$ est diagonalisable en tout point $(a,b)$.

### Q33

> [!INDICATION]
> $H(\hat a,\hat b)$ est diagonalisable de valeurs propres $\lambda,\mu$ : elle est semblable à $\mathrm{diag}(\lambda,\mu)$. Quels invariants de similitude donnent le déterminant et la trace ?

#### Solution

$H(\hat a,\hat b)$ étant diagonalisable de valeurs propres $\lambda$ et $\mu$, elle est semblable à $\mathrm{diag}(\lambda,\mu)$. Le déterminant et la trace sont des invariants de similitude, donc

$$\boxed{\det H(\hat a,\hat b) = \lambda\mu,\qquad \mathrm{tr}\,H(\hat a,\hat b) = \lambda+\mu}$$

### Q34

> [!INDICATION]
> Calculer les trois dérivées secondes de $D(a,b) = \sum (y_i - ax_i - b)^2$ (attention aux signes).

#### Solution

Les dérivées secondes de $D$ :

$$
\begin{aligned}
\frac{\partial^2D}{\partial a^2} &= 2\sum_{i=1}^n x_i^2 = 2n\,m_x,\\
\frac{\partial^2D}{\partial b^2} &= 2n,\\
\frac{\partial^2D}{\partial a\partial b} = \frac{\partial^2D}{\partial b\partial a} &= 2\sum_{i=1}^n x_i = 2n\,\bar x.
\end{aligned}
$$

$$\boxed{H = \begin{pmatrix}2n\,m_x & 2n\,\bar x\\ 2n\,\bar x & 2n\end{pmatrix} = 2n\begin{pmatrix}m_x & \bar x\\ \bar x & 1\end{pmatrix}}$$

### Q35

> [!INDICATION]
> Appliquer Cauchy-Schwarz aux vecteurs $(x_1,\dots,x_n)$ et $(1,\dots,1)$ : que vaut $\sum x_i$ et $\sum x_i^2$ en fonction de $\bar x$ et $m_x$ ?

> [!INDICATION]
> Cas d'égalité de Cauchy-Schwarz : $(x_i)$ lié à $(1)$. Comme les mesures ne sont pas toutes identiques, l'inégalité est stricte. En déduire le signe de $\det H$.

#### Solution

Inégalité de **Cauchy-Schwarz** appliquée aux vecteurs $(x_1,\dots,x_n)$ et $(1,\dots,1)$ de $\mathbb{R}^n$ :

$$\left(\sum_{i=1}^n x_i\right)^2 \leqslant \left(\sum_{i=1}^n x_i^2\right)\left(\sum_{i=1}^n 1^2\right),$$

soit $(n\bar x)^2 \leqslant (n\,m_x)\,n$, c'est-à-dire

$$\boxed{\bar x^2 \leqslant m_x}$$

**Cas d'égalité** : la famille $(x_i)$ est liée à $(1,\dots,1)$, c'est-à-dire tous les $x_i$ sont égaux. Or les mesures de l'effort normal n'ont pas toutes donné le même résultat, donc l'inégalité est **stricte** :

$$\bar x^2 < m_x.$$

On en déduit $\det H = 4n^2(m_x-\bar x^2) > 0$.

> [!METHODE]
> $\bar x^2 \leqslant m_x$ n'est autre que « la moyenne des carrés domine le carré de la moyenne », conséquence de Cauchy-Schwarz (ou de la positivité de la variance).

### Q36

> [!INDICATION]
> Avec Q33 : $\lambda\mu = \det H$ et $\lambda+\mu = \mathrm{tr}\,H$. Quels signes obtient-on (Q34, Q35) ? En déduire $\lambda>0$, $\mu>0$.

> [!INDICATION]
> Conclure avec le résultat admis par l'énoncé : deux valeurs propres strictement positives donnent un minimum au point critique.

#### Solution

D'après Q33, $\lambda\mu = \det H > 0$ (Q35) et $\lambda+\mu = \mathrm{tr}\,H = 2n(m_x+1) > 0$. Les deux valeurs propres sont donc de même signe (produit positif) et leur somme est positive : $\lambda > 0$ et $\mu > 0$.

D'après le résultat admis par l'énoncé (deux valeurs propres strictement positives), le point critique $(\hat a,\hat b)$ correspond à un **minimum** de $D$. Vérification directe : en notant $r_i = y_i-\hat ax_i-\hat b$, les équations du point critique s'écrivent $\sum r_ix_i = 0$ et $\sum r_i = 0$, d'où, pour tous réels $h$ et $k$, $D(\hat a+h,\hat b+k) = D(\hat a,\hat b)+\sum_{i=1}^n(hx_i+k)^2 \geqslant D(\hat a,\hat b)$ ; le minimum est global :

$$\boxed{D\ \text{atteint son minimum en }(\hat a,\hat b)}$$

### Q37

> [!INDICATION]
> Appliquer les formules de Q31 aux valeurs $\bar x = 0{,}60$, $\bar y = 0{,}12$, $m_x = 0{,}37$, $e = 0{,}0741$ : calculer d'abord $\bar x\bar y$ et $m_x - \bar x^2$.

> [!INDICATION]
> L'ordonnée à l'origine $\hat b$ est-elle négligeable ? Peut-on conclure à la proportionnalité $Y \approx aX$ ? (cohérence avec $f = 0{,}2$)

#### Solution

Valeurs numériques : $\bar x = 0{,}60$ ; $\bar y = 0{,}12$ ; $m_x = 0{,}37$ ; $e = 0{,}0741$.

$$
\begin{aligned}
\hat a &= \frac{e-\bar x\bar y}{m_x-\bar x^2} = \frac{0{,}0741-0{,}60\times0{,}12}{0{,}37-0{,}60^2} = \frac{0{,}0741-0{,}072}{0{,}37-0{,}36} = \frac{0{,}0021}{0{,}01} = 0{,}21,\\
\hat b &= \bar y-\hat a\bar x = 0{,}12-0{,}21\times0{,}60 = 0{,}12-0{,}126 = -0{,}006.
\end{aligned}
$$

$$\boxed{\hat a = 0{,}21,\qquad \hat b = -0{,}006 \approx 0}$$

L'ordonnée à l'origine est négligeable devant les valeurs usuelles de la droite (pour $\bar x = 0{,}6$, $\hat a\bar x = 0{,}126 \gg |\hat b|$) : **oui**, on peut raisonnablement affirmer que l'effort tangentiel est proportionnel à l'effort normal, $Y \approx 0{,}21\,X$. La pente $0{,}21$ est d'ailleurs cohérente avec le coefficient de frottement $f = 0{,}2$ estimé ensuite.

### Q38

> [!INDICATION]
> Développer $(x_i-\bar x)(y_i-\bar y)$ et utiliser les définitions de $\bar x$, $\bar y$, $e$ pour simplifier.

#### Solution

En développant :

$$
\begin{aligned}
c = \frac1n\sum_{i=1}^n (x_i-\bar x)(y_i-\bar y) &= \frac1n\sum x_iy_i - \bar x\frac1n\sum y_i - \bar y\frac1n\sum x_i + \bar x\bar y\\
&= e - \bar x\bar y - \bar y\bar x + \bar x\bar y.
\end{aligned}
$$

$$\boxed{c = e-\bar x\bar y}$$

### Q39

> [!INDICATION]
> Quel indicateur du cours de probabilité mesure la pertinence d'une dépendance affine entre deux variables ? L'exprimer avec $c$, $v_x$, $v_y$.

> [!INDICATION]
> Calculer $v_x = m_x - \bar x^2$, $c = e - \bar x\bar y$, puis $r$ avec $v_y = 4{,}9\times10^{-4}$. Conclure (|r| proche de 1 ? cohérence avec Coulomb ?).

#### Solution

L'outil du cours de probabilité est le **coefficient de corrélation linéaire** (de Bravais-Pearson) :

$$r = \frac{\mathrm{cov}(X,Y)}{\sqrt{V(X)\,V(Y)}} = \frac{c}{\sqrt{v_x v_y}}.$$

Application numérique : $v_x = m_x-\bar x^2 = 0{,}37-0{,}36 = 0{,}010$ ; $c = e-\bar x\bar y = 0{,}0021$ ; $v_y = 4{,}9\times10^{-4}$. Donc

$$r = \frac{0{,}0021}{\sqrt{0{,}010\times4{,}9\times10^{-4}}} = \frac{21\times10^{-4}}{\sqrt{49\times10^{-7}}} = \frac{21\times10^{-4}}{7\sqrt{10}\times10^{-4}} = \frac{3}{\sqrt{10}} \approx 0{,}95\quad(\text{valeur donnée par l'énoncé}).$$

$$\boxed{r \approx 0{,}95}$$

$|r|$ est très proche de 1 : la dépendance affine entre X et Y est forte. (On a toujours $|r| \leqslant 1$, avec égalité si et seulement si $Y$ est presque sûrement une fonction affine de $X$.) **L'hypothèse d'une relation de dépendance affine est donc raisonnable**, d'autant qu'elle est cohérente avec le modèle de Coulomb (effort tangentiel proportionnel à l'effort normal, pente $\approx f \approx 0{,}2$).

**III.5.2 — Conditions de roulement sans glissement.** On note N et T les efforts de contact normal et tangentiel exercés par le bâti $S_1$ sur la bille $S_2$ au point de contact I ; $\vec F_{fer}$ l'effort d'attraction du rail ferromagnétique ; $f = 0{,}2$ le coefficient de frottement de glissement. Rappel de cours : modèle de Coulomb — à la limite du glissement, $|T| = fN$ ; le frottement s'oppose au mouvement relatif de glissement au point de contact ; réduction d'un torseur : $\vec C(G) = \vec C(I) + \vec{GI}\wedge\vec R$.

### Q40

> [!INDICATION]
> À la limite du glissement, $|T| = fN$. Avec $\omega_{2/1} < 0$, quel est le sens du glissement relatif au point I (utiliser $\vec\Omega\wedge\vec{GI}$) ? En déduire le sens du frottement sur la bille.

> [!INDICATION]
> Écrire le torseur de contact en I (moment nul en I, contact ponctuel), puis le réduire au point G ($\vec{GI} = R_b\vec x_b$).

#### Solution

Modèle de Coulomb **à la limite du glissement** : la composante tangentielle vaut $|T| = fN$. Avec $\omega_{2/1} < 0$, le point matériel de la bille situé en I tend à glisser selon $\omega_{2/1}\vec z_1\wedge\vec{GI} \propto -\vec y_b$ ; le frottement exercé par la paroi sur la bille est donc dirigé selon $+\vec y_b$. Au point de contact I (contact ponctuel, moment nul en I) :

$$\vec R = -N\vec x_b + fN\vec y_b.$$

Réduction au point G : $\vec C(G) = \vec{GI}\wedge\vec R = R_b\vec x_b\wedge(-N\vec x_b+fN\vec y_b) = fNR_b\,\vec z_1$. D'où

$$\boxed{\{T_{S_1\to S_2}\}_{G} = \begin{pmatrix}-N\vec x_b+fN\vec y_b\\ fNR_b\,\vec z_1\end{pmatrix}}$$

### Q41

> [!INDICATION]
> Démarche : théorème du moment dynamique en G projeté sur $\vec z_1$ (le poids et $\vec F_{fer}$ sont appliqués en G, moment nul) pour relier T au couple d'induction ; puis imposer la condition de Coulomb $|T|\leqslant fN$.

> [!INDICATION]
> À la limite du glissement (cas dimensionnant quasi-statique), en déduire $N_{min}$ en fonction de $C_{ind}$, $f$, $R_b$. Quel rôle joue le rail ferromagnétique ?

#### Solution

**Démarche** :

1. Théorème du moment dynamique appliqué à $S_2$ dans $\mathcal R_0$, au point G, projeté sur $\vec z_1$. Le poids et $\vec F_{fer}$ sont appliqués en G (moment nul en G) ; il reste le moment du contact et le couple d'induction $-C_{ind}\vec z_1$ :

$$
\begin{aligned}
\vec\delta(G,2/0)\cdot\vec z_1 &= R_b T - C_{ind},\\
\frac{2}{5}m_bR_b^2\left(\ddot\phi-\frac{R}{R_b}\ddot\theta\right) &= R_b T - C_{ind}.
\end{aligned}
$$

2. La condition de roulement sans glissement (Coulomb) exige $|T| \leqslant fN$, donc il faut

$$fN \geqslant |T| = \frac{1}{R_b}\left|C_{ind} + \frac{2}{5}m_bR_b^2\left(\ddot\phi-\frac{R}{R_b}\ddot\theta\right)\right|.$$

3. L'effort normal minimal est atteint à la limite du glissement ; dans le cas dimensionnant (quasi-statique, terme d'inertie négligeable devant le couple induit) :

$$\boxed{N_{\min} = \frac{1}{fR_b}\left|C_{ind} + \frac{2}{5}m_bR_b^2\left(\ddot\phi-\frac{R}{R_b}\ddot\theta\right)\right| \approx \frac{|C_{ind}|}{fR_b}}$$

C'est précisément le rôle du rail ferromagnétique que de fournir cet effort normal (à l'équilibre radial, $N \approx F_{fer}$ augmenté des termes d'inertie centrifuge).

La figure 10 donne la valeur simulée de la force attractive $F_{fer}$ en fonction de l'orientation magnétique $\beta$ de la bille ; on cherche $g:\beta\mapsto F_{fer}$ sous la forme $g(\beta) = a+b\cos(c\beta)$.

### Q42

> [!INDICATION]
> La force d'attraction d'un rail ferromagnétique (matériau doux) sur un aimant dépend-elle du sens de $\vec m$ ? Que représente $\beta \to \beta+\pi$ pour la bille ? En déduire la périodicité.

> [!INDICATION]
> Pour la parité : quel plan de symétrie possède le rail, et que devient l'angle $\beta$ par cette symétrie ?

#### Solution

La force d'attraction exercée par le rail ferromagnétique (matériau doux) sur la bille ne dépend pas du **sens** de $\vec m$ : le rail attire indifféremment les deux pôles de l'aimant.

- Tourner la bille d'un demi-tour ($\beta \to \beta+\pi$) revient à inverser $\vec m$ (échange des pôles), ce qui ne change pas la force : $g(\beta+\pi) = g(\beta)$, $g$ est **π-périodique**.
- Le plan passant par G et perpendiculaire au rail est un plan de symétrie du rail (figure 6). La symétrie par rapport à ce plan transforme l'axe polaire d'angle $\beta$ en celui d'angle $-\beta$ (à l'échange des pôles près, sans effet) et conserve la force d'attraction : $g(-\beta) = g(\beta)$, $g$ est **paire**.

$$\boxed{g\text{ est paire et }\pi\text{-périodique}}$$

(Cohérent avec la figure 10, tracée sur $[0,\pi/2]$ : tangentes horizontales en $0$ et en $\pi/2$.)

### Q43

> [!INDICATION]
> La période de $\beta\mapsto\cos(c\beta)$ est $2\pi/c$ : égaler à π pour trouver c exactement.

> [!INDICATION]
> Lire deux valeurs sur la figure 10 (par ex. en $\beta=0$ et au maximum en $\beta=\pi/2$) et résoudre $a+b = g(0)$, $a-b = g(\pi/2)$ pour trouver a et b.

#### Solution

Périodicité π et forme $a+b\cos(c\beta)$ : la période de $\beta\mapsto\cos(c\beta)$ est $2\pi/c$, donc $2\pi/c = \pi$, soit

$$\boxed{c = 2}$$

Lecture sur la figure 10 : minimum $g(0) \approx 0{,}16$ N et maximum $g(\pi/2) \approx 0{,}36$ N. Les deux équations $a+b \approx 0{,}16$ et $a-b \approx 0{,}36$ donnent

$$\boxed{a \approx 0{,}26\ \mathrm{N},\qquad b \approx -0{,}10\ \mathrm{N}}$$

$$\boxed{g(\beta) \approx 0{,}26-0{,}10\cos(2\beta)\ \mathrm{(N)}}$$

> [!METHODE]
> Une fonction paire et π-périodique se représente naturellement en série de cosinus de rangs pairs : ici un seul terme suffit, $a+b\cos(2\beta)$ : $a$ est la valeur moyenne de la courbe et $|b|$ sa demi-amplitude.

**III.6 — Puissance mécanique extraite.** La puissance dissipée (prélèvement d'énergie) est modélisée par un frottement visqueux : $P_e = -c_e\|\vec V(G,2/1)\|^2$. Rappel de cours : énergie cinétique d'un solide (formule de König) $E_c = \frac12 m\|\vec V(G)\|^2 + \frac12\vec\Omega\cdot\mathcal I(G)\cdot\vec\Omega$ ; énergie potentielle de pesanteur $E_p = mgh$ ; théorème de l'énergie cinétique dans un référentiel galiléen.

### Q44

> [!INDICATION]
> Appliquer la formule de König à $S_2$ dans $\mathcal R_0$ : énergie de translation de G (Q28) + énergie de rotation propre (tenseur d'inertie isotrope).

> [!INDICATION]
> Pour le carré de la norme de $\vec V(G,2/0) = \ell\dot\phi\vec x_1 + R(\dot\theta+\dot\phi)\vec y_b$, calculer le produit scalaire $\vec x_1\cdot\vec y_b = -\sin\theta$ (ne pas oublier le terme croisé).

#### Solution

Énergie cinétique de $S_2$ dans le référentiel galiléen $\mathcal R_0$ (formule de König, G centre de masse) :

$$E_c = \frac12 m_b\|\vec V(G,2/0)\|^2 + \frac12\vec\Omega(2/0)\cdot\mathcal I_2(G)\cdot\vec\Omega(2/0).$$

D'après Q28, avec $\vec x_1\cdot\vec y_b = -\sin\theta$ :

$$\|\vec V(G,2/0)\|^2 = \ell^2\dot\phi^2 + R^2(\dot\theta+\dot\phi)^2 - 2\ell R\dot\phi(\dot\theta+\dot\phi)\sin\theta,$$

et $\vec\Omega(2/0)\cdot\mathcal I_2(G)\cdot\vec\Omega(2/0) = \frac25 m_bR_b^2\left(\dot\phi-\frac{R}{R_b}\dot\theta\right)^2$. Finalement :

$$\boxed{E_c = \frac12 m_b\Big[\ell^2\dot\phi^2+R^2(\dot\theta+\dot\phi)^2-2\ell R\dot\phi(\dot\theta+\dot\phi)\sin\theta\Big]+\frac15 m_bR_b^2\left(\dot\phi-\frac{R}{R_b}\dot\theta\right)^2}$$

> [!PIEGE]
> $\vec x_1$ et $\vec y_b$ ne sont pas orthogonaux en général ($\vec x_1\cdot\vec y_b = -\sin\theta$) : le terme croisé du carré de la norme est facile à oublier.

### Q45

> [!INDICATION]
> Exprimer $\vec{O_0G} = -\ell\vec y_1 + R\vec x_b$ dans la base de $\mathcal R_0$ (faire apparaître $\phi$ et $\theta+\phi$) et en déduire l'altitude $h_G$ de G.

> [!INDICATION]
> $E_p = m_bg(h_G - h_B)$ avec $h_B = -(R+\ell)$ (point B défini par $\vec{O_0B} = -(R+\ell)\vec y_0$, où $E_p = 0$).

#### Solution

Exprimons la position de G dans $\mathcal R_0$ : $\vec y_1 = -\sin\phi\,\vec x_0+\cos\phi\,\vec y_0$ et $\vec x_b = \cos(\theta+\phi)\vec x_0+\sin(\theta+\phi)\vec y_0$, donc

$$\vec{O_0G} = -\ell\vec y_1+R\vec x_b = (\ell\sin\phi+R\cos(\theta+\phi))\vec x_0 + (-\ell\cos\phi+R\sin(\theta+\phi))\vec y_0.$$

L'altitude (composante selon $\vec y_0$, verticale ascendante, $\vec g = -g\vec y_0$) de G est $h_G = -\ell\cos\phi+R\sin(\theta+\phi)$. Le point B est défini par $\vec{O_0B} = -(R+\ell)\vec y_0$, donc $h_B = -(R+\ell)$. L'énergie potentielle de pesanteur, nulle pour $G=B$, est

$$E_p = m_bg(h_G-h_B) = m_bg\big[R(1+\sin(\theta+\phi))+\ell(1-\cos\phi)\big].$$

$$\boxed{E_p = m_bg\Big[R\big(1+\sin(\theta+\phi)\big)+\ell(1-\cos\phi)\Big]}$$

### Q46

> [!INDICATION]
> La puissance dissipée dans un contact est le comoment du torseur d'action (Q40) et du torseur cinématique $\{V_{2/1}\}$ : que vaut $\vec V(I\in 2/1)$ quand la bille roule sans glisser ? Exprimer aussi $P_e$ avec Q21.

#### Solution

La puissance dissipée au contact ponctuel est la puissance des inter-efforts entre $S_1$ et $S_2$ : comoment du torseur de l'action de contact (Q40, composante tangentielle $T$) et du torseur cinématique $\{V_{2/1}\}$. Le moment de l'action de contact étant nul en I :

$$P_{contact} = (-N\vec x_b+T\vec y_b)\cdot\vec V(I\in 2/1) = T\,(R\dot\theta+R_b\,\omega_{2/1}).$$

Avec le roulement sans glissement (Q21), $\vec V(I\in 2/1) = \vec 0$ :

$$\boxed{P_{contact} = T\,(R\dot\theta+R_b\,\omega_{2/1}) = 0\quad\text{(roulement sans glissement)}}$$

Le contact ne dissipe donc rien tant que la bille ne glisse pas (en cas de glissement, $P_{contact} = -fN\,|R\dot\theta+R_b\omega_{2/1}| < 0$). La seule puissance prélevée est celle du modèle visqueux de III.6, qui s'écrit avec Q21 :

$$P_e = -c_e\|\vec V(G,2/1)\|^2 = -c_eR^2\dot\theta^2.$$

### Q47

> [!INDICATION]
> Pour établir l'équation en $\theta$, appliquer le théorème de l'énergie cinétique à $S_2$ dans $\mathcal R_0$ : $\frac{dE_c}{dt} = \sum \mathcal P_{ext}$ (poids, rail, contact, induction). Attention : le bâti est mobile, ses actions sur la bille travaillent dans $\mathcal R_0$ ; comment éliminer N et T (moment dynamique au point I) ?

> [!INDICATION]
> L'équation obtenue est-elle linéaire ? Comment obtenir une solution approchée (linéarisation au voisinage d'un équilibre, régime sinusoïdal forcé, ou intégration numérique) ?

#### Solution

**Démarche** : appliquer le **théorème de l'énergie cinétique** à $S_2$ dans le référentiel galiléen $\mathcal R_0$ :

$$\frac{dE_c}{dt} = -\frac{dE_p}{dt} + \mathcal P(S_1\to S_2/\mathcal R_0),$$

avec $E_c$ calculée en Q44 et $E_p$ en Q45, l'excitation $\phi(t) = \phi_m\sin(\omega t)$ (Q19) étant connue. Attention au dernier terme : le contact ne dissipe rien et le prélèvement vaut $-c_eR^2\dot\theta^2$ (Q46), mais le bâti est mobile dans $\mathcal R_0$ et ses actions sur la bille y développent en plus une puissance d'entraînement (c'est par elle que le bras fournit de l'énergie à la bille), qui contient les inconnues N et T. On les élimine avec le principe fondamental ; le plus direct est le **théorème du moment dynamique appliqué à $S_2$ au point de contact I**, en projection sur $\vec z_1$, où N, T et $F_{fer}$ ont un moment nul. Dans le modèle de III.6 (roulement sans glissement, prélèvement représenté par la force visqueuse $-c_eR\dot\theta\,\vec y_b$ appliquée en G), on obtient une **équation différentielle d'ordre 2 en $\theta$** :

$$\frac75 m_bR\,\ddot\theta + c_eR\,\dot\theta + m_bg\cos(\theta+\phi) = m_b\left(\frac25R_b - R + \ell\sin\theta\right)\ddot\phi - m_b\ell\,\dot\phi^2\cos\theta.$$

Cette équation est **non linéaire** : $\theta$ y figure dans $\cos(\theta+\phi)$, $\sin\theta$ et $\cos\theta$ (et le couple d'induction, si on l'ajoute, dépend aussi de l'orientation de la bille).

**Solution approchée** : on **linéarise** l'équation au voisinage d'une position d'équilibre (petites oscillations de $\theta$, faible amplitude $\phi_m$) : on obtient une équation différentielle **linéaire du second ordre à coefficients constants**, avec un second membre sinusoïdal de pulsation $\omega = 5\pi$ ; on la résout alors en **régime sinusoïdal forcé** (notation complexe). Pour des amplitudes quelconques, on intègre numériquement l'équation non linéaire complète (schéma d'Euler ou de Runge-Kutta).

> [!METHODE]
> Face à une équation différentielle non linéaire avec une excitation périodique connue, la démarche standard est : TEC (ou PFD/PTM) → équation en θ → linéarisation au voisinage d'un équilibre → ED linéaire forcée résolue en régime sinusoïdal (complexes), ou intégration numérique si l'amplitude n'est pas petite.

## Bilan

- **Partie I** : sur un spectre FFT, l'amplitude d'une raie se lit en ordonnée (ici en g) et sa fréquence en abscisse ; les pics d'accélération correspondent aux impacts des pas. La longueur de foulée vaut $L = v/f_{pas} \approx 0{,}71$ m pour $v = 6{,}4$ km·h⁻¹ et $f_{pas} = 2{,}5$ Hz — ordre de grandeur cohérent. Le balancier des bras a une amplitude angulaire d'environ 30° à basse fréquence, bien adaptée à un récupérateur inertiel toroïdal.
- **Partie II** : le flux du dipôle aligné est $\Phi(z) = \frac{\mu_0mR_b^2}{2(z^2+R_b^2)^{3/2}}$ ; la f.e.m. induite vaut $e = -N\frac{d\Phi}{dt}$ (Faraday) et le courant $I = e/R_c$ s'oppose à la variation de flux (Lenz). La puissance extraite $P_e = A\frac{z^2}{(z^2+R_b^2)^5}$ est paire, maximale en $z = R_b/2$ avec $\max P_e = \frac{256A}{3125R_b^8}$, et tend vers 0 à l'infini (asymptote horizontale) ; l'énergie totale d'un passage vaut $E_e^T = \frac{5A\pi}{128R_b^7}$ (intégrales de Wallis). Le coefficient d'amortissement vaut $c_e = \frac{N^2}{R_c}\left(\frac{d\Phi}{dz}\right)^2$, maximal pour $m$ et N grands, $R_c$ faible et $z = \pm R_b/2$. La bille a deux positions d'équilibre ($\beta = 0$ et $\pi$), dont une stable selon le signe de I ; le couple d'induction y est nul.
- **Partie III** : roulement sans glisser dans le tore : $\omega_{2/1} = -\frac{R}{R_b}\dot\theta$ et $\vec V(G\in2/1) = R\dot\theta\vec y_b$ ; moment d'inertie de la bille $I = \frac25 m_bR_b^2$ (coordonnées sphériques, $\det J = -\rho^2\sin\beta$) ; torseurs cinématique/cinétique et moment dynamique obtenus par composition des mouvements. Régression linéaire : $\hat a = \frac{e-\bar x\bar y}{m_x-\bar x^2} = 0{,}21$, $\hat b \approx 0$ (proportionnalité), coefficient de corrélation $r = \frac{c}{\sqrt{v_xv_y}} \approx 0{,}95$. Roulement sans glissement (Coulomb) : il faut $N \geqslant N_{min} = \frac{C_{ind}}{fR_b}$, assuré par le rail ferromagnétique, dont la force vaut $g(\beta) \approx 0{,}26-0{,}10\cos(2\beta)$ N. Enfin $E_c$ et $E_p$ conduisent, par le théorème de l'énergie cinétique, à une équation différentielle d'ordre 2 non linéaire en $\theta$, linéarisable au voisinage d'un équilibre.

**Méthodes à retenir** : loi de Faraday et loi de Lenz (signe du courant induit) ; étude complète d'une fonction (parité, dérivée, équivalent, asymptote, maximum) ; changement de variable $z = R_b\tan u$ et intégrales de Wallis ($W_{n+1} = \frac{2n+1}{2n+2}W_n$, $W_n = \frac{(2n)!}{2^{2n+1}(n!)^2}\pi$) ; calcul d'un moment d'inertie en coordonnées sphériques (jacobien) ; cinématique du roulement sans glisser ($\vec V(I) = \vec 0$) et composition des torseurs ; moindres carrés (point critique, hessienne, signe des valeurs propres via Cauchy-Schwarz) et coefficient de corrélation ; modèle de Coulomb à la limite du glissement ; théorème de l'énergie cinétique et linéarisation d'une équation non linéaire.

**Prérequis à revoir si vous bloquez en reprise de sujet** : la réduction des torseurs et la composition des vitesses (Q20-Q30), le changement de variable trigonométrique (Q12), et le passage « somme des moindres carrés → point critique → hessienne → minimum » (Q31-Q36).





