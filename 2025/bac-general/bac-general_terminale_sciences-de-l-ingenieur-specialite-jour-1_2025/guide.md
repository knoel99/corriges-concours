# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/da4781f770e64d6a8eff9d6fab28ed2463faea1a#diff-7f9b62e761154310f717258c9f48d2dd78212b1486dbb597af569592cf7df6aa) |

## Présentation du sujet

L’épreuve du 17 juin 2025 dure 3 h 30. Les deux parties sont à traiter sur des copies séparées. La calculatrice en mode examen ou sans mémoire est autorisée.

- **Sciences de l’ingénieur, 2 h 30 indicatives.** Les questions 1.1 à 1.5 relient la capacité de la batterie, le lest et l’énergie consommée sur le parcours-type. Les questions 1.6 à 1.11 étudient l’équilibre en inclinaison et le mouvement vers l’avant. Les questions 1.12 à 1.16 passent de la taille d’une image à la durée d’enregistrement affichée. Les documents réponses DR1 à DR3 sont à rendre.
- **Sciences physiques, 1 h indicative.** L’exercice A estime un diamètre par diffraction et compare la mesure à une référence. L’exercice B établit une relation entre période et rayon d’orbite et l’applique à Kepler-1658b.

Les calculs directs sur la batterie et l’image (Q1.1 et Q1.12) fournissent des résultats réutilisés ensuite. Les questions de lecture graphique (Q1.3, Q1.9, Q1.11 et exercice A Q3) demandent surtout de repérer la bonne grandeur et de justifier le relevé par les axes. Au premier passage, on peut relever les données sur les figures et compléter les cases immédiatement accessibles du DR1 et du DR3. Garder le temps de revenir sur le bilan des moments et le tracé du DR2.

## Partie 1 — Sciences de l’ingénieur

**Drone de prises de vues sous-marines**

## Sous-partie 1 — Optimisation de l’autonomie

**Rappel de cours.** Pour une puissance constante $P$, l’énergie consommée pendant une durée $\Delta t$ est $E=P\Delta t$. Avec des watts et des heures, le résultat est en wattheures. Le poids est dirigé vers le bas. La poussée d’Archimède est dirigée vers le haut et sa norme dépend de la masse volumique du liquide et du volume immergé.

### Q1.1

> [!INDICATION]
> Relever la tension et la capacité nominales de la batterie sur la figure 3. Exprimer la capacité en ampères-heures avant de calculer une énergie en wattheures.

#### Solution

La batterie a une tension nominale de 14,8 V. Sa capacité de 6 500 mA·h correspond à 6,50 A·h. À la tension nominale, l’énergie stockée à pleine charge s’écrit

$$
E_{\mathrm{batt}} = U_{\mathrm{nom}}Q_{\mathrm{nom}}
$$

$$
E_{\mathrm{batt}} = 14{,}8 \times 6{,}50\,\mathrm{W\,h}
$$

On obtient **96,2 W·h**, soit environ 96 W·h.

> [!METHODE]
> Pour une batterie modélisée à tension constante, $P=UI$ et la capacité est le produit de l’intensité moyenne de décharge par la durée d’une décharge complète. En multipliant les ampères-heures par les volts, on retrouve les wattheures.

### Q1.2

> [!INDICATION]
> Choisir d’abord la ligne qui contient le flux du projecteur, puis la colonne de la technologie utilisée. Pour les propulseurs, chercher la donnée commune aux quatre dans le diagramme des exigences.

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

> [!INDICATION]
> À salinité fixée, lire l’écart vertical entre les deux courbes. Le critère porte sur l’amplitude de cet écart, quel que soit le sens de la force qui l’emporte.

> [!INDICATION]
> Sur un plateau du poids, la poussée varie dans un seul sens. Examiner les extrémités du domaine et les valeurs juste avant et juste après chaque saut du poids.

#### Solution

Sur la figure 6 du PDF, l’écart $|P-F_A|$ est la distance verticale entre le poids correspondant au lest choisi et la poussée d’Archimède $F_A$, à la même salinité. Sur chaque plateau du poids, la poussée augmente. Il suffit donc de vérifier les extrémités de l’intervalle et les deux côtés de chaque changement de lest.

Vers 9 et 26 g·kg⁻¹, la poussée se situe à peu près à mi-hauteur entre deux plateaux distants d’environ 1,1 N. L’écart y atteint donc **environ 0,55 N**. Il est proche de zéro à 0 g·kg⁻¹ et d’environ 0,3 N à 40 g·kg⁻¹. Le maximum est inférieur à 0,8 N. **Avec le lest adapté, la flottabilité est neutre sur l’intervalle étudié.**

> [!METHODE]
> Pour contrôler un écart entre courbes, fixer une abscisse commune et soustraire les ordonnées. À un saut, faire la lecture avec chacun des deux plateaux adjacents.

### Q1.4

> [!INDICATION]
> Faire le bilan vertical à profondeur constante. Chercher quelle différence de forces le propulseur doit compenser et sur laquelle de ces forces agit le lest.

#### Solution

Chaque lest augmente le poids alors que la poussée d’Archimède à salinité et volume immergé fixés reste pratiquement la même. En choisissant le lest adapté, on rapproche le poids de la poussée. À profondeur constante, la force verticale que le propulseur doit fournir pour compenser leur différence est alors plus faible. **Le maintien en profondeur demande moins d’énergie.**

### Q1.5

> [!INDICATION]
> Calculer l’énergie phase par phase en distinguant les propulseurs actifs et la consommation de 40 W qui s’applique tout au long du parcours.

> [!INDICATION]
> Convertir les durées en heures. Pour le test d’autonomie, déterminer la part de l’énergie initiale que l’on peut prélever en tenant compte de la réserve demandée.

#### Solution

Chaque minute de descente ou de remontée correspond à $1/60$ h avec un propulseur à 350 W et 40 W pour les autres éléments. Pendant l’exploration, les deux propulseurs longitudinaux consomment chacun 15 % de 350 W pendant 0,50 h. En notant $P_{\max}$ la puissance maximale d’un propulseur et $P_{\mathrm{aux}}$ les 40 W, on obtient

$$
E_{\mathrm{parcours}} = (P_{\max}+P_{\mathrm{aux}})(t_{\mathrm{desc}}+t_{\mathrm{rem}})+(2\times 0{,}15P_{\max}+P_{\mathrm{aux}})t_{\mathrm{expl}}
$$

$$
E_{\mathrm{parcours}} = \left(\frac{2(350+40)}{60}+(2\times0{,}15\times350+40)\times0{,}50\right)\,\mathrm{W\,h}
$$

Les trois contributions peuvent aussi se lire dans le tableau.

| Phase | Puissance consommée | Durée | Énergie |
|---|---:|---:|---:|
| Descente | 390 W | 1 min | 6,50 W·h |
| Exploration | 145 W | 30 min | 72,5 W·h |
| Remontée | 390 W | 1 min | 6,50 W·h |

Le total est **85,5 W·h**, de l’ordre de 85 W·h. La limite de décharge donne

$$
E_{\mathrm{utilisable}} = 0{,}90E_{\mathrm{batt}}
$$

$$
E_{\mathrm{utilisable}} = 86{,}58\,\mathrm{W\,h}
$$

À partir de la pleine charge, il reste environ 11,1 % de l’énergie nominale. **Le drone peut réaliser le parcours-type en conservant plus de 10 % de charge.**

> [!PIEGE]
> Les 40 W sont une puissance, à multiplier par la durée de chaque phase. Les 10 % de charge à conserver réduisent l’énergie prélevable dès le départ du calcul.

## Sous-partie 2 — Pilotage et contrôle des mouvements

**Rappel de cours.** À l’équilibre d’un solide, la résultante des forces et la somme de leurs moments sont nulles. Pour une force appliquée en $A$, son moment en $C$ est $\overrightarrow{CA}\times\vec F$. Si le drone accélère, la projection de la résultante sur l’axe du déplacement vaut la masse multipliée par l’accélération sur cet axe.

### Q1.6

> [!INDICATION]
> Distinguer le centre de gravité, qui dépend de la répartition des masses, du centre du volume déplacé. Réfléchir à l’effet d’un déplacement de l’élément le plus lourd.

#### Solution

On place **la batterie en partie basse et la mousse en partie haute**. La masse importante de la batterie abaisse le centre de gravité de l’ensemble, tandis que la partie haute est occupée par un matériau léger. À géométrie extérieure inchangée, le centre $C$ du volume d’eau déplacé reste à la même position. On obtient ainsi $G$ en dessous de $C$.

### Q1.7

> [!INDICATION]
> Appliquer d’abord le théorème de la résultante statique aux deux forces. Pour alléger le calcul du moment, choisir un point sur la droite d’action de l’une d’elles.

> [!INDICATION]
> Développer le produit vectoriel à partir de $\overrightarrow{CG}$ et du poids. Identifier la composante de $\overrightarrow{CG}$ qui est parallèle à la force avant de projeter.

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

> [!METHODE]
> Deux forces de même norme et de sens opposés peuvent faire tourner un solide si leurs droites d’action sont distinctes. L’équation des moments vérifie leur alignement. L’ordre des deux points sur la verticale détermine l’effet d’une petite perturbation.

### Q1.8

> [!INDICATION]
> Projeter les actions mécaniques sur $\vec x$. Repérer le signe de la traînée et compter les propulseurs qui agissent dans le sens de la marche.

#### Solution

Chaque propulseur longitudinal fournit une composante $+T$ selon $\vec x$. La traînée a pour composante $-R$. Le poids et la poussée d’Archimède sont verticaux. La résultante dynamique projetée selon $\vec x$ donne

$$
\boxed{ma=2T-R}
$$

### Q1.9

> [!INDICATION]
> Pour chaque essai, estimer la ligne horizontale autour de laquelle oscille la trace. Comparer ensuite les essais deux par deux en gardant une même grandeur d’entrée.

#### Solution

On estime le niveau moyen autour duquel fluctue chaque trace de la figure 9 du PDF sur les cinq secondes.

| Vitesse du drone | Fréquence de rotation de l’hélice | Poussée moyenne estimée |
|---:|---:|---:|
| 0 m·s⁻¹ | 14,5 tr·s⁻¹ | environ 7 N |
| 0 m·s⁻¹ | 50 tr·s⁻¹ | environ 30 N |
| 1,5 m·s⁻¹ | 50 tr·s⁻¹ | environ 15 à 16 N |

**Dans les essais, la poussée augmente avec la fréquence de rotation à vitesse du drone fixée. Elle diminue lorsque la vitesse du drone augmente à fréquence de rotation fixée.** Les deux premières traces illustrent la première variation, les deux dernières la seconde.

> [!METHODE]
> Pour décrire l’effet d’une entrée, chercher les deux essais dans lesquels l’autre entrée a la même valeur. Une moyenne lue sur une trace irrégulière reste une estimation. Avec des mesures enregistrées à pas régulier, on calculerait la moyenne des valeurs échantillonnées.

### Q1.10

> [!INDICATION]
> Repérer la sortie de poussée du bloc « Propulseur » et le nombre d’hélices utilisées en marche avant.

> [!INDICATION]
> Chercher l’entrée du bloc qui reçoit une grandeur en mètres par seconde. Remonter le fil jusqu’à la mesure du mouvement.

#### Solution

Le bloc « Propulseur » calcule la poussée $T$ d’une hélice, mesurée par le signal 3. Les deux propulseurs longitudinaux exercent la même poussée dans le même sens, d’où le bloc « ×2 » qui fournit **la poussée totale $2T$** au modèle du mouvement.

Sur le DR2, repasser la branche issue de la mesure de vitesse $V$ (le fil qui alimente aussi l’afficheur **Signal 2**) jusqu’à **l’entrée `V (m·s⁻¹)` du bloc « Propulseur »**. En suivant ce fil depuis la mesure, on repère son embranchement vers la gauche puis sa descente jusqu’à cette entrée sur le schéma orienté pour la lecture des blocs.

### Q1.11

> [!INDICATION]
> Repérer le palier de vitesse et le point le plus haut de la courbe de puissance. Lire chacune des grandeurs à l’instant correspondant à son critère.

> [!INDICATION]
> Relier la pente de la vitesse au bilan de Q1.8. Pour expliquer les deux courbes de force, exploiter la fréquence de rotation imposée et les résultats de Q1.9.

#### Solution

Sur la figure 10 du PDF, le signal 2 se stabilise à **environ 1,5 m·s⁻¹**. Le signal 5, calculé à partir des grandeurs d’un seul propulseur, culmine à **environ 350 W**, au début de la simulation. Les deux valeurs annoncées sont retrouvées dans l’essai simulé.

Le signal 1 maintient l’hélice à environ 40 tr·s⁻¹. Le drone part du repos, avec une traînée quasi nulle. La poussée totale est alors supérieure à la traînée et le drone accélère. Quand $V$ augmente, la poussée $T$ d’un propulseur (signal 3) diminue à fréquence fixée, tandis que la traînée $R$ (signal 4) augmente. La résultante longitudinale s’amenuise et la vitesse tend vers un palier.

En régime établi, l’accélération s’annule. L’équilibre $R=2T$ est cohérent avec les paliers d’environ 66 N pour la traînée et 33 N pour la poussée d’un propulseur.

> [!PIEGE]
> Le croisement des courbes de $T$ et $R$ indique que la traînée vaut la poussée d’une seule hélice. À cet instant, la poussée totale vaut encore deux fois la traînée. Le palier de vitesse correspond à l’annulation du bilan des deux hélices et de la traînée.

## Sous-partie 3 — Enregistrement des prises de vues sous-marines

**Rappel de cours.** Le débit de données est une taille divisée par une durée. Il faut suivre l’unité à chaque conversion, du bit au Go puis du Go à la minute. Un octet contient huit bits. Dans cet énoncé, chaque passage des octets aux ko, des ko aux Mo et des Mo aux Go utilise un facteur 1 024.

### Q1.12

> [!INDICATION]
> Compter les pixels d’une image en multipliant les deux dimensions, puis tenir compte du nombre de bits utilisé par pixel.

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

> [!INDICATION]
> Répartir les bits entre les trois composantes. Compter ensuite les mots binaires différents que l’on peut écrire avec le nombre de bits d’une seule composante.

#### Solution

Le codage RVB usuel répartit les 24 bits du pixel à parts égales entre les trois composantes rouge, verte et bleue. Chaque composante a donc **8 bits**. Un mot de 8 bits possède $2^8$ configurations, soit **256 niveaux d’intensité par couleur**, de 0 à 255.

> [!METHODE]
> Avec deux bits, on peut écrire 00, 01, 10 ou 11. Chaque bit supplémentaire double le nombre de configurations. Le même raisonnement s’applique à chaque composante du codage RVB.

### Q1.14

> [!INDICATION]
> Exprimer la durée en secondes pour obtenir le nombre d’images. Partir du nombre de bits par image trouvé à la Q1.12.

> [!INDICATION]
> Appliquer le facteur de compression, puis convertir les bits en octets. Utiliser la convention de l’énoncé pour passer des octets aux Go.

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

Après compression et passage aux octets, on dispose de 16 796 160 000 octets. La division par 1 073 741 824 octets par Go donne la taille annoncée.

> [!PIEGE]
> Le facteur 20 réduit la taille des données pour le même nombre d’images. Conserver les bits jusqu’à la conversion en octets et utiliser 1 024 à chaque changement de préfixe comme le demande le sujet.

### Q1.15

> [!INDICATION]
> Chercher le plus grand entier pour lequel la taille totale des vidéos reste dans la limite de la carte.

#### Solution

Le nombre de vidéos complètes est la partie entière du rapport entre la capacité de la carte et la taille d’une vidéo.

$$
\frac{64\,\mathrm{Go}}{15{,}6\,\mathrm{Go}}\simeq4{,}10
$$

**La carte peut stocker quatre parcours complets.** Ils occupent 62,4 Go. Il reste 1,6 Go, moins que la taille d’une cinquième vidéo.

### Q1.16

> [!INDICATION]
> Calculer d’abord l’espace libre. Comparer les tailles des vidéos de 30 minutes pour associer chaque débit à un mode, puis lire le code de ce mode sur la figure 12. Utiliser les unités pour choisir l’opération qui donne une durée en minutes.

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

Avec `calcul_duree(64, 48.4, 1)`, il reste 15,6 Go. Le débit Full HD donne une durée d’environ 30 minutes. Si la carte est pleine, la soustraction initiale donne zéro et la fonction renvoie une durée nulle.

> [!METHODE]
> Les unités contrôlent l’opération finale. Diviser des Go par des Go par minute donne des minutes. On conserve une durée décimale, utile pour l’affichage en temps réel.

## Partie 2 — Sciences physiques

## Exercice A — Un brin en matière synthétique

**Rappel de cours.** Pour un petit angle exprimé en radians, on peut approcher $\tan\theta$ par $\theta$. L’incertitude-type d’une mesure s’exprime dans la même unité que la grandeur. En divisant par la grandeur elle-même, on obtient une incertitude relative sans unité.

### Q1

> [!INDICATION]
> Tracer le triangle qui joint le brin au centre et à un bord de la tache. Pour l’angle demandé, identifier le côté opposé et le côté adjacent.

#### Solution

Dans le triangle rectangle formé par l’axe optique, l’écran et le rayon passant par le bord de la tache centrale, le côté opposé à $\theta$ est la demi-largeur $L/2$ et le côté adjacent est $D$. Ainsi

$$
\tan\theta=\frac{L}{2D}
$$

Dans l’approximation des petits angles, **$\theta\simeq L/(2D)$**, en radians.

### Q2

> [!INDICATION]
> Écrire les deux expressions du même demi-angle. Isoler ensuite le diamètre dans l’égalité obtenue.

#### Solution

L’énoncé donne $\theta=\lambda/a$. En l’identifiant à l’expression de Q1 dans l’approximation des petits angles, il vient

$$
\frac{\lambda}{a}=\frac{L}{2D}
$$

$$
\boxed{a=\frac{2D\lambda}{L}}
$$

> [!METHODE]
> À distance $D$ et longueur d’onde $\lambda$ fixées, la largeur de la tache est inversement proportionnelle au diamètre du brin. Ce sens de variation permet de contrôler l’isolement de $a$.

### Q3

> [!INDICATION]
> Sur le profil d’intensité, chercher le premier minimum de part et d’autre du sommet central. Utiliser les deux abscisses pour former une largeur et la reporter dans la relation précédente.

#### Solution

Les deux premiers minima qui encadrent le maximum central de la figure 2 du PDF se trouvent vers $-6\times10^{-3}$ m et $+6\times10^{-3}$ m. Leur différence donne **$L\simeq 1{,}2\times10^{-2}$ m**. Avec la relation de Q2,

$$
a\simeq\frac{2\times1{,}7\times6{,}5\times10^{-7}}{1{,}2\times10^{-2}}\,\mathrm m
$$

$$
\boxed{a\simeq1{,}8\times10^{-4}\,\mathrm m}
$$

> [!PIEGE]
> La figure trace une intensité en fonction d’une position $x$. La largeur s’obtient horizontalement entre les deux premiers minima qui délimitent la tache centrale. La distance du centre à un seul minimum vaut la demi-largeur.

### Q4

> [!INDICATION]
> Former d’abord le rapport entre l’incertitude-type sur la largeur et la largeur. Garder des chiffres intermédiaires du calcul du diamètre.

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

Le rapport $u(L)/L$ vaut environ 8,3 %. Celui de la longueur d’onde, $u(\lambda)/\lambda$, vaut environ 1,5 %. L’expression fournie pour la question retient le premier rapport pour estimer l’incertitude sur $a$.

### Q5

> [!INDICATION]
> Prendre la valeur absolue de la différence entre les deux diamètres. Pour juger son importance, utiliser l’incertitude-type comme échelle de comparaison.

#### Solution

On prend le diamètre $a_{\mathrm{ref}}$ du brin naturel comme valeur de référence. Avec les valeurs de calcul avant arrondi, l’écart normalisé vaut

$$
z=\frac{\lvert a-a_{\mathrm{ref}}\rvert}{u(a)}
$$

$$
z\simeq0{,}9
$$

L’écart représente moins d’une incertitude-type. **Le diamètre mesuré du brin synthétique est compatible avec le diamètre de référence de $1{,}7\times10^{-4}$ m.**

> [!METHODE]
> Lorsque l’incertitude sur la référence est négligée, un écart normalisé inférieur à 2 est couramment considéré comme compatible avec la mesure. Ici l’écart est même inférieur à une incertitude-type.

## Exercice B — Le destin funeste de la planète Kepler-1658b

**Rappel de cours.** Dans la base de Frenet, la composante tangentielle de l’accélération décrit la variation de la norme de la vitesse. La composante normale décrit la variation de sa direction. L’exercice passe d’une orbite considérée comme circulaire pendant une révolution à une succession d’orbites quasi circulaires sur une longue durée.

### Q1

> [!INDICATION]
> Choisir un point sur le cercle et un sens de parcours. Construire les deux directions de Frenet avec la tangente locale et le rayon qui passe par ce point.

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

> [!INDICATION]
> Écrire d’abord la force avec les deux masses et la distance. Identifier son sens sur le schéma de Q1, puis appliquer la deuxième loi de Newton à la planète seule.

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

> [!PIEGE]
> La masse de la planète intervient dans la force de gravitation et dans le terme d’inertie de Newton. Leur facteur commun $m_P$ se simplifie. La masse de l’étoile fixe l’accélération gravitationnelle à distance donnée.

### Q3

> [!INDICATION]
> Écrire les deux composantes de l’accélération de Frenet. Comparer chacune avec la composante correspondante dans le résultat de Q2.

> [!INDICATION]
> Utiliser la projection tangentielle pour caractériser l’évolution de la vitesse. Exploiter ensuite la projection normale pour obtenir sa valeur.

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

> [!METHODE]
> La norme de la vitesse est constante dans le mouvement circulaire uniforme. Sa direction change, ce que décrit la composante normale de l’accélération.

### Q4

> [!INDICATION]
> Exprimer la longueur parcourue au bout d’une révolution. Utiliser cette distance et la période pour obtenir une autre expression de la vitesse.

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

> [!INDICATION]
> Convertir la période en secondes et isoler le rayon. Pour comparer à l’article, exprimer les deux résultats dans la même unité.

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

Le produit $Gm_E$ s’exprime en $\mathrm{m^3\,s^{-2}}$. La multiplication par $T^2$ donne des mètres cubes. Ce contrôle confirme que le résultat de la racine cubique est en mètres avant la conversion en kilomètres.

### Q6

> [!INDICATION]
> Calculer la fraction d’une année terrestre que représente une révolution. Appliquer cette fraction à la diminution indiquée sur un an.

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

> [!INDICATION]
> Exprimer la baisse et la période en secondes, puis former un rapport. Évaluer ce qu’il représente si on cumule quelques révolutions.

#### Solution

Dans la même unité, la diminution relative pour une révolution vaut

$$
\frac{\Delta T}{T}\simeq\frac{1{,}38\times10^{-3}}{332\,640}
$$

$$
\frac{\Delta T}{T}\simeq4{,}1\times10^{-9}
$$

**La variation cumulée sur un faible nombre de révolutions est négligeable devant $T$.** La période peut être considérée constante sur cette durée.

> [!METHODE]
> Le rapport de deux durées n’a pas d’unité. Si la baisse par révolution est très petite, quelques révolutions ne changent pratiquement pas la période. Cette approximation s’apprécie sur la durée de l’étude.

### Q8

> [!INDICATION]
> Utiliser la relation de Q4 comme une succession de deux fonctions croissantes pour des grandeurs positives. Suivre l’effet d’une variation de la période jusqu’au rayon.

#### Solution

Dans la relation de Q4, $r^3$ est proportionnel à $T^2$ avec un coefficient positif. Quand $T$ diminue, $T^2$ diminue puisque $T>0$. La racine cubique est croissante, donc **le rayon de l’orbite diminue légèrement à chaque révolution**.

### Q9

> [!INDICATION]
> Évaluer la diminution totale de la période entre 2023 et l’impact prévu. Exprimer cette différence et la diminution annuelle avec la même unité de période.

> [!INDICATION]
> Exprimer la période comme une fonction affine du temps écoulé depuis 2023. S’aider du sens de variation de la période pour choisir le signe de la pente.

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

On trouve environ 2,5 millions d’années sous l’hypothèse d’une diminution annuelle constante. Arrondie au million d’années le plus proche, la durée vaut **trois millions d’années**, comme dans la prévision.

> [!PIEGE]
> Les 1,38 ms de Q6 correspondent à une révolution dont la durée est voisine de celle de 2023. Le nombre de révolutions par an évolue quand la période change. Le modèle de Q9 impose la constance de la diminution **par an**.

## Bilan

- **Énergie et autonomie.** Séparer les phases de puissance différente, puis comparer la dépense à l’énergie utilisable avec la réserve prescrite. Dans ce sujet, la marge se calcule en gardant les décimales de Q1.1 et de Q1.5. Revoir la distinction entre watt et wattheure.
- **Statique et dynamique.** Choisir le point de calcul des moments pour annuler le moment d’une force connue. Pour une translation, la somme des forces dans la direction du mouvement détermine l’accélération. Les plateaux de Q1.11 se vérifient avec la poussée totale des deux hélices.
- **Données numériques.** Enchaîner pixels, bits par image, cadence puis durée. Dans un calcul de capacité de stockage, prendre le nombre entier de fichiers complets. Dans le calcul de durée restante, diviser la taille libre par le débit du mode choisi.
- **Diffraction.** Lire la largeur entre les deux bords de la tache centrale. Garder des chiffres intermédiaires jusqu’au calcul d’incertitude, puis comparer les valeurs sur une échelle adaptée avec l’écart normalisé.
- **Orbite.** Projeter dans la base de Frenet pour démontrer l’uniformité et obtenir la relation période–rayon. Pour une variation lente, comparer la baisse à la période sur un tour, puis exploiter le taux annuel pour l’évolution sur des millions d’années.
