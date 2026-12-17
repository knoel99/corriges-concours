# CCINP PC — Chimie 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2018 (PCCH007, jeudi 3 mai, 14 h – 18 h, 4 h, **calculatrices autorisées**). Deux problèmes indépendants, **51 questions** au total.

- **Problème 1 — Le monoxyde de carbone (Q1–Q25)**. Partie I « Toxicité » : structure électronique et moléculaire de CO (Lewis, mésomérie, O.M.), interaction Fe(II)–CO (VSEPR, recouvrements d'O.A. d, donation/rétro-donation), puis calcul de la dose létale dans une pièce (gaz parfaits, ppm). Partie II « Synthèse industrielle » : équilibre de Boudouard (variance, thermochimie, affinité chimique, déplacements d'équilibre), procédé de purification CoSorb (électrochimie, exothermicité) et comparaison PSA. Partie III « Phosgène » : cinétique formelle, détermination des ordres partiels.
- **Problème 2 — (+)-Lupinine et (–)-épiquinamide (Q26–Q51)**. Chimie organique de synthèse asymétrique (Breit–Mann 2010) : auxiliaire chiral, aldolisation d'Evans, protection de diol, SN2, hydroformylation, amide de Weinreb, organomagnésien (rendement), oxydation du soufre, élimination de sulfoxyde, cyclisation ; spectroscopies IR et RMN 1H.

**Difficulté et gestion du temps** : 4 h pour 51 questions (~4–5 min/question en moyenne). Questions rapides à ne pas manquer : Q1–Q2, Q6, Q11–Q12, Q16, Q22, Q26–Q28, Q38–Q39, Q44, Q47. Les questions de calcul (Q13, Q16, Q44) rapportent vite. Les mécanismes (Q31, Q46, Q49, Q50) se préparent au brouillon.

**Limite de la source** : extraction texte sans OCR ; schémas 1–6, documents 1, 3, 8, 11–13, spectres et données cinétiques en images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Problème 1 — Le monoxyde de carbone

**Partie I — Toxicité du monoxyde de carbone (Q1–Q10).** Cette partie passe de la structure de Lewis de CO à son diagramme d'O.M., puis à la liaison avec le fer de l'hémoglobine. **Rappels de cours** : règle de l'octet et charges formelles ; pour un diatomique hétéronucléaire, seules les O.A. de même symétrie (σ avec σ selon l'axe z, π avec π) se combinent, liant/antiliant ; V.S.E.P.R. : une liaison multiple compte pour un seul domaine ; un recouvrement est non nul si les lobes se superposent avec le bon signe (axial = σ, latéral = π).

### Q1
> [!INDICATION]
> Écrire la configuration électronique de C (Z = 6) et O (Z = 8) ; la couche de valence est la couche n = 2.

> [!INDICATION]
> Les électrons de valence sont ceux de la couche externe (2s, 2p) : combien pour chaque atome, au total pour la molécule CO ?

#### Solution
Carbone ($Z = 6$) : $1s^2\,2s^2\,2p^2$, soit **$2s^2\,2p^2$ sur la couche de valence** (4 électrons de valence).

Oxygène ($Z = 8$) : $1s^2\,2s^2\,2p^4$, soit **$2s^2\,2p^4$ sur la couche de valence** (6 électrons de valence).

### Q2
> [!INDICATION]
> CO a 10 électrons de valence : écrire les structures de Lewis (octet respecté) possibles, avec leurs charges formelles.

> [!INDICATION]
> Comparer la longueur mesurée (113 pm) aux longueurs C–O, C=O, C≡O de la table des données : quelle forme est prédominante ?

#### Solution
Deux formules mésomères (10 électrons de valence) :

- forme I, à liaison triple : $:\!\overset{-}{\mathrm{C}}\equiv\overset{+}{\mathrm{O}}\!:$ (un doublet non liant sur chaque atome ; charges formelles $-1$ sur C et $+1$ sur O) ;
- forme II, à liaison double : $\mathrm{C}=\mathrm{O}$ avec un doublet non liant sur C (sextet) et deux doublets sur O (forme neutre).

La longueur mesurée $d = 113$ pm est très proche de la liaison triple C≡O (112 pm) et très inférieure à C=O (122 pm) et C–O (143 pm) :

$$\boxed{d(\mathrm{CO}) = 113\ \mathrm{pm} \approx d(\mathrm{C{\equiv}O})\ \Rightarrow\ \text{forme I prédominante, indice de liaison} \approx 3}$$

> [!PIEGE]
> Ne pas conclure « liaison double » : 113 pm est à 1 pm de la triple, à 9 pm de la double.

### Q3
> [!INDICATION]
> Combiner les O.A. de valence deux à deux : 2s+2s et 2pz+2pz (axe $z$) donnent des O.M. σ ; 2px+2px et 2py+2py donnent des O.M. π dégénérées deux à deux.

> [!INDICATION]
> Placer les 10 électrons de valence dans les 8 O.M. ; repérer la H.O. et la B.V. et calculer l'indice de liaison.

#### Solution
Construction (document 1, image) : avec le mélange s–p, le diagramme d'énergie (8 O.M.) est :

```text
E ↑
  |           4σ*  (σ*2pz)                          antiliant
  |  x x      2π*  (π*x, π*y), dégénérées   ← B.V.   antiliant
  |   x       3σ   (paire libre sur C, selon z) ← H.O.
  |  x x      1π   (πx, πy), dégénérées            liant
  |           2σ   (σ*2s, caractère C)             non liant
  |           1σ   (σ2s)                            liant
  |
  C : 2s 2px 2py 2pz          O : 2s 2px 2py 2pz
```

Les 10 électrons de valence remplissent $1\sigma^2\,2\sigma^2\,1\pi^4\,3\sigma^2$ :

$$\boxed{\text{H.O.} = 3\sigma\ (\text{paire libre sur C}),\quad \text{B.V.} = 2\pi^{*},\quad \text{indice de liaison} = \frac{8-2}{2} = 3}$$

> [!METHODE]
> Diatomique hétéronucléaire : seules les O.A. de même symétrie se combinent ; les O.M. liantes sont plutôt sur l'atome le plus électronégatif (O), les antiliantes plutôt sur C.

### Q4
> [!INDICATION]
> La forme mésomère majoritaire (Q2) a une liaison triple et une paire libre sur quel atome ? La théorie des O.M. (Q3) donne quel indice de liaison et quelle H.O. ?

> [!INDICATION]
> Comparer point par point : indice de liaison (3 ?), paire libre sur C (H.O. 3σ ?) et charge formelle négative sur C.

#### Solution
Oui. La formule mésomère la plus représentative, $^{-}\mathrm{:C{\equiv}O:}^{+}$, accorde une liaison triple et une paire libre sur le carbone : c'est exactement ce que donne la théorie des O.M. (indice de liaison 3 ; H.O. = O.M. $\sigma$ localisée sur C, portant la paire libre, et charge formelle négative sur C). Les deux descriptions sont en accord.

### Q5
> [!INDICATION]
> Représenter la H.O. (3σ) et la B.V. (2π*) trouvées en Q3 : la première est un lobe selon z, la seconde des lobes dans les plans (x,z) et (y,z).

#### Solution
- **H.O.** = $3\sigma$ : un lobe (paire libre) porté par l'atome de carbone, dirigé selon l'axe $(Oz)$ à l'opposé de O :

```text
   (lobe)── C ≡ O        la paire libre est sur C, le long de z
```

- **B.V.** = $2\pi^{*}$ : deux O.M. dégénérées, à quatre lobes chacune, situées dans les plans $(x,z)$ et $(y,z)$ (un plan nodal contenant l'axe $z$).

### Q6
> [!INDICATION]
> Compter les domaines autour de l'atome du ligand directement lié au fer (2 liaisons + doublets non liants ; une liaison multiple compte pour un domaine) : modèle V.S.E.P.R. de O2 lié par O, puis de CO lié par C.

#### Solution
- Complexe hémoglobine–O2 : l'atome d'oxygène lié au fer porte **2 liaisons** (Fe–O et O–O) et **2 doublets non liants** → $AX_2E_2$ → géométrie **coudée**, angle valenciel proche de $109{,}5°$ (légèrement inférieur).
- Complexe hémoglobine–CO : l'atome de carbone lié au fer porte **2 liaisons** (Fe–C et C≡O, qui compte pour un seul domaine) et **1 doublet non liant** → $AX_2E_1$ → géométrie **linéaire** :

$$\boxed{\text{Fe–C–O linéaire, angle } = 180°\ ;\quad \text{Fe–O–O coudé, angle} \approx 109{,}5°}$$

> [!PIEGE]
> La liaison triple C≡O compte pour UN domaine V.S.E.P.R., pas trois.

### Q7
> [!INDICATION]
> Qui de CO ou O2 est le meilleur π-accepteur (B.V. π* la plus basse) ? Penser à l'isoélectronicité de CN⁻ et CO.

> [!INDICATION]
> Plus la rétro-donation métal → ligand est forte, plus la liaison métal–ligand est forte : comparer les B.V. π* de CO, O2 et CN⁻.

#### Solution
L'interaction **Fe(II)–CO est a priori la plus forte** : CO possède une B.V. $\pi^{*}$ basse (rétro-donation efficace), c'est un excellent ligand σ-donneur/π-accepteur, plus fort que O2 (mauvais accepteur π). L'ion cyanure CN⁻ est **isoélectronique de CO** (même H.O. σ, même B.V. π*) : il se fixe sur le fer (II) comme CO, déplace le dioxygène et bloque l'oxygénation du sang → toxicité de CN⁻.

### Q8
> [!INDICATION]
> Écrire la configuration de Fe²⁺ ([Ar]3d⁶). CO approche selon (Oz) par C : quelles O.A. d ont un lobe selon z (recouvrement axial avec la H.O. σ) ? Lesquelles ont des lobes dans les plans (x,z)/(y,z) (recouvrement latéral avec la B.V. π*) ?

#### Solution
Fer ($Z = 26$) : $[\mathrm{Ar}]\,3d^6\,4s^2$, donc **$\mathrm{Fe^{2+}} : [\mathrm{Ar}]\,3d^6$**.

- la H.O. ($3\sigma$, paire sur C selon $z$) recouvre axialement **$d_{z^2}$** ;
- la B.V. ($2\pi^{*}$, plans $(x,z)$, $(y,z)$) recouvre latéralement **$d_{xz}$** et **$d_{yz}$** ;
- $d_{xy}$ et $d_{x^2-y^2}$ : recouvrement nul → **non liantes**.

### Q9
> [!INDICATION]
> Reprendre les recouvrements de Q8 : dz²–H.O. donne une paire σ/σ* ; dxz, dyz–B.V. donnent des paires π/π*. Classer les O.M. obtenues (liante/non liante/antiliante) et dire lesquelles sont occupées.

#### Solution
Document 3 (image) : les O.M. profondes de CO ($1\sigma$, $2\sigma$, $1\pi$), pleines, restent pratiquement **non liantes** vis-à-vis du fer. Interactions de frontier :

- $d_{z^2} \leftrightarrow 3\sigma$ : recouvrement **axial σ** → O.M. σ liante (occupée, plutôt sur CO) et σ* antiliante (vide, O.M. 8) ;
- $d_{xz}, d_{yz} \leftrightarrow 2\pi^{*}$ (O.M. 6/7, marquées x) : recouvrements **latéraux π** → O.M. π liantes (occupées, plutôt sur Fe) et π* antiliantes (vides) ;
- $d_{xy}, d_{x^2-y^2}$ : **non liantes**.

Les 16 électrons (10 de CO + 6 de Fe²⁺) occupent les O.M. liantes et non liantes ; les antiliantes sont vides.

### Q10
> [!INDICATION]
> Deux transferts à identifier : H.O. de CO → O.A. vide du Fe (donation) ; O.A. d pleines du Fe → B.V. de CO (rétro-donation). Qualifier CO.

#### Solution
- **Donation** : H.O. $3\sigma$ de CO (paire libre sur C) → O.A. vide du fer ($d_{z^2}$) : transfert **C → Fe**, CO est **σ-donneur**.
- **Rétro-donation** : $d_{xz}, d_{yz}$ pleines du fer → B.V. $2\pi^{*}$ de CO : transfert **Fe → C**, CO est **π-accepteur**.

$$\boxed{\mathrm{CO}\ :\ \text{ligand } \sigma\text{-donneur et } \pi\text{-accepteur (Dewar–Chatt–Duncanson)}}$$

> [!METHODE]
> Ligand π-accepteur = B.V. π* basse recevant la rétro-donation : c'est ce qui rend Fe–CO plus fort que Fe–O2 (Q7).

#### Compléments de cours — Structure de CO et liaison métal–CO

**Mésomérie et charges formelles.** Une formule de Lewis de CO utilise les 10 électrons de valence (4 de C, 6 de O). La charge formelle d'un atome vaut $CF = V - (N + L/2)$ ($V$ électrons de valence, $N$ électrons non liants, $L$ électrons des liaisons). La forme $^{-}\mathrm{:C{\equiv}O:}^{+}$ respecte l'octet partout avec une séparation de charges minimale ; la longueur de liaison mesurée (113 pm, proche de C≡O = 112 pm) confirme qu'elle prédomine (indice de liaison voisin de 3).

**Diagramme d'O.M. d'un diatomique hétéronucléaire.** Seules les O.A. de même symétrie se combinent : 2s+2s et 2pz+2pz (axe $z$) donnent des O.M. σ liant/antiliant ; 2px+2px et 2py+2py donnent deux O.M. π liantes dégénérées et deux π* antiliantes dégénérées. L'O.M. liante est plus localisée sur l'atome le plus électronégatif (O), l'antiliante sur C. Avec le mélange s–p, la H.O. de CO est la 3σ (paire libre sur C) et la B.V. la 2π* ; l'indice de liaison vaut $(8-2)/2 = 3$.

**Liaison de coordination (modèle qualitatif).** Un ligand comme CO se fixe sur un métal de transition par deux transferts : donation σ de sa H.O. (paire libre de C) vers une O.A. vide du métal ($d_{z^2}$ selon l'axe d'approche), et rétro-donation π des O.A. d pleines du métal ($d_{xz}$, $d_{yz}$) vers sa B.V. π*. Un bon ligand π-accepteur (CO, CN⁻) forme ainsi une liaison forte, plus forte que celle de O2 : c'est la base de la toxicité de CO et CN⁻ sur l'hémoglobine (déplacement de O2 fixé sur Fe(II)).

**I.2 — Intoxication au monoxyde de carbone (Q11–Q13).** **Rappel de cours** : gaz parfait ($PV = nRT$, $V_m = V/n$ à $T$, $P$ donnés) ; concentration en ppm = fraction volumique × 10⁶ = $n_{\mathrm{CO}}/n_{\text{gaz total}} \times 10^{6}$ pour des gaz parfaits à même $P$, $T$.

### Q11
> [!INDICATION]
> Deux équations d'oxydation du carbone solide par O2 ; le caractère exothermique se lit sur les ΔfH° des données.

#### Solution
$$\mathrm{C(s) + O_2(g) \rightarrow CO_2(g)}\qquad \Delta_r H^\circ = -393{,}5\ \mathrm{kJ\cdot mol^{-1}} < 0$$

$$\mathrm{2\,C(s) + O_2(g) \rightarrow 2\,CO(g)}\qquad \Delta_r H^\circ = 2\times(-110{,}5) = -221\ \mathrm{kJ\cdot mol^{-1}} < 0$$

Les deux réactions sont **exothermiques** (enthalpies standard de formation de CO(g) et CO2(g) négatives).

### Q12
> [!INDICATION]
> Un tirage trop faible = manque de quel réactif ? Quelle combustion (complète ou incomplète) est alors favorisée ?

#### Solution
Un tirage trop faible appauvrit le foyer en dioxygène : la combustion complète en CO2 est défavorisée au profit de la combustion incomplète en CO, donc **le rapport $n(\mathrm{CO})/n(\mathrm{CO_2})$ augmente**.

### Q13
> [!INDICATION]
> Chaîne de calcul : volume de la pièce → quantité d'air à 293 K (Vm = 24,0 L/mol) → débit de CO formé (80 g/min de carbone, 12 % oxydés en CO, M(C) = 12 g/mol) → ppm(t) = n_CO(t)/n_air × 10⁶ → comparer aux seuils du document 4.

> [!INDICATION]
> Poser t en minutes : ppm(t) est proportionnel à t ; résoudre ppm(t) = 6 400 puis 12 800, et conclure avec les délais de décès du document 4.

#### Solution
$V = 5{,}2 \times 5{,}0 \times 2{,}5 = 65{,}0\ \mathrm{m^3}$ ; à 293 K et $P°$ :

$$n_{\text{air}} = \frac{65{,}0}{24{,}0\times10^{-3}} \approx 2{,}71\times10^{3}\ \mathrm{mol}$$

$$\dot n_{\mathrm{CO}} = 0{,}12 \times \frac{80}{12{,}0} = 0{,}80\ \mathrm{mol\cdot min^{-1}}$$

$$[\mathrm{CO}](t) \approx \frac{0{,}80\,t}{2{,}71\times10^{3}}\times10^{6} \approx 295\,t\ \text{ppm}\ (t\ \text{en min})$$

- 6 400 ppm atteint à $t \approx 21{,}7$ min (mort en un peu moins de 20 min à cette concentration) ;
- 12 800 ppm atteint à $t \approx 43{,}3$ min (mort en moins de 3 min).

$$\boxed{\text{Décès possible au bout d'environ 40 à 45 min d'obturation}}$$

> [!PIEGE]
> Ne pas oublier le facteur 12 % (seul 12 % du carbone brûlé donne CO) ni la conversion g → mol (M(C) = 12,0 g/mol).

#### Compléments de cours — Gaz parfaits, ppm et toxicité

**Gaz parfait et ppm.** À $T$, $P$ fixés, $n = PV/(RT) = V/V_m$ ; la fraction volumique d'un gaz vaut sa fraction molaire, donc la concentration en ppm vaut $\dfrac{n_{\mathrm{CO}}}{n_{\text{gaz}}} \times 10^{6}$. L'accumulation est linéaire en temps si le débit de CO est constant et le volume de la pièce grand devant la quantité produite.

**Seuils du document 4.** 6 400 ppm : symptômes en 1–2 min, mort en un peu moins de 20 min ; 12 800 ppm : perte de connaissance immédiate, mort en moins de 3 min. Dans le calcul de Q13, le décès intervient donc soit après ~22 min (atteinte de 6 400 ppm) + ~20 min d'exposition, soit après ~43 min (12 800 ppm) + ~3 min.

**Partie II — Synthèse du monoxyde de carbone (Q14–Q20).** **Rappels de cours** : variance d'un système réactif $v = c + 2 - \varphi$ (c = constituants indépendants, φ = phases) ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$, $K^\circ = e^{-\Delta_r G^\circ/(RT)}$ ; affinité $A = -\Delta_r G = RT\ln(K^\circ/Q)$ ; loi de van't Hoff (endothermique → T↑ favorise le sens direct) et principe de Le Chatelier (P↑ déplace vers le côté à moins de moles de gaz) ; pile électrochimique : réaction spontanée si $E°_{\text{cathode}} > E°_{\text{anode}}$.

### Q14
> [!INDICATION]
> N.O. de l'élément carbone dans C(s), CO2 et CO : la réaction est-elle une médiamutation ? Pour le poêle à 300 °C (573 K), calculer ΔrH°, ΔrS° puis ΔrG° et K° à partir des données.

> [!INDICATION]
> ΔrH° = 2ΔfH°(CO) − ΔfH°(CO2), ΔrS° = 2S°(CO) − S°(C) − S°(CO2) ; signe de ΔrG°(573 K) → K° ≪ 1 → x_CO négligeable (document 8).

#### Solution
L'élément carbone est au N.O. 0 dans C(s), +IV dans CO2 et **+II dans CO (intermédiaire)** : c'est une **médiamutation**.

À 573 K : $\Delta_r H^\circ = +172{,}5\ \mathrm{kJ\cdot mol^{-1}}$, $\Delta_r S^\circ = +175{,}7\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\Delta_r G^\circ(573) \approx +71{,}8\ \mathrm{kJ\cdot mol^{-1}} > 0 \quad\Rightarrow\quad K^\circ \approx e^{-15{,}1} \approx 3\times10^{-7} \ll 1$$

$x_{\mathrm{CO}}$ à l'équilibre avec le charbon est négligeable à 300 °C (document 8) : **le contact charbon–CO2 n'est pas dangereux** dans le poêle ; le CO y vient de la combustion incomplète (défaut de O2).

### Q15
> [!INDICATION]
> Variance : c = 2 (éléments C et O), φ = 2 (solide + gaz) → v = 2, on fixe T et P. Calculer ΔrG°(1473 K) et K°, puis x_CO à P = 2 bar. Pourquoi T haute et P modérée (documents 6 et 8, van't Hoff / Le Chatelier) ?

> [!INDICATION]
> À P quelconque, K° = x²/(1−x) × P/P° ; résoudre en x à 1 473 K et 2 bar. Le Chatelier explique le choix de T (endotherme) et la modération de P (2 CO gazeux formés).

#### Solution
$v = c + 2 - \varphi = 2 + 2 - 2 = 2$ : **on peut fixer indépendamment $T$ et $P$** ; la composition du gaz à l'équilibre est alors déterminée.

À 1 473 K : $\Delta_r G^\circ \approx -86{,}3\ \mathrm{kJ\cdot mol^{-1}}$, $K^\circ \approx 1{,}2\times10^{3}$ ; à $P = 2$ bar, $K^\circ = 2\,x_{\mathrm{CO}}^2/(1-x_{\mathrm{CO}})$ → $x_{\mathrm{CO}} \approx 0{,}998$ : conversion quasi totale. P = 2 bar = compromis industriel (document 8 : $x_{\mathrm{CO}}$ diminue quand P augmente mais reste élevé à 1 473 K).

Prévision qualitative : réaction **endothermique** ($\Delta_r H^\circ > 0$) et $\Delta_r S^\circ > 0$ (1 mol gaz → 2 mol gaz) → T↑ favorise le sens direct ; P↑ défavorise (Le Chatelier) — conforme au document 8.

### Q16
> [!INDICATION]
> Même calcul à T = 1000 K et P = P° : ΔrG°, K°, puis résoudre K° = x²/(1−x) (à P = P°).

#### Solution
$$\Delta_r G^\circ(1000) = -3{,}2\times10^{3}\ \mathrm{J\cdot mol^{-1}}\quad\Rightarrow\quad K^\circ = e^{0{,}385} \approx 1{,}47$$

$$K^\circ = \frac{x^2}{1-x}\ \Rightarrow\ x^2 + 1{,}47x - 1{,}47 = 0\ \Rightarrow\ x \approx 0{,}68$$

$$\boxed{x_{\mathrm{CO}}(1000\ \mathrm{K},\ P°) \approx 0{,}68}$$

(valeur lue sur la courbe $P = P°$ du document 8 à 1 000 K).

### Q17
> [!INDICATION]
> Ajout de N2 à P, T constants : que deviennent p_CO et p_CO2, donc Q ? Comparer à K° et conclure sur l'affinité A = RT ln(K°/Q). Pourquoi vider le réacteur d'air (penser à O2 et N2) ?

#### Solution
Dilution à $P$, $T$ constants : $p_i = x_i P$ diminuent → $Q = (p_{\mathrm{CO}}/P°)^2/(p_{\mathrm{CO_2}}/P°)$ diminue ($Q < K^\circ$) → $A = RT\ln(K^\circ/Q) > 0$ : évolution dans le **sens direct**, **rendement en CO augmenté** (à P constante, l'inerte équivaut à une baisse de pression partielle, déplace vers 2 CO — Le Chatelier).

Vider l'air évite O2 (21 % de l'air) : $\mathrm{C + O_2 \rightarrow CO_2}$ et $\mathrm{2\,CO + O_2 \rightarrow 2\,CO_2}$ consommeraient le carbone et le CO (risque d'inflammation) ; N2 diluerait le gaz produit.

### Q18
> [!INDICATION]
> Signe de ΔrH° de la complexation ; effet de T↑ et de P↓ (Le Chatelier) sur l'équilibre ; comparer 100 °C à Téb(toluène) ; que montre le spectre B ?

#### Solution
Complexation **exothermique** ($\Delta_r H^\circ = -23{,}5\ \mathrm{kJ\cdot mol^{-1}}$) : chauffer à 100 °C déplace l'équilibre dans le sens de la **dissociation** (libération de CO) ; $P = 1$ bar favorise aussi la libération du gaz ; à 100 °C < 110,6 °C, le toluène reste liquide. **Efficace** : fixation sélective et réversible ; le spectre B ne montre que CO → CO récupéré pur.

### Q19
> [!INDICATION]
> Neutralité de CuAlCl4 → N.O. de Cu. En solution aqueuse à pH 0, comparer E°(CuCl(aq)/Cu) = +0,12 V, E°(CuCl4³⁻/Cu) = −0,82 V et E°(CO2/CO) = −0,12 V : CO réduit-il Cu⁺ libre ? Cu⁺ complexé par Cl⁻ (AlCl3 apporte Cl⁻) ?

#### Solution
Cl = −I, Al = +III → **Cu = +I**. Avec CuCl(aq) : $E°_{\text{pile}} = 0{,}12 - (-0{,}12) = +0{,}24$ V > 0 → CO réduit Cu⁺ en Cu⁰ (Cu(I) instable). Avec CuCl4³⁻ (AlCl3 fournit Cl⁻ ; CuAlCl4tol2 = Al³⁺ + CuCl4³⁻ + 2 tol) : $E°_{\text{pile}} = -0{,}82 - (-0{,}12) = -0{,}70$ V < 0 → **CO ne réduit plus le Cu(I) complexé**, stabilisé : fixation réversible de CO possible, contrairement à CuCl seul. Al³⁺ n'intervient pas en redox (il fournit les Cl⁻). Conclusion extrapolable au toluène.

### Q20
> [!INDICATION]
> Relire les documents 6 et 7 : principe, conditions, pureté, avantages et inconvénients de chaque procédé.

#### Solution
| Procédé | Principe | Avantages | Inconvénients |
|---|---|---|---|
| **CoSorb process®** | complexation réversible par CuAlCl4tol2 (25 °C, 0,5 bar ; relargage 100 °C, 1 bar) | sélectivité, **pureté très élevée** (spectre B) | solvant toluène (inflammable, toxique), corrosif, deux étapes thermiques |
| **PSA** | adsorption sur solide Cu/Al oxydés (10 bar, 50 °C), désorption par détente | pas de solvant, continu, simple | **pureté inférieure** (doc 7), pressions élevées |

#### Compléments de cours — Équilibres chimiques et électrochimie

**Variance et degré de liberté.** Pour un système réactif, $v = c + 2 - \varphi$ avec $c$ = nombre de constituants indépendants (éléments) et $\varphi$ = nombre de phases. Boudouard : $c = 2$ (C, O), $\varphi = 2$ (solide + gaz) → $v = 2$ : $T$ et $P$ sont fixables indépendamment, la composition du gaz à l'équilibre est alors déterminée par $K^\circ(T)$ et $P$.

**Constante d'équilibre et affinité.** $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$, $K^\circ = \exp(-\Delta_r G^\circ/(RT))$, $Q$ quotient réactionnel (activité 1 pour le solide) ; affinité $A = -\Delta_r G = RT\ln(K^\circ/Q)$ : $A > 0$ → sens direct. Le Chatelier : T↑ favorise le sens endothermique ; P↑ favorise le côté à moins de moles de gaz ; à $P$ constante, ajouter un inerte dilue ($Q$ diminue) et déplace vers plus de moles de gaz. Van't Hoff : $d\ln K/dT = \Delta_r H^\circ/(RT^2)$.

**Électrochimie en solution aqueuse (Q19).** Une réaction redox est spontanée si $E°_{\text{oxydant}} > E°_{\text{réducteur}}$. La complexation de Cu⁺ par Cl⁻ (CuCl4³⁻) abaisse le potentiel du couple Cu(I)/Cu de +0,12 V à −0,82 V : le Cu(I) complexé n'est plus réduit par CO ($E°(\mathrm{CO_2/CO}) = -0{,}12$ V), ce qui permet la fixation réversible de CO (procédé CoSorb).

**Partie III — Synthèse du phosgène (Q21–Q25).** **Rappel de cours** : cinétique formelle, $v = k[A]^a[B]^b$ ; méthode d'isolement (excès d'un réactif) ; ordre 1 : $[A] = [A]_0 e^{-kt}$, $t_{1/2} = \ln2/k$ ; gaz parfaits à V, T constants : $[i] = p_i/(RT)$ et stœchiométrie.

### Q21
> [!INDICATION]
> Dans les expériences, quel réactif est en large excès ? Poser k' = k[Cl2]₀^b avec [Cl2]₀ = p/(RT). Relier v à dp_COCl2/dt à V, T constants (stœchiométrie 1:1).

#### Solution
Cl2 en large excès → $[\mathrm{Cl_2}] \approx [\mathrm{Cl_2}]_0$ constant :

$$v = k'[\mathrm{CO}]^a\quad\text{avec}\quad k' = k[\mathrm{Cl_2}]_0^b = k\left(\frac{p_{\mathrm{Cl_2},0}}{RT}\right)^b$$

et $v = -d[\mathrm{CO}]/dt = d[\mathrm{COCl_2}]/dt = \dfrac{1}{RT}\dfrac{d\,p_{\mathrm{COCl_2}}}{dt}$.

### Q22
> [!INDICATION]
> Intégrer d[A]/dt = −k[A] ; définir t1/2 ([A] = [A]₀/2) et t3/4 ([A] = [A]₀/4) ; relier les deux.

#### Solution
$[A](t) = [A]_0 e^{-kt}$ ;

$$\boxed{t_{1/2} = \frac{\ln 2}{k}}\qquad\boxed{t_{3/4} = \frac{\ln 4}{k} = 2\,t_{1/2}}$$

> [!METHODE]
> Pour un ordre 1, $t_{1/2}$ est indépendant de $[A]_0$ et chaque demi-vie successive est constante : $t_{3/4} = 2t_{1/2}$.

### Q23
> [!INDICATION]
> Sans calcul : sur les courbes expérimentales, que vaut t3/4 par rapport à t1/2 ? C'est la signature de quel ordre (Q22) ?

#### Solution
Les courbes donnent $t_{3/4} = 2\,t_{1/2}$ (t1/2 indépendant de la pression initiale en CO) → caractéristique de l'ordre 1 :

$$\boxed{a = 1}$$

(données chiffrées sur la figure du sujet, image non OCRisée).

### Q24
> [!INDICATION]
> k' = k[Cl2]₀^b : en comparant les k' des deux expériences (Cl2₀ différents), isoler b par le rapport des logarithmes.

#### Solution
$$b = \frac{\ln(k'_2/k'_1)}{\ln([\mathrm{Cl_2}]_2/[\mathrm{Cl_2}]_1)} = \frac{3}{2}$$

$$\boxed{v = k\,[\mathrm{CO}]\,[\mathrm{Cl_2}]^{3/2}}$$

(loi classique de formation du phosgène ; valeurs lues sur les données expérimentales du sujet, figure non OCRisée).

### Q25
> [!INDICATION]
> Deux effets cinétiques de l'excès de CO : sur la vitesse (a = 1) et sur la consommation du réactif limitant (Cl2).

#### Solution
$[\mathrm{CO}]$ élevée → vitesse accrue ($v \propto [\mathrm{CO}]$) ; Cl2 réactif limitant quasi totalement consommé → **gaz de sortie quasi exempt de dichlore**, qui interférerait avec les applications du phosgène.

#### Compléments de cours — Cinétique formelle

**Loi de vitesse et ordres partiels.** $v = k[A]^a[B]^b$ ; la méthode d'isolement (excès de B) donne $v = k'[A]^a$ avec $k' = k[B]_0^b$, ce qui permet de déterminer $a$ puis $b$ par comparaison d'expériences (Q21–Q24). À $V$, $T$ constants, gaz parfaits : $[i] = p_i/(RT)$ et, pour une stœchiométrie 1:1, $[\mathrm{CO}] = [\mathrm{CO}]_0 - [\mathrm{COCl_2}]$, donc $v = \dfrac{1}{RT}\dfrac{d\,p_{\mathrm{COCl_2}}}{dt}$.

**Ordre 1.** $d[A]/dt = -k[A]$ → $[A] = [A]_0 e^{-kt}$ ; $t_{1/2} = \ln 2/k$ (indépendant de $[A]_0$) ; $t_{3/4} = 2t_{1/2}$ — signature expérimentale « sans calcul » de l'ordre 1 (Q22–Q23). La loi obtenue pour le phosgène, $v = k[\mathrm{CO}][\mathrm{Cl_2}]^{3/2}$, s'interprète par un mécanisme avec dissociation préalable de Cl2 en atomes Cl ($[\mathrm{Cl}] \propto [\mathrm{Cl_2}]^{1/2}$).

## Problème 2 — Synthèse de la (+)-lupinine et du (–)-épiquinamide

**Partie I — Synthèse de la (+)-lupinine (Q26–Q40).** **Rappels de cours** : règles C.I.P. (priorité au Z le plus grand ; H dernier) ; SN2 = attaque par la face opposée au groupe partant (inversion de Walden) ; un alcool est un mauvais groupe partant (d'où tosylation/mésylation) ; énolate d'un carbonyle (H α acides, mésomérie) ; aldolisation ; hydroformylation d'alcène terminal → aldéhyde linéaire RCH2CH2CHO ; IR (ν C=O aldéhyde ≈ 1 725 cm⁻¹) et RMN 1H (CHO ≈ 9–10 ppm, multiplicité n+1).

### Q26
> [!INDICATION]
> Classer les 4 substituants du carbone asymétrique selon C.I.P. (NH2, CH2OH, CH2Ph, H) ; le (+)-phénylalaninol dérive de quel acide aminé (configuration conservée à la réduction) ?

> [!INDICATION]
> Pour départager CH2OH et CH2Ph (deux C), regarder les atomes liés à ces C : O d'un côté, C de l'autre. Placer H en arrière et lire 1 → 2 → 3.

#### Solution
Priorités : NH2 (N, $Z=7$) > CH2OH (C lié à O) > CH2Ph (C lié à C) > H ; avec H en arrière, 1 → 2 → 3 est antihoraire :

$$\boxed{\text{configuration } (S)}$$

(héritée de la L-phénylalanine (S)).

### Q27
> [!INDICATION]
> La réaction avec le carbonate de diéthyle libère quel alcool ? Chercher sa température d'ébullition dans la table (78–79 °C). Pourquoi distiller (Le Chatelier) ?

#### Solution
Le liquide distillé à 78–79 °C est **l'éthanol** ($T_{\text{éb}} = 78{,}5\ °C$). Distiller élimine EtOH au fur et à mesure → **déplace l'équilibre vers l'oxazolidinone 2** (Le Chatelier), meilleur rendement.

### Q28
> [!INDICATION]
> Réactif classique de transformation d'un acide carboxylique en chlorure d'acide (SOCl2, (COCl)2, PCl5). Pourquoi activer l'acide avant de le faire réagir avec l'amine de 2 ?

#### Solution
**SOCl2** (ou (COCl)2, PCl5) : $\mathrm{CH_3CH{=}CHCOOH \rightarrow CH_3CH{=}CHCOCl}$. Le chlorure d'acide est bien plus réactif en substitution nucléophile acyl que l'acide (qui formerait un carboxylate d'ammonium non réactif) : on **active** la fonction acide pour acyler l'amine de 2 (→ amide 6).

### Q29
> [!INDICATION]
> Quels H, une fois arrachés, donnent un carbanion stabilisé par mésomérie avec un carbonyle ? Écrire la structure de l'énolate.

#### Solution
Les **H en α du carbonyle de la chaîne acyle** (CH entre C=O et C=C du crotonyle, pKa ≈ 20–25) : l'énolate est stabilisé par résonance avec C=O (et N de l'oxazolidinone) :

$$\mathrm{R{-}CH{-}C({=}O){-}N \rightarrow R{-}C^{-}{-}C(O^{-}){-}N \leftrightarrow R{-}C{=}C(O^{-}){-}N}$$

### Q30
> [!INDICATION]
> Document 11 : l'énolate formé en présence de l'acide de Lewis est de configuration Z. Représenter la double liaison Cα=C de l'énolate avec O⁻ et le substituant R.

#### Solution
Énolate [12] de configuration **Z** (O⁻ et R du même côté de la C=C) :

```text
        O⁻                          (Z : O⁻ et R du même côté de C=C)
         |
   R ── C = C ── N(oxazolidinone)
```

### Q31
> [!INDICATION]
> Addition nucléophile de l'énolate [12] sur le carbone aldéhydique de l'aldéhyde du schéma 2 → aldol (nouvelle liaison C–C) ; stéréoisomère majoritaire = syn (document 11). Mécanisme : attaque, alcoolate, protonation.

#### Solution
13 = **aldol** (β-hydroxy-acyle), majoritaire = **syn de Evans**. Mécanisme : attaque du Cα de [12] sur le C=O de l'aldéhyde → alcoolate → hydrolyse → 13.

(Structure exacte de 13 et aldéhyde sur le schéma 2, image non OCRisée ; constitution et stéréochimie déduites du document 11.)

### Q32
> [!INDICATION]
> Combien de nouveaux centres stéréogènes dans l'aldol ? Combien de stéréoisomères au total ? Lesquels restent minoritaires, et quelle est leur relation avec le majoritaire (auxiliaire énantiopur) ?

#### Solution
2 nouveaux centres stéréogènes → $2^2 = 4$ stéréoisomères ; le majoritaire (syn) étant un seul :

$$\boxed{\text{3 stéréoisomères minoritaires}}$$

(l'autre syn et les deux anti), tous **diastéréoisomères** du majoritaire (auxiliaire (S) énantiopur).

### Q33
> [!INDICATION]
> Si l'auxiliaire passe de (S) à (R), que devient la géométrie de l'état de transition chaise et la configuration absolue du produit majoritaire ?

#### Solution
Le produit majoritaire est **l'énantiomère** du précédent (configurations absolues inversées aux nouveaux centres), avec la même sélectivité syn — l'auxiliaire contrôle la stéréochimie en miroir.

### Q34
> [!INDICATION]
> La silylation d'un diol procède par SN2 : sur quel OH (primaire ou secondaire) l'attaque est-elle la plus facile (encombrement) ?

> [!INDICATION]
> Rappel SN2 : la vitesse décroît fortement avec l'encombrement du carbone porteur du groupe partant (méthyle > primaire > secondaire).

#### Solution
Protection sélective de l'**alcool primaire** (−CH2OH) : attaque SN2 favorisée sur le carbone primaire, **moins encombré** ; sélectivité **stérique**.

### Q35
> [!INDICATION]
> Avant une SN2 par N3⁻ sur l'alcool secondaire, on le convertit en bon groupe partant : lequel (tosylate/mésylate) ? À quoi sert cette étape ?

#### Solution
16 = **tosylate (ou mésylate) de l'alcool secondaire** (TsCl/pyridine — réactif du schéma 3, image) : R–OH → R–OTs. Utilité : remplacer –OH (mauvais groupe partant) par –OTs (bon groupe partant) pour permettre la SN2 par N3⁻ (Q36).

### Q36
> [!INDICATION]
> SN2 : N3⁻ attaque par la face opposée au groupe partant → inversion de Walden. Représenter 17.

#### Solution
$$\mathrm{R{-}OTs + N_3^- \rightarrow R{-}N_3 + TsO^-}\quad\text{(inversion de configuration en ce carbone)}$$

17 = azoture, de configuration **inversée** par rapport à 16.

> [!PIEGE]
> Oublier l'inversion de Walden est l'erreur classique de la SN2.

### Q37
> [!INDICATION]
> Énoncé : l'hydroformylation d'un alcène terminal RCH=CH2 donne l'aldéhyde RCH2CH2CHO (addition formelle H + CHO, anti-Markovnikov). Appliquer à 17.

#### Solution
$$\boxed{\text{18} = \mathrm{R{-}CH_2{-}CH_2{-}CHO}\ \text{(aldéhyde linéaire)}}$$

### Q38
> [!INDICATION]
> Table RMN : quelle zone pour CHO (9,1–10,3 ppm) ? Multiplicité : couplage avec combien de H voisins (CH2) ? Pourquoi deux signaux (1H chacun) ?

> [!INDICATION]
> Règle n+1 : un H couplé à n H équivalents donne n+1 pics ; ici n = 2 (CH2 voisin) → triplet, et J = 1,4 Hz est typique de ³J(CHO–CH2). Deux signaux 1H = deux diastéréoisomères.

#### Solution
Les deux triplets à $\delta = 9{,}80$ et $9{,}78$ ppm (1 H, $^{3}J = 1{,}4$ Hz) sont les protons **–CHO de 18** : triplet par couplage avec les 2 H du CH2 voisin ($n+1 = 3$), $^{3}J(\mathrm{CHO{-}CH_2})$ faible (1,4 Hz) caractéristique. Deux signaux → **deux diastéréoisomères** de 18 dans l'échantillon.

### Q39
> [!INDICATION]
> Table IR : quelle bande pour C=O d'un aldéhyde saturé (1 720–1 740 cm⁻¹) ?

#### Solution
La bande intense à $1\,725\ \mathrm{cm^{-1}}$ est **$\nu(\mathrm{C=O})$ de l'aldéhyde saturé** de 18.

### Q40
> [!INDICATION]
> Document 12 : déprotection du benzyle = hydrogénolyse (H2/Pd) — quels autres groupes de la molécule seraient touchés (N3, C=C) ? Déprotection du silylé = F⁻ : compatible avec lesquels ?

#### Solution
L'éther de benzyle exige H2/catalyseur, qui réduirait **N3 → NH2** et hydrogénerait **C=C** ; l'éther **silylé** se clive par **F⁻** (TBAF) en conditions douces, compatibles avec N3 et C=C (doc 12) : protection **orthogonale**.

#### Compléments de cours — Stéréochimie, substitutions et spectroscopies (Partie I du problème 2)

**Stéréochimie.** Règles C.I.P. : priorité au numéro atomique le plus grand (NH2 > CH2OH > CH2Ph > H en Q26) ; échange de deux substituants = inversion de configuration. SN2 : attaque nucléophile par la face opposée au groupe partant → inversion de Walden (Q36). Un alcool est un mauvais groupe partant : on le tosyle/mésyle d'abord (Q35).

**Carbonyle et aldolisation.** Les H en α d'un carbonyle sont acides (pKa ≈ 20–25) : la base forme un énolate stabilisé par mésomérie (Q29–Q30). L'aldolisation d'Evans (document 11) utilise un énolate Z d'oxazolidinone chirale ; l'état de transition chaise (Zimmerman–Traxler) conduit majoritairement au produit **syn** (Q31), avec 3 stéréoisomères minoritaires diastéréoisomères (Q32) ; l'énantiomère de l'auxiliaire donne l'énantiomère du produit (Q33).

**Hydroformylation et spectroscopies.** Alcène terminal + CO/H2, catalyseur Co ou Rh → aldéhyde linéaire RCH2CH2CHO (Q37). IR : ν(C=O) d'un aldéhyde saturé ≈ 1 720–1 740 cm⁻¹ (Q39). RMN 1H : CHO à 9,1–10,3 ppm, triplet si couplé à un CH2 voisin ($^{3}J \approx 1$–3 Hz) (Q38) ; deux signaux = deux diastéréoisomères.

**Protections orthogonales.** Éther de benzyle : déprotection par hydrogénolyse (H2, Pd/C), réductrice (touche N3, C=C, C=O) ; éther silylé : déprotection par F⁻ (TBAF), douce et sélective (document 12, Q40).

**Partie II — Synthèse du (–)-épiquinamide (Q41–Q51).** **Rappels de cours** : amide de Weinreb R–C(=O)–N(OCH3)CH3 → cétone avec un organométallique (intermédiaire tétraédrique chélaté stable jusqu'à l'hydrolyse) ; réactif de Grignard RMgX (détruit par H2O ; couplage de Wurtz 2 R–X + Mg → R–R) ; hydroformylation (cycle catalytique Co/Rh : insertion de H, insertion de CO, H2, élimination réductrice → aldéhyde linéaire) ; N.O. du soufre (thioéther −II, sulfoxyde 0) ; sulfoxyde α-H acide → élimination en alcène + sulfénate.

### Q41
> [!INDICATION]
> Amide de Weinreb = acide (ou dérivé) + N-méthoxy-N-méthylamine : remplacer OH de COOH par N(OCH3)CH3 (document 13).

#### Solution
$$\boxed{\mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}C({=}O){-}N(OCH_3)CH_3}}$$

### Q42
> [!INDICATION]
> Document 14 : Mg + 1-bromoprop-2-ène → quel magnésien (bromure d'allylmagnésium) ? Addition sur l'amide de Weinreb 19 → cétone (intermédiaire chélaté, document 13) : représenter 21.

#### Solution
$$\boxed{\text{20} = \mathrm{CH_2{=}CH{-}CH_2{-}MgBr}}\qquad\boxed{\text{21} = \mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}C({=}O){-}CH_2{-}CH{=}CH_2}}$$

### Q43
> [!INDICATION]
> Justifier chaque condition encadrée : éther anhydre (équation de destruction du magnésien par H2O), I2 (amorçage), 0 °C + goutte-à-goutte (éviter l'exothermie et écrire le couplage de Wurtz 2 RBr + Mg → R–R + MgBr2).

#### Solution
- éther anhydre : $\mathrm{CH_2{=}CHCH_2MgBr + H_2O \rightarrow CH_3CH{=}CH_2 + Mg(OH)Br}$ ;
- I2 : $\mathrm{Mg + I_2 \rightarrow MgI_2}$ (amorçage) ;
- 0 °C, goutte-à-goutte : $\mathrm{2\,CH_2{=}CHCH_2Br + Mg \rightarrow CH_2{=}CHCH_2{-}CH_2CH{=}CH_2 + MgBr_2}$ (Wurtz, défavorisé à froid et à faible [RBr] local).

### Q44
> [!INDICATION]
> Écrire les formules de 19 et 21, en déduire M(19) et M(21) ; n(19) = 21,5/M(19) ; masse théorique de 21 ; η = m_obtenue/m_th. (Vérifier au passage que 0,48 × 0,288 mol ≈ 2 éq. de magnésien : 1 pour le N–H, 1 pour l'addition.)

> [!INDICATION]
> 19 = Cbz-méthionine + N(OCH3)CH3 (perte de H2O) ; 21 = 19 − N(OCH3)CH3 + allyle. M(C) = 12, H = 1, N = 14, O = 16, S = 32 (données du problème 2).

#### Solution
$M(\text{19}) = 326{,}4\ \mathrm{g\cdot mol^{-1}}$ ($\mathrm{C_{15}H_{22}N_2O_4S}$), $M(\text{21}) = 307{,}4\ \mathrm{g\cdot mol^{-1}}$ ($\mathrm{C_{16}H_{21}NO_3S}$) :

$$n(\text{19}) = \frac{21{,}5}{326{,}4} = 6{,}59\times10^{-2}\ \mathrm{mol}\quad\Rightarrow\quad m_{\text{th}} = 6{,}59\times10^{-2}\times307{,}4 \approx 20{,}3\ \mathrm{g}$$

$$\boxed{\eta = \frac{18{,}4}{20{,}3} \approx 91\ \%}$$

### Q45
> [!INDICATION]
> Ester + RMgX (excès) : double addition → alcool tertiaire (après élimination de MeO⁻ puis attaque de la cétone). Pourquoi l'amide de Weinreb s'arrête-t-il à la cétone (document 13 : chélation Mg–OCH3) ?

#### Solution
22 = **alcool tertiaire** : $\mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}C(OH)(CH_2CH{=}CH_2)_2}$. L'ester ne permet pas d'isoler la cétone 21 : celle-ci réagit avec l'excès de RMgX ; l'intermédiaire tétraédrique de l'amide de Weinreb, chélaté par Mg sur le méthoxy, ne se décompose qu'à l'hydrolyse → cétone (d'où l'intérêt des amides de Weinreb).

### Q46
> [!INDICATION]
> Écrire le cycle catalytique de l'hydroformylation (Co ou Rh) : coordination de l'alcène, insertion migratoire de H (alkyle linéaire), insertion de CO (acyle), H2 puis élimination réductrice → aldéhyde. Appliquer à 21 (groupe allyle).

> [!INDICATION]
> L'allyle –CH2–CH=CH2 de 21 devient –CH2–CH2–CH2–CHO : compter les atomes de carbone ajoutés (H et CHO) et la régiosélectivité anti-Markovnikov.

#### Solution
1. $\mathrm{HCo(CO)_4 \rightleftharpoons HCo(CO)_3 + CO}$ + alcène coordonné ;
2. insertion de H → $\mathrm{R{-}CH_2{-}CH_2{-}Co(CO)_3}$ (linéaire) ;
3. insertion de CO → $\mathrm{R{-}CH_2{-}CH_2{-}C({=}O){-}Co(CO)_3}$ ;
4. H2 (addition oxydante) puis élimination réductrice → aldéhyde + catalyseur régénéré.

$$\boxed{\text{23} = \mathrm{Cbz{-}NH{-}CH(CH_2CH_2SCH_3){-}CO{-}(CH_2)_3{-}CHO}}$$

### Q47
> [!INDICATION]
> N.O. du S dans un thioéther R–S–CH3, puis dans un sulfoxyde R–S(=O)–CH3 (NaIO4 oxyde S) : de combien varie le N.O. ?

> [!INDICATION]
> Par analogie avec l'oxygène (éther −II, ... ) : compter les doublets et liaisons autour de S avant et après oxydation par NaIO4.

#### Solution
Thioéther : S = **−II** ; sulfoxyde : S = **0** :

$$\boxed{\Delta(\mathrm{N.O.}) = +2}$$

### Q48
> [!INDICATION]
> Lewis de CH3–S–O⁻ : compter les doublets sur S et O (charge −1 sur O). V.S.E.P.R. : 4 domaines autour de S → géométrie et angle théorique ?

#### Solution
Liaisons simples C–S et S–O, **2 doublets non liants sur S**, **3 sur O⁻** (charge −1 sur O, S neutre). V.S.E.P.R. : $AX_2E_2$ → base tétraédrique, molécule **coudée** :

$$\boxed{\text{angle théorique} = 109{,}5°}$$

### Q49
> [!INDICATION]
> CaCO3 arrache le H α du sulfoxyde (acide) ; le carbanion expulse CH3S–O⁻ → formation de C=C (chaîne –CH2–CH2–S(=O)CH3 → –CH=CH2). Que devient l'acide sulfénique avec CaCO3 ?

#### Solution
1. déprotonation en α de S=O par CaCO3 ;
2. expulsion de CH3–S–O⁻ et formation de la double liaison → **amine allylique 25** ;
3. $\mathrm{2\,CH_3SOH + CaCO_3 \rightarrow (CH_3SO)_2Ca + CO_2 + H_2O}$ (sous-produit annoncé).

> [!METHODE]
> Le sulfoxyde dérivé de la méthionine sert ici de précurseur masqué d'alcène (élimination de sulfénate).

### Q50
> [!INDICATION]
> 26 → 27 (schéma 6, image) : cyclisation intramoléculaire de l'amino-aldéhyde — écrire la condensation amine–aldéhyde (carbinolamine → iminium) puis l'attaque intramoléculaire formant le cycle.

#### Solution
Condensation amine–aldéhyde de 26 (protonation du C=O, attaque de NH2 → carbinolamine, déshydratation → **iminium**), puis attaque intramoléculaire sur l'iminium → cycle de 27 (noyau quinolizidinique).

(Structures exactes de 26/27 sur le schéma 6, image non OCRisée ; type de réaction et mécanisme déduits du texte.)

### Q51
> [!INDICATION]
> Si la cyclisation/reduction de l'iminium est faite par hydrogénation catalytique, quel hydrure doux peut la remplacer (amination réductrice sélective) ? Conditions (solvant, pH) ?

#### Solution
**NaBH3CN** (ou NaBH(OAc)3) dans le méthanol à pH ≈ 5–6 (tampon acétate), température ambiante : réduit l'iminium in situ sans toucher l'aldéhyde — alternative à H2/catalyseur métallique.

#### Compléments de cours — Organomagnésiens, amides de Weinreb, hydroformylation, sulfoxydes (Partie II du problème 2)

**Réactifs de Grignard.** RMgX est une base forte et un nucléophile : il est détruit par l'eau ($\mathrm{RMgX + H_2O \rightarrow RH + Mg(OH)X}$), d'où le solvant anhydre ; le diiode amorce le magnésium ; le couplage de Wurtz ($\mathrm{2\,R{-}X + Mg \rightarrow R{-}R + MgX_2}$) est limité par une addition lente à froid (Q43).

**Amides de Weinreb.** R–C(=O)–N(OCH3)CH3 + RMgX → intermédiaire tétraédrique stabilisé par chélation du métal sur le méthoxy : il ne s'effondre qu'à l'hydrolyse acide → **cétone** (Q42, Q45). Un ester ordinaire conduirait à l'alcool tertiaire par double addition (Q45). Rendement : $\eta = m_{\text{obtenue}}/m_{\text{théorique}}$, avec $m_{\text{th}} = n_{\text{réactif limitant}} \times M_{\text{produit}}$ (Q44 : 91 %).

**Hydroformylation.** Cycle catalytique (HCo(CO)4 ou HRh(CO)(PPh3)3) : coordination de l'alcène, insertion migratoire de H (sélectivité anti-Markovnikov → alkyle linéaire), insertion de CO (acyle), addition oxydante de H2 et élimination réductrice → aldéhyde linéaire (Q46 : 21 → 23).

**Soufre organique.** N.O. du S : thioéther −II, sulfoxyde 0, sulfone +II (Q47 : NaIO4 oxyde −II → 0). Le sulfoxyde porte un H α acide : une base l'arrache, et le carbanion expulse le sulfénate CH3SO⁻ en formant un alcène — le sulfoxyde de méthionine sert ainsi de précurseur de groupe vinyle (Q49 : 24 → 25, sous-produit (CH3SO)2Ca).

**Cyclisations.** Un amino-aldéhyde cyclise par condensation amine–aldéhyde (carbinolamine → iminium) puis attaque intramoléculaire de l'iminium (Q50) ; l'iminium peut être réduit in situ par un hydrure doux (NaBH3CN, NaBH(OAc)3, pH ≈ 5–6) — amination réductrice (Q51).

## Bilan

**Méthodes à retenir** :

- **Structure de la molécule** : Lewis/mésomérie + O.M. d'un diatomique hétéronucléaire (combinaison par symétrie, H.O./B.V., indice de liaison) ; V.S.E.P.R. (liaison multiple = 1 domaine) ; recouvrements σ (axial) et π (latéral) entre O.A. d du métal et H.O./B.V. du ligand (Q1–Q10).
- **Thermochimie et équilibres** : médiamutation, variance $v = c+2-\varphi$, $K^\circ(T)$, affinité $A = RT\ln(K^\circ/Q)$, Le Chatelier/van't Hoff, calcul de $x_{\mathrm{CO}}$ (Boudouard : 0,68 à 1 000 K, quasi 1 à 1 473 K), électrochimie des complexes de Cu(I) (Q14–Q19).
- **Cinétique formelle** : isolement d'un réactif (k'), ordre 1 ($t_{1/2} = \ln2/k$, $t_{3/4} = 2t_{1/2}$), loi du phosgène $v = k[\mathrm{CO}][\mathrm{Cl_2}]^{3/2}$ (Q21–Q25).
- **Chimie organique** : C.I.P. et inversion de Walden, énolates et aldol d'Evans (syn, 3 minoritaires, énantiomère avec l'autre auxiliaire), protections orthogonales (silyl vs benzyl), SN2, Weinreb vs ester, Grignard (Wurtz, H2O), hydroformylation, N.O. du soufre, élimination de sulfoxyde, cyclisation par iminium, IR/RMN (Q26–Q51).

**Pré-requis à revoir** : règles de Lewis et mésomérie, construction des diagrammes d'O.M., VSEPR, thermochimie des équilibres (variance, K°, affinité), électrochimie en solution aqueuse, cinétique formelle, mécanismes de la chimie organique (SN2, carbonyle, organométalliques, hydroformylation), spectroscopies IR/RMN.

**Questions classiques transposables** : Q2 (longueur de liaison/mésomérie), Q13 (dose en ppm), Q15–Q16 (Boudouard, x_CO), Q17 (affinité et inerte), Q19 (stabilisation de Cu(I)), Q22 (t1/2, t3/4), Q44 (rendement), Q47 (N.O. du soufre), Q49 (élimination de sulfoxyde).

**Limites** : schémas 1–6, documents 1, 3, 8, 11–13 et données cinétiques en images non OCRisées → méthodes données, réponses déductibles du texte (Q3, Q9, Q16, Q23–Q24, Q31, Q35, Q50) ; détail dans la revue.
