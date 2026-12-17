# CCINP TPC — Physique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a62d0eca2ec2831ca194da88da283395498de6f4#diff-12a22e82f5dd02ec7664017e77f4aa128f77b9bdf7cf54f9e0bf9a4af32bdf52) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière TPC, session 2024 (TPC2P, **durée 4 h**, calculatrices **autorisées**, sujet de 20 pages). Le sujet comporte **deux problèmes indépendants et 59 questions** (Q1 à Q59).

**Découpage et notions mobilisées** :

- **Problème 1 — Autocuiseur (Q1–Q22)** : statique des fluides et équilibre d'un solide (soupape, pression de fonctionnement) ; thermique (bilan d'énergie, capacité thermique, pertes, équation différentielle linéaire du premier ordre et sa solution exponentielle) ; thermodynamique des corps purs (vapeur saturante, équilibre liquide-vapeur, chaleur latente de vaporisation, bilan enthalpique en régime permanent) ; modèle de l'atmosphère terrestre (loi de la statique des fluides, gaz parfait, gradient thermique, intégration séparable) ;
- **Problème 2 — Chant des dunes (Q23–Q59)** : mécanique des fluides (analyse dimensionnelle, nombre de Reynolds, loi de Stokes, traînée quadratique, écoulement de Couette, viscosité turbulente et profil logarithmique) ; mécanique du solide et des contacts (moments, équilibre, mise en mouvement, frottement de Coulomb et angle de talus) ; chocs et suites récurrentes (coefficient de restitution, vitesse limite) ; acoustique (onde plane progressive harmonique, impédance, intensité, niveau sonore en dB).

**Difficulté et gestion du temps** : 4 h pour 59 questions, soit environ 4 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite : Q3, Q6, Q16–Q17, Q25, Q33, Q45, Q51, Q56–Q57. Les questions « lecture graphique » (figures 5, 6, 8, 10, 11, 20, 21) se préparent en lisant l'axe et l'échelle avant de relever une valeur. **Questions abordables à ne pas manquer** : Q2–Q3 (statique), Q6, Q8–Q9 (équation différentielle classique), Q18–Q21 (atmosphère), Q23, Q25, Q29–Q34 (moments et tri), Q35–Q38 (Couette), Q44–Q45 (Coulomb), Q46–Q51 (chocs), Q55–Q56 (acoustique).

## Problème 1 (Autocuiseur) — Partie I : La soupape

Cette partie établit la pression de fonctionnement de l'autocuiseur à partir de l'équilibre mécanique de la soupape. **Rappel de cours** : une force de pression uniforme sur une surface plane de section $S$ a pour résultante $PS$, normale à la surface ; à l'équilibre, la résultante des forces appliquées à un solide est nulle (relation fondamentale de la statique). Une incertitude obtenue à partir d'une notice constructeur est de **type B** (a priori) ; une incertitude obtenue par statistique sur des mesures répétées est de **type A**.

**I.1 — Masse de la soupape.**

### Q1
> [!INDICATION]
> Que mesure une balance de cuisine, et que dit la notice (figure 3b) sur la précision de cette mesure ?

> [!INDICATION]
> La valeur affichée s'écrit avec le nombre de chiffres imposé par cette précision.

> [!INDICATION]
> L'incertitude provient-elle d'une série de mesures répétées (type A) ou d'une donnée du constructeur (type B) ?

#### Solution
La balance affiche 39 g (figure 3a). La notice indique une précision de l'ordre du gramme (figure 3b). On retient donc, avec cette marge indicative,

$$\boxed{m = (39 \pm 1)\ \text{g}}$$

L'évaluation de l'incertitude-type associée est de **type B** : elle provient de la notice du constructeur (donnée a priori), et non d'une série statistique de mesures répétées, qui serait de type A. Aucun calcul d'incertitude n'est demandé par la suite.

**I.2 — Équilibre de pression.**

### Q2
> [!INDICATION]
> Distinguer les actions de la vapeur et de l'air extérieur sur la soupape. Quelle force faut-il encore prendre en compte ?

> [!INDICATION]
> La soupape est à l'équilibre à hauteur constante : écrire la relation fondamentale de la statique selon la verticale.

#### Solution
En régime permanent, la soupape reste soulevée à hauteur constante. On représente les résultantes de pression sur la section efficace $S$ du conduit (figure 2c).

```text
             P_ext S
                ↓
          ┌─────┴─────┐
          │     G     │  soupape
          │     ↓ mg  │
          └─────┬─────┘
                ↑
                │ P_int S
             │     │
             │     │  conduit
```

- Le **poids** $m\vec g$ s'applique en $G$, verticalement vers le bas.
- La **résultante de la pression extérieure** $P_{ext}S$ est dirigée vers le bas. Les contributions opposées sur les faces exposées à l'air hors de la section $S$ se compensent.
- La **force de pression intérieure** $P_{int}S$ s'exerce sur la face inférieure, verticalement vers le haut.

La relation fondamentale de la statique selon la verticale (sans frottement) donne :

$$P_{int}S - P_{ext}S - mg = 0$$

### Q3
> [!INDICATION]
> Isoler $P_{int}$ dans le bilan de Q2.

> [!INDICATION]
> Attention aux unités : convertir $S = 7{,}00\ \text{mm}^2$ en m² avant l'application numérique.

#### Solution
D'après Q2 :

$$\boxed{P_{int} = P_{ext} + \frac{mg}{S}}$$

On utilise $S = 7{,}00\ \text{mm}^2 = 7{,}00\times 10^{-6}\ \text{m}^2$, $g = 9{,}81\ \text{m/s}^2$, $P_{ext} = 1{,}01\times 10^{5}\ \text{Pa}$.

Avec $m = 0{,}039\ \text{kg}$, on trouve la surpression

$$\frac{mg}{S} = \frac{0{,}039\times 9{,}81}{7{,}00\times 10^{-6}}\ \text{Pa} \approx 54{,}7\ \text{kPa}.$$

La pression absolue vaut donc

$$\boxed{P_{int} \approx 1{,}56\times 10^5\ \text{Pa} = 1{,}56\ \text{bar}.}$$

> [!METHODE]
> Soupape/piston : la surpression créée par le poids vaut $\frac{mg}{S}$ ; c'est elle qui règle la pression de cuisson.

### Q4
> [!INDICATION]
> Les indications de la figure 4 sont-elles des pressions absolues ou des surpressions par rapport à l'atmosphère ?

> [!INDICATION]
> L'une de ces pressions est celle réglée par la soupape (fonctionnement) ; à quoi peut bien servir l'autre, plus élevée ?

#### Solution
L'inscription **PF 55 kPa** de la figure 4 donne la surpression de fonctionnement. Elle concorde avec $P_{int}-P_{ext}\approx 54{,}7\ \text{kPa}$ (Q3).

L'indication **PS 100 kPa** correspond vraisemblablement à la surpression maximale admissible pour la sécurité de l'autocuiseur. L'indication de volume est la capacité de la cuve.

## Problème 1 (Autocuiseur) — Partie II : Mesures dans l'autocuiseur et exploitation

Cette partie modélise la montée en température de l'autocuiseur (deux modèles successifs), exploite le régime permanent de cuisson et en déduit le débit de vapeur, puis étend le modèle à la haute altitude. **Rappel de cours** : pour l'eau liquide et la cuve de capacité thermique totale $C$, sans changement d'état, $dU = C\,dT$ ; un bilan thermique pendant $dt$ s'écrit $\frac{dU}{dt} = \sum P_{\text{reçues}}$. Une équation différentielle linéaire du premier ordre $\frac{dT}{dt} + \frac{T}{\tau} = f(t)$ a pour solution la somme d'une solution particulière et de $B e^{-t/\tau}$. Au palier de cuisson, la puissance nette reçue sert à vaporiser de l'eau. Pour un corps pur diphasé en équilibre, fixer la pression fixe la température (saturation).

**II.1 — Premier modèle.**

### Q5
> [!INDICATION]
> Lire l'ordonnée des courbes de température à la date initiale $t = 0$ sur la figure 5.

#### Solution
Lecture de la figure 5 à $t = 0$ (température initiale du système {eau + autocuiseur}) :

$$\boxed{T_i \approx 20\ {}^\circ\text{C}}$$

### Q6
> [!INDICATION]
> Bilan thermique du système {eau + autocuiseur} entre $T_i$ et $T_f$, en supposant toute la puissance $P_{th}$ transmise : $P_{th}\Delta t = C\Delta T$.

> [!INDICATION]
> La capacité thermique totale du système est $C = m_e c_e + C_a$ ; exprimer $m_e$ à partir du volume $V_e = 1{,}00\ \text{L}$.

#### Solution
Bilan thermique sans pertes : toute la puissance $P_{th}$ sert à élever la température. La capacité thermique totale vaut $C = m_e c_e + C_a$, avec $m_e = \rho_e V_e = 1{,}00\ \text{kg}$ pour $V_e = 1{,}00\ \text{L}$ :

$$C = 1{,}00\times 4{,}18\times 10^{3} + 1{,}23\times 10^{3} = 5{,}41\times 10^{3}\ \text{J/K}$$

$$P_{th}\,\Delta t = C\,(T_f - T_i)$$

$$\boxed{\Delta t = \frac{(m_e c_e + C_a)(T_f - T_i)}{P_{th}}}$$

$$\boxed{\Delta t = \frac{5{,}41\times 10^{3}\times 80}{1{,}50\times 10^{3}} \approx 2{,}89\times 10^{2}\ \text{s} \approx 4\ \text{min}\ 49\ \text{s}}$$

### Q7
> [!INDICATION]
> Sur la figure 5, la température de 100 °C est-elle atteinte avant ou après la durée $\Delta t$ calculée ?

> [!INDICATION]
> Examiner les transferts thermiques aux parois et au contact de la plaque.

#### Solution
**Non.** Sur la figure 5, la courbe de température de l'eau atteint 100 °C vers **345 s** (échelle de droite). Le modèle sans pertes sous-estime donc la durée de chauffe d'environ 55 s.

Deux arguments justifiant cet écart :

1. **Les pertes thermiques vers l'extérieur.** Les parois chaudes de l'autocuiseur cèdent de l'énergie à l'air ambiant. Le second modèle en tient compte.
2. **Le rendement de la plaque chauffante.** Une partie de la puissance de la plaque peut être dissipée avant même de parvenir à la cuve.

**II.2 — Second modèle.**

### Q8
> [!INDICATION]
> Bilan thermique pendant $dt$ sur le système {eau + autocuiseur} : $dU = C\,dT = P_{th}\,dt - k(T - T_{ext})\,dt$.

> [!INDICATION]
> Mettre l'équation sous la forme $\frac{dT}{dt} + \frac{1}{\tau}(T - T_{ext}) = \frac{P_{th}}{\tau k}$ et identifier $\tau$.

#### Solution
Bilan thermique pendant l'intervalle infinitésimal $dt$ : l'énergie interne du système {eau + autocuiseur} varie de $dU = C\,dT$ avec $C = m_e c_e + C_a$ ; il reçoit $P_{th}\,dt$ de la plaque et cède $P_f(t)\,dt = k\,[T(t) - T_{ext}]\,dt$ :

$$C\,\frac{dT}{dt} = P_{th} - k\,[T(t) - T_{ext}]$$

$$\frac{dT}{dt} + \frac{1}{\tau}\left[T(t) - T_{ext}\right] = \frac{P_{th}}{\tau k}$$

avec :

$$\boxed{\tau = \frac{m_e c_e + C_a}{k}}$$

> [!METHODE]
> Pour une puissance de chauffe et une température extérieure constantes, le modèle de Q8 se ramène à $\frac{dT}{dt} + \frac{1}{\tau}T = \text{constante}$. La constante de temps est le rapport de la capacité thermique à la conductance thermique, $\tau = C/k$.

### Q9
> [!INDICATION]
> Injecter la forme proposée $T(t) = A + B\exp(-t/\tau)$ dans l'équation (1) et identifier terme à terme.

> [!INDICATION]
> Le terme constant donne $A$ ; la condition initiale $T(0) = T_i$ donne $B$.

#### Solution
On injecte $T(t) = A + B\exp(-t/\tau)$ dans l'équation (1). Les termes en $\exp(-t/\tau)$ s'éliminent ($-B/\tau + B/\tau = 0$) ; les termes constants donnent $\frac{A - T_{ext}}{\tau} = \frac{P_{th}}{\tau k}$. La condition initiale $T(0) = T_i$ fixe $B = T_i - A$ :

$$\boxed{A = T_{ext} + \frac{P_{th}}{k}}$$

$$\boxed{B = T_i - T_{ext} - \frac{P_{th}}{k}}$$

> [!PIEGE]
> Ne pas oublier la condition initiale : c'est elle qui fixe $B$ ; $A$ seul est la température de régime permanent $T_\infty$.

### Q10
> [!INDICATION]
> Sur la figure 6, relever la date $\Delta t'$ où la courbe coupe la droite horizontale $T_f = 100\ {}^\circ\text{C}$.

> [!INDICATION]
> Comparer $\Delta t'$ à $\Delta t$ de Q6 (les pertes allongent-elles la chauffe ?) et à la valeur expérimentale lue sur la figure 5.

#### Solution
Sur la figure 6, l'horizontale $T_f=100\ {}^\circ\text{C}$ coupe la courbe à mi-chemin environ entre 300 et 350 s. On lit

$$\boxed{\Delta t' \approx 325\ \text{s}.}$$

**Cohérence avec le premier modèle.** On a bien $\Delta t' > \Delta t \approx 289\ \text{s}$ puisque les pertes ralentissent la chauffe.

**Comparaison avec l'expérience.** L'estimation est satisfaisante pour la montée à 100 °C. L'écart avec les 345 s de la figure 5 tombe à environ 20 s, soit 6 %. Le modèle ne décrit toutefois pas la cuisson ultérieure. Sa courbe continue à monter au-delà de 200 °C, alors que la figure 5 présente un palier lié à la vaporisation et à l'ouverture de la soupape.

**II.3 — Augmentation de la vitesse de cuisson.**

### Q11
> [!INDICATION]
> Lire, sur les paliers de la figure 5 atteints au-delà de 500 s, la température et la pression de régime permanent.

> [!INDICATION]
> Vérifier la cohérence avec la courbe de vapeur saturante de la figure 7.

#### Solution
Au-delà de 500 s, on lit les valeurs des paliers de la figure 5. La température se lit sur l'axe de droite et la pression sur l'axe de gauche (courbe en tirets).

$$\boxed{T_p \approx 112\ {}^\circ\text{C}}$$

$$\boxed{P_p \approx 1{,}52\times 10^5\ \text{Pa} = 1{,}52\ \text{bar}}$$

Cette pression est proche des 1,56 bar prévus par le modèle de la soupape en Q3.

### Q12
> [!INDICATION]
> Quel organe fixe la pression en régime permanent ? Que devient la puissance thermique excédentaire ?

> [!INDICATION]
> Pour un corps pur diphasé (eau + vapeur) à pression fixée, que vaut la température ? (penser à la variance)

#### Solution
En régime permanent, la soupape évacue la vapeur en excès : la pression intérieure est fixée à $P_{int} = P_p$ par l'équilibre de la soupape (Q3). Le contenu de l'autocuiseur est alors un système diphasé {eau liquide + vapeur} en équilibre de saturation : à pression fixée, la température de saturation est fixée (variance 1 pour un corps pur diphasé). Toute la puissance thermique excédentaire ne sert plus à chauffer le contenu, mais à vaporiser de l'eau (chaleur latente de vaporisation), la vapeur produite s'échappant par la soupape. D'où $T = T_{sat}(P_p)$ et $P = P_p$ constantes.

### Q13
> [!INDICATION]
> Repérer d'abord le point de cuisson à l'air libre à partir de la température d'ébullition et de la pression atmosphérique.

> [!INDICATION]
> Où se place le point de cuisson en autocuiseur $\left(T_p, P_p\right)$ par rapport à la courbe de vapeur saturante ?

#### Solution
La courbe de pression de vapeur saturante de la figure 7 est croissante et convexe. On y reporte les deux points de cuisson à la précision de lecture près.

```text
     P (bar)
     ↑
2,0  │                                       ··
1,9  │                                    ···
1,8  │                                ····
1,7  │                             ···
1,6  │                         ····
1,5  │                     ···P
1,4  │                 ····
1,3  │            ·····
1,2  │       ·····
1,1  │  ·····
1,0  A··
     └─────────┬─────────┬─────────┬─────────┬──→ T (°C)
    100       105       110       115       120
```

- **A**, à l'air libre, correspond à $(T_a,P_a)=(100\ {}^\circ\text{C},\,1{,}01\ \text{bar})$.
- **P**, en autocuiseur, correspond à $(T_p,P_p)\approx(112\ {}^\circ\text{C},\,1{,}52\ \text{bar})$ (Q11).

Le point mesuré P est légèrement sous la courbe. À 1,52 bar, celle-ci donne une température de saturation entre 111 et 112 °C, en accord avec la figure 5 à moins d'un degré près.

### Q14
> [!INDICATION]
> Lire le facteur de cuisson $F$ à $T_p$ sur la figure 8 ; la durée de cuisson est inversement proportionnelle à $F$.

#### Solution
À $T_p \approx 112\ {}^\circ\text{C}$, on lit sur la figure 8 un facteur de cuisson $F \approx 2{,}5$.

La durée de cuisson est inversement proportionnelle au facteur de cuisson :

$$t = \frac{20{,}0\ \text{min}}{F}$$

$$\boxed{t \approx \frac{20{,}0}{2{,}5}\ \text{min} = 8{,}0\ \text{min}.}$$

**II.4 — Estimation du débit de vapeur.**

### Q15
> [!INDICATION]
> À la sortie de la soupape, le jet se mélange à l'air ambiant. Comment évolue sa température ?

> [!INDICATION]
> Comparer la pression partielle de vapeur d'eau à la pression de vapeur saturante à la température du mélange.

#### Solution
La vapeur saturante à environ 112 °C se détend jusqu'à la pression atmosphérique puis se mélange à l'air ambiant plus froid. Le refroidissement du jet abaisse fortement la pression de vapeur saturante. Là où la pression partielle de vapeur d'eau dépasse cette limite, **une partie de la vapeur se condense en fines gouttelettes** qui diffusent la lumière. La seule baisse de pression ne suffit pas à établir qu'il y a condensation.

### Q16
> [!INDICATION]
> Bilan enthalpique en régime permanent sur l'autocuiseur : $\sum P = 0$.

> [!INDICATION]
> Pour une masse vaporisée pendant une durée donnée, exprimer l'énergie nécessaire à l'aide de l'enthalpie massique de vaporisation.

#### Solution
Bilan enthalpique en régime permanent : l'autocuiseur reçoit $P_{th}$ de la plaque, cède $P_f$ vers l'extérieur, et vaporise le débit massique $D_m$ (chaleur latente $\Delta_{vap}h$) :

$$P_{th} - P_f - D_m\,\Delta_{vap}h = 0$$

$$D_m = \frac{P_{th} - P_f}{\Delta_{vap}h} = \frac{600 - 350}{2{,}23\times 10^{6}}$$

$$\boxed{D_m = \frac{250}{2{,}23\times 10^{6}} = 1{,}12\times 10^{-4}\ \text{kg/s} \approx 1{,}1\times 10^{2}\ \text{mg/s}}$$

> [!METHODE]
> En régime permanent, le bilan enthalpique se résume à : puissance apportée = puissance cédée + puissance absorbée par le changement d'état ($D_m\Delta h$).

### Q17
> [!INDICATION]
> Masse perdue = débit massique × durée ; comparer à la masse d'eau initiale $m_e = 1{,}00\ \text{kg}$.

#### Solution
Masse d'eau perdue pendant une cuisson de 10,0 min :

$$\Delta m = D_m \times 600\ \text{s}$$

$$\boxed{\Delta m \approx 6{,}7\times 10^{-2}\ \text{kg} \approx 67\ \text{g}}$$

Cela représente environ 6,7 % de la masse initiale. Avec $\rho_e \approx 1{,}00\ \text{kg/L}$, le volume perdu vaut $\Delta V = \Delta m/\rho_e \approx 67\ \text{mL}$. L'hypothèse $\mathcal{H}$ (volume d'eau liquide constant, égal à $V_e$) est encore raisonnable sur 10,0 min.

Sur 30,0 min, la perte serait triplée : $\Delta m \approx 0{,}20\ \text{kg}$, soit 0,20 L, c'est-à-dire **20 % du volume d'eau initial** : l'hypothèse $\mathcal{H}$ n'est alors plus vraiment vérifiée sur les durées de cuisson usuelles de 30 min.

**II.5 — Intérêt de l'autocuiseur en altitude.**

### Q18
> [!INDICATION]
> Loi des gaz parfaits : $P = \rho r T$ avec $r = R/M_a$.

#### Solution
Loi des gaz parfaits appliquée à l'air, de masse molaire $M_a$ et de constante $R$ : $P = \rho\,r\,T$ avec $r = R/M_a$, d'où :

$$\boxed{\rho(z) = \frac{M_a\,P(z)}{R\,T(z)}}$$

### Q19
> [!INDICATION]
> Équilibre d'une tranche d'air $dx\,dy\,dz$ : forces de pression sur les deux faces horizontales + poids.

> [!INDICATION]
> Faire tendre $dz$ vers 0 pour obtenir l'équation différentielle.

#### Solution
La tranche d'air, supposée en équilibre à l'altitude $z$, est soumise à son poids et aux forces de pression. Les forces de pression sur les faces latérales, normales à $Ox$ et $Oy$, se compensent deux à deux. En projection sur $Oz$ vertical ascendant, les pressions sur les deux faces horizontales et le poids donnent

$$P(z)\,dx\,dy - P(z+dz)\,dx\,dy - \rho(z)\,g\,dx\,dy\,dz = 0$$

$$-\frac{dP}{dz}\,dz\,dx\,dy - \rho(z)\,g\,dx\,dy\,dz = 0$$

$$\boxed{\frac{dP(z)}{dz} + \rho(z)\,g = 0}$$

> [!METHODE]
> Loi fondamentale de la statique des fluides : $\frac{dP}{dz} = -\rho g$ (z vertical ascendant) — la pression décroît quand l'altitude augmente.

### Q20
> [!INDICATION]
> Substituer $\rho(z)$ (Q18) et $T(z) = T_0 - az$ dans l'équation (2).

> [!INDICATION]
> Mettre le membre de droite sous la forme $\alpha\,\frac{-a\,dz}{T_0 - az}$ et identifier $\alpha$.

#### Solution
En substituant Q18 et $T(z) = T_0 - az$ dans l'équation (2) :

$$\frac{1}{P}\frac{dP}{dz} = -\frac{M_a\,g}{R\,(T_0 - az)}$$

$$\frac{dP(z)}{P(z)} = \frac{M_a\,g}{a\,R}\times \frac{-a\,dz}{T_0 - az}$$

$$\boxed{\frac{dP(z)}{P(z)} = \alpha\,\frac{-a\,dz}{T_0 - az}}$$

$$\boxed{\alpha = \frac{M_a\,g}{a\,R}}$$

### Q21
> [!INDICATION]
> Intégrer l'équation (3) terme à terme entre 0 et $z$.

> [!INDICATION]
> Poser $u=T_0-az$ et utiliser $P(0)=P_0$.

#### Solution
On intègre l'équation (3) entre 0 et $z$ avec $P(0)=P_0$ et $T_0-az>0$. En posant $u=T_0-az$, on a $du=-a\,dz$, d'où

$$\ln\frac{P(z)}{P_0} = \alpha\ln\frac{T_0 - az}{T_0}$$

$$\boxed{P(z) = P_0\left(1 - \frac{a\,z}{T_0}\right)^{\alpha}}$$

### Q22
> [!INDICATION]
> Quelle différence de pression l'équilibre de la soupape en Q3 impose-t-il à toute altitude ?

> [!INDICATION]
> Lire sur la figure 7 la température de saturation à cette pression.

> [!INDICATION]
> Vérification d'ordre de grandeur : l'écart $\Delta T = T_p - 100\ {}^\circ\text{C}$ est-il conservé ?

#### Solution
La soupape maintient la même surpression $\Delta P=mg/S$ à toute altitude puisque $g$ est supposé uniforme. D'après Q3, cette surpression vaut environ 0,547 bar, en accord avec l'inscription de la figure 4. À l'altitude où $P_{ext}'=0{,}70\ \text{bar}$, on obtient

$$P_{int}' = P_{ext}' + \frac{mg}{S} \approx (0{,}70+0{,}547)\ \text{bar} \approx 1{,}25\ \text{bar}.$$

À cette pression, on lit sur la **figure 7** la température d'ébullition de l'eau dans l'autocuiseur.

$$\boxed{T' \approx 106\ {}^\circ\text{C}}$$

L'eau bout à 90 °C à l'air libre à cette altitude. **L'autocuiseur permet donc de gagner environ 16 °C**, contre environ 12 °C en plaine (Q11). Il est particulièrement utile en altitude, où il permet même de dépasser la température d'ébullition à l'air libre au niveau de la mer.

## Problème 2 (Chant des dunes) — Partie I : Action du vent

Cette partie quantifie l'action du vent sur un grain de sable (traînée, portance), en déduit les conditions de mise en mouvement et de soulèvement du grain, puis le tri des grains par le vent. **Rappel de cours** : analyse dimensionnelle (on identifie les puissances des grandeurs de base M, L, T des deux membres) ; nombre de Reynolds $Re = \frac{\rho d U}{\eta}$ (rapport des effets d'inertie aux effets visqueux) ; loi de Stokes $F_t = 6\pi\eta R U$ valable à petit $Re$ ; sur le plateau à grand $Re$, $C_x$ est presque constant et la traînée est quadratique en $U$.

Pour un solide, le moment d'une force $\vec F$ appliquée en $P$ par rapport à un point $I$ vaut $\overrightarrow{IP}\wedge\vec F$ ; l'équilibre d'un solide exige que la résultante des forces et la résultante des moments en un point soient nulles.

**I.1 — Écoulement de l'air autour d'un grain de sable.**

### Q23
> [!INDICATION]
> Écrire les dimensions de chaque facteur de $F_t=\frac{\pi}{2}C_x R^\alpha U^\beta \rho^\gamma$, sachant que $C_x$ est sans dimension.

> [!INDICATION]
> Identifier séparément les puissances de M, de L et de T dans $[F_t] = MLT^{-2}$.

#### Solution
L'énoncé propose $F_t=\frac{\pi}{2}C_x R^\alpha U^\beta \rho^\gamma$, où $C_x$ est sans dimension. On doit donc avoir

$$[F_t] = M\,L\,T^{-2}$$

$$\begin{aligned}
\left[R^\alpha U^\beta \rho^\gamma\right]
&= L^\alpha(LT^{-1})^\beta(ML^{-3})^\gamma\\
&= M^\gamma L^{\alpha+\beta-3\gamma} T^{-\beta}.
\end{aligned}$$

L'identification des exposants de $M$, $T$ et $L$ impose respectivement $\gamma=1$, $-\beta=-2$ et $\alpha+\beta-3\gamma=1$. On obtient

$$\boxed{\gamma = 1}$$

$$\boxed{\beta = 2}$$

$$\boxed{\alpha = 2}$$

À $C_x$ fixé, la traînée est proportionnelle à $\rho$, à $R^2$ (une section) et à $U^2$.

> [!METHODE]
> En analyse dimensionnelle, poser d'abord la dimension du membre de gauche, développer celle du membre de droite, puis résoudre le petit système linéaire sur les exposants.

### Q24
> [!INDICATION]
> Nommer le régime d'écoulement selon que $Re$ est petit devant 1 ou grand devant 1.

#### Solution
- Pour $Re \ll 1$, l'écoulement de Stokes est **laminaire** et dominé par la viscosité.
- Pour $Re \gg 1$, l'inertie domine. À très grand nombre de Reynolds, le sillage de la sphère est **turbulent**.

### Q25
> [!INDICATION]
> Identifier la loi de Stokes $F_t = 6\pi\eta R U$ à l'expression $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ pour exprimer $C_x$.

> [!INDICATION]
> Faire apparaître $Re = \frac{\rho d U}{\eta} = \frac{2\rho R U}{\eta}$ ($d = 2R$).

#### Solution
On identifie la loi de Stokes $F_t = 6\pi\eta R U$ à l'expression générale $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ :

$$C_x = \frac{6\pi\eta R U}{\frac{\rho}{2}\pi R^2 U^2} = \frac{12\eta}{\rho R U}$$

Avec le nombre de Reynolds $Re = \frac{\rho d U}{\eta} = \frac{2\rho R U}{\eta}$ :

$$\boxed{C_x = \frac{24}{Re}}$$

Sur le graphe log-log de la figure 10, $C_x=24/Re$ est une droite de pente $-1$. On retrouve cette pente à faible nombre de Reynolds et, pour $Re=0{,}1$, une valeur proche des 240 prévus.

### Q26
> [!INDICATION]
> Sur la figure 10, que vaut $C_x$ lorsque $Re \gg 1$ (allure de la courbe) ?

#### Solution
À l'extrémité droite de la figure 10, pour $Re$ de l'ordre de $10^4$ à $10^5$, le coefficient de traînée atteint un quasi-plateau à $C_x \approx 0{,}4$. D'après Q23,

$$\boxed{F_t \approx 0{,}2\,\rho\pi R^2 U^2.}$$

C'est la traînée **quadratique** en $U$ (régime de Newton).

### Q27
> [!INDICATION]
> $Re = \frac{\rho d U}{\eta}$ : convertir $U = 2{,}0\ \text{km/h}$ en m/s et lire $d$ (mode de la distribution) sur la figure 11.

> [!INDICATION]
> Lire ensuite $C_x$ sur la figure 10 à la valeur de $Re$ trouvée.

#### Solution
$Re = \frac{\rho d U}{\eta}$, avec $U = 2{,}0\ \text{km/h} = 0{,}556\ \text{m/s}$ et $d$ lu sur la courbe de dispersion de la figure 11 (mode de la distribution granulométrique : $d \approx 0{,}3\ \text{mm}$) :

$$Re = \frac{1{,}1\times 3{,}0\times 10^{-4}\times 0{,}556}{1{,}8\times 10^{-5}} \approx 10$$

Lecture de la figure 10 à $Re \approx 10$ :

$$\boxed{C_x \approx 4{,}3}$$

Cette valeur est reprise dans les données de Q33.

> [!PIEGE]
> Toujours convertir les vitesses en m/s (SI) avant le calcul d'un nombre de Reynolds.

### Q28
> [!INDICATION]
> Distinguer les actions exercées à distance, celles de l'air et le contact entre grains. Repérer les points d'application sur la figure 12.

#### Solution
Bilan des quatre forces agissant sur le grain :

- le **poids** $m\vec g$, appliqué au centre de gravité $G$ ;
- la **traînée** $\vec F_t = F_t\vec u_x$ (horizontale, selon le vent), appliquée en $G$ ;
- la **portance** $\vec F_p = \alpha F_t\,\vec u_y$ (verticale ascendante), appliquée au centre du grain, donc en $G$.
- l'**action de contact** du support, de résultante $\vec R_I$ appliquée en $I$. La normale au contact est portée par la droite $(IG)$.

### Q29
> [!INDICATION]
> Moment en $I$ : seules les forces appliquées en $G$ y contribuent ; écrire $\vec M_I = \overrightarrow{IG}\wedge(m\vec g + \vec F_t + \vec F_p)$.

> [!INDICATION]
> Géométrie de l'empilement de sphères : triangle équilatéral des centres → $\overrightarrow{IG}$ fait un angle $\pi/6$ avec la verticale ; bras de levier $R/2$ et $R\sqrt{3}/2$.

> [!INDICATION]
> Projeter chaque moment (poids : rappel ; traînée et portance : renversant) et sommer.

#### Solution
Seules les forces appliquées en $G$ ont un moment non nul en $I$ (l'action de contact est appliquée en $I$) :

$$\vec M_I(\vec F_{ext}) = \overrightarrow{IG}\wedge(m\vec g + \vec F_t + \vec F_p)$$

Géométrie de l'empilement de sphères : les centres des grains forment un triangle équilatéral, donc $\overrightarrow{IG}$ fait un angle $\pi/6$ avec la verticale ; les bras de levier sont $R\sin(\pi/6) = R/2$ (horizontal) et $R\cos(\pi/6) = R\sqrt{3}/2$ (vertical) — les valeurs $1/2$ et $\sqrt{3}/2$ données dans l'énoncé.

En projetant sur l'axe du moment (noté $\vec u_z$ dans l'énoncé, positif dans le sens de rappel du poids) :

$$\mathcal{M}_{poids} = mg\,\frac{R}{2}$$

$$\mathcal{M}_{\text{traînée}} = -F_t\,\frac{R\sqrt{3}}{2}$$

$$\mathcal{M}_{portance} = -\alpha F_t\,\frac{R}{2}$$

$$\vec M_I(\vec F_{ext}) = R\left[\frac{mg}{2} - \frac{\sqrt{3}+\alpha}{2}F_t\right]\vec u_z$$

Avec le modèle quadratique $F_t = C_x\frac{\rho}{2}\pi R^2 U^2$ :

$$\boxed{\vec M_I(\vec F_{ext}) = \frac{R}{2}\left[mg - \frac{1}{2}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2\right]\vec u_z}$$

> [!METHODE]
> Pour un moment de renversement : calculer le moment de chaque force par rapport au point de contact (bras de levier = composante perpendiculaire de $\overrightarrow{IG}$), le poids fait rappel, les forces aérodynamiques renversent.

### Q30
> [!INDICATION]
> Le grain est déplacé vers l'aval quand le moment renversant dépasse le moment de rappel : écrire $M_I < 0$.

#### Solution
Le grain est déplacé dans la direction $\vec u_x$ (renversé vers l'aval) lorsque le moment renversant (traînée + portance) l'emporte sur le moment de rappel (poids), c'est-à-dire lorsque $M_I < 0$ :

$$\frac{1}{2}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2 > mg$$

$$\boxed{m < \frac{1}{2g}(\sqrt{3}+\alpha)\,C_x\rho\pi R^2 U^2}$$

### Q31
> [!INDICATION]
> Au point de séparation, quelle composante de la résultante des forces détermine si un grain libre retombe ?

#### Solution
Au point de séparation, après la crête (figure 13), la traînée est horizontale. Pour un grain libre, la projection verticale de la relation fondamentale de la dynamique donne $ma_y=\alpha F_t-mg$. Dans ce modèle, le grain retombe ou reste au sol si le poids l'emporte sur la portance. L'égalité marque le seuil de soulèvement. En imposant $mg>\alpha F_t$, on obtient

$$\boxed{m > \frac{\alpha}{2g}\,C_x\rho\pi R^2 U^2}$$

### Q32
> [!INDICATION]
> Exprimer la masse du grain sphérique en fonction de $\mu$ et $d$ : $m = \mu\frac{\pi}{6}d^3$, et $R = d/2$.

> [!INDICATION]
> Simplifier les deux inégalités de Q30 et Q31 : il reste $\kappa = \mu d$.

#### Solution
Un grain sphérique de diamètre $d$ (rayon $R = d/2$), de masse volumique $\mu$, a pour masse $m = \mu\frac{\pi}{6}d^3$.

Inégalité de Q31 : $\mu\frac{\pi}{6}d^3 > \frac{\alpha}{2g}C_x\rho\pi\frac{d^2}{4}U^2$, qui se simplifie en faisant apparaître $\kappa = \mu d$ :

$$\boxed{\kappa_{min} = \frac{3\alpha C_x\rho U^2}{4g}}$$

Inégalité de Q30 : $\mu\frac{\pi}{6}d^3 < \frac{\sqrt{3}+\alpha}{2g}C_x\rho\pi\frac{d^2}{4}U^2$ :

$$\boxed{\kappa_{max} = \frac{3(\sqrt{3}+\alpha)C_x\rho U^2}{4g}}$$

Les conditions strictes donnent $\kappa_{min}<\kappa<\kappa_{max}$. En incluant les deux seuils pour délimiter la bande demandée, on obtient

$$\boxed{\kappa \in [\kappa_{min}\ ;\ \kappa_{max}]}$$

### Q33
> [!INDICATION]
> Application numérique directe : attention à $U$ en m/s.

#### Solution
Avec $\alpha = 9{,}5$, $C_x = 4{,}3$, $\rho = 1{,}1\ \text{kg/m}^3$, $U = 2{,}0\ \text{km/h} = 0{,}556\ \text{m/s}$, $g = 9{,}81\ \text{m/s}^2$ :

$$C_x\rho U^2 = 4{,}3\times 1{,}1\times (0{,}556)^2 \approx 1{,}46\ \text{kg/m}^3\cdot\text{m}^2/\text{s}^2$$

$$\kappa_{min} = \frac{3\times 9{,}5\times 1{,}46}{4\times 9{,}81} \approx 1{,}06\ \text{kg/m}^2$$

$$\boxed{\kappa_{max} = \frac{3(\sqrt{3}+9{,}5)\times 1{,}46}{4\times 9{,}81} \approx 1{,}25\ \text{kg/m}^2}$$

$$\boxed{\kappa \in [1{,}06\ ;\ 1{,}25]\ \text{kg/m}^2}$$

### Q34
> [!INDICATION]
> Quel dispositif physique sélectionne une bande étroite de « fréquences » autour d'une valeur centrale, avec un facteur de qualité $Q = \frac{\text{valeur centrale}}{\text{largeur}}$ ?

> [!INDICATION]
> Calculer $\kappa_0$, $\Delta\kappa$ et $Q$ ; conclure sur la sélectivité du tri.

#### Solution
**Analogie : un filtre passe-bande** (circuit RLC sélectif, ou cavité résonante) : il laisse passer une bande étroite de fréquences centrée sur une valeur centrale, avec le facteur de qualité $Q = \frac{\text{valeur centrale}}{\text{largeur de la bande}}$.

Transposé au tri des grains par le vent :

- valeur centrale : $\kappa_0 = \frac{\kappa_{min}+\kappa_{max}}{2} \approx 1{,}16\ \text{kg/m}^2$ ;
- bande passante : $\Delta\kappa = \kappa_{max}-\kappa_{min} \approx 0{,}19\ \text{kg/m}^2$ ;

$$\boxed{Q = \frac{\kappa_0}{\Delta\kappa} = \frac{2\alpha+\sqrt{3}}{2\sqrt{3}} \approx 6{,}0}$$

La largeur relative vaut $\Delta\kappa/\kappa_0 \approx 1/6 \approx 17\ \%$. **Le vent effectue donc un tri assez sélectif sur le produit $\mu d$.** À masse volumique donnée, ce tri resserre la distribution des diamètres.

**I.2 — Profil de vitesse au-dessus d'une dune.**

**Rappel de cours.** Pour connaître l'accélération d'une particule de fluide, on suit sa vitesse le long de sa trajectoire. La relation fondamentale de la dynamique appliquée à une particule de fluide fait intervenir le poids, la résultante des forces de pression et la force de viscosité $\delta\vec F = \pm\eta\frac{dv_x}{dy}dS\,\vec u_x$. Dans le modèle turbulent du sujet, on remplace $\eta$ par une viscosité turbulente $\eta(y)$ (modèle de la longueur de mélange).

### Q35
> [!INDICATION]
> Quelle est la trajectoire d'une particule lorsque $\vec v=v_x(y)\vec u_x$ ? L'altitude de cette particule peut-elle changer ?

#### Solution
La vitesse $\vec v=v_x(y)\vec u_x$ n'a pas de composante selon $Oy$. Chaque particule se déplace donc à altitude $y$ constante. L'écoulement étant stationnaire et invariant selon $Ox$, la vitesse garde la même valeur et la même direction tout au long de la trajectoire. Ainsi,

$$\boxed{\vec a=\vec 0.}$$

### Q36
> [!INDICATION]
> Trois forces sur la particule de fluide de masse $\delta m = \rho\,dx\,dy\,dz$ : poids, résultante des forces de pression, force de viscosité.

> [!INDICATION]
> Sur quelles faces agissent la pression et la viscosité ? (les faces normales à $Ox$ et $Oz$ se compensent)

#### Solution
La particule de fluide est soumise à trois forces :

- Son **poids** vaut $-\rho g\,dx\,dy\,dz\,\vec u_y$.
- Les **forces de pression** sur les faces normales à $Ox$ et $Oz$ se compensent car $p$ ne dépend que de $y$. Les deux autres faces donnent

$$\begin{aligned}
\delta\vec F_{\text{pression}}
&=[p(y)-p(y+dy)]\,dx\,dz\,\vec u_y\\
&\simeq-\frac{dp}{dy}\,dx\,dy\,dz\,\vec u_y.
\end{aligned}$$

- Les **forces de viscosité** sur les faces supérieure et inférieure interviennent avec des signes opposés. Au premier ordre,

$$\begin{aligned}
\delta\vec F_{\text{visc}}
&=\eta\big[v_x'(y+dy)-v_x'(y)\big]\,dx\,dz\,\vec u_x\\
&\simeq\eta\,v_x''(y)\,dx\,dy\,dz\,\vec u_x.
\end{aligned}$$

Projections : selon $\vec u_x$ seule la viscosité agit ; selon $\vec u_y$ agissent le poids et la pression ; selon $\vec u_z$ aucune force.

### Q37
> [!INDICATION]
> RFD selon $Ox$ sur la particule : $\delta m\,a_x = 0$ (Q35), seule la viscosité a une composante selon $\vec u_x$.

#### Solution
Relation fondamentale de la dynamique selon $Ox$ sur la particule ($\delta m\,a_x = 0$ d'après Q35) :

$$0 = \eta\frac{d^2v_x}{dy^2}\,dx\,dy\,dz$$

$$\boxed{\frac{d^2v_x}{dy^2} = 0}$$

### Q38
> [!INDICATION]
> Intégrer deux fois ; les conditions aux limites sont l'adhérence au sol ($v_x(0) = 0$) et la vitesse de l'air libre ($v_x(D) = U$).

#### Solution
$v_x(y) = Ay + B$. Conditions aux limites : adhérence à la surface de la dune $v_x(0) = 0$, et vitesse de l'air à la surface libre $v_x(D) = U$ :

$$\boxed{v_x(y) = \frac{U}{D}\,y}$$

(profil linéaire, modèle de Couette plan).

### Q39
> [!INDICATION]
> À quelle hauteur se situe le centre d'un grain de diamètre donné par la figure 11 ?

> [!INDICATION]
> Comparer cette hauteur à l'épaisseur de la couche limite, puis appliquer le profil de Q38.

#### Solution
On estime la vitesse de l'air à hauteur du centre du grain. Avec $d \approx 0{,}30\ \text{mm}$ (figure 11), on prend $y \approx d/2 \approx 0{,}15\ \text{mm}$. Ici $U$ désigne la vitesse du vent libre, soit environ 20 km/h. D'après Q38, pour $D=1\ \text{mm}$,

$$v_x(d/2)=U\frac{d}{2D}\approx 20\times\frac{0{,}15}{1}\ \text{km/h}=3\ \text{km/h}.$$

On retrouve l'ordre de grandeur des **2 km/h** retenus en I.1. Une épaisseur de 1,5 mm, elle aussi de l'ordre du millimètre, donnerait précisément cette valeur.

### Q40
> [!INDICATION]
> Tracer la droite $v_x = Uy/D$ entre $(0,0)$ et $(D,U)$.

> [!INDICATION]
> Comparer la forme (linéaire) à celle de la figure 14 (courbe).

#### Solution
Dans le plan $(y,v_x)$, le profil de Couette est le segment de droite joignant $(0,0)$ à $(D,U)$.

```text
v_x
 ↑
U│                    ●
 │                ╱   ⋮
 │            ╱       ⋮
 │        ╱           ⋮
 │    ╱               ⋮
0└────────────────────┴──→ y
 0                    D
```

Commentaire : le profil réel de la figure 14 est **courbe** (concave), avec un fort gradient près du sol puis une croissance lente. Le modèle de Couette ne reproduit que l'ordre de grandeur de la vitesse à une altitude donnée, pas la forme du profil.

### Q41
> [!INDICATION]
> Refaire le bilan selon $Ox$ avec la viscosité turbulente $\eta(y)$ : la force de viscosité devient $\frac{d}{dy}[\eta(y)v_x'(y)]\,dx\,dy\,dz\,\vec u_x$.

> [!INDICATION]
> La contrainte turbulente vaut $\beta[y\,v_x'(y)]^2$ (loi de l'énoncé) : en déduire l'équation différentielle.

#### Solution
Comme en Q36, on soustrait les contraintes sur les deux faces, cette fois en tenant compte de la variation de $\eta$ avec $y$. En posant $\sigma(y)=\eta(y)v_x'(y)$, on obtient

$$\delta\vec F_{\text{visc}}=[\sigma(y+dy)-\sigma(y)]\,dx\,dz\,\vec u_x\simeq\sigma'(y)\,dx\,dy\,dz\,\vec u_x.$$

La relation fondamentale de la dynamique selon $Ox$ impose $\sigma'(y)=0$ puisque $a_x=0$. Ainsi,

$$\frac{d}{dy}\left[\eta(y)\frac{dv_x}{dy}\right] = 0$$

La loi de viscosité turbulente de l'énoncé (type longueur de mélange) conduit à la contrainte $\eta(y)\frac{dv_x}{dy} = \beta\left[y\frac{dv_x}{dy}\right]^2$, d'où :

$$\boxed{\frac{d}{dy}\left[\left(y\frac{dv_x}{dy}\right)^2\right] = 0}$$

### Q42
> [!INDICATION]
> Quel est le signe de $v_x'(y)$ pour le profil croissant de la figure 14 ? Qu'en déduit-on pour $yv_x'(y)$ ?

> [!INDICATION]
> La condition $v_x(y_0) = V_0$ fixe la constante d'intégration.

#### Solution
D'après Q41, le carré de $yv_x'(y)$ est constant. Pour le profil croissant de la figure 14, on retient la racine positive $yv_x'(y)=A$. Ainsi,

$$\frac{dv_x}{dy} = \frac{A}{y}.$$

On intègre entre les altitudes positives $y_0$ et $y$, avec $v_x(y_0)=V_0$.

$$\boxed{v_x(y) = V_0 + A\ln\frac{y}{y_0}}$$

### Q43
> [!INDICATION]
> Comment varie la pente du profil logarithmique lorsque $y$ augmente ? La formule a-t-elle un sens à la paroi ?

> [!INDICATION]
> Comparer au profil réel de la figure 14.

#### Solution
Le profil passe par $(y_0,V_0)$. Sa pente $A/y$ est positive et décroissante. La courbe est donc **croissante et concave**.

```text
v_x
  ↑
 U│                        ·····●
  │                  ······     ⋮
  │             ·····           ⋮
  │         ····                ⋮
V₀│·······●                     ⋮
  │     · ⋮                     ⋮
  │    ·  ⋮                     ⋮
  │   ·   ⋮                     ⋮
  └───────┴─────────────────────┴──→ y
  0       y₀                    D
```

Comme sur la figure 14, la vitesse augmente rapidement près du sol puis plus lentement jusqu'au bord de la couche limite, où $v_x(D)=U$. L'accord est qualitatif. La loi logarithmique ne s'applique pas jusqu'à la paroi, car elle tend vers $-\infty$ quand $y\to 0^+$ alors que l'adhérence impose $v_x(0)=0$.

> [!METHODE]
> Pour comparer ces deux profils, suivre la pente $dv_x/dy$. Elle est constante pour l'écoulement de Couette et décroît comme $1/y$ dans la zone où le modèle logarithmique s'applique.

## Problème 2 (Chant des dunes) — Partie II : Le chant des dunes

Cette partie explique le chant des dunes : avalanche de sable (angle de talus), chocs successifs d'un grain sur la pente (vitesse limite), fréquence du son émis, puis intensité acoustique. **Rappel de cours** : lois de Coulomb du frottement solide ($R_T \le f R_N$ sans glissement, $R_T = f R_N$ au glissement) ; conservation de l'énergie mécanique pour un système conservatif ; une suite récurrente $u_{n+1} = a u_n + b$ converge vers son point fixe $\frac{b}{1-a}$ si $|a| < 1$.

Pour une onde plane progressive harmonique, $P_{ma} = ZV_{ma}$ avec $Z = \rho c$, intensité $I = \frac{1}{2}\rho c V_{ma}^2$, niveau $L_{dB} = 10\log_{10}(I/I_0)$.

**II.1 — Avalanche de sable.**

### Q44
> [!INDICATION]
> PFD à l'équilibre du bloc sur le plan incliné : projeter sur la normale et la tangente au plan.

#### Solution
Équilibre du bloc sur le plan incliné d'angle $\varphi$ (résultante nulle) : en projetant sur la normale et la tangente au plan,

$$\boxed{R_N = M_b g\cos\varphi}$$

$$\boxed{R_T = M_b g\sin\varphi}$$

### Q45
> [!INDICATION]
> À la limite du glissement (avalanche imminente), la loi de Coulomb sature : $R_T = f R_N$.

#### Solution
À la limite du glissement, $R_T = f R_N$, soit :

$$M_b g\sin\varphi_c = f\,M_b g\cos\varphi_c$$

$$\tan\varphi_c = f = 0{,}72$$

$$\boxed{\varphi_c = \arctan(0{,}72) \approx 35{,}8^{\circ} \approx 36^{\circ}}$$

**Commentaire** : l'angle critique est l'angle de frottement ; il vaut environ 36°, ce qui correspond précisément à la pente observée des faces d'avalanche des dunes (angle de talus des milieux granulaires).

### Q46
> [!INDICATION]
> $E_c(t_A^+) = \varepsilon E_c(t_A^-)$ s'écrit sur les énergies cinétiques $\frac{1}{2}mv^2$.

#### Solution
Par définition du coefficient de restitution effectif : $E_c(t_A^+) = \varepsilon E_c(t_A^-)$, soit :

$$\frac{1}{2}m\,v_{A^+}^2 = \varepsilon\,\frac{1}{2}m\,v_{A^-}^2$$

$$\boxed{v_{A^+} = \sqrt{\varepsilon}\,v_{A^-}}$$

### Q47
> [!INDICATION]
> Entre deux chocs successifs, de combien le grain avance-t-il le long de la pente (figure 17) ?

#### Solution
Les sphères fixes sont tangentes, donc leurs centres sont espacés de $d$ le long de la pente. D'un creux au suivant, le centre du grain mobile retrouve la même position relative par rapport aux deux grains qui le portent (figure 17). Ainsi, $\overrightarrow{AB}$ est parallèle à la pente, de longueur $d$ et dirigé vers le bas. Sa projection verticale donne

$$\boxed{y_A - y_B = d\sin\varphi_c}$$

### Q48
> [!INDICATION]
> Entre $t_A^+$ et $t_B^-$, le système est conservatif : conservation de l'énergie mécanique (le poids travaille).

#### Solution
Entre $t_A^+$ et $t_B^-$, conservation de l'énergie mécanique :

$$\frac{1}{2}m\,v_{B^-}^2 = \frac{1}{2}m\,v_{A^+}^2 + mg\,(y_A-y_B).$$

Avec la dénivelée de Q47, il vient

$$\boxed{v_{B^-}^2 = v_{A^+}^2 + 2gd\sin\varphi_c.}$$

Le coefficient $\varepsilon$ n'intervient que si l'on remonte au choc en A. En utilisant Q46, on obtient

$$v_{B^-}^2 = \varepsilon\,v_{A^-}^2 + 2gd\sin\varphi_c.$$

### Q49
> [!INDICATION]
> Appliquer Q46 et Q48 au choc $n$ : $v_{n+1}^2$ en fonction de $v_n^2$.

#### Solution
En appliquant le résultat de Q48 au choc $n$ (avec $v_n$ vitesse juste avant le choc $n$) :

$$\boxed{v_{n+1}^2 = \varepsilon\,v_n^2 + 2gd\sin\varphi_c}$$

### Q50
> [!INDICATION]
> Repérer le palier de la figure 18. À quelle grandeur appliquer la formule des suites arithmético-géométriques ?

> [!INDICATION]
> Écrire la condition de point fixe de la récurrence de Q49.

#### Solution
Le plateau de la figure 18 suggère une vitesse limite voisine de $0{,}083\ \text{m/s}$ pour la simulation représentée. Pour des chocs dissipatifs, $0\leq\varepsilon<1$. Le point fixe $w$ de la récurrence sur les vitesses au carré vérifie

$$w=\varepsilon w+2gd\sin\varphi_c.$$

En retranchant cette égalité de la relation de Q49, on obtient une suite géométrique.

$$\begin{aligned}
v_{n+1}^2-w &= \varepsilon(v_n^2-w),\\
v_n^2-w &= \varepsilon^n(v_0^2-w)\xrightarrow[n\to\infty]{}0.
\end{aligned}$$

Les vitesses étant positives ou nulles, $v_n$ converge vers $v_\ell=\sqrt{w}$, avec

$$v_\ell^2 = \frac{2gd\sin\varphi_c}{1-\varepsilon}.$$

$$\boxed{v_\ell = \Omega\sqrt{gd}}$$

$$\boxed{\Omega = \sqrt{\frac{2\sin\varphi_c}{1-\varepsilon}}}$$

**II.2 — Le chant des dunes.**

### Q51
> [!INDICATION]
> À quel déplacement du grain correspond un cycle complet de montée et de descente de la couche d'air (figure 19b) ?

> [!INDICATION]
> Utiliser la valeur de $v_\ell$ fournie au début de la partie II.2 pour relier la période au diamètre.

#### Solution
**Remarque sur l'énoncé.** D'après Q45 et Q50, $\Omega\geq\sqrt{2\sin\varphi_c}\approx 1{,}08$ pour $0\leq\varepsilon<1$. La valeur 0,4 donnée en partie II.2 est donc incompatible avec ce modèle de chocs. Pour la suite, on prend $v_\ell\simeq 0{,}4\sqrt{gd}$ comme une nouvelle donnée du sujet.

À la vitesse constante $v_\ell$, le grain avance d'un diamètre le long de la pente entre deux chocs. Il s'écoule donc

$$\boxed{\Delta t=\frac{d}{v_\ell}\simeq 2{,}5\sqrt{\frac{d}{g}}.}$$

Ce déplacement correspond à un cycle complet de montée et de descente de l'air (figure 19b). La fréquence fondamentale du son vaut $f=1/\Delta t=v_\ell/d$, d'où

$$\boxed{f = 0{,}4\sqrt{\frac{g}{d}}}$$

> [!METHODE]
> Fréquence d'un phénomène périodique = inverse de la période ; ici la période est le temps mis pour parcourir un diamètre à la vitesse limite.

### Q52
> [!INDICATION]
> Pour chaque dune, relever le diamètre central $d_0$ sur l'histogramme de la figure 20 et la fréquence de la raie principale sur le sonogramme.

> [!INDICATION]
> Convertir chaque diamètre en mètres avant d'appliquer la relation de Q51. Comparer les deux prévisions aux mesures correspondantes.

#### Solution
La figure 20 donne un diamètre central $d_0$ pour chaque dune. En appliquant à chacun la loi de Q51, $f=0{,}4\sqrt{g/d_0}$, on trouve les fréquences suivantes.

- **Al-Wagan.** Pour $d_0=226\ \mu\text{m}$, on calcule $f=0{,}4\sqrt{9{,}81/(226\times 10^{-6})}\ \text{Hz}\approx 83\ \text{Hz}$. La raie principale se situe vers 80 Hz.
- **Omega1.** Pour $d_0=170\ \mu\text{m}$, on calcule $f=0{,}4\sqrt{9{,}81/(170\times 10^{-6})}\ \text{Hz}\approx 96\ \text{Hz}$. La raie principale se situe entre 95 et 100 Hz.

**Le modèle rend bien compte des deux fréquences principales.** La seconde raie d'Omega1, vers 190 Hz, demande une explication supplémentaire.

### Q53
> [!INDICATION]
> Comparer la forme des grains sur les deux photos et le rapport des fréquences des deux raies d'Omega1. Que peut produire un mouvement périodique qui n'est pas sinusoïdal ?

#### Solution
Les grains d'Al-Wagan sont plutôt arrondis. Ceux d'Omega1 paraissent plus anguleux et irréguliers. Leur passage d'un creux à l'autre peut donc imposer à l'air un mouvement moins sinusoïdal. La raie vers 190 Hz, proche du double de la fréquence principale de 95 Hz, s'interprète alors comme **le deuxième harmonique**. À Al-Wagan, seul le fondamental ressort nettement.

Cette interprétation est qualitative. L'histogramme d'Omega1 montre un seul maximum. Si la raie à 190 Hz était le fondamental d'une seconde population, la loi de Q51 donnerait $d=0{,}16g/f^2\approx 43\ \mu\text{m}$, loin des tailles observées.

### Q54
> [!INDICATION]
> L'épaisseur d'air varie sinusoïdalement d'amplitude $\Delta h_{air}/2 \approx 3d/2$ à la fréquence $f$ : écrire le déplacement $h(t)$ et dériver.

> [!INDICATION]
> Amplitude de vitesse = amplitude de déplacement × pulsation $2\pi f$.

#### Solution
L'épaisseur de la couche d'air varie sinusoïdalement, d'amplitude $\Delta h_{air}/2 \approx 3d/2$, à la fréquence $f$ : le déplacement de l'air est $h(t) = \frac{3d}{2}\sin(2\pi f t)$, donc l'amplitude de sa vitesse vaut :

$$V_{ma} = \frac{3d}{2}\times 2\pi f$$

$$\boxed{V_{ma} = 3\pi f d}$$

Pour Al-Wagan, on utilise la fréquence mesurée $f\approx 80\ \text{Hz}$ et le diamètre central $d_0=226\ \mu\text{m}$ de la figure 20.

$$\boxed{V_{ma} \approx 3\pi\times 80\times 226\times 10^{-6}\ \text{m/s} \approx 0{,}17\ \text{m/s}.}$$

### Q55
> [!INDICATION]
> Pour une OPPH, surpression et vitesse sont en phase : quelle relation avec l'impédance $Z$ ?

#### Solution
Pour une onde plane progressive harmonique, la surpression et la vitesse particulaire sont en phase et liées par l'impédance acoustique $Z$ :

$$\boxed{P_{ma} = Z\,V_{ma}}$$

### Q56
> [!INDICATION]
> Écrire la surpression et la vitesse sous forme sinusoïdale. Quelle est la moyenne sur une période du carré d'un cosinus ?

#### Solution
L'intensité acoustique est la moyenne du produit de la surpression $p$ et de la vitesse $v$ projetée dans le sens de propagation. Les deux sinusoïdes sont en phase et la moyenne de $\cos^2$ sur une période vaut $1/2$.

On a donc

$$I=\langle p\,v\rangle=\frac{1}{2}P_{ma}V_{ma}.$$

Avec $P_{ma}=ZV_{ma}$ et $Z=\rho c$, on obtient

$$I = \frac{1}{2}Z\,V_{ma}^2$$

$$\boxed{I = \frac{1}{2}\rho c\,V_{ma}^2}$$

### Q57
> [!INDICATION]
> $L_{dB} = 10\log_{10}(I/I_0)$ avec $I_0 = 10^{-12}\ \text{W/m}^2$ ; utiliser $I$ de Q56 avec $\rho = 1{,}1\ \text{kg/m}^3$ et $c = 340\ \text{m/s}$.

#### Solution
Avec $\rho = 1{,}1\ \text{kg/m}^3$, $c = 340\ \text{m/s}$ et $V_{ma} \approx 0{,}17\ \text{m/s}$ (Q54), on trouve

$$I \approx \frac{1}{2}\times 1{,}1\times 340\times (0{,}17)^2\ \text{W/m}^2 \approx 5{,}4\ \text{W/m}^2.$$

$$L_{dB} = 10\log_{10}\frac{I}{I_0} \approx 10\log_{10}\frac{5{,}4}{10^{-12}}$$

$$\boxed{L_{dB} \approx 127\ \text{dB}}$$

Le niveau d'intensité sonore estimé au voisinage de la dune dépasse d'environ **17 dB** les 110 dB indiqués à quelques mètres du TGV. Cela correspond à une intensité environ $10^{17/10}\approx 50$ fois plus élevée.

> [!PIEGE]
> Ne pas confondre niveau sonore $L_{dB}$ (en dB, échelle logarithmique) et intensité $I$ (en W/m²) : on passe de l'une à l'autre par $10\log_{10}(I/I_0)$.

### Q58
> [!INDICATION]
> Lire sur le spectre de la figure 21 les fréquences des deux pics.

> [!INDICATION]
> Isoler $d$ dans la loi de Q51. À quelle fréquence doit correspondre le grain le plus dense d'après le tableau du sujet ?

#### Solution
Les deux pics repérés sur la figure 21 sont à $f_1\approx 60\ \text{Hz}$ et $f_2\approx 80\ \text{Hz}$. Le modèle de Q51, $f = 0{,}4\sqrt{g/d}$, s'inverse en

$$d = \frac{0{,}16\,g}{f^2} \approx \frac{1{,}57}{f^2}\ \text{m} \quad (f \text{ en Hz})$$

- À 60 Hz, on trouve le plus grand diamètre, celui du **feldspath** (gros grains du tableau).

$$\boxed{d_1=\frac{0{,}16\,g}{f_1^2}\approx 4{,}36\times 10^{-4}\ \text{m}=436\ \mu\text{m}.}$$

- À 80 Hz, on trouve le plus petit diamètre, celui du **minerai de fer**.

$$\boxed{d_2=\frac{0{,}16\,g}{f_2^2}\approx 2{,}45\times 10^{-4}\ \text{m}=245\ \mu\text{m}.}$$

### Q59
> [!INDICATION]
> Calculer $\kappa = \mu d$ pour chaque type de grain.

> [!INDICATION]
> Comparer les deux produits aux bornes calculées en Q33. Que sélectionne le filtre de Q34 ?

#### Solution
Produit $\kappa = \mu d$ de chaque type de grain :

$$\boxed{\kappa_{\text{feldspath}}\approx 2\,600\times 436\times 10^{-6}\ \text{kg/m}^2\approx 1{,}13\ \text{kg/m}^2.}$$

$$\boxed{\kappa_{\text{fer}}\approx 5\,000\times 245\times 10^{-6}\ \text{kg/m}^2\approx 1{,}23\ \text{kg/m}^2.}$$

**Les deux produits appartiennent à la bande de 1,06 à 1,25 kg/m² obtenue en Q33.** Le diamètre plus petit des grains de minerai de fer compense en grande partie leur masse volumique plus élevée. La présence des deux types de grains est donc cohérente avec le tri sélectif sur $\kappa=\mu d$ décrit en Q34.

## Bilan

**Méthodes à retenir** :

- Statique des fluides et des solides : forces de pression ($PS$, normale à la surface), équilibre d'un solide (résultante et moment résultant nuls), moment en un point de contact pour les problèmes de renversement (Q2–Q3, Q29–Q30).
- Thermique : bilan d'énergie sur un système de capacité thermique $C$ ($dU = C\,dT$), équation différentielle du premier ordre avec pertes, constante de temps $\tau = C/k$, solution $A + B e^{-t/\tau}$ fixée par la condition initiale (Q6–Q10).
- Bilan enthalpique en régime permanent, débit de vaporisation $D_m = (P_{th}-P_f)/\Delta_{vap}h$ (Q16–Q17).
- Saturation liquide-vapeur : à $P$ fixée, $T = T_{sat}(P)$ (Q11–Q13).
- Atmosphère : loi de la statique des fluides $\frac{dP}{dz} + \rho g = 0$, gaz parfait $\rho = \frac{M_aP}{RT}$, intégration avec gradient thermique $T = T_0 - az$ → loi barométrique $P(z) = P_0(1-az/T_0)^{M_ag/(aR)}$ (Q18–Q22).
- Aérodynamique des grains : analyse dimensionnelle ($F_t = C_x \rho\pi R^2 U^2/2$), $C_x = 24/Re$ à petit $Re$ (Stokes), $C_x$ presque constant à très grand $Re$ (Q23–Q27).
- Tri des grains par $\kappa = \mu d \in [\kappa_{min};\kappa_{max}]$, facteur de qualité $Q \approx 6$ (analogie filtre passe-bande) (Q28–Q34).
- Couche limite : accélération particulaire nulle pour un écoulement stationnaire unidirectionnel invariant ; Couette plan $v_x = Uy/D$ ; avec viscosité turbulente, profil logarithmique $v_x = V_0 + A\ln(y/y_0)$ (Q35–Q43).
- Granulaire et acoustique : lois de Coulomb, angle de talus $\tan\varphi_c = f$ (Q44–Q45).
- Chocs : $v_{n+1}^2 = \varepsilon v_n^2 + 2gd\sin\varphi_c$, point fixe $v_\ell = \Omega\sqrt{gd}$ (Q46–Q50) ; fréquence du chant avec la loi fournie en II.2 $f = 0{,}4\sqrt{g/d}$ (Q51–Q53).
- OPPH : $P_{ma} = ZV_{ma}$, $I = \frac{1}{2}\rho cV_{ma}^2$, $L_{dB} = 10\log_{10}(I/I_0)$ (Q54–Q57).

**Pré-requis à revoir** : statique des fluides et moments des forces ; bilans thermique et enthalpique, équations différentielles du premier ordre ; thermodynamique des changements d'état (courbe de vapeur saturante, variance) ; analyse dimensionnelle et nombre de Reynolds, lois de Stokes et de traînée quadratique ; lois de Coulomb et angle de talus ; suites récurrentes et point fixe ; ondes acoustiques planes (impédance, intensité, décibels).

**Questions classiques transposables** : Q3 (surpression d'une soupape), Q8–Q9 (montée en température avec pertes), Q16–Q17 (débit de vaporisation), Q19–Q21 (modèle barométrique), Q23–Q25 (traînée d'une sphère), Q29–Q34 (tri granulaire, facteur de qualité), Q37–Q38 et Q41–Q42 (profils de Couette et logarithmique), Q45 (angle de talus), Q49–Q51 (chocs et fréquence), Q56–Q57 (intensité et niveau sonores).
