# Centrale-Supélec PSI — Physique-chimie 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 4 heures avec calculatrice, comporte 45 questions sur le vol d’un A320 : équilibre de l’avion, fonctionnement d’un turboréacteur à double flux, formation des oxydes d’azote et propriétés d’un alliage de fuselage. Dans l’extrait fourni, plusieurs graphiques conservent leurs graduations mais pas leurs courbes. Les résultats qui dépendent de ces lectures sont distingués des applications numériques déterminées par le texte.

## Partie I — L’Airbus A320 en vol

### I.A – Éléments de description d’une aile

### Q1
#### Solution

Pour une aile, posons $q=\rho v_0^2/2$. Au centre de poussée, pour l’incidence positive représentée :

```text
                         y ↑
                           ↑ Ry    ↗ R
       extrados       _____│_____ /
vent relatif →      (      •──────────→ Rx     → x
       intrados       `----------> bord de fuite
```

La traînée est **dans le sens du vent relatif**, la portance lui est perpendiculaire. La diagonale du parallélogramme des forces est

$$\boxed{\vec R=qS C_x\,\vec e_x+qS C_y\,\vec e_y}$$

### Q2
#### Solution

Notons $A=2S\simeq 2\times12\times3=72\ \mathrm{m^2}$ la surface des **deux** ailes. En croisière horizontale à assiette nulle, l’incidence est le calage $\beta=3^\circ$. La vitesse étant constante, le poids est compensé par la portance et la poussée totale par la traînée :

$$\boxed{mg=\tfrac12\rho A v_0^2 C_y(\beta)}$$

$$\boxed{F=\tfrac12\rho A v_0^2 C_x(\beta)}$$

### Q3
#### Solution

Avec la masse volumique fournie, on obtient, en unités SI,

$$\boxed{v_0=\sqrt{\frac{2mg}{\rho A C_y(3^\circ)}}\simeq\frac{116{,}7}{\sqrt{C_y(3^\circ)}}\ \mathrm{m\,s^{-1}}}$$

$$\boxed{F=mg\,\frac{C_x(3^\circ)}{C_y(3^\circ)}\simeq 588\,\frac{C_x(3^\circ)}{C_y(3^\circ)}\ \mathrm{kN}}$$

Il faut lire les deux ordonnées à $3^\circ$ sur la figure 2. Les graduations seules de l’extrait ne déterminent pas ces deux nombres.

### I.B – Rôle des ailes

### Q4
#### Solution

Bernoulli donne $P_t-P_0=q>0$, donc $P=P_0+qK_p$. Aux incidences positives étudiées, la pression est, sur l’essentiel du profil, plus faible à l’extrados qu’à l’intrados. La pression de l’intrados pousse l’aile vers le haut, celle de l’extrados vers le bas. **L’intégrale de la différence de pression sur la surface projetée donne une portance positive.** Pour le profil symétrique, inverser l’incidence inverse le sens de la portance.

### Q5
#### Solution

À incidence nulle, le profil et l’écoulement sont symétriques par rapport à la corde. Aux points symétriques, les $K_p$ sont égaux et les normales ont des composantes verticales opposées. Ces composantes des forces se compensent deux à deux : **$C_y(0)=0$.**

### Q6
#### Solution

En trajectoire horizontale, notons $\theta=\alpha-\beta$ l’assiette, positive à cabrer. Si $D=qAC_x$ et $L=qAC_y$, les projections de l’équilibre sont

$$\begin{aligned}
F\cos\theta &= D,\\
L+F\sin\theta &= mg.
\end{aligned}$$

La condition à satisfaire est donc $mg=qA C_{\mathrm{eff}}(\alpha)$, où

$$C_{\mathrm{eff}}(\alpha)=C_y(\alpha)+C_x(\alpha)\tan(\alpha-\beta).$$

Sur la plage d’incidences de vol étudiée, ce coefficient est borné. En première approximation, on néglige la composante verticale de la poussée : c’est alors le maximum de $C_y$ qui importe. **À vitesse trop faible, même l’incidence de portance maximale ne permet plus l’équilibre.** Augmenter encore l’incidence au-delà du décrochage ne rétablit pas la portance requise.

### Q7
#### Solution

À surface fixée, le minimum de vitesse correspond au maximum du coefficient de soutien vertical :

$$\boxed{v_{\min}=\sqrt{\frac{2mg}{\rho A\max_\alpha C_{\mathrm{eff}}(\alpha)}}}$$

Lorsque $F\sin\theta$ est négligeable devant $mg$, l’expression usuelle est

$$\boxed{v_{\min}\simeq\sqrt{\frac{2mg}{\rho A C_{y,\max}}}}$$

### Q8
#### Solution

Dans l’approximation usuelle, **l’incidence cherchée est l’abscisse du pic de $C_y$**, juste avant la chute de portance. Plus précisément, il faut maximiser $C_{\mathrm{eff}}$ à l’aide des deux courbes de la figure 2. L’abscisse du pic n’est pas lisible dans l’extrait.

### Q9
#### Solution

Avec les données du sujet,

$$\boxed{v_{\min}\simeq\frac{420}{\sqrt{C_{y,\max}}}\ \mathrm{km\,h^{-1}}}$$

Dans l’expression exacte, on remplace $C_{y,\max}$ par $\max C_{\mathrm{eff}}$. L’ordonnée du pic manque. On peut toutefois borner l’effet : pour des courbes contenues dans le cadre gradué de la figure 2, $C_{\mathrm{eff}}\lesssim 2+0{,}20\tan(27^\circ)\simeq 2{,}10$. Cela donne **une borne inférieure d’environ $290\ \mathrm{km\,h^{-1}}$** pour l’aile lisse, et non une lecture de la vitesse au pic.

### Q10
#### Solution

En approche, l’avion ralentit alors que son poids varie peu. Pour conserver une portance suffisante malgré la diminution de $q$, il faut augmenter $C_y$, donc, à configuration donnée, augmenter l’incidence. **La marge avant l’incidence de décrochage diminue.**

### Q11
#### Solution

À $250\ \mathrm{km\,h^{-1}}$, en négligeant la composante verticale de poussée, le produit surface-coefficient nécessaire vaut

$$A C_y=\frac{2mg}{\rho v^2}\simeq 203\ \mathrm{m^2}.$$

À surface inchangée, il faudrait **$C_y\simeq 2{,}82$**, au-delà de l’échelle de l’aile lisse. Les **volets** augmentent la cambrure, donc la portance à incidence donnée, et peuvent augmenter la surface. Les **becs** retardent le décollement de l’écoulement à forte incidence : ils permettent d’atteindre une incidence et une portance maximales plus élevées. Ces dispositifs augmentent le maximum accessible de $AC_y$, **abaissent la vitesse de décrochage** et donnent une marge à l’atterrissage. L’extrait ne permet pas de chiffrer leurs gains séparés.

### I.C – Le vol plané

### Q12
#### Solution

Soit $\delta>0$ l’angle de descente sous l’horizontale. Le schéma des forces, pour un vol vers la droite, est :

```text
       traînée ↖     ↗ portance
                 • G
                 ↓ poids     ↘ vitesse
```

La projection sur la trajectoire donne $D=mg\sin\delta$ ; la projection normale donne $L=mg\cos\delta$. Pour une perte de hauteur $h$ et une distance horizontale $d$ en air calme,

$$\boxed{f=\frac{d}{h}=\frac{1}{\tan\delta}=\frac{L}{D}=\frac{C_y}{C_x}}$$

### Q13
#### Solution

Sur la polaire $(C_x,C_y)$, $C_y/C_x$ est le coefficient directeur de la droite reliant l’origine au point de fonctionnement. **La finesse maximale est la pente de la droite issue de l’origine qui est tangente par le haut à la branche de portance positive.**

### Q14
#### Solution

Si $u_T$ est la graduation horizontale au point de tangence et $C_{y,T}$ son ordonnée, l’abscisse physique est $10^{-2}u_T$. Ainsi,

$$\boxed{f_{\max}=100\,\frac{C_{y,T}}{u_T}}$$

Le tracé de la polaire, nécessaire pour déterminer le point de tangence, n’apparaît pas dans l’extrait.

### Q15
#### Solution

À l’incidence de finesse maximale, pour $h=1000\ \mathrm m$ et sans vent,

$$\boxed{d_{\max}=hf_{\max}=f_{\max}\ \mathrm{km}}$$

La distance en kilomètres a donc la **même valeur numérique que la finesse de Q14**, non lisible ici.

### Q16
#### Solution

Le fuselage, les nacelles et les empennages ajoutent de la traînée de frottement, de forme et d’interférence, sans accroître la portance dans la même proportion. **Le rapport portance/traînée de l’avion complet est inférieur à celui des ailes seules.**

## Partie II — Turboréacteur double corps, avec soufflante, à flux séparés

### Q17
#### Solution

La combustion complète d’une mole de décane liquide avec l’air stœchiométrique s’écrit

$$\mathrm{C_{10}H_{22}(l)}+\tfrac{31}{2}\mathrm{O_2}+62\,\mathrm{N_2}
\longrightarrow 10\,\mathrm{CO_2}+11\,\mathrm{H_2O(g)}+62\,\mathrm{N_2}.$$

Par la loi de Hess, l’enthalpie standard de combustion est

$$\Delta_r H^\circ_{298}=10(-393{,}5)+11(-241{,}8)-(-249{,}7)=-6345{,}1\ \mathrm{kJ\,mol^{-1}}.$$

La température maximale du modèle est la température de flamme **adiabatique isobare**, sans dissociation des produits. On prend les capacités thermiques constantes et les réactifs à la température de référence pour l’évaluation. Par mole de combustible, la capacité thermique des produits, diazote compris, vaut

$$C_P^{\mathrm{prod}}=10(38{,}5)+11(36{,}2)+62(28{,}7)=2562{,}6\ \mathrm{J\,mol^{-1}\,K^{-1}}.$$

Le bilan enthalpique donne

$$\boxed{\Delta T_{\max}=-\frac{\Delta_r H^\circ_{298}}{C_P^{\mathrm{prod}}}\simeq 2{,}48\times10^3\ \mathrm K}$$

Il s’agit de l’élévation locale idéale de température, et non de la température $T_4$ à l’entrée de la turbine.

### Q18
#### Solution

Pour l’air assimilé à un gaz parfait à capacités thermiques constantes, $ds_m=C_{p,m}\,dT/T-R\,dP/P$ en grandeurs molaires. Une transformation adiabatique réversible est isentropique. Avec $C_{p,m}/R=\gamma/(\gamma-1)$, l’intégration donne

$$\boxed{P_j=P_i\left(\frac{T_j}{T_i}\right)^{\gamma/(\gamma-1)}}$$

### Q19
#### Solution

Posons $a=(\gamma-1)/\gamma=2/7$. On traite la soufflante comme un compresseur idéal. Les deux compressions donnent

$$\begin{aligned}
T_2 &= T_1(P_2/P_1)^a \simeq 351\ \mathrm K,\\
T_3 &= T_1(P_3/P_1)^a \simeq 731\ \mathrm K.
\end{aligned}$$

La chambre est isobare, donc $P_4=P_3=26\ \mathrm{bar}$. Notons $c_p=C_{p\,\mathrm{mass}}$. Sans pertes sur l’arbre, la puissance fournie par la turbine est reçue par le compresseur et la soufflante :

$$D_{m1}c_p(T_4-T_5)=D_{m1}c_p(T_3-T_2)+D_m c_p(T_2-T_1).$$

Comme $D_m/D_{m1}=1+\beta$,

$$\boxed{T_5=T_4-(T_3-T_2)-(1+\beta)(T_2-T_1)\simeq648\ \mathrm K}$$

$$\boxed{P_5=P_4(T_5/T_4)^{1/a}\simeq1{,}55\ \mathrm{bar}}$$

### Q20
#### Solution

Dans la tuyère chaude, $T_6=T_5(P_6/P_5)^a\simeq572\ \mathrm K$. Sans travail utile et à vitesse d’entrée négligeable, la chute d’enthalpie massique est convertie en énergie cinétique :

$$\boxed{c_6=\sqrt{2c_pT_5\left[1-(P_6/P_5)^a\right]}\simeq3{,}91\times10^2\ \mathrm{m\,s^{-1}}}$$

### Q21
#### Solution

Pour la détente froide isentropique à partir de l’état 2, $T_7=T_2(P_7/P_2)^a=T_1$, car $P_7=P_1$. Ainsi,

$$\boxed{c_7=\sqrt{2c_p(T_2-T_7)}=\sqrt{2c_p(T_2-T_1)}\simeq355\ \mathrm{m\,s^{-1}}}$$

### Q22
#### Solution

Choisissons un volume de contrôle englobant le moteur et ses deux flux : entrée loin en amont où l’air est pratiquement au repos, sorties dans les deux jets à la pression ambiante, surface extérieure dans l’ambiance. En pression relative à l’ambiance, il n’y a pas de terme de poussée de pression. Le flux sortant de quantité de mouvement axiale, orienté vers l’arrière, est $D_{m1}c_6+D_{m2}c_7$ ; le flux entrant est négligeable. Par réaction, les contributions à la poussée vers l’avant sont

$$\boxed{F_c=D_{m1}c_6}$$

$$\boxed{F_f=D_{m2}c_7}$$

### Q23
#### Solution

Les débits sont $D_{m1}=D_m/(1+\beta)$ et $D_{m2}=\beta D_m/(1+\beta)$. La poussée d’un turboréacteur sur le banc est donc

$$\boxed{F=D_m\,\frac{c_6+\beta c_7}{1+\beta}}$$

### Q24
#### Solution

$$\boxed{F_s=\frac{F}{D_m}=\frac{c_6+\beta c_7}{1+\beta}\simeq3{,}60\times10^2\ \mathrm{N\,s\,kg^{-1}}}$$

### Q25
#### Solution

$$\boxed{\frac{F_c}{F}=\frac{c_6}{c_6+\beta c_7}\simeq 0{,}162}$$

Le flux chaud assure **environ 16 % de la poussée**, le flux froid environ 84 %.

### Q26
#### Solution

Pour la poussée de $20\ \mathrm{kN}$ du turboréacteur essayé,

$$\boxed{D_m=\frac{F}{F_s}\simeq55{,}5\ \mathrm{kg\,s^{-1}}}$$

### Q27
#### Solution

**Le même débit ne garantit pas la même poussée.** Dans le référentiel du moteur en vol, l’air entre avec une vitesse $v_0$ non négligeable. À tuyères adaptées et à vitesses d’éjection inchangées, la poussée nette est diminuée de $D_m v_0$ par rapport au calcul sur banc. Les conditions thermodynamiques d’entrée peuvent également changer.

## Partie III — NOx et production de gaz à effet de serre

### Q28
#### Solution

Les enthalpies standard de formation de $\mathrm{N_2(g)}$ et $\mathrm{O_2(g)}$ sont nulles. Pour la réaction (III.1) écrite avec formation de deux moles de NO,

$$\boxed{\Delta_r H^\circ=2\Delta_f H^\circ(\mathrm{NO})=+180{,}8\ \mathrm{kJ\,mol^{-1}}}$$

La réaction est **endothermique** : une hausse de température favorise thermodynamiquement la formation de NO.

### Q29
#### Solution

L’entropie standard de réaction vaut $2(210{,}6)-191{,}5-205{,}0=24{,}7\ \mathrm{J\,mol^{-1}\,K^{-1}}$. Dans l’approximation d’Ellingham,

$$\begin{aligned}
\Delta_r G^\circ(1450\ \mathrm K)&=\Delta_r H^\circ-1450\,\Delta_r S^\circ\simeq145{,}0\ \mathrm{kJ\,mol^{-1}},\\
K^\circ&=\exp[-\Delta_r G^\circ/(RT)]\simeq6{,}0\times10^{-6}.
\end{aligned}$$

Le nombre total de moles de gaz ne varie pas. Si $y$ est la fraction molaire de NO, celles de $\mathrm{N_2}$ et $\mathrm{O_2}$ valent $0{,}80-y/2$ et $0{,}20-y/2$. La loi d’action de masse donne

$$K^\circ=\frac{y^2}{(0{,}80-y/2)(0{,}20-y/2)}.$$

Le faible avancement permet de négliger $y/2$ devant $0{,}20$, ce que confirme le résultat :

$$\boxed{y_{\mathrm{NO}}\simeq\sqrt{0{,}80\times0{,}20\,K^\circ}\simeq9{,}8\times10^{-4}}$$

Cela représente environ **$0{,}098\,\%$ en quantité de matière**.

### Q30
#### Solution

Pour (III.2), à $400\ \mathrm K$, $\Delta_r G^\circ=-55{,}9\ \mathrm{kJ\,mol^{-1}}$, soit **$K^\circ\simeq2{,}0\times10^7$**. L’oxydation de NO en $\mathrm{NO_2}$ est donc très favorisée dans les conditions de l’étude, notamment en début de réaction. À $1450\ \mathrm K$, en revanche, $\Delta_r G^\circ$ est positif. Le refroidissement favorise la formation de $\mathrm{NO_2}$ ; la valeur de $K^\circ$ ne fixe pas la vitesse.

### Q31
#### Solution

Posons $v=k[\mathrm{NO}]^p[\mathrm{O_2}]^r$. Dans chaque essai, la consommation maximale de $\mathrm{O_2}$ est $5\ \mathrm{\mu mol\,L^{-1}}$, négligeable devant sa concentration initiale. La pente du tracé logarithmique donne $p\simeq2$. La différence des ordonnées à l’origine des essais 1 et 2 donne

$$r=\frac{-3{,}7841+4{,}723}{\ln(5{,}0/2{,}0)}\simeq1{,}02.$$

On retient **$v=k[\mathrm{NO}]^2[\mathrm{O_2}]$**. Avec les concentrations en $\mathrm{\mu mol\,L^{-1}}$ et le temps en minutes, l’essai 1 donne $k\simeq e^{-3{,}7841}/5000$, l’essai 2 $k\simeq e^{-4{,}723}/2000$. Les deux valeurs sont voisines de $4{,}5\times10^{-6}\ \mathrm{L^2\,\mu mol^{-2}\,min^{-1}}$, soit

$$\boxed{k(400\ \mathrm K)\simeq7{,}5\times10^4\ \mathrm{L^2\,mol^{-2}\,s^{-1}}}$$

Les ordres coïncident avec les coefficients stœchiométriques des réactifs, mais **le bilan chimique seul ne permet pas de le prévoir** : il ne prouve pas qu’il s’agit d’un acte élémentaire.

### Q32
#### Solution

$\mathrm{NO_2}$ possède $5+2\times6=17$ électrons de valence : c’est un **radical**. Deux formes mésomères sont

$$\mathrm O=\overset{\bullet}{\mathrm N}{}^{+}-\mathrm O^{-}
\quad\longleftrightarrow\quad
\mathrm O^{-}-\overset{\bullet}{\mathrm N}{}^{+}=\mathrm O.$$

L’oxygène doublement lié porte deux doublets libres, l’oxygène simplement lié en porte trois. L’azote porte l’électron célibataire. La molécule est neutre et les deux liaisons sont équivalentes par mésomérie.

### Q33
#### Solution

Pour la photodissociation $\mathrm{NO_2\longrightarrow NO+O}$, on repère du côté des grandes longueurs d’onde le seuil $\lambda_s$ au-delà duquel le rendement de dissociation s’annule. L’estimation énergétique à un photon donne

$$\boxed{D(\mathrm{ON})\simeq\frac{\mathcal N_Ahc}{\lambda_s}
=\frac{1{,}20\times10^5}{\lambda_s/\mathrm{nm}}\ \mathrm{kJ\,mol^{-1}}}$$

Un seuil dans la fenêtre représentée ($280$ à $420\ \mathrm{nm}$) correspond à **environ $285$ à $427\ \mathrm{kJ\,mol^{-1}}$** ; la graduation $400\ \mathrm{nm}$ correspond par exemple à $299\ \mathrm{kJ\,mol^{-1}}$. La courbe manquante empêche de préciser $\lambda_s$. Cette gamme est intermédiaire entre les valeurs tabulées pour une liaison simple et une liaison double N–O, en accord qualitatif avec la mésomérie.

## Partie IV — Aluminium et alliage 2024

### Q34
#### Solution

Une maille c.f.c. contient $8/8+6/2=4$ atomes. Le contact le long de la diagonale d’une face impose $a\sqrt2=4r$, d’où $a\simeq404\ \mathrm{pm}$. Alors

$$\boxed{\rho_{\mathrm{Al}}=\frac{4M_{\mathrm{Al}}}{\mathcal N_A a^3}\simeq2{,}71\times10^3\ \mathrm{kg\,m^{-3}}}$$

La densité de l’aluminium est donc $2{,}71$ contre $7{,}8$ pour l’acier. **À volume égal, la masse est environ 2,9 fois plus faible** ; la mise en alliage permet d’augmenter la résistance mécanique par rapport à l’aluminium pur.

### Q35
#### Solution

Si $w_\theta$ est la fraction massique de cuivre à la verticale du composé défini $\mathrm{Al}_x\mathrm{Cu}$, alors

$$x=\frac{M_{\mathrm{Cu}}}{M_{\mathrm{Al}}}\frac{1-w_\theta}{w_\theta}.$$

Le composé du côté riche en aluminium du système Al–Cu est **$\theta=\mathrm{Al_2Cu}$, soit $x=2$**. La vérification graphique consiste à chercher la verticale à l’abscisse

$$w_\theta=\frac{63{,}546}{2(26{,}982)+63{,}546}\simeq 0{,}541.$$

Les $54{,}1\,\%$ sont ici calculés à partir de la formule du composé ; la verticale elle-même n’est pas visible dans l’extraction.

### Q36
#### Solution

Dans l’extrait allant de l’aluminium au composé $\theta$, le schéma des domaines est le suivant (non à l’échelle) :

```text
T ↑
  | A                       liquide L
  |  ╲  ╲                              B
  |   ╲     ╲                         ╱│
  | α  ╲  α + L  ╲                  ╱  │
  |     ╲             ╲           ╱    │
  |      ╲                ╲     ╱ L + θ│
  |       S──────────────────E─────────H
  |      ╱                             │
  | α   ╱            α + θ             │ θ
  +──────────────────────────────────────→ fraction massique de Cu
    Al                                Al₂Cu
```

Les deux liquidus se rejoignent en $E$. À l’eutectique, **$L_E\rightleftharpoons\alpha+\theta$**. À gauche, le solidus et le solvus délimitent le domaine monophasé $\alpha$. Le domaine noté « solution solide $\alpha$ + ? » est **$\alpha+\mathrm{Al_2Cu}$**.

### Q37
#### Solution

À $300\ \mathrm K$, soit environ $27\,^\circ\mathrm C$, on considère les phases $\alpha$ et $\theta$. Si $w_\alpha$ est la fraction massique de cuivre dissous dans $\alpha$, la règle du levier donne les fractions massiques de phases :

$$\begin{aligned}
f_\theta&=\frac{0{,}040-w_\alpha}{w_\theta-w_\alpha},\\
f_\alpha&=1-f_\theta.
\end{aligned}$$

En négligeant la faible solubilité du cuivre dans $\alpha$ à température ambiante, on trouve **environ $7{,}4\,\%$ de $\mathrm{Al_2Cu}$ et $92{,}6\,\%$ de solution solide $\alpha$**. La figure graduée en degrés Celsius ne descend pas à $27\,^\circ\mathrm C$ : elle ne donne pas $w_\alpha$ exact à cette température.

### Q38
#### Solution

Les trois électrodes plongent dans l’électrolyte et sont reliées à un potentiostat :

```text
travail (Al ou Cu) ── voie de mesure de tension ── référence
travail (Al ou Cu) ── voie de puissance et mesure de i ── auxiliaire
```

L’électrode de **travail** est l’échantillon étudié. La **référence** (par exemple Ag/AgCl) fournit un potentiel stable et ne débite pratiquement pas. L’**auxiliaire** (par exemple en platine) ferme le circuit de courant. Le potentiostat impose le potentiel travail–référence en faisant circuler le courant entre travail et auxiliaire. Avec deux électrodes seulement, la seconde se polariserait en débitant : la tension mesurée n’isolerait pas le potentiel de l’échantillon.

### Q39
#### Solution

Dans le sens de la réduction, en milieu acide :

$$\boxed{2\,\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2(g)}}$$

En milieu basique :

$$\boxed{2\,\mathrm{H_2O}+2e^-\rightleftharpoons\mathrm{H_2(g)}+2\,\mathrm{OH^-}}$$

### Q40
#### Solution

Sous pression standard de dihydrogène, Nernst donne $E=-(RT\ln10/F_{\mathrm{Far}})\,\mathrm{pH}$ par rapport à l’électrode standard à hydrogène. Avec le coefficient de Nernst à $298\ \mathrm K$, soit $0{,}0592\ \mathrm V$,

$$\boxed{E^{\circ\prime}(\mathrm{pH}=14)\simeq -0{,}83\ \mathrm V}$$

Avec l’arrondi à $0{,}060\ \mathrm V$ par unité de pH, on trouve $-0{,}84\ \mathrm V$. L’ajout de la surtension cathodique donne un début de dégagement vers **$-0{,}94\ \mathrm V$ sur Cu** et **$-1{,}84\ \mathrm V$ sur Al** avec ce même arrondi, conformément à la figure 12. La constante de Faraday physique est $9{,}65\times10^4\ \mathrm{C\,mol^{-1}}$ ; l’exposant $3$ de la donnée transcrite est incompatible avec ces potentiels.

### Q41
#### Solution

L’aluminium s’oxyde suivant $\mathrm{Al\longrightarrow Al^{3+}+3e^-}$ ; la réduction de l’eau, facilitée sur les zones riches en cuivre, fournit le dihydrogène. Le bilan ionique des branches de la figure 12 est

$$\boxed{2\,\mathrm{Al}+6\,\mathrm{H_2O}\longrightarrow2\,\mathrm{Al^{3+}}+6\,\mathrm{OH^-}+3\,\mathrm{H_2}}$$

En milieu acide, il s’écrit $2\,\mathrm{Al}+6\,\mathrm{H^+}\longrightarrow 2\,\mathrm{Al^{3+}}+3\,\mathrm{H_2}$. Si l’hydroxyde précipite, les ions du bilan en milieu aqueux donnent $2\,\mathrm{Al(OH)_3(s)}$.

### Q42
#### Solution

La branche anodique est celle de l’aluminium ; la branche cathodique considérée est celle de l’eau sur le cuivre. On réfléchit la branche cathodique par rapport à l’axe des potentiels pour comparer les **intensités** :

```text
intensité ↑   −ic (eau/Cu)    ia (Al)
          │        ╲          ╱
          │          ╲      ╱
    Icorr │·············×
          │          ╱  ┊  ╲
          └─────────────┼────────→ E
                       Ecorr
```

Au potentiel mixte $E_{\mathrm{corr}}$, le courant extérieur est nul et **$I_{\mathrm{corr}}=i_a(E_{\mathrm{corr}})=-i_c(E_{\mathrm{corr}})$**. L’abscisse du croisement donne le potentiel, son ordonnée le courant de corrosion. Dans la figure 12, le potentiel se situe entre $-1{,}66$ et $-0{,}94\ \mathrm V$. L’anode et la cathode sont en contact électronique dans l’alliage et en contact ionique par l’électrolyte : c’est une **pile de corrosion en court-circuit**.

### Q43
#### Solution

La complexation en $\mathrm{AlCl_4^-}$ diminue l’activité libre de $\mathrm{Al^{3+}}$. D’après Nernst, le potentiel du couple $\mathrm{Al^{3+}/Al}$ diminue : **la branche anodique se décale vers les potentiels plus négatifs**. Là où le pH baisse, le potentiel du couple du dihydrogène augmente : **la branche cathodique locale se décale vers les potentiels plus positifs** à surtension inchangée. Le domaine où les deux réactions peuvent débiter s’élargit, le courant de corrosion augmente et **la piqûre tend à s’autoentretenir**.

### Q44
#### Solution

À la limite de précipitation, $K_s=a_{\mathrm{Al^{3+}}}a_{\mathrm{OH^-}}^3$. Dans le modèle du diagramme, $a_{\mathrm{Al^{3+}}}=c_t/c^\circ$ et $a_{\mathrm{OH^-}}=10^{\mathrm{pH}-\mathrm pK_e}$. Ainsi,

$$\boxed{\mathrm{pH}=\mathrm pK_e-\frac{\mathrm pK_s+\log_{10}(c_t/c^\circ)}{3}=3}$$

La frontière est **verticale**, indépendante du potentiel. Du côté acide se trouve $\mathrm{Al^{3+}}$ ; en augmentant le pH, on entre dans le domaine de l’hydroxyde solide.

### Q45
#### Solution

Le fond acide de la piqûre favorise l’aluminium(III) dissous. Si l’acidité diminue, par consommation de protons ou renouvellement de l’électrolyte par le milieu extérieur à pH voisin de 8, le produit de solubilité peut être atteint. **Un dépôt compact et adhérent de $\mathrm{Al(OH)_3}$ sur les parois isole le métal de la solution et freine fortement la dissolution anodique** : la cavité peut se repassiver. Ce résultat n’est pas garanti si le fond reste acide et riche en chlorures.

## Bilan

La vitesse de sustentation dépend du maximum de portance accessible ; la distance de plané dépend au contraire du maximum du rapport portance/traînée. Sur banc, le bilan de puissance impose les vitesses des deux jets, et le fort débit secondaire explique ses quelque 84 % de la poussée. En chimie, l’équilibre à chaud fixe une faible fraction de NO, tandis que l’oxydation en dioxyde est favorisée après refroidissement. Pour l’alliage, le bilan de cuivre détermine les fractions de phases ; c’est l’état local de la surface, actif ou passif, qui commande la poursuite de la corrosion.
