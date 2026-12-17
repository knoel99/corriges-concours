# Mines-Ponts PSI — Physique 2 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique II du concours Mines-Ponts 2015, filière PSI (durée 4 h, calculatrice autorisée, énoncé de 7 pages avec une annexe). Le sujet s'intitule « Machines à écoulement permanent » et comporte **deux parties totalement indépendantes**, à traiter séparément, pour **23 questions** au total :

- **Partie I (Q1–Q13) — Dimensionnement d'une installation de liquéfaction du diazote (procédé Linde)** : compression étagée de N₂ de 1 à 100 bar avec réfrigérants intermédiaires, refroidissement isobare dans un échangeur à contre-courant, détente isenthalpique dans une vanne, séparation liquide–vapeur et recyclage du gaz froid. La partie I.A utilise le modèle du gaz parfait ; les parties I.B et I.C exploitent le **diagramme enthalpique** $(h,s)$ de la figure 5 (annexe). Notions mobilisées : premier principe pour un système ouvert en régime permanent, détente de Joule–Thomson, lois de Laplace, bilan thermique, lecture de diagramme thermodynamique.
- **Partie II (Q14–Q23) — Roue–vanne de Sagebien** : roue à pales lente alimentée par un canal fermé en charge ; étude dynamique (débit, vitesse angulaire, champs de pression hydrostatiques, résultante et moment des forces de pression sur les pales) puis bilans énergétiques (puissance mécanique, puissance fournie par l'eau, rendement). Notions mobilisées : débit massique, loi fondamentale de l'hydrostatique dans un écoulement uniforme, calcul de résultante et de moment de forces de pression, puissance d'un couple $P = \mathcal{M}\omega$, premier principe d'un système ouvert, rendement.

**Difficulté et gestion du temps** : 4 h pour 23 questions, soit environ 10 minutes par question en moyenne. Les questions de calcul direct rapportent vite : Q1–Q3 (compression), Q8–Q10 (bilans de matière et d'enthalpie), Q14–Q16 (géométrie et pressions), Q19, Q21–Q23 (moment, puissance, rendement). Les questions de lecture de diagramme (Q4–Q7, Q11–Q12) demandent de la soin mais sont guidées par l'énoncé. **Questions à ne pas laisser passer** : Q1 (N minimal), Q10–Q11 (formule de x et comparaison gaz parfait), Q17 (moment des forces de pression), Q21–Q23 (cohérence $P = \mathcal{M}\omega = D_m g H$).

**Limite de la source** : l'extraction textuelle ne rend pas la figure 5 lisible numériquement (seuls les axes et quelques étiquettes le sont). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déduite de l'énoncé et des données physiques du diazote ; les valeurs chiffrées approchées sont signalées et détaillées dans la revue.

## Partie I — Dimensionnement d'une installation de liquéfaction (procédé Linde)

Cette partie enchaîne un dimensionnement de gaz parfait (I.A, Q1–Q3) et une exploitation du diagramme enthalpique réel (I.B–I.C, Q4–Q13). **Rappels de cours** : pour un système ouvert en régime permanent, le premier principe s'écrit $\dot Q + \mathcal{P} = D_m\,(\Delta h + \Delta e_c + \Delta e_p)$ ; une détente dans une vanne sans travail ni chaleur est **isenthalpique** ($h = \text{cste}$, droite horizontale en diagramme $(h,s)$) ; un compresseur adiabatique réversible suit la loi de Laplace $T\,p^{(1-\gamma)/\gamma} = \text{cste}$ ; en diagramme $(h,s)$, les isobares ont pour pente $(\partial h/\partial s)_p = T$ (relation de Gibbs $dh = T\,ds + v\,dp$) ; le dôme de saturation délimite la coexistence liquide–vapeur (liquide saturé $x=0$, vapeur saturée $x=1$, point critique au sommet).

### Q1
> [!INDICATION]
> Gaz diatomique parfait : compter les degrés de liberté pour obtenir $C_v$ et $C_p$ molaires, puis $\gamma$.

> [!INDICATION]
> Compresseur adiabatique réversible = isentropique : écrire la loi de Laplace entre la température de sortie $T_2$ et le rapport de compression $r$. La température maximale d'un étage est en sortie de compresseur.

> [!INDICATION]
> Traduire la contrainte $T \le 400$ K en une borne supérieure sur $r$, puis $r^N = 100$ en une borne sur $N$ ; conclure par le plus petit entier.

#### Solution
Gaz parfait diatomique : $C_v = \frac{5}{2}R$, $C_p = \frac{7}{2}R$, donc

$$\boxed{\gamma = \frac{7}{5} = 1{,}4}$$

Loi de Laplace dans chaque compresseur : $T_2 = T_E\, r^{(\gamma-1)/\gamma}$ avec $T_E = 300$ K. La contrainte $T_2 \le 400$ K donne

$$r \le \left(\frac{4}{3}\right)^{7/2} \approx 2{,}74$$

et $r^N = 100$ donne $N \ge \ln 100 / \ln 2{,}74 \approx 4{,}57$ :

$$\boxed{N_{\min} = 5, \qquad r = 100^{1/5} \approx 2{,}51}$$

Vérification : $T_2 = 300 \times 2{,}51^{2/7} \approx 390$ K $\le 400$ K (avec $N = 4$ : $T_2 \approx 417$ K, refusé).

> [!METHODE]
> Dimensionner une compression étagée : la contrainte thermique porte sur la sortie de chaque compresseur ; $N = \left\lceil \frac{\ln(p_A/p_E)}{\ln r_{\max}} \right\rceil$ avec $r_{\max} = (T_{\max}/T_E)^{\gamma/(\gamma-1)}$.

### Q2
> [!INDICATION]
> Un compresseur réel a un rendement isentropique $< 1$ : pour le même $r$, sa température de sortie est-elle supérieure ou inférieure à la valeur réversible ?

> [!INDICATION]
> Que devient alors la contrainte $T \le 400$ K sur $r$, et donc sur $N$ ?

#### Solution
Pour un même rapport $r$, la température de sortie réelle vaut $T_2 = T_E + (T_{2s}-T_E)/\eta_{is} > T_{2s}$ : elle est **supérieure** à la valeur réversible. Il faut donc diminuer $r$ pour respecter $T \le 400$ K, ce qui augmente le nombre d'étages :

$$\boxed{\text{Il faut augmenter } N}$$

> [!PIEGE]
> L'irréversibilité ne refroidit pas le gaz : elle dissipe du travail en chaleur interne, $T_2$ augmente à $r$ fixé.

### Q3
> [!INDICATION]
> Bilan thermique d'un étage (compresseur + réfrigérant) en régime permanent : chaleur cédée par le gaz à pression constante = chaleur reçue par l'eau.

> [!INDICATION]
> Le débit d'eau minimal correspond à la température de sortie d'eau la plus chaude autorisée (350 K), l'eau entrant à 280 K.

> [!INDICATION]
> Capacité thermique massique du gaz parfait diatomique : $c_p = \frac{\gamma R}{M(\gamma-1)} = \frac{7R}{2M}$.

#### Solution
$$D\, c_p\, (T_2 - T_E) = D_{eau}\, c_e\, (T_{s,eau} - T_e)$$

avec $c_p \approx 1039$ J·kg⁻¹·K⁻¹, $T_2 \approx 390$ K, $T_e = 280$ K, $c_e = 4{,}19$ kJ·kg⁻¹·K⁻¹ et $T_{s,eau} \le 350$ K :

$$\frac{D_{eau}}{D} \ge \frac{1039 \times 90}{4190 \times 70} = \frac{93{,}8}{293{,}3}$$

$$\boxed{\left(\frac{D_{eau}}{D}\right)_{\min} \approx 0{,}32}$$

### Q4
> [!INDICATION]
> Quelle famille de courbes d'un diagramme $(h,s)$ admet une asymptote bien définie à basse pression ? Penser à la loi de Joule pour un gaz parfait.

> [!INDICATION]
> À basse pression, le gaz est parfait : de quelles variables dépend alors $h$ ?

#### Solution
C1 est une **isotherme** ($T = \text{cste}$) : la grandeur conservée est la **température**. À basse pression, le gaz est parfait et $h = c_p T + \text{cste}$ (loi de Joule) : l'isotherme $T$ admet donc pour asymptote à basse pression la **droite horizontale**

$$h = c_p\, T + \text{cste}$$

parallèle à l'axe des $s$.

> [!METHODE]
> En diagramme $(h,s)$ : isenthalpe = horizontale, isentrope = verticale, isotherme = horizontale à basse pression (Joule), isobare = de pente $T$.

### Q5
> [!INDICATION]
> Partir de la relation de Gibbs $dh = T\,ds + v\,dp$ : à $p$ constante, que vaut la pente $(\partial h/\partial s)_p$ ?

#### Solution
C2 est une **isobare** ($p = \text{cste}$) : la grandeur conservée est la **pression**. Sa pente vaut

$$\left(\frac{\partial h}{\partial s}\right)_p = T > 0$$

ce qui justifie le sens de variation : **C2 est croissante** (vers les $s$ croissants, $h$ augmente, d'autant plus vite que $T$ est élevée).

### Q6
> [!INDICATION]
> Quelle courbe délimite la zone de coexistence liquide–vapeur sur un diagramme enthalpique ? Nommer ses deux branches et son sommet.

#### Solution
C3 est la **courbe de saturation** (dôme de coexistence). Sur C3, les états possibles sont le **liquide saturé** (branche gauche, $x = 0$), la **vapeur saturée** (branche droite, $x = 1$) et le **point critique** au sommet ; à l'intérieur du dôme, c'est le mélange liquide–vapeur.

### Q7
> [!INDICATION]
> Quelle transformation est représentée par un segment horizontal en diagramme $(h,s)$ ? (C'est celle de la vanne de détente.)

> [!INDICATION]
> Le point M étant à l'intérieur du dôme, quel est l'état du fluide ? Quelle règle donne les fractions de phase sur un segment joignant deux états de saturation ?

#### Solution
C4 est une **isenthalpe** ($h = \text{cste}$, horizontale) : grandeur conservée = **enthalpie massique**. Le segment $[M_1M_2]$ représente une détente isenthalpique. En $M$, à l'intérieur du dôme, le diazote est un **mélange liquide–vapeur en équilibre de coexistence** (phases saturées) ; les fractions massiques se lisent par la **règle des moments** sur $[M_1M_2]$ : par exemple $x_{vap}(M) = \frac{s_M - s_1}{s_2 - s_1}$ si $M_1$ est le liquide saturé et $M_2$ la vapeur saturée.

> [!PIEGE]
> Dans le dôme, une isenthalpe est horizontale mais l'état n'est pas uniforme : la température y est constante (égale à $T_{sat}(p)$) mais le titre varie le long du segment.

### Q8
> [!INDICATION]
> En un point d'un mélange liquide–vapeur à l'équilibre, l'enthalpie massique est la moyenne des enthalpies de phase pondérée par les fractions massiques.

#### Solution

$$\boxed{h_C = x\, h_{liq} + (1-x)\, h_{vap}}$$

### Q9
> [!INDICATION]
> Régime permanent sur le réservoir : écrire le bilan de matière totale, puis le bilan de matière sur la seule phase liquide (le liquide entrant est extrait, le gaz est recyclé).

#### Solution
Bilan total : $D = D_m + D'$ ; bilan sur le liquide : $x D = D_m$, d'où

$$\boxed{x = \frac{D_m}{D}}$$

$$\boxed{D' = (1-x)\, D}$$

### Q10
> [!INDICATION]
> Bilan d'énergie de l'échangeur (E) en régime permanent, adiabatique, sans pièce mobile : $D h_A + D' h_D = D h_B + D' h_E$. Quels rôles jouent la vanne (isenthalpe) et l'état du courant froid en D ?

> [!INDICATION]
> Substituer $h_B = h_C$ (Q8), $h_D = h_{vap}$, $D' = (1-x)D$ (Q9) : les termes en $h_{vap}$ se simplifient.

#### Solution
$$D(h_A - h_B) = D'(h_E - h_D)$$

avec $h_B = h_C = x h_{liq} + (1-x) h_{vap}$, $h_D = h_{vap}$ et $D' = (1-x)D$ :

$$h_A - x h_{liq} = (1-x) h_E$$

$$\boxed{x = \frac{h_E - h_A}{h_E - h_{liq}}}$$

> [!METHODE]
> Bilan d'un échangeur en régime permanent : $D_{chaud}(h_{entrée} - h_{sortie}) = D_{froid}(h_{sortie} - h_{entrée})$ ; ne pas oublier que les deux débits diffèrent quand il y a séparation de phase.

### Q11
> [!INDICATION]
> Appliquer la formule de Q10 : quelles enthalpies faut-il lire ? (A : 100 bar, 300 K ; E : 1 bar, 300 K ; $h_{liq}$, $h_{vap}$ : isobare 1 bar au contact du dôme, 77 K.)

> [!INDICATION]
> Seules les différences d'enthalpie comptent : $h_E - h_A$ est l'écart isotherme à 300 K entre 1 et 100 bar (effet Joule–Thomson, $\mu \approx 0{,}15$ K/bar) ; $h_E - h_{liq}$ vaut chaleur latente ($\approx 200$ kJ/kg à 1 bar) + sensible ($c_p \Delta T$ de 77 à 300 K).

> [!INDICATION]
> Comparaison gaz parfait : loi de Joule, $h$ ne dépend que de $T$ ; $T_A = T_E = 300$ K, donc $h_A = h_E$. Conclure.

#### Solution
$$x = \frac{h_E - h_A}{h_E - h_{liq}} \approx \frac{15\ \text{kJ/kg}}{430\ \text{kJ/kg}}$$

$$\boxed{x \approx 3{,}5\times10^{-2} \ \text{(valeur approchée : environ } 0{,}04 \text{ à 2 chiffres significatifs)}}$$

En gaz parfait, $h_A = h_E$ (même température), donc

$$\boxed{x = 0 \ \text{en gaz parfait}}$$

: le modèle gaz parfait ne liquéfie **rien** — la liquéfaction provient entièrement de l'écart réel $h_E - h_A$ (refroidissement de Joule–Thomson à la détente).

> [!PIEGE]
> Ne pas chercher les valeurs absolues de $h$ sur le diagramme (l'origine est arbitraire) : seules les différences $h_E - h_A$ et $h_E - h_{liq}$ interviennent dans $x$.

### Q12
> [!INDICATION]
> $h_B = h_C$ (détente isenthalpique) : B est l'intersection de l'isobare 100 bar avec l'horizontale passant par C. Tracer sommairement le dôme C3 et cette isobare.

> [!INDICATION]
> $p_c(\mathrm{N_2}) \approx 34$ bar $< 100$ bar : à 100 bar, y a-t-il coexistence liquide–vapeur ? Lire $T_B$ sur les isothermes.

#### Solution
B = intersection isobare 100 bar × isenthalpe de C, située dans la zone dense : lecture approchée

$$\boxed{T_B \approx 110\ \text{K} \ (\approx -160\ °\text{C})}$$

État en B : comme $p_B = 100$ bar $> p_c$, **fluide monophasé dense (liquide comprimé)** — pas de ménisque, pas de coexistence à cette pression.

### Q13
> [!INDICATION]
> Puissance d'un compresseur adiabatique réversible de gaz parfait, par unité de masse : $w = c_p(T_2 - T_E)$ ; multiplier par le débit total $D = D_m/x$ (x de Q11) et par $N$.

> [!INDICATION]
> Convertir $D_m = 3{,}0\times10^{-2}$ kg/s en litres par heure avec $d = 0{,}81$ (masse volumique 810 kg/m³), puis exprimer la puissance en kW par L/h pour comparer à 2,2 kW (3 ch) par L/h.

#### Solution
$$P = N\, \frac{D_m}{x}\, c_p T_E\left(r^{(\gamma-1)/\gamma}-1\right)$$

avec $r^{(\gamma-1)/\gamma} = 100^{2/35} \approx 1{,}301$, $c_p T_E (r^{(\gamma-1)/\gamma}-1) \approx 93{,}8$ kJ/kg par étage, $D \approx 0{,}86$ kg/s :

$$\boxed{P \approx 4{,}0\times10^5\ \text{W} \approx 0{,}4\ \text{MW}}$$

Production : $108$ kg/h soit $\approx 133$ L/h, d'où $\approx 3{,}0$ kW par L/h $\approx 4$ ch par L/h : **même ordre de grandeur** que la machine de 1900 (3 ch $\simeq 2{,}2$ kW pour 1 L/h).

#### Compléments de cours — Partie I (thermochimie du procédé Linde)

**Premier principe d'un système ouvert en régime permanent.** Pour un écoulement de débit massique $D_m$ traversant une machine sans accumulation : $\dot Q + \mathcal{P} = D_m\,(h_2 - h_1 + \frac{v_2^2-v_1^2}{2} + g(z_2-z_1))$. Conséquences usuelles : compresseur adiabatique $\mathcal{P} = D_m(h_2-h_1)$ ; vanne de détente $\dot Q = \mathcal{P} = 0$ donc $h_2 = h_1$ (détente de Joule–Thomson) ; échangeur adiabatique sans travail : $D_1 h_1 + D_2 h_2 = D_1 h_3 + D_2 h_4$.

**Loi de Laplace.** Compression adiabatique réversible d'un gaz parfait : $T p^{(1-\gamma)/\gamma} = \text{cste}$, soit $T_2 = T_1 r^{(\gamma-1)/\gamma}$. Travail massique fourni : $w = c_p(T_2 - T_1) = c_p T_1 (r^{(\gamma-1)/\gamma}-1)$.

**Diagramme enthalpique $(h,s)$.** $dh = T ds + v dp$ : isenthalpe horizontale, isentrope verticale, isobare de pente $T$, isotherme d'asymptote horizontale à basse pression (Joule). Dans le dôme, isotherme = isobare (segment de droite). La détente isenthalpique d'un gaz réel peut le faire entrer dans le dôme (refroidissement de Joule–Thomson si $\mu > 0$) : c'est le ressort du procédé Linde. Le titre liquide après détente se calcule par bilan d'enthalpie sur l'échangeur, d'où $x = (h_E - h_A)/(h_E - h_{liq})$.

## Partie II — Roue–vanne de Sagebien

Cette partie enchaîne la cinématique et la statique des fluides (Q14–Q18) puis les bilans de puissance (Q19–Q23). **Rappels de cours** : débit massique $D_m = \rho v S$ ; dans un canal à écoulement uniforme, $dp/dz = -\rho g$ (la vitesse uniforme n'influe pas sur la pression) ; la résultante des forces de pression sur une surface plane vaut $\Delta p \times S$ selon la normale ; le moment d'une force en un point $M$ par rapport à $O$ vaut $\vec{OM} \wedge \vec F$ ; la puissance d'un couple $\mathcal{M}$ tournant à $\omega$ est $P = \mathcal{M}\omega$ ; premier principe d'un système ouvert : $P = D_m[\Delta(p/\rho + v^2/2 + gz)]$.

### Q14
> [!INDICATION]
> Section du canal : largeur $d$ fois profondeur $h_0$ ; débit massique = $\rho \times$ débit volumique.

> [!INDICATION]
> Un point de pale à la cote $r$ a la vitesse $\omega r$ ; la vitesse moyenne des points de la pale s'obtient avec le rayon moyen $(R+R')/2$. Égaler cette moyenne à $v$.

#### Solution
$$\boxed{D_m = \rho\, v\, d\, h_0}$$

$$v = \omega\, \frac{R+R'}{2} \quad\Rightarrow\quad \boxed{\omega = \frac{2v}{R+R'}}$$

### Q15
> [!INDICATION]
> Pour que la vitesse moyenne des points de la pale ait un sens local (toute la pale au contact de l'eau du canal), la profondeur du canal doit égaler l'épaisseur radiale de la roue : relation entre $R$, $R'$ et $h_0$ ?

> [!INDICATION]
> Exprimer $h_0$ à partir de $D_m = \rho v d h_0$, puis $R' = R + h_0$.

#### Solution

$$\boxed{h_0 = R' - R}$$

$$h_0 = \frac{D_m}{\rho d v} = \frac{3600}{840} \approx 4{,}29\ \text{m}$$

$$\boxed{h_0 \approx 4{,}3\ \text{m}, \qquad R' \approx 15{,}3\ \text{m}}$$

(et $\omega = 2v/(R+R') \approx 4{,}6\times10^{-2}$ rad/s).

### Q16
> [!INDICATION]
> Dans chaque canal l'écoulement est uniforme (vitesse $v$ constante) : la loi fondamentale de l'hydrostatique s'applique, $dp/dz = -\rho g$. Utiliser la condition à la surface libre ($p_0$ en $z=0$ amont, en $z=-H$ aval).

#### Solution

$$\boxed{p_1(z) = p_0 - \rho g z}$$

$$\boxed{p_2(z) = p_0 - \rho g (z+H)}$$

### Q17
> [!INDICATION]
> Pale inactive : même champ des deux côtés, que vaut la résultante ?

> [!INDICATION]
> Pale active : calculer $p_1(z) - p_2(z)$ (indépendant de $z$) ; résultante = $\Delta p \times$ surface de la pale. Moment : intégrer le bras de levier $r\cos\alpha$ d'un élément à la cote $r$.

#### Solution
Pale inactive : résultante **nulle** (champs identiques des deux faces). Pale active :

$$p_1(z) - p_2(z) = \rho g H$$

$$\boxed{\vec F = \rho g H\, d\, h_0\, \vec n}$$

$$\mathcal M = \int_R^{R'} r\cos\alpha\, \rho g H\, d\, dr = \rho g H\, d\, \cos\alpha\, \frac{R'^2-R^2}{2}$$

avec $\alpha$ faible ($\cos\alpha \approx 1$) et une seule pale active :

$$\boxed{\mathcal M = \rho g H\, d\, \frac{R'^2 - R^2}{2}}$$

> [!PIEGE]
> Le bras de levier du moment n'est pas $r$ mais $r\cos\alpha$ (la force de pression est normale à la pale, inclinée de $\alpha$ sur le rayon) ; ici $\alpha \ll 1$ donc $\cos\alpha \approx 1$. Autre piège : c'est la différence $p_1 - p_2 = \rho g H$, uniforme, qui compte, pas chaque champ séparément.

### Q18
> [!INDICATION]
> Si le saut total est réparti en plusieurs sauts $\Delta p_i$ entre pales successives, sommer les contributions au moment : que vaut $\sum \Delta p_i$ ?

#### Solution
$$\mathcal M = \sum_i \Delta p_i\, d\, \frac{R'^2-R^2}{2} = (p_1-p_2)\, d\, \frac{R'^2-R^2}{2}$$

$$\boxed{\mathcal M = \rho g H\, d\, \frac{R'^2-R^2}{2}\ \text{: inchangé}}$$

(la somme des sauts se télescope).

### Q19
> [!INDICATION]
> Le couple transmis à l'axe vaut $\Gamma = \mathcal M$ ; injecter $H = 3{,}0$ m, $g = 9{,}80$ m/s² et les valeurs de $R$, $R'$, $d$ de Q15.

#### Solution
$$\Gamma = 10^3 \times 9{,}80 \times 3{,}0 \times 1{,}40 \times \frac{15{,}29^2 - 11{,}0^2}{2}$$

$$\boxed{\Gamma \approx 2{,}3\times10^6\ \text{N·m}}$$

### Q20
> [!INDICATION]
> Couple moteur nominal d'une automobile courante : ordre de grandeur $10^2$–$10^3$ N·m (connaissances personnelles). Faire le rapport.

#### Solution
$$\frac{\Gamma}{\Gamma_{auto}} \approx \frac{2{,}3\times10^6}{3\times10^2} \approx 8\times10^3$$

$$\boxed{\Gamma \text{ est environ } 10^4 \text{ fois plus grand qu'un couple de moteur de voiture}}$$

(à relativiser : la roue tourne à $\omega \approx 0{,}046$ rad/s, très lentement).

### Q21
> [!INDICATION]
> Puissance d'un couple : $P = \mathcal M\, \omega$. Utiliser $\mathcal M$ (Q17–Q19) et $\omega$ (Q14–Q15).

#### Solution
$$P = \Gamma\, \omega = 2{,}32\times10^6 \times 4{,}57\times10^{-2}$$

$$\boxed{P \approx 1{,}1\times10^5\ \text{W} \approx 106\ \text{kW} \approx 140\ \text{ch}}$$

Ordre de grandeur $10^5$ W, cohérent avec $D_m g H = 3600 \times 9{,}8 \times 3 \approx 1{,}06\times10^5$ W (voir Q22) : puissance d'un grand moulin, raisonnable.

### Q22
> [!INDICATION]
> Premier principe pour S en régime permanent, sans chaleur : $P = D_m[(p_1-p_2)/\rho + (v_1^2-v_2^2)/2 + g(z_1-z_2)]$. Quelles sections choisir pour simplifier ?

#### Solution
Sections aux surfaces libres : $p_1 = p_2 = p_0$, $v_1 = v_2 = v$, $z_1 - z_2 = H$, d'où

$$\boxed{P = D_m\, g\, H = \rho\, d\, h_0\, v\, g\, H}$$

> [!METHODE]
> Cohérence du modèle : $\mathcal M\omega = \rho g H d \frac{R'^2-R^2}{2} \times \frac{2v}{R+R'} = \rho g H d h_0 v = D_m g H = P$ — le moment des forces de pression et le bilan d'énergie donnent la même puissance, ce qui valide le calcul de Q17.

### Q23
> [!INDICATION]
> Rendement = puissance utile (axe) / puissance fournie par l'eau : $\eta = \Gamma\omega/(D_m g H)$. Que vaut ce rapport dans le modèle idéal ?

> [!INDICATION]
> En pratique (roue de 1867 : ~90 %), quelles pertes ? Penser fuites, frottements, chocs à l'admission, désaccord pale/eau.

#### Solution
Comme $\Gamma\omega = D_m g H$ (Q22) :

$$\boxed{\eta = 1 \ (100\ \%)\ \text{dans le modèle idéal}}$$

En pratique $\eta < 1$ (environ $0{,}9$ pour la roue de l'Ourcq) à cause des **fuites** entre pales et parois du canal, des **frottements visqueux et mécaniques** (paliers), des **chocs et turbulences** à l'admission, et du désaccord local entre vitesse des pales ($\omega r$ variable) et vitesse de l'eau $v$.

#### Compléments de cours — Partie II (statique des fluides et bilans de puissance)

**Écoulement uniforme dans un canal.** Si la vitesse est uniforme ($\vec v = v\,\vec{ex}$ constant), le terme convectif $(\vec v\cdot\vec{\nabla})\vec v$ est nul : la pression suit la loi de l'hydrostatique $p + \rho g z = \text{cste}$ le long d'une verticale, avec $p = p_0$ à la surface libre. C'est ce qui fournit $p_1(z)$ et $p_2(z)$, et le saut uniforme $p_1(z) - p_2(z) = \rho g H$.

**Forces de pression sur une pale.** La résultante vaut $\iint \Delta p\, dS\, \vec n$ ; le moment en $O$ vaut $\iint \vec{OM} \wedge \vec{n}\, \Delta p\, dS$. Pour une pale radiale inclinée de $\alpha$, le bras de levier est $r\cos\alpha$. Si le saut de pression est réparti entre plusieurs pales, les moments s'ajoutent et la somme des sauts se télescope : le moment total ne dépend que du saut global $\rho g H$.

**Puissance et rendement d'une machine hydraulique.** Puissance d'un couple : $P = \mathcal M\omega$. Premier principe d'un système ouvert en régime permanent (sans chaleur) : la puissance cédée par l'eau vaut $D_m[\Delta(p/\rho) + \Delta(v^2/2) + g\Delta z]$ (théorème de Bernoulli sous forme de bilan). Ici, vitesses égales amont/aval et surfaces libres à la pression atmosphérique : $P = D_m g H$, qui coïncide avec $\mathcal M\omega$ — d'où $\eta = 1$ dans le modèle idéal. Les pertes réelles (fuites, frottements, chocs) abaissent le rendement pratique (~90 % pour la roue Sagebien de 1867).

## Bilan

**Méthodes à retenir** :

- Thermodynamique des systèmes ouverts en régime permanent : premier principe $D_m \Delta h = \dot Q + \mathcal{P}$ (échangeur, compresseur) ; détente isenthalpique ; loi de Laplace $T_2 = T_1 r^{(\gamma-1)/\gamma}$ ; contrainte thermique $\Rightarrow N_{\min} = 5$, $r \approx 2{,}51$ (Q1–Q3).
- Diagramme $(h,s)$ : isotherme (asymptote horizontale à basse pression), isobare (pente $T$), dôme de saturation (liquide/vapeur saturés, point critique), isenthalpe horizontale = détente de Joule–Thomson (Q4–Q7) ; bilan de l'échangeur $\Rightarrow x = (h_E - h_A)/(h_E - h_{liq}) \approx 0{,}04$, et $x = 0$ en gaz parfait (Q10–Q11) ; $T_B \approx 110$ K, état monophasé dense car $p_B > p_c$ (Q12) ; $P \approx 0{,}4$ MW pour $\approx 133$ L/h, comparable à la machine de 1900 (Q13).
- Mécanique des fluides et des solides : $D_m = \rho v d h_0$, $\omega = 2v/(R+R')$, $h_0 = R'-R$ (Q14–Q15) ; pressions hydrostatiques dans les canaux (Q16) ; résultante et moment des forces de pression, somme télescopée (Q17–Q18) ; $\Gamma = \rho g H d (R'^2-R^2)/2 \approx 2{,}3$ MN·m, environ $10^4$ fois un couple de moteur de voiture (Q19–Q20) ; $P = \mathcal M\omega = D_m g H \approx 106$ kW (Q21–Q22) ; rendement idéal $\eta = 1$, réel $\approx 0{,}9$ (Q23).

**Pré-requis à revoir** : premier principe des systèmes ouverts, lois de Laplace et loi de Joule, lecture d'un diagramme enthalpique, hydrostatique, résultante/moment de forces de pression, puissance d'un couple, rendement d'une machine hydraulique.

**Questions classiques transposables à d'autres sujets** : Q1 (nombre minimal d'étages de compression), Q3 (bilan thermique d'un réfrigérant), Q10–Q11 (rendement de liquéfaction Linde, comparaison gaz parfait), Q16–Q18 (forces de pression hydrostatiques sur une roue), Q21–Q23 (cohérence $P = \mathcal M\omega = D_m g H$ et rendement).

**Limites** : la figure 5 (diagramme enthalpique) n'étant pas lisible numériquement dans la source textuelle, les questions Q4–Q7, Q11 et Q12 sont traitées par la méthode et les déductions imposées par l'énoncé (identification des courbes, $x = 0$ en gaz parfait, état monophasé en B) ; les valeurs approchées $x \approx 0{,}04$ et $T_B \approx 110$ K sont des ordres de grandeur déduits des données physiques de N₂ (effet Joule–Thomson, chaleur latente), détaillés dans la revue.
