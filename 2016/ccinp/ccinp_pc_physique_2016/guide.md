# CCINP PC — Physique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2016 (mercredi 4 mai 2016, 8 h–12 h, 4 h, calculatrices autorisées). L'énoncé comporte **deux problèmes indépendants**, de poids respectifs ≈ 45 % (problème A) et 55 % (problème B), soit **48 questions**.

**Problème A — Le haut-parleur électrodynamique (Q1–Q20)**. On y modélise le couplage électromécanique d'un haut-parleur : équation électrique de la bobine avec f.é.m. de déplacement $e = Blv$ (A.1), puis régime sinusoïdal forcé et impédance $Z(\omega)$ vue comme la somme d'une impédance propre $Z_e = R + jL\omega$ et d'une impédance motionnelle $Z_m$ (A.2), enfin bilans de puissance et rendement (A.3). Notions mobilisées : force de Laplace, loi de Faraday, PFD d'un solide en translation, formalisme complexe et impédances, bilan de puissance en régime périodique.

**Problème B — Radioactivité α (Q21–Q48)**. Après des généralités (B.1), on estime la probabilité de désintégration α par le modèle de Gamov : effet tunnel à travers la barrière de Coulomb, coefficient de transmission $P$, fréquence d'impacts $f$ et constante radioactive $\lambda = fP$ appliquées au polonium 210 (B.2), complété par un modèle de barrière rectangulaire résolu par l'équation de Schrödinger 1D (B.2.5). On calcule ensuite l'énergie cinétique de la particule α par conservation de l'énergie et de la quantité de mouvement (B.3), puis on discute radioprotection : portée, règle de Bragg, loi de décroissance, activité massique, émission thermique (B.4). Notions mobilisées : interaction forte et interaction de Coulomb, effet tunnel et WKB, équation de Schrödinger stationnaire 1D, courants de probabilité, lois de conservation en physique nucléaire, radioactivité.

**Difficulté et gestion du temps** : 4 h pour 48 questions, moins de 5 minutes par question en moyenne. Les questions de calcul direct (Q9, Q12, Q23, Q28–Q31, Q36, Q40, Q43, Q45) rapportent vite des points ; les questions de discours (Q20, Q41, Q46, Q47, Q48) demandent des phrases courtes et argumentées. Ne pas bloquer sur une lecture de courbe (figures 4, 6, 12) : la méthode et la valeur déductible suffisent. **Questions abordables à ne pas manquer** : Q1–Q5 (modélisation), Q9 (valeurs de $C_m$, $L_m$, $R_m$), Q12 ($f_0 = 89$ Hz), Q16–Q17 (rendement), Q23 (eV), Q28–Q31 (Gamov), Q37–Q40 (énergie de l'α), Q44–Q45 (décroissance).

**Limite de la source** : extraction textuelle sans OCR des figures ; pour les questions appuyées sur les courbes (figures 4, 6, 12), la méthode est donnée et les valeurs déductibles du texte sont indiquées, la limite étant signalée dans la revue.

## Problème A — Le haut-parleur électrodynamique

Données : $B = 1{,}05$ T, $l = 3{,}81$ m, $m = 4{,}0$ g, puis $k = 1\,250$ N·m⁻¹ et $\lambda = 1{,}0$ kg·s⁻¹.

**Rappel de cours — couplage électromécanique.** Force de Laplace sur un élément de conducteur : $\mathrm{d}\vec{F} = i\,\mathrm{d}\vec{l}\wedge\vec{B}$. Loi de Faraday : f.é.m. induite $e = -\mathrm{d}\Phi/\mathrm{d}t$ ; pour une bobine se déplaçant dans un champ radial, le flux coupé vaut $\mathrm{d}\Phi = Bl\,\mathrm{d}z$ (loi de « flux coupé »). PFD sur l'équipage mobile de masse $m$ : $m\,\mathrm{d}\vec{v}/\mathrm{d}t = \sum\vec{F}$.

**A.1 — Étude temporelle du fonctionnement**

### Q1 (A.1.1)
> [!INDICATION]
> Un convertisseur change une forme d'énergie en une autre : ici laquelle vers laquelle, et via quelle force ?

> [!INDICATION]
> Penser aussi à la réversibilité : que se passe-t-il quand la bobine bouge dans le champ de l'entrefer ?

#### Solution
Le haut-parleur est un **convertisseur électromécanique** : il convertit l'énergie électrique reçue à ses bornes (tension $u$, courant $i$) en énergie mécanique de l'équipage mobile (déplacement $z$, vitesse $v$) grâce à la **force de Laplace** exercée sur la bobine parcourue par $i$ dans le champ $\vec{B}$ de l'entrefer. Le couplage est **réversible** : le déplacement de la bobine dans $\vec{B}$ y engendre une f.é.m. induite $e = Blv$ (loi de Faraday). L'énergie mécanique est ensuite transmise à l'air sous forme d'onde acoustique.

### Q2 (A.1.2.1)
> [!INDICATION]
> La bobine se déplace dans un champ magnétique : quel phénomène apparaît aux bornes d'un circuit dont le flux magnétique varie ?

> [!INDICATION]
> Justification microscopic : les porteurs de charge du fil ont une vitesse d'entraînement dans $\vec{B}$ ; quelle force subissent-ils (Lorentz) ? Exprimer le flux coupé $\Phi = Bl\,z$ et dériver.

#### Solution
La bobine se déplace à la vitesse d'entraînement $\vec{v} = v\,\vec{u_z}$ dans le champ magnétique radial $\vec{B} = B\,\vec{u_r}$. Chaque porteur de charge $q$ du conducteur subit la force de Lorentz $q\,\vec{v}\wedge\vec{B}$, qui développe le long du fil une f.é.m. de déplacement. Par la loi de Faraday, c'est la variation du flux magnétique coupé par la bobine qui intervient : $\Phi = Bl\,z$, donc $e = -\mathrm{d}\Phi/\mathrm{d}t$. Avec les conventions de la figure 2, on pose :
$$e(t) = B\,l\,v(t)$$

### Q3 (A.1.2.2)
> [!INDICATION]
> Écrire la loi des mailles sur le schéma série R, L, e (figure 2) : chaque élément contribue par sa tension.

> [!INDICATION]
> Le signe du terme en $e$ dépend de l'orientation de sa flèche ; la cohérence énergétique (et les valeurs de A.2.4) fixe $u = Ri + L\,\mathrm{d}i/\mathrm{d}t - e$. Nommer chaque terme.

#### Solution
Loi des mailles sur le schéma de la figure 2 :
$$u(t) = R\,i(t) + L\,\frac{\mathrm{d}i(t)}{\mathrm{d}t} - e(t)$$
- $R\,i$ : tension aux bornes de la résistance de la bobine (pertes par effet Joule) ;
- $L\,\mathrm{d}i/\mathrm{d}t$ : f.é.m. d'auto-induction (tension aux bornes de l'inductance) ;
- $-e$ : f.é.m. induite par le déplacement de la bobine dans l'entrefer, terme de couplage électromécanique ($e = Blv$).

> [!PIEGE]
> Le signe devant $e$ dépend de l'orientation de la flèche sur le schéma ; c'est la conservation de l'énergie (la partie réelle de l'impédance motionnelle doit être positive, Q9) qui tranche.

### Q4 (A.1.3)
> [!INDICATION]
> Écrire la force de Laplace élémentaire $\mathrm{d}\vec{F} = i\,\mathrm{d}\vec{l}\wedge\vec{B}$, puis utiliser la base cylindrique de la figure 3 ($\vec{u_\theta}\wedge\vec{u_r} = -\vec{u_z}$).

#### Solution
Force élémentaire de Laplace :
$$\mathrm{d}\vec{F}_L = i(t)\,\mathrm{d}\vec{l}\wedge\vec{B}$$
Avec $\mathrm{d}\vec{l} = \mathrm{d}l\,\vec{u_\theta}$ et $\vec{B} = B\,\vec{u_r}$ :
$$\mathrm{d}\vec{F}_L = -\,i(t)\,B\,\mathrm{d}l\,\vec{u_z}$$
Sur tout le bobinage (longueur totale $l$), toutes les contributions s'ajoutent selon $-\vec{u_z}$ :
$$\vec{F}_L = -\,i(t)\,l\,B\,\vec{u_z}$$

### Q5 (A.1.4)
> [!INDICATION]
> Identifier chaque terme du PFD : force électromagnétique, force de rappel élastique (suspensions = ressort de raideur $k$), frottement fluide (proportionnel à $v$).

> [!INDICATION]
> Avec $v = \dot{z}$ et $\vec{v} = v\vec{u_z}$, réécrire le PFD sous la forme d'une équation différentielle en $z(t)$.

#### Solution
Interprétation des termes du PFD $m\,\mathrm{d}v/\mathrm{d}t = -ilB\,\vec{u_z} - kz\,\vec{u_z} - \lambda\vec{v}$ :
- $-ilB\,\vec{u_z}$ : **force de Laplace** (force motrice électromagnétique) ;
- $-kz\,\vec{u_z}$ : **force de rappel élastique** des suspensions (spider + suspension périphérique), de raideur $k$ ;
- $-\lambda\vec{v}$ : **force de frottement fluide visqueux**, proportionnelle à la vitesse.

Équation mécanique (avec $v = \dot{z}$) :
$$m\,\ddot{z} + \lambda\,\dot{z} + k\,z = -\,B\,l\,i(t)$$

> [!METHODE]
> Toujours écrire le PFD sous la forme $m\ddot{z} + \lambda\dot{z} + kz = \text{excitation}$, qui fait apparaître l'oscillateur (masse, amortissement, raideur) et son excitation électromagnétique.

**A.2 — Régime sinusoïdal forcé**

**Rappel de cours.** En notation complexe, à $a(t) = A_m\cos(\omega t + \phi)$ on associe $\underline{a} = A_m e^{j(\omega t+\phi)}$ (la grandeur réelle est la partie réelle) ; la dérivation devient une multiplication par $j\omega$. Impédance : $Z = \underline{u}/\underline{i}$, $Z = R + jL\omega$ pour une bobine, admittance $Y = 1/Z$ ; un parallèle d'impédances a pour admittance la somme des admittances.

### Q6 (A.2.1)
> [!INDICATION]
> Passer les deux équations (électrique et mécanique) en complexe : remplacer $\mathrm{d}/\mathrm{d}t$ par $j\omega$ et utiliser $e = Blv$, $v = j\omega z$.

#### Solution
En notation complexe :
$$u = (R + jL\omega)\,i - B\,l\,v$$
$$\left(\lambda + j\left(m\omega - \frac{k}{\omega}\right)\right)v = -\,B\,l\,i$$
ou, avec $v = j\omega z$ :
$$\left(k - m\omega^2 + j\lambda\omega\right)z = -\,B\,l\,i$$

### Q7 (A.2.2)
> [!INDICATION]
> Éliminer $v$ entre l'équation mécanique et l'équation électrique, puis former $Z = u/i$.

#### Solution
De l'équation mécanique : $v = -Bl\,i/(\lambda + j(m\omega - k/\omega))$. En reportant dans l'électrique :
$$Z(\omega) = \frac{u}{i} = R + jL\omega + \frac{(Bl)^2}{\lambda + j\left(m\omega - \dfrac{k}{\omega}\right)}$$

### Q8 (A.2.3)
> [!INDICATION]
> Mettre $Z$ sous la forme $Z = Z_e + Z_m$ : identifier le terme purement électrique et le terme contenant $B$, $l$, $m$, $k$, $\lambda$.

#### Solution
Par identification avec $Z = Z_e + Z_m$ (mise en série) :
$$Z_e(\omega) = R + jL\omega$$
(impédance propre, partie purement électrique)
$$Z_m(\omega) = \frac{(Bl)^2}{\lambda + j\left(m\omega - \dfrac{k}{\omega}\right)}$$
(impédance motionnelle, partie purement mécanique, qui traduit le couplage via le facteur de force $Bl$).

### Q9 (A.2.4)
> [!INDICATION]
> $Y_m = 1/Z_m$ : diviser numérateur et dénominateur par $(Bl)^2$ et faire apparaître $jC_m\omega + 1/(jL_m\omega) + 1/R_m$.

> [!INDICATION]
> Identifier terme à terme : $jC_m\omega$ vient du terme en $m\omega$, $1/(jL_m\omega)$ du terme en $k/\omega$, $1/R_m$ du terme en $\lambda$. Calculer $Bl$ puis les trois valeurs.

#### Solution
$$Y_m(\omega) = \frac{1}{Z_m(\omega)} = \frac{\lambda + j\left(m\omega - \dfrac{k}{\omega}\right)}{(Bl)^2}$$
soit
$$Y_m(\omega) = j\,C_m\,\omega + \frac{1}{j\,L_m\,\omega} + \frac{1}{R_m}$$
avec
$$C_m = \frac{m}{(Bl)^2}, \qquad L_m = \frac{(Bl)^2}{k}, \qquad R_m = \frac{(Bl)^2}{\lambda}$$
Application numérique : $Bl = 1{,}05\times3{,}81 = 4{,}00$ et $(Bl)^2 = 16{,}0$, donc :
$$C_m = \frac{4{,}0\times10^{-3}}{16{,}0} = 2{,}5\times10^{-4}\ \text{F}$$
$$L_m = \frac{16{,}0}{1\,250} = 12{,}8\times10^{-3}\ \text{H} = 12{,}8\ \text{mH}$$
$$R_m = \frac{16{,}0}{1{,}0} = 16\ \Omega$$
Valeurs conformes à celles données dans l'énoncé.

> [!METHODE]
> Analogie mécanique → électrique : masse ↔ capacité ($C_m = m/(Bl)^2$), raideur ↔ inductance inverse ($L_m = (Bl)^2/k$), frottement ↔ résistance ($R_m = (Bl)^2/\lambda$) ; le facteur $Bl$ joue le rôle de constante de couplage (comme $k$ dans un transformateur gyrateur).

### Q10 (A.2.5)
> [!INDICATION]
> $Y_m$ est une somme d'admittances : c'est un parallèle. Assembler R, L en série avec ce parallèle.

#### Solution
Schéma équivalent : la résistance $R$ et l'inductance $L$ en série, le tout en série avec le dipôle formé de $C_m$, $L_m$ et $R_m$ **en parallèle** :

```text
          R       L
   ┌───/\/\/────(((────┬────┬────┐
   │                   │    │    │
  (u)                 C_m  L_m  R_m    → i(t)
   │                   │    │    │
   └───────────────────┴────┴────┘
```

### Q11 (A.2.6)
> [!INDICATION]
> Mettre $Z_m$ sous forme canonique : diviser par $\lambda$ et utiliser $R_mC_m = m/\lambda$ et $R_m/L_m = k/\lambda$.

> [!INDICATION]
> Prendre la partie réelle de $Z_m = R_m/(1+jx)$ : c'est $R_m/(1+x^2)$ ; conclure pour $R_T = R + \mathrm{Re}(Z_m)$.

#### Solution
On a $\lambda + j(m\omega - k/\omega) = \lambda\left[1 + jR_m\left(C_m\omega - \dfrac{1}{L_m\omega}\right)\right]$ et $(Bl)^2/\lambda = R_m$, donc :
$$Z_m = \frac{R_m}{1 + jR_m\left(C_m\omega - \dfrac{1}{L_m\omega}\right)}$$
Sa partie réelle est :
$$\mathrm{Re}(Z_m) = \frac{R_m}{1 + R_m^2\left(C_m\omega - \dfrac{1}{L_m\omega}\right)^2}$$
d'où :
$$R_T = R + \frac{R_m}{1 + R_m^2\left(C_m\,\omega - \dfrac{1}{L_m\,\omega}\right)^2}$$

### Q12 (A.2.7)
> [!INDICATION]
> Sur la figure 4, hors résonance ($\omega\to0$ ou $\omega\to\infty$) le terme motionnel s'annule : lire l'asymptote $R_T = R$.

> [!INDICATION]
> La résonance a lieu quand $C_m\omega_0 = 1/(L_m\omega_0)$ ; utiliser $L_mC_m = m/k$ pour retrouver $\omega_0 = \sqrt{k/m}$, puis $f_0 = \omega_0/2\pi$. Vérifier le pic $R + R_m$ sur la courbe.

#### Solution
Hors résonance ($\omega\to 0$ ou $\omega\to\infty$), le terme motionnel tend vers 0 : la courbe de la figure 4 admet pour asymptote $R_T = R$, lu sur l'axe des ordonnées :
$$\boxed{R = 8\ \Omega}$$
La résonance a lieu quand $C_m\omega_0 = 1/(L_m\omega_0)$, soit $L_mC_m\omega_0^2 = 1$. Comme $L_mC_m = m/k$, on retrouve la condition $m\omega_0^2 = k$ :
$$\omega_0 = \sqrt{\frac{k}{m}} = \sqrt{\frac{1\,250}{4{,}0\times10^{-3}}} \approx 559\ \text{rad·s}^{-1}$$
$$f_0 = \frac{\omega_0}{2\pi} \approx 89\ \text{Hz}$$
Cohérence : au pic de la figure 4 ($\omega \approx 560$ rad·s⁻¹), $R_T = R + R_m = 8 + 16 = 24\ \Omega$, ce qui correspond au maximum de la courbe.

> [!PIEGE]
> Ne pas confondre la résonance électrique (qui aurait lieu si $L$ et $C_m$ résonnaient seules) et la résonance électromécanique $m\omega_0^2 = k$ : c'est la partie mécanique qui fixe $f_0$ ici.

**A.3 — Étude énergétique**

**Rappel de cours.** Bilan de puissance : multiplier l'équation électrique par $i$, l'équation mécanique par $v$. En régime périodique, la valeur moyenne d'une dérivée de fonction périodique est nulle ; pour des grandeurs sinusoïdales, $\langle u\,i\rangle = \mathrm{Re}(Z)\,I_{eff}^2$. Rendement $\eta = P_{utile}/P_{fournie}$.

### Q13 (A.3.1)
> [!INDICATION]
> Multiplier la loi des mailles par $i(t)$ et identifier $\frac{\mathrm{d}}{\mathrm{d}t}(\frac{1}{2}Li^2)$, $Ri^2$ et le terme restant $-ei$.

#### Solution
En multipliant la loi des mailles par $i$ :
$$u\,i = \frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{1}{2}L i^2\right) + R\,i^2 - e\,i$$
soit
$$u(t)\,i(t) = \frac{\mathrm{d}E_{magn}}{\mathrm{d}t} + P_J + P_L$$
avec
$$E_{magn} = \frac{1}{2}L\,i^2, \qquad P_J = R\,i^2, \qquad P_L = -\,e\,i = -\,B\,l\,v\,i$$
$P_L$ est la **puissance de la force de Laplace** cédée à l'équipage mobile. Interprétation : la puissance fournie par la source se répartit entre stockage magnétique, pertes Joule dans la bobine et transfert vers la partie mécanique.

### Q14 (A.3.2)
> [!INDICATION]
> Projeter le PFD sur la vitesse (multiplier par $v$) : faire apparaître $\frac{\mathrm{d}}{\mathrm{d}t}(\frac{1}{2}mv^2)$, $\frac{\mathrm{d}}{\mathrm{d}t}(\frac{1}{2}kz^2)$, la puissance dissipée $\lambda v^2$ et la puissance de la force de Laplace.

#### Solution
En multipliant le PFD par $v$ :
$$\frac{\mathrm{d}}{\mathrm{d}t}\left(\frac{1}{2}m v^2\right) = -\,B\,l\,v\,i - k\,z\,\dot{z} - \lambda v^2$$
soit
$$\frac{\mathrm{d}E_c}{\mathrm{d}t} + \lambda\,v^2 + \frac{\mathrm{d}E_{pe}}{\mathrm{d}t} = P_A$$
avec
$$E_c = \frac{1}{2}m\,v^2, \qquad E_{pe} = \frac{1}{2}k\,z^2, \qquad P_A = -\,B\,l\,i\,v = -\,e\,i$$
$P_A$ : puissance de la force de Laplace reçue par l'équipage mobile ; $\lambda v^2$ : puissance dissipée par le frottement fluide.

### Q15 (A.3.3)
> [!INDICATION]
> Combiner Q13 et Q14 : remplacer $P_L = P_A$ par son expression du bilan mécanique, avec $E_M = E_c + E_{pe}$.

#### Solution
En combinant Q13 et Q14, avec $E_M = E_c + E_{pe}$ :
$$u(t)\,i(t) = \frac{\mathrm{d}E_{magn}}{\mathrm{d}t} + P_J + \frac{\mathrm{d}E_M}{\mathrm{d}t} + \lambda\,v(t)^2$$
Le dernier terme est la puissance dissipée par les frottements fluides qui — l'hypothèse étant une conversion mécanique → acoustique sans perte — devient la puissance acoustique rayonnée.

### Q16 (A.3.4)
> [!INDICATION]
> En régime périodique établi, les moyennes des dérivées de $E_{magn}$ et $E_M$ sont nulles : il reste $\langle ui\rangle = R\langle i^2\rangle + \lambda\langle v^2\rangle$. Le terme utile est celui qui quitte le système mécanique vers l'air : $\lambda\langle v^2\rangle$.

#### Solution
En régime périodique établi :
$$P_S = \langle u\,i\rangle = R\,\langle i^2\rangle + \lambda\,\langle v^2\rangle$$
La **puissance utile** est $P_u = \lambda\langle v^2\rangle$ (rayonnée sous forme acoustique, la conversion étant supposée sans perte). Le rendement vaut :
$$\eta = \frac{P_u}{P_S} = \frac{\lambda\,\langle v^2\rangle}{R\,\langle i^2\rangle + \lambda\,\langle v^2\rangle}$$

### Q17 (A.3.5)
> [!INDICATION]
> En sinusoïdal, $\langle ui\rangle = R_T I_{eff}^2$ (seule $\mathrm{Re}(Z) = R_T$ dissipe). Exprimer $\lambda\langle v^2\rangle$ à l'aide de $\mathrm{Re}(Z_m) = R_T - R$ et conclure.

#### Solution
En sinusoïdal, $\langle u\,i\rangle = R_T\,I_{eff}^2$. D'autre part $\lambda\langle v^2\rangle = \mathrm{Re}(Z_m)\,I_{eff}^2$ avec $\mathrm{Re}(Z_m) = R_T - R$ (car $Z = Z_e + Z_m$ et $\mathrm{Re}(Z_e) = R$). Donc :
$$\eta = \frac{R_T - R}{R_T}$$

> [!METHODE]
> Le rendement d'un récepteur en sinusoïdal se lit directement sur son impédance : $\eta = \mathrm{Re}(Z_{utile})/\mathrm{Re}(Z_{total})$ ; ici la partie « utile » est l'impédance motionnelle $Z_m$.

### Q18 (A.3.6)
> [!INDICATION]
> $\eta = x/(R+x)$ avec $x = \mathrm{Re}(Z_m)$ est croissante en $x$ : maximiser $\mathrm{Re}(Z_m)$, donc annuler $C_m\omega - 1/(L_m\omega)$.

> [!INDICATION]
> La condition $C_m\omega_0 = 1/(L_m\omega_0)$ redonne $m\omega_0^2 = k$ ; comparer avec Q12 et lire le pic de la figure 6.

#### Solution
$\eta = \mathrm{Re}(Z_m)/(R + \mathrm{Re}(Z_m))$ est maximale quand $\mathrm{Re}(Z_m)$ est maximale, c'est-à-dire à la résonance $C_m\omega = 1/(L_m\omega)$, soit $\omega = \omega_0 = \sqrt{k/m}$ :
$$f = f_0 \approx 89\ \text{Hz}, \qquad \eta_{max} = \frac{R_m}{R + R_m} = \frac{16}{24} \approx 0{,}67$$
La figure 6 montre un pic de $\eta$ vers $\omega \approx 560$ rad·s⁻¹ : accord avec $f_0 = 89$ Hz et avec les valeurs numériques précédentes.

### Q19 (A.3.7)
> [!INDICATION]
> Lire la figure 6 : dans quelle bande $\eta$ reste-t-il proche de son maximum ? Et quelle est la bande audible de l'oreille humaine (cours) ?

#### Solution
L'utilisation est intéressante **au voisinage de la résonance** $f_0 \approx 89$ Hz, là où $\eta$ est proche de son maximum (≈ 0,67). L'oreille humaine perçoit les sons de **20 Hz à 20 kHz**.

### Q20 (A.3.8)
> [!INDICATION]
> Un seul haut-parleur a une seule fréquence de résonance : que couvre-t-il de la bande 20 Hz–20 kHz ? Comment répartir alors le spectre audible ?

#### Solution
Un haut-parleur n'a un bon rendement qu'au voisinage de sa fréquence de résonance $f_0$ (fixée par $k$ et $m$) ; il ne peut couvrir seul, avec un rendement correct, toute la bande audible (20 Hz – 20 kHz). D'où les enceintes à **plusieurs haut-parleurs** (grave, médium, aigu), chacun travaillant dans sa bande de fréquences, associés à des filtres répartiteurs.

## Problème B — Radioactivité α

Données : $h = 6{,}63\times10^{-34}$ J·s, $\hbar = 1{,}05\times10^{-34}$ J·s, $N_A = 6{,}02\times10^{23}$ mol⁻¹, $e = 1{,}6\times10^{-19}$ C, $\varepsilon_0 = 1/(36\pi\times10^9)$ F·m⁻¹, $1$ u ≈ $1{,}66\times10^{-27}$ kg, $m_\alpha \approx 4$ u, $m_X \approx A$ u.

**Rappel de cours — physique nucléaire.** La particule α est un noyau $^{4}_{2}\mathrm{He}$ (2p + 2n). Lois de conservation dans une désintégration : conservation de la charge ($Z$), de la quantité de mouvement, de l'énergie totale (masses + cinétiques + excitation). Énergie cinétique d'une particule non relativiste : $E_c = p^2/(2m)$. Interaction de Coulomb entre deux charges $q_1$, $q_2$ : $V = q_1q_2/(4\pi\varepsilon_0 r)$. 1 eV = énergie acquise par une charge $e$ sous 1 V.

**B.1 — Généralités**

### Q21 (B.1.1)
> [!INDICATION]
> Quelles sont les particules du noyau d'hélium 4, et sa charge totale ? Un objet chargé est-il sensible à $\vec{E}$ et $\vec{B}$ ?

#### Solution
La particule α est un **noyau d'hélium 4** $^{4}_{2}\mathrm{He}$ : 2 protons et 2 neutrons, de charge $+2e$. Oui, elle est sensible aux champs électriques et magnétiques (force de Lorentz $q\vec{E} + q\vec{v}\wedge\vec{B}$ avec $q = +2e > 0$) : elle est déviée par $\vec{E}$ et $\vec{B}$.

### Q22 (B.1.2)
> [!INDICATION]
> Dans une réaction nucléaire, quelle loi de conservation porte sur les nombres de protons (numéros atomiques) ?

#### Solution
C'est la **conservation de la charge électrique** (conservation du nombre de protons $Z$) qui donne le nombre de protons du noyau fils :
$$Z_Y = Z_X - 2$$

### Q23 (B.1.3)
> [!INDICATION]
> Énergie cinétique acquise par une charge $e$ accélérée sous une tension $U$ (théorème de l'énergie cinétique) ; poser $U = 1$ V.

#### Solution
Partant du repos, l'électron accéléré sous la tension $U_{AB} = 1$ V acquiert l'énergie cinétique $eU$ :
$$1\ \text{eV} = e\times 1\ \text{V} = 1{,}6\times10^{-19}\ \text{J}$$

### Q24 (B.1.4)
> [!INDICATION]
> Écrire la masse du noyau deux façons : $m \approx A\,u$ et $m = \rho\frac{4}{3}\pi R^3$ ; égaler et isoler $R$. Le modèle suppose-t-il beaucoup de nucléons ?

#### Solution
Masse du noyau : $m \approx A\,u = \rho\,\frac{4}{3}\pi R^3$ (masse volumique $\rho$ constante), d'où
$$R = \left(\frac{3A\,u}{4\pi\rho}\right)^{1/3} = r_0\,A^{1/3}$$
Le modèle de la goutte liquide suppose un grand nombre de nucléons : il est **peu approprié pour le noyau d'hélium 4** ($A = 4$), noyau très léger où les effets de structure quantique dominent.

**B.2 — Estimation de la probabilité de désintégration α**

**Rappel de cours.** Modèle de Gamov : la particule α préexiste dans le noyau (puits de potentiel de profondeur $-V_1$ dû à l'interaction forte) ; pour $r > R$, la barrière de Coulomb $V(r) = K/r$ la retient si $E_\alpha < V_2$. En mécanique quantique, effet tunnel : $P \approx \exp(-\gamma)$ avec $\gamma = \frac{2}{\hbar}\int\sqrt{2m(V-E)}\,\mathrm{d}r$ (WKB, barrière épaisse). Constante radioactive $\lambda = fP$, où $f$ est la fréquence d'impacts sur la barrière.

### Q25 (B.2.1)
> [!INDICATION]
> Nommer le phénomène quantique qui permet de franchir une barrière classiquement infranchissable. Dans le cadre classique, quelle condition sur $E_\alpha$ et $V_2$ bloque la sortie ?

#### Solution
C'est l'**effet tunnel**. Classiquement, il n'y a pas de désintégration α si $E_\alpha < V_2$ (la particule reste confinée dans le puits) ; en mécanique quantique, la probabilité de transmission n'est jamais nulle, sauf si la barrière est infranchissable (hauteur ou épaisseur infinie, $P \to 0$).

### Q26 (B.2.2)
> [!INDICATION]
> Quelle interaction maintient les nucléons soudés dans le noyau ? Quelles sont ses caractéristiques (intensité, portée) ?

#### Solution
Le puits de potentiel est dû à l'**interaction forte** (nucléaire) : attractive, très intense, de très courte portée (quelques fm), elle confine la particule α à l'intérieur du noyau (puits de profondeur $-V_1$) et est négligeable à l'extérieur.

### Q27 (B.2.3)
> [!INDICATION]
> Pour $r > R$, quelle interaction domine entre la particule α et le noyau fils, et quelle est la dépendance en $r$ de son énergie potentielle ? Quelle est la charge de chaque objet ?

#### Solution
Pour $r > R$, seule subsiste l'interaction **de Coulomb** (répulsive) entre la particule α (charge $+2e$) et le noyau fils (charge $+(Z-2)e$) :
$$V(r) = \frac{K}{r}, \qquad K = \frac{2(Z-2)e^2}{4\pi\varepsilon_0}$$

### Q28 (B.2.4.1)
> [!INDICATION]
> Calculer $K$ avec $Z = 84$ (polonium 210). $R_2$ est le point de retour classique : $V(R_2) = E_\alpha$. $V_2$ est la hauteur de la barrière au bord du puits : $V(R_1) = K/R_1$.

> [!INDICATION]
> Pour « barrière épaisse », comparer l'épaisseur $a = R_2 - R_1$ à la longueur d'onde de de Broglie $\lambda = h/\sqrt{2m_\alpha E_\alpha}$ de la particule, et vérifier $E_\alpha < V_2$.

#### Solution
Avec $Z = 84$ (polonium 210) :
$$K = \frac{2\times 82\times(1{,}6\times10^{-19})^2}{4\pi\varepsilon_0} \approx 3{,}8\times10^{-26}\ \text{J·m} \approx 236\ \text{MeV·fm}$$
Point de retour classique, défini par $V(R_2) = E_\alpha$ :
$$R_2 = \frac{K}{E_\alpha} = \frac{236}{5{,}4}\ \text{fm} \approx 43{,}7\ \text{fm} \approx 4{,}4\times10^{-14}\ \text{m}$$
Hauteur de la barrière au bord du puits ($r = R_1$) :
$$V_2 = \frac{K}{R_1} = \frac{236}{7{,}6}\ \text{MeV} \approx 31\ \text{MeV}$$
**Barrière épaisse** : épaisseur $a = R_2 - R_1 \approx 36$ fm, très supérieure à la longueur d'onde de de Broglie de la particule α ($\lambda = h/\sqrt{2m_\alpha E_\alpha} \approx 6$ fm) ; de plus $E_\alpha = 5{,}4$ MeV $< V_2 \approx 31$ MeV : l'approximation de barrière épaisse (WKB) est justifiée.

### Q29 (B.2.4.2)
> [!INDICATION]
> Évaluer $\gamma = \frac{2}{\hbar}\int_{R_1}^{R_2}\sqrt{2m_\alpha(K/r - E_\alpha)}\,\mathrm{d}r$ (poser $u = r/R_2$, $K = E_\alpha R_2$) ; l'énoncé donne la forme approchée de $\gamma$.

> [!INDICATION]
> Ne garder que l'ordre de grandeur de $P = e^{-\gamma}$.

#### Solution
Le facteur de Gamov s'évalue par l'intégrale WKB :
$$\gamma = \frac{2}{\hbar}\int_{R_1}^{R_2}\sqrt{2m_\alpha\left(\frac{K}{r} - E_\alpha\right)}\,\mathrm{d}r$$
$$\gamma = \frac{2K}{\hbar}\sqrt{\frac{2m_\alpha}{E_\alpha}}\left[\arccos\sqrt{\frac{R_1}{R_2}} - \sqrt{\frac{R_1}{R_2}\left(1-\frac{R_1}{R_2}\right)}\right] \approx 68$$
d'où
$$P \approx e^{-\gamma} \approx e^{-68} \approx 3\times10^{-30}$$
**Ordre de grandeur : $P \sim 10^{-30}$.**

> [!PIEGE]
> Ne pas oublier le facteur 2 dans l'exposant (aller-retour de l'onde dans la barrière) et ne pas confondre $R_1$ (bord du puits) et $R_2$ (point de retour classique).

### Q30 (B.2.4.3)
> [!INDICATION]
> Dans le puits (potentiel $-V_1$), l'énergie cinétique de la particule vaut $E_\alpha + V_1$ : en déduire sa vitesse $v$, puis $f = v/(2R_1)$ (un aller-retour = $2R_1$).

#### Solution
Dans le puits, l'énergie cinétique de la particule α vaut $E_\alpha + V_1$ (le potentiel y vaut $-V_1$), donc sa vitesse est $v = \sqrt{2(E_\alpha+V_1)/m_\alpha}$. Elle parcourt $2R_1$ par aller-retour, d'où :
$$f = \frac{v}{2R_1} = \frac{1}{2R_1}\sqrt{\frac{2(E_\alpha+V_1)}{m_\alpha}}$$
$$f = \frac{1}{2\times7{,}6\times10^{-15}}\sqrt{\frac{2\times(15{,}4\times1{,}6\times10^{-13})}{6{,}64\times10^{-27}}} \approx 1{,}8\times10^{21}\ \text{s}^{-1}$$

### Q31 (B.2.4.4)
> [!INDICATION]
> Chaque impact sur la paroi a la probabilité $P$ de réussir : la probabilité par unité de temps est $\lambda = fP$. Conclure avec les valeurs de Q29 et Q30.

#### Solution
La probabilité par unité de temps d'émission est le produit du nombre d'essais par seconde par la probabilité de transmission à chaque essai :
$$\lambda = f\,P \approx 1{,}8\times10^{21}\times 3\times10^{-30}$$
$$\boxed{\lambda \approx 5\times10^{-9}\ \text{s}^{-1}}$$

**B.2.5 — Barrière rectangulaire et équation de Schrödinger**

**Rappel de cours.** Équation de Schrödinger stationnaire 1D : $-\frac{\hbar^2}{2m}\varphi'' + V\varphi = E\varphi$. Si $E > V$ : ondes propagatives $e^{\pm jkr}$ avec $k = \sqrt{2m(E-V)}/\hbar$ ; si $E < V$ : ondes évanescentes $e^{\pm\kappa r}$ avec $\kappa = \sqrt{2m(V-E)}/\hbar$. Continuité de $\varphi$ et $\varphi'$ là où $V$ est fini. Courant de probabilité : $j = \frac{\hbar}{m}\mathrm{Im}(\varphi^*\varphi')$ ; pour $\varphi = Ae^{jkx}+Be^{-jkx}$, $j = \frac{\hbar k}{m}(|A|^2-|B|^2)$.

### Q32 (B.2.5.1)
> [!INDICATION]
> Dans chaque région, le potentiel est constant : résoudre $\varphi'' = \mp k^2\varphi$. Région 1 : $E - V = E_\alpha + V_1 > 0$ (propagatif) ; région 2 : $E_\alpha - V_2 < 0$ (évanescent) ; région 3 : $E_\alpha > 0$ (propagatif).

#### Solution
L'équation de Schrödinger stationnaire $-\frac{\hbar^2}{2m_\alpha}\varphi'' + V\varphi = E_\alpha\varphi$ donne, selon les régions :
- région 1 ($V = -V_1$) : $\varphi_1 = A\,e^{jk_1 r} + B\,e^{-jk_1 r}$ avec
$$k_1 = \frac{\sqrt{2m_\alpha(E_\alpha+V_1)}}{\hbar}$$
- région 2 ($V = V_2 > E_\alpha$) : $\varphi_2 = C\,e^{k_2 r} + D\,e^{-k_2 r}$ avec
$$k_2 = \frac{\sqrt{2m_\alpha(V_2-E_\alpha)}}{\hbar}$$
- région 3 ($V = 0$) : $\varphi_3 = F\,e^{jk_3 r} + G\,e^{-jk_3 r}$ avec
$$k_3 = \frac{\sqrt{2m_\alpha E_\alpha}}{\hbar}$$
En région 2, ce sont des **ondes évanescentes** (exponentielles réelles, non propagatives). Allure : sinusoïdale en région 1, exponentielle en région 2 (terme décroissant dominant), sinusoïdale à nouveau en région 3 (onde transmise).

### Q33 (B.2.5.2)
> [!INDICATION]
> D'où vient la particule ? Y a-t-il une source d'ondes à $r \to +\infty$ ?

#### Solution
$$G = 0$$
Justification : il n'y a pas d'onde incidente venant de $r \to +\infty$ (la particule arrive de la région 1) ; en région 3, seule existe l'onde transmise, se propageant vers les $r$ croissants (condition de rayonnement sortant).

### Q34 (B.2.5.3)
> [!INDICATION]
> Le potentiel est fini par morceaux : quelles grandeurs doivent être continues en $R_1$ et $R_2$ (penser au courant de probabilité) ? Écrire les quatre égalités.

#### Solution
Le potentiel étant fini par morceaux, la fonction d'onde **et sa dérivée** sont continues en $r = R_1$ et $r = R_2$ (sinon $\varphi''$ contiendrait des distributions et le courant de probabilité ne serait pas conservé) :
$$\varphi_1(R_1) = \varphi_2(R_1)$$
$$\varphi_1'(R_1) = \varphi_2'(R_1)$$
$$\varphi_2(R_2) = \varphi_3(R_2)$$
$$\varphi_2'(R_2) = \varphi_3'(R_2)$$

### Q35 (B.2.5.4)
> [!INDICATION]
> Pour une onde plane $\varphi = Ae^{jkx}+Be^{-jkx}$, le courant vaut $j = \frac{\hbar k}{m}(|A|^2-|B|^2)$. Que représente le terme en $|A|^2$ seul ? Définir $P = J_{trans}/J_{inc}$.

#### Solution
$J_1 = \frac{\hbar k_1}{m_\alpha}\left(|A|^2 - |B|^2\right)\vec{u_r}$ est la somme du courant incident et du courant réfléchi. La quantité
$$J_{inc} = \frac{\hbar k_1}{m_\alpha}|A|^2\,\vec{u_r}$$
est le **courant de probabilité de l'onde incidente** (propagation vers les $r$ croissants). Le coefficient de transmission est le rapport du courant transmis au courant incident :
$$P = \frac{J_{trans}}{J_{inc}} = \frac{k_3|F|^2}{k_1|A|^2}$$
$$P = \frac{k_3}{k_1}\left|\frac{F}{A}\right|^2$$

### Q36 (B.2.5.5)
> [!INDICATION]
> $a = R_2 - R_1$ (Q28). Avec l'approximation donnée, $P \approx e^{-2k_2 a}$ : calculer $k_2$ avec $V_2 - E_\alpha$, puis $2k_2 a$.

> [!INDICATION]
> Comparer à Q29 : quelle barrière est la plus « facile » à franchir, le rectangle de hauteur $V_2$ ou la barrière de Coulomb $K/r$ ? Laquelle est la plus crédible ?

#### Solution
Épaisseur de la barrière :
$$a = R_2 - R_1 \approx 43{,}7 - 7{,}6 = 36{,}1\ \text{fm} \approx 3{,}6\times10^{-14}\ \text{m}$$
Avec $V_2 - E_\alpha \approx 25{,}7$ MeV :
$$k_2 = \frac{\sqrt{2m_\alpha(V_2-E_\alpha)}}{\hbar} \approx 2{,}2\times10^{15}\ \text{m}^{-1}$$
$$P \approx e^{-2k_2 a} = e^{-2\times2{,}2\times10^{15}\times3{,}6\times10^{-14}} \approx e^{-161} \approx 10^{-70}$$
La barrière rectangulaire donne $P \sim 10^{-70}$, très inférieure à la valeur de Gamov ($10^{-30}$) : la barrière de Coulomb, qui décroît comme $1/r$, est bien plus « basse et étroite » en moyenne que le rectangle de hauteur $V_2$ sur toute l'épaisseur. C'est la **valeur de Gamov ($P \sim 10^{-30}$) qui est la plus crédible**, car elle tient compte de la forme réelle $V(r) = K/r$.

**B.3 — Estimation de l'énergie cinétique de la particule α**

**Rappel de cours.** Dans une désintégration, conservation de la quantité de mouvement et de l'énergie totale (avec les énergies de masse $mc^2$, cinétiques et d'excitation). Pour deux corps de masses $m_1$, $m_2$ emportant des quantités de mouvement opposées de même norme $p$ : $E_{c1}/E_{c2} = m_2/m_1$. Bilan énergétique $Q = (m_{avant} - m_{après})c^2 = \sum E_c + \sum E^*$.

### Q37 (B.3.1)
> [!INDICATION]
> Écrire la conservation de la quantité de mouvement avec $\vec{p}_X = \vec{0}$ (père au repos dans RL) ; que valent alors $\vec{p}_\alpha$ et $\vec{p}_Y$ ? Relire la figure 7.

#### Solution
Conservation de la quantité de mouvement dans le repère galiléen du laboratoire, le noyau père étant au repos :
$$\vec{p}_X = \vec{p}_\alpha + \vec{p}_Y = \vec{0}$$
$$\vec{p}_Y = -\,\vec{p}_\alpha$$
Les flèches noires de la figure 7 représentent les **vecteurs quantité de mouvement** de la particule α et du noyau fils : opposés, de même norme.

### Q38 (B.3.2)
> [!INDICATION]
> Écrire la conservation de l'énergie totale avec toutes les formes d'énergie (masse, cinétique, excitation). Pourquoi $E_\alpha^* = 0$ (penser au premier niveau excité de $^4$He et à l'ordre de grandeur de $Q_\alpha$) ?

#### Solution
Conservation de l'énergie totale (père non excité et au repos) :
$$m_X c^2 = m_\alpha c^2 + E_{c\alpha} + E_\alpha^* + m_Y c^2 + E_{cY} + E_Y^*$$
Le premier état excité du noyau d'hélium 4 étant à 20 MeV, valeur supérieure à $Q_\alpha$ (compris entre 4 et 10 MeV), on a $E_\alpha^* = 0$. Avec $Q_\alpha = (m_X - m_\alpha - m_Y)c^2$ :
$$Q_\alpha = E_{c\alpha} + E_{cY} + E_Y^*$$

### Q39 (B.3.3)
> [!INDICATION]
> Avec $\vec{p}_Y = -\vec{p}_\alpha$, exprimer $E_{cY}$ en fonction de $E_{c\alpha}$ et des masses ($E_c = p^2/2m$). En déduire $E_{c\alpha}$ en fonction de $Q_\alpha$, $m_\alpha$, $m_Y$, $E_Y^*$.

> [!INDICATION]
> Condition nécessaire : $E_{c\alpha} > 0$. Discuter le lien avec B.2.1 (barrière, effet tunnel).

#### Solution
De $\vec{p}_Y = -\vec{p}_\alpha$ : $m_\alpha v_\alpha = m_Y v_Y$, donc $E_{cY} = \frac{m_\alpha}{m_Y}E_{c\alpha}$. En reportant dans le bilan :
$$E_{c\alpha} = \frac{m_Y}{m_\alpha+m_Y}\,(Q_\alpha - E_Y^*)$$
Condition nécessaire (mais pas suffisante) de désintégration : $E_{c\alpha} > 0$, soit $Q_\alpha > E_Y^*$ (en particulier $Q_\alpha > 0$). C'est cohérent avec B.2.1 : disposer de l'énergie nécessaire ($Q_\alpha > 0$) ne suffit pas, il faut encore franchir la barrière de Coulomb — ici par effet tunnel, puisque $E_\alpha < V_2$.

### Q40 (B.3.4)
> [!INDICATION]
> Remplacer le rapport des masses par le rapport des nombres de nucléons : $m_\alpha/m_Y \approx 4/(A-4)$. Le polonium 210 étant « pur », $E_Y^* = 0$ : appliquer avec $A = 210$ et $Q_\alpha = 5{,}4$ MeV.

#### Solution
Avec $\dfrac{m_\alpha}{m_Y} \approx \dfrac{4}{A-4}$ :
$$E_{c\alpha} = \frac{A-4}{A}\,(Q_\alpha - E_Y^*)$$
Le polonium 210 est un émetteur α « pur » ($E_Y^* = 0$), avec $Q_\alpha = 5{,}4$ MeV :
$$E_{c\alpha} = \frac{206}{210}\times 5{,}4\ \text{MeV} \approx 5{,}3\ \text{MeV}$$

### Q41 (B.3.5)
> [!INDICATION]
> Que se passe-t-il si le noyau fils est émis dans un état excité ($E_Y^* > 0$) ? Penser aux raies α observées pour $^{238}$U et $^{235}$U, et à l'hypothèse « énergie $E_\alpha$ fixée » du modèle de Gamov.

#### Solution
Pour les émetteurs non purs (²³⁸U, ²³⁵U), le noyau fils peut être émis dans un état excité ($E_Y^* > 0$) : la particule α emporte alors moins d'énergie, d'où **plusieurs raies α discrètes** au lieu d'une seule. Les modèles de la partie B.2 supposent une particule α préformée avec une énergie $E_\alpha$ bien définie et un noyau fils dans son état fondamental : ils s'appliquent bien aux émetteurs purs, et seulement raie par raie (énergie et barrière différentes) aux autres ; la probabilité de préformation elle-même varie d'un noyau à l'autre. Ce sont les principales limites du modèle de Gamov.

**B.4 — Radioprotection associée à la radioactivité α**

**Rappel de cours.** Portée des α dans l'air (CNTP) : loi empirique $L = 0{,}32\,E_c^{3/2}$ (cm, MeV). Règle de Bragg : $\frac{L_1}{L_2} = \frac{\rho_2 M_1}{\rho_1 M_2}$. Loi de décroissance radioactive : $N(t) = N_0 e^{-\lambda t}$, $T_{1/2} = \ln2/\lambda$, activité $A = \lambda N$ (Bq). Activité massique $A_m$ (Bq/g) ; émission thermique = puissance par unité de masse.

### Q42 (B.4.1.1)
> [!INDICATION]
> Calculer la portée dans l'air pour $E_{c\alpha}$ entre 4 et 9 MeV avec la loi empirique : que conclure sur le danger externe ? Et en cas d'ingestion ?

#### Solution
Dans l'air (CNTP), la portée vaut $L = 0{,}32\,E_{c\alpha}^{3/2}$ cm avec $E_{c\alpha}$ en MeV ; pour $E_{c\alpha}$ entre 4 et 9 MeV :
$$L \approx 2{,}6\ \text{cm}\ \text{à}\ 8{,}6\ \text{cm}$$
Quelques centimètres d'air (ou la couche morte de la peau) arrêtent donc les α : **pas de danger d'irradiation externe**. En revanche, ingérés ou inhalés, les émetteurs α irradient directement les tissus vivants (irradiation interne très dangereuse).

### Q43 (B.4.1.2)
> [!INDICATION]
> Appliquer la règle de Bragg pour comparer la portée dans l'eau et dans l'air : quel rapport, et quelle portée dans l'eau pour $E_{c\alpha} = 5$ MeV ?

> [!INDICATION]
> Une pellicule de rosée fait quelle épaisseur d'eau, et que devient alors le rayonnement α émis par le sol ? Peut-on cartographier rapidement ?

#### Solution
Règle de Bragg :
$$\frac{L_{eau}}{L_{air}} = \frac{\rho_{air}\,M_{eau}}{\rho_{eau}\,M_{air}} = \frac{1{,}3\times10^{-3}\times 18}{1{,}0\times 29} \approx 8\times10^{-4}$$
Pour $E_{c\alpha} = 5$ MeV ($L_{air} \approx 3{,}6$ cm), la portée dans l'eau n'est plus que $L_{eau} \approx 3\ \mu$m. Une pellicule d'eau de rosée de quelques micromètres absorbe donc tous les α émis par le sol : **non**, tant que la rosée recouvre la zone, un détecteur placé au-dessus du sol ne détecte plus les α et aucune cartographie rapide n'est possible (il faut attendre l'évaporation de la rosée). Celle-ci a du moins l'avantage de fixer la contamination au sol.

### Q44 (B.4.2)
> [!INDICATION]
> Loi de décroissance radioactive : $N(t) = N_0 e^{-\lambda t}$. Sur la figure 12, lire le temps au bout duquel $N$ est divisée par 2, puis $\lambda = \ln 2/T_{1/2}$.

> [!INDICATION]
> Comparer à la valeur du modèle (Q31). Masse initiale : $m_0 = N_0 \times$ masse d'un atome de $^{210}$Po ($= 210\,u$).

#### Solution
Loi de décroissance radioactive :
$$N(t) = N_0\,e^{-\lambda t}$$
Sur la figure 12, $N$ est divisée par 2 en $T_{1/2} \approx 138$ jours, d'où :
$$\lambda = \frac{\ln 2}{T_{1/2}} = \frac{0{,}693}{138\times 86\,400\ \text{s}} \approx 5{,}8\times10^{-8}\ \text{s}^{-1}$$
Comparaison avec la partie B.2 ($\lambda \approx 5\times10^{-9}$ s⁻¹ dans le modèle de Gamov) : accord à un facteur ≈ 10 près, ce qui valide l'ordre de grandeur du modèle. Masse initiale de l'échantillon :
$$m_0 = N_0\,m_{^{210}\mathrm{Po}} = N_0\times 210\,u \approx 3{,}5\times10^{-25}\,N_0\ \text{kg}$$
(avec $N_0$ lu à l'instant initial sur la figure 12 — étiquettes d'axe illisibles dans l'extraction textuelle, voir revue).

> [!PIEGE]
> Ne pas confondre activité $A = \lambda N$ (désintégrations par seconde) et constante radioactive $\lambda$ (probabilité par unité de temps et par noyau).

### Q45 (B.4.3)
> [!INDICATION]
> $T_{1/2} = \ln 2/\lambda$ ; au bout de $n$ périodes, $N = N_0/2^n$. Que vaut $2^{10}$ ?

#### Solution
$$T_{1/2} = \frac{\ln 2}{\lambda}$$
Avec $\lambda \approx 5{,}8\times10^{-8}$ s⁻¹ : $T_{1/2} \approx 1{,}2\times10^{7}$ s, soit **≈ 138 jours** pour le polonium 210. Après 10 périodes, $N = N_0/2^{10} \approx N_0/1000$ : il reste environ 0,1 % des noyaux initiaux, ce qui est en pratique négligeable — la règle des « 10 périodes » est raisonnable, à nuancer si l'activité initiale était très élevée (il reste toujours des noyaux résiduels).

### Q46 (B.4.4)
> [!INDICATION]
> « Plus radioactif » = activité massique $A_m$ plus grande (tableau 1). Comparer $A_m$ du Pu et de l'U isotope par isotope, et relier à $\lambda = \ln 2/T_{1/2}$ (périodes du tableau).

> [!INDICATION]
> Nuances à apporter : énergie des α émis (comparable), émission thermique (W/kg), cas du $^{241}$Pu (β⁻).

#### Solution
L'assertion est **fondée au sens de l'activité massique** : d'après le tableau 1, $A_m(^{239}\mathrm{Pu}) = 2{,}3\times10^{9}$ Bq/g contre $A_m(^{235}\mathrm{U}) = 8{,}0\times10^{4}$ Bq/g (facteur ≈ 3×10⁴), et $A_m(^{238}\mathrm{Pu}) = 6{,}3\times10^{11}$ Bq/g contre $A_m(^{238}\mathrm{U}) = 1{,}2\times10^{4}$ Bq/g (facteur ≈ 5×10⁷). Cela se comprend par la loi $\lambda = \ln 2/T_{1/2}$ : les périodes du plutonium (87,7 a ; 2,4×10⁴ a) sont beaucoup plus courtes que celles de l'uranium (7×10⁸ a ; 4,5×10⁹ a), donc un gramme de plutonium contient des noyaux qui se désintègrent bien plus vite. Nuances : les énergies des α émis sont voisines (≈ 5 MeV), donc la dangerosité par désintégration est comparable ; en revanche l'**émission thermique** du plutonium est bien plus forte (²³⁸Pu : 5,6×10² W/kg), ce qui contraint fortement le stockage du combustible usagé ; enfin le ²⁴¹Pu est un émetteur β⁻ (période 14,4 a), qui pose un problème de radioprotection différent de celui des α.

### Q47 (B.4.5)
> [!INDICATION]
> Regarder l'activité massique du $^{210}$Po (1,7×10¹⁴ Bq/g) : quelle masse correspond à une dose interne létale ? Et que dire de la détection externe des α (portée dans l'air, Q42) ?

#### Solution
Le polonium 210 a une **activité massique colossale** ($1{,}7\times10^{14}$ Bq/g) : une fraction de microgramme délivre déjà une activité interne potentiellement létale. C'est un **émetteur α pur** : les α, arrêtés par quelques centimètres d'air, ne sont **pas détectables à l'extérieur du corps** (discrétion : aucun signal externe ne trahit la présence du poison), mais une fois ingéré, chaque désintégration dépose plusieurs MeV dans une portée de quelques dizaines de micromètres de tissu vivant → lésions cellulaires massives et syndrome d'irradiation aiguë mortel. Sa période (138 j) est assez longue pour agir, et assez courte pour que l'activité massique soit énorme. C'est donc un poison radiotoxique interne « idéal », indétectable extérieurement.

### Q48 (B.4.6)
> [!INDICATION]
> L'émission thermique (W/kg) mesure quelle puissance par unité de masse ? La calculer grossièrement : $A_m \times$ énergie déposée par particule.

> [!INDICATION]
> Comparer combustible neuf (U seul) et combustible usagé (présence de Pu) : conséquence pour l'exploitant (refroidissement, transport, stockage) ?

#### Solution
L'émission thermique (W/kg) est la **puissance thermique dégagée par kilogramme de matière** lors des désintégrations (produit de l'activité massique par l'énergie moyenne déposée par particule émise). Pour l'exploitant : le combustible neuf (²³⁵U et ²³⁸U seuls) dégage environ 10⁻⁵–10⁻⁶ W/kg, ce qui est négligeable ; mais le combustible usagé contient du plutonium et d'autres noyaux apparus dans le réacteur, beaucoup plus « chauds » (²³⁸Pu : 5,6×10² W/kg) : il faut **évacuer en permanence cette puissance résiduelle** (refroidissement des piscines d'entreposage, dimensionnement des emballages de transport, protection contre tout défaut de refroidissement, sous peine de dégradation du combustible).

## Bilan

**Méthodes à retenir** :

- **Couplage électromécanique** : écrire les deux équations (maille électrique avec f.é.m. de déplacement $e = Blv$ ; PFD mécanique avec force de Laplace), passer en complexe ($j\omega$), éliminer la grandeur mécanique pour obtenir $Z(\omega)$ ; l'impédance motionnelle $Z_m = (Bl)^2/(\lambda + j(m\omega - k/\omega))$ se représente par le parallèle $(C_m, L_m, R_m)$ avec $C_m = m/(Bl)^2$, $L_m = (Bl)^2/k$, $R_m = (Bl)^2/\lambda$ (Q6–Q11).
- **Bilans de puissance** : multiplier l'équation électrique par $i$, la mécanique par $v$ ; en régime périodique, les moyennes des dérivées sont nulles, $\langle ui\rangle = R_T I_{eff}^2$, et le rendement se lit sur les parties réelles des impédances : $\eta = (R_T - R)/R_T$, maximal à la résonance $m\omega_0^2 = k$ ($f_0 = 89$ Hz ici) (Q13–Q18).
- **Effet tunnel / Gamov** : barrière de Coulomb $V = K/r$ avec $K = 2(Z-2)e^2/4\pi\varepsilon_0$ ; point de retour $R_2 = K/E_\alpha$, hauteur $V_2 = K/R_1$ ; $\gamma = \frac{2}{\hbar}\int\sqrt{2m(V-E)}\,\mathrm{d}r$, $P = e^{-\gamma}$, $f = v/(2R_1)$ avec $v = \sqrt{2(E_\alpha+V_1)/m}$, $\lambda = fP$ (Q25–Q31). Pour le ²¹⁰Po : $P \sim 10^{-30}$, $\lambda \approx 5\times10^{-9}$ s⁻¹ (modèle) contre $5{,}8\times10^{-8}$ s⁻¹ (expérience).
- **Schrödinger 1D et barrière rectangulaire** : ondes propagatives si $E > V$, évanescentes si $E < V$ ; continuité de $\varphi$ et $\varphi'$ ; $P = (k_3/k_1)|F/A|^2 \approx e^{-2k_2 a}$ pour une barrière épaisse (Q32–Q36). La barrière de Coulomb réelle ($1/r$) est bien plus franchissable qu'un rectangle de hauteur $V_2$ : la valeur de Gamov est la plus crédible.
- **Conservations en physique nucléaire** : $\vec{p}_Y = -\vec{p}_\alpha$ et $Q_\alpha = E_{c\alpha} + E_{cY} + E_Y^*$ donnent $E_{c\alpha} = \frac{A-4}{A}(Q_\alpha - E_Y^*)$ (≈ 5,3 MeV pour le ²¹⁰Po) (Q37–Q40).
- **Radioprotection α** : portée dans l'air ≈ 3–9 cm (loi empirique), dans l'eau ≈ µm (règle de Bragg) → pas d'irradiation externe, danger interne majeur ; $N = N_0e^{-\lambda t}$, $T_{1/2} = \ln2/\lambda$ (138 j pour le ²¹⁰Po) ; activité massique et émission thermique guident le choix d'un émetteur et la gestion de la chaleur résiduelle (Q42–Q48).

**Pré-requis à revoir** : force de Laplace et loi de Faraday (flux coupé), impédances et formalisme complexe, bilans de puissance en régime périodique, équation de Schrödinger stationnaire 1D et courant de probabilité, effet tunnel (WKB), lois de conservation en physique nucléaire, loi de décroissance radioactive.

**Questions classiques transposables** : Q9 (analogie mécanique/électrique d'un couplage électromécanique), Q11–Q12 (partie réelle d'une impédance, résonance), Q16–Q17 (rendement d'un récepteur), Q28–Q31 (Gamow, ordre de grandeur de $P$), Q36 (barrière rectangulaire vs barrière réelle), Q39–Q40 (répartition de l'énergie $Q$ dans une désintégration), Q43 (règle de Bragg), Q45 ($T_{1/2} = \ln2/\lambda$).

**Limites** : les figures 4, 6 et 12 sont des images non OCRisées ; les lectures graphiques (R = 8 Ω, pic de η vers ω₀, T₁/₂ ≈ 138 j lu sur la courbe de décroissance du ²¹⁰Po) sont données avec la méthode et signalées ; la revue détaille ces limites.
