# X-ENS MP — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/63e965b87e88fca2968d9d586e96aaf8e50ae195#diff-4f949513218434d8f6eede8edac656c69421628f659d3f541acbb4907c99cae5) |

## Présentation du sujet

**Thermodynamique de l’atmosphère** comporte 43 questions en trois parties indépendantes, à traiter en quatre heures sans calculatrice. La première partie relie le profil vertical de température au rayonnement, à la convection et aux changements d’état de l’eau. La deuxième évalue la puissance des vents à l’aide d’un moteur ditherme. La dernière étudie la formation d’une goutte dans l’air puis dans la cavité d’une particule.

Les résultats numériques sont donnés avec deux chiffres significatifs en Q1 à Q3, puis un seul. Les lectures graphiques se rapportent aux figures du sujet.

## 1 — Structure verticale de l’atmosphère

### Q1

#### Solution

À l’équilibre, le flux émis par le sol compense le flux solaire absorbé. La loi de Stefan donne $sT_0^4=I$, d’où

$$T_0=\left(\frac{I}{s}\right)^{1/4}$$

La puissance de dix donne un facteur $10^2$ après la racine quatrième. L’annexe donne le facteur restant, $(220/5{,}67)^{1/4}\simeq2{,}5$.

$$\boxed{T_0\simeq 2{,}5\times10^2\ \mathrm{K}}$$

Cette température est inférieure au point de fusion de la glace et très en dessous des quelque $290\ \mathrm{K}$ observés en moyenne au sol. **Ce modèle sous-estime la température moyenne au sol.**

### Q2

#### Solution

La couche atmosphérique émet par ses deux faces. Les bilans de la couche puis du sol s’écrivent

$$2sT_a^4=sT_0^4$$

$$sT_0^4=I+sT_a^4$$

Par élimination, le flux sortant au sommet vaut $sT_a^4=I$. On obtient

$$T_a=\left(\frac{I}{s}\right)^{1/4}$$

$$T_0=2^{1/4}T_a$$

On retrouve pour $T_a$ la valeur numérique de la Q1. En utilisant $2^{1/4}\simeq1{,}2$ donné en annexe, on obtient

$$\boxed{T_a\simeq 2{,}5\times10^2\ \mathrm{K}}$$

$$\boxed{T_0\simeq 3{,}0\times10^2\ \mathrm{K}}$$

Le rayonnement infrarouge descendant réchauffe le sol sans modifier le flux total perdu vers l’espace. C’est **l’effet de serre**. Le modèle à une couche entièrement absorbante surestime légèrement la température moyenne au sol.

### Q3

#### Solution

L’air sec contient environ **78 % de diazote et 21 % de dioxygène** en quantité de matière. En négligeant les autres gaz et en normalisant ces proportions, on trouve

$$M\simeq\frac{0{,}78\times 2M_{\mathrm N}+0{,}21\times 2M_{\mathrm O}}{0{,}78+0{,}21}$$

$$\boxed{M\simeq 29\ \mathrm{g\,mol^{-1}}}$$

### Q4

#### Solution

L’axe vertical est ascendant. L’équilibre entre les forces de pression et le poids d’une tranche horizontale impose

$$\frac{\mathrm dP}{\mathrm dz}=-\rho g$$

La loi des gaz parfaits donne $\rho=MP/(RT)$. Avec la relation de Mayer, $1/\gamma-1=-R/C_p$. L’équation (1) à entropie constante devient

$$C_p\,\mathrm dT=RT\frac{\mathrm dP}{P}$$

En substituant le gradient hydrostatique, il vient $C_p\,\mathrm dT=-Mg\,\mathrm dz$. L’intégration à partir du sol donne

$$\boxed{T(z)=T_0-\frac{Mg}{C_p}z}$$

### Q5

#### Solution

Pour un gaz parfait diatomique aux températures considérées, $C_v=5R/2$ et $C_p=7R/2$. Le gradient sec vaut donc

$$\Gamma_{\mathrm s}=-\frac{2Mg}{7R}$$

Avec $M=29\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et $g\simeq 10\ \mathrm{m\,s^{-2}}$, on obtient

$$\boxed{\Gamma_{\mathrm s}\simeq-1\times10^1\ \mathrm{K\,km^{-1}}}$$

### Q6

#### Solution

La parcelle fermée suit une transformation adiabatique réversible. L’intégration de l’équation (1) à entropie constante donne

$$C_p\ln\frac{T_f}{T_i}=R\ln\frac{P_f}{P_i}$$

$$\boxed{T_f=T_i\left(\frac{P_f}{P_i}\right)^{R/C_p}}$$

### Q7

#### Solution

Notons $T_e=T(z_i+\mathrm dz)$ la température extérieure à l’arrivée. La parcelle et l’air environnant sont à la même pression, donc $\rho_f/\rho_e=T_e/T_f$. La résultante du poids et de la poussée d’Archimède sur la parcelle de volume $V$ a pour projection sur l’axe ascendant $(\rho_e-\rho_f)Vg$.

Pour un déplacement initial **vers le haut**, deux cas se présentent.

- Si $T_f<T_e$, la parcelle plus dense redescend vers son niveau initial. L’atmosphère est **stable**.
- Si $T_f>T_e$, la parcelle plus légère poursuit son ascension. L’atmosphère est **instable**.

Pour un déplacement initial vers le bas, si $T_f>T_e$, la parcelle remonte vers son niveau initial et l’atmosphère est stable. Si $T_f<T_e$, la parcelle poursuit sa descente et l’atmosphère est instable. La stabilité correspond toujours à une force de rappel.

### Q8

#### Solution

Au premier ordre, la Q6 donne

$$T_f-T_i=\frac{RT_i}{C_pP_i}\frac{\mathrm dP}{\mathrm dz}(z_i)\,\mathrm dz+o(\mathrm dz)$$

À l’altitude initiale, l’équilibre hydrostatique permet de remplacer le coefficient de $\mathrm dz$ par $\Gamma_{\mathrm s}$. Par différence avec le profil extérieur, il vient

$$T_f-T_e=(\Gamma_{\mathrm s}-\Gamma)\,\mathrm dz+o(\mathrm dz)$$

On retrouve à la neutralité le **gradient du profil isentropique des Q4 et Q5**.

$$\boxed{\Gamma=-\frac{Mg}{C_p}}$$

L’atmosphère est stable pour $\Gamma>\Gamma_{\mathrm s}$ et instable pour $\Gamma<\Gamma_{\mathrm s}$.

### Q9

#### Solution

La figure 1 porte la température en abscisse et l’altitude en ordonnée. On estime $\Gamma$ par $\Delta T/\Delta z$.

**Près du sol**, on lit environ 296 K à 0 km et 254 K à 2 km. On en déduit

$$\Gamma_{\text{bas}}\simeq\frac{254-296}{2}\ \mathrm{K\,km^{-1}}$$

$$\boxed{\Gamma_{\text{bas}}\simeq -2\times10^1\ \mathrm{K\,km^{-1}}}$$

**En altitude**, on lit environ 215 K à 10 km et 214 K à 15 km. La baisse d’environ 1 K sur 5 km donne un gradient presque nul,

$$\boxed{\Gamma_{\text{haut}}\simeq -0{,}2\ \mathrm{K\,km^{-1}}}$$

Entre 3 et 4 km, la température passe d’environ 241 à 231 K. C’est dans cet intervalle que la pente de la tangente correspond au gradient sec. Le profil est **instable dans les trois à quatre premiers kilomètres et stable au-dessus**. La variation de température en haute altitude est à la limite de la précision du tracé.

### Q10

#### Solution

Sur la figure 2, la température décroît presque linéairement d’environ 288 K au sol à 216 K vers 11 km. La pente $\Delta T/\Delta z$ vaut environ $-7\ \mathrm{K\,km^{-1}}$. C’est la **troposphère**. Sur les cinq premiers kilomètres, la baisse est d’environ 30 K sur la figure 2 et 70 K sur la figure 1. À altitude comparable, le gradient moyen du profil standard est donc environ deux fois moins raide. La convection transporte de l’énergie vers le haut et atténue la forte décroissance prévue près du sol par le seul rayonnement. La pente est même moins raide que celle de l’adiabatique sèche.

La **tropopause** marque la rupture de pente vers 11 km. De là à 20 km, la **basse stratosphère** représentée est pratiquement isotherme, donc stable, comme le haut du profil radiatif. La redistribution convective a modifié le profil sur toute une couche, dont l’épaisseur diffère de celle de la zone initialement instable.

### Q11

#### Solution

En montant, la parcelle se détend et se refroidit. Si la pression de vapeur saturante décroît plus vite que la pression partielle de vapeur en l’absence de condensation, une partie de la vapeur se liquéfie. L’énergie libérée réduit le refroidissement de la parcelle, même sans apport thermique extérieur.

Dans une atmosphère neutre au sens du critère sec, la parcelle devient alors plus chaude que son environnement. Si l’effet de la charge en gouttelettes reste négligeable, la poussée d’Archimède l’emporte sur le poids. **L’ascension se poursuit et un nuage se forme.**

### Q12

#### Solution

La quantité $n_a$ d’air sec est constante. En différentiant la fraction molaire, on trouve

$$\mathrm dx_v=\frac{n_a}{(n_a+n_v)^2}\,\mathrm dn_v$$

Pour $n_v\ll n_a$, on peut donc écrire

$$\boxed{\mathrm dx_v\simeq\frac{\mathrm dn_v}{n_a}}$$

### Q13

#### Solution

Notons $L=\Delta_{\mathrm{vap}}H$ l’enthalpie molaire de vaporisation. La condensation de $-\mathrm dn_v$ moles libère l’enthalpie $\mathrm dH_{\mathrm{cond}}=-L\,\mathrm dn_v$. D’après (1) et la Q12, le bilan pour la phase gazeuse, divisé par $n_a$, s’écrit

$$C_p\,\mathrm dT-RT\frac{\mathrm dP}{P}=-L\,\mathrm dx_v$$

On utilise la relation hydrostatique locale avec la densité de la parcelle, en négligeant l’écart de densité avec l’air extérieur dans le calcul du gradient de pression. Ainsi $RT\,\mathrm dP/P=-Mg\,\mathrm dz$, d’où

$$\boxed{-\Delta_{\mathrm{vap}}H\frac{\mathrm dx_v}{\mathrm dz}=C_p\frac{\mathrm dT}{\mathrm dz}+Mg}$$

Comme $\mathrm dx_v/\mathrm dz<0$ lors de la condensation, le gradient est moins négatif que le gradient sec.

### Q14

#### Solution

Entre 0 et $h$, la fraction molaire passe de $x_v^{(i)}$ à zéro. L’intégration de (2) donne

$$C_p[T(h)-T(0)]+Mgh=Lx_v^{(i)}$$

$$\boxed{\Gamma_h=-\frac{Mg}{C_p}+\frac{\Delta_{\mathrm{vap}}H\,x_v^{(i)}}{C_ph}}$$

### Q15

#### Solution

Avec $C_p=7R/2$, la formule précédente devient

$$\Gamma_h=\frac{2}{7R}\left(\frac{Lx_v^{(i)}}{h}-Mg\right)$$

Pour $x_v^{(i)}=0{,}04$ et $h=10^4\ \mathrm m$, l’application numérique en unités SI donne, avant conversion au kilomètre,

$$\Gamma_h\simeq\frac{2}{7\times8{,}314}\left(\frac{4{,}1\times10^4\times0{,}04}{10^4}-0{,}029\times10\right)\ \mathrm{K\,m^{-1}}$$

$$\boxed{\Gamma_h\simeq-4\ \mathrm{K\,km^{-1}}}$$

Le profil standard de la figure 2 est **intermédiaire entre le profil sec et ce profil équatorial humide**. L’énergie de condensation compense une partie du refroidissement par détente, ce qui explique une décroissance moins rapide sous les latitudes humides.

### Q16

#### Solution

En moyenne annuelle, les rayons solaires arrivent plus près de la verticale à l’équateur. Un même faisceau éclaire une surface plus petite, ce qui accroît le flux reçu par unité d’aire et favorise $T_1>T_0$.

La figure 3 montre **deux cellules de Hadley**. Près de la surface, l’air converge des latitudes subtropicales vers l’équateur, où l’océan le réchauffe et l’humidifie. Il s’élève, se détend et se refroidit. La condensation produit des nuages, et la chaleur libérée entretient l’ascendance. Les gouttelettes grossissent et donnent de fortes pluies équatoriales.

En altitude, l’air s’écoule vers les deux tropiques. Appauvri en vapeur d’eau, il redescend vers $30^\circ$ de latitude dans chaque hémisphère, se réchauffe par compression et voit son humidité relative diminuer. Les régions de subsidence sont donc plutôt sèches. Le retour vers l’équateur au sol ferme les cellules.

### Q17

#### Solution

Pour une mole de corps pur en une seule phase, on différentie $G=U+PV-TS$ à quantité fixée. Les termes en $\mathrm dS$ et $\mathrm dV$ se compensent grâce à (6), ce qui donne

$$\boxed{\mathrm dG_{l,m}=-S_{l,m}\,\mathrm dT+V_{l,m}\,\mathrm dP}$$

$$\boxed{\mathrm dG_{v,m}=-S_{v,m}\,\mathrm dT+V_{v,m}\,\mathrm dP}$$

En négligeant l’interface, l’extensivité donne pour les deux phases réunies

$$\boxed{G=(n-n_v)G_{l,m}+n_vG_{v,m}}$$

### Q18

#### Solution

À température, pression et quantité totale d’eau fixées, la variation de $G$ au cours d’un transfert de matière est

$$\mathrm dG=(G_{v,m}-G_{l,m})\,\mathrm dn_v$$

À la coexistence, les deux sens de transfert sont possibles. Le minimum de $G$ exige donc

$$\boxed{G_{v,m}(T,P)=G_{l,m}(T,P)}$$

### Q19

#### Solution

Posons $P=P_{\mathrm{sat}}(T)$ et $\mathrm dP=P_{\mathrm{sat}}'(T)\,\mathrm dT$. Les deux conditions de coexistence s’écrivent à l’ordre un en $\mathrm dT$

$$G_{v,m}(T,P)=G_{l,m}(T,P)$$

$$G_{v,m}(T+\mathrm dT,P+\mathrm dP)=G_{l,m}(T+\mathrm dT,P+\mathrm dP)$$

En soustrayant et en utilisant la Q17, on obtient

$$(V_{v,m}-V_{l,m})\,\mathrm dP=(S_{v,m}-S_{l,m})\,\mathrm dT$$

Or $G_m=H_m-TS_m$. À l’équilibre, l’égalité des enthalpies libres molaires entraîne $T(S_{v,m}-S_{l,m})=\Delta_{\mathrm{vap}}H$. On trouve la relation de Clapeyron

$$\boxed{\frac{\mathrm dP_{\mathrm{sat}}}{\mathrm dT}=\frac{\Delta_{\mathrm{vap}}H}{T(V_{v,m}-V_{l,m})}}$$

L’enthalpie de vaporisation et l’augmentation de volume sont positives. **La pression de vapeur saturante augmente avec la température.**

### Q20

#### Solution

En négligeant $V_{l,m}$ devant $V_{v,m}$ et en posant $V_{v,m}=RT/P_{\mathrm{sat}}$, il vient

$$\mathrm d\ln P_{\mathrm{sat}}=\frac{L}{R}\frac{\mathrm dT}{T^2}$$

Avec $L$ constant, l’intégration entre $T_0$ et $T$ donne

$$\boxed{\ln\frac{P_{\mathrm{sat}}(T)}{P_{\mathrm{sat}}(T_0)}=C\left(\frac1{T_0}-\frac1T\right)}$$

$$\boxed{C=\frac{\Delta_{\mathrm{vap}}H}{R}}$$

### Q21

#### Solution

Notons $q(T)$ le rapport des pressions de vapeur saturante des eaux contenant respectivement de l’oxygène 18 et de l’oxygène 16. En soustrayant les relations de la Q20 pour leurs enthalpies de vaporisation $L_{18}$ et $L_{16}$, on trouve

$$\ln\frac{q(T)}{q(T_0)}=\frac{L_{18}-L_{16}}{R}\left(\frac1{T_0}-\frac1T\right)$$

Le partage des isotopes entre vapeur et condensat dépend donc de la température. On sait expérimentalement que l’eau contenant de l’oxygène 18 est moins volatile et se condense préférentiellement.

Lors du refroidissement d’une masse d’air en route vers les pôles, les précipitations successives appauvrissent la vapeur restante en oxygène 18. À origine et trajet comparables, les neiges polaires sont d’autant plus pauvres en oxygène 18 que le refroidissement a été prononcé.

**La mesure du rapport isotopique dans les couches datées d’une carotte de glace, après étalonnage local, permet de reconstituer les variations passées de température.** Les deux isotopes étant stables, le rapport ne varie pas par décroissance radioactive.

## 2 — La troposphère vue comme une machine thermique

### Q22

#### Solution

Soient $Q_c>0$ et $Q_f<0$ les transferts thermiques algébriques reçus des thermostats chaud et froid. Le travail reçu par le fluide est $W<0$. Sur un cycle, le premier principe donne $W+Q_c+Q_f=0$. Le rendement rapporte le travail fourni à la chaleur prélevée à la source chaude. Sa définition puis le bilan d’énergie donnent

$$\xi=\frac{-W}{Q_c}$$

$$\xi=1+\frac{Q_f}{Q_c}$$

L’entropie du fluide retrouve sa valeur initiale. Le second principe impose

$$\frac{Q_c}{T_c}+\frac{Q_f}{T_f}\leq 0$$

En multipliant par $T_f/Q_c$, on obtient $\xi\leq\xi_c$. Un cycle réversible atteint la borne de Carnot

$$\boxed{\xi_c=1-\frac{T_f}{T_c}}$$

### Q23

#### Solution

Le moteur reçoit de la chaleur pendant l’isotherme chaude, en rejette pendant l’isotherme froide et fournit du travail. Ainsi **$Q_1>0$, $Q_2<0$ et $W<0$**.

La chaleur traverse spontanément chaque résistance du côté chaud vers le côté froid. Pour le fluide, la borne de Carnot $1-T_2/T_1$ doit en outre être strictement positive. On obtient

$$\boxed{T_c>T_1}$$

$$\boxed{T_1>T_2}$$

$$\boxed{T_2>T_f}$$

### Q24

#### Solution

La puissance thermique reçue par le fluide est la différence de température entre le thermostat et le fluide divisée par la résistance thermique $R$. Elle reste constante sur chaque isotherme de durée $\tau$, donc

$$\boxed{Q_1=\frac{\tau}{R}(T_c-T_1)}$$

$$\boxed{Q_2=\frac{\tau}{R}(T_f-T_2)}$$

### Q25

#### Solution

La durée des adiabatiques étant négligeable, la puissance motrice moyenne est $\mathcal P=-W/(2\tau)$. Le premier principe donne $-W=Q_1+Q_2$, d’où

$$\boxed{\mathcal P=\frac{T_c-T_1+T_f-T_2}{2R}}$$

### Q26

#### Solution

La frontière du fluide $\mathcal F$ est aux températures $T_1$ et $T_2$ pendant les échanges. Sur un cycle, le second principe appliqué au fluide seul donne

$$0=\frac{Q_1}{T_1}+\frac{Q_2}{T_2}+S_{\text{créée},\mathcal F}$$

L’entropie créée étant positive ou nulle, la Q24 conduit à

$$\boxed{\frac{T_c}{T_1}+\frac{T_f}{T_2}\leq 2}$$

L’égalité retenue dans la suite traduit la réversibilité interne du fluide. Les résistances sont extérieures à ce système.

### Q27

#### Solution

En posant $X=T_1/T_c$ et $\eta=T_f/T_c$, l’égalité de la Q26 donne $T_f/T_2=2-1/X$. On en tire

$$T_2=\frac{T_fX}{2X-1}$$

La Q25 devient

$$\mathcal P=\frac{T_c}{2R}\left(1-X+\eta-\frac{\eta X}{2X-1}\right)$$

Les deux termes en $\eta$ se regroupent en $-\eta(1-X)/(2X-1)$. Dans l’expression $\mathcal P=T_c f(X,\eta)/(2R)$, on a donc

$$\boxed{f(X,\eta)=(1-X)\left(1-\frac{\eta}{2X-1}\right)}$$

### Q28

#### Solution

Comme $T_f/T_2$ est strictement positif, $2-1/X>0$, donc **$X>1/2$**. Plus précisément, la condition $T_1>T_2$ donne $2X-1>\eta$. La condition $T_1<T_c$ fixe l’autre borne. Le domaine moteur est ainsi

$$\boxed{X\in\left]\frac{1+\eta}{2},1\right[}$$

### Q29

#### Solution

À $\eta$ fixé, la dérivation de la fonction de la Q27 donne

$$\frac{\partial f}{\partial X}=-1+\frac{\eta}{(2X-1)^2}$$

Sur le domaine moteur, cette dérivée est strictement décroissante. Elle s’annule pour $2X-1=\sqrt{\eta}$. Puisque $\eta$ est strictement compris entre 0 et 1, sa racine carrée est comprise entre $\eta$ et 1. Le maximum est donc atteint à l’intérieur du domaine, pour

$$\boxed{X_+=\frac{1+\sqrt{\eta}}{2}}$$

En ce point $f(X_+,\eta)=(1-\sqrt{\eta})^2/2$, d’où

$$\boxed{\mathcal P_{\max}=\frac{T_c}{4R}(1-\sqrt{\eta})^2}$$

### Q30

#### Solution

La réversibilité interne donne $Q_2/Q_1=-T_2/T_1$. En reportant le rapport des températures de la Q27 dans le rendement $1+Q_2/Q_1$, on trouve

$$\boxed{\xi(X)=1-\frac{\eta}{2X-1}}$$

Au maximum de puissance, on remplace $2X_+-1$ par $\sqrt{\eta}$ et on obtient

$$\boxed{\xi(X_+)=1-\sqrt{\eta}}$$

Comme $\sqrt{\eta}>\eta$, **le rendement à puissance maximale est inférieur au rendement de Carnot** $1-\eta$.

### Q31

#### Solution

**Les transferts de chaleur dans les deux résistances sont irréversibles** car ils s’effectuent sous des écarts de température finis. On englobe le fluide, les résistances et les deux thermostats dans un système qui n’échange que du travail avec l’extérieur. Sur un cycle, le fluide et les résistances retrouvent leur état initial.

L’entropie créée est donc la somme des variations d’entropie des deux thermostats. Son taux moyen vaut

$$\dot S=\frac{1}{2\tau}\left(-\frac{Q_1}{T_c}-\frac{Q_2}{T_f}\right)$$

Posons $u=\sqrt{\eta}$. À puissance maximale, les Q24 et Q30 donnent

$$Q_1=\frac{\tau T_c}{2R}(1-u)$$

$$Q_2=-uQ_1$$

Comme $T_f=u^2T_c$, on a

$$\dot S=\frac{Q_1}{2\tau T_c}\left(\frac1u-1\right)$$

La substitution conduit à

$$\boxed{\dot S=\frac{(1-\sqrt{\eta})^2}{4R\sqrt{\eta}}}$$

Ce taux est positif et s’exprime en $\mathrm{W\,K^{-1}}$.

### Q32

#### Solution

Le paragraphe d’application inverse les indices des thermostats. Conformément à la Q23, **le sol est la source chaude** à $T_c=290\ \mathrm K$ et le sommet de la troposphère la source froide à $T_f=220\ \mathrm K$.

Le flux $I$ est déjà moyenné sur le temps et sur toute la surface terrestre. La puissance reçue est donc $4\pi R_\oplus^2 I$, où $R_\oplus$ est le rayon terrestre. À puissance maximale, le rendement est celui de la Q30. La puissance mécanique des vents vaut

$$\mathcal P_{\mathrm{vents}}=4\pi R_\oplus^2 I\left(1-\sqrt{\frac{T_f}{T_c}}\right)$$

Avec $R_\oplus=6{,}4\times10^6\ \mathrm m$ et $I=220\ \mathrm{W\,m^{-2}}$, on trouve à un chiffre significatif

$$\boxed{\mathcal P_{\mathrm{vents}}\simeq 1\times10^{16}\ \mathrm W}$$

### Q33

#### Solution

La troposphère est une couche mince de masse $\mathcal M\simeq4\pi R_\oplus^2h\rho$. En régime statistiquement stationnaire, la dissipation compense la puissance mécanique injectée. La loi de dissipation donne alors

$$0{,}05\,\frac{\mathcal M U^3}{h}\simeq\mathcal P_{\mathrm{vents}}$$

Après substitution de l’expression littérale de la Q32, l’aire terrestre et l’épaisseur se simplifient. Il reste

$$U\simeq\left[\frac{I}{0{,}05\,\rho}\left(1-\sqrt{\frac{T_f}{T_c}}\right)\right]^{1/3}$$

$$\boxed{U\simeq 8\ \mathrm{m\,s^{-1}}}$$

C’est l’ordre de grandeur d’un vent modéré. Le modèle fournit une vitesse caractéristique globale et laisse de côté les écarts entre régions et altitudes.

## 3 — Nucléation et formation des nuages

### Q34

#### Solution

À la pression de vapeur saturante, l’eau liquide et sa vapeur sont en équilibre pour une interface plane. La condition de la Q18 devient pour les potentiels chimiques de l’eau

$$\boxed{\mu_l(T)=\mu_v\bigl(T,P_{\mathrm{sat}}(T)\bigr)}$$

### Q35

#### Solution

À température et pression fixes, la quantité d’air ne varie pas. La différentielle issue de (6), complétée par le terme de surface à $\sigma$ constant, vaut

$$\mathrm dG=\mu_l\,\mathrm dn_l+\mu_v\,\mathrm dn_v+\sigma\,\mathrm dA$$

La conservation de l’eau impose $\mathrm dn_v=-\mathrm dn_l$, donc

$$\boxed{\mathrm dG=(\mu_l-\mu_v)\,\mathrm dn_l+\sigma\,\mathrm dA}$$

### Q36

#### Solution

On note $M_e=M_{\mathrm{H_2O}}$ la masse molaire de l’eau. La sphère a pour aire $A=4\pi r^2$ et contient $n_l=4\pi\rho_0r^3/(3M_e)$ moles. Au premier ordre en $\mathrm dr$, les variations valent

$$\mathrm dn_l=\frac{4\pi\rho_0r^2}{M_e}\,\mathrm dr$$

$$\mathrm dA=8\pi r\,\mathrm dr$$

La Q35 donne alors

$$\boxed{\mathrm dG=4\pi r\left[2\sigma+\frac{\rho_0r}{M_e}(\mu_l-\mu_v)\right]\mathrm dr}$$

### Q37

#### Solution

Posons $a=\rho_0(\mu_v-\mu_l)/M_e$. On suppose les potentiels chimiques fixes pendant la formation du germe, ce qui revient à négliger la diminution de la pression partielle de vapeur. La Q36 s’intègre en

$$\boxed{G(r)-G(0)=4\pi\sigma r^2-\frac{4\pi}{3}ar^3}$$

Les deux courbes partent de l’origine pour $G-G(0)$, avec une tangente horizontale et une courbure positive. Le signe de $G'(r)=4\pi r(2\sigma-ar)$ fixe leur allure.

- Si $\mu_l>\mu_v$, la courbe est **strictement croissante et convexe**. Elle tend vers $+\infty$.
- Si $\mu_l<\mu_v$, la courbe **monte jusqu’au maximum** en $2\sigma/a$, puis redescend. Elle recoupe l’axe en $3\sigma/a$ et tend vers $-\infty$ à potentiels fixés.

```text
      μl > μv                          μl < μv
 G − G(0)                        G − G(0)
    ↑               ╱               ↑          maximum
    │              ╱                │         ╭──●──╮
    │             ╱                 │       ╭─╯  ⋮  ╰╮
    │           ╱                   │     ╭─╯    ⋮   ╰╮
    │        ╭─╯                    │   ╭─╯      ⋮    ╲
    │  ╭─────╯                      │ ╭─╯        ⋮     ╲
    O━━╯──────────────→ r           O━╯──────────┴──────╲──→ r
                                               2σ/a      ╲
                                                          ╲
```

### Q38

#### Solution

À température et pression imposées, la goutte évolue de façon à diminuer $G$. Dans le modèle à potentiels fixés de la Q37, pour $\mu_l>\mu_v$, **toute goutte s’évapore**. Il en va de même à égalité des potentiels, à cause du coût de surface.

Pour $\mu_l<\mu_v$, la dérivée s’annule à un rayon positif

$$\boxed{r_c=\frac{2\sigma M_e}{\rho_0(\mu_v-\mu_l)}}$$

**Une goutte de rayon inférieur à $r_c$ s’évapore. Une goutte de rayon supérieur croît.** Le maximum en $r_c$ correspond à un équilibre instable.

Pour former une goutte à partir du seul gaz, il faut franchir la barrière $E_a=G(r_c)-G(0)$. Comme $ar_c=2\sigma$,

$$E_a=\frac{4\pi}{3}\sigma r_c^2$$

$$\boxed{E_a=\frac{16\pi\sigma^3 M_e^2}{3\rho_0^2(\mu_v-\mu_l)^2}}$$

### Q39

#### Solution

On soustrait les expressions (7) du potentiel chimique de la vapeur à $P_v$ et à $P_{\mathrm{sat}}(T)$. La Q34 donne alors

$$\mu_v(T,P_v)-\mu_l(T)=RT\ln\frac{P_v}{P_{\mathrm{sat}}(T)}$$

Avec $\chi=P_v/P_{\mathrm{sat}}(T)$, cette différence vaut $RT\ln\chi$. Elle est positive pour $\chi>1$. Le rayon critique vaut donc

$$\boxed{r_c=\frac{2\sigma M_{\mathrm{H_2O}}}{\rho_0RT\ln\chi}}$$

### Q40

#### Solution

La barrière $E_a$ est une énergie par germe. Le facteur de Boltzmann associé est $\exp[-E_a/(k_{\mathrm B}T)]$, où $k_{\mathrm B}$ désigne la constante de Boltzmann. À température fixée, avec un préfacteur $J_0$ supposé constant, le taux d’apparition des gouttes s’écrit

$$\boxed{J(\chi)=J_0\exp\left[-\frac{16\pi\sigma^3M_e^2}{3k_{\mathrm B}T\,\rho_0^2(RT)^2(\ln\chi)^2}\right]}$$

Quand $\chi$ tend vers 1 par valeurs supérieures, $\ln\chi\sim\chi-1$. Le taux tend alors vers zéro plus vite que toute puissance de $\chi-1$. **Une augmentation de la sursaturation peut accélérer très fortement la nucléation** en abaissant la barrière.

### Q41

#### Solution

Le demi-angle $\theta$ est mesuré par rapport à l’axe. La hauteur du domaine liquide est $\ell=r/\tan\theta$. Son volume et la seule aire d’interface retenue sont

$$V_l=\frac{\pi r^3}{3\tan\theta}$$

$$A=\pi r^2$$

En substituant $\mathrm dn_l=(\rho_0/M_e)\,\mathrm dV_l$ dans la Q35, on obtient

$$\boxed{\mathrm dG=\pi r\left[2\sigma+\frac{\rho_0r}{M_e\tan\theta}(\mu_l-\mu_v)\right]\mathrm dr}$$

### Q42

#### Solution

Pour $\mu_v>\mu_l$, la dérivée $G'(r)$ s’annule et passe du positif au négatif au rayon

$$\boxed{r_{c,\text{cône}}=\frac{2\sigma M_e\tan\theta}{\rho_0(\mu_v-\mu_l)}}$$

Le domaine liquide régresse en dessous de ce seuil et croît au-dessus, tant que la géométrie conique reste valable. À potentiels fixés, l’intégration donne

$$G(r)-G(0)=\pi\sigma r^2-\frac{\pi ar^3}{3\tan\theta}$$

L’énergie d’activation vaut $\pi\sigma r_{c,\text{cône}}^2/3$, soit

$$\boxed{E_{a,\text{cône}}=\frac{4\pi\sigma^3M_e^2\tan^2\theta}{3\rho_0^2(\mu_v-\mu_l)^2}}$$

Si $\mu_v\leq\mu_l$, la fonction est croissante et aucun rayon critique positif n’existe.

### Q43

#### Solution

À sursaturation et température identiques, le rapport des barrières des Q42 et Q38 vaut

$$\boxed{\frac{E_{a,\text{cône}}}{E_{a,\text{sphère}}}=\frac{\tan^2\theta}{4}}$$

Les cavités telles que $\tan\theta<2$ abaissent la barrière si elles sont assez grandes pour accueillir le germe critique. Dans une cavité étroite, un petit disque d’interface suffit pour un volume liquide important. À préfacteur identique, la loi de la Q40 prédit un taux de formation des germes plus élevé. L’augmentation peut être forte du fait de la dépendance exponentielle à la barrière. **Les particules offrant de tels sites favorisent la formation des nuages par nucléation hétérogène.**

## Bilan

Le rayonnement fixe la température d’émission vers l’espace. La convection limite la décroissance de température près du sol, et la condensation réduit encore le refroidissement d’une parcelle ascendante. La différence de température entre le sol et le sommet de la troposphère permet de convertir une fraction de la chaleur reçue en travail mécanique. Enfin, même en air sursaturé, le coût de création d’une interface freine l’apparition des gouttes. Une cavité étroite peut réduire ce coût.
