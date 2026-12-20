# X-ENS PSI — Physique PSI 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5980d994191c11e58fe76676af54881c8f04376c#diff-8f37d15142fe114b183d9e9cf925f77f7ca0df1d228f2dc611cc55a4665387c7) |

## Présentation du sujet

« Mesures de précision - Application à la métrologie » est une épreuve de quatre heures sans calculatrice. Les 52 questions traitent des biais de comparaison entre étalons de masse (Q1 à Q12), de l’effet Hall et de la mesure de courant (Q13 à Q36), puis du spectre du bruit thermique d’une résistance (Q37 à Q52).

## I — Prototype international du kilogramme

## I.1 — Quelques propriétés des étalons de masse

## I.1.1 — Propriétés géométriques

### Q1

#### Solution

Pour un matériau homogène de masse volumique donnée, fixer la masse revient à fixer le volume. La propriété isopérimétrique donne **la sphère** comme forme d’aire extérieure minimale. Sur un plateau horizontal, une sphère offre un appui ponctuel et peut rouler. Un cylindre posé sur une base plane est plus commode à manipuler et à peser.

### Q2

#### Solution

Le volume $V$ est le produit de l’aire d’une base $\pi D^2/4$ par la hauteur. L’aire totale comprend les deux bases et la surface latérale. Après élimination de $h$, on obtient

$$h=\frac{4V}{\pi D^2}$$

$$S_{\mathrm{ext}}(D)=\frac{\pi D^2}{2}+\frac{4V}{D}$$

$$S'_{\mathrm{ext}}(D)=\pi D-\frac{4V}{D^2}$$

La dérivée seconde $\pi+8V/D^3$ est strictement positive pour $D>0$. L’unique point critique vérifie $D^3=4V/\pi$. La relation du volume donne alors

$$\boxed{h=D}$$

### Q3

#### Solution

Pour une masse nominale $m$,

$$V=\frac{m}{\rho_{\mathrm{Pt-Ir}}}$$

$$\boxed{V=5{,}0\times10^{-5}\,\mathrm{m^3}}$$

$$D=\left(\frac{4V}{\pi}\right)^{1/3}$$

$$\boxed{D\simeq4{,}0\,\mathrm{cm}}$$

La hauteur $h$ a la même valeur.

### Q4

#### Solution

À masse volumique constante, la différentielle de $m=\pi\rho_{\mathrm{Pt-Ir}}hD^2/4$ donne

$$\frac{\delta m}{m}\simeq\frac{\delta h}{h}+2\frac{\delta D}{D}$$

Pour un écart de $10\,\mathrm{\mu g}$ sur $1\,\mathrm{kg}$, la variation relative de masse est $10^{-8}$. Si l’on conserve $h=D$, les variations relatives des deux cotes sont identiques et chacune vaut

$$\boxed{\frac{|\delta D|}{D}\simeq3{,}3\times10^{-9}}$$

Si « $h$ ou $D$ » désigne une cote modifiée à l’autre fixée, on trouve $|\delta h|/h\simeq10^{-8}$ pour la hauteur seule et $|\delta D|/D\simeq5\times10^{-9}$ pour le diamètre seul. Dans les trois cas, les écarts absolus sont **inférieurs au nanomètre**. La maîtrise des cotes d’usinage seule ne permet donc pas de fixer la masse à $10\,\mathrm{\mu g}$ près.

## I.1.2 — Poussée d’Archimède

### Q5

#### Solution

La résultante des forces de pression de l’air au repos est la poussée d’Archimède, opposée au poids du volume d’air déplacé.

$$\boxed{\vec F_{\mathrm A}=-\rho_{\mathrm{air}}V\vec g_0}$$

La balance mesure une force verticale diminuée de $\rho_{\mathrm{air}}Vg_0$. **La masse apparente diminue.**

### Q6

#### Solution

On identifie la norme de la poussée à $g_0\Delta m_2$. Il vient

$$\boxed{\Delta m_2=\rho_{\mathrm{air}}V}$$

### Q7

#### Solution

**(a)** Pour l’air supposé parfait, $\rho_{\mathrm{air}}=p_{\mathrm{air}}M/(RT_{\mathrm{air}})$. Avec $R=N_{\mathrm A}k_{\mathrm B}$ et les données de l’énoncé, $\rho_{\mathrm{air}}\simeq1{,}2\,\mathrm{kg\,m^{-3}}$. Ainsi,

$$\Delta m_2=\frac{p_{\mathrm{air}}MV}{RT_{\mathrm{air}}}$$

$$\boxed{\Delta m_2\simeq60\,\mathrm{mg}}$$

Ce biais représente environ $6\,000$ fois l’écart de $10\,\mathrm{\mu g}$ considéré à la Q4.

**(b)** À volume constant, la variation relative de la poussée est celle de la masse volumique.

$$\frac{|\delta\rho_{\mathrm{air}}|}{\rho_{\mathrm{air}}}=\frac{|\delta(\Delta m_2)|}{\Delta m_2}$$

$$\boxed{\frac{|\delta\rho_{\mathrm{air}}|}{\rho_{\mathrm{air}}}\simeq1{,}7\times10^{-4}}$$

## I.1.3 — Adsorption de particules

### Q8

#### Solution

La température est uniforme, donc la pression est proportionnelle à la densité particulaire locale. La loi de Boltzmann fixe la densité relative à sa valeur loin de la paroi, où $W_{\mathrm{ad}}$ tend vers zéro.

$$\boxed{p(z)=p(+\infty)\exp\!\left(\frac{K_{\mathrm{ad}}}{k_{\mathrm B}T_0z^3}\right)}$$

### Q9

#### Solution

L’exposant tend vers $+\infty$ lorsque $z$ tend vers zéro par valeurs positives. **Le profil gazeux extrapolé diverge.** Dès que ce profil dépasse $p_s(T_0)$, la vapeur est sursaturée et une phase liquide se forme. La loi établie pour le gaz seul cesse alors de décrire la matière près de la paroi.

### Q10

#### Solution

Pour $0<p(+\infty)<p_s(T_0)$, le profil extrapolé est strictement décroissant de $+\infty$ vers $p(+\infty)$. La frontière de la couche liquide, dans le modèle, se situe à $z=d_{\mathrm{liq}}$, où $p(d_{\mathrm{liq}})=p_s(T_0)$. La prise du logarithme donne

$$\boxed{d_{\mathrm{liq}}=\left(\frac{K_{\mathrm{ad}}}{k_{\mathrm B}T_0\ln[p_s(T_0)/p(+\infty)]}\right)^{1/3}}$$

### Q11

#### Solution

**(a)** Le rapport des pressions vaut 3. Avec les données du formulaire, le calcul donne

$$\boxed{d_{\mathrm{liq}}\simeq4\times10^{-10}\,\mathrm m}$$

Cette épaisseur est de l’ordre d’une taille moléculaire. Elle fournit un ordre de grandeur de la couche dans ce modèle continu.

**(b)** La masse adsorbée est estimée en assimilant le volume de la couche mince au produit de l’aire par son épaisseur. Avec $S_{\mathrm{ext}}=7{,}0\times10^{-3}\,\mathrm{m^2}$,

$$\Delta m_4\simeq\rho_{\mathrm{liq}}S_{\mathrm{ext}}d_{\mathrm{liq}}$$

$$\boxed{\Delta m_4\simeq3\,\mathrm{\mu g}}$$

## I.2 — Comparaison des effets

### Q12

#### Solution

La poussée, qui allège un étalon d’environ $60\,\mathrm{mg}$, représente la plus grande correction, mais elle se corrige **facilement** : le volume de l’étalon est connu et la masse volumique de l’air se calcule, comme à la Q7, à partir de la pression et de la température mesurées. D’après la Q7(b), une correction à $10\,\mathrm{\mu g}$ près demande de connaître cette masse volumique à $1{,}7\times10^{-4}$ près. Cela revient à connaître la température à $0{,}05\,\mathrm K$ près ou la pression à $20\,\mathrm{Pa}$ près. L’incertitude résiduelle dépend de la connaissance du volume des étalons et de la masse volumique de l’air. Lors d’une comparaison dans le même air, la correction différentielle est proportionnelle à la différence des volumes et s’annule pour deux volumes identiques.

L’adsorption ajoute quelques microgrammes, ordre de grandeur pertinent à la précision visée : elle contribue donc à l’incertitude. Elle se corrige **difficilement** : les écarts d’état de surface, de propreté et de pression partielle de vapeur la rendent variable d’un étalon à l’autre. Les cotes fixent la masse nominale de fabrication. À cette précision, la masse réelle se détermine par comparaison avec un étalon.

## II — Effet Hall et mesures

## II.1 — Principe

### Q13

#### Solution

L’électron de charge $-e$ obéit à

$$m^*\frac{\mathrm d\vec v}{\mathrm dt}=-e(\vec E+\vec v\times\vec B_0)-\frac{m^*}{\tau}\vec v$$

On pose $\beta=\omega_c\tau$. En régime permanent, avec $\vec j_S=-eN_s\vec v$ et $\vec v\times\vec B_0=B_0(v_y\vec e_x-v_x\vec e_y)$, les projections donnent

$$j_{Sx}+\beta j_{Sy}=\sigma_0E_x$$

$$j_{Sy}-\beta j_{Sx}=\sigma_0E_y$$

En inversant le système, on lit les quatre composantes de la conductivité.

$$\boxed{\begin{pmatrix}j_{Sx}\\j_{Sy}\end{pmatrix}=\frac{\sigma_0}{1+\beta^2}\begin{pmatrix}1&-\beta\\\beta&1\end{pmatrix}\begin{pmatrix}E_x\\E_y\end{pmatrix}}$$

### Q14

#### Solution

À champ magnétique nul, la matrice est diagonale et ses deux coefficients valent $\sigma_0$. **$\sigma_0$ est la conductivité surfacique à champ nul**, exprimée en siemens puisque $j_S$ est en $\mathrm{A\,m^{-1}}$ et $E$ en $\mathrm{V\,m^{-1}}$.

### Q15

#### Solution

Pour un courant vers $+x$ et un champ vers $+z$, les électrons dérivent vers $-x$ et la composante magnétique de la force de Lorentz les dévie vers $-y$. L’accumulation d’électrons sur ce bord et leur déficit sur l’autre produisent un champ transverse. À l’équilibre, sa force électrique compense la force magnétique transverse. **Le champ transverse est associé à une différence de potentiel entre les deux bords.**

### Q16

#### Solution

L’impédance d’entrée est le rapport de la tension appliquée aux bornes de l’appareil au courant qu’il prélève.

$$Z_{\mathrm{in}}=\frac{\underline U_{\mathrm{in}}}{\underline I_{\mathrm{in}}}$$

Elle doit être grande devant l’impédance vue entre les prises de tension Hall. Le courant prélevé est alors négligeable et la tension mesurée est pratiquement la tension à vide. À impédance infinie, le courant transverse est nul.

### Q17

#### Solution

Le circuit transverse ouvert impose $j_{Sy}=0$. La seconde équation de la Q13 donne

$$\boxed{E_y=-\frac{\omega_c\tau}{\sigma_0}j_{Sx}}$$

### Q18

#### Solution

On prend $I>0$ pour un courant orienté vers $+x$ et $V_H=V(y=L)-V(y=0)$. Pour une sonde uniforme carrée,

$$I=L j_{Sx}$$

$$V_H=-LE_y$$

L’insertion du résultat de la Q17 et des définitions de $\omega_c$ et $\sigma_0$ conduit à

$$\boxed{R_H=\frac{B_0}{eN_s}}$$

L’inversion des prises du voltmètre change le signe de $R_H$.

### Q19

#### Solution

À polarisation fixée, $I=L j_S$. La tension $V_H=IB/(eN_s)$ est linéaire en $B$. Dans la convention de la Q18,

$$\boxed{s=\frac{L j_S}{eN_s}}$$

### Q20

#### Solution

$$s=\frac{(5\times10^{-6}\,\mathrm m)(200\,\mathrm{A\,m^{-1}})}{(1{,}60\times10^{-19}\,\mathrm C)(8\times10^{15}\,\mathrm{m^{-2}})}$$

$$\boxed{s\simeq0{,}78\,\mathrm{V\,T^{-1}}}$$

### Q21

#### Solution

Le signal minimal doit être de l’ordre de la précision absolue $\delta V_H$ du voltmètre.

$$B_{\min}\simeq\frac{\delta V_H}{|s|}$$

$$\boxed{B_{\min}\simeq1{,}3\,\mathrm{nT}}$$

## II.2 — Application à la mesure de courant

### Q22

#### Solution

En notant $\vec M$ le moment magnétique par unité de volume, l’excitation magnétique est

$$\boxed{\vec H=\frac{\vec B}{\mu_0}-\vec M}$$

Elle s’exprime en $\mathrm{A\,m^{-1}}$. Dans l’air assimilé au vide, $\vec M$ est négligeable.

### Q23

#### Solution

Dans l’ARQS magnétique, le temps de propagation à travers le dispositif est négligeable devant le temps d’évolution des sources. Les effets inductifs sont conservés et le courant de déplacement est négligeable devant le courant libre dans l’équation de Maxwell-Ampère. Avec $\vec D$ le déplacement électrique, les équations macroscopiques deviennent

$$\nabla\cdot\vec D=\rho_{\mathrm{libre}}$$

$$\nabla\cdot\vec B=0$$

$$\nabla\times\vec E=-\frac{\partial \vec B}{\partial t}$$

$$\nabla\times\vec H\simeq\vec j_{\mathrm{libre}}$$

### Q24

#### Solution

Un ferromagnétique doux a **un faible champ coercitif** et une boucle d’hystérésis étroite. Son aimantation varie fortement pour un faible champ d’excitation. Pour du **fer doux**, on peut retenir $\mu_r$ de l’ordre de $10^3$ dans son domaine de forte perméabilité.

### Q25

#### Solution

Dans l’approximation linéaire, on travaille dans un domaine de faible excursion, loin de la saturation, et on néglige l’hystérésis. La perméabilité relative est supposée constante.

$$\boxed{\vec B_f=\mu_0\mu_r\vec H_f}$$

### Q26

#### Solution

**La longueur $\ell$ de l’entrefer doit être très petite devant ses dimensions transverses.** Le champ est alors pratiquement normal aux faces polaires et les lignes sont presque parallèles dans la zone centrale. L’épanouissement du champ se concentre près des bords.

### Q27

#### Solution

La figure 4 montre que le flux est principalement canalisé par le noyau et traverse l’entrefer. Quelques lignes se referment à l’extérieur du circuit utile. En négligeant ces fuites, deux sections du tube de champ sont traversées par le même flux, car $\nabla\cdot\vec B=0$ et le flux à travers la paroi latérale du tube est nul.

$$\boxed{B_fS_f\simeq B_eS_e}$$

### Q28

#### Solution

On oriente le contour $C$ de la figure 3 pour que le courant enlacé soit $Ni$. Le champ est supposé uniforme sur chaque section et tangent au chemin moyen dans le noyau. Le théorème d’Ampère donne

$$L H_f+\ell H_e=Ni$$

Dans le fer, $H_f=B_f/(\mu_0\mu_r)$. Dans l’entrefer, $H_e=B_e/\mu_0$. Avec $B_f S_f=B_e S_e$ dans le modèle sans fuite, il vient

$$B_e=\alpha i$$

$$\boxed{\alpha=\frac{\mu_0N}{\ell+\dfrac{LS_e}{\mu_rS_f}}}$$

### Q29

#### Solution

Le courant continu $I$ fixe la polarisation de la sonde. Le courant $i(t)$ du bobinage crée le champ à mesurer. Avec la convention de tension de la Q18 et une sonde dont le plan est perpendiculaire au champ de l’entrefer (ce champ joue le rôle de $\vec B_0$),

$$V_H(t)=\frac{I}{eN_s}B_e(t)$$

$$\boxed{V_H(t)=\frac{\mu_0NI}{eN_s\left(\ell+\dfrac{LS_e}{\mu_rS_f}\right)}\,i(t)}$$

### Q30

#### Solution

- **Hystérésis.** Le mouvement irréversible des parois des domaines et les réorientations de l’aimantation dissipent de l’énergie à chaque cycle. L’énergie dissipée par unité de volume et par cycle est l’aire de la boucle dans le plan $(H,B)$.
- **Courants de Foucault.** La variation du flux induit des courants dans le noyau conducteur. La résistance électrique du matériau transforme une partie de cette énergie en chaleur.
- **Pertes dans le bobinage.** Le courant provoque également un échauffement par effet Joule dans le fil, pour une puissance moyenne $R_{\mathrm{bob}}i_{\mathrm{eff}}^2$.

### Q31

#### Solution

Pour un courant sinusoïdal d’amplitude $i_m$ et à géométrie fixée, l’amplitude de $B_f$ est proportionnelle à $Ni_m$. Celle de sa dérivée temporelle est donc proportionnelle à $Ni_m f$. La loi de Faraday donne la même dépendance pour les forces électromotrices induites. À répartition des courants et résistance inchangées, les pertes par courants de Foucault varient comme $(Ni_m f)^2$.

Pour l’hystérésis, la puissance est le produit de la fréquence par l’énergie dissipée par cycle. Une excursion plus faible de $B_f$ réduit généralement cette énergie. **Réduire les ampères-tours ou la fréquence limite donc les pertes fer**. Le produit est un critère empirique et l’hystérésis dépend aussi de l’excursion et du matériau.

### Q32

#### Solution

Un courant périodique de fréquence fondamentale $f$ comporte des harmoniques aux fréquences $nf$. Dans la dérivée du champ, l’amplitude de l’harmonique de rang $n$ est multipliée par $2\pi nf$. Des fronts rapides peuvent donc induire des courants de Foucault importants malgré une faible amplitude du courant. **Le contenu à haute fréquence peut accroître les pertes et déformer le signal mesuré.**

## II.3 — Mesure expérimentale

### Q33

#### Solution

Le modèle classique prévoit **une droite passant par l’origine**. Dans la convention de la Q18, la pente vaut

$$a_{\mathrm{cl}}=\frac{1}{eN_s}$$

$$a_{\mathrm{cl}}\simeq7{,}8\times10^2\,\mathrm{\Omega\,T^{-1}}$$

Sur la figure 5, la courbe croît de façon quasi linéaire aux faibles champs, avec une pente du même ordre que la prévision classique. Elle évolue ensuite par **paliers séparés par des transitions rapides**. La résistance reste presque constante sur chaque palier malgré la variation de $B$.

### Q34

#### Solution

On estime la pente $a$ sur la portion quasi linéaire à faible champ de la figure 5. Une lecture approximative donne $R_H\simeq1{,}4\,\mathrm{k\Omega}$ vers $B=1\,\mathrm T$, soit $a$ de l’ordre de $1{,}4\times10^3\,\mathrm{\Omega\,T^{-1}}$. En passant par la pente issue de la Q18,

$$e\simeq\frac{1}{N_{s,\mathrm{exp}}|a|}$$

$$\boxed{e\sim10^{-19}\,\mathrm C}$$

La lecture donne environ $9\times10^{-20}\,\mathrm C$. Elle suffit à retrouver l’ordre de grandeur.

### Q35

#### Solution

La constante de Planck a pour unité $\mathrm{J\,s}$. Une résistance s’exprime en $\mathrm{V\,A^{-1}}$, soit $\mathrm{J\,s\,C^{-2}}$. L’analyse dimensionnelle fixe donc les puissances de $h$ et $e$. Avec le facteur sans dimension fixé à 1,

$$R_u=\frac{h}{e^2}$$

$$\boxed{R_u\simeq2{,}59\times10^4\,\mathrm\Omega}$$

Cette résistance donne l’échelle universelle des paliers. Sur la figure 5, les niveaux se situent vers $6{,}5$, $8{,}6$ et $13\,\mathrm{k\Omega}$. Ils valent $R_u/4$, $R_u/3$ et $R_u/2$.

Chaque palier vaut donc $R_u/\nu$ avec $\nu$ entier. L’écart entre deux paliers successifs vaut

$$\frac{R_u}{\nu}-\frac{R_u}{\nu+1}=\frac{R_u}{\nu(\nu+1)}$$

Il diffère d’un palier à l’autre : l’énoncé désigne par « écart entre paliers » l’échelle commune $R_u$.

### Q36

#### Solution

Sur un palier, faire varier légèrement $B$ modifie très peu $R_H$. La valeur d’un palier identifié est reproductible et se raccorde à $h/e^2$, formé de deux constantes fixées dans le SI. **L’effet Hall quantique permet ainsi de réaliser un étalon de résistance stable**, indépendant des dimensions précises d’un objet étalon.

## III — Bruit de mesure

## III.1 — Bruit et vitesse dans les conducteurs

### Q37

#### Solution

On projette le principe fondamental de la dynamique sur $\vec e_x$. Les deux forces sont proportionnelles à $m^*$, qui se simplifie.

$$\boxed{\frac{\mathrm dv}{\mathrm dt}+\frac{v}{\tau_0}=b(t)}$$

### Q38

#### Solution

Le facteur intégrant $e^{t/\tau_0}$ permet de regrouper le membre de gauche en une dérivée.

$$\frac{\mathrm d}{\mathrm dt}\big(e^{t/\tau_0}v(t)\big)=e^{t/\tau_0}b(t)$$

En intégrant de $0$ à $t$ et en utilisant $v(0)=v_0$, on obtient

$$\boxed{v(t)=v_0e^{-t/\tau_0}+\int_0^t e^{-(t-u)/\tau_0}b(u)\,\mathrm du}$$

### Q39

#### Solution

Le terme libre $v_0e^{-t/\tau_0}$ est le transitoire dû à la condition initiale. **Sa durée caractéristique est $\tau_0$.** Plus précisément, son amplitude relative passe sous un seuil $\varepsilon$ au bout de $\tau_0\ln(1/\varepsilon)$. Il devient négligeable après quelques $\tau_0$.

## III.1.1 — Bruit blanc

### Q40

#### Solution

L’action du Dirac ramène le facteur de Fourier à sa valeur en $\tau=0$.

$$S_b(f)=\Gamma\int_{-\infty}^{+\infty}e^{-2\mathrm i\pi f\tau}\delta(\tau)\,\mathrm d\tau$$

$$\boxed{S_b(f)=\Gamma}$$

La densité spectrale est indépendante de $f$. **C’est un bruit blanc.**

### Q41

#### Solution

La corrélation est concentrée en un retard nul et le spectre est étalé uniformément sur toutes les fréquences. C’est une illustration de la relation réciproque entre les largeurs d’un profil et de sa transformée de Fourier. On retrouve ce comportement dans la diffraction de Fraunhofer. Plus la fente est étroite, plus la tache centrale est large angulairement.

## III.1.2 — Densité spectrale de la vitesse des électrons

### Q42

#### Solution

En régime établi, on utilise l’intégrale forcée de la Q38 avec le changement de variable $s=t-u$, puis on prolonge sa borne supérieure à l’infini grâce à l’amortissement exponentiel.

$$v(t)\simeq\int_0^{+\infty}e^{-s/\tau_0}b(t-s)\,\mathrm ds$$

La moyenne commute avec l’intégrale et $\langle b(t-s)\rangle=0$ pour tout retard $s$. Il vient

$$\boxed{\langle v(t)\rangle=0}$$

### Q43

#### Solution

Le carré de l’intégrale comporte deux retards $s$ et $s'$. La moyenne du produit des bruits vaut $C_b(s-s')$, donc

$$\langle v^2\rangle\simeq\Gamma\int_0^{+\infty}\!\int_0^{+\infty}e^{-(s+s')/\tau_0}\delta(s-s')\,\mathrm ds'\,\mathrm ds$$

Le Dirac impose $s'=s$ dans l’intégrale intérieure.

$$\langle v^2\rangle\simeq\Gamma\int_0^{+\infty}e^{-2s/\tau_0}\,\mathrm ds$$

$$\boxed{\langle v^2\rangle\simeq\frac{\Gamma\tau_0}{2}}$$

### Q44

#### Solution

La vitesse étudiée correspond à une composante. L’équipartition de l’énergie, dans le modèle d’agitation thermique proposé, donne

$$\frac12m^*\langle v^2\rangle\simeq\frac12k_{\mathrm B}T$$

En utilisant la Q43,

$$\boxed{\Gamma\simeq\frac{2k_{\mathrm B}T}{m^*\tau_0}}$$

### Q45

#### Solution

L’autocorrélation stationnaire est paire, par translation de l’origine des temps et permutation des deux facteurs. L’exponentielle de l’énoncé est $e^{-|\tau|/\tau_0}$, avec la valeur absolue du retard. Avec le changement de variable $x=\tau/\tau_0$, on obtient

$$S_v(f)=\frac{k_{\mathrm B}T\tau_0}{m^*}\int_{-\infty}^{+\infty}e^{-|x|}e^{-2\mathrm i\pi(f\tau_0)x}\,\mathrm dx$$

La transformée donnée dans le formulaire conduit à

$$\boxed{S_v(f)=\frac{2k_{\mathrm B}T\tau_0}{m^*\big[1+(2\pi f\tau_0)^2\big]}}$$

### Q46

#### Solution

On note $S_0=2k_{\mathrm B}T\tau_0/m^*$ et $f_c=(2\pi\tau_0)^{-1}$. La convention de l’énoncé conduit à représenter, avec $S_v$ exprimée dans son unité SI,

$$20\log_{10}S_v=20\log_{10}S_0-20\log_{10}\!\left(1+(f/f_c)^2\right)$$

Le plateau horizontal est à $20\log_{10}S_0$. L’asymptote de haute fréquence croise le plateau à $\log_{10}f_c$ et descend de **40 dB par décade**. La courbe est lisse sous les deux asymptotes et passe **6 dB sous leur intersection**. Le diagramme ci-dessous prend pour origine le niveau du plateau et décale l’abscisse de $\log_{10}f_c$.

```text
Ordonnée relative au plateau (dB)
   0 | ****************
 -10 |                 ***
 -20 |                    **
 -30 |                      **
 -40 |                        **
 -50 |                          **
 -60 |                            **
 -70 |                              **
 -80 |                                **
     +------------------------------------> log10(f/fc)
       -2      -1       0       1       2
```

Quelques ordonnées précisent le tracé.

| Fréquence | Ordonnée relative au plateau |
| --- | --- |
| $f_c/10$ | $-0{,}09\,\mathrm{dB}$ environ |
| $f_c$ | $-6{,}0\,\mathrm{dB}$ environ |
| $10f_c$ | $-40\,\mathrm{dB}$ environ |

### Q47

#### Solution

Les deux termes du dénominateur de $S_v$ ont même poids à la fréquence de coupure.

$$\boxed{f_c=\frac{1}{2\pi\tau_0}}$$

Pour $f\ll f_c$, on néglige le terme quadratique devant l’unité.

$$\boxed{S_v(f)\simeq\frac{2k_{\mathrm B}T\tau_0}{m^*}}$$

### Q48

#### Solution

La condition $\tau_0<10\,\mathrm{ns}$ donne

$$f_c>\frac{1}{2\pi(10\,\mathrm{ns})}$$

$$f_c\gtrsim1{,}6\times10^7\,\mathrm{Hz}$$

Les fréquences usuelles en TP, par exemple dans la gamme des kilohertz, sont très inférieures à cette échelle. **On peut alors utiliser le plateau de basse fréquence.**

## III.2 — Bruit dans une résistance

### Q49

#### Solution

Dans le carré de côté $L$, le courant $I$ est le produit de $j_{Sx}=\sigma_s E$ par la largeur $L$. En convention récepteur, la tension entre les contacts est $U=LE$. Ainsi,

$$R_0=\frac{1}{\sigma_s}$$

$$\boxed{R_0=\frac{m^*}{N_s e^2\tau_0}}$$

### Q50

#### Solution

La contribution $V_i$ est le produit de $v_i$ par $R_0e/L$. L’autocorrélation est quadratique et sa transformée de Fourier est linéaire. La densité spectrale des fluctuations de $V_i$ est donc

$$\boxed{S_{V_i}(f)=\left(\frac{R_0e}{L}\right)^2S_v(f)}$$

### Q51

#### Solution

Le carré contient $N=N_sL^2$ électrons. En utilisant l’additivité admise et la forme basse fréquence de $S_v$,

$$S_V(f)\simeq N_sL^2\left(\frac{R_0e}{L}\right)^2\frac{2k_{\mathrm B}T\tau_0}{m^*}$$

Le facteur $N_s e^2\tau_0/m^*$ vaut $1/R_0$. On obtient la relation de Johnson–Nyquist dans la convention spectrale bilatérale du sujet.

$$\boxed{S_V(f)\simeq2k_{\mathrm B}T R_0}$$

À résistance et bande passante fixées, diminuer $T$ réduit la densité de bruit et abaisse la tension efficace du bruit comme $\sqrt{T}$.

### Q52

#### Solution

Pour appliquer l’estimation demandée, on assimile le spectre à son plateau sur l’intervalle de fréquences positives du diagramme jusqu’à la coupure. Ainsi $\Delta f\simeq f_c$.

$$\Delta f\simeq1{,}6\times10^7\,\mathrm{Hz}$$

$$U_{\mathrm{eff,b}}\simeq\sqrt{2k_{\mathrm B}T R_0 f_c}$$

Pour $R_0=300\,\Omega$ et $T\simeq300\,\mathrm K$,

$$\boxed{U_{\mathrm{eff,b}}\simeq6\,\mathrm{\mu V}}$$

Si l’on compte les deux moitiés de la bande $|f|\le f_c$ avec la densité bilatérale de la Q51, la même approximation rectangulaire donne environ $9\,\mathrm{\mu V}$. L’ordre de grandeur reste **$10\,\mathrm{\mu V}$**, ce qui peut masquer de faibles tensions. La tension efficace diminue comme la racine carrée de la largeur de bande si le bruit y est blanc.

## Bilan

La comparaison de masses exige de corriger la poussée d’Archimède et de maîtriser l’état de surface. L’effet Hall convertit un champ magnétique perpendiculaire à la sonde en une tension transversale, et les paliers quantiques fournissent une référence de résistance. Le niveau du bruit thermique dépend de la température, de la résistance et de la bande de mesure.
