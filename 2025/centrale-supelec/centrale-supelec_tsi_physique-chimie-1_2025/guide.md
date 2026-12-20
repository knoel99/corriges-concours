# Centrale-Supélec TSI — Physique-chimie 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e4a6562f3660f9a9b7e92043c3b5120d534c7af8#diff-53d52909bf5cd680cc67700f117bbb2b23c9f1d9780ac697275033f23af13a57) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a633e0726c1e0f1886c144da45a4ac750e93abc6#diff-53d52909bf5cd680cc67700f117bbb2b23c9f1d9780ac697275033f23af13a57) |

## Présentation du sujet

En 4 heures, calculatrice autorisée, on étudie plusieurs systèmes associés au Blue Fire. Un même geste de modélisation revient dans tout le sujet : **choisir le système et préciser ce qui peut franchir sa frontière**. Pour la flamme, il s'agit du travail et de la chaleur ; pour l'oscillateur, des courants aux nœuds ; pour le train, du travail des forces.

- **A – Origines du Blue Fire** (Q1–Q11) — Un bilan de combustion, une température de flamme, un raisonnement de déplacement d'équilibre.
- **B – Avant le départ** (Q12–Q20) — Une évolution par intervalles : charge du condensateur, test du seuil, basculement.
- **C – C'est parti !** (Q21–Q37) — Un raisonnement de symétrie, un bilan thermique, puis une loi du mouvement à intégrer.
- **D – L'arrivée** (Q38–Q48) — Un critère de netteté sur le capteur et un modèle de freinage vérifié par son bilan de puissance.

**Gestion du temps.** Une répartition possible est de consacrer 50 minutes à A, 40 à B, 80 à C, 50 à D et de garder 20 minutes pour les vérifications. Les représentations de Lewis, la loi de Hess, l'association de condensateurs et les calculs d'optique sont des points d'entrée abordables. Les questions longues demandent surtout d'expliciter les hypothèses : un calcul numérique seul ne montre pas, par exemple, pourquoi le train peut franchir une figure.

Les indications ci-dessous peuvent être lues avant les solutions.

## Partie A – Origines du Blue Fire

La première étude utilise une combustion supposée complète. La seconde porte au contraire sur un **équilibre** : connaître la stœchiométrie ne suffit plus pour connaître la conversion.

### I – Gaz naturel

### Q1
> [!INDICATION]
> Compter les électrons de valence. Après avoir placé les liaisons, vérifier le duet de H et l'octet de C, N et O.

#### Solution

Le carbone possède quatre électrons de valence, l'hydrogène un, l'azote cinq et l'oxygène six. Une liaison simple représente un doublet partagé. On obtient :

```text
    H
    |                         ..  ..
H — C — H       :N≡N:         O=C=O
    |                         ..  ..
    H
```

Dans $\mathrm{CH_4}$, chaque hydrogène partage un doublet avec le carbone, qui est ainsi entouré de huit électrons. Dans $\mathrm{N_2}$, la liaison triple laisse un doublet non liant sur **chacun** des deux atomes. Dans $\mathrm{CO_2}$, il reste **deux doublets non liants par oxygène** et aucun sur C. Toutes les charges formelles sont nulles.

### Q2
> [!INDICATION]
> Équilibrer d'abord les éléments qui n'apparaissent que dans un seul produit. Ajuster le dioxygène en dernier.

#### Solution

En partant d'un méthane, on retrouve son unique carbone dans un $\mathrm{CO_2}$ et ses quatre hydrogènes dans deux $\mathrm{H_2O}$. Les produits contiennent donc quatre atomes d'oxygène, fournis par deux molécules de dioxygène.

$$\boxed{\mathrm{CH_4(g)}+2\,\mathrm{O_2(g)}\longrightarrow\mathrm{CO_2(g)}+2\,\mathrm{H_2O(g)}}$$

Le diazote de l'air ne figure pas dans cette équation de réaction : s'il est présent, sa quantité ne change pas.

### Q3
> [!INDICATION]
> Utiliser les enthalpies de formation et les coefficients de l'équation de Q2. Vérifier l'état physique de l'eau dans la table.

#### Solution

La loi de Hess donne la différence entre la somme des enthalpies standard de formation des produits et celle des réactifs. Pour le dioxygène, corps simple dans son état standard de référence, l'enthalpie standard de formation est nulle.

$$\begin{aligned}
\Delta_r H^\circ
&=\Delta_fH^\circ_{\mathrm{CO_2}}+2\Delta_fH^\circ_{\mathrm{H_2O(g)}}-\Delta_fH^\circ_{\mathrm{CH_4}}\\
&=-393{,}5-483{,}6+74{,}6\quad\text{en }\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_r H^\circ=-802{,}5\ \mathrm{kJ\,mol^{-1}}}$$

**Le signe négatif caractérise une réaction exothermique.** À pression constante, pour un avancement d'une mole et des états initial et final à 298 K, le système cède environ 803 kJ de chaleur si seul intervient le travail des forces de pression.

> [!PIEGE]
> La donnée tabulée pour le méthane est déjà négative. La soustraire donne une contribution positive au calcul, ce qui ne rend pas la combustion endothermique.

### Q4
> [!INDICATION]
> La donnée de Q3 est molaire, le résultat demandé volumique. Utiliser l'état initial du gaz pour passer d'un volume à une quantité de matière.

> [!INDICATION]
> Distinguer la chaleur algébrique reçue par le gaz de l'énergie positive annoncée comme « libérée ».

#### Solution

Dans les unités du système international, $p=1{,}013\times10^5\ \mathrm{Pa}$ et $T=273\ \mathrm K$. Pour un mètre cube, la loi des gaz parfaits donne :

$$n=\frac{pV}{RT}\simeq 44{,}6\ \mathrm{mol}.$$

On utilise l'enthalpie de réaction de Q3, sa variation sur 25 K étant négligeable à la précision recherchée. La chaleur évaluée à pression constante et à température de référence est négative pour le système. Son opposé est l'énergie libérée :

$$E_{\mathrm{lib}}=-n\Delta_rH^\circ\simeq 35{,}8\ \mathrm{MJ}.$$

Une puissance de 1 kW pendant 3 600 s représente $3{,}6\ \mathrm{MJ}$. Le pouvoir calorifique par unité de volume est donc :

$$\boxed{\mathrm{PCI}\simeq 9{,}95\ \mathrm{kW\,h\,m^{-3}}}$$

On retrouve une valeur comprise entre 9,2 et 10,2 pour le gaz commercial. L'accord est celui attendu pour un gaz riche en méthane : sa composition n'est toutefois pas exactement celle du corps pur.

> [!METHODE]
> Pour distinguer PCI et pouvoir calorifique supérieur, regarder l'état final de l'eau. Le PCI ne compte pas la chaleur que l'on récupérerait en condensant la vapeur.

### Q5
> [!INDICATION]
> Repartir du nombre de moles par mètre cube, puis utiliser le coefficient du dioxyde de carbone. Comparer des masses dans la même unité.

#### Solution

La réaction produit autant de moles de dioxyde de carbone qu'elle consomme de moles de méthane. Avec $M_{\mathrm{CO_2}}=44{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$, un mètre cube de méthane brûlé émet donc environ $1{,}96\ \mathrm{kg}$ de $\mathrm{CO_2}$. Pour $33{,}9$ milliards de mètres cubes :

$$\begin{aligned}
m_{\mathrm{CO_2}}&=\frac{pV_{\mathrm{an}}}{RT}\,M_{\mathrm{CO_2}}\\
&\simeq 6{,}66\times10^{10}\ \mathrm{kg}\\
&\simeq 66{,}6\ \text{millions de tonnes}.
\end{aligned}$$

Le dioxyde de carbone compte pour sa propre masse en équivalent $\mathrm{CO_2}$. La proportion estimée est **$66{,}6/644\simeq 10{,}3\,\%$**. Cette comparaison suppose que tout le volume est brûlé comme du méthane pur ; elle n'attribue ni les émissions de transport ni les effets des fuites de méthane.

### Q6
> [!INDICATION]
> Écrire sur deux lignes tout le contenu du réacteur avant et après combustion. Un gaz qui ne réagit pas peut absorber une part importante de l'énergie.

> [!INDICATION]
> Pour une flamme à pression constante, relier les mêmes états par un chemin fictif : réaction à la température initiale, puis échauffement du mélange final.

#### Solution

Choisissons une charge contenant une mole de méthane. La combustion stœchiométrique requiert deux moles de dioxygène. Comme il y a quatre fois plus de diazote que de dioxygène dans l'air donné, l'inventaire est :

- **État initial** ($T_i=293\ \mathrm K$) — une mole de $\mathrm{CH_4}$, deux de $\mathrm{O_2}$, huit de $\mathrm{N_2}$.
- **État final** ($T_f$) — une mole de $\mathrm{CO_2}$, deux de $\mathrm{H_2O(g)}$, huit de $\mathrm{N_2}$.

Prenons le modèle de flamme **isobare**, avec pour seul travail celui des forces de pression. Le réacteur est adiabatique : son enthalpie finale est égale à son enthalpie initiale. Sur le chemin fictif, la réaction à $T_i$ fait baisser l'enthalpie ; l'échauffement de tous les produits la fait remonter. Pour une mole de méthane convertie, en assimilant $\Delta_r H^\circ(T_i)$ à sa valeur à 298 K :

$$\begin{aligned}
C_{p,P}&=(45{,}4+2\times37{,}6+8\times30{,}1)\ \mathrm{J\,K^{-1}}\\
&=361{,}4\ \mathrm{J\,K^{-1}}.
\end{aligned}$$

$$0=(1\ \mathrm{mol})\Delta_rH^\circ+C_{p,P}(T_f-T_i).$$

$$\boxed{T_f\simeq \left(293+\frac{802\,500}{361{,}4}\right)\ \mathrm K\simeq 2{,}51\times10^3\ \mathrm K}$$

La température estimée est d'environ **$2\,240\,^\circ\mathrm C$**. Le diazote absorbe à lui seul plus de la moitié de l'énergie sensible. Les pertes et les dissociations à haute température ne sont pas modélisées.

> [!PIEGE]
> « Fermé » signifie que le réacteur n'échange pas de matière. L'adiabaticité exclut les échanges de chaleur. La pression reste à préciser. On la suppose ici constante, comme pour une flamme à l'air libre.

### II – Le Power to Gas

### Q7
> [!INDICATION]
> Appliquer séparément deux sommes stœchiométriques. Les valeurs de référence d'un corps simple ne suivent pas la même règle pour l'enthalpie de formation et l'entropie molaire.

#### Solution

Pour la réaction $\mathrm{CO_2}+4\,\mathrm{H_2}\rightleftharpoons\mathrm{CH_4}+2\,\mathrm{H_2O(g)}$, les coefficients des réactifs sont négatifs dans les sommes de réaction. À 298 K :

$$\begin{aligned}
\Delta_rH^\circ&=[-74{,}6+2(-241{,}8)]-[-393{,}5+4(0)]\\
&=\boxed{-164{,}7\ \mathrm{kJ\,mol^{-1}}}.
\end{aligned}$$

Pour l'entropie, on utilise les entropies **molaires** standard, y compris celle du dihydrogène :

$$\begin{aligned}
\Delta_rS^\circ&=[186{,}3+2(188{,}8)]-[213{,}8+4(130{,}7)]\\
&=\boxed{-172{,}7\ \mathrm{J\,K^{-1}\,mol^{-1}}}.
\end{aligned}$$

Le signe de l'entropie standard de réaction est cohérent avec le passage de cinq moles de gaz à trois pour une mole d'avancement.

### Q8
> [!INDICATION]
> Relier la constante d'équilibre à l'enthalpie libre standard. Convertir la température et choisir une unité commune pour les deux termes énergétiques.

#### Solution

À $400\,^\circ\mathrm C$, on travaille à $673\ \mathrm K$. Avec l'approximation de l'énoncé :

$$\begin{aligned}
\Delta_rG^\circ(T)&=\Delta_rH^\circ-T\Delta_rS^\circ\\
&=-164\,700-673(-172{,}7)\quad\text{en }\mathrm{J\,mol^{-1}}\\
&\simeq -4{,}85\times10^4\ \mathrm{J\,mol^{-1}}.
\end{aligned}$$

La relation $\Delta_rG^\circ=-RT\ln K^\circ$ donne un logarithme positif, voisin de 8,66, donc :

$$\boxed{K^\circ(673\ \mathrm K)\simeq 5{,}8\times10^3}$$

Cette grande valeur favorise les produits au sens thermodynamique : pour un mélange de quotient égal à 1, l'évolution a lieu dans le sens direct. **Elle n'est pas une valeur du rendement**, qui dépend aussi de la composition et de la pression, et ne donne aucune information sur la durée de réaction.

### Q9
> [!INDICATION]
> Étudier le signe de la dérivée dans la loi de van't Hoff. Se demander ensuite pourquoi l'industriel ne choisit pas simplement la température la plus basse possible.

#### Solution

Le dénominateur $RT^2$ est strictement positif. D'après Q7, le numérateur $\Delta_rH^\circ$ est négatif, donc :

$$\frac{d\ln K^\circ}{dT}<0.$$

La constante décroît avec la température. Partons d'un mélange à l'équilibre et chauffons-le à pression constante. Tant que la composition n'a pas varié, les pressions partielles et donc $Q_r$ restent inchangés. Le quotient dépasse alors la nouvelle valeur de $K^\circ$, ce qui entraîne une évolution dans le sens inverse.

À pression et alimentation fixées, **chauffer défavorise la conversion à l'équilibre** pour cette réaction exothermique. En revanche, abaisser fortement la température rendrait la production trop lente. Le choix de la plage de température est un compromis entre obtenir suffisamment de méthane à l'équilibre et l'obtenir **assez vite**.

### Q10
> [!INDICATION]
> Écrire le quotient avec les activités avant d'introduire les quantités de matière. Pour un gaz parfait en mélange, utiliser sa pression partielle et non la pression totale seule.

#### Solution

L'activité du constituant $j$ est $a_j=p_j/p^\circ$, où $p_j=y_j p$ et $y_j=n_j/n_{\mathrm{tot}}$. Ici $n_{\mathrm{tot}}$ désigne la quantité de matière totale de gaz. On a donc :

$$Q_r=\frac{a_{\mathrm{CH_4}}a_{\mathrm{H_2O}}^2}{a_{\mathrm{CO_2}}a_{\mathrm{H_2}}^4}.$$

La puissance globale de $p/p^\circ$ est $1+2-1-4=-2$. Pour les fractions molaires, le numérateur comporte trois facteurs $1/n_{\mathrm{tot}}$ et le dénominateur cinq. Il reste ainsi :

$$\boxed{Q_r=\frac{n_{\mathrm{CH_4}}n_{\mathrm{H_2O}}^2\,n_{\mathrm{tot}}^2}{n_{\mathrm{CO_2}}n_{\mathrm{H_2}}^4}\left(\frac{p^\circ}{p}\right)^2}$$

> [!METHODE]
> Le quotient est sans dimension. Si l'expression écrite avec les quantités de matière a encore une unité en moles, vérifier la puissance de la quantité totale.

### Q11
> [!INDICATION]
> Imaginer la compression d'un mélange initialement à l'équilibre. Comparer le nouveau quotient à la constante avant que les quantités de gaz aient changé.

#### Solution

À température fixée, la constante $K^\circ$ ne change pas. Juste après la compression, les quantités de matière n'ont pas encore évolué, mais le facteur $(p^\circ/p)^2$ a diminué. On passe donc de $Q_r=K^\circ$ à $Q_r<K^\circ$. Pour revenir à l'équilibre, la transformation se poursuit vers la droite.

**L'augmentation de pression par compression favorise la méthanation.** C'est le sens qui réduit la quantité totale de gaz. Les pressions de 20 à 30 bars répondent à cet intérêt thermodynamique ; en pratique une compression a également un coût.

## Partie B – Avant le départ

Le même ALI joue le rôle d'un comparateur à deux seuils tandis que le dipôle $RC$ fixe l'échelle de temps. La sortie change presque instantanément dans le modèle ; **la tension du condensateur, elle, ne saute pas**.

### Q12
> [!INDICATION]
> Distinguer les propriétés des bornes d'entrée, celles de la sortie, et la relation entre la tension différentielle et la sortie.

#### Solution

L'impédance d'entrée est infinie : $i_+=i_-=0$. L'impédance de sortie est nulle dans le modèle idéal. Le gain différentiel en boucle ouverte est pris infini, mais l'alimentation borne la sortie aux tensions de saturation. La caractéristique s'écrit, en posant $\varepsilon=V_+-V_-$ :

$$V_s\ \begin{cases}
=-V_{\mathrm{sat}} & \text{si }\varepsilon<0,\\
\in[-V_{\mathrm{sat}},+V_{\mathrm{sat}}] & \text{si }\varepsilon=0,\\
=+V_{\mathrm{sat}} & \text{si }\varepsilon>0.
\end{cases}$$

```text
 Vs
 +Vsat            ┌──────────
                  │
    0    ─────────┼───────────→ ε
                  │
 −Vsat   ─────────┘
                  0
```

> [!PIEGE]
> L'égalité des tensions d'entrée en régime linéaire idéal n'est pas une loi à appliquer en saturation. Ici, le **signe** de leur différence sélectionne le palier de sortie.

### Q13
> [!INDICATION]
> Suivre le courant de la sortie à la résistance puis au condensateur. Que peut-il entrer dans la borne inverseuse ?

#### Solution

Après la fermeture de K, le potentiel de l'entrée inverseuse est celui de l'armature active, soit $V_-=u_c$. Le courant dirigé de la sortie vers cette armature vaut $(V_s-u_c)/R$. Comme il n'entre pas dans l'ALI, sa valeur est aussi $C\dot u_c$. On obtient :

$$\boxed{RC\dot u_c+u_c=V_s}$$

La continuité de la tension aux bornes du condensateur impose $u_c(0^+)=0$. Tant que la sortie reste au palier initial, on résout donc une équation du premier ordre à second membre constant $+V_{\mathrm{sat}}$. Le même modèle s'appliquera après chaque basculement, en changeant ce second membre.

### Q14
> [!INDICATION]
> Une branche fixe le seuil par division de tension ; l'autre fait évoluer la tension comparée à ce seuil.

> [!INDICATION]
> Résoudre la charge avec sa véritable condition initiale. Chercher quand le comparateur ne peut plus rester sur le premier palier.

#### Solution

Le nœud non-inverseur est le point milieu du diviseur : $R_1$ le relie à la sortie et $R_2$ à la masse. Comme le diviseur n'est pas chargé par l'entrée, $V_+=\beta V_s$, où $\beta=R_2/(R_1+R_2)$ est compris entre 0 et 1.

Notons $\tau_e=RC$. La tension qui partirait de zéro et tendrait vers le palier positif est :

$$u_c(t)=V_{\mathrm{sat}}(1-e^{-t/\tau_e}).$$

Elle atteint le seuil $\beta V_{\mathrm{sat}}$ **avant** d'avoir atteint sa valeur asymptotique. Au-delà de ce seuil, $V_+-u_c$ deviendrait négatif. La sortie bascule donc vers le bas à l'instant :

$$\boxed{t_1=-RC\ln(1-\beta)=RC\ln\!\left(1+\frac{R_2}{R_1}\right)}$$

Lorsque la sortie devient négative, le seuil devient lui aussi négatif : ce changement entretient le nouvel état.

### Q15
> [!INDICATION]
> Juste après la commutation, préciser séparément la valeur initiale du condensateur, sa nouvelle valeur cible et le seuil à atteindre.

#### Solution

Au début du deuxième intervalle, $u_c$ vaut encore $+\beta V_{\mathrm{sat}}$. La nouvelle valeur cible, si la sortie restait fixe, serait $-V_{\mathrm{sat}}$, tandis que le seuil réellement rencontré est $-\beta V_{\mathrm{sat}}$. La solution de Q13 est donc :

$$u_c(t)=-V_{\mathrm{sat}}+(1+\beta)V_{\mathrm{sat}}e^{-(t-t_1)/\tau_e}.$$

En posant $u_c(t_2)=-\beta V_{\mathrm{sat}}$, on obtient :

$$\begin{aligned}
t_2-t_1&=RC\ln\frac{1+\beta}{1-\beta}\\
&=RC\ln\!\left(1+\frac{2R_2}{R_1}\right).
\end{aligned}$$

Au franchissement vers le bas, $V_+-u_c$ tend à devenir positif : **la sortie revient à $+V_{\mathrm{sat}}$ à $t_2=t_1+RC\ln(1+2R_2/R_1)$.**

> [!METHODE]
> Sur un palier, écrire directement « cible + (valeur initiale − cible) × exponentielle ». Le seuil est la condition de fin de cette solution, pas sa valeur cible.

### Q16
> [!INDICATION]
> Tracer d'abord les deux signaux qui commutent simultanément. Placer ensuite les valeurs continues du troisième aux quatre instants demandés.

#### Solution

Utilisons une ordonnée commune normalisée par $V_{\mathrm{sat}}$. Les éléments de construction sont :

$$\begin{array}{c|c|c|c}
t & V_s/V_{\mathrm{sat}} & V_+/V_{\mathrm{sat}} & u_c/V_{\mathrm{sat}} \\
\hline
0\le t<t_1 & +1 & +\beta & 0\nearrow +\beta \\
t_1\le t<t_2 & -1 & -\beta & +\beta\searrow -\beta \\
t_2\le t<t_3 & +1 & +\beta & -\beta\nearrow +\beta
\end{array}$$

La courbe de $u_c$ est concave vers le bas pendant les deux phases de croissance et vers le haut pendant la décroissance.

En doubles traits pour la sortie, traits simples pour le seuil et pointillés pour la charge :

```text
         0             t1                    t2                    t3
 +1      ══════════════╗                     ╔═════════════════════╗
 +β      ──────────····●                     ┌──────────────·······●
               ····    │·                    │         ·····       │
             ··        │ ·                   │      ···            │
  0      ●···          │  ··                 │   ···               │
                       │    ···              │  ·                  │
                       │       ·····         │ ·                   │
 −β                    └────────────·········●                     └
 −1                    ╚═════════════════════╝                     ╚
```

Les deux derniers intervalles ont la même durée. En $t_3$ la sortie et le seuil sautent vers le bas ; la tension du condensateur a la même valeur positive qu'en $t_1$. **L'état complet se répète de $t_1^+$ à $t_3^+$.**

### Q17
> [!INDICATION]
> Pour repérer une période, choisir deux commutations de même sens. Ne pas doubler la durée de la toute première charge.

#### Solution

Une fois le régime établi, le condensateur parcourt deux fois l'intervalle entre les seuils, dans deux sens opposés. La période se calcule donc avec la durée de Q15 :

$$T=2RC\ln\!\left(1+\frac{2R_2}{R_1}\right).$$

Avec $RC=0{,}2350\ \mathrm s$ et $1+2R_2/R_1=7{,}600$, cela donne $T\simeq 0{,}95323\ \mathrm s$. En prenant l'inverse puis en arrondissant à quatre chiffres significatifs :

$$\boxed{f=1{,}049\ \mathrm{Hz}}$$

### Q18
> [!INDICATION]
> Choisir l'association qui rend la capacité équivalente plus petite que chacune des capacités disponibles.

#### Solution

Deux condensateurs **en série** portent la même charge en valeur absolue et leurs tensions s'ajoutent. Pour une même charge, doubler la tension revient à diviser la capacité par deux :

$$\frac{1}{C_{\mathrm{eq}}}=\frac{1}{C_1}+\frac{1}{C_2}.$$

Avec deux composants de $1{,}000\ \mu\mathrm{F}$, on trouve **$C_{\mathrm{eq}}=0{,}5000\ \mu\mathrm{F}=500{,}0\ \mathrm{nF}$**. Un montage parallèle aurait au contraire doublé la capacité.

### Q19
> [!INDICATION]
> Les quinze fréquences ne proviennent pas toutes du même circuit physique. Distinguer dispersion individuelle et incertitude sur la moyenne.

> [!INDICATION]
> Comparer l'écart entre théorie et moyenne avec l'incertitude de la grandeur expérimentale effectivement comparée.

#### Solution

Chaque montage utilise des composants de valeurs nominales identiques mais de valeurs réelles différentes dans leurs tolérances. Leurs conditions de température, les caractéristiques des ALI et la mesure de fréquence peuvent aussi différer. L'écart-type de $0{,}025\ \mathrm{Hz}$ décrit la **dispersion entre réalisations**.

Sous l'hypothèse de réalisations indépendantes, l'estimateur étudié est la moyenne des quinze fréquences. Son incertitude-type expérimentale vaut :

$$\boxed{u(\bar f)=\frac{0{,}025}{\sqrt{15}}\ \mathrm{Hz}\simeq 6{,}5\times10^{-3}\ \mathrm{Hz}}$$

Faute d'incertitude assignée à la valeur calculée, on la traite comme référence. Avec $f_{\mathrm{th}}\simeq1{,}04907\ \mathrm{Hz}$ avant arrondi :

$$Z=\frac{|1{,}053-1{,}04907|}{0{,}025/\sqrt{15}}\simeq 0{,}61.$$

Avec $1{,}049\ \mathrm{Hz}$, on trouve $0{,}62$. Dans les deux cas, **le modèle est compatible avec la moyenne expérimentale** au critère usuel $Z\lesssim 2$. Cela ne signifie pas que chaque montage doit avoir la fréquence nominale à $0{,}0065\ \mathrm{Hz}$ près.

### Q20
> [!INDICATION]
> Vérifier deux conditions différentes : la forme temporelle de la tension, puis la puissance électrique que peut réellement débiter la sortie.

#### Solution

Sur le plan du signal, la succession des alternances positives et négatives peut commander un clignotement. Pour fournir 25 W à une charge sous 14 V, le courant nécessaire en phase allumée serait cependant :

$$I_{\mathrm{requis}}=\frac{P}{V_{\mathrm{sat}}}\simeq 1{,}8\ \mathrm A.$$

Ce courant excède de très loin les $25\ \mathrm{mA}$ admissibles. Même sans tenir compte des courants déjà consommés par le montage, la borne supérieure $V_{\mathrm{sat}}I_{s,\max}$ ne vaut que $0{,}35\ \mathrm W$.

**Non pour l'alimentation directe.** On peut conserver l'oscillateur comme commande et ajouter un interrupteur électronique de puissance, une alimentation adaptée et une régulation ou limitation du courant de la LED. On évite ainsi également de lui appliquer le palier négatif directement.

## Partie C – C'est parti !

La propulsion est abordée par le champ des spires puis par un profil d'énergie : il n'est pas nécessaire de calculer le champ hors de l'axe pour comprendre le contrôle du moteur. Le refroidissement du stator et le mouvement du train relèvent ensuite de deux bilans distincts.

### I – Le moteur linéaire synchrone

### Q21
> [!INDICATION]
> Associer à la divergence un flux sur une surface fermée, et au rotationnel une circulation sur un contour fermé.

#### Solution

La loi de **Maxwell-Thomson** traduit l'absence de sources ou de puits de champ magnétique. Ses formes locale et intégrale sont :

$$\operatorname{div}\vec B=0.$$

$$\oiint_{\Sigma}\vec B\cdot d\vec S=0.$$

Ici, $\Sigma$ est fermée et sa normale est sortante. La loi de **Maxwell-Ampère** relie le champ aux courants. En régime stationnaire, il n'y a pas de terme de courant de déplacement :

$$\overrightarrow{\mathrm{rot}}\,\vec B=\mu_0\vec j.$$

Par intégration, pour un contour fermé $\mathcal C$ et une surface $S$ qui s'appuie sur lui :

$$\boxed{\oint_{\mathcal C}\vec B\cdot d\vec\ell=\mu_0\iint_S\vec j\cdot d\vec S=\mu_0 I_{\text{enlacé}}}$$

Le courant est algébrique. Les doigts de la main droite suivent $\mathcal C$ quand le pouce pointe dans le sens de la normale choisie pour $S$.

### Q22
> [!INDICATION]
> Chercher une transformation qui laisse invariants à la fois les courants et le point d'observation. Tester l'effet de cette transformation sur une éventuelle composante transversale du champ.

#### Solution

Les spires sont circulaires et coaxiales. Effectuer une rotation d'angle quelconque autour de $(O_s y)$ ne modifie pas la distribution de courant. Si $M$ est sur l'axe, il est lui aussi inchangé : son champ après rotation doit être exactement son champ avant rotation.

Une composante perpendiculaire à l'axe serait renversée par une rotation d'un demi-tour. Elle ne peut donc être présente. Il reste :

$$\boxed{\vec B(M)=B_y(M)\vec e_y}$$

La symétrie donne une **direction** mais ne fixe ni le signe de $B_y$ ni sa norme, et n'implique pas que le champ soit uniforme le long de l'axe.

> [!METHODE]
> Même conclusion avec les plans du cours : tout plan contenant l'axe est un plan d'antisymétrie des courants. En un point d'un tel plan, le champ magnétique lui appartient. Sur l'axe, il appartient à tous ces plans à la fois, donc à leur intersection.

### Q23
> [!INDICATION]
> Orienter d'abord le champ au centre d'une spire à partir du sens du courant, puis prolonger les flèches sur les lignes.

> [!INDICATION]
> Pour interpréter l'espacement des lignes, construire un tube mince limité latéralement par des lignes de champ. Par quelles faces son flux peut-il passer ?

#### Solution

Le champ est tangent en chaque point à la ligne représentée. Pour une spire, on fait tourner les doigts de la main droite dans le sens du courant : le pouce donne le sens du champ sur l'axe au centre. On additionne les contributions des deux spires.

Sur les figures 6 et 7, $+y$ est dirigé vers la droite et $+z$ vers le haut. Pour $i>0$, les deux courants du haut sont sortants ($\odot$) et ceux du bas entrants ($\otimes$). Les deux spires créent donc sur l'axe un champ de même sens, **vers la droite**. Les lignes qui traversent la paire reviennent par l'extérieur.

```text
 z ↑             ╭────────←────────╮
   │           ╭─╯                 ╰─╮
   │           ↓     ⊙         ⊙     ↑
   │           ╰──────────→──────────╯
   │    ──────→───────────→───────────→──────  axe
   │           ╭──────────→──────────╮
   │           ↑     ⊗         ⊗     ↓
   │           ╰─╮                 ╭─╯
   │             ╰────────←────────╯
   └─────────────────────────────────────────→ y
```

Sur les parois latérales d'un tube de champ, $\vec B$ est tangent : le flux latéral est nul. Les flux en valeur absolue à l'entrée et à la sortie sont donc égaux par Maxwell-Thomson. Si le tube est mince et la section droite, ce flux vaut approximativement $B S_\perp$. **Un resserrement du tube correspond à un champ plus fort, un évasement à un champ plus faible.**

### Q24
> [!INDICATION]
> Il n'est pas nécessaire de mesurer la longueur de la courbe. Orienter une surface dont elle est le bord et compter les courants qui la traversent avec leur signe.

#### Solution

Sur la figure 7, la flèche à droite du contour pointillé est dirigée vers le haut. Le parcours est donc antihoraire. Par la règle de la main droite, la normale à la surface plane délimitée par $\mathcal C$ sort de la feuille, suivant $+\vec e_x$.

Le fil du haut à gauche est **hors du contour**. À l'intérieur, on compte une traversée positive en haut à droite et deux négatives en bas. Le courant enlacé est donc

$$I_{\text{enlacé}}=i-2i=-i.$$

Avec $i=1{,}0\times10^3\ \mathrm A$, le théorème d'Ampère de Q21 donne

$$\boxed{\oint_{\mathcal C}\vec B\cdot d\vec\ell=-\mu_0 i=-1{,}26\times10^{-3}\ \mathrm{T\,m}}$$

> [!PIEGE]
> Ne pas multiplier automatiquement par deux parce que le dispositif contient deux spires. On compte les intersections orientées avec la surface bordée par le contour, pas les spires visibles sur la page.

### Q25
> [!INDICATION]
> Comparer les pôles qui se font face quand l'aimant est aligné avec la paire centrale, puis avec la paire de droite. Un alignement stable est-il un sommet ou un creux d'énergie ?

#### Solution

Gardons au mobile l'orientation dessinée : nord en haut et sud en bas. Les lettres de la figure permettent la comparaison suivante :

- **Paire centrale** ($x=0$) — En haut, N fait face à N. En bas, S fait face à S. Il y a répulsion.
- **Paires latérales** — En haut, N fait face à S. En bas, S fait face à N. Il y a attraction.

Dans l'alignement central symétrique, un petit déplacement longitudinal vers une paire attractive fait baisser l'énergie. On doit donc choisir **un sommet de $E_p$ à l'origine, avec un puits de chaque côté aux alignements attractifs**. L'origine additive de l'énergie n'a aucune importance ; ce sont bien les *positions* des extrema qui sélectionnent le profil.

**C'est le profil B de la figure 8.** À l'origine, le profil A présente un minimum et le profil C a une pente non nulle.

### Q26
> [!INDICATION]
> Une force se lit-elle sur l'ordonnée du profil d'énergie ou sur sa pente ? Traduire « vers la droite » avec le signe de cette pente.

#### Solution

La composante longitudinale de la force est $F_x=-dE_p/dx$. Pour qu'elle soit positive, l'énergie doit diminuer quand $x$ augmente. Pour qu'elle soit maximale, la tangente doit descendre **le plus fortement possible**.

On place donc l'aimant entre la paire centrale répulsive et la paire de droite attractive, **à l'endroit le plus pentu du flanc descendant**. Aux alignements eux-mêmes, la tangente est horizontale, et la force longitudinale est nulle. Sur le profil B de la figure 8, la pente est la plus négative à peu près à mi-distance des deux alignements.

### Q27
> [!INDICATION]
> Imaginer que le profil de Q25 reste fixe : que devient la poussée quand l'aimant atteint le fond du puits ? Chercher ce qu'il faut déplacer, et quelle information manque à une simple horloge de commutation.

#### Solution

Le signe du courant d'une spire détermine sa polarité, et son intensité détermine la force de son action. En alimentant successivement les groupes de spires avec des courants décalés en phase, on déplace la succession des configurations attractives et répulsives. Le train peut alors être **tiré vers un minimum qui avance**. Avec un profil fixe, la force longitudinale s'annulerait au minimum puis s'inverserait dès que le train le dépasserait.

Le contrôleur ajuste la phase des courants pour que l'aimant reste sur la pente descendante identifiée en Q26. Lors de l'accélération, la commutation doit devenir plus rapide. Un programme uniquement fonction du temps supposerait que le train passe exactement aux positions prévues. Avec une charge ou des pertes différentes, un déphasage pourrait réduire la poussée, voire l'inverser.

**Rétroaction possible :** détecter le passage des aimants par des capteurs de position le long de la voie, en déduire au besoin la vitesse, puis recaler la phase des courants du stator. L'information décisive est la position relative de l'aimant et du profil.

### Q28
> [!INDICATION]
> Calculer d'abord la puissance évacuée par une face. Entre des faces à la même température donnant sur le même air, ce sont les puissances qui s'ajoutent.

#### Solution

Avec une plaque isotherme, chaque face exposée $j$ évacue une puissance $\Phi_j=hS_j(T_{\mathrm{plaque}}-T_{\mathrm{air}})$. Il y a le même écart de température aux bornes de ces voies thermiques : elles fonctionnent **en parallèle**. Ainsi, la puissance totale a la forme $\Phi=(T_{\mathrm{plaque}}-T_{\mathrm{air}})/R_{\mathrm{th}}$, avec :

$$R_{\mathrm{th}}=\frac{1}{h\sum_j S_j}.$$

Pour une plaque verticale de longueur $a$, de hauteur $b$ et d'épaisseur $e$, la tranche d'appui $ae$ n'échange pas avec l'air.

Il reste les deux faces $ab$, les deux extrémités $be$ et la tranche supérieure $ae$ :

$$S_{\mathrm{air}}=2ab+2be+ae.$$

On a $ab=0{,}20\ \mathrm{m^2}$, $ae=0{,}005\ \mathrm{m^2}$ et $be=0{,}001\ \mathrm{m^2}$. Négliger les trois tranches exposées change la surface de moins de 2 % avec cette assise. Pour la suite :

$$\boxed{R_{\mathrm{th}}\simeq\frac{1}{2hab}\simeq 8{,}3\times10^{-2}\ \mathrm{K\,W^{-1}}}$$

> [!METHODE]
> Si l'assise d'un parallélépipède est représentée autrement, utiliser la surface totale $2(ab+ae+be)$ moins celle de l'appui. Ici la simplification vient du fait que les **deux grandes faces** de la plaque verticale donnent sur l'air.

### Q29
> [!INDICATION]
> Isoler la plaque, non l'air. Relier sa perte d'énergie par unité de temps à la puissance sortante de Q28.

#### Solution

La masse de la plaque est $m_a=\rho_a abe$, soit $7{,}8\ \mathrm{kg}$. Sa capacité thermique totale vaut $C_{\mathrm{th}}=m_a c_{m,a}$, soit $3\,510\ \mathrm{J\,K^{-1}}$. Le bilan, après le lancer et en l'absence de chauffage, est :

$$C_{\mathrm{th}}\frac{dT_{\mathrm{plaque}}}{dt}=-\frac{T_{\mathrm{plaque}}-T_{\mathrm{air}}}{R_{\mathrm{th}}}.$$

Le signe est cohérent : pour une plaque plus chaude que l'air, la dérivée de sa température est négative. Sous forme canonique :

$$\boxed{\frac{dT_{\mathrm{plaque}}}{dt}=-\frac{T_{\mathrm{plaque}}-T_{\mathrm{air}}}{\tau_{\mathrm{th}}}}$$

$$\begin{aligned}
\tau_{\mathrm{th}}&=R_{\mathrm{th}}C_{\mathrm{th}}\\
&\simeq \frac{\rho_a c_{m,a}e}{2h}\\
&\simeq \boxed{2{,}93\times10^2\ \mathrm s}.
\end{aligned}$$

L'aire $ab$ disparaît : à épaisseur donnée, agrandir les grandes faces augmente dans la même proportion la capacité thermique et la surface d'échange.

### Q30
> [!INDICATION]
> Prendre l'écart à la température de l'air comme inconnue. Contrôler la valeur initiale et la limite à temps long.

#### Solution

Posons $Y=T_{\mathrm{plaque}}-T_{\mathrm{air}}$. Si $T_{\mathrm{air}}$ est constant, Q29 devient $\dot Y=-Y/\tau_{\mathrm{th}}$. La solution est une exponentielle décroissante multipliée par l'écart initial :

$$\boxed{T_{\mathrm{plaque}}(t)=T_{\mathrm{air}}+(T_0-T_{\mathrm{air}})e^{-t/\tau_{\mathrm{th}}}}$$

```text
 T
 T0    ●
        ╲
         ╲
          ╲__
             ╲____
                  ─────────
 Tair  ···························
       0                          → t
```

Pour une plaque initialement chaude, la courbe est décroissante et convexe. À une constante de temps, il reste $1/e$, soit environ 37 %, de **l'écart initial à l'air**. L'asymptote est $T_{\mathrm{air}}$, pas le zéro de l'échelle des températures.

### Q31
> [!INDICATION]
> Séparer les deux phases : refroidissement entre départs, puis dépôt rapide d'énergie dans la plaque au départ suivant.

> [!INDICATION]
> Le second lancer ne peut combler que l'écart entre la température juste avant le lancer et la température limite.

#### Solution

On assimile le lancer à un apport bref devant la durée de refroidissement. L'intervalle entre départs est $\Delta t=150\ \mathrm s$, inférieur à la constante de temps : la plaque n'aura pas retrouvé la température de l'air.

$$\begin{aligned}
T_-&=T_{\mathrm{air}}+(T_0-T_{\mathrm{air}})e^{-\Delta t/\tau_{\mathrm{th}}}\\
&\simeq (20+30e^{-150/292{,}5})\,^\circ\mathrm C\\
&\simeq \boxed{38\,^\circ\mathrm C}.
\end{aligned}$$

Au second lancer, la marge d'échauffement est donc d'environ 12 K et non 30 K. L'énergie maximale cédée à la plaque, si l'on néglige son refroidissement pendant cet apport, est :

$$\begin{aligned}
E_{\max}&=C_{\mathrm{th}}(T_0-T_-)\\
&=\rho_a abe\,c_{m,a}(T_0-T_{\mathrm{air}})(1-e^{-\Delta t/\tau_{\mathrm{th}}})\\
&\simeq \boxed{4{,}2\times10^4\ \mathrm J}.
\end{aligned}$$

Cette valeur, environ 42 kJ, est aussi la chaleur que la plaque a pu évacuer entre les deux lancers.

### II – Quelques mouvements

### Q32
> [!INDICATION]
> Utiliser deux modèles successifs : un bilan de vitesse pendant le lancement, puis un bilan énergétique pendant la montée.

> [!INDICATION]
> Construire un critère de franchissement qui ne nécessite pas de connaître la forme détaillée du rail.

#### Solution

Le train part du repos dans la zone rectiligne. Par définition de l'accélération moyenne longitudinale, sa vitesse de sortie est $v_L=a t_a$, même si l'accélération n'a pas été exactement constante. On trouve :

$$v_L=1{,}15\,g\,t_a\simeq 28{,}2\ \mathrm{m\,s^{-1}}.$$

Assimilons le train à son centre de masse, négligeons les frottements, les énergies de rotation des roues et tout apport moteur sur la montée. Le poids est conservatif et l'action normale du rail est perpendiculaire à la vitesse, donc sans travail. En prenant l'origine des altitudes au lancement :

$$\frac12 mv_L^2=\frac12 mv_{\mathrm{sommet}}^2+mgh.$$

L'énergie cinétique doit rester positive pour franchir le sommet. La hauteur qui épuiserait entièrement la réserve initiale est :

$$\boxed{h_{\max}=\frac{(at_a)^2}{2g}\simeq 40{,}5\ \mathrm m}$$

Elle dépasse les 37 m demandés. Le modèle prévoit encore $v_{\mathrm{sommet}}\simeq 8{,}3\ \mathrm{m\,s^{-1}}$. **Le passage est énergétiquement possible** ; le terme « a priori » importe, car des pertes suffisant à consommer la marge de hauteur invalideraient cette conclusion.

### Q33
> [!INDICATION]
> Construire d'abord le vecteur radial vers l'extérieur et le vecteur tangent dans le sens de $\theta$ croissant. Même à rayon constant, ces vecteurs dépendent du temps.

#### Solution

Comme sur la figure 11, la vitesse initiale est dirigée vers la gauche. L'angle $\theta$ se mesure à partir de la verticale descendante dans le sens horaire. Au point $M$ du premier quart de tour, le vecteur radial pointe vers le bas et la gauche, la tangente orientée vers le haut et la gauche.

```text
                      π
                  .───●───.
                .'         '.
               /             \
       π/2    ●       O       ●    3π/2
               \    ╱ ┊      /
          eθ ↖  M ╱ θ ┊     /
              ↙   '───●───'
            er     ← v0
```

Au point bas, $\vec e_r$ pointe vers le bas et $\vec e_\theta$ dans le sens de $\vec v_0$. Sur le cercle, la position relative au centre est $R\vec e_r$. Les dérivées de la base mobile sont $\dot{\vec e}_r=\dot\theta\vec e_\theta$ et $\dot{\vec e}_\theta=-\dot\theta\vec e_r$. On en tire :

$$\begin{aligned}
\vec v&=R\dot\theta\vec e_\theta,\\
\vec a&=-R\dot\theta^2\vec e_r+R\ddot\theta\vec e_\theta .
\end{aligned}$$

Comme le train parcourt le cercle sans faire demi-tour, $v=R\dot\theta$. Finalement :

$$\boxed{\vec a=-\frac{v^2}{R}\vec e_r+\dot v\,\vec e_\theta}$$

Le premier terme change la direction de la vitesse, le second sa norme.

### Q34
> [!INDICATION]
> À chacun des trois points, tracer une flèche vers le centre. Ajouter la composante du poids parallèle à la voie, divisée par la masse.

#### Solution

La réaction du rail n'a pas de composante tangentielle. Sur chacun des deux côtés, la tangente est verticale : la composante tangentielle de l'accélération est donc un vecteur dirigé vers le bas, de norme $g$. Elle ralentit la montée mais accélère la descente.

Sur le schéma de Q33, les trois flèches intérieures représentent les accélérations résultantes.

```text
                      π
                  .───●───.
                .'    ↓    '.
               /             \
       π/2    ● ↘     O     ↙ ●    3π/2
               \    ╱ ┊      /
          eθ ↖  M ╱ θ ┊     /
              ↙   '───●───'
            er     ← v0
```

- **À $\theta=\pi/2$**, le train monte sur le flanc gauche. La composante normale pointe vers la droite et la composante tangentielle vers le bas. La résultante est donc oblique vers la droite et le bas.
- **À $\theta=\pi$**, la tangente est horizontale. La composante tangentielle s'annule et seule subsiste la composante normale, verticale vers le bas.
- **À $\theta=3\pi/2$**, le train descend sur le flanc droit. La composante normale pointe vers la gauche et la composante tangentielle vers le bas. La résultante est donc oblique vers la gauche et le bas.

Les vitesses aux deux points de même altitude sont égales en norme par conservation de l'énergie. Les accélérations sur les deux flancs sont donc symétriques par rapport à la verticale.

> [!PIEGE]
> Au sommet, la composante tangentielle est nulle, pas l'accélération totale. La norme de l'accélération y vaut $v^2/R$ ; elle n'est pas imposée égale à $g$.

### Q35
> [!INDICATION]
> Projeter la deuxième loi de Newton dans la direction qui élimine la force inconnue du rail. Vérifier le signe en considérant le début de la montée.

#### Solution

L'angle est compté depuis la verticale descendante. La projection du poids sur la tangente croissante vaut $-mg\sin\theta$. Elle est bien négative dans la première moitié du tour. La projection de l'accélération tangentielle vaut $R\ddot\theta$, d'où :

$$mR\ddot\theta=-mg\sin\theta.$$

$$\boxed{\ddot\theta+\frac{g}{R}\sin\theta=0}$$

Cette équation ressemble à celle du pendule, mais le mouvement effectue un tour complet. L'approximation des petits angles, qui conduirait à une équation linéaire facile à résoudre, n'est pas permise. Une intégrale d'énergie donne la vitesse en fonction de l'angle, mais pas une expression élémentaire simple de $\theta(t)$. Le recours à une intégration numérique est naturel.

### Q36
> [!INDICATION]
> Le solveur demande la dérivée d'un vecteur d'état et non une dérivée seconde isolée. Prendre pour seconde variable la vitesse angulaire.

#### Solution

L'état est $X=(\theta,\omega)$ avec $\omega=\dot\theta$. Sa première dérivée a pour composantes $\omega$ et $-(g/R)\sin\theta$. Au départ l'angle est nul, mais la vitesse angulaire ne l'est pas : le train entre dans le looping à la vitesse $v_0$.

```python
def derivee(X, t):
    theta, omega = X
    return [omega, -(g / R) * np.sin(theta)]

theta0 = 0.0
dtheta0 = v0 / R
res = odeint(derivee, [theta0, dtheta0], tabt)
```

La condition initiale de vitesse est donc $1{,}8\ \mathrm{rad\,s^{-1}}$. Chaque ligne de `res` correspond à un temps de `tabt` ; la colonne d'indice 0 fournit la courbe demandée.

> [!PIEGE]
> Avec la spécification de `odeint` donnée dans le sujet, l'ordre des arguments est `derivee(X, t)`. Ne pas renvoyer `[theta, omega]` : le solveur attend la **dérivée** de cet état.

### Q37
> [!INDICATION]
> Traduire « un tour complet » en condition sur l'ordonnée, puis lire une **abscisse**. Le ralentissement en montée empêche d'utiliser la vitesse initiale comme vitesse constante.

#### Solution

L'angle initial vaut zéro. La fin du looping est donc le premier instant où $\theta(t)=2\pi$, soit environ $6{,}28$ rad. Sur la figure, il faut partir de cette valeur sur l'axe vertical, rejoindre la courbe, puis descendre sur l'axe du temps.

Sur la figure 12, le point d'intersection est juste à droite de la graduation $5{,}0\ \mathrm s$. On lit **environ $5{,}1\ \mathrm s$**. Pour préciser cette valeur à partir de Q36, l'angle étant croissant, on peut interpoler le temps en fonction de l'angle.

```python
t_tour = np.interp(2 * np.pi, res[:, 0], tabt)
```

$$\boxed{t_{\mathrm{tour}}\simeq 5{,}05\ \mathrm s}$$

Pour vérifier l'ordre de grandeur, rouler tout le long à $27\ \mathrm{m\,s^{-1}}$ ne prendrait que $2\pi R/v_0\simeq 3{,}5\ \mathrm s$ : le passage réel du modèle doit durer davantage puisque la vitesse baisse dès que le train s'élève.

## Partie D – L'arrivée

Pour la photographie, on raisonne dans le plan où se trouvent les pixels. Pour le freinage, on distingue les deux objets couplés : la spire fixe où circule le courant et l'aimant mobile sur lequel on cherche la force de réaction.

### Q38
> [!INDICATION]
> Penser aux conditions sous lesquelles une lentille sphérique est décrite par l'optique du premier ordre. Elles portent à la fois sur la hauteur et l'inclinaison des rayons.

#### Solution

Les **conditions de Gauss** consistent à ne retenir que des rayons paraxiaux : ils passent à faible distance de l'axe optique et font de petits angles avec cet axe. Cela correspond à une ouverture modérée et à un champ angulaire limité.

Dans cette approximation, les rayons issus d'un point objet donnent, après traversée de l'objectif, des intersections très voisines d'un point image commun. Le **stigmatisme approché** est suffisant pour utiliser la relation de conjugaison ; il ne signifie pas qu'une lentille réelle fasse converger rigoureusement tous les rayons, quelle que soit leur inclinaison.

### Q39
> [!INDICATION]
> Fixer les signes des distances algébriques avant de remplacer par des valeurs positives. L'objet réel et le capteur sont de part et d'autre de la lentille.

#### Solution

Dans le sens de propagation de la lumière, l'objet a pour abscisse $\overline{OA}=-D$ et l'image sur le capteur a pour abscisse $\overline{OA'}=d$. La formule de Descartes devient :

$$\frac{1}{d}+\frac{1}{D}=\frac{1}{f'}.$$

En utilisant une seule unité de longueur, par exemple le mètre :

$$d=\frac{f'D}{D-f'}=\frac{0{,}0500\times 3}{3-0{,}0500}\ \mathrm m.$$

À deux chiffres significatifs, **$d=5{,}1\ \mathrm{cm}$**. La valeur est légèrement supérieure à la focale, comme il se doit pour un objet réel lointain mais à distance finie. Pour les calculs suivants, on peut conserver $d\simeq 0{,}05085\ \mathrm m$ avant arrondi.

### Q40
> [!INDICATION]
> La résolution annoncée est un nombre total de pixels. Relier l'aire totale du capteur à l'aire d'un carré élémentaire.

#### Solution

Les $N_p=24\times10^6$ pixels, supposés jointifs, recouvrent les $36\ \mathrm{mm}\times24\ \mathrm{mm}$ de surface sensible. En divisant l'aire par le nombre de pixels, on obtient **une aire**, dont il faut prendre la racine carrée :

$$\boxed{a=\sqrt{\frac{L\ell}{N_p}}=6{,}0\times10^{-6}\ \mathrm m}$$

Contrôle : ce pas donne 6 000 pixels sur le grand côté et 4 000 sur le petit. Leur produit redonne bien 24 millions.

### Q41
> [!INDICATION]
> Pendant la pose, un même détail du train ne forme pas son image au même endroit. Dans quel plan faut-il mesurer la longueur parcourue pour la comparer à un pixel ?

> [!INDICATION]
> Comme la distance objet est fixe, le grandissement transverse reste constant. Choisir et annoncer un critère quantitatif simple de netteté.

#### Solution

Pendant $t_{\mathrm{exp}}$, un point objet se déplace transversalement de $v t_{\mathrm{exp}}$. Son point image se déplace en sens opposé car le grandissement est négatif. La **longueur** du trajet sur le capteur vaut :

$$b=|\gamma|v t_{\mathrm{exp}}.$$

Le capteur enregistre la lumière durant tout cet intervalle : au lieu d'un point, on obtient une traînée de longueur $b$. Choisissons de tolérer au plus un pas de pixel, soit $b\lesssim a$. En utilisant $|\gamma|=d/D=f'/(D-f')$, il vient :

$$\boxed{t_{\max}\simeq \frac{a}{|\gamma|v}=\frac{a(D-f')}{f'v}}$$

Numériquement, la réduction optique est d'environ $1/59$. L'image se déplace donc à environ $0{,}254\ \mathrm{m\,s^{-1}}$ et parcourt $6{,}0\ \mu\mathrm{m}$ en **$2{,}4\times10^{-5}\ \mathrm s$, soit environ $24\ \mu\mathrm{s}$**. C'est un ordre de grandeur : un autre seuil de flou admissible changerait le facteur numérique.

> [!PIEGE]
> Diviser directement $a$ par la vitesse du train mélange une longueur mesurée sur le capteur et une vitesse mesurée dans le plan objet.

### Q42
> [!INDICATION]
> Suivre la chaîne « mouvement relatif, flux, courant, force ». Distinguer l'entrée de l'aimant dans la spire de sa sortie.

#### Solution

Le champ est supposé uniforme dans son domaine, mais **ce domaine se déplace**. La surface de la spire traversée par le champ varie, donc le flux varie. La loi de Faraday donne une f.é.m. induite. La spire étant fermée et conductrice, un courant y circule. Parcourue par ce courant dans le champ de l'aimant, elle subit des forces de Laplace ; l'aimant subit les forces opposées, par le principe des actions réciproques.

À l'entrée, la spire réagit à l'augmentation du flux en créant un champ qui s'y oppose ; l'aimant qui approche est repoussé. À la sortie, le courant change de sens et tend à maintenir le flux qui diminue ; l'aimant qui s'éloigne est attiré. C'est la loi de Lenz : **dans les deux phases, la force sur le train s'oppose à son mouvement**.

La piste reçoit la force opposée. Étant fixe, elle ne gagne pas d'énergie cinétique ; les spires résistives dissipent de la chaleur.

### Q43
> [!INDICATION]
> Choisir une normale à la spire et en déduire le sens du contour. Utiliser cette même convention pour la f.é.m. et pour le courant algébrique.

> [!INDICATION]
> Pendant l'entrée, seule la partie commune au carré de champ et au carré de cuivre contribue au flux.

#### Solution

Sur la figure 16, $+\vec e_x$ pointe vers la droite et $+\vec e_z$ vers le bas. La normale $+\vec e_y$ sort donc de la page, dans le sens du champ de l'aimant ($\odot$).

Par la règle de la main droite, le sens positif de la f.é.m. et du courant est **antihoraire**. On retrouve bien la flèche vers la gauche sur le côté supérieur de la spire. Le trait plein représente la spire et les pointillés délimitent la zone de champ de l'aimant.

```text
                     ← sens positif de e et i
        ┌┄┄┄┄┄┄┄┬───────┬────────┐
        ┆   ⊙   │   ⊙   ┆        │
        ┆   ⊙   ↓   ⊙   ┆        ↑
        ┆   ⊙   │   ⊙   ┆        │
        └┄┄┄┄┄┄┄┴───────┴───→────┘
       x−ℓ      0       x        ℓ    → X
```

En abscisses fixes, la spire s'étend de 0 à $\ell$ et la zone de champ de $x-\ell$ à $x$. Pour $0<x<\ell$, la largeur commune est $x$, d'où $\Phi=B\ell x$. La spire étant fixe, la loi de Faraday donne directement :

$$\boxed{e=-\frac{d\Phi}{dt}=-B\ell v}$$

On néglige l'inductance propre : il n'y a pas de terme en $di/dt$ dans la loi de maille. Il reste $Ri=e$, soit :

$$\boxed{i=-\frac{B\ell v}{R}}$$

Le signe négatif n'est pas à supprimer : pour $v>0$, il indique que le courant réel tourne dans le sens horaire et crée un champ entrant. Avec l'autre normale de référence, les valeurs algébriques de $e$ et de $i$ seraient toutes deux opposées, sans changer le phénomène.

### Q44
> [!INDICATION]
> Inventorier les côtés qui se trouvent effectivement dans le champ. Appliquer la force de Laplace avec un élément de longueur orienté dans le sens de référence du courant.

#### Solution

Pendant l'entrée, les portions supérieure et inférieure immergées dans le champ ont même longueur et des orientations opposées. Leurs forces de Laplace, verticales, se compensent. Le côté vertical droit est hors du champ ; il reste le côté vertical gauche, de longueur $\ell$.

Sur ce côté, le sens positif de parcours de Q43 est $+\vec e_z$. Le vecteur force vaut :

$$\begin{aligned}
\vec F_{\mathrm{aimant}\to\mathrm{spire}}
&=i\ell\vec e_z\times B\vec e_y\\
&=-i\ell B\vec e_x .
\end{aligned}$$

Or $i$ est négatif lors de l'entrée. En remplaçant sa valeur algébrique :

$$\boxed{\vec F_{\mathrm{aimant}\to\mathrm{spire}}=\frac{B^2\ell^2}{R}v\vec e_x}$$

La constante $\alpha=B^2\ell^2/R$ est positive et a pour unité $\mathrm{N\,s\,m^{-1}}$. C'est bien **la spire** qui est entraînée vers la droite par cette force, même si son support la maintient immobile.

### Q45
> [!INDICATION]
> Recalculer la largeur de recouvrement en sortie. Deux éléments changent de signe par rapport à Q44 : chercher le second du côté de la géométrie du conducteur.

#### Solution

Pour $\ell<x<2\ell$, l'arrière de l'aimant a dépassé le bord gauche de la spire. L'intervalle commun s'étend de $x-\ell$ à $\ell$, de largeur $2\ell-x$. Il vient :

$$\begin{aligned}
\Phi &=B\ell(2\ell-x),\\
e &=+B\ell v,\\
i &=+\frac{B\ell v}{R}.
\end{aligned}$$

Le courant change de signe. Mais le côté actif est maintenant le côté **droit**, dont l'élément orienté est dirigé suivant $-\vec e_z$ et non $+\vec e_z$. Les forces des portions horizontales se compensent encore. Ainsi :

$$\vec F_{\mathrm{aimant}\to\mathrm{spire}}=i\ell(-\vec e_z)\times B\vec e_y.$$

$$\boxed{\vec F_{\mathrm{aimant}\to\mathrm{spire}}=\frac{B^2\ell^2}{R}v\vec e_x}$$

La force longitudinale garde son sens. Se contenter de changer le signe du courant dans la formule de Q44 sans changer de côté actif aurait donné le signe contraire.

### Q46
> [!INDICATION]
> Changer de système : on ne cherche plus la force sur le conducteur fixe, mais celle sur le train. Utiliser ensuite l'hypothèse sur le nombre d'interactions simultanées.

#### Solution

Dans le modèle quasi stationnaire, la force de la spire sur l'aimant est l'opposée de celle calculée aux deux questions précédentes. Tous les aimants ont la même vitesse et chacun interagit avec une spire pendant le freinage modélisé. Les $N$ forces sur le train s'ajoutent :

$$\boxed{\vec F_{\mathrm{spires}\to\mathrm{train}}=-N\frac{B^2\ell^2}{R}v\vec e_x}$$

Sur la voie de freinage supposée horizontale, en négligeant les autres actions longitudinales, la projection de la deuxième loi de Newton donne $m\dot v=-N\alpha v$. On reconnaît une décroissance du premier ordre :

$$\boxed{\begin{aligned}
\dot v+\frac{v}{\tau}&=0,\\
\tau&=\frac{mR}{NB^2\ell^2}.
\end{aligned}}$$

Une résistance électrique plus grande laisse circuler moins de courant pour une même vitesse ; elle **augmente** donc le temps de freinage. Cette dépendance fournit un contrôle du placement de $R$ dans la formule.

### Q47
> [!INDICATION]
> Multiplier l'équation de translation par la vitesse. Comparer le terme obtenu à la puissance dissipée dans les résistances, en tenant compte du nombre de spires actives.

#### Solution

Le théorème de l'énergie cinétique appliqué au train donne la puissance de freinage :

$$\begin{aligned}
\frac{dE_c}{dt}
&=\vec F_{\mathrm{spires}\to\mathrm{train}}\cdot\vec v\\
&=-N\frac{B^2\ell^2}{R}v^2 .
\end{aligned}$$

Quelle que soit la phase d'entrée ou de sortie, le carré de l'intensité dans une spire vaut $(B\ell v/R)^2$. On identifie donc exactement :

$$\boxed{\frac{d}{dt}\left(\frac12 mv^2\right)+\sum_{k=1}^N Ri_k^2=0}$$

Le premier terme traduit la variation de l'énergie cinétique du train ; le second est la puissance Joule totale, positive. En intégrant sur un intervalle de freinage, on trouve que **la chaleur produite dans les spires égale la diminution d'énergie cinétique**. L'inductance propre est négligée et les spires ne bougent pas : il n'y a dans ce modèle ni stockage d'énergie d'auto-induction ni travail mécanique de déplacement de la piste.

### Q48
> [!INDICATION]
> Examiner la solution de l'équation de Q46 aux faibles vitesses, puis le flux magnétique vu par une spire quand le train est déjà immobile.

#### Solution

À partir d'une vitesse d'entrée $v_{\mathrm{in}}>0$, la solution est :

$$v(t)=v_{\mathrm{in}}e^{-t/\tau}.$$

La décélération devient de plus en plus faible. L'exponentielle ne s'annule pour aucun temps fini, et, à vitesse nulle, un aimant immobile devant une spire ne produit plus de variation de flux : ce dispositif ne peut pas non plus retenir le train à l'arrêt.

**Le frein inductif est efficace en vitesse ; un frein mécanique prend le relais pour obtenir l'arrêt complet à la position voulue et assurer le maintien.**

## Bilan

- **Thermochimie :** pour une chaleur de réaction, vérifier l'état physique de l'eau ; pour une température de flamme, compter tous les gaz à chauffer et énoncer la condition mécanique.
- **Équilibre :** $K^\circ$ dépend de la température. Une compression isotherme agit d'abord sur $Q_r$ ; c'est la comparaison de ces deux grandeurs qui donne le sens d'évolution.
- **Régimes transitoires :** le condensateur et la plaque obéissent tous deux à une relaxation du premier ordre. Préciser la valeur initiale, la valeur cible et, s'il y en a un, le seuil qui interrompt l'évolution.
- **Mécanique :** un bilan d'énergie permet de comparer vitesse et altitude ; une projection tangentielle élimine la réaction normale et fournit l'équation à intégrer.
- **Mesure et induction :** comparer deux longueurs dans le même plan pour évaluer le flou ; fixer une orientation unique pour le flux, la f.é.m. et le courant pour évaluer le freinage. Le bilan entre puissance mécanique et puissance Joule est un contrôle indépendant du signe final.
