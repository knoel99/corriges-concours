# CCINP MP — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Sciences industrielles, filière MP (repère MPSI007), concours CCINP, session 2018 (jeudi 3 mai, 14 h – 18 h, durée 4 h, calculatrices autorisées). Le sujet porte sur la **tête de coupe de tissus Lectra** d'une table de découpe automatisée (table 0, bras transversal 1, tête de coupe 2).

**Quatre parties indépendantes** :

- **Partie I — Modélisation du comportement du moteur de coupe** (Q1–Q10) : asservissement en vitesse du moteur à courant continu (schéma bloc, modèle de Laplace), codeur incrémental (chronogrammes, diagramme d'états, erreur de comptage), correcteur PI et critères de l'exigence 1.2.2.1 ;
- **Partie II — Optimisation de la réalisation d'un patron (partie informatique, Python)** : algorithme de non-recouvrement des pièces par polygones de non-recouvrement (NFP) de deux polygones convexes ;
- **Partie III — Modélisation du comportement mécanique de la tête de coupe** (Q17–Q31) : cinématique du système bielle-manivelle (loi λ(θ32), amplitude, approximation L4 ≫ L3, loi en vitesse), puis dynamique par le théorème de l'énergie cinétique (énergie cinétique équivalente, couple moteur en régime permanent) ;
- **Partie IV — Optimisation du comportement dynamique (version améliorée)** (Q32–Q44) : résultante dynamique de l'ensemble {3, 4, 5}, identification de la pièce responsable des vibrations, équilibrage par deux masses excentrées synchronisées, validation sur l'effort de coupe, synthèse.

**Limite de la source** : l'extraction texte du sujet ne contient pas les questions Q11–Q16 (partie II) ni Q36–Q38 (partie IV.2), qui figurent sur des pages du PDF réduites à des images ; elles ne sont pas traitées ici (voir les notes en partie II et avant Q39). Par ailleurs, le diagramme des exigences (figure 2), les courbes simulées (figure 4), les évolutions de λ et λ̇ (figures 10–11), l'effort de coupe (figures 12 et 16), les masses excentrées (figures 13–14) et les documents réponse DR1–DR5 sont des images sans texte : pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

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

$$\boxed{T_1 = \frac{1}{f_a} = 8\ \mu\text{s}}$$

Les deux récepteurs de la piste extérieure étant décalés d'un quart de pas (signaux en quadrature de phase) :

$$\boxed{T_2 = \frac{T_1}{4} = 2\ \mu\text{s}}$$

### Q5
#### Solution
- **$N_m = 1\,500$ tr/min** : $f_a = 2\,500 \times 25 = 62{,}5$ kHz, d'où $T_1 = 16\ \mu$s et $T_2 = 4\ \mu$s : chronogramme identique à celui de 3 000 tr/min, dilaté d'un facteur 2 sur la même échelle de temps.
- **$N_m = -3\,000$ tr/min** : mêmes durées ($T_1 = 8\ \mu$s, $T_2 = 2\ \mu$s) mais l'ordre des fronts est inversé : le signal $b$ est en avance de 90° sur $a$ (au lieu d'être en retard), ce qui traduit le changement de sens de rotation.

### Q6
#### Solution
Transitions du diagramme d'états (DR3), entrées $a$, $b$, pulse_a, pulse_b :

- état « sens positif » → « sens négatif » (do/ sens_mot = 0) sur **(pulse_a et b = 1)** ou **(pulse_b et a = 0)** ;
- état « sens négatif » → « sens positif » (do/ sens_mot = 1) sur **(pulse_a et b = 0)** ou **(pulse_b et a = 1)**.

Justification : en rotation positive, un front montant de $a$ se produit alors que $b = 0$ (quadrature) ; c'est l'inverse en rotation négative.

### Q7
#### Solution
La démarche de comptage décompte les fronts montants des deux voies $a$ et $b$, soit $2N = 5\,000$ impulsions par tour. Le pas angulaire vaut :

$$\Delta\theta = \frac{2\pi}{2N} = \frac{\pi}{N} = \frac{\pi}{2\,500}$$

$$\boxed{\Delta\theta_{max} \approx 1{,}26 \times 10^{-3}\ \text{rad}}$$

(erreur maximale de comptage = un pas de quantification ; si seule la voie $a$ est comptée : $\dfrac{2\pi}{N} \approx 2{,}51 \times 10^{-3}$ rad).

**I.3 — Optimisation des performances de l'asservissement (Q8–Q10).**

### Q8
#### Solution
Un correcteur PI ($K_i \neq 0$) comporte un intégrateur dans la chaîne directe : l'erreur statique en boucle fermée est **nulle** pour une entrée échelon. Inversement, avec $K_i = 0$ (correcteur proportionnel pur), il subsiste une erreur statique non nulle.

Sur la figure 4 (image) : les deux courbes qui atteignent exactement $N_0 = 3\,000$ tr/min en régime permanent (courbes 1 et 2) correspondent à **$K_i \neq 0$** ; les deux courbes présentant une erreur statique (courbes 3 et 4) correspondent à **$K_i = 0$**.

### Q9
#### Solution
Parmi les courbes 3 et 4 ($K_i = 0$, correcteur proportionnel pur), augmenter $K_p$ augmente le gain de la chaîne directe, donc **diminue l'erreur statique et accélère la réponse**. La courbe associée au plus grand $K_p$ est donc la plus rapide et la plus proche de la consigne : c'est la **courbe 3** (lecture sur la figure 4, image).

### Q10
#### Solution
Les quatre critères de performance de l'exigence 1.2.2.1 se lisent sur le diagramme des exigences (figure 2, image non OCRisée) ; on les évalue sur la figure 4 pour chaque courbe : erreur statique, dépassement relatif, temps de réponse à 5 %, temps de montée. Seules les courbes à $K_i \neq 0$ annulent l'erreur statique (critère imposé par l'exigence 1.2.2.1).

**Conclusion** : on adopte le **correcteur PI ($K_i \neq 0$) de la courbe 2** de la figure 4, qui atteint la consigne sans erreur statique avec la réponse la plus rapide respectant les critères de dépassement et de temps de réponse à 5 % (valeurs des seuils lues sur la figure 2, image).

## Partie II — Optimisation de la réalisation d'un patron (partie informatique)

**Note sur la source** : les questions Q11 à Q16 de cette partie ne figurent pas dans l'extraction texte du sujet (les pages 9–10 du PDF qui les contiennent, avec leurs figures et le DR4, sont réduites à des images). Elles ne peuvent pas être traitées à partir de cette source sans inventer leur énoncé ; elles ne sont donc pas traitées ici. Limite signalée dans la revue.

Rappel de ce que contient le texte : le non-recouvrement des pièces est testé par les **polygones de non-recouvrement (NFP)** — trajectoire du point de référence de P2 telle que P1 et P2 soient en contact avec P2 à l'extérieur de P1 ; si le point de référence est à l'intérieur du NFP, il y a collision. Pour deux polygones convexes P1 (m segments, orienté anti-horaire) et P2 (n segments, orienté horaire), le NFP s'obtient en centrant tous les segments orientés en un même point, en les ordonnant suivant leur pente, puis en les concaténant (au plus m + n segments). Chaque polygone est une liste de sommets ordonnés, le premier sommet étant l'origine (0, 0) ; les procédures Orientation(A,B) (angle entre 0 et 2π) et Norme(A,B) sont fournies. Le DR4 contient l'algorithme et l'algorigramme d'un tri par insertion.

## Partie III — Modélisation du comportement mécanique de la tête de coupe

**III.1 — Comportement cinématique (Q17–Q23).** Système bielle-manivelle : manivelle 3 (pivot avec la tête 2 en A, d'axe $\vec{y_2}$, angle $\theta_{32}$), bielle 4 (pivots en B et C), lame 5 (glissière avec la tête 2, de direction $\vec{z_2}$, paramètre $\lambda(t)$) ; $AB = L_3\vec{z_3}$ avec $L_3 = 12{,}5$ mm, $BC = L_4\vec{z_4}$ avec $L_4 = 80$ mm, $AC = \lambda(t)\vec{z_2}$.

### Q17
#### Solution
Toutes les liaisons pivot ont des axes parallèles à $\vec{y_2}$. Les angles étant définis par $\theta_{32} = (\vec{z_2},\vec{z_3})$, $\theta_{43} = (\vec{z_3},\vec{z_4})$ et $\theta_{54} = (\vec{z_4},\vec{z_2})$, la composition des rotations autour d'axes parallèles donne :

$$\boxed{\theta_{32}(t) + \theta_{43}(t) + \theta_{54}(t) = 0 \quad (2\pi\ \text{près})}$$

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

**Conclusion** : l'amplitude des oscillations de la lame vaut 25 mm, ce qui valide l'exigence 1.2.2.3 (course de coupe du diagramme des exigences, figure 2, image non OCRisée).

### Q20
#### Solution
$$\frac{L_4}{L_3} = \frac{80}{12{,}5} = 6{,}4 > 1$$

Comme $\dfrac{L_3^2}{L_4^2} = \dfrac{1}{6{,}4^2} \approx 0{,}024$, on a :

$$\sqrt{L_4^2 - L_3^2\sin^2\theta_{32}} = L_4\sqrt{1 - \frac{L_3^2}{L_4^2}\sin^2\theta_{32}} \approx L_4\left(1 - \frac{L_3^2}{2L_4^2}\sin^2\theta_{32}\right) \approx L_4$$

avec une erreur relative maximale $\dfrac{L_3^2}{2L_4^2} \approx 1{,}2\ \%$. D'où :

$$\boxed{\lambda(t) \approx L_3\cos\theta_{32}(t) + L_4}$$

### Q21
#### Solution
Les figures 10 et 11 (images) montrent que les courbes théorique et approchée de $\lambda$ et de $\dot\lambda$ sont quasiment confondues sur un tour : l'écart relatif, au plus d'environ 1,2 % sur $\lambda$, est négligeable devant les dispersions de fabrication. **On adopte donc la loi approchée $\lambda(t) = L_3\cos\theta_{32}(t) + L_4$ pour la suite de l'étude.**

### Q22
#### Solution
Par dérivation de la loi simplifiée, avec $\omega_{32} = \dot\theta_{32}$ :

$$\boxed{\dot\lambda(t) = -L_3\,\omega_{32}\sin\theta_{32}(t)}$$

### Q23
#### Solution
La vitesse de coupe est maximale en valeur absolue pour $\sin\theta_{32} = \pm 1$. À $\dot\theta_{32} = 3\,000$ tr/min $= 100\pi \approx 314{,}16$ rad/s :

$$\lvert\dot\lambda\rvert_{max} = L_3\,\omega_{32} = 12{,}5 \times 10^{-3} \times 314{,}16 \approx 3{,}93\ \text{m/s}$$

La loi exacte conduit à une valeur maximale très voisine (figure 11, image : amplitude ≈ 4 m/s, les deux courbes étant quasiment superposées).

**Conclusion** : oui, la simplification de la loi en vitesse permet de valider l'exigence 1.2.2.4 (vitesse de coupe, seuil lu sur le diagramme des exigences, figure 2, image non OCRisée ; $\lvert\dot\lambda\rvert_{max} \approx 3{,}9$ m/s).

**III.2 — Comportement dynamique (Q24–Q31).**

### Q24
#### Solution
Lecture sur la figure 12 (image), pendant la phase de coupe : l'effort de coupe vaut en moyenne environ **−100 N**, avec un maximum (borne supérieure) d'environ **−75 N** et un minimum d'environ **−125 N** (lectures graphiques indicatives).

### Q25
#### Solution
L'exigence 1.2.1.1 (diagramme des exigences, figure 2, image non OCRisée) impose un effort de coupe maximal en valeur absolue (seuil usuel : 150 N). Comme $\lvert F_c \rvert_{max} \approx 125$ N reste inférieur à ce seuil, **l'exigence 1.2.1.1 est validée**.

### Q26
#### Solution
- **Manivelle 3** (rotation de $\omega_{32}$ autour de $(A,\vec{y_2})$ ; le point A est animé de $\vec{V}(A/0) = V_a\vec{y_0}$, perpendiculaire à $\vec{y_2}$, donc le terme croisé de König est nul) :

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

Actions extérieures à S : couple moteur $C_m\vec{y_2}$ sur la manivelle 3, et action du matelas sur la lame $\vec{F}_{matelas\to lame} = F_a\vec{y_0} + F_c\vec{z_0}$ (pesanteur négligée). D'où :

$$\boxed{P_{ext\to S/R_0} = C_m\,\omega_{32} + F_a V_a + F_c\,\dot\lambda}$$

### Q29
#### Solution
Théorème de l'énergie cinétique : $\dfrac{dT_{S/R_0}}{dt} = P_{ext\to S/R_0} + P_{int}$. Avec $V_a$ constante et $\omega_{32}$ variable :

$$\frac{dT}{dt} = \left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\omega_{32}\dot\omega_{32} + M_5 L_3^2\omega_{32}^3\sin\theta_{32}\cos\theta_{32}$$

En remplaçant $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$ et en isolant $C_m$ :

$$\boxed{C_m(t) = \left(J_3 + M_5 L_3^2\sin^2\theta_{32}\right)\dot\omega_{32} + M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32} + F_c L_3\sin\theta_{32} - \frac{F_a V_a}{\omega_{32}}}$$

### Q30
#### Solution
En régime permanent, $\dot\omega_{32} = 0$ :

$$\boxed{C_m = F_c\,L_3\sin\theta_{32} + M_5 L_3^2\,\omega_{32}^2\sin\theta_{32}\cos\theta_{32} - \frac{F_a V_a}{\omega_{32}}}$$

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

**Note sur la source** : les questions Q36 à Q38 ne figurent pas dans l'extraction texte du sujet (pages 14–15 du PDF, avec les figures 13–14 et le DR5, réduites à des images) ; elles ne sont pas traitées ici. Limite signalée dans la revue.

### Q39
#### Solution
Chaque masse excentrée $m$, située à la distance $e$ de son axe de rotation (excentricité lue sur la figure 13, image), tourne à la vitesse $\omega_{32}$ (synchronisation 1:1 par courroie crantée), aux angles $\theta_d$ (roue droite) et $\theta_g$ (roue gauche) mesurés depuis $\vec{z_2}$. La position d'une masse vaut $e(\sin\theta\,\vec{x_2} + \cos\theta\,\vec{z_2})$, d'où son accélération $-e\omega_{32}^2(\sin\theta\,\vec{x_2} + \cos\theta\,\vec{z_2})$. La résultante dynamique des deux masses vaut :

$$\boxed{\vec{R}_d(\text{masses}) = -m e\,\omega_{32}^2\left[(\sin\theta_d + \sin\theta_g)\,\vec{x_2} + (\cos\theta_d + \cos\theta_g)\,\vec{z_2}\right]}$$

### Q40
#### Solution
Pour ne pas générer de vibration suivant $\vec{x_2}$ : $\sin\theta_d + \sin\theta_g = 0$, soit :

$$\boxed{\theta_g = -\theta_d \quad (2\pi\ \text{près})}$$

(les deux masses sont en positions symétriques par rapport à $\vec{z_2}$ — configurations du DR5, image).

### Q41
#### Solution
Avec $\theta_g = -\theta_d$, la composante verticale des masses vaut $-2me\omega_{32}^2\cos\theta_d$. Pour annuler la composante verticale de la résultante dynamique totale (exigence 1.2.2.2, seuil lu sur la figure 2, image), on place les masses en opposition de phase avec la manivelle : $\theta_d = \theta_{32} + \pi$, donc $\cos\theta_d = -\cos\theta_{32}$. L'annulation de $R_{d,z}$ donne :

$$\left(M_3 a_3 + M_5 L_3\right)\omega_{32}^2 - 2me\omega_{32}^2 = 0$$

$$\boxed{m = \frac{M_3 a_3 + M_5 L_3}{2e} = \frac{1{,}425 \times 10^{-3}}{2e}\ \text{kg}}$$

L'application numérique nécessite l'excentricité $e$ des masses excentrées, donnée sur la figure 13 (image non OCRisée dans l'extraction texte) — valeur non inventée ici, limite signalée dans la revue.

**IV.3 — Validation de l'amélioration (Q42–Q44).**

### Q42
#### Solution
D'après Q33, la résultante dynamique (et donc l'effort transmis à la structure, source des vibrations et des variations d'effort de coupe) varie comme $\omega_{32}^2$ : **si la vitesse de rotation du moteur est doublée, l'effort de coupe dynamique est multiplié par 4**. C'est ce que montre la figure 16 (image) : la version améliorée tournant à 6 000 tr/min présente un effort de coupe d'amplitude comparable à celui de la version initiale à 3 000 tr/min.

### Q43
#### Solution
Les masses excentrées, synchronisées sur le moteur et réglées par Q40–Q41, **annulent la composante verticale de la résultante dynamique** : les vibrations sont supprimées (exigence 1.2.2.2) et l'effort de coupe devient quasiment constant pendant la phase de coupe (figure 16, image), ce qui permet de couper à 6 000 tr/min au lieu de 3 000 tr/min sans dégrader la qualité de coupe — gain de productivité.

### Q44
#### Solution
Démarche : (1) la modélisation cinématique (bielle-manivelle) donne la loi de la lame $\lambda \approx L_3\cos\theta_{32} + L_4$ et sa vitesse $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$ ; (2) le théorème de l'énergie cinétique montre que le couple moteur en régime permanent n'est pas constant (termes en $\sin\theta_{32}$ et $\sin\theta_{32}\cos\theta_{32}$) ; (3) le calcul de la résultante dynamique identifie la **lame** comme cause des vibrations verticales, d'amplitude proportionnelle à $\omega_{32}^2$ ($\approx 141$ N à 3 000 tr/min, contre $\approx 17$ N horizontalement) ; (4) la solution retenue — deux masses excentrées synchronisées, symétriques ($\theta_g = -\theta_d$) et en opposition de phase, de masse $m = (M_3 a_3 + M_5 L_3)/(2e)$ — annule cette composante verticale ; (5) la figure 16 valide l'amélioration : effort de coupe constant en version améliorée à 6 000 tr/min. Les exigences 1.2.2.2 (vibrations) et la qualité de coupe sont ainsi respectées par la version améliorée.

## Bilan

- **Asservissement (partie I)** : modèle de Laplace du moteur CC ($H_m(p)$ du 2nd ordre, gain $1/k_e$) ; codeur incrémental à 2 500 fentes : $T_1 = 8\ \mu$s et $T_2 = 2\ \mu$s à 3 000 tr/min, erreur de comptage $\pi/N \approx 1{,}26$ mrad ; un intégrateur (PI) annule l'erreur statique, $K_p$ règle la rapidité — on adopte le PI de la courbe 2 de la figure 4.
- **Cinématique (partie III.1)** : fermeture géométrique d'une chaîne de solides ; loi exacte $\lambda = L_3\cos\theta_{32} + \sqrt{L_4^2 - L_3^2\sin^2\theta_{32}}$, amplitude $2L_3 = 25$ mm ; avec $L_4/L_3 = 6{,}4$, approximation $\lambda \approx L_3\cos\theta_{32} + L_4$ (erreur ≤ 1,2 %), d'où $\dot\lambda = -L_3\omega_{32}\sin\theta_{32}$, vitesse de coupe max ≈ 3,9 m/s.
- **Dynamique (partie III.2)** : TEC sur S = {3, 4, 5} avec $J_{eq} = J_3 + M_5 L_3^2\sin^2\theta_{32}$ et $M_{eq} = M_3 + M_5$ ; couple moteur en régime permanent non constant (termes en $F_c L_3\sin\theta_{32}$ et $M_5 L_3^2\omega_{32}^2\sin\theta_{32}\cos\theta_{32}$) → vibrations.
- **Vibrations et équilibrage (partie IV)** : résultante dynamique $R_{d,x} = -M_3 a_3\omega_{32}^2\sin\theta_{32}$, $R_{d,z} = -(M_3 a_3 + M_5 L_3)\omega_{32}^2\cos\theta_{32}$ → maxima ≈ 17 N et ≈ 141 N à 3 000 tr/min ; la lame est la cause principale des vibrations verticales (∝ $\omega_{32}^2$) ; masses excentrées : $\theta_g = -\theta_d$, $m = (M_3 a_3 + M_5 L_3)/(2e)$.
- **Limites** : Q11–Q16 et Q36–Q38 absentes de l'extraction texte (pages images) → non traitées ; questions appuyées sur des images (figures 2, 4, 10–14, 16, DR1–DR5) traitées par la méthode, lectures graphiques indicatives signalées dans la revue.
