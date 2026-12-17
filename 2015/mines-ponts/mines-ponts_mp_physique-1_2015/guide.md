# Mines-Ponts MP — Physique 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts, filière MP, session 2015 (durée 3 h, **calculatrice autorisée**, 3 chiffres significatifs demandés). Le sujet « Aspects de la propulsion spatiale » comporte **30 questions en quatre parties très largement indépendantes** — on peut donc aborder chaque partie sans les autres :

- **Partie I — Généralités** (Q1–Q11) : mécanique du point à masse variable (fusée), loi de Tsiolkovski, comparaison fusées à étages / mono-étage, masse de carburant, puis bilan énergétique et rendement propulsif ;
- **Partie II — Limites de la propulsion chimique** (Q12–Q14) : premier principe pour un écoulement permanent, tuyère adiabatique, vitesse maximale d'éjection et impulsion spécifique ;
- **Partie III — Moteur plasma micro-ondes** (Q15–Q27) : propagation d'une onde dans un plasma (conductivité complexe, pulsation plasma), résonance cyclotron dans un champ magnétique statique, puis poussée du moteur ionique (loi de Child-Langmuir admise) et chiffres du moteur au xénon ;
- **Partie IV — Maintien en orbite basse** (Q28–Q30) : énergie mécanique en orbite circulaire, perte d'altitude par frottement atmosphérique, compensation par le moteur ionique.

**Notions du programme mobilisées** : PFD pour un système ouvert à masse variable, thermodynamique des écoulements permanents (enthalpie), équations de Maxwell et onde plane dans un plasma, mouvement cyclotron d'une charge, gravitation képlérienne et théorème de l'énergie cinétique.

**Difficulté et gestion du temps** : 3 h pour 30 questions, les parties étant indépendantes — ne pas rester bloqué : les questions de calcul direct (Q3, Q4, Q7, Q8, Q14, Q19, Q21, Q22, Q26, Q29, Q30) rapportent vite. **Questions abordables à ne pas manquer** : Q3–Q6 (formules directes), Q10–Q11 (rendement), Q13–Q14 (tuyère), Q16–Q18 (plasma, cours classique), Q23–Q26 (poussée ionique, guidée par l'énoncé), Q28–Q29 (orbite, cours).

**Limite de la source** : les figures 1 (fusée) et 2 (schéma du moteur ionique) sont des images non lisibles dans l'extraction texte. Aucune question n'en dépend graphiquement : toutes les données utiles sont dans le texte ; la méthode est donnée et la réponse déductible.

## Partie I.A — Généralités : aspect cinétique, lois de vitesse

Cette sous-partie applique le PFD à un **système ouvert** {fusée + gaz éjecté} : la poussée apparaît comme une force de réaction interne. **Rappels de cours** : pour un système fermé, $\frac{d\vec{p}}{dt} = \sum\vec{F}_{ext}$ ; ici le système {fusée + gaz} est fermé à l'échelle $dt$, et la masse perdue par la fusée se retrouve dans le gaz éjecté, de vitesse $\vec{v}-\vec{u}$ dans le référentiel terrestre. Le débit $D_m = -dm/dt$ est positif.

### Q1
> [!INDICATION]
> Écrire la quantité de mouvement de la fusée à $t$ et à $t+dt$ (masse $m-D_m\,dt$, vitesse $v+dv$). Pour le gaz éjecté pendant $dt$, se demander quelle est sa vitesse dans le référentiel terrestre : la vitesse relative d'éjection $\vec{u}=-u\,\vec{u_z}$ se retranche de $\vec{v}$.

#### Solution
$$\vec{p_f}(t) = m(t)\,v(t)\,\vec{u_z}$$

$$\vec{p_f}(t+dt) = \bigl(m(t)-D_m\,dt\bigr)\bigl(v+dv\bigr)\,\vec{u_z}$$

Le gaz éjecté pendant $dt$ a pour masse $D_m\,dt$ et pour vitesse $(v-u)\,\vec{u_z}$ dans le référentiel galiléen :

$$\boxed{\vec{p_g}(t+dt) = D_m\,dt\,(v-u)\,\vec{u_z}}$$

> [!METHODE]
> Système à masse variable : toujours écrire la quantité de mouvement totale à $t$ et à $t+dt$ en incluant la masse éjectée, puis passer à la limite. Ne jamais appliquer le PFD à la fusée seule sans terme de poussée.

### Q2
> [!INDICATION]
> Appliquer le PFD à l'ensemble fermé {fusée + gaz} : seules les forces extérieures comptent (ici le poids). Écrire la quantité de mouvement totale à $t$ et à $t+dt$, faire la différence, négliger le terme du second ordre $dt\,dv$.

#### Solution
$$\frac{d\bigl(\vec{p_f}+\vec{p_g}\bigr)}{dt} = -m(t)\,g\,\vec{u_z}$$

avec

$$\vec{p_f}(t)+\vec{p_g}(t) = m\,v\,\vec{u_z}$$

et

$$\vec{p_f}(t+dt)+\vec{p_g}(t+dt) = \Bigl[\bigl(m-D_m\,dt\bigr)(v+dv) + D_m\,dt\,(v-u)\Bigr]\,\vec{u_z}$$

La différence vaut $\bigl(m\,dv - D_m\,u\,dt\bigr)\,\vec{u_z}$ au premier ordre, d'où :

$$\boxed{m\frac{dv}{dt} = D_m\,u - m\,g}$$

> [!PIEGE]
> Le terme $-D_m\,u$ vient de la vitesse absolue du gaz $(v-u)$, pas de la vitesse relative $-u$ seule : dans le référentiel terrestre, le gaz garde une partie de la vitesse de la fusée.

### Q3
> [!INDICATION]
> Relire (1) : le terme positif du second membre est la poussée. La condition de décollage s'obtient à $t=0$ (masse $m_0$), par comparaison poussée/poids.

#### Solution
$$\boxed{F = D_m\,u}$$

La fusée décolle si, à $t=0$ :

$$\boxed{D_m\,u > m_0\,g}$$

### Q4
> [!INDICATION]
> Traduire la définition : pendant $I_s$, la masse consommée est $m = D_m I_s$ ; l'impulsion fournie $F I_s$ doit égaler l'impulsion du poids de $m$ pendant le même temps. Isoler $I_s$.

#### Solution
L'impulsion fournie vaut $F\,I_s = m\,u$ ; l'impulsion du poids de la masse $m$ pendant $I_s$ vaut $m\,g\,I_s$. L'égalité $m\,u = m\,g\,I_s$ donne :

$$\boxed{I_s = \frac{u}{g}}$$

(Un ergol de grande vitesse d'éjection a une grande impulsion spécifique, en secondes.)

### Q5
> [!INDICATION]
> Remplacer $D_m$ par $-dm/dt$ dans (1), séparer les variables ($dv = -u\,dm/m - g\,dt$) et intégrer entre $t=0$ ($v=0$, $m=m_0$) et $t$.

#### Solution
$$dv = -u\,\frac{dm}{m} - g\,dt$$

d'où, après intégration :

$$\boxed{v(t) = u\,\ln\frac{m_0}{m(t)} - g\,t}$$

> [!METHODE]
> C'est la « formule de la fusée » avec pesanteur uniforme : le terme en $g\,t$ est la simple chute libre ; le terme logarithmique est le gain dû à l'éjection.

### Q6
> [!INDICATION]
> Reprendre Q5 avec $g=0$ : intégrer $dv = -u\,dm/m$ entre l'état initial $(m_i, v_i)$ et l'état final $(m_f, v_f)$.

#### Solution
$$\Delta V = v_f - v_i$$

$$\boxed{\Delta V = u\,\ln\frac{m_i}{m_f}}$$

### Q7
> [!INDICATION]
> Appliquer Tsiolkovski à chaque étage : étage 1, masse 134 t → 34 t ; étage 2, 34 t → 14 t. Pour le mono-étage : 134 t → 14 t. Comparer les totaux.

> [!INDICATION]
> Pour la comparaison, remarquer que $\ln(a/b)+\ln(b/c) = \ln(a/c)$ : le staging ne change le résultat que si la masse finale diffère.

#### Solution
Premier étage (100 t d'ergols brûlés) :

$$\Delta V_1 = 4{,}00\,\ln\frac{134}{34}$$

$$\boxed{\Delta V_1 = 5{,}49\ \text{km}\cdot\text{s}^{-1}}$$

Second étage (20 t d'ergols) :

$$\Delta V_2 = 4{,}00\,\ln\frac{34}{14}$$

$$\boxed{\Delta V_2 = 3{,}55\ \text{km}\cdot\text{s}^{-1}}$$

Total deux étages : $\Delta V = 9{,}04\ \text{km}\cdot\text{s}^{-1}$.

Mono-étage (120 t d'ergols, 14 t de structure) :

$$\Delta V_{\text{mono}} = 4{,}00\,\ln\frac{134}{14}$$

$$\boxed{\Delta V_{\text{mono}} = 9{,}04\ \text{km}\cdot\text{s}^{-1}}$$

**Conclusion** : les deux valeurs sont égales. À vitesse d'éjection constante, l'intérêt du staging vient exclusivement de la masse de structure larguée ; ici la masse sèche finale est la même (14 t), donc aucun gain.

> [!PIEGE]
> Ne pas conclure que « deux étages doublent la vitesse » : le gain vient du rapport masse initiale/masse finale de chaque phase, et la structure du premier étage (10 t) est larguée — mais dans le cas mono-étage hypothétique, cette même structure devait de toute façon être emportée jusqu'au bout.

### Q8
> [!INDICATION]
> Inverser Tsiolkovski : $m_0 = m_u\,e^{\Delta V/u}$ avec $m_0 = m_u + m_c$. Calculer pour $u=4{,}00$ puis $u=20{,}0\ \text{km}\cdot\text{s}^{-1}$.

#### Solution
$$m_c = m_u\bigl(e^{\Delta V/u}-1\bigr)$$

Propulsion chimique ($\Delta V/u = 1{,}25$) :

$$m_{c1} = 500\bigl(e^{1{,}25}-1\bigr)$$

$$\boxed{m_{c1} = 1{,}25\cdot 10^{3}\ \text{kg}}$$

Propulsion ionique ($\Delta V/u = 0{,}25$) :

$$m_{c2} = 500\bigl(e^{0{,}25}-1\bigr)$$

$$\boxed{m_{c2} = 142\ \text{kg}}$$

Le moteur ionique divise la masse de carburant par $\approx 8{,}8$ : c'est tout l'intérêt d'augmenter $u$.

#### Compléments de cours — Partie I.A (fusée, système à masse variable)

**PFD pour un système à masse variable.** Pour l'ensemble fermé {fusée + gaz éjecté}, $\frac{d\vec{p}_{tot}}{dt} = \sum\vec{F}_{ext}$. La masse $dm$ éjectée pendant $dt$ quitte la fusée avec la vitesse absolue $\vec{v}-\vec{u}$ : c'est ce terme en $-u$ qui fait apparaître la poussée $F = D_m u$ comme force de réaction. Équation du mouvement (axe vertical ascendant) : $m\,\frac{dv}{dt} = D_m u - mg$.

**Impulsion spécifique.** $I_s = u/g$ (en secondes) : c'est le temps pendant lequel 1 kg d'ergol fournit une poussée égale au poids de 1 kg. Ordres de grandeur : quelques centaines de secondes en propulsion chimique, des milliers en propulsion ionique.

**Relation de Tsiolkovski.** Sans pesanteur, $\Delta V = u\ln(m_i/m_f)$. Conséquences : le gain croît logarithmiquement avec le rapport de masse ; les étages ne servent que si l'on largue de la structure (sinon, mono-étage équivalent — Q7).

## Partie I.B — Généralités : aspect énergétique, rendement propulsif

Cette sous-partie fait le bilan de puissance dans le référentiel galiléen : le jet emporte une énergie cinétique propre, et seule la fraction reçue par le vaisseau est « utile ». **Rappel de cours** : puissance d'une force $\mathcal{P} = \vec{F}\cdot\vec{v}$ ; énergie cinétique d'une masse $dm$ se déplaçant à la vitesse $v-u$ : $\frac{1}{2}dm(v-u)^2$.

### Q9
> [!INDICATION]
> Dans le référentiel galiléen, le gaz éjecté pendant $dt$ (masse $D_m\,dt$) a la vitesse $v-u$. Sa puissance cinétique est $\frac{1}{2}D_m(v-u)^2$. La puissance reçue par le vaisseau est $\vec{F}\cdot\vec{v}$ avec $F = D_m u$.

#### Solution
$$\boxed{P_{jet} = \frac{1}{2}D_m(v-u)^2}$$

$$\mathcal{P}_{vaisseau} = F\,v$$

$$\boxed{\mathcal{P}_{vaisseau} = D_m\,u\,v}$$

### Q10
> [!INDICATION]
> Le rendement est $\eta = \mathcal{P}_{vaisseau}/(\mathcal{P}_{vaisseau}+P_{jet})$ (conversion parfaite admise). Développer le dénominateur : les termes en $uv$ se simplifient. Poser $x = v/u$.

#### Solution
$$P_{tot} = \frac{1}{2}D_m(v-u)^2 + D_m u v$$

$$P_{tot} = \frac{1}{2}D_m(u^2+v^2)$$

$$\eta = \frac{D_m\,u\,v}{\frac{1}{2}D_m\,(u^2+v^2)}$$

$$\eta = \frac{2uv}{u^2+v^2}$$

soit, avec $x = \dfrac{v}{u}$ :

$$\boxed{\eta(x) = \frac{2x}{1+x^2}}$$

### Q11
> [!INDICATION]
> Étudier le signe de $\eta'(x)$ pour trouver le maximum ; chercher les zéros de $\eta$. Pour l'allure, comparer $\eta$ à 1 via $(u-v)^2 \geq 0$. Tracer qualitativement : courbe en cloche asymétrique, maximum 1 en $x=1$.

#### Solution
$$\eta'(x) = \frac{2(1-x^2)}{(1+x^2)^2}$$

Le rendement est **maximal pour $x=1$**, c'est-à-dire $v=u$, et vaut alors $\eta_{max}=1$. Il est **nul pour $x=0$** ($v=0$ : vaisseau immobile, toute la puissance part dans le jet) et tend vers 0 quand $x\to\infty$.

Sans calcul : $(u-v)^2\geq 0 \Rightarrow u^2+v^2 \geq 2uv$, donc $\eta\leq 1$ avec égalité ssi $u=v$ ; et $\eta=0$ dès que $v=0$.

> [!METHODE]
> Le rendement propulsif vaut 1 quand le gaz est éjecté à vitesse nulle dans le référentiel galiléen ($v=u$) : le jet ne repart avec aucune énergie cinétique. C'est le cas de figure idéal, inaccessible en pratique pour un moteur de fusée au décollage ($v=0$).

#### Compléments de cours — Partie I.B (rendement propulsif)

**Bilan de puissance.** Dans le référentiel galiléen, à chaque seconde le moteur dépense $\frac{1}{2}D_m u^2$ (énergie cinétique du jet dans le référentiel de la fusée, invariable) qui se répartit en $\frac{1}{2}D_m(v-u)^2$ (énergie cinétique du jet vu du référentiel terrestre) et $D_m u v$ (travail de la poussée sur le vaisseau). Le rendement $\eta = \frac{2uv}{u^2+v^2} = \frac{2x}{1+x^2}$ vaut 1 pour $x=1$ et décroît de part et d'autre — d'où l'intérêt, à poussée fixée, de ne pas accélérer au-delà de $v \approx u$.

## Partie II — Limites de la propulsion chimique

Cette partie applique le **premier principe à un écoulement permanent** (système ouvert) pour trouver la vitesse maximale d'éjection d'une tuyère. **Rappels de cours** : premier principe pour un système ouvert en régime permanent, par unité de masse traversant : $w' + q = \Delta h$ avec $h = u + \frac{1}{2}v^2 + gz + p/\rho$ (enthalpie massique) ; pour un gaz parfait, $h = c_p T + \frac{1}{2}v^2 + gz$ avec $c_p = \frac{\gamma R}{(\gamma-1)M}$.

### Q12
> [!INDICATION]
> Appliquer le premier principe à la tranche entre $t$ et $t+dt$ : $\Delta E = W' + Q + W_{pression}$, avec $W_{pression} = p_1S_1v_1dt - p_2S_2v_2dt$. En régime permanent, $\Delta E = dm(e_2-e_1)$ où $dm = \rho_1S_1v_1dt = \rho_2S_2v_2dt$. Diviser par $dm$ et faire apparaître $p/\rho$.

#### Solution
$$\Delta E = dm\,(e_2-e_1)$$

$$\Delta E = W' + Q + p_1S_1v_1\,dt - p_2S_2v_2\,dt$$

Avec $dm = \rho_1 S_1 v_1\,dt = \rho_2 S_2 v_2\,dt$ et $e = u + \frac{1}{2}v^2 + gz$ (énergie massique), en divisant par $dm$ :

$$w' + q = \bigl(e_2+\tfrac{p_2}{\rho_2}\bigr) - \bigl(e_1+\tfrac{p_1}{\rho_1}\bigr)$$

$$\boxed{w' + q = h_2 - h_1}$$

### Q13
> [!INDICATION]
> Dans la tuyère : $w'=0$ (pas de travail autre que les forces de pression), $q=0$ (transit rapide, adiabatique), altitude constante. Écrire $h_2 = h_c$ avec $h = c_pT + \frac{1}{2}v^2$ ; en déduire $v_2^2 = 2c_p(T_c-T_2)$, puis négliger $T_2$ devant $T_c$ et exprimer $c_p$ avec $\gamma$, $R$, $M$.

#### Solution
$$c_p T_2 + \frac{1}{2}v_2^2 = c_p T_c$$

$$v_2^2 = 2c_p(T_c-T_2) \approx 2c_p T_c$$

avec $c_p = \dfrac{\gamma R}{(\gamma-1)M}$, d'où :

$$\boxed{v_{max} = \sqrt{\frac{2\gamma R T_c}{(\gamma-1)M}}}$$

### Q14
> [!INDICATION]
> Identifier le gaz éjecté : la réaction stœchiométrique H2 + O2 produit de la vapeur d'eau H2O, de masse molaire 18 g/mol. Application numérique avec $\gamma=1{,}4$, $T_c=3{,}0\cdot 10^3$ K, puis $I_s = v_{max}/g$.

#### Solution
$$v_{max} = \sqrt{\frac{2\times 1{,}4\times 8{,}31\times 3{,}0\cdot 10^{3}}{0{,}4\times 1{,}8\cdot 10^{-2}}}$$

$$\boxed{v_{max} = 3{,}11\cdot 10^{3}\ \text{m}\cdot\text{s}^{-1}}$$

$$I_s = \frac{v_{max}}{g}$$

$$\boxed{I_s = 317\ \text{s}}$$

> [!PIEGE]
> La masse molaire à utiliser est celle des **produits de combustion** (H2O, 18 g/mol), pas celle des réactifs. C'est la limite physique de la propulsion chimique : quelques km/s, d'où l'intérêt d'apporter de l'énergie extérieure (partie III).

#### Compléments de cours — Partie II (écoulements permanents, tuyère)

**Premier principe en régime permanent.** Pour une tranche de fluide traversant une machine, par unité de masse : $w' + q = h_2 - h_1$, où $w'$ est le travail utile (autre que les forces de pression, déjà comptées dans $p/\rho$) et $h = u + \frac{1}{2}v^2 + gz + p/\rho$. C'est la « relation de Bernoulli généralisée ».

**Tuyère adiabatique.** $w'=q=0$ et altitude constante donnent $h$ conservée : la détente du gaz parfait convertit l'enthalpie thermique en énergie cinétique ordonnée, $v^2 = 2c_p(T_c-T)$. La vitesse maximale (détente jusqu'au vide, $T\to 0$) vaut $\sqrt{2c_p T_c}$.

## Partie III.A — Moteur plasma micro-ondes : principe de fonctionnement

Le gaz propulsif (xénon) est ionisé ; les électrons libres sont accélérés par l'onde micro-onde, et les ions $\mathrm{Xe}^+$ sont ensuite accélérés par la grille. Cette sous-partie établit les équations de propagation de l'onde dans le plasma, puis le rôle du champ magnétique statique. **Rappels de cours** : équation du mouvement d'une charge $q$ dans $\vec{E}$, $\vec{B}$ : $m\frac{d\vec{v}}{dt} = q(\vec{E} + \vec{v}\wedge\vec{B})$ ; équations de Maxwell dans un milieu conducteur : $\mathrm{rot}\,\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\partial\vec{E}/\partial t$, $\mathrm{div}\,\vec{E} = \rho/\varepsilon_0$ ; onde plane progressive $\vec{E} = E_0 e^{i(\omega t-kx)}\vec{u_y}$.

### Q15
> [!INDICATION]
> Faire l'inventaire : poids, force électrique, force magnétique de Lorentz, collisions. Comparer les ordres de grandeur : le poids de l'électron est négligeable ; le rapport force magnétique / force électrique est de l'ordre de $v/c \ll 1$ ; le plasma est non collisionnel.

#### Solution
Il reste la seule force électrique :

$$\boxed{m_e\frac{d\vec{v_e}}{dt} = -e\vec{E}}$$

(poids $\sim 10^{-29}$ N négligeable ; force magnétique négligeable car $\|\vec{v_e}\|\ll c$ ; pas de collisions.)

### Q16
> [!INDICATION]
> Passer en représentation complexe ($\partial_t \to j\omega$) dans l'équation du mouvement pour obtenir $\vec{v_e}$ en fonction de $\vec{E}$. La densité de courant est $\vec{j} = -ne\vec{v_e}$ (ions immobiles) : en déduire $\sigma$ définie par $\vec{j}=\sigma\vec{E}$.

#### Solution
$$j\omega m_e\vec{v_e} = -e\vec{E}$$

$$\boxed{\vec{v_e} = \frac{je}{m_e\omega}\vec{E}}$$

$$\vec{j} = -ne\vec{v_e}$$

$$\boxed{\sigma = -j\frac{ne^2}{m_e\omega}}$$

> [!PIEGE]
> $\sigma$ est purement imaginaire négative : le courant est en quadrature arrière avec le champ (mouvement oscillant sans dissipation, plasma non collisionnel).

### Q17
> [!INDICATION]
> L'onde plane $\vec{E}(x,t)$ selon $\vec{u_y}$ a une divergence nulle : $\rho=0$. Combiner $\mathrm{rot}\,\mathrm{rot}\,\vec{E} = \mathrm{grad}(\mathrm{div}\,\vec{E})-\Delta\vec{E}$ et Maxwell-Ampère pour obtenir l'équation de propagation de $\vec{E}$ avec $\vec{j}=\sigma\vec{E}$. Passer en complexe et identifier $k^2$.

#### Solution
$$\rho = \varepsilon_0\,\mathrm{div}\,\vec{E}$$

$$\boxed{\rho = 0}$$

$$\Delta\vec{E} = \mu_0\frac{\partial\vec{j}}{\partial t} + \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

En complexe ($\Delta\to -k^2$, $\partial_t\to j\omega$, $\vec{j}=\sigma\vec{E}$) :

$$-k^2 = j\omega\mu_0\sigma - \mu_0\varepsilon_0\omega^2$$

avec $\sigma = -j\,ne^2/(m_e\omega)$ et $c^2 = 1/(\mu_0\varepsilon_0)$ :

$$\omega_p^2 = \frac{ne^2}{\varepsilon_0 m_e}$$

$$\boxed{k^2c^2 = \omega^2 - \omega_p^2}$$

### Q18
> [!INDICATION]
> La propagation d'une onde plane progressive exige $k$ réel. Discuter selon le signe de $\omega^2-\omega_p^2$. Que devient l'onde si $k$ est imaginaire ?

#### Solution
Propagation ssi :

$$\boxed{\omega > \omega_p}$$

Si $\omega < \omega_p$, $k = \pm j|k|$ : l'onde est **évanescente** (amplitude en $e^{-|k|x}$), elle ne se propage pas et ne transporte pas d'énergie.

### Q19
> [!INDICATION]
> Écrire l'équation du mouvement avec seulement $\vec{B_0}=B_0\vec{u_z}$. Projeter dans le plan perpendiculaire, poser $\omega_c = eB_0/m_e$, montrer que chaque composante vérifie une équation d'oscillateur harmonique. Le rayon dépend de la vitesse, pas la période.

#### Solution
$$\boxed{m_e\frac{d\vec{v}}{dt} = -e\vec{v}\wedge\vec{B_0}}$$

Dans le plan $(x,y)$ : $\dot v_x = -\omega_c v_y$, $\dot v_y = \omega_c v_x$, donc $\ddot v_x = -\omega_c^2 v_x$ : mouvement **circulaire uniforme** de pulsation

$$\boxed{\omega_c = \frac{eB_0}{m_e}}$$

de rayon $r = v_\perp/\omega_c$ et de période $T = 2\pi/\omega_c$ **indépendante de la vitesse**.

Application numérique ($B_0 = 0{,}20$ T) :

$$\omega_c = \frac{1{,}60\cdot 10^{-19}\times 0{,}20}{9{,}11\cdot 10^{-31}}$$

$$\boxed{\omega_c = 3{,}51\cdot 10^{10}\ \text{rad}\cdot\text{s}^{-1}}$$

($T = 1{,}79\cdot 10^{-10}$ s.)

### Q20
> [!INDICATION]
> Si $\omega\approx\omega_c$ et si $\vec{E}$ tourne dans le plan perpendiculaire dans le même sens que l'électron, la force $-e\vec{E}$ est (quasi) tangente à la trajectoire à chaque instant : elle travaille positivement à chaque tour. La norme de $\vec{v}$ augmente.

#### Solution
C'est la **résonance cyclotron** : le champ micro-onde tournant à $\omega\approx\omega_c$ accélère les électrons à chaque révolution, augmentant continûment $\|\vec{v_e}\|$ — ce qui permet d'entretenir l'ionisation du xénon par des électrons de plus en plus énergétiques (voie b).

### Q21
> [!INDICATION]
> La propagation exige $\omega > \omega_p$, donc $n < \varepsilon_0 m_e\omega^2/e^2$. Avec $\omega=\omega_c=eB_0/m_e$, simplifier : $n_{max} = \varepsilon_0 B_0^2/m_e$. Application numérique.

#### Solution
$$n_{max} = \frac{\varepsilon_0 m_e\omega_c^2}{e^2}$$

$$\boxed{n_{max} = \frac{\varepsilon_0 B_0^2}{m_e}}$$

$$n_{max} = \frac{8{,}85\cdot 10^{-12}\times 0{,}20^2}{9{,}11\cdot 10^{-31}}$$

$$\boxed{n_{max} = 3{,}89\cdot 10^{17}\ \text{m}^{-3}}$$

### Q22
> [!INDICATION]
> Énergie d'un photon micro-onde à $\omega=\omega_c$ : $E = hf = \hbar\omega_c$. Convertir en eV ($1\ \text{eV} = 1{,}60\cdot 10^{-19}$ J) et comparer à 12,0 eV.

#### Solution
$f = \omega_c/2\pi = 5{,}59$ GHz ;

$$E_{photon} = \hbar\omega_c$$

$$E_{photon} = 3{,}70\cdot 10^{-24}\ \text{J}$$

$$\boxed{E_{photon} = 2{,}31\cdot 10^{-5}\ \text{eV}}$$

C'est $\approx 5\cdot 10^5$ fois moins que l'énergie de première ionisation du xénon (12,0 eV) : **non**, la photo-ionisation (voie c) est négligeable dans cette configuration.

#### Compléments de cours — Partie III.A (ondes dans un plasma, cyclotron)

**Plasma non collisionnel.** Équation du mouvement $m_e\frac{d\vec{v_e}}{dt} = -e\vec{E}$ (poids et force magnétique négligeables), d'où $\vec{v_e} = \frac{je}{m_e\omega}\vec{E}$ et $\vec{j} = \sigma\vec{E}$ avec $\sigma = -j\frac{ne^2}{m_e\omega}$ (imaginaire pur : pas de dissipation). L'équation de dispersion $k^2c^2 = \omega^2-\omega_p^2$ avec $\omega_p^2 = \frac{ne^2}{\varepsilon_0 m_e}$ montre qu'un plasma est un milieu passe-haut en fréquence : au-dessous de $\omega_p$, l'onde est évanescente (écrantage).

**Mouvement cyclotron.** Dans $\vec{B_0}$ uniforme, la charge décrit un cercle à la pulsation $\omega_c = \frac{|q|B_0}{m}$, de période indépendante de la vitesse (propriété utilisée en spectrométrie de masse). Une onde électromagnétique tournant à $\omega\approx\omega_c$ dans le bon sens accélère la charge à chaque tour : c'est le chauffage par résonance cyclotron, exploité ici pour entretenir l'ionisation. La densité maximale de plasma supportant la propagation à $\omega_c$ vaut $n_{max} = \frac{\varepsilon_0 B_0^2}{m_e}$.

## Partie III.B — Moteur plasma micro-ondes : poussée

Les ions $\mathrm{Xe}^+$ (masse $\mu$, charge $e$), créés dans le plasma, sont accélérés par la grille accélératrice soumise à la tension $V_a$. **Rappels de cours** : théorème de l'énergie cinétique $qU = \frac{1}{2}mv^2 - \frac{1}{2}mv_0^2$ ; poussée d'un jet $F = D_m v_{éjection}$ ; loi de Child-Langmuir (admise) $j = \frac{4\varepsilon_0}{9}\sqrt{\frac{2e}{\mu}}\frac{V_a^{3/2}}{d^2}$.

### Q23
> [!INDICATION]
> Le débit de masse $D_m$ correspond à $D_m/\mu$ ions par seconde ; chaque ion porte la charge $e$. L'intensité est le débit de charge.

#### Solution
$$\boxed{I = \frac{eD_m}{\mu}}$$

avec $\mu \approx M/N_A$ (masse d'un ion $\mathrm{Xe}^+$).

### Q24
> [!INDICATION]
> Théorème de l'énergie cinétique pour un ion passant de 0 à $v$ sous la tension $V_a$ : $\frac{1}{2}\mu v^2 = eV_a$. La poussée est $F = D_m v$ ; éliminer $D_m$ avec Q23.

#### Solution
$$\frac{1}{2}\mu v^2 = eV_a$$

$$\boxed{v = \sqrt{\frac{2eV_a}{\mu}}}$$

$$F = D_m v$$

$$F = \frac{\mu I}{e}\,v$$

$$\boxed{F = I\sqrt{\frac{2\mu V_a}{e}}}$$

> [!METHODE]
> On reconnaît $F = I\sqrt{2\mu V_a/e}$ : à courant ionique fixé, la poussée croît avec $\sqrt{V_a}$ — mais la puissance électrique $I V_a$ croît, elle, linéairement.

### Q25
> [!INDICATION]
> Le courant total est $I = jS$ avec $S = N\pi D^2/4$. Multiplier la loi de Child-Langmuir par $S\sqrt{2\mu V_a/e}$ (Q24) : les racines $\sqrt{2e/\mu}$ et $\sqrt{2\mu/e}$ se simplifient en 2. Résultat en $V_a^2$.

#### Solution
$$F = jS\sqrt{\frac{2\mu V_a}{e}}$$

$$F = \frac{8\varepsilon_0}{9}\frac{V_a^2}{d^2}S$$

$$\boxed{F = \frac{2\pi\varepsilon_0 N D^2 V_a^2}{9d^2}}$$

### Q26
> [!INDICATION]
> Ordre des calculs : masse ionique $\mu = M/N_A$ ; vitesse $v = \sqrt{2eV_a/\mu}$ ; poussée via Q25. Pour la masse consommée : calculer $j$, puis $I = jN\pi D^2/4$, puis $D_m = \mu I/e$, puis multiplier par 90×86400 s. Puissance cinétique : $\frac{1}{2}D_m v^2$ (qui vaut aussi $IV_a$).

#### Solution
$\mu = \dfrac{0{,}131}{6{,}02\cdot 10^{23}} = 2{,}18\cdot 10^{-25}$ kg ;

$$v = \sqrt{\frac{2\times 1{,}60\cdot 10^{-19}\times 700}{2{,}18\cdot 10^{-25}}}$$

$$\boxed{v = 3{,}21\cdot 10^{4}\ \text{m}\cdot\text{s}^{-1}}$$

$$F = \frac{2\pi\times 8{,}85\cdot 10^{-12}\times 2{,}20\cdot 10^{3}\times (2{,}00\cdot 10^{-3})^2\times 700^2}{9\times(2{,}50\cdot 10^{-3})^2}$$

$$\boxed{F = 4{,}26\cdot 10^{-3}\ \text{N}}$$

$j = 14{,}1\ \mathrm{A\cdot m^{-2}}$, $S = 6{,}91\cdot 10^{-3}\ \mathrm{m^2}$, $I = 9{,}77\cdot 10^{-2}$ A, $D_m = \mu I/e = 1{,}33\cdot 10^{-7}\ \mathrm{kg\cdot s^{-1}}$ :

$$m_{Xe}(90\ \text{j}) = D_m\times 90\times 86400$$

$$\boxed{m_{Xe}(90\ \text{j}) = 1{,}03\ \text{kg}}$$

$$P_{cin} = \frac{1}{2}D_m v^2$$

$$P_{cin} = I V_a$$

$$\boxed{P_{cin} = 68{,}4\ \text{W}}$$

> [!PIEGE]
> Toutes les longueurs en mètres ($d = 2{,}50\cdot 10^{-3}$ m, $D = 2{,}00\cdot 10^{-3}$ m) ; 90 jours $= 90\times 86400 = 7{,}78\cdot 10^{6}$ s.

### Q27
> [!INDICATION]
> Penser conservation de la charge : sans neutralisation, que devient la charge du vaisseau ? Quel champ électrique se crée ? Que devient alors le jet d'ions ?

#### Solution
Sans électrons de neutralisation, le vaisseau émettrait un courant de charges positives et se chargerait négativement ; le champ électrique créé rappellerait les ions vers le vaisseau, annulant la poussée, et un vaisseau chargé subirait des arcs et perturbations. **Il faut émettre autant d'électrons que d'ions** pour garder le jet globalement neutre.

#### Compléments de cours — Partie III.B (poussée ionique)

**Poussée d'un moteur ionique.** $F = D_m v$ avec $v = \sqrt{2eV_a/\mu}$ et $D_m = \mu I/e$, d'où $F = I\sqrt{2\mu V_a/e}$ : poussée faible (quelques mN) mais impulsion spécifique énorme ($I_s = v/g \approx 3270$ s ici), d'où une consommation de carburant très faible (1,03 kg de Xe en 90 jours). La loi de Child-Langmuir relie la densité de courant à $V_a^{3/2}/d^2$ : c'est elle qui fixe $F$ en fonction de la géométrie de la grille, $F = \frac{2\pi\varepsilon_0 N D^2 V_a^2}{9d^2}$. La neutralisation du jet par un canon à électrons est indispensable (conservation de la charge du vaisseau).

## Partie IV — Application du moteur ionique au maintien d'un satellite en orbite basse

Un satellite de masse $m_s$ en orbite circulaire basse ($h = 300$ km) est freiné par les hautes couches de l'atmosphère. **Rappels de cours** : en orbite circulaire de rayon $r$, $E_c = \frac{GM_tm_s}{2r}$ et $E_m = -\frac{GM_tm_s}{2r}$ (théorème du viriel : $E_p = -2E_c$) ; période $T = 2\pi\sqrt{r^3/(GM_t)}$ ; vitesse $v = \sqrt{GM_t/r}$ ; $GM_t = gR_t^2$.

### Q28
> [!INDICATION]
> Exprimer $E_c$ et $E_m$ en fonction de $GM_t$, $m_s$, $r$ ; en déduire $E_c = -E_m$. Le frottement fait diminuer $E_m$ : que devient $E_c$, donc $v$ ?

#### Solution
$$E_c = \frac{GM_tm_s}{2r}$$

$$E_m = -\frac{GM_tm_s}{2r}$$

$$\boxed{E_c = -E_m}$$

Le frottement diminue $E_m$ (plus négative), donc $E_c = -E_m$ **augmente** : la vitesse $v = \sqrt{2E_c/m_s}$ augmente. Le satellite accélère en perdant de l'altitude — paradoxe classique du freinage orbital.

> [!PIEGE]
> Ne pas écrire « frottement = ralentissement » : la force de frottement diminue l'énergie mécanique, et en orbite circulaire la vitesse croît quand le rayon diminue ($v = \sqrt{GM/r}$).

### Q29
> [!INDICATION]
> Linéariser $E_m(r) = -GM_tm_s/(2r)$ : $\Delta E_m \approx \frac{dE_m}{dr}\Delta r$ avec $\Delta r = -\Delta h$. Utiliser $GM_t = gR_t^2$ et $r = R_t + h = 6{,}67\cdot 10^6$ m.

#### Solution
$$\boxed{\Delta E_m = -\frac{GM_t m_s\,\Delta h}{2r^2}}$$

$$\Delta E_m = -\frac{9{,}81\times(6{,}37\cdot 10^{6})^2\times 250\times 20}{2\times(6{,}67\cdot 10^{6})^2}$$

$$\boxed{\Delta E_m = -2{,}24\cdot 10^{4}\ \text{J}}$$

par révolution (perte d'énergie à chaque tour).

### Q30
> [!INDICATION]
> Le moteur doit fournir à chaque tour le travail $|\Delta E_m|$ sur la circonférence $2\pi r$ : poussée minimale $F_{min} = |\Delta E_m|/(2\pi r)$. Comparer à $F = 4{,}26\cdot 10^{-3}$ N (Q26). Contrôle possible par les puissances : $P_{frot} = |\Delta E_m|/T$ avec $T = 2\pi\sqrt{r^3/(gR_t^2)}$, contre $P = Fv$ avec $v = \sqrt{gR_t^2/r}$.

#### Solution
$$F_{min} = \frac{2{,}24\cdot 10^{4}}{2\pi\times 6{,}67\cdot 10^{6}}$$

$$F_{min} = 5{,}34\cdot 10^{-4}\ \text{N}$$

$$\boxed{F_{min} = 0{,}534\ \text{mN}}$$

Le moteur fournit $4{,}26$ mN, soit $\approx 8$ fois plus :

$$\boxed{\text{Oui, le moteur ionique permet de maintenir l'altitude du satellite.}}$$

Contrôle par les puissances : $T = 5{,}42\cdot 10^{3}$ s, $v = 7{,}73\cdot 10^{3}\ \text{m/s}$ ; $P_{frot} = 2{,}24\cdot 10^{4}/5{,}42\cdot 10^{3} = 4{,}12$ W contre $P_{dispo} = 4{,}26\cdot 10^{-3}\times 7{,}73\cdot 10^{3} = 32{,}9$ W.

## Bilan

**Méthodes à retenir** :

- Système à masse variable : écrire $\vec{p}$ de l'ensemble {fusée + gaz} à $t$ et $t+dt$ → $m\,dv/dt = D_m u - mg$ ; poussée $F = D_m u$ ; $I_s = u/g$ ; Tsiolkovski $\Delta V = u\ln(m_i/m_f)$ (Q1–Q6). Le staging ne gagne que la structure larguée (Q7) ; carburant $m_c = m_u(e^{\Delta V/u}-1)$ (Q8).
- Bilan de puissance en propulsion : rendement $\eta = \frac{2x}{1+x^2}$, $x=v/u$, maximal = 1 pour $v=u$ (Q9–Q11).
- Premier principe en écoulement permanent : $w'+q = \Delta h$ ; tuyère adiabatique de gaz parfait : $v_{max} = \sqrt{2\gamma RT_c/((\gamma-1)M)}$ (Q12–Q13) ; H2/O2 à 3000 K (H2O, $M=18$ g/mol) : $v_{max} = 3{,}11$ km/s, $I_s = 317$ s (Q14).
- Onde dans un plasma non collisionnel : $\sigma = -j\,ne^2/(m_e\omega)$, $k^2c^2 = \omega^2-\omega_p^2$, propagation ssi $\omega>\omega_p$ (Q15–Q18) ; cyclotron $\omega_c = eB_0/m_e = 3{,}51\cdot 10^{10}\ \text{rad/s}$, résonance à $\omega\approx\omega_c$ (Q19–Q20), $n_{max} = \varepsilon_0B_0^2/m_e = 3{,}89\cdot 10^{17}\ \text{m}^{-3}$ (Q21), photons micro-ondes insuffisants pour photo-ioniser Xe (Q22).
- Poussée ionique : $F = I\sqrt{2\mu V_a/e} = \frac{2\pi\varepsilon_0ND^2V_a^2}{9d^2} = 4{,}26$ mN, $v = 3{,}21\cdot 10^{4}$ m/s, 1,03 kg de Xe en 90 j, 68,4 W (Q23–Q26) ; neutralisation du jet indispensable (Q27).
- Orbite basse : $E_c = -E_m$ (le freinage accélère), $\Delta E_m = -GM_tm_s\Delta h/(2r^2) = -2{,}24\cdot 10^{4}$ J/tour, poussée requise 0,534 mN ≪ 4,26 mN → maintien assuré (Q28–Q30).

**Pré-requis à revoir** : PFD et systèmes ouverts, premier principe des écoulements permanents (enthalpie), équations de Maxwell et ondes planes, mouvement d'une charge dans un champ magnétique, gravitation képlérienne et théorème du viriel.

**Questions classiques transposables** : Q2 (équation de la fusée), Q6–Q8 (Tsiolkovski et étages), Q10–Q11 (rendement propulsif), Q13 (tuyère adiabatique), Q16–Q18 (plasma et pulsation plasma), Q19–Q21 (cyclotron et densité critique), Q24–Q26 (poussée ionique et Child-Langmuir), Q28–Q30 (orbite et frottement).

**Limites** : figures 1 et 2 illisibles dans la source texte, mais aucune question n'en dépend graphiquement ; toutes les applications numériques ont été refaites à 3 chiffres significatifs (valeurs du brut).
