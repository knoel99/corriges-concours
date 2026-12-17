# Centrale-Supélec PSI — Sciences industrielles 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrices autorisées. Le robot esclave doit reproduire le geste du chirurgien **par rapport à l'organe**, alors que ses capteurs mesurent des positions articulaires par rapport au robot. La consigne associe donc le geste demandé et le mouvement respiratoire estimé.

Les 34 questions portent successivement sur le spectre de la respiration et la précision requise, la cinématique et la dynamique de l'axe motorisé, le rejet d'un couple perturbateur, puis l'anticipation du mouvement respiratoire. Pour les essais dont l'extraction conserve les graduations mais pas les courbes, on distingue les valeurs calculées des lectures expérimentales.

## Partie I — Analyse des propriétés des signaux physiologiques

**I.A — Analyse des propriétés des signaux des mouvements physiologiques**

### Q1
#### Solution

Le déplacement est **quasi périodique, millimétrique et non purement sinusoïdal**. L'analyse spectrale donnée dans le sujet caractérise un motif de période $T_1=1/f_1\simeq4{,}17\ \mathrm{s}$, avec une deuxième harmonique notable. Les exigences 1.3.1 et 1.3.2 se complètent ainsi :

| Composante retenue | Fréquence | Amplitude |
|---|---:|---:|
| Fondamentale | 0,24 Hz | 2,94 mm |
| Deuxième harmonique | 0,48 Hz | 1,30 mm |

La commande doit reproduire les deux composantes **en amplitude et en phase** : un retard de l'outil sur l'organe crée un écart même si les amplitudes sont égales.

### Q2
#### Solution

La somme définissant $\widehat S(f_n)$ est le produit de la ligne $L_n$ par la colonne $V_s$. Le coefficient de l'échantillon d'indice $k$, pour $0\leq k<N$, est

$$\boxed{l_k(f_n)=\frac{1}{N}\exp(-\mathrm{i}2\pi f_n kT_e)}$$

Ainsi $\widehat S(f_n)=L_nV_s$, avec $L_n$ de dimension $1\times N$.

### Q3
#### Solution

On empile les lignes correspondant aux fréquences successives :

$$M=\begin{pmatrix}L_0\\L_1\\\vdots\\L_{N_f-1}\end{pmatrix}.$$

La matrice $M$ est de dimension $N_f\times N$ et **$S_p=MV_s$** est une colonne à $N_f$ éléments.

### Q4
#### Solution

La ligne $n$ sélectionne la fréquence et la colonne $m$ l'instant d'échantillonnage. Pour $0\leq n<N_f$ et $0\leq m<N$ :

$$\boxed{a_{n,m}=\frac{1}{N}\exp(-\mathrm{i}2\pi f_n mT_e)}$$

### Q5
#### Solution

Le produit de la colonne $E_f$ par la ligne $t_k$ a pour coefficient $f_n mT_e$ en position $(n,m)$. Avec l'exponentielle **coefficient par coefficient** du sujet :

$$\boxed{M=\frac{1}{N}\exp\!\left(-\mathrm{i}2\pi E_f t_k\right)}$$

### Q6
#### Solution

```python
import numpy as np

def calculSpectre(Signal:np.ndarray, Nf:int, fmax:float, Te:float) -> np.ndarray:
    s = np.asarray(Signal).reshape(-1)
    t = Te * np.arange(s.size)
    f = np.linspace(0.0, fmax, Nf)
    M = np.exp(-2j * np.pi * f[:, None] * t[None, :]) / s.size
    return 2 * np.abs(M @ s)
```

La fonction renvoie les $2|\widehat S(f_n)|$ demandés. Si l'on souhaite la **valeur moyenne** du signal, elle vaut $\widehat S(0)$, sans facteur deux.

**I.B — Cahier des charges partiel de la chaine d'asservissement en position du robot esclave**

### Q7
#### Solution

Comme $\varepsilon=Z^*-Z$ dans le domaine de Laplace, $H=1-F$, soit

$$\boxed{H(p)=\frac{p^2+2\xi\omega_0p}{p^2+2\xi\omega_0p+\omega_0^2}}$$

En régime sinusoïdal établi :

$$\varepsilon_2=A_2|H(\mathrm{i}\omega_2)|.$$

$$\Theta_2=\Phi_2+\arg H(\mathrm{i}\omega_2)\pmod{2\pi}.$$

### Q8
#### Solution

Pour $\omega/\omega_0\ll1$ et $\xi>0$ fixé, le dénominateur a pour terme dominant $\omega_0^2$ et le numérateur $2\xi\omega_0\mathrm{i}\omega$. Ainsi $|H(\mathrm{i}\omega)|\simeq K\omega$ avec **$K=2\xi/\omega_0$**, en secondes. Il vient

$$\boxed{\varepsilon_2\simeq A_2\frac{2\xi\omega_2}{\omega_0}}$$

### Q9
#### Solution

La condition $\varepsilon_2/A_2<10^{-2}$ impose, dans l'approximation précédente,

$$\omega_0>200\xi\omega_2.$$

Avec $\xi=1$ et $\omega_2=2\pi\times0{,}48\simeq3{,}02\ \mathrm{rad\,s^{-1}}$, la valeur limite est **$\omega_{0\min}\simeq6{,}03\times10^2\ \mathrm{rad\,s^{-1}}$**. Même en distinguant la bande passante à $-3$ dB de la pulsation propre, on a pour $\xi=1$ :

$$\omega_{\mathrm{BP}}=\omega_0\sqrt{\sqrt{2}-1}.$$

Il faudrait donc une bande passante d'environ $388\ \mathrm{rad\,s^{-1}}$ au minimum, **incompatible avec la limite de $30\ \mathrm{rad\,s^{-1}}$** de l'exigence 1.2.3.

## Partie II — Analyse géométrique et élaboration du modèle dynamique du robot esclave

**II.A — Vérification de la capabilité du robot esclave**

### Q10
#### Solution

L'exigence 1.3.3 est formulée **par composante** : la résolution ne doit pas dépasser $1\,\%$ de l'amplitude à suivre. Les limites sont $29{,}4\ \mu\mathrm{m}$ pour la fondamentale et $13{,}0\ \mu\mathrm{m}$ pour la deuxième harmonique. Pour satisfaire les deux :

$$\boxed{s_{\max}=10^{-2}\min(A_1,A_2)=13\ \mu\mathrm{m}}$$

C'est une valeur plafond ; on choisit une résolution inférieure pour une inégalité stricte. Une lecture de l'amplitude globale du signal temporel demanderait les extrema de la **courbe** de la figure 4, et non les bornes de son axe vertical. Elle ne remplace pas le critère par harmonique.

### Q11
#### Solution

Posons $h=p/(2\pi)$, où $p$ désigne ici le pas de la vis. Pour un filet à droite, la translation de l'écrou par rapport à la vis est $h$ fois **l'angle de l'écrou par rapport à la vis**. Cet angle varie de $-\theta_{83}$, puisque l'écrou 4 ne tourne pas par rapport à 3. D'où

$$\boxed{\lambda(t)=\lambda_0-h\theta_{83}(t)}$$

En ajoutant $\overrightarrow{BC}$ et $\overrightarrow{CD}$ et en utilisant $\vec z_4=\vec z_3$ :

$$\boxed{\overrightarrow{BD}=l_3\vec y_3+\bigl(l_4+\lambda_0-h\theta_{83}(t)\bigr)\vec z_3}$$

### Q12
#### Solution

Dans la base de 2 primée, $\vec y_3=-\sin\theta_{32}\,\vec x'_2+\cos\theta_{32}\,\vec y'_2$, et $\vec z_3=\vec z'_2$. Les coordonnées exactes puis leur expression au premier ordre sont

$$
\begin{pmatrix}x_D\\y_D\\z_D\end{pmatrix}
=
\begin{pmatrix}-l_3\sin\theta_{32}\\l_3\cos\theta_{32}\\l_4+\lambda_0-h\theta_{83}\end{pmatrix}
\simeq
\begin{pmatrix}-l_3\theta_{32}\\l_3\\l_4+\lambda_0-h\theta_{83}\end{pmatrix}.
$$

### Q13
#### Solution

Au premier ordre autour de $\theta_{32}=0$, les résolutions sont $s_X=l_3s_{\rm capteur}$, $s_Y=0$ et $s_Z=h s_{\rm capteur}$. La composition prescrite donne

$$\boxed{s_D=3s_{\rm capteur}\sqrt{l_3^2+h^2}}$$

Avec $l_3=0{,}92\ \mathrm{m}$ et $h=0{,}00063/(2\pi)\ \mathrm{m\,rad^{-1}}$, la résolution angulaire limite est

$$\boxed{s_{\rm capteur,max}=\frac{s_{\max}}{3\sqrt{l_3^2+h^2}}\simeq4{,}7\times10^{-6}\ \mathrm{rad}}$$

**II.B — Détermination et vérification du modèle dynamique du robot esclave**

**II.B.1 — Vérification du fonctionnement du réducteur 9**

### Q14
#### Solution

Dans la convention de transmission du sujet, la puissance fournie au bras est $C_{73}\dot\theta_{32}=\eta_9 C_{m2}\dot\theta_{72}$. Avec le rapport de vitesses $r_9$ donné :

$$\boxed{\vec C_{73}=\frac{\eta_9}{r_9}C_{m2}\vec z'_2=3{,}12\,C_{m2}\vec z'_2}$$

### Q15
#### Solution

La caractéristique prévue est une droite passant par l'origine, de pente **$3{,}12$** ; à $10\ \mathrm{N\,m}$ en entrée correspondraient $31{,}2\ \mathrm{N\,m}$ en sortie. Il faut comparer $\Delta C_{73}/\Delta C_{m2}$ à cette pente. Le tracé de la figure 9 n'est pas restitué. **Une pente compatible validerait le rapport $\eta_9/r_9$, pas les deux valeurs séparément.** Pour les distinguer, il faut aussi mesurer le rapport des vitesses.

**II.B.2 — Élaboration du modèle dynamique d'un axe du robot esclave**

### Q16
#### Solution

Les NI-AM de la figure A sont ceux du modèle spatial :

| Classes | Liaison ou transmission | NI-AM |
|---|---|---:|
| 1–2 | Pivot en $A$, d'axe $\vec z_1$ | 5 |
| 1–6 | Pivot en $M$, d'axe $\vec z_1$ | 5 |
| 6–2 | Contact des roues, roulement sans glissement modélisé sur le graphe | 1 |
| 2–3 | Pivot en $B$, d'axe $\vec z'_2$ | 5 |
| 2–7 | Pivot en $N$, d'axe $\vec z'_2$ | 5 |
| 7–3 | Réducteur 9 | 1 |
| 3–4 | Glissière de direction $\vec z_3$ | 5 |
| 3–8 | Pivot en $P$, d'axe $\vec z_3$ | 5 |
| 8–4 | Hélicoïdale en $P$, d'axe $\vec z_3$ | 5 |
| 4–5 | Pivot en $C$, d'axe $\vec z_4$ | 5 |

Aux actions de liaison s'ajoutent les couples moteurs sur **6, 7 et 8**, respectivement $C_{m1}\vec z_1$, $C_{m2}\vec z'_2$ et $C_{m3}\vec z_3$, avec les réactions opposées sur les supports **1, 2 et 3**. Les poids retenus sont $-m_3g\vec z_0$ en $G_3$ et $-m_4g\vec z_0$ en $G_4$. La table est maintenue par le bâti ; l'action de l'organe sur 5 et les autres poids sont négligés.

### Q17
#### Solution

Isoler **l'ensemble $\{3,4,5,8\}$** et appliquer le théorème du moment dynamique en $B$ fixe, en projection sur $\vec z_3$. Les actions de la vis et de la glissière sont internes ; la liaison pivot en $B$ n'exerce pas de moment suivant son axe. Restent le couple transmis $C_{73}$ et les moments des poids de 3 et 4. Calculer le moment dynamique projeté de ces deux solides pour le mouvement imposé, en déduire $C_{73}$ puis **$C_{m2}=(r_9/\eta_9)C_{73}$**.

### Q18
#### Solution

On dérive $\overrightarrow{BG_4}=l_3\vec y_3+(\lambda+b_4)\vec z_3$ dans le repère fixe. Comme $B$ et $\vec z_3$ sont fixes et que $\dot{\vec y}_3=-\dot\theta_{32}\vec x_3$ :

$$\boxed{\vec V_{G_4,4/1}=-l_3\dot\theta_{32}\vec x_3+\dot\lambda\vec z_3}$$

### Q19
#### Solution

L'angle initial est nul. Sur la seconde d'essai représentée, l'aire sous le trapèze de vitesse est inférieure à celle du rectangle de hauteur $0{,}08\ \mathrm{rad\,s^{-1}}$ de la figure 10. Ainsi $|\theta_{32}|\lesssim0{,}08\ \mathrm{rad}$, soit moins de $5^\circ$. L'écart de $\cos\theta_{32}$ à 1 est au plus de l'ordre de $0{,}0032$ et $|\sin\theta_{32}|\lesssim0{,}08$. **Les approximations d'ordre zéro proposées sont cohérentes sur ce mouvement.**

### Q20
#### Solution

Le moment cinétique en $B$ projeté sur $\vec z_4$ vaut $J_4\dot\theta_{32}$ augmenté de la projection de $\overrightarrow{BG_4}\wedge m_4\vec V_{G_4,4/1}$, soit $m_4l_3^2\dot\theta_{32}$. Le point de réduction $B$ et l'axe de projection sont fixes dans 1 ; on peut donc dériver cette projection :

$$\boxed{\vec\delta_{B,4/1}\cdot\vec z_4=(J_4+m_4l_3^2)\ddot\theta_{32}}$$

### Q21
#### Solution

Le solide 3 contribue pour $J_3\ddot\theta_{32}$, puisque $J_3$ est donné **en $B$**. Le moment projeté des poids vaut $g(m_3a_3+m_4l_3)(\vec z_0\cdot\vec x_3)$. Pour les petites rotations considérées, $\vec x_3\simeq\vec x'_2=\vec x_2$ ; sa composante verticale est $\sin\alpha_1\sin\theta_{21}$. Le bilan s'écrit

$$\boxed{J_{\rm eq}\ddot\theta_{32}=A C_{m2}+C_r}$$

| Coefficient | Expression | Application numérique |
|---|---|---:|
| $J_{\rm eq}$ | $J_3+J_4+m_4l_3^2$ | $16{,}4\ \mathrm{kg\,m^2}$ |
| $A$ | $\eta_9/r_9$ | $3{,}12$ |
| $C_r$ | $g(m_3a_3+m_4l_3)\sin\alpha_1\sin\theta_{21}$ | $+148\ \mathrm{N\,m}$ |

On a pris $g=9{,}81\ \mathrm{m\,s^{-2}}$. Le signe de $C_r$ est **positif** dans cette configuration : à vitesse constante, le couple moteur théorique est négatif.

### Q22
#### Solution

Notons $C_0$ le couple moteur sur le palier de **vitesse** et $C_+$ son niveau sur une rampe d'accélération $a_+=\Delta\dot\theta_{32}/\Delta t$. Les deux bilans donnent

$$\boxed{C_r^{\rm exp}=-A C_0}$$

$$\boxed{J_{\rm eq}^{\rm exp}=A\frac{C_+-C_0}{a_+}}$$

La décélération fournit le même calcul avec sa pente signée. L'échelle des couples de la figure 10 va de $-55{,}5$ à $-50{,}5\ \mathrm{N\,m}$ : pour un palier dans ce cadre, $C_r^{\rm exp}$ est compris entre environ **158 et 173 N·m**. Les niveaux et la pente de la rampe ne sont pas lisibles ; il n'en découle pas de valeur expérimentale précise de l'inertie.

### Q23
#### Solution

En utilisant $\ddot\theta_{32}=r_9\ddot\theta_{72}$ et en laissant un coefficient unité devant $C_{m2}$, on obtient sur l'arbre 7 :

$$\frac{r_9^2}{\eta_9}J_{\rm eq}\ddot\theta_{72}
=C_{m2}+\frac{r_9}{\eta_9}C_r.$$

L'inertie **effective dans cette équation moteur** vaut $1{,}31\ \mathrm{kg\,m^2}$ et le couple de charge signé $+47{,}5\ \mathrm{N\,m}$. L'inertie ramenée au seul sens de l'énergie cinétique est $r_9^2J_{\rm eq}=1{,}02\ \mathrm{kg\,m^2}$ : dans cette seconde convention, le rendement est traité séparément.

Expérimentalement, le couple de charge ramené vaut $-C_0$, entre $50{,}5$ et $55{,}5\ \mathrm{N\,m}$ d'après le cadre du relevé. **Le signe et l'ordre de grandeur concordent**, avec un écart de l'ordre de 6 à 17 % par rapport à la prévision. L'inertie effective expérimentale serait $(r_9^2/\eta_9)J_{\rm eq}^{\rm exp}$. Les inerties négligées, les pertes de transmission, l'approximation du moment de pesanteur et les incertitudes de lecture limitent l'accord attendu. **La validation quantitative de l'inertie exige les tracés de la figure 10.**

## Partie III — Définition et analyse de la chaine d'asservissement du robot esclave

**III.A — Calcul d'un correcteur et analyse partielle des performances de la chaine d'asservissement**

### Q24
#### Solution

À conditions initiales nulles, le procédé couple-position est **$T(p)=1/(J_{\rm eq}p^2)$**. En l'absence de perturbation, le couple de commande est $K_1(Q_j^*-Q_j)-K_2pQ_j$. Il en résulte

$$
\begin{aligned}
F_j(p)&=\frac{K_1}{J_{\rm eq}p^2+K_2p+K_1}\\
&=\frac{\omega_0^2}{p^2+2\xi\omega_0p+\omega_0^2}.
\end{aligned}
$$

L'identification donne **$K_1=J_{\rm eq}\omega_0^2$** et **$K_2=2\xi J_{\rm eq}\omega_0$**.

### Q25
#### Solution

À consigne nulle, la perturbation entre additivement dans le bilan de couple. D'où

$$\boxed{D(p)=\frac{1}{J_{\rm eq}(p^2+2\xi\omega_0p+\omega_0^2)}}$$

La boucle est stable pour les gains positifs retenus. Pour un échelon $C_{\rm ext0}$, la position finale varie de $D(0)C_{\rm ext0}$. L'écart consigne moins sortie vaut donc

$$\boxed{\varepsilon_\infty=-\frac{C_{\rm ext0}}{J_{\rm eq}\omega_0^2}}$$

**L'exigence 5.1.2 n'est pas satisfaite** pour une perturbation constante non nulle.

**III.B — Amélioration des performances par compensation du couple de perturbation**

### Q26
#### Solution

La figure B se complète par les trois branches suivantes :

| Entrées du sommateur | Bloc après le sommateur | Sortie |
|---|---|---|
| $+C_j$, $+C_{\rm ext}$ | $T(p)$, procédé réel | $Q_j$ |
| $+C_j$, $+\widehat C_{\rm ext}$ | $T(p)$, modèle | $\widehat Q_j$ |
| $+Q_j$, $-\widehat Q_j$ | $K(p)$ | $\widehat C_{\rm ext}$ |

**La sortie de $K$ est rebouclée sur l'entrée positive du modèle**, et non à la place du vrai couple extérieur dans le procédé.

### Q27
#### Solution

En soustrayant les deux sorties, la contribution du couple moteur commun disparaît :

$$Q_j-\widehat Q_j=T(C_{\rm ext}-\widehat C_{\rm ext}).$$

Ainsi $\widehat C_{\rm ext}=KT(C_{\rm ext}-\widehat C_{\rm ext})$. C'est le retour unitaire négatif de la figure 13, de transfert

$$\boxed{\frac{\widehat C_{\rm ext}}{C_{\rm ext}}=\frac{KT}{1+KT}}$$

### Q28
#### Solution

Prenons **$K(p)=K'_1+K'_2p$**. Le polynôme caractéristique normalisé est $p^2+(K'_2/J_{\rm eq})p+K'_1/J_{\rm eq}$. Pour $\omega'_0=5\omega_0$ :

$$\boxed{K'_1=25J_{\rm eq}\omega_0^2}$$

$$\boxed{K'_2=10\xi J_{\rm eq}\omega_0}$$

Avec $\xi=1$, les deux pôles valent $-5\omega_0$. Le transfert du couple vers l'erreur d'estimation vaut

$$\frac{C_{\rm ext}-\widehat C_{\rm ext}}{C_{\rm ext}}
=\frac{p^2}{(p+5\omega_0)^2}.$$

Son gain statique est nul et il est stable : **l'erreur finale d'estimation d'un couple constant est nulle**.

### Q29
#### Solution

À consigne nulle, le procédé reçoit le couple résiduel $C_{\rm ext}-\widehat C_{\rm ext}$ et la correction $-(K_1+K_2p)Q_j$. D'où

$$\boxed{\frac{Q_j}{C_{\rm ext}}=\frac{T}{[1+(K_1+K_2p)T](1+KT)}}$$

Avec les gains calculés et $\xi=1$, ce transfert s'écrit

$$\frac{Q_j}{C_{\rm ext}}=\frac{p^2}{J_{\rm eq}(p+\omega_0)^2(p+5\omega_0)^2}.$$

Le polynôme caractéristique est **$(p+\omega_0)^2(p+5\omega_0)^2$**. Les quatre pôles sont à partie réelle négative. Le transfert a un gain statique nul : **la compensation est stable dans le modèle et l'écart permanent dû au couple constant est nul**.

## Partie IV — Analyse des performances vis-à-vis des mouvements respiratoires

### Q30
#### Solution

L'approximation donnée conduit à $\varepsilon_k\simeq0{,}066\,\omega_k B_k$ en amplitude :

| Fréquence | $\varepsilon_k/B_k$ | Amplitude de l'écart pour $B_k$ entre 0,04 et 0,09 rad |
|---|---:|---:|
| $0{,}24\ \mathrm{Hz}$ | $0{,}0995$ | $4{,}0$ à $9{,}0\ \mathrm{mrad}$ |
| $0{,}48\ \mathrm{Hz}$ | $0{,}199$ | $8{,}0$ à $17{,}9\ \mathrm{mrad}$ |

Avec l'affectation des amplitudes angulaires proportionnelle aux amplitudes cartésiennes, $B_1\simeq0{,}09$ et $B_2\simeq0{,}04\ \mathrm{rad}$, on trouve respectivement **$9{,}0$ et $8{,}0\ \mathrm{mrad}$**. Indépendamment de cette affectation, **les erreurs relatives, près de 10 % et 20 %, excèdent 1 %**.

### Q31
#### Solution

Pour un suivi idéal, le procédé doit recevoir $c_j(t)=J_{\rm eq}\ddot q_j^*(t)$. Le terme proportionnel est nul mais le retour de vitesse subsiste : $c_u(t)=-K_2\dot q_j^*(t)$. Comme $c_j=c_u+c_a$, il faut

$$\boxed{c_a(t)=J_{\rm eq}\ddot q_j^*(t)+K_2\dot q_j^*(t)}$$

### Q32
#### Solution

Le transfert d'anticipation idéal est **$K_a(p)=J_{\rm eq}p^2+K_2p$**. Par le bilan à l'entrée du procédé :

$$
\begin{aligned}
F(p)&=\frac{(K_1+K_a)T}{1+(K_1+K_2p)T}\\
&=\frac{K_1+K_2p+J_{\rm eq}p^2}{J_{\rm eq}p^2+K_2p+K_1}\\
&=1.
\end{aligned}
$$

**L'écart est nul pour le modèle nominal à conditions initiales concordantes**, en particulier pour une consigne sinusoïdale. Un écart initial suit la dynamique homogène stable de la boucle de position.

### Q33
#### Solution

L'anticipation est calculée uniquement sur la consigne respiratoire connue. La dérivation analytique de ses deux composantes donne

$$\boxed{c_a(t)=\sum_{k=1}^{2} B_k\left[K_2\omega_k\cos(\omega_kt+\theta_k)-J_{\rm eq}\omega_k^2\sin(\omega_kt+\theta_k)\right]}$$

On ne dérive donc pas numériquement la mesure de position pour construire ce signal, ni l'échelon de changement du point de fonctionnement.

**Question de synthèse**

### Q34
#### Solution

- **Changement du point de fonctionnement (figure 18).** Pour un saut de $0{,}3\ \mathrm{rad}$, la bande à 5 % est de $\pm0{,}015\ \mathrm{rad}$ autour de la valeur finale. Avec $\xi=1$ et $\omega_0\simeq30\ \mathrm{rad\,s^{-1}}$, l'écart indiciel normalisé vaut $(1+\omega_0t)e^{-\omega_0t}$. Le temps de réponse **prévu** est $4{,}74/\omega_0\simeq0{,}158\ \mathrm{s}$, sans dépassement et sans écart final : il satisfait la limite de $0{,}2\ \mathrm{s}$. Le temps mesuré serait l'instant d'entrée définitive dans la bande, compté depuis le saut ; le trait de la réponse n'est pas lisible dans l'extraction.
- **Suivi respiratoire (figure 19).** L'échelle de l'erreur est de $\pm100\ \mu\mathrm{rad}$. Pour une trace contenue dans ce cadre et une amplitude d'au moins $0{,}04\ \mathrm{rad}$, l'erreur relative est au plus $10^{-4}/0{,}04=0{,}25\,\%$, sous le seuil de 1 %. C'est une borne d'échelle, non une mesure du maximum.
- **Conclusion.** L'observateur rejette un couple constant ; l'anticipation fournit le couple requis par la trajectoire respiratoire **sans élargir la bande passante du retour de position**. Le principe est pertinent pour stabiliser le mouvement relatif outil-organe en respiration assistée. La qualité de l'estimation respiratoire, notamment de sa phase, et la validité du modèle restent déterminantes. L'étude d'un axe n'est pas une validation clinique du robot complet.

## Bilan

Le retour de position seul peut assurer la rapidité au point de fonctionnement, mais pas le suivi à 1 % des deux harmoniques respiratoires. La solution distingue trois fonctions : mesurer le déplacement avec une résolution suffisante, rejeter les couples quasi constants par estimation, et anticiper la vitesse et l'accélération de la consigne périodique.
