# Centrale-Supélec PSI — Sciences industrielles 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le tour en fosse reprofile les roues sans démontage. L'épreuve compare les durées d'immobilisation, dimensionne les deux chaînes qui entraînent une roue, puis étudie la précision du profil obtenu avec un porte-outil asservi. Les performances calculées ci-dessous sont distinguées des lectures graphiques : certaines cotes de la figure B et les traits des courbes ne sont pas conservés dans l'extraction.

## Partie I — Contexte et étude préliminaire

### Q1
#### Solution

Il y a $6\times3\times2=36$ roues. Les deux méthodes comprennent un aller-retour de la rame, une séparation et un réassemblage des voitures.

- **Tour** : $t_{i1}=2t_1+2t_2+2t_3+t_4$, soit **19 h 30 min**.
- **Tour en fosse** : chaque voiture subit deux retournements. Ainsi $t_{i2}=2t_1+2t_2+36t_5+12t_6$, soit **11 h 30 min**.

Le gain est de **8 h par rame**, soit environ **41 %** de la durée initiale. Le tour en fosse est pertinent pour réduire l'immobilisation.

## Partie II — Analyse de l'entraînement en rotation d'une roue

### II.A — Description fonctionnelle et structurelle du tour en fosse

La voiture est immobilisée, le rail sous la roue est rétracté et l'essieu reste en pivot par rapport à la voiture.

### II.B — Modélisation du dispositif de mise en rotation d'une roue

### Q2
#### Solution

Le support étant assimilé au bâti, il reste trois solides mobiles. La rotation de la roue et les deux rotations des rouleaux sont indépendantes tant que le glissement est autorisé : les vitesses dues à ces rotations sont tangentes aux contacts. Donc $m=3$.

Les trois pivots et les deux sphère-plan introduisent $N_s=3\times5+2\times1=17$ inconnues statiques en modélisation spatiale. Avec $18$ équations scalaires de dynamique :

$$\boxed{h=N_s-18+m=2}$$

### Q3
#### Solution

À chacun des deux contacts, $\vec V(I_i\in re_i/3)=\vec 0$. Posons $\vec x_i=\vec y_0\times\vec z_i$. Les vitesses par rapport au bâti valent $R_{re}\omega_{re_i}\vec x_i$ sur le rouleau et $-R\omega_3\vec x_i$ sur la roue. Ainsi :

$$\begin{aligned}
R_{re}\omega_{re1}+R\omega_3&=0,\\
R_{re}\omega_{re2}+R\omega_3&=0.
\end{aligned}$$

Il reste **une mobilité**. En contact ponctuel sans glissement, les trois composantes de force sont transmissibles, sans moment de contact. D'où $N'_s=3\times5+2\times3=21$ et :

$$\boxed{m'=1,\qquad h'=4}$$

Les conditions tangentielles suivant $\vec y_0$ sont automatiquement satisfaites par la cinématique des pivots ; elles ne retranchent pas deux mobilités supplémentaires.

### Q4
#### Solution

Le roulement impose un rapport de vitesses, **pas un partage des couples**. Sur l'unique mouvement possible, les puissances motrices s'additionnent : la dynamique donne le couple total ramené à un même axe. Sans loi de répartition, les couples individuels ne sont pas déterminés. **Avec l'hypothèse de l'annexe $\mathcal C_{m1}=\mathcal C_{m2}$**, chacun vaut la moitié du total. Il n'est pas nécessaire de déterminer toutes les réactions hyperstatiques pour dimensionner les moteurs.

### II.C — Motorisation du dispositif de mise en rotation d'une roue

### Q5
#### Solution

Les inerties du réducteur et du rouleau sont données à la vitesse de sortie, avec $\omega_{re}=k\omega_m$. Ainsi :

$$T(E_1/0)=\tfrac12 J_m\omega_m^2+\tfrac12(J_{\rm red}+J_{re})\omega_{re}^2=\tfrac12 J_{\rm eq}\omega_m^2.$$

$$\boxed{J_{\rm eq}=J_m+k^2(J_{\rm red}+J_{re})}$$

### Q6
#### Solution

Au contact, la roue exerce sur le rouleau la force tangentielle $-F_{x1}\vec x_1$. La composante normale ne travaille pas. Les liaisons et le réducteur étant parfaits, le bilan de puissance de $E_1$ donne :

$$J_{\rm eq}\omega_m\dot\omega_m=\mathcal C_m\omega_m-F_{x1}R_{re}k\omega_m.$$

$$\boxed{F_{x1}=\frac{\mathcal C_m-J_{\rm eq}\dot\omega_m}{kR_{re}}}$$

### Q7
#### Solution

Le bilan de $E_2$ est identique à celui de $E_1$ : mêmes inerties, même transmission, même accélération par roulement sans glissement et mêmes couples par hypothèse. Par conséquent **$F_{x2}=F_{x1}$**. Cette égalité ne nécessite pas de supposer les contacts à la limite du glissement.

### Q8
#### Solution

La Q3 et la définition de $k$ donnent, en posant $g=kR_{re}/R$ :

$$\begin{aligned}
\omega_3&=-\frac{R_{re}}{R}\omega_{re}=-g\omega_m,\\
\dot\omega_3&=-g\dot\omega_m.
\end{aligned}$$

Le rapport $g$ vaut $0{,}0372$ ; la roue et les moteurs tournent en sens opposés.

### Q9
#### Solution

Sur l'axe $(O_3,\vec y_0)$, les normales des contacts et la réaction de pivot ne donnent aucun moment. L'outil exerce sur la roue l'effort tangentiel $-f_{cx}\vec x_0$ au rayon $R_c$. Le théorème du moment dynamique donne :

$$J_3\dot\omega_3=R_cf_{cx}-R(F_{x1}+F_{x2}).$$

En substituant les Q6 à Q8 :

$$\boxed{\mathcal C_m=\left(J_{\rm eq}+\frac{J_3}{2}\left(\frac{kR_{re}}{R}\right)^2\right)\dot\omega_m+\frac{kR_{re}}{2R}R_cf_{cx}}$$

### Q10
#### Solution

À accélération constante, $\mathcal C_m=D+\alpha R_c$, où $D=(J_{\rm eq}+J_3g^2/2)\dot\omega_m$ et $\alpha=gf_{cx}/2>0$. **Dans le fonctionnement moteur étudié**, le couple à fournir est maximal pour **$R_c=R_M$**. Plus généralement, si l'on envisage aussi un freinage, il faut comparer $|D+\alpha R_m|$ et $|D+\alpha R_M|$ : c'est une extrémité, jamais un point intérieur strict, qui donne le maximum.

### Q11
#### Solution

L'outil se déplace dans le plan méridien. Au contact inférieur, $\vec V(C\in3/0)=-R_c\omega_3\vec x_0$. Par différence :

$$\boxed{\vec V(C\in{\rm outil}/3)=V_f\vec u+R_c\omega_3\vec x_0}$$

Ainsi $\omega_3=-V_c/R_c$. Notons $r_0=R_c(C_0)$ et $r_1=R_c(C_1)$. Les deux affectations sont explicitées car les repères d'extrémité de la figure B sont effacés dans le texte :

| Parcours | $\omega_{C0}$ | $\omega_{C1}$ |
|---|---:|---:|
| $R_M$ vers $R_m$ | $-V_c/R_M$ | $-V_c/R_m$ |
| $R_m$ vers $R_M$ | $-V_c/R_m$ | $-V_c/R_M$ |

### Q12
#### Solution

À accélération constante, le graphe est **le segment** joignant $(0,\omega_{C0})$ à $(t_1,\omega_{C1})$, sous l'axe des temps :

$$\boxed{\omega_3(t)=\omega_{C0}+\frac{\omega_{C1}-\omega_{C0}}{t_1}t}$$

Il descend si le rayon de coupe diminue.

### Q13
#### Solution

La longueur est nulle à l'origine et $\dot l=V_f=-b\omega_3>0$. Par intégration :

$$\boxed{l(t)=-b\left(\omega_{C0}t+\frac{\omega_{C1}-\omega_{C0}}{2t_1}t^2\right)}$$

### Q14
#### Solution

La course axiale $e$ et la variation radiale $R_M-R_m$ sont orthogonales. La longueur $L$ du segment et la durée sont donc :

$$\begin{aligned}
L=l(t_1)&=\sqrt{e^2+(R_M-R_m)^2},\\
t_1&=-\frac{2L}{b(\omega_{C0}+\omega_{C1})}.
\end{aligned}$$

Le signe moins rend la durée positive avec les vitesses algébriques de l'énoncé.

### Q15
#### Solution

La pente du segment de Q12, avec la durée de Q14, donne :

$$\boxed{\dot\omega_3=\frac{bV_c^2}{2L}\left(\frac{1}{r_0^2}-\frac{1}{r_1^2}\right)}$$

L'accélération moteur est $-\dot\omega_3/g$, positive sur un parcours du grand vers le petit rayon. Avec $V_c=400/60\ \mathrm{m\,s^{-1}}$ et $b=0{,}2\times10^{-3}/\pi\ \mathrm{m\,rad^{-1}}$, sa valeur absolue en $\mathrm{rad\,s^{-2}}$, pour des longueurs en mètres, est :

$$|\dot\omega_m|\simeq\frac{0{,}0380}{\sqrt{e^2+(R_M-R_m)^2}}\left(\frac{1}{R_m^2}-\frac{1}{R_M^2}\right).$$

**La valeur numérique finale nécessite les trois cotes de la figure B.**

### Q16
#### Solution

La vitesse maximale est atteinte au petit rayon : $\omega_{m,\max}=V_c/(gR_m)$. Avec le couple maximal donné, la **puissance mécanique de dimensionnement par moteur** est :

$$\boxed{P_{\rm dim}=22\,\frac{V_c}{gR_m}\simeq\frac{3{,}94}{R_m}\ \mathrm{kW}\quad(R_m\ \text{en mètres})}$$

C'est une borne : le produit des maxima de couple et de vitesse n'est pas nécessairement atteint. Si l'on demande le maximum instantané strict, $P_m=f_{cx}V_c/2+DV_c/(gR_c)$ ; il suffit de comparer les deux extrémités, avec $D=22-\alpha R_M$ pour le maximum moteur de Q10.

La vitesse maximale en $\mathrm{tr\,min^{-1}}$ vaut environ $1710/R_m$. La puissance disponible est la puissance électrique **multipliée** par le rendement.

| Modèle | Puissance utile | Vérification |
|---|---:|---|
| ME_12_08 | $5{,}6\ \mathrm{kW}$ | Rejeté : $15<22\ \mathrm{N\,m}$. |
| ME_10_10 | $8\ \mathrm{kW}$ | Couple suffisant ; la borne de puissance n'est couverte que si $R_m\geq0{,}492\ \mathrm m$. |
| ME_5_15 | $12\ \mathrm{kW}$ | Couple suffisant ; il faut $R_m\geq0{,}328\ \mathrm m$ pour la borne de puissance et $R_m\geq0{,}342\ \mathrm m$ pour la vitesse. |

**Le modèle choisi convient dès que $R_m\geq0{,}342\ \mathrm m$.** La cote manquante empêche de chiffrer la puissance finale et de vérifier directement cette dernière inégalité sur la figure B.

## Partie III — Analyse de la commande du dispositif de mise en translation de l'outil

### III.A — Effet de la déformation de l'outil sur la forme de la roue reprofilée

### Q17
#### Solution

La compression est radiale : $\Delta u_1=\Delta z_2=5\ \mu\mathrm m$. Pour le déplacement tangentiel seul, le rayon extérieur est l'hypoténuse du triangle de côtés $R$ et $\Delta x_2$ :

$$\Delta u_2=\sqrt{R^2+\Delta x_2^2}-R\simeq\frac{\Delta x_2^2}{2R}\simeq0{,}27\ \mu\mathrm m.$$

Le défaut de compression est **environ 19 fois supérieur** au défaut de flexion.

### III.B — Analyse d'une solution avec un porte-outil fixé au bâti

### Q18
#### Solution

La résultante dynamique donne $m_2\ddot z_2+\lambda\dot z_2+Kz_2=f_c$. À conditions initiales nulles :

$$S(p)=\frac{1/K}{1+2\xi_1 p/\omega_1+(p/\omega_1)^2}.$$

Les paramètres sont $1/K=3{,}57\times10^{-8}\ \mathrm{m\,N^{-1}}$, $\omega_1=\sqrt{K/m_2}=188{,}5\ \mathrm{rad\,s^{-1}}$ et $\xi_1=\lambda/(2\sqrt{Km_2})=0{,}0500$.

**Bode** : en unités SI, plateau asymptotique à $-148{,}9\ \mathrm{dB}$ jusqu'à $\omega_1$, puis pente $-40\ \mathrm{dB/décade}$. La phase passe de $0^\circ$ à $-180^\circ$, avec $-90^\circ$ à $\omega_1$. La courbe réelle présente un pic d'environ $20\ \mathrm{dB}$ au-dessus du plateau. La minimisation du dénominateur du module donne :

$$\begin{aligned}
\omega_r&=\omega_1\sqrt{1-2\xi_1^2}\simeq188\ \mathrm{rad\,s^{-1}},\\
z_{2m}&=\frac{f_{c1}}{2K\xi_1\sqrt{1-\xi_1^2}}\simeq35{,}8\ \mu\mathrm m.
\end{aligned}$$

La moyenne vaut $f_{c0}/K$. Le défaut est l'écart crête à crête du régime établi : **$\Delta u=2z_{2m}\simeq71{,}5\ \mu\mathrm m>30\ \mu\mathrm m$**. Le porte-outil fixe ne convient pas.

### III.C — Analyse des asservissements du porte-outil

### III.C.1 — Modélisation du mouvement pour la commande

### Q19
#### Solution

Posons $D_s(p)=K+\lambda p$ et $B_i(p)=m_i p^2+D_s(p)$. Les équations sont $B_1Z_1=F_m+D_s Z_2$ et $B_2Z_2=F_c+D_s Z_1$. On identifie :

$$\begin{aligned}
H_1=H_3&=D_s,\\
H_2&=1/B_1,\\
H_4&=1/B_2.
\end{aligned}$$

### Q20
#### Solution

On remplace $Z_2=H_4(F_c+H_3Z_1)$ dans $Z_1=H_2(F_m+H_1Z_2)$. En identifiant avec $Z_1=N_2(F_m+N_1F_c)$ :

$$\boxed{N_1=H_1H_4,\qquad N_2=\frac{H_2}{1-H_1H_2H_3H_4}}$$

### Q21
#### Solution

Le dénominateur mécanique est $B_1B_2-D_s^2=p^2[m_1m_2p^2+(m_1+m_2)D_s]$. D'où :

$$N_2=\frac{1}{m_1}\frac{p^2+(\lambda/m_2)p+K/m_2}{p^2[p^2+\lambda(1/m_1+1/m_2)p+K(1/m_1+1/m_2)]}.$$

Avec $\mu=m_1m_2/(m_1+m_2)$, les coefficients demandés sont :

$$\begin{aligned}
A&=1/m_1,\\
\omega_1&=\sqrt{K/m_2}, &\xi_1&=\lambda/(2\sqrt{Km_2}),\\
\omega_2&=\sqrt{K/\mu}, &\xi_2&=\lambda/(2\sqrt{K\mu}).
\end{aligned}$$

### Q22
#### Solution

Les cassures sont à $\omega_1=188{,}5$ et $\omega_2=201{,}5\ \mathrm{rad\,s^{-1}}$. Le tracé asymptotique est défini par :

| Bande | Module asymptotique | Pente en dB/décade | Phase asymptotique par paliers |
|---|---:|---:|---:|
| $\omega<\omega_1$ | $1/[(m_1+m_2)\omega^2]$ | $-40$ | $-180^\circ$ |
| $\omega_1<\omega<\omega_2$ | $A/\omega_2^2$ | $0$ | $0^\circ$ |
| $\omega>\omega_2$ | $A/\omega^2$ | $-40$ | $-180^\circ$ |

Le bref palier de gain est à environ $-167\ \mathrm{dB}$. La courbe réelle doit présenter un creux puis une remontée, avec une avance de phase locale sur les $-180^\circ$ du double intégrateur. Les transitions se recouvrent : la phase réelle n'atteint pas $0^\circ$. Cette allure est compatible avec les échelles du document réponse ; ses traits ne sont pas lisibles dans l'extrait.

### Q23
#### Solution

Les pulsations ne diffèrent que de $7\ \%$ environ et les amortissements valent $0{,}0500$ et $0{,}0535$. Le quotient des deux trinômes est voisin de 1 loin des cassures. Ainsi :

$$\boxed{N_{2{\rm app}}(p)=\frac{A}{p^2},\qquad A\simeq1{,}81\times10^{-4}\ \mathrm{kg^{-1}}}$$

Tracer une droite de pente $-40\ \mathrm{dB/décade}$, d'ordonnée $20\log_{10}A-40\log_{10}\omega$, et l'horizontale de phase $-180^\circ$. À basse fréquence, le gain exact est inférieur d'environ $1{,}16\ \mathrm{dB}$ à l'approximation ; à haute fréquence les asymptotes coïncident. **L'approximation n'est pas fidèle autour de $190$ à $205\ \mathrm{rad\,s^{-1}}$**, particulièrement en phase.

### Q24
#### Solution

La boucle ouverte vaut $AK_p/p^2$. Sa phase est $-180^\circ$ à toute pulsation : **marge de phase nulle**, y compris si $K_p$ est choisi pour couper à $200\ \mathrm{rad\,s^{-1}}$. Les pôles en boucle fermée sont $\pm j\sqrt{AK_p}$ ; le correcteur proportionnel seul ne donne pas l'amortissement exigé.

### III.C.2 — Calcul des paramètres des correcteurs de la loi de commande

### Q25
#### Solution

Pour des paramètres positifs, la phase déroulée est :

$$\arg H_{\rm BO}(j\omega)=-\frac{3\pi}{2}+\arctan(\omega T_i)+\arctan(\omega/K_p).$$

Notons $\omega_c=\omega_{0{\rm dB}}$. À la coupure, la phase voulue est $-120^\circ$. On a donc $\arctan[1/(\omega_c T_i)]+\arctan(K_p/\omega_c)=30^\circ$. D'où :

$$\boxed{T_i=\frac{\sqrt3\,\omega_c+K_p}{\omega_c(\omega_c-\sqrt3\,K_p)}}$$

Un réglage de position avec $T_i$ fini positif demande $0<K_p<\omega_c/\sqrt3$.

### Q26
#### Solution

$$|H_{\rm BO}(j\omega)|=\frac{AK_v}{\omega^3}\sqrt{\omega^2+T_i^{-2}}\sqrt{\omega^2+K_p^2}.$$

La condition de gain unité à $\omega_c=200\ \mathrm{rad\,s^{-1}}$ fixe :

$$\boxed{K_v=\frac{\omega_c^3}{A\sqrt{\omega_c^2+T_i^{-2}}\sqrt{\omega_c^2+K_p^2}}}$$

### Q27
#### Solution

Dans la boucle extérieure, après le calcul de `kp`, on évalue le module pour les $N_\omega+1$ pulsations, bornes incluses. `module_S` désigne le module en boucle corrigée, pris par continuité à zéro.

```python
ti = Ti(kp)
kv = Kv(kp)
pic = module_S(0, kp, ti, kv)
for j in range(1, Nw + 1):
    valeur = module_S(j * dw, kp, ti, kv)
    if valeur > pic:
        pic = valeur
```

`pic` est le maximum sur la grille pour **ce** réglage. Le balayage exhaustif convient même sans hypothèse d'unimodalité.

### Q28
#### Solution

Initialiser `meilleur = float("inf")` **avant** la boucle sur $i$. Insérer le cadre suivant après celui de Q27, toujours dans la boucle sur $i$ :

```python
if pic < meilleur:
    meilleur = pic
    kp_opt, ti_opt, kv_opt = kp, ti, kv
```

En sortie, `meilleur` est le **minimum des maxima échantillonnés**, et le triplet enregistré est celui qui le réalise. On ne balaie que les réglages admissibles ; la borne $K_p=0$ du balayage se calcule par limite et n'asservit pas la position.

### III.D — Analyse de l'influence du paramètre $b$

### Q29
#### Solution

À historique initial nul, la transformée de $z_2(t-\tau)$ est $e^{-\tau p}Z_2(p)$. En écrivant $Q=Q_c-H_r Z_2$ :

$$\boxed{H_r(p)=1-e^{-\tau p}}$$

### Q30
#### Solution

La boucle ouverte, le signe moins étant porté par le comparateur, est :

$$\boxed{L_b(p)=bK_f S(p)(1-e^{-\tau p})}$$

Ici $S$ est la souplesse **avec** l'asservissement du porte-outil. Comme $1-e^{-j\omega\tau}=2j e^{-j\omega\tau/2}\sin(\omega\tau/2)$, les zéros dus au retard sont $\omega_n=2\pi n/\tau$. Pour $\tau=1\ \mathrm s$, les encoches sont espacées de $6{,}28\ \mathrm{rad\,s^{-1}}$. La fenêtre de la figure 17 contient celles de $n=21$ à $n=41$, de $131{,}9$ à $257{,}6\ \mathrm{rad\,s^{-1}}$. Le gain y tend vers $-\infty$ en dB et la phase saute de $180^\circ$ au passage d'un zéro.

### Q31
#### Solution

Soit $b_0=0{,}05/\pi\ \mathrm{mm\,rad^{-1}}$, et $G_\pi$ le **plus grand gain en dB aux passages en phase à $-180^\circ$ modulo $360^\circ$**, pour $b_0$. Changer $b$ translate le gain sans changer la phase. La première limite de stabilité, à partir de la boucle stable à petit $b$, est :

$$\boxed{b_{\rm crit}=b_0\,10^{-G_\pi/20}}$$

On peut retrouver l'ordre de grandeur sans lire de courbe. À consigne nulle, posons $C_z=(p+K_p)H_{\rm PI}$. Les deux équations de Q19 donnent :

$$S=\frac{1}{B_2-D_s^2/(B_1+C_z)}.$$

En substituant les réglages des Q25–Q26 et en cherchant les passages de $S(j\omega)(1-e^{-j\omega})$ sur le demi-axe réel négatif, le passage limitant est voisin de $212\ \mathrm{rad\,s^{-1}}$. On trouve pour $b_0$ un module d'environ $3{,}7\times10^{-3}$, soit $G_\pi\simeq-49\ \mathrm{dB}$ (estimation par le modèle). D'où **$b_{\rm crit}$ de l'ordre de $4\ \mathrm{mm\,rad^{-1}}$**.

Au voisinage de cette limite, la marge de gain tend vers zéro : **la valeur maximale n'est pas une valeur de bon amortissement**. La valeur prescrite $0{,}2/\pi\simeq0{,}064\ \mathrm{mm\,rad^{-1}}$, quatre fois $b_0$, est très en deçà.

## Partie IV — Synthèse

### Q32
#### Solution

Les lectures attendues sont : l'écart entre les enveloppes en régime établi (figure 20), l'écart du dernier palier à la consigne (figure 19), et la phase **à chaque coupure à 0 dB** (figure 18). En l'absence des traits des courbes, les estimations suivantes sont obtenues par les équations :

- **Erreur statique.** L'intégration de la boucle de vitesse permet $z_1=z_c$ à l'équilibre. Or $K(z_2-z_1)=f_{c0}$. Le palier attendu est $0{,}1357\ \mathrm{mm}$ pour une consigne de $0{,}1\ \mathrm{mm}$ : **$\Delta e=35{,}7\ \mu\mathrm m<40\ \mu\mathrm m$**.
- **Défaut.** Avec le $S$ complet de Q31, le maximum du module est d'environ $1{,}46\times10^{-7}\ \mathrm{m\,N^{-1}}$ vers $192\ \mathrm{rad\,s^{-1}}$. On attend **$\Delta u=2f_{c1}\max|S|\simeq29\ \mu\mathrm m<30\ \mu\mathrm m$**.
- **Modèle approché.** Par construction, **$\omega_c=200\ \mathrm{rad\,s^{-1}}$ et $M_\varphi=60^\circ$**.
- **Modèle complet.** Il faut multiplier la boucle ouverte approchée par $N_2/N_{2{\rm app}}$. Pour les réglages admissibles, on trouve une première coupure vers $151$–$154\ \mathrm{rad\,s^{-1}}$ (marge environ $53$–$56^\circ$), une traversée montante vers $196\ \mathrm{rad\,s^{-1}}$, puis une coupure descendante vers $242$–$244\ \mathrm{rad\,s^{-1}}$ (marge environ $70^\circ$). Le creux et la remontée de gain interdisent de lire une marge unique à la pulsation imposée de $200\ \mathrm{rad\,s^{-1}}$.

**Conclusion :** le modèle corrigé prédit un profil conforme aux critères de précision avec l'avance prescrite. Il garde des marges positives. Les deux cibles fréquentielles sont atteintes sur le modèle de synthèse, **pas à l'identique sur le modèle complet** : on ne valide pas littéralement toutes les égalités de la figure 8 sur ce dernier.

## Bilan

Le gain d'immobilisation est de 8 h. Le calcul par chaîne nécessite une hypothèse de partage des couples, tandis que le dimensionnement en puissance nécessite aussi la vitesse au rayon de coupe. Pour le profil, c'est la résonance en compression qui est déterminante : le défaut calculé passe d'environ $72$ à $29\ \mu\mathrm m$ avec la commande du porte-outil. L'approximation par un double intégrateur facilite le réglage mais ne suffit pas à en vérifier les marges finales.
