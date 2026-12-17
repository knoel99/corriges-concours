# Mines-Ponts PSI — Sciences industrielles 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d837ab229915bd3e06feb125d2590c1957f639b7#diff-5023eef5814c676bd719c3513ce06b02281fa2e94bbdf08319224693172d0719) |

## Présentation du sujet

**1. Présentation — Mouvement de roulis et stabilisateur gyroscopique.** L'épreuve dure 4 h, sans calculatrice. Elle étudie la réduction du roulis d'un bateau par un volant d'inertie dont l'axe peut basculer. Les 25 questions portent sur la dynamique du dispositif, la commande hydraulique de son inclinaison, puis le dimensionnement du volant et la gestion de la stabilisation.

On note $\alpha$ le roulis, $\beta$ la rotation de Cardan, $\omega_m$ la vitesse propre du volant et $\Gamma=C_3\omega_m$ son moment cinétique de rotation propre, algébrique.

## 2. Modélisation dynamique du stabilisateur gyroscopique

**2.1. Paramétrage**

### Q1
#### Solution

Pour chaque figure, placer l'axe commun en sortie de feuille. Les deux premiers vecteurs de référence du tableau sont dessinés respectivement vers la droite et vers le haut. Les angles positifs se reportent dans le sens antihoraire.

| Passage | Axe commun orienté | Angles orientés égaux |
|---|---|---|
| $0\to1$ | $\vec x_0=\vec x_1$ | $(\vec y_0,\vec y_1)=(\vec z_0,\vec z_1)=\alpha$ |
| $1\to2$ | $\vec y_1=\vec y_2$ | $(\vec z_1,\vec z_2)=(\vec x_1,\vec x_2)=\beta$ |
| $2\to3$ | $\vec z_2=\vec z_3$ | $(\vec x_2,\vec x_3)=(\vec y_2,\vec y_3)=\gamma$, avec $\dot\gamma=\omega_m$ |

Par composition, $\vec\Omega_{3/0}=\dot\alpha\vec x_1+\dot\beta\vec y_1+\omega_m\vec z_2$. Comme $\vec x_1=\cos\beta\,\vec x_2+\sin\beta\,\vec z_2$ :

$$\boxed{\vec\Omega_{3/0}=\dot\alpha\cos\beta\,\vec x_2+\dot\beta\,\vec y_2+(\omega_m+\dot\alpha\sin\beta)\vec z_2}$$

**2.2. Hypothèses et actions mécaniques**

### Q2
#### Solution

Graphe des liaisons, chaque axe passant par $O$ :

$$0\overset{\text{pivot }\vec x_0}{\longleftrightarrow}1\overset{\text{pivot }\vec y_1}{\longleftrightarrow}2\overset{\text{pivot }\vec z_2}{\longleftrightarrow}3.$$

Actions à ajouter :

- **Eau sur 1** : résultante $\vec R_{\rm eau}$ et moment en $O$ égal à $C_{\rm eau}\vec x_0$.
- **Pesanteur** : poids de 1 en $G_1$ et de 3 en $O$, dirigés suivant $-\vec z_0$ ; poids de 2 négligé.
- **Modulateur entre 1 et 2** : sur 2, résultante $\vec R_h$ et moment en $O$ égal à $C_h\vec y_1$ ; action opposée sur 1.
- **Moteur entre 2 et 3** : couple $C_{\rm mot}\vec z_2$ sur 3 et couple opposé sur 2.

### Q3
#### Solution

C'est le **théorème du moment dynamique en $O$, dans le référentiel galiléen 0, appliqué à $\{1,2,3\}$ et projeté sur $\vec x_0$**. Les actions du moteur et du modulateur sont internes. La liaison pivot avec 0 et les poids n'ont pas de moment suivant l'axe de roulis. Il reste le moment de l'eau, d'où, avec les approximations du sujet :

$$I_b\ddot\alpha+\Gamma\dot\beta=C_{\rm eau}.$$

### Q4
#### Solution

La variable $\hat\alpha=\alpha-\alpha_0$ part de zéro, sans vitesse, et répond à un échelon d'amplitude $-\alpha_0=10^\circ$. Le premier maximum de $\alpha$ vaut environ $7{,}3^\circ$ sur la figure 7. Le dépassement relatif est donc $D_1\simeq0{,}73$, d'où $\xi\simeq0{,}10$ sur l'abaque de l'annexe 3.

La courbe entre définitivement dans la bande $[-0{,}5^\circ,+0{,}5^\circ]$ vers $24\ \mathrm{s}$. L'abaque donne $t_{5\,\%}\omega_0\simeq29$ pour cet amortissement. On en déduit **$\omega_0\simeq1{,}2\ \mathrm{rad\,s^{-1}}$**.

L'identification des coefficients de l'équation libre donne :

$$\boxed{k_b=I_b\omega_0^2}$$

$$\boxed{f_b=2I_b\xi\omega_0}$$

**2.3. Comportement dynamique**

### Q5
#### Solution

On isole $\{2,3\}$ et on écrit le théorème du moment dynamique en $O$ suivant $\vec y_1$. La projection élimine la réaction du pivot $1/2$ ; le moteur est interne, le poids du volant passe par $O$ et l'inertie de 2 est négligée. Le moment extérieur projeté vaut donc $C_h$.

Le volant est de révolution. Son moment cinétique en $O$, dans la base 2, vaut :

$$\vec\sigma_O=A_3\dot\alpha\cos\beta\,\vec x_2+A_3\dot\beta\,\vec y_2+C_3(\omega_m+\dot\alpha\sin\beta)\vec z_2.$$

$O$ étant fixe dans 0, on dérive dans 0, en utilisant le terme de transport $\vec\Omega_{2/0}\times\vec\sigma_O$. Sa projection suivant $\vec y_2$ vaut $(A_3-C_3)\dot\alpha^2\sin\beta\cos\beta-\Gamma\dot\alpha\cos\beta$. Il vient :

$$\boxed{A_3\ddot\beta=C_h+\Gamma\dot\alpha\cos\beta+(C_3-A_3)\dot\alpha^2\sin\beta\cos\beta}$$

### Q6
#### Solution

Au premier ordre autour de l'équilibre, $\cos\beta$ est remplacé par 1 et le terme en $\dot\alpha^2\sin\beta$ est négligé. La vitesse propre $\omega_m$ est constante et grande devant la vitesse de roulis. Ainsi :

$$\boxed{I_g\ddot\beta=C_h+\Gamma\dot\alpha}$$

L'inertie de Cardan est $I_g=A_3$.

### Q7
#### Solution

Le couple appliqué $C_0$ est positif. D'après (1), $\ddot\alpha(0^+)=C_0/I_b>0$, donc $\dot\alpha$ devient positive.

Comme $\Gamma>0$, le couple $\Gamma\dot\alpha$ sur l'axe de Cardan est positif et, d'après (3) avec $C_h=0$, $\ddot\beta$ devient positive.

Il s'ensuit que $\dot\beta>0$ puis que le couple de roulis $-\Gamma\dot\beta$ est négatif.

| Colonne du tableau | Choix à rayer | Choix restant |
|---|---|---|
| Variation de $\alpha$ | Négativement | Positivement |
| Couple gyroscopique sur le Cardan | Négatif | Positif |
| Variation de $\beta$ | Négativement | Positivement |
| Couple gyroscopique sur l'axe du bateau | Positif | Négatif |
| Le couple gyroscopique de roulis s'oppose à $C_0$ | Non | Oui |

### Q8
#### Solution

En remplaçant $\dot\beta$ par $\Gamma\alpha/I_g$ dans l'équation de roulis, on obtient :

$$I_b\ddot\alpha+f_b\dot\alpha+\left(k_b+\frac{\Gamma^2}{I_g}\right)\alpha=C_{\rm mer}.$$

À conditions initiales nulles :

$$\boxed{H(p)=\frac{\alpha(p)}{C_{\rm mer}(p)}=\frac{1}{K+Ap+Bp^2}}$$

avec $K=k_b+\Gamma^2/I_g$, $A=f_b$, $B=I_b$. Les trois coefficients du polynôme du second degré sont strictement positifs : **le transfert de roulis est stable**. Cela ne garantit pas que $\beta$ reste borné pour un couple de mer constant.

### Q9
#### Solution

En régime sinusoïdal établi :

$$\boxed{\alpha(t)=C_0\lvert H(j\omega)\rvert\sin\bigl(\omega t+\arg H(j\omega)\bigr)}$$

Posons $K_\star=k_b$ sans stabilisation et $K_\star=k_b+\Gamma^2/I_g$ avec gyroscope libre. Le calcul à effectuer est :

$$\begin{aligned}
\lvert H(j\omega)\rvert&=\frac{1}{\sqrt{(K_\star-I_b\omega^2)^2+(f_b\omega)^2}},\\
\arg H(j\omega)&=-\arg\bigl(K_\star-I_b\omega^2+jf_b\omega\bigr).
\end{aligned}$$

On lit le gain $g$ en dB et la phase sur la figure 8. Le rapport d'amplitude vaut $10^{g/20}$.

| Configuration | $\omega$ en $\mathrm{rad\,s^{-1}}$ | Rapport en $\mathrm{rad/(N\,m)}$ | Phase |
|---|---:|---:|---:|
| Sans stabilisation | 1 | $10^{-4{,}55}$ | $\simeq-24^\circ$ |
| Sans stabilisation | 10 | $10^{-6{,}78}$ | $\simeq-179^\circ$ |
| Avec stabilisation | 1 | $10^{-6{,}93}$ | $\simeq0^\circ$ |
| Avec stabilisation | 10 | $10^{-6{,}40}$ | $\simeq-4^\circ$ |

À $1\ \mathrm{rad\,s^{-1}}$, le gyroscope libre divise le gain par environ 240. Il déplace la résonance vers les pulsations élevées, ce qui multiplie le gain par environ 2,4 à $10\ \mathrm{rad\,s^{-1}}$.

## 3. Modélisation du régulateur hydraulique

**3.1. Architecture du système**

### Q10
#### Solution

| Fonction | Constituant et flux |
|---|---|
| Distribuer/moduler | Servo-distributeur commandé par le courant $i$ ; il oriente et règle le débit |
| Convertir | Deux vérins : puissance hydraulique convertie en puissance mécanique de translation |
| Transmettre/transformer | Structure articulée : efforts et déplacements des tiges transformés en couple et rotation de l'enceinte |
| Agir | Faire basculer l'axe du volant pour produire le couple gyroscopique de roulis |

Le premier bloc reçoit l'énergie hydraulique de l'alimentation et l'ordre du contrôleur électronique. Les trois flux intermédiaires à inscrire sont, dans l'ordre, l'énergie hydraulique distribuée, l'énergie mécanique de translation et l'énergie mécanique de rotation.

### Q11
#### Solution

La commande $U-$ fait monter le tiroir. La case du bas vient donc en face des orifices fixes. Le rouge part de la sortie reliée à $p_{\rm alim}$ dans cette case et le bleu rejoint celle reliée à $p_{\rm retour}$.

Les deux tiges sortent vers la gauche. Une rotation antihoraire déplace l'attache haute $A$ vers la gauche et l'attache basse $C$ vers la droite. Le vérin $a$ s'allonge et le vérin $b$ se raccourcit.

| Sens de la flèche autour de $O$ | Circuit rouge, depuis l'alimentation | Circuit bleu, vers le retour |
|---|---|---|
| Antihoraire | Fond de $a$ (droite) et côté tige de $b$ (gauche) | Côté tige de $a$ (gauche) et fond de $b$ (droite) |
| Horaire | Côté tige de $a$ (gauche) et fond de $b$ (droite) | Fond de $a$ (droite) et côté tige de $b$ (gauche) |

En position de blocage, les conduites des vérins doivent être obturées.

**3.2. Modélisation des différents constituants**

### Q12
#### Solution

Un **modèle spatial** compatible avec les contacts annoncés comporte le pivot $(O,\vec y_1)$ entre 1 et 2 et, en parallèle, deux branches de vérin. On peut les décrire ainsi, pour $i=a,b$ :

$$1\overset{\text{pivot }\vec y_1}{\longleftrightarrow}4i\overset{\text{pivot glissant axial}}{\longleftrightarrow}3i\overset{\text{rotule}}{\longleftrightarrow}2.$$

Le contact cylindrique avec arrêt axial donne les pivots $(B,\vec y_1)$ pour $4a/1$ et $(D,\vec y_1)$ pour $4b/1$.

Le contact sphérique donne les rotules en $A$ pour $3a/2$ et en $C$ pour $3b/2$.

Sans dispositif antirotation indiqué, le guidage tige-corps est un pivot glissant suivant $(A,\vec x_{3a})$ pour $a$ et $(C,\vec x_{3b})$ pour $b$.

### Q13
#### Solution

La **mobilité utile** est la rotation $\beta$ ; les courses des vérins en dépendent. Il y a **deux mobilités internes**, une rotation axiale libre de tige par vérin. Avec 5 solides mobiles, le nombre d'inconnues statiques des liaisons vaut $5+2(5+4+3)=29$. D'où :

$$\boxed{h=29-6\times5+(1+2)=2}$$

Les deux conditions de montage sont des concordances de cote suivant $\vec y_1$ entre l'enceinte 2 et le bâti 1. Le centre $A$ de la rotule doit être dans le plan de débattement du vérin $a$ passant par $B$.

Le centre $C$ doit être dans le plan du vérin $b$ passant par $D$. Les deux plans sont normaux à $\vec y_1$.

### Q14
#### Solution

On note $\ell=OA=OC$, $D=S\ell$ et $\lambda=V_0/(2BD)$, coefficient de $\dot C_h$ dans (4), où $B$ est ici le paramètre de l'huile. Posons $P_b(p)=I_bp^2+f_bp+k_b$. Les équations à conditions initiales nulles sont :

$$\begin{aligned}
Q&=D\Omega_\beta+\lambda p C_h,\\
I_gp\Omega_\beta&=C_h+\Gamma\Omega_\alpha,\\
P_b(p)\alpha&=C_{\rm mer}-\Gamma\Omega_\beta,\\
\Omega_\alpha&=p\alpha.
\end{aligned}$$

Le schéma du document-réponse utilise le bloc $H_3=-\Gamma$ dans les deux sens, avec une entrée positive au sommateur de roulis et une entrée négative au sommateur de Cardan.

| Bloc | Entrée → sortie | Fonction |
|---|---|---|
| $H_1$ | Débit excédentaire $Q-D\Omega_\beta$ → $C_h$ | $1/(\lambda p)$ |
| $H_2$ | Couple total de Cardan → $\Omega_\beta$ | $1/(I_gp)$ |
| $H_3$ | Vitesse d'un axe → terme de couple sur l'autre | $-\Gamma$ |
| $H_4$ | Couple résultant de roulis → $\Omega_\alpha$ | $p/P_b(p)$ |
| $H_5$ | $\Omega_\alpha$ → $\alpha$ | $1/p$ |
| $H_6$ | $\Omega_\beta$ → débit de déplacement | $D$ |

En amont, $Q=K_{\rm sv}I$. Si un bloc du bateau sort directement l'angle, il vaut $H_4H_5=1/P_b(p)$.

### Q15
#### Solution

Posons $N=1+H_1H_2H_6$. L'élimination de $C_h$ entre $C_h=H_1(Q-H_6\Omega_\beta)$ et $\Omega_\beta=H_2(C_h-H_3\Omega_\alpha)$ donne

$$N\Omega_\beta=H_1H_2Q-H_2H_3\Omega_\alpha.$$

En remplaçant $\Omega_\beta$ dans $\Omega_\alpha=H_4(C_{\rm mer}+H_3\Omega_\beta)$ et en posant $\Delta=N+H_2H_3^2H_4$, on obtient

$$\Delta\alpha=H_4H_5N C_{\rm mer}+H_1H_2H_3H_4H_5Q.$$

Dans la disposition demandée $\alpha=H_b(K_{\rm sv}I-H_a C_{\rm mer})$ :

$$\boxed{H_b=\frac{H_1H_2H_3H_4H_5}{\Delta}}$$

$$\boxed{H_a=-\frac{N}{H_1H_2H_3}}$$

Les signes correspondent au débit orienté de (4). Pour la commande en courant, le sujet donne ensuite directement la polarité du produit $K_{\rm sv}H_b$.

### Q16
#### Solution

Le modèle retenu sur $]0;10\ \mathrm{rad\,s^{-1}}]$ est un **second ordre sous-amorti**.

$$\boxed{G(p)=\frac{K}{1+2\xi p/\omega_0+(p/\omega_0)^2}}$$

La figure 9 présente un plateau initial, un pic, puis une pente proche de $-40\ \text{dB/décade}$ et une phase évoluant vers $-180^\circ$.

Le plateau à $g_0$ dB donne le gain statique positif $K=10^{g_0/20}$, exprimé en $\mathrm{rad\,A^{-1}}$. La phase $-90^\circ$ repère $\omega_0$ ; à cette pulsation, $\xi=K/(2\lvert G(j\omega_0)\rvert)$.

### Q17
#### Solution

Le schéma à retour négatif est défini par les signaux suivants :

```text
                           Cmer → [Ha] ──┐
                                         ↓ (−)
αc ──(+)→ Σ1 ── ε → [C] ── I → [Ksv] ─Q→ Σ2 ─Qe→ [Hb] ──┬→ α
          ↑ (−)                                         │
          └──────────── mesure ← [Kcapt] ───────────────┘
```

$$\begin{aligned}
\varepsilon&=\alpha_c-K_{\rm capt}\alpha,\\
I&=C(p)\varepsilon,\\
Q&=K_{\rm sv}I,\\
Q_e&=Q-H_a(p)C_{\rm mer},\\
\alpha&=H_b(p)Q_e.
\end{aligned}$$

**Entrée de commande :** $\alpha_c$. **Entrée perturbatrice :** $C_{\rm mer}$. Le retour de $\alpha$ par la centrale inertielle de gain $K_{\rm capt}=1$ aboutit à l'entrée négative du premier comparateur.

### Q18
#### Solution

Avec $C=K_p$ et $K=K_{\rm sv}K_b=2\ \mathrm{rad\,A^{-1}}$, le polynôme caractéristique en boucle fermée, rendu unitaire, est :

$$p^2+2\xi\omega_0p+\omega_0^2(1+KK_p).$$

Pour **tout gain proportionnel positif**, ses deux pôles ont une partie réelle strictement négative. Si « quelle que soit la valeur » inclut des gains signés, la condition exacte est **$1+KK_p>0$**, soit $K_p>-0{,}5\ \mathrm{A\,rad^{-1}}$ ; l'affirmation ne vaut pas sur tout $\mathbb R$.

### Q19
#### Solution

Sans perturbation, $\varepsilon=\alpha_c/(1+K_pG)$. Pour $K_p>0$, la FTBO $K_pG$ est de classe zéro et de gain statique $KK_p$. La boucle fermée étant stable d'après Q18, le théorème de la valeur finale donne, pour l'échelon demandé,

$$\boxed{\varepsilon_\infty=\frac{\alpha_{c0}}{1+KK_p}}$$

L'erreur relative $\lvert\varepsilon_\infty/\alpha_{c0}\rvert$ doit être inférieure ou égale à $0{,}05$. Pour les gains stables, cela impose $1+KK_p\geq20$, d'où

$$\boxed{K_{p,\min}=\frac{19}{K}=9{,}5\ \mathrm{A\,rad^{-1}}}$$

### Q20
#### Solution

Pour $C(p)=K_p(1+a\tau p)/(1+\tau p)$, les cassures sont $\omega_z=1/(a\tau)$ puis $\omega_p=1/\tau$. Le gain asymptotique en dB est :

| Intervalle | Gain asymptotique | Pente |
|---|---|---|
| $\omega<\omega_z$ | $20\log_{10}K_p$ | 0 |
| $\omega_z<\omega<\omega_p$ | $20\log_{10}K_p+20\log_{10}(\omega/\omega_z)$ | $+20\ \text{dB/décade}$ |
| $\omega>\omega_p$ | $20\log_{10}(aK_p)$ | 0 |

Le module réel raccorde progressivement les deux plateaux. La phase asymptotique en marches vaut successivement $0^\circ$, $+90^\circ$, $0^\circ$. Les courbes réelles sont définies par :

$$\begin{aligned}
\lvert C(j\omega)\rvert&=K_p\sqrt{\frac{1+(a\tau\omega)^2}{1+(\tau\omega)^2}},\\
\phi_C(\omega)&=\arctan(a\tau\omega)-\arctan(\tau\omega).
\end{aligned}$$

La phase réelle forme une bosse positive. Au centre logarithmique $\omega_* =1/(\sqrt a\,\tau)$ :

$$\boxed{\lvert C(j\omega_*)\rvert=K_p\sqrt a}$$

$$\boxed{\phi_C(\omega_*)=\phi_{\max}=\arcsin\left(\frac{a-1}{a+1}\right)}$$

Allures en abscisse logarithmique. Pour le gain, $g_0=20\log_{10}K_p$ et $g_\infty=20\log_{10}(a K_p)$. Les deux tracés passent par $20\log_{10}(K_p\sqrt a)$ à $\omega_*$.

```text
Gain (dB)        Asymptotique                  Réel
g∞          │                     ──────  │                    ╭──────
            │                   ╱         │                 ╭──╯
            │                ╱            │               ╭─╯
            │             ╱               │            ╭──╯
g₀          │───────────╱                 │────────────╯
            └───────────┴────┴────┴───→   └───────────┴────┴────┴───→ log ω
                       ωz   ω*   ωp                  ωz   ω*   ωp

Phase (°)        Asymptotique                  Réelle
90°         │           ┌─────────┐       │
φmax        │           │         │       │                ╭╮
            │           │         │       │             ╭──╯╰──╮
0°          │───────────┘         └─────  │─────────────╯      ╰──────
            └───────────┴────┴────┴───→   └───────────┴────┴────┴───→ log ω
                       ωz   ω*   ωp                  ωz   ω*   ωp
```

### Q21
#### Solution

À $\omega_c=10\ \mathrm{rad\,s^{-1}}$, il faut $\arg(CG)=-120^\circ$. Sur le Bode du document-réponse, la phase de $G$ est voisine de $-180^\circ$, ce qui donne une avance d'environ $60^\circ$. Pour $r=\omega_c/\omega_0>1$, le modèle affine cette lecture.

$$\arg G(j\omega_c)=-180^\circ+\arctan\left(\frac{2\xi r}{r^2-1}\right)\simeq-178{,}6^\circ.$$

En centrant l'avance sur la coupure, **$\phi_{\max}\simeq58{,}6^\circ$**. Les réglages se déduisent successivement de la phase, de $\omega_*=\omega_c$, puis du module unité de la FTBO.

$$\begin{aligned}
a&=\frac{1+\sin\phi_{\max}}{1-\sin\phi_{\max}},\\
\tau&=\frac{1}{\omega_c\sqrt a},\\
K_p&=\frac{1}{\sqrt a\,\lvert G(j\omega_c)\rvert}.
\end{aligned}$$

### Q22
#### Solution

Sur la figure 11, sept périodes séparent les maxima situés vers $52{,}2$ et $96{,}2\ \mathrm{s}$. On obtient $T\simeq6{,}3\ \mathrm{s}$, donc **$\omega_{\rm mer}=2\pi/T\simeq1\ \mathrm{rad\,s^{-1}}$**.

À cette pulsation, la figure 10 donne environ $-112\ \mathrm{dB}$ avec la régulation, soit **$10^{-5{,}6}\ \mathrm{rad/(N\,m)}$**.

Pour le bateau sans stabilisateur, on utilise le diagramme de gauche de la figure 8. Le renvoi à la figure 12 dans la question est une coquille. On y lit environ $-91\ \mathrm{dB}$, soit $10^{-4{,}55}\ \mathrm{rad/(N\,m)}$. L'écart de $21\ \mathrm{dB}$ donne un rapport d'environ $0{,}09$. Le pic de résonance du bateau vers $1{,}2\ \mathrm{rad\,s^{-1}}$ est fortement réduit et les deux gains se rapprochent en haute fréquence.

Sur la figure 11, la demi-excursion crête à crête vaut environ $34^\circ$ avant l'activation à $40\ \mathrm{s}$ et $2{,}7^\circ$ en régime établi après activation. On lit ainsi **$A_{\rm avec}/A_{\rm sans}\simeq2{,}7/34\simeq0{,}08$**, en accord avec l'ordre de grandeur donné par les diagrammes de Bode.

## 4. Mise en œuvre du système

**4.1. Dimensionnement du volant d'inertie et de la motorisation**

### Q23
#### Solution

Sans pertes et sans autre rotation, la puissance mécanique vaut $C_{\rm mot}\omega_m$. Le théorème du moment dynamique sur l'axe du volant donne $C_{\rm mot}=C_3\dot\omega_m$. Le couple est constant, le départ se fait au repos :

$$\begin{aligned}
C_{\rm mot}&=\frac{P_{\max}}{\omega_{m,\max}}=2{,}0\ \mathrm{N\,m},\\
\dot\omega_m&=\frac{\omega_{m,\max}}{T_{\max}}=0{,}50\ \mathrm{rad\,s^{-2}},\\
C_3&=\frac{P_{\max}T_{\max}}{\omega_{m,\max}^2}=4{,}0\ \mathrm{kg\,m^2}.
\end{aligned}$$

Pour le cylindre plein, $C_3=MR^2/2$ avec $M=\rho\pi R^2 h$. Avec le choix $h=R/3$, on obtient $C_3=\rho\pi R^5/6$. Ainsi :

$$\boxed{R=\left(\frac{6C_3}{\rho\pi}\right)^{1/5}\simeq0{,}25\ \mathrm m}$$

$$\boxed{h=R/3\simeq0{,}083\ \mathrm m}$$

**4.2. Gestion du système**

### Q24
#### Solution

| Situation | Zone d'affichage | ONOFF | STAB | Barre de progression visible |
|---|---|---|---|---|
| S1 | Courbe | Gris | Caché | Non |
| S2 | Courbe | Bleu | Caché | Oui |
| S3 | Courbe | Bleu | Gris | Oui |
| S4 | Courbe | Bleu | Bleu | Oui |
| S5 | Courbe | Bleu | Gris | Non |
| S6 | Cadran | Bleu | Bleu | Non |
| S7 | Cadran | Gris | Caché | Non |

Entourer les **deux appuis impossibles sur STAB**. Celui entre S2 et S3 précède la mise à disposition de STAB après 25 min. Celui entre S6 et S7 suit l'appui sur ONOFF, qui masque STAB lors de l'initialisation de l'écran.

### Q25
#### Solution

Après dix minutes d'arrêt, le volant a encore une vitesse résiduelle. On remplace les deux temporisations de l'annexe 4 par des transitions déclenchées lors d'une nouvelle mesure du capteur.

| Transition | Temporisation d'origine | Garde sur la mesure |
|---|---|---|
| Stabilisation – Attente → Choix stabilisation | 25 min | $[\lvert\omega_{m,\rm mes}\rvert\geq\omega_{\rm stab}]$, au seuil de disponibilité de STAB |
| Lancement volant → Vitesse maximale atteinte | 35 min | $[\lvert\omega_{m,\rm mes}\rvert\geq\omega_{m,\max}]$ |

Une première lecture du capteur dès le nouvel appui sur ONOFF permet de franchir immédiatement une transition dont le seuil est déjà atteint. Les lectures suivantes servent à détecter les seuils encore à atteindre pendant l'accélération.

## Bilan

Sans action hydraulique, le couplage gyroscopique ajoute au roulis une raideur apparente $\Gamma^2/I_g$, sans ajouter de frottement. La commande hydraulique agit sur la vitesse de Cardan et donc sur le couple opposé aux vagues. Pour le modèle de commande adopté, le gain proportionnel minimal imposé par la précision est $9{,}5\ \mathrm{A\,rad^{-1}}$ ; le réglage en phase fixe ensuite la forme du correcteur. Le prédimensionnement conduit à un volant de rayon voisin de 25 cm et de hauteur voisine de 8,3 cm.
