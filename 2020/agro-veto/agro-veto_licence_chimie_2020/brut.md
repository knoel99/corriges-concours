# Agro-Véto Licence — Chimie 2020 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

## Périmètre

30 éléments entièrement traités sur 42. Réponses partielles : B19. Questions non traitées : B5, B6, B7, B8, B10, B11, B13, B14, B15, B16, B17.

## Partie A — Teneur en aspirine

### A1 — Dissolution du comprimé

La forme moléculaire de l’acide acétylsalicylique comporte un noyau aromatique hydrophobe. Ses groupes polaires permettent des interactions avec l’eau mais l’acide reste assez peu soluble. La désagrégation du comprimé et la surface de contact du solide jouent aussi sur la vitesse de dissolution.

### A2 — Mesure du pH

Le pH-mètre mesure une différence de potentiel. Le potentiel de l’électrode de verre dépend de l’activité des ions hydrogène ; celui de l’électrode de référence est stable. Après étalonnage, l’appareil convertit cette tension en pH.

### A3 — Titrage de l’acide faible

La réaction est $\mathrm{AH+OH^-\rightarrow A^-+H_2O}$. Dans l’ordre AH, hydroxyde et base conjuguée, les quantités initiales sont $(a,b,0)$. Avant l’équivalence, les quantités finales sont $(a-b,0,b)$ ; à l’équivalence $(0,0,a)$ ; après $(0,b-a,a)$. L’avancement final est $\min(a,b)$, quantité d’eau formée en plus de l’eau solvant.

### A4 — Relation de Gran

Avant l’équivalence, $10^{-\mathrm{pH}}=K_a n(\mathrm{AH})/n(\mathrm{A^-})$ dans l’approximation des solutions idéales. Or $n(\mathrm{AH})=C_B(V_{BE}-V_B)$ et $n(\mathrm{A^-})=C_BV_B$ dans le domaine où la neutralisation domine le bilan. Ainsi $10^{-\mathrm{pH}}V_B=K_a(V_{BE}-V_B)$.

### A5 — Volume équivalent

Pour une ordonnée de Gran nulle, l’abscisse vaut $V_{BE}=-b/a=1{,}97\times10^{-3}/(1{,}78\times10^{-4})=\mathbf{11{,}1\ mL}$. Il s’agit du zéro de la droite extrapolée.

### A6 — Masse par comprimé

$C_A=C_BV_{BE}/V_A=0{,}0100\times11{,}07/20{,}0=5{,}53\times10^{-3}\ \mathrm{mol\,L^{-1}}$. Dans 500,0 mL, $m=C_AVM\simeq0{,}498\ \mathrm g$, proche des 500 mg annoncés. L’espèce titrée ici est l’acide **acétylsalicylique**, noté AH ; certaines lignes du sujet abrègent son nom en « acide salicylique ».

### A7 — Acidité

La pente est $-K_a$. Ainsi $K_a=1{,}78\times10^{-4}$ et $\mathrm pK_a=-\log K_a=\mathbf{3{,}75}$.

### A8 — Intérêt de l’extrapolation

Plusieurs points pris avant l’équivalence fournissent $V_{BE}$ par ajustement linéaire. Cette méthode permet un repérage même quand le saut est peu marqué ou peu échantillonné.

## Hydrolyse et cinétique

### A9 — Loi de vitesse

Pour des ordres $\alpha$ et $\beta$, $v=-\mathrm d[\mathrm{AH}]/\mathrm dt=k[\mathrm{AH}]^\alpha[\mathrm{H_2O}]^\beta$.

### A10 — Pseudo-ordre

L’eau vaut environ $1000/18=55{,}6\ \mathrm{mol\,L^{-1}}$, l’acide $1{,}80\times10^{-3}\ \mathrm{mol\,L^{-1}}$. Même si tout l’acide disparaît, l’eau ne varie que d’environ $3{,}2\times10^{-5}$ en proportion. On peut écrire $k_\mathrm{app}=k[\mathrm{H_2O}]^\beta$ constant et $v=k_\mathrm{app}[\mathrm{AH}]^\alpha$.

### A11 — Identifier l’ordre en AH

L’annexe 1 donne pour $\ln([\mathrm{AH}]/c^\circ)$ en fonction de $t$ une droite de coefficient $R^2=0{,}9989$. Cette linéarité correspond à la loi intégrée du premier ordre $\ln([\mathrm{AH}]/[\mathrm{AH}]_0)=-k_\mathrm{app}t$. L’ordre en AH vaut donc 1.

### A12 — Constante apparente

Le temps est en secondes. L’opposé de la pente fournit $k_\mathrm{app}=6{,}003\times10^{-4}\ \mathrm{s^{-1}}$, soit environ $0{,}0360\ \mathrm{min^{-1}}$.

### A13 — Demi-vie

Pour cette hydrolyse supposée complète, le temps de demi-réaction correspond à $[\mathrm{AH}]=[\mathrm{AH}]_0/2$. Il vaut $t_{1/2}=\ln2/k_\mathrm{app}\simeq1155$ s, soit **19,2 min**.

### A14 — Constante du deuxième ordre global

Pour $\beta=1$, $k=k_\mathrm{app}/[\mathrm{H_2O}]=0{,}0360/55{,}6=\mathbf{6{,}49\times10^{-4}}\ \mathrm{L\,mol^{-1}\,min^{-1}}$.

### A15 — Énergie d’activation

À facteur préexponentiel constant, $E_a=R\ln(k'/k)/(1/T-1/T')$. Avec $T=312{,}15$ K, $T'=343{,}15$ K et $k'=1{,}00\times10^{-2}$ dans les mêmes unités que $k$, on obtient **$E_a\simeq78{,}6\ \mathrm{kJ\,mol^{-1}}$**.

## Dosage spectrophotométrique

### A16 — Choix de la longueur d’onde

On relève le spectre du complexe et choisit, en limitant les interférences, un maximum d’absorption. À cette longueur d’onde, une variation de concentration donne une variation importante d’absorbance et une petite erreur de réglage spectral a peu d’effet.

### A17 — Couleur du complexe

À 535 nm, l’absorption porte sur le vert. Le complexe apparaît **pourpre à magenta**, dans la région complémentaire.

### A18 — Rôle du blanc

La solution de nitrate de fer acidifiée reproduit le fond optique du réactif et du solvant, avec la cuve. La mise à zéro permet d’attribuer l’absorbance supplémentaire au complexe formé avec le salicylate.

### A19 — Réaction de complexation

$\mathrm{Fe^{3+}}+n\,\mathrm{Sal^-}\rightleftharpoons[\mathrm{Fe(Sal)}_n]^{3-n}$. Il se forme une mole de complexe pour $n$ moles de ligand.

### A20 — Relation entre concentration initiale et complexe

Les quantités initiales de fer, ligand et complexe sont $(C_2V_2,C_1V_1,0)$. Après un avancement $\xi$, elles valent $(C_2V_2-\xi,C_1V_1-n\xi,\xi)$. Le salicylate est limitant et la transformation totale : $\xi_f=C_1V_1/n$. Ainsi $C_\mathrm{CX}=C_1V_1/[n(V_1+V_2)]$, proportionnelle à $C_1$ dans tous les tubes.

### A21 — Étalonnage spectrophotométrique

Pour 10 et 75 mmol/L, les pentes issues de l’origine sont respectivement $0{,}13/10=0{,}0130$ et $0{,}97/75=0{,}0129$ par mmol/L. Les autres points s’alignent aussi près de l’origine. Cela vérifie $A=\varepsilon l C_\mathrm{CX}$ sur la gamme.

### A22 — Pourcentage de salicylate

L’ordonnée 0,83 coupe la droite à environ **64 mmol/L** de salicylate dans la crème. Par litre, la masse correspondante vaut $0{,}064\times137=8{,}77$ g. La masse de ce litre de crème vaut 860 g ; le titre est donc $100\times8{,}77/860\simeq\mathbf{1{,}02\ \%}$, compatible avec 1 %.

## Partie B — Structure et stéréochimie

### B1 — Fonction entourée

Le groupe entouré est un **ester cyclique**, ou lactone. Son carbone carbonylé est relié à un oxygène appartenant au même cycle.

### B2 — Chiralité

L’hélénaline possède plusieurs carbones tétraédriques liés à quatre substituants différents, sans symétrie interne rendant la molécule superposable à son image. Elle est **chirale**.

### B3 — Nombre de configurations

Les centres stéréogènes sont C1, C5, C6, C7, C8 et C10. Le décompte formel donne $2^6=\mathbf{64}$ configurations, sans réduction par symétrie. La double liaison exocyclique terminée par $\mathrm{CH_2}$ ne fournit pas de couple E/Z ; celle du petit cycle a une géométrie imposée.

### B4 — Configuration du carbone 6

En C6, OH est premier et H dernier. C5, lié à trois carbones, précède C7, dont la liste est $(C,C,H)$. Sur le dessin, le OH est en arrière et H en avant. Le trajet OH, C5, C7 est horaire sur le papier. En tenant compte de H vers l’observateur, la configuration est **S**.

### B9 — Détermination d’une température de fusion

On peut utiliser un **banc Kofler** étalonné ou un appareil à point de fusion en capillaire. L’intervalle entre l’apparition du liquide et la disparition du dernier solide permet de caractériser la fusion.

### B12 — Basicité d’une amidine

L’azote **iminique**, engagé dans C=N, est le site préférentiel de protonation du DBN. L’ion amidinium ainsi formé délocalise la charge positive sur les deux azotes par mésomérie.

### B18 — Sélectivité observée

Sur N, une seule des deux doubles liaisons non aromatiques de M est transformée. L’autre subsiste dans le cycle à cinq chaînons. Il y a donc une sélectivité de site. Une orientation de l’époxyde est représentée ; les deux faces de l’alcène sont diastéréotopiques dans ce substrat déjà chiral. Une préférence pour l’une correspond à une diastéréosélectivité.

### B19 — Relation stéréochimique

Les deux alcools possèdent la même connectivité et la même configuration aux centres déjà présents. Ils diffèrent seulement par la configuration du nouveau centre portant OH. Ce sont des diastéréoisomères, plus précisément des épimères. L’identification de leur relation stéréochimique est donnée ici.

### B20 — Montage à reflux

Le liquide chauffé dans un ballon émet des vapeurs qui se condensent dans un réfrigérant vertical et retombent dans le ballon. L’eau froide circule dans l’enveloppe du bas vers le haut. Le montage communique avec l’atmosphère au sommet.

![Schéma annoté du montage à reflux.](figures/reflux.svg)

## Sources

[Sujet officiel](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/b-c20-sujet_principal-chimie-scav_0.pdf) · [Rapport du jury](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_conc_b_2020_chimie_0.pdf) · [Annexe officielle](https://www.concours-agro-veto.fr/sites/default/files/media/2025-10/b-c20-annexe-scav_0.pdf)
