# Mines-Ponts PC — Chimie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve dure 4 h, sans calculatrice. Les Q1 à Q24 portent sur une batterie à flux : choix des couples du vanadium, tension disponible, évolution en charge et mesure optique de l'état de charge. Les Q25 à Q46 étudient la synthèse de la (+)-artémisinine, de l'identification de l'énone initiale à la fermeture des cycles oxygénés. Dans les schémas dont les traits ne sont pas conservés par l'extraction, les liaisons formées ou rompues sont désignées par leurs atomes.

## Partie I — Utilisation du vanadium dans un système de stockage de l’énergie

**Thermodynamique électrochimique du vanadium en solution aqueuse**

### Q1
#### Solution

L'oxygène a ici le nombre d'oxydation $-\mathrm{II}$. La somme des nombres d'oxydation donne la charge de l'espèce.

| Nombre d'oxydation de V | Espèces |
|---|---|
| $0$ | $\mathrm{V(s)}$ |
| $+\mathrm{II}$ | $\mathrm{V^{2+}}$, $\mathrm{VO(s)}$ |
| $+\mathrm{III}$ | $\mathrm{V^{3+}}$, $\mathrm{V_2O_3(s)}$ |
| $+\mathrm{IV}$ | $\mathrm{VO^{2+}}$, $\mathrm{V_2O_4(s)}$ |
| $+\mathrm{V}$ | $\mathrm{VO_2^+}$, $\mathrm{V_2O_5(s)}$, $\mathrm{V_4O_{12}^{4-}}$ |

### Q2
#### Solution

| Zone | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| Espèce | $\mathrm{VO_2^+}$ | $\mathrm{V_2O_5(s)}$ | $\mathrm{V_4O_{12}^{4-}}$ | $\mathrm{VO^{2+}}$ | $\mathrm{V_2O_4(s)}$ | $\mathrm{V^{3+}}$ | $\mathrm{V_2O_3(s)}$ | $\mathrm{V^{2+}}$ |

À pH fixé, les degrés les plus élevés sont en haut. En milieu très acide, on rencontre les quatre cations, avec notamment la frontière $\mathrm{V^{3+}/V^{2+}}$ à $-0{,}35$ V. À degré fixé, l'augmentation du pH favorise l'oxyde par rapport au cation ; au degré $+\mathrm{V}$, après le précipité B, on atteint l'oxoanion C.

Pour $\mathrm{V^{2+}/V(s)}$, la frontière à $10^{-2}$ mol·L⁻¹ serait à $-1{,}13+0{,}03\log(10^{-2})=-1{,}19$ V, sous le cadre. **Le métal n'est donc pas visible.** Au degré $+\mathrm{II}$, le domaine visible est celui de l'ion dissous ; l'acidité favorise la dissolution de $\mathrm{VO(s)}$ en $\mathrm{V^{2+}}$. **Aucun domaine de $\mathrm{VO(s)}$ n'est atteint dans la fenêtre tracée** ; l'annexe ne donne pas son seuil de précipitation.

### Q3
#### Solution

La demi-équation D/G est

$$2\,\mathrm{VO^{2+}}+\mathrm{H_2O}+2\,e^-\rightleftharpoons\mathrm{V_2O_3(s)}+2\,\mathrm{H^+}.$$

Sur cette frontière avec un solide, $[\mathrm{VO^{2+}}]=10^{-2}$ mol·L⁻¹. Avec les activités assimilées aux concentrations rapportées à $c^\circ=1$ mol·L⁻¹ :

$$E=0{,}05+0{,}03\log\frac{a_{\mathrm{VO^{2+}}}^2}{a_{\mathrm{H^+}}^2}.$$

$$\boxed{E/\mathrm V=-0{,}07+0{,}06\,\mathrm{pH}}$$

### Q4
#### Solution

$$\mathrm{V_2O_5(s)}+2\,\mathrm{H^+}\rightleftharpoons 2\,\mathrm{VO_2^+}+\mathrm{H_2O}.$$

À l'apparition du solide, la concentration en ion dissous vaut encore $10^{-2}$ mol·L⁻¹. Ainsi :

$$\boxed{K=\frac{a_{\mathrm{VO_2^+}}^2}{a_{\mathrm{H^+}}^2}=10^{-4+2(1{,}28)}\simeq3{,}6\times10^{-2}}$$

### Q5
#### Solution

À la dissolution de Q4, on ajoute deux fois la réduction de $\mathrm{VO_2^+}$ en $\mathrm{VO^{2+}}$. La somme est

$$\mathrm{V_2O_5(s)}+6\,\mathrm{H^+}+2\,e^-\rightleftharpoons 2\,\mathrm{VO^{2+}}+3\,\mathrm{H_2O}.$$

L'addition des enthalpies libres standard donne $-2FE^\circ=-RT\ln K-2F E^\circ_{\mathrm{V(V)/V(IV)},\,\mathrm{aq}}$. Donc :

$$\boxed{E^\circ=1{,}00+0{,}03\log K\simeq0{,}96\ \mathrm V}$$

### Q6
#### Solution

En décharge, le degré $+\mathrm{V}$ est réduit au pôle positif et le degré $+\mathrm{II}$ est oxydé au pôle négatif :

$$\boxed{\mathrm{VO_2^+}+2\,\mathrm{H^+}+\mathrm{V^{2+}}\longrightarrow\mathrm{VO^{2+}}+\mathrm{H_2O}+\mathrm{V^{3+}}}$$

En milieu très acide, la droite $\mathrm{H^+/H_2}$ est au-dessus de la frontière $\mathrm{V^{3+}/V^{2+}}$. La réaction parasite thermodynamiquement favorisée est **l'oxydation de $\mathrm{V^{2+}}$ avec dégagement de dihydrogène** :

$$2\,\mathrm{V^{2+}}+2\,\mathrm{H^+}\longrightarrow2\,\mathrm{V^{3+}}+\mathrm{H_2}.$$

### Q7
#### Solution

On note $c_j$ la concentration à l'état d'oxydation $j$, supposé représenté par le cation de Q6. La f.é.m. est $E_+-E_-$, différence des deux potentiels de Nernst. À 298 K :

$$\boxed{\Delta E/\mathrm V=1{,}35-0{,}12\,\mathrm{pH}+0{,}06\log\frac{c_5c_2}{c_4c_3}}$$

Ici $1{,}35$ V est la différence $1{,}00-(-0{,}35)$ V ; le pH est celui du compartiment positif. Une forte acidité et de grands rapports $c_5/c_4$ et $c_2/c_3$ augmentent la tension de décharge disponible. Augmenter la quantité totale de vanadium soluble augmente la **capacité**, pas la f.é.m. à rapports fixés. Limiter résistance interne, réactions parasites et passage de vanadium à travers la membrane améliore l'énergie effectivement restituée.

### Q8
#### Solution

Un électron est échangé par avancement unitaire de la réaction de Q6. Avec le coefficient standard pris égal à $+10^{-3}$ V·K⁻¹ :

$$\Delta_r G^\circ=-F\Delta E^\circ\simeq\boxed{-135\ \mathrm{kJ\,mol^{-1}}}.$$

$$\Delta_r S^\circ=F\left(\frac{\partial\Delta E^\circ}{\partial T}\right)_p\simeq\boxed{+100\ \mathrm{J\,mol^{-1}\,K^{-1}}}.$$

$$\Delta_r H^\circ=\Delta_r G^\circ+T\Delta_r S^\circ\simeq\boxed{-105\ \mathrm{kJ\,mol^{-1}}}.$$

### Q9
#### Solution

Dans l'approximation des concentrations, le rapport $[\mathrm{H^+}]/[\mathrm{HSO_4^-}]$ vaut 1. L'annexe donne donc

$$\frac{[\mathrm{VO^{2+}}]}{[\mathrm{VOSO_4}]}=K_1\simeq2,$$

$$\frac{[\mathrm{VO_2^+}]}{[\mathrm{VO_2SO_4^-}]}=K_2\simeq13.$$

**V(IV)** : environ deux tiers d'ion vanadyle libre et un tiers de complexe neutre. **V(V)** : environ 93 % de cation dioxo libre et 7 % de complexe anionique. Les deux degrés sont majoritairement sous forme non sulfatée, mais la complexation de V(IV) est notable.

### Q10
#### Solution

La solubilité de $\mathrm{VOSO_4}$ augmente avec la température et diminue lorsque la concentration initiale en acide sulfurique augmente. Pour V(V), c'est la **concentration restant dissoute au cours du temps** qui est mesurée : les solutions se conservent mieux vers 20–30 °C ; à 40–50 °C, le maintien de fortes concentrations devient défavorable. Une concentration initiale élevée n'est pas nécessairement durable.

**Compromis :** réguler près de la température ambiante, conserver une acidité suffisante pour la tension et la stabilisation de V(V) dissous, sans excès qui ferait précipiter V(IV). Une teneur en V de l'ordre de 2 mol·L⁻¹ est à envisager seulement si elle reste admissible pour **les deux degrés**, y compris aux températures extrêmes de service. Les graphes ne fixent pas un optimum numérique unique.

**Fonctionnement d’une batterie à flux rédox à base de vanadium**

### Q11
#### Solution

**Montage potentiostatique à trois électrodes**, dans l'électrolyte de chaque compartiment successivement :

```text
Potentiostat — travail : carbone, siège de la réaction étudiée
             — référence : potentiel stable, courant quasi nul
             — contre-électrode : conducteur inerte, retour du courant
```

Le potentiostat balaie $E_{\rm travail}-E_{\rm réf}$ ; il mesure le courant circulant entre travail et contre-électrode. On reporte ce courant en fonction du potentiel de travail dans une référence commune aux deux enregistrements.

### Q12
#### Solution

Avec $i>0$ pour une oxydation, les annotations des vagues sont les suivantes :

| Courbe | Branche cathodique, $i<0$ | Branche anodique, $i>0$ | Électrode en mode pile |
|---|---|---|---|
| Couple de plus bas potentiel | $\mathrm{V^{3+}}+e^-\to\mathrm{V^{2+}}$ | $\mathrm{V^{2+}}\to\mathrm{V^{3+}}+e^-$ | **Anode −** |
| Couple de plus haut potentiel | $\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-\to\mathrm{VO^{2+}}+\mathrm{H_2O}$ | $\mathrm{VO^{2+}}+\mathrm{H_2O}\to\mathrm{VO_2^+}+2\,\mathrm{H^+}+e^-$ | **Cathode +** |

Aux potentiels très négatifs intervient $2\,\mathrm{H^+}+2e^-\to\mathrm{H_2}$ ; aux potentiels très positifs, $2\,\mathrm{H_2O}\to\mathrm{O_2}+4\,\mathrm{H^+}+4e^-$. Un palier du vanadium traduit la limitation du courant par l'apport de l'espèce dissoute à l'électrode. Une branche du solvant ou des protons en grand excès ne présente pas de palier comparable dans la fenêtre usuelle ; elle peut masquer un palier du vanadium.

### Q13
#### Solution

Une traversée de $i=0$ à pente forte, sans plage appréciable de courant nul, indique un **transfert rapide** à l'échelle du tracé. Des branches ne devenant appréciables qu'après des surtensions anodique et cathodique marquées indiquent un **transfert lent**. Les axes, mais pas les branches de la figure 4, sont conservés dans l'extrait : il n'est pas possible d'attribuer expérimentalement l'une de ces cinétiques à chaque couple sur cette seule base.

### Q14
#### Solution

En charge, choisir un courant $I>0$ inférieur aux deux courants limites utiles en valeur absolue. Placer le point d'ordonnée $+I$ sur la branche $\mathrm{V(IV)\to V(V)}$ et celui d'ordonnée $-I$ sur la branche $\mathrm{V(III)\to V(II)}$. **L'écart des abscisses** donne, hors chute ohmique :

$$\boxed{U_{\rm ch}=E_+(+I)-E_-(-I)}$$

Le générateur débite vers l'anode positive ; la cathode est négative. $U_{\rm ch}$ excède la f.é.m. réversible si les surtensions sont sensibles. En charge, les paliers d'oxydation de V(IV) et de réduction de V(III) diminuent en valeur absolue ; les paliers inverses augmentent. À acidité fixée, $E_{+,\rm eq}$ augmente et $E_{-,\rm eq}$ diminue.

### Q15
#### Solution

Notons $\mathcal V$ le volume commun, $I=|i|$ et $x=It/(F\mathcal V)$. La quantité transformée dans **chaque** réservoir vaut $It/F$. Avec uniquement les réactifs de l'opération choisie à la concentration initiale $C_0$ :

| Opération | $c_2$ | $c_3$ | $c_4$ | $c_5$ |
|---|---:|---:|---:|---:|
| Charge | $x$ | $C_0-x$ | $C_0-x$ | $x$ |
| Décharge | $C_0-x$ | $x$ | $x$ | $C_0-x$ |

Le modèle vaut jusqu'à $t_{\max}=F\mathcal V C_0/I$. Pour deux volumes différents, employer dans chaque colonne le volume du réservoir concerné.

### Q16
#### Solution

À acidité constante, posons $U_f^\circ=\Delta E^\circ+(2RT/F)\ln a_{\mathrm{H^+}}$. Pour des couples écrits comme de simples transferts monoélectroniques, c'est la différence des potentiels standard formels. Aux temps intérieurs du cycle :

$$\boxed{U_{\rm ch}(t)=U_f^\circ+\frac{2RT}{F}\ln\frac{It}{F\mathcal V C_0-It}}$$

$$\boxed{U_{\rm déch}(t)=U_f^\circ-\frac{2RT}{F}\ln\frac{It}{F\mathcal V C_0-It}}$$

La tension **croît en charge et décroît en décharge** ; à même état de charge, les tensions réversibles coïncident. Les logarithmes divergent aux extrémités idéales où l'une des concentrations est nulle.

**Suivi de l’état de charge de la batterie par spectrométrie UV-visible**

### Q17
#### Solution

L'atome V a pour configuration $[\mathrm{Ar}]\,3d^3 4s^2$. L'ionisation enlève les deux électrons $4s$ : **$\mathrm{V^{2+}} : [\mathrm{Ar}]\,3d^3$.**

### Q18
#### Solution

Voici le tableau dans une base de combinaisons adaptées à l'octaèdre. Chaque paire donne les amplitudes relatives sur les deux ligands opposés de l'axe indiqué. Cela identifie les lignes indépendamment des numéros $\Phi_i$, dont les dessins de phase manquent dans l'extrait.

| Amplitudes $(+x,-x\,;\,+y,-y\,;\,+z,-z)$ | $d_{xy}$ | $d_{xz}$ | $d_{yz}$ | $d_{x^2-y^2}$ | $d_{z^2}$ | $s$ |
|---|---|---|---|---|---|---|
| $(1,1;\ 1,1;\ 1,1)$ | | | | | | oui |
| $(-1,-1;\ -1,-1;\ 2,2)$ | | | | | oui | |
| $(1,1;\ -1,-1;\ 0,0)$ | | | | oui | | |
| $(1,-1;\ 0,0;\ 0,0)$ | | | | | | |
| $(0,0;\ 1,-1;\ 0,0)$ | | | | | | |
| $(0,0;\ 0,0;\ 1,-1)$ | | | | | | |

Les trois orbitales $d_{xy},d_{xz},d_{yz}$ ont des nœuds sur les axes des ligands. Les trois combinaisons impaires ne se couplent à aucune des orbitales métalliques $s,d$ retenues.

### Q19
#### Solution

Les interactions de Q18 donnent trois OM $\sigma$ liantes et trois OM $\sigma^*$ antiliantes. Le diagramme se lit ainsi, du haut vers le bas par groupes :

| Niveaux | Occupation |
|---|---|
| $\sigma^*$ à dominante $4s$ et $\sigma^*$ à dominante $3d$ ($e_g^*$) | vides |
| Trois $3d$ non liantes ($t_{2g}$), à $-13$ eV | un électron dans chacune |
| Trois combinaisons de ligands non liantes, à $-15$ eV | six électrons |
| Trois OM $\sigma$ liantes, sous $-15$ eV | six électrons |

**Configuration du bloc $d$ : $t_{2g}^3(e_g^*)^0$, trois électrons célibataires.** Chaque eau fournit un doublet occupé pour un recouvrement axial avec le métal : c'est le caractère **$\sigma$-donneur**.

### Q20
#### Solution

Lewis représente deux doublets non liants sur O sans les distinguer. Les deux OM occupées les plus hautes sont **inéquivalentes** : l'une, vers $-16$ eV, est dans le plan de l'eau et peut participer aux liaisons O–H ; l'autre, vers $-15$ eV, est essentiellement une orbitale $p$ de O perpendiculaire à ce plan. Lewis donne le compte électronique, non ces symétries et énergies.

### Q21
#### Solution

Prenons M–O suivant $z$, l'eau dans $xz$, sa bissectrice suivant l'axe de liaison.

```text
Sur l'axe z :         doublet dans le plan  ↔  4s, 3d(z²)    : σ
De part et d'autre :  doublet de type p(y)  ↔  3d(yz)        : π
```

Dans le bloc $\sigma$, on remplace le donneur sphérique par l'OM axiale de l'eau. Dans le nouveau bloc $\pi$, l'OM de l'eau à $-15$ eV et la $3d_{yz}$ à $-13$ eV donnent **une OM $\pi$ liante sous $-15$ eV** et **une OM $\pi^*$ à dominante métallique au-dessus de $-13$ eV**. Pour cette seule liaison, $d_{xy}$ et $d_{xz}$ ne sont pas relevées par ce doublet. Tourner l'eau de $90^\circ$ autour de $z$ échange le rôle de $d_{xz}$ et $d_{yz}$. À l'échelle du complexe, les combinaisons $t_{2g}$ qui se couplent aux donneurs $\pi$ ne sont donc plus strictement non liantes.

### Q22
#### Solution

Les repères de V(II) situent ses bandes **vers 560 nm et 850 nm**, soit, par $hc/\lambda$, environ $3{,}5\times10^{-19}$ J et $2{,}3\times10^{-19}$ J par photon. On les rattache à des **excitations $d$–$d$** : d'OM occupées à dominante $d$ du groupe inférieur $t_{2g}$ vers des OM à dominante $d$ du groupe supérieur $e_g^*$. La bande proche infrarouge correspond au plus petit écart.

Le diagramme octaédrique monoélectronique à deux niveaux $d$ dégénérés ne donne qu'un écart : il ne résout pas à lui seul les deux bandes. V(III) est $d^2$, au lieu de $d^3$ ; les états électroniques et leurs énergies ne sont pas les mêmes. **Le seul dessin d'OM ne prédit pas les différences de longueurs d'onde des deux spectres.**

### Q23
#### Solution

Avec un blanc soustrait, un trajet optique $\ell$ et les coefficients d'absorption molaires $\varepsilon_j(\lambda)$, la solution négative est entièrement V(III) à l'état déchargé, entièrement V(II) à l'état chargé :

$$\boxed{A_0=\ell\varepsilon_3 C_0}$$

$$\boxed{A_1=\ell\varepsilon_2 C_0}$$

### Q24
#### Solution

Soit $s=c_2/C_0$. Par additivité des absorbances, $A=(1-s)A_0+sA_1$. Pour des compartiments équilibrés, $s$ est le SOC de la batterie, donc

$$\boxed{\mathrm{SOC}=\frac{A-A_0}{A_1-A_0}}.$$

Il faut $A_1\ne A_0$. Si les deux pôles se déséquilibrent, la formule mesure seulement la fraction chargée du pôle négatif, pas nécessairement le minimum des deux fractions.

## Partie II — Synthèse de la (+)-artémisinine

### Q25
#### Solution

Dans la numérotation de la (+)-artémisinine, les carbones tétraédriques portant quatre substituants distincts sont **3, 5a, 6, 8a, 9, 12 et 12a**, soit **sept centres stéréogènes**.

### Q26
#### Solution

En C6, les priorités CIP sont **voie par C5a > voie par C7 > méthyle > H** : les listes au rang suivant sont respectivement $(\mathrm C,\mathrm C,\mathrm H)$, $(\mathrm C,\mathrm H,\mathrm H)$ et $(\mathrm H,\mathrm H,\mathrm H)$ pour les trois carbones.

En C12, les priorités sont **O de la lactone > O du pont éther > C12a > H**. Pour départager les O, le carbone carbonylé rencontré par la première voie présente la liste $(\mathrm O,\mathrm O,\mathrm C)$, contre $(\mathrm O,\mathrm C,\mathrm C)$ par le pont. Avec H orienté vers l'arrière, l'ordre est horaire en C6 et antihoraire en C12 pour la structure naturelle : **$6R,\ 12S$.**

### Q27
#### Solution

**(+) désigne l'énantiomère dextrogyre** dans les conditions de mesure. Au polarimètre, une lumière monochromatique polarisée rectilignement traverse une cuve de longueur $\ell$. On règle l'analyseur avec le solvant, puis avec la solution ; la différence angulaire signée est la rotation $\alpha$. La loi de Biot $\alpha=[\alpha]_\lambda^T\ell c_m$ fournit le pouvoir rotatoire spécifique à température, longueur d'onde et solvant précisés. Le signe ne se déduit pas des descripteurs $R/S$.

### Q28
#### Solution

$\mathrm{C_6H_8O}$ possède trois insaturations. Le carbonyle et la double liaison en expliquent deux. Les deux CH vinyliques et les trois $\mathrm{CH_2}$ du spectre complètent une cétone cyclique conjuguée : **2 est la cyclohex-2-én-1-one**, cycle $\mathrm{C(=O)-CH=CH-CH_2-CH_2-CH_2}$ refermé sur le carbonyle.

### Q29
#### Solution

On numérote le carbone carbonylé C1 et la double liaison C2=C3.

| Signal | Attribution |
|---|---|
| 1, 2,00–2,04 ppm | $\mathrm{CH_2}$ en C5, non directement voisin d'un système $\pi$ |
| 2, 2,32–2,38 ppm | $\mathrm{CH_2}$ allylique en C4 |
| 3, 2,43 ppm | $\mathrm{CH_2}$ en C6, en $\alpha$ du carbonyle ; triplet par les deux H de C5 |
| 4, 6,01 ppm | H vinylique en C2, doublet par H de C3 |
| 5, 7,00 ppm | H vinylique en C3 |

Le signal 5 est dédoublé par H de C2 ($J=10{,}1$ Hz) ; chaque composante est triplée par les deux H de C4 de couplages voisins ($J=4{,}2$ Hz) : **doublet de triplets**.

### Q30
#### Solution

Dans la numérotation **du tableau 1**, la BV présente $|c_4|=0{,}66$ au carbone $\beta$, contre $|c_2|=0{,}56$ au carbone carbonylé. Pour le nucléophile méthylé dans le système au cuivre, cela favorise **l'addition conjuguée 1,4** par rapport à l'addition 1,2.

Le méthyle forme une liaison en $\beta$ ; les électrons $\pi$ se déplacent vers le carbonyle puis vers O. Il se forme **l'énolate métallique de la 3-méthylcyclohexanone**. Sa forme mésomère carbanionique en $\alpha$ attaque, par substitution, le carbone initialement lié à Br dans le bromure du schéma 1. Le départ de $\mathrm{Br^-}$ donne **3, cétone $\alpha$-alkylée et $\beta$-méthylée**, la chaîne insaturée du bromure restant intacte.

### Q31
#### Solution

Le cuivre peut recevoir un méthyle du zinc par transmétallation et faciliter son transfert conjugué. **Le ligand chiral $L^*$ rend les deux faces de l'énone non équivalentes lors de ce transfert** : les deux états de transition sont diastéréoisomères. L'addition est énantiosélective ; l'alkylation de l'énolate déjà chiral peut ensuite être diastéréosélective, en favorisant la face opposée au méthyle.

### Q32
#### Solution

Notons $R_v$ le groupe alcényle porté initialement par Li. Le carbone vinylique nucléophile attaque le carbone du DMF :

$$\mathrm{R_vLi+HC(=O)NMe_2\longrightarrow R_vCH(OLi)NMe_2}.$$

Le traitement acide protonne l'alcoolate et permet le départ de la diméthylamine après protonation de l'azote. La reformation de $\mathrm{C=O}$ donne **l'aldéhyde 4, $\mathrm{R_vCHO}$** ; la diméthylamine est protonée en milieu acide.

### Q33
#### Solution

Un solvant protique $\mathrm{ROH}$ consommerait $n$-BuLi par réaction acide-base, donnant du butane et $\mathrm{ROLi}$. Il protonnerait aussi l'alcényllithium en alcène avant l'attaque du DMF. **Le milieu doit rester aprotique et sec jusqu'au piégeage ; le traitement aqueux acide ne vient qu'ensuite.**

### Q34
#### Solution

$$\boxed{\mathrm{CH_3CH_2COOH+SOCl_2\longrightarrow CH_3CH_2COCl+SO_2+HCl}}$$

Le composé 8 de cette séquence est le **chlorure de propanoyle**.

### Q35
#### Solution

Le méthanol attaque le carbonyle du chlorure d'acyle pour former $\mathrm{CH_3CH_2C(Cl)(O^-)(O^+HMe)}$. La reformation de la liaison carbonyle expulse le chlorure ; la déprotonation de l'ester protoné fournit **9, le propanoate de méthyle, $\mathrm{CH_3CH_2COOCH_3}$**. La triéthylamine capte l'équivalent de HCl sous forme de chlorure de triéthylammonium.

### Q36
#### Solution

Le LDA arrache un proton en $\alpha$ de 9. La forme oxyanionique de l'énolate de lithium est $\mathrm{CH_3CH=C(O^-)OMe}$. L'oxygène attaque le silicium de TIPSCl avec départ de chlorure. Il en résulte **l'acétal de cétène silylé 5, $\mathrm{CH_3CH=C(OMe)(OTIPS)}$**.

### Q37
#### Solution

La disposition la moins encombrée place $\mathrm{CH_3}$ et $\mathrm{OTIPS}$ de part et d'autre de la double liaison. Les priorités sont $\mathrm{CH_3>H}$ et $\mathrm{OTIPS>OMe}$ (Si prioritaire sur C après l'égalité O/O). **L'isomère $E$ est le plus stable**, majoritaire dans le rapport 3/1.

### Q38
#### Solution

L'énolate est ambident. Une attaque par son carbone en $\alpha$ au lieu de son oxygène donnerait **l'ester $\alpha$-silylé $\mathrm{CH_3CH(Si(iPr)_3)COOMe}$**.

### Q39
#### Solution

Dans le tableau 2, le système $\mathrm{O1=C2-C3=C4}$ de 4 est un hétérodiène. Notons $1',2'$ les carbones de l'alcène 5 ; $2'$ porte OMe et OTIPS. Une **hétéro-Diels–Alder $[4+2]$** peut être examinée dans les deux sens donneur-accepteur :

- HO(4)/BV(5) : aux extrémités, les plus grands modules sont sur C4 ($0{,}56$) et C$2'$ ($0{,}75$) ;
- BV(4)/HO(5) : ils sont sur C4 ($0{,}63$) et C$1'$ ($0{,}77$).

Dans les deux cas, les phases permettent deux recouvrements terminaux simultanément constructifs.

### Q40
#### Solution

| Interaction | Liaisons privilégiées |
|---|---|
| HO(4)/BV(5) | $\mathrm{C4-C2'}$ et $\mathrm{O1-C1'}$ |
| BV(4)/HO(5) | $\mathrm{C4-C1'}$ et $\mathrm{O1-C2'}$ |

Dans 6, le carbone de l'orthoester est lié à **trois oxygènes** : O1 s'est donc lié à C$2'$, qui en portait déjà deux. La seconde orientation est la bonne. **Si la transformation était concertée**, elle correspondrait à une hétéro-Diels–Alder à demande électronique inverse, l'alcène riche 5 étant donneur.

### Q41
#### Solution

$\mathrm{Et_2AlCl}$ se coordonne à O1 de l'énal, ce qui accroît l'électrophilie en $\beta$. La double liaison de 5 attaque par C$1'$ le carbone C4 de l'énal. Par déplacement des liaisons $\pi$, on obtient un **énolate coordonné à Al** du côté de 4 et un **oxocarbénium en C$2'$** du côté de 5. L'oxygène O1 de l'énolate attaque ensuite C$2'$ par voie intramoléculaire. Il se ferme un cycle à six chaînons, avec formation de l'orthoester et libération de l'acide de Lewis. **Les liaisons C–C et O–C sont formées successivement** : un réarrangement conformationnel avant la fermeture explique la perte de stéréospécificité.

### Q42
#### Solution

L'addition sur l'alcène coordonné consomme de l'eau et libère un proton. La réoxydation du palladium consomme le dioxygène :

$$\boxed{A=\mathrm{H_2O},\qquad B=\mathrm{H^+},\qquad C=\mathrm{O_2}}$$

### Q43
#### Solution

| Étape | Transformation |
|---|---|
| I | Coordination de la liaison $\pi$ de l'alcène à Pd(II) |
| III | $\beta$-élimination d'hydrure, donnant un énol coordonné et une liaison Pd–H |
| IV | Réinsertion de l'énol dans Pd–H, avec Pd sur le carbone hydroxylé |
| V | Formation du carbonyle, libération de $\mathrm{H^+}$ et de Pd(0) : étape réductrice pour le métal |
| VI | Réoxydation de Pd(0) en Pd(II) par $\mathrm{O_2}$ en milieu acide |

### Q44
#### Solution

L'oxydation de l'alcène et la régénération du catalyseur se somment en

$$\boxed{\mathbf{6}+\tfrac12\,\mathrm{O_2}\longrightarrow\mathbf{7}}.$$

Localement, si le motif oxydé est écrit $\mathrm{X-CH=CH-Y}$, le carbonyle de l'une des orientations est $\mathrm{X-C(=O)-CH_2-Y}$. Le reste de l'orthoester est inchangé.

### Q45
#### Solution

**Un produit minoritaire possible est le régioisomère de carbonylation de la même double liaison.** Avec les notations de Q44 où 7 contient $\mathrm{X-C(=O)-CH_2-Y}$, sa structure est **le même squelette portant $\mathrm{X-CH_2-C(=O)-Y}$**. C'est l'autre orientation de l'attaque de l'eau sur l'alcène coordonné. Si Y est H (extrémité $\mathrm{CH_2}$), cette écriture donne un aldéhyde ; si Y est alkyle, elle donne une seconde cétone. La règle de remplacement désigne les atomes sans dépendre de la lisibilité des traits du schéma 1.

### Q46
#### Solution

On part ici du **monocycle de la figure 11**, non du chlorure d'acyle de Q34. Une cascade acido-catalysée possible, avec la numérotation du produit final, est la suivante :

1. Protoner la cétone en C3. L'oxygène terminal de l'hydroperoxyde porté par C12a attaque C3 ; déprotoner. On obtient un peroxyhémicétal cyclique, avec l'enchaînement **C12a–O–O–C3** et un OH en C3.
2. Protoner l'aldéhyde en C12. Le OH de C3 l'attaque intramoléculairement ; après transfert de proton, on a le **pont C3–O–C12** et un OH hémiacétalique en C12.
3. Protoner ce dernier OH et éliminer l'eau. L'oxocarbénium en C12 est piégé par l'oxygène hydroxyle du carboxyle en C10. La déprotonation ferme la **lactone C10(=O)–O–C12** et régénère l'acide.

Les fermetures sur les faces correspondant à 1 donnent la (+)-artémisinine. **La liaison peroxyde O–O est conservée.**

## Bilan

La batterie échange un électron par vanadium transformé : la tension standard de décharge vaut **1,35 V**, la capacité idéale d'un réservoir vaut $F\mathcal V C_0$, et une calibration à deux absorbances extrêmes donne la fraction chargée. En synthèse, trois vérifications fixent l'essentiel de la connectivité : le méthyle entre en $\beta$ de l'énone, le carbone de l'orthoester reçoit un troisième oxygène, et l'hydroperoxyde final se cyclise sans rupture de O–O.
