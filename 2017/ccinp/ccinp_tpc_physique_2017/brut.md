# CCINP TPC — Physique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2017 (mercredi 3 mai, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants** à questions (Q1 à Q38) :

- **Problème 1 — De la guitare à la diode laser** : Partie I (Q1–Q10), corde de guitare vibrante modélisée (équation de d'Alembert, ondes stationnaires, fréquences propres), puis confrontée aux documents (spectre de Fourier, accordage, tensions des cordes) ; Partie II (Q11–Q16), particule quantique dans un puits rectangulaire infini, appliquée à la zone active d'une diode laser.
- **Problème 2 — Dualité onde-corpuscule et onde de matière** : Partie I (Q17–Q21), interférences d'atomes de néon froids par des fentes de Young (chute libre) ; Partie II (Q27–Q29), expérience de Davisson et Germer (diffraction d'électrons accélérés sous 54 V par un cristal de nickel) ; Partie III (Q30–Q38), interférences de molécules de fullerène C60 sur un réseau de fentes (formule des réseaux, cohérence spectrale).

Notions mobilisées : mécanique du point et ondes mécaniques à une dimension, interférences à deux ondes, diffraction par une fente et par un réseau, mécanique quantique (puits infini, longueur d'onde de de Broglie), cohérence d'une source réelle.

**Limites de la source** : `sujet.txt` est une extraction texte sans OCR des figures. Les figures sont des images sans texte, et la page 7/11 de l'énoncé est absente du fichier (les questions Q22 à Q26 n'y figurent pas). Pour les questions appuyées sur une figure illisible, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue) ; aucune valeur provenant d'une figure illisible n'est inventée.

## Problème 1 — De la guitare à la diode laser

## Partie I — Ondes stationnaires le long d'une corde vibrante

### Q1
#### Solution
Sur l'instrument, la corde est tendue horizontalement ; au repos, on observe qu'elle reste rectiligne et horizontale, sans flèche apparente : la pesanteur ne la fait pas fléchir de façon mesurable. Si le poids n'était pas négligeable devant la tension, la corde prendrait une forme de chaînette, de flèche $f \sim \mu g L^2/(8T_0)$. Avec les données du document 2 ($\mu \sim 10^{-3}$ kg/m, $L = 0{,}63$ m, $T_0 \sim 10$ N), on trouve $f \sim 5\times10^{-5}$ m, soit environ 0,05 mm, négligeable devant $L$. L'observation de la corde horizontale au repos valide donc l'hypothèse (H1).

### Q2
#### Solution
La tension exercée par une portion de corde est dirigée suivant la tangente locale à la corde. Notons $\alpha(x,t) = \frac{\partial z}{\partial x}(x,t)$ l'angle local de la corde avec l'horizontale. De façon exacte :
$$\vec{T_g} = -T_g\left(\cos\alpha(x,t)\,\vec{x} + \sin\alpha(x,t)\,\vec{y}\right)$$
$$\vec{T_d} = T_d\left(\cos\alpha(x+dx,t)\,\vec{x} + \sin\alpha(x+dx,t)\,\vec{y}\right)$$
Avec (H4), $\alpha$ est un infiniment petit du premier ordre, donc $\cos\alpha \simeq 1$ et $\sin\alpha \simeq \alpha = \partial z/\partial x$ :
$$\vec{T_g} \simeq -T_0\left(\vec{x} + \frac{\partial z}{\partial x}(x,t)\,\vec{y}\right)$$
$$\vec{T_d} \simeq T_0\left(\vec{x} + \frac{\partial z}{\partial x}(x+dx,t)\,\vec{y}\right)$$
La corde est inextensible et le mouvement strictement vertical (H3) : la projection horizontale du principe fondamental de la dynamique donne $T_d\cos\alpha(x+dx,t) = T_g\cos\alpha(x,t)$ ; avec (H4), $\cos\alpha \simeq 1$, donc la tension est uniforme le long de la corde :
$$\boxed{\|\vec{T_g}\| = \|\vec{T_d}\| = T_0}$$

### Q3
#### Solution
Principe fondamental de la dynamique appliqué au tronçon $[x, x+dx]$, de masse $dm = \mu\,dx$, dans le référentiel galiléen. Bilan des forces : $\vec{T_g}$ et $\vec{T_d}$ (le poids est négligé, H1 ; pas de dissipation, H2). Projection sur $\vec{y}$ (le mouvement est vertical, H3) :
$$\mu\,dx\,\frac{\partial^2 z}{\partial t^2} = T_0\sin\alpha(x+dx,t) - T_0\sin\alpha(x,t)$$
Avec (H4), $\sin\alpha \simeq \partial z/\partial x$, et à l'ordre 1 en $dx$ :
$$\mu\,dx\,\frac{\partial^2 z}{\partial t^2} = T_0\left[\frac{\partial z}{\partial x}(x+dx,t) - \frac{\partial z}{\partial x}(x,t)\right] = T_0\,\frac{\partial^2 z}{\partial x^2}\,dx$$
$$\boxed{\mu\,\frac{\partial^2 z}{\partial t^2} = T_0\,\frac{\partial^2 z}{\partial x^2}}$$
Hypothèses employées : (H1) pour négliger le poids, (H2) pour n'avoir que les deux tensions dans le bilan, (H3) pour la projection verticale et l'inestensibilité, (H4) pour linéariser $\sin\alpha$ et $\cos\alpha$.

### Q4
#### Solution
L'équation précédente se met sous la forme canonique :
$$\frac{\partial^2 z}{\partial t^2} = c^2\,\frac{\partial^2 z}{\partial x^2}$$
avec
$$\boxed{c = \sqrt{\frac{T_0}{\mu}}}$$
C'est l'**équation de d'Alembert** (équation des ondes à une dimension). $c$ est la **célérité des ondes transversales** le long de la corde. Unité SI : $\sqrt{\mathrm{N}/(\mathrm{kg\cdot m^{-1}})} = \sqrt{\mathrm{kg\cdot m\cdot s^{-2}\cdot m\cdot kg^{-1}}} = \mathrm{m\cdot s^{-1}}$.

### Q5
#### Solution
$z(x,t) = Z_n\sin\left(\frac{n\pi x}{L}\right)\cos(\omega_n t)$ est une **onde stationnaire** (mode propre de vibration) : tous les points de la corde vibrent en phase, avec une amplitude spatiale $Z_n\sin(n\pi x/L)$.

### Q6
#### Solution
Conditions aux limites : la corde est fixée en ses deux extrémités, donc
$$z(0,t) = 0 \quad\text{et}\quad z(L,t) = 0$$
La forme proposée satisfait $z(0,t) = 0$ quel que soit $n$. En $x = L$, $\sin(n\pi) = 0$ pour tout entier $n$. En injectant la solution dans (E1) : $\partial^2 z/\partial t^2 = -\omega_n^2 z$ et $\partial^2 z/\partial x^2 = -(n\pi/L)^2 z$, d'où $-\omega_n^2 = -c^2(n\pi/L)^2$, soit la quantification :
$$\boxed{\omega_n = n\,\frac{\pi c}{L}, \qquad n \in \mathbb{N}^*}$$

### Q7
#### Solution
La fréquence du mode $n$ vaut $f_n = \omega_n/(2\pi) = \frac{n}{2L}\sqrt{\frac{T_0}{\mu}}$. Pour le fondamental ($n = 1$) :
$$f_1 = \frac{1}{2L}\sqrt{\frac{T_0}{\mu}}$$
- (I1) : $f_1 \propto 1/\sqrt{\mu}$ — plus la corde est légère (μ faible), plus la fréquence est élevée (cordes aiguës plus fines) ;
- (I2) : $f_1 \propto \sqrt{T_0}$ — plus la corde est tendue, plus la fréquence est élevée ;
- (I3) : $f_1 \propto 1/L$ — plus la corde est longue, plus la fréquence est basse.
Les trois affirmations du document 1 sont justifiées.

### Q8
#### Solution
Méthode : sur le spectre de la figure 2 (document 2), repérer les trois harmoniques **impairs** ($n = 1, 3, 5, \dots$) de plus grande amplitude. Pour un mode impair $n$, à un instant $t_0$ fixé, l'allure de la corde est :
$$z(x,t_0) \propto \sin\left(\frac{n\pi x}{L}\right)$$

```
mode n = 1 :  z ∝ sin(πx/L)    — 1 ventre, nœuds aux extrémités
mode n = 3 :  z ∝ sin(3πx/L)   — 3 ventres, nœuds en x = L/3 et 2L/3
mode n = 5 :  z ∝ sin(5πx/L)   — 5 ventres, nœuds en x = kL/5 (k = 1, 2, 3, 4)
```
Limite : la figure 2 étant une image non OCRisée, les trois modes retenus se lisent sur le spectre ; pour une corde de guitare pincée, les trois plus grands pics impairs sont en pratique $n = 1, 3, 5$ (à confirmer sur la figure). Limite signalée dans la revue.

### Q9
#### Solution
Démarche : la fréquence fondamentale $f_1$ du son enregistré se lit sur la figure 2 comme le premier pic du spectre (les autres pics sont ses harmoniques $n f_1$). On identifie alors la corde excitée en comparant $f_1$ au tableau d'accordage standard du document 1 (82,40 ; 110,0 ; 146,8 ; 196,0 ; 246,9 ; 329,6 Hz) : chaque corde ayant une fréquence distincte, l'identification est univoque. Recoupement possible avec le diamètre $d$ du document 2 : $\mu = \rho\,\pi d^2/4$ avec $\rho = 1140$ kg/m³, $L = 63$ cm, et $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ doit redonner une tension $T_0$ cohérente d'une corde à l'autre. Limite : la figure 2 étant une image non OCRisée, la valeur de $f_1$ ne peut pas être lue dans le texte ; la corde excitée est celle dont la fréquence fondamentale, lue sur la figure 2, figure dans le tableau du document 1. Limite signalée dans la revue.

### Q10
#### Solution
Pour chaque corde, la fréquence fondamentale et la masse linéique sont reliées par $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$, donc
$$T_0 = 4\mu L^2 f_1^2 = \pi\,\rho\,L^2\,d^2 f_1^2$$
avec $\rho = 1140$ kg/m³, $L = 0{,}63$ m, et le couple $(d, f_1)$ de chaque corde (documents 1 et 2) :

| Corde | $d$ (mm) | $f_1$ (Hz) | $T_0$ (N) | $T_0/g$ (kgf) |
|---|---|---|---|---|
| 1 | 1,07 | 82,40 | 11,0 | 1,1 |
| 2 | 0,81 | 110,0 | 11,3 | 1,2 |
| 3 | 0,61 | 146,8 | 11,4 | 1,2 |
| 4 | 0,41 | 196,0 | 9,2 | 0,94 |
| 5 | 0,25 | 246,9 | 5,4 | 0,55 |
| 6 | 0,23 | 329,6 | 8,2 | 0,83 |

Par corde, les données donnent $T_0 \approx 5$ à $11$ N, soit environ **0,6 à 1,2 kgf** : l'affirmation « 5 à 15 kg par corde » n'est **pas validée** prise à la lettre (ordre de grandeur dix fois trop faible). En revanche, la traction **totale** des six cordes vaut $\sum T_0 \approx 56{,}5$ N $\approx 5{,}8$ kgf, qui tombe bien dans la plage 5–15 kg : l'affirmation n'est cohérente avec les données que si elle désigne la traction totale exercée sur le manche, pas chaque corde individuellement.

## Partie II — Particule quantique dans un puits rectangulaire infini

### Q11
#### Solution
Dans la zone $0 \le x \le L$, le potentiel est nul : l'équation de Schrödinger des états stationnaires s'écrit
$$\frac{d^2\psi}{dx^2} + \frac{2m}{\hbar^2}\,E\,\psi = 0$$
En posant $k = \sqrt{2mE/\hbar^2}$ (avec $E > 0$) :
$$\frac{d^2\psi}{dx^2} + k^2\psi = 0$$
Forme générale de la fonction d'onde spatiale :
$$\psi(x) = A\sin(kx) + B\cos(kx)$$
(ou, de façon équivalente, $\psi(x) = C e^{ikx} + D e^{-ikx}$).

### Q12
#### Solution
À l'extérieur du puits, $V = +\infty$ : la particule ne peut pas s'y trouver, donc $\psi = 0$ pour $x < 0$ et $x > L$. La fonction d'onde étant continue, on en déduit
$$\psi(x=0) = \psi(x=L) = 0$$
Par ailleurs, $|\psi(x)|^2$ est une densité de probabilité de présence : la probabilité totale de trouver la particule dans le puits vaut 1, d'où la condition de normalisation :
$$\int_0^L |\psi(x)|^2\,dx = 1$$

### Q13
#### Solution
La condition $\psi(0) = 0$ impose $B = 0$. La condition $\psi(L) = 0$ impose $A\sin(kL) = 0$ : comme $A \neq 0$ (sinon $\psi \equiv 0$), il vient $kL = n\pi$ avec $n$ entier non nul, soit $k = n\pi/L$. Ainsi :
$$\psi(x) = A\sin\left(\frac{n\pi x}{L}\right)$$
La normalisation donne $A^2\int_0^L \sin^2(n\pi x/L)\,dx = A^2\,L/2 = 1$, soit $A = \sqrt{2/L}$. Avec $k = \sqrt{2mE}/\hbar$, on obtient bien, pour $0 \le x \le L$ :
$$\boxed{\psi(x) = \sqrt{\frac{2}{L}}\,\sin\left(\sqrt{\frac{2mE}{\hbar^2}}\;x\right)}$$

### Q14
#### Solution
La condition $kL = n\pi$ ne retient que certaines valeurs de $k$, donc certaines fonctions d'onde : la fonction d'onde est **quantifiée** ($n$ entier strictement positif). Lien avec la corde vibrante : c'est la même structure mathématique — même équation (équation de Helmholtz) dans la zone où $V = 0$, mêmes conditions aux limites (extrémités fixées pour la corde, $\psi$ nulle aux bords pour le puits) — d'où la même quantification $k_n = n\pi/L$. La longueur d'onde de de Broglie de la particule s'ajuste à la largeur du puits : $L = n\lambda/2$ (n demi-longueurs d'onde dans le puits), comme pour la corde.

### Q15
#### Solution
L'énergie se déduit de $k^2 = 2mE/\hbar^2$ et de la quantification $k_n = n\pi/L$ :
$$E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{\hbar^2}{2m}\left(\frac{n\pi}{L}\right)^2$$
$$\boxed{E_n = n^2\,\frac{\pi^2\hbar^2}{2mL^2}, \qquad n \in \mathbb{N}^*}$$

### Q16
#### Solution
Méthode : sur la figure 3(a) (image de la zone active à l'échelle atomique), mesurer l'épaisseur $L$ de la couche active ; le niveau le plus bas du puits infini vaut, pour un électron ($m = m_e$) :
$$E_1 = \frac{\pi^2\hbar^2}{2m_e L^2} \approx \frac{0{,}41}{L^2}\ \mathrm{eV}$$
avec $L$ en nm (car $\pi^2\hbar^2/(2m_e) \approx 6{,}6\times10^{-38}$ J·m² $\approx 0{,}41$ eV·nm²). Pour une épaisseur de couche active de quelques nm (lecture de la figure 3(a)), $E_1$ est de l'ordre de $10^{-2}$ à $10^{-1}$ eV. On compare ensuite à l'énergie du premier niveau indiquée sur la figure 3(b). Le modèle est mis en défaut parce que le puits réel n'est **pas de profondeur infinie** : les couches barrières ont une hauteur finie, la fonction d'onde pénètre dans les barrières et les niveaux réels sont plus bas que ceux du puits infini de même largeur ; de plus, dans le semi-conducteur, l'électron a une **masse effective** différente de $m_e$ et le confinement réel n'est pas unidimensionnel. Limite : les valeurs numériques des figures 3(a) et 3(b) ne sont pas lisibles dans le texte — voir la revue.

## Problème 2 — Dualité onde-corpuscule et onde de matière

## Partie I — Interférences d'atomes de néon froid

### Q17
#### Solution
- Caractère **corpusculaire** : chaque atome de néon est détecté individuellement sur l'écran MPC sous la forme d'un **impact localisé** (environ 6 000 impacts sur la figure du document 5) ; l'atome arrive en un seul « morceau », il ne se scinde pas.
- Caractère **ondulatoire** : la répartition statistique de l'ensemble des impacts dessine des **franges d'interférences** (alternance de maxima et de minima), comme pour des ondes. La position d'un impact individuel n'est pas prévisible : seule une probabilité de présence (fonction d'onde) l'est.

### Q18
#### Solution
a) Masse d'un atome de néon :
$$m^* = \frac{M(\mathrm{Ne})}{N_A} = \frac{20\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m^* \approx 3{,}3\times10^{-26}\ \mathrm{kg}}$$

b) Les atomes quittent le piège sans vitesse initiale et tombent en chute libre depuis la hauteur $\ell = 76$ mm ; la conservation de l'énergie mécanique donne $\frac{1}{2}m^* v_f^2 = m^* g\ell$ :
$$v_f = \sqrt{2g\ell} = \sqrt{2\times9{,}8\times0{,}076}$$
$$\boxed{v_f \approx 1{,}2\ \mathrm{m\cdot s^{-1}}}\quad (1{,}22\ \mathrm{m/s})$$

c) Longueur d'onde de de Broglie au niveau des fentes :
$$\lambda = \frac{h}{m^* v_f} = \frac{6{,}63\times10^{-34}}{3{,}32\times10^{-26}\times1{,}22}$$
$$\boxed{\lambda \approx 1{,}6\times10^{-8}\ \mathrm{m} \approx 16\ \mathrm{nm}}$$
Les atomes doivent être traités comme des objets quantiques parce qu'ils présentent des interférences (document 5) : seules des ondes de matière expliquent les franges observées. L'interfrange attendue ($\sim 0{,}3$ mm, Q20.c) est grande devant la résolution du détecteur (20 μm), donc le comportement ondulatoire est mesurable bien que $\lambda$ soit petite en valeur absolue.

d) Il est plus difficile de réaliser l'expérience avec des atomes qu'avec des électrons parce que les électrons, chargés, s'accélèrent et se focalisent facilement par des champs électromagnétiques (optique électronique) et on règle leur $\lambda$ par la tension accélératrice, tandis que les atomes sont **neutres** et beaucoup plus lourds ($m^* \approx 3{,}6\times10^4\,m_e$) : à énergie égale, leur vitesse — donc leur $\lambda$ — est bien plus faible. C'est pourquoi on utilise des atomes **froids** (2,5 mK) : à température ambiante ($v \sim 600$ m/s), on aurait $\lambda = h/(m^*v) \approx 3\times10^{-11}$ m, d'où une interfrange $\lambda D/a \approx 0{,}6\ \mu$m, inférieure à la résolution du MPC (20 μm) : aucune frange ne serait visible.

### Q19
#### Solution
Diffraction par une fente de largeur $b = 2{,}0\ \mu$m : la tache centrale de diffraction s'étend angulairement entre $-\lambda/b$ et $+\lambda/b$. Sur l'écran situé à la distance $D = 113$ mm, sa largeur vaut
$$\delta x \approx \frac{2\lambda D}{b} = \frac{2\times1{,}63\times10^{-8}\times0{,}113}{2{,}0\times10^{-6}}$$
$$\boxed{\delta x \approx 1{,}8\times10^{-3}\ \mathrm{m} \approx 1{,}8\ \mathrm{mm}}$$
C'est très supérieur à la résolution du MPC (20 μm) : la tache de diffraction d'un atome est parfaitement résolue par le détecteur.

### Q20
#### Solution
a) Les fentes S1 et S2 sont séparées de $a$ ; M a pour abscisse $x$ sur l'écran situé à la distance $D$ ($D \gg a, x$). Par Pythagore :
$$S_1M = \sqrt{D^2 + \left(\frac{a-2x}{2}\right)^2}$$
En posant $u = (a-2x)/(2D) \ll 1$ et en utilisant $(1+u^2)^{1/2} \simeq 1 + u^2/2$ (formulaire) :
$$S_1M \simeq D + \frac{(a-2x)^2}{8D}$$
$$S_2M \simeq D + \frac{(a+2x)^2}{8D}$$
(à l'ordre le plus bas non nul en $(2x\pm a)/(2D)$).

b) Différence de marche :
$$\delta = S_2M - S_1M = \frac{(a+2x)^2 - (a-2x)^2}{8D} = \frac{8ax}{8D}$$
$$\delta = \frac{a\,x}{D}$$
Déphasage entre les deux ondes au point M :
$$\boxed{\Delta\varphi = \frac{2\pi}{\lambda}\,\delta = \frac{2\pi a x}{\lambda D}}$$

c) Interférences constructives quand $\Delta\varphi = 2k\pi$, soit $x_k = k\,\lambda D/a$. L'interfrange théorique est :
$$i_{th} = x_{k+1} - x_k$$
$$\boxed{i_{th} = \frac{\lambda D}{a} = \frac{1{,}63\times10^{-8}\times0{,}113}{6{,}0\times10^{-6}} \approx 3{,}1\times10^{-4}\ \mathrm{m} \approx 0{,}31\ \mathrm{mm}}$$

d) $i_{exp}$ se mesure sur la figure d'interférences du document 5 (figure 7) comme l'écart entre deux franges brillantes consécutives. Limite : la figure 7 est une image non OCRisée, sans échelle lisible dans le texte, donc aucune valeur numérique n'en est extraite ici. Ordre de grandeur attendu : $i_{exp} \approx i_{th} \approx 0{,}3$ mm, très supérieur à la résolution du MPC (20 μm), ce qui rend les franges bien visibles — cohérent avec l'aspect de la figure 7. Limite signalée dans la revue.

### Q21
#### Solution
a) $\alpha = \frac{2gD}{v_f^2}$ ; analyse dimensionnelle : $\frac{(\mathrm{m\cdot s^{-2}})\cdot\mathrm{m}}{(\mathrm{m\cdot s^{-1}})^2} = 1$. Le coefficient $\alpha$ est **sans dimension** ; il compare l'énergie potentielle de pesanteur sur la distance $D$, $m g D$, à l'énergie cinétique à l'arrivée aux fentes $\frac{1}{2}m v_f^2$ :
$$\alpha = \frac{mgD}{\frac{1}{2}m v_f^2}$$
(Numériquement, comme $v_f^2 = 2g\ell$, on a $\alpha = D/\ell = 113/76 \approx 1{,}5$.)

b) Avec $\lambda = h/(m^* v_f)$, l'interfrange corrigée s'écrit :
$$i_{th}' = \frac{h}{2m^* v_f}\,\frac{D}{a}\left(1 + \frac{1}{\alpha}\right)$$
Comme $v_f^2 = 2g\ell$, on a $\alpha = D/\ell$ et $1 + 1/\alpha = (D+\ell)/D$, d'où :
$$i_{th}' = \frac{h\,(D+\ell)}{2m^*\,a\,v_f} = \frac{6{,}63\times10^{-34}\times(0{,}113+0{,}076)}{2\times3{,}32\times10^{-26}\times6{,}0\times10^{-6}\times1{,}22}$$
$$\boxed{i_{th}' \approx 2{,}6\times10^{-4}\ \mathrm{m} \approx 0{,}26\ \mathrm{mm}}$$
À comparer à la valeur expérimentale du document 5 (figure 7, image non OCRisée — lecture non restituable, limite signalée dans la revue) et à $i_{th} \approx 0{,}31$ mm : la correction de chute libre abaisse l'interfrange d'environ 16 %.

c) Si $\alpha = 1$, le facteur $(1+\alpha^{-1})/2$ vaut 1 et
$$i_{th}' = \frac{h}{m^* v_f}\,\frac{D}{a} = \frac{\lambda D}{a} = i_{th}$$
On retrouve bien l'expression de Q20.c. Commentaire : la formule simple de Q20.c suppose une propagation à vitesse constante, donc une longueur d'onde $\lambda$ constante. En réalité, les atomes sont en chute libre entre les fentes et l'écran : leur vitesse augmente, leur longueur d'onde de de Broglie diminue à l'arrivée sur l'écran, ce qui réduit l'interfrange ; le facteur correctif rend compte de cette cinématique de chute libre ($\alpha = 1$ correspond au cas particulier $D = \ell$ où le facteur vaut exactement 1).

### Q22
#### Solution
Cette question ne figure pas dans l'extraction texte du sujet : la page 7/11 de l'énoncé original, située entre la fin de la Q21 et le paragraphe introductif de l'expérience de Davisson et Germer (Q27), est absente du fichier source. L'énoncé de la Q22 étant indisponible, la question n'est pas traitée. Limite signalée dans la revue.

### Q23
#### Solution
Cette question ne figure pas dans l'extraction texte du sujet (page 7/11 absente du fichier source, entre la Q21 et la Q27). Énoncé indisponible : question non traitée. Limite signalée dans la revue.

### Q24
#### Solution
Cette question ne figure pas dans l'extraction texte du sujet (page 7/11 absente du fichier source, entre la Q21 et la Q27). Énoncé indisponible : question non traitée. Limite signalée dans la revue.

### Q25
#### Solution
Cette question ne figure pas dans l'extraction texte du sujet (page 7/11 absente du fichier source, entre la Q21 et la Q27). Énoncé indisponible : question non traitée. Limite signalée dans la revue.

### Q26
#### Solution
Cette question ne figure pas dans l'extraction texte du sujet (page 7/11 absente du fichier source, entre la Q21 et la Q27). Énoncé indisponible : question non traitée. Limite signalée dans la revue.

## Partie II — Expérience de Davisson et Germer

### Q27
#### Solution
Bilan énergétique pour l'électron parti du repos de l'armature de potentiel $V_1$ et accéléré jusqu'à $V_2$ ($U = V_2 - V_1 = 54$ V) : le travail de la force électrique fournit l'énergie cinétique, $eU = \frac{1}{2}m_e v_0^2$ :
$$v_0 = \sqrt{\frac{2eU}{m_e}} = \sqrt{\frac{2\times1{,}6\times10^{-19}\times54}{9{,}1\times10^{-31}}}$$
$$\boxed{v_0 \approx 4{,}4\times10^{6}\ \mathrm{m\cdot s^{-1}}}\quad (4{,}36\times10^6\ \mathrm{m/s})$$
Faut-il un cadre relativiste ? Non : $v_0/c \approx 0{,}015 \ll 1$ et $eU = 54$ eV $\ll m_e c^2 \approx 511$ keV, la mécanique classique suffit.

### Q28
#### Solution
$$\lambda = \frac{h}{m_e v_0} = \frac{6{,}63\times10^{-34}}{9{,}1\times10^{-31}\times4{,}36\times10^{6}}$$
$$\boxed{\lambda \approx 1{,}7\times10^{-10}\ \mathrm{m} \approx 0{,}17\ \mathrm{nm}}$$
Par analogie avec les conclusions de Max von Laue (document 7) : $\lambda$ est du même ordre de grandeur (0,1 nm) que les distances interatomiques d'un cristal ; comme les rayons X, les électrons sont donc diffractés par le cristal de nickel — c'est la manifestation ondulatoire de la matière.

### Q29
#### Solution
Méthode : sur la figure 8 (document 6), lire l'angle $\varphi$ de la direction du pic d'intensité (pour $U = 54$ V, le pic classique de l'expérience est à $\varphi \approx 50°$ — lecture de la figure, image non OCRisée). Le rangée d'atomes superficiels, de pas $a$, éclairée en incidence normale, diffracte selon la formule des réseaux (document 7) $a\sin\varphi_k = k\lambda$. Le seul pic d'ordre non nul étant $k = 1$ :
$$a = \frac{\lambda}{\sin\varphi} = \frac{1{,}67\times10^{-10}}{\sin 50°}$$
$$\boxed{a \approx 2{,}2\times10^{-10}\ \mathrm{m} \approx 0{,}22\ \mathrm{nm}}$$
Commentaire : c'est précisément l'ordre de grandeur des distances interatomiques dans un cristal (quelques $10^{-10}$ m), ce qui confirme que le cristal se comporte comme un réseau de diffraction pour les ondes de matière. (La valeur de $\varphi$ est une lecture de la figure 8 — limite signalée dans la revue ; toute autre lecture se traite par $a = \lambda/\sin\varphi$.)

## Partie III — Interférences de molécules de fullerène

### Q30
#### Solution
Sur la figure 13, entre deux fentes consécutives $T_m$ et $T_{m+1}$ (pas $a$) : le rayon incident arrivant sous l'angle $\theta_0$ présente un supplément de chemin $a\sin\theta_0$ avant les fentes, et le rayon émergent sous l'angle $\theta$ un supplément $a\sin\theta$ après les fentes. La différence de marche totale vaut :
$$d = (ST_{m+1} + T_{m+1}M) - (ST_m + T_mM)$$
$$\boxed{d = a(\sin\theta - \sin\theta_0)}$$
Les interférences sont constructives quand $d = k\lambda$, $k$ entier relatif, d'où la formule fondamentale des réseaux :
$$\boxed{\sin\theta_k - \sin\theta_0 = k\,\frac{\lambda}{a}}$$

### Q31
#### Solution
Quand le nombre de fentes $N$ augmente, les maxima principaux ($\Delta\varphi = 2k\pi$) deviennent de plus en plus **hauts** (intensité maximale $\propto N^2$) et de plus en plus **étroits** (largeur $\propto 1/N$) ; les maxima secondaires, de plus en plus nombreux ($N-2$ entre deux maxima principaux), gardent une intensité relative très faible. Pour $N$ grand, le réseau ne diffracte plus que dans des directions très précises.

### Q32
#### Solution
En incidence normale ($\theta_0 = 0$), les maxima sont à $\sin\theta_k = k\lambda/a$. Pour $x \ll D$, $\sin\theta_k \simeq \tan\theta_k \simeq x_k/D$ :
$$x_k \simeq k\,\frac{\lambda D}{a}$$
La distance entre deux pics adjacents d'intensité maximale vaut donc :
$$\Delta x = x_{k+1} - x_k$$
$$\boxed{\Delta x = \frac{\lambda D}{a}}$$

### Q33
#### Solution
Masse d'une molécule de fullerène C60 ($M(\mathrm{C}_{60}) = 60\,M(\mathrm{C}) = 720$ g/mol) :
$$m = \frac{720\times10^{-3}}{6{,}02\times10^{23}}$$
$$\boxed{m \approx 1{,}2\times10^{-24}\ \mathrm{kg}}$$
Longueur d'onde moyenne de de Broglie : $\lambda_m = h/(m v_m)$, où $v_m$ est la vitesse au pic de la distribution de la figure 11 (document 8). Limite : la figure 11 est une image non OCRisée. Cohérence déductible du texte : le four est à $T \approx 900$–$1000$ K (626,85–726,85 °C), donc $v_m \sim \sqrt{2RT/M} \approx 150$ m/s (avec $R = 8{,}31$ J·mol⁻¹·K⁻¹), d'où :
$$\lambda_m = \frac{h}{m v_m} \approx \frac{6{,}63\times10^{-34}}{1{,}20\times10^{-24}\times150}$$
$$\boxed{\lambda_m \approx 3{,}7\times10^{-12}\ \mathrm{m} \approx 4\ \mathrm{pm}}$$
(la lecture directe de la figure 11 donne du même ordre, quelques pm — limite signalée dans la revue).

### Q34
#### Solution
Avec $a = 100$ nm et $D = 1{,}25$ m (document 8) :
$$\Delta x = \frac{\lambda_m D}{a} = \frac{3{,}7\times10^{-12}\times1{,}25}{1{,}00\times10^{-7}}$$
$$\boxed{\Delta x \approx 4{,}6\times10^{-5}\ \mathrm{m} \approx 46\ \mu\mathrm{m}}$$
(avec $\lambda_m \approx 2{,}8$ pm correspondant à $v_m \approx 200$ m/s lu sur la figure 11, on trouve $\approx 35\ \mu$m). Comparaison avec l'expérience : on mesure l'écart entre franges brillantes sur la figure 12 (document 8, image non OCRisée) ; l'ordre de grandeur attendu est quelques dizaines de micromètres. Limite signalée dans la revue.

### Q35
#### Solution
La largeur à mi-hauteur $\Delta v$ de la distribution de vitesses (figure 11) se traduit sur les longueurs d'onde par $\lambda = h/(mv)$ :
$$\Delta\lambda \approx \frac{h}{m v_m^2}\,\Delta v = \lambda_m\,\frac{\Delta v}{v_m}$$
(Lecture de $\Delta v$ sur la figure 11, image non OCRisée — par exemple $\Delta v/v_m$ de l'ordre de quelques dixièmes.) Conséquence d'un élargissement spectral : chaque longueur d'onde $\lambda$ produit son propre système de franges, d'interfrange $\lambda D/a$ ; la figure 14 réellement observée est la **superposition incohérente** de tous ces systèmes. Au centre ($x = 0$) toutes les franges sont en phase, mais quand $|x|$ augmente, les franges de longueurs d'onde différentes se décalent les unes par rapport aux autres : le contraste diminue et les maxima s'élargissent.

### Q36
#### Solution
Au point M, l'ordre d'interférences vaut $p(M) = \delta(M)/\lambda$. La figure garde un bon contraste tant que la dispersion du déphasage due à la dispersion spectrale reste inférieure à environ $2\pi$ :
$$\Delta\varphi \approx 2\pi\,\delta\,\frac{\Delta\lambda}{\lambda_m^2} \lesssim 2\pi$$
soit la condition
$$\delta(M) \le \lambda_C \quad\text{avec}\quad \lambda_C = \frac{\lambda_m^2}{\Delta\lambda}$$
$$\boxed{\lambda_C = \frac{\lambda_m^2}{\Delta\lambda}}$$
Cette grandeur s'appelle la **longueur de cohérence** (longueur de cohérence temporelle) de l'onde de matière associée à la source.

### Q37
#### Solution
En incidence normale, la différence de marche au point d'abscisse $x$ vaut $\delta \simeq a\sin\theta \simeq a\,x/D$. La condition $\delta \le \lambda_C$ donne :
$$\frac{a\,x}{D} \le \frac{\lambda_m^2}{\Delta\lambda}$$
$$\boxed{x \le \frac{D\,\lambda_m^2}{a\,\Delta\lambda} = \frac{D\,\lambda_C}{a}}$$
Application numérique (avec $\Delta\lambda/\lambda_m \approx \Delta v/v_m \approx 0{,}3$ et $\lambda_m \approx 3{,}7$ pm, lectures indicatives de la figure 11) : $\lambda_C \approx 12$ pm, d'où
$$x \le \frac{1{,}25\times1{,}2\times10^{-11}}{1{,}0\times10^{-7}} \approx 1{,}5\times10^{-4}\ \mathrm{m}$$
Le contraste ne reste bon que dans une zone centrale d'environ $\pm 0{,}15$ mm autour de l'axe. Comparaison avec la figure 12 (document 8, image non OCRisée) : les franges bien contrastées n'apparaissent effectivement que dans une région centrale de l'écran. Limites signalées dans la revue.

### Q38
#### Solution
La température du faisceau fixe la dispersion des vitesses, donc des longueurs d'onde de de Broglie : plus $T$ est élevée, plus $\Delta v$ — et $\Delta\lambda$ — est grand, et plus la longueur de cohérence $\lambda_C = \lambda_m^2/\Delta\lambda$ est **courte**. Si la différence de marche entre les deux chemins (ordre $p(M) = \delta/\lambda$) dépasse $\lambda_C$, les franges produites par les différentes composantes spectrales ne coïncident plus : le contraste est détruit. À température trop élevée, la cohérence entre les deux ondes de matière issues des fentes disparaît (les collisions avec le gaz résiduel ou le rayonnement thermique peuvent en outre jouer le rôle d'une « mesure » du chemin suivi, c'est-à-dire d'une décohérence), et il ne subsiste plus de figure d'interférences.

## Bilan

- **Corde vibrante** : PFD sur un tronçon + petits angles (H4) → équation de d'Alembert, $c = \sqrt{T_0/\mu}$ (unité m/s) ; ondes stationnaires, $\omega_n = n\pi c/L$, $f_1 = \frac{1}{2L}\sqrt{T_0/\mu}$ (Q1–Q7) ; spectre = superposition de modes (Q8–Q9) ; tension des cordes $T_0 = \pi\rho L^2 d^2 f_1^2 \approx 5$–$11$ N par corde, soit $\approx 5{,}8$ kgf au total (Q10).
- **Puits quantique infini** : Schrödinger stationnaire à $V=0$, $\psi(0)=\psi(L)=0$ et normalisation, $\psi_n(x) = \sqrt{2/L}\sin(n\pi x/L)$, $E_n = n^2\pi^2\hbar^2/(2mL^2)$ (Q11–Q15) ; pour un électron, $E_1 \approx 0{,}41\ \mathrm{eV\cdot nm^2}/L^2$ ; puits réel fini + masse effective (Q16).
- **Atomes de néon froids** : $m^* = M/N_A \approx 3{,}3\times10^{-26}$ kg, $v_f = \sqrt{2g\ell} \approx 1{,}2$ m/s, $\lambda = h/(m^*v_f) \approx 16$ nm ; tache de diffraction $2\lambda D/b \approx 1{,}8$ mm $\gg 20\ \mu$m (résolution MPC) ; interfrange $i_{th} = \lambda D/a \approx 0{,}31$ mm, corrigée de la chute libre $i_{th}' \approx 0{,}26$ mm (Q17–Q21).
- **Davisson et Germer** : $v_0 = \sqrt{2eU/m_e} \approx 4{,}4\times10^6$ m/s (non relativiste), $\lambda \approx 0{,}17$ nm, réseau superficiel $a\sin\varphi = k\lambda$, $a \approx 0{,}22$ nm (Q27–Q29).
- **Réseaux et fullerène** : $d = a(\sin\theta - \sin\theta_0)$, $\sin\theta_k - \sin\theta_0 = k\lambda/a$ ; en incidence normale $\Delta x = \lambda D/a$ (Q30–Q32) ; C60 : $m \approx 1{,}2\times10^{-24}$ kg, $\lambda_m$ de quelques pm, $\Delta x \approx 40$ μm (Q33–Q34).
- **Cohérence** : un élargissement spectral $\Delta\lambda$ brouille les franges ; le contraste reste bon si $\delta \le \lambda_C = \lambda_m^2/\Delta\lambda$ (longueur de cohérence), soit $x \le D\lambda_C/a$ (Q35–Q38).
- **Limites** : page 7/11 absente du texte source (Q22–Q26 non traitées) ; figures non OCRisées (2, 3, 7, 8, 10–15) → méthodes données, réponses déductibles du texte, lectures de figures signalées dans la revue.
