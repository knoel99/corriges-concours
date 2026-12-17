# Mines-Ponts PSI — Chimie 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a5192d3946f1eb21d82a8a75ca9e9f8572955fa1#diff-7211f7b464262c868d4d3e03501194937b0eba17af3f9de5e311ddf2b45fd656) |

## Présentation du sujet

Épreuve de Chimie du concours Mines-Ponts, filière PSI, session 2021 : 1 h 30, calculatrice et tout dispositif électronique interdits, énoncé de 5 pages en **5 parties indépendantes et 23 questions**, toutes centrées sur l'élément **strontium** :

- **A) Structure électronique (Q1–Q3)** : configurations de Sr et de Ca, stabilité de l'ion $\mathrm{Sr^{2+}}$, schéma de Lewis de l'ion carbonate ;
- **B) Cristallographie (Q4–Q6)** : structure de type fluorine de $\mathrm{SrF_2}$, occupation des sites, coordinences, rayon ionique de $\mathrm{Sr^{2+}}$ ;
- **C) Cinétique (Q7–Q9)** : désintégration $\beta^-$ du strontium 90 (réaction d'ordre 1, demi-vie 30 ans), activité résiduelle de l'accident de Tchernobyl ;
- **D) Thermodynamique du carbonate de strontium (Q10–Q16)** : diagramme de prédominance des espèces du carbone, constante de solubilité $K_s$ à partir des grandeurs thermodynamiques, solubilité dans l'eau pure puis en présence de $\mathrm{CO_2}$ dissous (loi de Henry) ;
- **E) Batterie nucléaire à base d'eau (Q17–Q23)** : montage à trois électrodes, pile à combustible alcaline $\mathrm{H_2/O_2}$ à pH 14, potentiels de Nernst, surtensions, allure des courbes intensité–potentiel, volume de dioxygène consommé.

## A) Structure électronique

### Q1
#### Solution
Le strontium est à la 5ᵉ ligne et 2ᵉ colonne de la classification : $Z = 38$. Après le cœur $[\mathrm{Kr}]$ (36 électrons), il reste 2 électrons, placés dans la sous-couche $5s$ :

$$\boxed{\mathrm{Sr} : [\mathrm{Kr}]\,5s^2}$$

L'élément situé juste au-dessus est le **calcium** ($Z = 20$, 4ᵉ ligne, 2ᵉ colonne) :

$$\boxed{\mathrm{Ca} : [\mathrm{Ar}]\,4s^2}$$

Le strontium peut se substituer au calcium dans les os parce que les deux éléments appartiennent à la même colonne : même configuration de valence $ns^2$, donc ions de même charge $+2$, et rayons ioniques voisins ($r(\mathrm{Sr^{2+}}) \approx 118$ pm, $r(\mathrm{Ca^{2+}}) \approx 100$ pm en coordinence 6). Dans l'os (hydroxyapatite), $\mathrm{Sr^{2+}}$ occupe les sites de $\mathrm{Ca^{2+}}$ à la même charge, et les voies métaboliques du calcium le retiennent dans l'organisme, d'où les troubles osseux observés.

### Q2
#### Solution
L'ionisation $\mathrm{Sr \rightarrow Sr^{2+} + 2e^-}$ arrache les deux électrons $5s$ et laisse le cœur $[\mathrm{Kr}]$, configuration de gaz noble particulièrement stable. Les deux premières énergies d'ionisation sont modérées, tandis que la troisième arracherait un électron au cœur $4p$ plein et coûte beaucoup plus cher : le degré d'oxydation $+2$ est donc quasi exclusif.

$$\boxed{\mathrm{Sr^{2+}} : [\mathrm{Kr}]}$$

### Q3
#### Solution
L'ion carbonate $\mathrm{CO_3^{2-}}$ possède $4 + 3\times 6 + 2 = 24$ électrons de valence, soit 12 doublets. L'atome central est le carbone, entouré de trois oxygènes ; l'octet de chaque atome impose une double liaison $\mathrm{C=O}$ et deux liaisons simples $\mathrm{C-O^-}$, avec trois formes de résonance équivalentes :

```text
       :O:               ..               ..
        ║               :O:⁻             :O:⁻
    ..  ║   ..       ..  │   ..       ..  │   ..
  ⁻:O───C───O:⁻  ↔   O═══C───O:⁻  ↔ ⁻:O───C═══O
    ..      ..       ..      ..       ..      ..
```

Chaque paire de points représente un doublet non liant. L’oxygène doublement lié en porte deux et chaque oxygène simplement lié en porte trois.

Charges formelles : carbone 0, oxygène doublement lié 0, oxygène simplement lié $-1$ (total $-2$). La structure réelle est l'**hybride de résonance** des trois formes : ion plan, angles de 120°, trois liaisons $\mathrm{C-O}$ équivalentes, d'ordre $\frac{4}{3}$.

## B) Cristallographie

### Q4
#### Solution
Dans une maille cubique à faces centrées, le nombre de cations vaut $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ : il y a 4 ions $\mathrm{Sr^{2+}}$ par maille. Un réseau CFC compte **8 sites tétraédriques** par maille. La stœchiométrie $\mathrm{SrF_2}$ exige 8 ions $\mathrm{F^-}$ par maille (2 par $\mathrm{Sr^{2+}}$), et la neutralité $4\times(+2) + 8\times(-1) = 0$ est alors assurée : **les 8 sites tétraédriques sont tous occupés** (les 4 sites octaédriques restent vides).

### Q5
#### Solution
Projection sur le plan $(x,y)$. Les lettres repèrent les ions superposés et la légende donne leurs cotes $z/a$.

```text
y/a
  1     A─────────B─────────A
        │                   │
 3/4    │    F         F    │
        │                   │
 1/2    B         A         B
        │                   │
 1/4    │    F         F    │
        │                   │
  0     A─────────B─────────A
        0   1/4  1/2  3/4   1   x/a

A : Sr²⁺ à 0 et 1       B : Sr²⁺ à 1/2
F : F⁻ à 1/4 et 3/4
```

Chaque $\mathrm{Sr^{2+}}$ (nœud ou centre de face) est entouré de **8 ions $\mathrm{F^-}$** disposés aux sommets d'un cube : coordinence **8**. Réciproquement, chaque $\mathrm{F^-}$ est au centre d'un tétraèdre formé par 4 $\mathrm{Sr^{2+}}$ : coordinence **4**.

### Q6
#### Solution
Le contact $\mathrm{Sr^{2+}}$–$\mathrm{F^-}$ se fait le long de la diagonale du « huitième de cube » : entre le coin $(0,0,0)$ et le site tétraédrique $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$, la distance vaut $\frac{\sqrt{3}}{4}a$. Au contact ionique :

$$r + R = \frac{\sqrt{3}}{4}\,a$$

$$r = (144\sqrt{3} - 132)\ \mathrm{pm}$$

$$\boxed{r \approx 117\ \mathrm{pm}}$$

L'approximation $\sqrt{3}\simeq 7/4$ fournie pour le calcul à la main donne $r\simeq 120\ \mathrm{pm}$.

## C) Cinétique

### Q7
#### Solution
La désintégration $\beta^-$ du strontium 90 ($Z = 38$, donc $90 - 38 = 52$ neutrons) produit l'yttrium 90 ($Z = 39$), un électron et un antineutrino :

$$\boxed{{}^{90}_{38}\mathrm{Sr} \longrightarrow {}^{90}_{39}\mathrm{Y} + {}^{0}_{-1}\mathrm{e}^{-} + \bar{\nu}}$$

(conservation de $A = 90$ et de $Z$ : $38 = 39 - 1$).

### Q8
#### Solution
On interprète « temps d'activité » comme l'**activité résiduelle** du strontium 90 en 2016, puisque la question suivante fixe un seuil en becquerels.

Désintégration d'ordre 1 : $A(t) = A_0\,e^{-\lambda t}$ avec $\lambda = \frac{\ln 2}{t_{1/2}}$. En 2016, soit $2016 - 1986 = 30$ ans = une demi-vie après l'accident :

$$A(2016) = \frac{A_0}{2} = \frac{8\,000\ \mathrm{TBq}}{2}$$

$$\boxed{A(2016) \approx 4\,000\ \mathrm{TBq} = 4\times 10^{15}\ \mathrm{Bq}}$$

### Q9
#### Solution
On cherche $t$ tel que $A(t) = 8\,000\ \mathrm{Bq} = 8\times 10^3\ \mathrm{Bq}$ :

$$e^{-\lambda t} = \frac{8\times 10^3}{8\times 10^{15}} = 10^{-12}$$

$$\lambda t = 12\ln 10 \approx 12\times 2{,}3 = 27{,}6$$

$$t = \frac{12\ln 10}{\ln 2}\,t_{1/2} \approx \frac{27{,}6\times 30}{0{,}69}\ \mathrm{ans}$$

$$\boxed{t \approx 1{,}2\times 10^{3}\ \mathrm{ans}}$$

soit une activité ramenée à celle du corps humain vers l'an $1986 + 1200 \approx 3200$ (environ 40 demi-vies).

## D) Thermodynamique du carbonate de strontium

### Q10
#### Solution
À la frontière entre deux espèces acide/base conjuguées, $\mathrm{pH} = \mathrm{p}K_a$. Le diagramme de prédominance, lu dans le sens des pH croissants, est :

```text
pH :   0        6,4         10,4        14
       ├─────────┼────────────┼──────────┤
       CO₂,H₂O    HCO₃⁻        CO₃²⁻
```

- $\mathrm{pH} < 6{,}4$ : $\mathrm{CO_2,H_2O}$ prédomine ;
- $6{,}4 < \mathrm{pH} < 10{,}4$ : $\mathrm{HCO_3^-}$ prédomine ;
- $\mathrm{pH} > 10{,}4$ : $\mathrm{CO_3^{2-}}$ prédomine.

### Q11
#### Solution
Pour $\mathrm{SrCO_3(s) \rightleftharpoons Sr^{2+}(aq) + CO_3^{2-}(aq)}$ :

$$\Delta_r H^\circ = -546 - 677 + 1219 = -4\ \mathrm{kJ\cdot mol^{-1}}$$

$$\Delta_r S^\circ = -33 - 57 - 97 = -187\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ = -4\,000 + 298\times 187 \approx +51\,700\ \mathrm{J\cdot mol^{-1}}$$

$$\ln K_s = -\frac{\Delta_r G^\circ}{RT} \approx -20{,}91$$

En arrondissant l'exposant à l'entier pour utiliser l'approximation fournie, on retrouve la valeur demandée, retenue pour la suite.

$$\boxed{K_s \approx e^{-21} \approx 7{,}6\times 10^{-10}\ \text{à } 298\ \mathrm{K}}$$

### Q12
#### Solution
Dans les calculs des Q12 à Q16, les concentrations sont prises en $\mathrm{mol\cdot L^{-1}}$. On assimile l'activité d'un soluté à sa concentration divisée par $c^\circ=1\ \mathrm{mol\cdot L^{-1}}$.

Si l'on néglige les réactions acido-basiques, on trouve $[\mathrm{Sr^{2+}}]=[\mathrm{CO_3^{2-}}]$ et la solubilité simplifiée vaut

$$s_0=c^\circ\sqrt{K_s}\approx 2{,}8\times10^{-5}\ \mathrm{mol\cdot L^{-1}}.$$

En eau pure, sans apport extérieur de $\mathrm{CO_2}$, une partie du carbonate libéré réagit avec l'eau.

$$\mathrm{CO_3^{2-}+H_2O\rightleftharpoons HCO_3^-+OH^-}$$

$$K_b=\frac{K_e}{K_{a2}}=10^{-3{,}6}\approx 2{,}5\times10^{-4}$$

Posons $x=[\mathrm{HCO_3^-}]$ et $y=[\mathrm{CO_3^{2-}}]$. En négligeant provisoirement $\mathrm{CO_2(aq)}$ et $\mathrm{H^+}$, le bilan du carbone donne $s=[\mathrm{Sr^{2+}}]\simeq x+y$.

L'électroneutralité s'écrit $2s\simeq x+2y+[\mathrm{OH^-}]$, donc $[\mathrm{OH^-}]\simeq x$.

$$
\begin{aligned}
y &\simeq \frac{x^2}{K_b c^\circ},\\
K_s &\simeq \frac{(x+y)y}{(c^\circ)^2}.
\end{aligned}
$$

Le produit $(x+y)y$ croît avec $x$. Pour $x\simeq 5{,}4\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$, on trouve $y\simeq 1{,}16\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$, ce qui redonne $K_s\simeq 7{,}6\times10^{-10}$.

$$\boxed{s\simeq 6{,}6\times10^{-5}\ \mathrm{mol\cdot L^{-1}}}$$

On vérifie que $\mathrm{pH}\simeq 14+\log(x/c^\circ)\simeq 9{,}7$. Ainsi $[\mathrm{H^+}]\ll x$ et $[\mathrm{CO_2}]/x=10^{6{,}4-\mathrm{pH}}\simeq 5\times10^{-4}$. Les deux espèces négligées sont bien minoritaires.

### Q13
#### Solution
Relation de Van't Hoff :

$$\frac{d\ln K_s}{dT} = \frac{\Delta_r H^\circ}{RT^2}$$

Comme $\Delta_r H^\circ=-4\ \mathrm{kJ\cdot mol^{-1}}<0$, **$K_s$ diminue quand on chauffe** au voisinage de 298 K. Dans le modèle simplifié de la Q12, **la solubilité $s_0$ diminue** donc aussi. Pour conclure sur la solubilité totale $s$ en tenant compte de l'hydrolyse, il faudrait également connaître la variation de $K_e/K_{a2}$ avec la température.

### Q14
#### Solution
Pour l'équilibre $\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$, la loi de Henry en solution diluée donne

$$\frac{[\mathrm{CO_2,H_2O}]}{c^\circ}=K\,\frac{P(\mathrm{CO_2})}{P^\circ}$$

Ici $P(\mathrm{CO_2})=P^\circ=1{,}0\ \mathrm{bar}$ et $K=0{,}024$.

$$\boxed{[\mathrm{CO_2,H_2O}] = 2{,}4\times 10^{-2}\ \mathrm{mol\cdot L^{-1}}}$$

### Q15
#### Solution
L'équation $\mathrm{SrCO_3(s) + CO_2,H_2O \rightleftharpoons Sr^{2+} + 2HCO_3^-}$ s'obtient en sommant la dissolution (constante $K_s$) et la réaction $\mathrm{CO_3^{2-} + CO_2,H_2O \rightleftharpoons 2HCO_3^-}$, de constante $\frac{K_{a1}}{K_{a2}} = 10^{10{,}4-6{,}4} = 10^4$ :

$$K' = K_s\times\frac{K_{a1}}{K_{a2}} = 7{,}6\times 10^{-10}\times 10^4$$

$$\boxed{K' = 7{,}6\times 10^{-6}}$$

Notons $C=[\mathrm{CO_2,H_2O}]$ et $s'=[\mathrm{Sr^{2+}}]$. Si les ions dominants sont $\mathrm{Sr^{2+}}$ et $\mathrm{HCO_3^-}$, l'électroneutralité donne $[\mathrm{HCO_3^-}]\simeq 2s'$. On obtient alors

$$K'=\frac{s'[\mathrm{HCO_3^-}]^2}{C(c^\circ)^2}\simeq\frac{4(s')^3}{C(c^\circ)^2}.$$

### Q16
#### Solution
Avec $[\mathrm{CO_2,H_2O}] = 2{,}4\times 10^{-2}\ \mathrm{mol\cdot L^{-1}}$ :

$$(s')^3\simeq\frac{K'C(c^\circ)^2}{4}\simeq 4{,}56\times10^{-8}\ \mathrm{mol^3\cdot L^{-3}}$$

$$\boxed{s' \approx 3{,}6\times 10^{-3}\ \mathrm{mol\cdot L^{-1}}}$$

On vérifie l'approximation de la Q15. Le premier couple donne $\mathrm{pH}\simeq 6{,}4+\log(2s'/C)\simeq 5{,}9$. Les concentrations en $\mathrm{H^+}$ et $\mathrm{OH^-}$ sont donc négligeables devant $2s'$, de même que $[\mathrm{CO_3^{2-}}]=K_s(c^\circ)^2/s'\simeq 2{,}1\times10^{-7}\ \mathrm{mol\cdot L^{-1}}$.

La solubilité est multipliée par **environ 55** par rapport à l'eau pure en tenant compte de l'hydrolyse, ou par environ 130 si l'on compare à $s_0$. Le $\mathrm{CO_2}$ dissous acidifie le milieu et convertit $\mathrm{CO_3^{2-}}$ en $\mathrm{HCO_3^-}$, ce qui déplace l'équilibre de dissolution vers la droite (principe de Le Chatelier).

## E) Une batterie nucléaire à base d'eau

### Q17
#### Solution
Dans le document 1, la source de ${}^{90}\mathrm{Sr}$ protégée par le film de PET se trouve en face de l'électrode de travail, dans la solution de KOH à $1\ \mathrm{mol\cdot L^{-1}}$. On relie les trois électrodes à un potentiostat.

- **ET** (électrode de travail, $\mathrm{TiO_2}$ nanostructuré recouvert de platine) : c'est l'électrode dont on trace la courbe intensité–potentiel.
- **CE** (contre-électrode, ou électrode auxiliaire) : elle assure le passage du courant et ferme le circuit électrique ;
- **ER** (électrode de référence) : potentiel fixe et stable, parcourue par un courant quasi nul, elle sert de référence pour mesurer et imposer le potentiel d'ET.

On impose par paliers la différence de potentiel $E_{\mathrm{ET}}-E_{\mathrm{ER}}$. À chaque palier, on attend la stabilisation du courant $I$ dans le circuit ET–CE, puis on trace $I$ en fonction du potentiel d'ET par rapport à ER. Si l'on rapporte $I$ à la surface $S$ d'ET, on obtient la densité de courant $j=I/S$.

### Q18
#### Solution
En milieu alcalin (pH = 14) :

- **anode** (oxydation de $\mathrm{H_2}$) : $\mathrm{H_2(g) + 2OH^- \rightarrow 2H_2O + 2e^-}$ ;
- **cathode** (réduction de $\mathrm{O_2}$) : $\mathrm{O_2(g) + 2H_2O + 4e^- \rightarrow 4OH^-}$ ;
- **bilan** :

$$\boxed{\mathrm{2H_2(g) + O_2(g) \longrightarrow 2H_2O(l)}}$$

### Q19
#### Solution
La flèche du document 2 montre que les électrons vont de **a** vers **b** dans le circuit extérieur. L'électrode **a** est donc l'**anode** (oxydation, pôle $-$) et **b** la **cathode** (réduction, pôle $+$). D'après les demi-équations de la Q18, on identifie les flux suivants.

1. Le dioxygène $\mathrm{O_2}$ entre à la cathode **b**.
2. Le dihydrogène $\mathrm{H_2}$ entre à l'anode **a**.
3. L'eau $\mathrm{H_2O}$ produite à l'anode en sort.
4. Les ions hydroxyde $\mathrm{OH^-}$ formés à la cathode migrent dans l'électrolyte vers l'anode, où ils sont consommés.

### Q20
#### Solution
Couple $\mathrm{O_2/H_2O}$ : $\mathrm{O_2 + 4H^+ + 4e^- \rightleftharpoons 2H_2O}$, d'où, à $P(\mathrm{O_2}) = 1$ bar :

$$E_c = E^\circ(\mathrm{O_2/H_2O}) - \frac{0{,}06}{4}\log\frac{1}{a(\mathrm{H^+})^4} = 1{,}23 - 0{,}06\,\mathrm{pH}$$

$$E_c = 1{,}23 - 0{,}84 = 0{,}39\ \mathrm{V}$$

Couple $\mathrm{H^+/H_2}$, à $P(\mathrm{H_2}) = 1$ bar :

$$E_a = 0{,}00 - 0{,}06\,\mathrm{pH} = -0{,}84\ \mathrm{V}$$

Force électromotrice théorique :

$$\boxed{E = E_c - E_a = 1{,}23\ \mathrm{V}}$$

Lorsque la pile débite, les **surtensions** augmentent le potentiel de l'anode et abaissent celui de la cathode. Sur platine, l'énoncé donne respectivement $0{,}1$ et $0{,}5\ \mathrm{V}$ en valeur absolue. La **chute ohmique** et les limitations du transport des réactifs réduisent aussi la tension disponible. La chute ohmique s'annule à courant nul. En circuit ouvert, des réactions parasites peuvent néanmoins établir des potentiels mixtes aux électrodes et abaisser la tension mesurée.

### Q21
#### Solution
On porte l'intensité $i$ en ordonnée et le potentiel $E$ par rapport à l'électrode standard à hydrogène en abscisse. On assimile les surtensions données à des surtensions de seuil. Pour les deux branches utiles en décharge, on obtient

$$
\begin{aligned}
E_{a,\mathrm{seuil}} &= -0{,}84 + 0{,}10 = -0{,}74\ \mathrm{V},\\
E_{c,\mathrm{seuil}} &= +0{,}39 - 0{,}50 = -0{,}11\ \mathrm{V}.
\end{aligned}
$$

```text
  i
  ↑     Oxydation de H₂
  │                      ╭─────────────
  │                  ╭───╯
  │                ╭─╯
  │              ╭─╯                 −0,11       +0,39
 0├────────○─────╯─────────────────────╭───────────○────→ E (V)
  │      −0,84 −0,74                 ╭─╯
  │                                ╭─╯
  │                            ╭───╯
  │           ─────────────────╯          Réduction de O₂
```

Les cercles indiquent les potentiels d'équilibre. L'oxydation de $\mathrm{H_2}$ donne un courant positif pour $E>-0{,}74\ \mathrm{V}$. La réduction de $\mathrm{O_2}$ donne un courant négatif pour $E<-0{,}11\ \mathrm{V}$. Les paliers apparaissent si le transport des gaz dissous devient limitant. Le tracé est qualitatif.

### Q22
#### Solution
Dans le modèle des seuils de la Q21, on estime la **tension à vide** en extrapolant les branches de décharge vers un courant débité très faible. La chute ohmique tend vers zéro.

$$\boxed{U_0\simeq E_{c,\mathrm{seuil}}-E_{a,\mathrm{seuil}}=0{,}63\ \mathrm{V}}$$

Le rapport $0{,}63/1{,}23\simeq 51\,\%$ est proche du rendement de 50 % annoncé. Cette comparaison porte sur les tensions et ne suffit pas à déterminer le rendement énergétique global.

À l'équilibre réversible strict, les surtensions sont nulles et la tension vaut $1{,}23\ \mathrm{V}$ (Q20), indépendamment du pH commun aux deux électrodes. Les seuls seuils de courant observable ne permettent pas de prédire exactement la tension mesurée en circuit ouvert.

### Q23
#### Solution
Charge débitée par le pacemaker en 8 ans :

$$Q = I\times t = 20\times 10^{-6}\times 8\times 365\times 24\times 3600 \approx 5{,}0\times 10^{3}\ \mathrm{C}$$

Quantité d'électrons échangés :

$$n_e = \frac{Q}{F} = \frac{5{,}0\times 10^{3}}{96\,500} \approx 5{,}2\times 10^{-2}\ \mathrm{mol}$$

À la cathode, $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}$ : il faut 4 mol d'électrons par mole de $\mathrm{O_2}$ :

$$n(\mathrm{O_2}) = \frac{n_e}{4} \approx 1{,}3\times 10^{-2}\ \mathrm{mol}$$

Volume de dioxygène (volume molaire $V_m = 25\ \mathrm{L\cdot mol^{-1}}$) :

$$V(\mathrm{O_2}) = n(\mathrm{O_2})\,V_m \approx 1{,}3\times 10^{-2}\times 25$$

$$\boxed{V(\mathrm{O_2}) \approx 0{,}33\ \mathrm{L}}$$

On a interprété les 50 % comme un rendement énergétique et supposé le rendement faradique unitaire. À courant imposé, la quantité de dioxygène consommée est alors fixée par la charge. Si les 50 % désignaient la fraction du dioxygène fourni effectivement utilisée pour produire ce courant, il faudrait fournir le double, soit environ $0{,}65\ \mathrm{L}$.

## Bilan

- **A (structure électronique)** : $\mathrm{Sr} = [\mathrm{Kr}]\,5s^2$ et $\mathrm{Ca} = [\mathrm{Ar}]\,4s^2$ ; substitution Sr/Ca dans l'os par valence $ns^2$ commune et rayons ioniques voisins ; $\mathrm{Sr^{2+}} = [\mathrm{Kr}]$ (cœur de gaz noble) ; $\mathrm{CO_3^{2-}}$ : 3 formes de résonance, liaisons C–O d'ordre $\frac{4}{3}$.
- **B (cristallographie)** : structure fluorine — 4 $\mathrm{Sr^{2+}}$ (CFC) et 8 $\mathrm{F^-}$ (tous les sites tétraédriques) par maille ; coordinences 8 (Sr) et 4 (F) ; $r(\mathrm{Sr^{2+}}) = \frac{\sqrt{3}}{4}a - R \approx 117$ pm.
- **C (cinétique)** : ${}^{90}\mathrm{Sr} \rightarrow {}^{90}\mathrm{Y} + e^- + \bar{\nu}$ ; loi $A = A_0 e^{-\lambda t}$, $\lambda = \ln 2/t_{1/2}$ ; $A(2016) \approx 4\,000$ TBq ; $A = 8\,000$ Bq au bout d'environ $1{,}2\times 10^{3}$ ans.
- **D (thermodynamique)**. Les frontières de prédominance sont à pH 6,4 et 10,4. La dissolution est exothermique et $\Delta_r G^\circ\approx +51{,}7\ \mathrm{kJ\cdot mol^{-1}}$. Avec l'arrondi du sujet, $K_s\approx 7{,}6\times10^{-10}$. En eau pure, $s\simeq 6{,}6\times10^{-5}\ \mathrm{mol\cdot L^{-1}}$ en tenant compte de l'hydrolyse.
  Sous 1 bar de dioxyde de carbone, $C=0{,}024\ \mathrm{mol\cdot L^{-1}}$ et $K'=K_s K_{a1}/K_{a2}=7{,}6\times10^{-6}$. On trouve $s'\simeq 3{,}6\times10^{-3}\ \mathrm{mol\cdot L^{-1}}$, soit environ 55 fois la solubilité en eau pure.
- **E (électrochimie)** : montage à 3 électrodes (ET = travail, CE = contre-électrode, ER = référence) ; AFC alcaline : anode $\mathrm{H_2 + 2OH^- \rightarrow 2H_2O + 2e^-}$, cathode $\mathrm{O_2 + 2H_2O + 4e^- \rightarrow 4OH^-}$ ; à pH 14 : $E_c = 0{,}39$ V, $E_a = -0{,}84$ V, f.é.m. = 1,23 V ; le modèle des surtensions de seuil donne $U_0 \simeq 0{,}63$ V ; $V(\mathrm{O_2}) \approx 0{,}33$ L pour 20 µA pendant 8 ans.
