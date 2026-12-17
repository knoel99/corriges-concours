# Centrale-Supélec MP — Physique-chimie 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique-chimie 2 du concours Centrale-Supélec, filière MP, session 2018 (4 h, **calculatrices autorisées**), intitulée « Géophysique de la planète Terre ». Le sujet comporte **cinq parties et 48 questions**, largement indépendantes les unes des autres.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q9)** : théorème de Gauss gravitationnel et analogie électrostatique, champ d'une boule homogène, développement limité en $z/R_T$, gradient vertical et unité gal, référentiel terrestre non galiléen (force d'inertie d'entraînement) ;
- **Partie II (Q10–Q14)** : pendule simple ($T = 2\pi\sqrt{l/g}$), incertitude relative, ressort vertical et allongement, principe du ressort de longueur au repos nulle ;
- **Partie III (Q15–Q27)** : gravimètre à fléau de LaCoste et Romberg — énergie potentielle, couple $\Gamma = -\partial E_p/\partial\theta$, montage astate, inclinaison $\varphi$, oscillateur harmonique forcé, sensibilité angulaire ;
- **Partie IV (Q28–Q37)** : anomalie gravimétrique d'une sphère enterrée (superposition, contraste $\Delta\mu$), largeur à mi-hauteur, profondeur et rayon, dissimulation d'une masse d'or ;
- **Partie V (Q38–Q48)** : loi d'Ohm locale, électrode ponctuelle dans un demi-espace, dipôle d'électrodes, facteur géométrique, configuration de Wenner, sondage à deux terrains et abaque CH1.

**Difficulté et gestion du temps** : 4 h pour 48 questions, soit 5 minutes par question en moyenne. Les questions de cours ou d'application directe (Q1, Q2, Q4, Q6, Q10, Q12, Q16, Q17, Q28, Q31, Q38, Q40, Q41, Q43, Q44) rapportent vite des points et ne doivent pas être manquées. Les questions « à initiative » (barre en marge : Q15, Q21, Q26, Q33, Q35, Q37, Q46) demandent un schéma ou une démarche explicitée : les préparer au brouillon. Les lectures graphiques (figures 8, 16, 18, 19) coûtent du temps : ne pas s'y attarder.

**Limite de la source** : extraction texte du sujet ; les 19 figures sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir la revue).

## I.A — Champ gravitationnel créé par la Terre

**Rappel de cours** : en gravitation comme en électrostatique, le théorème de Gauss relie le flux du champ à la « charge » intérieure ; la seule différence de signe vient du caractère uniquement attractif de la gravitation ($-4\pi G$ au lieu de $+1/\varepsilon_0$). Pour une distribution à symétrie sphérique, le champ en $r$ ne dépend que de la masse contenue dans la sphère de rayon $r$.

### Q1
> [!INDICATION]
> Mettre en parallèle les deux théories : quelle grandeur joue le rôle de la charge ? Quelle constante joue le rôle de $1/(4\pi\varepsilon_0)$, et avec quel signe ?

> [!INDICATION]
> Écrire le théorème de Gauss sous forme de flux à travers une surface fermée, en faisant apparaître la masse intérieure.

#### Solution
Analogie formelle : la masse joue le rôle de la charge (toujours positive), $\vec{G}$ celui de $\vec{E}$, et $-G$ celui de $1/(4\pi\varepsilon_0)$ (signe $-$ car la gravitation est uniquement attractive) ; la force sur un corps de masse $m$ s'écrit $\vec{F} = m\vec{G}$, comme $\vec{F} = q\vec{E}$.

Théorème de Gauss gravitationnel :

$$\boxed{\oiint_{S} \vec{G}\cdot d\vec{S} = -4\pi G\, M_{\text{int}}}$$

> [!METHODE]
> Dès qu'une distribution de masse a une symétrie sphérique (ou cylindrique/plane), penser Gauss : le flux ne dépend que de la masse intérieure à la surface de Gauss choisie.

### Q2
> [!INDICATION]
> Invoquer la symétrie sphérique pour la forme du champ, choisir une sphère de Gauss de rayon $r = R_T + z$, calculer le flux.

#### Solution
$\vec{G} = G_r(r)\,\vec{e}_r$ ; le flux à travers la sphère de rayon $r > R_T$ vaut $4\pi r^2 G_r = -4\pi G M_T$ :

$$\boxed{\vec{G}_T(z) = -\frac{G M_T}{(R_T+z)^2}\,\vec{e}_r = -\frac{G M_T}{(R_T+z)^2}\,\vec{e}_z}$$

## I.B — Variation du champ gravitationnel avec l'altitude

**Rappel de cours** : pour $z \ll R_T$, on linéarise $(1+z/R_T)^{-2}$ ; la variation relative de g vaut alors $2z/R_T$. Le gradient vertical $dg/dz$ est le coefficient de la correction d'altitude dite « free-air » en gravimétrie (≈ 0,3 mgal par mètre), et physiquement le gradient de marée.

### Q3
> [!INDICATION]
> Partir de l'expression exacte de Q2 et faire un développement limité de $(1+z/R_T)^{-2}$ à l'ordre 1 en $z/R_T$.

#### Solution

$$\mathcal{G}_T(z) = \frac{G M_T}{R_T^2}\left(1+\frac{z}{R_T}\right)^{-2}$$

avec $(1+u)^{-2} \approx 1-2u$ pour $u \ll 1$ :

$$\boxed{\mathcal{G}_T(z) \approx \frac{G M_T}{R_T^2}\left(1 - 2\frac{z}{R_T}\right)}$$

### Q4
> [!INDICATION]
> Écrire la variation relative déduite de Q3, puis résoudre $2z/R_T = 1\,\%$.

#### Solution

$$\frac{|\Delta\mathcal{G}_T|}{\mathcal{G}_T} \approx 2\frac{z}{R_T}$$

$$z = \frac{0{,}01}{2}\,R_T = 0{,}005\times 6{,}37\times10^{6}\ \text{m}$$

$$\boxed{z \approx 3{,}2\times 10^{4}\ \text{m} \approx 32\ \text{km}}$$

### Q5
> [!INDICATION]
> Dériver l'expression exacte de Q2 par rapport à $z$ et évaluer en $z \approx 0$. Interpréter : que vaut cette dérivée pour deux points voisins séparés verticalement ?

#### Solution

$$\frac{d\mathcal{G}_T}{dz} = -\frac{2 G M_T}{(R_T+z)^3} \approx -\frac{2 G M_T}{R_T^3}$$

$$\boxed{\frac{d\mathcal{G}_T}{dz} \approx -\frac{2 g_0}{R_T} \quad\text{avec}\quad g_0 = \frac{G M_T}{R_T^2}}$$

Signification physique : variation de l'attraction par mètre d'altitude (correction free-air) ; c'est aussi le gradient de marée, différence d'attraction entre deux points voisins séparés verticalement.

### Q6
> [!INDICATION]
> Calculer $g_0 = GM_T/R_T^2$, puis le gradient ; convertir en gal (1 gal = 1 cm·s⁻²) puis en µgal·cm⁻¹.

> [!INDICATION]
> Conclure en comparant au µgal : à quelle variation d'altitude correspond 1 µgal ?

#### Solution
$g_0 \approx 9{,}81\ \text{m}\cdot\text{s}^{-2}$, donc :

$$\left|\frac{d\mathcal{G}_T}{dz}\right| = \frac{2\times 9{,}81}{6{,}37\times10^{6}} \approx 3{,}08\times10^{-6}\ \text{s}^{-2}$$

1 µgal = 10⁻⁸ m·s⁻², d'où, par centimètre :

$$\boxed{\left|\frac{d\mathcal{G}_T}{dz}\right| \approx 3{,}1\ \mu\text{gal}\cdot\text{cm}^{-1}}$$

Commentaire : 1 cm d'altitude déplace g d'environ 3 µgal, plus que la sensibilité des gravimètres — d'où la correction free-air systématique ; réciproquement, 1 µgal correspond à ≈ 3 mm d'altitude.

> [!PIEGE]
> Ne pas confondre gal et m·s⁻² : 1 gal = 1 cm·s⁻² = 10⁻² m·s⁻², donc 1 mgal = 10⁻⁵ m·s⁻² et 1 µgal = 10⁻⁸ m·s⁻².

## I.C — Champ de pesanteur terrestre

**Rappel de cours** : dans le référentiel terrestre (non galiléen), le poids est la somme de la force de gravitation et des forces d'inertie ; ici seule compte la force d'inertie d'entraînement, due à la rotation uniforme de la Terre : $\vec{F}_{ie} = -m\vec{a}_e$ avec $\vec{a}_e$ centripète, dirigée vers l'axe de rotation.

### Q7
> [!INDICATION]
> Exprimer l'accélération d'entraînement du point M (cercle de rayon $R_T\cos\varphi$ autour de l'axe, vitesse angulaire $\omega$) et appliquer $\vec{F}_{ie} = -m\vec{a}_e$.

#### Solution
$\vec{a}_e = -\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$, donc :

$$\boxed{\vec{F}_{ie} = m\,\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}}$$

### Q8
> [!INDICATION]
> Écrire la définition du poids $\vec{P} = m\vec{g} = \vec{F}_{\text{grav}} + \vec{F}_{ie}$ et sommer les deux vecteurs ; pour le schéma, placer les deux termes au point M.

#### Solution

$$\vec{g} = -\frac{G M_T}{R_T^2}\,\vec{e}_r + \omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$$

Schéma : au point M, $-g_0\vec{e}_r$ pointe vers C ; $\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$ est perpendiculaire à l'axe de rotation, vers l'extérieur ; $\vec{g}$ est la somme, inclinée vers l'équateur par rapport à la direction radiale et plus faible que $g_0$.

### Q9
> [!INDICATION]
> À l'équateur, $\varphi = 0$ : comparer les deux termes (rapport $\omega^2 R_T/g_0$) avec $\omega = 2\pi/T_{\text{sidéral}}$, $T_{\text{sidéral}} = 86164$ s.

#### Solution

$$\frac{\omega^2 R_T}{g_0} = \frac{(7{,}292\times10^{-5})^2\times 6{,}37\times10^{6}}{9{,}81}$$

$$\boxed{\frac{\omega^2 R_T}{g_0} \approx 3{,}5\times10^{-3} \approx 0{,}35\ \% \quad(\approx 1/290)}$$

Commentaire : le terme d'inertie abaisse g d'environ 34 mgal à l'équateur, soit l'essentiel de la différence équateur–pôles (le reste vient du bourrelet équatorial).

#### Compléments de cours — Partie I (gravitation et pesanteur)

**Théorème de Gauss gravitationnel.** $\oiint_S \vec{G}\cdot d\vec{S} = -4\pi G M_{\text{int}}$ : le signe $-$ traduit le caractère attractif. Analogie complète avec l'électrostatique : masse ↔ charge, $\vec{G}$ ↔ $\vec{E}$, $-G$ ↔ $1/(4\pi\varepsilon_0)$, $\vec{F} = m\vec{G}$ ↔ $\vec{F} = q\vec{E}$ ; à symétrie sphérique, le champ en $r$ ne dépend que de la masse intérieure à la sphère de rayon $r$ (Q2 : $-GM_T/r^2\,\vec{e}_r$ pour $r > R_T$).

**Variation avec l'altitude.** Pour $z \ll R_T$, $(1+z/R_T)^{-2} \approx 1 - 2z/R_T$ (Q3) : variation relative $2z/R_T$, donc 1 % à ≈ 32 km (Q4). Le gradient vertical $dg/dz \approx -2g_0/R_T \approx -3{,}1\ \mu\text{gal}\cdot\text{cm}^{-1}$ (Q5–Q6) est le coefficient de la correction free-air (1 cm d'altitude ≈ 3 µgal) ; physiquement, c'est le gradient de marée.

**Champ de pesanteur dans le référentiel terrestre.** Le référentiel terrestre est non galiléen (rotation $\omega$ autour de l'axe des pôles) : $\vec{P} = m\vec{g} = \vec{F}_{\text{grav}} + \vec{F}_{ie}$ avec $\vec{F}_{ie} = m\omega^2 R_T\cos\varphi\ \vec{u}_{(\Delta)}$ (Q7–Q8). À l'équateur, ce terme vaut ≈ 0,35 % de g (Q9) — la latitude explique l'essentiel de la variation de g à la surface du globe, avec l'aplatissement de la Terre.

## II.A — Le pendule de Richter

**Rappel de cours** : pendule simple aux petits angles, $T = 2\pi\sqrt{l/g}$, d'où $g = 4\pi^2 l/T^2$ et, par différentiation logarithmique, $\Delta g/g = 2\Delta T/T$. Un pendule « qui bat la seconde » a une période de 2 s.

### Q10
> [!INDICATION]
> Écrire l'équation du pendule aux petits angles, en déduire la période, puis isoler g.

#### Solution
$\ddot{\theta} + (g/l)\theta = 0$, soit $T = 2\pi\sqrt{l/g}$ :

$$\boxed{g = \frac{4\pi^2 l}{T^2}}$$

### Q11
> [!INDICATION]
> « Bat la seconde » = période de 2 s à Paris. À Cayenne, le retard de 148 s/jour signifie que le pendule y oscille moins souvent en 86400 s réelles : en déduire la période à Cayenne, puis utiliser $g \propto 1/T^2$.

> [!INDICATION]
> Pour les raisons de la différence : penser latitude (terme d'inertie de la partie I.C) et forme de la Terre ; chiffrer l'effet des altitudes données avec $2z/R_T$.

#### Solution
$T_C = 2\times 86400/(86400-148) \approx 2{,}0034$ s, donc :

$$\frac{g_C}{g_P} = \left(\frac{86400-148}{86400}\right)^2 \approx 0{,}99657$$

$$\boxed{g_{\text{Cayenne}} \approx 9{,}78\ \text{m}\cdot\text{s}^{-2}}$$

La différence vient de la latitude (Cayenne ≈ 5° N, Paris ≈ 49° N) et de l'aplatissement de la Terre ; les altitudes (28–131 m et 0–105 m) ne jouent que sur $2z/R_T \approx 3\times10^{-5}$ (≈ 0,003 %), négligeable devant les 0,34 % observés.

### Q12
> [!INDICATION]
> Partir de $\Delta g/g = 2\Delta T/T$ avec $\Delta g = 1\ \mu\text{gal} = 10^{-8}\ \text{m}\cdot\text{s}^{-2}$ et $T = 2$ s.

#### Solution

$$\Delta T = \frac{T}{2}\,\frac{\Delta g}{g} = \frac{2}{2}\times\frac{10^{-8}}{9{,}81}$$

$$\boxed{\Delta T \approx 1\ \text{ns}}$$

La période de Richter aurait dû être mesurée à la nanoseconde — hors de portée d'une horloge de 1672.

#### Compléments de cours — Partie II (pendule et ressort)

**Pendule simple.** Petits angles : $\ddot{\theta} + (g/l)\theta = 0$, $T = 2\pi\sqrt{l/g}$, $g = 4\pi^2 l/T^2$ (Q10). Différentiation logarithmique : $\Delta g/g = 2\Delta T/T$ (Q12 : 1 µgal ↔ ΔT ≈ 1 ns pour T = 2 s). « Bat la seconde » = T = 2 s ; un retard de 148 s/jour à Cayenne donne $T_C = 2\times86400/86252$ et $g_C = g_P(T_P/T_C)^2 \approx 9{,}78\ \text{m}\cdot\text{s}^{-2}$ (Q11).

**Ressort vertical.** Équilibre $kl = mg$ ; $\Delta l = m\Delta g/k = l\,\Delta g/g$ (Q13 : ≈ 1 nm pour 10 µgal et $l \approx 0{,}1$ m — indétectable). Ressort de LaCoste : $s_0 = 0$, tension $ks$ proportionnelle à la longueur totale, ce qui permet le montage astate de la partie III (Q14).

## II.B — Le pendule vertical

**Rappel de cours** : équilibre d'un ressort, $k\,l = mg$ ; une variation de g se traduit par $\Delta l = m\Delta g/k = l\,\Delta g/g$. Le ressort de LaCoste a une longueur au repos nulle : sa tension est $k s$, proportionnelle à sa longueur totale.

### Q13
> [!INDICATION]
> Exprimer $\Delta l$ en fonction de l'allongement statique $l$ et de $\Delta g/g$ ; évaluer avec des valeurs usuelles de laboratoire (k ≈ 10 N/m, m ≈ 0,1 kg).

#### Solution
$\Delta l = l\,\Delta g/g$ ; avec $l \approx 0{,}1$ m et $\Delta g = 10^{-7}\ \text{m}\cdot\text{s}^{-2}$ :

$$\boxed{\Delta l \approx 10^{-9}\ \text{m} \approx 1\ \text{nm}}$$

Indétectable à la règle (0,1 mm) : un ressort usuel ne voit pas 10 µgal.

### Q14
> [!INDICATION]
> Anticiper sur Q18–Q19 : avec $s_0 = 0$, quel terme du couple élastique permet d'annuler le couple de pesanteur pour tout angle (montage astate) ?

#### Solution
Avec $s_0 = 0$, la tension $ks$ produit un couple qui peut être rendu identique au couple de pesanteur pour **tout** $\theta$ : équilibre indifférent (astate), où une variation minime de g déplace fortement le fléau. Avec $s_0 \neq 0$, l'annulation n'est possible qu'à un angle particulier et la sensibilité reste faible.

> [!METHODE]
> « Longueur au repos nulle » = tension proportionnelle à la longueur totale : c'est ce qui rend le couple élastique géométriquement « ajustable » au couple de pesanteur.

## III — Gravimètre à fléau de LaCoste et Romberg

**Rappel de cours** : pour un solide en rotation autour d'un axe fixe, le couple résultant vaut $\Gamma = -\partial E_p/\partial\theta$ et le principe fondamental donne $J\ddot{\theta} = \Gamma$. L'équilibre est stable au minimum de $E_p$ ; un équilibre indifférent (potentiel constant) est dit astate et offre une sensibilité maximale. Loi des cosinus dans le triangle (ancrage du ressort, pivot, attache sur la tige).

### Q15
> [!INDICATION]
> Décrire la balance des couples (poids vs ressort) et le rôle du réglage de y ; puis dire pourquoi le ressort à longueur au repos nulle permet un réglage astate.

#### Solution
La masse $m$ au bout de la tige pivotante est retenue par le ressort : à l'équilibre, le couple du poids équilibre le couple du ressort. En réglant $y$ (position de l'ancrage), on amène le fléau à une position de référence, reliée à g. Le ressort à $s_0 = 0$ permet un réglage astate (couple nul pour tout $\theta$) qui amplifie les petites variations de g : sensibilité typique 1 µgal.

### Q16
> [!INDICATION]
> La masse est à la cote $-a\sin\theta$ ; écrire l'énergie potentielle de pesanteur et l'énergie élastique $\frac12 k(s-s_0)^2$.

#### Solution

$$\boxed{E_p(\theta) = -m g a\sin\theta + \frac{1}{2}k\,(s-s_0)^2}$$

### Q17
> [!INDICATION]
> Appliquer la loi des cosinus au triangle (O, ancrage S, attache B sur la tige) : l'angle en O vaut $\pi/2+\theta$.

#### Solution
$s^2 = y^2 + b^2 - 2yb\cos(\pi/2+\theta)$ :

$$\boxed{s = \sqrt{y^2 + b^2 + 2yb\sin\theta}}$$

### Q18
> [!INDICATION]
> Calculer $\Gamma = -\partial E_p/\partial\theta$ en dérivant $s$ par rapport à $\theta$ (dériver $s^2$ est plus simple).

> [!INDICATION]
> Mettre en facteur $\cos\theta$ et faire apparaître $s$ au dénominateur.

#### Solution
$\partial s/\partial\theta = yb\cos\theta/s$ :

$$\Gamma = mga\cos\theta - k(s-s_0)\frac{yb\cos\theta}{s}$$

$$\boxed{\Gamma = \left(mga - kyb + \frac{kyb\,s_0}{\sqrt{y^2+b^2+2yb\sin\theta}}\right)\cos\theta}$$

> [!PIEGE]
> Ne pas oublier que $s$ dépend de $\theta$ : c'est la dérivée de $s$ qui fait apparaître le facteur $\cos\theta$.

### Q19
> [!INDICATION]
> Poser $s_0 = 0$ dans le résultat de Q18 : que devient le couple ? À quelle condition sur $y$ s'annule-t-il pour tout $\theta$ ? En déduire g.

> [!INDICATION]
> Avec $s_0 \neq 0$, le terme restant dépend de $\theta$ par $1/s$ : que devient l'annulation ?

#### Solution
Si $s_0 = 0$ : $\Gamma = (mga - kyb)\cos\theta$, nul pour tout $\theta$ si $y = mga/(kb)$ :

$$\boxed{g = \frac{k\,b\,y}{m\,a}}$$

Un ressort classique ne convient pas : le terme $kyb\,s_0/s$ dépend de $\theta$, l'annulation n'a lieu qu'en des angles isolés et l'équilibre garde une raideur finie.

> [!METHODE]
> Montage astate : on règle un paramètre (ici $y$) pour annuler le couple pour tout angle ; la grandeur mesurée (ici $y$) est alors proportionnelle à g, avec une sensibilité maximale.

### Q20
> [!INDICATION]
> L'ancrage est incliné de $\varphi$ : l'angle en O devient $\pi/2+\theta-\varphi$. Donner $s$, puis $E'_p$ avec $s_0 = 0$ ($\frac12 k s^2$).

#### Solution

$$\boxed{s = \sqrt{y^2 + b^2 + 2yb\sin(\theta-\varphi)}}$$

$$\boxed{E'_p(\theta) = -mga\sin\theta + \frac{1}{2}k\left(y^2 + b^2 + 2yb\sin(\theta-\varphi)\right)}$$

### Q21
> [!INDICATION]
> Au réglage astate ($kyb = mga$) et $\varphi = 0$, que vaut $E_p$ ? Et avec $\varphi \neq 0$, que devient le profil de $E'_p$ (penser à la figure 6) ?

#### Solution
Pour $\varphi = 0$ et $kyb = mga$ : $E_p = \frac12 k(y^2+b^2)$, constante — équilibre indifférent, aucune position stable (figure 6 à gauche : courbe monotone, sans minimum). Pour $\varphi \neq 0$, $E'_p$ présente un **minimum** (figure 6 à droite) : équilibre stable en $\theta_0$, d'autant plus sensible à g que le minimum est plat (réglage proche de l'astatique). L'inclinaison rétablit la stabilité en gardant l'amplification.

### Q22
> [!INDICATION]
> Dériver $E'_p$ par rapport à $\theta$ : $\partial s/\partial\theta = yb\cos(\theta-\varphi)/s$, et avec $s_0 = 0$ le terme élastique vaut $-kyb\cos(\theta-\varphi)$.

> [!INDICATION]
> Développer $\cos(\theta-\varphi)$ pour retrouver la forme demandée.

#### Solution

$$\Gamma' = mga\cos\theta - kyb\cos(\theta-\varphi)$$

$$\boxed{\Gamma' = (mga - kyb\cos\varphi)\cos\theta - kyb\sin\varphi\sin\theta}$$

### Q23
> [!INDICATION]
> Linéariser le couple pour $\theta$ petit ($\cos\theta \approx 1$, $\sin\theta \approx \theta$) et écrire $J\ddot{\theta} = \Gamma'$.

#### Solution

$$\boxed{J\,\ddot{\theta} + kyb\sin\varphi\ \theta = mga - kyb\cos\varphi}$$

C'est l'équation d'un oscillateur harmonique forcé.

### Q24
> [!INDICATION]
> Identifier, dans l'équation de Q23, la pulsation propre $\omega_0$ (terme en $\theta$) et la position moyenne $\theta_0$ (valeur annulant le couple).

#### Solution

$$\boxed{\omega_0 = \sqrt{\frac{kyb\sin\varphi}{J}}}$$

$$\boxed{\theta_0 = \frac{mga - kyb\cos\varphi}{kyb\sin\varphi} = \frac{\dfrac{mga}{kyb}-\cos\varphi}{\sin\varphi}}$$

### Q25
> [!INDICATION]
> La condition « $\theta_0 = 0$ pour $g = g_0$ » fixe $kyb$ en fonction de $g_0$ ; l'affecter dans $\omega_0^2 = kyb\sin\varphi/J$ avec $J = ma^2$, puis résoudre en $\tan\varphi$ avec $\omega_0 = 2\pi/T$.

#### Solution
$kyb = mg_0a/\cos\varphi$, d'où $\omega_0^2 = mg_0a\tan\varphi/J = g_0\tan\varphi/a$ :

$$\tan\varphi = \frac{a\,\omega_0^2}{g_0} = \frac{0{,}01\times 0{,}0987}{10} = 9{,}87\times10^{-5}$$

$$\boxed{\varphi \approx 9{,}9\times10^{-5}\ \text{rad} \approx 5{,}7\times10^{-3}\ ° \approx 20''}$$

### Q26
> [!INDICATION]
> Reprendre l'expression de $\theta_0$ avec $g = g_0 + \Delta g$ et la condition de réglage de Q25 ($kyb\cos\varphi = mg_0a$) : le terme en $g_0$ se simplifie.

#### Solution

$$\theta'_0 = \frac{ma(g_0+\Delta g) - kyb\cos\varphi}{kyb\sin\varphi} = \frac{ma\,\Delta g}{mg_0a\tan\varphi}$$

$$\boxed{\theta'_0 = \frac{\Delta g}{g_0\tan\varphi}}$$

> [!METHODE]
> C'est le cœur du gravimètre : une variation relative $\Delta g/g_0$ se convertit en un angle $\theta'_0 = \Delta g/(g_0\tan\varphi)$, amplifié par le petit facteur $\tan\varphi$.

### Q27
> [!INDICATION]
> Appliquer la formule de Q26 avec $\Delta g = 10^{-7}\ \text{m}\cdot\text{s}^{-2}$ et $\tan\varphi \approx 9{,}87\times10^{-5}$ ; conclure sur la mesurabilité optique.

#### Solution

$$\theta'_0 = \frac{10^{-7}}{10\times 9{,}87\times10^{-5}} \approx 1{,}0\times10^{-4}\ \text{rad}$$

$$\boxed{\theta'_0 \approx 10^{-4}\ \text{rad} \approx 0{,}1\ \text{mrad} \approx 21''}$$

Commentaire : 0,1 mrad se lit au levier optique (miroir sur le fléau) — d'où la sensibilité de 1 µgal de l'appareil.

#### Compléments de cours — Partie III (énergie potentielle et oscillateur)

**Couple et énergie potentielle.** Pour un solide en rotation autour d'un axe fixe, $\Gamma = -\partial E_p/\partial\theta$ et $J\ddot{\theta} = \Gamma$. Les positions d'équilibre annulent $\Gamma$ ; elles sont stables aux minima de $E_p$, instables aux maxima, indifférentes sur les paliers (montage astate).

**Oscillateur harmonique forcé.** $J\ddot{\theta} + K\theta = C$ a pour pulsation propre $\omega_0 = \sqrt{K/J}$ et pour position moyenne $\theta_0 = C/K$ ; la solution est $\theta(t) = \theta_0 + A\cos(\omega_0 t) + B\sin(\omega_0 t)$.

**Amplification astate.** Au réglage $kyb = mga$ (et $\varphi = 0$), le potentiel est constant : toute variation $\Delta g$ crée un couple résiduel $ma\,\Delta g\cos\theta$, d'où une sensibilité infinie en statique. L'inclinaison $\varphi$ rend l'équilibre stable tout en gardant $\theta'_0 = \Delta g/(g_0\tan\varphi)$, très supérieur à $\Delta g/g_0$ car $\tan\varphi \ll 1$.

## IV — Applications de la gravimétrie

**Rappel de cours** : théorème de Gauss gravitationnel ; par superposition, une hétérogénéité de densité $\Delta\mu$ plongée dans un milieu $\mu_m$ produit la même anomalie que cette hétérogénéité « seule » dans le vide (le milieu uniforme ne produit que le champ de référence $g_0$). L'anomalie d'une sphère vue d'un point à distance $r$ de son centre, avec bras de levier vertical $h$, est dirigée vers le centre et vaut $GM h/r^3$ en composante verticale.

### Q28
> [!INDICATION]
> Appliquer Gauss à la sphère de rayon $r > R$ : masse $M = \frac43\pi R^3(\mu_m+\Delta\mu)$.

#### Solution

$$\boxed{\vec{g} = -\frac{4\pi G(\mu_m+\Delta\mu)R^3}{3r^2}\,\vec{e}_r}$$

### Q29
> [!INDICATION]
> Au point M de la surface, $r = \sqrt{x^2+h^2}$ ; projeter le champ (dirigé vers le centre) sur la verticale : facteur $h/r$.

#### Solution

$$\boxed{g_{Bz} = \frac{4\pi G(\mu_m+\Delta\mu)R^3}{3}\,\frac{h}{(x^2+h^2)^{3/2}}}$$

### Q30
> [!INDICATION]
> Décomposer le sol réel en « milieu uniforme $\mu_m$ partout » + « sphère de $\Delta\mu$ » ; identifier le champ du milieu uniforme à $g_0$.

#### Solution
$g_z = g_0 + g'_z$, où $g'_z$ est la composante verticale du champ d'une sphère de densité $\Delta\mu$ :

$$\boxed{\Delta g = g_z - g_0 = g'_z}$$

### Q31
> [!INDICATION]
>Assembler Q28–Q30 en remplaçant $\mu'$ par $\Delta\mu$.

#### Solution

$$\boxed{\Delta g = \frac{4\pi G\,\Delta\mu\,R^3}{3}\,\frac{h}{(x^2+h^2)^{3/2}}}$$

> [!METHODE]
> Anomalie d'une sphère = cloche en $(x^2+h^2)^{-3/2}$, de maximum $4\pi G\Delta\mu R^3/(3h^2)$ en $x=0$ et de largeur ∝ $h$ : la profondeur fixe la largeur, l'amplitude fixe $R^3/h^2$.

### Q32
> [!INDICATION]
> À partir de la formule de Q31, comparer maxima ($\propto 1/h^2$) et largeurs ($\propto h$) pour $h_1$ et $h_2 > h_1$.

#### Solution
Deux cloches centrées en 0 : celle de $h_2$ est plus basse (max ∝ 1/h²) et plus large (largeur ∝ h), aplatie et étalée sous celle de $h_1$.

### Q33
> [!INDICATION]
> Poser $\Delta g(x_{1/2}) = \Delta g_{\max}/2$ et résoudre en $x_{1/2}$ ; en déduire le lien $h \leftrightarrow x_{1/2}$ et le maximum.

#### Solution
$x_{1/2}^2 + h^2 = 2^{2/3}h^2$, donc :

$$x_{1/2} = h\sqrt{2^{2/3}-1} \approx 0{,}766\,h$$

$$\boxed{h \approx 1{,}31\,x_{1/2} \qquad \Delta g_{\max} = \frac{4\pi G\,\Delta\mu\,R^3}{3h^2}}$$

### Q34
> [!INDICATION]
> Sur la figure 8, lire le maximum (axe des ordonnées) et la demi-largeur à mi-hauteur ; appliquer Q33 : $h$ puis $R$ via $\Delta g_{\max}$.

> [!INDICATION]
> Convertir les mgal en m·s⁻² (1 mgal = 10⁻⁵ m·s⁻²) avant le calcul de $R^3 = 3h^2\Delta g_{\max}/(4\pi G\Delta\mu)$.

#### Solution
Lectures graphiques : $\Delta g_{\max} \approx 0{,}25$ mgal $= 2{,}5\times10^{-6}\ \text{m}\cdot\text{s}^{-2}$, $x_{1/2} \approx 150$ m. Alors :

$$h \approx \frac{150}{0{,}766} \approx 2{,}0\times10^{2}\ \text{m}$$

$$R^3 = \frac{3h^2\,\Delta g_{\max}}{4\pi G\,\Delta\mu} \approx 3{,}6\times10^{5}\ \text{m}^3$$

$$\boxed{h \approx 200\ \text{m} \qquad R \approx 70\ \text{m}}$$

(valeurs arrondies, lectures graphiques).

### Q35
> [!INDICATION]
> Relire la formule de Q31 : de quoi dépend l'anomalie ? Comment annuler $\Delta g$ en tout point ?

#### Solution
L'anomalie ne dépend que du contraste $\Delta\mu$. Il faut $\Delta\mu = 0$ : densité moyenne du contenu de la grotte égale à celle de la roche encaissante (remplissage compensateur), ou compensation par une anomalie négative égale (cavité vide équivalente) — alors $\Delta g = 0$ partout, l'or est indétectable.

### Q36
> [!INDICATION]
> Condition $\Delta\mu = 0$ avec un contenu « or + vide » : $\rho_{\text{or}}V_{\text{or}} = \mu V_{\text{grotte}}$, donc $M_{\text{or}} = \mu\,\frac43\pi R^3$. Prendre le calcaire de la figure 9 ($\mu = 2000\ \text{kg}\cdot\text{m}^{-3}$).

#### Solution

$$\boxed{M_{\text{or}} = \mu\,\frac{4}{3}\pi R^3 = 2000\times\frac{4}{3}\pi\times 1^3 \approx 8{,}4\times10^{3}\ \text{kg} \approx 8{,}4\ \text{t}}$$

(L'or occupe ≈ 43 % du volume de la grotte ; avec du grès à 2400 kg·m⁻³ : ≈ 10 t.)

### Q37
> [!INDICATION]
> Superposer les anomalies des deux grottes (formule de Q31 appliquée en $x-x_1$ et $x-x_2$) ; s'aider de la figure 10 (corps étendu → anomalie large, en plateau) pour l'allure selon l'écartement.

#### Solution

$$\Delta g(x) = \frac{4\pi G\Delta\mu R^3}{3}\left(\frac{h}{((x-x_1)^2+h^2)^{3/2}} + \frac{h}{((x-x_2)^2+h^2)^{3/2}}\right)$$

Allure : deux cloches distinctes si $d = |x_2-x_1| \gg h$ ; une seule cloche élargie, à sommet aplati, si $d \lesssim h$ (cf. figure 10). L'interface plane calcaire/grès ne produit pas d'anomalie. (Géométrie exacte de la figure 9 non lisible en texte : allure donnée pour les deux régimes.)

#### Compléments de cours — Partie IV (anomalie gravimétrique d'un corps enterré)

**Superposition et contraste.** Un corps de densité $\mu' = \mu_m + \Delta\mu$ plongé dans un milieu $\mu_m$ produit, à la surface, la même anomalie que s'il était seul dans le vide avec la densité $\Delta\mu$ (Q30) : seule compte la différence de densité avec l'encaissant. C'est pourquoi une cavité vide ($\Delta\mu < 0$) et un minerai dense ($\Delta\mu > 0$) donnent des cloches de signes opposés.

**Anomalie d'une sphère.** $\Delta g(x) = \frac{4\pi G\Delta\mu R^3}{3}\frac{h}{(x^2+h^2)^{3/2}}$ (Q31) : cloche centrée au-dessus de la sphère, de maximum $\Delta g_{\max} = 4\pi G\Delta\mu R^3/(3h^2)$ et de demi-largeur à mi-hauteur $x_{1/2} = h\sqrt{2^{2/3}-1} \approx 0{,}766\,h$ (Q33) — la largeur donne la profondeur, l'amplitude donne $R^3/h^2$ ; deux mesures (largeur + amplitude) donnent $h$ et $R$ (Q34).

**Dissimulation.** Toute anomalie de masse est indétectable si $\Delta\mu = 0$ (Q35) : la masse maximale cachable dans une cavité sphérique de rayon $R$ est la masse de roche de même volume, $M = \mu_m\frac43\pi R^3$ (Q36).

## V.A — Sol homogène

**Rappel de cours** : loi d'Ohm locale $\vec{j} = \sigma\vec{E} = \vec{E}/\rho$ ; résistance d'un conducteur cylindrique $R = \rho L/A$ ; en régime stationnaire, $\text{div}\,\vec{j} = 0$ hors des sources, d'où par symétrie la loi en $1/r^2$ d'une source ponctuelle dans un demi-espace, et le potentiel en $1/r$. Superposition des potentiels de deux électrodes (A source $+I$, B puits $-I$).

### Q38
> [!INDICATION]
> Partir de $\vec{E} = \rho\vec{j}$, intégrer le long du parallélépipède pour relier $V$, $I$, $L$, $A$.

#### Solution

$$\boxed{R = \rho\,\frac{L}{A} = \frac{L}{\sigma A}}$$

### Q39
> [!INDICATION]
> Quels phénomènes électrochimiques apparaissent aux électrodes en courant continu (polarisation) ? Pourquoi la très basse fréquence reste quasi stationnaire ?

#### Solution
En continu, les électrodes se polarisent (double couche, dégagements gazeux, résistance de contact variable) : une f.é.m. parasite fausse la mesure. Un courant alternatif de très basse fréquence évite la polarisation tout en restant quasi stationnaire (pas d'effet de peau ni d'induction) : on mesure la résistance ohmique du sol.

### Q40
> [!INDICATION]
> Par symétrie, quelles sont les lignes de courant issues de A ? Écrire la conservation du flux à travers une demi-sphère de rayon $r$.

#### Solution
Lignes radiales issues de A ; $2\pi r^2 j(r) = I$ :

$$\boxed{\vec{j}(r) = \frac{I}{2\pi r^2}\,\vec{e}_r}$$

### Q41
> [!INDICATION]
> Loi d'Ohm locale pour $\vec{E}$ ; puis $E_r = -dV/dr$ avec $V(\infty) = 0$ pour le potentiel.

#### Solution

$$\vec{E}(r) = \frac{\rho I}{2\pi r^2}\,\vec{e}_r$$

$$\boxed{V_A(r) = \frac{\rho I}{2\pi r}}$$

### Q42
> [!INDICATION]
> Superposer les potentiels de la source A ($+I$) et du puits B ($-I$) ; les équipotentielles annulent une combinaison de $r_A$ et $r_B$.

#### Solution

$$\boxed{V(P) = \frac{\rho I}{2\pi}\left(\frac{1}{r_A}-\frac{1}{r_B}\right)}$$

Équipotentielles :

$$\boxed{\frac{1}{r_A}-\frac{1}{r_B} = \text{constante}}$$

(surfaces de révolution autour de (AB)).

### Q43
> [!INDICATION]
> Appliquer Q42 en M et en N, faire la différence ; mettre en forme $\rho = 2\pi\Delta V/(If)$.

#### Solution

$$\Delta V = \frac{\rho I}{2\pi}\left(\frac{1}{MA}-\frac{1}{MB}-\frac{1}{NA}+\frac{1}{NB}\right)$$

$$\boxed{\rho = \frac{2\pi\,\Delta V}{I\,f} \quad\text{avec}\quad f = \frac{1}{MA}-\frac{1}{MB}-\frac{1}{NA}+\frac{1}{NB}}$$

> [!METHODE]
> Toute méthode quadripolaire s'écrit $\rho = 2\pi\Delta V/(If)$ : le facteur géométrique $f$ ne dépend que des distances inter-électrodes.

### Q44
> [!INDICATION]
> En configuration de Wenner, exprimer MA, MB, NA, NB en fonction de $\ell$ et sommer.

#### Solution
$MA = NB = \ell$, $MB = NA = 2\ell$ :

$$\boxed{f = \frac{1}{\ell} \qquad\rho = 2\pi\ell\,\frac{\Delta V}{I}}$$

### Q45
> [!INDICATION]
> Électrodes en ±5,0 m : calculer AB, puis $\ell = AB/3$ et $f = 1/\ell$ ; prédire $\Delta V = \rho If/(2\pi)$.

> [!INDICATION]
> Comparer à la figure 16 : M et N sont en ±5/3 m à la surface ; quelles cotes y lisibles encadrent le potentiel ?

#### Solution
$\ell = 10/3$ m :

$$\boxed{f = 0{,}30\ \text{m}^{-1}}$$

$$\Delta V = \frac{100\times 0{,}50\times 0{,}30}{2\pi} \approx 2{,}4\ \text{V}$$

Sur la figure 16, en $x = \pm 5/3$ m à la surface, les cotes 1 V et 2 V donnent $V_M \approx +1{,}2$ V et $V_N \approx -1{,}2$ V : $\Delta V \approx 2{,}4$ V, en accord avec la prédiction.

### Q46
> [!INDICATION]
> Les lignes de courant sont orthogonales aux équipotentielles (car $\vec{j} = \sigma\vec{E}$ et $\vec{E} = -\overrightarrow{\text{grad}}\,V$) : décrire le faisceau de A vers B à partir de la figure 16.

#### Solution
Les lignes quittent A radialement, plongent en s'incurvant, convergent radialement vers B ; motif symétrique par rapport au plan médiateur de AB ; lignes resserrées (donc $j$ grand) près des électrodes où les équipotentielles sont denses ; pénétration de l'ordre de l'écartement des électrodes (quelques mètres), la ligne la plus profonde passant sous le milieu de AB.

> [!PIEGE]
> Ne pas confondre lignes de courant et équipotentielles : les premières sont perpendiculaires aux secondes et dirigées des potentiels décroissants ; le courant va de A (+) vers B (−).

## V.B — Modèle à deux terrains

**Rappel de cours** : en sondage électrique, on fait varier l'écartement AB et on lit la résistivité apparente $\rho_a$ ; quand AB est petit devant $h_1$, le courant reste dans la couche 1 ($\rho_a \to \rho_1$) ; quand AB est grand, il pénètre la couche 2 ($\rho_a \to \rho_2$). L'abaque CH1 donne $\rho_a/\rho_1$ en fonction de $AB/(2h_1)$ pour chaque rapport $\rho_2/\rho_1$.

### Q47
> [!INDICATION]
> Limite des petits écartements : dans quelle couche circulent les lignes de courant ? Limite des grands écartements ?

#### Solution

$$\boxed{\rho_a \xrightarrow[AB\to 0]{} \rho_1 \qquad \rho_a \xrightarrow[AB\to\infty]{} \rho_2}$$

### Q48
> [!INDICATION]
> Lire les paliers de la figure 18 pour $\rho_1$ et $\rho_2$, en déduire le rapport $\rho_2/\rho_1$ ; choisir la courbe correspondante de l'abaque CH1 (figure 19).

> [!INDICATION]
> Superposer la courbe mesurée à la courbe de l'abaque : faire correspondre les abscisses $AB/2$ et $AB/(2h_1)$ (par exemple au point d'inflexion) pour en déduire $h_1$.

#### Solution
Paliers de la figure 18 :

$$\boxed{\rho_1 \approx 50\ \Omega\cdot\text{m} \qquad \rho_2 \approx 400\ \Omega\cdot\text{m} \qquad \frac{\rho_2}{\rho_1} \approx 8}$$

La courbe 8 de l'abaque CH1 se superpose à la courbe mesurée avec un décalage d'échelle donnant $AB/2 \approx 10$ m $\leftrightarrow$ $AB/(2h_1) \approx 2$ :

$$\boxed{h_1 \approx 5\ \text{m}}$$

(ordre de grandeur, lecture graphique sur les figures 18–19).

#### Compléments de cours — Partie V (prospection électrique)

**Source ponctuelle dans un demi-espace.** Par symétrie hémisphérique, $\vec{j} = I/(2\pi r^2)\,\vec{e}_r$, $\vec{E} = \rho\vec{j}$, $V = \rho I/(2\pi r)$ (nul à l'infini). Le facteur 2 (au lieu de 4) vient du demi-espace.

**Dipôle d'électrodes.** $V(P) = \rho I/(2\pi)(1/r_A - 1/r_B)$ ; la mesure quadripolaire $\Delta V = V_M - V_N$ donne $\rho = 2\pi\Delta V/(If)$ avec $f = 1/MA - 1/MB - 1/NA + 1/NB$. En Wenner ($MA = NB = \ell$, $MB = NA = 2\ell$) : $f = 1/\ell$ et $\rho = 2\pi\ell\,\Delta V/I$. Profondeur d'investigation de l'ordre de $\ell$ (ou de $AB/3$).

**Courant alternatif très basse fréquence.** évite la polarisation des électrodes (phénomènes électrochimiques en continu) tout en restant en régime quasi stationnaire résistif.

**Sondage à deux terrains.** $\rho_a(AB/2)$ transitionne de $\rho_1$ vers $\rho_2$ ; l'abaque CH1 (courbes $\rho_a/\rho_1 = f(AB/2h_1)$ paramétrées par $\rho_2/\rho_1$) permet de lire $\rho_1$, $\rho_2$ et $h_1$ par superposition des courbes.

## Bilan

**Méthodes à retenir** :

- **Gauss gravitationnel** : $\oiint \vec{G}\cdot d\vec{S} = -4\pi G M_{\text{int}}$ ; boule homogène → $-GM/r^2\,\vec{e}_r$ ; DL $(1+z/R_T)^{-2} \approx 1-2z/R_T$ ; gradient ≈ $-2g_0/R_T \approx 3{,}1\ \mu\text{gal}\cdot\text{cm}^{-1}$ (Q1–Q6).
- **Référentiel non galiléen** : $\vec{g} = -g_0\vec{e}_r + \omega^2 R_T\cos\varphi\,\vec{u}_{(\Delta)}$ ; terme d'inertie ≈ 0,35 % de g à l'équateur (Q7–Q9).
- **Pendule** : $g = 4\pi^2 l/T^2$, $\Delta g/g = 2\Delta T/T$ (Cayenne 9,78 m·s⁻² ; 1 µgal ↔ 1 ns) ; ressort : $\Delta l = l\,\Delta g/g$ ≈ 1 nm pour 10 µgal (Q10–Q13) ; ressort à $s_0 = 0$ = montage astate (Q14).
- **Gravimètre à fléau** : $E_p = -mga\sin\theta + \frac12 k(s-s_0)^2$, $s = \sqrt{y^2+b^2+2yb\sin\theta}$ ; $\Gamma = -\partial E_p/\partial\theta$ ; $s_0 = 0$ → astate ($g = kby/(ma)$) ; avec $\varphi$ : $J\ddot{\theta} + kyb\sin\varphi\,\theta = mga - kyb\cos\varphi$, $\omega_0 = \sqrt{kyb\sin\varphi/J}$, $\theta'_0 = \Delta g/(g_0\tan\varphi)$ ; $\tan\varphi = a\omega_0^2/g_0 \approx 10^{-4}$ rad pour T = 20 s (Q15–Q27).
- **Anomalie d'une sphère enterrée** : $\Delta g = 4\pi G\Delta\mu R^3 h/(3(x^2+h^2)^{3/2})$ ; $x_{1/2} \approx 0{,}766\,h$ ; $\Delta g_{\max} = 4\pi G\Delta\mu R^3/(3h^2)$ ; indétectable si $\Delta\mu = 0$ (masse d'or max $= \mu\frac43\pi R^3$) (Q28–Q37).
- **Prospection électrique** : $R = \rho L/A$ ; source ponctuelle $j = I/(2\pi r^2)$, $V = \rho I/(2\pi r)$ ; dipôle $V = \rho I/(2\pi)(1/r_A-1/r_B)$ ; $\rho = 2\pi\Delta V/(If)$, Wenner $f = 1/\ell$ ; deux terrains : $\rho_a \to \rho_1$ puis $\rho_2$, abaque CH1 pour $h_1$ (Q38–Q48).

**Pré-requis à revoir** : théorème de Gauss et DL usuels, référentiel non galiléen et forces d'inertie, pendule et oscillateur harmonique, énergie potentielle d'un solide en rotation ($\Gamma = -\partial E_p/\partial\theta$), loi d'Ohm locale et symétries de révolution, superposition en électrocinétique.

**Questions classiques transposables** : Q3–Q4 (variation de g avec l'altitude), Q9 (terme centrifuge), Q11 (pendule et incertitude), Q18–Q19 (couple et astate), Q26 (sensibilité angulaire), Q31–Q33 (anomalie d'une sphère, largeur à mi-hauteur), Q43–Q45 (facteur géométrique, Wenner), Q47–Q48 (sondage deux terrains).

**Limites** : les questions appuyées sur des figures non OCRisées (figures 1, 6, 8, 9, 10, 16, 18, 19) ont été traitées par la méthode ; les lectures graphiques (Q34, Q45, Q48) sont des ordres de grandeur signalés, détaillés dans la revue.
