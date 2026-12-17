# CCINP MP — Physique-chimie 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2016 (mercredi 4 mai 2016, 8 h – 12 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** et **71 questions** :

- **Problème I — Physique : étude thermique d'un bâtiment** (Q1–Q42) : modélisation d'une pièce chauffée par un radiateur (bilan thermique, analogie électrique), conduction dans un mur de béton (loi de Fourier, équation de la chaleur, régime stationnaire, résistance thermique), modélisation électrique à deux cellules et fonction de transfert (diagramme de Bode), isolation par l'intérieur ou l'extérieur, loi de Newton à la surface du mur ;
- **Problème II — Chimie : l'eau de Javel** (Q43–Q71) : configurations électroniques et représentations de Lewis des espèces chlorées, thermodynamique de la déshydratation de HClO(g), structure cristalline de NaCl, diagrammes E–pH du chlore et fabrication de l'eau de Javel, suivi spectrophotométrique et étude cinétique de la décoloration du bleu brillant par les ions hypochlorite.

**Limite de la source** : le sujet a été extrait en texte sans OCR fiable ; les figures 1, 3, 6, 7, 8, 10 et 11 (et le document réponse) sont des images sans texte exploitable. Pour les questions qui s'y appuient (Q27, Q36, Q54, Q61), la méthode est donnée et la réponse déductible du texte ou des données chiffrées est indiquée, avec la limite signalée (voir la revue).

## Problème I — Physique : étude thermique d'un bâtiment

**Préambule — I.1 Modélisation de la pièce**

### Q1 (I.1.a)
#### Solution
La capacité thermique volumique est une énergie par unité de volume et par kelvin :

$$\boxed{[C_v] = \mathrm{J\cdot m^{-3}\cdot K^{-1}}}$$

La pièce a pour volume $V = a\,b\,h = 8\times5\times2{,}5 = 100\ \mathrm{m^3}$, d'où :

$$\boxed{C = C_v\,a\,b\,h = 1{,}25\times10^{3}\times100 = 1{,}25\times10^{5}\ \mathrm{J\cdot K^{-1}}}$$

### Q2 (I.1.b)
#### Solution
Bilan d'énergie thermique pour la pièce (système fermé, seul le radiateur fournit de la puissance $P$, les parois étant parfaitement calorifugées) : la variation d'énergie interne vaut la puissance reçue. Avec $U = C\,(T - T_{\mathrm{réf}})$ (air sans changement d'état) :

$$\frac{dU}{dt} = P$$

$$\boxed{C\frac{dT}{dt} = P}$$

$$\boxed{\frac{dT}{dt} = \frac{P}{C}}$$

### Q3 (I.1.c)
#### Solution
Équation à coefficients constants, avec $T(0) = T_0 = 10\ ^\circ\mathrm{C}$ :

$$T(t) = T_0 + \frac{P}{C}\,t$$

$$\boxed{T(t) = 10 + 0{,}016\,t}$$

($T$ en $^\circ\mathrm{C}$, $t$ en s).

La pente vaut $P/C = 2000/1{,}25\times10^{5} = 0{,}016\ \mathrm{K\cdot s^{-1}}$ (soit $0{,}96\ \mathrm{K\cdot min^{-1}}$). **Tracé** : droite passant par $(0,\ 10\ ^\circ\mathrm{C})$, de pente $0{,}016\ ^\circ\mathrm{C/s}$, jusqu'à $T_f = 20\ ^\circ\mathrm{C}$. Durée :

$$t_f = \frac{(T_f - T_0)\,C}{P} = \frac{10\times1{,}25\times10^{5}}{2000}$$

$$\boxed{t_f = 625\ \mathrm{s} \approx 10\ \mathrm{min}\ 25\ \mathrm{s}}$$

### Q4 (I.1.d)
#### Solution
L'équation $C\,dT/dt = P$ est du même type que celle d'un **condensateur de capacité $C$ alimenté par une source de courant parfait $I$** : $C\,du/dt = I$. Montage analogue :

```text
   source de courant I (= P)
          │
          ●──── u(t)  (= T(t))
         ═╧═ C
          │
         masse
```

Analogies : $T(t) \leftrightarrow u(t)$ (tension aux bornes du condensateur), $C \leftrightarrow C$, $P \leftrightarrow I$ (courant débité par la source).

**Première partie — I.2 à I.5 : le mur, équation de la chaleur, régime stationnaire, résistance thermique**

### Q5 (I.2.a)
#### Solution
Seuls les quatre murs verticaux échangent avec la pièce (sol et plafond isolés) ; en négligeant l'épaisseur des murs :

$$S_p = 2(a+b)\,h$$

$$\boxed{S_p = 2\times(8+5)\times2{,}5 = 65\ \mathrm{m^2}}$$

### Q6 (I.2.b)
#### Solution
Volume de béton de l'enceinte et capacité thermique :

$$V_b = S_p\,L$$

$$C_{mur} = \rho\,c\,V_b = \rho\,c\,S_p\,L$$

$$\boxed{C_{mur} = 2{,}2\times10^{3}\times1{,}0\times10^{3}\times65\times0{,}15 = 2{,}15\times10^{7}\ \mathrm{J\cdot K^{-1}}}$$

$$\frac{C_{mur}}{C} = \frac{2{,}15\times10^{7}}{1{,}25\times10^{5}} \approx 172$$

**Commentaire** : la capacité thermique du mur est environ 170 fois celle de l'air de la pièce. Si le mur participe aux échanges, la montée en température de la pièce est beaucoup plus lente que celle du préambule : le mur apporte une forte inertie thermique.

**I.3 Généralités sur la conduction dans le mur**

### Q7 (I.3.a)
#### Solution
**Loi de Fourier** : le vecteur densité de flux thermique est proportionnel et opposé au gradient de température :

$$\vec{j} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$$

En 1D :

$$j(x,t) = -\lambda\frac{\partial T}{\partial x}$$

**Signe** : le flux thermique va des températures élevées vers les températures basses, c'est-à-dire en sens inverse du gradient de $T$.

$j(x,t)$ est la puissance thermique traversant, à l'abscisse $x$ et à l'instant $t$, l'unité de surface normale à $\vec{e_x}$ : unité $\mathrm{W\cdot m^{-2}}$.

Dimensions : $[j] = \mathrm{W\cdot m^{-2}}$ et $[\mathrm{grad}\,T] = \mathrm{K\cdot m^{-1}}$, donc :

$$\boxed{[\lambda] = \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

(unité SI de la conductivité thermique).

### Q8 (I.3.b)
#### Solution
Bilan d'énergie sur la tranche $[x,\ x+dx]$ de section $S$ (pas de source interne) : accumulation = flux entrant − flux sortant :

$$\rho\,c\,S\,dx\,\frac{\partial T}{\partial t} = S\,j(x,t) - S\,j(x+dx,t)$$

$$\rho\,c\frac{\partial T}{\partial t} = -\frac{\partial j}{\partial x}$$

Avec la loi de Fourier ($\lambda$ constante) :

$$\boxed{\frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2}}$$

$$D = \frac{\lambda}{\rho\,c} = \frac{1{,}5}{2{,}2\times10^{3}\times1{,}0\times10^{3}} = 6{,}8\times10^{-7}\ \mathrm{m^2\cdot s^{-1}}$$

C'est l'**équation de diffusion thermique**.

**I.4 Régime stationnaire**

### Q9 (I.4.a)
#### Solution
Un régime est **stationnaire** (ou permanent) lorsque les grandeurs ne dépendent plus du temps : $\partial T/\partial t = 0$ ; ici $T$ ne dépend plus que de $x$.

### Q10 (I.4.b)
#### Solution
En régime stationnaire, l'équation de diffusion donne $\partial^2 T/\partial x^2 = 0$, donc $T(x) = A x + B$. Conditions aux limites $T(0) = T_{int}$ et $T(L) = T_{ext}$ :

$$\boxed{T(x) = T_{int} + (T_{ext} - T_{int})\frac{x}{L}}$$

**Tracé** : segment de droite décroissant de $(0,\ T_{int})$ à $(L,\ T_{ext})$ — profil linéaire.

### Q11 (I.4.c)
#### Solution
Température moyenne :

$$T_{moy} = \frac{1}{L}\int_0^L T(x)\,dx = \frac{1}{L}\int_0^L\left[T_{int} + (T_{ext}-T_{int})\frac{x}{L}\right]dx$$

$$\boxed{T_{moy} = \frac{T_{int}+T_{ext}}{2}}$$

Position $x_p$ où $T = T_{moy}$ : par symétrie du profil linéaire (ou en résolvant $T(x_p) = T_{moy}$) :

$$\boxed{x_p = \frac{L}{2}}$$

Le milieu du mur est à la température moyenne.

### Q12 (I.4.d)
#### Solution
En régime stationnaire, $dT/dx = (T_{ext}-T_{int})/L$ est constant, donc :

$$\boxed{j = -\lambda\frac{dT}{dx} = \lambda\frac{T_{int}-T_{ext}}{L}}$$

$j$ est **indépendant de $x$** : le flux est uniforme dans tout le mur, ce qui traduit la conservation de l'énergie en régime permanent (pas d'accumulation dans une tranche quelconque).

### Q13 (I.4.e)
#### Solution
Le radiateur doit compenser la puissance perdue à travers les murs : $P = j\,S_p$ :

$$P = \lambda\,S_p\,\frac{T_{int}-T_{ext}}{L}$$

$$\boxed{P = \frac{1{,}5\times65\times(20-10)}{0{,}15} = 6{,}5\times10^{3}\ \mathrm{W} = 6{,}5\ \mathrm{kW}}$$

**Commentaire** : $6{,}5\ \mathrm{kW} > 2\ \mathrm{kW}$ (puissance maximale du radiateur installé) : le radiateur ne peut pas maintenir $20\ ^\circ\mathrm{C}$ dans la pièce lorsque la température extérieure est de $10\ ^\circ\mathrm{C}$.

**I.5 Résistance thermique**

### Q14 (I.5.a)
#### Solution
**Loi d'Ohm locale** : $\vec{j}_{\mathrm{él}} = \gamma\,\vec{E}$ (densité de courant = conductivité × champ électrique).

Tableau d'analogie (conduction électrique ↔ conduction thermique) :

| Électrique | Thermique |
|---|---|
| conductivité électrique $\gamma$ | conductivité thermique $\lambda$ |
| densité de courant $\vec{j}_{\mathrm{él}}$ | densité de flux thermique $\vec{j}$ |
| potentiel électrique $V$ | température $T$ |
| intensité du courant $I$ | flux (puissance) thermique $\Phi$ |

### Q15 (I.5.b)
#### Solution
Par analogie avec $R = L/(\gamma S)$ en électricité (géométrie 1D) :

$$\boxed{R_{mur} = \frac{L}{\lambda\,S_p}}$$

Unité : $\mathrm{K\cdot W^{-1}}$. Application numérique :

$$\boxed{R_{mur} = \frac{0{,}15}{1{,}5\times65} = 1{,}54\times10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

**Deuxième partie — I.6 à I.9 : modélisation électrique et fonction de transfert**

### Q16 (I.6.a)
#### Solution
**Justification** : avec les correspondances $u_1 \leftrightarrow T(t) - T_{ext}$ (température de la pièce) et $u_2 \leftrightarrow T_{moy}(t) - T_{ext}$ (température moyenne du mur), la loi des nœuds en $u_1$ reproduit le bilan thermique de la pièce (capacité $C_1$) et celle du mur (capacité $C_2$, résistances $R_1$, $R_2$ de part et d'autre du nœud intermédiaire). La source de courant $i$ représente la puissance $P$ du radiateur ; la masse est la référence de température $T_{ext}$.

Valeurs :

| Électrique | Thermique | Valeur |
|---|---|---|
| $i = I$ | $P$ | 2 kW |
| $u_1(t)$ | $T(t) - T_{ext}$ | — |
| $u_2(t)$ | $T_{moy}(t) - T_{ext}$ | — |
| $C_1$ | $C$ (pièce) | $1{,}25\times10^{5}\ \mathrm{J\cdot K^{-1}}$ |
| $C_2$ | $C_{mur}$ | $2{,}15\times10^{7}\ \mathrm{J\cdot K^{-1}}$ |
| $R_1 + R_2$ | $R_{mur}$ | $1{,}54\times10^{-3}\ \mathrm{K\cdot W^{-1}}$ |

Schéma (figure 5) : source de courant $i(t)$ au nœud $u_1(t)$ ; $C_1$ entre $u_1$ et la masse ; $R_1$ entre $u_1$ et $u_2(t)$ ; $R_2$ et $C_2$ en parallèle entre $u_2$ et la masse :

```text
              R1
   i(t)   ┌─────────┐
   ──► ●──┤         ├────●── u2(t)
     u1  │         │    │
    ┌──┴──┐       ┌┴┐  ┌┴┐
    │ C1  │       │C2│  │R2│
    └──┬──┘       └┬┘  └┬┘
       │           │    │
      ─┴───────────┴────┴─   masse (= Text)
```

### Q17 (I.6.b)
#### Solution
En régime permanent continu, les condensateurs sont des circuits ouverts ; le courant $I$ traverse $R_1 + R_2$ et la tension à leurs bornes vaut $(R_1+R_2)I$. On répartit la résistance du mur en deux moitiés ($R_1 = R_2 = R_{mur}/2$), d'où :

$$\boxed{u_2(\infty) = R_2\,I = \frac{R_{mur}}{2}\,P}$$

### Q18 (I.7.a)
#### Solution
Association parallèle de $R_2$ et du condensateur $C_2$ (impédance $1/(jC_2\omega)$) :

$$\boxed{Z_2 = \frac{R_2\cdot\frac{1}{jC_2\omega}}{R_2 + \frac{1}{jC_2\omega}} = \frac{R_2}{1 + jR_2C_2\omega}}$$

### Q19 (I.7.b)
#### Solution
Association série de $R_1$ et $Z_2$ :

$$Z_1 = R_1 + Z_2 = R_1 + \frac{R_2}{1+jR_2C_2\omega}$$

$$\boxed{Z_1 = \frac{(R_1+R_2) + jR_1R_2C_2\omega}{1 + jR_2C_2\omega}}$$

### Q20 (I.7.c)
#### Solution
Loi des nœuds au nœud $u_1$ : le courant $i$ se répartit entre $C_1$ et la branche d'impédance $Z_1$ :

$$i(t) = C_1\frac{du_1}{dt} + \frac{u_1}{Z_1}$$

En notation complexe (référence de phase sur $i$, amplitude $I_0$) :

$$\boxed{I_0 = jC_1\omega\,U_1 + \frac{U_1}{Z_1}}$$

### Q21 (I.7.d)
#### Solution
De Q20 : $U_1 = \dfrac{Z_1 I_0}{1 + jC_1\omega Z_1}$. En remplaçant $Z_1$ (Q19) :

$$U_1(j\omega) = \frac{(R_1+R_2) + jR_1R_2C_2\omega}{(1+jR_2C_2\omega) + jC_1\omega\left[(R_1+R_2) + jR_1R_2C_2\omega\right]}\ I_0$$

Le numérateur se factorise par $(R_1+R_2)$ et le dénominateur se développe en $1 + j((R_1+R_2)C_1 + R_2C_2)\omega - R_1R_2C_1C_2\omega^2$ :

$$\boxed{U_1(j\omega) = \frac{1 + j\frac{R_1}{R_1+R_2}R_2C_2\omega}{1 + j((R_1+R_2)C_1 + R_2C_2)\omega - R_1R_2C_1C_2\omega^2}\ (R_1+R_2)\,I_0}$$

### Q22 (I.8.a)
#### Solution
- **Basse fréquence** ($\omega \to 0$) : les condensateurs sont ouverts, $U_1 \to (R_1+R_2)I_0$ :

$$\boxed{U_{10} = U_1(0) = (R_1+R_2)\,I_0}$$

- **Haute fréquence** ($\omega \to \infty$) : $U_1 \sim \dfrac{(R_1+R_2)I_0\cdot j\frac{R_1}{R_1+R_2}R_2C_2\omega}{-R_1R_2C_1C_2\omega^2} = -j\dfrac{R_1 I_0}{C_1\omega} \to 0$.

Cohérent avec le circuit : en haute fréquence, les condensateurs court-circuitent les nœuds, $u_1 \to 0$ ; en continu, $u_1 = (R_1+R_2)i$.

### Q23 (I.8.b)
#### Solution
- **$C_2 \to 0$** : les termes en $R_2C_2$ disparaissent, $Z_2 \to R_2$ :

$$U_1 \to \frac{(R_1+R_2)I_0}{1 + j(R_1+R_2)C_1\omega}$$

(passe-bas du 1er ordre, seul $C_1$ intervient).

- **$C_2 \to \infty$** : le condensateur $C_2$ devient un fil, $Z_2 \to 0$ :

$$U_1 \to \frac{R_1 I_0}{1 + jR_1C_1\omega}$$

(passe-bas du 1er ordre avec $R_1$ seul). On retrouve ces limites en passant à la limite dans l'expression (1).

### Q24 (I.8.c)
#### Solution
$$H(j\omega) = \frac{U_1(j\omega)}{U_{10}}$$

D'après Q22, $H \to 1$ en basse fréquence et $H \to 0$ en haute fréquence : c'est un **filtre passe-bas**.

### Q25 (I.8.d)
#### Solution
Avec $R_1 = R_2 = R/2$, $C_1 = C$, $C_2 = \alpha C$ (et $R_1+R_2 = R$, $R_1R_2/(R_1+R_2) = R/4$, $R_1R_2C_1C_2 = \alpha R^2C^2/4$) :

$$\boxed{H(j\omega) = \frac{1 + j\frac{\alpha RC\omega}{4}}{1 + j\left(1+\frac{\alpha}{2}\right)RC\omega - \frac{\alpha(RC\omega)^2}{4}}}$$

### Q26 (I.9.a)
#### Solution
- **Basse fréquence** : $H \to 1$, asymptote horizontale à $0\ \mathrm{dB}$.
- **Haute fréquence** : $H \sim \dfrac{j\alpha RC\omega/4}{-\alpha(RC\omega)^2/4} = -j\dfrac{1}{RC\omega}$, donc $|H| \sim \dfrac{1}{RC\omega}$ : asymptote de pente $-20\ \mathrm{dB/décade}$.

Intersection des deux asymptotes : $\dfrac{1}{RC\omega} = 1$, soit $\omega = \dfrac{1}{RC}$, à $0\ \mathrm{dB}$.

**Diagramme de Bode asymptotique** : gain $0\ \mathrm{dB}$ pour $\omega < 1/(RC)$, puis droite de pente $-20\ \mathrm{dB/décade}$ passant par le point $(1/(RC),\ 0\ \mathrm{dB})$.

### Q27 (I.9.b)
#### Solution
Pour $\alpha = 200$, $H(j\omega)$ (Q25) comporte un zéro et deux pôles. En posant $x = RC\omega$, le dénominateur $1 + j(1+\alpha/2)x - \alpha x^2/4$ s'annule pour $x \approx j\,0{,}0099$ et $x \approx j\,2{,}0$ ; le numérateur $1 + j\alpha x/4$ s'annule pour $x = 4/\alpha = 0{,}02$. D'où les trois pulsations caractéristiques, avec $\omega_1 < \omega_2 < \omega_3$ :

$$\omega_1 \approx \frac{2}{(\alpha+2)RC} \approx \frac{0{,}01}{RC}$$

$$\omega_2 = \frac{4}{\alpha RC} = \frac{0{,}02}{RC}$$

$$\omega_3 \approx \frac{2}{RC}$$

Avec $R = R_{mur} = 1{,}54\times10^{-3}\ \mathrm{K/W}$ et $C = 1{,}25\times10^{5}\ \mathrm{J/K}$ ($RC \approx 192\ \mathrm{s}$) : $\omega_1 \approx 5{,}2\times10^{-5}\ \mathrm{rad/s}$, $\omega_2 \approx 1{,}0\times10^{-4}\ \mathrm{rad/s}$, $\omega_3 \approx 1{,}0\times10^{-2}\ \mathrm{rad/s}$.

**Zones rectilignes** attendues sur le diagramme de Bode : $0\ \mathrm{dB}$ jusqu'à $\omega_1$, pente $-20\ \mathrm{dB/déc}$ de $\omega_1$ à $\omega_2$, retour à la pente $0$ de $\omega_2$ à $\omega_3$ (le zéro compense le premier pôle), puis $-20\ \mathrm{dB/déc}$ au-delà de $\omega_3$.

**Limite** : la figure 10 du document réponse est une image non lisible dans l'extraction ; les valeurs ci-dessus sont déduites de $H(j\omega)$ et des données numériques.

### Q28 (I.9.c)
#### Solution
Sous forme factorisée (pôle–zéro–pôle) :

$$\boxed{H(j\omega) \simeq \frac{1 + j\omega/\omega_2}{(1 + j\omega/\omega_1)(1 + j\omega/\omega_3)}}$$

### Q29 (I.9.d)
#### Solution
La pulsation de coupure est définie par $|H(j\omega_c)| = 1/\sqrt{2}$. Elle est dominée par le pôle lent $\omega_1$ (le zéro $\omega_2 \approx 2\omega_1$ ne fait que décaler légèrement la coupure, d'un facteur $\approx 1{,}4$) :

$$\omega_c \approx 1{,}4\,\omega_1 \approx 7\times10^{-5}\ \mathrm{rad\cdot s^{-1}}$$

(ordre de grandeur : $\omega_c \sim \omega_1 \approx 5\times10^{-5}\ \mathrm{rad/s}$).

Durée du régime transitoire (ordre de grandeur $1/\omega_c$) :

$$\boxed{\tau \approx \frac{1}{\omega_c} \approx 1{,}4\times10^{4}\ \mathrm{s} \approx 4\ \mathrm{h}}$$

(quelques heures).

**Troisième partie — I.10 à I.11 : isolation**

### Q30 (I.10.a)
#### Solution
Résistance thermique de la couche d'isolant (épaisseur $e$, conductivité $\lambda_i$, surface $S_p$) :

$$R_i = \frac{e}{\lambda_i\,S_p}$$

$$\boxed{R_i = \frac{0{,}05}{0{,}05\times65} = \frac{1}{65} = 1{,}54\times10^{-2}\ \mathrm{K\cdot W^{-1}}}$$

$$\frac{R_i}{R_{mur}} = \frac{1{,}54\times10^{-2}}{1{,}54\times10^{-3}} = 10$$

On retrouve bien $\beta = 10$ : on prendra $R_i = \beta R_{mur}$.

### Q31 (I.10.b)
#### Solution
L'isolant ajoute sa résistance thermique $R_i = \beta R_{mur}$ **en série** du côté où il est posé :

- **isolation intérieure** : $R_i$ en série avec $R_1$ dans la branche $u_1 \to u_2$ ;
- **isolation extérieure** : $R_i$ en série avec $R_2$ dans la branche $u_2 \to$ masse.

```text
Isolation intérieure :          Isolation extérieure :

   i(t) ●──[R1+Ri]──● u2         i(t) ●──[R1]──● u2
        │           │                    │        │
       C1          C2∥R2               C1       C2∥[R2+Ri]
        │           │                    │        │
       ─┴───────────┴─                 ─┴────────┴─
```

### Q32 (I.10.c)
#### Solution
En régime permanent, le mur et l'isolant sont en série, donc :

$$P_{min} = \frac{T_{int}-T_{ext}}{R_{mur}+R_i} = \frac{T_{int}-T_{ext}}{(1+\beta)R_{mur}}$$

$$\boxed{P_{min} = \frac{10}{11\times1{,}54\times10^{-3}} \approx 5{,}9\times10^{2}\ \mathrm{W} \approx 0{,}59\ \mathrm{kW}}$$

L'isolation divise par $1+\beta = 11$ la puissance nécessaire (6,5 kW → 0,59 kW) ; le radiateur de 2 kW suffit alors.

### Q33 (I.11.a)
#### Solution
**Choix : isolation par l'extérieur** (l'isolant recouvre le mur côté extérieur ; le mur, à forte capacité thermique, reste du côté chauffé de l'enveloppe isolante).

### Q34 (I.11.b)
#### Solution
En régime permanent continu, les condensateurs sont ouverts et le courant $I_0$ traverse les résistances en série. Avec $R = R_{mur}$ :

- dans les deux cas : $U_{10} = (R_1 + R_i + R_2)I_0$, soit

$$\boxed{U_{10} = (1+\beta)R\,I_0}$$

- **isolation intérieure** : $U_{20} = R_2 I_0$ :

$$\boxed{U_{20} = \frac{R}{2}\,I_0}$$

- **isolation extérieure** (choix retenu) : $U_{20} = (R_2 + R_i)I_0$ :

$$\boxed{U_{20} = \left(\beta+\frac{1}{2}\right)R\,I_0}$$

### Q35 (I.11.c)
#### Solution
Choix isolation extérieure : $R_1 = R/2$, $R_2 = (\beta+\tfrac12)R$, $C_1 = C$, $C_2 = \alpha C$. En réinjectant dans la formule (1) (Q21), avec $R_1+R_2 = (1+\beta)R$, $\dfrac{R_1R_2}{R_1+R_2} = \dfrac{\beta+1/2}{2(1+\beta)}R$ et $R_1R_2C_1C_2 = \dfrac{\alpha(\beta+1/2)}{2}R^2C^2$ :

$$U_1(j\omega) = (1+\beta)R I_0\,\frac{1 + j\frac{\alpha(\beta+1/2)}{2(1+\beta)}RC\omega}{1 + j\left[(1+\beta)+\alpha\left(\beta+\frac12\right)\right]RC\omega - \frac{\alpha(\beta+1/2)}{2}(RC\omega)^2}$$

$$\boxed{H(j\omega) = \frac{U_1(j\omega)}{U_{10}} = \frac{1 + j\frac{\alpha(\beta+1/2)}{2(1+\beta)}RC\omega}{1 + j\left[(1+\beta)+\alpha\left(\beta+\frac12\right)\right]RC\omega - \frac{\alpha(\beta+1/2)}{2}(RC\omega)^2}}$$

($H$ ne dépend pas de $I_0$. Pour l'isolation intérieure, seul le terme en $\alpha$ du dénominateur change : $\alpha(\beta+\tfrac12)$ devient $\alpha/2$.)

### Q36 (I.11.d)
#### Solution
Pour $\alpha = 200$, $\beta = 10$ et le choix isolation extérieure : le dénominateur $1 + j\,2111\,x - 1050\,x^2$ ($x = RC\omega$) a ses pôles en $x \approx j\,4{,}8\times10^{-4}$ et $x \approx j\,2{,}0$ ; le numérateur a son zéro en $x = 1/95{,}5 \approx 0{,}0105$. D'où $\omega_1 \approx 2{,}5\times10^{-6}\ \mathrm{rad/s} < \omega_2 \approx 5{,}4\times10^{-5}\ \mathrm{rad/s} < \omega_3 \approx 1{,}0\times10^{-2}\ \mathrm{rad/s}$.

Sur la figure 11, la courbe correspondant à l'isolation extérieure est **celle de plus basse pulsation de coupure** (réponse la plus lente). La figure 11 étant une image non lisible dans l'extraction, l'identification se fait par le calcul ; la pulsation de coupure vaut :

$$\omega_c \approx \omega_1 = \frac{1}{[(1+\beta)+\alpha(\beta+1/2)]RC} \approx 2{,}5\times10^{-6}\ \mathrm{rad\cdot s^{-1}}$$

$$\boxed{\tau_i = \frac{1}{\omega_c} \approx 4\times10^{5}\ \mathrm{s} \approx 4{,}7\ \mathrm{jours}}$$

**Commentaire** : avec isolation, le régime transitoire est beaucoup plus long que sans isolation ($\tau \approx 4\ \mathrm{h}$, Q29) — l'inertie du mur, protégé par l'isolant, retarde fortement la montée en température (à l'inverse, l'isolation intérieure donnerait $\tau_i \approx 10\,RC \approx 30\ \mathrm{min}$). En régime permanent en revanche, la puissance nécessaire est divisée par 11 (Q32). L'isolation extérieure conserve le mur du côté chauffé : son inertie amortit les variations de température intérieure, c'est le meilleur choix pour le confort.

**Quatrième partie — I.12 : échanges à la surface (loi de Newton)**

### Q37 (I.12.a)
#### Solution
**Loi de Newton** (convection à une paroi) : le flux surfacique échangé entre une surface à la température $T_s$ et un fluide à la température $T_f$ est proportionnel à l'écart de température :

$$\boxed{j_{conv} = k\,(T_s - T_f)}$$

Unité de $k$ : $\mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

### Q38 (I.12.b)
#### Solution
À la surface extérieure du mur ($x = L$), le flux sortant de l'habitation vaut :

$$\boxed{\Phi = k\,S\,\left[T(L) - T_{ext}\right]}$$

### Q39 (I.12.c)
#### Solution
En écrivant $\Phi = \dfrac{T(L)-T_{ext}}{R_e}$ (analogie résistance thermique), on identifie :

$$\boxed{R_e = \frac{1}{k\,S} = \frac{1}{10\times65} = 1{,}54\times10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

Comparaisons : $R_e = R_{mur}$ (coïncidence numérique, car $k = \lambda/L = 10\ \mathrm{SI}$ ici) et $R_e = R_i/10$ : la convection extérieure est du même ordre que la conduction dans le mur, et négligeable devant l'isolant.

### Q40 (I.12.d)
#### Solution
**Conséquence principale** : la résistance de convection extérieure n'est pas négligeable devant celle du mur — elle s'ajoute en série et double presque la résistance totale de la paroi ; il faut la prendre en compte dans le bilan.

Nouvelle puissance à fournir (sans isolation) :

$$P = \frac{T_{int}-T_{ext}}{R_{mur}+R_e}$$

$$\boxed{P = \frac{10}{2\times1{,}54\times10^{-3}} = 3{,}25\times10^{3}\ \mathrm{W} = 3{,}25\ \mathrm{kW}}$$

(avec isolation : $P = \dfrac{10}{R_i+R_{mur}+R_e} \approx 0{,}54\ \mathrm{kW}$). Sans isolation, 3,25 kW > 2 kW : le radiateur reste insuffisant.

### Q41 (I.12.e)
#### Solution
- **Sol** : la pièce échange aussi avec le sol, supposé à température constante → on ajoute une **résistance thermique $R_{sol}$ en parallèle**, entre le nœud $u_1$ et la masse.
- **Fenêtre** : déperdition supplémentaire à travers le vitrage → **résistance $R_{fen} = 1/(U\,S_{fen})$** en parallèle (coefficient surfacique $U$ de la fenêtre).

Modèle électrique plus complet : source de courant $P$ et condensateur $C_1$ au nœud $u_1$ ; trois branches vers la masse ($T_{ext}$) : $R_{mur}+R_e$ (mur + convection), $R_{sol}$ (sol), $R_{fen}$ (fenêtre) :

```text
        i(t) (= P)
          │
    ┌─────┴─────┐
   C1    Rmur+Re   Rsol   Rfen
    │      │        │      │
    └──────┴────────┴──────┴──  masse (= Text)
          u1(t)
```

### Q42 (I.12.f)
#### Solution
Sur les thermographies infrarouges de la figure 1, le phénomène négligé dans tout le problème est le **rayonnement thermique** (échanges radiatifs infrarouges entre les parois et l'extérieur, loi de Stefan-Boltzmann) — c'est précisément ce rayonnement que capte la caméra thermique.

## Problème II — Chimie : l'eau de Javel

**Première partie — II.1 à II.3 : généralités**

### Q43 (II.1.a)
#### Solution
Configurations électroniques à l'état fondamental :

- O ($Z = 8$) : $1s^2\,2s^2\,2p^4$
- Cl ($Z = 17$) : $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$
- O$^{2-}$ : $1s^2\,2s^2\,2p^6$ (structure du néon)
- Cl$^-$ : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$ (structure de l'argon)

### Q44 (II.1.b)
#### Solution
Représentations de Lewis (doublets non liants entre parenthèses) :

```text
ClO⁻   : [ Cl — O ]⁻   3 doublets non liants sur Cl, 3 sur O (charge − sur O)
ClO₂⁻  :   O=Cl—O⁻    Cl central : 2 doublets ; O= : 2 doublets ; O⁻ : 3 doublets
ClO₃⁻  :  O=Cl(=O)—O⁻  Cl central : 1 doublet ; chaque O= : 2 doublets ; O⁻ : 3 doublets
HClO   :  H—O—Cl      O central : 2 doublets ; Cl : 3 doublets
Cl₂    :  Cl—Cl       3 doublets non liants sur chaque Cl
```

### Q45 (II.1.c)
#### Solution
Nombres d'oxydation du chlore (H : +I, O : −II) :

| Espèce | Cl⁻ | Cl₂ | HClO | ClO⁻ | ClO₂⁻ | ClO₃⁻ |
|---|---|---|---|---|---|---|
| n.o. du chlore | −I | 0 | +I | +I | +III | +V |

### Q46 (II.2.a)
#### Solution
Entropie standard de la réaction (1) : $2\,\mathrm{HClO(g)} = \mathrm{Cl_2O(g)} + \mathrm{H_2O(g)}$ :

$$\Delta_r S_1^\circ = S^\circ(\mathrm{Cl_2O}) + S^\circ(\mathrm{H_2O}) - 2\,S^\circ(\mathrm{HClO})$$

$$\boxed{\Delta_r S_1^\circ(298\ \mathrm{K}) = 266{,}1 + 188{,}7 - 2\times236{,}6 = -18{,}4\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

Enthalpie libre standard, liée à la constante d'équilibre :

$$\Delta_r G_1^\circ = -RT\ln K_1^\circ$$

$$\boxed{\Delta_r G_1^\circ(298\ \mathrm{K}) = -8{,}314\times298\times\ln(11{,}1) = -5{,}96\ \mathrm{kJ\cdot mol^{-1}}}$$

**Signe de $\Delta_r S_1^\circ$ prévisible ?** Oui : la réaction transforme 2 mol de gaz en 2 mol de gaz ($\Delta n_{gaz} = 0$), donc $\Delta_r S^\circ$ est nécessairement faible ; il est négatif car les molécules formées (Cl₂O, H₂O) sont plus grosses que HClO (masse molaire plus élevée, entropie de translation plus faible).

### Q47 (II.2.b)
#### Solution
Relation de Gibbs-Helmholtz :

$$\Delta_r H_1^\circ = \Delta_r G_1^\circ + T\Delta_r S_1^\circ$$

$$\boxed{\Delta_r H_1^\circ(298\ \mathrm{K}) = -5963 + 298\times(-18{,}4) = -1{,}14\times10^{4}\ \mathrm{J\cdot mol^{-1}} \approx -11{,}4\ \mathrm{kJ\cdot mol^{-1}}}$$

**Commentaire** : la déshydratation est exothermique, modérément ($\Delta_r H^\circ < 0$).

Enthalpie standard de formation de HClO(g) :

$$\Delta_r H_1^\circ = \Delta_f H^\circ(\mathrm{Cl_2O}) + \Delta_f H^\circ(\mathrm{H_2O}) - 2\Delta_f H^\circ(\mathrm{HClO})$$

$$\boxed{\Delta_f H^\circ(\mathrm{HClO(g)}) = \frac{-80{,}3 - 241{,}3 + 11{,}4}{2} = -155\ \mathrm{kJ\cdot mol^{-1}}}$$

### Q48 (II.2.c)
#### Solution
Affinité chimique (enthalpie libre de réaction) à l'état initial : $\Delta_r G_1 = \Delta_r G_1^\circ + RT\ln Q$ avec

$$Q = \frac{(p_{\mathrm{Cl_2O}}/p^\circ)(p_{\mathrm{H_2O}}/p^\circ)}{(p_{\mathrm{HClO}}/p^\circ)^2}$$

Pas de produits initialement, donc :

$$Q = 0$$

$$\boxed{\Delta_r G_1 = -RT\ln K_1^\circ + RT\ln 0 \to -\infty < 0}$$

Le système évolue dans le **sens direct** (formation de Cl₂O et H₂O).

### Q49 (II.2.d)
#### Solution
Bilan de matière à l'avancement $\xi$, avec $n_0 = p_0V/(RT)$ moles initiales de HClO :

$$n(\mathrm{HClO}) = n_0 - 2\xi$$

$$n(\mathrm{Cl_2O}) = n(\mathrm{H_2O}) = \xi$$

La réaction conserve le nombre total de moles de gaz ($\Delta n_{gaz} = 0$), donc la pression totale reste $p_0 = 0{,}060$ bar. En posant $x = \xi/n_0$, les pressions partielles valent $p_i = x_i p_0$ et :

$$K_1^\circ = \frac{x^2}{(1-2x)^2}\ \Rightarrow\ \frac{x}{1-2x} = \sqrt{K_1^\circ} = \sqrt{11{,}1} = 3{,}33$$

$$\boxed{x = \frac{3{,}33}{1+2\times3{,}33} = 0{,}435}$$

**Composition à l'équilibre** : $x(\mathrm{Cl_2O}) = x(\mathrm{H_2O}) = 0{,}435$ et $x(\mathrm{HClO}) = 0{,}130$, soit :

$$\boxed{p(\mathrm{Cl_2O}) = p(\mathrm{H_2O}) = 0{,}026\ \mathrm{bar}}$$

$$\boxed{p(\mathrm{HClO}) = 0{,}0078\ \mathrm{bar}}$$

### Q50 (II.2.e)
#### Solution
La réaction a $\Delta n_{gaz} = 2 - 2 = 0$ : d'après la loi de modération de Van't Hoff (ou directement sur $Q$), une augmentation de pression à température constante **ne déplace pas l'équilibre** — la composition en fractions molaires est inchangée (seules les pressions partielles, proportionnelles à la pression totale, augmentent).

### Q51 (II.3.a)
#### Solution
Maille conventionnelle de NaCl :

```text
        Cl⁻ aux nœuds du cube et aux centres des 6 faces (CFC)
        Na⁺ au centre du cube et au milieu des 12 arêtes
        (sites octaédriques, tous occupés)
        4 motifs NaCl par maille
```

### Q52 (II.3.b)
#### Solution
**Coordinence** d'un ion : nombre de ses plus proches voisins de signe opposé. Dans NaCl, chaque Na⁺ est entouré de 6 Cl⁻ et chaque Cl⁻ de 6 Na⁺ :

$$\boxed{\text{coordinence } 6\ \text{(octaédrique) pour Na}^+\ \text{et Cl}^-}$$

### Q53 (II.3.c)
#### Solution
La maille contient 4 NaCl ; avec $M(\mathrm{NaCl}) = 23{,}0 + 35{,}5 = 58{,}5\ \mathrm{g\cdot mol^{-1}}$ :

$$\rho = \frac{4M}{N_A\,a^3}$$

$$a^3 = \frac{4\times58{,}5\times10^{-3}}{6{,}02\times10^{23}\times2160}$$

$$\boxed{a^3 = 1{,}80\times10^{-28}\ \mathrm{m^3} \ \Rightarrow\ a = 5{,}64\times10^{-10}\ \mathrm{m} = 564\ \mathrm{pm}}$$

Double somme des rayons ioniques : $2\,(r_{\mathrm{Na}^+} + r_{\mathrm{Cl}^-}) = 2\times(102+184) = 572\ \mathrm{pm}$. On constate $a \approx 2(r_{\mathrm{Na}^+}+r_{\mathrm{Cl}^-})$ ($564 \approx 572$ pm) : la distance Na–Cl le long de l'arête, $a/2 = 282$ pm, est égale à $r_{\mathrm{Na}^+}+r_{\mathrm{Cl}^-} = 286$ pm — **les ions Na⁺ et Cl⁻ sont quasiment au contact** dans la structure.

**Deuxième partie — II.4 à II.6 : diagrammes E–pH et fabrication de l'eau de Javel**

### Q54 (II.4.a)
#### Solution
Lecture déduite des potentiels standard du tableau 2 et des frontières tracées à concentration $1\ \mathrm{mol\cdot L^{-1}}$ (la figure 6 est une image dont les coordonnées exactes des points A–D sont illisibles ; l'affectation résulte des E° et des pentes des droites) :

| Domaine | Espèce |
|---|---|
| A | Cl⁻ |
| B | Cl₂ |
| C | HClO |
| D | ClO⁻ |

### Q55 (II.4.b)
#### Solution
L'eau de Javel se fabrique par **dismutation du dichlore en milieu basique** (soude en excès, qui déplace l'équilibre et piège Cl₂) ; pour une mole de Cl₂ (réaction 2) :

$$\boxed{\mathrm{Cl_2 + 2\,OH^- \rightarrow ClO^- + Cl^- + H_2O}}$$

(réaction 2)

### Q56 (II.4.c)
#### Solution
Le « chlore actif » à $x\%$ est la masse de Cl₂ que libère l'acidification du mélange équimolaire ClO⁻/Cl⁻ ($\mathrm{ClO^- + Cl^- + 2H^+ \rightarrow Cl_2 + H_2O}$) pour 100 g de solution. Ainsi 100 g de solution contiennent $x/71{,}0$ mol de ClO⁻ (avec $M(\mathrm{Cl_2}) = 71{,}0\ \mathrm{g\cdot mol^{-1}}$), dans un volume $0{,}100/\rho$ L :

$$c(\mathrm{ClO^-}) = \frac{x/71{,}0}{0{,}100/\rho} = \frac{10\,x\,\rho}{71{,}0}$$

- Solution à 2,6 % ($\rho_1 = 1{,}03\ \mathrm{g\cdot cm^{-3}}$) :

$$\boxed{c = \frac{10\times2{,}6\times1{,}03}{71{,}0} = 0{,}38\ \mathrm{mol\cdot L^{-1}}}$$

- Berlingot à 9,6 % ($\rho_2 = 1{,}15\ \mathrm{g\cdot cm^{-3}}$) :

$$\boxed{c = \frac{10\times9{,}6\times1{,}15}{71{,}0} = 1{,}55\ \mathrm{mol\cdot L^{-1}}}$$

### Q57 (II.4.d)
#### Solution
La réaction (2) est **exothermique** ($\Delta_r H_2^\circ = -103\ \mathrm{kJ\cdot mol^{-1}}$) : refroidir le mélange réactionnel évacue la chaleur produite, ce qui (i) déplace l'équilibre dans le sens direct par application de la loi de Van't Hoff (formation de ClO⁻ favorisée) et (ii) limite la décomposition thermique des ions ClO⁻ (réactions (3) et (4)), accélérée par la température (document n° 1).

### Q58 (II.4.e)
#### Solution
Réactions de décomposition de l'ion hypochlorite (plus petits coefficients entiers) :

$$\boxed{3\,\mathrm{ClO^- \rightarrow ClO_3^- + 2\,Cl^-}}$$

(réaction 3 : dismutation en chlorate)

$$\boxed{2\,\mathrm{ClO^- \rightarrow O_2 + 2\,Cl^-}}$$

(réaction 4 : dégagement de dioxygène)

### Q59 (II.4.f)
#### Solution
Les constantes d'équilibre se calculent à partir des potentiels standard : $\log K^\circ = \dfrac{nE^\circ_{cell}}{0{,}06}$ à 298 K ($\frac{RT}{F}\ln10 \approx 0{,}06\ \mathrm{V}$).

- **Réaction (3)** : dismutation de ClO⁻, combinaison des couples ClO₃⁻/ClO⁻ ($E^\circ = 1{,}32$ V, oxydation) et ClO⁻/Cl⁻ ($E^\circ = 1{,}73$ V, réduction), 4 électrons échangés :

$$E^\circ_{cell} = 1{,}73 - 1{,}32 = 0{,}41\ \mathrm{V}$$

$$\log K_3^\circ = \frac{4\times0{,}41}{0{,}06} = 27{,}3 \ \Rightarrow\ \boxed{K_3^\circ \approx 2\times10^{27}}$$

- **Réaction (4)** : combinaison des couples ClO⁻/Cl⁻ ($1{,}73$ V) et O₂/H₂O ($1{,}23$ V), 4 électrons échangés :

$$E^\circ_{cell} = 1{,}73 - 1{,}23 = 0{,}50\ \mathrm{V}$$

$$\log K_4^\circ = \frac{4\times0{,}50}{0{,}06} = 33{,}3 \ \Rightarrow\ \boxed{K_4^\circ \approx 2\times10^{33}}$$

$K_4^\circ \gg K_3^\circ$ : la décomposition en O₂ est thermodynamiquement beaucoup plus favorisée que la dismutation en chlorate, mais elle est cinétiquement lente en l'absence de catalyseur (document n° 1 : c'est la dismutation (3) qui assure ~95 % de la perte en ClO⁻). (À pH basique, avec le couple O₂/OH⁻ à 0,40 V, on trouverait $K_4^\circ \approx 10^{88}$ : la conclusion est inchangée.)

**Troisième partie — II.5 à II.8 : suivi spectrophotométrique et cinétique**

### Q60 (II.5.a)
#### Solution
**Absorbance** (sans unité) :

$$\boxed{A = \log_{10}\frac{I_{0,\lambda}}{I_{T,\lambda}}}$$

### Q61 (II.5.b)
#### Solution
On travaille à la longueur d'onde du **maximum d'absorption** du bleu brillant : d'après la figure 8 (spectre dont l'image est non lisible en détail), le pic se situe entre 600 et 700 nm, à $\lambda_{max} \approx 630\ \mathrm{nm}$ (valeur usuelle du bleu brillant FCF). C'est à $\lambda_{max}$ que la sensibilité est maximale et que la loi de Beer-Lambert s'applique au mieux. La solution paraît **bleue** parce qu'elle absorbe la radiation de couleur complémentaire, le **rouge-orangé** ($\lambda \approx 630\ \mathrm{nm}$).

### Q62 (II.5.c)
#### Solution
Volume de solution mère à prélever (fiole jaugée de $V = 25{,}0\ \mathrm{mL}$, concentration visée $c = 1{,}89\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$, solution mère $c_0 = 4{,}72\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$) :

$$V_{m\graveere} = \frac{c\,V}{c_0} = \frac{1{,}89\times10^{-6}\times25{,}0}{4{,}72\times10^{-6}} = 10{,}0\ \mathrm{mL}$$

**Protocole** : prélever $10{,}0\ \mathrm{mL}$ de solution mère à la **pipette jaugée** (munie d'une poire d'aspiration) ; les verser dans une **fiole jaugée de 25,0 mL** ; compléter avec de l'eau distillée jusqu'au trait de jauge ; boucher et homogénéiser par retournements.

### Q63 (II.5.d)
#### Solution
**Loi de Beer-Lambert** : $A = \varepsilon\,\ell\,c$, avec $\varepsilon$ coefficient d'absorption molaire ($\mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$), $\ell$ épaisseur de la cuve traversée ($\mathrm{cm}$, ici 1 cm) et $c$ concentration molaire ($\mathrm{mol\cdot L^{-1}}$).

**Vérification** (tableau 4) : le rapport $A/c$ vaut $1{,}238\times10^{5}$ ; $1{,}226\times10^{5}$ ; $1{,}206\times10^{5}$ ; $1{,}233\times10^{5}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$ : il est quasiment constant, donc $A \propto c$ :

$$\boxed{\text{Beer-Lambert vérifiée, avec } \varepsilon \approx 1{,}2\times10^{5}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}}\ (\ell = 1\ \mathrm{cm})$$

### Q64 (II.5.e)
#### Solution
Le **blanc** consiste à régler l'absorbance à zéro avec la cuve remplie de solvant (eau distillée) : on élimine ainsi l'absorption propre du solvant, de la cuve et de l'appareil, pour que l'absorbance mesurée ne soit due qu'à l'espèce suivie (ici le bleu brillant).

### Q65 (II.5.f)
#### Solution
La spectrophotométrie est une technique de choix ici car le bleu brillant est **coloré** et les produits sont **incolores** : seul E133 absorbe à $\lambda_{max}$, et par Beer-Lambert $A \propto [\mathrm{E133}]$ à chaque instant. La mesure est rapide, reproductible, non destructive et peut se faire en continu dans la cuve : on suit ainsi directement la cinétique de disparition du colorant.

### Q66 (II.6.a)
#### Solution
Après mélange ($V = V_1+V_2 = 26{,}0\ \mathrm{mL}$) :

$$[\mathrm{E133}]_0 = \frac{c_1V_1}{V} = \frac{4{,}54\times10^{-6}\times25{,}0}{26{,}0} = 4{,}37\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$$

$$[\mathrm{ClO^-}]_0 = \frac{c_2V_2}{V} = \frac{1{,}33\times10^{-2}\times1{,}00}{26{,}0} = 5{,}12\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$$

$$\frac{[\mathrm{ClO^-}]_0}{[\mathrm{E133}]_0} = \frac{c_2V_2}{c_1V_1} = \frac{1{,}33\times10^{-2}}{4{,}54\times10^{-6}\times25{,}0/1{,}00} \approx 117$$

Les ions ClO⁻ sont en **grand excès** (rapport $\approx 117$) : leur concentration varie de moins de 1 % au cours de la réaction et peut être considérée comme constante. On se trouve dans la situation de **l'ordre dégénéré** (pseudo-ordre) : la constante apparente $k_{app} = k[\mathrm{ClO^-}]_0^\beta$ absorbe $[\mathrm{ClO^-}]$, ce qui permet de déterminer l'ordre partiel $\alpha$ par rapport au bleu brillant.

### Q67 (II.6.b)
#### Solution
Avec $[\mathrm{ClO^-}] \approx [\mathrm{ClO^-}]_0$ constant :

$$v = k[\mathrm{E133}]^\alpha[\mathrm{ClO^-}]^\beta \approx k[\mathrm{ClO^-}]_0^\beta[\mathrm{E133}]^\alpha = k_{app}[\mathrm{E133}]^\alpha$$

$$\boxed{k_{app} = k\,[\mathrm{ClO^-}]_0^{\beta}}$$

### Q68 (II.7.a)
#### Solution
Si $\alpha = 1$ : $v = -\dfrac{d[\mathrm{E133}]}{dt} = k_{app}[\mathrm{E133}]$, d'où $[\mathrm{E133}](t) = [\mathrm{E133}]_0\,e^{-k_{app}t}$. Par Beer-Lambert, $A = \varepsilon\ell[\mathrm{E133}]$ et $A_0 = \varepsilon\ell[\mathrm{E133}]_0$, donc $A(t) = A_0\,e^{-k_{app}t}$, soit :

$$\boxed{\ln\frac{A}{A_0} = -k_{app}\,t}$$

### Q69 (II.7.b)
#### Solution
On trace $\ln(A/A_0)$ en fonction de $t$ (tableau 5, $A_0 = 0{,}582$) : les points sont alignés (coefficient de corrélation $\approx 0{,}9999$), ce qui confirme $\alpha = 1$. La pente de la régression linéaire vaut $-0{,}283\ \mathrm{min^{-1}}$ :

$$\boxed{k_{app}(298\ \mathrm{K}) \approx 0{,}28\ \mathrm{min^{-1}} = 4{,}7\times10^{-3}\ \mathrm{s^{-1}}}$$

### Q70 (II.8.a)
#### Solution
Deuxième expérience avec $c_3 = 6{,}65\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$ : après mélange, $[\mathrm{ClO^-}]_0' = \dfrac{6{,}65\times10^{-3}\times1{,}00}{26{,}0} = 2{,}56\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$, toujours en grand excès devant $[\mathrm{E133}]_0 = 4{,}37\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$ (rapport $\approx 59$) : la même méthode de l'ordre dégénéré s'applique, avec $k_{app}' = k[\mathrm{ClO^-}]_0'^\beta$.

Le rapport des concentrations en ClO⁻ entre les deux expériences vaut $\dfrac{c_2}{c_3} = \dfrac{1{,}33\times10^{-2}}{6{,}65\times10^{-3}} = 2$, donc :

$$\frac{k_{app}}{k_{app}'} = \left(\frac{c_2}{c_3}\right)^\beta = 2^\beta$$

La mesure des deux constantes apparentes suffit à déterminer $\beta$.

### Q71 (II.8.b)
#### Solution
Régression linéaire de $\ln A$ en fonction de $t$ (tableau 6 ; la pente de $\ln A = \ln A_0 - k_{app}'t$ donne $k_{app}'$ sans avoir besoin de $A_0$) : pente $= -0{,}138\ \mathrm{min^{-1}}$, d'où $k_{app}' \approx 0{,}138\ \mathrm{min^{-1}}$.

Ordre partiel $\beta$ :

$$\beta = \frac{\ln(k_{app}/k_{app}')}{\ln(c_2/c_3)} = \frac{\ln(0{,}283/0{,}138)}{\ln 2} = \frac{\ln 2{,}04}{\ln 2} \approx 1{,}0$$

$$\boxed{\beta = 1}$$

Constante de vitesse :

$$k = \frac{k_{app}}{[\mathrm{ClO^-}]_0} = \frac{0{,}283}{5{,}12\times10^{-4}}$$

$$\boxed{k \approx 5{,}5\times10^{2}\ \mathrm{L\cdot mol^{-1}\cdot min^{-1}} \approx 9{,}2\ \mathrm{L\cdot mol^{-1}\cdot s^{-1}}}$$

L'ordre global vaut $\alpha + \beta = 2$ : $v = k\,[\mathrm{E133}]\,[\mathrm{ClO^-}]$.

## Bilan

- **Problème I (thermique du bâtiment)** : bilan d'énergie sur un système fermé ($C\,dT/dt = P$, Q2) et son analogie électrique exacte (source de courant + condensateur, Q4) ; loi de Fourier et équation de diffusion $\partial T/\partial t = D\,\partial^2T/\partial x^2$ (Q7–Q8) ; en régime stationnaire profil linéaire, flux uniforme $j = \lambda\Delta T/L$, résistance thermique $R = L/(\lambda S)$ (Q10–Q15) ; modèle à deux cellules $R_1, R_2, C_1, C_2$ donnant la fonction de transfert passe-bas (1) (Q16–Q25) et son diagramme de Bode (pôle–zéro–pôle, Q26–Q29) ; isolation ($R_i = \beta R_{mur}$) : puissance en permanent divisée par $1+\beta$, mais constante de temps fortement allongée (Q30–Q36) ; loi de Newton et résistance de surface $R_e = 1/(kS)$ (Q37–Q42).
- **Problème II (eau de Javel)** : structures électroniques et de Lewis des oxoacides/oxoanions du chlore, nombres d'oxydation −I à +V (Q43–Q45) ; thermodynamique d'une réaction gazeuse : $\Delta_r G^\circ = -RT\ln K^\circ$, $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$, bilan de matière à l'équilibre avec $\Delta n_{gaz} = 0$ (Q46–Q50) ; structure CFC de NaCl, coordinence 6, $a = \sqrt[3]{4M/(\rho N_A)}$ (Q51–Q53) ; diagrammes E–pH, dismutation de Cl₂ en milieu basique, calcul du chlore actif et des concentrations commerciales, constantes d'équilibre par $\log K = nE^\circ/0{,}06$ (Q54–Q59) ; spectrophotométrie (Beer-Lambert $A = \varepsilon\ell c$, blanc, $\lambda_{max}$) et cinétique d'ordre dégénéré : $k_{app}$, $\alpha = 1$, $\beta = 1$, $k \approx 9\ \mathrm{L\cdot mol^{-1}\cdot s^{-1}}$ (Q60–Q71).
- **Limites** : les questions appuyées sur les figures 6, 7, 8, 10, 11 et le document réponse (images non OCRisées) — Q27, Q36, Q54, Q61 — ont été traitées par la méthode et les valeurs déduites des données chiffrées du texte ; aucune valeur tirée d'une figure illisible n'a été inventée (voir la revue).
