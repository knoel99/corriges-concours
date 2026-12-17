# Centrale-Supélec PC — Chimie 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b6a41163c48830ad10cc13dddc758e11906f62c6#diff-5f783dafff9693d9ca0537b7741465ac54b452e5f04778c703e9c93593d82e1a) |

## Présentation du sujet

L'épreuve, d'une durée de 4 h avec calculatrice, comporte 52 questions. Elle étudie la libération locale d'un alcool par la lumière : choix de l'excitation (I), synthèse et caractérisation d'un ester cinnamique photolabile (II), puis introduction de l'alcool par ouverture d'une oxazolone (III). La partie IV rassemble les critères d'utilisation *in vivo*.

## Partie I — Comparaison des excitations mono et biphotonique

### I.A – Excitation monophotonique

### Q1
#### Solution
L'énergie du photon absorbé est égale à l'énergie gagnée par l'entité. Pour une longueur d'onde dans le vide :
$$\boxed{E_{\mathrm{exc}}-E_{\mathrm{fond}}=\frac{hc}{\lambda_1}}$$

### Q2
#### Solution
Le zinc cède deux électrons et chaque Ti(IV) en capte un. La différence des potentiels standard, $0{,}06-(-0{,}76)=0{,}82\ \mathrm V$, est favorable à cette réaction. En incluant la mise en solution du chlorure et l'hydratation :
$$\boxed{2\,\mathrm{TiCl_4}+\mathrm{Zn}+12\,\mathrm{H_2O}\longrightarrow 2\,[\mathrm{Ti(H_2O)_6}]^{3+}+\mathrm{Zn^{2+}}+8\,\mathrm{Cl^-}}$$

### Q3
#### Solution
Le dioxygène dissous oxyde Ti(III) en Ti(IV). La différence des potentiels standard entre les couples $\mathrm{O_2/H_2O}$ et Ti(IV)/Ti(III) vaut $1{,}23-0{,}06=1{,}17\ \mathrm V$ et favorise cette oxydation. Le bilan en milieu acide s'écrit
$$4\,\mathrm{Ti^{3+}}+\mathrm{O_2}+4\,\mathrm{H^+}\longrightarrow 4\,\mathrm{Ti^{4+}}+2\,\mathrm{H_2O}.$$
**L'argon évite la réoxydation par l'air** et donc la modification du spectre pendant la mesure.

### Q4
#### Solution
Le titane neutre, de numéro atomique 22, a la configuration $[\mathrm{Ar}]\,3d^2 4s^2$. On retire d'abord les deux électrons $4s$, puis un électron $3d$. **La configuration de valence de Ti(III) est $3d^1$**, avec $4s$ vide.

### Q5
#### Solution
Les six eaux apportent six doublets donneurs et Ti(III) apporte un électron, soit **13 électrons dans le diagramme $\sigma$**.

| Niveaux du complexe | Remplissage |
|---|---|
| Les six OM liantes du bas, par groupes de une, trois, puis deux en remontant | Un doublet par OM, soit 12 électrons |
| Le groupe de trois OM non liantes $t_{2g}$, issues de $d_{xy},d_{xz},d_{yz}$ | Un électron dans l'une des trois |
| Le groupe de deux OM antiliantes $e_g^*$, suivi des deux groupes antiliants supérieurs | Vides |

Dans les colonnes de fragments : un électron dans les $3d$ du métal et deux électrons par orbitale donneuse du fragment des six ligands.

### Q6
#### Solution
Tracer une flèche de l'OM **$t_{2g}$ occupée vers une OM $e_g^*$ vide**. Le maximum d'absorbance de la figure 3 se lit vers $500\ \mathrm{nm}$. L'écart octaédrique vaut alors
$$\begin{aligned}
\Delta_o&=\frac{hc}{\lambda_{\max}}\\
&\simeq4{,}0\times10^{-19}\ \mathrm J\\
&\simeq2{,}5\ \mathrm{eV}.
\end{aligned}$$

### I.B – Excitation biphotonique

### Q7
#### Solution
Le même écart énergétique est franchi avec deux photons au lieu d'un :
$$\frac{2hc}{\lambda_2}=\frac{hc}{\lambda_1}.$$
Ainsi, **$\lambda_2=2\lambda_1$**. Une bande à un photon dans le visible, vers 500 nm, correspond à une excitation à deux photons vers $1\ \mathrm{\mu m}$, dans le **proche infrarouge**.

### Q8
#### Solution
La probabilité d'absorption simultanée de deux photons varie comme le **carré du flux photonique local**. Le faisceau concentré au foyer atteint pendant une impulsion un flux par unité de surface très élevé. Hors du petit volume focal, l'excitation biphotonique devient négligeable, sans être rigoureusement interdite.

### Q9
#### Solution
En assimilant les impulsions à des créneaux de durée $\tau$, l'énergie d'une impulsion est $P_{\text{crête}}\tau$. À la fréquence $f$, la puissance moyenne s'écrit
$$\begin{aligned}
P_{\rm moy}&=P_{\text{crête}}\tau f\\
&=300\times10^3\times50\times10^{-15}\times76\times10^6\ \mathrm W\\
&\simeq 1{,}1\ \mathrm W.
\end{aligned}$$
La puissance moyenne ne représente que **$3{,}8\times10^{-6}$ de la puissance de crête**. On atteint l'intensité instantanée nécessaire sans exposer les tissus en continu à une telle puissance, ce qui contribue à limiter leur échauffement et leur photodégradation.

### Q10
#### Solution
La figure 8 montre notamment que les hémoglobines et les mélanines absorbent moins aux longueurs d'onde du laser, dans le proche infrarouge, qu'entre 350 et 490 nm, domaine de l'excitation monophotonique de même énergie. À épaisseur égale, l'absorbance du milieu traversé est donc plus faible. **Davantage de lumière excitatrice atteint un foyer situé en profondeur.**

## Partie II — Photolibération d'un alcool protégé sous forme d'ester cinnamique

### II.A – Synthèse d'un alcool protégé

### Q11
#### Solution
Le dibrome est un liquide volatil à température ambiante : sa pression de vapeur saturante à 20 °C vaut 23,3 kPa et ses vapeurs sont mortelles par inhalation. Le tribromure de pyridinium est un **solide ionique, moins volatil et plus commode à doser**. Il fournit du dibrome par l'équilibre $\mathrm{Br_3^-\rightleftharpoons Br_2+Br^-}$. Il reste corrosif et irritant.

### Q12
#### Solution
La transformation de l'aldéhyde B en $\mathrm{Ar{-}CH{=}CH{-}CO_2Et}$ est une oléfination de Wittig. Les structures sont
$$\begin{aligned}
\mathrm C&=\mathrm{BrCH_2CO_2Et},\\
\mathrm D&=\mathrm{Ph_3P{=}CHCO_2Et}.
\end{aligned}$$
C est le bromoacétate d'éthyle. La triphénylphosphine déplace le bromure par substitution nucléophile et donne le bromure de phosphonium $[\mathrm{Ph_3P^+{-}CH_2CO_2Et}]\mathrm{Br^-}$, précurseur de D.

### Q13
#### Solution
L'ion hydroxyde **déprotone le carbone entre le phosphonium et le carbonyle de l'ester**. Il forme l'ylure D, représentable par $\mathrm{Ph_3P^+{-}CH^-{-}CO_2Et}$, et de l'eau.

### Q14
#### Solution
B porte deux OH phénoliques acides. Une réaction acido-basique avec l'ylure peut régénérer le phosphonium et consommer du réactif au détriment de l'oléfination. **Masquer les deux phénols** évite cette compétition tout en laissant l'aldéhyde accessible.

### Q15
#### Solution
On réalise une **hydrogénolyse**, par exemple par $\mathrm{H_2}$ en présence de palladium sur charbon :
$$\mathrm{ArOCH_2Ph+H_2\longrightarrow ArOH+PhCH_3}.$$

### Q16
#### Solution
L'hydrure déprotone l'alcool :
$$\mathrm{ROH+H^-\longrightarrow RO^-+H_2}.$$
Le doublet de $\mathrm{RO^-}$ attaque le carbone de $\mathrm{ClCH_2OCH_3}$ portant Cl ; la liaison C–Cl se rompt vers le chlore. Cette substitution $\mathrm S_N2$ donne **$\mathrm{ROCH_2OCH_3}$**, un acétal mixte du méthanal. En milieu aqueux acide, la protonation d'un oxygène permet la coupure de l'acétal, puis l'intervention de l'eau :
$$\mathrm{ROCH_2OCH_3+H_2O\xrightarrow{H^+}ROH+HCHO+CH_3OH}.$$

### Q17
#### Solution
**Choisir le chlorure de triméthylsilyle**, en présence de pyridine, puis déprotéger les éthers silylés par $\mathrm{Bu_4NF}$ après l'oléfination. Le fluorure attaque sélectivement le silicium. L'hydrogénolyse risquerait de réduire C=C, l'acide aqueux d'hydrolyser l'ester et l'irradiation d'amorcer la photodéprotection du cinnamate.

### II.B – Mécanisme de la photo-déprotection de l'éthanol

### Q18
#### Solution
Soit Ar le groupe 3,5-dibromo-2,4-dihydroxyphényle. Z a la structure suivante :
```text
   Ar     CO2Et
     \   /
      C=C
     /   \
    H     H
```
Ar et $\mathrm{CO_2Et}$ sont du même côté de C=C dans Z, de côtés opposés dans E. **E et Z sont des diastéréoisomères de configuration.**

### Q19
#### Solution
Le doublet de l'oxygène phénolique **ortho** à la chaîne attaque le carbone du carbonyle de l'ester. Les électrons $\pi$ de C=O passent sur O. L'intermédiaire tétraédrique cyclique porte une charge positive sur l'oxygène phénolique et une charge négative sur l'oxygène de l'ancien carbonyle.

Le proton de l'oxygène phénolique est transféré à l'oxygène du groupe éthoxy, par l'intermédiaire du solvant. Lorsque l'oxygène chargé négativement reforme le carbonyle, la liaison acyle–OEt se rompt. On obtient **la lactone insaturée à six chaînons F et l'éthanol**. Dans E, une telle fermeture imposerait une double liaison trans dans le cycle à six chaînons.

### II.C – Suivi de la photo-déprotection de l'alcool par spectroscopie de RMN du proton

### Q20
#### Solution

| Proton(s) | $H_a$ | $H_b$ | $H_c$ | $H_d$ | $H_e$ | $H_f$ | $H_g$ |
|---|---|---|---|---|---|---|---|
| Signal | ⌀ | ⌀ | b | a | c | d | e |

Les OH échangent leurs protons avec $\mathrm{D_2O}$. Sur la figure B, le singulet b correspond au proton aromatique isolé $H_c$. Les doublets a et c correspondent respectivement à $H_d$ et à $H_e$, ce dernier étant du côté du carbonyle.

Le groupe éthyle donne un quadruplet de 2 H pour $\mathrm{OCH_2}$ et un triplet de 3 H pour $\mathrm{CH_3}$.

### Q21
#### Solution
Sur la figure 12, le doublet de E vers $6{,}05\ \mathrm{ppm}$ diminue pendant que le doublet de F vers $5{,}75\ \mathrm{ppm}$ croît. E et F coexistent à 10 et à 30 min. À 60 min, les signaux de E ont disparu. **La conversion est pratiquement totale à la limite de détection de la RMN.** La fenêtre reproduite ne montre pas directement l'éthanol.

Pour chiffrer la conversion à une date intermédiaire, on peut intégrer un signal isolé de E et normaliser son aire $S_E(t)$ à une référence commune à tous les spectres.
$$X_E(t)=1-\frac{S_E(t)}{S_E(0)}.$$

### Q22
#### Solution
Il faut mesurer, sur **un même doublet**, la distance $\Delta\delta$ entre les deux raies. À 250 MHz :
$$\boxed{J\,(\mathrm{Hz})=250\,\Delta\delta\,(\mathrm{ppm})}.$$
Sur la figure 12, le doublet isolé vers $6{,}05\ \mathrm{ppm}$ à 0 min présente un écart d'environ $0{,}058\ \mathrm{ppm}$, soit **$J_E\simeq14{,}5\ \mathrm{Hz}$**. À 60 min, le doublet vers $5{,}75\ \mathrm{ppm}$ présente un écart d'environ $0{,}033\ \mathrm{ppm}$, soit **$J_F\simeq8{,}3\ \mathrm{Hz}$**. À chaque date, le second doublet de la même paire de protons donne la même constante.

Les valeurs sont dans les plages fournies pour deux H vinyliques **trans** dans E (11–18 Hz) et **cis** dans F (6–14 Hz). La baisse du couplage est cohérente avec l'isomérisation suivie de la lactonisation.

### II.D – Compromis hydrophile-lipophile de l'ester cinnamique E

### Q23
#### Solution
L'incertitude à 95 % est arrondie à 0,09, puis l'estimation au même rang décimal :
$$\boxed{\mathrm pK_{a,2}=8{,}43\pm0{,}09\quad(95\,\%)}.$$

### Q24
#### Solution
En numérotant 1 le carbone aromatique porteur de la chaîne cinnamique, les phénols sont en 2 et 4, les bromes en 3 et 5.

| Forme | Position 2 | Position 4 |
|---|---|---|
| $\mathrm{AH_2}$ | OH | OH |
| $\mathrm{AH^-}$, microforme proposée | OH | $\mathrm{O^-}$ |
| $\mathrm{A^{2-}}$ | $\mathrm{O^-}$ | $\mathrm{O^-}$ |

C'est le **phénol en 4**, entre deux bromes à effet inductif attracteur, que l'on propose de déprotoner préférentiellement. Les constantes macroscopiques ne déterminent pas à elles seules la répartition des deux monoanions de position. L'ester éthylique reste intact.

### Q25
#### Solution
On néglige $\mathrm{A^{2-}}$ dans le domaine du tableau 2. Les absorbances extrêmes $A_0=0{,}13$ et $A_1=1{,}25$ sont assimilées à celles des deux formes pures à la même concentration totale $c$.

Notons $\varepsilon_0$ et $\varepsilon_1$ les coefficients d'absorption molaire à 365 nm de l'acide et du monoanion. La loi de Beer–Lambert donne
$$\begin{aligned}
A&=\ell\bigl(\varepsilon_0[\mathrm{AH_2}]+\varepsilon_1[\mathrm{AH^-}]\bigr),\\
A_0&=\ell\varepsilon_0c,\\
A_1&=\ell\varepsilon_1c.
\end{aligned}$$
Comme $c=[\mathrm{AH_2}]+[\mathrm{AH^-}]$, on en déduit
$$\begin{aligned}
A-A_0&=(A_1-A_0)\frac{[\mathrm{AH^-}]}{c},\\
A_1-A&=(A_1-A_0)\frac{[\mathrm{AH_2}]}{c}.
\end{aligned}$$
D'où, en exprimant les concentrations en $\mathrm{mol\,L^{-1}}$ avec $c^\circ=1\ \mathrm{mol\,L^{-1}}$, la relation demandée :
$$[\mathrm{H_3O^+}](A-A_0)=K_{a,1}(A_1-A).$$
À demi-conversion acido-basique, $A=(A_0+A_1)/2=0{,}69$ et $\mathrm{pH}=\mathrm pK_{a,1}$. L'interpolation entre pH 4,7 et 5,2 donne 4,87. **On retient $\mathrm pK_{a,1}\simeq4{,}9$.**

### Q26
#### Solution
Le premier $\mathrm pK_a$ est dans l'intervalle biologique 4,5–7,4. À pH 4,5, la forme neutre est majoritaire et peut se partager dans les lipides. À pH 7,4, le monoanion prédomine, avec une contribution du dianion : les formes chargées sont favorisées en milieu aqueux. **Le compromis recherché est possible**, sans que ces seules mesures prouvent la perméabilité membranaire *in vivo*.

### II.E – Application de la fluorescence moléculaire au suivi de la photo-déprotection

### Q27
#### Solution
$$\boxed{A=\log_{10}\!\left(\frac{I_0}{I_t}\right)}.$$

### Q28
#### Solution
Le flux de photons absorbés est $I_0-I_t$. Une fraction $\Phi_F$ donne des photons de fluorescence. En unités de flux photonique, à un facteur instrumental de collecte près :
$$\boxed{I_F=\Phi_F I_0(1-10^{-A})}.$$

### Q29
#### Solution
À faible absorbance, $1-10^{-A}\simeq(\ln 10)A$. Avec $A=\varepsilon\ell c$, on obtient **$I_F=KI_0c$**, avec, dans la convention précédente :
$$\boxed{K=(\ln 10)\Phi_F\varepsilon\ell\simeq2{,}3\,\Phi_F\varepsilon\ell}.$$

### Q30
#### Solution
Les deux étapes photochimiques ont, sous l'éclairement fixé, des constantes apparentes du premier ordre. Les bilans sont :
$$\begin{aligned}
\frac{\mathrm d[\mathrm E]}{\mathrm dt}&=-k_1[\mathrm E]+k_{-1}[\mathrm Z],\\
\frac{\mathrm d[\mathrm Z]}{\mathrm dt}&=k_1[\mathrm E]-(k_{-1}+k_2)[\mathrm Z],\\
\frac{\mathrm d[\mathrm F]}{\mathrm dt}&=k_2[\mathrm Z].
\end{aligned}$$
Leur somme est nulle : **$[\mathrm E]+[\mathrm Z]+[\mathrm F]=c_0$**.

### Q31
#### Solution
Dans le modèle de prééquilibre, $[\mathrm Z]/[\mathrm E]=K^\circ$. Le bilan de matière donne alors
$$[\mathrm Z]=\frac{K^\circ}{1+K^\circ}(c_0-[\mathrm F]).$$
En remplaçant dans la troisième équation de Q30 :
$$\begin{aligned}
\frac{\mathrm d[\mathrm F]}{\mathrm dt}+\alpha[\mathrm F]&=\alpha c_0,\\
\alpha&=\frac{k_2K^\circ}{1+K^\circ}.
\end{aligned}$$
Avec $K^\circ=k_1/k_{-1}$, on trouve $\alpha\simeq7{,}9\times10^{-4}\ \mathrm{s^{-1}}$.

### Q32
#### Solution
La solution vérifiant $[\mathrm F](0)=0$ est :
$$\boxed{[\mathrm F](t)=c_0(1-\exp(-\alpha t))}.$$

### Q33
#### Solution
Seule F émet. À haute dilution :
$$\boxed{I_F(t)=KI_0c_0(1-\exp(-\alpha t))}.$$
Sur la figure 15, le signal croît puis tend vers un plateau, conformément à la loi. La pente expérimentale est cependant faible au départ, augmente puis diminue après un point d'inflexion. Le modèle impose au contraire une pente $KI_0c_0\alpha$ maximale dès l'origine, qui décroît ensuite continûment. **L'évolution de la pente au début invalide le modèle.**

### Q34
#### Solution
Lignes à insérer dans les trois parties correspondantes de la figure C :

```python
E0 = 5.7e-6
Z0 = 0.0
F0 = 0.0
```

```python
def f(Y: np.ndarray, t: float):
    L1 = -k1 * Y[0] + km1 * Y[1]
    L2 = k1 * Y[0] - (km1 + k2) * Y[1]
    L3 = k2 * Y[1]
    return np.array([L1, L2, L3])
```

```python
IF = K * I0 * F
```

### Q35
#### Solution
Avec $[\mathrm Z](0)=0$, le modèle complet donne $[\mathrm F]'(0)=0$ et $[\mathrm F]''(0)=k_1k_2c_0>0$. Z doit d'abord s'accumuler. **La figure 16 reproduit le démarrage à faible pente, l'inflexion et l'approche du plateau observés en figure 15.** Les ordonnées des deux figures ne sont pas graduées, ce qui limite la comparaison à l'allure des courbes.

## Partie III — Photolibération d'un alcool protégé à partir d'une oxazolone

### III.A – Synthèse de la coumarine F’

### Q36
#### Solution
**Un des deux H du $\mathrm{CH_2}$ entre $\mathrm{NO_2}$ et $\mathrm{CO_2Et}$** est arraché. La base conjuguée est stabilisée par délocalisation de la charge sur les oxygènes du nitro (nitronate) et sur celui du carbonyle (énolate), ainsi que par les effets inductifs attracteurs.

### Q37
#### Solution
Les $\mathrm pK_a$ tabulés, 11,2 pour l'acide conjugué de la pipéridine et 5,8 pour le nitroacétate, indiquent que la pipéridine est suffisamment basique pour former l'anion. **On évite d'introduire de la soude**, qui risquerait de saponifier l'ester de départ ou d'ouvrir la lactone produite.

### Q38
#### Solution
Notons Ar le groupe 2-hydroxy-4-diéthylaminophényle. Un mécanisme possible est le suivant.

1. La pipéridine déprotone le nitroacétate. Son anion attaque **par le carbone** le carbonyle de $\mathrm{ArCHO}$ ; après protonation de l'alcoolate on obtient $\mathrm{Ar{-}CH(OH){-}CH(NO_2){-}CO_2Et}$.
2. La base arrache le H porté par le carbone voisin du nitro et du carbonyle. Le doublet forme la liaison C=C et le groupe hydroxyle part sous forme d'ion hydroxyde. Cette crotonisation donne $\mathrm{Ar{-}CH{=}C(NO_2){-}CO_2Et}$ avec perte nette d'eau.
3. Dans la géométrie où Ar et l'ester se trouvent du même côté de C=C, le phénolate ortho attaque le carbonyle de l'ester. L'intermédiaire tétraédrique reforme le carbonyle en expulsant $\mathrm{EtO^-}$, ensuite protoné en éthanol. La lactone obtenue est **F1, la 7-diéthylamino-3-nitrocoumarine**.

Le bilan de la condensation et de la lactonisation libère une molécule d'eau et une molécule d'éthanol.

### Q39
#### Solution
Le groupe nitro est réduit en amine par un transfert de six électrons. Chaque Sn(II) en fournit deux. Pour les formes organiques dessinées :
$$\boxed{\mathrm{RNO_2}+3\,\mathrm{Sn^{2+}}+6\,\mathrm{H^+}\longrightarrow\mathrm{RNH_2}+3\,\mathrm{Sn^{4+}}+2\,\mathrm{H_2O}}.$$
Une protonation supplémentaire de l'amine est possible dans le milieu acide.

### Q40
#### Solution
Réaliser une **N-acétylation** de l'amine primaire de F2, par exemple par l'anhydride acétique en présence de pyridine. Le groupe $\mathrm{-NH_2}$ devient $\mathrm{-NHCOCH_3}$, comme dans F’.

### III.B – Introduction du substrat alcool

### III.B.1 – Étude du protocole expérimental de la dernière étape

### Q41
#### Solution
NaH est une **base** qui convertit le butan-1-ol en nucléophile butan-1-olate :
$$\mathrm{NaH+BuOH\longrightarrow BuONa+H_2(g)}.$$

### Q42
#### Solution
Avec les masses molaires du tableau et la masse volumique du butanol à 0 °C :
$$\begin{aligned}
n(\mathrm{NaH})&=\frac{0{,}200}{24}\ \mathrm{mol}=8{,}33\ \mathrm{mmol},\\
n(\mathrm{BuOH})&=\frac{0{,}500\times0{,}83}{71}\ \mathrm{mol}=5{,}85\ \mathrm{mmol},\\
n(\mathrm{Oxa})&=\frac{0{,}853}{316}\ \mathrm{mol}=2{,}70\ \mathrm{mmol}.
\end{aligned}$$
L'hydrure est en excès devant BuOH. Il se forme environ **2,17 équivalents de butanolate par Oxa** : un pour l'ouverture de l'oxazolone, un pour la désacétylation de l'oxygène phénolique par transfert d'acétyle à $\mathrm{BuO^-}$. **Oxa est limitante.**

La formule $\mathrm{C_4H_{10}O}$ du butan-1-ol donne une masse molaire d'environ $74\ \mathrm{g\,mol^{-1}}$ au lieu de 71 dans le sujet. On trouve alors environ $5{,}6\ \mathrm{mmol}$ de butan-1-ol, soit 2,1 équivalents par Oxa. Le butanolate reste en léger excès.

### Q43
#### Solution
Après addition d'eau, neutralisation et extraction :

- **Phase aqueuse** : eau, ions $\mathrm{Na^+}$ et $\mathrm{Cl^-}$, fraction du THF et du butanol résiduel ; éventuellement des espèces hydrosolubles issues de réactions secondaires.
- **Phase organique** : dichlorométhane, ester E’ sous forme neutre extractible, acétate de butyle provenant de la désacétylation, butanol résiduel, une partie du THF et d'éventuelles traces d'Oxa non transformée.

Le THF et le butanol se répartissent entre les deux phases. L'eau a détruit l'hydrure résiduel avec dégagement de dihydrogène. Après la neutralisation par HCl, le butanolate résiduel se retrouve sous forme de butanol.

### Q44
#### Solution
Le dichlorométhane est **peu miscible à l'eau**, dissout le produit organique neutre et constitue la phase inférieure, plus dense que l'eau. Son ébullition à 40 °C permet de le retirer facilement sous pression réduite. Sa volatilité est aussi un inconvénient : vapeurs nocives, irritation et caractère cancérogène suspecté. Manipuler sous hotte et collecter les déchets halogénés.

### Q45
#### Solution
Une mole d'Oxa peut donner une mole de E’. Le rendement isolé est :
$$\boxed{\eta=\frac{m(\mathrm{E'})/M(\mathrm{E'})}{m(\mathrm{Oxa})/M(\mathrm{Oxa})}=\frac{0{,}695/348}{0{,}853/316}\simeq74\,\%}.$$

### III.B.2 – Mécanisme d'ouverture du cycle à 5 chaînons

### Q46
#### Solution
**C6**, carbone du carbonyle, et **C4**, carbone lié à N3 et O5, sont appauvris en électrons. L'oxygène et l'azote sont plus électronégatifs que le carbone. **C1**, le carbone $\beta$ du carbonyle conjugué, est aussi électrophile, comme le montre la forme mésomère $\mathrm{C_1^+{-}C_2{=}C_6{-}O_7^-}$.
C2, lié à N, porte une charge partielle faiblement positive dans le calcul fourni.

### Q47
#### Solution
Le groupe $\mathrm{OBu}$ se retrouve sur le carbonyle de l'ester : l'attaque a donc eu lieu sur **C6**, de charge partielle $+0{,}30$, la plus positive. Le nucléophile oxygéné est chargé et peu polarisable : cette préférence est compatible avec un **contrôle de charge**. Un raisonnement fondé uniquement sur le plus grand coefficient en valeur absolue dans la BV favoriserait C1 ($0{,}64$) et non C6 ($0{,}38$).

### Q48
#### Solution
Le doublet de $\mathrm{BuO^-}$ attaque C6 ; la liaison $\pi$ C6=O7 est déplacée vers O7. L'oxyanion tétraédrique reforme C6=O7 en rompant **C6–O5** vers O5. Le nouvel ester est $\mathrm{C6(=O7)OBu}$. Sur la chaîne ouverte, l'anion est délocalisé :
$$\mathrm{{-}N3{=}C4(Me){-}O5^-}\ \longleftrightarrow\ \mathrm{{-}N3^-{-}C4(Me){=}O5}.$$
La protonation sur N donne **le motif $\mathrm{-NHCOCH_3}$ de E’**. Sur Oxa, la désacétylation du phénol et sa reprotonation au traitement aqueux complètent le bilan.

### Q49
#### Solution
De l'amide E’ à l'acide imidique E’’, on remplace N–H, N–C et C=O par O–H, N=C et C–O. Par les énergies moyennes de dissociation :
$$\begin{aligned}
\Delta_rH^\circ&\simeq D_{\mathrm{N-H}}+D_{\mathrm{N-C}}+D_{\mathrm{C=O}}-D_{\mathrm{O-H}}-D_{\mathrm{N=C}}-D_{\mathrm{C-O}}\\
&=(389+292+750-362-615-368)\ \mathrm{kJ\,mol^{-1}}\\
&=+86\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$
**La transformation vers E’’ est endothermique ; l'amide E’ est favorisé enthalpiquement.**

### Q50
#### Solution
Sous l'hypothèse $\Delta_rS^\circ=0$, on assimile $\Delta_rG^\circ$ à l'enthalpie estimée. À $T=283{,}15\ \mathrm K$ :
$$\boxed{K^\circ_{\mathrm{E'\to E''}}=\exp\!\left(-\frac{\Delta_rG^\circ}{RT}\right)\simeq\exp\!\left(-\frac{86000}{8{,}314\times283{,}15}\right)\simeq1{,}4\times10^{-16}}.$$
Le rapport des activités $a_{\mathrm{E''}}/a_{\mathrm{E'}}$ est donc extrêmement petit à l'équilibre.

### Q51
#### Solution
La loi de van ’t Hoff donne :
$$\frac{\mathrm d\ln K^\circ_{\mathrm{E'\to E''}}}{\mathrm dT}=\frac{\Delta_rH^\circ}{RT^2}>0.$$
Pour un système initialement à l'équilibre à $T_1$, on a $Q_r=K^\circ(T_1)$. Juste après un refroidissement à $T_2<T_1$, la composition est inchangée et, dans le modèle de solution idéale, $Q_r$ vaut toujours $K^\circ(T_1)$.

Or $K^\circ(T_2)<K^\circ(T_1)$, donc $Q_r>K^\circ(T_2)$ et le système évolue de E’’ vers E’. Il faut donc **diminuer la température**. Le choix de 10 °C va dans ce sens, avec un équilibre déjà très fortement en faveur de E’ à cette température.

## Partie IV — Conclusion

### Q52
#### Solution
Une seringue optique doit **masquer l'activité dans l'obscurité**, rester stable en milieu biologique et présenter un compromis entre solubilité aqueuse et passage membranaire. Elle doit libérer rapidement et efficacement l'alcool **intact**, sous une excitation biphotonique accessible dans le proche infrarouge : bonne pénétration, excitation confinée au foyer et dommages limités. Les espèces introduites et les sous-produits doivent être biocompatibles. La formation stœchiométrique d'un **sous-produit fluorescent** distinct du précurseur est un avantage pour localiser et suivre la libération.

## Bilan

La localisation provient de la dépendance quadratique en éclairement ; la libération provient de l'isomérisation qui rend possible une lactonisation. La coumarine relie ainsi l'événement chimique au signal optique. L'oxazolone permet d'introduire l'alcool plus tard dans la synthèse, avec un rendement isolé de 74 % dans l'exemple du butan-1-ol.
