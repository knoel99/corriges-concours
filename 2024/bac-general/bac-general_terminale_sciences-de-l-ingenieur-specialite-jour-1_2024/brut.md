# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7801d1db87788241725b52d30a0dead6c8606411#diff-ebf1be53493cb97f1dac22bb75b02a4197fe1fea472067fa07c1699b129306f9) |

## Présentation du sujet

L’épreuve du 19 juin 2024 comporte deux parties à traiter sur des copies séparées en quatre heures. La première, de durée indicative trois heures, étudie la capacité de levage, l’autonomie et la commande d’un siège de relevage. Les documents réponses DR1 à DR3 sont à rendre avec la copie. La seconde, de durée indicative une heure, traite l’effet Doppler appliqué à la galaxie d’Andromède, puis le mouvement d’une pierre de curling.

## Partie 1 — Sciences de l’ingénieur · Siège de relevage

## Sous-partie 1 — Capacité de levage du siège à sa charge maximale

### Q1.1

#### Solution

La figure 4 fixe, dans l’exigence **1.1 « Masse de la personne soulevée »**, une masse maximale de **150 kg**.

### Q1.2

#### Solution

Sur le premier schéma du DR1, les flèches ont toutes la direction verticale, parallèle à $\vec y$.

| Point de départ | Action extérieure exercée sur $S$ | Sens |
| --- | --- | --- |
| $G$ | Poids de la personne $\vec P$ | Vers le bas |
| $A$ | Action du sol sur les pieds arrière $\vec A_{0\to 2}$ | Vers le haut |
| $B$ | Action du sol sur les pieds avant $\vec B_{0\to 1}$ | Vers le haut |

### Q1.3

#### Solution

La montée est assez lente pour appliquer le principe fondamental de la statique. La résultante selon $\vec y$ donne

$$\boxed{Y_A+Y_B-P=0}$$

On note $x_A$, $x_B$ et $x_G$ les abscisses dans le repère du DR1.

Le moment en $A$ de la réaction du sol appliquée en ce point est nul. Les bras de levier des deux autres forces verticales sont les distances horizontales à $A$. Le moment selon $\vec z$ donne

$$\boxed{(x_B-x_A)Y_B-(x_G-x_A)P=0}$$

### Q1.4

#### Solution

Le DR1 donne $x_A=-403\,\mathrm{mm}$, $x_B=360\,\mathrm{mm}$ et $x_G=-74\,\mathrm{mm}$.

Les bras de levier sont donc $763\,\mathrm{mm}$ pour la réaction en $B$ et $329\,\mathrm{mm}$ pour le poids. Avec $P=Mg$, le poids vaut $1\,500\,\mathrm{N}$.

$$Y_B=P\frac{x_G-x_A}{x_B-x_A}$$

$$\boxed{Y_B\simeq647\,\mathrm{N}}$$

$$Y_A=P-Y_B$$

$$\boxed{Y_A\simeq853\,\mathrm{N}}$$

Sur le deuxième schéma du DR1, tracer **depuis $A$ une flèche verticale vers le haut de $4{,}27\,\mathrm{cm}$**, longueur obtenue en divisant $853\,\mathrm{N}$ par $200\,\mathrm{N\,cm^{-1}}$. La flèche représente $\vec A_{0\to2}$.

### Q1.5

#### Solution

Pour l’ensemble 2, la liaison pivot parfaite en $O$ ne transmet aucun moment selon son axe $\vec z$. La réaction du sol appliquée à gauche de $O$ exerce un moment négatif selon $\vec z$. L’équilibre au point $O$ impose

$$C_{\mathrm{pm}}-(x_O-x_A)Y_A=0$$

Le bras de levier $x_O-x_A$ vaut $0{,}403\,\mathrm m$. Le produit de cette distance par $Y_A$ donne

$$\boxed{C_{\mathrm{pm}}\simeq344\,\mathrm{N\,m}}$$

Ce couple s’exerce dans le sens trigonométrique. Les deux chaînes identiques fournissent chacune environ **$172\,\mathrm{N\,m}$** en sortie.

### Q1.6

#### Solution

Pour les trois réducteurs en série, les rapports de vitesse se multiplient, ainsi que les rendements.

$$R_{\mathrm{global}}=R_1R_2R_3$$

$$R_{\mathrm{global}}\simeq3{,}158\times10^{-4}$$

$$\eta_{\mathrm{global}}=\eta_1\eta_2\eta_3$$

$$\eta_{\mathrm{global}}=0{,}5238$$

La vitesse de sortie vaut $R_{\mathrm{global}}\omega_{\mathrm{moteur}}$. La puissance mécanique de sortie étant le produit du rendement par la puissance d’entrée, on obtient

$$C_{\mathrm{pm1}}\omega_{\mathrm{pm1}}=\eta_{\mathrm{global}}C_{\mathrm{moteur}}\omega_{\mathrm{moteur}}$$

$$\boxed{C_{\mathrm{moteur}}=\frac{R_{\mathrm{global}}C_{\mathrm{pm1}}}{\eta_{\mathrm{global}}}}$$

$$\boxed{C_{\mathrm{moteur}}\simeq0{,}104\,\mathrm{N\,m}}$$

### Q1.7

#### Solution

Le couple nominal du moteur, $0{,}11\,\mathrm{N\,m}$, dépasse le couple requis, $0{,}104\,\mathrm{N\,m}$. **Les deux moteurs, chacun associé à sa transmission, permettent le relevage de $150\,\mathrm{kg}$ selon ce critère.**

## Sous-partie 2 — Analyse de l’autonomie de la batterie pour une utilisation à mi-charge

### Q1.8

#### Solution

Le sommet de la courbe de la figure 10 donne **$C_{\mathrm{pm1,max}}\simeq86\,\mathrm{N\,m}$** à mi-charge.

| Bloc à renseigner sur le DR2 | Paramètres |
| --- | --- |
| Batterie, à gauche | $U_{\mathrm{batt}}=12\,\mathrm V$ et $Q_{\mathrm{batt}}=5\,\mathrm{A\,h}$ |
| Moteur à courant continu | $K_c=0{,}021\,\mathrm{N\,m\,A^{-1}}$ |
| Réducteur planétaire, premier après le moteur | $R_1=1/190$ et $\eta_1=60\,\%$ |
| Réducteur à chaîne, deuxième | $R_2=12/40$ et $\eta_2=97\,\%$ |
| Réducteur à engrenage, troisième | $R_3=10/50$ et $\eta_3=90\,\%$ |
| Bloc de frottement, en bas à gauche | $C_{\text{frottement moteur}}=6\times10^{-4}\,\mathrm{N\,m}$ |

### Q1.9

#### Solution

On lit l’ordonnée maximale et l’abscisse de fin de la courbe de la figure 12, qui commence à $t=0$.

$$\boxed{I_{\mathrm{moteur1,sim,max}}\simeq2{,}75\,\mathrm A}$$

$$\boxed{t_{\text{montée,sim}}\simeq27\,\mathrm s}$$

### Q1.10

#### Solution

Sur la courbe de montée de la figure 13, le courant maximal de la batterie est d’environ **$5{,}7\,\mathrm A$**. Les deux chaînes identiques se partagent le courant de la batterie, le courant de la carte étant négligé.

$$I_{\text{moteur1,réel,max}}=\frac{I_{\mathrm{batt,max}}}{2}$$

$$\boxed{I_{\text{moteur1,réel,max}}\simeq2{,}85\,\mathrm A}$$

### Q1.11

#### Solution

Sur la figure 13, la levée de la personne commence vers $2{,}5\,\mathrm s$ et se termine vers $30\,\mathrm s$. La durée de cette phase est donc d’environ **$27{,}5\,\mathrm s$**. En prenant les mesures réelles comme références, les écarts relatifs valent

$$e_I=\frac{\lvert I_{\mathrm{moteur1,sim,max}}-I_{\text{moteur1,réel,max}}\rvert}{I_{\text{moteur1,réel,max}}}$$

$$e_I\simeq3{,}5\,\%$$

$$e_t=\frac{\lvert t_{\text{montée,sim}}-t_{\text{montée,réel}}\rvert}{t_{\text{montée,réel}}}$$

$$e_t\simeq1{,}8\,\%$$

**Le modèle reproduit à quelques pour cent près le courant maximal par moteur et la durée de la levée à mi-charge.**

### Q1.12

#### Solution

Le courant batterie de la figure 13 est mesuré pendant environ $30\,\mathrm s$ en montée, démarrage compris, et $25\,\mathrm s$ en descente à vide.

$$t_{\mathrm{total}}=t_{\text{fonctionnement,montée}}+t_{\mathrm{fonctionnement,descente}}$$

$$\boxed{t_{\mathrm{total}}\simeq55\,\mathrm s}$$

Si la minute de l’exigence 1.3 sépare deux débuts de cycle à mi-charge, **les $55\,\mathrm s$ de fonctionnement laissent environ $5\,\mathrm s$ de marge**. Les courbes seules ne permettent pas de vérifier un éventuel temps de repos entre deux cycles.

### Q1.13

#### Solution

Pour chaque phase, la charge consommée vaut $Q=I_{\mathrm{moy}}\,\Delta t$. Les moyennes indiquées sur la figure 13 sont $4{,}5\,\mathrm A$ en montée et $0{,}6\,\mathrm A$ en descente. Avec les durées de Q1.12, on obtient

$$Q_{\text{montée}}\simeq135\,\mathrm{A\,s}$$

$$Q_{\mathrm{descente}}\simeq15\,\mathrm{A\,s}$$

Un ampère-heure représente $3\,600\,\mathrm{A\,s}$. Après conversion,

$$Q_{\text{montée}}\simeq0{,}0375\,\mathrm{A\,h}$$

$$Q_{\mathrm{descente}}\simeq0{,}00417\,\mathrm{A\,h}$$

$$Q_{\mathrm{totale}}=Q_{\text{montée}}+Q_{\mathrm{descente}}$$

$$\boxed{Q_{\mathrm{totale}}\simeq0{,}042\,\mathrm{A\,h}}$$

### Q1.14

#### Solution

$$Q_{\mathrm{disponible}}=0{,}90\,Q_{\mathrm{batterie}}$$

$$Q_{\mathrm{disponible}}=4{,}5\,\mathrm{A\,h}$$

En retenant la charge par cycle de l’énoncé, le nombre de cycles complets est

$$N_{\mathrm{cycles}}=\left\lfloor\frac{Q_{\mathrm{disponible}}}{Q_{\mathrm{totale}}}\right\rfloor$$

$$\boxed{N_{\mathrm{cycles}}=107}$$

**L’exigence 4.1 est satisfaite à mi-charge**, puisque $107$ cycles dépassent les $80$ cycles demandés pour $75\,\mathrm{kg}$.

## Sous-partie 3 — Analyse de l’affichage de l’état de charge de la batterie et des conditions de montée

### Q1.15

#### Solution

Le rapport demandé impose

$$\frac{R_2}{R_1+R_2}=\frac13$$

$$R_1=2R_2$$

$$\boxed{R_1=24\,\mathrm{k\Omega}}$$

En divisant la tension de la batterie par trois, on trouve pour les deux cases à compléter

| État de charge | $U_{\mathrm{test}}$ avant présentation | À écrire au centième selon la troncature du DR3 |
| --- | --- | --- |
| 60 % | $4{,}08\,\mathrm V$ | **4,08 V** |
| 20 % | $3{,}88666\ldots\,\mathrm V$ | **3,88 V** |

### Q1.16

#### Solution

Le CAN convertit sur $10$ bits avec une tension de référence de $5\,\mathrm V$.

$$q=\frac{U_{\mathrm{ref}}}{2^n}$$

$$\boxed{q\simeq4{,}883\times10^{-3}\,\mathrm V}$$

### Q1.17

#### Solution

$$N_{\text{calculé}}=\frac{U_{\mathrm{test}}}{q}$$

$$N=\left\lfloor N_{\text{calculé}}\right\rfloor$$

On conserve $U_{\mathrm{test}}$ et $q$ à pleine précision pour déterminer l’entier inférieur.

| Case à compléter | $N_{\text{calculé}}$ | $N$ |
| --- | ---: | ---: |
| 60 % | $835{,}584$ | **835** |
| 20 % | $795{,}989\ldots$ | **795** |

Les exemples préremplis du DR3 reprennent les tensions tronquées. En calculant avec $3{,}88\,\mathrm V$ à $20\,\%$, on trouverait $794{,}624$, soit le code $794$. Le test préimprimé de Q1.18 emploie le seuil $795$, issu du calcul à pleine précision.

### Q1.18

#### Solution

Les deux listes manquantes allument respectivement les quatre premières LED vertes et les deux premières. La seconde attente dure $500\,\mathrm{ms}$ pour obtenir une période de clignotement d’une seconde.

```python
while True:
    valeur = U_test_batt.read_analog()
    if valeur > 851:
        controle_leds([0, 1, 1, 1, 1, 1])
    elif valeur > 835:
        controle_leds([0, 1, 1, 1, 1, 0])
    elif valeur > 815:
        controle_leds([0, 1, 1, 1, 0, 0])
    elif valeur > 795:
        controle_leds([0, 1, 1, 0, 0, 0])
    elif valeur > 784:
        controle_leds([0, 1, 0, 0, 0, 0])
    else:
        controle_leds([1, 0, 0, 0, 0, 0])
        sleep(500)
        controle_leds([0, 0, 0, 0, 0, 0])
        sleep(500)
```

### Q1.19

#### Solution

```python
montee = (
    montage_correct
    and cordon_urgence
    and not position_haute
    and (cde_montee_siege or cde_montee_telecommande)
)
```

### Q1.20

#### Solution

- **3.1 — Montage correct.** L’autorisation dépend des six capteurs via `montage_correct`. Les voyants de la figure 3 signalent le bon assemblage. L’exigence est satisfaite dans la commande décrite.
- **3.2 — Arrêt d’urgence.** Quand le cordon est retiré, la condition d’autorisation de montée devient fausse, quelle que soit la commande de l’utilisateur. L’arrêt d’urgence est ainsi pris en compte pour la montée étudiée.
- **4.3 — Indication du niveau de batterie.** Le programme produit cinq états à LED vertes et une alerte rouge clignotante quand le code du CAN est au plus égal à 784. Le principe d’affichage est satisfait. Le scénario de la page 15 inclut la borne de 10 % dans l’alerte. La figure 4 formule une limite stricte. Sans tronquer $U_{\mathrm{test}}$, on obtient les codes 853 à 80 %, 816 à 40 % et 785 à 10 %. À chacune de ces trois bornes, le programme allume une LED verte de plus que prévu. À 10 %, la LED rouge reste éteinte. **Les seuils imprimés ne reproduisent donc pas exactement le scénario.**

## Partie 2 — Sciences physiques

## Exercice A — Galaxie d’Andromède

### Q1

#### Solution

**L’effet Doppler est le décalage de fréquence mesuré lorsque l’émetteur et le récepteur se rapprochent ou s’éloignent l’un de l’autre.** La fréquence reçue est plus élevée en cas de rapprochement et plus faible en cas d’éloignement.

### Q2

#### Solution

Dans le modèle de l’énoncé, deux fronts d’onde sont émis à une période $T_{\text{émise}}$ d’intervalle dans le référentiel du récepteur. La source est à une distance $L$ lors de la première émission. Lors de la deuxième, elle s’est rapprochée de $vT_{\text{émise}}$. En prenant la première émission à l’origine des dates, les deux fronts arrivent aux instants

$$t_1=\frac{L}{c}$$

$$t_2=T_{\text{émise}}+\frac{L-vT_{\text{émise}}}{c}$$

La période reçue est la différence entre ces deux instants.

$$T_{\text{reçue}}=T_{\text{émise}}\left(1-\frac vc\right)$$

En prenant les inverses des périodes, on obtient

$$\boxed{f_{\text{reçue}}=\frac{f_{\text{émise}}}{1-v/c}}$$

### Q3

#### Solution

Avec $v\simeq3{,}0\times10^5\,\mathrm{m\,s^{-1}}$ et $c=3{,}0\times10^8\,\mathrm{m\,s^{-1}}$,

$$\frac vc\simeq1{,}0\times10^{-3}$$

**Ce rapport est très petit devant 1.** L’approximation proposée est applicable.

### Q4

#### Solution

En utilisant l’approximation de Q3 dans la relation de Q2, on obtient

$$f_{\text{reçue}}\simeq f_{\text{émise}}\left(1+\frac vc\right)$$

La soustraction de $f_{\text{émise}}$ donne alors

$$\boxed{\delta f\simeq f_{\text{émise}}\frac vc}$$

### Q5

#### Solution

Dans le vide, la fréquence émise vaut $f_{\text{émise}}=c/\lambda_0$. Il vient

$$\delta f\simeq\frac{v}{\lambda_0}$$

Pour $v\simeq3{,}0\times10^5\,\mathrm{m\,s^{-1}}$ et $\lambda_0=656{,}3\times10^{-9}\,\mathrm m$,

$$\boxed{\delta f\simeq+4{,}6\times10^{11}\,\mathrm{Hz}}$$

### Q6

#### Solution

La longueur d’onde mesurée sur Terre se déduit de la fréquence reçue.

$$\lambda=\frac{c}{f_{\text{émise}}+\delta f}$$

Avec le décalage calculé avant arrondi,

$$\boxed{\lambda\simeq655{,}6\,\mathrm{nm}}$$

**La raie reçue est à une longueur d’onde plus courte** que $\lambda_0$ de l’ordre de $0{,}7\,\mathrm{nm}$, ce qui correspond au rapprochement d’Andromède.

### Q7

#### Solution

Si la source s’éloigne, chaque front d’onde successif parcourt une distance plus grande avant d’atteindre le récepteur. La période reçue augmente et la fréquence reçue diminue.

$$\boxed{\delta f<0}$$

Comme $\lambda=c/f$, les longueurs d’onde observées augmentent. Le rouge étant du côté des grandes longueurs d’onde du domaine visible, les raies sont **décalées vers le rouge**.

## Exercice B — Le curling

### Q1

#### Solution

Pendant le lancer, le poids vaut $P=mg$. L’équilibre vertical impose $R_n=P$. La norme de la force de frottement est $f=\mu R_n$.

| Force sur la pierre | Sens | Norme |
| --- | --- | ---: |
| Poids $\vec P$ | Vertical, vers le bas | $196\,\mathrm N$ |
| Réaction normale de la piste $\vec R_n$ | Verticale, vers le haut | $196\,\mathrm N$ |
| Force de poussée du joueur $\vec F$ | Horizontale, vers les $x$ croissants | $35\,\mathrm N$ |
| Frottement de la piste $\vec f$ | Horizontal, vers les $x$ décroissants | $3{,}92\,\mathrm N$ |

### Q2

#### Solution

Schéma de profil. $H$ est la poignée, $G$ le centre de gravité et $C$ le contact avec la glace.

```text
                 H ●───→ F
                ┌───────────┐
                │ ● G   ↑ Rn│
                │ ↓ P   │   │     O
Piste ──────────┴───←───●───┴─────┼────→ x
                     f  C
```

### Q3

#### Solution

Dans le référentiel terrestre supposé galiléen, la deuxième loi de Newton donne

$$m\vec a=\vec P+\vec R_n+\vec F+\vec f$$

Le poids et la réaction normale se compensent. Les deux forces horizontales ont des sens opposés.

$$\boxed{\vec a=\frac{F-f}{m}\,\vec i}$$

Les normes $F$ et $f$ sont constantes et $F>f$. Le mouvement est **rectiligne uniformément accéléré**.

### Q4

#### Solution

La pierre part du repos et son accélération est constante jusqu’au lâcher à $t_1$. Avec $f=\mu mg$, on obtient

$$\boxed{V_0=\frac{F-\mu mg}{m}\,t_1}$$

$$\boxed{V_0\simeq3{,}1\,\mathrm{m\,s^{-1}}}$$

On conserve la valeur de calcul $3{,}108\,\mathrm{m\,s^{-1}}$ pour la suite.

### Q5

#### Solution

Entre $O$ et l’arrêt, le poids et la réaction normale sont perpendiculaires au déplacement et fournissent un travail nul. Le frottement constant fournit le travail $-\mu mgd$. Le théorème de l’énergie cinétique donne

$$0-\frac12mV_0^2=-\mu mgd$$

$$\boxed{d=\frac{V_0^2}{2\mu g}}$$

On obtient $24{,}642\,\mathrm m$ avant arrondi, soit **environ $25\,\mathrm m$** à deux chiffres significatifs.

### Q6

#### Solution

La vitesse de la figure 5 s’annule vers **$24{,}5\,\mathrm m$**, en accord avec la distance de Q5. Le centre de la cible est à $28{,}35\,\mathrm m$ (figure 1). La pierre s’arrête donc environ $3{,}8\,\mathrm m$ trop tôt. **Il faut balayer pour réduire les frottements et prolonger la glisse** avec la vitesse de lancer donnée.

### Q7

#### Solution

Les deux paliers de la figure 6 correspondent aux zones où la pierre ralentit très peu, donc aux zones balayées. Ils se situent **entre environ $17$ et $19\,\mathrm m$**, puis **entre $24$ et $26\,\mathrm m$**. La pierre s’arrête vers $28{,}1\,\mathrm m$, à quelques décimètres du centre situé à $28{,}35\,\mathrm m$. **Le balayage permet d’amener la pierre tout près du centre visé.**

## Bilan

À pleine charge, le couple nécessaire à chaque moteur reste inférieur à son couple nominal. À mi-charge, le cycle dure environ $55\,\mathrm s$ et la batterie permet environ $107$ cycles avec la charge par cycle retenue par l’énoncé. La commande vérifie le montage et le cordon d’arrêt d’urgence avant la montée. L’indicateur fournit les états demandés, avec une correspondance entre pourcentages et codes qui dépend de la calibration.

Le rapprochement d’Andromède explique la diminution de la longueur d’onde mesurée. Dans le modèle du curling, le balayage réduit la dissipation par frottement et rapproche le point d’arrêt du centre de la cible.
