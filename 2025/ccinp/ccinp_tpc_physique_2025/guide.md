# CCINP TPC — Physique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un problème en trois parties sur la mesure des vitesses d’écoulement. **Partie I** : fluide parfait en canal — conservation des débits et Bernoulli, régimes torrentiel/fluvial. **Partie II** : écoulement visqueux laminaire, profil parabolique, débit $D_v=\frac23 V_s Lh$ et méthode de mesure « à un point » ($V_{60}=0{,}84V_s$). **Partie III** : vélocimétrie acoustique (effet Doppler, $\Delta f\approx2f_i v/c_e$, filtrage passe-bas) puis optique (trous d’Young, $i=\lambda_0 f_2'/a$, expérience de Fizeau, interféromètre de Michelson, ondes EM et interfrange $i=\lambda_0/(2\sin\alpha)$). Questions abordables : Q1–Q4, Q17, Q22–Q23, Q33–Q34, Q52–Q53. Gestion du temps : environ 1 h 20 par grande partie.

---

# LES ÉCOULEMENTS

## Partie I — Fluide non visqueux

### Q1

> [!INDICATION]
> Définitions du cours : masse volumique uniforme, constante, champ de vitesse indépendant du temps.

#### Solution

Homogène : $\rho$ uniforme. Incompressible : $\rho$ constante. Stationnaire : $\partial\vec v/\partial t=\vec0$ en tout point.

### Q2

> [!INDICATION]
> Un débit massique est une masse par unité de temps.

#### Solution

$D_{m,e}=\delta m_e/\mathrm dt$, $D_{m,s}=\delta m_s/\mathrm dt$.

### Q3

> [!INDICATION]
> Écrire la masse du système fermé à $t$ et à $t+\mathrm dt$ ; la partie commune varie de $\delta m_e-\delta m_s$.

#### Solution

$m(t+\mathrm dt)-m(t)=\delta m_e-\delta m_s$, d’où $\mathrm dm/\mathrm dt=D_{m,e}-D_{m,s}$.

### Q4

> [!INDICATION]
> En stationnaire, $\mathrm dm/\mathrm dt=0$ ; utiliser l’incompressibilité pour passer au débit volumique.

#### Solution

$D_{m,e}=D_{m,s}$, donc $D_v=S_ev_e=S_sv_s$.

### Q5

> [!INDICATION]
> Chaque terme de Bernoulli est une énergie par unité de masse.

#### Solution

(a) énergie de pression, (b) énergie cinétique, (c) énergie potentielle de pesanteur (par unité de masse).

### Q6

> [!INDICATION]
> À la surface libre, $P_1=P_2=P_0$ ; regrouper les termes.

#### Solution

$h+v^2/(2g)=H$ constante.

### Q7

> [!INDICATION]
> Isoler $v$ dans $H=h+v^2/(2g)$.

#### Solution

$v(x)=\sqrt{2g(H-h(x))}$.

### Q8

> [!INDICATION]
> Débit volumique = section × vitesse.

#### Solution

$D_v=Lh(x)v(x)=Lh(x)\sqrt{2g(H-h(x))}$.

### Q9

> [!INDICATION]
> Étudier $h\mapsto h\sqrt{H-h}$ sur $[0;H]$ ; maximum où la dérivée s’annule.

#### Solution

Nulle en $h=0$ et $h=H$, maximale en $h=2H/3$. Courbe en cloche asymétrique.

### Q10

> [!INDICATION]
> Deux intersections de la courbe avec une horizontale ; comparer $v$ et $\sqrt{gh}$ (nombre de Froude).

#### Solution

$h<2H/3$ : $v>\sqrt{gh}$, $\mathrm{Fr}>1$ : régime **torrentiel**. $h>2H/3$ : $v<\sqrt{gh}$, $\mathrm{Fr}<1$ : régime **fluvial**.

## Partie II — Fluide visqueux

### Q11

> [!INDICATION]
> Condition d’adhérence au lit.

#### Solution

$v(0)=0$ donne $A_3=0$.

### Q12

> [!INDICATION]
> En $z=h$, contact avec l’air non visqueux : la contrainte visqueuse s’annule, donc $\mathrm dv/\mathrm dz=0$.

#### Solution

$2A_1h+A_2=0$, soit $A_2=-2hA_1$.

### Q13

> [!INDICATION]
> Exprimer $A_1$ avec $v(h)=V_s$.

#### Solution

$v(z)=V_s\dfrac{z}{h}\bigl(2-\dfrac{z}{h}\bigr)$.

### Q14

> [!INDICATION]
> Intégrer le profil sur la hauteur, multiplier par la largeur $L$.

#### Solution

$D_v=L\int_0^hv(z)\mathrm dz=\dfrac23 V_sLh$.

### Q15

> [!INDICATION]
> $V_m=D_v/(\text{section mouillée})=D_v/(Lh)$.

#### Solution

$V_m=\dfrac23V_s$.

### Q16

> [!INDICATION]
> Évaluer le profil en $z=0{,}6h$ ; comparer à $V_m$.

#### Solution

$V_{60}=0{,}84V_s=1{,}26V_m$ : la méthode à un point surestime $V_m$ d’environ 25 %, elle n’est valable qu’en ordre de grandeur.

## Partie III — Mesure de la vitesse

### Q17

> [!INDICATION]
> Relation de la statique des fluides : $P=P_0+\rho gd$.

#### Solution

$d=(P-P_0)/(\rho g)$.

### Q18

> [!INDICATION]
> Grandeur de l’onde acoustique dépendant de la température.

#### Solution

La célérité $c_e$ des ultrasons dans l’eau.

### Q19

> [!INDICATION]
> L’effet Doppler dépend de la vitesse relative sonde/particule.

#### Solution

Un mouvement de la perche ajoute une vitesse propre et fausse la mesure de la vitesse du fluide.

### Q20

> [!INDICATION]
> Développer $\Delta f=f_i[1-\frac{1-v/c_e}{1+v/c_e}]$ avec $v\ll c_e$.

#### Solution

$\Delta f\approx2f_iv/c_e$.

### Q21

> [!INDICATION]
> Signe de $f_r-f_i$ selon le sens du mouvement.

#### Solution

Le signe de $\Delta f$ donne le sens de déplacement de la particule (rapprochement/éloignement).

### Q22

> [!INDICATION]
> Écrire les signaux sinusoïdaux avec amplitudes et phases.

#### Solution

$u_i=U_{mi}\cos(2\pi f_it+\varphi_i)$, $u_r=U_{mr}\cos(2\pi f_rt+\varphi_r)$.

### Q23

> [!INDICATION]
> Linéariser le produit avec $\cos a\cos b=\frac12[\cos(a+b)+\cos(a-b)]$.

#### Solution

$u_m=\frac{KU_{mi}U_{mr}}{2}[\cos(2\pi(f_i+f_r)t+\ldots)+\cos(2\pi(f_i-f_r)t+\ldots)]$ ; $f_1=\Delta f$, $f_2=f_i+f_r\approx2f_i$.

### Q24

> [!INDICATION]
> Deux raies d’amplitudes égales aux fréquences $f_1$ et $f_2$.

#### Solution

Raies à $\Delta f$ (quelques dizaines de kHz) et à $\approx20\ \text{MHz}$, même amplitude $\frac{KU_{mi}U_{mr}}{2}$.

### Q25

> [!INDICATION]
> On veut garder $\Delta f$ (basse fréquence) et éliminer $\approx2f_i$.

#### Solution

Filtre **passe-bas A** ($H_A=1/(1+jf/f_c)$), avec $f_c$ entre $\Delta f_{\max}$ et $2f_i$.

### Q26

> [!INDICATION]
> $\Delta f=2f_iv/c_e$ avec $v\in[10^{-3};5]\ \text{m·s}^{-1}$, $f_i=10\ \text{MHz}$, $c_e=1{,}5\cdot10^3\ \text{m·s}^{-1}$.

#### Solution

$\Delta f\in[13\ \text{Hz};67\ \text{kHz}]$ ; on prend $f_c=100\ \text{kHz}$.

### Q27

> [!INDICATION]
> Réaliser le passe-bas avec $R$ série et $C$ parallèle : $f_c=1/(2\pi RC)$.

#### Solution

Montage RC passe-bas ; par exemple $R=1\ \text{k}\Omega$, $C=1{,}5\ \text{nF}$ ($f_c\approx106\ \text{kHz}$).

### Q28

> [!INDICATION]
> Chaque trou diffracte dans un cône de demi-angle $\theta$ ; $L_2$ fait converger vers son foyer image.

#### Solution

Les rayons (1)–(4) traversent les trous, émergent dans le cône de demi-angle $\theta$, et ceux qui atteignent l’écran convergent vers $F_2'$ (dans la limite de l’ouverture de $L_2$).

### Q29

> [!INDICATION]
> Géométrie du cône de diffraction ; conditions de Gauss : $\tan\theta\approx\theta$.

#### Solution

$\ell=2f_2'\tan\theta\approx2f_2'\theta$ en conditions de Gauss (petits angles).

### Q30

> [!INDICATION]
> Instrument transformant un faisceau issu du foyer en faisceau parallèle.

#### Solution

La **lunette autocollimatrice** (collimateur).

### Q31

> [!INDICATION]
> S au foyer objet de $L_1$ : faisceau parallèle en sortie ; tracer les deux chemins via $S_1$ et $S_2$ jusqu’à M.

#### Solution

Rayons $S\to L_1\to S_1\to L_2\to M$ et $S\to L_1\to S_2\to L_2\to M$.

### Q32

> [!INDICATION]
> Surfaces d’onde sphériques centrées sur les sources (ponctuelles), planes dans les faisceaux parallèles.

#### Solution

Sphères centrées sur S, plans entre $L_1$ et les trous, sphères centrées sur $S_1$ et $S_2$, puis convergence vers $F_2'$. **Théorème de Malus**.

### Q33

> [!INDICATION]
> En montage à l’infini, $\delta(M)=a\sin\theta_M\approx a x/f_2'$.

#### Solution

$p(M)=\dfrac{ax}{\lambda_0 f_2'}$.

### Q34

> [!INDICATION]
> Distance entre deux franges brillantes consécutives : $\Delta p=1$.

#### Solution

$i=\dfrac{\lambda_0 f_2'}{a}$.

### Q35

> [!INDICATION]
> $\theta\approx\lambda_0/(2r)$ ; nombre de franges = largeur du champ / interfrange.

#### Solution

$\theta\approx3{,}2\cdot10^{-2}$ rad, $\ell\approx3{,}2$ cm, $i=6{,}32$ mm, donc $N=\ell/i\approx5$ franges : mesure peu précise.

### Q36

> [!INDICATION]
> La bille doit être ponctuelle devant la figure d’interférences.

#### Solution

$R\ll i$.

### Q37

> [!INDICATION]
> Mouvement rectiligne uniforme.

#### Solution

$x_B(t)=x_0+vt$.

### Q38

> [!INDICATION]
> Formule de Fresnel $I(B)=\frac{I_{\max}}{2}[1+\cos(2\pi x_B/i)]$ ; remplacer $x_B$.

#### Solution

$I'=\frac{I_{\max}}{2}[1+\cos(2\pi ft+\varphi)]$ avec $f=v/i$.

### Q39

> [!INDICATION]
> $i=\lambda_0 f_2'/a$ puis $v=f i$ ; lire la période sur l’oscillogramme.

#### Solution

$i=6{,}32\ \text{mm}$ ; pour $f\approx400\ \text{Hz}$, $v\approx2{,}5\ \text{m·s}^{-1}$.

### Q40

> [!INDICATION]
> Algorithme de tirage aléatoire répété ; incertitudes-types $u=\Delta/\sqrt3$.

#### Solution

Méthode de **Monte-Carlo** ; $u(f_2')=\Delta f_2'/\sqrt3$, $u(a)=\Delta a/\sqrt3$, $u(f)=\Delta f/\sqrt3$.

### Q41

> [!INDICATION]
> Propagation des incertitudes sur $v=f\lambda_0 f_2'/a$ ($\lambda_0$ exacte).

#### Solution

$\frac{u(v)}{v}=\sqrt{(u(f)/f)^2+(u(f_2')/f_2')^2+(u(a)/a)^2}$ ; $v\pm u(v)$, dispersion dominée par $u(f)$.

### Q42

> [!INDICATION]
> Développer $1/v_1$ et $1/v_2$ au premier ordre en $v/c$.

#### Solution

$\Delta t=t_1-t_2\approx-\dfrac{2vd}{c^2}(n^2-1)$.

### Q43

> [!INDICATION]
> Chemin optique = $c\times$ temps de parcours.

#### Solution

$\delta(F_2')=c\Delta t=-\dfrac{2vd}{c}(n^2-1)$.

### Q44

> [!INDICATION]
> $p=\delta/\lambda_0$ ; à l’arrêt $\delta=0$.

#### Solution

$p_{\text{mobile}}-p_{\text{immobile}}=\dfrac{2vd(n^2-1)}{\lambda_0 c}$.

### Q45

> [!INDICATION]
> Le décalage total (aller + retour) vaut 1/4 de frange.

#### Solution

$v=\dfrac{\lambda_0 c}{16d(n^2-1)}=\dfrac{540\cdot10^{-9}\times3\cdot10^8}{16\times1{,}5\times0{,}75}=9\ \text{m·s}^{-1}$, cohérent avec la mesure par bille.

### Q46

> [!INDICATION]
> Quels réglages pour déplacer/incliner chaque élément ?

#### Solution

Séparatrice : translation + rotation ; $M_1$, $M_2$ : translation + rotation.

### Q47

> [!INDICATION]
> Source ponctuelle = cohérence spatiale totale : franges non localisées.

#### Solution

Pas besoin de lentille : observation directe sur l’écran.

### Q48

> [!INDICATION]
> Lame d’air : franges d’égale inclinaison ; coin d’air : franges d’égale épaisseur.

#### Solution

Lame d’air (source étendue) : franges à l’infini. Coin d’air en incidence normale : franges localisées sur les miroirs (au voisinage du coin).

### Q49

> [!INDICATION]
> Cercles = égale inclinaison ; droites = égale épaisseur.

#### Solution

Image A : lame d’air. Image B : coin d’air.

### Q50

> [!INDICATION]
> 45° à partir du contact = miroirs non parallèles.

#### Solution

Configuration **coin d’air**.

### Q51

> [!INDICATION]
> Images de S par chaque bras ; équivalence trous d’Young.

#### Solution

$S_1$ et $S_2$ images de S ; équivalent à deux trous d’Young espacés de $a=S_1S_2$.

### Q52

> [!INDICATION]
> $\omega=ck_0$ ; décomposer chaque $\vec k$ selon $\alpha$.

#### Solution

$\vec k_1=k_0(\sin\alpha\,\vec e_x+\cos\alpha\,\vec e_z)$, $\vec k_2=k_0(-\sin\alpha\,\vec e_x+\cos\alpha\,\vec e_z)$.

### Q53

> [!INDICATION]
> Lire la phase et la polarisation sur les expressions.

#### Solution

Ondes planes, progressives, harmoniques, polarisées rectilignement selon $\vec e_y$.

### Q54

> [!INDICATION]
> Somme des deux exponentielles (formule d’Euler).

#### Solution

$\vec E=2E_m\cos(k_0x\sin\alpha)e^{j(\omega t-k_0z\cos\alpha)}\vec e_y$ : amplitude dépend de $x$, l’onde résultante n’est pas plane.

### Q55

> [!INDICATION]
> Maxwell-Faraday en complexe : $\vec B=\vec k\times\vec E/\omega$.

#### Solution

$\vec B=-\frac{2E_m}{c}(\cos\alpha\cos(k_0x\sin\alpha)\vec e_x+j\sin\alpha\sin(k_0x\sin\alpha)\vec e_z)e^{j(\omega t-k_0z\cos\alpha)}$.

### Q56

> [!INDICATION]
> $\overrightarrow{\Pi}=\frac12\mathrm{Re}(\vec E\times\vec B^*/\mu_0)$ ; le terme en $\vec e_x$ est imaginaire.

#### Solution

$\overrightarrow{\Pi}=\dfrac{2E_m^2}{\mu_0 c}\cos\alpha\cos^2(k_0x\sin\alpha)\vec e_z$.

### Q57

> [!INDICATION]
> $I=|\overrightarrow\Pi|$ et $\cos^2u=(1+\cos2u)/2$.

#### Solution

$I(M)=\frac{I_{\max}}{2}[1+\cos(2\pi x/i)]$ avec $i=\dfrac{\lambda_0}{2\sin\alpha}$.

### Q58

> [!INDICATION]
> Effet Doppler sur la particule réfléchissante : $f=2v_x\sin\alpha/\lambda_0$.

#### Solution

$v_x=\dfrac{f\lambda_0}{2\sin\alpha}$.

### Q59

> [!INDICATION]
> Tourner le dispositif de 90° pour mesurer l’autre composante.

#### Solution

Incliner $M_1$/$M_2$ dans le plan $yOz$ : on mesure $v_y$ par la même formule.

---

## Bilan

- **Fluide parfait** : conservation de $D_v$ et Bernoulli $H=h+v^2/(2g)$ ; deux régimes selon que $v$ dépasse $\sqrt{gh}$ (Froude).
- **Fluide visqueux** : profil parabolique $v(z)=V_s\frac{z}{h}(2-\frac{z}{h})$, $V_m=\frac23V_s$, $V_{60}=0{,}84V_s$.
- **Doppler acoustique** : $\Delta f\approx2f_iv/c_e$ ; filtrage passe-bas RC pour isoler $\Delta f$.
- **Optique** : trous d’Young $i=\lambda_0f_2'/a$ ; Fizeau $\Delta p=2vd(n^2-1)/(\lambda_0 c)$ ; Michelson = deux sources cohérentes ; interfrange de deux ondes inclinées $i=\lambda_0/(2\sin\alpha)$, vélocimétrie Doppler optique $v_x=f\lambda_0/(2\sin\alpha)$.
