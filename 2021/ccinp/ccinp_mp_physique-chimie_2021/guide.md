# CCINP MP — Physique-chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fff196d20d4f1f3004675256fabe00b306c77b3c#diff-5202fff9e009e66909017b37ec0cb1e4452da022b9d2f92ff1549827b9b22be4) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie du concours CCINP, filière MP, session 2021 : **4 heures, calculatrices autorisées**, sujet de 16 pages composé de **cinq parties indépendantes et 47 questions**, librement inspiré d'un article de la N.S.T.A. (National Science Teaching Association) sur la vraisemblance scientifique de certaines scènes de la saga « Fast and Furious ».

**Découpage et notions mobilisées** :

- **Partie I — Course-poursuite à Rio (Q1–Q8)** : mécanique du solide indéformable — bilan des actions mécaniques, postulat fondamental de la dynamique, lois de Coulomb du frottement solide (glissement et adhérence), théorème de la puissance cinétique, loi du moment cinétique scalaire sur un solide en rotation autour d'un axe fixe, liaison pivot parfaite. Notions-clés : roulement sans glissement (les actions de contact ne travaillent pas), couple moteur interne, transfert de charge au freinage/tractage.
- **Partie II — Radar à effet Doppler (Q9–Q13)** : électromagnétisme — équations de Maxwell (Maxwell-Faraday), onde plane progressive harmonique, changement de référentiel galiléen à V << c (transformation (σ) des champs), condition de continuité du champ électrique tangentiel sur un conducteur parfait mobile, effet Doppler, radar à impulsions ULB (portée, fréquence de répétition), théorème de Shannon, résolution fréquentielle d'une FFT.
- **Partie III — Moteurs « dopés » (Q14–Q33)** : thermodynamique des gaz parfaits et combustion — cycle de Beau de Rochas (diagramme P,V, loi de Laplace, rendement), premier principe en écoulement permanent à travers une surface de contrôle, puissances thermiques et utiles, pouvoir comburivore et pci, moteur atmosphérique, turbocompresseur (compresseur + turbine), kit « nitro » (N2O comme comburant).
- **Partie IV — Le protoxyde d'azote (Q34–Q44)** : chimie — structures de Lewis et formes mésomères, règle de l'octet, thermochimie (loi de Hess avec changements d'état, entropie de réaction, constante d'équilibre), déplacements d'équilibre (quotient réactionnel), cinétique formelle (ordre 1, temps de demi-réaction, loi d'Arrhenius).
- **Partie V — Pierres précieuses modifiées (Q45–Q47)** : mécanique quantique — équation de Schrödinger, état stationnaire, puits de potentiel infini unidimensionnel, quantification des énergies, absorption de la lumière et couleur perçue (roue des couleurs).

**Difficulté et gestion du temps** : 4 h pour 47 questions, soit environ 5 minutes par question en moyenne. Plusieurs séries de questions sont progressives (Q2–Q5, Q9–Q12, Q15–Q16, Q37–Q42, Q45–Q46). La partie III est la plus calculatoire (bien enchaîner Q18–Q26 en gardant les formules littérales). La partie IV demande de la rigueur sur les phases et les signes (Q35). **Questions abordables à ne pas manquer** : Q2, Q3b, Q5, Q7c, Q8d (résultats numériques clés de la partie I) ; Q11, Q12, Q13 (Doppler) ; Q16, Q19a, Q20, Q24–Q26 (thermo) ; Q35, Q39–Q43 (chimie) ; Q45–Q47 (quantique).

## Partie I — Course-poursuite dans les rues de Rio : une opération savamment préparée ?

Cette partie enchaîne un bilan des actions (Q1), la dynamique du container glissant (Q2), un bilan de puissance (Q3), la loi du moment cinétique sur chaque roue (Q4), puis le PFD sur la voiture (Q5), le moment cinétique sur la voiture entière (Q6) et les conditions d'adhérence (Q7–Q8). **Rappels de cours** : loi de Coulomb en glissement ($|T|=fN$, frottement opposé au glissement relatif) et en adhérence ($|T|\le fN$) ; théorème de la puissance cinétique $dE_c/dt = \sum P$ ; en roulement sans glissement, les actions de contact chaussée/roue ne travaillent pas ; loi du moment cinétique scalaire $J_\Delta\, d\omega/dt = \sum \mathcal{M}_{\Delta,\mathrm{ext}}$ ; un couple moteur appliqué à une roue est une action interne au système {voiture}.

### Q1
> [!INDICATION]
> Délimiter le système étudié. Le moteur et les roues font-ils partie de la voiture ?

> [!INDICATION]
> Repérer les points d'application du poids, de la force du filin et des deux réactions de la chaussée.

#### Solution
Actions extérieures sur la voiture {carrosserie, roues, moteur, conducteur} :

- poids $-m g\,\vec{u_z}$ appliqué en G (hauteur h, médiatrice de [I1, I2]) ;
- action du filin $-\vec{F} = -F\,\vec{u_x}$ au point d'accrochage, hauteur h ;
- réaction de la chaussée sur la roue arrière en I1 : $\vec{R_1} = T_1\vec{u_x} + N_1\vec{u_z}$ ;
- réaction sur la roue avant en I2 : $\vec{R_2} = T_2\vec{u_x} + N_2\vec{u_z}$.

Le couple moteur est **interne** à la voiture. On ne le représente donc pas sur le schéma des actions extérieures. Les composantes tangentielles sont orientées par convention vers les $x$ croissants.

```text
   Conteneur                       Voiture                     z ↑
 ┌───────────┐               ┌─────────────────────────┐         │
 │           │  F       −F   │                         │         └─→ x
 │     ●     ├──→────────←───┤            ● G          │        ┬
 │     ↓ m₀g │               │            ↓ mg         │        │ h
 │           │               └───↑ N₁─────────────↑ N₂─┘        │
 └──────↖ R₀─┘                   │                │             │
─────────●───────────────────────●──→ T₁──────────●──→ T₂───────┴
                                I₁               I₂
                                 └────── 2b ──────┘
```

### Q2
> [!INDICATION]
> Le container est en translation uniforme : écrire le PFD, projeter sur $\vec{u_x}$ et $\vec{u_z}$.

> [!INDICATION]
> Le container est traîné : il glisse sur le bitume. Quelle loi de Coulomb s'applique en glissement ?

#### Solution
PFD sur le container : $m_0\vec{a} = \vec{0}$, d'où $F = T_0$ et $N_0 = m_0 g$. En régime de glissement, la loi de Coulomb donne $T_0 = f_0 N_0$, donc :

$$\boxed{\vec{F} = f_0 m_0 g\,\vec{u_x}}$$

> [!PIEGE]
> Le conteneur glisse effectivement. Le frottement est opposé à la vitesse relative et sa norme vaut $f_0N_0$. En adhérence, sa norme peut être inférieure à cette valeur.

### Q3
> [!INDICATION]
> Appliquer le théorème de la puissance cinétique à la voiture en régime permanent : quelles puissances travaillent ? (le poids et les normales ne travaillent pas ; pas de glissement au contact roues/chaussée).

> [!INDICATION]
> La puissance du filin sur la voiture vaut $-FV$ (force opposée au mouvement). En déduire $P_m$.

#### Solution
**a)** Les vitesses de translation et de rotation sont constantes. Dans le référentiel de la route, le poids et les contacts sans glissement ont une puissance nulle. Le moteur fournit une puissance interne $P_m$ et le filin exerce sur la voiture la force $-\vec F$, de puissance $-FV$. Le théorème de la puissance cinétique donne $dE_c/dt=0=P_m-FV$.

$$\boxed{P_m = FV = f_0 m_0 g V}$$

**b)** V = 90 km/h = 25 m/s :

$$P_m = 0{,}4 \times 4500 \times 10 \times 25 = 4{,}5\times10^5\ \mathrm{W}$$

$$\boxed{P_m = 450\ \mathrm{kW} \approx 611\ \mathrm{ch}}$$

Le modèle regroupe les deux voitures (m = 2m1) : ≈ 225 kW ≈ **306 ch par voiture**, ordre de grandeur des voitures de sport de la saga. Le choix est réaliste du point de vue de la puissance, sous réserve de l'adhérence étudiée en Q7.

### Q4
> [!INDICATION]
> Choisir un point fixe sur l'axe de rotation et projeter sur cet axe la loi du moment cinétique.

> [!INDICATION]
> Dans quel référentiel les axes des roues sont-ils fixes ? Examiner le bras de levier de chaque force et les couples transmis.

#### Solution
**a)** Soit $\Delta=(A,\vec u_\Delta)$ un axe fixe orienté par le vecteur unitaire $\vec u_\Delta$ dans un référentiel galiléen. Pour un solide en rotation de vitesse angulaire algébrique $\omega$ et de moment d'inertie $J_\Delta$, le moment cinétique scalaire vaut $\sigma_\Delta=J_\Delta\omega$. Sa dérivée est la somme des moments extérieurs projetés sur l'axe, couples compris.

$$\frac{d\sigma_\Delta}{dt}=J_\Delta\frac{d\omega}{dt}=\sum\mathcal M_{\Delta,\mathrm{ext}}$$

Pour une force $\vec F$ appliquée en $M$, on a $\mathcal M_\Delta(\vec F)=(\overrightarrow{AM}\wedge\vec F)\cdot\vec u_\Delta$. Pour un couple de moment $\vec\Gamma$, la contribution vaut $\vec\Gamma\cdot\vec u_\Delta$.

**b)** Roue arrière : poids, $\vec{R_1}$ en I1, action de l'essieu (pivot parfait). Roue avant : poids, $\vec{R_2}$ en I2, couple $\Gamma_m\vec{u_y}$, action de l'essieu.

**c)** Le référentiel lié à la carrosserie est galiléen car il est en translation rectiligne uniforme par rapport à la route. Les axes $(C_k,\vec u_y)$ passant par les centres $C_k$ des roues y sont fixes. Le poids et la réaction du pivot passent par $C_k$ et le pivot parfait ne transmet aucun couple selon l'axe. Comme $\overrightarrow{C_k I_k}=-(d/2)\vec u_z$, la réaction du sol a pour moment scalaire $-dT_k/2$. La vitesse angulaire est constante, donc la somme des moments sur chaque axe est nulle.

Roue arrière :

$$\begin{aligned}
0 &= -\frac{d}{2}T_1,\\
&\boxed{T_1 = 0}.
\end{aligned}$$

Roue avant :

$$\begin{aligned}
0 &= \Gamma_m - \frac{d}{2}T_2,\\
&\boxed{\Gamma_m = \frac{d}{2}T_2}.
\end{aligned}$$

> [!METHODE]
> Sur une roue motrice en régime permanent, le couple moteur équilibre exactement le moment de la réaction tangentielle : $\Gamma_m = \frac{d}{2}T_{\text{motrice}}$ ; sur une roue folle, $T = 0$.

### Q5
> [!INDICATION]
> PFD sur la voiture entière, projection sur $\vec{u_x}$ ; utiliser $T_1 = 0$.

#### Solution
**a)** $0 = T_1 + T_2 - F$ avec $T_1 = 0$ :

$$\boxed{\vec{F} = T_2\,\vec{u_x}}$$

**b)** $\Gamma_m = \frac{d}{2}T_2 = \frac{d}{2}f_0 m_0 g$. Avec d = 20 pouces = 0,50 m :

$$\Gamma_m = 0{,}25 \times 0{,}4 \times 4500 \times 10 = \boxed{4500\ \mathrm{N\cdot m}}$$

### Q6
> [!INDICATION]
> Pourquoi le couple moteur n'apparaît-il pas dans le moment extérieur sur la voiture entière ? Penser action-réaction entre moteur (carrosserie) et roue.

> [!INDICATION]
> Combiner l'équilibre vertical $N_1 + N_2 = mg$ et la relation donnée $(N_1 - N_2)b = T_2 h$.

#### Solution
**a)** Le moteur et la roue avant font partie de la voiture. Le couple moteur et le couple opposé exercé par la roue sur le moteur sont **internes**. Leurs moments se compensent et aucun des deux ne figure dans le bilan des moments extérieurs.

**b)** La projection verticale donne $N_1+N_2=mg$. La relation de l'énoncé donne $N_1-N_2=T_2h/b$, avec $T_2=f_0m_0g$. En ajoutant puis en retranchant ces relations, on obtient

$$\boxed{\begin{aligned}
N_1&=\frac{mg}{2}+\frac{f_0m_0gh}{2b},\\
N_2&=\frac{mg}{2}-\frac{f_0m_0gh}{2b}.
\end{aligned}}$$

AN : N1 ≈ 18,3 kN, N2 ≈ 11,7 kN (la traction à hauteur h décharge l'avant).

> [!PIEGE]
> La ligne d'action du filin passe par G. Le moment $-hT_2$ autour de $(G,\vec u_y)$ vient de la force tangentielle au sol. Les réactions normales doivent le compenser, d'où $N_1>N_2$.

### Q7
> [!INDICATION]
> Quelles roues ont $T_k \ne 0$ ? Appliquer la condition d'adhérence $|T_k| < f N_k$ à la roue motrice.

> [!INDICATION]
> Isoler m0 dans l'inégalité obtenue ; faire attention au signe du terme en h quand on passe N2 au membre de gauche.

#### Solution
**a)** Avec le critère strict de l'énoncé, $T_1 = 0 < fN_1$ : les roues arrière ne glissent pas. Les **roues avant** risquent de glisser : il faut $T_2 < f N_2$.

**b)** En remplaçant $T_2$ et $N_2$ dans le critère, on obtient $f_0 m_0 g < f\left(\frac{mg}{2} - \frac{f_0 m_0 g h}{2b}\right)$.

La masse limite correspond à l'égalité, au seuil de glissement.

$$\boxed{m_{0\max} = \frac{f m}{2f_0\left(1 + \dfrac{f h}{2b}\right)}}$$

**c)** Avec h/(2b) = 0,5/2,7 = 0,185 :

$$m_{0\max} \approx \frac{3000}{0{,}8 \times 1{,}185}\ \mathrm{kg} \approx \boxed{3{,}2\ \mathrm{t}}$$

Commentaire : m0 = 4,5 t > 3,2 t → en traction-avant, les roues avant patinent : l'opération échoue dans ce modèle.

### Q8
> [!INDICATION]
> En propulsion, le couple moteur s'applique à la roue arrière : reprendre Q4c avec les rôles échangés.

> [!INDICATION]
> Reprendre les charges normales de Q6b. Quel signe change dans le calcul de la masse limite ?

#### Solution
**a)** La roue avant est libre, donc $T_2 = 0$ par le bilan de Q4c. L'équilibre horizontal impose $T_1 = F = f_0 m_0 g$ (avec $\Gamma_m = \frac{d}{2}T_1$).

**b)** Ce sont les **roues arrière** qui risquent de glisser : $T_1 < f N_1$.

**c)** $f_0 m_0 g < f\left(\frac{mg}{2} + \frac{f_0 m_0 g h}{2b}\right)$. Comme $1-fh/(2b)>0$ pour les valeurs du sujet, on obtient à la limite de l'adhérence

$$\boxed{m'_{0\max} = \frac{f m}{2f_0\left(1 - \dfrac{f h}{2b}\right)}}$$

**d)** $m'_{0\max} \approx \frac{3000}{0{,}8 \times 0{,}815}\ \mathrm{kg} \approx 4{,}6\ \mathrm{t} > 4{,}5\ \mathrm{t}$ : **le tractage est possible en propulsion arrière** (marge ≈ 2 %). Les héros auraient dû choisir des propulsions.

#### Compléments de cours — Partie I (mécanique du solide avec frottement)

**Lois de Coulomb du frottement solide.** Sans glissement (adhérence) : $\|\vec{T}\| \le f N$ ; en glissement : $\vec{T}$ opposé à la vitesse relative de glissement et $\|\vec{T}\| = f N$. En roulement sans glissement, le point de contact a une vitesse nulle : les actions de contact ne travaillent pas (puissance nulle), ce qui rend le théorème de la puissance cinétique très efficace (Q3).

**Théorèmes de la mécanique du solide.** PFD : $m\vec{a}(G) = \sum\vec{F}_{ext}$ ; loi du moment cinétique scalaire sur axe fixe $(\Delta)$ : $J_\Delta\,d\omega/dt = \sum \mathcal{M}_{\Delta,\mathrm{ext}}$. En régime permanent, la somme des moments selon l'axe est nulle (Q4c). Les couples internes se compensent dans le bilan des moments (Q6a). Leur puissance totale peut être non nulle si les pièces ont des vitesses angulaires différentes (Q3).

**Transfert de charge.** Le filin à hauteur h et l'effort tangentiel opposé au sol forment un couple de norme $T h$ qui décharge l'essieu avant et charge l'essieu arrière (Q6) : c'est pourquoi une traction-avant perd de l'adhérence précisément quand elle tire fort, et pourquoi la propulsion est meilleure pour le tractage lourd (Q7–Q8).

## Partie II — « Flashés » au radar à effet Doppler

Cette partie fait réfléchir une onde électromagnétique sur un miroir (conducteur parfait) en mouvement : on écrit les champs dans le référentiel du véhicule avec les relations (σ), puis on écrit la continuité du champ électrique tangentiel sur le plan conducteur (Q11). **Rappels de cours** : Maxwell-Faraday $\vec{\nabla}\wedge\vec{E} = -\partial\vec{B}/\partial t$ ; pour une onde plane progressive selon $\vec{u}$, $\vec{B} = \frac{1}{c}\vec{u}\wedge\vec{E}$ ; conducteur parfait : champ électrique tangentiel nul à la surface dans le référentiel du conducteur ; effet Doppler $f_2/f_1 = (c-V)/(c+V)$ pour la réflexion sur un miroir mobile.

Pour le radar à impulsions, la portée est $d_{max} = c/(2f_r)$. Pour une sinusoïde de phase inconnue, on prend $f_s > 2f_{\max}$. Le pas en fréquence de la FFT est $\delta f = f_s/N$.

### Q9
> [!INDICATION]
> Quelle équation de Maxwell relie $\vec{B}$ à $\vec{E}$ pour une onde plane ? Exprimer $\vec{B_i}$ à partir de $\vec{E_i}$ (onde selon $+\vec{u_x}$).

> [!INDICATION]
> Dans (R'), appliquer (σ) : $\vec{E'_i} = \vec{E_i} + \vec{V}\wedge\vec{B_i}$ avec $\vec{V} = V\vec{u_x}$.

#### Solution
**a)** Maxwell-Faraday : $\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$. Pour l'onde incidente selon $+\vec{u_x}$, les dérivations spatiale et temporelle donnent $-j(\omega_1/c)\vec u_x\wedge\vec E_i=-j\omega_1\vec B_i$. On en déduit

$$\vec{B_i} = \frac{1}{c}\vec{u_x}\wedge\vec{E_i} = -\frac{E_0}{c}\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_y}$$

**b)** Dans le système $(\sigma)$, on ajoute à $\vec E_i$ le terme $\vec V\wedge\vec B_i=-(V/c)\vec E_i$. Ainsi

$$\boxed{\vec{E'_i}(x,t) = \left(1-\frac{V}{c}\right)E_0\exp\!\left(j\omega_1\left(t-\frac{x}{c}\right)\right)\vec{u_z}}$$

### Q10
> [!INDICATION]
> Même démarche pour l'onde réfléchie : signe de la propagation (selon $-\vec{u_x}$) pour $\vec{B_r}$, puis transformation (σ) pour $\vec{E'_r}$ (B est invariant dans (σ)).

#### Solution
$$\vec{B_r} = -\frac{1}{c}\vec{u_x}\wedge\vec{E_r} = \frac{rE_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_y}$$

Comme $\vec B'_r=\vec B_r$ et $\vec V\wedge\vec B_r=(V/c)\vec E_r$, la transformation $(\sigma)$ donne

$$\boxed{\vec{B'_r}(x,t) = \frac{rE_0}{c}\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_y}}$$

$$\boxed{\vec{E'_r}(x,t) = \left(1+\frac{V}{c}\right)rE_0\exp\!\left(j\omega_2\left(t+\frac{x}{c}\right)\right)\vec{u_z}}$$

> [!PIEGE]
> Le signe change entre incidente et réfléchie : $\vec{E'_i}$ fait intervenir $(1 - V/c)$ et $\vec{E'_r}$ fait intervenir $(1 + V/c)$.

### Q11
> [!INDICATION]
> Sur le conducteur parfait mobile, en x = Vt : écrire $E'_i + E'_r = 0$ et identifier les dépendances temporelles (les deux exponentielles doivent avoir la même pulsation apparente).

> [!INDICATION]
> Pour le b), exprimer $f_2-f_1$ sans approximation. Au c), développer le résultat à l'ordre 1 en $V/c$.

#### Solution
**a)** $(1-\frac{V}{c})E_0 e^{j\omega_1 t(1-V/c)} + (1+\frac{V}{c})rE_0 e^{j\omega_2 t(1+V/c)} = 0$ pour tout t, donc $\omega_1(1-V/c) = \omega_2(1+V/c)$ :

$$\boxed{\frac{f_2}{f_1} = \frac{1-V/c}{1+V/c} = \frac{c-V}{c+V}}$$

**b)**

$$\Delta f = f_1\left(\frac{1-V/c}{1+V/c} - 1\right) = -\frac{2f_1 V/c}{1+V/c}$$

**c)** À l'ordre 1 en V/c :

$$\boxed{\Delta f \approx -2f_1\frac{V}{c}}$$

> [!METHODE]
> Doppler sur miroir mobile : le facteur $(c-V)/(c+V)$ est le Doppler « aller » $(c-V)/c$ composé du Doppler « retour » $c/(c+V)$ ; d'où le facteur 2 à l'ordre 1.

### Q12
> [!INDICATION]
> Calculer Δf = f2 − f1 en Hz, puis appliquer la relation de Q11c.

#### Solution
$$\Delta f = (24{,}1249950 - 24{,}1250000)\ \mathrm{GHz} = \boxed{-5{,}0\ \mathrm{kHz}}$$

$$\begin{aligned}
V &\simeq \frac{c\,|\Delta f|}{2f_1}\\
&\simeq \frac{3{,}00\times10^8 \times 5{,}0\times10^3}{2 \times 24{,}125\times10^9}\ \mathrm{m/s}\\
&\simeq 31{,}1\ \mathrm{m/s}.
\end{aligned}$$

$$\boxed{V \approx 112\ \mathrm{km/h}}$$

### Q13
> [!INDICATION]
> Comparer la durée de l'aller-retour à la période de répétition des impulsions. Pour l'échantillonnage, chercher la fréquence Doppler la plus élevée. Enfin, convertir l'écart entre deux fréquences de la FFT en écart de vitesse.

#### Solution
**a)** L'écho doit revenir avant le départ de l'impulsion suivante. En négligeant la durée d'une impulsion, $2d/c<1/f_r$. La portée limite vaut

$$\begin{aligned}
d_{\max} &= \frac{c}{2f_r}\\
&=\frac{3{,}00\times10^8}{2 \times 500\times10^3}\ \mathrm{m}\\
&=\boxed{300\ \mathrm{m}}.
\end{aligned}$$

Pour recevoir l'impulsion entière, il faut $2d/c+\tau_{\mathrm{pulse}}<1/f_r$. La limite devient alors $299{,}85\ \mathrm{m}$, soit encore environ $300\ \mathrm{m}$.

**b)** La vitesse maximale vaut $180\ \mathrm{km/h}=50\ \mathrm{m/s}$. D'après Q11c, $f_{D\max}\simeq 2f_1 V_{\max}/c\simeq 8{,}042\ \mathrm{kHz}$. Le critère de Nyquist-Shannon impose de dépasser le double de cette fréquence. À l'égalité, tous les échantillons peuvent être nuls selon la phase du signal.

$$\boxed{f_{s\min}=2f_{D\max}\simeq 16\,083\ \mathrm{Hz}}$$

On peut donc choisir $f_s=16{,}1\ \mathrm{kHz}$.

**c)** $\delta f = f_s/N = 40000/256 = 156{,}25$ Hz ;

$$\delta V = \frac{c\,\delta f}{2f_1} = \frac{3{,}00\times10^8 \times 156{,}25}{4{,}825\times10^{10}} \approx 0{,}97\ \mathrm{m/s} \approx \boxed{3{,}5\ \mathrm{km/h}}$$

## Partie III — Des moteurs « dopés »

Cette partie est la plus longue : cycle de Beau de Rochas (Q14–Q17), puis écoulement permanent à travers le moteur (Q18–Q25), enfin les trois configurations (atmosphérique Q26, turbo Q27, nitro Q28–Q33). **Rappels de cours** : loi de Laplace $T V^{\gamma-1} = cste$ (adiabatique réversible d'un gaz parfait) ; rendement d'un moteur ditherme $\eta = 1 + Q_f/Q_c$ ; moteur 4 temps = 2 tours de vilebrequin par cycle ; premier principe en écoulement permanent $\dot m\Delta(h + e_c + e_p) = P_{th} + P_u$ ; loi des gaz parfaits $\rho = PM/(RT)$ ; stœchiométrie de C8H18 + (25/2)O2 ; $pci=-\Delta_r H^\circ/M_{\mathrm{carb}}$.

### Q14
> [!INDICATION]
> Repérer les deux volumes extrêmes. Suivre le piston pendant l'admission puis la compression et identifier les transformations à volume constant.

#### Solution
- A(Vmin, PA) → B(Vmax, PA) : admission isobare ;
- B → C(Vmin, PC) : compression adiabatique réversible ;
- C → D(Vmin, PD) : combustion isochore ;
- D → E(Vmax, PE) : détente adiabatique réversible ;
- E → B : chute isochore de pression ; B → A : échappement isobare (confondu avec AB).

```text
P ↑
  │    D
  │    │╲
  │    ↑ ╲
  │    │  ↘
  │    │   ╲
  │    │    ╲__
  │    C       ╲___
  │     ╲          ╲____
  │      ↖              ╲____E
  │       ╲__                │
  │          ╲___            ↓
  │              ╲__________ │
  │    A─────→──────←───────╲B
  └────┬─────────────────────┬──→ V
      Vmin                  Vmax
```

Sens A → B → C → D → E → B → A : **horaire**.

### Q15
> [!INDICATION]
> Appliquer la loi de Laplace aux deux transformations adiabatiques réversibles B→C et D→E.

#### Solution
Sur chaque adiabatique réversible, le gaz parfait de coefficient $\gamma$ constant vérifie $TV^{\gamma-1}=\mathrm{cte}$. Les points B et E sont à $V_{\max}$, C et D à $V_{\min}$. La loi de Laplace donne donc sur BC puis sur DE

$$\boxed{\frac{T_C}{T_B} = a^{\gamma-1}}$$

$$\boxed{\frac{T_D}{T_E} = a^{\gamma-1}}$$

### Q16
> [!INDICATION]
> Sur la boucle fermée BCDEB, repérer l'apport de chaleur et la chaleur cédée. Utiliser le premier principe sur un cycle, puis les rapports de Q15.

#### Solution
Le rendement du moteur est le rapport du travail fourni à la chaleur reçue. Les travaux d'admission AB et d'échappement BA se compensent. Sur la boucle BCDEB, la masse de gaz $m_g$ est fixe. Les seuls échanges thermiques ont lieu à volume constant, donc $Q=\Delta U=m_g c_v\Delta T$.

$$\begin{aligned}
Q_{CD}&=m_g c_v(T_D-T_C)>0,\\
Q_{EB}&=m_g c_v(T_B-T_E)<0.
\end{aligned}$$

Le premier principe sur le cycle donne $-W_{\mathrm{cycle}}=Q_{CD}+Q_{EB}$, où $W_{\mathrm{cycle}}$ est le travail reçu par le gaz.

$$\eta=\frac{-W_{\mathrm{cycle}}}{Q_{CD}}=1+\frac{Q_{EB}}{Q_{CD}}$$

D'après Q15, $T_D-T_C=a^{\gamma-1}(T_E-T_B)$. Ainsi

$$\eta = 1 - \frac{T_E - T_B}{T_D - T_C} = 1 - \frac{1}{a^{\gamma-1}}$$

Pour $a=8$ et $\gamma=1{,}3$,

$$\boxed{\eta = 1 - a^{1-\gamma} \approx 46\ \%}$$

> [!METHODE]
> Rendement du cycle de Beau de Rochas : $\eta = 1 - a^{1-\gamma}$, à retenir (à $\gamma$ fixé, il dépend seulement du taux de compression).

### Q17
> [!INDICATION]
> Compter les allers-retours du piston et les relier au nombre de tours du vilebrequin.

#### Solution
Chaque course du piston correspond à un demi-tour. Les quatre temps occupent donc **deux tours de vilebrequin**. Avec $f_{\mathrm{vilb}}=2\,400/60=40\ \mathrm{Hz}$, la durée du cycle est

$$\tau = \frac{2}{f_{vilb}} = \boxed{50\ \mathrm{ms}}$$

### Q18
> [!INDICATION]
> Conservation de la masse en régime permanent dans le collecteur.

#### Solution
$$\boxed{\dot m = \dot m_{air} + \dot m_{carb}}$$

### Q19
> [!INDICATION]
> a) Compter les moles d'air nécessaires pour 25/2 mol de O2 sachant que l'air ne contient que 20 % de O2. b) Écrire la condition de stœchiométrie mair/mcarb = (pco)air.

#### Solution
**a)** Une mole d'octane exige $25/2$ moles de dioxygène. Comme l'air en contient 20 % en quantité de matière, il faut $\beta=(25/2)/0{,}20=62{,}5$ moles d'air. Le rapport des masses vaut donc

$$(pco)_{air}=\beta\frac{M_{air}}{M_{carb}}=62{,}5\times\frac{29}{114}\approx\boxed{15{,}9}$$

**b)** À la stœchiométrie, la relation de Q18 s'applique avec $\dot m_{carb} = \dot m_{air}/(pco)_{air}$ :

$$\boxed{\dot m = \dot m_{air}\left(1 + \frac{1}{(pco)_{air}}\right)}$$

### Q20
> [!INDICATION]
> Le pci est une chaleur dégagée par kg de carburant : relier pci à ΔrH° (négatif) et à la masse molaire.

#### Solution
$$\boxed{pci = -\frac{\Delta_r H^\circ}{M_{carb}} = \frac{5{,}0\times10^6}{0{,}114}\ \mathrm{J/kg} \approx 44\ \mathrm{MJ/kg}}$$

### Q21
> [!INDICATION]
> C'est le premier principe en écoulement permanent : le débit massique multiplie la variation de (h + ec + ep) entre sortie et entrée.

#### Solution
$$\boxed{\dot m\left[(h_s+e_{c,s}+e_{p,s}) - (h_e+e_{c,e}+e_{p,e})\right] = P_{th} + P_u}$$

### Q22
> [!INDICATION]
> Quelles contributions du premier principe peut-on négliger ? Relier ensuite la puissance thermique reçue à la consommation de carburant.

#### Solution
La variation d'enthalpie massique du gaz parfait est $c_p(T_{ec}-T_{ad})$. Les énergies cinétique et potentielle étant négligées, Q21 donne

$$P_{th}+P_u=\dot m\,c_p(T_{ec}-T_{ad}).$$

Toute la chaleur de combustion est transférée au gaz. La définition du $pci$ donne la première relation et le bilan précédent fournit la seconde.

$$\boxed{P_{th} = \dot m_{carb}\,pci}$$

$$\boxed{P_u = \dot m\,c_p(T_{ec}-T_{ad}) - \dot m_{carb}\,pci}$$

### Q23
> [!INDICATION]
> Quel système reçoit le travail mécanique au cours d'un cycle moteur ?

#### Solution
Sur un cycle moteur, le gaz fournit un travail net aux pistons. La puissance utile qu'il reçoit est donc négative.

$$\boxed{P_m = -P_u > 0}$$

### Q24
> [!INDICATION]
> Reprendre le bilan de Q22 et exprimer le débit de carburant à l'aide du rapport stœchiométrique de Q19.

#### Solution
À la stœchiométrie, $\dot m_{carb}=\dot m_{air}/(pco)_{air}$. On remplace $\dot m_{air}$ par $\dot m$ selon l'approximation imposée après Q19. En changeant le signe de $P_u$ dans Q22 puis en factorisant $\dot m$, on obtient

$$\boxed{P_m = \dot m\left[\frac{pci}{(pco)_{air}} - c_p(T_{ec}-T_{ad})\right]}$$

### Q25
> [!INDICATION]
> Quel volume les quatre cylindres aspirent-ils ensemble pendant la durée calculée en Q17 ?

#### Solution
Chaque cylindre aspire $C/4$ par cycle. Les quatre cylindres admettent donc une masse $\rho_{ad} C$ en une durée $\tau=2/f_{vilb}$. Le débit massique moyen vaut

$$\boxed{\dot m = \rho_{ad}\,C\,\frac{f_{vilb}}{2}}$$

### Q26
> [!INDICATION]
> a) Loi des gaz parfaits avec M = 29 g/mol, P = 1 bar. b) Utiliser fvilb = 40 Hz (Q17). c) Réutiliser la formule de Q24 avec les données.

#### Solution
**a)** La loi des gaz parfaits donne $\rho_{ad} = P_{ad} M/(R T_{ad})$. Avec $M\simeq M_{air}$, on trouve $\rho_{ad} = \frac{10^5 \times 0{,}029}{8{,}31 \times 290} \approx \boxed{1{,}20\ \mathrm{kg/m^3}}$

**b)** En reprenant $f_{vilb}=40\ \mathrm{Hz}$ de Q17 et la valeur non arrondie de $\rho_{ad}$, on trouve

$$\dot m=\rho_{ad}\times 2\times10^{-3}\times 20\approx 4{,}81\times10^{-2}\ \mathrm{kg/s}$$

$$\dot n_{air}\simeq \frac{\dot m}{M_{air}}\approx \boxed{1{,}66\ \mathrm{mol/s}}$$

**c)** $P_{m,atmo} = 4{,}81\times10^{-2}\left[\frac{44\times10^6}{16} - 1200 \times 910\right] = 4{,}81\times10^{-2} \times 1{,}658\times10^6$ :

$$\boxed{P_{m,atmo} \approx 80\ \mathrm{kW} \approx 108\ \mathrm{ch}}$$

### Q27
> [!INDICATION]
> À cylindrée et régime fixés, raisonner sur la quantité de matière par unité de volume. Identifier la source du travail de compression.

#### Solution
**a)** La compression augmente $P_{ad}/T_{ad}$, donc la quantité d'air admise par cycle à cylindrée fixée. À régime constant, le débit molaire augmente.
**b)** À la stœchiométrie, plus d'air permet de brûler plus de carburant par cycle, d'où le gain de puissance.
**c)** La turbine récupère une partie de l'énergie des gaz d'échappement pour entraîner le compresseur.

### Q28
> [!INDICATION]
> Équilibrer la décomposition de N2O en N2 et O2.

#### Solution
$$\boxed{\mathrm{2\,N_2O\,(g) \rightarrow 2\,N_2\,(g) + O_2\,(g)}}$$

### Q29
> [!INDICATION]
> Pour 2 mol de N2O, compter les moles de gaz obtenus et la part de O2 ; comparer aux 20 % de l'air.

#### Solution
2 mol N2O → 2 mol N2 + 1 mol O2, soit 3 mol : $\frac{1}{3} \approx \boxed{33{,}3\ \%}$ de O2, contre 20 % dans l'air. Le gaz de décomposition est plus riche en comburant : il permet de brûler plus de carburant.

### Q30
> [!INDICATION]
> 1 mol d'octane exige 25/2 mol de O2 ; 2 mol de N2O ne libèrent que 1 mol de O2. Compter les moles de N2O nécessaires, puis le rapport des masses.

#### Solution
Il faut $25/2$ moles de dioxygène par mole d'octane. D'après Q28, chaque mole de protoxyde en libère une demi-mole. Il faut donc 25 moles de protoxyde par mole de carburant.

$$(pco)_{N_2O} = \frac{25 \times 44}{114} \approx \boxed{9{,}65}$$

### Q31
> [!INDICATION]
> Appliquer la formule de Q24 avec ṁ = ṅ M(N2O), (pco)N2O, c'p, Tad = 330 K, Tec = 630 K. Convertir en ch (1 ch = 736 W) et comparer à 340 ch.

#### Solution
$\dot m_{N_2O} = 3{,}7 \times 0{,}044 = 0{,}1628$ kg/s ; crochet $= \frac{44\times10^6}{9{,}649} - 1100 \times 300 = 4{,}23\times10^6$ J/kg :

$$P_{m,full\ nitro} = 0{,}1628 \times 4{,}23\times10^6 \approx 6{,}89\times10^5\ \mathrm{W}$$

$$\boxed{P_{m,full\ nitro} \approx 689\ \mathrm{kW} \approx 936\ \mathrm{ch} \approx 2{,}75 \times 340\ \mathrm{ch}}$$

### Q32
> [!INDICATION]
> Identifier la puissance de référence à laquelle s'applique le pourcentage donné.

#### Solution
$$\boxed{P_{m,boost} = 1{,}40 \times 340\ \mathrm{ch} = 476\ \mathrm{ch} \approx 350\ \mathrm{kW}}$$

### Q33
> [!INDICATION]
> Masse totale de N2O = 2 × 7300 g ; convertir en moles (M = 44 g/mol), diviser par le débit 0,5 mol/s.

#### Solution
$n = \frac{14600}{44} = 331{,}8$ mol ; $t = \frac{331{,}8}{0{,}5} \approx \boxed{664\ \mathrm{s} \approx 11\ \mathrm{min}}$

#### Compléments de cours — Partie III (thermodynamique du moteur thermique)

**Cycle de Beau de Rochas.** 2 isobares (admission/échappement, confondues), 2 adiabatiques réversibles, 2 isochores. Rendement $\eta = 1 - a^{1-\gamma}$ avec a = Vmax/Vmin (Q15–Q16). Un cycle = 2 tours de vilebrequin, donc durée τ = 2/fvilb (Q17).

**Premier principe en écoulement permanent.** Pour un système ouvert en régime permanent traversé par un débit ṁ : $\dot m\,[(h_s + e_{c,s} + e_{p,s}) - (h_e + e_{c,e} + e_{p,e})] = P_{th} + P_u$ (Q21). En négligeant ec et ep et avec $\Delta h=c_p\Delta T$ : $\dot m c_p(T_s - T_e) = P_{th} + P_u$ (Q22). Le moteur thermique reçoit la chaleur de combustion ($P_{th} = \dot m_{carb} pci$) et fournit la puissance mécanique ($P_m = -P_u$) : $P_m = \dot m[\frac{pci}{(pco)} - c_p\Delta T]$ (Q24).

**Alimentation en air.** $\dot m = \rho_{ad} C f_{vilb}/2$ (Q25) : le moteur se comporte comme une pompe volumique ; à régime fixé, la hausse de la masse volumique augmente le débit d'air et permet de brûler davantage de carburant. Le turbo récupère l'énergie des gaz d'échappement via la turbine pour entraîner le compresseur (Q27).

**Kit nitro.** La décomposition $\mathrm{N_2O\to N_2+\tfrac12 O_2}$ produit un mélange contenant 33 % de dioxygène (contre 20 % dans l'air). À quantité de gaz identique, le surplus de dioxygène permet de brûler davantage de carburant (Q28–Q31). La puissance théorique « full nitro » (≈ 936 ch) est énorme ; en pratique on limite le boost à +40 % (Q32) et la durée est limitée par la contenance des bouteilles (Q33).

## Partie IV — Le protoxyde d'azote : un gaz prétendument « fun » ?

Cette partie mêle structure de la molécule (Q34), thermochimie de la décomposition de NH4NO3 (Q35–Q36) et cinétique de la décomposition de N2O (Q37–Q44). **Rappels de cours** : règles de Lewis et formes mésomères (règle de l'octet, charges formelles) ; loi de Hess avec changements d'état (ΔfusH°/Tfus, ΔvapH°/Tvap) ; ΔrG° = ΔrH° − TΔrS°, K° = exp(−ΔrG°/RT) ; quotient réactionnel et loi de Le Chatelier ; cinétique d'ordre 1 : v = k[A], t1/2 = ln2/k ; loi d'Arrhenius k = A exp(−Ea/RT).

### Q34
> [!INDICATION]
> Compter les électrons de valence et répartir les liaisons sur le squelette N–N–O. Comparer les charges formelles et l'électronégativité des atomes terminaux.

#### Solution
**a)** La molécule $\mathrm{N_2O}$ possède $2\times5+6=16$ électrons de valence. Pour que les trois atomes aient chacun un octet, les huit doublets doivent comprendre quatre doublets liants. Le tableau donne les doublets non liants dans l'ordre N terminal, N central, O.

| Forme mésomère | Doublets non liants |
|---|---|
| 1. $\mathrm{N{\equiv}N^{+}{-}O^{-}}$ | 1, 0, 3 |
| 2. $\mathrm{N^{-}{=}N^{+}{=}O}$ | 2, 0, 2 |
| 3. $\mathrm{N^{2-}{-}N^{+}{\equiv}O^{+}}$ | 3, 0, 1 |

Les trois formes respectent donc l'octet. La troisième contribue très peu, car elle porte une charge $-2$ sur l'azote terminal et une charge positive sur l'oxygène.

La question semble compter comme troisième écriture la structure sans charges $\mathrm{N{\equiv}N{=}O}$ (doublets non liants 1, 0, 2). **Cette écriture est à exclure** car elle attribue dix électrons à l'azote central, élément de la deuxième période.

**b)** Les deux formes principales ont des poids différents. La forme 1 prédomine car elle place la charge négative sur l'oxygène, plus électronégatif que l'azote. Les deux formes suggèrent des dipôles de sens opposés. Leurs contributions inégales et l'absence de symétrie échangeant les extrémités font prévoir un **moment dipolaire non nul**. Ce raisonnement qualitatif ne permet pas d'en calculer la valeur.

### Q35
> [!INDICATION]
> a) À 520 K, NH4NO3 est liquide et H2O gazeux : écrire le cycle de Hess avec ΔfusH°(443 K) et ΔvapH°(373 K). Favorisée à haute ou basse température ?

> [!INDICATION]
> Pour chaque changement d'état à l'équilibre, relier la variation d'entropie à la chaleur latente molaire. Former ensuite le bilan de réaction en tenant compte des coefficients stœchiométriques.

#### Solution
**a)** À $520\ \mathrm{K}$, il faut tenir compte de la vaporisation de deux moles d'eau et de la fusion d'une mole de nitrate d'ammonium. Dans la loi de Hess, la correction de fusion se retranche puisque le nitrate est un réactif.

$$\Delta_r H^\circ = 2(-285{,}1+40{,}8) + 82{,}05 - (-365{,}6+5{,}86) = \boxed{-46{,}8\ \mathrm{kJ/mol}}$$

La réaction est exothermique. D'après la loi de Van 't Hoff,

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_r H^\circ}{RT^2}<0.$$

L'équilibre favorise donc davantage les produits **à basse température**, dans le domaine où le nitrate reste liquide et l'eau gazeuse. C'est la variation de $\Delta_r G^\circ/(RT)$ qui détermine celle de $K^\circ$.

**b)** À l'équilibre de changement d'état, $\Delta S^\circ=\Delta H^\circ/T$. Ainsi $S^\circ(NH_4NO_3,l) = 151{,}1 + \frac{5860}{443} = 164{,}3\ \mathrm{J\,K^{-1}mol^{-1}}$ ; $S^\circ(H_2O,g) = 69{,}91 + \frac{40800}{373} = 179{,}3\ \mathrm{J\,K^{-1}mol^{-1}}$.

**c)** $\Delta_r S^\circ = 2 \times 179{,}3 + 219{,}9 - 164{,}3 \simeq \boxed{+414\ \mathrm{J\,K^{-1}mol^{-1}}}$ (1 mol liquide → 3 mol gaz : le désordre augmente).

**d)** En prenant $T$ en kelvins,

$$\boxed{\Delta_r G^\circ(T)=\Delta_r H^\circ-T\Delta_r S^\circ\simeq(-46{,}8\times10^3-414\,T)\ \mathrm{J/mol}}$$

**e)** À $520\ \mathrm{K}$, on obtient $\Delta_r G^\circ\simeq -2{,}6217\times10^5\ \mathrm{J/mol}$. La relation $\ln K^\circ=-\Delta_r G^\circ/(RT)$ donne $\ln K^\circ\simeq 60{,}7$.

$$\boxed{K^\circ \approx e^{60{,}7} \approx 2\times10^{26}}$$

Comme $K^\circ\gg 1$, la décomposition est quasi totale à 520 K aux pressions usuelles.

### Q36
> [!INDICATION]
> Écrire les activités des espèces dans le quotient réactionnel. Quelles pressions partielles varient juste après chaque ajout ?

#### Solution
L'activité du nitrate liquide pur vaut 1. Pour les gaz parfaits, les activités s'expriment à l'aide des pressions partielles. À l'équilibre initial,

$$Q_r=\frac{p(\mathrm{N_2O})}{p^\circ}\left(\frac{p(\mathrm{H_2O})}{p^\circ}\right)^2=K^\circ(T).$$

**a)** À $T$ et $V$ fixés, seule $p(\mathrm{H_2O})$ augmente lors de l'ajout → Qr > K° → évolution dans le **sens indirect** (inhibition par la vapeur d'eau).

**b)** À P constante, l'inerte dilue : p(N2O) et p(H2O) diminuent → Qr < K° → évolution dans le **sens direct** (la décomposition est favorisée, comme une détente qui favorise le côté à 3 mol de gaz).

### Q37
> [!INDICATION]
> Bilan de matière à t : n(t), n1−n(t), (n1−n(t))/2. Nombre total de moles, puis loi des gaz parfaits.

#### Solution
La quantité consommée $n_1-n(t)$ donne autant de diazote et moitié moins de dioxygène. Ainsi $n_{tot}=n(t)+\tfrac32(n_1-n(t))$. En utilisant $P(t)=n_{tot}RT/V$ et $P_1=n_1RT/V$, on obtient

$$\boxed{P(t)-\frac{3}{2}P_1=-\frac{n(t)\,RT}{2V}}$$

### Q38
> [!INDICATION]
> Dériver la relation de Q37 par rapport au temps et faire apparaître v = −(1/V)dn/dt.

#### Solution
À température et volume constants, la dérivation de Q37 donne $\mathrm dP/\mathrm dt=-(RT/2V)\,\mathrm dn/\mathrm dt$. Comme $v=-(1/V)\,\mathrm dn/\mathrm dt$, il vient

$$\boxed{v = \frac{2}{RT}\frac{dP}{dt}}$$

### Q39
> [!INDICATION]
> Ordre 1 : v = k n(t)/V. Exprimer n(t) en fonction de P(t) (Q37) et réarranger sous la forme demandée.

#### Solution
La loi d'ordre 1 donne $v=k\,n(t)/V$. D'après Q37, $n(t)/V=(3P_1-2P)/(RT)$. En identifiant avec la vitesse de Q38, on obtient

$$\frac{2}{RT}\frac{\mathrm dP}{\mathrm dt}=k\,\frac{3P_1-2P}{RT}$$

$$\boxed{\frac{dP}{dt} + kP = \frac{3}{2}\,kP_1}$$

### Q40
> [!INDICATION]
> Chercher une solution constante de l'équation de Q39, puis utiliser la pression initiale pour déterminer l'amplitude du terme transitoire.

#### Solution
L'équation de Q39 admet les solutions $P(t)=3P_1/2+A e^{-kt}$. La condition $P(0)=P_1$ fixe $A=-P_1/2$.

$$\boxed{P(t) = \frac{P_1}{2}\left(3 - e^{-kt}\right)}$$

Courbe croissante concave partant de $P_1$ à $t=0$, asymptote horizontale $P = \frac{3}{2}P_1$.

### Q41
> [!INDICATION]
> Exprimer l'ordonnée de la figure 7 en fonction du temps à l'aide de Q40. Choisir deux points éloignés pour lire la pente.

#### Solution
D'après Q40, $3-2P/P_1=e^{-kt}$, donc $\ln(3-2P/P_1)=-kt$. La droite de la figure 7 passe par l'origine et son ordonnée à $90\ \mathrm{s}$ vaut environ $-0{,}99$. Sa pente est $-k$. On retrouve cette valeur à l'aide du tableau.

Entre t = 0 et t = 90 s (P/P1 = 1,314) : $\ln(3 - 2{,}628) = \ln(0{,}372) = -0{,}989$, donc :

$$\boxed{k = \frac{0{,}989}{90} \approx 1{,}1\times10^{-2}\ \mathrm{s^{-1}}}$$

### Q42
> [!INDICATION]
> t1/2 = ln2/k pour un ordre 1.

#### Solution
$$t_{1/2} = \frac{0{,}693}{1{,}1\times10^{-2}} \approx \boxed{63\ \mathrm{s}}$$

### Q43
> [!INDICATION]
> Former le rapport des constantes de vitesse aux deux températures pour éliminer le facteur préexponentiel.

#### Solution
La loi d'Arrhenius s'écrit $k(T)=A\exp[-E_a/(RT)]$. En supposant $A$ et $E_a$ constants dans cet intervalle de température,

$$\frac{k(1200)}{k(873)} = \exp\!\left[\frac{280\times10^3}{8{,}31}\left(\frac{1}{873}-\frac{1}{1200}\right)\right] \simeq e^{10{,}517} \approx 3{,}7\times10^4$$

Le temps de demi-réaction étant inversement proportionnel à $k$, il est divisé par ce facteur.

$$t_{1/2}(1200\ \mathrm{K}) = \frac{63}{3{,}7\times10^4} \approx \boxed{1{,}7\ \mathrm{ms}}$$

### Q44
> [!INDICATION]
> Comparer t1/2(1200 K) à la durée de la compression (quelques dizaines de ms).

#### Solution
À $1\,200\ \mathrm{K}$, le temps de demi-réaction de $1{,}7\ \mathrm{ms}$ est court devant les quelques dizaines de millisecondes de la compression. Le protoxyde peut donc libérer rapidement du dioxygène et permettre la combustion de davantage de carburant. Toutefois, cette température n'est atteinte qu'en fin de compression. Sans connaître l'évolution de la température, on ne peut pas affirmer que la décomposition est alors totale.

#### Compléments de cours — Partie IV (thermochimie et cinétique)

**Formes mésomères de N2O.** 16 électrons de valence, squelette linéaire N–N–O. La forme $\mathrm{N{\equiv}N^{+}{-}O^{-}}$ prédomine (charge − sur l'atome le plus électronégatif) ; l’écriture « sans charges » $\mathrm{N{\equiv}N{=}O}$ viole l'octet sur le N central (10 électrons) et est exclue. Molécule linéaire mais polaire (moment dipolaire faible).

**Thermochimie avec changements d'état.** Dans les hypothèses de Q35, on corrige l'enthalpie de réaction à 298 K en ajoutant les enthalpies de changement d'état des produits et en retranchant celles des réactifs, avec leurs coefficients stœchiométriques. Pour la fusion, $S^\circ(l)=S^\circ(s)+\Delta_{\mathrm{fus}}H^\circ/T_{\mathrm{fus}}$. Ici, $K^\circ(520\ \mathrm K)\approx 2\times10^{26}$, d'où une réaction quasi totale.

**Cinétique d'ordre 1 suivie par pression.** Pour N2O → N2 + ½O2 en réacteur fermé isotherme à volume constant, $P(t)=P_1(3-e^{-kt})/2$ (Q37–Q40) : la pression finale vaut 3P1/2 (3 mol de gaz pour 2 mol de réactif). ln(3 − 2P/P1) = −kt (Q41) : droite de pente −k. Loi d'Arrhenius (Q43) : k varie de plusieurs ordres de grandeur entre 873 K et 1200 K, d'où t1/2 ≈ 63 s puis ≈ 1,7 ms.

## Partie V — Du « cash » en pierres précieuses modifiées

Dernière partie, courte et progressive : puits de potentiel infini (Q45), niveaux d'énergie (Q46), couleur absorbée/transmise (Q47). **Rappels de cours** : état stationnaire $\psi = \phi(x)e^{-jEt/\hbar}$ ; équation de Schrödinger indépendante du temps $-\frac{\hbar^2}{2m}\phi'' + V\phi = E\phi$ ; puits infini [0, a] : $\phi(0) = \phi(a) = 0$, $E_n = n^2h^2/(8ma^2)$ ; énergie d'un photon $hc/\lambda$ ; la couleur transmise est la complémentaire de la couleur absorbée (roue des couleurs).

### Q45
> [!INDICATION]
> Séparer la dépendance temporelle de la partie spatiale. Qu'imposent les parois du puits à la fonction d'onde ?

#### Solution
**a)** $\psi(x,t) = \phi(x)\exp(-jEt/\hbar)$.

**b)** En reportant cette forme dans l'équation de Schrödinger et en simplifiant par l'exponentielle, on trouve $-\frac{\hbar^2}{2m}\phi''+V\phi=E\phi$. Dans le puits, $V=0$, donc $\phi''+\frac{2mE}{\hbar^2}\phi=0$.

**c)** Les parois infinies imposent $\phi(0)=\phi(a)=0$. Pour $E=0$, une solution affine qui s'annule aux deux extrémités est nulle.

Pour $E<0$, la condition en $0$ impose $\phi(x)=A\sinh(\sqrt{-2mE}\,x/\hbar)$ et celle en $a$ impose $A=0$. Ces solutions nulles ne décrivent aucun état physique.

Pour $E>0$, en posant $k=\sqrt{2mE}/\hbar$, on obtient

$$\phi(x)=A\sin(kx)+B\cos(kx).$$

La condition à l'origine donne $B=0$. Comme $A\ne 0$, celle en $a$ donne $\sin(ka)=0$, soit $ka=n\pi$ avec $n$ entier strictement positif. L'énergie est donc **quantifiée**.

$$\boxed{E_n = \frac{n^2\pi^2\hbar^2}{2ma^2} = \frac{n^2h^2}{8ma^2}}$$

### Q46
> [!INDICATION]
> Identifier les deux plus petits entiers admis en Q45. Comment l'énergie d'un niveau donné varie-t-elle avec la largeur du puits ?

#### Solution
**a)** Pour $n=1$ puis $n=2$, on trouve

$$\begin{aligned}
E_1&=\frac{\pi^2\hbar^2}{2ma^2},\\
E_2&=\frac{4\pi^2\hbar^2}{2ma^2}=4E_1.
\end{aligned}$$

Les valeurs fournies pour $a=0{,}633\ \mathrm{nm}$, $E_1=0{,}931\ \mathrm{eV}$ et $E_2=3{,}74\ \mathrm{eV}$, présentent un léger écart avec le modèle. En effet, $4\times 0{,}931=3{,}724$ et les constantes de la dernière page donnent $E_1\simeq 0{,}941\ \mathrm{eV}$ et $E_2\simeq 3{,}76\ \mathrm{eV}$. On conserve les deux valeurs fournies pour l'application numérique.

**b)** Puisque $E_n$ est proportionnel à $1/a^2$, l'élargissement à $a'=2^{1/3}a$ donne $E'_n=E_n/2^{2/3}$. En appliquant ce facteur à chaque valeur de l'énoncé, on obtient

$$\boxed{E'_1 \approx 0{,}586\ \mathrm{eV}, \qquad E'_2 \approx 2{,}36\ \mathrm{eV}}$$

### Q47
> [!INDICATION]
> Relier l'énergie du photon absorbé à l'écart des niveaux du puits élargi. Lire ensuite la couleur diamétralement opposée sur la figure 8.

#### Solution
Pour la transition du niveau fondamental vers le premier niveau excité, le photon absorbé doit fournir l'énergie

$$\Delta E=E'_2-E'_1=\frac{3{,}74-0{,}931}{2^{2/3}}\ \mathrm{eV}\simeq 1{,}77\ \mathrm{eV}$$

$$\lambda=\frac{hc}{\Delta E}\simeq\frac{6{,}63\times10^{-34}\times3{,}00\times10^8}{1{,}76956\times1{,}60\times10^{-19}}\ \mathrm{m}\simeq 703\ \mathrm{nm}$$

$$\boxed{\lambda \approx 703\ \mathrm{nm}\ \text{(rouge absorbé)} \Rightarrow \text{transmission verte}}$$

Cette longueur d'onde se trouve dans le secteur rouge de la figure 8, en face du vert. Le cristal traité a donc l'aspect **vert** d'une émeraude.

#### Compléments de cours — Partie V (puits infini et couleur)

**Particule dans un puits infini.** États stationnaires $\psi_n(x,t) = \sqrt{2/a}\sin(n\pi x/a)\,e^{-jE_n t/\hbar}$ ; énergies quantifiées $E_n = n^2h^2/(8ma^2)$ (Q45–Q46). **Élargir le puits** de $a$ à $a'=2^{1/3}a$ divise chaque énergie par $2^{2/3}$. Avec les valeurs fournies, la transition fondamentale passe de 2,81 eV (443 nm, indigo selon la figure 8) à 1,77 eV (703 nm, rouge).

**Couleur d'un cristal.** La lumière blanche transmise est le blanc moins la lumière absorbée : la couleur perçue est la **complémentaire** de la couleur absorbée (roue des couleurs, figure 8). Absorption dans le rouge (703 nm) → cristal vert (Q47) : c'est l'effet du traitement thermique sur la pierre.

## Bilan

**Méthodes à retenir**

- **Mécanique du solide avec frottement** (Partie I) : bilan des actions ; PFD ; théorème de la puissance cinétique (en roulement sans glissement, les contacts ne travaillent pas) ; loi du moment cinétique scalaire sur chaque roue (pivot parfait, régime permanent) ; les actions internes (couple moteur) n'apparaissent pas dans le bilan des moments extérieurs de la voiture ; condition suffisante d'adhérence $|T| < fN$ appliquée à la roue motrice, avec le transfert de charge $N_1-N_2=(T_1+T_2)h/b$. Résultats-clés : $P_m = 450$ kW ≈ 611 ch, $\Gamma_m = 4500$ N·m, $m_{0\max} \approx 3{,}2$ t (traction, échec) contre $m'_{0\max} \approx 4{,}6$ t (propulsion, succès).
- **Ondes et Doppler** (Partie II) : Maxwell-Faraday + transformation (σ) des champs dans le référentiel du miroir mobile ; continuité de E tangentiel sur le conducteur parfait → $f_2/f_1 = (c-V)/(c+V)$, $\Delta f \approx -2f_1V/c$ ; radar ULB : portée $c/(2f_r)$, Shannon, $\delta f = f_s/N$. Résultats-clés : V ≈ 112 km/h, portée 300 m, $f_{s\min} \approx 16{,}1$ kHz, $\delta V \approx 3{,}5$ km/h.
- **Thermochimie du moteur** (Partie III) : cycle de Beau de Rochas $\eta = 1 - a^{1-\gamma}$ ; premier principe en écoulement permanent ; $P_m = \dot m[\frac{pci}{(pco)} - c_p\Delta T]$ ; $\dot m = \rho_{ad}Cf_{vilb}/2$ ; le turbo augmente ρad (débit × 2,2, puissance × 3) en récupérant l'énergie de l'échappement ; le N2O apporte un comburant à 33 % de O2. Résultats-clés : η ≈ 46 %, nair ≈ 1,66 mol/s et P ≈ 108 ch (atmo), 340 ch (turbo), 936 ch (full nitro théorique), 476 ch (boost limité), autonomie ≈ 11 min.
- **Chimie de N2O** (Partie IV) : formes mésomères (octet) et polarité ; Hess avec changements d'état ; K° = exp(−ΔrG°/RT) ; déplacements d'équilibre via Qr ; ordre 1 suivi par P(t), Arrhenius. Résultats-clés : ΔrH° = −46,8 kJ/mol, ΔrS° = +414 J/K/mol, K°(520 K) ≈ 2×10²⁶, k(873 K) ≈ 1,1×10⁻² s⁻¹, t1/2 : 63 s à 873 K, 1,7 ms à 1200 K.
- **Mécanique quantique** (Partie V) : puits infini, $E_n = n^2h^2/(8ma^2)$ ; élargissement du puits → énergies divisées par $2^{2/3}$ ; absorption à 703 nm (rouge) → transmission verte.

**Pré-requis à revoir** : lois de Coulomb et théorèmes de la mécanique du solide ; équations de Maxwell et ondes planes ; changement de référentiel à V << c ; cycle de Beau de Rochas et premier principe en écoulement permanent ; thermochimie (Hess, entropie, constante d'équilibre) ; cinétique formelle et loi d'Arrhenius ; équation de Schrödinger et puits infini.

**Questions classiques transposables à d'autres sujets** : Q3 (bilan de puissance en roulement sans glissement), Q4–Q5 (roue motrice/folle), Q7–Q8 (masse maximale tractable, traction vs propulsion), Q11 (Doppler sur miroir mobile), Q13 (radar à impulsions, Shannon, FFT), Q16 (rendement de Beau de Rochas), Q24–Q26 (puissance d'un moteur atmosphérique), Q35 (Hess avec changements d'état), Q39–Q41 (ordre 1 suivi par pression), Q43 (Arrhenius), Q45–Q47 (puits infini et couleur).

**Grandeurs numériques de référence du sujet** (à contrôler dans vos calculs) :

- Partie I : $P_m = 450$ kW ≈ 611 ch (≈ 306 ch par voiture) ; $\Gamma_m = 4500$ N·m ; $N_1 \approx 18{,}3$ kN, $N_2 \approx 11{,}7$ kN ; $m_{0\max} \approx 3{,}2$ t (traction) ; $m'_{0\max} \approx 4{,}6$ t (propulsion) ;
- Partie II : $f_2/f_1 = (c-V)/(c+V)$ ; Δf = −5,0 kHz → V ≈ 112 km/h ; portée 300 m ; $f_{s\min} \approx 16{,}1$ kHz ; $\delta V \approx 0{,}97$ m/s ≈ 3,5 km/h ;
- Partie III : η ≈ 46 % ; τ = 50 ms ; (pco)air ≈ 15,9 ; pci ≈ 44 MJ/kg ; ρad ≈ 1,20 kg/m³ ; nair ≈ 1,66 mol/s ; Pmatmo ≈ 80 kW ≈ 108 ch ; Pmturbo = 340 ch ; (pco)N2O ≈ 9,65 ; full nitro ≈ 936 ch ; boost 476 ch ; durée du boost ≈ 11 min ;
- Partie IV : ΔrH° = −46,8 kJ/mol ; ΔrS° = +414 J·K⁻¹·mol⁻¹ ; K°(520 K) ≈ 2×10²⁶ ; k(873 K) ≈ 1,1×10⁻² s⁻¹ ; t1/2 = 63 s (873 K) et ≈ 1,7 ms (1200 K) ;
- Partie V : E1 = 0,931 eV, E2 = 3,74 eV ; E'1 ≈ 0,586 eV, E'2 ≈ 2,36 eV ; λ absorbée ≈ 703 nm (rouge) → vert transmis.
