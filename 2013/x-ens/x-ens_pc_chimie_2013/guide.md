# X-ENS PC — Chimie 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures et se compose sans calculatrice. Deux parties indépendantes totalisent 70 questions.

- **Chimie générale (Q1 à Q32).** Les oxoacides moléculaires introduisent les liens entre Lewis, délocalisation et acidité. Un cycle thermodynamique mène à un modèle électrostatique des polyacides. Le sujet étudie ensuite la porosité, l'adsorption et la catalyse dans la zéolithe ZSM-5.
- **Chimie organique (Q33 à Q70).** La synthèse du rippertenol associe protection de fonctions, contrôle des énolates, additions et cyclisations. Elle se termine par l'analyse d'une réaction de Diels–Alder à demande inverse puis par des transformations de groupes fonctionnels.

On peut traiter rapidement les structures de Lewis, la géométrie cristalline et les identifications spectroscopiques directes. Pour les questions en chaîne, garder sous les yeux le cycle de Hess ou la numérotation du squelette organique, selon la partie. Faire les calculs avec deux chiffres significatifs suffit pour les ordres de grandeur demandés.

## Première partie — Chimie générale

**Les zéolithes : des solides microporeux**

## I — Les oxoacides

**I.A — De l’exemple à la définition**

> [!METHODE]
> Pour reconnaître les sites acides d'un oxoacide, dessiner ses liaisons O–H, puis comparer les bases conjuguées. Dans le modèle VSEPR, une liaison multiple compte pour une seule direction autour de l'atome central.

### Q1

> [!INDICATION]
> Placer les hydrogènes sur les oxygènes et respecter l'octet de l'azote. Compter ensuite les domaines électroniques de chaque atome central.

#### Solution

- **Acide nitrique.** Une forme de Lewis est $\mathrm{HO{-}N^+(=O){-}O^-}$. Deux formes équivalentes échangent la double liaison entre les deux oxygènes non protonés. L'azote est de type $\mathrm{AX_3}$, de géométrie **trigonale plane**.
- **Acide carbonique.** La structure est $\mathrm{O{=}C(OH)_2}$. Le carbone est de type $\mathrm{AX_3}$, de géométrie **trigonale plane**.
- **Acide sulfurique.** Une représentation usuelle est $\mathrm{O{=}S(=O)(OH)_2}$. Le soufre est de type $\mathrm{AX_4}$, de géométrie **tétraédrique**.

Dans ces formes, les oxygènes neutres portent deux doublets non liants, l'oxygène de charge formelle $-1$ en porte trois. Les trois atomes centraux sont représentés sans doublet libre.

### Q2

> [!INDICATION]
> Conserver le squelette à deux carbones. Dessiner puis comparer les deux anions obtenus par perte de $\mathrm{H^+}$.

#### Solution

Le $pK_\mathrm A$ de l'acide éthanoïque vaut **environ $4{,}8$**. L'alcool primaire de même squelette est **l'éthanol** $\mathrm{CH_3CH_2OH}$, de $pK_\mathrm A$ voisin de $16$. Dans l'ion éthanoate, les deux formes mésomères équivalentes répartissent la charge entre les deux oxygènes. Dans l'ion éthanolate, la charge est localisée sur un seul oxygène. La stabilisation de la base conjuguée explique l'acidité plus forte de l'acide éthanoïque.

### Q3

> [!INDICATION]
> Repérer sur combien d'atomes d'oxygène non protonés la charge de chaque base conjuguée peut se délocaliser.

#### Solution

La série $\mathrm{ClO^-}$, $\mathrm{ClO_2^-}$, $\mathrm{ClO_3^-}$ comporte respectivement un, deux et trois oxygènes pouvant porter la charge formelle négative dans les formes mésomères usuelles. Les oxygènes supplémentaires ont aussi un effet attracteur. La stabilisation croissante de l'anion facilite la déprotonation.

**Les $pK_\mathrm A$ successifs sont 7,5, 2,0 et −2,7.**

### Q4

> [!INDICATION]
> Isoler le groupe hydroxyle commun aux trois espèces. Utiliser les deux valeurs extrêmes pour estimer la pente.

#### Solution

| Acide | Écriture structurale | $n$ | $p$ |
| --- | --- | ---: | ---: |
| $\mathrm{HClO}$ | $\mathrm{Cl(OH)}$ | 0 | 1 |
| $\mathrm{HClO_2}$ | $\mathrm{Cl(O)(OH)}$ | 1 | 1 |
| $\mathrm{HClO_3}$ | $\mathrm{Cl(O)_2(OH)}$ | 2 | 1 |

La variation moyenne par oxygène non protoné est $(-2{,}7-7{,}5)/2$. La droite passant par les deux points extrêmes donne

$$\boxed{pK_\mathrm A(n)\simeq 7{,}5-5{,}1n}$$

Elle donne $2{,}4$ au point intermédiaire, à comparer avec $2{,}0$.

### Q5

> [!INDICATION]
> Compter les oxygènes de l'acide perchlorique qui ne portent pas de proton, puis prolonger la droite.

#### Solution

Pour $\mathrm{HClO_4}$, la formule $\mathrm{Cl(O)_3(OH)}$ donne $n=3$.

$$pK_\mathrm A(\mathrm{HClO_4})\simeq 7{,}5-3\times 5{,}1$$

$$\boxed{pK_\mathrm A(\mathrm{HClO_4})\simeq -7{,}8}$$

> [!PIEGE]
> L'application numérique utilise une extrapolation sur trois acides. L'arrondi de la pente modifie sensiblement le résultat à $n=3$.

### Q6

> [!INDICATION]
> Les deux acides ont les mêmes $n$ et $p$. Chercher dans les données une propriété qui distingue les deux halogènes.

#### Solution

Le chlore est plus électronégatif que l'iode, avec des électronégativités de $3{,}16$ et $2{,}66$ respectivement. À structure analogue, son effet attracteur plus marqué polarise davantage le groupement O–H et stabilise la base conjuguée. **L'acide chlorique est plus fort que l'acide iodique**, conformément aux $pK_\mathrm A$ respectifs de $-2{,}7$ et $0{,}8$.

**I.B — L’acide borique : un oxoacide un peu spécial**

### Q7

> [!INDICATION]
> Compter les électrons autour du bore après avoir établi trois liaisons B–O.

#### Solution

La structure est **$\mathrm{B(OH)_3}$**, trigonale plane autour de B. Chaque oxygène porte deux doublets non liants. Le bore forme trois liaisons simples et possède une orbitale vacante. Son sextet lui permet d'accepter un doublet électronique.

### Q8

> [!INDICATION]
> Faire intervenir une molécule d'eau comme donneur de doublet. Après coordination au bore, examiner l'acidité de l'eau liée.

#### Solution

L'eau se coordonne au bore par un doublet de l'oxygène. Le ligand eau ainsi activé cède un proton à une autre molécule d'eau. Le bilan est

$$\boxed{\mathrm{B(OH)_3(aq)+2\,H_2O(l)\rightleftharpoons B(OH)_4^-(aq)+H_3O^+(aq)}}$$

> [!METHODE]
> Une acidité de Lewis peut se traduire par un abaissement du pH sans que le soluté fournisse lui-même l'hydrogène du proton libéré. Il faut conserver les atomes et la charge lors de l'écriture du bilan.

## II — Des monoacides aux polyacides : étude détaillée

**II.A — $pK_\mathrm A$ et structure**

### Q9

> [!INDICATION]
> Quitter la solution pour construire un chemin en phase gazeuse. Faire d'abord une rupture homolytique, puis séparer le transfert électronique en deux étapes.

#### Solution

$$\mathrm{HA(aq)+H_2O(l)\rightleftharpoons A^-(aq)+H_3O^+(aq)}$$

Pour les grandeurs de solvatation, $\mathrm{H^+(aq)}$ désigne le proton hydraté avec la convention thermodynamique correspondant à $\mathrm{H_3O^+(aq)}$ et l'eau solvant. Le chemin de Hess est le suivant.

```text
HA(aq) ────────── ΔᵣH°(E1) ─────────────────→ H⁺(aq) + A⁻(aq)
  │                                                 ↑
  │ désolvatation                                   │ solvatation des ions
  ↓                                                 │
HA(g) ── rupture homolytique ──→ H(g) + A·(g) ──→ H⁺(g) + A⁻(g)
                                  ionisation de H et capture de e⁻ par A·
```

$D_{\mathrm{HA}}$ est l'enthalpie molaire de rupture homolytique de H–A en phase gazeuse. $E_\mathrm i(\mathrm H)$ est l'énergie molaire nécessaire à l'ionisation de $\mathrm{H(g)}$. On prend $A_\mathrm E(\mathrm A)$ positive pour une fixation exothermique d'un électron par $\mathrm{A^\bullet(g)}$. La capture contribue donc pour $-A_\mathrm E(\mathrm A)$.

$$\boxed{\Delta_\mathrm r H^\circ(\mathrm{E1})=D_{\mathrm{HA}}+E_\mathrm i(\mathrm H)-A_\mathrm E(\mathrm A)+\Delta_\mathrm S H^\circ(\mathrm{H^+})+\Delta_\mathrm S H^\circ(\mathrm{A^-})-\Delta_\mathrm S H^\circ(\mathrm{HA})}$$

> [!METHODE]
> Dans un cycle de Hess, un changement d'état parcouru en sens inverse apporte l'opposé de son enthalpie. Le bilan de charges permet de vérifier que l'électron produit à l'ionisation est exactement celui consommé lors de la fixation.

### Q10

> [!INDICATION]
> Relier $K_\mathrm{A1}$ à l'enthalpie libre standard. Dans le cycle, repérer la différence de solvatation propre aux deux espèces contenant A.

#### Solution

$$pK_\mathrm{A1}=\frac{\Delta_\mathrm r G^\circ(\mathrm{E1})}{RT\ln 10}$$

$$\Delta_\mathrm r G^\circ(\mathrm{E1})=\Delta_\mathrm r H^\circ(\mathrm{E1})-T\Delta_\mathrm r S^\circ$$

À température et solvant fixés, $E_\mathrm i(\mathrm H)$ et $\Delta_\mathrm S H^\circ(\mathrm{H^+})$ sont indépendants de HA. On suppose que l'écart $\Delta_\mathrm S H^\circ(\mathrm{A^-})-\Delta_\mathrm S H^\circ(\mathrm{HA})$ varie peu au sein de la famille. Le cycle de la Q9 conduit alors à

$$\boxed{pK_\mathrm{A1}=a+b\bigl(D_{\mathrm{HA}}-A_\mathrm E(\mathrm A)-T\Delta_\mathrm r S^\circ\bigr)}$$

$$b=\frac{1}{RT\ln 10}$$

$$a=b\bigl(E_\mathrm i(\mathrm H)+\Delta_\mathrm S H^\circ(\mathrm{H^+})+\Delta_\mathrm S H^\circ(\mathrm{A^-})-\Delta_\mathrm S H^\circ(\mathrm{HA})\bigr)$$

### Q11

> [!INDICATION]
> Comparer les abscisses des deux droites à une même ordonnée. Identifier ce que représente leur écart horizontal.

#### Solution

$$\mathrm{HA(g)\longrightarrow H^+(g)+A^-(g)}$$

À $pK_\mathrm A$ fixé, deux droites parallèles présentent un écart horizontal constant. La droite des enthalpies libres est à gauche de celle des enthalpies, comme on le voit sur la figure 1. Or

$$T\Delta_\mathrm r S^\circ_\mathrm g=\Delta_\mathrm r H^\circ_\mathrm g-\Delta_\mathrm r G^\circ_\mathrm g$$

**À température fixée, l'entropie standard de dissociation gazeuse est approximativement constante et positive pour les oxoacides considérés.**

### Q12

> [!INDICATION]
> Identifier la liaison rompue dans tous les oxoacides étudiés. Regrouper les termes supposés peu variables dans l'ordonnée à l'origine.

#### Solution

La liaison rompue est de type O–H. On assimile $D_{\mathrm{HA}}$ à une même énergie $D_{\mathrm{OH}}$ et on admet que $\Delta_\mathrm r S^\circ$ est à peu près constante en solution. Il vient

$$\boxed{pK_\mathrm{A1}=a'+b'A_\mathrm E(\mathrm A)}$$

$$a'=a+b\bigl(D_{\mathrm{OH}}-T\Delta_\mathrm r S^\circ\bigr)$$

$$b'=-\frac{1}{RT\ln 10}$$

> [!PIEGE]
> Le coefficient de l'affinité électronique est négatif avec la convention de la Q9. Une plus grande énergie libérée à la fixation de l'électron stabilise la base et favorise la dissociation.

**II.B — Utilisation d’un modèle électrostatique simple**

### Q13

> [!INDICATION]
> Retirer successivement les protons de trois groupes OH. Pour le premier anion, dessiner aussi la forme dans laquelle P respecte strictement l'octet.

#### Solution

Les anions successifs sont **$\mathrm{H_2PO_4^-}$, $\mathrm{HPO_4^{2-}}$ et $\mathrm{PO_4^{3-}}$**.

Pour $\mathrm{H_2PO_4^-}$, les formes $(\mathrm{HO})_2\mathrm{P}(=\mathrm O)-\mathrm O^-$ et $(\mathrm{HO})_2\mathrm{P}(-\mathrm O^-)=\mathrm O$ échangent les rôles des **deux oxygènes non protonés**. La forme à quatre liaisons simples $(\mathrm{HO})_2\mathrm{P^+}(-\mathrm O^-)_{2}$ met en évidence la participation de P à la redistribution électronique. Sa charge formelle dans cette forme est positive.

> [!METHODE]
> Les formes mésomères conservent la position des noyaux, y compris celle des hydrogènes. Le compte de la Q14 correspond aux sites retenus par le modèle, qui inclut l'atome central.

### Q14

> [!INDICATION]
> Compter d'abord les oxygènes non protonés de la base conjuguée, puis transposer le rôle du phosphore à X.

#### Solution

Les $n$ oxygènes oxo et l'oxygène déprotoné participent à la délocalisation dans le modèle, ainsi que l'atome central X.

$$\boxed{N=n+2}$$

### Q15

> [!INDICATION]
> Égaler le volume de la sphère conductrice à la somme des volumes des sites qui viennent d'être comptés.

#### Solution

$$\frac{4\pi R_1^3}{3}=(n+2)v$$

$$\boxed{R_1=\left(\frac{3v}{4\pi}\right)^{1/3}(n+2)^{1/3}}$$

### Q16

> [!INDICATION]
> Demander si une énergie de charge positive augmente ou diminue l'énergie libérée lors de la fixation de l'électron. Distinguer l'énergie d'un anion de l'énergie par mole.

#### Solution

Soit $e$ la charge élémentaire. Dans la convention de l'énoncé, l'énergie électrostatique du radical neutre est nulle. Charger le radical augmente son énergie de $W_1$. En rassemblant les autres contributions à l'affinité électronique molaire dans une constante $A_0$, on a

$$A_\mathrm E(\mathrm A)=A_0-N_\mathrm A W_1$$

$$\boxed{W_1=\frac{e^2}{4\pi\varepsilon}\left(\frac{4\pi}{3v}\right)^{1/3}(n+2)^{-1/3}}$$

La relation de la Q12 donne

$$\boxed{pK_\mathrm{A1}=a''+b''W_1}$$

$$\boxed{b''=\frac{N_\mathrm A}{RT\ln 10}}$$

> [!PIEGE]
> $W_1$ est l'énergie d'un anion. Le facteur $N_\mathrm A$ permet de la comparer à une grandeur molaire. Le coefficient numérique de $W_1$ se reprend de l'énoncé.

### Q17

> [!INDICATION]
> Mettre les constantes devant une puissance sans dimension. Classer les points par abscisse avant de prolonger la droite.

#### Solution

$$\boxed{f(n)=(n+2)^{-1/3}}$$

$$\boxed{C=\frac{N_\mathrm A e^2}{4\pi\varepsilon RT\ln 10}\left(\frac{4\pi}{3v}\right)^{1/3}}$$

$$pK_\mathrm{A1}=a''+Cf(n)$$

Dans la figure 2, de gauche à droite, les points sont ceux de $\mathrm{HClO_3}$, $\mathrm{HClO_2}$ et $\mathrm{HClO}$. Pour $\mathrm{HClO_4}$, $f(3)=5^{-1/3}\simeq 0{,}585$. Le prolongement de la droite à cette abscisse donne **$pK_\mathrm A\simeq -5{,}7$**, à la précision du graphique. La Q5 donne une valeur inférieure d'environ deux unités. Les deux extrapolations conduisent à un acide très fort.

> [!METHODE]
> Les deux modèles utilisent les mêmes acides de référence et des abscisses différentes. La différence entre les extrapolations renseigne sur leur sensibilité à la loi choisie.

### Q18

> [!INDICATION]
> Refaire le cycle sur le couple chargé. La capture du dernier électron s'obtient par différence de deux bilans électroniques cumulés.

> [!INDICATION]
> Calculer séparément l'énergie électrostatique de chacun des anions du couple. Vérifier à la fois le rayon et la charge de chacun.

#### Solution

Notons $B_j$ l'anion de charge $-je$ après $j$ déprotonations.

Dans le cycle gazeux, l'homolyse de $B_{k-1}$ donne $\mathrm{H(g)}$ et le radical du squelette de $B_k$ à la charge $-(k-1)e$. L'ionisation de H fournit l'électron qui permet de passer de ce radical à $B_k$.

Sur ce même squelette, on note $A_{\mathrm E,j}$ l'affinité molaire cumulée pour $j$ électrons, comptée comme l'énergie à fournir pour les retirer dans le sens inverse. L'étape de fixation du dernier électron contribue à l'enthalpie de réaction pour $-(A_{\mathrm E,k}-A_{\mathrm E,k-1})$.

En faisant les approximations des Q10 et Q12 sur la solvatation, l'homolyse O–H et l'entropie, on regroupe leurs contributions avec l'ionisation de H dans $\alpha$.

$$\boxed{pK_{\mathrm A k}=\alpha+\beta(A_{\mathrm E,k}-A_{\mathrm E,k-1})}$$

$$\beta=-\frac{1}{RT\ln 10}$$

Pour modéliser le coût électrostatique net, on compare la base $B_k$ à son acide conjugué $B_{k-1}$. Le coût de charge supplémentaire est $W_k-W_{k-1}$ par anion. Il augmente l'enthalpie de dissociation, ce qui revient dans la relation précédente à diminuer l'affinité effective du dernier électron de $N_\mathrm A(W_k-W_{k-1})$. En regroupant les autres contributions dans une constante $D$ pour la série étudiée, il vient

$$pK_{\mathrm A k}=D+\frac{N_\mathrm A}{RT\ln 10}\Delta W_k$$

Après $j$ déprotonations, les $n+j$ oxygènes non protonés et X donnent un rayon $\bigl(3v/(4\pi)\bigr)^{1/3}(n+j+1)^{1/3}$. La charge vaut $-je$. On obtient ainsi

$$W_j=\frac{j^2e^2}{4\pi\varepsilon}\left(\frac{4\pi}{3v}\right)^{1/3}(n+j+1)^{-1/3}$$

$$\boxed{pK_{\mathrm A k}=C\left(\frac{k^2}{\sqrt[3]{n+k+1}}-\frac{(k-1)^2}{\sqrt[3]{n+k}}\right)+D}$$

$C$ a la même expression qu'en Q17, pour un volume atomique $v$ et une permittivité fixés.

> [!METHODE]
> Si l'affinité est donnée sous forme cumulée, une différence isole l'étape élémentaire voulue. Ce calcul doit porter sur le même squelette. Le radical formé en rompant la liaison O–H conserve la charge de l'acide initial mais a déjà perdu son atome d'hydrogène.

### Q19

> [!INDICATION]
> Pour (a) à (c), distinguer la coordonnée électrostatique, qui dépend de $n$ et de $k$, de l'écart vertical entre deux séries.

> [!INDICATION]
> Pour (d) à (f), compter les liaisons O–H susceptibles de rendre compte des points observés. Vérifier le mécanisme de l'acidité avant de choisir une famille de comparaison.

#### Solution

**(a)** Les trois points de l'acide phosphorique sont presque alignés sur la figure 3, avec une pente positive. **Le modèle rend convenablement compte de la succession des trois acidités** de $\mathrm{H_3PO_4}$ dans ces conditions.

**(b)** $\mathrm{S(O)(OH)_2}$, $\mathrm{As(O)(OH)_3}$ et $\mathrm{P(O)(OH)_3}$ ont tous un seul groupe oxo. Pour un même $k$, la contribution géométrique est donc identique dans ce modèle.

Les $pK_\mathrm{A1}$, puis les $pK_\mathrm{A2}$, sont voisins dans le tableau 1. Les termes chimiques effectifs regroupés dans $D$ sont ainsi proches. Les acides phosphorique et arsénique ont également des troisièmes acidités voisines.

**(c)** $\mathrm{S(O)_2(OH)_2}$ a $n=2$. La charge s'étale sur un site supplémentaire par rapport à $\mathrm{S(O)(OH)_2}$ et, à $k$ donné, le coût électrostatique de la déprotonation est plus faible. Cela explique le déplacement vers la gauche. La droite est aussi sensiblement plus basse à abscisse égale. Cet écart traduit un terme $D$ plus faible. L'effet attracteur du second groupe oxo, associé au soufre au degré d'oxydation VI, contribue à la plus grande acidité et demande de tenir compte des contributions chimiques au-delà du seul rayon de charge.

**(d)** Les deux points connus de $\mathrm{H_3PO_3}$ se comportent comme des acidités successives d'un oxoacide à $n=1$. La structure compatible est **$\mathrm{H{-}P(=O)(OH)_2}$**, avec deux oxygènes hydroxyles et un hydrogène directement lié au phosphore. Les deux acidités du tableau proviennent des deux liaisons O–H.

**(e)** La première acidité de $\mathrm{B(OH)_3}$ résulte de la fixation de $\mathrm{OH^-}$ par le bore, ou de l'équilibre équivalent de la Q8. L'anion est tétracoordonné. Le modèle de déprotonations successives d'un même squelette oxoacide **ne convient donc pas**. La dispersion des points et la pente différente de cette série sur la figure 3 concordent avec cette limite.

**(f)** Pour $\mathrm{Si(OH)_4}$, on a $n=0$ et $k=1$. L'abscisse vaut $2^{-1/3}\simeq 0{,}79$. Une estimation empirique consiste à lire, à cette abscisse, la valeur voisine de celle du premier point de l'acide borique.

Les deux acides sont entièrement hydroxylés et leurs atomes centraux ont des électronégativités proches. On peut ainsi proposer **$pK_\mathrm{A1}$ de l'ordre de $9$ à $10$**. La figure donne environ $9{,}2$ pour la référence borique. Le mécanisme distinct mis en évidence en (e) et l'absence de droite propre au silicium limitent ce rapprochement à un ordre de grandeur.

> [!PIEGE]
> Pour le silicium, l'abscisse est déterminée par le comptage. L'ordonnée dépend de la série choisie. Dans le modèle, des oxoacides de même abscisse peuvent avoir des $pK_\mathrm A$ distincts si leur terme chimique diffère.

## III — Les zéolithes : des solides poreux

> [!METHODE]
> La masse d'une maille se déduit de son contenu en atomes. La porosité est une fraction volumique, tandis que le volume poreux spécifique et la surface spécifique sont ramenés à la masse du matériau.

**III.A — Estimation structurale de la surface spécifique de la zéolithe ZSM-5**

### Q20

> [!INDICATION]
> Comparer les longueurs des trois arêtes, puis regarder les angles entre elles.

#### Solution

Selon les données du tableau, les trois angles sont droits et les longueurs $a$, $b$ et $c$ sont différentes. La maille appartient au **système orthorhombique**.

### Q21

> [!INDICATION]
> Convertir d'abord les trois longueurs en nanomètres et calculer le volume du parallélépipède.

#### Solution

$$V_\mathrm{m}=abc$$

$$V_\mathrm{m}\simeq 2{,}009\times 1{,}974\times 1{,}314\ \mathrm{nm^3}$$

$$\boxed{V_\mathrm{m}\simeq 5{,}21\ \mathrm{nm^3}}$$

### Q22

> [!INDICATION]
> Calculer la masse correspondant à une seule maille. Identifier, dans son volume, la part à rapporter à cette masse.

#### Solution

Pour une maille déshydratée de formule $\mathrm{Si_{96}O_{192}}$, la masse vaut

$$m_\mathrm{m}=\frac{96M_\mathrm{Si}+192M_\mathrm{O}}{N_\mathrm{A}}$$

$$m_\mathrm{m}\simeq 9{,}60\times 10^{-21}\ \mathrm{g}$$

Avec la porosité $\phi=0{,}45$, les deux grandeurs recherchées sont

$$\rho=\frac{m_\mathrm{m}}{V_\mathrm{m}}$$

$$v_\mathrm{p}=\frac{\phi V_\mathrm{m}}{m_\mathrm{m}}$$

Comme $1\ \mathrm{nm^3}$ vaut $10^{-21}\ \mathrm{cm^3}$, on obtient

$$\boxed{\rho\simeq 1{,}84\ \mathrm{g\,cm^{-3}}}$$

$$\boxed{v_\mathrm{p}\simeq 0{,}244\ \mathrm{cm^3\,g^{-1}}}$$

> [!PIEGE]
> La masse volumique utilise le volume total de la maille, pores compris. La fraction de 45 % sert au calcul du volume poreux spécifique.

### Q23

> [!INDICATION]
> Former le rapport de l'aire latérale au volume pour un cylindre. Que devient sa longueur dans ce rapport ?

#### Solution

Si $L$ est la somme des longueurs de canal par maille et $d$ le diamètre commun, leur volume total est $\pi d^2L/4$ et leur aire latérale totale est $\pi dL$. Leur rapport permet d'éliminer $L$. La surface spécifique sans croisements est

$$S_0=\frac{4v_\mathrm{p}}{d}$$

$$\boxed{S_0\simeq 1{,}81\times10^3\ \mathrm{m^2\,g^{-1}}}$$

> [!METHODE]
> Quand le rayon est commun à tous les pores cylindriques, le rapport aire sur volume est le même quelle que soit leur longueur. On peut donc traiter la porosité totale sans dénombrer les tronçons.

### Q24

> [!INDICATION]
> Imaginer un trou ouvert dans la paroi d'un canal à chaque fenêtre. Compter les disques de paroi qui disparaissent dans une maille.

#### Solution

À volume poreux fixé, le modèle retranche de l'aire latérale six fenêtres circulaires par maille, deux pour chacun des trois croisements. Chaque fenêtre a une aire $\pi d^2/4$. La surface spécifique corrigée vaut

$$S=S_0-\frac{6\pi d^2}{4m_\mathrm{m}}$$

$$\boxed{S\simeq 1{,}67\times10^3\ \mathrm{m^2\,g^{-1}}}$$

**III.B — Mesure expérimentale de la surface spécifique d'une zéolithe**

### Q25

> [!INDICATION]
> À la température indiquée, identifier le type d'adsorption compatible avec des adsorbats neutres et une monocouche.

#### Solution

L'argon et le diazote s'adsorbent par **interactions de Van der Waals**, notamment les forces de dispersion de London. Il s'agit de **physisorption**. Le quadrupôle permanent de $\mathrm{N_2}$ peut en outre interagir avec le champ électrique non uniforme de la surface.

### Q26

> [!INDICATION]
> Pour deux sphères tangentes, maximiser d'abord l'écart transversal de leurs centres. Vérifier ensuite si trois sphères consécutives peuvent être toutes mutuellement tangentes.

#### Solution

Le diamètre d'un atome d'argon dans le modèle des sphères dures est $d_\mathrm{Ar}=2r_\mathrm{Ar}$, soit $376\ \mathrm{pm}$. Deux centres peuvent être décalés transversalement d'au plus $d-d_\mathrm{Ar}$, soit $164\ \mathrm{pm}$. La distance entre les centres de deux sphères tangentes vaut $d_\mathrm{Ar}$. La projection axiale minimale de cette distance vaut

$$\ell=\sqrt{d_\mathrm{Ar}^2-(d-d_\mathrm{Ar})^2}$$

$$\boxed{\ell\simeq 338\ \mathrm{pm}}$$

Dans une coupe par l'axe, on obtient le zigzag suivant. Les points sont les centres et les traits obliques joignent les sphères en contact.

    Paroi       ─────────────────────────────────
                  ● A                   ● C
                    ╲                 ╱
                      ╲             ╱
                        ● B
    Paroi       ─────────────────────────────────
                   ────────────────────────────→ axe

Cette configuration réalise simultanément la distance axiale minimale pour les paires A–B et B–C. La distance entre A et C est au moins $2\ell$, supérieure à $d_\mathrm{Ar}$. Il y a **deux contacts entre trois atomes**, et la longueur occupée par un atome loin des extrémités est le pas $\ell$.

> [!METHODE]
> Pour montrer qu'un empilement est optimal dans ce modèle, établir une borne sur l'espacement axial de deux centres, puis construire une chaîne qui atteint cette borne à chaque pas.

### Q27

> [!INDICATION]
> Le même nombre d'atomes adsorbés peut être converti en deux aires différentes selon l'aire attribuée à un atome dans le canal ou sur le plan.

#### Solution

L'aire cylindrique par atome est le produit du périmètre et du pas axial.

$$s_\mathrm{cyl}=\pi d\ell$$

$$\boxed{s_\mathrm{cyl}\simeq 0{,}574\ \mathrm{nm^2}}$$

L'empreinte géométrique d'un atome sur un plan est le disque d'aire $\pi r_\mathrm{Ar}^2$, soit $0{,}111\ \mathrm{nm^2}$. Pour une monocouche, on attribue à chaque atome son aire de maille plane en comptant les interstices. Une approximation par pavage carré donne

$$s_\mathrm{plan}=d_\mathrm{Ar}^2$$

$$s_\mathrm{plan}\simeq 0{,}141\ \mathrm{nm^2}$$

Le nombre d'atomes adsorbés par gramme est $S/s_\mathrm{cyl}$ dans le modèle de la Q24. La conversion par l'aire plane donne alors

$$S_\mathrm{mes}=S\frac{s_\mathrm{plan}}{s_\mathrm{cyl}}$$

$$\boxed{S_\mathrm{mes}\simeq 4{,}1\times10^2\ \mathrm{m^2\,g^{-1}}}$$

Cette valeur rejoint $420\pm20\ \mathrm{m^2\,g^{-1}}$. L'estimation dépend de la convention plane. Avec un réseau triangulaire compact, l'aire attribuée par atome serait $\sqrt{3}\,d_\mathrm{Ar}^2/2$ et donnerait environ $360\ \mathrm{m^2\,g^{-1}}$. La seule empreinte circulaire donnerait environ $320\ \mathrm{m^2\,g^{-1}}$.

> [!PIEGE]
> L'empreinte d'une sphère et l'aire qui lui est attribuée dans une monocouche diffèrent par les interstices. La comparaison doit indiquer quelle aire a servi à convertir le nombre d'atomes en surface.

**III.C — Les zéolithes : des tamis moléculaires**

### Q28

> [!INDICATION]
> Dessiner les deux cycles en hexagones réguliers. Chercher la direction longitudinale qui laisse la plus petite largeur transversale.

> [!INDICATION]
> Placer les hydrogènes aromatiques sur des rayons du cycle et ajouter leur rayon covalent au bord de la projection. Examiner aussi les hydrogènes tétraédriques des méthyles.

#### Solution

On assimile le cycle à un hexagone régulier et on utilise les distances de l'annexe. La distance $q$ du centre du cycle aux centres des hydrogènes aromatiques est la somme des longueurs C–C du cycle et C–H. Elle vaut $249\ \mathrm{pm}$. Le rayon $r_\mathrm{H}=37\ \mathrm{pm}$ s'ajoute de chaque côté du profil transversal.

Pour le **para-xylène**, on dirige l'axe du canal suivant la droite joignant les deux méthyles. Dans cette projection, les hydrogènes aromatiques fixent la demi-largeur à $q\cos 30^\circ+r_\mathrm{H}$. Les hydrogènes des méthyles restent à moins d'une longueur C–H de l'axe.

Si l'on incline la direction longitudinale dans le plan du cycle d'un angle $\theta$ entre 0° et 60°, la largeur entre les centres des hydrogènes aromatiques vaut $q(\sin\theta+\sqrt{3}\cos\theta)$, dont le minimum sur cet intervalle est $\sqrt{3}q$. Entre 60° et 90°, la projection de la distance entre les deux carbones des méthyles suffit à dépasser cette largeur. Une inclinaison hors du plan conserve cette borne selon la direction transverse contenue dans le plan aromatique.

$$d_\mathrm{para}=2q\cos 30^\circ+2r_\mathrm{H}$$

$$\boxed{d_\mathrm{para}\simeq 505\ \mathrm{pm}}$$

Pour l'**ortho-xylène**, on peut prendre pour axe la bissectrice des directions des deux liaisons cycle–méthyle, situées à $\pm30^\circ$ de cet axe. Deux hydrogènes aromatiques sont sur la direction à $\pm90^\circ$. Ils donnent une largeur de $2q+2r_\mathrm{H}$.

On peut tourner chaque méthyle de sorte qu'un de ses hydrogènes soit dirigé vers l'intérieur dans le plan du cycle. Les deux autres hydrogènes de ce méthyle ont alors des projections d'environ $209\ \mathrm{pm}$ dans le plan perpendiculairement à l'axe et de $\pm89\ \mathrm{pm}$ hors du plan. Leur distance à l'axe reste inférieure à $q$. Cette orientation fixe une borne supérieure de $572\ \mathrm{pm}$.

Pour encadrer le minimum, soit $\theta$ l'angle entre la bissectrice et la projection de l'axe du canal sur le plan aromatique, ramené par symétrie à l'intervalle de $0^\circ$ à $90^\circ$. Selon la direction transverse du plan, les hydrogènes aromatiques garantissent une extension positive au moins égale à

$$P(\theta)=q\max\bigl(\cos\theta,\sin(150^\circ-\theta)\bigr)$$

L'extension négative est au moins égale à la plus grande des deux valeurs suivantes, la projection aromatique $q\cos\theta$ et l'extension du méthyle le plus excentré. Pour celui-ci, posons $a=140+153+109/3$ en picomètres, distance radiale du plan de ses trois hydrogènes au centre du cycle. Le rayon du triangle qu'ils forment vaut $109\sqrt{8/9}\ \mathrm{pm}$. Quelle que soit la rotation du méthyle, sa projection sur une direction latérale atteint au moins la moitié de ce rayon. En notant cette moitié $b$, on obtient la borne

$$M(\theta)=a\sin(\theta+30^\circ)+b\lvert\cos(\theta+30^\circ)\rvert$$

$$d_\mathrm{ortho}\ \ge\ P(\theta)+\max\bigl(q\cos\theta,M(\theta)\bigr)+2r_\mathrm{H}$$

Sur $[0^\circ,30^\circ]$, le maximum change de terme lorsque $q\cos\theta=M(\theta)$, soit pour $\theta\simeq 8{,}7^\circ$. Sur chacun des intervalles délimités par cet angle, par $30^\circ$ et par $60^\circ$, le membre de droite est concave. La comparaison des valeurs aux bornes donne un minimum proche de $566\ \mathrm{pm}$.

$$566\ \mathrm{pm}\ \lesssim\ d_\mathrm{ortho}$$

$$d_\mathrm{ortho}\ \lesssim\ 572\ \mathrm{pm}$$

**Le diamètre de passage de l'ortho-xylène est donc d'environ $570\ \mathrm{pm}$ dans ce modèle.**

> [!METHODE]
> Pour décider si une molécule franchit une ouverture, un profil orienté fournit une borne supérieure sur le diamètre nécessaire. Prouver qu'elle ne franchit pas une ouverture demande une borne inférieure valable pour toutes les orientations. Ici, les deux bornes sur le diamètre de l'ortho-xylène suffisent pour le tableau de la question suivante.

### Q29

> [!INDICATION]
> Comparer les deux diamètres de passage aux dimensions de chaque fenêtre. Tester si un profil aplati peut entrer dans une ouverture allongée.

#### Solution

| Zéolithe | Passage des xylènes dans le modèle géométrique |
| --- | --- |
| ZSM-5 | Même la petite dimension de $530\ \mathrm{pm}$ laisse passer le para. Comme le profil de l'ortho exige au moins $566\ \mathrm{pm}$, la grande dimension de $560\ \mathrm{pm}$ l'arrête. |
| Chabazite | La fenêtre de $380\ \mathrm{pm}$ exclut les deux isomères. |
| Y | La fenêtre de $740\ \mathrm{pm}$ admet les deux isomères. |
| BETA | Une fenêtre de $770\ \mathrm{pm}$ admet les deux isomères. Si les valeurs $560$ et $770\ \mathrm{pm}$ sont les axes d'une même fenêtre elliptique, l'ortho peut y aligner sa grande largeur sur le grand axe. |

Dans l'orientation par la bissectrice de la Q28, le profil de l'ortho s'inscrit dans un rectangle de largeur $572\ \mathrm{pm}$ et de hauteur $252\ \mathrm{pm}$. Ses coins sont à l'intérieur de l'ellipse de demi-axes $385$ et $280\ \mathrm{pm}$.

$$\left(\frac{286}{385}\right)^2+\left(\frac{126}{280}\right)^2<1$$

**Seule la ZSM-5 assure le tamisage des deux isomères d'après les ouvertures données.**

## IV — Les zéolithes : des acides solides

> [!METHODE]
> La substitution d'un $\mathrm{Si^{4+}}$ par un $\mathrm{Al^{3+}}$ laisse une charge négative dans le réseau. Un proton qui compense cette charge donne au pont Si–O–Al un site acide de Brønsted.

### Q30

> [!INDICATION]
> Isoler dans le schéma de l'ion protoné une molécule neutre très stable. Conserver ensuite les atomes et la charge.

#### Solution

L'ion méthanium de la figure 6 perd une molécule de dihydrogène. Le fragment carboné porte la charge positive.

$$\boxed{\mathrm{CH_5^+ \longrightarrow CH_3^+ + H_2}}$$

### Q31

> [!INDICATION]
> Repérer la liaison formée sur le noyau aromatique et le type de substitution correspondant.

> [!INDICATION]
> Utiliser le site acide pour convertir le groupe hydroxyle du méthanol en bon groupe partant. Identifier la base qui rétablit l'aromaticité.

#### Solution

Avec $\mathrm{AlCl_3/HCl}$, la réaction est une **alkylation de Friedel–Crafts**. Pour la ZSM-5, notons $\mathrm{ZH}$ le pont protoné Si–O(H)–Al et $\mathrm{Z^-}$ son site conjugué.

1. Un doublet de l'oxygène du méthanol fixe le proton du site. La liaison O–H du site se rompt vers l'oxygène du réseau.

$$\mathrm{ZH + CH_3OH \rightleftharpoons Z^- + CH_3OH_2^+}$$

2. Une liaison $\pi$ du toluène attaque le carbone méthylique du méthanol protoné. La liaison C–O se rompt simultanément vers l'oxygène et de l'eau part. Il se forme un **complexe $\sigma$ de Wheland** portant les deux groupes méthyle.

$$\mathrm{C_6H_5CH_3 + CH_3OH_2^+ \longrightarrow [C_6H_5(CH_3)_2]^+ + H_2O}$$

3. Le site $\mathrm{Z^-}$ capte le proton du carbone aromatique qui a formé la nouvelle liaison. Les électrons de la liaison C–H rétablissent l'aromaticité et le site acide est régénéré.

$$\mathrm{[C_6H_5(CH_3)_2]^+ + Z^- \longrightarrow C_6H_4(CH_3)_2 + ZH}$$

> [!PIEGE]
> Le méthyle est transféré par attaque sur le méthanol protoné dans ce mécanisme. L'écriture des flèches couplées évite d'introduire un cation méthyle libre comme intermédiaire.

### Q32

> [!INDICATION]
> Reprendre la comparaison des profils de passage. Distinguer l'isomère qui peut diffuser hors du réseau des isomères dont la formation ou le transport y est gêné.

#### Solution

En position para, les deux groupes méthyle sont opposés et la molécule présente un profil étroit dans sa direction longitudinale. Elle franchit aisément les fenêtres de la ZSM-5. Les autres arrangements des méthyles sont moins favorables au passage et au confinement dans les canaux. Dans le modèle de la Q28, l'ortho-xylène dépasse même la grande dimension de la fenêtre. Cet **effet de sélectivité de forme** enrichit en para-xylène les produits recueillis. La figure 7 donne, avec la ZSM-5, **97 % de para-xylène**, 3 % de méta-xylène et 0 % d'ortho-xylène.

## Seconde partie — Chimie organique

**Le rippertenol**

## V — Étude de la synthèse du rippertenol

> [!METHODE]
> Numérotez le cycle de départ depuis le carbone carbonylé et conservez ces repères pendant les premières transformations. Vous pourrez alors suivre séparément la position des doubles liaisons et le devenir des centres stéréogènes.

### Q33

> [!INDICATION]
> Chercher les carbones tétraédriques portant quatre ligands distincts. Comparer les chemins dans les cycles aux jonctions.

#### Solution

On trouve les carbones 3 et 12, les deux jonctions qui portent un hydrogène représenté en coin plein, les deux jonctions quaternaires méthylées et le carbone méthylé du cycle supérieur droit qui est hors jonction. À chacune de ces positions, les chemins qui partent dans les cycles sont différents. **Le rippertenol possède sept centres stéréogènes.**

> [!PIEGE]
> Un carbone de jonction qui ne porte aucun hydrogène peut être stéréogène. Les deux carbones de la double liaison sont trigonaux.

### Q34

> [!INDICATION]
> Comparer les listes d’atomes des deux branches cycliques au premier rang où elles diffèrent. Repérer ensuite la direction de l’hydrogène implicite.

#### Solution

En C3, le classement CIP est OH, branche vers la jonction quaternaire méthylée à droite, branche vers le méthylène de gauche, puis H. Les deux voisins carbonés présentent respectivement les listes $(\mathrm C,\mathrm C,\mathrm C)$ et $(\mathrm C,\mathrm H,\mathrm H)$. H est à l’arrière et le parcours des trois premiers ligands est antihoraire. **Le centre 3 est $S$.**

En C12, la branche vers la jonction à droite précède celle vers le méthylène à gauche. Leurs listes sont respectivement $(\mathrm C,\mathrm C,\mathrm H)$ et $(\mathrm C,\mathrm H,\mathrm H)$. Viennent ensuite Me puis H. Comme Me est à l’arrière, H est dirigé vers l’observateur. Le parcours apparent est horaire et son inversion donne **12$S$**.

> [!METHODE]
> Procéder par rangs CIP et s’arrêter à la première différence. Lorsque le ligand de priorité 4 est vers l’observateur, inverser le sens lu sur la projection.

### Q35

> [!INDICATION]
> Attribuer l’indice 1 à la cétone et choisir le sens de numérotation qui abaisse l’indice de la double liaison.

#### Solution

La cétone cyclique fixe le carbone carbonylé en position 1. Dans le sens qui minimise l’indice de l’alcène, la double liaison est entre C3 et C4, et le méthyle est en C3. Le composé 2 est la **3-méthylcyclohex-3-én-1-one**.

Dans les questions suivantes, C1 à C6 désignent les positions de ce cycle dans le même sens, Me désigne un méthyle, Ac l’acétyle et TBDPS le tert-butyldiphénylsilyle.

### Q36

> [!INDICATION]
> L’acide peroxycarboxylique transfère un atome d’oxygène à la double liaison. Comparer les deux faces de l’alcène avant de construire les configurations du produit.

#### Solution

**3 est la 3,4-époxy-3-méthylcyclohexan-1-one**, de formule $\mathrm{C_7H_{10}O_2}$. Le transfert concerté forme les deux liaisons C–O du même côté de l’ancienne double liaison. Les deux faces énantiotopiques de 2 sont attaquées aussi facilement en milieu achiral. On obtient **50 % de $(3R,4S)$ et 50 % de $(3S,4R)$**.

Pour représenter l’énantiomère retenu $(3R,4S)$, placer C1 en haut et C2 à C6 dans le sens horaire. Dessiner l’oxygène du pont C3–O–C4 à l’extérieur du cycle avec ses deux liaisons en coins pleins. Le méthyle de C3 et l’hydrogène de C4 sont dirigés vers l’arrière. En C3, l’ordre est O, C4, C2, Me. En C4, l’ordre est O, C3, C5, H.

> [!METHODE]
> Une époxydation concertée conserve la géométrie relative des substituants de l’alcène. L’attaque par les deux faces donne deux énantiomères lorsque le substrat et les conditions réactionnelles sont achiraux et que les faces sont énantiotopiques.

### Q37

> [!INDICATION]
> Repérer quel hydrogène en $\alpha$ de la cétone peut être arraché pour former une double liaison conjuguée et ouvrir l’époxyde. Examiner ensuite le rôle de l’anhydride.

#### Solution

La diisopropyléthylamine arrache un proton en C2. Dans la forme carbonée de l’énolate, le doublet de C2 forme la liaison $\pi$ C2=C3 pendant que la liaison C3–O de l’époxyde se rompt vers O. Cette ouverture éliminante fournit l’énone conjuguée avec un alcoolate toujours lié à C4.

L’alcoolate attaque un carbone carbonylé de l’anhydride éthanoïque. L’intermédiaire tétraédrique se referme en libérant un ion éthanoate. **4 est l’énone C2=C3 portant Me en C3 et OAc en C4.** La liaison C4–O se conserve et la configuration en C4 est retenue.

> [!METHODE]
> La formation d’une énone conjuguée et l’acylation de l’alcoolate entraînent la transformation après la déprotonation. Suivre la liaison C4–O explique la rétention observée.

### Q38

> [!INDICATION]
> Relier la bande large de l’IR à une liaison X–H. Identifier ensuite le fragment de 4 qui se retrouve dans l’éthanoate de méthyle.

#### Solution

**5 est la $(4S)$-4-hydroxy-3-méthylcyclohex-2-én-1-one.** La coupure de l’ester éthanoïque conserve la liaison C4–O, donnant OH en C4 à la place de OAc. La vibration d’élongation O–H explique la bande large vers $3300\,\mathrm{cm^{-1}}$. Le méthanol récupère le groupe acétyle sous forme d’éthanoate de méthyle.

### Q39

> [!INDICATION]
> Situer le carbone électrophile impliqué dans le transfert du groupe acétyle. Chercher quelle espèce nucléophile le carbonate permet de former dans le méthanol.

#### Solution

Le carbonate permet de former une faible quantité de méthanolate. Celui-ci s’additionne sur le carbonyle de l’acétate porté par 4. L’intermédiaire tétraédrique se referme en donnant l’éthanoate de méthyle et l’alcoolate de 5. Le méthanol protone cet alcoolate et régénère un ion méthanolate. **Il s’agit d’une transestérification basocatalysée.**

> [!METHODE]
> Une substitution nucléophile d’acyle s’écrit en deux temps, addition sur le carbone du carbonyle puis élimination du groupe partant lors de sa reformation. Identifier l’alcool produit permet de savoir quelle liaison C–O de l’ester a été coupée.

### Q40

> [!INDICATION]
> Commencer par les intégrations caractéristiques des groupes protecteurs. Parmi les deux signaux de 1 H, comparer l’effet de l’oxygène et celui de la double liaison sur le déplacement chimique.

#### Solution

| $\delta$ approché en ppm | Intégration | Attribution dans 6 |
|---:|---:|---|
| 7,4–7,7 | $4+6$ H | Deux groupes phényle du TBDPS |
| 5,8 | 1 H | H vinylique de C2 |
| 4,3 | 1 H | H de C4 lié au carbone porteur de l’oxygène |
| 2,0–2,5 | 4 H | Ensemble des deux groupes $\mathrm{CH_2}$ du cycle, en C5 et C6 |
| 1,9 | 3 H | Méthyle porté par le carbone alcénique C3 |
| 1,1 | 9 H | Trois méthyles équivalents du tert-butyle |

Les signaux du méthyle sur C3 et du tert-butyle sont proches de singulets. Aucun proton n'est porté par le carbone directement voisin de ces méthyles. Le proton de C4 se couple aux protons de C5. **Les intégrations totalisent les 28 protons de 6.**

> [!PIEGE]
> Le méthyle à 1,9 ppm est directement fixé au carbone de la double liaison. Son déplacement chimique et son intégration le distinguent des trois méthyles du tert-butyle.

### Q41

> [!INDICATION]
> Compter les électrons du système $\pi$ aromatique et déterminer lequel des deux doublets de l’azote est disponible pour se lier à un proton.

#### Solution

Le doublet de l’azote de type pyridine, initialement dépourvu d’hydrogène, est dans le plan du cycle. Il est disponible pour fixer $\mathrm{H^+}$. Le doublet de l’azote de type pyrrole contribue au sextet aromatique. On obtient **l’ion imidazolium $\mathrm{C_3H_5N_2^+}$, portant un hydrogène sur chacun des deux azotes**. Les formes mésomères du cation répartissent la charge entre les deux azotes.

### Q42

> [!INDICATION]
> Identifier le proton acide de l’amine et écrire l’acide conjugué de l’espèce butyle.

#### Solution

Le butyllithium déprotone la liaison N–H de la diisopropylamine. L’équation-bilan est

$$\boxed{\mathrm{(i\!-\!Pr)_2NH}+\mathrm{C_4H_9Li}\longrightarrow\mathrm{(i\!-\!Pr)_2NLi}+\mathrm{C_4H_{10}}}$$

### Q43

> [!INDICATION]
> Un méthyle en doublet est en général voisin d’un seul proton. Chercher la position $\alpha$ où la méthylation peut créer un groupe CH et un stéréocentre.

#### Solution

L’alkylation se fait sur la position $\alpha$ saturée, C6. **7 est la 4-(tert-butyldiphénylsilyloxy)-3,6-diméthylcyclohex-2-én-1-one**, de même configuration que 6 en C4 et sans configuration fixée ici en C6. C6 devient un CH stéréogène et son unique proton scinde le signal du nouveau méthyle en un doublet d’intégration 3 H.

### Q44

> [!INDICATION]
> Écrire les deux formes limites de l’énolate, puis utiliser celle qui fait apparaître le nucléophile carboné.

#### Solution

À basse température, le LDA arrache un proton en C6 et forme l’énolate de lithium. Le déplacement des électrons de la liaison C6–H donne la liaison $\pi$ C6=C1, avec transfert du doublet $\pi$ du carbonyle vers O. Dans une forme mésomère, la charge négative est portée par C6 et le carbonyle est reformé.

C6 attaque le carbone de l’iodométhane par l’arrière tandis que la liaison C–I se rompt. **Cette substitution $\mathrm{S_N2}$ crée la liaison C6–Me et donne 7 avec libération d’iodure.**

> [!METHODE]
> Décomposer une alkylation d’énolate en formation du nucléophile puis formation de la liaison C–C. Le carbone de l’électrophile est celui qui portait le groupe partant.

### Q45

> [!INDICATION]
> Comparer l’efficacité de la déprotonation par chaque base et rechercher une réaction concurrente de l’organolithien avec l’énone.

#### Solution

**NaOH ne permet pas de former quantitativement l’énolate.** En milieu aqueux, l’acide conjugué de $\mathrm{HO^-}$ est l’eau, de $pK_a$ voisin de 16, inférieur à celui du CH en $\alpha$ de la cétone, voisin de 20. L’eau reprotone l’énolate.

**BuLi est assez basique mais trop nucléophile pour remplacer sélectivement le LDA.** Il peut s’additionner sur le carbonyle de 6, puis donner un alcool tertiaire à l’hydrolyse. Le LDA encombré favorise la déprotonation.

### Q46

> [!INDICATION]
> Comparer les deux groupes fonctionnels de B à ceux de 8. Se demander ce qui arriverait à l’aldéhyde s’il subsistait au moment de former la liaison carbone–magnésium.

#### Solution

On protège d’abord le carbonyle du 3-bromopropanal par le propane-1,3-diol en milieu acide catalytique, en éliminant l’eau. Le produit est **le 2-(2-bromoéthyl)-1,3-dioxane**. On le fait ensuite réagir avec le magnésium en solvant éthéré anhydre pour former **8, le bromure de [2-(1,3-dioxan-2-yl)éthyl]magnésium**.

La protection précède la magnésiation. Un organomagnésien formé en présence de l’aldéhyde libre attaquerait le carbonyle électrophile d’une autre molécule de substrat. Les conditions acides de l’acétalisation détruiraient aussi un magnésien déjà formé.

> [!METHODE]
> À chaque étape, confronter le réactif à l’ensemble des fonctions présentes. Un acétal masque l’électrophilie d’un carbonyle et résiste aux conditions basiques de la magnésiation.

### Q47

> [!INDICATION]
> Examiner la réactivité de la liaison C–Mg envers les protons mobiles et envers les composés électrophiles de l’air.

#### Solution

On utilise du magnésium en copeaux dans de l’éther diéthylique ou du THF anhydre, avec une verrerie sèche et sous atmosphère inerte. L’halogénoalcane, dissous dans le solvant sec, est ajouté progressivement au magnésium pour maîtriser l’exothermie et limiter le couplage de type Wurtz entre l’halogénoalcane et le réactif formé.

Écarter l’eau et les solvants protiques, qui convertissent $\mathrm{RMgX}$ en $\mathrm{RH}$, ainsi que $\mathrm{O_2}$ et $\mathrm{CO_2}$, qui réagissent avec l’organomagnésien. Le solvant éthéré aprotique stabilise le magnésium par coordination des doublets de l’oxygène.

### Q48

> [!INDICATION]
> Représenter un montage qui permette une addition contrôlée tout en condensant les vapeurs de solvant. Relier l’amorçage à l’état de surface du magnésium.

#### Solution

```text
                            Sortie de gaz
                                  │
   Ampoule de coulée        Réfrigérant vertical
   RX dans l’éther sec      eau en bas, sortie en haut
                  │               │
                  │               │       Arrivée de gaz inerte
                   ╲              │              ╱
                    ╲ ┌───────────┴─────────────╱┐
                      │   Ballon à trois cols    │
                      │ Mg, éther sec et barreau  │
                      └───────────────────────────┘
                           Agitation magnétique
```

Au démarrage, on introduit une petite portion de solution de RX avant de poursuivre l’addition. Si nécessaire, on peut **ajouter un cristal de diiode** pour activer le magnésium ou **gratter quelques copeaux sous le solvant sec** pour découvrir une surface métallique fraîche.

### Q49

> [!INDICATION]
> Identifier le site $\beta$ de l’énone et comparer les conséquences d’une addition 1,2 ou 1,4 sur les deux bandes de l’IR.

#### Solution

Le réactif 8, en présence de cuivre(I), transfère le groupe 2-(1,3-dioxan-2-yl)éthyle au carbone $\beta$ C3 de l’énone 7. L’addition 1,4 donne un énolate, que le traitement aqueux protonne. **9 a un cycle cyclohexanone saturé portant en C3 un méthyle et le groupe 2-(1,3-dioxan-2-yl)éthyle, en C4 OTBDPS et en C6 un méthyle.** Le bras latéral se lit C3–$\mathrm{CH_2}$–$\mathrm{CH_2}$–CH, ce dernier carbone appartenant à l’acétal cyclique. Dans le diastéréoisomère qui conduit à 10, ce bras est opposé à OTBDPS car le méthyle de C3 et OTBDPS sont du même côté dans 10. La configuration en C6 reste indéterminée ici.

La disparition de la bande à $1591\,\mathrm{cm^{-1}}$ correspond à la consommation de l’alcène C2=C3. La bande à $1711\,\mathrm{cm^{-1}}$ atteste la conservation de la cétone, devenue non conjuguée. La structure de 9 correspond à $\mathrm{C_{30}H_{42}O_4Si}$.

> [!PIEGE]
> Une addition 1,2 produirait un alcool et laisserait subsister une double liaison C=C. La conservation d’une bande carbonyle et la disparition de la bande alcénique discriminent ici les deux mécanismes.

### Q50

> [!INDICATION]
> Assimiler l’élongation de la liaison C=O à un oscillateur harmonique. Comparer les deux carbonyles par leurs formes mésomères.

#### Solution

Le nombre d’onde d’élongation d’une liaison, modélisée comme un ressort de constante de raideur $k$ entre deux masses de masse réduite $\mu$, s’écrit

$$\bar{\nu}=\frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}$$

Le carbonyle de **7** est conjugué avec la double liaison C2=C3. Une forme mésomère de l’énone donne un caractère de liaison simple à C–O. Dans **9**, la double liaison a disparu et la liaison C=O est plus raide. À masse réduite comparable, **son nombre d’onde augmente**, de $1678$ à $1711\ \mathrm{cm^{-1}}$.

> [!METHODE]
> Avec ce modèle, le rapport des constantes de force est le carré du rapport des nombres d’onde. Le déplacement observé correspond ici à une augmentation d’environ 4 % de la raideur effective.

### Q51

> [!INDICATION]
> Identifier l’intermédiaire issu de l’addition conjuguée, puis examiner la stabilité de la fonction qui protège l’aldéhyde.

#### Solution

L’addition 1,4 produit un **énolate**, que le traitement aqueux par $\mathrm{NH_4Cl}$ protone pour restituer la cétone. Il détruit également l’excès éventuel d’organométallique. **Un traitement usuel par HCl aqueux est à éviter**, car il peut hydrolyser l’acétal de **9**. Le chlorure d’ammonium fournit une acidité plus modérée, compatible avec ce groupe protecteur.

### Q52

> [!INDICATION]
> Identifier la fonction correspondant au proton à 9 ppm et retrouver son précurseur protégé dans **9**.

#### Solution

Le signal à $9\ \mathrm{ppm}$ est celui d’un **proton aldéhydique**. L’acétal cyclique de la chaîne latérale de **9** est hydrolysé. **A conserve le cycle de la cyclohexanone de 9 et porte en C3 la chaîne –CH₂–CH₂–CHO**, à la place de la chaîne acétalisée. On note $X$ le carbone de l’aldéhyde, $Y$ le méthylène voisin de $X$ et $Z$ le méthylène lié à C3. Le groupe OTBDPS reste en C4.

> [!METHODE]
> Lors de la déprotection d’un acétal, le carbone lié aux deux oxygènes demeure le même. La présence d’un H sur ce carbone permet d’identifier le carbonyle libéré comme un aldéhyde.

### Q53

> [!INDICATION]
> Après protonation d’un oxygène de l’acétal, identifier l’intermédiaire stabilisé par le second oxygène. Déterminer ensuite quel réactif peut le piéger.

#### Solution

Un oxygène du 1,3-dioxane est protoné. La rupture de sa liaison avec $X$ ouvre le cycle et donne un **ion oxocarbénium**, stabilisé par le doublet de l’autre oxygène. L’eau attaque $X$ et une déprotonation donne l’hémiacétal. On protone ensuite l’oxygène de la fonction alcoxy de l’hémiacétal. Sa liaison avec $X$ se rompt tandis que l’oxygène du groupe OH reforme le carbonyle. La dernière déprotonation donne **l’aldéhyde A et le propane-1,3-diol**, avec régénération du catalyseur acide.

### Q54

> [!INDICATION]
> Repérer les deux positions énolisables de la cétone de **A**. Pour chacune, compter les atomes du cycle résultant de l’attaque intramoléculaire sur l’aldéhyde.

> [!INDICATION]
> Après formation de l’alcool, comparer les produits obtenus en éliminant de part et d’autre du carbone qui porte OH.

#### Solution

L’énol de **A** formé du côté C2 attaque l’aldéhyde protoné sur $X$. La nouvelle liaison C2–$X$ ferme **un cycle à cinq chaînons**, C2–C3–$Z$–$Y$–$X$. Le carbonyle est reformé en C1 et le groupe OH se trouve sur $X$. Une attaque par l’autre position énolisable, C6, fermerait un cycle à sept chaînons.

L’OH sur $X$ est protoné, puis part sous forme d’eau. La perte du proton lié à C2 fournit **10, dans lequel C2=$X$ est conjuguée avec C1=O**. Un départ du proton de $Y$ donnerait une double liaison isolée. La conjugaison explique la régiosélectivité de la déshydratation.

> [!METHODE]
> Dans une aldolisation intramoléculaire, compter le carbone du nucléophile et le carbone du carbonyle parmi les atomes du nouveau cycle. Chercher ensuite l’énone qui peut résulter de la crotonisation.

### Q55

> [!INDICATION]
> Repérer le carbone de **10** qui peut devenir nucléophile après énolisation. Identifier le carbone électrophile qui porte le groupe partant de la 4-chlorobutan-2-one.

> [!INDICATION]
> Comparer les deux faces de l’énol en tenant compte des substituants déjà portés par la bicyclette.

#### Solution

Le composé **11** possède le squelette de **10** et porte en C6, en plus du méthyle déjà présent, **la chaîne –CH₂–CH₂–C(=O)–CH₃**. Pour la suite, on note $L_1$ et $L_2$ les deux méthylènes, $K$ le carbone du carbonyle de cette chaîne et $M$ le carbone de son méthyle terminal.

L’acide para-toluènesulfonique catalyse l’énolisation. La protonation de l’oxygène carbonylé, suivie du prélèvement d’un proton en C6, donne l’énol C1(OH)=C6. Dans un mécanisme de substitution, le carbone C6 de l’énol attaque le carbone primaire porteur de Cl de la 4-chlorobutan-2-one. Le départ de l’ion chlorure et la reformation du carbonyle donnent la cétone protonée, qui restitue le proton.

Le méthyle de C3 et le groupe OTBDPS de C4 encombrent une même face. L’approche par la face opposée de l’énol conduit au diastéréoisomère où **la nouvelle chaîne est du côté opposé à OTBDPS et le méthyle de C6 est du même côté que lui**, comme l’indique sa configuration conservée dans **13**.

### Q56

> [!INDICATION]
> Pour fermer le troisième cycle, relier le site énolisable de la chaîne pendante à un carbonyle. Compter les chaînons.

#### Solution

**12** s’obtient en ajoutant la liaison $M$–C1 dans **11**. Le nouveau cycle à six chaînons suit le trajet C1–C6–L₁–L₂–K–M–C1. C1, anciennement carbonylé, porte **l’alcool tertiaire**, et $K$ reste carbonylé. La double liaison C2=$X$ et les configurations établies en C3, C4 et C6 sont conservées. C1 devient un centre stéréogène transitoire dans **12**. La formation de **13** rend ce carbone trigonal.

### Q57

> [!INDICATION]
> Déterminer de quel côté de la cétone latérale former l’énolate pour obtenir une fermeture à six chaînons.

#### Solution

Le tert-butanolate arrache un proton du méthyle $M$, en $\alpha$ du carbonyle latéral $K$. Le carbone $M$ de l’énolate attaque le carbonyle C1 de la cétone cyclique. La liaison $M$–C1 se forme et l’oxygène de C1 porte la charge négative. La protonation de cet alcoolate fournit **12 par aldolisation intramoléculaire**. Une attaque à partir de l’autre site énolisable de la cétone latérale, $L_2$, formerait un cycle à quatre chaînons.

> [!PIEGE]
> Le carbonyle qui a fourni l’énolate se retrouve dans l’aldol. Le carbonyle qui a reçu l’attaque devient l’alcool.

### Q58

> [!INDICATION]
> Utiliser l’indication sur la perte de HCl pour déterminer quel H est arraché au chlorure de méthanesulfonyle. Repérer le site électrophile de l’intermédiaire obtenu.

#### Solution

La triéthylamine arrache un proton au méthyle de MsCl. L’élimination de chlorure forme le **sulfène** $\mathrm{CH_2{=}S(=O)_2}$ et le chlorure de triéthylammonium. L’oxygène de l’alcool attaque le soufre du sulfène et les électrons $\pi$ de C=S se déplacent vers le carbone. Dans le zwitterion obtenu, le transfert du proton porté par l’oxygène vers le carbone donne **le mésylate $\mathrm{R{-}O{-}S(=O)_2{-}Me}$**.

### Q59

> [!INDICATION]
> Comparer les anions qui seraient libérés lors de la rupture de la liaison carbone–oxygène.

#### Solution

La mésylation permet le départ de l’ion **méthanesulfonate $\mathrm{CH_3SO_3^-}$**. Sa charge est délocalisée sur trois oxygènes. C’est la base conjuguée d’un acide fort, l’acide méthanesulfonique. Il part donc plus facilement que l’ion hydroxyde, base plus forte.

### Q60

> [!INDICATION]
> Repérer les carbones qui sont directement liés à C1. Parmi eux, chercher celui qui peut porter le proton à éliminer.

#### Solution

MsCl transforme l’alcool en C1 en **mésylate** en présence de triéthylamine. La triéthylamine en excès arrache ensuite un H porté par $M$, avec départ du mésylate. Les deux autres carbones voisins de C1, C2 et C6, sont dépourvus d’hydrogène. **13 possède donc la nouvelle double liaison C1=$M$**. Celle-ci est conjuguée avec le carbonyle en $K$ et avec C2=$X$.

### Q61

> [!INDICATION]
> Examiner si l’arrachement du proton et la rupture de la liaison au groupe partant peuvent être concertés. En déduire les espèces présentes dans l’état de transition.

#### Solution

L’élimination est **E2**. La triéthylamine arrache le proton de $M$ en même temps que la liaison C1–O se rompt et que la liaison $\pi$ se forme. La disposition privilégiée est antipériplanaire entre la liaison C–H rompue et la liaison C–O rompue.

```text
Énergie potentielle
      ↑
      │                 ‡
      │                / \
      │               /   \
      │  réactifs ___/     \___ produits
      └──────────────────────────────→ coordonnée réactionnelle
```

L’unique maximum représente l’état de transition. En notant $[\mathrm{Ms\text{-}12}]$ la concentration du mésylate de **12** et $[\mathrm{Et_3N}]$ celle de la base, on obtient

$$\boxed{v=k[\mathrm{Ms\text{-}12}][\mathrm{Et_3N}]}$$

L’ordre est **un pour chaque réactif et deux au total**. Cette loi porte sur l’élimination une fois le mésylate formé.

> [!PIEGE]
> Un excès de base peut rendre sa concentration presque constante et donner un ordre apparent égal à un. L’étape élémentaire fait intervenir les deux réactifs.

### Q62

> [!INDICATION]
> Rappeler quels effets électroniques favorisent une réaction de Diels–Alder en demande normale.

#### Solution

La règle électronique d’Alder prévoit qu’en demande normale, la réaction est favorisée entre **un diène riche en électrons et un diénophile pauvre en électrons**. Des substituants donneurs sur le diène et des substituants attracteurs sur le diénophile réduisent l’écart entre les deux orbitales frontières qui interagissent. La règle stéréochimique d’Alder prévoit par ailleurs souvent une préférence cinétique pour l’approche endo quand le diénophile porte un substituant $\pi$-accepteur.

### Q63

> [!INDICATION]
> Compter les électrons $\pi$ en tenant compte du doublet méthoxy dans **16**. Vérifier le signe conventionnel de $\beta$ avant de remplir les niveaux.

#### Solution

Dans la convention de Hückel, $\beta<0$. Les énergies données sont donc rangées par ordre croissant de $E_1$ à $E_5$ pour **15**, et de $E_1$ à $E_3$ pour **16**. Le système conjugué de **15** contient six électrons $\pi$, deux par double liaison. Celui de **16** en contient quatre, deux de la double liaison et deux du doublet du méthoxy. Les quatre premiers niveaux de **15** suffisent pour déterminer ses orbitales frontières.

| Modèle | Orbitale haute occupée (HO) | Orbitale basse vacante (BV) |
| --- | --- | --- |
| **15**, diène | $\psi_3$ | $\psi_4$ |
| **16**, diénophile | $\psi_2$ | $\psi_3$ |

> [!METHODE]
> Les numéros des orbitales indiquent ici le classement énergétique parce que $\beta$ est négatif. Pour trouver la HO, remplir ensuite par paires, du bas vers le haut.

### Q64

> [!INDICATION]
> Repérer les deux extrémités réactives du diène et celles du diénophile. Dans l’interaction de plus petit écart énergétique, comparer les valeurs absolues des coefficients terminaux.

#### Solution

L’interaction de plus faible écart énergétique est **HO de 16 avec BV de 15** (Q65). Aux extrémités C1 et C4 de **15**, les coefficients de la BV ont pour modules $0{,}55$ et $0{,}26$. Aux carbones C1 et C2 de **16**, les modules des coefficients de la HO sont $0{,}73$ et $0{,}61$. Les signes sont compatibles avec un recouvrement liant simultané aux deux extrémités. À géométrie de recouvrement comparable, on associe le plus fort coefficient avec le plus fort coefficient. La somme des produits des modules est d’environ $0{,}560$ pour ce couplage, contre $0{,}525$ pour l’autre.

La préférence prévue est donc **C1 de 15 avec C1 de 16 et C4 de 15 avec C2 de 16**. Dans **14**, le carbone du diénophile lié à deux oxygènes se trouve effectivement à l’extrémité du diène du côté du carbonyle. Le petit écart fournit une justification qualitative de l’orientation observée.

> [!PIEGE]
> Pour un recouvrement simultané, vérifier les phases. Le module des coefficients sert ensuite à comparer deux orientations dont les recouvrements sont permis.

### Q65

> [!INDICATION]
> Calculer les écarts HO–BV pour l’interaction dans chaque sens. Identifier lequel correspond au diénophile donneur.

#### Solution

En demande normale, l’écart énergétique entre la HO du diène **15** et la BV du diénophile **16** est

$$\Delta E_{\mathrm{normale}}=E_3^{(16)}-E_3^{(15)}$$

$$\Delta E_{\mathrm{normale}}=1{,}78|\beta|$$

Pour l’autre interaction, l’écart est

$$\Delta E_{\mathrm{inverse}}=E_4^{(15)}-E_2^{(16)}$$

$$\Delta E_{\mathrm{inverse}}=1{,}08|\beta|$$

**L’interaction dominante associe la HO du diénophile et la BV du diène.** Les substituants alcoxy enrichissent le diénophile et la conjugaison au carbonyle appauvrit le diène. C’est une Diels–Alder **à demande électronique inverse**.

### Q66

> [!INDICATION]
> Localiser les groupes encombrants sur le squelette de **13**. Suivre ensuite les substituants des extrémités du diène pendant la fermeture suprafaciale.

#### Solution

Dans **13**, la conformation $s$-cis est imposée par la géométrie du squelette. Les deux Me portés par les jonctions et le groupe OTBDPS occupent la face représentée par les coins pleins. **Le diénophile approche par la face opposée**, en présentant son carbone lié à deux oxygènes du côté de l’extrémité du diène voisine du carbonyle, comme en Q64.

La fermeture est suprafaciale sur les deux partenaires. Elle laisse les deux H des extrémités du diène **cis** dans **14**. Une orientation du diénophile avec son Me vers l’extérieur de l’assemblage donne ce Me du même côté que ces deux H, comme sur la figure 17. Cette orientation limite les contacts avec le squelette du diène.

> [!METHODE]
> La face d’approche fixe les configurations aux deux extrémités du diène. L’orientation du diénophile sur cette face fixe celle de son carbone porteur de Me.

### Q67

> [!INDICATION]
> Former une liaison entre le phosphore et le carbone de l’iodométhane, puis repérer le proton dont l’arrachement donne un carbanion stabilisé.

#### Solution

La triphénylphosphine attaque l’iodométhane par $\mathrm{S_N2}$ et donne l’iodure de méthyltriphénylphosphonium.

$$\mathrm{Ph_3P}+\mathrm{CH_3I}\longrightarrow \mathrm{[Ph_3P{-}CH_3]^+I^-}$$

Une base forte, par exemple le $n$-butyllithium en milieu anhydre, déprotone le méthyle lié au phosphore.

$$\mathrm{[Ph_3P{-}CH_3]^+I^-}+\mathrm{C_4H_9Li}\longrightarrow \mathrm{Ph_3P{=}CH_2}+\mathrm{C_4H_{10}}+\mathrm{LiI}$$

On obtient **le méthylènetriphénylphosphorane**, un ylure de phosphore.

### Q68

> [!INDICATION]
> Appliquer la transformation de Wittig à la fonction carbonyle libre de **14**.

#### Solution

Dans **17**, le carbonyle libre de **14**, porté par $K$, est remplacé par **le méthylène exocyclique $K{=}\mathrm{CH_2}$**. L’acétal spirocyclique, la double liaison interne C1=C2 et le groupe OTBDPS sont conservés, ainsi que les configurations représentées dans **14**.

### Q69

> [!INDICATION]
> Identifier le carbone protégé par deux oxygènes dans **17**. Déterminer la fonction libérée au terme de l’hydrolyse.

#### Solution

L’hydrolyse acide de l’acétal spirocyclique libère le propane-1,3-diol. Dans **18**, **le carbone de jonction de l’ancien 1,3-dioxane porte désormais un carbonyle**. Comme il est lié à deux carbones du squelette polycyclique, la fonction libérée est une cétone. Le méthylène exocyclique en $K$, la liaison C1=C2 et l’éther silylé sont conservés.

### Q70

> [!INDICATION]
> Comparer les deux doubles liaisons de **18** et identifier celle qui correspond au nouveau méthyle de **19**.

#### Solution

Le passage de **18** à **19** demande **l’hydrogénation du méthylène exocyclique sur $K$**. On peut proposer du dihydrogène à faible pression avec un catalyseur tel que $\mathrm{RhCl(PPh_3)_3}$, à température ambiante, en suivant la monohydrogénation. La double liaison exocyclique, moins encombrée, est la plus accessible au catalyseur. La double liaison interne tétrasubstituée et le carbonyle doivent être conservés.

L’isomère **19** représenté correspond à l’apport de H sur $K$ du côté du H porté par $M$. Le nouveau méthyle se retrouve donc du côté opposé. Si plusieurs diastéréoisomères sont formés, on isole celui qui porte cette configuration.

> [!METHODE]
> Distinguer la chimiosélectivité, qui préserve la cétone, la sélection de la double liaison à réduire, et la diastéréosélectivité au nouveau centre K.

## Bilan

- **Oxoacides.** Dessiner les bases conjuguées avant de comparer les acidités. Refaire le cycle des Q9–Q12 en fixant le signe de l'affinité électronique. Dans le modèle des Q16–Q19, convertir les énergies en unités molaires et distinguer l'effet du rayon de l'ordonnée à l'origine.
- **Zéolithes.** Établir les rapports aire sur volume et masse sur volume avant les conversions d'unités. La Q27 montre comment la convention de monocouche modifie la mesure. Dans les Q28–Q32, une orientation admissible et une borne sur la largeur permettent de relier la diffusion à la sélectivité de forme.
- **Synthèse.** Suivre les liaisons qui se conservent au cours d'une protection ou d'une déprotection. Pour les additions et aldolisations, marquer les sites nucléophile et électrophile, puis compter les atomes du cycle que chaque choix fermerait. En Diels–Alder, évaluer les écarts énergétiques avant de comparer les phases et les coefficients terminaux. Traiter ensuite le choix de la face d'approche.
