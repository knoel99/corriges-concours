# CCINP PC — Chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique — filière PC du concours CCINP, session 2015 (PCCH007), durée 4 h, **calculatrices interdites**. Le sujet comporte **deux parties indépendantes** et **55 questions**, cinq documents et une page de données numériques (page 14 : rayons métalliques, paramètre de maille, masses molaires, $N_A$, $R$, températures de fusion, enthalpies standard de formation et entropies molaires à 1 000 K, $K_s$ de $\mathrm{CaCO_3}$, $K_{a1}$, $K_{a2}$, $K_e$, tables RMN $^1\mathrm{H}$ et IR). Toute réponse doit être justifiée.

**Découpage et notions mobilisées** :

- **Partie A — Autour du calcium** (QA1.1 à QA6.6, 25 questions) : atomistique (configuration électronique, noyau) ; cinétique nucléaire d'ordre 1 et datation K-Ar à deux modes de désintégration (document 1) ; cristallochimie de la maille CFC (coordinence, sites interstitiels, règle de Hume-Rothery) ; diagramme binaire isobare Ca–Mg (figure 1 : composé défini $\mathrm{CaMg_2}$, eutectiques E1 et E2, courbe d'analyse thermique, variance) ; solubilité de $\mathrm{CaCO_3}$ (produit de solubilité, effet du pH, couples de l'acide carbonique, document 2) ; calcination (thermochimie à 1 000 K, variance, four à chaux, document 3).
- **Partie B — Synthèses de fragments de l'amphidinol 3** (QB1.1 à QB2.12, 30 questions) : stéréochimie du (−)-menthol (Cram, descripteurs R/S) ; chimie des sulfoxydes (document 4 : inversion difficile au soufre, descripteur RS, carbanions α stabilisés, réarrangement de Pummerer) ; spectroscopies RMN $^1\mathrm{H}$ et IR appliquées à une séquence de synthèse (lactone → ester → éther PMB → cétone → alcool → aldéhyde) ; auxiliaire chiral camphosulfonique (sultame d'Oppolzer), alkylation diastéréosélective, réaction de métathèse (mécanisme de Chauvin, document 5) ; construction des OM frontalières d'un carbène métallique $\mathrm{M{=}CH_2}$ par la méthode des fragments et cycloaddition [2+2].

**Difficulté et gestion du temps** : 4 h pour 55 questions (de nombreuses questions indépendantes dans chaque partie) : il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite (QA2.4 âge d'Okote, QA3.2 rayon, QA5.2 solubilité, QA6.3 grandeurs thermodynamiques). **Questions abordables à ne pas manquer** : QA1.1–QA1.2, QA2.1, QA3.2–QA3.3, QA5.1–QA5.3, QA6.1–QA6.3, QB1.8–QB1.11 (spectres), QB2.7–QB2.10 (OM). Les questions appuyées sur les structures dessinées (partie B) se traitent par la méthode et le texte.

**Limite de la source** : extraction texte sans OCR ; les structures organiques (menthol, composés 1–14, fragments), la figure 1 (diagramme Ca–Mg) et la figure 5.2 (diagrammes d'OM) sont des images ou des positionnements textuels. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Partie A — Autour du calcium

Cette partie enchaîne atomistique, radioactivité, cristallochimie, diagramme binaire, solubilité et thermochimie — six sous-parties largement indépendantes. **Rappels de cours** : désintégration d'ordre 1 ($dN/dt = -kN$, $T = \ln 2/k$) ; maille CFC (coordinence 12, 4 atomes/maille, contact suivant la diagonale de face $a\sqrt{2} = 4R$, 4 sites octaédriques et 8 tétraédriques) ; variance $v = C + 2 - r - \varphi$ ; produit de solubilité $K_s$ et équilibre de dissolution ; thermochimie $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$, van't Hoff.

**A1 — Atomistique**

### QA1.1
> [!INDICATION]
> Z est le nombre de protons ; le nombre de nucléons A = Z + N donne le nombre de neutrons.

#### Solution
Pour $^{40}_{20}\mathrm{Ca}$ : $Z = 20$ protons et $N = A - Z = 40 - 20 = 20$ neutrons. L'atome neutre comporte 20 électrons.

$$\boxed{20\ \text{protons et } 20\ \text{neutrons (et } 20\ \text{électrons)}}$$

### QA1.2
> [!INDICATION]
> Remplir les niveaux par la règle de Klechkowski jusqu'à Z = 20 ; les électrons de valence sont ceux de la couche externe.

> [!INDICATION]
> Colonne = nombre d'électrons de valence (pour les éléments du bloc s/p) ; période = numéro de la couche externe.

#### Solution
Configuration électronique fondamentale :

$$\boxed{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2 \quad\text{soit}\quad [\mathrm{Ar}]\,4s^2}$$

Le calcium possède **2 électrons de valence** (les deux électrons $4s$). Il est situé dans la **colonne 2** (famille des alcalino-terreux) et la **4ᵉ période** de la classification périodique.

> [!METHODE]
> Pour un élément du bloc s : colonne = nombre d'électrons sur la couche externe ; période = numéro n de cette couche.

**A2 — Radioactivité et datation K-Ar (document 1)**

Rappel de cours : une désintégration nucléaire est d'ordre 1 ; quand plusieurs modes sont simultanés, les constantes de vitesse s'ajoutent (loi de disparition globale).

### QA2.1
> [!INDICATION]
> Écrire la loi de vitesse d'ordre 1, intégrer, puis utiliser la définition de la demi-vie T (population divisée par deux).

#### Solution
Désintégration nucléaire d'ordre 1 :

$$\frac{dP_M}{dt} = -k\,P_M$$

$$\boxed{P_M(t) = P_M(0)\,e^{-kt}}$$

À la demi-vie $T$, $P_M(T) = P_M(0)/2$, donc $e^{-kT} = 1/2$ :

$$\boxed{k = \frac{\ln 2}{T}}$$

### QA2.2
> [!INDICATION]
> Le potassium 40 disparaît par les deux modes simultanément : écrire dP_K/dt avec les deux constantes, puis intégrer.

#### Solution
Les deux modes (constantes $k_1$ vers $^{40}\mathrm{Ca}$ et $k_2$ vers $^{40}\mathrm{Ar}$) s'ajoutent :

$$\frac{dP_K}{dt} = -(k_1 + k_2)\,P_K$$

$$\boxed{P_K(t) = P_K(0)\,e^{-(k_1+k_2)t}}$$

### QA2.3
> [!INDICATION]
> L'argon 40 n'est produit que par le mode 2 (P_Ar(0) = 0 à la solidification) : écrire dP_Ar/dt = k_2 P_K(t), intégrer, et éliminer l'exponentielle grâce à P_K(t).

#### Solution
$$\frac{dP_{Ar}}{dt} = k_2\,P_K(t) = k_2\,P_K(0)\,e^{-(k_1+k_2)t}$$

$$\boxed{P_{Ar}(t) = \frac{k_2}{k_1+k_2}\left(P_K(0) - P_K(t)\right)}$$

On en déduit la relation (1) du document 1 :

$$\boxed{\frac{P_K(0)}{P_K(t)} = 1 + \frac{k_1+k_2}{k_2}\,\frac{P_{Ar}(t)}{P_K(t)}}$$

### QA2.4
> [!INDICATION]
> Exprimer P_K(0)/P_K(t) avec l'exponentielle, égaler à la relation (1), et utiliser l'approximation e^x − 1 ≈ x pour x ≪ 1.

> [!INDICATION]
> k_2 = ln 2 / T_2 avec T_2 = 11,9×10⁹ ans ; calculer P_Ar/P_K avec les atomes donnés par gramme de cendre.

#### Solution
Comme $P_K(0)/P_K(t) = e^{(k_1+k_2)t}$, la relation (1) donne :

$$e^{(k_1+k_2)t} - 1 = \frac{k_1+k_2}{k_2}\,\frac{P_{Ar}(t)}{P_K(t)}$$

Si le membre de droite est très faible devant 1, $e^{(k_1+k_2)t} - 1 \approx (k_1+k_2)t$, d'où la relation (2) :

$$\boxed{t \simeq \frac{1}{k_2}\,\frac{P_{Ar}(t)}{P_K(t)}}$$

Application numérique (cendres de Okote, par gramme) :

$$k_2 = \frac{0{,}7}{11{,}9\times 10^9\ \mathrm{a}} \approx 5{,}9\times 10^{-11}\ \mathrm{a^{-1}}$$

$$\frac{P_{Ar}}{P_K} = \frac{8{,}3\times 10^{12}}{8{,}6\times 10^{16}} \approx 9{,}7\times 10^{-5}$$

$$\boxed{t \approx \frac{9{,}7\times 10^{-5}}{5{,}9\times 10^{-11}} \approx 1{,}6\times 10^6\ \mathrm{ans}}$$

Vérification : $k_1 = 0{,}7/(1{,}40\times 10^9) = 5{,}0\times 10^{-10}\ \mathrm{a^{-1}}$, donc $\frac{k_1+k_2}{k_2}\frac{P_{Ar}}{P_K} \approx 9{,}5\times 9{,}7\times 10^{-5} \approx 9\times 10^{-4} \ll 1$ : l'approximation est légitime.

> [!PIEGE]
> Ne pas oublier que k_1 + k_2 intervient dans l'exponentielle de P_K(t) mais que la relation approchée finale ne fait intervenir que k_2.

**A3 — Cristallochimie**

Rappel de cours : en CFC, les atomes occupent les 8 coins (1/8 chacun) et les 6 centres de faces (1/2 chacun) → 4 atomes/maille ; contact le long de la diagonale de face.

### QA3.1
> [!INDICATION]
> Projeter sur la face (xOy) : quels atomes voient-on aux coins, au centre, aux milieux d'arêtes, et à quelles côtes z ?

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
> [!INDICATION]
> Coordinence = nombre de plus proches voisins en CFC. Nombre d'atomes par maille = 8×(1/8) + 6×(1/2).

> [!INDICATION]
> Dans la CFC, le contact atome–atome a lieu suivant la diagonale d'une face : écrire a√2 en fonction de R.

#### Solution
En structure CFC, chaque atome a **12 voisins** (coordinence 12). Nombre d'atomes par maille conventionnelle :

$$N = 8\times\frac{1}{8} + 6\times\frac{1}{2} = \boxed{4}$$

Les atomes sont en contact suivant la diagonale d'une face : $a\sqrt{2} = 4R(\mathrm{Ca})$, donc :

$$\boxed{R(\mathrm{Ca}) = \frac{a\sqrt{2}}{4} = \frac{a}{2\sqrt{2}}}$$

Valeur : $R = 560/(2\times 1{,}4) \approx 198\ \mathrm{pm} \approx 200\ \mathrm{pm}$, cohérent avec la donnée $R(\mathrm{Ca}) \approx 200\ \mathrm{pm}$.

### QA3.3
> [!INDICATION]
> Site octaédrique = centre de la maille + milieux des arêtes (compter les parts). Site tétraédrique = positions (1/4,1/4,1/4) et équivalents.

#### Solution
- **Sites octaédriques** : centre de la maille $(1/2, 1/2, 1/2)$ et milieux des 12 arêtes (ex. $(0, 0, 1/2)$) :

$$N_{\mathrm{oct}} = 1 + 12\times\frac{1}{4} = \boxed{4\ \text{par maille}}$$

- **Sites tétraédriques** : positions de type $(1/4, 1/4, 1/4)$ et les 7 équivalents par symétrie :

$$N_{\mathrm{tét}} = \boxed{8\ \text{par maille}}$$

### QA3.4
> [!INDICATION]
> Calculer R(Ca) à partir de a, comparer R(Mg) = 150 pm à R(Ca) en écart relatif (règle de Hume-Rothery : 15 %).

> [!INDICATION]
> Si pas de solution solide, quel type d'alliage reste-t-il ? Convertir w(Mg) = 0,55 en fraction molaire avec les masses molaires.

#### Solution
Rayon calculé pour Ca : $R(\mathrm{Ca}) = a\sqrt{2}/4 = 560\times 1{,}4/4 \approx 198\ \mathrm{pm} \approx 200\ \mathrm{pm}$ (donnée). Écart relatif avec Mg :

$$\frac{|R(\mathrm{Ca}) - R(\mathrm{Mg})|}{R(\mathrm{Ca})} = \frac{200 - 150}{200} = 25\ \% > 15\ \%$$

La règle de Hume-Rothery ($\Delta R/R < 15\ \%$) n'est pas satisfaite : pas de solution solide étendue. De plus, Ca (CFC) et Mg (hexagonal compact) n'ont pas la même structure, alors que leurs valences sont identiques (2). L'alliage Ca–Mg est donc un **alliage à composé défini (intermétallique)** : le solide C du diagramme est $\mathrm{CaMg_2}$, dont la fraction massique en Mg vaut :

$$w(\mathrm{Mg}) = \frac{2\times 24}{40 + 2\times 24} = \frac{48}{88} \approx 0{,}55$$

cohérente avec la position de C sur la figure 1.

> [!METHODE]
> Pour deviner la formule d'un composé défini à partir de w : passer de la fraction massique à la fraction molaire avec les masses molaires.

**A4 — Diagramme de phases calcium-magnésium (figure 1)**

Rappel de cours : diagramme binaire isobare solide-liquide ; domaines monophasés (L) et biphasés ; invariants (eutectique, composé défini) ; variance $v = C + 2 - r - \varphi$ ; à P fixée, un eutectique est invariant (plateau sur la courbe d'analyse thermique) ; règle des moments.

### QA4.1
> [!INDICATION]
> Un solide de fraction massique fixe, différent des deux métaux purs, est un composé défini ; convertir w = 0,55 en composition molaire.

#### Solution
Le solide C de fraction massique $w(\mathrm{Mg}) = 0{,}55$ est un **composé défini (intermétallique)**. Sa composition : $w(\mathrm{Mg}) = 0{,}55$ correspond à une fraction molaire $x_{\mathrm{Mg}} = \frac{0{,}55/24}{0{,}55/24 + 0{,}45/40} \approx \frac{2}{3}$, soit :

$$\boxed{\mathrm{C} = \mathrm{CaMg_2}\ \text{(1 Ca pour 2 Mg)}}$$

### QA4.2
> [!INDICATION]
> Lire les domaines sur la figure 1 : au-dessus du liquidus (I) ; à gauche entre liquidus et E1 (II) ; sous E1 à gauche de C (III) ; à droite de C sous E2 (IV).

> [!INDICATION]
> Quels solides coexistent avec le liquide dans chaque domaine biphasé ?

#### Solution
Lecture des domaines de la figure 1 ($P = 1{,}0$ bar) :

- **I** : liquide homogène L (solution liquide de Ca et Mg) ;
- **II** : $\mathrm{L + Ca(s)}$ (liquide + calcium solide) ;
- **III** : $\mathrm{Ca(s) + CaMg_2(s)}$ (deux solides, sous l'eutectique E1) ;
- **IV** : $\mathrm{CaMg_2(s) + Mg(s)}$ (deux solides, à droite de E2).

Les coins situés entre le liquidus et les horizontales eutectiques, de part et d'autre de C, sont les domaines biphasés $\mathrm{L + CaMg_2(s)}$.

> [!PIEGE]
> Ne pas oublier les domaines L + CaMg₂ de part et d'autre du composé C : le diagramme comporte plus de quatre régions, seules quatre sont étiquetées I–IV.

### QA4.3
> [!INDICATION]
> Pour w = 0,35 (entre E1 et C), suivre le refroidissement vertical : liquidus (précipitation de CaMg₂), puis eutectique E1 à 445 °C (plateau), puis solide.

> [!INDICATION]
> Pente d'un segment de courbe d'analyse thermique = −Q̇/(m C_p) ; en domaine biphasé, la chaleur latente adoucit la pente.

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

> [!PIEGE]
> La valeur T_L se lit sur la figure (entre 445 et 715 °C) ; seule la température du plateau eutectique (445 °C) est donnée dans le texte.

### QA4.4
> [!INDICATION]
> Un excès de Ca place le mélange global dans quel domaine du diagramme après refroidissement ?

#### Solution
**Non.** La réduction $\mathrm{MgO(s) + Ca(l) \rightarrow Mg(l) + CaO(s)}$ fournit du magnésium, mais avec un **excès de calcium** le mélange global après refroidissement se situe dans les domaines riches en Ca de la figure 1 (II puis III) : le magnésium est alors combiné dans $\mathrm{CaMg_2}$ (et dissous dans Ca), et le solide obtenu est un mélange $\mathrm{Ca + CaMg_2}$, **pas de magnésium pur**. Pour obtenir du Mg solide (presque) pur, il faudrait au contraire se placer à très forte teneur en Mg (à droite de E2), ce qui est incompatible avec un excès de Ca.

**A5 — Solubilité du carbonate de calcium (document 2)**

Rappel de cours : VSEPR (trigone plan AX₃) ; résonance de $\mathrm{CO_3^{2-}}$ ; produit de solubilité $K_s = \prod c_i^{\nu_i}$ à l'équilibre de dissolution ; loi de Le Chatelier ; couples acide-base de $\mathrm{H_2CO_3}$ ($K_{a1}$, $K_{a2}$).

### QA5.1
> [!INDICATION]
> Des liaisons C–O identiques dans un ion polyatomique = délocalisation π (formes mésomères équivalentes) ; géométrie VSEPR autour de C.

#### Solution
Les trois liaisons C–O de $\mathrm{CO_3^{2-}}$ étant identiques, la structure de Lewis unique ne suffit pas : il y a **délocalisation (résonance) des électrons π sur les trois liaisons C–O**, chaque liaison ayant un ordre de liaison de 4/3 (trois formes mésomères équivalentes). Autour de l'atome central C (trigone, $\mathrm{AX_3}$ en VSEPR) : géométrie **plane triangulaire**, angles de 120°.

### QA5.2
> [!INDICATION]
> Écrire l'équation de dissolution et exprimer K_s en fonction de la solubilité s (stoechiométrie 1:1).

> [!INDICATION]
> s = √K_s en mol/L, puis convertir en mg/L avec M(CaCO₃) = 100 g/mol. Comparer au document 2.

#### Solution
Réaction de dissolution (propriétés basiques négligées ici) :

$$\mathrm{CaCO_3(s) \rightleftharpoons Ca^{2+}(aq) + CO_3^{2-}(aq)}$$

$$K_s = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}] = s^2$$

$$\boxed{s = \sqrt{K_s} = 10^{-4{,}2} \approx 6{,}3\times 10^{-5}\ \mathrm{mol\,L^{-1}}}$$

Avec $M(\mathrm{CaCO_3}) = 40 + 12 + 3\times 16 = 100\ \mathrm{g\,mol^{-1}}$ :

$$\boxed{s \approx 6{,}3\times 10^{-5}\times 100 = 6{,}3\times 10^{-3}\ \mathrm{g\,L^{-1}} \approx 6\ \mathrm{mg\,L^{-1}}}$$

Commentaire : solubilité très faible, de l'ordre de quelques mg/L, cohérente avec le document 2 (« 15 à 20 mg/L ») à un facteur près ; l'écart vient des propriétés basiques de $\mathrm{CO_3^{2-}}$ négligées ici (elles augmentent la solubilité réelle, voir QA5.4).

### QA5.3
> [!INDICATION]
> Baisser le pH = augmenter [H⁺] : quelles réactions consomment CO₃²⁻ ? Conclure avec Le Chatelier sur l'équilibre de dissolution.

#### Solution
Si le pH diminue, $[\mathrm{H^+}]$ augmente et les ions carbonate sont consommés :

$$\mathrm{CO_3^{2-} + H^+ \rightleftharpoons HCO_3^-}\qquad\mathrm{HCO_3^- + H^+ \rightleftharpoons H_2CO_3 \ (\rightarrow CO_2 + H_2O)}$$

D'après la loi de Le Chatelier, la diminution de $[\mathrm{CO_3^{2-}}]$ déplace l'équilibre de dissolution vers la droite : **la solubilité de $\mathrm{CaCO_3}$ augmente quand le pH diminue** (acidification des océans et fragilisation des coraux, document 2).

### QA5.4
> [!INDICATION]
> Bilan de matière sur le carbonate dissous : s = [Ca²⁺] = [CO₃²⁻] + [HCO₃⁻] + [H₂CO₃]. Exprimer [HCO₃⁻] et [H₂CO₃] en fonction de [CO₃²⁻] et [H⁺] avec K_a2 et K_a1.

> [!INDICATION]
> K_s = [Ca²⁺][CO₃²⁻] et [Ca²⁺] = s : éliminer [CO₃²⁻] pour obtenir s² = …

#### Solution
Bilan de matière sur les espèces carbonées dissoutes et condition de précipitation :

$$s = [\mathrm{Ca^{2+}}] = [\mathrm{CO_3^{2-}}] + [\mathrm{HCO_3^-}] + [\mathrm{H_2CO_3}]$$

$$K_s = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}]$$

Avec $K_{a2} = \frac{[\mathrm{H^+}]\,[\mathrm{CO_3^{2-}}]}{[\mathrm{HCO_3^-}]}$ et $K_{a1} = \frac{[\mathrm{H^+}]\,[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]}$ :

$$s = [\mathrm{CO_3^{2-}}]\left(1 + \frac{[\mathrm{H^+}]}{K_{a2}} + \frac{[\mathrm{H^+}]^2}{K_{a1}K_{a2}}\right)$$

et comme $[\mathrm{CO_3^{2-}}] = K_s/s$ :

$$\boxed{s^2 = K_s\left(1 + \frac{[\mathrm{H^+}]}{K_{a2}} + \frac{[\mathrm{H^+}]^2}{K_{a1}K_{a2}}\right)}$$

### QA5.5
> [!INDICATION]
> À pH 8–8,3, l'espèce dominante est HCO₃⁻ (pK_a2 = 10,3) : écrire la dissolution de CaCO₃ en présence de CO₂ dissous (CO₂ + H₂O) sous forme de bilan global.

#### Solution
Entre pH 8 et 8,3, l'espèce carbonée dominante est $\mathrm{HCO_3^-}$. En présence de $\mathrm{CO_2}$ dissous ($\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3}$), la dissolution des coraux s'écrit :

$$\boxed{\mathrm{CaCO_3(s) + CO_2(aq) + H_2O(l) \rightleftharpoons Ca^{2+}(aq) + 2\,HCO_3^-(aq)}}$$

**A6 — Calcination du carbonate de calcium (document 3)**

Rappel de cours : variance $v = C + 2 - r - \varphi$ (r = nombre de réactions indépendantes) ; enthalpie et entropie standard de réaction à partir des tables ; $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ ; équilibre d'un corps pur avec sa vapeur de dissociation (pression de dissociation).

### QA6.1
> [!INDICATION]
> La calcination « s'accompagne d'un dégagement gazeux » (document 3) : quel gaz ? Quels produits solides ?

#### Solution
$$\boxed{\mathrm{CaCO_3(s) \xrightarrow{\Delta} CaO(s) + CO_2(g)}}$$

### QA6.2
> [!INDICATION]
> Compter les constituants (3 espèces), la réaction (r = 1) et les phases (2 solides + 1 gaz). Conclure sur la coexistence des trois phases à P fixée.

#### Solution
Espèces : $\mathrm{CaCO_3}$, $\mathrm{CaO}$, $\mathrm{CO_2}$ ($C = 3$ constituants, une relation d'équilibre $r = 1$) ; phases : 2 solides + 1 gaz ($\varphi = 3$). Variance :

$$\boxed{v = C + 2 - r - \varphi = 3 + 2 - 1 - 3 = 1}$$

Conclusion : le système est **monovariant** ; à pression fixée (isobare), il devient invariant ($v = 0$) : les trois phases ne coexistent en équilibre qu'à **une seule température** pour une pression donnée (à 1 bar, vers 1 000 K, voir QA6.3).

### QA6.3
> [!INDICATION]
> Δ_rH° = somme des Δ_fH° des produits moins celle des réactifs (table 1, à 1 000 K) ; idem pour Δ_rS° avec les entropies molaires.

> [!INDICATION]
> Commenter les signes (rupture de liaisons + apparition d'un gaz ; Δn_gaz = +1) ; optimisation : sens de van't Hoff et effet de P(CO₂).

#### Solution
À 1 000 K, d'après la table 1 :

$$\Delta_r H^\circ = \Delta_f H^\circ(\mathrm{CaO}) + \Delta_f H^\circ(\mathrm{CO_2}) - \Delta_f H^\circ(\mathrm{CaCO_3})$$

$$\boxed{\Delta_r H^\circ = -600 - 350 + 1100 = +150\ \mathrm{kJ\,mol^{-1}}}$$

$$\Delta_r S^\circ = S_m^\circ(\mathrm{CaO}) + S_m^\circ(\mathrm{CO_2}) - S_m^\circ(\mathrm{CaCO_3})$$

$$\boxed{\Delta_r S^\circ = 105 + 270 - 225 = +150\ \mathrm{J\,K^{-1}\,mol^{-1}}}$$

Signes : réaction **endothermique** (rupture de liaisons, apparition d'un gaz) et **entropie positive** (production d'un gaz, $\Delta n_{\mathrm{gaz}} = +1$). Bilan : $\Delta_r G^\circ(1000\ \mathrm{K}) = 150000 - 1000\times 150 = 0$ : 1 000 K est la température d'équilibre à l'état standard. **Optimisation** : comme $\Delta_r H^\circ > 0$, augmenter $T$ déplace l'équilibre dans le sens direct (van't Hoff) ; diminuer $P_{\mathrm{CO_2}}$ (tirage, balayage de gaz) déplace aussi l'équilibre vers la droite (Le Chatelier).

### QA6.4
> [!INDICATION]
> En réacteur adiabatique, d'où viendrait la chaleur ? Signe de Δ_rH° ? Peut-on atteindre 1 000 K en partant de 300 K ?

#### Solution
**Non.** La réaction est endothermique ($\Delta_r H^\circ \approx +150\ \mathrm{kJ\,mol^{-1}}$ à 1 000 K) : en réacteur adiabatique, aucune chaleur n'est fournie de l'extérieur, donc si la réaction démarrait, elle absorberait de la chaleur au milieu et la température chuterait sous la température d'équilibre, ce qui l'arrêterait. Partant de 300 K, on ne peut pas atteindre ni maintenir 1 000 K par la seule réaction : il faut un **apport de chaleur externe** (combustion du charbon/bois du four, document 3).

### QA6.5
> [!INDICATION]
> Écrire Δ_rG°(T) ≈ Δ_rH° − TΔ_rS° avec les valeurs de QA6.3 ; à l'équilibre à P_CO₂ = 1 bar, Δ_rG° = 0 → T_eq ; pour décomposer à 1 bar, il faut T > T_eq.

#### Solution
En supposant $\Delta_r H^\circ$ et $\Delta_r S^\circ$ indépendants de $T$ :

$$\Delta_r G^\circ(T) \approx 150000 - 150\,T\ \mathrm{(J\,mol^{-1})}$$

À l'équilibre avec $P_{\mathrm{CO_2}} = 1$ bar, $\Delta_r G^\circ = 0$, soit :

$$T_{\mathrm{eq}} = \frac{\Delta_r H^\circ}{\Delta_r S^\circ} = \frac{150000}{150} = 1000\ \mathrm{K}$$

Pour que la calcination ait lieu à 1 bar, il faut $\Delta_r G^\circ < 0$, donc **$T > 1000\ \mathrm{K}$** : c'est pourquoi le chaufournier doit maintenir une température supérieure à 1 000 K (document 3). ($T_{\mathrm{fus}}(\mathrm{CaCO_3}) = 1100\ \mathrm{K}$ et $T_{\mathrm{fus}}(\mathrm{CaO}) = 2850\ \mathrm{K}$ : tout reste solide.)

### QA6.6
> [!INDICATION]
> Quelles sont les trois transformations du cycle de la chaux (cuisson, extinction, prise du mortier) ? Laquelle peut se calculer avec la table 1 seule ?

#### Solution
Le document 3 décrit le **four à chaux** : alimentation en pierre calcaire par le gueulard (haut), lits alternés de pierre et de charbon, feu entretenu au pied, température maintenue au-dessus de 1 000 K, récupération de la chaux vive par l'ébraisoir (bas), puis extinction à l'eau. Les transformations chimiques :

- calcination (endothermique, d'où l'apport de combustible) :

$$\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}\qquad \Delta_r H^\circ = +150\ \mathrm{kJ\,mol^{-1}}$$

- extinction de la chaux vive (forte libération de chaleur, fosse remplie d'eau) :

$$\mathrm{CaO(s) + H_2O(l) \rightarrow Ca(OH)_2(s)}$$

- carbonatation (prise du mortier, exothermique) :

$$\mathrm{Ca(OH)_2(s) + CO_2(g) \rightarrow CaCO_3(s) + H_2O(l)}$$

Avec la table 1, $\mathrm{CaO(s) + CO_2(g) \rightarrow CaCO_3(s)}$ a pour enthalpie :

$$\Delta_r H^\circ = -1100 + 600 + 350 = \boxed{-150\ \mathrm{kJ\,mol^{-1}}}$$

(la carbonatation est l'exothermique inverse de la calcination). Limite : les mots écrits en gras dans le document 3 ne sont pas conservés par l'extraction texte (voir la revue).

#### Compléments de cours — Partie A (radioactivité, cristallochimie, thermochimie, diagrammes)

**Datation K-Ar.** Deux modes simultanés → les constantes s'ajoutent dans l'exponentielle de disparition du père ; la fille (Ar) s'accumule proportionnellement à la quantité de père disparue, pondérée par $k_2/(k_1+k_2)$. L'approximation $t \approx \frac{1}{k_2}\frac{P_{Ar}}{P_K}$ suppose l'âge petit devant $1/(k_1+k_2)$ (rapport $(k_1+k_2)P_{Ar}/(k_2P_K) \ll 1$), toujours vérifié ici.

**Maille CFC et sites interstitiels.** Coordinence 12 ; 4 atomes/maille ; $R = a\sqrt{2}/4$ ; sites octaédriques (centre + milieux d'arêtes, 4/maille) et tétraédriques (positions $(\pm 1/4, \pm 1/4, \pm 1/4)$, 8/maille). Règle de Hume-Rothery : solution solide étendue seulement si $\Delta R/R < 15\ \%$, structures et valences compatibles ; sinon composés définis (intermétalliques), repérables à leur fraction massique fixe sur le diagramme binaire.

**Diagrammes binaires isobares.** Lecture verticale (refroidissement) : liquidus → précipitation du solide primaire → eutectique (plateau à T constante, variance nulle à P fixée) → solide. Pente des courbes d'analyse thermique = $-\dot{Q}/(mC_p)$, affaiblie par les chaleurs latentes en domaine biphasé.

**Solubilité et pH.** $K_s = s^2$ pour un sel 1:1 ; en présence d'acide, la solubilité augmente d'autant que l'anion est basique : $s^2 = K_s\,(1 + h/K_{a2} + h^2/(K_{a1}K_{a2}))$ avec $h = [\mathrm{H^+}]$. Application environnementale : $\mathrm{CaCO_3 + CO_2 + H_2O \rightleftharpoons Ca^{2+} + 2HCO_3^-}$ (acidification des océans).

**Thermochimie de la calcination.** $\Delta_r H^\circ = +150\ \mathrm{kJ/mol}$ et $\Delta_r S^\circ = +150\ \mathrm{J/K/mol}$ à 1 000 K ; $T_{eq} = \Delta_r H^\circ/\Delta_r S^\circ = 1000$ K à l'état standard. La calcination exige $T > 1000$ K (ou $P_{\mathrm{CO_2}}$ abaissée) ; elle n'est pas auto-entretenue en adiabatique (endothermique).

## Partie B — Synthèses de fragments de l'amphidinol 3

Cette partie est de la chimie organique de synthèse : stéréochimie (conformation, descripteurs CIP, diastéréoisomères), réactivité des dérivés du soufre (sulfoxydes, document 4), spectroscopies (RMN $^1$H, IR) et réactions de synthèse (SN2, addition-élimination, Grignard, réduction, Pummerer, métathèse), puis une construction d'orbitales moléculaires par la méthode des fragments. **Rappels de cours** : règles CIP (descripteur R/S, le doublet non liant d'un hétéroatome a priorité la plus faible, « xx » de numéros nuls) ; le soufre d'un sulfoxyde est un centre stéréogène stable (barrière d'inversion 150–180 kJ/mol) ; les sulfoxydes stabilisent les carbanions en α ; RMN : règle du n+1, gammes de δ ; IR : ν(O–H) 3300–3600, ν(C=O) 1710–1750, ν(S=O) 1030–1050 cm⁻¹ ; méthode des fragments pour les OM (interaction si même symétrie et énergies voisines).

**B1 — Synthèse à partir du (−)-menthol (document 4)**

### QB1.1
> [!INDICATION]
> Le menthol est un cyclohexane trisubstitué (OH en C1, iPr en C2, Me en C5) : quelle conformation du cyclohexane minimise les interactions 1,3-diaxiales ?

> [!INDICATION]
> En conformation chaise, un substituant volumineux (iPr) préfère quelle position, équatoriale ou axiale ?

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
> [!INDICATION]
> (−) décrit quoi exactement : la configuration absolue ou le signe du pouvoir rotatoire ?

> [!INDICATION]
> Appliquer les règles CIP aux trois carbones asymétriques (priorités des substituants, H dernier).

#### Solution
Le symbole (−) signifie que la molécule est **lévogyre** : son pouvoir rotatoire $[\alpha]_D$ est négatif (rotation de la lumière polarisée vers la gauche) ; c'est une propriété physique mesurée, indépendante de la configuration absolue. Le (−)-menthol a pour descripteurs stéréochimiques :

$$\boxed{(1R,\,2S,\,5R)\ \text{pour les carbones C1, C2 et C5}}$$

(priorités CIP : en C1, $\mathrm{OH} > \mathrm{C2} > \mathrm{C6} > \mathrm{H}$ ; en C2, $\mathrm{C1} > i\mathrm{Pr} > \mathrm{C3} > \mathrm{H}$ ; en C5, $\mathrm{C6} > \mathrm{C4} > \mathrm{CH_3} > \mathrm{H}$).

### QB1.3
> [!INDICATION]
> Le soufre du sulfoxyde est tétraédrique (O, deux groupes, doublet non liant) : appliquer les priorités CIP du document 4 (O > p-Tol > Me > « xx ») pour le descripteur RS.

> [!INDICATION]
> Pourquoi le moment dipolaire est-il fort : polarité de S=O et géométrie pyramidale au soufre (les moments ne se compensent pas).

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
> [!INDICATION]
> Analogie acide carboxylique + SOCl₂ → chlorure d'acyle : ici acide sulfinique + SOCl₂ → chlorure de sulfinyle (remplacer OH par Cl).

#### Solution
Par analogie avec un acide carboxylique traité par $\mathrm{SOCl_2}$, l'acide $p$-toluènesulfinique $\mathrm{CH_3C_6H_4SO_2H}$ donne le **chlorure de sulfinyle** :

$$\boxed{\mathrm{CH_3{-}C_6H_4{-}SOCl}\ \text{(chlorure de 4-méthylbenzènesulfinyle, } C_7H_7SOCl\text{)}}$$

### QB1.5
> [!INDICATION]
> Réaction de 2 avec le menthol (pyridine présente) : analogie chlorure d'acyle + alcool → ester. Quel ester sulfinate obtient-on ?

> [!INDICATION]
> Mécanisme : attaque de l'alcool sur S, élimination de Cl⁻, déprotonation par la pyridine. Pourquoi la pyridine (pKa 5) ne déprotonne-t-elle pas l'alcool (pKa 16–18) ?

#### Solution
Le para-toluènesulfinate de menthyle 3 est l'ester sulfinate formé par réaction de 2 avec le (−)-menthol (la pyridine capte HCl) :

$$\boxed{\mathrm{CH_3{-}C_6H_4{-}S(O){-}O{-}menthyle}}$$

Mécanisme (analogue à celui d'un chlorure d'acyle + alcool) : attaque nucléophile de l'oxygène de l'alcool sur le soufre électrophile de 2 (addition) → intermédiaire tétraédrique au soufre ; élimination de $\mathrm{Cl^-}$ (reformation de $\mathrm{S{=}O}$) ; déprotonation par la pyridine. La pyridine ($pK_a$ du couple pyridinium/pyridine ≈ 5) est assez basique pour capter HCl mais **ne déprotonne pas l'alcool** ($pK_a$ 16–18) : la réaction passe par addition-élimination, pas par alcoolate. Le soufre devenant stéréogène, on obtient un mélange des deux stéréoisomères (SS) et (SR).

### QB1.6
> [!INDICATION]
> Deux stéréoisomères de 3 = deux diastéréoisomères (le menthyle est chiral, de configuration fixée) : ont-ils les mêmes propriétés physiques ?

#### Solution
Les deux stéréoisomères de 3 sont des **diastéréoisomères** : ils n'ont pas les mêmes propriétés physiques, notamment pas la même solubilité dans la propanone. Le moins soluble, le (−)-(SS), **cristallise** dans la propanone tandis que l'autre reste en solution : c'est une séparation de diastéréoisomères par cristallisation (procédé d'Andersen).

### QB1.7
> [!INDICATION]
> 3 → 1 : remplacer O-menthyle par Me, donc créer une liaison C–S. Lequel des deux réactifs apporte un carbanion CH₃⁻ nucléophile ?

> [!INDICATION]
> Analogie : RMgX s'additionne sur les esters (attaque sur l'atome électrophile, départ d'un alcoolate) ; CH₃I est un électrophile de SN2.

#### Solution
Il faut remplacer le groupe O-menthyle par un groupe méthyle : on retient l'**iodure de méthylmagnésium** $\mathrm{CH_3MgI}$. Par analogie avec l'addition d'un organomagnésien sur un ester (attaque du carbanion $\mathrm{CH_3^-}$ sur l'atome électrophile, avec départ du groupe alcoolate), $\mathrm{CH_3^-}$ attaque le soufre électrophile du sulfinate 3 et le groupe mentholate s'en va : on obtient le sulfoxyde 1. L'iodométhane $\mathrm{CH_3I}$, lui, est un électrophile (réaction SN2 avec un nucléophile) : il ne peut pas créer la liaison C–S sur le sulfinate.

> [!METHODE]
> Synthèse d'Andersen : sulfinate de menthyle diastéréo(pur) + RMgX → sulfoxyde R–S(O)–Ar énantiomériquement enrichi.

### QB1.8
> [!INDICATION]
> Saponification d'une lactone (ester cyclique) par NaOH : ouverture du cycle, ion carboxylate + alcool. Vérifier la formule brute C₄H₇O₃Na.

#### Solution
La saponification de la γ-butyrolactone ($C_4H_6O_2$) par $\mathrm{NaOH}$ ouvre le cycle ester et donne le carboxylate de sodium de l'acide 4-hydroxybutanoïque :

$$\boxed{4 = \mathrm{HO{-}CH_2{-}CH_2{-}CH_2{-}COO^-Na^+}\ \text{(4-hydroxybutanoate de sodium, } C_4H_7O_3Na\text{)}}$$

### QB1.9
> [!INDICATION]
> En RMN ¹H dans D₂O, quel type de proton disparaît par échange avec le deutérium ?

#### Solution
C'est le **proton de l'alcool** $\mathrm{OH}$ (proton échangeable) qui n'est pas observé en RMN $^1\mathrm{H}$ dans $\mathrm{D_2O}$ :

$$\mathrm{R{-}OH + D_2O \rightleftharpoons R{-}OD + HDO}$$

Le proton acide est remplacé par un deutérium (non observé en RMN du proton).

### QB1.10
> [!INDICATION]
> Faire correspondre chaque bande IR (3320, 2950, 1560 cm⁻¹) à une liaison de 4, d'après la table 3.

> [!INDICATION]
> Pourquoi ν(COO⁻) ≈ 1560 cm⁻¹ est si bas : résonance dans l'ion carboxylate (ordre de liaison 1,5).

#### Solution
- bande large vers $3320\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{O{-}H})$ de l'alcool (large à cause des liaisons hydrogène) ;
- bande vers $2950\ \mathrm{cm^{-1}}$ : $\nu(\mathrm{C{-}H})$ aliphatiques ;
- bande vers $1560\ \mathrm{cm^{-1}}$ : $\nu_{as}(\mathrm{COO^-})$ du carboxylate. Cette fréquence est **faible** parce que, dans l'ion carboxylate, la résonance délocalise la charge négative sur les deux oxygènes : les deux liaisons C–O sont équivalentes, d'ordre 1,5, donc plus faibles qu'une liaison $\mathrm{C{=}O}$ (qui absorbe vers 1710–1750 cm⁻¹).

### QB1.11
> [!INDICATION]
> Repérer les trois CH₂ de 4 et leurs déplacements (table 2 : -CH-C=O ~2,0–3,0 ; -CH-OR ~3,3–3,7 ppm) ; qui couple avec qui (J = 6,1 et 7,5 Hz) ?

> [!INDICATION]
> Règle du n+1 : un CH₂ couplé à 2 voisins équivalents donne un triplet ; couplé à 2+2 voisins de J différents → multiplet.

#### Solution
Chaîne de 4 : $\mathrm{COO^-{-}CH_2(H_b){-}CH_2(H_a){-}CH_2(H_c){-}OH}$.

- $H_c$ : $\delta = 3{,}8$ ppm, triplet ($J = 6{,}1$ Hz), 2 H → $\mathrm{CH_2{-}OH}$ (gamme 3,3–3,7 ppm du tableau, voisin de 3,8) ; couplé aux deux protons $H_a$ (règle du $n+1$ : triplet) ;
- $H_b$ : $\delta = 2{,}5$ ppm, triplet ($J = 7{,}5$ Hz), 2 H → $\mathrm{CH_2{-}COO^-}$ (gamme 2,0–3,0 ppm) ; couplé aux deux $H_a$ → triplet ;
- $H_a$ : $\delta = 1{,}8$ ppm, multiplet, 2 H → $\mathrm{CH_2}$ central ; couplé à 2 $H_b$ ($J = 7{,}5$ Hz) et 2 $H_c$ ($J = 6{,}1$ Hz), avec deux constantes différentes → **multiplet** (et non un simple quintuplet).

### QB1.12
> [!INDICATION]
> 4 + CH₃I dans le DMF : la carboxylate attaque l'halogénure d'alkyle (SN2) → ester méthylique. Nommer la réaction.

#### Solution
L'ion carboxylate de 4 réagit avec l'iodométhane par **substitution nucléophile bimoléculaire (SN2)** : le doublet de l'oxygène de $\mathrm{COO^-}$ attaque le carbone de $\mathrm{CH_3I}$, la liaison C–I se rompt :

$$\boxed{5 = \mathrm{CH_3OOC{-}CH_2{-}CH_2{-}CH_2{-}OH}\ \text{(4-hydroxybutanoate de méthyle)}}$$

### QB1.13
> [!INDICATION]
> NaH + alcool : quelle base conjuguée de H₂ se forme, quel gaz se dégage ? Pourquoi pas NaOH (que ferait-il à l'ester de 5) ?

#### Solution
Le gaz dégagé est le **dihydrogène** $\mathrm{H_2}$ : $\mathrm{NaH}$ est une base très forte ($pK_a(\mathrm{H_2}) \approx 35$) qui déprotonne quantitativement l'alcool ($pK_a \approx 16$-18) :

$$\mathrm{R{-}OH + NaH \rightarrow R{-}O^-Na^+ + H_2 \uparrow}$$

Rôle de $\mathrm{NaH}$ : former l'**alcoolate** (nucléophile) dans le DMF anhydre, sans toucher à l'ester. **Non**, on ne peut pas utiliser $\mathrm{NaOH}$ : en milieu hydroalcoolique, $\mathrm{OH^-}$ saponifierait l'ester méthylique de 5 (hydrolyse basique de l'ester) ; il faut une base forte en milieu aprotique. L'alcoolate formé réagit ensuite avec le chlorure de 4-méthoxybenzyle (SN2) pour donner 6.

### QB1.14
> [!INDICATION]
> Objectif : transformer le phénol en OMe, puis introduire CH₂Cl en para. Penser : étherification du phénol, métallation (Mg ou n-BuLi), addition sur un aldéhyde/formaldéhyde, chloration.

> [!INDICATION]
> Séquence type : CH₃I/K₂CO₃ → p-bromoanisole ; Mg/éther → Grignard ; paraformaldéhyde → alcool benzylique ; SOCl₂ → chlorure.

#### Solution
Suite proposée à partir du 4-bromophénol :

1. **Méthylation du phénol** : 4-bromophénol + $\mathrm{CH_3I}$, $\mathrm{K_2CO_3}$, acétone (chauffage) → 1-bromo-4-méthoxybenzène ;
2. **Métallation** : Mg en copeaux dans l'éther anhydre (ou échange halogène–métal par $n\mathrm{BuLi}$, THF, basse température) → bromure de 4-méthoxyphénylmagnésium $\mathrm{CH_3O{-}C_6H_4{-}MgBr}$ ;
3. **Hydroxyméthylation** : addition du réactif de Grignard sur le paraformaldéhyde $(\mathrm{CH_2O})_n$ (puis hydrolyse) → alcool 4-méthoxybenzylique $\mathrm{CH_3O{-}C_6H_4{-}CH_2OH}$ ;
4. **Chloration** : $\mathrm{SOCl_2}$ (ou $\mathrm{PCl_3}$, ou $\mathrm{HCl/ZnCl_2}$) → chlorure de 4-méthoxybenzyle $\mathrm{CH_3O{-}C_6H_4{-}CH_2Cl}$.

### QB1.15
> [!INDICATION]
> Quels protons de CH₃–S(O)–Ar sont acides ? Se souvenir du document 4 : les sulfoxydes stabilisent les charges négatives en α de S=O.

> [!INDICATION]
> Justifier par la résonance du carbanion formé (charge délocalisée sur O) ; la LDA (pKa ~36) suffit-elle ?

#### Solution
Les protons acides de 1 sont les **trois protons du groupe méthyle porté par le soufre** ($\mathrm{CH_3{-}S(O){-}Ar}$). Le carbanion formé, $\mathrm{^-CH_2{-}S(O){-}Ar}$, est stabilisé par le groupe sulfinyle : résonance $\mathrm{^-CH_2{-}S(O)Ar \leftrightarrow CH_2{=}S(O^-)Ar}$, la charge négative étant délocalisée sur l'oxygène (document 4). C'est pourquoi la LDA ($pK_a$ de la diisopropylamine ≈ 36) peut les arracher.

### QB1.16
> [!INDICATION]
> LDA déprotonne 1 → carbanion α du sulfinyle ; celui-ci s'additionne sur le C=O de l'ester 6 (analogie : réaction des composés carbonylés), puis élimination de MeO⁻ → cétone.

> [!INDICATION]
> Écrire 7 = Tol–S(O)–CH₂–CO–CH₂CH₂CH₂–OPMB ; en Cram, quelle est la configuration au soufre (la réaction touche-t-elle S ?) ?

#### Solution
Mécanisme (analogie avec la réactivité des composés carbonylés : addition nucléophile sur $\mathrm{C{=}O}$ de l'ester, puis élimination) :

1. La LDA déprotonne le $\mathrm{CH_3}$ de 1 → carbanion $\mathrm{^-CH_2{-}S(O){-}Tol}$ ;
2. addition du carbanion sur le carbone carbonyle de l'ester 6 $\mathrm{MeOOC{-}CH_2CH_2CH_2{-}OPMB}$ → intermédiaire tétraédrique (alcoolate) ;
3. élimination de $\mathrm{MeO^-}$ → cétone 7 (puis hydrolyse) :

$$\boxed{7 = \mathrm{Tol{-}S(O){-}CH_2{-}CO{-}CH_2{-}CH_2{-}CH_2{-}OPMB}}$$

(avec $\mathrm{Tol} = p\mathrm{-CH_3C_6H_4}$ et $\mathrm{PMB} = p\mathrm{-CH_3OC_6H_4CH_2}$).

Représentation de Cram de 7 : le soufre, stéréogène, porte O, Tol, $\mathrm{CH_2CO\cdots}$ et le doublet non liant ; la réaction n'ayant pas touché le soufre, la configuration **(RS) de 1 est conservée** dans 7.

### QB1.17
> [!INDICATION]
> DIBAL-H = réducteur : que devient la cétone de 7 ? Lire les IR : disparition de 1711 (C=O), apparition de 3400 (OH), persistance de 1030 (S=O).

> [!INDICATION]
> Pourquoi deux stéréoisomères : nouveau centre stéréogène au carbinol, soufre déjà stéréogène → diastéréoisomères.

#### Solution
Le DIBAL-H réduit la cétone de 7 en alcool secondaire. D'après les IR : disparition de la bande à $1711\ \mathrm{cm^{-1}}$ ($\nu(\mathrm{C{=}O})$ cétone), apparition d'une bande large vers $3400\ \mathrm{cm^{-1}}$ ($\nu(\mathrm{O{-}H})$), persistance de la bande intense à $1030\ \mathrm{cm^{-1}}$ ($\nu(\mathrm{S{=}O})$) :

$$\boxed{8 = \mathrm{Tol{-}S(O){-}CH_2{-}CH(OH){-}CH_2{-}CH_2{-}CH_2{-}OPMB}}$$

La réduction crée un nouveau centre stéréogène (carbinol) : avec le soufre déjà stéréogène, on obtient un **mélange de deux diastéréoisomères 8**.

### QB1.18
> [!INDICATION]
> Réarrangement de Pummerer (document 4) : le carbone en α du S=O d'un sulfoxyde devient un aldéhyde (conditions : Ac₂O, reflux de AcOH).

#### Solution
Par le **réarrangement de Pummerer** (activation de $\mathrm{S{=}O}$ par $\mathrm{Ac_2O}$ au reflux de l'acide éthanoïque, ion thionium, attaque de l'acétate puis hydrolyse), le carbone en α du soufre de 8 (le $\mathrm{CH_2}$) devient un aldéhyde :

$$\boxed{9 = \mathrm{OHC{-}CH(OH){-}CH_2{-}CH_2{-}CH_2{-}OPMB}}$$

(2-hydroxy-5-[(4-méthoxybenzyl)oxy]pentanal), précurseur du fragment C17–C21 de l'amphidinol 3.

#### Compléments de cours — Partie B1 (stéréochimie, sulfoxydes, spectroscopies, mécanismes)

**Stéréochimie.** Conformation chaise du cyclohexane : substituant volumineux en équatorial. Règles CIP : on numérote les substituants par priorité décroissante (Z le plus grand d'abord ; le doublet non liant d'un hétéroatome fictif « xx » est dernier) ; avec le 4ᵉ en arrière, 1→2→3 horaire = R, antihoraire = S. Les diastéréoisomères ont des propriétés physiques différentes (solubilité, point de fusion) : base des séparations par cristallisation.

**Sulfoxydes (document 4).** Centre stéréogène stable au soufre (barrière d'inversion 150–180 kJ/mol) ; fort moment dipolaire (S=O polaire, géométrie pyramidale) ; stabilisation des carbanions α (résonance sur O) ; transformations : réduction (→ sulfure), oxydation (→ sulfone), coupure réductrice, substitution nucléophile, pyrolyse, et **réarrangement de Pummerer** (sulfoxyde à H en α → aldéhyde, via ion thionium, au reflux de AcOH).

**Spectroscopies.** RMN $^1$H : règle du n+1 pour la multiplicité (n voisins équivalents → n+1 pics), gammes de δ du tableau (CH–OR ~3,3–3,7 ; CH–C=O ~2,0–3,0 ppm) ; échange des protons acides (OH, COOH) avec D₂O. IR : ν(O–H) 3300–3600 (large, liaisons H), ν(C–H) 2910–2970, ν(C=O) 1710–1750, ν(COO⁻) ~1560 (résonance, ordre 1,5), ν(S=O) 1030–1050 cm⁻¹.

**Mécanismes usuels.** SN2 (carboxylate + CH₃I → ester ; alcoolate + R–X → éther) ; addition-élimination sur dérivé d'acide (chlorure de sulfinyle + alcool → sulfinate) ; addition d'organomagnésien sur S=O/ester ; réduction de cétone par DIBAL-H ; déprotonation par NaH (H₂) ou LDA (carbanion α de sulfoxyde).

**B2 — Synthèse à partir de l'acide (+)-camphosulfonique (document 5)**

### QB2.1
> [!INDICATION]
> 10 → 11 : cyclisation intramoléculaire. Par analogie avec les réactions sur les doubles liaisons (réaction ène, hydroamination) : quelles conditions (chauffage, solvant anhydre, catalyse acide éventuelle) ?

#### Solution
La transformation de la sulfonimine 10 en sultame 11 est une **cyclisation intramoléculaire de type réaction ène** (analogie avec les réactions connues sur les doubles liaisons C=C/C=N : réaction ène, hydroamination intramoléculaire). Conditions opératoires : **chauffage au reflux d'un solvant anhydre (toluène)**, avec éventuellement un catalyseur acide (APTS) et élimination de l'eau (Dean–Stark), ou catalyse par un acide de Lewis. (Structure exacte de 10/11 sur figure, image non OCRisée — limite signalée dans la revue.)

### QB2.2
> [!INDICATION]
> NaH déprotonne le N–H de la sultame 11 → amidure ; avec quel type de réactif organique (SN2) réagit-il ? Nommer la réaction (N-alkylation).

#### Solution
$\mathrm{NaH}$ déprotonne le N–H de la sultame 11 (amidure), qui réagit avec un **halogénure d'alkyle $\mathrm{R{-}X}$** par SN2 : N-alkylation de la sultame, donnant 12. Le réactif organique est donc un halogénure d'alkyle $\mathrm{R{-}X}$ (formule topologique $\mathrm{R{-}X}$ ; le groupe R précis se lit sur la figure, image non OCRisée — limite signalée dans la revue).

### QB2.3
> [!INDICATION]
> LDA déprotonne le carbone en α de SO₂ de 12 ; le carbanion réagit avec le 1-bromoprop-2-ène (SN2) : quel groupe allyle s'accroche ?

#### Solution
La LDA déprotonne le carbone en α du groupe $\mathrm{SO_2}$ de la sultame 12 ; le carbanion réagit avec le 1-bromoprop-2-ène (bromure d'allyle, $\mathrm{CH_2{=}CH{-}CH_2Br}$) par SN2. Le composé 13 est donc la sultame 12 **alkylée en α par un groupe allyle** :

$$\boxed{13 = 12\ \text{substituée par } \mathrm{-CH_2{-}CH{=}CH_2}\ \text{sur le carbone en } \alpha\ \text{de } \mathrm{SO_2}}$$

### QB2.4
> [!INDICATION]
> D'où vient l'acide (+)-camphosulfonique ? Que confère son squelette rigide et chiral à la sultame (auxiliaire chiral) ?

#### Solution
L'acide (+)-camphosulfonique est un produit naturel **énantiomériquement pur** : sa transformation en sultame chirale fournit un **auxiliaire chiral rigide** (squelette camphre) qui induit la stéréosélectivité de l'alkylation par LDA/bromure d'allyle (un seul diastéréoisomère 13 majoritaire), puis, après clivage de l'auxiliaire, l'alcool 14 énantiomériquement enrichi — précurseur du fragment C14–C24 de l'amphidinol 3.

### QB2.5
> [!INDICATION]
> 14 est un diène (double liaison terminale de l'allyle) : la métathèse croisée avec un alcène terminal CH₂=CH–X échange les CH₂. Quel groupe X du fragment C14–C24 le réactif apporte-t-il ?

#### Solution
14 est un diène porteur d'une double liaison terminale (issue du groupe allyle de 13 ; structure complète sur figure, image). La métathèse croisée avec un **alcène terminal fonctionnalisé $\mathrm{CH_2{=}CH{-}X}$**, où X est le groupe (ester pivalate) qui apparaît à l'extrémité du fragment C14–C24 (figure), échange les groupes méthylène et fournit la double liaison interne du fragment :

$$\boxed{\text{réactif} = \mathrm{CH_2{=}CH{-}X}\ \text{(alcène terminal porteur du groupe X lu sur la figure du fragment)}}$$

La formule topologique exacte de X (ester pivalate) se lit sur la figure du fragment C14–C24 (image non OCRisée — limite signalée dans la revue).

### QB2.6
> [!INDICATION]
> Mécanisme de Chauvin : M=CH₂ + R₁CH=CH₂ → métallacyclobutane M1 → M=CHR₁ + coproduit. Quel coproduit à chaque rétro-[2+2] ?

> [!INDICATION]
> M3 est le métallacyclobutane formé entre M=CHR₁ et R₂CH=CH₂ : dessiner le cycle à 4 sommets.

#### Solution
Mécanisme de Chauvin (figure 5.1) : $\mathrm{M{=}CH_2}$ + $\mathrm{R_1CH{=}CH_2}$ → métallacyclobutane M1 → $\mathrm{M{=}CHR_1}$ + **A** ; puis $\mathrm{M{=}CHR_1}$ + $\mathrm{R_2CH{=}CH_2}$ → métallacyclobutane **M3** → $\mathrm{R_1CH{=}CHR_2}$ (fragment) + $\mathrm{M{=}CH_2}$ ; de même $\mathrm{M{=}CH_2}$ + $\mathrm{R_2CH{=}CH_2}$ → M2 → $\mathrm{M{=}CHR_2}$ + **B**. Les coproduits sont à chaque fois le méthylène libéré sous forme d'éthylène :

$$\boxed{\mathrm{A = B = CH_2{=}CH_2}\ \text{(éthène)}}$$

$$\boxed{\mathrm{M3 = \text{métallacyclobutane à 4 sommets } M{-}CHR_1{-}CH_2{-}CHR_2}}$$

### QB2.7
> [!INDICATION]
> Deux OA 1s se combinent en deux OM : en phase (recouvrement constructif, densité entre les noyaux) et hors phase (nœud entre les noyaux). Lesquelles sont V (basse énergie, liante) et S (haute énergie, antiliante) ?

#### Solution
Diagramme des OM de $\mathrm{H_2}$ : combinaison linéaire en phase → OM **σ de type V** (vallée : énergie abaissée, **liante** — recouvrement constructif, densité électronique entre les deux noyaux) ; combinaison hors phase → OM **σ\* de type S** (sommet : énergie élevée, **antiliaiante** — recouvrement destructeur, nœud entre les noyaux). Configuration : $(\sigma)^2(\sigma^*)^0$.

### QB2.8
> [!INDICATION]
> Dans le repère de la figure 5.2 (H dans (yz), (xz) bissecteur, axe z = C₂) : quelles symétries (a₁, b₁, b₂) ont σ et σ* de H₂, et quelles OA du carbone (2s, 2p_x, 2p_y, 2p_z) ?

> [!INDICATION]
> Seules les OA de même symétrie que σ (a₁) ou σ* (b₂) peuvent interagir ; la 2p_x (b₁) reste seule.

#### Solution
Dans le repère de la figure 5.2 : $\sigma_{\mathrm{H_2}}$ est de symétrie $a_1$, $\sigma^*_{\mathrm{H_2}}$ de symétrie $b_2$. Les OA du carbone pouvant interagir (même symétrie, recouvrement non nul) :

- avec $\sigma_{\mathrm{H_2}}$ ($a_1$) : **$2s$ et $2p_z$** du carbone ($a_1$) ;
- avec $\sigma^*_{\mathrm{H_2}}$ ($b_2$) : **$2p_y$** du carbone ($b_2$) ;
- **$2p_x$** ($b_1$, perpendiculaire au plan moléculaire) : aucune OM de $\mathrm{H_2}$ n'a cette symétrie → $2p_x$ reste **non liante**.

### QB2.9
> [!INDICATION]
> CH₂ a 8 électrons de valence : remplir les OM par la règle de Klechkowski (construction du diagramme du carbène, figure 5.2).

> [!INDICATION]
> HO = dernière OM occupée ; BV = première OM vide (2p_x non liante).

#### Solution
$\mathrm{CH_2}$ possède 8 électrons de valence. Dans la construction par fragments retenue (carbene singulet, comme sur la figure 5.2) :

$$\boxed{(1a_1)^2\,(2a_1)^2\,(1b_2)^2\,(3a_1)^2\,(1b_1)^0}$$

(remarque : l'état fondamental réel du méthylène libre est le triplet $^3B_1$ $(1b_1)^1(3a_1)^1$, mais la construction des OM frontalières retenue ici est celle du singulet). Les orbitales frontalières du carbène sont :

$$\boxed{\mathrm{HO} = 3a_1\ \text{(doublet non liant, type } sp^2)\qquad \mathrm{BV} = 1b_1\ \text{(} 2p_x \text{ vide)}}$$

### QB2.10
> [!INDICATION]
> Le métal M est sur l'axe z. Quelles OA d ont la symétrie a₁ (comme 3a₁) et b₁ (comme 2p_x = 1b₁) ?

#### Solution
Le métal M est sur l'axe $z$ (liaison $\mathrm{M{=}CH_2}$ suivant $z$) :

- la **HO du carbène** $3a_1$ (symétrie $a_1$, σ) recouvre non nullment l'orbitale **$d_{z^2}$** du métal ($a_1$) ;
- la **BV du carbène** $1b_1$ ($2p_x$ du carbone, symétrie $b_1$) recouvre non nullment l'orbitale **$d_{xz}$** du métal ($b_1$).

### QB2.11
> [!INDICATION]
> ψ₂ et ψ₃ viennent du même couple (3a₁, d_z²) : ψ₂ liante (mêmes signes), ψ₃ antiliante (signes opposés, nœud entre M et C).

> [!INDICATION]
> Hypothèse de l'énoncé : E(3a₁) < E(d) < E(1b₁) → dans l'antiliante ψ₃, le plus gros coefficient est sur l'OA la plus haute (d_z² du métal).

#### Solution
$\psi_2$ et $\psi_3$ sont construites à partir du couple ($3a_1$ du carbène, $d_{z^2}$ du métal) : $\psi_2$ = combinaison **liante** (mêmes signes), $\psi_3$ = combinaison **antiliaire** :

$$\boxed{\psi_3 \propto d_{z^2} - \lambda\,3a_1\quad (\lambda > 0)}$$

Représentation conventionnelle : lobe $d_{z^2}$ du métal dirigé vers le carbone, en **opposition de phase** avec le lobe $3a_1$ du carbone (nœud entre M et C). Le niveau $d$ étant situé au-dessus de $3a_1$, $\psi_3$ est surtout localisée sur le **métal** (gros lobe $d_{z^2}$, petit lobe $3a_1$ de signe opposé sur le carbone).

### QB2.12
> [!INDICATION]
> La [2+2] organique est interdite par symétrie ; ici, deux recouvrements frontaux sont possibles : HO du carbène métallique (ψ₂) avec BV de l'éthène (π*), et HO de l'éthène (π) avec BV du carbène métallique (ψ₃, lobe d_z² sur M).

#### Solution
La cycloaddition [2+2] entre l'éthène et $\mathrm{M{=}CH_2}$ résulte de **deux recouvrements frontaux simultanés** :

```text
        éthène C=C (plan au-dessus de M=CH2)
        π (HO, occupée)  →  ψ3 (BV du carbène métallique, lobe d_z2 sur M, vide)
        π* (BV, vide)    ←  ψ2 (HO du carbène métallique, lobe 3a1 sur le C de CH2, occupée)
```

- recouvrement **HO(ψ₂) → BV(π* de l'éthène)** : le lobe $3a_1$ du carbone du carbène recouvre le lobe de même signe de $\pi^*$ de l'éthène du même côté (donation σ) ;
- recouvrement **HO(π de l'éthène) → BV(ψ₃)** : le lobe $\pi$ de l'éthène recouvre le lobe $d_{z^2}$ du métal de $\psi_3$ (rétrodonation).

Grâce aux orbitales $d$ du métal (qui lèvent l'interdit de symétrie de la cycloaddition [2+2] purement organique), les deux recouvrements sont constructifs : la cycloaddition [2+2] est possible.

> [!METHODE]
> Cycloaddition [2+2] avec carbène métallique : penser au double recouvrement HO(donneur)–BV(accepteur) dans les deux sens, rendu possible par les orbitales d du métal.

#### Compléments de cours — Partie B2 (métathèse, méthode des fragments, OM frontalières)

**Métathèse des alcènes (document 5).** Mécanisme de Chauvin : suite de cycloadditions/rétrocycloadditions [2+2] entre le carbène métallique M=CH₂ et les alcènes, via des métallacyclobutanes (M1, M2, M3) ; coproduit systématique : l'éthène CH₂=CH₂. La métathèse croisée de deux alcènes terminaux R₁CH=CH₂ et R₂CH=CH₂ donne R₁CH=CHR₂ + CH₂=CH₂.

**Méthode des fragments pour CH₂.** C au centre du repère, H₂ dans le plan (yz), (xz) bissecteur (axe z = axe C₂) : σ(H₂) de symétrie a₁ interagit avec 2s et 2p_z du carbone ; σ*(H₂) de symétrie b₂ avec 2p_y ; 2p_x (b₁) reste non liante (c'est la BV du carbène singulet, HO = 3a₁).

**Carbène métallique M=CH₂.** Seules les OM frontalières du carbène et les OA d du métal interviennent (hypothèse : E(3a₁) < E(d) < E(1b₁)). d_z² (a₁) + 3a₁ → ψ₂ (liante, HO) et ψ₃ (antiliaire, BV, surtout sur le métal) ; d_xz (b₁) + 1b₁ → couple π. La [2+2] éthène + M=CH₂ est expliquée par les deux recouvrements HO(ψ₂)–BV(π* éthène) et HO(π éthène)–BV(ψ₃).

## Bilan

**Méthodes à retenir** :

- Radioactivité : loi d'ordre 1, $k = \ln 2/T$ ; modes simultanés → constantes additives ; datation K-Ar avec l'approximation $t \approx \frac{1}{k_2}\frac{P_{Ar}}{P_K}$ (QA2.1–QA2.4, âge d'Okote ≈ 1,6 Ma).
- Cristallochimie : CFC (coordinence 12, 4/maille, $R = a\sqrt{2}/4$, 4 sites oct. + 8 sites tét.), règle de Hume-Rothery (ΔR/R < 15 %) → composé défini CaMg₂ (QA3.1–QA3.4).
- Diagrammes binaires : lecture des domaines, eutectiques (plateau à T constante), courbe d'analyse thermique (pentes = −Q̇/mC_p, chaleurs latentes), variance (QA4.1–QA4.4).
- Solubilité : $K_s = s^2$, effet du pH via les dérivés de CO₃²⁻, $s^2 = K_s(1 + h/K_{a2} + h^2/K_{a1}K_{a2})$, réaction avec CO₂ (QA5.1–QA5.5).
- Thermochimie : Δ_rH°, Δ_rS° des tables, Δ_rG° = Δ_rH° − TΔ_rS°, T_eq = 1000 K, four > 1000 K, non auto-entretenu en adiabatique (QA6.1–QA6.6).
- Chimie organique : stéréochimie (Cram, CIP, diastéréoisomères), sulfoxydes (Andersen, Pummerer), SN2, Grignard, DIBAL-H, spectroscopies RMN/IR, auxiliaire chiral (sultame d'Oppolzer), métathèse (Chauvin) (QB1.1–QB2.6).
- OM : méthode des fragments, symétries (a₁, b₁, b₂), carbène métallique, [2+2] (QB2.7–QB2.12).

**Pré-requis à revoir** : configuration électronique et classification ; lois de vitesse d'ordre 1 ; mailles cristallines et sites interstitiels ; variance et diagrammes binaires ; équilibres de dissolution et acido-basiques ; thermochimie (enthalpie, entropie, Gibbs, van't Hoff) ; stéréochimie (CIP, conformations) ; mécanismes usuels de chimie organique ; spectroscopies RMN/IR ; construction des OM par fragments.

**Questions classiques transposables** : QA2.4 (datation), QA3.2–QA3.4 (CFC + alliage), QA4.3 (courbe d'analyse thermique), QA5.2/QA5.4 (solubilité et pH), QA6.2–QA6.5 (variance et T_eq d'une dissociation), QB1.5–QB1.7 (sulfinate/sulfoxyde d'Andersen), QB1.11 (attribution RMN), QB1.18 (Pummerer), QB2.6 (métathèse de Chauvin), QB2.7–QB2.12 (OM frontalières et [2+2]).

**Limites** : les questions appuyées sur des figures non OCRisées (structures organiques de la partie B, figure 1, figure 5.2, mots en gras du document 3) ont été traitées par la méthode et les réponses déductibles du texte ; aucune valeur graphique n'a été inventée (voir la revue).
