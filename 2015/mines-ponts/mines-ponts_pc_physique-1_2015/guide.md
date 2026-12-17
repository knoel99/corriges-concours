# Mines-Ponts PC — Physique 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I de la filière PC du concours Mines-Ponts, session 2015 (durée 3 h, calculatrice autorisée, 3 chiffres significatifs demandés). Le sujet « Aspects de la propulsion spatiale » comporte **30 questions** en quatre parties largement indépendantes :

- **Partie I — Généralités (Q1–Q11)** : dynamique de la fusée (poussée, équation du mouvement, impulsion spécifique, formule de Tsiolkovski, intérêt des étages, masses de carburant) puis bilan énergétique et rendement propulsif. Notions mobilisées : principe fondamental de la dynamique pour un système ouvert, intégration d'une équation différentielle à variables séparées, logarithme.
- **Partie II — Limites de la propulsion chimique (Q12–Q14)** : premier principe en régime permanent appliqué à une tranche de fluide, enthalpie massique, gaz parfait, détente adiabatique dans une tuyère. Notions : bilan de système ouvert, $c_p = \gamma R/((\gamma-1)M)$.
- **Partie III — Moteur plasma micro-ondes (Q15–Q27)** : modèle du plasma froid non collisionnel (équation du mouvement de l'électron, conductivité complexe, conservation de la charge, équations de Maxwell, pulsation plasma, résonance cyclotron) puis poussée du moteur ionique (loi de Child-Langmuir admise, application numérique). Notions : notation complexe, dérivée particulaire, résonance, théorème de l'énergie cinétique.
- **Partie IV — Maintien en orbite basse (Q28–Q30)** : énergie mécanique d'un satellite en orbite circulaire, effet paradoxal du frottement, bilan de puissance et comparaison poussée/traînée. Notions : gravitation, mouvement circulaire uniforme, période de Kepler.

**Difficulté et gestion du temps** : 3 h pour 30 questions, soit environ 6 minutes par question — avancer sans s'arrêter. Les questions de calcul direct rapportent vite : Q3–Q4, Q6, Q8, Q11, Q14, Q18–Q19, Q21–Q23, Q26, Q29–Q30. Les questions un peu plus longues (Q2, Q10, Q12, Q17, Q25) demandent surtout de poser calmement le bilan. **Questions abordables à ne pas manquer** : Q3, Q4, Q6, Q8, Q11, Q13–Q14, Q18, Q22–Q24, Q26, Q28, Q30.

**Limite de la source** : extraction texte sans OCR ; les figures 1 (fusée) et 2 (schéma du moteur ionique) sont des schémas de principe illisibles. Aucune question ne dépend de leur lecture : la méthode et les réponses sont déductibles du texte seul.

## Partie I — Généralités

Cette partie enchaîne la dynamique du système ouvert {fusée + gaz éjecté} (Q1–Q6) et deux applications (étages, carburant, Q7–Q8), puis le bilan énergétique du jet (Q9–Q11). **Rappel de cours** : pour un système ouvert, on applique le PFD à l'ensemble {système + matière qui en sort pendant $dt$} ; la poussée vaut $F = D_m u$ ; l'impulsion spécifique $I_s = u/g$ s'exprime en secondes.

### Q1
> [!INDICATION]
> Repérer les trois quantités de mouvement demandées : fusée à $t$, fusée à $t+dt$, gaz éjecté pendant $dt$. Attention au signe de $dm$ ($dm<0$) et à la vitesse du gaz dans le référentiel terrestre (composition des vitesses).

> [!INDICATION]
> Le gaz éjecté pendant $dt$ a pour masse $-dm$ et pour vitesse $v - u$ selon $\vec{u}_z$ dans le référentiel terrestre.

#### Solution
À l'instant $t$ : $\vec{p_f}(t) = m\,v\,\vec{u}_z$.

À l'instant $t+dt$, masse $m+dm$ ($dm<0$), vitesse $v+dv$ :

$$\vec{p_f}(t+dt) = (m+dm)(v+dv)\,\vec{u}_z$$

Gaz éjecté pendant $dt$ : masse $-dm>0$, vitesse $v-u$ dans le référentiel terrestre (éjection à $-u\,\vec{u}_z$ par rapport à la fusée) :

$$\vec{p_g}(t+dt) = -dm\,(v-u)\,\vec{u}_z$$

### Q2
> [!INDICATION]
> Appliquer le PFD à l'ensemble {fusée + gaz} entre $t$ et $t+dt$ ; la seule résultante extérieure est le poids. Utiliser la définition de la dérivée donnée dans l'énoncé.

> [!INDICATION]
> Dans le développement du numérateur, le terme $dm\,dv$ est du second ordre ; il reste $m\,dv + u\,dm$. concluez avec $D_m = -dm/dt$.

#### Solution
$$\frac{d}{dt}\left(\vec{p_f}+\vec{p_g}\right) = -mg\,\vec{u}_z$$

$$\frac{(m+dm)(v+dv) - dm\,(v-u) - mv}{dt}\,\vec{u}_z = -mg\,\vec{u}_z$$

Le numérateur se développe en $m\,dv + u\,dm$ :

$$m\frac{dv}{dt} + u\frac{dm}{dt} = -mg$$

Comme $D_m = -dm/dt$ :

$$\boxed{m\frac{dv}{dt} = D_m\,u - mg}$$

> [!METHODE]
> Système ouvert = système fermé fictif : à $t+dt$, le système est {fusée de masse $m+dm$} + {gaz de masse $-dm$}. C'est la seule façon correcte d'écrire le PFD ici.

### Q3
> [!INDICATION]
> Identifier dans $D_m u - mg$ le terme de poussée et le poids ; la condition de décollage s'écrit à $t=0$.

#### Solution
$$\boxed{F = D_m\,u}$$

Décollage si $D_m\,u > m_0\,g$ à $t=0$.

### Q4
> [!INDICATION]
> Traduire la définition : pendant $I_s$, la masse $m$ est consommée ($m = D_m I_s$) et la poussée $D_m u$ égale le poids $mg$.

#### Solution
$$D_m\,u = m g = D_m\,I_s\,g$$

$$\boxed{I_s = \frac{u}{g}}$$

(Un ergol de grande $I_s$ est « économe » : $I_s$ s'exprime en secondes.)

### Q5
> [!INDICATION]
> Réécrire l'équation (1) avec $D_m = -dm/dt$, séparer les variables $v$ et $m$, intégrer entre $t=0$ et $t$.

#### Solution
$$m\frac{dv}{dt} = -u\frac{dm}{dt} - mg$$

$$dv = -u\,\frac{dm}{m} - g\,dt$$

Intégration ($v=0$, $m=m_0$ à $t=0$) :

$$\boxed{v(t) = u\ln\frac{m_0}{m(t)} - gt}$$

> [!PIEGE]
> Ne pas oublier le terme $-gt$ : il n'est négligeable que hors du champ de pesanteur.

### Q6
> [!INDICATION]
> Reprendre Q5 avec $g=0$ et les conditions initiales de la mission interplanétaire ($m_i$, $v_i$ ; finales $m_f$, $v_f$).

#### Solution
$$\boxed{\Delta V = v_f - v_i = u\ln\frac{m_i}{m_f}}$$

(relation de Tsiolkovski).

### Q7
> [!INDICATION]
> Appliquer Tsiolkovski séparément à chaque étage : première poussée de 134 t à 34 t, seconde de 24 t à 4 t (la structure du premier étage, 10 t, est larguée). Comparer avec le mono-étage de 134 t à 14 t. $u = 4{,}00$ km/s.

#### Solution
$$\Delta V_1 = 4{,}00\ln\frac{134}{34} = 5{,}49\ \text{km}\cdot\text{s}^{-1}$$

$$\Delta V_2 = 4{,}00\ln\frac{24}{4} = 7{,}17\ \text{km}\cdot\text{s}^{-1}$$

$$\Delta V_{\text{2 étages}} = 12{,}7\ \text{km}\cdot\text{s}^{-1}$$

Mono-étage (14 t de structure + 120 t d'ergols) :

$$\Delta V_{\text{1 étage}} = 4{,}00\ln\frac{134}{14} = 9{,}04\ \text{km}\cdot\text{s}^{-1}$$

**Conclusion** : l'étagement fournit environ 40 % de ∆V en plus (12,7 contre 9,04 km/s) — il évite d'accélérer la structure vide des étages inférieurs.

### Q8
> [!INDICATION]
> Inverser Tsiolkovski : $m_0 = m_u e^{\Delta V/u}$, puis $m_c = m_0 - m_u$. Deux applications numériques avec $\Delta V = 5{,}00$ km/s.

#### Solution
$$m_c = m_u\left(e^{\Delta V/u}-1\right)$$

Chimique ($u = 4{,}00$ km/s) : $m_{c1} = 500\,(e^{1{,}25}-1) = 1{,}25\times10^{3}$ kg.

Ionique ($u = 20{,}0$ km/s) :

$$m_{c2} = 500\,(e^{0{,}25}-1) = 142\ \text{kg}$$

**Facteur ≈ 8,8 d'économie de carburant** avec le moteur ionique.

### Q9
> [!INDICATION]
> Dans le référentiel galiléen, la vitesse du gaz éjecté pendant $dt$ est $v-u$ : écrire son énergie cinétique $\frac12 dm (v-u)^2$, puis diviser par $dt$ pour la puissance du jet. La puissance reçue par le vaisseau est $F\,v$.

#### Solution
$$dE_c = \frac{1}{2}dm\,(v-u)^2$$

$$\boxed{P_{\text{jet}} = \frac{1}{2}D_m\,(v-u)^2}$$

$$\boxed{P_{\text{vaisseau}} = F\,v = D_m\,u\,v}$$

### Q10
> [!INDICATION]
> La puissance totale dépensée est la somme des deux puissances de Q9 (conversion parfaite). Développer $(v-u)^2 + 2uv$ et reconnaître $u^2+v^2$. Poser $x = v/u$.

#### Solution
$$P_{\text{tot}} = \frac{1}{2}D_m(v-u)^2 + D_m u v = \frac{1}{2}D_m(u^2+v^2)$$

$$\eta = \frac{P_{\text{vaisseau}}}{P_{\text{tot}}} = \frac{2uv}{u^2+v^2}$$

Avec $x = v/u$ :

$$\boxed{\eta(x) = \frac{2x}{1+x^2}}$$

### Q11
> [!INDICATION]
> Étudier la fonction $\eta(x)$ (dérivée, signe) pour le maximum ; chercher les zéros. Pour le « sans calcul », remarquer que $P_{\text{jet}} = \frac12 D_m(v-u)^2$ s'annule ssi $v=u$, et utiliser $2uv \le u^2+v^2$.

#### Solution
$$\eta'(x) = \frac{2(1-x^2)}{(1+x^2)^2}$$

Maximum pour $x=1$ ($v=u$) : $\eta_{\max} = 1$. Nul pour $x=0$ ($v=0$) et à la limite $x\to\infty$.

Sans calcul : à $v=0$ toute la puissance part dans le jet ; si $v=u$ le jet repart à vitesse nulle dans le référentiel terrestre et toute l'énergie sert au vaisseau ; l'inégalité AM-GM $2uv \le u^2+v^2$ (égalité ssi $u=v$) borne $\eta$ par 1.

> [!METHODE]
> Le rendement propulsif vaut 1 quand le gaz est « déposé au repos » dans le référentiel d'étude ($v=u$) : c'est le cas idéal, jamais atteint en pratique au décollage ($v=0$).

#### Compléments de cours — Partie I (dynamique de la fusée, rendement propulsif)

**Système ouvert et poussée.** Pour une fusée de débit $D_m$ éjectant les gaz à la vitesse relative $-u\,\vec{u}_z$, le PFD sur {fusée + gaz émis pendant $dt$} donne $m\,dv/dt = D_m u - mg$ en présence de la pesanteur. La poussée $F = D_m u$ s'identifie au terme de réaction. Sans pesanteur, l'intégration donne la **formule de Tsiolkovski** $\Delta V = u\ln(m_i/m_f)$, qui montre que le ∆V croît comme le logarithme du rapport des masses — d'où l'intérêt des étages (larguer la structure vide) et des grandes vitesses d'éjection.

**Impulsion spécifique.** $I_s = u/g$ (en secondes) : c'est le temps pendant lequel 1 kg d'ergol peut « porter son propre poids » à la surface de la Terre. Moteurs chimiques usuels : $I_s \approx 300$–$450$ s ; moteurs ioniques : plusieurs milliers de secondes.

**Rendement propulsif.** Avec $x = v/u$, $\eta(x) = 2x/(1+x^2)$ : nul à l'arrêt, croissant jusqu'à 1 pour $v=u$, puis décroissant (à grande vitesse, le jet emporte presque toute l'énergie cinétique, $\frac12 D_m(v-u)^2$ devenant grand devant $D_m u v$).

## Partie II — Limites de la propulsion chimique

Cette partie applique le premier principe à une tranche de fluide en régime permanent (Q12) pour obtenir la vitesse maximale d'éjection d'une tuyère (Q13), appliquée au couple H₂/O₂ (Q14). **Rappel de cours** : en régime permanent, le premier principe pour un système ouvert s'écrit, par unité de masse, $w' + q = \Delta(h + e_c + e_p)$ avec $h = e + p/\rho$ ; pour un gaz parfait, $h = c_p T$ et $c_p = \frac{\gamma R}{(\gamma-1)M}$.

### Q12
> [!INDICATION]
> Premier principe sur la tranche entre $t$ et $t+dt$ : $\Delta E = W + Q$. En régime permanent, séparer le travail des forces de pression ($p_1S_1v_1dt - p_2S_2v_2dt$) du travail $W'$. L'énergie de la tranche ne varie que par les « bouchons » $S_1S_1'$ et $S_2S_2'$, de masse $D_m\,dt$.

> [!INDICATION]
> Faire apparaître $\Delta(e + p/\rho) = \Delta h$ : c'est l'enthalpie massique qui apparaît naturellement en régime permanent.

#### Solution
$$\Delta E = W + Q = W' + W_{\text{pression}} + Q$$

En régime permanent :

$$\Delta E = D_m\,dt\,\Delta(e + e_c + e_p)$$

$$W_{\text{pression}} = \left(p_1S_1v_1 - p_2S_2v_2\right)dt = D_m\,dt\left(\frac{p_1}{\rho_1}-\frac{p_2}{\rho_2}\right)$$

D'où :

$$\boxed{W' + Q = D_m\,dt\,\Delta\!\left(h + e_c + e_p\right)}$$

Par unité de masse : $w' + q = \Delta(h + e_c + e_p)$.

### Q13
> [!INDICATION]
> Dans la tuyère : $W'=0$, $Q=0$ (adiabatique), $\Delta e_p = 0$ (altitude constante). Il reste $\Delta h + \Delta e_c = 0$. Exprimer $h = c_pT$, poser $v_c = 0$ et négliger $T_{\text{sortie}}$ devant $T_c$.

#### Solution
$$\Delta h + \Delta e_c = 0$$

$$c_p T_c = \frac{v^2}{2}\quad\text{avec}\quad c_p = \frac{\gamma R}{(\gamma-1)M}$$

$$\boxed{v_{\max} = \sqrt{\frac{2\gamma R T_c}{(\gamma-1)M}}}$$

### Q14
> [!INDICATION]
> La combustion stœchiométrique de H₂ et O₂ produit de l'eau : $M = 18\times10^{-3}$ kg/mol. $\gamma = 1{,}4$ donne $2\gamma/(\gamma-1) = 7$. Puis $I_s = v_{\max}/g$.

#### Solution
$$v_{\max} = \sqrt{\frac{7\times8{,}31\times3{,}0\times10^3}{18\times10^{-3}}} = 3{,}11\times10^{3}\ \text{m}\cdot\text{s}^{-1}$$

$$I_s = \frac{v_{\max}}{g} = 317\ \text{s}$$

**Conclusion** : quelques km/s au plus pour la propulsion chimique — d'où l'intérêt d'apporter l'énergie par ailleurs (moteur ionique, partie III).

> [!PIEGE]
> $M$ est la masse molaire des gaz de combustion (ici l'eau), pas celle des ergols. Et $R$ est la constante des gaz parfaits (8,31 J/K/mol), pas la constante de Boltzmann.

#### Compléments de cours — Partie II (premier principe en régime permanent)

**Bilan de système ouvert en régime permanent.** Pour une tranche de fluide qui échange $W'$ (travail autre que les forces de pression) et $Q$ avec l'extérieur, le premier principe s'écrit par unité de masse :

$$w' + q = \Delta h + \Delta e_c + \Delta e_p, \qquad h = e + \frac{p}{\rho}$$

Le terme $p/\rho$ provient du travail des forces de pression aux sections d'entrée et de sortie ($pS v\,dt = (p/\rho)\,D_m dt$). C'est pourquoi c'est l'**enthalpie**, et non l'énergie interne seule, qui intervient dans les écoulements permanents.

**Détente adiabatique d'un gaz parfait dans une tuyère.** Avec $w'=0$, $q=0$, $\Delta e_p = 0$ : $\Delta h + \Delta e_c = 0$, soit $c_p\Delta T + \Delta(v^2/2) = 0$. Si la température de sortie est négligeable devant celle de la chambre, $v_{\max} = \sqrt{2c_pT_c} = \sqrt{2\gamma RT_c/((\gamma-1)M)}$ : la vitesse d'éjection est limitée par la température de combustion, elle-même limitée par la tenue des matériaux.

## Partie III — Le moteur plasma micro-ondes

Cette partie modélise d'abord le plasma froid non collisionnel soumis à l'onde micro-onde (Q15–Q18), puis l'action du champ magnétique statique (résonance cyclotron, Q19–Q22), et enfin la poussée du moteur ionique (Q23–Q27). **Rappel de cours** : équation de Maxwell-Ampère $\operatorname{rot}\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\partial\vec{E}/\partial t$, identité $\operatorname{rot}\operatorname{rot}\vec{E} = \operatorname{grad}(\operatorname{div}\vec{E}) - \Delta\vec{E}$, conservation de la charge $\partial\rho/\partial t + \operatorname{div}\vec{j} = 0$, notation complexe en $e^{i\omega t}$.

### Q15
> [!INDICATION]
> Inventaire : poids de l'électron, force de Lorentz $-e(\vec{E}+\vec{v}\wedge\vec{B})$, éventuellement forces de choc. Comparer le poids à la force électrique, et $\lVert\vec{v}\wedge\vec{B}\rVert$ à $E$ sachant que dans l'onde $B \sim E/c$ et que $v \ll c$. Le plasma est non collisionnel.

#### Solution
- poids $m_e g$ : négligeable devant les forces électromagnétiques ;
- force de Lorentz : la composante magnétique de l'onde vérifie $\lVert\vec{v}\wedge\vec{B}\rVert \le vE/c \ll E$ car $v\ll c$ — négligeable ;
- pas de force de choc (plasma non collisionnel).

Il reste :

$$m_e\frac{d\vec{v}}{dt} = -e\,\vec{E}$$

### Q16
> [!INDICATION]
> En notation complexe ($e^{i\omega t}$), la dérivée temporelle remplace $d/dt$ par $i\omega$. Résoudre l'équation du mouvement pour $\underline{\vec{v}}_e$, puis écrire $\underline{\vec{j}} = -ne\,\underline{\vec{v}}_e$ (les ions sont immobiles).

#### Solution
$$m_e\,i\omega\,\underline{\vec{v}}_e = -e\,\underline{\vec{E}}$$

$$\underline{\vec{v}}_e = \frac{ie}{m_e\omega}\,\underline{\vec{E}}$$

$$\underline{\vec{j}} = -ne\,\underline{\vec{v}}_e = \sigma\underline{\vec{E}}$$

$$\boxed{\sigma = -\frac{i\,ne^2}{m_e\omega}}$$

> [!PIEGE]
> Le signe $-$ de la charge de l'électron et le $i$ de la dérivation se combinent : $\sigma$ est imaginaire pur négatif (plasma « inductif »). Ne pas oublier le signe de la charge dans $\vec{j} = -ne\vec{v}_e$.

### Q17
> [!INDICATION]
> Montrer $\underline{\rho}=0$ avec la conservation de la charge $i\omega\underline{\rho} + \operatorname{div}\underline{\vec{j}} = 0$ : remarquer que $\underline{\vec{E}}$ est porté par $\vec{u}_y$ et ne dépend que de $x$, donc $\operatorname{div}\underline{\vec{E}}=0$.

> [!INDICATION]
> Équation de propagation : combiner Maxwell-Faraday et Maxwell-Ampère avec l'identité vectorielle rappelée dans l'énoncé. En notation réelle, montrer d'abord que $\partial\vec{j}/\partial t = (ne^2/m_e)\vec{E}$, puis injecter dans $\Delta\vec{E} = \mu_0\partial\vec{j}/\partial t + \mu_0\varepsilon_0\partial^2\vec{E}/\partial t^2$. La relation de dispersion s'obtient avec une onde en $e^{i(\omega t-kx)}$.

#### Solution
$\operatorname{div}\underline{\vec{E}} = 0$ donc $\operatorname{div}\underline{\vec{j}} = \sigma\operatorname{div}\underline{\vec{E}} = 0$, d'où $i\omega\underline{\rho} = 0$ :

$$\boxed{\underline{\rho} = 0}$$

En notation réelle, $\vec{j} = \frac{ne^2E_0}{m_e\omega}\sin(\omega t-kx)\vec{u}_y$ donc $\frac{\partial\vec{j}}{\partial t} = \frac{ne^2}{m_e}\vec{E}$. Avec $\operatorname{rot}\operatorname{rot}\vec{E} = \operatorname{grad}(\operatorname{div}\vec{E}) - \Delta\vec{E} = -\Delta\vec{E}$ :

$$\frac{\partial^2\vec{E}}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} + \mu_0\frac{\partial\vec{j}}{\partial t}$$

$$\frac{\partial^2\vec{E}}{\partial x^2} = \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} + \frac{\mu_0ne^2}{m_e}\vec{E}$$

Relation de dispersion :

$$\boxed{k^2c^2 = \omega^2 - \omega_p^2}$$

$$\omega_p = \sqrt{\frac{ne^2}{\varepsilon_0 m_e}}$$

> [!METHODE]
> Dans un plasma non collisionnel, la relation de dispersion $\omega^2 = \omega_p^2 + c^2k^2$ se retrouve directement en notation complexe : $-k^2\underline{E} = -\frac{\omega^2}{c^2}\underline{E} + \mu_0 i\omega\sigma\underline{E}$ avec $\sigma = -ine^2/(m_e\omega)$.

### Q18
> [!INDICATION]
> La propagation exige $k^2 > 0$ dans la relation de dispersion. Que devient $k$ si $\omega < \omega_p$ ?

#### Solution
$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$, $k$ est imaginaire pur : l'onde est évanescente (amplitude $\propto e^{-|k|x}$) et le plasma réfléchit totalement l'onde.

### Q19
> [!INDICATION]
> Écrire la force de Lorentz magnétique seule. En complexe $\underline{v} = v_x + iv_y$, montrer que $d\underline{v}/dt = i\omega_c\underline{v}$ : le mouvement est circulaire uniforme dans le plan perpendiculaire à $\vec{B}_0$, de période $T = 2\pi/\omega_c$ indépendante de la vitesse. Application numérique avec $B_0 = 0{,}20$ T.

#### Solution
$$m_e\frac{d\vec{v}}{dt} = -e\,\vec{v}\wedge\vec{B}_0$$

$$\boxed{\omega_c = \frac{eB_0}{m_e}}$$

Mouvement circulaire uniforme de rayon $v_\perp/\omega_c$ et de période :

$$T = \frac{2\pi m_e}{eB_0}$$

indépendante de la vitesse. Numériquement :

$$\omega_c = \frac{1{,}60\times10^{-19}\times0{,}20}{9{,}11\times10^{-31}} = 3{,}51\times10^{10}\ \text{rad}\cdot\text{s}^{-1}$$

(soit $f_c = 5{,}59$ GHz).

### Q20
> [!INDICATION]
> Décomposer le champ micro-onde en deux composantes circulaires ; celle qui tourne dans le même sens que la giration de l'électron, à $\omega \approx \omega_c$, reste en phase avec la vitesse : la force $-e\vec{E}$ travaille positivement à chaque tour.

#### Solution
Si $\omega \approx \omega_c$ avec le bon sens de rotation, la force $-e\vec{E}$ reste constamment bien orientée par rapport à la vitesse de l'électron : elle fournit un travail positif à chaque tour, la norme de la vitesse augmente — c'est la **résonance cyclotron** (chauffage des électrons, base du fonctionnement du moteur).

### Q21
> [!INDICATION]
> L'onde micro-onde se propage si $\omega > \omega_p$ (Q18) ; ici $\omega \approx \omega_c$. Exprimer la densité maximale $n_{\max}$ en éliminant $\omega$ entre $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$ et $\omega_c = eB_0/m_e$.

#### Solution
$$n < \frac{\varepsilon_0 m_e\omega_c^2}{e^2} = \frac{\varepsilon_0 B_0^2}{m_e}$$

$$\boxed{n_{\max} = \frac{\varepsilon_0 B_0^2}{m_e} = 3{,}89\times10^{17}\ \text{m}^{-3}}$$

### Q22
> [!INDICATION]
> Énergie d'un photon micro-onde à $f \approx \omega_c/2\pi$ : $E = hf$, à convertir en eV ($1$ eV $= 1{,}60\times10^{-19}$ J). Comparer à 12,0 eV.

#### Solution
$$f \approx \frac{\omega_c}{2\pi} = 5{,}59\times10^9\ \text{Hz}$$

$$E_{\text{photon}} = hf = 3{,}70\times10^{-24}\ \text{J} = 2{,}3\times10^{-5}\ \text{eV}$$

**Non** : $2{,}3\times10^{-5}$ eV ≪ 12,0 eV (facteur ≈ $5\times10^5$) — la photo-ionisation (voie c) est négligeable ; seules les collisions électron-atome (voies a et b) ionisent le xénon.

### III.B — Poussée

Cette sous-partie relie le courant d'ions à la poussée (Q23–Q24), applique la loi de Child-Langmuir (Q25) et fait l'application numérique (Q26), avant la justification de la neutralisation (Q27). **Rappel de cours** : poussée $F = D_m u$ (Q3) ; théorème de l'énergie cinétique pour un ion accéléré par une différence de potentiel ; loi de Child-Langmuir admise : $j = \frac{4\varepsilon_0}{9}\sqrt{2e/\mu}\,V_a^{3/2}/d^2$.

### Q23
> [!INDICATION]
> Le débit de masse est le débit d'ions (nombre d'ions par seconde = $I/e$) multiplié par la masse $\mu$ d'un ion.

#### Solution
$$\boxed{D_m = \frac{\mu I}{e}}$$

### Q24
> [!INDICATION]
> Un ion Xe⁺ partant du repos acquiert $\frac12\mu v^2 = eV_a$ entre les grilles. La poussée est $F = D_m v$ (même structure que Q3 avec $u \to v$) ; éliminer $D_m$ avec Q23.

#### Solution
$$\frac{1}{2}\mu v^2 = eV_a$$

$$\boxed{v = \sqrt{\frac{2eV_a}{\mu}}}$$

$$F = D_m v = \frac{\mu I}{e}v$$

$$\boxed{F = I\sqrt{\frac{2\mu V_a}{e}}}$$

### Q25
> [!INDICATION]
> Le courant total est $I = jS$ avec la section totale des $N$ trous $S = N\pi D^2/4$. Reporter dans $F = I\sqrt{2\mu V_a/e}$ : le produit $\sqrt{2e/\mu}\times\sqrt{2\mu V_a/e}$ vaut $2\sqrt{V_a}$, et il reste $V_a^{3/2}\times V_a^{1/2} = V_a^2$.

#### Solution
$$S = \frac{N\pi D^2}{4}$$

$$I = \frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{\mu}}\frac{V_a^{3/2}}{d^2}\,S$$

$$F = I\sqrt{\frac{2\mu V_a}{e}} = \frac{8\varepsilon_0}{9}\,S\,\frac{V_a^2}{d^2}$$

$$\boxed{F = \frac{2\pi\varepsilon_0}{9}\,\frac{N D^2 V_a^2}{d^2}}$$

> [!PIEGE]
> Toutes les longueurs en mètres, $V_a$ en volts : $D = 2{,}00$ mm $= 2{,}00\times10^{-3}$ m, $d = 2{,}50$ mm $= 2{,}50\times10^{-3}$ m.

### Q26
> [!INDICATION]
> Masse de l'ion : $\mu = M/N_A$ avec $M = 131$ g/mol. Puis $v = \sqrt{2eV_a/\mu}$, $F$ avec la formule de Q25, $D_m = F/v$, masse sur 90 jours, et puissance cinétique $P = \frac12 D_m v^2 = \frac12 Fv$.

#### Solution
$$\mu = \frac{0{,}131}{6{,}02\times10^{23}} = 2{,}18\times10^{-25}\ \text{kg}$$

$$v = \sqrt{\frac{2\times1{,}60\times10^{-19}\times700}{2{,}18\times10^{-25}}} = 3{,}21\times10^{4}\ \text{m}\cdot\text{s}^{-1}$$

$$F = \frac{2\pi\times8{,}85\times10^{-12}\times2{,}20\times10^3\times(2{,}00\times10^{-3})^2\times700^2}{9\times(2{,}50\times10^{-3})^2} = 4{,}26\times10^{-3}\ \text{N}$$

$$D_m = \frac{F}{v} = 1{,}33\times10^{-7}\ \text{kg}\cdot\text{s}^{-1}$$

Masse en 90 jours ($7{,}776\times10^6$ s) :

$$m = 1{,}03\ \text{kg}$$

Puissance cinétique du jet :

$$P = \frac{1}{2}D_m v^2 = \frac{1}{2}Fv = 68{,}4\ \text{W}$$

### Q27
> [!INDICATION]
> Raisonnement par conservation de la charge globale : que devient la charge du vaisseau s'il n'émet que des ions positifs ? Quel champ électrique apparaît, et que fait-il aux ions suivants ?

#### Solution
Sans neutralisation, le vaisseau se chargerait négativement (départ de charges positives) ; le champ électrique créé rappellerait les ions (voire bloquerait l'émission), et le jet resterait chargé (charge d'espace répulsive). **Il faut réinjecter des électrons dans le jet** (canon à électrons de neutralisation) pour conserver la neutralité globale de l'ensemble {vaisseau + jet}.

#### Compléments de cours — Partie III (plasma, résonance cyclotron, poussée ionique)

**Plasma froid non collisionnel.** Équation du mouvement d'un électron libre soumis à une onde $\vec{E} = E_0\cos(\omega t-kx)\vec{u}_y$ : $m_e\partial\vec{v}/\partial t = -e\vec{E}$ (la force magnétique de l'onde est en $v/c$, le poids est négligeable). En complexe, $\underline{\vec{v}}_e = \frac{ie}{m_e\omega}\underline{\vec{E}}$ et $\sigma = -\frac{ine^2}{m_e\omega}$ : le courant est déphasé de $-\pi/2$ sur le champ (comportement inductif). La neutralité $\rho = 0$ vient de $\operatorname{div}\vec{E}=0$ (onde plane transverse) et de la conservation de la charge. La relation de dispersion $\omega^2 = \omega_p^2 + c^2k^2$ (avec $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$) montre qu'un plasma réfléchit les ondes de fréquence inférieure à $\omega_p$ et laisse passer celles de fréquence supérieure.

**Résonance cyclotron.** Dans un champ statique $\vec{B}_0$, l'électron décrit un cercle de pulsation $\omega_c = eB_0/m_e$ (période indépendante de la vitesse). Une onde de pulsation $\omega \approx \omega_c$ tournant dans le même sens entre en résonance avec ce mouvement et accélère continûment l'électron (chauffage ECR) : c'est ce qui permet d'entretenir l'ionisation. La condition de propagation $\omega > \omega_p$ avec $\omega \approx \omega_c$ borne la densité à $n_{\max} = \varepsilon_0 B_0^2/m_e$ ; à 0,20 T, $n_{\max} \approx 3{,}9\times10^{17}$ m⁻³ et $f_c \approx 5{,}6$ GHz, si bien que les photons ($hf \approx 2\times10^{-5}$ eV) sont incapables d'ioniser le xénon (12 eV).

**Poussée d'un moteur ionique.** Les ions Xe⁺ (masse $\mu = M/N_A$, charge $+e$) forment un courant $I = eD_m/\mu$. Accélérés par la tension $V_a$ des grilles, ils sortent à $v = \sqrt{2eV_a/\mu}$ et la poussée vaut $F = D_m v = I\sqrt{2\mu V_a/e}$. La loi de Child-Langmuir lie la densité de courant à la tension : $j = \frac{4\varepsilon_0}{9}\sqrt{2e/\mu}\,V_a^{3/2}/d^2$, d'où avec $N$ trous de diamètre $D$ : $F = \frac{2\pi\varepsilon_0}{9}ND^2V_a^2/d^2$. Le jet d'ions doit être neutralisé par des électrons, sinon le vaisseau se charge et le champ créé rappelle les ions.

## Partie IV — Application du moteur ionique au maintien d'un satellite en orbite basse

Cette partie établit la relation $E_c = -E_m$ en orbite circulaire (Q28), calcule la perte d'énergie par révolution due au frottement (Q29), puis compare la traînée équivalente à la poussée du moteur de la partie III (Q30). **Rappel de cours** : en orbite circulaire de rayon $r$, $v^2 = GM_t/r$, $E_p = -GM_tm_s/r$, $E_m = -GM_tm_s/(2r)$ ; troisième loi de Kepler $T^2 = 4\pi^2r^3/(GM_t)$.

### Q28
> [!INDICATION]
> Exprimer $E_c$ et $E_m$ en fonction de $GM_tm_s/r$ pour une orbite circulaire (condition $v^2 = GM_t/r$). Conclure sur le signe de $dE_c$ quand le frottement fait diminuer $E_m$.

#### Solution
$$E_c = \frac{1}{2}m_s\frac{GM_t}{r}$$

$$E_m = E_c + E_p = -\frac{GM_tm_s}{2r}$$

$$\boxed{E_c = -E_m}$$

Le frottement fait diminuer $E_m$ (plus négative) ; comme $E_c = -E_m$, l'énergie cinétique augmente : **le freinage accélère le satellite** (qui descend sur une orbite plus basse et plus rapide).

### Q29
> [!INDICATION]
> $r = R_t + h = 6{,}67\times10^6$ m. Linéariser $E_m(r) = -GM_tm_s/(2r)$ : $\Delta E_m \approx \frac{GM_tm_s}{2r^2}\Delta r$ avec $\Delta r = -20$ m.

#### Solution
$$\Delta E_m = \frac{GM_tm_s}{2r^2}\times(-20)$$

$$\Delta E_m = -\frac{6{,}67\times10^{-11}\times5{,}97\times10^{24}\times250}{2\times(6{,}67\times10^6)^2}\times20 = -2{,}24\times10^{4}\ \text{J}$$

### Q30
> [!INDICATION]
> La puissance à fournir pour compenser vaut $|\Delta E_m|/T$ avec $T = 2\pi\sqrt{r^3/(GM_t)}$. La traînée équivalente s'obtient par $P = F_{\text{traînée}} v$ avec $v = \sqrt{GM_t/r}$. Comparer à la poussée de Q26.

#### Solution
$$T = 2\pi\sqrt{\frac{r^3}{GM_t}} = 5{,}42\times10^{3}\ \text{s}$$

$$P_{\text{pertes}} = \frac{2{,}24\times10^4}{5{,}42\times10^3} = 4{,}13\ \text{W}$$

$$v = \sqrt{\frac{GM_t}{r}} = 7{,}73\times10^3\ \text{m}\cdot\text{s}^{-1}$$

$$F_{\text{traînée}} = \frac{P_{\text{pertes}}}{v} = 5{,}34\times10^{-4}\ \text{N} = 0{,}534\ \text{mN}$$

La poussée du moteur (Q26) vaut $4{,}26$ mN > 0,534 mN : **oui, le moteur ionique permet de maintenir l'altitude** (marge ≈ 8).

#### Compléments de cours — Partie IV (orbite basse, frottement)

**Orbite circulaire et énergie.** $v^2 = GM_t/r$, $E_c = GM_tm_s/(2r)$, $E_p = -GM_tm_s/r$, donc $E_m = -E_c = -GM_tm_s/(2r)$. Toute perte d'énergie (frottement atmosphérique résiduel) rend $E_m$ plus négative : le satellite spirale vers le bas et sa vitesse augmente ($v = \sqrt{-2E_m/m_s}$ croît quand $E_m$ décroît) — c'est le « paradoxe » du freinage en orbite basse.

**Bilan de maintien d'altitude.** À chaque révolution, le frottement dissipe $|\Delta E_m| \approx \frac{GM_tm_s}{2r^2}\Delta h$. Le moteur doit fournir la puissance $|\Delta E_m|/T$, c'est-à-dire vaincre une traînée $F = P/v$ avec $v = 2\pi r/T$. Ici $P \approx 4{,}13$ W et $F \approx 0{,}534$ mN, très inférieurs aux performances du moteur ionique étudié (4,26 mN) : le maintien est possible, avec une consommation d'environ 0,13 kg de xénon en 90 jours à cette poussée.

## Bilan

**Méthodes à retenir** :

- Système ouvert {fusée + gaz} : PFD entre $t$ et $t+dt$, poussée $F = D_m u$, équation $m\,dv/dt = D_m u - mg$, intégration $v(t) = u\ln(m_0/m) - gt$, Tsiolkovski $\Delta V = u\ln(m_i/m_f)$, $I_s = u/g$ (Q1–Q6). Conséquences : intérêt de l'étagement (Q7) et des grandes vitesses d'éjection (Q8).
- Rendement propulsif : $P_{\text{jet}} = \frac12 D_m(v-u)^2$, $P_{\text{vaisseau}} = D_m u v$, $\eta = \frac{2x}{1+x^2}$ ($x = v/u$), maximum 1 pour $v = u$ (Q9–Q11).
- Premier principe en régime permanent : $w'+q = \Delta(h+e_c+e_p)$ ; tuyère adiabatique de gaz parfait : $v_{\max} = \sqrt{2\gamma RT_c/((\gamma-1)M)}$ ; H₂/O₂ : 3,11 km/s, $I_s = 317$ s (Q12–Q14).
- Plasma : $\sigma = -ine^2/(m_e\omega)$, $\rho = 0$, dispersion $k^2c^2 = \omega^2-\omega_p^2$, propagation ssi $\omega > \omega_p$ ; cyclotron $\omega_c = eB_0/m_e$, résonance à $\omega\approx\omega_c$, $n_{\max} = \varepsilon_0B_0^2/m_e$ ; photons micro-ondes inopérants pour l'ionisation (Q15–Q22).
- Moteur ionique : $D_m = \mu I/e$, $v = \sqrt{2eV_a/\mu}$, $F = I\sqrt{2\mu V_a/e}$, Child-Langmuir $F = \frac{2\pi\varepsilon_0}{9}ND^2V_a^2/d^2$ ; AN : 4,26 mN, 3,21×10⁴ m/s, 1,03 kg/90 j, 68,4 W ; neutralisation du jet (Q23–Q27).
- Orbite basse : $E_c = -E_m$ (le freinage accélère), perte 2,24×10⁴ J/tr, traînée 0,534 mN < 4,26 mN : maintien possible (Q28–Q30).

**Pré-requis à revoir** : PFD pour un système à masse variable, premier principe des systèmes ouverts et enthalpie, gaz parfait ($c_p$, indice adiabatique), équations de Maxwell et notation complexe en électromagnétisme, mouvement d'une charge dans un champ magnétique (pulsation cyclotron), gravitation et troisième loi de Kepler, théorème de l'énergie cinétique.

**Questions classiques transposables à d'autres sujets** : Q2 (PFD système ouvert), Q5–Q6 (Tsiolkovski), Q10–Q11 (rendement, AM-GM), Q12–Q13 (bilan de tuyère), Q16–Q18 (plasma, dispersion, pulsation plasma), Q19–Q21 (cyclotron, résonance, densité max), Q24–Q26 (poussée ionique, Child-Langmuir, bilans numériques), Q28 (paradoxe $E_c = -E_m$), Q29–Q30 (bilan de puissance en orbite).

**Limites** : les figures 1 et 2 (schémas de principe) sont illisibles à l'extraction ; aucune réponse n'en dépend — la revue détaille ces points.
