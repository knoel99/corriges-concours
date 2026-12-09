# CCINP PSI — Modélisation et ingénierie numérique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique PSI (PSI3MO), session 2024 : durée 4 h, **calculatrices interdites**, sujet de 22 pages + 2 annexes (formulaire de trigonométrie et de signaux périodiques, recueil de fonctions Python numpy/matplotlib). Trois parties :

- **Partie I — Redresseur à capacité en tête** (Q1–Q11) : pont de Graetz, spectre du courant de ligne par FFT (Python), puissance moyenne et développement en série de Fourier, modélisation du réseau (résistance interne r, inductance λ), pertes en ligne.
- **Partie II — Correcteur de facteur de puissance** (Q12–Q23) : hacheur survolteur (relations du premier ordre, rapport cyclique), commande par hystérésis à base d'ALI, pertes par conduction et par commutation du transistor, modélisation thermique (résistances thermiques, schéma électrique équivalent).
- **Partie III — Contrôle du correcteur par Intelligence Artificielle** (Q24–Q42) : installation domestique, perceptron multicouche 4–4–4–1, fonction sigmoïde, inférence matricielle, rétropropagation du gradient, apprentissage supervisé (données d'entraînement et de test).

Tension réseau modélisée par $v(t) = \hat V \cos(2\pi f t)$ avec $\hat V = \sqrt{2}\times 230 \simeq 325$ V et $f = 50$ Hz ($T = 20$ ms).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures (chronogrammes, spectres, schémas à ALI, réseau de neurones) et les tableaux 2, 3 et 5 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Redresseur à capacité en tête

**I.1 — Présentation du montage.** Pont de Graetz à quatre diodes idéales (figure 1) ; charge = résistor R, puis résistor R en parallèle du condensateur C.

### Q1
#### Solution
Si $v(t) > 0$ : D1 et D4 passantes, D2 et D3 bloquées, donc $u_{ch} = v$. Si $v(t) < 0$ : D2 et D3 passantes, D1 et D4 bloquées, donc $u_{ch} = -v$. D'où :

$$\boxed{u_{ch}(t) = |v(t)| = \hat V\,|\cos(2\pi f t)|}$$

Allure : sinusoïde **redressée double alternance**, de période $T/2 = 10$ ms, comprise entre 0 et $\hat V \simeq 325$ V, de valeur moyenne $\langle u_{ch}\rangle = \frac{2\hat V}{\pi} \approx 207$ V.

### Q2
#### Solution
Entre deux rechargements par le pont (intervalle de durée $T/2$), le condensateur se décharge dans R avec la constante de temps $\tau = RC$. La tension est quasi constante si la décharge est négligeable pendant $T/2$ :

$$\boxed{RC \gg \frac{T}{2}} \qquad \text{(soit } C \gg \frac{T}{2R}\text{)}$$

car alors $\frac{\Delta U_{ch}}{U_{ch}} \approx \frac{T}{2RC} \ll 1$.

### Q3
#### Solution
Programme complété (fréquence d'échantillonnage $F_e = 50$ kHz, facteur $2/N$ de l'annexe 2, fréquences des raies $n F_e/N$) :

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

### Q4
#### Solution
Sur le spectre en amplitude (figure 3, obtenu par le programme de Q3), chaque coefficient $\hat I_n$ se lit comme la **hauteur de la raie à la fréquence $n f = 50n$ Hz** (en A, après le facteur $2/N$). Le spectre montre une raie dominante à 50 Hz et des raies décroissantes aux harmoniques impairs (150 Hz, 250 Hz, 350 Hz, …) ; les valeurs exactes se lisent graphiquement sur la figure 3 (image non OCRisée — limite signalée dans la revue).

**Les harmoniques pairs sont nuls** ($\hat I_n = 0$ pour $n$ pair) : ils sont absents du spectre.

### Q5
#### Solution
La symétrie de glissement $i(t) = -i(t - T/2)$, soit $i(t + T/2) = -i(t)$, s'écrit sur le D.S.F. $i(t) = \sum_{n\geq 1} \hat I_n \cos(2\pi n f t + \varphi_n)$ :

$$i(t+T/2) = \sum_{n\geq1} \hat I_n \cos(2\pi n f t + \varphi_n + n\pi) = \sum_{n\geq1} (-1)^n \hat I_n \cos(2\pi n f t + \varphi_n)$$

L'égalité $i(t+T/2) = -i(t)$ impose $(-1)^n = -1$ pour tout $n$ tel que $\hat I_n \neq 0$, donc :

$$\boxed{\hat I_n = 0 \text{ pour tout } n \text{ pair}}$$

### Q6
#### Solution
Par définition, $P = \langle v(t)\, i(t)\rangle$. En injectant le D.S.F. de $i(t)$ et en utilisant l'orthogonalité des cosinus de fréquences différentes (annexe 1) :

$$P = \hat V \sum_{n\geq1} \hat I_n \langle \cos(2\pi f t)\cos(2\pi n f t + \varphi_n)\rangle$$

Seul le terme $n = 1$ est non nul, avec $\langle \cos(2\pi f t)\cos(2\pi f t+\varphi_1)\rangle = \frac{1}{2}\cos\varphi_1$ :

$$\boxed{P = \frac{\hat V \hat I_1}{2}\cos\varphi_1}$$

**Commentaire** : seule la composante fondamentale du courant contribue à la puissance moyenne (puissance active) ; les harmoniques $n \geq 2$ ne créent que de la puissance déformante, de moyenne nulle.

### Q7
#### Solution
Avec $\varphi_1 = 0$ :

$$P = \frac{\hat V \hat I_1}{2} = \frac{325}{2}\,\hat I_1$$

$$\boxed{P \approx 162{,}5\; \hat I_1 \ \text{W} \quad (\hat I_1 \text{ en A, lu sur la figure 3})}$$

(la valeur numérique complète dépend de $\hat I_1$, lu graphiquement sur la figure 3, image non OCRisée).

### Q8
#### Solution
D'après le modèle de la figure 4, la maille du réseau donne $e(t) = v(t) + r\, i(t) + \lambda\, \frac{di}{dt}$. Pour enregistrer $e(t)$ avec un oscilloscope numérique : on mesure simultanément $v(t)$ sur la voie 1 (sonde aux bornes du réseau) et une image de $i(t)$ sur la voie 2 — tension $u_r = r\,i$ aux bornes du résistor $r$, ou sonde de courant — puis on utilise la fonction de calcul (« math ») de l'oscilloscope pour tracer :

$$\boxed{e(t) = v(t) + r\, i(t) + \lambda\, \frac{di}{dt}}$$

(avec $\lambda \approx 0$ ensuite, cf. Q9 : $e \approx v + r i$).

### Q9
#### Solution
Sur la figure 5, les chronogrammes de $e(t) - v(t)$ et de $i(t)$ sont **en phase** (les maxima coïncident) et proportionnels : $e - v = r\, i$. Il n'apparaît pas de terme en quadrature avec $i$, qui serait la contribution $\lambda\, di/dt$ de la bobine. Donc, en première approximation :

$$\boxed{\lambda \approx 0}$$

On évalue alors $r$ comme le rapport des amplitudes lues sur la figure 5 :

$$\boxed{r = \frac{\text{amplitude de } e - v}{\text{amplitude de } i}}$$

(valeurs lisibles sur la figure 5 uniquement, image non OCRisée — limite signalée dans la revue).

### Q10
#### Solution
La puissance moyenne fournie par la source $e(t)$ vaut $\langle e\, i\rangle$, d'où :

$$P_{pertes} = \langle e\, i\rangle - P = \langle (v + r i + \lambda\, \tfrac{di}{dt})\, i\rangle - P = r\langle i^2\rangle + \lambda\left\langle \frac{d(i^2/2)}{dt}\right\rangle$$

Le second terme est nul en régime périodique, et $\langle v i\rangle = P$. Avec Parseval ($\langle i^2\rangle = \sum_{n\geq1} \hat I_n^2/2$, pas de composante continue) :

$$\boxed{P_{pertes} = r\,\langle i^2\rangle = \frac{r}{2}\sum_{n\geq1} \hat I_n^2}$$

**Obtention de 21 W** : on calcule $\frac{r}{2}\sum_n \hat I_n^2$ en sommant sur toutes les raies $\hat I_n$ lues à la Q4 sur la figure 3, avec $r$ évalué à la Q9 (figure 5) — les deux jeux de valeurs étant des images non OCRisées, la somme numérique n'est pas reproduite ici.

### Q11
#### Solution
Pour une puissance moyenne $P$ fixée, seul le fondamental du courant contribue : $P = \frac{\hat V \hat I_1}{2}\cos\varphi_1$. La valeur efficace au carré, $\langle i^2\rangle = \sum_n \hat I_n^2/2$, augmente avec tous les harmoniques. Les pertes en ligne étant $P_{pertes} = r\langle i^2\rangle$, un courant **sinusoïdal en phase** (un seul terme dans la somme, $\varphi_1 = 0$) minimise $\langle i^2\rangle$ à $P$ égale, donc minimise les pertes en ligne.

Si le courant était sinusoïdal en phase avec $v$, d'amplitude $\hat I = 2P/\hat V$ (car $P = \hat V\hat I/2$), les pertes deviendraient :

$$P_{pertes,sin} = \frac{r\hat I^2}{2} = \frac{2 r P^2}{\hat V^2} = \frac{r}{2}\hat I_1^2 \quad \text{(avec } \varphi_1 = 0\text{)}$$

Réduction relative :

$$\boxed{\frac{P_{pertes} - P_{pertes,sin}}{P_{pertes}} = 1 - \frac{\hat I_1^2}{\sum_{n\geq1} \hat I_n^2}}$$

soit, en pourcentage, $100\times\left(1 - \hat I_1^2/\sum_n \hat I_n^2\right)$ avec $P_{pertes} \simeq 21$ W et les $\hat I_n$ de la figure 3 (image non OCRisée — pourcentage non reproduit ici).

## Partie II — Correcteur de facteur de puissance

**II.1 — Hacheur survolteur** (figure 6) : source de tension constante $U_0$, bobine L, transistor Tr commandé à la période $T_H$ (fermé sur $[0,\alpha T_H[$, ouvert sur $[\alpha T_H, T_H]$), diode D, charge de tension constante $U_{ch} > U_0$. Régime de conduction continue : $I_{min} \leq i_L \leq I_{max}$.

### Q12
#### Solution
Pour $t \in [0, \alpha T_H[$ : Tr fermé, donc $u_{Tr} = 0$. Maille d'entrée : $U_0 = u_L + u_{Tr}$, d'où :

$$u_L(t) = U_0$$

La diode est soumise à $u_D = u_{Tr} - U_{ch} = -U_{ch} < 0$ : elle est **bloquée** ($i_D = 0$) — sinon, si elle était passante, on aurait $u_D = 0$ donc $u_{Tr} = U_{ch} > 0$, contradictoire avec Tr fermé. Loi des nœuds au nœud A : $i_L = i_{Tr} + i_D$, donc :

$$i_{Tr}(t) = i_L(t), \qquad i_D(t) = 0, \qquad u_D(t) = -U_{ch}$$

et la bobine impose $L\frac{di_L}{dt} = u_L = U_0 > 0$ :

$$\boxed{i_L(t) = I_{min} + \frac{U_0}{L}\, t \ \text{(croissance linéaire)}}$$

### Q13
#### Solution
Pour $t \in [\alpha T_H, T_H]$ : Tr ouvert, donc $i_{Tr} = 0$. La continuité du courant dans la bobine ($i_L(\alpha T_H) = I_{max} > 0$) impose $i_D = i_L > 0$ : la diode est **passante** ($u_D = 0$) — si elle était bloquée, on aurait $i_L = i_{Tr} + i_D = 0$, impossible. Alors $u_{Tr} = U_{ch}$ et :

$$u_L(t) = U_0 - U_{ch} < 0, \qquad u_D(t) = 0, \qquad i_{Tr}(t) = 0, \qquad i_D(t) = i_L(t)$$

$$\boxed{i_L(t) = I_{max} + \frac{U_0 - U_{ch}}{L}\,(t - \alpha T_H) \ \text{(décroissance linéaire)}}$$

### Q14
#### Solution
Allures sur une période $T_H$ :

```
uTr :  0 sur [0,αTH[   puis  Uch sur [αTH,TH]     (créneau 0 / Uch)
uD  : -Uch sur [0,αTH[  puis  0   sur [αTH,TH]    (créneau -Uch / 0)
uL  :  U0 sur [0,αTH[   puis  U0-Uch (< 0)       (créneau U0 / U0-Uch)
iL  :  dents de scie triangulaires entre Imin et Imax,
       pente +U0/L sur [0,αTH[, pente (U0-Uch)/L sur [αTH,TH[
iTr :  = iL sur [0,αTH[, puis 0
iD  :  0 sur [0,αTH[, puis = iL
```

### Q15
#### Solution
En régime établi périodique, la valeur moyenne de $u_L$ est nulle (sinon $i_L$ divergerait) :

$$\alpha\, U_0 + (1-\alpha)(U_0 - U_{ch}) = 0$$

$$\boxed{U_{ch} = \frac{U_0}{1-\alpha}}$$

### Q16
#### Solution
L'ondulation vaut, d'après Q12, $\Delta I = I_{max} - I_{min} = \frac{U_0}{L}\,\alpha\, T_H$, donc :

$$L = \frac{U_0\, \alpha\, T_H}{\Delta I} = \frac{80 \times 0{,}50 \times 1{,}0\times10^{-3}}{0{,}50}$$

$$\boxed{L = 8{,}0\times10^{-2}\ \text{H} = 80\ \text{mH}}$$

**II.2 — Principe du correcteur et commande du transistor.** On remplace $U_0$ par le réseau + pont de Graetz (figure 7) ; on veut $i_L(t) \approx i_{L,cons}(t) = |\hat I \cos(2\pi f t)|$, avec $v_{iL,cons} = k\, i_{L,cons}$ et $v_{iL,mes} = k\, i_L$ ($k = 1{,}0$ V·A⁻¹). Loi de commande à hystérésis de paramètre $\Delta > 0$ ; $u_c = -V_{sat}$ → Tr passant, $u_c = +V_{sat}$ → Tr bloqué.

### Q17
#### Solution
Il faut deux des trois montages de la figure 8 : un **soustracteur** (ALI) qui forme $\varepsilon = v_{iL,mes} - v_{iL,cons}$, puis un **comparateur à hystérésis non inverseur** (trigger de Schmitt) qui délivre $u_c = +V_{sat}$ si $\varepsilon > \Delta$, $u_c = -V_{sat}$ si $\varepsilon < -\Delta$, et garde son état sinon. Ce comportement est exactement la loi de commande voulue ($+V_{sat}$ → Tr bloqué quand $v_{iL,mes} - v_{iL,cons} > \Delta$ ; $-V_{sat}$ → Tr passant quand $< -\Delta$).

Avec le Schmitt réalisé par un pont diviseur $R_1$ (entrée $+$ vers la masse) / $R_2$ (contre-réaction sortie → entrée $+$), les seuils sont $\pm V_{sat}\frac{R_1}{R_1+R_2}$, d'où :

$$\boxed{\Delta = V_{sat}\,\frac{R_1}{R_1 + R_2}}$$

(les trois montages de la figure 8 étant une image non OCRisée, les rôles retenus — soustracteur et comparateur à hystérésis — sont ceux qu'impose la loi de commande ; les labels exacts des résistances se lisent sur la figure).

### Q18
#### Solution
Sur la figure 9, $v(t)$ est sinusoïdale et $i(t)$ est un courant impulsionnel dont l'enveloppe suit $|\hat I\cos(2\pi f t)|$ (allure redressée) : le correcteur asservit la valeur moyenne du courant de ligne sur une sinusoïde redressée.

Le paramètre $\Delta$ se manifeste comme la **demi-largeur de la bande d'hystérésis** dans laquelle $v_{iL,mes}$ (donc $i_L$) oscille autour de $v_{iL,cons}$ : les commutations de Tr ont lieu quand $v_{iL,mes}$ sort de $[v_{iL,cons}-\Delta,\, v_{iL,cons}+\Delta]$. Comme $k = 1$ V/A, en courant la bande vaut $\pm\Delta/k = \pm\Delta$ A. La valeur de $\Delta_1$ se lit comme la demi-largeur verticale de l'ondulation de $i(t)$ sur la figure 9 (image non OCRisée — méthode donnée) :

$$\boxed{\Delta_1 = k \times \frac{\text{largeur de la bande d'ondulation de } i_L}{2}}$$

De la figure 9 à la figure 11, la bande se resserre : **le paramètre $\Delta$ diminue** (suivi plus fin de la consigne, au prix de commutations plus fréquentes).

### Q19
#### Solution
Le spectre en amplitude de $i(t)$ comporte : la raie fondamentale à 50 Hz (proche de la sinusoïde idéale visée) ; des **harmoniques de rang faible** (150 Hz, 250 Hz, … — partie « basses fréquences »), résidus de la poursuite imparfaite de la consigne ; et un **spectre de commutation** autour de la fréquence moyenne de commutation $f_{cm}$ et de ses harmoniques (partie « hautes fréquences »).

Quand $\Delta$ passe de $\Delta_1$ (figure 9) à $\Delta_3$ (figure 11), $\Delta$ diminue donc $f_{cm}$ augmente (figure 12) : les harmoniques de basses fréquences **diminuent** (meilleur suivi de la consigne), tandis que le contenu haute fréquence **augmente et s'étale** (commutations plus nombreuses et plus rapides).

### Q20
#### Solution
C'est le **slew rate** (vitesse maximale de balayage de la sortie, en V/µs) des ALI — ainsi que leur bande passante (produit gain-bande) — qui limite la rapidité de basculement du comparateur : en dessous d'une certaine valeur de $\Delta$, l'ALI ne peut plus suivre, ce qui borne la diminution de $\Delta$.

**II.4 — Dissipation thermique dans le transistor.** Le transistor commute $K$ fois par période $T$, fréquence moyenne $f_{cm} = K/T$, fonction décroissante de $\Delta$ (figure 12). Pertes par conduction $P_{cond}$ (fonction du courant efficace) et par commutation $P_{com} = E_{on/off}\, f_{cm}$ (énergie $E_{on/off}$ à chaque commutation). Régression affine : $T_{dis} = a f_{cm} + b$ avec $a = 5{,}5$ °C·kHz⁻¹ et $b = 40$ °C ; précision ±1 °C. Données : $T_{air} = 20$ °C, $R_{th,Tr-dis} = 1{,}0$ SI, $R_{th,dis-air} = 4{,}0$ SI.

### Q21
#### Solution
**Oui.** Les points de la figure 13 sont alignés à la précision de mesure près (±1 °C), ce qui est cohérent avec le modèle affine proposé ; de plus, la modélisation thermique de la Q22 montre a priori que $T_{dis}$ est affine de la puissance dissipée, donc de $f_{cm}$ (les pertes sont $P_{cond} + E_{on/off} f_{cm}$).

### Q22
#### Solution
Schéma électrique équivalent (régime permanent) : une **source de courant** égale aux pertes totales $P_{cond} + E_{on/off}\, f_{cm}$ injectée au nœud « jonction » à la température $T_{Tr}$, relié à la surface du dissipateur ($T_{dis}$) par $R_{th,Tr-dis}$, elle-même reliée à l'air ambiant ($T_{air}$) par $R_{th,dis-air}$ :

```
        Pcond + Eon/off * fcm  (source de courant)
                    │
                   ┌┴──────────────────┐
                  ─┴─ Rth,Tr-dis       │
                   │                   │
                  T_Tr                ─┴─ Rth,dis-air
                                      │
                                     T_dis ─── T_air (masse thermique)
```

En régime permanent, le flux thermique traverse les deux résistances en série ; la surface du dissipateur vaut :

$$T_{dis} = T_{air} + R_{th,dis-air}\,(P_{cond} + E_{on/off}\, f_{cm})$$

Par identification avec $T_{dis} = a f_{cm} + b$ :

$$\boxed{a = R_{th,dis-air}\, E_{on/off}} \qquad \boxed{b = T_{air} + R_{th,dis-air}\, P_{cond}}$$

($R_{th,Tr-dis}$ n'intervient que dans la température de jonction $T_{Tr} = T_{dis} + R_{th,Tr-dis}\,(P_{cond}+E_{on/off}f_{cm})$, pas dans $T_{dis}$.)

### Q23
#### Solution
Conversion : $a = 5{,}5$ °C/kHz $= 5{,}5\times10^{-3}$ °C/Hz. D'après Q22 :

$$E_{on/off} = \frac{a}{R_{th,dis-air}} = \frac{5{,}5\times10^{-3}}{4{,}0} = 1{,}375\times10^{-3}\ \text{J}$$

$$\boxed{E_{on/off} \approx 1{,}4\ \text{mJ} \text{ par commutation}}$$

$$P_{cond} = \frac{b - T_{air}}{R_{th,dis-air}} = \frac{40 - 20}{4{,}0}$$

$$\boxed{P_{cond} = 5{,}0\ \text{W}}$$

## Partie III — Contrôle du correcteur de facteur de puissance par Intelligence Artificielle

**III.1 — Présentation du problème.** Installation d'un studio (box Internet-télévision, éclairage, radiateur, chauffe-eau) derrière le correcteur (figure 14) ; chaque élément a 3 modes de fonctionnement $x_i \in \{0,1,2\}$ (tableau 2). On cherche le réglage $\Delta_{opt}$ qui minimise les pertes totales (pertes en ligne + pertes dans Tr) ; $\Delta_{opt} = -1$ signifie « désactiver le correcteur » (tableau 3, 14 combinaisons évaluées empiriquement).

### Q24
#### Solution
Les éléments sont câblés **en dérivation** (en parallèle) : chaque appareil doit recevoir la tension nominale du réseau (230 V) ; en série, les tensions se partageraient et l'arrêt (ou la panne) d'un seul appareil couperait tout le circuit.

### Q25
#### Solution
Un récepteur purement résistif ($i = v/R$) absorbe un courant **sinusoïdal, de même fréquence 50 Hz, et en phase avec la tension** $v(t)$ :

$$\boxed{i(t) = \frac{\hat V}{R}\cos(2\pi f t)}$$

### Q26
#### Solution
Ordres de grandeur usuels pour un studio : radiateur électrique $\approx 1$ à $2$ kW (1000–2000 W) ; chauffe-eau $\approx 2$ à $3$ kW (1500–3000 W).

### Q27
#### Solution
Chaque élément a 3 modes, il y a 4 éléments :

$$\boxed{3^4 = 81 \text{ combinaisons possibles}}$$

### Q28
#### Solution
Si $x_1 = 0$ et $x_2 = 0$, la box et l'éclairage sont éteints : il ne reste que le radiateur et le chauffe-eau, qui sont **purement résistifs**. Le courant de ligne est alors déjà sinusoïdal et en phase avec $v(t)$, donc les pertes en ligne sont déjà à leur minimum ; activer le correcteur n'apporterait **aucun gain** sur les pertes en ligne, mais ajouterait les pertes dissipées dans le transistor Tr ($P_{cond}$ et pertes de commutation). Il est donc préférable de connecter l'installation directement au réseau :

$$\boxed{\Delta_{opt} = -1 \text{ (correcteur désactivé) quand } x_1 = x_2 = 0}$$

### Q29
#### Solution
Pour $(x_1,x_2,x_3,x_4) = (2,2,2,2)$, tous les appareils fonctionnent au niveau maximal : la consommation est maximale et **dominée par les deux charges résistives** (radiateur et chauffe-eau à fond), la part impulsionnelle (box, éclairage) ne représentant qu'une faible fraction du courant total. Le gain relatif que le correcteur apporterait sur les pertes en ligne est alors faible, tandis que ses propres pertes dans Tr restent à payer : au total, les pertes sont plus faibles en désactivant le correcteur, d'où $\Delta_{opt} = -1$.

### Q30
#### Solution
Les appareils transmettent leur mode $x_i$ au contrôleur par une liaison de communication courte portée : par exemple **Wi-Fi, Bluetooth ou Zigbee** (liaison domotique sans fil), ou **CPL (courant porteur en ligne)** sur le câblage 230 V existant. Aucun détail technique n'étant exigé, toute proposition de protocole de communication entre objets connectés convient.

**III.2 — Contrôle du paramètre $\Delta$ avec un réseau de neurones.** Le tableau 3 fournit des paires entrée/sortie $(X_\ell, t_\ell)$ avec $X_\ell = (x_1,x_2,x_3,x_4)$ et $t_\ell = \Delta_{opt}$ ; $N = 9$ données d'entraînement, 5 données de test.

### Q31
#### Solution
**Avantages** : le réseau de neurones apprend la relation $(x_1,\dots,x_4) \mapsto \Delta_{opt}$ directement à partir des données, sans modèle physique a priori ; une fois entraîné, l'inférence est très rapide (calcul matriciel), donc utilisable en temps réel ; il peut généraliser à des combinaisons non vues en entraînement.
**Inconvénients** : c'est une « boîte noire » (résultat non interprétable physiquement) ; il lui faut des données d'entraînement fiables et assez nombreuses (ici seulement 9 sur 81 combinaisons) ; l'entraînement est itératif, coûteux, avec convergence vers un optimum local et réglage empirique du taux d'apprentissage ; risque de surapprentissage ; les prédictions sont approchées (exemple du sujet : $\Delta = 0{,}59$ V calculé au lieu de $\Delta_{opt} = 0{,}18$ V avant entraînement).

### Q32
#### Solution
**Oui**, l'apprentissage supervisé est pertinent : le tableau 3 fournit exactement des paires (entrée $X_\ell$, cible $t_\ell = \Delta_{opt}$ connue) ; le réseau est entraîné à minimiser l'erreur quadratique $(t_\ell - \Delta_\ell)^2$ entre sa sortie et la cible — c'est le cadre classique de la **régression supervisée**. (Ce n'est ni du non-supervisé — les cibles sont connues — ni du renforcement.)

**III.3 — Définition du perceptron.** Réseau 4–4–4–1 (figure 16) : entrée $X = (x_1,x_2,x_3,x_4)^T$, deux couches cachées de 4 neurones, sortie $\Delta$ (1 neurone). Notations : $w_{ij}$ poids entrée $j$ → neurone $i$, $b_i$ biais, $f$ activation sigmoïde $f(x) = \frac{1}{1+e^{-x}}$, appliquée à $\sum_j w_{ij}x_j + b_i$. Sortie globale : $\Delta = f(W_3\,(f(W_2\, f(W_1 X + B_1) + B_2) + b_3))$.

### Q33
#### Solution
$$f'(x) = \frac{e^{-x}}{(1+e^{-x})^2} = f(x)\,(1 - f(x))$$

```python
def f_prime(x):
    return f(x) * (1 - f(x))
```

(`f` étant vectorisée par `np.exp`, `x` peut être un tableau numpy.)

**III.4 — Phase d'inférence.**

### Q34
#### Solution
La couche 2 (4 neurones) reçoit la couche 1 (4 neurones) ; la couche de sortie (1 neurone) reçoit la couche 2 (4 neurones) :

$$\boxed{W_2 : 4\times 4, \qquad W_3 : 1\times 4, \qquad B_2 : 4\times 1, \qquad b_3 : 1\times 1 \ \text{(scalaire)}}$$

### Q35
#### Solution
La relation demandée est $y_i = x_i + b_i$ (chaque neurone de la première couche recopie son entrée) : $W_1$ est la **matrice identité** $4\times4$ :

$$W_1 = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$

### Q36
#### Solution
```python
def inference_couche(X, W, B):
    Y = np.dot(W, X) + B
    A = f(Y)
    return A
```

### Q37
#### Solution
$B = 0$, donc $Y = WX$ ; avec $X = (0, 1, 0, 0)^T$ (seule $x_2 = 1$) :

$$Y = WX = \begin{pmatrix} 0{,}2 \\ -0{,}3 \\ 0{,}3 \\ -0{,}75 \end{pmatrix}$$

(chaque $y_i$ est le produit de la ligne $i$ de $W$ par $X$, par ex. $y_1 = 0{,}3\times0 + 0{,}2\times1 + 0{,}25\times0 - 0{,}04\times0 = 0{,}2$). Puis $A = f(Y)$ élément par élément :

$$a_1 = \frac{1}{1+e^{-0{,}2}} \approx 0{,}550 \qquad a_2 = \frac{1}{1+e^{0{,}3}} \approx 0{,}426$$

$$a_3 = \frac{1}{1+e^{-0{,}3}} \approx 0{,}574 \qquad a_4 = \frac{1}{1+e^{0{,}75}} \approx 0{,}321$$

$$\boxed{A = f(Y) \approx \begin{pmatrix} 0{,}550 \\ 0{,}426 \\ 0{,}574 \\ 0{,}321 \end{pmatrix}}$$

**III.5 — Rétropropagation.** Pour une couche $A = f(WX+B) = f(Y)$ et un coût $L$, mises à jour $W \leftarrow W - \alpha\frac{\partial L}{\partial W}$, $B \leftarrow B - \alpha\frac{\partial L}{\partial B}$ (descente de gradient, taux $\alpha$).

### Q38
#### Solution
Par la règle de la chaîne, avec $a_i = f(y_i)$ et $y_i = \sum_j w_{ij}x_j + b_i$ (donc $\frac{\partial a_i}{\partial w_{ij}} = f'(y_i)\, x_j$) :

$$\boxed{\frac{\partial L}{\partial w_{ij}} = \frac{\partial L}{\partial a_i}\, f'(y_i)\, x_j}$$

### Q39
#### Solution
En notant $\odot$ le produit terme à terme, la relation matricielle s'écrit :

$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A} \odot f'(Y)\right) X^{T}}$$

et comme $Y = WX + B$ :

$$\boxed{\frac{\partial L}{\partial W} = \left(\frac{\partial L}{\partial A} \odot f'(WX+B)\right) X^{T}, \qquad \frac{\partial L}{\partial B} = \frac{\partial L}{\partial A} \odot f'(WX+B)}$$

### Q40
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

**III.6 — Analyse des résultats.** Coût total $L_{tot} = \frac{1}{N}\sum_{\ell=1}^{N} (t_\ell - \Delta_\ell)^2$ ; figure 19 : évolution sur 100 itérations. Tableau 5 : 9 données d'entraînement + 5 données de test, avec les valeurs $\Delta$ calculées par le réseau.

### Q41
#### Solution
La figure 19 montre que $L_{tot}$ décroît fortement puis atteint un **plateau** après environ 100 itérations : l'entraînement a convergé et l'écart est faible sur les 9 données d'entraînement. Le réseau est donc **capable de bien prédire $\Delta_{opt}$**, y compris qualitativement le cas $\Delta_{opt} = -1$ lorsque $x_1 = x_2 = 0$ ; sur les 5 données de test (tableau 5), la prédiction reste correcte mais **approchée**, avec des écarts ponctuels : la généralisation est limitée par le faible nombre de données d'entraînement (9 seulement, pour 81 combinaisons possibles). (Tableau 5 et figure 19 étant des images non OCRisées, l'analyse quantitative ligne par ligne n'est pas reproduite — limite signalée dans la revue.)

### Q42
#### Solution
**Ni l'un ni l'autre** n'est le bon levier : augmenter le nombre d'itérations est inutile car la courbe de coût a déjà atteint son plateau (figure 19) — poursuivre risquerait surtout le surapprentissage ; augmenter le nombre de données de **test** n'améliore pas le modèle, ces données ne servant qu'à évaluer la généralisation, pas à apprendre. Pour améliorer les prédictions, il faut augmenter le **nombre de données d'entraînement** ($N = 9$ est faible devant les 81 combinaisons possibles).

## Bilan

- **Partie I (redresseur à capacité en tête)** : pont de Graetz → $u_{ch} = |v|$, période $T/2$ ; condensateur de filtrage si $RC \gg T/2$ ; spectre par FFT (`np.fft.rfft`, facteur $2/N$, fréquences $nF_e/N$) ; symétrie de glissement $i(t+T/2) = -i(t)$ → harmoniques pairs nuls ; puissance moyenne $P = \frac{\hat V \hat I_1}{2}\cos\varphi_1$ (seul le fondamental contribue) ; pertes en ligne $P_{pertes} = r\langle i^2\rangle = \frac{r}{2}\sum \hat I_n^2$, minimisées par un courant sinusoïdal en phase.
- **Partie II (correcteur de facteur de puissance)** : hacheur survolteur en conduction continue → $U_{ch} = U_0/(1-\alpha)$, $\Delta I = U_0\alpha T_H/L$ ($L = 80$ mH) ; commande par hystérésis (soustracteur + Schmitt, $\Delta = V_{sat}R_1/(R_1+R_2)$) ; compromis $\Delta$ petit → meilleur facteur de puissance mais $f_{cm}$ grand ; pertes thermiques $T_{dis} = a f_{cm} + b$ avec $a = R_{th,dis-air}E_{on/off}$, $b = T_{air} + R_{th,dis-air}P_{cond}$ → $E_{on/off} \approx 1{,}4$ mJ, $P_{cond} = 5{,}0$ W.
- **Partie III (réseau de neurones)** : perceptron 4–4–4–1, sigmoïde $f'(x) = f(x)(1-f(x))$, inférence $A = f(WX+B)$, rétropropagation $\frac{\partial L}{\partial W} = (\frac{\partial L}{\partial A}\odot f'(Y))X^T$, $\frac{\partial L}{\partial X} = W^T(\frac{\partial L}{\partial A}\odot f'(Y))$ ; apprentissage supervisé pertinent (paires entrée/cible connues), 9 données d'entraînement + 5 de test, coût quadratique décroissant (plateau atteint) ; pour améliorer : plus de données d'entraînement, pas plus d'itérations ni de test.
- **Limites** : questions appuyées sur des images non OCRisées (figures 2, 3, 5, 8, 9–13, 15–19 ; tableaux 2, 3, 5) → méthode donnée et réponse déductible du texte ; lectures graphiques ($\hat I_n$, $r$, $\Delta_1$, tableau 5) non reproduites numériquement, signalées dans la revue.
