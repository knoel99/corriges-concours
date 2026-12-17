# Centrale-Supélec TSI — Physique-chimie 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 h, calculatrices autorisées. Ses cinq parties indépendantes étudient un centre aquatique : récupération de chaleur sur les eaux usées, isolation d’un bassin extérieur, thermostat électronique, mouvement sur un toboggan et traitement de l’eau par électrolyse. On suit les questions numérotées Q1 à Q52. Les résultats qui nécessitent une lecture graphique non conservée dans l’extraction sont distingués des résultats calculables.

## Partie I — Utiliser une source d’énergie gratuite

**I.A — Étude d’une pompe à chaleur idéale**

### Q1
#### Solution

Pour le fluide, les échanges reçus sont positifs. Il prélève de la chaleur à la source froide, cède de la chaleur à la source chaude et reçoit du travail du compresseur : **$Q_f>0$, $Q_c<0$, $W>0$**. L’effet utile est la chaleur livrée à la source chaude :

$$\boxed{\eta=\frac{-Q_c}{W}}$$

### Q2
#### Solution

Le fluide retrouve son état initial après un cycle. Le premier principe et l’égalité de Clausius pour le cycle réversible donnent respectivement

$$\begin{aligned}
W+Q_f+Q_c&=0,\\
\frac{Q_f}{T_f}+\frac{Q_c}{T_c}&=0.
\end{aligned}$$

En éliminant $Q_f$, on obtient le COP de Carnot, avec des températures absolues :

$$\boxed{\eta=\frac{T_c}{T_c-T_f}}$$

C’est le COP maximal entre ces deux sources.

### Q3
#### Solution

La température chaude est $317{,}15\ \mathrm K$ et l’écart est $31\ \mathrm K$. Ainsi **$\eta\simeq 10{,}2$**. Pour un joule de travail, environ $10{,}2\ \mathrm J$ sont livrés à la source chaude, dont $9{,}2\ \mathrm J$ prélevés à la source froide. Ce COP n’est pas un rendement de conversion du travail en chaleur.

**I.B — Étude de la pompe à chaleur du centre aquatique**

### Q4
#### Solution

Soit $\Omega$ le volume de contrôle fixe, entre les sections d’entrée $e$ et de sortie $s$. On suit aussi un système fermé, figuré entre crochets :

```text
sens de l’écoulement →       e                       s
volume ouvert fixe           |---------- Ω ----------|
système fermé à t   [lame e  |---------- Ω ----------]
système fermé à t+dt         [---------- Ω ----------| lame s]
```

En régime stationnaire, les lames entrante et sortante ont la même masse $\mathrm dm=D_m\,\mathrm dt$. À chaque section $j$, on note $p_j$ la pression, $\nu_j=1/\rho_j$ le volume massique, $u_j$ l’énergie interne massique, $v_j$ la vitesse et $z_j$ l’altitude. L’énergie massique totale est $\epsilon_j=u_j+v_j^2/2+gz_j$.

Le contenu énergétique de $\Omega$ étant stationnaire, la variation d’énergie du système fermé est $\mathrm dm(\epsilon_s-\epsilon_e)$. Le travail de pression **d’admission** est $+p_e\nu_e\,\mathrm dm$ ; celui **de refoulement** est $-p_s\nu_s\,\mathrm dm$. Avec $q$ la chaleur et $w_u$ le travail autre que celui de ces pressions, reçus par unité de masse, le premier principe donne

$$\epsilon_s-\epsilon_e=q+w_u+p_e\nu_e-p_s\nu_s.$$

En introduisant l’enthalpie massique $h=u+p\nu$ :

$$\boxed{h_s-h_e+\frac{v_s^2-v_e^2}{2}+g(z_s-z_e)=q+w_u}$$

### Q5
#### Solution

- **$1\to2$ : compression** supposée adiabatique et réversible, donc isentropique ; la pression et l’enthalpie augmentent.
- **$2\to5$ : rejet de chaleur à haute pression**, supposée constante : refroidissement de la vapeur surchauffée jusqu’en 3, liquéfaction de 3 à 4, puis sous-refroidissement du liquide jusqu’en 5.
- **$5\to6$ : détente isenthalpique**. Le détendeur est calorifugé, sans travail utile ; Q4 donne $h_6=h_5$. Une telle détente avec chute de pression est irréversible, malgré la qualification globale de « réversible » dans l’énoncé.
- **$6\to1$ : apport de chaleur à basse pression**, supposée constante : fin de la vaporisation jusqu’en 7, puis surchauffe jusqu’en 1. Les changements de phase du corps pur à pression fixée sont isothermes, pas les étapes de surchauffe ou de sous-refroidissement.

### Q6
#### Solution

La **surchauffe $7\to1$** assure une marge par rapport à la saturation : le compresseur aspire de la vapeur et non des gouttelettes de liquide susceptibles de l’endommager.

### Q7
#### Solution

Le **sous-refroidissement $4\to5$** garantit une alimentation du détendeur en liquide. Il diminue $h_5$, donc $h_6$ ; à basse pression fixée, moins de liquide s’est vaporisé à l’issue de la détente. L’effet frigorifique massique $h_1-h_6$ augmente à état 1 fixé.

### Q8
#### Solution

L’évaporateur ne fournit aucun travail. Son bilan de puissance donne $\dot Q_f=D_m(h_1-h_6)$, d’où

$$\boxed{D_m=\frac{\dot Q_f}{h_1-h_6}}$$

Avec les enthalpies en $\mathrm{kJ\,kg^{-1}}$, le débit de R134a en $\mathrm{kg\,s^{-1}}$ vaut $60/(h_1-h_5)$. Les abscisses enthalpiques de la page 3 ne sont pas lisibles : la valeur numérique ne peut pas être fixée.

### Q9
#### Solution

La puissance livrée par le condenseur est $D_m(h_2-h_5)$ et la puissance théorique absorbée par le compresseur est $D_m(h_2-h_1)$. Ainsi

$$\boxed{\eta_{\mathrm{th}}=\frac{h_2-h_5}{h_2-h_1}}$$

C’est le COP du cycle frigorifique modélisé, non celui de Carnot. Son évaluation numérique exige les enthalpies du diagramme manquant.

### Q10
#### Solution

Pour une PAC échangeant uniquement avec les deux sources et recevant $P$, la puissance chaude utile vaut $\dot Q_f+P$, soit $79\ \mathrm{kW}$ pour le prélèvement annoncé de $60\ \mathrm{kW}$. Alors

$$\boxed{\eta_{\mathrm{réel}}=1+\frac{\dot Q_f}{P}\simeq 4{,}16}$$

Cette valeur est inférieure à celle de Carnot. Le calcul de Q9 idéalise notamment la compression ; une puissance absorbée plus grande pour le même prélèvement froid réduit le COP. L’écart numérique avec Q9 n’est pas accessible sans le diagramme.

**I.C — Dimensionnement simplifié de l’échangeur du collecteur**

**I.C.1 — Détermination de $T(x)$ dans un module**

### Q11
#### Solution

Sur une longueur développée $\mathrm dx$, la puissance reçue vaut $\alpha(T_e-T)\,\mathrm dx$. Elle est égale à l’augmentation du flux d’enthalpie de l’eau, soit

$$\boxed{D_{m0}c_e\frac{\mathrm dT}{\mathrm dx}=\alpha(T_e-T)}$$

### Q12
#### Solution

L’écart $T-T_e$ satisfait une équation homogène du premier ordre. En imposant $T(0)=T_i$, on trouve

$$\boxed{T(x)=T_e+(T_i-T_e)\exp(-x/l_c)}$$

avec **$A=T_i-T_e$** et **$l_c=D_{m0}c_e/\alpha$**.

### Q13
#### Solution

**$l_c$ est la longueur de relaxation thermique** : après un parcours $l_c$, l’écart à la température des eaux usées est divisé par $\exp(1)$. Le fluide a réalisé environ $63\,\%$ de son réchauffement asymptotique.

**I.C.2 — Détermination de la longueur totale $L$ de l’échangeur**

### Q14
#### Solution

L’évaporateur n’échange pas avec l’extérieur : la chaleur gagnée par le frigorigène est perdue par l’eau du circuit 1. Ainsi

$$\boxed{D_{m1}=\frac{\dot Q_f}{c_e(T_{E1}-T_{S1})}}$$

Pour une chute de température de $2{,}0\ \mathrm K$ et une puissance de $60\,000\ \mathrm W$, **$D_{m1}\simeq 7{,}18\ \mathrm{kg\,s^{-1}}$**.

### Q15
#### Solution

Les débits des $N_m$ branches identiques en parallèle s’additionnent :

$$\boxed{D_{m0}=\frac{D_{m1}}{N_m}\simeq 0{,}159\ \mathrm{kg\,s^{-1}}}$$

### Q16
#### Solution

À la sortie d’un module, $x=4L_0$ puisque le fluide effectue quatre passages. Q12 donne

$$\frac{T_e-T_f}{T_e-T_i}=\exp(-4L_0/l_c).$$

Les longueurs posées s’ajoutent, soit $L=N_mL_0$. Par conséquent,

$$\boxed{L=\frac{N_m l_c}{4}\ln\!\left(\frac{T_e-T_i}{T_e-T_f}\right)}$$

### Q17
#### Solution

On trouve $l_c\simeq4{,}66\ \mathrm m$. Le rapport des écarts de température vaut $3{,}5/0{,}5=7$. La longueur posée par module est donc $L_0\simeq2{,}27\ \mathrm m$, soit

$$\boxed{L\simeq 102\ \mathrm m}$$

Il faut de l’ordre d’une centaine de mètres de collecteur dans le modèle continu. Un assemblage réel par tronçons entiers de $1\ \mathrm m$ impose d’adapter ce dimensionnement.

### Q18
#### Solution

Un module unique ferait parcourir au **débit total** une conduite beaucoup plus longue. À section de passage inchangée, la vitesse et les pertes de charge seraient plus élevées. Le parallèle réduit la pression à fournir et la puissance de pompage, même si la longueur totale d’échange calculée est inchangée.

## Partie II — Éviter les pertes

### Q19
#### Solution

Pour une plaque plane homogène en régime permanent, la puissance de conduction est $\lambda S\Delta T/e$. La résistance thermique de la couverture est donc

$$\boxed{R_{\mathrm{couv}}=\frac{e}{\lambda S}}$$

Pour $S=1\,000\ \mathrm{m^2}$, elle vaut $5{,}56\times10^{-4}\ \mathrm{K\,W^{-1}}$.

### Q20
#### Solution

La loi de Newton donne $P=hS(T_{\mathrm{surface}}-T_a)$, d’où

$$\boxed{R_{\mathrm{conv}}=\frac{1}{hS}}$$

La loi locale de l’énoncé impose pour $h$ l’unité $\mathrm{W\,m^{-2}\,K^{-1}}$. Avec $h=50$ dans cette unité, $R_{\mathrm{conv}}=2{,}0\times10^{-5}\ \mathrm{K\,W^{-1}}$.

### Q21
#### Solution

On retient 50 semaines chauffées et on exclut les deux semaines de vidange. Le bassin est ouvert $5\times14+2\times10=90\ \mathrm h$ par semaine : **$t_o=4\,500\ \mathrm h$ ouvert et $t_n=3\,900\ \mathrm h$ fermé** sur l’année de fonctionnement.

À découvert, la convection représente $1-0{,}40-0{,}30=0{,}30$ des pertes. Sous couverture, on néglige l’évaporation et le rayonnement ; conduction dans la couverture et convection sur sa face externe sont en série. Avec $T_a=11{,}8\,^\circ\mathrm C$ comme température représentative des deux plages :

$$\begin{aligned}
P_{\mathrm{nu}}&=\frac{hS(27-11{,}8)}{0{,}30}\simeq 2{,}53\ \mathrm{MW},\\
P_{\mathrm{couvert}}&=\frac{27-11{,}8}{R_{\mathrm{couv}}+R_{\mathrm{conv}}}\simeq 26{,}4\ \mathrm{kW}.
\end{aligned}$$

| Configuration | Pertes annuelles de surface | Estimation |
|---|---|---:|
| Sans couverture | $P_{\mathrm{nu}}(t_o+t_n)$ | $21{,}28\ \mathrm{GWh}$ |
| Couverture après fermeture | $P_{\mathrm{nu}}t_o+P_{\mathrm{couvert}}t_n$ | $11{,}50\ \mathrm{GWh}$ |

**Gain : $9{,}78\ \mathrm{GWh}$ par an, soit environ $46\,\%$ des pertes de surface.** C’est un peu plus que les 15 à 40 % annoncés. Les pertes de surface ne sont pas toute la consommation de chauffage ; le vent, l’efficacité de la couverture et les températures aux heures de fermeture ne sont pas constants. La minimale moyenne de $7{,}4\,^\circ\mathrm C$ n’est pas la moyenne de ces heures.

## Partie III — Réguler la température de l’air

**III.A — Étude du capteur de température**

### Q22
#### Solution

Le pont diviseur est alimenté par $V_0$, la tension étant prise aux bornes de $R_0$. L’entrée idéale du bloc 2 ne prélève pas de courant :

$$\boxed{v_1(T)=V_0\frac{R_0}{R(T)+R_0}}$$

La CTN ayant une résistance décroissante, $v_1$ croît avec $T$.

### Q23
#### Solution

On calcule les neuf tensions par Q22 avec $R_0=330\ \Omega$, puis on ajuste $v_1=a+bT$ par moindres carrés :

$$\begin{aligned}
b&=\frac{\sum_i(T_i-\bar T)(v_{1i}-\bar v_1)}{\sum_i(T_i-\bar T)^2},\\
a&=\bar v_1-b\bar T.
\end{aligned}$$

Pour $T$ en degrés Celsius, **$a\simeq2{,}6594\ \mathrm V$ et $b\simeq0{,}09295\ \mathrm{V\,^\circ C^{-1}}$**. Le coefficient de détermination vaut environ $0{,}9996$ et l’écart maximal aux points du tableau est de $0{,}047\ \mathrm V$. L’approximation affine est bonne à l’échelle de la plage mesurée, sans être exacte.

**III.B — Étude du bloc 2**

### Q24
#### Solution

Posons $\beta=R_1/(R_1+R_2)$. Pour $E=0$, le diviseur de réaction donne $v_+=\beta v_s$ et $v_-=v_e$. La réaction de la sortie sur l’entrée non inverseuse est positive : une élévation de sortie accroît l’écart $v_+-v_-$ et amplifie cette élévation. Le régime linéaire intermédiaire n’est pas stable.

- Depuis $v_s=+V_{\mathrm{sat}}$, cet état est cohérent tant que $v_e<\beta V_{\mathrm{sat}}$. En montée, il bascule au niveau bas au seuil $V_H=\beta V_{\mathrm{sat}}$.
- Depuis $v_s=-V_{\mathrm{sat}}$, cet état est cohérent tant que $v_e>-\beta V_{\mathrm{sat}}$. En descente, il bascule au niveau haut au seuil $V_L=-\beta V_{\mathrm{sat}}$.

```text
v_s
+Vsat  ──────────┬─────→──────┐
                 ↑            ↓
−Vsat            └─────←──────┴────────
                 V_L          V_H       v_e →
```

**Entre les deux seuils, la sortie conserve son état antérieur.**

### Q25
#### Solution

C’est un **comparateur inverseur à hystérésis** (déclencheur de Schmitt inverseur).

### Q26
#### Solution

Pour $E$ fixé, la loi des nœuds sur l’entrée non inverseuse donne

$$v_+=(1-\beta)E+\beta v_s.$$

En posant $m=(1-\beta)E$, la branche haute persiste en montée jusqu’à $v_e=m+\beta V_{\mathrm{sat}}$, puis la sortie descend. La branche basse persiste en descente jusqu’à $v_e=m-\beta V_{\mathrm{sat}}$, puis la sortie monte. **Le tracé de Q24 est translaté horizontalement de $m$**, sans modification des niveaux de sortie.

### Q27
#### Solution

Les abscisses de basculement sont

$$\begin{aligned}
V_H&=\frac{R_2 E+R_1 V_{\mathrm{sat}}}{R_1+R_2},\\
V_L&=\frac{R_2 E-R_1 V_{\mathrm{sat}}}{R_1+R_2}.
\end{aligned}$$

Le **centre** est $m=R_2E/(R_1+R_2)$ et la **largeur** est $V_H-V_L=2R_1V_{\mathrm{sat}}/(R_1+R_2)$. Les ordonnées de saturation sont $\pm15\ \mathrm V$.

**III.C — Étude du dispositif complet**

### Q28
#### Solution

Les deux seuils de tension ont un écart constant et leur centre est affine en $T_c$ puisque $E(T_c)$ l’est. Avec $v_e=v_1(T)=a+bT$, ils peuvent correspondre, pour toute consigne, à **$T_c-\Delta T$ et $T_c+\Delta T$ avec $\Delta T$ constant**. Une sensibilité du capteur dépendant de $T$ convertirait en général une même bande de tension en bandes de température différentes.

### Q29
#### Solution

Comme $b>0$, le seuil haut correspond à l’arrêt du chauffage en montée. La demi-largeur du cycle doit vérifier $\beta V_{\mathrm{sat}}=b\Delta T$. On obtient

$$\boxed{R_2=R_1\left(\frac{V_{\mathrm{sat}}}{b\Delta T}-1\right)}$$

### Q30
#### Solution

Le centre doit vérifier $(1-\beta)E(T_c)=a+bT_c$. L’identification des termes constants avec $\beta=b\Delta T/V_{\mathrm{sat}}$ donne

$$\boxed{\alpha_0=\frac{a V_{\mathrm{sat}}}{V_{\mathrm{sat}}-b\Delta T}}$$

### Q31
#### Solution

L’identification des coefficients de $T_c$ donne $(1-\beta)\alpha=b$, soit

$$\boxed{\alpha=\frac{b V_{\mathrm{sat}}}{V_{\mathrm{sat}}-b\Delta T}}$$

### Q32
#### Solution

Pour $R_1=100\ \Omega$, $\Delta T=0{,}2\,^\circ\mathrm C$ et $V_{\mathrm{sat}}=15\ \mathrm V$, les résultats de Q29 à Q31 donnent :

$$\begin{aligned}
R_2&\simeq80{,}6\ \mathrm{k\Omega},\\
\alpha_0&\simeq2{,}663\ \mathrm V,\\
\alpha&\simeq0{,}0931\ \mathrm{V\,^\circ C^{-1}}.
\end{aligned}$$

**$R_2\gg R_1$** : une faible fraction de la sortie suffit à créer la demi-bande de $18{,}6\ \mathrm{mV}$. Ainsi $\alpha_0$ et $\alpha$ sont très proches de $a$ et $b$. Le centrage réel à $0{,}2\,^\circ\mathrm C$ près n’est pas garanti par la seule régression.

## Partie IV — Des toboggans sous contrôle

### Q33
#### Solution

Dans la version numérotée, l’axe $z$ est descendant, avec origine au départ. Après $n$ tours, $\theta=2\pi n$ et $z=h$. Ainsi

$$\boxed{\alpha=\frac{h}{2\pi n}\simeq+0{,}28\ \mathrm{m\,rad^{-1}}}$$

Avec un axe ascendant, le coefficient de la variation d’altitude aurait le signe opposé.

### Q34
#### Solution

La réaction normale ne travaille pas ; les frottements sont négligés. La perte d’énergie potentielle $mgh$ est égale à l’énergie cinétique finale, puisque le départ se fait sans vitesse :

$$\boxed{v_f=\sqrt{2gh}\simeq8{,}9\ \mathrm{m\,s^{-1}}}$$

### Q35
#### Solution

La longueur de l’hélice parcourue est $\ell=\sqrt{(2\pi nR)^2+h^2}\simeq29{,}2\ \mathrm m$. La pente est constante, donc l’accélération tangentielle $gh/\ell$ est constante. La vitesse moyenne sur le trajet depuis le repos est $v_f/2$. La durée de descente est $2\ell/v_f\simeq6{,}6\ \mathrm s$. Avec la marge imposée :

$$\boxed{t_f=\frac{2\ell}{v_f}+t_m\simeq11{,}6\ \mathrm s}$$

## Partie V — Une eau traitée par électrolyse

**V.A — Étude du réseau cristallin NaCl**

### Q36
#### Solution

Le paramètre $a$ est la longueur de l’arête de la maille cubique conventionnelle. Le plus proche voisin d’un chlorure de sommet est un sodium au milieu d’une arête. Dans le modèle d’ions en contact, $a/2=R_++R_-$ :

$$\boxed{a=2(R_++R_-)=556\ \mathrm{pm}}$$

### Q37
#### Solution

Il y a $8/8+6/2=4$ chlorures et $1+12/4=4$ ions sodium par maille. Sa masse est $4(M_{\mathrm{Na}}+M_{\mathrm{Cl}})/N_A$, pour un volume $a^3$. Ainsi

$$\boxed{\rho=\frac{4(M_{\mathrm{Na}}+M_{\mathrm{Cl}})}{N_Aa^3}\simeq2{,}26\times10^3\ \mathrm{kg\,m^{-3}}}$$

La densité est de l’ordre de $2{,}3$, cohérente pour un solide ionique compact, plus dense que l’eau.

**V.B — Exploitation du diagramme $E$–pH du chlore**

### Q38
#### Solution

Le nombre d’oxydation du chlore est $-\mathrm I$ dans $\mathrm{Cl^-}$, $0$ dans $\mathrm{Cl_2}$ et $+\mathrm I$ dans $\mathrm{HClO}$ et $\mathrm{ClO^-}$. Le domaine de bas potentiel est celui du réducteur. Le dichlore occupe le domaine intermédiaire en milieu acide. Entre les deux formes les plus oxydées, l’acide prédomine aux pH les plus bas. D’où **$A=\mathrm{Cl^-}$, $B=\mathrm{Cl_2(aq)}$, $C=\mathrm{HClO}$ et $D=\mathrm{ClO^-}$**.

### Q39
#### Solution

À la frontière $C/D$, les concentrations de $\mathrm{HClO}$ et $\mathrm{ClO^-}$ sont égales. La relation acido-basique donne

$$\boxed{pK_a=\mathrm{pH}_{C/D}}$$

Il faut lire l’abscisse de la verticale séparant $C$ et $D$. Sa position n’est pas conservée dans le texte extrait ; les positions des lettres ne donnent pas la valeur du $pK_a$.

### Q40
#### Solution

On note $k=RT\ln(10)/F$, soit environ $0{,}0592\ \mathrm V$ à $25\,^\circ\mathrm C$, température usuelle de calcul. Pour $\mathrm{Cl_2(aq)}+2e^-\rightleftharpoons2\mathrm{Cl^-}$, la frontière vérifie

$$E_{B/A}=E^\circ_{B/A}+\frac{k}{2}\log_{10}\!\frac{a_{\mathrm{Cl_2}}}{a_{\mathrm{Cl^-}}^2}.$$

L’égalité en **élément chlore** impose $[\mathrm{Cl^-}]=c/2$ et $[\mathrm{Cl_2}]=c/4$. Avec les activités assimilées aux concentrations divisées par $c^\circ=1\ \mathrm{mol\,L^{-1}}$, le quotient vaut $c^\circ/c=10$. Il faut donc **retrancher $k/2$ à l’ordonnée du segment horizontal $B/A$**.

Les cotes isolées de la figure permettent une reconstruction si $1{,}56\ \mathrm V$ repère $C/B$ à pH nul et $2{,}17$ le pH du point triple $A,B,C$. En effet, la réduction de deux $\mathrm{HClO}$ en un $\mathrm{Cl_2}$ consomme deux $\mathrm{H^+}$ et deux électrons : la pente $C/B$ est $-k$. Sous cette identification :

$$\begin{aligned}
E_{B/A}&\simeq1{,}56-k\times2{,}17\simeq1{,}43\ \mathrm V,\\
E^\circ_{B/A}&\simeq\boxed{1{,}40\ \mathrm V}.
\end{aligned}$$

### Q41
#### Solution

La demi-équation dans le sens de la réduction est

$$\boxed{\mathrm{HClO}+\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{Cl^-}+\mathrm{H_2O}}$$

### Q42
#### Solution

Sur la frontière $C/A$, $[\mathrm{HClO}]=[\mathrm{Cl^-}]$. La loi de Nernst appliquée à Q41 devient

$$E_{C/A}=E^\circ_{C/A}-\frac{k}{2}\,\mathrm{pH}.$$

**Pente : $-k/2\simeq-0{,}0296\ \mathrm V$ par unité de pH.** Sur l’original, on doit retrouver une baisse d’environ $0{,}12\ \mathrm V$ pour quatre unités de pH sur ce segment. Les traits manquent pour une mesure indépendante sur l’extrait.

### Q43
#### Solution

On prolonge la droite $C/A$ jusqu’à pH nul, ou on utilise son passage par le point triple :

$$\boxed{E^\circ_{C/A}=E_{B/A}+\frac{k}{2}\,\mathrm{pH}_{\mathrm{triple}}}$$

Avec la reconstruction de Q40, **$E^\circ_{C/A}\simeq1{,}50\ \mathrm V$**.

**V.B.2 — Diagramme de l’eau**

### Q44
#### Solution

La réduction est $\mathrm{O_2}+4\mathrm{H^+}+4e^-\rightleftharpoons2\mathrm{H_2O}$. L’activité de l’eau liquide vaut 1 et la pression de dioxygène est la pression standard. La frontière, en volts à $25\,^\circ\mathrm C$, est

$$\boxed{E_{\mathrm{O_2/H_2O}}=1{,}23-0{,}0592\,\mathrm{pH}}$$

### Q45
#### Solution

Pour $2\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2}$ à $p_{\mathrm{H_2}}=1\ \mathrm{bar}$, le potentiel standard étant nul :

$$\boxed{E_{\mathrm{H_2O/H_2}}=-0{,}0592\,\mathrm{pH}}$$

### Q46
#### Solution

Pour superposer les droites au diagramme du chlore, relier les points suivants, en prolongeant l’axe des potentiels sous zéro :

| Droite | $E$ à pH 0 | $E$ à pH 14 |
|---|---:|---:|
| $\mathrm{O_2/H_2O}$ | $1{,}23\ \mathrm V$ | $0{,}40\ \mathrm V$ |
| $\mathrm{H_2O/H_2}$ | $0\ \mathrm V$ | $-0{,}83\ \mathrm V$ |

Le domaine de l’eau est compris entre ces parallèles, celui de $\mathrm{O_2}$ au-dessus et celui de $\mathrm{H_2}$ au-dessous. **Le domaine de stabilité de l’eau se trouve dans celui de $\mathrm{Cl^-}$.** Les formes oxydées du chlore peuvent thermodynamiquement oxyder l’eau. À l’anode, la formation de dioxygène est donc une concurrente thermodynamiquement favorisée ; le diagramme ne fixe pas les vitesses ni les surtensions.

**V.C — Étude de la cellule d’électrolyse**

### Q47
#### Solution

**Anode, oxydation :**

$$2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(aq)}+2e^-.$$

**Cathode, réduction :**

$$2\mathrm{H_2O}+2e^-\longrightarrow\mathrm{H_2(g)}+2\mathrm{OH^-}.$$

### Q48
#### Solution

L’hydrolyse du dichlore donne du chlorure et de l’acide hypochloreux ; en tenant compte du couple $\mathrm{HClO/ClO^-}$, le bilan demandé peut s’écrire

$$\boxed{\mathrm{Cl_2(aq)}+\mathrm{H_2O}\rightleftharpoons\mathrm{Cl^-}+\mathrm{ClO^-}+2\mathrm{H^+}}$$

Écriture équivalente : $\mathrm{Cl_2(aq)}+2\mathrm{OH^-}\rightleftharpoons\mathrm{Cl^-}+\mathrm{ClO^-}+\mathrm{H_2O}$.

### Q49
#### Solution

C’est une **dismutation** : le chlore au nombre d’oxydation $0$ est à la fois réduit en chlorure ($-\mathrm I$) et oxydé en hypochlorite ($+\mathrm I$).

### Q50
#### Solution

La concentration massique $5\ \mathrm{g\,L^{-1}}$ équivaut à $5\ \mathrm{kg\,m^{-3}}$. La masse à acheter pour $150\ \mathrm{m^3}$ initialement non salés est

$$\boxed{m_s=c_sV_0=750\ \mathrm{kg}}$$

### Q51
#### Solution

La production d’une mole de dichlore correspond à deux moles d’électrons. Pour un rendement faradique unité et $M_{\mathrm{Cl_2}}=71{,}0\ \mathrm{g\,mol^{-1}}$, on obtient, en convertissant la production horaire en $\mathrm{g\,s^{-1}}$ :

$$\boxed{i=2F\,\frac{26}{3\,600\,M_{\mathrm{Cl_2}}}\simeq19{,}6\ \mathrm A}$$

### Q52
#### Solution

La puissance électrique absorbée par la cellule est

$$\boxed{P=Ui\simeq1{,}47\times10^2\ \mathrm W\simeq0{,}15\ \mathrm{kW}}$$

Le courant est important mais la tension est faible : la puissance de la cellule reste modeste. Elle ne comprend pas la filtration ou le chauffage du bassin.

## Bilan

Le COP est de $10{,}2$ pour la PAC réversible entre les deux sources données, contre environ $4{,}2$ dans le bilan avec puissance mesurée. L’échangeur requiert environ $10^2\ \mathrm m$ de collecteur. L’estimation des pertes de surface donne un gain annuel d’environ $46\,\%$ avec couverture nocturne. La régulation repose sur deux seuils distincts ; le calcul du feu repose sur la durée du trajet et non sur la seule vitesse finale. Dans la cellule, le facteur deux entre moles d’électrons et moles de dichlore conduit à une puissance d’environ $150\ \mathrm W$.
