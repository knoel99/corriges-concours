# Centrale-Supélec PSI — Physique-chimie 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Les 41 questions portent sur la production du champ magnétique du SCMaglev (I), la force de sustentation du Transrapid (II), la mesure de son entrefer (III), puis la puissance nécessaire à l’avancement et au freinage (IV). On distingue les puissances mécaniques calculables des consommations électriques, dont l’évaluation demande des hypothèses supplémentaires.

## Partie I — Réalisation d’un champ magnétique intense

### Q1
#### Solution

On assimile la bobine à un solénoïde long sans noyau magnétique. Pour atteindre le seuil $B_*=4\,\mathrm T$, la relation $B=\mu_0 NI/L$ impose un courant

$$I_*=\frac{B_*L}{\mu_0 N}\simeq 159\,\mathrm A.$$

En prenant $D$ pour diamètre moyen des spires, la longueur de fil est $\ell_f\simeq N\pi D=6{,}28\,\mathrm{km}$. La section de cuivre est $s_f=\pi d^2/4=3{,}14\,\mathrm{mm^2}$. Ainsi,

$$R_f=\rho\frac{\ell_f}{s_f}\simeq 33{,}6\,\Omega.$$

$$\boxed{P_J=R_f I_*^2\simeq 0{,}85\,\mathrm{MW}}$$

La masse de cuivre $m_f=\mu\ell_f s_f$ vaut environ $177\,\mathrm{kg}$. Sans refroidissement et à propriétés constantes, la température monte à la vitesse $P_J/(m_fc)\simeq12{,}5\,\mathrm{K\,s^{-1}}$. En partant, par exemple, de $293\,\mathrm K$, la température de fusion serait atteinte en environ $85\,\mathrm s$. **C’est le maintien du champ en service continu qui est irréaliste pour ce bobinage non refroidi**, et non sa production instantanée.

### Q2
#### Solution

Choisissons un écart maximal bobine–eau de $50\,\mathrm K$ : pour une eau entre 20 et 30 °C, la surface du bobinage ne dépasserait pas 80 °C. La loi de Newton impose

$$\boxed{S_{\min}=\frac{P_J}{h\Delta T_{\max}}\simeq 1{,}7\times10^2\,\mathrm{m^2}}.$$

C’est une borne inférieure : elle suppose l’écart maximal disponible sur toute la surface.

### Q3
#### Solution

Limitons, par exemple, l’échauffement de l’eau **entre son entrée et sa sortie** à $\Delta T_e=10\,\mathrm K$. En régime permanent, sans changement d’état, le bilan enthalpique donne

$$\boxed{\dot m=\frac{P_J}{c_e\Delta T_e}\simeq 20\,\mathrm{kg\,s^{-1}}}.$$

Cela représente environ $20\,\mathrm{L\,s^{-1}}$ d’eau. Le débit dépend de l’échauffement admis, non imposé par le sujet.

### Q4
#### Solution

Même la surface latérale de tout le fil nu ne vaut que $\pi d\ell_f\simeq39\,\mathrm{m^2}$, bien moins que les $170\,\mathrm{m^2}$ nécessaires. Seule une fraction de cette surface est accessible dans un bobinage compact. Il faudrait en outre évacuer durablement $0{,}85\,\mathrm{MW}$ par bobine. **Le refroidissement proposé n’est pas réaliste à bord, avec le coefficient d’échange et la géométrie retenus.**

### Q5
#### Solution

Dans le domaine supraconducteur, la résistance est nulle en courant continu : on peut maintenir de très grands ampères-tours $NI$, donc un champ intense, sans les pertes Joule précédentes dans le fil. **La cryogénie reste nécessaire** et le champ ainsi que la densité de courant doivent rester compatibles avec l’état supraconducteur.

## Partie II — La sustentation électromagnétique du Transrapid

### II.A — Modélisation du champ magnétique dans l’entrefer

**II.A.1)**

### Q6
#### Solution

L’aimantation $\vec M$ est le moment magnétique par unité de volume. L’excitation magnétique, dont la circulation est liée aux courants libres, est définie en unités SI par

$$\boxed{\vec H=\frac{\vec B}{\mu_0}-\vec M}.$$

Elle s’exprime, comme $\vec M$, en $\mathrm{A\,m^{-1}}$.

### Q7
#### Solution

Dans l’ARQS magnétique, on néglige le courant de déplacement devant le courant de conduction dans la loi d’Ampère. Les équations macroscopiques s’écrivent

$$\begin{aligned}
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\frac{\partial\vec B}{\partial t},\\
\nabla\cdot\vec D&=\rho_{\rm libre},\\
\nabla\times\vec H&\simeq\vec j_{\rm libre}.
\end{aligned}$$

La loi de Gauss électrique peut aussi s’écrire $\nabla\cdot\vec E=\rho_{\rm totale}/\varepsilon_0$, en comptant toutes les charges.

**II.A.2)**

### Q8
#### Solution

Le flux sortant de toute surface fermée est nul puisque $\nabla\cdot\vec B=0$. Le champ étant tangent à la paroi latérale d’un tube de champ, **le flux est le même dans toutes ses sections**, orientées dans le sens du parcours. Il n’y a ici aucune fuite du circuit.

### Q9
#### Solution

Pour les sections normales au champ, de même aire $S$, le flux vaut $\Phi=B_1 S$ dans (1), $B_2 S$ dans (2) et $B_a S$ dans l’air, en négligeant l’épanouissement. Ainsi, pour les valeurs moyennes suivant la tangente orientée,

$$\boxed{B_1=B_2=B_a}.$$

Il ne s’agit pas d’une égalité globale de vecteurs : leurs directions suivent le circuit.

### Q10
#### Solution

Pour des faces planes parallèles, **il faut un entrefer mince**, $z\ll a=\sqrt S$. L’épanouissement près des bords est alors négligeable à l’échelle de la section et les lignes sont sensiblement parallèles dans l’entrefer.

**II.A.3)**

### Q11
#### Solution

Un ferromagnétique doux s’aimante facilement et présente un **faible champ coercitif**. Son cycle d’hystérésis est étroit, donc peu dissipatif par cycle. Sa perméabilité peut être très élevée, mais son aimantation finit par saturer.

### Q12
#### Solution

Dans le modèle isotrope, linéarisé hors saturation et sans hystérésis, $\vec M=\chi_m\vec H$, d’où

$$\boxed{\vec B=\mu_0\mu_r\vec H}.$$

La douceur du matériau ne garantit pas à elle seule une perméabilité constante à tout champ.

### Q13
#### Solution

La perméabilité relative est le rapport sans dimension $\mu_r=\mu/\mu_0$, égal à $1+\chi_m$ dans le modèle linéaire. **Un ordre de grandeur usuel est $10^3$**, voire $10^4$ selon le matériau et le point de fonctionnement.

**II.A.4)**

### Q14
#### Solution

Orientons $(C)$ dans le sens associé au courant positif du bobinage. Les $N$ spires enlacent ce contour, dont la partie dans le fer a pour longueur $\ell$ et qui traverse deux entrefers :

$$\boxed{\oint_{(C)}\vec H\cdot d\vec\ell=H_{\rm fer}\ell+2zH_a=Ni}.$$

### Q15
#### Solution

Dans le fer, $H_{\rm fer}=B_2/(\mu_0\mu_r)$ ; dans l’air, $H_a=B_2/\mu_0$ d’après la conservation du flux. La circulation précédente donne

$$\boxed{B_2=\frac{\mu_0Ni}{2z+\ell/\mu_r}}.$$

### Q16
#### Solution

La forte perméabilité du fer permet de négliger sa contribution **si $\ell/\mu_r\ll 2z$**. Sous cette condition,

$$\boxed{B_2\simeq\frac{\mu_0Ni}{2z}}.$$

### II.B — Lévitation par attraction

### Q17
#### Solution

Chaque spire embrasse le flux $B_2 S$. Le flux total lié au bobinage vaut $NB_2 S=L(z)i$. Avec l’approximation de Q16,

$$\boxed{L(z)=\frac{\mu_0 N^2 S}{2z}}.$$

### Q18
#### Solution

En régime magnétique linéaire, à géométrie donnée, l’énergie emmagasinée est

$$\boxed{E_m(z,i)=\tfrac12 L(z)i^2}.$$

### Q19
#### Solution

On oriente $\vec u_z$ vers le bas, dans le sens d’ouverture de l’entrefer. La dérivée à courant fixé donne

$$\boxed{\vec F_{\rm em}=\tfrac12 i^2 L'(z)\vec u_z=-\frac{\mu_0N^2 S i^2}{4z^2}\vec u_z}.$$

La force attire la rame vers le rail, quel que soit le signe de $i$.

### Q20
#### Solution

À l’équilibre, la force d’un électroaimant compense $mg$. Avec $N=1000$, $S=0{,}50\,\mathrm{m^2}$ et les valeurs de $\delta$ et $i_e$ indiquées,

$$\boxed{m=\frac{\mu_0 N^2 S i_e^2}{4g\delta^2}\simeq 1{,}6\times10^4\,\mathrm{kg}}.$$

Un électroaimant soutient donc environ **16 tonnes**.

### Q21
#### Solution

On répartit la charge entre les électroaimants. Pour une rame de 180 tonnes, il en faut au minimum

$$\boxed{n=\left\lceil\frac{180\,000}{m}\right\rceil=12}.$$

### Q22
#### Solution

À courant fixé, la résultante vers le bas est $F_z=mg-\mu_0N^2 S i_e^2/(4z^2)$ pour la masse soutenue par un aimant. Si $z$ augmente à partir de $\delta$, l’attraction diminue et le poids ouvre encore l’entrefer. Si $z$ diminue, l’attraction l’emporte et referme davantage l’entrefer. **L’équilibre en boucle ouverte est instable.**

## Partie III — Capteur de position

### III.A — Capteur à entrefer variable « push-pull »

### Q23
#### Solution

À l’équilibre, chaque circuit de mesure comporte un trajet dans l’air de longueur totale $2\delta$. Par le même calcul qu’en Q17, pour $N_c$ spires,

$$\boxed{L_e=\frac{\mu_0N_c^2 S}{2\delta}}.$$

### Q24
#### Solution

Posons $\epsilon=\Delta z/\delta$. L’entrefer de B1 se ferme et celui de B2 s’ouvre pour $\Delta z>0$. Au premier ordre,

$$\begin{aligned}
L_1&=\frac{L_e}{1-\epsilon}\simeq L_e(1+\epsilon),\\
L_2&=\frac{L_e}{1+\epsilon}\simeq L_e(1-\epsilon).
\end{aligned}$$

### III.B — Mesure des variations d’inductance

### Q25
#### Solution

Pour une position pratiquement fixe pendant une période, les trois impédances sont en série. Avec les tensions de bobines en convention récepteur, le diviseur de tension donne, pour $k=1,2$,

$$\boxed{\underline u_k=\frac{j\omega L_k}{R+j\omega(L_1+L_2)}\,\underline e}.$$

### Q26
#### Solution

Le courant d’entrée de l’ALI est nul. Les deux $R_1$ donnent $v_+=u_1/2$ ; les deux $R_2$, reliées à $u_2$ et à $u_s$, donnent $v_-=(u_2+u_s)/2$. Le fonctionnement linéaire impose $v_+=v_-$, donc

$$\boxed{u_s=u_1-u_2}.$$

**Le gain différentiel est $K=1$**, sans qu’il soit nécessaire que $R_1=R_2$.

### Q27
#### Solution

La soustraction fait apparaître $L_1-L_2\simeq2L_e\epsilon$ au numérateur ; au dénominateur, $L_1+L_2\simeq2L_e$. Il vient

$$\boxed{T(j\omega)=\frac{\underline u_s}{\underline e}=T_0\frac{j\omega/\omega_0}{1+j\omega/\omega_0}}$$

avec $T_0=\Delta z/\delta$ et $\omega_0=R/(2L_e)$, au premier ordre en déplacement.

### Q28
#### Solution

Pour $T_0\ne0$, posons $x=\omega/\omega_0$ et $G_0=20\log_{10}|T_0|$. Le tracé asymptotique s’obtient en reliant les points suivants par des segments en abscisse logarithmique :

| $x$ | $0{,}01$ | $0{,}1$ | $1$ | $10$ | $100$ |
|---|---:|---:|---:|---:|---:|
| Gain asymptotique (dB) | $G_0-40$ | $G_0-20$ | $G_0$ | $G_0$ | $G_0$ |
| Phase asymptotique pour $T_0>0$ (degrés) | 90 | 90 | 45 | 0 | 0 |

La pente du gain est **$+20\,\mathrm{dB}$ par décade** jusqu’à $\omega_0$, puis nulle. Le gain réel à la cassure est $G_0-3{,}01\,\mathrm{dB}$. Pour $T_0<0$, ajouter $180^\circ$ à la phase, modulo $360^\circ$.

### Q29
#### Solution

Le module s’annule en continu et tend vers $|T_0|$ à haute fréquence : **c’est un filtre passe-haut du premier ordre** pour le signal d’excitation.

### Q30
#### Solution

**$\omega_0$ est la pulsation de coupure à $-3\,\mathrm{dB}$** relativement au plateau : $|T(j\omega_0)|=|T_0|/\sqrt2$. À cette pulsation, $2L_e\omega_0=R$.

### Q31
#### Solution

Il faut travailler **sur le plateau haute fréquence**, soit $f\gg f_0$ avec $f_0=R/(4\pi L_e)$. Alors $T(j\omega)\simeq\Delta z/\delta$, dans le domaine de validité du modèle des bobines.

### Q32
#### Solution

On trouve $\omega_0=6250\,\mathrm{rad\,s^{-1}}$, soit $f_0\simeq995\,\mathrm{Hz}$. À $4\,\mathrm{kHz}$, le rapport de module au plateau vaut

$$A_f=\frac{1}{\sqrt{1+(f_0/f)^2}}\simeq 0{,}970.$$

Au premier ordre en déplacement, le signal vaut $E(\Delta z/\delta)A_f\cos(\omega t+\varphi)$. **À environ 3 % près sur l’amplitude**, on obtient la forme demandée :

$$\boxed{u_s(t)\simeq E\frac{\Delta z}{\delta}\cos(\omega t+\varphi)}.$$

### Q33
#### Solution

En conservant le signe de $\Delta z$ dans le coefficient du cosinus, la phase est celle du facteur passe-haut :

$$\boxed{\varphi=\frac{\pi}{2}-\arctan(\omega/\omega_0)=\arctan(f_0/f)\simeq 0{,}244\,\mathrm{rad}\simeq 14^\circ}.$$

### III.C — Électronique de conditionnement

### Q34
#### Solution

La sortie vaut $s_m(t)=K_m e(t)u_s(t)$. Avec l’amplitude approchée de Q32, l’identité du produit de deux cosinus donne

$$\boxed{s_m(t)\simeq \frac{K_mE^2}{2}\frac{\Delta z}{\delta}\big[\cos\varphi+\cos(2\omega t+\varphi)\big]}.$$

Le spectre comporte une composante continue, **image signée de $z-\delta$**, et une sinusoïde à $2f=8\,\mathrm{kHz}$. Si l’on conserve le module exact, toute l’expression est à multiplier par $A_f$.

### Q35
#### Solution

Il faut un **filtre passe-bas de gain statique unité**, par exemple un circuit RC avec sortie aux bornes du condensateur. Sa fréquence de coupure $f_c=1/(2\pi R_F C_F)$ doit être très inférieure à $2f$ et, pour suivre la rame, grande devant les fréquences de déplacement à mesurer. On conserve ainsi la valeur moyenne sans conserver d’ondulation appréciable à $2f$.

### Q36
#### Solution

La sortie filtrée est nulle à l’équilibre. D’après son terme continu, la sensibilité en $\mathrm{V\,m^{-1}}$ est

$$\boxed{\frac{\Delta S_m}{\Delta z}\simeq \frac{K_mE^2}{2\delta}\cos\varphi}.$$

Avec le module exact du filtre de Q27, le membre de droite est multiplié par $A_f=\cos\varphi$.

### Q37
#### Solution

Pour une variation détectable de $10\,\mathrm{mV}$, la résolution relative, avec la convention de Q32, est

$$\boxed{\frac{|\Delta z|_{\min}}{\delta}\simeq\frac{2\times0{,}010\,\mathrm V}{K_m E^2\cos\varphi}\simeq5{,}7\times10^{-4}}.$$

Avec le module exact, on trouve $5{,}9\times10^{-4}$ : la résolution est d’environ **$0{,}06\,\%$ de l’entrefer**, soit près de $6\,\mathrm{\mu m}$ pour $\delta=10\,\mathrm{mm}$.

## Partie IV — Énergétique du Transrapid

### Q38
#### Solution

Sur voie horizontale, à vitesse constante $V=300/3{,}6\simeq83{,}3\,\mathrm{m\,s^{-1}}$ et sans vent, la puissance nécessaire pour vaincre la traînée est

$$P_a=\tfrac12\rho_a C_x S_a V^3,$$

où $S_a$ est la section aérodynamique. Pour chiffrer, prenons l’ordre de grandeur usuel $\rho_a=1{,}2\,\mathrm{kg\,m^{-3}}$, non spécifié par le sujet. On obtient **$0{,}92\,\mathrm{MW}$ pour le Transrapid** et **$1{,}46\,\mathrm{MW}$ pour le TGV**.

Le Transrapid n’a pas de résistance au roulement. Sa sustentation ne fournit pas de travail vertical en palier, mais ses bobines dissipent par effet Joule. À titre d’estimation, si elles utilisent le fil de cuivre de l’annexe 1, avec des spires de périmètre moyen $4\sqrt S$ autour de la section carrée de Q21, la résistance d’un bobinage vaut

$$R_b\simeq\rho\frac{4N\sqrt S}{\pi d^2/4}\simeq15\,\Omega.$$

Douze bobinages à $10\,\mathrm A$ dissipent alors environ $18\,\mathrm{kW}$. **Traînée et sustentation conduisent à environ $0{,}94\,\mathrm{MW}$**, à rendement de propulsion unité et hors auxiliaires.

Pour le TGV de masse $M_G=390\,\mathrm t$, l’application littérale de la loi tangentielle de l’annexe ajoute $\mu_{300}M_G gV$, où $\mu_{300}$ est à lire à 300 km/h pour l’état du rail choisi. D’où, dans ce modèle,

$$\boxed{P_{\rm TGV,mod}\simeq(1{,}46+318{,}5\,\mu_{300})\,\mathrm{MW}}.$$

Les courbes de la figure 7 ne sont pas lisibles dans l’extrait : on ne peut pas attribuer une valeur numérique à $\mu_{300}$. De plus, la légende désigne une **adhérence maximale**, qui borne l’effort transmissible sans glisser et n’est pas, physiquement, une résistance effective au roulement. Les $2\times8{,}8\,\mathrm{MW}$ nominaux des deux motrices ne sont pas la puissance consommée en croisière.

Le Transrapid supprime le contact et présente le plus petit produit $C_x S_a$. Cependant, rapportée aux places offertes, la seule puissance aérodynamique est proche pour les deux trains : environ $3{,}0$ et $2{,}9\,\mathrm{kW}$ par place respectivement. **L’avantage sur les efforts résistants ne suffit pas à établir une économie électrique par voyageur** : manquent notamment la résistance effective du TGV, les rendements et les consommations auxiliaires ; le Transrapid exige aussi une voie dédiée.

### Q39
#### Solution

Prenons la masse $M=190\,\mathrm t$ de l’annexe 2. Soit $P_b>0$ la puissance extraite par les freins. Le théorème de la puissance cinétique, avec $\dot v=v\,dv/dx$, donne

$$Mv^2\frac{dv}{dx}=-P_b.$$

L’intégration donne $v^3(x)=v_0^3-3P_bx/M$. L’arrêt a lieu à $d_b=3{,}6\,\mathrm{km}$, d’où

$$\boxed{P_b=\frac{M v_0^3}{3d_b}\simeq 10{,}2\,\mathrm{MW}}.$$

La puissance exercée sur la rame est négative ; la loi de vitesse est $v(x)=v_0(1-x/d_b)^{1/3}$.

### Q40
#### Solution

À puissance extraite constante, l’énergie cinétique décroît linéairement en temps. Ainsi $v(t)=v_0\sqrt{1-t/t_b}$, avec $t_b=Mv_0^2/(2P_b)\simeq65\,\mathrm s$. Posons $k=\rho_a C_x S_a/2$. La traînée exerce sur la rame la puissance $-kv^3$. Sa moyenne **temporelle** est

$$\begin{aligned}
\langle P_{\rm traînée}\rangle
&=-kv_0^3\int_0^1(1-u)^{3/2}\,du\\
&=-\frac25 kv_0^3 .
\end{aligned}$$

Avec la densité d’air retenue en Q38, **$\langle P_{\rm traînée}\rangle\simeq-0{,}37\,\mathrm{MW}$**, soit environ **$3{,}6\,\%$** de la puissance de freinage en valeur absolue.

### Q41
#### Solution

Le rapport des puissances résistantes est maximal au début, à $0{,}92/10{,}2\simeq9\,\%$, puis décroît jusqu’à zéro. **Négliger la traînée est raisonnable pour une estimation, non pour un dimensionnement précis** : elle contribue au freinage, surtout au début. Par ailleurs, une puissance de freinage constante jusqu’à l’arrêt impliquerait une force $P_b/v$ divergente ; ce modèle cesse nécessairement d’être réaliste à très basse vitesse.

## Bilan

Un champ intense est limité dans le cuivre par la dissipation Joule. Pour le Transrapid, les deux entrefers gouvernent l’inductance et conduisent à une attraction en $i^2/z^2$ : l’équilibre existe, mais nécessite une régulation. Le capteur différentiel en fournit la mesure signée. À 300 km/h, le modèle donne près du mégawatt pour la seule traînée du Transrapid et une dizaine de mégawatts pour son freinage.
