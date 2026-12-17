# Centrale-Supélec PC — Maths 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

En 4 heures, calculatrices autorisées, le sujet propose trois descriptions de la diffusion : une équation aux dérivées partielles, un calcul sur une grille et une marche aléatoire. La quantité à suivre change d'une description à l'autre : amplitude d'une fréquence, amplitude d'un vecteur propre, puis probabilité de présence en un point.

- **Partie I, Q1 à Q12.** On construit les outils de Fourier à partir de l'intégrale de Gauss. La justification de l'intégration terme à terme en Q11 est le passage le plus délicat.
- **Partie II, Q13 à Q24.** L'enjeu n'est pas de deviner la solution, qui est proposée, mais d'exclure toute autre solution sous les dominations données. Il faut savoir distinguer convergence dominée, dérivation sous l'intégrale et injectivité de la transformation de Fourier.
- **Partie III, Q25 à Q34.** Des formules de Taylor conduisent à une matrice tridiagonale. Son spectre est obtenu par une récurrence d'ordre deux avec deux conditions de bord.
- **Partie IV, Q35 à Q41.** La loi binomiale et l'additivité des variances suffisent. Le dernier pas de la marche explique les coefficients du schéma numérique.

**Gestion du temps.** Une répartition possible est de consacrer 1 heure à I, 55 minutes à II, 1 heure 15 à III et 35 minutes à IV, en gardant 15 minutes de relecture. Les parties III et IV peuvent être abordées sans avoir terminé II. En particulier, Q25–Q29 et Q35–Q38 sont accessibles même si le calcul de Fourier a posé problème.

## Partie I — Préliminaires

On travaille avec la convention de Fourier où la fréquence $\xi$ apparaît dans $e^{-2i\pi\xi x}$. Conserver ce facteur $2\pi$ tout au long du calcul est essentiel pour retrouver ensuite la bonne variance.

**I.A — Quelques propriétés de $g_\sigma$.**

### Q1
> [!INDICATION]
> Séparer un segment central des deux demi-droites. Sur celles-ci, comparer $x^2$ à $|x|$.

#### Solution

Pour $\sigma>0$, la fonction
$$g_\sigma(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-x^2/(2\sigma^2)}$$
est continue, donc intégrable sur $[-1,1]$. Il reste à contrôler les deux infinis. Pour $|x|\geq 1$, en multipliant $x^2\geq |x|$ par un nombre négatif puis en prenant l'exponentielle, on obtient
$$0\leq g_\sigma(x)\leq \frac{1}{\sigma\sqrt{2\pi}}e^{-|x|/(2\sigma^2)}.$$
Le majorant est intégrable sur chaque demi-droite. Par comparaison, **$g_\sigma$ est intégrable sur $\mathbb R$.**

### Q2
> [!INDICATION]
> Choisir une nouvelle variable pour ramener l'exposant à $-u^2$, puis transformer aussi l'élément $\mathrm{d}x$.

#### Solution

On pose $u=x/(\sigma\sqrt{2})$. L'orientation des bornes est conservée et $\mathrm{d}x=\sigma\sqrt{2}\,\mathrm{d}u$. Le facteur issu du changement de variable simplifie celui de la densité :
$$\begin{aligned}
\int_{\mathbb R}g_\sigma(x)\,\mathrm{d}x
&=\frac{1}{\sqrt{\pi}}\int_{\mathbb R}e^{-u^2}\,\mathrm{d}u\\
&=1.
\end{aligned}$$
**Toutes les gaussiennes $g_\sigma$ ont la même masse, égale à 1.**

### Q3
> [!INDICATION]
> Garder $g_\sigma(x)$ en facteur dans les dérivées : il n'est pas nécessaire de redériver son préfacteur.

> [!INDICATION]
> Pour placer les inflexions sur le tracé, chercher les changements de signe de la dérivée seconde et calculer les ordonnées correspondantes.

#### Solution

La dérivée de l'exposant est $-x/\sigma^2$. On trouve successivement
$$\begin{aligned}
g_\sigma'(x)&=-\frac{x}{\sigma^2}g_\sigma(x),\\
g_\sigma''(x)&=-\frac{1}{\sigma^2}g_\sigma(x)-\frac{x}{\sigma^2}g_\sigma'(x)\\
&=\frac{x^2-\sigma^2}{\sigma^4}g_\sigma(x).
\end{aligned}$$
Puisque $g_\sigma>0$, la fonction est strictement croissante sur $]-\infty,0]$ et strictement décroissante sur $[0,+\infty[$. La dérivée seconde est positive à l'extérieur de $[-\sigma,\sigma]$ et négative à l'intérieur : elle s'annule en changeant de signe exactement en $-\sigma$ et $\sigma$.

Pour le tracé, posons $H=1/(\sigma\sqrt{2\pi})$ :

| Abscisse | $-\infty$ | $-\sigma$ | $0$ | $\sigma$ | $+\infty$ |
|---|---:|---:|---:|---:|---:|
| Ordonnée ou limite | $0$ | $He^{-1/2}$ | $H$ | $He^{-1/2}$ | $0$ |
| Repère | asymptote | inflexion, branche montante | sommet horizontal | inflexion, branche descendante | asymptote |

On relie ces repères par une cloche paire, convexe sur les deux parties extérieures et concave entre les deux inflexions. **Les points à marquer sont $(\pm\sigma,He^{-1/2})$.**

**I.B — Transformée de Fourier d'une fonction continue et intégrable.**

### Q4
> [!INDICATION]
> Examiner le module du facteur oscillant pour $\xi$ et $x$ réels.

#### Solution

Notons $E_\xi(x)=e^{-2i\pi\xi x}$. Son module vaut 1, donc
$$\int_{\mathbb R}|f(x)E_\xi(x)|\,\mathrm{d}x=\int_{\mathbb R}|f(x)|\,\mathrm{d}x<\infty.$$
Le produit est en outre continu. **L'intégrale définissant $\mathcal F(f)(\xi)$ existe pour tout $\xi$.** L'inégalité triangulaire donne aussi $|\mathcal F(f)(\xi)|\leq\int_{\mathbb R}|f(x)|\,\mathrm{d}x$, indépendamment de la fréquence.

### Q5
> [!INDICATION]
> Faire tendre une suite de fréquences vers une fréquence fixée. Quel majorant de Q4 reste valable pour toute la suite ?

#### Solution

Soient $\xi\in\mathbb R$ et une suite $\xi_n\to\xi$. Pour chaque $x$, la continuité de l'exponentielle donne $f(x)E_{\xi_n}(x)\to f(x)E_\xi(x)$. Dans la variable d'intégration $x$, le module de chaque terme est majoré par la même fonction intégrable, à savoir $|f|$. Le théorème de convergence dominée donne
$$\lim_{n\to\infty}\mathcal F(f)(\xi_n)=\mathcal F(f)(\xi).$$
Le critère séquentiel établit **la continuité sur tout $\mathbb R$.**

> [!METHODE]
> Pour la continuité d'une intégrale à paramètre, préciser la variable dans laquelle on prend la limite et celle dans laquelle le majorant doit être intégrable. Ici, ce sont respectivement la fréquence et la position.

**I.C — Effet d'une dérivée.**

### Q6
> [!INDICATION]
> Exprimer $f(x)$ à partir de $f(0)$ et de l'intégrale de $f'$.

> [!INDICATION]
> Une fois l'existence d'une limite établie, tester ce qu'une limite non nulle impliquerait pour l'intégrale de $|f|$.

#### Solution

Comme $f$ est de classe $\mathcal C^1$, le théorème fondamental de l'analyse donne
$$f(x)=f(0)+\int_0^x f'(u)\,\mathrm{d}u.$$
L'intégrabilité de $f'$ assure la convergence de l'intégrale lorsque $x$ tend vers chacune des deux extrémités de $\mathbb R$. Il existe donc, de chaque côté, une limite finie $\ell$ de $f$. Si $\ell\neq 0$, alors $|f(x)|\geq |\ell|/2$ pour $x$ assez loin de ce côté. L'intégrale de $|f|$ divergerait. Par conséquent,
$$\boxed{\lim_{x\to-\infty}f(x)=\lim_{x\to+\infty}f(x)=0}$$

> [!PIEGE]
> La continuité et l'intégrabilité de $f$ seules ne garantissent pas que $f$ tende vers zéro : des pics de plus en plus étroits sont possibles. L'intégrabilité de $f'$ sert d'abord à prouver l'existence des limites.

### Q7
> [!INDICATION]
> Commencer l'intégration par parties sur un segment. Identifier le terme de bord avant de passer à la limite.

#### Solution

Comme $E_\xi'=-2i\pi\xi E_\xi$, l'intégration par parties donne
$$\int_{-R}^R f'(x)E_\xi(x)\,\mathrm{d}x
=[f(x)E_\xi(x)]_{-R}^R+2i\pi\xi\int_{-R}^R f(x)E_\xi(x)\,\mathrm{d}x.$$
Les deux termes aux bornes tendent vers zéro car leur module est celui de $f$ à la borne correspondante, traité en Q6. Comme $f$ et $f'$ sont intégrables, les intégrales sur les segments tendent vers les intégrales sur $\mathbb R$. On obtient
$$\boxed{\mathcal F(f')(\xi)=2i\pi\xi\,\mathcal F(f)(\xi)}$$
Le signe positif vient du signe négatif de l'intégration par parties combiné au signe négatif de l'exposant.

**I.D — Moments et transformée de Fourier de la gaussienne.**

### Q8
> [!INDICATION]
> Comparer aux deux infinis à une puissance intégrable, par exemple en multipliant la fonction par $x^2$.

#### Solution

Posons $u=x^2$. Lorsque $|x|\to\infty$, on a $u^{p+1}e^{-u}\to 0$ par croissance comparée. Ainsi
$$x^{2p}e^{-x^2}=o\left(\frac{1}{x^2}\right).$$
La fonction est positive, continue sur tout segment ; la comparaison à $1/x^2$ au voisinage de chaque infini prouve **son intégrabilité sur $\mathbb R$** pour chaque entier $p\geq 0$. Cela justifie la définition du moment $M_p$.

### Q9
> [!INDICATION]
> Dans le moment d'ordre supérieur, isoler le facteur $xe^{-x^2}$ pour avoir une primitive simple.

> [!INDICATION]
> Pour transformer le produit obtenu par itération, séparer les facteurs pairs et impairs de $(2p)!$.

#### Solution

On écrit l'intégrande de $M_{p+1}$ sous la forme $x^{2p+1}(xe^{-x^2})$. Une primitive du second facteur est $-e^{-x^2}/2$. L'intégration par parties est licite sur un segment et le produit de bord $x^{2p+1}e^{-x^2}$ tend vers zéro aux deux infinis. Il reste
$$M_{p+1}=\frac{2p+1}{2}M_p.$$
L'intégrale admise donne $M_0=\sqrt{\pi}$. Pour $p\geq 1$, l'itération introduit au numérateur $1\cdot3\cdots(2p-1)$ et au dénominateur $2^p$. Or le produit des facteurs pairs de $(2p)!$ est $2^p p!$. Après simplification,
$$\boxed{M_p=\sqrt{\pi}\frac{(2p)!}{2^{2p}p!}}$$
Cette formule inclut le cas $p=0$.

### Q10
> [!INDICATION]
> Partir de la série entière du cosinus et distinguer dans chaque terme le paramètre $\xi$ de la variable $x$.

#### Solution

Pour tout réel $z$, la série $\sum_{p\geq0}(-1)^p z^{2p}/(2p)!$ converge vers $\cos z$. En substituant $2\pi\xi x$ à $z$ et en multipliant par $e^{-x^2}$, on trouve
$$e^{-x^2}\cos(2\pi\xi x)=\sum_{p=0}^{\infty}c_p(\xi)e^{-x^2}x^{2p},$$
avec les coefficients réels
$$\boxed{c_p(\xi)=(-1)^p\frac{(2\pi\xi)^{2p}}{(2p)!}}$$
À ce stade, l'égalité vaut pour tout $x$, mais aucune intégration de série n'a encore été effectuée.

### Q11
> [!INDICATION]
> Séparer sinus et cosinus ; étudier la parité avant tout calcul.

> [!INDICATION]
> Pour la série qui reste, calculer la somme des intégrales des modules à l'aide des moments de Q9.

#### Solution

La partie en sinus est impaire ; elle est intégrable puisque son module est au plus $e^{-x^2}$. Son intégrale sur $\mathbb R$ est donc nulle. Pour intégrer la série du cosinus, observons que l'intégrale du module du terme d'indice $p$ vaut $|c_p(\xi)|M_p$. Les factorielles se simplifient :
$$|c_p(\xi)|M_p=\sqrt{\pi}\frac{(\pi^2\xi^2)^p}{p!}.$$
La somme sur $p$ est finie pour tout $\xi$ fixé, par convergence de la série exponentielle. Le théorème d'intégration terme à terme s'applique donc à Q10. En rétablissant le signe de $c_p(\xi)$, on obtient
$$\begin{aligned}
\int_{\mathbb R}e^{-x^2}e^{-2i\pi\xi x}\,\mathrm{d}x
&=\sqrt{\pi}\sum_{p=0}^\infty\frac{(-\pi^2\xi^2)^p}{p!}\\
&=\sqrt{\pi}\,e^{-\pi^2\xi^2}.
\end{aligned}$$

> [!PIEGE]
> La majoration $|\cos z|\leq 1$ concerne la somme de la série et non toutes ses sommes partielles. Elle ne justifie pas, à elle seule, l'échange entre intégrale et somme infinie.

### Q12
> [!INDICATION]
> Utiliser le même changement de variable qu'en Q2, mais suivre aussi son effet dans la phase de l'exponentielle complexe.

#### Solution

En posant $x=\sqrt{2}\sigma u$, le facteur de fréquence devient $e^{-2i\pi(\sqrt{2}\sigma\xi)u}$. Il faut donc appliquer Q11 à la fréquence $\sqrt{2}\sigma\xi$. Le facteur $1/\sqrt{\pi}$ provenant de la normalisation annule le $\sqrt{\pi}$ de Q11. D'où
$$\boxed{\widehat g_\sigma(\xi)=e^{-2\pi^2\sigma^2\xi^2}}$$
Or $1/(2\sigma'^2)=2\pi^2\sigma^2$ pour $\sigma'=1/(2\pi\sigma)$. La fonction $g_{\sigma'}$ a le même facteur exponentiel, mais possède en outre un préfacteur $1/(\sigma'\sqrt{2\pi})$. Ainsi $\widehat g_\sigma=\mu g_{\sigma'}$, avec $\mu=\sigma'\sqrt{2\pi}$.

> [!METHODE]
> Vérifier une normalisation de Fourier à la fréquence nulle : la valeur trouvée doit être l'intégrale de la fonction de départ. Ici $\widehat g_\sigma(0)=1$ quel que soit $\sigma$.

## Partie II — Équation de diffusion avec une condition initiale gaussienne

On vérifie d'abord un candidat, puis on considère une solution quelconque. La transformation porte sur $x$ seulement : le temps $t$ reste une variable de l'équation après transformation.

### Q13
> [!INDICATION]
> Prendre pour variable intermédiaire le carré du paramètre de la gaussienne.

> [!INDICATION]
> Dans la dérivée en temps, dériver à la fois le préfacteur et l'exposant. Comparer ensuite à deux dérivations en espace.

#### Solution

Notons $v=\sigma^2+2t$. Le candidat s'écrit
$$u(t,x)=\frac{1}{\sqrt{2\pi v}}e^{-x^2/(2v)}.$$
Il est de classe $\mathcal C^2$ car $v>0$. La dérivée en $v$ du logarithme de cette expression est $-1/(2v)+x^2/(2v^2)$. En tenant compte de $\mathrm{d}v/\mathrm{d}t=2$, on trouve
$$\partial_t u=\left(-\frac1v+\frac{x^2}{v^2}\right)u.$$
Pour la dérivation en $x$, $v$ est constant. La première dérivée est $\partial_xu=-(x/v)u$, puis
$$\partial_x^2 u=\left(-\frac1v+\frac{x^2}{v^2}\right)u.$$
Cela prouve i. Enfin $v\to\sigma^2>0$ lorsque $t\to0^+$ : par continuité de l'expression, la limite en tout $x$ est $g_\sigma(x)$, ce qui prouve iii.

> [!METHODE]
> La domination ii est admise pour ce candidat. On peut en comprendre la forme : pour $0<t<T$, on majore l'exponentielle par $e^{-x^2/(2(\sigma^2+2T))}$, et les inverses de $v$ par les puissances correspondantes de $1/\sigma^2$. Les dérivées spatiales n'introduisent qu'un polynôme de degré au plus deux devant ce majorant gaussien.

**II.A — Exploitation des hypothèses de domination.**

### Q14
> [!INDICATION]
> Choisir le $T$ de la condition ii après avoir fixé le temps où l'on veut définir la transformée.

#### Solution

Fixons $t>0$ et $\xi\in\mathbb R$. Choisissons $T>t$ de sorte que $t\in]0,T[$. Comme le facteur de Fourier a pour module 1,
$$|f(t,x)e^{-2i\pi\xi x}|\leq\phi_T(x).$$
La fonction de gauche est le module d'un intégrande continu et le majorant est intégrable sur $\mathbb R$ par ii. **La transformée spatiale $\widehat f(t,\xi)$ est donc bien définie.** On ne demande pas ici une intégrabilité dans les deux variables $(t,x)$.

### Q15
> [!INDICATION]
> Appliquer le critère séquentiel de limite à droite. Chercher une domination commune à toute la suite de temps.

#### Solution

Soit $(t_n)$ une suite de temps strictement positifs tendant vers zéro. Cette suite est bornée ; prenons $T>\sup_n t_n$. Pour chaque $x$, iii donne
$$f(t_n,x)e^{-2i\pi\xi x}\longrightarrow g_\sigma(x)e^{-2i\pi\xi x}.$$
Simultanément, le module des intégrandes est dominé par $\phi_T(x)$ pour tout $n$. On peut donc appliquer la convergence dominée dans l'intégrale en $x$. On trouve la même limite pour toute suite de temps tendant vers zéro par valeurs supérieures :
$$\boxed{\lim_{t\to0^+}\widehat f(t,\xi)=\widehat g_\sigma(\xi)}$$

### Q16
> [!INDICATION]
> Le théorème de dérivation sous l'intégrale demande un majorant de la dérivée de l'intégrande, et non seulement de l'intégrande.

> [!INDICATION]
> Aucune domination de dérivée temporelle n'est écrite dans ii. Utiliser l'équation i pour en obtenir une.

#### Solution

Fixons la fréquence et un intervalle $]0,T[$. L'intégrande de Q14 est intégrable en $x$ pour tout temps de cet intervalle. Pour chaque $x$, il est continûment dérivable en $t$, avec pour dérivée $\partial_t f(t,x)e^{-2i\pi\xi x}$. Or i donne, sur tout l'intervalle,
$$|\partial_t f(t,x)|=|\partial_x^2 f(t,x)|\leq\psi_T(x).$$
Le majorant $\psi_T$ est intégrable et indépendant de $t$. Les hypothèses de dérivation sous le signe intégral sont satisfaites. Tout $t>0$ appartenant à un tel intervalle,
$$\boxed{\partial_t\widehat f(t,\xi)=\int_{\mathbb R}\partial_t f(t,x)e^{-2i\pi\xi x}\,\mathrm{d}x}$$

### Q17
> [!INDICATION]
> Dans l'intégrale de Q16, remplacer la dérivée en temps, puis appliquer à deux reprises la propriété de Fourier de Q7.

#### Solution

À $t$ fixé, notons $h(x)=f(t,x)$. Les trois dominations de ii rendent respectivement $h$, $h'$ et $h''$ intégrables. Comme $h$ est de classe $\mathcal C^2$, on peut appliquer Q7 d'abord à $h'$, puis à $h$. En utilisant i pour la première égalité après Q16, il vient
$$\begin{aligned}
\partial_t\widehat f(t,\xi)&=\mathcal F(h'')(\xi)\\
&=2i\pi\xi\,\mathcal F(h')(\xi)\\
&=(2i\pi\xi)^2\mathcal F(h)(\xi).
\end{aligned}$$
Ainsi
$$\boxed{\partial_t\widehat f(t,\xi)=-4\pi^2\xi^2\widehat f(t,\xi)}$$

> [!METHODE]
> L'équation aux dérivées partielles est devenue une équation différentielle ordinaire en $t$ pour chaque fréquence. Le signe négatif vient de $i^2$ ; c'est lui qui conduit à l'atténuation des fréquences non nulles.

**II.B — Résolution en temps.**

### Q18
> [!INDICATION]
> À fréquence fixée, chercher un facteur exponentiel qui rende la dérivée du produit nulle.

> [!INDICATION]
> Pour préciser la nature réelle ou complexe de la constante, examiner la partie imaginaire à la limite initiale.

#### Solution

Pour tout $\xi$, Q17 entraîne
$$\frac{\mathrm{d}}{\mathrm{d}t}\left(e^{4\pi^2\xi^2t}\widehat f(t,\xi)\right)=0.$$
Le produit est donc constant sur l'intervalle $]0,+\infty[$. Appelons sa valeur $K(\xi)$. Pour savoir si elle est réelle, faisons tendre $t$ vers zéro : le facteur exponentiel tend vers 1, et Q15 donne une limite réelle pour $\widehat f(t,\xi)$, car la transformée de la gaussienne est réelle par Q12. La partie imaginaire de la constante est donc nulle. On a bien $K(\xi)\in\mathbb R$ et
$$\boxed{\widehat f(t,\xi)=K(\xi)e^{-4\pi^2\xi^2t}}$$

> [!PIEGE]
> Une fonction réelle n'a pas nécessairement une transformée de Fourier réelle. C'est ici la donnée initiale gaussienne qui permet de conclure à la réalité de la constante.

### Q19
> [!INDICATION]
> Revenir à la condition initiale transformée. Ne pas substituer directement $t=0$ à un temps strictement positif.

#### Solution

Dans l'identité de Q18, le facteur qui multiplie $K(\xi)$ tend vers 1 lorsque $t\to0^+$. La limite du membre de gauche est connue par Q15. La constante est donc précisément la transformée de la donnée initiale à la fréquence considérée :
$$\boxed{K(\xi)=\widehat g_\sigma(\xi)=e^{-2\pi^2\sigma^2\xi^2}}$$
La dernière expression utilise la convention de Fourier de Q12.

**II.C — Retour à la position.**

### Q20
> [!INDICATION]
> Distinguer, dans la solution transformée, le facteur provenant de la donnée initiale et celui provenant de l'évolution temporelle.

#### Solution

Par Q12 et Q19, la dépendance en fréquence de $K$ est une exponentielle de $-2\pi^2\sigma^2\xi^2$, à un préfacteur réel $\nu_\sigma$ près. Dans Q18, elle est multipliée par l'exponentielle de $-4\pi^2t\xi^2$. Les deux exposants s'ajoutent, tandis que le préfacteur reste indépendant de $t$ et de $\xi$. On retrouve la forme demandée :
$$\boxed{\widehat f(t,\xi)=\nu_\sigma\exp\big(-2\pi^2(\sigma^2+2t)\xi^2\big)}$$

### Q21
> [!INDICATION]
> Évaluer la transformée à une fréquence pour laquelle l'intégrale de la donnée initiale ne contient plus d'oscillations.

#### Solution

À $\xi=0$, l'exponentielle de Q20 vaut 1 ; on lit donc $\widehat f(t,0)=\nu_\sigma$. Q18 donne à la même fréquence $\widehat f(t,0)=K(0)$. Or $K(0)$ est l'intégrale de $g_\sigma$ par Q19. Sa valeur est connue depuis Q2, d'où
$$\boxed{\nu_\sigma=1}$$
Cette vérification à la fréquence nulle permet de conclure même si l'on n'a gardé de Q12 que la forme de la gaussienne transformée.

### Q22
> [!INDICATION]
> À temps fixé, comparer Q20 à la transformée d'une gaussienne de paramètre à choisir. Vérifier les hypothèses du résultat d'injectivité.

#### Solution

Posons $s=\sqrt{\sigma^2+2t}$, qui est un réel strictement positif. La formule de Q12, appliquée à $g_s$, donne une transformée proportionnelle à $e^{-2\pi^2s^2\xi^2}$. Son coefficient $c_s$ n'est pas nul puisque la valeur en $\xi=0$ est l'intégrale de $g_s$, égale à 1. Par Q20 et par linéarité de la transformation,
$$\mathcal F(f(t,\cdot))=\mathcal F\big((\nu_\sigma/c_s)g_s\big).$$
Pour ce $t$, les deux fonctions à transformer sont réelles, continues et intégrables : c'est précisément le cadre de l'injectivité admise. Ainsi, avec $\lambda_{t,\sigma}=\nu_\sigma/c_s$,
$$\boxed{f(t,\cdot)=\lambda_{t,\sigma}g_{\sqrt{\sigma^2+2t}}}$$

> [!METHODE]
> Lorsqu'une transformée connue coïncide avec celle que l'on a obtenue, l'injectivité suffit pour identifier la fonction. Il n'est pas nécessaire d'introduire une formule d'inversion de Fourier.

### Q23
> [!INDICATION]
> Reconnaître l'intégrale spatiale de $f$ comme une valeur particulière de sa transformée.

#### Solution

La masse $I(t)$ existe par Q14 et vaut $\widehat f(t,0)$. On peut donc appliquer Q17 directement à $\xi=0$. Le coefficient de l'équation différentielle s'annule à cette fréquence, d'où $I'(t)=0$ pour tout $t>0$. Comme l'ensemble des temps considérés est un intervalle, **$I$ est constante.**

### Q24
> [!INDICATION]
> Intégrer la relation de proportionnalité de Q22. Pour identifier la constante de Q23, utiliser sa limite quand $t\to0^+$.

#### Solution

Puisque $g_{\sqrt{\sigma^2+2t}}$ est de masse 1, Q22 donne $\lambda_{t,\sigma}=I(t)$. Par Q23, cette quantité ne dépend pas du temps. Pour en trouver la valeur sans supposer $f$ définie au temps zéro, on utilise Q15 à la fréquence nulle : la limite est $\widehat g_\sigma(0)=1$. D'où
$$\boxed{f(t,x)=\frac{1}{\sqrt{2\pi(\sigma^2+2t)}}\exp\left(-\frac{x^2}{2(\sigma^2+2t)}\right)}$$
Toute solution sous les hypothèses du sujet a cette expression. Réciproquement Q13 et la domination admise assurent son existence. **La diffusion conserve la masse et augmente la variance de $2t$.**

## Partie III — Étude numérique

Le domaine spatial est maintenant le segment $[0,1]$, avec valeurs nulles aux extrémités. On approche la dérivée en temps par une différence en avant et la dérivée seconde en espace par une différence centrée. La stabilité demandée porte sur la répétition du pas de calcul.

**III.A — Justification des différences.**

### Q25
> [!INDICATION]
> Fixer la position ; il ne reste qu'une fonction d'une variable dans le quotient.

#### Solution

Pour $t>0$ et $0<x<1$, la fonction $s\mapsto f(s,x)$ est dérivable au point $t$. On reconnaît son taux d'accroissement, donc
$$\boxed{\lim_{\theta\to0}\frac{f(t+\theta,x)-f(t,x)}{\theta}=\partial_t f(t,x)}$$
Cette dérivée coïncide avec $\partial_x^2 f(t,x)$ puisque $f$ vérifie l'équation de diffusion.

### Q26
> [!INDICATION]
> Écrire deux développements de Taylor-Young au même point spatial, l'un avec l'accroissement $h$, l'autre avec $-h$.

#### Solution

À temps fixé, $x$ est intérieur au segment, donc $x+h$ et $x-h$ restent dans le domaine pour $|h|$ assez petit. Comme $f(t,\cdot)$ est de classe $\mathcal C^2$, on a
$$f(t,x\pm h)=f(t,x)\pm h\partial_x f(t,x)+\frac{h^2}{2}\partial_x^2 f(t,x)+o(h^2).$$
En sommant les deux développements, les termes linéaires s'annulent et les deux termes quadratiques s'ajoutent. Le quotient centré est ainsi $\partial_x^2 f(t,x)+o(1)$, d'où
$$\boxed{\lim_{h\to0}\frac{f(t,x+h)-2f(t,x)+f(t,x-h)}{h^2}=\partial_x^2 f(t,x)}$$

> [!PIEGE]
> Les arguments du résultat restent dans l'ordre $(t,x)$. Avec la seule régularité $\mathcal C^2$, ce calcul donne la limite, pas nécessairement une erreur en $O(h^2)$ après division.

**III.B — Itération matricielle et stabilité.**

### Q27
> [!INDICATION]
> Isoler la nouvelle valeur au rang $k$, puis examiner séparément ce que deviennent les deux voisins pour la première et la dernière composante.

#### Solution

Avec $r=\tau/\delta^2$, la relation imposée s'écrit
$$f_{n+1}(k)=rf_n(k-1)+(1-2r)f_n(k)+rf_n(k+1).$$
Le vecteur $F_n$ ne contient que les $q$ valeurs intérieures. Pour $2\leq k\leq q-1$, la ligne $k$ de $B$ additionne les deux voisins. Pour $k=1$, elle prend seulement $f_n(2)$, ce qui revient à ajouter $f_n(0)=0$ ; l'argument est identique pour $k=q$ avec $f_n(q+1)=0$. Le coefficient du terme central correspond à $(1-2r)I_q$. On en déduit
$$\boxed{F_{n+1}=AF_n}$$

### Q28
> [!INDICATION]
> Quelle propriété visible des deux matrices permet d'appliquer le théorème spectral ? Pour la puissance, utiliser Q27 comme étape de récurrence.

#### Solution

L'entrée $B_{ij}$ dépend seulement de $|i-j|$, donc la matrice réelle $B$ est symétrique. Il en est de même de $A$, combinaison linéaire de $I_q$ et de $B$. Le théorème spectral assure **une diagonalisation dans une base orthonormée réelle** pour chacune.

Pour $n=0$, la formule à prouver est vraie car $A^0=I_q$. Si $F_n=A^nF_0$, la multiplication par $A$ dans Q27 donne $F_{n+1}=A^{n+1}F_0$. Par récurrence,
$$\boxed{F_n=A^nF_0\quad(n\in\mathbb N)}$$

### Q29
> [!INDICATION]
> Décomposer la donnée initiale dans une base orthonormée de vecteurs propres. Comment une composante évolue-t-elle après $n$ pas ?

> [!INDICATION]
> Pour établir la nécessité, le choix de $F_0$ est libre : tester un seul vecteur propre à la fois.

#### Solution

Notons $u_1,\ldots,u_q$ les vecteurs d'une telle base pour $A$ et $\alpha_j$ les valeurs propres. Une donnée initiale $F_0=\sum_j a_j u_j$ donne, après $n$ pas,
$$F_n=\sum_{j=1}^q a_j\alpha_j^n u_j.$$
Si $|\alpha_j|\leq 1$ pour chaque $j$, l'orthonormalité donne
$$\|F_n\|_2^2=\sum_{j=1}^q |a_j|^2|\alpha_j|^{2n}\leq\|F_0\|_2^2.$$
Toute trajectoire est donc bornée. Inversement, si une valeur propre vérifie $|\alpha_j|>1$, la norme de la trajectoire de $F_0=u_j$ vaut $|\alpha_j|^n$ et tend vers l'infini. Comme les valeurs propres sont réelles, **le critère nécessaire et suffisant est $\operatorname{Sp}(A)\subset[-1,1]$.**

> [!PIEGE]
> Il est question de bornitude, non de convergence vers zéro. Un mode de valeur propre $-1$ alterne de signe sans croître ; il n'a pas à être exclu.

### Q30
> [!INDICATION]
> Écrire une seule ligne de $BY=\lambda Y$, choisie là où le module de la composante de $Y$ est maximal.

#### Solution

Prenons $m$ tel que $|y_m|=\max_{1\leq k\leq q}|y_k|$. Ce maximum est strictement positif car un vecteur propre n'est pas nul. Dans la ligne $m$, il y a au plus deux voisins ; chacun est de module au plus $|y_m|$. L'inégalité triangulaire donne
$$|\lambda|\,|y_m|\leq 2|y_m|.$$
Après division, $|\lambda|\leq 2$. Or $\lambda$ est réelle par symétrie de $B$. Ainsi $\lambda/2$ appartient à $[-1,1]$ ; par continuité et stricte décroissance du cosinus sur $[0,\pi]$, il existe un unique $\theta$ dans cet intervalle tel que
$$\boxed{\lambda=2\cos\theta}$$

### Q31
> [!INDICATION]
> Chercher une même écriture pour toutes les lignes, y compris celles où le voisin extérieur n'est pas dans le vecteur.

#### Solution

Pour un indice intérieur, la ligne $k$ de l'équation propre exprime que la somme des deux composantes voisines vaut $\lambda y_k$. La première ligne donne $y_2=\lambda y_1$ ; la dernière donne $y_{q-1}=\lambda y_q$. Ces deux relations se mettent sous la même forme que les autres en posant $y_0=y_{q+1}=0$. On obtient
$$\boxed{y_{k-1}-\lambda y_k+y_{k+1}=0\qquad(1\leq k\leq q)}$$
Les deux valeurs ajoutées sont des conditions aux bords de la récurrence, et non de nouvelles inconnues.

### Q32
> [!INDICATION]
> Étudier le polynôme caractéristique de la récurrence. Traiter à part les deux valeurs de $\theta$ pour lesquelles il a une racine double.

> [!INDICATION]
> Dans le cas de racines distinctes, écrire la solution avec sinus et cosinus, puis imposer les deux conditions de bord.

#### Solution

Le polynôme caractéristique est $z^2-\lambda z+1$. Si $\lambda=2$ ou $\lambda=-2$, la racine double est $a=\lambda/2$, et le terme général est $(C+Dk)a^k$. La condition $y_0=0$ impose $C=0$. Au rang $q+1$, la seconde condition impose alors $D=0$. Cela donnerait le vecteur nul : ces deux cas sont exclus.

Il reste $0<\theta<\pi$. Comme $\lambda=2\cos\theta$, les racines sont $e^{i\theta}$ et $e^{-i\theta}$, distinctes. On écrit donc
$$y_k=C\cos(k\theta)+D\sin(k\theta).$$
Au rang zéro, on trouve $C=0$. Alors $D\neq 0$ puisque $Y$ n'est pas nul. La condition $y_{q+1}=0$ devient $\sin((q+1)\theta)=0$. Ainsi $(q+1)\theta$ est un multiple entier de $\pi$, strictement compris entre 0 et $(q+1)\pi$. D'où
$$\boxed{\lambda=2\cos\left(\frac{j\pi}{q+1}\right),\qquad j\in\{1,\ldots,q\}}$$

> [!PIEGE]
> Si l'on propose d'emblée un vecteur de composantes $\sin(k\theta)$, on ne traite pas les cas $\theta=0$ et $\theta=\pi$ : ce vecteur y est nul. Il faut exclure ces valeurs pour les véritables vecteurs propres.

### Q33
> [!INDICATION]
> Q32 fournit des candidats. Vérifier la réciproque en construisant un vecteur non nul pour chaque indice, puis compter les directions obtenues.

#### Solution

Pour $1\leq j\leq q$, notons $\theta_j=j\pi/(q+1)$ et considérons le vecteur colonne
$$v_j=\begin{pmatrix}\sin(\theta_j)\\ \vdots\\ \sin(q\theta_j)\end{pmatrix}.$$
Sa première composante est strictement positive. Aux indices extérieurs 0 et $q+1$, la formule du sinus donne zéro. Par conséquent, la formule
$$\sin((k-1)\theta_j)+\sin((k+1)\theta_j)=2\cos(\theta_j)\sin(k\theta_j)$$
est exactement l'équation propre pour chaque ligne de $B$. Les $q$ nombres $2\cos\theta_j$ sont distincts car les angles augmentent strictement dans $]0,\pi[$. Les vecteurs propres associés sont donc linéairement indépendants, et leur nombre est la dimension de l'espace. Ainsi **$(v_j)_{1\leq j\leq q}$ est une base propre**, avec
$$\boxed{\operatorname{Sp}(B)=\{2\cos\theta_j:1\leq j\leq q\}}$$

### Q34
> [!INDICATION]
> Utiliser les mêmes vecteurs propres pour la matrice affine en $B$. Laquelle des deux bornes de l'intervalle de stabilité faut-il surveiller ?

> [!INDICATION]
> Distinguer le seuil obtenu pour une taille fixée du seuil qui doit rester valable lorsque le nombre de mailles augmente.

#### Solution

Sur le vecteur $v_j$, la matrice $A$ agit par multiplication par
$$\alpha_j=1-2r+2r\cos\theta_j.$$
Comme $r>0$, toutes ces valeurs sont strictement inférieures à 1 et décroissent avec $j$. Pour appliquer Q29, il suffit de contrôler $\alpha_q$, la plus petite. L'angle $\theta_q$ est le supplémentaire de $\pi/(q+1)$, donc
$$\alpha_q=1-2r\left(1+\cos\frac{\pi}{q+1}\right).$$
À **$q$ fixé**, l'inégalité $\alpha_q\geq-1$ équivaut à
$$r\leq\frac{1}{1+\cos(\pi/(q+1))}.$$
Ce seuil est supérieur à $1/2$, mais tend vers $1/2$ quand $q\to\infty$. Ainsi $r\leq 1/2$ convient pour chaque $q$. Si $r>1/2$, on peut choisir $q$ assez grand pour que le seuil à $q$ fixé soit dépassé ; prendre alors $F_0=v_q$ donne une suite non bornée. La condition cherchée est donc
$$\boxed{0<r\leq\frac12\quad\Longleftrightarrow\quad 0<\tau\leq\frac{\delta^2}{2}}$$

> [!METHODE]
> Si l'on divise le pas spatial par deux, le pas temporel maximal est divisé par quatre. C'est la conséquence pratique du carré de $\delta$ dans la condition de stabilité.

## Partie IV — Équation de diffusion et marche aléatoire

La variable $S_n$ est une position comptée en nombre de mailles ; la position physique est $\delta S_n$. On commence par compter les pas à droite, puis on compare la propagation de la loi de position avec la mise à jour de la partie III.

**IV.A — Loi de la position.**

### Q35
> [!INDICATION]
> Examiner les deux valeurs que peut prendre $(X_n+1)/2$. Que compte leur somme sur les $n$ premiers pas ?

#### Solution

Lorsque $X_n=-1$, $Y_n$ vaut 0 ; lorsque $X_n=1$, $Y_n$ vaut 1. Les deux événements sont équiprobables, donc **$Y_n$ suit la loi de Bernoulli de paramètre $1/2$**. De plus, appliquer la même transformation déterministe séparément aux variables $X_j$ préserve leur indépendance.

$Z_n$ compte les pas à droite dans $n$ épreuves indépendantes de même probabilité de succès. C'est donc une **loi binomiale de paramètres $n$ et $1/2$** ; pour $0\leq j\leq n$,
$$\mathbb P(Z_n=j)=\binom{n}{j}2^{-n}.$$

### Q36
> [!INDICATION]
> Exprimer le nombre de pas à gauche en fonction du nombre de pas à droite, puis écrire le déplacement net.

#### Solution

S'il y a $Z_n$ pas à droite, il y a $n-Z_n$ pas à gauche. La somme algébrique des déplacements est ainsi
$$S_n=2Z_n-n.$$
Par conséquent, $S_n+n$ est toujours un entier pair. Si $n+k$ est impair, l'événement $S_n=k$ est impossible :
$$\boxed{\mathbb P(S_n=k)=0\quad\text{si }k\not\equiv n\pmod 2}$$

### Q37
> [!INDICATION]
> Pour la parité accessible, traduire la position finale imposée en un nombre précis de succès dans la loi de Q35.

#### Solution

La relation de Q36 donne une équivalence d'événements : $S_n=k$ si et seulement si $Z_n=(n+k)/2$. L'hypothèse de même parité assure que ce dernier nombre est entier ; les bornes $-n\leq k\leq n$ assurent qu'il est compris entre 0 et $n$. La loi binomiale donne donc
$$\boxed{\mathbb P(S_n=k)=\binom{n}{(n+k)/2}\frac{1}{2^n}}$$
Le coefficient compte les choix des instants où la marche est allée à droite, et chaque suite particulière de $n$ pas a probabilité $2^{-n}$.

**IV.B — Passage aux échelles physiques.**

### Q38
> [!INDICATION]
> Calculer d'abord la variance d'un seul signe de Rademacher ; distinguer ensuite le nombre de pas du facteur de longueur.

#### Solution

Par symétrie, $\mathbb E(X_j)=0$. Puisque $X_j^2=1$, sa variance est 1. Pour un nombre entier $m$ de pas, l'indépendance implique l'additivité des variances, donc $\mathbb V(S_m)=m$. Le nombre de pas achevés au temps 1 est $\lfloor1/\tau\rfloor$. Si $\tau>1$, aucun pas n'est achevé ; on prolonge la notation par la somme vide $S_0=0$.

La multiplication d'une variable par $\delta$ multiplie sa variance par $\delta^2$. Finalement,
$$\boxed{\mathbb V\!\left(\delta S_{\lfloor1/\tau\rfloor}\right)=\delta^2\left\lfloor\frac{1}{\tau}\right\rfloor}$$

### Q39
> [!INDICATION]
> Encadrer la partie entière entre deux nombres distants d'une unité. L'erreur est-elle négligeable par rapport au nombre de pas ?

#### Solution

Pour $\tau>0$, on a $1/\tau-1<\lfloor1/\tau\rfloor\leq 1/\tau$. En multipliant par $\tau$, le théorème d'encadrement donne
$$\lim_{\tau\to0^+}\tau\left\lfloor\frac1\tau\right\rfloor=1.$$
Pour tout réel $\delta\neq 0$, c'est exactement la limite du rapport de la variance de Q38 à $\delta^2/\tau$. Par suite,
$$\boxed{\mathbb V\!\left(\delta S_{\lfloor1/\tau\rfloor}\right)\sim\frac{\delta^2}{\tau}}$$
Si l'on inclut $\delta=0$, les deux expressions sont exactement nulles. La forme multiplicative « variance $=(\delta^2/\tau)(1+o(1))$ » reste vraie, mais on ne peut plus utiliser une définition par quotient.

> [!METHODE]
> La quantité $\delta^2/\tau$ est la variance d'un pas rapportée à sa durée. L'écart entre la durée 1 et le temps du dernier pas achevé explique la partie entière dans la formule exacte.

### Q40
> [!INDICATION]
> Pour arriver au site $k$, de quels sites la particule pouvait-elle venir ? Séparer les événements selon le dernier pas.

> [!INDICATION]
> Une fois la relation entre deux instants obtenue, en faire apparaître la différence en temps et la différence seconde en espace.

#### Solution

L'événement $S_{n+1}=k$ est la réunion disjointe des deux possibilités suivantes : être en $k-1$ puis avancer, ou être en $k+1$ puis reculer. Comme $S_n$ dépend des $n$ premiers pas seulement, $X_{n+1}$ est indépendant de $S_n$. Chaque possibilité a donc pour probabilité la moitié de la probabilité de sa position de départ :
$$p_{n+1}(k)=\tfrac12p_n(k-1)+\tfrac12p_n(k+1).$$
En retranchant $p_n(k)$, le membre de droite devient la moitié de la différence seconde non divisée. En divisant par le pas de temps et en faisant apparaître le carré du pas spatial, il vient
$$\boxed{\frac{p_{n+1}(k)-p_n(k)}{\tau}
=\frac{\delta^2}{2\tau}\frac{p_n(k+1)-2p_n(k)+p_n(k-1)}{\delta^2}}$$
C'est une identité discrète, sans passage à la limite.

### Q41
> [!INDICATION]
> Comparer le coefficient devant la différence seconde en Q40 à celui de l'équation de diffusion du sujet.

> [!INDICATION]
> Pour interpréter aussi les pas de temps strictement inférieurs au seuil, envisager qu'une particule puisse, en plus des deux sauts possibles, rester sur place.

#### Solution

La marche qui saute nécessairement d'une maille a une variance $\delta^2$ par pas et, d'après Q40, un coefficient de diffusion $D=\delta^2/(2\tau)$. Pour reproduire exactement le schéma de coefficient $D=1$, il lui faut donc $\delta^2=2\tau$ : c'est le **seuil** $r=1/2$.

Que représente alors toute la plage de stabilité ? Dans Q27, les coefficients des deux voisins sont $r$ et celui du site central est $1-2r$. Leur somme vaut 1. On peut donc interpréter la mise à jour comme la propagation d'une loi de position avec les transitions suivantes :

| Déplacement durant $\tau$ | $-\delta$ | $0$ | $+\delta$ |
|---|---:|---:|---:|
| Probabilité | $r$ | $1-2r$ | $r$ |

Ces nombres sont tous positifs ou nuls précisément lorsque $r\leq 1/2$, sachant que $r>0$. Sur le segment de la partie III, on ne compte plus la particule dès qu'elle atteint un bord : la formule reste celle des probabilités aux sites intérieurs.

Le déplacement est centré et sa variance en un pas vaut $2r\delta^2=2\tau$. On retrouve la variance par unité de temps 2 de la diffusion de coefficient 1. La marche **sans** attente offrirait, elle, une variance par unité de temps $\delta^2/\tau=1/r$, conformément à Q38–Q39. **La stabilité signifie que cette variance disponible est au moins égale à 2** : on peut l'ajuster à 2 par des attentes. Au-delà du seuil, il faudrait une probabilité d'attente négative, ou, de façon équivalente, une variance en un pas supérieure à $\delta^2$.

## Bilan

- **Intégrales à paramètre.** Pour faire passer une limite sous l'intégrale, dominer l'intégrande ; pour dériver, dominer sa dérivée. En Q16, c'est l'équation de diffusion elle-même qui fournit la domination manquante.
- **Fourier et diffusion.** Une dérivée seconde spatiale donne un multiplicateur négatif. Les fréquences non nulles sont amorties, la fréquence nulle conserve la masse. Pour la gaussienne normalisée, c'est la variance, non l'écart type, qui augmente linéairement en temps.
- **Stabilité spectrale.** Tester toute donnée initiale revient ici à tester chaque vecteur propre. Après avoir identifié les modes sinus grâce aux valeurs de bord, il reste à examiner le plus défavorable lorsque le maillage varie.
- **Sens du seuil.** La condition $\tau\leq\delta^2/2$ a deux lectures : aucun mode discret n'est amplifié en module, et les trois poids de mise à jour peuvent être des probabilités. La marche sans attente correspond à l'égalité, non à toute la plage stable.
