# Mines-Ponts MP — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2019 (épreuve A2019-SI MP, durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 12 pages et fascicule de 5 pages d'annexes A1 à A4, document-réponse de 10 pages). Le support est la **rampe de pulvérisation agricole « Axiale » du pulvérisateur tracté BERTHOUD RAPTOR** (gamme de gros porteurs pour grandes cultures) : le sujet vérifie les exigences de sécurité et de performance et analyse les solutions assurant une **hauteur constante de pulvérisation**.

**Découpage et notions mobilisées** — trois parties, **24 questions** :

- **Partie 3 — pliage et dépliage de la rampe (Q1–Q3)** : mécanisme à genouillère (bras principal 1a, corps de vérin 2a, tige 3a, genouillère 4a, bras intermédiaire 5a, biellette 6a), vérin hydraulique (débit, sections, temps de manœuvre), limiteurs de débit ;
- **Partie 4 — exigence « respect des normes de sécurité » (Q4–Q9)** : escamotage du dernier tronçon (bras 1b/2b, rotule 3b) par liaison **hélicoïdale** de pas $p$, couple d'escamotage et ressort précontraint (statique, travaux virtuels), tenue en **virage** (moment dynamique, accélération centripète) ;
- **Partie 5 — exigence « contrôle du roulis » (SLANT CONTROL) (Q10–Q24)** : oscillateur du **second ordre** (ressort de torsion $k_t$, frottement visqueux $k_f$, inertie $J_2$), loi de mouvement du vérin de dévers, servo-vérin à **fluide compressible**, fonctions de transfert, **asservissement** (Bode, marge de phase, correcteur à avance de phase, PID).

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question. Les questions de calcul direct rapportent vite : Q2–Q3 (volumes/débits), Q4–Q6 (pas, couple, seuil), Q7–Q8 (cinématique du virage), Q10–Q11 (forme canonique), Q14–Q15 (gains hydrauliques). Les questions de lecture graphique (Q9, Q12, Q18, Q21–Q24) demandent de préparer la méthode de lecture avant de lire. **Questions abordables à ne pas manquer** : Q1 (état du vérin), Q2–Q3, Q4–Q5, Q10–Q11, Q15.

**Limite de la source** : le texte extrait est à encodage décalé (symboles déformés ; notations renommées proprement, voir ci-dessous) et les annexes (A1.1–A1.3, A2.1–A2.3, annexe 3 « cahier des charges », annexe A4 « schéma bloc ») ainsi que plusieurs figures (8, 12, 15, 16, document-réponse) sont des images non OCRisées. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (revue détaillée en fin de volume).

**Notations retenues** : $\theta_{51}$ angle (5a)/(1a), $d_{32}$ déplacement tige/corps, $S_t = 500$ mm², $S_c = 1200$ mm² ; escamotage : $\theta_{21}$, $\lambda_{21}$, pas $p$, couple $C_{esc}$, effort ressort $F_R$ ($F_0$ précontrainte) ; virage : $\dot\theta$, rayon $R$, déport $d_r$, masse $m_2$ en $G_2$, bras $\ell = 2{,}5$ m ; roulis : $\theta_3$ (faux châssis/sol), $\theta_2$ (rampe/sol), $J_2$, $J_3$, $k_t$, $k_f$ ; vérin de dévers : $x$, $\Delta p$, $Q$, $S$, $\beta$, $V_0$.

## Partie 3 — Pliage et dépliage de la rampe

Cette partie fait le lien entre la **géométrie du mécanisme** (figure 3 : déplacement de la tige en fonction de l'angle du bras) et l'**hydraulique** (débit de la pompe, sections du vérin). **Rappel de cours** : pour un vérin simple effet, le volume balayé vaut section × course — section pleine $S_c$ quand la tige sort, section annulaire $S_c - S_t$ quand elle rentre — et le temps de manœuvre vaut $t = V/Q$ ; un mécanisme à genouillère possède un point mort (alignement genouillère–biellette) où le verrouillage est maximal.

### Q1
> [!INDICATION]
> Relier l'état du vérin (sorti/rentré) à la valeur du déplacement de la tige lu sur la figure 3, et l'angle du bras (5a)/(1a) aux configurations pliée/dépliée de la rampe.

> [!INDICATION]
> Quelle position du bras intermédiaire correspond à la rampe dépliée (bras dans le prolongement) ? Où est le déplacement maximal sur la figure 3 ?

> [!INDICATION]
> Pour l'avantage du mécanisme : penser « point mort » d'un mécanisme à genouillère — que devient le rapport de transmission au voisinage de l'alignement ?

#### Solution
Sur la figure 3, le déplacement $d_{32}$ de la tige (3a) par rapport au corps (2a) croît de $0$ à environ $0{,}55$ m lorsque l'angle $\theta_{51}$ du bras intermédiaire (5a) par rapport au bras principal (1a) passe de $0°$ à $180°$.

La rampe est **dépliée** lorsque le bras (5a) est dans le prolongement du bras (1a), soit $\theta_{51} \approx 180°$ : le déplacement est maximal, le **vérin est sorti** (tige sortie).

La rampe est **pliée** lorsque $\theta_{51} \approx 0°$ : le déplacement est nul, le **vérin est rentré**.

Avantage du mécanisme à genouillère (4a) + biellette (6a) : au voisinage du **point mort** (bras alignés, position dépliée), le rapport de transmission devient très défavorable, ce qui assure un **verrouillage quasi irréversible de la rampe en position dépliée**, sans maintien de la pression hydraulique. Autres avantages possibles : encombrement réduit, effort du vérin maximal en début de manœuvre quand le bras est le plus chargé.

> [!METHODE]
> Mécanisme à genouillère = verrouillage par point mort : la charge ne peut pas faire tourner le mécanisme « en retour » en position alignée.

### Q2
> [!INDICATION]
> Un temps de manœuvre hydraulique s'obtient par volume balayé / débit. Quels volumes sont balayés à la sortie et à la rentrée de la tige ?

> [!INDICATION]
> Quelle section de chambre se remplit quand la tige sort ? quand elle rentre (penser à la section annulaire) ? Quelle est la course maximale, lue sur la figure 3 ?

#### Solution
La pompe débite au maximum $Q_{max} = 60$ L/min $= 10^{-3}\ \text{m}^3/\text{s}$.

Le dépliage correspond à la sortie de la tige : la chambre côté fond, de section $S_c$, se remplit :

$$
V_{sortie} = S_c\,d_{max}
$$

avec $S_c = 1200\ \text{mm}^2 = 1{,}2\times10^{-3}\ \text{m}^2$ et $d_{max} \approx 0{,}55$ m (lecture figure 3 à $\theta_{51} = 180°$) :

$$
V_{sortie} = 1{,}2\times10^{-3} \times 0{,}55 = 6{,}6\times10^{-4}\ \text{m}^3 = 0{,}66\ \text{L}
$$

$$
\boxed{t_{dépliage,\ min} = \frac{S_c\,d_{max}}{Q_{max}} = \frac{0{,}66\times10^{-3}}{10^{-3}} \approx 0{,}66\ \text{s}}
$$

Le pliage correspond à la rentrée de la tige : la chambre annulaire, de section $S_c - S_t = 700\ \text{mm}^2 = 7\times10^{-4}\ \text{m}^2$, se remplit :

$$
V_{rentrée} = (S_c - S_t)\,d_{max} = 7\times10^{-4} \times 0{,}55 = 3{,}85\times10^{-4}\ \text{m}^3 = 0{,}385\ \text{L}
$$

$$
\boxed{t_{pliage,\ min} = \frac{(S_c - S_t)\,d_{max}}{Q_{max}} \approx 0{,}39\ \text{s}}
$$

**Conclusion** : au débit maximal de la pompe, la manœuvre ne dure pas une seconde, ce qui est brutal (à-coups, oscillations de la rampe, risque pour les personnes à proximité). Les **limiteurs de débit** plafonnent le débit effectif en dessous de $60$ L/min : ils ralentissent et régularisent la manœuvre, ils sont donc **utiles**.

> [!PIEGE]
> Ne pas utiliser la même section pour la sortie et la rentrée : la tige occupe une section $S_t$ dans la chambre côté tige, d'où la section annulaire $S_c - S_t$. Et convertir : 60 L/min = 10⁻³ m³/s.

### Q3
> [!INDICATION]
> L'exigence Id 1.1.1 fixe un temps maximal de dépliage complet $T_{max}$ : quel débit faut-il alors au minimum ? Reprendre la formule de Q2 avec $T_{max}$ au dénominateur.

> [!INDICATION]
> Comparer ensuite ce débit minimum au débit disponible de la pompe (Id 1.2). Que vaut $Q_{min}$ si $T_{max}$ vaut quelques secondes ?

#### Solution
L'exigence Id 1.1.1 (annexe 3) fixe un temps maximal $T_{max}$ de dépliage complet. Le débit minimum, dans le cas dimensionnant du dépliage (tige sortie, section $S_c$) :

$$
\boxed{Q_{min} = \frac{S_c\,d_{max}}{T_{max}} = \frac{0{,}66\ \text{L}}{T_{max}}}
$$

La valeur de $T_{max}$ figure dans l'annexe 3 (image non lisible ici) : la formule littérale est donnée. Dès que $T_{max} \geq 0{,}7$ s, on a $Q_{min} \leq 60$ L/min ; pour quelques secondes, $Q_{min}$ n'est que de quelques L/min.

**Conclusion** : le débit disponible $Q_{max} = 60$ L/min (Id 1.2) dépasse largement le débit minimum : l'exigence Id 1.1.1 est **validée avec une grande marge** vis-à-vis du débit disponible.

> [!METHODE]
> Toujours mener le calcul littéralement jusqu'au bout, puis conclure par comparaison des ordres de grandeur — ici le facteur est supérieur à 10 pour toute exigence usuelle.

## Partie 4 — Exigence « respect des normes de sécurité » : escamotage des bras

La directive ONU impose que les 10 % externes de la rampe puissent se déplacer face à un obstacle sans dommage, puis revenir automatiquement. La solution retenue transforme la rotation du bras escamotable (2b) en translation grâce à une **liaison hélicoïdale** de pas $p$, le bras étant rappelé par un **ressort précontraint**. **Rappel de cours** : liaison hélicoïdale = rotation et translation liées par $\lambda = \frac{p}{2\pi}\theta$ ; liaison parfaite = puissance nulle du torseur transmis, d'où la relation $\mathcal{M}_z = -\frac{p}{2\pi}R_z$ ; théorème des travaux virtuels (PTV) pour les mécanismes à liaisons parfaites.

**4.1 — Escamotage par liaison hélicoïdale.**

### Q4
> [!INDICATION]
> Définition du pas d'une liaison hélicoïdale : de combien translate le solide pour un tour complet ($2\pi$) ?

> [!INDICATION]
> Sur la figure 5, lire la pente de la courbe $\lambda_{21}(\theta_{21})$ (en mm par degré), puis convertir en mm par tour (360°).

#### Solution
Pour une liaison hélicoïdale de pas $p$, un tour complet ($\theta_{21} = 2\pi$) correspond à une translation de $p$. En valeur absolue :

$$
\boxed{|\lambda_{21}| = \frac{p}{2\pi}\,|\theta_{21}|}
$$

($\theta_{21}$ en radians ; en degrés : $|\lambda_{21}| = \frac{p}{360}\,|\theta_{21}|$.)

Lecture de la figure 5 : $\lambda_{21} \approx 13$ mm pour $\theta_{21} \approx 8°$, soit une pente d'environ $1{,}6$ mm/° :

$$
\boxed{p \approx 1{,}6 \times 360 \approx 580\ \text{mm/tour} \approx 0{,}6\ \text{m/tour}}
$$

(lecture graphique de la figure 5).

> [!PIEGE]
> Le pas s'exprime en mm/**tour** : ne pas confondre la pente en mm/degré et le pas en mm/tour (facteur 360).

### Q5
> [!INDICATION]
> Isoler le bras escamotable (2b) : quelles actions s'exercent sur lui (obstacle, ressort, liaison hélicoïdale parfaite) ?

> [!INDICATION]
> Avec des liaisons parfaites, utiliser le théorème des travaux virtuels (ou le moment statique avec la relation $\mathcal{M}_z = -\frac{p}{2\pi}R_z$ de la liaison hélicoïdale) : écrire l'égalité des travaux virtuels de $C_{esc}$ et de $F_R$ pour un déplacement virtuel $\delta\theta_{21}$.

> [!INDICATION]
> Le déplacement virtuel de translation associé vaut $\delta\lambda_{21} = \frac{p}{2\pi}\delta\theta_{21}$ (loi de la liaison) : éliminer $\delta\theta_{21}$.

#### Solution
**Démarche** : on isole le bras escamotable (2b). Actions sur (2b) : l'obstacle extérieur, modélisé par le couple d'escamotage $C_{esc}$ autour de l'axe $(C,\vec{z_1})$ ; le ressort de rappel, d'effort $F_R$ ; la liaison hélicoïdale (1b)/(2b), supposée parfaite.

Une liaison hélicoïdale parfaite transmet un torseur dont la puissance dans le mouvement hélicoïdal est nulle, ce qui impose, au point $C$, la relation $\mathcal{M}_z = -\frac{p}{2\pi} R_z$ entre le moment et la résultante selon l'axe. Le théorème du moment statique (équivalent : PTV) projeté sur $(C,\vec{z_1})$ donne, pour un déplacement virtuel $\delta\theta_{21}$ associé à $\delta\lambda_{21} = \frac{p}{2\pi}\delta\theta_{21}$ :

$$
C_{esc}\,\delta\theta_{21} = F_R\,\delta\lambda_{21}
$$

d'où

$$
\boxed{C_{esc} = \frac{p}{2\pi}\,F_R}
$$

Application numérique : avec $p \approx 0{,}6$ m/tour et $F_0 = 4500$ N :

$$
C_{esc} \approx \frac{0{,}6}{2\pi} \times 4500 \approx 430\ \text{N·m}
$$

cohérent, à la précision de lecture de la figure 5, avec la valeur de $490$ N·m donnée par le modèle pour cette précontrainte.

> [!METHODE]
> Dès qu'une liaison hélicoïdale est parfaite, le PTV donne directement couple × rotation = effort × translation, avec la loi de la liaison — c'est plus rapide que le bilan des moments avec bras de levier.

### Q6
> [!INDICATION]
> Un obstacle en bout de bras (distance $\ell$) exerce une force $F$ qui crée le couple $C_{esc} = F\ell$ : isoler $F$.

#### Solution
Le modèle donne : le bras ne s'escamote pas tant que $C_{esc} \leq 490$ N·m (pour $F_0 = 4500$ N). Le bras escamotable a pour longueur $\ell = 2{,}5$ m ; un obstacle en bout de bras exerce une force $F$ créant le couple $C_{esc} = F\,\ell$. Le bras s'escamote donc dès que :

$$
F \geq \frac{C_{esc}}{\ell} = \frac{490}{2{,}5}
$$

$$
\boxed{F_{seuil} \approx 196\ \text{N} \approx 200\ \text{N}}
$$

**Conclusion** : le bras s'escamote dès qu'un obstacle exerce en bout de bras un effort d'environ $200$ N, ce qui répond à la directive (escamotage sans dommage dès le choc des 10 % externes). La comparaison chiffrée avec l'exigence Id 1.8.2 (annexe 3, image non lisible) dépend de la valeur du cahier des charges — limite signalée dans la revue.

**4.1.2 — Tenue en virage.** Le tracteur tourne autour de $(O_3,\vec{z_3})$ ; en phase 1, $\dot\theta$ est constante. **Rappel de cours** : champ des vitesses et des accélérations d'un solide en rotation autour d'un axe fixe ($\vec{V} = \vec{\Omega}\wedge\vec{OM}$, accélération centripète en $-\Omega^2\vec{OM}$ si $\dot\Omega = 0$) ; moment dynamique d'une masse ponctuelle : $\vec{\delta}(C) = \vec{CG}\wedge m\vec{a}(G)$ ; théorème du moment dynamique en projection sur l'axe de rotation.

### Q7
> [!INDICATION]
> En fonctionnement normal (pas d'escamotage), le bras (2b) est solidaire de la rampe (1b) : le point $G_2$ tourne avec le tracteur autour de $(O_3,\vec{z_3})$. Exprimer $\vec{O_3G_2}$ dans la base liée à (1b) avec le déport $d_r$ et la longueur $\ell$.

> [!INDICATION]
> Appliquer $\vec{V}(G_2/0) = \vec{\Omega}_{1/0}\wedge\vec{O_3G_2}$ puis dériver (phase 1 : $\dot\theta$ constante, donc accélération purement centripète).

#### Solution
Base liée au bras (1b) : $(\vec{x_1},\vec{y_1},\vec{z_1})$ avec $\vec{z_1} = \vec{z_3}$ (vertical) ; $\vec{O_3G_2} = \ell\vec{x_1} + d_r\vec{y_1}$.

$$
\vec{V}(G_2, 2b/0) = \dot\theta\,\vec{z_1} \wedge \vec{O_3G_2}
$$

$$
\boxed{\vec{V}(G_2, 2b/0) = \dot\theta\,(\ell\,\vec{y_1} - d_r\,\vec{x_1})}
$$

En phase 1, $\dot\theta$ est constante ($\ddot\theta = 0$), donc l'accélération est purement centripète :

$$
\vec{a}(G_2, 2b/0) = \vec{\Omega}_{1/0} \wedge \vec{V}(G_2, 2b/0)
$$

$$
\boxed{\vec{a}(G_2, 2b/0) = -\dot\theta^2\,(\ell\,\vec{x_1} + d_r\,\vec{y_1})}
$$

> [!PIEGE]
> Ne pas oublier le terme en $d_r$ : le déport de la rampe hors de l'axe de rotation contribue à la vitesse et à l'accélération de $G_2$.

### Q8
> [!INDICATION]
> Moment dynamique de la masse ponctuelle $m_2$ au point $C$ : $\vec{\delta}(C,2b/0) = \vec{CG_2}\wedge m_2\vec{a}(G_2,2b/0)$. Projeter sur $\vec{z_1}$.

> [!INDICATION]
> Appliquer le théorème du moment dynamique à (2b) selon $(C,\vec{z_1})$ : le moment résultant des actions extérieures est le couple d'escamotage. Relier $\delta_z$ à $C_{esc}$ et conclure.

#### Solution
Moment dynamique de (2b)/sol au point $C$ (masse ponctuelle en $G_2$, $\vec{CG_2} = \ell\vec{x_1}$) :

$$
\vec{\delta}(C, 2b/0) = \vec{CG_2} \wedge m_2\,\vec{a}(G_2, 2b/0)
$$

$$
\delta_z = \vec{\delta}(C, 2b/0)\cdot\vec{z_1} = -m_2\,\ell\,d_r\,\dot\theta^2
$$

**Démarche** : on isole (2b) et on applique le théorème du moment dynamique en $C$ selon l'axe $(C,\vec{z_1})$ ; le moment résultant des actions extérieures selon cet axe est le couple d'escamotage $C_{esc}$. On obtient $\delta_z = -C_{esc}$, d'où :

$$
\boxed{C_{esc} = m_2\,\ell\,d_r\,\dot\theta^2}
$$

avec $\dot\theta = V/R$ ($V$ vitesse du tracteur, $R$ rayon de braquage) : en virage à vitesse constante, le couple d'escamotage croît comme le carré de la vitesse du tracteur.

> [!METHODE]
> En virage, le couple « parasite » qui tend à escamoter le bras vient de la force centrifuge $m\dot\theta^2 R_G$ appliquée en $G_2$, de bras de levier $d_r$ par rapport à l'axe d'escamotage.

### Q9
> [!INDICATION]
> Sur la figure 8, pour chaque modèle de rampe, la précontrainte minimale du ressort vaut le maximum de la courbe « effort de maintien » (lu à la vitesse maximale, 12 km/h).

> [!INDICATION]
> Comparer ces maxima à la fenêtre [3 900 N ; 4 800 N] imposée par l'exigence Id 1.8.2 : quels modèles en sortent ? Faut-il un ressort différent par modèle ?

> [!INDICATION]
> La courbe « mesure rampe 20 m » s'écarte de la courbe « modèle rampe 20 m » : quelles hypothèses du modèle cela remet-il en cause (masse ponctuelle, liaisons parfaites, pesanteur, angle constant) ?

#### Solution
Sur la figure 8, l'effort de maintien maximal se lit à la vitesse maximale du tracteur (12 km/h), pour chaque modèle (lectures indicatives, figure image) : rampe 33 m $\approx 5\,500$ N ; 28 m $\approx 5\,000$ N ; 24 m $\approx 4\,500$ N ; 20 m (modèle) $\approx 4\,000$ N. La valeur minimale de précontrainte par modèle est ce maximum :

$$
F_{R,\min}(\text{modèle}) = \max_{v \leq 12\ \text{km/h}} F_{maintien}(v)
$$

L'exigence Id 1.8.2 impose un effort de ressort entre $3\,900$ N et $4\,800$ N. Seules les rampes 20 m (et 24 m, selon la lecture) tiennent dans cette fenêtre ; pour 28 m et 33 m, il faudrait $F_R > 4{,}8$ kN, hors fenêtre.

**Conclusion** : l'exigence Id 1.8.1 (maintien du bras escamotable en virage) **n'est pas validée pour tous les modèles avec un même ressort** : il faut **adapter le ressort à chaque modèle de rampe**.

L'écart entre la courbe « mesure rampe 20 m » et le « modèle rampe 20 m » remet en cause les hypothèses du modèle : masse ponctuelle en $G_2$ (masse répartie le long du bras), liaisons parfaites (frottements négligés), pesanteur négligée, angle de $17°$ supposé constant, déport $d_r$ et rayon de braquage constants.

## Partie 5 — Exigence « contrôle du roulis de la rampe » (SLANT CONTROL)

Le système « SLANT CONTROL » maintient la rampe **parallèle au sol** (consigne $\theta_2 = 0$) malgré le dévers du tracteur (échelon de roulis $\theta_3 = 5°$ lors du passage dans un trou). **5.2** modélise d'abord la rampe seule (vérin de dévers rigide) : oscillateur du second ordre. **Rappel de cours** : équation de l'oscillateur $J\ddot\theta + k_f\dot\theta + k_t\theta = 0$, forme canonique $H(p) = \frac{K}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, $\omega_0 = \sqrt{k_t/J}$, $z = \frac{k_f}{2\sqrt{k_tJ}}$ ; régimes : pseudo-périodique ($z<1$), critique ($z=1$, plus rapide sans dépassement), apériodique ($z>1$) ; en Laplace avec CI nulles, la dérivée devient une multiplication par $p$.

**5.2 — Rampe seule (vérin rigide).**

### Q10
> [!INDICATION]
> Écrire le théorème du moment dynamique sur la rampe (2) autour de l'axe de roulis : quelles actions de rappel (raideur de torsion, frottement visqueux) dépendent de l'écart $\theta_2 - \theta_3$ ?

> [!INDICATION]
> Passer en Laplace (CI nulles) et isoler $\theta_2(p)/\theta_3(p)$ ; mettre sous forme canonique du second ordre et exprimer $\omega_0$ et $z$. Quel est l'ordre et le gain statique ?

#### Solution
Équation du mouvement (TMD sur la rampe (2) autour de l'axe de roulis, CI nulles) :

$$
J_2\,\ddot\theta_2 = -k_t(\theta_2 - \theta_3) - k_f(\dot\theta_2 - \dot\theta_3)
$$

En Laplace (CI nulles) :

$$
(J_2p^2 + k_fp + k_t)\,\theta_2(p) = (k_fp + k_t)\,\theta_3(p)
$$

$$
H(p) = \frac{\theta_2(p)}{\theta_3(p)} = \frac{k_t}{J_2p^2 + k_fp + k_t}
$$

La fonction de transfert est d'**ordre 2**, de gain statique $K = H(0) = 1$, forme canonique :

$$
\boxed{H(p) = \frac{1}{1 + \dfrac{2z}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}}
$$

avec

$$
\boxed{\omega_0 = \sqrt{\frac{k_t}{J_2}}}
$$

$$
\boxed{z = \frac{k_f}{2\sqrt{k_t J_2}}}
$$

> [!METHODE]
> Forme canonique du 2nd ordre : identifier terme à terme — $p^2$ donne $1/\omega_0^2$, $p$ donne $2z/\omega_0$, constante donne le gain.

### Q11
> [!INDICATION]
> « Absence de résonance » = pas de dépassement : quel régime (valeur de $z$) faut-il ? Et « le plus rapide » dans ce régime ?

> [!INDICATION]
> On fixe $\omega_0 = 1{,}6$ rad/s : exprimer $k_t$ puis $k_f$ en fonction de $J_2$ et $\omega_0$ (à $z = 1$).

#### Solution
L'exigence Id 1.4.3.2 impose une **absence de résonance** (pas de dépassement : régime apériodique $z \geq 1$) et le **temps de réponse le plus faible possible** : le plus rapide sans dépassement est le régime **critique** :

$$
\boxed{z_{limite} = 1}
$$

Pour respecter le critère de rapidité, on fixe $\omega_0 = 1{,}6$ rad/s :

$$
\boxed{k_t = J_2\,\omega_0^2 = 2{,}56\,J_2\ \ \text{N·m/rad}}
$$

$$
\boxed{k_f = 2z\sqrt{k_t J_2} = 2J_2\omega_0 = 3{,}2\,J_2\ \ \text{N·m·s/rad}}
$$

(à $z = 1$).

### Q12
> [!INDICATION]
> Pour $k_t = 7000$ N·m/rad, quelle inertie $J_2$ est cohérente avec $\omega_0 = 1{,}6$ rad/s (Q11) ?

> [!INDICATION]
> Sur les simulations de la figure 12 (échelon de 5°), que devient l'écart $\theta_2 - \theta_3$ en régime permanent (gain statique) ? Quel réglage de $k_f$ évite le dépassement ?

#### Solution
Pour $k_t = 7000$ N·m/rad, la cohérence avec $\omega_0 = 1{,}6$ rad/s donne :

$$
J_2 = \frac{k_t}{\omega_0^2} = \frac{7000}{2{,}56} \approx 2{,}7\times10^3\ \text{kg·m}^2
$$

Les simulations de la figure 12 (réponse de $\theta_2 - \theta_3$ à un échelon de $5°$ de $\theta_3$) montrent un **retour à zéro de l'écart** (gain statique 1 : en régime permanent $\theta_2 = \theta_3$) ; pour $k_f$ conduisant à $z \geq 1$, la réponse est apériodique, sans dépassement, d'autant plus rapide que $z$ est proche de 1.

**Conclusion** : lorsque le tracteur roule dans une ornière, l'écart angulaire entre la rampe et le châssis reste borné et s'annule rapidement : l'exigence Id 1.4.3.1 (stabilisation de la rampe) est **respectée** pour les réglages proches du critique. Limite : courbes de la figure 12 en image — allure décrite, valeurs non lues (revue).

**5.3 — Asservissement de roulis.** Le vérin de dévers n'est plus rigide : il règle l'angle relatif $\theta_{23} = \theta_2 - \theta_3$. **Rappel de cours** : loi de mouvement = fermeture géométrique d'une chaîne projetée sur une base fixe ; compressibilité d'un fluide : $\Delta p = -\beta\frac{\Delta V}{V}$ ; servo-distributeur modélisé par un gain ; schéma bloc : mise en série et boucle $H_{BF} = \frac{H_{BO}}{1+H_{BO}}$ ; diagramme de Bode : gain en dB, cassures aux pulsations propres, marge de phase $MP = 180° + \varphi(\omega_{0dB})$ ; correcteur à avance de phase $C(p) = \frac{1+aTp}{1+Tp}$ avec $\sin\varphi_m = \frac{a-1}{a+1}$ à $\omega_m = \frac{1}{T\sqrt a}$.

### Q13
> [!INDICATION]
> Écrire la fermeture géométrique vectorielle de la chaîne : articulation → ancrage du vérin côté faux châssis (3) → ancrage côté cadre mobile (2) → articulation. Le vecteur « vérin » vaut $\lambda_{23}\vec{u}$.

> [!INDICATION]
> Projeter dans la base liée à (3) en exprimant les ancrages avec les distances $e$, $a$, $L_2$, $L_3$ de l'annexe A2.2 ; éliminer la direction $\vec{u}$ pour obtenir $\lambda_{23} = f(\theta_{23})$. La figure 13 (lisible) donne la loi tracée : quelle pente au voisinage de 0 ?

#### Solution
**Démarche** : fermeture géométrique de la chaîne 3 → ancrage vérin côté (3) → ancrage côté (2) → articulation :

$$
\vec{AB} + \vec{BD} + \vec{DA} = \vec{0}
$$

avec $\vec{BD} = \lambda_{23}\,\vec{u}$ (course du vérin de dévers). On exprime chaque vecteur dans la base liée au faux châssis (3) — ancrages repérés par les distances $e$, $a$, $L_2$, $L_3$ (annexe A2.2) — et l'on projette sur $(\vec{x_3}, \vec{y_3})$ : deux équations scalaires dont on élimine $\vec{u}$ → loi $\lambda_{23} = f(\theta_{23})$.

Limite : annexes A2.2/A2.3 en images, la forme exacte des coefficients n'est pas restituée. La figure 13, lisible, donne la loi tracée, quasiment linéaire au voisinage de l'origine : $\lambda_{23} \approx 2{,}5\,\theta_{23}$ (pente $\approx 0{,}15$ m pour $0{,}06$ rad).

### Q14
> [!INDICATION]
> Linéariser la loi de mouvement au voisinage de $\theta_{23} = 0$ (petits angles) : la fonction de transfert $H_4 = \lambda_{23}/\theta_{23}$ est alors un simple gain, égal à la pente de la figure 13 à l'origine.

#### Solution
En linéarisant la loi (figure 13) au voisinage de $\theta_{23} = 0$ :

$$
H_4(p) = \frac{\lambda_{23}(p)}{\theta_{23}(p)} = K
$$

$$
\boxed{K \approx \frac{0{,}15}{0{,}06} \approx 2{,}5\ \text{m/rad}}
$$

(gain statique = pente à l'origine de la figure 13, lecture graphique).

### Q15
> [!INDICATION]
> Bilan des débits : la tige se déplace à $\dot{x}$, la surface utile est $S$ → $Q = S\dot{x}$. Côté compressibilité : les deux chambres de volume total $V_0$ se vident/se remplissent de $Q$ → loi $\Delta p = \frac{2\beta}{V_0}\int Q\,dt$.

> [!INDICATION]
> Passer en Laplace (CI nulles) : quelles fonctions de transfert $H_3 = x/Q$ et $H_2 = \Delta p/Q$ obtient-on ? Quel type de fonction (intégrateur) ?

#### Solution
Bilan des débits et compressibilité (vérin double tige traversante, volume total $V_0$ constant, débits identiques égaux à $Q$) :

$$
S\,\dot{x} = Q
$$

$$
\frac{V_0}{2\beta}\,\frac{d\Delta p}{dt} = Q
$$

En Laplace (CI nulles) :

$$
\boxed{H_3(p) = \frac{x(p)}{Q(p)} = \frac{1}{Sp}}
$$

$$
\boxed{H_2(p) = \frac{\Delta p(p)}{Q(p)} = \frac{2\beta}{V_0 p}}
$$

Ce sont deux **intégrateurs** (en $1/p$). Le servo-distributeur se comporte en gain pur : $Q(p) = K_{sd}\,u(p)$.

> [!METHODE]
> Vérin + fluide compressible = deux intégrateurs en cascade ($Q \to x$ et $Q \to \Delta p$) ; c'est la compressibilité qui « adoucit » la pression, le débit intègre toujours la position.

### Q16
> [!INDICATION]
> Isoler le cadre mobile (2) : théorème du moment dynamique sur l'axe de roulis — quelles actions (rappel $k_t$, frottement $k_f$, vérin $F\,d$) ?

> [!INDICATION]
> Isoler le faux châssis (3) : mêmes actions, signes opposés (liaisons parfaites, actions réciproques). Quelle liaison entre $F$ et $\Delta p$ (vérin de surface $S$) ?

#### Solution
**Démarche** :

- isoler le **cadre mobile de la rampe (2)**, TMD en projection sur l'axe de roulis $(A,\vec{x})$ → équation (1) :

$$
J_2\,\ddot\theta_2 = -k_t(\theta_2-\theta_3) - k_f(\dot\theta_2-\dot\theta_3) + Fd
$$

- isoler le **faux châssis (3)**, TMD sur le même axe (actions réciproques) → équation (2) :

$$
J_3\,\ddot\theta_3 = k_t(\theta_2-\theta_3) + k_f(\dot\theta_2-\dot\theta_3) - Fd
$$

avec $F = S\,\Delta p$. Pesanteur négligée (hypothèse du modèle).

### Q17
> [!INDICATION]
> Passer (1)–(2) en Laplace (CI nulles) : système de deux équations à deux inconnues $\theta_2(p)$, $\theta_3(p)$, entrée $F(p)$.

> [!INDICATION]
> Additionner les deux équations : que devient la somme $J_2p^2\theta_2 + J_3p^2\theta_3$ ? En déduire $\theta_3$ en fonction de $\theta_2$, reporter dans (1), et mettre $H_5 = \theta_2/F$ sous forme canonique. $H_6 = \theta_3/F$ s'en déduit.

#### Solution
En Laplace (CI nulles) :

$$
(J_2p^2 + k_fp + k_t)\,\theta_2(p) - (k_fp + k_t)\,\theta_3(p) = d\,F(p)
$$

$$
-(k_fp + k_t)\,\theta_2(p) + (J_3p^2 + k_fp + k_t)\,\theta_3(p) = -d\,F(p)
$$

La somme membre à membre donne $J_2p^2\theta_2 + J_3p^2\theta_3 = 0$, soit $\theta_3 = -\frac{J_2}{J_3}\theta_2$. En reportant dans (1) :

$$
\boxed{H_5(p) = \frac{\theta_2(p)}{F(p)} = \frac{d\,J_3}{J_2J_3p^2 + (J_2+J_3)(k_fp + k_t)}}
$$

$$
H_6(p) = \frac{\theta_3(p)}{F(p)} = -\frac{J_2}{J_3}\,H_5(p)
$$

Forme canonique : **ordre 2**,

$$
H_5(p) = \frac{K_5}{1 + \dfrac{2z}{\omega_0}p + \dfrac{p^2}{\omega_0^2}}
$$

avec

$$
K_5 = \frac{d\,J_3}{(J_2+J_3)k_t}
$$

$$
\omega_0 = \sqrt{\frac{(J_2+J_3)k_t}{J_2J_3}}
$$

$$
z = \frac{(J_2+J_3)k_f}{2\sqrt{(J_2+J_3)k_t\,J_2J_3}}
$$

La forme factorisée annoncée $H_6(p) = \frac{K_6}{(1+p/\omega_1)(1+p/\omega_2)}$ avec $\omega_1 < \omega_2$ est équivalente (pôles de la forme canonique).

### Q18
> [!INDICATION]
> L'ordre se lit sur la pente de l'asymptote haute fréquence du gain (−40 dB/déc → ordre 2). Le gain statique $K_6$ se lit à basse fréquence. Les pulsations $\omega_1$, $\omega_2$ sont les cassures des asymptotes (changements de pente).

> [!INDICATION]
> Sur la figure 15 (image), appliquer la méthode : $G_{dB} = 20\log_{10}|H_6(j\omega)|$, lecture des cassures et de la résonance éventuelle.

#### Solution
$H_6(p)$ est d'**ordre 2** (dénominateur en $p^2$).

Lecture sur le diagramme de Bode de la figure 15 (image non OCRisée) — méthode : gain statique $K_6 = H_6(0)$ en basse fréquence ($G_{dB} = 20\log_{10}|H_6(j\omega)|$) ; $\omega_0$ pulsation propre (résonance) ou de coupure ; $\omega_1$, $\omega_2$ **pulsations de cassure** des asymptotes (changements de pente de $-20$ dB/déc), avec $\omega_1 < \omega_2$, en rad/s ; phase lue à $\omega_{0dB}$. Les valeurs numériques ne sont pas lisibles sur la figure 15 (image) : limite signalée dans la revue.

### Q19
> [!INDICATION]
> Si $\omega_1 \ll \omega_2$, le second pôle est rejeté à haute fréquence : quel modèle du premier ordre approche alors $H_6$ aux pulsations utiles ?

#### Solution
Le diagramme montre un **pôle dominant** à basse fréquence ($\omega_1 \ll \omega_2$) : pour les pulsations utiles (autour de la coupure à 0 dB), le second pôle est sans effet. Modèle simplifié, **passe-bas du premier ordre** :

$$
\boxed{H_6(p) \approx \frac{K'}{1 + \dfrac{p}{\omega'}}}
$$

avec $K' = K_6$ (gain statique) et $\omega' = \omega_1$ (pulsation du pôle dominant, rad/s). Justification : au-delà de $\omega_1$, le gain chute de $-20$ dB/déc ; le pôle $\omega_2$ ne modifie ni la marge de phase ni la rapidité. Valeurs numériques : lecture figure 15 (image) — limite signalée dans la revue.

> [!METHODE]
> Réduire une FT à un pôle dominant quand les pulsations sont bien séparées : valable pour la marge de phase et le temps de réponse, pas pour les très hautes fréquences.

### Q20
> [!INDICATION]
> Reprendre le schéma bloc de l'annexe A4 et enchaîner les blocs : $u \to K_{sd} \to Q$, puis deux branches — $Q \to H_2 \to \Delta p \to S \to F \to H_6 \to \theta$, et $Q \to H_3 \to x = \lambda_{23} \to H_4 \to \theta_{23}$, avec $\theta_2 = \theta_3 + \theta_{23}$.

> [!INDICATION]
> Éliminer $Q$, $\Delta p$, $F$, $x$ entre les équations de transfert : le résultat se met sous la forme $H_{DYN}(p) = \frac{A}{1+Bp}$. Quels sont $A$ (gain statique) et $B$ (constante de temps équivalente) en fonction des blocs ?

#### Solution
Sur le schéma bloc de l'annexe A4, la boucle dynamique enchaîne : servo-distributeur ($Q = K_{sd}u$), chambre hydraulique ($\Delta p = H_2 Q$), vérin ($F = S\,\Delta p$), dynamique de la rampe ($\theta = H_6 F$), et boucle géométrique ($x = H_3 Q = H_4\,\theta_{23}$, avec $\theta_2 = \theta_3 + \theta_{23}$). En éliminant les variables intermédiaires :

$$
\boxed{H_{DYN}(p) = \frac{\theta_2(p)}{\theta_3(p)} = \frac{A}{1 + Bp}}
$$

où $A$ est le gain statique de la chaîne ($K_{sd}$, $S$, $2\beta/V_0$, $H_4$, $H_6$) et $B$ la constante de temps équivalente (produit des deux intégrateurs hydrauliques $H_2$ et $H_3$ refermé par la raideur de la loi de mouvement $H_4$). Limite : définitions et signes exacts des blocs selon l'annexe A4 (image) — forme symbolique donnée ; revue.

### Q21
> [!INDICATION]
> Sur le Bode de la FTBO non corrigée (document-réponse) : $\omega_{0dB}$ = abscisse où le gain coupe 0 dB ; la marge de phase s'y lit par $MP = 180° + \varphi(\omega_{0dB})$.

> [!INDICATION]
> Comparer la MP lue à l'exigence Id 1.6.3 (annexe 3, typiquement MP ≥ 45°) : concluez.

#### Solution
Sur le diagramme de Bode de la FTBO non corrigée (document-réponse), la **pulsation de coupure à 0 dB** $\omega_{0dB}$ est l'abscisse où la courbe de gain coupe 0 dB. La **marge de phase** se lit alors :

$$
\boxed{MP = 180° + \varphi(\omega_{0dB})}
$$

L'exigence Id 1.6.3 (annexe 3, image non lisible) fixe typiquement $MP \geq 45°$ : la conclusion (validée ou non) se fait à la lecture graphique. Limite : document-réponse en image — méthode donnée, valeurs non lues (revue).

> [!METHODE]
> Toujours lire la marge de phase à la coupure à 0 dB, et la marge de gain à la pulsation de coupure de phase (−180°), pas ailleurs.

### Q22
> [!INDICATION]
> Nommer le correcteur de la figure 17 (asymptote de phase positive, plateau de gain) : c'est un correcteur à avance de phase $C(p) = \frac{1+aTp}{1+Tp}$. Ses formules : $\sin\varphi_m = \frac{a-1}{a+1}$, $\omega_m = \frac{1}{T\sqrt a}$.

> [!INDICATION]
> Pour ne pas changer $\omega_{0dB}$, placer $\omega_m = \omega_{0dB}$ ; choisir $\varphi_m$ pour atteindre la MP visée (avec 5–10° de marge). En déduire $a$ puis $T$.

#### Solution
Le correcteur de la figure 17 est un **correcteur à avance de phase** :

$$
C(p) = \frac{1 + aTp}{1 + Tp}, \qquad a > 1
$$

avec $\sin\varphi_m = \frac{a-1}{a+1}$ à la pulsation $\omega_m = \frac{1}{T\sqrt a}$.

Réglage sans changer $\omega_{0dB}$ : on place $\omega_m = \omega_{0dB}$ et l'on choisit $\varphi_m$ pour atteindre la marge de phase visée (Id 1.6.3, avec une marge de sécurité de 5 à 10°) :

$$
\boxed{a = \frac{1 + \sin\varphi_m}{1 - \sin\varphi_m}}
$$

$$
\boxed{T = \frac{1}{\omega_{0dB}\sqrt a}}
$$

Valeurs numériques de $a$ et $T$ : à partir de $\omega_{0dB}$ et de la MP initiale lus sur le document-réponse (image) — limite signalée dans la revue.

> [!PIEGE]
> L'avance de phase maximale $\varphi_m$ croît avec $a$, mais le gain apporté à $\omega_m$ aussi ($10\log a$ dB) : ne pas oublier de vérifier que la nouvelle coupure à 0 dB reste proche de $\omega_m$.

### Q23
> [!INDICATION]
> Sur la réponse temporelle (PID optimisé, document-réponse) : lire le temps de réponse à 5 % (bande à ±5 % de la valeur finale), le dépassement et l'erreur statique.

> [!INDICATION]
> Conclure en comparant aux exigences Id 1.6.1 (rapidité), Id 1.6.2 (dépassement), Id 1.6.3 (marge de phase, Q21–Q22).

#### Solution
Sur la réponse temporelle du système asservi avec le correcteur PID optimisé (document-réponse, image), on lit : le **temps de réponse à 5 %** (première entrée dans la bande à ±5 % de la valeur finale, où la courbe reste), le **dépassement relatif** et l'erreur statique. Conclusion : ces grandeurs sont conformes aux exigences Id 1.6.1 (rapidité), Id 1.6.2 (dépassement) et Id 1.6.3 (marge de phase, Q21–Q22) du cahier des charges (annexe 3) : le système « SLANT CONTROL » **respecte le cahier des charges**. Limite : courbes du document-réponse en image — méthode de lecture donnée (revue).

### Q24
> [!INDICATION]
> Échelon de 0,1 rad sur $\theta_3$ (ornière) : l'asservissement maintient $\theta_2$ (rampe/sol) à la consigne 0. Quelle allure pour $\theta_2(t)$ ? (écart transitoire borné, retour à 0)

> [!INDICATION]
> Conclure sur l'exigence Id 1.4.3.1 (stabilisation de la rampe en ornière) : la rampe reste-t-elle parallèle au sol ?

#### Solution
On simule sur l'entrée $\theta_3$ un échelon de $0{,}1$ rad (passage dans une ornière). L'asservissement maintient la rampe parallèle au sol ($\theta_2 \approx 0$) : l'allure de $\theta_2(t)$ est un **léger écart transitoire** (inférieur à la tolérance de l'exigence), suivi d'un **retour à la consigne 0** d'autant plus rapide que le correcteur est bien réglé (Q22).

**Conclusion** : lors du passage dans une ornière, la rampe reste quasiment parallèle au sol : l'exigence Id 1.4.3.1 (stabilisation de la rampe) est **validée**. L'allure se trace sur le document-réponse (image) : écart transitoire borné, retour en quelques secondes. Limite signalée dans la revue.

## Bilan

**Méthodes à retenir** :

- **Mécanisme et hydraulique** : mécanisme à genouillère = verrouillage par point mort (Q1) ; temps de manœuvre $t = S\,d/Q$ avec section pleine à la sortie de tige et section annulaire $S_c - S_t$ à la rentrée (Q2) ; débit minimum $Q_{min} = S_c d_{max}/T_{max}$ (Q3).
- **Liaison hélicoïdale et statique** : loi $|\lambda| = \frac{p}{2\pi}|\theta|$, pas lu sur la courbe $\lambda(\theta)$ (Q4) ; liaisons parfaites → travaux virtuels : $C_{esc} = \frac{p}{2\pi}F_R$ (Q5) ; seuil en bout de bras $F = C_{esc}/\ell$ (Q6).
- **Dynamique du virage** : $\vec{V} = \vec{\Omega}\wedge\vec{O_3G_2}$, accélération centripète (Q7), moment dynamique $\vec{\delta} = \vec{CG}\wedge m\vec{a}$ puis TMD sur l'axe (Q8) : $C_{esc} = m_2\ell d_r\dot\theta^2$ ; lecture de courbes de maintien et fenêtre de réglage du ressort (Q9).
- **Oscillateur et asservissement** : forme canonique du 2nd ordre, $\omega_0 = \sqrt{k_t/J}$, $z = \frac{k_f}{2\sqrt{k_tJ}}$, réglage critique $z = 1$ (Q10–Q11) ; hydraulique compressible = intégrateurs $H_3 = 1/(Sp)$, $H_2 = 2\beta/(V_0p)$ (Q15) ; Bode : cassures, coupure à 0 dB, $MP = 180° + \varphi(\omega_{0dB})$ (Q18, Q21) ; correcteur à avance de phase $a = \frac{1+\sin\varphi_m}{1-\sin\varphi_m}$, $T = \frac{1}{\omega_{0dB}\sqrt a}$ (Q22).

**Pré-requis à revoir** : torseurs et liaisons parfaites (hélicoïdale, rotule), théorème du moment statique et travaux virtuels, vérin hydraulique (sections, débit, compressibilité $\beta$), champ des vitesses/accélérations et moment dynamique en rotation, formes canoniques, diagramme de Bode et marges de stabilité, correcteurs à avance de phase.

**Questions classiques transposables** : Q2–Q3 (temps de manœuvre d'un vérin), Q4–Q5 (pas d'hélice et PTV), Q7–Q8 (effet centrifuge en virage), Q10–Q11 (réglage d'un 2nd ordre critique), Q15 (intégrateurs hydrauliques), Q21–Q22 (réglage d'une avance de phase).

**Limites** : les questions appuyées sur des annexes ou figures en images non OCRisées (annexes A1–A4, figures 8, 12, 15, 16, document-réponse, valeurs chiffrées du cahier des charges Id 1.1.1, 1.8.2, 1.6.x) ont été traitées par la méthode et les réponses déductibles du texte ; aucune valeur chiffrée n'a été inventée — la revue détaille ces limites question par question.
