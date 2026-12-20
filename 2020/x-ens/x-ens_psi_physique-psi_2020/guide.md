# X-ENS PSI — Physique PSI 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5980d994191c11e58fe76676af54881c8f04376c#diff-0cbe7dba3b4273bebfafb35156d078f971f0b3fb828a884c64bd93d85e3de3e4) |

## Présentation du sujet

« Mesures de précision - Application à la métrologie » est une épreuve de quatre heures sans calculatrice. Les 52 questions relient la réalisation d’étalons et la mesure de petites tensions aux modèles qui permettent de comprendre leurs limites.

- **Q1 à Q12.** La géométrie fixe les cotes nominales d’un étalon de masse. Les lois de l’hydrostatique et de l’équilibre thermique permettent ensuite de chiffrer la poussée de l’air et la masse adsorbée.
- **Q13 à Q36.** Le principe fondamental de la dynamique conduit à la conductivité d’un gaz d’électrons placé dans un champ magnétique. La tension de Hall permet de lire le champ dans l’entrefer d’un capteur de courant. L’expérience à basse température mène à l’effet Hall quantique.
- **Q37 à Q52.** Une équation différentielle du premier ordre donne la vitesse fluctuante des électrons. On en déduit son spectre par autocorrélation et transformée de Fourier, puis le niveau de bruit d’une résistance.

Les applications numériques de la partie I, la sensibilité de Hall et l’analyse dimensionnelle de la Q35 peuvent être traitées rapidement. Pour les chaînes de calcul, garder les expressions littérales avant d’arrondir, en particulier la conductivité de la Q13, le champ de la Q28 et le plateau spectral de la Q47. Si le calcul de variance de la Q43 prend du temps, le formulaire permet de reprendre à la Q45 avec l’autocorrélation donnée.

## I — Prototype international du kilogramme

Une comparaison entre étalons porte ici sur des écarts aussi petits que quelques microgrammes autour du kilogramme. La forme intervient dans la fabrication et l’aire exposée. La poussée intervient dans la force lue par la balance. L’adsorption dépose de la matière sur l’étalon lui-même.

## I.1 — Quelques propriétés des étalons de masse

## I.1.1 — Propriétés géométriques

À masse volumique constante, fixer la masse fixe le volume. Pour optimiser une fonction sous une contrainte simple, on peut éliminer une inconnue à l’aide de cette contrainte. Le signe de la dérivée ou la convexité permet ensuite de vérifier la nature du point critique.

### Q1

> [!INDICATION]
> À masse volumique uniforme, traduire la contrainte de masse en une contrainte géométrique. Examiner ensuite les possibilités d’appui sur le plateau de pesée.

#### Solution

Pour un matériau homogène de masse volumique donnée, fixer la masse revient à fixer le volume. La propriété isopérimétrique donne **la sphère** comme forme d’aire extérieure minimale. Sur un plateau horizontal, une sphère offre un appui ponctuel et peut rouler. Un cylindre posé sur une base plane est plus commode à manipuler et à peser.

### Q2

> [!INDICATION]
> Décomposer l’aire extérieure en deux bases et une surface latérale.

> [!INDICATION]
> Éliminer la hauteur à l’aide du volume imposé, puis étudier les variations de l’aire sur les diamètres strictement positifs.

#### Solution

Le volume $V$ est le produit de l’aire d’une base $\pi D^2/4$ par la hauteur. L’aire totale comprend les deux bases et la surface latérale. Après élimination de $h$, on obtient

$$h=\frac{4V}{\pi D^2}$$

$$S_{\mathrm{ext}}(D)=\frac{\pi D^2}{2}+\frac{4V}{D}$$

$$S'_{\mathrm{ext}}(D)=\pi D-\frac{4V}{D^2}$$

La dérivée seconde $\pi+8V/D^3$ est strictement positive pour $D>0$. L’unique point critique vérifie $D^3=4V/\pi$. La relation du volume donne alors

$$\boxed{h=D}$$

> [!METHODE]
> À volume fixé, le terme des deux bases augmente avec le diamètre, tandis que la surface latérale décroît. L’aire diverge aux deux extrémités du domaine $D>0$. Ces limites et l’unicité du point critique constituent une autre vérification du minimum.

### Q3

> [!INDICATION]
> Calculer le volume avec la masse volumique, puis réutiliser la proportion entre les cotes trouvée à la Q2. Estimer l’ordre de grandeur du cube du diamètre avant d’en prendre la racine cubique.

#### Solution

Pour une masse nominale $m$,

$$V=\frac{m}{\rho_{\mathrm{Pt-Ir}}}$$

$$\boxed{V=5{,}0\times10^{-5}\,\mathrm{m^3}}$$

$$D=\left(\frac{4V}{\pi}\right)^{1/3}$$

$$\boxed{D\simeq4{,}0\,\mathrm{cm}}$$

La hauteur $h$ a la même valeur.

### Q4

> [!INDICATION]
> Différencier l’expression de la masse et comparer les variations relatives.

> [!INDICATION]
> Distinguer une modification de la seule hauteur ou du seul diamètre d’une modification qui conserve la forme optimale.

#### Solution

À masse volumique constante, la différentielle de $m=\pi\rho_{\mathrm{Pt-Ir}}hD^2/4$ donne

$$\frac{\delta m}{m}\simeq\frac{\delta h}{h}+2\frac{\delta D}{D}$$

Pour un écart de $10\,\mathrm{\mu g}$ sur $1\,\mathrm{kg}$, la variation relative de masse est $10^{-8}$. Si l’on conserve $h=D$, les variations relatives des deux cotes sont identiques et chacune vaut

$$\boxed{\frac{|\delta D|}{D}\simeq3{,}3\times10^{-9}}$$

Si « $h$ ou $D$ » désigne une cote modifiée à l’autre fixée, on trouve $|\delta h|/h\simeq10^{-8}$ pour la hauteur seule et $|\delta D|/D\simeq5\times10^{-9}$ pour le diamètre seul. Dans les trois cas, les écarts absolus sont **inférieurs au nanomètre**. La maîtrise des cotes d’usinage seule ne permet donc pas de fixer la masse à $10\,\mathrm{\mu g}$ près.

> [!PIEGE]
> La condition $h=D$ décrit la forme de référence. Elle relie les variations seulement si les deux cotes évoluent ensemble. Le facteur 2 associé au diamètre provient de l’aire de la base.

## I.1.2 — Poussée d’Archimède

**Rappel de cours.** Avec un axe vertical $z$ orienté vers le haut, la relation hydrostatique s’écrit

$$\frac{\mathrm dp}{\mathrm dz}=-\rho_{\mathrm{air}}g_0$$

Sur un cylindre vertical, les forces latérales se compensent par symétrie. La différence des pressions aux bases, multipliée par l’aire d’une base, fournit la résultante verticale.

### Q5

> [!INDICATION]
> Comparer les forces de pression sur les faces supérieure et inférieure d’un cylindre vertical dans l’air au repos.

#### Solution

La résultante des forces de pression de l’air au repos est la poussée d’Archimède, opposée au poids du volume d’air déplacé.

$$\boxed{\vec F_{\mathrm A}=-\rho_{\mathrm{air}}V\vec g_0}$$

La balance mesure une force verticale diminuée de $\rho_{\mathrm{air}}Vg_0$. **La masse apparente diminue.**

### Q6

> [!INDICATION]
> Chercher quelle variation du poids aurait la même norme que la résultante des forces de pression.

#### Solution

On identifie la norme de la poussée à $g_0\Delta m_2$. Il vient

$$\boxed{\Delta m_2=\rho_{\mathrm{air}}V}$$

### Q7

> [!INDICATION]
> Éliminer la quantité de matière entre la loi des gaz parfaits et la définition de la masse molaire.

> [!INDICATION]
> Pour le (b), fixer le volume du cylindre et convertir les deux masses dans la même unité avant de former leur rapport.

#### Solution

**(a)** Pour l’air supposé parfait, $\rho_{\mathrm{air}}=p_{\mathrm{air}}M/(RT_{\mathrm{air}})$. Avec $R=N_{\mathrm A}k_{\mathrm B}$ et les données de l’énoncé, $\rho_{\mathrm{air}}\simeq1{,}2\,\mathrm{kg\,m^{-3}}$. Ainsi,

$$\Delta m_2=\frac{p_{\mathrm{air}}MV}{RT_{\mathrm{air}}}$$

$$\boxed{\Delta m_2\simeq60\,\mathrm{mg}}$$

Ce biais représente environ $6\,000$ fois l’écart de $10\,\mathrm{\mu g}$ considéré à la Q4.

**(b)** À volume constant, la variation relative de la poussée est celle de la masse volumique.

$$\frac{|\delta\rho_{\mathrm{air}}|}{\rho_{\mathrm{air}}}=\frac{|\delta(\Delta m_2)|}{\Delta m_2}$$

$$\boxed{\frac{|\delta\rho_{\mathrm{air}}|}{\rho_{\mathrm{air}}}\simeq1{,}7\times10^{-4}}$$

> [!METHODE]
> À volume donné, l’incertitude sur la poussée se calcule en propageant les variations de la pression et de la température dans la loi des gaz parfaits. Pour deux étalons placés dans le même air, la correction de la différence de masse dépend de leur différence de volume. Deux masses nominales identiques peuvent correspondre à des volumes différents si les matériaux changent.

## I.1.3 — Adsorption de particules

La loi de Boltzmann pondère la densité par l’exponentielle de l’opposé de l’énergie potentielle divisée par l’énergie thermique. L’énergie d’interaction est attractive et le profil prévoit une densité plus grande près de la paroi. Le raccord à l’infini fixe la normalisation, puis l’équilibre liquide–vapeur fixe une limite à l’usage du modèle gazeux.

### Q8

> [!INDICATION]
> Écrire le rapport des densités près de la paroi et loin de celle-ci, puis exploiter l’uniformité de la température.

#### Solution

La température est uniforme, donc la pression est proportionnelle à la densité particulaire locale. La loi de Boltzmann fixe la densité relative à sa valeur loin de la paroi, où $W_{\mathrm{ad}}$ tend vers zéro.

$$\boxed{p(z)=p(+\infty)\exp\!\left(\frac{K_{\mathrm{ad}}}{k_{\mathrm B}T_0z^3}\right)}$$

### Q9

> [!INDICATION]
> Examiner le signe de l’exposant et comparer la pression du profil gazeux à la pression de saturation.

#### Solution

L’exposant tend vers $+\infty$ lorsque $z$ tend vers zéro par valeurs positives. **Le profil gazeux extrapolé diverge.** Dès que ce profil dépasse $p_s(T_0)$, la vapeur est sursaturée et une phase liquide se forme. La loi établie pour le gaz seul cesse alors de décrire la matière près de la paroi.

### Q10

> [!INDICATION]
> Localiser la frontière à partir de la condition d’équilibre entre liquide et vapeur.

> [!INDICATION]
> Vérifier la monotonie du profil gazeux et prendre le logarithme d’un rapport de pressions.

#### Solution

Pour $0<p(+\infty)<p_s(T_0)$, le profil extrapolé est strictement décroissant de $+\infty$ vers $p(+\infty)$. La frontière de la couche liquide, dans le modèle, se situe à $z=d_{\mathrm{liq}}$, où $p(d_{\mathrm{liq}})=p_s(T_0)$. La prise du logarithme donne

$$\boxed{d_{\mathrm{liq}}=\left(\frac{K_{\mathrm{ad}}}{k_{\mathrm B}T_0\ln[p_s(T_0)/p(+\infty)]}\right)^{1/3}}$$

> [!PIEGE]
> Le logarithme porte sur un rapport sans dimension. Dans la situation étudiée, ce rapport doit être supérieur à un pour donner une épaisseur positive et finie.

### Q11

> [!INDICATION]
> Au (a), estimer séparément l’énergie thermique et le logarithme du rapport des pressions. Au (b), comparer l’épaisseur calculée aux dimensions de l’étalon avant d’exprimer le volume de la couche.

#### Solution

**(a)** Le rapport des pressions vaut 3. Avec les données du formulaire, le calcul donne

$$\boxed{d_{\mathrm{liq}}\simeq4\times10^{-10}\,\mathrm m}$$

Cette épaisseur est de l’ordre d’une taille moléculaire. Elle fournit un ordre de grandeur de la couche dans ce modèle continu.

Pour le calcul mental du (a), $k_{\mathrm B}T_0$ vaut environ $4{,}1\times10^{-21}\,\mathrm J$ et $\ln 3$ vaut environ $1{,}1$. Le quotient sous la racine cubique vaut donc environ $6{,}6\times10^{-29}\,\mathrm{m^3}$.

**(b)** La masse adsorbée est estimée en assimilant le volume de la couche mince au produit de l’aire par son épaisseur. Avec $S_{\mathrm{ext}}=7{,}0\times10^{-3}\,\mathrm{m^2}$,

$$\Delta m_4\simeq\rho_{\mathrm{liq}}S_{\mathrm{ext}}d_{\mathrm{liq}}$$

$$\boxed{\Delta m_4\simeq3\,\mathrm{\mu g}}$$

> [!METHODE]
> Une épaisseur moléculaire limite la portée quantitative du modèle de milieu continu. Dans le calcul de masse demandé, le produit aire par épaisseur donne le premier terme du volume d’une couche mince.

## I.2 — Comparaison des effets

### Q12

> [!INDICATION]
> Pour chaque effet, identifier les grandeurs à mesurer pour le corriger. Dans une comparaison, vérifier si les deux étalons subissent la même correction.

#### Solution

La poussée, qui allège un étalon d’environ $60\,\mathrm{mg}$, représente la plus grande correction, mais elle se corrige **facilement** : le volume de l’étalon est connu et la masse volumique de l’air se calcule, comme à la Q7, à partir de la pression et de la température mesurées. D’après la Q7(b), une correction à $10\,\mathrm{\mu g}$ près demande de connaître cette masse volumique à $1{,}7\times10^{-4}$ près. Cela revient à connaître la température à $0{,}05\,\mathrm K$ près ou la pression à $20\,\mathrm{Pa}$ près. L’incertitude résiduelle dépend de la connaissance du volume des étalons et de la masse volumique de l’air. Lors d’une comparaison dans le même air, la correction différentielle est proportionnelle à la différence des volumes et s’annule pour deux volumes identiques.

L’adsorption ajoute quelques microgrammes, ordre de grandeur pertinent à la précision visée : elle contribue donc à l’incertitude. Elle se corrige **difficilement** : les écarts d’état de surface, de propreté et de pression partielle de vapeur la rendent variable d’un étalon à l’autre. Les cotes fixent la masse nominale de fabrication. À cette précision, la masse réelle se détermine par comparaison avec un étalon.

## II — Effet Hall et mesures

Trois expériences se succèdent. La première isole la réponse transversale d’une sonde. La suivante produit un champ dans un entrefer à partir d’un courant. La dernière compare la loi classique avec une mesure à basse température.

## II.1 — Principe

La force magnétique dépend de la vitesse des porteurs. Comme la charge de l’électron est négative, sa vitesse de dérive est orientée à l’opposé du courant conventionnel. En deux dimensions, la densité de courant a la dimension d’un courant par unité de longueur.

### Q13

> [!INDICATION]
> Projeter le produit vectoriel dans la base directe du sujet en suivant la charge de l’électron.

> [!INDICATION]
> Passer aux composantes du courant avant d’inverser le système. Vérifier ensuite quels coefficients changent quand le champ change de sens.

#### Solution

L’électron de charge $-e$ obéit à

$$m^*\frac{\mathrm d\vec v}{\mathrm dt}=-e(\vec E+\vec v\times\vec B_0)-\frac{m^*}{\tau}\vec v$$

On pose $\beta=\omega_c\tau$. En régime permanent, avec $\vec j_S=-eN_s\vec v$ et $\vec v\times\vec B_0=B_0(v_y\vec e_x-v_x\vec e_y)$, les projections donnent

$$j_{Sx}+\beta j_{Sy}=\sigma_0E_x$$

$$j_{Sy}-\beta j_{Sx}=\sigma_0E_y$$

En inversant le système, on lit les quatre composantes de la conductivité.

$$\boxed{\begin{pmatrix}j_{Sx}\\j_{Sy}\end{pmatrix}=\frac{\sigma_0}{1+\beta^2}\begin{pmatrix}1&-\beta\\\beta&1\end{pmatrix}\begin{pmatrix}E_x\\E_y\end{pmatrix}}$$

> [!METHODE]
> L’inversion d’une matrice de la forme de celle obtenue par projection fait apparaître le déterminant $1+\beta^2$. Un changement de sens de $\vec B_0$ inverse les termes croisés et laisse les termes diagonaux invariants, comme on s’y attend pour la déviation magnétique.

### Q14

> [!INDICATION]
> Annuler le champ magnétique dans la loi de réponse. Déterminer l’unité du rapport entre une densité surfacique de courant et un champ électrique.

#### Solution

À champ magnétique nul, la matrice est diagonale et ses deux coefficients valent $\sigma_0$. **$\sigma_0$ est la conductivité surfacique à champ nul**, exprimée en siemens puisque $j_S$ est en $\mathrm{A\,m^{-1}}$ et $E$ en $\mathrm{V\,m^{-1}}$.

### Q15

> [!INDICATION]
> Suivre d’abord un électron entraîné par le courant. Chercher ensuite quel mécanisme peut mettre fin à sa déviation transversale.

#### Solution

Pour un courant vers $+x$ et un champ vers $+z$, les électrons dérivent vers $-x$ et la composante magnétique de la force de Lorentz les dévie vers $-y$. L’accumulation d’électrons sur ce bord et leur déficit sur l’autre produisent un champ transverse. À l’équilibre, sa force électrique compense la force magnétique transverse. **Le champ transverse est associé à une différence de potentiel entre les deux bords.**

### Q16

> [!INDICATION]
> Remplacer la sortie Hall par son équivalent de Thévenin. Examiner la part de la tension à vide qui subsiste aux bornes du voltmètre.

#### Solution

L’impédance d’entrée est le rapport de la tension appliquée aux bornes de l’appareil au courant qu’il prélève.

$$Z_{\mathrm{in}}=\frac{\underline U_{\mathrm{in}}}{\underline I_{\mathrm{in}}}$$

Elle doit être grande devant l’impédance vue entre les prises de tension Hall. Le courant prélevé est alors négligeable et la tension mesurée est pratiquement la tension à vide. À impédance infinie, le courant transverse est nul.

On peut représenter les prises Hall par une source idéale de tension $V_H$ et une impédance de sortie $Z_{\mathrm s}$ en série. Le diviseur de tension donne

$$\underline V_{\mathrm{mes}}=\underline V_H\frac{Z_{\mathrm{in}}}{Z_{\mathrm{in}}+Z_{\mathrm s}}$$

Ce rapport d’impédances tend vers un quand le voltmètre prélève un courant négligeable.

### Q17

> [!INDICATION]
> Traduire la condition de circuit ouvert sur la direction transverse et exploiter la projection appropriée de la Q13.

#### Solution

Le circuit transverse ouvert impose $j_{Sy}=0$. La seconde équation de la Q13 donne

$$\boxed{E_y=-\frac{\omega_c\tau}{\sigma_0}j_{Sx}}$$

> [!PIEGE]
> La condition de circuit transverse ouvert porte sur $j_{Sy}$. Un champ $E_y$ s’établit justement pour que ce courant s’annule. Dans ce modèle, la première projection de la Q13 donne alors $j_{Sx}=\sigma_0 E_x$.

### Q18

> [!INDICATION]
> Fixer l’ordre des deux prises de potentiel et la direction positive du courant.

> [!INDICATION]
> Intégrer le champ le long d’un côté et la densité surfacique de courant sur la largeur de la sonde.

#### Solution

On prend $I>0$ pour un courant orienté vers $+x$ et $V_H=V(y=L)-V(y=0)$. Pour une sonde uniforme carrée,

$$I=L j_{Sx}$$

$$V_H=-LE_y$$

L’insertion du résultat de la Q17 et des définitions de $\omega_c$ et $\sigma_0$ conduit à

$$\boxed{R_H=\frac{B_0}{eN_s}}$$

L’inversion des prises du voltmètre change le signe de $R_H$.

> [!METHODE]
> Partir de $\vec E=-\nabla V$ et tracer mentalement le trajet de la première prise vers la seconde. Avec la convention retenue, le bord à $y=0$ accumule des électrons pour $I>0$ et $B_0>0$. Son potentiel est le plus bas, ce qui vérifie le signe de $V_H$.

### Q19

> [!INDICATION]
> Identifier la grandeur que le générateur maintient fixe, puis déterminer la pente de la caractéristique tension–champ.

#### Solution

À polarisation fixée, $I=L j_S$. La tension $V_H=IB/(eN_s)$ est linéaire en $B$. Dans la convention de la Q18,

$$\boxed{s=\frac{L j_S}{eN_s}}$$

### Q20

> [!INDICATION]
> Convertir le côté du carré en mètres et calculer séparément le courant de polarisation et la charge par unité de surface.

#### Solution

$$s=\frac{(5\times10^{-6}\,\mathrm m)(200\,\mathrm{A\,m^{-1}})}{(1{,}60\times10^{-19}\,\mathrm C)(8\times10^{15}\,\mathrm{m^{-2}})}$$

$$\boxed{s\simeq0{,}78\,\mathrm{V\,T^{-1}}}$$

### Q21

> [!INDICATION]
> Ramener la précision de lecture en tension à un écart en champ en utilisant la pente de la réponse.

#### Solution

Le signal minimal doit être de l’ordre de la précision absolue $\delta V_H$ du voltmètre.

$$B_{\min}\simeq\frac{\delta V_H}{|s|}$$

$$\boxed{B_{\min}\simeq1{,}3\,\mathrm{nT}}$$

## II.2 — Application à la mesure de courant

Le bobinage crée le flux, le noyau le canalise et l’entrefer ménage un espace pour la sonde. Les hypothèses de champ presque uniforme par section permettent de ramener les équations locales à une circulation le long du circuit et à des flux à travers des sections.

### Q22

> [!INDICATION]
> Dans la décomposition macroscopique du champ magnétique, isoler la contribution de l’aimantation du matériau.

#### Solution

En notant $\vec M$ le moment magnétique par unité de volume, l’excitation magnétique est

$$\boxed{\vec H=\frac{\vec B}{\mu_0}-\vec M}$$

Elle s’exprime en $\mathrm{A\,m^{-1}}$. Dans l’air assimilé au vide, $\vec M$ est négligeable.

L’aimantation et l’excitation ont la même unité. L’intérêt de l’excitation est qu’en régime magnétique quasi stationnaire sa circulation est reliée au courant libre du bobinage. Le champ $\vec B$ sert à calculer le flux et à décrire la force sur la sonde.

### Q23

> [!INDICATION]
> Comparer le temps de propagation au temps d’évolution des sources.

> [!INDICATION]
> Dans les équations de Maxwell, distinguer le courant de déplacement de l’induction créée par un champ magnétique variable.

#### Solution

Dans l’ARQS magnétique, le temps de propagation à travers le dispositif est négligeable devant le temps d’évolution des sources. Les effets inductifs sont conservés et le courant de déplacement est négligeable devant le courant libre dans l’équation de Maxwell-Ampère. Avec $\vec D$ le déplacement électrique, les équations macroscopiques deviennent

$$\nabla\cdot\vec D=\rho_{\mathrm{libre}}$$

$$\nabla\cdot\vec B=0$$

$$\nabla\times\vec E=-\frac{\partial \vec B}{\partial t}$$

$$\nabla\times\vec H\simeq\vec j_{\mathrm{libre}}$$

> [!PIEGE]
> Le faible retard de propagation permet un traitement quasi stationnaire, et le choix magnétique fixe le terme négligé dans Maxwell-Ampère. L’équation de Faraday conserve la dérivée du champ magnétique, indispensable pour les pertes étudiées en Q30.

### Q24

> [!INDICATION]
> Repérer sur le cycle d’hystérésis le champ nécessaire pour annuler l’aimantation après saturation. Associer ensuite l’ordre de grandeur de perméabilité à un matériau précis.

#### Solution

Un ferromagnétique doux a **un faible champ coercitif** et une boucle d’hystérésis étroite. Son aimantation varie fortement pour un faible champ d’excitation. Pour du **fer doux**, on peut retenir $\mu_r$ de l’ordre de $10^3$ dans son domaine de forte perméabilité.

### Q25

> [!INDICATION]
> Sur une faible excursion, représenter la courbe d’aimantation par une droite passant par l’origine. Identifier le sens physique de sa pente.

#### Solution

Dans l’approximation linéaire, on travaille dans un domaine de faible excursion, loin de la saturation, et on néglige l’hystérésis. La perméabilité relative est supposée constante.

$$\boxed{\vec B_f=\mu_0\mu_r\vec H_f}$$

### Q26

> [!INDICATION]
> Comparer la longueur de la coupure aux dimensions des faces polaires. Examiner où les effets de bord peuvent infléchir les lignes.

#### Solution

**La longueur $\ell$ de l’entrefer doit être très petite devant ses dimensions transverses.** Le champ est alors pratiquement normal aux faces polaires et les lignes sont presque parallèles dans la zone centrale. L’épanouissement du champ se concentre près des bords.

### Q27

> [!INDICATION]
> Fermer un volume entre deux sections du tube formé par les lignes qui traversent l’entrefer.

> [!INDICATION]
> Appliquer l’équation du flux magnétique à la surface fermée et examiner le flux latéral.

#### Solution

La figure 4 montre que le flux est principalement canalisé par le noyau et traverse l’entrefer. Quelques lignes se referment à l’extérieur du circuit utile. En négligeant ces fuites, deux sections du tube de champ sont traversées par le même flux, car $\nabla\cdot\vec B=0$ et le flux à travers la paroi latérale du tube est nul.

$$\boxed{B_fS_f\simeq B_eS_e}$$

### Q28

> [!INDICATION]
> Écrire le théorème d’Ampère sur le trajet moyen dans le fer et l’air.

> [!INDICATION]
> Éliminer le champ du noyau à l’aide de la conservation du flux, en conservant les deux sections jusqu’au bout.

#### Solution

On oriente le contour $C$ de la figure 3 pour que le courant enlacé soit $Ni$. Le champ est supposé uniforme sur chaque section et tangent au chemin moyen dans le noyau. Le théorème d’Ampère donne

$$L H_f+\ell H_e=Ni$$

Dans le fer, $H_f=B_f/(\mu_0\mu_r)$. Dans l’entrefer, $H_e=B_e/\mu_0$. Avec $B_f S_f=B_e S_e$ dans le modèle sans fuite, il vient

$$B_e=\alpha i$$

$$\boxed{\alpha=\frac{\mu_0N}{\ell+\dfrac{LS_e}{\mu_rS_f}}}$$

Le flux permet aussi de lire le résultat comme l’association en série du noyau et de l’entrefer. Leurs réluctances valent respectivement

$$\mathcal R_f=\frac{L}{\mu_0\mu_r S_f}$$

$$\mathcal R_e=\frac{\ell}{\mu_0 S_e}$$

Les chutes de force magnétomotrice s’additionnent puisque le même flux les traverse. Pour négliger celle du fer devant celle de l’entrefer, il faut comparer $LS_e/(\mu_r S_f)$ à $\ell$.

### Q29

> [!INDICATION]
> Identifier le rôle de chacun des courants $I$ et $i(t)$. Composer la conversion courant–champ et la réponse électrique de la sonde.

#### Solution

Le courant continu $I$ fixe la polarisation de la sonde. Le courant $i(t)$ du bobinage crée le champ à mesurer. Avec la convention de tension de la Q18 et une sonde dont le plan est perpendiculaire au champ de l’entrefer (ce champ joue le rôle de $\vec B_0$),

$$V_H(t)=\frac{I}{eN_s}B_e(t)$$

$$\boxed{V_H(t)=\frac{\mu_0NI}{eN_s\left(\ell+\dfrac{LS_e}{\mu_rS_f}\right)}\,i(t)}$$

> [!METHODE]
> Le gain est proportionnel au courant continu de polarisation. Une erreur relative sur $I$ se reporte donc sur l’étalonnage du courant mesuré, même si le circuit magnétique reste linéaire.

### Q30

> [!INDICATION]
> Examiner les effets d’un parcours cyclique sur la courbe d’aimantation et ceux d’un flux variable dans un noyau conducteur. Considérer aussi le fil du bobinage.

#### Solution

- **Hystérésis.** Le mouvement irréversible des parois des domaines et les réorientations de l’aimantation dissipent de l’énergie à chaque cycle. L’énergie dissipée par unité de volume et par cycle est l’aire de la boucle dans le plan $(H,B)$.
- **Courants de Foucault.** La variation du flux induit des courants dans le noyau conducteur. La résistance électrique du matériau transforme une partie de cette énergie en chaleur.
- **Pertes dans le bobinage.** Le courant provoque également un échauffement par effet Joule dans le fil, pour une puissance moyenne $R_{\mathrm{bob}}i_{\mathrm{eff}}^2$.

### Q31

> [!INDICATION]
> Relier l’amplitude du flux aux ampères-tours.

> [!INDICATION]
> Dériver un flux sinusoïdal pour l’induction, puis raisonner sur l’énergie dissipée par cycle pour l’hystérésis.

#### Solution

Pour un courant sinusoïdal d’amplitude $i_m$ et à géométrie fixée, l’amplitude de $B_f$ est proportionnelle à $Ni_m$. Celle de sa dérivée temporelle est donc proportionnelle à $Ni_m f$. La loi de Faraday donne la même dépendance pour les forces électromotrices induites. À répartition des courants et résistance inchangées, les pertes par courants de Foucault varient comme $(Ni_m f)^2$.

Pour l’hystérésis, la puissance est le produit de la fréquence par l’énergie dissipée par cycle. Une excursion plus faible de $B_f$ réduit généralement cette énergie. **Réduire les ampères-tours ou la fréquence limite donc les pertes fer**. Le produit est un critère empirique et l’hystérésis dépend aussi de l’excursion et du matériau.

### Q32

> [!INDICATION]
> Décomposer le courant en harmoniques. Examiner l’effet de la dérivation sur une composante de rang élevé.

#### Solution

Un courant périodique de fréquence fondamentale $f$ comporte des harmoniques aux fréquences $nf$. Dans la dérivée du champ, l’amplitude de l’harmonique de rang $n$ est multipliée par $2\pi nf$. Des fronts rapides peuvent donc induire des courants de Foucault importants malgré une faible amplitude du courant. **Le contenu à haute fréquence peut accroître les pertes et déformer le signal mesuré.**

Dans le modèle de résistance effective fixe de la Q31, une composante d’amplitude $i_n$ à la fréquence $nf$ donne une contribution aux pertes par courants de Foucault proportionnelle à $n^2 i_n^2$ à fréquence fondamentale fixée. On peut donc s’aider de la pente des fronts pour juger de l’importance possible des composantes rapides.

## II.3 — Mesure expérimentale

La figure 5 montre une réponse expérimentale qui présente des paliers, à confronter à une résistance classique proportionnelle à $B$. Les ordonnées des paliers et la pente de l’enveloppe à faible champ jouent des rôles différents dans le raisonnement.

### Q33

> [!INDICATION]
> Écrire la caractéristique classique à comparer avec la figure. Sur le graphe, suivre la résistance quand le champ augmente, d’abord près de l’origine puis aux champs plus forts.

#### Solution

Le modèle classique prévoit **une droite passant par l’origine**. Dans la convention de la Q18, la pente vaut

$$a_{\mathrm{cl}}=\frac{1}{eN_s}$$

$$a_{\mathrm{cl}}\simeq7{,}8\times10^2\,\mathrm{\Omega\,T^{-1}}$$

Sur la figure 5, la courbe croît de façon quasi linéaire aux faibles champs, avec une pente du même ordre que la prévision classique. Elle évolue ensuite par **paliers séparés par des transitions rapides**. La résistance reste presque constante sur chaque palier malgré la variation de $B$.

### Q34

> [!INDICATION]
> Mesurer une pente sur la tendance initiale avec deux points suffisamment espacés. Réutiliser ensuite la résistance de Hall classique pour isoler $e$.

#### Solution

On estime la pente $a$ sur la portion quasi linéaire à faible champ de la figure 5. Une lecture approximative donne $R_H\simeq1{,}4\,\mathrm{k\Omega}$ vers $B=1\,\mathrm T$, soit $a$ de l’ordre de $1{,}4\times10^3\,\mathrm{\Omega\,T^{-1}}$. En passant par la pente issue de la Q18,

$$e\simeq\frac{1}{N_{s,\mathrm{exp}}|a|}$$

$$\boxed{e\sim10^{-19}\,\mathrm C}$$

La lecture donne environ $9\times10^{-20}\,\mathrm C$. Elle suffit à retrouver l’ordre de grandeur.

> [!METHODE]
> La lecture se fait sur une portion montante de l’enveloppe. À l’intérieur d’un palier, la pente locale est presque nulle et la relation classique ne permet plus de remonter à la charge. La précision du tracé et l’écart entre les pentes expérimentale et classique justifient de présenter seulement l’ordre de grandeur.

### Q35

> [!INDICATION]
> Réexprimer l’ohm avec le joule, la seconde et le coulomb. Chercher ensuite quelles puissances de $h$ et de $e$ reproduisent cette unité.

#### Solution

La constante de Planck a pour unité $\mathrm{J\,s}$. Une résistance s’exprime en $\mathrm{V\,A^{-1}}$, soit $\mathrm{J\,s\,C^{-2}}$. L’analyse dimensionnelle fixe donc les puissances de $h$ et $e$. Avec le facteur sans dimension fixé à 1,

$$R_u=\frac{h}{e^2}$$

$$\boxed{R_u\simeq2{,}59\times10^4\,\mathrm\Omega}$$

Cette résistance donne l’échelle universelle des paliers. Sur la figure 5, les niveaux se situent vers $6{,}5$, $8{,}6$ et $13\,\mathrm{k\Omega}$. Ils valent $R_u/4$, $R_u/3$ et $R_u/2$.

Chaque palier vaut donc $R_u/\nu$ avec $\nu$ entier. L’écart entre deux paliers successifs vaut

$$\frac{R_u}{\nu}-\frac{R_u}{\nu+1}=\frac{R_u}{\nu(\nu+1)}$$

Il diffère d’un palier à l’autre : l’énoncé désigne par « écart entre paliers » l’échelle commune $R_u$.

### Q36

> [!INDICATION]
> Examiner la sensibilité de la résistance à une petite variation du champ sur une portion horizontale. Identifier les constantes qui fixent son échelle.

#### Solution

Sur un palier, faire varier légèrement $B$ modifie très peu $R_H$. La valeur d’un palier identifié est reproductible et se raccorde à $h/e^2$, formé de deux constantes fixées dans le SI. **L’effet Hall quantique permet ainsi de réaliser un étalon de résistance stable**, indépendant des dimensions précises d’un objet étalon.

## III — Bruit de mesure

La moyenne temporelle indique le décalage moyen. La valeur efficace mesure l’amplitude des fluctuations et s’obtient par la moyenne de leur carré. La densité spectrale répartit cette moyenne quadratique sur les fréquences.

## III.1 — Bruit et vitesse dans les conducteurs

Pour une équation linéaire du premier ordre, la réponse libre dépend de la condition initiale. La réponse forcée intègre l’action passée de la source. Dans ce modèle, chaque contribution est pondérée par une exponentielle qui décroît avec le temps écoulé depuis la perturbation.

### Q37

> [!INDICATION]
> Projeter les deux forces sur l’axe du mouvement et simplifier par la masse effective.

#### Solution

On projette le principe fondamental de la dynamique sur $\vec e_x$. Les deux forces sont proportionnelles à $m^*$, qui se simplifie.

$$\boxed{\frac{\mathrm dv}{\mathrm dt}+\frac{v}{\tau_0}=b(t)}$$

### Q38

> [!INDICATION]
> Chercher une exponentielle qui, après multiplication de l’équation, permette de reconnaître la dérivée d’un produit.

#### Solution

Le facteur intégrant $e^{t/\tau_0}$ permet de regrouper le membre de gauche en une dérivée.

$$\frac{\mathrm d}{\mathrm dt}\big(e^{t/\tau_0}v(t)\big)=e^{t/\tau_0}b(t)$$

En intégrant de $0$ à $t$ et en utilisant $v(0)=v_0$, on obtient

$$\boxed{v(t)=v_0e^{-t/\tau_0}+\int_0^t e^{-(t-u)/\tau_0}b(u)\,\mathrm du}$$

### Q39

> [!INDICATION]
> Repérer la partie qui conserve la mémoire de la condition initiale. Examiner comment son amplitude décroît avec le temps.

#### Solution

Le terme libre $v_0e^{-t/\tau_0}$ est le transitoire dû à la condition initiale. **Sa durée caractéristique est $\tau_0$.** Plus précisément, son amplitude relative passe sous un seuil $\varepsilon$ au bout de $\tau_0\ln(1/\varepsilon)$. Il devient négligeable après quelques $\tau_0$.

Après une durée $\tau_0$, la contribution libre conserve environ $37\,\%$ de sa valeur initiale. Cela donne le sens de « durée caractéristique ». Pour une amplitude résiduelle de $1\,\%$ de cette valeur, il faut attendre environ $4{,}6\,\tau_0$.

## III.1.1 — Bruit blanc

### Q40

> [!INDICATION]
> Dans l’intégrale de Fourier, appliquer la propriété de sélection du Dirac donnée dans le formulaire.

#### Solution

L’action du Dirac ramène le facteur de Fourier à sa valeur en $\tau=0$.

$$S_b(f)=\Gamma\int_{-\infty}^{+\infty}e^{-2\mathrm i\pi f\tau}\delta(\tau)\,\mathrm d\tau$$

$$\boxed{S_b(f)=\Gamma}$$

La densité spectrale est indépendante de $f$. **C’est un bruit blanc.**

Un spectre parfaitement blanc sur toutes les fréquences est une idéalisation. Son intégrale serait infinie. Ici, la réponse du conducteur atténue les composantes de haute fréquence et rend finie la variance de la vitesse.

### Q41

> [!INDICATION]
> Comparer la concentration du Dirac à celle de sa transformée. Chercher un exemple d’optique où l’on peut modifier la largeur d’une ouverture.

#### Solution

La corrélation est concentrée en un retard nul et le spectre est étalé uniformément sur toutes les fréquences. C’est une illustration de la relation réciproque entre les largeurs d’un profil et de sa transformée de Fourier. On retrouve ce comportement dans la diffraction de Fraunhofer. Plus la fente est étroite, plus la tache centrale est large angulairement.

## III.1.2 — Densité spectrale de la vitesse des électrons

L’autocorrélation compare deux valeurs séparées par un retard. Un bruit sans mémoire peut produire une vitesse corrélée, car l’amortissement conserve temporairement l’effet des accélérations précédentes.

### Q42

> [!INDICATION]
> Écrire la contribution forcée avec un retard mesuré depuis l’instant d’observation, puis faire entrer la moyenne dans l’intégrale.

#### Solution

En régime établi, on utilise l’intégrale forcée de la Q38 avec le changement de variable $s=t-u$, puis on prolonge sa borne supérieure à l’infini grâce à l’amortissement exponentiel.

$$v(t)\simeq\int_0^{+\infty}e^{-s/\tau_0}b(t-s)\,\mathrm ds$$

La moyenne commute avec l’intégrale et $\langle b(t-s)\rangle=0$ pour tout retard $s$. Il vient

$$\boxed{\langle v(t)\rangle=0}$$

### Q43

> [!INDICATION]
> Attribuer une variable d’intégration propre à chacun des deux facteurs du carré.

> [!INDICATION]
> Utiliser l’autocorrélation du bruit pour moyenner le produit, puis regarder quelle relation entre ces deux variables impose le Dirac.

#### Solution

Le carré de l’intégrale comporte deux retards $s$ et $s'$. La moyenne du produit des bruits vaut $C_b(s-s')$, donc

$$\langle v^2\rangle\simeq\Gamma\int_0^{+\infty}\!\int_0^{+\infty}e^{-(s+s')/\tau_0}\delta(s-s')\,\mathrm ds'\,\mathrm ds$$

Le Dirac impose $s'=s$ dans l’intégrale intérieure.

$$\langle v^2\rangle\simeq\Gamma\int_0^{+\infty}e^{-2s/\tau_0}\,\mathrm ds$$

$$\boxed{\langle v^2\rangle\simeq\frac{\Gamma\tau_0}{2}}$$

On peut aussi conserver les bornes finies de la Q38. Pour la seule contribution forcée, l’intégrale après l’action du Dirac est bornée entre $0$ et $t$, ce qui donne

$$\langle v_{\mathrm f}^2\rangle=\frac{\Gamma\tau_0}{2}\left(1-e^{-2t/\tau_0}\right)$$

Cette expression converge vers le même résultat stationnaire.

> [!PIEGE]
> La moyenne de la vitesse est nulle, tandis que sa variance est positive. Pour moyenner le carré, garder les deux retards jusqu’à l’application du Dirac.

### Q44

> [!INDICATION]
> Compter les composantes de vitesse étudiées avant d’appliquer l’équipartition de l’énergie.

#### Solution

La vitesse étudiée correspond à une composante. L’équipartition de l’énergie, dans le modèle d’agitation thermique proposé, donne

$$\frac12m^*\langle v^2\rangle\simeq\frac12k_{\mathrm B}T$$

En utilisant la Q43,

$$\boxed{\Gamma\simeq\frac{2k_{\mathrm B}T}{m^*\tau_0}}$$

### Q45

> [!INDICATION]
> Vérifier la parité de l’autocorrélation, puis ramener son exponentielle à la forme du formulaire.

#### Solution

L’autocorrélation stationnaire est paire, par translation de l’origine des temps et permutation des deux facteurs. L’exponentielle de l’énoncé est $e^{-|\tau|/\tau_0}$, avec la valeur absolue du retard. Avec le changement de variable $x=\tau/\tau_0$, on obtient

$$S_v(f)=\frac{k_{\mathrm B}T\tau_0}{m^*}\int_{-\infty}^{+\infty}e^{-|x|}e^{-2\mathrm i\pi(f\tau_0)x}\,\mathrm dx$$

La transformée donnée dans le formulaire conduit à

$$\boxed{S_v(f)=\frac{2k_{\mathrm B}T\tau_0}{m^*\big[1+(2\pi f\tau_0)^2\big]}}$$

### Q46

> [!INDICATION]
> Exprimer les fréquences en unités de la fréquence charnière.

> [!INDICATION]
> Identifier le terme dominant du dénominateur dans chaque domaine et transformer les puissances de $f$ en pentes logarithmiques.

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

> [!PIEGE]
> Le sujet demande $20\log_{10}$ appliqué à la densité spectrale elle-même. La division par deux à la coupure donne donc une chute de $6\,\mathrm{dB}$ sur ce tracé. Une représentation en $10\log_{10}$ du rapport des densités donnerait $3\,\mathrm{dB}$ pour la même fréquence.

### Q47

> [!INDICATION]
> Chercher à quelle fréquence les deux termes du dénominateur ont le même poids.

#### Solution

Les deux termes du dénominateur de $S_v$ ont même poids à la fréquence de coupure.

$$\boxed{f_c=\frac{1}{2\pi\tau_0}}$$

Pour $f\ll f_c$, on néglige le terme quadratique devant l’unité.

$$\boxed{S_v(f)\simeq\frac{2k_{\mathrm B}T\tau_0}{m^*}}$$

### Q48

> [!INDICATION]
> Transformer la borne supérieure sur le temps de relaxation en une borne sur la fréquence de coupure. Comparer avec une fréquence usuelle de TP.

#### Solution

La condition $\tau_0<10\,\mathrm{ns}$ donne

$$f_c>\frac{1}{2\pi(10\,\mathrm{ns})}$$

$$f_c\gtrsim1{,}6\times10^7\,\mathrm{Hz}$$

Les fréquences usuelles en TP, par exemple dans la gamme des kilohertz, sont très inférieures à cette échelle. **On peut alors utiliser le plateau de basse fréquence.**

## III.2 — Bruit dans une résistance

La géométrie fixe la conversion de la densité de courant surfacique en intensité. Pour changer de variable aléatoire par un facteur d’échelle, il faut appliquer ce facteur à chacun des deux termes de l’autocorrélation avant de transformer.

### Q49

> [!INDICATION]
> Relier le champ à la tension et intégrer la densité surfacique de courant sur la largeur du carré.

#### Solution

Dans le carré de côté $L$, le courant $I$ est le produit de $j_{Sx}=\sigma_s E$ par la largeur $L$. En convention récepteur, la tension entre les contacts est $U=LE$. Ainsi,

$$R_0=\frac{1}{\sigma_s}$$

$$\boxed{R_0=\frac{m^*}{N_s e^2\tau_0}}$$

Pour un rectangle de longueur $L$ dans la direction du courant et de largeur $w$, la résistance serait $L/(w\sigma_s)$. La résistance du carré est donc indépendante de son côté dans cette approximation, car son rapport longueur sur largeur vaut un.

### Q50

> [!INDICATION]
> Examiner l’effet du coefficient de proportionnalité sur chacun des deux facteurs de l’autocorrélation.

#### Solution

La contribution $V_i$ est le produit de $v_i$ par $R_0e/L$. L’autocorrélation est quadratique et sa transformée de Fourier est linéaire. La densité spectrale des fluctuations de $V_i$ est donc

$$\boxed{S_{V_i}(f)=\left(\frac{R_0e}{L}\right)^2S_v(f)}$$

### Q51

> [!INDICATION]
> Calculer le nombre d’électrons d’après la surface. Faire apparaître l’inverse de la résistance dans le produit obtenu avec la Q50.

#### Solution

Le carré contient $N=N_sL^2$ électrons. En utilisant l’additivité admise et la forme basse fréquence de $S_v$,

$$S_V(f)\simeq N_sL^2\left(\frac{R_0e}{L}\right)^2\frac{2k_{\mathrm B}T\tau_0}{m^*}$$

Le facteur $N_s e^2\tau_0/m^*$ vaut $1/R_0$. On obtient la relation de Johnson–Nyquist dans la convention spectrale bilatérale du sujet.

$$\boxed{S_V(f)\simeq2k_{\mathrm B}T R_0}$$

À résistance et bande passante fixées, diminuer $T$ réduit la densité de bruit et abaisse la tension efficace du bruit comme $\sqrt{T}$.

> [!METHODE]
> Une densité spectrale de tension, en $\mathrm{V^2\,Hz^{-1}}$, s’intègre sur les fréquences pour donner une variance en $\mathrm{V^2}$. Le spectre bilatéral est pair. Pour l’exprimer en fréquences positives tout en conservant la variance, on prend $S_V^+(f)=2S_V(f)$ pour $f>0$.

### Q52

> [!INDICATION]
> Remplacer le spectre par un rectangle de hauteur égale au plateau. Repérer sa largeur sur le tracé des fréquences positives et vérifier les unités sous la racine.

#### Solution

Pour appliquer l’estimation demandée, on assimile le spectre à son plateau sur l’intervalle de fréquences positives du diagramme jusqu’à la coupure. Ainsi $\Delta f\simeq f_c$.

$$\Delta f\simeq1{,}6\times10^7\,\mathrm{Hz}$$

$$U_{\mathrm{eff,b}}\simeq\sqrt{2k_{\mathrm B}T R_0 f_c}$$

Pour $R_0=300\,\Omega$ et $T\simeq300\,\mathrm K$,

$$\boxed{U_{\mathrm{eff,b}}\simeq6\,\mathrm{\mu V}}$$

Si l’on compte les deux moitiés de la bande $|f|\le f_c$ avec la densité bilatérale de la Q51, la même approximation rectangulaire donne environ $9\,\mathrm{\mu V}$. L’ordre de grandeur reste **$10\,\mathrm{\mu V}$**, ce qui peut masquer de faibles tensions. La tension efficace diminue comme la racine carrée de la largeur de bande si le bruit y est blanc.

Pour affiner le calcul, on prolonge le modèle à toutes les fréquences. Les relations des Q50 et Q51 conservent la forme lorentzienne de la Q45 pour la tension. Avec un appareil idéal qui transmet tout le spectre, l’intégrale bilatérale donne

$$U_{\mathrm{eff,b}}^2=2k_{\mathrm B}TR_0\,\pi f_c$$

$$U_{\mathrm{eff,b}}=\sqrt{\frac{k_{\mathrm B}TR_0}{\tau_0}}$$

$$U_{\mathrm{eff,b}}\simeq11\,\mathrm{\mu V}$$

La première estimation correspond au rectangle pris sur le tracé positif par la question. L’intégration du spectre complet donne une variance plus grande et confirme le même ordre de grandeur.

## Bilan

- **Masses et étalonnage.** Savoir optimiser une aire sous contrainte et propager de petits écarts relatifs (Q2 à Q4). Identifier la correction différentielle en air commun et ce qui limite sa précision (Q7 et Q12). Revoir la loi de Boltzmann et la condition de saturation pour retrouver une épaisseur de dépôt (Q8 à Q11).
- **Effet Hall.** Définir le sens des prises de mesure avant de passer du champ à la tension. Retenir la condition de courant transverse nul pour retrouver la loi de Hall (Q13 à Q18), puis associer Ampère et la conservation du flux pour calculer le champ d’un entrefer (Q26 à Q29). Dans un dispositif réel, les pertes dépendent aussi de la fréquence et des harmoniques (Q30 à Q32).
- **Bruit.** Revoir la relaxation du premier ordre et l’action du Dirac pour calculer une moyenne quadratique (Q38 à Q44). Sur un diagramme spectral, identifier le plateau, la convention logarithmique et la coupure (Q45 à Q48). Pour comparer deux valeurs efficaces (Q51 et Q52), vérifier que chacune correspond à la même densité spectrale et à la même bande de mesure.
