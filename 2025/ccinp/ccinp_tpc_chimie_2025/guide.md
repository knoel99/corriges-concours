# CCINP TPC — Chimie 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a931e54ea953bab417b8b339238749d934b78fe7#diff-05a6764abd396d01963b918a24a7f0260adec00f37dfe4eafd2c16e979b59ca5) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière TPC, session 2025 (code TPC3C, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants** et **51 questions**, avec les données rassemblées en fin de sujet (constantes physiques, masses molaires, rayons ioniques, grandeurs thermodynamiques standard, potentiels standard, pKs, Ke, tables spectrales IR/RMN, fiches de données de sécurité, glossaire).

**Découpage et notions mobilisées** :

- **Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie (Q1–Q26)** : cristallographie (structure type NaCl de CaO, coordinence, population, masse volumique), thermochimie (loi de Hess, variance, approximation d'Ellingham, pression de CO₂ à l'équilibre), thermochimie des transformations (bilan thermique adiabatique de l'extinction de la chaux), équilibres de précipitation (Ks de Ca(OH)₂, solubilité, pH), diagrammes E–pH (zinc, pentes de Nernst), cinétique en réacteur ouvert parfaitement agité (bilan de matière, temps de passage, taux de conversion), adsorption (modèle de Langmuir, linéarisation), thermodynamique des solutions (potentiel chimique, osmose, pression osmotique, loi de van't Hoff), électrochimie (couple AgCl/Ag, pile de concentration à électrodialyse inverse) ;
- **Problème 2 — Synthèse du (−)-spirangien A (Q27–Q51)** : stéréochimie (pouvoir rotatoire, centres stéréogènes, descripteurs CIP), estérification de Fischer et mécanisme, réduction d'ester par le borane (mécanisme, régiosélectivité), orbitales frontalières (contrôle orbitalaire vs contrôle de charge), stratégie de synthèse (protection/déprotection TBS, méthylation, oxydation de Swern, réaction de Wittig stéréosélective), spectroscopie RMN ¹H (attribution, couplages, stéréochimie de la double liaison), chimie organométallique (magnésien, ligands TMEDA/AsPh₃, couplage de Stille, catalyse au fer et cycle catalytique).

**Difficulté et gestion du temps** : 4 h pour deux problèmes et 51 questions, soit environ 4–5 minutes par question en moyenne. Les questions de calcul direct (Q3, Q5, Q9, Q11, Q12, Q15, Q22, Q23, Q24) et de cours (Q2, Q6, Q27, Q46, Q50) rapportent vite : les faire en priorité. Le problème 1 est plus calculatoire, le problème 2 plus « mécanismes et raisonnement » (Q32, Q33, Q35–Q37, Q42, Q43 demandent du recul). **Questions abordables à ne pas laisser passer** : Q1–Q6, Q9, Q11–Q13, Q16–Q17, Q19–Q21, Q24, Q27–Q31, Q34, Q38, Q40, Q46–Q50.

## Problème 1 — L'eau, de son traitement à son utilisation comme source d'énergie

**Partie I — Le traitement de l'eau usée**

**I.1 — Traitement par chaulage**

**I.1.1 — Étude de la chaux vive**

> Pour représenter la maille puis en calculer la densité, distinguer la position de chaque ion de sa contribution à la population de la maille.

### Q1
> [!INDICATION]
> Reconnaître la structure type NaCl : un ion en cubique faces centrées, l'autre dans tous les sites octaédriques.

> [!INDICATION]
> Chercher les positions entourées de six anions, en tenant compte des mailles voisines.

#### Solution
La chaux vive adopte la structure **type NaCl (roche sel)** : les anions O²⁻ forment le réseau cubique faces centrées et les cations Ca²⁺ occupent tous les sites octaédriques.

```text
      z = 0          z = a/2         z = a
      O  Ca  O       Ca  O  Ca       O  Ca  O
      Ca  O  Ca      O  Ca  O        Ca  O  Ca
      O  Ca  O       Ca  O  Ca       O  Ca  O

O = O²⁻, Ca = Ca²⁺. Les trois coupes sont vues dans le même sens.
Les lignes et les colonnes sont espacées de a/2.
```

> [!METHODE]
> Dans les deux coupes extrêmes, les coins sont des sommets du cube. Dans la coupe médiane, ils sont au milieu des arêtes verticales.

### Q2
> [!INDICATION]
> La coordinence est le nombre de plus proches voisins de chaque ion (géométrie autour de l'ion).

> [!INDICATION]
> Population : sommer les contributions (sommet 1/8, face 1/2, arête 1/4, centre 1) pour chaque type d'ion.

#### Solution
Chaque ion est au centre d'un octaèdre de 6 contre-ions : **coordinence 6** (structure 6:6).

Population : anions : $8\times\frac{1}{8} + 6\times\frac{1}{2} = 4$ ; cations : $12\times\frac{1}{4} + 1 = 4$.

$$\boxed{Z = 4\ \text{unités CaO par maille}}$$

### Q3
> [!INDICATION]
> Dans la structure NaCl, les ions se touchent suivant une arête : exprimer $a$ avec les rayons ioniques.

> [!INDICATION]
> Masse volumique d'une maille : $\rho = ZM/(N_A a^3)$, puis densité $d = \rho/\rho_{\text{eau}}$.

#### Solution
$$\begin{aligned}
a &= 2\,(r_{\mathrm{Ca^{2+}}}+r_{\mathrm{O^{2-}}})\\
  &= 2\times(100+140)\ \mathrm{pm}\\
  &= 480\ \mathrm{pm}\\
  &= 4{,}80\times10^{-10}\ \mathrm{m}.
\end{aligned}$$

$$\rho = \frac{4\times56{,}1\times10^{-3}}{6{,}02\times10^{23}\times(4{,}80\times10^{-10})^3} = 3{,}37\times10^{3}\ \mathrm{kg\cdot m^{-3}}$$

$$\boxed{d = \frac{\rho}{\rho_{\mathrm{eau}}} \approx 3{,}37 \approx 3{,}4}$$

Cette densité est cohérente avec la valeur annoncée.

### Q4
> [!INDICATION]
> Repérer dans l'énoncé le solide formé et le gaz dégagé, puis vérifier la conservation des éléments.

#### Solution
$$\boxed{\mathrm{CaCO_3(s) \rightarrow CaO(s) + CO_2(g)}}$$

### Q5
> [!INDICATION]
> Loi de Hess : $\Delta_r H^\circ = \sum \Delta_f H^\circ(\text{produits}) - \sum \Delta_f H^\circ(\text{réactifs})$.

#### Solution
$$\Delta_r H^\circ(298\ \mathrm{K}) = -635 - 393 + 1208$$

$$\boxed{\Delta_r H^\circ(298\ \mathrm{K}) = +180\ \mathrm{kJ\cdot mol^{-1}}}$$

**Endothermique** : il faut fournir de l'énergie, d'où le chauffage à ≈ 900 °C et le coût énergétique de l'opération.

### Q6
> [!INDICATION]
> Variance d'un système réactif : $v = C + 2 - \varphi - r$ (constituants, phases, réactions indépendantes).

#### Solution
$C = 3$ (CaCO₃, CaO, CO₂), $\varphi = 3$ (2 solides + gaz), $r = 1$ :

$$v = 3 + 2 - 3 - 1$$

$$\boxed{v = 1}$$

Le système est **monovariant**. Le CO₂ est le seul gaz et les deux solides sont purs. Les deux paramètres intensifs $T$ et $P$ sont donc liés par l'unique relation $P/p^\circ=K^\circ(T)$ à l'équilibre. Une fois la pression fixée à 1 bar, il ne reste aucun degré de liberté pour la coexistence des trois phases.

### Q7
> [!INDICATION]
> Approximation d'Ellingham : $\Delta_r H^\circ$ et $\Delta_r S^\circ$ constants ; calculer $\Delta_r S^\circ$ puis $\Delta_r G^\circ(T)$, et $K^\circ(T) = \exp(-\Delta_r G^\circ/RT)$.

> [!INDICATION]
> À l'équilibre, $p_{\mathrm{CO_2},eq} = K^\circ p^\circ$ ; comparer à la pression opératoire (1 bar) et conclure sur le sens de la réaction et la nature de l'état final.

#### Solution
Approximations : Ellingham, CO₂ gaz parfait, solides purs d'activité 1, $p^\circ = 1$ bar.

$$\Delta_r S^\circ = 213{,}6 + 39{,}7 - 92{,}9 = 160{,}4\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$$

$$\Delta_r G^\circ(1173\ \mathrm K)\simeq (180\,000-1173\times160{,}4)\ \mathrm{J\cdot mol^{-1}}\simeq -8\,149\ \mathrm{J\cdot mol^{-1}}$$

$$K^\circ(1173\ \mathrm{K}) = \exp\!\left(\frac{8\,149}{8{,}31\times1173}\right) \approx 2{,}3$$

$$\boxed{p_{\mathrm{CO_2},\text{éq}} = K^\circ\,p^\circ \approx 2{,}3\ \mathrm{bar}}$$

À 900 °C, la pression d'équilibre de 2,3 bar est supérieure à la pression imposée. Dans le réacteur initialement vide, le CO₂ est le seul gaz. Tant que les deux solides coexistent à 1 bar, $Q_r=p_{\mathrm{CO_2}}/p^\circ=1<K^\circ$, donc $\Delta_r G<0$.

La décomposition se poursuit jusqu'à épuisement de la calcite. Il y a **rupture de l'équilibre** par disparition d'une phase solide. Le choix de 900 °C permet ainsi une conversion complète à 1 bar. Ce calcul thermodynamique ne renseigne pas sur la vitesse.

> [!METHODE]
> Écrire le quotient de réaction avec les activités des solides purs égales à 1. Ici, le seul gaz a pour coefficient stœchiométrique 1, d'où $K^\circ=p_{\mathrm{CO_2},\text{éq}}/p^\circ$ à l'équilibre.

**I.1.2 — Obtention de la chaux éteinte**

> Rappel de cours : **bilan thermique en transformation adiabatique monobare** : $\Delta H = Q_p = 0$. On décompose en deux étapes (réaction à 298 K via $\Delta_r H^\circ$, puis chauffage des produits et des réactifs en excès de 298 K à $T_f$ via les $C_p^\circ$). **Produit de solubilité** : pour $\mathrm{A_aB_b(s) \rightleftharpoons aA + bB}$, $K_s = [A]^a[B]^b$ à la saturation.

### Q8
> [!INDICATION]
> Calculer $\Delta_r H^\circ$ de l'extinction CaO + H₂O → Ca(OH)₂, identifier le réactif limitant, puis écrire $\Delta H = 0$ : $n\Delta_r H^\circ + C_{tot}(T_f - 298) = 0$.

> [!INDICATION]
> Le milieu final est constitué du Ca(OH)₂ formé et de l'eau **restante** (l'eau est en grand excès) ; ne pas chauffer le CaO initial, qui est entièrement consommé.

#### Solution
Avec $\rho_{\mathrm{eau}}\simeq 1\ \mathrm{kg\cdot L^{-1}}$, on obtient $n_{\mathrm{H_2O}}=600\,000/18{,}0\simeq 33\,333\ \mathrm{mol}$ et $n_{\mathrm{CaO}}=100\,000/56{,}1\simeq 1\,783\ \mathrm{mol}$. La réaction étant équimolaire, CaO est limitant.

$$\Delta_r H^\circ = -986 + 635 + 285 = -66\ \mathrm{kJ\cdot mol^{-1}}$$

En l'absence d'échange thermique et de travail autre que celui des forces de pression, $\Delta H=0$. On calcule l'enthalpie de réaction à 298 K, puis celle de l'échauffement du mélange final, à capacités thermiques constantes et sans vaporisation. Pour $n=n_{\mathrm{CaO}}$ et $n_0=n_{\mathrm{H_2O}}$ initialement, on a

$$0=n\Delta_rH^\circ+\big[n C_p^\circ(\mathrm{Ca(OH)_2})+(n_0-n)C_p^\circ(\mathrm{H_2O})\big](T_f-298\ \mathrm K).$$

$$T_f \simeq 298 + \frac{1\,783\times66\times10^{3}}{1\,783\times87{,}5 + 31\,551\times33{,}6}\quad\text{(en K)}$$

$$\boxed{T_f \approx 395\ \mathrm{K} \approx 122\ ^\circ\mathrm{C}}$$

Ce résultat utilise la valeur imprimée $C_p^\circ(\mathrm{H_2O}(\ell))=33{,}6\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$. Il suppose une pression suffisante pour maintenir l'eau liquide. À 1 bar, avec cette donnée, le mélange atteindrait l'ébullition vers 373 K et une partie de l'eau se vaporiserait. Avec la valeur usuelle de l'eau liquide, environ $75{,}3\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}}$, le même bilan donnerait environ 344 K.

**Régulation** — Faire circuler de l'eau froide dans un serpentin et ajuster son débit à la température mesurée. L'ajout progressif de chaux limite la puissance à évacuer mais ne modifie pas à lui seul le bilan adiabatique.

> [!PIEGE]
> Ne pas inclure la capacité thermique du CaO initial dans le bilan (il est consommé) et ne pas oublier de chauffer à la fois Ca(OH)₂ et l'eau restante.

### Q9
> [!INDICATION]
> Écrire $K_s = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = 4s^3$ à la saturation ; en déduire $s$, puis la masse par litre.

> [!INDICATION]
> pH via $[\mathrm{OH^-}] = 2s$, $\mathrm{pOH} = -\log[\mathrm{OH^-}]$ et $\mathrm{pH} = 14 - \mathrm{pOH}$ ($K_e = 10^{-14}$).

#### Solution
Pour une mole de Ca(OH)₂ dissoute, on obtient une mole de Ca²⁺ et deux moles de OH⁻. En négligeant l'autoprotolyse de l'eau, $[\mathrm{Ca^{2+}}]=s$ et $[\mathrm{OH^-}]=2s$. À saturation, pour les concentrations exprimées en mol/L, $K_s=4s^3=10^{-5{,}3}$.

$$\begin{aligned}
s &= \left(\frac{K_s}{4}\right)^{1/3}\\
  &\simeq \left(\frac{5{,}0\times10^{-6}}{4}\right)^{1/3}\ \mathrm{mol\cdot L^{-1}}\\
  &\simeq 1{,}08\times10^{-2}\ \mathrm{mol\cdot L^{-1}}.
\end{aligned}$$

$$\boxed{s_m=s\,M(\mathrm{Ca(OH)_2})\simeq 0{,}80\ \mathrm{g\cdot L^{-1}}}$$

On a $[\mathrm{OH^-}]\simeq 2{,}16\times10^{-2}\ \mathrm{mol\cdot L^{-1}}$, soit $\mathrm{pOH}\simeq 1{,}67$. L'autoprotolyse est bien négligeable devant cet apport d'ions hydroxyde.

$$\boxed{\mathrm{pH} = 14 - \mathrm{pOH} \approx 12{,}3}$$

**I.1.3 — Chaulage d'une eau usée**

> Rappel de cours : **diagramme E–pH** — les frontières délimitent des domaines de prédominance des espèces dissoutes ou d'existence des solides ; une frontière horizontale échange des électrons sans H⁺/OH⁻ (pente 0), une frontière verticale traduit un équilibre sans transfert d'électrons, une frontière oblique échange e⁻ et H⁺/OH⁻ avec une pente de $\pm 0{,}06\times(\text{nb H}^+)/n$ V par unité de pH à 25 °C ($RT\ln 10/F = 0{,}06$ V). **Réacteur ouvert parfaitement agité en régime permanent** : bilan entrée − sortie − consommé = 0, avec la concentration interne = concentration de sortie ; on définit le **temps de passage** $\tau = V/D_V$. **Modèle de Langmuir** : adsorption monocouche sur sites équivalents et indépendants ; à l'équilibre $q_e = KC_e/(1+KC_e)$.

### Q10
> [!INDICATION]
> Classer les espèces par degré d'oxydation, puis comparer le nombre de groupes hydroxyde liés au zinc(II) quand le pH augmente.

#### Solution
- ① = $\mathrm{Zn^{2+}(aq)}$ (domaine acide, haut potentiel) ;
- ② = $\mathrm{Zn(OH)_2(s)}$ (hydroxyde solide) ;
- ③ = $\mathrm{Zn(OH)_4^{2-}(aq)}$ (complexe soluble formé en excès d'ions hydroxyde) ;
- ④ = $\mathrm{Zn(s)}$ (métal, bas potentiel).

Le zinc est au degré 0 dans le métal et au degré +II dans les trois autres espèces. Quand le pH augmente, l'hydroxyde de zinc précipite puis se redissout en milieu très basique en raison de son caractère amphotère.

### Q11
> [!INDICATION]
> La frontière horizontale Zn²⁺/Zn(s) est tracée à la concentration du traceur $c = 1{,}0\times10^{-3}$ mol/L : appliquer la loi de Nernst avec $n = 2$.

#### Solution
$$\begin{aligned}
E &= E^\circ + \frac{0{,}06}{2}\log\!\left(\frac{[\mathrm{Zn^{2+}}]}{c^\circ}\right)\\
  &= E^\circ - 0{,}09\ \mathrm V\\
  &= -0{,}85\ \mathrm V.
\end{aligned}$$

$$\boxed{E^\circ(\mathrm{Zn^{2+}/Zn}) = -0{,}76\ \mathrm{V}}$$

### Q12
> [!INDICATION]
> Écrire les demi-équations des frontières ②/④ (avec H⁺) et ③/④ (avec OH⁻) ; loi de Nernst, avec $[\mathrm{OH^-}] = 10^{\mathrm{pH}-14}$.

> [!INDICATION]
> Pente = $-\dfrac{0{,}06}{n}\times(\text{nombre de H}^+)$ par unité de pH ; compter les H⁺/OH⁻ impliqués pour $n = 2$ électrons.

#### Solution
Frontière ②/④ — Pour $\mathrm{Zn(OH)_2(s) + 2H^+ + 2e^- \rightleftharpoons Zn(s) + 2H_2O}$, le terme variable de la loi de Nernst vaut $-(0{,}06/2)\times 2\,\mathrm{pH}$.

$$\boxed{b = -0{,}06\ \mathrm{V}\ \text{par unité de pH}}$$

Frontière ③/④ — Pour $\mathrm{Zn(OH)_4^{2-} + 2e^- \rightleftharpoons Zn(s) + 4OH^-}$, l'activité du complexe est fixée. Le terme variable vaut $-(0{,}06/2)\times 4\log a(\mathrm{OH^-})$ avec $\log a(\mathrm{OH^-})=\mathrm{pH}-14$.

$$\boxed{d = -0{,}12\ \mathrm{V}\ \text{par unité de pH}}$$

Les données de la figure 1 et les coefficients fournis sont légèrement discordants. À pH 6,50, la droite ②/④ donne $-0{,}82\ \mathrm V$ au lieu des $-0{,}85\ \mathrm V$ de la frontière ①/④. Cet écart ne change pas les pentes déduites des demi-équations.

> [!METHODE]
> Écrire la demi-équation dans le sens de la réduction. Pour $n$ électrons reçus, la consommation de $m$ ions H⁺ ou la production de $m$ ions OH⁻ donne dans les deux cas une pente de $-0{,}06\,m/n$ V par unité de pH.

### Q13
> [!INDICATION]
> Déterminer le pH de séparation des domaines ② et ③ au point commun des deux frontières obliques. Comparer au pH de la solution saturée de chaux.

#### Solution
À la jonction des deux frontières obliques, $a+b\,\mathrm{pH}=c+d\,\mathrm{pH}$. Avec les coefficients fournis, la limite entre ② et ③ vaut donc

$$\mathrm{pH}_{2/3}=\frac{c-a}{b-d}\simeq 13{,}8.$$

Le pH de l'effluent dépend de la dose de chaux. Le chaulage vise à dépasser 6,50 pour entrer dans le domaine ②. Même la solution saturée de Q9, de pH 12,3, reste en dessous du seuil de redissolution. L'espèce formée est donc

$$\boxed{\mathrm{Zn(OH)_2(s)}\ \text{(hydroxyde de zinc précipité)}}$$

### Q14
> [!INDICATION]
> Bilan de matière en régime permanent sur Zn²⁺ : $D_V[\mathrm{Zn^{2+}}]_e - D_V[\mathrm{Zn^{2+}}]_s - V\,v = 0$ avec $v = k[\mathrm{Zn^{2+}}]_s$ (réacteur parfaitement agité).

> [!INDICATION]
> Définir le taux de conversion $\alpha$ et le temps de passage $\tau = V/D_V$, puis éliminer les concentrations.

#### Solution
À débit volumique constant, l'agitation parfaite impose dans le réacteur la concentration de sortie. En régime permanent, la quantité de zinc(II) dissous ne varie plus, d'où

$$D_V[\mathrm{Zn^{2+}}]_e - D_V[\mathrm{Zn^{2+}}]_s - V\,k\,[\mathrm{Zn^{2+}}]_s = 0.$$

Le taux de conversion vaut $\alpha=1-[\mathrm{Zn^{2+}}]_s/[\mathrm{Zn^{2+}}]_e$. En divisant le bilan par le débit molaire d'entrée, on trouve $\alpha=(kV/D_V)(1-\alpha)$, puis

$$\boxed{\alpha = \frac{k\tau}{1 + k\tau}}$$

avec le temps de passage $\boxed{\tau = \dfrac{V}{D_V}}$.

> [!METHODE]
> Réacteur ouvert agité (CSTR) en régime permanent, réaction d'ordre 1 : $\alpha = k\tau/(1+k\tau)$ — à rapprocher de la conversion dans un réacteur fermé (loi intégrale du 1er ordre).

### Q15
> [!INDICATION]
> Inverser la relation $\alpha = k\tau/(1+k\tau)$ pour $\alpha = 0{,}99$, puis $V = \tau D_V$.

#### Solution
$k\tau = \dfrac{\alpha}{1-\alpha} = 99$, donc $\tau = \dfrac{99}{40} = 2{,}475$ h (avec $k = 4{,}0\times10^{1}$ h⁻¹) :

$$V = \tau\,D_V = 2{,}475\times5{,}0$$

$$\boxed{V \approx 12\ \mathrm{m^3}\ (12{,}4\ \mathrm{m^3})}$$

**I.2 — Traitement par adsorption (modèle de Langmuir)**

### Q16
> [!INDICATION]
> Quelle égalité entre vitesses traduit l'équilibre sur les sites d'adsorption ?

> [!INDICATION]
> Diviser le numérateur et le dénominateur de $q_e$ par la densité de sites libres.

#### Solution
À l'équilibre, $v_{\mathrm{ads}}=v_{\mathrm{des}}$, donc

$$k_{\mathrm{ads}}\,C_e[S_{\mathrm{libre}}]=k_{\mathrm{des}}\,C_{\mathrm{ads}}.$$

Le rapport $C_{\mathrm{ads}}/[S_{\mathrm{libre}}]$ vaut donc $K C_e$, où $K=k_{\mathrm{ads}}/k_{\mathrm{des}}$. On divise les deux termes de la fraction $q_e=C_{\mathrm{ads}}/([S_{\mathrm{libre}}]+C_{\mathrm{ads}})$ par la densité de sites libres.

$$\boxed{q_e = \frac{K\,C_e}{1 + K\,C_e}}$$

Si $C_e$ est exprimée en mg/L, $K$ s'exprime en L/mg.

### Q17
> [!INDICATION]
> Inverser l'expression de $q_e$ pour faire apparaître $1/q_e$ en fonction de $1/C_e$.

#### Solution
$$\frac{1}{q_e} = \frac{1 + K\,C_e}{K\,C_e} = 1 + \frac{1}{K}\cdot\frac{1}{C_e}$$

$$\boxed{\frac{1}{q_e} = a' + \frac{b'}{C_e}}$$

avec $a' = 1$ et $b' = \dfrac{1}{K}$.

### Q18
> [!INDICATION]
> Sur le graphe linéaire $1/q_e = f(1/C_e)$, comparer les droites : à $C_e$ donnée, le cation le plus adsorbé a le $q_e$ le plus grand, donc le $1/q_e$ le plus petit.

> [!INDICATION]
> Repérer dans la légende les carrés pleins, les carrés vides et les disques. Comparer les trois ordonnées à une même abscisse dans la zone commune aux droites.

#### Solution
À même concentration résiduelle $C_e$, l'adsorption est maximale pour la plus petite valeur de $1/q_e$. À $1/C_e=1\ \mathrm{L\cdot mg^{-1}}$, la droite des disques noirs (Zn) passe au-dessous de celle des carrés vides (Cd), elle-même sous celle des carrés pleins (Cu). Le cation le plus efficacement adsorbé dans ces essais est donc **Zn²⁺**.

> [!PIEGE]
> Le graphe permet de classer les cations sans connaître le facteur d'échelle. Avec la définition de Q16, on a $0<q_e\le 1$ pour $C_e>0$, donc $1/q_e\ge 1$. Les petites valeurs portées en ordonnée ne peuvent pas être lues telles quelles comme des inverses de fractions de sites occupés.

#### Compléments de cours — Partie I (chaulage, zinc, adsorption)

**Structure type NaCl.** Dans une maille NaCl, l'un des ions (le plus gros, souvent l'anion) occupe un réseau cubique faces centrées et l'autre occupe tous les sites octaédriques (milieux des arêtes + centre). Conséquences : coordinence 6 pour les deux ions, 4 motifs par maille (8 sommets × 1/8 + 6 faces × 1/2 = 4 anions ; 12 arêtes × 1/4 + 1 centre = 4 cations), et contact ionique suivant une arête : $a = 2(r_+ + r_-)$. La masse volumique se calcule par $\rho = ZM/(N_A a^3)$ (Q1–Q3).

**Thermochimie des équilibres solide/gaz.** Pour $\mathrm{CaCO_3(s) \rightleftharpoons CaO(s) + CO_2(g)}$, la variance vaut $v = C + 2 - \varphi - r = 3 + 2 - 3 - 1 = 1$ : à T fixée, $p_{\mathrm{CO_2},eq}$ est imposée (Q6).

Dans l'approximation d'Ellingham ($\Delta_r H^\circ$, $\Delta_r S^\circ$ constants), $\Delta_r G^\circ(T) = \Delta_r H^\circ - T\Delta_r S^\circ$ et $K^\circ(T) = \exp(-\Delta_r G^\circ/RT)$ ; comme les solides sont purs (activité 1), $K^\circ = p_{\mathrm{CO_2}}/p^\circ$ (Q7).

La température de décomposition à 1 bar est $T = \Delta_r H^\circ/\Delta_r S^\circ \approx 1122$ K (≈ 850 °C) : au-delà, $p_{eq} > 1$ bar, la décomposition est totale à 1 bar.

**Bilan thermique d'une transformation adiabatique monobare.** Si le réacteur est calorifugé et la transformation monobare, $\Delta H = Q_p = 0$. On décompose : réaction à 298 K ($\Delta H = n\Delta_r H^\circ(298)$), puis chauffage des produits et de l'eau restante jusqu'à $T_f$ ($\Delta H = C_{tot}(T_f - 298)$). Le réactif limitant étant entièrement consommé, sa capacité thermique n'intervient pas (Q8).

**Solubilité** : $K_s = [\mathrm{Ca^{2+}}][\mathrm{OH^-}]^2 = 4s^3$ à la saturation, d'où $s = (K_s/4)^{1/3}$, puis le pH via $K_e$ (Q9).

**Diagramme E–pH et précipitation.** Conventions : on trace les frontières à la concentration de traceur $c$ ; une frontière horizontale (métal/ion) suit $E = E^\circ + (0{,}06/n)\log c$ ; une frontière oblique échange $n$ électrons et $m$ protons, de pente $-0{,}06\,m/n$ V/pH (Q11–Q12). Le chaulage permet ici d'atteindre le domaine d'existence de Zn(OH)₂, entre les domaines de Zn²⁺ et du complexe soluble en milieu très basique (Q13).

**Réacteur ouvert parfaitement agité (CSTR) en régime permanent.** Bilan sur l'espèce consommée : $D_V C_e - D_V C_s - V\,v = 0$, avec $v = kC_s$ (ordre 1, réacteur agité → concentration interne = concentration de sortie). Avec $\alpha = 1 - C_s/C_e$ et $\tau = V/D_V$ (temps de passage), on obtient $\alpha = k\tau/(1+k\tau)$ (Q14–Q15).

**Adsorption de Langmuir.** Hypothèses : monocouche, sites équivalents et indépendants, adsorption totale quand tous les sites sont occupés. Vitesses $v_{\mathrm{ads}} = k_{\mathrm{ads}} C_e [S_{\mathrm{libre}}]$, $v_{\mathrm{des}} = k_{\mathrm{des}} C_{\mathrm{ads}}$ ; à l'équilibre, $q_e = KC_e/(1+KC_e)$ avec $K = k_{\mathrm{ads}}/k_{\mathrm{des}}$. Linéarisation : $1/q_e = 1 + (1/K)(1/C_e)$, de pente $1/K$ et d'ordonnée à l'origine 1 pour la fraction de sites occupés définie dans le sujet (Q16–Q18).

**Partie II — L'eau comme source d'énergie**

**II.1 — L'osmose à pression retardée**

> Rappel de cours : **potentiel chimique d'un liquide pur incompressible** : $\mu(T,P) = \mu^\circ(T) + V^*(P - p^\circ)$. **Solution idéale** : l'activité du solvant vaut sa fraction molaire, d'où $\mu = \mu^\circ + V^*(P-p^\circ) + RT\ln x$. L'eau migre spontanément vers le potentiel chimique le plus faible. À l'équilibre entre deux compartiments, la différence de pression qui compense l'écart de potentiel chimique est la **pression osmotique** $\pi$. En solution diluée d'électrolyte, $\pi = i\,C_{sel}RT$ (loi de van't Hoff, $i$ = nombre d'ions par formule).

### Q19
> [!INDICATION]
> Quel terme du potentiel chimique tient compte de la pression du liquide ? Dans quel compartiment faut-il aussi faire intervenir la fraction molaire de l'eau ?

#### Solution
On suppose l'eau liquide incompressible et la solution idéale. Dans l'eau douce, l'activité de l'eau vaut 1. Dans l'eau de mer, elle vaut la fraction molaire de l'eau. On obtient
$$\mu_{\text{eau douce}} = \mu^\circ_{\mathrm{H_2O}} + V^*(\mathrm{H_2O(l)})\,(P_2 - p^\circ)$$

$$\mu_{\text{eau de mer}} = \mu^\circ_{\mathrm{H_2O}} + V^*(\mathrm{H_2O(l)})\,(P_1 - p^\circ) + RT\ln x(\mathrm{H_2O(l)})$$

### Q20
> [!INDICATION]
> Initialement $P_1 = P_2$ : comparer les deux potentiels chimiques ; comme $x < 1$, $\ln x < 0$. Dans quel sens migre l'eau ?

#### Solution
$$\mu_{\text{eau de mer}} - \mu_{\text{eau douce}} = RT\ln x(\mathrm{H_2O(l)}) < 0$$

L'eau migre du potentiel chimique le plus élevé vers le plus faible : **de l'eau douce vers l'eau de mer**, à travers la membrane semi-perméable.

### Q21
> [!INDICATION]
> À l'équilibre, égaliser les deux potentiels chimiques ; $\pi = P_1 - P_2$ est la pression osmotique.

#### Solution
À l'équilibre, le potentiel chimique de l'eau est le même dans les deux compartiments. En soustrayant les expressions de Q19 et en prenant la fraction molaire à l'équilibre, il vient
$$V^*(\mathrm{H_2O(l)})\,(P_1 - P_2) = -RT\ln x(\mathrm{H_2O(l)})$$

$$\boxed{\pi = -\frac{RT}{V^*(\mathrm{H_2O(l)})}\,\ln x(\mathrm{H_2O(l)})}$$

### Q22
> [!INDICATION]
> Écrire la fraction molaire de l'eau en comptant séparément les ions dissous, puis utiliser le développement de $\ln(1+u)$ pour $u$ petit.

#### Solution
Notons $n_e$ la quantité d'eau et $n_i$ la quantité totale d'ions. Dans la limite diluée, $n_i\ll n_e$, donc

$$\begin{aligned}
\ln x(\mathrm{H_2O})&=-\ln(1+n_i/n_e)\\
&\simeq -n_i/n_e.
\end{aligned}$$

Avec $V\simeq V^* n_e$, la Q21 donne $\pi\simeq RT\,n_i/V$. Le chlorure de sodium est totalement dissocié. Chaque ion chlorure s'accompagne d'un ion sodium, donc $n_i/V=2C$, où $C=[\mathrm{Cl^-}]$ est exprimée en mol·m⁻³. Dans cette approximation,

$$\boxed{\pi = 2RT\,C}$$

> [!PIEGE]
> Ne pas oublier le facteur 2 : NaCl est dissocié en deux ions. Et $C$ doit être en mol·m⁻³ (1 mol/L = 10³ mol/m³).

### Q23
> [!INDICATION]
> Calculer $C$ (mol/m³) pour 34 g/L de NaCl, puis $\pi = 2RT C$ à 293 K. Que se passe-t-il si $\Delta P > \pi$ ?

#### Solution
$C = \dfrac{34}{58{,}4} = 0{,}582$ mol/L $= 582$ mol·m⁻³ :

$$\pi \simeq 2\times8{,}31\times293\times\frac{34\,000}{58{,}4}\ \mathrm{Pa}$$

$$\boxed{\pi \simeq 2{,}84\times10^{6}\ \mathrm{Pa}\simeq 28{,}4\ \mathrm{bar}}$$

Cette estimation est proche des 29 bar annoncés pour une salinité approximative. Pour que l'eau migre vers l'eau de mer, il faut $P_1-P_2<\pi$. À l'égalité, le débit net s'annule. Au-delà, le flux s'inverse (osmose inverse). La limite est donc d'origine osmotique.

**II.2 — L'électrodialyse inverse**

> Pour une électrode d'argent recouverte de chlorure d'argent, l'équilibre de dissolution de AgCl relie les activités de Ag⁺ et de Cl⁻. Pour étudier la pile entière, tenir aussi compte des transferts d'ions à travers les membranes.

### Q24
> [!INDICATION]
> $E(\mathrm{AgCl/Ag}) = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$ avec $[\mathrm{Ag^+}] = K_s/[\mathrm{Cl^-}]$ ; à l'état standard du couple AgCl/Ag, $[\mathrm{Cl^-}] = 1$ mol/L.

#### Solution
En présence de AgCl solide, $a(\mathrm{Ag^+})=K_s/a(\mathrm{Cl^-})$. La relation de Nernst pour Ag⁺/Ag devient

$$E=E^\circ(\mathrm{Ag^+/Ag})+0{,}06\log K_s-0{,}06\log a(\mathrm{Cl^-}).$$

Le potentiel standard de AgCl/Ag est la valeur pour $a(\mathrm{Cl^-})=1$, soit

$$E^\circ(\mathrm{AgCl/Ag}) = 0{,}80 + 0{,}06\times(-9{,}7)$$

$$\boxed{E^\circ(\mathrm{AgCl/Ag}) = 0{,}22\ \mathrm{V}}$$

### Q25
> [!INDICATION]
> Sur la figure 6, repérer la nature et la polarité de chaque électrode. Où l'argent métallique peut-il céder un électron ?

> [!INDICATION]
> Distinguer les trois compartiments pour additionner les demi-équations et les transferts d'ions indiqués par les flèches.

#### Solution
Notons A le compartiment de droite (anode), C celui de gauche (cathode) et D la solution diluée centrale de la figure 6.

- **Anode (−)** — L'argent s'oxyde au contact des ions chlorure.

$$\mathrm{Ag_{A}(s)+Cl^-_{A}(aq)\longrightarrow AgCl_{A}(s)+e^-}$$

- **Cathode (+)** — Le chlorure d'argent se réduit.

$$\mathrm{AgCl_{C}(s)+e^-\longrightarrow Ag_{C}(s)+Cl^-_{C}(aq)}$$

L'oxydation libère les électrons à droite et la réduction les consomme à gauche. Les électrons circulent donc **de l'anode Ag vers la cathode AgCl** dans le circuit extérieur.

La somme des demi-équations donne

$$\mathrm{Ag_A+Cl^-_A+AgCl_C\longrightarrow AgCl_A+Ag_C+Cl^-_C}.$$

Pour chaque électron échangé, un ion Cl⁻ va de C vers D par l'AEM et un ion Na⁺ de A vers D par la CEM. Le chlorure libéré à la cathode compense donc celui qui quitte C. Les quantités totales de Ag et de AgCl sont conservées, mais le dépôt de AgCl croît à l'anode et diminue à la cathode. Le bilan global en solution est

$$\boxed{\mathrm{Na^+_A+Cl^-_A\longrightarrow Na^+_D+Cl^-_D}}.$$

Les deux compartiments extérieurs contiennent initialement la même solution concentrée. Ce sont les passages sélectifs d'anions à gauche et de cations à droite vers l'eau douce qui tendent à rendre la gauche positive et la droite négative.

### Q26
> [!INDICATION]
> Comparer une mesure en circuit ouvert à une mesure lorsque le courant traverse les membranes et les solutions.

#### Solution
Lorsque la pile débite, la résistance interne $R$ des solutions et des membranes provoque une **chute ohmique** $RI$. Les surpotentiels d'activation et de concentration diminuent aussi la tension aux bornes. Pour une tension à vide $E_{\mathrm{vide}}$, on peut écrire en décharge

$$U\simeq E_{\mathrm{vide}}-RI-|\eta_{\mathrm{anode}}|-|\eta_{\mathrm{cathode}}|.$$

Même à courant nul, une sélectivité imparfaite des membranes peut réduire la tension à vide par rapport au modèle idéal.

#### Compléments de cours — Partie II (osmose, pile à électrodialyse inverse)

**Potentiel chimique et osmose.** Pour un liquide pur incompressible, $\mu(T,P) = \mu^\circ(T) + V^*(P - p^\circ)$ ; dans une solution idéale, le solvant a pour activité sa fraction molaire : $\mu = \mu^\circ + V^*(P-p^\circ) + RT\ln x$ (Q19).

Tant que les pressions sont égales, $\Delta\mu = RT\ln x < 0$ : l'eau migre vers la solution (Q20). À l'équilibre, la surpression $\pi = P_1 - P_2$ compense l'écart : $\pi = -(RT/V^*)\ln x$ (Q21).

En solution diluée, $\ln x \approx -n_{\text{solutés}}/n_{solvant}$ et $V^* n_{solvant} \approx V$, d'où la loi de van't Hoff $\pi = C_{particules}RT$ : pour NaCl ($i = 2$), $\pi = 2RT[\mathrm{Cl^-}]$ avec $[\mathrm{Cl^-}]$ en mol·m⁻³ (Q22–Q23).

Si $\Delta P > \pi$, le flux s'inverse (osmose inverse) : la pression osmotique est la limite à laquelle le débit s'annule (environ 28,4 bar pour l'eau de mer à 20 °C).

**Pile de concentration (électrodialyse inverse).** Le couple AgCl/Ag a pour potentiel $E = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log[\mathrm{Ag^+}]$ avec $[\mathrm{Ag^+}] = K_s/[\mathrm{Cl^-}]$ ; à $[\mathrm{Cl^-}] = 1$ mol/L, $E^\circ(\mathrm{AgCl/Ag}) = E^\circ(\mathrm{Ag^+/Ag}) + 0{,}06\log K_s = 0{,}22$ V (Q24). Aux électrodes : anode Ag + Cl⁻ → AgCl + e⁻ (à droite), cathode AgCl + e⁻ → Ag + Cl⁻ ; bilan = transfert de NaCl du concentré vers le dilué (Q25). Les deux solutions d'électrode ont la même salinité initiale. La tension vient des membranes sélectives. Elle diminue si les membranes laissent passer les ions de signe opposé à ceux prévus et, en décharge, du fait de la chute ohmique et des surpotentiels (Q26).

## Problème 2 — Synthèse du (−)-spirangien A

> La mesure du pouvoir rotatoire et la détermination des configurations par les règles de Cahn, Ingold et Prelog donnent des informations distinctes. Pour le dénombrement, examiner tous les éléments de stéréoisomérie de configuration de la figure 7.

### Q27
> [!INDICATION]
> À quelle grandeur mesurée au polarimètre le signe se rapporte-t-il ?

#### Solution
Le symbole (−) indique un **pouvoir rotatoire négatif**. Le composé est **lévogyre**. Pour un observateur qui regarde vers la source, le plan de polarisation d'une lumière polarisée rectilignement tourne vers la gauche ($\alpha<0$), dans les conditions de mesure (solvant, température, concentration et longueur d'onde donnés). Ce signe ne préjuge pas de la configuration absolue des centres stéréogènes.

### Q28
> [!INDICATION]
> Découper la figure 7 en chaînes latérales et en deux cycles. Ne compter qu'une fois l'atome commun aux cycles.

> [!INDICATION]
> Pour chaque double liaison, comparer les deux substituants de chacun des carbones. Vérifier si une symétrie identifie des configurations.

#### Solution
La figure 7 comporte **14 carbones tétraédriques à quatre substituants différents**. On en compte 3 sur la chaîne en haut à gauche, 3 dans chacun des deux cycles en dehors du carbone spiro, 1 au centre spiro (les deux chemins par les oxygènes sont différents) et 4 sur la chaîne de droite, dont 3 avant le polyène et 1 portant OMe après celui-ci.

Les **6 doubles liaisons C=C** (une isolée et cinq conjuguées) admettent chacune deux configurations $E/Z$. C'est aussi le cas de la double liaison isolée, dont un carbone porte H et un méthyle, et l'autre un méthyle et le reste de la chaîne.

On a donc **20 sites stéréogènes**. Sans symétrie identifiant deux configurations, le nombre théorique de stéréoisomères de configuration est

$$\boxed{2^{14}\times 2^6=2^{20}=1\,048\,576}.$$

À géométrie des six doubles liaisons fixée, il ne resterait que $2^{14}=16\,384$ configurations.

### Q29
> [!INDICATION]
> Examiner ce qui est lié au carbone porteur de OH, au carbone commun aux deux cycles et à l'oxygène voisin du carbonyle.

#### Solution
Les trois encadrés de la figure 7 montrent, de gauche à droite,

- un **alcool secondaire** $\mathrm{{-}CH(OH){-}}$,
- un **acétal cyclique** (spirocétal), dont le carbone commun aux deux cycles est lié à deux oxygènes d'éther et à deux carbones,
- un **acide carboxylique** $\mathrm{{-}C(=O)OH}$.

### Q30
> [!INDICATION]
> Règles CIP au carbone stéréogène du malate de diméthyle : classer les 4 substituants par Z décroissant des atomes liés.

> [!INDICATION]
> Pour départager les deux atomes de carbone, tenir compte de la duplication de l'oxygène dans la liaison C=O.

#### Solution
Les priorités sont $\mathrm{OH>CO_2Me>CH_2CO_2Me>H}$. Pour les deux carbones directement liés au centre, on compare les listes (O, O, O) et (C, H, H). Sur la figure 8, OH pointe vers l'avant et H vers l'arrière. Le parcours 1 → 2 → 3 est antihoraire, ce qui donne

$$\boxed{\text{descripteur stéréochimique} = (S)}$$

### Q31
> [!INDICATION]
> Distinguer le rôle du catalyseur des moyens de déplacer les deux équilibres d'estérification.

#### Solution
On chauffe l'acide malique à reflux dans un **large excès de méthanol** anhydre, en présence d'une quantité catalytique d'acide sulfurique. La catalyse acide et le chauffage accélèrent l'estérification de Fischer. L'excès de méthanol déplace les deux équilibres vers le diester.

On peut aussi piéger l'eau formée à l'aide d'un tamis moléculaire adapté. L'eau et le méthanol étant miscibles, on ne peut pas les séparer par simple décantation du condensat.

### Q32
> [!INDICATION]
> Comment augmenter l'électrophilie du carbone du groupe carboxyle, puis permettre le départ d'une molécule neutre ?

#### Solution
On traite le groupe $\mathrm{R{-}CO_2H}$ avec $\mathrm{R=HOOC{-}CH_2{-}CH(OH){-}}$. Chaque étape de l'estérification de Fischer est réversible.

1. **Protonation** du carbonyle. Un doublet libre de son oxygène capte un proton du catalyseur acide. Le carbone de l'ion $\mathrm{R{-}C(=OH^+){-}OH}$ est alors plus électrophile.
2. **Addition** du méthanol. Un doublet de son oxygène attaque le carbone du carbonyle et le doublet $\pi$ se déplace vers l'oxygène. On obtient $\mathrm{R{-}C(OH)_2{-}O^+(H)Me}$.
3. **Transferts de protons** par l'intermédiaire du solvant. Le groupe méthoxy protoné perd un proton et un groupe OH est protoné, donnant $\mathrm{R{-}C(OH)(OH_2^+){-}OMe}$.
4. **Élimination** d'eau. Un doublet de l'oxygène de OH reforme la liaison $\pi$ et le doublet de la liaison C–OH₂⁺ part avec l'eau. Il reste $\mathrm{R{-}C(=OH^+){-}OMe}$.
5. **Déprotonation** par le solvant. On obtient l'ester $\mathrm{R{-}CO_2Me}$ et le catalyseur acide est régénéré.

### Q33
> [!INDICATION]
> Repérer le carbone de l'ester devenu le carbone de l'alcool primaire dans B. Après la première addition d'hydrure, quel groupe peut partir quand le carbonyle se reforme ?

#### Solution
On note $\mathrm{R=MeO_2C{-}CH_2{-}CH(OH){-}}$. Dans le modèle demandé, on représente les transferts d'hydrure par l'action formelle de H⁻, sans attribuer les deux hydrures au NaBH₄ présent en quantité catalytique.

1. **Addition** d'un hydrure sur le carbone de l'ester voisin du groupe OH. Le doublet $\pi$ de C=O se déplace sur l'oxygène.
2. **Élimination** du méthanolate. Un doublet de O⁻ reforme C=O, tandis que le doublet de la liaison C–OMe part avec MeO⁻.

$$\begin{aligned}
\mathrm{R{-}C(=O)OMe+H^-}&\longrightarrow\mathrm{R{-}CH(O^-)(OMe)}\\
\mathrm{R{-}CH(O^-)(OMe)}&\longrightarrow\mathrm{R{-}CHO+MeO^-}.
\end{aligned}$$

3. **Seconde addition** d'hydrure sur le carbonyle de l'aldéhyde, selon le même déplacement des doublets.
4. **Protonation** de l'alcoolate lors du traitement aqueux.

$$\begin{aligned}
\mathrm{R{-}CHO+H^-}&\longrightarrow\mathrm{R{-}CH_2O^-}\\
\mathrm{R{-}CH_2O^-+H_2O}&\longrightarrow\mathrm{R{-}CH_2OH+OH^-}.
\end{aligned}$$

On retrouve **B**, $\mathrm{HOCH_2{-}CH(OH){-}CH_2{-}CO_2Me}$, avec conservation de la configuration au carbone porteur de OH.

### Q34
> [!INDICATION]
> Les deux sites en concurrence portent-ils des fonctions différentes ou une même fonction à deux positions différentes ?

#### Solution
La réduction est **régiosélective**. Les deux fonctions ester sont de même nature, mais seule celle dont le carbonyle est directement lié au carbone porteur de OH est réduite. L'autre ester reste intact.

### Q35
> [!INDICATION]
> Identifier le nucléophile et l'électrophile, puis comparer les deux écarts possibles entre une orbitale occupée et une orbitale vacante dans le tableau 1.

#### Solution
L'ion BH₄⁻ est le nucléophile. Sa **HO** (−4,0 eV) interagit avec la **BV** $\pi^*$ du carbonyle, à 0,82 eV pour l'éthanal et 0,84 eV pour la propanone. Les écarts valent respectivement 4,82 et 4,84 eV. Pour l'interaction inverse, de la HO du composé carbonylé à la BV de BH₄⁻, les écarts seraient de 22,2 et 22,1 eV. Le premier sens d'interaction est favorisé à recouvrements comparables.

### Q36
> [!INDICATION]
> Comparer la BV de l'ester (éthanoate de méthyle : 1,1 eV) à celle des aldéhydes/cétones : que devient l'écart HO–BV ? Penser aussi à la mésomérie du groupe alcoxy.

#### Solution
Écart HO(BH₄⁻)–BV(ester) = 5,1 eV > 4,8 eV : interaction prévue plus faible à recouvrement comparable ; de plus la mésomérie $n_{\mathrm{O}} \rightarrow \pi^*_{\mathrm{C=O}}$ relève la BV et diminue la charge δ+ du carbone. Dans les conditions usuelles de réduction des aldéhydes et cétones, NaBH₄ seul réduit donc très difficilement les esters.

### Q37
> [!INDICATION]
> Tester l'hypothèse du contrôle orbitalaire pour AlH₄⁻ (HO = −5,4 eV) avec l'ester : l'écart serait-il plus grand ou plus petit qu'avec BH₄⁻ ? Que prédit alors le modèle, et que se passe-t-il expérimentalement ?

> [!INDICATION]
> Comparer la polarisation des liaisons Al–H et B–H. Comment intervient-elle lors de l'approche du carbone électrophile ?

#### Solution
L'écart entre la HO de AlH₄⁻ et la BV de l'ester vaut $1{,}1-(-5{,}4)=6{,}5\ \mathrm{eV}$, contre 5,1 eV pour BH₄⁻. À recouvrements comparables, le seul critère énergétique prévoirait une interaction moins favorable pour AlH₄⁻, alors que LiAlH₄ réduit efficacement les esters.

On peut proposer un **contrôle de charge**. L'aluminium étant moins électronégatif que le bore, la liaison Al–H est davantage polarisée vers H. L'attraction électrostatique entre cet hydrogène de caractère hydrure et le carbone $\delta^+$ du carbonyle favorise le transfert.

### Q38
> [!INDICATION]
> Après substitution du chlore sur le silicium, quelle espèce capte le proton de l'alcool ? Utiliser la notation RN du sujet.

#### Solution
On note $\mathrm{R'{-}OH}$ l'alcool primaire de B, avec $\mathrm{R'=MeO_2C{-}CH_2{-}CH(OH){-}CH_2{-}}$. L'équation de la silylation s'écrit

$$\boxed{\mathrm{R'{-}OH+TBSCl+RN\longrightarrow R'{-}O{-}TBS+RNH^++Cl^-}}.$$

Le composé C conserve l'alcool secondaire. L'imidazole RN agit comme **base** en captant l'équivalent de HCl libéré. Il se retrouve sous forme d'ion imidazolium RNH⁺.

### Q39
> [!INDICATION]
> Quel autre groupe risquerait de réagir pendant la méthylation de l'alcool secondaire ? Repérer le groupe nécessaire à l'étape E → F.

#### Solution
L'étape B → C **protège sélectivement l'alcool primaire** sous forme d'éther silylé. Ainsi, seul l'alcool secondaire peut être méthylé par Me₃OBF₄ lors de C → D. Le groupe OMe ainsi installé figure dans la cible.

L'étape D → E **libère l'alcool primaire** par action de TBAF/AcOH sans cliver l'éther méthylique. L'alcool primaire peut alors être oxydé en aldéhyde.

### Q40
> [!INDICATION]
> Comparer les atomes liés au carbone qui porte le groupe OH primaire dans E, puis à ce même carbone dans F.

#### Solution
E → F est une **oxydation ménagée** de l'alcool primaire en **aldéhyde** (sans sur-oxydation en acide) : F = $\mathrm{OHC{-}CH(OMe){-}CH_2{-}CO_2Me}$.

### Q41
> [!INDICATION]
> Comparer les différents degrés d'oxydation possibles du carbone de l'alcool primaire de E. Quelle fonction expliquerait une bande O–H aussi large ?

#### Solution
Le traitement de **E** par l'eau oxygénée conduit, d'après la bande IR, à l'oxydation de l'alcool primaire jusqu'au groupe carboxyle. L'ester méthylique est conservé, de même que la configuration du carbone portant OMe.

$$\boxed{\mathrm{F' = HO_2C{-}CH(OMe){-}CH_2{-}CO_2Me}}$$

La bande large vers 3 000 cm⁻¹ est la vibration d'élongation $\nu(\mathrm{O{-}H})$ de l'acide carboxylique (2 500–3 300 cm⁻¹, élargie par les liaisons H).

### Q42
> [!INDICATION]
> Partir du signal intégrant pour 2 H et retrouver son voisin grâce à la constante de couplage commune. Remonter ensuite la chaîne jusqu'aux protons vinyliques.

> [!INDICATION]
> Stéréochimie de la double liaison : comparer le J mesuré (8,0 Hz) aux valeurs cis/trans du tableau de données.

#### Solution
G = $\mathrm{MeO_2C{-}CH_2{-}CH(OMe){-}CH{=}CH{-}I}$ (Z) ; notations figure 9 (Ha, Hb vinyliques ; Hc = CH–OMe ; Hd = CH₂) :

- $\delta = 6{,}77$ ppm (dd, $J = 8{,}0$ et 6,0 Hz, 1H) → **Hb** (couplé à Ha cis 8,0 Hz et à Hc 6,0 Hz) ;
- $\delta = 6{,}37$ ppm (d, $J = 8{,}0$ Hz, 1H) → **Ha** (carbone lié à I ; couplé seulement à Hb) ;
- $\delta = 4{,}16$ ppm (td, $J = 7{,}0$ et 6,0 Hz, 1H) → **Hc** (triplet des 2H de Hd, doublet de Hb) ;
- $\delta = 2{,}42$ ppm (d, $J = 7{,}0$ Hz, 2H) → **Hd** ($\mathrm{CH_2}$ entre ester et Hc).

Les signaux vinyliques sont au-delà de la plage indicative de 4,5 à 6,0 ppm. On les identifie par les couplages communs. Le signal de 2 H à 2,42 ppm, dans la plage du CH₂ voisin d'un carbonyle, partage le couplage de 7,0 Hz avec Hc. Le couplage de 6,0 Hz relie Hc à Hb, ce qui désigne le doublet de doublets.

$^{3}J(\mathrm{Ha{-}Hb}) = 8{,}0$ Hz correspond à des protons **cis** (trans à 15 Hz). Les groupes prioritaires, I et la chaîne carbonée, sont donc du même côté de la double liaison, de configuration $\boxed{(Z)}$.

> [!METHODE]
> Attribution RMN : δ (tables) → multiplicité (règle n+1) → J (identifier les couplages cis/trans et vicinal) → stéréochimie.

### Q43
> [!INDICATION]
> Repérer dans F le proton dont l'arrachement ferait perdre sa configuration au seul carbone asymétrique.

> [!INDICATION]
> Écrire deux formes mésomères de la base conjuguée. Quelle est la géométrie du carbone qui a perdu le proton ?

#### Solution
La base forte $\mathrm{R_2N^-}$ peut arracher le proton du carbone stéréogène en position $\alpha$ de l'aldéhyde de F. On obtient $\mathrm{R_2NH}$ et l'**énolate** représenté par les deux formes mésomères suivantes.

$$\mathrm{OHC{-}C^{-}(OMe){-}CH_2{-}CO_2Me \ \leftrightarrow\ \ ^{-}O{-}CH{=}C(OMe){-}CH_2{-}CO_2Me}$$

La délocalisation de la charge négative entre le carbone et l'oxygène électronégatif du carbonyle stabilise l'anion. Le carbone déprotoné devient trigonal plan. Sa reprotonation peut se faire sur les deux faces et redonner les deux énantiomères de F. Il y a donc un risque de **racémisation**.

### Q44
> [!INDICATION]
> Peser le pour et le contre : nombre d'étapes et rendement global (0,91 × 0,96 × 0,53), sélectivités, réactifs dangereux (lire les FDS), atomes non incorporés (protections).

#### Solution
- **Longueur et rendement** — Sur les six étapes de A à G, le rendement global vaut $0{,}91\times0{,}96\times0{,}53\simeq 46\,\%$. La séquence E → G, à 53 %, occasionne la perte principale. La pose et le retrait du groupe TBS consomment des réactifs sans ajouter d'atomes au produit final.
- **Sélectivité** — La réduction distingue deux esters et la silylation distingue les deux alcools de B. On obtient l'iodure vinylique de configuration (Z).
- **Dangers** — D'après les fiches de la page 15, le chlorure d'oxalyle dégage des gaz toxiques au contact de l'eau, la solution de NaHMDS est très inflammable et suspectée d'être cancérogène, et le complexe borane–diméthylsulfure est reprotoxique.
- **Stéréochimie et coût énergétique** — L'énolisation de F menace sa pureté énantiomérique (Q43). Le maintien des deux dernières étapes à −78 °C puis −100 °C impose un refroidissement coûteux.

> Pour suivre le cycle de la figure 11, repérer les liaisons rompues et formées à chaque étape. Distinguer le rôle des ligands de celui des deux fragments carbonés.

### Q45
> [!INDICATION]
> Quels sont les réactifs et le solvant d'une synthèse magnésienne ? Conditions (atmosphère, anhydre) ?

#### Solution
Pour obtenir $\mathrm{CH_2{=}C(CH_3){-}MgBr}$, on emploie du **2-bromoprop-1-ène** et des **copeaux de magnésium**.

$$\mathrm{CH_2{=}C(CH_3){-}Br + Mg \xrightarrow{THF\ anhydre} CH_2{=}C(CH_3){-}MgBr}$$

On ajoute progressivement le bromure au magnésium sous agitation, dans de la verrerie sèche munie d'un réfrigérant, sous atmosphère inerte. Le THF anhydre coordonne le magnésium. Toute trace d'eau risquerait de protoner l'organomagnésien.

### Q46
> [!INDICATION]
> As (Z = 33) a 5 électrons de valence : combien de liaisons et de doublets dans AsPh₃ ? Appliquer VSEPR.

#### Solution
3 liaisons σ As–C + 1 doublet non liant :

```text
        Ph
         |
    Ph — As :      (doublet non liant sur As)
         |
        Ph
```

Le type VSEPR AX₃E donne une **pyramide trigonale** autour de l'arsenic.

### Q47
> [!INDICATION]
> Localiser les doublets disponibles sur chaque ligand. Lequel peut occuper deux sites de coordination d'un même métal ?

#### Solution
TMEDA : **2 azotes donneurs** (ligand bidentate, chélate à 5 chaînons) ; AsPh₃ : **1 site** (doublet de As, monodentate encombré). À nombre de sites occupés identique, on prévoit des complexes **plus stables avec le TMEDA**, toutes choses égales par ailleurs. La coordination des deux azotes au même métal forme un cycle à cinq chaînons et une molécule de TMEDA peut remplacer deux ligands monodentates, ce qui favorise entropiquement la complexation (effet chélate).

### Q48
> [!INDICATION]
> Repérer les espèces qui entrent dans le cycle et celles qui en sortent. Compter les carbones entre Br et Ph avant de réunir les deux fragments.

#### Solution
La figure 11 met en jeu $\mathrm{Br{-}CH_2{-}CH_2{-}Ph}$ et le magnésien de la Q45. Le fer est régénéré. Le bilan du couplage est

$$\boxed{\begin{aligned}
&\mathrm{CH_2{=}C(CH_3){-}MgBr+Br{-}CH_2{-}CH_2{-}Ph}\\
&\quad\xrightarrow{\mathrm{FeL_2\ (cat.)}}\mathrm{CH_2{=}C(CH_3){-}CH_2{-}CH_2{-}Ph+MgBr_2}.
\end{aligned}}$$

### Q49
> [!INDICATION]
> T est situé entre (a) et (b). Quels fragments de la liaison C–Br doivent être liés au fer avant l'entrée du magnésien ?

#### Solution
T est formé à l'étape (a), avant l'arrivée du magnésien. Le fer s'insère dans la liaison C–Br. Il porte donc un ligand bromure et le groupe 2-phényléthyle en plus des deux ligands L.

$$\boxed{\mathrm{T=[Fe^{II}L_2(Br)(CH_2CH_2Ph)]}}$$

Les deux ligands L sont neutres. Le bromure et le groupe alkyle comptent chacun pour une charge formelle −1, d'où le degré d'oxydation +II du fer.

### Q50
> [!INDICATION]
> Nommer les deux étapes du cycle qui encadrent la transmétallation : entrée du C–Br sur le métal, puis sortie du produit C–C.

#### Solution
- **(a) Addition oxydante** de la liaison C–Br sur le fer(0). Le fer passe au degré +II dans T.
- À l'étape (b), la transmétallation remplace le bromure de T par le groupe $\mathrm{{-}C(CH_3){=}CH_2}$ et libère $\mathrm{MgBr_2}$.
- **(c) Élimination réductrice**. Les deux groupes carbonés portés par le fer se lient, ce qui libère le produit de Q48 et régénère le complexe de fer(0) $\mathrm{FeL_2}$.

### Q51
> [!INDICATION]
> Comparer la chaîne de cinq doubles liaisons conjuguées de la figure 7 au fragment J. À quelle extrémité reste-t-il un groupe tributylstannyle ?

> [!INDICATION]
> Reconnaître dans K un alcool primaire analogue à celui de E. Quelle séquence permettrait d'en faire le partenaire de J dans un second couplage du type du schéma 2 ?

#### Solution
J porte encore une liaison carbone–étain. En écrivant $\mathrm{J=Bu_3Sn{-}R'}$, on a

$$\mathrm{R'={-}(CH{=}CH)_4{-}CH(OMe){-}CH_2{-}CO_2Me}.$$

Depuis l'extrémité portant l'étain, les quatre doubles liaisons de J sont de configurations (E), (Z), (E), (Z). Il faut former la cinquième, de configuration (Z), à partir de l'alcool primaire de K.

1. **Différencier les alcools de K.** On peut protéger temporairement l'alcool primaire par TBSCl et imidazole comme pour B → C, puis acétyler les trois alcools secondaires avec l'anhydride éthanoïque en présence de pyridine. Le traitement par TBAF/AcOH comme pour D → E libère l'alcool primaire. On note cet intermédiaire $\mathrm{R{-}CH_2OH}$.
2. **Former l'aldéhyde** $\mathrm{R{-}CHO}$ par l'oxydation de Swern de E → F, avec chlorure d'oxalyle, DMSO et triéthylamine à −78 °C.
3. **Former l'iodure vinylique** $\mathrm{(Z){-}R{-}CH{=}CH{-}I}$ par analogie avec F → G. Le sel $\mathrm{[Ph_3PCH_2I]^+I^-}$ et NaHMDS dans le mélange THF/HMPA à −100 °C permettent d'ajouter le carbone manquant. Comme en Q43, il faut limiter l'énolisation de l'aldéhyde pour préserver le centre voisin. On retient l'isomère (Z).
4. **Coupler avec J** dans les conditions de Stille du schéma 2, avec $\mathrm{Pd_2(dba)_3}$ et $\mathrm{AsPh_3}$ dans DMF/THF à 20 °C. Les deux carbones vinyliques qui portaient I et SnBu₃ se lient avec conservation de la géométrie des doubles liaisons. En partant du fragment issu de K, on retrouve ainsi la séquence (Z), (E), (Z), (E), (Z) de la figure 7.

$$\mathrm{R{-}CH{=}CH{-}I+Bu_3Sn{-}R'\longrightarrow R{-}CH{=}CH{-}R'+Bu_3SnI}$$

5. **Libérer les alcools et l'acide.** Une hydrolyse basique des trois acétates et de l'ester méthylique, suivie d'une acidification douce du carboxylate, donne le **(−)-spirangien A**. On conserve le spirocétal et les deux éthers méthyliques de la figure 7.

#### Compléments de cours — Problème 2 (stéréochimie, mécanismes, organométalliques)

**Stéréochimie.** Le signe (−) du pouvoir rotatoire (lévogyre) est une mesure physique, distincte de la configuration absolue R/S obtenue par les règles CIP (priorités : Z décroissant des atomes directement liés, puis couches suivantes). Dans le spirangien A, les 14 centres tétraédriques et les 6 doubles liaisons stéréogènes donnent $2^{20}$ configurations en l'absence de symétrie (Q27–Q28). Le malate de diméthyle a un seul centre stéréogène ; celui de la figure 8 est (S) (Q30).

**Mécanismes usuels de la séquence.** *Estérification de Fischer* : catalyse acide, protonation du carbonyle, addition de l'alcool, transferts de protons, départ d'eau, déprotonation ; l'excès d'alcool et l'élimination de l'eau déplacent l'équilibre (Q31–Q32). *Réduction au borane* : l'hydrure attaque le carbone, l'intermédiaire s'effondre en aldéhyde (départ d'alkoxyde), réduit à son tour ; hydrolyse (Q33). La réduction de l'ester voisin de l'alcool est régiosélective (Q34). *Contrôle orbitalaire vs contrôle de charge* : sous contrôle orbitalaire, l'interaction HO(nucléophile)–BV(électrophile) domine (écarts du tableau 1 : 4,8 eV pour aldéhyde/cétone + BH₄⁻, 5,1 eV pour ester + BH₄⁻, 6,5 eV pour ester + AlH₄⁻) ; la réduction efficace par LiAlH₄ invite à envisager un **contrôle de charge** lié à la polarisation de Al–H (Q35–Q37). *Protection de fonctions* : le groupe TBS protège temporairement l'alcool primaire pendant la méthylation de l'alcool secondaire (Q38–Q39). *Oxydation de Swern* : (COCl)₂/DMSO/Et₃N à −78 °C oxyde un alcool primaire en aldéhyde sans sur-oxydation (Q40) ; le traitement de E par H₂O₂ mène à l'acide F′ (bande large ν(O–H) ≈ 3 000 cm⁻¹) (Q41).

**RMN ¹H et stéréochimie.** Déplacement chimique (tables de données), multiplicité (règle n+1), constantes de couplage $^{3}J$ (vicinal ~7 Hz, cis-CH=CH- 8 Hz, trans 15 Hz). L'énolate formé par NaHMDS sur F (Q43) explique le risque de racémisation. Pour G, J = 8,0 Hz entre H vinyliques = couplage cis → double liaison (Z) (Q42).

**Organométalliques et catalyse.** Magnésien : R–X + Mg° dans l'éther anhydre, sous inerte (Q45). VSEPR : AsPh₃ (AX₃E₁) pyramidal (Q46). Ligands : TMEDA bidentate (effet chélate → complexes plus stables qu'avec AsPh₃ monodentate) (Q47). L'addition oxydante de BrCH₂CH₂Ph sur Fe(0)L₂ donne T = [FeL₂(Br)(CH₂CH₂Ph)]. La transmétallation puis l'élimination réductrice donnent CH₂=C(CH₃)CH₂CH₂Ph (Q48–Q50). Un second couplage de Stille joint l'iodure vinylique issu de K au tétraène stannylé J (Q51).

## Bilan

**Méthodes à retenir** :

- Cristallographie : structure NaCl (coordinence 6, Z = 4, $a = 2(r_++r_-)$, $\rho = ZM/(N_A a^3)$, $d=\rho/\rho_{\mathrm{eau}}$) (Q1–Q3).
- Thermochimie : loi de Hess, variance $v = C+2-\varphi-r$, Ellingham ($K^\circ(T)$, $p_{eq}$), bilan $\Delta H = 0$ en adiabatique monobare (Q5–Q8) ; $K_s = 4s^3$, pH d'une solution saturée (Q9).
- Diagrammes E–pH : espèces par domaine, $E = E^\circ + (0,06/n)\log c$, pentes $-0,06\,m/n$ V/pH (Q10–Q13) ; CSTR ordre 1 : $\alpha = k\tau/(1+k\tau)$, $\tau = V/D_V$ (Q14–Q15) ; Langmuir : $q_e = KC_e/(1+KC_e)$, $1/q_e = 1 + (1/K)(1/C_e)$ (Q16–Q18).
- Solutions : $\mu = \mu^\circ + V^*(P-p^\circ) + RT\ln x$, $\pi = -(RT/V^*)\ln x \approx i C RT$ (van't Hoff, $i = 2$ pour NaCl) (Q19–Q23) ; électrochimie : $E^\circ(\mathrm{AgCl/Ag})$ via $K_s$, pile de concentration, irréversibilités (Q24–Q26).
- Chimie organique : stéréochimie (centres tétraédriques, configurations E/Z, règles CIP), Fischer, réduction au borane (régiosélectivité), contrôle orbitalaire (HO–BV) vs contrôle de charge, protection/déprotection, Swern, RMN (δ, multiplicité, couplage cis dans G), énolate (Q27–Q43) ; organométalliques et catalyse : magnésien, VSEPR, chélate, cycle de Kumada au fer et couplage de Stille (Q45–Q51).

**Prérequis à revoir** — Structures ioniques et empilements, thermochimie (Hess, variance, Ellingham), équilibres de solubilité et E–pH, cinétique en réacteur ouvert, adsorption de Langmuir, potentiel chimique et osmose, électrochimie des piles, stéréochimie, mécanismes d'estérification et de réduction, RMN ¹H, organométalliques et catalyse de couplage. Pour l'oxydation de Swern et l'oléfination de Wittig, on peut s'appuyer sur les transformations du schéma 1.

**Questions classiques transposables** : Q3 (densité d'une maille), Q7 (pression d'équilibre d'un gaz sur un solide, Ellingham), Q8 (bilan thermique adiabatique), Q9 (solubilité/pH), Q12 (pente E–pH), Q14–Q15 (CSTR, temps de passage), Q17 (linéarisation de Langmuir), Q21–Q23 (pression osmotique, van't Hoff), Q24 (E° d'un couple avec précipité), Q30 (CIP), Q35–Q37 (orbitales frontalières, contrôle de charge), Q42 (attribution RMN, J cis/trans), Q46–Q50 (VSEPR, ligands, cycle catalytique).
