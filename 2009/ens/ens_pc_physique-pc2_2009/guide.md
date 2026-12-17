# ENS PC — Physique PC2 2009 · Corrigé guidé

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

L’épreuve est longue et les chaînes de calcul sont de difficulté inégale. Les estimations de I.A, le seuil optique et la loi d’atténuation de II.A, puis le profil de champ de III.A sont de bons points d’entrée. En III.B et III.C, les calculs demandent de distinguer l’axe global des deux axes locaux. Si une dérivation de la partie I prend du temps, reprendre les résultats rappelés en tête de III et poursuivre. La partie II et l’étude de la jonction sont largement indépendantes.

Pour travailler une question, commencer par identifier le phénomène qui fixe le signe du terme dominant. Lire une indication en cas de blocage, écrire au brouillon le bilan ou la condition au bord, puis comparer avec la solution.

## Partie I — Propriétés électriques d’un matériau semiconducteur

La conductivité révèle la faible population de porteurs d’un semiconducteur pur. On compare ensuite deux énergies d’activation, puis on établit la relation entre les populations d’électrons et de trous à l’équilibre. Les estimations d’ordre de grandeur en I.A et I.B permettent de vérifier les hypothèses utilisées en I.C.

## I.A — Semiconducteur intrinsèque

**Rappel de cours.** Dans un matériau homogène, des porteurs de concentration $c$ animés d’une vitesse de dérive $\vec v$ donnent une densité de courant $\vec j=cq\vec v$. D’après la définition de la mobilité, la contribution à la conductivité est $c|q|\mu_{\rm el}$. Les électrons et les trous dérivent en sens opposés et leurs contributions au courant s’additionnent.

### Q1

*Repère du sujet I.A..1.*

> [!INDICATION]
> Pour un métal monovalent, partir du nombre d’atomes contenus dans un centimètre cube. Comment le relier à la masse volumique et à la masse molaire ?

#### Solution

Prenons du cuivre avec un électron de conduction par atome, une masse volumique $\rho_M\simeq8{,}9\,\mathrm{g\,cm^{-3}}$ et une masse molaire $M\simeq63{,}5\,\mathrm{g\,mol^{-1}}$. En notant $\mathcal N$ la constante d’Avogadro, on obtient

$$n_M\simeq\frac{\rho_M\mathcal N}{M}$$

$$\boxed{n_M\simeq8{,}4\times10^{22}\,\mathrm{cm^{-3}}}$$

### Q2

*Repère du sujet I.A..2.*

> [!INDICATION]
> Écrire la loi d’Ohm locale pour le métal, puis pour le semiconducteur. Quels porteurs contribuent dans chacun des milieux ?

> [!INDICATION]
> Utiliser le rapport des deux conductivités pour éliminer la charge élémentaire. Dans le cristal pur, chaque promotion d’un électron dans la bande de conduction libère une place dans la bande de valence.

#### Solution

La densité de courant due aux électrons du métal donne $\sigma_M=e n_M\mu_M$. Dans le semiconducteur intrinsèque, les deux espèces ont la même concentration $n_i$. En prenant $\mu_{SC}$ comme mobilité représentative de chacune, $\sigma_{SC}\simeq 2e n_i\mu_{SC}$. Par conséquent,

$$n_i\simeq\frac{\sigma_{SC}}{2\sigma_M}\frac{\mu_M}{\mu_{SC}}n_M$$

$$\boxed{n_i\simeq4\times10^9\,\mathrm{cm^{-3}}}$$

Une estimation avec une seule mobilité effective pour les deux contributions change le résultat d’un facteur de l’ordre de l’unité.

> [!PIEGE]
> L’électron et le trou ont des vitesses de dérive opposées. Le changement de signe de la charge rétablit le même sens du courant. Une soustraction des deux contributions conduirait à une conductivité nulle pour des mobilités égales.

### Q3

*Repère du sujet I.A..3.*

> [!INDICATION]
> Écrire l’équation d’état du gaz parfait directement avec le nombre de particules. Convertir le volume après le calcul en unités SI.

#### Solution

À la pression standard $P^\circ=10^5\,\mathrm{Pa}$ et à la température ambiante $T_a=300\,\mathrm K$, l’équation d’état donne

$$n_{GP}=\frac{P^\circ}{k_BT_a}$$

$$\boxed{n_{GP}\simeq2{,}4\times10^{19}\,\mathrm{cm^{-3}}}$$

### Q4

*Repère du sujet I.A..4.*

> [!INDICATION]
> Comparer d’abord les trois concentrations. Pour tester l’effet des interactions résiduelles, estimer la distance typique entre deux électrons à partir du volume moyen par porteur.

#### Solution

La densité de porteurs intrinsèques est très inférieure à celle du gaz parfait, elle-même très inférieure à celle des électrons du métal.

Les électrons de conduction du semiconducteur intrinsèque sont séparés typiquement de $d_i\sim n_i^{-1/3}$, soit quelques micromètres. À cette distance, l’énergie coulombienne, même calculée avec $\varepsilon_0$, est de l’ordre de $10^{-4}\,\mathrm{eV}$, bien inférieure à $k_BT_a\simeq0{,}026\,\mathrm{eV}$. En négligeant les interactions avec le réseau, **le modèle du gaz parfait dilué est justifié à température ambiante**. Les faibles occupations des états de conduction, établies en I.C, autorisent la description statistique classique.

> [!METHODE]
> Distinguer deux tests. Pour les interactions, comparer l’énergie d’interaction à $k_BT$. Pour l’occupation des états, comparer la concentration à la densité effective d’états $N_e$ lorsque cette dernière est connue. La comparaison au gaz parfait sous un bar sert d’abord à prendre la mesure de la dilution.

### Q5

*Repère du sujet I.A..5.*

> [!INDICATION]
> Identifier l’écart minimal entre un état occupé de la bande de valence et un état de la bande de conduction. Le comparer à l’échelle d’énergie thermique.

#### Solution

L’excitation interbande exige une énergie au moins égale à $E_G$. Le critère d’ordre de grandeur $k_BT_G\sim E_G$ donne

$$T_G\sim\frac{E_G}{k_B}$$

$$\boxed{T_G\sim1{,}2\times10^4\,\mathrm K}$$

$$\alpha_G=\frac{T_G}{T_a}$$

$$\boxed{\alpha_G\sim40}$$

**À température ambiante, la population de la bande de conduction intrinsèque est très faible.** L’estimation fixe une échelle d’activation et le seuil dépend de la fraction considérée comme appréciable. En particulier, la loi intrinsèque de I.C fait intervenir $E_G/2$ dans son exponentielle, ce qui donne la même séparation d’échelles.

## I.B — Semiconducteur dopé

Les impuretés de type N laissent un ion fixe positif quand elles cèdent un électron à la bande de conduction. Les impuretés de type P capturent un électron de la bande de valence, ce qui laisse un trou mobile et un ion fixe négatif. Dans les deux cas, le niveau de l’impureté est proche du bord de bande concerné. La figure 3 permet de suivre le passage du régime de faible ionisation au régime intrinsèque.

### Q6

*Repère du sujet I.B..1.*

> [!INDICATION]
> Reprendre le critère d’activation de I.A..5 en identifiant la transition représentée sur chaque diagramme de la figure 2.

#### Solution

L’ionisation d’un donneur requiert l’énergie $\delta_D=E_C-E_D$. Celle d’un accepteur requiert $\delta_A=E_A-E_V$. Avec la valeur commune $\delta=0{,}01\,\mathrm{eV}$ et le critère $k_BT_{\rm dop}\sim\delta$,

$$T_{\rm dop}\sim\frac{\delta}{k_B}$$

$$\boxed{T_{\rm dop}\sim1{,}2\times10^2\,\mathrm K}$$

$$\alpha_{\rm dop}=\frac{T_{\rm dop}}{T_a}$$

$$\boxed{\alpha_{\rm dop}\sim0{,}4}$$

**L’ionisation des impuretés est favorisée à température ambiante**, pour laquelle $T_a$ dépasse $T_{\rm dop}$ tout en restant très inférieure à $T_G$. Le palier de la figure 3 autorise l’approximation d’une ionisation complète au voisinage de $T_a$.

### Q7

*Repère du sujet I.B..2.*

> [!INDICATION]
> L’abscisse de la figure 3 est inversement proportionnelle à la température. Repérer le point correspondant à la température ambiante avant d’y situer les deux échelles d’activation.

> [!INDICATION]
> Pour établir une courbe expérimentale de concentration, chercher une grandeur de transport mesurable et préciser les autres paramètres intervenant dans sa conversion. Pour les applications, examiner la pente de la courbe.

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

> [!PIEGE]
> Un balayage vers la droite correspond à un refroidissement. Une résistance mesurée dépend à la fois des populations et des mobilités. Un tracé quantitatif de $n(T)$ exige d’évaluer l’effet de ces dernières. Le plateau décrit ici la concentration et ne garantit pas à lui seul une résistance indépendante de la température.

### Q8

*Repère du sujet I.B..3.*

> [!INDICATION]
> Sur la figure 3, identifier la concentration maximale de la zone $(A,C)$. Comparer les ordres de grandeur comme dans I.A..4 et examiner l’effet du gel des donneurs.

#### Solution

De $A$ à $C$, la concentration ne dépasse guère $N_D$, soit $10^{16}\,\mathrm{cm^{-3}}$, plus de trois ordres de grandeur de moins que $n_{GP}$.

La distance typique entre électrons est d’au moins quelques dizaines de nanomètres. En prenant la permittivité relative de l’ordre de dix utilisée dans la partie III, l’énergie coulombienne à cette distance est de quelques milliélectronvolts, inférieure à $k_BT_a$. Au voisinage du plateau la densité électronique est de plus très inférieure à la densité effective d’états de la bande de conduction, $N_e(T_a)\simeq10^{19}\,\mathrm{cm^{-3}}$. Du côté froid, le gel des donneurs réduit encore la population d’électrons libres. **Le modèle du gaz parfait non dégénéré reste une approximation cohérente sur ce domaine dans le cadre du sujet.** La comparaison de concentrations seule ne suffirait pas à garantir l’absence d’interactions à toute température.

## I.C — Constante d’équilibre

**Rappel de méthode.** Les deux lois de concentration (I.C-2) contiennent le même potentiel chimique $\mu$ avec des signes opposés. Le produit des concentrations élimine donc $\mu$. En revanche, leur quotient permet de retrouver $\mu$. Une fois le produit connu, une équation de neutralité ou l’identification du porteur majoritaire ferme le problème.

### Q9

*Repère du sujet I.C..1.*

> [!INDICATION]
> Multiplier les deux expressions (I.C-2) et simplifier l’exposant avant d’interpréter la dépendance en température.

#### Solution

Dans le produit, les contributions en $\mu$ s’annulent. Il reste

$$\boxed{K_e=N_e N_t\exp\!\left(-\frac{E_G}{k_BT}\right)}$$

À matériau et température fixés, $K_e$ **ne dépend pas du dopage** dans le modèle. Il est homogène au carré d’une concentration. L’augmentation de la concentration d’un type de porteurs s’accompagne donc de la diminution de celle de l’autre à l’équilibre.

### Q10

*Repère du sujet I.C..2.*

> [!INDICATION]
> Former le quotient $(n/N_e)/(p/N_t)$. Prendre son logarithme pour isoler le potentiel chimique.

#### Solution

La division des deux relations de (I.C-2) donne

$$\frac{nN_t}{pN_e}=\exp\!\left(\frac{2\mu-E_C-E_V}{k_BT}\right)$$

On en déduit

$$\boxed{\mu=\frac{E_C+E_V}{2}+\frac{k_BT}{2}\ln\!\left(\frac{nN_t}{pN_e}\right)}$$

### Q11

*Repère du sujet I.C..3.*

> [!INDICATION]
> La neutralité du cristal pur impose une relation entre les deux populations. La combiner avec le résultat de I.C..1, puis avec celui de I.C..2.

> [!INDICATION]
> À $10T_a$, recalculer à la fois les préfacteurs et l’exponentielle. Comparer la concentration obtenue à celle des donneurs de I.B.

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

> [!METHODE]
> Pour comparer plusieurs températures, écrire séparément la dépendance algébrique du préfacteur et la dépendance exponentielle. Le rapport entre deux concentrations intrinsèques comporte les deux facteurs. La valeur calculée à $10T_a$ est une extrapolation du modèle à gap fixé et l’approximation diluée y est moins bonne. Elle sert à comparer les échelles.

### Q12

*Repère du sujet I.C..4.*

> [!INDICATION]
> Écrire la neutralité en incluant la charge fixe des dopants ionisés. Associer cette équation à la loi du produit des concentrations.

> [!INDICATION]
> Une fois la concentration majoritaire trouvée, utiliser dans (I.C-2) uniquement l’expression relative à cette population.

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

> [!PIEGE]
> La charge des impuretés ionisées intervient dans la neutralité même si les ions ne se déplacent pas. Oublier leur contribution conduirait à imposer $n=p$ comme dans le cristal intrinsèque. Les formules majoritaires données par le sujet sont des approximations obtenues après avoir identifié le régime $n_i\ll N_D$ ou $n_i\ll N_A$.

### Q13

*Repère du sujet I.C..5.*

> [!INDICATION]
> Évaluer les distances de $\mu_N$ et de $\mu_P$ au bord de bande utilisé en I.C..4. Les comparer au demi-gap.

#### Solution

À température ambiante avec les dopages de I.B, $E_C-\mu_N$ et $\mu_P-E_V$ valent chacun environ $0{,}18\,\mathrm{eV}$, d’après $k_BT_a\ln(10^{19}/10^{16})$. Ces écarts sont inférieurs au demi-gap $E_G/2=0{,}50\,\mathrm{eV}$. L’ordre est donc le suivant.

```text
Énergie croissante →
E_V     μ_P          μ_i          μ_N     E_C
```

Le potentiel chimique de type P est proche de la bande de valence, celui de type N proche de la bande de conduction. Les trois potentiels chimiques restent dans la bande interdite.

### Q14

*Repère du sujet I.C..6.*

> [!INDICATION]
> À partir des exponentielles (I.C-1), déterminer le sens de variation et les valeurs au bord de chaque bande. Comparer les occupations d’états situés symétriquement de part et d’autre de $\mu_i$.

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

> [!PIEGE]
> $f_t$ décrit une probabilité de vacance. L’occupation électronique dans la bande de valence est $1-f_t$. Pour établir la conservation à partir des courbes, il faut aussi tenir compte du nombre d’états disponibles. Les préfacteurs $N_e$ et $N_t$ jouent ce rôle dans (I.C-2).

### Q15

*Repère du sujet I.C..7.*

> [!INDICATION]
> Refaire mentalement le tracé en parcourant la figure 3 dans le sens des températures croissantes. Quel mécanisme alimente la bande de conduction dans chacun des trois régimes ?

#### Solution

- **De $A$ à $B$**, lorsque la température augmente, une fraction croissante des donneurs s’ionise. Le nombre d’électrons libres croît à partir d’une valeur inférieure à $N_D$. La pente dans le tracé en $1/T$ traduit l’activation liée au niveau donneur.
- **De $B$ à $C$**, la quasi-totalité des donneurs est ionisée et les excitations intrinsèques sont encore peu nombreuses. Ainsi $n\simeq N_D$ et $\ln(n/N_D)\simeq0$.
- **De $C$ à $D$**, les excitations de la bande de valence vers la bande de conduction deviennent prépondérantes et $n$ tend vers le régime intrinsèque $n\simeq n_i(T)$. La pente plus forte traduit la plus grande échelle d’activation, associée au gap. Le sujet indique que cette branche est observable en pratique surtout pour des semiconducteurs à faible gap.

> [!METHODE]
> Une exponentielle d’activation en $1/T$ donne une droite lorsqu’on trace le logarithme. En régime intrinsèque, le facteur $T^{3/2}$ apporte une correction à cette droite. Le tracé de la figure 3 est assez schématique pour identifier les mécanismes et comparer les pentes, sans en déduire des valeurs numériques d’énergies.

## Partie II — Étude de la photorésistance

L'étude commence par un bilan de photons dans une tranche du matériau. Elle se poursuit par un bilan local de paires électron–trou, dans un modèle où leurs concentrations sont uniformes. Le passage de la concentration à la résistance permet enfin de confronter le modèle aux mesures.

## II.A — Phénomène d’absorption

**Rappel de cours.** La fréquence d'une onde est conservée à l'interface entre deux milieux. La longueur d'onde vaut $c/\nu$ dans le vide et se trouve divisée par l'indice dans le matériau. Une puissance surfacique est le produit d'un débit de particules par unité de surface et de l'énergie d'une particule.

### Q16

*Repère du sujet II.A..1.*

> [!INDICATION]
> Comparez l'énergie du photon à l'écart minimal entre un état de valence et un état de conduction. Traduisez ensuite la condition en longueur d'onde dans le vide.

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

> [!INDICATION]
> Comptez les photons qui franchissent une section de surface $S$ pendant une durée $\mathrm dt$, en considérant leur déplacement dans le matériau.

#### Solution

Pendant $\mathrm dt$, les photons qui traversent une section de surface $S$ sont ceux initialement contenus dans un volume $Sv_\nu\,\mathrm dt$, où $v_\nu=c/N_{SC}$ est leur célérité dans le modèle. En multipliant leur nombre par $h\nu$, on obtient

$$\boxed{\Phi_\nu(x)=h\nu\,v_\nu\,\rho_\nu(x)}$$

Si $\rho_\nu$ est exprimée en $\mathrm{cm^{-3}}$, on prend $v_\nu$ en $\mathrm{cm\,s^{-1}}$ pour obtenir $\Phi_\nu$ en $\mathrm{W\,cm^{-2}}$.

### Q18

*Repère du sujet II.A..3.*

> [!INDICATION]
> Isolez la couche comprise entre $x$ et $x+\mathrm dx$. En régime stationnaire, identifiez le débit entrant, le débit sortant et les disparitions dans cette couche.

#### Solution

Par unité de surface, l'écart entre les débits entrant et sortant vaut le nombre de photons absorbés par unité de temps dans la tranche.

$$v_\nu\bigl[\rho_\nu(x)-\rho_\nu(x+\mathrm dx)\bigr]=K_\nu\rho_\nu(x)\,\mathrm dx+o(\mathrm dx)$$

On en déduit

$$\boxed{\frac{\mathrm d\rho_\nu}{\mathrm dx}=-\frac{\rho_\nu}{\ell}}$$

$$\boxed{\ell=\frac{v_\nu}{K_\nu}}$$

Comme $h\nu v_\nu$ est constant dans le matériau,

$$\boxed{\frac{\mathrm d\Phi_\nu}{\mathrm dx}=-\frac{\Phi_\nu}{\ell}}$$

**$\ell$ est la longueur d'atténuation** sur laquelle le flux est divisé par $\exp(1)$. Elle est aussi la distance parcourue pendant le temps caractéristique d'absorption $1/K_\nu$.

> [!METHODE]
> Quel que soit le processus d'absorption, posez le bilan sous la forme « variation du stock = entrées − sorties − pertes ». La stationnarité impose une variation nulle du stock, tandis que débits entrant et sortant peuvent différer.

### Q19

*Repère du sujet II.A..4.*

> [!INDICATION]
> Intégrez l'équation à coefficients constants en conservant le flux à l'entrée comme condition à la limite.

#### Solution

L'intégration de l'équation du premier ordre avec la valeur $\Phi_\nu(0)$ en surface donne

$$\boxed{\Phi_\nu(x)=\Phi_\nu(0)\exp(-x/\ell)}$$

Lorsque $K_\nu=0$, la longueur d'atténuation est infinie et le flux intérieur reste constant dans le modèle.

### Q20

*Repère du sujet II.A..5.*

> [!INDICATION]
> Distinguez la surface de séparation des milieux et l'intérieur du matériau. Quel partage d'énergie se produit à la surface même sous incidence normale ?

#### Solution

**Une partie du flux est réfléchie à l'interface air–semiconducteur.** En l'absence d'autre perte surfacique, pour un facteur de réflexion en puissance $\mathcal R_\nu$,

$$\boxed{\Phi_\nu(0)=(1-\mathcal R_\nu)\Phi_\nu^{ext}}$$

À titre d'estimation, pour un indice optique pris réel et un air d'indice voisin de $1$, les conditions de continuité des champs à incidence normale donnent

$$\mathcal R_\nu\simeq\left(\frac{N_{SC}-1}{N_{SC}+1}\right)^2$$

Pour $N_{SC}\simeq 3$, environ un quart du flux incident est réfléchi à une interface nue.

> [!PIEGE]
> Le coefficient de réflexion en énergie est le carré du module du coefficient de réflexion en amplitude. La longueur $\ell$ décrit ensuite une perte dans le volume à partir du flux transmis.

### Q21

*Repère du sujet II.A..6.*

> [!INDICATION]
> Examinez successivement les photons sous le seuil, ceux juste au seuil et ceux un peu au-dessus. Pensez aux états initiaux occupés et aux états finaux accessibles.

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

> [!INDICATION]
> Considérez le bas de la bande de conduction sur le diagramme à température ambiante. Quel état final peut empêcher une transition autorisée en énergie ?

#### Solution

À température non nulle, le bas de BC est déjà partiellement occupé. **La transition est impossible si le photon conduirait l'électron à un état de BC déjà occupé**, en vertu du principe d'exclusion de Pauli. Il faut également que l'état de départ en BV contienne effectivement un électron.

### Q23

*Repère du sujet II.A..8.*

> [!INDICATION]
> Rapprochez le nombre de photons absorbés du nombre de paires produites. À l'état stationnaire, faites un bilan des paires présentes.

#### Solution

Chaque absorption interbande crée une paire électron–trou. D'où

$$\boxed{\tau_\nu(x)=K_\nu\rho_\nu(x)}$$

$$\tau_\nu(x)=\frac{\Phi_\nu(x)}{h\nu\,\ell}$$

L'établissement d'une concentration stationnaire exige un processus de disparition des paires. **La recombinaison** d'un électron de conduction avec un trou de valence compense, à l'état stationnaire, la production nette.

### Q24

*Repère du sujet II.A..9.*

> [!INDICATION]
> Que deviennent les porteurs si les paires sont produites principalement près de la surface éclairée ?

#### Solution

Il faut tenir compte de la **diffusion des électrons et des trous** sous l'effet de leurs gradients de concentration. Pour une concentration $n(x)$, la loi de Fick donne par exemple le flux de particules selon $x$.

$$j_n^{\mathrm{part}}=-D_e\frac{\partial n}{\partial x}$$

Le bilan local des paires doit alors inclure, pour chaque porteur, le terme de transport correspondant.

### Q25

*Repère du sujet II.A..10.*

> [!INDICATION]
> Comparez l'épaisseur à la longueur d'atténuation. Pour l'ampoule, commencez par répartir la puissance de rayonnement utile sur la surface atteinte à la distance $d$.

> [!INDICATION]
> Gardez un paramètre pour la part de la puissance électrique qui donne des photons absorbables, puis choisissez une énergie représentative.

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

> [!METHODE]
> Effectuez d'abord le calcul en SI. Une densité donnée par mètre cube est divisée par $10^6$ pour l'exprimer par centimètre cube. On peut aussi calculer directement le taux de création comme le flux de photons surfacique divisé par $\ell$.

## II.B — Réponse temporelle de la photorésistance

**Rappel de cours.** Une réaction qui crée ou détruit une paire donne le même terme dans les bilans des deux espèces. Pour une équation autonome $\dot n=f(n)$, un état stationnaire $n_*$ satisfait $f(n_*)=0$. Au voisinage d'un état stable, l'écart obéit au premier ordre à $\dot{\delta n}=f'(n_*)\delta n$. Cela permet de lire le temps de relaxation sans résoudre l'équation non linéaire sur tout le transitoire.

### Q26

*Repère du sujet II.B..1.*

> [!INDICATION]
> Quelle dépendance en $n$ et $p$ suggère le caractère bimoléculaire de la recombinaison ? Identifiez le taux de génération thermique en utilisant l'équilibre dans l'obscurité.

#### Solution

La recombinaison exige la rencontre d'un électron et d'un trou. À concentrations uniformes, une loi de taux proportionnelle à $np$ traduit cette rencontre. À température fixée, on modélise la génération thermique par un taux constant. À l'équilibre dans l'obscurité, $np=n_i^2$ et les deux taux se compensent. Le taux algébrique résultant vaut donc

$$\boxed{\tau_{CR}=a(n_i^2-np)}$$

### Q27

*Repère du sujet II.B..2.*

> [!INDICATION]
> Dans une bande spectrale étroite, reliez l'irradiance au débit de photons. Supposez le coefficient d'absorption indépendant de l'éclairement.

#### Solution

À fréquence fixée, le débit incident de photons est proportionnel à $\Phi/(h\nu)$. À fraction absorbée et rendement de création constants, le nombre de paires créées par unité de volume et de temps est donc proportionnel à l'irradiance.

$$\boxed{\tau_\Phi=b\Phi}$$

Le coefficient $b$ tient notamment compte de la transmission à l'interface, de l'énergie des photons et de l'absorption dans la couche.

### Q28

*Repère du sujet II.B..3.*

> [!INDICATION]
> Pour une paire créée, écrivez séparément la variation du nombre d'électrons et celle du nombre de trous. Faites de même pour une recombinaison.

#### Solution

Chaque création augmente simultanément $n$ et $p$ d'une même quantité. Chaque recombinaison les diminue de la même façon. Dans le modèle uniforme,

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=a(n_i^2-np)+b\Phi(t)}$$

$$\boxed{\frac{\mathrm dp}{\mathrm dt}=a(n_i^2-np)+b\Phi(t)}$$

La différence $n-p$ garde donc sa valeur initiale $n_0-p_0$.

### Q29

*Repère du sujet II.B..4.*

> [!INDICATION]
> Utilisez l'égalité des concentrations à l'équilibre intrinsèque et l'invariant issu des deux équations de bilan.

#### Solution

Dans le semiconducteur intrinsèque, $n_0=p_0=n_i$ dans l'obscurité. Comme $n-p$ est conservé, $p(t)=n(t)$ et l'équation (EDn) devient

$$\boxed{\frac{\mathrm dn}{\mathrm dt}=a(n_i^2-n^2)+b\Phi(t)}$$

### Q30

*Repère du sujet II.B..5.*

> [!INDICATION]
> Après l'échelon, prenez $\Phi$ constant et cherchez l'état stationnaire physique. Pour intégrer la dynamique, changez de variable avec la concentration de cet état.

> [!INDICATION]
> Décomposez l'inverse de $1-x^2$ en éléments simples. En faible irradiation, linéarisez aussi l'équation au voisinage de l'état obscur.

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

> [!PIEGE]
> Le rapport $F$ croît ici exponentiellement, tandis que $n$ converge vers une valeur finie. On peut attribuer une constante de temps à la relaxation de l'écart près de l'équilibre, car $1-x$ y est proportionnel à $1/F(x)$.

### Q31

*Repère du sujet II.B..6.*

> [!INDICATION]
> Reprenez le calcul précédent avec la concentration stationnaire dans l'obscurité et la concentration initiale sous éclairage. Dans la primitive, surveillez le signe du dénominateur de $F$.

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

> [!INDICATION]
> Interprétez la croissance de $y_0$ en termes d'éclairement. Comparez les deux délais et leurs limites quand $y_0$ tend vers $1$.

#### Solution

Le rapport $y_0=n_1/n_i$ croît avec $\Phi_1$. **Les deux délais de réponse en concentration diminuent lorsque le flux de l'état éclairé augmente.** L'allumage est plus rapide que l'extinction pour le même échelon, puisque $\tau^\uparrow<\tau^\downarrow$ si $y_0>1$. Cette dissymétrie et la dépendance en amplitude caractérisent la dynamique non linéaire. Lorsque $y_0\to1^+$, les deux expressions tendent vers $\tau_i$. La dynamique des petits écarts devient alors linéaire et les deux sens de basculement ont le même temps caractéristique.

> [!METHODE]
> Le délai à $1-\exp(-1)$ se définit sur l'écart entre deux états stationnaires d'une grandeur précisée. Pour une réponse non linéaire, ce délai peut différer de celui lu sur une fonction de cette grandeur, par exemple la résistance qui est inversement proportionnelle à la concentration ici.

On peut comparer les délais sans manipuler de logarithmes. Posons $\Delta n=n_1-n_i$ et désignons par $u_\uparrow$ et $u_\downarrow$ les fractions de l'évolution totale accomplies, chacune croissant de $0$ à $1$. La factorisation du second membre de l'équation de bilan donne

$$\dot u_\uparrow=a(1-u_\uparrow)\bigl[2n_i+(1+u_\uparrow)\Delta n\bigr]$$

$$\dot u_\downarrow=a(1-u_\downarrow)\bigl[2n_i+(1-u_\downarrow)\Delta n\bigr]$$

À fraction accomplie identique dans l'intervalle ouvert, la première vitesse est plus grande. Les deux vitesses augmentent avec $\Delta n$. Intégrer leur inverse entre $0$ et la fraction demandée donne donc les deux tendances observées sur les délais.

## II.C — Comparaison du modèle aux résultats expérimentaux

**Rappel de cours.** Les courants électriques des trous et des électrons sont de même sens pour un même champ, leurs vitesses de dérive étant opposées. Leurs contributions s'ajoutent dans la conductivité. Pour un échantillon de géométrie fixe, la conductance est proportionnelle à cette conductivité.

### Q33

*Repère du sujet II.C..1.*

> [!INDICATION]
> Combinez l'équilibre création–recombinaison avec la loi d'Ohm pour l'échantillon intrinsèque. Cherchez la grandeur qui doit être affine en $\Phi$ pour la comparer à la figure 4.

> [!INDICATION]
> Pour le dopage N, introduisez le même excès de concentration pour les deux porteurs et comparez les conductivités dans l'obscurité.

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

> [!PIEGE]
> $R_0$ est une résistance de référence mesurée à un flux faible $\Phi_0$. La conductivité $\sigma_0$ intervient dans la définition de la sensibilité et correspond à l'obscurité, avec $\Phi=0$. Garder ces deux références distinctes évite de modifier l'ordonnée à l'origine théorique de la figure 4.

### Q34

*Repère du sujet II.C..2.*

> [!INDICATION]
> Repérez les instants d'allumage et d'extinction à l'aide des créneaux. Pour comparer avec la dynamique de $n$, quelle grandeur construire à partir des résistances mesurées ?

> [!INDICATION]
> Près de l'équilibre obscur, linéarisez le bilan autour de $n_i$. Pour le montage, cherchez comment rendre la tension mesurée proportionnelle à $R$.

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

> [!METHODE]
> Pour estimer une constante de temps par une queue de relaxation, déterminez d'abord le palier sur une acquisition assez longue. Tracez ensuite le logarithme de l'écart à ce palier. Sur les derniers points, l'incertitude relative sur un petit écart peut devenir grande, même si la tension est bien mesurée.

On peut vérifier le sens de variation du délai lu sur $R$ après l'extinction en posant $r=R/R_{\mathrm{obsc}}$. Comme $r=n_i/n$, la dérivation donne

$$\frac{\mathrm dr}{\mathrm dt}=\frac{1-r^2}{2\tau_i}$$

En appliquant la fraction $1-\exp(-1)$ à l'écart entre $r(0)=1/y_0$ et le plateau $1$, l'intégration donne le délai sur la résistance

$$T_{R,\mathrm{off}}=\tau_i\ln\!\left(\frac{(2\exp(1)-1)y_0+1}{y_0+1}\right)$$

Il croît avec $y_0$. La transformation de $n$ en $R$ suffit donc à changer le sens de la variation, sans modifier le bilan des porteurs.

## Partie III — Étude de la jonction PN

Cette partie part des charges fixes de la zone de charge d’espace (ZCE), puis utilise les concentrations de part et d’autre de cette zone pour calculer le courant. Le repère global $X$ va de P vers N. Les deux repères locaux ont leur origine au bord de la ZCE et pointent vers l’extérieur. En zone N, $x=X-X_D$. En zone P, $y=X_A-X$.

## III.A — Jonction PN à l’équilibre

## III.A.a — Propriétés électrostatiques de la ZCE

**Rappel de cours.** Dans un milieu de permittivité uniforme, l’équation de Maxwell-Gauss relie la dérivée du champ à la densité de charge en géométrie plane. Deux intégrations successives donnent le champ puis le potentiel. Les conditions aux limites fixent les constantes d’intégration. Une courbe affine par morceaux pour le champ conduit à un potentiel parabolique par morceaux.

### Q35

*Repère du sujet III.A.a.1.*

> [!INDICATION]
> Écrire l’équation locale de Maxwell-Gauss et intégrer à partir de la frontière où le champ est donné, séparément de chaque côté.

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

> [!INDICATION]
> Calculer les deux limites du champ à l’interface. Interpréter aussi leur écart au moyen d’une boîte de Gauss aplatie.

#### Solution

L’interface ne porte aucune charge surfacique dans le modèle. Une boîte de Gauss aplatie donne donc $\mathcal E(0^+)=\mathcal E(0^-)$, malgré le saut de la densité volumique. Les deux expressions de la question précédente conduisent à

$$\boxed{N_D X_D=-N_A X_A}$$

**Les charges fixes des deux côtés se compensent exactement.** Leurs valeurs absolues ramenées à l’unité de surface sont respectivement $eN_DX_D$ et $eN_A(-X_A)$.

> [!PIEGE]
> Un saut de densité volumique change la pente du champ. Un saut du champ normal demanderait une charge concentrée sur une surface. Ici, le champ extérieur nul impose aussi une charge totale nulle par unité de section.

### Q37

*Repère du sujet III.A.a.3.*

> [!INDICATION]
> Intégrer l’opposé du champ à partir de chaque bord. Utiliser ensuite le raccordement du potentiel à l’interface.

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

> [!INDICATION]
> Rappeler la relation entre potentiel et énergie potentielle d’une charge quelconque.

#### Solution

Avec la même origine des énergies qu’en $X_A$, la charge $-e$ de l’électron donne

$$\boxed{E_p(X)=-e\psi(X)}$$

### Q39

*Repère du sujet III.A.a.5.*

> [!INDICATION]
> Sur trois axes superposés, placer les mêmes abscisses repères que sur la figure 6. Pour chaque courbe, déterminer les valeurs et les pentes aux raccordements.

#### Solution

Sur les trois graphes, on place $X_A$, $0$ et $X_D$ aux mêmes abscisses que sur la figure 6.

- **a) Champ.** Nul jusqu’à $X_A$, il décroît suivant une droite jusqu’à son minimum en $0$, puis remonte linéairement jusqu’à zéro en $X_D$. Il reste ensuite nul. La pente positive du côté N est plus raide en valeur absolue que la pente négative du côté P, puisque $N_D>N_A$.
- **b) Potentiel.** Le plateau nul de gauche se prolonge en une parabole croissante convexe jusqu’à $0$. La pente y est maximale. La branche est ensuite croissante concave jusqu’au plateau $\psi(X_D)$. Les deux branches ont une tangente commune en $0$ et une tangente horizontale à chaque bord.
- **c) Énergie potentielle.** Le profil s’obtient en multipliant les ordonnées du graphe précédent par $-e$. Il décroît de zéro à $-e\psi(X_D)$, avec une branche concave dans P puis convexe dans N. Les deux plateaux sont horizontaux.

> [!METHODE]
> Pour contrôler un graphique issu d’intégrations, lire successivement la pente de $\mathcal E$ sur le graphe de $\rho$, la pente de $\psi$ sur celui de $\mathcal E$, puis le sens de variation de $E_p$ à partir du signe de la charge.

### Q40

*Repère du sujet III.A.a.6.*

> [!INDICATION]
> Appliquer localement le même décalage énergétique aux deux bords de bande. Suivre ensuite un électron qui tente de passer du côté N au côté P.

#### Solution

Les bords de bande $E_V$ et $E_C$ et les niveaux donneurs ou accepteurs présents localement se décalent de $E_p(X)$. **Les bandes sont plates hors ZCE et s’incurvent vers les énergies plus basses de P vers N**. Les deux bords se décalent ensemble et le gap reste constant dans ce monocristal. Un électron allant de N vers P doit franchir une **barrière d’énergie de hauteur $eV_D$**, où $V_D$ désigne $\psi(X_D)-\psi(X_A)$. La force électrique sur l’électron pointe vers N.

### Q41

*Repère du sujet III.A.a.7.*

> [!INDICATION]
> Comparer le sens de la diffusion initiale et celui de la force électrique créée par les ions dénudés, pour chaque espèce.

#### Solution

Les électrons diffusent de N vers P et les trous de P vers N. Cette diffusion découvre les donneurs ionisés positifs et les accepteurs ionisés négatifs, ce qui crée un champ de N vers P. La dérive repousse les électrons vers N et les trous vers P. **L’extension d’équilibre est fixée par la compensation entre le courant de diffusion et le courant de dérive, pour chaque espèce.**

### Q42

*Repère du sujet III.A.a.8.*

> [!INDICATION]
> Exprimer la différence de potentiel par une intégrale du champ. Utiliser les deux branches rectilignes du champ.

#### Solution

$$V_D=-\int_{X_A}^{X_D}\mathcal E(X)\,\mathrm dX$$

L’intégration de chaque branche donne

$$\boxed{V_D=\frac{e}{2\varepsilon}\left(N_A X_A^2+N_D X_D^2\right)}$$

Comme la courbe du champ sous l’axe forme deux triangles de même hauteur absolue, leur aire totale fournit aussi $V_D=|\mathcal E(0)|W/2$. Cette expression permet de retrouver l’ordre de grandeur du champ dès que la largeur est connue.

### Q43

*Repère du sujet III.A.a.9.*

> [!INDICATION]
> Inventorier les grandeurs géométriques et le potentiel de diffusion. Compter séparément les définitions et les relations physiques obtenues.

#### Solution

Les quatre inconnues scalaires $X_A$, $X_D$, $W$ et $V_D$ sont reliées par trois équations à ce stade. Ce sont la définition de $W$, le raccordement du champ et l’expression électrostatique de $V_D$. Les profils du champ et du potentiel sont déjà déterminés en fonction de ces grandeurs et du choix de référence. **Il manque une équation**, apportée par l’équilibre entre diffusion et dérive.

### Q44

*Repère du sujet III.A.a.10.*

> [!INDICATION]
> Combiner le rapport des largeurs imposé par la neutralité et leur somme. Reporter le résultat dans l’intégrale du champ.

#### Solution

En combinant la neutralité de la ZCE avec $W=X_D-X_A$, on obtient

$$\boxed{X_A=-\frac{N_D}{N_A+N_D}W}$$

$$\boxed{X_D=\frac{N_A}{N_A+N_D}W}$$

On introduit la concentration $N_{\mathrm{eff}}=N_A N_D/(N_A+N_D)$. L’expression de $V_D$ devient

$$V_D=\frac{eN_{\mathrm{eff}}W^2}{2\varepsilon}$$

La largeur est positive.

$$\boxed{W=\sqrt{\frac{2\varepsilon V_D}{e}\left(\frac{1}{N_A}+\frac{1}{N_D}\right)}}$$

> [!METHODE]
> La neutralité impose une égalité des nombres d’ions par unité de section. La zone la moins dopée doit donc s’étendre davantage. Si l’un des dopages est très grand devant l’autre, le dopage le plus faible fixe essentiellement la largeur totale.

## III.A.b — Potentiel de diffusion $V_D$

**Rappel de cours.** La loi de Fick donne un flux de particules opposé au gradient de concentration. Le flux de charge se déduit en multipliant par la charge algébrique de chaque particule. La vitesse de dérive, elle, change déjà de signe lorsqu’on change de porteur. Pour fixer les signes, distinguer la vitesse, le flux de particules et la densité de courant à chaque étape.

### Q45

*Repère du sujet III.A.b.1.*

> [!INDICATION]
> Calculer d’abord un flux de particules pour chacun des deux mécanismes, puis convertir chacun en flux de charge.

#### Solution

La loi de Fick donne le flux de particules $-D\,\mathrm dc/\mathrm dX$. Multiplié par la charge $q=se$, il fournit

$$\boxed{J_D=-seD\frac{\mathrm dc}{\mathrm dX}}$$

La vitesse de dérive vaut $s\mu_{\mathrm{el}}\mathcal E$. Le courant de conduction est donc

$$\boxed{J_C=e\mu_{\mathrm{el}}c\mathcal E}$$

### Q46

*Repère du sujet III.A.b.2.*

> [!INDICATION]
> Introduire le potentiel dans le courant de dérive et utiliser la relation d’Einstein donnée.

#### Solution

La relation d’Einstein s’écrit $\mu_{\mathrm{el}}=DK$. Ainsi, en ajoutant les deux contributions et en remplaçant le champ par $-\mathrm d\psi/\mathrm dX$,

$$\boxed{J=-De\left(s\frac{\mathrm dc}{\mathrm dX}+cK\frac{\mathrm d\psi}{\mathrm dX}\right)}$$

### Q47

*Repère du sujet III.A.b.3.*

> [!INDICATION]
> Pour séparer les variables, diviser la relation d’équilibre par la concentration. Choisir une espèce puis relever ses concentrations aux deux bords dans le tableau 1.

#### Solution

En l’absence de courant, on divise par la concentration $c>0$ et on choisit la forme

$$\boxed{\mathrm d\Omega=\frac{\mathrm dc}{c}+sK\,\mathrm d\psi}$$

Son intégrale de A à D donne

$$\ln\!\left(\frac{c_D}{c_A}\right)=-sKV_D$$

Pour les électrons, $s=-1$, $c_A=n_i^2/N_A$ et $c_D=N_D$ dans l’approximation de fort dopage devant $n_i$. On obtient

$$\boxed{KV_D=\ln\!\left(\frac{N_A N_D}{n_i^2}\right)}$$

Les trous donnent le même résultat, car leur rapport $c_D/c_A$ est l’inverse de celui des électrons.

> [!METHODE]
> Le logarithme mesure ici un rapport de concentrations et son signe dépend du sens de parcours choisi. En inversant les bords, on inverse à la fois le rapport et la différence de potentiel. Dans la jonction du sujet, la concentration électronique croît vers N et le potentiel électrostatique aussi.

### Q48

*Repère du sujet III.A.b.4.*

> [!INDICATION]
> Évaluer le rapport de concentrations dans une même unité, puis multiplier son logarithme par la tension thermique à $300\,\mathrm K$.

#### Solution

$$V_D=\frac{k_BT_a}{e}\ln\!\left(\frac{N_A N_D}{n_i(T_a)^2}\right)$$

Le rapport sous le logarithme vaut $10^{13}$ et la tension thermique vaut $25{,}85\,\mathrm{mV}$.

$$\boxed{V_D\simeq 0{,}774\,\mathrm V}$$

### Q49

*Repère du sujet III.A.b.5.*

> [!INDICATION]
> Reprendre l’expression électrostatique de $W$ avec les dopages convertis en SI. Pour discuter le modèle continu, comparer la largeur calculée à une longueur microscopique du cristal.

#### Solution

Avec $\varepsilon\simeq 8{,}8\times 10^{-11}\,\mathrm{F\,m^{-1}}$ et $N_{\mathrm{eff}}\simeq 10^{21}\,\mathrm{m^{-3}}$,

$$W=\sqrt{\frac{2\varepsilon V_D}{eN_{\mathrm{eff}}}}$$

$$\boxed{W\simeq 0{,}92\,\mathrm{\mu m}}$$

**Cette largeur est grande devant la distance interatomique**, de l’ordre de quelques dixièmes de nanomètre, ce qui justifie de décrire la ZCE globalement par des champs continus. Une comparaison avec l’épaisseur de chaque région dopée fixe la pertinence de l’approximation de régions extérieures étendues.

Le rapport des dopages vaut $N_D/N_A=10^3$. La largeur côté P est donc pratiquement $W$, tandis que $X_D$ est de l’ordre du nanomètre. Le profil abrupt continu donne surtout une estimation de la largeur totale. Sa résolution spatiale près de l’interface côté N atteint l’échelle de quelques mailles.

### Q50

*Repère du sujet III.A.b.6.*

> [!INDICATION]
> Utiliser la hauteur ou l’aire du triangle représentant le champ. Identifier ensuite un champ de référence pertinent pour la tenue du matériau.

#### Solution

Le champ moyen en norme vaut $V_D/W$ et le maximum en norme $\mathcal E^*=\lvert\mathcal E(0)\rvert$ est réalisé en $X=0$.

$$\mathcal E^*=\frac{2V_D}{W}$$

$$\boxed{\mathcal E^*\simeq 1{,}7\times10^6\,\mathrm{V\,m^{-1}}}$$

Pour examiner un risque de claquage, **on compare le maximum au champ critique de claquage du semi-conducteur considéré**. À titre d’échelle pour l’agitation thermique sur la traversée de la ZCE, $k_BT/(eW)$ est de l’ordre de $3\times10^4\,\mathrm{V\,m^{-1}}$.

## III.B — Jonction PN hors équilibre, en régime stationnaire

La tension imposée $V=V_P-V_N$ change la hauteur de barrière et déplace les limites de la ZCE. Pour obtenir le courant, on détermine l’injection des minoritaires en bord de ZCE, puis leur retour à l’équilibre dans les zones neutres.

## III.B.a — Capacité de transition

**Rappel de cours.** La capacité différentielle mesure la pente de la charge d’une borne par rapport à sa tension. Elle s’évalue au point de polarisation. Pour un petit signal autour de ce point, elle joue le rôle d’une capacité constante.

### Q51

*Repère du sujet III.B.a.1.*

> [!INDICATION]
> Identifier la différence de potentiel qui remplace $V_D$ dans le calcul du champ et de la largeur.

#### Solution

En conservant le profil de charges abrupt, on remplace $V_D$ par $V_D-V$ dans la relation électrostatique.

$$\boxed{W(V)=\sqrt{\frac{2\varepsilon(V_D-V)}{eN_{\mathrm{eff}}}}}$$

Cette relation vaut pour $V<V_D$ dans le domaine de l’approximation. **Une polarisation inverse élargit la ZCE et une polarisation directe la rétrécit.**

### Q52

*Repère du sujet III.B.a.2.*

> [!INDICATION]
> Identifier le volume déplété en zone N et exprimer son épaisseur en fonction de la largeur totale.

#### Solution

La zone chargée de N a pour volume $SX_D(V)$ et pour densité de charge fixe $eN_D$. Comme $N_DX_D(V)=N_{\mathrm{eff}}W(V)$,

$$\boxed{Q^+(V)=eS N_{\mathrm{eff}}W(V)}$$

### Q53

*Repère du sujet III.B.a.3.*

> [!INDICATION]
> Dériver l’expression qui relie $W^2$ à la tension. Rapprocher ensuite le résultat de la capacité d’un condensateur plan.

#### Solution

La dérivée de la relation pour $W^2$ donne

$$\frac{\mathrm dW}{\mathrm dV}=-\frac{\varepsilon}{eN_{\mathrm{eff}}W(V)}$$

En utilisant la définition $C_T=-\mathrm dQ^+/\mathrm dV$ du sujet,

$$\boxed{C_T(V)=\frac{\varepsilon S}{W(V)}}$$

La capacité est positive et a la forme de celle d’un condensateur plan de surface $S$ et d’épaisseur $W(V)$. Ici, la variation de charge provient du **déplacement des bords de la zone déplétée**.

> [!PIEGE]
> La charge $Q^+$ se trouve du côté N, tandis que $V$ est la tension de P par rapport à N. Le signe de la dérivée est donc inversé dans la définition de $C_T$. Pour l’orientation de P vers N, la charge stockée de référence est $Q_P=-Q^+$.

### Q54

*Repère du sujet III.B.a.4.*

> [!INDICATION]
> Normaliser à la tension nulle, puis étudier le sens de variation et les limites de la fonction.

#### Solution

$$\boxed{\frac{C_T(V)}{C_T^0}=\left(1-\frac{V}{V_D}\right)^{-1/2}}$$

Le tracé en fonction de $u=V/V_D$ est **croissant et convexe**, passe par $(0,1)$ et se situe sous 1 en polarisation inverse. La prolongation mathématique tend vers zéro lorsque $u$ tend vers $-\infty$ et présente une asymptote verticale en $u=1$. Ces limites sont celles du modèle abrupt. Le claquage en inverse et la perte du régime de faible déséquilibre en direct restreignent le domaine physique du tracé.

### Q55

*Repère du sujet III.B.a.5.*

> [!INDICATION]
> Utiliser la largeur calculée à l’équilibre. Convertir la surface en mètres carrés avant le calcul.

#### Solution

$$C_T^0=\frac{\varepsilon S}{W(0)}$$

Avec $S=10^{-6}\,\mathrm{m^2}$ et $W(0)\simeq0{,}92\,\mathrm{\mu m}$,

$$\boxed{C_T^0\simeq 9{,}6\times 10^{-11}\,\mathrm F}$$

### Q56

*Repère du sujet III.B.a.6.*

> [!INDICATION]
> Chercher un circuit dont la fréquence caractéristique dépend d’une capacité et dans lequel on peut régler cette capacité par une tension.

#### Solution

Une **diode varicap** exploite cette dépendance en polarisation inverse. La tension continue de commande change la fréquence d’accord d’un circuit résonant dans lequel la diode sert de condensateur variable.

### Q57

*Repère du sujet III.B.a.7.*

> [!INDICATION]
> Écrire le courant requis pour modifier la charge de la borne P quand la tension dépend du temps.

#### Solution

La variation de la tension entraîne une variation de la charge $-Q^+$ du côté P. Pour un courant orienté de P vers N,

$$\boxed{i_T(t)=C_T(V(t))\frac{\mathrm dV}{\mathrm dt}}$$

**Ce courant capacitif s’ajoute au courant de conduction.** Il existe aussi en polarisation inverse et son amplitude augmente avec la fréquence à excursion de tension fixée dans l’approximation de petit signal.

## III.B.b — Comparaison des variations relatives de concentration des majoritaires et minoritaires

### Q58

*Repère du sujet III.B.b.1.*

> [!INDICATION]
> Additionner les charges volumiques des électrons, des trous et des dopants ionisés. Identifier le dopant présent dans chaque région.

#### Solution

En zone P, les accepteurs ionisés sont négatifs. En zone N, les donneurs ionisés sont positifs. La neutralité locale donne respectivement

$$\boxed{p_P-n_P=N_A}$$

$$\boxed{n_N-p_N=N_D}$$

### Q59

*Repère du sujet III.B.b.2.*

> [!INDICATION]
> Soustraire l’équation de neutralité écrite à l’équilibre de celle valable sous polarisation.

#### Solution

Dans chaque région, la concentration des dopants ionisés est inchangée. La soustraction des équations de neutralité donne, en zone P,

$$\boxed{\Delta p_P(y)=\Delta n_P(y)}$$

En zone N, elle donne

$$\boxed{\Delta p_N(x)=\Delta n_N(x)}$$

### Q60

*Repère du sujet III.B.b.3.*

> [!INDICATION]
> Les variations absolues viennent d’être comparées. Examiner ce que change leur division par les concentrations d’équilibre de chaque espèce.

#### Solution

À variation absolue commune, le rapport entre la variation relative du majoritaire et celle du minoritaire est le rapport entre leurs concentrations d’équilibre prises dans l’ordre inverse. En P, le facteur $n_P^0/p_P^0$ est estimé par

$$\frac{n_i^2}{N_A^2}=10^{-10}$$

En N, le facteur $p_N^0/n_N^0$ est estimé par

$$\frac{n_i^2}{N_D^2}=10^{-16}$$

Les **variations relatives des majoritaires sont négligeables** devant celles des minoritaires. En faible injection, les majoritaires restent pratiquement à leurs valeurs d’équilibre.

> [!PIEGE]
> Une petite variation relative du majoritaire peut correspondre à une variation de plusieurs fois la concentration d’équilibre du minoritaire. Pour les conditions aux bords, on approxime la valeur totale des majoritaires par leur valeur d’équilibre. On garde leur petite variation absolue lorsqu’on vérifie la neutralité.

## III.B.c — Traversée de la zone de charge d’espace

### Q61

*Repère du sujet III.B.c.1.*

> [!INDICATION]
> Appliquer la relation quasi équilibrée à chaque signe de porteur. Pour les électrons, faire attention à l’ordre des concentrations dans le rapport demandé.

#### Solution

Sous faible déséquilibre, le potentiel entre D et A est $V_D-V$. Le rapport des concentrations de trous de D à A est donc $\exp[-K(V_D-V)]$. Pour les électrons, le signe de la charge est opposé et le rapport demandé suit l’ordre inverse. Les deux rapports ont finalement le même facteur.

$$\boxed{\frac{p_N(X_D)}{p_P(X_A)}=\frac{n_i^2}{N_A N_D}\exp(KV)}$$

$$\boxed{\frac{n_P(X_A)}{n_N(X_D)}=\frac{n_i^2}{N_A N_D}\exp(KV)}$$

### Q62

*Repère du sujet III.B.c.2.*

> [!INDICATION]
> Dans chaque rapport, utiliser la valeur d’équilibre de la concentration majoritaire. Retrancher ensuite la concentration minoritaire à tension nulle.

#### Solution

On prend $p_P(X_A)\simeq N_A$ et $n_N(X_D)\simeq N_D$, puis on soustrait les concentrations minoritaires d’équilibre. Au bord D,

$$\boxed{\Delta p_N(X_D)=\frac{n_i^2}{N_D}\bigl[\exp(KV)-1\bigr]}$$

Au bord A,

$$\boxed{\Delta n_P(X_A)=\frac{n_i^2}{N_A}\bigl[\exp(KV)-1\bigr]}$$

La neutralité donne $\Delta n_N(X_D)=\Delta p_N(X_D)$ et $\Delta p_P(X_A)=\Delta n_P(X_A)$.

Ces conditions fournissent les amplitudes des profils de diffusion dans les zones neutres. Pour $V>0$, les minoritaires sont injectés au-dessus de leur niveau d’équilibre. Pour $V<0$, leur concentration au bord diminue et reste positive.

## III.B.d — Diffusion–recombinaison en zones neutres

**Rappel de cours.** L’accumulation locale de particules résulte de la différence des flux entrant et sortant et des sources volumiques. En régime stationnaire, la courbure du profil de concentration compense la recombinaison. La distance parcourue pendant une durée de vie a pour ordre de grandeur $\sqrt{D\tau}$.

### Q63

*Repère du sujet III.B.d.1.*

> [!INDICATION]
> Développer le produit $np$ autour de l’équilibre local. Utiliser la neutralité et comparer les coefficients des termes du premier ordre.

#### Solution

Dans la zone considérée, on note $\Delta$ l’écart commun à $n$ et $p$. Comme $n^0p^0=n_i^2$, le taux net de recombinaison de II.B-7 vaut

$$-\tau_{CR}=a(n^0+p^0)\Delta+a\Delta^2$$

Si $|\Delta|\ll n^0+p^0$, ce taux est linéaire en $\Delta$. On retrouve la forme de III.B-15 avec une durée de vie inversement proportionnelle à la somme des concentrations d’équilibre. Ainsi, si le même coefficient $a$ est retenu,

$$\boxed{\tau_e\simeq\frac{1}{aN_A}}$$

$$\boxed{\tau_t\simeq\frac{1}{aN_D}}$$

**Les formes des deux modèles sont compatibles à l’ordre linéaire en faible injection.** En cas de déficit de porteurs, le taux algébrique de recombinaison est négatif, ce qui correspond à une création nette. Un coefficient $a$ commun aux deux zones conduirait à un rapport $\tau_e/\tau_t\simeq N_D/N_A=10^3$. Les durées de vie de l’ordre de la microseconde données pour les deux zones sont des paramètres effectifs du modèle III.B, ce qui revient à permettre des coefficients de recombinaison différents dans les deux zones.

### Q64

*Repère du sujet III.B.d.2.*

> [!INDICATION]
> Faire un bilan stationnaire sur une tranche comprise entre deux abscisses voisines. Écrire le flux de particules grâce à la loi de Fick.

#### Solution

Pour une concentration $c$ et une abscisse locale $\xi$ mesurée vers l’extérieur, le flux de particules vaut $F=-D\,\mathrm dc/\mathrm d\xi$. Le bilan stationnaire d’une tranche donne

$$0=-\frac{\mathrm dF}{\mathrm d\xi}-\frac{c-c^0}{\tau}$$

Les concentrations d’équilibre sont uniformes. En zone N et en zone P, on obtient respectivement

$$\boxed{L_t^2\frac{\mathrm d^2\Delta p_N}{\mathrm dx^2}=\Delta p_N}$$

$$\boxed{L_e^2\frac{\mathrm d^2\Delta n_P}{\mathrm dy^2}=\Delta n_P}$$

> [!METHODE]
> Une équation de bilan de concentration se rédige d’abord avec des flux de particules, indépendamment du signe de la charge. Le signe de l’électron intervient ensuite pour calculer le courant à partir de son flux.

### Q65

*Repère du sujet III.B.d.3.*

> [!INDICATION]
> Résoudre chaque équation du second ordre puis imposer le retour à l’équilibre loin de la ZCE et la valeur d’injection au bord.

#### Solution

Dans chaque zone, les deux solutions élémentaires sont les exponentielles croissante et décroissante. Les régions neutres sont longues devant $L_e$ ou $L_t$, donc l’écart s’annule au loin et seule l’exponentielle décroissante subsiste. Avec les conditions aux limites de III.B.c.2,

$$\boxed{\Delta p_N(x)=\frac{n_i^2}{N_D}\bigl[\exp(KV)-1\bigr]\exp(-x/L_t)}$$

$$\boxed{\Delta n_P(y)=\frac{n_i^2}{N_A}\bigl[\exp(KV)-1\bigr]\exp(-y/L_e)}$$

### Q66

*Repère du sujet III.B.d.4.*

> [!INDICATION]
> Partir des quatre plateaux de la figure 7. Ajouter à chaque courbe la correction de la zone considérée, en tenant compte du sens de son axe local.

#### Solution

Tracer les quatre plateaux d’équilibre de la figure 7 en pointillé, avec A et D aux limites de la ZCE. Comme $\exp(KV)-1>0$, les quatre profils hors ZCE sont **au-dessus de leur plateau**, avec une surconcentration maximale aux bords.

| Zone | Minoritaire | Majoritaire |
|---|---|---|
| P, à gauche de A | $n_P^0+\Delta n_P(y)$ croît vers A, avec une longueur de diffusion $L_e$. | $p_P^0$ reçoit la même surconcentration absolue. Le profil est presque plat à l’échelle de $p_P^0$. |
| N, à droite de D | $p_N^0+\Delta p_N(x)$ décroît en s’éloignant de D, avec une longueur de diffusion $L_t$. | $n_N^0$ reçoit la même surconcentration absolue. Le profil est presque plat à l’échelle de $n_N^0$. |

Les quatre branches rejoignent leurs plateaux loin des bords. La figure 7 sert de repère pour les branches extérieures à la ZCE.

Sur un même axe vertical linéaire, les écarts des profils majoritaires sont difficiles à distinguer de leur plateau, et les valeurs minoritaires peuvent sembler plaquées contre l’axe horizontal. Annoter les niveaux et les longueurs de décroissance suffit à transmettre l’information qualitative.

## III.B.e — Accès à la caractéristique courant–tension

### Q67

*Repère du sujet III.B.e.1.*

> [!INDICATION]
> Appliquer la loi de Fick aux profils décroissants et multiplier par la charge algébrique. Les composantes demandées ici sont celles des repères locaux.

#### Solution

Les composantes locales de diffusion sont $J_N^t=-eD_t\,\mathrm dp_N/\mathrm dx$ et $J_P^e=+eD_e\,\mathrm dn_P/\mathrm dy$. Les dérivées des profils donnent

$$\boxed{J_N^t(x)=e\frac{D_t}{L_t}\frac{n_i^2}{N_D}\bigl[\exp(KV)-1\bigr]\exp(-x/L_t)}$$

$$\boxed{J_P^e(y)=-e\frac{D_e}{L_e}\frac{n_i^2}{N_A}\bigl[\exp(KV)-1\bigr]\exp(-y/L_e)}$$

> [!PIEGE]
> Pour $V>0$, les particules minoritaires diffusent depuis chaque bord vers l’extérieur de la ZCE. En zone P, le mouvement des électrons est donc orienté vers la gauche, ce qui produit un courant électrique vers la droite. Le signe négatif de $J_P^e$ est celui de la composante sur l’axe local $y$, dirigé vers la gauche.

### Q68

*Repère du sujet III.B.e.2.*

> [!INDICATION]
> Choisir un axe unique pour comparer les courants des deux espèces. Appliquer la conservation de chaque espèce dans la ZCE en régime stationnaire.

#### Solution

On place les frontières A et D de la figure 7 sur un axe global $X$ orienté vers N. On note $j^e$ et $j^t$ les projections globales des courants des électrons et des trous. En zone P, $j^e=-J_P^e$ croît vers A depuis zéro au loin. En zone N, $j^t=J_N^t$ décroît de D vers zéro au loin. Les deux courants sont positifs pour $V>0$.

Dans le repère local de P, $J_P^e$ est négatif et remonte vers zéro quand $y$ augmente.

Dans la ZCE, la production et la recombinaison sont négligées. Le bilan stationnaire impose donc **un plateau de courant par espèce**, avec

$$\boxed{j^e(X)=-J_P^e(0)}$$

$$\boxed{j^t(X)=J_N^t(0)}$$

### Q69

*Repère du sujet III.B.e.3.*

> [!INDICATION]
> À chaque abscisse, compléter le courant déjà tracé par la contribution qui lui manque pour atteindre le courant total.

#### Solution

Dans la ZCE et dans chaque zone neutre, le courant total $J$ est uniforme. On complète les courbes par $j^e=J-j^t$ en zone N et $j^t=J-j^e$ en zone P.

| Région parcourue dans le sens de $X$ croissant | Courant d’électrons $j^e$ | Courant de trous $j^t$ |
|---|---|---|
| P, jusqu’à A | Croît de zéro à $-J_P^e(0)$. | Décroît de $J$ à $J_N^t(0)$. |
| ZCE | Plateau à $-J_P^e(0)$. | Plateau à $J_N^t(0)$. |
| N, à partir de D | Croît de $-J_P^e(0)$ à $J$. | Décroît de $J_N^t(0)$ à zéro. |

Les composantes locales demandées se lisent en considérant $J_N^e(x)=j^e(X_D+x)$, tandis que

$$\boxed{J_P^t(y)=-j^t(X_A-y)}$$

L’approximation de champ nul dans les zones neutres a servi à calculer le courant des minoritaires. Un champ résiduel, faible à cette échelle, peut suffire à entraîner les majoritaires bien plus nombreux. Leur courant se déduit ici de la conservation du courant total.

### Q70

*Repère du sujet III.B.e.4.*

> [!INDICATION]
> Additionner, avec la même orientation, les deux plateaux de courant dans la ZCE. Étudier ensuite la fonction pour une tension proche de zéro, puis pour les deux signes de $KV$.

#### Solution

Dans la ZCE, $J=J_N^t(0)-J_P^e(0)$. En regroupant les deux amplitudes,

$$J_{\mathrm{inv}}=en_i^2\left(\frac{D_t}{N_D L_t}+\frac{D_e}{N_A L_e}\right)$$

$$\boxed{J(V)=J_{\mathrm{inv}}\bigl[\exp(KV)-1\bigr]}$$

Le courant est nul à $V=0$. Pour $|KV|\ll1$, le courant est proportionnel à la tension, avec une pente $KJ_{\mathrm{inv}}$.

En direct, il croît exponentiellement dès que $KV\gg1$, tant que l’injection reste faible. En inverse, il tend vers $-J_{\mathrm{inv}}$ pour $-KV\gg1$, avant tout claquage. **L’asymétrie entre courant direct et inverse donne le comportement redresseur.**

### Q71

*Repère du sujet III.B.e.5.*

> [!INDICATION]
> Écrire la loi des mailles. Sur le plan $(V,I)$, identifier l’effet d’une variation de la f.é.m. sur la droite imposée par le circuit extérieur.

#### Solution

La courbe $I(V)=S J(V)$ passe par l’origine, monte avec la tension et est convexe. Elle tend en inverse vers le plateau $-SJ_{\mathrm{inv}}$. La loi des mailles impose la droite de charge

$$\boxed{I=\frac{U-V}{\mathcal R}}$$

**Le point de fonctionnement est l’intersection** de cette droite décroissante avec la caractéristique croissante de la diode. Pour une résistance strictement positive, l’intersection est unique. Les droites se translatent parallèlement quand $U$ varie, de l’ordonnée à l’origine $-U_0/\mathcal R$ à $+U_0/\mathcal R$. Le point parcourt l’arc compris entre les deux intersections extrêmes, **de la branche inverse à la branche directe en passant par l’origine**.

La monotonicité se vérifie également avec $U(V)=V+\mathcal R I(V)$. Cette fonction est strictement croissante, d’où une tension de diode croissante avec la f.é.m. Les extrémités parcourues dépendent de $\mathcal R$ et de $U_0$.

## III.C — Modèle de la jonction en régime dynamique

On superpose une petite variation sinusoïdale au point de polarisation $V_{\mathrm{st}}$. La tension agit d’abord sur les concentrations injectées aux bords de la zone de charge d’espace (ZCE). La diffusion et la recombinaison déterminent ensuite le profil de la perturbation, puis le courant. En notation complexe avec $\exp(\mathrm j\omega t)$, la dérivée temporelle devient une multiplication par $\mathrm j\omega$.

> [!METHODE]
> Avant de linéariser, écrivez la grandeur totale au point de fonctionnement. Pour un courant alternatif, son amplitude provient de la dérivée de la caractéristique locale. La valeur du courant continu au même point ne suffit pas à déterminer cette dérivée.

## III.C.a — Traversée de la ZCE

### Q72

*Repère du sujet III.C.a.1.*

> [!INDICATION]
> Dans (III.B-14), ajouter la concentration d’équilibre à l’écart donné. Développer ensuite l’exponentielle de la petite perturbation autour de la polarisation stationnaire.

#### Solution

D’après (III.B-14), les concentrations minoritaires en bord de ZCE s’obtiennent en multipliant leur valeur d’équilibre par $\exp(KV(t))$. Au premier ordre en $K\delta V(t)$,

$$\boxed{n_P(X_A,t)\simeq \frac{n_i^2}{N_A}\exp(KV_{\mathrm{st}})\bigl[1+K\delta V(t)\bigr]}$$

$$\boxed{p_N(X_D,t)\simeq \frac{n_i^2}{N_D}\exp(KV_{\mathrm{st}})\bigl[1+K\delta V(t)\bigr]}$$

Du côté P, la correction à la concentration d’équilibre est $n_P^0[\exp(KV(t))-1]$. En ajoutant $n_P^0$, le terme constant se simplifie. Du côté N, le calcul est identique avec $p_N^0$. Une variation positive de la tension augmente les deux concentrations minoritaires aux bords.

### Q73

*Repère du sujet III.C.a.2.*

> [!INDICATION]
> Identifier, dans les expressions précédentes, le facteur stationnaire et passer en notation complexe pour la partie à la pulsation $\omega$.

#### Solution

On prend $V_{\mathrm{eq}}$ dans l’écriture de cette question au sens de $V_{\mathrm{st}}$, la polarisation constante autour de laquelle on développe. Avec $\delta V(t)=\Re[\delta\widetilde V\exp(\mathrm j\omega t)]$, les homologues complexes sont

$$\boxed{\underline n_P(X_A,t)=n_{P\mathrm{st}}(X_A)\bigl[1+K\delta\widetilde V\exp(\mathrm j\omega t)\bigr]}$$

$$\boxed{\underline p_N(X_D,t)=p_{N\mathrm{st}}(X_D)\bigl[1+K\delta\widetilde V\exp(\mathrm j\omega t)\bigr]}$$

À ce stade, la modulation au bord est en phase avec celle de la tension. C’est le transport dans les zones neutres qui introduira un déphasage. Le facteur $K\delta\widetilde V$ est sans dimension et donne l’amplitude relative de la perturbation en bord de ZCE.

## III.C.b — Zones de diffusion-recombinaison hors ZCE

### Q74

*Repère du sujet III.C.b.1.*

> [!INDICATION]
> Faire le bilan de particules sur une tranche de zone neutre, en comptant les flux diffusifs aux deux faces et la recombinaison dans le volume. Soustraire ensuite le bilan du régime stationnaire.

#### Solution

On note $u$ la distance au bord de la ZCE dans la zone neutre étudiée ($u=y$ côté P et $u=x$ côté N).

Le flux de particules suivant $u$ vaut $-D\,\partial_u c$. Pour une tranche, le flux entrant moins le flux sortant donne, par unité de volume, $D\,\partial_u^2c$. La recombinaison apporte le terme $-(c-c^0)/\tau$. Le bilan s’écrit

$$\partial_t c=D\,\partial_u^2 c-\frac{c-c^0}{\tau}$$

En soustrayant l’équation du profil stationnaire $c_{\mathrm{st}}(u)$, on trouve

$$\boxed{\partial_t\delta c=D\,\partial_u^2\delta c-\frac{\delta c}{\tau}}$$

> [!PIEGE]
> Pour un bilan de concentration, compter les particules à travers les faces. Le facteur $q$ sert ensuite à convertir le flux de particules en densité de courant électrique. Le signe de $q$ ne modifie pas l’équation d’évolution de la concentration.

### Q75

*Repère du sujet III.C.b.2.*

> [!INDICATION]
> Dériver la dépendance harmonique en temps et regrouper les termes sans dérivée spatiale. Identifier le coefficient complexe du terme d’ordre deux.

#### Solution

Pour $\delta\underline c=\delta\widetilde c(u,\omega)\exp(\mathrm j\omega t)$, le bilan devient

$$D\,\frac{\mathrm d^2\delta\widetilde c}{\mathrm du^2}=\left(\frac{1}{\tau}+\mathrm j\omega\right)\delta\widetilde c$$

Avec $\Omega=\omega\tau$ et $L^2=D\tau$, on obtient

$$\boxed{\ell^2\,\frac{\mathrm d^2\delta\widetilde c}{\mathrm du^2}=\delta\widetilde c}$$

$$\boxed{\ell=\frac{L}{\sqrt{1+\mathrm j\Omega}}}$$

La racine est choisie de partie réelle positive et tend vers $1$ lorsque $\Omega$ tend vers zéro.

La longueur de diffusion $L$ est déterminée par une compétition entre diffusion et recombinaison. Le produit $\omega\tau$ indique en plus si la concentration suit suffisamment vite la tension. Il compare la durée de vie des porteurs à l’échelle de variation $1/\omega$.

### Q76

*Repère du sujet III.C.b.3.*

> [!INDICATION]
> Comparer les termes de recombinaison et d’accumulation selon la valeur de $\omega\tau$. Pour interpréter la répartition spatiale, considérer le coefficient de décroissance de l’exponentielle admissible loin du bord.

#### Solution

Pour $\omega\tau\ll1$, l’équation se ramène à celle de la diffusion-recombinaison stationnaire et la longueur d’atténuation tend vers $L$. Lorsque $\omega\tau$ augmente, $\ell$ devient sensiblement complexe. Le profil décroissant a pour longueur d’atténuation $1/\Re(1/\ell)$, qui diminue avec $\omega$.

Dans la limite $\omega\tau\gg1$, si la condition d’injection en bord de ZCE reste valide, la diffusion équilibre surtout le terme d’accumulation $\mathrm j\omega\delta\widetilde c$. La longueur d’atténuation tend alors vers $\sqrt{2D/\omega}$ et la phase varie avec la distance au bord.

La longueur d’atténuation est la distance à laquelle le module est divisé par $\exp(1)$. Pour la calculer, prendre la partie réelle de $1/\ell$. Le module de $\ell$ donne une échelle de longueur, tandis que la partie imaginaire de $1/\ell$ fixe la variation de phase par unité de longueur.

### Q77

*Repère du sujet III.C.b.4.*

> [!INDICATION]
> Sélectionner la racine qui laisse la perturbation bornée très loin de la ZCE. Développer la racine carrée pour petit $\Omega$ et séparer l’atténuation spatiale du facteur de phase.

#### Solution

En notant $z(u)=\delta\widetilde c(u)$, la condition $z(u)\to0$ loin du bord impose $k=-\sqrt{1+\mathrm j\Omega}/L$ pour l’axe local $u\geq0$. Au premier ordre, à $u/L$ fixé,

$$\boxed{z(u)=z_0\exp(-u/L)\left(1-\mathrm j\frac{\Omega u}{2L}\right)+O(\Omega^2)}$$

On obtient le même développement en écrivant le facteur de phase $\exp[-\mathrm j\Omega u/(2L)]$. La concentration oscille partout à la pulsation $\omega$, avec **un retard de phase croissant avec la distance au bord**, égal à $\Omega u/(2L)$ à cet ordre. Dans le repère global de la figure 7, la distance $u$ vaut $X-X_D$ côté N et $X_A-X$ côté P.

> [!PIEGE]
> L’exponentielle admissible doit décroître à mesure que l’on s’éloigne de la ZCE des deux côtés. En abscisse globale, son exposant est de pente négative côté N et de pente positive côté P. Le choix des axes locaux permet d’utiliser la même pente dans les deux bilans.

## III.C.c — Impédance de la jonction

### Q78

*Repère du sujet III.C.c.1.*

> [!INDICATION]
> Lire le coefficient du facteur harmonique dans la condition au bord trouvée en III.C.a.2.

#### Solution

L’origine de l’axe local $u$ est le bord de la ZCE. L’amplitude complexe à ce bord est

$$\boxed{z(0)=c_{\mathrm{st}}(0)\,K\,\delta\widetilde V}$$

### Q79

*Repère du sujet III.C.c.2.*

> [!INDICATION]
> Dériver le profil complexe suivant l’axe local et utiliser la loi de Fick. Pour la valeur au bord, penser à conserver au premier ordre la correction liée à la dérivée spatiale.

#### Solution

Posons $\gamma=\sqrt{1+\mathrm j\Omega}/L$. Dans la zone neutre, le courant suivant $u$ est le flux diffusif multiplié par $q$. On a

$$\boxed{\delta\widetilde\varphi(u)=qD\gamma\,c_{\mathrm{st}}(0)\,K\delta\widetilde V\,\exp(-\gamma u)}$$

À l’origine, au premier ordre en $\Omega$,

$$\boxed{\delta\widetilde\varphi(0)\simeq \frac{qD}{L}\,c_{\mathrm{st}}(0)\,K\delta\widetilde V\left(1+\mathrm j\frac{\Omega}{2}\right)}$$

Même à l’origine, où la perturbation de concentration est en phase avec la tension, le courant a une composante en quadrature. La loi de Fick fait intervenir la pente du profil. Cette pente dépend du déphasage spatial autant que de la décroissance du module.

### Q80

*Repère du sujet III.C.c.3.*

> [!INDICATION]
> Projeter les deux courants minoritaires sur le même axe. Pour reconnaître leur préfacteur commun, comparer à la dérivée de la loi courant-tension au point de polarisation.

#### Solution

Le courant des trous est compté suivant $x$ et celui des électrons suivant $y$. La projection du second sur l’axe global $X$ change son signe. Comme $q=-e$ pour les électrons, les deux contributions s’ajoutent. La ZCE étant traitée sans recombinaison ni stockage de porteurs mobiles dans ce calcul, la densité de courant de diffusion à travers la jonction s’écrit, au premier ordre en fréquence,

$$\delta\widetilde J\simeq K\delta\widetilde V\,e\left[\frac{D_t p_{N\mathrm{st}}(X_D)}{L_t}\left(1+\mathrm j\frac{\omega\tau_t}{2}\right)+\frac{D_e n_{P\mathrm{st}}(X_A)}{L_e}\left(1+\mathrm j\frac{\omega\tau_e}{2}\right)\right]$$

Pour une durée de vie commune $\tau$, la somme des préfacteurs vaut $J_{\mathrm{inv}}\exp(KV_{\mathrm{st}})$. La loi statique de III.B.e.4 donne donc

$$\boxed{\delta\widetilde J\simeq (J_{\mathrm{st}}+J_{\mathrm{inv}})\left(1+\mathrm j\frac{\Omega}{2}\right)K\delta\widetilde V}$$

L’expression (III.C-18) avec $J_{\mathrm{st}}$ seul s’obtient en **polarisation directe telle que $\exp(KV_{\mathrm{st}})\gg1$**, tout en restant dans le régime de faible déséquilibre.

> [!METHODE]
> Pour vérifier une formule en petit signal, faire tendre la pulsation vers zéro. La limite doit donner la pente de la caractéristique statique au point de polarisation. À proximité de zéro, le courant continu peut être très faible alors que la pente reste finie.

Si les durées sont différentes, on pose $A_t=eD_tp_{N\mathrm{st}}(X_D)/L_t$ et $A_e=eD_en_{P\mathrm{st}}(X_A)/L_e$. La durée qui remplace $\tau$ dans le résultat au premier ordre est

$$\tau_{\mathrm{eff}}=\frac{A_t\tau_t+A_e\tau_e}{A_t+A_e}$$

Chaque espèce pèse selon sa contribution à la conductance différentielle. Les deux fréquences réduites doivent rester petites pour que le développement soit valable.

Pour un courant direct tel que $J_{\mathrm{st}}\gg J_{\mathrm{inv}}$, la tension est grande devant la tension thermique $1/K$. Il reste possible de garder les majoritaires quasi constants tant que les concentrations minoritaires aux bords restent faibles devant $N_A$ en P et $N_D$ en N.

### Q81

*Repère du sujet III.C.c.4.*

> [!INDICATION]
> Diviser le courant dynamique par la tension dynamique. Lire l’élément de circuit correspondant à la partie réelle et celui dont l’admittance est proportionnelle à $\mathrm j\omega$.

#### Solution

L’admittance surfacique $Y_d$ est le rapport $\delta\widetilde J/\delta\widetilde V$. Pour une durée commune $\tau$, ou la durée pondérée au premier ordre,

$$\boxed{Y_d(\omega)\simeq g_d+\mathrm j\omega\,\frac{g_d\tau}{2}}$$

$$\boxed{g_d=KJ_{\mathrm{inv}}\exp(KV_{\mathrm{st}})}$$

Pour une jonction de section $S$, la branche de diffusion se représente par une résistance de valeur $1/(Sg_d)$ en parallèle avec un condensateur de capacité $Sg_d\tau/2$.

Dans un parallèle, la tension est commune et les courants s’additionnent. Sous la convention $\exp(\mathrm j\omega t)$, le courant d’un condensateur a pour amplitude complexe $\mathrm j\omega C\,\delta\widetilde V$. La capacité obtenue ici traduit la dynamique des porteurs minoritaires. La capacité due à la variation de charge dans la ZCE sera ajoutée en III.C.c.7.

### Q82

*Repère du sujet III.C.c.5.*

> [!INDICATION]
> Comparer l’effet d’une incrémentation lente de la tension à la réponse harmonique lorsque la fréquence tend vers zéro.

#### Solution

Sur le graphique de $J(V)$, $g_d$ est la pente de la tangente au point de polarisation.

$$\boxed{g_d=J'(V_{\mathrm{st}})}$$

Si la caractéristique mesurée est $I(V)$, il faut diviser sa pente par la section $S$.

La pente peut être estimée par une différence centrée de mesures de part et d’autre de $V_{\mathrm{st}}$, avec un écart suffisamment petit pour rester dans le domaine linéaire et suffisamment grand pour que la variation de courant dépasse le bruit.

### Q83

*Repère du sujet III.C.c.6.*

> [!INDICATION]
> Relier la quadrature du courant au temps requis pour établir un nouveau profil de porteurs. Chercher comment isoler la durée de vie à partir des deux composantes de l’admittance.

#### Solution

La partie imaginaire de $Y_d$ traduit le stockage réversible de porteurs minoritaires injectés dans les zones neutres. Le courant contribue à faire varier cette population lorsque la tension varie. Dans le domaine $\omega\tau\ll1$,

$$\boxed{\tau\simeq\frac{2\,\Im(Y_d)}{\omega\,\Re(Y_d)}}$$

On applique un petit signal sinusoïdal autour de $V_{\mathrm{st}}$ et on mesure les composantes du courant en phase et en quadrature avec la tension. On peut aussi mesurer la pente de $\Im(Y_d)$ en fonction de $\omega$. Si l’on mesure l’admittance totale, on retire la contribution de la capacité de transition. En présence de deux durées de vie, cette mesure donne leur moyenne pondérée définie en III.C.c.3.

Le quotient peut se former sur l’admittance de la jonction entière, car le facteur de section se simplifie. Une mesure en fréquence permet de vérifier la proportionnalité de la composante en quadrature à la pulsation avant d’en extraire la durée caractéristique.

Le facteur $1/2$ se retrouve en intégrant le bilan sur une zone neutre. Le courant au bord alimente à la fois l’accumulation et la recombinaison. L’intégrale du profil de concentration comporte le facteur $1/\gamma$ de III.C.c.2. À l’ordre un, le terme de recombinaison hérite du retard de phase de cette intégrale. Sa contribution en quadrature compense la moitié de celle de l’accumulation.

### Q84

*Repère du sujet III.C.c.7.*

> [!INDICATION]
> Identifier la variation de tension qui commande chaque charge et écrire le bilan des courants associés.

#### Solution

Les deux capacités sont soumises à la même perturbation de la tension de jonction. Le courant associé à la variation de largeur de la ZCE s’ajoute au courant associé au stockage de minoritaires. **Les capacités sont en parallèle**, avec la résistance dynamique. En notant $C_d=Sg_d\tau/2$ la capacité de diffusion de la jonction entière,

$$\boxed{C_{\mathrm{eq}}=C_T(V_{\mathrm{st}})+C_d}$$

> [!PIEGE]
> La conductance issue de $\delta\widetilde J/\delta\widetilde V$ est donnée par unité de surface. Pour l’associer à $C_T$, calculée pour une jonction de section $S$, multiplier d’abord la capacité de diffusion surfacique par $S$.

## Bilan

Le produit $np$ à l’équilibre fixe la concentration minoritaire dès que le dopage détermine la concentration majoritaire. Dans la photorésistance, l’absorption exponentielle du flux alimente une dynamique de création-recombinaison. À l’obscurité, la fin du transitoire révèle le temps de relaxation intrinsèque. Dans la jonction PN, l’intégration de la loi de Gauss donne une largeur de déplétion d’environ $0{,}92\,\mathrm{\mu m}$ à l’équilibre. Le courant continu dépend de l’injection de minoritaires aux bords de cette zone, et le modèle dynamique associe à la conductance différentielle deux capacités en parallèle.

- **Équilibre et transport.** En I.C, multiplier les deux lois de concentration élimine le potentiel chimique. Associer ce produit à une condition de neutralité. En III.A.b, le même type d’exponentielle s’obtient en équilibrant diffusion et dérive.
- **Bilans sur une tranche.** Q18 donne une atténuation quand les photons disparaissent dans le volume. Q64 et Q74 donnent des équations de diffusion-recombinaison quand des porteurs entrent et sortent de la tranche. La différence des flux aux faces détermine le signe du terme de transport.
- **Conditions aux bords.** Q35–Q44 illustrent l’intégration successive de la densité de charge et du champ avec raccordement. En Q65 et Q77, la limite loin de la jonction élimine le mode exponentiel croissant. Q67–Q69 rappellent l’importance de projeter les deux courants sur le même axe avant de les sommer.
- **Linéarisation.** Refaire Q30 et Q34 en distinguant l’échelle de relaxation près d’un état et le délai mesuré sur la résistance. En Q79–Q83, vérifier que la limite à fréquence nulle rend la pente statique et que la conductance et la capacité sont exprimées pour la même section.

Les notions à revoir sont la loi d’Ohm locale, le bilan de population, le théorème de Gauss, la loi de Fick, la résolution d’équations différentielles à coefficients constants et la représentation complexe du régime sinusoïdal.
