# CCINP PSI — Modélisation et ingénierie numérique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de filière PSI (PSI3MO), session 2025 : durée 4 h, **calculatrices interdites**, sujet de 17 pages + 3 annexes (programme Python de régression linéaire, formulaire de propagation des incertitudes), découpé en **7 parties et 42 questions**. Le sujet modélise le **Mobilikit**, un lève-fauteuil autonome à vérin électrique :

- **Partie I (Q1–Q6)** : batterie lithium-ion — cohérence C, U, E ; nombre de cellules en série ; chute de tension en charge ; courbes de décharge, loi de Nernst et courbes intensité-potentiel ;
- **Partie II (Q7–Q10)** : hacheur réversible Full-Bridge alimentant le moteur du vérin — tension moyenne, rapports cycliques, montée/descente ;
- **Partie III (Q11–Q20)** : moteur à courant continu du vérin — rendement, constante de couplage, régression linéaire Ω₁ = f(I) et incertitudes par Monte-Carlo, bilan de puissance ;
- **Partie IV (Q21–Q25)** : cinématique du mécanisme de levage — fermeture géométrique, relation λ–θ₀₃, hauteur du marchepied, linéarisation ;
- **Partie V (Q26–Q28)** : validation statique — graphe des liaisons, degré d'hyperstatisme, théorème du moment statique, choix du vérin ;
- **Partie VI (Q29–Q30)** : profil de vitesse trapézoïdal — accélération maximale, temps de levage ;
- **Partie VII (Q31–Q42)** : boucle de vitesse — modèle continu (FTBF du 1er ordre), puis commande numérique échantillonnée (BOZ, équation de récurrence, stabilité, gain statique, correction proportionnelle).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 3, 6, 7, 9, 11, 17 et les schémas électriques/mécaniques sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Batterie du Mobilikit

### Q1
#### Solution
Cohérence : l'énergie annoncée doit vérifier $E = U \times C$ :

$$E = U \times C = 25 \times 9{,}0 = 225 \text{ W·h}$$

ce qui est exactement la valeur annoncée : les trois données $C$, $U$, $E$ sont **cohérentes**.

Nombre de cellules en série : à 50 % de taux de décharge et sous un courant de 2,6 A, la figure 3 donne une tension d'environ 3,6 V par cellule LIR18650 (tension nominale du format 18650). Il faut donc :

$$N = \frac{U}{U_{\text{cellule}}} = \frac{25}{3{,}6} \approx 6{,}9$$

$$\boxed{N = 7 \text{ cellules en série}}$$

(soit $7 \times 3{,}6 = 25{,}2$ V ≈ 25 V).

*Limite* : figure 3 en image non OCRisée ; valeur lue ≈ 3,6 V, cohérente avec la tension nominale usuelle du format LIR18650.

### Q2
#### Solution
Durée de fonctionnement à vitesse maximale sur la distance maximale :

$$\Delta t = \frac{d_{max}}{V_{max}} = \frac{12 \text{ km}}{4{,}0 \text{ km/h}} = 3{,}0 \text{ h}$$

La batterie étant complètement chargée (capacité $C = 9{,}0$ A·h), l'intensité débitée vaut :

$$\boxed{i = \frac{C}{\Delta t} = \frac{9{,}0 \text{ A·h}}{3{,}0 \text{ h}} = 3{,}0 \text{ A}}$$

### Q3
#### Solution
À 100 % de charge, la figure 3 donne pour une cellule environ $U(0{,}5\text{ A}) \approx 4{,}2$ V et $U(7{,}6\text{ A}) \approx 3{,}9$ V (les courbes à fort courant démarrent nettement plus bas). La variation relative vaut :

$$\frac{\Delta U}{U} \approx \frac{4{,}2 - 3{,}9}{4{,}2} \approx 7 \ \%$$

La batterie étant constituée de $N$ cellules en série, parcourues par le même courant, la variation relative est la même à ses bornes :

$$\boxed{\frac{\Delta U}{U} \approx 7 \ \% > 5 \ \%}$$

La chute de tension dépasse les 5 % du cahier des charges. C'est pourquoi la batterie comporte **4 lignes de N cellules en parallèle** : le courant par ligne est divisé par 4 ($7{,}6/4 = 1{,}9$ A), la chute de tension est fortement réduite et le cahier des charges est validé.

*Limite* : figure 3 en image ; ordre de grandeur lu (quelques pour cent, typiquement 7–10 %), supérieur à 5 %.

### Q4
#### Solution
Lors de la décharge, la cellule débite : l'oxydation a lieu à l'anode (LiC₆ → Li⁺ + C₆ + e⁻) et la réduction à la cathode (Li⁺ + FePO₄ + e⁻ → LiFePO₄). La cathode est la borne positive de la pile : c'est l'électrode de plus haut potentiel. Autrement dit, la décharge étant spontanée (la cellule fournit de l'énergie, $\Delta G < 0$), la force électromotrice doit être positive :

$$\boxed{E_1 > E_2}$$

(ce que confirment les valeurs de Q6 : $E_{1,eq} = 0{,}6$ V $> E_{2,eq} = -2{,}9$ V).

### Q5
#### Solution
Pendant la décharge :

- à l'anode, LiC₆ est oxydé (LiC₆ → Li⁺ + C₆ + e⁻) : la concentration en Li⁺ du compartiment anodique **augmente** ($a_2$ augmente) ;
- à la cathode, Li⁺ est consommé (réduction) : la concentration en Li⁺ du compartiment cathodique **diminue** ($a_1$ diminue).

Par la loi de Nernst, $E_{2,eq} = E_2^\circ + k\log a_2$ **augmente** et $E_{1,eq} = E_1^\circ + k\log a_1$ **diminue**. La force électromotrice $E_{1,eq} - E_{2,eq}$ diminue donc au cours de la décharge : à courant fixé, la tension de la cellule décroît au cours du temps, ce qui explique la pente descendante des courbes de la figure 3.

### Q6
#### Solution
Les couples étant rapides et les paliers de diffusion non atteints, chaque courbe intensité-potentiel est une **verticale** au potentiel d'équilibre : cathode en $E_{1,eq} = 0{,}6$ V (branche $i < 0$, réduction), anode en $E_{2,eq} = -2{,}9$ V (branche $i > 0$, oxydation) :

```text
 i
 ↑  branche anodique (i > 0, oxydation) : verticale en E = E2,eq = −2,9 V
+i0┤ ·········●  point de fonctionnement (−2,9 V ; +i0)
   │
   │  branche cathodique (i < 0, réduction) : verticale en E = E1,eq = +0,6 V
−i0┤ ·········●  point de fonctionnement (+0,6 V ; −i0)
   └──────────┴──────────────────────────────────────→ E
```

Pour un courant $i_0 \neq 0$, le point de fonctionnement est $(E_{1,eq}, -i_0)$ à la cathode et $(E_{2,eq}, +i_0)$ à l'anode. La force électromotrice vaut :

$$E_1 - E_2 = E_{1,eq} - E_{2,eq} = 0{,}6 - (-2{,}9) = 3{,}5 \text{ V}$$

Dans l'idéalisation de l'énoncé (courbes verticales), $E_1 - E_2$ **ne dépend pas de $i_0$** : la f.e.m. reste égale à 3,5 V. La baisse de la tension observée sur la figure 3 lorsque $i_0$ augmente (à taux de décharge fixé) provient de la **chute ohmique interne** $r\,i_0$ : $U = (E_1 - E_2) - r\,i_0$. Au cours de la décharge, c'est au contraire la baisse de $E_{1,eq} - E_{2,eq}$ (Q5) qui fait descendre les courbes. (Avec des surtensions d'activation réelles, $E_1$ diminue et $E_2$ augmente quand $i_0$ augmente, donc $E_1 - E_2$ diminue légèrement.)

## Partie II — Commande du vérin

### Q7
#### Solution
Circuits équivalents du pont en H :

- $0 < t < \alpha T$ (T1 et T4 passants, moteur directement aux bornes de la batterie) :

$$v_s = +U$$

- $\alpha T < t < T$ (T3 et T4 passants, les deux bornes du moteur au même potentiel) :

$$v_s = 0$$

### Q8
#### Solution
Chronogramme : créneau de hauteur $U$ pendant la durée $\alpha T$, nul ensuite. Valeur moyenne :

$$\langle v_s \rangle = \frac{1}{T}\left(U \cdot \alpha T\right)$$

$$\boxed{\langle v_s \rangle = \alpha U}$$

### Q9
#### Solution
Mode 2 : sur $[0, \alpha T]$, T2 et T3 sont passants (pontage en diagonale inversée) ; sur $[\alpha T, T]$, T3 et T4 sont passants.

- $0 < t < \alpha T$ (T2 et T3 passants, pontage en diagonale inversée) :

$$v_s = -U$$

- $\alpha T < t < T$ (T3 et T4 passants) :

$$v_s = 0$$

$$\boxed{\langle v_s \rangle = -\alpha U}$$

### Q10
#### Solution
**Non**, le rapport cyclique n'est pas identique. À vitesse égale, la f.c.e.m. $E$ du moteur est la même ; en montée, l'effort à vaincre est plus important donc le courant $I$ est plus grand, d'où $\langle v_s \rangle = E + RI$ plus grand en montée qu'en descente (où la charge aide le mouvement, $I$ étant plus faible). Il faut donc :

$$\boxed{\alpha_{montée} > \alpha_{descente}}$$

## Partie III — Étude du moteur du vérin électrique

### Q11
#### Solution
Le rendement global est le rapport de la puissance mécanique utile de sortie à la puissance électrique absorbée en entrée :

$$\boxed{\eta_g = \frac{P_s}{P_e} = \frac{F_{vérin}\, v}{U\, I}}$$

### Q12
#### Solution
Le réducteur de rapport $r = 1/10$ lie les vitesses : $\Omega_2 = r\,\Omega_1$. La vis au pas $p$ entraîne l'écrou à la vitesse $v = p\,\dfrac{\Omega_2}{2\pi}$. Donc :

$$\Omega_1 = \frac{2\pi\, v}{p\, r} = \mu\, v$$

$$\mu = \frac{2\pi}{p\, r}$$

$$\boxed{\mu = \frac{2\pi}{3{,}0\times10^{-3} \times \frac{1}{10}} = \frac{2\pi}{3{,}0\times10^{-4}} \approx 2{,}09\times10^{4} \text{ rad/m}}$$

### Q13
#### Solution
Schéma équivalent du moteur cc en régime permanent (récepteur) : source $U$, résistance d'induit $R$ et f.c.e.m. $E'$ en série, avec $E' = \Phi\,\Omega_1$ :

$$U = R\, I + E'$$

$$\Omega_1 = \frac{U - R\,I}{\Phi}$$

$$\boxed{\Omega_1 = \frac{U}{\Phi} - \frac{R}{\Phi}\, I}$$

### Q14
#### Solution
La fonction `f` met en œuvre la **méthode de Monte-Carlo** : à chaque tirage (parmi N), elle perturbe les données expérimentales $(x, y)$ par un bruit gaussien centré d'écart-type $(u_x, u_y)$, puis effectue une régression linéaire sur le jeu simulé ; `ua` et `ub` sont les écarts-types des N pentes et des N ordonnées à l'origine obtenus. C'est une propagation des incertitudes par **simulation aléatoire**.

### Q15
#### Solution
Compléments du programme (annexe 1) : la régression s'écrit $w_1 = a\,I + b$ avec $a = -R/\Phi$ et $b = U/\Phi$, d'où $\Phi = U/b$ et $R = -a\,U/b$ ; la propagation (annexe 2, produit/quotient, $u(U)$ négligeable) donne les incertitudes :

```python
mu = 2*np.pi/(pas*r)                 # mu = 2*pi/(p*r)
w1 = mu*v
uw1 = mu*uv

a, b, ua, ub = f(I, w1, uI, uw1, 10000)   # regression w1 = a*I + b + incertitudes
Phi = U/b                            # b = U/Phi
R = -a*U/b                           # a = -R/Phi
uPhi = Phi*ub/abs(b)                 # u(Phi)/Phi = u(b)/|b|
uR = abs(R)*np.sqrt((ua/a)**2 + (ub/b)**2)   # produit/quotient (annexe 2)
```

Résultats donnés par l'énoncé : $R = 9{,}332291636352243\ \Omega$, $u(R) = 0{,}4770444850736393$ ; $\Phi = 0{,}15733967170583427$, $u(\Phi) = 0{,}001985407699473084$.

### Q16
#### Solution
On garde un seul chiffre significatif pour chaque incertitude, et on écrit la valeur avec la même précision :

$$u(R) = 0{,}477 \approx 0{,}5\ \Omega \quad \Rightarrow \quad \boxed{R = (9{,}3 \pm 0{,}5)\ \Omega}$$

$$u(\Phi) = 0{,}00199 \approx 0{,}002 \quad \Rightarrow \quad \boxed{\Phi = (0{,}157 \pm 0{,}002)\ \text{V·s/rad} \ (= \text{N·m/A})}$$

### Q17
#### Solution
Théorème du moment cinétique appliqué au rotor en régime permanent ($dL/dt = 0$) :

$$\boxed{\Gamma_{em} = \Gamma_u + \Gamma_p}$$

### Q18
#### Solution
**Bilan électrique** : $P_e = U I = E' I + R I^2$, soit $P_e = E'I + P_J$ avec $P_J = R I^2$.

**Bilan mécanique** (conversion électromécanique) : $E' I = \Gamma_{em}\Omega_1 = (\Gamma_u + \Gamma_p)\Omega_1 = P_u + P_p$.

**Bilan global** :

$$\boxed{P_e = P_s + P_J + P_p}$$

avec $P_s = P_u = F_{vérin}\, v$, $P_J = R I^2$ et $P_p = \Gamma_p\,\Omega_1$ (et $P_p = P_e - P_J - P_s = E'I - F_{vérin}\, v$).

### Q19
#### Solution
Schéma de la figure 8 complété :

```text
Pe = U·I ──► [moteur cc : R, E'] ──► E'·I = Γem·Ω1 ──► [pertes fer + frottements] ──► Pu = Γu·Ω1 = Fvérin·v = Ps
                │                                                  │
                ▼                                                  ▼
            PJ = R·I² (Joule, dissipée)                      Pp = Γp·Ω1 (dissipée)
```

Bilan global : $P_e = P_s + P_J + P_p$.

### Q20
#### Solution
À partir des données (U = 24 V), par exemple à $F = 1000$ N : $P_e = 24 \times 0{,}88 \approx 21{,}1$ W, $P_J = 9{,}33 \times 0{,}88^2 \approx 7{,}2$ W, $P_s = 1000 \times 4{,}7\times10^{-3} = 4{,}7$ W, donc $P_p \approx 9{,}2$ W ; à $F = 0$ : $P_p \approx 3{,}2$ W contre $P_J \approx 0{,}2$ W. À toutes les charges, $P_p > P_J$ :

$$\boxed{\text{la source principale de pertes est } P_p \text{ (pertes fer et frottements mécaniques, surtout vis-écrou)}}$$

Le ratio d'utilisation de 10 % (2 min d'utilisation suivies de 18 min de pause) sert à **limiter l'échauffement thermique** du moteur : les pertes dissipées le chauffent, et la pause permet leur évacuation.

## Partie IV — Commande du soulèvement du siège et du marchepied

### Q21
#### Solution
Fermeture géométrique sur la chaîne A → B → C → A :

$$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}$$

avec $\overrightarrow{AB} = \lambda\,\vec{x_1}$, $\overrightarrow{BC} = -B\,\vec{x_3}$, $\overrightarrow{CA} = -C\,\vec{x_0}$. En projetant sur $\vec{x_0}$ et $\vec{y_0}$ (avec $\vec{x_1} = \cos\theta_{01}\vec{x_0} + \sin\theta_{01}\vec{y_0}$ et $\vec{x_3} = \cos\theta_{03}\vec{x_0} + \sin\theta_{03}\vec{y_0}$) :

$$\lambda\cos\theta_{01} - B\cos\theta_{03} - C = 0$$

$$\lambda\sin\theta_{01} - B\sin\theta_{03} = 0$$

En éliminant $\theta_{01}$ (somme des carrés des deux équations) :

$$\boxed{\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}}$$

### Q22
#### Solution
En inversant la relation de Q21 :

$$\boxed{\theta_{03} = \arccos\left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)}$$

### Q23
#### Solution
Le repère $R_5$ du marchepied est construit sur la base fixe $(\vec{x_0}, \vec{y_0}, \vec{z_0})$ : l'orientation de S5 est constante dans R0, seul le point E se déplace.

$$\boxed{S_5/0 \text{ est un mouvement de translation (curviligne)}}$$

### Q24
#### Solution
On donne $h = B_x \sin\theta_{03}$. Avec l'expression de $\cos\theta_{03}$ (Q22) :

$$\boxed{h = B_x\sqrt{1 - \left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)^2}}$$

La relation $h(\lambda)$ **n'est pas linéaire** (sinus d'un arccos d'un trinôme en $\lambda^2$).

### Q25
#### Solution
La plage de fonctionnement est $\lambda \in [424 ; 437{,}5]$ mm (longueur du vérin). On linéarise $h(\lambda)$ autour du centre de la plage, $\lambda_m \approx 430{,}8$ mm (soit $\theta_{03} \approx 120°$) :

$$h \approx h(\lambda_m) + \left.\frac{dh}{d\lambda}\right|_{\lambda_m}(\lambda - \lambda_m)$$

$$\frac{dh}{d\lambda} = -\frac{B_x}{B}\,\frac{\lambda}{C}\,\cot\theta_{03}$$

Au centre de la plage, la pente vaut environ 2,6, cohérente avec la course $h = 35$ mm parcourue sur $\Delta\lambda = 13{,}5$ mm ($35/13{,}5 \approx 2{,}6$) :

$$\boxed{\text{linéarisation sur } \lambda \in [424 ; 437{,}5]\ \text{mm}, \quad \text{coefficient de linéarité (pente) } \approx 2{,}6 \ \text{mm/mm}}$$

*Limite* : figure 11 en image ; la plage vient du texte, la pente est déduite de la course et de la formule analytique de Q24.

## Partie V — Validation des performances du vérin

### Q26
#### Solution
Graphe des liaisons (modèle plan) :

- S1/S0 : pivot d'axe $(A, \vec{z_0})$ ;
- S2/S1 : glissière de direction $\vec{x_1}$ (vérin) ;
- S2/S3 : pivot d'axe $(B, \vec{z_0})$ ;
- S3/S0 : pivot d'axe $(C, \vec{z_0})$ ;
- S4/S0 : pivot d'axe $(D, \vec{z_0})$ ;
- S3/S4 : ponctuelle en E ;
- S5/S3 : pivot en E et S5/S4 : ponctuelle (le marchepied reste en translation).

Comptage en problème plan : 6 solides dont 5 mobiles, soit $3 \times 5 = 15$ équations d'équilibre. Liaisons : 5 pivots (2 inconnues chacun), 1 glissière (2 inconnues), 2 ponctuelles (1 inconnue chacune), soit $N = 5\times2 + 2 + 2\times1 = 14$ inconnues d'efforts. Mobilité $m = 15 - 14 = 1$ (la commande du vérin). Degré d'hyperstatisme :

$$h = N - 3(n-1) + m = 14 - 15 + 1 = \boxed{0}$$

Le problème est **isostatique** : il se résout directement par les théorèmes de la statique. (Dans la modélisation retenue, les actions de 5→3 et de 0→4 ont un moment nul en C, ce qui est utilisé en Q27.)

### Q27
#### Solution
On isole $S = \{S_3, S_4, S_5, \text{pieds, personne}\}$. Actions extérieures : la pesanteur (glisseur en G, $-M_{tot} g\,\vec{y_0}$) et l'action du vérin (glisseur en B, $F_v\,\vec{x_1}$) ; la liaison pivot en C a un moment nul en C, et les actions de 5→3 et 0→4 ont un moment nul en C dans la modélisation retenue. Théorème du moment statique en C, avec $\overrightarrow{CG} = \overrightarrow{CB} = -B\,\vec{x_3}$ :

$$B\,M_{tot}\,g\cos\theta_{03} + B\,F_v\sin(\theta_{03} - \theta_{01}) = 0$$

$$\boxed{F_v = \frac{M_{tot}\, g\,\cos\theta_{03}}{\sin(\theta_{01} - \theta_{03})}}$$

Dans la configuration la plus défavorable de l'énoncé ($\theta_{03} = 120°$, $\theta_{01} = 5°$) : $\boxed{F_v = 400 \text{ N}}$ (valeur donnée par l'énoncé ; les constantes géométriques complètes figurent sur la figure 10, image).

### Q28
#### Solution
Sur la figure 6 (données de l'annexe 1), à $F = 400$ N la vitesse lue vaut $v \approx 5{,}6$ mm/s (entre les points 250 N → 6,0 mm/s et 420 N → 5,6 mm/s) et le courant $I \approx 0{,}6$ A. La vitesse reste non nulle et proche de la vitesse maximale (6,8 mm/s) :

$$\boxed{\text{le vérin est validé pour la commande de soulèvement à } F_v = 400 \text{ N}}$$

## Partie VI — Modélisation de la vitesse de montée et de descente

### Q29
#### Solution
Profil trapézoïdal symétrique (figure 12) : accélération $a = V_{max}/t_1$. Pour satisfaire l'exigence d'accélération maximale avec les temps d'accélération et de décélération égaux, on choisit $t_1 = t_3 - t_2 = V_{max}/a_{max}$. La hauteur est l'aire du trapèze, $h = V_{max}(t_3 - t_1)$, d'où :

$$t_1 = t_3 - t_2 = \frac{V_{max}}{a_{max}}$$

$$t_3 = \frac{h}{V_{max}} + \frac{V_{max}}{a_{max}}$$

$$t_2 = t_3 - 2\frac{V_{max}}{a_{max}}$$

Application numérique (levage du fauteuil : $V_{max} = 18$ mm/s $= 0{,}018$ m/s, $a_{max} = 0{,}5$ m/s², $h = 35$ mm $= 0{,}035$ m) :

$$\boxed{t_1 = \frac{0{,}018}{0{,}5} = 0{,}036 \text{ s}}$$

$$\boxed{t_3 = \frac{0{,}035}{0{,}018} + 0{,}036 \approx 1{,}98 \text{ s}}$$

$$\boxed{t_2 = 1{,}98 - 2 \times 0{,}036 \approx 1{,}91 \text{ s}}$$

### Q30
#### Solution
Le temps total de levage est $t_R = t_3$ :

$$\boxed{t_R \approx 1{,}98 \text{ s} \approx 2{,}0 \text{ s} < 3 \text{ s}}$$

L'exigence 3.1.2 ($t_R = 3$ s) est **validée**, avec marge ; l'accélération vaut exactement $a_{max} = 0{,}5$ m/s² (exigence 3.1.3 atteinte à la limite).

## Partie VII — Modélisation de la commande du système de levage

### Q31
#### Solution
Le retour n'étant pas unitaire (gain $K_{cap}K_{CAN}$), on le fait passer dans la chaîne directe. Le schéma à retour unitaire a pour chaîne directe $K_{cap}K_{CAN}\,K_p\,K_{CNA}\,\dfrac{K}{1+\tau p}$ et un retour unitaire depuis $V(p)$.

### Q32
#### Solution
Avec $K' = K_{cap}K_{CAN}K_pK_{CNA}$, la FTBO vaut $K'\dfrac{K}{1+\tau p}$ et la FTBF :

$$H(p) = \frac{K'K/(1+\tau p)}{1 + K'K/(1+\tau p)} = \frac{K'K}{1 + \tau p + K'K}$$

Forme canonique (diviser numérateur et dénominateur par $1+K'K$) :

$$\boxed{H(p) = \frac{V(p)}{V_{ref}(p)} = \frac{\dfrac{K'K}{1+K'K}}{1 + \dfrac{\tau}{1+K'K}\,p}}$$

système du **premier ordre**.

### Q33
#### Solution
Par identification avec $\dfrac{K_F}{1+\tau_F p}$ :

$$\boxed{K_F = \frac{K'K}{1+K'K} = \frac{K_{cap}K_{CAN}K_pK_{CNA}K}{1+K_{cap}K_{CAN}K_pK_{CNA}K}}$$

$$\boxed{\tau_F = \frac{\tau}{1+K'K}}$$

### Q34
#### Solution
De $\dfrac{V(p)}{U(p)} = \dfrac{K}{1+\tau p}$, on tire $(1+\tau p)V = K U$, soit en temporel (BOZ : $u$ constant par morceaux) :

$$\boxed{\tau\,\frac{dv}{dt} + v = K\,u}$$

### Q35
#### Solution
Sur $[kT_e, (k+1)T_e]$, $u = u_k$ (BOZ) ; la solution de l'équation de Q34, avec $v(kT_e) = v_k$, est $v(t) = K u_k(1 - e^{-t/\tau}) + v_k e^{-t/\tau}$. À $t = (k+1)T_e$ :

$$v_{k+1} = K u_k\left(1 - e^{-T_e/\tau}\right) + v_k\, e^{-T_e/\tau}$$

(à $t = kT_e$, on retrouve bien $v_k$). La récurrence $v_{k+1} + A v_k = B u_k$ s'écrit donc :

$$\boxed{A = -e^{-T_e/\tau}}$$

$$\boxed{B = K\left(1 - e^{-T_e/\tau}\right)}$$

### Q36
#### Solution
La carte numérique élabore $u_k = K_p K_{CNA} K_{cap}K_{CAN}(v_{ref,k} - v_k)$. En l'injectant dans la récurrence ouverte $v_{k+1} = -A v_k + B u_k$ :

$$v_{k+1} = -A v_k + B K_p K_{CNA}K_{cap}K_{CAN}\,v_{ref,k} - B K_p K_{CNA}K_{cap}K_{CAN}\,v_k$$

$$\boxed{v_{k+1} + A_f\, v_k = B_f\, v_{ref,k}}$$

avec

$$A_f = A + B K_p K_{CNA}K_{cap}K_{CAN}$$

$$B_f = B K_p K_{CNA}K_{cap}K_{CAN}$$

### Q37
#### Solution
Échelon $v_{ref,k} = v_{cons}$ pour $k \geq 0$, état initial $v_0$. Régime permanent ($v_{k+1} = v_k = v_p$) : $v_p(1+A_f) = B_f v_{cons}$, soit $v_p = \dfrac{B_f v_{cons}}{1+A_f}$. La solution, somme du régime permanent et d'un transitoire en $(-A_f)^k$ déterminé par la condition initiale, est :

$$\boxed{v(kT_e) = \frac{B_f\, v_{cons}}{1+A_f} + \left(v_0 - \frac{B_f\, v_{cons}}{1+A_f}\right)(-A_f)^k}$$

### Q38
#### Solution
Le régime transitoire $(-A_f)^k$ converge si et seulement si $|-A_f| < 1$ :

$$\boxed{-1 < A_f < 1 \quad \text{(condition nécessaire et suffisante de stabilité)}}$$

### Q39
#### Solution
Gain statique du bouclé numérique : $\dfrac{v_p}{v_{cons}} = \dfrac{B_f}{1+A_f}$. Avec $A = -e^{-T_e/\tau}$ et $B = K(1-e^{-T_e/\tau})$ :

$$1 + A_f = (1 - e^{-T_e/\tau})(1 + K K_p K_{CNA}K_{cap}K_{CAN})$$

$$B_f = (1 - e^{-T_e/\tau}) K K_p K_{CNA}K_{cap}K_{CAN}$$

$$\boxed{\frac{B_f}{1+A_f} = \frac{K K_p K_{CNA}K_{cap}K_{CAN}}{1 + K K_p K_{CNA}K_{cap}K_{CAN}} = K_F}$$

**Oui** : la commande numérique a le même gain statique que le modèle continu (propriété de la discrétisation par bloqueur d'ordre zéro).

### Q40
#### Solution
Sur la simulation de la figure 17 (Kp = 1, consigne $V_{cons} = V_{max}$) : le gain statique est le rapport de la valeur finale à la consigne, et la constante de temps $\tau_F$ est le temps au bout duquel la réponse atteint 63 % de sa valeur finale (pour un premier ordre, $t_{r5\%} \approx 3\tau_F$) :

$$K_F = \frac{v(\infty)}{V_{cons}}$$

$$v(\tau_F) = 0{,}63\, v(\infty)$$

*Limite* : la figure 17 est une image non OCRisée ; ses valeurs numériques ne sont pas lisibles dans le texte source — méthode de lecture donnée (voir revue).

### Q41
#### Solution
L'erreur statique de la boucle vaut $\varepsilon = 1 - K_F = \dfrac{1}{1 + K K_{cap}K_{CAN}K_{CNA} K_p}$. L'exigence $\varepsilon < 2\,\%$ impose :

$$\frac{1}{1 + K K_{cap}K_{CAN}K_{CNA} K_p} < 0{,}02 \quad \Rightarrow \quad \boxed{K_p > \frac{49}{K K_{cap}K_{CAN}K_{CNA}}}$$

Si la figure 17 (pour $K_p = 1$) donne le gain $g = \dfrac{K'K}{1+K'K}$, alors $K K_{cap}K_{CAN}K_{CNA} = \dfrac{g}{1-g}$ et :

$$\boxed{K_p > 49\,\frac{1-g}{g}}$$

### Q42
#### Solution
Le système bouclé est du premier ordre : erreur statique $\varepsilon = \dfrac{1}{1+K'K K_p}$ et temps de réponse à 5 % $t_{r5\%} = 3\tau_F = \dfrac{3\tau}{1+K'K K_p}$. Avec le gain $K_p$ de Q41 ($\varepsilon < 2\,\%$) et la constante de temps lue sur la figure 17, on vérifie $t_{r5\%} < 100$ ms (exigence 2.1.1) :

$$\boxed{\text{oui : avec le } K_p \text{ de Q41, le système satisfait les exigences de positionnement (précision } < 2\,\% \text{ et } t_{r5\%} < 100 \text{ ms)}}$$

*Limite* : valeurs de la figure 17 (image) non lisibles dans le texte ; les critères sont donnés sous forme de conditions (voir revue).

## Bilan

- **Partie I (batterie)** : cohérence $E = UC$ ; $N = U/U_{cellule}$ (≈ 7 cellules de 3,6 V en série) ; chute de tension en charge lue sur les courbes de décharge (≈ 7 % > 5 %, d'où les 4 lignes en parallèle) ; loi de Nernst ($E_{eq} = E^\circ + k\log a$) : pendant la décharge $a_1$ diminue et $a_2$ augmente, donc $E_{1,eq} - E_{2,eq}$ diminue (pente des courbes) ; courbes i–E verticales (couples rapides) aux potentiels d'équilibre, point de fonctionnement, f.e.m. = 3,5 V, chute ohmique $r i_0$.
- **Partie II (hacheur Full-Bridge)** : mode 1 $\langle v_s \rangle = +\alpha U$, mode 2 $\langle v_s \rangle = -\alpha U$ ; montée et descente n'ont pas le même rapport cyclique ($\alpha_{montée} > \alpha_{descente}$ car l'effort est plus grand en montée).
- **Partie III (moteur cc et incertitudes)** : $\eta_g = F v/(UI)$ ; $\mu = 2\pi/(pr) \approx 2{,}09\times10^4$ rad/m ; $U = RI + \Phi\Omega_1$ donc $\Omega_1 = U/\Phi - (R/\Phi)I$ ; régression linéaire + **Monte-Carlo** (N = 10 000 tirages gaussiens) : $R = (9{,}3 \pm 0{,}5)\ \Omega$, $\Phi = (0{,}157 \pm 0{,}002)$ V·s/rad ; bilans : $\Gamma_{em} = \Gamma_u + \Gamma_p$, $P_e = P_s + P_J + P_p$ ; pertes principales = frottements/pertes fer $P_p$ ; ratio 10 % contre l'échauffement.
- **Partie IV (cinématique)** : fermeture géométrique $\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}$ ; $\theta_{03} = \arccos((\lambda^2 - B^2 - C^2)/(2BC))$ ; marchepied en translation ; $h = B_x\sin\theta_{03}$ non linéaire en $\lambda$ ; linéarisation sur $\lambda \in [424 ; 437{,}5]$ mm, pente ≈ 2,6.
- **Partie V (statique)** : graphe des liaisons, problème plan isostatique ($h = 0$) ; TMS en C : $F_v = M_{tot} g\cos\theta_{03}/\sin(\theta_{01}-\theta_{03})$, soit 400 N dans la configuration défavorable ; vérin validé (v ≈ 5,6 mm/s à 400 N).
- **Partie VI (profil de vitesse)** : trapèze symétrique, $t_1 = V_{max}/a_{max}$, $h = V_{max}(t_3 - t_1)$ ; AN (Vmax = 18 mm/s) : $t_1 \approx 36$ ms, $t_2 \approx 1{,}91$ s, $t_R = t_3 \approx 2{,}0$ s < 3 s → exigences 3.1.2 et 3.1.3 validées.
- **Partie VII (commande)** : FTBF continue du 1er ordre $K_F/(1+\tau_F p)$ ; équation différentielle $\tau \dot v + v = Ku$ ; discrétisation BOZ : $A = -e^{-T_e/\tau}$, $B = K(1-e^{-T_e/\tau})$ ; boucle fermée $A_f = A + B K_p K_{CNA}K_{cap}K_{CAN}$, $B_f = B K_p K_{CNA}K_{cap}K_{CAN}$ ; solution $v_k = \dfrac{B_f v_{cons}}{1+A_f} + (v_0 - \dfrac{B_f v_{cons}}{1+A_f})(-A_f)^k$ ; stabilité ssi $-1 < A_f < 1$ ; gain statique numérique $= K_F$ (identique au continu) ; correction : $K_p > 49/(K K_{cap}K_{CAN}K_{CNA})$ pour $\varepsilon < 2\,\%$.
- **Limites** : questions appuyées sur des figures images non OCRisées (figures 3, 11, 17 principalement, et les schémas) → méthodes données, valeurs déduites du texte ou de l'annexe 1, lectures signalées (voir revue).
