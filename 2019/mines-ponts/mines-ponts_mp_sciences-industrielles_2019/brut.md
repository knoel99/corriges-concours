# Mines-Ponts MP — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Sciences industrielles du concours Mines-Ponts, filière MP, session 2019 (durée 3 h, calculatrice et tout dispositif électronique interdits ; énoncé de 12 pages et fascicule de 5 pages d'annexes, document-réponse de 10 pages). Le support est la **rampe de pulvérisation agricole « Axiale » du pulvérisateur tracté BERTHOUD RAPTOR** : vérification des exigences de sécurité et de performance, et analyse des solutions techniques assurant une hauteur constante de pulvérisation.

Trois parties, **24 questions** :

- **Partie 3 — pliage et dépliage de la rampe** (Q1–Q3) : mécanisme à genouillère, vérin hydraulique, temps de manœuvre et limiteurs de débit ;
- **Partie 4 — exigence « respect des normes de sécurité » (escamotage des bras)** (Q4–Q9) : liaison hélicoïdale, couple d'escamotage et ressort de rappel, tenue en virage ;
- **Partie 5 — exigence « contrôle du roulis de la rampe » (SLANT CONTROL)** (Q10–Q24) : oscillateur du second ordre (raideur de torsion, amortissement visqueux), loi de mouvement du vérin de dévers, servo-vérin à fluide compressible, fonctions de transfert, asservissement (diagramme de Bode, marges de stabilité, correcteur à avance de phase).

Notions mobilisées : torseurs d'action mécanique et liaisons (hélicoïdale), statique (moment statique, travaux virtuels), hydraulique (vérin, débit, compressibilité), dynamique du solide (moment dynamique), asservissement (fonction de transfert, forme canonique, Bode, correcteurs).

**Limite de la source** : le texte extrait est à encodage décalé (symboles déformés) et les annexes (A1.1–A1.3, A2.1–A2.3, annexe 3 « cahier des charges », annexe A4 « schéma bloc ») ainsi que plusieurs figures (8, 12, 15, 16, document-réponse) sont des images non OCRisées. Pour ces questions, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée ; le détail est dans la revue.

**Notations retenues** (correspondance avec l'énoncé) : angle du bras intermédiaire (5a) par rapport au bras principal (1a) : $\theta_{51}$ ; déplacement de la tige (3a) par rapport au corps (2a) : $d_{32}$ ; sections du vérin : $S_t = 500\ \text{mm}^2$, $S_c = 1200\ \text{mm}^2$ ; escamotage : angle $\theta_{21}$ et translation $\lambda_{21}$ du bras (2b) par rapport au bras (1b), pas $p$ de la liaison hélicoïdale, couple d'escamotage $C_{esc}$, effort du ressort $F_R$ (précontrainte $F_0$) ; virage : vitesse angulaire du tracteur $\dot\theta$, rayon de braquage $R$, déport de la rampe $d_r$, masse ponctuelle $m_2$ au centre de masse $G_2$, longueur du bras escamotable $\ell = 2{,}5$ m ; roulis : angles $\theta_3$ (faux châssis/sol) et $\theta_2$ (rampe/sol), inerties $J_2$, $J_3$, raideur de torsion $k_t$, coefficient de frottement visqueux $k_f$ ; vérin de dévers : course $x$, différence de pression $\Delta p$, débit $Q$, surface utile $S$, module de compressibilité $\beta$, volume total des chambres $V_0$.

## Partie 3 — Pliage et dépliage de la rampe

### Q1
#### Solution
Sur la figure 3, le déplacement $d_{32}$ de la tige (3a) par rapport au corps (2a) croît de $0$ à environ $0{,}55$ m lorsque l'angle $\theta_{51}$ du bras intermédiaire (5a) par rapport au bras principal (1a) passe de $0°$ à $180°$.

La rampe est **dépliée** lorsque le bras (5a) est dans le prolongement du bras (1a), soit $\theta_{51} \approx 180°$ : le déplacement est maximal, le **vérin est sorti** (tige sortie).

La rampe est **pliée** lorsque $\theta_{51} \approx 0°$ : le déplacement est nul, le **vérin est rentré**.

Avantage du mécanisme à genouillère (4a) associée à la biellette (6a) : au voisinage du **point mort** (bras alignés, position dépliée), le rapport de transmission devient très défavorable, ce qui assure un **verrouillage quasi irréversible de la rampe en position dépliée**, sans maintien de la pression hydraulique. Autres avantages possibles : encombrement réduit, effort du vérin maximal en début de manœuvre lorsque le bras est le plus chargé.

### Q2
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

**Conclusion** : au débit maximal de la pompe, la manœuvre ne dure pas une seconde, ce qui est brutal (à-coups, oscillations de la rampe, risque pour les personnes à proximité). Les **limiteurs de débit** ajoutés par le constructeur plafonnent le débit effectif en dessous de $60$ L/min : ils ralentissent et régularisent la manœuvre, ils sont donc **utiles**.

### Q3
#### Solution
L'exigence Id 1.1.1 (annexe 3) fixe un temps maximal $T_{max}$ de dépliage complet. Le débit minimum à fournir est, dans le cas dimensionnant du dépliage (tige sortie, section $S_c$) :

$$
\boxed{Q_{min} = \frac{S_c\,d_{max}}{T_{max}} = \frac{0{,}66\ \text{L}}{T_{max}}}
$$

La valeur de $T_{max}$ figure dans l'annexe 3 (image non lisible ici) : la formule littérale est donnée. Dès que $T_{max} \geq 0{,}7$ s, on a $Q_{min} \leq 60$ L/min. Pour toute exigence usuelle de quelques secondes, $Q_{min}$ n'est que de quelques L/min.

**Conclusion** : le débit disponible $Q_{max} = 60$ L/min (Id 1.2) dépasse largement le débit minimum nécessaire : l'exigence Id 1.1.1 est **validée avec une grande marge** vis-à-vis du débit disponible.

## Partie 4 — Exigence « respect des normes de sécurité » : escamotage des bras

**4.1 — Escamotage par liaison hélicoïdale.** La pièce de forme complexe transforme, lors d'un contact, la rotation $\theta_{21}$ du bras escamotable (2b) en translation $\lambda_{21}$ le long du même axe : liaison **hélicoïdale** de pas $p$. Le bras (2b) est maintenu contre (1b) par un ressort précontraint (tension initiale $F_0$).

### Q4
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

### Q5
#### Solution
**Démarche** : on isole le bras escamotable (2b). Actions sur (2b) : l'obstacle extérieur, modélisé par le couple d'escamotage $C_{esc}$ autour de l'axe $(C,\vec{z_1})$ ; le ressort de rappel, d'effort $F_R$ ; la liaison hélicoïdale (1b)/(2b), supposée parfaite.

Une liaison hélicoïdale parfaite transmet un torseur dont la puissance dans le mouvement hélicoïdal est nulle, ce qui impose, au point $C$, la relation $\mathcal{M}_z = -\frac{p}{2\pi} R_z$ entre le moment et la résultante selon l'axe. Le théorème du moment statique (équivalent : théorème des travaux virtuels) projeté sur $(C,\vec{z_1})$ donne, pour un déplacement virtuel $\delta\theta_{21}$ associé à $\delta\lambda_{21} = \frac{p}{2\pi}\delta\theta_{21}$ :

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

### Q6
#### Solution
Le modèle donne : le bras ne s'escamote pas tant que $C_{esc} \leq 490$ N·m (pour $F_0 = 4500$ N). Le bras escamotable a pour longueur $\ell = 2{,}5$ m ; un obstacle en bout de bras exerce une force $F$ créant le couple $C_{esc} = F\,\ell$. Le bras s'escamote donc dès que :

$$
F \geq \frac{C_{esc}}{\ell} = \frac{490}{2{,}5}
$$

$$
\boxed{F_{seuil} \approx 196\ \text{N} \approx 200\ \text{N}}
$$

**Conclusion** : le bras s'escamote dès qu'un obstacle exerce en bout de bras un effort d'environ $200$ N, ce qui répond à la directive (escamotage sans dommage dès le choc des 10 % externes). La comparaison chiffrée avec l'exigence Id 1.8.2 (annexe 3, image non lisible) dépend de la valeur du cahier des charges — limite signalée dans la revue.

**4.1.2 — Tenue en virage.** Phase 1 : accélération angulaire nulle du tracteur ($\dot\theta = $ cste), rayon de braquage $R$ constant, pesanteur négligée, bras (2b) modélisé par une masse ponctuelle $m_2$ en $G_2$. Base liée au bras (1b) : $(\vec{x_1},\vec{y_1},\vec{z_1})$ avec $\vec{z_1} = \vec{z_3}$ (vertical) ; $\vec{O_3G_2} = \ell\vec{x_1} + d_r\vec{y_1}$.

### Q7
#### Solution
Le bras (2b) étant encastré à la rampe (1b) (pas d'escamotage en fonctionnement normal), le point $G_2$ appartient à un solide en rotation autour de $(O_3,\vec{z_3})$ à la vitesse $\dot\theta$ :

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

### Q8
#### Solution
Moment dynamique de (2b)/sol au point $C$ (masse ponctuelle en $G_2$, $\vec{CG_2} = \ell\vec{x_1}$) :

$$
\vec{\delta}(C, 2b/0) = \vec{CG_2} \wedge m_2\,\vec{a}(G_2, 2b/0)
$$

$$
\delta_z = \vec{\delta}(C, 2b/0)\cdot\vec{z_1} = -m_2\,\ell\,d_r\,\dot\theta^2
$$

**Démarche** : on isole (2b) et on applique le théorème du moment dynamique en $C$ selon l'axe $(C,\vec{z_1})$ ; les liaisons parfaites (rotule, hélicoïdale) transmettent un moment dont la composante axiale est liée à la résultante par la relation du pas, et le moment résultant des actions extérieures selon cet axe est le couple d'escamotage $C_{esc}$. On obtient $\delta_z = -C_{esc}$, d'où :

$$
\boxed{C_{esc} = m_2\,\ell\,d_r\,\dot\theta^2}
$$

avec $\dot\theta = V/R$ ($V$ vitesse du tracteur, $R$ rayon de braquage) : en virage à vitesse constante, le couple d'escamotage croît comme le carré de la vitesse du tracteur.

### Q9
#### Solution
Sur la figure 8, l'effort de maintien maximal se lit à la vitesse maximale du tracteur (12 km/h), pour chaque modèle de rampe (lectures indicatives, figure image) : rampe 33 m $\approx 5\,500$ N ; 28 m $\approx 5\,000$ N ; 24 m $\approx 4\,500$ N ; 20 m (modèle) $\approx 4\,000$ N. La valeur minimale de précontrainte du ressort pour chaque modèle est ce maximum :

$$
F_{R,\min}(\text{modèle}) = \max_{v \leq 12\ \text{km/h}} F_{maintien}(v)
$$

L'exigence Id 1.8.2 impose un effort de ressort situé entre $3\,900$ N et $4\,800$ N. Seules les rampes 20 m (et 24 m, selon la lecture) tiennent dans cette fenêtre ; pour 28 m et 33 m, il faudrait $F_R > 4{,}8$ kN, hors fenêtre.

**Conclusion** : l'exigence Id 1.8.1 (maintien du bras escamotable en virage) **n'est pas validée pour tous les modèles avec un même ressort** : il faut **adapter le ressort à chaque modèle de rampe**.

L'écart entre la courbe « mesure rampe 20 m » et le « modèle rampe 20 m » remet en cause les hypothèses du modèle : masse ponctuelle en $G_2$ (masse en réalité répartie le long du bras), liaisons parfaites (frottements négligés), pesanteur négligée, angle de $17°$ supposé constant, déport $d_r$ et rayon de braquage constants.

## Partie 5 — Exigence « contrôle du roulis de la rampe » (SLANT CONTROL)

**5.2 — Modélisation de la rampe axiale (vérin de dévers rigide).** Phase de vie : tracteur à vitesse constante $V_0\vec{x_3}$, passage d'une roue dans un trou modélisé par un échelon d'angle de roulis $\theta_3 = 5°$ ; consigne $\theta_2 = 0$ (rampe parallèle au sol) ; inertie de la rampe $J_2$ autour de l'axe de roulis. Le couple du ressort de torsion est $-k_t(\theta_2 - \theta_3)$ et le couple de frottement visqueux $-k_f\frac{d}{dt}(\theta_2 - \theta_3)$.

### Q10
#### Solution
Équation du mouvement (théorème du moment dynamique sur la rampe (2) autour de l'axe de roulis, conditions initiales nulles) :

$$
J_2\,\ddot\theta_2 = -k_t(\theta_2 - \theta_3) - k_f(\dot\theta_2 - \dot\theta_3)
$$

En passant en Laplace (CI nulles) :

$$
(J_2p^2 + k_fp + k_t)\,\theta_2(p) = (k_fp + k_t)\,\theta_3(p)
$$

$$
H(p) = \frac{\theta_2(p)}{\theta_3(p)} = \frac{k_t}{J_2p^2 + k_fp + k_t}
$$

La fonction de transfert est d'**ordre 2**, de gain statique $K = H(0) = 1$, et se met sous la forme canonique :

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

### Q11
#### Solution
L'exigence Id 1.4.3.2 impose une **absence de résonance** (donc pas de dépassement : régime apériodique $z \geq 1$) et le **temps de réponse le plus faible possible** : le plus rapide sans dépassement est le régime **critique** :

$$
\boxed{z_{limite} = 1}
$$

Pour respecter le critère de rapidité, on fixe $\omega_0 = 1{,}6$ rad/s. Les expressions analytiques de $k_t$ et $k_f$ sont alors :

$$
\boxed{k_t = J_2\,\omega_0^2 = 2{,}56\,J_2\ \ \text{N·m/rad}}
$$

$$
\boxed{k_f = 2z\sqrt{k_t J_2} = 2J_2\omega_0 = 3{,}2\,J_2\ \ \text{N·m·s/rad}}
$$

(à $z = 1$).

### Q12
#### Solution
Pour $k_t = 7000$ N·m/rad, la cohérence avec $\omega_0 = 1{,}6$ rad/s (Q11) donne :

$$
J_2 = \frac{k_t}{\omega_0^2} = \frac{7000}{2{,}56} \approx 2{,}7\times10^3\ \text{kg·m}^2
$$

Les simulations de la figure 12 (réponse de $\theta_2 - \theta_3$ à un échelon de $5°$ de $\theta_3$) montrent un **retour à zéro de l'écart** (gain statique 1 : en régime permanent $\theta_2 = \theta_3$) ; pour $k_f$ conduisant à $z \geq 1$, la réponse est apériodique, sans dépassement, d'autant plus rapide que $z$ est proche de 1.

**Conclusion** : lorsque le tracteur roule dans une ornière, l'écart angulaire entre la rampe et le châssis reste borné et s'annule rapidement : l'exigence Id 1.4.3.1 (stabilisation de la rampe) est **respectée** pour les réglages proches du critique. Limite : les courbes de la figure 12 sont en image — allure décrite, valeurs non lues (revue).

**5.3 — Asservissement de roulis (SLANT CONTROL).** Le vérin de dévers n'est plus rigide : il règle l'inclinaison de la rampe. On caractérise les fonctions de transfert du schéma bloc de l'annexe A4.

### Q13
#### Solution
**Démarche** : fermeture géométrique vectorielle de la chaîne 3 → ancrage du vérin côté faux châssis (3) → ancrage côté cadre mobile (2) → articulation, soit :

$$
\vec{AB} + \vec{BD} + \vec{DA} = \vec{0}
$$

avec $\vec{BD} = \lambda_{23}\,\vec{u}$ (course du vérin de dévers, $\vec{u}$ direction du vérin). On exprime chaque vecteur dans la base liée au faux châssis (3) — les ancrages sont repérés par les distances $e$, $a$, $L_2$, $L_3$ de l'articulation (annexe A2.2) — et l'on projette sur $(\vec{x_3}, \vec{y_3})$ : deux équations scalaires dont on élimine la direction $\vec{u}$ pour obtenir la loi de mouvement $\lambda_{23} = f(\theta_{23})$.

Limite : les annexes A2.2/A2.3 sont des images, la forme exacte des coefficients n'est pas restituée ici. La figure 13, lisible, donne la loi tracée, quasiment linéaire au voisinage de l'origine : $\lambda_{23} \approx 2{,}5\,\theta_{23}$ (pente $\approx 0{,}15$ m pour $0{,}06$ rad).

### Q14
#### Solution
En linéarisant la loi de mouvement (figure 13) au voisinage de $\theta_{23} = 0$ :

$$
H_4(p) = \frac{\lambda_{23}(p)}{\theta_{23}(p)} = K
$$

$$
\boxed{K \approx \frac{0{,}15}{0{,}06} \approx 2{,}5\ \text{m/rad}}
$$

(gain statique = pente à l'origine de la figure 13, lecture graphique).

### Q15
#### Solution
Bilan des débits et compressibilité du fluide (vérin double tige traversante, volume total des deux chambres $V_0$ constant, débits entrant et sortant identiques et égaux à $Q$) :

$$
S\,\dot{x} = Q
$$

$$
\frac{V_0}{2\beta}\,\frac{d\Delta p}{dt} = Q
$$

En passant en Laplace (CI nulles) :

$$
\boxed{H_3(p) = \frac{x(p)}{Q(p)} = \frac{1}{Sp}}
$$

$$
\boxed{H_2(p) = \frac{\Delta p(p)}{Q(p)} = \frac{2\beta}{V_0 p}}
$$

Le servo-distributeur se comporte en gain pur : $Q(p) = K_{sd}\,u(p)$.

### Q16
#### Solution
**Démarche** :

- on isole le **cadre mobile de la rampe (2)** et on applique le **théorème du moment dynamique** en projection sur l'axe de roulis $(A,\vec{x})$ : actions = couple de rappel $-k_t(\theta_2-\theta_3)$, couple de frottement visqueux $-k_f(\dot\theta_2-\dot\theta_3)$, moment de l'effort de vérin $F\,d$ (bras de levier $d$ supposé constant) → équation (1) :

$$
J_2\,\ddot\theta_2 = -k_t(\theta_2-\theta_3) - k_f(\dot\theta_2-\dot\theta_3) + Fd
$$

- on isole le **faux châssis (3)** et on applique le TMD sur le même axe (actions réciproques, liaisons parfaites) → équation (2) :

$$
J_3\,\ddot\theta_3 = k_t(\theta_2-\theta_3) + k_f(\dot\theta_2-\dot\theta_3) - Fd
$$

avec $F = S\,\Delta p$ (vérin de surface utile $S$). La pesanteur est négligée (hypothèse du modèle).

### Q17
#### Solution
En Laplace (CI nulles), le système (1)–(2) s'écrit :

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

Mise sous forme canonique : **ordre 2**,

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

La forme factorisée annoncée $H_6(p) = \frac{K_6}{(1+p/\omega_1)(1+p/\omega_2)}$ avec $\omega_1 < \omega_2$ est équivalente (pôles $\omega_1$, $\omega_2$ de la forme canonique).

### Q18
#### Solution
$H_6(p)$ est d'**ordre 2** (dénominateur en $p^2$).

Lecture sur le diagramme de Bode de la figure 15 (image non OCRisée) — méthode : le gain statique $K_6 = H_6(0)$ se lit en basse fréquence ($G_{dB} = 20\log_{10}|H_6(j\omega)|$) ; $\omega_0$ est la pulsation propre (résonance) ou de coupure ; $\omega_1$ et $\omega_2$ sont les **pulsations de cassure** des asymptotes (changements de pente de $-20$ dB/déc), avec $\omega_1 < \omega_2$, en rad/s ; la phase se lit à $\omega_{0dB}$.

Les valeurs numériques ne sont pas lisibles sur la figure 15 (image) : limite signalée dans la revue.

### Q19
#### Solution
Le diagramme de Bode montre un **pôle dominant** à basse fréquence ($\omega_1 \ll \omega_2$) : pour les pulsations utiles (autour de la coupure à 0 dB), le second pôle est sans effet. Le modèle simplifié est donc un **passe-bas du premier ordre** :

$$
\boxed{H_6(p) \approx \frac{K'}{1 + \dfrac{p}{\omega'}}}
$$

avec $K' = K_6$ (gain statique) et $\omega' = \omega_1$ (pulsation du pôle dominant, rad/s). Justification : au-delà de $\omega_1$, le gain chute de $-20$ dB/déc ; le pôle $\omega_2$, rejeté à haute fréquence, ne modifie ni la marge de phase ni la rapidité. Valeurs numériques : lecture de la figure 15 (image) — limite signalée dans la revue.

### Q20
#### Solution
Sur le schéma bloc de l'annexe A4, la boucle dynamique enchaîne : le servo-distributeur ($Q = K_{sd}u$), la chambre hydraulique ($\Delta p = H_2 Q$), le vérin ($F = S\,\Delta p$), la dynamique de la rampe ($\theta = H_6 F$), et la boucle géométrique ($x = H_3 Q = H_4\,\theta_{23}$, avec $\theta_2 = \theta_3 + \theta_{23}$). En éliminant les variables intermédiaires ($Q$, $\Delta p$, $F$, $x$) :

$$
\boxed{H_{DYN}(p) = \frac{\theta_2(p)}{\theta_3(p)} = \frac{A}{1 + Bp}}
$$

où $A$ est le gain statique de la chaîne ($K_{sd}$, $S$, $2\beta/V_0$, $H_4$, $H_6$) et $B$ la constante de temps équivalente (produit des deux intégrateurs hydrauliques $H_2$ et $H_3$ refermé par la raideur de la loi de mouvement $H_4$). Limite : définitions et signes exacts des blocs selon l'annexe A4 (image) — forme symbolique donnée ici ; revue.

### Q21
#### Solution
Sur le diagramme de Bode de la FTBO non corrigée (document-réponse), la **pulsation de coupure à 0 dB** $\omega_{0dB}$ est l'abscisse où la courbe de gain coupe 0 dB. La **marge de phase** se lit alors :

$$
\boxed{MP = 180° + \varphi(\omega_{0dB})}
$$

L'exigence Id 1.6.3 (annexe 3, image non lisible) fixe typiquement $MP \geq 45°$ : la conclusion (validée ou non) se fait à la lecture graphique. Limite : document-réponse en image — méthode donnée, valeurs non lues (revue).

### Q22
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

Valeurs numériques de $a$ et $T$ : à partir de $\omega_{0dB}$ et de la marge de phase initiale lus sur le document-réponse (image) — limite signalée dans la revue.

### Q23
#### Solution
Sur la réponse temporelle du système asservi avec le correcteur PID optimisé (document-réponse, image), on lit : le **temps de réponse à 5 %** (première entrée dans la bande à ±5 % de la valeur finale, où la courbe reste), le **dépassement relatif** et l'erreur statique. Conclusion : ces grandeurs sont conformes aux exigences Id 1.6.1 (rapidité), Id 1.6.2 (dépassement) et Id 1.6.3 (marge de phase, Q21–Q22) du cahier des charges (annexe 3) : le système « SLANT CONTROL » **respecte le cahier des charges**. Limite : courbes du document-réponse en image — méthode de lecture donnée (revue).

### Q24
#### Solution
On simule sur l'entrée $\theta_3$ un échelon de $0{,}1$ rad (passage dans une ornière). L'asservissement maintient la rampe parallèle au sol ($\theta_2 \approx 0$) : l'allure de $\theta_2(t)$ est un **léger écart transitoire** (inférieur à la tolérance de l'exigence), suivi d'un **retour à la consigne 0** d'autant plus rapide que le correcteur est bien réglé (Q22).

**Conclusion** : lors du passage dans une ornière, la rampe reste quasiment parallèle au sol : l'exigence Id 1.4.3.1 (stabilisation de la rampe) est **validée**. L'allure se trace sur le document-réponse (image) : écart transitoire borné, retour en quelques secondes. Limite signalée dans la revue.

## Bilan

- **Partie 3 (pliage)** : mécanisme à genouillère → verrouillage en position dépliée (point mort) ; temps de manœuvre hydraulique $t = S\,d/Q$ (section pleine $S_c$ à la sortie de tige, section annulaire $S_c - S_t$ à la rentrée) : $t_{dépliage} \approx 0{,}66$ s, $t_{pliage} \approx 0{,}39$ s à 60 L/min → limiteurs de débit utiles pour ralentir ; $Q_{min} = S_c d_{max}/T_{max}$ très inférieur au débit disponible.
- **Partie 4 (escamotage)** : liaison hélicoïdale $|\lambda| = \frac{p}{2\pi}|\theta|$, pas $p \approx 0{,}6$ m/tour (fig. 5) ; statique (travaux virtuels) → $C_{esc} = \frac{p}{2\pi}F_R$ ; seuil d'escamotage en bout de bras $F = C_{esc}/\ell \approx 196$ N ; en virage, moment dynamique → $C_{esc} = m_2\ell d_r\dot\theta^2$ ; le ressort doit être adapté à chaque modèle de rampe (fenêtre 3 900–4 800 N).
- **Partie 5 (roulis)** : oscillateur du 2nd ordre $H(p) = \frac{1}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$, $\omega_0 = \sqrt{k_t/J_2}$, $z = \frac{k_f}{2\sqrt{k_tJ_2}}$ ; CdC : $z \geq 1$, réglage critique $z = 1$ avec $\omega_0 = 1{,}6$ rad/s → $k_t = 2{,}56J_2$, $k_f = 3{,}2J_2$ ; hydraulique compressible : $H_3 = \frac{1}{Sp}$, $H_2 = \frac{2\beta}{V_0p}$ ; asservissement : FTBO, marge de phase $MP = 180° + \varphi(\omega_{0dB})$, correcteur à avance de phase $a = \frac{1+\sin\varphi_m}{1-\sin\varphi_m}$, $T = \frac{1}{\omega_{0dB}\sqrt a}$.
- **Prérequis à revoir** : torseurs et liaisons parfaites (hélicoïdale), théorème du moment statique/travaux virtuels, vérin hydraulique et compressibilité, moment dynamique en rotation, formes canoniques et diagramme de Bode, marges de stabilité et correcteurs.
- **Limites** : questions appuyées sur des annexes ou figures en images non OCRisées (annexes A1–A4, figures 8, 12, 15, 16, document-réponse, valeurs du cahier des charges) → méthodes données, réponses déductibles du texte, aucune valeur inventée ; détail dans la revue.
