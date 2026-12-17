# CCINP TPC — Physique 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/51441cde555e6482734055327a308e7f22c98e4e#diff-bfd78bda2165be91ffcc5d730866e480581132b34783d27b50b809bb87bd5fc5) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2020 (lundi 4 mai, 14 h–18 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, à questions (Q1 à Q50) :

- **Problème 1 — « Canal de la paix » mer Rouge → mer Morte (Q1–Q31)** : bilan volumique de la mer Morte et modèle cinétique de l'évaporation (partie I) ; écoulement de Poiseuille dans le pipeline, loi de Hagen-Poiseuille, résistance hydraulique, nombre de Reynolds (partie II) ; bilan énergétique, relation de Bernoulli, pertes de charge (diagramme de Moody), turbine hydroélectrique et puissance maximale (partie III).
- **Problème 2 — Le four à micro-ondes (Q32–Q50)** : dimensions de la cavité et longueur d'onde de fonctionnement (partie I) ; réseau métallique de la porte, réflexion des micro-ondes et transparence à la lumière visible (partie II) ; confinement des ondes dans la cavité, équations de Maxwell, ondes stationnaires et modes propres (partie III) ; pénétration de l'onde dans le métal, ARQS, profondeur de peau et vecteur de Poynting (partie IV).

## Problème 1, partie I — Modèle dynamique de l'évaporation de l'eau de la mer Morte (Q1–Q11)

### Q1
#### Solution
Le document 1 donne une baisse de niveau d'environ 1 m par an et une surface actuelle de 637 km². Le volume d'eau perdu en un an est :

$$V_{\text{perdu}} = 1\ \text{m} \times 637\times10^{6}\ \text{m}^{2} = 6{,}37\times10^{8}\ \text{m}^{3}$$

$$\boxed{V_{\text{perdu}} \approx 6{,}4\times10^{8}\ \text{m}^{3}\ \text{par an}}$$

### Q2
#### Solution
Bilan volumique annuel sur la mer Morte (surface $S = 6{,}37\times10^{8}\ \text{m}^{2}$) : la variation de volume vaut la somme des apports (Jourdain + pluie) diminuée de l'évaporation. L'apport du Jourdain vaut, sur un an ($T_{an} = 365\times24\times3600 = 3{,}1536\times10^{7}$ s) :

$$V_J = D_V T_{an} \approx 5{,}05\times10^{8}\ \text{m}^{3}$$

La pluviométrie ($h_p = 60$ mm $= 6{,}0\times10^{-2}$ m) apporte :

$$V_p = h_p S \approx 3{,}8\times10^{7}\ \text{m}^{3}$$

Le volume perdu net étant $V_{perdu} = 6{,}37\times10^{8}\ \text{m}^{3}$, le volume évaporé est :

$$V_{\text{évap}} = V_{\text{perdu}} + V_J + V_p \approx 1{,}18\times10^{9}\ \text{m}^{3}$$

soit une hauteur d'eau évaporée :

$$\boxed{h_{\text{évap}} = \frac{V_{\text{évap}}}{S} \approx 1{,}85\ \text{m en un an}}$$

### Q3
#### Solution
En cas d'assèchement complet du Jourdain ($V_J = 0$), la baisse annuelle de niveau vaut l'évaporation diminuée de la pluie :

$$\Delta h = h_{\text{évap}} - h_p \approx 1{,}79\ \text{m}$$

$$\boxed{\Delta h \approx 1{,}8\ \text{m par an}}$$

**Commentaire** : la baisse passerait de 1 m/an à environ 1,8 m/an, soit presque le double. L'évaporation est donc le phénomène dominant ; le Jourdain ne compensait qu'environ 0,8 m/an de la baisse.

### Q4
#### Solution
Le flux de $\vec{j}_L$ à travers l'élément $\mathrm d\vec S$ orienté vers le gaz est un débit massique. Pendant $\mathrm dt$, la masse évaporée vaut donc

$$\boxed{\text{d}m = \vec{j}_L\cdot\text{d}\vec{S}\, \text{d}t}$$

Avec $\vec{j}_L = j_L\,\vec{u}$ normale à l'interface et dirigée vers le gaz, $\text{d}m = j_L\, \text{d}S\, \text{d}t$.

### Q5
#### Solution
Notons $u=u^*$ la vitesse quadratique moyenne et $m=m^*$ la masse d'une molécule. Parmi les $n_V$ molécules par unité de volume, un sixième se déplace vers le bas (un tiers selon l'axe vertical, la moitié dans chaque sens).

Pendant $\mathrm dt$, ces molécules parcourent $u\,\mathrm dt$. Celles qui atteignent l'interface sont donc initialement dans la colonne de cette hauteur et de base $\mathrm dS$. Leur nombre vaut

$$\text{d}N = \frac{1}{6}\, n_V\, \text{d}S\, u\, \text{d}t$$

et leur masse totale :

$$\boxed{\text{d}m_{G} = m\,\text{d}N = \frac{1}{6}\, m\, n_V\, u\, \text{d}S\, \text{d}t}$$

### Q6
#### Solution
$j_G$ est la densité de flux de masse de vapeur se liquéfiant, donc $j_G = \text{d}m_G/(\text{d}S\, \text{d}t)$ :

$$j_G = \frac{1}{6}\, m\, n_V\, u$$

Le gaz parfait vérifie $p_V = n_V k_B T$ et $m/k_B = M/R$ (avec $m = M/N_A$ et $k_B = R/N_A$), d'où :

$$j_G = \frac{p_V M u}{6 R T} = \frac{p_V}{2}\sqrt{\frac{M}{3RT}}$$

en utilisant $u = \sqrt{3RT/M}$. Ainsi :

$$\boxed{j_G = \frac{p_V}{2}\sqrt{\frac{M}{3RT}}}$$

### Q7
#### Solution
À l'équilibre diphasique, le flux de liquide qui s'évapore compense exactement le flux de vapeur qui se liquéfie : $j_L = j_G$, et la pression partielle de vapeur vaut la pression de vapeur saturante $p_V = p_S$. D'après Q6 :

$$\boxed{j_L = \frac{p_S}{2}\sqrt{\frac{M}{3RT}}}$$

### Q8
#### Solution
$p_{S0}$ est la **pression de vapeur saturante de l'eau à la température de référence $T_0$** : la loi $p_S(T) = p_{S0}\exp\left[\frac{L_V}{R}\left(\frac{1}{T_0}-\frac{1}{T}\right)\right]$ passe par le point $(T_0, p_{S0})$.

### Q9
#### Solution
D'après Q7, $j_L$ est proportionnel à $p_S(T)/\sqrt T$. La loi fournie donne, avec $T$ en kelvins,

$$\frac{1}{j_L}\frac{\mathrm d j_L}{\mathrm dT} = \frac{1}{T^2}\left(\frac{L_V}{R}-\frac{T}{2}\right).$$

Sur la figure 5, $p_S$ passe d'environ $0{,}006$ bar à $0{,}125$ bar entre 273 et 323 K. On en déduit

$$\frac{L_V}{R}\approx\frac{\ln(0{,}125/0{,}006)}{1/273-1/323}\approx 5{,}4\times 10^3\ \text{K}.$$

Cette valeur dépasse largement $T/2$ sur tout l'intervalle. **Le flux d'évaporation augmente donc fortement avec la température.**

### Q10
#### Solution
À température commune $T$, on suppose que le flux sortant du liquide conserve la valeur de Q7, indépendante de $p_V$. Le flux de condensation reste celui de Q6. En comptant positivement les transferts vers le gaz, on obtient

$$\boxed{j_T = j_L - j_G = \frac{p_S(T) - p_V}{2}\sqrt{\frac{M}{3RT}}}$$

**Commentaire** : $j_T > 0$ (évaporation nette) si $p_V < p_S$ ; $j_T = 0$ à l'équilibre ($p_V = p_S$) ; $j_T < 0$ (condensation nette) si $p_V > p_S$. À température fixée, une baisse de la pression partielle de vapeur augmente le flux net.

### Q11
#### Solution
D'après Q10, **chauffer le liquide** augmente $p_S(T)$ et **renouveler l'air par de l'air plus sec** réduit $p_V$ au voisinage de la surface. Abaisser la pression totale n'agit dans ce modèle que si cela réduit $p_V$.

**Augmenter l'aire d'échange** accroît le débit total d'évaporation $j_T S$ à densité de flux uniforme inchangée.

## Problème 1, partie II — Analyse de l'écoulement dans le pipeline (Q12–Q19)

Données : $\rho = 1{,}1\times10^{3}\ \text{kg·m}^{-3}$ ; $\eta = 1{,}1\times10^{-3}\ \text{Pa·s}$ ; $l = 200\ \text{km} = 2{,}0\times10^{5}\ \text{m}$ ; diamètre $d = 3{,}0\ \text{m}$ donc $R = 1{,}5\ \text{m}$ ; $g = 9{,}8\ \text{m·s}^{-2}$.

L'unité imprimée pour $g$ à la page 6 comporte une coquille.

### Q12
#### Solution
L'écoulement est supposé **stationnaire** : le champ de vitesse $\vec{v}(M)$ ne dépend pas du temps. La quantité de mouvement du fluide contenu à l'instant $t$ dans le cylindre fixe de rayon $r$ et de longueur $l$ vaut $\iiint \rho\vec{v}\,\text{d}\tau$, une intégrale sur un volume fixe d'un champ indépendant du temps : elle est donc constante au cours du temps.

Comme le profil $v(r)$ est identique sur les deux bases, chaque anneau de même rayon y transporte le même débit de quantité de mouvement. Aucun fluide ne traverse la surface latérale. Les flux entrant et sortant se compensent donc eux aussi.

### Q13
#### Solution
Le système (cylindre de fluide de rayon $r$, longueur $l$) est soumis à :

- la **force de pression** à l'entrée ($x=0$) : $P_1\pi r^{2}\,\vec{u_x}$ ;
- la **force de pression** à la sortie ($x=l$) : $-P_2\pi r^{2}\,\vec{u_x}$ ;
- la **force de viscosité** exercée par la veine extérieure sur le cylindre. C'est l'action opposée à celle donnée figure 7, soit $\vec F_{\text{visq}} = 2\pi r l\,\eta\,(\mathrm dv/\mathrm dr)\,\vec u_x$. Elle est dirigée suivant $-\vec u_x$ pour un profil décroissant.

Les forces de pression latérales se compensent par symétrie. On néglige la pesanteur.

### Q14
#### Solution
En régime stationnaire, le théorème de la résultante dynamique donne une résultante des forces égale au flux sortant de quantité de mouvement diminué du flux entrant. Leur égalité (Q12) donne $\sum \vec F=\vec 0$. En projection sur l'axe de la conduite,

$$\pi r^{2}(P_1 - P_2) + 2\pi r l\, \eta\, \frac{\text{d}v_x}{\text{d}r} = 0$$

d'où :

$$\frac{\text{d}v_x}{\text{d}r} = -\frac{r(P_1-P_2)}{2\eta l}$$

En intégrant de $r$ à $R$ avec la condition d'adhérence $v_x(R) = 0$ :

$$\boxed{\vec v(M) = \frac{R^{2}-r^{2}}{4\eta l}(P_1-P_2)\,\vec u_x}$$

(profil parabolique).

### Q15
#### Solution
Le débit volumique à travers une section droite est $D_V = \iint \vec{v}\cdot\text{d}\vec{S}$ :

$$D_V = \int_{0}^{R} v(r)\, 2\pi r\, \text{d}r = \frac{2\pi(P_1-P_2)}{4\eta l}\int_{0}^{R}(R^{2}-r^{2})r\,\text{d}r$$

$$\boxed{D_V = \frac{\pi R^{4}}{8\eta l}(P_1-P_2) = \frac{S R^{2}}{8\eta l}(P_1-P_2)}$$

avec $S = \pi R^{2}$ : c'est la **loi de Hagen-Poiseuille**.

### Q16
#### Solution
Par analogie avec la **loi d'Ohm** $U = RI$ en électrocinétique, on écrit la chute de pression $\Delta P = P_1 - P_2$ sous la forme $\Delta P = R_{hyd}\, D_V$, ce qui définit la **résistance hydraulique** :

$$\boxed{R_{hyd} = \frac{8\eta l}{\pi R^{4}} = \frac{8\eta l}{S R^{2}}}$$

**Commentaire** : $R_{hyd} \propto 1/R^{4}$, alors qu'une résistance électrique de mêmes dimensions vaut $R_{el} = \rho_{el} l/S \propto 1/R^{2}$. La résistance hydraulique est donc beaucoup plus sensible au rayon de la conduite.

### Q17
#### Solution
La **vitesse débitante** est le rapport du débit volumique à la section : $V = D_V/S$. D'après Q15 :

$$\boxed{V = \frac{R^{2}}{8\eta l}(P_1-P_2)}$$

C'est la vitesse moyenne ; c'est aussi la moitié de la vitesse maximale $v(0) = R^{2}(P_1-P_2)/(4\eta l)$ au centre de la conduite.

### Q18
#### Solution
Résistance hydraulique :

$$R_{hyd} = \frac{8\eta l}{\pi R^{4}} = \frac{8 \times 1{,}1\times10^{-3} \times 2{,}0\times10^{5}}{\pi \times (1{,}5)^{4}}$$

$$\boxed{R_{hyd} \approx 1{,}1\times10^{2}\ \text{Pa·s·m}^{-3}}$$

La mer Morte étant située 423 m sous le niveau de la mer Rouge, la chute de pression estimée (ordre de grandeur hydrostatique sur la même hauteur) vaut :

$$\Delta P = \rho g (Z_{rou}-Z_{mor}) = 1{,}1\times10^{3} \times 9{,}8 \times 423$$

$$\boxed{\Delta P \approx 4{,}6\times10^{6}\ \text{Pa}}$$

On en déduit :

$$D_V = \frac{\Delta P}{R_{hyd}} = \frac{4{,}56\times10^{6}}{1{,}11\times10^{2}} \approx 4{,}1\times10^{4}\ \text{m}^{3}\,\text{s}^{-1}$$

$$V = \frac{D_V}{S} \approx \frac{4{,}1\times10^4}{7{,}07}\ \text{m/s}$$

$$\boxed{D_V \approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s} \qquad V \approx 5{,}8\times10^{3}\ \text{m/s}}$$

### Q19
#### Solution
Avec la longueur $l$ de la formule imprimée en Q19, on obtient

$$\boxed{Re_l = \frac{\rho V l}{\eta} \approx 1{,}2\times10^{15}}.$$

Pour déterminer le régime, la figure 9 utilise le **diamètre** $d$ de la conduite. Avec la vitesse de Q18,

$$\boxed{Re_d = \frac{\rho V d}{\eta} \approx 1{,}7\times10^{10}}$$

Cet écoulement est **très turbulent** ($Re_d \gg 2\times10^{3}$, seuil de transition laminaire/turbulent). **La loi de Hagen-Poiseuille n'était donc pas applicable** : elle suppose un écoulement laminaire, et la vitesse obtenue (~5,8 km/s) est d'ailleurs absurde, signe que le modèle laminaire échoue ici.

## Problème 1, partie III — Bilan énergétique (Q20–Q31)

### Q20
#### Solution
Le **système ouvert** $\Sigma$ est le volume fixe entre les sections 1 et 2. En régime stationnaire, la même masse $\mathrm dm=D_m\,\mathrm dt$ entre et sort pendant $\mathrm dt$. Le **système fermé** comprend les mêmes particules aux deux instants représentés.

```text
                 1                     2
Sens du débit    |-------------------->|
À t       [ dm  ]|     contenu de Σ    |
À t + dt         |     contenu de Σ    |[ dm  ]
```

À $t$, on prend le contenu de $\Sigma$ et la tranche entrante. À $t+\mathrm dt$, on retrouve le contenu de $\Sigma$ et la tranche sortie.

L'énergie stockée dans $\Sigma$ est constante. En posant $\Delta X=X_2-X_1$, la variation d'énergie du système fermé est donc $\mathrm dm\,\Delta(u+e_c+e_p)$.

La pression pousse à l'entrée et résiste à la sortie. Son travail vaut

$$\delta W_p=p_1\frac{\mathrm dm}{\rho_1}-p_2\frac{\mathrm dm}{\rho_2}.$$

Le premier principe, divisé par $\mathrm dm$, donne

$$\Delta(u+e_c+e_p)=w_u+q+\frac{p_1}{\rho_1}-\frac{p_2}{\rho_2}.$$

En regroupant les termes de pression avec l'énergie interne massique selon $h=u+p/\rho$, on obtient

$$\boxed{\Delta h+\Delta e_c+\Delta e_p=w_u+q}$$

### Q21
#### Solution
La conduite est calorifugée ($q=0$) et le fluide ne reçoit aucun travail utile ($w_u=0$). Avec $e_p=gz$, le premier principe donne

$$\Delta\left(h + \frac{v^{2}}{2} + gz\right) = 0$$

Pour une particule de fluide en évolution adiabatique réversible, la variation d'énergie interne massique est le travail de compression $\mathrm du=-p\,\mathrm d(1/\rho)$. Elle est nulle par incompressibilité. Ainsi $\Delta h=\Delta p/\rho$ et

$$\Delta\left(\frac{p}{\rho} + \frac{v^{2}}{2} + gz\right) = 0$$

soit, en multipliant par $\rho$ :

$$\boxed{\Delta p + \frac{\rho}{2}\Delta(v^{2}) + \rho g\, \Delta z = 0}$$

(relation de Bernoulli).

### Q22
#### Solution
La **pression totale** $P_{tot} = p + \frac{\rho v^{2}}{2} + \rho g z$ est la somme, par unité de volume (en J/m³), de l'énergie de pression ( $p$ ), de l'énergie cinétique ( $\rho v^{2}/2$ ) et de l'énergie potentielle de pesanteur ( $\rho g z$ ) du fluide : c'est l'énergie mécanique totale par unité de volume.

Si une étude expérimentale donnait $\Delta P_{tot} \neq 0$ le long de l'écoulement, on conclurait que **la relation de Bernoulli n'est pas vérifiée** : il existe des pertes de charge (dissipation visqueuse) ou des échanges d'énergie avec une machine (pompe, turbine).

### Q23
#### Solution
On néglige les variations de pression et de vitesse entre l'entrée et la sortie du pipeline, comme demandé. Il reste

$$\Delta P_{tot} = \rho g\,(Z_{mor} - Z_{rou}) = -\rho g \times 423\ \text{m}$$

$$\boxed{\Delta P_{tot} = -1{,}1\times10^{3} \times 9{,}8 \times 423 \approx -4{,}6\times10^{6}\ \text{Pa}}$$

**La pression totale chute d'environ 4,6 MPa.** En l'absence de turbine, toute l'énergie mécanique disponible est dissipée dans la conduite par les frottements.

### Q24
#### Solution
Dans l'encart de la figure 9, la ligne « conduite d'eau potable ancienne » donne $\varepsilon=1{,}0\ \text{mm}$. On obtient

$$\frac{\varepsilon}{d}=\frac{1{,}0\times10^{-3}}{3{,}0}\approx 3{,}3\times10^{-4}.$$

À droite du diagramme, les courbes de rugosités relatives $2\times10^{-4}$ et $5\times10^{-4}$ tendent vers des valeurs voisines de $0{,}014$ et $0{,}017$. Par interpolation, on retient pour la suite

$$\boxed{f\approx 0{,}015}$$

### Q25
#### Solution
La définition $f=2d\,|\Delta P_{tot}|/(\rho V^2 l)$ fait intervenir la valeur absolue de la variation de pression totale. Avec Q23 et Q24,

$$V^2=\frac{2dg(Z_{rou}-Z_{mor})}{fl}\approx 8{,}29\ \text{m}^2\,\text{s}^{-2}.$$

$$\boxed{V\approx 2{,}88\ \text{m/s}}$$

Pour la section $S=\pi d^2/4$ du pipeline, on en déduit

$$\boxed{D_V=VS\approx 20{,}35\ \text{m}^3/\text{s}}$$

On garde des chiffres de calcul pour le bilan suivant. On vérifie que $Re_d\approx 8{,}6\times10^6$, en accord avec le régime très turbulent.

### Q26
#### Solution
Notons $S_{\text{mer}}=6{,}37\times10^8\ \text{m}^2$ la surface de la mer Morte. Les apports du Jourdain et de la pluie, diminués de l'évaporation, correspondent déjà à une baisse de 1 m en un an (Q1–Q2). Le pipeline ajoute $D_V T_{an}\approx 6{,}42\times10^8\ \text{m}^3$.

$$\boxed{\Delta h=\frac{D_V T_{an}}{S_{\text{mer}}}-1\ \text{m}\approx +0{,}008\ \text{m en un an}}$$

Le niveau serait **pratiquement stable**. Le débit de compensation vaut environ $20{,}2\ \text{m}^3/\text{s}$. La précision de la lecture graphique ne permet pas d'affirmer le signe de l'écart.

### Q27
#### Solution
La définition de la pression totale donne, à pression statique et vitesse inchangées,

$$P_{tot}(E)-P_{tot}(S)=\rho g(Z_E-Z_S)=\rho g\Delta Z_{tu}.$$

En divisant la puissance donnée par $D_V$, on obtient

$$\frac{P_u}{D_V}=\rho g\Delta Z_{tu}-\frac{\rho K V^2}{2}.$$

On élimine $\Delta Z_{tu}$ et on utilise $V=4D_V/(\pi d^2)$.

$$\boxed{P_{tot}(E) - P_{tot}(S) = \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2} = \frac{P_u}{D_V} + \frac{8\rho K D_V^{2}}{\pi^{2} d^{4}}}$$

### Q28
#### Solution
Le long d'un tronçon de longueur $L$ sans machine, la pression totale diminue. La perte positive vaut $|\Delta P_{tot}|=f\rho V^2 L/(2d)$. Avec $V=4D_V/(\pi d^2)$, on obtient

$$\boxed{P_{tot}(A) - P_{tot}(E) = \frac{f\rho V^{2} l_{AE}}{2d} = \frac{8 f \rho l_{AE} D_V^{2}}{\pi^{2} d^{5}}}$$

$$\boxed{P_{tot}(S) - P_{tot}(B) = \frac{f\rho V^{2} l_{SB}}{2d} = \frac{8 f \rho l_{SB} D_V^{2}}{\pi^{2} d^{5}}}$$

On a $l_{AE}+l_{SB}=l$, longueur totale de la canalisation.

### Q29
#### Solution
On additionne les chutes de pression totale sur le trajet A → E → S → B.

$$
\begin{aligned}
P_{tot}(A)-P_{tot}(B)={}&[P_{tot}(A)-P_{tot}(E)]\\
&+[P_{tot}(E)-P_{tot}(S)]\\
&+[P_{tot}(S)-P_{tot}(B)].
\end{aligned}
$$

Comme en Q23, les différences de pression statique et de vitesse entre A et B sont négligées. Seul le terme d'altitude subsiste. En regroupant les résultats de Q27 et Q28 avec $l_{AE}+l_{SB}=l$, on trouve

$$\rho g(Z_{rou}-Z_{mor}) = \frac{f\rho V^{2} l}{2d} + \frac{P_u}{D_V} + \frac{\rho K V^{2}}{2}$$

d'où, avec $V = D_V/S$ :

$$\boxed{P_u = D_V\left[\rho g(Z_{rou}-Z_{mor}) - \frac{\rho D_V^{2}}{2S^{2}}\left(K + \frac{f l}{d}\right)\right]}$$

### Q30
#### Solution
Posons $\Delta Z=Z_{rou}-Z_{mor}=423\ \text{m}$ et $C=K+fl/d$. Alors $P_u(D_V)=\rho g\Delta Z\,D_V-\frac{\rho C}{2S^2}D_V^3$. Sa dérivée vaut

$$\frac{\mathrm dP_u}{\mathrm dD_V}=\rho g\Delta Z-\frac{3\rho C}{2S^2}D_V^2.$$

Pour $D_V\geq 0$, elle passe du signe positif au signe négatif en son unique zéro. La puissance y est maximale.

$$\boxed{D_{V,\text{opt}} = S\sqrt{\frac{2g\Delta Z}{3(K+fl/d)}}}$$

Avec $S=\pi d^2/4\approx 7{,}07\ \text{m}^2$, $f=0{,}015$ et $K=400$, on a $C=400+1000=1400$.

$$\boxed{D_{V,\text{opt}}\approx 9{,}93\ \text{m}^3/\text{s}}$$

À l'optimum, l'annulation de la dérivée implique que le terme de pertes vaut le tiers du terme moteur. Ainsi,

$$\boxed{P_{u,\max}=\frac{2}{3}\rho g\Delta Z\,D_{V,\text{opt}}\approx 30\ \text{MW}}$$

### Q31
#### Solution
L'apport annuel du pipeline vaut désormais $D_{V,\text{opt}}T_{an}\approx 3{,}13\times10^8\ \text{m}^3$. D'après le bilan de Q26,

$$\boxed{\Delta h=\frac{D_{V,\text{opt}}T_{an}}{S_{\text{mer}}}-1\ \text{m}\approx -0{,}51\ \text{m en un an}}$$

Au maximum de puissance, le pipeline ne compense qu'environ la moitié du déficit annuel. **Le niveau continuerait de baisser**, environ deux fois moins vite qu'actuellement.

## Problème 2, partie I — Généralités (Q32–Q33)

### Q32
#### Solution
D'après le document 2, les dimensions de la cavité sont $L \times H \times P = 373 \times 233 \times 370$ mm, avec L = largeur, H = hauteur, P = profondeur. Donc :

$$\boxed{d_x = 373\ \text{mm} = 0{,}373\ \text{m} \,(\text{largeur})}$$

$$\boxed{d_y = 370\ \text{mm} = 0{,}370\ \text{m} \,(\text{profondeur})}$$

$$\boxed{d_z = 233\ \text{mm} = 0{,}233\ \text{m} \,(\text{hauteur})}$$

### Q33
#### Solution
La fréquence indiquée dans le document 2 vaut $f=(2\,450\pm 50)\ \text{MHz}$. Pour la valeur centrale,

$$\lambda=\frac{c}{f}=\frac{3{,}00\times10^8}{2{,}450\times10^9}\ \text{m}\approx 12{,}24\ \text{cm}.$$

Au premier ordre, $\Delta\lambda\simeq\lambda\,\Delta f/f\approx0{,}25\ \text{cm}$. Les fréquences extrêmes de 2,40 et 2,50 GHz donnent respectivement 12,50 et 12,00 cm. En arrondissant l'incertitude par excès, on obtient

$$\boxed{\lambda = (12{,}2 \pm 0{,}3)\ \text{cm}}$$

## Problème 2, partie II — La porte (Q34–Q38)

### Q34
#### Solution
L'indice usuel d'un verre ordinaire dans le visible est :

$$\boxed{n_{verre} \approx 1{,}5}\quad (1{,}4 \text{ à } 1{,}6 \text{ selon la composition})$$

Le verre est **dispersif**. Son indice dépend de la fréquence et peut donc être différent à $2{,}45\ \text{GHz}$, même pour un verre de composition inchangée.

### Q35
#### Solution
Si l'on assimile le verre au vide, son indice vaut :

$$\boxed{n = 1}$$

### Q36
#### Solution
Soient $A$ et $B$ deux fentes telles que $\overrightarrow{AB}=a\vec e_x$. D'après les angles orientés de la figure 13, les projections sur $Ox$ des vecteurs unitaires de propagation incident et réfléchi sont respectivement $\sin i$ et $-\sin i'$.

De $A$ à $B$, le trajet depuis un même plan d'onde incident augmente algébriquement de $a\sin i$. Le trajet restant jusqu'à un même plan d'onde émergent varie de $-a(-\sin i')$. La différence de marche totale vaut donc $\delta=a\sin i+a\sin i'$.

Pour des interférences constructives, le déphasage $2\pi\delta/\lambda$ doit être un multiple entier de $2\pi$. Ainsi,

$$\boxed{a(\sin i'+\sin i)=\nu\lambda,\qquad \nu\in\mathbb Z}$$

### Q37
#### Solution
Sur une rangée du document 3, la distance entre le premier et le sixième centre est voisine de 10 mm d'après la règle. Ces cinq intervalles donnent **un pas $a\approx 2{,}0\ \text{mm}$**.

Chaque sinus est compris entre $-1$ et $1$. La borne supérieure, atteinte à la limite des incidences rasantes de même signe, vaut

$$\max_{i,i'}\left|\frac{a}{\lambda}(\sin i'+\sin i)\right|=\frac{2a}{\lambda}\approx \frac{4{,}0\times10^{-3}}{0{,}122}\approx 3{,}3\times10^{-2}.$$

Le seul entier admissible est donc $\nu=0$. On a $\sin i'=-\sin i$, d'où, pour les angles de la figure 13,

$$\boxed{i'=-i}$$

La grille donne une **réflexion spéculaire**, comme une paroi métallique plane. La relation du réseau fixe la direction des ondes réfléchies. À elle seule, elle ne prouve pas que la puissance transmise est nulle.

### Q38
#### Solution
Les ouvertures de la grille réelle ont un diamètre $b$ de l'ordre du millimètre. Pour une longueur d'onde visible de $0{,}5\ \mu\text{m}$, on obtient

$$\frac{b}{\lambda_{\text{vis}}}\sim\frac{10^{-3}}{5\times10^{-7}}\sim 2\,000.$$

Les ouvertures sont donc grandes devant la longueur d'onde. La diffraction est faible et **la lumière visible traverse les trous**, ce qui permet de voir l'intérieur du four.

## Problème 2, partie III — Confinement des ondes électromagnétiques dans le four (Q39–Q45)

### Q39
#### Solution
Les quatre équations de Maxwell en présence de charges (densité volumique $\rho_e$) et de courants (densité volumique $\vec{j}$) :

$$\boxed{\operatorname{div}\vec{E} = \frac{\rho_e}{\varepsilon_0}}$$

$$\boxed{\operatorname{div}\vec{B} = 0}$$

$$\boxed{\operatorname{rot}\vec{E} = -\frac{\partial\vec{B}}{\partial t}}$$

$$\boxed{\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}}$$

### Q40
#### Solution
Sans charges ni courants, $\operatorname{div}\vec{E} = 0$. Avec l'identité $\operatorname{rot}\operatorname{rot}\vec{E} = \overrightarrow{\operatorname{grad}}(\operatorname{div}\vec{E}) - \Delta\vec{E} = -\Delta\vec{E}$ et Maxwell-Faraday puis Maxwell-Ampère :

$$
\begin{aligned}
-\Delta\vec E &= \operatorname{rot}\operatorname{rot}\vec E\\
&= -\frac{\partial}{\partial t}(\operatorname{rot}\vec B)\\
&= -\mu_0\varepsilon_0\frac{\partial^2\vec E}{\partial t^2}.
\end{aligned}
$$

d'où, avec $\mu_0\varepsilon_0 c^{2} = 1$ :

$$\boxed{\Delta\vec{E} - \frac{1}{c^{2}}\frac{\partial^{2}\vec{E}}{\partial t^{2}} = \vec{0}}$$

C'est l'**équation de d'Alembert** tridimensionnelle.

### Q41
#### Solution
Le champ $\vec{E}(M,t) = E_0\cos(kx-\varphi)\cos(\omega t)\,\vec{e_z}$ est une onde :

- **plane** (l'amplitude ne dépend que de $x$) ;
- **transverse** ($\vec{E} \perp \vec{u_x}$, axe des deux ondes progressives de sens opposés) ;
- **polarisée rectilignement** (direction fixe $\vec{e_z}$) ;
- **stationnaire** (produit d'une fonction de $x$ et d'une fonction de $t$ : nœuds et ventres fixes ; pas de propagation d'énergie en moyenne), et **monochromatique** (pulsation $\omega$ unique).

### Q42
#### Solution
Dans un conducteur parfait, $\vec{E} = \vec{0}$ dans le métal ; la composante tangentielle de $\vec{E}$ est continue à l'interface vide-métal, donc $\vec{E} = \vec{0}$ en $x = 0$ et en $x = d_x$. Avec $\vec{E} \parallel \vec{e_z}$ (tangentielle aux deux plans) :

- en $x=0$ : $\cos(-\varphi) = \cos\varphi = 0$, d'où la plus petite valeur positive $\varphi = \pi/2$ ;
- en $x=d_x$, on doit avoir $\sin(kd_x)=0$, donc $kd_x$ est un multiple entier de $\pi$. Les deux signes de $k$ ne changent que le signe global du champ. On retient $k>0$ pour numéroter les modes.

$$
\boxed{\begin{aligned}
\varphi &= \frac{\pi}{2},\\
k &= \frac{n\pi}{d_x},\quad n\in\mathbb N^*.
\end{aligned}}
$$

( $n = 0$ donnerait $k = 0$ et $\vec{E} = \vec{0}$, exclu ; on prend $n \geq 1$.) Le champ s'écrit $\vec{E} = E_0\sin(n\pi x/d_x)\cos(\omega t)\,\vec{e_z}$.

### Q43
#### Solution
À $t=0$, on trace les profils $E_z/E_0=\sin(n\pi x/d_x)$ sur le même intervalle. Les points (·) représentent le fondamental, les cercles (o) l'harmonique de rang 2 et les croix (x) celui de rang 3. Un disque plein (●) indique des tracés confondus à la précision du schéma.

```text
    Ez / E0
 +1 │       xxxx●oooooo    ···············          xxxxx       │
    │     xx ooo xx   ·●●●·               ·····   xx     xx     │
    │    x oo     ·●··    oo                   ··●·        x    │
    │   x o    ···  x       o                   x  ···      x   │
    │  xoo ····      x       oo                x      ····   x  │
    │ xo ··           x        o              x           ··  x │
    │●●··              x        oo           x              ···●│
  0 ●─────────┼─────────x─────────o─────────x─────────┼─────────● → x/dx
    │                    x         oo      x                  oo│
    │                     x          o    x                  o  │
    │                      x          oo x                 oo   │
    │                       x           ●                 o     │
    │                        x         x oo             oo      │
    │                         xx     xx    ooo       ooo        │
 −1 │                           xxxxx         ooooooo           │
    0        1/6       1/3       1/2       2/3       5/6        1
```

En plus des deux extrémités, le deuxième mode a un nœud en $d_x/2$, le troisième en $d_x/3$ et $2d_x/3$. Le champ change de signe à chaque nœud intérieur.

**Analogies** dans d'autres domaines de la physique : les **modes propres d'une corde vibrante fixée à ses deux extrémités** (corde de Melde) et les **modes propres du déplacement de l'air dans un tuyau sonore fermé aux deux extrémités** (colonne d'air vibrante).

### Q44
#### Solution
Sur la figure 15, on compte quatre ventres parallèlement à l'arête marquée $x$ et trois parallèlement à celle marquée $y$. Chaque ventre correspond à une demi-période spatiale dans la direction considérée. Ainsi,

$$\boxed{(m,p)=(4,3)}$$

Cette paire ne figure pas dans le tableau, qui ne donne que quelques exemples. À altitude fixée, on ne lit pas $q$. Avec les dimensions de Q32, la fréquence

$$f_q=\frac{c}{2}\sqrt{\left(\frac{4}{d_x}\right)^2+\left(\frac{3}{d_y}\right)^2+\left(\frac{q}{d_z}\right)^2}$$

croît strictement avec l'entier positif $q$. Or $f_2\approx 2{,}393\ \text{GHz}$ et $f_3\approx 2{,}792\ \text{GHz}$. Tout l'intervalle de fonctionnement $[2{,}400\,;\,2{,}500]\ \text{GHz}$ est entre ces deux valeurs.

**Aucun entier $q$ ne convient.** La figure représente une configuration de mode de cavité qui ne résonne pas dans la plage de fréquences du four étudié.

### Q45
#### Solution
Pour une onde stationnaire sinusoïdale unidimensionnelle, **deux nœuds successifs sont distants de $\lambda/2$**. La distance entre un nœud et le ventre voisin vaut **$\lambda/4$**.

Dans la cavité, même pour un mode unique, les espacements entre nœuds suivant $x$ et $y$ sont $d_x/m$ et $d_y/p$. La longueur d'onde dépend aussi de $q$, inaccessible sur une seule coupe horizontale.

Plusieurs modes du tableau sont proches de la fréquence de fonctionnement et peuvent contribuer au champ total. L'échauffement dépend de $\langle|\vec E_{\text{total}}|^2\rangle_t$ et la diffusion thermique peut brouiller les contours. Les taches irrégulières de la figure 16 ne fournissent donc pas un espacement unique permettant de déduire $\lambda$.

## Problème 2, partie IV — Pénétration de l'onde dans le métal (Q46–Q50)

### Q46
#### Solution
Dans l'**approximation des régimes quasi-stationnaires**, le temps de propagation des interactions à l'échelle $L$ du système est négligeable devant la durée caractéristique des variations. Pour un régime sinusoïdal, on demande $L/c\ll 1/f$.

Dans le métal, l'ARQS magnétique conduit à négliger la densité de courant de déplacement $\varepsilon_0\partial\vec E/\partial t$ devant celle de conduction $\vec j=\gamma\vec E$. Le rapport de leurs amplitudes vaut

$$\frac{\varepsilon_0\omega}{\gamma}=\frac{2\pi f\varepsilon_0}{\gamma}\approx 3{,}6\times10^{-9}\ll 1.$$

Cette approximation locale reste compatible avec l'atténuation et le déphasage du champ dans le métal.

### Q47
#### Solution
Avec le signe de l'énoncé et $k=k'-ik''$, on a

$$\exp[i(\omega t+kx)]=\exp(k''x)\exp[i(\omega t+k'x)].$$

La partie réelle du champ est donc

$$\boxed{\vec E(M,t)=E_0\,e^{k''x}\cos(\omega t+k'x)\,\vec e_z}$$

D'après la figure 17, le métal occupe $x<0$. L'amplitude décroît comme $e^{-k''|x|}$ lorsqu'on s'enfonce dans la paroi. À phase constante, $\mathrm dx/\mathrm dt=-\omega/k'<0$. L'onde se propage donc vers les $x$ décroissants en s'atténuant.

### Q48
#### Solution
En développant $k^2=(k'-ik'')^2$ et en identifiant les parties réelle et imaginaire de $k^2=-i\mu_0\gamma\omega$, on obtient

$$
\begin{aligned}
(k')^2-(k'')^2&=0,\\
2k'k''&=\mu_0\gamma\omega.
\end{aligned}
$$

Les deux réels sont positifs, donc ils sont égaux. Avec $\delta=\sqrt{2/(\mu_0\gamma\omega)}$, on trouve

$$\boxed{k'=k''=\frac{1}{\delta}}$$

$\delta$ est la **profondeur (ou distance) caractéristique d'atténuation** (profondeur de peau). Application numérique : $\omega = 2\pi \times 2{,}450\times10^{9} = 1{,}54\times10^{10}\ \text{rad/s}$.

$$\delta = \sqrt{\frac{2}{4\pi\times10^{-7} \times 38{,}0\times10^{6} \times 1{,}54\times10^{10}}} = \sqrt{\frac{2}{7{,}35\times10^{11}}}$$

$$\boxed{\delta\approx 1{,}65\times10^{-6}\ \text{m}\approx 1{,}65\ \mu\text{m}}$$

On en déduit $k'=k''\approx 6{,}06\times 10^5\ \text{m}^{-1}$.

### Q49
#### Solution
Posons $\theta=\omega t+k'x$. Comme $\vec e_z\times\vec e_y=-\vec e_x$, le produit $\vec R=\vec E\times\vec B/\mu_0$ des champs réels donne

$$
\boxed{\vec R(M,t)=-\frac{E_0^2 e^{2k''x}}{\mu_0\omega}
\left(k'\cos^2\theta+k''\sin\theta\cos\theta\right)\vec e_x}
$$

Sur une période, $\langle\cos^2\theta\rangle_t=1/2$ et $\langle\sin\theta\cos\theta\rangle_t=0$. Avec $k'=k''=1/\delta$, il reste

$$\boxed{\langle\vec R\rangle_t=-\frac{E_0^2}{2\mu_0\omega\delta}\,e^{2x/\delta}\,\vec e_x}$$

L'énergie est transportée en moyenne vers l'intérieur du métal, dans le sens des $x$ décroissants.

### Q50
#### Solution
La face extérieure est en $x=-e$, avec $e=2{,}00\ \text{mm}$. En notant $I(x)=\|\langle\vec R(x)\rangle_t\|$, la fraction de puissance subsistant après traversée du métal dans le modèle de Q49 vaut

$$\boxed{\frac{I(-e)}{I(0)}=\exp\left(-\frac{2e}{\delta}\right)}$$

Avec la valeur non arrondie de $\delta$, on trouve $2e/\delta\approx 2\,425$. À la fréquence nominale, cela correspond à un rapport d'environ $7\times10^{-1054}$, bien inférieur à $\exp(-2\,000)\approx 3\times10^{-869}$.

Pour fixer l'ordre de grandeur, répartir les $1{,}40\ \text{kW}$ absorbés par le four sur une face d'aire $d_y d_z$ donnerait environ $1{,}6\times10^4\ \text{W/m}^2$. Même à cette échelle, la contribution à travers la paroi pleine est **négligeable devant les $10{,}0\ \text{W/m}^2$ de l'énoncé**. Ce calcul ne permet pas de conclure sur les fuites éventuelles par la porte ou les joints.

## Bilan

- **Problème 1, partie I (évaporation)** : bilan volumique de la mer Morte ($V_{perdu} \approx 6{,}4\times10^{8}\ \text{m}^{3}/\text{an}$ ; $h_{\text{évap}} \approx 1{,}85$ m/an ; sans le Jourdain, baisse de ~1,8 m/an).

  Le modèle cinétique simplifié (fraction 1/6 des molécules, vitesse $u = \sqrt{3RT/M}$) donne $j_G = \frac{p_V}{2}\sqrt{M/(3RT)}$, d'où à l'équilibre $j_L = \frac{p_S}{2}\sqrt{M/(3RT)}$ et, hors équilibre, $j_T = \frac{p_S - p_V}{2}\sqrt{M/(3RT)}$.
- **Problème 1, partie II (Poiseuille)** : profil parabolique $v(r) = \frac{R^{2}-r^{2}}{4\eta l}\Delta P$ ; loi de Hagen-Poiseuille $D_V = \frac{SR^{2}}{8\eta l}\Delta P$ ; résistance hydraulique $R_{hyd} = \frac{8\eta l}{\pi R^{4}} \propto R^{-4}$ (contre $R^{-2}$ pour une résistance électrique).

  L'application numérique donne $R_{hyd} \approx 1{,}1\times10^{2}$ Pa·s·m⁻³, $\Delta P \approx 4{,}6$ MPa, $D_V \approx 4{,}1\times10^{4}\ \text{m}^{3}/\text{s}$, $V \approx 5{,}8$ km/s, $Re_d \approx 1{,}7\times10^{10}$ → régime turbulent, Hagen-Poiseuille non applicable.
- **Problème 1, partie III (énergétique)**. Le premier principe en système ouvert s'écrit $\Delta h+\Delta e_c+\Delta e_p=w_u+q$. Sous les hypothèses de Q21, Bernoulli donne $\Delta P_{tot}=0$. Dans le pipeline réel sans turbine, $\Delta P_{tot}\approx -4{,}6$ MPa.

  Avec $f\approx 0{,}015$, on obtient $V\approx 2{,}88$ m/s et $D_V\approx 20{,}35\ \text{m}^3/\text{s}$. Le niveau est pratiquement stable. Avec la turbine, la puissance maximale d'environ 30 MW est atteinte pour $D_{V,\text{opt}}\approx 9{,}93\ \text{m}^3/\text{s}$. Le niveau baisse alors d'environ 0,51 m par an.
- **Problème 2**. Dans la cavité de dimensions $0{,}373\times0{,}370\times0{,}233$ m, la longueur d'onde de fonctionnement vaut $(12{,}2\pm0{,}3)$ cm. Pour la grille de pas $a\approx 2$ mm, seul l'ordre réfléchi $\nu=0$ est possible. Les ouvertures laissent passer la lumière visible.

  Entre deux plans conducteurs, $\vec E=E_0\sin(n\pi x/d_x)\cos(\omega t)\vec e_z$. Dans la cavité tridimensionnelle, aucun mode d'indices $(m,p)=(4,3)$ ne résonne dans la plage de fonctionnement.

  Dans le métal, $k=(1-i)/\delta$ et $\delta\approx 1{,}65\ \mu\text{m}$. La densité de puissance moyenne est multipliée par $\exp(-2e/\delta)$ à travers les 2 mm de paroi.
