# CCINP MP — Sciences industrielles 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f3e6878faa346a0961120897b882a57e377ba44#diff-6d8c07f619f222dc78a79ace04b8a16f93d12052201b15e3c7098a58db8e90fe) |

## Présentation du sujet

Épreuve spécifique de Sciences industrielles, filière MP (repère MPSI007), concours CCINP, session 2018 (jeudi 3 mai, 14 h – 18 h, **durée 4 h**, calculatrices autorisées). Le sujet porte sur la **tête de coupe de tissus Lectra** d'une table de découpe automatisée : table 0 (bâti, référentiel galiléen R0), bras transversal 1 en translation selon $\vec{y_0}$, tête de coupe 2 en translation selon $\vec{x_0}$, lame 5 en translation alternative selon $\vec{z_2}$.

**Découpage et notions mobilisées** — quatre parties indépendantes, 44 questions dans le PDF :

- **Partie I — Moteur de coupe (Q1–Q10)** : asservissement en vitesse d'un moteur à courant continu (schéma bloc, transformée de Laplace, fonction de transfert du 2nd ordre), chaîne de mesure par codeur incrémental (fréquences, chronogrammes, quadrature, diagramme d'états, erreur de quantification), correcteur PI et critères de l'exigence 1.2.2.1 (erreur statique, dépassement, temps de réponse) ;
- **Partie II — Plan de coupe en Python (Q11–Q16)** : polygones de non-recouvrement (NFP) de deux polygones convexes, tri de segments par orientation, test d'appartenance d'un point à un polygone ;
- **Partie III — Mécanique de la tête de coupe (Q17–Q31)** : cinématique d'une chaîne de solides (fermeture géométrique, loi entrée-sortie d'un bielle-manivelle, amplitude, approximation $L_4 \gg L_3$, loi en vitesse), puis dynamique par le théorème de l'énergie cinétique (énergie cinétique équivalente, puissances, couple moteur en régime permanent) ;
- **Partie IV — Vibrations et équilibrage (Q32–Q44)** : résultante dynamique d'un ensemble de solides en régime permanent, identification de la pièce responsable des vibrations, masses excentrées synchronisées (équilibrage), validation sur l'effort de coupe, synthèse.

**Difficulté et gestion du temps** : 4 h pour 44 questions, soit environ 5 minutes par question en moyenne — les parties I et III sont très guidées (beaucoup de points rapides en Q2–Q4, Q17–Q20, Q26–Q28) ; la partie IV demande des calculs soignés (Q33–Q34, Q39–Q41). **Questions abordables à ne pas manquer** : Q2–Q4 (Laplace et fréquences directes), Q7 (quantification), Q17–Q22 (géométrie de la bielle-manivelle), Q26–Q28 (énergies), Q32–Q34 (dérivations vectorielles). La synthèse Q44 se prépare au brouillon au fur et à mesure.

**Lectures graphiques** : les valeurs tirées des figures 4, 12 et 16 sont des lectures approchées ; les documents réponse DR1–DR5, à compléter sur la copie, sont décrits en texte.

## Partie I — Modélisation du comportement du moteur de coupe

Cette partie enchaîne la modélisation du moteur (Q1–Q3), l'étude du codeur incrémental (Q4–Q7) et le réglage du correcteur PI (Q8–Q10). **Rappels de cours** : transformée de Laplace à conditions initiales nulles ($d/dt \to p$) ; fonction de transfert d'un moteur CC $H_m(p) = \Omega_m(p)/U_m(p)$ ; un codeur à $N$ fentes délivre $N$ impulsions par tour, la fréquence du signal vaut $f = N \cdot N_m/60$ ; ici, signaux décalés d'un quart de largeur de fente ; en boucle fermée, un intégrateur dans la chaîne directe annule l'erreur statique pour une entrée échelon ; correcteur PI $H_{cor}(p) = K_p + K_i/p$.

**I.1 — Modélisation du moteur (Q1–Q3).**

### Q1
> [!INDICATION]
> Suivre le signal depuis la consigne de vitesse jusqu'à la sortie : chaque bloc est un composant nommé dans l'énoncé (adaptateur, correcteur-variateur, moteur, capteur-conditionneur).

> [!INDICATION]
> La tension mesurée umes est comparée (soustraite) à la tension de consigne ucons ; le capteur-conditionneur est en aval du moteur.

#### Solution
Schéma-bloc complété (DR1) :

```
ωcons ──[adaptateur]──> ucons ──>(+)──> ε ──[correcteur-variateur]──> um ──[moteur]──> ωm
                                   ^−                                                │
                                   └──────[capteur-conditionneur]──< umes <─────────┘
```

- **adaptateur** : convertit $\omega_{cons}(t)$ en $u_{cons}(t)$ ;
- **comparateur** : $\varepsilon(t) = u_{cons}(t) - u_{mes}(t)$ ;
- **correcteur-variateur** : délivre $u_m(t)$ à partir de $\varepsilon(t)$ ;
- **moteur** : entrée $u_m(t)$, sortie $\omega_m(t)$, fonction de transfert $H_m(p)$ ;
- **capteur-conditionneur** : codeur incrémental + conditionneur, délivre $u_{mes}(t)$, image de $\omega_m(t)$.

> [!METHODE]
> Pour compléter un schéma-bloc d'asservissement : partir de la sortie mesurée, remonter jusqu'à la consigne en nommant chaque composant, puis reboucler le capteur sur le comparateur (signe −).

### Q2
> [!INDICATION]
> Transformer chaque équation différentielle terme à terme ; à conditions initiales nulles, la dérivée devient une multiplication par p.

#### Solution
$$U_m(p) = (R + Lp)\,I(p) + E(p)$$

$$Jp\,\Omega_m(p) = C_m(p) + C_r(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

### Q3
> [!INDICATION]
> Éliminer I(p) entre l'équation mécanique et l'équation de couple, puis substituer dans l'équation électrique ; mettre sous forme canonique (constante au dénominateur = 1).

#### Solution
Avec $C_r = 0$ : $I(p) = \dfrac{Jp}{k_c}\Omega_m(p)$, d'où :

$$H_m(p) = \frac{\Omega_m(p)}{U_m(p)} = \frac{k_c}{LJ\,p^2 + RJ\,p + k_e k_c}$$

$$\boxed{H_m(p) = \frac{1/k_e}{1 + \dfrac{RJ}{k_e k_c}\,p + \dfrac{LJ}{k_e k_c}\,p^2}}$$

Gain statique $1/k_e$, ordre 2, $\omega_0 = \sqrt{k_e k_c/(LJ)}$, $\dfrac{2z}{\omega_0} = \dfrac{RJ}{k_e k_c}$.

> [!PIEGE]
> Ne pas oublier la f.c.e.m. $E(p) = k_e\Omega_m(p)$ dans la maille électrique : c'est elle qui crée le terme constant $k_e k_c$ au dénominateur (rétroaction interne du moteur).

**I.2 — Chaîne de mesure : le codeur incrémental (Q4–Q7).**

### Q4
> [!INDICATION]
> Fréquence de rotation en tr/s, puis fréquence du signal = N × fréquence de rotation. Sur le DR2, T1 est la durée de l'état haut de a (une fente, soit une demi-période) et T2 le retard de b sur a (un quart de largeur de fente).

#### Solution
$f_{rot} = 3\,000/60 = 50$ tr/s ; $f_a = 2\,500 \times 50 = 125$ kHz :

La période de $a$ vaut $1/f_a = 8\ \mu$s ; fentes et zones opaques ont la même largeur, et $b$ est décalé d'un quart de largeur de fente (2 carreaux pour 8 sur le DR2) :

$$\boxed{T_1 = \frac{1}{2f_a} = 4\ \mu\text{s}, \qquad T_2 = \frac{T_1}{4} = 1\ \mu\text{s}}$$

> [!PIEGE]
> $T_1$ n'est pas la période du signal : lire sur le DR2 ce que désignent les deux cotes avant de calculer.

### Q5
> [!INDICATION]
> Même nombre de fentes, donc période inversement proportionnelle à la vitesse. Pour le sens négatif, c'est l'ordre des fronts de a et b qui s'inverse.

#### Solution
- $N_m = 1\,500$ tr/min : $T_1 = 8\ \mu$s, $T_2 = 2\ \mu$s (un carreau = 0,5 µs : $a$ à 1 pendant 16 carreaux puis à 0 pendant 16 carreaux, $b$ retardé de 4 carreaux) ;
- $N_m = -3\,000$ tr/min : $T_1 = 4\ \mu$s, $T_2 = 1\ \mu$s, mais **b en avance de $T_2$ sur a** (ordre des fronts inversé) : $a$ à 1 pendant 8 carreaux puis à 0 pendant 8 carreaux ; $b$ vaut déjà 1 à $t = 0$, retombe au carreau 6, remonte au carreau 14.

### Q6
> [!INDICATION]
> En quadrature, le sens se lit à l'état de l'autre voie au moment d'un front montant : front de a avec b = 0 → sens positif ; front de a avec b = 1 → sens négatif (et symétriquement pour b).

#### Solution
Transitions du DR3 :

- « sens positif » → « sens négatif » : **(pulse_a et b = 1)** ou **(pulse_b et a = 0)** ;
- « sens négatif » → « sens positif » : **(pulse_a et b = 0)** ou **(pulse_b et a = 1)**.

### Q7
> [!INDICATION]
> L'erreur de comptage est un pas de quantification : compter le nombre d'impulsions par tour (un front montant par fente), puis convertir en angle.

#### Solution
Un front montant de $a$ par fente, soit $N = 2\,500$ impulsions par tour : $\theta_m$ n'est connu qu'à un pas près, donc :

$$\boxed{\Delta\theta_{max} = \frac{2\pi}{N} = \frac{2\pi}{2\,500} \approx 2{,}5 \times 10^{-3}\ \text{rad}}$$

(les fronts de $b$, décalés d'un huitième de période seulement, ne divisent pas ce pas par deux : l'intervalle le plus long reste $\tfrac{7}{8}$ du pas).

**I.3 — Correcteur PI et critères (Q8–Q10).**

### Q8
> [!INDICATION]
> Propriété du PI : l'intégrateur annule l'erreur statique en boucle fermée pour un échelon. Repérer sur la figure 4 quelles courbes atteignent exactement la consigne en régime permanent.

#### Solution
Seule la **courbe ③** tend vers $N_0 = 3\,000$ tr/min : **$K_i \neq 0$**. Les **courbes ① et ②** se stabilisent à environ 550 tr/min et 2 100 tr/min, avec une erreur statique : **$K_i = 0$**.

> [!METHODE]
> Erreur statique nulle ⇔ présence d'un intégrateur dans la chaîne directe (classe ≥ 1) : c'est le critère qui distingue immédiatement les courbes PI des courbes P.

### Q9
> [!INDICATION]
> À Ki = 0 (P pur), augmenter Kp augmente le gain de boucle : erreur statique plus faible et réponse plus rapide. Entre ① et ②, comparer les valeurs finales.

#### Solution
La **courbe ②** (erreur statique d'environ 900 tr/min contre 2 450 tr/min pour ①, réponse plus vive et plus oscillante) correspond au **plus grand $K_p$**.

### Q10
> [!INDICATION]
> Évaluer sur la figure 4, pour chaque courbe : erreur statique, dépassement, temps de réponse à 5 %, temps de montée ; confronter aux valeurs du diagramme des exigences (figure 2). Seules les courbes à Ki ≠ 0 satisfont l'erreur statique nulle.

#### Solution
L'exigence 1.2.2.1 impose : précision absolue, dépassement maximal de 20 %, rapidité de 0,5 s, stabilité absolue. Courbe ③ (lectures) : erreur statique nulle, pic à environ 3 500 tr/min soit un dépassement d'environ 17 %, temps de réponse à 5 % d'environ 0,045 s, réponse stable. Les courbes ① et ②, stables et rapides, gardent une erreur statique (environ 2 450 et 900 tr/min). On retient le **correcteur PI de la courbe ③**, le seul à respecter les quatre critères.

> [!PIEGE]
> Ne pas choisir une courbe à Ki = 0 même très rapide : l'erreur statique non nulle viole l'exigence 1.2.2.1.

#### Compléments de cours — Partie I (asservissement et codeur)

**Modèle de Laplace du moteur CC.** Les quatre équations ($u = Ri + L\,di/dt + e$ ; $J\,d\omega/dt = c_m + c_r$ ; $c_m = k_c i$ ; $e = k_e\omega$) se transforment à CI nulles ; en éliminant le courant, $H_m(p) = \dfrac{1/k_e}{1 + \frac{RJ}{k_e k_c}p + \frac{LJ}{k_e k_c}p^2}$ : système du 2nd ordre, gain statique $1/k_e$ (en régime permanent, $c_r = 0$ : $u = k_e\omega$).

**Codeur incrémental.** Disque à deux pistes : piste intérieure (1 fente → 1 impulsion/tour, origine) ; piste extérieure à $N = 2\,500$ fentes, lue par deux récepteurs décalés d'un quart de largeur de fente → signaux carrés $a$ et $b$ ($f = N N_m/60$) décalés d'un huitième de période. Ce décalage permet de déterminer le sens (front montant de a avec b = 0 ou 1) ; un front compté par fente donne une résolution de $2\pi/N$.

**Correcteur PI.** $H_{cor}(p) = K_p + K_i/p$ : le terme en $K_i/p$ annule l'erreur statique de position/vitesse en boucle fermée (pour un échelon) ; $K_p$ fixe la rapidité (et le dépassement). Compromis classique : P pur = rapide mais erreur statique ; PI = erreur nulle, à régler pour garder un dépassement et un temps de réponse acceptables.

## Partie II — Optimisation de la réalisation d'un patron (partie informatique)

**Rappel de l'énoncé** : pour deux polygones convexes P1 (m sommets, sens anti-horaire) et P2 (n sommets, sens horaire), le NFP — trajectoire du point de référence de P2 pour laquelle P1 et P2 sont en contact, P2 restant à l'extérieur de P1 — s'obtient en centrant tous les segments orientés en un même point, en les ordonnant par pente, puis en les concaténant (au plus m + n segments) ; si le point de référence de P2 est à l'intérieur du NFP, il y a collision. Les procédures Orientation(A,B) (angle dans $[0, 2\pi]$) et Norme(A,B) sont fournies ; chaque polygone est une liste de sommets dont le premier est (0, 0). Convention : un polygone est une liste de points `[x, y]`, le dernier répétant le premier.

### Q11
> [!INDICATION]
> Parcourir les segments de P1 dans l'ordre de la liste, puis ceux de P2 en sens inverse ; pour chacun, stocker `[Orientation, Norme]`.

#### Solution
```python
segNFP = []
for i in range(len(P1) - 1):          # segments de P1, sens anti-horaire
    segNFP.append([Orientation(P1[i], P1[i + 1]), Norme(P1[i], P1[i + 1])])
for i in range(len(P2) - 1, 0, -1):   # segments de P2, lus en sens horaire
    segNFP.append([Orientation(P2[i], P2[i - 1]), Norme(P2[i], P2[i - 1])])
```

### Q12
> [!INDICATION]
> Traduire la boucle « tant que » : deux tests successifs, un retour vers le premier test, une sortie commune.

#### Solution
- `j = i − 1` → test `j ≥ 0` ;
- test `j ≥ 0` : **oui** → test `tab[j] > temp` ; **non** → `tab[j+1] = temp` ;
- test `tab[j] > temp` : **oui** → `tab[j+1] = tab[j]`, puis `j = j − 1`, puis retour au test `j ≥ 0` ; **non** → `tab[j+1] = temp` ;
- `tab[j+1] = temp` → `i = i + 1` → test `i = N` : **oui** → Fin ; **non** → retour à `temp = tab[i]`.

### Q13
> [!INDICATION]
> Chaque élément est inséré à sa place parmi les précédents, déjà triés. Compter les comparaisons pour un tableau déjà trié, puis trié à l'envers.

#### Solution
**Tri par insertion**. Pire des cas (ordre décroissant) : $N(N-1)/2$ comparaisons, **$O(N^2)$**. Meilleur des cas (déjà trié) : une comparaison par rang, **$O(N)$**.

### Q14
> [!INDICATION]
> Partir de l'origine et ajouter à chaque étape le vecteur de norme `seg[1]` et d'orientation `seg[0]`.

#### Solution
```python
from math import cos, sin

NFP = [[0, 0]]
for seg in segNFP_tri:
    x = NFP[-1][0] + seg[1] * cos(seg[0])
    y = NFP[-1][1] + seg[1] * sin(seg[0])
    NFP.append([x, y])
```

Le polygone est construit à une translation près ; il se referme, car la somme des vecteurs de chaque polygone est nulle.

### Q15
> [!INDICATION]
> Additionner les coûts des trois étapes pour $N = m + n$ segments ; le tri domine.

#### Solution
Construction des segments et des points en $O(N)$, tri en $O(N)$ au mieux et $O(N^2)$ au pire : **$O(m+n)$ dans le meilleur des cas, $O((m+n)^2)$ dans le pire**.

### Q16
> [!INDICATION]
> L'angle orienté sous lequel M voit deux sommets consécutifs est une différence de deux orientations, à ramener dans $]-\pi, \pi]$. La somme vaut $\pm 2\pi$ à l'intérieur, 0 à l'extérieur.

#### Solution
```python
from math import pi

def TestPoly(M, poly):
    somme = 0
    for k in range(len(poly) - 1):
        alpha = Orientation(M, poly[k + 1]) - Orientation(M, poly[k])
        if alpha > pi:                 # angle orienté ramené dans ]-pi, pi]
            alpha = alpha - 2 * pi
        elif alpha <= -pi:
            alpha = alpha + 2 * pi
        somme = somme + alpha
    return abs(abs(somme) - 2 * pi) < 1e-6
```

> [!PIEGE]
> Sans le recalage dans $]-\pi, \pi]$, la somme des différences d'orientations est toujours nulle et le test ne distingue rien.

## Partie III — Modélisation du comportement mécanique de la tête de coupe

Cette partie passe de la cinématique (Q17–Q23) à la dynamique (Q24–Q31). **Rappels de cours** : fermeture géométrique d'une chaîne de solides $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ projetée sur une base fixe ; composition des rotations d'axes parallèles (les angles s'ajoutent) ; théorème de König $T = \frac{1}{2}mV_A^2 + \frac{1}{2}J_A\omega^2$ (terme croisé nul si $\vec{V}(A)\perp\vec{\omega}\wedge\overrightarrow{AG}$) ; TEC : $\dfrac{dT}{dt} = P_{ext} + P_{int}$, liaisons parfaites → $P_{int} = 0$.

**III.1 — Cinématique de la bielle-manivelle (Q17–Q23).**

### Q17
> [!INDICATION]
> Toutes les liaisons pivot ont des axes parallèles à y2 : écrire la composition des angles (z2,z3), (z3,z4), (z4,z2).

#### Solution
$$\boxed{\theta_{32} + \theta_{43} + \theta_{54} = 0 \quad (\text{à } 2\pi \text{ près})}$$

### Q18
> [!INDICATION]
> Fermeture géométrique A → B → C → A ; projeter sur x2 (équation sans λ) et sur z2 (expression de λ). Exprimer z3 et z4 dans la base 2 avec les angles.

> [!INDICATION]
> Depuis la projection sur x2, exprimer sin de l'angle de la bielle, puis cos par la racine positive.

#### Solution
$L_3\vec{z_3} + L_4\vec{z_4} = \lambda\vec{z_2}$, d'où :

$$L_3\sin\theta_{32} + L_4\sin(\theta_{32}+\theta_{43}) = 0$$

$$\boxed{\lambda(t) = L_3\cos\theta_{32} + \sqrt{L_4^2 - L_3^2\sin^2\theta_{32}}}$$

### Q19
> [!INDICATION]
> λ est max en θ32 = 0 et min en θ32 = π. L'amplitude est la différence ; conclure en comparant à l'exigence 1.2.2.3 (diagramme, figure 2).

#### Solution
$$\lambda_{max} = L_3+L_4 = 92{,}5\ \text{mm}, \quad \lambda_{min} = L_4-L_3 = 67{,}5\ \text{mm}$$

$$\boxed{\Delta z = 2L_3 = 25\ \text{mm}}$$

Exigence 1.2.2.3 respectée : 25 mm ≥ 20 mm (amplitude minimale imposée).

### Q20
> [!INDICATION]
> Calculer L4/L3, constater qu'il est grand devant 1, puis développer la racine carrée à l'ordre 1 en (L3/L4)².

#### Solution
$\left(\dfrac{L_4}{L_3}\right)^2 = 6{,}4^2 \approx 41 \gg 1$ et $\sqrt{L_4^2 - L_3^2\sin^2\theta} = L_4\sqrt{1 - \frac{L_3^2}{L_4^2}\sin^2\theta} \approx L_4$ (erreur relative ≤ $\frac{L_3^2}{2L_4^2} \approx 1{,}2\ \%$), d'où :

$$\boxed{\lambda(t) \approx L_3\cos\theta_{32}(t) + L_4}$$

### Q21
> [!INDICATION]
> Comparer sur les figures 10–11 les courbes théorique et approchée de λ et λ̇ : l'écart est-il visible ?

#### Solution
Les courbes sont quasiment confondues (écart ≤ ~1,2 %) : **on adopte la loi approchée** pour la suite.

### Q22
> [!INDICATION]
> Dériver λ(t) = L3 cos θ32 + L4 par rapport au temps (chain rule : dθ32/dt = ω32).

#### Solution
$$\boxed{\dot\lambda(t) = -L_3\omega_{32}\sin\theta_{32}(t)}$$

### Q23
> [!INDICATION]
> |λ̇| est max pour sin θ32 = ±1 ; convertir 3 000 tr/min en rad/s (× 2π/60). Comparer à l'exigence 1.2.2.4 (figure 2) et à la loi exacte (figure 11).

#### Solution
$\omega_{32} = 100\pi \approx 314{,}16$ rad/s :

$$\lvert\dot\lambda\rvert_{max} = L_3\omega_{32} = 0{,}0125 \times 314{,}16 \approx \boxed{3{,}93\ \text{m/s}}$$

L'exigence 1.2.2.4 impose 4 m/s à ± 5 %, soit entre 3,8 et 4,2 m/s ; la loi exacte donne un maximum voisin (figure 11). **Oui, la loi simplifiée valide l'exigence 1.2.2.4** (3,93 m/s, à 1,8 % de 4 m/s).

> [!METHODE]
> Bielle-manivelle : loi exacte λ = L3 cosθ + √(L4² − L3² sin²θ) ; si L4/L3 ≳ 5, l'approximation λ ≈ L3 cosθ + L4 est excellente (erreur en (L3/L4)²) et donne λ̇ = −L3 ω sinθ.

**III.2 — Dynamique par le TEC (Q24–Q31).**

### Q24
> [!INDICATION]
> Lire sur la figure 12, uniquement pendant la phase de coupe : valeur moyenne, borne supérieure (max), borne inférieure (min).

#### Solution
Lecture figure 12 (image) : moyenne ≈ **−150 N**, max ≈ **−140 N**, min ≈ **−160 N**, en début de coupe (lectures graphiques).

### Q25
> [!INDICATION]
> L'exigence 1.2.1.1 (figure 2) porte sur la variation relative de l'effort de coupe : comparer l'écart à la moyenne à ± 10 %.

#### Solution
L'exigence tolère une variation de ± 10 %, soit ± 15 N autour de 150 N en valeur absolue ; l'effort s'écarte d'environ 10 N de sa moyenne (≈ 7 %) : **exigence 1.2.1.1 validée**, avec peu de marge en début de coupe.

### Q26
> [!INDICATION]
> Écrire T(3/R0), T(4/R0), T(5/R0) : pour 3, rotation autour de A (point de vitesse Va y0) + inertie J3 ; pour 5, translation de vitesse Va y0 + λ̇ z0. La bielle a masse et inertie nulles.

#### Solution
$$T_{3/R_0} = \frac{1}{2}M_3 V_a^2 + \frac{1}{2}J_3\omega_{32}^2, \qquad T_{4/R_0} = 0, \qquad T_{5/R_0} = \frac{1}{2}M_5(V_a^2 + \dot\lambda^2)$$

(le terme croisé de König pour la manivelle est nul car $\vec{V}(A) = V_a\vec{y_0} \perp \vec{\omega}\wedge\overrightarrow{AG_3}$).

### Q27
> [!INDICATION]
> Sommer les énergies cinétiques et remplacer λ̇ par −L3 ω32 sin θ32 : regrouper sous la forme ½ Jeq(θ32) ω32² + ½ Meq Va².

#### Solution
$$T_{S/R_0} = \frac{1}{2}\left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\omega_{32}^2 + \frac{1}{2}(M_3+M_5)V_a^2$$

$$\boxed{J_{eq}(\theta_{32}) = J_3 + M_5 L_3^2\sin^2\theta_{32}, \qquad M_{eq} = M_3 + M_5}$$

### Q28
> [!INDICATION]
> Liaisons parfaites → Pint = 0. Puissances extérieures : couple moteur (P = Cm ω32) et action du matelas sur la lame (P = F·V au point d'application, V = Va y0 + λ̇ z0).

#### Solution
$$\boxed{P_{int} = 0, \qquad P_{ext\to S/R_0} = C_m\omega_{32} + F_a V_a + F_c\dot\lambda}$$

### Q29
> [!INDICATION]
> TEC : dT/dt = Pext + Pint. Dériver T (attention, Jeq dépend de θ32 donc du temps), remplacer λ̇, isoler Cm.

#### Solution
$$\boxed{C_m(t) = \left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\dot\omega_{32} + M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32} + F_c L_3\sin\theta_{32} - \frac{F_a V_a}{\omega_{32}}}$$

### Q30
> [!INDICATION]
> En régime permanent ω̇32 = 0 : il reste les trois derniers termes ; vérifier la cohérence avec la formule de l'énoncé.

#### Solution
$$\boxed{C_m = F_c L_3\sin\theta_{32} + M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32} - \frac{F_a V_a}{\omega_{32}}}$$

### Q31
> [!INDICATION]
> Quels termes de Cm dépendent encore du temps en régime permanent ? Quel effet sur la structure ?

#### Solution
Les termes en $\sin\theta_{32}$ (bras de levier variable de l'effort de coupe) et en $\sin\theta_{32}\cos\theta_{32}$ (inertie de la lame) rendent $C_m$ périodique non constant : le couple résistant vu par le moteur fluctue, ce qui excite la structure périodiquement → **vibrations** (exigence 1.2.2.2 non satisfaite en version initiale).

#### Compléments de cours — Partie III (cinématique et TEC)

**Fermeture géométrique.** Pour une chaîne fermée $A\to B\to C\to A$, écrire $\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA}=\vec{0}$ en exprimant chaque vecteur dans la base fixe (via les angles de paramétrage), puis projeter : on obtient une équation sans la inconnue de position (projection sur x) et la loi cherchée (projection sur z).

**Bielle-manivelle.** $\lambda = L_3\cos\theta + \sqrt{L_4^2 - L_3^2\sin^2\theta}$ ; course $2L_3$ ; si $L_4 \gg L_3$, $\lambda \approx L_3\cos\theta + L_4$ et $\dot\lambda \approx -L_3\omega\sin\theta$.

**Énergie cinétique d'un ensemble.** $T = \sum_i \frac{1}{2}m_i V(G_i)^2 + \frac{1}{2}J_i\omega_i^2$ (König) ; pour un solide en rotation autour d'un axe passant par un point A de vitesse connue : $T = \frac{1}{2}mV_A^2 + m\vec{V_A}\cdot(\vec{\omega}\wedge\overrightarrow{AG}) + \frac{1}{2}J_A\omega^2$. **TEC** : $\frac{dT}{dt} = P_{ext} + P_{int}$ ; liaisons parfaites → $P_{int} = 0$ ; puissance d'un couple $C\vec{u}$ : $C\omega$ ; puissance d'une force $\vec{F}$ appliquée en un point de vitesse $\vec{V}$ : $\vec{F}\cdot\vec{V}$.

## Partie IV — Optimisation du comportement dynamique (version améliorée)

Cette partie identifie la cause des vibrations (Q32–Q35) puis dimensionne l'équilibrage (Q36–Q41) et valide (Q42–Q44). **Rappels de cours** : vitesse d'un point lié à un solide en rotation : $\vec{V}(P\in i/j) = \vec{\omega}_{ij}\wedge\overrightarrow{OP}$ (si O fixe dans j) ; résultante dynamique $\vec{R}_d(S/0) = \sum m_i\vec{A}(G_i/0)$ ; en régime permanent $\omega_{32}$ cte, dériver deux fois la position. **Rappel de l'énoncé** : $V_a = 0$, $\omega_{32} = 3\,000$ tr/min, $a_3 = 0{,}5$ mm, $M_3 = 350$ g, $a_5 = 120$ mm, $M_5 = 100$ g, loi approchée $\lambda = L_3\cos\theta_{32}+L_4$.

**IV.1 — Analyse du phénomène vibratoire (Q32–Q35).**

### Q32
> [!INDICATION]
> V(G3∈3/2) = ω32 y2 ∧ AG3 (rotation de la manivelle autour de A fixe dans 2). V(G5∈5/2) = V(C∈5/2) car G5 est fixe dans 5 et la lame est en translation selon z2.

#### Solution
$$\vec{V}(G_3\in 3/2) = a_3\omega_{32}\vec{x_3} = a_3\omega_{32}(\cos\theta_{32}\vec{x_2} - \sin\theta_{32}\vec{z_2})$$

$$\vec{V}(G_5\in 5/2) = \dot\lambda\,\vec{z_2} = -L_3\omega_{32}\sin\theta_{32}\,\vec{z_2}$$

### Q33
> [!INDICATION]
> Va = 0 donc la tête 2 est fixe dans R0. R_d = Σ m A(G/0) : dériver les vitesses de Q32 dans R0 en régime permanent (ω32 cte), avec λ̈ = −L3 ω32² cos θ32. La bielle 4 est négligée.

#### Solution
$$\boxed{\vec{R}_d(S/0) = -M_3 a_3\omega_{32}^2\sin\theta_{32}\,\vec{x_2} - (M_3 a_3 + M_5 L_3)\omega_{32}^2\cos\theta_{32}\,\vec{z_2}}$$

### Q34
> [!INDICATION]
> Max de |sin| et |cos| = 1. Convertir 3 000 tr/min en rad/s (× 2π/60 ≈ 314 rad/s), élever au carré, appliquer numériquement.

#### Solution
$$\lVert R_{d,x}\rVert_{max} = M_3 a_3\omega_{32}^2 \approx 17{,}3\ \text{N}$$

$$\lVert R_{d,z}\rVert_{max} = (M_3 a_3 + M_5 L_3)\omega_{32}^2 \approx 141\ \text{N}$$

### Q35
> [!INDICATION]
> Comparer les deux maxima et regarder quel terme domine dans la composante verticale : M3 a3 ou M5 L3 ?

#### Solution
141 N ≫ 17,3 N, et $M_5 L_3 = 1{,}25\times10^{-3}$ kg·m domine $M_3 a_3 = 1{,}75\times10^{-4}$ kg·m : **c'est la lame 5 qui est à l'origine des vibrations, essentiellement verticales (selon $\vec{z_2}$)**.

> [!METHODE]
> Pour identifier la pièce responsable de vibrations : calculer la résultante dynamique de chaque sous-ensemble et comparer les ordres de grandeur des composantes.

**IV.2 — Masses excentrées (Q36–Q41).**

### Q36
> [!INDICATION]
> Une roue située à l'intérieur de la boucle de courroie tourne dans le sens de la poulie motrice ; une roue entraînée par le dos de la courroie tourne en sens inverse.

#### Solution
Cas 1 et 2 : poulie et roues sont toutes à l'intérieur de la boucle, les deux masses tournent dans le **même sens** que le moteur. Cas 3 et 4 : le galet tendeur fait passer la courroie par son dos sur la roue de gauche ; la roue de droite tourne dans le sens du moteur, la roue de gauche en **sens inverse**.

### Q37
> [!INDICATION]
> Chaque masse crée un effort d'inertie tournant. Comparer, pour chaque cas, les composantes verticales et horizontales des deux efforts.

#### Solution
- **Cas 1** (même sens, masses en phase) : composantes verticales ajoutées, compensation possible, mais vibrations horizontales créées ;
- **Cas 2** (même sens, masses opposées) : les deux efforts s'annulent à chaque instant, aucune compensation ;
- **Cas 3** (sens contraires, masses symétriques par rapport à la verticale) : composantes verticales ajoutées, horizontales annulées, compensation possible ;
- **Cas 4** (sens contraires, une masse en haut quand l'autre est en bas) : composantes verticales annulées, aucune compensation, et vibrations horizontales créées.

### Q38
> [!INDICATION]
> Chercher le cas qui compense la verticale sans rien ajouter à l'horizontale.

#### Solution
On retient le **cas 3**, seul à compenser les vibrations verticales sans créer de vibrations horizontales (masses en haut quand la lame est en bas).

### Q39
> [!INDICATION]
> Chaque masse m, à la distance r = 8 mm de son axe (figure 15), tourne à ω32 aux angles θd et θg. Position = r(sinθ x2 + cosθ z2) ; accélération = dérivée seconde en régime permanent = −eω32²(sinθ x2 + cosθ z2). Sommer pour les deux masses.

#### Solution
$$\boxed{\vec{R}_d(\text{masses}) = -mr\omega_{32}^2\left[(\sin\theta_d+\sin\theta_g)\vec{x_2} + (\cos\theta_d+\cos\theta_g)\vec{z_2}\right]}$$

### Q40
> [!INDICATION]
> Annuler la composante selon x2 : sin θd + sin θg = 0. Quelles relations entre θd et θg ?

#### Solution
$$\boxed{\theta_g = -\theta_d \quad (2\pi\ \text{près})}$$

(masses symétriques par rapport à $\vec{z_2}$).

### Q41
> [!INDICATION]
> Avec θg = −θd, il reste R_d,z = −2meω32² cos θd. Pour annuler la composante verticale totale, placer les masses en opposition de phase avec la manivelle (θd = θ32 + π) et égaler les coefficients de ω32² cos θ32.

#### Solution
Avec $r = 8$ mm et les masses calées en opposition avec la manivelle, la composante verticale totale a pour maximum $\lvert M_3 a_3 + M_5 L_3 - 2mr\rvert\,\omega_{32}^2$. L'exigence 1.2.2.2 la limite à 40 N :

$$\boxed{m \geq \frac{M_3 a_3 + M_5 L_3 - 40/\omega_{32}^2}{2r} = \frac{1{,}425\times10^{-3} - 4{,}05\times10^{-4}}{0{,}016} \approx 64\ \text{g}}$$

(et $m \leq 114$ g). L'équilibrage vertical est complet, quelle que soit la vitesse, pour :

$$\boxed{m = \frac{M_3 a_3 + M_5 L_3}{2r} = \frac{1{,}425\times10^{-3}}{0{,}016} \approx 89\ \text{g}}$$

**IV.3 — Validation (Q42–Q44).**

### Q42
> [!INDICATION]
> Dans l'expression de Q33, comment dépend la résultante dynamique de ω32 ? Si la vitesse double, que devient l'effort dynamique ?

#### Solution
$R_d \propto \omega_{32}^2$ : **doubler la vitesse de rotation (de 3 000 à 6 000 tr/min) multiplie par 4 les efforts d'inertie** : sans équilibrage, l'effort de coupe et ses fluctuations devraient augmenter fortement avec la vitesse.

### Q43
> [!INDICATION]
> Relire la figure 16 : que valent vibrations et variation d'effort de coupe pour la version améliorée à 6 000 tr/min ?

#### Solution
Sur la figure 16, la version améliorée à 6 000 tr/min présente un effort de coupe d'environ −88 N, plus faible en valeur absolue que celui de la version initiale à 3 000 tr/min (environ −150 N) et plus régulier, alors que les efforts d'inertie auraient dû quadrupler. Les masses excentrées **compensent donc la composante verticale de la résultante dynamique** : elles permettent de doubler la vitesse de coupe en réduisant les vibrations (exigence 1.2.2.2) et les variations de l'effort de coupe (exigence 1.2.1.1).

### Q44
> [!INDICATION]
> Reprendre la démarche dans l'ordre : cinématique → TEC → résultante dynamique → identification → équilibrage → validation, en une dizaine de lignes structurées.

#### Solution
(1) La cinématique du bielle-manivelle donne $\lambda \approx L_3\cos\theta_{32}+L_4$ et $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$. (2) Le TEC montre qu'en régime permanent le couple moteur n'est pas constant (termes en $F_c L_3\sin\theta_{32}$ et $M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32}$). (3) La résultante dynamique de S vaut $-M_3a_3\omega_{32}^2\sin\theta_{32}\vec{x_2} - (M_3a_3+M_5L_3)\omega_{32}^2\cos\theta_{32}\vec{z_2}$ : à 3 000 tr/min, ≈ 17 N selon $\vec{x_2}$ et ≈ 141 N selon $\vec{z_2}$, proportionnelle à $\omega_{32}^2$ → la **lame** est la cause principale des vibrations verticales. (4) Deux masses excentrées synchronisées sur le moteur, symétriques ($\theta_g=-\theta_d$) et en opposition de phase, de masse $m=(M_3a_3+M_5L_3)/(2r) \approx 89$ g (cas 3 du DR5), annulent cette composante verticale. (5) La figure 16 valide la solution : à 6 000 tr/min, l'effort de coupe de la version améliorée (environ −88 N) est plus faible et plus régulier que celui de la version initiale à 3 000 tr/min (environ −150 N). Les exigences 1.2.2.2 (résultante dynamique d'au plus 40 N) et 1.2.1.1 (variation de ± 10 %) sont respectées.

#### Compléments de cours — Partie IV (résultante dynamique et équilibrage)

**Résultante dynamique.** $\vec{R}_d(S/0) = \dfrac{d\vec{p}(S/0)}{dt} = \sum_i m_i\vec{A}(G_i/0)$. En régime permanent ($\omega$ cte), pour un point en rotation uniforme autour de O : $\vec{A} = -\omega^2\overrightarrow{OG}$ (accélération centripète). Les composantes de $\vec{R}_d$ sont les efforts d'inertie transmis au bâti : ils varient périodiquement et provoquent les vibrations.

**Équilibrage.** Pour annuler une composante de $\vec{R}_d$, ajouter des masses excentrées tournant à la même vitesse, en opposition de phase, avec $m e$ (masse × excentricité) égal au moment statique à compenser : ici $2me = M_3a_3 + M_5L_3$, les deux masses étant symétriques ($\theta_g = -\theta_d$) pour annuler aussi la composante horizontale.

**Loi en ω².** Toute résultante dynamique d'inertie varie comme $\omega^2$ : doubler la vitesse quadruple les efforts transmis — d'où l'intérêt de l'équilibrage avant d'augmenter la cadence.

## Bilan

**Méthodes à retenir** :

- Asservissement : schéma-bloc (consigne → adaptateur → comparateur → correcteur → actionneur → capteur), Laplace à CI nulles, $H_m$ du 2nd ordre de gain $1/k_e$ ; codeur à N fentes : $f = N N_m/60$, quadrature (T/4), erreur de comptage $2\pi/(2N)$ ; PI = erreur statique nulle, $K_p$ = rapidité (Q1–Q10).
- Cinématique des solides : fermeture géométrique projetée, angles qui s'ajoutent (axes parallèles), bielle-manivelle $\lambda = L_3\cos\theta + \sqrt{L_4^2-L_3^2\sin^2\theta} \approx L_3\cos\theta + L_4$ si $L_4\gg L_3$, course $2L_3$, $\dot\lambda = -L_3\omega\sin\theta$ (Q17–Q23).
- Dynamique : TEC sur l'ensemble S, $T = \frac{1}{2}J_{eq}(\theta)\omega^2 + \frac{1}{2}M_{eq}V_a^2$ avec $J_{eq} = J_3 + M_5L_3^2\sin^2\theta_{32}$, $M_{eq} = M_3+M_5$ ; $P_{int}=0$ (liaisons parfaites) ; couple moteur en régime permanent non constant → vibrations (Q24–Q31).
- Vibrations : $\vec{R}_d = \sum m_i\vec{A}(G_i/0)$, composantes en $\omega^2\sin\theta$ et $\omega^2\cos\theta$ ; maxima $M_3a_3\omega^2 \approx 17$ N et $(M_3a_3+M_5L_3)\omega^2 \approx 141$ N à 3 000 tr/min → la lame est en cause ; équilibrage par masses excentrées : $\theta_g=-\theta_d$, $m=(M_3a_3+M_5L_3)/(2e)$, efforts en $\omega^2$ (Q32–Q44).

**Pré-requis à revoir** : transformée de Laplace et fonctions de transfert (1er/2nd ordre, erreur statique, intégrateur), cinématique du solide (fermetures, champ des vitesses, accélérations), TEC et puissances, torseurs et résultante dynamique, encodage en quadrature.

**Questions classiques transposables** : Q3 (fonction de transfert d'un moteur CC), Q4/Q7 (codeur : fréquences et résolution), Q8–Q10 (choix d'un PI sur critères), Q18–Q20 (bielle-manivelle et approximation), Q27–Q30 (TEC avec inertie équivalente variable), Q33–Q34 (résultante dynamique et ordres de grandeur), Q39–Q41 (équilibrage par masses excentrées).

**Lectures graphiques** : les valeurs tirées des figures 4, 12 et 16 (Q8–Q10, Q24–Q25, Q43) sont approchées ; les conclusions n'en dépendent pas à quelques pour cent près.
