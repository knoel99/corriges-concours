# Mines-Ponts MP — Chimie 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve « Les batteries lithium-soufre » comporte 20 questions, à traiter en 1 h 30 sans calculatrice. On étudie successivement la décharge, la recharge limitée par la navette des polysulfures, puis un électrolyte solide destiné à empêcher cette navette. Les trois regroupements ci-dessous servent de repères de lecture. Dans l’extrait fourni, certaines graduations sont conservées sans le tracé correspondant : les valeurs qui dépendent de leur lecture sont distinguées des résultats calculés.

## Partie I — Le soufre et la décharge

### Q1
#### Solution

Les 16 électrons du soufre se répartissent, dans l’état fondamental, selon la configuration

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^4}$$

En gagnant deux électrons, l’atome complète la sous-couche $3p$ et acquiert la configuration de l’argon. Il forme **l’ion sulfure $\mathrm{S}^{2-}$**.

### Q2
#### Solution

La maille orthorhombique a pour volume $abc=3{,}12\times10^{-21}\ \mathrm{cm^3}$. Elle contient $16k$ atomes de soufre. L’égalité des deux expressions de sa masse donne

$$\rho abc=\frac{16kM(\mathrm S)}{N_A}.$$

On obtient $k=\rho abcN_A/[16M(\mathrm S)]\simeq7{,}7$. Compte tenu de la précision des données, **$k=8$ : les unités sont des molécules $\mathrm{S}_8$**.

### Q3
#### Solution

Par mole d’atomes de soufre, le bilan de décharge est

$$\boxed{2\,\mathrm{Li(s)}+\tfrac18\,\mathrm{S}_8\mathrm{(s)}\longrightarrow\mathrm{Li}_2\mathrm{S(s)}}$$

Deux moles d’électrons transitent dans le circuit extérieur. Pour cette écriture, les données conduisent à

$$\begin{aligned}
\Delta_\mathrm r H^\circ&=-441\ \mathrm{kJ\,mol^{-1}},\\
\Delta_\mathrm r S^\circ&=(63-32{,}1-2\times29{,}1)\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-27{,}3\ \mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}$$

Ainsi, $\Delta_\mathrm r G^\circ=\Delta_\mathrm r H^\circ-T\Delta_\mathrm r S^\circ\simeq-433\ \mathrm{kJ\,mol^{-1}}$ à 298 K. La tension réversible standard vaut

$$\boxed{U^\circ=-\frac{\Delta_\mathrm r G^\circ}{2F}\simeq2{,}24\ \mathrm V}.$$

Elle est inférieure à la tension nominale de $3{,}6\ \mathrm V$ des batteries Li-ion citées.

### Q4
#### Solution

La réduction complète d’une mole d’atomes de soufre délivre une charge $2F$. Rapportée à la masse du **soufre actif**, la capacité théorique est

$$\boxed{q_{\mathrm{th}}=\frac{2F}{3600\,M(\mathrm S)}\simeq1{,}68\ \mathrm{Ah\,g^{-1}}}.$$

Elle représente environ **5,6 fois** les $300\ \mathrm{mAh\,g^{-1}}$ d’un matériau de cathode Li-ion typique. Ce n’est pas une capacité rapportée à la masse de la batterie entière.

### Q5
#### Solution

Pour une mole de $\mathrm{Li}_2\mathrm S$ produite, les volumes de solides à l’état chargé et à l’état déchargé sont respectivement

$$\begin{aligned}
V_\mathrm{ch}&=\frac{2M(\mathrm{Li})}{\rho_\mathrm{Li}}+\frac{M(\mathrm S)}{\rho_\mathrm S}\simeq41{,}7\ \mathrm{cm^3},\\
V_\mathrm{déch}&=\frac{2M(\mathrm{Li})+M(\mathrm S)}{\rho_{\mathrm{Li}_2\mathrm S}}\simeq27{,}1\ \mathrm{cm^3}.
\end{aligned}$$

$$\boxed{\frac{V_\mathrm{déch}-V_\mathrm{ch}}{V_\mathrm{ch}}\simeq-35\,\%}$$

Le volume total des phases actives solides se contracte. En revanche, du côté soufre, $15{,}2\ \mathrm{cm^3}$ de soufre sont remplacés par $27{,}1\ \mathrm{cm^3}$ de sulfure. Ces variations locales peuvent dégrader les contacts au cours des cycles.

### Q6
#### Solution

Notons $z_f$ l’abscisse de fin de décharge, en électrons échangés par atome de soufre. La décharge théorique en échange deux, donc

$$\boxed{\frac{q_\mathrm{récupérée}}{q_\mathrm{th}}=\frac{z_f}{2}}.$$

**Si la courbe se termine à la graduation $1{,}5$, la fraction récupérée vaut $75\,\%$.** Cette graduation est visible dans l’extrait ; la position du point final par rapport à elle ne l’est pas.

### Q7
#### Solution

Soit $z_1$ l’abscisse de la transition entre plateaux. La formation d’une chaîne $\mathrm S_p^{2-}$ à partir de soufre neutre demande deux électrons pour $p$ atomes, d’où

$$\boxed{p=\frac{2}{z_1}}.$$

L’intermédiaire que la suite du sujet propose de suivre à 425 nm est $\mathrm S_4^{2-}$. L’identification **$p=4$** correspond à une transition à $z_1=0{,}5$, dont le tracé n’est pas conservé. Le premier plateau s’écrit alors

$$\boxed{\mathrm S_8^0+4e^-\longrightarrow2\,\mathrm S_4^{2-}}.$$

Au second plateau, les deux voies de réduction sont

$$\begin{aligned}
\mathrm S_4^{2-}+6e^-&\longrightarrow4\,\mathrm S^{2-},\\
\mathrm S_4^{2-}+2e^-&\longrightarrow2\,\mathrm S_2^{2-}.
\end{aligned}$$

La fraction des **atomes** de soufre finissant en sulfure simple est $\theta=z_f-1$, puisque $z_f=2\theta+(1-\theta)$. Si $z_f=1{,}5$, les deux voies contribuent à parts égales, soit le bilan du second plateau

$$\boxed{\mathrm S_4^{2-}+4e^-\longrightarrow2\,\mathrm S^{2-}+\mathrm S_2^{2-}}.$$

### Q8
#### Solution

À différents états de décharge repérés par la charge écoulée, enregistrer le spectre UV-visible de l’électrolyte, par exemple dans une cellule optique en quartz de trajet connu $\ell$. Effectuer le blanc avec l’électrolyte sans espèce soufrée. Étalonner les coefficients d’absorption molaire des espèces dans le même milieu. Pour plusieurs longueurs d’onde $\lambda_i$, utiliser l’additivité des absorbances :

$$A(\lambda_i)=\ell\sum_j\varepsilon_j(\lambda_i)c_j.$$

**Les concentrations se déduisent de mesures spectralement indépendantes**, en nombre au moins égal au nombre d’espèces à doser. Un seul maximum suffit pour une espèce seulement si l’absorption des autres y est négligeable ou corrigée. Le recouvrement des bandes, l’interconversion des polysulfures, la diffusion par les solides et les écarts à la loi de Beer-Lambert limitent le dosage. Les seuls $\lambda_{\max}$ ne constituent pas un étalonnage ; le soufre précipité n’est pas dosé comme espèce dissoute.

### Q9
#### Solution

Les $4\times6+2=26$ électrons de valence forment treize doublets. Une structure de Lewis est

$$\boxed{{}^{-}\mathrm S{-}\mathrm S{-}\mathrm S{-}\mathrm S^{-}}.$$

Aux trois liaisons simples s’ajoutent **trois doublets non liants sur chaque soufre terminal et deux sur chaque soufre interne**. Les charges formelles sont $-1$ aux deux extrémités et nulles au centre.

### Q10
#### Solution

À 425 nm, on suit préférentiellement $\mathrm S_4^{2-}$. Dans le modèle, cet intermédiaire est formé au plateau 1, puis consommé au plateau 2. **Sa contribution à l’absorbance doit croître, être maximale à la transition, puis décroître jusqu’à zéro.** Si $100\,\%$ désigne la fin de décharge mesurée, le maximum est attendu à la fraction $z_1/z_f$, soit environ un tiers pour $z_1=0{,}5$ et $z_f=1{,}5$. Sur une échelle rapportée à la capacité théorique, la même transition est à $0{,}5/2=25\,\%$.

Un maximum transitoire appuierait l’identification de l’intermédiaire ; un décalage important ou une absorption finale persistante appellerait une explication par d’autres espèces absorbantes ou par des réactions qui se recouvrent. **Les axes seuls, sans la courbe d’absorbance, ne permettent pas de trancher la comparaison expérimentale.**

## Partie II — Recharge et navette des polysulfures

### Q11
#### Solution

```text
Circuit extérieur, sens des électrons en recharge :
soufre (+) ────> chargeur ────> lithium (−)

Dans l’électrolyte :
soufre (+) ──── Li⁺ et polysulfures longs ────> lithium (−)
soufre (+) <──────── polysulfures courts ────── lithium (−)
```

En recharge utile, le bilan côté positif est l’oxydation $\mathrm{Li}_2\mathrm S\to\tfrac18\mathrm S_8+2\mathrm{Li}^++2e^-$ ; côté négatif, il y a dépôt selon $\mathrm{Li}^++e^-\to\mathrm{Li(s)}$.

Pour illustrer la navette, prenons deux longueurs représentatives $L>c$. Au contact du lithium, les chaînes longues sont réduites **chimiquement** aux dépens du métal :

$$c\,\mathrm S_L^{2-}+2(L-c)\,\mathrm{Li(s)}\longrightarrow L\,\mathrm S_c^{2-}+2(L-c)\,\mathrm{Li}^+.$$

À l’électrode positive, les chaînes courtes de retour sont réoxydées :

$$L\,\mathrm S_c^{2-}\longrightarrow c\,\mathrm S_L^{2-}+2(L-c)e^-.$$

**Une partie du courant régénère des espèces qui repartent aussitôt réagir avec le lithium, au lieu d’accroître la charge stockée.** Il en résulte une baisse du rendement coulombique et une consommation parasite de lithium ; la réaction directe contribue aussi à l’autodécharge.

### Q12
#### Solution

Posons $C=[\mathrm S_8^0]$ et notons $V$ le volume d’électrolyte supposé constant. Si $q_1$ est la charge du plateau 1 **par atome de soufre**, le courant convertirait, sans navette, $I/q_1$ atomes par unité de temps. Huit atomes donnent une molécule $\mathrm S_8^0$. En ajoutant la disparition du premier ordre, on obtient

$$\boxed{\frac{\mathrm dC}{\mathrm dt}=\frac{aI}{q_1}-k_s C}.$$

Avec cette convention, $a=1/(8N_A V)$ a la **dimension d’une concentration** par atome compté, soit $\mathrm{mol\,m^{-3}}$ en SI, un nombre d’atomes étant sans dimension. Plus généralement, $aI/q_1$ est une concentration par temps : si $q_1$ est exprimée par mole d’atomes, $a=1/(8V)$ ; si elle est exprimée par unité de masse comme en Q4, $a=1/[8M(\mathrm S)V]$. Le $k_s$ du bilan en concentration est en $\mathrm{s^{-1}}$ pour un temps en secondes.

C’est **l’inverse du plateau 1** qui forme $\mathrm S_8^0$ à la recharge ; le plateau 2 ne fait que remonter des produits courts à l’intermédiaire. La capacité totale ne convient donc pas au terme de production.

### Q13
#### Solution

Écrivons $C_T=[\mathrm S_8^0]_T$ et $P=aI/q_1$ pour le taux de production imposé. Le paramètre sans dimension est $f=k_sC_T/P$. L’intégration de $\dot C+k_sC=P$ avec $C(0)=0$ donne, pour $0<f<1$,

$$\boxed{C(t)=\frac{C_T}{f}\left(1-e^{-k_s t}\right)}.$$

Cette expression s’applique jusqu’à $C=C_T$, atteint au temps $t_\mathrm{fin}=-\ln(1-f)/k_s$. Sans perte ($k_s=0$), la solution est $C(t)=Pt$ jusqu’à cette même concentration cible.

### Q14
#### Solution

La concentration limite du bilan est $C_\infty=P/k_s=C_T/f$. **Si $f>1$, elle est inférieure à $C_T$ : la charge complète est impossible.** À la limite stationnaire, la navette consomme les espèces longues aussi vite que le courant les forme. Pour $f=1$, la cible ne serait atteinte qu’asymptotiquement.

## Partie III — Électrolyte solide et interface avec le lithium

### Q15
#### Solution

Dans un tétraèdre régulier d’arête $c$ et de hauteur $h=c\sqrt{2/3}$, le centre est à $3h/4$ d’un sommet. Ainsi $r_{\mathrm{P-S}}=\sqrt{3/8}\,c$, tandis que $r_{\mathrm{S-S}}=c$. En attribuant $r_1$ à P–S, on prévoit

$$\boxed{r_{\mathrm{S-S}}=\sqrt{\frac83}\,r_1\simeq0{,}34\ \mathrm{nm}}.$$

C’est proche de $r_2=0{,}33\ \mathrm{nm}$, à environ $4\,\%$ près : les distances sont **compatibles avec un environnement approximativement tétraédrique**, sans établir sa régularité exacte.

### Q16
#### Solution

Dans une chaîne de $m$ tétraèdres, chacun des $m-1$ sommets partagés ne doit être compté qu’une fois : il y a $3m+1$ atomes de S. Avec P au nombre d’oxydation $+\mathrm V$ et S à $-\mathrm{II}$, il faut $m+2$ ions lithium pour la neutralité. Or, dans le mélange initial, le rapport atomique Li/P vaut $x/(1-x)$. Il doit donc être égal à $(m+2)/m$.

| Motif | Composition électriquement neutre | $x$ |
|---|---|---|
| Tétraèdre isolé | $\mathrm{Li}_3\mathrm{PS}_4$ | **$3/4$** |
| Paire | $\mathrm{Li}_4\mathrm P_2\mathrm S_7$ | **$2/3$** |
| Chaîne infinie | $\mathrm{LiPS}_3$ par motif limite | **$1/2$** |

La dernière valeur est une limite structurale, hors de l’intervalle $0{,}6<x<0{,}8$ étudié.

### Q17
#### Solution

À composition fixée, la loi arrhénienne correspond à une droite de $\ln(\sigma/\sigma_\mathrm{ref})$ en fonction de $1/T$, où $\sigma_\mathrm{ref}$ est une conductivité de référence. Si la pente est $-B$, les deux constantes de la loi sont un préfacteur $\sigma_0$ et $B$, en kelvins :

$$\boxed{\sigma(T)=\sigma_0\exp\!\left(-\frac{B}{T}\right)}.$$

Par analogie avec la loi d’Arrhenius, **l’énergie d’activation molaire vaut $E_a=RB$**. Pour $B>0$, la conductivité augmente avec la température. Cette interprétation se rapporte à une ordonnée logarithmique de conductivité ; les graduations verticales ne sont pas conservées dans l’extrait.

### Q18
#### Solution

Pour deux points de la série $x=0{,}75$,

$$\boxed{E_a=R\,\frac{\ln(\sigma_2/\sigma_1)}{1/T_1-1/T_2}}.$$

Avec l’abscisse imprimée $u=(1/T)/(10^{-3}\ \mathrm{K^{-1}})$, une pente $m_{10}$ en décades de conductivité par unité de $u$ donne $E_a=-R(10^3\ \mathrm K)\ln(10)\,m_{10}$. La référence de $30\ \mathrm{kJ\,mol^{-1}}$ correspond donc à $|m_{10}|\simeq1{,}57$. Une pente de module supérieur traduirait une barrière plus élevée que cette référence, et inversement. **Ni la droite à $x=0{,}75$ ni deux de ses points ne sont lisibles : on ne peut pas chiffrer $E_a$ ou conclure sur le sens de l’écart.**

### Q19
#### Solution

À $x=0{,}75$, la stœchiométrie $\mathrm{Li}_3\mathrm{PS}_4$ permet d’associer **trois ions lithium par phosphore à des tétraèdres isolés**, sans excès de $\mathrm{Li}_2\mathrm S$. À plus faible $x$, il y a moins de lithium par phosphore et les ponts P–S–P peuvent restreindre la mobilité ionique. À plus fort $x$, le lithium supplémentaire peut entrer dans des domaines riches en $\mathrm{Li}_2\mathrm S$, mauvais conducteurs, plutôt que fournir des porteurs mobiles. Ces effets sur le nombre de porteurs et leur mobilité expliquent plausiblement un optimum ; la stœchiométrie ne suffit pas à démontrer le mécanisme de transport.

### Q20
#### Solution

Le lithium métallique peut réduire P de $+\mathrm V$ à $-\mathrm{III}$ suivant

$$\boxed{\mathrm{Li}_3\mathrm{PS}_4\mathrm{(s)}+8\,\mathrm{Li(s)}\longrightarrow4\,\mathrm{Li}_2\mathrm{S(s)}+\mathrm{Li}_3\mathrm{P(s)}}.$$

Par la loi de Hess,

$$\begin{aligned}
\Delta_\mathrm r H^\circ&=\big[4(-441)-335-(-791)\big]\ \mathrm{kJ\,mol^{-1}}\\
&=-1308\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Les entropies manquantes empêchent un calcul exact de $\Delta_\mathrm r G^\circ$. À 298 K, il faudrait toutefois une entropie de réaction inférieure ou égale à environ $-4{,}4\ \mathrm{kJ\,K^{-1}\,mol^{-1}}$ pour annuler ou inverser la force motrice, valeur très peu plausible pour ce bilan entre solides. **L’interface est donc très vraisemblablement instable thermodynamiquement** vis-à-vis de cette décomposition. Une couche de produits pourrait en ralentir la poursuite, ce qui relève de la cinétique.

## Bilan

Le soufre offre une forte capacité massique théorique malgré une tension de cellule plus faible que celle d’un accumulateur Li-ion typique. En décharge, le bilan d’électrons identifie les polysulfures ; en recharge, la compétition entre leur production et leur consommation peut empêcher le stockage complet. Un électrolyte solide évite leur transport en solution, mais doit à la fois conduire $\mathrm{Li}^+$ et résister à la réduction par le métal.
