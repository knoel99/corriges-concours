# CCINP PC — Chimie 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique — filière PC du concours CCINP, session 2015 (PCCH007), durée 4 h, **calculatrices interdites**. Le sujet comporte **deux parties indépendantes** et **55 questions**, cinq documents et une page de données numériques (rayons métalliques, paramètre de maille, masses molaires, constantes physiques, températures de fusion, enthalpies standard de formation et entropies molaires à 1 000 K, $K_s$ de $\mathrm{CaCO_3}$, $K_{a1}$, $K_{a2}$, $K_e$, tables RMN $^1\mathrm{H}$ et IR).

- **Partie A — Autour du calcium** (QA1.1 à QA6.6, 25 questions) : atomistique de $\mathrm{Ca}$ ; radioactivité du potassium 40 et datation K-Ar (document 1) ; cristallochimie de la structure cubique à faces centrées CaD (maille, sites interstitiels, alliage Ca–Mg) ; diagramme de phases isobare Ca–Mg (figure 1 : composé $\mathrm{CaMg_2}$, eutectiques E1 et E2, courbe d'analyse thermique) ; solubilité de $\mathrm{CaCO_3}$ et influence du pH (document 2) ; calcination de $\mathrm{CaCO_3}$ et four à chaux (document 3 : variance, $\Delta_r H^\circ$ et $\Delta_r S^\circ$ à 1 000 K).
- **Partie B — Synthèses de fragments de l'amphidinol 3** (QB1.1 à QB2.12, 30 questions) : synthèse à partir du (−)-menthol (stéréochimie, sulfoxyde chiral d'Andersen, lactone, réarrangement de Pummerer — document 4) ; synthèse à partir de l'acide (+)-camphosulfonique (sultame d'Oppolzer, alkylation, métathèse — document 5) ; construction simplifiée des orbitales moléculaires frontalières du carbène métallique $\mathrm{M{=}CH_2}$ et interprétation de la cycloaddition [2+2].

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures ; les structures organiques de la partie B (menthol, composés 1 à 14, fragments), la figure 1 (diagramme Ca–Mg) et la figure 5.2 (diagrammes d'OM) sont des images ou des positionnements textuels. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie A — Autour du calcium

**A1 — Atomistique**

### QA1.1
#### Solution
Pour $^{40}_{20}\mathrm{Ca}$ : $Z = 20$ protons et $N = A - Z = 40 - 20 = 20$ neutrons. L'atome neutre comporte 20 électrons.

$$\boxed{20\ \text{protons et } 20\ \text{neutrons (et } 20\ \text{électrons)}}$$

### QA1.2
#### Solution
Configuration électronique fondamentale :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2 \quad\text{soit}\quad [\mathrm{Ar}]\,4s^2}$$

Le calcium possède **2 électrons de valence** (les deux électrons $4s$). Il est situé dans la **colonne 2** (famille des alcalino-terreux) et la **4ᵉ période** de la classification périodique.

**A2 — Radioactivité et datation K-Ar (document 1)**

### QA2.1
#### Solution
Désintégration nucléaire d'ordre 1 :

$$\frac{dP_M}{dt} = -k\,P_M$$

$$\boxed{P_M(t) = P_M(0)\,e^{-kt}}$$

À la demi-vie $T$, $P_M(T) = P_M(0)/2$, donc $e^{-kT} = 1/2$ :

$$\boxed{k = \frac{\ln 2}{T} \quad\left(T = \frac{\ln 2}{k}\right)}$$

### QA2.2
#### Solution
Le potassium 40 disparaît par les deux modes simultanés (constantes $k_1$ vers $^{40}\mathrm{Ca}$ et $k_2$ vers $^{40}\mathrm{Ar}$) :

$$\frac{dP_K}{dt} = -(k_1 + k_2)\,P_K$$

$$\boxed{P_K(t) = P_K(0)\,e^{-(k_1+k_2)t}}$$

### QA2.3
#### Solution
L'argon 40 provient uniquement du second mode ($P_{Ar}(0) = 0$ à la solidification) :

$$\frac{dP_{Ar}}{dt} = k_2\,P_K(t) = k_2\,P_K(0)\,e^{-(k_1+k_2)t}$$

$$\boxed{P_{Ar}(t) = \frac{k_2}{k_1+k_2}\left(P_K(0) - P_K(t)\right)}$$

On en déduit la relation (1) du document 1 :

$$\boxed{\frac{P_K(0)}{P_K(t)} = 1 + \frac{k_1+k_2}{k_2}\,\frac{P_{Ar}(t)}{P_K(t)}}$$

### QA2.4
#### Solution
Comme $P_K(0)/P_K(t) = e^{(k_1+k_2)t}$, la relation (1) donne :

$$e^{(k_1+k_2)t} - 1 = \frac{k_1+k_2}{k_2}\,\frac{P_{Ar}(t)}{P_K(t)}$$

Si le rapport $\frac{k_1+k_2}{k_2}\frac{P_{Ar}}{P_K}$ est très faible devant 1, $e^{(k_1+k_2)t} - 1 \approx (k_1+k_2)t$, d'où la relation (2) :

$$\boxed{t \simeq \frac{1}{k_2}\,\frac{P_{Ar}(t)}{P_K(t)}}$$

Application numérique (cendres de Okote) :

$$k_2 = \frac{\ln 2}{T_2} = \frac{0{,}7}{11{,}9\times 10^9\ \mathrm{a}} \approx 5{,}9\times 10^{-11}\ \mathrm{a^{-1}}$$

$$\frac{P_{Ar}}{P_K} = \frac{8{,}3\times 10^{12}}{8{,}6\times 10^{16}} \approx 9{,}7\times 10^{-5}$$

$$\boxed{t \approx \frac{9{,}7\times 10^{-5}}{5{,}9\times 10^{-11}} \approx 1{,}6\times 10^6\ \mathrm{ans}}$$

Vérification de l'hypothèse : $k_1 = 0{,}7/(1{,}40\times 10^9) = 5{,}0\times 10^{-10}\ \mathrm{a^{-1}}$, donc $\frac{k_1+k_2}{k_2}\frac{P_{Ar}}{P_K} \approx 9{,}5 \times 9{,}7\times 10^{-5} \approx 9\times 10^{-4} \ll 1$ : l'approximation est légitime.

**A3 — Cristallochimie**

### QA3.1
#### Solution
Projection sur une face de la maille (face inférieure, plan $(xOy)$) :

```text
        (0,1) z=0,1 ●━━━━━━━● (1,1) z=0,1
                  ┃       ┃
                  ┃ (1/2,1/2)
                  ┃  z=0,1 ●
        (1/2,1) ●━┿━━━━━━━┿━● (1,1/2)
          z=1/2 ┃       ┃ z=1/2
                  ┃       ┃
        (0,0) z=0,1 ●━━━━━━━● (1,0) z=0,1
```

- les **4 coins** (fractions $(0,0)$, $(1,0)$, $(0,1)$, $(1,1)$) supportent chacun deux atomes, de côtes $z = 0$ et $z = 1$ ;
- le **centre** $(1/2, 1/2)$ supporte deux atomes superposés, de côtes $z = 0$ et $z = 1$ (centres des faces inférieure et supérieure) ;
- les **4 milieux d'arêtes** $(1/2, 0)$, $(0, 1/2)$, $(1/2, 1)$, $(1, 1/2)$ supportent chacun un atome, de côte $z = 1/2$ (centres des faces latérales).

### QA3.2
#### Solution
En structure CFC, chaque atome a **12 voisins** (coordinence 12). Nombre d'atomes par maille conventionnelle :

$$N = 8\times\frac{1}{8} + 6\times\frac{1}{2} = \boxed{4}$$

Les atomes sont en contact suivant la diagonale d'une face : $a\sqrt{2} = 4R(\mathrm{Ca})$, donc :

$$\boxed{R(\mathrm{Ca}) = \frac{a\sqrt{2}}{4} = \frac{a}{2\sqrt{2}}}$$

Valeur : $R = 560/(2\times 1{,}4) \approx 198\ \mathrm{pm} \approx 200\ \mathrm{pm}$, cohérent avec la donnée $R(\mathrm{Ca}) \approx 200\ \mathrm{pm}$.

### QA3.3
#### Solution
- **Sites octaédriques** : centre de la maille $(1/2, 1/2, 1/2)$ et milieux des 12 arêtes (ex. $(0, 0, 1/2)$), soit :

$$N_{\mathrm{oct}} = 1 + 12\times\frac{1}{4} = \boxed{4\ \text{par maille}}$$

- **Sites tétraédriques** : positions de type $(1/4, 1/4, 1/4)$ (et les 7 équivalents par symétrie), soit :

$$N_{\mathrm{tét}} = \boxed{8\ \text{par maille}}$$

### QA3.4
#### Solution
Rayon calculé pour Ca : $R(\mathrm{Ca}) = a\sqrt{2}/4 = 560\times 1{,}4/4 \approx 198\ \mathrm{pm} \approx 200\ \mathrm{pm}$ (donnée). Écart relatif avec Mg :

$$\frac{|R(\mathrm{Ca}) - R(\mathrm{Mg})|}{R(\mathrm{Ca})} = \frac{200 - 150}{200} = 25\ \% > 15\ \%$$

La règle de Hume-Rothery ($\Delta R/R < 15\ \%$) n'est pas satisfaite : pas de solution solide étendue. De plus, Ca (CFC) et Mg (hexagonal compact) n'ont pas la même structure, alors que leurs valences sont identiques (2). L'alliage Ca–Mg est donc un **alliage à composé défini (intermétallique)** : le solide C du diagramme est $\mathrm{CaMg_2}$, dont la fraction massique en Mg vaut :

$$w(\mathrm{Mg}) = \frac{2\times 24}{40 + 2\times 24} = \frac{48}{88} \approx 0{,}55$$

cohérente avec la position de C sur la figure 1.

**A4 — Diagramme de phases calcium-magnésium (figure 1)**

### QA4.1
#### Solution
Le solide C de fraction massique $w(\mathrm{Mg}) = 0{,}55$ est un **composé défini (intermétallique)**. Sa composition : $w(\mathrm{Mg}) = 0{,}55$ correspond à une fraction molaire $x_{\mathrm{Mg}} = \frac{0{,}55/24}{0{,}55/24 + 0{,}45/40} \approx \frac{2}{3}$, soit :

$$\boxed{\mathrm{C} = \mathrm{CaMg_2}\ \text{(1 Ca pour 2 Mg)}}$$

### QA4.2
#### Solution
Lecture des domaines de la figure 1 ($P = 1{,}0$ bar) :

- **I** : liquide homogène L (solution liquide de Ca et Mg) ;
- **II** : $\mathrm{L + Ca(s)}$ (liquide + calcium solide) ;
- **III** : $\mathrm{Ca(s) + CaMg_2(s)}$ (deux solides, sous l'eutectique E1) ;
- **IV** : $\mathrm{CaMg_2(s) + Mg(s)}$ (deux solides, à droite de E2).

Les coins situés entre le liquidus et les horizontales eutectiques, de part et d'autre de C, sont les domaines biphasés $\mathrm{L + CaMg_2(s)}$.

### QA4.3
#### Solution
Pour $w(\mathrm{Mg}) = 0{,}35$ (à droite de E1, à gauche de C), refroidissement isobare de 900 °C à 300 °C :

```text
T(°C)
900 ┤╲
    │ ╲  L (pente douce : Cp liquide élevée)
    │  ╲
 T_L┤───╲        rupture au liquidus : début de précipitation de CaMg2(s)
    │    ╲  L + CaMg2 (pente plus faible : chaleur latente de cristallisation)
445 ┤─────═══════ plateau eutectique E1 : L → Ca(s) + CaMg2(s) à T constante
    │            ╲
300 ┤             ╲ Ca(s) + CaMg2(s) (pente la plus forte : Cp solide < Cp liquide)
```

- Ruptures de pente : au **liquidus** $T_L$ (lue sur la figure 1 entre 445 et 715 °C) et à **445 °C** (eutectique E1) ; si $w = 0{,}35$ est la composition même de E1, la rupture liquidus se confond avec le plateau à 445 °C.
- Phénomènes : précipitation de $\mathrm{CaMg_2}$ à $T_L$, puis transformation eutectique $\mathrm{L \rightarrow Ca(s) + CaMg_2(s)}$ à 445 °C (variance nulle à $P$ fixée avec trois phases : la température reste constante pendant toute la durée de la transformation).
- Pentes relatives : la pente vaut $-\dot{Q}/(m\,C_p)$ ; en région monophasée elle est d'autant plus forte que $C_p$ est faible, donc plus forte dans le solide que dans le liquide ; en région biphasée L + solide, la chaleur latente libérée diminue la pente.

### QA4.4
#### Solution
**Non.** La réduction $\mathrm{MgO(s) + Ca(l) \rightarrow Mg(l) + CaO(s)}$ fournit du magnésium, mais avec un **excès de calcium** le mélange global après refroidissement se situe dans les domaines riches en Ca de la figure 1 (II puis III) : le magnésium est alors combiné dans $\mathrm{CaMg_2}$ (et dissous dans Ca), et le solide obtenu est un mélange $\mathrm{Ca + CaMg_2}$, **pas de magnésium pur**. Pour obtenir du Mg solide (presque) pur, il faudrait au contraire se placer à très forte teneur en Mg (à droite de E2), ce qui est incompatible avec un excès de Ca.

**A5 — Solubilité du carbonate de calcium (document 2)**

### QA5.1
#### Solution
Les trois liaisons C–O de $\mathrm{CO_3^{2-}}$ étant identiques, la structure de Lewis unique ne suffit pas : il y a **délocalisation (résonance) des électrons π sur les trois liaisons C–O**, chaque liaison ayant un ordre de liaison de 4/3 (trois formes mésomères équivalentes). Autour de l'atome central C (trigone, $\mathrm{AX_3}$ en VSEPR) : géométrie **plane triangulaire**, angles de 120°.

### QA5.2
#### Solution
Réaction de dissolution (propriétés basiques négligées ici) :

$$\mathrm{CaCO_3(s) \rightleftharpoons Ca^{2+}(aq) + CO_3^{2-}(aq)}$$

$$K_s = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}] = s^2$$

$$\boxed{s = \sqrt{K_s} = 10^{-4{,}2} \approx 6{,}3\times 10^{-5}\ \mathrm{mol\,L^{-1}}}$$

Avec $M(\mathrm{CaCO_3}) = 40 + 12 + 3\times 16 = 100\ \mathrm{g\,mol^{-1}}$ :

$$\boxed{s \approx 6{,}3\times 10^{-5}\times 100 = 6{,}3\times 10^{-3}\ \mathrm{g\,L^{-1}} \approx 6\ \mathrm{mg\,L^{-1}}}$$

Commentaire : solubilité très faible, de l'ordre de quelques mg/L, cohérente avec le document 2 (« 15 à 20 mg/L ») à un facteur près ; l'écart vient des propriétés basiques de $\mathrm{CO_3^{2-}}$ négligées ici (elles augmentent la solubilité réelle, voir QA5.4).

### QA5.3
#### Solution
Si le pH diminue, $[\mathrm{H^+}]$ augmente et les ions carbonate sont consommés :

$$\mathrm{CO_3^{2-} + H^+ \rightleftharpoons HCO_3^-}\qquad\mathrm{HCO_3^- + H^+ \rightleftharpoons H_2CO_3 \ (\rightarrow CO_2 + H_2O)}$$

D'après la loi de Le Chatelier, la diminution de $[\mathrm{CO_3^{2-}}]$ déplace l'équilibre de dissolution vers la droite : **la solubilité de $\mathrm{CaCO_3}$ augmente quand le pH diminue** (c'est le phénomène d'acidification des océans qui fragilise les coraux).

### QA5.4
#### Solution
Bilan de matière sur les espèces carbonées dissoutes et condition de précipitation :

$$s = [\mathrm{Ca^{2+}}] = [\mathrm{CO_3^{2-}}] + [\mathrm{HCO_3^-}] + [\mathrm{H_2CO_3}]$$

$$K_s = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}]$$

Avec $K_{a2} = \frac{[\mathrm{H^+}]\,[\mathrm{CO_3^{2-}}]}{[\mathrm{HCO_3^-}]}$ et $K_{a1} = \frac{[\mathrm{H^+}]\,[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]}$ :

$$s = [\mathrm{CO_3^{2-}}]\left(1 + \frac{[\mathrm{H^+}]}{K_{a2}} + \frac{[\mathrm{H^+}]^2}{K_{a1}K_{a2}}\right)$$

et comme $[\mathrm{CO_3^{2-}}] = K_s/s$ :

$$\boxed{s^2 = K_s\left(1 + \frac{[\mathrm{H^+}]}{K_{a2}} + \frac{[\mathrm{H^+}]^2}{K_{a1}K_{a2}}\right)}$$

### QA5.5
#### Solution
Entre pH 8 et 8,3, l'espèce carbonée dominante est $\mathrm{HCO_3^-}$. En présence de $\mathrm{CO_2}$ dissous ($\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3}$), la dissolution des coraux s'écrit :

$$\boxed{\mathrm{CaCO_3(s) + CO_2(aq) + H_2O(l) \rightleftharpoons Ca^{2+}(aq) + 2\,HCO_3^-(aq)}}$$

**A6 — Calcination du carbonate de calcium (document 3)**

### QA6.1
#### Solution
$$\boxed{\mathrm{CaCO_3(s) \xrightarrow{\Delta} CaO(s) + CO_2(g)}}$$

(dégagement gazeux de $\mathrm{CO_2}$, cf. document 3).

### QA6.2
#### Solution
Espèces : $\mathrm{CaCO_3}$, $\mathrm{CaO}$, $\mathrm{CO_2}$ ($C = 3$ constituants, une relation d'équilibre $r = 1$) ; phases : 2 solides + 1 gaz ($\varphi = 3$). Variance :

$$\boxed{v = C + 2 - r - \varphi = 3 + 2 - 1 - 3 = 1}$$

Conclusion : le système est **monovariant** ; à pression fixée (isobare), il devient invariant ($v = 0$) : les trois phases ne coexistent en équilibre qu'à **une seule température** pour une pression donnée (à 1 bar, vers 1 000 K, voir QA6.3).

### QA6.3
#### Solution
À 1 000 K, d'après la table 1 :

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{CaO}) + \Delta_f H^\circ(\mathrm{CO_2}) - \Delta_f H^\circ(\mathrm{CaCO_3})$$

$$\boxed{\Delta_r H^\circ = -600 - 350 + 1100 = +150\ \mathrm{kJ\,mol^{-1}}}$$

$$\Delta_r S^\circ = S_m^\circ(\mathrm{CaO}) + S_m^\circ(\mathrm{CO_2}) - S_m^\circ(\mathrm{CaCO_3})$$

$$\boxed{\Delta_r S^\circ = 105 + 270 - 225 = +150\ \mathrm{J\,K^{-1}\,mol^{-1}}}$$

Signes : réaction **endothermique** (rupture de liaisons, apparition d'un gaz) et **entropie positive** (production d'un gaz, $\Delta n_{\mathrm{gaz}} = +1$). Bilan : $\Delta_r G^\circ(1000\ \mathrm{K}) = 150000 - 1000\times 150 = 0$ : 1 000 K est la température d'équilibre à l'état standard. **Optimisation** : comme $\Delta_r H^\circ > 0$, augmenter $T$ déplace l'équilibre dans le sens direct (van't Hoff : $d\ln K/dT = \Delta_r H^\circ/RT^2 > 0$) ; diminuer la pression partielle de $\mathrm{CO_2}$ (tirage, balayage de gaz) déplace aussi l'équilibre vers la droite (Le Chatelier).

### QA6.4
#### Solution
**Non.** La réaction est endothermique ($\Delta_r H^\circ \approx +150\ \mathrm{kJ\,mol^{-1}}$ à 1 000 K) : en réacteur adiabatique, aucune chaleur n'est fournie de l'extérieur, donc si la réaction démarrait, elle absorberait de la chaleur au milieu et la température chuterait sous la température d'équilibre, ce qui l'arrêterait. Partant de 300 K, on ne peut pas atteindre ni maintenir 1 000 K par la seule réaction : il faut un **apport de chaleur externe** (combustion du charbon/bois du four, cf. document 3).

### QA6.5
#### Solution
En supposant $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendants de $T$ :

$$\Delta_r G^\circ(T) \approx \Delta_r H^\circ - T\,\Delta_r S^\circ = 150000 - 150\,T\ \mathrm{(J\,mol^{-1})}$$

À l'équilibre avec une phase gazeuse de $\mathrm{CO_2}$ à 1 bar, $\Delta_r G^\circ = 0$, soit :

$$T_{\mathrm{eq}} = \frac{\Delta_r H^\circ}{\Delta_r S^\circ} = \frac{150000}{150} = 1000\ \mathrm{K}$$

Pour que la calcination ait lieu à 1 bar ($P_{\mathrm{CO_2}} = 1$ bar), il faut $\Delta_r G^\circ < 0$, donc **$T > 1000\ \mathrm{K}$** : c'est pourquoi le chaufournier doit maintenir une température supérieure à 1 000 K (document 3). (Les températures de fusion données, $T_{\mathrm{fus}}(\mathrm{CaCO_3}) = 1100\ \mathrm{K}$ et $T_{\mathrm{fus}}(\mathrm{CaO}) = 2850\ \mathrm{K}$, confirment que tout reste solide.)

### QA6.6
#### Solution
Le document 3 décrit le **four à chaux** : alimentation en pierre calcaire par le gueulard (haut), lits alternés de pierre et de charbon, feu entretenu au pied, température maintenue au-dessus de 1 000 K, récupération de la chaux vive par l'ébraisoir (bas), puis extinction à l'eau. Les transformations chimiques :

- calcination (endothermique, d'où l'apport de combustible) :

$$\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}\qquad \Delta_r H^\circ = +150\ \mathrm{kJ\,mol^{-1}}$$

- extinction de la chaux vive (forte libération de chaleur, fosse remplie d'eau) :

$$\mathrm{CaO(s) + H_2O(l) \rightarrow Ca(OH)_2(s)}$$

- carbonatation (prise du mortier, exothermique) :

$$\mathrm{Ca(OH)_2(s) + CO_2(g) \rightarrow CaCO_3(s) + H_2O(l)}$$

Avec la table 1, la réaction $\mathrm{CaO(s) + CO_2(g) \rightarrow CaCO_3(s)}$ a pour enthalpie :

$$\Delta_r H^\circ = -1100 + 600 + 350 = \boxed{-150\ \mathrm{kJ\,mol^{-1}}}$$

(la carbonatation est l'exothermique inverse de la calcination). Limite : les mots écrits en gras dans le document 3 ne sont pas conservés par l'extraction texte (voir la revue).

## Partie B — Synthèses de fragments de l'amphidinol 3

**B1 — Synthèse à partir du (−)-menthol (document 4)**

**Étude stéréochimique du (−)-menthol**

### QB1.1
#### Solution
Le (−)-menthol est le 2-isopropyl-5-méthylcyclohexan-1-ol. Sa conformation la plus stable est la **chaise du cyclohexane avec les trois substituants (OH en C1, isopropyle en C2, méthyle en C5) tous en position équatoriale** :

```text
            CH3 (équatorial)
             |
        C5——C4
       /      \
     C6       C3
       \      /
        C1——C2
        |     |
     OH(éq) iPr(éq)
```

Cette conformation all-équatoriale minimise les interactions 1,3-diaxiales (le groupe isopropyle, très encombrant, y est gagnant).

### QB1.2
#### Solution
Le symbole (−) signifie que la molécule est **lévogyre** : son pouvoir rotatoire $[\alpha]_D$ est négatif (rotation de la lumière polarisée vers la gauche) ; c'est une propriété physique mesurée, indépendante de la configuration absolue. Le (−)-menthol a pour descripteurs stéréochimiques :

$$\boxed{(1R,\,2S,\,5R)\ \text{pour les carbones C1, C2 et C5}}$$

(priorités CIP : en C1, $\mathrm{OH} > \mathrm{C2} > \mathrm{C6} > \mathrm{H}$ ; en C2, $\mathrm{C1} > i\mathrm{Pr} > \mathrm{C3} > \mathrm{H}$ ; en C5, $\mathrm{C6} > \mathrm{C4} > \mathrm{CH_3} > \mathrm{H}$).

**Préparation du (+)-(RS)-méthyl-para-tolylsulfoxyde 1**

### QB1.3
#### Solution
Le composé 1 est $\mathrm{CH_3{-}S(O){-}C_6H_4{-}CH_3\ (para)}$. En convention de Cram (soufre tétraédrique) : le doublet non liant de S est en arrière (hachuré), O est en avant (coin plein), les groupes $p$-tolyle et méthyle sont dans le plan ; avec les priorités CIP du document 4 ($\mathrm{O} > p\mathrm{-Tol} > \mathrm{Me} >$ doublet « xx »), la séquence $\mathrm{O \to p\!{-}Tol \to Me}$ vue doublet derrière est antihoraire : descripteur **RS**, d'où le (+)-(RS) du composé 1.

```text
          O
          |
   p-Tol—S—Me
          |
        (xx)   [doublet en arrière]
```

**Moment dipolaire** : la liaison $\mathrm{S{=}O}$ est très polarisée vers O (électronégativité 3,44 contre 2,58 pour S) ; le soufre étant pyramidal (géométrie tétraédrique avec le doublet non liant), les moments des liaisons ne se compensent pas et le doublet contribue au moment : le sulfoxyde possède un **fort moment dipolaire** (quelques D, cf. DMSO $\mu \approx 4\ \mathrm{D}$), dirigé grossièrement suivant l'axe S=O.

### QB1.4
#### Solution
Par analogie avec un acide carboxylique traité par $\mathrm{SOCl_2}$ (formation d'un chlorure d'acyle), l'acide $p$-toluènesulfinique $\mathrm{CH_3C_6H_4SO_2H}$ donne le **chlorure de sulfinyle** :

$$\boxed{\mathrm{CH_3{-}C_6H_4{-}SOCl}\ \text{(chlorure de 4-méthylbenzènesulfinyle, } C_7H_7SOCl\text{)}}$$

### QB1.5
#### Solution
Le para-toluènesulfinate de menthyle 3 est l'ester sulfinate formé par réaction de 2 avec le (−)-menthol (la pyridine capte HCl) :

$$\boxed{\mathrm{CH_3{-}C_6H_4{-}S(O){-}O{-}menthyle}}$$

Mécanisme (analogue à celui d'un chlorure d'acyle + alcool) : attaque nucléophile de l'oxygène de l'alcool sur le soufre électrophile de 2 (addition) → intermédiaire tétraédrique au soufre ; élimination de $\mathrm{Cl^-}$ (reformation de $\mathrm{S{=}O}$) ; déprotonation par la pyridine. La pyridine ($pK_a$ du couple pyridinium/pyridine ≈ 5) est assez basique pour capter HCl mais **ne déprotonne pas l'alcool** ($pK_a$ 16–18) : la réaction passe par addition-élimination, pas par alcoolate. Le soufre devenant stéréogène, on obtient un mélange des deux stéréoisomères (SS) et (SR).

### QB1.6
#### Solution
Les deux stéréoisomères de 3 sont des **diastéréoisomères** (le fragment menthyle est chiral et de configuration fixée) : ils n'ont pas les mêmes propriétés physiques, notamment pas la même solubilité dans la propanone. Le moins soluble, le (−)-(SS), **cristallise** dans la propanone tandis que l'autre reste en solution : c'est une séparation de diastéréoisomères par cristallisation (procédé d'Andersen).

### QB1.7
#### Solution
Il faut remplacer le groupe O-menthyle par un groupe méthyle, c'est-à-dire former une liaison C–S : on retient l'**iodure de méthylmagnésium** $\mathrm{CH_3MgI}$. Par analogie avec l'addition d'un organomagnésien sur un ester (attaque du carbanion $\mathrm{CH_3^-}$ sur l'atome électrophile, avec départ du groupe alcoolate), $\mathrm{CH_3^-}$ attaque le soufre électrophile du sulfinate 3 et le groupe mentholate s'en va : on obtient le sulfoxyde 1. L'iodométhane $\mathrm{CH_3I}$, lui, est un électrophile (réaction SN2 avec un nucléophile) : il ne peut pas créer la liaison C–S sur le sulfinate.

**Transformation du (+)-(RS)-méthyl-para-tolylsulfoxyde 1 — étude du solide ionique 4**

### QB1.8
#### Solution
La saponification de la γ-butyrolactone ($C_4H_6O_2$) par $\mathrm{NaOH}$ ouvre le cycle ester et donne le carboxylate de sodium de l'acide 4-hydroxybutanoïque :

$$\boxed{4 = \mathrm{HO{-}CH_2{-}CH_2{-}CH_2{-}COO^-Na^+}\ \text{(4-hydroxybutanoate de sodium, } C_4H_7O_3Na\text{)}}$$

### QB1.9
#### Solution
C'est le **proton de l'alcool** $\mathrm{OH}$ (proton échangeable) qui n'est pas observé en RMN $^1\mathrm{H}$ dans $\mathrm{D_2O}$ :

$$\mathrm{R{-}OH + D_2O \rightleftharpoons R{-}OD + HDO}$$

Le proton acide est remplacé par un deutérium (non observé en RMN du proton).

### QB1.10
#### Solution
- bande large vers $3320\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{O{-}H})$ de l'alcool (large à cause des liaisons hydrogène) ;
- bande vers $2950\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{C{-}H})$ aliphatiques ;
- bande vers $1560\ \mathrm{cm^{-1}}$ : $\nu_{as}(\mathrm{COO^-})$ du carboxylate. Cette fréquence est **faible** parce que, dans l'ion carboxylate, la résonance délocalise la charge négative sur les deux oxygènes : les deux liaisons C–O sont équivalentes, d'ordre 1,5, donc plus faibles qu'une liaison $\mathrm{C{=}O}$ (qui absorbe vers 1710–1750 cm⁻¹).

### QB1.11
#### Solution
Chaîne de 4 : $\mathrm{COO^-{-}CH_2(H_b){-}CH_2(H_a){-}CH_2(H_c){-}OH}$.

- $H_c$ : $\delta = 3{,}8$ ppm, triplet ($J = 6{,}1$ Hz), 2 H → $\mathrm{CH_2{-}OH}$ (gamme 3,3–3,7 ppm du tableau, voisin de 3,8) ; couplé aux deux protons $H_a$ (règle du $n+1$ : triplet) ;
- $H_b$ : $\delta = 2{,}5$ ppm, triplet ($J = 7{,}5$ Hz), 2 H → $\mathrm{CH_2{-}COO^-}$ (gamme 2,0–3,0 ppm) ; couplé aux deux $H_a$ → triplet ;
- $H_a$ : $\delta = 1{,}8$ ppm, multiplet, 2 H → $\mathrm{CH_2}$ central ; couplé à 2 $H_b$ ($J = 7{,}5$ Hz) et 2 $H_c$ ($J = 6{,}1$ Hz), avec deux constantes différentes → **multiplet** (et non un simple quintuplet).

**Transformations de 4**

### QB1.12
#### Solution
L'ion carboxylate de 4 réagit avec l'iodométhane par **substitution nucléophile bimoléculaire (SN2)** : le doublet de l'oxygène de $\mathrm{COO^-}$ attaque le carbone de $\mathrm{CH_3I}$, la liaison C–I se rompt :

$$\boxed{5 = \mathrm{CH_3OOC{-}CH_2{-}CH_2{-}CH_2{-}OH}\ \text{(4-hydroxybutanoate de méthyle)}}$$

### QB1.13
#### Solution
Le gaz dégagé est le **dihydrogène** $\mathrm{H_2}$ : $\mathrm{NaH}$ est une base très forte ($pK_a(\mathrm{H_2}) \approx 35$) qui déprotonne quantitativement l'alcool ($pK_a \approx 16$-18) :

$$\mathrm{R{-}OH + NaH \rightarrow R{-}O^-Na^+ + H_2 \uparrow}$$

Rôle de $\mathrm{NaH}$ : former l'**alcoolate** (nucléophile) dans le DMF anhydre, sans toucher à l'ester. **Non**, on ne peut pas utiliser $\mathrm{NaOH}$ : en milieu hydroalcoolique, $\mathrm{OH^-}$ saponifierait l'ester méthylique de 5 (hydrolyse basique de l'ester) ; il faut une base forte en milieu aprotique.

### QB1.14
#### Solution
Suite proposée à partir du 4-bromophénol :

1. **Méthylation du phénol** : 4-bromophénol + $\mathrm{CH_3I}$ (iodométhane), $\mathrm{K_2CO_3}$, acétone (chauffage) → 1-bromo-4-méthoxybenzène ;
2. **Métallation** : Mg en copeaux dans l'éther anhydre (ou échange halogène–métal par $n\mathrm{BuLi}$, THF, basse température) → bromure de 4-méthoxyphénylmagnésium $\mathrm{CH_3O{-}C_6H_4{-}MgBr}$ ;
3. **Hydroxyméthylation** : addition du réactif de Grignard sur le paraformaldéhyde $(\mathrm{CH_2O})_n$ (puis hydrolyse) → alcool 4-méthoxybenzylique $\mathrm{CH_3O{-}C_6H_4{-}CH_2OH}$ ;
4. **Chloration** : $\mathrm{SOCl_2}$ (ou $\mathrm{PCl_3}$, ou $\mathrm{HCl/ZnCl_2}$) → chlorure de 4-méthoxybenzyle $\mathrm{CH_3O{-}C_6H_4{-}CH_2Cl}$.

**Addition du sulfoxyde 1 sur l'ester 6**

### QB1.15
#### Solution
Les protons acides de 1 sont les **trois protons du groupe méthyle porté par le soufre** ($\mathrm{CH_3{-}S(O){-}Ar}$). Le carbanion formé, $\mathrm{^-CH_2{-}S(O){-}Ar}$, est stabilisé par le groupe sulfinyle : résonance $\mathrm{^-CH_2{-}S(O)Ar \leftrightarrow CH_2{=}S(O^-)Ar}$, la charge négative étant délocalisée sur l'oxygène (document 4 : les sulfoxydes stabilisent les charges négatives en α de $\mathrm{S{=}O}$). C'est pourquoi la LDA ($pK_a$ de la diisopropylamine ≈ 36) peut les arracher.

### QB1.16
#### Solution
Mécanisme (analogie avec la réactivité des composés carbonylés : addition nucléophile sur $\mathrm{C{=}O}$ de l'ester, puis élimination) :

1. La LDA déprotonne le $\mathrm{CH_3}$ de 1 → carbanion $\mathrm{^-CH_2{-}S(O){-}Tol}$ ;
2. addition du carbanion sur le carbone carbonyle de l'ester 6 $\mathrm{MeOOC{-}CH_2CH_2CH_2{-}OPMB}$ → intermédiaire tétraédrique (alcoolate) ;
3. élimination de $\mathrm{MeO^-}$ → cétone 7 (puis hydrolyse) :

$$\boxed{7 = \mathrm{Tol{-}S(O){-}CH_2{-}CO{-}CH_2{-}CH_2{-}CH_2{-}OPMB}}$$

(avec $\mathrm{Tol} = p\mathrm{-CH_3C_6H_4}$ et $\mathrm{PMB} = p\mathrm{-CH_3OC_6H_4CH_2}$).

Représentation de Cram de 7 : le soufre, stéréogène, porte O, Tol, $\mathrm{CH_2CO\cdots}$ et le doublet non liant ; la réaction n'ayant pas touché le soufre, la configuration **(RS) de 1 est conservée** dans 7.

### QB1.17
#### Solution
Le DIBAL-H réduit la cétone de 7 en alcool secondaire. D'après les IR : disparition de la bande à $1711\ \mathrm{cm^{-1}}$ ($\nu(\mathrm{C{=}O})$ cétone), apparition d'une bande large vers $3400\ \mathrm{cm^{-1}}$ ($\nu(\mathrm{O{-}H})$), persistance de la bande intense à $1030\ \mathrm{cm^{-1}}$ ($\nu(\mathrm{S{=}O})$) :

$$\boxed{8 = \mathrm{Tol{-}S(O){-}CH_2{-}CH(OH){-}CH_2{-}CH_2{-}CH_2{-}OPMB}}$$

La réduction crée un nouveau centre stéréogène (carbinol) : avec le soufre déjà stéréogène, on obtient un **mélange de deux diastéréoisomères 8**.

### QB1.18
#### Solution
Par le **réarrangement de Pummerer** (document 4 : activation de $\mathrm{S{=}O}$ par $\mathrm{Ac_2O}$ au reflux de l'acide éthanoïque, ion thionium, attaque de l'acétate puis hydrolyse), le carbone en α du soufre de 8 (le $\mathrm{CH_2}$) devient un aldéhyde :

$$\boxed{9 = \mathrm{OHC{-}CH(OH){-}CH_2{-}CH_2{-}CH_2{-}OPMB}}$$

(2-hydroxy-5-[(4-méthoxybenzyl)oxy]pentanal), précurseur du fragment C17–C21 de l'amphidinol 3.

**B2 — Synthèse à partir de l'acide (+)-camphosulfonique**

**Transformation de l'acide (+)-camphosulfonique (10 → 11 → 12 → 13 → 14)**

### QB2.1
#### Solution
La transformation de la sulfonimine 10 en sultame 11 est une **cyclisation intramoléculaire de type réaction ène** (analogie avec les réactions connues sur les doubles liaisons C=C/C=N : réaction ène, hydroamination intramoléculaire). Conditions opératoires : **chauffage au reflux d'un solvant anhydre (toluène)**, avec éventuellement un catalyseur acide (APTS) et élimination de l'eau (Dean–Stark), ou catalyse par un acide de Lewis. (Structure exacte de 10/11 sur figure, image non OCRisée — limite signalée dans la revue.)

### QB2.2
#### Solution
$\mathrm{NaH}$ déprotonne le N–H de la sultame 11 (amidure), qui réagit avec un **halogénure d'alkyle $\mathrm{R{-}X}$** par SN2 : N-alkylation de la sultame, donnant 12. Le réactif organique est donc un halogénure d'alkyle $\mathrm{R{-}X}$ (formule topologique $\mathrm{R{-}X}$ ; le groupe R précis se lit sur la figure, image non OCRisée — limite signalée dans la revue).

### QB2.3
#### Solution
La LDA déprotonne le carbone en α du groupe $\mathrm{SO_2}$ de la sultame 12 (proton acide, cf. document 4) ; le carbanion réagit avec le 1-bromoprop-2-ène (bromure d'allyle, $\mathrm{CH_2{=}CH{-}CH_2Br}$) par SN2. Le composé 13 est donc la sultame 12 **alkylée en α par un groupe allyle** :

$$\boxed{13 = 12\ \text{substituée par } \mathrm{-CH_2{-}CH{=}CH_2}\ \text{sur le carbone en } \alpha\ \text{de } \mathrm{SO_2}}$$

### QB2.4
#### Solution
L'acide (+)-camphosulfonique est un produit naturel **énantiomériquement pur** : sa transformation en sultame chirale fournit un **auxiliaire chiral rigide** (squelette camphre) qui induit la stéréosélectivité de l'alkylation par LDA/bromure d'allyle (un seul diastéréoisomère 13 majoritaire), puis, après clivage de l'auxiliaire, l'alcool 14 énantiomériquement enrichi — précurseur du fragment C14–C24 de l'amphidinol 3.

**Métathèse et orbitales moléculaires du carbène métallique (document 5)**

### QB2.5
#### Solution
14 est un diène porteur d'une double liaison terminale (issue du groupe allyle de 13 ; structure complète sur figure, image). La métathèse croisée avec un **alcène terminal fonctionnalisé $\mathrm{CH_2{=}CH{-}X}$**, où X est le groupe (ester pivalate) qui apparaît à l'extrémité du fragment C14–C24 (figure), échange les groupes méthylène et fournit la double liaison interne du fragment :

$$\boxed{\text{réactif} = \mathrm{CH_2{=}CH{-}X}\ \text{(alcène terminal porteur du groupe X lu sur la figure du fragment)}}$$

La formule topologique exacte de X (ester pivalate) se lit sur la figure du fragment C14–C24 (image non OCRisée — limite signalée dans la revue).

### QB2.6
#### Solution
Mécanisme de Chauvin (figure 5.1) : $\mathrm{M{=}CH_2}$ + $\mathrm{R_1CH{=}CH_2}$ → métallacyclobutane M1 → $\mathrm{M{=}CHR_1}$ + **A** ; puis $\mathrm{M{=}CHR_1}$ + $\mathrm{R_2CH{=}CH_2}$ → métallacyclobutane **M3** → $\mathrm{R_1CH{=}CHR_2}$ (fragment) + $\mathrm{M{=}CH_2}$ ; de même $\mathrm{M{=}CH_2}$ + $\mathrm{R_2CH{=}CH_2}$ → M2 → $\mathrm{M{=}CHR_2}$ + **B**. Les coproduits sont à chaque fois le méthylène libéré sous forme d'éthylène :

$$\boxed{\mathrm{A = B = CH_2{=}CH_2}\ \text{(éthène)}}$$

$$\boxed{\mathrm{M3 = \text{métallacyclobutane à 4 sommets } M{-}CHR_1{-}CH_2{-}CHR_2}}$$

### QB2.7
#### Solution
Diagramme des OM de $\mathrm{H_2}$ (deux OA 1s) : combinaison linéaire en phase → OM **σ de type V** (vallée : énergie abaissée par rapport aux OA, **liante** — recouvrement constructif, densité électronique entre les deux noyaux) ; combinaison hors phase → OM **σ\* de type S** (sommet : énergie élevée, **antiliaiante** — recouvrement destructeur, nœud entre les noyaux). Configuration : $(\sigma)^2(\sigma^*)^0$.

### QB2.8
#### Solution
Dans le repère de la figure 5.2 (H de $\mathrm{H_2}$ dans le plan $(yz)$, plan $(xz)$ bissecteur, axe $z$ = axe $C_2$) : $\sigma_{\mathrm{H_2}}$ est de symétrie $a_1$, $\sigma^*_{\mathrm{H_2}}$ de symétrie $b_2$. Les OA du carbone pouvant interagir (même symétrie, recouvrement non nul) :

- avec $\sigma_{\mathrm{H_2}}$ ($a_1$) : **$2s$ et $2p_z$** du carbone ($a_1$) ;
- avec $\sigma^*_{\mathrm{H_2}}$ ($b_2$) : **$2p_y$** du carbone ($b_2$) ;
- **$2p_x$** ($b_1$, perpendiculaire au plan moléculaire) : aucune OM de $\mathrm{H_2}$ n'a cette symétrie → $2p_x$ reste **non liante**.

### QB2.9
#### Solution
$\mathrm{CH_2}$ possède 8 électrons de valence. Dans la construction par fragments retenue (carbene singulet, comme sur la figure 5.2) :

$$\boxed{(1a_1)^2\,(2a_1)^2\,(1b_2)^2\,(3a_1)^2\,(1b_1)^0}$$

(remarque : l'état fondamental réel du méthylène libre est le triplet $^3B_1$ $(1b_1)^1(3a_1)^1$, mais la construction des OM frontalières du carbène retenue ici est celle du singulet). Les orbitales frontalières du carbène sont :

$$\boxed{\mathrm{HO} = 3a_1\ \text{(doublet non liant, type } sp^2)\qquad \mathrm{BV} = 1b_1\ \text{(} 2p_x \text{ vide)}}$$

### QB2.10
#### Solution
Le métal M est sur l'axe $z$ (liaison $\mathrm{M{=}CH_2}$ suivant $z$) :

- la **HO du carbène** $3a_1$ (symétrie $a_1$, σ) recouvre non nullment l'orbitale **$d_{z^2}$** du métal ($a_1$) ;
- la **BV du carbène** $1b_1$ ($2p_x$ du carbone, symétrie $b_1$) recouvre non nullment l'orbitale **$d_{xz}$** du métal ($b_1$).

### QB2.11
#### Solution
$\psi_2$ et $\psi_3$ sont construites à partir du couple ($3a_1$ du carbène, $d_{z^2}$ du métal) : $\psi_2$ = combinaison **liante** (mêmes signes), $\psi_3$ = combinaison **antiliaire** :

$$\boxed{\psi_3 \propto d_{z^2} - \lambda\,3a_1\quad (\lambda > 0)}$$

Représentation conventionnelle : lobe $d_{z^2}$ du métal dirigé vers le carbone, en **opposition de phase** avec le lobe $3a_1$ du carbone (nœud entre M et C). Le niveau $d$ étant situé au-dessus de $3a_1$ (hypothèse de l'énoncé : $E(3a_1) < E(d) < E(1b_1)$), $\psi_3$ est surtout localisée sur le **métal** (gros lobe $d_{z^2}$, petit lobe $3a_1$ de signe opposé sur le carbone).

### QB2.12
#### Solution
La cycloaddition [2+2] entre l'éthène et $\mathrm{M{=}CH_2}$ résulte de **deux recouvrements frontaux simultanés** :

```text
        éthène C=C (plan au-dessus de M=CH2)
        π (HO, occupée)  →  ψ3 (BV du carbène métallique, lobe d_z2 sur M, vide)
        π* (BV, vide)    ←  ψ2 (HO du carbène métallique, lobe 3a1 sur le C de CH2, occupée)
```

- recouvrement **HO(ψ₂) → BV(π* de l'éthène)** : le lobe $3a_1$ du carbone du carbène (phase +) recouvre le lobe de même signe de $\pi^*$ de l'éthène du même côté (donation σ) ;
- recouvrement **HO(π de l'éthène) → BV(ψ₃)** : le lobe $\pi$ de l'éthène recouvre le lobe $d_{z^2}$ du métal de $\psi_3$ (rétrodonation).

Grâce aux orbitales $d$ du métal (qui lèvent l'interdit de symétrie de la cycloaddition [2+2] purement organique), les deux recouvrements sont constructifs : la cycloaddition [2+2] est possible.

## Bilan

- **Partie A — calcium** : noyau $^{40}_{20}\mathrm{Ca}$ (20 p, 20 n), configuration $[\mathrm{Ar}]4s^2$ (colonne 2, période 4) ; désintégration d'ordre 1, $k = \ln 2/T$ ; datation K-Ar : $P_K(t) = P_K(0)e^{-(k_1+k_2)t}$, $P_{Ar} = \frac{k_2}{k_1+k_2}(P_K(0)-P_K(t))$, et $t \simeq \frac{1}{k_2}\frac{P_{Ar}}{P_K}$ → âge d'Okote ≈ $1{,}6\times 10^6$ ans ; CFC : coordinence 12, 4 atomes/maille, $R = a\sqrt{2}/4 \approx 198$ pm, 4 sites octaédriques et 8 sites tétraédriques par maille ; Ca–Mg : pas de solution solide ($\Delta R/R = 25\ \% > 15\ \%$) mais composé défini $\mathrm{CaMg_2}$ ($w = 0{,}55$) ; diagramme : I = L, II = L + Ca, III = Ca + CaMg₂, IV = CaMg₂ + Mg, eutectiques E1 (445 °C) et E2 (516 °C), courbe d'analyse thermique de $w = 0{,}35$ (liquidus, plateau à 445 °C, pentes justifiées par les $C_p$ et chaleurs latentes) ; excès de Ca défavorable pour Mg pur ; $\mathrm{CaCO_3}$ : $\mathrm{CO_3^{2-}}$ plan (résonance), $s = \sqrt{K_s} \approx 6\ \mathrm{mg/L}$, solubilité augmentée par baisse de pH, $s^2 = K_s(1 + h/K_{a2} + h^2/(K_{a1}K_{a2}))$, réaction avec $\mathrm{CO_2}$ : $\mathrm{CaCO_3 + CO_2 + H_2O \rightleftharpoons Ca^{2+} + 2HCO_3^-}$ ; calcination : $v = 1$, $\Delta_r H^\circ = +150\ \mathrm{kJ/mol}$, $\Delta_r S^\circ = +150\ \mathrm{J/K/mol}$ à 1 000 K, $T_{eq} = 1000$ K donc four > 1 000 K, réaction non auto-entretenue en adiabatique.
- **Partie B — amphidinol 3** : (−)-menthol = (1R,2S,5R), conformation chaise all-équatoriale ; sulfoxyde chiral (RS), fort moment dipolaire (S=O polaire + pyramide) ; chlorure de sulfinyle, sulfinate de menthyle (addition-élimination, pyridine), séparation des diastéréoisomères par cristallisation, méthylation par $\mathrm{CH_3MgI}$ (Andersen) ; 4-hydroxybutanoate de sodium (RMN/IR), méthylation SN2 par $\mathrm{CH_3I}$, déprotonation par NaH ($\mathrm{H_2}$), protection PMB ; carbanion α du sulfoxyde (stabilisé par $\mathrm{S{=}O}$), addition sur l'ester → cétone 7, réduction DIBAL-H → alcool 8 (2 diastéréoisomères), réarrangement de Pummerer → aldéhyde 9 ; camphosulfonique → auxiliaire chiral (sultame d'Oppolzer), alkylation diastéréosélective par LDA/allyle → 13, métathèse croisée (mécanisme de Chauvin, coproduit éthylène, métallacyclobutane M3) ; OM : $\mathrm{H_2}$ (σ V liante / σ\* S antiliante), fragments CH₂ ($2s, 2p_z \leftrightarrow \sigma_{H_2}$ ; $2p_y \leftrightarrow \sigma^*_{H_2}$ ; $2p_x$ non liant), carbène singulet HO = $3a_1$, BV = $1b_1$ ; métal : $d_{z^2} \leftrightarrow 3a_1$ (→ ψ₂ liante, ψ₃ antiliante), $d_{xz} \leftrightarrow 1b_1$ ; [2+2] expliquée par les deux recouvrements HO(ψ₂)–BV(éthène) et HO(éthène)–BV(ψ₃).
- **Limites** : structures et figures non OCRisées (partie B, figure 1, figure 5.2, mots en gras du document 3) → méthodes données, réponses déductibles du texte, aucune valeur inventée (voir la revue).
