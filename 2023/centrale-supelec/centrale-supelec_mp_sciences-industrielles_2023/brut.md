# Centrale-Supélec MP — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c0b02afec50f4575d730382f9278354f9f6595f2#diff-f3557fc0a4a84a14ee2cafc0fc7c6022040e9046667660aa8516fa1aa35ef716) |

## Présentation du sujet

L'épreuve, d'une durée de 4 h avec calculatrice autorisée, porte sur l'exosquelette lombaire Japet. Il s'agit de soulager les disques intervertébraux sans entraver les mouvements de l'utilisateur. Les 32 questions relient quatre études : choix de l'effort par actionneur, détermination de sa course, modélisation et commande en force sur banc, puis étude d'un mouvement imposé par l'utilisateur.

## Partie I — Introduction

**I.A et I.B — Présentation générale et pré-dimensionnement des quatre actionneurs.**

### Q1
#### Solution

La figure 3 donne, entre 0 et 40 N par actionneur, une baisse de pression d'environ $0{,}53$ à $0{,}26$ MPa pour L3–L4 et de $0{,}49$ à $0{,}22$ MPa pour L4–L5. La pression baisse donc d'environ moitié aux deux niveaux. Passé 40 N, les courbes s'aplatissent. Jusqu'aux minima, on ne gagne plus que $0{,}03$ MPa environ sur chaque disque, puis les pressions remontent.

Le choix de **40 N par actionneur**, soit 160 N pour la somme des quatre intensités, donne ainsi l'essentiel de la baisse de pression pour un effort modéré.

**I.C — Validation expérimentale du pré-dimensionnement.**

### Q2
#### Solution

Pour la position $j$, soit $r_j(t)=P_j(t)/P_j(0^-)$ la pression normalisée. En exprimant $t$ en minutes, la diminution moyenne en pourcentage est

$$\boxed{d_j=100\left(1-\frac{1}{1{,}5}\int_{0{,}5}^{2}r_j(t)\,\mathrm dt\right)}.$$

Sur la figure 4, les ordonnées moyennes sur la partie en charge valent environ $0{,}78$ à l'avant, $0{,}53$ au milieu et $0{,}73$ à l'arrière. La pression diminue donc d'environ **22 % à l'avant, 47 % au milieu et 27 % à l'arrière**. La baisse à l'avant est légèrement inférieure à l'objectif de 25 %.

**I.D — Problématique.** La suite vérifie la course nécessaire au mouvement, puis la capacité d'un actionneur à établir une traction maîtrisée.

## Partie II — Étude de l'amplitude du déplacement de l'actionneur pour conserver un mouvement naturel

### Q3
#### Solution

En passant de $E$ à $D$ par $O$ et $C$, on obtient

$$\overrightarrow{ED}=-a\vec x+h\vec y+b\vec x_3.$$

Les composantes dans la base de la ceinture basse sont $b\cos\varphi-a$ et $h+b\sin\varphi$. La longueur cherchée est donc

$$\boxed{l_2(t)=\sqrt{(b\cos\varphi(t)-a)^2+(h(t)+b\sin\varphi(t))^2}}.$$

### Q4
#### Solution

Sur le domaine du protocole, $l_2^2$ croît avec $h$ et avec $\varphi$. En effet,

$$\begin{aligned}
\partial_h l_2^2&=2(h+b\sin\varphi)>0,\\
\partial_\varphi l_2^2&=2b(a\sin\varphi+h\cos\varphi)>0.
\end{aligned}$$

Le minimum est atteint à la pose, en $(h_0,0)$ ; le maximum correspond à la précontrainte établie et à la flexion maximale, en $(h_0+\Delta h,20^\circ)$. Avec les longueurs en millimètres :

$$\begin{aligned}
l_{2,\min}&=\sqrt{50^2+100^2}\simeq111{,}8\ \mathrm{mm},\\
l_{2,\max}&=\sqrt{(150\cos20^\circ-100)^2+(150+150\sin20^\circ)^2}\simeq205{,}4\ \mathrm{mm}.
\end{aligned}$$

$$\boxed{\text{Course nécessaire du vérin 2}\simeq93{,}6\ \mathrm{mm}.}$$

## Partie III — Élaboration du modèle de connaissance d'un actionneur linéaire placé sur un banc d'essai

**III.A — Dynamique dans la configuration de mise en précontrainte.**

### Q5
#### Solution

On isole la **tige 4**, immobile dans $R_0$. On oriente l'axe longitudinal $\vec y_0$ de $K$ vers $H$. Le ressort comprimé pousse la tige vers $K$ avec une intensité $K_{\rm res}(\ell_0-\ell)$. Le poids est normal à l'axe et le guidage parfait ne transmet pas d'effort suivant sa translation libre. Le théorème de la résultante dynamique projeté sur cet axe donne

$$\boxed{\vec F_{\rm cap\to4}\cdot\vec y_0=K_{\rm res}y(t)}.$$

L'action **de la tige sur le capteur** a la projection opposée ; l'effort de traction régulé est compté positivement en intensité.

### Q6
#### Solution

L'engrènement extérieur inverse le sens de rotation dans le repère du porte-axes 3 :

$$\boxed{\frac{\omega_{1/3}}{\omega_{2/3}}=-\frac{Z_2}{Z_1}=-1}.$$

Ainsi, $\omega_{2/3}=-\lambda\omega_m$. Le solide 3 est en translation, et la vis 2 a la même vitesse axiale que 3. Pour un pas direct, la translation axiale de la vis dans l'écrou fixe vaut le pas multiplié par le nombre algébrique de tours par seconde. D'où

$$\boxed{\vec V_{J,3/R_0}=-\lambda\frac{\mathrm{pas}}{2\pi}\omega_m(t)\,\vec y_0}.$$

### Q7
#### Solution

Les masses des pièces tournantes sont négligées pour la translation, mais leurs inerties en rotation sont conservées. L'inertie $I_r$ est déjà ramenée en sortie du réducteur. Avec $Z_1=Z_2$, les énergies cinétiques sont

$$\begin{aligned}
E_c(\text{arbre moteur}/R_0)&=\tfrac12 I_m\omega_m^2,\\
E_c(1/R_0)&=\tfrac12 I_r\lambda^2\omega_m^2,\\
E_c(2/R_0)&=\tfrac12 I_V\lambda^2\omega_m^2,\\
E_c(3/R_0)&=\tfrac12 m_3\left(\lambda\frac{\mathrm{pas}}{2\pi}\right)^2\omega_m^2.
\end{aligned}$$

La dernière contribution est celle d'un solide en translation pure.

### Q8
#### Solution

Les solides 0 et 4 sont fixes ; le ressort est de masse négligeable. En sommant les contributions précédentes et en identifiant à $E_c(\Sigma/R_0)=I_{\rm eq}\omega_m^2/2$, on obtient

$$\boxed{I_{\rm eq}=I_m+\lambda^2(I_r+I_V)+m_3\left(\lambda\frac{\mathrm{pas}}{2\pi}\right)^2}.$$

### Q9
#### Solution

- Le capteur exerce un glisseur sur 4 en $K$ ; sa puissance est nulle car $K$ est fixe.
- Le bâti agit sur le corps 0 immobilisé en $H$ ; le torseur cinématique de 0 est nul.
- Les poids, portés par $\vec z_0$, ont une puissance nulle : les centres de masse sont fixes ou se déplacent dans le plan horizontal.

**La somme des puissances mécaniques extérieures est nulle.** Le couple électromécanique entre le carter et le rotor est intérieur à l'ensemble choisi.

### Q10
#### Solution

La puissance intérieure du couple moteur est $c_m\omega_m$, produit du couple par la vitesse angulaire **relative** du rotor par rapport au carter. Les liaisons idéales ne dissipent pas de puissance. En fonctionnement moteur, les pertes globalisées par le rendement représentent une puissance intérieure $-(1-\eta)c_m\omega_m$.

Le ressort emmagasine l'énergie $K_{\rm res}y^2/2$ ; sa contribution au bilan des puissances cinétiques est donc $-K_{\rm res}y\dot y$. Finalement,

$$\boxed{\mathcal P_{\rm int}=\eta c_m\omega_m-K_{\rm res}y\dot y}.$$

### Q11
#### Solution

Par composition au point géométrique $K$,

$$\vec 0=\vec V_{K,4/0}=\vec V_{K,4/3}+\vec V_{K,3/0}.$$

La première vitesse à droite est $-\dot\ell\,\vec y_0=\dot y\,\vec y_0$ ; la seconde est égale à la vitesse en $J$ de la Q6 car 3 est en translation. Il vient

$$\boxed{\begin{aligned}
\dot y&=K_{\rm trans}\omega_m,\\
K_{\rm trans}&=\lambda\frac{\mathrm{pas}}{2\pi}.
\end{aligned}}$$

### Q12
#### Solution

Le théorème de l'énergie cinétique appliqué à $\Sigma$ dans $R_0$ donne

$$I_{\rm eq}\omega_m\dot\omega_m=\eta c_m\omega_m-K_{\rm res}yK_{\rm trans}\omega_m.$$

L'équation en couple, prolongée par continuité aux instants de vitesse nulle, est

$$\boxed{I_{\rm eq}\dot\omega_m=\eta c_m-K_{\rm res}K_{\rm trans}y}.$$

Ainsi **$Q=\eta$ et $T=K_{\rm res}K_{\rm trans}$**. Le couple résistant est proportionnel à la compression, non à sa vitesse.

### Q13
#### Solution

On élimine $\omega_m$ à l'aide de la Q11 :

$$\boxed{I_{\rm eq}\ddot y+T K_{\rm trans}y=QK_{\rm trans}c_m}.$$

Le carré de la pulsation propre est $T K_{\rm trans}/I_{\rm eq}$. Le coefficient de $\dot y$ est nul : **le facteur d'amortissement vaut 0**. À partir du repos, la réponse à un échelon de couple oscille sans décroissance autour de la position d'équilibre.

**III.B — Étude de l'effort d'assistance nécessaire au soutien lombaire.**

**III.B.1 — Mise en place d'un modèle de connaissance.**

### Q14
#### Solution

Avec les conditions de Heaviside, $I_{\rm eq}p\Omega_m=Q C_m-C_r$. La loi du moteur donne $C_m=k_c I_m(p)$ et le couple de charge vérifie $C_r=T Y$.

Le bloc $K_3$ transforme le courant d'induit en couple moteur pondéré par $Q$. Le bloc $K_5$ transforme le déplacement en couple de charge. Ainsi,

$$\boxed{\begin{aligned}
K_3&=Qk_c,\\
K_5&=T.
\end{aligned}}$$

### Q15
#### Solution

La relation $pY=K_{\rm trans}\Omega_m$ donne

$$\boxed{H_6(p)=\frac{Y(p)}{\Omega_m(p)}=\frac{K_{\rm trans}}{p}}.$$

### Q16
#### Solution

Le comparateur de la figure 11 reçoit en retour $K_{\rm capt}Y$. Or $F=K_{\rm res}Y$. À l'équilibre, pour avoir un écart nul lorsque $F=F_c$ pour toute consigne constante, il faut

$$\boxed{K_{\rm adapt}=\frac{K_{\rm capt}}{K_{\rm res}}}.$$

La mention de $K_{\rm trans}$ dans la question n'est pas compatible avec ce schéma : il s'agit du **gain de mesure** $K_{\rm capt}$, et non du gain de transmission cinématique. La Q20 confirme cette lecture.

**III.B.2 — Réglage de la boucle d'asservissement de la vitesse angulaire du moteur.**

### Q17
#### Solution

À perturbation de couple nulle, la boucle ouverte de vitesse est

$$H_{\rm BO\,v}(p)=\frac{K_iK_1K_3}{R I_{\rm eq}}\frac{1+\tau_i p}{\tau_i p^2}.$$

Les gains étant positifs, sa phase est $-180^\circ+\arctan(\tau_i\omega)$, avec l'arctangente exprimée en degrés. À la coupure imposée de $10\ \mathrm{rad\,s^{-1}}$, il faut $\arctan(10\tau_i)\ge80^\circ$. Le réglage à la limite est

$$\boxed{\tau_i=\frac{\tan80^\circ}{10}\simeq0{,}567\ \mathrm{s}}.$$

Une valeur supérieure convient également du point de vue de la phase, à condition de réajuster le gain. L'intégration du PI permet de maintenir un couple constant à écart de vitesse permanent nul.

### Q18
#### Solution

La figure 13 donne un gain $A_{10}$ d'environ $79$ à $80\ \mathrm{dB}$ pour $K_i=1$ à $10\ \mathrm{rad\,s^{-1}}$. Pour obtenir 0 dB à cette pulsation, il faut ajouter $20\log_{10}K_i=-A_{10}$, d'où

$$\boxed{K_i=10^{-A_{10}/20}\simeq 1\times10^{-4}}.$$

De manière équivalente, avec $\omega_0=10\ \mathrm{rad\,s^{-1}}$,

$$K_i=\frac{R I_{\rm eq}}{K_1K_3}\frac{\tau_i\omega_0^2}{\sqrt{1+(\tau_i\omega_0)^2}}.$$

Le dernier facteur vaut environ $9{,}85\ \mathrm{s^{-1}}$.

**III.B.3 — Simplification du modèle de connaissance.**

### Q19
#### Solution

Notons $U$ le signal en sortie de $H_2$. La figure 11 impose $I_{\rm eq}p\Omega_m=U-K_5Y$ et $Y=H_6\Omega_m$. La figure 14 doit fournir le même $Y$ à partir de $U/(I_{\rm eq}p)$. On obtient

$$\boxed{H_8(p)=\frac{H_6(p)}{1+K_5H_6(p)/(I_{\rm eq}p)}}.$$

La prise de retour sur $Y$ doit restituer $\Omega_m$ au capteur de vitesse :

$$\boxed{H_9(p)=\frac{1}{H_6(p)}}.$$

### Q20
#### Solution

L'écart avant le correcteur de force dans la figure 14 est $K_{\rm adapt}F_c-K_{\rm capt}F/K_{\rm res}$. Par la Q16, c'est $K_{\rm capt}(F_c-F)/K_{\rm res}$. D'où, dans la figure 15,

$$\boxed{K_{10}=\frac{K_{\rm capt}}{K_{\rm res}}}.$$

### Q21
#### Solution

De l'écart de vitesse à $Y$, la chaîne directe est $D=H_2H_8/(I_{\rm eq}p)$. Son retour négatif vaut $H_9$, le capteur de vitesse étant unitaire. Le gain $K_{\rm res}$ est hors de cette boucle :

$$\boxed{G(p)=\frac{K_{\rm res}H_2(p)H_8(p)}{I_{\rm eq}p+H_2(p)H_8(p)H_9(p)}}.$$

**III.B.4 — Analyse des performances de l'asservissement en force.**

### Q22
#### Solution

Le réglage limite de phase place la coupure à la pulsation $\omega_*$ où $\arg G(\mathrm i\omega_*)=-120^\circ$. Sur la figure 16, cette phase est atteinte vers $10\ \mathrm{rad\,s^{-1}}$. Le gain correspondant pour $K_{\rm cor}=1$ est d'environ $-75{,}6\ \mathrm{dB}$.

Il faut donc multiplier le gain par $10^{75{,}6/20}$ pour atteindre 0 dB à cette pulsation, soit une **limite graphique d'environ $6{,}0\times10^3$**.

Pour vérifier le réglage par le calcul, on pose $a_0=2\times10^{-4}$, $a_1=9{,}7\times10^{-5}$ et $a_2=5{,}3\times10^{-6}$, coefficients du dénominateur quadratique donné. Alors

$$\arg G(\mathrm i\omega)=-90^\circ+\arctan(\tau_i\omega)-\arg(a_0-a_2\omega^2+\mathrm i a_1\omega).$$

Avec la Q17, on trouve $\omega_*\simeq10{,}4\ \mathrm{rad\,s^{-1}}$. En utilisant $K_{10}=0{,}0277$ fourni figure 19, le module de $K_{10}G$ y vaut environ $1{,}77\times10^{-4}$, soit $-75\ \mathrm{dB}$. Ainsi,

$$K_{\rm cor,lim}=\frac{1}{K_{10}|G(\mathrm i\omega_*)|}\simeq5{,}64\times10^3.$$

Il n'y a pas de croisement à $-180^\circ$ à fréquence finie : la partie réelle de $(a_0-a_2\omega^2+\mathrm i a_1\omega)/(1+\mathrm i\tau_i\omega)$ est strictement positive car $\tau_i a_1>a_2$. La marge de gain est donc infinie. **Le réglage $K_{\rm cor}=5400$ utilisé dans la suite est admissible**, légèrement inférieur à la limite recalculée avec les coefficients arrondis.

### Q23
#### Solution

Le modèle linéaire ne prend pas en compte la **limitation de la vitesse de montée de la traction à $100\ \mathrm{N\,s^{-1}}$** (Id1.3). Sur la rampe expérimentale en pointillés de la figure 17, la force passe d'environ $12{,}3$ à $36{,}5$ N entre $0{,}20$ et $0{,}50$ s, soit une pente d'environ $81\ \mathrm{N\,s^{-1}}$. La montée expérimentale est donc compatible avec le critère à l'échelle de la rampe. La figure ne permet pas de déterminer de manière fiable une pente instantanée à partir de deux points voisins.

**III.B.5 — Amélioration du modèle : limitation en vitesse angulaire.**

### Q24
#### Solution

Pour $E=(f,\dot f)^{\mathsf T}$, la première composante de la dérivée est la vitesse de montée de la force. La seconde est donnée par l'équation différentielle :

$$G(E,\omega_c,t)=\begin{pmatrix}\dot f\\1{,}18\omega_c-18\dot f\end{pmatrix}.$$

L'état initial est nul.

### Q25
#### Solution

```python
def G(E, wc, t):
    f, df = E
    return [float(df), 1.18 * wc - 18.0 * df]
```

### Q26
#### Solution

```python
def FBFsl(E, t):
    Fcons = 40.0
    K10 = 0.0277
    Kcor = 5400.0
    wc = Kcor * K10 * (Fcons - E[0])
    return G(E, wc, t)
```

### Q27
#### Solution

```python
def FBFal(E, t):
    Fcons = 40.0
    K10 = 0.0277
    Kcor = 5400.0
    wcmax = 1250.0
    demande = Kcor * K10 * (Fcons - E[0])
    wc = max(-wcmax, min(wcmax, demande))
    return G(E, wc, t)
```

### Q28
#### Solution

Sur la figure 21, la force franchit le seuil de 38 N vers $0{,}53$ s, culmine vers $40{,}74$ N puis se stabilise à environ 40 N.

Entre 0,15 et 0,45 s, elle augmente d'environ 8 à 32,5 N, ce qui donne une pente d'environ $82\ \mathrm{N\,s^{-1}}$ sur la rampe.

L'équation de III.B.5 permet de vérifier ces lectures. Le gain avant limitation est $k=K_{\rm cor}K_{10}=149{,}58$. Tant que $\omega_c=1250\ \mathrm{rad\,s^{-1}}$, la pente vaut

$$\dot f(t)=\frac{1{,}18\times1250}{18}(1-\mathrm e^{-18t}).$$

La saturation cesse lorsque $40-f=1250/k$, vers $t=0{,}442\ \mathrm{s}$. Ensuite l'erreur $e=40-f$ vérifie $\ddot e+18\dot e+1{,}18k e=0$, avec $e\simeq8{,}36\ \mathrm N$ et $\dot e\simeq-81{,}9\ \mathrm{N\,s^{-1}}$ au raccord. On obtient les résultats suivants :

| Critère temporel du tableau 5 | Simulation pour 40 N | Exigence |
|---|---:|---:|
| Dépassement maximal | Pic à environ 40,73 N, soit 1,8 % | < 2,5 % |
| Erreur permanente relative | 0 % | < 1 % |
| Temps de réponse à 5 % | Environ 0,53 s | < 1 s |
| Vitesse maximale de montée | Environ 82 N/s | Au plus 100 N/s |

**Les quatre critères temporels sont respectés par le modèle pour l'essai à 40 N.** Les marges fréquentielles ne se mesurent pas sur cette réponse indicielle avec saturation.

## Partie IV — Synthèse et ouverture de l'étude

**IV.A — Validation du modèle de connaissance et de la commande optimisée.**

### Q29
#### Solution

On choisit **S–C : performances simulées contre performances attendues** (figure 23). L'utilisation de la simulation pour juger la commande s'appuie sur un autre résultat : le sujet indique que la comparaison S–L des quatre essais de la figure 22 valide le modèle de suivi en force sur banc.

Pour la consigne nominale de **40 N par actionneur** (tableau 1, Id1), le tracé simulé de la figure 22 se stabilise à environ 40 N, sans dépassement visible. La valeur finale est dans la bande $[39\,;\,41]$ N et l'erreur est inférieure à $0{,}4$ N (1 %). La réponse entre définitivement dans la bande à 5 % vers $0{,}52$ s et la pente de montée est d'environ $83\ \mathrm{N\,s^{-1}}$. Ces performances satisfont les critères temporels du tableau 5.

Les réponses simulées à 10, 20 et 30 N se stabilisent également près de leur consigne, avec des pics d'environ $10{,}00$, $20{,}14$ et $30{,}04$ N, tous inférieurs aux seuils de dépassement de 2,5 %. **L'écart S–C valide la commande pour les essais de mise en précontrainte sur banc.** Les marges de la boucle linéaire, applicables près de l'équilibre où la limitation est inactive, sont vérifiées à la Q22 pour $K_{\rm cor}=5400$.

**IV.B — Étude du système perturbé.**

### Q30
#### Solution

$y_{\rm pert}$ s'ajoute à un déplacement avant la multiplication par $K_{\rm res}$ : **son unité SI est le mètre**. Il peut représenter un déplacement relatif des points d'attache, imposé par le mouvement des ceintures et ramené suivant l'axe de l'actionneur. Il modifie la compression du ressort indépendamment de la commande moteur. L'introduire permet d'étudier le **maintien de l'assistance en force pendant un mouvement**, ce que l'essai à extrémités fixes ne vérifie pas.

### Q31
#### Solution

Sur la figure 26, la traction atteint environ 40 N vers $0{,}6\ \mathrm{s}$. La perturbation de la figure 25 augmente en rampe de $0{,}8$ à $2{,}0\ \mathrm{s}$, puis reste constante. La force monte brièvement jusqu'à environ $40{,}5$ N au début de la rampe, se maintient près de 40 N pendant la rampe, puis descend brièvement vers $39{,}4$ N à sa fin avant de revenir à la consigne.

La variation de $y_{\rm pert}$ agit directement sur la force par $K_{\rm res}$ et la boucle commande le moteur en sens compensateur. Après la rampe, la vitesse finale est nulle et le PI de vitesse annule son écart permanent. La consigne de vitesse est donc nulle, ce qui exige un écart de force nul. **Après la mise en charge, la traction reste dans la bande $[39\,;\,41]$ N de l'exigence Id1** (tableau 1) pendant tout le mouvement simulé.

### Q32
#### Solution

**Non pour l'étude perturbée.** Dans la configuration de mesure de la précontrainte, $K$ et $H$ sont immobiles ; le banc ne peut pas reproduire un déplacement relatif prescrit $y_{\rm pert}(t)$ et fournir la mesure correspondante. Il faudrait pouvoir déplacer une attache en suivant une loi connue tout en mesurant l'effort. **Oui pour l'essai non perturbé** : la figure 22 est précisément une comparaison S–L de ce type.

## Bilan

Le dimensionnement conduit à une course utile d'environ **94 mm**. À extrémités fixes, l'énergie cinétique ramenée au moteur et l'énergie du ressort donnent un modèle mécanique sans amortissement visqueux. La boucle de vitesse PI, la boucle de force proportionnelle et la limitation de vitesse permettent de satisfaire en simulation les critères temporels à **40 N**. La validation du suivi d'un échelon sur banc ne vaut pas validation expérimentale du rejet des mouvements de l'utilisateur.
