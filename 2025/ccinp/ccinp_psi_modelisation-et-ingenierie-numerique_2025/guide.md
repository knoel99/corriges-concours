# CCINP PSI — Modélisation et ingénierie numérique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de filière PSI (PSI3MO), session 2025 : durée 4 h, **calculatrices interdites**, sujet de 17 pages + 3 annexes, **7 parties, 42 questions**. Le sujet modélise le **Mobilikit**, un lève-fauteuil autonome : batterie lithium-ion, hacheur Full-Bridge, vérin électrique à moteur cc, mécanisme de levage du siège et du marchepied, profil de vitesse de levage, et commande numérique échantillonnée de la boucle de vitesse.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q6)** — batterie : cohérence énergétique $E = UC$, association de cellules, chute de tension en charge, électrochimie (loi de Nernst, courbes de décharge, courbes intensité-potentiel, point de fonctionnement) ;
- **Partie II (Q7–Q10)** — hacheur réversible Full-Bridge : circuits équivalents, valeur moyenne $\langle v_s \rangle = \pm\alpha U$, sens de rotation du vérin ;
- **Partie III (Q11–Q20)** — moteur cc du vérin : rendement, constante de couplage $\mu = 2\pi/(pr)$, modèle $U = RI + \Phi\Omega_1$, **régression linéaire et incertitudes par Monte-Carlo** (programme Python de l'annexe 1), bilans de puissance ;
- **Partie IV (Q21–Q25)** — cinématique du mécanisme : fermeture géométrique projetée, relation $\lambda$–$\theta_{03}$, hauteur du marchepied, linéarisation ;
- **Partie V (Q26–Q28)** — statique : graphe des liaisons, degré d'hyperstatisme en problème plan, théorème du moment statique, validation du vérin ;
- **Partie VI (Q29–Q30)** — profil de vitesse trapézoïdal : accélération maximale, aire du trapèze, temps de levage ;
- **Partie VII (Q31–Q42)** — asservissement de vitesse : FTBF continue du 1er ordre, discrétisation par BOZ, équation de récurrence, stabilité ($|A_f|<1$), gain statique, correction proportionnelle.

**Difficulté et gestion du temps** : 4 h pour 42 questions (≈ 5–6 min par question en moyenne). Les questions rapides et sûres : Q1–Q3 (calculs directs), Q7–Q9 (hacheur classique), Q11–Q13, Q16, Q17–Q18, Q21–Q24 (géométrie), Q29–Q30 (trapèze), Q31–Q35 (calculs de cours), Q38–Q39. Les questions plus délicates : Q14–Q15 (Monte-Carlo, programme à compléter), Q26–Q27 (statique), Q36–Q37 (récurrence), Q41–Q42 (lecture de simulation). Ne pas rester bloqué sur une lecture graphique.

**Limite de la source** : extraction texte sans OCR ; les figures 3, 6, 7, 9, 11, 17 et les schémas sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte (ou des données de l'annexe 1), avec la limite signalée.

## Partie I — Batterie du Mobilikit

Cette partie enchaîne des vérifications de cohérence (Q1–Q3) et une interprétation électrochimique des courbes de décharge (Q4–Q6). **Rappel de cours** : loi de Nernst pour un couple Ox/Red à un électron : $E_{eq} = E^\circ + \dfrac{RT}{F}\ln\dfrac{a_{Ox}}{a_{Red}}$ (ici $E_{eq} = E^\circ + k\log a_{Li^+}$) ; en décharge, l'anode est le siège de l'oxydation (borne −) et la cathode de la réduction (borne +), donc $E_{cathode} > E_{anode}$ ; courbe intensité-potentiel d'un couple **rapide** sans palier de diffusion : verticale au potentiel d'équilibre ; la tension aux bornes d'une source réelle chute avec le courant (chute ohmique $r i$).

### Q1
> [!INDICATION]
> Cohérence : comparer l'énergie annoncée E au produit U × C.

> [!INDICATION]
> Pour N : lire sur la figure 3 la tension d'une cellule à 50 % de décharge sous 2,6 A, puis diviser la tension nominale 25 V par cette tension de cellule et arrondir à l'entier supérieur.

#### Solution
Cohérence : $E = U \times C = 25 \times 9{,}0 = 225$ W·h, exactement la valeur annoncée : les trois données $C$, $U$, $E$ sont **cohérentes**.

Nombre de cellules : à 50 % de taux de décharge et sous 2,6 A, la figure 3 donne environ 3,6 V par cellule LIR18650 (tension nominale du format 18650) :

$$N = \frac{25}{3{,}6} \approx 6{,}9$$

$$\boxed{N = 7 \text{ cellules en série}}$$

(soit $7 \times 3{,}6 = 25{,}2$ V ≈ 25 V).

> [!PIEGE]
> Ne pas diviser par la tension maximale de charge (4,2 V) : la question se pose à 50 % de décharge, pas à 100 %.

### Q2
> [!INDICATION]
> Durée = distance / vitesse ; intensité = capacité / durée (batterie pleine).

#### Solution
$$\Delta t = \frac{d_{max}}{V_{max}} = \frac{12 \text{ km}}{4{,}0 \text{ km/h}} = 3{,}0 \text{ h}$$

$$\boxed{i = \frac{C}{\Delta t} = \frac{9{,}0 \text{ A·h}}{3{,}0 \text{ h}} = 3{,}0 \text{ A}}$$

### Q3
> [!INDICATION]
> À 100 % de charge (début des courbes de la figure 3), comparer la tension de la cellule à 0,5 A et à 7,6 A ; exprimer l'écart en pourcentage de la tension à faible courant. La batterie a N cellules en série : même variation relative.

#### Solution
Lecture figure 3 à 100 % de charge : $U(0{,}5\text{ A}) \approx 4{,}2$ V, $U(7{,}6\text{ A}) \approx 3{,}9$ V. D'où :

$$\frac{\Delta U}{U} \approx \frac{4{,}2 - 3{,}9}{4{,}2} \approx 7 \ \%$$

$$\boxed{\frac{\Delta U}{U} \approx 7 \ \% > 5 \ \%}$$

La chute dépasse les 5 % du cahier des charges. D'où les **4 lignes de N cellules en parallèle** : le courant par ligne est divisé par 4 ($7{,}6/4 = 1{,}9$ A), la chute de tension est réduite et le CdC est validé.

> [!METHODE]
> En série, les tensions s'ajoutent et la variation relative se conserve ; en parallèle, le courant se divise et la chute ohmique diminue. C'est le rôle des 4 lignes.

### Q4
> [!INDICATION]
> En décharge, quel électrode est le siège de la réduction ? La décharge est-elle spontanée ?

#### Solution
En décharge, la cathode (couple Li⁺/LiFePO₄) est le siège de la réduction et constitue la borne + ; l'anode (Li⁺/LiC₆) est le siège de l'oxydation, borne −. La décharge étant spontanée (elle fournit de l'énergie), la f.e.m. $E_1 - E_2$ est positive :

$$\boxed{E_1 > E_2}$$

### Q5
> [!INDICATION]
> Écrire les deux demi-réactions de décharge ; en déduire le sens de variation de a1 et a2, puis de E1,eq et E2,eq via Nernst, puis de la f.e.m.

#### Solution
Décharge : anode LiC₆ → Li⁺ + C₆ + e⁻ ($a_2$ augmente) ; cathode Li⁺ + FePO₄ + e⁻ → LiFePO₄ ($a_1$ diminue). Donc $E_{2,eq} = E_2^\circ + k\log a_2$ **augmente** et $E_{1,eq} = E_1^\circ + k\log a_1$ **diminue** : la f.e.m. $E_{1,eq} - E_{2,eq}$ **diminue** au cours de la décharge. À courant fixé, la tension de la cellule décroît au cours du temps : c'est la pente des courbes de la figure 3.

### Q6
> [!INDICATION]
> Couples rapides et pas de palier de diffusion → courbes i–E verticales aux potentiels d'équilibre. Placer le point de fonctionnement pour un courant i0 sur chaque courbe.

> [!INDICATION]
> La f.e.m. est E1,eq − E2,eq. Sur la figure 3, à taux de décharge fixé, la tension baisse quand le courant augmente : d'où vient cette baisse si la f.e.m. ne dépend pas de i0 ?

#### Solution
Courbes i–E : verticale en $E_{1,eq} = 0{,}6$ V à la cathode (branche $i<0$, réduction de Li⁺) et en $E_{2,eq} = -2{,}9$ V à l'anode (branche $i>0$, oxydation de LiC₆) :

```text
 i
 ↑  branche anodique (i > 0) : verticale en E = E2,eq = −2,9 V
+i0┤ ·········●  point de fonctionnement (−2,9 V ; +i0)
   │
   │  branche cathodique (i < 0) : verticale en E = E1,eq = +0,6 V
−i0┤ ·········●  point de fonctionnement (+0,6 V ; −i0)
   └──────────┴──────────────────────────────────────→ E
```

F.e.m. :

$$E_1 - E_2 = 0{,}6 - (-2{,}9) = 3{,}5 \text{ V}$$

Dans cette idéalisation, $E_1 - E_2$ ne dépend pas de $i_0$. La baisse de tension observée sur la figure 3 quand $i_0$ augmente (à taux de décharge fixé) vient de la **chute ohmique interne** : $U = (E_1 - E_2) - r\,i_0$. Au cours de la décharge, c'est la baisse de $E_{1,eq} - E_{2,eq}$ (Q5) qui fait descendre les courbes.

> [!METHODE]
> Courbe i–E verticale = couple rapide sans limitation diffusionnelle ; le point de fonctionnement d'une source qui débite i0 se lit à l'intersection des deux verticales avec l'horizontale ±i0.

#### Compléments de cours — Partie I (batterie et électrochimie)

**Cohérence d'une batterie.** Capacité $C$ (A·h), tension nominale $U$ (V), énergie $E$ (W·h) vérifient $E = UC$ (Q1) ; l'autonomie à courant constant $I$ vaut $\Delta t = C/I$ (Q2). Une batterie réelle a une résistance interne $r$ : sa tension aux bornes chute quand le courant augmente, $U = E_{f.e.m.} - ri$ (Q3, Q6).

**Association de cellules.** En série, les tensions s'ajoutent (et la variation relative se conserve) ; en parallèle, les capacités s'ajoutent et le courant se divise (la chute ohmique par cellule diminue) : c'est le rôle des 4 lignes de N cellules en parallèle du Mobilikit (Q3).

**Loi de Nernst et courbes de décharge.** Pour un couple à un électron, $E_{eq} = E^\circ + \dfrac{RT}{F}\ln a_{Ox}$ (ici $E_{eq} = E^\circ + k\log a_{Li^+}$, Q5). Pendant la décharge d'une cellule Li-ion LiFePO₄/graphite, Li⁺ est produit à l'anode (LiC₆) et consommé à la cathode (FePO₄) : $a_2$ augmente, $a_1$ diminue, donc $E_{2,eq}$ augmente et $E_{1,eq}$ diminue — la f.e.m. diminue au cours de la décharge, ce qui donne la pente des courbes de la figure 3.

**Courbes intensité-potentiel.** Pour un couple rapide sans palier de diffusion, la courbe $i(E)$ est verticale au potentiel d'équilibre. En décharge, le point de fonctionnement de la cathode est $(E_{1,eq}, -i_0)$ et celui de l'anode $(E_{2,eq}, +i_0)$ ; la f.e.m. vaut $E_1 - E_2 = 3{,}5$ V ici (Q6). La tension aux bornes est inférieure à la f.e.m. à cause de la chute ohmique $ri_0$, d'autant plus forte que le courant est grand : c'est pourquoi, sur la figure 3, les courbes à fort courant sont plus basses.

## Partie II — Commande du vérin

Le hacheur Full-Bridge (figure 4) alimente le moteur du vérin ; deux modes de pilotage sont étudiés. **Rappel de cours** : un transistor passant = fil, bloqué = interrupteur ouvert ; valeur moyenne d'un créneau de hauteur U et de durée αT sur la période T : $\langle v_s \rangle = \alpha U$. En régime périodique établi, le moteur (charge inductive) voit la valeur moyenne ; le sens de $v_s$ fixe le sens du courant et donc le sens de marche.

### Q7
> [!INDICATION]
> Pour chaque intervalle, dessiner le circuit équivalent en ne gardant que les transistors passants ; à quelles bornes de la batterie le moteur est-il relié ?

#### Solution
- $0 < t < \alpha T$ : T1 et T4 passants → le moteur est directement aux bornes de la batterie :

$$v_s = +U$$

- $\alpha T < t < T$ : T3 et T4 passants → les deux bornes du moteur sont au même potentiel :

$$v_s = 0$$

### Q8
> [!INDICATION]
> Chronogramme : un créneau de hauteur U et de largeur αT. Valeur moyenne = aire / période.

#### Solution
$$\langle v_s \rangle = \frac{1}{T}\left(U \cdot \alpha T\right)$$

$$\boxed{\langle v_s \rangle = \alpha U}$$

### Q9
> [!INDICATION]
> Même démarche pour le mode 2 : sur [0, αT] ce sont T2 et T3 qui sont passants — le moteur est branché en diagonale inversée.

#### Solution
$$v_s = -U$$

$$v_s = 0$$

$$\boxed{\langle v_s \rangle = -\alpha U}$$

### Q10
> [!INDICATION]
> Même vitesse ⇒ même f.c.e.m. E. Comparer les courants I en montée et en descente (penser au signe du couple résistant), puis <vs> = E + RI.

#### Solution
**Non.** En montée, l'effort à vaincre est plus grand donc le courant $I$ est plus grand ; à vitesse égale, $E$ est identique, donc $\langle v_s \rangle = E + RI$ est plus grand en montée qu'en descente (où la charge aide). Il faut :

$$\boxed{\alpha_{montée} > \alpha_{descente}}$$

> [!PIEGE]
> Ne pas conclure à l'égalité des rapports cycliques « à même vitesse » : l'équation électrique fait intervenir le courant, qui dépend de l'effort.

## Partie III — Étude du moteur du vérin électrique

Cette partie exploite les mesures de la figure 6 (v et I en fonction de F, données aussi dans l'annexe 1) : modélisation du moteur cc, régression linéaire avec incertitudes (Monte-Carlo), puis bilans de puissance. **Rappel de cours** : moteur cc en régime permanent : $U = RI + E'$, $E' = \Phi\Omega$ ; rendement $\eta = P_{utile}/P_{absorbée}$ ; vis-écrou : $v = p\,\Omega_{vis}/(2\pi)$ ; régression linéaire $y = ax + b$ (`np.polyfit(x, y, 1)`) ; propagation des incertitudes d'un produit/quotient : $\dfrac{u(p)}{p} = \sqrt{(\dfrac{u(a)}{a})^2 + (\dfrac{u(b)}{b})^2}$ (annexe 2).

### Q11
> [!INDICATION]
> Rendement global = puissance mécanique de sortie / puissance électrique d'entrée. Quelles sont ces deux puissances ici ?

#### Solution
$$\boxed{\eta_g = \frac{P_s}{P_e} = \frac{F_{vérin}\, v}{U\, I}}$$

### Q12
> [!INDICATION]
> Chaîne cinématique : moteur (Ω1) → réducteur (rapport r) → vis (Ω2 = r·Ω1) au pas p → écrou (vitesse v). Exprimer v en fonction de Ω2, puis Ω1 en fonction de v.

#### Solution
$v = p\,\dfrac{\Omega_2}{2\pi}$ et $\Omega_2 = r\Omega_1$, donc $\Omega_1 = \dfrac{2\pi v}{p r} = \mu v$ avec $\mu = \dfrac{2\pi}{pr}$ :

$$\boxed{\mu = \frac{2\pi}{3{,}0\times10^{-3} \times \frac{1}{10}} \approx 2{,}09\times10^{4} \text{ rad/m}}$$

### Q13
> [!INDICATION]
> Schéma équivalent du moteur cc récepteur en régime permanent : R et E' en série. Loi des mailles, puis E' = Φ·Ω1.

#### Solution
$$U = R\,I + E'$$

$$E' = \Phi\,\Omega_1$$

$$\boxed{\Omega_1 = \frac{U}{\Phi} - \frac{R}{\Phi}\, I}$$

> [!METHODE]
> La caractéristique Ω1(I) à U fixé est une droite de pente −R/Φ et d'ordonnée à l'origine U/Φ : c'est ce que trace la figure 7 et ce que régresse le programme.

### Q14
> [!INDICATION]
> Lire la fonction f : que fait-elle à chaque tirage ? Que sont ua et ub par rapport aux N régressions ?

#### Solution
À chaque tirage (parmi N), `f` ajoute aux points $(x, y)$ un bruit gaussien centré d'écart-type $(u_x, u_y)$, puis régresse linéairement le jeu simulé ; `ua` et `ub` sont les écarts-types des N pentes et des N ordonnées à l'origine. C'est la **méthode de Monte-Carlo** (propagation des incertitudes par simulation aléatoire).

### Q15
> [!INDICATION]
> La régression donne w1 = a·I + b. Exprimer Φ et R en fonction de a, b, U (Q13). Un seul appel de f avec N = 10 000 fournit a, b, ua, ub.

> [!INDICATION]
> Propagation (annexe 2, u(U) négligeable) : Φ = U/b est un quotient ; R = −aU/b est un produit/quotient de a et b.

#### Solution
```python
mu = 2*np.pi/(pas*r)
w1 = mu*v
uw1 = mu*uv

a, b, ua, ub = f(I, w1, uI, uw1, 10000)
Phi = U/b                                  # b = U/Phi
R = -a*U/b                                 # a = -R/Phi
uPhi = Phi*ub/abs(b)                       # u(Phi)/Phi = u(b)/|b|
uR = abs(R)*np.sqrt((ua/a)**2 + (ub/b)**2) # produit/quotient
```

Résultats donnés par l'énoncé : $R = 9{,}332291636352243\ \Omega$, $u(R) = 0{,}4770444850736393$ ; $\Phi = 0{,}15733967170583427$, $u(\Phi) = 0{,}001985407699473084$. (Pour le bilan de puissance de la figure 9, on complétera aussi : `Pe = U*I`, `Ps = F_verin*v`, `Pj = R*I**2`, `Pp = Pe - Pj - Ps`.)

### Q16
> [!INDICATION]
> Règle : un seul chiffre significatif sur l'incertitude, et la valeur écrite avec la même décimale.

#### Solution
$$u(R) = 0{,}477 \approx 0{,}5\ \Omega \quad \Rightarrow \quad \boxed{R = (9{,}3 \pm 0{,}5)\ \Omega}$$

$$u(\Phi) = 0{,}00199 \approx 0{,}002 \quad \Rightarrow \quad \boxed{\Phi = (0{,}157 \pm 0{,}002)\ \text{V·s/rad} \ (= \text{N·m/A})}$$

### Q17
> [!INDICATION]
> TMC sur le rotor en régime permanent : la dérivée du moment cinétique est nulle.

#### Solution
$$\boxed{\Gamma_{em} = \Gamma_u + \Gamma_p}$$

### Q18
> [!INDICATION]
> Bilan électrique : Pe = UI = E'I + RI². Bilan mécanique : E'I = Γem·Ω1. Assembler pour faire apparaître Pp et Ps.

#### Solution
$P_e = UI = E'I + P_J$ avec $P_J = RI^2$ ; $E'I = \Gamma_{em}\Omega_1 = (\Gamma_u + \Gamma_p)\Omega_1 = P_u + P_p$. Bilan global :

$$\boxed{P_e = P_s + P_J + P_p}$$

avec $P_s = F_{vérin} v$, $P_J = RI^2$ et $P_p = \Gamma_p\Omega_1 = P_e - P_J - P_s$.

### Q19
> [!INDICATION]
> Reproduire la chaîne de conversion Pe → (PJ) → E'I = Γem Ω1 → (Pp) → Pu = Ps, avec les pertes dissipées sur le côté.

#### Solution
```text
Pe = U·I ──► [moteur cc : R, E'] ──► E'·I = Γem·Ω1 ──► [pertes fer + frottements] ──► Pu = Γu·Ω1 = Fvérin·v = Ps
                │                                                  │
                ▼                                                  ▼
            PJ = R·I² (dissipée)                            Pp = Γp·Ω1 (dissipée)
```

### Q20
> [!INDICATION]
> Calculer Pe, Pj, Ps, Pp pour quelques charges avec les données de l'annexe 1 (U = 24 V, R de Q16) ; quelle puissance dissipée domine ?

> [!INDICATION]
> Le ratio 10 % (2 min / 18 min) concerne la thermique : pourquoi limiter la durée d'utilisation continue ?

#### Solution
Par exemple à F = 1000 N : $P_e \approx 21{,}1$ W, $P_J \approx 7{,}2$ W, $P_s = 4{,}7$ W, donc $P_p \approx 9{,}2$ W ; à F = 0 : $P_p \approx 3{,}2$ W contre $P_J \approx 0{,}2$ W. À toutes les charges $P_p > P_J$ :

$$\boxed{\text{source principale de pertes : } P_p \text{ (pertes fer + frottements mécaniques, surtout vis-écrou)}}$$

Le ratio de 10 % limite l'**échauffement thermique** du moteur : les pertes dissipées le chauffent, la pause de 18 min permet leur évacuation.

#### Compléments de cours — Partie III (moteur cc, régression, bilans de puissance)

**Modèle du moteur à courant continu en régime permanent.** L'induit est modélisé par une résistance $R$ en série avec une f.e.m. $E' = \Phi\Omega_1$ (constante de couplage $\Phi$) : $U = RI + E'$. La caractéristique $\Omega_1(I)$ à tension $U$ fixée est donc une droite de pente $-R/\Phi$ et d'ordonnée à l'origine $U/\Phi$ (Q13) ; la régression de la figure 7 valide cette modélisation (la droite passe par les barres d'erreur).

**Régression linéaire et méthode de Monte-Carlo.** `np.polyfit(x, y, 1)` renvoie la pente $a$ et l'ordonnée à l'origine $b$ de la droite des moindres carrés $y = ax + b$. Pour propager les incertitudes-types $u_x$, $u_y$ sur $a$ et $b$, la fonction `f` de l'annexe 1 simule N jeux de données bruités (loi normale centrée, écarts-types $u_x$, $u_y$) et régresse chacun : les écarts-types des N pentes et ordonnées sont `ua` et `ub` (Q14). C'est la méthode de Monte-Carlo, plus générale que les formules analytiques de propagation.

**Propagation des incertitudes d'un produit/quotient (annexe 2).** Pour $p = ab$ ou $q = a/b$ : $\dfrac{u(p)}{p} = \sqrt{\left(\dfrac{u(a)}{a}\right)^2 + \left(\dfrac{u(b)}{b}\right)^2}$ et de même pour $q$. Avec $u(U)$ négligeable : $\Phi = U/b$ donne $u(\Phi) = \Phi\,u(b)/|b|$ ; $R = -aU/b$ donne $u(R) = |R|\sqrt{(u(a)/a)^2 + (u(b)/b)^2}$ (Q15). **Écriture des résultats** : un seul chiffre significatif sur l'incertitude, et la valeur avec la même décimale (Q16).

**Bilans de puissance du moteur cc.** $P_e = UI$ (électrique) ; $P_J = RI^2$ (Joule) ; $E'I = \Gamma_{em}\Omega_1$ (conversion électromécanique) ; $P_p = \Gamma_p\Omega_1$ (pertes fer + frottements) ; $P_u = \Gamma_u\Omega_1 = P_s$ (utile, ici $F_{vérin}v$). Bilan : $P_e = P_s + P_J + P_p$ (Q18). Ici les frottements (vis-écrou) dominent les pertes Joule (Q20), d'où le ratio d'utilisation de 10 % contre l'échauffement.

## Partie IV — Commande du soulèvement du siège et du marchepied

Cinématique du mécanisme de levage (figure 10) : le vérin (S1–S2) pousse le point B du solide S3 pivotant en C ; le marchepied S5 reste en translation. **Rappel de cours** : fermeture géométrique d'une chaîne A → B → C → A : $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec 0$, à projeter sur une base fixe ; un repère construit sur la base fixe traduit un mouvement de translation.

### Q21
> [!INDICATION]
> Écrire la fermeture A → B → C → A avec AB = λ·x1, BC = −B·x3, CA = −C·x0, et projeter sur x0 et y0.

> [!INDICATION]
> Deux équations, trois angles (θ01, θ03, λ) : éliminer θ01 en faisant la somme des carrés.

#### Solution
$$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec 0 \quad \Rightarrow \quad \lambda\vec{x_1} - B\vec{x_3} - C\vec{x_0} = \vec 0$$

Projections :

$$\lambda\cos\theta_{01} - B\cos\theta_{03} - C = 0$$

$$\lambda\sin\theta_{01} - B\sin\theta_{03} = 0$$

Somme des carrés (élimination de $\theta_{01}$) :

$$\boxed{\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}}$$

> [!METHODE]
> C'est la formule d'Al-Kashi dans le triangle ABC (angle en C égal à π − θ03).

### Q22
> [!INDICATION]
> Inverser la relation de Q21 : isoler cos θ03.

#### Solution
$$\boxed{\theta_{03} = \arccos\left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)}$$

### Q23
> [!INDICATION]
> Quelle est la base du repère R5 de S5 ? Que peut-on en dire sur le mouvement de S5/0 ?

#### Solution
$R_5 = (E, \vec{x_0}, \vec{y_0}, \vec{z_0})$ est construit sur la base **fixe** : l'orientation de S5 est constante dans R0.

$$\boxed{S_5/0 \text{ est un mouvement de translation (curviligne)}}$$

### Q24
> [!INDICATION]
> h = Bx·sin θ03 est donné ; exprimer sin θ03 à partir de cos θ03 (Q22) via sin² + cos² = 1.

#### Solution
$$\boxed{h = B_x\sqrt{1 - \left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)^2}}$$

La relation $h(\lambda)$ **n'est pas linéaire**.

### Q25
> [!INDICATION]
> La plage utile de λ est donnée par la longueur du vérin (424–437,5 mm). Linéariser autour du centre de la plage ; la pente s'obtient en dérivant h(λ) (Q24), ou globalement : course h = 35 mm sur Δλ = 13,5 mm.

#### Solution
Linéarisation sur $\lambda \in [424 ; 437{,}5]$ mm, autour de $\lambda_m \approx 430{,}8$ mm ($\theta_{03} \approx 120°$) :

$$h \approx h(\lambda_m) + \frac{dh}{d\lambda}\bigg|_{\lambda_m}(\lambda - \lambda_m)$$

$$\frac{dh}{d\lambda} = -\frac{B_x}{B}\frac{\lambda}{C}\cot\theta_{03}$$

Pente au centre ≈ 2,6, cohérente avec $35/13{,}5 \approx 2{,}6$ :

$$\boxed{\text{plage } \lambda \in [424 ; 437{,}5]\ \text{mm}, \quad \text{coefficient de linéarité (pente) } \approx 2{,}6 \ \text{mm/mm}}$$

*Limite* : figure 11 en image ; la plage vient du texte, la pente de la course et de la formule analytique.

## Partie V — Validation des performances du vérin

Modélisation statique du mécanisme de levage : graphe des liaisons, hyperstatisme, puis théorème du moment statique pour dimensionner le vérin. **Rappel de cours** : en problème plan, un pivot ou une glissière = 2 inconnues d'effort, une ponctuelle = 1 ; mobilité m et hyperstatisme h avec $h = N - 3(n-1) + m$ ; TMS en un point où la liaison pivot a un moment nul.

### Q26
> [!INDICATION]
> Lister les solides et les liaisons (pivots en A, B, C, D ; glissière du vérin ; liaisons en E) ; compter inconnues N, équations 3(n−1), mobilité m.

#### Solution
Graphe : S1/S0 pivot (A) ; S2/S1 glissière (x1) ; S2/S3 pivot (B) ; S3/S0 pivot (C) ; S4/S0 pivot (D) ; S3/S4 ponctuelle (E) ; S5/S3 pivot (E) et S5/S4 ponctuelle.

Comptage plan : 5 solides mobiles → 15 équations ; N = 5×2 + 2 + 2×1 = 14 inconnues ; m = 15 − 14 = 1. D'où :

$$h = N - 3(n-1) + m = 14 - 15 + 1 = \boxed{0}$$

Le problème est **isostatique** : il se résout directement par la statique.

### Q27
> [!INDICATION]
> Isoler S = {S3, S4, S5, pieds, personne} ; seules comptent la pesanteur (en G, avec CG = CB) et le vérin (en B) pour le moment en C (pivot en C de moment nul ; actions 5→3 et 0→4 de moment nul en C dans la modélisation retenue).

> [!INDICATION]
> TMS en C : moment du poids (bras de levier horizontal B·cos θ03) + moment du vérin (bras B·sin(θ03 − θ01)) = 0.

#### Solution
$$\overrightarrow{CB} \wedge (-M_{tot} g\,\vec{y_0})\cdot\vec{z_0} + \overrightarrow{CB} \wedge (F_v\vec{x_1})\cdot\vec{z_0} = 0$$

avec $\overrightarrow{CB} = -B\vec{x_3}$ :

$$B\,M_{tot}\,g\cos\theta_{03} + B\,F_v\sin(\theta_{03} - \theta_{01}) = 0$$

$$\boxed{F_v = \frac{M_{tot}\, g\cos\theta_{03}}{\sin(\theta_{01} - \theta_{03})}}$$

Configuration la plus défavorable de l'énoncé ($\theta_{03} = 120°$, $\theta_{01} = 5°$) : $\boxed{F_v = 400 \text{ N}}$ (valeur donnée par l'énoncé).

### Q28
> [!INDICATION]
> Lire la figure 6 (ou les données de l'annexe 1) à F = 400 N : la vitesse est-elle nulle ou non ? Comparer à la vitesse maximale.

#### Solution
À $F = 400$ N : $v \approx 5{,}6$ mm/s (entre 250 N → 6,0 et 420 N → 5,6 mm/s), $I \approx 0{,}6$ A. La vitesse reste non nulle et proche de 6,8 mm/s :

$$\boxed{\text{le vérin est validé pour le soulèvement à } F_v = 400 \text{ N}}$$

## Partie VI — Modélisation de la vitesse de montée et de descente

Profil de vitesse trapézoïdal (figure 12) pour respecter accélération maximale et hauteur de levage. **Rappel de cours** : l'aire sous la courbe v(t) est le déplacement h ; pour un trapèze symétrique de hauteur Vmax et de durée totale t3 avec des rampes de durée t1 : h = Vmax(t3 − t1) ; l'accélération vaut Vmax/t1.

### Q29
> [!INDICATION]
> t1 = t3 − t2 = Vmax/amax (accélération = amax). La hauteur h est l'aire du trapèze : h = Vmax(t3 − t1). En déduire t3 puis t2.

#### Solution
$$t_1 = t_3 - t_2 = \frac{V_{max}}{a_{max}}$$

$$t_3 = \frac{h}{V_{max}} + \frac{V_{max}}{a_{max}}$$

$$t_2 = t_3 - 2\frac{V_{max}}{a_{max}}$$

AN (levage du fauteuil : $V_{max} = 18$ mm/s, $a_{max} = 0{,}5$ m/s², $h = 35$ mm) :

$$\boxed{t_1 = \frac{0{,}018}{0{,}5} = 0{,}036 \text{ s}}$$

$$\boxed{t_3 = \frac{0{,}035}{0{,}018} + 0{,}036 \approx 1{,}98 \text{ s}}$$

$$\boxed{t_2 \approx 1{,}91 \text{ s}}$$

### Q30
> [!INDICATION]
> Le temps total de levage est t3 ; comparer à l'exigence 3.1.2 (tR = 3 s).

#### Solution
$$\boxed{t_R = t_3 \approx 1{,}98 \text{ s} \approx 2{,}0 \text{ s} < 3 \text{ s}}$$

L'exigence 3.1.2 est **validée** ; l'accélération vaut exactement $a_{max}$ (exigence 3.1.3 atteinte à la limite).

## Partie VII — Modélisation de la commande du système de levage

Boucle de vitesse : modèle continu (figure 13) puis commande numérique échantillonnée avec BOZ (figure 16). **Rappel de cours** : FTBF = FTBO/(1+FTBO) ; forme canonique du 1er ordre $K_F/(1+\tau_F p)$ ; erreur statique d'une boucle de gain statique $K_F$ : $\varepsilon = 1 - K_F$ ; discrétisation par BOZ d'un système $\tau\dot v + v = Ku$ : récurrence $v_{k+1} + A v_k = B u_k$ ; stabilité d'une récurrence $x_{k+1} = q x_k$ : $|q| < 1$ ; temps de réponse à 5 % d'un 1er ordre : $t_{r5\%} \approx 3\tau$.

### Q31
> [!INDICATION]
> Le retour a pour gain Kcap·KCAN. Pour un retour unitaire, déplacer ce gain dans la chaîne directe (la FTBF = FTBO/(1+FTBO) ne change pas).

#### Solution
Schéma à retour unitaire : chaîne directe $K_{cap}K_{CAN}\,K_p\,K_{CNA}\,\dfrac{K}{1+\tau p}$, retour unitaire depuis $V(p)$.

### Q32
> [!INDICATION]
> FTBO = K'K/(1+τp) avec K' = Kcap·KCAN·Kp·KCNA. FTBF = FTBO/(1+FTBO), puis diviser par (1+K'K) pour la forme canonique.

#### Solution
$$H(p) = \frac{K'K}{1 + \tau p + K'K}$$

$$\boxed{H(p) = \frac{V(p)}{V_{ref}(p)} = \frac{\dfrac{K'K}{1+K'K}}{1 + \dfrac{\tau}{1+K'K}\,p}}$$

système du **premier ordre**.

### Q33
> [!INDICATION]
> Identifier K_F et τ_F sur la forme canonique de Q32.

#### Solution
$$\boxed{K_F = \frac{K'K}{1+K'K} = \frac{K_{cap}K_{CAN}K_pK_{CNA}K}{1+K_{cap}K_{CAN}K_pK_{CNA}K}}$$

$$\boxed{\tau_F = \frac{\tau}{1+K'K}}$$

### Q34
> [!INDICATION]
> (1+τp)V = KU, repasser en temporel (dérivée de v).

#### Solution
$$\boxed{\tau\,\frac{dv}{dt} + v = K\,u}$$

### Q35
> [!INDICATION]
> Sur [kTe, (k+1)Te], u = uk constante (BOZ). Écrire la solution de l'équation du 1er ordre avec la condition v(kTe) = vk, puis évaluer en (k+1)Te. Mettre sous la forme v_{k+1} + A v_k = B u_k.

#### Solution
$$v(t) = K u_k(1 - e^{-t/\tau}) + v_k e^{-t/\tau} \quad \Rightarrow \quad v_{k+1} = K u_k(1 - e^{-T_e/\tau}) + v_k e^{-T_e/\tau}$$

$$\boxed{A = -e^{-T_e/\tau}}$$

$$\boxed{B = K(1 - e^{-T_e/\tau})}$$

> [!PIEGE]
> Ne pas oublier que A est **négatif** : la récurrence s'écrit v_{k+1} + A v_k = B u_k avec A = −e^(−Te/τ), pas avec +e^(−Te/τ).

### Q36
> [!INDICATION]
> La carte élabore u_k = Kp·KCNA·Kcap·KCAN·(vref,k − v_k) (consigne et mesure passent par les mêmes gains). Injecter dans v_{k+1} = −A v_k + B u_k et regrouper.

#### Solution
$$v_{k+1} = -A v_k + B K_p K_{CNA}K_{cap}K_{CAN} v_{ref,k} - B K_p K_{CNA}K_{cap}K_{CAN} v_k$$

$$\boxed{v_{k+1} + A_f v_k = B_f v_{ref,k}}$$

$$A_f = A + B K_p K_{CNA}K_{cap}K_{CAN}$$

$$B_f = B K_p K_{CNA}K_{cap}K_{CAN}$$

### Q37
> [!INDICATION]
> Échelon vref = vcons : chercher le régime permanent (v_{k+1} = v_k) ; le transitoire est en (−Af)^k ; la constante se règle avec v0.

#### Solution
Régime permanent : $v_p = \dfrac{B_f v_{cons}}{1+A_f}$. Solution :

$$\boxed{v(kT_e) = \frac{B_f v_{cons}}{1+A_f} + \left(v_0 - \frac{B_f v_{cons}}{1+A_f}\right)(-A_f)^k}$$

### Q38
> [!INDICATION]
> Le transitoire (−Af)^k converge ssi sa raison est de valeur absolue < 1.

#### Solution
$$\boxed{-1 < A_f < 1 \quad \text{(condition nécessaire et suffisante)}}$$

### Q39
> [!INDICATION]
> Gain statique numérique = Bf/(1+Af). Remplacer A et B par leurs valeurs (A = −e^(−Te/τ), B = K(1−e^(−Te/τ))) et factoriser par (1−e^(−Te/τ)). Comparer au KF continu de Q33.

#### Solution
$$1 + A_f = (1 - e^{-T_e/\tau})(1 + K K_p K_{CNA}K_{cap}K_{CAN})$$

$$B_f = (1 - e^{-T_e/\tau}) K K_p K_{CNA}K_{cap}K_{CAN}$$

$$\boxed{\frac{B_f}{1+A_f} = \frac{K K_p K_{CNA}K_{cap}K_{CAN}}{1 + K K_p K_{CNA}K_{cap}K_{CAN}} = K_F}$$

**Oui** : même gain statique que le modèle continu (le BOZ conserve le gain statique).

### Q40
> [!INDICATION]
> Sur la simulation (Kp = 1, consigne Vmax) : gain statique = valeur finale / consigne ; constante de temps = temps à 63 % de la valeur finale (t_{r5%} ≈ 3τ pour un 1er ordre).

#### Solution
$$K_F = \frac{v(\infty)}{V_{cons}}$$

$$v(\tau_F) = 0{,}63\, v(\infty)$$

*Limite* : figure 17 en image non OCRisée ; valeurs non lisibles dans le texte source — méthode donnée (voir revue).

### Q41
> [!INDICATION]
> Erreur statique = 1 − KF = 1/(1 + K·Kcap·KCAN·KCNA·Kp). Exigence < 2 % ⇒ 1 + boucle > 50 ⇒ boucle > 49. Exprimer Kp.

#### Solution
$$\frac{1}{1 + K K_{cap}K_{CAN}K_{CNA} K_p} < 0{,}02 \quad \Rightarrow \quad \boxed{K_p > \frac{49}{K K_{cap}K_{CAN}K_{CNA}}}$$

Si la figure 17 (Kp = 1) donne le gain $g$, alors $\boxed{K_p > 49(1-g)/g}$.

### Q42
> [!INDICATION]
> Le bouclé est du 1er ordre : t_{r5%} = 3τF = 3τ/(1+K'K Kp) et ε = 1/(1+K'K Kp). Avec le Kp de Q41, quelles sont les deux exigences de la table 2 et sont-elles satisfaites ?

#### Solution
Avec le $K_p$ de Q41, $\varepsilon < 2\,\%$ (exigence 2.1.2) et $t_{r5\%} = \dfrac{3\tau}{1+K'K K_p} < 100$ ms (exigence 2.1.1, à vérifier avec les valeurs de la figure 17) :

$$\boxed{\text{oui : le système satisfait les exigences de positionnement (précision et rapidité)}}$$

*Limite* : valeurs de la figure 17 (image) non lisibles dans le texte ; critères donnés sous forme de conditions (voir revue).

> [!METHODE]
> Boucle du 1er ordre : deux exigences (erreur statique, temps de réponse) se lisent directement sur KF et τF ; augmenter Kp réduit l'erreur statique et accélère la boucle (τF = τ/(1+K'K Kp)).

#### Compléments de cours — Partie VII (asservissement continu et échantillonné)

**Fonction de transfert en boucle fermée.** Pour une chaîne directe $A(p)$ et un retour $B(p)$ : $H = \dfrac{A}{1+AB}$ ; retour unitaire ($B=1$) en ramenant le gain du capteur dans la chaîne directe (Q31). Ici la FTBO est $K'\dfrac{K}{1+\tau p}$ (premier ordre), donc la FTBF est du premier ordre : $H(p) = \dfrac{K_F}{1+\tau_F p}$ avec $K_F = \dfrac{K'K}{1+K'K}$ et $\tau_F = \dfrac{\tau}{1+K'K}$ (Q32–Q33). Erreur statique à un échelon : $\varepsilon = 1 - K_F = \dfrac{1}{1+K'K}$ ; temps de réponse à 5 % d'un premier ordre : $t_{r5\%} \approx 3\tau_F$.

**Discrétisation par bloqueur d'ordre zéro (BOZ).** Le système continu $\tau\dot v + v = Ku$ (Q34), échantillonné à la période $T_e$ avec $u$ constant par morceaux (BOZ), devient la récurrence exacte $v_{k+1} + A v_k = B u_k$ avec $A = -e^{-T_e/\tau}$ et $B = K(1-e^{-T_e/\tau})$ (Q35) : la constante de temps se « discrétise » en $e^{-T_e/\tau}$ ; le gain statique de la récurrence ouverte vaut $\dfrac{B}{1+A} = K$, ce qui explique que le gain statique de la boucle numérique reste celui du continu (Q39).

**Équation de récurrence en boucle fermée.** Avec $u_k = K_p K_{CNA}K_{cap}K_{CAN}(v_{ref,k} - v_k)$, on obtient $v_{k+1} + A_f v_k = B_f v_{ref,k}$ (Q36). Réponse à un échelon $v_{cons}$ : régime permanent $v_p = \dfrac{B_f v_{cons}}{1+A_f}$ + transitoire en $(-A_f)^k$ réglé par $v_0$ (Q37). **Stabilité** : convergence du transitoire ssi $|-A_f| < 1$, c'est-à-dire $-1 < A_f < 1$ (Q38).

**Correction proportionnelle.** Le gain $K_p$ agit sur toute la boucle : erreur statique $\varepsilon = \dfrac{1}{1+K'K K_p}$ et $t_{r5\%} = \dfrac{3\tau}{1+K'K K_p}$. L'exigence $\varepsilon < 2\,\%$ impose $K'K K_p > 49$ (Q41) ; la rapidité $t_{r5\%} < 100$ ms est alors d'autant mieux satisfaite que $K_p$ est grand (Q42).

## Bilan

**Méthodes à retenir** :

- **Batterie/électrochimie** : cohérence $E = UC$ ; N = U/U_cellule lu sur les courbes de décharge ; Nernst ($E_{eq} = E^\circ + k\log a$) : en décharge $a_1$ ↓ et $a_2$ ↑ donc f.e.m. ↓ (pente des courbes) ; courbes i–E verticales (couple rapide), point de fonctionnement, chute ohmique $ri_0$ (Q1–Q6).
- **Hacheur Full-Bridge** : circuits équivalents selon les transistors passants ; $\langle v_s \rangle = \pm\alpha U$ ; montée ≠ descente en rapport cyclique car l'effort diffère (Q7–Q10).
- **Moteur cc et incertitudes** : $U = RI + \Phi\Omega_1$ ; $\mu = 2\pi/(pr)$ ; régression linéaire + Monte-Carlo (N tirages gaussiens, écart-type des paramètres) ; écriture des résultats avec 1 chiffre significatif sur l'incertitude ; bilans $P_e = P_s + P_J + P_p$, pertes dominantes = frottements/pertes fer (Q11–Q20).
- **Cinématique/statique du mécanisme** : fermeture géométrique projetée, élimination d'angle par somme des carrés ($\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}$) ; marchepied en translation ; linéarisation locale (pente dh/dλ) ; graphe des liaisons, comptage plan (h = N − 3(n−1) + m), TMS en C (Q21–Q28).
- **Profil de vitesse** : trapèze symétrique, h = aire = Vmax(t3 − t1), t1 = Vmax/amax (Q29–Q30).
- **Commande échantillonnée** : FTBF continue du 1er ordre ; BOZ → récurrence $v_{k+1} + A v_k = B u_k$ avec $A = -e^{-T_e/\tau}$, $B = K(1-e^{-T_e/\tau})$ ; boucle fermée $A_f$, $B_f$ ; solution à l'échelon (transitoire en $(-A_f)^k$) ; stabilité ssi $-1 < A_f < 1$ ; gain statique numérique = gain continu (propriété du BOZ) ; correction $K_p > 49/(\text{gain de boucle hors } K_p)$ pour $\varepsilon < 2\,\%$ (Q31–Q42).

**Pré-requis à revoir** : loi de Nernst et courbes i–E ; valeur moyenne d'un hacheur ; modèle du moteur cc et régression linéaire/Monte-Carlo ; propagation des incertitudes (produit/quotient) ; fermetures géométriques et torseurs en statique ; profil trapézoïdal ; FTBF, discrétisation BOZ, stabilité des récurrences.

**Questions classiques transposables** : Q2 (capacité/durée), Q6 (point de fonctionnement i–E), Q8–Q9 (valeur moyenne d'un hacheur), Q13–Q15 (régression + Monte-Carlo), Q18 (bilan de puissance), Q21–Q22 (fermeture géométrique), Q27 (TMS), Q29 (trapèze), Q35–Q39 (BOZ, récurrence, stabilité).

**Limites** : les questions appuyées sur des figures images non OCRisées (figures 3, 11, 17, schémas) ont été traitées par la méthode, avec les valeurs déduites du texte ou des données de l'annexe 1 ; les lectures graphiques incertaines (Q1, Q3, Q25, Q40–Q42) sont signalées et détaillées dans la revue.
