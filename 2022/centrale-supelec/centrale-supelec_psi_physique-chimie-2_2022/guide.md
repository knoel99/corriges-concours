# Centrale-Supélec PSI — Physique-chimie 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/15118a14c378bda8fdd8e1e987f397b51be21660#diff-dda78c587b5ca16bdbe9fde0381e1d6c7fe8b6bafafdefd9c17cea9ca20da66c) |

## Présentation du sujet

**Comment protéger le pilote à près de onze kilomètres sous la surface, puis communiquer avec lui ?** L’épreuve de quatre heures, calculatrice autorisée, fait intervenir quatre modèles distincts. Les résultats de chacun doivent être interprétés à l’échelle de l’expédition.

| Partie | Questions | Travail principal |
|---|---|---|
| I — Pression et plongée | Q1–Q7 | Intégrer la loi hydrostatique, comparer deux modèles de l’eau, exploiter deux vitesses limites. |
| II — Risque d’hypoxie | Q8–Q10 | Faire le bilan d’une respiration, puis déterminer quand une suite géométrique franchit un seuil. |
| III — Libération du ballast | Q11–Q15 | Relier une quantité de métal à une charge électrique ; lire un potentiel mixte avec des surfaces inégales. |
| IV — Communication | Q16–Q43 | Évaluer la portée d’une onde radio, puis passer des équations de l’acoustique à la géométrie d’un rayon. |

**Gestion du temps.** Une répartition possible est de consacrer 45 minutes à la partie I, 20 à la partie II, 30 à la partie III, 45 à la radio et 85 à l’acoustique, avec 15 minutes pour les vérifications. Q1–Q5, Q8–Q9, Q16–Q19 et Q25–Q29 sont des chaînes courtes de résultats de cours. Il est préférable d’aborder la communication même si l’on n’a pas terminé l’estimation du ballast.

**Comment utiliser le guide.** Pour les questions d’initiative, chercher d’abord quelle grandeur peut être éliminée ou mesurée. Repérer sur chaque figure les points ou les dimensions nécessaires au calcul.

## Partie I — Pression et plongée

On commence avec une eau de densité uniforme, puis on abandonne cette approximation pour la pression. Le bilan mécanique du sous-marin demande un autre choix de modèle : s’intéresser aux longs trajets à vitesse établie plutôt qu’aux brefs transitoires.

### I.A – Pression hydrostatique

### Q1
> [!INDICATION]
> Isoler mentalement un petit volume d’eau. Quelle action s’exerce dans tout son volume ? Quelle autre action s’exerce sur sa frontière ?

#### Solution

Le poids d’un volume élémentaire $\mathrm dV$ vaut $\rho\vec g\,\mathrm dV$. Les pressions sur ses faces ne se compensent pas exactement si la pression varie dans l’espace : leur résultante vaut $-\nabla P\,\mathrm dV$, dirigée des hautes vers les basses pressions. La somme est nulle puisque l’élément est au repos.

**La relation donnée exprime donc l’équilibre mécanique local**, avec deux forces *par unité de volume*. On vérifie par exemple que $\mathrm{Pa\,m^{-1}}$ est équivalent à $\mathrm{N\,m^{-3}}$.

### Q2
> [!INDICATION]
> Avant d’intégrer, projeter la pesanteur sur l’axe de l’énoncé. Où connaît-on la pression absolue ?

#### Solution

Ici $\vec g=g\vec e_z$ : descendre correspond à augmenter $z$. Par conséquent,

$$\frac{\mathrm dP}{\mathrm dz}=\rho_0g.$$

Le second membre est uniforme dans le modèle incompressible de l’énoncé. L’intégrale entre la surface et la profondeur $z$ donne

$$\boxed{P(z)=P_0+\rho_0gz}$$

> [!PIEGE]
> $\rho_0gz$ est un **excès** de pression. À la surface il est nul, mais la pression absolue ne l’est pas.

### Q3
> [!INDICATION]
> Faire varier la pression sur la même quantité d’eau. Exprimer le volume de cet échantillon à l’aide de sa masse volumique.

#### Solution

La compressibilité compare les états d’un système de masse fixée. De $V=m/\rho$, on tire

$$\left(\frac{\partial V}{\partial P}\right)_T=-\frac{m}{\rho^2}\left(\frac{\partial\rho}{\partial P}\right)_T.$$

Le facteur $-1/V$ de la définition de $\chi_T$ annule le signe moins et fait apparaître $1/\rho$. Ainsi,

$$\boxed{\chi_T=\frac{1}{\rho}\left(\frac{\partial\rho}{\partial P}\right)_T}$$

Le signe est cohérent : une substance de compressibilité positive devient plus dense quand on la comprime.

### Q4
> [!INDICATION]
> La compressibilité renseigne sur une variation avec la pression, non avec la profondeur. Quelle loi permet de changer de variable ?

> [!INDICATION]
> Une fois l’équation en $\rho(z)$ obtenue, essayer de dériver l’inverse de la masse volumique.

#### Solution

La température ne varie pas le long du profil modélisé. On peut donc combiner les dérivées sans terme thermique :

$$\begin{aligned}
\frac{\mathrm d\rho}{\mathrm dz}
&=\left(\frac{\partial\rho}{\partial P}\right)_T\frac{\mathrm dP}{\mathrm dz}\\
&=(\rho\chi_T)(\rho g).
\end{aligned}$$

Il s’ensuit que $\mathrm d(1/\rho)/\mathrm dz=-g\chi_T$, constante. L’intégration donne $1/\rho(z)=1/\rho_0-g\chi_Tz$, soit

$$\boxed{\rho(z)=\frac{\rho_0}{1-\rho_0\chi_Tgz}}$$

> [!PIEGE]
> Le $\rho$ du poids volumique n’est plus $\rho_0$. Le remplacer trop tôt par sa valeur de surface ferait perdre l’un des deux facteurs $\rho$.

### Q5
> [!INDICATION]
> Revenir à la statique des fluides. Est-ce la densité finale ou l’ensemble des densités de la colonne qui détermine la pression au fond ?

#### Solution

La différence de pression est le poids par unité de section de toute la colonne située au-dessus du point. Avec $b=\rho_0\chi_Tg$, son calcul s’écrit

$$P(z)-P_0=\rho_0g\int_0^z\frac{\mathrm du}{1-bu}.$$

La primitive fait intervenir $-\ln(1-bu)/b$. On obtient ainsi

$$\boxed{P(z)=P_0-\frac{1}{\chi_T}\ln(1-\rho_0\chi_Tgz)}$$

> [!METHODE]
> Vérifier une généralisation en retrouvant le cas simple : pour $b z\ll1$, le développement du logarithme redonne $P_0+\rho_0gz$ au premier ordre.

### Q6
> [!INDICATION]
> Calculer la pression dans les deux modèles, avec les mêmes unités, puis rapporter leurs écarts à la pression mesurée.

#### Solution

À $10\,900\ \mathrm m$, la surpression incompressible vaut $\rho_0gz_{\max}\simeq1{,}091\times10^8\ \mathrm{Pa}$. Le paramètre sans dimension de Q5 vaut $\chi_T\rho_0gz_{\max}\simeq0{,}0481$ : la compression est perceptible, sans être dominante. En ajoutant la pression atmosphérique, prise voisine de $10^5\ \mathrm{Pa}$, on obtient :

| Modèle | Pression au fond | Écart relatif à la mesure |
|---|---:|---:|
| Incompressible | $1{,}092\times10^8\ \mathrm{Pa}$ | environ 3,4 % par défaut |
| Isotherme, $\chi_T$ constant | $1{,}119\times10^8\ \mathrm{Pa}$ | environ 1,0 % par défaut |

**Le modèle compressible estime la pression à environ 1 % près.** Pour gagner en précision, on peut intégrer $\mathrm dP/\mathrm dz=g\rho(P,T,S)$ avec un profil de température $T(z)$ et de salinité $S(z)$, et laisser la compressibilité varier avec la pression.

### I.B – Plongée et remontée

### Q7
> [!INDICATION]
> Le poids change après le largage. Parmi les deux autres forces verticales, laquelle garde son sens et laquelle change de sens ?

> [!INDICATION]
> Écrire les deux bilans avec le même axe. Chercher à éliminer le volume déplacé et la masse totale, qui ne sont pas donnés.

#### Solution

Les vitesses moyennes sont de bons estimateurs des vitesses limites si les phases d’accélération occupent une faible partie des trajets. On néglige les courants marins, l’action des propulseurs, la variation de densité et, dans un premier calcul, le volume du lest largué. La figure 1 montre un véhicule allongé qui se déplace verticalement. On l’assimile à un cylindre dont l’axe est parallèle au mouvement. On estime sa section frontale avec le diamètre équivalent.

$$S=\frac{\pi D_{\rm DC}^2}{4}\simeq3{,}50\ \mathrm{m^2}.$$

Les vitesses en valeur absolue valent $v_d=10\,900/9000\simeq1{,}21\ \mathrm{m\,s^{-1}}$ et $v_r=10\,900/4200\simeq2{,}60\ \mathrm{m\,s^{-1}}$. On note $M$ la masse initiale, $m_b$ la masse libérée, $A$ la poussée d’Archimède et $F_d,F_r$ les normes des traînées. Le bilan des forces donne

$$\begin{aligned}
Mg-A&=F_d &&\text{à la descente},\\
A-(M-m_b)g&=F_r &&\text{à la remontée}.
\end{aligned}$$

**En additionnant ces deux excès de force motrice, on obtient le poids largué.** On note $C_d$ et $C_r$ les coefficients de traînée à la descente et à la remontée. La loi de traînée donne alors

$$\boxed{m_b=\frac{\rho_0S}{2g}\big(C_dv_d^2+C_rv_r^2\big)}$$

Le résultat numérique exploitable pour tout choix de forme est

$$m_b\simeq(0{,}267\,C_d+1{,}22\,C_r)\ \mathrm t.$$

Le cylindre équivalent a un allongement $H_{\rm DC}/D_{\rm DC}\simeq3{,}5$. Dans le cas (c) de la figure 2, le coefficient vaut $0{,}85$ à un allongement de 2 et $0{,}87$ à un allongement de 4. En prenant $C_d\simeq C_r\simeq0{,}87$ pour ce cylindre symétrique, on trouve **environ $1{,}3\ \mathrm t$**. Cette masse représente environ 5 % de la masse d’eau déplacée par le cylindre équivalent, $\rho_0 S H_{\rm DC}\simeq26\ \mathrm t$.

La remontée, plus rapide, contribue davantage à l’estimation. La forme réelle de l’extrémité qui fend l’eau à la remontée est donc particulièrement importante pour préciser cette masse.

> [!METHODE]
> Pour tester l’hypothèse de poussée inchangée, garder deux volumes déplacés. Si le largage fait perdre un volume $\Delta V$, c’est le poids *apparent* du ballast, $(m_b-\rho_0\Delta V)g$, qui égale la somme des traînées.

## Partie II — Risque d’hypoxie

La bonne variable est le stock de dioxygène dans l’habitacle entier. Le volume inspiré ne représente qu’un prélèvement dans ce stock ; la plus grande partie de l’oxygène prélevé revient à l’expiration.

### Q8
> [!INDICATION]
> Distinguer la composition de l’air sec, exprimée en volume, de la teneur en eau, qui varie avec l’humidité.

#### Solution

L’air sec au niveau de la mer contient environ **78 % de $\mathrm{N_2}$ et 21 % de $\mathrm{O_2}$** en volume. L’essentiel du pour cent restant est de l’argon (environ 0,93 %) ; le dioxyde de carbone représente environ 0,04 %. Il existe d’autres constituants en traces, et de la vapeur d’eau en quantité variable dans l’air humide.

Pour des gaz parfaits, les fractions volumiques coïncident avec les fractions molaires. C’est pourquoi la pression partielle initiale en oxygène dans la capsule est voisine de $0{,}21P_0$.

### Q9
> [!INDICATION]
> Juste avant l’inspiration, quelle fraction de l’air de la capsule représente une bouffée ? Distinguer ensuite quantité inspirée et quantité consommée.

#### Solution

On suppose la capsule fermée, le volume libre $V$ et la température constants. Le gaz est parfait et assez bien brassé pour que la concentration en dioxygène avant l’inspiration soit $n_i/V$ partout. La quantité de dioxygène qui entre dans les poumons vaut donc $V_pn_i/V$. Sur un cycle complet, seul un quart de cette quantité est perdu pour l’atmosphère de la cabine :

$$n_{i+1}-n_i=-\frac{1}{4}\frac{V_p}{V}n_i.$$

Il s’agit d’une suite géométrique :

$$\boxed{n_{i+1}=n_i\left(1-\frac{V_p}{4V}\right)}$$

La pression partielle est proportionnelle à $n_i$, puisque $P_{\mathrm O_2,i}V=n_iRT$. En itérant à partir de l’arrêt du système de contrôle :

$$\boxed{P_{\mathrm O_2,i}=P_{\mathrm O_2,0}\left(1-\frac{V_p}{4V}\right)^i}$$

> [!PIEGE]
> La compensation par le $\mathrm{CO_2}$ préserve la quantité totale de gaz et donc la pression **totale**. Elle ne maintient pas la pression **partielle** en dioxygène.

### Q10
> [!INDICATION]
> Résoudre l’équation du seuil sur un indice réel avant de choisir un rang entier. Vérifier le sens de l’inégalité quand on divise par le logarithme de la raison.

> [!INDICATION]
> Le diamètre intérieur permet de construire une estimation du volume gazeux. Dans quel sens l’occupation de l’habitacle modifie-t-elle le résultat ?

#### Solution

Notons $q=1-V_p/(4V)$. Avec $P_\ell=8{,}0\times10^3\ \mathrm{Pa}$, l’égalité de seuil est $P_{\mathrm O_2,0}q^{i_\ell}=P_\ell$, d’où

$$i_\ell=\frac{\ln(P_\ell/P_{\mathrm O_2,0})}{\ln q}.$$

Les deux logarithmes sont négatifs, donc le résultat est positif. Le milieu est encore respirable au sens du critère pour $i<i_\ell$. Au rang $N=\lceil i_\ell\rceil$, le seuil est atteint ou franchi ; $N-1$ cycles se terminent strictement au-dessus du seuil.

L’habitacle sphérique de la figure 1 a un volume intérieur de $\pi D^3/6\simeq0{,}678\ \mathrm{m^3}$. Si on l’attribue tout entier à l’air, on trouve $V_p/(4V)\simeq1{,}84\times10^{-4}$. Avec $P_{\mathrm O_2,0}\simeq2{,}1\times10^4\ \mathrm{Pa}$ :

$$\boxed{N\simeq5{,}2\times10^3\ \text{inspirations}}$$

Une respiration durant $1/f=4\ \mathrm s$, le temps correspondant est

$$\boxed{t_\ell=\frac{N}{f}\simeq5{,}8\ \mathrm h}$$

**Portée de l’estimation.** Le petit paramètre $V_p/(4V)$ permet d’écrire

$$t_\ell\simeq\frac{4V}{fV_p}\ln\!\left(\frac{P_{\mathrm O_2,0}}{P_\ell}\right).$$

Le délai est donc presque proportionnel au volume *libre* réel, inférieur au volume géométrique. De plus, ce calcul ignore les effets physiologiques de l’excès de $\mathrm{CO_2}$. Il estime un temps avant hypoxie selon le critère du sujet, pas une heure certaine de décès.

## Partie III — Système de libération du ballast

Le dispositif fonctionne comme une pile court-circuitée : une réaction fournit les électrons sur une surface, une autre les consomme sur une autre surface. Il faut déterminer à la fois la **charge totale** disponible et le **débit de charge**.

### Q11
> [!INDICATION]
> Repérer sur la figure 4 quelle espèce fournit les électrons. Les bulles sur les anneaux renseignent sur la réaction qui les consomme.

#### Solution

Le barreau, assimilé au magnésium pour le comportement redox, est l’anode. Sa dissolution s’écrit

$$\mathrm{AZ31(s)}\longrightarrow\mathrm{AZ31}^{2+}\mathrm{(aq)}+2\,\mathrm e^-.$$

Sur le nickel, c’est l’eau qui réagit et non le métal de l’anneau. La branche cathodique indiquée est celle du dégagement de dihydrogène :

$$2\,\mathrm{H_2O(l)}+2\,\mathrm e^-\longrightarrow\mathrm{H_2(g)}+2\,\mathrm{OH^- (aq)}.$$

Les deux électrons produits sont consommés. Sans modifier le coefficient un de l’espèce oxydée, on obtient

$$\boxed{\mathrm{AZ31(s)}+2\,\mathrm{H_2O(l)}\longrightarrow\mathrm{AZ31}^{2+}\mathrm{(aq)}+\mathrm{H_2(g)}+2\,\mathrm{OH^- (aq)}}$$

### Q12
> [!INDICATION]
> Quel est le réactif limitant ? Pour déterminer le stock à consommer, faut-il utiliser la surface ou le volume de la tige ?

#### Solution

L’eau de mer est présente en excès. À dissolution complète de la tige, la quantité de métal consommée est la quantité initiale. Comme son nombre stœchiométrique a pour valeur absolue un, cette quantité est aussi $\xi_{\max}$.

Avec $a$ le rayon de la tige et $\ell$ sa longueur, son volume est $\pi a^2\ell$. La masse est le produit de ce volume par $\rho_{\rm AZ31}$, d’où

$$\boxed{\xi_{\max}=\frac{\rho_{\rm AZ31}\pi a^2\ell}{M_{\rm AZ31}}}$$

Pour obtenir des moles en utilisant des longueurs en mètres, il faut prendre $M_{\rm AZ31}=24{,}4\times10^{-3}\ \mathrm{kg\,mol^{-1}}$.

### Q13
> [!INDICATION]
> Contrôler les unités de l’ordonnée de la figure 4 : de quelle opération a-t-on besoin pour obtenir des ampères ?

#### Solution

La courbe donne une densité de courant à l’interface métal–électrolyte. En notant $S_A$ l’aire anodique exposée et en supposant une densité uniforme :

$$\boxed{i_{\rm corr}(0)=S_Aj_{\rm AZ31}(E_{\rm corr})}$$

Le potentiel à employer est celui du couple de métaux **reliés**. Si seules les parois latérales de la tige sont exposées, $S_A=2\pi a\ell$ ; on ajouterait les fractions de disques d’extrémité effectivement mouillées si elles étaient significatives.

> [!PIEGE]
> Avec une courbe en $\mathrm{A\,cm^{-2}}$, il faut multiplier par une surface en $\mathrm{cm^2}$, pas directement par sa valeur en $\mathrm{m^2}$.

### Q14
> [!INDICATION]
> En l’absence de générateur extérieur, quel bilan électrique doit être vérifié par les deux métaux ensemble ?

> [!INDICATION]
> Ramener les deux courbes à une même grandeur avant de les croiser. Puis traduire la quantité totale d’électrons échangés en coulombs.

#### Solution

Sur le dessin à l’échelle de la figure 3, le cylindre a un rayon $a\simeq1{,}9\ \mathrm{mm}$ et une longueur exposée $\ell\simeq15\ \mathrm{mm}$. Les rayons extérieur et intérieur d’un anneau valent environ $5{,}8$ et $3{,}0\ \mathrm{mm}$. Leur demi-somme donne $R\simeq4{,}4\ \mathrm{mm}$ et leur demi-différence $r\simeq1{,}4\ \mathrm{mm}$.

En négligeant les portions masquées, on obtient

$$\begin{aligned}
S_A &= 2\pi a\ell\\
    &\simeq 1{,}8\ \mathrm{cm^2},\\[2pt]
S_N &\simeq 8\pi^2rR\\
    &\simeq 4{,}9\ \mathrm{cm^2}.
\end{aligned}$$

Le facteur $8\pi^2$ tient compte des deux anneaux. La surface cathodique vaut environ $2{,}7$ fois la surface anodique.

En négligeant les chutes ohmiques, les branches fonctionnent au même potentiel. En régime de corrosion, le courant sortant de la tige est compensé par le courant entrant sur le nickel :

$$S_Aj_{\rm AZ31}(E)+S_Nj_{\rm Ni}(E)=0.$$

Pour la construction, on conserve la branche anodique et on porte en ordonnée $-(S_N/S_A)j_{\rm Ni}(E)$ pour la branche cathodique. Près de $-640\ \mathrm{mV}$, la branche du nickel vaut environ $-8{,}5\times10^{-3}\ \mathrm{A\,cm^{-2}}$.

En multipliant son module par $2{,}7$, on retrouve l’ordonnée de la branche anodique, $j_A\simeq2{,}3\times10^{-2}\ \mathrm{A\,cm^{-2}}$. Le courant initial $S_Aj_A$ vaut donc environ $4{,}1\times10^{-2}\ \mathrm A$.

Par mole de métal, la transformation échange deux moles d’électrons. La charge totale à faire passer est $2\mathcal F\xi_{\max}$. Dans l’approximation où le courant reste égal à sa valeur initiale :

$$\boxed{t_0=\frac{2\mathcal F\xi_{\max}}{S_Aj_A}}$$

Les dimensions relevées donnent $\xi_{\max}\simeq1{,}2\times10^{-2}\ \mathrm{mol}$ par Q12. On obtient

$$\begin{aligned}
t_0&\simeq5{,}7\times10^4\ \mathrm s\\
   &\simeq16\ \mathrm h.
\end{aligned}$$

Avec $S_A=2\pi a\ell$, le quotient de $\xi_{\max}$ par $S_A$ est indépendant de la longueur du barreau. Celle-ci intervient encore dans le choix du point de fonctionnement, par le rapport des surfaces.

**L’ordre de grandeur du délai est la dizaine d’heures.** Il dépasse largement les 2 h 30 de descente et laisse la place aux 70 minutes de remontée dans les 50 h d’autonomie annoncées pour le contrôle d’atmosphère en fonctionnement normal. Cette marge suppose que le contrôle d’atmosphère reste alimenté.

> [!METHODE]
> Dans une pile à électrodes inégales, comparer des ampères à des ampères. Le croisement brut des densités donnerait le bon potentiel seulement à surfaces actives égales.

### Q15
> [!INDICATION]
> Distinguer la densité de courant sur le métal restant et le courant total. La quantité totale d’électricité nécessaire change-t-elle quand la tige s’amincit ?

#### Solution

La charge nécessaire à la dissolution complète reste $2\mathcal F\xi_{\max}$. En revanche, l’aire latérale diminue à mesure que le rayon de la tige diminue. Si l’on garde $j_A$ constant, le courant $S_Aj_A$ décroît : il faut **plus de temps** que si l’on gardait le courant initial jusqu’à la fin.

Cette conclusion reste valable avec ajustement du potentiel sur des branches de polarisation monotones usuelles. Au potentiel initial, diminuer $S_A$ rend le bilan de courant négatif. Pour l’annuler, le potentiel doit augmenter. La densité anodique peut alors augmenter, mais le module du courant cathodique sur le nickel fixe diminue ; c’est aussi le nouveau courant total de corrosion.

**Vérification dans un modèle simple.** Pour une tige attaquée seulement latéralement, à densité anodique constante, le débit de matière est proportionnel à $a(t)$. En dérivant la quantité de métal, proportionnelle à $a(t)^2$, on trouve que $a(t)$ décroît linéairement. Le courant décroît alors lui aussi linéairement jusqu’à zéro ; son courant moyen est la moitié du courant initial. Dans ce seul modèle, le temps de dissolution est $2t_0$. Ce facteur deux n’est pas universel, et une goupille peut rompre mécaniquement avant sa dissolution complète.

## Partie IV — Communication

Il s’agit de comparer deux mécanismes différents. Un champ électromagnétique engendre des courants et dissipe de l’énergie dans l’eau salée ; une onde acoustique exploite l’inertie et la compressibilité du fluide.

### IV.A – Communication par ondes radio dans l’eau de mer

### Q16
> [!INDICATION]
> Chercher la version locale, pour un matériau isotrope, de la relation entre courant et excitation électrique.

#### Solution

L’eau de mer est modélisée par un conducteur linéaire de conductivité scalaire $\gamma$, en $\mathrm{S\,m^{-1}}$. La densité de courant de conduction s’écrit

$$\boxed{\vec j=\gamma\vec E}$$

Il s’agit ici d’un courant par unité de section traversée, en $\mathrm{A\,m^{-2}}$, et non de la densité volumique de charge.

### Q17
> [!INDICATION]
> Partir du bilan de charge dans un petit volume. Quelle équation de Maxwell permet d’éliminer la divergence du champ électrique ?

#### Solution

Le débit net de charge sortant d’un volume est opposé à l’accroissement de sa charge. Localement :

$$\partial_t\rho+\nabla\cdot\vec j=0.$$

Dans un milieu de conductivité uniforme, la divergence de $\vec j$ est $\gamma\nabla\cdot\vec E$. La loi de Maxwell-Gauss adaptée au milieu donne $\nabla\cdot\vec E=\rho/\epsilon$. Il vient donc

$$\partial_t\rho+\frac{\gamma}{\epsilon}\rho=0.$$

C’est l’équation demandée, avec

$$\boxed{\tau=\frac{\epsilon}{\gamma}}$$

Ici $\rho$ désigne la charge libre par unité de volume, et non la masse volumique de l’eau.

### Q18
> [!INDICATION]
> Résoudre l’équation obtenue à position fixée. Comparer son temps caractéristique à la période la plus courte considérée.

#### Solution

Avec la permittivité **de l’eau**, on obtient

$$\tau=\frac{75\times8{,}85\times10^{-12}}{5}\ \mathrm s\simeq1{,}33\times10^{-10}\ \mathrm s.$$

À position fixée, $\rho(t)=\rho(0)e^{-t/\tau}$. Même à $1\ \mathrm{MHz}$, une période dure $1\ \mathrm{\mu s}$, soit plus de sept mille temps de relaxation. Une charge initialement présente en volume s’y résorbe à une échelle temporelle négligeable pour l’étude.

**On considère le volume du conducteur comme électriquement neutre après le transitoire.** Cela n’interdit ni des courants de conduction, ni des charges aux interfaces.

### Q19
> [!INDICATION]
> Dans Maxwell-Ampère, isoler le terme qui subsiste en régime stationnaire. Pour l’autre terme, traduire la dérivation temporelle en notation harmonique.

#### Solution

Dans le milieu de perméabilité $\mu_0$, l’équation est

$$\nabla\times\vec B=\mu_0\left(\vec j+\epsilon\,\partial_t\vec E\right).$$

Le premier terme dans la parenthèse est la densité de courant de conduction $\gamma\vec E$. Le second est la densité de courant de déplacement $\epsilon\,\partial_t\vec E$. Pour une amplitude électrique donnée, le rapport des amplitudes déplacement/conduction vaut

$$\frac{j_{\text{déplacement}}^{\text{amp}}}{j_{\text{conduction}}^{\text{amp}}}=\frac{\epsilon\omega}{\gamma}.$$

L’égalité se produit à la pulsation

$$\boxed{\omega_c=\frac{1}{\tau}=\frac{\gamma}{\epsilon}\simeq7{,}53\times10^9\ \mathrm{rad\,s^{-1}}}$$

Au-dessus, le déplacement domine dans ce modèle ; au voisinage du mégahertz c’est, de très loin, la conduction.

### Q20
> [!INDICATION]
> Une fois le terme négligeable enlevé, combiner l’équation contenant le rotationnel de $\vec E$ et celle contenant le rotationnel de $\vec B$.

> [!INDICATION]
> Utiliser la neutralité en volume dans l’identité du double rotationnel.

#### Solution

Pour $\omega/\omega_c\ll1$, on retient $\nabla\times\vec B\simeq\mu_0\gamma\vec E$. Prenons le rotationnel de Maxwell-Faraday :

$$\nabla\times(\nabla\times\vec E)=-\partial_t(\nabla\times\vec B).$$

Le membre de gauche se réduit à $-\Delta\vec E$ car $\nabla\cdot\vec E=0$. Le membre de droite devient $-\mu_0\gamma\,\partial_t\vec E$. D’où

$$\boxed{\partial_t\vec E=\frac{1}{\mu_0\gamma}\Delta\vec E}$$

C’est une **équation de diffusion**. La dérivée première en temps la distingue de l’équation de d’Alembert. Un champ imposé sinusoïdalement à la surface peut présenter à la fois une évolution de phase et un amortissement en profondeur.

### Q21
> [!INDICATION]
> Substituer l’onde complexe dans l’équation. Pour choisir entre les deux racines, écrire explicitement le facteur spatial de l’amplitude.

#### Solution

La convention du sujet donne $\partial_t\underline{\vec E}=\mathrm i\omega\underline{\vec E}$ et $\Delta\underline{\vec E}=-k^2\underline{\vec E}$. Ainsi,

$$k^2=-\mathrm i\mu_0\gamma\omega.$$

Comme $(1-\mathrm i)^2=-2\mathrm i$, les deux racines s’expriment à l’aide de $\delta=\sqrt{2/(\mu_0\gamma\omega)}$. Celle qui donne un facteur spatial $e^{-z/\delta}e^{-\mathrm iz/\delta}$ est

$$\boxed{k=\frac{1-\mathrm i}{\delta}}$$

En remplaçant $\omega$ par $2\pi f$ à $1{,}0\ \mathrm{MHz}$ :

$$\boxed{\delta=\frac{1}{\sqrt{\pi\mu_0\gamma f}}\simeq0{,}225\ \mathrm m}$$

> [!PIEGE]
> Le signe de la partie imaginaire de $k$ dépend de la convention de phase. Le critère physique, lui, ne change pas : une onde issue de la surface ne doit pas croître exponentiellement vers le fond.

### Q22
> [!INDICATION]
> Trouver d’abord le champ magnétique par Maxwell-Faraday. Le rapport complexe entre champs implique-t-il qu’ils sont en phase ?

> [!INDICATION]
> Pour le flux instantané, revenir aux deux champs réels avant de former le produit vectoriel.

#### Solution

Avec $\phi=\omega t-z/\delta$, le champ réel est $E_0e^{-z/\delta}\cos\phi\,\vec e_x$. Pour l’onde complexe, Maxwell-Faraday donne $\underline{\vec B}=(k/\omega)\vec e_z\times\underline{\vec E}$. Le champ magnétique est donc dirigé suivant $y$. La partie réelle de $(1-\mathrm i)e^{\mathrm i\phi}$ étant $\cos\phi+\sin\phi$, on a

$$\vec B=\frac{E_0}{\omega\delta}e^{-z/\delta}(\cos\phi+\sin\phi)\,\vec e_y.$$

Dans le milieu de perméabilité $\mu_0$, la densité de flux d’énergie est $\vec\Pi=\vec E\times\vec B/\mu_0$. On en déduit

$$\boxed{\vec\Pi=\frac{E_0^2e^{-2z/\delta}}{\mu_0\omega\delta}\cos\phi\,(\cos\phi+\sin\phi)\,\vec e_z}$$

À position fixée, la moyenne temporelle du produit sinus-cosinus s’annule et celle du carré du cosinus vaut $1/2$ :

$$\boxed{\langle\vec\Pi\rangle=\frac{E_0^2e^{-2z/\delta}}{2\mu_0\omega\delta}\,\vec e_z}$$

> [!METHODE]
> Un contrôle indépendant de la moyenne est possible en notation complexe : prendre la moitié de la partie réelle de $\underline{\vec E}\times\underline{\vec B}^{\,*}/\mu_0$. Le conjugué est indispensable.

### Q23
> [!INDICATION]
> Dans le quotient, quels facteurs subsistent ? Distinguer la décroissance d’une amplitude de celle d’un flux énergétique.

#### Solution

La moyenne du flux à la profondeur $z$ contient le facteur $e^{-2z/\delta}$. En passant de $z$ à $z+L$, tous les autres facteurs se simplifient :

$$\frac{\|\langle\vec\Pi(z+L,t)\rangle\|}{\|\langle\vec\Pi(z,t)\rangle\|}=\exp\!\left(-\frac{2L}{\delta}\right).$$

Pour dix mètres, l’exposant vaut environ $-89$ à $1{,}0\ \mathrm{MHz}$. **Il ne reste qu’une fraction d’environ $2\times10^{-39}$ du flux moyen initial.** Il est préférable d’utiliser la valeur non arrondie de $\delta$ dans l’exponentielle.

### Q24
> [!INDICATION]
> Comparer la distance du calcul précédent à celle que devrait franchir le signal de l’expédition.

#### Solution

**Une liaison au mégahertz à travers la colonne d’eau n’est pas réaliste.** L’atténuation sur seulement $10\ \mathrm m$ est déjà considérable ; la profondeur visée est plus de mille fois supérieure.

La conclusion concerne la gamme étudiée, non une impossibilité mathématique à toute fréquence. En effet, $\delta$ augmente quand $f$ diminue. Mais obtenir une profondeur de peau de l’ordre de $z_{\max}$ dans ce modèle demanderait $f\sim1/(\pi\mu_0\gamma z_{\max}^2)$, soit une fréquence de l’ordre de $4\times10^{-4}\ \mathrm{Hz}$, sans rapport avec une liaison vocale radio usuelle.

### IV.B – Communication par ondes acoustiques

### IV.B.1) Équation de propagation de l’onde acoustique

L’objectif est maintenant de construire une équation d’onde à partir de trois lois locales. Les variations de pression, de densité et de vitesse désignent ici des perturbations autour de l’état de repos.

### Q25
> [!INDICATION]
> Que faut-il supposer pour négliger les produits de perturbations ? Examiner séparément la possibilité d’un échange de chaleur pendant une compression rapide.

#### Solution

L’approximation acoustique suppose $|p|\ll P_0$ et $|\mu|\ll\rho_0$. La vitesse particulaire est petite devant la célérité du son, ce qui permet notamment de négliger l’accélération convective devant l’accélération locale. On linéarise les équations : seuls les termes du premier ordre en les perturbations sont conservés.

Les compressions et détentes sont supposées assez rapides pour négliger les échanges thermiques et assez peu dissipatives pour être traitées comme réversibles. **L’évolution locale est donc isentropique.** On emploie $\chi_S$, non la compressibilité isotherme de la partie I.

### Q26
> [!INDICATION]
> Deux lois sont des bilans mécaniques : stockage de masse et variation de quantité de mouvement. Quelle loi relie les deux variables d’état ?

#### Solution

**Conservation de la masse.** L’équation exacte est $\partial_t\rho+\partial_z(\rho v)=0$. Le terme $\mu v$ est du second ordre et les grandeurs de repos sont constantes. Il reste

$$\boxed{\partial_t\mu+\rho_0\,\partial_zv=0}$$

**Quantité de mouvement.** L’accélération locale est due à la différence des forces de pression. L’équation d’Euler au premier ordre, sans pesanteur, est

$$\boxed{\rho_0\,\partial_tv=-\partial_zp}$$

**Loi d’état.** Pour la particule fluide, $(\partial\rho/\partial P)_S=\rho_0\chi_S$ à l’état de repos. En linéarisant autour de cet état :

$$\boxed{\mu=\rho_0\chi_Sp}$$

### Q27
> [!INDICATION]
> Faire apparaître la même dérivée croisée de la vitesse dans les deux bilans, puis utiliser la loi d’état.

#### Solution

Dérivons le bilan de masse par rapport au temps :

$$\partial_t^2\mu+\rho_0\,\partial_z\partial_tv=0.$$

Par le bilan de quantité de mouvement, $\rho_0\,\partial_z\partial_tv=-\partial_z^2p$. La combinaison des bilans s’écrit donc $\partial_t^2\mu-\partial_z^2p=0$. La loi d’état permet enfin d’éliminer $\mu$ :

$$\boxed{\partial_z^2p-\rho_0\chi_S\,\partial_t^2p=0}$$

**Cette fois, il s’agit d’une équation de propagation.** L’inertie du fluide et sa réponse élastique à la compression interviennent toutes deux.

### Q28
> [!INDICATION]
> Comparer l’équation obtenue à celle que vérifie une perturbation de la forme $F(t-z/c)$.

#### Solution

Dans l’équation de d’Alembert, le coefficient de $\partial_t^2p$ en valeur absolue, lorsque celui de $\partial_z^2p$ vaut un, est $1/c^2$. Donc

$$\boxed{c=\frac{1}{\sqrt{\rho_0\chi_S}}}$$

Avec $\rho_0=1{,}02\times10^3\ \mathrm{kg\,m^{-3}}$ et $\chi_S=4{,}10\times10^{-10}\ \mathrm{Pa^{-1}}$, on trouve **$c\simeq1{,}55\times10^3\ \mathrm{m\,s^{-1}}$**. C’est la célérité dans le modèle homogène de cette sous-partie, à distinguer du profil local étudié ensuite.

### IV.B.2) Relation de passage à l’interface d’un milieu stratifié

La continuité de la pression doit être satisfaite non seulement à l’origine, mais partout sur un plan. C’est cette exigence spatiale qui fixe les directions des ondes.

### Q29
> [!INDICATION]
> Réinjecter une onde plane harmonique dans l’équation de propagation d’un milieu homogène isotrope. Identifier dans quel milieu se trouve chaque onde.

#### Solution

Pour une onde plane harmonique de vecteur d’onde $\vec k$, le laplacien multiplie l’onde par $-\|\vec k\|^2$. La dérivée temporelle seconde la multiplie par $-\omega^2$, où $\omega$ est sa pulsation. L’équation d’onde impose donc $\|\vec k\|=\omega/c$.

La pulsation est la même pour les trois ondes à cette interface fixe. L’incidente et la réfléchie se propagent toutes deux dans le milieu 1 :

$$\boxed{k_i=\|\vec k_r\|=\frac{\omega}{c_1}}$$

La transmise se propage dans le milieu 2 :

$$\boxed{k_t=\frac{\omega}{c_2}}$$

### Q30
> [!INDICATION]
> Au contact, combiner les ondes qui se trouvent du même côté. Factoriser ensuite par la phase de l’onde incidente au point considéré.

#### Solution

La pression totale doit coïncider de part et d’autre de l’interface. Après soustraction de la pression de repos continue, on écrit, pour tout point $P$ du plan,

$$p_i(P,t)+p_r(P,t)=p_t(P,t).$$

Les trois termes sont harmoniques à la même pulsation. En divisant l’égalité complexe par $\exp[\mathrm i(\omega t-\vec k_i\cdot\overrightarrow{OP})]$, on obtient

$$\boxed{p_{i0}+p_{r0}e^{\mathrm i(\vec k_i-\vec k_r)\cdot\overrightarrow{OP}}=p_{t0}e^{\mathrm i(\vec k_i-\vec k_t)\cdot\overrightarrow{OP}}}$$

Au seul point $O$, on obtiendrait $p_{i0}+p_{r0}=p_{t0}$. Cette relation d’amplitudes ne suffit pas à donner les directions.

### Q31
> [!INDICATION]
> Faire glisser $P$ le long du dioptre. Un déphasage variable entre deux contributions non nulles peut-il produire une amplitude résultante de module constant ?

#### Solution

À droite de Q30, le module est $|p_{t0}|$, indépendant de $P$. À gauche, notons $u=(\vec k_i-\vec k_r)\cdot\overrightarrow{OP}$. Le module au carré contient, en plus de deux termes constants, le terme

$$2\operatorname{Re}\!\left(p_{i0}^{*}p_{r0}e^{\mathrm i u}\right).$$

Si $u$ variait linéairement dans une direction du dioptre, ce terme oscillerait le long de cette direction. Pour des ondes incidente et réfléchie présentes, c’est impossible. Ainsi $u$ est constant sur le plan, et il vaut zéro en $O$.

Le membre de gauche de Q30 est alors constant en tant que nombre complexe. Pour une onde transmise non nulle, il faut également une phase constante à droite. Par continuité depuis $O$, on a donc

$$\boxed{(\vec k_i-\vec k_r)\cdot\overrightarrow{OP}=(\vec k_i-\vec k_t)\cdot\overrightarrow{OP}=0}$$

La direction d’une onde d’amplitude strictement nulle n’aurait pas à être déterminée.

### Q32
> [!INDICATION]
> Choisir successivement un déplacement de $P$ selon $x$ et selon $y$. Pour la réflexion, quelle composante doit changer de sens ?

#### Solution

Les égalités de Q31 expriment que les différences de vecteurs d’onde sont orthogonales au plan. Les composantes tangentielles sont donc communes. L’incidente n’ayant aucune composante suivant $y$, **les trois rayons sont dans le plan d’incidence** : $k_{r,y}=k_{t,y}=0$.

Comme la norme de $\vec k_r$ est celle de $\vec k_i$, la composante normale réfléchie a même module que l’incidente, mais elle ramène l’onde vers le milieu 1. Dans la convention algébrique du schéma :

$$\boxed{\theta_r=-\theta_i}$$

Pour l’onde transmise, l’égalité des composantes suivant $x$ donne $k_i\sin\theta_i=k_t\sin\theta_t$. Les nombres d’onde étant inversement proportionnels aux célérités à pulsation fixée :

$$\boxed{\frac{\sin\theta_i}{c_1}=\frac{\sin\theta_t}{c_2}}$$

Ce sont les **lois de Snell-Descartes** appliquées à l’acoustique. La continuité de la vitesse normale servirait à calculer les amplitudes ; elle n’est pas nécessaire pour obtenir ces lois de direction.

### IV.B.3) Propagation d’une onde acoustique dans un milieu inhomogène

On passe d’une seule interface à des couches horizontales de plus en plus fines. Une seule grandeur conservée permet alors de traiter l’inclinaison, la profondeur accessible et le pointage de l’émetteur.

### Q33
> [!INDICATION]
> Imaginer une succession de couches homogènes. Quelle égalité de la première interface peut être transportée de proche en proche ?

#### Solution

D’une couche à la suivante, la réfraction conserve $\sin\theta/c$. Cette égalité subsiste dans la limite d’un profil continu :

$$\boxed{\frac{\sin\theta(z)}{c(z)}=\frac{\sin\theta_0}{c_0}}$$

Multiplier par $c_0$ donne une autre écriture utile,

$$n(z)\sin\theta(z)=\sin\theta_0.$$

> [!METHODE]
> La constante a une signification : c’est la composante horizontale du vecteur d’onde divisée par la pulsation. La stratification peut changer la composante verticale sans changer cette composante horizontale.

### Q34
> [!INDICATION]
> Suivre un rayon légèrement incliné et examiner comment doit évoluer son sinus si la célérité augmente. Refaire le raisonnement pour un rayon exactement vertical.

#### Solution

Pour une direction initiale inclinée vers la droite, l’invariant impose une augmentation de $\sin\theta$ quand le rayon descend vers des couches de célérité plus grande. La tangente s’éloigne donc de la verticale. Un rayon incliné vers la gauche a le comportement symétrique. Pour $\theta_0=0$, le sinus reste nul : le rayon axial est droit.

```text
surface          O             x →
                /│\
               / │ \
             _/  │  \_
          __/    │    \__
                 ↓ profondeur
```

**La séparation entre rayons croît de plus en plus vite avec la profondeur.** Si une couche exigeait $|\sin\theta|>1$, elle serait inaccessible à ce rayon ; la direction devient horizontale au niveau limite où $|\sin\theta|=1$.

### Q35
> [!INDICATION]
> Traduire la possibilité de poursuivre la descente par une contrainte sur le sinus local à toutes les profondeurs. Quelle valeur extrême de la célérité rend cette contrainte la plus sévère ?

#### Solution

Posons $H=10{,}9\ \mathrm{km}$. Sur toute la colonne, il faut pouvoir réaliser

$$|\sin\theta(z)|=\frac{c(z)}{c_0}|\sin\theta_0|.$$

La condition la plus restrictive est imposée par $c_{\max}=\max_{[0,H]}c$. L’angle de départ limite est ainsi

$$\boxed{\theta_{0,\max}=\arcsin\!\left(\frac{c_0}{c_{\max}}\right)}$$

On prend un angle inférieur à cette limite pour ne pas rencontrer de tangente horizontale avant le fond. Si le maximum est au fond, l’égalité décrit un rayon qui atteint le fond tangentiellement.

Sur la figure 6, l’abscisse de la courbe vaut environ $1545\ \mathrm{m\,s^{-1}}$ à la surface. Elle atteint son maximum d’environ $1650\ \mathrm{m\,s^{-1}}$ au fond. Leur rapport donne **$\theta_{0,\max}\simeq69{,}5^\circ$**.

### Q36
> [!INDICATION]
> Dessiner le petit triangle de côtés $\mathrm dx$ et $\mathrm dz$ le long de la tangente. Attention à l’axe à partir duquel est mesuré l’angle.

#### Solution

Pour un élément de rayon de longueur $\mathrm ds$, les projections horizontale et verticale sont respectivement $\mathrm dx=\mathrm ds\sin\theta$ et $\mathrm dz=\mathrm ds\cos\theta$. Ainsi,

$$\boxed{\frac{\mathrm dz}{\mathrm dx}=\frac{\cos\theta}{\sin\theta}=\cot\theta}$$

Une faible inclinaison par rapport à la verticale doit donner une **grande** valeur absolue de $\mathrm dz/\mathrm dx$ ; c’est un moyen de vérifier le choix entre tangente et cotangente.

### Q37
> [!INDICATION]
> Partir de l’invariant sous la forme utilisant l’indice. Éliminer le cosinus à l’aide d’une identité trigonométrique.

#### Solution

À la surface, $n(0)=1$. L’invariant fournit donc $\sin\theta(z)=\sin\theta_0/n(z)$. La tangente au carré vaut le quotient de $\sin^2\theta$ par $1-\sin^2\theta$. Après substitution :

$$\boxed{\tan^2\theta(z)=\frac{\sin^2\theta_0/n^2(z)}{1-\sin^2\theta_0/n^2(z)}}$$

Le dénominateur s’annule lorsque le rayon devient horizontal, en accord avec le critère de Q35.

### Q38
> [!INDICATION]
> Remplacer l’angle dans la pente de Q36 grâce au résultat précédent. Identifier le cas où la trajectoire ne peut pas se décrire comme une fonction $z(x)$.

#### Solution

En élevant la pente au carré, on doit inverser l’expression de Q37. On trouve

$$\boxed{\left(\frac{\mathrm dz}{\mathrm dx}\right)^2=\frac{n^2(z)}{\sin^2\theta_0}-1}$$

Le signe de la pente, que le carré fait perdre, se choisit ensuite d’après le sens du trajet. Pour un départ vertical, on ne divise pas par $\sin\theta_0$ : la trajectoire est simplement $x=\mathrm{constante}$.

### Q39
> [!INDICATION]
> Pour représenter une branche de profil par la loi la plus simple, choisir deux points éloignés de la même branche. Sur ce graphique, quelle coordonnée est la profondeur ?

#### Solution

On approxime le profil supérieur par une droite entre la surface et $h=1000\ \mathrm m$. Notons $c_h$ la célérité lue à cette dernière profondeur. La loi des deux points donne

$$\boxed{c(z)\simeq c_0+a_1z}$$

avec

$$a_1=\frac{c_h-c_0}{1000\ \mathrm m}.$$

Sur la figure 6, $c_0\simeq1545\ \mathrm{m\,s^{-1}}$ et $c_h\simeq1482\ \mathrm{m\,s^{-1}}$. La diminution de célérité sur les mille premiers mètres donne **$a_1\simeq-6{,}3\times10^{-2}\ \mathrm{s^{-1}}$**. Avec $z$ en mètres, cette droite donne $c(z)\simeq1545-0{,}063\,z$ en $\mathrm{m\,s^{-1}}$.

### Q40
> [!INDICATION]
> Repartir du point de raccord plutôt que de prolonger la droite profonde jusqu’à la surface. Quelle hauteur d’eau sépare le raccord du fond ?

#### Solution

Entre $h$ et $H$, prenons comme points d’appui $(h,c_h)$ et $(H,c(H))$. Une écriture qui garantit la continuité en $h$ est

$$\boxed{c(z)\simeq c_h+a_2(z-h)}$$

avec

$$a_2=\frac{c(H)-c_h}{9900\ \mathrm m}.$$

Entre le minimum et le fond, la figure 6 donne une augmentation de célérité de $1650-1482\simeq168\ \mathrm{m\,s^{-1}}$. Répartie sur $9900\ \mathrm m$, elle donne **$a_2\simeq1{,}7\times10^{-2}\ \mathrm{s^{-1}}$**. Avec $z$ en mètres, la droite raccordée s’écrit $c(z)\simeq1482+0{,}017(z-1000)$ en $\mathrm{m\,s^{-1}}$. Le tracé se rapproche de cette droite après le voisinage du minimum.

### Q41
> [!INDICATION]
> Dans le rayon de courbure fourni, remplacer l’indice et sa dérivée par des expressions faisant intervenir $c$ et sa pente. Quelle propriété géométrique caractérise alors chaque portion du trajet ?

#### Solution

De $n=c_0/c$, on tire

$$\frac{\mathrm dn}{\mathrm dz}=-\frac{c_0}{c^2}\frac{\mathrm dc}{\mathrm dz}.$$

Le facteur $1/c^2$ se retrouve aussi dans $n^2$ et se simplifie dans la formule de l’énoncé. Il reste

$$R(z)=\frac{c_0}{|c'(z)\sin\theta_0|}.$$

Dans chacune des deux couches, la pente est constante. Pour une incidence et des pentes non nulles :

$$\boxed{R_1=\frac{c_0}{|a_1|\,|\sin\theta_0|}}$$

$$\boxed{R_2=\frac{c_0}{|a_2|\,|\sin\theta_0|}}$$

Pour obtenir le centre du cercle dans une couche, notons $a$ la pente de $c(z)$ et posons $b=a\sin\theta_0/c_0$. En dérivant l’invariant, on obtient $\mathrm d(\sin\theta)/\mathrm dz=b$. Comme $\mathrm dx/\mathrm dz=\tan\theta$, il vient $\mathrm d(\cos\theta)/\mathrm dz=-b\tan\theta$. Les coordonnées

$$\begin{aligned}
x_c&=x+\frac{\cos\theta}{b},\\
z_c&=z-\frac{\sin\theta}{b}
\end{aligned}$$

ont donc des dérivées nulles par rapport à $z$. Chaque point du trajet est à distance $1/|b|$ de ce point fixe par l’identité $\sin^2\theta+\cos^2\theta=1$. **Le trajet est un arc de cercle dans chaque couche.** Si la pente change de signe à $h$, le premier arc se courbe dans le sens opposé au second. Ils ont la même tangente au raccord : la continuité de $c$ y assure celle de l’angle par Q33. Si l’on tend vers une pente nulle ou un départ vertical, le rayon de courbure tend vers l’infini, c’est-à-dire vers le cas rectiligne.

### Q42
> [!INDICATION]
> Comparer d’abord le déport horizontal à la profondeur pour estimer l’angle de la corde. Qu’est-ce qui pourrait rendre l’angle de départ différent de celui de la corde ?

> [!INDICATION]
> La pente horizontale par unité de profondeur a une moyenne fixée par les deux extrémités. Utiliser en un point intermédiaire l’invariant de réfraction.

#### Solution

On oriente $x$ de la verticale du bateau vers le sous-marin. Le rayon direct descendant doit parcourir $X=1\ \mathrm{km}$ horizontalement en descendant de $H=10{,}9\ \mathrm{km}$. La corde joignant ses extrémités fait l’angle

$$\alpha=\arctan(X/H)\simeq5{,}24^\circ$$

avec la verticale. Ce n’est pas forcément un majorant : un rayon dont l’inclinaison diminue d’abord dans la couche supérieure peut partir avec un angle supérieur à celui de certaines parties de son trajet.

Plus précisément, $X=\int_0^H\tan\theta(z)\,\mathrm dz$. La fonction intégrée étant continue, il existe une profondeur $z_*$ où $\tan\theta(z_*)=X/H$. À cet endroit l’angle vaut $\alpha$. L’invariant donne, en notant $c_{\min}$ le minimum sur le trajet,

$$\boxed{\sin|\theta_0|=\frac{c_0}{c(z_*)}\sin\alpha\ \le\ \frac{c_0}{c_{\min}}\sin\alpha}$$

Sur la figure 6, le minimum vaut environ $1482\ \mathrm{m\,s^{-1}}$ au voisinage de $1000\ \mathrm m$, d’où $c_0/c_{\min}\simeq1{,}043$. La borne sur l’angle de départ est d’environ $5{,}47^\circ$. **On retient $6^\circ$ comme majorant.**

### Q43
> [!INDICATION]
> Quel choix d’incidence, dans l’intervalle précédent, donne les rayons de courbure les plus petits ? Comparer chaque rayon à l’épaisseur de la couche correspondante.

> [!INDICATION]
> Pour affiner l’orientation, exprimer le déport horizontal couche par couche et envisager l’approximation des petits angles.

#### Solution

Pour $\theta_b=6^\circ$, on a $1/\sin\theta_b\simeq9{,}57$. Les expressions à évaluer sont donc $R_1=9{,}57c_0/|a_1|$ et $R_2=9{,}57c_0/|a_2|$. Pour un angle de départ plus petit, les rayons seraient encore plus grands.

Les pentes de Q39–Q40 donnent

$$\boxed{R_1(\theta_b)\simeq2{,}3\times10^2\ \mathrm{km}}$$

$$\boxed{R_2(\theta_b)\simeq8{,}7\times10^2\ \mathrm{km}}$$

Le changement d’angle sur un arc est le rapport de sa longueur à son rayon. Pour ce rayon quasi vertical, les longueurs des arcs sont proches des épaisseurs des couches. À $6^\circ$ d’incidence, les changements d’angle valent en module environ $0{,}24^\circ$ et $0{,}65^\circ$ dans les deux couches.

**Orientation : viser vers le sous-marin, à environ $5^\circ$ de la verticale descendante.** Un pointage rectiligne est une bonne première approximation, non une condition exacte. En effet, pour de petits angles exprimés en radians, Q33 donne $\tan\theta(z)\simeq[c(z)/c_0]\theta_0$. En imposant le bon déport, on obtient l’amélioration

$$\boxed{\theta_0\simeq\frac{c_0X}{\displaystyle\int_0^H c(z)\,\mathrm dz}}$$

Avec les deux portions affines, l’intégrale se calcule comme la somme des aires de deux trapèzes. La **célérité moyenne sur la profondeur** vaut environ $1561\ \mathrm{m\,s^{-1}}$. La formule donne alors un angle d’environ $5{,}2^\circ$.

## Bilan

- **Identifier ce qui se conserve.** En Q7, les deux bilans éliminent la poussée ; en Q9, un bilan de matière porte sur un cycle entier ; en Q14, les deux courants totaux se compensent ; en Q33, la stratification conserve la lenteur tangentielle.
- **Comparer des grandeurs de même nature.** Pression partielle et pression totale, courant et densité de courant, amplitude et flux d’énergie conduisent à des résultats différents. Les unités et un retour à la définition évitent chacune de ces confusions.
- **Vérifier une approximation avec une échelle.** Le paramètre $\chi_T\rho_0gz$ contrôle le calcul de pression ; le rapport $\omega/\omega_c$ contrôle l’équation de diffusion ; le rapport longueur d’arc/rayon de courbure contrôle l’approximation de visée directe.
- **Rendre une estimation vérifiable.** Justifier le coefficient de traînée par la géométrie retenue. Pour le délai galvanique, lire le point de fonctionnement après pondération des courbes. Pour une pente, indiquer les deux points lus sur le profil.
