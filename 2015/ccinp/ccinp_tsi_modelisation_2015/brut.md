# CCINP TSI — Modélisation 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de modélisation de la filière TSI (TSIMO06), session 2015 : durée 3 heures, calculatrices autorisées. Le sujet porte sur un **système de récupération d'énergie à partir des vibrations ambiantes** : un générateur résonant constitué d'une poutre encastrée (âme + deux lames de céramique piézoélectrique PZT + électrodes) portant une masse ponctuelle à son extrémité libre, dont la base est excitée par les vibrations de l'environnement (tablier de pont). **Trois parties indépendantes, 36 questions** :

- **Partie I (Q1–Q8, questions I.1 à I.8 du sujet)** : modèle dynamique de l'ensemble poutre + masse (torseurs, principe fondamental de la dynamique), équivalence avec un modèle « poutre seule soumise à un effort en bout », puis raideur équivalente en flexion de la poutre (torseur de cohésion, moment de flexion, déformée, flèche) ;
- **Partie II (Q9–Q20, questions II.1 à II.12)** : modèle mécanique simplifié masse–ressort–amortisseur $m\ddot u + \mu\dot u + ku = f(t)$ avec $\mu = \mu_m + \mu_e$ ; efficacité sous excitation finie (énergies, intégration de l'équation) puis sous excitation harmonique (produit scalaire sur les fonctions $T$-périodiques, puissances moyennes, transformée de Laplace) ; optimisation de la puissance récupérée et propagation d'incertitudes ;
- **Partie III (Q21–Q36, questions III.1 à III.16)** : modèle électromécanique couplé (équations couplées mécanique/électrique) ; écriture matricielle $X' = LX$, changement de variable, réduction de la matrice $M$ (polynôme caractéristique, diagonalisabilité), résolution de l'équation différentielle matricielle, puis calcul de l'efficacité et identification du coefficient d'amortissement électrique $\mu_e$.

Notions du programme mobilisées : torseurs cinématique, cinétique et dynamique, PFD et PFS ; poutre droite en flexion (torseur de cohésion, loi $EI v'' = M_{fz}$, conditions d'encastrement) ; équations différentielles linéaires à coefficients constants (régime pseudo-périodique) ; produit scalaire usuel sur les fonctions continues $T$-périodiques ; transformée de Laplace et fonction de transfert ; algèbre linéaire (matrices, polynôme caractéristique, diagonalisabilité, changement de base) ; calcul intégral ; propagation des incertitudes relatives.

**Limite de la source** : les figures 1 à 6 sont extraites en texte ASCII illisible, mais toutes les données nécessaires (géométrie, modules, paramètres numériques, matrice $M$, matrice $N(s)$) figurent en clair dans le texte de l'énoncé ; chaque question est donc traitée sans inventer de valeur.

## Partie I — Modélisation du générateur piézoélectrique

**A. Modèle d'excitation équivalent — questions I.1 à I.5 du sujet (Q1 à Q5).**

### Q1
#### Solution
Bilan des actions mécaniques extérieures sur l'ensemble $E = \{S_p, m\}$ :

- l'**action de pesanteur** : la masse de la poutre étant négligeable, seul intervient le poids de la masse $m$, appliqué au point $A$ : $\vec P = -mg\,\vec{e_y}$ ;
- l'**action de la liaison complète** entre la base $S_B$ et la poutre $S_P$, transmissible en $O$ :

$$\{\mathcal{T}_{S_B\to S_P}\}_{O} = \begin{pmatrix} X_{BP}\,\vec{e_x} + Y_{BP}\,\vec{e_y} + Z_{BP}\,\vec{e_z} \\ L\,\vec{e_x} + M_{BP}\,\vec{e_y} + N_{BP}\,\vec{e_z} \end{pmatrix}_{O}$$

(La liaison glissière entre $S_B$ et $S_R$ n'agit pas directement sur $E$.)

### Q2
#### Solution
La poutre est rigidement liée à la base, elle-même en translation selon $\vec{e_y}$ par rapport au référentiel galiléen $S_R$ : **l'ensemble $E$ est en translation** par rapport à $S_R$, et tout point de $E$ a pour accélération $\vecGamma = \gamma\,\vec{e_y}$.

La quantité de mouvement vaut (poutre de masse négligeable) :

$$\vec\sigma(E/S_R) = m\gamma\,\vec{e_y}$$

Le moment dynamique en $O$ vaut :

$$\vec\delta_O(E/S_R) = \overrightarrow{OA} \wedge m\gamma\,\vec{e_y} = \ell\,\vec{e_x} \wedge m\gamma\,\vec{e_y}$$

$$\boxed{\vec\delta_O(E/S_R) = m\,\ell\,\gamma\,\vec{e_z}}$$

D'où le torseur dynamique :

$$\{D_{E/S_R}\}_{O} = \begin{pmatrix} m\gamma\,\vec{e_y} \\ m\ell\gamma\,\vec{e_z} \end{pmatrix}_{O}$$

### Q3
#### Solution
Principe fondamental de la dynamique appliqué à $E$ dans le référentiel galiléen $S_R$. Égalité des résultantes :

$$m\gamma\,\vec{e_y} = X_{BP}\,\vec{e_x} + Y_{BP}\,\vec{e_y} + Z_{BP}\,\vec{e_z} - mg\,\vec{e_y}$$

d'où $X_{BP} = 0$, $Z_{BP} = 0$ et

$$\boxed{Y_{BP} = m(\gamma + g)}$$

Égalité des moments en $O$ (le moment du poids en $O$ vaut $\overrightarrow{OA}\wedge(-mg\vec{e_y}) = -mg\ell\,\vec{e_z}$) :

$$m\ell\gamma\,\vec{e_z} = L\,\vec{e_x} + M_{BP}\,\vec{e_y} + N_{BP}\,\vec{e_z} - mg\ell\,\vec{e_z}$$

d'où $L = 0$, $M_{BP} = 0$ et

$$\boxed{N_{BP} = m\,\ell\,(\gamma + g)}$$

### Q4
#### Solution
Principe fondamental de la statique appliqué à la poutre $S_P$ seule, soumise à l'action de la liaison en $O$ et à l'effort $\vec F = f\,\vec{e_y}$ en $A$. Résultante nulle :

$$X\,\vec{e_x} + Y\,\vec{e_y} + Z\,\vec{e_z} + f\,\vec{e_y} = \vec 0$$

d'où $X = 0$, $Z = 0$ et

$$\boxed{Y = -f}$$

Moment nul en $O$ (avec $\overrightarrow{OA}\wedge f\vec{e_y} = \ell f\,\vec{e_z}$) :

$$L\,\vec{e_x} + M\,\vec{e_y} + N\,\vec{e_z} + \ell f\,\vec{e_z} = \vec 0$$

d'où $L = 0$, $M = 0$ et

$$\boxed{N = -\ell f}$$

### Q5
#### Solution
Pour que le modèle poutre (figure 3) soit équivalent, du point de vue de la poutre, au modèle dynamique (figure 2), il faut et il suffit que l'action transmise par la liaison complète soit la même dans les deux modèles. En égalant les résultantes (Q3 et Q4) :

$$-f = m(\gamma + g)$$

$$\boxed{f = -m(\gamma + g)}$$

La comparaison des moments en $O$ ($-\ell f = m\ell(\gamma+g)$) redonne la même condition, ce qui assure l'équivalence complète. L'amplitude de la force d'excitation vaut donc $|f| = m|\gamma + g|$ ; au repos ($\gamma = 0$), on retrouve $f = -mg$.

**B. Déformation et raideur équivalente de la poutre — questions I.6 à I.8 (Q6 à Q8).**

### Q6
#### Solution
Équilibre global de la poutre : l'encastrement en $O$ exerce $\vec R_O = -f\,\vec{e_y}$ et $\vec M_O = -\ell f\,\vec{e_z}$. On isole la portion gauche $[0,x]$ ; à l'équilibre, le torseur de cohésion en $G$ (action de la partie droite sur la partie gauche) vérifie :

$$\vec R_{coh} = -\vec R_O = f\,\vec{e_y}$$

$$\vec M_{coh}(G) = -\vec M_O - \overrightarrow{OG}\wedge\vec R_{coh} = \ell f\,\vec{e_z} - x\vec{e_x}\wedge f\vec{e_y}$$

$$\{\mathcal{T}_{coh}\}_{G} = \begin{pmatrix} f\,\vec{e_y} \\ (\ell - x)f\,\vec{e_z} \end{pmatrix}_{G}$$

Le moment de flexion (convention de l'énoncé $EI_{Gz}v'' = M_{fz}$, flèche selon $\vec{e_y}$) vaut :

$$\boxed{M_{fz}(x) = f(\ell - x)}$$

### Q7
#### Solution
L'équation $EI_{Gz}\dfrac{d^2v}{dx^2}(x) = M_{fz}(x) = f(\ell - x)$, avec les conditions aux limites de l'encastrement en $O$ :

$$v(0) = 0$$

$$v'(0) = 0$$

s'intègre deux fois :

$$EI_{Gz}\,v'(x) = f\left(\ell x - \frac{x^2}{2}\right)$$

$$EI_{Gz}\,v(x) = f\left(\frac{\ell x^2}{2} - \frac{x^3}{6}\right)$$

$$\boxed{v(x) = \frac{f\,x^2(3\ell - x)}{6\,E I_{Gz}}}$$

### Q8
#### Solution
La flèche en $A$ vaut $v(\ell) = \dfrac{f\ell^3}{3EI_{Gz}}$, donc la raideur en flexion est :

$$\boxed{k = \frac{f}{v(\ell)} = \frac{3\,E I_{Gz}}{\ell^3}}$$

Calculs intermédiaires ($b = 30$ mm, $h = 2$ mm, $e = 1$ mm, $\ell = 200$ mm, $E_a = 210$ GPa, $E_p = 70$ GPa) :

$$I_{Gz}^{a} = \frac{bh^3}{12} = \frac{30\times10^{-3}\times(2\times10^{-3})^3}{12} = 2{,}0\times10^{-11}\ \mathrm{m^4}$$

$$I_{Gz}^{p} = \frac{b\left[(h+2e)^3 - h^3\right]}{12} = \frac{30\times10^{-3}\times\left[(4\times10^{-3})^3 - (2\times10^{-3})^3\right]}{12} = 1{,}4\times10^{-10}\ \mathrm{m^4}$$

$$EI_{Gz} = E_a I_{Gz}^{a} + E_p I_{Gz}^{p} = 210\times10^{9}\times2{,}0\times10^{-11} + 70\times10^{9}\times1{,}4\times10^{-10}$$

$$\boxed{EI_{Gz} = 4{,}2 + 9{,}8 = 14{,}0\ \mathrm{N\cdot m^2}}$$

$$\boxed{k = \frac{3\times14{,}0}{(200\times10^{-3})^3} = \frac{42{,}0}{8{,}0\times10^{-3}} = 5{,}25\times10^{3}\ \mathrm{N\cdot m^{-1}}}$$

## Partie II — Modélisation mécanique simplifiée du générateur piézoélectrique

Le modèle générique est celui d'un oscillateur masse–ressort–amortisseur :

$$m\ddot u(t) + \mu\dot u(t) + ku(t) = f(t) \qquad (1)$$

avec $u = y - y_0$ et $\mu = \mu_m + \mu_e$.

**A. Efficacité sous excitation finie — questions II.1 à II.4 (Q9 à Q12).**

### Q9
#### Solution
L'équation (1) est linéaire à coefficients constants, de second membre $f$ continu sur $[0,+\infty[$ : le théorème de Cauchy–Lipschitz assure **l'existence et l'unicité** d'une solution $C^2$ sur $[0,+\infty[$ pour les conditions initiales $u(0) = u_0$, $\dot u(0) = \dot u_0$ données.

Pour $t \geq \tau$, $f(t) = 0$ : l'équation est homogène, d'équation caractéristique $mr^2 + \mu r + k = 0$. La condition $\dfrac{\mu}{2m} < \sqrt{\dfrac{k}{m}}$ équivaut à $\Delta = \mu^2 - 4mk < 0$ : les racines sont complexes conjuguées

$$r = -\alpha \pm i\beta$$

$$\boxed{\alpha = \frac{\mu}{2m}}$$

$$\boxed{\beta = \frac{\sqrt{4mk - \mu^2}}{2m} = \sqrt{\frac{k}{m} - \frac{\mu^2}{4m^2}}}$$

et pour $t \geq \tau$ :

$$u(t) = e^{-\alpha t}\left(\lambda_1\cos\beta t + \lambda_2\sin\beta t\right)$$

### Q10
#### Solution
Sur $[0,\tau]$, $f$ et $\dot u$ sont continues donc bornées : $f\dot u$ et $\dot u^2$ y sont intégrables. Pour $t \geq \tau$, d'après Q9, $|u(t)| \leq C e^{-\alpha t}$ et $|\dot u(t)| \leq C' e^{-\alpha t}$ : on a $f(t)\dot u(t) = 0$ et $\dot u(t)^2 \leq C'^2 e^{-2\alpha t}$, avec $e^{-2\alpha t}$ intégrable sur $[\tau,+\infty[$. Les intégrales $E_m = \int_0^{+\infty} f\dot u\,dt$ et $E_e = \mu_e\int_0^{+\infty}\dot u^2\,dt$ convergent (absolument).

### Q11
#### Solution
Pour $t \geq \tau$ : $|u(t)| \leq (|\lambda_1| + |\lambda_2|)\,e^{-\alpha t} \to 0$ car $\alpha > 0$. En dérivant l'expression de Q9 :

$$\dot u(t) = e^{-\alpha t}\left[(\beta\lambda_2 - \alpha\lambda_1)\cos\beta t - (\alpha\lambda_2 + \beta\lambda_1)\sin\beta t\right]$$

donc $|\dot u(t)| \leq C'' e^{-\alpha t} \to 0$. Ainsi $u(t) \to 0$ et $\dot u(t) \to 0$ quand $t \to +\infty$.

### Q12
#### Solution
On multiplie l'équation (1) par $\dot u$ et on intègre de $0$ à $+\infty$ :

$$\int_0^{+\infty} m\ddot u\,\dot u\,dt + \mu\int_0^{+\infty} \dot u^2\,dt + k\int_0^{+\infty} u\dot u\,dt = \int_0^{+\infty} f\dot u\,dt = E_m$$

Grâce à Q11, les primitives s'annulent à l'infini :

$$\int_0^{+\infty} m\ddot u\,\dot u\,dt = \left[\frac{m\dot u^2}{2}\right]_0^{+\infty} = -\frac{m\dot u_0^2}{2}$$

$$\int_0^{+\infty} ku\dot u\,dt = \left[\frac{ku^2}{2}\right]_0^{+\infty} = -\frac{ku_0^2}{2}$$

$$\mu\int_0^{+\infty}\dot u^2\,dt = \frac{\mu}{\mu_e}E_e$$

D'où, avec $E_0 = \dfrac{m\dot u_0^2}{2} + \dfrac{ku_0^2}{2}$ :

$$\boxed{E_m = \frac{\mu}{\mu_e}E_e - E_0}$$

L'efficacité vaut :

$$E_{ff} = \frac{E_e}{E_0 + E_m} = \frac{E_e}{\dfrac{\mu}{\mu_e}E_e}$$

$$\boxed{E_{ff} = \frac{\mu_e}{\mu}}$$

**B. Efficacité sous excitation harmonique — questions II.5 à II.12 (Q13 à Q20).**

### Q13
#### Solution
Bilinéarité et symétrie de $\langle v,w\rangle = \dfrac1T\int_0^T v(t)w(t)\,dt$ : immédiates par linéarité de l'intégrale. Positivité : $\langle v,v\rangle = \dfrac1T\int_0^T v(t)^2\,dt \geq 0$. Si $\langle v,v\rangle = 0$, la fonction continue et positive $t \mapsto v(t)^2$ a une intégrale nulle sur $[0,T]$, donc $v^2 = 0$ sur $[0,T]$, soit $v = 0$ (car $v$ est continue). $\langle\cdot,\cdot\rangle$ est bien un produit scalaire sur $E$.

### Q14
#### Solution
Par linéarité et avec $\sin a\cos b = \dfrac12[\sin(a+b) + \sin(a-b)]$ :

$$\sin(\omega t)\cos(\omega t + \psi) = \frac12\left[\sin(2\omega t + \psi) - \sin\psi\right]$$

et $\int_0^T \sin(2\omega t + \psi)\,dt = 0$ (période $T/2$ divise $T$), donc :

$$\langle v,w\rangle = \frac{VW}{T}\int_0^T \sin(\omega t)\cos(\omega t+\psi)\,dt$$

$$\boxed{\langle v,w\rangle = -\frac{VW}{2}\sin\psi}$$

De même, avec $\cos^2 a = \dfrac{1+\cos 2a}{2}$ et $\int_0^T\cos(2\omega t + 2\psi)\,dt = 0$ :

$$\langle w,w\rangle = \frac{W^2}{T}\int_0^T \cos^2(\omega t+\psi)\,dt$$

$$\boxed{\langle w,w\rangle = \frac{W^2}{2}}$$

### Q15
#### Solution
Par transformée de Laplace de (1) avec les conditions initiales nulles ($\mathcal{L}(\dot u) = pU(p)$, $\mathcal{L}(\ddot u) = p^2U(p)$) :

$$mp^2U(p) + \mu pU(p) + kU(p) = F(p)$$

$$\boxed{H(p) = \frac{U(p)}{F(p)} = \frac{1}{mp^2 + \mu p + k}}$$

### Q16
#### Solution
On travaille en complexe : $f(t) = f_0\sin\omega t = \mathrm{Im}(f_0 e^{i\omega t})$ et on cherche la solution particulière $\underline u(t) = \mathrm{Im}(\underline A e^{i\omega t})$ avec $\underline A = Ae^{i\varphi}$. En injectant dans (1) :

$$(k - m\omega^2 + i\mu\omega)\underline A = f_0$$

$$\underline A = \frac{f_0}{k - m\omega^2 + i\mu\omega} = \frac{f_0\left(k - m\omega^2 - i\mu\omega\right)}{(k - m\omega^2)^2 + \mu^2\omega^2}$$

En posant $D = (k - m\omega^2)^2 + \mu^2\omega^2$, le module et l'argument donnent :

$$\boxed{A = \frac{f_0}{\sqrt{D}}}$$

$$\boxed{\cos\varphi = \frac{k - m\omega^2}{\sqrt{D}}}$$

$$\boxed{\sin\varphi = -\frac{\mu\omega}{\sqrt{D}}}$$

### Q17
#### Solution
On a $\dot u(t) = A\omega\cos(\omega t + \varphi)$. D'après Q14 ($\langle w,w\rangle = W^2/2$ avec $W = A\omega$) :

$$\boxed{P_e = \mu_e\langle\dot u,\dot u\rangle = \frac{\mu_e A^2\omega^2}{2}}$$

D'après Q14 ($\langle v,w\rangle = -\frac{VW}{2}\sin\psi$ avec $V = f_0$, $W = A\omega$, $\psi = \varphi$) :

$$\boxed{P_m = \langle f,\dot u\rangle = -\frac{f_0 A\omega}{2}\sin\varphi}$$

### Q18
#### Solution
$$E_{ff} = \frac{P_e}{P_m} = \frac{\mu_e A^2\omega^2/2}{-f_0A\omega\sin\varphi/2} = -\frac{\mu_e A\omega}{f_0\sin\varphi}$$

En remplaçant $A$ et $\sin\varphi$ par les expressions de Q16 :

$$E_{ff} = -\frac{\mu_e\omega\,\dfrac{f_0}{\sqrt D}}{f_0\left(-\dfrac{\mu\omega}{\sqrt D}\right)}$$

$$\boxed{E_{ff} = \frac{\mu_e}{\mu}}$$

On retrouve exactement le résultat de Q12 (excitation finie) : **l'efficacité du générateur ne dépend pas du type d'excitation**, elle vaut $\mu_e/\mu$ dans les deux cas.

### Q19
#### Solution
D'après Q16–Q17 :

$$P_e = \frac{\mu_e A^2\omega^2}{2} = \frac{\mu_e f_0^2\,\omega^2}{2\left[(k - m\omega^2)^2 + \mu^2\omega^2\right]}$$

Posons $x = \omega^2$ et étudions $g(x) = \dfrac{x}{(k-mx)^2 + \mu^2 x} = \dfrac{x}{m^2x^2 + (\mu^2 - 2mk)x + k^2}$ :

$$g'(x) = \frac{k^2 - m^2x^2}{\left[m^2x^2 + (\mu^2 - 2mk)x + k^2\right]^2}$$

$g'(x) > 0$ pour $x < k/m$ et $g'(x) < 0$ pour $x > k/m$ : maximum en $x = k/m$, soit

$$\boxed{\omega = \sqrt{\frac{k}{m}}}$$

Application numérique ($\omega = 100\pi$ rad·s⁻¹, $k = 5000$ N·m⁻¹) : $m = \dfrac{k}{\omega^2} = \dfrac{5000}{(100\pi)^2} = \dfrac{5000}{10^4\pi^2}$

$$\boxed{m = \frac{1}{2\pi^2} \approx 5{,}07\times10^{-2}\ \mathrm{kg} \approx 50{,}7\ \mathrm{g}}$$

### Q20
#### Solution
On a $m = k\,\omega^{-2}$ avec $k$ certaine. En dérivant logarithmiquement, les incertitudes relatives se propagent avec la valeur absolue de l'exposant :

$$\frac{U(m)}{m} = \left|-2\right|\frac{U(\omega)}{\omega}$$

$$\boxed{\frac{U(m)}{m} = 2\times5\,\% = 10\ \%}$$

## Partie III — Modélisation électromécanique couplée du générateur piézoélectrique

Le système couplé linéarisé s'écrit :

$$\begin{cases} m\ddot u(t) + \mu\dot u(t) + ku(t) + \theta v(t) = f(t) \\ \theta\dot u(t) - C\dot v(t) - \dfrac{v(t)}{R} = 0 \end{cases}$$

**A. Changement de variable — question III.1 (Q21).**

### Q21
#### Solution
Par définition $Y(s) = KX(\alpha s)$, donc par dérivation en chaîne :

$$\frac{dY}{ds}(s) = \alpha K\,\dot X(\alpha s)$$

Comme $\dot X = LX$, on a $\dot X(\alpha s) = LX(\alpha s)$, et $X(\alpha s) = K^{-1}Y(s)$ ; ainsi :

$$\boxed{\frac{dY}{ds}(s) = \alpha K L K^{-1}\,Y(s) = M\,Y(s)}$$

avec $M = \alpha KLK^{-1}$. Explicitement, $K = \mathrm{diag}(1/\beta,\,1,\,\alpha/\beta)$ et

$$L = \begin{pmatrix} 0 & 0 & 1 \\ 0 & -\dfrac{1}{RC} & \dfrac{\theta}{C} \\ -\dfrac{k}{m} & -\dfrac{\theta}{m} & -\dfrac{\mu}{m} \end{pmatrix}$$

$$M = \begin{pmatrix} 0 & 0 & 1 \\ 0 & -\dfrac{\alpha}{RC} & \dfrac{\beta\theta}{C} \\ -\dfrac{\alpha^2 k}{m} & -\dfrac{\alpha^2\theta}{\beta m} & -\dfrac{\alpha\mu}{m} \end{pmatrix}$$

(Avec les valeurs numériques de l'énoncé, on retrouve bien la matrice entière $M = \begin{pmatrix}0&0&1\\0&-4&1\\-10&-10&-2\end{pmatrix}$.)

**B. Réduction de la matrice M — questions III.2 et III.3 (Q22 et Q23).**

### Q22
#### Solution
$$\chi(\lambda) = \det(\lambda I_3 - M) = \det\begin{pmatrix} \lambda & 0 & -1 \\ 0 & \lambda+4 & -1 \\ 10 & 10 & \lambda+2 \end{pmatrix}$$

$$\chi(\lambda) = \lambda\left[(\lambda+4)(\lambda+2) + 10\right] + 10(\lambda+4)$$

$$\chi(\lambda) = \lambda^3 + 6\lambda^2 + 28\lambda + 40$$

Comme $\chi(-2) = -8 + 24 - 56 + 40 = 0$, on factorise par $(\lambda+2)$ :

$$\boxed{\chi(\lambda) = (\lambda+2)(\lambda^2 + 4\lambda + 20) = (\lambda+2)\left[(\lambda+2)^2 + 16\right]}$$

### Q23
#### Solution
Les valeurs propres de $M$ sont $-2$, $-2 + 4i$ et $-2 - 4i$ : **trois valeurs propres distinctes**, donc $M$ est **diagonalisable sur $\mathbb C$**. En revanche, $M$ n'est **pas diagonalisable sur $\mathbb R$** : une matrice réelle diagonalisable sur $\mathbb R$ n'a que des valeurs propres réelles, or $-2 \pm 4i$ ne le sont pas.

**C. Résolution du système différentiel homogène — questions III.4 à III.11 (Q24 à Q31).**

### Q24
#### Solution
$$\det R = \det\begin{pmatrix} 1 & 0 & 5 \\ -1 & -4 & 3 \\ -2 & -20 & -10 \end{pmatrix} = 1\times(40+60) + 5\times(20-8)$$

$$\boxed{\det R = 160 \neq 0}$$

La matrice $R$ est inversible.

### Q25
#### Solution
$\bar Q = \dfrac{1}{\sqrt2}\begin{pmatrix}2&0&0\\0&1&-i\\0&-i&1\end{pmatrix}$ et

$$Q\bar Q = \frac12\begin{pmatrix}2&0&0\\0&1&i\\0&i&1\end{pmatrix}\begin{pmatrix}2&0&0\\0&1&-i\\0&-i&1\end{pmatrix}$$

$$Q\bar Q = \frac12\begin{pmatrix}4&0&0\\0&1-i^2&0\\0&0&1-i^2\end{pmatrix}$$

$$\boxed{Q\bar Q = I_3}$$

Donc $Q$ est inversible et

$$\boxed{Q^{-1} = \bar Q}$$

### Q26
#### Solution
$P = RQ$ est le produit de deux matrices inversibles ($\det Q = \sqrt2 \neq 0$), donc $P$ est inversible et

$$\boxed{P^{-1} = Q^{-1}R^{-1} = \bar Q\,R^{-1}}$$

### Q27
#### Solution
$Y = PZ$ équivaut à $Z = P^{-1}Y$. Si $Z$ est solution de (5), $Z' = DZ$, alors

$$Y' = PZ' = PDZ = PDP^{-1}Y = MY$$

car $D = P^{-1}MP$, c'est-à-dire $M = PDP^{-1}$. Réciproquement, si $Y' = MY$, alors $Z' = P^{-1}Y' = P^{-1}MY = P^{-1}PDP^{-1}Y = DZ$. Ainsi **Z est solution de (5) si et seulement si Y est solution de (4)**.

### Q28
#### Solution
$D$ est diagonale : le système $Z' = DZ$ se découple en $Z_i'(s) = d_iZ_i(s)$, d'où $Z_i(s) = e^{d_i s}Z_{0,i}$ :

$$\boxed{Z(s) = E_2(s)Z_0}$$

$$E_2(s) = e^{-2s}\begin{pmatrix}1&0&0\\0&e^{4is}&0\\0&0&e^{-4is}\end{pmatrix}$$

### Q29
#### Solution
$E_1(s) = QE_2(s)Q^{-1} = QE_2(s)\bar Q$. Avec $A = \sqrt2\,Q = \begin{pmatrix}2&0&0\\0&1&i\\0&i&1\end{pmatrix}$ :

$$E_1(s) = \frac{e^{-2s}}{2}\,A\begin{pmatrix}1&0&0\\0&e^{4is}&0\\0&0&e^{-4is}\end{pmatrix}\bar A$$

$$E_1(s) = e^{-2s}\begin{pmatrix}1&0&0\\0&\cos 4s&\sin 4s\\0&-\sin 4s&\cos 4s\end{pmatrix}$$

Tous les coefficients sont réels :

$$\boxed{\forall s\in\mathbb R,\ E_1(s)\in M_3(\mathbb R)}$$

### Q30
#### Solution
Si $Z(s) = E_2(s)Z_0$ et $Y = PZ$, alors $Y(s) = RQE_2(s)Z_0$. Or $Y_0 = Y(0) = RQZ_0$, donc $Z_0 = Q^{-1}R^{-1}Y_0$, d'où :

$$Y(s) = RQE_2(s)Q^{-1}R^{-1}Y_0 = RE_1(s)R^{-1}Y_0$$

$$\boxed{Y(s) = N(s)Y_0}$$

$$N(s) = RE_1(s)R^{-1}$$

### Q31
#### Solution
$R$ et $E_1(s)$ sont à coefficients réels, donc $N(s) = RE_1(s)R^{-1}$ aussi. Si $Y_0 \in M_{3,1}(\mathbb R)$, alors $Y(s) = N(s)Y_0$ est à valeurs réelles pour tout $s$. Réciproquement, si $Y(s)$ est réelle pour tout $s$, alors $Y_0 = Y(0) = N(0)Y_0 = I_3Y_0 = Y(0)$ est réel. Conclusion : **Y est à valeurs réelles si et seulement si $Y_0 \in M_{3,1}(\mathbb R)$** ; l'ensemble des solutions réelles de (4) est $\{s \mapsto N(s)Y_0,\ Y_0 \in M_{3,1}(\mathbb R)\}$.

**D. Efficacité du générateur et lien avec le modèle simplifié — questions III.12 à III.16 (Q32 à Q36).**

### Q32
#### Solution
$Y(0) = KX(0) = \begin{pmatrix} u(0)/\beta \\ v(0) \\ \alpha\dot u(0)/\beta \end{pmatrix} = \begin{pmatrix} u_0/\beta \\ 0 \\ 0 \end{pmatrix}$. Donc $Y(s) = N(s)Y_0 = \dfrac{u_0}{\beta}\times(\text{1re colonne de }N(s))$ :

$$Y(s) = \frac{u_0\,e^{-2s}}{8\beta}\begin{pmatrix} 5 + 4\sin 4s + 3\cos 4s \\ 5\cos 4s - 5 \\ 10\cos 4s - 20\sin 4s - 10 \end{pmatrix}$$

### Q33
#### Solution
La deuxième composante de $Y(s)$ est $v(\alpha s)$ ; avec $s = t/\alpha$ :

$$\boxed{v(t) = \frac{5u_0}{8\beta}\,e^{-2t/\alpha}\left(\cos\frac{4t}{\alpha} - 1\right)}$$

### Q34
#### Solution
$v$ est continue sur $[0,+\infty[$ et, comme $|\cos(4t/\alpha) - 1| \leq 2$ :

$$|v(t)| \leq \frac{5u_0}{4\beta}\,e^{-2t/\alpha} = Ce^{-2t/\alpha}$$

donc $v(t)^2 \leq C^2 e^{-4t/\alpha}$, fonction intégrable sur $[0,+\infty[$. L'intégrale $E_e = \dfrac1R\int_0^{+\infty}v(t)^2\,dt$ est bien définie.

### Q35
#### Solution
Pour $a > 0$ :

$$\int_0^{+\infty} e^{-at}\cos(bt)\,dt = \mathrm{Re}\int_0^{+\infty} e^{-(a-ib)t}\,dt = \mathrm{Re}\frac{1}{a-ib}$$

$$\boxed{\int_0^{+\infty} e^{-at}\cos(bt)\,dt = \frac{a}{a^2+b^2}}$$

Application : $v(t)^2 = \dfrac{25u_0^2}{64\beta^2}e^{-4t/\alpha}\left(\cos\dfrac{4t}{\alpha}-1\right)^2$ et, avec $\theta = \dfrac{4t}{\alpha}$, $(\cos\theta-1)^2 = \dfrac32 + \dfrac12\cos2\theta - 2\cos\theta$. Les trois intégrales utiles valent :

$$\int_0^{+\infty} e^{-4t/\alpha}\,dt = \frac{\alpha}{4}$$

$$\int_0^{+\infty} e^{-4t/\alpha}\cos\frac{4t}{\alpha}\,dt = \frac{4/\alpha}{(4/\alpha)^2+(4/\alpha)^2} = \frac{\alpha}{8}$$

$$\int_0^{+\infty} e^{-4t/\alpha}\cos\frac{8t}{\alpha}\,dt = \frac{4/\alpha}{(4/\alpha)^2+(8/\alpha)^2} = \frac{\alpha}{20}$$

D'où :

$$\int_0^{+\infty}v(t)^2\,dt = \frac{25u_0^2}{64\beta^2}\left(\frac32\cdot\frac{\alpha}{4} + \frac12\cdot\frac{\alpha}{20} - 2\cdot\frac{\alpha}{8}\right) = \frac{25u_0^2}{64\beta^2}\times\frac{3\alpha}{20}$$

$$\boxed{E_e = \frac{1}{R}\int_0^{+\infty}v(t)^2\,dt = \frac{15\,\alpha\,u_0^2}{256\,\beta^2 R}}$$

### Q36
#### Solution
Avec $E_0 = \dfrac{ku_0^2}{2}$ :

$$E_{ff} = \frac{E_e}{E_0} = \frac{15\alpha u_0^2/(256\beta^2R)}{ku_0^2/2}$$

$$\boxed{E_{ff} = \frac{15\,\alpha}{128\,\beta^2 R k}}$$

Application numérique ($\alpha = 1{,}25\times10^{-1}$ s, $\beta = 1{,}04\times10^{-4}$, $R = 5{,}00\times10^{4}\ \Omega$, $k = 57{,}6\ \mathrm{N\cdot m^{-1}}$) :

$$E_{ff} = \frac{15\times1{,}25\times10^{-1}}{128\times(1{,}04\times10^{-4})^2\times5{,}00\times10^{4}\times57{,}6}$$

$$\boxed{E_{ff} \approx 0{,}470}$$

(soit 47,0 %).

D'après la partie II, l'efficacité vaut $\mu_e/\mu$ quel que soit le type de sollicitation, donc $\mu_e = \mu E_{ff}$ :

$$\mu_e = 1{,}44\times0{,}470$$

$$\boxed{\mu_e \approx 0{,}68\ \mathrm{N\cdot s\cdot m^{-1}}}$$

(Valeur plus précise : $0{,}677\ \mathrm{N\cdot s\cdot m^{-1}}$.)

## Bilan

- **Partie I** : sur $E = \{\text{poutre}, m\}$ en translation, PFD donne la liaison $Y_{BP} = m(\gamma+g)$, $N_{BP} = m\ell(\gamma+g)$ ; l'équivalence avec le modèle poutre impose $f = -m(\gamma+g)$. En RDM (poutre encastrée, charge en bout) : $M_{fz}(x) = f(\ell-x)$, $v(x) = \dfrac{fx^2(3\ell-x)}{6EI_{Gz}}$, flèche $v(\ell) = \dfrac{f\ell^3}{3EI_{Gz}}$ et $k = \dfrac{3EI_{Gz}}{\ell^3} = 5{,}25\times10^3$ N·m⁻¹ ($EI_{Gz} = 14{,}0$ N·m²).
- **Partie II** : régime pseudo-périodique ($\alpha = \mu/2m$, $\beta = \sqrt{k/m - \mu^2/4m^2}$) ; en multipliant (1) par $\dot u$ et en intégrant : $E_m = \frac{\mu}{\mu_e}E_e - E_0$ et $E_{ff} = \mu_e/\mu$. En harmonique : $\langle v,w\rangle = \frac1T\int_0^T vw$, $\langle v,w\rangle = -\frac{VW}{2}\sin\psi$, $H(p) = \frac{1}{mp^2+\mu p+k}$, $P_e = \frac{\mu_eA^2\omega^2}{2}$, $P_m = -\frac{f_0A\omega}{2}\sin\varphi$, et l'on retrouve $E_{ff} = \mu_e/\mu$ (indépendance du type d'excitation). Puissance maximale à $\omega = \sqrt{k/m}$, d'où $m \approx 50{,}7$ g pour $\omega = 100\pi$ rad·s⁻¹ et $k = 5000$ N·m⁻¹ ; incertitude $U(m)/m = 2U(\omega)/\omega = 10$ %.
- **Partie III** : système couplé mis en forme $X' = LX$, changement de variable $Y(s) = KX(\alpha s)$ donnant $M = \alpha KLK^{-1}$ (matrice entière) ; $\chi_M(\lambda) = (\lambda+2)[(\lambda+2)^2+16]$, diagonalisable sur $\mathbb C$ seulement ; $Q\bar Q = I_3$ ; $E_1(s)$ réelle ; $N(s) = RE_1(s)R^{-1}$ ; avec $u(0) = u_0$, $v(0) = 0$, $\dot u(0) = 0$ : $v(t) = \frac{5u_0}{8\beta}e^{-2t/\alpha}(\cos(4t/\alpha)-1)$ ; $E_e = \frac{15\alpha u_0^2}{256\beta^2R}$ ; $E_{ff} = \frac{15\alpha}{128\beta^2Rk} \approx 0{,}470$ et $\mu_e = \mu E_{ff} \approx 0{,}68$ N·s·m⁻¹.
- **Méthodes à retenir** : multiplier une ED par $\dot u$ et intégrer pour les bilans d'énergie ; produit scalaire moyen sur une période pour les puissances en régime sinusoïdal ; changement de base $P$ pour résoudre $X' = MX$ (les solutions sont $N(s)Y_0$ avec $N(s) = RE_1(s)R^{-1}$) ; une matrice réelle possédant des valeurs propres complexes non réelles n'est pas diagonalisable sur $\mathbb R$ ; pour $m = k\omega^{-2}$, l'incertitude relative sur $m$ est le double de celle sur $\omega$.
- **Limite** : figures du sujet illisibles en extraction texte, mais toutes les données chiffrées et les matrices $M$ et $N(s)$ figurent dans le texte de l'énoncé ; aucune valeur n'a été inventée.
