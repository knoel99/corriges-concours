# Centrale-Supélec TSI — Sciences industrielles 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9f01037fa3fdcac86afc26afb0786671683ca0ca#diff-c8558a847060b922204057506100da8165f8a3b98c5aa5246715c47e29222d9e) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0a5099401ef01ac724429d1cddbd6647c73df133#diff-c8558a847060b922204057506100da8165f8a3b98c5aa5246715c47e29222d9e) |

## Présentation du sujet

L’épreuve étudie la résidence ABC de Grenoble sur cinquante ans. Elle relie le bilan carbone de la construction (A), les déperditions thermiques (B), la recherche du maximum de puissance photovoltaïque (C) et la tenue mécanique des supports (D) à une comparaison de quatre solutions de bâtiment (E). Les émissions sont exprimées en kilogrammes équivalent CO₂, notés kg CO₂e.

## Partie A — Calcul du PRC lié à la construction

### Q1
#### Solution

Le nombre de volumes de référence est $V_b/(0{,}2\,\mathrm{m^3})$. Ainsi :

$$\boxed{PRC_b=\frac{2\,000}{0{,}2}\times115=1{,}15\times10^6\ \mathrm{kg\,CO_2e}}$$

### Q2
#### Solution

Les consommations des deux gazoles s’ajoutent. Les émissions sont :

$$\begin{aligned}
PRC_{\mathrm{gazole}}&=(V_{\mathrm{GNR}}+V_{\mathrm{GR}})e_g=9\,880\ \mathrm{kg\,CO_2e},\\
PRC_{\text{électricité}}&=E_c e_r=31\,995\ \mathrm{kg\,CO_2e},\\
PRC_c&=9\,880+31\,995=41\,875\ \mathrm{kg\,CO_2e}.
\end{aligned}$$

La valeur $PRC_{\bar b}=2{,}61\times10^6\ \mathrm{kg\,CO_2e}$ concerne les **autres** matériaux et équipements : l’indice $\bar b$ de l’énoncé désigne ce qui n’est pas le béton. D’où :

$$\boxed{PRC_{\mathrm{total}}=1{,}15\times10^6+2{,}61\times10^6+41\,875\simeq3{,}80\times10^6\ \mathrm{kg\,CO_2e}}$$

### Q3
#### Solution

Le total est inférieur au plafond de $4{,}00\times10^6\ \mathrm{kg\,CO_2e}$, avec une marge d’environ $1{,}98\times10^5\ \mathrm{kg\,CO_2e}$, soit 5 % du plafond. **La résidence est conforme au critère de la partie A.**

## Partie B — Quantification de l’influence de l’isolation thermique sur la consommation d’électricité lors de l’exploitation

### Q4
#### Solution

| Résistance | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ |
|---|---|---|---|---|---|
| Désignation | Interface intérieure | Fenêtre | Béton | Isolant | Interface extérieure |

Les interfaces sont traversées par le flux total. Entre elles, le flux passe soit par la fenêtre, soit par le béton puis l’isolant.

### Q5
#### Solution

La branche $R_3+R_4$ est en parallèle avec $R_2$. Les deux résistances d’interface s’ajoutent en série à cette association :

$$\boxed{R_{\mathrm{th}}=R_1+\frac{R_2(R_3+R_4)}{R_2+R_3+R_4}+R_5}$$

### Q6
#### Solution

Sans isolant, on pose $R_4=0$ : le chemin à travers le béton subsiste. On obtient :

$$\begin{aligned}
R_{\mathrm{th,isol}}&\simeq1{,}280\times10^{-3}\ \mathrm{K\,W^{-1}},\\
R_{\mathrm{th,sans}}&=R_1+\frac{R_2R_3}{R_2+R_3}+R_5\simeq1{,}931\times10^{-4}\ \mathrm{K\,W^{-1}}.
\end{aligned}$$

Avec $E=365\,DJU/R_{\mathrm{th}}$ et $365\,DJU=78{,}11\ \mathrm{kK\,h}$ :

$$\begin{aligned}
E_{\mathrm{isol}}&\simeq 6{,}10\times10^4\ \mathrm{kWh/an},\\
E_{\mathrm{sans}}&\simeq 4{,}05\times10^5\ \mathrm{kWh/an}.
\end{aligned}$$

### Q7
#### Solution

En paroi courante, inverser deux couches en série ne change pas la résistance. La différence apparaît aux **ponts thermiques**, notamment à la jonction entre plancher et façade. Flèches à reporter sur la coupe, de l’intérieur chaud à droite vers l’extérieur froid à gauche :

| Situation | Trajet et intensité |
|---|---|
| Isolation intérieure, paroi courante | Extérieur ← béton ← isolant ← intérieur : flux faible. |
| Isolation intérieure, jonction avec la dalle | Extérieur ⇐ béton de façade ⇐ dalle ⇐ intérieur : flux important contournant l’isolant. |
| Isolation extérieure continue | Extérieur ← isolant ← béton ← intérieur : flux faible, y compris au droit de la dalle. |

**L’isolation extérieure assure la continuité de la barrière thermique aux jonctions.**

### Q8
#### Solution

Sur cinquante ans, $PRC_{\mathrm{elec}}=T_v E e_r$. Pour le chauffage seul :

$$\begin{aligned}
PRC_{\mathrm{elec-isol}}&\simeq 50\times6{,}10\times10^4\times0{,}079\simeq2{,}41\times10^5\ \mathrm{kg\,CO_2e},\\
PRC_{\mathrm{elec-sans}}&\simeq1{,}60\times10^6\ \mathrm{kg\,CO_2e}.
\end{aligned}$$

### Q9
#### Solution

L’isolant évite environ $1{,}36\times10^6\ \mathrm{kg\,CO_2e}$ de chauffage. Son propre cycle de vie coûte $1{,}50\times10^5\ \mathrm{kg\,CO_2e}$. Le gain net est donc :

$$\boxed{PRC_{\mathrm{elec-sans}}-PRC_{\mathrm{elec-isol}}-PRC_{\mathrm{isol}}\simeq1{,}21\times10^6\ \mathrm{kg\,CO_2e}}$$

**L’isolation est justifiée** : avec l’électricité du réseau, son coût carbone est compensé en environ $5{,}5$ ans.

## Partie C — Régulation du point de fonctionnement du groupe photovoltaïque

### I — Comportement électrique d’un panneau photovoltaïque

### Q10
#### Solution

La puissance solaire reçue par un module vaut $P_{\mathrm{in}}=1\,000\times1{,}046\times1{,}559\simeq1\,631\ \mathrm W$. Le rendement en pourcentage est donc $100P/P_{\mathrm{in}}$, soit numériquement $P/16{,}307$ pour $P$ en watts.

Notons $U_T^\star$ l’abscisse du sommet de la courbe à la température $T$, $P_T^\star$ son ordonnée et $P_T(55)$ l’ordonnée à $55\ \mathrm V$. Les lectures sont approchées, avec les valeurs nominales du document réponse à 25 °C.

| $T$ (°C) | $U_T^\star$ (V) | $P_T^\star$ (W) | Rendement optimal (%) | Puissance à 55 V (W) | Rendement à 55 V (%) |
|---:|---:|---:|---:|---:|---:|
| 0 | 59,3 | 332,2 | 20,4 | 318,2 | 19,5 |
| 25 | 55 | 310 | 19,0 | 310 | 19,0 |
| 50 | 50,1 | 286,4 | 17,6 | 238,2 | 14,6 |
| 75 | 45,5 | 262,2 | 16,1 | 34,8 | 2,1 |

À 75 °C, maintenir $55\ \mathrm V$ fait perdre environ $227\ \mathrm W$ par module. **À irradiance fixée, maximiser le rendement revient à maximiser la puissance.** Il faut donc régler la tension pour suivre le sommet quand la température varie.

### Q11
#### Solution

Au point nominal, la tension d’une branche est $16U_0=880\ \mathrm V$. La mise en parallèle de deux branches ne la change pas. Le transfert de la chaîne vers le bus à $1\,200\ \mathrm V$ nécessite un **hacheur élévateur**. Tension et courant utiles gardant leur signe, un fonctionnement **monoquadrant** suffit.

### II — Dimensionnement du filtre LC

### Q12
#### Solution

En convention générateur, la pente de la tangente $I'(U_0)$ est négative. À $55\ \mathrm V$, on lit sur cette tangente une baisse d’environ $1{,}15\ \mathrm A$ pour $10\ \mathrm V$ de plus. On estime ainsi $r_p=-1/I'(U_0)\simeq8{,}7\ \Omega$, soit $R_c=16r_p/2\simeq70\ \Omega$.

La pente varie rapidement près du coude. Le sommet de la courbe de puissance à 25 °C se lit vers $54{,}7\ \mathrm V$. En assimilant le point nominal au maximum de $UI$ comme dans l’énoncé, on a $I(U_0)+U_0I'(U_0)=0$, d’où

$$\begin{aligned}
r_p&=-\frac{1}{I'(U_0)}=\frac{U_0^2}{P^\star},\\
r_p&=\frac{55^2}{310}\simeq9{,}76\ \Omega.
\end{aligned}$$

Seize résistances en série par branche et deux branches en parallèle donnent **$R_c=16r_p/2\simeq78\ \Omega$**. La valeur de dimensionnement imposée ensuite est $100\ \Omega$.

### Q13
#### Solution

En orientant le courant $i$ de l’inductance vers le dipôle parallèle, $i=C\,\mathrm du_c/\mathrm dt+u_c/R_c$ et $u_h-u_c=L\,\mathrm di/\mathrm dt$. À conditions initiales nulles :

$$\boxed{H_f(p)=\frac{1}{1+(L/R_c)p+LCp^2}}$$

Dans la forme $K_f/(1+2\xi p/\omega_0+p^2/\omega_0^2)$, les paramètres sont :

$$\begin{aligned}
K_f&=1,\\
\omega_0&=\frac{1}{\sqrt{LC}},\\
\xi&=\frac{1}{2R_c}\sqrt{\frac LC}.
\end{aligned}$$

### Q14
#### Solution

On impose $\omega_0=2\pi f_c$ et $\xi=1$. D’où :

$$\begin{aligned}
L&=\frac{2R_c}{\omega_0}\simeq63{,}7\ \mathrm{mH},\\
C&=\frac{1}{2R_c\omega_0}\simeq1{,}59\ \mathrm{\mu F}.
\end{aligned}$$

On retient **$64\ \mathrm{mH}$ et $1{,}6\ \mathrm{\mu F}$**. À $50\ \mathrm{kHz}$, le gain en amplitude est de l’ordre de $(f_c/f_h)^2=10^{-4}$, comme demandé.

### III — Détermination du maximum de puissance

### Q15
#### Solution

Au sommet, **$\mathrm dp_c/\mathrm du_c=0$**. À gauche du sommet la dérivée est positive : il faut augmenter $u_c$. À droite elle est négative : il faut diminuer $u_c$.

### Q16
#### Solution

La porteuse de $50\ \mathrm{Hz}$ est dix fois en dessous de la cassure du filtre LC nominal : la perturbation de tension est transmise aux panneaux. Sa période de $20\ \mathrm{ms}$ est courte devant les évolutions usuelles de température et d’ensoleillement. **La caractéristique peut être considérée comme fixe pendant une période de mesure.**

### Q17
#### Solution

Posons $m=\mathrm dp_c/\mathrm du_c$ au point étudié et $\omega_p=2\pi f_p$. Le passe-haut élimine $p_0$. La multiplication puis le passe-bas donnent :

$$\begin{aligned}
x(t)&=m\tilde u\cos(\omega_pt),\\
y(t)&=\frac{m\tilde u^2}{2}\bigl(1+\cos(2\omega_pt)\bigr),\\
z(t)&=\frac{m\tilde u^2}{2}.
\end{aligned}$$

Pour obtenir $Kz=m$, il faut **$K=2/\tilde u^2=0{,}080\ \mathrm{V^{-2}}$**.

### Q18
#### Solution

L’écart relatif d’un premier ordre à sa valeur finale est $\exp(-\omega_ft)$ après un échelon. Il faut donc :

$$\boxed{\omega_f=\frac{\ln 20}{t_{5\,\%}}\simeq3{,}0\ \mathrm{rad\,s^{-1}}}$$

À $2f_p=100\ \mathrm{Hz}$, le gain en amplitude vaut :

$$\left|H_{\mathrm{PB}}(j\,4\pi f_p)\right|=\frac{1}{\sqrt{1+(4\pi f_p/\omega_f)^2}}\simeq4{,}8\times10^{-3}.$$

Il reste environ **0,48 %** de l’amplitude du parasite, soit un gain de $-46{,}4\ \mathrm{dB}$. Le négliger est raisonnable à l’échelle de la régulation.

### IV — Régulation du point de fonctionnement

### Q19
#### Solution

En boucle stable, une commande intégrale constante en régime établi impose $\varepsilon_\infty=0$. L’estimateur a un gain statique unitaire : la pente réelle rejoint donc la consigne nulle, même après une perturbation constante de température.

La pente de puissance du modèle vaut $I_0-2u_c/R_c$ : elle **diminue** si la commande $1-\alpha$ augmente. Le correcteur doit inverser le signe pour réaliser une contre-réaction. Son transfert est **$-K_i/p$ avec $K_i>0$**.

### Q20
#### Solution

En ouvrant la boucle au comparateur, on multiplie les transferts du correcteur, du hacheur, du filtre, de la chaîne et de l’estimateur. Les deux gains négatifs se compensent :

$$\boxed{T_{\mathrm{BO}}(p)=\frac{2K_iU_{\mathrm{DC}}}{R_c}\,\frac1p\,\frac{1}{1+2\xi p/\omega_0+p^2/\omega_0^2}\,\frac{1}{1+p/\omega_f}}$$

$I_0$ est une perturbation additive, non un facteur de la boucle.

### Q21
#### Solution

**$R_c=10\ \Omega$ est dimensionnant.** Dans la bande de recouvrement, le gain de chaîne est plus élevé et le retard de phase du LC plus important que pour $10\ \mathrm{k\Omega}$.

Sur la courbe en trait plein pour $K_i=1$, on reporte les intersections avec les horizontales $-135^\circ$ et $-180^\circ$ verticalement sur le diagramme de gain. Les lectures, affinées avec Q20, donnent les valeurs suivantes.

| Phase | Pulsation ($\mathrm{rad\,s^{-1}}$) | Gain pour $K_i=1$ | Gain après réglage |
|---:|---:|---:|---:|
| $-135^\circ$ | 2,89 | $+35{,}5$ dB | 0 dB |
| $-180^\circ$ | 21,7 | $+3{,}6$ dB | $-31{,}9$ dB |

La translation de $-35{,}5\ \mathrm{dB}$ impose **$K_i=10^{-35{,}5/20}\simeq1{,}68\times10^{-2}\ \mathrm{V\,W^{-1}}$**, dans l’unité de l’énoncé. La marge de phase est alors $45^\circ$ et la **marge de gain voisine de $32\ \mathrm{dB}$**.

### Q22
#### Solution

La perturbation volontaire de $u_c$ à $50\ \mathrm{Hz}$ produit une ondulation de puissance d’amplitude $|\mathrm dp_c/\mathrm du_c|\,\tilde u$. **Au maximum, cette ondulation s’annule au premier ordre** puisque la tangente est horizontale. Une porteuse d’amplitude finie peut laisser un faible terme du second ordre, notamment à $2f_p$.

### Q23
#### Solution

En régime établi, l’annulation de la pente au sommet donne **une erreur statique nulle dans le modèle retenu**. Sur la figure 11, la puissance rejoint, à la précision du tracé, la référence à 50 °C donnée par $P^\star_{\text{chaîne},50}=32P_{50}^\star\simeq9{,}165\ \mathrm{kW}$.

Le seuil de 95 % vaut environ $8{,}71\ \mathrm{kW}$. Après l’échelon à $t=0$, le dernier franchissement de ce seuil a lieu vers **$0{,}27\ \mathrm s$**, avant la limite de $1\ \mathrm s$. **Les deux exigences du tableau 2 sont satisfaites pour cet essai.**

### Q24
#### Solution

L’énergie annuelle fournie vaut $\eta_g S_p H$, où $H$ est l’irradiation globale annuelle dans le plan considéré. Avec le tableau « $25^\circ$ sud » comme approximation de l’orientation installée :

$$\begin{aligned}
E_{p,25^\circ}&=0{,}19\times1\,120\times1\,479\simeq314\,731\ \mathrm{kWh},\\
E_{p,0^\circ}&=0{,}19\times1\,120\times1\,339\simeq284\,939\ \mathrm{kWh}.
\end{aligned}$$

Pour $300\,000\ \mathrm{kWh}$ consommés, **le bilan annuel est excédentaire d’environ $14{,}7\ \mathrm{MWh}$ avec inclinaison et déficitaire de $15{,}1\ \mathrm{MWh}$ à l’horizontale**. La couverture annuelle n’implique pas l’autonomie à chaque instant.

## Partie D — Validation de la structure mécanique permettant de maintenir l’inclinaison des panneaux photovoltaïques

### Q25
#### Solution

Les tubes sont des pièces droites à section sensiblement constante, dont la longueur domine le diamètre. Les bornes fournies donnent des rapports longueur/diamètre compris entre environ $4{,}5$ et $48$. **Le modèle poutre convient pour l’étude de l’effort axial global**, hors zones d’attache ; l’hypothèse d’élancement est moins nette pour les tubes les plus courts.

### Q26
#### Solution

La verticale a pour expression $\vec y=\sin\beta\,\vec x_1+\cos\beta\,\vec y_1$. Le poids vaut $-d_{sp}s_p\vec y$ et son moment en $G_P$ est nul. Avec les colonnes résultante et moment :

$$\{\mathcal T_{\mathrm{pes}\to P}\}_{G_P,B_1}
=d_{sp}s_p\begin{pmatrix}-\sin\beta&0\\-\cos\beta&0\\0&0\end{pmatrix}.$$

### Q27
#### Solution

L’intégration de $-p_0\vec y\,\mathrm ds$ sur la plaque donne $-p_0s_p\vec y$. La densité étant uniforme et $G_P$ étant le centre de la surface, $\int_{s_p}\overrightarrow{G_PM}\,\mathrm ds=\vec 0$ : le moment est nul. Ainsi :

$$\{\mathcal T_{\mathrm{neige}\to P}\}_{G_P,B_1}
=p_0s_p\begin{pmatrix}-\sin\beta&0\\-\cos\beta&0\\0&0\end{pmatrix}.$$

### Q28
#### Solution

À $25^\circ$, la figure 17 donne $F_D\simeq30\ \mathrm{kN}$ et $F_L\simeq-46\ \mathrm{kN}$. Le couple vaut $C\simeq-15\ \mathrm{kN\,m}$ et reste porté par $\vec z_1=\vec z$. On retient pour ce moment l’unité $\mathrm{kN\,m}$ malgré la coquille de la légende.

La projection de $F_D\vec x+F_L\vec y$ donne, en kN,

$$\begin{aligned}
X_{\mathrm{vent}}&=30\cos25^\circ-46\sin25^\circ\simeq7{,}75,\\
Y_{\mathrm{vent}}&=-30\sin25^\circ-46\cos25^\circ\simeq-54{,}37.
\end{aligned}$$

Le torseur, en kN et en $\mathrm{kN\,m}$, est donc

$$\{\mathcal T_{\mathrm{vent}\to P}\}_{G_P,B_1}\simeq
\begin{pmatrix}
7{,}75&0\\
-54{,}37&0\\
0&-15
\end{pmatrix}.$$

### Q29
#### Solution

Chaque tube isolé, de poids négligé, est soumis à deux forces à ses extrémités, sans couple de liaison. L’équilibre impose des forces opposées de même droite d’action : **la droite joignant les centres des deux rotules**. L’action du tube sur la plaque est donc un glisseur suivant l’axe du tube, de moment nul au point de fixation sur la plaque.

### Q30
#### Solution

Après réduction à des efforts axiaux, il reste sept inconnues scalaires pour les six équations indépendantes d’équilibre de la plaque immobilisée. **Le degré d’hyperstatisme est $h_s=7-6=1$.** La statique seule ne détermine pas la répartition des efforts ; une donnée d’effort ou une condition de compatibilité des déformations est nécessaire.

### Q31
#### Solution

On transporte les deux actions connues en $A$ par la relation $\vec M_A=\vec M_Q+\overrightarrow{AQ}\wedge\vec R$. Pour l’action extérieure, on obtient

$$\begin{aligned}
\vec M_{A,\mathrm{ext}}&=C_e\vec z_1+(h\vec x_1+l\vec z_1)\wedge(X_e\vec x_1+Y_e\vec y_1)\\
&=-lY_e\vec x_1+lX_e\vec y_1+(C_e+hY_e)\vec z_1.
\end{aligned}$$

Le tube 6 ajoute une force $Y_{6P}\vec y_1$ et un moment $b\vec z_1\wedge Y_{6P}\vec y_1=-bY_{6P}\vec x_1$. Le second membre est l’**opposé** de ces actions connues.

$$[G]=
\begin{pmatrix}
-X_e\\
-Y_e-Y_{6P}\\
0\\
lY_e+bY_{6P}\\
-lX_e\\
-C_e-hY_e
\end{pmatrix}_{B_1}.$$

### Q32
#### Solution

La diagonale de $L$ étant unitaire, la substitution descendante donne :

$$\begin{aligned}
M[0]&=H[0],\\
M[1]&=H[1]-l_{10}H[0],\\
M[2]&=H[2]-l_{20}H[0]-l_{21}\bigl(H[1]-l_{10}H[0]\bigr).
\end{aligned}$$

### Q33
#### Solution

Les termes de colonne $j>i$ sont déjà connus. En cumulant leurs opposés, on complète ainsi les lignes 7 et 8, replacées dans leurs boucles :

```python
for i in range(n - 1, -1, -1):
    som = 0
    for j in range(n - 1, i, -1):
        som = som - U[i][j] * Y[j]       # ligne 7
    Y[i] = (M[i] + som) / U[i][i]       # ligne 8
```

### Q34
#### Solution

Dans la géométrie donnée, un effort du tube qui pousse la plaque en s’éloignant du bâti correspond à la compression. D’après les signes du **vecteur annoncé** :

- **compression** : $T_1,T_2,T_3,T_5,T_6,T_7$ ;
- **traction** : $T_4$, qui tire la plaque vers son ancrage.

À sections identiques, le plus sollicité est **$T_4$, avec $\lvert N_4\rvert=56\ \mathrm{kN}$**.

Réserve sur les données : la troisième ligne de $[F][Y]=[G]$ telle que transcrite imposerait $0{,}7(Y_{5P}+Y_{7P})=0$, incompatible avec les deux valeurs $+37\ \mathrm{kN}$. La classification ci-dessus exploite les efforts fournis, sans prétendre les retrouver à partir de cette ligne.

Sur la figure 15, les tubes 5 et 7 rejoignent le même point d’ancrage depuis $C$ et depuis $A$, de part et d’autre de $B$ : leurs composantes selon $\vec z_1$ sont de signes opposés. Avec $-0{,}7\,Y_{7P}$ pour le tube 7, la troisième ligne donne $Y_{5P}=Y_{7P}$, ce que vérifient les valeurs fournies. L’écart tient donc vraisemblablement à une coquille de signe de l’énoncé, sans effet sur le classement.

### Q35
#### Solution

Le diamètre intérieur est $d_T-2e_T=204\ \mathrm{mm}$. D’où :

$$\begin{aligned}
S_T&=\frac{\pi}{4}\left[d_T^2-(d_T-2e_T)^2\right]\simeq5{,}33\times10^{-3}\ \mathrm{m^2},\\
|\sigma_{\max}|&=\frac{|N_4|}{S_T}\simeq10{,}5\ \mathrm{MPa}.
\end{aligned}$$

**La contrainte axiale est environ 32 fois inférieure à $R_T=340\ \mathrm{MPa}$.** La tenue à la rupture axiale est vérifiée pour le chargement et les efforts retenus. Ce calcul seul ne vérifie ni le flambement des barres comprimées ni une tolérance de déplacement de la plaque.

## Partie E — Synthèse : émissions équivalentes de gaz à effet de serre sur l’ensemble de la durée de vie

### Q36
#### Solution

Pour chaque source d’électricité, l’indice d’usage vaut $E_{\mathrm{annuel}}eT_v/S_h$. Le socle de construction hors isolant est bien $(PRC_{\mathrm{total}}-PRC_{\mathrm{isol}})/S_h\simeq730\ \mathrm{kg\,CO_2e\,m^{-2}}$. Le liège ajoute 30 et la structure acier des panneaux inclinés ajoute 3 dans la même unité.

En A, le besoin annuel est $300\,000+343\,000=643\,000\ \mathrm{kWh}$. En C, le secteur complète le solaire à hauteur de $15\,000\ \mathrm{kWh/an}$. En D, on affecte au solaire les $300\,000\ \mathrm{kWh/an}$ consommés.

| Cas | Structure + chantier | Isolant | Acier des supports | Secteur | Solaire 0° | Solaire 25° | Total (kg CO₂e/m²) |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 730 | 0 | 0 | 507,97 | 0 | 0 | **1 237,97** |
| B | 730 | 30 | 0 | 237 | 0 | 0 | **997** |
| C | 730 | 30 | 0 | 11,85 | 156,75 | 0 | **928,60** |
| D | 730 | 30 | 3 | 0 | 0 | 165 | **928** |

De A à D, la réduction est d’environ **310 kg CO₂e/m², soit 25 %**. Les indices d’énergie de B, C et D sont inférieurs à 260, contrairement à celui de A. Les indices de construction, compris entre 730 et 763, dépassent tous 580. **Aucune variante ne respecte simultanément les deux seuils 2028 donnés.**

### Q37
#### Solution

Il faut $T_v/T_b=10$ jeux de batteries, installation initiale comprise. Leur contribution surfacique vaut :

$$\boxed{\begin{aligned}
I_b&=\frac{T_v}{T_b}\frac{E_b e_b}{S_h}\\
&=\frac{10\times364\times100}{5\,000}\\
&=72{,}8\ \mathrm{kg\,CO_2e\,m^{-2}}.
\end{aligned}}$$

Le cas D atteint ainsi **$928+72{,}8=1\,000{,}8\ \mathrm{kg\,CO_2e\,m^{-2}}$**. Le coût carbone du stockage efface, aux arrondis près, le gain du solaire incliné par rapport au bâtiment isolé sur réseau (997). L’autoconsommation et la réduction du PRC ne sont donc pas des objectifs équivalents.

## Bilan

L’isolation économise environ $1{,}21$ million de kg CO₂e nets sur cinquante ans. Avec recherche du maximum de puissance et panneaux inclinés, la production théorique couvre la consommation annuelle. Le support satisfait le critère de contrainte axiale étudié. Le poste dominant reste toutefois la construction : le respect du plafond de la partie A n’implique pas celui du seuil de construction 2028. Enfin, le renouvellement des batteries change sensiblement la comparaison entre solaire et réseau.
