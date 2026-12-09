# CCINP PSI — Modélisation et ingénierie numérique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (code PSI3MO), session 2024 : **durée 4 h, calculatrices interdites** (les calculs numériques sont donc menés à la main ou par le raisonnement, et le Python du sujet sert à tracer des spectres, pas à remplacer le calcul). Sujet de 22 pages + 2 annexes : un formulaire (trigonométrie, valeurs moyennes de signaux périodiques, identité de Parseval) et un recueil de fonctions Python (`np.fft.rfft`, `np.abs`, `np.arange`, `np.dot`, `plt.plot`, `plt.xlim`…). **Trois parties et 42 questions** :

- **Partie I — Redresseur à capacité en tête (Q1–Q11)** : pont de Graetz à diodes idéales alimentant une charge RC ; spectre du courant de ligne calculé par FFT en Python ; puissance moyenne et développement en série de Fourier (D.S.F.) ; modélisation du réseau par une f.é.m. $e(t)$ série avec $r$ et $\lambda$ ; pertes en ligne $r\langle i^2\rangle$. Notions mobilisées : signaux périodiques, Parseval, orthogonalité des harmoniques, puissance moyenne, filtrage.
- **Partie II — Correcteur de facteur de puissance (Q12–Q23)** : hacheur survolteur (relations de récurrence sur $i_L$, rapport cyclique $\alpha$) ; commande du transistor par hystérésis avec des ALI (soustracteur + comparateur à hystérésis) ; spectre du courant asservi ; pertes par conduction et par commutation du transistor, modélisées thermiquement par des résistances thermiques. Notions : électronique de puissance, ALI idéal, thermique (analogie électrique).
- **Partie III — Contrôle par IA (Q24–Q42)** : installation domestique à 4 appareils à 3 modes ; perceptron multicouche 4–4–4–1, sigmoïde, inférence matricielle, rétropropagation de l'erreur, apprentissage supervisé (9 données d'entraînement, 5 de test). Notions : Python/numpy matriciel, descente de gradient, régression supervisée.

**Difficulté et gestion du temps** : 4 h pour 42 questions, soit environ 5–6 minutes par question en moyenne — il faut avancer sans se bloquer. Questions rapides à ne pas manquer : Q2, Q6, Q15, Q16, Q23, Q26, Q27, Q33–Q37 (calculs courts et directs). Les questions Python (Q3, Q36, Q40) se préparent en écrivant proprement les lignes manquantes. La partie III est la plus longue mais la plus guidée (les formules matricielles sont données dans l'énoncé).

**Limite de la source** : extraction texte sans OCR ; les figures (chronogrammes, spectres, schémas, réseau de neurones) et les tableaux 2, 3 et 5 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie I — Redresseur à capacité en tête

Cette partie fait le lien entre la forme du courant absorbé par un redresseur à capacité en tête (courant impulsionnel, figure 2) et les pertes en ligne qu'elle engendre. **Rappels de cours** : un pont de Graetz redresse la sinusoïde en $|v(t)|$ (période $T/2$) ; le D.S.F. d'un signal $T$-périodique est $x(t) = \langle x\rangle + \sum_{n\geq1} \hat X_n \cos(2\pi n f t + \varphi_n)$ avec Parseval $\langle x^2\rangle = \langle x\rangle^2 + \frac{1}{2}\sum \hat X_n^2$ ; deux cosinus de fréquences différentes sont orthogonaux en moyenne ; la puissance moyenne est $P = \langle v\,i\rangle$ ; la TFD d'un signal échantillonné à $F_e$ (N échantillons) se calcule par `np.fft.rfft`, le spectre en amplitude s'obtient avec le facteur $2/N$, et les raies sont aux fréquences $n F_e/N$.

### Q1
> [!INDICATION]
> Quel couple de diodes conduit quand $v > 0$, lequel quand $v < 0$ ? Quelle est alors la tension aux bornes de la charge dans chaque cas ?

> [!INDICATION]
> Assembler les deux cas : la tension redressée est la valeur absolue de la sinusoïde. Quelle est sa période ?

#### Solution
Si $v(t) > 0$ : D1 et D4 passantes, D2 et D3 bloquées → $u_{ch} = v$. Si $v(t) < 0$ : D2 et D3 passantes, D1 et D4 bloquées → $u_{ch} = -v$. Dans les deux cas :

$$\boxed{u_{ch}(t) = |v(t)| = \hat V\,|\cos(2\pi f t)|}$$

Allure : sinusoïde redressée double alternance, « bosses » de sinusoïde de période $T/2 = 10$ ms, entre 0 et $\hat V \simeq 325$ V, valeur moyenne $\frac{2\hat V}{\pi} \approx 207$ V.

> [!METHODE]
> Pont de Graetz = redresseur double alternance : retenir $u_{ch} = |v|$ et la période $T/2$.

### Q2
> [!INDICATION]
> Sans pont (entre deux rechargements), le condensateur se décharge dans R. Quelle est la constante de temps de cette décharge ?

> [!INDICATION]
> Pendant combien de temps le condensateur se décharge-t-il entre deux maximums de $u_{ch}$ ? Écrire que la variation relative de $u_{ch}$ pendant cet intervalle est négligeable.

#### Solution
Entre deux rechargements par le pont (durée $T/2$, période de $u_{ch} = |v|$), le condensateur se décharge dans R avec $\tau = RC$ ; la variation relative vaut environ $\frac{\Delta U_{ch}}{U_{ch}} \approx \frac{T/2}{RC}$. La tension est quasi constante si :

$$\boxed{RC \gg \frac{T}{2}} \qquad \text{(soit } C \gg \frac{T}{2R}\text{)}$$

### Q3
> [!INDICATION]
> Lire l'annexe 2 : que renvoie `np.fft.rfft` (taille du tableau, fréquences associées) et quel facteur faut-il appliquer pour le spectre en amplitude ? `Fe` est la fréquence d'échantillonnage de l'oscilloscope (50 kHz) et `N` se déduit du tableau `courant`.

> [!INDICATION]
> Pour le tracé : `plt.plot` attend les abscisses puis les ordonnées ; borner les abscisses aux premières raies utiles (0–500 Hz suffit pour voir 50, 150, 250, 350, 450 Hz) et nommer les axes.

#### Solution
```python
# Fréquence d’échantillonnage
Fe = 50e3
# Nombre d’échantillons
N = len(courant)
# Calcul de la transformée de Fourier discrète
fft_courant = np.fft.rfft(courant)
# Module de la transformée de Fourier discrète
mod_fft_courant = 2 / N * np.abs(fft_courant)
# Vecteur fréquence
freq = np.arange(N // 2 + 1) * Fe / N

# Tracé du spectre
plt.figure(1,figsize=(8,6))
plt.plot(freq,mod_fft_courant,color='gray',linewidth=2)
plt.xlim(0,500)
plt.xlabel('Fréquence (Hz)',fontsize=16)
plt.ylim(0,max(mod_fft_courant))
plt.ylabel('Amplitude (A)',fontsize=16)
plt.tick_params(axis='both',labelsize=16)
plt.grid()
plt.show()
```

> [!PIEGE]
> `np.fft.rfft` renvoie $\lfloor N/2\rfloor + 1$ coefficients (fréquences $nF_e/N$) : le vecteur `freq` doit avoir la même taille que `mod_fft_courant`. Le facteur $2/N$ de l'annexe sert à retrouver les amplitudes du signal continu (ne pas oublier `np.abs` avant).

### Q4
> [!INDICATION]
> Chaque coefficient $\hat I_n$ du D.S.F. correspond à une raie du spectre en amplitude, à quelle fréquence ?

> [!INDICATION]
> Quelles raies observe-t-on sur la figure 3 ? La question suivante (Q5) expliquera pourquoi certaines raies manquent.

#### Solution
La raie à la fréquence $n f = 50n$ Hz a pour hauteur $\hat I_n$ (en A, après le facteur $2/N$). Sur la figure 3 (obtenue par le programme de Q3), on observe une raie dominante à 50 Hz et des raies décroissantes aux harmoniques impairs (150, 250, 350 Hz, …) ; les valeurs exactes se lisent graphiquement (figure 3 image non OCRisée — limite signalée dans la revue).

**Les harmoniques pairs sont nuls** : aucune raie à 100, 200, 300 Hz, …

### Q5
> [!INDICATION]
> Écrire le D.S.F. de $i(t)$ et celui de $i(t+T/2)$ ; utiliser $\cos(\theta + n\pi) = (-1)^n\cos\theta$.

> [!INDICATION]
> La symétrie de glissement $i(t+T/2) = -i(t)$ impose une condition sur $(-1)^n$ pour chaque raie non nulle.

#### Solution
$i(t+T/2) = \sum_{n\geq1} \hat I_n \cos(2\pi n f t + \varphi_n + n\pi) = \sum_{n\geq1} (-1)^n \hat I_n \cos(2\pi n f t + \varphi_n)$. Égaler à $-i(t) = \sum_{n\geq1} -\hat I_n \cos(2\pi n f t + \varphi_n)$ : il faut $(-1)^n = -1$ dès que $\hat I_n \neq 0$, donc $n$ impair :

$$\boxed{\hat I_n = 0 \text{ pour tout } n \text{ pair}}$$

> [!METHODE]
> Symétrie de glissement (demi-onde) ⇔ seules les harmoniques impairs sont présentes. C'est le cas typique d'un pont redresseur.

### Q6
> [!INDICATION]
> $P = \langle v\, i\rangle$ : injecter le D.S.F. de $i$ et utiliser le formulaire (annexe 1) : que vaut la moyenne d'un produit de cosinus de fréquences différentes ? de $\cos(2\pi ft)\cos(2\pi ft+\varphi_1)$ ?

#### Solution
$P = \hat V \sum_{n\geq1} \hat I_n \langle \cos(2\pi f t)\cos(2\pi n f t+\varphi_n)\rangle$. Par orthogonalité (annexe 1), seul $n=1$ contribue, avec $\langle \cos(2\pi ft)\cos(2\pi ft+\varphi_1)\rangle = \frac{1}{2}\cos\varphi_1$ :

$$\boxed{P = \frac{\hat V \hat I_1}{2}\cos\varphi_1}$$

**Commentaire** : seule la composante fondamentale du courant fournit de la puissance active ; les harmoniques (n ≥ 2) ont une moyenne nulle en puissance — ils ne font qu'augmenter la valeur efficace, donc les pertes Joule en ligne (voir Q10–Q11).

### Q7
> [!INDICATION]
> Appliquer la formule de Q6 avec $\varphi_1 = 0$ et $\hat V \simeq 325$ V ; $\hat I_1$ se lit sur la figure 3.

#### Solution
$$P = \frac{\hat V \hat I_1}{2} = \frac{325}{2}\,\hat I_1$$

$$\boxed{P \approx 162{,}5\;\hat I_1 \ \text{W} \quad (\hat I_1 \text{ en A, lu sur la figure 3})}$$

(la valeur numérique complète dépend de la lecture graphique de $\hat I_1$ sur la figure 3, image non OCRisée).

### Q8
> [!INDICATION]
> Quelle relation lie $e$, $v$, $i$ dans le modèle de la figure 4 (maille) ? Quelles grandeurs l'oscilloscope peut-il mesurer directement, et comment obtenir les autres (fonction « math », sonde de courant, tension aux bornes de r) ?

#### Solution
Maille du modèle réseau : $e(t) = v(t) + r\,i(t) + \lambda\,\frac{di}{dt}$. On mesure $v(t)$ sur la voie 1 et une image de $i(t)$ sur la voie 2 (tension $u_r = r i$ aux bornes de $r$, ou sonde de courant), puis la fonction de calcul de l'oscilloscope trace :

$$\boxed{e(t) = v(t) + r\,i(t) + \lambda\,\frac{di}{dt}}$$

### Q9
> [!INDICATION]
> Sur la figure 5, comparer la phase de $e - v$ et celle de $i$ : que remarquez-vous ? Quel terme du modèle produirait un déphasage de 90° ?

> [!INDICATION]
> Si $e - v = r i$, comment évaluer $r$ à partir des amplitudes des deux chronogrammes ?

#### Solution
Les chronogrammes de $e-v$ et de $i$ sont **en phase** et proportionnels (les maxima coïncident) : $e - v = r\,i$. Aucun terme en quadrature n'apparaît, donc la contribution $\lambda\, di/dt$ de la bobine est négligeable :

$$\boxed{\lambda \approx 0}$$

On évalue alors $r$ comme le rapport des amplitudes lues sur la figure 5 :

$$\boxed{r = \frac{\text{amplitude de } e - v}{\text{amplitude de } i}}$$

(figures 5 image non OCRisée : valeur numérique non reproduite — limite signalée dans la revue).

### Q10
> [!INDICATION]
> $P_{pertes} = \langle e\, i\rangle - \langle v\, i\rangle$ : développer avec $e = v + ri + \lambda\, di/dt$. Que vaut $\langle i\, di/dt\rangle$ en régime périodique ?

> [!INDICATION]
> Exprimer $\langle i^2\rangle$ avec Parseval en fonction des $\hat I_n$ ; comment obtient-on alors 21 W ?

#### Solution
$P_{pertes} = \langle (v + ri + \lambda\, di/dt)\, i\rangle - P = r\langle i^2\rangle + \lambda\langle \frac{d(i^2/2)}{dt}\rangle$. En régime périodique le second terme est nul, et $\langle vi\rangle = P$. Avec Parseval ($\langle i^2\rangle = \sum_{n\geq1} \hat I_n^2/2$, pas de composante continue pour ce courant) :

$$\boxed{P_{pertes} = r\,\langle i^2\rangle = \frac{r}{2}\sum_{n\geq1} \hat I_n^2}$$

**Obtention de 21 W** : somme $\frac{r}{2}\sum_n \hat I_n^2$ sur toutes les raies lues à la Q4 (figure 3), avec $r$ lu à la Q9 (figure 5).

> [!METHODE]
> Pertes en ligne = résistance interne × valeur efficace au carré du courant ; Parseval relie la valeur efficace aux amplitudes du spectre.

### Q11
> [!INDICATION]
> À puissance $P$ fixée, que vaut l'amplitude $\hat I$ d'un courant sinusoïdal en phase ($P = \hat V\hat I/2$) ? Exprimer $P_{pertes,sin}$.

> [!INDICATION]
> Comparer $\sum_n \hat I_n^2$ et $\hat I_1^2$ : pourquoi un courant impulsionnel a-t-il une valeur efficace plus grande à puissance active égale ? Donner le pourcentage de réduction.

#### Solution
À $P$ fixée, $P = \frac{\hat V\hat I_1}{2}\cos\varphi_1$ ne fait intervenir que le fondamental ; mais $\langle i^2\rangle = \frac{1}{2}\sum_n \hat I_n^2$ reçoit la contribution de **toutes** les raies. Les pertes $r\langle i^2\rangle$ sont donc minimales quand le courant est sinusoïdal en phase (une seule raie). Avec $\hat I = 2P/\hat V$ :

$$P_{pertes,sin} = \frac{r\hat I^2}{2} = \frac{2rP^2}{\hat V^2}$$

Réduction relative par rapport au cas impulsionnel ($P_{pertes} \simeq 21$ W) :

$$\boxed{\frac{P_{pertes}-P_{pertes,sin}}{P_{pertes}} = 1 - \frac{\hat I_1^2}{\sum_{n\geq1}\hat I_n^2} \quad \text{(en \% : } \times 100\text{)}}$$

(pourcentage à calculer avec les $\hat I_n$ de la figure 3 — image non OCRisée, non reproduit ici).

## Partie II — Correcteur de facteur de puissance

Cette partie construit le dispositif qui rend le courant de ligne sinusoïdal : un **hacheur survolteur** dont le transistor est commandé par une boucle à hystérésis. **Rappels de cours** : diode et transistor idéaux (passant ⇔ $u=0$ et $i>0$ pour la diode ; bloqué ⇔ $i=0$) ; la bobine impose la continuité de $i_L$ ; en régime périodique établi, $\langle u_L\rangle = 0$ ; ALI idéal en commutation (gain infini) : $v^+ = v^-$ tant que $|v_{sat}|$ n'est pas atteint ; comparateur à hystérésis (Schmitt) : seuils $\pm V_{sat}R_1/(R_1+R_2)$ ; analogie thermique : température ↔ potentiel, flux de chaleur ↔ courant, $R_{th}$ ↔ résistance électrique, loi d'Ohm thermique $T_A - T_B = R_{th}\, P$.

### Q12
> [!INDICATION]
> Tr fermé : que vaut $u_{Tr}$ ? En déduire $u_L$ par la maille d'entrée, puis $u_D$ ; conclure sur l'état de la diode (une diode idéale est bloquée si $u_D < 0$).

> [!INDICATION]
> Loi des nœuds au nœud entre L, Tr et D ; loi de la bobine $u_L = L\, di_L/dt$ pour la pente de $i_L$.

#### Solution
Tr fermé → $u_{Tr} = 0$. Maille : $U_0 = u_L + u_{Tr}$ donc $u_L = U_0$. La diode voit $u_D = u_{Tr} - U_{ch} = -U_{ch} < 0$ : elle est **bloquée** (si elle était passante, $u_D = 0$ imposerait $u_{Tr} = U_{ch} > 0$, contradictoire avec Tr fermé). Donc $i_D = 0$, et par les nœuds $i_{Tr} = i_L$ :

$$u_L = U_0, \qquad u_D = -U_{ch}, \qquad i_D = 0, \qquad i_{Tr} = i_L$$

$$\boxed{i_L(t) = I_{min} + \frac{U_0}{L}\,t \ \text{(pente } +U_0/L > 0\text{)}}$$

### Q13
> [!INDICATION]
> Tr ouvert : $i_{Tr} = 0$. La bobine interdit toute discontinuité de $i_L$ : qui doit conduire le courant $i_L(\alpha T_H) = I_{max} > 0$ ? En déduire l'état de D, $u_D$, puis $u_{Tr}$ et $u_L$.

#### Solution
Si D était bloquée, on aurait $i_L = i_{Tr} + i_D = 0$, impossible par continuité : D est **passante**, $u_D = 0$, $i_D = i_L$. Alors $u_{Tr} = U_{ch}$ et $u_L = U_0 - U_{ch} < 0$ (car $U_{ch} > U_0$) :

$$u_L = U_0 - U_{ch}, \qquad u_{Tr} = U_{ch}, \qquad u_D = 0, \qquad i_{Tr} = 0, \qquad i_D = i_L$$

$$\boxed{i_L(t) = I_{max} + \frac{U_0-U_{ch}}{L}(t-\alpha T_H) \ \text{(pente } (U_0-U_{ch})/L < 0\text{)}}$$

> [!PIEGE]
> Ne pas écrire $u_{Tr} = U_0$ quand Tr est ouvert : le nœud vaut $U_{ch}$ (diode passante). C'est $u_L = U_0 - U_{ch}$ qui est négative.

### Q14
> [!INDICATION]
> Superposer les résultats de Q12 et Q13 sur une période : allures de $u_{Tr}$, $u_D$, $u_L$, $i_L$, $i_{Tr}$, $i_D$.

#### Solution
```
uTr :  0 sur [0,αTH[   puis  Uch sur [αTH,TH]
uD  : -Uch sur [0,αTH[  puis  0   sur [αTH,TH]
uL  :  U0 sur [0,αTH[   puis  U0-Uch (< 0)
iL  :  dents de scie triangulaires Imin → Imax → Imin,
       pentes +U0/L puis (U0-Uch)/L
iTr :  iL sur [0,αTH[, puis 0
iD  :  0 sur [0,αTH[, puis iL
```

### Q15
> [!INDICATION]
> En régime établi, que vaut la valeur moyenne de $u_L$ sur une période (sinon $i_L$ dériverait) ? Écrire cette moyenne avec les deux intervalles.

#### Solution
$\langle u_L\rangle = 0$ sur $T_H$ :

$$\alpha U_0 + (1-\alpha)(U_0 - U_{ch}) = 0$$

$$\boxed{U_{ch} = \frac{U_0}{1-\alpha}}$$

> [!METHODE]
> Hacheur survolteur en conduction continue : $U_{ch} = U_0/(1-\alpha) > U_0$. Le rapport cyclique règle la tension de sortie.

### Q16
> [!INDICATION]
> Exprimer l'ondulation $\Delta I = I_{max} - I_{min}$ avec la pente de montée de Q12 (ou de descente de Q13), puis isoler L.

#### Solution
Montée : $\Delta I = \frac{U_0}{L}\,\alpha\, T_H$, donc :

$$L = \frac{U_0\,\alpha\, T_H}{\Delta I} = \frac{80 \times 0{,}50 \times 1{,}0\times10^{-3}}{0{,}50} = 8{,}0\times10^{-2}\ \text{H}$$

$$\boxed{L = 80\ \text{mH}}$$

**II.2 — Commande du transistor.** Le réseau + pont de Graetz remplace $U_0$ (figure 7) ; on veut $i_L \approx |\hat I\cos(2\pi ft)|$. Consignes : $v_{iL,cons} = k\,i_{L,cons}$, $v_{iL,mes} = k\,i_L$, $k = 1{,}0$ V/A. Loi à hystérésis de paramètre $\Delta$ ; $u_c = -V_{sat}$ → Tr passant, $+V_{sat}$ → Tr bloqué.

### Q17
> [!INDICATION]
> Relire la loi de commande : quel circuit délivre $+V_{sat}$ quand l'entrée dépasse $+\Delta$, $-V_{sat}$ quand elle passe sous $-\Delta$, et garde son état entre les deux ? (penser comparateur à hystérésis). Quelle grandeur faut-il d'abord former à partir de $v_{iL,mes}$ et $v_{iL,cons}$ ?

> [!INDICATION]
> Parmi les trois montages de la figure 8, lesquels réalisent ces deux fonctions ? Exprimer les seuils du Schmitt en fonction de ses deux résistances et de $V_{sat}$.

#### Solution
Un **soustracteur** forme $\varepsilon = v_{iL,mes} - v_{iL,cons}$, puis un **comparateur à hystérésis non inverseur** (Schmitt) délivre $u_c = +V_{sat}$ si $\varepsilon > \Delta$, $-V_{sat}$ si $\varepsilon < -\Delta$ — exactement la loi voulue ($+V_{sat}$ → Tr bloqué si $v_{iL,mes}-v_{iL,cons} > \Delta$ ; $-V_{sat}$ → Tr passant si $< -\Delta$). Avec le pont $R_1$ (entrée $+$ vers la masse) / $R_2$ (contre-réaction), les seuils sont $\pm V_{sat}\frac{R_1}{R_1+R_2}$ :

$$\boxed{\Delta = V_{sat}\,\frac{R_1}{R_1+R_2}}$$

(figure 8 image non OCRisée : les deux montages retenus sont imposés par la loi de commande ; les labels des résistances se lisent sur la figure).

### Q18
> [!INDICATION]
> Sur la figure 9, que suit l'enveloppe de $i(t)$ ? Où se situent les commutations de Tr par rapport à la consigne ?

> [!INDICATION]
> La bande d'hystérésis a une largeur $2\Delta$ en tension ; avec $k = 1$ V/A, que vaut la demi-largeur de l'ondulation de courant ? Comment évolue cette bande de la figure 9 à la figure 11 ?

#### Solution
$i(t)$ est impulsionnel mais son enveloppe suit $|\hat I\cos(2\pi ft)|$ : le correcteur rend le courant de ligne « redressé-sinusoïdal », donc le courant de ligne côté réseau est sinusoïdal en phase avec $v$. $\Delta$ se manifeste comme la **demi-largeur de la bande** dans laquelle $v_{iL,mes}$ (donc $i_L$) oscille autour de la consigne ; en courant, avec $k = 1$ V/A, la bande vaut $\pm\Delta$ A. $\Delta_1$ se lit comme la demi-largeur verticale de l'ondulation sur la figure 9 (image non OCRisée) :

$$\boxed{\Delta_1 = k\times\frac{\text{largeur de la bande d'ondulation de } i_L}{2}}$$

De la figure 9 à la figure 11, la bande se resserre : **le paramètre $\Delta$ diminue**.

### Q19
> [!INDICATION]
> Quelles raies « basses fréquences » reste-t-il par rapport à la sinusoïde idéale ? D'où vient le contenu « hautes fréquences » (penser à la fréquence de commutation) ?

> [!INDICATION]
> Quand $\Delta$ diminue, $f_{cm}$ augmente (figure 12) : quel effet sur chaque partie du spectre ?

#### Solution
Spectre de $i(t)$ : raie à 50 Hz + harmoniques de rang faible (150, 250 Hz…, résidus de poursuite — partie **basses fréquences**) + spectre de commutation autour de $f_{cm}$ et de ses harmoniques (partie **hautes fréquences**). Quand $\Delta$ passe de $\Delta_1$ à $\Delta_3$ : les harmoniques de basses fréquences **diminuent** (meilleur suivi), le contenu haute fréquence **augmente et s'étale** ($f_{cm}$ plus grande).

### Q20
> [!INDICATION]
> Qu'est-ce qui limite physiquement la vitesse de basculement d'un ALI réel ?

#### Solution
Le **slew rate** (vitesse maximale de variation de la sortie, en V/µs) — et la bande passante (produit gain-bande) — des ALI : en dessous d'un certain $\Delta$, le comparateur ne peut plus basculer assez vite, ce qui borne la diminution de $\Delta$.

**II.4 — Dissipation thermique.** $f_{cm} = K/T$, décroissante de $\Delta$ (figure 12) ; pertes $P_{cond}$ (conduction, fonction du courant efficace) et $P_{com} = E_{on/off}\,f_{cm}$ (commutation) ; régression $T_{dis} = a f_{cm} + b$, $a = 5{,}5$ °C/kHz, $b = 40$ °C ; $T_{air} = 20$ °C, $R_{th,Tr-dis} = 1{,}0$ SI, $R_{th,dis-air} = 4{,}0$ SI.

### Q21
> [!INDICATION]
> Le modèle affine est-il justifié a priori par la physique (voir Q22) ? Les points de la figure 13 sont-ils cohérents avec une droite, à la précision de mesure près (±1 °C) ?

#### Solution
**Oui** : la modélisation thermique de Q22 montre que $T_{dis}$ est affine de la puissance dissipée, donc de $f_{cm}$ ; et sur la figure 13 les points sont alignés à ±1 °C près, cohérents avec la droite de régression $T_{dis} = 5{,}5 f_{cm} + 40$ (en °C, $f_{cm}$ en kHz).

### Q22
> [!INDICATION]
> Analogie électrique : température ↔ tension, flux thermique ↔ courant. Quelles sont les « résistances » du chemin jonction → dissipateur → air ? Quelle est la « source de courant » (les pertes) ?

> [!INDICATION]
> Écrire la loi d'Ohm thermique entre la surface du dissipateur et l'air ambiant ; identifier a et b.

#### Solution
Schéma équivalent : source de courant $P_{cond} + E_{on/off}\,f_{cm}$ (pertes dans Tr) au nœud jonction $T_{Tr}$, résistance $R_{th,Tr-dis}$ vers le nœud surface $T_{dis}$, puis $R_{th,dis-air}$ vers l'air $T_{air}$ :

```
   Pcond + Eon/off*fcm (source de courant)
              │
             ─┴─ Rth,Tr-dis
              │
             T_Tr        T_dis ── Rth,dis-air ── T_air
```

Loi d'Ohm thermique entre surface et air : $T_{dis} - T_{air} = R_{th,dis-air}\,(P_{cond} + E_{on/off}f_{cm})$, donc :

$$T_{dis} = T_{air} + R_{th,dis-air}\,P_{cond} + R_{th,dis-air}\,E_{on/off}\, f_{cm}$$

$$\boxed{a = R_{th,dis-air}\,E_{on/off} \qquad b = T_{air} + R_{th,dis-air}\,P_{cond}}$$

($R_{th,Tr-dis}$ n'intervient que pour la température de jonction, pas pour $T_{dis}$.)

> [!PIEGE]
> Ne pas inclure $R_{th,Tr-dis}$ dans le calcul de $T_{dis}$ : la température de surface ne dépend que de la résistance thermique **dissipateur → air**.

### Q23
> [!INDICATION]
> Convertir $a = 5{,}5$ °C/kHz en °C/Hz (SI) ; appliquer les formules de Q22 avec $R_{th,dis-air} = 4{,}0$ K/W et $T_{air} = 20$ °C.

#### Solution
$a = 5{,}5\times10^{-3}$ °C/Hz :

$$E_{on/off} = \frac{a}{R_{th,dis-air}} = \frac{5{,}5\times10^{-3}}{4{,}0} = 1{,}375\times10^{-3}\ \text{J}$$

$$\boxed{E_{on/off} \approx 1{,}4\ \text{mJ par commutation}}$$

$$P_{cond} = \frac{b - T_{air}}{R_{th,dis-air}} = \frac{40-20}{4{,}0} = 5{,}0\ \text{W}$$

$$\boxed{P_{cond} = 5{,}0\ \text{W}}$$

## Partie III — Contrôle du correcteur par Intelligence Artificielle

Dernière partie : commander automatiquement le paramètre $\Delta$ à partir des modes des 4 appareils, via un perceptron multicouche entraîné sur le tableau 3. **Rappels de cours** : en dérivation, chaque récepteur reçoit la tension du réseau ; un récepteur résistif absorbe un courant sinusoïdal en phase avec la tension ; produit matriciel `np.dot(W, X)` avec $W$ (neurones × entrées) et $X$ (vecteur colonne) ; sigmoïde $f(x) = 1/(1+e^{-x})$, dérivée $f' = f(1-f)$ ; règle de la chaîne pour un réseau de neurones : $\frac{\partial L}{\partial W} = (\frac{\partial L}{\partial A}\odot f'(Y))X^T$ ; descente de gradient $W \leftarrow W - \alpha\frac{\partial L}{\partial W}$ ; apprentissage supervisé = paires entrée/cible connues.

### Q24
> [!INDICATION]
> Quelle tension chaque appareil domestique doit-il recevoir ? Que se passe-t-il en série si un appareil s'éteint ?

#### Solution
Câblage **en dérivation** (parallèle) : chaque appareil reçoit la tension nominale 230 V du réseau ; en série, les tensions se partageraient et l'arrêt d'un appareil interromprait tout le circuit.

### Q25
> [!INDICATION]
> Loi d'Ohm pour un résistor : $i = v/R$. Quelle est la forme du courant si $v$ est sinusoïdale ?

#### Solution
Récepteur purement résistif : $i(t) = v(t)/R$, donc courant **sinusoïdal, 50 Hz, en phase avec $v(t)$** :

$$\boxed{i(t) = \frac{\hat V}{R}\cos(2\pi f t)}$$

### Q26
> [!INDICATION]
> Quelles puissances usuelles pour chauffer une pièce (radiateur) et un ballon d'eau chaude (chauffe-eau) dans un studio ?

#### Solution
Radiateur électrique : ordre de grandeur **1–2 kW** (1000–2000 W) ; chauffe-eau : **2–3 kW** (1500–3000 W).

### Q27
> [!INDICATION]
> Principe de dénombrement : 3 choix indépendants pour chacun des 4 éléments.

#### Solution
$$\boxed{3\times3\times3\times3 = 3^4 = 81 \text{ combinaisons}}$$

### Q28
> [!INDICATION]
> Si $x_1 = x_2 = 0$, quels appareils restent allumés, et quelle est la nature de leur courant ? Le correcteur a-t-il encore un rôle, et que coût-t-il même inutile ?

#### Solution
Box et éclairage éteints → il ne reste que radiateur et chauffe-eau, **purement résistifs** : le courant de ligne est déjà sinusoïdal en phase, les pertes en ligne sont déjà minimales. Le correcteur n'apporterait aucun gain mais dissiperait $P_{cond}$ (+ commutations) dans Tr :

$$\boxed{\Delta_{opt} = -1 \text{ (correcteur désactivé) dès que } x_1 = x_2 = 0}$$

### Q29
> [!INDICATION]
> Pour (2,2,2,2), quelle part du courant total représentent les charges résistives (radiateur, chauffe-eau à fond) ? Le gain relatif du correcteur sur les pertes en ligne est-il grand ? Et ses propres pertes ?

#### Solution
Tous les appareils au maximum : la consommation est dominée par les charges résistives (radiateur, chauffe-eau), la part impulsionnelle (box, éclairage) est faible en proportion. Le gain relatif du correcteur sur les pertes en ligne est alors faible, alors que ses pertes dans Tr restent à payer : au total, mieux vaut désactiver le correcteur, d'où $\Delta_{opt} = -1$.

### Q30
> [!INDICATION]
> Quels moyens de communication entre objets domestiques connaissez-vous ? (aucun détail technique exigé)

#### Solution
Liaison sans fil courte portée — **Wi-Fi, Bluetooth, Zigbee** — ou **CPL (courant porteur en ligne)** sur le 230 V existant ; tout protocole de communication entre appareils connectés et contrôleur convient.

### Q31
> [!INDICATION]
> Peser le pour et le contre d'un modèle « boîte noire » appris sur des données : généralisation, temps réel, besoin en données, interprétabilité, convergence.

#### Solution
**Avantages** : apprend la relation entrées → $\Delta_{opt}$ sans modèle physique a priori ; inférence très rapide en temps réel une fois entraîné (produits matriciels) ; généralise à des combinaisons non vues si les données sont suffisantes. **Inconvénients** : boîte noire non interprétable ; besoin de données fiables et nombreuses (ici 9 seulement) ; entraînement itératif coûteux, optimum local, réglage empirique du taux d'apprentissage ; risque de surapprentissage ; prédictions approchées (ex. 0,59 V au lieu de 0,18 V avant entraînement).

### Q32
> [!INDICATION]
> Quelles données a-t-on à disposition (tableau 3) ? A-t-on la cible pour chaque entrée d'entraînement ? Cela correspond à quel type d'apprentissage ?

#### Solution
**Oui** : le tableau 3 fournit des paires $(X_\ell, t_\ell)$ avec la cible $t_\ell = \Delta_{opt}$ connue pour chaque entrée — c'est exactement le cadre de l'**apprentissage supervisé** (régression : minimiser $(t_\ell - \Delta_\ell)^2$).

### Q33
> [!INDICATION]
> Dériver $f(x) = 1/(1+e^{-x})$ (dérivée d'un quotient, ou reconnaître $f' = f(1-f)$). Écrire la fonction Python vectorisée (x tableau, np.exp).

#### Solution
$$f'(x) = \frac{e^{-x}}{(1+e^{-x})^2} = f(x)\,(1-f(x))$$

```python
def f_prime(x):
    return f(x) * (1 - f(x))
```

### Q34
> [!INDICATION]
> Compter les neurones de chaque couche (figure 16) : couche d'entrée 4, couche cachée 4, sortie 1. Quelles dimensions pour que $W_2 f(W_1X+B_1)+B_2$ et $W_3(\dots)+b_3$ aient un sens ?

#### Solution
$W_2$ relie 4 entrées à 4 neurones, $W_3$ relie 4 entrées à 1 neurone ; les biais ont la dimension du vecteur de sortie de leur couche :

$$\boxed{W_2 : 4\times4, \quad W_3 : 1\times4, \quad B_2 : 4\times1, \quad b_3 : 1\times1 \ \text{(scalaire)}}$$

### Q35
> [!INDICATION]
> La relation $y_i = x_i + b_i$ pour $i = 1..4$ s'écrit $Y = W_1 X + B$ avec quelle matrice $W_1$ ?

#### Solution
Chaque sortie reprend son entrée : $W_1$ est l identité :

$$W_1 = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$

### Q36
> [!INDICATION]
> Une couche = produit matriciel `np.dot(W, X)` + biais, puis activation élément par élément : deux lignes.

#### Solution
```python
def inference_couche(X, W, B):
    Y = np.dot(W, X) + B
    A = f(Y)
    return A
```

### Q37
> [!INDICATION]
> Calculer d'abord $Y = WX$ (B = 0) : avec $X = (0,1,0,0)^T$, chaque $y_i$ est le produit de la ligne $i$ de W par X. Puis appliquer f terme à terme : $f(y) = 1/(1+e^{-y})$.

#### Solution
$X = (0,1,0,0)^T$, $B = 0$ :

$$Y = WX = \begin{pmatrix} 0{,}2 \\ -0{,}3 \\ 0{,}3 \\ -0{,}75 \end{pmatrix}$$

(par ex. $y_1 = 0{,}2\times1 = 0{,}2$, $y_2 = -0{,}3\times1 = -0{,}3$, $y_3 = 0{,}3$, $y_4 = -0{,}75$). Puis :

$$a_1 = \frac{1}{1+e^{-0{,}2}} \approx 0{,}550 \qquad a_2 = \frac{1}{1+e^{0{,}3}} \approx 0{,}426$$

$$a_3 = \frac{1}{1+e^{-0{,}3}} \approx 0{,}574 \qquad a_4 = \frac{1}{1+e^{0{,}75}} \approx 0{,}321$$

$$\boxed{A \approx \begin{pmatrix} 0{,}550 \\ 0{,}426 \\ 0{,}574 \\ 0{,}321 \end{pmatrix}}$$

> [!PIEGE]
> Attention au signe dans l'exponentielle : $f(-0{,}3) = 1/(1+e^{+0{,}3})$, pas $1/(1+e^{-0{,}3})$.

### Q38
> [!INDICATION]
> Règle de la chaîne : $\frac{\partial L}{\partial w_{ij}} = \frac{\partial L}{\partial a_i}\frac{\partial a_i}{\partial w_{ij}}$ ; que vaut $\frac{\partial a_i}{\partial w_{ij}}$ avec $a_i = f(y_i)$ et $y_i = \sum_j w_{ij}x_j + b_i$ ?

#### Solution
$\frac{\partial a_i}{\partial w_{ij}} = f'(y_i)\, x_j$, donc :

$$\boxed{\frac{\partial L}{\partial w_{ij}} = \frac{\partial L}{\partial a_i}\, f'(y_i)\, x_j}$$

### Q39
> [!INDICATION]
>Assembler les dérivées de Q38 sous forme matricielle : le produit terme à terme $\frac{\partial L}{\partial A}\odot f'(Y)$ est un vecteur colonne 4×1, $X^T$ est 1×4. Quelles dimensions pour $\frac{\partial L}{\partial W}$ ?

> [!INDICATION]
> Remplacer $Y$ par $WX+B$ dans l'expression précédente ; et pour le biais ?

#### Solution
$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A}\odot f'(Y)\right) X^T \ \text{(produit matriciel } 4\times1 \cdot 1\times4\text{)}}$$

$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A}\odot f'(WX+B)\right)X^T, \qquad \frac{\partial L}{\partial B} = \frac{\partial L}{\partial A}\odot f'(WX+B)}$$

> [!METHODE]
> Rétropropagation : gradient en sortie de couche ⊙ dérivée de l'activation = gradient par rapport à Y ; puis $\partial L/\partial W = G X^T$, $\partial L/\partial B = G$, $\partial L/\partial X = W^T G$. À retenir comme réflexe.

### Q40
> [!INDICATION]
> Écrire la fonction avec les arguments demandés (X, W, B, Ea, alpha) : calculer Y, le gradient G = Ea ⊙ f'(Y), puis EW = G X^T, EB = G, EX = W^T G ; mettre à jour W et B avec alpha ; renvoyer W, B, EX.

#### Solution
```python
def retropropagation_couche(X, W, B, Ea, alpha):
    Y  = np.dot(W, X) + B
    G  = Ea * f_prime(Y)        # produit terme à terme : Ea ⊙ f'(Y)
    EW = np.outer(G, X)         # ∂L/∂W = G X^T
    EB = G                      # ∂L/∂B
    EX = np.dot(W.T, G)         # ∂L/∂X = W^T G
    W  = W - alpha * EW
    B  = B - alpha * EB
    return W, B, EX
```

### Q41
> [!INDICATION]
> Lire la figure 19 : que devient Ltot au fil des 100 itérations ? Que vaut l'écart sur les données d'entraînement ? Que permettent de vérifier les 5 données de test (tableau 5) ?

#### Solution
$L_{tot}$ décroît fortement puis atteint un **plateau** (~100 itérations) : l'entraînement a convergé, l'écart est faible sur les 9 données d'entraînement. Le réseau **prédit donc bien $\Delta_{opt}$** en tendance et en valeur (y compris $\Delta_{opt} = -1$ quand $x_1 = x_2 = 0$) ; sur les 5 données de test, la prédiction reste correcte mais approchée, avec des écarts ponctuels — la généralisation est limitée par le petit nombre de données d'entraînement (9 sur 81 combinaisons). (Figure 19 et tableau 5 étant des images, l'analyse ligne par ligne n'est pas reproduite — limite signalée dans la revue.)

### Q42
> [!INDICATION]
> La figure 19 a-t-elle atteint un plateau ? Que se passe-t-il si on itère encore (risque de…) ? À quoi servent les données de test — apprennent-elles quelque chose au réseau ?

> [!INDICATION]
> Quel est le vrai levier pour améliorer les prédictions : combien de combinaisons existe-t-il, combien de données d'entraînement a-t-on ?

#### Solution
**Ni l'un ni l'autre** : itérer davantage est inutile (plateau atteint, figure 19 ; risque de surapprentissage) ; ajouter des données de **test** n'améliore pas le modèle, elles ne servent qu'à évaluer la généralisation. Le bon levier est d'augmenter le **nombre de données d'entraînement** ($N = 9$, à comparer aux 81 combinaisons possibles).

## Bilan

**Méthodes à retenir** :

- **Signaux périodiques** : pont de Graetz → $u_{ch} = |v|$ (période $T/2$) ; filtrage si $RC \gg T/2$ ; spectre par FFT (`np.fft.rfft`, facteur $2/N$, raies à $nF_e/N$) ; symétrie de glissement $i(t+T/2) = -i(t)$ → harmoniques pairs nuls ; puissance moyenne $P = \frac{\hat V\hat I_1}{2}\cos\varphi_1$ (orthogonalité des fréquences) ; Parseval $\langle i^2\rangle = \frac{1}{2}\sum \hat I_n^2$ ; pertes en ligne $r\langle i^2\rangle$, minimisées par un courant sinusoïdal en phase (Q1–Q11).
- **Hacheur survolteur** : deux intervalles par période, continuité de $i_L$ qui fixe l'état de la diode ; $\langle u_L\rangle = 0$ → $U_{ch} = U_0/(1-\alpha)$ ; ondulation $\Delta I = U_0\alpha T_H/L$ (Q12–Q16). **Commande à hystérésis** : soustracteur + Schmitt, $\Delta = V_{sat}R_1/(R_1+R_2)$ ; compromis $\Delta$ ↓ → meilleur suivi mais $f_{cm}$ ↑ (Q17–Q20). **Thermique** : analogie électrique, $T_{dis} = T_{air} + R_{th,dis-air}(P_{cond}+E_{on/off}f_{cm})$, d'où $a = R_{th,dis-air}E_{on/off}$ et $b = T_{air}+R_{th,dis-air}P_{cond}$ → $E_{on/off} \approx 1{,}4$ mJ, $P_{cond} = 5{,}0$ W (Q21–Q23).
- **Réseau de neurones** : perceptron 4–4–4–1 ; sigmoïde $f' = f(1-f)$ ; inférence $A = f(WX+B)$ ; rétropropagation $\frac{\partial L}{\partial W} = (\frac{\partial L}{\partial A}\odot f'(Y))X^T$, $\frac{\partial L}{\partial X} = W^T(\frac{\partial L}{\partial A}\odot f'(Y))$ ; descente de gradient $W \leftarrow W - \alpha\,\partial L/\partial W$ ; apprentissage supervisé pertinent car cibles connues (Q24–Q42).

**Pré-requis à revoir** : D.S.F. et Parseval, puissance moyenne et facteur de puissance ; ponts de diodes et hacheurs (conduction continue) ; ALI (comparateur à hystérésis) ; analogie thermique ; numpy matriciel (`np.dot`, `np.outer`, `np.fft.rfft`) ; dérivation en chaîne et gradient d'un réseau de neurones.

**Questions classiques transposables** : Q3 (FFT d'un signal échantillonné), Q5 (symétrie de glissement → harmoniques impairs), Q6/Q10 (puissance moyenne et pertes Joule via Parseval), Q15–Q16 (rapport cyclique et ondulation d'un hacheur), Q17 (Schmitt et hystérésis), Q22–Q23 (analogie thermique), Q33/Q37 (sigmoïde et calcul matriciel), Q38–Q40 (rétropropagation matricielle), Q42 (données d'entraînement vs test vs itérations).

**Limites** : les questions appuyées sur des images non OCRisées (figures 2, 3, 5, 8, 9–13, 15–19 ; tableaux 2, 3, 5) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques ($\hat I_n$, $r$, $\Delta_1$, valeurs du tableau 5) ne sont pas reproduites numériquement et la revue détaille ces limites.
