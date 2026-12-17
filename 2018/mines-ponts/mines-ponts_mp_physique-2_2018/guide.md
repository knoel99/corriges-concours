# Mines-Ponts MP — Physique 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Seconde épreuve de physique du concours Mines-Ponts 2018, filière MP (durée 3 h, calculatrice interdite), intitulée « Et pour un neutron de plus… » : 6 pages, **33 questions**, trois parties indépendantes. Le fil conducteur est le **deutérium** (²H, « hydrogène lourd ») et son noyau le **deuton** : proportions de masse (partie I), étude classique de l'atome — raies de Balmer et élargissement Doppler thermique, qui ont permis la découverte du deutérium par Urey en 1931 (partie II), puis étude quantique du deuton modélisé par un puits de potentiel fini (partie III).

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q4)** : abondance en nombre vs proportion en masse, masse atomique, hypothèse de répartition statistique des isotopes ;
- **Partie II (Q5–Q15)** : niveaux de l'atome hydrogénoïde En = −E0/(2n²), masse réduite, série de Balmer (II.A) ; loi de composition des vitesses, invariance de la phase et effet Doppler, distribution de Boltzmann à 1D, largeur d'une gaussienne par ses points d'inflexion (II.B) ;
- **Partie III (Q16–Q33)** : équation de Schrödinger en coordonnées sphériques, séparation radiale/angular, moment cinétique quantique (III.A) ; puits carré fini, raccordement, conditions d'existence des états liés, énergie de liaison (III.B).

**Difficulté et gestion du temps** : 3 h pour 33 questions, soit environ 5 minutes par question. Les questions rapides à ne pas manquer : Q1–Q3 (proportions directes), Q5–Q6 (formules de cours + DL), Q9–Q11, Q13–Q15 (Doppler/Boltzmann), Q16, Q19, Q21 (questions de cours courtes), Q23–Q25 (puits fini, calculs directs), Q29–Q33 (puits fini, applications numériques). Les questions plus longues sont Q17, Q20, Q22 (séparation des variables) et Q26–Q28, Q32 (graphique et développement au seuil). Applications numériques à deux chiffres significatifs : poser le littéral d'abord, puis la valeur.

**Limite de la source** : extraction texte du PDF ; la courbe de la Q12 et le graphique de la Q26 sont des figures non textuelles, décrites en texte ; la formule imprimée en Q32 est partiellement illisible dans l'extraction et la relation est réétablie (voir revue). Rien n'est inventé.

## Partie I — Masses du deuton et du deutérium

Cette partie est un échauffement sur les ordres de grandeur : abondance en nombre convertie en proportion en masse (Q1), masse du noyau dans l'atome (Q2), puis statistique des molécules d'eau (Q3) et culture industrielle (Q4). **Rappel de cours** : la masse d'un atome est celle de son noyau à me près (me ≪ mp) ; une abondance « 1 pour 6420 » est un rapport de nombres d'atomes, qu'il faut pondérer par les masses pour obtenir une proportion en masse.

### Q1
> [!INDICATION]
> L'énoncé donne une abondance en nombre d'atomes ; convertir en masse signifie pondérer chaque isotope par sa masse atomique.

> [!INDICATION]
> m(²H) ≈ mp + mn et m(¹H) ≈ mp (l'électron est négligeable) : la proportion en masse vaut m(²H)/(6420 m(¹H)).

#### Solution
$$p_{\text{masse}} = \frac{m(^{2}\mathrm H)}{6420\, m(^{1}\mathrm H)}$$

$$p_{\text{masse}} \simeq \frac{m_p + m_n}{6420\, m_p}$$

$$p_{\text{masse}} = \frac{1{,}673\cdot10^{-27} + 1{,}675\cdot10^{-27}}{6420 \times 1{,}673\cdot10^{-27}}$$

$$\boxed{p_{\text{masse}} \approx 3{,}1\cdot10^{-4}}$$

Soit environ 0,031 % en masse.

> [!PIEGE]
> Ne pas confondre abondance en nombre (1/6420) et proportion en masse : le deutérium étant deux fois plus lourd, la proportion en masse vaut ≈ 2/6420, pas 1/6420.

### Q2
> [!INDICATION]
> Le deuton est le noyau (proton + neutron) ; l'atome de deutérium ajoute un seul électron. Écrire le rapport des deux masses.

#### Solution
$$\frac{m_{\text{deuton}}}{m(^{2}\mathrm H)} = \frac{m_p + m_n}{m_p + m_n + m_e}$$

$$\frac{m_{\text{deuton}}}{m(^{2}\mathrm H)} = \frac{3{,}348\cdot10^{-27}}{3{,}348\cdot10^{-27} + 9{,}1\cdot10^{-31}}$$

$$\boxed{\frac{m_{\text{deuton}}}{m(^{2}\mathrm H)} \approx 0{,}997}$$

Soit 99,7 % ; l'électron ne représente qu'environ 0,27 % de la masse de l'atome.

### Q3
> [!INDICATION]
> Modéliser la répartition de D parmi les deux atomes H de chaque molécule d'eau par une probabilité p = 1/6420 indépendante par site. Quelles sont alors les probabilités de HDO et de D2O ?

> [!INDICATION]
> Hypothèse à énoncer : répartition statistique (pas de fractionnement isotopique), les deux sites de la molécule d'eau étant équivalents.

#### Solution
Sous répartition statistique, de probabilité p = 1/6420 par site :

$$N(\mathrm{HDO}) \propto 2p(1-p)$$

$$N(\mathrm{D_2O}) \propto p^2$$

$$\frac{N(\mathrm{D_2O})}{N(\mathrm{HDO})} = \frac{p^2}{2p(1-p)}$$

$$\frac{N(\mathrm{D_2O})}{N(\mathrm{HDO})} \simeq \frac{p}{2} = \frac{1}{12840}$$

$$\boxed{\frac{N(\mathrm{D_2O})}{N(\mathrm{HDO})} \approx 7{,}8\cdot10^{-5}}$$

L'eau semi-lourde HDO est environ 1,3·10⁴ fois plus abondante que l'eau lourde D2O.

> [!METHODE]
> Pour les isotopologues d'une molécule à n sites équivalents : probabilité d'un isotopologue = p^k (1−p)^{n−k} × (nombre de façons de placer les k atomes D), ici 2 pour HDO et 1 pour D2O.

### Q4
> [!INDICATION]
> Penser aux usages où la masse (2× celle de H) ou la faible absorption des neutrons de l'eau lourde est déterminante.

#### Solution
- **modérateur de neutrons** dans les réacteurs à eau lourde (filière CANDU) : ralentissement des neutrons sans capture, permettant l'uranium naturel ;
- **source de deutérium** pour la fusion nucléaire contrôlée (plasma D–T) ;
- **traceur isotopique** et solvant deutérié (RMN, chimie, biochimie, hydrologie).

## Partie II — Étude classique de l'atome de deutérium

**II.A — Spectroscopie atomique et découverte du deutérium (Q5–Q6).** Cette sous-partie relie la formule des niveaux En = −E0/(2n²) aux longueurs d'onde de la série de Balmer, puis quantifie le déplacement des raies dû à la masse du noyau (masse réduite). **Rappel de cours** : un atome hydrogénoïde de noyau fixe a pour niveaux En = −E0/(2n²) avec E0 = me e⁴/(4πε0 ħ)² = 27,2 eV ; la transition n → n′ émet un photon d'énergie hc/λ = En − En′. Lorsque le noyau bouge, on remplace me par la masse réduite m′e = me/(1 + me/M).

### Q5
> [!INDICATION]
> Écrire la conservation de l'énergie pour la transition n → 2 : le photon émis emporte hc/λn = En − E2.

> [!INDICATION]
> Exprimer En − E2 avec En = −E0/(2n²), puis calculer λ3 et λ4 avec E0 = 27,2 eV (car E1 = −13,6 eV) et hc = 1,98·10⁻²⁵ J·m. Le domaine spectral se lit sur les valeurs trouvées.

#### Solution
$$\frac{hc}{\lambda_n} = E_n - E_2$$

$$E_n - E_2 = \frac{E_0}{2}\left(\frac{1}{4} - \frac{1}{n^2}\right)$$

$$\boxed{\frac{1}{\lambda_n} = \frac{E_0}{2hc}\left(\frac{1}{4} - \frac{1}{n^2}\right)}$$

$$\boxed{\lambda_n = \frac{8n^2 hc}{E_0(n^2 - 4)}}$$

Avec E0 = 27,2 eV = 4,35·10⁻¹⁸ J et hc = 1,98·10⁻²⁵ J·m :

$$\lambda_3 = \frac{72\,hc}{5E_0} = \frac{72 \times 1{,}98\cdot10^{-25}}{5 \times 4{,}35\cdot10^{-18}}$$

$$\lambda_4 = \frac{32\,hc}{3E_0} = \frac{32 \times 1{,}98\cdot10^{-25}}{3 \times 4{,}35\cdot10^{-18}}$$

$$\boxed{\lambda_3 \approx 6{,}6\cdot10^{-7}\ \text{m}}$$

$$\boxed{\lambda_4 \approx 4{,}9\cdot10^{-7}\ \text{m}}$$

λ3 est dans le rouge, λ4 dans le bleu-vert : la série de Balmer tombe dans le **domaine visible**.

> [!METHODE]
> Pour toute série de raies hydrogénoïdes : écrire hc/λ = En − En′ (toujours positive pour une émission), avec En = −E0/(2n²) ; la limite de série (n → ∞) donne la borne du domaine spectral.

### Q6
> [!INDICATION]
> Toutes les énergies En sont proportionnelles à la masse réduite m′e, donc λ ∝ 1/m′e. Exprimer λ′n/λn comme un rapport de masses réduites.

> [!INDICATION]
> Développer le résultat à l'ordre 1 en me/mp ≪ 1, en utilisant mn ≃ mp : faire apparaître −me/(κ mp) et identifier κ.

#### Solution
$$\frac{\lambda'_n}{\lambda_n} = \frac{m'_e(^{1}\mathrm H)}{m'_e(^{2}\mathrm H)}$$

$$\frac{\lambda'_n}{\lambda_n} = \frac{1 + \dfrac{m_e}{m_n + m_p}}{1 + \dfrac{m_e}{m_p}}$$

$$\delta = \frac{\lambda'_n - \lambda_n}{\lambda_n}$$

$$\delta \simeq \frac{m_e}{m_n + m_p} - \frac{m_e}{m_p}$$

$$\delta \simeq -\frac{m_e\, m_n}{m_p(m_n + m_p)}$$

Comme mn ≃ mp, l'entier κ vaut 2 :

$$\boxed{\delta \simeq -\frac{m_e}{\kappa\, m_p}}$$

$$\boxed{\delta \approx -2{,}7\cdot10^{-4}}$$

**Conséquence** : les raies du deutérium sont décalées vers les courtes longueurs d'onde d'environ 2,7·10⁻⁴ en relatif (≈ 0,18 nm à 656 nm). Un spectrographe de résolution meilleure que ~3·10⁻⁴ sépare les raies des deux isotopes : c'est l'identification spectroscopique du deutérium (Urey, 1931).

> [!PIEGE]
> Le signe de δ est négatif : λ′ < λ, les raies du deutérium sont décalées vers le **bleu**. Ne pas oublier que c'est un rapport de masses réduites (et non de masses de noyau seules) qui fixe λ.

**II.B — Rôle de la température de l'échantillon (Q7–Q15).** Cette sous-partie établit le lien entre agitation thermique et largeur des raies : loi de composition des vitesses (Q7–Q8), effet Doppler classique par invariance de la phase (Q9–Q10), distribution de Boltzmann de la composante Vx (Q11–Q13), largeur de la raie observée (Q14), puis critère de détection du deutérium (Q15). **Rappel de cours** : loi de composition des vitesses \vec{v}_{M/K} = \vec{v}_{M/K'} + \vec{v}_e + \vec{Ω} ∧ \vec{r′} ; onde plane dans le vide ω = ck ; distribution de Boltzmann dN ∝ exp(−Ec/kBT) dv ; une gaussienne exp(−αv²) a ses points d'inflexion en v = ±1/√(2α).

### Q7
> [!INDICATION]
> C'est la loi de composition des vitesses avec vitesse d'entraînement et terme de rotation.

#### Solution
$$\boxed{\vec{v}_{M/K} = \vec{v}_{M/K'} + \vec{v}_{O'/K} + \vec{\Omega}_{K'/K} \wedge \overrightarrow{O'M}}$$

### Q8
> [!INDICATION]
> Ici K′ est en translation rectiligne uniforme par rapport à K (axes parallèles, \vec{Ω} = 0, \vec{v}_{E/K} = \vec{V} constant) : écrire directement \overrightarrow{OM} = \overrightarrow{OE} + \overrightarrow{O'M}.

#### Solution
Avec \overrightarrow{OE} = \vec{V}t + \overrightarrow{OE_0} :

$$x = x' + V_x t + x_0$$

$$y = y' + V_y t + y_0$$

$$z = z' + V_z t + z_0$$

$$\boxed{x' = x - V_x t + x'_0}$$

$$\boxed{y' = y - V_y t + y'_0}$$

$$\boxed{z' = z - V_z t + z'_0}$$

### Q9
> [!INDICATION]
> Relation de dispersion d'une onde électromagnétique plane dans le vide.

#### Solution
$$\boxed{\omega = ck}$$

$$k = \frac{\omega}{c}$$

### Q10
> [!INDICATION]
> La phase kx′ − ωt est invariante : exprimer x′ en fonction de x et t (Q8), puis regrouper les termes en t dans l'exponentielle.

> [!INDICATION]
> Identifier la pulsation apparente : seule la composante de \vec{V} selon la direction de propagation intervient.

#### Solution
$$S(x,t) = S_0\, e^{i[k(x - V_x t) - \omega t]}$$

$$S(x,t) = S_0\, e^{i[kx - (\omega + kV_x)t]}$$

$$\boxed{\omega_{\text{app}} = \omega + kV_x}$$

$$\boxed{\omega_{\text{app}} = \omega\left(1 + \frac{V_x}{c}\right)}$$

> [!METHODE]
> Effet Doppler classique (non relativiste) : on lit la pulsation apparente sur la phase de l'onde écrite dans le référentiel du récepteur, la phase étant invariante. Seule la composante de la vitesse selon la direction de visée compte.

### Q11
> [!INDICATION]
> Distribution de Boltzmann : dN ∝ exp(−Ec(x)/kBT) dv avec l'énergie cinétique selon x, Ec(x) = ½ mp v². Identifier α.

#### Solution
$$\boxed{\alpha = \frac{m_p}{2k_B T}}$$

### Q12
> [!INDICATION]
> f(v) = K exp(−αv²) : reconnaître une gaussienne ; où est son maximum, quelle est sa symétrie, sa largeur caractéristique ?

#### Solution
f(v) = K exp(−αv²) est une **cloche gaussienne centrée en v = 0**, de maximum f(0) = K, symétrique, de largeur 1/√α.

```text
f(v)
 |
K|        ___
 |       /   \
 |      /     \
 |     /       \
 +---+-----+-----+----> v
    v-    0    v+
```

### Q13
> [!INDICATION]
> Les points d'inflexion d'une gaussienne s'obtiennent par f″(v) = 0. Calculer f″ et en déduire v+ et v−, puis ∆v = v+ − v−.

#### Solution
$$f''(v) = (4\alpha^2 v^2 - 2\alpha)\, f(v)$$

$$f''(v) = 0 \ \Rightarrow\ v_\pm = \pm\frac{1}{\sqrt{2\alpha}}$$

$$\Delta v = v_+ - v_- = 2\sqrt{\frac{k_B T}{m_p}}$$

$$\boxed{\Delta v = 2\sqrt{\frac{k_B T}{m_p}}}$$

**Commentaire** : ∆v est de l'ordre de la vitesse thermique √(kBT/mp) ; elle croît comme √T et reste ≪ c (non relativiste).

> [!PIEGE]
> Ne pas confondre largeur définie par les points d'inflexion (∆v = 2/√(2α)) et écart-type (1/√(2α)) : l'énoncé définit ∆v via les points d'inflexion, d'où le facteur 2.

### Q14
> [!INDICATION]
> ωapp = ω(1 + Vx/c) est une fonction affine de Vx : la distribution de ωapp est la même gaussienne translatée, et sa largeur se lit sur le coefficient directeur ω/c.

#### Solution
La courbe est une gaussienne centrée sur ω, et :

$$\Delta\omega_{\text{app}} = \frac{\omega}{c}\,\Delta v$$

$$\boxed{\Delta\omega_{\text{app}} = \frac{2\omega}{c}\sqrt{\frac{k_B T}{m_p}}}$$

### Q15
> [!INDICATION]
> Appliquer le critère ∆ωapp/ω ≤ 5·10⁻⁶ avec le résultat de Q14 pour obtenir une température maximale. Comparer aux températures d'ébullition de N2 (77,4 K) et H2 (20,3 K) données dans le tableau.

#### Solution
$$\frac{2}{c}\sqrt{\frac{k_B T}{m_p}} \le 5\cdot10^{-6}$$

$$T \le \frac{m_p c^2}{4k_B}\,(5\cdot10^{-6})^2$$

$$T \le \frac{1{,}673\cdot10^{-27} \times (3{,}0\cdot10^{8})^2}{4 \times 1{,}4\cdot10^{-23}} \times 25\cdot10^{-12} \approx 67\ \text{K}$$

$$\boxed{T_{\text{car}} \approx 67\ \text{K}}$$

Soit environ 70 K. À 77,4 K (azote liquide) : ∆ωapp/ω ≈ 5,4·10⁻⁶, critère non satisfait ; à 20,3 K (hydrogène liquide) : ≈ 2,7·10⁻⁶, critère satisfait. **Conclusion** : il faut refroidir l'échantillon à T ≲ 70 K, pratiquement à 20 K (hydrogène liquide) — c'est ainsi qu'Urey a pu séparer les raies du deutérium de celles de l'hydrogène en 1931.

> [!METHODE]
> Pour qu'une raie « minoritaire » (deutérium) soit résoluble de la raie majoritaire (hydrogène), il faut que l'élargissement Doppler thermique de la raie majoritaire soit inférieur à leur déplacement isotopique : ∆ω/ω ≪ |δ|, ici chiffré par le critère 5·10⁻⁶ ≪ 2,7·10⁻⁴.

## Partie III — Le deuton

**III.A — Potentiels radiaux en physique quantique (Q16–Q22).** Cette sous-partie sépare l'équation de Schrödinger pour un potentiel central : ansatz Ψ = (R(r)/r) Y(θ,ϕ) e^{−iωt}, équation radiale avec terme centrifuge, puis séparation angulaire et quantification du moment cinétique. **Rappel de cours** : équation de Schrödinger −(ħ²/2µ)∆Ψ + Ep Ψ = iħ ∂Ψ/∂t ; laplacien sphérique ∆f = (1/r²)∂r(r² ∂r f) + (1/r²)∆ang f ; un état ∝ e^{−iωt} est stationnaire d'énergie E = ħω ; la fonction d'onde doit être univoque.

### Q16
> [!INDICATION]
> Un état de dépendance temporelle e^{−iωt} est stationnaire : appliquer iħ ∂/∂t à Ψ.

#### Solution
iħ ∂Ψ/∂t = ħω Ψ = ĤΨ = EΨ :

$$\boxed{E = \hbar\omega}$$

### Q17
> [!INDICATION]
> Injecter l'ansatz dans l'équation de Schrödinger ; utiliser le laplacien sphérique avec f = R/r, qui donne ∆(fY) = Y R″/r + (R/r³) ∆ang Y. Multiplier par r/Y pour séparer.

> [!INDICATION]
> Le rapport ∆ang Y/Y ne dépend que des angles et R″/R que de r : chacun doit être constant. Poser ∆ang Y = −C Y.

#### Solution
Après injection et multiplication par r/(Y e^{−iωt}) :

$$-\frac{\hbar^2}{2\mu}\left[R'' + \frac{R}{r^2}\frac{\Delta_{ang}Y}{Y}\right] + E_p R = ER$$

La séparation impose ∆ang Y/Y = −C :

$$\boxed{-\frac{\hbar^2}{2\mu}R'' + \left(E_p(r) + \frac{\hbar^2 C}{2\mu r^2}\right)R = ER}$$

$$\boxed{\Delta_{ang}Y = -C\,Y}$$

### Q18
> [!INDICATION]
> Relire l'équation radiale comme un bilan d'énergie classique E = ½µṙ² + Ueff(r) : identifier terme cinétique, potentiel effectif, et en déduire σ.

#### Solution
- énergie cinétique radiale ½µṙ² ↔ opérateur −(ħ²/2µ) d²/dr² ;
- potentiel effectif Ueff(r) = Ep(r) + ħ²C/(2µr²) ↔ Ep(r) + σ²/(2µr²) ;

$$\boxed{\sigma^2 = \hbar^2 C}$$

$$\boxed{\sigma = \hbar\sqrt{C}}$$

### Q19
> [!INDICATION]
> Y constante : que vaut ∆ang Y ?

#### Solution
$$\boxed{C = 0}$$

### Q20
> [!INDICATION]
> Poser Y = Θ(θ)Φ(ϕ) dans ∆ang Y = −CY, diviser par ΘΦ, multiplier par sin²θ : un membre ne dépend que de ϕ, l'autre que de θ, chacun est donc constant (noté m²).

#### Solution
$$\frac{\sin\theta}{\Theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + C\sin^2\theta = -\frac{\Phi''}{\Phi} = m^2$$

Les deux équations différentielles sont :

$$\boxed{\Phi'' + m^2\Phi = 0}$$

$$\boxed{\frac{1}{\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) + \left(C - \frac{m^2}{\sin^2\theta}\right)\Theta = 0}$$

### Q21
> [!INDICATION]
> ϕ et ϕ + 2π désignent le même point de l'espace : quelle condition d'univocité sur Φ ? Quelles valeurs de m en résultent pour Φ ∝ e^{±imϕ} ?

#### Solution
Φ(ϕ + 2π) = Φ(ϕ) impose e^{±i2πm} = 1, donc m entier :

$$\boxed{\Phi(\phi) = e^{im\phi}}$$

### Q22
> [!INDICATION]
> Passer en x = cosθ : l'équation de Θ devient (1−x²)Θ″ − 2xΘ′ + [C − m²/(1−x²)]Θ = 0. Multiplier par (1−x²) et égaler à zéro le coefficient du terme de plus haut degré x^{ℓ+2} pour Θ = aℓ xℓ + …

> [!INDICATION]
> Le moment cinétique se déduit de C par la relation de la Q18.

#### Solution
Le coefficient de x^{ℓ+2} vaut aℓ[ℓ(ℓ−1) + 2ℓ − C] = 0 :

$$C = \ell(\ell-1) + 2\ell$$

$$\boxed{C = \ell(\ell+1)}$$

$$\boxed{\sigma = \hbar\sqrt{\ell(\ell+1)}}$$

> [!METHODE]
> En mécanique quantique à potentiel central, le « nombre quantique » C de la séparation angulaire s'identifie à ℓ(ℓ+1) et le moment cinétique à ħ√(ℓ(ℓ+1)) — l'analogue quantique du moment cinétique classique σ, avec le terme centrifuge ħ²ℓ(ℓ+1)/(2µr²) dans l'équation radiale.

**III.B — Énergie de liaison du deuton (Q23–Q33).** Le deuton (proton + neutron, µ masse réduite, rayon a = 2,0 fm) est modélisé par un puits carré de profondeur V0. On cherche les états liés (−V0 < E < 0), on raccorde en r = a, on discute graphiquement le nombre d'états liés, puis on relie V0 à l'énergie de liaison mesurée Ed = −2,23 MeV. **Rappel de cours** : équation radiale −(ħ²/2µ)R″ + Ep R = ER ; puits fini : solutions oscillantes dedans, exponentielles décroissantes dehors ; continuité de ψ = R/r et de sa dérivée en r = a ; graphe d'existence des états liés en posant X = ka, Y = Ka.

### Q23
> [!INDICATION]
> Dans chaque région, l'équation radiale devient R″ ± (constante) R = 0. Dedans (E + V0 > 0) : solution oscillante, et R(0) = 0 pour que ψ = R/r soit bornée. Dehors (E < 0) : garder la solution qui tend vers 0 à l'infini.

#### Solution
$$\boxed{R(r) = A\sin(kr) \quad (r \le a)}$$

$$\boxed{R(r) = B e^{-Kr} \quad (r > a)}$$

$$\boxed{k = \frac{\sqrt{2\mu(E+V_0)}}{\hbar}}$$

$$\boxed{K = \frac{\sqrt{-2\mu E}}{\hbar}}$$

### Q24
> [!INDICATION]
> En r = a, ψ = R/r et ∂ψ/∂r sont continues (a ≠ 0, donc R et R′ continues). Écrire les deux égalités.

#### Solution
$$\boxed{A\sin(ka) = B\,e^{-Ka}}$$

$$\boxed{Ak\cos(ka) = -BK\,e^{-Ka}}$$

### Q25
> [!INDICATION]
> Diviser membre à membre pour éliminer A et B ; utiliser aussi k² + K² = 2µV0/ħ² (définitions de k et K). Poser X = ka, Y = Ka, ρ² = 2µV0a²/ħ².

#### Solution
$$\boxed{X\cot X = -Y}$$

$$\boxed{X^2 + Y^2 = \rho^2}$$

$$\rho^2 = \frac{2\mu V_0 a^2}{\hbar^2}$$

### Q26
> [!INDICATION]
> Tracer dans le premier quadrant : le quart de cercle X² + Y² = ρ², et la courbe Y = −X cot X (zeros en π/2, 3π/2, … ; asymptotes verticales en π, 2π, … ; positive seulement sur (π/2, π), (3π/2, 2π), …). Chaque intersection = un état lié.

#### Solution
Dans le quadrant X > 0, Y > 0, les deux relations se représentent par le quart de cercle centré en O de rayon ρ et par les branches positives montantes de Y = −X cot X sur (π/2, π), (3π/2, 2π), … ; chaque intersection dans le premier quadrant est un état lié.

```text
 Y
 ^        |      /
 |        |     /   branche 2
 |   ____/|   /    quart de cercle
 |  /     |  /
 | /      | /     branche 1 : Y = -X cot X
 |/       |/
 +--------+--------+--------+--> X
 0       pi/2      pi      3pi/2  2pi
```

### Q27
> [!INDICATION]
> Un état lié existe dès que le quart de cercle coupe la première branche positive de la courbe. À la limite de l'existence, où est l'intersection ? En déduire la condition sur ρ, puis sur V0.

#### Solution
À la limite, l'intersection est en (π/2, 0) ; il faut donc ρ > π/2 :

$$\frac{2\mu V_0 a^2}{\hbar^2} > \frac{\pi^2}{4}$$

$$\boxed{V_{min} = \frac{\pi^2\hbar^2}{8\mu a^2}}$$

### Q28
> [!INDICATION]
> Un seul état lié ssi le quart de cercle n'atteint pas la deuxième branche (qui commence en X = 3π/2) : ρ < 3π/2. En déduire Vmax.

#### Solution
$$\boxed{V_{max} = \frac{9\pi^2\hbar^2}{8\mu a^2}}$$

$$\boxed{V_{max} = 9\,V_{min}}$$

### Q29
> [!INDICATION]
> Calculer µ = mn mp/(mn + mp) ≈ mp/2, puis Vmin = π²ħ²/(8µa²) en joules, à convertir en MeV (1 MeV = 1,6·10⁻¹³ J). Vmax = 9 Vmin.

> [!INDICATION]
> Le deuton n'ayant qu'un seul état lié, V0 est encadré par Vmin et Vmax.

#### Solution
µ = (1,675 × 1,673)/(1,675 + 1,673) ·10⁻²⁷ kg = 8,37·10⁻²⁸ kg.

$$V_{min} = \frac{9{,}87 \times (1{,}0\cdot10^{-34})^2}{8 \times 8{,}37\cdot10^{-28} \times (2{,}0\cdot10^{-15})^2} \approx 3{,}7\cdot10^{-12}\ \text{J}$$

$$\boxed{V_{min} \approx 23\ \text{MeV}}$$

$$\boxed{V_{max} \approx 2{,}1\cdot10^{2}\ \text{MeV}}$$

$$\boxed{23\ \text{MeV} < V_0 < 2{,}1\cdot10^{2}\ \text{MeV}}$$

### Q30
> [!INDICATION]
> Si V0 = Vmin, l'état lié est au seuil : que valent Y = Ka, K, puis E ?

#### Solution
Y → 0 donc K → 0 et E → 0⁻ :

$$\boxed{\text{énergie de liaison } -E \to 0}$$

### Q31
> [!INDICATION]
> Comparer |Ed| = 2,23 MeV à Vmin ≈ 23 MeV, et interpréter via Y = Ka = a√(2µ|Ed|)/ħ : un Y petit signifie un état proche du seuil, donc un puits peu profond (V0 proche de Vmin).

#### Solution
K = √(2µ|Ed|)/ħ ≈ 2,4·10¹⁴ m⁻¹ :

$$Y = Ka \approx 0{,}49$$

|Ed| ≪ Vmin et Y < 1 : l'état est proche du seuil E = 0, donc **V0 est proche de Vmin** (par valeurs supérieures).

$$\boxed{|E_d| \ll V_{min} \ \Rightarrow\ V_0 \text{ proche de } V_{min}}$$

### Q32
> [!INDICATION]
> Pour V0 proche de Vmin, Y est petit et X proche de π/2. Poser X = π/2 + ε, développer Y = −X cot X = X tan ε à l'ordre 1 en ε, en déduire X² ≈ π²/4 + 2Y.

> [!INDICATION]
> Reporter dans X² + Y² = ρ², puis exprimer V0 = ħ²ρ²/(2µa²) en fonction de Y, et enfin de Ed via Y = a√(−2µEd)/ħ.

#### Solution
Y ≈ (π/2)ε donc ε ≈ 2Y/π et X² ≈ π²/4 + 2Y. Alors :

$$\rho^2 \simeq \frac{\pi^2}{4} + 2Y + Y^2$$

$$V_0 \simeq \frac{\hbar^2}{2\mu a^2}\left(\frac{\pi^2}{4} + 2Y + Y^2\right)$$

$$V_0 \simeq \frac{\pi^2\hbar^2}{8\mu a^2} + \frac{\hbar^2 Y}{\mu a^2} + \frac{\hbar^2 Y^2}{2\mu a^2}$$

Avec ħ²Y/(µa²) = ħ√(−2µEd)/(µa) et ħ²Y²/(2µa²) = ħ²K²/(2µ) = −Ed :

$$\boxed{V_0 \simeq \frac{\pi^2\hbar^2}{8\mu a^2} + \frac{\hbar\sqrt{-2\mu E_d}}{\mu a} - E_d}$$

(La formule imprimée dans l'énoncé étant partiellement illisible dans l'extraction texte, cette forme développée — déduite des relations de la Q25 — est la relation établie ; voir la revue.)

> [!PIEGE]
> Le développement au seuil ne garde que les premiers ordres en Y = Ka : ne pas oublier le terme en Y², qui redonne −Ed = ħ²K²/(2µ).

### Q33
> [!INDICATION]
> Application numérique de la formule de Q32 : Vmin ≈ 23 MeV, calculer √(−2µEd), le terme ħ√(−2µEd)/(µa) en MeV, et −Ed. Comparer V0 à |Ed|.

#### Solution
$$\sqrt{-2\mu E_d} \approx 2{,}4\cdot10^{-20}\ \text{kg·m·s}^{-1}$$

$$\frac{\hbar\sqrt{-2\mu E_d}}{\mu a} \approx 1{,}5\cdot10^{-12}\ \text{J} \approx 9{,}1\ \text{MeV}$$

$$\boxed{V_0 \approx 23 + 9{,}1 + 2{,}2 \approx 34\ \text{MeV}}$$

(La résolution exacte des relations de Q25 donne V0 ≈ 33,5 MeV, cohérent.) **Comparaison** : V0 ≈ 34 MeV ≫ |Ed| = 2,23 MeV : puits profond devant l'énergie de liaison, le deuton est un état **peu lié** (1/K ≈ 4 fm > a).

## Bilan

**Méthodes à retenir**

- **Masse réduite et déplacement isotopique** : λ ∝ 1/m′e, d'où δ ≈ −me/(2mp) par DL à l'ordre 1 (Q6) ; un déplacement relatif de 2,7·10⁻⁴ est mesurable spectroscopiquement.
- **Doppler classique** : la phase de l'onde est invariante, ωapp = ω(1 + Vx/c) (Q10) ; avec Boltzmann 1D (α = mp/2kBT), la raie s'élargit en une gaussienne de largeur ∆ωapp/ω = (2/c)√(kBT/mp) (Q13–Q14) ; critère de résolution T ≲ 67 K (Q15).
- **Séparation de Schrödinger en sphériques** : ansatz (R/r) Y e^{−iωt}, E = ħω, ∆ang Y = −CY, C = ℓ(ℓ+1), σ = ħ√(ℓ(ℓ+1)), Φ = e^{imϕ} avec m ∈ Z (univocité) (Q16–Q22).
- **Puits carré fini** : R = A sin(kr) / B e^{−Kr}, raccordement en r = a → X cot X = −Y et X² + Y² = ρ² (Q23–Q25) ; graphe : un état lié ssi ρ > π/2, un seul ssi ρ < 3π/2 → Vmin = π²ħ²/(8µa²) ≈ 23 MeV, Vmax = 9Vmin ≈ 210 MeV (Q26–Q29) ; pour Ed = −2,23 MeV, V0 ≈ 34 MeV (Q32–Q33).

**Pré-requis à revoir** : niveaux de l'atome hydrogénoïde et masse réduite ; loi de composition des vitesses ; distribution de Boltzmann et propriétés de la gaussienne ; équation de Schrödinger, laplacien sphérique, séparation des variables ; conditions aux limites d'un puits fini et discussion graphique.

**Questions classiques transposables à d'autres sujets** : Q3 (statistique des isotopologues), Q6 (déplacement isotopique par masse réduite), Q10 (Doppler par invariance de la phase), Q13 (largeur d'une gaussienne par les points d'inflexion), Q15 (critère de résolution spectrale), Q17/Q20 (séparation radiale/angular), Q22 (quantification de ℓ), Q26–Q28 (comptage graphique des états liés d'un puits), Q32 (développement au seuil).

**Limites de la source** : figures de Q12 et Q26 décrites en texte (non textuelles dans l'extraction) ; formule imprimée en Q32 partiellement illisible, relation réétablie à partir de Q25 et vérifiée numériquement en Q33 (voir la revue).

## Compléments de cours

**Partie I — Abondances isotopiques.** L'abondance « 1 atome de D pour 6420 atomes de H » est un rapport de **nombres** ; la proportion en **masse** s'obtient en multipliant chaque abondance par la masse de l'isotope (Q1). Pour une molécule d'eau à deux sites équivalents, sous hypothèse de répartition statistique de probabilité p par site, les probabilités des isotopologues sont p² (D2O), 2p(1−p) (HDO), (1−p)² (H2O) (Q3) : le rapport D2O/HDO vaut p/(2(1−p)) ≈ p/2. C'est la constante statistique de l'équilibre d'échange H2O + D2O ⇌ 2 HDO.

**Partie II.A — Atome hydrogénoïde et masse réduite.** Pour un électron autour d'un noyau de masse M supposé fixe, les niveaux sont En = −E0/(2n²) avec E0 = me e⁴/(4πε0 ħ)² = 27,2 eV, donc E1 = −13,6 eV. Si le noyau bouge, le mouvement relatif se décrit avec la masse réduite m′e = me M/(me + M) = me/(1 + me/M) : toutes les énergies, donc les 1/λ, sont proportionnelles à m′e (Q6). La transition n → n′ émet un photon hc/λ = En − En′ > 0 (Q5) ; la série de Balmer (n′ = 2) est dans le visible, la limite de série (n → ∞) étant à λ = 4hc/E0 ≈ 365 nm (UV proche).

**Partie II.B — Effet Doppler thermique et distribution de Boltzmann.** Pour deux référentiels en translation, la loi de composition des vitesses et l'invariance de la phase de l'onde donnent ωapp = ω + kVx = ω(1 + Vx/c) (Q7–Q10) : seule la composante de la vitesse selon la direction de visée décale la raie. Dans un gaz à la température T, la composante Vx suit la loi de Boltzmann dN = K exp(−mp v²/2kBT) dv (Q11) : c'est une gaussienne d'écart-type √(kBT/mp), dont la largeur définie par les points d'inflexion vaut ∆v = 2√(kBT/mp) (Q13). La raie observée est donc une gaussienne centrée sur ω, de largeur relative ∆ωapp/ω = (2/c)√(kBT/mp) (Q14). Pour séparer deux raies distantes de δ en relatif, il faut ∆ωapp/ω ≪ δ : avec δ ≈ 2,7·10⁻⁴ et le critère 5·10⁻⁶, T ≲ 67 K (Q15) — d'où l'emploi d'hydrogène liquide (20,3 K) plutôt que d'azote liquide (77,4 K).

**Partie III.A — Séparation de l'équation de Schrödinger en coordonnées sphériques.** Pour un potentiel central, l'ansatz Ψ = (R(r)/r) Y(θ,ϕ) e^{−iωt} sépare l'équation de Schrödinger (Q16–Q17) : l'état est stationnaire d'énergie E = ħω ; la partie radiale fait apparaître le terme centrifuge ħ²C/(2µr²), analogue classique de σ²/(2µr²) avec σ² = ħ²C (Q18) ; la partie angulaire donne ∆ang Y = −CY. Avec Y = Θ(θ)Φ(ϕ) (Q20), l'univocité de la fonction d'onde impose Φ(ϕ + 2π) = Φ(ϕ), d'où Φ = e^{imϕ} avec m ∈ Z (Q21), puis C = ℓ(ℓ+1) avec ℓ ≥ |m| (Q22, obtenu en écrivant l'équation de Θ en x = cosθ et en annulant le terme de plus haut degré), et σ = ħ√(ℓ(ℓ+1)). Pour une onde purement radiale (ℓ = 0), C = 0 (Q19).

**Partie III.B — Puits de potentiel fini et états liés.** Pour Ep = −V0 sur [0, a] et 0 au-delà, les états liés (−V0 < E < 0) ont R = A sin(kr) dedans (régularité en 0) et R = B e^{−Kr} dehors (normalisabilité), avec k² = 2µ(E+V0)/ħ², K² = −2µE/ħ² (Q23). La continuité de R et R′ en r = a (Q24) donne, avec X = ka, Y = Ka, ρ² = 2µV0a²/ħ² : X cot X = −Y et X² + Y² = ρ² (Q25). Graphiquement (Q26), le nombre d'états liés est le nombre d'intersections dans le premier quadrant : un état existe ssi ρ > π/2, un seul ssi ρ < 3π/2, d'où Vmin = π²ħ²/(8µa²) et Vmax = 9Vmin (Q27–Q28). Pour le deuton (a = 2,0 fm, µ ≈ 8,37·10⁻²⁸ kg) : Vmin ≈ 23 MeV, Vmax ≈ 210 MeV (Q29) ; avec Ed = −2,23 MeV, Y = Ka ≈ 0,49, état proche du seuil donc V0 proche de Vmin (Q31), et le développement au seuil donne V0 ≈ π²ħ²/(8µa²) + ħ√(−2µEd)/(µa) − Ed ≈ 34 MeV (Q32–Q33). L'état est peu lié : sa fonction d'onde déborde largement du puits (1/K ≈ 4 fm > a).
