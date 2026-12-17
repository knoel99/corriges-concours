# Mines-Ponts PSI — Physique 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d0ce1e0b9571d9f033c9f22d808cb06164491aa#diff-e4e30f05925005478183c4959c37d3ae12ff549d842a220d9fcf96547f02c56d) |

## Présentation du sujet

L’épreuve « Fourier dans tous ses états » dure trois heures, sans calculatrice. Une distinction aide à en comprendre le plan : dans les deux premières parties, la fréquence décrit une oscillation **dans le temps** ; dans la dernière, le rang d’un harmonique décrit une oscillation **le long de l’anneau**.

- **Q1 à Q7 — Échantillonnage.** On part d’un produit de cosinus pour construire le spectre d’un signal échantillonné. L’enjeu est de relier deux constats : deux sinusoïdes peuvent donner les mêmes valeurs aux instants de prélèvement ; deux copies du spectre peuvent empiéter l’une sur l’autre.
- **Q8 à Q14 — Acoustique.** Il faut linéariser les équations du fluide puis raccorder trois ondes au mouvement d’une cloison. Le signe de la vitesse réfléchie en Q11 conditionne tout le calcul du filtre.
- **Q15 à Q23 — Thermique.** Un bilan local conduit à deux problèmes différents : le profil stationnaire avec chauffage et pertes, puis la relaxation sans chauffage ni pertes. La géométrie est la même, mais pas les conditions physiques.

**Gestion possible du temps :** 45 minutes pour la partie I, une heure pour la partie II, 65 minutes pour la partie III et 10 minutes de relecture. Q7, Q8 et Q15 sont accessibles indépendamment des calculs voisins. En cas de blocage sur la fonction de transfert ou le bilan thermique, leur forme donnée par le sujet permet de poursuivre.

## Partie I — Analyse de Fourier et échantillonnage d’un signal électronique

On utilisera deux représentations : un axe des temps portant des valeurs espacées de $T_e$, et un axe des fréquences portant des raies ou des bandes. Toujours préciser l’unité ou la graduation de l’axe : une même suite de nombres n’a pas le même sens physique à deux cadences différentes.

### Q1

> [!INDICATION]
> Linéariser le produit de cosinus avant de placer la moindre raie. Quel est le coefficient de chacun des cosinus obtenus ?

#### Solution

En spectre unilatéral d’amplitude, un terme $A\cos(2\pi f t)$ de fréquence positive donne un trait de hauteur $\lvert A\rvert$ à l’abscisse $f$. Le signal initial a donc un seul trait. Pour le produit, l’identité trigonométrique donne
$$x_e(t)=\frac12\cos\big(2\pi(f_1-f_0)t\big)+\frac12\cos\big(2\pi(f_1+f_0)t\big).$$
La différence est positive puisque $f_1>f_0$. Le tableau donne les hauteurs en convention unilatérale.

| Spectre | en $f_0$ | en $f_1-f_0$ | en $f_1+f_0$ |
|---|---:|---:|---:|
| Signal initial | $1$ | — | — |
| Produit | — | $1/2$ | $1/2$ |

L’ordre des deux premières abscisses dépend de $f_1$ ; elles sont confondues si $f_1=2f_0$. Le produit donne deux raies de part et d’autre de la fréquence de multiplication, et non une raie à cette fréquence.

> [!METHODE]
> Une autre convention correcte est le spectre bilatéral : le cosinus initial a un poids $1/2$ en chacune des fréquences $\pm f_0$. Les cosinus du produit ont alors un poids $1/4$ en chacune de leurs fréquences signées. Ne pas changer de convention en cours de tracé.

Voici le diagramme bilatéral sur un axe commun pour $f_1>2f_0$, avec $d=f_1-f_0$ et $s=f_1+f_0$. Les raies du signal initial culminent à $1/2$, celles du produit à $1/4$.

```text
1/2                 │               │
1/4 │       │       │               │       │       │
  0 ┼───────┼───────┼───────┼───────┼───────┼───────┼──→ f
    −s      −d      −f₀     0       f₀      d       s
```

Si $f_0<f_1<2f_0$, les raies en $\pm d$ sont plus proches de zéro que celles en $\pm f_0$.

### Q2

> [!INDICATION]
> Calculer la phase du signal à l’instant $kT_e$. Quatre ou cinq points suffisent pour reconnaître chacune des suites.

> [!INDICATION]
> Pour comparer les tracés, graduer l’axe horizontal en périodes du signal initial, pas seulement en numéros d’échantillons.

#### Solution

Notons $T_0=1/f_0$. La figure 1 place le début de chaque fenêtre de largeur $T$ à l’instant $kT_e$. Puisque $T\ll T_e$, on assimile la fenêtre à un prélèvement en $kT_e$ de hauteur
$$x_e(kT_e)=\cos(2\pi k f_0/f_e).$$
Entre les fenêtres, le signal multiplié par $w$ est nul. Voici les éléments du tracé, à répéter périodiquement :

| Cadence | Temps entre deux points | Phase au point $k$ | Hauteurs pour $k=0,1,2,3,4$ |
|---|---|---|---|
| $4f_0$ | $T_0/4$ | $\pi k/2$ | $1,\ 0,\ -1,\ 0,\ 1$ |
| $2f_0$ | $T_0/2$ | $\pi k$ | $1,\ -1,\ 1,\ -1,\ 1$ |
| $4f_0/3$ | $3T_0/4$ | $3\pi k/2$ | $1,\ 0,\ -1,\ 0,\ 1$ |

Sur le même axe des temps, ↑, ↓ et · désignent les prélèvements de valeurs $+1$, $-1$ et $0$.

```text
4f₀    ↑  ·  ↓  ·  ↑  ·  ↓  ·  ↑  ·  ↓  ·  ↑
2f₀    ↑     ↓     ↑     ↓     ↑     ↓     ↑
4f₀/3  ↑        ·        ↓        ·        ↑
       ┬────────┬────────┬────────┬──→ t/T₀
       0        1        2        3
```

À la première cadence, un motif de quatre prélèvements occupe une période $T_0$. À la deuxième, on prélève alternativement le maximum et le minimum. À la troisième, le même motif de hauteurs qu’à la première cadence occupe **trois** périodes $T_0$. Il s’ajuste donc aussi à un cosinus de période $3T_0$.

Cette ambiguïté n’est pas une impression graphique : aux instants $kT_e$, changer $f_0$ en $f_e-f_0$ change la phase en $2\pi k-2\pi f_0 kT_e$, sans changer le cosinus. Or, dans le dernier cas, $f_e-f_0=f_0/3$. **Les prélèvements seuls ne permettent pas de distinguer les deux fréquences.**

### Q3

> [!INDICATION]
> Traiter séparément le terme constant de $w$ et ses deux premiers harmoniques. Appliquer Q1 à chaque produit.

> [!INDICATION]
> Suivre en particulier la raie située à gauche du centre $f_e$. De quel côté de la raie d’origine arrive-t-elle dans chacun des deux cas ?

#### Solution

Le terme $a_0$ de la série de $w$ multiplie simplement $x$ par une constante. Le terme d’indice $k\ge1$ produit la contribution
$$\frac{a_k}{2}\Big[\cos\big(2\pi(kf_e-f_0)t\big)+\cos\big(2\pi(kf_e+f_0)t\big)\Big].$$
Il faut donc tracer des paires de raies, et non des raies isolées en $kf_e$. En spectre unilatéral, voici les abscisses **en unités de $f_0$** :

| Origine des raies | Hauteur de chaque raie | $f_e=4f_0$ | $f_e=4f_0/3$ |
|---|---:|---|---|
| Terme constant | $\lvert a_0\rvert$ | $1$ | $1$ |
| Harmonique $1$ | $\lvert a_1\rvert/2$ | $3$ et $5$ | $1/3$ et $7/3$ |
| Harmonique $2$ | $\lvert a_2\rvert/2$ | $7$ et $9$ | $5/3$ et $11/3$ |

Les traits repèrent les abscisses. Le tableau donne leurs hauteurs. Comme en Q1, le spectre bilatéral partage chaque raie par moitié entre sa fréquence et son opposée.

```text
fₑ = 4f₀
    │       │       │       │       │
┬───┼───────┼───────┼───────┼───────┼──→ f/f₀
0   1       3       5       7       9

fₑ = 4f₀/3
    │       │       │       │               │
┬───┼───────┼───────┼───────┼───────────────┼──→ f/f₀
0   1/3     1       5/3     7/3             11/3
```

Pour lire le tableau, examinons le motif central bilatéral : ses raies extrêmes sont en $-f_0$ et $f_0$. Le motif suivant a ses extrémités en $f_e-f_0$ et $f_e+f_0$. À la première cadence, tout ce nouveau motif est à droite du premier. À la deuxième, sa raie de gauche entre dans l’intervalle du premier motif ; de même, les raies des motifs suivants s’intercalent.

Dans la fenêtre $[0,f_e]$, les raies $f_0$ et $f_e-f_0$ ont pour milieu $f_e/2$. Le repli s’effectue donc autour de **$f_e/2=2f_0/3$** dans le cas sous-échantillonné. La fréquence ramenée sous cette limite est $f_0/3$, celle trouvée dans le tracé temporel.

> [!PIEGE]
> « Chevauchement des motifs » ne veut pas dire ici « deux traits à la même abscisse ». Pour ce signal à une seule fréquence, ce sont les intervalles délimités par les raies de chaque motif qui se chevauchent.

### Q4

> [!INDICATION]
> Écrire l’inégalité qui laisse un espace entre le bord droit du motif central et le bord gauche du motif voisin.

#### Solution

La séparation est assurée si $f_0<f_e-f_0$, d’où le critère
$$\boxed{f_e>2f_0.}$$
Il faut donc, pour une séparation stricte, plus de deux prélèvements par période de la fréquence à représenter.

Le seuil est parfois énoncé sous la forme « au moins deux ». L’égalité mérite une réserve : à $f_e=2f_0$, les échantillons d’un cosinus déphasé valent
$$\cos(\pi k+\varphi)=(-1)^k\cos\varphi.$$
La composante en quadrature n’est pas observable ; pour $\varphi=\pi/2$, tous les prélèvements sont nuls. Le cas particulier bien phasé de Q2 ne garantit donc pas la reconstruction d’une sinusoïde quelconque au seuil.

### Q5

> [!INDICATION]
> Remplacer chaque paire de raies par un motif de largeur finie. Repérer ses deux bords avant et après translation.

> [!INDICATION]
> Pour choisir une cadence audio, partir de la limite supérieure de l’audition et ménager une marge pour le filtrage.

#### Solution

Posons $F=f_{\max}$. Le motif bilatéral du signal réel est contenu dans $[-F,F]$. Sur chaque composante fréquentielle, la multiplication par un cosinus de fréquence $kf_e$ produit deux décalages comme en Q1, chacun affecté du facteur $1/2$. On obtient donc
$$X_e(f)=a_0 X(f)+\sum_{k\ge1}\frac{a_k}{2}\big[X(f-kf_e)+X(f+kf_e)\big].$$
Pour tracer les copies, on reprend le lobe de la figure 2 et son symétrique, puis on translate le motif bilatéral autour de zéro et de chaque multiple de $f_e$ en appliquant les poids indiqués. Ci-dessous, ● représente la contribution centrale, ○ celle de la première copie positive et + leur somme dans la zone commune.

```text
fₑ > 2F
│        ●
│                                ○               ○
│       ●
│      ●  ●                     ○ ○             ○ ○
│     ●    ●                   ○   ○           ○   ○
│    ●      ●●               ○○     ○○       ○○     ○○
└───────────────┬───────┬───────────────┬────────────────→ f
0               F       fₑ−F            fₑ

F < fₑ < 2F
│          ●
│         ●            ○                   ○
│        ●  ●           ○                 ○
│            ●        ○  ○               ○  ○
│       ●     +      ○    ○             ○    ○
│     ●●       ++++++      ○○         ○○      ○○○
└───────────┬───────┬───────────┬────────────────────→ f
0           fₑ−F    F           fₑ
```

| Cas | Motif central | Première copie à droite | Ce que montre le tracé |
|---|---|---|---|
| $f_e>2F$ | $[-F,F]$ | $[f_e-F,f_e+F]$ | intervalle vide entre $F$ et $f_e-F$ |
| $f_e<2F$ | $[-F,F]$ | $[f_e-F,f_e+F]$ | addition des contributions sur $[f_e-F,F]$ |

La même disposition se reproduit entre copies voisines. À l’égalité, elles se touchent en des points où le spectre de la figure 2 est nul, sans laisser de marge pour le filtrage. Le critère de Shannon-Nyquist qui garantit la séparation stricte des bandes est donc $\boxed{f_e>2f_{\max}}$.

Pour une bande audible allant jusqu’à environ $20\,\mathrm{kHz}$, il faut dépasser $40\,\mathrm{kHz}$. Les cadences de $48\,\mathrm{kHz}$ ou de $44{,}1\,\mathrm{kHz}$, cette dernière utilisée pour le CD, conviennent.

### Q6

> [!INDICATION]
> Quelle partie de $X_e$ a exactement la forme voulue à la bonne position ? Examiner à la fois ses bornes et son poids.

#### Solution

Dans le cas sans recouvrement, les fréquences $|f|\le f_{\max}$ ne contiennent que $a_0X(f)$. On veut garder toute cette bande et couper avant le début de la première copie. Une coupure $f_c$ choisie dans l’intervalle
$$f_{\max}<f_c<f_e-f_{\max}$$
répond aux deux exigences. La valeur $f_e/2$ en est le milieu.

Par exemple, la réponse fréquentielle idéale suivante reconstruit exactement le spectre :
$$H_{\rm rec}(f)=
\begin{cases}
1/a_0 & \text{si }\lvert f\rvert<f_c,\\
0 & \text{si }\lvert f\rvert\ge f_c.
\end{cases}$$
Dans la bande utile, le produit $H_{\rm rec}X_e$ vaut $X$. Il est nul en dehors. Pour les fenêtres unitaires de la figure 1, leur moyenne sur une période donne $a_0=T/T_e$. Le filtre est ici sans déphasage. Une phase linéaire correspondant à un retard restituerait le même signal retardé.

Pour un filtre réel, le gabarit exige un gain proche de $1/a_0$ jusqu’à $f_{\max}$ et une forte atténuation à partir de $f_e-f_{\max}$. Lorsque $f_e$ se rapproche de $2f_{\max}$, la bande de transition se resserre. À réjection fixée, il faut alors un filtre d’ordre plus élevé.

> [!PIEGE]
> Le passe-bas de **reconstruction** intervient après l’échantillonnage. Si deux bandes se sont déjà superposées, il ne peut pas en séparer les contributions. Un filtre **antirepliement**, lui, limite la bande du signal avant le prélèvement.

### Q7

> [!INDICATION]
> Compter d’abord les octets nécessaires à un instant d’échantillonnage, puis compter ces instants sur toute la durée du disque.

#### Solution

Les $16$ bits sont utilisés **par voie**. Pour les voies gauche et droite, il faut donc $32$ bits par instant, soit $4$ octets. Le nombre de ces instants est $t f_e$, à condition d’exprimer la durée en secondes et la fréquence en hertz. La taille en octets est ainsi
$$N=t f_e \times 2\times\frac{16}{8}.$$
La conversion en mégaoctets décimaux donne
$$\begin{aligned}
N_{\mathrm{Mo}}&=\frac{(75\times60)(44{,}1\times10^3)\times4}{10^6}\\
&\simeq 7{,}9\times10^2 .
\end{aligned}$$
Il faut donc **environ $7{,}9\times10^2\,\mathrm{Mo}$** pour les échantillons eux-mêmes. Il ne s’agit ni d’un fichier comprimé ni d’un décompte des informations techniques ajoutées sur le support.

## Partie II — Analyse de Fourier et acoustique

La pression est scalaire, mais la vitesse a une direction. On notera toutes les vitesses par leur composante **sur le même axe $+x$**, même pour l’onde qui repart vers la gauche. La compressibilité sera notée $\chi_S$ pour la distinguer de l’aire $S$ de la cloison.

### Q8

> [!INDICATION]
> Identifier les grandeurs de référence auxquelles comparer la surpression, la variation de densité et la vitesse des particules d’air.

#### Solution

L’air est initialement uniforme et au repos. Pendant le passage du son, les conditions de faible perturbation sont
$$\begin{aligned}
\lvert p_1\rvert&\ll P_0,\\
\lvert\mu_1\rvert&\ll\mu_0,\\
\lvert v_1\rvert&\ll c_s .
\end{aligned}$$
L’approximation acoustique consiste à **linéariser** : un terme comme $\mu_0\partial_t v_1$ est conservé, un terme comme $\mu_1\partial_t v_1$ est négligé.

Il n’y a pas une amplitude unique pour un son audible. Prenons un exemple de son d’amplitude modérée, de pression de l’ordre de $2\times10^{-2}\,\mathrm{Pa}$. Dans l’air, avec la valeur usuelle $c_s\simeq3{,}4\times10^2\,\mathrm{m\,s^{-1}}$, la relation de compressibilité donne $\lvert\mu_1\rvert\simeq\lvert p_1\rvert/c_s^2$, soit environ $2\times10^{-7}\,\mathrm{kg\,m^{-3}}$. Pour une onde plane progressive, la vitesse vaut en module $\lvert p_1\rvert/(\mu_0c_s)$, soit environ $6\times10^{-5}\,\mathrm{m\,s^{-1}}$. Ces valeurs satisfont largement les trois inégalités.

En puissance de dix, les ordres de grandeur sont $10^{-2}\,\mathrm{Pa}$ pour la surpression, $10^{-7}\,\mathrm{kg\,m^{-3}}$ pour la variation de masse volumique et $10^{-4}\,\mathrm{m\,s^{-1}}$ pour la vitesse.

L’oreille humaine jeune perçoit approximativement les fréquences de **$20\,\mathrm{Hz}$ à $20\,\mathrm{kHz}$**. La célérité du son n’est pas la vitesse de va-et-vient d’une particule d’air.

### Q9

> [!INDICATION]
> Partir de la variation relative de volume à masse fixée. Se demander ensuite si une particule fluide a le temps d’échanger beaucoup de chaleur pendant une compression.

#### Solution

Pour une masse donnée, une compression fait diminuer $V$ et augmenter $\mu$. Avec l’entropie massique $s$ fixée, on définit
$$\begin{aligned}
\chi_S&=-\frac{1}{V}\left(\frac{\partial V}{\partial P}\right)_s\\
&=\frac{1}{\mu}\left(\frac{\partial\mu}{\partial P}\right)_s.
\end{aligned}$$
L’égalité vient de la constance de $\mu V$. Ce coefficient positif, en $\mathrm{Pa^{-1}}$, indique de quelle fraction le volume diminue pour une petite augmentation de pression donnée.

À l’échelle d’une oscillation acoustique, les transferts thermiques sont négligeables dans le modèle de propagation. Les dissipations étant elles aussi négligées, on assimile la transformation locale à une adiabatique réversible, donc à une isentropique. Le développement au premier ordre autour de $(P_0,\mu_0)$ donne
$$\boxed{\frac{\mu_1}{\mu_0}=\chi_S p_1,}$$
avec $\chi_S$ évalué dans l’état de repos. C’est la relation thermodynamique qui permettra de fermer le système des équations mécaniques.

### Q10

> [!INDICATION]
> Écrire une conservation de masse et une équation de quantité de mouvement avant de linéariser. Quel terme serait non nul en l’absence d’onde ?

> [!INDICATION]
> Pour éliminer la vitesse, faire apparaître la même dérivée mixte de celle-ci dans les deux équations linéarisées.

#### Solution

Dans une tranche fixe d’épaisseur $dx$ et de section constante, l’accumulation est le flux massique entrant moins le flux sortant. Chaque flux par unité d’aire vaut $\mu v_1$. En divisant le bilan par le volume de la tranche, on obtient
$$\partial_t\mu+\partial_x(\mu v_1)=0.$$
Par ailleurs, les pressions sur les deux faces donnent une force par unité de volume $-\partial_x P$. Pour appliquer le théorème de la résultante cinétique à une particule de fluide, on dérive sa vitesse $v_1(x(t),t)$ en suivant son mouvement à $\dot x=v_1$. La variation temporelle et la variation spatiale ainsi rencontrée donnent les deux termes de l’accélération. En négligeant viscosité et forces volumiques, on obtient
$$\mu(\partial_t v_1+v_1\partial_xv_1)=-\partial_x P.$$

Dans la conservation de masse, le flux $\mu_1v_1$ est du deuxième ordre. Dans l’équation du mouvement, l’accélération convective est du deuxième ordre et l’on peut prendre $\mu_0$ comme facteur de l’accélération locale. Comme $P_0$ et $\mu_0$ sont uniformes et constants, il reste
$$\begin{aligned}
\partial_t\mu_1&=-\mu_0\partial_xv_1,\\
\mu_0\partial_t v_1&=-\partial_x p_1 .
\end{aligned}$$
Remplaçons $\mu_1$ dans la première équation par $\mu_0\chi_Sp_1$. Une dérivation en temps donne
$$\begin{aligned}
\chi_S\partial_t^2p_1&=-\partial_x\partial_t v_1\\
&=\frac1{\mu_0}\partial_x^2p_1.
\end{aligned}$$
On reconnaît l’équation de d’Alembert $\partial_t^2p_1=c_s^2\partial_x^2p_1$, avec
$$\boxed{c_s=(\mu_0\chi_S)^{-1/2}.}$$
À densité donnée, un milieu plus compressible présente un rappel de pression plus faible et une célérité plus petite.

### Q11

> [!INDICATION]
> Appliquer l’équation d’Euler linéarisée à une exponentielle complexe. Comparer l’action de la dérivée spatiale sur les phases des ondes incidente et réfléchie.

#### Solution

Avec la convention $e^{j(\omega t-kx)}$, la dérivation en temps multiplie par $j\omega$ et celle en espace par $-jk$. Pour l’onde incidente, on obtient
$$j\omega\mu_0 v^i=jk p^i.$$
La relation de propagation est $\omega=c_s k$ pour $k>0$. Le rapport pression/vitesse de l’onde allant vers $+x$ est donc l’**impédance acoustique caractéristique spécifique** du milieu :
$$\boxed{Z_a=\mu_0c_s.}$$
Elle s’exprime en $\mathrm{Pa\,s\,m^{-1}}$ car la vitesse employée est une vitesse particulaire, pas un débit volumique.

L’onde réfléchie est en $e^{j(\omega t+kx)}$ : le signe issu de la dérivée spatiale est maintenant opposé. L’onde transmise se propage dans le même sens et dans le même milieu que l’incidente. On a finalement
$$\begin{aligned}
v^i&=p^i/Z_a,\\
v^r&=-p^r/Z_a,\\
v^t&=p^t/Z_a .
\end{aligned}$$

> [!PIEGE]
> Le signe moins porte sur la relation entre pression et vitesse de l’onde réfléchie. Il ne signifie pas que l’amplitude de pression réfléchie est nécessairement en opposition de phase avec l’incidente.

### Q12

> [!INDICATION]
> Écrire la vitesse totale de l’air de chaque côté. Une paroi imperméable impose une condition sur la vitesse normale ; impose-t-elle la même condition sur la pression ?

> [!INDICATION]
> Développer un champ de vitesse évalué à la position réelle de la paroi autour de sa position de repos.

#### Solution

La cloison vibre en bloc : les deux faces ont la même vitesse $\dot X$. L’air ne peut pas les traverser. La vitesse à gauche est la somme de deux champs ; à droite, c’est celle de la seule onde transmise. En amplitudes complexes, la continuité donne
$$\boxed{v_{im}+v_{rm}=v_{tm}},$$
et la vitesse commune vaut $j\omega X_m$. Par Q11, la condition équivalente en pressions est
$$p_{im}-p_{rm}=p_{tm}.$$
Ce n’est pas une égalité des pressions totales de part et d’autre : leur différence peut accélérer la cloison.

Deux petites longueurs interviennent dans le choix de $x=0$. L’épaisseur $e$ est négligeable devant la longueur d’onde. On a $ke=2\pi e/\lambda\ll1$, donc les facteurs de phase $e^{\pm jke}$ entre les positions de repos des faces sont proches de $1$.

Quant au déplacement, remplacer $v_1(0,t)$ par $v_1(X(t),t)$ introduit une correction $X(t)\partial_xv_1(0,t)$, produit de deux grandeurs du premier ordre. Elle sort de l’approximation linéaire. De façon équivalente, le déphasage $k|X_m|$ est petit puisque la vitesse de vibration est petite devant $c_s$.

### Q13

> [!INDICATION]
> Distinguer le bilan des forces sur la cloison et la condition cinématique de Q12. Sur quelle face la pression exerce-t-elle une force vers $+x$ ?

> [!INDICATION]
> Éliminer d’abord la pression réfléchie, puis le déplacement, au profit des seules amplitudes incidente et transmise.

#### Solution

Les pressions d’équilibre se compensent. À gauche, la surpression $p^i+p^r$ pousse la cloison vers la droite ; à droite, $p^t$ la pousse vers la gauche. Avec la force élastique $-KX$, le théorème de la résultante cinétique donne, en amplitudes,
$$(K-m\omega^2)X_m=S(p_{im}+p_{rm}-p_{tm}).$$
La condition cinématique fournit $p_{rm}=p_{im}-p_{tm}$, et la vitesse du côté transmis donne $p_{tm}=Z_a j\omega X_m$. Il en résulte
$$(K-m\omega^2+2j\omega SZ_a)X_m=2S p_{im}.$$
Le terme en $2SZ_a$ vient du couplage à l’air des **deux** côtés de la cloison. La division par l’amplitude incidente conduit à
$$\begin{aligned}
H(j\omega)&=\frac{2j\omega SZ_a}{K-m\omega^2+2j\omega SZ_a}\\
&=\frac{1}{1+j(m\omega-K/\omega)/(2SZ_a)}.
\end{aligned}$$

Pour faire apparaître la forme demandée, on choisit $\omega_0$ de sorte que $m\omega_0=K/\omega_0$. On peut alors factoriser $m\omega_0$ dans la partie imaginaire du dénominateur :
$$\boxed{H(j\omega)=\frac{H_0}{1+jQ(\omega/\omega_0-\omega_0/\omega)}},$$
avec
$$\begin{aligned}
H_0&=1,\\
\omega_0&=\sqrt{K/m},\\
Q&=\frac{m\omega_0}{2SZ_a}.
\end{aligned}$$
Ainsi $Q=\sqrt{mK}/(2SZ_a)$ est bien sans dimension.

Pour le tracé, le module est
$$\lvert H\rvert=\frac{1}{\sqrt{1+Q^2(\omega/\omega_0-\omega_0/\omega)^2}}.$$

```text
 |H|
  1 ┤            ●
    │         ╭──┆─╮
    │       ╭─╯  ┆ ╰──╮
    │    ╭──╯    ┆    ╰────╮
    │ ╭──╯       ┆         ╰────────
  0 └─╯──────────┴───────────────────→ ω
    0            ω₀
```

| Portion de courbe | Allure | Interprétation |
|---|---|---|
| $\omega\to0^+$ | branche croissante depuis $0$, équivalent $2SZ_a\omega/K$ | le rappel limite la vitesse de la cloison |
| $\omega=\omega_0$ | sommet de hauteur $1$ | rappel et inertie se compensent |
| $\omega\to+\infty$ | branche décroissante vers $0$, équivalent $2SZ_a/(m\omega)$ | l’inertie limite la vitesse de la cloison |

Il s’agit d’un **passe-bande**. Plus $Q$ est grand, plus la transmission est sélective autour de $\omega_0$. Au sommet, le transfert complexe vaut $1$, et pas seulement son module : la pression est intégralement transmise en phase et l’onde réfléchie est nulle. La résonance ne donne pas une amplitude infinie, car une cloison mobile peut rayonner de l’énergie acoustique.

### Q14

> [!INDICATION]
> Comparer les amplitudes du terme de rappel et du terme d’inertie à la pulsation étudiée.

> [!INDICATION]
> Revenir à la définition de l’affaiblissement en décibels. La fonction $H$ est-elle un rapport d’intensités ou de pressions ?

#### Solution

Le rapport du rappel à l’inertie est $K/(m\omega^2)$. Il est petit pour $\omega\gg\omega_0$. En négligeant le rappel dans le dénominateur de Q13, on trouve
$$\boxed{H(j\omega)\simeq\frac{1}{1+j\omega m/(2SZ_a)}.}$$
Le modèle de masse seule est un **passe-bas du premier ordre**, de pulsation de coupure $\omega_c=2SZ_a/m$. Il transmet d’autant moins à haute fréquence que la paroi est lourde par unité de surface. Si $K$ n’est pas réellement nul, on ne doit pas prolonger cette approximation jusqu’à $\omega=0$.

Pour deux ondes progressives dans le même air, l’intensité est proportionnelle au carré de l’amplitude de pression. En posant $m/S=\mu_c e$, il vient
$$\frac{I_t}{I_i}=\frac{1}{1+\big(\omega\mu_c e/(2Z_a)\big)^2}.$$
L’affaiblissement est positif : $10\log_{10}(I_i/I_t)=40$. Le rapport des **intensités** doit être $10^{-4}$ et celui des **amplitudes** $10^{-2}$. On résout alors en $e$ :
$$\boxed{e=\frac{Z_a}{\pi f\mu_c}\sqrt{10^4-1}.}$$

La célérité n’étant pas chiffrée dans les données, prenons la valeur courante $c_s\simeq3{,}4\times10^2\,\mathrm{m\,s^{-1}}$ dans l’air. Avec $\mu_0=1{,}0\,\mathrm{kg\,m^{-3}}$, $Z_a$ vaut alors environ $3{,}4\times10^2\,\mathrm{Pa\,s\,m^{-1}}$.

Pour le calcul mental, la racine carrée vaut pratiquement $10^2$. À $200\,\mathrm{Hz}$, avec la masse volumique de cloison donnée, on trouve **$e\simeq4{,}5\,\mathrm{cm}$**. C’est bien petit devant la longueur d’onde acoustique, d’environ $1{,}7\,\mathrm m$.

## Partie III — Analyse de Fourier et diffusion thermique

Deux lois de flux seront utilisées : la loi de Fourier **dans le fer** et la loi de Newton **vers l’air**. Il faut distinguer la section droite traversée par le flux de conduction et la surface latérale par laquelle la tranche perd de la chaleur.

### Q15

> [!INDICATION]
> Comparer les unités de la conductivité et de la capacité thermique par unité de volume. Pour la durée, estimer l’ordre de grandeur des deux dérivées de $T$.

#### Solution

La conductivité $\lambda$ s’exprime en $\mathrm{W\,m^{-1}\,K^{-1}}$, tandis que $\mu c$ s’exprime en $\mathrm{J\,m^{-3}\,K^{-1}}$. Le quotient a l’unité $\mathrm{m^2\,s^{-1}}$, attendue pour le coefficient qui multiplie la dérivée seconde d’espace :
$$\boxed{D=\frac{\lambda}{\mu c}.}$$
Plus le matériau conduit la chaleur, plus $D$ est élevé ; plus il faut d’énergie pour échauffer une unité de volume, plus $D$ est faible.

Une variation de température d’échelle $\Delta T$ donne un terme temporel d’ordre $\Delta T/\tau$ et un terme diffusif d’ordre $D\Delta T/L^2$. D’où
$$\tau\sim\frac{\mu cL^2}{\lambda}.$$
Pour le fer, les données donnent $D\simeq2{,}5\times10^{-5}\,\mathrm{m^2\,s^{-1}}$. En prenant $L=0{,}50\,\mathrm m$ dans l’expression de $\tau$, on trouve **$9{,}9\times10^3\,\mathrm s$, environ $2{,}7\,\mathrm h$**.

> [!METHODE]
> Une onde à célérité fixée parcourt une distance proportionnelle au temps. En diffusion, la distance caractéristique croît comme $\sqrt{Dt}$ : doubler la longueur multiplie le temps caractéristique par quatre.

### Q16

> [!INDICATION]
> Parmi les trois dérivées spatiales du gradient cylindrique, lesquelles s’annulent du fait de l’uniformité sur une section droite ?

#### Solution

La densité de courant thermique, en $\mathrm{W\,m^{-2}}$, est donnée par la loi de Fourier $\vec j_{\rm th}=-\lambda\vec\nabla T$. L’uniformité dans chaque section élimine les dérivées radiale et axiale. Il reste
$$\boxed{\vec j_{\rm th}=-\frac{\lambda}{r}\frac{\partial T}{\partial\theta}\,\hat e_\theta.}$$
Le facteur $1/r$ convertit une dérivée par rapport à l’angle en dérivée par rapport à la distance parcourue. À l’échelle de l’anneau mince, $r$ peut être remplacé par $R$.

Les lignes du champ de conduction longitudinal sont des arcs de cercle à rayon et altitude fixés. Le signe moins les oriente des températures élevées vers les températures basses. Pour le profil créé par le chauffage local, voici en vue de dessus une de ces lignes.

```text
         ╭──●──╮    antipode (θ = ±π)
        ╱       ╲
 θ < 0  ↑       ↑  θ > 0
        ╲       ╱
         ╰──●──╯    chauffage (θ = 0)
```

Les flèches indiquent la conduction dans le fer vers l’antipode par chacune des deux branches.

### Q17

> [!INDICATION]
> Imaginer la tranche comme un petit prisme droit. Identifier sa longueur, son aire de section et le périmètre exposé à l’air.

> [!INDICATION]
> Orienter la puissance conduite dans le sens croissant de l’angle, puis écrire « accumulation = entrée − sortie − perte latérale ».

#### Solution

Pour $a\ll R$, toutes les fibres de la tranche ont sensiblement la longueur $R\,d\theta$. La section carrée a pour aire $a^2$ et pour périmètre $4a$. Par conséquent,
$$\begin{aligned}
dV&\simeq a^2R\,d\theta,\\
dS_{\rm lat}&\simeq4aR\,d\theta.
\end{aligned}$$

Notons $\Phi(\theta)$ la puissance de conduction franchissant la section en $\theta$, comptée positivement selon $\hat e_\theta$. D’après Q16,
$$\Phi(\theta)\simeq-\frac{\lambda a^2}{R}\partial_\theta T(\theta,t).$$
La tranche reçoit la différence $\Phi(\theta)-\Phi(\theta+d\theta)$, dont le premier terme non nul est
$$\frac{\lambda a^2}{R}\partial_\theta^2T\,d\theta.$$
Elle perd par ailleurs la puissance $h(T-T_e)dS_{\rm lat}$. Hors de l’origine chauffée, la somme de ces deux contributions, avec leur signe, est l’accroissement d’énergie interne par unité de temps :
$$\mu c\,a^2R\,d\theta\,\partial_t T
=\frac{\lambda a^2}{R}\partial_\theta^2T\,d\theta-h(T-T_e)4aR\,d\theta.$$
La division par le volume donne
$$\boxed{\mu c\,\partial_tT=\frac{\lambda}{R^2}\partial_\theta^2T-\frac{4h}{a}(T-T_e).}$$
Le signe se contrôle sur un anneau momentanément uniforme et plus chaud que l’air : le terme de diffusion est alors nul et la température doit décroître.

> [!PIEGE]
> Les faces d’aire $a^2$ séparent deux tranches de fer. Elles interviennent dans la conduction, pas dans la surface de contact avec l’air. Le facteur $4/a$ est un rapport périmètre/section.

### Q18

> [!INDICATION]
> Soustraire la température extérieure avant de résoudre l’équation stationnaire. Examiner le signe du coefficient de l’écart de température dans l’équation obtenue.

#### Solution

En régime stationnaire, la dérivée temporelle s’annule, mais les flux de chaleur peuvent rester non nuls. Posons $u(\theta)=T(\theta)-T_e$. L’équation de Q17 s’écrit alors
$$u''-\frac{R^2}{\delta^2}u=0,$$
où
$$\boxed{\delta=\sqrt{\frac{\lambda a}{4h}}.}$$
Le rapport $\lambda/h$ se mesure en mètres. Le produit par $a$ est une longueur au carré, d’où $[\delta]=\mathrm m$. Le quotient $R\theta/\delta$ est donc sans dimension, et $R\theta$ est la distance depuis le chauffage sur la branche positive.

Les racines caractéristiques sont $R/\delta$ et $-R/\delta$. Sur $0<\theta\le\pi$, avant détermination des constantes,
$$\boxed{T(\theta)=T_e+A e^{R\theta/\delta}+B e^{-R\theta/\delta}.}$$
Pour l’autre demi-anneau, on remplace $\theta$ par $|\theta|$. On ne prolonge pas simplement les mêmes exponentielles à travers l’origine : il y a une source en ce point.

### Q19

> [!INDICATION]
> La température est imposée à une extrémité du demi-anneau. À l’autre extrémité, utiliser le fait qu’en poursuivant son chemin on rejoint la branche symétrique.

> [!INDICATION]
> Distinguer un point où le flux *s’annule* d’un point où le flux *change de signe par saut*. Lequel des deux peut fournir de l’énergie ?

#### Solution

Le graphe de température est pair. La source fixe son maximum $T_1$ en zéro. Sur la branche positive, la chaleur s’écoule vers les angles croissants ; $T$ diminue et $j_{\rm th,\theta}$ est positif. La puissance conduite diminue en chemin puisque de la chaleur est cédée à l’air. Sur l’autre branche, le flux a l’orientation opposée : sa composante angulaire est impaire. Le saut du flux en zéro traduit la puissance injectée.

À l’antipode, le graphe de la figure 4 indique que le courant longitudinal s’annule. La loi de Fourier en Q16 donne donc $T'(\pi)=0$. Ce résultat se retrouve par parité et périodicité. Les températures en $\pi-\varepsilon$ et en $\pi+\varepsilon$ sont égales, et la courbe est régulière en l’absence de source à l’antipode. **La condition porte sur la pente, pas sur la valeur de la température.**

Avec $\alpha=R/\delta$, les deux conditions appliquées à la forme de Q18 donnent le système
$$\begin{aligned}
A+B&=T_1-T_e,\\
A e^{\alpha\pi}-B e^{-\alpha\pi}&=0.
\end{aligned}$$
De la seconde équation on tire $B=Ae^{2\alpha\pi}$, puis
$$\begin{aligned}
A&=\frac{T_1-T_e}{1+e^{2\alpha\pi}},\\
B&=\frac{T_1-T_e}{1+e^{-2\alpha\pi}}.
\end{aligned}$$
Le groupement des deux exponentielles en un cosinus hyperbolique centré sur l’antipode donne, pour $0\le\theta\le\pi$,
$$\boxed{T(\theta)=T_e+(T_1-T_e)\frac{\cosh\big(\alpha(\pi-\theta)\big)}{\cosh(\alpha\pi)}.}$$
On vérifie immédiatement $T(0)=T_1$. À l’antipode, l’excès de température est encore $(T_1-T_e)/\cosh(\alpha\pi)>0$, mais la dérivée s’annule. Sur la branche ouverte, le profil décroît en restant convexe : sa pente négative tend vers zéro.

> [!PIEGE]
> La parité de $T$ n’autorise pas à imposer $T'(0)=0$ au point de chauffage. Une fonction paire peut avoir une pointe en zéro ; ici, les deux pentes unilatérales traduisent le départ de chaleur vers les deux branches.

### Q20

> [!INDICATION]
> Chercher le point le plus éloigné de la source en suivant un chemin *dans le fer*. Comparer la distance obtenue à celle utilisée en Q15.

#### Solution

La chaleur peut emprunter chacune des deux branches. Le dernier secteur à considérer pour estimer l’échelle de diffusion est diamétralement opposé au chauffage. La distance n’est pas le diamètre : c’est la longueur du demi-cercle, $\pi R\simeq0{,}50\,\mathrm m$.

Si la diffusion est prépondérante pendant le transitoire, son temps caractéristique est donc
$$t_{\rm diff}\sim\frac{\pi^2R^2}{D}.$$
Pour le rayon et le fer de l’énoncé, cela donne environ $1{,}0\times10^4\,\mathrm s$, soit **$2{,}8\,\mathrm h$**. On peut faire le contrôle inverse : en deux heures, $\sqrt{Dt}$ vaut environ $0{,}43\,\mathrm m$, comparable à la distance source-antipode. L’observation est cohérente avec le calcul.

Il s’agit d’un ordre de grandeur : une « température stationnaire » expérimentale signifie que sa variation est devenue indétectable, non qu’un temps exact d’arrêt de la diffusion a été atteint.

### Q21

> [!INDICATION]
> Identifier le terme du bilan de Q17 qui disparaît après enfouissement. Dans le produit de fonctions cherché, faire passer toutes les dépendances temporelles du même côté.

> [!INDICATION]
> Tester les signes possibles de la constante de séparation en tenant compte du retour à la même section après un tour.

#### Solution

On étudie maintenant la relaxation après le chauffage initial. Le sable supprime la fuite latérale et le problème ne comporte plus de source entretenue. L’équation sur tout l’anneau est
$$\boxed{\partial_t T=\frac{D}{R^2}\partial_\theta^2 T.}$$
Pour un mode $f_n(\theta)g_n(t)$ non identiquement nul, la substitution donne
$$f_n(\theta)g_n'(t)=\frac{D}{R^2}f_n''(\theta)g_n(t).$$
En fixant un angle où $f_n\ne0$, on obtient $g_n'=\sigma g_n$, avec $\sigma$ constant. En fixant ensuite un instant où $g_n\ne0$, on trouve $f_n''=(R^2/D)\sigma f_n$ pour tout angle. La séparation vaut ainsi aussi aux nœuds du profil.

- Si elle est positive, $f_n$ est une combinaison d’exponentielles réelles en $\theta$ ; aucune combinaison non nulle n’est périodique.
- Si elle est nulle, $g_n$ est constante et $f_n$ est affine. La périodicité contraint $f_n$ à être constante : c’est le mode uniforme.
- Si elle est négative, on la note $-1/\tau_n$, avec $\tau_n>0$. La partie temporelle est $g_n(t)=C_ne^{-t/\tau_n}$ et la partie angulaire est oscillante.

Dans ce dernier cas, on pose $d_n=\sqrt{D\tau_n}$. L’équation angulaire devient $f_n''+(R/d_n)^2 f_n=0$, d’où
$$f_n(\theta)=U_n\cos(R\theta/d_n)+V_n\sin(R\theta/d_n).$$
L’anneau est étudié dans la classe des températures paires : on retient les modes cosinus. En réunissant $C_n$ et $U_n$ dans une seule amplitude,
$$\boxed{T_n(\theta,t)=B_n\cos(R\theta/d_n)e^{-t/\tau_n}.}$$
$\tau_n=d_n^2/D$ s’exprime en secondes et $d_n$ en mètres. Ce dernier paramètre n’est pas la longueur d’onde entière : le motif spatial se répète après une distance $2\pi d_n$.

### Q22

> [!INDICATION]
> Quel mode ne change pas si l’on moyenne la température sur tout l’anneau ? Que devient sa dérivée temporelle lorsqu’on intègre l’équation de diffusion ?

> [!INDICATION]
> Pour les autres modes, comparer la dépendance en $\theta$ d’une solution séparée avec celle du développement initial. La linéarité seule explique la superposition, mais qu’est-ce qui détermine toutes ses amplitudes ?

#### Solution

Dans la série initiale, tous les cosinus de rang non nul ont une intégrale nulle sur un tour. La constante est donc
$$T_m=\frac{1}{2\pi}\int_{-\pi}^{\pi}T_0(\theta)\,d\theta.$$
Comme la section et la masse volumique sont uniformes, c’est aussi la moyenne massique. Après isolation, cette moyenne ne varie pas : en intégrant l’équation de diffusion, il apparaît au second membre la différence des dérivées angulaires aux deux extrémités d’un tour, différence nulle. C’est la traduction de la conservation de l’énergie thermique.

Pour qu’un cosinus de Q21 se raccorde après un tour, son nombre d’onde angulaire $R/d_n$ doit être entier. Le mode d’indice $n$ redonne le terme $b_n\cos(n\theta)$ à $t=0$ si $R/d_n=n$ et $B_n=b_n$. La relation entre longueur et durée de Q21 fixe alors
$$\begin{aligned}
d_n&=\frac{R}{n},\\
\tau_n&=\frac{\mu cR^2}{\lambda n^2}.
\end{aligned}$$

La linéarité permet de superposer les contributions issues de chaque terme de la série initiale et le mode uniforme. On obtient
$$\boxed{T(\theta,t)=T_m+\sum_{n=1}^{\infty}b_n\cos(n\theta)\exp\!\left(-\frac{\lambda n^2t}{\mu cR^2}\right).}$$
Cette expression restitue le développement donné à $t=0$. Comme la série initiale converge en $\theta=0$, les $b_n$ sont bornés. Pour $t>0$, le facteur exponentiel assure la convergence des séries obtenues en dérivant en temps ou deux fois en angle. On peut donc vérifier l’équation de diffusion terme à terme.

Pour voir que cette solution est unique, considérons la différence $u$ de deux solutions de même état initial. Elle satisfait la même équation de diffusion. En la multipliant par $u$ et en intégrant sur un tour, une intégration par parties donne
$$\frac{d}{dt}\frac12\int_{-\pi}^{\pi}u^2\,d\theta=-\frac{D}{R^2}\int_{-\pi}^{\pi}(\partial_\theta u)^2\,d\theta\le0.$$
Le terme de bord est nul par périodicité. La quantité intégrée est positive ou nulle, et sa valeur initiale est zéro. Elle reste donc nulle, ce qui impose $u=0$.

### Q23

> [!INDICATION]
> Comparer l’évolution de l’amplitude d’un harmonique non pas à sa propre valeur initiale, mais à celle du fondamental au même instant.

#### Solution

Le mode d’indice $n$ décroît avec le temps $\tau_n=\tau_1/n^2$. Ainsi, le deuxième harmonique a déjà un temps de décroissance quatre fois plus petit que le premier. Plus précisément, si $b_1\ne0$, le rapport des amplitudes du mode $n$ et du fondamental vaut en module
$$\left|\frac{b_n}{b_1}\right|\exp\!\left(-\frac{(n^2-1)t}{\tau_1}\right).$$
Ce rapport tend vers zéro pour tout $n\ge2$. Pour le fer et le rayon donnés, $\tau_1=R^2/D$ est de l’ordre de $1{,}0\times10^3\,\mathrm s$ ; les temps des modes supérieurs sont nettement plus courts.

Il existe donc un régime où le profil n’est pas encore uniforme, mais où sa forme non uniforme est essentiellement
$$\boxed{T(\theta,t)-T_m\simeq b_1e^{-t/\tau_1}\cos\theta.}$$
C’est bien une proportionnalité en fonction de l’angle, avec un facteur qui **dépend encore du temps**. La diffusion efface les variations spatiales fines avant les variations larges. Si $b_1$ était nul, le plus petit rang initialement présent déterminerait la forme tardive ; à terme il ne resterait, dans tous les cas, que $T_m$.

## Bilan

- **Pour un problème d’échantillonnage**, placer le bord droit de la bande utile et le bord gauche de sa première copie. Leur ordre donne à la fois le diagnostic de repliement et la plage de coupures du filtre de reconstruction.
- **Pour un raccord acoustique**, choisir une orientation unique des vitesses, puis écrire deux relations distinctes : l’imperméabilité fixe la vitesse de la paroi ; la différence des pressions en détermine l’accélération. Vérifier le transfert obtenu aux basses fréquences, à la résonance et aux hautes fréquences.
- **Pour un bilan thermique**, écrire des puissances avant de diviser par le volume. Sur l’anneau, la distance de conduction est un arc et les surfaces de conduction et de convection ne sont pas les mêmes.
- **Pour une résolution en modes**, procéder dans l’ordre : équation locale, périodicité, parité, condition initiale. L’équation fixe les temps de décroissance, la géométrie fixe les profils admissibles et l’état initial fixe leurs amplitudes.
