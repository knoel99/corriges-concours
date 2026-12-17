# Mines-Ponts MP — Physique 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve, d’une durée de 3 h sans calculatrice, étudie la capacité thermique des gaz parfaits diatomiques. Les parties I et II construisent un modèle mécanique de la molécule et en tirent une prédiction classique. Les parties III et IV quantifient l’énergie de vibration de la liaison, puis déterminent la contribution de ce mouvement à la capacité thermique.

## Partie I — De la molécule à l’oscillateur harmonique

### Q1
#### Solution

Prenons $E_p(\infty)=0$. La force radiale étant $F_\ell=-E_p'(\ell)$, le potentiel décroît dans le domaine répulsif et croît dans le domaine attractif. Il présente un puits de minimum en $\ell_e$ et tend vers zéro par valeurs négatives à grande distance.

```text
 E_p
   ↑  ╲
 0 ├───╲────────────────────────────────→ ℓ
   │    ╲                       _..····
   │     ╲                _..··´
   │      ╲           _.·´
Eℓ ┤       `·.__●__.·´
   │            ℓe
```

Pour respecter l’écriture $E_m-E_\ell$ de Q8, on note **$E_\ell=E_p(\ell_e)<0$ l’énergie du minimum**. L’énergie positive à fournir pour séparer les atomes depuis ce minimum est la profondeur du puits, $D_e=-E_\ell$.

### Q2
#### Solution

Une liaison covalente a une longueur de l’ordre de l’ångström :

$$\boxed{\ell_e\sim 0{,}1\ \mathrm{nm}}$$

L’énergie de liaison est typiquement de quelques électronvolts par molécule, soit **quelques centaines de $\mathrm{kJ\,mol^{-1}}$** pour la profondeur molaire $N_A D_e$.

### Q3
#### Solution

On suppose que le minimum est non dégénéré et que les excursions $r=\ell-\ell_e$ sont assez petites pour négliger les termes d’ordre supérieur à deux dans le potentiel. Puisque $E_p'(\ell_e)=0$,

$$E_p(\ell_e+r)=E_\ell+\frac12 E_p''(\ell_e)r^2+o(r^2).$$

La force est donc, au premier ordre, $F_\ell=-kr$. La liaison est assimilable à un ressort de longueur à vide $\ell_e$ et de raideur

$$\boxed{k=E_p''(\ell_e)>0}$$

### Q4
#### Solution

Les atomes étant modélisés par deux points matériels, leurs énergies cinétiques dans le laboratoire s’additionnent :

$$\boxed{E_c=\frac12 m_A\|\vec v_A\|^2+\frac12 m_B\|\vec v_B\|^2}$$

### Q5
#### Solution

Prenons pour vitesse caractéristique la vitesse quadratique moyenne $v_q$ des centres de masse, dans l’air au repos macroscopique. L’énergie cinétique moyenne de translation vaut $3RT/2$ par mole, d’où

$$v_q=\sqrt{\frac{3RT}{M_a}}.$$

Avec $3R=25\ \mathrm{J\,mol^{-1}\,K^{-1}}$ et $M_a=3{,}0\times10^{-2}\ \mathrm{kg\,mol^{-1}}$, on trouve

$$\boxed{v_q\simeq 5{,}0\times10^2\ \mathrm{m\,s^{-1}}}$$

À température fixée, cette vitesse ne dépend pas de la pression du gaz parfait.

### Q6
#### Solution

Dans l’approximation harmonique, $E_m=E_c+E_p$ donne

$$\boxed{E_m=\frac12 m_A\|\vec v_A\|^2+\frac12 m_B\|\vec v_B\|^2+E_\ell+\frac12 k(\ell-\ell_e)^2}$$

### Q7
#### Solution

La molécule étant isolée, sa quantité de mouvement $(m_A+m_B)\vec v_G$ est constante dans le laboratoire galiléen. Le référentiel d’origine $G$, dont les axes ne tournent pas, est donc en translation rectiligne uniforme par rapport au laboratoire, le repos étant un cas particulier. **Le référentiel barycentrique est galiléen.**

### Q8
#### Solution

Posons $m=m_A+m_B$. La définition du barycentre et celle de la vitesse relative $\vec v=\vec v_B-\vec v_A$ donnent

$$\begin{aligned}
\vec v_A&=\vec v_G-\frac{m_B}{m}\vec v,\\
\vec v_B&=\vec v_G+\frac{m_A}{m}\vec v.
\end{aligned}$$

En substituant dans $E_c$, les termes en $\vec v_G\cdot\vec v$ s’annulent. Le coefficient de $\|\vec v\|^2/2$ est la masse réduite $\mu=m_A m_B/m$. Avec $r=\ell-\ell_e$, il vient

$$\boxed{E_m-E_\ell=\frac12\left(m\|\vec v_G\|^2+\mu\|\vec v\|^2+kr^2\right)}$$

### Q9
#### Solution

La dérivation de $\overrightarrow{AB}=\ell\hat e_r$ donne $\vec v=\dot\ell\,\hat e_r+\ell\,\dot{\hat e}_r$. Les deux termes sont orthogonaux, car $\hat e_r\cdot\dot{\hat e}_r=0$. Avec $\dot\ell=\dot r$, on identifie

$$\begin{aligned}
E_{\mathrm{tra}}&=\frac12 m\|\vec v_G\|^2,\\
E_{\mathrm{vib}}&=\frac12\mu\dot r^2+\frac12kr^2,\\
E_{\mathrm{rot}}&=\frac12\mu\ell^2\|\dot{\hat e}_r\|^2.
\end{aligned}$$

Ainsi, en rattachant la constante du puits à la vibration,

$$\boxed{E_m=E_{\mathrm{tra}}+(E_\ell+E_{\mathrm{vib}})+E_{\mathrm{rot}}}$$

L’inertie de rotation dépend en réalité de $\ell$. Dans le modèle de mouvements indépendants, on la prend égale à $I_e=\mu\ell_e^2$.

## Partie II — Capacité thermique d’un gaz parfait diatomique

### Q10
#### Solution

Dans le gaz au repos macroscopique, il n’y a pas d’énergie d’interaction entre molécules à ajouter à la somme des énergies moléculaires. Par additivité de la moyenne,

$$\boxed{U=N\langle E_m\rangle}$$

### Q11
#### Solution

**À l’équilibre thermique classique, chaque terme quadratique indépendant de l’énergie, en une variable microscopique, contribue pour $k_BT/2$ à l’énergie moyenne.** Cela vaut pour un terme d’énergie cinétique comme pour un terme d’énergie potentielle harmonique.

### Q12
#### Solution

La translation fournit trois termes quadratiques. La rotation en fournit deux : la direction de la liaison peut varier dans deux directions indépendantes, et une rotation autour de la liaison ne déplace aucun des deux atomes. La vibration fournit deux termes, l’un cinétique et l’autre potentiel. Ainsi,

$$\langle E_m\rangle=E_\ell+\frac72 k_BT.$$

L’énergie $NE_\ell$ est indépendante de $T$. En dérivant $U$ à volume et effectif fixés et en divisant par le nombre de moles $N/N_A$, on obtient une constante :

$$\boxed{c_{V,m}=\frac72 R}$$

### Q13
#### Solution

La prédiction classique est une droite horizontale à $c_{V,m}/R=7/2$, identique pour les deux gaz. Elle ne rend compte ni de la variation avec $T$ ni du décalage entre espèces. Les niveaux à comparer aux courbes sont les suivants :

| Mouvements contribuant à la capacité thermique | $c_{V,m}/R$ |
|---|---:|
| Translation seule | $3/2$ |
| Translation et rotation | $5/2$ |
| Translation, rotation et vibration | $7/2$ |

En chauffant, une première montée vers $5/2$ s’interprète par l’activation de la rotation, notamment pour le dihydrogène. La montée au-dessus de $5/2$ s’interprète par celle de la vibration ; elle intervient plus tôt pour le dichlore que pour le dihydrogène. **La prédiction classique correspond au régime chaud où tous ces modes sont actifs**, et non à toute la gamme de températures. Les tracés extraits ne permettent pas de relever des températures de transition précises.

## Partie III — L’oscillateur harmonique en physique quantique

### Q14
#### Solution

Sur l’état stationnaire, $i\hbar\,\partial_t\Psi=E\Psi$. En simplifiant l’équation de Schrödinger par le facteur temporel, on trouve

$$\boxed{-\frac{\hbar^2}{2\mu}f''(x)+\frac12 kx^2 f(x)=Ef(x)}$$

### Q15
#### Solution

La quantité $\hbar^2/(\mu k)$ a la dimension d’une longueur à la puissance quatre. Ainsi $\alpha$ est le rapport de $x$ à la longueur $a=(\hbar^2/(\mu k))^{1/4}$. Par ailleurs $\sqrt{k/\mu}$ a la dimension d’une pulsation, donc $\hbar\sqrt{k/\mu}$ celle d’une énergie. Comme $E>0$, on peut écrire $\gamma=2E/(\hbar\sqrt{k/\mu})$. **$\alpha$ et $\gamma$ sont sans dimension.**

### Q16
#### Solution

Avec $x=a\alpha$, la dérivée seconde en $x$ devient $a^{-2}$ fois la dérivée seconde en $\alpha$. En multipliant l’équation de Q14 par $2\mu a^2/\hbar^2$ et en utilisant la définition de $a$, on obtient

$$\boxed{\frac{d^2 f}{d\alpha^2}+(\gamma-\alpha^2)f=0}$$

### Q17
#### Solution

Pour $|\alpha|\to\infty$, le bilan dominant est $f''\simeq\alpha^2 f$. Essayons $f_s=\exp(s\alpha^2/2)$ :

$$\frac{f_s''}{f_s}=s^2\alpha^2+s.$$

Le coefficient dominant convient si $s^2=1$. **Les facteurs exponentiels dominants sont donc $\exp(+\alpha^2/2)$ et $\exp(-\alpha^2/2)$.** Le signe $\sim$ de l’énoncé exprime ici ce comportement exponentiel, et non, en général, un équivalent au sens du quotient : un facteur en puissance de $|\alpha|$ peut subsister.

### Q18
#### Solution

La normalisation impose que l’intégrale de $|f|^2$ sur la droite soit finie. Une composante croissant comme $\exp(+\alpha^2/2)$ au niveau exponentiel rend cette intégrale divergente. **Il faut retenir la branche à facteur $\exp(-\alpha^2/2)$ à chacune des deux extrémités.**

### Q19
#### Solution

Pour $f=g\exp(-\alpha^2/2)$, la dérivée seconde vaut

$$f''=e^{-\alpha^2/2}\left[g''-2\alpha g'+(\alpha^2-1)g\right].$$

En reportant dans l’équation de Q16, les termes en $\alpha^2g$ s’annulent :

$$\boxed{g''-2\alpha g'+(\gamma-1)g=0}$$

### Q20
#### Solution

Dans cette équation, le coefficient de $\alpha^p$ est $(p+2)(p+1)b_{p+2}+(\gamma-1-2p)b_p$. Il doit être nul pour tout entier $p\geq 0$. Ainsi,

$$\boxed{b_{p+2}=\frac{2p+1-\gamma}{(p+1)(p+2)}\,b_p}$$

### Q21
#### Solution

Soit $n$ le degré de la solution polynomiale non nulle recherchée. Comme $b_n\ne0$ et $b_{n+2}=0$, la récurrence impose $\gamma=2n+1$. Réciproquement, pour cette valeur, la série de parité $n$ s’arrête au degré $n$ ; on annule la série de l’autre parité. Le polynôme multiplié par la gaussienne est alors normalisable.

En posant $\omega=\sqrt{k/\mu}$ et en utilisant $\gamma=2E/(\hbar\omega)$, on obtient

$$\boxed{E_n=\left(n+\frac12\right)\hbar\omega,\qquad n\in\{0,1,2,\ldots\}}$$

## Partie IV — Capacité thermique et quantification

### Q22
#### Solution

Le produit $\beta E_n$ est sans dimension et $k_BT$ est une énergie. L’analyse dimensionnelle impose $\beta=C/(k_BT)$, où $C$ est un nombre pur. Avec la convention usuelle du facteur de Boltzmann pour la température absolue, $C=1$ :

$$\boxed{\beta=\frac{1}{k_BT}}$$

### Q23
#### Solution

Posons $q=\exp(-\beta\hbar\omega)$. La somme des probabilités des niveaux de l’oscillateur doit valoir un :

$$1=A\frac{e^{-\beta\hbar\omega/2}}{1-q}.$$

Il en résulte

$$\boxed{A=2\sinh\!\left(\frac{\beta\hbar\omega}{2}\right)}$$

### Q24
#### Solution

La loi normalisée est $\pi(E_n)=(1-q)q^n$. La dérivation de la série géométrique donne $\langle n\rangle=q/(1-q)$. En sommant l’énergie moyenne de vibration sur les $N$ molécules, on trouve

$$\boxed{\langle E\rangle=N\hbar\omega\left(\frac12+\frac{1}{e^{\beta\hbar\omega}-1}\right)}$$

Cette énergie s’écrit aussi $N(\hbar\omega/2)\coth(\beta\hbar\omega/2)$.

### Q25
#### Solution

Posons $\xi=\beta\hbar\omega/2$. À volume et effectif fixés, $d\xi/dT=-\xi/T$. Comme la dérivée de $\coth\xi$ vaut $-1/\sinh^2\xi$, on a

$$\frac{\partial\langle E\rangle}{\partial T}=N\frac{\hbar\omega}{2}\frac{\xi}{T\sinh^2\xi}.$$

En divisant par $N/N_A$ et en utilisant $\hbar\omega/2=k_BT\xi$, il vient

$$\boxed{c_{V,m}^{\mathrm{vib}}=R\,\frac{\xi^2}{\sinh^2\xi}}$$

Le $c_{V,m}$ calculé ici est la **contribution vibrationnelle** : seules les énergies de l’oscillateur ont été moyennées.

### Q26
#### Solution

Par définition de $T_v$, on a $\xi=T_v/(2T)$. Par conséquent,

$$\boxed{c_{V,m}^{\mathrm{vib}}=R\,\frac{(T_v/(2T))^2}{\sinh^2(T_v/(2T))}}$$

Avec la fonction de la figure 2, cela donne $c_{V,m}^{\mathrm{vib}}/R=\chi(2T/T_v)$.

### Q27
#### Solution

À basse température devant $T_v$, la contribution de vibration est exponentiellement faible. À haute température devant $T_v$, $\sinh\xi\sim\xi$ et elle tend vers $R$. Lorsque les rotations sont déjà actives, la capacité totale prédite est donc

$$\boxed{c_{V,m}^{\mathrm{tot}}=\frac52R+R\,\chi\!\left(\frac{2T}{T_v}\right)}$$

Le modèle représente **la montée de $5R/2$ vers $7R/2$**, non celle de $3R/2$ vers $5R/2$. Un même degré d’activation de la vibration demande une température proportionnelle à $T_v$. Avec $808\ \mathrm K$ pour $\mathrm{Cl_2}$ contre $6\,220\ \mathrm K$ pour le dihydrogène ordinaire, la montée vibrationnelle est décalée vers des températures environ $7{,}7$ fois plus grandes pour $\mathrm{H_2}$.

À titre de repère **calculé**, à $10^3\ \mathrm K$ les contributions vibrationnelles valent environ $0{,}95R$ pour $\mathrm{Cl_2}$ et $0{,}08R$ pour $\mathrm{H_2}$. Il y a accord qualitatif sur le sens du décalage et sur l’amplitude de la dernière montée. Les points de la figure 1 ne sont pas assez lisibles dans l’extrait pour chiffrer un écart théorie-expérience.

## Bilan

Le résultat classique $7R/2$ suppose trois contributions pleinement actives : $3R/2$ de translation, $R$ de rotation et $R$ de vibration. La quantification remplace la dernière constante par une fonction de $T/T_v$ : c’est l’écart $\hbar\omega$ entre niveaux, comparé à $k_BT$, qui détermine si la vibration contribue à la capacité thermique.
