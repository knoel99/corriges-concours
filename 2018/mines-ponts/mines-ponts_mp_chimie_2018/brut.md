# Mines-Ponts MP — Chimie 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve comporte 23 questions, à traiter en 1 h 30 sans calculatrice. Le fil conducteur est le bioéthanol : sa production par fermentation, sa combustion, son dosage après extraction et sa consommation dans une pile. Les deux dernières questions portent sur le rhodium, catalyseur du reformage. Pour les diagrammes potentiel-pH, on distingue ci-dessous les résultats déductibles des équilibres chimiques de la lecture numérique qui nécessiterait le tracé original.

## Le bioéthanol — Fermentation et combustion

### Q1
#### Solution

La structure de Lewis de l’éthanol est :

```text
    H   H
    |   |   ..
H — C — C — O — H
    |   |   ..
    H   H
```

L’oxygène possède deux doublets non liants. Le groupe hydroxyle peut donner et accepter des liaisons hydrogène avec l’eau ; la chaîne carbonée est courte. **L’eau et l’éthanol sont miscibles en toutes proportions.**

Un carburant essence-éthanol peut ainsi incorporer de l’humidité. Si la teneur en eau dépasse la limite de miscibilité du mélange ternaire, **une phase aqueuse enrichie en éthanol se sépare**, laissant une essence appauvrie en éthanol. Il faut donc éviter les entrées d’eau au stockage.

### Q2
#### Solution

La conservation de l’hydrogène impose deux moles d’éthanol par mole de glucose. Les deux carbones restants donnent deux moles de dioxyde de carbone :

$$\boxed{\mathrm{C_6H_{12}O_6(s)}\longrightarrow 2\,\mathrm{C_2H_5OH(l)}+2\,\mathrm{CO_2(g)}}$$

### Q3
#### Solution

La donnée de combustion du glucose fait explicitement intervenir $\mathrm{H_2O(g)}$. Pour obtenir les mêmes produits finaux, calculons l’enthalpie de combustion de l’éthanol avec formation d’eau **gazeuse**. Par la loi de Hess, l’enthalpie standard de formation de $\mathrm{O_2(g)}$ étant nulle :

$$\begin{aligned}
\Delta_\mathrm{c}H^\circ_{\text{éthanol, eau vapeur}}
&=2\Delta_\mathrm{f}H^\circ(\mathrm{CO_2(g)})+3\Delta_\mathrm{f}H^\circ(\mathrm{H_2O(g)})-\Delta_\mathrm{f}H^\circ(\mathrm{C_2H_5OH(l)})\\
&=[2(-394)+3(-242)-(-277)]\,\mathrm{kJ\,mol^{-1}}\\
&=-1237\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

La fermentation suivie de la combustion des deux moles d’éthanol équivaut à la combustion du glucose. Ainsi :

$$\begin{aligned}
\Delta_\mathrm{r}H_1^\circ
&=\Delta_\mathrm{c}H^\circ_{\text{glucose}}-2\Delta_\mathrm{c}H^\circ_{\text{éthanol, eau vapeur}}\\
&=[-2816-2(-1237)]\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_\mathrm{r}H_1^\circ(298\,\mathrm K)=-342\,\mathrm{kJ\,mol^{-1}}}$$

La fermentation est **exothermique**. Elle libère moins de chaleur que l’oxydation complète du glucose : l’éthanol formé est encore combustible.

### Q4
#### Solution

Pour la combustion standard à 298 K, on retient l’eau liquide, état stable de l’eau pure à cette température sous pression standard :

$$\boxed{\mathrm{C_2H_5OH(l)}+3\,\mathrm{O_2(g)}\longrightarrow 2\,\mathrm{CO_2(g)}+3\,\mathrm{H_2O(l)}}$$

Le diazote de l’air n’intervient pas dans le bilan. Le carbone rejeté a été récemment prélevé dans l’atmosphère par la plante lors de la photosynthèse, contrairement au carbone d’un carburant fossile. **L’avantage éventuel porte sur le bilan net de gaz à effet de serre, non sur l’absence de rejet à l’échappement.** Il dépend aussi des émissions liées à la production, à la transformation et au transport.

### Q5
#### Solution

On assimile 1000 mL d’eau à 1000 g et on suppose que le bain reçoit toute la chaleur libérée, en négligeant notamment l’échauffement du contenu de la bombe devant celui du bain. La chaleur reçue est positive :

$$\begin{aligned}
Q_{\text{bain}}
&\simeq \frac{m_{\text{eau}}}{M_{\text{eau}}}C_{p,m}^\circ(\mathrm{H_2O(l)})(T_f-T_i)\\
&\simeq \frac{1000}{18}\times75\times20{,}0\,\mathrm J\\
&\simeq 83{,}3\,\mathrm{kJ}.
\end{aligned}$$

La quantité brûlée est $n=(3/46)\,\mathrm{mol}$. La bombe étant rigide, la mesure fournit d’abord l’estimation d’une **énergie interne** de combustion :

$$\begin{aligned}
\Delta_\mathrm{r}U^\circ_{2,\mathrm{exp}}
&\simeq-\frac{Q_{\text{bain}}}{n}\\
&\simeq-1278\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Pour des gaz parfaits, en négligeant les termes de volume des phases condensées, $\Delta_\mathrm{r}H^\circ=\Delta_\mathrm{r}U^\circ+\Delta\nu_gRT$. Pour la réaction de Q4, $\Delta\nu_g=2-3=-1$. La correction à 298 K vaut donc environ $-2{,}5\,\mathrm{kJ\,mol^{-1}}$ :

$$\boxed{\Delta_\mathrm{r}H^\circ_{2,\mathrm{exp}}(298\,\mathrm K)\simeq-1{,}28\times10^3\,\mathrm{kJ\,mol^{-1}}}$$

### Q6
#### Solution

Avec l’eau liquide, la somme des enthalpies standard de formation donne :

$$\begin{aligned}
\Delta_\mathrm{r}H_2^\circ
&=2\Delta_\mathrm{f}H^\circ(\mathrm{CO_2(g)})+3\Delta_\mathrm{f}H^\circ(\mathrm{H_2O(l)})-\Delta_\mathrm{f}H^\circ(\mathrm{C_2H_5OH(l)})\\
&=[2(-394)+3(-286)-(-277)]\,\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_\mathrm{r}H_2^\circ(298\,\mathrm K)=-1369\,\mathrm{kJ\,mol^{-1}}}$$

La valeur calorimétrique est inférieure en valeur absolue d’environ **6,5 %**. L’ordre de grandeur est bon ; attribuer au seul bain toute l’énergie libérée sous-estime la chaleur de combustion si une partie échauffe la bombe ou est perdue vers l’extérieur. Une condensation incomplète de l’eau produite diminuerait également la chaleur récupérée.

## Diagrammes potentiel-pH du manganèse et de l’éthanol

### Q7
#### Solution

À pH fixé, les degrés d’oxydation élevés sont favorisés aux potentiels élevés. Avec l’oxygène au degré $-\mathrm{II}$ et l’hydrogène au degré $+\mathrm{I}$, on obtient les attributions suivantes :

| Espèce | Degré d’oxydation de Mn | Domaine |
|---|---:|---|
| $\mathrm{MnO_4^-}$ | $+\mathrm{VII}$ | Tout en haut, aux potentiels les plus oxydants |
| $\mathrm{MnO_4^{2-}}$ | $+\mathrm{VI}$ | En milieu très basique, entre permanganate et dioxyde de manganèse |
| $\mathrm{MnO_2(s)}$ | $+\mathrm{IV}$ | Aux potentiels intermédiaires, au-dessus des domaines du manganèse(II) |
| $\mathrm{Mn^{2+}}$ | $+\mathrm{II}$ | Sous le dioxyde, du côté des pH faibles, à gauche de la verticale de précipitation |
| $\mathrm{Mn(OH)_2(s)}$ | $+\mathrm{II}$ | Sous le dioxyde, à droite de cette verticale |
| $\mathrm{Mn(s)}$ | $0$ | Tout en bas, aux potentiels les plus réducteurs |

**Les domaines 4 et 5 sont donc ceux de l’ion $\mathrm{Mn^{2+}}$ et de son hydroxyde** : ce sont les deux seules espèces de la liste séparées par un équilibre sans échange d’électrons. Les étiquettes numériques individuelles ne sont pas lisibles dans l’extraction.

### Q8
#### Solution

À l’apparition du précipité, l’équilibre $\mathrm{Mn(OH)_2(s)}\rightleftharpoons\mathrm{Mn^{2+}}+2\,\mathrm{OH^-}$ est atteint avec $[\mathrm{Mn^{2+}}]=C$. En assimilant les activités aux concentrations divisées par $c^\circ=1\,\mathrm{mol\,L^{-1}}$ :

$$\begin{aligned}
K_s&=(C/c^\circ)\,a_{\mathrm{OH^-}}^2,\\
\mathrm{pOH}&=\tfrac12\bigl(\mathrm{p}K_s+\log_{10}(C/c^\circ)\bigr)\\
&=\tfrac12(12{,}7-2)=5{,}35.
\end{aligned}$$

Comme $\mathrm{p}K_e=14$, la frontière a pour équation :

$$\boxed{\mathrm{pH}=8{,}65}$$

### Q9
#### Solution

À la frontière acide éthanoïque/éthanoate, les concentrations des deux formes sont égales. La relation acide-base donne :

$$\boxed{\mathrm{pH}=\mathrm{p}K_a=4{,}8}$$

La frontière acide éthanoïque/éthanol correspond à la demi-équation de réduction :

$$\mathrm{CH_3COOH}+4\,\mathrm{H^+}+4\,e^-\rightleftharpoons\mathrm{CH_3CH_2OH}+\mathrm{H_2O}.$$

À la frontière, les activités de l’acide et de l’alcool sont égales. La relation de Nernst se réduit à :

$$\boxed{E=(0{,}037-0{,}060\,\mathrm{pH})\,\mathrm V}$$

Ce segment concerne le côté $\mathrm{pH}\leq4{,}8$, où la forme acide prédomine sur l’éthanoate.

### Q10
#### Solution

La demi-équation est :

$$\mathrm{MnO_2(s)}+4\,\mathrm{H^+}+2\,e^-\rightleftharpoons\mathrm{Mn^{2+}}+2\,\mathrm{H_2O(l)}.$$

À la frontière, $a_{\mathrm{Mn^{2+}}}=10^{-2}$. En notant $E_b$ le potentiel de frontière, la loi de Nernst donne :

$$\begin{aligned}
E_b&=E^\circ+\frac{0{,}060\,\mathrm V}{2}\log_{10}\!\left(\frac{a_{\mathrm{H^+}}^4}{a_{\mathrm{Mn^{2+}}}}\right)\\
&=E^\circ+(0{,}060-0{,}120\,\mathrm{pH})\,\mathrm V.
\end{aligned}$$

Il faut donc lire l’ordonnée à pH nul, ou y extrapoler la droite :

$$\boxed{E^\circ(\mathrm{MnO_2/Mn^{2+}})=E_b(0)-0{,}060\,\mathrm V}$$

**La valeur numérique n’est pas déductible du texte fourni** : l’axe est gradué, mais le trait permettant d’y lire l’ordonnée a disparu.

### Q11
#### Solution

Le manganèse neutre, de numéro atomique 25, a pour configuration fondamentale $[\mathrm{Ar}]\,3d^5\,4s^2$. Lors de l’ionisation, les électrons de la sous-couche externe $4s$ sont retirés avant ceux de $3d$. Ainsi :

$$\boxed{\mathrm{Mn^{2+}}:\ [\mathrm{Ar}]\,3d^5}$$

## Dosage de l’éthanol par oxydation et titrage en retour

### Q12
#### Solution

Par conservation de la quantité d’éthanol, le volume à prélever est $V_1=C_2V_f/C_1$, soit **5 mL de $S_1$ pour une fiole jaugée de 50 mL**.

Verser un peu de $S_1$ dans un bécher propre. Rincer une pipette jaugée de 5 mL avec $S_1$, puis prélever à l’aide d’une propipette. Transférer la prise dans la fiole jaugée de 50 mL. Ajouter de l’eau distillée, agiter, puis compléter au trait de jauge, le bas du ménisque à hauteur des yeux. Boucher et homogénéiser par retournements.

### Q13
#### Solution

En milieu acide, l’éthanol est oxydé en acide éthanoïque et le permanganate est réduit en manganèse(II) :

$$\mathrm{CH_3CH_2OH}+\mathrm{H_2O}\longrightarrow\mathrm{CH_3COOH}+4\,\mathrm{H^+}+4\,e^-,$$

$$\mathrm{MnO_4^-}+8\,\mathrm{H^+}+5\,e^-\longrightarrow\mathrm{Mn^{2+}}+4\,\mathrm{H_2O}.$$

Après élimination de vingt électrons :

$$\boxed{5\,\mathrm{CH_3CH_2OH}+4\,\mathrm{MnO_4^-}+12\,\mathrm{H^+}\longrightarrow5\,\mathrm{CH_3COOH}+4\,\mathrm{Mn^{2+}}+11\,\mathrm{H_2O}}$$

### Q14
#### Solution

L’oxydation $\mathrm{Fe^{2+}}\longrightarrow\mathrm{Fe^{3+}}+e^-$ doit être comptée cinq fois pour une réduction du permanganate :

$$\boxed{\mathrm{MnO_4^-}+5\,\mathrm{Fe^{2+}}+8\,\mathrm{H^+}\longrightarrow\mathrm{Mn^{2+}}+5\,\mathrm{Fe^{3+}}+4\,\mathrm{H_2O}}$$

### Q15
#### Solution

**L’oxydation de l’éthanol par le permanganate est trop lente pour un titrage direct précis.** On risquerait de prendre la persistance temporaire de la couleur du permanganate pour un excès définitif. On fait donc réagir à chaud un excès connu d’oxydant, puis on titre l’excès restant par les ions fer(II).

### Q16
#### Solution

D’après Q14, la quantité de permanganate restant après oxydation est le cinquième de la quantité de fer(II) versée à l’équivalence. En millimoles :

$$\begin{aligned}
n_{\text{initial}}(\mathrm{MnO_4^-})&=C_3V_3=1{,}0\,\mathrm{mmol},\\
n_{\text{restant}}(\mathrm{MnO_4^-})&=\frac{C_4V_E}{5}=0{,}40\,\mathrm{mmol},\\
n_{\text{consommé}}(\mathrm{MnO_4^-})&=0{,}60\,\mathrm{mmol}.
\end{aligned}$$

D’après Q13, **dans la prise de 2,00 mL** de $S_2$ :

$$\boxed{n_{2,\text{prise}}=\tfrac54\,n_{\text{consommé}}(\mathrm{MnO_4^-})=7{,}5\times10^{-4}\,\mathrm{mol}}$$

La concentration correspondante est $C_2=n_{2,\text{prise}}/V_2$, de valeur nominale $0{,}375\,\mathrm{mol\,L^{-1}}$. **Dans la totalité des 50 mL de $S_2$**, la quantité vaut donc :

$$\boxed{n_{2,\text{total}}=C_2V_f\simeq1{,}9\times10^{-2}\,\mathrm{mol}}$$

En remontant la dilution d’un facteur dix :

$$\boxed{C_1=10C_2\simeq3{,}8\,\mathrm{mol\,L^{-1}}}$$

### Q17
#### Solution

Les ions $\mathrm{H^+}$ sont consommés dans le bilan de Q13. L’acide apporté en excès maintient le milieu assez acide pour favoriser la réduction jusqu’à $\mathrm{Mn^{2+}}$, plutôt qu’un arrêt à $\mathrm{MnO_2(s)}$, et pour que la forme acide $\mathrm{CH_3COOH}$ prédomine sur l’éthanoate.

À pH acide fixé, **le domaine du permanganate est à des potentiels supérieurs au domaine de l’éthanol** : les deux réactifs n’ont pas de domaine commun, tandis que $\mathrm{Mn^{2+}}$ et $\mathrm{CH_3COOH}$ peuvent coexister. L’oxydation est donc thermodynamiquement favorisée dans les conditions du tracé ; le diagramme ne préjuge pas de sa rapidité.

## Pile à combustible à éthanol

### Q18
#### Solution

Pour une pile à électrolyte conducteur de protons, le schéma fonctionnel complété est :

```text
Circuit extérieur : anode (−) ── e⁻ → récepteur ── e⁻ → cathode (+)
Électrolyte       : anode (−) ───────── H⁺ ──────────→ cathode (+)

À l’anode   : CH₃CH₂OH et H₂O entrent ; CO₂ sort.
À la cathode : O₂ entre ; H₂O sort.
```

L’oxydation à l’anode libère les électrons qui traversent le récepteur. Les protons produits à l’anode traversent l’électrolyte vers la cathode, où est réduit le dioxygène.

### Q19
#### Solution

**Avantages :** l’éthanol liquide est facile à stocker et à distribuer, moins toxique que le méthanol et susceptible d’être produit à partir de biomasse. La pile convertit directement l’énergie chimique en énergie électrique en utilisant le dioxygène de l’air.

**Inconvénients :** l’éthanol est inflammable et son oxydation complète est lente ; elle nécessite des électrocatalyseurs, souvent coûteux. Une oxydation incomplète diminue l’énergie électrique récupérée. La pile émet du $\mathrm{CO_2}$ en fonctionnement.

### Q20
#### Solution

À **l’anode**, l’oxydation complète donne :

$$\boxed{\mathrm{C_2H_5OH}+3\,\mathrm{H_2O}\longrightarrow2\,\mathrm{CO_2}+12\,\mathrm{H^+}+12\,e^-}$$

À **la cathode**, à la même échelle :

$$\boxed{3\,\mathrm{O_2}+12\,\mathrm{H^+}+12\,e^-\longrightarrow6\,\mathrm{H_2O}}$$

Leur somme redonne la réaction de Q4.

### Q21
#### Solution

Pour la réaction de Q4, à 298 K :

$$\begin{aligned}
\Delta_\mathrm{r}S_2^\circ
&=2S_m^\circ(\mathrm{CO_2(g)})+3S_m^\circ(\mathrm{H_2O(l)})-S_m^\circ(\mathrm{C_2H_5OH(l)})-3S_m^\circ(\mathrm{O_2(g)})\\
&=[2(214)+3(70)-161-3(205)]\,\mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-138\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

Avec l’enthalpie de Q6, $\Delta_\mathrm{r}G_2^\circ=\Delta_\mathrm{r}H_2^\circ-T\Delta_\mathrm{r}S_2^\circ\simeq-1328\,\mathrm{kJ\,mol^{-1}}$. Douze moles d’électrons sont échangées par mole d’éthanol :

$$\boxed{U_{\text{vide}}^\circ=-\frac{\Delta_\mathrm{r}G_2^\circ}{12F}\simeq1{,}15\,\mathrm V}$$

Le potentiel du couple acide éthanoïque/éthanol ne convient pas : le produit carboné de cette pile est $\mathrm{CO_2}$.

## Le rhodium, catalyseur du reformage

### Q22
#### Solution

Le krypton termine la quatrième période à $Z=36$. Le rhodium, $Z=45$, se situe neuf cases plus loin, dans le bloc $d$, après les deux cases du bloc $s$ de la nouvelle période. Il est en **cinquième période, neuvième colonne (groupe 9)**.

### Q23
#### Solution

Une maille cubique à faces centrées contient $8/8+6/2=4$ atomes. Sa masse volumique fournit son arête $a$ :

$$\begin{aligned}
a&=\left(\frac{4M(\mathrm{Rh})}{\rho N_A}\right)^{1/3}\\
&\simeq\left(\frac{4\times103}{12{,}4\times6{,}0\times10^{23}}\right)^{1/3}\mathrm{cm}\\
&\simeq3{,}81\times10^{-8}\,\mathrm{cm}.
\end{aligned}$$

Les atomes sont tangents le long de la diagonale d’une face, d’où $4r=a\sqrt 2$. Ainsi :

$$\boxed{r_{\mathrm{Rh}}=\frac{\sqrt 2}{4}\left(\frac{4M(\mathrm{Rh})}{\rho N_A}\right)^{1/3}\simeq135\,\mathrm{pm}}$$

## Bilan

La fermentation conserve dans l’éthanol une grande partie de l’énergie chimique du glucose. La distinction décisive pour les deux applications électrochimiques est le produit d’oxydation : le dosage s’arrête à l’acide éthanoïque, avec **quatre électrons** cédés par molécule d’éthanol ; la pile réalise idéalement l’oxydation jusqu’au dioxyde de carbone, avec **douze électrons** cédés.
