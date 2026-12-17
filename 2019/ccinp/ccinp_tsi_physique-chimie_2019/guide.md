# CCINP TSI — Physique-chimie 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a7f64524d48e90e05cfb7fdedf3c5b3a274f1d6f#diff-75fe52498a20dc0468819178b0c924fff42635bf8c0b5b54c18da0ab66001914) |

## Présentation du sujet

Épreuve spécifique de la filière TSI, session 2019 (4 h, calculatrices interdites), intitulée « Autour de la randonnée ». Le sujet compte 68 questions réparties en trois parties indépendantes, elles-mêmes découpées en sous-parties presque indépendantes :

- **Partie I — La marche à pied** (Q1 à Q26). I.1 : bilan d'énergie mécanique d'une ascension (Q1 à Q8). I.2 : champ de gravitation terrestre par les symétries et le théorème de Gauss, puis variation avec l'altitude (Q9 à Q15). I.3 : jambe modélisée par un pendule pesant, étudiée par le théorème du moment cinétique puis par l'énergie (Q16 à Q26).
- **Partie II — Le repas en altitude** (Q27 à Q58). II.1 : thermochimie de la combustion de l'hexamine et bilans enthalpiques sur l'eau (Q27 à Q37). II.2 : atmosphère isotherme et diagramme de phases de l'eau (Q38 à Q46). II.3 : désinfection de l'eau par le diiode, oxydoréduction et dosage (Q47 à Q58).
- **Partie III — Beauté de la nature** (Q59 à Q68) : réflexion, réfraction et interférences par une couche mince, explication des irisations.

Notions mobilisées : énergie mécanique, théorème de Gauss, solide en rotation autour d'un axe fixe, oscillateur harmonique, loi de Hess, premier principe pour une transformation monobare, changement d'état, statique des fluides, cinétique, oxydoréduction, dosage, lois de Snell-Descartes, formule de Fresnel.

Difficulté et longueur : le sujet est long mais très progressif, presque toutes les questions sont proches du cours. L'énoncé impose des applications numériques à un seul chiffre significatif : les calculs se font à la main, en puissances de dix. Les questions de justification (Q9, Q21, Q30, Q34, Q36, Q56) demandent une rédaction soignée.

Questions à ne pas laisser passer : Q1 à Q6, Q16 à Q20, Q27 à Q29, Q38 à Q43, Q52 à Q55, Q59 et Q60. Gestion du temps conseillée : environ 1 h 20 pour la partie I, 1 h 50 pour la partie II, 40 min pour la partie III et 10 min de relecture. Les parties étant indépendantes, on peut commencer par le domaine que l'on maîtrise le mieux.

## Partie I — La marche à pied

La partie enchaîne trois modèles simples : un point matériel pour le bilan d'énergie, une boule homogène pour le champ de gravitation, un solide en rotation pour la jambe.

**I.1 — Marcher en montagne**

### Q1

> [!INDICATION]
> Comment s'exprime la puissance d'une force en fonction de la vitesse de son point d'application ?

#### Solution

La puissance d'une force est le produit scalaire de la force par la vitesse de son point d'application. Le point d'appui du pied a une vitesse nulle dans le référentiel terrestre, donc :

$$\boxed{\mathcal{P}(\vec{R}) = \vec{R}\cdot\vec{v} = 0}$$

La réaction du sol ne travaille pas : elle n'apporte aucune énergie au randonneur.

### Q2

> [!INDICATION]
> Regarder le sens de l'axe vertical : l'énergie potentielle de pesanteur doit augmenter quand on monte.

#### Solution

L'axe $(O, \vec{e}_z)$ est vertical ascendant, donc :

$$\boxed{E_p = m g z_I + \text{constante}}$$

### Q3

> [!INDICATION]
> Que vaut l'énergie cinétique d'un point matériel immobile ?

#### Solution

La vitesse du randonneur est nulle en $A$ et en $B$, son énergie cinétique aussi :

$$\boxed{\Delta E_c = E_c(B) - E_c(A) = 0}$$

### Q4

> [!INDICATION]
> Additionner les variations d'énergie cinétique (Q3) et d'énergie potentielle (Q2) entre $A$ et $B$.

#### Solution

L'énergie mécanique est la somme de l'énergie cinétique et de l'énergie potentielle : $E_m = E_c + E_p$. Entre $A$ et $B$ :

$$\Delta E_m = \Delta E_c + \Delta E_p = 0 + m g (z_B - z_A)$$

$$\boxed{\Delta E_m = m g h}$$

### Q5

> [!INDICATION]
> Convertir le dénivelé en mètres. La distance parcourue figure-t-elle dans l'expression de Q4 ?

#### Solution

Seul le dénivelé intervient, pas la distance parcourue. Avec $m = 60\ \mathrm{kg}$, $g = 10\ \mathrm{m\cdot s^{-2}}$ et $h = 1\ \mathrm{km} = 1\cdot10^{3}\ \mathrm{m}$ :

$$\Delta E_m = 60 \times 10 \times 1\cdot10^{3}$$

$$\boxed{\Delta E_m = 6\cdot10^{5}\ \mathrm{J}}$$

> [!PIEGE]
> La distance de 7 km est une donnée inutile : le travail du poids ne dépend que de la différence d'altitude.

### Q6

> [!INDICATION]
> Que vaut $h$ pour un parcours sans dénivelé ?

#### Solution

Sans dénivelé, $h = 0$ quelle que soit la distance parcourue :

$$\boxed{\Delta E_m = 0}$$

Dans ce modèle, marcher à plat ne demande aucun apport d'énergie mécanique, alors que la montée en demande $6\cdot10^{5}\ \mathrm{J}$. Cela rejoint l'expérience rappelée par l'énoncé : marcher en montée est plus fatigant que marcher à plat.

### Q7

> [!INDICATION]
> Former le rapport de $\Delta E_m$ à $E_n$, dans la même unité.

> [!INDICATION]
> Pour le commentaire, comparer le supplément à la dépense « normale » pendant les trois heures de l'ascension, et non pendant la journée entière.

#### Solution

$$\frac{\Delta E_m}{E_n} = \frac{6\cdot10^{5}}{12\cdot10^{6}} = 0{,}05$$

$$\boxed{\frac{\Delta E_m}{E_n} = 5\ \%}$$

Ce supplément paraît faible à l'échelle de la journée, mais il est fourni en trois heures, soit un huitième de la journée. Pendant cette durée, la dépense « normale » est $12 \times 3/24 = 1{,}5\ \mathrm{MJ}$ : l'ascension l'augmente de $0{,}6/1{,}5 = 40\ \%$. De plus, le rendement des muscles est nettement inférieur à 1 : la dépense réelle de l'organisme dépasse largement $\Delta E_m$.

### Q8

> [!INDICATION]
> Le jour de l'ascension, la dépense normale subsiste : il faut lui ajouter le supplément.

#### Solution

Le randonneur doit compenser la dépense normale et le supplément dû à l'ascension :

$$E = E_n + \Delta E_m = 12\cdot10^{6} + 0{,}6\cdot10^{6} = 12{,}6\cdot10^{6}\ \mathrm{J}$$

$$\boxed{E \approx 1\cdot10^{7}\ \mathrm{J}}$$

soit environ 13 MJ.

**I.2 — Le champ de pesanteur et l'altitude**

On confond l'origine $O$ du repère sphérique avec le centre $T$ de la Terre.

### Q9

> [!INDICATION]
> Chercher les plans de symétrie de la distribution de masse qui passent par le point $M$.

> [!INDICATION]
> Le champ gravitationnel, comme le champ électrostatique, appartient aux plans de symétrie de ses sources.

#### Solution

Soit $M$ un point quelconque. Tout plan contenant la droite $(OM)$ est un plan de symétrie de la distribution de masse (boule homogène de centre $O$). Le champ gravitationnel en $M$ appartient à chacun de ces plans, donc à leur intersection, la droite $(OM)$ :

$$\boxed{\vec{\mathcal{G}}(M) = \mathcal{G}_r(r,\theta,\varphi)\,\vec{e}_r}$$

> [!METHODE]
> Les symétries donnent la direction du champ, les invariances donnent les variables dont il dépend : on traite toujours les deux séparément, dans cet ordre.

### Q10

> [!INDICATION]
> Quelles transformations géométriques laissent une boule homogène inchangée ?

#### Solution

La distribution de masse est invariante par toute rotation autour de $O$, c'est-à-dire par toute variation de $\theta$ ou de $\varphi$. La composante radiale ne dépend donc ni de $\theta$ ni de $\varphi$ :

$$\boxed{\vec{\mathcal{G}}(M) = \mathcal{G}_r(r)\,\vec{e}_r}$$

### Q11

> [!INDICATION]
> Écrire le théorème de Gauss de l'électrostatique et comparer les deux relations terme à terme.

#### Solution

Le théorème de Gauss de l'électrostatique s'écrit :

$$\oiint \vec{E}(M)\cdot\vec{dS} = \frac{Q_{\text{int}}}{\varepsilon_0}$$

Par identification :

- $\vec{\mathcal{G}}(M)$ est l'analogue du champ électrostatique $\vec{E}(M)$ ;
- la masse $m$ intérieure à la surface est l'analogue de la charge intérieure $Q_{\text{int}}$ ;
- $-4\pi G$ est l'analogue de $1/\varepsilon_0$, donc $G$ est l'analogue de $-\dfrac{1}{4\pi\varepsilon_0}$, où $\varepsilon_0$ est la permittivité diélectrique du vide.

Le signe traduit le caractère toujours attractif de la gravitation, alors que deux charges de même signe se repoussent.

> [!PIEGE]
> Ne pas oublier le signe moins ni le facteur $4\pi$ : l'analogue de $G$ n'est pas $\varepsilon_0$.

### Q12

> [!INDICATION]
> Isoler $G$ dans une relation connue (théorème de Gauss ou force de gravitation), puis remplacer chaque grandeur par son unité de base.

#### Solution

D'après le théorème de Gauss, $G$ a la dimension d'un flux de $\vec{\mathcal{G}}$ divisé par une masse. Le champ $\vec{\mathcal{G}}$ est une accélération ($\mathrm{m\cdot s^{-2}}$) et son flux s'exprime en $\mathrm{m\cdot s^{-2}\cdot m^{2}} = \mathrm{m^{3}\cdot s^{-2}}$. Donc :

$$\boxed{[G] = \mathrm{m^{3}\cdot kg^{-1}\cdot s^{-2}}}$$

Vérification avec la force de gravitation $F = G m_1 m_2/r^2$ : $\mathrm{N\cdot m^{2}\cdot kg^{-2}} = \mathrm{kg\cdot m\cdot s^{-2}\cdot m^{2}\cdot kg^{-2}} = \mathrm{m^{3}\cdot kg^{-1}\cdot s^{-2}}$.

### Q13

> [!INDICATION]
> Choisir une surface de Gauss adaptée aux symétries, passant par $M$, sur laquelle la norme du champ est uniforme.

> [!INDICATION]
> Pour un point extérieur à la Terre, quelle est la masse contenue dans cette surface ?

#### Solution

On choisit comme surface de Gauss la sphère de centre $O$ et de rayon $r > R_T$. Sur cette sphère, $\vec{\mathcal{G}} = \mathcal{G}_r(r)\,\vec{e}_r$ avec $\mathcal{G}_r(r)$ uniforme, et $\vec{dS} = dS\,\vec{e}_r$ :

$$\oiint \vec{\mathcal{G}}\cdot\vec{dS} = \mathcal{G}_r(r)\times 4\pi r^{2}$$

La masse intérieure est celle de toute la Terre, $M_T$. Le théorème de Gauss donne $4\pi r^{2}\,\mathcal{G}_r(r) = -4\pi G M_T$, soit :

$$\boxed{\vec{\mathcal{G}}(M) = -\frac{G M_T}{r^{2}}\,\vec{e}_r \quad (r > R_T)}$$

### Q14

> [!INDICATION]
> Écrire la norme du champ en $r = R_T + a$ et mettre $R_T$ en facteur pour faire apparaître $a/R_T$.

> [!INDICATION]
> Utiliser le développement limité de $(1+\varepsilon)^{-2}$ à l'ordre 1.

#### Solution

La norme du champ est $\mathcal{G}(r) = G M_T/r^{2}$. À l'altitude $a \ll R_T$, on utilise $(1+\varepsilon)^{-2} \approx 1 - 2\varepsilon$ :

$$\begin{aligned}
\mathcal{G}(R_T + a) &= \frac{G M_T}{R_T^{2}}\left(1 + \frac{a}{R_T}\right)^{-2} \\
&\approx \frac{G M_T}{R_T^{2}}\left(1 - \frac{2a}{R_T}\right)
\end{aligned}$$

La variation $\Delta\mathcal{G} = \mathcal{G}(R_T + a) - \mathcal{G}(R_T)$ vaut donc $-2 G M_T a/R_T^{3}$ à l'ordre 1, d'où :

$$\boxed{|\Delta\mathcal{G}| = 2\,\frac{G M_T\,a}{R_T^{3}}}$$

### Q15

> [!INDICATION]
> Convertir toutes les longueurs en mètres et regrouper les puissances de dix avant de calculer.

> [!INDICATION]
> Une variation se juge par rapport à la grandeur elle-même : former un rapport sans dimension.

#### Solution

Avec $a = 1\cdot10^{3}\ \mathrm{m}$ et $R_T = 6\cdot10^{6}\ \mathrm{m}$ :

$$|\Delta\mathcal{G}| = \frac{2 \times 7\cdot10^{-11} \times 6\cdot10^{24} \times 1\cdot10^{3}}{(6\cdot10^{6})^{3}} = \frac{8{,}4\cdot10^{17}}{2{,}16\cdot10^{20}}$$

$$\boxed{|\Delta\mathcal{G}| \approx 4\cdot10^{-3}\ \mathrm{m\cdot s^{-2}}}$$

Il faut comparer cette variation à la valeur du champ à la surface de la Terre :

$$\mathcal{G}(R_T) = \frac{G M_T}{R_T^{2}} = \frac{7\cdot10^{-11} \times 6\cdot10^{24}}{36\cdot10^{12}} \approx 1\cdot10^{1}\ \mathrm{m\cdot s^{-2}}$$

Le rapport $|\Delta\mathcal{G}|/\mathcal{G} = 2a/R_T \approx 3\cdot10^{-4}$ est très petit devant 1. **La variation est négligeable : il n'y a pas lieu d'en tenir compte dans l'étude énergétique de la sous-partie I.1**, où $g$ a été supposé uniforme.

**I.3 — Marcher à son rythme pour aller loin**

### Q16

> [!INDICATION]
> Pour un solide en rotation autour d'un axe fixe, le moment cinétique scalaire s'exprime avec le moment d'inertie et la vitesse angulaire.

#### Solution

Pour un solide en rotation autour de l'axe fixe $(O, \vec{e}_x)$, de moment d'inertie $J$ :

$$\boxed{L_{Ox} = J\,\dot{\gamma}}$$

L'angle $\gamma$ est bien orienté dans le sens direct autour de $\vec{e}_x$ (de $-\vec{e}_z$ vers $\vec{e}_y$).

### Q17

> [!INDICATION]
> Que signifie « liaison pivot parfaite » pour le moment de l'action de liaison selon l'axe de rotation ?

#### Solution

La liaison pivot d'axe $(O, \vec{e}_x)$ est parfaite (sans frottement) : son action n'a pas de moment par rapport à l'axe de rotation.

$$\boxed{\Gamma_{Ox}(\text{liaison}) = 0}$$

### Q18

> [!INDICATION]
> Le poids s'applique en $H$. Utiliser le bras de levier, ou projeter $\overrightarrow{OH}\wedge\vec{P}$ sur $\vec{e}_x$.

> [!INDICATION]
> Pour le signe : quand $\gamma > 0$, le poids tend-il à augmenter ou à diminuer $\gamma$ ?

#### Solution

Le poids $\vec{P} = -m_o g\,\vec{e}_z$ s'applique en $H$, avec $\overrightarrow{OH} = d'(\sin\gamma\,\vec{e}_y - \cos\gamma\,\vec{e}_z)$ :

$$\overrightarrow{OH}\wedge\vec{P} = -m_o g d'\sin\gamma\,(\vec{e}_y\wedge\vec{e}_z) = -m_o g d'\sin\gamma\,\vec{e}_x$$

$$\boxed{\Gamma_{Ox} = -m_o\,g\,d'\sin\gamma}$$

On retrouve ce résultat avec le bras de levier $d'\sin\gamma$ ; le signe négatif traduit que le poids ramène la jambe vers la verticale.

> [!PIEGE]
> Un moment de rappel est négatif pour $\gamma > 0$. Un signe positif donnerait en Q19 une équation sans oscillations.

### Q19

> [!INDICATION]
> Appliquer le théorème du moment cinétique par rapport à l'axe fixe, avec les résultats de Q16 à Q18.

#### Solution

On applique le théorème du moment cinétique à la jambe, par rapport à l'axe fixe $(O, \vec{e}_x)$, dans le référentiel terrestre galiléen :

$$\frac{dL_{Ox}}{dt} = \Gamma_{Ox}(\text{poids}) + \Gamma_{Ox}(\text{liaison})$$

soit $J\ddot{\gamma} = -m_o g d'\sin\gamma$ :

$$\boxed{\ddot{\gamma} + \frac{m_o g d'}{J}\sin\gamma = 0}$$

### Q20

> [!INDICATION]
> Énergie cinétique d'un solide en rotation autour d'un axe fixe : la formule ressemble à celle du point matériel, avec $J$ et la vitesse angulaire.

#### Solution

$$\boxed{E_c = \frac{1}{2}\,J\,\dot{\gamma}^{2}}$$

### Q21

> [!INDICATION]
> Faire le bilan des actions : lesquelles sont conservatives, lesquelles ont une puissance nulle ?

#### Solution

La jambe est soumise à son poids, qui est conservatif (il dérive de l'énergie potentielle (3)), et à l'action de la liaison pivot, dont la puissance $\Gamma_{Ox}(\text{liaison})\,\dot{\gamma}$ est nulle car la liaison est parfaite. Il n'y a aucun frottement. D'après le théorème de l'énergie mécanique, $dE_m/dt$ est égal à la puissance des actions non conservatives, ici nulle :

$$\boxed{E_m = \frac{1}{2}J\dot{\gamma}^{2} - m_o g d'\cos\gamma + \text{constante} = \text{constante}}$$

### Q22

> [!INDICATION]
> Dériver l'énergie mécanique par rapport au temps, en dérivant $\cos\gamma$ comme une fonction composée.

#### Solution

On dérive $E_m$ par rapport au temps :

$$\frac{dE_m}{dt} = J\dot{\gamma}\ddot{\gamma} + m_o g d'\dot{\gamma}\sin\gamma = 0$$

La vitesse angulaire $\dot{\gamma}$ n'est pas identiquement nulle au cours du mouvement ; on simplifie par $\dot{\gamma}$ :

$$\boxed{J\ddot{\gamma} + m_o g d'\sin\gamma = 0}$$

C'est l'équation obtenue en Q19.

> [!PIEGE]
> La simplification par $\dot{\gamma}$ doit être justifiée : elle écarte la solution d'équilibre, sans intérêt ici.

### Q23

> [!INDICATION]
> Linéariser $\sin\gamma$ pour les petits angles et reconnaître l'équation d'un oscillateur harmonique.

#### Solution

Pour les petites oscillations, $\sin\gamma \approx \gamma$ et l'équation devient celle d'un oscillateur harmonique :

$$\ddot{\gamma} + \omega_0^{2}\gamma = 0 \qquad\text{avec}\qquad \omega_0 = \sqrt{\frac{m_o g d'}{J}}$$

La période propre est $T = 2\pi/\omega_0$ :

$$\boxed{T = \frac{2\pi\sqrt{J}}{\sqrt{m_o g d'}}}$$

### Q24

> [!INDICATION]
> Remplacer $J$ et $d'$ par leurs expressions dans la relation (4) et simplifier.

#### Solution

Avec $J = k m_o d^{2}$ et $d' = d/2$ :

$$T = 2\pi\sqrt{\frac{k m_o d^{2}}{m_o g\,d/2}}$$

$$\boxed{T = 2\pi\sqrt{\frac{2kd}{g}}}$$

La masse $m_o$ se simplifie : la période est indépendante de la masse et proportionnelle à $\sqrt{d}$.

### Q25

> [!INDICATION]
> Inutile de connaître $k$ : écrire le rapport des deux périodes à l'aide de la proportionnalité établie en Q24.

#### Solution

Les périodes sont dans le rapport des racines carrées des longueurs :

$$T_{\text{enfant}} = T_{\text{adulte}}\sqrt{\frac{d_{\text{enfant}}}{d_{\text{adulte}}}} = 1{,}6\times\sqrt{\frac{40}{90}} = 1{,}6\times\frac{2}{3}$$

$$\boxed{T_{\text{enfant}} \approx 1\ \mathrm{s}}$$

(1,1 s avant arrondi.)

> [!METHODE]
> Sans calculatrice, raisonner par rapports : $40/90 = 4/9$ a une racine carrée exacte.

### Q26

> [!INDICATION]
> Relier la longueur d'un pas à la longueur de la jambe, et sa durée à la période d'oscillation.

> [!INDICATION]
> Une vitesse est une longueur divisée par une durée : utiliser ensuite le résultat de Q24.

#### Solution

Un pas correspond à un balancement de la jambe de l'arrière vers l'avant, soit une demi-oscillation de durée $T/2$. Si $\gamma_m$ est l'amplitude angulaire, la longueur du pas est $2d\sin\gamma_m$ : elle est proportionnelle à $d$, l'amplitude $\gamma_m$ étant supposée la même pour tous les marcheurs. La vitesse de marche est donc :

$$v = \frac{2d\sin\gamma_m}{T/2} = \frac{4d\sin\gamma_m}{T}$$

Comme $T$ est proportionnelle à $\sqrt{d}$ (Q24), $v$ est proportionnelle à $d/\sqrt{d}$ :

$$\boxed{v \propto \sqrt{d}}$$

Pour l'adulte et l'enfant :

$$\frac{v_{\text{adulte}}}{v_{\text{enfant}}} = \sqrt{\frac{90}{40}} = \frac{3}{2}$$

**La vitesse « naturelle » de l'enfant est 1,5 fois plus petite que celle de l'adulte.**

## Partie II — Le repas en altitude

Trois thèmes : l'énergie libérée par le combustible et reçue par l'eau, l'effet de l'altitude sur la pression et sur l'ébullition, la chimie de la désinfection par le diiode. Les documents fournissent les données : il faut les lire avant de calculer.

**II.1 — La combustion des tablettes d'hexamine solide**

### Q27

> [!INDICATION]
> Écrire la conservation de chaque élément, en terminant par l'oxygène, qui apparaît dans trois espèces.

#### Solution

On écrit la conservation de chaque élément :

- carbone : $c = 6$ ;
- hydrogène : $12 = 2d$, donc $d = 6$ ;
- azote : $4 = 2b$, donc $b = 2$ ;
- oxygène : $2a = 2c + d = 18$, donc $a = 9$.

$$\boxed{\mathrm{C_6H_{12}N_4(s)} + 9\,\mathrm{O_2(g)} = 2\,\mathrm{N_2(g)} + 6\,\mathrm{CO_2(g)} + 6\,\mathrm{H_2O(g)}}$$

### Q28

> [!INDICATION]
> Revenir à la définition de la réaction de formation et de l'état standard de référence d'un élément.

#### Solution

Le diazote gazeux et le dioxygène gazeux sont les corps simples correspondant à l'état standard de référence des éléments azote et oxygène à 25 °C. Leur réaction de formation est la transformation d'un corps en lui-même :

$$\boxed{\Delta_f H^\circ(\mathrm{N_2(g)}) = \Delta_f H^\circ(\mathrm{O_2(g)}) = 0}$$

### Q29

> [!INDICATION]
> Appliquer la loi de Hess avec les coefficients stœchiométriques de Q27 (comptés négativement pour les réactifs).

#### Solution

D'après la loi de Hess :

$$\Delta_r H^\circ = 6\,\Delta_f H^\circ(\mathrm{CO_2}) + 6\,\Delta_f H^\circ(\mathrm{H_2O}) + 2\,\Delta_f H^\circ(\mathrm{N_2}) - \Delta_f H^\circ(\mathrm{C_6H_{12}N_4}) - 9\,\Delta_f H^\circ(\mathrm{O_2})$$

$$\Delta_r H^\circ = 6\times(-4{,}0\cdot10^{2}) + 6\times(-2{,}5\cdot10^{2}) - 1{,}23\cdot10^{2} = -4023\ \mathrm{kJ\cdot mol^{-1}}$$

$$\boxed{\Delta_r H^\circ \approx -4\cdot10^{3}\ \mathrm{kJ\cdot mol^{-1}}}$$

$\Delta_r H^\circ < 0$ : la réaction est exothermique, ce qui est cohérent avec une combustion, qui libère de l'énergie thermique.

> [!PIEGE]
> L'enthalpie de formation de l'hexamine est positive : elle se retranche. Une erreur de signe ici ne change pas l'ordre de grandeur, donc ne se voit pas.

### Q30

> [!INDICATION]
> Préciser le système et la transformation : pression extérieure constante, même température au début et à la fin.

> [!INDICATION]
> Deux relations à écrire : le lien entre transfert thermique et variation d'enthalpie, puis le lien entre variation d'enthalpie et avancement.

#### Solution

Système : le mélange réactionnel (combustible, dioxygène, produits), fermé. La transformation est monobare (pression extérieure constante de 1 bar, équilibre mécanique dans les états initial et final) et les états initial et final sont à la même température de 25 °C. Seules les forces de pression travaillent.

Pour une transformation monobare, le premier principe donne :

$$\Delta H = Q$$

où $Q$ est le transfert thermique reçu par le système. Pour une réaction chimique dont les états initial et final sont à la même température, sous $P = P^\circ = 1\ \mathrm{bar}$, d'avancement final $\xi_f$ :

$$\Delta H = \xi_f\,\Delta_r H^\circ$$

La combustion est complète et l'hexamine est le réactif limitant : pour une masse $m$ de combustible, $\xi_f = m/M_h$. Donc :

$$Q = \frac{m}{M_h}\,\Delta_r H^\circ < 0$$

Le système cède à l'extérieur le transfert thermique $-Q$. Le pouvoir calorifique est l'énergie libérée par unité de masse de combustible, $PC = -Q/m$ :

$$\boxed{PC = -\frac{\Delta_r H^\circ}{M_h}}$$

> [!METHODE]
> Un bilan enthalpique se rédige toujours dans le même ordre : système, nature de la transformation, premier principe sous la forme $\Delta H = Q$, puis expression de $\Delta H$ adaptée (réaction chimique, échauffement ou changement d'état).

### Q31

> [!INDICATION]
> Convertir la masse molaire en $\mathrm{kg\cdot mol^{-1}}$, puis comparer à la valeur du document 2 dans la même unité.

#### Solution

Avec $M_h = 0{,}140\ \mathrm{kg\cdot mol^{-1}}$ :

$$PC = \frac{4023}{0{,}140} \approx 2{,}9\cdot10^{4}\ \mathrm{kJ\cdot kg^{-1}}$$

$$\boxed{PC \approx 3\cdot10^{1}\ \mathrm{MJ\cdot kg^{-1}}}$$

Le fournisseur annonce $31\ \mathrm{MJ\cdot kg^{-1}}$ : la valeur calculée ($29\ \mathrm{MJ\cdot kg^{-1}}$ avant arrondi) s'en écarte de moins de 10 %. **La donnée du fournisseur est correcte.**

### Q32

> [!INDICATION]
> Écrire le quotient de réaction en faisant apparaître la pression totale, puis compter les moles de gaz de chaque côté de l'équation.

> [!INDICATION]
> Comparer le quotient de réaction après la baisse de pression à la constante d'équilibre.

#### Solution

Le quotient de réaction de (5) s'écrit, l'activité du solide valant 1 et celle d'un gaz $x_i P/P^\circ$ :

$$Q_r = \frac{x_{\mathrm{N_2}}^{2}\,x_{\mathrm{CO_2}}^{6}\,x_{\mathrm{H_2O}}^{6}}{x_{\mathrm{O_2}}^{9}}\left(\frac{P}{P^\circ}\right)^{5}$$

L'exposant 5 est la variation de la quantité de gaz : $2 + 6 + 6 - 9 = 5$. Partant d'un état d'équilibre ($Q_r = K^\circ$), une diminution de $P$ à température et composition fixées diminue $Q_r$, alors que $K^\circ$, qui ne dépend que de la température, est inchangée. On a alors $Q_r < K^\circ$ : **l'équilibre est déplacé dans le sens direct**, celui de la combustion (sens qui augmente la quantité de gaz).

La baisse de pression favorise donc la combustion : **le réchaud reste performant en altitude**, comme l'annonce le document 2.

> [!PIEGE]
> La pression modifie le quotient de réaction, jamais la constante d'équilibre, qui ne dépend que de la température.

### Q33

> [!INDICATION]
> Masse totale de combustible, en kilogrammes, multipliée par le pouvoir calorifique du document 2.

#### Solution

Deux tablettes représentent $m = 8\ \mathrm{g} = 8\cdot10^{-3}\ \mathrm{kg}$ de combustible :

$$E = m\times PC = 8\cdot10^{-3}\times 31\cdot10^{6} = 2{,}48\cdot10^{5}\ \mathrm{J}$$

$$\boxed{E \approx 2\cdot10^{5}\ \mathrm{J}}$$

### Q34

> [!INDICATION]
> Transformation monobare : quelle fonction d'état relie directement le premier principe au transfert thermique ?

> [!INDICATION]
> L'eau liquide est une phase condensée : sa variation d'enthalpie ne dépend que de la variation de température.

#### Solution

Système : la masse $m_{\text{eau}} = \mu_{\text{eau}} V$ d'eau liquide, fermé. La transformation est monobare, avec équilibre mécanique dans les états initial et final, et seules les forces de pression travaillent : le premier principe s'écrit $\Delta H = Q$. L'eau liquide est une phase condensée de capacité thermique massique constante, donc $\Delta H = m_{\text{eau}} c_{\text{eau}}(T_2 - T_1)$ :

$$\boxed{Q = \mu_{\text{eau}}\,V\,c_{\text{eau}}\,(T_2 - T_1)}$$

Application numérique : $Q = 1{,}0\times0{,}25\times4{,}2\times80 = 84\ \mathrm{kJ}$.

$$\boxed{Q \approx 8\cdot10^{4}\ \mathrm{J}}$$

### Q35

> [!INDICATION]
> Un rendement est le rapport de l'énergie utile (Q34) à l'énergie fournie (Q33).

#### Solution

Le rendement est le rapport de l'énergie reçue par l'eau à l'énergie libérée par la combustion des deux tablettes :

$$\eta = \frac{Q}{E} = \frac{84}{248} \approx 0{,}34$$

$$\boxed{\eta \approx 0{,}3}$$

Le fournisseur compte donc sur un rendement d'environ 30 % : les deux tiers de l'énergie libérée sont perdus (air ambiant, casserole, rayonnement).

> [!PIEGE]
> Faire le rapport avec les valeurs non arrondies (84 kJ et 248 kJ) : avec les valeurs à un chiffre significatif, on trouverait 0,4.

### Q36

> [!INDICATION]
> Même raisonnement qu'en Q34, mais la température ne varie pas : quelle donnée relie la variation d'enthalpie à la masse vaporisée ?

> [!INDICATION]
> Pour le commentaire, comparer le résultat à celui de Q34.

#### Solution

Système : la masse $m' = \mu_{\text{eau}} V'$ d'eau, fermé. Le changement d'état se fait à pression constante (1 bar) et à température constante (100 °C). La transformation est monobare, donc $Q' = \Delta H$, et la variation d'enthalpie lors de la vaporisation est $m'\ell_V$ :

$$\boxed{Q' = \mu_{\text{eau}}\,V'\,\ell_V}$$

Application numérique : $Q' = 1{,}0\times0{,}05\times2{,}3\cdot10^{3} = 115\ \mathrm{kJ}$.

$$\boxed{Q' \approx 1\cdot10^{5}\ \mathrm{J}}$$

Commentaire : vaporiser seulement 50 mL d'eau (un cinquième du volume) demande plus d'énergie que porter les 250 mL de 20 °C à 100 °C (84 kJ). Maintenir l'ébullition coûte très cher en combustible.

### Q37

> [!INDICATION]
> S'appuyer sur Q36 : quel phénomène, à la surface de l'eau, emporte beaucoup d'énergie ?

#### Solution

Le couvercle limite les pertes d'énergie et de matière vers l'air ambiant : l'eau chauffe plus vite et on consomme moins de combustible. Le phénomène en partie évité est **l'évaporation** (vaporisation de l'eau à la surface libre), très coûteuse en énergie d'après Q36 : la vapeur retenue se condense sous le couvercle et retombe dans la casserole. Le couvercle réduit aussi les pertes thermiques par convection au-dessus de la surface de l'eau.

**II.2 — Utilisation du réchaud en altitude**

### Q38

> [!INDICATION]
> Quels sont les deux principaux constituants de l'air ?

#### Solution

L'air est composé presque exclusivement de diazote $\mathrm{N_2}$ (environ 80 %) et de dioxygène $\mathrm{O_2}$ (environ 20 %), deux molécules diatomiques.

### Q39

> [!INDICATION]
> Écrire l'équation d'état du gaz parfait en remplaçant la quantité de matière par le rapport masse sur masse molaire.

#### Solution

L'équation d'état du gaz parfait, pour une masse $m$ d'air occupant le volume $V$, s'écrit $pV = \dfrac{m}{M_{air}}RT_o$. Avec $\mu_{air} = m/V$ :

$$\boxed{\mu_{air} = \frac{p\,M_{air}}{R\,T_o}}$$

### Q40

> [!INDICATION]
> Reporter l'expression de Q39 dans la relation (6) et identifier avec la forme (7).

#### Solution

On reporte dans la relation (6) :

$$\frac{dp}{dz} = -\frac{M_{air}\,g}{R\,T_o}\,p$$

soit $\dfrac{dp}{dz} + \dfrac{p}{D} = 0$ avec :

$$\boxed{D = \frac{R\,T_o}{M_{air}\,g}}$$

### Q41

> [!INDICATION]
> Dans une somme, tous les termes ont la même dimension : comparer $p/D$ et $dp/dz$.

> [!INDICATION]
> Pour l'expression de $D$, décomposer le joule en unités de base.

#### Solution

*Avec l'équation différentielle.* Les deux termes de (7) ont la même dimension : $p/D$ est homogène à $dp/dz$, c'est-à-dire à une pression divisée par une longueur. Donc $D$ est une longueur.

*Avec l'expression.* $R$ s'exprime en $\mathrm{J\cdot K^{-1}\cdot mol^{-1}} = \mathrm{kg\cdot m^{2}\cdot s^{-2}\cdot K^{-1}\cdot mol^{-1}}$, $T_o$ en K, $M_{air}$ en $\mathrm{kg\cdot mol^{-1}}$ et $g$ en $\mathrm{m\cdot s^{-2}}$ :

$$[D] = \frac{\mathrm{kg\cdot m^{2}\cdot s^{-2}\cdot mol^{-1}}}{\mathrm{kg\cdot mol^{-1}\cdot m\cdot s^{-2}}} = \mathrm{m}$$

$$\boxed{D \text{ s'exprime en mètres}}$$

### Q42

> [!INDICATION]
> Équation différentielle linéaire du premier ordre à coefficients constants : forme de la solution, puis condition en $z = 0$.

#### Solution

L'équation (7) est linéaire, du premier ordre, à coefficients constants ; sa solution est $p(z) = A\,e^{-z/D}$. La condition $p(0) = p_o$ donne $A = p_o$ :

$$\boxed{p(z) = p_o\,\exp\left(-\frac{z}{D}\right)}$$

Comme $D > 0$, $p$ est une fonction décroissante de $z$ : la pression diminue bien avec l'altitude.

### Q43

> [!INDICATION]
> Calculer le rapport $z/D$, puis lire la valeur de l'exponentielle sur le graphe de l'annexe.

#### Solution

$$p = p_o\exp\left(-\frac{2}{8}\right) = p_o\exp(-0{,}25)$$

Le graphe de l'annexe donne $\exp(-0{,}25) \approx 0{,}78$, d'où :

$$\boxed{p \approx 0{,}8\ \mathrm{bar}}$$

### Q44

> [!INDICATION]
> Chaque courbe correspond à un changement d'état. Le solide se trouve aux basses températures, le gaz aux basses pressions.

#### Solution

Le diagramme comporte trois courbes d'équilibre issues d'un même point, qui délimitent trois domaines :

| Courbe issue du point commun | Équilibre | Domaines séparés |
|---|---|---|
| très pentue, vers le haut, de pente négative | fusion (solide-liquide) | solide à gauche, liquide à droite |
| vers la droite et le haut | vaporisation (liquide-vapeur) | liquide au-dessus, gaz en dessous |
| vers la gauche et le bas | sublimation (solide-vapeur) | solide au-dessus, gaz en dessous |

Le solide occupe donc la zone des basses températures (à gauche), le liquide la zone située entre les courbes de fusion et de vaporisation (en haut), le gaz la zone des basses pressions (en bas et à droite). **Le point d'intersection des trois courbes est le point triple**, seul état où les trois phases coexistent.

### Q45

> [!INDICATION]
> Sur quelle courbe du diagramme se trouve le point représentatif de l'eau pendant l'ébullition ? Quel est son sens de variation ?

#### Solution

L'ébullition a lieu lorsque le point représentatif de l'eau est sur la courbe de vaporisation, c'est-à-dire lorsque la pression de vapeur saturante est égale à la pression atmosphérique : $p_s(T_{\text{éb}}) = p$. Cette courbe est croissante. En altitude, la pression atmosphérique est plus faible : le point de la courbe de vaporisation d'ordonnée $p$ a une abscisse plus petite. **La température d'ébullition diminue avec l'altitude.**

### Q46

> [!INDICATION]
> Reporter la pression trouvée en Q43 sur l'axe vertical de la figure 4 et lire la température correspondante.

#### Solution

À 2 km d'altitude, $p \approx 0{,}8\ \mathrm{bar}$ (Q43). Sur la figure 4, la pression de vapeur saturante vaut 0,8 bar pour :

$$\boxed{\theta_{\text{éb}} \approx 93\ ^\circ\mathrm{C}}$$

soit environ 90 °C. L'eau bouillante est moins chaude qu'au niveau de la mer : **la cuisson des aliments est plus longue en altitude.**

**II.3 — Rendre l'eau potable**

### Q47

> [!INDICATION]
> Se demander, pour chaque grandeur, quelle précision est réellement nécessaire : « 5 mL » et « 1,00 g » ne sont pas écrits avec le même nombre de chiffres.

#### Solution

- Pour les 5 mL d'eau purifiée : une **éprouvette graduée** de 10 mL. Ce volume ne demande pas une grande précision, puisqu'on complète ensuite avec de l'eau purifiée jusqu'à 100,0 g.
- Pour le diiode (1,00 g) et l'iodure de potassium (0,60 g) : une **balance de précision** au centième de gramme, une spatule et une coupelle de pesée en verre (le document 5 demande des récipients en verre).

### Q48

> [!INDICATION]
> Relever, dans le document 4, le mot qui caractérise l'action du diiode sur les protéines.

#### Solution

D'après le document 4, l'action du diiode « est due à son pouvoir oxydant » sur les protéines des micro-organismes : ce sont des **réactions d'oxydoréduction**, dans lesquelles le diiode est l'oxydant.

### Q49

> [!INDICATION]
> Une transformation chimique n'est pas forcément instantanée : raisonner sur la vitesse de réaction.

> [!INDICATION]
> Quelle grandeur de la loi de vitesse dépend de la température ?

#### Solution

Les réactions de désinfection ne sont pas instantanées : ce sont des transformations lentes, et il faut attendre que leur avancement soit suffisant pour que les micro-organismes soient détruits. La température est un facteur cinétique : elle agit sur la **constante de vitesse** $k$ de la réaction, qui diminue quand la température diminue (loi d'Arrhenius). La vitesse de réaction est alors plus faible et le temps de contact nécessaire plus long.

### Q50

> [!INDICATION]
> Déterminer le nombre d'oxydation de l'iode dans chacune des deux espèces du couple, puis écrire la demi-équation.

#### Solution

Dans le corps simple $\mathrm{I_2}$, le nombre d'oxydation de l'iode est 0. Dans l'ion monoatomique $\mathrm{I^-}$, il est égal à la charge, soit $-\mathrm{I}$. La demi-équation du couple s'écrit :

$$\mathrm{I_2} + 2\,e^- = 2\,\mathrm{I^-}$$

Le nombre d'oxydation de l'iode diminue de 0 à $-\mathrm{I}$ : le diiode capte des électrons, il est réduit. **Le diiode est donc l'oxydant du couple** : il oxyde les espèces avec lesquelles il réagit.

### Q51

> [!INDICATION]
> Dans un dosage, la solution titrante est dans la burette et la solution à doser dans le récipient placé dessous : relire le protocole du document 6.

#### Solution

Description du montage :

- une **burette graduée**, fixée sur un support, contient la solution titrante de **thiosulfate de sodium** à $0{,}1\ \mathrm{mol\cdot L^{-1}}$ ;
- sous la burette, la **fiole conique** (erlenmeyer) contient la solution titrée : les 10,00 g d'**alcool iodé**, 20 mL d'eau, 1 mL d'acide sulfurique dilué et la solution d'amidon ;
- la fiole conique est posée sur un agitateur magnétique et contient un barreau aimanté.

**L'alcool iodé est dans la fiole conique, la solution de thiosulfate de sodium dans la burette.**

### Q52

> [!INDICATION]
> Écrire la demi-équation de chaque couple, puis les combiner pour éliminer les électrons.

> [!INDICATION]
> Pour le caractère total, comparer les potentiels standard des deux couples.

#### Solution

Les demi-équations des deux couples sont :

$$\mathrm{I_2} + 2\,e^- = 2\,\mathrm{I^-}$$

$$2\,\mathrm{S_2O_3^{2-}} = \mathrm{S_4O_6^{2-}} + 2\,e^-$$

d'où la réaction de dosage :

$$\boxed{\mathrm{I_2} + 2\,\mathrm{S_2O_3^{2-}} \longrightarrow 2\,\mathrm{I^-} + \mathrm{S_4O_6^{2-}}}$$

Le diiode est l'oxydant du couple de potentiel standard le plus élevé (0,62 V) et l'ion thiosulfate le réducteur du couple de potentiel standard le plus faible (0,08 V). L'écart, 0,54 V, est grand : la constante d'équilibre est très supérieure à 1 et **la réaction est totale**.

### Q53

> [!INDICATION]
> Utiliser la donnée sur la couleur de la solution d'amidon : quelle espèce disparaît à l'équivalence ?

#### Solution

L'équivalence est repérée par un changement de couleur, grâce à la solution d'amidon. Avant l'équivalence, la fiole conique contient encore du diiode : la solution est bleue. À l'équivalence, tout le diiode a été consommé et les autres espèces ($\mathrm{I^-}$, $\mathrm{S_2O_3^{2-}}$, $\mathrm{S_4O_6^{2-}}$) sont incolores : **la solution passe du bleu à l'incolore**, à la goutte près.

### Q54

> [!INDICATION]
> Revenir à la définition de l'équivalence et aux coefficients stœchiométriques de la réaction de Q52.

#### Solution

À l'équivalence, les réactifs ont été introduits dans les proportions stœchiométriques de la réaction de dosage :

$$n(\mathrm{I_2}) = \frac{n(\mathrm{S_2O_3^{2-}})_{\text{versé}}}{2}$$

$$\boxed{n(\mathrm{I_2}) = \frac{C\,V'}{2}}$$

avec $C$ en $\mathrm{mol\cdot L^{-1}}$ et $V'$ en litres.

> [!PIEGE]
> Il faut deux ions thiosulfate pour une molécule de diiode : le facteur 1/2 porte sur la quantité de thiosulfate, pas sur celle de diiode.

### Q55

> [!INDICATION]
> La donnée est la masse molaire de l'atome d'iode : combien d'atomes contient une molécule de diiode ?

#### Solution

La masse molaire du diiode est $M(\mathrm{I_2}) = 2M(\mathrm{I})$ :

$$\boxed{m' = 2\,M(\mathrm{I})\,n(\mathrm{I_2})}$$

### Q56

> [!INDICATION]
> Combiner Q54 et Q55, puis écrire la teneur comme un pourcentage massique.

> [!INDICATION]
> Attention aux unités de la formule du document 6 : le volume $V$ y est en millilitres.

#### Solution

D'après Q54 et Q55 :

$$m' = 2\,M(\mathrm{I})\times\frac{C\,V'}{2} = M(\mathrm{I})\,C\,V'$$

Le volume $V$ du document 6 est en millilitres : $V' = V\cdot10^{-3}$. Avec $M(\mathrm{I}) = 126{,}9\ \mathrm{g\cdot mol^{-1}}$, la masse en grammes est :

$$m' = 126{,}9\cdot10^{-3}\times C\times V$$

La teneur est le pourcentage massique de diiode, soit la masse de diiode (en g) pour 100 g d'alcool iodé :

$$\text{teneur} = 100\times\frac{m'}{m} = \frac{100\times126{,}9\cdot10^{-3}\times C\times V}{m}$$

$$\boxed{\text{teneur} = \frac{V\times C\times12{,}69}{m}}$$

On retrouve aussi l'indication du document : pour $V = 1\ \mathrm{mL}$ et $C = 0{,}1\ \mathrm{mol\cdot L^{-1}}$, $m' = 12{,}69\ \mathrm{mg}$.

> [!METHODE]
> Face à une formule « pratique » d'un protocole, on repart de la relation à l'équivalence et on suit les unités : le coefficient numérique (ici 12,69) regroupe la masse molaire, les conversions et le facteur 100 du pourcentage.

### Q57

> [!INDICATION]
> Utiliser la relation $m' = M(\mathrm{I})\,C\,V'$ établie en Q56, ou la correspondance du document 6 entre 1 mL de thiosulfate et 12,69 mg de diiode.

#### Solution

Avec $V = 10{,}1\ \mathrm{mL}$ et $C = 0{,}1\ \mathrm{mol\cdot L^{-1}}$ :

$$m' = M(\mathrm{I})\,C\,V' = 126{,}9\times0{,}1\times10{,}1\cdot10^{-3} = 0{,}128\ \mathrm{g}$$

$$\boxed{m' \approx 0{,}13\ \mathrm{g}}$$

La prise d'essai de 10,00 g contient 0,13 g de diiode (teneur de 1,3 %).

### Q58

> [!INDICATION]
> Calculer le volume de dix gouttes, puis la masse d'alcool iodé correspondante en prenant une masse volumique voisine de celle de l'eau.

> [!INDICATION]
> Appliquer ensuite la teneur déduite de Q57.

#### Solution

Dix gouttes représentent un volume $10\,V_g = 0{,}5\ \mathrm{mL}$. En assimilant la masse volumique de l'alcool iodé à celle de l'eau ($1\ \mathrm{g\cdot mL^{-1}}$), cela correspond à environ 0,5 g d'alcool iodé. D'après Q57, 10,00 g d'alcool iodé contiennent 0,128 g de diiode :

$$m(\mathrm{I_2}) \approx 0{,}5\times\frac{0{,}128}{10{,}00} = 6{,}4\cdot10^{-3}\ \mathrm{g}$$

$$\boxed{m(\mathrm{I_2}) \approx 6\ \mathrm{mg}}$$

## Partie III — Beauté de la nature

Une couche mince réfléchit deux rayons parallèles qui interfèrent : la différence de marche, donnée par l'énoncé, dépend de l'angle et de la longueur d'onde, ce qui explique les irisations.

### Q59

> [!INDICATION]
> Le rayon (a) est un rayon réfléchi : appliquer la loi de Snell-Descartes correspondante.

#### Solution

Le rayon (a) est le rayon réfléchi en $I$. D'après la loi de Snell-Descartes de la réflexion, le rayon réfléchi est dans le plan d'incidence et l'angle de réflexion est égal à l'angle d'incidence :

$$\boxed{\beta = \alpha}$$

### Q60

> [!INDICATION]
> Que se passe-t-il quand la lumière traverse la surface de séparation de deux milieux d'indices différents ?

#### Solution

En $I$, la lumière passe de l'air, d'indice $n_o$, au matériau $c_1$, d'indice $n \neq n_o$ : le rayon transmis est dévié. C'est le phénomène de **réfraction**, décrit par la loi de Snell-Descartes :

$$n_o\sin\alpha = n\sin\varphi$$

Comme $n \neq n_o$, on a $\varphi \neq \alpha$.

### Q61

> [!INDICATION]
> Rappeler les conditions de cohérence de deux ondes (fréquence, déphasage), puis vérifier qu'elles sont remplies ici.

#### Solution

Deux ondes lumineuses interfèrent si elles se superposent et si elles sont cohérentes : même fréquence (ondes synchrones) et déphasage constant au cours du temps. En pratique, elles doivent provenir d'une même source.

Ici, les rayons (a) et (b) sont issus du même rayon incident monochromatique, divisé en $I$ : ils ont la même longueur d'onde et leur déphasage, fixé par la différence de marche $\delta$, est constant. Parallèles, ils se superposent à l'infini (ou sur la rétine de l'œil qui observe) : ils interfèrent.

### Q62

> [!INDICATION]
> Il s'agit de la formule de Fresnel pour deux ondes de même intensité : définir chaque notation employée.

#### Solution

On note $I_0$ l'intensité lumineuse du rayon (a) seul, égale à celle du rayon (b) seul, $\delta$ la différence de marche entre (a) et (b), $\lambda$ la longueur d'onde dans le vide et $\Delta\phi = 2\pi\delta/\lambda$ le déphasage entre les deux ondes. La formule de Fresnel donne l'intensité résultante :

$$\boxed{I = 2I_0\left[1 + \cos\left(\frac{2\pi\delta}{\lambda}\right)\right]}$$

### Q63

> [!INDICATION]
> Il faut exprimer $\cos\varphi$ en fonction de $\alpha$ : utiliser la loi de la réfraction en $I$ et la relation entre sinus et cosinus.

#### Solution

La loi de la réfraction en $I$ donne $\sin\varphi = \dfrac{n_o}{n}\sin\alpha$. L'angle $\varphi$ est compris entre 0 et $\pi/2$, donc $\cos\varphi > 0$ :

$$\cos\varphi = \sqrt{1 - \sin^{2}\varphi} = \sqrt{1 - \frac{n_o^{2}\sin^{2}\alpha}{n^{2}}} = \frac{1}{n}\sqrt{n^{2} - n_o^{2}\sin^{2}\alpha}$$

On reporte dans la relation (8) :

$$\boxed{\delta = 2e\sqrt{n^{2} - n_o^{2}\sin^{2}\alpha} + \frac{\lambda}{2}}$$

### Q64

> [!INDICATION]
> Pour quelles valeurs du déphasage l'intensité de Q62 est-elle maximale ?

#### Solution

D'après Q62, l'intensité est maximale, égale à $4I_0$, lorsque le cosinus vaut 1 :

$$\frac{2\pi\delta}{\lambda} = 2p\pi \quad (p \text{ entier})$$

$$\boxed{\delta = p\lambda}$$

Les deux ondes sont alors en phase : on voit de la lumière dans la direction $\beta = \alpha$ correspondante. **Les interférences sont dites constructives.**

### Q65

> [!INDICATION]
> Pour un angle donné, écrire la condition $\delta = p\lambda$ avec l'expression (9) et en tirer les longueurs d'onde renforcées.

> [!INDICATION]
> Ces longueurs d'onde dépendent-elles de l'angle d'observation ?

#### Solution

En lumière blanche, pour une direction d'observation $\beta = \alpha$ donnée, seules les longueurs d'onde vérifiant $\delta = p\lambda$ sont réfléchies avec une intensité maximale. D'après (9), cette condition s'écrit $2e\sqrt{n^{2} - n_o^{2}\sin^{2}\beta} = \left(p - \tfrac{1}{2}\right)\lambda$, soit :

$$\boxed{\lambda_p = \frac{2e\sqrt{n^{2} - n_o^{2}\sin^{2}\beta}}{p - \frac{1}{2}}}$$

avec $p$ entier supérieur ou égal à 1. Les longueurs d'onde voisines de celles pour lesquelles $\delta = \left(p + \tfrac{1}{2}\right)\lambda$ sont au contraire éteintes. Les longueurs d'onde $\lambda_p$ renforcées dépendent de $\beta$ : quand l'angle d'observation change, ce ne sont plus les mêmes radiations du spectre visible qui dominent dans la lumière réfléchie, et **la couleur observée change**.

> [!PIEGE]
> Le terme $\lambda/2$ de la différence de marche dépend lui aussi de la longueur d'onde : il faut le regrouper avec $p\lambda$ avant d'isoler $\lambda$.

### Q66

> [!INDICATION]
> Dans l'expression (9), quelle grandeur caractérise le milieu extérieur à la couche ?

#### Solution

Le paramètre modifié est **l'indice $n_o$ du milieu extérieur**, qui passe de celui de l'air à celui de l'eau. Dans une direction donnée, la quantité $2e\sqrt{n^{2} - n_o^{2}\sin^{2}\alpha}$ est modifiée (elle diminue quand $n_o$ augmente). Les longueurs d'onde $\lambda_p$ des interférences constructives (Q65) ne sont donc plus les mêmes : **la couleur observée dans cette direction change**.

### Q67

> [!INDICATION]
> Écrire la condition d'interférences constructives de Q65 dans chacun des deux milieux, avec la longueur d'onde de la couleur observée.

> [!INDICATION]
> Faire le compte des inconnues : l'épaisseur et les deux ordres d'interférence, qui sont des entiers.

#### Solution

On écrit la condition d'interférences constructives de Q65 pour $\beta = 30^\circ$, avec $\sin^{2}30^\circ = 0{,}25$, dans chacun des deux milieux :

$$2e\sqrt{n^{2} - 1{,}0^{2}\times0{,}25} = \left(p - \tfrac{1}{2}\right)\lambda_{\text{bleu}}$$

$$2e\sqrt{n^{2} - 1{,}4^{2}\times0{,}25} = \left(p' - \tfrac{1}{2}\right)\lambda_{\text{vert}}$$

où $p$ et $p'$ sont des entiers. Les longueurs d'onde du bleu (environ 450 nm) et du vert (environ 530 nm) sont connues, ainsi que $n$. Le rapport des deux relations ne contient plus $e$ : il fixe les ordres entiers $p$ et $p'$ compatibles. Chacune des relations donne alors l'épaisseur :

$$\boxed{e = \frac{\left(p - \frac{1}{2}\right)\lambda_{\text{bleu}}}{2\sqrt{n^{2} - 0{,}25}}}$$

Remarque : à ordre fixé, $\lambda_p$ diminue quand $n_o$ augmente ; le passage du bleu au vert correspond donc à un ordre plus petit dans l'acétone ($p' < p$).

### Q68

> [!INDICATION]
> Deux ondes n'interfèrent que si elles proviennent du même train d'onde : comparer la différence de marche à la longueur de cohérence de la lumière solaire.

#### Solution

Les rayons (a) et (b) n'interfèrent que s'ils proviennent du même train d'onde, donc si la différence de marche $\delta \approx 2ne\cos\varphi$ reste inférieure à la longueur de cohérence de la lumière, qui est très courte pour la lumière du soleil (de l'ordre du micromètre). Si $e$ est grande, $\delta$ dépasse cette longueur : les deux ondes ne sont plus cohérentes, leurs intensités s'ajoutent simplement et il n'y a plus d'interférences.

Autre façon de le dire : quand $e$ est grande, un très grand nombre de longueurs d'onde $\lambda_p$, réparties dans tout le spectre visible, vérifient $\delta = p\lambda$. Aucune couleur n'est privilégiée : la lumière réfléchie reste blanche et la structure ne paraît plus colorée.

## Bilan

Résultats à retenir :

- **Énergie et marche** : la réaction du sol ne travaille pas ; $\Delta E_m = mgh$ ne dépend que du dénivelé ($6\cdot10^{5}\ \mathrm{J}$ pour 60 kg et 1 km, soit 5 % de la dépense quotidienne).
- **Gravitation** : symétries et invariances donnent $\vec{\mathcal{G}} = \mathcal{G}_r(r)\,\vec{e}_r$ ; le théorème de Gauss donne $\vec{\mathcal{G}} = -(GM_T/r^{2})\,\vec{e}_r$ hors de la Terre ; la variation relative sur 1 km, $2a/R_T \approx 3\cdot10^{-4}$, est négligeable.
- **Pendule pesant** : théorème du moment cinétique ou conservation de l'énergie mécanique, puis $T = 2\pi\sqrt{J/(m_o g d')} = 2\pi\sqrt{2kd/g}$ ; la vitesse naturelle de marche varie comme $\sqrt{d}$.
- **Thermochimie** : loi de Hess, $\Delta_r H^\circ \approx -4\cdot10^{3}\ \mathrm{kJ\cdot mol^{-1}}$, $PC = -\Delta_r H^\circ/M_h \approx 3\cdot10^{1}\ \mathrm{MJ\cdot kg^{-1}}$ ; bilans monobares $Q = \Delta H$ pour le chauffage (84 kJ) et la vaporisation (115 kJ) ; rendement espéré d'environ 30 %.
- **Atmosphère isotherme et changement d'état** : $p(z) = p_o e^{-z/D}$ avec $D = RT_o/(M_{air}g)$ ; 0,8 bar et ébullition vers 93 °C à 2 km.
- **Oxydoréduction et dosage** : $\mathrm{I_2} + 2\,\mathrm{S_2O_3^{2-}} \to 2\,\mathrm{I^-} + \mathrm{S_4O_6^{2-}}$, équivalence repérée par l'amidon, $n(\mathrm{I_2}) = CV'/2$, 0,13 g de diiode dans la prise d'essai et environ 6 mg ingérés par litre d'eau traitée.
- **Interférences par une couche mince** : $\beta = \alpha$, réfraction $n_o\sin\alpha = n\sin\varphi$, formule de Fresnel, interférences constructives pour $\delta = p\lambda$ ; la couleur dépend de l'angle d'observation et de l'indice du milieu extérieur.

Méthodes transposables à d'autres sujets :

- déterminer un champ par symétries, invariances puis théorème de Gauss (Q9 à Q13), comme en électrostatique ;
- obtenir l'équation d'un oscillateur par le théorème du moment cinétique et la retrouver en dérivant l'énergie mécanique (Q19 à Q23) ;
- rédiger un bilan enthalpique monobare : système, transformation, $\Delta H = Q$, expression de $\Delta H$ (Q30, Q34, Q36) ;
- discuter un déplacement d'équilibre en comparant $Q_r$ à $K^\circ$ (Q32) ;
- exploiter une équivalence de dosage en suivant les unités jusqu'à la formule pratique du protocole (Q54 à Q57) ;
- mener une application numérique sans calculatrice : puissances de dix regroupées, rapports simplifiés, arrondi final seulement.

Prérequis à revoir : puissance et travail d'une force, moment d'une force par rapport à un axe, premier principe et enthalpie, loi de Hess, statique des fluides, nombres d'oxydation et potentiels standard, lois de Snell-Descartes, formule de Fresnel.
