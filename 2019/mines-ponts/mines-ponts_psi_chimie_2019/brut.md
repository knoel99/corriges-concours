# Mines-Ponts PSI — Chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Les batteries lithium-soufre » comporte 20 questions, à traiter en 1 h 30 sans calculatrice. Elle étudie successivement la décharge théorique, les intermédiaires soufrés observables en solution, la navette des polysulfures à la recharge et l'emploi d'un électrolyte solide. Dans le texte fourni, certaines graduations sont conservées sans les courbes : les lectures conditionnelles sont distinguées des résultats de calcul.

## Soufre et décharge théorique

### Q1
#### Solution

Le soufre possède 16 électrons. Sa configuration fondamentale est :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^4}$$

En gagnant deux électrons, il complète la sous-couche $3p$ et forme **l'ion sulfure $\mathrm{S}^{2-}$**, de configuration électronique identique à celle de l'argon.

### Q2
#### Solution

Le volume de la maille est $abc=3{,}12\times10^{-21}\ \mathrm{cm^3}$. Sa masse vaut à la fois $\rho abc$ et $16kM(\mathrm S)/N_A$. Ainsi :

$$
\begin{aligned}
k&=\frac{\rho abcN_A}{16M(\mathrm S)}\\
&\simeq 7{,}7.
\end{aligned}
$$

Les données étant arrondies et $k$ entier, **$k=8$ : la maille contient 16 molécules $\mathrm S_8$.**

### Q3
#### Solution

Pour une mole de sulfure de lithium formée, la décharge s'écrit :

$$\boxed{2\,\mathrm{Li(s)}+\tfrac18\,\mathrm{S_8(s)}\longrightarrow \mathrm{Li_2S(s)}}$$

Deux électrons sont échangés. L'entropie tabulée pour $\mathrm{S(s)}$ se rapporte à une mole d'atomes de soufre. À 298 K :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=-441\ \mathrm{kJ\,mol^{-1}},\\
\Delta_{\mathrm r}S^\circ&=(63-32{,}1-2\times29{,}1)\ \mathrm{J\,mol^{-1}\,K^{-1}}\\
&=-27{,}3\ \mathrm{J\,mol^{-1}\,K^{-1}},\\
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&\simeq-433\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

$$\boxed{U^\circ=-\frac{\Delta_{\mathrm r}G^\circ}{2F}\simeq 2{,}24\ \mathrm V}$$

La tension est inférieure aux $3{,}6\ \mathrm V$ d'une batterie Li-ion. Ce seul résultat ne détermine pas l'énergie stockée par unité de masse.

### Q4
#### Solution

Une mole d'atomes de soufre capte deux moles d'électrons. La capacité rapportée à la masse de **soufre actif**, à l'exclusion du carbone, vaut :

$$\boxed{q_{\mathrm{th}}=\frac{2F}{3600\,M(\mathrm S)}\simeq 1{,}68\ \mathrm{Ah\,g^{-1}}}$$

Cela représente environ $1\,680\ \mathrm{mAh\,g^{-1}}$, soit **5,6 fois** les $300\ \mathrm{mAh\,g^{-1}}$ de la comparaison.

### Q5
#### Solution

Sur la base d'une mole d'atomes de soufre, les volumes des solides actifs sont :

$$
\begin{aligned}
V_{\mathrm{chargé}}&=\frac{M(\mathrm S)}{\rho_{\mathrm S}}+\frac{2M(\mathrm{Li})}{\rho_{\mathrm{Li}}}\\
&\simeq 41{,}7\ \mathrm{cm^3},\\
V_{\mathrm{déchargé}}&=\frac{M(\mathrm S)+2M(\mathrm{Li})}{\rho_{\mathrm{Li_2S}}}\\
&\simeq 27{,}1\ \mathrm{cm^3}.
\end{aligned}
$$

$$\boxed{\frac{V_{\mathrm{déchargé}}-V_{\mathrm{chargé}}}{V_{\mathrm{chargé}}}\simeq-35\,\%}$$

Cette contraction totale s'accompagne d'une **expansion locale** à l'électrode de soufre : $15{,}2\ \mathrm{cm^3}$ de soufre donnent $27{,}1\ \mathrm{cm^3}$ de sulfure. Les cycles peuvent donc dégrader les contacts mécaniques et électriques.

## Première décharge et espèces dissoutes

### Q6
#### Solution

Notons $\nu_f$ le nombre final d'électrons échangés par atome de soufre. La réduction théorique en sulfure en échange deux, d'où :

$$\boxed{\frac{q_{\mathrm{récupérée}}}{q_{\mathrm{th}}}=\frac{\nu_f}{2}}$$

**Si la courbe se termine à $\nu_f\simeq1{,}5$, la fraction récupérée est de 75 %.** La graduation $1{,}5$ est visible dans l'extraction, mais pas le point terminal qui permettrait de confirmer cette lecture.

### Q7
#### Solution

À la fin du premier plateau, chaque groupe de $p$ atomes a capté deux électrons : l'abscisse de la rupture est $\nu_1=2/p$. L'intermédiaire désigné par le suivi à 425 nm des Q9–Q10 est $\mathrm S_4^{2-}$ : **$p=4$**, ce qui correspond à $\nu_1=0{,}5$. Le premier plateau s'écrit :

$$\boxed{\mathrm S_8^0+4e^-\longrightarrow 2\,\mathrm S_4^{2-}}$$

Au deuxième plateau, les deux réductions possibles ont pour bilans :

$$
\begin{aligned}
\mathrm S_4^{2-}+2e^-&\longrightarrow 2\,\mathrm S_2^{2-},\\
\mathrm S_4^{2-}+6e^-&\longrightarrow 4\,\mathrm S^{2-}.
\end{aligned}
$$

Pour $\nu_f=1{,}5$, quatre atomes ont capté six électrons en tout, dont deux au premier plateau. Le mélange final contient alors deux ions sulfure et un ion disulfure pour quatre atomes de soufre. Le bilan du deuxième plateau devient, **sous cette condition de lecture** :

$$\boxed{\mathrm S_4^{2-}+4e^-\longrightarrow 2\,\mathrm S^{2-}+\mathrm S_2^{2-}}$$

### Q8
#### Solution

À des charges débitées connues, enregistrer le spectre UV-visible de l'électrolyte, de préférence dans une cellule optique en fonctionnement. Faire le blanc avec l'électrolyte sans espèces soufrées. Étalonner dans le même milieu les coefficients d'absorption molaire des espèces aux longueurs d'onde choisies. Pour une épaisseur traversée $\ell$, l'absorbance corrigée du blanc vérifie :

$$\boxed{A(\lambda_j)=\ell\sum_i\varepsilon_i(\lambda_j)c_i}$$

Déterminer les concentrations à partir d'au moins autant de mesures indépendantes que d'espèces inconnues. **Les maxima ne suffisent pas à un dosage** : des bandes proches, notamment à 425 et 435 nm, peuvent se recouvrir. L'analyse suppose des spectres étalons discernables, un milieu suffisamment dilué et peu diffusant. Elle ne dose pas les solides ; un prélèvement ou une dilution peut en outre déplacer les équilibres entre polysulfures.

### Q9
#### Solution

Il y a $4\times6+2=26$ électrons de valence. Une structure de Lewis à trois liaisons simples est :

$$\boxed{{}^{-}\mathrm S{-}\mathrm S{-}\mathrm S{-}\mathrm S^{-}}$$

Chaque soufre terminal porte **trois doublets non liants** et une charge formelle $-1$ ; chaque soufre intérieur porte **deux doublets non liants** et une charge formelle nulle.

### Q10
#### Solution

À 425 nm, on suit principalement $\mathrm S_4^{2-}$, sous réserve des recouvrements de bandes. Dans le modèle, cet ion est produit au premier plateau puis consommé au second. **Sa contribution à l'absorbance doit croître, passer par un maximum à la jonction des plateaux puis décroître jusqu'à zéro.**

Si 100 % désigne la décharge effectivement réalisée, le maximum est attendu à la fraction $\nu_1/\nu_f$, soit vers **un tiers** pour $\nu_1=0{,}5$ et $\nu_f=1{,}5$. Sur une échelle rapportée à la capacité théorique, il serait à **25 %**. Un maximum décalé ou un signal résiduel demanderait de considérer d'autres espèces ou des réactions simultanées. Le tracé d'absorbance manque dans l'extraction : la comparaison expérimentale ne peut pas être tranchée.

## Recharge et navette des polysulfures

### Q11
#### Solution

```text
Électrode de soufre (+)       Électrolyte       Électrode de lithium (−)
                          longs S_L²⁻  ─────→
                          courts S_c²⁻ ←─────
                          Li⁺ utile    ─────→
Circuit externe : soufre → e⁻ vers le (+) du chargeur ;
                  (−) du chargeur → e⁻ vers le lithium.
```

En recharge, l'oxydation utile a lieu au soufre et le dépôt de lithium à l'autre électrode :

$$
\begin{aligned}
\mathrm{Li_2S(s)}&\longrightarrow \tfrac18\,\mathrm{S_8(s)}+2\,\mathrm{Li}^++2e^-,\\
\mathrm{Li}^++e^-&\longrightarrow\mathrm{Li(s)}.
\end{aligned}
$$

Pour deux longueurs représentatives $L>c$, la **réaction parasite au lithium** et la **régénération au soufre** s'écrivent respectivement :

$$
\begin{aligned}
c\,\mathrm S_L^{2-}+2(L-c)\,\mathrm{Li(s)}&\longrightarrow L\,\mathrm S_c^{2-}+2(L-c)\,\mathrm{Li}^+,\\
L\,\mathrm S_c^{2-}&\longrightarrow c\,\mathrm S_L^{2-}+2(L-c)e^-.
\end{aligned}
$$

Les longs sont donc régénérés après avoir consommé du lithium métallique. **Une partie de la charge fournie ne reste pas stockée** : le rendement coulombique diminue et la recharge peut rester incomplète.

### Q12
#### Solution

Posons $C=[\mathrm S_8^0]$, $C_T=[\mathrm S_8^0]_T$ et notons $Q_1$ la charge totale du plateau 1 en l'absence de pertes. Au cours de ce plateau parcouru en recharge, la charge $I\,dt$ formerait une concentration $C_T I\,dt/Q_1$. C'est **le plateau 1**, et non l'ensemble de la recharge, qui transforme $\mathrm S_4^{2-}$ en espèce longue assimilée à $\mathrm S_8^0$. La perte du premier ordre est $k_s C$ par unité de temps. Avec $a=C_Tq_1/Q_1$ :

$$\boxed{\frac{dC}{dt}=\frac{aI}{q_1}-k_s C}$$

Si $q_1$ est la charge **par atome** en coulombs et $N_{\mathrm S}$ le nombre d'atomes, $Q_1=N_{\mathrm S}q_1$. Pour un volume $V$ d'électrolyte, $a=C_T/N_{\mathrm S}=1/(8N_A V)$ a la **dimension d'une concentration**, le nombre d'atomes étant un nombre pur.

Si $q_1$ est exprimée en capacité **massique** comme en Q4, $Q_1=m_{\mathrm S}q_1$ et $a=C_T/m_{\mathrm S}$ est une concentration par unité de masse. En unités cohérentes, le terme de production vaut dans les deux cas **$I/(4FV)$**, car former une mole de $\mathrm S_8^0$ libère quatre moles d'électrons.

### Q13
#### Solution

Le rapport sans dimension entre la perte à $C_T$ et la production est :

$$f=\frac{k_s q_1 C_T}{aI}.$$

Avec $C(0)=0$, la résolution du bilan linéaire donne, pour $0<f<1$ :

$$\boxed{[\mathrm S_8^0](t)=\frac{C_T}{f}\left(1-e^{-k_s t}\right)}$$

La formule vaut jusqu'à la fin du plateau, atteinte pour $t=-\ln(1-f)/k_s$ lorsque $C=C_T$. Sans perte ($k_s=0$), on retrouve $C(t)=aIt/q_1$.

### Q14
#### Solution

La concentration stationnaire issue du bilan est $C_\infty=C_T/f$. Pour **$f>1$**, elle est **strictement inférieure à $C_T$**. Partant de zéro, la concentration tend vers cet état où la navette consomme les espèces longues aussi vite qu'elles sont formées : la charge complète est impossible. Pour $f=1$, elle ne serait atteinte qu'asymptotiquement.

## Électrolytes solides

### Q15
#### Solution

Dans un tétraèdre régulier d'arête $c$ et de hauteur $h=\sqrt{2/3}\,c$, le centre se trouve aux trois quarts de la hauteur en partant d'un sommet. En identifiant $r_1$ à la distance P–S du centre au sommet :

$$
\begin{aligned}
r_1&=\tfrac34h=\sqrt{\tfrac38}\,c,\\
c&=\sqrt{\tfrac83}\,r_1\simeq0{,}34\ \mathrm{nm}.
\end{aligned}
$$

L'arête ainsi prévue pour la distance S–S est proche de $r_2=0{,}33\ \mathrm{nm}$ (écart d'environ 4 %). **Les deux distances sont compatibles avec un environnement local approximativement tétraédrique.**

### Q16
#### Solution

Pour $n$ tétraèdres en chaîne ouverte, les $n-1$ sommets partagés ne doivent être comptés qu'une fois : il reste $3n+1$ atomes de soufre. L'anion $\mathrm P_n\mathrm S_{3n+1}^{(n+2)-}$ requiert $n+2$ ions lithium. Le rapport Li/P du mélange vaut $x/(1-x)$, d'où :

$$\frac{x}{1-x}=\frac{n+2}{n}.$$

| Structure | Composition électriquement neutre | $x$ |
|---|---|---|
| Tétraèdres isolés | $\mathrm{Li_3PS_4}$ | **$3/4$** |
| Paires | $\mathrm{Li_4P_2S_7}$ | **$2/3$** |
| Chaînes infinies | motif $\mathrm{LiPS_3}$ | **$1/2$** |

Le cas infini est une limite structurale, hors de l'intervalle de compositions étudié.

### Q17
#### Solution

Dans une représentation d'Arrhenius, une droite de $\ln(\sigma/\sigma_{\rm ref})$ en fonction de $1/T$, de pente $-B$, correspond, à composition fixée, à :

$$\boxed{\sigma(T)=\sigma_0\exp(-B/T)}$$

Les deux constantes sont le préfacteur $\sigma_0$ et $B$, en kelvins. **L'énergie d'activation molaire vaut $E_a=RB$.** Une ordonnée logarithmique décimale introduit un facteur $\ln 10$ dans la conversion de pente. L'ordonnée du graphique n'est pas lisible dans le texte ; si la grandeur portée en échelle logarithmique est $\sigma T$, c'est à ce produit que s'applique l'exponentielle.

### Q18
#### Solution

Sur la droite $x=0{,}75$, deux points $(T_1,\sigma_1)$ et $(T_2,\sigma_2)$ donnent, pour le tracé de conductivité :

$$\boxed{E_a=R\,\frac{\ln(\sigma_2/\sigma_1)}{1/T_1-1/T_2}}$$

L'abscisse imprimée est $X=(1/T)/(10^{-3}\ \mathrm{K^{-1}})$. Si $m$ est la pente de $\log_{10}(\sigma/\sigma_{\rm ref})$ par rapport à $X$, alors $E_a/(\mathrm{kJ\,mol^{-1}})\simeq-19{,}1m$. Une pente de module voisin de $1{,}6$ correspondrait donc à la référence de $30\ \mathrm{kJ\,mol^{-1}}$. **Aucun couple de points de la droite n'est lisible : ni la valeur expérimentale ni sa position par rapport à cette référence ne sont déterminables.**

### Q19
#### Solution

Jusqu'à $x=0{,}75$, ajouter $\mathrm{Li_2S}$ augmente le rapport Li/P et diminue le nombre de ponts entre tétraèdres. Le nombre de porteurs et leur mobilité peuvent ainsi être favorisés. À $x=0{,}75$, les unités $\mathrm{PS_4^{3-}}$ sont isolées. Au-delà, elles ne peuvent plus être déconnectées davantage ; l'excès de $\mathrm{Li_2S}$ peut former des domaines peu conducteurs. **Un optimum à la composition $\mathrm{Li_3PS_4}$ est donc plausible**, sans que la seule stœchiométrie prouve le mécanisme de transport.

### Q20
#### Solution

La décomposition de l'électrolyte au contact du lithium aurait pour bilan :

$$\boxed{\mathrm{Li_3PS_4(s)}+8\,\mathrm{Li(s)}\longrightarrow\mathrm{Li_3P(s)}+4\,\mathrm{Li_2S(s)}}$$

Par la loi de Hess :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=\big[-335+4(-441)-(-791)\big]\ \mathrm{kJ\,mol^{-1}}\\
&=-1\,308\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

Les entropies manquantes empêchent un calcul exact de $\Delta_{\mathrm r}G^\circ$. Pour annuler le gain enthalpique à 298 K, il faudrait toutefois une entropie de réaction d'environ $-4{,}4\ \mathrm{kJ\,mol^{-1}\,K^{-1}}$, invraisemblable pour cette réaction entre solides. **L'interface est thermodynamiquement instable vis-à-vis de la formation de $\mathrm{Li_2S}$ et de $\mathrm{Li_3P}$.** Cela ne préjuge pas de la vitesse de réaction ni d'une éventuelle passivation.

## Bilan

La réduction à deux électrons par atome de soufre explique la forte capacité massique théorique, malgré une tension modérée. Les intermédiaires solubles limitent la réversibilité par leur navette. L'électrolyte solide évite ce transport de polysulfures, mais doit à la fois conduire les ions lithium et résister à la réduction à l'interface.
