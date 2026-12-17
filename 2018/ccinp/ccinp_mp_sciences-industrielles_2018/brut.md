# CCINP MP — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f3e6878faa346a0961120897b882a57e377ba44#diff-d76fedcb162fd7a155c7fd57a752e98d76641f8eb9edd4de032b385074cf58cf) |

## Présentation du sujet

Épreuve spécifique de Sciences industrielles, filière MP (repère MPSI007), concours CCINP, session 2018 (jeudi 3 mai, 14 h – 18 h, durée 4 h, calculatrices autorisées). Le sujet porte sur la **tête de coupe de tissus Lectra** d'une table de découpe automatisée (table 0, bras transversal 1, tête de coupe 2).

**Quatre parties indépendantes** :

- **Partie I — Modélisation du comportement du moteur de coupe** (Q1–Q10) : asservissement en vitesse du moteur à courant continu (schéma bloc, modèle de Laplace), codeur incrémental (chronogrammes, diagramme d'états, erreur de comptage), correcteur PI et critères de l'exigence 1.2.2.1 ;
- **Partie II — Optimisation de la réalisation d'un patron (partie informatique, Python)** (Q11–Q16) : algorithme de non-recouvrement des pièces par polygones de non-recouvrement (NFP) de deux polygones convexes ;
- **Partie III — Modélisation du comportement mécanique de la tête de coupe** (Q17–Q31) : cinématique du système bielle-manivelle (loi λ(θ32), amplitude, approximation L4 ≫ L3, loi en vitesse), puis dynamique par le théorème de l'énergie cinétique (énergie cinétique équivalente, couple moteur en régime permanent) ;
- **Partie IV — Optimisation du comportement dynamique (version améliorée)** (Q32–Q44) : résultante dynamique de l'ensemble {3, 4, 5}, identification de la pièce responsable des vibrations, équilibrage par deux masses excentrées synchronisées, validation sur l'effort de coupe, synthèse.

**Lectures graphiques** : les valeurs tirées des figures 4, 12 et 16 et des tracés de λ et λ̇ (figures 10–11) sont des lectures approchées ; les documents réponse DR1–DR5, à compléter sur la copie, sont décrits en texte.

## Partie I — Modélisation du comportement du moteur de coupe

**I.1 — Modélisation du comportement du moteur (Q1–Q3).**

### Q1
#### Solution
Schéma-bloc fonctionnel complété (DR1) :

```
ωcons ──[adaptateur]──> ucons ──>(+)──> ε ──[correcteur-variateur]──> um ──[moteur]──> ωm
                                   ^−                                                │
                                   └──────[capteur-conditionneur]──< umes <─────────┘
```

- **adaptateur** : convertit la consigne de vitesse ωcons(t) en tension de consigne ucons(t) ;
- **comparateur** : ε(t) = ucons(t) − umes(t) ;
- **correcteur-variateur** : transforme ε(t) en tension d'alimentation du moteur um(t) ;
- **moteur** : entrée um(t), sortie ωm(t), de fonction de transfert Hm(p) = Ωm(p)/Um(p) ;
- **capteur-conditionneur** : codeur incrémental associé à son conditionneur, délivre umes(t), image de ωm(t).

### Q2
#### Solution
Transformée de Laplace des quatre équations, conditions initiales nulles :

$$U_m(p) = (R + Lp)\,I(p) + E(p)$$

$$Jp\,\Omega_m(p) = C_m(p) + C_r(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

### Q3
#### Solution
Avec $C_r(t) = 0$ : $I(p) = \dfrac{Jp}{k_c}\,\Omega_m(p)$, puis :

$$U_m(p) = \left[\frac{(R+Lp)\,Jp}{k_c} + k_e\right]\Omega_m(p)$$

$$H_m(p) = \frac{\Omega_m(p)}{U_m(p)} = \frac{k_c}{LJ\,p^2 + RJ\,p + k_e k_c}$$

soit, sous forme canonique :

$$\boxed{H_m(p) = \frac{1/k_e}{1 + \dfrac{RJ}{k_e k_c}\,p + \dfrac{LJ}{k_e k_c}\,p^2}}$$

Gain statique $1/k_e$, ordre 2, avec $\omega_0 = \sqrt{\dfrac{k_e k_c}{LJ}}$ et $\dfrac{2z}{\omega_0} = \dfrac{RJ}{k_e k_c}$.

**I.2 — Analyse du comportement de la chaîne de mesure (Q4–Q7).**

### Q4
#### Solution
À $N_m = 3\,000$ tr/min, la fréquence de rotation vaut $f_{rot} = \dfrac{3\,000}{60} = 50$ tr/s. La piste extérieure comporte $N = 2\,500$ fentes, donc la fréquence du signal $a$ vaut :

$$f_a = N f_{rot} = 2\,500 \times 50 = 125\,000\ \text{Hz} = 125\ \text{kHz}$$

La période du signal $a$ vaut donc $1/f_a = 8\ \mu$s. Sur le DR2, $T_1$ est la durée de l'état haut de $a$ (passage d'une fente), soit une demi-période, fentes et zones opaques ayant la même largeur (rapport cyclique 1/2 sur le chronogramme) :

$$\boxed{T_1 = \frac{1}{2f_a} = 4\ \mu\text{s}}$$

$T_2$ est le retard de $b$ sur $a$ ; les deux récepteurs étant décalés d'un quart de largeur de fente (2 carreaux pour 8 sur le DR2) :

$$\boxed{T_2 = \frac{T_1}{4} = 1\ \mu\text{s}}$$

### Q5
#### Solution
- **$N_m = 1\,500$ tr/min** : $f_a = 2\,500 \times 25 = 62{,}5$ kHz, d'où $T_1 = 8\ \mu$s et $T_2 = 2\ \mu$s : chronogramme identique à celui de 3 000 tr/min, dilaté d'un facteur 2 sur la même échelle de temps (un carreau = 0,5 µs : $a$ à 1 pendant 16 carreaux puis à 0 pendant 16 carreaux, $b$ identique mais retardé de 4 carreaux).
- **$N_m = -3\,000$ tr/min** : mêmes durées qu'à 3 000 tr/min ($T_1 = 4\ \mu$s, $T_2 = 1\ \mu$s) mais l'ordre des fronts est inversé : $b$ est en avance de $T_2$ sur $a$ (au lieu d'être en retard). $a$ est à 1 pendant 8 carreaux puis à 0 pendant 8 carreaux ; $b$ vaut déjà 1 à $t = 0$, retombe au carreau 6, remonte au carreau 14, etc.

### Q6
#### Solution
Transitions du diagramme d'états (DR3), entrées $a$, $b$, pulse_a, pulse_b :

- état « sens positif » → « sens négatif » (do/ sens_mot = 0) sur **(pulse_a et b = 1)** ou **(pulse_b et a = 0)** ;
- état « sens négatif » → « sens positif » (do/ sens_mot = 1) sur **(pulse_a et b = 0)** ou **(pulse_b et a = 1)**.

Justification : en rotation positive, un front montant de $a$ se produit alors que $b = 0$ ($b$ en retard sur $a$) ; c'est l'inverse en rotation négative.

### Q7
#### Solution
Le comptage des fronts montants d'une voie (pulse_a) donne une impulsion par fente, soit $N = 2\,500$ impulsions par tour : $\theta_m$ n'est connu qu'à un pas près. L'erreur maximale vaut donc :

$$\Delta\theta_{max} = \frac{2\pi}{N} = \frac{2\pi}{2\,500}$$

$$\boxed{\Delta\theta_{max} \approx 2{,}5 \times 10^{-3}\ \text{rad}}$$

(soit environ 0,14°. Compter aussi les fronts montants de $b$ ne divise pas ce pas par deux : $b$ n'est décalé que d'un huitième de période, l'intervalle le plus long entre deux fronts reste $\tfrac{7}{8}$ du pas, soit environ $2{,}2 \times 10^{-3}$ rad.)

**I.3 — Optimisation des performances de l'asservissement (Q8–Q10).**

### Q8
#### Solution
Un correcteur PI ($K_i \neq 0$) comporte un intégrateur dans la chaîne directe : l'erreur statique en boucle fermée est **nulle** pour une entrée échelon. Inversement, avec $K_i = 0$ (correcteur proportionnel pur), il subsiste une erreur statique non nulle.

Sur la figure 4, seule la **courbe ③** tend vers $N_0 = 3\,000$ tr/min : **$K_i \neq 0$**. Les **courbes ① et ②** se stabilisent à environ 550 tr/min et 2 100 tr/min, avec une erreur statique : **$K_i = 0$**.

### Q9
#### Solution
Pour les courbes ① et ② ($K_i = 0$, correcteur proportionnel pur), augmenter $K_p$ augmente le gain de boucle, donc **diminue l'erreur statique** (et rend la réponse plus vive et plus oscillante). La **courbe ②**, la plus proche de la consigne (erreur d'environ 900 tr/min contre 2 450 tr/min pour ①) et la plus oscillante, correspond au **plus grand $K_p$**.

### Q10
#### Solution
L'exigence 1.2.2.1 (figure 2) impose, à 3 000 tr/min : précision absolue (erreur statique nulle), dépassement maximal de 20 %, rapidité de 0,5 s, stabilité absolue. Lectures sur la figure 4 :

| Courbe | Erreur statique | Premier dépassement | Temps de réponse à 5 % | Stabilité |
|---|---|---|---|---|
| ① | ≈ 2 450 tr/min | ≈ 45 % de la valeur finale | ≈ 0,02 s | stable |
| ② | ≈ 900 tr/min | ≈ 60 % de la valeur finale | ≈ 0,03 s | stable |
| ③ | nulle | pic à ≈ 3 500 tr/min, soit ≈ 17 % | ≈ 0,045 s | stable |

**Conclusion** : les trois réglages sont stables et rapides (temps de réponse très inférieur à 0,5 s), mais ① et ② ne sont pas précis. On adopte le **correcteur PI ($K_i \neq 0$) de la courbe ③**, le seul à respecter les quatre critères (erreur nulle, dépassement d'environ 17 % < 20 %).

## Partie II — Optimisation de la réalisation d'un patron (partie informatique)

**Convention** : un polygone est une liste de points `[x, y]`, le dernier répétant le premier (si la liste est stockée en deux lignes, abscisses puis ordonnées, remplacer `P[k]` par `[P[0][k], P[1][k]]`).

Rappel de ce que contient le texte : le non-recouvrement des pièces est testé par les **polygones de non-recouvrement (NFP)** — trajectoire du point de référence de P2 telle que P1 et P2 soient en contact avec P2 à l'extérieur de P1 ; si le point de référence est à l'intérieur du NFP, il y a collision. Pour deux polygones convexes P1 (m segments, orienté anti-horaire) et P2 (n segments, orienté horaire), le NFP s'obtient en centrant tous les segments orientés en un même point, en les ordonnant suivant leur pente, puis en les concaténant (au plus m + n segments). Chaque polygone est une liste de sommets ordonnés, le premier sommet étant l'origine (0, 0) ; les procédures Orientation(A,B) (angle entre 0 et 2π) et Norme(A,B) sont fournies. Le DR4 contient l'algorithme et l'algorigramme d'un tri.

**II.1 — Construction du polygone de non-recouvrement (Q11–Q15).**

### Q11
#### Solution
```python
segNFP = []
for i in range(len(P1) - 1):          # segments de P1, sens anti-horaire
    segNFP.append([Orientation(P1[i], P1[i + 1]), Norme(P1[i], P1[i + 1])])
for i in range(len(P2) - 1, 0, -1):   # segments de P2, lus en sens horaire
    segNFP.append([Orientation(P2[i], P2[i - 1]), Norme(P2[i], P2[i - 1])])
```

### Q12
#### Solution
Algorigramme du DR4 complété (flèches et issues des tests) :

- `j = i − 1` → test `j ≥ 0` ;
- test `j ≥ 0` : **oui** → test `tab[j] > temp` ; **non** → `tab[j+1] = temp` ;
- test `tab[j] > temp` : **oui** → `tab[j+1] = tab[j]`, puis `j = j − 1`, puis retour au test `j ≥ 0` ; **non** → `tab[j+1] = temp` ;
- `tab[j+1] = temp` → `i = i + 1` → test `i = N` : **oui** → Fin ; **non** → retour à `temp = tab[i]`.

### Q13
#### Solution
C'est le **tri par insertion**. Pire des cas (tableau trié en ordre décroissant) : au rang $i$, la boucle interne décale $i$ éléments, soit $N(N-1)/2$ comparaisons, complexité **$O(N^2)$**. Meilleur des cas (tableau déjà trié) : une seule comparaison par rang, complexité **$O(N)$**.

### Q14
#### Solution
```python
from math import cos, sin

NFP = [[0, 0]]
for seg in segNFP_tri:
    x = NFP[-1][0] + seg[1] * cos(seg[0])
    y = NFP[-1][1] + seg[1] * sin(seg[0])
    NFP.append([x, y])
```

Chaque point se déduit du précédent en ajoutant le vecteur de norme `seg[1]` et d'orientation `seg[0]`. Le premier point est pris à l'origine (le polygone est construit à une translation près, fixée par le point de référence de P2). La somme des vecteurs de chaque polygone fermé étant nulle, le dernier point retombe sur le premier.

### Q15
#### Solution
Avec $N = m + n$ segments : la construction de `segNFP` (Q11) et celle des points (Q14) sont en $O(N)$ ; le tri par insertion est en $O(N)$ au mieux et en $O(N^2)$ au pire. La méthode globale est donc en **$O(m+n)$ dans le meilleur des cas** et en **$O((m+n)^2)$ dans le pire des cas**.

**II.2 — Condition de non-recouvrement (Q16).**

### Q16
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

L'angle orienté sous lequel $M$ voit deux sommets consécutifs est la différence de deux orientations, ramenée dans $]-\pi, \pi]$. Si $M$ est strictement à l'intérieur, les angles font un tour complet : la somme vaut $\pm 2\pi$ (nulle modulo $2\pi$, d'où la formulation de l'énoncé) et la fonction renvoie `True`. Si $M$ est à l'extérieur, la somme est nulle et la fonction renvoie `False`. Complexité linéaire en le nombre de sommets.

## Partie III — Modélisation du comportement mécanique de la tête de coupe

**III.1 — Comportement cinématique (Q17–Q23).** Système bielle-manivelle : manivelle 3 (pivot avec la tête 2 en A, d'axe $\vec{y_2}$, angle $\theta_{32}$), bielle 4 (pivots en B et C), lame 5 (glissière avec la tête 2, de direction $\vec{z_2}$, paramètre $\lambda(t)$) ; $AB = L_3\vec{z_3}$ avec $L_3 = 12{,}5$ mm, $BC = L_4\vec{z_4}$ avec $L_4 = 80$ mm, $AC = \lambda(t)\vec{z_2}$.

### Q17
#### Solution
Toutes les liaisons pivot ont des axes parallèles à $\vec{y_2}$. Les angles étant définis par $\theta_{32} = (\vec{z_2},\vec{z_3})$, $\theta_{43} = (\vec{z_3},\vec{z_4})$ et $\theta_{54} = (\vec{z_4},\vec{z_2})$, la composition des rotations autour d'axes parallèles donne :

$$\boxed{\theta_{32}(t) + \theta_{43}(t) + \theta_{54}(t) = 0 \quad (\text{à } 2\pi \text{ près})}$$

### Q18
#### Solution
Fermeture géométrique de la chaîne $A \to B \to C \to A$ :

$$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}$$

soit $L_3\vec{z_3} + L_4\vec{z_4} - \lambda\vec{z_2} = \vec{0}$. Avec $(\vec{z_2},\vec{z_4}) = \theta_{32}+\theta_{43}$, la projection sur $\vec{x_2}$ donne :

$$L_3\sin\theta_{32} + L_4\sin(\theta_{32}+\theta_{43}) = 0$$

et sur $\vec{z_2}$ :

$$\boxed{\lambda(t) = L_3\cos\theta_{32}(t) + L_4\cos(\theta_{32}(t)+\theta_{43}(t)) = L_3\cos\theta_{32}(t) + \sqrt{L_4^2 - L_3^2\sin^2\theta_{32}(t)}}$$

### Q19
#### Solution
$\lambda$ est maximale pour $\theta_{32} = 0$ et minimale pour $\theta_{32} = \pi$ :

$$\lambda_{max} = L_3 + L_4 = 92{,}5\ \text{mm}, \qquad \lambda_{min} = L_4 - L_3 = 67{,}5\ \text{mm}$$

$$\boxed{\Delta z = \lambda_{max} - \lambda_{min} = 2L_3 = 25\ \text{mm}}$$

**Conclusion** : l'amplitude des oscillations de la lame vaut 25 mm, supérieure à l'amplitude minimale de 20 mm imposée par l'exigence 1.2.2.3, qui est donc respectée.

### Q20
#### Solution
$$\left(\frac{L_4}{L_3}\right)^2 = \left(\frac{80}{12{,}5}\right)^2 = 6{,}4^2 \approx 41 \gg 1$$

Donc $\dfrac{L_3^2}{L_4^2} \approx 0{,}024 \ll 1$ et :

$$\sqrt{L_4^2 - L_3^2\sin^2\theta_{32}} = L_4\sqrt{1 - \frac{L_3^2}{L_4^2}\sin^2\theta_{32}} \approx L_4\left(1 - \frac{L_3^2}{2L_4^2}\sin^2\theta_{32}\right) \approx L_4$$

avec une erreur relative maximale $\dfrac{L_3^2}{2L_4^2} \approx 1{,}2\ \%$. D'où :

$$\boxed{\lambda(t) \approx L_3\cos\theta_{32}(t) + L_4}$$

### Q21
#### Solution
Sur les figures 10 et 11, les courbes théorique et approchée de $\lambda$ et de $\dot\lambda$ restent très proches sur un tour : mêmes extremums, écart d'au plus 1 mm environ sur $\lambda$ (1,2 % de $L_4$). **On adopte donc la loi approchée $\lambda(t) = L_3\cos\theta_{32}(t) + L_4$ pour la suite de l'étude.**

### Q22
#### Solution
Par dérivation de la loi simplifiée, avec $\omega_{32} = \dot\theta_{32}$ :

$$\boxed{\dot\lambda(t) = -L_3\,\omega_{32}\sin\theta_{32}(t)}$$

### Q23
#### Solution
La vitesse de coupe est maximale en valeur absolue pour $\sin\theta_{32} = \pm 1$. À $\dot\theta_{32} = 3\,000$ tr/min $= 100\pi \approx 314{,}16$ rad/s :

$$\lvert\dot\lambda\rvert_{max} = L_3\,\omega_{32} = 12{,}5 \times 10^{-3} \times 314{,}16 \approx 3{,}93\ \text{m/s}$$

L'exigence 1.2.2.4 impose une vitesse de coupe maximale de 4 m/s à ± 5 %, soit entre 3,8 et 4,2 m/s. La loi exacte donne un maximum voisin (figure 11 : environ 4 m/s).

**Conclusion** : oui, la simplification de la loi en vitesse permet de valider l'exigence 1.2.2.4 ($\lvert\dot\lambda\rvert_{max} \approx 3{,}93$ m/s, à 1,8 % de 4 m/s).

**III.2 — Comportement dynamique (Q24–Q31).**

### Q24
#### Solution
Lecture sur la figure 12, pendant la phase de coupe : l'effort de coupe vaut en moyenne environ **−150 N**, avec un maximum d'environ **−140 N** et un minimum d'environ **−160 N**, atteint en début de coupe (lectures graphiques).

### Q25
#### Solution
L'exigence 1.2.1.1 impose une variation de l'effort de coupe de ± 10 % au plus durant la phase de coupe, soit ± 15 N autour de la moyenne de 150 N en valeur absolue. L'effort mesuré s'écarte d'environ 10 N de sa moyenne (≈ 7 %) : **l'exigence 1.2.1.1 est validée**, avec peu de marge en début de coupe.

### Q26
#### Solution
- **Manivelle 3** (rotation de $\omega_{32}$ autour de $(A,\vec{y_2})$ ; le point A est animé de $\vec{V}(A/0) = V_a\vec{y_0}$, colinéaire à l'axe de rotation $\vec{y_2}$, donc orthogonal à $\vec{\omega}_{32}\wedge\overrightarrow{AG_3}$ : le terme croisé est nul, et $J_3$ est le moment d'inertie par rapport à l'axe $(A,\vec{y_2})$) :

$$T_{3/R_0} = \frac{1}{2}M_3 V_a^2 + \frac{1}{2}J_3\,\omega_{32}^2$$

- **Bielle 4** (masse et inertie négligées) : $T_{4/R_0} = 0$ ;
- **Lame 5** (translation, $\vec{V}(\text{lame}/0) = V_a\vec{y_0} + \dot\lambda\,\vec{z_0}$) :

$$T_{5/R_0} = \frac{1}{2}M_5\left(V_a^2 + \dot\lambda^2\right)$$

### Q27
#### Solution
Avec $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$ :

$$T_{S/R_0} = \frac{1}{2}\left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\omega_{32}^2 + \frac{1}{2}(M_3+M_5)V_a^2$$

$$\boxed{J_{eq}(\theta_{32}) = J_3 + M_5 L_3^2\sin^2\theta_{32} \qquad M_{eq} = M_3 + M_5}$$

### Q28
#### Solution
Liaisons parfaites, donc :

$$\boxed{P_{int} = 0}$$

Actions extérieures à S : couple moteur $C_m\vec{y_2}$ sur la manivelle 3, et action du matelas sur la lame $\vec{F}_{matelas\to lame} = F_a\vec{y_0} + F_c\vec{z_0}$ (pesanteur négligée). Les actions de la tête 2 sur S (pivot en A, glissière de la lame) sont celles de liaisons parfaites : l'énoncé leur attribue une puissance nulle. D'où :

$$\boxed{P_{ext\to S/R_0} = C_m\,\omega_{32} + F_a V_a + F_c\,\dot\lambda}$$

Remarque : en toute rigueur, si $V_a \neq 0$, ces actions de liaison développent dans $R_0$ la puissance $-F_a V_a$ (la tête 2 se déplace à vitesse constante), ce qui supprimerait le terme $F_a V_a$ ; on garde ici le bilan de l'énoncé, qui mène à la formule de Q30.

### Q29
#### Solution
Théorème de l'énergie cinétique : $\dfrac{dT_{S/R_0}}{dt} = P_{ext\to S/R_0} + P_{int}$. Avec $V_a$ constante et $\omega_{32}$ variable :

$$\frac{dT}{dt} = \left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\omega_{32}\dot\omega_{32} + M_5 L_3^2\omega_{32}^3\sin\theta_{32}\cos\theta_{32}$$

En remplaçant $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$ et en isolant $C_m$ :

$$\boxed{C_m(t) = \left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\dot\omega_{32} + M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32} + F_c L_3\sin\theta_{32} - \frac{F_a V_a}{\omega_{32}}}$$

### Q30
#### Solution
En régime permanent, $\dot\omega_{32} = 0$ :

$$C_m = F_c\,L_3\sin\theta_{32} + M_5 L_3^2\,\omega_{32}^2\sin\theta_{32}\cos\theta_{32} - \frac{F_a V_a}{\omega_{32}}$$

soit, en factorisant $L_3\sin\theta_{32}$ et avec $\omega_{32} = \dot\theta_{32}$, l'expression de l'énoncé :

$$\boxed{C_m = \left[F_c + M_5 L_3\,\dot\theta_{32}^2\cos\theta_{32}\right]L_3\sin\theta_{32} - \frac{F_a V_a}{\dot\theta_{32}}}$$

### Q31
#### Solution
Le couple moteur n'est pas constant en régime permanent à cause des termes périodiques en $\sin\theta_{32}$ (transmission de l'effort de coupe $F_c$ avec un bras de levier $L_3\sin\theta_{32}$ variable) et en $\sin\theta_{32}\cos\theta_{32}$ (terme inertiel de la lame). **Conséquence** : le couple résistant vu par le moteur varie au cours d'un cycle, ce qui entretient des efforts périodiques transmis à la structure — c'est l'origine des **vibrations** du système (exigence 1.2.2.2 non satisfaite en version initiale).

## Partie IV — Optimisation du comportement dynamique de la tête de coupe

**IV.1 — Analyse du phénomène vibratoire (Q32–Q35).** Hypothèses : régime permanent $\dot\theta_{32} = \omega_{32} = 3\,000$ tr/min $\approx 314{,}16$ rad/s, $V_a = 0$, problème plan dans $(A,\vec{x_2},\vec{z_2})$, $AG_3 = a_3\vec{z_3}$ ($a_3 = 0{,}5$ mm, $M_3 = 0{,}35$ kg), $CG_5 = a_5\vec{z_0}$ ($a_5 = 120$ mm, $M_5 = 0{,}1$ kg), bielle 4 négligée, loi approchée $\lambda = L_3\cos\theta_{32} + L_4$.

### Q32
#### Solution
$$\vec{V}(G_3 \in 3/2) = \vec{\omega}_{32}\wedge\overrightarrow{AG_3} = \omega_{32}\vec{y_2}\wedge a_3\vec{z_3}$$

$$\boxed{\vec{V}(G_3 \in 3/2) = a_3\omega_{32}\,\vec{x_3} = a_3\omega_{32}\left(\cos\theta_{32}\,\vec{x_2} - \sin\theta_{32}\,\vec{z_2}\right)}$$

La lame 5 étant en translation par rapport à 2 suivant $\vec{z_2}$ :

$$\boxed{\vec{V}(G_5 \in 5/2) = \dot\lambda\,\vec{z_2} = -L_3\omega_{32}\sin\theta_{32}\,\vec{z_2}}$$

### Q33
#### Solution
Avec $V_a = 0$, la tête 2 est fixe par rapport à R0 ; en dérivant dans R0 (régime permanent, $\omega_{32}$ cte) :

$$\vec{A}(G_3/0) = -a_3\omega_{32}^2\,\vec{z_3} = -a_3\omega_{32}^2\left(\sin\theta_{32}\,\vec{x_2} + \cos\theta_{32}\,\vec{z_2}\right)$$

$$\vec{A}(G_5/0) = \ddot\lambda\,\vec{z_2} = -L_3\omega_{32}^2\cos\theta_{32}\,\vec{z_2}$$

La résultante dynamique de $S = \{3,4,5\}$ (bielle 4 négligée) vaut $\vec{R}_d(S/0) = M_3\vec{A}(G_3/0) + M_5\vec{A}(G_5/0)$ :

$$\boxed{\vec{R}_d(S/0) = -M_3 a_3\omega_{32}^2\sin\theta_{32}\,\vec{x_2} - \left(M_3 a_3 + M_5 L_3\right)\omega_{32}^2\cos\theta_{32}\,\vec{z_2}}$$

### Q34
#### Solution
Les maxima des valeurs absolues des deux composantes sont :

$$\boxed{\lVert R_{d,x}\rVert_{max} = M_3 a_3\omega_{32}^2}$$

$$\boxed{\lVert R_{d,z}\rVert_{max} = \left(M_3 a_3 + M_5 L_3\right)\omega_{32}^2}$$

Application numérique, avec $\omega_{32}^2 = (100\pi)^2 \approx 9{,}87 \times 10^4$ rad²/s² :

$$\lVert R_{d,x}\rVert_{max} = 0{,}35 \times 0{,}5\times10^{-3} \times 9{,}87\times10^4 \approx 17{,}3\ \text{N}$$

$$\lVert R_{d,z}\rVert_{max} = (1{,}75\times10^{-4} + 1{,}25\times10^{-3}) \times 9{,}87\times10^4 \approx 141\ \text{N}$$

### Q35
#### Solution
$\lVert R_{d,z}\rVert_{max} \approx 141$ N $\gg$ $\lVert R_{d,x}\rVert_{max} \approx 17{,}3$ N, et la composante verticale est dominée par le terme $M_5 L_3$ (la lame) : **c'est la lame 5 (masse $M_5$, animée du mouvement $\lambda$) qui est à l'origine des vibrations, essentiellement verticales (selon $\vec{z_2}$)**.

**IV.2 — Version améliorée : masses excentrées (Q36–Q41).**

### Q36
#### Solution
Sur le DR5 : dans les cas 1 et 2, la courroie entoure la poulie motrice et les deux roues, toutes à l'intérieur de la boucle : les deux masses tournent dans le **même sens** que le moteur. Dans les cas 3 et 4, le galet tendeur fait passer la courroie par son dos sur la roue de gauche, placée à l'extérieur de la boucle : la roue de droite tourne dans le sens du moteur, la roue de gauche en **sens inverse**.

### Q37
#### Solution
Chaque masse crée un effort d'inertie tournant, de module constant. Les vibrations verticales ne sont supprimées que si la somme des composantes verticales des deux masses s'oppose à chaque instant à celle de la lame.

- **Cas 1** (même sens, masses en phase) : les composantes verticales s'ajoutent, la compensation est possible, mais les composantes horizontales s'ajoutent aussi et créent des vibrations horizontales ;
- **Cas 2** (même sens, masses opposées) : les deux efforts s'annulent à chaque instant, aucune compensation ;
- **Cas 3** (sens contraires, masses symétriques par rapport à la verticale) : les composantes verticales s'ajoutent, les composantes horizontales s'annulent, la compensation est possible ;
- **Cas 4** (sens contraires, une masse en haut quand l'autre est en bas) : les composantes verticales s'annulent, aucune compensation, et les composantes horizontales s'ajoutent.

### Q38
#### Solution
On retient le **cas 3** : c'est le seul qui compense les vibrations verticales sans créer de vibrations horizontales (masses en haut quand la lame est en bas).

### Q39
#### Solution
Chaque masse ponctuelle $m$, à la distance $r = 8$ mm de son axe (figure 15), tourne à vitesse constante avec $\lvert\dot\theta_d\rvert = \lvert\dot\theta_g\rvert = \omega_{32}$, aux angles $\theta_d = (\vec{z_2},\vec{z_d})$ et $\theta_g = (\vec{z_2},\vec{z_g})$. Par rapport au centre de sa roue, une masse est en $r(\sin\theta\,\vec{x_2} + \cos\theta\,\vec{z_2})$, d'où son accélération $-r\omega_{32}^2(\sin\theta\,\vec{x_2} + \cos\theta\,\vec{z_2})$. La résultante dynamique des deux masses vaut :

$$\boxed{\vec{R}_d(\text{masses}) = -m r\,\omega_{32}^2\left[(\sin\theta_d + \sin\theta_g)\,\vec{x_2} + (\cos\theta_d + \cos\theta_g)\,\vec{z_2}\right]}$$

### Q40
#### Solution
Pour ne pas générer de vibration suivant $\vec{x_2}$ : $\sin\theta_d + \sin\theta_g = 0$, soit :

$$\boxed{\theta_g = -\theta_d \quad (\text{à } 2\pi \text{ près})}$$

(masses symétriques par rapport à la verticale, tournant en sens contraires : c'est le cas 3 du DR5. L'autre solution, $\theta_g = \theta_d + \pi$, annule aussi la composante verticale et ne sert à rien.)

### Q41
#### Solution
Avec $\theta_g = -\theta_d$, la composante verticale des masses vaut $-2mr\omega_{32}^2\cos\theta_d$. On cale les masses en opposition avec la manivelle (masses en haut quand la lame est en bas) : $\theta_d = \theta_{32} + \pi$, donc $\cos\theta_d = -\cos\theta_{32}$. La composante verticale totale a alors pour maximum $\lvert M_3 a_3 + M_5 L_3 - 2mr\rvert\,\omega_{32}^2$. L'exigence 1.2.2.2 limite la résultante dynamique de l'ensemble mobile à 40 N (la composante horizontale, 17,3 N, la respecte déjà) :

$$\left\lvert M_3 a_3 + M_5 L_3 - 2mr\right\rvert\omega_{32}^2 \leq 40\ \text{N}$$

$$\boxed{m \geq \frac{M_3 a_3 + M_5 L_3 - 40/\omega_{32}^2}{2r} = \frac{1{,}425\times10^{-3} - 4{,}05\times10^{-4}}{0{,}016} \approx 64\ \text{g}}$$

(et $m \leq 114$ g). L'équilibrage vertical est complet, quelle que soit la vitesse, pour :

$$\boxed{m = \frac{M_3 a_3 + M_5 L_3}{2r} = \frac{1{,}425\times10^{-3}}{0{,}016} \approx 89\ \text{g}}$$

**IV.3 — Validation de l'amélioration (Q42–Q44).**

### Q42
#### Solution
D'après Q33, la résultante dynamique (et donc l'effort transmis à la structure, source des vibrations et des variations d'effort de coupe) varie comme $\omega_{32}^2$ : **si la vitesse de rotation du moteur est doublée (de 3 000 à 6 000 tr/min), les efforts d'inertie sont multipliés par 4** : sans équilibrage, l'effort de coupe et ses fluctuations devraient augmenter fortement avec la vitesse.

### Q43
#### Solution
Sur la figure 16, la version améliorée à 6 000 tr/min présente un effort de coupe d'environ −88 N en moyenne, plus faible en valeur absolue que celui de la version initiale à 3 000 tr/min (environ −150 N), et plus régulier (fluctuations de quelques newtons après l'entrée dans la matière), alors que les efforts d'inertie auraient dû quadrupler. Les masses excentrées **compensent donc la composante verticale de la résultante dynamique** : elles permettent de doubler la vitesse de coupe en réduisant les vibrations (exigence 1.2.2.2) et les variations de l'effort de coupe (exigence 1.2.1.1).

### Q44
#### Solution
Démarche : (1) la modélisation cinématique (bielle-manivelle) donne la loi de la lame $\lambda \approx L_3\cos\theta_{32} + L_4$ et sa vitesse $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$ ; (2) le théorème de l'énergie cinétique montre que le couple moteur en régime permanent n'est pas constant (termes en $\sin\theta_{32}$ et $\sin\theta_{32}\cos\theta_{32}$) ; (3) le calcul de la résultante dynamique identifie la **lame** comme cause des vibrations verticales, d'amplitude proportionnelle à $\omega_{32}^2$ ($\approx 141$ N à 3 000 tr/min, contre $\approx 17$ N horizontalement) ; (4) la solution retenue — deux masses excentrées synchronisées, symétriques ($\theta_g = -\theta_d$) et en opposition de phase, de masse $m = (M_3 a_3 + M_5 L_3)/(2r) \approx 89$ g avec $r = 8$ mm (au moins 64 g pour rester sous 40 N), montées selon le cas 3 du DR5 — annule cette composante verticale ; (5) la figure 16 valide l'amélioration : à 6 000 tr/min, l'effort de coupe de la version améliorée (environ −88 N) est plus faible et plus régulier que celui de la version initiale à 3 000 tr/min (environ −150 N). Les exigences 1.2.2.2 (résultante dynamique d'au plus 40 N) et 1.2.1.1 (variation de l'effort de coupe de ± 10 %) sont ainsi respectées par la version améliorée.

## Bilan

- **Asservissement (partie I)** : modèle de Laplace du moteur CC ($H_m(p)$ du 2nd ordre, gain $1/k_e$) ; codeur incrémental à 2 500 fentes : $T_1 = 4\ \mu$s et $T_2 = 1\ \mu$s à 3 000 tr/min, erreur de comptage $2\pi/N \approx 2{,}5$ mrad ; un intégrateur (PI) annule l'erreur statique, $K_p$ réduit l'erreur d'un correcteur proportionnel — on adopte le PI de la courbe ③ de la figure 4 (dépassement d'environ 17 %, temps de réponse d'environ 0,045 s).
- **Informatique (partie II)** : segments du NFP par orientation et norme, tri par insertion ($O(N)$ au mieux, $O(N^2)$ au pire), sommets par cumul des vecteurs, test d'appartenance par somme des angles orientés ($\pm 2\pi$ à l'intérieur, 0 à l'extérieur).
- **Cinématique (partie III.1)** : fermeture géométrique d'une chaîne de solides ; loi exacte $\lambda = L_3\cos\theta_{32} + \sqrt{L_4^2 - L_3^2\sin^2\theta_{32}}$, amplitude $2L_3 = 25$ mm ; avec $L_4/L_3 = 6{,}4$, approximation $\lambda \approx L_3\cos\theta_{32} + L_4$ (erreur ≤ 1,2 %), d'où $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$, vitesse de coupe max ≈ 3,9 m/s.
- **Dynamique (partie III.2)** : TEC sur S = {3, 4, 5} avec $J_{eq} = J_3 + M_5 L_3^2\sin^2\theta_{32}$ et $M_{eq} = M_3 + M_5$ ; couple moteur en régime permanent non constant (termes en $F_c L_3\sin\theta_{32}$ et $M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32}$) → vibrations.
- **Vibrations et équilibrage (partie IV)** : résultante dynamique $R_{d,x} = -M_3 a_3\omega_{32}^2\sin\theta_{32}$, $R_{d,z} = -(M_3 a_3 + M_5 L_3)\omega_{32}^2\cos\theta_{32}$ → maxima ≈ 17 N et ≈ 141 N à 3 000 tr/min ; la lame est la cause principale des vibrations verticales (∝ $\omega_{32}^2$) ; masses excentrées (cas 3 du DR5) : $\theta_g = -\theta_d$, $m = (M_3 a_3 + M_5 L_3)/(2r) \approx 89$ g.
- **Lectures graphiques** : les valeurs tirées des figures 4, 12 et 16 sont approchées ; les conclusions (choix de la courbe ③, exigences 1.2.1.1, 1.2.2.3 et 1.2.2.4 validées) n'en dépendent pas à quelques pour cent près.
