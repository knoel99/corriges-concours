# X-ENS PSI — Physique PSI 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8c4ebec1d31e034ad5dd47bd0055fc73b43a1eda#diff-f0c87f373328562c85dc6bf6c656c00fbe6c4b054faab834a65cfed29edc3e57) |

## Présentation du sujet

Épreuve de Physique de la filière PSI du concours X-ENS, session 2022 (épreuve XSR, mercredi 27 avril 2022, 08 h–12 h, durée 4 h, **calculatrice non autorisée** — les applications numériques sont des ordres de grandeur simples). Le sujet « Étude et mesure des séismes » compte 16 pages et **49 questions** en quatre parties :

- **Partie I — Ondes mécaniques dans les solides** (Q1–Q8) : loi de Hooke, analyse dimensionnelle du module de Young, équation de d'Alembert pour les ondes de compression-dilatation d'une barre, célérité des ondes P, bilan local d'énergie et vecteur de Poynting. Notions mobilisées : mécanique des milieux continus élastiques (contrainte, déformation), équation des ondes, densité d'énergie.
- **Partie II — Mécanisme de génération d'un séisme** (Q9–Q23) : couche de solide cisaillée sur un substrat, modèle de Coulomb, passage à la limite quasi-statique par adimensionnement, énergie élastique, travail des cisaillements, taux de restitution d'énergie $G$, critères de stabilité. Notions mobilisées : PFD sur un volume élémentaire, frottement de Coulomb, analyse dimensionnelle, bilan énergétique d'une fracture.
- **Partie III — Propagation d'ondes sismiques** (Q24–Q34) : lois de Snell-Descartes à une interface solide-solide, angle limite, onde évanescente, cône de Mach, réfraction sismique (ondes directe D, réfléchie R, réfractée de tête H), distance de crossover, lecture de sismogramme, multicouche, couche de basse vitesse. Notions mobilisées : optique géométrique appliquée aux ondes (vecteurs d'onde, lois de Descartes), temps de trajet.
- **Partie IV — Détection des ondes sismiques : principe du géophone** (Q35–Q49) : oscillateur mécanique amorti excité par le bâti, fonction de transfert et régimes (déplacement / vitesse / accélération), géophone à rail de Laplace (induction, amortissement électromagnétique), asservissement en force et correcteur PID (sismomètre large bande). Notions mobilisées : mécanique du point (oscillateur harmonique amorti, régime sinusoïdal forcé), électromagnétisme (loi de Faraday, force de Laplace), asservissements (schéma-bloc, fonction de transfert en boucle fermée, diagramme de Bode).

Les parties III et IV sont indépendantes des parties I et II — on peut les aborder dans n'importe quel ordre. Données : granite, $E_{gr} \simeq 70$ GPa, $\rho_{gr} \simeq 2500$ kg·m⁻³.

**Difficulté et gestion du temps** : 4 h pour 49 questions, beaucoup de questions courtes (Q1–Q3, Q6–Q7, Q14–Q15, Q24–Q25, Q28–Q29 sont des questions de cours ou des calculs directs) qui rapportent vite des points. Les questions plus longues sont le bilan d'énergie (Q8, Q11), le modèle quasi-statique (Q12–Q13, Q16–Q23), la réfraction sismique (Q30–Q33) et l'asservissement (Q43–Q49). Questions abordables à ne pas manquer : Q6 (célérité), Q10 ($A = 1/(Eh)$), Q20–Q22 ($G$, $L_c$, $\tau_{c\,lim}$), Q25–Q26 (angle limite, onde évanescente), Q28–Q31 (ondes D, R, H, $x_d$), Q37 (fonction de transfert), Q41–Q42 (géophone).

## Partie I — Ondes mécaniques dans les solides

Cette partie pose le modèle de barre élastique (loi de Hooke) et en dérive l'équation de d'Alembert des ondes de compression, avec son bilan d'énergie. **Rappel de cours** : la contrainte $\sigma = F/S$ et la déformation relative $\Delta L/L$ sont liées par la loi de Hooke $\sigma = E\,\Delta L/L$ ; pour une tranche élémentaire, la déformation locale est $\varepsilon = \partial u/\partial x$ ;
le principe fondamental de la dynamique (PFD) appliqué à une tranche de volume $S\,dx$ et de masse $\rho S\,dx$ fournit l'équation d'onde, de célérité $c = \sqrt{E/\rho}$.

### Q1
> [!INDICATION]
> Partir de la loi de Hooke écrite sous la forme $\Delta L/L = \sigma/E$ : à gauche une grandeur sans dimension, à droite une pression sur $E$.

> [!INDICATION]
> Exprimer l'unité de $\sigma = F/S$ en unités SI de base.

#### Solution
$\Delta L/L$ est sans dimension, donc $[E] = [\sigma] = [F/S]$. Avec $F$ en N et $S$ en m² :

$$[\sigma] = \frac{\mathrm{N}}{\mathrm{m}^2} = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}$$

$$\boxed{\begin{aligned}
{[E]}&=\mathrm{Pa}\\
&=\mathrm{N\cdot m^{-2}}\\
&=\mathrm{kg\cdot m^{-1}\cdot s^{-2}}
\end{aligned}}$$

### Q2
> [!INDICATION]
> Que vaut $\Delta L$ pour un matériau « infiniment rigide » soumis à une force finie ?

#### Solution
Un matériau parfaitement rigide ne se déforme jamais ($\Delta L = 0$ pour toute force finie) : la loi de Hooke exige alors $E \to +\infty$.

$$\boxed{E \to +\infty \ \text{(rigidité parfaite)}}$$

### Q3
> [!INDICATION]
> Exprimer la longueur déformée de la tranche $[x, x+dx]$ en fonction de $u(x,t)$ et $u(x+dx,t)$, puis faire un développement limité (on rappelle $|\partial u/\partial x| \ll 1$).

#### Solution
La tranche déformée s'étend de $x+u(x,t)$ à $x+dx+u(x+dx,t)$, soit, au premier ordre en $dx$, une longueur $dx + u(x+dx,t)-u(x,t) = dx(1+\partial u/\partial x)$ :

$$\boxed{\frac{\Delta(dx)}{dx} = \frac{\partial u}{\partial x}}$$

### Q4
> [!INDICATION]
> La contrainte locale est $\sigma = E\,\partial u/\partial x$ (loi de Hooke) et $F = S\sigma$ : dériver $F$ par rapport à $x$.

#### Solution
$F(x,t) = S\sigma(x,t)$ avec $\sigma = E\,\partial u/\partial x$, donc :

$$\frac{1}{S}\frac{\partial F}{\partial x} = \frac{\partial \sigma}{\partial x}$$

$$\boxed{\frac{1}{S}\frac{\partial F}{\partial x} = E\,\frac{\partial^2 u}{\partial x^2}}$$

### Q5
> [!INDICATION]
> Appliquer le PFD à la tranche $[x, x+dx]$ (masse $\rho S\,dx$) soumise aux tractions $F(x)$ et $F(x+dx)$ ; utiliser Q4.

> [!INDICATION]
> Mettre le résultat sous la forme $\partial^2 u/\partial x^2 - \frac{1}{c_p^2}\partial^2 u/\partial t^2 = 0$ et identifier $c_p$. Comment s'appelle cette équation ?

#### Solution
$$\begin{aligned}
\rho S\,dx\,\frac{\partial^2 u}{\partial t^2}&=F(x+dx,t) - F(x,t)\\
&=\frac{\partial F}{\partial x}dx\\
&=SE\frac{\partial^2 u}{\partial x^2}dx
\end{aligned}$$

$$\boxed{\begin{aligned}
\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_p^2}\frac{\partial^2 u}{\partial t^2}&=0\\
c_p&=\sqrt{\frac{E}{\rho}}
\end{aligned}}$$

C'est l'**équation de d'Alembert** (équation des ondes 1D).

> [!METHODE]
> Barre élastique = PFD sur une tranche + loi de Hooke locale $\sigma = E u_x$ ; la célérité vaut toujours $\sqrt{\text{coefficient élastique}/\text{coefficient d'inertie}}$.

### Q6
> [!INDICATION]
> Application numérique de $c_p = \sqrt{E/\rho}$ avec $E = 70$ GPa et $\rho = 2500$ kg·m⁻³ (l'énoncé donne l'indice $\sqrt{7/25} \simeq 0{,}53$).

#### Solution
$$c_p = \sqrt{\frac{70\times 10^{9}}{2500}} = \sqrt{2{,}8\times 10^{7}}\ \mathrm{m/s}$$

$$\boxed{c_p \approx 5{,}3\times 10^{3}\ \mathrm{m/s} \approx 5{,}3\ \mathrm{km/s}}$$

### Q7
> [!INDICATION]
> Comparer la direction du déplacement $\vec{u}$ à la direction de propagation (selon $\vec{e_x}$).

#### Solution
Onde **longitudinale** : déplacement parallèle à la propagation ; **transversale** : perpendiculaire. Ici $\vec{u} = u\vec{e_x}$ et propagation selon $\vec{e_x}$ : onde **longitudinale** (compression-dilatation, onde P).

### Q8
> [!INDICATION]
> Multiplier l'équation (2) par $\partial u/\partial t$, utiliser l'identité proposée et $c_p^2 = E/\rho$, puis reconnaître des dérivées partielles de produits en $t$ et en $x$. Quels termes reconnaît-on ?

#### Solution
$$\frac{\partial^2 u}{\partial x^2}\frac{\partial u}{\partial t} - \frac{\rho}{E}\frac{\partial^2 u}{\partial t^2}\frac{\partial u}{\partial t} = 0$$

Après multiplication par $E$ et identification (identité de l'énoncé) :

$$\boxed{\frac{\partial}{\partial t}\left[\frac{\rho}{2}\left(\frac{\partial u}{\partial t}\right)^{2} + \frac{E}{2}\left(\frac{\partial u}{\partial x}\right)^{2}\right] = E\,\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\right)}$$

- La vitesse locale $\partial_t u$ donne l'énergie volumique **cinétique** $\rho(\partial_t u)^2/2$.
- Pour la déformation $\varepsilon=\partial_x u$, le travail de déformation par unité de volume $\int_0^\varepsilon E\eta\,d\eta=E\varepsilon^2/2$ est l'énergie volumique **potentielle élastique**.
- $\vec{S} = -E\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\vec{e_x}$ : **vecteur de Poynting**. Pour une onde progressive $u=f(x-c_p t)$, $S_x = Ec_p(\partial u/\partial x)^2 \ge 0$ : l'énergie se propage de façon **unidirectionnelle** selon $+\vec{e_x}$.

> [!PIEGE]
> Vérifier le signe en mettant le bilan sous la forme $\partial_t e + \partial_x S_x = 0$. Pour $u=f(x+c_p t)$, le flux est dirigé vers les $x$ décroissants.

#### Compléments de cours — Partie I

**Barre élastique et onde de compression.** Contrainte $\sigma = F/S$, déformation $\varepsilon = \Delta L/L$ (ou localement $\varepsilon = \partial u/\partial x$) ; loi de Hooke $\sigma = E\varepsilon$, $E$ en Pa.

Le PFD sur une tranche donne l'équation de d'Alembert $\partial^2 u/\partial x^2 = \frac{1}{c^2}\partial^2 u/\partial t^2$ avec $c = \sqrt{E/\rho}$ (onde longitudinale, dite P en sismologie).

**Bilan d'énergie local** : $\frac{\partial e}{\partial t} + \frac{\partial S_x}{\partial x} = 0$ avec $e = \frac{\rho}{2}u_t^2 + \frac{E}{2}u_x^2$ et $S_x = -E u_x u_t$ ;
pour une onde progressive vers $+x$, $S_x = c\,e \ge 0$, et vers $-x$, $S_x = -c\,e$. Ordre de grandeur : dans le granite, $c_p \approx 5{,}3$ km/s.

## Partie II — Mécanisme de génération d'un séisme

**II.A — Couche cisaillée.** Cette sous-partie écrit le bilan des forces sur une tranche de couche (traction longitudinale + cisaillements au sommet et à l'interface) et en déduit l'équation du mouvement avec terme source. **Rappel de cours** : PFD sur un volume élémentaire ; frottement de Coulomb à la limite du glissement $\|T\| = f\|N\|$.

### Q9
> [!INDICATION]
> Quelles faces de la tranche portent les tractions longitudinales et lesquelles portent les cisaillements ? Comparer leurs aires et orienter chaque force comme sur la figure 3.

#### Solution
Le poids étant négligé dans ce modèle, les forces normales $-\sigma_N H\,dx\,\vec e_z$ et $+\sigma_R H\,dx\,\vec e_z$ se compensent en l'absence d'accélération verticale. Ainsi $\sigma_R=\sigma_N$. Selon $x$, la différence des tractions aux extrémités vaut $hH[\sigma(x+dx,t)-\sigma(x,t)]$. Les deux grandes faces ajoutent $(\tau_c-\tau_f)H\,dx$. On obtient au premier ordre

$$\boxed{\vec{F} = \left[hH\,\frac{\partial \sigma}{\partial x} + H(\tau_c - \tau_f)\right]dx\,\vec{e_x}}$$

### Q10
> [!INDICATION]
> PFD sur la tranche (masse $\rho hH dx$), avec $\sigma = E\partial u/\partial x$ ; diviser par $Eh$ et utiliser $\rho/E = 1/c_p^2$ pour retrouver la forme (4) et lire $A$.

#### Solution
$$\rho h\frac{\partial^2 u}{\partial t^2} = Eh\frac{\partial^2 u}{\partial x^2} + (\tau_c - \tau_f)$$

$$\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_p^2}\frac{\partial^2 u}{\partial t^2} = -\frac{1}{Eh}(\tau_c - \tau_f)$$

$$\boxed{A = \frac{1}{Eh}}$$

> [!METHODE]
> Un terme de cisaillement surfacique $\tau$ au sommet ou à la base d'une couche d'épaisseur $h$ contribue comme une force volumique $\tau/h$ : c'est pourquoi $A = 1/(Eh)$.

### Q11
> [!INDICATION]
> Reprendre la dérivation de Q8 en gardant le terme source de (4) après multiplication par $\partial u/\partial t$. Quels sont les deux nouveaux termes et leur signe ?

#### Solution
$$\frac{\partial}{\partial t}\left[\frac{\rho}{2}\dot{u}^2 + \frac{E}{2}u_x^2\right] = E\frac{\partial}{\partial x}(u_x u_t) + \frac{\tau_c - \tau_f}{h}u_t$$

- $\frac{\tau_c}{h}u_t$ : puissance volumique **motrice** du cisaillement supérieur ;
- $-\frac{\tau_f}{h}u_t$ est la puissance volumique **résistante** du frottement. Par unité de surface, la couche perd la puissance $\tau_f u_t\ge 0$, dissipée en chaleur à l'interface.

**II.B — Modèle quasi-statique de fracture.** On adimensionne l'équation (4) pour faire apparaître la limite quasi-statique, puis on modélise le contact par Coulomb et on fait des bilans d'énergie (travail des cisaillements vs énergie élastique) pour définir le taux de restitution $G$. **Rappel de cours** : adimensionnement (choisir des échelles $\ell$, $T$, $u_0$, $\tau_0$) ; énergie élastique volumique $\frac{1}{2}E\varepsilon^2$ ; frottement de Coulomb.

### Q12
> [!INDICATION]
> Poser $x=\ell\tilde{x}$, $t=T\tilde{t}$, $u=u_0\tilde{u}$, $\tau=\tau_0\tilde{\tau}$ dans (4), multiplier par $\ell^2/u_0$. Quel coefficient sans dimension apparaît devant $(\tilde{\tau}_c-\tilde{\tau}_f)$ ?

> [!INDICATION]
> La condition $\ell/T \ll c_p$ rend le terme en $\partial^2\tilde{u}/\partial\tilde{t}^2$ négligeable : quelle équation quasi-statique obtient-on ?

#### Solution
$$\frac{\ell^2}{T^2 c_p^2}\frac{\partial^2 \tilde{u}}{\partial \tilde{t}^2} = \frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2} + \frac{\tau_0\ell^2}{u_0 E h}(\tilde{\tau}_c - \tilde{\tau}_f)$$

Avec $\frac{\ell^2}{T^2c_p^2} \ll 1$ :

$$\boxed{\begin{aligned}
\frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2}&=-K(\tilde{\tau}_c-\tilde{\tau}_f)\\
K&=\frac{\tau_0\ell^2}{u_0 E h}
\end{aligned}}$$

### Q13
> [!INDICATION]
> Réécrire $K$ sous la forme $\frac{\tau_0\ell}{E h u_0/\ell}$ : reconnaître une force au numérateur et une force au dénominateur (par unité de largeur).

#### Solution
Numérateur : force de **cisaillement** $\tau_0\ell$ (contrainte $\tau_0$ sur la longueur $\ell$, par unité de largeur). Dénominateur : force de **rappel élastique** $\sigma h = E\frac{u_0}{\ell}h$. Donc :

$$\boxed{K = \frac{F_{\text{cisaillement}}}{F_{\text{rappel élastique}}}}$$

### Q14
> [!INDICATION]
> Adapter Coulomb ($\|T\| = f\|N\|$) par unité de surface d'interface : $N = \sigma_N$ ; le frottement s'oppose au glissement.

#### Solution
La réaction du substrat est $-\tau_f\,\vec e_x$ par unité de surface. En glissement, elle s'oppose à la vitesse $\partial_t u\,\vec e_x$ et sa norme vaut $f\sigma_R=f\sigma_N$ d'après Q9. Ainsi

$$\boxed{\tau_f=\tau_r\,\operatorname{sgn}(\partial_t u)}$$

Pour le glissement vers $+x$ représenté sur la figure 4, on a donc $\tau_f=\tau_r=f\sigma_N$.

### Q15
> [!INDICATION]
> Non-glissement = la couche reste collée : quelle condition sur $u$ ? Puis lire $\tau_f$ dans l'équation (7).

#### Solution
L'adhérence au substrat fixe impose $\partial_t u=0$. Dans la zone qui n'a jamais glissé depuis l'état non déformé, on en déduit $u(x,t)=0$. La courbure y est nulle, donc (7) donne

$$\boxed{\tau_f=Eh\,\partial_x^2 u+\tau_c=\tau_c.}$$

Avec un unique seuil de Coulomb, l'adhérence exigerait $|\tau_c|\le\tau_r$. Pour la suite, le profil de la figure 6 suppose $\tau_c>\tau_r$ et des bords bloqués. Ce modèle de fracture suppose donc que les microcontacts intacts résistent à un cisaillement supérieur au frottement résiduel $\tau_r$ de la zone rompue.

### Q16
> [!INDICATION]
> Résoudre (7) séparément dans chaque zone. Quel est l'effet de la symétrie au centre ? Quelle valeur de $u$ impose la continuité aux deux extrémités de la zone glissée ?

#### Solution
Dans la zone glissée, $\tau_f=\tau_r$. Par symétrie $u_x(0)=0$, donc

$$\begin{aligned}
\frac{\partial^2 u}{\partial x^2}&=-\frac{\tau_c-\tau_r}{Eh},\\
u_x&=-\frac{(\tau_c-\tau_r)x}{Eh}.
\end{aligned}$$

Une seconde intégration avec $u(\pm\ell_g)=0$ par continuité avec la zone restée fixe donne

$$\boxed{u(x)=\begin{cases}
\dfrac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh} & |x|\le\ell_g,\\
0 & |x|>\ell_g.
\end{cases}}$$

Profil parabolique, glissement maximal $u(0) = \frac{(\tau_c-\tau_r)\ell_g^2}{2Eh}$.

### Q17
> [!INDICATION]
> Intégrer l'énergie élastique volumique $\frac{1}{2}E u_x^2$ sur le volume de la couche ($hH\,dx$ par tranche). Comparer à la situation sans glissement ($u=0$).

#### Solution
$$E_e = \frac{1}{2}EhH\int_{-\ell_g}^{\ell_g}\left[\frac{(\tau_c-\tau_r)x}{Eh}\right]^2 dx$$

$$\boxed{E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}}$$

Sans glissement $E_e = 0$ : la zone glissée correspond à un **gain** d'énergie élastique stockée dans la couche.

### Q18
> [!INDICATION]
> Calculer séparément le travail des deux forces tangentielles sur l'aire $H\,dx$. Sur quel intervalle le déplacement est-il non nul ?

#### Solution
Pour un glissement monotone vers $+x$, les travaux par unité de surface sont $\tau_c u$ sur la face supérieure et $-\tau_r u$ sur la face inférieure. Seule la zone glissée contribue. Avec l'origine de la figure 6, on obtient

$$\begin{aligned}
W_{cis}&=H(\tau_c-\tau_r)\int_{-\ell_g}^{\ell_g}u(x)\,dx\\
&=\frac{H(\tau_c-\tau_r)^2}{2Eh}\int_{-\ell_g}^{\ell_g}(\ell_g^2-x^2)\,dx.
\end{aligned}$$

$$\boxed{W_{cis} = \frac{2H(\tau_c-\tau_r)^2\ell_g^3}{3Eh} = 2E_e}$$

### Q19
> [!INDICATION]
> Dériver $W_{cis}$ et $E_e$ par rapport à la taille totale de la zone $2\ell_g$ (poser $L_g=2\ell_g$). Que vaut le rapport des deux taux ?

#### Solution
Avec $L_g = 2\ell_g$ : $W_{cis} = \frac{H(\tau_c-\tau_r)^2}{12Eh}L_g^3$, $E_e = W_{cis}/2$, donc :

$$\begin{aligned}
\frac{dW_{cis}}{d(2\ell_g)}&=\frac{H(\tau_c-\tau_r)^2\ell_g^2}{Eh}\\
\frac{dE_e}{d(2\ell_g)}&=\frac{H(\tau_c-\tau_r)^2\ell_g^2}{2Eh}
\end{aligned}$$

Le travail croît **deux fois plus vite** que l'énergie stockée : il apparaît un **surplus d'énergie** $\frac{1}{H}\frac{d(W_{cis}-E_e)}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$.

### Q20
> [!INDICATION]
> $G(2\ell_g) = \frac{1}{H}\frac{d(W_{cis}-E_e)}{d(2\ell_g)}$ : assembler Q19. À quoi peut servir cette énergie accumulée à l'interface ?

#### Solution
$$\boxed{G(2\ell_g) = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh} = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh}}$$

Cette énergie accumulée sert à **rompre les micro-contacts** de l'interface (énergie de fracture) et à chauffer l'interface — ce n'est pas de l'énergie stockée élastiquement.

### Q21
> [!INDICATION]
> Pour une même surface nouvellement rompue, comparer l'énergie disponible et le coût de rupture.

#### Solution
Pour une aire nouvelle $dS=2H\,d\ell_g$, l'énergie disponible $G\,dS$ doit au moins couvrir le coût $G_c\,dS$. Le seuil de progression est donc donné par

$$\boxed{G(2\ell_g) \ge G_c}$$

### Q22
> [!INDICATION]
> Écrire l'égalité $G = G_c$ et isoler la taille limite $L_c$ (à $\tau_c$ fixée), puis le seuil $\tau_{c\,lim}$ (à $2\ell_g$ fixée).

#### Solution
Pour $\tau_c>\tau_r$, avec $G(2\ell_g) = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh} = G_c$ :

$$\boxed{L_c = \frac{2\sqrt{2EhG_c}}{\tau_c-\tau_r}}$$

$$\boxed{\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}}$$

### Q23
> [!INDICATION]
> Signe de $dG/d(2\ell_g)$ ? Si $G > G_c$, que se passe-t-il ? Le surplus $G-G_c$ devient quelle forme d'énergie ?

#### Solution
$$\frac{dG}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2(2\ell_g)}{4Eh} > 0$$

$G$ croît avec la taille : la croissance est **instable**. Si $G > G_c$, la zone glissante s'étend spontanément (fracture instable = séisme). Pour une surface rompue $dS=2H\,d\ell_g$, il reste l'énergie $(G-G_c)\,dS$ après rupture des microcontacts. En l'absence d'autres pertes, ce surplus alimente l'**énergie cinétique** de la couche. La densité $\rho(\partial_t u)^2/2$ augmente là où la couche se met en mouvement. Cette accélération marque la sortie du régime quasi-statique, qui ne permet pas de calculer la vitesse de rupture.

> [!PIEGE]
> « Instable » signifie ici que $G$ croît avec la taille de la fissure : une fois le seuil franchi, plus rien n'arrête la croissance dans ce modèle.

#### Compléments de cours — Partie II

**Couche cisaillée et équation avec source.** Pour une couche d'épaisseur $h$ (petite devant les autres dimensions), le PFD sur une tranche donne $\rho h\,u_{tt} = Eh\,u_{xx} + (\tau_c - \tau_f)$, soit l'équation (4) avec $A = 1/(Eh)$. Le bilan d'énergie fait apparaître la puissance volumique des cisaillements $\frac{\tau_c-\tau_f}{h}u_t$ ; la puissance mécanique surfacique $-\tau_f u_t$ est l'opposé de la puissance dissipée en chaleur.

**Adimensionnement** : avec les échelles $\ell$, $T$, $u_0$, $\tau_0$, le rapport sans dimension $K = \frac{\tau_0\ell^2}{u_0Eh}$ compare force de cisaillement et force de rappel élastique ;
si $\ell/T \ll c_p$, on est en régime quasi-statique ($u_{xx} = (\tau_f-\tau_c)/(Eh)$, équation (7)).

**Frottement de Coulomb** : pour le glissement vers $+x$, $\tau_f = \tau_r = f\sigma_N$. Dans la zone restée immobile, $u = 0$ et $\tau_f = \tau_c$.

**Bilan énergétique de la fracture** : profil parabolique $u = \frac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh}$ dans la zone glissée, $E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}$, $W_{cis} = 2E_e$, d'où $G(2\ell_g) = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$ : taux de restitution d'énergie surfacique, croissant avec la taille de la zone (instable), comparé au coût de fracture $G_c$.

## Partie III — Propagation d'ondes sismiques

**III.A — Snell-Descartes sismique.** Analogie optique : continuité de la phase à l'interface → égalité des composantes tangentielles des vecteurs d'onde. **Rappel de cours** : lois de Descartes (plan d'incidence ; $\sin i_1/c_1 = \sin i_2/c_2$) ; au-delà de l'angle limite, onde évanescente.

### Q24
> [!INDICATION]
> Repérer la normale et le rayon incident. Pour chacun des trois vecteurs d'onde, projeter sur l'interface en utilisant le module $\omega/c$ propre au milieu.

#### Solution
Le plan d'incidence est défini par le rayon incident et la normale au point d'incidence. D'après la première loi de Descartes, les rayons réfléchi et transmis appartiennent aussi à ce plan, ici $(O,\vec{e_x},\vec{e_z})$. Les projections tangentielles vérifient

$$\begin{aligned}
k_x&=\frac{\omega}{c_{p1}}\sin i_1\\
&=\frac{\omega}{c_{p1}}\sin r\\
&=\frac{\omega}{c_{p2}}\sin i_2.
\end{aligned}$$

On en déduit $r=i_1$ pour la réflexion et, pour la transmission,

$$\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}}$$

$$\boxed{k_x = \frac{\omega}{c_{p1}}\sin i_1}$$

### Q25
> [!INDICATION]
> Quelle est la plus grande valeur possible de $\sin i_2$ pour un rayon transmis qui se propage dans le milieu 2 ?

#### Solution
D'après Q24, $\sin i_2=(c_{p2}/c_{p1})\sin i_1$. Comme $c_{p2}>c_{p1}$, la transmission devient rasante pour

$$\boxed{\begin{aligned}
\sin i_\ell&=\frac{c_{p1}}{c_{p2}}\\
i_\ell&=\arcsin\frac{c_{p1}}{c_{p2}}
\end{aligned}}$$

### Q26
> [!INDICATION]
> Exprimer $k_{tz}^2$ à partir de $k_x$ et de la célérité dans le milieu 2. Avec la convention temporelle du sujet, laquelle des deux racines évite une divergence quand $z\to+\infty$ ?

> [!INDICATION]
> Onde réfléchie : $k_{rz} = -k_{iz}$.

#### Solution
$$\boxed{\vec{k_r} = \frac{\omega}{c_{p1}}(\sin i_1\,\vec{e_x} - \cos i_1\,\vec{e_z})}$$

Pour $i_1>i_\ell$, la relation de dispersion donne

$$\begin{aligned}
k_{tz}^2&=\frac{\omega^2}{c_{p2}^2}-k_x^2\\
&=-\frac{\omega^2}{c_{p2}^2}\frac{\sin^2 i_1-\sin^2 i_\ell}{\sin^2 i_\ell}<0.
\end{aligned}$$

Le facteur spatial $e^{-j k_{tz}z}$ doit décroître pour $z>0$. On retient donc la racine de partie imaginaire négative,

$$\boxed{k_{tz}=-\frac{j}{\delta}}$$

où la profondeur de pénétration est une longueur,

$$\boxed{\delta=\frac{c_{p2}\sin i_\ell}{\omega\sqrt{\sin^2 i_1-\sin^2 i_\ell}}.}$$

$$\vec{u_t} = U_{t0}e^{-z/\delta}e^{j(\omega t - k_x x)}\vec{e_x}$$

Onde **évanescente** polarisée selon $\vec{e_x}$, décroissant sur la profondeur $\delta$, se propageant selon $+\vec{e_x}$ à la vitesse de phase :

$$\boxed{v_\varphi = \frac{\omega}{k_x} = \frac{c_{p1}}{\sin i_1}<c_{p2}}$$

### Q27
> [!INDICATION]
> À l'incidence limite, la perturbation de l'interface avance à $v = c_{p2} = c_{p1}/\sin i_\ell$ ; en $dt$ elle émet un cercle de rayon $c_{p1}dt$. Le front de Mach est tangent à ces cercles : quel sinus obtient-on ?

#### Solution
$$\boxed{\begin{aligned}
\sin\theta_c&=\frac{c_{p1}dt}{v\,dt}\\
&=\frac{c_{p1}}{c_{p2}}\\
&=\sin i_\ell
\end{aligned}}$$

Sur le schéma (triangle rectangle d'hypoténuse $v\,dt$ et de côté opposé $c_{p1}dt$), la normale au cône — direction de l'onde ré-émise — fait avec la normale à l'interface le même angle que le front avec l'interface : $\theta_c = i_\ell$.

**III.B — Réfraction sismique.** Marche des rayons dans une couche sur un demi-espace plus rapide ($c_2 > c_1$) : trois trajets (D direct, R réfléchi, H réfracté de tête). **Rappel de cours** : l'onde de tête naît à l'incidence limite, longe l'interface à la vitesse $c_2$, et n'existe qu'au-delà de la distance critique.

### Q28
> [!INDICATION]
> Onde directe le long de la surface : distance $x$, célérité $c_1$.

#### Solution
$$\boxed{T_D(x) = \frac{x}{c_1}}$$

### Q29
> [!INDICATION]
> Où est le point de réflexion par symétrie ? Calculer les deux longueurs du trajet puis étudier la différence avec le temps de l'onde directe.

#### Solution
Les angles d'incidence et de réflexion sont égaux. Le point de réflexion a donc pour abscisse $x/2$. Chaque trajet oblique a pour longueur $\sqrt{h^2+(x/2)^2}$, d'où

$$\boxed{T_R(x) = \frac{\sqrt{x^2+4h^2}}{c_1}}$$

On a $T_R(0)=2h/c_1$. Pour étudier la différence avec $T_D$, on multiplie par la quantité conjuguée,

$$T_R(x)-T_D(x)=\frac{4h^2}{c_1(\sqrt{x^2+4h^2}+x)}\xrightarrow[x\to\infty]{}0.$$

La droite de l'onde directe est donc asymptote à l'hyperbole.

### Q30
> [!INDICATION]
> À l'incidence limite, le rayon longe l'interface à $c_2$ : écrire le temps des deux branches inclinées (angle $i_\ell$) plus le segment horizontal restant, et simplifier avec $\sin i_\ell = c_1/c_2$. Condition d'existence sur $x$ ?

#### Solution
D'après Q27, la perturbation qui longe l'interface à $c_2$ réémet vers le récepteur sous l'angle $i_\ell$. Les deux branches obliques ont chacune pour longueur $h/\cos i_\ell$ et pour projection horizontale $h\tan i_\ell$. Il reste donc la distance $x-2h\tan i_\ell$ à parcourir sur l'interface, d'où

$$T_H(x) = \frac{x-2h\tan i_\ell}{c_2} + \frac{2h}{c_1\cos i_\ell}$$

$$\boxed{\begin{aligned}
T_H(x)&=\frac{x}{c_2} + \tau_1\\
\tau_1&=\frac{2h\cos i_\ell}{c_1}\\
&=\frac{2h}{c_1}\sqrt{1-\frac{c_1^2}{c_2^2}}
\end{aligned}}$$

Le trajet existe si la distance parcourue sur l'interface est positive ou nulle, soit $x\ge 2h\tan i_\ell$. Ainsi

$$\boxed{x \ge \frac{2hc_1}{\sqrt{c_2^2-c_1^2}}}$$

### Q31
> [!INDICATION]
> Tracer les trois courbes (deux droites et une hyperbole). Où se coupent $T_D$ et $T_H$ ? Quelle est la forme de la courbe des premières arrivées ?

#### Solution
$T_D$ est une droite de pente $1/c_1$ passant par l'origine. L'hyperbole $T_R$ part de $2h/c_1$ et tend vers cette droite par au-dessus.

La demi-droite $T_H$ a pour pente $1/c_2<1/c_1$ et pour ordonnée à l'origine extrapolée $\tau_1$. On cherche l'intersection $T_H(x_d)=T_D(x_d)$.

$$\boxed{x_d = \frac{\tau_1}{\frac{1}{c_1}-\frac{1}{c_2}} = 2h\sqrt{\frac{c_2+c_1}{c_2-c_1}}}$$

La branche H commence en $P$ d'abscisse $x_e=2h\tan i_\ell$. Elle y est tangente à R puisque $T_H(x_e)=T_R(x_e)$ et $T_R'(x_e)=1/c_2$. Elle coupe D en $C$ d'abscisse $x_d>x_e$.

```text
T ↑                                       R   D
  │                                       ... /
  │                                    ... ///
  │                                 ...  //
  │                              ...  ///
  │                           ...   //          H
  │                        ...   ///       +++++
  │                     ...    //   +++++++
  │                 ....     /C+++++
  │             ....   ++++++/
  │          ... ++++++   ///
  │    ...P++++++       //
  │....              ///
  │               ///
  │             //
  │          ///
  │        //
  │     ///
  │   //
  │ //
  O──────────────────────────────────────────────→ x
```

Au-delà de $x_d$, l'onde H arrive la première. La courbe des premiers temps d'arrivée est une **courbe brisée** à deux segments (D puis H) ; l'onde réfléchie n'y participe jamais.

### Q32
> [!INDICATION]
> Repérer les axes de la figure 11 et relever les couples distance–temps indiqués par les flèches. Ajuster deux droites et comparer leurs pentes à celles du tracé de Q31. À quelle condition sur la longueur du dispositif peut-on observer le changement de pente ?

#### Solution
Sur la figure 11, le temps $t$ est en abscisse et la distance $x$ croît vers le bas. On lit approximativement les premières arrivées suivantes.

$$\begin{array}{c|rrrrr}
x\ (\mathrm{m})&5&14&20&26&38\\
t\ (\mathrm{ms})&11&29&40&42&46
\end{array}$$

Les flèches suivent deux branches presque rectilignes. La seconde est plus raide sur ce tracé de $x$ en fonction de $t$, donc plus rapide, comme prévu pour le passage de D à H en Q31. La première droite passe approximativement par l'origine. Les pentes $\Delta x/\Delta t$ donnent

$$\begin{aligned}
c_1&\simeq\frac{20}{40\times10^{-3}}\ \mathrm{m/s}\simeq 500\ \mathrm{m/s},\\
c_2&\simeq\frac{38-20}{(46-40)\times10^{-3}}\ \mathrm{m/s}\simeq 3\,000\ \mathrm{m/s}.
\end{aligned}$$

Les droites se coupent vers $\boxed{x_d\simeq 20\ \mathrm{m}}$ à $t_d\simeq40\ \mathrm{ms}$. En extrapolant la seconde branche jusqu'à $x=0$, on trouve

$$\begin{aligned}
\tau_1&\simeq t_d-x_d/c_2\simeq 33\ \mathrm{ms},\\
h&=\frac{\tau_1 c_1}{2\sqrt{1-(c_1/c_2)^2}}\simeq\boxed{8{,}5\ \mathrm{m}}.
\end{aligned}$$

L'estimation de $c_2$ est la moins précise car l'écart lu n'est que de $6\ \mathrm{ms}$. À vitesses fixées, $x_d$ croît proportionnellement à $h$. Il faut donc disposer de récepteurs assez éloignés pour dépasser $x_d$. La divergence des ondes et l'absorption réduisent aussi le signal, qui peut devenir indiscernable du bruit.

### Q33
> [!INDICATION]
> Recenser d'abord les trajets qui peuvent remonter vers le récepteur. Pour l'onde longeant l'interface 2/3, suivre le rapport $\sin i/c$ depuis le premier milieu jusqu'au rayon rasant dans le troisième.

> [!INDICATION]
> Retrancher de $x$ toutes les projections horizontales des trajets obliques pour obtenir la distance parcourue à $c_3$. Sur quelle portion de chaque droite l'onde arrive-t-elle la première ?

#### Solution
Outre l'onde directe D et les réflexions sur 1/2 et 2/3, il existe deux ondes de tête, H12 le long de 1/2 et H23 le long de 2/3. Pour H23, on note $i_2=i_\ell(2/3)$ l'angle dans la deuxième couche. La réfraction est rasante dans le troisième milieu. La loi de Snell-Descartes aux deux interfaces donne

$$\frac{\sin\theta_1}{c_1}=\frac{\sin i_2}{c_2}=\frac{1}{c_3}.$$

$$\boxed{\begin{aligned}
\sin\theta_1&=\frac{c_1}{c_3}\\
\theta_1&=\arcsin\frac{c_1}{c_3}
\end{aligned}}$$

Les traversées obliques aller et retour occupent la distance horizontale $a=2(h_1\tan\theta_1+h_2\tan i_2)$. Pour $x\ge a$, le segment restant a pour longueur $x-a$, donc

$$T_{H,23}(x)=\frac{2h_1}{c_1\cos\theta_1}+\frac{2h_2}{c_2\cos i_2}+\frac{x-a}{c_3}.$$

En utilisant $\sin\theta_1=c_1/c_3$ et $\sin i_2=c_2/c_3$, il vient

$$\boxed{T_{H,23}(x) = \frac{x}{c_3} + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}}$$

Pour H12, la Q30 s'applique avec $h=h_1$. Le tracé suivant montre le cas où chaque branche arrive la première sur un intervalle. Les symboles `/`, `+` et `o` représentent respectivement D, H12 et H23. Les deux changements de pente des premières arrivées sont marqués par A et B.

```text
T ↑
  │                          //             +++      oooo
  │                         /             ++   oooooo
  │                        /           +++ooooo
  │                      //         ++Booo
  │                     /      ooooo++
  │                    /  ooooo+++
  │                  /oooo  +++
  │            ooooo/     ++
  │                /   +++
  │              // +++
  │             / ++
  │            A++
  │         +++
  │       ++/
  │    +++ /
  │      //
  │     /
  │    /
  │  //
  │ /
  O─────────────────────────────────────────────────────→ x
```

L'enveloppe inférieure donne les premières arrivées. Les pentes $1/c_1$, $1/c_2$ et $1/c_3$ donnent les vitesses. L'ordonnée extrapolée de H12 fournit $h_1$ par Q30. Celle de H23 permet ensuite d'isoler $h_2$ dans la formule précédente. Si le croisement D–H12 ne précède pas le croisement H12–H23, la branche H12 n'apparaît pas sur l'enveloppe. Une couche intermédiaire trop mince peut donc échapper à cette mesure.

### Q34
> [!INDICATION]
> Tester séparément les conditions d'incidence limite aux deux interfaces. Quelles pentes subsistent sur la courbe des premières arrivées ?

#### Solution
Avec $c_2<c_1<c_3$, l'égalité $\sin i_\ell(1/2)=c_1/c_2$ est impossible. Il n'y a donc **pas d'onde de tête sur 1/2**. Le rayon transmis dans la couche lente se rapproche de la normale.

À l'interface 2/3, l'incidence est critique pour $\sin\theta_1=c_1/c_3$, d'après Q33. En dessous de ce seuil il y a transmission dans le milieu 3, au seuil il existe une onde H23, et au-dessus il y a réflexion totale dans le modèle du sujet. L'onde directe et les réflexions restent possibles.

Les premières arrivées passent de D à H23. Leurs pentes donnent $c_1$ et $c_3$, mais le retard de H23 dépend à la fois de $c_2$, $h_1$ et $h_2$. **La couche lente est invisible sur la courbe des premières arrivées** au sens où aucune branche ne donne sa vitesse. Les seules premières arrivées ne permettent donc pas de reconstituer les trois milieux.

#### Compléments de cours — Partie III

**Snell-Descartes pour les ondes sismiques.** À une interface plane entre deux solides, la continuité de la phase impose $k_{ix}=k_{rx}=k_{tx}=k_x$ (loi de la réflexion $r=i_1$ ; loi de la réfraction $\sin i_1/c_{p1} = \sin i_2/c_{p2}$).

Si $c_{p1}<c_{p2}$, angle limite $\sin i_\ell = c_{p1}/c_{p2}$ ; au-delà, $k_{tz}=-j/\delta$ et l'onde transmise est évanescente ($e^{-z/\delta}$), se propageant parallèlement à l'interface à $v_\varphi = c_{p1}/\sin i_1$. À l'incidence limite, le cône de Mach vérifie $\sin\theta_c = c_{p1}/c_{p2}$.

**Réfraction sismique** (couche $h$ de vitesse $c_1$ sur demi-espace $c_2>c_1$) : $T_D = x/c_1$ ; $T_R = \sqrt{x^2+4h^2}/c_1$ ;
$T_H = x/c_2 + 2h\cos i_\ell/c_1$ (existe pour $x \ge 2h\tan i_\ell$) ;
crossover $x_d = 2h\sqrt{(c_2+c_1)/(c_2-c_1)}$ ; premières arrivées = ligne brisée D puis H. Sur le tracé de $T(x)$, les inverses des pentes donnent les vitesses des branches visibles. Les ordonnées extrapolées permettent alors de calculer les épaisseurs successives.

Une onde de tête sur l'interface $i/(i+1)$ requiert que $c_{i+1}$ soit supérieure à toutes les vitesses des couches traversées. **Piège** : une couche de basse vitesse ($c_2<c_1$) ne produit aucune onde de tête à son toit et aveugle la méthode.

## Partie IV — Détection des ondes sismiques : principe du géophone

**IV.A — Sismomètre mécanique.** Oscillateur (masse $m$, ressort $k$, amortissement visqueux $\alpha$) dont le bâti est excité par $x(t)$. **Rappel de cours** : en régime sinusoïdal forcé, $H(\omega) = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$ ; comportement passe-haut pour le déplacement relatif : accéléromètre à basse fréquence, capteur de déplacement à haute fréquence.

### Q35
> [!INDICATION]
> Lire sur la figure 12 l'altitude du point d'attache du ressort et celle de la masse. Quelle est la longueur du ressort à l'équilibre ?

#### Solution
L'axe $Oz$ est dirigé vers le haut (figure 12). Le point d'attache est à l'altitude $L$, donc la longueur du ressort au repos est $L-z_{eq}$. La tension équilibre le poids,

$$k(L-z_{eq}-\ell_0)-mg=0.$$

$$\boxed{z_{eq}=L-\ell_0-\frac{mg}{k}}$$

### Q36
> [!INDICATION]
> Distinguer les positions et les déplacements comptés à partir de l'équilibre (figure 13). Le ressort et l'amortisseur dépendent du mouvement relatif, alors que l'accélération à utiliser dans le référentiel terrestre est celle de la masse.

#### Solution
Dans le référentiel terrestre supposé galiléen, les altitudes de la masse et du point d'attache sont $z_{eq}+z_m$ et $L+x$. Le déplacement relatif est $z=z_m-x$. En projetant le PFD sur $Oz$ puis en utilisant Q35, on obtient

$$\begin{aligned}
m\ddot z_m&=-mg+k(L+x-z_{eq}-z_m-\ell_0)-\alpha(\dot z_m-\dot x)\\
&=-k(z_m-x)-\alpha(\dot z_m-\dot x).
\end{aligned}$$

En remplaçant $z_m$ par $x+z$, on en déduit

$$\boxed{m\ddot{z} + \alpha\dot{z} + kz = -m\ddot{x}}$$

Le terme $-m\ddot{x}$ est la force d'inertie d'entraînement.

### Q37
> [!INDICATION]
> Passer en notation complexe et diviser l'équation par $k$. Simplifier le carré du module pour la valeur de $Q$ imposée. Dans quelles conditions le terme d'amortissement domine-t-il dans le dénominateur ?

#### Solution
D'après Q36, $(k-m\omega^2+j\alpha\omega)Z=m\omega^2 X$. Avec $\omega_0^2=k/m$ et $Q=m\omega_0/\alpha$, on a

$$\boxed{H_{dm} = \frac{Z}{X} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2 + j(\omega/\omega_0)/Q}}$$

Pour $Q=1/\sqrt{2}$, en posant $y=\omega/\omega_0$, on obtient

$$|H_{dm}|=\frac{y^2}{\sqrt{(1-y^2)^2+2y^2}}=\frac{y^2}{\sqrt{1+y^4}}.$$

Le module croît sans pic et vaut $1/\sqrt{2}$ à $\omega_0$ (environ $-3$ dB). Les asymptotes se coupent à $0$ dB.

```text
Gain (dB)
  0 │           ┌──────────────
    │          /
    │         /  +40 dB/décade
    │        /
    └───────────┬─────────────→ log(ω/ω₀)
                0
```

- À basse fréquence, $H_{dm}\simeq y^2$ donne $z\simeq-\ddot x/\omega_0^2$. C'est un **accéléromètre**.
- Près de $\omega_0$, si $|1-y^2|\ll y/Q$, alors $H_{dm}\simeq-jQy$, soit $z\simeq-(Q/\omega_0)\dot x$. La mesure de **vitesse** est locale en fréquence.
- À haute fréquence, $H_{dm}\to-1$ et $z\simeq-x$. On mesure le **déplacement** du bâti en opposition de phase.

### Q38
> [!INDICATION]
> À très basse fréquence, quel terme domine dans l'équation ? Exprimer $\ddot{x}_{min}$ à partir de la résolution $\Delta z$. Comment faire pour la minimiser ?

#### Solution
$kz \approx -m\ddot{x}$, donc $z \approx -\ddot{x}/\omega_0^2$ :

$$\boxed{|\ddot{x}|_{min} = \omega_0^2\Delta z = \frac{k}{m}\Delta z}$$

Optimisation : diminuer $\omega_0$ (raideur $k$ faible, masse $m$ grande) tout en conservant $m\omega^2\ll k$ et $\alpha\omega\ll k$ dans la bande de mesure.

**IV.B — Géophone (rail de Laplace).** Le déplacement de la barre par rapport aux rails fait varier le flux magnétique. Le courant induit exerce en retour une force de Laplace sur la barre. Pour fixer les signes, on oriente le circuit dans le sens de $i$ indiqué sur la figure 15.

### Q39
> [!INDICATION]
> Une translation en bloc du circuit dans un champ uniforme modifie-t-elle le flux ? Que change un déplacement de la barre par rapport aux rails ?

#### Solution
Sur la figure 15, le sens de $i$ fixe la normale au circuit selon $+\vec e_x$. Seul le déplacement relatif de la barre modifie l'aire du circuit, de $\ell z$ par rapport à l'équilibre. Le flux vaut donc $\Phi=\Phi_0+\sigma z$. Par **induction électromagnétique**, la loi de Faraday donne

$$e=-\frac{d\Phi}{dt}=-\sigma\dot z.$$

Cette force électromotrice engendre un courant dans le circuit fermé.

### Q40
> [!INDICATION]
> Déterminer le sens du courant dans la barre mobile et calculer le produit vectoriel de la force de Laplace. Éliminer ensuite le courant à l'aide de la loi d'Ohm.

#### Solution
Sur la barre, le courant positif circule selon $-\vec e_y$. La force de Laplace vaut $i(-\ell\vec e_y)\times B_0\vec e_x=\sigma i\,\vec e_z$. En négligeant l'inductance propre, les deux équations sont

$$\begin{aligned}
m\ddot z+\alpha\dot z+kz&=-m\ddot x+\sigma i,\\
Ri&=e=-\sigma\dot z.
\end{aligned}$$

En éliminant $i$, on retrouve une force $-(\sigma^2/R)\dot z$ opposée au mouvement relatif, en accord avec la loi de Lenz. Ainsi

$$\boxed{\begin{aligned}
m\ddot{z} + \alpha'\dot{z} + kz&=-m\ddot{x}\\
\alpha'&=\alpha + \frac{\sigma^2}{R}
\end{aligned}}$$

Amortissement visqueux électromagnétique ajouté : $\sigma^2/R$.

### Q41
> [!INDICATION]
> Écrire l'équation caractéristique du mouvement libre. Quel doit être son discriminant à la frontière entre les régimes pseudo-périodique et apériodique ?

#### Solution
En identifiant le coefficient de $\dot z$ après division par $m$, on trouve

$$\boxed{\widetilde Q=\frac{m\omega_0}{\alpha'}=\frac{m\omega_0}{\alpha+\sigma^2/R}}.$$

Le régime critique correspond à une racine double de $ms^2+\alpha's+k=0$. Il faut donc $\alpha'^2=4mk$, soit $\alpha'=2m\omega_0$ et $\widetilde Q=1/2$. La résistance à choisir est

$$\boxed{R_c=\frac{\sigma^2}{2m\omega_0-\alpha}}.$$

Une résistance positive finie exige $\alpha<2m\omega_0$. Si l'amortissement mécanique est déjà critique, il faut ouvrir le circuit. S'il est supérieur, la résistance ne peut que l'augmenter.

**Protocole.** Écarter la barre et la lâcher sans vitesse initiale, bâti fixe. Partir d'une grande résistance et la diminuer jusqu'à la disparition des oscillations. On obtient ainsi le retour le plus rapide à l'équilibre sans dépassement, ce qui évite que les oscillations propres masquent la secousse suivante.

### Q42
> [!INDICATION]
> Relier la tension aux bornes de $R$ à la vitesse relative en utilisant Q40. Reprendre la fonction de transfert mécanique de Q37 avec l'amortissement total. Que devient $Z/X$ à haute fréquence ?

#### Solution
La tension mesurée est $Ri=e$, donc $E=-\sigma j\omega Z$. En reprenant Q37 avec $\widetilde Q$ à la place de $Q$ et $y=\omega/\omega_0$, on trouve

$$\boxed{H_{de}=\frac{E}{X}=\frac{-j\sigma\omega_0 y^3}{1-y^2+jy/\widetilde Q}}.$$

À haute fréquence, $Z/X\to-1$. Ainsi $E\simeq\sigma j\omega X$, soit

$$\boxed{e(t)\simeq\sigma\dot x(t)}.$$

Le géophone est alors un **capteur de vitesse**. Le rapport $E/(j\omega X)$ est passe-haut. Aux basses fréquences, $|H_{de}|$ décroît comme $\omega^3$ quand $\omega$ tend vers zéro.

Pour une mesure fidèle, il faut que le terme en $y^2$ domine à la fois $1$ et $y/\widetilde Q$. Les grands déplacements risquent de dépasser la course utile ou le domaine linéaire du ressort. À très haute fréquence, le modèle suppose encore l'inductance négligeable.

**IV.C — Asservissement en force.** Le second rail impose un courant $I=-H(j\omega)E$. La force de Laplace correspondante agit sur l'ensemble des deux barres solidaires. On cherche à régler l'amortissement et la raideur par le choix du correcteur.

### Q43
> [!INDICATION]
> Sur la figure 16, comparer les sens de parcours des deux barres mobiles par les courants positifs. En déduire le signe de la force supplémentaire.

#### Solution
Dans la seconde barre, le courant positif $I$ circule selon $+\vec e_y$ (figure 16). La force supplémentaire est donc $I\ell\vec e_y\times B_0\vec e_x=-\sigma I\,\vec e_z$. Les deux barres étant solidaires, Q40 devient

$$\boxed{m\ddot z+\alpha'\dot z+kz=-m\ddot x-\sigma I}.$$

### Q44
> [!INDICATION]
> Identifier successivement les blocs de mesure, de commande et de retour de force. Vérifier les unités des deux entrées du sommateur de la figure 17.

#### Solution
Les trois cases de la figure 17 correspondent à

$$\begin{aligned}
Z\longrightarrow E&:\quad -\sigma j\omega,\\
E\longrightarrow I&:\quad -H(j\omega),\\
I\longrightarrow F&:\quad -\sigma.
\end{aligned}$$

La figure représente la mécanique par un sommateur. Pour additionner deux forces, il faut multiplier l'accélération $-\omega^2 X$ par $-m$. La somme donne $D Z$, avec $D=k-m\omega^2+j\alpha'\omega$. En explicitant ces conversions, on obtient la boucle suivante.

```text
                ┌───── F ←──── [−σ] ←───────────────────┐
                ↓                                       │
−ω²X → [−m] → ( + ) → [1/D] → Z → [−σjω] → E → [−H] → I ┘
```

### Q45
> [!INDICATION]
> Éliminer $E$ et $I$ dans l'équation mécanique en utilisant les trois blocs de Q44, puis isoler $Z/X$.

#### Solution
Avec $I=-H(j\omega)E=\sigma j\omega H(j\omega)Z$, on trouve

$$(k - m\omega^2 + j\alpha'\omega)Z = m\omega^2 X - \sigma^2 j\omega H(j\omega)Z$$

$$\boxed{H_d = \frac{Z}{X} = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2 j\omega H(j\omega)}}$$

### Q46
> [!INDICATION]
> Si $H = g_1$ (gain pur), le terme de retour $\sigma^2 j\omega g_1$ s'ajoute à quel coefficient existant ?

#### Solution
$$\alpha_{eff} = \alpha' + g_1\sigma^2$$

La pulsation propre $\omega_0$ est inchangée. Le facteur de qualité $m\omega_0/\alpha_{eff}$ **diminue**. L'amortissement accru atténue un éventuel pic de résonance et peut le supprimer.

### Q47
> [!INDICATION]
> Avec $H=g_2/(j\omega)$, quel coefficient du dénominateur de $H_d$ change ? Exprimer $F$ en fonction de $Z$ puis revenir au temps en utilisant $-\omega^2 X$. Comparer à la force d'inertie et tenir compte de l'orientation de $u$ sur la figure 16.

#### Solution
Pour $H=g_2/(j\omega)$, le terme $\sigma^2j\omega H$ du dénominateur de Q45 vaut $g_2\sigma^2$. Il s'ajoute à $k$, donc

$$\boxed{\omega_0'^2 = \omega_0^2 + \frac{g_2\sigma^2}{m}}$$

Le correcteur intégral **augmente la pulsation propre** (rétroaction en force de rappel) : il contrôle la fréquence propre et réduit le mouvement relatif à basse fréquence. $H_d = \frac{m\omega^2}{k+g_2\sigma^2-m\omega^2+j\alpha'\omega}$ ; force $F = -\sigma I = -g_2\sigma^2H_dX$, et à basse fréquence :

$$f \approx \frac{g_2\sigma^2}{k+g_2\sigma^2}m\ddot{x} \xrightarrow[g_2\sigma^2\gg k]{} m\ddot{x}$$

À basse fréquence et pour $g_2\sigma^2\gg k$, la force de réaction compense presque la force d'inertie d'entraînement $-m\ddot{x}$. La barre se déplace alors très peu par rapport au bâti. Avec l'orientation de la figure 16, $u=rI=-r f/\sigma\simeq-(rm/\sigma)\ddot{x}$. On obtient un **accéléromètre**.

### Q48
> [!INDICATION]
> Associer les actions des Q46 et Q47. Reprendre la condition sur le discriminant de Q41 en utilisant la nouvelle pulsation propre, puis vérifier la condition de compensation à basse fréquence.

#### Solution
$$\boxed{H(j\omega) = g_1 + \frac{g_2}{j\omega}}$$

Le dénominateur de Q45 devient $k+g_2\sigma^2-m\omega^2+j\omega(\alpha'+g_1\sigma^2)$. On choisit d'abord $g_2\sigma^2\gg k$ pour que la force de retour compense presque $-m\ddot x$ à basse fréquence (Q47). On impose ensuite l'amortissement critique $\alpha'+g_1\sigma^2=2m\omega_0'$ (Q41), soit

$$\boxed{\begin{aligned}
g_2&=\frac{m(\omega_0'^2-\omega_0^2)}{\sigma^2},\\
g_1&=\frac{2m\omega_0'-\alpha'}{\sigma^2}.
\end{aligned}}$$

On prend donc $\omega_0'\gg\omega_0$ et $2m\omega_0'>\alpha'$ pour avoir des gains positifs. La compensation est approchée dans la bande $\omega\ll\omega_0'$.

### Q49
> [!INDICATION]
> Poser $s=j\omega$, écrire $H_v=H_d/s$ et chasser les puissances négatives de $s$. Diviser par le terme constant du dénominateur et identifier les coefficients de (13). Pour le tracé, comparer les modules des termes du dénominateur deux à deux.

#### Solution
En posant $s=j\omega$ dans Q45 avec $H=g_1+g_2/s+g_3/s^2$, on obtient

$$\begin{aligned}
H_v&=\frac{H_d}{s}\\
&=\frac{-ms^2}{ms^3+(\alpha'+\sigma^2g_1)s^2+(k+\sigma^2g_2)s+\sigma^2g_3}.
\end{aligned}$$

On divise par $\sigma^2g_3$ et on remplace $s$ par $j\omega$. On retrouve (13),

$$\boxed{H_v=\frac{\omega^2/\omega_{02}^3}
{1+j\dfrac{\omega}{Q'\omega_{01}}-\dfrac{\omega^2}{\omega_{01}^2}-j\dfrac{\omega^3}{\omega_{02}^3}}}$$

avec, par identification,

$$\boxed{\begin{aligned}
\omega_{02}&=\left(\frac{\sigma^2g_3}{m}\right)^{1/3},\\
\frac{1}{\omega_{01}^2}&=\frac{\omega_0}{\widetilde Q\,\omega_{02}^3}+\frac{g_1}{g_3},\\
\frac{1}{Q'\omega_{01}}&=\frac{\omega_0^2}{\omega_{02}^3}+\frac{g_2}{g_3}.
\end{aligned}}$$

Le premier rail reste fermé sur $R$, d'où le facteur $\widetilde Q$ de Q41. Si $Q$ désigne comme en Q37 le facteur mécanique seul, on doit écrire

$$\frac{1}{\omega_{01}^2}=\frac{\omega_0}{Q\,\omega_{02}^3}+\frac{g_1+1/R}{g_3}.$$

La forme ne faisant intervenir que $Q,\omega_0,\omega_{02},g_1,g_3$ suppose donc que $Q$ inclut l'amortissement électrique ou que celui-ci est négligeable.

Pour $\omega_{02}\gg\omega_{01}$ et $Q'$ de l'ordre de l'unité, les termes dominants du dénominateur sont successivement le terme constant, le terme quadratique et le terme cubique. Les deux derniers ont même module à $\omega_h=\omega_{02}^3/\omega_{01}^2\gg\omega_{02}$. Ainsi

$$|H_v|\simeq\begin{cases}
\omega^2/\omega_{02}^3 & \omega\ll\omega_{01},\\
\omega_{01}^2/\omega_{02}^3 & \omega_{01}\ll\omega\ll\omega_h,\\
1/\omega & \omega\gg\omega_h.
\end{cases}$$

```text
Gain (dB, référence 1 s)
  ↑
  │             ┌───────────────────────┐
  │            /                         \
  │           /                            \
  │  +40 dB/décade                    −20 dB/décade
  └─────────────┬───────┬───────────────┬────────→ log ω
               ω₀₁     ω₀₂             ωₕ
```

Sur le palier, $H_v\simeq-\omega_{01}^2/\omega_{02}^3$ est une constante en secondes. Le déplacement $z$ est donc proportionnel à $\dot x$. On obtient un **capteur de vitesse** dans la bande demandée $\omega_{01}<\omega<\omega_{02}$, à l'écart de la transition basse.

En toute rigueur, le palier exige aussi $\omega\gg\omega_{01}/Q'$ pour que le terme linéaire soit négligeable devant le terme quadratique. Le seul rapport $\omega_{02}/\omega_{01}$ ne garantit pas ce comportement pour tout réglage. Si le terme linéaire domine, la pente est alors de $+20$ dB/décade.

> [!METHODE]
> Le gain $g_1$ ajoute un amortissement $g_1\sigma^2$ et l'intégrateur $g_2/(j\omega)$ une raideur $g_2\sigma^2$. Le double intégrateur ajoute le terme constant $\sigma^2g_3$ au dénominateur de degré trois de $H_v$. Il faut distinguer la mesure de l'accélération par le courant de retour en régime de compensation (Q47) et la mesure de la vitesse par le déplacement relatif sur le palier (Q49).

#### Compléments de cours — Partie IV

**Sismomètre mécanique.** $m\ddot{z}+\alpha\dot{z}+kz = -m\ddot{x}$ (la secousse excite le bâti ; $z$ est le mouvement relatif).

Fonction de transfert $H_{dm} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$ : passe-haut — à BF $z\approx-\ddot{x}/\omega_0^2$ (accéléromètre, seuil $\omega_0^2\Delta z$, d'où $k$ faible et $m$ grand) ; à HF $z\approx -x$ (capteur de déplacement).

**Géophone (rail de Laplace)** : couplage $e = -\sigma\dot z$, $F_z = \sigma i$, $i = e/R$ → amortissement électromagnétique $\alpha' = \alpha+\sigma^2/R$, $\widetilde Q = m\omega_0/\alpha'$ ;
en mesurant $e = Ri = -\sigma\dot z$, on a à HF $e\approx\sigma\dot x$ : capteur de **vitesse**, passe-haut de fréquence propre $\omega_0$.

**Asservissement en force** : second rail imposant $I = -H(j\omega)E$, force $-\sigma I$ ; $H_d = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2j\omega H(j\omega)}$.

Gain pur $g_1$ → amortissement $g_1\sigma^2$ ; intégrateur $g_2/(j\omega)$ → raideur $g_2\sigma^2$, $\omega_0'^2 = \omega_0^2+g_2\sigma^2/m$.

Pour $g_2\sigma^2\gg k$, la force de retour compense presque la force d'inertie à basse fréquence ($f\simeq m\ddot x$). Le mouvement relatif est alors très faible et le courant $I$ mesure l'accélération.

Correcteur PID $H = g_1+g_2/(j\omega)+g_3/(j\omega)^2$ : $\omega_{02}^3 = \sigma^2g_3/m$, $\frac{1}{\omega_{01}^2} = \frac{\omega_0}{\widetilde Q\,\omega_{02}^3}+\frac{g_1}{g_3}$, $\frac{1}{Q'\omega_{01}} = \frac{\omega_0^2}{\omega_{02}^3}+\frac{g_2}{g_3}$ ;
pour $Q'$ de l'ordre de l'unité, $H_v = Z/(j\omega X)$ est **passe-bande** (+40 dB/déc, palier, −20 dB/déc) : capteur de vitesse large bande pour $\omega_{01}<\omega<\omega_{02}$ (sismomètres large bande type Wielandt-Streckeisen du réseau GEOSCOPE).

## Bilan

**Méthodes à retenir** :

- Barre élastique : loi de Hooke locale $\sigma = E u_x$, PFD sur une tranche → équation de d'Alembert, $c_p = \sqrt{E/\rho}$ (Q1–Q5) ; bilan d'énergie local $e = \frac{\rho}{2}u_t^2+\frac{E}{2}u_x^2$, vecteur de Poynting $S_x = -E u_x u_t$ (Q8).
- Couche cisaillée : terme source $\frac{\tau_c-\tau_f}{h}$ dans le PFD, $A = 1/(Eh)$ (Q9–Q10) ; adimensionnement, limite quasi-statique si $\ell/T\ll c_p$, $K = \frac{\tau_0\ell^2}{u_0Eh} = \frac{F_{\text{cis}}}{F_{\text{élastique}}}$ (Q12–Q13) ;
  Coulomb $\tau_f = \tau_r$ en glissement vers $+x$, $\tau_f = \tau_c$ dans la zone restée fixe (Q14–Q15) ;
  fracture quasi-statique : profil parabolique, $E_e$, $W_{cis} = 2E_e$, $G = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$
  croissant avec $\ell_g$, seuil $G_c$, $L_c$, $\tau_{c\,lim}$ (Q16–Q23).
- Optique des ondes sismiques : $k_x$ commun, $\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}}$, angle limite $\sin i_\ell = c_{p1}/c_{p2}$, onde évanescente $e^{-z/\delta}$ à $v_\varphi = c_{p1}/\sin i_1$, cône de Mach $\sin\theta_c = c_{p1}/c_{p2}$ (Q24–Q27) ;
  ondes D/R/H, $T_D$, $T_R$, $T_H = x/c_2+\tau_1$, $x_d = 2h\sqrt{(c_2+c_1)/(c_2-c_1)}$, premières arrivées en ligne brisée, lecture des vitesses et épaisseurs sur le sismogramme (Q28–Q33) ; couche de basse vitesse = aveugle (Q34).
- Détection : oscillateur excité par le bâti, $H_{dm}$ passe-haut, accéléromètre à BF / déplacement à HF (Q35–Q38) ; géophone = amortissement électromagnétique $\sigma^2/R$, capteur de vitesse à HF (Q39–Q42) ;
  asservissement en force : gain pur → amortissement, intégrateur → $\omega_0'$, compensation approchée de la force d'inertie à BF pour $g_2\sigma^2\gg k$, accéléromètre par la mesure de $I$ (Q43–Q48) ;
  PID large bande : $\omega_{02}^3 = \sigma^2g_3/m$, $\omega_{01}$, $Q'$, capteur de vitesse passe-bande pour $Q'$ de l'ordre de l'unité et $\omega_{01}<\omega<\omega_{02}$ (Q49).

**Pré-requis à revoir** : loi de Hooke et équation des ondes, PFD sur un volume élémentaire et analyse dimensionnelle, frottement de Coulomb et bilans énergétiques, lois de Descartes et ondes évanescentes, oscillateur harmonique amorti en régime sinusoïdal forcé et diagramme de Bode, induction électromagnétique et force de Laplace, asservissements (schéma-bloc, boucle fermée, correcteurs P et I).

**Questions classiques transposables** : Q5–Q6 (célérité d'onde dans un solide), Q8 (bilan d'énergie + Poynting), Q10 (terme source d'un cisaillement), Q20–Q22 (taux de restitution d'énergie d'une fissure), Q25–Q26 (angle limite et onde évanescente), Q30–Q31 (ondes de tête et crossover en réfraction sismique), Q37 (fonction de transfert d'un sismomètre), Q41–Q42 (géophone : amortissement électromagnétique, capteur de vitesse), Q47–Q49 (rétroaction en force, correcteur PI/PID).
