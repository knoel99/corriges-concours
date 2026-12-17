# CCINP PSI — Sciences industrielles 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2017 (PSISI08, jeudi 4 mai, 14 h–18 h, **durée 4 h**, calculatrices autorisées). Le sujet (19 pages : 14 pages d'énoncé, 2 pages d'annexes, 3 pages de document réponse à rendre) s'intitule « Commande générique d'ouvrants pilotés automobiles » et étudie le **lève-vitre électrique d'une Peugeot 308**, avec extrapolation à une porte latérale coulissante électrique.

**Découpage et notions mobilisées** — quatre parties, **33 questions** :

- **Partie I — Architecture du lève-vitre (Q1–Q4)** : chaînes fonctionnelles (BDD, DR1), transmission roue/vis sans fin + tambour, rapport de réduction, durée de manœuvre et vérification d'exigence ;
- **Partie II — Modélisation multiphysique (Q5–Q15)** : cinématique des liaisons (cylindre/plan, glissière, hyperstatisme), comparaison des guidages vitre/porte coulissante, frottement de Coulomb à densité linéique constante, contact obstacle modélisé par une raideur, validation par simulation ;
- **Partie III — Commande tout ou rien (Q16–Q23)** : capteurs à effet Hall en quadrature, résolution angulaire, quantification de la mesure de vitesse, échantillonnage, prédiction du temps entre impulsions, diagramme d'état et chronogramme ;
- **Partie IV — Commande asservie (Q24–Q33)** : modèle du moteur à courant continu, théorème de l'énergie cinétique, schéma-blocs, fonctions de transfert, correcteur PI, erreur de traînage, estimateur de couple d'obstacle, diagramme de Bode asymptotique, filtrage.

**Difficulté et gestion du temps** : 4 h pour 33 questions, soit environ 7 minutes par question. Les questions de calcul direct (Q2–Q4, Q10–Q11, Q17–Q20) rapportent vite des points et ne doivent pas être manquées. Les questions appuyées sur les documents réponse (DR1, DR3, DR4, DR5) demandent de préparer le schéma au brouillon. La partie IV est la plus dense (calculs de fonctions de transfert) : la réserver à un bloc de temps continu.

**Limite de la source** : extraction texte sans OCR ; les figures (diagrammes SysML, schémas, courbes, DR) sont des images sans texte. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Architecture du lève-vitre

Cette partie fait le lien entre le BDD (figure 4) et les chaînes fonctionnelles du DR1, puis quantifie la transmission : un étage roue/vis sans fin (1 filet, Z = 53 dents) et un tambour de diamètre D = 41,5 mm. **Rappel de cours** : pour un engrenage, $\omega_{roue} = \omega_{vis}\times \frac{Z_{vis}}{Z_{roue}}$ ; un tambour de diamètre D enroule un câble à la vitesse $v = \frac{D}{2}\omega_{tambour}$.

### Q1
> [!INDICATION]
> Sur le DR1, distinguer la chaîne d'énergie (flux d'énergie de la batterie à la vitre) et la chaîne d'information (retour de position par les capteurs vers le calculateur). Les noms à placer viennent du BDD de la figure 4.

> [!INDICATION]
> Chaîne d'énergie : batterie → carte électronique (circuit de puissance) → moteur → réducteur → tambour → câble/poulies → coulisseau → vitre. Chaîne d'information : capteurs à effet Hall → carte électronique → ordre.

#### Solution
Le DR1 complété :

```
Action utilisateur → Ordre → [Carte électronique] → [Moteur] → [Réducteur] → [Tambour]
                                                                    ↓
Batterie 12 V → énergie élec. distribuée → énergie méca. rotation → énergie méca. translation
                                                                    ↓
                                              [Câble/Poulies] → [Coulisseau] → Vitre déplacée
Capteurs effet Hall → Position ───────────→ [Carte électronique]
```

### Q2
> [!INDICATION]
> Écrire le rapport de l'engrenage roue/vis (1 filet / Z = 53 dents), puis la vitesse du câble sur le tambour (rayon D/2). Assembler : v = r·ωm.

#### Solution
La vis sans fin (1 filet) entraîne la roue de Z = 53 dents : $\omega_{roue} = \omega_m/Z$. Le tambour, solidaire de la roue, donne $v = \frac{D}{2}\omega_{roue}$. D'où :

$$\boxed{r = \frac{D}{2Z} = \frac{41{,}5}{2 \times 53} \approx 0{,}39\ \text{mm}\cdot\text{rad}^{-1}}$$

cohérent avec la valeur $r = 0{,}39$ mm·rad⁻¹ imposée ensuite.

> [!METHODE]
> Rapport de réduction d'une transmission = produit des rapports élémentaires ; un tambour transforme une vitesse angulaire en vitesse linéaire par v = R·ω.

### Q3
> [!INDICATION]
> L'exigence 4.2 fixe 45 cm de déplacement. Exprimer l'angle moteur θ = déplacement / r, puis convertir en tours (diviser par 2π).

#### Solution
$$\theta_m = \frac{450}{r} = \frac{450}{0{,}39} \approx 1\,153{,}8\ \text{rad}$$

$$\boxed{N = \frac{\theta_m}{2\pi} \approx 183{,}6\ \text{tours} \approx 184\ \text{tours}}$$

### Q4
> [!INDICATION]
> Durée = nombre de tours / régime (en tr/min), convertir en secondes. Comparer à l'exigence 4.1 (5 s max).

#### Solution
$$\boxed{t = \frac{183{,}6}{4\,000} \times 60 = 2{,}75\ \text{s} \approx 2{,}8\ \text{s}}$$

Comme $t < 5$ s, **l'exigence 4.1 est vérifiée** (marge ≈ 2,2 s).

#### Compléments de cours — Partie I (architecture et transmission)

**Chaînes fonctionnelles.** Tout système pluri-technique se décrit par sa chaîne d'énergie (alimenter, distribuer, convertir, transmettre, agir) et sa chaîne d'information (acquérir, traiter, communiquer). Le BDD (diagramme de définitions de blocs) liste les constituants ; le DR1 enchaîne les blocs de la chaîne d'énergie de la batterie à l'effecteur (la vitre), avec le retour de position de la chaîne d'information.

**Réducteur roue et vis sans fin.** La vis à $Z_v$ filets (ici 1) engrène avec une roue de $Z_r$ dents : $\frac{\omega_{roue}}{\omega_{vis}} = \frac{Z_v}{Z_r}$ ; le rapport est ici $1/53$, et le rendement est faible (irréversibilité utile pour le maintien en position). Le tambour solidaire de la roue transforme la rotation en translation du câble : $v = \frac{D}{2}\omega_{roue}$, d'où le rapport global $r = \frac{D}{2Z_r}$.

**Durée de manœuvre et exigences.** Un diagramme des exigences (SysML) attribue à chaque requirement un identifiant et un texte : ici 4.1 (durée ≤ 5 s), 4.2 (course 45 cm), 4.3 (bouton unique), 4.4 (accélération ≤ 0,1 m/s²), 4.5 (vitesse d'impact encadrée), 4.6 (batterie 12 V), 6.1/6.2 (obstacle : auriculaire adulte, force de pincement ≤ 50 N). La vérification d'une exigence consiste à confronter une valeur calculée ou mesurée à la valeur du diagramme.

## Partie II — Modélisation multiphysique du système

**II.1 — Guidage de la vitre et de la porte coulissante.** **Rappel de cours** : une liaison cylindre/plan (contact linéique) bloque 4 degrés de liberté (mobilité 2) ; une glissière bloque 5 ddl (mobilité 1, translation selon son axe). Pour deux solides reliés par plusieurs liaisons en parallèle : $h = \sum (6 - m_i) - 6$. Un schéma cinématique en perspective représente chaque liaison par son symbole et ses directions caractéristiques.

### Q5
> [!INDICATION]
> Représenter les trois liaisons du graphe de la figure 7 sur l'épure du DR2 : deux contacts linéaires en A et B (génératrices selon z, normales selon x) et la glissière en C.

#### Solution
Schéma cinématique en perspective :

```
        z ↑
          |        vitre S1 (plane, selon x-y)
          |   A ●───────────────● B      ← 2 cylindres/plan (génératrices // z, normales // x)
          |          C ●                    ← glissière (translation selon z)
          |        châssis S0 (rail parallélépipédique)
          └──────────────────────→ y
         /
        x
```

La vitre ne peut translater que selon le rail par rapport au châssis ; A, B, C assurent le centrage dans le plan perpendiculaire.

### Q6
> [!INDICATION]
> Compter les contraintes de chaque liaison (cylindre/plan : 4 ; glissière : 5) et appliquer h = Σ(6 − mᵢ) − 6 pour deux solides.

#### Solution
$$h = (4 + 4 + 5) - 6$$

$$\boxed{h = 7}$$

Le modèle est hyperstatique d'ordre 7.

> [!PIEGE]
> Ne pas confondre mobilité et contraintes : cylindre/plan = 2 mobilités (et non 1), glissière = 1.

### Q7
> [!INDICATION]
> Quel rôle joue un constituant souple (élastomère) dans un système hyperstatique ?

#### Solution
Les joints souples **accommodent les défauts géométriques** (alignement, parallélisme, défauts de forme) du coulisseau et du rail. Sans eux, les 7 degrés d'hyperstatisme se traduiraient par des efforts internes de montage, du serrage, de l'usure, du bruit et des efforts de manœuvre accrus. Les joints répartissent les efforts de contact et « absorbent » l'hyperstatisme.

### Q8
> [!INDICATION]
> Comparer les deux BDD bloc par bloc, sans lister tous les constituants : quels blocs reviennent à l'identique, lesquels remplacent le guidage ?

#### Solution
- **Identiques** : alimentation (batterie 12 V), chaîne d'information (capteurs à effet Hall, carte électronique/calculateur, bouton unique), moto-réducteur (moteur + réducteur + tambour), transmission par câble et poulies ;
- **Différents** : l'ouvrant (porte rigide et lourde contre vitre) et le guidage : trois rails avec trois chariots à galets pour la porte, contre coulisseau + coulisses + joints pour la vitre ; course plus longue.

### Q9
> [!INDICATION]
> Trois chariots de trois galets répartis sur trois rails : quels mouvements de la porte sont bloqués, quels efforts sont mieux répartis ?

#### Solution
Le guidage par 9 galets répartis sur toute la hauteur **bloque les rotations de la porte dans son plan** et répartit les efforts : il évite le **coincement** dans les rails sur une grande course, même avec des efforts transverses (vent, appui). Le guidage de la vitre, souple et hyperstatique (joints), suffit pour une vitre légère mais est moins rigide.

**II.2 — Frottements des joints.** **Rappel de cours** : loi de Coulomb : composante tangentielle = f × composante normale. Ici, contact linéique à densité linéique constante p (N/m) : résultante normale = p × longueur de contact, et frottement = f × p × longueur.

### Q10
> [!INDICATION]
> La résultante normale du joint inférieur vaut p·L (contact permanent sur L = 776 mm). La composante selon z est le frottement f·p·L, opposée au mouvement.

#### Solution
$$\boxed{\lVert F_z \rVert = f\,p\,L = 0{,}5 \times 25 \times 0{,}776 = 9{,}7\ \text{N}}$$

 dirigée selon $-\vec{z}$ (effort résistant), quel que soit le sens de la manœuvre.

### Q11
> [!INDICATION]
> La course (45 cm) vaut H = 450 mm : le contact des joints latéraux passe progressivement de 0 à H en T = 4 s. Superposer l'effort constant du joint inférieur et l'effort croissant des deux joints latéraux.

> [!INDICATION]
> l(t) = H·t/T ; F(t) = f·p·L + 2·f·p·l(t) : évolution linéaire ; min à t = 0, max à t = 4 s.

#### Solution
$$F(t) = f\,p\,L + 2\,f\,p\,H\,\frac{t}{T} = 9{,}7 + 2{,}81\,t \quad (t \text{ en s})$$

$$\boxed{F_{min} = f\,p\,L = 9{,}7\ \text{N}}$$

$$\boxed{F_{max} = f\,p\,(L+2H) = 20{,}95\ \text{N} \approx 21\ \text{N}}$$

Évolution **linéaire croissante** de 9,7 N à ≈ 21 N sur les 4 s.

### Q12
> [!INDICATION]
> Sur le DR3, les frottements sont des entrées perturbatrices au sommateur des efforts sur la vitre : une constante (joint inférieur) et une rampe (joints latéraux), toutes deux selon −z.

#### Solution
- joint horizontal inférieur : effort selon $-\vec{z}$, norme **constante** $f p L = 9{,}7$ N ;
- joints verticaux latéraux : deux efforts selon $-\vec{z}$, résultante **linéairement croissante** de 0 à $2 f p H = 11{,}25$ N.

**II.3 — Contact avec un obstacle.** **Rappel de cours** : un obstacle « mou » (phalange) se modélise par une raideur k : F = k·Δx (loi de Hooke), avec Δx = pénétration.

### Q13
> [!INDICATION]
> Relier la position de la vitre (sortie du capteur) et la position fixe de l'obstacle à un comparateur, suivi d'un bloc « raideur » k (palette de l'annexe VI.2), réinjecté négativement au sommateur des efforts sur la vitre.

#### Solution
```
position vitre x_v ──→(+)──→ [ k ] ──→ F_obs ──→(−)──┐
              ↑                                     ↓
position obstacle x_obs (fixe)           sommateur des efforts sur la vitre
```

L'effort de pincement $F_{obs} = k(x_v - x_{obs})$ n'existe que si $x_v > x_{obs}$.

**II.4 — Validation du modèle.** **Rappel de cours** : en régime permanent, un moteur à courant continu alimenté en tension a une vitesse qui diminue quand le couple résistant augmente (car $i$ augmente et $k\omega_m = u_m - Ri$ diminue).

### Q14
> [!INDICATION]
> Lire sur la figure 11 le temps d'atteinte de 0,45 m pour chaque courbe (la position maximale est l'exigence 4.2). Comparer les niveaux de vitesse en régime permanent.

#### Solution
Lectures graphiques indicatives (figure 11, image non OCRisée) : 0,45 m atteint en ≈ **2,5 s sans effort**, ≈ **3 à 3,5 s avec effort constant**, ≈ **4 s avec effort variable**. En régime permanent, la vitesse est d'autant plus faible que l'effort résistant est grand ; en transitoire, le démarrage est ralenti. **Choix** : le modèle avec effort résistant (variable) est indispensable — le modèle sans effort ne rend ni les durées réelles ni la détection d'obstacle.

### Q15
> [!INDICATION]
> Exigence 6.2 : force de pincement ≤ 50 N. Sur la figure 12, lire l'instant où l'effort de pincement atteint 50 N (zoom 3,8–4 s), puis comparer la variation de courant sur [0 ; t50] au pic de courant au démarrage.

#### Solution
L'effort atteint 50 N vers **t ≈ 3,9 s** : intervalle $\boxed{[0\ ;\ 3{,}9\ \text{s}]}$ (lecture graphique). Sur cet intervalle, le courant varie de quelques dixièmes d'A seulement, alors que le **démarrage** provoque un pic de courant bien supérieur (≈ 1,5 A). **Conclusion** : la variation de courant due à l'obstacle est noyée dans les variations naturelles : la mesure de courant est **peu fiable** pour repérer précisément un obstacle.

> [!PIEGE]
> Ne pas oublier le pic de courant au démarrage dans la comparaison : c'est lui qui rend la détection par courant dangereuse (fausses détections).

#### Compléments de cours — Partie II (guidage, frottements, obstacle, validation)

**Liaisons normalisées et degré d'hyperstatisme.** Mobilités usuelles : appui plan 3 ddl bloqués... plus précisément : ponctuelle 1 contrainte, appui plan 3, linéaire rectiligne (cylindre/plan) 4, glissière 5, pivot 5. Pour un mécanisme à une boucle entre deux solides reliés par plusieurs liaisons en parallèle, $h = \sum_i (6 - m_i) - 6$ ; si $h > 0$, le modèle est hyperstatique et ne peut être assemblé sans déformation (d'où le rôle des constituants souples).

**Frottement de Coulomb avec densité linéique.** Si la densité linéique normale p est constante sur une longueur de contact L, la résultante normale vaut $N = pL$ et le frottement $|T| = fN = fpL$, opposé à la vitesse. Si le contact est progressif (longueur l(t) croissante), l'effort résistant varie au cours du mouvement : c'est le cas des joints latéraux, dont le contact passe de 0 à H sur la course.

**Modélisation d'un obstacle par raideur.** Une phalange se comporte comme un ressort de raideur k (10 à 50 N/mm) : $F = k\Delta x$. Dans un schéma-blocs multiphysique, la position de la vitre et celle de l'obstacle entrent dans un comparateur, suivi du bloc k, réinjecté en effort sur la masse de la vitre.

**Validation d'un modèle par simulation.** On compare les courbes simulées (position, vitesse, courant, effort) à différents niveaux de modélisation (sans effort, effort constant, effort variable) : un modèle est validé s'il reproduit les ordres de grandeur observés, et il doit être assez riche pour rendre compte du phénomène étudié (ici la détection d'obstacle impose de modéliser les efforts résistants).

## Partie III — Commande tout ou rien

**III.1 — Capteurs à effet Hall.** **Rappel de cours** : un capteur à effet Hall délivre un front à chaque changement de champ magnétique. Deux capteurs en quadrature (90°) donnent le **sens de rotation** et **doublent la résolution**. La roue magnétique a 2 paires de pôles : 4 fronts par capteur et par tour, donc 8 fronts/tour à deux capteurs.

### Q16
> [!INDICATION]
> Deux intérêts : sens de rotation (ordre d'arrivée des fronts) et multiplication du nombre de fronts détectables par tour.

#### Solution
La quadrature permet (1) de connaître le **sens de rotation** et (2) d'atteindre **8 fronts par tour** (2 paires de pôles × 2 fronts × 2 capteurs), soit une précision de 1/8ᵉ de tour.

### Q17
> [!INDICATION]
> Un tour = 2π·r de déplacement. Le 1/8ᵉ de tour donne Δx = (2πr)/8.

#### Solution
$$\boxed{\Delta x_{min} = \frac{2\pi r}{8} = \frac{\pi \times 0{,}39}{4} \approx 0{,}31\ \text{mm}}$$

### Q18
> [!INDICATION]
> Effort 50 N avec k = 20 N/mm → écrasement x = F/k. Convertir en angle moteur (x/r), en tours, puis en impulsions (8 par tour).

#### Solution
$$x = \frac{50}{20} = 2{,}5\ \text{mm}$$

$$\theta = \frac{2{,}5}{0{,}39} \approx 6{,}41\ \text{rad}$$

$$N_{tours} = \frac{\theta}{2\pi} \approx 1{,}02\ \text{tour}$$

$$\boxed{N_{imp} = 8 \times 1{,}02 \approx 8\ \text{impulsions}}$$

**Commentaire** : seulement ≈ 8 impulsions entre le début de l'écrasement et 50 N : la détection par comptage est trop tardive pour protéger un occupant.

**III.2 — Qualité de la mesure de vitesse.** **Rappel de cours** : la vitesse mesurée par comptage d'impulsions sur une période Te vaut ω = N·Δθ/Te, avec N entier : la mesure est **quantifiée**.

### Q19
> [!INDICATION]
> Angle entre deux impulsions = 2π/8. Temps entre impulsions à 300 rad/s, puis nombre moyen d'impulsions en 10 ms.

#### Solution
$$T_{imp} = \frac{\pi/4}{300} \approx 2{,}62\ \text{ms}$$

$$\boxed{N_{moy} = \frac{10}{2{,}62} \approx 3{,}8}$$

### Q20
> [!INDICATION]
> N = 3 ou N = 4. Vitesse = N·(2π/8)/Te en rad/s, à convertir en tr/min (× 60/2π).

#### Solution
$$\boxed{2\,250\ \text{tr/min} \ \text{pour } N = 3}$$

$$\boxed{3\,000\ \text{tr/min} \ \text{pour } N = 4}$$

(nominal : 300 rad/s = 2 865 tr/min).

> [!PIEGE]
> L'erreur de quantification relative vaut environ 1/Nmoy ≈ 26 % : elle est du même ordre que le signal utile recherché (variation de vitesse due à l'obstacle).

### Q21
> [!INDICATION]
> Comparer l'écart entre les deux valeurs (erreur de quantification) à la variation de vitesse due à un obstacle. Et sur la figure 11, la vitesse est-elle constante avant détection ?

#### Solution
L'écart 2 250–3 000 tr/min (> 25 % du nominal) est du même ordre que la variation causée par un obstacle : la mesure est **peu fiable**. De plus, la figure 11 montre une vitesse **non constante** avant détection (transitoire de démarrage, régime permanent dépendant de l'effort) : l'hypothèse de vitesse constante est fausse.

**III.3 — Algorithme de commande.** **Rappel de cours** : un diagramme d'état (machine de Mealy/Moore) décrit les états, les événements et les conditions de transition ; un chronogramme représente les créneaux d'activation des variables en fonction du temps.

### Q22
> [!INDICATION]
> Quelles sont les deux façons de quitter l'état « montée » pour aller à « arrêt » sans passer par un état intermédiaire ? (fin de course normale / détection de blocage)

#### Solution
- **transition 1** : `fin course haut` ;
- **transition 2** : `alarme` (3 dépassements successifs du temps prédit).

### Q23
> [!INDICATION]
> À chaque impulsion, le temps prédit est recalculé et N remis à 0. Si le temps prédit est dépassé sans impulsion, N est incrémenté ; à N = 3 → alarme (dirac) puis arrêt. fin course haut → arrêt direct.

#### Solution
```
appui bouton haut : front à t0
montée (M+)      : ┌────────────────────────────┐
comptage         : ┌────────────────────────────┐
impulsion        :   ↑    ↑    ↑    ↑    ↑    ↑
temps prédit     :   └─┘  └─┘  └─┘  └─┘  └─┘   (constant entre deux impulsions)
N                :   0 → 1 → 2 → 3 (dépassements), remis à 0 à chaque impulsion
alarme           :                          ↑      (dirac quand N = 3)
arrêt (M0)       :                          └───────────
```

#### Compléments de cours — Partie III (capteurs, quantification, algorithmes)

**Capteur à effet Hall et quadrature.** La roue magnétique solidaire du rotor comporte 2 paires de pôles N/S : chaque capteur voit 2 périodes magnétiques par tour, soit 2 fronts montants et 2 descendants (4 fronts). Deux capteurs placés en quadrature (90°) doublent le nombre de fronts exploitables : 8 fronts/tour, et l'ordre d'arrivée des fronts donne le **sens de rotation**. La résolution angulaire vaut alors $\Delta\theta = 2\pi/8$.

**Mesure de vitesse par comptage et quantification.** Sur une période d'échantillonnage $T_e$, la vitesse mesurée est $\omega_{mes} = N\frac{\Delta\theta}{T_e}$ avec N entier : la mesure est quantifiée, l'erreur relative maximale vaut environ $1/N_{moy}$. Ici $N_{moy} \approx 3{,}8$ à 300 rad/s, d'où une incertitude de l'ordre de 25 %, rédhibitoire pour détecter une faible variation de vitesse.

**Détection par prédiction du temps entre impulsions.** Au lieu de la vitesse, on mesure le **temps** entre deux impulsions, grandeur continue et précise. Un prédicteur estime l'instant d'arrivée de la prochaine impulsion ; si elle arrive avant le temps prédit, pas de blocage, et le compteur N est remis à zéro ; si le temps prédit est dépassé sans impulsion, N est incrémenté, et à N = 3 dépassements successifs l'alarme est déclenchée (robustesse contre les fausses détections). Le chronogramme (DR4) représente en créneaux les états actifs (montée, comptage) et les événements (impulsion, alarme, arrêt).

**Pourquoi la détection d'obstacle est difficile en boucle ouverte.** En commande tout ou rien, un obstacle ralentit le moteur : le courant augmente et le temps entre impulsions s'allonge. Mais le démarrage produit les mêmes signatures (pic de courant, transitoire) : il faut un critère robuste (temps prédit avec compteur de dépassements, ou estimateur de couple en asservissement, partie IV).

## Partie IV — Commande asservie

**IV.1 — Asservissement de vitesse.** **Rappel de cours** : moteur à courant continu : $u_m = Ri + k\omega_m$ et $C_m = ki$ ; TEC sur l'ensemble {rotor + vitre} : $E_c = \frac{1}{2}J\omega_m^2$ avec $J$ inertie ramenée à l'axe moteur ($J = J_m + mr^2$ car $v = r\omega_m$). Schéma-blocs : $\Omega_m = M(p)[C(p)\varepsilon - C_r]$, $\varepsilon = \Omega_c - \Omega_m$, d'où $H_c = \frac{1}{1+MC}$ et $H_r = \frac{M}{1+MC}$.

### Q24
> [!INDICATION]
> Écrire l'énergie cinétique de {rotor + vitre} en fonction de ωm seule (v = r·ωm). Appliquer le TEC : puissance des efforts extérieurs = (Cm − Cr − fv·ωm)·ωm.

#### Solution
$$E_c = \frac{1}{2}J_m\omega_m^2 + \frac{1}{2}m r^2\omega_m^2 = \frac{1}{2}(J_m + mr^2)\omega_m^2$$

$$\left(J_m + mr^2\right)\omega_m\dot\omega_m = (C_m - C_r - f_v\omega_m)\omega_m$$

$$\boxed{J\frac{d\omega_m}{dt} + f_v\omega_m = C_m - C_r}$$

$$J = J_m + m r^2$$

### Q25
> [!INDICATION]
> Identifier chaque bloc du schéma de la figure 15 : A = gain d'adaptation de la consigne, E = retour du capteur (même gain Kcapt), B = Ccorr(p), D = bloc électrique du moteur, M = bloc mécanique.

> [!INDICATION]
> Éliminer le courant entre um = Ri + kωm et Cm = ki : Cm = (k/R)(Um − kΩm). Le terme k²/R·Ωm (f.c.e.m.) s'ajoute à l'amortissement dans l'équation mécanique.

#### Solution
$$\boxed{A(p) = K_{capt}}$$

$$\boxed{E(p) = K_{capt}}$$

$$\boxed{B(p) = C_{corr}(p)}$$

$$\boxed{D(p) = \frac{k}{R}}$$

$$\boxed{M(p) = \frac{1}{Jp + f_v + k^2/R}}$$

(forme identifiée de l'énoncé : $M(p) = \frac{K}{1+\tau p}$, $K = 53{,}5$ rad·s⁻¹·V⁻¹, $\tau = 0{,}13$ s).

### Q26
> [!INDICATION]
> Dans le schéma équivalent (figure 16), la comparaison se fait sur les vitesses : le bloc C(p) regroupe toute la chaîne directe A·B·D.

#### Solution
$$\boxed{C(p) = A(p)B(p)D(p) = \frac{k\,K_{capt}}{R}\,C_{corr}(p)}$$

### Q27
> [!INDICATION]
> Partir de Ωm = M(Cε − Cr) et ε = Ωc − Ωm, éliminer Ωm, puis identifier les deux fonctions de transfert demandées.

#### Solution
$$\varepsilon = \Omega_c - MC\,\varepsilon + M C_r$$

$$\boxed{H_c(p) = \frac{1}{1+M(p)C(p)}}$$

$$\boxed{H_r(p) = \frac{M(p)}{1+M(p)C(p)}}$$

> [!METHODE]
> Dans un asservissement à retour unitaire, Hc = 1/(1+FTBO) et Hr = M/(1+FTBO) avec FTBO = M·C : retenir ces deux formules.

### Q28
> [!INDICATION]
> Erreur de traînage en régulation = valeur finale de ε pour Ωc = 0, Cr = Cr0/p : utiliser le théorème de la valeur finale, ε0 = lim p·ε(p). Que vaut Hr(0) quand C(p) contient un intégrateur ?

#### Solution
$$\varepsilon_0 = \lim_{p\to 0} p\,H_r(p)\frac{C_{r0}}{p} = H_r(0)\,C_{r0}$$

Le PI $C(p) = K_p\frac{1+\tau_i p}{\tau_i p}$ a un pôle en 0, donc $C(0)\to\infty$ :

$$\boxed{\varepsilon_0 = 0}$$

**Intérêt du PI** : rejet complet des perturbations constantes (erreur statique nulle en régulation) grâce à l'intégrateur, la partie proportionnelle $K_p$ assurant rapidité et stabilité.

**IV.2 — Performances de l'asservissement.** **Rappel de cours** : diagramme de Bode asymptotique (pulsations de coupure 1/τᵢ, pentes ±20 dB/déc, plateau de gain 20 log|K|) ; théorème de la valeur finale ; à haute fréquence, un terme en p au numérateur domine.

### Q29
> [!INDICATION]
> Hr(p) = 2,2p/[(1+1,34p)(1+0,004p)] : deux constantes de temps au dénominateur, un p au numérateur. Pulsations de coupure = inverses des constantes de temps. Pente +20 (numérateur) puis −20 (premier pôle) → plateau, puis −20 (second pôle).

#### Solution
$$\omega_1 = \frac{1}{1{,}34} \approx 0{,}75\ \text{rad/s}$$

$$\omega_2 = \frac{1}{0{,}004} = 250\ \text{rad/s}$$

- gain : +20 dB/déc jusqu'à 0,75 rad/s, plateau à $20\log_{10}(2{,}2\times0{,}746) \approx 4{,}3$ dB de 0,75 à 250 rad/s, puis −20 dB/déc ;
- phase : de +90° (basse fréquence) vers 0° (entre les coupures) puis −90° (haute fréquence).

Tracer ces asymptotes sur le DR5.

### Q30
> [!INDICATION]
> Pour ω > 1000 rad/s ≫ 250 rad/s, remplacer chaque (1+τp) par τp : Hr ≈ constante/p. Retrouver le résultat avec K/(τp) de M(p). En déduire Cobs = (ε − ε0)/Hr.

#### Solution
$$H_r(p) \approx \frac{2{,}2p}{1{,}34p \times 0{,}004p} = \frac{410}{p} \approx \frac{K}{\tau p}$$

$$\boxed{C_{obs}(p) \approx \frac{\tau}{K}\,p\,(\varepsilon(p) - \varepsilon_0)}$$

### Q31
> [!INDICATION]
> L'expression de Cobs fait intervenir p (dérivée temporelle). Que fait une dérivation sur le bruit de mesure ?

#### Solution
La dérivation **amplifie le bruit haute fréquence** (bruit capteur, parasites, quantification). Le **filtre passe-bas** élimine ce bruit tout en gardant la dynamique utile du couple estimé : la détection d'obstacle devient robuste.

### Q32
> [!INDICATION]
> Sur la figure 17, repérer où le couple résistant saute et où Cobs estimé décolle (zoom 5–5,2 s) ; la vitesse moteur décroche sous la consigne au même instant. Comment exploiter Cobs ?

#### Solution
**L'obstacle apparaît à t ≈ 5,0 s** (position ≈ 0,45 m, avant la fermeture complète). On surveille le couple estimé filtré : dès qu'il **dépasse un seuil pendant un temps minimal**, on détecte l'obstacle et on arrête (voire on réouvre) le moteur.

## Partie V — Synthèse

### Q33
> [!INDICATION]
> Transposer la méthode d'estimation de couple à la porte coulissante : quels éléments du modèle faut-il adapter (masse, réduction, frottements) ?

#### Solution
Même démarche : asservissement PI, capteur de vitesse sur le rotor, $C_{obs} \approx \frac{\tau}{K}p(\varepsilon - \varepsilon_0)$ filtré, détection sur seuil. Points de modélisation importants : l'inertie ramenée $J = J_m + m_{porte}r^2$ (masse de la porte, réduction propre tambour/poulies/câbles), le couple résistant nominal $C_{nom}$ (frottements des galets sur les trois rails et des câbles ; la pesanteur ne travaille pas, déplacement horizontal), la raideur d'obstacle, et le réglage du seuil et du filtre pour éviter les fausses alarmes.

#### Compléments de cours — Partie IV (asservissement de vitesse et estimateur de couple)

**Moteur à courant continu.** Équations : $u_m = Ri + k\omega_m$ (f.c.e.m. proportionnelle à la vitesse) et $C_m = ki$ (couple proportionnel au courant). En éliminant $i$ : $C_m = \frac{k}{R}(u_m - k\omega_m)$ ; la f.c.e.m. se comporte comme un amortissement électrique équivalent $k^2/R$. Couplé à la mécanique $(Jp + f_v)\Omega_m = C_m - C_r$, on obtient une fonction de transfert du second ordre ; l'énoncé en donne la forme réduite $M(p) = \frac{K}{1+\tau p}$.

**Schéma-blocs et fonctions de transfert.** Pour un retour unitaire avec chaîne directe $M(p)C(p)$ et perturbation $C_r$ entrant avant M : $\Omega_m = M(C\varepsilon - C_r)$, $\varepsilon = \Omega_c - \Omega_m$, d'où $H_c = \frac{1}{1+MC}$ (fonction de transfert en asservissement) et $H_r = \frac{M}{1+MC}$ (fonction de transfert en régulation). Erreur statique : théorème de la valeur finale, $\varepsilon_0 = \lim_{p\to0} p\,\varepsilon(p)$.

**Correcteur PI.** $C(p) = K_p\frac{1+\tau_i p}{\tau_i p}$ : l'intégrateur annule l'erreur statique en régulation (rejet des perturbations en échelon), le gain $K_p$ fixe la rapidité et la stabilité. Compromis classique : augmenter $K_p$ accélère mais peut déstabiliser.

**Estimateurs et filtrage.** Si $\varepsilon = \varepsilon_0 + H_r C_{obs}$, alors $C_{obs} = (\varepsilon - \varepsilon_0)/H_r$. Aux hautes fréquences, $H_r \approx \frac{K}{\tau p}$ (le moteur se comporte comme un intégrateur), donc $C_{obs} \approx \frac{\tau}{K}p(\varepsilon - \varepsilon_0)$ : un estimateur de couple est un **dérivateur**, d'où la nécessité d'un filtre passe-bas contre le bruit de mesure.

**Bode asymptotique.** Pour $H(p) = \frac{K_0 p}{(1+\tau_1 p)(1+\tau_2 p)}$ : coupures $\omega_i = 1/\tau_i$ ; pente +20 dB/déc (zéro en 0), plateau entre les deux coupures de gain $20\log_{10}(K_0/\tau_1)$, puis −20 dB/déc ; phase de +90° à −90°.

## Bilan

**Méthodes à retenir** :

- Transmission : rapport d'engrenage = Z_menant/Z_mené ; tambour : $v = \frac{D}{2}\omega$ ; assembler en $v = r\omega_m$ (Q2–Q4).
- Liaisons et hyperstatisme : compter les contraintes (cylindre/plan : 4, glissière : 5), $h = \sum(6-m_i) - 6$ ; les liaisons souples (joints) absorbent les défauts géométriques (Q5–Q9).
- Frottement de Coulomb linéique : $F = f\,p\,L_{contact}$, avec contact progressif → effort linéaire en le temps (Q10–Q12).
- Capteurs en quadrature : sens de rotation + résolution ×2 ; quantification de la mesure de vitesse : $\omega = N\Delta\theta/T_e$ avec N entier → erreur relative ~ 1/N (Q16–Q21).
- Algorithme de détection par temps entre impulsions : prédiction, comptage des dépassements, alarme après 3 dépassements (Q22–Q23).
- Asservissement : $J = J_m + mr^2$, $C(p) = \frac{kK_{capt}}{R}C_{corr}(p)$, $H_c = \frac{1}{1+MC}$, $H_r = \frac{M}{1+MC}$ ; PI → $\varepsilon_0 = 0$ ; estimateur $C_{obs} \approx \frac{\tau}{K}p(\varepsilon-\varepsilon_0)$ à filtrer (Q24–Q33).

**Pré-requis à revoir** : chaînes fonctionnelles (BDD/SADT), liaisons normalisées et degré d'hyperstatisme, trains d'engrenages, loi de Coulomb, moteur à courant continu (f.c.e.m., TEC), schéma-blocs et FTBO/FTBF, diagramme de Bode asymptotique, théorème de la valeur finale, correcteur PI, échantillonnage et quantification, diagrammes d'état.

**Questions classiques transposables** : Q2–Q4 (rapport de réduction et durée de manœuvre), Q6 (hyperstatisme), Q10–Q11 (frottement linéique, contact progressif), Q17–Q20 (résolution capteur, quantification), Q24 (inertie ramenée), Q27–Q28 (FTBF et erreur de traînage), Q29 (Bode asymptotique), Q30–Q31 (estimateur dérivé + filtrage).

**Limites** : les questions appuyées sur des documents images non OCRisés (BDD figures 4 et 9, courbes figures 11, 12, 17, DR1–DR5) ont été traitées par la méthode et les valeurs déduites du texte ; les lectures graphiques (Q14, Q15, Q32) sont indicatives — la revue détaille ces limites.
