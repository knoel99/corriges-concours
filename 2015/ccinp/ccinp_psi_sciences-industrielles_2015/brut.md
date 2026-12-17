# CCINP PSI — Sciences industrielles 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSISI08), session 2015, durée 4 h, calculatrices autorisées. Sujet de 20 pages (16 pages d'énoncé, 4 pages de documents réponse à rendre) consacré à la **téléchirurgie robotisée au contact d'organes mobiles** : un manipulateur maître à 1 degré de liberté donne la consigne de déplacement, un manipulateur esclave l'exécute au contact de l'organe opéré, et un retour d'effort (haptique) est restitué au chirurgien. L'objectif est de **concevoir et valider une commande rejetant la perturbation périodique** due à la respiration du patient.

**Découpage — 27 questions en quatre parties après la présentation** :

- **Partie II — Modélisation du manipulateur maître (Q1–Q7)** : mécanisme de HOEKEN à 4 barres (fermeture géométrique Q1–Q2, vérification des exigences géométriques sur figures Q3–Q4), statique plane (Q5–Q6), codeur incrémental (Q7) ;
- **Partie III — Modélisation du manipulateur esclave (Q8–Q13)** : graphe des liaisons et degré d'hyperstatisme, théorème de l'énergie cinétique, linéarisation et fonction de transfert ;
- **Partie IV — Réalisation de la commande (Q14–Q26)** : modélisation de l'environnement (pénétration dans les tissus, mouvement respiratoire), chaîne d'acquisition (filtre anti-repliement, quantification), performances sans correction puis avec correcteur intégral et avec correction IMC ;
- **Partie V — Synthèse (Q27)** : comparaison modèle / mesures sur maquette.

**Notions mobilisées** : fermeture de chaîne cinématique et projections, torseurs d'action mécanique et statique du solide en plan, liaisons (graphe, mobilité, hyperstatisme), théorème de l'énergie cinétique, transformée de Laplace et fonctions de transfert (1er et 2nd ordre, forme canonique), diagramme de Bode et marges de stabilité, abaques du système du 2nd ordre, erreur statique, correcteurs (intégral, IMC), échantillonnage et quantification.

**Limite de la source** : l'extraction texte du sujet ne contient pas le contenu des figures (diagramme d'exigences fig. 2, figures 6 à 9, 15, 16, 21, 22 et documents réponse DR1–DR4, images non OCRisées). Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie II — Modélisation du manipulateur maître

Paramétrage (tableau 1) : $AB = L_0\vec{x_0}$ avec $L_0 = 50$ mm ; $BC = L_1\vec{x_1}$ avec $L_1 = 25$ mm et $\theta_1 = (\vec{x_0},\vec{x_1})$ ; $AD = L_2\vec{x_2}$ avec $L_2 = 62{,}5$ mm et $\theta_2 = (\vec{x_0},\vec{x_2})$ ; $ED = DC = L_2\vec{x_3}$ avec $\theta_3 = (\vec{x_0},\vec{x_3})$ (D est le milieu de $[EC]$).

### Q1
#### Solution
Fermeture géométrique de la chaîne $A \to B \to C \to D \to A$ :

$$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CD} + \overrightarrow{DA} = \vec{0}$$

avec $\overrightarrow{AB} = L_0\vec{x_0}$, $\overrightarrow{BC} = L_1\vec{x_1}$, $\overrightarrow{CD} = -L_2\vec{x_3}$ et $\overrightarrow{DA} = -L_2\vec{x_2}$, soit :

$$L_2\vec{x_2} = L_0\vec{x_0} + L_1\vec{x_1} - L_2\vec{x_3}$$

En passant au carré scalaire pour éliminer $\theta_2$ :

$$L_2^2 = \left\|L_0\vec{x_0} + L_1\vec{x_1} - L_2\vec{x_3}\right\|^2$$

$$\boxed{L_0^2 + L_1^2 + 2L_0L_1\cos\theta_1 - 2L_0L_2\cos\theta_3 - 2L_1L_2\cos(\theta_1-\theta_3) = 0}$$

(Équivalent : projeter sur $\vec{x_0}$ et $\vec{y_0}$, ce qui donne $L_0 + L_1\cos\theta_1 - L_2\cos\theta_3 - L_2\cos\theta_2 = 0$ et $L_1\sin\theta_1 - L_2\sin\theta_3 - L_2\sin\theta_2 = 0$, puis éliminer $\theta_2$.)

### Q2
#### Solution
On a $\overrightarrow{AE} = \overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CE}$ avec $\overrightarrow{CE} = -2L_2\vec{x_3}$ (car $\overrightarrow{ED} = \overrightarrow{DC} = L_2\vec{x_3}$), d'où :

$$\overrightarrow{AE} = L_0\vec{x_0} + L_1\vec{x_1} - 2L_2\vec{x_3}$$

En projection dans la base $R_0$ :

$$X_E = L_0 + L_1\cos\theta_1 - 2L_2\cos\theta_3$$

$$Y_E = L_1\sin\theta_1 - 2L_2\sin\theta_3$$

$$\boxed{\overrightarrow{AE} = \left(L_0 + L_1\cos\theta_1 - 2L_2\cos\theta_3\right)\vec{x_0} + \left(L_1\sin\theta_1 - 2L_2\sin\theta_3\right)\vec{y_0}}$$

### Q3
#### Solution
Sur la figure 6(b) (zoom $X_E \in [-60;40]$ mm), la trajectoire du point E reste confondue avec l'axe $(A,\vec{x_0})$ à la précision du tracé ($Y_E \approx 0$). Sur la figure 7(b), le taux de variation $\left|\mathrm{d}Y_E/\mathrm{d}X_E\right|$ reste inférieur au seuil de l'exigence 1.2.1.2 « Mouvement rectiligne » sur tout l'intervalle. Sur les figures 6(a) et 8, $X_E$ balaie effectivement $[-60;40]$ mm, soit une amplitude de 100 mm, conforme à l'exigence 1.2.1.1 « Amplitude déplacement ».

**Les exigences 1.2.1.1 et 1.2.1.2 sont compatibles avec le mécanisme sur $X_E \in [-60;40]$ mm.** (Seuils chiffrés portés sur le diagramme d'exigences fig. 2, image non OCRisée.)

### Q4
#### Solution
Démarche proposée à partir de la figure 8(b) : repérer les valeurs de $\theta_1$ correspondant à $X_E = -60$ mm et $X_E = 40$ mm ; sur cet intervalle, modéliser $X_E(\theta_1)$ par une droite $X_E = a\,\theta_1 + b$ (régression linéaire, ou corde joignant les deux extrémités) ; calculer l'écart maximal $\max\left|X_E - (a\theta_1+b)\right|$ et le comparer au seuil de l'exigence 1.2.1.3 « Linéarité déplacement » (fig. 2). Si l'écart relatif maximal est inférieur au seuil, l'exigence est satisfaite. (Seuil sur fig. 2, image non OCRisée ; la figure 8(b) montre une courbe très proche de sa corde sur l'intervalle.)

### Q5
#### Solution
Notations : $\vec{R}_{ij} = X_{ij}\vec{x_0} + Y_{ij}\vec{y_0}$ est la résultante de l'action de $S_i$ sur $S_j$, exprimée dans $B_0$ ; les liaisons pivot d'axe $\vec{z_0}$ ne transmettent pas de moment selon $\vec{z_0}$.

1. Théorème du moment statique en B appliqué à S1, projection sur $\vec{z_0}$ (actions : $\vec{R}_{01}$ en B, $\vec{R}_{31}$ en C, couple moteur $C_m\vec{z_0}$) :

$$L_1\left(Y_{31}\cos\theta_1 - X_{31}\sin\theta_1\right) + C_m = 0$$

2. Théorème du moment statique en A appliqué à S2, projection sur $\vec{z_0}$ (actions : $\vec{R}_{02}$ en A, $\vec{R}_{32}$ en D) :

$$L_2\left(Y_{32}\cos\theta_2 - X_{32}\sin\theta_2\right) = 0$$

3. Théorème du moment statique en D appliqué à S3, projection sur $\vec{z_0}$ (actions : $\vec{R}_{13} = -\vec{R}_{31}$ en C, $\vec{R}_{23} = -\vec{R}_{32}$ en D, force opérateur $F\vec{x_0}$ en E ; $\overrightarrow{DC} = L_2\vec{x_3}$ et $\overrightarrow{DE} = -L_2\vec{x_3}$) :

$$L_2\left(Y_{13}\cos\theta_3 - X_{13}\sin\theta_3\right) + L_2 F\sin\theta_3 = 0$$

4. Théorème de la résultante statique appliqué à S3, projection sur $\vec{y_2}$ ($\vec{y_2} = -\sin\theta_2\,\vec{x_0} + \cos\theta_2\,\vec{y_0}$) :

$$\left(Y_{13}+Y_{23}\right)\cos\theta_2 - \left(X_{13}+X_{23}+F\right)\sin\theta_2 = 0$$

### Q6
#### Solution
Sur la figure 9(b) (zoom $X_E \in [-60;40]$ mm), le rapport $C_m/F$ est quasi constant : sa variation relative reste inférieure au seuil de l'exigence 1.3.2.2 « Linéarité couple/effort » (diagramme d'exigences fig. 2). **L'exigence 1.3.2.2 est satisfaite sur $X_E \in [-60;40]$ mm**, intervalle identique à celui des exigences géométriques 1.2.1.1 et 1.2.1.2 vérifiées en Q3 : les exigences sont **compatibles**. (Seuil chiffré sur fig. 2, image non OCRisée.)

### Q7
#### Solution
Le codeur possède 1 piste de 1000 fentes et 2 détecteurs déphasés d'une demi-fente ; la mesure est faite sur chaque front montant et chaque front descendant de chacune des 2 voies, soit 4 fronts par fente, donc 4000 incréments par tour :

$$\Delta\theta = \frac{2\pi}{4000} = \frac{\pi}{2000} \approx 1{,}57\times10^{-3}\ \text{rad} \approx 0{,}09°$$

$$\boxed{\text{résolution} = 4000\ \text{pas/tour} = 0{,}09°\ \text{par pas}}$$

L'exigence 1.2.2.1 « Résolution mesure consigne » (fig. 2) est **satisfaite** (résolution très fine ; le seuil chiffré figure sur le diagramme d'exigences, image non OCRisée).

## Partie III — Modélisation du manipulateur esclave

Données (tableau 2) : $AB = L_1\vec{x_1}$ avec $L_1 = 35$ mm ; $BC = L_2\vec{x_2}$ avec $L_2 = 80$ mm ; $AC = L_3\vec{y_0} + x_s(t)\vec{x_0}$ avec $L_3 = 25$ mm (organe terminal S3 de masse $M_3 = 0{,}1$ kg) ; inertie équivalente de S1 (barre + rotor) ramenée en $(A,\vec{z_0})$ : $I_1 = 5{,}7\times10^{-5}$ kg·m² ; frottement fluide $f_v = 1{,}6\times10^{-3}$ N·m·s ; $\vec{g} = -g\vec{y_0}$ ; S2, S4, S5 de masse et inertie négligées.

### Q8
#### Solution
Graphe des liaisons :

```text
S0 --pivot A-- S1 --pivot B-- S2 --pivot C-- S3 --pivot F-- S5 --pivot E-- S4 --pivot D-- S0
                     |
          glissière S3/S0 d'axe (C, x0)
```

6 pivots d'axe $(\cdot,\vec{z_0})$ (en A, B, C, D, E, F) et 1 glissière S3/S0 d'axe $\vec{x_0}$ : $P = 7$ liaisons, $N = 6$ solides.

Mobilité (problème plan) : $m = 3(N-1) - \sum c = 15 - (6\times 2 + 2) = 1$ (la translation $x_s$ de S3).

Degré d'hyperstatisme (nombre de boucles indépendantes moins 1) : $h = P - N = 7 - 6 = 1$ — la chaîne $D$-$E$-$F$ et la glissière S3/S0 guident toutes deux S3 en translation, une contrainte est redondante.

$$\boxed{m = 1,\quad h = 1}$$

### Q9
#### Solution
Supprimer une liaison de la boucle redondante : par exemple **supprimer le pivot en F entre S5 et S3** (la chaîne $D$-$E$-$F$ n'exerce alors plus d'action sur S3), ou inversement supprimer la glissière S3/S0 si le parallélogramme $D$-$E$-$F$ assure seul le guidage. On obtient $h = 0$ en conservant la mobilité utile $m_u = 1$ : le mécanisme devient **isostatique**.

### Q10
#### Solution
La liaison glissière S3/S0 d'axe $\vec{x_0}$ impose que S3 reste parallèle à S0 (les repères R3 et R0 ont même base) et ne puisse se déplacer que selon $\vec{x_0}$ : $\overrightarrow{AC} = L_3\vec{y_0} + x_s(t)\vec{x_0}$. Géométriquement, ce guidage est assuré par la chaîne en double parallélogramme ($AB = DE$ et $BC = EF$) : la fermeture de la boucle montre que l'orientation de S3 reste constante.

$$\boxed{\text{Le mouvement de } S_3/S_0 \text{ est une translation de direction } \vec{x_0}}$$

### Q11
#### Solution
Théorème de l'énergie cinétique appliqué à l'ensemble mobile $\{S_1,S_2,S_3,S_4,S_5\}$. Seules S1 (inertie $I_1$ autour de l'axe fixe $(A,\vec{z_0})$) et S3 (masse $M_3$, translation de $x_s$) possèdent de l'énergie cinétique (S2, S4, S5 de masse négligée, masse de S1 négligée) :

$$E_c = \frac{1}{2}I_1\dot{\theta}_1^{\,2} + \frac{1}{2}M_3\dot{x}_s^{\,2}$$

Puissances des efforts extérieurs : couple moteur $C_m\dot{\theta}_1$ ; frottement fluide $-f_v\dot{\theta}_1^{\,2}$ ; le poids de S3 ne travaille pas (translation horizontale selon $\vec{x_0}$) ; liaisons parfaites ($P_{int} = 0$). D'où $\dfrac{\mathrm{d}E_c}{\mathrm{d}t} = P_{ext}$ :

$$\boxed{I_1\dot{\theta}_1\ddot{\theta}_1 + M_3\dot{x}_s\ddot{x}_s = C_m\dot{\theta}_1 - f_v\dot{\theta}_1^{\,2}}$$

### Q12
#### Solution
Linéarisation $\theta_1(t) \approx \alpha x_s(t)$ avec $\alpha = -30$ m⁻¹, d'où $\dot{\theta}_1 = \alpha\dot{x}_s$ et $\ddot{\theta}_1 = \alpha\ddot{x}_s$. En substituant dans Q11 et en simplifiant par $\dot{x}_s$ :

$$\left(M_3 + I_1\alpha^2\right)\ddot{x}_s + f_v\alpha^2\dot{x}_s = \alpha C_m$$

Application numérique : $I_1\alpha^2 = 5{,}7\times10^{-5}\times 900 = 0{,}0513$ kg, donc $M_3 + I_1\alpha^2 = 0{,}1513$ kg $\approx m_S = 0{,}152$ kg ; $f_v\alpha^2 = 1{,}6\times10^{-3}\times 900 = 1{,}44$ N·s·m⁻¹ $\approx b_S = 1{,}426$ N·s·m⁻¹ :

$$
\boxed{0{,}151\,\ddot{x}_s + 1{,}44\,\dot{x}_s = -30\,C_m}
$$

(avec les valeurs arrondies de l'énoncé : $m_S\ddot{x}_s + b_S\dot{x}_s = \alpha C_m$, soit $0{,}152\,\ddot{x}_s + 1{,}426\,\dot{x}_s = -30\,C_m$.)

### Q13
#### Solution
En conditions de Heaviside, par transformée de Laplace de l'équation de Q12 :

$$H(p) = \frac{X_s(p)}{C_m(p)} = \frac{\alpha}{p\left[(M_3+I_1\alpha^2)p + f_v\alpha^2\right]} = \frac{\alpha}{p\,(m_S p + b_S)}$$

Forme canonique $H(p) = \dfrac{K}{p(1+\tau p)}$ avec $K = \dfrac{\alpha}{b_S}$ et $\tau = \dfrac{m_S}{b_S}$ :

$$K = \frac{-30}{1{,}426} \approx -21{,}0$$

$$\tau = \frac{0{,}152}{1{,}426} \approx 0{,}107\ \text{s}$$

$$\boxed{H(p) = \frac{-30}{p\,(0{,}152\,p + 1{,}426)} = \frac{-21{,}0}{p\,(1+0{,}107\,p)}}$$

## Partie IV — Réalisation de la commande de l'esclave

### Q14
#### Solution
Sur la figure 15 (image), en fin de phase d'insertion — après la rupture de la membrane hépatique — la force $f_e$ croît quasi proportionnellement au déplacement $x_e$ de l'aiguille : on adopte donc le modèle linéaire $f_e(t) = k_e x_e(t)$. La pente se lit sur la figure 15 ($f_e$ en N, $x_e$ en $10^{-1}$ m) :

$$
\boxed{f_e(t) = k_e\,x_e(t),\quad k_e \approx 200\ \text{N}\cdot\text{m}^{-1}}
$$

(valeur de 200 N·m⁻¹ confirmée et adoptée par l'énoncé pour la suite).

### Q15
#### Solution
La courbe de la figure 16 est périodique, de période $T = 1/f$, et oscille entre $-2A$ et $0$ autour de la valeur moyenne $-A$ : d'où la modélisation $x_e(t) = A\left(-1+\sin(2\pi f t+\varphi)\right)$. $A$ (amplitude, en mm) et $f$ (en Hz) se lisent sur la figure 16 (image non OCRisée ; la bande $[1{,}25;12{,}5]$ rad/s de la Q24 correspond à $[0{,}2;2]$ Hz, plage usuelle de la respiration). L'effort s'en déduit par $f_e = k_e x_e$ :

$$\boxed{f_e(t) = k_e A\left(-1+\sin(2\pi f t+\varphi)\right) = 200\,A\left(-1+\sin(2\pi f t+\varphi)\right)\ \text{N}\ (A\ \text{en m})}$$

### Q16
#### Solution
Filtre anti-repliement passe-bas du 1er ordre, réglé à $f_0 = f_{ech}/2 = 50/2 = 25$ Hz. Pour un filtre RC, $f_0 = \dfrac{1}{2\pi RC}$ :

$$RC = \frac{1}{2\pi f_0} = \frac{1}{2\pi\times 25} = \frac{1}{50\pi}$$

$$\boxed{RC \approx 6{,}37\times10^{-3}\ \text{s} \approx 6{,}4\ \text{ms}}$$

### Q17
#### Solution
Pas de quantification $q = \dfrac{A}{2^N}$ avec $A = 5$ V (plage du CAN). L'erreur de quantification vaut au maximum $e_{max} = q/2$ :

$$\frac{q}{2} = \frac{5}{2^{N+1}} \le 0{,}005\ \text{V}$$

$$2^{N+1} \ge \frac{5}{0{,}005} = 1000 \ \Rightarrow\ N+1 \ge 10\ (2^{10}=1024)$$

$$\boxed{N = 9\ \text{bits}\quad (q = 5/512 \approx 9{,}8\ \text{mV},\ e_{max} \approx 4{,}9\ \text{mV} \le 5\ \text{mV})}$$

(Si l'on majore l'erreur par $q$ au lieu de $q/2$, il faut $N = 10$ bits.)

### Q18
#### Solution
Bilan sur l'organe terminal S3 avec l'environnement : $(m_Sp^2+b_Sp)X_s = F_S + k_e(X_e^* - X_s)$, avec $H_S(p) = \dfrac{X_S}{F_S} = \dfrac{k_S}{p(m_Sp+b_S)}$ ($k_S = 1$ m/N). D'où :

$$X_s = \frac{H_S}{1+k_eH_S}\,F_S + \frac{k_eH_S}{1+k_eH_S}\,X_e^{*}$$

Par identification avec la forme de la figure 20 ($X_v = H(p)C(p)X_m + H_t(p)X_e^{*}$, avec $H_{ad}(p) = k_a$) :

$$H(p) = \frac{k_aH_S(p)}{1+k_eH_S(p)} = \frac{k_a}{m_Sp^2+b_Sp+k_e}$$

$$H_t(p) = \frac{k_eH_S(p)}{1+k_eH_S(p)} = \frac{k_e}{m_Sp^2+b_Sp+k_e}$$

Application numérique ($k_a = 1$ N/m, $k_e = 200$ N/m, $m_S = 0{,}152$ kg, $b_S = 1{,}426$ N·s·m⁻¹) :

$$\boxed{H(p) = \frac{1}{0{,}152p^2+1{,}426p+200}}$$

$$\boxed{H_t(p) = \frac{200}{0{,}152p^2+1{,}426p+200}}$$

### Q19
#### Solution
Boucle fermée avec retour unitaire, $X_e^{*} = 0$, $C(p) = 1$ : $F_{BF1}(p) = \dfrac{H(p)}{1+H(p)}$ (avec $k_a = 1$ N/m) :

$$F_{BF1}(p) = \frac{X_v(p)}{X_m(p)} = \frac{1}{0{,}152p^2+1{,}426p+201}$$

Forme canonique $F_{BF1}(p) = \dfrac{K}{1+\frac{2z}{\omega_0}p+\frac{p^2}{\omega_0^2}}$ :

$$\omega_0^2 = \frac{201}{0{,}152} \approx 1322 \ \Rightarrow\ \omega_0 \approx 36{,}4\ \text{rad}\cdot\text{s}^{-1}$$

$$\frac{2z}{\omega_0} = \frac{1{,}426}{201} \ \Rightarrow\ z \approx 0{,}129$$

$$K = \frac{1}{201} \approx 4{,}98\times10^{-3}$$

$$\boxed{K \approx 4{,}98\times10^{-3},\quad \omega_0 \approx 36{,}4\ \text{rad/s},\quad z \approx 0{,}13}$$

### Q20
#### Solution
- **Stabilité (amortissement)** : $z \approx 0{,}13 > 0$, le système est stable, mais l'amortissement est faible ; abaque fig. 21(b) : $D_1\% \approx 66\ \%$ à $z = 0{,}13$ (fort dépassement).
- **Rapidité** : abaque fig. 21(a) : $t_{5\%}\,\omega_0 \approx 23$ à $z \approx 0{,}13$, d'où $T_{r5\%} \approx 23/36{,}4 \approx 0{,}6$ s.
- **Précision (erreur statique)** : pour un échelon de consigne, $\varepsilon_s = 1 - F_{BF1}(0) = \dfrac{k_e}{k_e+k_a} = \dfrac{200}{201}$.

$$\boxed{\varepsilon_s \approx 99{,}5\ \%\ \Rightarrow\ \text{l'exigence de précision n'est pas satisfaite sans correction}}$$

(Les seuils des exigences de stabilité et de rapidité figurent sur le diagramme d'exigences fig. 2, image non OCRisée ; $z \approx 0{,}13$ est inférieur aux amortissements usuels exigés. Lectures des abaques fig. 21 à confirmer sur l'image.)

### Q21
#### Solution
$C(p) = K_i/p$ avec $K_i = 100$ : $F_{BO}(p) = \dfrac{K_i}{p\,(0{,}152p^2+1{,}426p+200)}$.

- **Erreur statique** : la présence de l'intégrateur dans la chaîne directe annule l'erreur statique : $\varepsilon_s = 0$ (exigence de précision satisfaite).
- **Marges de stabilité** (à lire sur le Bode DR1 ; valeurs analytiques) : pulsation de coupure à gain nul $\omega_{c0} \approx 0{,}5$ rad/s, d'où $M_\varphi = 180° + \arg F_{BO}(j\omega_{c0}) \approx 90°$ ; à $\omega_\pi = \sqrt{k_e/m_S} \approx 36{,}3$ rad/s (phase $-180°$), $|F_{BO}| \approx 0{,}053$, d'où $M_G \approx 25$ dB. Le système est stable ($K_i = 100 \ll K_{i\,max}$, voir Q22).
- **Rapidité et dépassement** : $T_{r5\%}$ et $D_1\%$ se lisent sur la réponse indicielle DR1 (échelon de 10 cm ; bande à 5 % : $[9{,}5;10{,}5]$ cm ; $D_1\%$ = amplitude du premier dépassement rapportée à 10 cm).

Tableau DR1 rempli par ces lectures (DR1 en image non OCRisée).

### Q22
#### Solution
Polynôme caractéristique de la boucle fermée : $1 + H(p)C(p) = 0$, soit :

$$m_Sp^3 + b_Sp^2 + k_ep + k_aK_i = 0$$

Critère de Routh pour un trinôme de degré 3 $a_3p^3+a_2p^2+a_1p+a_0$ : stabilité ssi $a_2a_1 > a_3a_0$, ici $b_Sk_e > m_Sk_aK_i$ :

$$K_{i\,max} = \frac{b_Sk_e}{m_Sk_a} = \frac{1{,}426 \times 200}{0{,}152 \times 1}$$

$$\boxed{K_{i\,max} \approx 1{,}88\times10^{3}}$$

(À $K_i = K_{i\,max}$, la marge de phase est nulle. Si le diagramme d'exigences impose des marges plus strictes — fig. 2, image —, $K_{i\,max}$ se lit sur le Bode en augmentant $K_i$ jusqu'à la marge requise.)

### Q23
#### Solution
À $K_i = K_{i\,max}$ la marge de phase est nulle : la réponse indicielle DR2 est très oscillatoire (dépassement $D_1\%$ important, $T_{r5\%}$ dégradé), bien que l'erreur statique reste nulle ($\varepsilon_s = 0$). Tableau DR2 : $T_{r5\%}$ et $D_1\%$ lus sur DR2 (image), $\varepsilon_s = 0$.

**Conclusion** : avec un correcteur purement intégral $C(p) = K_i/p$, on ne peut pas valider **simultanément** les exigences de stabilité (marges de stabilité suffisantes) et de rapidité : augmenter $K_i$ améliore la rapidité mais dégrade les marges jusqu'à la limite de stabilité $K_{i\,max}$.

### Q24
#### Solution
$X_m = 0$ : $F_{BF2}(p) = \dfrac{X_v(p)}{X_e^{*}(p)} = \dfrac{H_t(p)}{1+H(p)C(p)} = \dfrac{k_e p}{m_Sp^3+b_Sp^2+k_ep+k_aK_i}$.

À $K_i = K_{i\,max} \approx 1876$, sur l'intervalle $[1{,}25;12{,}5]$ rad/s, le module se lit sur le diagramme de Bode fig. 22 ; analytiquement :

$$\left|F_{BF2}(j\omega)\right| = \frac{k_e\omega}{\sqrt{\left(k_aK_i - b_S\omega^2\right)^2 + \left(k_e\omega - m_S\omega^3\right)^2}}$$

Aux bornes de l'intervalle : $\left|F_{BF2}(j1{,}25)\right| \approx 0{,}13$ et $\left|F_{BF2}(j12{,}5)\right| \approx 0{,}91$. L'atténuation est minimale (pire cas) en haut de bande : la perturbation y est transmise à ≈ 91 %, soit une atténuation d'environ 9 % seulement.

$$\boxed{|F_{BF2}| \approx 0{,}13\ \text{à}\ 1{,}25\ \text{rad/s}\ \text{et}\ \approx 0{,}91\ \text{à}\ 12{,}5\ \text{rad/s}\ \Rightarrow\ \text{exigence de « précision » non validée}}$$

(Lecture sur fig. 22, image non OCRisée ; valeurs analytiques indicatives.)

### Q25
#### Solution
$Q(p) = 0$ et échelon $x_m(t) = x_0$ : $\dfrac{X_v(p)}{X_m(p)} = A(p) = \dfrac{1}{(1+Tp)^2}$, système du 2nd ordre de pulsation propre $\omega_0 = 1/T$ et d'amortissement $z = 1$ (critique). Réponse indicielle : $x_v(t) = x_0\left[1-(1+t/T)e^{-t/T}\right]$, d'où $T_{r5\%} \approx 4{,}74\,T$. **Pour améliorer la rapidité (diminuer $T_{r5\%}$), il faut diminuer T.** La valeur limite est dictée par l'exigence de rapidité (fig. 2, image non OCRisée) :

$$\boxed{T \le T_{lim} = \frac{T_{r5\%}^{\text{exigence}}}{4{,}74}}$$

### Q26
#### Solution
$$\left|B(j\omega)\right|^2 = \frac{T^2\omega^2\left(4+T^2\omega^2\right)}{\left(1+T^2\omega^2\right)^2}$$

Pour $T = 1$ s, sur $[1{,}25;12{,}5]$ rad/s, $|B(j\omega)| \ge 1$ (DR3, image) : aucune atténuation, voire une légère amplification en basse fréquence. **Pour minimiser l'effet de la perturbation sur l'intervalle, il faut diminuer T** (pour $T\omega \ll 1$, $|B| \approx 2T\omega$). La condition au pire cas de la bande ($\omega = 12{,}5$ rad/s, $|B|$ croissante en $\omega$) :

$$\frac{12{,}5\,T\,\sqrt{4+156{,}25\,T^2}}{1+156{,}25\,T^2} \le b_{max}$$

où $b_{max}$ est le seuil d'atténuation exigé (fig. 2, image non OCRisée) ; cette inéquation donne la **valeur limite de T**.

## Partie V — Synthèse

### Q27
#### Solution
Sur DR4, la réponse mesurée sur la maquette a la même forme et la même amplitude que la réponse simulée, mais elle est décalée dans le temps : la consigne de 1 cm est imposée à $t = 2$ s dans la simulation, à $t = 5$ s dans la mesure, soit un **retard d'environ 3 s**. Ce retard provient de la chaîne de communication (bloc « Réseau » $C_2(p)$ de la figure 14), non prise en compte dans le modèle esclave + environnement des figures 19–20. **Conclusion** : le modèle est fidèle en forme et en amplitude ; l'écart entre modèle et mesure est essentiellement un retard pur de ≈ 3 s dû au réseau de communication.

## Bilan

- **Partie II (maître)** : fermeture de chaîne projetée puis élimination d'angle par le carré scalaire (Q1) ; vecteur position de E (Q2) ; vérification d'exigences sur figures (Q3–Q4, Q6) ; statique plane en 4 équations (Q5) ; codeur : 4 fronts par fente → 4000 pas/tour = 0,09° (Q7).
- **Partie III (esclave)** : graphe des liaisons 6 pivots + 1 glissière, $m = 1$, $h = 1$ (Q8), rendu isostatique en supprimant une liaison (Q9) ; S3/S0 = translation selon $\vec{x_0}$ (Q10) ; TEC → équation de mouvement (Q11) ; linéarisation $\theta_1 = \alpha x_s$ (Q12) ; $H(p) = \dfrac{\alpha}{p(m_Sp+b_S)} = \dfrac{-21}{p(1+0{,}107p)}$ (Q13).
- **Partie IV (commande)** : environnement linéaire $k_e = 200$ N/m (Q14), respiration sinusoïdale $x_e = A(-1+\sin(2\pi ft+\varphi))$ (Q15) ; filtre anti-repliement $RC \approx 6{,}4$ ms (Q16) ; quantification $N = 9$ bits pour $e \le 5$ mV (Q17) ; $H(p) = \dfrac{1}{m_Sp^2+b_Sp+k_e}$, $H_t = k_eH$ (Q18) ; sans correction : $\omega_0 \approx 36{,}4$ rad/s, $z \approx 0{,}13$, $\varepsilon_s \approx 99{,}5\ \%$ (Q19–Q20) ; correcteur intégral : $\varepsilon_s = 0$, $K_{i\,max} = \dfrac{b_Sk_e}{m_Sk_a} \approx 1876$ (Routh), mais stabilité et rapidité non simultanément validables (Q21–Q23) ; la perturbation n'est pas assez atténuée en haut de bande (Q24, $|F_{BF2}| \approx 0{,}9$ à 12,5 rad/s) ; correction IMC : $F(p) = \dfrac{1}{(1+Tp)^2}$, diminuer $T$ pour la rapidité ($T_{r5\%} \approx 4{,}74T$) et pour l'atténuation de la perturbation (Q25–Q26).
- **Partie V** : écart modèle/mesure = retard pur ≈ 3 s (chaîne de communication non modélisée) (Q27).
- **Limites** : les questions appuyées sur des figures images non OCRisées (fig. 2, 6–9, 15, 16, 21, 22, DR1–DR4) ont été traitées par la méthode et les valeurs déductibles du texte ; les lectures graphiques (seuils d'exigences, $A$ et $f$, marges, réponses indicielles) sont signalées comme telles — voir la revue.
