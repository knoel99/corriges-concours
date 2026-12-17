# CCINP MP — Physique-chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2016 (mercredi 4 mai 2016, 8 h – 12 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes totalement indépendants** et **71 questions** ; il faut donc partager son temps (environ 2 h par problème).

- **Problème I — Physique : étude thermique d'un bâtiment** (Q1–Q42, quatre parties) : on chauffe une pièce parallélépipédique avec un radiateur de 2 kW, d'abord en la supposant parfaitement calorifugée (Q1–Q4), puis en modélisant le mur de béton (conduction, loi de Fourier, équation de la chaleur, Q5–Q13), enfin en traduisant le tout en circuit électrique à deux cellules pour en étudier la fonction de transfert et le diagramme de Bode (Q14–Q29), l'effet d'une isolation (Q30–Q36) et les échanges convectifs à la surface (Q37–Q42). Notions mobilisées : bilan d'énergie thermique, conduction 1D, analogie électro-thermique, impédances en régime sinusoïdal forcé, filtre passe-bas, loi de Newton.
- **Problème II — Chimie : l'eau de Javel** (Q43–Q71, trois parties) : structures électroniques et de Lewis des espèces du chlore (Q43–Q45), thermodynamique de la déshydratation de HClO(g) (Q46–Q50), cristallographie de NaCl (Q51–Q53), diagrammes E–pH du chlore, fabrication et stabilité de l'eau de Javel (Q54–Q59), puis suivi spectrophotométrique (Q60–Q65) et étude cinétique de la décoloration du bleu brillant E133 par ClO⁻ (Q66–Q71).

**Difficulté et gestion du temps** : 4 h pour 71 questions, soit environ 3 min par question en moyenne. Les questions de cours ou de calcul direct rapportent vite : Q1–Q2, Q5–Q7, Q10–Q15, Q18–Q20, Q30, Q32, Q37–Q40, Q43–Q45, Q51–Q53, Q55–Q58, Q60, Q63–Q65. Ne pas rester bloqué sur les développements lourds (Q21, Q35) : la méthode compte autant que le résultat. **Questions abordables à ne pas manquer** : Q2–Q3 (bilan thermique), Q12–Q13 (flux et puissance), Q15 (résistance thermique), Q22–Q24 (limites du filtre), Q30/Q32 (isolation), Q46–Q47 (thermo), Q53 (paramètre de maille), Q56 (chlore actif), Q66–Q71 (cinétique).

**Limite de la source** : extraction texte sans OCR fiable ; les figures 1, 3, 6, 7, 8, 10, 11 et le document réponse sont des images sans texte. Pour les questions qui s'y appuient (Q27, Q36, Q54, Q61), la méthode est donnée et la réponse déductible des données chiffrées du texte, avec la limite signalée.

## Problème I — Physique : étude thermique d'un bâtiment

Cette partie enchaîne un bilan thermique élémentaire (Q1–Q4), l'étude de la conduction dans le mur (Q5–Q15) et une modélisation électrique complète (Q16–Q42). **Rappels de cours** : premier principe pour un système fermé au repos, sans travail : $dU = \delta Q$, et pour un corps de capacité thermique $C$ sans changement d'état $U = C\,T$ à une constante près ; loi de Fourier $\vec{j} = -\lambda\overrightarrow{\mathrm{grad}}\,T$ ; équation de la chaleur $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ avec $D = \lambda/(\rho c)$ ; en régime sinusoïdal forcé, impédance d'un condensateur $1/(jC\omega)$, loi des nœuds en complexes, fonction de transfert $H = S/E$ et diagramme de Bode (gain $20\log_{10}|H|$, pente $-20\ \mathrm{dB/déc}$ par pôle).

**Préambule — I.1 Modélisation de la pièce**

### Q1 (I.1.a)
> [!INDICATION]
> La capacité thermique volumique est une capacité thermique par unité de volume : écrire sa dimension à partir de l'unité de la capacité thermique (J/K).

> [!INDICATION]
> Le volume de la pièce est $a\,b\,h$ ; multiplier $C_v$ par ce volume.

#### Solution
$[C_v] = \mathrm{J\cdot K^{-1}/m^3} = \mathrm{J\cdot m^{-3}\cdot K^{-1}}$.

$$V = a\,b\,h = 8\times5\times2{,}5 = 100\ \mathrm{m^3}$$

$$\boxed{C = C_v\,V = 1{,}25\times10^{3}\times100 = 1{,}25\times10^{5}\ \mathrm{J\cdot K^{-1}}}$$

### Q2 (I.1.b)
> [!INDICATION]
> Bilan d'énergie sur la pièce seule : quelles sont les puissances thermiques reçues (la pièce est calorifugée) ?

> [!INDICATION]
> Exprimer l'énergie interne de l'air de la pièce en fonction de $C$ et $T$, puis dériver.

#### Solution
La pièce ne reçoit que la puissance $P$ du radiateur (parois calorifugées) : $dU/dt = P$. Avec $U = C\,(T-T_{\mathrm{réf}})$ :

$$\boxed{C\frac{dT}{dt} = P}$$

$$\boxed{\frac{dT}{dt} = \frac{P}{C}}$$

### Q3 (I.1.c)
> [!INDICATION]
> Équation du premier ordre à coefficients constants : solution = valeur finale + (valeur initiale − valeur finale)·exp(−t/τ) ; ici τ est infini (pas de perte), la solution est affine.

> [!INDICATION]
> La pente est $P/C$ ; la durée cherchée s'obtient en écrivant $T(t_f) = T_f$. Tracer une droite.

#### Solution
$$T(t) = T_0 + \frac{P}{C}t$$

$$\boxed{T(t) = 10 + 0{,}016\,t}$$

($T$ en $^\circ\mathrm{C}$, $t$ en s).

Tracé : droite d'origine $(0, 10\ ^\circ\mathrm{C})$, de pente $0{,}016\ ^\circ\mathrm{C/s}$ ($0{,}96\ ^\circ\mathrm{C/min}$). Durée pour atteindre $T_f = 20\ ^\circ\mathrm{C}$ :

$$t_f = \frac{(T_f-T_0)C}{P}$$

$$\boxed{t_f = \frac{10\times1{,}25\times10^{5}}{2000} = 625\ \mathrm{s} \approx 10\ \mathrm{min}\ 25\ \mathrm{s}}$$

> [!METHODE]
> Toujours commencer un bilan thermique par « quelles sont les puissances reçues ? », puis écrire $dU/dt = \sum P_{reçues}$.

### Q4 (I.1.d)
> [!INDICATION]
> Chercher un dipôle dont l'équation constitutive relie la dérivée de la tension à un courant : le condensateur, $i = C\,du/dt$. Alimenté par une source de courant.

#### Solution
Un **condensateur de capacité $C$ alimenté par une source de courant parfait $I$** vérifie $C\,du/dt = I$, du même type que $C\,dT/dt = P$. Montage :

```text
   source de courant I (= P)
          │
          ●──── u(t)  (= T(t))
         ═╧═ C
          │
         masse
```

Analogies : $T(t) \leftrightarrow u(t)$, $C \leftrightarrow C$, $P \leftrightarrow I$.

> [!PIEGE]
> Ne pas proposer un circuit RC série avec échelon de tension (qui donne $RC\,du/dt + u = E$) : ici il n'y a pas de terme en $T$, donc pas de résistance, mais une source de courant.

**Première partie — I.2 à I.5 : le mur, équation de la chaleur, régime stationnaire, résistance thermique**

### Q5 (I.2.a)
> [!INDICATION]
> Sol et plafond sont isolés : seules les quatre parois verticales comptent. La surface est le périmètre de la base fois la hauteur.

#### Solution
$$S_p = 2(a+b)\,h$$

$$\boxed{S_p = 2\times13\times2{,}5 = 65\ \mathrm{m^2}}$$

### Q6 (I.2.b)
> [!INDICATION]
> Volume de béton = surface × épaisseur ; capacité thermique = masse × capacité massique, avec masse = ρ × volume.

> [!INDICATION]
> Comparer $C_{mur}$ à $C$ (Q1) par un rapport ; conclure sur la durée de montée en température si le mur participe.

#### Solution
$$C_{mur} = \rho\,c\,S_p\,L$$

$$\boxed{C_{mur} = 2{,}2\times10^{3}\times1{,}0\times10^{3}\times65\times0{,}15 = 2{,}15\times10^{7}\ \mathrm{J\cdot K^{-1}}}$$

$$\frac{C_{mur}}{C} = \frac{2{,}15\times10^{7}}{1{,}25\times10^{5}} \approx 172$$

**Commentaire** : le mur a une capacité thermique ~170 fois supérieure à celle de l'air ; s'il participe aux échanges, la montée en température de la pièce est beaucoup plus lente (forte inertie du mur).

### Q7 (I.3.a)
> [!INDICATION]
> Rappeler la loi de Fourier ; le signe traduit que la chaleur va du chaud vers le froid. Donner la signification et l'unité de $j$ (puissance par unité de surface), puis la dimension de $\lambda$.

#### Solution
$$\vec{j} = -\lambda\,\overrightarrow{\mathrm{grad}}\,T$$

En 1D :

$$j(x,t) = -\lambda\frac{\partial T}{\partial x}$$

Le signe moins traduit que le flux va des températures élevées vers les basses (sens opposé au gradient). $j(x,t)$ = puissance traversant l'unité de surface normale à $\vec{e_x}$ à l'abscisse $x$ : unité $\mathrm{W\cdot m^{-2}}$. Alors :

$$\boxed{[\lambda] = \mathrm{W\cdot m^{-1}\cdot K^{-1}}}$$

### Q8 (I.3.b)
> [!INDICATION]
> Bilan d'énergie sur la tranche $[x, x+dx]$ : accumulation = flux entrant − flux sortant. Écrire $j(x+dx) \approx j(x) + \frac{\partial j}{\partial x}dx$.

> [!INDICATION]
> Faire entrer la loi de Fourier pour obtenir une équation aux dérivées partielles en $T$ ; identifier la diffusivité $D = \lambda/(\rho c)$.

#### Solution
$$\rho\,c\,S\,dx\,\frac{\partial T}{\partial t} = S\,j(x,t) - S\,j(x+dx,t)$$

$$\rho\,c\frac{\partial T}{\partial t} = -\frac{\partial j}{\partial x} = \lambda\frac{\partial^2 T}{\partial x^2}$$

$$\boxed{\frac{\partial T}{\partial t} = D\,\frac{\partial^2 T}{\partial x^2}}$$

$$D = \frac{\lambda}{\rho c} = 6{,}8\times10^{-7}\ \mathrm{m^2\cdot s^{-1}}$$

> [!METHODE]
> Pour établir une équation de diffusion : bilan sur une tranche élémentaire, développement de Taylor à l'ordre 1 du flux, loi constitutive (Fourier, Ohm…).

### Q9 (I.4.a)
> [!INDICATION]
> « Stationnaire » = indépendant du temps.

#### Solution
Régime stationnaire : $\partial T/\partial t = 0$, la température ne dépend plus que de $x$.

### Q10 (I.4.b)
> [!INDICATION]
> En stationnaire, que devient l'équation de diffusion ? Intégrer deux fois et appliquer $T(0) = T_{int}$, $T(L) = T_{ext}$.

#### Solution
$\partial^2 T/\partial x^2 = 0$ donc $T(x) = Ax + B$ ; avec les conditions aux limites :

$$\boxed{T(x) = T_{int} + (T_{ext}-T_{int})\frac{x}{L}}$$

Tracé : segment de droite de $(0, T_{int})$ à $(L, T_{ext})$ — profil linéaire décroissant.

### Q11 (I.4.c)
> [!INDICATION]
> $T_{moy} = \frac{1}{L}\int_0^L T(x)dx$ ; pour un profil linéaire, c'est la valeur au milieu. Où $T(x) = T_{moy}$ ?

#### Solution
$$T_{moy} = \frac{1}{L}\int_0^L T(x)\,dx$$

$$\boxed{T_{moy} = \frac{T_{int}+T_{ext}}{2}}$$

$$x_p = \frac{L}{2}$$

### Q12 (I.4.d)
> [!INDICATION]
> Appliquer Fourier au profil de Q10 ; que remarques-tu sur la dépendance en $x$ ?

#### Solution
$$j = -\lambda\frac{dT}{dx}$$

$$\boxed{j = \lambda\frac{T_{int}-T_{ext}}{L} = \mathrm{constante}}$$

Le flux est **uniforme** dans le mur : en régime permanent, aucune tranche n'accumule d'énergie.

### Q13 (I.4.e)
> [!INDICATION]
> Le radiateur compense la puissance perdue à travers tous les murs : $P = j\,S_p$. Comparer au 2 kW disponibles.

#### Solution
$$P = \lambda\,S_p\frac{T_{int}-T_{ext}}{L}$$

$$\boxed{P = \frac{1{,}5\times65\times10}{0{,}15} = 6{,}5\ \mathrm{kW}}$$

$6{,}5\ \mathrm{kW} > 2\ \mathrm{kW}$ : **le radiateur installé ne suffit pas** à maintenir $20\ ^\circ\mathrm{C}$ par $10\ ^\circ\mathrm{C}$ extérieur.

### Q14 (I.5.a)
> [!INDICATION]
> Loi d'Ohm locale : $\vec{j}_{él} = \gamma\vec{E}$. Mettre en parallèle terme à terme avec Fourier : $V \leftrightarrow T$, $I \leftrightarrow \Phi$, etc.

#### Solution
$$\vec{j}_{\mathrm{él}} = \gamma\,\vec{E}$$

| Électrique | Thermique |
|---|---|
| $\gamma$ | $\lambda$ |
| $\vec{j}_{\mathrm{él}}$ | $\vec{j}$ (flux thermique) |
| $V$ (potentiel) | $T$ (température) |
| $I$ (intensité) | $\Phi$ (puissance thermique) |

### Q15 (I.5.b)
> [!INDICATION]
> En 1D, $R = \Delta V/I$ avec $\Delta V = L\,E$ et $I = jS$ ; transposer avec l'analogie de Q14.

#### Solution
$$R_{mur} = \frac{L}{\lambda S_p}$$

Unité $\mathrm{K\cdot W^{-1}}$.

$$\boxed{R_{mur} = \frac{0{,}15}{1{,}5\times65} = 1{,}54\times10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

> [!METHODE]
> En conduction thermique 1D, retenir directement $R_{th} = L/(\lambda S)$ et $\Phi = \Delta T/R_{th}$ (loi d'Ohm thermique).

#### Compléments de cours — conduction thermique dans un mur

**Loi de Fourier et signification du signe.** Le vecteur densité de flux thermique $\vec{j}$ (en $\mathrm{W\cdot m^{-2}}$) est proportionnel au gradient de température, avec un signe moins : la chaleur se propage spontanément des zones chaudes vers les zones froides. En géométrie 1D suivant $x$ : $j = -\lambda\,\partial T/\partial x$.

**Équation de la chaleur.** Le bilan d'énergie sur une tranche $[x, x+dx]$ (sans source interne, avec $\rho$, $c$, $\lambda$ constants) donne $\rho c\,\partial T/\partial t = \lambda\,\partial^2 T/\partial x^2$, soit $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ avec la diffusivité $D = \lambda/(\rho c)$ (en $\mathrm{m^2/s}$). Ici $D = 6{,}8\times10^{-7}\ \mathrm{m^2/s}$ : la chaleur met environ $L^2/D \approx 3{,}3\times10^{5}\ \mathrm{s}$ (quelques jours) à traverser le mur, ce qui justifie le quasi-stationnaire dans une pièce.

**Régime stationnaire.** $\partial T/\partial t = 0$ : le profil est linéaire, $T(x) = T_{int} + (T_{ext}-T_{int})x/L$, le flux $j = \lambda(T_{int}-T_{ext})/L$ est uniforme, et la résistance thermique $R_{th} = L/(\lambda S)$ relie l'écart de température au flux total : $\Phi = (T_{int}-T_{ext})/R_{th}$.

**Analogie électro-thermique.** $\gamma \leftrightarrow \lambda$, $\vec{j}_{\mathrm{él}} \leftrightarrow \vec{j}$, $V \leftrightarrow T$, $I \leftrightarrow \Phi$ ; en 1D, $R = L/(\gamma S) \leftrightarrow R_{th} = L/(\lambda S)$.

**Deuxième partie — I.6 à I.9 : modélisation électrique et fonction de transfert**

### Q16 (I.6.a)
> [!INDICATION]
> Relire le schéma de la figure 5 : source de courant au nœud u1, C1 vers la masse, R1 vers u2, puis R2 et C2 en parallèle vers la masse. Faire le tableau de correspondance avec les grandeurs thermiques (pièce = C1, mur = C2 partagé par R1 et R2, radiateur = source de courant).

> [!INDICATION]
> La masse électrique joue le rôle de la température extérieure Text (référence).

#### Solution
Correspondances : $i = I \leftrightarrow P$ ; $u_1(t) \leftrightarrow T(t)-T_{ext}$ ; $u_2(t) \leftrightarrow T_{moy}(t)-T_{ext}$ ; $C_1 \leftrightarrow C = 1{,}25\times10^{5}\ \mathrm{J/K}$ ; $C_2 \leftrightarrow C_{mur} = 2{,}15\times10^{7}\ \mathrm{J/K}$ ; $R_1+R_2 \leftrightarrow R_{mur} = 1{,}54\times10^{-3}\ \mathrm{K/W}$.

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

La loi des nœuds en $u_1$ reproduit le bilan thermique de la pièce, celle en $u_2$ le bilan du mur.

### Q17 (I.6.b)
> [!INDICATION]
> En continu, que vaut l'impédance d'un condensateur ? Le courant passe alors dans R1 + R2. Comment partager Rmur entre R1 et R2 ?

#### Solution
En régime permanent continu, les condensateurs sont ouverts ; $u_2(\infty) = R_2 I$. On prend $R_1 = R_2 = R_{mur}/2$ :

$$\boxed{u_2(\infty) = \frac{R_{mur}}{2}\,P}$$

### Q18 (I.7.a)
> [!INDICATION]
> Impédance d'un condensateur en sinusoïdal forcé : $1/(jC\omega)$. Association parallèle : $Z = \frac{Z_A Z_B}{Z_A+Z_B}$.

#### Solution
$$\boxed{Z_2 = \frac{R_2}{1+jR_2C_2\omega}}$$

### Q19 (I.7.b)
> [!INDICATION]
> $Z_1 = R_1 + Z_2$ ; mettre au même dénominateur.

#### Solution
$$\boxed{Z_1 = \frac{(R_1+R_2)+jR_1R_2C_2\omega}{1+jR_2C_2\omega}}$$

### Q20 (I.7.c)
> [!INDICATION]
> Loi des nœuds en u1 : i = courant dans C1 + courant dans la branche Z1. En complexe, la dérivée temporelle apporte un facteur jω.

#### Solution
$$i = C_1\frac{du_1}{dt} + \frac{u_1}{Z_1}$$

$$\boxed{I_0 = jC_1\omega\,U_1 + \frac{U_1}{Z_1}}$$

### Q21 (I.7.d)
> [!INDICATION]
> Isoler $U_1 = \frac{Z_1 I_0}{1+jC_1\omega Z_1}$, remplacer $Z_1$ par l'expression de Q19, puis factoriser le numérateur par $(R_1+R_2)$ et développer le dénominateur.

> [!INDICATION]
> Attention au terme $jC_1\omega \times jR_1R_2C_2\omega = -R_1R_2C_1C_2\omega^2$ (réel négatif).

#### Solution
$$U_1(j\omega) = \frac{(R_1+R_2)+jR_1R_2C_2\omega}{1+jR_2C_2\omega + jC_1\omega[(R_1+R_2)+jR_1R_2C_2\omega]}\ I_0$$

$$\boxed{U_1(j\omega) = \frac{1+j\frac{R_1}{R_1+R_2}R_2C_2\omega}{1+j((R_1+R_2)C_1+R_2C_2)\omega - R_1R_2C_1C_2\omega^2}(R_1+R_2)I_0}$$

> [!PIEGE]
> Le double produit $j\omega\times j\omega$ donne un terme réel en $-\omega^2$ au dénominateur : c'est lui qui assure la décroissance en haute fréquence.

### Q22 (I.8.a)
> [!INDICATION]
> Passer à la limite $\omega \to 0$ puis $\omega \to \infty$ dans (1) ; comparer avec le comportement attendu des condensateurs (ouverts en continu, fils en HF).

#### Solution
- $\omega \to 0$ : $$\boxed{U_{10} = (R_1+R_2)I_0}$$
- $\omega \to \infty$ : $U_1 \sim -j\frac{R_1 I_0}{C_1\omega} \to 0$.

Cohérent : en HF les condensateurs court-circuitent, $u_1 \to 0$.

### Q23 (I.8.b)
> [!INDICATION]
> $C_2 \to 0$ : le condensateur C2 est un circuit ouvert, Z2 → R2. $C_2 \to \infty$ : C2 est un fil, Z2 → 0.

#### Solution
- $C_2 \to 0$ : $$U_1 \to \frac{(R_1+R_2)I_0}{1+j(R_1+R_2)C_1\omega}$$
- $C_2 \to \infty$ : $$U_1 \to \frac{R_1 I_0}{1+jR_1C_1\omega}$$

Deux passe-bas du premier ordre, cohérents avec la réduction du circuit.

### Q24 (I.8.c)
> [!INDICATION]
> $H = U_1/U_{10}$ ; d'après Q22, gain 1 en BF et 0 en HF : quel type de filtre ?

#### Solution
$$H(j\omega) = \frac{U_1(j\omega)}{U_{10}}$$

C'est un **filtre passe-bas**.

### Q25 (I.8.d)
> [!INDICATION]
> Poser R1 = R2 = R/2, C1 = C, C2 = αC dans l'expression de H (Q21 divisée par U10) ; calculer R1R2/(R1+R2) et R1R2C1C2.

#### Solution
$$\boxed{H(j\omega) = \frac{1+j\frac{\alpha RC\omega}{4}}{1+j\left(1+\frac{\alpha}{2}\right)RC\omega - \frac{\alpha(RC\omega)^2}{4}}}$$

### Q26 (I.9.a)
> [!INDICATION]
> Asymptote BF : $H \to 1$ (0 dB). Asymptote HF : ne garder que les termes dominants en ω au numérateur et au dénominateur ; la pente résultante est celle d'un passe-bas du 1er ordre. Leur intersection se trouve en égalant les deux modules asymptotiques.

#### Solution
- BF : $H \to 1$ → asymptote à $0\ \mathrm{dB}$.
- HF : $H \sim -j/(RC\omega)$ → pente $-20\ \mathrm{dB/déc}$.
- Intersection : $\frac{1}{RC\omega} = 1$, soit le point $(\omega = 1/(RC),\ 0\ \mathrm{dB})$.

### Q27 (I.9.b)
> [!INDICATION]
> Pour α = 200 (grand), factoriser le dénominateur de H (Q25) en cherchant ses deux pôles (résoudre le trinôme en x = RCω) ; le numérateur donne le zéro. On obtient ω1 < ω2 < ω3.

> [!INDICATION]
> Sur le diagramme de Bode réel (figure 10, image non lisible ici), les zones rectilignes correspondent aux asymptotes entre pulsations caractéristiques successives : 0 dB, −20 dB/déc, 0 dB (le zéro compense le pôle lent), −20 dB/déc.

#### Solution
Pôles : $x \approx j\,0{,}0099$ et $x \approx j\,2{,}0$ ; zéro : $x = 4/\alpha = 0{,}02$. D'où, avec $RC \approx 192\ \mathrm{s}$ :

$$\omega_1 \approx \frac{2}{(\alpha+2)RC} \approx 5{,}2\times10^{-5}\ \mathrm{rad/s}$$

$$\omega_2 = \frac{4}{\alpha RC} \approx 1{,}0\times10^{-4}\ \mathrm{rad/s}$$

$$\omega_3 \approx \frac{2}{RC} \approx 1{,}0\times10^{-2}\ \mathrm{rad/s}$$

Zones rectilignes : $0\ \mathrm{dB}$ ($\omega<\omega_1$), $-20\ \mathrm{dB/déc}$ ($\omega_1<\omega<\omega_2$), $0\ \mathrm{dB/déc}$ ($\omega_2<\omega<\omega_3$), $-20\ \mathrm{dB/déc}$ ($\omega>\omega_3$).

**Limite** : figure 10 du document réponse illisible (image) ; valeurs déduites de $H(j\omega)$.

### Q28 (I.9.c)
> [!INDICATION]
> Mettre H sous la forme d'un zéro sur deux pôles.

#### Solution
$$\boxed{H(j\omega) \simeq \frac{1+j\omega/\omega_2}{(1+j\omega/\omega_1)(1+j\omega/\omega_3)}}$$

### Q29 (I.9.d)
> [!INDICATION]
> Pulsation de coupure : $|H(j\omega_c)| = 1/\sqrt{2}$. Ici elle est fixée par le pôle lent ω1 (le zéro ω2 ≈ 2ω1 ne fait que la décaler légèrement, facteur ~1,4). Durée du transitoire : τ ~ 1/ωc.

#### Solution
$$\omega_c \approx 1{,}4\,\omega_1 \approx 7\times10^{-5}\ \mathrm{rad/s}$$

(ordre de grandeur : $\omega_c \sim 5\times10^{-5}\ \mathrm{rad/s}$).

$$\boxed{\tau \approx \frac{1}{\omega_c} \approx 1{,}4\times10^{4}\ \mathrm{s} \approx 4\ \mathrm{h}}$$

#### Compléments de cours — circuit à deux cellules, fonction de transfert, diagramme de Bode

**Impédances en régime sinusoïdal forcé.** En notation complexe (grandeurs efficaces ou amplitudes, $e^{j\omega t}$) : résistance $Z_R = R$, condensateur $Z_C = 1/(jC\omega)$. Associations série/parallèle identiques à celles des résistances. Loi des nœuds en complexes : la dérivée temporelle d'une sinusoïde multiplie son amplitude complexe par $j\omega$.

**Fonction de transfert.** Pour un système linéaire en régime sinusoïdal forcé, $H(j\omega) = S(j\omega)/E(j\omega)$. Le circuit de la figure 5 donne, avec la référence de phase sur le courant $I_0$ :

$$U_1(j\omega) = \frac{1+j\frac{R_1}{R_1+R_2}R_2C_2\omega}{1+j((R_1+R_2)C_1+R_2C_2)\omega - R_1R_2C_1C_2\omega^2}(R_1+R_2)I_0$$

Le filtre est passe-bas : gain 1 en basse fréquence ($U_{10} = (R_1+R_2)I_0$), nul en haute fréquence (les condensateurs court-circuitent). Pour $R_1 = R_2 = R/2$, $C_1 = C$, $C_2 = \alpha C$ avec $\alpha$ grand, le dénominateur se factorise approximativement en deux pôles et le numérateur apporte un zéro, d'où la forme $H \simeq (1+j\omega/\omega_2)/[(1+j\omega/\omega_1)(1+j\omega/\omega_3)]$ avec $\omega_1 \approx 2/((\alpha+2)RC)$, $\omega_2 = 4/(\alpha RC)$, $\omega_3 \approx 2/(RC)$.

**Diagramme de Bode.** Gain en dB : $G_{dB} = 20\log_{10}|H|$. Chaque pôle apporte une asymptote de pente $-20\ \mathrm{dB/déc}$ à partir de sa pulsation, chaque zéro $+20\ \mathrm{dB/déc}$. La pulsation de coupure ($|H| = 1/\sqrt2$, soit $-3\ \mathrm{dB}$) fixe l'ordre de grandeur de la durée du régime transitoire : $\tau \sim 1/\omega_c$.

**Troisième partie — I.10 à I.11 : isolation**

### Q30 (I.10.a)
> [!INDICATION]
> L'isolant est une couche de conductivité λi et d'épaisseur e, traversée sur la surface Sp : appliquer la formule de la résistance thermique 1D. Comparer à Rmur.

#### Solution
$$R_i = \frac{e}{\lambda_i S_p}$$

$$\boxed{R_i = \frac{0{,}05}{0{,}05\times65} = 1{,}54\times10^{-2}\ \mathrm{K\cdot W^{-1}} = 10\,R_{mur}}$$

On pose $R_i = \beta R_{mur}$ avec $\beta = 10$.

### Q31 (I.10.b)
> [!INDICATION]
> L'isolant s'ajoute en série du côté où il est posé : côté pièce (en série avec R1) pour l'isolation intérieure, côté extérieur (en série avec R2) pour l'isolation extérieure.

#### Solution
```text
Isolation intérieure :          Isolation extérieure :

   i(t) ●──[R1+Ri]──● u2         i(t) ●──[R1]──● u2
        │           │                    │        │
       C1          C2∥R2               C1       C2∥[R2+Ri]
        │           │                    │        │
       ─┴───────────┴─                 ─┴────────┴─
```

### Q32 (I.10.c)
> [!INDICATION]
> En régime permanent, résistances en série : P = ΔT / (somme des Rth). Utiliser Ri = βRmur.

#### Solution
$$P_{min} = \frac{T_{int}-T_{ext}}{(1+\beta)R_{mur}}$$

$$\boxed{P_{min} = \frac{10}{11\times1{,}54\times10^{-3}} \approx 0{,}59\ \mathrm{kW}}$$

L'isolation divise la puissance par 11 (6,5 kW → 0,59 kW) : le radiateur de 2 kW suffit.

### Q33 (I.11.a)
> [!INDICATION]
> Choisir explicitement, par exemple l'isolation extérieure : le mur, à forte inertie, reste alors du côté chauffé.

#### Solution
**Choix : isolation par l'extérieur.**

### Q34 (I.11.b)
> [!INDICATION]
> En continu, les condensateurs sont ouverts : U10 = (résistance totale)·I0 et U20 = (résistance entre u2 et la masse)·I0. Traiter les deux cas.

#### Solution
Dans les deux cas $R_1+R_i+R_2 = (1+\beta)R$ :

$$\boxed{U_{10} = (1+\beta)R\,I_0}$$

- isolation intérieure : $\boxed{U_{20} = \frac{R}{2}I_0}$
- isolation extérieure (choix) : $\boxed{U_{20} = (\beta+\tfrac12)R\,I_0}$

### Q35 (I.11.c)
> [!INDICATION]
> Réinjecter R1 = R/2, R2 = (β+1/2)R, C1 = C, C2 = αC dans la formule (1) ; calculer R1+R2, R1R2/(R1+R2) et R1R2C1C2. Diviser par U10 pour obtenir H.

#### Solution
$$\boxed{H(j\omega) = \frac{1+j\frac{\alpha(\beta+1/2)}{2(1+\beta)}RC\omega}{1+j[(1+\beta)+\alpha(\beta+\frac12)]RC\omega - \frac{\alpha(\beta+1/2)}{2}(RC\omega)^2}}$$

(Isolation intérieure : le terme en $\alpha$ du dénominateur devient $\alpha/2$.)

### Q36 (I.11.d)
> [!INDICATION]
> Pour α = 200, β = 10, trouver les pôles et le zéro de H (Q35) : le pôle lent donne la coupure. La courbe de la figure 11 retenue est celle de plus basse coupure (réponse la plus lente) pour l'isolation extérieure.

> [!INDICATION]
> τi = 1/ωc ; comparer à τ sans isolation (~4 h, Q29) et à la puissance en permanent (divisée par 11).

#### Solution
Pôle lent : $\omega_1 = \dfrac{1}{[(1+\beta)+\alpha(\beta+1/2)]RC} = \dfrac{1}{2111\times192} \approx 2{,}5\times10^{-6}\ \mathrm{rad/s}$ (zéro à $5{,}4\times10^{-5}\ \mathrm{rad/s}$, pôle rapide à $\approx 2/RC$).

$$\omega_c \approx \omega_1 \approx 2{,}5\times10^{-6}\ \mathrm{rad/s}$$

$$\boxed{\tau_i = \frac{1}{\omega_c} \approx 4\times10^{5}\ \mathrm{s} \approx 4{,}7\ \mathrm{jours}}$$

**Commentaire** : avec isolation, le transitoire est beaucoup plus long qu без isolation (τ ≈ 4 h) — l'inertie du mur isolé retarde la réponse (isolation intérieure : τi ≈ 10 RC ≈ 30 min) ; en permanent, la puissance est divisée par 11. L'isolation extérieure garde le mur du côté chauffé : son inertie amortit les variations de température (confort).

**Limite** : la figure 11 est une image non lisible ; l'identification de la courbe se fait par le calcul ci-dessus.

#### Compléments de cours — isolation et échanges de surface

**Résistance thermique d'une paroi.** En régime permanent, les résistances thermiques se combinent comme des résistances électriques : en série pour des couches superposées (mur + isolant + convection), en parallèle pour des parois distinctes (murs, sol, fenêtre). La puissance perdue vaut $P = \Delta T/R_{th,totale}$.

**Choix du placement de l'isolant.** L'isolation extérieure ($R_i$ côté $T_{ext}$) et l'isolation intérieure ($R_i$ côté pièce) donnent la **même résistance totale en permanent** ($R_{mur}+R_i$), donc la même puissance de chauffe en régime établi ; elles diffèrent en régime transitoire, via la position de la capacité $C_2$ (le mur) par rapport à $R_i$ : isolation extérieure → constante de temps très longue ($\tau_i \approx [ (1+\beta)+\alpha(\beta+1/2)]RC \approx 2100\,RC \approx 4{,}7$ jours pour $\alpha=200$, $\beta=10$), l'inertie du mur amortissant les variations ; isolation intérieure → $\tau_i \approx 10\,RC \approx 30$ min. L'isolation extérieure est préférable pour le confort (inertie du côté chauffé).

**Loi de Newton.** À une paroi de surface $S$ à la température $T_s$ baignée par un fluide à $T_f$, le flux convectif sortant vaut $\Phi = kS(T_s-T_f)$ avec $k$ en $\mathrm{W\cdot m^{-2}\cdot K^{-1}}$ ; cela équivaut à une résistance de surface $R_e = 1/(kS)$ en série avec la paroi.

**Quatrième partie — I.12 : échanges à la surface (loi de Newton)**

### Q37 (I.12.a)
> [!INDICATION]
> Loi de Newton : flux convectif surfacique proportionnel à l'écart paroi/fluide. Unité de k ?

#### Solution
$$\boxed{j_{conv} = k\,(T_s - T_f)}$$

$[k] = \mathrm{W\cdot m^{-2}\cdot K^{-1}}$.

### Q38 (I.12.b)
> [!INDICATION]
> En x = L, le flux sortant total est le flux surfacique de Newton fois la surface S.

#### Solution
$$\boxed{\Phi = k\,S\,[T(L)-T_{ext}]}$$

### Q39 (I.12.c)
> [!INDICATION]
> Écrire Φ = ΔT/Re pour identifier Re ; calculer et comparer à Rmur et Ri.

#### Solution
$$\boxed{R_e = \frac{1}{kS} = \frac{1}{650} = 1{,}54\times10^{-3}\ \mathrm{K\cdot W^{-1}}}$$

$R_e = R_{mur}$ (car $k = \lambda/L = 10$ SI ici) et $R_e = R_i/10$.

### Q40 (I.12.d)
> [!INDICATION]
> Re s'ajoute en série à Rmur : nouvelle puissance = ΔT/(Rmur+Re). Quelle conséquence sur l'installation ?

#### Solution
La convection extérieure double presque la résistance de la paroi : elle n'est pas négligeable et doit être prise en compte.

$$P = \frac{T_{int}-T_{ext}}{R_{mur}+R_e}$$

$$\boxed{P = \frac{10}{2\times1{,}54\times10^{-3}} = 3{,}25\ \mathrm{kW}}$$

(avec isolation : $P \approx 0{,}54\ \mathrm{kW}$). Sans isolation, 3,25 kW > 2 kW : radiateur insuffisant.

### Q41 (I.12.e)
> [!INDICATION]
> Toute déperdition supplémentaire se modélise par une résistance thermique en parallèle entre u1 et la masse : une pour le sol (température du sol constante), une pour la fenêtre (coefficient surfacique U).

#### Solution
```text
        i(t) (= P)
          │
    ┌─────┴─────┐
   C1    Rmur+Re   Rsol   Rfen
    │      │        │      │
    └──────┴────────┴──────┴──  masse (= Text)
          u1(t)
```

- sol : $R_{sol}$ en parallèle (fuite vers le sol à $T_{sol}$ constante) ;
- fenêtre : $R_{fen} = 1/(U S_{fen})$ en parallèle.

### Q42 (I.12.f)
> [!INDICATION]
> La figure 1 est une thermographie infrarouge : quel mode de transfert de chaleur la caméra capte-t-elle, et que le modèle a-t-il négligé ?

#### Solution
Le **rayonnement infrarouge** (échanges radiatifs entre parois et environnement, loi de Stefan-Boltzmann) a été négligé dans tout le problème — c'est précisément ce que mesure la caméra thermique.

> [!METHODE]
> Bilan thermique complet d'un bâtiment : conduction dans les parois + convection aux surfaces + rayonnement + déperditions diverses (sol, fenêtres, ventilation) ; chaque terme = une résistance thermique, en série ou en parallèle selon la géométrie.

## Problème II — Chimie : l'eau de Javel

Ce problème enchaîne des questions de structure (Q43–Q45), de thermodynamique des gaz (Q46–Q50), de cristallographie (Q51–Q53), de thermochimie électrochimique via les diagrammes E–pH (Q54–Q59), et de cinétique expérimentale suivie par spectrophotométrie (Q60–Q71). **Rappels de cours** : nombre d'oxydation (H : +I, O : −II) ; représentation de Lewis (règle de l'octet, charges formelles) ; $\Delta_r G^\circ = -RT\ln K^\circ$ et $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$ ; à l'équilibre $Q = K^\circ$ ; loi de Van't Hoff ; maille CFC, $Z = 4$, $\rho = ZM/(N_A a^3)$ ; loi de Nernst et frontières de prédominance à $E = E^\circ + \frac{0{,}06}{n}\log Q$ ; $\log K^\circ = nE^\circ_{cell}/0{,}06$ ; Beer-Lambert $A = \varepsilon\ell c$ ; loi de vitesse $v = k[A]^\alpha[B]^\beta$ et méthode de l'ordre dégénéré.

**Première partie — II.1 à II.3 : généralités**

### Q43 (II.1.a)
> [!INDICATION]
> Écrire les configurations en couches K, L, M… à partir du numéro atomique ; les ions ont gagné/perdu des électrons.

#### Solution
- O ($Z=8$) : $1s^2\,2s^2\,2p^4$
- Cl ($Z=17$) : $1s^2\,2s^2\,2p^6\,3s^2\,3p^5$
- O$^{2-}$ : $1s^2\,2s^2\,2p^6$
- Cl$^-$ : $1s^2\,2s^2\,2p^6\,3s^2\,3p^6$

### Q44 (II.1.b)
> [!INDICATION]
> Compter les électrons de valence de chaque espèce, répartir en liaisons et doublets non liants en respectant l'octet (Cl peut être hypervalent), placer la charge formelle.

#### Solution
```text
ClO⁻   : [ Cl — O ]⁻   3 doublets non liants sur Cl, 3 sur O (charge − sur O)
ClO₂⁻  :   O=Cl—O⁻    Cl central : 2 doublets ; O= : 2 doublets ; O⁻ : 3 doublets
ClO₃⁻  :  O=Cl(=O)—O⁻  Cl central : 1 doublet ; O= : 2 doublets chacun ; O⁻ : 3 doublets
HClO   :  H—O—Cl      O central : 2 doublets ; Cl : 3 doublets
Cl₂    :  Cl—Cl       3 doublets non liants sur chaque Cl
```

### Q45 (II.1.c)
> [!INDICATION]
> n.o.(Cl) = −(somme des n.o. des autres atomes) dans l'ion neutre globalement ; H = +I, O = −II.

#### Solution

| Espèce | Cl⁻ | Cl₂ | HClO | ClO⁻ | ClO₂⁻ | ClO₃⁻ |
|---|---|---|---|---|---|---|
| n.o. du chlore | −I | 0 | +I | +I | +III | +V |

#### Compléments de cours — structure électronique, Lewis, nombres d'oxydation

**Configuration électronique.** On remplit les sous-couches par énergie croissante (règle de Klechkowski) : O ($Z=8$) : $1s^2 2s^2 2p^4$ ; Cl ($Z=17$) : $1s^2 2s^2 2p^6 3s^2 3p^5$. Les ions O$^{2-}$ et Cl$^-$ ont la structure des gaz nobles voisins (Ne et Ar).

**Représentation de Lewis.** On dépose les électrons de valence en doublets (liants ou non liants) en respectant l'octet autour de chaque atome (le chlore, 3ème période, peut être hypervalent). La charge formelle d'un atome vaut $V - (N_{\text{libres}} + N_{\text{liaisons}})$ ; la somme des charges formelles égale la charge de l'espèce. Pour les oxoanions du chlore, Cl est central (sauf HClO où O est central) : ClO⁻ (liaison simple, charge − sur O), ClO₂⁻ (une double, une simple, charge − sur l'O simple), ClO₃⁻ (deux doubles, une simple, un doublet non liant sur Cl).

**Nombre d'oxydation.** H : +I, O : −II ; la somme des n.o. égale la charge de l'espèce. Le chlore présente tous les n.o. de −I (Cl⁻) à +VII ; ici : −I, 0, +I, +III, +V. Deux espèces ayant le même n.o. peuvent réagir par dismutation si l'une oxyde l'autre (Cl₂ par exemple).

### Q46 (II.2.a)
> [!INDICATION]
> $\Delta_r S^\circ = \sum \nu S^\circ_{produits} - \sum \nu S^\circ_{réactifs}$ ; $\Delta_r G^\circ = -RT\ln K^\circ$. Le signe de $\Delta_r S^\circ$ est-il prévisible ? Compter les moles de gaz de part et d'autre.

#### Solution
$$\Delta_r S_1^\circ = 266{,}1 + 188{,}7 - 2\times236{,}6$$

$$\boxed{\Delta_r S_1^\circ = -18{,}4\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}$$

$$\Delta_r G_1^\circ = -RT\ln K_1^\circ$$

$$\boxed{\Delta_r G_1^\circ = -8{,}314\times298\times\ln(11{,}1) = -5{,}96\ \mathrm{kJ\cdot mol^{-1}}}$$

Signe de $\Delta_r S^\circ$ prévisible : oui, $\Delta n_{gaz} = 0$ (2 mol → 2 mol), donc $\Delta_r S^\circ$ est faible ; négatif car les molécules formées sont plus grosses (entropie de translation plus faible).

### Q47 (II.2.b)
> [!INDICATION]
> $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$. Puis écrire $\Delta_r H_1^\circ$ en fonction des enthalpies de formation pour isoler $\Delta_f H^\circ(\mathrm{HClO})$.

#### Solution
$$\Delta_r H_1^\circ = -5963 + 298\times(-18{,}4)$$

$$\boxed{\Delta_r H_1^\circ = -11{,}4\ \mathrm{kJ\cdot mol^{-1}}}\ \text{(réaction exothermique)}$$

$$2\Delta_f H^\circ(\mathrm{HClO}) = \Delta_f H^\circ(\mathrm{Cl_2O}) + \Delta_f H^\circ(\mathrm{H_2O}) - \Delta_r H_1^\circ$$

$$\boxed{\Delta_f H^\circ(\mathrm{HClO(g)}) = \frac{-80{,}3-241{,}3+11{,}4}{2} = -155\ \mathrm{kJ\cdot mol^{-1}}}$$

### Q48 (II.2.c)
> [!INDICATION]
> $\Delta_r G = \Delta_r G^\circ + RT\ln Q$ ; à l'état initial, pas de produits donc Q = 0. Signe de $\Delta_r G$ et sens d'évolution ?

#### Solution
$$Q = 0 \ \Rightarrow\ \Delta_r G \to -\infty < 0$$

Le système évolue dans le **sens direct** (formation de Cl₂O et H₂O).

> [!PIEGE]
> Ne pas confondre $\Delta_r G$ (affinité, dépend de Q) et $\Delta_r G^\circ$ (à l'état standard) : c'est $\Delta_r G$ qui fixe le sens d'évolution.

### Q49 (II.2.d)
> [!INDICATION]
> Bilan de matière à l'avancement ξ ; remarquer que Δn_gaz = 0 donc p_tot = p0 constante. Poser x = ξ/n0, écrire K° en fonction de x, résoudre.

#### Solution
$$K_1^\circ = \frac{x^2}{(1-2x)^2} \ \Rightarrow\ \frac{x}{1-2x} = \sqrt{11{,}1} = 3{,}33$$

$$\boxed{x = 0{,}435}$$

Composition à l'équilibre : $x(\mathrm{Cl_2O}) = x(\mathrm{H_2O}) = 0{,}435$, $x(\mathrm{HClO}) = 0{,}130$ ;

$$\boxed{p(\mathrm{Cl_2O}) = p(\mathrm{H_2O}) = 0{,}026\ \mathrm{bar}}$$

$$\boxed{p(\mathrm{HClO}) = 0{,}0078\ \mathrm{bar}}$$

### Q50 (II.2.e)
> [!INDICATION]
> Loi de modération de Van't Hoff : une variation de pression déplace l'équilibre seulement si Δn_gaz ≠ 0. Ici ?

#### Solution
$\Delta n_{gaz} = 0$ : **aucun effet** d'une augmentation de pression sur l'équilibre (les fractions molaires sont inchangées).

#### Compléments de cours — thermodynamique d'une réaction gazeuse

**Grandeurs standard de réaction.** $\Delta_r S^\circ = \sum \nu_i S^\circ_i$ et $\Delta_r H^\circ = \sum \nu_i \Delta_f H^\circ_i$ (loi de Hess). Le signe de $\Delta_r S^\circ$ se prévoit souvent en comptant les moles de gaz ($\Delta n_{gaz}$) : $\Delta n_{gaz} > 0$ → $\Delta_r S^\circ > 0$.

**Constante d'équilibre.** $\Delta_r G^\circ = -RT\ln K^\circ$ ; à l'équilibre, le quotient réactionnel $Q$ vaut $K^\circ$. Hors équilibre, l'affinité $\Delta_r G = \Delta_r G^\circ + RT\ln Q = RT\ln(Q/K^\circ)$ fixe le sens d'évolution ($\Delta_r G < 0$ → sens direct).

**Relation de Gibbs-Helmholtz.** $\Delta_r H^\circ = \Delta_r G^\circ + T\Delta_r S^\circ$ (à température constante).

**Bilan de matière à l'équilibre.** Pour $2\,\mathrm{HClO} = \mathrm{Cl_2O} + \mathrm{H_2O}$ avec $\Delta n_{gaz} = 0$, la pression totale est conservée : les pressions partielles s'écrivent $p_i = x_i p_{tot}$, et $K^\circ = \frac{x_{\mathrm{Cl_2O}} x_{\mathrm{H_2O}}}{x_{\mathrm{HClO}}^2}$ (les $p^\circ$ se simplifient quand $\Delta n_{gaz} = 0$).

**Influence de la pression (Van't Hoff).** Une augmentation de pression à $T$ constante déplace l'équilibre vers le sens qui diminue le nombre de moles de gaz ; si $\Delta n_{gaz} = 0$, aucun effet sur les fractions molaires.

### Q51 (II.3.a)
> [!INDICATION]
> CFC de Cl⁻ : Cl⁻ aux nœuds et centres des faces ; les sites octaédriques (centre du cube + milieux des arêtes) sont occupés par Na⁺. Combien de motifs par maille ?

#### Solution
```text
        Cl⁻ aux nœuds du cube et aux centres des 6 faces (CFC)
        Na⁺ au centre du cube et au milieu des 12 arêtes
        → 4 motifs NaCl par maille
```

### Q52 (II.3.b)
> [!INDICATION]
> Coordinence = nombre de plus proches voisins de signe opposé. Dans NaCl, chaque ion voit combien d'ions de l'autre espèce ?

#### Solution
$$\boxed{\text{coordinence 6 pour Na}^+ \text{ et Cl}^- \ \text{(octaédrique)}}$$

### Q53 (II.3.c)
> [!INDICATION]
> ρ = (masse de la maille)/(volume) avec 4 NaCl par maille : a³ = 4M/(ρ NA). Comparer a/2 à r(Na⁺)+r(Cl⁻).

#### Solution
$$a^3 = \frac{4\times58{,}5\times10^{-3}}{6{,}02\times10^{23}\times2160} = 1{,}80\times10^{-28}\ \mathrm{m^3}$$

$$\boxed{a = 5{,}64\times10^{-10}\ \mathrm{m} = 564\ \mathrm{pm}}$$

$2(r_{\mathrm{Na}^+}+r_{\mathrm{Cl}^-}) = 572\ \mathrm{pm} \approx a$ : la distance Na–Cl = a/2 = 282 pm ≈ 286 pm = r(Na⁺)+r(Cl⁻) — **ions au contact le long de l'arête**.

#### Compléments de cours — cristallographie des solides ioniques

**Maille CFC.** Un réseau cubique à faces centrées comporte 4 motifs par maille : $Z = 8\times\frac18 + 6\times\frac12 = 4$. Dans NaCl, les Cl⁻ forment le CFC et les Na⁺ occupent tous les sites octaédriques (centre + milieux des arêtes), soit 4 Na⁺ par maille.

**Coordinence.** Nombre de plus proches voisins de signe opposé : 6 (octaédrique) pour les deux ions.

**Paramètre de maille.** $\rho = \dfrac{ZM}{N_A a^3}$, d'où $a = \sqrt[3]{ZM/(\rho N_A)}$. La contact ionique dans NaCl a lieu cation–anion le long de l'arête : $a/2 = r_{+} + r_{-}$.

**Deuxième partie — II.4 à II.6 : diagrammes E–pH et fabrication de l'eau de Javel**

### Q54 (II.4.a)
> [!INDICATION]
> À partir des E° du tableau 2, situer chaque frontière (Cl₂/HClO, HClO/Cl⁻, ClO⁻/Cl⁻, HClO/ClO⁻ à pH 7,5) à concentration 1 mol/L, puis localiser A, B, C, D. (La figure 6 est une image : les coordonnées exactes sont illisibles, l'affectation se fait par les E°.)

#### Solution

| Domaine | Espèce |
|---|---|
| A | Cl⁻ |
| B | Cl₂ |
| C | HClO |
| D | ClO⁻ |

### Q55 (II.4.b)
> [!INDICATION]
> L'eau de Javel contient ClO⁻ + Cl⁻ en milieu basique : le dichlore subit une dismutation en milieu basique. Équilibrer Cl₂ + OH⁻ → ClO⁻ + Cl⁻ + H₂O pour 1 mol de Cl₂.

#### Solution
$$\boxed{\mathrm{Cl_2 + 2\,OH^- \rightarrow ClO^- + Cl^- + H_2O}}$$

(réaction 2)

### Q56 (II.4.c)
> [!INDICATION]
> x % de chlore actif = masse de Cl₂ libérable pour 100 g de solution, et acidification : 1 mol ClO⁻ → 1 mol Cl₂ (M = 71,0 g/mol). La concentration vaut n(ClO⁻)/V avec V = 100/ρ mL.

#### Solution
$$c = \frac{10\,x\,\rho}{71{,}0}$$

- 2,6 %, ρ1 = 1,03 : $$\boxed{c = 0{,}38\ \mathrm{mol\cdot L^{-1}}}$$
- 9,6 %, ρ2 = 1,15 : $$\boxed{c = 1{,}55\ \mathrm{mol\cdot L^{-1}}}$$

### Q57 (II.4.d)
> [!INDICATION]
> La réaction (2) est exothermique : que dit Van't Hoff sur l'effet de la température ? Et le document 1 sur la décomposition de ClO⁻ ?

#### Solution
Refroidir évacue la chaleur : l'équilibre est déplacé dans le sens direct (formation de ClO⁻, Van't Hoff) et la décomposition thermique de ClO⁻ (réactions (3) et (4), accélérée par la température) est limitée.

### Q58 (II.4.e)
> [!INDICATION]
> Deux décompositions de ClO⁻ : dismutation en chlorate (ClO₃⁻ + Cl⁻) et dégagement de O₂ (avec Cl⁻). Équilibrer avec les plus petits entiers.

#### Solution
$$\boxed{3\,\mathrm{ClO^- \rightarrow ClO_3^- + 2\,Cl^-}}$$

(réaction 3)

$$\boxed{2\,\mathrm{ClO^- \rightarrow O_2 + 2\,Cl^-}}$$

(réaction 4)

### Q59 (II.4.f)
> [!INDICATION]
> Écrire chaque réaction comme combinaison de deux demi-équations électrochimiques (tableau 2 et 3) ; E°cell = E°cathode − E°anode, compter n électrons échangés, puis log K° = nE°cell/0,06.

> [!INDICATION]
> (3) : couples ClO₃⁻/ClO⁻ (1,32 V) et ClO⁻/Cl⁻ (1,73 V), n = 4. (4) : couples O₂/H₂O (1,23 V) et ClO⁻/Cl⁻ (1,73 V), n = 4.

#### Solution
(3) : $E^\circ_{cell} = 1{,}73-1{,}32 = 0{,}41$ V :

$$\log K_3^\circ = \frac{4\times0{,}41}{0{,}06} = 27{,}3 \ \Rightarrow\ \boxed{K_3^\circ \approx 2\times10^{27}}$$

(4) : $E^\circ_{cell} = 1{,}73-1{,}23 = 0{,}50$ V :

$$\log K_4^\circ = \frac{4\times0{,}50}{0{,}06} = 33{,}3 \ \Rightarrow\ \boxed{K_4^\circ \approx 2\times10^{33}}$$

$K_4^\circ \gg K_3^\circ$ : la décomposition en O₂ est thermodynamiquement bien plus favorisée, mais cinétiquement lente sans catalyseur (doc 1 : la dismutation (3) assure ~95 % de la perte en ClO⁻). À pH basique (couple O₂/OH⁻ à 0,40 V), $K_4^\circ \approx 10^{88}$ : conclusion inchangée.

> [!METHODE]
> Pour la constante d'une réaction redox : écrire les deux demi-équations, $E^\circ_{cell} = E^\circ_{cathode} - E^\circ_{anode}$, compter n, puis $\log K^\circ = nE^\circ_{cell}/0{,}06$ à 298 K.

#### Compléments de cours — diagrammes E–pH et constantes d'équilibre redox

**Diagramme E–pH.** Pour un couple Ox/Red, la loi de Nernst donne la frontière de prédominance (à concentrations égales) : $E = E^\circ + \frac{0{,}06}{n}\log\frac{[\mathrm{Ox}]}{[\mathrm{Red}]}$ (à 298 K), soit une droite de pente $-0{,}06\,pK/…$ en fonction du pH quand H⁺ intervient. Les domaines de prédominance des espèces du chlore (à $1\ \mathrm{mol\cdot L^{-1}}$) sont délimités par les E° du tableau 2 : Cl⁻ en bas, Cl₂ puis HClO puis ClO⁻ quand E augmente (HClO/ClO⁻ à pH > pKa = 7,5).

**Fabrication de l'eau de Javel.** Dismutation de Cl₂ en milieu basique : $\mathrm{Cl_2 + 2OH^- = ClO^- + Cl^- + H_2O}$, exothermique ($\Delta_r H^\circ = -103\ \mathrm{kJ/mol}$) : on refroidit pour déplacer l'équilibre (Van't Hoff) et limiter la décomposition de ClO⁻.

**Chlore actif.** Masse de Cl₂ libérée par acidification du mélange équimolaire ClO⁻/Cl⁻ ($\mathrm{ClO^- + Cl^- + 2H^+ = Cl_2 + H_2O}$) pour 100 g de solution : 1 mol de ClO⁻ ↔ 1 mol de Cl₂ (71,0 g).

**Constante d'équilibre d'une réaction redox.** En combinant les demi-équations, $E^\circ_{cell} = E^\circ_{cathode} - E^\circ_{anode}$ et $\log K^\circ = \dfrac{nE^\circ_{cell}}{0{,}06}$ à 298 K, $n$ = nombre d'électrons échangés. Pour (3) : $n=4$, $E^\circ_{cell} = 1{,}73-1{,}32 = 0{,}41$ V. Pour (4) : $n=4$, $E^\circ_{cell} = 1{,}73-1{,}23 = 0{,}50$ V.

**Troisième partie — II.5 à II.8 : suivi spectrophotométrique et cinétique**

### Q60 (II.5.a)
> [!INDICATION]
> Définition de l'absorbance à partir des intensités incidente et transmise.

#### Solution
$$\boxed{A = \log_{10}\frac{I_{0,\lambda}}{I_{T,\lambda}}}$$

### Q61 (II.5.b)
> [!INDICATION]
> On travaille au maximum d'absorption du spectre (figure 8 : pic entre 600 et 700 nm, λmax ≈ 630 nm pour le bleu brillant) : sensibilité maximale. Quelle couleur absorbe une solution bleue ?

#### Solution
$\lambda_{max} \approx 630\ \mathrm{nm}$ (pic du spectre, entre 600 et 700 nm ; figure 8 image, valeur usuelle du bleu brillant FCF). La solution bleue absorbe le **rouge-orangé**, couleur complémentaire du bleu.

### Q62 (II.5.c)
> [!INDICATION]
> Dilution : c0 V_mère = c V_final avec V = 25,0 mL. Quelle verrerie pour chaque volume ?

#### Solution
$$V_{m\grave ere} = \frac{cV}{c_0} = \frac{1{,}89\times10^{-6}\times25{,}0}{4{,}72\times10^{-6}} = 10{,}0\ \mathrm{mL}$$

Protocole : pipette jaugée de 10,0 mL de solution mère → fiole jaugée de 25,0 mL ; compléter d'eau distillée au trait de jauge ; homogénéiser.

### Q63 (II.5.d)
> [!INDICATION]
> Beer-Lambert : A = εℓc, unités de chaque terme. Vérification : calculer A/c pour chaque ligne du tableau 4.

#### Solution
$A = \varepsilon\,\ell\,c$ avec $\varepsilon$ en $\mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$, $\ell$ en cm, $c$ en $\mathrm{mol\cdot L^{-1}}$.

$A/c$ vaut $1{,}238\times10^{5}$, $1{,}226\times10^{5}$, $1{,}206\times10^{5}$, $1{,}233\times10^{5}$ : constant → **loi vérifiée**, $\varepsilon \approx 1{,}2\times10^{5}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$.

### Q64 (II.5.e)
> [!INDICATION]
> Le blanc élimine les absorptions parasites : lesquelles ?

#### Solution
Cuve remplie de solvant (eau) placée dans le spectrophotomètre pour régler $A = 0$ : on élimine l'absorption du solvant, de la cuve et de l'appareil.

### Q65 (II.5.f)
> [!INDICATION]
> Quelles espèces absorbent à λmax ? Que devient A au cours du temps ? La mesure est-elle destructive ?

#### Solution
Seul le bleu brillant (coloré) absorbe à $\lambda_{max}$ (produits incolores) ; par Beer-Lambert $A \propto [\mathrm{E133}]$ : mesure rapide, non destructive, en continu — suivi direct de la cinétique.

### Q66 (II.6.a)
> [!INDICATION]
> Calculer les concentrations initiales après mélange (dilution : V = 26,0 mL) et leur rapport. Que devient [ClO⁻] si elle est en grand excès ?

#### Solution
$$[\mathrm{E133}]_0 = \frac{4{,}54\times10^{-6}\times25{,}0}{26{,}0} = 4{,}37\times10^{-6}\ \mathrm{mol\cdot L^{-1}}$$

$$[\mathrm{ClO^-}]_0 = \frac{1{,}33\times10^{-2}\times1{,}00}{26{,}0} = 5{,}12\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$$

Rapport $\approx 117$ : ClO⁻ en grand excès, concentration quasi constante → **ordre dégénéré** (pseudo-ordre) : on détermine $\alpha$.

### Q67 (II.6.b)
> [!INDICATION]
> Dans v = k[E133]^α[ClO⁻]^β, remplacer [ClO⁻] par sa valeur initiale constante et regrouper dans kapp.

#### Solution
$$v = k_{app}[\mathrm{E133}]^\alpha$$

$$\boxed{k_{app} = k[\mathrm{ClO^-}]_0^\beta}$$

### Q68 (II.7.a)
> [!INDICATION]
> Si α = 1, intégrer v = −d[E133]/dt = kapp[E133] ; utiliser Beer-Lambert pour passer de [E133] à A.

#### Solution
$$[\mathrm{E133}](t) = [\mathrm{E133}]_0\,e^{-k_{app}t}$$

$$A = \varepsilon\ell[\mathrm{E133}]$$

$$\boxed{\ln\frac{A}{A_0} = -k_{app}\,t}$$

### Q69 (II.7.b)
> [!INDICATION]
> Tracer ln(A/A0) en fonction de t (tableau 5) : si α = 1, c'est une droite de pente −kapp. Faire la régression linéaire.

#### Solution
Les points sont alignés (r ≈ 0,9999), pente = −0,283 min⁻¹ :

$$\boxed{k_{app} \approx 0{,}28\ \mathrm{min^{-1}} = 4{,}7\times10^{-3}\ \mathrm{s^{-1}}}$$

> [!METHODE]
> Pour tester un ordre α = 1 : vérifier la linéarité de ln A = f(t) (ou ln(A/A0) = f(t)) ; la pente donne −kapp.

### Q70 (II.8.a)
> [!INDICATION]
> Deuxième expérience avec c3 = c2/2 : [ClO⁻]₀' est encore en grand excès, et kapp'/kapp = (c3/c2)^β = 2^(−β). La comparaison des deux kapp donne β.

#### Solution
$[\mathrm{ClO^-}]_0' = 6{,}65\times10^{-3}/26{,}0 = 2{,}56\times10^{-4}\ \mathrm{mol\cdot L^{-1}}$ (rapport ≈ 59, toujours grand excès). Avec $c_2/c_3 = 2$ :

$$\frac{k_{app}}{k_{app}'} = \left(\frac{c_2}{c_3}\right)^\beta = 2^\beta$$

Les deux constantes apparentes suffisent à déterminer $\beta$.

### Q71 (II.8.b)
> [!INDICATION]
> Régression de ln A = f(t) sur le tableau 6 (la pente donne −kapp' sans besoin de A0) ; puis β = ln(kapp/kapp')/ln 2 et k = kapp/[ClO⁻]₀.

#### Solution
Pente = −0,138 min⁻¹, donc $k_{app}' \approx 0{,}138\ \mathrm{min^{-1}}$.

$$\beta = \frac{\ln(0{,}283/0{,}138)}{\ln 2} = \frac{\ln 2{,}04}{\ln 2} \approx 1$$

$$\beta = 1$$

$$k = \frac{k_{app}}{[\mathrm{ClO^-}]_0} = \frac{0{,}283}{5{,}12\times10^{-4}} \approx 5{,}5\times10^{2}\ \mathrm{L\cdot mol^{-1}\cdot min^{-1}}$$

$$\boxed{k \approx 9{,}2\ \mathrm{L\cdot mol^{-1}\cdot s^{-1}}}$$

Ordre global $\alpha+\beta = 2$ : $v = k[\mathrm{E133}][\mathrm{ClO^-}]$.

#### Compléments de cours — spectrophotométrie et cinétique chimique

**Absorbance et Beer-Lambert.** $A = \log_{10}(I_0/I_T) = \varepsilon\,\ell\,c$ : l'absorbance est proportionnelle à la concentration tant que la loi est vérifiée (à contrôler expérimentalement, tableau 4 : $A/c$ constant). On travaille à $\lambda_{max}$ (sensibilité maximale), après avoir fait le blanc (solvant) pour éliminer les absorptions parasites. La couleur perçue est la couleur complémentaire de la radiation absorbée.

**Loi de vitesse et ordres partiels.** $v = k[A]^\alpha[B]^\beta$. Si B est en grand excès (rapport $\gtrsim 100$), $[B] \approx [B]_0$ : ordre dégénéré, $v = k_{app}[A]^\alpha$ avec $k_{app} = k[B]_0^\beta$. Pour $\alpha = 1$ : $\ln[A] = \ln[A]_0 - k_{app}t$ (droite). En spectrophotométrie, $A \propto [A]$, donc $\ln A = \ln A_0 - k_{app}t$ : la pente de la droite expérimentale donne directement $-k_{app}$.

**Détermination de β.** Deux expériences avec des $[B]_0$ différentes (rapport 2 ici) : $\dfrac{k_{app,1}}{k_{app,2}} = \left(\dfrac{[B]_{0,1}}{[B]_{0,2}}\right)^\beta$, d'où $\beta = \dfrac{\ln(k_{app,1}/k_{app,2})}{\ln 2}$. Puis $k = k_{app}/[B]_0^\beta$.

**Application numérique.** Expérience 1 : $k_{app} \approx 0{,}283\ \mathrm{min^{-1}}$ ; expérience 2 : $k_{app}' \approx 0{,}138\ \mathrm{min^{-1}}$ ; $\beta = \ln(2{,}04)/\ln 2 \approx 1$ ; $k = 0{,}283/(5{,}12\times10^{-4}) \approx 5{,}5\times10^{2}\ \mathrm{L\cdot mol^{-1}\cdot min^{-1}} \approx 9{,}2\ \mathrm{L\cdot mol^{-1}\cdot s^{-1}}$. Ordre global 2.

## Bilan

**Méthodes à retenir**

- **Thermique du bâtiment (I)** : bilan $dU/dt = \sum P$ et analogie électrique exacte (Q2, Q4) ; loi de Fourier, équation de la chaleur, profil linéaire en stationnaire, flux uniforme, $R_{th} = L/(\lambda S)$, $\Phi = \Delta T/R_{th}$ (Q7–Q15) ; modèle à deux cellules → fonction de transfert (1), filtre passe-bas, diagramme de Bode pôle–zéro–pôle, $\tau \sim 1/\omega_c$ (Q16–Q29) ; isolation : $R_i = \beta R_{mur}$ en série du côté choisi, puissance divisée par $1+\beta$, transitoire allongé (Q30–Q36) ; convection : $R_e = 1/(kS)$ (Q37–Q42).
- **Chimie (II)** : n.o. et Lewis des espèces du chlore (Q43–Q45) ; $\Delta_r G^\circ = -RT\ln K^\circ$, $Q = K^\circ$ à l'équilibre, $\Delta n_{gaz} = 0$ → pression sans effet (Q46–Q50) ; maille CFC, $\rho = 4M/(N_Aa^3)$ (Q51–Q53) ; E–pH, $\log K^\circ = nE^\circ_{cell}/0{,}06$ (Q54–Q59) ; Beer-Lambert et blanc (Q60–Q65) ; ordre dégénéré : $k_{app} = k[\mathrm{ClO^-}]_0^\beta$, $\ln(A/A_0) = -k_{app}t$, régression linéaire (Q66–Q71).

**Pré-requis à revoir** : premier principe en thermique, conduction 1D et équation de la chaleur, analogies électro-thermiques, impédances et diagramme de Bode, thermochimie ($\Delta_r G^\circ$, $K^\circ$, Van't Hoff), cristallographie CFC, diagrammes E–pH et loi de Nernst, Beer-Lambert, lois de vitesse et órdenes partiels.

**Questions classiques transposables à d'autres sujets** : Q2–Q4 (bilan thermique et analogie RC), Q10–Q13 (conduction stationnaire), Q15 (résistance thermique), Q21–Q25 (fonction de transfert d'un circuit à deux cellules), Q26–Q29 (Bode, pulsations caractéristiques), Q30–Q32 (isolation), Q46–Q50 (thermo d'un équilibre gazeux), Q53 (paramètre de maille CFC), Q56 (chlore actif), Q59 (constante d'équilibre redox), Q63 (Beer-Lambert), Q66–Q71 (cinétique d'ordre dégénéré suivie par spectrophotométrie).

**Limites** : les questions appuyées sur les figures 6, 7, 8, 10, 11 et le document réponse (images non OCRisées) — Q27, Q36, Q54, Q61 — ont été traitées par la méthode et les valeurs déduites des données chiffrées du texte ; aucune valeur tirée d'une figure illisible n'a été inventée (voir la revue).

**Grandeurs numériques de référence** : $C = 1{,}25\times10^{5}\ \mathrm{J/K}$ ; $t_f = 625\ \mathrm{s}$ ; $S_p = 65\ \mathrm{m^2}$ ; $C_{mur} = 2{,}15\times10^{7}\ \mathrm{J/K}$ ; $D = 6{,}8\times10^{-7}\ \mathrm{m^2/s}$ ; $P = 6{,}5\ \mathrm{kW}$ ; $R_{mur} = 1{,}54\times10^{-3}\ \mathrm{K/W}$ ; $U_{10} = (R_1+R_2)I_0$ ; $\omega_1 \approx 5\times10^{-5}\ \mathrm{rad/s}$, $\tau \approx 4\ \mathrm{h}$ ; $R_i = 1{,}54\times10^{-2}\ \mathrm{K/W}$, $P_{min} \approx 0{,}59\ \mathrm{kW}$ ; $\tau_i \approx 4\times10^{5}\ \mathrm{s}$ (isolation extérieure) ; $R_e = 1{,}54\times10^{-3}\ \mathrm{K/W}$, $P = 3{,}25\ \mathrm{kW}$ ; $\Delta_r S_1^\circ = -18{,}4\ \mathrm{J/K/mol}$, $\Delta_r G_1^\circ = -5{,}96\ \mathrm{kJ/mol}$, $\Delta_r H_1^\circ = -11{,}4\ \mathrm{kJ/mol}$, $\Delta_f H^\circ(\mathrm{HClO}) = -155\ \mathrm{kJ/mol}$ ; $x = 0{,}435$, $p(\mathrm{Cl_2O}) = p(\mathrm{H_2O}) = 0{,}026\ \mathrm{bar}$ ; $a(\mathrm{NaCl}) = 564\ \mathrm{pm}$ ; $c = 0{,}38$ et $1{,}55\ \mathrm{mol/L}$ ; $K_3^\circ \approx 2\times10^{27}$, $K_4^\circ \approx 2\times10^{33}$ ; $\varepsilon \approx 1{,}2\times10^{5}\ \mathrm{L\cdot mol^{-1}\cdot cm^{-1}}$ ; $[\mathrm{ClO^-}]_0/[\mathrm{E133}]_0 \approx 117$ ; $k_{app} \approx 0{,}28\ \mathrm{min^{-1}}$, $k_{app}' \approx 0{,}14\ \mathrm{min^{-1}}$, $\beta = 1$, $k \approx 9\ \mathrm{L\cdot mol^{-1}\cdot s^{-1}}$.
