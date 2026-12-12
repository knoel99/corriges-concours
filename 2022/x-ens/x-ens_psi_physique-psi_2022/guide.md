# X-ENS PSI — Physique PSI 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique de la filière PSI du concours X-ENS, session 2022 (épreuve XSR, mercredi 27 avril 2022, 08 h–12 h, durée 4 h, **calculatrice non autorisée** — les applications numériques sont des ordres de grandeur simples). Le sujet « Étude et mesure des séismes » compte 16 pages et **49 questions** en quatre parties :

- **Partie I — Ondes mécaniques dans les solides** (Q1–Q8) : loi de Hooke, analyse dimensionnelle du module de Young, équation de d'Alembert pour les ondes de compression-dilatation d'une barre, célérité des ondes P, bilan local d'énergie et vecteur de Poynting. Notions mobilisées : mécanique des milieux continus élastiques (contrainte, déformation), équation des ondes, densité d'énergie.
- **Partie II — Mécanisme de génération d'un séisme** (Q9–Q23) : couche de solide cisaillée sur un substrat, modèle de Coulomb, passage à la limite quasi-statique par adimensionnement, énergie élastique, travail des cisaillements, taux de restitution d'énergie $G$, critères de stabilité. Notions mobilisées : PFD sur un volume élémentaire, frottement de Coulomb, analyse dimensionnelle, bilan énergétique d'une fracture.
- **Partie III — Propagation d'ondes sismiques** (Q24–Q34) : lois de Snell-Descartes à une interface solide-solide, angle limite, onde évanescente, cône de Mach, réfraction sismique (ondes directe D, réfléchie R, réfractée de tête H), distance de crossover, lecture de sismogramme, multicouche, couche de basse vitesse. Notions mobilisées : optique géométrique appliquée aux ondes (vecteurs d'onde, lois de Descartes), temps de trajet.
- **Partie IV — Détection des ondes sismiques : principe du géophone** (Q35–Q49) : oscillateur mécanique amorti excité par le bâti, fonction de transfert et régimes (déplacement / vitesse / accélération), géophone à rail de Laplace (induction, amortissement électromagnétique), asservissement en force et correcteur PID (sismomètre large bande). Notions mobilisées : mécanique du point (oscillateur harmonique amorti, régime sinusoïdal forcé), électromagnétisme (loi de Faraday, force de Laplace), asservissements (schéma-bloc, fonction de transfert en boucle fermée, diagramme de Bode).

Les parties III et IV sont indépendantes des parties I et II — on peut les aborder dans n'importe quel ordre. Données : granite, $E_{gr} \simeq 70$ GPa, $\rho_{gr} \simeq 2500$ kg·m⁻³.

**Difficulté et gestion du temps** : 4 h pour 49 questions, beaucoup de questions courtes (Q1–Q3, Q6–Q8, Q14–Q15, Q24–Q25, Q28–Q29 sont des questions de cours ou des calculs directs) qui rapportent vite des points. Les questions plus longues sont le bilan d'énergie (Q8, Q11), le modèle quasi-statique (Q12–Q13, Q16–Q23), la réfraction sismique (Q30–Q33) et l'asservissement (Q43–Q49). Questions abordables à ne pas manquer : Q6 (célérité), Q10 ($A = 1/(Eh)$), Q20–Q22 ($G$, $L_c$, $\tau_{c\,lim}$), Q25–Q26 (angle limite, onde évanescente), Q28–Q31 (ondes D, R, H, $x_d$), Q37 (fonction de transfert), Q41–Q42 (géophone).

**Limite de la source** : extraction texte sans OCR ; les figures (sismogramme figure 11, schéma-bloc figure 17) sont des images sans texte. Pour Q32 et Q44, la méthode est donnée et les réponses déductibles du texte ; aucune valeur de figure n'est inventée.

## Partie I — Ondes mécaniques dans les solides

Cette partie pose le modèle de barre élastique (loi de Hooke) et en dérive l'équation de d'Alembert des ondes de compression, avec son bilan d'énergie. **Rappel de cours** : la contrainte $\sigma = F/S$ et la déformation relative $\Delta L/L$ sont liées par la loi de Hooke $\sigma = E\,\Delta L/L$ ; pour une tranche élémentaire, la déformation locale est $\varepsilon = \partial u/\partial x$ ; le PFD sur un élément de volume $\rho S\,dx$ fournit l'équation d'onde, de célérité $c = \sqrt{E/\rho}$.

### Q1
> [!INDICATION]
> Partir de la loi de Hooke écrite sous la forme $\Delta L/L = \sigma/E$ : à gauche une grandeur sans dimension, à droite une pression sur $E$.

> [!INDICATION]
> Exprimer l'unité de $\sigma = F/S$ en unités SI de base.

#### Solution
$\Delta L/L$ est sans dimension, donc $[E] = [\sigma] = [F/S]$. Avec $F$ en N et $S$ en m² :

$$[\sigma] = \frac{\mathrm{N}}{\mathrm{m}^2} = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}$$

$$\boxed{[E] = \mathrm{Pa} = \mathrm{N\cdot m^{-2}} = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}}$$

### Q2
> [!INDICATION]
> Que vaut $\Delta L$ pour un matériau « infiniment rigide » soumis à une force finie ?

#### Solution
Un matériau parfaitement rigide ne se déforme jamais ($\Delta L = 0$ pour toute force finie) : la loi de Hooke exige alors $E \to +\infty$.

$$\boxed{E \to +\infty \ \text{(rigidité parfaite)}}$$

### Q3
> [!INDICATION]
> Exprimer la longueur déformée de la tranche $[x, x+dx]$ en fonction de $u(x,t)$ et $u(x+dx,t)$, puis faire un développement limité (on rappelle $\partial u/\partial x \ll 1$).

#### Solution
La tranche déformée s'étend de $x+u(x,t)$ à $x+dx+u(x+dx,t)$, soit une longueur $dx + u(x+dx,t)-u(x,t) = dx(1+\partial u/\partial x)$ :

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
$$\rho S\,dx\,\frac{\partial^2 u}{\partial t^2} = F(x+dx,t) - F(x,t) = \frac{\partial F}{\partial x}dx = SE\frac{\partial^2 u}{\partial x^2}dx$$

$$\boxed{\frac{\partial^2 u}{\partial x^2} - \frac{1}{c_p^2}\frac{\partial^2 u}{\partial t^2} = 0 \quad \text{avec} \quad c_p = \sqrt{\frac{E}{\rho}}}$$

C'est l'**équation de d'Alembert** (équation des ondes 1D).

> [!METHODE]
> Barre élastique = PFD sur une tranche + loi de Hooke locale $\sigma = E u_x$ ; la célérité vaut toujours $\sqrt{\text{coefficient élastique}/\text{coefficient d'inertie}}$.

### Q6
> [!INDICATION]
> Application numérique de $c_p = \sqrt{E/\rho}$ avec $E = 70$ GPa et $\rho = 2500$ kg·m⁻³ (l'énoncé donne l'indice $7/25 \simeq 0{,}53$).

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
> Multiplier l'équation (2) par $\partial u/\partial t$, utiliser l'identité proposée et $c_p^2 = E/\rho$, puis reconnaître des dérivées totales en $t$ et en $x$. Quels termes reconnaît-on ?

#### Solution
$$\frac{\partial^2 u}{\partial x^2}\frac{\partial u}{\partial t} - \frac{\rho}{E}\frac{\partial^2 u}{\partial t^2}\frac{\partial u}{\partial t} = 0$$

Après multiplication par $E$ et identification (identité de l'énoncé) :

$$\boxed{\frac{\partial}{\partial t}\left[\frac{\rho}{2}\left(\frac{\partial u}{\partial t}\right)^{2} + \frac{E}{2}\left(\frac{\partial u}{\partial x}\right)^{2}\right] = E\,\frac{\partial}{\partial x}\left(\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\right)}$$

- $\frac{\rho}{2}(\partial u/\partial t)^2$ : énergie volumique **cinétique** ;
- $\frac{E}{2}(\partial u/\partial x)^2 = \frac{1}{2}\sigma\varepsilon$ : énergie volumique **potentielle élastique** ;
- $\vec{S} = -E\frac{\partial u}{\partial x}\frac{\partial u}{\partial t}\vec{e_x}$ : **vecteur de Poynting**. Pour une onde progressive $u=f(x-c_p t)$, $S_x = Ec_p(\partial u/\partial x)^2 > 0$ : l'énergie se propage de façon **unidirectionnelle** selon $+\vec{e_x}$.

> [!PIEGE]
> Ne pas oublier le signe du vecteur de Poynting : c'est $-E u_x u_t$, qui ne devient positif (propagation selon $+x$) que pour une onde progressive vers les $x$ croissants.

#### Compléments de cours — Partie I

**Barre élastique et onde de compression.** Contrainte $\sigma = F/S$, déformation $\varepsilon = \Delta L/L$ (ou localement $\varepsilon = \partial u/\partial x$) ; loi de Hooke $\sigma = E\varepsilon$, $E$ en Pa. Le PFD sur une tranche donne l'équation de d'Alembert $\partial^2 u/\partial x^2 = \frac{1}{c^2}\partial^2 u/\partial t^2$ avec $c = \sqrt{E/\rho}$ (onde longitudinale, dite P en sismologie). **Bilan d'énergie local** : $\frac{\partial e}{\partial t} + \frac{\partial S_x}{\partial x} = 0$ avec $e = \frac{\rho}{2}u_t^2 + \frac{E}{2}u_x^2$ et $S_x = -E u_x u_t$ ; pour une onde progressive, $S_x = c\,e > 0$. Ordre de grandeur : dans le granite, $c_p \approx 5{,}3$ km/s.

## Partie II — Mécanisme de génération d'un séisme

**II.A — Couche cisaillée.** Cette sous-partie écrit le bilan des forces sur une tranche de couche (traction longitudinale + cisaillements au sommet et à l'interface) et en déduit l'équation du mouvement avec terme source. **Rappel de cours** : PFD sur un volume élémentaire ; frottement de Coulomb à la limite du glissement $\|T\| = f\|N\|$.

### Q9
> [!INDICATION]
> Sur la tranche $[x,x+dx]$ (volume $hH dx$), lister les forces selon $\vec{e_x}$ : traction nette $hH\,\partial\sigma/\partial x\,dx$, cisaillement au sommet $\tau_c H dx$ selon $+\vec{e_x}$, frottement à l'interface $-\tau_f H dx$. Que deviennent les forces normales ?

#### Solution
Les forces normales ($\sigma_N$ au sommet, $\sigma_R$ du substrat) se compensent selon $\vec{e_z}$ (pas de mouvement vertical). Selon $\vec{e_x}$ :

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
- $-\frac{\tau_f}{h}u_t$ : puissance volumique **résistante** du frottement ; par unité de surface d'interface, $-\tau_f u_t$ est la puissance dissipée par frottement → c'est le terme qui traduit l'**échauffement de l'interface**.

**II.B — Modèle quasi-statique de fracture.** On adimensionne l'équation (4) pour faire apparaître la limite quasi-statique, puis on modélise le contact par Coulomb et on fait des bilans d'énergie (travail des cisaillements vs énergie élastique) pour définir le taux de restitution $G$. **Rappel de cours** : adimensionnement (choisir des échelles $\ell$, $T$, $u_0$, $\tau_0$) ; énergie élastique volumique $\frac{1}{2}E\varepsilon^2$ ; frottement de Coulomb.

### Q12
> [!INDICATION]
> Poser $x=\ell\tilde{x}$, $t=T\tilde{t}$, $u=u_0\tilde{u}$, $\tau=\tau_0\tilde{\tau}$ dans (4), multiplier par $\ell^2/u_0$. Quel coefficient sans dimension apparaît devant $(\tilde{\tau}_c-\tilde{\tau}_f)$ ?

> [!INDICATION]
> La condition $\ell/T \ll c_p$ rend le terme en $\partial^2\tilde{u}/\partial\tilde{t}^2$ négligeable : quelle équation quasi-statique obtient-on ?

#### Solution
$$\frac{\ell^2}{T^2 c_p^2}\frac{\partial^2 \tilde{u}}{\partial \tilde{t}^2} = \frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2} + \frac{\tau_0\ell^2}{u_0 E h}(\tilde{\tau}_c - \tilde{\tau}_f)$$

Avec $\frac{\ell^2}{T^2c_p^2} \ll 1$ :

$$\boxed{\frac{\partial^2 \tilde{u}}{\partial \tilde{x}^2} = -K(\tilde{\tau}_c-\tilde{\tau}_f), \quad K = \frac{\tau_0\ell^2}{u_0 E h}}$$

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
En glissement :

$$\boxed{\tau_f = \tau_r = f\,\sigma_N}$$

($\tau_f$ positif selon $-\vec{e_x}$, sens opposé au glissement de la couche).

### Q15
> [!INDICATION]
> Non-glissement = la couche reste collée : quelle condition sur $u$ ? Puis lire $\tau_f$ dans l'équation (7).

#### Solution
Non-glissement : $u(x,t) = 0$. L'équation (7) donne alors :

$$\boxed{\tau_f = \tau_c \quad (\text{frottement statique, } |\tau_f|\le\tau_r)}$$

### Q16
> [!INDICATION]
> Dans la zone glissée $[ -\ell_g,\ell_g]$, $\tau_f = \tau_r$ et $\tau_c$ est uniforme : résoudre $\partial^2 u/\partial x^2 = (\tau_r-\tau_c)/(Eh)$ avec la symétrie $u_x(0)=0$ et le raccordement $u=0$ en $\pm\ell_g$.

#### Solution
$$\frac{\partial^2 u}{\partial x^2} = -\frac{\tau_c-\tau_r}{Eh} \ \Rightarrow\ u_x = -\frac{(\tau_c-\tau_r)x}{Eh}$$

$$\boxed{u(x) = \frac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh} \ \ (|x|\le\ell_g), \qquad u(x)=0 \ \ (|x|>\ell_g)}$$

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
> Travail des cisaillements, par unité de surface de chaque face : $(\tau_c-\tau_f)u$ ; intégrer sur la largeur $H$ et la longueur de la couche.

#### Solution
$$W_{cis} = H\int_0^L (\tau_c-\tau_f)u\,dx = H(\tau_c-\tau_r)\int_{-\ell_g}^{\ell_g}u\,dx$$

$$\boxed{W_{cis} = \frac{2H(\tau_c-\tau_r)^2\ell_g^3}{3Eh} = 2E_e}$$

### Q19
> [!INDICATION]
> Dériver $W_{cis}$ et $E_e$ par rapport à la taille totale de la zone $2\ell_g$ (poser $L_g=2\ell_g$). Que vaut le rapport des deux taux ?

#### Solution
Avec $L_g = 2\ell_g$ : $W_{cis} = \frac{H(\tau_c-\tau_r)^2}{12Eh}L_g^3$, $E_e = W_{cis}/2$, donc :

$$\frac{dW_{cis}}{d(2\ell_g)} = \frac{H(\tau_c-\tau_r)^2\ell_g^2}{Eh}, \qquad \frac{dE_e}{d(2\ell_g)} = \frac{H(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$$

Le travail croît **deux fois plus vite** que l'énergie stockée : il apparaît un **surplus d'énergie** $\frac{1}{H}\frac{d(W_{cis}-E_e)}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$.

### Q20
> [!INDICATION]
> $G(2\ell_g) = \frac{1}{H}\frac{d(W_{cis}-E_e)}{d(2\ell_g)}$ : assembler Q19. À quoi peut servir cette énergie accumulée à l'interface ?

#### Solution
$$\boxed{G(2\ell_g) = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh} = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh}}$$

Cette énergie accumulée sert à **rompre les micro-contacts** de l'interface (énergie de fracture) et à chauffer l'interface — ce n'est pas de l'énergie stockée élastiquement.

### Q21
> [!INDICATION]
> La progression de la zone glissante exige que l'énergie restituée couvre le coût de fracture $G_c$.

#### Solution
$$\boxed{G(2\ell_g) \ge G_c}$$

### Q22
> [!INDICATION]
> Écrire l'égalité $G = G_c$ et isoler la taille limite $L_c$ (à $\tau_c$ fixée), puis le seuil $\tau_{c\,lim}$ (à $2\ell_g$ fixée).

#### Solution
Avec $G(2\ell_g) = \frac{(\tau_c-\tau_r)^2(2\ell_g)^2}{8Eh} = G_c$ :

$$\boxed{L_c = \frac{2\sqrt{2EhG_c}}{\tau_c-\tau_r}}$$

$$\boxed{\tau_{c\,lim} = \tau_r + \frac{\sqrt{2EhG_c}}{\ell_g}}$$

### Q23
> [!INDICATION]
> Signe de $dG/d(2\ell_g)$ ? Si $G > G_c$, que se passe-t-il ? Le surplus $G-G_c$ devient quelle forme d'énergie ?

#### Solution
$$\frac{dG}{d(2\ell_g)} = \frac{(\tau_c-\tau_r)^2(2\ell_g)}{4Eh} > 0$$

$G$ croît avec la taille : la croissance est **instable**. Si $G > G_c$, la zone glissante s'étend spontanément (fracture instable = séisme). Le surplus $G - G_c$, non stocké élastiquement, devient **énergie cinétique** de la couche (et chaleur à l'interface) : oui, l'énergie cinétique volumique augmente — c'est la rupture dynamique (l'inertie est négligée dans le modèle quasi-statique lui-même).

> [!PIEGE]
> « Instable » signifie ici que $G$ croît avec la taille de la fissure : une fois le seuil franchi, plus rien n'arrête la croissance dans ce modèle.

#### Compléments de cours — Partie II

**Couche cisaillée et équation avec source.** Pour une couche d'épaisseur $h$ (petite devant les autres dimensions), le PFD sur une tranche donne $\rho h\,u_{tt} = Eh\,u_{xx} + (\tau_c - \tau_f)$, soit l'équation (4) avec $A = 1/(Eh)$. Le bilan d'énergie fait apparaître la puissance volumique des cisaillements $\frac{\tau_c-\tau_f}{h}u_t$ ; le terme $-\tau_f u_t$ (par unité de surface d'interface) est la puissance dissipée (échauffement). **Adimensionnement** : avec les échelles $\ell$, $T$, $u_0$, $\tau_0$, le rapport sans dimension $K = \frac{\tau_0\ell^2}{u_0Eh}$ compare force de cisaillement et force de rappel élastique ; si $\ell/T \ll c_p$, on est en régime quasi-statique ($u_{xx} = -(\tau_f-\tau_c)/(Eh)$, équation (7)). **Frottement de Coulomb** : en glissement $\tau_f = \tau_r = f\sigma_N$ ; sinon $u = 0$ et $\tau_f = \tau_c$ (statique). **Bilan énergétique de la fracture** : profil parabolique $u = \frac{(\tau_c-\tau_r)(\ell_g^2-x^2)}{2Eh}$ dans la zone glissée, $E_e = \frac{H(\tau_c-\tau_r)^2\ell_g^3}{3Eh}$, $W_{cis} = 2E_e$, d'où $G(2\ell_g) = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$ : taux de restitution d'énergie surfacique, croissant avec la taille de la zone (instable), comparé au coût de fracture $G_c$.

## Partie III — Propagation d'ondes sismiques

**III.A — Snell-Descartes sismique.** Analogie optique : continuité de la phase à l'interface → égalité des composantes tangentielles des vecteurs d'onde. **Rappel de cours** : lois de Descartes (plan d'incidence ; $\sin i_1/c_1 = \sin i_2/c_2$) ; au-delà de l'angle limite, onde évanescente.

### Q24
> [!INDICATION]
> Plan d'incidence = plan du vecteur d'onde incident et de la normale. L'égalité des composantes tangentielles $k_{ix}=k_{rx}=k_{tx}=k_x$ vient de la continuité de la phase en $z=0$. Exprimer $k_x$ avec $\omega$, $\sin i_1$, $c_{p1}$, et en déduire les deux lois.

#### Solution
Première loi : les trois rayons sont dans le plan d'incidence $(O,\vec{e_x},\vec{e_z})$. Seconde loi : réflexion $r=i_1$ ; transmission :

$$\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}}$$

$$\boxed{k_x = \frac{\omega}{c_{p1}}\sin i_1}$$

### Q25
> [!INDICATION]
> Avec $c_{p1}<c_{p2}$, $\sin i_2 = (c_{p2}/c_{p1})\sin i_1$ atteint 1 pour quel angle ?

#### Solution
$$\boxed{\sin i_\ell = \frac{c_{p1}}{c_{p2}}, \quad i_\ell = \arcsin\frac{c_{p1}}{c_{p2}}}$$

### Q26
> [!INDICATION]
> Au-delà de $i_\ell$, $\cos i_2$ devient imaginaire pur : calculer $k_{tz} = \sqrt{k_t^2-k_x^2} = j/\delta$ et exprimer $\delta$ avec $\sin i_\ell$. Quelle est la structure de l'onde transmise, sa direction et sa vitesse de propagation ?

> [!INDICATION]
> Onde réfléchie : $k_{rz} = -k_{iz}$.

#### Solution
$$\boxed{\vec{k_r} = \frac{\omega}{c_{p1}}(\sin i_1\,\vec{e_x} - \cos i_1\,\vec{e_z})}$$

$$\boxed{\delta = \frac{c_{p1}}{\omega\sqrt{\sin^2 i_1 - \sin^2 i_\ell}} \ \text{(m)}, \qquad k_{tz} = \frac{j}{\delta}}$$

$$\vec{u_t} = U_{t0}e^{-z/\delta}e^{j(\omega t - k_x x)}\vec{e_x}$$

Onde **évanescente** polarisée selon $\vec{e_x}$, décroissant sur la profondeur $\delta$, se propageant selon $+\vec{e_x}$ à la vitesse de phase :

$$\boxed{v_\varphi = \frac{\omega}{k_x} = \frac{c_{p1}}{\sin i_1}}$$

### Q27
> [!INDICATION]
> À l'incidence limite, la perturbation de l'interface avance à $v = c_{p2} = c_{p1}/\sin i_\ell$ ; en $dt$ elle émet un cercle de rayon $c_{p1}dt$. Le front de Mach est tangent à ces cercles : quel sinus obtient-on ?

#### Solution
$$\boxed{\sin\theta_c = \frac{c_{p1}dt}{v\,dt} = \frac{c_{p1}}{c_{p2}} = \sin i_\ell}$$

Sur le schéma (triangle rectangle d'hypoténuse $v\,dt$ et de côté opposé $c_{p1}dt$), la normale au cône — direction de l'onde ré-émise — fait avec la normale à l'interface le même angle que le front avec l'interface : $\theta_c = i_\ell$.

**III.B — Réfraction sismique.** Marche des rayons dans une couche sur un demi-espace plus rapide ($c_2 > c_1$) : trois trajets (D direct, R réfléchi, H réfracté de tête). **Rappel de cours** : l'onde de tête naît à l'incidence limite, longe l'interface à la vitesse $c_2$, et n'existe qu'au-delà de la distance critique.

### Q28
> [!INDICATION]
> Onde directe le long de la surface : distance $x$, célérité $c_1$.

#### Solution
$$\boxed{T_D(x) = \frac{x}{c_1}}$$

### Q29
> [!INDICATION]
> Trajet réfléchi symétrique : deux fois $\sqrt{h^2+(x/2)^2}$ à la vitesse $c_1$. Lire les valeurs en $x=0$ et la limite $x\to\infty$.

#### Solution
$$\boxed{T_R(x) = \frac{\sqrt{x^2+4h^2}}{c_1}}$$

$T_R(0) = \frac{2h}{c_1}$ ; pour $x\to\infty$, $T_R(x)\sim \frac{x}{c_1}$ (asymptote = onde directe).

### Q30
> [!INDICATION]
> À l'incidence limite, le rayon longe l'interface à $c_2$ : écrire le temps des deux branches inclinées (angle $i_\ell$) plus le segment horizontal restant, et simplifier avec $\sin i_\ell = c_1/c_2$. Condition d'existence sur $x$ ?

#### Solution
$$T_H(x) = \frac{x-2h\tan i_\ell}{c_2} + \frac{2h}{c_1\cos i_\ell}$$

$$\boxed{T_H(x) = \frac{x}{c_2} + \tau_1, \quad \tau_1 = \frac{2h\cos i_\ell}{c_1} = \frac{2h}{c_1}\sqrt{1-\frac{c_1^2}{c_2^2}}}$$

Condition : $x \ge 2h\tan i_\ell$ :

$$\boxed{x \ge \frac{2hc_1}{\sqrt{c_2^2-c_1^2}}}$$

### Q31
> [!INDICATION]
> Tracer les trois courbes (deux droites et une hyperbole). Où se coupent $T_D$ et $T_H$ ? Quelle est la forme de la courbe des premières arrivées ?

#### Solution
$T_D$ : droite de pente $1/c_1$ ; $T_H$ : droite de pente $1/c_2 < 1/c_1$, ordonnée à l'origine $\tau_1$ ; $T_R$ : hyperbole au-dessus. Crossover $T_H(x_d) = T_D(x_d)$ :

$$\boxed{x_d = \frac{\tau_1}{\frac{1}{c_1}-\frac{1}{c_2}} = 2h\sqrt{\frac{c_2+c_1}{c_2-c_1}}}$$

Au-delà de $x_d$, l'onde H arrive la première. La courbe des premiers temps d'arrivée est une **courbe brisée** à deux segments (D puis H) ; l'onde réfléchie n'y participe jamais.

### Q32
> [!INDICATION]
> Sur le sismogramme (figure 11, image non OCR-isée), les premières arrivées forment deux segments de droite : inverses des pentes = $c_1$, $c_2$ ; ordonnée à l'origine = $\tau_1$ ; intersection = $x_d$. En déduire $h$ et vérifier la cohérence avec $x_d$. Qu'est-ce qui limite la portée en profondeur ?

#### Solution
Méthode : $c_1 = 1/\text{pente}_1$, $c_2 = 1/\text{pente}_2$, puis :

$$h = \frac{\tau_1 c_1}{2\cos i_\ell} = \frac{\tau_1 c_1}{2\sqrt{1-(c_1/c_2)^2}}, \qquad x_d = 2h\sqrt{\frac{c_2+c_1}{c_2-c_1}}$$

résultats conformes à Q31 (deux couches). **Les valeurs numériques se lisent sur la figure 11 (image non OCR-isée) et ne sont pas déductibles du texte seul.** Portée limitée en profondeur par l'atténuation géométrique ($\sim 1/r$), l'absorption intrinsèque, l'énergie finie de la source et le bruit ambiant.

### Q33
> [!INDICATION]
> Lister les trajets (direct, réfléchis, réfractés sur 1/2 et sur 2/3). Pour l'onde de tête sur 2/3, écrire Snell-Descartes sur les deux interfaces : $\sin\theta_1/c_1 = \sin i_\ell(2/3)/c_3$ avec $\sin i_\ell(2/3) = c_2/c_3$.

> [!INDICATION]
> Temps d'arrivée = segment horizontal à $c_3$ + deux temps de traversée oblique des couches 1 et 2. Tracer les trois droites et la courbe des premières arrivées.

#### Solution
$$\boxed{\sin\theta_1 = \frac{c_1}{c_3}, \quad \theta_1 = \arcsin\frac{c_1}{c_3}}$$

$$\boxed{T_{H,23}(x) = \frac{x}{c_3} + \frac{2h_1\cos\theta_1}{c_1} + \frac{2h_2\cos i_\ell(2/3)}{c_2}}$$

Graphique : droites de pentes $1/c_1 > 1/c_2 > 1/c_3$ plus hyperboles de réflexion ; premières arrivées = ligne brisée enveloppe (D, H12, H23). Elle donne les vitesses (inverses des pentes) et les épaisseurs (ordonnées à l'origine) : la structure en couches du sous-sol.

### Q34
> [!INDICATION]
> Si $c_2 < c_1$, que vaut $\sin i_\ell(1/2) = c_1/c_2$ ? Y a-t-il une onde de tête sur 1/2 ? Que deviennent les rayons dans la couche 2 (réflexion totale en 2/3) ?

#### Solution
$\sin i_\ell(1/2) = c_1/c_2 > 1$ : **pas d'incidence limite** à l'interface 1/2, donc pas d'onde de tête sur 1/2. Les rayons transmis dans la couche 2 sont rabattus vers la normale et subissent une réflexion totale à l'interface 2/3 : la couche 2 piège l'énergie (guide d'onde). Il reste l'onde directe, les réflexions, et éventuellement l'onde de tête sur 2/3 ($\sin\theta_1 = c_1/c_3 < 1$) mais affaiblie. **Limites principales** : vitesses croissantes exigées avec la profondeur ; couche de basse vitesse « aveugle » ; zones d'ombre dans le sismogramme.

#### Compléments de cours — Partie III

**Snell-Descartes pour les ondes sismiques.** À une interface plane entre deux solides, la continuité de la phase impose $k_{ix}=k_{rx}=k_{tx}=k_x$ (loi de la réflexion $r=i_1$ ; loi de la réfraction $\sin i_1/c_{p1} = \sin i_2/c_{p2}$). Si $c_{p1}<c_{p2}$, angle limite $\sin i_\ell = c_{p1}/c_{p2}$ ; au-delà, $k_{tz}=j/\delta$ et l'onde transmise est évanescente ($e^{-z/\delta}$), se propageant parallèlement à l'interface à $v_\varphi = c_{p1}/\sin i_1$ — d'où le cône de Mach $\sin\theta_c = c_{p1}/c_{p2}$. **Réfraction sismique** (couche $h$ de vitesse $c_1$ sur demi-espace $c_2>c_1$) : $T_D = x/c_1$ ; $T_R = \sqrt{x^2+4h^2}/c_1$ ; $T_H = x/c_2 + 2h\cos i_\ell/c_1$ (existe pour $x \ge 2h\tan i_\ell$) ; crossover $x_d = 2h\sqrt{(c_2+c_1)/(c_2-c_1)}$ ; premières arrivées = ligne brisée D puis H. La pente des segments donne les vitesses, l'ordonnée à l'origine donne les épaisseurs. Multicouche : onde de tête sur l'interface $i/i+1$ si $\sin\theta_1 = c_1/c_{i+1} \le 1$. **Piège** : une couche de basse vitesse ($c_2<c_1$) ne produit aucune onde de tête à son toit et aveugle la méthode.

## Partie IV — Détection des ondes sismiques : principe du géophone

**IV.A — Sismomètre mécanique.** Oscillateur (masse $m$, ressort $k$, amortissement visqueux $\alpha$) dont le bâti est excité par $x(t)$. **Rappel de cours** : en régime sinusoïdal forcé, $H(\omega) = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$ ; comportement passe-haut pour le déplacement relatif : accéléromètre à basse fréquence, capteur de déplacement à haute fréquence.

### Q35
> [!INDICATION]
> Équilibre de la masse suspendue : poids $mg$ et tension du ressort $-k(z-\ell_0)$.

#### Solution
$$mg - k(z_{eq}-\ell_0) = 0$$

$$\boxed{z_{eq} = \ell_0 + \frac{mg}{k}}$$

### Q36
> [!INDICATION]
> Position absolue de la masse : $z_m = x + z$ ; écrire le PFD dans le référentiel terrestre (galiléen) avec le frottement $-\alpha\dot z$ ; utiliser $mg = k(z_{eq}-\ell_0)$.

#### Solution
$$m(\ddot{x}+\ddot{z}) = mg - k(z+ z_{eq} - \ell_0) - \alpha\dot{z}$$

$$\boxed{m\ddot{z} + \alpha\dot{z} + kz = -m\ddot{x}}$$

Le terme $-m\ddot{x}$ est la force d'inertie d'entraînement.

### Q37
> [!INDICATION]
> Passer en complexe : $(-m\omega^2+j\alpha\omega+k)Z = m\omega^2X$ ; mettre sous forme canonique avec $\omega_0$ et $Q$. Allures de Bode : limites $\omega\ll\omega_0$ et $\omega\gg\omega_0$. À quelle grandeur $z$ est-il proportionnel dans chaque régime ?

#### Solution
$$\boxed{H_{dm} = \frac{Z}{X} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2 + j(\omega/\omega_0)/Q}}$$

Bode ($Q=1/\sqrt{2}$) : $|H_{dm}|\approx(\omega/\omega_0)^2$ à BF (+40 dB/déc), maximum $\sqrt{2}$ à $\omega_0$, $|H_{dm}|\to 1$ à HF. Régimes : BF $z\propto\ddot{x}$ (**accéléromètre**) ; autour de $\omega_0$ $z\propto\dot{x}$ (vitesse) ; HF $z\propto x$ (capteur de **déplacement**).

### Q38
> [!INDICATION]
> À très basse fréquence, quel terme domine dans l'équation ? Exprimer $\ddot{x}_{min}$ à partir de la résolution $\Delta z$. Comment faire pour la minimiser ?

#### Solution
$kz \approx -m\ddot{x}$, donc $z \approx -\ddot{x}/\omega_0^2$ :

$$\boxed{|\ddot{x}|_{min} = \omega_0^2\Delta z = \frac{k}{m}\Delta z}$$

Optimisation : diminuer $\omega_0$ (raideur $k$ faible, masse $m$ grande).

**IV.B — Géophone (rail de Laplace).** La barre mobile dans l'entrefer crée une f.e.m. d'induction et subit une force de Laplace : c'est un couplage électromécanique qui ajoute un amortissement. **Rappel de cours** : loi de Faraday ($e = \ell B_0\dot z = \sigma\dot z$), force de Laplace ($F = \sigma i$), loi d'Ohm.

### Q39
> [!INDICATION]
> Le mouvement de la barre dans $\vec{B_0}$ change le flux à travers le circuit : quelle loi donne la f.e.m. ? Pourquoi un courant apparaît-il ?

#### Solution
Loi de **Faraday** : $e = -d\Phi/dt = \ell B_0\dot z = \sigma\dot z$, d'où $i = e/R$. La force de Laplace résultante s'oppose au mouvement (loi de Lenz).

### Q40
> [!INDICATION]
> Écrire l'équation mécanique (force de Laplace $-\sigma i$) et l'équation électrique $e = \sigma\dot z = Ri$ ; éliminer $i$. Quel amortissement supplémentaire apparaît ?

#### Solution
$$m\ddot{z} + \alpha\dot{z} + kz + \sigma i = -m\ddot{x}, \qquad e = \sigma\dot{z} = Ri$$

$$\boxed{m\ddot{z} + \alpha'\dot{z} + kz = -m\ddot{x}, \quad \alpha' = \alpha + \frac{\sigma^2}{R}}$$

Amortissement visqueux électromagnétique ajouté : $\sigma^2/R$.

### Q41
> [!INDICATION]
> $Q' = m\omega_0/\alpha'$ ; pour le régime critique $\alpha' = m\omega_0$ : quelle valeur de $R$ ? Pourquoi ce régime est-il souhaitable ?

#### Solution
$$\boxed{Q' = \frac{m\omega_0}{\alpha + \sigma^2/R}}$$

Protocole : régler $R$ tel que $R = \frac{\sigma^2}{m\omega_0-\alpha}$. Le régime critique ($Q'=1$) est le retour le plus rapide sans dépassement ni oscillation : mesure fidèle des transitoires.

### Q42
> [!INDICATION]
> $U = Ri = e = \sigma\dot{z}$ donc $E = \sigma j\omega Z$ ; multiplier $H_{dm}$ par $\sigma j\omega$. Limite haute fréquence : que mesure-t-on ? Quelles limites d'utilisation ?

#### Solution
$$\boxed{H_{de} = \frac{E}{X} = \sigma j\omega H_{dm} = \frac{\sigma\omega_0\,j(\omega/\omega_0)^3}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q'}}$$

À HF ($\omega\gg\omega_0$) : $U \approx \sigma\dot{x}$ — le géophone mesure la **vitesse** (capteur de vitesse). Limites : passe-haut ($|H_{de}|\propto\omega^3$ à BF), utilisable seulement au-dessus de $\omega_0$.

**IV.C — Asservissement en force.** On ajoute un second rail qui impose un courant $I = -H(j\omega)E$ : la force de Laplace $\sigma I$ rétroagit sur la barre. **Rappel de cours** : schéma-bloc, $H_{BF} = H_{BO}/(1+H_{BO})$ ; un gain pur ajoute de l'amortissement, un intégrateur ajoute de la raideur.

### Q43
> [!INDICATION]
> Ajouter la force de Laplace du second rail $\sigma I$ au membre de droite de l'équation mécanique.

#### Solution
$$\boxed{m\ddot{z} + \alpha'\dot{z} + kz = -m\ddot{x} + \sigma I}$$

### Q44
> [!INDICATION]
> À partir des équations $D(j\omega)Z = -m(j\omega)^2X + \sigma I$, $E = \sigma j\omega Z$, $I = -H(j\omega)E$, compléter la boucle : quels blocs relient $X$ au sommateur, le sommateur à $Z$, $Z$ à $E$, $E$ à $I$, et $I$ à la force de retour ?

#### Solution
(figure 17, image non OCR-isée — schéma complété en texte)

```text
X --[ -m(jω)² ]--> ( + ) --[ 1/( m(jω)² + α' jω + k ) ]--> Z --[ σ jω ]--> E --[ -H(jω) ]--> I --[ σ ]--> (retour au +)
```

### Q45
> [!INDICATION]
> En boucle fermée, remplacer $I$ par $-H(j\omega)\sigma j\omega Z$ dans l'équation mécanique et isoler $Z/X$.

#### Solution
$$(k - m\omega^2 + j\alpha'\omega)Z = m\omega^2 X - \sigma^2 j\omega H(j\omega)Z$$

$$\boxed{H_d = \frac{Z}{X} = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2 j\omega H(j\omega)}}$$

### Q46
> [!INDICATION]
> Si $H = g_1$ (gain pur), le terme de retour $\sigma^2 j\omega g_1$ s'ajoute à quel coefficient existant ?

#### Solution
$$\alpha_{eff} = \alpha' + g_1\sigma^2$$

La pulsation propre est inchangée, le facteur de qualité **diminue** : amortissement électromagnétique renforcé, résonance plus basse et plus amortie.

### Q47
> [!INDICATION]
> Si $H = g_2/(j\omega)$, le terme de retour $\sigma^2 j\omega H = g_2\sigma^2$ est constant : il s'ajoute à quelle grandeur ? En déduire $\omega_0'$. Exprimer la force $F = \sigma I = -g_2\sigma^2 Z$ et sa limite basse fréquence ; comparer à la force d'inertie. Que mesure-t-on si l'on relève $u = rI$ ?

#### Solution
$$\boxed{\omega_0'^2 = \omega_0^2 + \frac{g_2\sigma^2}{m}}$$

Le correcteur intégral **augmente la pulsation propre** (rétroaction en force de rappel) : il contrôle la fréquence propre et maintient la barre quasi immobile. $H_d = \frac{m\omega^2}{k+g_2\sigma^2-m\omega^2+j\alpha'\omega}$ ; force $F = \sigma I = -g_2\sigma^2H_dX$, et à basse fréquence :

$$f \approx \frac{g_2\sigma^2}{k+g_2\sigma^2}m\ddot{x} \xrightarrow[g_2\sigma^2\gg k]{} m\ddot{x}$$

La force de réaction compense alors la force d'inertie d'entraînement ($-m\ddot{x}$) : c'est l'utilité de la correction. Avec $u = rI$ et $I = F/\sigma \propto \ddot{x}$ : on obtient un **accéléromètre**.

### Q48
> [!INDICATION]
> Pour agir sur $\omega_0'$ (raideur) et sur $Q'$ (amortissement), quelles composantes faut-il à $H(j\omega)$ ? Exprimer $g_1$ et $g_2$ pour un $\omega_0'$ visé et le régime critique.

#### Solution
$$\boxed{H(j\omega) = g_1 + \frac{g_2}{j\omega}}$$

Réglage : $g_2 = \frac{m(\omega_0'^2-\omega_0^2)}{\sigma^2}$ fixe $\omega_0'$ ; $g_1 = \frac{m\omega_0'-\alpha'}{\sigma^2}$ amène $Q'=1$ (régime critique) avec compensation de la force d'inertie.

### Q49
> [!INDICATION]
> Avec $H = g_1 + g_2/(j\omega) + g_3/(j\omega)^2$, développer le dénominateur de $H_v = H_d/(j\omega)$ : le terme constant donne $\omega_{02}$, le terme en $\omega^2$ donne $\omega_{01}$, le terme en $j\omega$ donne $Q'$. Tracer Bode asymptotique pour $\omega_{02}\gg\omega_{01}$ ; quelle est la nature du capteur sur le palier ?

#### Solution
$$\boxed{\omega_{02}^2 = \frac{\sigma^2 g_3}{m}}$$

$$H_v = \frac{\omega^2/\omega_{02}^2}{1-\frac{\omega^2}{\omega_{01}^2}+j\frac{\omega(\omega_0'^2-\omega^2)}{\omega_{02}^2}}, \quad \omega_0'^2 = \omega_0^2+\frac{\sigma^2 g_2}{m}$$

$$\boxed{\frac{1}{\omega_{01}^2} = \frac{\omega_0}{Q\omega_{02}^2}+\frac{g_1}{g_3}}$$

$$\boxed{\frac{1}{Q'} = \frac{\omega_0^2+\frac{g_2}{g_3}\omega_{02}^2}{\omega_{01}\omega_{02}}}$$

Bode ($\omega_{02}\gg\omega_{01}$) : $+40$ dB/déc à BF ($|H_v|\approx\omega^2/\omega_{02}^2$), **palier** $\approx\omega_{01}^2/\omega_{02}^2$ pour $\omega_{01}<\omega<\omega_{02}$, $-20$ dB/déc au-delà ($|H_v|\approx1/\omega$) : **passe-bande**. Sur le palier, $Z/(j\omega X)\approx$ constante donc $z\propto\dot{x}$ : **capteur de vitesse large bande** (sismomètre large bande).

> [!METHODE]
> Rétroaction électromagnétique : un gain pur $g_1$ dans $H(j\omega)$ ajoute un frottement $g_1\sigma^2$ (baisse $Q$) ; un intégrateur $g_2/(j\omega)$ ajoute une raideur $g_2\sigma^2$ (monte $\omega_0$) et compense la force d'inertie à basse fréquence ; un double intégrateur $g_3/(j\omega)^2$ ajoute le terme $\omega_{02}^2 = \sigma^2g_3/m$ qui ouvre la bande passante vers le haut. La mesure du courant de retour $I$ donne directement un signal proportionnel à l'accélération.

#### Compléments de cours — Partie IV

**Sismomètre mécanique.** $m\ddot{z}+\alpha\dot{z}+kz = -m\ddot{x}$ (la secousse excite le bâti ; $z$ est le mouvement relatif). Fonction de transfert $H_{dm} = \frac{(\omega/\omega_0)^2}{1-(\omega/\omega_0)^2+j(\omega/\omega_0)/Q}$ : passe-haut — à BF $z\approx-\ddot{x}/\omega_0^2$ (accéléromètre, seuil $\omega_0^2\Delta z$, d'où $k$ faible et $m$ grand) ; à HF $z\approx x$ (capteur de déplacement). **Géophone (rail de Laplace)** : couplage $e = \sigma\dot z$, $F = -\sigma i$, $i = e/R$ → amortissement électromagnétique $\alpha' = \alpha+\sigma^2/R$, $Q' = m\omega_0/\alpha'$ ; en mesurant $U = Ri = \sigma\dot z$, on a à HF $U\approx\sigma\dot x$ : capteur de **vitesse**, passe-haut de fréquence propre $\omega_0$. **Asservissement en force** : second rail imposant $I = -H(j\omega)E$, force $\sigma I$ ; $H_d = \frac{m\omega^2}{k-m\omega^2+j\alpha'\omega+\sigma^2j\omega H(j\omega)}$. Gain pur $g_1$ → amortissement $g_1\sigma^2$ ; intégrateur $g_2/(j\omega)$ → raideur $g_2\sigma^2$, $\omega_0'^2 = \omega_0^2+g_2\sigma^2/m$, et à basse fréquence la force de retour compense la force d'inertie ($f\to m\ddot x$) : la barre reste immobile et le courant $I$ mesure l'accélération. Correcteur PID $H = g_1+g_2/(j\omega)+g_3/(j\omega)^2$ : $\omega_{02}^2 = \sigma^2g_3/m$, $\frac{1}{\omega_{01}^2} = \frac{\omega_0}{Q\omega_{02}^2}+\frac{g_1}{g_3}$, $\frac{1}{Q'} = \frac{\omega_0^2+(g_2/g_3)\omega_{02}^2}{\omega_{01}\omega_{02}}$ ; $H_v = Z/(j\omega X)$ est **passe-bande** (+40 dB/déc, palier, −20 dB/déc) : capteur de vitesse large bande pour $\omega_{01}<\omega<\omega_{02}$ (sismomètres large bande type Wielandt-Streckeisen du réseau GEOSCOPE).

## Bilan

**Méthodes à retenir** :

- Barre élastique : loi de Hooke locale $\sigma = E u_x$, PFD sur une tranche → équation de d'Alembert, $c_p = \sqrt{E/\rho}$ (Q1–Q5) ; bilan d'énergie local $e = \frac{\rho}{2}u_t^2+\frac{E}{2}u_x^2$, vecteur de Poynting $S_x = -E u_x u_t$ (Q8).
- Couche cisaillée : terme source $\frac{\tau_c-\tau_f}{h}$ dans le PFD, $A = 1/(Eh)$ (Q9–Q10) ; adimensionnement, limite quasi-statique si $\ell/T\ll c_p$, $K = \frac{\tau_0\ell^2}{u_0Eh} = \frac{F_{\text{cis}}}{F_{\text{élastique}}}$ (Q12–Q13) ; Coulomb $\tau_f = \tau_r$ en glissement, $\tau_f = \tau_c$ sinon (Q14–Q15) ; fracture quasi-statique : profil parabolique, $E_e$, $W_{cis} = 2E_e$, $G = \frac{(\tau_c-\tau_r)^2\ell_g^2}{2Eh}$ instable, $G_c$, $L_c$, $\tau_{c\,lim}$ (Q16–Q23).
- Optique des ondes sismiques : $k_x$ commun, $\frac{\sin i_1}{c_{p1}} = \frac{\sin i_2}{c_{p2}}$, angle limite $\sin i_\ell = c_{p1}/c_{p2}$, onde évanescente $e^{-z/\delta}$ à $v_\varphi = c_{p1}/\sin i_1$, cône de Mach $\sin\theta_c = c_{p1}/c_{p2}$ (Q24–Q27) ; ondes D/R/H, $T_D$, $T_R$, $T_H = x/c_2+\tau_1$, $x_d = 2h\sqrt{(c_2+c_1)/(c_2-c_1)}$, premières arrivées en ligne brisée, lecture des vitesses et épaisseurs sur le sismogramme (Q28–Q33) ; couche de basse vitesse = aveugle (Q34).
- Détection : oscillateur excité par le bâti, $H_{dm}$ passe-haut, accéléromètre à BF / déplacement à HF (Q35–Q38) ; géophone = amortissement électromagnétique $\sigma^2/R$, capteur de vitesse à HF (Q39–Q42) ; asservissement en force : gain pur → $Q$, intégrateur → $\omega_0'$, compensation de la force d'inertie à BF, accéléromètre par la mesure de $I$ (Q43–Q48) ; PID large bande : $\omega_{02}^2 = \sigma^2g_3/m$, $\omega_{01}$, $Q'$, capteur de vitesse passe-bande pour $\omega_{01}<\omega<\omega_{02}$ (Q49).

**Pré-requis à revoir** : loi de Hooke et équation des ondes, PFD sur un volume élémentaire et analyse dimensionnelle, frottement de Coulomb et bilans énergétiques, lois de Descartes et ondes évanescentes, oscillateur harmonique amorti en régime sinusoïdal forcé et diagramme de Bode, induction électromagnétique et force de Laplace, asservissements (schéma-bloc, boucle fermée, correcteurs P et I).

**Questions classiques transposables** : Q5–Q6 (célérité d'onde dans un solide), Q8 (bilan d'énergie + Poynting), Q10 (terme source d'un cisaillement), Q20–Q22 (taux de restitution d'énergie d'une fissure), Q25–Q26 (angle limite et onde évanescente), Q30–Q31 (ondes de tête et crossover en réfraction sismique), Q37 (fonction de transfert d'un sismomètre), Q41–Q42 (géophone : amortissement électromagnétique, capteur de vitesse), Q47–Q49 (rétroaction en force, correcteur PI/PID).

**Limites** : les figures 11 (sismogramme du Connecticut) et 17 (schéma-bloc de l'asservissement) sont des images non OCR-isées ; Q32 et Q44 ont été traitées par la méthode et les relations déductibles du texte, sans inventer de valeurs de figure — la revue détaille ces limites.
