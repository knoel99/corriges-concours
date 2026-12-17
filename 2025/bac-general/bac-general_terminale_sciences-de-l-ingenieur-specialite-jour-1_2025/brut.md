# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/da4781f770e64d6a8eff9d6fab28ed2463faea1a#diff-dfeef6e8e9fbdcb8e2048c6034cbeb784868efb55c7d90b7f939f41ee282e156) |

## Présentation du sujet

L’épreuve dure 3 h 30. Les deux parties sont à traiter sur des copies séparées. La partie sciences de l’ingénieur (2 h 30 indicatives) étudie l’autonomie, la stabilité et l’enregistrement vidéo d’un drone sous-marin. Les documents réponses DR1 à DR3 l’accompagnent. La partie sciences physiques (1 h indicative) traite de la diffraction par un brin d’archet et du mouvement de l’exoplanète Kepler-1658b.

## Partie 1 — Sciences de l’ingénieur

**Drone de prises de vues sous-marines**

## Sous-partie 1 — Optimisation de l’autonomie

### Q1.1

#### Solution

La batterie a une tension nominale de 14,8 V. Sa capacité de 6 500 mA·h correspond à 6,50 A·h. À la tension nominale, l’énergie stockée à pleine charge s’écrit

$$
E_{\mathrm{batt}} = U_{\mathrm{nom}}Q_{\mathrm{nom}}
$$

$$
E_{\mathrm{batt}} = 14{,}8 \times 6{,}50\,\mathrm{W\,h}
$$

On obtient **96,2 W·h**, soit environ 96 W·h.

### Q1.2

#### Solution

Le flux de 3 300 lm est dans la plage de 2 200 à 4 400 lm de la figure 4. Dans cette ligne, la colonne des LED indique **30 W**. La figure 3 donne 350 W au maximum par propulseur. Le DR1 se complète ainsi.

| Élément du drone | Puissance consommée |
|---|---:|
| Caméra et capteurs | 6 W |
| Projecteur à LED | 30 W |
| Propulseur longitudinal gauche | 350 W au maximum |
| Propulseur longitudinal droit | 350 W au maximum |
| Propulseur vertical | 350 W au maximum |
| Propulseur transversal | 350 W au maximum |

### Q1.3

#### Solution

Sur la figure 6 du PDF, l’écart $|P-F_A|$ est la distance verticale entre le poids correspondant au lest choisi et la poussée d’Archimède $F_A$, à la même salinité. Sur chaque plateau du poids, la poussée augmente. Il suffit donc de vérifier les extrémités de l’intervalle et les deux côtés de chaque changement de lest.

Vers 9 et 26 g·kg⁻¹, la poussée se situe à peu près à mi-hauteur entre deux plateaux distants d’environ 1,1 N. L’écart y atteint donc **environ 0,55 N**. Il est proche de zéro à 0 g·kg⁻¹ et d’environ 0,3 N à 40 g·kg⁻¹. Le maximum est inférieur à 0,8 N. **Avec le lest adapté, la flottabilité est neutre sur l’intervalle étudié.**

### Q1.4

#### Solution

Chaque lest augmente le poids alors que la poussée d’Archimède à salinité et volume immergé fixés reste pratiquement la même. En choisissant le lest adapté, on rapproche le poids de la poussée. À profondeur constante, la force verticale que le propulseur doit fournir pour compenser leur différence est alors plus faible. **Le maintien en profondeur demande moins d’énergie.**

### Q1.5

#### Solution

Chaque minute de descente ou de remontée correspond à $1/60$ h avec un propulseur à 350 W et 40 W pour les autres éléments. Pendant l’exploration, les deux propulseurs longitudinaux consomment chacun 15 % de 350 W pendant 0,50 h. En notant $P_{\max}$ la puissance maximale d’un propulseur et $P_{\mathrm{aux}}$ les 40 W, on obtient

$$
E_{\mathrm{parcours}} = (P_{\max}+P_{\mathrm{aux}})(t_{\mathrm{desc}}+t_{\mathrm{rem}})+(2\times 0{,}15P_{\max}+P_{\mathrm{aux}})t_{\mathrm{expl}}
$$

$$
E_{\mathrm{parcours}} = \left(\frac{2(350+40)}{60}+(2\times0{,}15\times350+40)\times0{,}50\right)\,\mathrm{W\,h}
$$

soit **85,5 W·h**, de l’ordre de 85 W·h. La limite de décharge donne

$$
E_{\mathrm{utilisable}} = 0{,}90E_{\mathrm{batt}}
$$

$$
E_{\mathrm{utilisable}} = 86{,}58\,\mathrm{W\,h}
$$

À partir de la pleine charge, il reste environ 11,1 % de l’énergie nominale. **Le drone peut réaliser le parcours-type en conservant plus de 10 % de charge.**

## Sous-partie 2 — Pilotage et contrôle des mouvements

### Q1.6

#### Solution

On place **la batterie en partie basse et la mousse en partie haute**. La masse importante de la batterie abaisse le centre de gravité de l’ensemble, tandis que la partie haute est occupée par un matériau léger. À géométrie extérieure inchangée, le centre $C$ du volume d’eau déplacé reste à la même position. On obtient ainsi $G$ en dessous de $C$.

### Q1.7

#### Solution

À l’équilibre avec les propulseurs arrêtés, les seules forces retenues sont le poids et la poussée d’Archimède. Le théorème de la résultante statique donne

$$
\vec P_{\mathrm{pes}\to S}+\vec P_{\mathrm{eau}\to S}=\vec 0
$$

$$
\boxed{\vec P_{\mathrm{eau}\to S}=-\vec P_{\mathrm{pes}\to S}}
$$

La poussée s’applique en $C$. Le théorème du moment statique en ce point donne

$$
\overrightarrow{CG}\times\vec P_{\mathrm{pes}\to S}=\vec 0
$$

On pose $P=mg$, avec $\vec P_{\mathrm{pes}\to S}=-P\vec z$. En utilisant l’expression de $\overrightarrow{CG}$ et les produits vectoriels dans la base directe, il vient

$$
P e_x\vec y-P e_y\vec x=\vec 0
$$

Les composantes selon $\vec y$ et $\vec x$ s’annulent, avec $P>0$. On en déduit $e_x=0$ et $e_y=0$.

**Pour l’équilibre dans la position verticale, $G$ et $C$ doivent être sur la même verticale et les deux forces doivent se compenser.** Pour que cet équilibre soit stable en tangage et en roulis, $G$ doit se trouver sous $C$, avec $e_z>0$. Une petite inclinaison crée alors un couple de rappel.

### Q1.8

#### Solution

Chaque propulseur longitudinal fournit une composante $+T$ selon $\vec x$. La traînée a pour composante $-R$. Le poids et la poussée d’Archimède sont verticaux. La résultante dynamique projetée selon $\vec x$ donne

$$
\boxed{ma=2T-R}
$$

### Q1.9

#### Solution

On estime le niveau moyen autour duquel fluctue chaque trace de la figure 9 du PDF sur les cinq secondes.

| Vitesse du drone | Fréquence de rotation de l’hélice | Poussée moyenne estimée |
|---:|---:|---:|
| 0 m·s⁻¹ | 14,5 tr·s⁻¹ | environ 7 N |
| 0 m·s⁻¹ | 50 tr·s⁻¹ | environ 30 N |
| 1,5 m·s⁻¹ | 50 tr·s⁻¹ | environ 15 à 16 N |

**Dans les essais, la poussée augmente avec la fréquence de rotation à vitesse du drone fixée. Elle diminue lorsque la vitesse du drone augmente à fréquence de rotation fixée.** Les deux premières traces illustrent la première variation, les deux dernières la seconde.

### Q1.10

#### Solution

Le bloc « Propulseur » calcule la poussée $T$ d’une hélice, mesurée par le signal 3. Les deux propulseurs longitudinaux exercent la même poussée dans le même sens, d’où le bloc « ×2 » qui fournit **la poussée totale $2T$** au modèle du mouvement.

Sur le DR2, repasser la branche issue de la mesure de vitesse $V$ (le fil qui alimente aussi l’afficheur **Signal 2**) jusqu’à **l’entrée `V (m·s⁻¹)` du bloc « Propulseur »**. En suivant ce fil depuis la mesure, on repère son embranchement vers la gauche puis sa descente jusqu’à cette entrée sur le schéma orienté pour la lecture des blocs.

### Q1.11

#### Solution

Sur la figure 10 du PDF, le signal 2 se stabilise à **environ 1,5 m·s⁻¹**. Le signal 5, calculé à partir des grandeurs d’un seul propulseur, culmine à **environ 350 W**, au début de la simulation. Les deux valeurs annoncées sont retrouvées dans l’essai simulé.

Le signal 1 maintient l’hélice à environ 40 tr·s⁻¹. Le drone part du repos, avec une traînée quasi nulle. La poussée totale est alors supérieure à la traînée et le drone accélère. Quand $V$ augmente, la poussée $T$ d’un propulseur (signal 3) diminue à fréquence fixée, tandis que la traînée $R$ (signal 4) augmente. La résultante longitudinale s’amenuise et la vitesse tend vers un palier.

En régime établi, l’accélération s’annule. L’équilibre $R=2T$ est cohérent avec les paliers d’environ 66 N pour la traînée et 33 N pour la poussée d’un propulseur.

## Sous-partie 3 — Enregistrement des prises de vues sous-marines

### Q1.12

#### Solution

La taille $S_{\mathrm{image}}$ est le produit du nombre de pixels $N_{\mathrm{pixels}}$ par la profondeur de couleur $b$ en bits par pixel.

$$
S_{\mathrm{image}}=N_{\mathrm{pixels}}b
$$

$$
S_{\mathrm{image}}=1920\times1080\times24\,\mathrm{bits}
$$

On obtient 49 766 400 bits, **environ 50 millions de bits**.

### Q1.13

#### Solution

Le codage RVB usuel répartit les 24 bits du pixel à parts égales entre les trois composantes rouge, verte et bleue. Chaque composante a donc **8 bits**. Un mot de 8 bits possède $2^8$ configurations, soit **256 niveaux d’intensité par couleur**, de 0 à 255.

### Q1.14

#### Solution

Pour une fréquence $f$ de 30 images par seconde et une durée $\Delta t$ de 1 800 s, le nombre d’images est de 54 000. La compression divise la taille par 20. On divise ensuite par 8 pour obtenir les octets et par $1024^3$ pour les convertir en Go selon la convention du sujet. En employant $S_{\mathrm{image}}$ en bits, $f$ en images par seconde et $\Delta t$ en secondes, on obtient numériquement

$$
S_{\mathrm{MP4}}\ (\mathrm{en\ Go}) = \frac{S_{\mathrm{image}}f\Delta t}{20\times 8\times1024^3}
$$

$$
S_{\mathrm{MP4}} = \frac{49\,766\,400\times30\times1800}{20\times8\times1024^3}\,\mathrm{Go}
$$

$$
\boxed{S_{\mathrm{MP4}}\simeq15{,}6\,\mathrm{Go}}
$$

### Q1.15

#### Solution

Le nombre de vidéos complètes est la partie entière du rapport entre la capacité de la carte et la taille d’une vidéo.

$$
\frac{64\,\mathrm{Go}}{15{,}6\,\mathrm{Go}}\simeq4{,}10
$$

**La carte peut stocker quatre parcours complets.** Ils occupent 62,4 Go. Il reste 1,6 Go, moins que la taille d’une cinquième vidéo.

### Q1.16

#### Solution

L’espace libre est la capacité moins l’espace occupé. Le mode 1 correspond au Full HD et utilise le débit le plus élevé. La durée en minutes s’obtient en divisant l’espace libre en Go par le débit en Go par minute.

```python
def calcul_duree(capacite_carte, taille_occupee, mode_video):
    taille_restante = capacite_carte - taille_occupee

    if mode_video == 1:
        debit = 0.5214  # En Go par minute
    else:
        debit = 0.2317  # En Go par minute

    duree_restante = taille_restante / debit
    return duree_restante
```

## Partie 2 — Sciences physiques

## Exercice A — Un brin en matière synthétique

### Q1

#### Solution

Dans le triangle rectangle formé par l’axe optique, l’écran et le rayon passant par le bord de la tache centrale, le côté opposé à $\theta$ est la demi-largeur $L/2$ et le côté adjacent est $D$. Ainsi

$$
\tan\theta=\frac{L}{2D}
$$

Dans l’approximation des petits angles, **$\theta\simeq L/(2D)$**, en radians.

### Q2

#### Solution

L’énoncé donne $\theta=\lambda/a$. En l’identifiant à l’expression de Q1 dans l’approximation des petits angles, il vient

$$
\frac{\lambda}{a}=\frac{L}{2D}
$$

$$
\boxed{a=\frac{2D\lambda}{L}}
$$

### Q3

#### Solution

Les deux premiers minima qui encadrent le maximum central de la figure 2 du PDF se trouvent vers $-6\times10^{-3}$ m et $+6\times10^{-3}$ m. Leur différence donne **$L\simeq 1{,}2\times10^{-2}$ m**. Avec la relation de Q2,

$$
a\simeq\frac{2\times1{,}7\times6{,}5\times10^{-7}}{1{,}2\times10^{-2}}\,\mathrm m
$$

$$
\boxed{a\simeq1{,}8\times10^{-4}\,\mathrm m}
$$

### Q4

#### Solution

On applique la relation fournie par le sujet.

$$
u(a)=a\frac{u(L)}{L}
$$

En gardant les chiffres du calcul de Q3 avant l’arrondi final, on obtient

$$
u(a)\simeq1{,}84\times10^{-4}\times\frac{1\times10^{-3}}{1{,}2\times10^{-2}}\,\mathrm m
$$

$$
\boxed{u(a)\simeq1{,}5\times10^{-5}\,\mathrm m}
$$

### Q5

#### Solution

On prend le diamètre $a_{\mathrm{ref}}$ du brin naturel comme valeur de référence. Avec les valeurs de calcul avant arrondi, l’écart normalisé vaut

$$
z=\frac{\lvert a-a_{\mathrm{ref}}\rvert}{u(a)}
$$

$$
z\simeq0{,}9
$$

L’écart représente moins d’une incertitude-type. **Le diamètre mesuré du brin synthétique est compatible avec le diamètre de référence de $1{,}7\times10^{-4}$ m.**

## Exercice B — Le destin funeste de la planète Kepler-1658b

### Q1

#### Solution

Le point $P$ est sur un **cercle de centre $E$ et de rayon $r$**.

Pour le sens de parcours choisi ci-dessous, $\vec u_t$ est tangent au cercle en $P$ et dirigé vers le haut. La flèche horizontale issue de $P$ représente $\vec u_n$, dirigé vers $E$.

```text
                         ↑ u_t
           .--------.    │
        .-'          '-. │
       /                \│
      |        E • ←──── P
       \                /
        '-.          .-'
           '--------'
```

### Q2

#### Solution

La force gravitationnelle de l’étoile sur la planète est dirigée de $P$ vers $E$, soit selon $\vec u_n$.

$$
\vec F_{E\to P}=\frac{Gm_E m_P}{r^2}\vec u_n
$$

Dans le référentiel de l’étoile supposé galiléen, la deuxième loi de Newton donne

$$
m_P\vec a_P=\vec F_{E\to P}
$$

Après simplification par $m_P$,

$$
\boxed{\vec a_P=\frac{Gm_E}{r^2}\vec u_n}
$$

### Q3

#### Solution

Dans le repère de Frenet d’un mouvement circulaire,

$$
\vec a_P=\frac{\mathrm dv}{\mathrm dt}\vec u_t+\frac{v^2}{r}\vec u_n
$$

La composante tangentielle de l’accélération de Q2 est nulle. La vitesse $v$ est donc constante et **le mouvement est circulaire uniforme**. La composante normale impose

$$
\frac{v^2}{r}=\frac{Gm_E}{r^2}
$$

On en déduit la norme

$$
\boxed{v=\sqrt{\frac{Gm_E}{r}}}
$$

### Q4

#### Solution

Sur une révolution, la planète parcourt la circonférence en un temps $T$ à vitesse constante.

$$
v=\frac{2\pi r}{T}
$$

En substituant cette expression dans l’égalité des carrés de la vitesse issue de Q3,

$$
\frac{4\pi^2r^2}{T^2}=\frac{Gm_E}{r}
$$

$$
\boxed{r^3=\frac{Gm_ET^2}{4\pi^2}}
$$

### Q5

#### Solution

La période de 3,85 jours vaut 332 640 s. En appliquant la relation de Q4 avec les unités SI,

$$
r=\left(\frac{Gm_ET^2}{4\pi^2}\right)^{1/3}
$$

$$
r\simeq\left(\frac{6{,}67\times10^{-11}\times2{,}88\times10^{30}\times332\,640^2}{4\pi^2}\right)^{1/3}\,\mathrm m
$$

$$
\boxed{r\simeq8{,}14\times10^6\,\mathrm{km}}
$$

Le résultat dépasse l’estimation de l’article, 7,25 millions de kilomètres, de **0,89 million de kilomètres**, soit environ **12 %** de la valeur citée. Les deux rayons ont le même ordre de grandeur.

### Q6

#### Solution

En prenant une année terrestre de 365 jours, on compte environ 94,8 révolutions par an au voisinage de la période de 2023. En notant $k$ le taux de diminution de 131 ms par an, la baisse $\Delta T$ sur une révolution vaut

$$
\Delta T=kT
$$

avec $T$ exprimée en années. On obtient

$$
\Delta T=131\,\mathrm{ms}\times\frac{3{,}85}{365}
$$

$$
\boxed{\Delta T\simeq1{,}38\,\mathrm{ms}}
$$

### Q7

#### Solution

Dans la même unité, la diminution relative pour une révolution vaut

$$
\frac{\Delta T}{T}\simeq\frac{1{,}38\times10^{-3}}{332\,640}
$$

$$
\frac{\Delta T}{T}\simeq4{,}1\times10^{-9}
$$

**La variation cumulée sur un faible nombre de révolutions est négligeable devant $T$.** La période peut être considérée constante sur cette durée.

### Q8

#### Solution

Dans la relation de Q4, $r^3$ est proportionnel à $T^2$ avec un coefficient positif. Quand $T$ diminue, $T^2$ diminue puisque $T>0$. La racine cubique est croissante, donc **le rayon de l’orbite diminue légèrement à chaque révolution**.

### Q9

#### Solution

La période doit passer de 332 640 s à 1 600 s, soit une diminution de 331 040 s. Avec une diminution annuelle constante $k$ de $0{,}131\,\mathrm{s/an}$, la durée restante est

$$
\Delta t=\frac{T_{2023}-T_{\mathrm{impact}}}{k}
$$

$$
\Delta t\simeq\frac{332\,640-1\,600}{0{,}131}\,\mathrm{ans}
$$

$$
\boxed{\Delta t\simeq2{,}53\times10^6\,\mathrm{ans}}
$$

On trouve **environ 2,5 millions d’années**, l’ordre de grandeur des trois millions d’années de la prévision, sous l’hypothèse d’une diminution annuelle constante.

## Bilan

- Le parcours-type consomme 85,5 W·h sur les 86,58 W·h utilisables. Le choix du lest rend la flottabilité presque neutre et la position de $G$ sous $C$ assure la stabilité de l’équilibre vertical.
- Le modèle longitudinal atteint 1,5 m·s⁻¹ quand la traînée équilibre la poussée des deux propulseurs. Un enregistrement Full HD de 30 min occupe environ 15,6 Go.
- La diffraction donne un diamètre de l’ordre de $1{,}8\times10^{-4}$ m, compatible avec la référence. Le mouvement circulaire de Kepler-1658b donne un rayon de 8,14 millions de kilomètres. La variation annuelle supposée constante conduit à une durée restante de l’ordre de 2,5 millions d’années.
