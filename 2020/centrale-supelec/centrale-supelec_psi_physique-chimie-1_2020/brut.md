# Centrale-Supélec PSI — Physique-chimie 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve étudie le stockage d’électricité par pompage thermique (SEPT). La partie I établit le bilan de travail de l’argon en charge puis en décharge. La partie II étudie les régénérateurs : empilement des grains, échanges gaz-solide, diffusion thermique et mesure de conductivité par fil chaud. On compte positivement le travail et la chaleur **reçus par le gaz**. Les rapports de températures s’écrivent en kelvins.

## Partie I — Analyse thermodynamique du procédé SEPT

## I.A — Schématisation simplifiée du procédé

### Q1
#### Solution

Soient $Q_H$ et $Q_B$ les chaleurs reçues des sources chaude et froide et $W$ le travail reçu sur un cycle. Les deux principes donnent
$$
\begin{aligned}
W+Q_H+Q_B&=0,\\
\frac{Q_H}{T_H}+\frac{Q_B}{T_B}&=-S_{\mathrm{créée}}\leq 0.
\end{aligned}
$$
En stockage, $Q_H<0$, $Q_B>0$ et $W>0$. L’effet utile d’une pompe à chaleur est la chaleur livrée à la source chaude. Comme $Q_B\leq (-Q_H)T_B/T_H$,
$$\boxed{\mathrm{COP}_{\mathrm{ch}}=\frac{-Q_H}{W}\leq\frac{T_H}{T_H-T_B}}$$
Le maximum est atteint pour un cycle réversible, notamment avec échanges de chaleur sans écart fini de température et sans dissipation mécanique.

### Q2
#### Solution

En mode moteur, $Q_H>0$, $Q_B<0$ et $W<0$. L’efficacité rapporte le travail fourni à la chaleur prélevée à la source chaude. L’inégalité de Q1 donne $Q_B/Q_H\leq -T_B/T_H$, d’où
$$\boxed{\eta_{\mathrm m}=\frac{-W}{Q_H}=1+\frac{Q_B}{Q_H}\leq 1-\frac{T_B}{T_H}}$$
L’égalité caractérise là encore le fonctionnement réversible entre les deux mêmes températures.

### Q3
#### Solution

Si le moteur reprend toute la chaleur déposée à chaud par la pompe et si les deux cycles sont réversibles, le rapport du travail rendu au travail investi vaut
$$\boxed{\frac{W_{\mathrm{rendu}}}{W_{\mathrm{investi}}}=\eta_{\mathrm{m,Carnot}}\,\mathrm{COP}_{\mathrm{ch,Carnot}}=1}$$
Les transferts à la source froide se compensent aussi. **C’est le travail de charge qui est intégralement récupéré**, non la totalité de la chaleur chaude qui est transformée en travail.

### Q4
#### Solution

Dans le plan d’abscisse $s$ et d’ordonnée $T$, les isothermes sont horizontales et les adiabatiques réversibles verticales :

```text
          Stockage                      Déstockage
T ↑                               T ↑
TH     B ←──────── C              TH     B ────────→ C
       ↓           ↑                     ↑           ↓
TB     A ────────→ D              TB     A ←──────── D
       └────────────→ s                  └────────────→ s
```

Sur l’isotherme chaude, le gaz cède de la chaleur en stockage ($s$ décroît) et en reçoit en déstockage ($s$ croît). **Le cycle moteur est horaire.**

## I.B — Étude de la phase de stockage

### Q5
#### Solution

Le cycle idéal de stockage se construit ainsi, dans l’ordre de circulation :

| Trajet | Élément | Tracé dans le plan $(s,T)$ |
|---|---|---|
| $2n\to1\,\mathrm{is}$ | Compresseur | Vertical vers le haut |
| $1\,\mathrm{is}\to0n$ | Enceinte H | Isobare $P_H$ vers le bas et la gauche |
| $0n\to3\,\mathrm{is}$ | Turbine | Vertical vers le bas |
| $3\,\mathrm{is}\to2n$ | Enceinte B | Isobare $P_B$ vers le haut et la droite |

Les points $0n$ et $3\,\mathrm{is}$ sont sur la verticale de gauche ; $1\,\mathrm{is}$ et $2n$ sur celle de droite. Les deux isobares sont croissantes, car $\mathrm ds=c_p\,\mathrm dT/T$ à pression constante ; **l’isobare haute pression est au-dessus de l’autre**.

### Q6
#### Solution

Depuis la même entrée, la compression adiabatique réelle crée de l’entropie alors que la compression isentropique n’en crée pas. À la même pression finale $P_H$, la différence d’entropie vaut $c_p\ln(T_1/T_{1\,\mathrm{is}})$. Ainsi
$$\boxed{T_1\geq T_{1\,\mathrm{is}}}$$
L’inégalité est stricte pour un compresseur irréversible.

### Q7
#### Solution

En régime permanent, pour une turbomachine adiabatique avec variations d’énergies cinétique et potentielle négligeables, le travail massique d’arbre **reçu** est $w=h_s-h_e$. Ce bilan vaut pour la machine réelle comme pour la machine isentropique. Les définitions donnent
$$\boxed{\eta_{cs}=\frac{h_{sc\,\mathrm{is}}-h_{ec}}{h_{sc}-h_{ec}}}$$
$$\boxed{\eta_{ts}=\frac{h_{et}-h_{st}}{h_{et}-h_{st\,\mathrm{is}}}}$$
Dans la turbine, les deux travaux reçus sont négatifs ; le second quotient est écrit avec les chutes d’enthalpie positives.

### Q8
#### Solution

La loi de Laplace donne $T_{1\,\mathrm{is}}=\Psi T_{2n}$ et $T_{3\,\mathrm{is}}=T_{0n}/\Psi$. Comme $\Delta h=c_p\Delta T$, les deux rendements de Q7 donnent
$$\boxed{T_1=T_{2n}\left(1+\frac{\Psi-1}{\eta_{cs}}\right)}$$
$$\boxed{T_3=T_{0n}\left(1-\eta_{ts}\frac{\Psi-1}{\Psi}\right)}$$

### Q9
#### Solution

La turbine restitue une partie du travail nécessaire au compresseur. Le moteur doit donc apporter la **somme algébrique** des deux travaux reçus par unité de masse d’argon :
$$\boxed{e_s=w_c+w_t=c_p\big[(T_1-T_{2n})+(T_3-T_{0n})\big]}$$

### Q10
#### Solution

La hausse de température au compresseur vaut $T_{2n}(\Psi-1)/\eta_{cs}$ et la chute à la turbine vaut $T_{0n}\eta_{ts}(\Psi-1)/\Psi$. Par différence,
$$\boxed{e_s=c_p(\Psi-1)\left(\frac{T_{2n}}{\eta_{cs}}-\frac{\eta_{ts}T_{0n}}{\Psi}\right)}$$

### Q11
#### Solution

La relation de Mayer massique et $\gamma=c_p/c_v$ donnent, avec $M=0{,}0400\ \mathrm{kg\,mol^{-1}}$,
$$c_p=\frac{\gamma R}{(\gamma-1)M}\simeq 518\ \mathrm{J\,kg^{-1}\,K^{-1}}.$$
Pour les paramètres de **cette question**, le facteur multipliant $c_p$ en Q10 vaut environ $343\ \mathrm K$. Ainsi
$$\boxed{e_s\simeq 1{,}78\times10^5\ \mathrm{J\,kg^{-1}}}$$

## I.C — Positionnement du procédé SEPT par rapport aux autres modes de stockage

### Q12
#### Solution

Sur le diagramme puissance-capacité, le SEPT se place dans le domaine des **fortes puissances et des grandes énergies** : échelle des dizaines de mégawatts et du gigawattheure ou davantage. Il est voisin du CAES ; l’hydraulique gravitaire peut atteindre des puissances nettement supérieures. Les batteries représentées sont à plus petite échelle. Le SMES mobilise une puissance élevée pour une capacité bien plus faible ; l’hydrogène représenté se distingue notamment par une puissance moindre. Le SEPT vise un transfert d’énergie à l’échelle d’un réseau, plutôt qu’une impulsion brève de puissance.

### Q13
#### Solution

En charge, la puissance nette est $P_s=\dot m e_s$. À l’échelle de $10^7$ à $10^8\ \mathrm W$, la Q11 donne
$$\boxed{\dot m=\frac{P_s}{e_s}\sim 6\times10^1\ \text{à}\ 6\times10^2\ \mathrm{kg\,s^{-1}}}$$
On retiendra **quelques centaines de kilogrammes par seconde** pour une puissance de quelques dizaines de mégawatts, non un débit nominal précis déduit de la figure 4.

### Q14
#### Solution

Le volume des pores est $\varepsilon V_e$, où $V_e$ comprend déjà les deux enceintes. Ainsi
$$\boxed{m_{\mathrm{Ar}}=\rho_{\mathrm{Ar}}\varepsilon V_e=1{,}44\times10^4\ \mathrm{kg}}$$

### Q15
#### Solution

L’énergie de la batterie est $12\times 50=600\ \mathrm{Wh}$. Rapportée à sa masse :
$$\boxed{e_{\mathrm{batt}}=60\ \mathrm{Wh\,kg^{-1}}=2{,}16\times10^5\ \mathrm{J\,kg^{-1}}}$$
Le lit solide a pour masse $\rho_s(1-\varepsilon)V_e=3{,}0\times10^7\ \mathrm{kg}$ ; la masse d’argon est négligeable devant elle. Hors enveloppes et machines, pour une capacité $E$,
$$\boxed{e_{\mathrm{SEPT}}\simeq 1{,}2\times10^5\,\frac{E}{1\ \mathrm{GWh}}\ \mathrm{J\,kg^{-1}}}$$
À l’échelle de $1\ \mathrm{GWh}$, cohérente avec celle des énergies de la figure 10, on trouve **environ $33\ \mathrm{Wh\,kg^{-1}}$, du même ordre que la batterie**. La comparaison dépend de la capacité associée au volume retenu : à $10\ \mathrm{GWh}$ pour cette même masse, le résultat serait dix fois plus élevé.

## I.D — Étude de la phase de déstockage

### Q16
#### Solution

À rapport $\Psi$ inchangé, le compresseur de déstockage reçoit le gaz à $T_3$ et la turbine le reçoit à $T_1$. On multiplie donc $T_3$ par $1+(\Psi-1)/\eta_{cd}$ et $T_1$ par $1-\eta_{td}(\Psi-1)/\Psi$. Avec Q8 :
$$\boxed{T_{0d}=T_{0n}\left(1+\frac{\Psi-1}{\eta_{cd}}\right)\left(1+\frac{\eta_{ts}(1-\Psi)}{\Psi}\right)}$$
$$\boxed{T_{2d}=T_{2n}\left(1+\frac{\Psi-1}{\eta_{cs}}\right)\left(1+\frac{\eta_{td}(1-\Psi)}{\Psi}\right)}$$

### Q17
#### Solution

Pour $\Psi>1$ et des rendements dans $]0,1]$, tout facteur de compression est au moins égal à $\Psi$ et tout facteur de détente au moins égal à $1/\Psi$. Les facteurs sont positifs ; chacun des produits de Q16 est donc au moins égal à un :
$$\boxed{T_{0d}\geq T_{0n}}$$
$$\boxed{T_{2d}\geq T_{2n}}$$

### Q18
#### Solution

À rapport de pression non trivial, l’égalité à l’extrémité $0$ exige $\eta_{ts}=\eta_{cd}=1$ ; celle à l’extrémité $2$ exige $\eta_{cs}=\eta_{td}=1$. Il faudrait donc **quatre transformations isentropiques**, limite irréalisable exactement dans les machines réelles. Le cas dégénéré $\Psi=1$ donne aussi les égalités, mais aucun travail de compression ou de détente.

### Q19
#### Solution

**Intercaler des refroidisseurs entre les sorties des turbomachines et les entrées des régénérateurs** en déstockage. Un circuit secondaire, à température suffisamment basse, emporte la chaleur excédentaire : après le compresseur il ramène $T_{0d}$ à $T_{0n}$ ; après la turbine il ramène, si nécessaire, $T_{2d}$ à $T_{2n}$. La chaleur peut être rejetée à l’extérieur ou valorisée.

### Q20
#### Solution

À $\Psi$ identique, Q17 donne $T_{2d}>T_{2n}$ dès que la compression chaude de stockage ou la détente chaude de déstockage est irréversible. À $T_1$ fixé, il faut une détente plus poussée pour atteindre la consigne. **Les rapports de pression de dimensionnement diffèrent** ; dans l’architecture à rapports nominaux fixés du sujet, il faut deux paires de turbomachines adaptées à leurs modes respectifs.

### Q21
#### Solution

Posons $k=\Psi-1$. La consigne $T_{2d}/T_1=T_{2n}/T_1$ donne
$$1-\eta_{td}(1-1/\Psi_d)=\frac{\eta_{cs}}{\eta_{cs}+k}.$$
En isolant $\Psi_d$ :
$$\boxed{\Psi_d=\frac{\eta_{td}(\eta_{cs}+\Psi-1)}{\eta_{td}(\eta_{cs}+\Psi-1)-(\Psi-1)}}$$
Le dénominateur doit être positif pour une solution finie. Dans la limite réversible $\eta_{cs}=\eta_{td}=1$, on retrouve $\Psi_d=\Psi$.

### Q22
#### Solution

La condition de Q21 s’écrit
$$1-\frac{1}{\Psi_d}=\frac{k}{\eta_{td}(\eta_{cs}+k)}\geq\frac{k}{1+k}=1-\frac{1}{\Psi}.$$
Ainsi $\Psi_d\geq\Psi$. Le rapport physique $P_H/P_B$ est la puissance $\gamma/(\gamma-1)$ de ce paramètre. **Le rapport de pression est donc supérieur au déstockage**, strictement si l’une des deux machines chaudes est irréversible.

### Q23
#### Solution

Le travail reçu est la somme de celui du compresseur froid et de celui de la turbine chaude :
$$e_d=c_p\big[(T_{0d}-T_3)+(T_{2d}-T_1)\big].$$
Avec les rendements de déstockage,
$$\boxed{e_d=c_p(\Psi_d-1)\left(\frac{T_3}{\eta_{cd}}-\frac{\eta_{td}T_1}{\Psi_d}\right)}$$
$T_3$ et $T_1$ sont donnés en Q8. En mode moteur $e_d<0$. Quand $T_{2d}=T_{2n}$, l’addition des bilans donne aussi $e_s+e_d=c_p(T_{0d}-T_{0n})$.

### Q24
#### Solution

Prenons $T_{0n}=300\ \mathrm K$, $k=\Psi-1=0{,}55$ et les quatre rendements égaux à $\eta$. Posons $X=T_1-T_{2n}=kT_1/(\eta+k)$, $Y=T_{0n}-T_3$ et $Z=T_{0d}-T_3$. Alors
$$\Gamma=\frac{X-Z}{X-Y}.$$
Pour $e_s>0$, atteindre au moins $90\,\%$ équivaut à $X\geq 10Z-9Y$. On calcule $Y=\eta kT_{0n}/\Psi$ et $Z=(\Psi_d-1)T_3/\eta$ avec Q21. On obtient :

| $\eta$ | Température chaude minimale pour $90\,\%$ |
|---|---:|
| $0{,}94$ | environ $1\,013\,^\circ\mathrm C$ |
| $0{,}96$ | environ $660\,^\circ\mathrm C$ |
| $0{,}98$ | environ $333\,^\circ\mathrm C$ |

**Au plafond de $1\,000\,^\circ\mathrm C$, le seuil est $\eta\simeq 0{,}941$**. Il faut donc un peu plus de $94\,\%$ de rendement isentropique commun ; parmi les valeurs espacées de $0{,}02$ de la figure 7, $0{,}96$ convient, à condition que $T_1$ soit assez élevée.

### Q25
#### Solution

À $\eta<1$ fixé, $Z-Y=T_{0d}-T_{0n}>0$ ne dépend pas de $T_1$. Or $\Gamma=1-(Z-Y)/(X-Y)$ croît avec $T_1$ puisque $X$ augmente. **Une machine de moindre rendement isentropique doit supporter une température chaude plus élevée pour la même récupération**. Inversement, améliorer $\eta$ permet d’abaisser la température admissible exigée, comme le montrent les seuils de Q24.

### Q26
#### Solution

Le rendement réel est aussi réduit par les **pertes électriques et mécaniques** du moteur-générateur et des transmissions, la consommation des auxiliaires, les pertes de charge dans les lits et les conduites, les échanges thermiques avec l’extérieur et les irréversibilités des régénérateurs (écarts gaz-solide, diffusion qui étale les fronts).

## Partie II — Analyse de quelques caractéristiques des régénérateurs

## II.A — Influence de la porosité du milieu

### Q27
#### Solution

Pour des sphères de rayon $R$, la maille cubique simple compte une sphère et a pour arête $2R$. Sa porosité est
$$\boxed{\varepsilon_{\mathrm{CS}}=1-\frac{\pi}{6}\simeq 0{,}476}$$
La maille cubique à faces centrées (CFC) compte $8/8+6/2=4$ sphères. Le contact se fait sur la diagonale d’une face : $a\sqrt{2}=4R$. Ainsi
$$\boxed{\varepsilon_{\mathrm{CFC}}=1-\frac{\pi}{3\sqrt{2}}\simeq 0{,}260}$$
La CFC est **compacte** : ses couches de sphères jointives sont emboîtées, chaque sphère a douze voisines au contact et la fraction solide atteint la compacité maximale des sphères identiques, environ $0{,}740$.

### Q28
#### Solution

**Le cubique simple** donne environ $48\,\%$ de vide, bien plus proche de l’optimum annoncé de $50\,\%$ que les $26\,\%$ de la CFC. Un versement en vrac ne garantit pas cet ordre cubique.

## II.B — Influence d’autres paramètres

**II.B.1) Fronts thermiques et influence du coefficient d’échange**

### Q29
#### Solution

En charge de l’enceinte H, le fluide chauffe le solide. **L’écart local $T_f-T_s$ dans la zone de transition se réduit quand $h$ augmente** : la densité de flux échangée vaut $h(T_f-T_s)$ et un même flux peut être transmis avec un écart plus petit. Le solide suit plus rapidement l’évolution du gaz.

### Q30
#### Solution

Avec un meilleur échange, le gaz se refroidit sur une plus courte distance au contact du solide encore froid : **le front est plus étroit**. Sa partie tiède atteint la sortie plus tard. Avant que la température de sortie dépasse la valeur admissible, une plus grande fraction du lit a donc pu être portée près de $T_1$ ; le stockage peut durer plus longtemps et emmagasiner davantage d’énergie.

### Q31
#### Solution

Pour une densité de flux $j=h(T_f-T_s)$ du fluide vers le solide, la production d’entropie par unité de surface et de temps vaut
$$\dot s_{\mathrm{créée},A}=j\left(\frac{1}{T_s}-\frac{1}{T_f}\right)=\frac{j^2}{hT_sT_f}.$$
L’échange réversible exige des **températures localement égales à un infiniment petit près**. À flux non nul fixé, cela requiert la limite $h\to\infty$. À $h$ fini et températures exactement égales, le flux est nul.

**II.B.2) Influence de la largeur des enceintes**

### Q32
#### Solution

À hauteur, porosité et débit fixés, la vitesse dans les pores varie comme $1/L_e^2$. Une enceinte plus large allonge le temps de séjour, augmente la surface de grains disponible et diminue les pertes de charge. La surface latérale par unité de volume diminue également comme $4/L_e$. **Ces effets favorisent une hausse du rendement, puis un gain limité lorsque l’échange est déjà efficace.** Il s’agit de la tendance à paramètres comparables ; les axes seuls de la figure 12 ne permettent pas d’en préciser l’allure.

**II.B.3) Influence du débit massique de gaz**

### Q33
#### Solution

À géométrie fixée, augmenter $\dot m$ réduit le temps de séjour et accroît les pertes de charge. La capacité d’échange rapportée au débit thermique est $hA_{\mathrm{int}}/(\dot m c_p)$, avec $A_{\mathrm{int}}$ la surface gaz-solide. **Si $h$ est fixé ou croît moins vite que $\dot m$, l’échange par kilogramme devient moins complet ; un fort débit pénalise alors le rendement**, même s’il augmente la puissance. L’amélioration possible de $h$ et le raccourcissement des cycles peuvent jouer en sens contraire. La courbe de la figure 13 n’est pas conservée dans l’extrait.

## II.C — Évolution thermique des enceintes pendant les pauses

### Q34
#### Solution

La loi de Fourier donne, en valeur absolue,
$$E_{\mathrm{diff}}\simeq \lambda S\left|\frac{\mathrm dT}{\mathrm dz}\right|\Delta t.$$
Avec la conductivité **effective** du lit, $S=L_e^2=100\ \mathrm{m^2}$ et $\Delta t=86\,400\ \mathrm s$, d’où
$$\boxed{E_{\mathrm{diff}}\simeq 5{,}2\times10^7\ \mathrm J\simeq 3{,}0\times10^{-5}\,U}$$
Si l’on modélise la conduction uniquement dans le réfractaire et attribue $\lambda$ au solide seul, $S\simeq(1-\varepsilon)L_e^2$ donne $2{,}9\times10^7\ \mathrm J$, soit $1{,}7\times10^{-5}\,U$. **La redistribution axiale sur une journée est faible à l’échelle de l’énergie interne** ; ce n’est pas nécessairement une fuite hors de l’enceinte.

## II.D — Notions sur les modèles de conductivité effective d’un milieu poreux

### Q35
#### Solution

En parallèle, les deux phases ont même longueur et même différence de température ; les flux s’additionnent avec les fractions de section $1-\varepsilon$ et $\varepsilon$. En série, le flux est commun et les résistances s’additionnent avec les fractions de longueur $1-\varepsilon$ et $\varepsilon$. Par suite,
$$\boxed{\lambda_{\parallel}=(1-\varepsilon)\lambda_s+\varepsilon\lambda_g}$$
$$\boxed{\lambda_{\mathrm{série}}=\left(\frac{1-\varepsilon}{\lambda_s}+\frac{\varepsilon}{\lambda_g}\right)^{-1}}$$
Les deux lois rendent $\lambda_s$ pour $\varepsilon=0$, $\lambda_g$ pour $\varepsilon=1$ et la conductivité commune lorsque $\lambda_s=\lambda_g$.

### Q36
#### Solution

La différence se factorise :
$$\lambda_{\parallel}-\lambda_{\mathrm{série}}=\frac{\varepsilon(1-\varepsilon)(\lambda_s-\lambda_g)^2}{\varepsilon\lambda_s+(1-\varepsilon)\lambda_g}\geq 0.$$
Le dénominateur est positif. **La borne inférieure est $\lambda_{\mathrm{série}}$ et la borne supérieure $\lambda_{\parallel}$**, distinctes pour deux phases présentes de conductivités différentes.

### Q37
#### Solution

Avec $\varepsilon=0{,}47$, la borne série est l’inverse de $0{,}53/0{,}40+0{,}47/0{,}018$ en unités SI. La borne parallèle s’obtient par moyenne arithmétique pondérée :
$$\boxed{\lambda_{\min}\simeq 0{,}036\ \mathrm{W\,m^{-1}\,K^{-1}}}$$
$$\boxed{\lambda_{\max}\simeq 0{,}22\ \mathrm{W\,m^{-1}\,K^{-1}}}$$

## II.E — Mesure de la conductivité thermique effective du milieu granulaire utilisé pour les enceintes du procédé SEPT

### Q38
#### Solution

Dans le matériau, hors du fil, il n’y a pas de production volumique. La conservation locale de l’énergie donne $\rho c_p\,\partial_t T=-\operatorname{div}\vec j$, avec $\vec j=-\lambda\,\operatorname{grad}T$. L’invariance en $z$ et en $\theta$ conduit à
$$\boxed{\frac{\partial T}{\partial t}=\frac{\alpha}{r}\frac{\partial}{\partial r}\left(r\frac{\partial T}{\partial r}\right),\qquad r>r_0}$$
Ici $\alpha=\lambda/(\rho c_p)$. Initialement $T=T_0$, et loin du fil le matériau reste à $T_0$ à temps fini.

### Q39
#### Solution

Sur une distance $d$ affectée en un temps $t$, l’équation de diffusion donne en ordre de grandeur $\Delta T/t\sim\alpha\Delta T/d^2$. Donc
$$\boxed{d(t)\sim\sqrt{\alpha t}}$$

### Q40
#### Solution

La puissance sortant du fil par unité de longueur traverse une aire latérale $2\pi r_0$ par unité de longueur. Par la loi de Fourier :
$$\boxed{\frac{\partial T}{\partial r}(r_0,t)=-\frac{\varphi_L}{2\pi\lambda r_0}\quad(t>0)}$$

### Q41
#### Solution

Le développement de $E(x)$ s’applique pour $r_0^2/(4\alpha t)\ll 1$. Aux temps $t\gg r_0^2/(4\alpha)$,
$$\boxed{T(r_0,t)\simeq T_0+\frac{\varphi_L}{4\pi\lambda}\left[\ln\left(\frac{4\alpha t}{r_0^2}\right)-\gamma\right]}$$
La constante $\gamma$ de ce développement n’est pas le coefficient isentropique de l’argon.

### Q42
#### Solution

Pour $x=\ln(t/t_\ast)$, où $t_\ast=1\ \mathrm s$, Q41 prévoit **une droite $\Delta T=ax+b$ aux temps longs**, de pente $a=\varphi_L/(4\pi\lambda)>0$. C’est la représentation et le type de régression annoncés en figure 16. L’accord se vérifie par l’alignement des points aux grandes abscisses, non par un passage obligé à l’origine. Les écarts des points à la droite ne sont pas lisibles dans l’extraction.

### Q43
#### Solution

Avec $l=0{,}20\ \mathrm m$, la puissance linéique est $\varphi_L=\varphi/l=3{,}2\ \mathrm{W\,m^{-1}}$. Si $a$ est la pente lue en kelvins par unité de logarithme,
$$\boxed{\lambda=\frac{\varphi}{4\pi l a}\simeq \frac{0{,}255}{a/\mathrm K}\ \mathrm{W\,m^{-1}\,K^{-1}}}$$
Les étendues des axes sont $25\ \mathrm K$ et $5$ unités de logarithme. Une pente de leur rapport, $5\ \mathrm K$, **donnerait** environ $5\times10^{-2}\ \mathrm{W\,m^{-1}\,K^{-1}}$ ; ce rapport d’échelles n’est pas une mesure de pente. L’ordre attendu d’après Q37 est $10^{-1}\ \mathrm{W\,m^{-1}\,K^{-1}}$ ; une estimation expérimentale indépendante nécessite le tracé de la droite.

### Q44
#### Solution

**Le test de cohérence est l’appartenance à l’intervalle série-parallèle**, soit environ $[0{,}036\,;\,0{,}22]\ \mathrm{W\,m^{-1}\,K^{-1}}$ pour le lit sable-argon spécifié. Cela correspond à une pente entre environ $1{,}2$ et $7{,}0\ \mathrm K$. Une pente de quelques kelvins dans cette plage serait cohérente avec un milieu poreux à chemins de conduction mixtes. Sans les coordonnées de la régression, on ne peut pas conclure plus précisément sur la mesure.

## Bilan

Le stockage idéalement réversible restitue tout le travail investi. Dans le cycle de Brayton réel, une masse d’argon reçoit en charge environ $180\ \mathrm{kJ\,kg^{-1}}$ avec les paramètres de Q11. Fermer le cycle en température à l’extrémité chaude impose une détente plus poussée au déstockage. Dans les régénérateurs, il faut distinguer l’échange gaz-solide, souhaité pendant la circulation, de la diffusion axiale, qui étale le front pendant les pauses. La pente de l’échauffement du fil en fonction de $\ln(t/t_\ast)$ mesure la conductivité effective du lit.
