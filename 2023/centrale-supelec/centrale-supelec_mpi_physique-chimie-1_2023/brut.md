# Centrale-Supélec MPI — Physique-chimie 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b2c4b0ddcfa958bef6184aab15631fc620c1a6ad#diff-1ecbd4db89d3b7d21416eb6b8699105efe0c6723d6e8022d22390d93831e4915) |

## Présentation du sujet

L’épreuve « Téléphonie mobile » dure 4 heures, calculatrice autorisée. Ses 55 questions se répartissent en trois parties indépendantes : blindage électromagnétique par l’aluminium (Q1 à Q23), échantillonnage et filtrage d’une dictée (Q24 à Q41), rayonnement d’une antenne et interférences à la réception (Q42 à Q55).

On utilise la convention temporelle $e^{i\omega t}$. Un tilde désigne un champ complexe ; le champ physique en est la partie réelle.

## Partie I — Protection des données bancaires par un conducteur

### I.A — Loi d’Ohm locale

### Q1
#### Solution

Dans le référentiel galiléen, les forces retenues sont la force électrique $-e\vec E$ et le frottement $-m\vec v/\tau$. La deuxième loi de Newton donne

$$\boxed{\frac{d\vec v}{dt}+\frac{\vec v}{\tau}=-\frac{e}{m}E_0\cos(\omega t)\vec e_x.}$$

### Q2
#### Solution

En régime forcé, on cherche $\tilde{\vec v}=\vec v_0 e^{i\omega t}$. La dérivation multiplie l’amplitude par $i\omega$, d’où

$$\left(i\omega+\frac1\tau\right)\vec v_0=-\frac{eE_0}{m}\vec e_x.$$

L’amplitude complexe est donc

$$\boxed{\vec v_0=-\frac{e\tau E_0}{m(1+i\omega\tau)}\vec e_x.}$$

### Q3
#### Solution

La densité de courant est le produit de la densité volumique de charge mobile $-n^*e$ par la vitesse d’ensemble. Ainsi,

$$\boxed{\tilde{\vec j}(t)=\frac{n^*e^2\tau}{m(1+i\omega\tau)}E_0e^{i\omega t}\vec e_x.}$$

### Q4
#### Solution

En identifiant le coefficient de $\tilde{\vec E}$ dans $\tilde{\vec j}=\gamma\tilde{\vec E}$, on obtient $\gamma=\gamma_0/(1+ig(\omega))$, avec

$$\boxed{\gamma_0=\frac{n^*e^2\tau}{m}}$$

et

$$\boxed{g(\omega)=\omega\tau.}$$

Pour $\omega=0$, la conductivité vaut bien $\gamma_0$.

### Q5
#### Solution

Négliger $i\omega\tau$ devant 1 impose $\omega\tau\ll1$. La fréquence caractéristique est

$$\boxed{f_{\mathrm{lim}}=\frac{1}{2\pi\tau}\simeq1{,}6\times10^{13}\ \mathrm{Hz}.}$$

La loi réelle $\vec j\simeq\gamma_0\vec E$ vaut pour **$f\ll f_{\mathrm{lim}}$** ; la limite n’est pas un seuil de précision abrupt.

### Q6
#### Solution

À $f=14\ \mathrm{MHz}$, le produit $2\pi f\tau$ vaut environ $8{,}8\times10^{-7}$. **Oui : le courant de conduction suit le champ et $\vec j\simeq\gamma_0\vec E$.**

### Q7
#### Solution

Avec les perméabilité et permittivité du sujet, l’équation de Maxwell-Ampère est

$$\nabla\times\vec B=\mu_0\left(\vec j+\varepsilon_0\frac{\partial\vec E}{\partial t}\right).$$

En comparant les **amplitudes** des deux densités de courant, on trouve

$$\boxed{\frac{j_{\mathrm{amp}}}{j_{D,\mathrm{amp}}}=\frac{\gamma_0}{2\pi f\varepsilon_0}\simeq4{,}9\times10^{10}.}$$

### Q8
#### Solution

Le courant de déplacement est négligeable devant le courant de conduction dans l’aluminium :

$$\boxed{\nabla\times\vec B\simeq\mu_0\vec j.}$$

C’est l’**approximation des régimes quasi stationnaires (ARQS) magnétique**.

### I.B — Propagation d’une onde électromagnétique

### Q9
#### Solution

La conservation de la charge s’écrit $\partial_t\rho+\nabla\cdot\vec j=0$. Comme $\gamma_0$ est uniforme, la loi d’Ohm et la loi de Gauss donnent $\nabla\cdot\vec j=\gamma_0\rho/\varepsilon_0$. Ainsi,

$$\frac{\partial\rho}{\partial t}+\frac{\gamma_0}{\varepsilon_0}\rho=0.$$

À position fixée, $\rho(M,t)=\rho(M,0)e^{-t/\tau'}$, avec

$$\boxed{\tau'=\frac{\varepsilon_0}{\gamma_0}\simeq2{,}3\times10^{-19}\ \mathrm{s}.}$$

L’excès de charge volumique est négligeable pour $t\gg\tau'$ dans ce modèle.

### Q10
#### Solution

La période à $14\ \mathrm{MHz}$ vaut $1/f\simeq7{,}1\times10^{-8}\ \mathrm{s}$, très supérieure à $\tau'$. En régime établi, le conducteur est **neutre en volume** ; cela n’exclut pas les charges de surface. Dans son intérieur, Maxwell-Gauss devient

$$\boxed{\nabla\cdot\vec E_c=0.}$$

### Q11
#### Solution

En prenant le rotationnel de Maxwell-Faraday puis en appliquant Q8, on obtient

$$\nabla\times(\nabla\times\vec E_c)=-\mu_0\gamma_0\frac{\partial\vec E_c}{\partial t}.$$

D’après Q10, le double rotationnel vaut $-\Delta\vec E_c$. Il vient

$$\boxed{\Delta\vec E_c-\frac{1}{D}\frac{\partial\vec E_c}{\partial t}=\vec 0,}$$

où $D=1/(\mu_0\gamma_0)$ est un coefficient de diffusion, en **$\mathrm{m^2\,s^{-1}}$**.

### Q12
#### Solution

Sur $e^{i(\omega t-k_tz)}$, le laplacien agit par multiplication par $-k_t^2$ et la dérivée temporelle par multiplication par $i\omega$. L’équation de Q11 impose

$$\boxed{k_t^2=-i\omega\mu_0\gamma_0.}$$

### Q13
#### Solution

En identifiant les parties réelle et imaginaire du carré de $\alpha+i\beta$, on obtient $\alpha^2-\beta^2=0$ et $2\alpha\beta=-\omega\mu_0\gamma_0$. La racine de partie réelle positive est caractérisée par

$$\boxed{\begin{aligned}
\alpha&=\sqrt{\frac{\omega\mu_0\gamma_0}{2}},\\
\beta&=-\alpha.
\end{aligned}}$$

### Q14
#### Solution

Le facteur spatial contient l’atténuation $e^{\beta z}$ et la phase $-\alpha z$. En posant

$$\boxed{\delta=\sqrt{\frac{2}{\omega\mu_0\gamma_0}},}$$

on a $k_t=(1-i)/\delta$. Avec l’origine des phases choisie pour que $E_{0,c}$ soit réel, le champ est

$$\boxed{\vec E_c(z,t)=E_{0,c}e^{-z/\delta}\cos\left(\omega t-\frac{z}{\delta}\right)\vec e_x.}$$

### Q15
#### Solution

Choisissons $t=0$. En abscisse $z\geq0$, en ordonnée $E_{c,x}/E_{0,c}$, le tracé est celui du **cosinus amorti** suivant, entre les enveloppes $\pm e^{-z/\delta}$ :

```text
E_c,x / E_0,c
     1 |*
       | *
       |  *
       |   *.
   0,5 |    *..
       |     **...
       |       ** ....
       |         **   .........
     0 +-----------******-----*******************> z/δ
       |              ...*****.
       |          ....
       |       ...
  -0,5 |     ..
       |   ..
       |  .
       | .
    -1 |.
        0       1 (δ)   2       3       4       5
```

Les astérisques représentent le champ et les points indiquent les enveloppes.

| $z$ | $0$ | $\boldsymbol{\delta}$ | $\pi\delta/2$ | $3\pi\delta/4$ | $3\pi\delta/2$ | $7\pi\delta/4$ |
|---|---:|---:|---:|---:|---:|---:|
| $e^{-z/\delta}\cos(z/\delta)$ | $1$ | $0{,}199$ | $0$ | $-0{,}067$ | $0$ | $0{,}0029$ |

La courbe décroît jusqu’au premier minimum en $3\pi\delta/4$, puis oscille vers zéro. À l’abscisse **$\delta$**, l’enveloppe supérieure vaut $1/e$.

### Q16
#### Solution

$\delta$ est l’**épaisseur de peau** : à cette profondeur, l’amplitude est divisée par $e$ par rapport à la surface. À la fréquence NFC-RFID,

$$\boxed{\delta=\frac{1}{\sqrt{\pi f\mu_0\gamma_0}}\simeq2{,}2\times10^{-5}\ \mathrm m\simeq22\ \mu\mathrm m.}$$

### I.C — Réflexion sur un conducteur ohmique

### Q17
#### Solution

L’onde réfléchie se propage vers les $z$ décroissants. Avec sa phase de réflexion incluse dans $E_{0,r}$,

$$\boxed{\tilde{\vec E}_r(z,t)=E_{0,r}e^{i(\omega t+kz)}\vec e_x.}$$

### Q18
#### Solution

À $z=0$, le champ électrique est tangent au dioptre ; sa continuité impose $E_{0,i}+E_{0,r}=E_{0,c}$. En divisant par $E_{0,i}$,

$$\boxed{1+r=t.}$$

### Q19
#### Solution

Maxwell-Faraday donne pour chaque onde $\tilde{\vec B}=\vec k\times\tilde{\vec E}/\omega$, avec le vecteur d’onde propre à cette onde. Ainsi,

$$\begin{aligned}
\tilde{\vec B}_i(z,t)&=\frac{k}{\omega}E_{0,i}e^{i(\omega t-kz)}\vec e_y,\\
\tilde{\vec B}_r(z,t)&=-\frac{k}{\omega}E_{0,r}e^{i(\omega t+kz)}\vec e_y,\\
\tilde{\vec B}_c(z,t)&=\frac{k_t}{\omega}E_{0,c}e^{i(\omega t-k_tz)}\vec e_y.
\end{aligned}$$

### Q20
#### Solution

Sans courant surfacique et avec la même perméabilité de part et d’autre, le champ magnétique tangentiel est continu. L’égalité $\tilde{\vec B}_i+\tilde{\vec B}_r=\tilde{\vec B}_c$ en $z=0$ donne

$$\boxed{k(1-r)=k_t t.}$$

### Q21
#### Solution

En remplaçant $t$ par $1+r$ dans Q20, on obtient $(k+k_t)r=k-k_t$. En utilisant $k_t=(1-i)/\delta$, puis $t=1+r$, il vient

$$\boxed{r=\frac{k\delta-1+i}{k\delta+1-i},}$$

$$\boxed{t=\frac{2k\delta}{k\delta+1-i}.}$$

### Q22
#### Solution

Pour un conducteur parfait, $\gamma_0\to\infty$ et $\delta\to0$. Il en résulte **$r\to-1$ et $t\to0$** : réflexion totale, avec opposition de phase du champ électrique à la surface. Dans le modèle, le signal ne pénètre pas dans le conducteur ; l’écran parfait empêche donc la transmission par ce trajet.

### Q23
#### Solution

Posons $x=k\delta$. La définition énergétique du sujet donne

$$\begin{aligned}
T&=1-\frac{(x-1)^2+1}{(x+1)^2+1}\\
 &=\frac{4x}{(x+1)^2+1}.
\end{aligned}$$

À $14\ \mathrm{MHz}$, $k=2\pi f/c\simeq0{,}293\ \mathrm{m^{-1}}$, d’où $x\simeq6{,}4\times10^{-6}$ et

$$\boxed{T\simeq1{,}3\times10^{-5}.}$$

Seule cette fraction de la puissance incidente entre dans le demi-espace métallique. L’épaisseur de la feuille, $20\ \mu\mathrm m$, vaut environ $0{,}92\delta$ : sur cette distance l’onde progressive dans le métal perd encore un facteur $e^{-2a/\delta}\simeq0{,}16$ en puissance. **Le blindage attendu est important, principalement par réflexion.** $T$ est le coefficient d’entrée dans le métal, non le coefficient exact de traversée d’une feuille à deux faces.

## Partie II — Dictée d’un message : principe de l’échantillonnage

### II.A — Échantillonnage par échantillonneur bloqueur

### Q24
#### Solution

À un choix d’origine des temps près, pour $t$ en secondes,

$$\boxed{s(t)=1{,}5[1+\sin(2\pi\,100t)]\ \mathrm V.}$$

Le motif se répète tous les $10\ \mathrm{ms}$.

```text
s (V)
     3 |        *****
       |      **     **
       |    **         **
       |   *             *
       |  *               *
       | *                 *
   1,5 |*                   *                   *
       |                     *                 *
       |                      *               *
       |                       *             *
       |                        **         **
       |                          **     **
     0 +----------------------------*****--------> t (ms)
        0         2,5       5         7,5       10
```

| $t$ (ms) | 0 | 2,5 | 5 | 7,5 | 10 |
|---|---:|---:|---:|---:|---:|
| $s$ (V) | 1,5 | 3 | 1,5 | 0 | 1,5 |

Échantillonner consiste à relever les ordonnées $s(nT_e)$ sur cette courbe à des abscisses régulièrement espacées de **$T_e$**.

### Q25
#### Solution

Interrupteur fermé, le condensateur se charge ou se décharge jusqu’à la tension du signal, si le temps d’acquisition est suffisant. Interrupteur ouvert, en l’absence de fuite notable, sa charge reste constante. **Sa tension mémorise la dernière valeur acquise** jusqu’à l’acquisition suivante.

### Q26
#### Solution

La durée à l’état haut est $\alpha T_e$. Avec $f_e=1{,}0\ \mathrm{kHz}$ et $\alpha=0{,}02$,

$$\boxed{t_{\mathrm{haut}}=\frac{\alpha}{f_e}=20\ \mu\mathrm s.}$$

### Q27
#### Solution

Sur la figure 4, $V_{\mathrm{ech}}(t)$ suit la sinusoïde $s(t)$ par paliers. La sortie suit brièvement l’entrée pendant les $20\ \mu\mathrm s$ de fermeture, puis reste pratiquement constante pendant les $980\ \mu\mathrm s$ d’ouverture. Il y a $f_e/f=10$ acquisitions par période. Près des extrema, des acquisitions successives donnent des tensions presque égales et les paliers paraissent plus larges.

### Q28
#### Solution

L’échantillonnage périodique répète le spectre de part et d’autre des multiples de $f_e$ ; le blocage modifie les hauteurs des raies. Outre la raie à $f=100\ \mathrm{Hz}$, les premières images positives sont à **$mf_e-f$ et $mf_e+f$** :

| $m$ | Fréquences (Hz) |
|---:|---|
| 1 | 900 et 1100 |
| 2 | 1900 et 2100 |
| 3 | 2900 et 3100 |

Ce sont les pics du tableau 1. Une composante constante reste constante en sortie d’un bloqueur idéal.

### Q29
#### Solution

Posons $u=2\pi f t$. Au rang demandé, le tracé temporel est celui de

$$s_3(t)=\frac S2+\frac{2S}{\pi}\left(\sin u+\frac{\sin 3u}{3}+\frac{\sin 5u}{5}+\frac{\sin 7u}{7}\right).$$

C’est une approximation d’un **créneau de période $1/f\simeq9{,}09\ \mathrm{ms}$**, de niveau $S$ sur la première demi-période et 0 sur la seconde. La somme tronquée ondule sur les paliers et vaut $S/2$ aux transitions.

```text
s_3 / S
       |
       |   **     **     **     **
     1 |  *  **  *  ** **  *  **  *
       |       **     *     **
       |
       |
  0,75 | *                         *
       |
       |
       |
   0,5 |*                           *                           *
       |
       |
       |
  0,25 |                             *                         *
       |
       |
       |                                   **     *     **
     0 +------------------------------*--**--*--**-**--*--**--*--> t/T
       |                               **     **     **     **
       |
        0             1/4           1/2           3/4           1
```

Le spectre d’amplitude unilatéral contient uniquement la composante continue et les quatre harmoniques impairs retenus.

```text
Amplitude / S
  0,65 |      *
       |      |
       |      |
       |*     |
       ||     |
       ||     |
  0,35 ||     |
       ||     |
       ||     |
       ||     |           *
       ||     |           |           *
       ||     |           |           |           *
       ||     |           |           |           |
     0 ++-----+-----------+-----------+-----------+--> f (Hz)
        0     110         330         550         770
```

| Fréquence (Hz) | 0 | 110 | 330 | 550 | 770 |
|---|---:|---:|---:|---:|---:|
| Amplitude | $S/2$ | $2S/\pi$ | $2S/(3\pi)$ | $2S/(5\pi)$ | $2S/(7\pi)$ |

### Q30
#### Solution

Aux instants $nT_e$, un décalage de fréquence de $mf_e$ ajoute une phase $2\pi mn$, ce qui laisse les échantillons inchangés. Pour chacune des quatre raies alternatives de fréquence $\nu_k=(2k+1)f$, les abscisses positives sont donc les valeurs de $|mf_e\pm\nu_k|$, pour $m$ entier.

| $\nu_k$ (Hz) | $f_e-\nu_k$ (Hz) | $f_e+\nu_k$ (Hz) |
|---:|---:|---:|
| 110 | 890 | 1110 |
| 330 | 670 | 1330 |
| 550 | 450 | 1550 |
| 770 | 230 | 1770 |

On poursuit par translations de $f_e$. Le maintien idéal pondère chaque raie à la fréquence $\nu$ par la moyenne de $e^{-2i\pi\nu t}$ sur un palier de durée $T_e$. On multiplie donc la hauteur de la raie d’origine par $\left|\sin(\pi\nu T_e)/(\pi\nu T_e)\right|$.

La composante continue donne $S/2$ à zéro, et ses copies aux multiples non nuls de $f_e$ sont annulées par le maintien idéal. **Dans la bande de 0 à 500 Hz figurent donc 0, 110, 230, 330 et 450 Hz** pour le signal tronqué.

Le tracé montre les raies jusqu’à $2\ \mathrm{kHz}$. Les points isolés signalent les raies les plus faibles.

```text
Amplitude / S
  0,65 |
       |   *
       |   |
       |*  |
       ||  |
       ||  |
  0,35 ||  |
       ||  |
       ||  |
       ||  |      *
       ||  |      |
       ||  |   *  |   *     *      *
       ||  |   |  |   | *   |  .   |     *   .  *   * *   *  .   *
     0 ++--+---+--+---+-+---+--+---+-----+---+--+---+-+---+--+---+---> f (Hz)
        0              500            1000           1500           2000
```

### Q31
#### Solution

Les raies de 550 et 770 Hz sont ramenées respectivement à 450 et 230 Hz dans la première bande : c’est le **repliement spectral**. Le critère de Nyquist-Shannon, pour un signal limité à $f_{\max}$, est

$$\boxed{f_e>2f_{\max}.}$$

Avec les quatre harmoniques retenus, il faut $f_e>1540\ \mathrm{Hz}$. À $f_e=1\ \mathrm{kHz}$, il faut au contraire limiter la bande **avant** échantillonnage à moins de $500\ \mathrm{Hz}$. Un créneau exact possède une infinité d’harmoniques : aucune fréquence finie ne les préserve tous.

### II.B — Filtrage numérique du bruit ambiant

### Q32
#### Solution

Placer **$R$ en série entre l’entrée et la sortie, $C$ entre la sortie et la masse**, et prendre la tension de sortie aux bornes de $C$, sans charge appréciable. Le condensateur est ouvert en continu et de faible impédance à haute fréquence : c’est un passe-bas.

### Q33
#### Solution

Le diviseur de tension avec $Z_C=1/(i\omega C)$ donne $H=Z_C/(R+Z_C)$, soit

$$\boxed{H(i\omega)=\frac{1}{1+i\omega/\omega_c},}$$

avec **$\omega_c=1/(RC)$**.

### Q34
#### Solution

En repassant dans le domaine temporel après multiplication par le dénominateur,

$$\boxed{\tau\frac{ds_s}{dt}+s_s=s_e,}$$

avec $\tau=RC=1/\omega_c$.

### Q35
#### Solution

**1 : convertisseur analogique-numérique** (échantillonnage, quantification et codage). **Calculateur : filtre numérique** transformant la suite d’entrée en suite de sortie. **2 : convertisseur numérique-analogique**, avec reconstruction ou lissage de la sortie analogique si nécessaire.

### Q36
#### Solution

Deux avantages sont la **reprogrammation** du filtre sans modifier le câblage et la **reproductibilité** de ses coefficients, insensibles aux dispersions des résistances et capacités. La contrainte majeure est la **bande traitable en temps réel** : il faut échantillonner assez vite pour éviter le repliement et effectuer les calculs à la cadence imposée. Les conversions introduisent aussi quantification et délai.

### Q37
#### Solution

Pour $n\geq1$, le développement de $s_s(t_n-T_e)$ au voisinage de $t_n$ donne

$$\boxed{\dot s_s(t_n)=\frac{S_s[n]-S_s[n-1]}{T_e}+O(T_e).}$$

### Q38
#### Solution

Le même taux d’accroissement approche également la dérivée à l’extrémité gauche $t_{n-1}$, à l’ordre 1. En évaluant les termes sans dérivée à cet instant dans Q34, on obtient le schéma d’Euler explicite demandé :

$$\boxed{S_s[n]=\left(1-\frac{T_e}{\tau}\right)S_s[n-1]+\frac{T_e}{\tau}S_e[n-1].}$$

### Q39
#### Solution

Les coefficients étant connus, il manque **la condition initiale $S_s[0]$**. On prend par exemple zéro pour un filtre initialement au repos avec condensateur déchargé.

### Q40
#### Solution

La figure 7 montre un excès dans le spectre avec cris au-delà de $2\ \mathrm{kHz}$, surtout entre $2{,}5$ et $3\ \mathrm{kHz}$, avec un maximum vers $2{,}8\ \mathrm{kHz}$. Les composantes principales de la dictée au calme se trouvent sous $1\ \mathrm{kHz}$.

On choisit **$f_c=1{,}0\ \mathrm{kHz}$**. Le gain en amplitude du passe-bas vaut alors environ $0{,}89$ à $500\ \mathrm{Hz}$ et $0{,}34$ à $2{,}8\ \mathrm{kHz}$.

### Q41
#### Solution

À la suite du code de la figure 8, on applique Q38 avec $f_c=1{,}0\ \mathrm{kHz}$ et $T_e/\tau=2\pi f_c/f_e$. Pour un pas non petit, le programme intègre le même filtre RC en supposant l’entrée constante entre deux échantillons, ce qui remplace le coefficient $u=T_e/\tau$ par $1-e^{-u}$.

```python
fc = 1000.0  # Hz, d’après la figure 7
if not 0 < fc < fe / 2:
    raise ValueError("Coupure hors de la bande utilisable")

x = Se.astype(np.float64)
u = 2 * np.pi * fc / fe
b = u if u <= 0.1 else -np.expm1(-u)
Ss = np.empty_like(x)
Ss[0] = x[0]
for n in range(1, len(x)):
    Ss[n] = Ss[n-1] + b * (x[n-1] - Ss[n-1])

if np.issubdtype(Se.dtype, np.integer):
    lim = np.iinfo(Se.dtype)
    Ss = np.clip(np.rint(Ss), lim.min, lim.max)
scipy.io.wavfile.write("dictee_filtree.wav", fe, Ss.astype(Se.dtype))
```

La sortie est **atténuée dans les hautes fréquences** ; un passe-bas ne peut supprimer la part des cris qui occupe la même bande que la dictée.

## Partie III — Réception d’une communication téléphonique

### III.A — Rayonnement par une antenne

### Q42
#### Solution

**$r\gg a$** : approximation dipolaire géométrique ; le doublet est vu à une distance grande devant son extension. **$\lambda\gg a$** : source électriquement petite ; les retards internes sont négligeables à l’échelle de la période. Le mouvement est alors non relativiste dans l’approximation $\omega a/c\ll1$. La zone de rayonnement demande en plus $r\gg\lambda$.

### Q43
#### Solution

Le moment dipolaire est orienté de la charge négative vers la charge positive :

$$\boxed{\vec p(t)=qa\sin(\omega t)\vec e_z.}$$

### Q44
#### Solution

En dérivant $p(t)$ et en divisant par $2a$, on trouve $I(t)=(q\omega/2)\cos(\omega t)$. Son amplitude est

$$\boxed{I_0=\frac{q\omega}{2}.}$$

### Q45
#### Solution

La dérivée seconde vaut $\ddot p=-qa\omega^2\sin(\omega t)$. Puisque la moyenne temporelle de $\sin^2(\omega t)$ est $1/2$, la puissance totale moyenne vaut

$$\boxed{P_r=\frac{\mu_0 q^2a^2\omega^4}{12\pi c}.}$$

### Q46
#### Solution

De $R_r=2P_r/I_0^2$, on tire $R_r=2\mu_0a^2\omega^2/(3\pi c)$. La substitution $\omega=2\pi c/\lambda$ conduit à

$$\boxed{R_r=\frac{8\pi\mu_0c}{3}\left(\frac{a}{\lambda}\right)^2.}$$

### Q47
#### Solution

**$R_r$ représente dans le circuit d’antenne la puissance emportée par l’onde**, sous la forme $R_r I_{\mathrm{eff}}^2$. On peut ainsi la comparer à la puissance dissipée dans une résistance de pertes parcourue par le même courant. Le rayonnement n’est pas une dissipation par effet Joule dans l’antenne.

### Q48
#### Solution

Avec $\lambda=c/f$ et $h=2a$ :

| Cas étudié | $\lambda$ | $h$ | $h/\lambda$ |
|---|---:|---:|---:|
| 4G, 800 MHz | $37{,}5\ \mathrm{cm}$ | $4\ \mathrm{cm}$ | $0{,}107$ |
| 5G, 3500 MHz | $8{,}57\ \mathrm{cm}$ | $1\ \mathrm{cm}$ | $0{,}117$ |

Les deux antennes sont **courtes, de hauteurs voisines d’un dixième de longueur d’onde**. La zone de rayonnement correspond respectivement à $r\gg0{,}375\ \mathrm m$ et $r\gg0{,}0857\ \mathrm m$. À titre de repère, prendre $r=10\lambda$ donne environ **$3{,}8\ \mathrm m$ et $0{,}86\ \mathrm m$** ; ce n’est pas une frontière exacte.

### Q49
#### Solution

En fonction de la hauteur, $R_r=(2\pi\mu_0c/3)(h/\lambda)^2$. Avec les rapports de Q48 :

$$\boxed{R_{r,\mathrm{4G}}\simeq9{,}0\ \Omega,}$$

$$\boxed{R_{r,\mathrm{5G}}\simeq11\ \Omega.}$$

Les deux résistances sont du même ordre.

### III.B — Problème de réception du signal

### Q50
#### Solution

Dans le conducteur parfait, le champ électrique variable est nul. Sa composante tangentielle à l’extérieur doit donc s’annuler en $z=L$. En écrivant l’onde de retour $A e^{i(\omega t+kz)}\vec e_x$, cette condition donne $A=-E_{0,i}e^{-2ikL}$. Ainsi,

$$\boxed{\tilde{\vec E}_r(z,t)=-E_{0,i}e^{i[\omega t-k(2L-z)]}\vec e_x.}$$

### Q51
#### Solution

La superposition, après factorisation de la phase en $L$, donne

$$\boxed{\tilde{\vec E}_{\mathrm{tot}}(z,t)=2iE_{0,i}e^{i(\omega t-kL)}\sin[k(L-z)]\vec e_x.}$$

Le champ réel est

$$\vec E_{\mathrm{tot}}(z,t)=-2E_{0,i}\sin[k(L-z)]\sin(\omega t-kL)\vec e_x.$$

C’est une **onde stationnaire**, de nœuds distants de $\lambda/2$, dont l’un est sur l’obstacle.

### Q52
#### Solution

Après moyenne temporelle du carré du champ, $P(z)=P_{\max}\sin^2[k(L-z)]$. La moyenne spatiale est $P_{\max}/2$, donc $P_{\mathrm{seuil}}=P_{\max}/20$. Posons $\theta_s=\arcsin(1/\sqrt{20})$. Autour de chaque nœud, l’argument du sinus peut s’écarter de $m\pi$ de moins de $\theta_s$ pour que la communication soit coupée. La **largeur totale** de cette zone est

$$\ell=\frac{2\theta_s}{k}=\frac{\lambda}{\pi}\arcsin\left(\frac1{\sqrt{20}}\right).$$

À $3500\ \mathrm{MHz}$, $\ell\simeq6{,}2\ \mathrm{mm}$. Toutes les coupures traversées entièrement ont la même durée $\ell/v$ :

| Mobile | Vitesse ($\mathrm{m\,s^{-1}}$) | Durée d’une coupure |
|---|---:|---:|
| Piéton | $0{,}833$ | **$7{,}4\ \mathrm{ms}$** |
| Passager | $13{,}9$ | **$0{,}44\ \mathrm{ms}$** |

En voiture les coupures sont plus courtes mais plus fréquentes. La fraction de trajet en coupure, environ $14\ \%$, ne change pas.

### Q53
#### Solution

Les longueurs des trajets direct et réfléchi diffèrent de $(2L-z)-z$. Par conséquent, $c\Delta t=2(L-z)$ et

$$\boxed{L-z=\frac{c\Delta t}{2}\simeq75\ \mathrm m.}$$

### Q54
#### Solution

Posons $d=L-z$. Au nœud initial, $2\pi f d/c=m\pi$. Un décalage $\pm\Delta f$ modifie cet argument de $\pm\pi\Delta t\,\Delta f$. Le premier franchissement du seuil de Q52 se fait pour

$$\boxed{\Delta f_{\mathrm{crit}}=\frac{\arcsin(1/\sqrt{20})}{\pi\Delta t}\simeq1{,}44\times10^5\ \mathrm{Hz}.}$$

Pour une puissance **strictement supérieure**, il faut dépasser légèrement cette première valeur critique, par exemple prendre $\Delta f=0{,}15\ \mathrm{MHz}$.

### Q55
#### Solution

On peut utiliser la **diversité en fréquence** : recevoir sur plusieurs fréquences dont les nœuds ne coïncident pas, puis sélectionner un signal suffisant. On peut aussi utiliser la **diversité spatiale** : dans ce modèle, un déplacement de $\lambda/4\simeq2{,}1\ \mathrm{cm}$ suivant $z$ fait passer d’un nœud à un ventre. Deux positions de réception convenablement espacées ne subissent donc pas simultanément la même annulation.

## Bilan

À $14\ \mathrm{MHz}$, l’aluminium est très réfléchissant et l’épaisseur de peau est comparable à celle de la feuille. Pour la dictée, la bande conservée dépend d’abord de l’échantillonnage, puis de la coupure du filtre. À la réception radio, un zéro de puissance peut être une annulation par interférence plutôt qu’une absence d’onde incidente : changer de position ou de fréquence en déplace la condition.
