# ENS PC — Physique PC2 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de cinq heures, commune aux ENS de Lyon et de Cachan, étudie les semiconducteurs et deux de leurs applications. Les calculatrices sont autorisées.

- **Partie I, Q1 à Q15.** Propriétés électriques d’un semiconducteur intrinsèque puis dopé. La conductivité et les lois de peuplement permettent d’estimer les concentrations des porteurs.
- **Partie II, Q16 à Q34.** Photorésistance. La lumière est absorbée dans une couche mince et les porteurs créés se recombinent. On compare les modèles statique et temporel aux mesures.
- **Partie III, Q35 à Q84.** Jonction PN. L’électrostatique fixe la zone de charge d’espace. Les bilans de diffusion-recombinaison donnent la caractéristique courant-tension et la réponse en petit signal.

Les 84 titres Q1 à Q84 suivent l’ordre du sujet. Le repère imprimé figure sous chaque titre, et les sous-questions lettrées sont traitées à l’intérieur de la solution.

## Partie I — Propriétés électriques d’un matériau semiconducteur

## I.A — Semiconducteur intrinsèque

### Q1

*Repère du sujet I.A..1.*

#### Solution

Prenons du cuivre avec un électron de conduction par atome, une masse volumique $\rho_M\simeq8{,}9\,\mathrm{g\,cm^{-3}}$ et une masse molaire $M\simeq63{,}5\,\mathrm{g\,mol^{-1}}$. En notant $\mathcal N$ la constante d’Avogadro, on obtient

$$n_M\simeq\frac{\rho_M\mathcal N}{M}$$

$$\boxed{n_M\simeq8{,}4\times10^{22}\,\mathrm{cm^{-3}}}$$

### Q2

*Repère du sujet I.A..2.*

#### Solution

La densité de courant due aux électrons du métal donne $\sigma_M=e n_M\mu_M$. Dans le semiconducteur intrinsèque, les deux espèces ont la même concentration $n_i$. En prenant $\mu_{SC}$ comme mobilité représentative de chacune, $\sigma_{SC}\simeq 2e n_i\mu_{SC}$. Par conséquent,

$$n_i\simeq\frac{\sigma_{SC}}{2\sigma_M}\frac{\mu_M}{\mu_{SC}}n_M$$

$$\boxed{n_i\simeq4\times10^9\,\mathrm{cm^{-3}}}$$

Une estimation avec une seule mobilité effective pour les deux contributions change le résultat d’un facteur de l’ordre de l’unité.

### Q3

*Repère du sujet I.A..3.*

#### Solution

À la pression standard $P^\circ=10^5\,\mathrm{Pa}$ et à la température ambiante $T_a=300\,\mathrm K$, l’équation d’état donne

$$n_{GP}=\frac{P^\circ}{k_BT_a}$$

$$\boxed{n_{GP}\simeq2{,}4\times10^{19}\,\mathrm{cm^{-3}}}$$

### Q4

*Repère du sujet I.A..4.*

#### Solution

La densité de porteurs intrinsèques est très inférieure à celle du gaz parfait, elle-même très inférieure à celle des électrons du métal.

Les électrons de conduction du semiconducteur intrinsèque sont séparés typiquement de $d_i\sim n_i^{-1/3}$, soit quelques micromètres. À cette distance, l’énergie coulombienne, même calculée avec $\varepsilon_0$, est de l’ordre de $10^{-4}\,\mathrm{eV}$, bien inférieure à $k_BT_a\simeq0{,}026\,\mathrm{eV}$. En négligeant les interactions avec le réseau, **le modèle du gaz parfait dilué est justifié à température ambiante**. Les faibles occupations des états de conduction, établies en I.C, autorisent la description statistique classique.

### Q5

*Repère du sujet I.A..5.*

#### Solution

L’excitation interbande exige une énergie au moins égale à $E_G$. Le critère d’ordre de grandeur $k_BT_G\sim E_G$ donne

$$T_G\sim\frac{E_G}{k_B}$$

$$\boxed{T_G\sim1{,}2\times10^4\,\mathrm K}$$

$$\alpha_G=\frac{T_G}{T_a}$$

$$\boxed{\alpha_G\sim40}$$

**À température ambiante, la population de la bande de conduction intrinsèque est très faible.** L’estimation fixe une échelle d’activation et le seuil dépend de la fraction considérée comme appréciable. En particulier, la loi intrinsèque de I.C fait intervenir $E_G/2$ dans son exponentielle, ce qui donne la même séparation d’échelles.

## I.B — Semiconducteur dopé

### Q6

*Repère du sujet I.B..1.*

#### Solution

L’ionisation d’un donneur requiert l’énergie $\delta_D=E_C-E_D$. Celle d’un accepteur requiert $\delta_A=E_A-E_V$. Avec la valeur commune $\delta=0{,}01\,\mathrm{eV}$ et le critère $k_BT_{\rm dop}\sim\delta$,

$$T_{\rm dop}\sim\frac{\delta}{k_B}$$

$$\boxed{T_{\rm dop}\sim1{,}2\times10^2\,\mathrm K}$$

$$\alpha_{\rm dop}=\frac{T_{\rm dop}}{T_a}$$

$$\boxed{\alpha_{\rm dop}\sim0{,}4}$$

**L’ionisation des impuretés est favorisée à température ambiante**, pour laquelle $T_a$ dépasse $T_{\rm dop}$ tout en restant très inférieure à $T_G$. Le palier de la figure 3 autorise l’approximation d’une ionisation complète au voisinage de $T_a$.

### Q7

*Repère du sujet I.B..2.*

#### Solution

**a)** Les rapports se déduisent des températures d’activation calculées plus haut.

$$\frac{T^*}{T_G}\sim\frac{k_BT_a}{E_G}$$

$$\boxed{\frac{T^*}{T_G}\sim2{,}6\times10^{-2}}$$

$$\frac{T^*}{T_{\rm dop}}\sim\frac{k_BT_a}{\delta}$$

$$\boxed{\frac{T^*}{T_{\rm dop}}\sim2{,}6}$$

Le premier rapport est du côté des hautes températures, vers la branche $(C,D)$ à gauche de $M^*$. Le second est du côté des basses températures, vers la branche $(B,A)$ à droite de $M^*$.

Les abscisses des quatre extrémités de branche ne sont pas fixées par le tracé schématique.

**b)** Sur le plateau, une impureté donneuse ionisée fournit un électron. La population intrinsèque est négligeable devant celle des donneurs.

$$n_{\rm dop}\simeq N_D$$

$$\boxed{n_{\rm dop}\simeq10^{16}\,\mathrm{cm^{-3}}}$$

**c)** Placer un échantillon de géométrie connue dans une enceinte à température réglable, à l’abri de la lumière. Pour chaque température, mesurer sa résistance sous faible courant et en déduire la conductivité. En régime unipolaire, utiliser la mobilité des électrons, déterminée indépendamment à la même température.

$$n(T)\simeq\frac{\sigma(T)}{e\mu_e(T)}$$

Dans le régime de haute température où les deux espèces conduisent et les donneurs sont ionisés, associer $\sigma=e(\mu_e n+\mu_t p)$ et la neutralité $n-p=N_D$.

$$n(T)=\frac{\sigma(T)/e+\mu_t(T)N_D}{\mu_e(T)+\mu_t(T)}$$

**Reporter $\ln(n/N_D)$ en fonction de $T^*/T$.** Une mesure du coefficient de Hall fournit aussi une méthode de mesure de $n$ dans le régime à un porteur dominant.

**d)** Pour un composant dont on souhaite stabiliser les concentrations en porteurs, choisir **le plateau $(B,C)$**, où la concentration des électrons varie peu. Une thermorésistance doit fonctionner dans un domaine où la résistance dépend sensiblement de la température. Le modèle indique **la branche $(A,B)$ ou la branche $(C,D)$**, selon le matériau et la plage de fonctionnement visée.

### Q8

*Repère du sujet I.B..3.*

#### Solution

De $A$ à $C$, la concentration ne dépasse guère $N_D$, soit $10^{16}\,\mathrm{cm^{-3}}$, plus de trois ordres de grandeur de moins que $n_{GP}$.

La distance typique entre électrons est d’au moins quelques dizaines de nanomètres. En prenant la permittivité relative de l’ordre de dix utilisée dans la partie III, l’énergie coulombienne à cette distance est de quelques milliélectronvolts, inférieure à $k_BT_a$. Au voisinage du plateau la densité électronique est de plus très inférieure à la densité effective d’états de la bande de conduction, $N_e(T_a)\simeq10^{19}\,\mathrm{cm^{-3}}$. Du côté froid, le gel des donneurs réduit encore la population d’électrons libres. **Le modèle du gaz parfait non dégénéré reste une approximation cohérente sur ce domaine dans le cadre du sujet.** La comparaison de concentrations seule ne suffirait pas à garantir l’absence d’interactions à toute température.

## I.C — Constante d’équilibre

### Q9

*Repère du sujet I.C..1.*

#### Solution

Dans le produit, les contributions en $\mu$ s’annulent. Il reste

$$\boxed{K_e=N_e N_t\exp\!\left(-\frac{E_G}{k_BT}\right)}$$

À matériau et température fixés, $K_e$ **ne dépend pas du dopage** dans le modèle. Il est homogène au carré d’une concentration. L’augmentation de la concentration d’un type de porteurs s’accompagne donc de la diminution de celle de l’autre à l’équilibre.

### Q10

*Repère du sujet I.C..2.*

#### Solution

La division des deux relations de (I.C-2) donne

$$\frac{nN_t}{pN_e}=\exp\!\left(\frac{2\mu-E_C-E_V}{k_BT}\right)$$

On en déduit

$$\boxed{\mu=\frac{E_C+E_V}{2}+\frac{k_BT}{2}\ln\!\left(\frac{nN_t}{pN_e}\right)}$$

### Q11

*Repère du sujet I.C..3.*

#### Solution

**a)** Tout électron promu dans la bande de conduction laisse un trou dans la bande de valence.

$$n_i=p_i$$

En prenant la racine positive de $K_e$, on obtient

$$\boxed{n_i=\sqrt{N_eN_t}\exp\!\left(-\frac{E_G}{2k_BT}\right)}$$

**b)** La relation de I.C..2 devient

$$\mu_i=\frac{E_C+E_V}{2}+\frac{k_BT}{2}\ln\!\left(\frac{N_t}{N_e}\right)$$

L’hypothèse $N_t=N_e$ place **le potentiel chimique intrinsèque au milieu du gap**.

$$\boxed{\mu_i=\frac{E_C+E_V}{2}}$$

**c)** Avec $E_G=1\,\mathrm{eV}$, $N_e(T_a)=N_t(T_a)=10^{19}\,\mathrm{cm^{-3}}$ et $k_BT_a\simeq0{,}0259\,\mathrm{eV}$,

$$\boxed{n_i(T_a)\simeq4\times10^{10}\,\mathrm{cm^{-3}}}$$

**Cette concentration est très inférieure à $N_D=10^{16}\,\mathrm{cm^{-3}}$.** La suite de l’énoncé adopte la valeur conventionnelle $n_i(T_a)=10^{10}\,\mathrm{cm^{-3}}$.

**d)** Les préfacteurs varient comme $T^{3/2}$. À $10T_a$, en conservant le gap du modèle,

$$n_i(10T_a)=10^{3/2}\sqrt{N_e(T_a)N_t(T_a)}\exp\!\left(-\frac{E_G}{20k_BT_a}\right)$$

$$\boxed{n_i(10T_a)\simeq5\times10^{19}\,\mathrm{cm^{-3}}}$$

**La création thermique intrinsèque domine alors le dopage**, puisque cette concentration dépasse de plusieurs milliers de fois $N_D$.

### Q12

*Repère du sujet I.C..4.*

#### Solution

**a)** En type N, les donneurs ionisés sont positifs. La neutralité et la loi d’équilibre donnent

$$n_N-p_N=N_D$$

$$n_Np_N=n_i^2$$

La racine physique de $n_N^2-N_D n_N-n_i^2=0$ est voisine de $N_D$ pour $n_i\ll N_D$. En utilisant (I.C-2) pour les électrons, il vient

$$\boxed{n_N\simeq N_D}$$

$$\boxed{p_N\simeq\frac{n_i^2}{N_D}}$$

$$\boxed{\mu_N\simeq E_C-k_BT\ln\!\left(\frac{N_e}{N_D}\right)}$$

**b)** En type P, les accepteurs ionisés sont négatifs. On a $p_P-n_P=N_A$ et $n_Pp_P=n_i^2$. La racine physique du problème analogue vérifie $p_P\simeq N_A$ lorsque $n_i\ll N_A$. On utilise cette fois (I.C-2) pour les trous.

$$\boxed{p_P\simeq N_A}$$

$$\boxed{n_P\simeq\frac{n_i^2}{N_A}}$$

$$\boxed{\mu_P\simeq E_V+k_BT\ln\!\left(\frac{N_t}{N_A}\right)}$$

Dans ces deux cas le rapport minoritaires sur majoritaires est de l’ordre de $(n_i/N_D)^2$ ou $(n_i/N_A)^2$, soit $10^{-12}$ avec les valeurs retenues dans cette partie.

### Q13

*Repère du sujet I.C..5.*

#### Solution

À température ambiante avec les dopages de I.B, $E_C-\mu_N$ et $\mu_P-E_V$ valent chacun environ $0{,}18\,\mathrm{eV}$, d’après $k_BT_a\ln(10^{19}/10^{16})$. Ces écarts sont inférieurs au demi-gap $E_G/2=0{,}50\,\mathrm{eV}$. L’ordre est donc le suivant.

```text
Énergie croissante →
E_V     μ_P          μ_i          μ_N     E_C
```

Le potentiel chimique de type P est proche de la bande de valence, celui de type N proche de la bande de conduction. Les trois potentiels chimiques restent dans la bande interdite.

### Q14

*Repère du sujet I.C..6.*

#### Solution

Prendre le même axe vertical d’énergie croissante que sur la figure 1, avec l’occupation en abscisse. **Dans la bande de valence**, la branche $f_t$ part d’une occupation tendant vers zéro aux énergies basses et s’écarte de l’axe en montant jusqu’à $E_V$. **Dans la bande de conduction**, la branche $f_e$ part de sa valeur maximale au bord $E_C$ et revient vers l’axe lorsque l’énergie augmente.

```text
  E ↑
    │  ╲
    │    ╲     f_e dans BC
E_C ├┄┄┄┄┄┄●
    │
μ_i ├          bande interdite
    │
E_V ├┄┄┄┄┄┄●
    │    ╱     f_t dans BV
    │  ╱
    └──────────→ occupation
```

Les occupations au bord des bandes sont égales et valent $\exp[-E_G/(2k_BT)]$. Les deux branches se correspondent par symétrie en énergie autour de $\mu_i$.

Le nombre total d’électrons est la somme du nombre d’électrons dans la bande de conduction et du nombre d’états de la bande de valence encore occupés. Comme $n_i=p_i$, **le gain dans la première bande compense exactement la perte dans la seconde**.

### Q15

*Repère du sujet I.C..7.*

#### Solution

- **De $A$ à $B$**, lorsque la température augmente, une fraction croissante des donneurs s’ionise. Le nombre d’électrons libres croît à partir d’une valeur inférieure à $N_D$. La pente dans le tracé en $1/T$ traduit l’activation liée au niveau donneur.
- **De $B$ à $C$**, la quasi-totalité des donneurs est ionisée et les excitations intrinsèques sont encore peu nombreuses. Ainsi $n\simeq N_D$ et $\ln(n/N_D)\simeq0$.
- **De $C$ à $D$**, les excitations de la bande de valence vers la bande de conduction deviennent prépondérantes et $n$ tend vers le régime intrinsèque $n\simeq n_i(T)$. La pente plus forte traduit la plus grande échelle d’activation, associée au gap. Le sujet indique que cette branche est observable en pratique surtout pour des semiconducteurs à faible gap.

## Partie II — Étude de la photorésistance

## II.A — Phénomène d’absorption

### Q16

*Repère du sujet II.A..1.*

#### Solution

La transition interbande exige au moins l'énergie $E_G$. Pour $E_G=1\,\mathrm{eV}$, les domaines permis par ce seuil énergétique sont

$$\nu \geqslant \nu_G$$

$$\nu_G=\frac{E_G}{h}$$

$$\boxed{\nu_G\simeq 2{,}4\times10^{14}\,\mathrm{Hz}}$$

Dans le vide, les longueurs d'onde positives vérifient

$$\lambda_0\leqslant \lambda_G$$

$$\lambda_G=\frac{hc}{E_G}$$

$$\boxed{\lambda_G\simeq 1{,}24\,\mathrm{\mu m}}$$

**Tout le visible est au-dessus du seuil**, de même que le proche infrarouge de longueur d'onde inférieure à $1{,}24\,\mathrm{\mu m}$ et l'ultraviolet, du seul point de vue énergétique.

### Q17

*Repère du sujet II.A..2.*

#### Solution

Pendant $\mathrm dt$, les photons qui traversent une section de surface $S$ sont ceux initialement contenus dans un volume $Sv_\nu\,\mathrm dt$, où $v_\nu=c/N_{SC}$ est leur célérité dans le modèle. En multipliant leur nombre par $h\nu$, on obtient

$$\boxed{\Phi_\nu(x)=h\nu\,v_\nu\,\rho_\nu(x)}$$

Si $\rho_\nu$ est exprimée en $\mathrm{cm^{-3}}$, on prend $v_\nu$ en $\mathrm{cm\,s^{-1}}$ pour obtenir $\Phi_\nu$ en $\mathrm{W\,cm^{-2}}$.

### Q18

*Repère du sujet II.A..3.*

#### Solution

Par unité de surface, l'écart entre les débits entrant et sortant vaut le nombre de photons absorbés par unité de temps dans la tranche.

$$v_\nu\bigl[\rho_\nu(x)-\rho_\nu(x+\mathrm dx)\bigr]=K_\nu\rho_\nu(x)\,\mathrm dx+o(\mathrm dx)$$

On en déduit

$$\boxed{\frac{\mathrm d\rho_\nu}{\mathrm dx}=-\frac{\rho_\nu}{\ell}}$$

$$\boxed{\ell=\frac{v_\nu}{K_\nu}}$$

Comme $h\nu v_\nu$ est constant dans le matériau,

$$\boxed{\frac{\mathrm d\Phi_\nu}{\mathrm dx}=-\frac{\Phi_\nu}{\ell}}$$

**$\ell$ est la longueur d'atténuation** sur laquelle le flux est divisé par $\exp(1)$. Elle est aussi la distance parcourue pendant le temps caractéristique d'absorption $1/K_\nu$.

### Q19

*Repère du sujet II.A..4.*

#### Solution

L'intégration de l'équation du premier ordre avec la valeur $\Phi_\nu(0)$ en surface donne

$$\boxed{\Phi_\nu(x)=\Phi_\nu(0)\exp(-x/\ell)}$$

Lorsque $K_\nu=0$, la longueur d'atténuation est infinie et le flux intérieur reste constant dans le modèle.

### Q20

*Repère du sujet II.A..5.*

#### Solution

**Une partie du flux est réfléchie à l'interface air–semiconducteur.** En l'absence d'autre perte surfacique, pour un facteur de réflexion en puissance $\mathcal R_\nu$,

$$\boxed{\Phi_\nu(0)=(1-\mathcal R_\nu)\Phi_\nu^{ext}}$$

À titre d'estimation, pour un indice optique pris réel et un air d'indice voisin de $1$, les conditions de continuité des champs à incidence normale donnent

$$\mathcal R_\nu\simeq\left(\frac{N_{SC}-1}{N_{SC}+1}\right)^2$$

Pour $N_{SC}\simeq 3$, environ un quart du flux incident est réfléchi à une interface nue.

### Q21

*Repère du sujet II.A..6.*

#### Solution

Le tracé de $K_\nu$ pour l'absorption interbande considérée **suit l'axe horizontal en deçà de $\nu_G$, puis s'en détache vers les valeurs positives au voisinage du seuil**. En effet, en dessous de $\nu_G$, l'énergie est insuffisante. Immédiatement au-dessus, une gamme de plus en plus large d'états de valence peut atteindre des états de conduction par absorption d'un photon. On attend donc une montée qualitative au-dessus du bord d'absorption. La structure des bandes et les probabilités de transition seraient nécessaires pour préciser la forme de cette montée et le comportement loin du seuil.

```text
Kν
│                   ╱
│                 ╱
│              ╭─╯
├──────────────┴────────→ ν
              νG
```

### Q22

*Repère du sujet II.A..7.*

#### Solution

À température non nulle, le bas de BC est déjà partiellement occupé. **La transition est impossible si le photon conduirait l'électron à un état de BC déjà occupé**, en vertu du principe d'exclusion de Pauli. Il faut également que l'état de départ en BV contienne effectivement un électron.

### Q23

*Repère du sujet II.A..8.*

#### Solution

Chaque absorption interbande crée une paire électron–trou. D'où

$$\boxed{\tau_\nu(x)=K_\nu\rho_\nu(x)}$$

$$\tau_\nu(x)=\frac{\Phi_\nu(x)}{h\nu\,\ell}$$

L'établissement d'une concentration stationnaire exige un processus de disparition des paires. **La recombinaison** d'un électron de conduction avec un trou de valence compense, à l'état stationnaire, la production nette.

### Q24

*Repère du sujet II.A..9.*

#### Solution

Il faut tenir compte de la **diffusion des électrons et des trous** sous l'effet de leurs gradients de concentration. Pour une concentration $n(x)$, la loi de Fick donne par exemple le flux de particules selon $x$.

$$j_n^{\mathrm{part}}=-D_e\frac{\partial n}{\partial x}$$

Le bilan local des paires doit alors inclure, pour chaque porteur, le terme de transport correspondant.

### Q25

*Repère du sujet II.A..10.*

#### Solution

**a)** La fraction absorbée du flux entré dans la couche est, en négligeant les réflexions multiples,

$$f_{\mathrm{abs}}=1-\exp(-H/\ell)$$

Une épaisseur de quelques $\ell$ capte l'essentiel du rayonnement transmis. Une couche de $3\ell$, soit environ $3\,\mathrm{\mu m}$, en absorbe déjà environ $95\,\%$. **Une épaisseur de quelques micromètres est adaptée.** Une couche beaucoup plus épaisse apporterait peu d'absorption supplémentaire et ajouterait une zone peu éclairée.

**b)** D'après le bilan des photons,

$$K_\nu=\frac{c}{N_{SC}\ell}$$

$$\boxed{K_\nu\simeq 10^{14}\,\mathrm{s^{-1}}}$$

**c)** Notons $\eta$ la fraction de $P_{el}$ émise dans la gamme utile et prenons une fréquence représentative $\nu\simeq 5\times10^{14}\,\mathrm{Hz}$. Sous incidence normale,

$$\Phi_\nu(0)\simeq(1-\mathcal R_\nu)\frac{\eta P_{el}}{4\pi d^2}$$

$$\Phi_\nu(0)\simeq 6\eta\,\mathrm{W\,m^{-2}}$$

On en déduit

$$\rho_\nu(0)=\frac{\Phi_\nu(0)}{h\nu(c/N_{SC})}$$

$$\boxed{\rho_\nu(0)\simeq 2\times10^5\eta\,\mathrm{cm^{-3}}}$$

$$\tau_\nu(0)=K_\nu\rho_\nu(0)$$

$$\boxed{\tau_\nu(0)\simeq 2\times10^{13}\eta\,\mathrm{cm^{-3}\,s^{-1}}}$$

En assimilant toute la puissance électrique à de la puissance lumineuse utile, on obtient les échelles $10^5\,\mathrm{cm^{-3}}$ et $10^{13}\,\mathrm{cm^{-3}\,s^{-1}}$. Le spectre et le rendement de l'ampoule déterminent la réduction effective via $\eta$.

## II.B — Réponse temporelle de la photorésistance

### Q26

*Repère du sujet II.B..1.*

#### Solution

La recombinaison exige la rencontre d'un électron et d'un trou. À concentrations uniformes, une loi de taux proportionnelle à $np$ traduit cette rencontre. À température fixée, on modélise la génération thermique par un taux constant. À l'équilibre dans l'obscurité, $np=n_i^2$ et les deux taux se compensent. Le taux algébrique résultant vaut donc

$$\boxed{\tau_{CR}=a(n_i^2-np)}$$

### Q27

*Repère du sujet II.B..2.*

#### Solution

À fréquence fixée, le débit incident de photons est proportionnel à $\Phi/(h\nu)$. À fraction absorbée et rendement de création constants, le nombre de paires créées par unité de volume et de temps est donc proportionnel à l'irradiance.

$$\boxed{\tau_\Phi=b\Phi}$$

Le coefficient $b$ tient notamment compte de la transmission à l'interface, de l'énergie des photons et de l'absorption dans la couche.

### Q28

*Repère du sujet II.B..3.*

#### Solution

Chaque création augmente simultanément $n$ et $p$ d'une même quantité. Chaque recombinaison les diminue de la même façon. Dans le modèle uniforme,

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=a(n_i^2-np)+b\Phi(t)}$$

$$\boxed{\frac{\mathrm dp}{\mathrm dt}=a(n_i^2-np)+b\Phi(t)}$$

La différence $n-p$ garde donc sa valeur initiale $n_0-p_0$.

### Q29

*Repère du sujet II.B..4.*

#### Solution

Dans le semiconducteur intrinsèque, $n_0=p_0=n_i$ dans l'obscurité. Comme $n-p$ est conservé, $p(t)=n(t)$ et l'équation (EDn) devient

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=a(n_i^2-n^2)+b\Phi(t)}$$

### Q30

*Repère du sujet II.B..5.*

#### Solution

**a)** Pour $t>0$, $\Phi(t)=\Phi_1$ et la concentration ne saute pas lorsque le flux change.

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=a(n_1^2-n^2)}$$

$$\boxed{n(0)=n_i}$$

**b)** L'état stationnaire accessible, de concentration positive, est

$$n_{\mathrm{st}}=p_{\mathrm{st}}$$

$$\boxed{n_{\mathrm{st}}=\sqrt{n_i^2+b\Phi_1/a}}$$

Il s'agit de $n_1$ selon la définition du sujet. La dérivée du second membre en $n_1$ vaut $-2an_1<0$, d'où sa stabilité.

Pour un échelon positif, la concentration part de $n_i$ et croît vers $n_1$.

**c)** Avec $x=n/n_1$,

$$\boxed{\frac{\mathrm dx}{\mathrm dt}=\frac{1-x^2}{2\tau_1}}$$

$$x(0)=x_0$$

Sur la trajectoire $x_0\leqslant x<1$, on sépare les variables. La dérivée de $\ln[(1+x)/(1-x)]$ par rapport à $x$ est $2/(1-x^2)$. Ainsi

$$\ln\!\frac{F(x(t))}{F(x_0)}=\frac{t}{\tau_1}$$

$$\boxed{F(x(t))=\frac{1+x_0}{1-x_0}\exp(t/\tau_1)}$$

**Le temps caractéristique $\tau_1=1/(2an_1)$ dépend de l'éclairement**, car $n_1$ croît avec $\Phi_1$. Si $\Phi_1=0$, $n(t)=n_i$ et il n'y a pas de transitoire.

**d)** La relation entre $n_1$ et $\Phi_1$ devient

$$\frac{b\Phi_1}{an_i^2}=2\varepsilon_1+\varepsilon_1^2$$

Le régime de faible irradiation correspond donc à $b\Phi_1\ll an_i^2$. En posant $\delta n=n-n_i$ et en négligeant $a(\delta n)^2$,

$$\frac{\mathrm d\delta n}{\mathrm dt}+\frac{\delta n}{\tau_i}\simeq b\Phi_1$$

$$\delta n(t)\simeq b\Phi_1\tau_i\bigl(1-\exp(-t/\tau_i)\bigr)$$

$$\boxed{\tau_i=\frac{1}{2an_i}}$$

Le temps de réponse dans cette limite est indépendant du flux et propre au matériau à température fixée.

### Q31

*Repère du sujet II.B..6.*

#### Solution

**a)** Pour $t>0$, l'éclairement a disparu et la concentration reste continue au moment du basculement.

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=a(n_i^2-n^2)}$$

$$\boxed{n(0)=n_1}$$

Pour $\Phi_1>0$, $n(t)$ décroît de $n_1$ vers $n_i$.

**b)** Avec $y=n/n_i$,

$$\frac{\mathrm dy}{\mathrm dt}=\frac{1-y^2}{2\tau_i}$$

$$y(0)=y_0$$

La dérivée de $\ln|F(y)|$ par rapport à $y$ est $2/(1-y^2)$.

Pour un échelon non nul, la trajectoire reste au-dessus de $1$ et le rapport $F(y(t))$ est négatif comme $F(y_0)$. L'intégration donne

$$\ln\!\frac{|F(y(t))|}{|F(y_0)|}=\frac{t}{\tau_i}$$

$$\boxed{F(y(t))=\frac{1+y_0}{1-y_0}\exp(t/\tau_i)}$$

Si $\Phi_1=0$, la concentration demeure égale à $n_i$ et le rapport $F$ n'est pas défini.

### Q32

*Repère du sujet II.B..7.*

#### Solution

Le rapport $y_0=n_1/n_i$ croît avec $\Phi_1$. **Les deux délais de réponse en concentration diminuent lorsque le flux de l'état éclairé augmente.** L'allumage est plus rapide que l'extinction pour le même échelon, puisque $\tau^\uparrow<\tau^\downarrow$ si $y_0>1$. Cette dissymétrie et la dépendance en amplitude caractérisent la dynamique non linéaire. Lorsque $y_0\to1^+$, les deux expressions tendent vers $\tau_i$. La dynamique des petits écarts devient alors linéaire et les deux sens de basculement ont le même temps caractéristique.

## II.C — Comparaison du modèle aux résultats expérimentaux

### Q33

*Repère du sujet II.C..1.*

#### Solution

**a)** À géométrie et mobilités fixées, la conductivité est

$$\sigma=e(\mu_e n+\mu_t p)$$

Dans le matériau intrinsèque, $n=p$ et la concentration stationnaire est $\sqrt{n_i^2+b\Phi/a}$. La résistance est donc de la forme

$$\boxed{R(\Phi)=\frac{A}{\sqrt{n_i^2+b\Phi/a}}}$$

La constante $A$ est indépendante de $\Phi$. Avec la référence expérimentale $R_0=R(\Phi_0)$, on obtient

$$\boxed{\left(\frac{R_0}{R(\Phi)}\right)^2=\frac{n_i^2+b\Phi/a}{n_i^2+b\Phi_0/a}}$$

**b)** Le modèle prédit une loi affine croissante pour $(R_0/R)^2$ en fonction de $\Phi/\Phi_0$. Les points de la figure 4 forment une tendance croissante approximativement rectiligne sur une grande partie du domaine, ce qui est en accord avec la prédiction à ce niveau de précision. L'alignement n'est pas exact, notamment au début du tracé. L'échelle verticale, en multiples de $10^5$, ne permet pas de vérifier l'ordonnée à l'origine, inférieure ou égale à $1$ selon le modèle.

**c)** Notons $\Delta=n-n_0=p-p_0$ l'excès stationnaire de chacun des porteurs. Pour le matériau intrinsèque,

$$\boxed{s_i=\frac{n-n_i}{n_i}}$$

Pour le matériau dopé N, avec $n_0=n_N$ et $p_0=p_N$,

$$\boxed{s_{\mathrm{dop}}=\frac{(\mu_e+\mu_t)\Delta}{\mu_e n_N+\mu_t p_N}}$$

Comme $n_N\simeq N_D\gg n_i$ et $p_N=n_i^2/n_N$, cette sensibilité est, pour des mobilités comparables, de l'ordre de $\Delta/N_D$. De plus, à coefficients $a$ et $b$ comparables et pour le même flux, l'excès vérifie

$$\Delta^2+(n_0+p_0)\Delta=\frac{b\Phi}{a}$$

À $\Phi$ fixée, la solution positive diminue lorsque $n_0+p_0$ augmente. Le matériau dopé N, avec $n_0+p_0>2n_i$, présente à la fois un excès moindre et une conductivité obscure plus élevée dans ces conditions. **Pour maximiser la sensibilité relative, on préfère donc le matériau intrinsèque dans le modèle.**

### Q34

*Repère du sujet II.C..2.*

#### Solution

**a)** Sur la figure 5, la résistance décroît à l'allumage et augmente à l'extinction. Les paliers éclairés des tracés (a), (b) et (c) sont respectivement proches de $0{,}34$, $0{,}10$ et $0{,}02\,\mathrm{M\Omega}$. Ils diminuent donc quand l'éclairement augmente. La chute à l'allumage est de plus en plus rapide lorsque le flux augmente, tandis que le retour vers une résistance élevée après extinction est plus progressif. Sur $R$, le délai normalisé de remontée peut même augmenter avec l'éclairement initial. Pour comparer les délais au sens de II.B..7, il faut appliquer la fraction d'évolution à $1/R$, puisque $n$ lui est proportionnelle dans le modèle intrinsèque.

**b)** À l'extinction, au voisinage de l'état obscur, l'écart de concentration relaxe avec le temps $\tau_i$.

$$\frac{1}{R(t)}-\frac{1}{R_{\mathrm{obsc}}}\propto\exp\!\left(-\frac{t-t_{\mathrm{off}}}{\tau_i}\right)$$

La pente de la courbe du logarithme de cet écart en fonction du temps vaut donc $-1/\tau_i$.

Sur le tracé (a), la résistance passe d’environ $0{,}62$ à $0{,}70\,\mathrm{M\Omega}$ entre $3$ et $4\,\mathrm s$.

Pour une résistance obscure de l’ordre de $0{,}8\,\mathrm{M\Omega}$, les écarts en conductance valent environ $0{,}36$ et $0{,}18\,\mathrm{\mu S}$.

$$\tau_i\simeq\frac{1\,\mathrm s}{\ln(0{,}36/0{,}18)}$$

On peut aussi exploiter la solution de II.B..6 sans linéariser. Comme $y(t)=R_{\mathrm{obsc}}/R(t)$, cette solution prédit que le logarithme de $(R_{\mathrm{obsc}}-R)/(R_{\mathrm{obsc}}+R)$ est affine de pente $-1/\tau_i$.

Sur le tracé (b), on lit environ $0{,}62\,\mathrm{M\Omega}$ à $4{,}4\,\mathrm s$ et $0{,}71\,\mathrm{M\Omega}$ à $6{,}0\,\mathrm s$.

Avec le même palier supposé, le rapport décroît d'environ $0{,}13$ à $0{,}060$, soit un temps voisin de $2\,\mathrm s$.

**$\tau_i$ est de l'ordre de la seconde.** Le palier obscur est seulement approché sur les tracés. La fenêtre de lecture et l'écart au modèle affectent aussi cette estimation.

**c)** Alimenter la photorésistance par une source de courant continu $I_0$ et brancher l'oscilloscope à ses bornes, en couplage continu. On mesure alors directement une tension proportionnelle à sa résistance.

$$\boxed{U(t)=I_0R(t)}$$

On peut approcher la source de courant avec une alimentation en tension et une résistance série très supérieure à la valeur maximale de $R$. Le courant doit rester assez faible pour limiter l'échauffement, et l'entrée de mesure doit présenter une résistance élevée devant $R$.

## Partie III — Étude de la jonction PN

## III.A — Jonction PN à l’équilibre

## III.A.a — Propriétés électrostatiques de la ZCE

### Q35

*Repère du sujet III.A.a.1.*

#### Solution

La géométrie plane et la permittivité uniforme donnent

$$\frac{\mathrm d\mathcal E}{\mathrm dX}=\frac{\rho(X)}{\varepsilon}$$

Dans la ZCE, les constantes d’intégration se déduisent de $\mathcal E(X_A)=0$ et de $\mathcal E(X_D)=0$. Pour $X_A<X<0$,

$$\boxed{\mathcal E(X)=-\frac{eN_A}{\varepsilon}(X-X_A)}$$

Pour $0<X<X_D$,

$$\boxed{\mathcal E(X)=\frac{eN_D}{\varepsilon}(X-X_D)}$$

**Le champ s’annule hors ZCE et pointe de N vers P à l’intérieur.**

### Q36

*Repère du sujet III.A.a.2.*

#### Solution

L’interface ne porte aucune charge surfacique dans le modèle. Une boîte de Gauss aplatie donne donc $\mathcal E(0^+)=\mathcal E(0^-)$, malgré le saut de la densité volumique. Les deux expressions de la question précédente conduisent à

$$\boxed{N_D X_D=-N_A X_A}$$

**Les charges fixes des deux côtés se compensent exactement.** Leurs valeurs absolues ramenées à l’unité de surface sont respectivement $eN_DX_D$ et $eN_A(-X_A)$.

### Q37

*Repère du sujet III.A.a.3.*

#### Solution

On intègre $\psi'=-\mathcal E$ avec $\psi(X_A)=0$. En zone P dans la ZCE,

$$\boxed{\psi(X)=\frac{eN_A}{2\varepsilon}(X-X_A)^2}$$

En zone N dans la ZCE,

$$\boxed{\psi(X)=\psi(X_D)-\frac{eN_D}{2\varepsilon}(X_D-X)^2}$$

Le raccordement en $X=0$ fixe le plateau de droite.

$$\psi(X_D)=\frac{e}{2\varepsilon}\left(N_A X_A^2+N_D X_D^2\right)$$

Hors ZCE, $\psi$ est **constant, nul à gauche et égal à $\psi(X_D)$ à droite**.

### Q38

*Repère du sujet III.A.a.4.*

#### Solution

Avec la même origine des énergies qu’en $X_A$, la charge $-e$ de l’électron donne

$$\boxed{E_p(X)=-e\psi(X)}$$

### Q39

*Repère du sujet III.A.a.5.*

#### Solution

Sur les trois graphes, on place $X_A$, $0$ et $X_D$ aux mêmes abscisses que sur la figure 6.

- **a) Champ.** Nul jusqu’à $X_A$, il décroît suivant une droite jusqu’à son minimum en $0$, puis remonte linéairement jusqu’à zéro en $X_D$. Il reste ensuite nul. La pente positive du côté N est plus raide en valeur absolue que la pente négative du côté P, puisque $N_D>N_A$.
- **b) Potentiel.** Le plateau nul de gauche se prolonge en une parabole croissante convexe jusqu’à $0$. La pente y est maximale. La branche est ensuite croissante concave jusqu’au plateau $\psi(X_D)$. Les deux branches ont une tangente commune en $0$ et une tangente horizontale à chaque bord.
- **c) Énergie potentielle.** Le profil s’obtient en multipliant les ordonnées du graphe précédent par $-e$. Il décroît de zéro à $-e\psi(X_D)$, avec une branche concave dans P puis convexe dans N. Les deux plateaux sont horizontaux.

### Q40

*Repère du sujet III.A.a.6.*

#### Solution

Les bords de bande $E_V$ et $E_C$ et les niveaux donneurs ou accepteurs présents localement se décalent de $E_p(X)$. **Les bandes sont plates hors ZCE et s’incurvent vers les énergies plus basses de P vers N**. Les deux bords se décalent ensemble et le gap reste constant dans ce monocristal. Un électron allant de N vers P doit franchir une **barrière d’énergie de hauteur $eV_D$**, où $V_D$ désigne $\psi(X_D)-\psi(X_A)$. La force électrique sur l’électron pointe vers N.

### Q41

*Repère du sujet III.A.a.7.*

#### Solution

Les électrons diffusent de N vers P et les trous de P vers N. Cette diffusion découvre les donneurs ionisés positifs et les accepteurs ionisés négatifs, ce qui crée un champ de N vers P. La dérive repousse les électrons vers N et les trous vers P. **L’extension d’équilibre est fixée par la compensation entre le courant de diffusion et le courant de dérive, pour chaque espèce.**

### Q42

*Repère du sujet III.A.a.8.*

#### Solution

$$V_D=-\int_{X_A}^{X_D}\mathcal E(X)\,\mathrm dX$$

L’intégration de chaque branche donne

$$\boxed{V_D=\frac{e}{2\varepsilon}\left(N_A X_A^2+N_D X_D^2\right)}$$

### Q43

*Repère du sujet III.A.a.9.*

#### Solution

Les quatre inconnues scalaires $X_A$, $X_D$, $W$ et $V_D$ sont reliées par trois équations à ce stade. Ce sont la définition de $W$, le raccordement du champ et l’expression électrostatique de $V_D$. Les profils du champ et du potentiel sont déjà déterminés en fonction de ces grandeurs et du choix de référence. **Il manque une équation**, apportée par l’équilibre entre diffusion et dérive.

### Q44

*Repère du sujet III.A.a.10.*

#### Solution

En combinant la neutralité de la ZCE avec $W=X_D-X_A$, on obtient

$$\boxed{X_A=-\frac{N_D}{N_A+N_D}W}$$

$$\boxed{X_D=\frac{N_A}{N_A+N_D}W}$$

On introduit la concentration $N_{\mathrm{eff}}=N_A N_D/(N_A+N_D)$. L’expression de $V_D$ devient

$$V_D=\frac{eN_{\mathrm{eff}}W^2}{2\varepsilon}$$

La largeur est positive.

$$\boxed{W=\sqrt{\frac{2\varepsilon V_D}{e}\left(\frac{1}{N_A}+\frac{1}{N_D}\right)}}$$

## III.A.b — Potentiel de diffusion $V_D$

### Q45

*Repère du sujet III.A.b.1.*

#### Solution

La loi de Fick donne le flux de particules $-D\,\mathrm dc/\mathrm dX$. Multiplié par la charge $q=se$, il fournit

$$\boxed{J_D=-seD\frac{\mathrm dc}{\mathrm dX}}$$

La vitesse de dérive vaut $s\mu_{\mathrm{el}}\mathcal E$. Le courant de conduction est donc

$$\boxed{J_C=e\mu_{\mathrm{el}}c\mathcal E}$$

### Q46

*Repère du sujet III.A.b.2.*

#### Solution

La relation d’Einstein s’écrit $\mu_{\mathrm{el}}=DK$. Ainsi, en ajoutant les deux contributions et en remplaçant le champ par $-\mathrm d\psi/\mathrm dX$,

$$\boxed{J=-De\left(s\frac{\mathrm dc}{\mathrm dX}+cK\frac{\mathrm d\psi}{\mathrm dX}\right)}$$

### Q47

*Repère du sujet III.A.b.3.*

#### Solution

En l’absence de courant, on divise par la concentration $c>0$ et on choisit la forme

$$\boxed{\mathrm d\Omega=\frac{\mathrm dc}{c}+sK\,\mathrm d\psi}$$

Son intégrale de A à D donne

$$\ln\!\left(\frac{c_D}{c_A}\right)=-sKV_D$$

Pour les électrons, $s=-1$, $c_A=n_i^2/N_A$ et $c_D=N_D$ dans l’approximation de fort dopage devant $n_i$. On obtient

$$\boxed{KV_D=\ln\!\left(\frac{N_A N_D}{n_i^2}\right)}$$

Les trous donnent le même résultat, car leur rapport $c_D/c_A$ est l’inverse de celui des électrons.

### Q48

*Repère du sujet III.A.b.4.*

#### Solution

$$V_D=\frac{k_BT_a}{e}\ln\!\left(\frac{N_A N_D}{n_i(T_a)^2}\right)$$

Le rapport sous le logarithme vaut $10^{13}$ et la tension thermique vaut $25{,}85\,\mathrm{mV}$.

$$\boxed{V_D\simeq 0{,}774\,\mathrm V}$$

### Q49

*Repère du sujet III.A.b.5.*

#### Solution

Avec $\varepsilon\simeq 8{,}8\times 10^{-11}\,\mathrm{F\,m^{-1}}$ et $N_{\mathrm{eff}}\simeq 10^{21}\,\mathrm{m^{-3}}$,

$$W=\sqrt{\frac{2\varepsilon V_D}{eN_{\mathrm{eff}}}}$$

$$\boxed{W\simeq 0{,}92\,\mathrm{\mu m}}$$

**Cette largeur est grande devant la distance interatomique**, de l’ordre de quelques dixièmes de nanomètre, ce qui justifie de décrire la ZCE globalement par des champs continus. Une comparaison avec l’épaisseur de chaque région dopée fixe la pertinence de l’approximation de régions extérieures étendues.

### Q50

*Repère du sujet III.A.b.6.*

#### Solution

Le champ moyen en norme vaut $V_D/W$ et le maximum en norme $\mathcal E^*=\lvert\mathcal E(0)\rvert$ est réalisé en $X=0$.

$$\mathcal E^*=\frac{2V_D}{W}$$

$$\boxed{\mathcal E^*\simeq 1{,}7\times10^6\,\mathrm{V\,m^{-1}}}$$

Pour examiner un risque de claquage, **on compare le maximum au champ critique de claquage du semi-conducteur considéré**. À titre d’échelle pour l’agitation thermique sur la traversée de la ZCE, $k_BT/(eW)$ est de l’ordre de $3\times10^4\,\mathrm{V\,m^{-1}}$.

## III.B — Jonction PN hors équilibre, en régime stationnaire

## III.B.a — Capacité de transition

### Q51

*Repère du sujet III.B.a.1.*

#### Solution

En conservant le profil de charges abrupt, on remplace $V_D$ par $V_D-V$ dans la relation électrostatique.

$$\boxed{W(V)=\sqrt{\frac{2\varepsilon(V_D-V)}{eN_{\mathrm{eff}}}}}$$

Cette relation vaut pour $V<V_D$ dans le domaine de l’approximation. **Une polarisation inverse élargit la ZCE et une polarisation directe la rétrécit.**

### Q52

*Repère du sujet III.B.a.2.*

#### Solution

La zone chargée de N a pour volume $SX_D(V)$ et pour densité de charge fixe $eN_D$. Comme $N_DX_D(V)=N_{\mathrm{eff}}W(V)$,

$$\boxed{Q^+(V)=eS N_{\mathrm{eff}}W(V)}$$

### Q53

*Repère du sujet III.B.a.3.*

#### Solution

La dérivée de la relation pour $W^2$ donne

$$\frac{\mathrm dW}{\mathrm dV}=-\frac{\varepsilon}{eN_{\mathrm{eff}}W(V)}$$

En utilisant la définition $C_T=-\mathrm dQ^+/\mathrm dV$ du sujet,

$$\boxed{C_T(V)=\frac{\varepsilon S}{W(V)}}$$

La capacité est positive et a la forme de celle d’un condensateur plan de surface $S$ et d’épaisseur $W(V)$. Ici, la variation de charge provient du **déplacement des bords de la zone déplétée**.

### Q54

*Repère du sujet III.B.a.4.*

#### Solution

$$\boxed{\frac{C_T(V)}{C_T^0}=\left(1-\frac{V}{V_D}\right)^{-1/2}}$$

Le tracé en fonction de $u=V/V_D$ est **croissant et convexe**, passe par $(0,1)$ et se situe sous 1 en polarisation inverse. La prolongation mathématique tend vers zéro lorsque $u$ tend vers $-\infty$ et présente une asymptote verticale en $u=1$. Ces limites sont celles du modèle abrupt. Le claquage en inverse et la perte du régime de faible déséquilibre en direct restreignent le domaine physique du tracé.

### Q55

*Repère du sujet III.B.a.5.*

#### Solution

$$C_T^0=\frac{\varepsilon S}{W(0)}$$

Avec $S=10^{-6}\,\mathrm{m^2}$ et $W(0)\simeq0{,}92\,\mathrm{\mu m}$,

$$\boxed{C_T^0\simeq 9{,}6\times 10^{-11}\,\mathrm F}$$

### Q56

*Repère du sujet III.B.a.6.*

#### Solution

Une **diode varicap** exploite cette dépendance en polarisation inverse. La tension continue de commande change la fréquence d’accord d’un circuit résonant dans lequel la diode sert de condensateur variable.

### Q57

*Repère du sujet III.B.a.7.*

#### Solution

La variation de la tension entraîne une variation de la charge $-Q^+$ du côté P. Pour un courant orienté de P vers N,

$$\boxed{i_T(t)=C_T(V(t))\frac{\mathrm dV}{\mathrm dt}}$$

**Ce courant capacitif s’ajoute au courant de conduction.** Il existe aussi en polarisation inverse et son amplitude augmente avec la fréquence à excursion de tension fixée dans l’approximation de petit signal.

## III.B.b — Comparaison des variations relatives de concentration des majoritaires et minoritaires

### Q58

*Repère du sujet III.B.b.1.*

#### Solution

En zone P, les accepteurs ionisés sont négatifs. En zone N, les donneurs ionisés sont positifs. La neutralité locale donne respectivement

$$\boxed{p_P-n_P=N_A}$$

$$\boxed{n_N-p_N=N_D}$$

### Q59

*Repère du sujet III.B.b.2.*

#### Solution

Dans chaque région, la concentration des dopants ionisés est inchangée. La soustraction des équations de neutralité donne, en zone P,

$$\boxed{\Delta p_P(y)=\Delta n_P(y)}$$

En zone N, elle donne

$$\boxed{\Delta p_N(x)=\Delta n_N(x)}$$

### Q60

*Repère du sujet III.B.b.3.*

#### Solution

À variation absolue commune, le rapport entre la variation relative du majoritaire et celle du minoritaire est le rapport entre leurs concentrations d’équilibre prises dans l’ordre inverse. En P, le facteur $n_P^0/p_P^0$ est estimé par

$$\frac{n_i^2}{N_A^2}=10^{-10}$$

En N, le facteur $p_N^0/n_N^0$ est estimé par

$$\frac{n_i^2}{N_D^2}=10^{-16}$$

Les **variations relatives des majoritaires sont négligeables** devant celles des minoritaires. En faible injection, les majoritaires restent pratiquement à leurs valeurs d’équilibre.

## III.B.c — Traversée de la zone de charge d’espace

### Q61

*Repère du sujet III.B.c.1.*

#### Solution

Sous faible déséquilibre, le potentiel entre D et A est $V_D-V$. Le rapport des concentrations de trous de D à A est donc $\exp[-K(V_D-V)]$. Pour les électrons, le signe de la charge est opposé et le rapport demandé suit l’ordre inverse. Les deux rapports ont finalement le même facteur.

$$\boxed{\frac{p_N(X_D)}{p_P(X_A)}=\frac{n_i^2}{N_A N_D}\exp(KV)}$$

$$\boxed{\frac{n_P(X_A)}{n_N(X_D)}=\frac{n_i^2}{N_A N_D}\exp(KV)}$$

### Q62

*Repère du sujet III.B.c.2.*

#### Solution

On prend $p_P(X_A)\simeq N_A$ et $n_N(X_D)\simeq N_D$, puis on soustrait les concentrations minoritaires d’équilibre. Au bord D,

$$\boxed{\Delta p_N(X_D)=\frac{n_i^2}{N_D}\bigl[\exp(KV)-1\bigr]}$$

Au bord A,

$$\boxed{\Delta n_P(X_A)=\frac{n_i^2}{N_A}\bigl[\exp(KV)-1\bigr]}$$

La neutralité donne $\Delta n_N(X_D)=\Delta p_N(X_D)$ et $\Delta p_P(X_A)=\Delta n_P(X_A)$.

## III.B.d — Diffusion–recombinaison en zones neutres

### Q63

*Repère du sujet III.B.d.1.*

#### Solution

Dans la zone considérée, on note $\Delta$ l’écart commun à $n$ et $p$. Comme $n^0p^0=n_i^2$, le taux net de recombinaison de II.B-7 vaut

$$-\tau_{CR}=a(n^0+p^0)\Delta+a\Delta^2$$

Si $|\Delta|\ll n^0+p^0$, ce taux est linéaire en $\Delta$. On retrouve la forme de III.B-15 avec une durée de vie inversement proportionnelle à la somme des concentrations d’équilibre. Ainsi, si le même coefficient $a$ est retenu,

$$\boxed{\tau_e\simeq\frac{1}{aN_A}}$$

$$\boxed{\tau_t\simeq\frac{1}{aN_D}}$$

**Les formes des deux modèles sont compatibles à l’ordre linéaire en faible injection.** En cas de déficit de porteurs, le taux algébrique de recombinaison est négatif, ce qui correspond à une création nette. Un coefficient $a$ commun aux deux zones conduirait à un rapport $\tau_e/\tau_t\simeq N_D/N_A=10^3$. Les durées de vie de l’ordre de la microseconde données pour les deux zones sont des paramètres effectifs du modèle III.B, ce qui revient à permettre des coefficients de recombinaison différents dans les deux zones.

### Q64

*Repère du sujet III.B.d.2.*

#### Solution

Pour une concentration $c$ et une abscisse locale $\xi$ mesurée vers l’extérieur, le flux de particules vaut $F=-D\,\mathrm dc/\mathrm d\xi$. Le bilan stationnaire d’une tranche donne

$$0=-\frac{\mathrm dF}{\mathrm d\xi}-\frac{c-c^0}{\tau}$$

Les concentrations d’équilibre sont uniformes. En zone N et en zone P, on obtient respectivement

$$\boxed{L_t^2\frac{\mathrm d^2\Delta p_N}{\mathrm dx^2}=\Delta p_N}$$

$$\boxed{L_e^2\frac{\mathrm d^2\Delta n_P}{\mathrm dy^2}=\Delta n_P}$$

### Q65

*Repère du sujet III.B.d.3.*

#### Solution

Dans chaque zone, les deux solutions élémentaires sont les exponentielles croissante et décroissante. Les régions neutres sont longues devant $L_e$ ou $L_t$, donc l’écart s’annule au loin et seule l’exponentielle décroissante subsiste. Avec les conditions aux limites de III.B.c.2,

$$\boxed{\Delta p_N(x)=\frac{n_i^2}{N_D}\bigl[\exp(KV)-1\bigr]\exp(-x/L_t)}$$

$$\boxed{\Delta n_P(y)=\frac{n_i^2}{N_A}\bigl[\exp(KV)-1\bigr]\exp(-y/L_e)}$$

### Q66

*Repère du sujet III.B.d.4.*

#### Solution

Tracer les quatre plateaux d’équilibre de la figure 7 en pointillé, avec A et D aux limites de la ZCE. Comme $\exp(KV)-1>0$, les quatre profils hors ZCE sont **au-dessus de leur plateau**, avec une surconcentration maximale aux bords.

| Zone | Minoritaire | Majoritaire |
|---|---|---|
| P, à gauche de A | $n_P^0+\Delta n_P(y)$ croît vers A, avec une longueur de diffusion $L_e$. | $p_P^0$ reçoit la même surconcentration absolue. Le profil est presque plat à l’échelle de $p_P^0$. |
| N, à droite de D | $p_N^0+\Delta p_N(x)$ décroît en s’éloignant de D, avec une longueur de diffusion $L_t$. | $n_N^0$ reçoit la même surconcentration absolue. Le profil est presque plat à l’échelle de $n_N^0$. |

Les quatre branches rejoignent leurs plateaux loin des bords. La figure 7 sert de repère pour les branches extérieures à la ZCE.

## III.B.e — Accès à la caractéristique courant–tension

### Q67

*Repère du sujet III.B.e.1.*

#### Solution

Les composantes locales de diffusion sont $J_N^t=-eD_t\,\mathrm dp_N/\mathrm dx$ et $J_P^e=+eD_e\,\mathrm dn_P/\mathrm dy$. Les dérivées des profils donnent

$$\boxed{J_N^t(x)=e\frac{D_t}{L_t}\frac{n_i^2}{N_D}\bigl[\exp(KV)-1\bigr]\exp(-x/L_t)}$$

$$\boxed{J_P^e(y)=-e\frac{D_e}{L_e}\frac{n_i^2}{N_A}\bigl[\exp(KV)-1\bigr]\exp(-y/L_e)}$$

### Q68

*Repère du sujet III.B.e.2.*

#### Solution

On place les frontières A et D de la figure 7 sur un axe global $X$ orienté vers N. On note $j^e$ et $j^t$ les projections globales des courants des électrons et des trous. En zone P, $j^e=-J_P^e$ croît vers A depuis zéro au loin. En zone N, $j^t=J_N^t$ décroît de D vers zéro au loin. Les deux courants sont positifs pour $V>0$.

Dans le repère local de P, $J_P^e$ est négatif et remonte vers zéro quand $y$ augmente.

Dans la ZCE, la production et la recombinaison sont négligées. Le bilan stationnaire impose donc **un plateau de courant par espèce**, avec

$$\boxed{j^e(X)=-J_P^e(0)}$$

$$\boxed{j^t(X)=J_N^t(0)}$$

### Q69

*Repère du sujet III.B.e.3.*

#### Solution

Dans la ZCE et dans chaque zone neutre, le courant total $J$ est uniforme. On complète les courbes par $j^e=J-j^t$ en zone N et $j^t=J-j^e$ en zone P.

| Région parcourue dans le sens de $X$ croissant | Courant d’électrons $j^e$ | Courant de trous $j^t$ |
|---|---|---|
| P, jusqu’à A | Croît de zéro à $-J_P^e(0)$. | Décroît de $J$ à $J_N^t(0)$. |
| ZCE | Plateau à $-J_P^e(0)$. | Plateau à $J_N^t(0)$. |
| N, à partir de D | Croît de $-J_P^e(0)$ à $J$. | Décroît de $J_N^t(0)$ à zéro. |

Les composantes locales demandées se lisent en considérant $J_N^e(x)=j^e(X_D+x)$, tandis que

$$\boxed{J_P^t(y)=-j^t(X_A-y)}$$

### Q70

*Repère du sujet III.B.e.4.*

#### Solution

Dans la ZCE, $J=J_N^t(0)-J_P^e(0)$. En regroupant les deux amplitudes,

$$J_{\mathrm{inv}}=en_i^2\left(\frac{D_t}{N_D L_t}+\frac{D_e}{N_A L_e}\right)$$

$$\boxed{J(V)=J_{\mathrm{inv}}\bigl[\exp(KV)-1\bigr]}$$

Le courant est nul à $V=0$. Pour $|KV|\ll1$, le courant est proportionnel à la tension, avec une pente $KJ_{\mathrm{inv}}$.

En direct, il croît exponentiellement dès que $KV\gg1$, tant que l’injection reste faible. En inverse, il tend vers $-J_{\mathrm{inv}}$ pour $-KV\gg1$, avant tout claquage. **L’asymétrie entre courant direct et inverse donne le comportement redresseur.**

### Q71

*Repère du sujet III.B.e.5.*

#### Solution

La courbe $I(V)=S J(V)$ passe par l’origine, monte avec la tension et est convexe. Elle tend en inverse vers le plateau $-SJ_{\mathrm{inv}}$. La loi des mailles impose la droite de charge

$$\boxed{I=\frac{U-V}{\mathcal R}}$$

**Le point de fonctionnement est l’intersection** de cette droite décroissante avec la caractéristique croissante de la diode. Pour une résistance strictement positive, l’intersection est unique. Les droites se translatent parallèlement quand $U$ varie, de l’ordonnée à l’origine $-U_0/\mathcal R$ à $+U_0/\mathcal R$. Le point parcourt l’arc compris entre les deux intersections extrêmes, **de la branche inverse à la branche directe en passant par l’origine**.

## III.C — Modèle de la jonction en régime dynamique

## III.C.a — Traversée de la ZCE

### Q72

*Repère du sujet III.C.a.1.*

#### Solution

D’après (III.B-14), les concentrations minoritaires en bord de ZCE s’obtiennent en multipliant leur valeur d’équilibre par $\exp(KV(t))$. Au premier ordre en $K\delta V(t)$,

$$\boxed{n_P(X_A,t)\simeq \frac{n_i^2}{N_A}\exp(KV_{\mathrm{st}})\bigl[1+K\delta V(t)\bigr]}$$

$$\boxed{p_N(X_D,t)\simeq \frac{n_i^2}{N_D}\exp(KV_{\mathrm{st}})\bigl[1+K\delta V(t)\bigr]}$$

### Q73

*Repère du sujet III.C.a.2.*

#### Solution

On prend $V_{\mathrm{eq}}$ dans l’écriture de cette question au sens de $V_{\mathrm{st}}$, la polarisation constante autour de laquelle on développe. Avec $\delta V(t)=\Re[\delta\widetilde V\exp(\mathrm j\omega t)]$, les homologues complexes sont

$$\boxed{\underline n_P(X_A,t)=n_{P\mathrm{st}}(X_A)\bigl[1+K\delta\widetilde V\exp(\mathrm j\omega t)\bigr]}$$

$$\boxed{\underline p_N(X_D,t)=p_{N\mathrm{st}}(X_D)\bigl[1+K\delta\widetilde V\exp(\mathrm j\omega t)\bigr]}$$

## III.C.b — Zones de diffusion-recombinaison hors ZCE

### Q74

*Repère du sujet III.C.b.1.*

#### Solution

On note $u$ la distance au bord de la ZCE dans la zone neutre étudiée ($u=y$ côté P et $u=x$ côté N).

Le flux de particules suivant $u$ vaut $-D\,\partial_u c$. Pour une tranche, le flux entrant moins le flux sortant donne, par unité de volume, $D\,\partial_u^2c$. La recombinaison apporte le terme $-(c-c^0)/\tau$. Le bilan s’écrit

$$\partial_t c=D\,\partial_u^2 c-\frac{c-c^0}{\tau}$$

En soustrayant l’équation du profil stationnaire $c_{\mathrm{st}}(u)$, on trouve

$$\boxed{\partial_t\delta c=D\,\partial_u^2\delta c-\frac{\delta c}{\tau}}$$

### Q75

*Repère du sujet III.C.b.2.*

#### Solution

Pour $\delta\underline c=\delta\widetilde c(u,\omega)\exp(\mathrm j\omega t)$, le bilan devient

$$D\,\frac{\mathrm d^2\delta\widetilde c}{\mathrm du^2}=\left(\frac{1}{\tau}+\mathrm j\omega\right)\delta\widetilde c$$

Avec $\Omega=\omega\tau$ et $L^2=D\tau$, on obtient

$$\boxed{\ell^2\,\frac{\mathrm d^2\delta\widetilde c}{\mathrm du^2}=\delta\widetilde c}$$

$$\boxed{\ell=\frac{L}{\sqrt{1+\mathrm j\Omega}}}$$

La racine est choisie de partie réelle positive et tend vers $1$ lorsque $\Omega$ tend vers zéro.

### Q76

*Repère du sujet III.C.b.3.*

#### Solution

Pour $\omega\tau\ll1$, l’équation se ramène à celle de la diffusion-recombinaison stationnaire et la longueur d’atténuation tend vers $L$. Lorsque $\omega\tau$ augmente, $\ell$ devient sensiblement complexe. Le profil décroissant a pour longueur d’atténuation $1/\Re(1/\ell)$, qui diminue avec $\omega$.

Dans la limite $\omega\tau\gg1$, si la condition d’injection en bord de ZCE reste valide, la diffusion équilibre surtout le terme d’accumulation $\mathrm j\omega\delta\widetilde c$. La longueur d’atténuation tend alors vers $\sqrt{2D/\omega}$ et la phase varie avec la distance au bord.

### Q77

*Repère du sujet III.C.b.4.*

#### Solution

En notant $z(u)=\delta\widetilde c(u)$, la condition $z(u)\to0$ loin du bord impose $k=-\sqrt{1+\mathrm j\Omega}/L$ pour l’axe local $u\geq0$. Au premier ordre, à $u/L$ fixé,

$$\boxed{z(u)=z_0\exp(-u/L)\left(1-\mathrm j\frac{\Omega u}{2L}\right)+O(\Omega^2)}$$

On obtient le même développement en écrivant le facteur de phase $\exp[-\mathrm j\Omega u/(2L)]$. La concentration oscille partout à la pulsation $\omega$, avec **un retard de phase croissant avec la distance au bord**, égal à $\Omega u/(2L)$ à cet ordre. Dans le repère global de la figure 7, la distance $u$ vaut $X-X_D$ côté N et $X_A-X$ côté P.

## III.C.c — Impédance de la jonction

### Q78

*Repère du sujet III.C.c.1.*

#### Solution

L’origine de l’axe local $u$ est le bord de la ZCE. L’amplitude complexe à ce bord est

$$\boxed{z(0)=c_{\mathrm{st}}(0)\,K\,\delta\widetilde V}$$

### Q79

*Repère du sujet III.C.c.2.*

#### Solution

Posons $\gamma=\sqrt{1+\mathrm j\Omega}/L$. Dans la zone neutre, le courant suivant $u$ est le flux diffusif multiplié par $q$. On a

$$\boxed{\delta\widetilde\varphi(u)=qD\gamma\,c_{\mathrm{st}}(0)\,K\delta\widetilde V\,\exp(-\gamma u)}$$

À l’origine, au premier ordre en $\Omega$,

$$\boxed{\delta\widetilde\varphi(0)\simeq \frac{qD}{L}\,c_{\mathrm{st}}(0)\,K\delta\widetilde V\left(1+\mathrm j\frac{\Omega}{2}\right)}$$

### Q80

*Repère du sujet III.C.c.3.*

#### Solution

Le courant des trous est compté suivant $x$ et celui des électrons suivant $y$. La projection du second sur l’axe global $X$ change son signe. Comme $q=-e$ pour les électrons, les deux contributions s’ajoutent. La ZCE étant traitée sans recombinaison ni stockage de porteurs mobiles dans ce calcul, la densité de courant de diffusion à travers la jonction s’écrit, au premier ordre en fréquence,

$$\delta\widetilde J\simeq K\delta\widetilde V\,e\left[\frac{D_t p_{N\mathrm{st}}(X_D)}{L_t}\left(1+\mathrm j\frac{\omega\tau_t}{2}\right)+\frac{D_e n_{P\mathrm{st}}(X_A)}{L_e}\left(1+\mathrm j\frac{\omega\tau_e}{2}\right)\right]$$

Pour une durée de vie commune $\tau$, la somme des préfacteurs vaut $J_{\mathrm{inv}}\exp(KV_{\mathrm{st}})$. La loi statique de III.B.e.4 donne donc

$$\boxed{\delta\widetilde J\simeq (J_{\mathrm{st}}+J_{\mathrm{inv}})\left(1+\mathrm j\frac{\Omega}{2}\right)K\delta\widetilde V}$$

L’expression (III.C-18) avec $J_{\mathrm{st}}$ seul s’obtient en **polarisation directe telle que $\exp(KV_{\mathrm{st}})\gg1$**, tout en restant dans le régime de faible déséquilibre.

### Q81

*Repère du sujet III.C.c.4.*

#### Solution

L’admittance surfacique $Y_d$ est le rapport $\delta\widetilde J/\delta\widetilde V$. Pour une durée commune $\tau$, ou la durée pondérée au premier ordre,

$$\boxed{Y_d(\omega)\simeq g_d+\mathrm j\omega\,\frac{g_d\tau}{2}}$$

$$\boxed{g_d=KJ_{\mathrm{inv}}\exp(KV_{\mathrm{st}})}$$

Pour une jonction de section $S$, la branche de diffusion se représente par une résistance de valeur $1/(Sg_d)$ en parallèle avec un condensateur de capacité $Sg_d\tau/2$.

### Q82

*Repère du sujet III.C.c.5.*

#### Solution

Sur le graphique de $J(V)$, $g_d$ est la pente de la tangente au point de polarisation.

$$\boxed{g_d=J'(V_{\mathrm{st}})}$$

Si la caractéristique mesurée est $I(V)$, il faut diviser sa pente par la section $S$.

### Q83

*Repère du sujet III.C.c.6.*

#### Solution

La partie imaginaire de $Y_d$ traduit le stockage réversible de porteurs minoritaires injectés dans les zones neutres. Le courant contribue à faire varier cette population lorsque la tension varie. Dans le domaine $\omega\tau\ll1$,

$$\boxed{\tau\simeq\frac{2\,\Im(Y_d)}{\omega\,\Re(Y_d)}}$$

On applique un petit signal sinusoïdal autour de $V_{\mathrm{st}}$ et on mesure les composantes du courant en phase et en quadrature avec la tension. On peut aussi mesurer la pente de $\Im(Y_d)$ en fonction de $\omega$. Si l’on mesure l’admittance totale, on retire la contribution de la capacité de transition. En présence de deux durées de vie, cette mesure donne leur moyenne pondérée définie en III.C.c.3.

### Q84

*Repère du sujet III.C.c.7.*

#### Solution

Les deux capacités sont soumises à la même perturbation de la tension de jonction. Le courant associé à la variation de largeur de la ZCE s’ajoute au courant associé au stockage de minoritaires. **Les capacités sont en parallèle**, avec la résistance dynamique. En notant $C_d=Sg_d\tau/2$ la capacité de diffusion de la jonction entière,

$$\boxed{C_{\mathrm{eq}}=C_T(V_{\mathrm{st}})+C_d}$$

## Bilan

Le produit $np$ à l’équilibre fixe la concentration minoritaire dès que le dopage détermine la concentration majoritaire. Dans la photorésistance, l’absorption exponentielle du flux alimente une dynamique de création-recombinaison. À l’obscurité, la fin du transitoire révèle le temps de relaxation intrinsèque. Dans la jonction PN, l’intégration de la loi de Gauss donne une largeur de déplétion d’environ $0{,}92\,\mathrm{\mu m}$ à l’équilibre. Le courant continu dépend de l’injection de minoritaires aux bords de cette zone, et le modèle dynamique associe à la conductance différentielle deux capacités en parallèle.
