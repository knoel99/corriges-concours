# CCINP TSI — Physique-chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ae20fa75c31c24a54dbaeb8200f1e0763b17d9d7#diff-5c092383087c63df53ae2124580a150560185a27be80bcc54a77a3c8cbcdf4b3) |

## Présentation du sujet

Épreuve spécifique de physique-chimie de la filière TSI (session 2018, mercredi 2 mai, 8 h – 12 h, durée 4 h), **calculatrices interdites** : des aides au calcul sont données en tête de chaque problème, et une attention particulière est portée aux applications numériques. Le sujet comporte **trois problèmes indépendants**, pour **68 questions** au total :

- **Problème 1 (Q1 à Q27)** — *Le transport de l'électricité en France*. Une partie documentaire (Q1–Q4) sur l'architecture du réseau français (production, transport en THT/HT, interconnexions européennes), puis un calcul de pertes Joule et de rendement de ligne (Q5–Q9), puis l'étude théorique d'un transformateur torique (Q10–Q27) : champ d'Ampère, inductances, rapport de transformation, rendement, limites du modèle.
- **Problème 2 (Q28 à Q49)** — *Le stockage de l'électricité*. Un cahier des charges énergétique (Q28–Q31 : 20 kW·h pour une heure de route), l'acide formique comme vecteur de stockage du dihydrogène (Q32–Q37 : Lewis, force d'acide, décomposition), la lecture d'un diagramme potentiel–pH (Q38–Q41), et la pile à combustible à hydrogène (Q42–Q49 : bilan, quantité d'électricité, temps de parcours, vitesse).
- **Problème 3 (Q50 à Q68)** — *Oscillateurs en électronique*. Un oscillateur quasi-sinusoïdal à filtre de Wien (Q50–Q62 : équations du filtre, gain, condition d'oscillation, fréquence, qualité du signal) et un oscillateur à relaxation (Q63–Q68 : comparateur à hystérésis, intégrateur, fréquence, dimensionnement).

Notions du programme mobilisées : conduction électrique, effet Joule, rendement d'une ligne ; magnétostatique (théorème d'Ampère), flux magnétique, inductances propre et mutuelle, transformateur ; acide-base (pKa, pH d'une solution d'acide faible), oxydoréduction, diagrammes E–pH (formule de Nernst), piles et quantité d'électricité (constante de Faraday) ; électronique : ALI idéal (régime linéaire et saturé), lois des nœuds et des mailles, équations différentielles linéaires du second ordre, oscillateurs harmoniques et à relaxation.

Questions abordables à ne pas laisser passer : Q1–Q4 (lecture des documents), Q14, Q17, Q23–Q27, Q32, Q34, Q42–Q45, Q50, Q51, Q58, Q60. Questions plus techniques : Q7–Q9 (calculs de rendement), Q10–Q13 (champ et flux dans le tore), Q21–Q22 (algèbre des inductances), Q36 (bilan de matière), Q40 (pente de Nernst), Q48 (bilan énergétique de la pile), Q55–Q57 (équation différentielle du filtre de Wien), Q66–Q67 (période et dimensionnement de l'oscillateur à relaxation). Gestion du temps : compter environ 1 h 20 par problème.

## Problème 1 — Le transport de l'électricité en France

Rappel de cours : en régime continu, un récepteur résistif alimenté sous la tension $U$ et parcouru par le courant $I$ reçoit la puissance $P = UI$ ; une ligne de résistance $R$ parcourue par $I$ dissipe par effet Joule la puissance $P_J = R I^2$ ; le rendement d'un transport est $\eta = P_{\text{utile}}/P_{\text{fournie}}$.

### Partie I — Architecture du réseau électrique français

Rappel de cours : le réseau français produit l'électricité au plus près de la consommation en temps réel (l'électricité ne se stocke pas en masse) ; le transport sur de longues distances se fait en très haute tension (THT : 225 kV / 440 kV) et haute tension (HT : 63 kV / 90 kV) pour limiter les pertes Joule ; les interconnexions européennes permettent l'assistance mutuelle entre pays.

### Q1

> [!INDICATION]
> Relire le document 1 : quelles technologies se répartissent la production annuelle, et laquelle domine largement ?

#### Solution

Les principaux moyens de production d'électricité en France (document 1) sont : le **nucléaire**, qui assure la grande majorité de la production annuelle ; l'**hydraulique** ; les **énergies renouvelables** (éolien, solaire, biomasse) ; et les **centrales thermiques à flamme** (gaz naturel, charbon, fioul). RTE ajuste à tout moment les volumes de production aux besoins des consommateurs.

> [!METHODE]
> Pour les questions documentaires, citer le document et reformuler ce qu'il dit, sans inventer de chiffres qui n'y figurent pas.

### Q2

> [!INDICATION]
> Quelle propriété fondamentale du vecteur électricité rend l'équilibre production = consommation obligatoire à chaque instant ?

#### Solution

La principale limitation technologique est que **l'électricité ne se stocke pas en grande quantité** : on ne peut pas constituer de réserves tampon importantes en temps réel. Il faut donc garantir à chaque instant l'égalité entre production et consommation (d'où le rôle d'ajustement permanent de RTE).

### Q3

> [!INDICATION]
> Quelles pertes en ligne diminuent quand on augmente la tension de transport (à puissance fixée) ?

#### Solution

Ce sont les **pertes par effet Joule** (pertes Joule en ligne, $P_J = R I^2$) que l'on évite en transportant l'électricité en haute tension : à puissance transportée fixée, élever la tension diminue le courant, donc les pertes en $I^2$.

### Q4

> [!INDICATION]
> Relire le document 3 : que peut-on faire d'un surplus de production grâce aux interconnexions européennes ? Et sinon ?

#### Solution

En cas de surproduction, on peut **exporter l'électricité en surplus vers les pays voisins** grâce aux interconnexions européennes (document 3, assistance mutuelle entre réseaux), et/ou la **stocker** (stations de pompage-turbinage, batteries), ou encore réduire la production (effacement). L'export vers les pays voisins est la réponse privilégiée par le document 3.

### Q5

> [!INDICATION]
> La ligne est purement résistive : quelle relation simple lie $P$, $U$ et $I$ ? Exprimer $I$ en fonction de $P$ et $U$, puis calculer pour les deux tensions.

> [!INDICATION]
> Attention aux unités : convertir MW et kV en W et V (ou garder les préfixes cohérents).

#### Solution

La ligne étant purement résistive, la puissance transportée vaut $P = U I$, donc $I = P/U$, avec $P = 100\ \mathrm{MW} = 1{,}0 \cdot 10^{8}\ \mathrm{W}$.

$$I_1 = \frac{P}{U_1} = \frac{1{,}0 \cdot 10^{8}}{400 \cdot 10^{3}} = 250\ \mathrm{A}.$$

$$I_2 = \frac{P}{U_2} = \frac{1{,}0 \cdot 10^{8}}{100 \cdot 10^{3}} = 1{,}0 \cdot 10^{3}\ \mathrm{A}.$$

$$\boxed{I_1 = 250\ \mathrm{A} \quad;\quad I_2 = 1{,}0\ \mathrm{kA}}$$

> [!PIEGE]
> Ne pas confondre puissance transportée $P = UI$ et pertes Joule $P_J = RI^2$ : le courant se calcule avec la puissance utile, pas avec les pertes.

### Q6

> [!INDICATION]
> La densité de courant $J$ est le courant par unité de section : écrire $J = I/S$ et en déduire $S = I/J$ pour chaque ligne.

#### Solution

La densité de courant est $J = I/S$, donc $S = I/J$, avec $J = 0{,}7\ \mathrm{A \cdot mm^{-2}}$.

$$S_1 = \frac{I_1}{J} = \frac{250}{0{,}7} \approx 3{,}6 \cdot 10^{2}\ \mathrm{mm^{2}} \approx 3{,}6\ \mathrm{cm^{2}}.$$

$$S_2 = \frac{I_2}{J} = \frac{1000}{0{,}7} \approx 1{,}4 \cdot 10^{3}\ \mathrm{mm^{2}} \approx 14\ \mathrm{cm^{2}}.$$

$$\boxed{S_1 \approx 357\ \mathrm{mm^{2}} \quad;\quad S_2 \approx 1430\ \mathrm{mm^{2}} = 4\,S_1}$$

### Q7

> [!INDICATION]
> Quelle est la formule de la résistance d'un fil cylindrique en fonction de sa résistivité, sa longueur et sa section ? Poser le calcul avec les unités de l'énoncé (Ω·mm²·m⁻¹).

#### Solution

La résistance d'un fil s'écrit $R = \rho \ell / S$, avec $\rho = 26 \cdot 10^{-3}\ \Omega \cdot \mathrm{mm^{2} \cdot m^{-1}}$ et $\ell = 100\ \mathrm{km} = 1{,}0 \cdot 10^{5}\ \mathrm{m}$, d'où $\rho \ell = 2{,}6 \cdot 10^{3}\ \Omega \cdot \mathrm{mm^{2}}$.

$$R_1 = \frac{\rho \ell}{S_1} = \frac{2600}{357} \approx 7{,}3\ \Omega.$$

$$R_2 = \frac{\rho \ell}{S_2} = \frac{2600}{1430} \approx 1{,}8\ \Omega.$$

$$\boxed{R_1 \approx 7{,}3\ \Omega \quad;\quad R_2 \approx 1{,}8\ \Omega}$$

> [!METHODE]
> Avec $\rho$ en $\Omega \cdot \mathrm{mm^{2} \cdot m^{-1}}$, garder $S$ en mm² et $\ell$ en m : les unités se compensent sans conversion de section.

### Q8

> [!INDICATION]
> Les pertes Joule s'écrivent $P_J = R I^2$ : les calculer avec les valeurs de Q7 et Q5, et comparer les deux cas.

#### Solution

Les pertes Joule sont $P_J = R I^{2}$.

$$P_{J1} = R_1 I_1^{2} \approx 7{,}3 \times (250)^{2} \approx 4{,}6 \cdot 10^{5}\ \mathrm{W} \approx 0{,}46\ \mathrm{MW}.$$

$$P_{J2} = R_2 I_2^{2} \approx 1{,}8 \times (1000)^{2} \approx 1{,}8 \cdot 10^{6}\ \mathrm{W} \approx 1{,}8\ \mathrm{MW}.$$

$$\boxed{P_{J1} \approx 0{,}46\ \mathrm{MW} \quad;\quad P_{J2} \approx 1{,}8\ \mathrm{MW} = 4\,P_{J1}}$$

À puissance transportée fixée, multiplier la tension par 4 divise le courant par 4 et les pertes Joule par 16 sur la section, mais ici la section est aussi divisée par 4, d'où des pertes globales divisées par 4.

### Q9

> [!INDICATION]
> Faire un schéma du transport (poste → ligne → récepteur) : quelle puissance arrive au récepteur ? Définir le rendement $\eta$ comme le rapport puissance utile sur puissance fournie.

> [!INDICATION]
> Conclure en comparant $\eta_1$ et $\eta_2$ : quel intérêt à transporter en 400 kV plutôt qu'en 100 kV ?

#### Solution

Schéma du transport : le poste de distribution fournit la puissance $P$ sous la tension $U$ ; la ligne de résistance $R$ parcourue par $I$ dissipe $P_J = R I^2$ ; le récepteur reçoit la puissance utile $P_u = P - P_J$.

```text
poste (P, U) ── ligne (R, I) ── récepteur :  P_u = P − R I²
```

Le rendement est $\eta = \dfrac{P_u}{P} = 1 - \dfrac{P_J}{P}$.

$$\eta_1 = 1 - \frac{4{,}6 \cdot 10^{5}}{1{,}0 \cdot 10^{8}} \approx 0{,}995 \quad\text{soit } 99{,}5\ \%.$$

$$\eta_2 = 1 - \frac{1{,}8 \cdot 10^{6}}{1{,}0 \cdot 10^{8}} \approx 0{,}982 \quad\text{soit } 98{,}2\ \%.$$

$$\boxed{\eta_1 \approx 99{,}5\ \% \quad;\quad \eta_2 \approx 98{,}2\ \%}$$

**Conclusion** : le transport en 400 kV est nettement plus efficace que celui en 100 kV (pertes Joule divisées par 4), ce qui justifie le transport de l'électricité en très haute tension sur les longues distances.

> [!METHODE]
> Le rendement d'une ligne se traite toujours en écrivant la conservation de la puissance : P_fournie = P_utile + P_J.

### Partie II — Transformateur torique

Rappel de cours : théorème d'Ampère $\oint \vec{B} \cdot \mathrm{d}\vec{\ell} = \mu_0 I_{\text{enlacé}}$ ; pseudo-vecteur : un plan de symétrie des courants est un plan d'antisymétrie pour $\vec{B}$ (donc $\vec{B}$ perpendiculaire au plan) ; flux $\Phi = \iint \vec{B} \cdot \mathrm{d}\vec{S}$ ; inductance propre $\Phi = Li$ ; mutuelle $\Phi_{2\leftarrow 1} = M i_1$ ; loi de Faraday $u = \mathrm{d}\Phi/\mathrm{d}t$.

### Q10

> [!INDICATION]
> Quelles sont les invariances et symétries de la distribution de courants (rotation autour de (Oz), plans méridiens) ? Que peut-on en déduire sur la direction de $\vec{B_1}$ et ses dépendances en $\theta$ et $z$ ?

> [!INDICATION]
> Rappel : $\vec{B}$ est un pseudo-vecteur ; un plan de symétrie des courants est un plan perpendiculaire à $\vec{B}$.

#### Solution

- **Invariance par rotation** autour de l'axe $(Oz)$ (les spires sont réparties uniformément autour du tore) : le champ ne dépend pas de $\theta$.
- Tout **plan méridien** (contenant $(Oz)$ et le point $M$) est plan de symétrie de la distribution de courants ; $\vec{B_1}$ étant un pseudo-vecteur, il est perpendiculaire à ce plan, donc porté par $\vec{e_\theta}$.
- En négligeant les effets de bord sur la hauteur $a$ du tore (hypothèse classique du tore), le champ est uniforme sur une section droite : il ne dépend que de $r$.

D'où :

$$\boxed{\vec{B_1}(r,\theta,z) = B_1(r)\,\vec{e_\theta}}$$

### Q11

> [!INDICATION]
> Choisir un contour d'Ampère circulaire centré sur l'axe, de rayon $r$ intérieur au tore : quel est le courant enlacé ? (compter les spires)

#### Solution

On applique le **théorème d'Ampère** au contour $\Gamma$ : cercle de centre $O$ (sur l'axe $(Oz)$), de rayon $r$ tel que $R < r < R+a$, orienté selon $\vec{e_\theta}$ :

$$\oint_{\Gamma} \vec{B_1} \cdot \mathrm{d}\vec{\ell} = B_1(r) \times 2\pi r = \mu_0 I_{\text{enlacé}}.$$

Chaque spire de $C_1$ enlace le contour une fois, donc $I_{\text{enlacé}} = N_1 i_1$, et :

$$\vec{B_1} = \frac{\mu_0 N_1 i_1}{2\pi r}\,\vec{e_\theta}.$$

$$\boxed{\vec{B_1} = \frac{\mu_0 N_1 i_1}{2\pi r}\,\vec{e_\theta}}$$

À l'extérieur du tore ($r < R$ ou $r > R+a$), le courant enlacé est nul : $\vec{B_1} = \vec{0}$ (le milieu magnétique parfait canalise tout le flux dans le tore).

> [!PIEGE]
> Le courant enlacé n'est pas $i_1$ mais $N_1 i_1$ : chaque spire contribue.

### Q12

> [!INDICATION]
> Le flux à travers une spire s'obtient en intégrant $\vec{B_1}$ sur la section carrée du tore (côté $a$) : poser l'intégrale en $r$ de $R$ à $R+a$. Quelle primitive intervient ?

#### Solution

Le flux à travers une spire de $C_1$ est le flux de $\vec{B_1}$ à travers la section carrée du tore (côté $a$, normale selon $\vec{e_\theta}$) :

$$\varphi = \iint_S \vec{B_1} \cdot \mathrm{d}\vec{S} = \int_{R}^{R+a} \frac{\mu_0 N_1 i_1}{2\pi r}\, a\,\mathrm{d}r.$$

$$\boxed{\varphi = \frac{\mu_0 N_1 i_1 a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right)}$$

### Q13

> [!INDICATION]
> Toutes les spires de C1 sont identiques et traversent le même flux : multiplier le flux d'une spire par $N_1$.

#### Solution

Les $N_1$ spires identiques traversent le même flux $\varphi$, donc le flux total est :

$$\Phi_1 = N_1 \varphi = \frac{\mu_0 N_1^{2} i_1 a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right).$$

$$\boxed{\Phi_1 = \frac{\mu_0 N_1^{2} i_1 a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right)}$$

### Q14

> [!INDICATION]
> Donner la définition générale du coefficient d'auto-inductance : relation entre flux propre et courant créateur.

#### Solution

L'**inductance propre** $L$ d'un circuit est définie par la relation entre le flux propre à travers le circuit et le courant qui le crée :

$$\boxed{\Phi = L\, i}$$

### Q15

> [!INDICATION]
> Identifier $L_1$ dans la relation $\Phi_1 = L_1 i_1$ en utilisant le résultat de Q13.

#### Solution

D'après Q13 et Q14, avec $\Phi_1 = L_1 i_1$ :

$$\boxed{L_1 = \frac{\Phi_1}{i_1} = \frac{N_1^{2}\,\mu_0\, a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right)}$$

### Q16

> [!INDICATION]
> Le circuit C2 a la même géométrie que C1, avec $N_2$ spires : par quelle symétrie obtient-on $L_2$ à partir de l'expression de $L_1$ ?

#### Solution

Par symétrie (même géométrie, $N_2$ spires au lieu de $N_1$) :

$$\boxed{L_2 = \frac{N_2^{2}\,\mu_0\, a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right)}$$

### Q17

> [!INDICATION]
> Donner la définition du coefficient de mutuelle inductance : flux à travers un circuit créé par le courant de l'autre.

#### Solution

Le **coefficient de mutuelle inductance** $M$ entre deux circuits est défini par le flux à travers le circuit 2 créé par le courant du circuit 1 :

$$\boxed{\Phi_{2 \leftarrow 1} = M\, i_1}$$

### Q18

> [!INDICATION]
> Le champ créé par C1 traverse chaque spire de C2 avec le même flux que celui calculé en Q12 : écrire le flux total à travers les $N_2$ spires de C2, puis identifier $M$.

#### Solution

Le champ $\vec{B_1}$ créé par $C_1$ traverse chaque spire de $C_2$ avec le même flux $\varphi$ calculé en Q12 (même section, même champ), donc :

$$\Phi_{2 \leftarrow 1} = N_2 \varphi = \frac{\mu_0 N_1 N_2 i_1 a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right) = M\, i_1.$$

$$\boxed{M = \frac{N_1 N_2\,\mu_0\, a}{2\pi}\,\ln\!\left(\frac{R+a}{R}\right)}$$

> [!METHODE]
> Dans un tore, primaire et secondaire voient le même champ : le flux par spire est le même, seuls les nombres de spires diffèrent — d'où $M^2 = L_1 L_2$.

### Q19

> [!INDICATION]
> Résistance des bobinages négligée : quelle loi relie la tension aux bornes d'un circuit à la dérivée du flux total qui le traverse ? Quels flux traversent C1 (propre + mutuel) ?

#### Solution

La résistance des bobinages étant négligée, la loi de Faraday donne, pour le circuit 1, la tension à ses bornes égale à la dérivée du flux total qui le traverse (flux propre + flux mutuel) :

$$u_1 = \frac{\mathrm{d}}{\mathrm{d}t}\left(L_1 i_1 + M i_2\right).$$

$$\boxed{u_1 = L_1\frac{\mathrm{d}i_1}{\mathrm{d}t} + M\frac{\mathrm{d}i_2}{\mathrm{d}t}}$$

### Q20

> [!INDICATION]
> Même raisonnement pour le secondaire : quels flux traversent C2 ?

#### Solution

De même pour le secondaire :

$$\boxed{u_2 = L_2\frac{\mathrm{d}i_2}{\mathrm{d}t} + M\frac{\mathrm{d}i_1}{\mathrm{d}t}}$$

### Q21

> [!INDICATION]
> Isoler $\mathrm{d}i_1/\mathrm{d}t$ dans l'équation de Q20, puis le substituer dans celle de Q19 ; regrouper les termes en $u_2$ et en $\mathrm{d}i_2/\mathrm{d}t$.

#### Solution

D'après Q20 : $\dfrac{\mathrm{d}i_1}{\mathrm{d}t} = \dfrac{1}{M}\left(u_2 - L_2\dfrac{\mathrm{d}i_2}{\mathrm{d}t}\right)$. En reportant dans Q19 :

$$u_1 = \frac{L_1}{M}\left(u_2 - L_2\frac{\mathrm{d}i_2}{\mathrm{d}t}\right) + M\frac{\mathrm{d}i_2}{\mathrm{d}t}.$$

$$\boxed{u_1 = \frac{L_1}{M}\,u_2 + \frac{M^{2} - L_1 L_2}{M}\,\frac{\mathrm{d}i_2}{\mathrm{d}t}}$$

### Q22

> [!INDICATION]
> Comparer $M^2$ et $L_1 L_2$ en écrivant $L_1$, $L_2$ et $M$ avec une même constante $k$ (géométrie commune). Que devient la relation (5) ? En déduire le rapport $u_2/u_1$.

#### Solution

D'après Q15, Q16 et Q18, en posant $k = \dfrac{\mu_0 a}{2\pi}\ln\!\left(\dfrac{R+a}{R}\right)$ : $L_1 = k N_1^{2}$, $L_2 = k N_2^{2}$ et $M = k N_1 N_2$, donc $M^{2} = k^{2} N_1^{2} N_2^{2} = L_1 L_2$ (couplage parfait). La relation (5) se simplifie alors en :

$$u_1 = \frac{L_1}{M}\,u_2 = \frac{N_1}{N_2}\,u_2.$$

$$\boxed{\frac{u_2}{u_1} = \frac{N_2}{N_1}}$$

Le **rapport de transformation** est $m = \dfrac{u_2}{u_1} = \dfrac{N_2}{N_1}$.

> [!PIEGE]
> Ne pas confondre $L_1/M = N_1/N_2$ et le rapport de transformation $u_2/u_1 = N_2/N_1$ : ils sont inverses l'un de l'autre.

### Q23

> [!INDICATION]
> Relire la partie I (document 2) : à quelles étapes de la chaîne de transport faut-il élever, puis abaisser la tension ?

#### Solution

Les transformateurs sont au cœur de la chaîne de transport : en sortie de centrale, ils **élèvent la tension** (jusqu'à 400 kV) pour transporter l'électricité sur de longues distances avec un minimum de pertes Joule ; dans les postes de distribution, ils **abaissent la tension** par paliers (HT, puis BT 230/400 V) pour alimenter les consommateurs en toute sécurité. Sans élévation de tension, le transport à grande distance serait prohibitif en pertes.

### Q24

> [!INDICATION]
> Dans le modèle parfait (résistances nulles, couplage parfait), quelle relation lie les puissances primaire et secondaire ? Penser au rendement.

#### Solution

Dans ce modèle parfait (résistances de bobinage nulles, couplage parfait $M^{2} = L_1 L_2$, aucune perte fer modélisée), la puissance est intégralement transmise du primaire au secondaire : $u_1 i_1 = u_2 i_2$, soit un **rendement en puissance de 100 %** ($\eta = 1$). En pratique, il est inférieur (pertes cuivre, pertes fer, fuites de flux), mais reste proche de 100 % pour les gros transformateurs.

### Q25

> [!INDICATION]
> En régime continu, que valent les dérivées de $i_1$ et $i_2$ ? Conclure sur $u_1$ et $u_2$ d'après Q19–Q20.

#### Solution

**Non.** En régime continu, $i_1$ et $i_2$ sont constants, donc $\dfrac{\mathrm{d}i_1}{\mathrm{d}t} = \dfrac{\mathrm{d}i_2}{\mathrm{d}t} = 0$ et d'après Q19–Q20 : $u_1 = u_2 = 0$. Aucune tension n'est transmise : un transformateur ne fonctionne qu'en **régime variable** (en pratique sinusoïdal).

### Q26

> [!INDICATION]
> Si $N_1 = N_2$, le rapport de transformation vaut 1 : quel autre rôle peut alors jouer le transformateur entre deux circuits ?

#### Solution

Si $N_1 = N_2$, le rapport de transformation vaut 1, mais le transformateur assure alors une **isolation galvanique** entre le primaire et le secondaire : aucune liaison conductrice entre les deux circuits, ce qui est précieux pour la sécurité (séparation des masses, protection des personnes).

### Q27

> [!INDICATION]
> Quels courants induits apparaissent dans un circuit magnétique massif soumis à un flux variable ? Pourquoi découper le noyau en feuillets isolés ?

#### Solution

Les feuillets en acier accolés (et isolés les uns des autres) visent à éviter les **courants de Foucault** induits dans le circuit magnétique massif, qui provoqueraient des pertes Joule importantes (pertes « fer »). Le feuilletage augmente la résistance dans le plan perpendiculaire au flux et réduit ces courants.

## Problème 2 — Le stockage de l'électricité

Rappel de cours : énergie $E = P\Delta t$ ; $1\ \mathrm{kW \cdot h} = 3{,}6 \cdot 10^{6}\ \mathrm{J}$ ; énergie massique $W = E/m$ ; gaz parfait $PV = nRT$ ; masse molaire et densité $d = \rho/\rho_{\mathrm{eau}}$.

### Partie I — Définition du cahier des charges

### Q28

> [!INDICATION]
> Quelle énergie faut-il pour rouler une heure à la puissance $P = 20$ kW ? Convertir le résultat en joules (1 kW·h = 3,6 MJ).

#### Solution

L'énergie nécessaire est $E = P \times \Delta t$, avec $P = 20\ \mathrm{kW}$ et $\Delta t = 1\ \mathrm{h}$ :

$$E = 20\ \mathrm{kW \cdot h}.$$

En joules ($1\ \mathrm{kW \cdot h} = 3{,}6 \cdot 10^{6}\ \mathrm{J}$) :

$$\boxed{E = 20 \times 3{,}6 \cdot 10^{6} = 7{,}2 \cdot 10^{7}\ \mathrm{J} = 20\ \mathrm{kW \cdot h}}$$

### Q29

> [!INDICATION]
> L'énergie massique $W_1$ est l'énergie disponible par kilogramme de carburant : quelle masse $m_1$ faut-il embarquer pour disposer de $E$ ?

#### Solution

La masse de carburant est $m_1 = \dfrac{E}{W_1}$, avec $W_1 = 12{,}3\ \mathrm{kW \cdot h \cdot kg^{-1}}$ :

$$m_1 = \frac{20}{12{,}3} \approx 1{,}6\ \mathrm{kg}.$$

$$\boxed{m_1 \approx 1{,}6\ \mathrm{kg}}$$

### Q30

> [!INDICATION]
> Commencer par calculer la quantité de matière de H2 : convertir $m_3 = 0{,}600$ kg en grammes pour utiliser $M(\mathrm{H_2}) = 2{,}0\ \mathrm{g \cdot mol^{-1}}$. Puis appliquer la loi des gaz parfaits à 298 K et 1 bar.

#### Solution

Quantité de dihydrogène : $m_3 = 0{,}600\ \mathrm{kg} = 600\ \mathrm{g}$ et $M(\mathrm{H_2}) = 2{,}0\ \mathrm{g \cdot mol^{-1}}$, donc

$$n = \frac{m_3}{M(\mathrm{H_2})} = \frac{600}{2{,}0} = 300\ \mathrm{mol}.$$

Gaz parfait : $P_0 V = n R T$, avec $T = 25 + 273 = 298\ \mathrm{K}$ et $P_0 = 1{,}0 \cdot 10^{5}\ \mathrm{Pa}$ :

$$V = \frac{n R T}{P_0} = \frac{300 \times 8{,}3 \times 298}{1{,}0 \cdot 10^{5}} \approx 7{,}4\ \mathrm{m^{3}}.$$

$$\boxed{V \approx 7{,}4\ \mathrm{m^{3}}}$$

> [!PIEGE]
> $m_3$ est en kilogrammes et $M$ en g/mol : convertir l'une des deux unités avant de diviser. Le volume obtenu (quelques m³) illustre précisément l'encombrement du stockage de H2 gazeux à pression ambiante, ce que la partie II se propose de résoudre avec l'acide formique.

### Q31

> [!INDICATION]
> Comparer les masses embarquées (1,6 kg d'essence, 160 kg de batterie, 0,600 kg de H2) et les contraintes de stockage : quelles conditions pour que batterie ou pile à combustible remplacent les carburants fossiles ?

#### Solution

- **Batteries** : on peut envisager de remplacer les carburants fossiles par des batteries à condition d'**améliorer leur énergie massique** (densité d'énergie) — aujourd'hui $m_2 = 160\ \mathrm{kg}$ contre $m_1 \approx 1{,}6\ \mathrm{kg}$ d'essence — et aussi de réduire leur coût et leur temps de recharge.
- **Piles à combustible** : on peut les envisager à condition de disposer d'un **stockage du dihydrogène sûr, compact et peu coûteux** (le H2 comprimé occupe un volume énorme et est inflammable ; un vecteur liquide comme l'acide formique est une piste), ainsi que de catalyseurs efficaces et durables.

### Partie II — Problématique du stockage

Rappel de cours : représentation de Lewis (règle du duet pour H, de l'octet pour C et O ; décompte des électrons de valence) ; acide fort = dissociation totale ($\mathrm{pH} = -\log C$), acide faible = dissociation partielle ; masse molaire, densité.

### Q32

> [!INDICATION]
> Compter les électrons de valence de HCOOH, puis placer l'atome central (le carbone) et répartir les doublets en respectant l'octet de C et O et le duet de H.

#### Solution

Électrons de valence : $2 \times 1$ (H) $+ 4$ (C) $+ 2 \times 6$ (O) $= 18$ électrons, soit 9 doublets. Règles utilisées : **règle de l'octet** pour C et O, **règle du duet** pour H. Le carbone est l'atome central, lié à un H, à un O par double liaison, et à un O par simple liaison portant l'hydrogène :

$$\mathrm{H - C(=O) - O - H}$$

Chaque oxygène porte deux doublets non liants. (Formule brute $\mathrm{HCOOH}$, acide méthanoïque.)

### Q33

> [!INDICATION]
> Calculer le pH qu'aurait une solution d'acide fort de concentration $C = 10^{-2}$ mol/L. Le pH mesuré est-il supérieur ou inférieur ? Que vaut $[\mathrm{H_3O^+}]$ par rapport à $C$ ?

#### Solution

Si l'acide formique était fort, on aurait $\mathrm{pH} = -\log C = 2$. Or la mesure donne $\mathrm{pH} = 2{,}9 > 2$ :

$$[\mathrm{H_3O^+}] = 10^{-2{,}9} \approx 1{,}3 \cdot 10^{-3}\ \mathrm{mol \cdot L^{-1}} \ll C = 10^{-2}\ \mathrm{mol \cdot L^{-1}}.$$

La dissociation est partielle (taux de dissociation $\alpha = \dfrac{10^{-2{,}9}}{10^{-2}} = 10^{-0{,}9} \approx 13\ \%$). **L'acide formique est un acide faible.**

> [!METHODE]
> Pour décider fort/faible : comparer le pH mesuré à $-\log C$. pH mesuré > $-\log C$ ⟺ acide faible (dissociation partielle).

### Q34

> [!INDICATION]
> Relire le document 4 : quels inconvénients du dihydrogène comprimé l'acide formique évite-t-il (état physique, inflammabilité, encombrement) ? Et que dit le texte sur l'énergie stockée par litre ?

#### Solution

Deux avantages de l'acide formique comme combustible (document 4) :

1. c'est un **liquide à température ambiante et très peu inflammable**, contrairement au dihydrogène gazeux inflammable : on évite les bouteilles pressurisées encombrantes et dangereuses, le stockage et le transport sont simples ;
2. sa **densité énergétique volumique est supérieure** : 1 L d'acide formique libère plus de 53 g de H2, contre environ 28 g pour 1 L de dihydrogène pur comprimé à 350 bar.

### Q35

> [!INDICATION]
> Le document 4 annonce une transformation « totale » de l'acide formique en CO2 et dihydrogène : écrire l'équation de décomposition équilibrée.

#### Solution

La décomposition catalytique totale de l'acide formique produit du dioxyde de carbone et du dihydrogène :

$$\boxed{\mathrm{HCOOH_{(l)} \;\longrightarrow\; CO_{2(g)} + H_{2(g)}}}$$

(Bilan vérifié : 1 C, 2 O, 2 H de chaque côté.)

### Q36

> [!INDICATION]
> Calculer la masse d'un litre d'acide formique avec la densité, puis sa quantité de matière (masse molaire 46 g/mol), puis la masse de H2 libérée d'après l'équation de Q35.

> [!INDICATION]
> Comparer le résultat à 53 g : l'affirmation du texte est-elle vérifiée ?

#### Solution

Masse d'un litre d'acide formique : $\rho = d \times \rho_{\mathrm{eau}} = 1{,}22 \times 1{,}0 \cdot 10^{3} = 1{,}22 \cdot 10^{3}\ \mathrm{kg \cdot m^{-3}}$, donc pour $V = 1\ \mathrm{L} = 10^{-3}\ \mathrm{m^{3}}$ :

$$m = \rho V = 1{,}22\ \mathrm{kg} = 1220\ \mathrm{g}.$$

Masse molaire $M(\mathrm{HCOOH}) = 2 \times 1{,}0 + 12{,}0 + 2 \times 16{,}0 = 46\ \mathrm{g \cdot mol^{-1}}$, d'où $n = \dfrac{1220}{46} \approx 26{,}5\ \mathrm{mol}$. D'après Q35, 1 mol d'acide formique libère 1 mol de H2 ($M = 2{,}0\ \mathrm{g \cdot mol^{-1}}$) :

$$m(\mathrm{H_2}) = 26{,}5 \times 2{,}0 \approx 53{,}0\ \mathrm{g}.$$

$$\boxed{m(\mathrm{H_2}) = \frac{2 \times 1220}{46} \approx 53\ \mathrm{g} > 53\ \mathrm{g}\ \text{(affirmation vérifiée)}}$$

### Q37

> [!INDICATION]
> Quel problème des énergies renouvelables (solaire, éolien) la première opération résout-elle ? À quoi sert la seconde opération dans la chaîne énergétique ?

#### Solution

- **Première opération** ($\mathrm{CO_2 + H_2 \to HCOOH}$, grâce à l'électricité des panneaux solaires) : stocker l'énergie des sources renouvelables **intermittentes** (solaire, éolien) sous forme chimique stable et liquide à température ambiante — l'acide formique joue le rôle de **vecteur du dihydrogène**, facilement transportable.
- **Seconde opération** ($\mathrm{HCOOH \to CO_2 + H_2}$, puis pile à combustible produisant de l'électricité) : restituer à la demande l'énergie ainsi stockée, sous forme électrique.

Le cycle est globalement **neutre en carbone** : le CO2 émis est celui qui avait été capté pour fabriquer l'acide formique.

### Partie III — Chimie du stockage

Rappel de cours : diagramme E–pH tracé à concentration $C_t$ et pression $P^\circ$ fixées ; frontière acide-base verticale à $\mathrm{pH} = \mathrm{p}K_a$ ; frontière redox donnée par Nernst, pente $-0{,}06\,p/n$ V/pH avec $p$ protons et $n$ électrons échangés ($\log(10)RT/F = 0{,}06$ V à 298 K).

### Q38

> [!INDICATION]
> Sur un diagramme E–pH, la frontière acide-base HCOOH/HCOO− est verticale (à pH = pKa) : de quel côté est la forme acide, de quel côté la forme basique ? À pH acide, quelle frontière redox sépare CO2 et HCOOH selon le potentiel ?

#### Solution

Le diagramme E–pH (figure 2) comporte trois domaines séparés par une frontière verticale à $\mathrm{pH} = \mathrm{p}K_a$ (équilibre acide-base $\mathrm{HCOOH / HCOO^-}$) et, à pH acide, par une frontière redox de pente $-0{,}06\ \mathrm{V/pH}$ (couple $\mathrm{CO_2 / HCOOH}$) :

- **domaine A** (potentiels élevés, au-dessus de la frontière oblique) : $\mathrm{CO_{2(g)}}$, l'oxydant (carbone au nombre d'oxydation $+\mathrm{IV}$) ;
- **domaine B** (potentiels bas, pH $< \mathrm{p}K_a$) : $\mathrm{HCOOH_{(aq)}}$, réducteur (carbone $+\mathrm{II}$) sous sa forme acide ;
- **domaine C** (pH $> \mathrm{p}K_a$) : $\mathrm{HCOO^-_{(aq)}}$ (ion méthanoate).

À pH $< \mathrm{p}K_a$, c'est la forme acide $\mathrm{HCOOH}$ qui prédomine ; à pH $> \mathrm{p}K_a$, c'est la forme basique $\mathrm{HCOO^-}$.

### Q39

> [!INDICATION]
> La frontière verticale entre les domaines de HCOOH et de HCOO− est à pH = pKa : lire cette valeur sur le diagramme. On peut aussi la retrouver par le calcul à partir des données de Q33.

#### Solution

La frontière entre les domaines B et C est verticale et située à $\mathrm{pH} = \mathrm{p}K_a$ du couple $\mathrm{HCOOH / HCOO^-}$ (à la concentration de tracé $C_t = 10^{-2}\ \mathrm{mol \cdot L^{-1}}$, la frontière acide-base est verticale) :

$$\boxed{\mathrm{p}K_a \approx 3{,}75}$$

Cohérent avec la mesure de Q33 : $\mathrm{pH} = 2{,}9$ pour $C = 10^{-2}\ \mathrm{mol \cdot L^{-1}}$ redonne $\mathrm{p}K_a \approx 3{,}7$.

### Q40

> [!INDICATION]
> Écrire la demi-équation redox entre CO2 et HCOOH (combien de H+ et de e− ?) et appliquer Nernst : quelle est la pente de E en fonction du pH ?

#### Solution

La frontière A/B est la frontière du couple redox $\mathrm{CO_2 / HCOOH}$ :

$$\mathrm{CO_{2(aq)} + 2\,H^{+} + 2\,e^{-} \;\rightleftharpoons\; HCOOH_{(aq)}}.$$

Par la formule de Nernst, avec $\log(10) \times \dfrac{RT}{F} = 0{,}06\ \mathrm{V}$ à 298 K :

$$E = E^{\circ} - \frac{0{,}06}{2}\log\!\left(\frac{[\mathrm{HCOOH}]}{P_{\mathrm{CO_2}}\,[\mathrm{H^+}]^{2}}\right) = \text{constante} - 0{,}06\,\mathrm{pH}.$$

$$\boxed{\text{la pente de la frontière A/B vaut } -0{,}06\ \mathrm{V \ par\ unité\ de\ pH}}$$

(2 protons échangés pour 2 électrons : pente $-0{,}06\ \mathrm{V/pH}$.)

> [!METHODE]
> Pente d'une frontière redox en E–pH : $-0{,}06\,p/n$ V/pH, où $p$ = nombre de H+ et $n$ = nombre d'électrons de la demi-équation.

### Q41

> [!INDICATION]
> À pH = 2,9, où se situe-t-on par rapport à pKa (Q39) ? Quelle espèce prédomine ? Son domaine recoupe-t-il celui de l'eau (droites en pointillés) ? Quelle réaction d'oxydoréduction en découle ?

#### Solution

À $\mathrm{pH} = 2{,}9 < \mathrm{p}K_a \approx 3{,}75$, l'espèce prédominante est l'acide formique $\mathrm{HCOOH}$. Or son domaine (B) est situé sous la droite en pointillés du couple $\mathrm{H^+ / H_2}$ : il est **disjoint du domaine de stabilité de l'eau**. Le réducteur $\mathrm{HCOOH}$ réagit donc avec l'oxydant $\mathrm{H^+}$ (demi-équations $\mathrm{HCOOH = CO_2 + 2\,H^+ + 2\,e^-}$ et $\mathrm{2\,H^+ + 2\,e^- = H_2}$) :

$$\boxed{\mathrm{HCOOH_{(aq)} \;\longrightarrow\; CO_{2(g)} + H_{2(g)}}}$$

C'est la réaction de Q35 : favorisée thermodynamiquement, elle est lente sans catalyseur (document 4). L'équilibre acide-base $\mathrm{HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+}$, qui fixe le pH à 2,9, est quant à lui déjà établi.

### Partie IV — Pile à combustible

Rappel de cours : dans une pile, l'anode est le siège de l'oxydation (borne −), la cathode celui de la réduction (borne +) ; les électrons passent par le circuit extérieur, les ions par l'électrolyte ; quantité d'électricité $Q = n_e \mathcal{F}$.

### Q42

> [!INDICATION]
> Écrire la demi-équation du couple H+/H2 (oxydation de H2 à l'anode) et celle du couple O2/H2O en milieu acide (réduction à la cathode) ; équilibrer les électrons.

#### Solution

- **Anode** (oxydation du combustible) : $\boxed{\mathrm{H_{2(g)} \;=\; 2\,H^{+}_{(aq)} + 2\,e^{-}}}$
- **Cathode** (réduction du comburant) : $\boxed{\mathrm{O_{2(g)} + 4\,H^{+}_{(aq)} + 4\,e^{-} \;=\; 2\,H_2O_{(l)}}}$

### Q43

> [!INDICATION]
> Combiner les deux demi-équations pour éliminer les électrons (multiplier celle de l'anode par 2) : quelle équation bilan ?

#### Solution

En combinant 2 fois la demi-équation d'anode avec celle de cathode (pour éliminer les électrons) :

$$\boxed{2\,\mathrm{H_{2(g)} + O_{2(g)} \;\longrightarrow\; 2\,H_2O_{(l)}}}$$

### Q44

> [!INDICATION]
> Sur le schéma de la figure 3 : repérer anode (−) et cathode (+), les gaz consommés à chaque électrode, le sens de migration des H+ dans l'électrolyte, le sens de circulation des électrons et du courant I dans le circuit extérieur.

#### Solution

Schéma de la pile (figure 3) complété :

```text
   Cathode (+)                    Anode (−)
   O2 (air) ↓                      ↑ H2
      │                            │
      ├──── Pt ────┤ électrolyte ├──── Pt ────┤
      │            │  (← H+)     │            │
      └──── R →────── I ──────────┴────────────┘
```

- à la **cathode** (borne **+**) : arrivée de O2 (air), production d'eau, réaction $\mathrm{O_2 + 4H^+ + 4e^- \to 2H_2O}$ ;
- à l'**anode** (borne **−**) : arrivée de H2, réaction $\mathrm{H_2 \to 2H^+ + 2e^-}$ ;
- dans le **circuit extérieur**, les **électrons** circulent de l'anode (−) vers la cathode (+) à travers $R$, et le **courant conventionnel $I$** circule de la cathode (+) vers l'anode (−) ;
- dans l'**électrolyte**, les ions $\mathrm{H^+}$ migrent de l'anode vers la cathode.

> [!PIEGE]
> Dans le circuit extérieur, les électrons vont de − vers + (anode → cathode), mais le courant conventionnel I va de + vers − : ne pas inverser.

### Q45

> [!INDICATION]
> Quel charge doit conduire l'électrolyte entre les deux demi-piles, et quels porteurs doit-il bloquer pour que le courant passe par la charge R ?

#### Solution

L'électrolyte doit **conduire les ions $\mathrm{H^+}$** de l'anode vers la cathode (fermeture ionique du circuit) tout en étant **isolant pour les électrons** : ceux-ci sont alors obligés de passer par le circuit extérieur, ce qui fournit le courant utile dans la charge $R$. Il sépare aussi les compartiments des deux gaz.

### Q46

> [!INDICATION]
> D'après la demi-équation de l'anode (Q42), combien d'électrons cède une molécule de H2 ? Multiplier par la quantité de H2 consommée (500 mol).

#### Solution

Chaque molécule $\mathrm{H_2}$ cède 2 électrons : la quantité de matière de porteurs de charge est

$$n_e = 2\,n(\mathrm{H_2}) = 2 \times 500 = 1{,}0 \cdot 10^{3}\ \mathrm{mol}.$$

$$\boxed{n_e = 1000\ \mathrm{mol}}$$

### Q47

> [!INDICATION]
> La charge libérée par $n_e$ moles de porteurs de charge de charge molaire $\mathcal{F}$ est $Q = n_e \mathcal{F}$ : application numérique.

#### Solution

La charge libérée est $Q = n_e \mathcal{F}$, avec $\mathcal{F} = 96\,500\ \mathrm{C \cdot mol^{-1}}$ :

$$\boxed{Q = 1000 \times 96\,500 = 9{,}65 \cdot 10^{7}\ \mathrm{C}}$$

### Q48

> [!INDICATION]
> Calculer la tension totale du stack (256 cellules en série de 0,7 V) et le courant débité à P = 20 kW. L'énergie disponible avec 500 mol de H2 s'obtient avec la tension par cellule (0,7 V) : E = n_e F × 0,7. En déduire le temps t = E/P.

> [!INDICATION]
> Convertir le temps en heures pour préparer Q49.

#### Solution

Les 256 cellules en série délivrent la tension totale $U = 256 \times 0{,}7 = 179{,}2\ \mathrm{V} \approx 179\ \mathrm{V}$. À la puissance $P = 20\ \mathrm{kW}$, le courant débité est $I = P/U \approx \dfrac{2{,}0 \cdot 10^{4}}{179} \approx 112\ \mathrm{A}$.

L'énergie récupérable avec 500 mol de H2 (chaque cellule fournit $0{,}7\ \mathrm{V}$ par couple $\mathrm{H_2}$ traité, soit $2\mathcal{F} \times 0{,}7\ \mathrm{V}$ par mole de H2) :

$$E = n_e \mathcal{F} \times 0{,}7 = 9{,}65 \cdot 10^{7} \times 0{,}7 \approx 6{,}8 \cdot 10^{7}\ \mathrm{J} \approx 18{,}8\ \mathrm{kW \cdot h}.$$

Durée de parcours des 100 km à la puissance $P = 20\ \mathrm{kW}$ :

$$t = \frac{E}{P} = \frac{6{,}8 \cdot 10^{7}}{2{,}0 \cdot 10^{4}} \approx 3{,}4 \cdot 10^{3}\ \mathrm{s} \approx 56\ \mathrm{min} \approx 0{,}94\ \mathrm{h}.$$

$$\boxed{t \approx 3{,}4 \cdot 10^{3}\ \mathrm{s} \approx 0{,}94\ \mathrm{h}}$$

**Remarque.** Les aides au calcul ($20/18 \approx 1{,}1$ ; $9{,}65/1{,}1 \approx 9$) orientent vers le calcul direct $t = Q/I \approx 9 \cdot 10^{5}\ \mathrm{s}$ (environ 10 jours). Il suppose que toute la charge $Q$ traverse la résistance sous 179 V, ce qui est faux pour des cellules en série (chacune est traversée par le même courant, seule $Q/256$ traverse le circuit extérieur) : l'énergie fournie serait $QU \approx 1{,}7 \cdot 10^{10}\ \mathrm{J} \approx 4\,800\ \mathrm{kW \cdot h}$, alors que la partie I associe $20\ \mathrm{kW \cdot h}$ à $0{,}600\ \mathrm{kg}$ de H2. Si l'on suit cette voie sur une copie, il faut signaler cette incohérence.

> [!METHODE]
> Pour un stack de $N$ cellules en série, l'énergie totale vaut $N \times U_{\text{cellule}} \times Q_{\text{par cellule}}$ ; avec la quantité totale de H2 fixée, cela revient à $n_e \mathcal{F} \times U_{\text{cellule}}$.

### Q49

> [!INDICATION]
> La vitesse est $v = d/t$ avec $d = 100$ km et le temps de Q48. Conclure : la vitesse est-elle satisfaisante, et quelles améliorations reste-t-il à apporter (rendement, masse, catalyseur, stockage) ?

#### Solution

Vitesse du véhicule : $v = \dfrac{d}{t} = \dfrac{100\ \mathrm{km}}{0{,}94\ \mathrm{h}} \approx 107\ \mathrm{km/h}$.

$$\boxed{v \approx 1{,}1 \cdot 10^{2}\ \mathrm{km/h}}$$

**Conclusion** : la vitesse obtenue est tout à fait convenable (de l'ordre des vitesses autoroutières) ; le calcul direct $t = Q/I$ évoqué en Q48 donnerait $v \approx 0{,}4\ \mathrm{km/h}$, valeur absurde. Le prototype du document 4 ne fournit toutefois que 2 kW pour 20 kW nécessaires, et il faut embarquer 500 mol d'acide formique (23 kg, soit 19 L) aux 100 km. Pour que les voitures roulent à l'acide formique, les améliorations à apporter portent surtout sur le **rendement de la pile** (0,7 V réalisés pour 1,23 V théoriques, soit environ 57 %), la **masse et l'encombrement** du stack, le **coût et la durabilité des catalyseurs** (platine), et le **stockage embarqué** du carburant liquide.

## Problème 3 — Oscillateurs en électronique

Rappel de cours : ALI idéal (impédance d'entrée infinie, $v_+ = v_-$ en régime linéaire, saturation à $\pm V_{\mathrm{sat}}$ sinon) ; loi des nœuds, loi des mailles ; condensateur $i = C\,\mathrm{d}v/\mathrm{d}t$ ; équation $\tau^2\ddot{x} + \tau(3-A)\dot{x} + x = 0$ de type oscillateur amorti (analogie mécanique $m\ddot{x} + f\dot{x} + kx = 0$).

### Partie I — Réalisation d'un oscillateur quasi-sinusoïdal

Rappel de cours : un oscillateur associe un amplificateur (gain $A$) et un filtre sélectif rebouclés ; l'ALI idéal a une impédance d'entrée infinie (aucun courant d'entrée).

**I.1 — Généralités**

### Q50

> [!INDICATION]
> Sur le schéma de la figure 5, repérer la boucle de contre-réaction négative (entrée − de l'ALI, résistances) et la boucle de rétroaction positive (entrée +, réseau RC).

#### Solution

Sur le schéma de l'oscillateur à filtre de Wien (figure 5) :

- la **partie amplificatrice** est constituée de l'ALI et des résistances $R_1$, $R_2$ (rétroaction négative sur l'entrée $-$ de l'ALI) ;
- la **partie filtre** est le réseau de Wien (branche série $R$–$C$ depuis la sortie $v_s$ vers le point A, et branche parallèle $R \parallel C$ entre le point A et la masse) qui ramène la tension $v_e$ sur l'entrée $+$ de l'ALI.

### Q51

> [!INDICATION]
> Quelle propriété de l'ALI idéal (impédance d'entrée) annule le courant d'entrée $i_e$ ?

#### Solution

L'ALI est supposé **idéal** : son impédance d'entrée est infinie, donc aucun courant ne pénètre dans ses entrées. Le courant $i_e$ sur le schéma est donc **nul** : $i_e = 0$.

**I.2 — Étude du filtre de Wien**

### Q52

> [!INDICATION]
> Relation courant–tension du condensateur de la branche série (convention récepteur) : écrire E1.

#### Solution

Pour le condensateur de capacité $C$ traversé par le courant $i$, avec $v_C$ la tension à ses bornes (convention récepteur) :

$$\boxed{\text{E1 : } i = C\,\frac{\mathrm{d}v_C}{\mathrm{d}t}}$$

### Q53

> [!INDICATION]
> Loi des nœuds au point A (avec $i_e = 0$) : le courant $i$ se partage entre la résistance $R$ et le condensateur $C$ en parallèle, soumis tous deux à $v_e$ : écrire E2.

#### Solution

Loi des nœuds au point A, avec $i_e = 0$ (Q51) : le courant $i$ arrivant par la branche série se répartit dans la résistance $R$ et le condensateur $C$ en parallèle, tous deux soumis à la tension $v_e$ :

$$\boxed{\text{E2 : } i = \frac{v_e}{R} + C\,\frac{\mathrm{d}v_e}{\mathrm{d}t}}$$

### Q54

> [!INDICATION]
> Loi des mailles le long de la branche série (de $v_s$ au point A) : exprimer $v_s$ en fonction de $R i$, $v_C$ et $v_e$ (E3).

#### Solution

Loi des mailles dans la branche série (de la sortie $v_s$ au point A) :

$$\boxed{\text{E3 : } v_s = R\,i + v_C + v_e}$$

### Q55

> [!INDICATION]
> Dériver E3 par rapport au temps, remplacer $\mathrm{d}v_C/\mathrm{d}t$ grâce à E1, puis $i$ et $\mathrm{d}i/\mathrm{d}t$ grâce à E2 ; faire apparaître la constante de temps $\tau = RC$.

> [!INDICATION]
> Le résultat doit avoir la forme $\mathrm{d}v_s/\mathrm{d}t = \tau\,\mathrm{d}^2 v_e/\mathrm{d}t^2 + 3\,\mathrm{d}v_e/\mathrm{d}t + v_e/\tau$ : identifier $\tau$.

#### Solution

En dérivant E3 par rapport au temps et en utilisant E1 ($\dfrac{\mathrm{d}v_C}{\mathrm{d}t} = \dfrac{i}{C}$) :

$$\frac{\mathrm{d}v_s}{\mathrm{d}t} = R\frac{\mathrm{d}i}{\mathrm{d}t} + \frac{i}{C} + \frac{\mathrm{d}v_e}{\mathrm{d}t}.$$

Avec E2 : $i = \dfrac{v_e}{R} + C\dfrac{\mathrm{d}v_e}{\mathrm{d}t}$ et $\dfrac{\mathrm{d}i}{\mathrm{d}t} = \dfrac{1}{R}\dfrac{\mathrm{d}v_e}{\mathrm{d}t} + C\dfrac{\mathrm{d}^{2}v_e}{\mathrm{d}t^{2}}$, d'où :

$$\frac{\mathrm{d}v_s}{\mathrm{d}t} = RC\,\frac{\mathrm{d}^{2}v_e}{\mathrm{d}t^{2}} + 3\,\frac{\mathrm{d}v_e}{\mathrm{d}t} + \frac{v_e}{RC}.$$

Soit, avec la constante de temps $\tau = RC$ :

$$\boxed{\frac{\mathrm{d}v_s}{\mathrm{d}t} = \tau\,\frac{\mathrm{d}^{2}v_e}{\mathrm{d}t^{2}} + 3\,\frac{\mathrm{d}v_e}{\mathrm{d}t} + \frac{v_e}{\tau} \quad\text{avec } \tau = RC}$$

> [!METHODE]
> Pour éliminer les variables auxiliaires ($i$, $v_C$) : dériver l'équation de mailles, puis tout exprimer avec E1 et E2.

**I.3 — Amplificateur**

### Q56

> [!INDICATION]
> L'ALI est en régime linéaire (contre-réaction sur −) : écrire $v_- = v_+ = v_e$, puis exprimer $v_-$ avec le pont diviseur $R_1$, $R_2$ en fonction de $v_s$. En déduire $A = v_s/v_e$.

#### Solution

L'ALI fonctionne en régime linéaire avec sa contre-réaction sur l'entrée $-$. En notant $v_+ = v_e$ (entrée $+$) et $v_- = v_+$ (ALI idéal), le pont diviseur $R_1$ (vers la masse), $R_2$ (vers la sortie) impose $v_- = \dfrac{R_1}{R_1 + R_2}\,v_s$, d'où :

$$v_s = \left(1 + \frac{R_2}{R_1}\right) v_e.$$

$$\boxed{A = \frac{v_s}{v_e} = 1 + \frac{R_2}{R_1}}$$

### Q57

> [!INDICATION]
> Poser $v_s = A v_e$, dériver (7) pour faire apparaître les dérivées de $v_s$, ou multiplier l'équation obtenue pour $v_e$ par $A$ : retrouver l'équation (8) en $v_s$.

#### Solution

On a $v_s = A\,v_e$. En dérivant deux fois et en reportant dans (7) :

$$\tau\,\frac{\mathrm{d}^{2}v_e}{\mathrm{d}t^{2}} + (3 - A)\frac{\mathrm{d}v_e}{\mathrm{d}t} + \frac{v_e}{\tau} = 0.$$

En multipliant par $\tau$ et en remplaçant $v_e$ par $v_s/A$ (l'équation est homogène) :

$$\boxed{\tau^{2}\,\frac{\mathrm{d}^{2}v_s}{\mathrm{d}t^{2}} + \tau\,(3 - A)\,\frac{\mathrm{d}v_s}{\mathrm{d}t} + v_s = 0}$$

**I.4 — Conditions d'oscillation**

### Q58

> [!INDICATION]
> L'équation (8) ressemble à l'équation d'un oscillateur mécanique amorti : à quelle condition le régime est-il harmonique (sinusoïdal pur, sans amortissement) ?

#### Solution

L'équation (8) est celle d'un oscillateur amorti (analogie mécanique : $m\ddot{x} + f\dot{x} + k x = 0$, où $f$ joue le rôle de $3 - A$). On obtient une **oscillation harmonique** (sinusoïdale pure, sans amortissement) si et seulement si le terme en dérivée première est nul :

$$\boxed{3 - A = 0 \quad\text{soit}\quad A = 3}$$

### Q59

> [!INDICATION]
> Avec la condition de Q58, l'équation (8) se réduit à $\tau^2 \ddot{v_s} + v_s = 0$ : quelle est la pulsation propre ? En déduire $f_0$.

#### Solution

Avec $A = 3$, l'équation (8) devient $\tau^{2}\ddot{v_s} + v_s = 0$ : pulsation propre $\omega_0 = \dfrac{1}{\tau}$, d'où

$$\boxed{f_0 = \frac{1}{2\pi\tau} = \frac{1}{2\pi RC}}$$

### Q60

> [!INDICATION]
> Sans apport d'énergie, l'oscillation s'amortirait : d'où vient l'énergie qui entretient l'oscillation ?

#### Solution

L'énergie nécessaire à l'oscillation provient de **l'alimentation continue de l'ALI** (les sources de tension $\pm V_{cc}$) : l'amplificateur fournit à chaque instant l'énergie qui compense les pertes du filtre. Sans cet apport d'énergie extérieure, toute oscillation s'amortirait (terme en $3 - A > 0$).

**I.5 — Qualité du signal fourni**

### Q61

> [!INDICATION]
> Observer les figures 6 et 7 : le signal temporel est-il un sinus parfait ? Que montre le spectre (raie fondamentale à f0 et harmoniques) ?

#### Solution

Le signal fourni n'est **pas strictement sinusoïdal** : un signal sinusoïdal n'a qu'une raie dans son spectre, alors que la figure 7 en montre deux, la raie principale à $f_0$ et une raie plus faible à $f_1$ (effet des non-linéarités de l'ALI, qui limitent l'amplitude). La raie à $f_0$ étant nettement dominante, on peut considérer le signal comme **quasi sinusoïdal**, de fréquence $f_0 = \dfrac{1}{2\pi RC}$.

### Q62

> [!INDICATION]
> Comment supprimer les harmoniques créées par l'écrêtage ? Penser à limiter l'amplitude sans saturation (diodes dans la contre-réaction) ou à filtrer entre f0 = 1 kHz et f1 = 10 kHz (passe-bas de fréquence de coupure intermédiaire).

> [!INDICATION]
> Pour le filtre passe-bas : $f_c = 1/(2\pi RC)$ ; proposer des valeurs concrètes de $R$ et $C$ donnant $f_c$ entre 1 kHz et 10 kHz.

#### Solution

Pour améliorer la qualité de $v_e$ (réduire les harmoniques), deux approches pratiques :

1. **Limiter l'amplitude sans écrêtage** : placer deux diodes tête-bêche (en série avec une résistance) dans la boucle de contre-réaction négative, de sorte que le gain $A$ se stabilise automatiquement juste au-dessus de 3 quand l'amplitude croît — l'ALI ne sature plus franchement ;
2. **Filtrer** : ajouter un filtre passe-bas de fréquence de coupure $f_c = \dfrac{1}{2\pi RC}$ choisie entre $f_0 = 1\ \mathrm{kHz}$ et $f_1 = 10\ \mathrm{kHz}$, par exemple $f_c \approx 2\ \mathrm{kHz}$ (soit $R \approx 8\ \mathrm{k\Omega}$ et $C \approx 10\ \mathrm{nF}$) : la fondamentale passe, les harmoniques sont atténuées.

### Partie II — Oscillateur à relaxation

Rappel de cours : ALI en comparateur (sortie à $\pm V_{\mathrm{sat}}$ selon le signe de $v_+ - v_-$) ; montage intégrateur inverseur : $\mathrm{d}u/\mathrm{d}t = -v/(RC)$ ; pour une rampe de pente constante, le temps pour parcourir une amplitude $\Delta u$ est $\Delta u / |\mathrm{d}u/\mathrm{d}t|$.

### Q63

> [!INDICATION]
> Quel régime de fonctionnement pour l'ALI de circuit 1 (linéaire ou saturé) ? Quelles valeurs peut prendre $v$ ? Exprimer $v_+$ en fonction de $u$ et $v$ ($R_1$ vers $u$, $R_2$ vers $v$) : la sortie bascule quand $v_+$ s'annule.

#### Solution

L'ALI idéal de circuit 1 fonctionne en **comparateur** (régime non linéaire, saturé) : sa sortie ne peut prendre que deux valeurs, $v = +V_{\mathrm{sat}}$ ou $v = -V_{\mathrm{sat}}$. En effet, la sortie n'est rebouclée (par $R_2$) que sur l'entrée non inverseuse : rétroaction positive seule. L'entrée $-$ est à la masse et la loi des nœuds à l'entrée $+$ (reliée à $u$ par $R_1$, à $v$ par $R_2$) donne $v_+ = \dfrac{R_2 u + R_1 v}{R_1 + R_2}$. La sortie reste à $+V_{\mathrm{sat}}$ tant que $v_+ > 0$, soit $u > -\dfrac{R_1}{R_2}V_{\mathrm{sat}}$ : elle bascule de $+V_{\mathrm{sat}}$ à $-V_{\mathrm{sat}}$ lorsque $u$ atteint

$$\boxed{u_{s1} = -\frac{R_1}{R_2}\,V_{\mathrm{sat}}}$$

et, symétriquement (admis), de $-V_{\mathrm{sat}}$ à $+V_{\mathrm{sat}}$ pour $u_{s2} = -u_{s1} = +\dfrac{R_1}{R_2}V_{\mathrm{sat}}$.

### Q64

> [!INDICATION]
> Tracer $v$ en fonction de $u$ : deux niveaux $\pm V_{\mathrm{sat}}$, avec les seuils $u_{s1}$ et $u_{s2} = -u_{s1}$ ; indiquer le sens de parcours (hystérésis).

#### Solution

Caractéristique $v(u)$ : cycle d'hystérésis centré en 0, de seuils $u_{s1} = -\dfrac{R_1}{R_2}V_{\mathrm{sat}}$ et $u_{s2} = +\dfrac{R_1}{R_2}V_{\mathrm{sat}}$ :

```text
  v
 +Vsat            ┏━━━━◄━━━┳━━━━━━━━━━━
                  ┃        ┃
 −Vsat ━━━━━━━━━━━┻━━━━►━━━┛
               u_s1     u_s2        → u
```

À $u$ croissant, on suit la branche basse jusqu'à $u_{s2}$ (saut vers $+V_{\mathrm{sat}}$) ; à $u$ décroissant, on suit la branche haute jusqu'à $u_{s1}$ (saut vers $-V_{\mathrm{sat}}$).

### Q65

> [!INDICATION]
> Si $v = +V_{\mathrm{sat}}$ constante, intégrer la relation (9) : quelle allure pour $u$, et quelle pente ?

#### Solution

D'après (9), si $v = +V_{\mathrm{sat}}$ est constante :

$$\frac{\mathrm{d}u}{\mathrm{d}t} = -\frac{v}{RC} = -\frac{V_{\mathrm{sat}}}{RC} < 0.$$

**$u$ est une rampe linéaire décroissante**, de pente $-\dfrac{V_{\mathrm{sat}}}{RC}$.

### Q66

> [!INDICATION]
> Pendant une demi-période, $v$ est constante : $u$ est une rampe entre les deux seuils $\pm(R_1/R_2)V_{\mathrm{sat}}$. Calculer la demi-période avec la pente $V_{\mathrm{sat}}/(RC)$, puis la fréquence $f = 1/T$. 

#### Solution

Pendant une demi-période, $v$ est constante et $u$ varie linéairement d'un seuil à l'autre, entre $-\dfrac{R_1}{R_2}V_{\mathrm{sat}}$ et $+\dfrac{R_1}{R_2}V_{\mathrm{sat}}$ (amplitude crête $V_{\max} = \dfrac{R_1}{R_2}V_{\mathrm{sat}}$), à la vitesse $\dfrac{V_{\mathrm{sat}}}{RC}$. La demi-période vaut donc

$$\frac{T}{2} = \frac{2 V_{\max}}{V_{\mathrm{sat}}/(RC)} = 2\,\frac{R_1}{R_2}\,RC.$$

D'où la période $T = 4\,\dfrac{R_1}{R_2}\,RC$ et la fréquence :

$$\boxed{f = \frac{1}{T} = \frac{R_2}{4\,R_1\,R\,C}}$$

### Q67

> [!INDICATION]
> Deux contraintes : l'amplitude du triangle $V_{\max} = (R_1/R_2)V_{\mathrm{sat}}$ doit valoir 2 V (avec $V_{\mathrm{sat}} = 15$ V) → en déduire $R_1$ connaissant $R_2$ ; la fréquence $f = R_2/(4R_1RC)$ doit valoir 1 kHz → en déduire $C$ connaissant $R$.

> [!INDICATION]
> Données : $R = R_2 = 1\,000\ \Omega$, $V_{\mathrm{sat}} = 15$ V. Vérifier le résultat en réinjectant dans l'expression de $f$.

#### Solution

Cahier des charges : signal triangulaire d'amplitude $V_{\max} = 2\ \mathrm{V}$, fréquence $f = 1\ \mathrm{kHz}$, $V_{\mathrm{sat}} = 15\ \mathrm{V}$, avec $R = R_2 = 1\,000\ \Omega$.

- Amplitude : $V_{\max} = \dfrac{R_1}{R_2}V_{\mathrm{sat}}$, donc $2 = \dfrac{R_1}{1000} \times 15$, soit

$$\boxed{R_1 = \frac{1000 \times 2}{15} \approx 133\ \Omega}$$

- Fréquence : $f = \dfrac{R_2}{4 R_1 R C} = \dfrac{V_{\mathrm{sat}}}{4 V_{\max} R C}$, donc

$$C = \frac{V_{\mathrm{sat}}}{4\,V_{\max}\,R\,f} = \frac{15}{4 \times 2 \times 1000 \times 1000} \approx 1{,}9 \cdot 10^{-6}\ \mathrm{F}.$$

$$\boxed{C \approx 1{,}9\ \mathrm{\mu F}}$$

Vérification : $f = \dfrac{15}{4 \times 2 \times 1000 \times 1{,}875 \cdot 10^{-6}} = 1{,}0 \cdot 10^{3}\ \mathrm{Hz}$ (résultat vérifié).

### Q68

> [!INDICATION]
> Quelle caractéristique de l'ALI (non idéale) limite la vitesse de variation de sa sortie, et donc la fréquence maximale de basculement ?

#### Solution

C'est le **slew rate** (vitesse de balayage, en V/µs) de l'ALI qui peut limiter la fréquence de fonctionnement : la sortie doit basculer entre $-V_{\mathrm{sat}}$ et $+V_{\mathrm{sat}}$ en un temps fini, et à haute fréquence elle ne peut plus suivre (on retrouve aussi la limite via le produit gain–bande passante et le temps de montée de l'ALI).

## Bilan

- **Problème 1** : transport en haute tension, $I = P/U$, $S = I/J$, $R = \rho\ell/S$, pertes Joule $P_J = RI^2$ ; pour $P = 100$ MW sur 100 km : $I_1 = 250$ A, $R_1 \approx 7{,}3\ \Omega$, $P_{J1} \approx 0{,}46$ MW, $\eta_1 \approx 99{,}5\ \%$ (400 kV) contre $I_2 = 1$ kA, $R_2 \approx 1{,}8\ \Omega$, $P_{J2} \approx 1{,}8$ MW, $\eta_2 \approx 98{,}2\ \%$ (100 kV). Transformateur torique : $\vec{B} = \dfrac{\mu_0 N i}{2\pi r}\vec{e_\theta}$, $L = N^2\dfrac{\mu_0 a}{2\pi}\ln\!\left(\dfrac{R+a}{R}\right)$, $M = N_1 N_2\dfrac{\mu_0 a}{2\pi}\ln\!\left(\dfrac{R+a}{R}\right)$, couplage parfait $M^2 = L_1 L_2$, rapport de transformation $u_2/u_1 = N_2/N_1$ ; rendement 100 % dans le modèle parfait, pas de transmission en continu, isolation galvanique si $N_1 = N_2$, feuilletage contre les courants de Foucault.
- **Problème 2** : $E = 20\ \mathrm{kW \cdot h} = 7{,}2 \cdot 10^{7}\ \mathrm{J}$ ; $m_1 \approx 1{,}6\ \mathrm{kg}$ d'essence ; 0,600 kg de H2 occupe $V \approx 7{,}4\ \mathrm{m^{3}}$ à 1 bar, 298 K. Acide formique (acide faible, $\mathrm{p}K_a \approx 3{,}75$) : liquide peu inflammable, 1 L libère $\approx 53$ g de H2 par $\mathrm{HCOOH \to CO_2 + H_2}$. Pile H2/O2 : $2\mathrm{H_2 + O_2 \to 2H_2O}$, $n_e = 1000$ mol, $Q = 9{,}65 \cdot 10^{7}$ C, $U = 179$ V, $E \approx 6{,}8 \cdot 10^{7}$ J, $t \approx 3{,}4 \cdot 10^{3}$ s pour 100 km, $v \approx 107\ \mathrm{km/h}$.
- **Problème 3** : oscillateur de Wien, $A = 1 + R_2/R_1$, équation $\tau^2 \ddot{v_s} + \tau(3-A)\dot{v_s} + v_s = 0$ avec $\tau = RC$ ; oscillation harmonique pour $A = 3$ (soit $R_2 = 2R_1$), fréquence $f_0 = \dfrac{1}{2\pi RC}$ ; énergie fournie par l'alimentation de l'ALI. Oscillateur à relaxation : seuils $\pm\dfrac{R_1}{R_2}V_{\mathrm{sat}}$, $f = \dfrac{R_2}{4R_1RC}$ ; dimensionnement $R_1 \approx 133\ \Omega$, $C \approx 1{,}9\ \mathrm{\mu F}$ pour $V_{\max} = 2$ V et $f = 1$ kHz ; limite haute fréquence = slew rate de l'ALI.

Méthodes à retenir : à puissance transportée fixée, les pertes Joule varient en $1/U^2$ (Q5–Q9) ; théorème d'Ampère sur un contour circulaire pour le tore, puis flux et inductances (Q10–Q22) ; loi de Faraday pour les tensions du transformateur ; $E = P\Delta t$ et $PV = nRT$ pour le cahier des charges ; Nernst pour les pentes des diagrammes E–pH (Q40) ; $Q = n\mathcal{F}$ pour les piles (Q46–Q48) ; lois des nœuds/mailles et dérivation pour le filtre de Wien (Q52–Q55) ; oscillateur harmonique = terme d'amortissement nul (Q58) ; rampe linéaire de l'intégrateur pour la période de l'oscillateur à relaxation (Q65–Q66).

Prérequis à revoir si besoin : effet Joule et rendement d'une ligne ; théorème d'Ampère et inductances ; acide faible et pKa ; formule de Nernst en E–pH ; fonctionnement d'une pile (anode, cathode, électrolyte, Faraday) ; ALI idéal (régimes linéaire et saturé), intégrateur, comparateur à hystérésis ; équations différentielles du second ordre et condition d'oscillation harmonique.
