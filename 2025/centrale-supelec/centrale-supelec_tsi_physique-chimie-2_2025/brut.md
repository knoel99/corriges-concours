# Centrale-Supélec TSI — Physique-chimie 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/10c1f88648243804b26168137c4b15037f588a04#diff-226c6a5268df21b34dd3f6392b3be6a287d948756af888d2e84531ebada48d70) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/24afcb34277a75efe2a5139741cd2cf3cb5554a0#diff-226c6a5268df21b34dd3f6392b3be6a287d948756af888d2e84531ebada48d70) |

## Présentation du sujet

L’épreuve dure 4 h, calculatrice autorisée. Ses 48 questions étudient quatre fonctions d’un flotteur Argo : régler sa flottabilité (Q1 à Q7), mesurer la conductivité de l’eau (Q8 à Q28), disposer d’énergie pendant plusieurs années (Q29 à Q42) et communiquer avec un satellite permettant sa localisation (Q43 à Q48). Les quatre parties sont indépendantes.

## Partie A — Flottabilité des flotteurs Argo

### I – Modèle de l’océan isotherme compressible

### Q1
#### Solution

Sur une tranche d’eau au repos, de section horizontale $S$ et d’épaisseur $\mathrm dz$, les forces de pression latérales n’ont pas de composante verticale. Le bilan vertical, orienté vers le haut, est

$$P(z)S-P(z+\mathrm dz)S-\rho_0 gS\,\mathrm dz=0.$$

En divisant par $S\,\mathrm dz$ et en passant à la limite, on obtient

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\rho_0g}.$$

### Q2
#### Solution

La condition à la surface est $P(0)=P_{\rm atm}$. L’intégration donne $P(z)=P_{\rm atm}-\rho_0gz$. À la profondeur $H$, on prend $z=-H$ :

$$P_{4000}=P_{\rm atm}+\rho_0gH.$$

La pression **absolue** vaut $\boxed{P_{4000}\simeq 4{,}03\times10^7\ \mathrm{Pa}}$, soit environ 403 bar.

### Q3
#### Solution

Le bilan local de Q1 reste valable avec la masse volumique locale :

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\rho_0g\big[1+\chi_e(P-P_{\rm atm})\big]}.$$

La quantité $q=1+\chi_e(P-P_{\rm atm})$ vérifie $q'=-\chi_e\rho_0gq$ avec $q(0)=1$. Ainsi,

$$P(z)=P_{\rm atm}+\frac{\exp(-\chi_e\rho_0gz)-1}{\chi_e}.$$

À $z=-H$, l’exposant vaut $0{,}01810$. On trouve $\boxed{P'_{4000}\simeq 4{,}07\times10^7\ \mathrm{Pa}}$. L’eau plus dense en profondeur donne une pression plus forte, mais la correction n’est que de **0,9 %**.

### Q4
#### Solution

La loi de masse volumique donne directement $\rho_e(z)=\rho_0\exp(-\chi_e\rho_0gz)$. Par conséquent,

$$\boxed{\rho_{e,4000}=\rho_0\exp(\chi_e\rho_0gH)\simeq 1\,044\ \mathrm{kg\,m^{-3}}}.$$

### II – Contrôle de la dérive en profondeur

### Q5
#### Solution

Le flotteur est petit à l’échelle des variations de $\rho_e$. Vessie vide, la poussée d’Archimède vaut donc $\rho_{e,4000}gV_0$. Son égalité avec le poids $m_fg$ impose

$$\boxed{V_0=\frac{m_f}{\rho_{e,4000}}\simeq 24{,}9\ \mathrm L}.$$

### Q6
#### Solution

La vessie reste immergée. Lorsque $0{,}020V_0$ émerge, le volume d’eau déplacé est $0{,}980V_0+V_{p,\max}$. En négligeant la poussée de l’air, l’équilibre en surface donne

$$\rho_0(0{,}980V_0+V_{p,\max})=m_f.$$

Avec les valeurs non arrondies des volumes :

$$\boxed{V_{p,\max}=\frac{m_f}{\rho_0}-0{,}980V_0\simeq 0{,}95\ \mathrm L}.$$

### Q7
#### Solution

Supposons que le vérin expulse toute l’huile nécessaire dès le fond et que la pression du réservoir intérieur soit voisine de $P_{\rm atm}$. Le travail hydraulique est le produit de la différence de pression par le volume injecté :

$$W_{\rm hyd}\simeq (P'_{4000}-P_{\rm atm})V_{p,\max}.$$

On obtient $\boxed{W_{\rm hyd}\simeq 3{,}9\times10^4\ \mathrm J}$ pour ce scénario. Le flotteur est ensuite soulevé par la poussée d’Archimède.

Le coût dépend de la commande. Par exemple, en suivant presque l’équilibre pendant la remontée, il suffit d’injecter $m_f/\rho_0-V_0\simeq 0{,}455\ \mathrm L$ avant l’émersion, sous une surpression moyenne d’environ la moitié de celle du fond, puis de terminer le gonflage près de la surface. Le travail est alors de l’ordre de **9 kJ**. L’énergie prélevée sur la batterie est le travail hydraulique divisé par le rendement ; ni ce rendement ni la loi de gonflage ne sont imposés.

## Partie B — Conductimètre embarqué

### Q8
#### Solution

Une cellule de TP applique une tension alternative entre deux électrodes au contact de la solution et mesure l’intensité. Dans le domaine ohmique, la conductance est $G_{\rm cell}=I_{\rm eff}/U_{\rm eff}$. Pour deux plaques de surface $S$ séparées de $d$, en négligeant les effets de bord,

$$\boxed{\sigma=\frac dS G_{\rm cell}}.$$

L’alternatif limite la polarisation et l’électrolyse. En immersion prolongée, dépôts, encrassement et altération des surfaces feraient dériver la mesure sans nettoyage ni réétalonnage. **La mesure inductive évite le contact électrique entre électrodes et eau de mer.**

### I – Étude du circuit d’alimentation

### Q9
#### Solution

L’ALI idéal a un gain différentiel en boucle ouverte infini, une impédance d’entrée infinie, une impédance de sortie nulle et une réponse instantanée. **Les deux courants d’entrée sont nuls ; en régime linéaire, $v_+=v_-$.** La tension de sortie reste alors entre les limites de saturation. En saturation, la sortie vaut $+V_{\rm sat}$ si $v_+>v_-$ et $-V_{\rm sat}$ si $v_+<v_-$.

### Q10
#### Solution

Soit $i$ le courant arrivant en A par la branche $RC$ série depuis la sortie. En A, la résistance et le condensateur reliés à la masse ont chacun $u_0$ à leurs bornes. La loi des nœuds donne $i=u_0/R+C\dot u_0$.

Pour le condensateur série de tension $u_C$, on a $u_1-u_0=Ri+u_C$ et $\dot u_C=i/C$. En dérivant la loi de maille puis en substituant $i$ :

$$\begin{aligned}
\dot u_1-\dot u_0&=R\dot i+\frac{i}{C}\\
&=RC\ddot u_0+2\dot u_0+\frac{u_0}{RC}.
\end{aligned}$$

Il vient

$$\boxed{\dot u_1=\frac{1}{\omega_0}\ddot u_0+3\dot u_0+\omega_0u_0},$$

avec $\boxed{\omega_0=1/(RC)}$.

### Q11
#### Solution

Le pont $R_b,R_a$ n’est pas chargé par l’entrée inverseuse. Son point milieu est à $v_-=u_1R_a/(R_a+R_b)$. Or $v_-=v_+=u_0$. Ainsi,

$$\boxed{u_1=G u_0},$$

avec $\displaystyle G=1+\frac{R_b}{R_a}$.

### Q12
#### Solution

En remplaçant $\dot u_1$ par $G\dot u_0$ en Q10 :

$$\ddot u_0+(3-G)\omega_0\dot u_0+\omega_0^2u_0=0.$$

Pour une sinusoïde non amortie d’amplitude constante, le coefficient de $\dot u_0$ doit s’annuler. Il faut donc $\boxed{G=3}$, soit $\boxed{R_b=2R_a}$. La fréquence est

$$\boxed{f_0=\frac{1}{2\pi RC}}.$$

### II – Préliminaire : inductance propre et inductance mutuelle entre deux circuits

### Q13
#### Solution

À géométrie fixe et en milieu magnétique linéaire, l’inductance propre $L_a$ est le coefficient reliant le flux **total enlacé** par le circuit $a$, dû à son propre courant, à ce courant : $\Phi_{a\leftarrow a}=L_ai_a$.

L’inductance mutuelle relie le flux enlacé par un circuit au courant dans l’autre : $\Phi_{b\leftarrow a}=M i_a$ et, par réciprocité, $\Phi_{a\leftarrow b}=M i_b$. **$L$ et $M$ s’expriment en henrys ; le signe de $M$ dépend des orientations.**

### Q14
#### Solution

Le champ intérieur de $S_a$ vaut $\mu_0N_ai_a/\ell$. Le flux propre total est $N_a$ fois le flux de ce champ à travers le disque d’aire $\pi r_a^2$. En procédant de même pour $S_b$ :

$$\boxed{L_a=\frac{\mu_0 N_a^2\pi r_a^2}{\ell}}.$$

$$\boxed{L_b=\frac{\mu_0 N_b^2\pi r_b^2}{\ell}}.$$

### Q15
#### Solution

Avec $r_a\le r_b$, le champ de $S_a$ ne traverse chaque spire de $S_b$ que sur la section $\pi r_a^2$, car il est nul en dehors de $S_a$.

Les orientations sont concordantes. Le flux mutuel total enlacé par $S_b$ est $N_b\pi r_a^2\mu_0 N_a i_a/\ell$, d’où

$$\boxed{M=\frac{\mu_0N_aN_b\pi r_a^2}{\ell}}.$$

Si l’on échange l’ordre des rayons, c’est toujours la section du plus petit solénoïde qui intervient.

### Q16
#### Solution

La moyenne géométrique des inductances propres est $\sqrt{L_aL_b}=\mu_0 N_aN_b\pi r_ar_b/\ell$. D’après Q15,

$$\boxed{M=k\sqrt{L_aL_b}}.$$

Pour $r_a\le r_b$, on a $\boxed{k=r_a/r_b}$.

Plus généralement, pour les orientations choisies, $k=\min(r_a,r_b)/\max(r_a,r_b)$.

### Q17
#### Solution

À rayons égaux $r_a=r_b=r$, les deux expressions de Q14 donnent

$$\boxed{\frac{L_a}{N_a^2}=\frac{L_b}{N_b^2}}.$$

Leur valeur commune est $\mathcal L=\mu_0\pi r^2/\ell$.

### Q18
#### Solution

En convention récepteur, pour les orientations concordantes et des bobinages purement inductifs,

$$\begin{aligned}
u_a&=L_a\dot i_a+M\dot i_b,\\
u_b&=M\dot i_a+L_b\dot i_b.
\end{aligned}$$

Le couplage est parfait : $M=\mathcal L N_aN_b$. En divisant la première tension par $N_a$ et la seconde par $N_b$, on obtient dans les deux cas $\mathcal L(N_a\dot i_a+N_b\dot i_b)$. Ainsi,

$$\boxed{\frac{u_a(t)}{N_a}=\frac{u_b(t)}{N_b}}.$$

### III – Étude de la partie terminale du circuit de mesure

### Q19
#### Solution

On souligne les amplitudes complexes et l’on compte les courants de bobines entrants aux bornes homologues pour le terme mutuel positif. La dérivation temporelle correspond à la multiplication par $j\omega_0$ :

$$\boxed{\underline u_3=j\omega_0 L_3\underline i_e+j\omega_0 M\underline i_4}.$$

### Q20
#### Solution

Le rapport des tensions donne $\underline u_4=N_4\underline u_3$. Le courant de charge en convention récepteur pour $\underline u_4$ est $-\underline i_4$, donc $\underline u_4=-R_m\underline i_4$. En éliminant $\underline i_4$ de Q19, on obtient $\underline i_e=Y\underline u_3$, avec

$$\boxed{Y=\frac{1}{j\omega_0L_3}+\frac{MN_4}{L_3R_m}}.$$

### Q21
#### Solution

Avec une spire au primaire, $L_4=N_4^2L_3$. Le couplage parfait impose alors $M=\sqrt{L_3L_4}=N_4L_3$. Par suite,

$$\boxed{Y=\frac{1}{jL_3\omega_0}+\frac{N_4^2}{R_m}}.$$

### IV – Étude du circuit de mesure complet

### Q22
#### Solution

La tension $\underline u_2$ alimente $R_e$ en série avec l’entrée de tension $\underline u_3$. La chute de tension dans $R_e$ est $R_e\underline i_e$. Ainsi,

$$\boxed{\underline u_2=(1+R_eY)\underline u_3}.$$

### Q23
#### Solution

Le premier transformateur donne $\underline u_1=N_1\underline u_2$. Dans Q22, on remplace $\underline u_3$ par $-R_m\underline i_4/N_4$ d’après Q20. Il vient

$$\boxed{\underline u_1=-\frac{N_1}{N_4}(1+R_eY)R_m\underline i_4}.$$

### Q24
#### Solution

Avant de prendre la limite, on développe le facteur qui multiplie le courant :

$$R_m(1+R_eY)=R_m\left(1+\frac{R_e}{jL_3\omega_0}\right)+R_eN_4^2.$$

Il tend vers $R_eN_4^2$. Le coefficient de transfert limite étant réel, la relation vaut aussi entre signaux temporels :

$$\boxed{i_{4,\lim}(t)=-\frac{u_1(t)}{N_1N_4R_e}}.$$

À excitation fixée, **l’amplitude du courant de court-circuit est proportionnelle à la conductivité** puisque $1/R_e$ est proportionnel à $\sigma$.

### V – Étude du convertisseur courant-tension

### Q25
#### Solution

L’entrée inverseuse est à la masse virtuelle. Tout courant $i_{\rm ent}$ compté **entrant dans le convertisseur** au nœud inverseur passe dans $R_M$ du nœud vers la sortie. Ainsi,

$$\boxed{v_m=-R_M i_{\rm ent}}.$$

Sur la figure 8, la flèche de $i_{4,\lim}$ va du nœud vers la bobine. Ainsi $i_{\rm ent}=-i_{4,\lim}$ et

$$\boxed{v_m=R_M i_{4,\lim}}.$$

**Le gain de conversion en amplitude est $R_M$.**

### Q26
#### Solution

Les deux bornes d’entrée du convertisseur sont au même potentiel alors qu’un courant peut circuler. Par conséquent,

$$\boxed{R_{\text{entrée}}=0}.$$

En régime linéaire idéal, le secondaire fonctionne donc comme en court-circuit, mais la sortie délivre **une tension mesurable proportionnelle au courant**, sans que le secondaire voie la résistance $R_M$.

### Q27
#### Solution

Le secondaire n’a que deux bornes. Le courant qui entre dans la bobine par le fil supérieur en ressort intégralement par le fil inférieur, dans le sens de la flèche de $i_m$ sur la figure 8. D’après Q24,

$$\boxed{i_m=i_{4,\lim}=-\frac{u_1}{N_1N_4R_e}}.$$

Ce courant est induit dans la bobine de mesure par le courant ionique. Il se referme par le commun de l’alimentation de l’ALI, son étage de sortie et $R_M$. Il ne traverse pas l’entrée $+$ de l’ALI.

### VI – Étalonnage du capteur

### Q28
#### Solution

Chaque sel libère un cation et un anion par formule dissoute. En assimilant les activités aux concentrations rapportées à $c^\circ=1\ \mathrm{mol\,L^{-1}}$, la solubilité est $s=c^\circ\sqrt{K_s}$. À pH neutre, la contribution de l’eau à $\sigma$ vaut environ $5{,}5\times10^{-6}\ \mathrm{S\,m^{-1}}$, négligeable. On applique la loi de Kohlrausch avec les concentrations en $\mathrm{mol\,m^{-3}}$.

$$\begin{array}{lccc}
\text{Sel} & s\ (\mathrm{mol\,L^{-1}}) & \sigma\ (\mathrm{S\,m^{-1}}) & \sigma/V_m\ (\mathrm{S\,m^{-1}\,V^{-1}})\\
\hline
\mathrm{CaSO_4} & 4{,}90\times10^{-3} & 0{,}137 & 1{,}52\\
\mathrm{KMnO_4} & 0{,}480 & 6{,}46 & 1{,}51
\end{array}$$

Les deux estimations concordent : $\boxed{k_{\rm cell}\simeq 1{,}5\ \mathrm{S\,m^{-1}\,V^{-1}}}$. La borne marine de $75\ \mathrm{mS\,cm^{-1}}$ correspond à $7{,}5\ \mathrm{S\,m^{-1}}$, soit **environ 5 V**. Le second étalon monte à $64{,}6\ \mathrm{mS\,cm^{-1}}$ : il couvre une grande partie de la gamme, mais la borne supérieure demande une légère extrapolation et une sortie non saturée.

## Partie C — Alimentation électrique des sondes

### I – Le lithium et ses propriétés

### Q29
#### Solution

Des **isotopes** sont des nucléides de même numéro atomique $Z$ et de nombres de masse $A$ différents : même nombre de protons, nombres de neutrons différents.

### Q30
#### Solution

Pour ${}^{7}_{3}\mathrm{Li}$, le nombre de protons vaut $Z=3$ et le nombre de neutrons vaut $A-Z=7-3$. Le noyau contient **trois protons et quatre neutrons**.

### Q31
#### Solution

Soit $A$ le nombre de masse du second isotope, d’abondance $0{,}075$. En assimilant les masses molaires isotopiques à leurs nombres de masse en $\mathrm{g\,mol^{-1}}$,

$$A\simeq\frac{6{,}93-0{,}925\times7}{0{,}075}\simeq 6{,}07.$$

Le nombre de masse est entier : le second isotope est $\boxed{{}^{6}_{3}\mathrm{Li}}$.

### Q32
#### Solution

La configuration électronique fondamentale du lithium est $1s^2\,2s^1$. Il se trouve en **période 2, groupe 1, bloc $s$**, dans la famille des **métaux alcalins**. Son symbole de Lewis comporte un électron de valence : $\boxed{\mathrm{Li}\boldsymbol{\cdot}}$.

### Q33
#### Solution

Les huit sommets contribuent chacun pour $1/8$ et l’atome central appartient entièrement à la maille. Sa population est donc $\boxed{8/8+1=2\ \text{atomes}}$.

### Q34
#### Solution

De masse $2M_{\rm Li}/N_A$ et de volume $a^3$, la maille donne

$$\boxed{\rho_{\rm Li}=\frac{2M_{\rm Li}}{N_Aa^3}}.$$

Avec $M_{\rm Li}=6{,}93\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et $a=351\times10^{-12}\ \mathrm m$, on obtient $\boxed{\rho_{\rm Li}\simeq 5{,}32\times10^2\ \mathrm{kg\,m^{-3}}}$. Ce métal est nettement moins dense que l’eau.

### II – La pile au lithium-chlorure de thionyle

### Q35
#### Solution

Le lithium métallique réduit l’eau :

$$2\mathrm{Li(s)}+2\mathrm{H_2O(l)}\longrightarrow 2\mathrm{Li^+(aq)}+2\mathrm{OH^-(aq)}+\mathrm{H_2(g)}.$$

**Un solvant aqueux consommerait directement l’électrode de lithium**, même sans fourniture de courant au circuit extérieur.

### Q36
#### Solution

Autour du soufre, trois directions de liaison et un doublet non liant donnent une géométrie moléculaire **pyramidale**. O et Cl sont plus électronégatifs que S ; les moments dipolaires des liaisons ne se compensent pas. **$\mathrm{SOCl_2}$ est polaire.** Les interactions ion-dipôle, notamment avec l’extrémité oxygénée partiellement négative, favorisent la solvatation de $\mathrm{Li^+}$.

### Q37
#### Solution

Le lithium s’oxyde selon $\mathrm{Li(s)}\to\mathrm{Li^+}+e^-$. En multipliant cette demi-équation par quatre et en ajoutant la réduction donnée :

$$\boxed{4\mathrm{Li(s)}+2\mathrm{SOCl_2(l)}\longrightarrow \mathrm{S(s)}+\mathrm{SO_2(g)}+4\mathrm{LiCl(s)}}.$$

L’électrode de lithium est **l’anode**, pôle négatif de la pile en décharge.

### Q38
#### Solution

Le lithium solide et le soufre solide sont ici les corps simples dans l’état standard de référence de leurs éléments. **Leurs deux enthalpies standard de formation sont nulles par convention.**

### Q39
#### Solution

Pour la réaction de Q37, les sommes stœchiométriques « produits moins réactifs » donnent

$$\begin{aligned}
\Delta_r H^\circ&=-296{,}8+4(-408{,}6)-2(-245{,}0)\\
&=-1\,441{,}2\ \mathrm{kJ\,mol^{-1}},\\
\Delta_r S^\circ&=32{,}1+248{,}2+4(59{,}31)-4(29{,}1)-2(221{,}8)\\
&=-42{,}46\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$

À $T=298{,}15\ \mathrm K$, on applique $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ$ :

$$\boxed{\Delta_rG^\circ\simeq-1\,428{,}5\ \mathrm{kJ\,mol^{-1}}}.$$

### Q40
#### Solution

Quatre moles d’électrons sont transférées par mole d’avancement. La relation $\Delta_rG^\circ=-4Fe^\circ$ donne

$$\boxed{e^\circ=-\frac{\Delta_rG^\circ}{4F}\simeq3{,}70\ \mathrm V}.$$

### Q41
#### Solution

Dans l’approximation d’Ellingham, $\Delta_rH^\circ$ et $\Delta_rS^\circ$ sont constants sur la plage étudiée. Pour un réchauffement de 30 K :

$$\boxed{\Delta e^\circ=\frac{\Delta_rS^\circ}{4F}\Delta T\simeq-3{,}3\ \mathrm{mV}}.$$

La f.é.m. standard diminue d’environ **0,09 %** ; la variation est très faible. Son signe s’inverse pour un refroidissement.

### Q42
#### Solution

Sur cinq ans, il faut l’équivalent de $5\times365/10=182{,}5$ cycles, soit $E_{\rm tot}\simeq4{,}91\times10^6\ \mathrm J$. À la tension réversible prise égale à $e^\circ$, la charge à fournir est $E_{\rm tot}/e^\circ$. Une mole de lithium fournissant $F$ coulombs,

$$\boxed{m_{\rm Li,min}=\frac{M_{\rm Li}E_{\rm tot}}{Fe^\circ}\simeq 9{,}5\times10^{-2}\ \mathrm{kg}}.$$

**Environ 95 g de lithium actif** suffisent théoriquement. Ce n’est pas la masse de la batterie : il faut notamment le réactif cathodique, les électrodes et le boîtier. Les pertes et les marges d’autonomie augmentent le besoin réel.

## Partie D — Localisation par le système Argos

### I – Constellation Kinéis

### Q43
#### Solution

Posons $r=R_T+h_s$ et orientons $\vec e_r$ vers l’extérieur. La Terre sphérique exerce la force

$$\boxed{\vec F_{T\to s}=-\frac{GM_Tm_s}{r^2}\vec e_r}.$$

Cette force est centrale et n’a pas de composante tangentielle. Sur le cercle, la vitesse est constante et l’accélération centripète a pour norme $v_s^2/r$. La deuxième loi de Newton donne

$$\boxed{v_s=\sqrt{\frac{GM_T}{R_T+h_s}}\simeq 7{,}53\ \mathrm{km\,s^{-1}}}.$$

### Q44
#### Solution

Même en tenant compte de la rotation terrestre, la vitesse d’entraînement d’un point de la surface est maximale à l’équateur et vaut au plus $2\pi R_T/T_T\simeq0{,}465\ \mathrm{km\,s^{-1}}$. **La vitesse orbitale est environ seize fois supérieure à ce maximum** ; la lente dérive du flotteur dans l’océan ne change pas l’ordre de grandeur de la comparaison.

### II – Survol d’un flotteur par un satellite

### Q45
#### Solution

Notons O le centre terrestre. À l’horizon, $\mathrm{FS}$ est tangente à la Terre en F ; le triangle OFS est rectangle en F. L’angle au centre vaut $\theta_h$ car les tangentes respectives en F et en S sont perpendiculaires aux rayons. L’arc de visibilité correspond à un angle $2\theta_h$. Les quatre champs sont :

```python
theta_h = np.arccos(RT / (RT + hs))
omega = vs / (RT + hs)
T = 2 * theta_h / omega
# Ligne 23, après le calcul des positions :
distances = np.hypot(x_sat - x0, y_sat - y0)
```

On trouve $\theta_h\simeq0{,}434\ \mathrm{rad}$, $\omega\simeq1{,}07\times10^{-3}\ \mathrm{rad\,s^{-1}}$ et **$T\simeq809\ \mathrm s$**, soit environ 13,5 min.

### Q46
#### Solution

Avec $\theta=\theta_h-\omega t$, la distance vérifie $d^2=r^2+R_T^2-2rR_T\cos\theta$. Sa dérivée est

$$v_r=-\frac{rR_T\omega\sin\theta}{d}.$$

**À l’approche, $v_r<0$ ; à la verticale, $v_r=0$ ; à l’éloignement, $v_r>0$.** La distance minimale est $h_s$ à $t=T/2\simeq404\ \mathrm s$. La courbe est antisymétrique par rapport à ce passage.

Aux horizons, $d=r\sin\theta_h$ : les vitesses radiales extrêmes valent environ $-6{,}83$ et $+6{,}83\ \mathrm{km\,s^{-1}}$. Ce sont les valeurs lues aux deux bords de la figure 12, dont la courbe s’annule bien vers 400 s. C’est la projection de la vitesse qui change, non sa norme orbitale.

### III – Communication et localisation du flotteur

### Q47
#### Solution

On évalue le champ à la position du récepteur :

$$\vec E_r(t)=E_0\cos\left[\omega_c\left(1-\frac{v_k}{c}\right)t+\varphi-\frac{\omega_cd_0}{c}\right]\vec u.$$

La pulsation reçue est donc

$$\boxed{\omega_c'=\omega_c\left(1-\frac{v_k}{c}\right)}.$$

C’est **l’effet Doppler** : la fréquence diminue si le récepteur s’éloigne.

### Q48
#### Solution

Soit $f_c$ la fréquence émise et $d(t)$ la distance entre le flotteur et le satellite. En dérivant la phase $2\pi f_c(t-d(t)/c)+\varphi$ de Q47, on obtient $2\pi f(t)$. La vitesse radiale vaut donc

$$\boxed{v_r(t)=c\,\frac{f_c-f(t)}{f_c}}.$$

Une fréquence supérieure à $f_c$ traduit l’approche. Une fréquence inférieure traduit l’éloignement. Le franchissement de $f_c$ entre les deux situe le passage au plus près.

La courbe de la figure 15 est presque antisymétrique autour de son passage par zéro. On assimile donc $f_c$ à $f_a$ et l’on lit **un passage au plus près vers $t_*=1\,465\ \mathrm s$**.

Entre 1 190 s et 1 740 s environ, le décalage passe de $+6{,}1$ à $-6{,}1\ \mathrm{kHz}$. La vitesse radiale passe ainsi d’environ **$-4{,}6$ à $+4{,}6\ \mathrm{km\,s^{-1}}$**.

À $50\ \mathrm s$ de part et d’autre de $t_*$, les décalages sont voisins de $+1{,}5$ et $-1{,}5\ \mathrm{kHz}$. La pente centrale vaut donc environ $-30\ \mathrm{Hz\,s^{-1}}$, d’où

$$\dot v_r(t_*)=-\frac{c}{f_a}\dot f(t_*)\simeq22\ \mathrm{m\,s^{-2}}.$$

Gardons F fixe et l’orbite circulaire de Q45. Soit P la projection orthogonale de F sur le plan orbital et $b=\mathrm{OP}$. Le produit scalaire $\overrightarrow{OF}\cdot\overrightarrow{OS}$ est égal à $\overrightarrow{OP}\cdot\overrightarrow{OS}$. Il est maximal au plus près, quand ces deux derniers vecteurs sont de même sens. On a donc

$$d^2=r^2+R_T^2-2rb\cos\big(\omega(t-t_*)\big).$$

En dérivant deux fois puis en évaluant à $t_*$, où $\dot d=0$, on obtient pour $d_*=d(t_*)$

$$d_*\dot v_r(t_*)=rb\omega^2.$$

En éliminant $rb$ à l’aide de la distance à $t_*$, il vient

$$d_*^2+\frac{2\dot v_r(t_*)}{\omega^2}d_*-(r^2+R_T^2)=0.$$

La racine positive donne **$d_*\simeq2\,200\ \mathrm{km}$**, bien au-delà des 650 km d’altitude. **Le satellite ne passe donc pas à la verticale du flotteur.** Si l’orbite est connue, l’instant et la distance du passage au plus près laissent deux positions possibles, symétriques par rapport au plan orbital.

## Bilan

Une variation de volume inférieure à un litre règle la flottabilité malgré une pression au fond de l’ordre de 400 bar. Le couplage inductif convertit la conductivité en courant, puis en tension étalonnée. Une pile de f.é.m. standard voisine de 3,70 V demanderait idéalement quelque 95 g de lithium pour cinq ans. Enfin, la mesure radio donne accès à la vitesse **radiale**, information de localisation à croiser avec l’orbite du satellite.
