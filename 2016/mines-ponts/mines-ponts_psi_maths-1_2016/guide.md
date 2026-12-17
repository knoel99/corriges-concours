# Mines-Ponts PSI — Maths 1 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Être en zéro à la date $n$, y revenir **pour la première fois** à cette date et ne **pas encore** y être revenu sont trois événements différents. Le premier se traite par dénombrement ; pour passer aux deux autres, le sujet décompose les trajectoires selon leur dernier passage en zéro et traduit cette décomposition en séries entières.

- **A — Préliminaire (Q1).** Le développement du binôme permet de sommer la série des probabilités de présence en zéro.
- **B — Identité de Karamata (Q2 à Q7).** Une fonction qui coupe la somme à un indice précis relie une limite en $1^-$ aux sommes partielles des coefficients.
- **C — Théorème taubérien (Q8 à Q11).** La décroissance permet de retrouver un coefficient à partir de deux moyennes de termes voisins.
- **D — Marche aléatoire (Q12 à Q22).** L’indépendance des pas, une partition et un produit de Cauchy conduisent à la probabilité de non-retour, puis à la loi du premier retour.

**Gestion des trois heures.** On peut réserver 45 minutes à A et B, 35 minutes à C, 90 minutes à D et 10 minutes à la relecture. Les calculs de Q3, Q5, Q12 et Q17 sont accessibles indépendamment des passages plus délicats. En particulier, un blocage sur l’encadrement de C n’empêche pas de traiter D jusqu’à Q18. À la relecture, vérifier la constante de normalisation en Q19 et le traitement de $x=1$ en Q21.

## Partie A — Préliminaire

Le développement utile est celui d’une puissance non entière. Il faut en identifier les coefficients sous une forme qui, en D, pourra aussi se lire comme une probabilité binomiale.

### Q1
> [!INDICATION]
> Partir du développement de $(1+u)^r$ sur $|u|<1$. Tenir compte à la fois du signe de $u$ et des signes dans le coefficient binomial.

> [!INDICATION]
> Pour écrire le produit $1\cdot3\cdots(2k-1)$ à l’aide de factorielles, isoler les facteurs pairs de $(2k)!$.

#### Solution

On prend $r=-1/2$ et $u=-x$. Le développement du binôme est valable pour tout $x\in]-1,1[$. Pour $k\ge1$, les $k$ signes négatifs venant du coefficient de $u^k$ compensent ceux venant de $(-x)^k$. Le coefficient de $x^k$ est donc
$$
c_k=\frac{1\cdot3\cdots(2k-1)}{2^k k!}.
$$
Dans $(2k)!$, les facteurs pairs ont pour produit $2^k k!$ ; les facteurs impairs ont donc pour produit $(2k)!/(2^k k!)$. Ainsi
$$
\begin{aligned}
c_k
&=\frac{(2k)!}{4^k(k!)^2}\\
&=\frac{\binom{2k}{k}}{4^k}.
\end{aligned}
$$
Cette dernière expression donne aussi le bon terme constant $c_0=1$. On obtient
$$\boxed{(1-x)^{-1/2}=\sum_{k=0}^{\infty}c_k x^k}$$

## Partie B — Identité de Karamata

L’hypothèse porte sur la fonction $f(x)=\sum_{k\ge0}a_kx^k$, pas directement sur les $a_k$. On commence par changer l’échelle de la variable dans $f$. L’identité concernant la fonction discontinue $h$ est ensuite **admise** ; le travail consiste à choisir la variable de façon à faire apparaître une somme partielle.

### Q2
> [!INDICATION]
> À quel point faut-il évaluer $f$ pour retrouver l’exposant $(p+1)k$ ?

> [!INDICATION]
> Faire apparaître le facteur qui accompagne $f$ dans l’hypothèse de limite. Factoriser ensuite une différence de puissances.

#### Solution

Écrivons $y=x^{p+1}$. Pour $x$ positif tendant vers $1$ par valeurs inférieures, $y$ tend également vers $1^-$. L’hypothèse donne donc une limite pour $\sqrt{1-y}\,f(y)$. Pour obtenir la quantité cherchée, il reste à la multiplier par un rapport :
$$
\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^{(p+1)k}
=\sqrt{\frac{1-x}{1-x^{p+1}}}\,\sqrt{1-y}\,f(y).
$$
Le carré du premier facteur vaut l’inverse de $1+x+\cdots+x^p$, somme qui tend vers $p+1$. Le second facteur tend vers $\sqrt\pi$. Par produit,
$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^{(p+1)k}=\frac{\sqrt\pi}{\sqrt{p+1}}}$$
Pour $p=0$, on retrouve bien l’hypothèse initiale.

### Q3
> [!INDICATION]
> Examiner séparément l’intégrabilité près de $0$ et près de $+\infty$. Pour le calcul, choisir une nouvelle variable qui ramène l’exponentielle à celle de l’intégrale admise.

#### Solution

Notons $q=p+1$, qui est strictement positif. Lorsque $t\to0^+$, le numérateur $e^{-qt}$ tend vers $1$ : la singularité est équivalente à $t^{-1/2}$, dont l’intégrale converge en $0$. Pour $t\ge1$, l’intégrande est compris entre $0$ et $e^{-qt}$ ; cette dernière fonction a une intégrale finie sur $[1,+\infty[$.

On peut donc poser $u=qt$ dans l’intégrale impropre. Le facteur de changement d’échelle est donné par
$$
\frac{\mathrm dt}{\sqrt t}=\frac{\mathrm du}{\sqrt q\,\sqrt u}.
$$
L’intégrale de référence fournie par l’énoncé donne alors
$$
\begin{aligned}
I_p:=\int_0^{+\infty}\frac{e^{-(p+1)t}}{\sqrt t}\,\mathrm dt
&=\frac{1}{\sqrt{p+1}}\int_0^{+\infty}\frac{e^{-u}}{\sqrt u}\,\mathrm du\\
&=\frac{\sqrt\pi}{\sqrt{p+1}}.
\end{aligned}
$$
C’est la valeur obtenue en Q2, d’où l’identité
$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^{(p+1)k}=I_p}$$

### Q4
> [!INDICATION]
> Essayer d’abord un monôme. Combien de limites faut-il ensuite additionner pour traiter un polynôme fixé ?

#### Solution

Pour $Q(z)=z^p$, le terme $x^kQ(x^k)$ vaut $x^{(p+1)k}$. De même, le produit $e^{-t}Q(e^{-t})$ devient $e^{-(p+1)t}$. Q3 est donc l’identité voulue pour ce monôme.

Considérons à présent $Q(z)=\sum_{p=0}^{d}q_p z^p$. Les expressions à comparer sont bien définies : si $M$ est le maximum de $|Q|$ sur $[-1,1]$, la valeur absolue du terme d’indice $k$ est au plus $M|a_k x^k|$. Dans l’intégrale, on peut de même majorer la valeur absolue de l’intégrande par $Me^{-t}/\sqrt t$.

Multiplions l’identité de Q3 par $q_p$ et sommons de $p=0$ à $p=d$. La somme sur $p$ étant finie, on peut prendre sa limite terme à terme et utiliser la linéarité de l’intégrale. Il vient
$$\boxed{\lim_{x\to1^-}\sqrt{1-x}\sum_{k=0}^{\infty}a_k x^k Q(x^k)=\int_0^{+\infty}\frac{e^{-t}Q(e^{-t})}{\sqrt t}\,\mathrm dt}$$

> [!PIEGE]
> La bornitude de $Q$ justifie les convergences, mais c’est sa décomposition en une somme **finie** de monômes qui justifie l’identité. On ne peut pas simplement remplacer $Q$ par n’importe quelle fonction bornée.

### Q5
> [!INDICATION]
> Traduire en une condition sur $t$ la condition qui sélectionne la seconde branche de $h$. Que devient alors le produit situé au numérateur ?

#### Solution

L’exponentielle $e^{-t}$ décroît. Pour $t>0$, la condition $e^{-t}\in[e^{-1},1]$ équivaut à $0<t\le1$. Sur cet intervalle, $h(e^{-t})$ est l’inverse de $e^{-t}$, donc le numérateur vaut $1$. Pour $t>1$, le numérateur est nul. Il n’y a donc aucune difficulté à l’infini, et la singularité en zéro est intégrable :
$$
\begin{aligned}
\int_0^{+\infty}\frac{e^{-t}h(e^{-t})}{\sqrt t}\,\mathrm dt
&=\int_0^1 t^{-1/2}\,\mathrm dt\\
&=\boxed{2}.
\end{aligned}
$$

### Q6
> [!INDICATION]
> Pour $x$ fixé, suivre $x^k$ lorsque $k$ augmente et repérer sa position par rapport au seuil de $h$.

#### Solution

Si $0<x<1$, alors $x^k\to0$. Il existe donc un rang à partir duquel $x^k<e^{-1}$, et tous les termes correspondants sont nuls. Avant ce rang, un terme tel que $x^k\ge e^{-1}$ vaut tout simplement $a_k$, puisque $h(x^k)=1/x^k$.

Pour $x=0$, on prend $x^0=1$ comme dans toute série entière. Le terme constant vaut $a_0$ et les suivants sont nuls. **La série est ainsi absolument convergente sur $[0,1[$ ; pour chaque $x$ fixé, sa somme se réduit à une somme finie.**

### Q7
> [!INDICATION]
> Pour la valeur de $x$ indiquée par le sujet, traduire le seuil de $h$ en une inégalité sur l’indice entier $k$.

> [!INDICATION]
> Une fois l’identité admise appliquée, utiliser un équivalent de $1-e^{-u}$ en $u=0$.

#### Solution

Fixons $n\ge1$ et posons $x_n=e^{-1/n}$. On a $x_n^k=e^{-k/n}$ ; cette quantité est supérieure ou égale à $e^{-1}$ exactement lorsque $k\le n$. Ainsi
$$
\sum_{k=0}^{\infty}a_k x_n^k h(x_n^k)=\sum_{k=0}^{n}a_k.
$$
Le terme d’indice $n$ est bien présent, car $e^{-1}$ appartient à l’intervalle où $h(z)=1/z$.

La suite $(x_n)$ tend vers $1$ par valeurs inférieures. L’identité admise, appliquée le long de cette suite, et le calcul de Q5 donnent
$$
\sqrt{1-e^{-1/n}}\sum_{k=0}^{n}a_k\longrightarrow 2.
$$
Comme $1-e^{-1/n}\sim 1/n$, on obtient
$$\boxed{\sum_{k=0}^{n}a_k\underset{n\to\infty}{\sim}2\sqrt n}$$

> [!METHODE]
> Le rôle de $h$ est double : elle annule les termes après la coupure et compense exactement le poids $x_n^k$ avant la coupure. C’est ainsi qu’une série pondérée redonne une somme partielle sans poids.

## Partie C — Théorème taubérien

On sait maintenant que $S_n=\sum_{k=0}^n a_k$ est équivalent à $2\sqrt n$, et l’on suppose $(a_n)$ positive et décroissante. On ne peut pas soustraire directement deux équivalents aux indices consécutifs $n$ et $n-1$ : leurs termes principaux risquent de se compenser. On compare plutôt des indices séparés d’une longueur proportionnelle à $n$.

### Q8
> [!INDICATION]
> Comparer $a_n$ à chaque terme d’une tranche située après l’indice $n$, puis à chaque terme d’une tranche finissant à cet indice.

#### Solution

Posons $r=[\alpha n]$ et $s=[\beta n]$. Sous la condition de l’énoncé, on a $r<n<s$. Regardons d’abord les indices de $n+1$ à $s$. Il y a $s-n$ termes, tous inférieurs ou égaux à $a_n$, donc
$$
S_s-S_n\le(s-n)a_n.
$$
Pour les indices de $r+1$ à $n$, c’est le sens opposé : les $n-r$ termes sont tous supérieurs ou égaux à $a_n$. Ainsi
$$
S_n-S_r\ge(n-r)a_n.
$$
Les deux nombres de termes sont strictement positifs. Les divisions donnent
$$\boxed{\frac{S_{[\beta n]}-S_n}{[\beta n]-n}\le a_n\le\frac{S_n-S_{[\alpha n]}}{n-[\alpha n]}}$$

> [!METHODE]
> Pour une suite décroissante, la moyenne d’une tranche située après $n$ minore $a_n$, et celle d’une tranche finissant en $n$ le majore. Écrire les indices extrêmes permet de compter les termes sans décalage.

### Q9
> [!INDICATION]
> Quelle est l’erreur maximale commise en remplaçant un réel par sa partie entière ? Pour la seconde limite, faire apparaître l’équivalent connu à l’indice entier $[\gamma n]$.

#### Solution

Écrivons $m_n=[\gamma n]$. L’encadrement $\gamma n-1<m_n\le\gamma n$, divisé par $n$, montre que $m_n/n\to\gamma$. La limite étant strictement positive, $m_n$ est non nul à partir d’un certain rang et
$$\boxed{\frac{n}{[\gamma n]}\longrightarrow \frac{1}{\gamma}}$$
Pour exploiter $S_m\sim2\sqrt m$, il faut rapporter $S_{m_n}$ à $\sqrt{m_n}$ et non directement à $\sqrt n$. On écrit donc
$$
\frac{S_{m_n}}{\sqrt n}=\frac{S_{m_n}}{\sqrt{m_n}}\sqrt{\frac{m_n}{n}}.
$$
Puisque $m_n\to+\infty$, le premier facteur tend vers $2$. Le second tend vers $\sqrt\gamma$. Il en résulte
$$\boxed{\frac{S_{[\gamma n]}}{\sqrt n}\longrightarrow2\sqrt\gamma}$$

### Q10
> [!INDICATION]
> Après multiplication de Q8 par $\sqrt n$, normaliser les différences de sommes par $\sqrt n$ et les différences d’indices par $n$.

> [!INDICATION]
> Traiter les deux bornes par un même quotient dépendant de $\gamma$. À ce stade, $\alpha$ et $\beta$ sont fixés.

#### Solution

Pour $\gamma$ égal à $\alpha$ ou à $\beta$, introduisons
$$
D_n(\gamma)=\sqrt n\,\frac{S_{[\gamma n]}-S_n}{[\gamma n]-n}.
$$
Pour $n$ assez grand, le dénominateur est non nul. La normalisation conseillée fait apparaître les limites de Q9 :
$$
\begin{aligned}
D_n(\gamma)
&=\frac{S_{[\gamma n]}/\sqrt n-S_n/\sqrt n}{[\gamma n]/n-1}\\
&\longrightarrow\frac{2\sqrt\gamma-2}{\gamma-1}.
\end{aligned}
$$
Le quotient passe à la limite car $\gamma-1\ne0$. Dans la borne de droite de Q8, changer le signe **à la fois** au numérateur et au dénominateur permet de reconnaître $D_n(\alpha)$. On a donc
$$
D_n(\beta)\le\sqrt n\,a_n\le D_n(\alpha).
$$
Pour tout $\varepsilon>0$, le terme de gauche est, à partir d’un certain rang, supérieur à sa limite diminuée de $\varepsilon$, et celui de droite inférieur à sa limite augmentée de $\varepsilon$. Cela donne
$$\boxed{\frac{2(\sqrt\beta-1)}{\beta-1}-\varepsilon\le\sqrt n\,a_n\le\frac{2(1-\sqrt\alpha)}{1-\alpha}+\varepsilon}$$

### Q11
> [!INDICATION]
> Simplifier les constantes en utilisant la quantité conjuguée. Choisir les paramètres en fonction de la précision finale voulue, avant de choisir le rang $n$.

#### Solution

Pour $\gamma>0$ différent de $1$, les constantes issues de Q10 s’écrivent sous la forme
$$
\frac{2(\sqrt\gamma-1)}{\gamma-1}=\frac{2}{1+\sqrt\gamma}.
$$
Cette expression tend vers $1$ de part et d’autre de $1$. Fixons une précision $\eta>0$. On peut choisir $\beta>1$ assez proche de $1$ pour que la constante de gauche dépasse $1-\eta/2$. On choisit ensuite $\alpha\in]0,1[$ assez proche de $1$ pour que la constante de droite soit inférieure à $1+\eta/2$.

Ces deux paramètres sont désormais fixés : Q10 avec $\varepsilon=\eta/2$ assure, pour $n$ assez grand, l’inégalité $1-\eta<\sqrt n\,a_n<1+\eta$. On a démontré
$$\boxed{\sqrt n\,a_n\longrightarrow1}$$
Autrement dit, $a_n\sim 1/\sqrt n$.

> [!PIEGE]
> On ne remplace pas $\alpha$ et $\beta$ par $1$ dans les quotients de Q8. On choisit deux nombres distincts de $1$ : le rang à partir duquel l’encadrement est précis peut dépendre de ce choix.

## Partie D — Marche aléatoire

La notation $S_n$ change de sens : c’est désormais la somme des $n$ premiers pas aléatoires. Nous noterons $u_n=\mathbb P(S_n=0)$ la probabilité de présence en zéro et $v_n=\mathbb P(E_n)$ la probabilité de n’être jamais revenu en zéro entre les dates $1$ et $n$. À la date $0$, ces deux probabilités valent $1$.

### Q12
> [!INDICATION]
> Décomposer chaque probabilité de liste de pas prescrits en utilisant l’indépendance. Quel rôle joue alors la date de début du bloc ?

#### Solution

Soit $m=n-k$. Par indépendance, pour toute liste de signes $(i_1,\ldots,i_m)$,
$$
\mathbb P(X_{k+1}=i_1,\ldots,X_n=i_m)
=\prod_{r=1}^{m}\mathbb P(X_{k+r}=i_r).
$$
Chacun des facteurs vaut $1/2$, quel que soit $r$ et quel que soit le signe demandé. Si l’on commence à la date $1$ au lieu de $k+1$, on obtient le même produit. Ainsi
$$\boxed{\mathbb P(X_{k+1}=i_1,\ldots,X_n=i_m)=\mathbb P(X_1=i_1,\ldots,X_m=i_m)}$$
La valeur commune est $2^{-m}$.

### Q13
> [!INDICATION]
> Pour passer du vecteur des pas au vecteur des positions relatives, appliquer la même transformation aux deux blocs de Q12.

> [!INDICATION]
> Inversement, si les positions relatives sont prescrites, comment reconstituer le seul vecteur de pas qui pourrait convenir ?

#### Solution

La transformation $\theta$ de l’énoncé prend les sommes cumulées. En l’appliquant au bloc $(X_{k+1},\ldots,X_n)$, on obtient $(S_{k+1}-S_k,\ldots,S_n-S_k)$. En l’appliquant à $(X_1,\ldots,X_m)$, on obtient $(S_1,\ldots,S_m)$.

Plus précisément, pour réaliser un vecteur de positions $j=(j_1,\ldots,j_m)$ en partant de zéro, les pas nécessaires sont
$$
(j_1,\ j_2-j_1,\ \ldots,\ j_m-j_{m-1}).
$$
Si tous ces pas sont des signes, Q12 montre que la probabilité de les observer est la même dans les deux blocs. Si l’un d’eux n’est pas un signe, la probabilité est nulle dans les deux cas. On a donc bien l’égalité de lois conjointes :
$$\boxed{\mathbb P\big((S_{k+r}-S_k)_{r=1}^{m}=j\big)=\mathbb P\big((S_r)_{r=1}^{m}=j\big)}$$

> [!METHODE]
> Le mot important est **conjointe** : on pourra imposer des conditions à toutes les positions du bloc simultanément. L’égalité en loi de chaque position prise séparément ne suffirait pas.

### Q14
> [!INDICATION]
> Sur l’événement $\{S_k=0\}$, retrancher $S_k$ à chacune des positions suivantes ne change pas la condition de non-retour.

> [!INDICATION]
> Identifier de quels pas dépendent les deux événements que l’on souhaite séparer. Examiner à part les deux valeurs extrêmes de $k$.

#### Solution

Pour $0<k<n$, considérons l’événement
$$
B=\bigcap_{r=1}^{n-k}\{S_{k+r}-S_k\ne0\}.
$$
Il signifie que la marche, observée relativement à sa position à la date $k$, ne retrouve pas cette position pendant les $n-k$ pas suivants. Q13 permet de calculer sa probabilité sur une marche repartant de zéro : $\mathbb P(B)=v_{n-k}$.

Comme $S_k=0$ sur le premier événement de la définition de $A_k^n$, on a exactement $A_k^n=\{S_k=0\}\cap B$. Or $\{S_k=0\}$ ne dépend que de $(X_1,\ldots,X_k)$, tandis que $B$ ne dépend que de $(X_{k+1},\ldots,X_n)$. L’indépendance des deux blocs autorise le produit de leurs probabilités.

Enfin, pour $k=0$, l’événement $A_0^n$ est $E_n$ ; pour $k=n$, l’événement $A_n^n$ est simplement $\{S_n=0\}$. Les conventions initiales $u_0=v_0=1$ donnent dans tous les cas
$$\boxed{\mathbb P(A_k^n)=u_k v_{n-k}}$$

> [!PIEGE]
> Les positions $S_k$ et $S_{k+1}$ utilisent des pas communs. L’indépendance invoquée concerne le passé et les **accroissements futurs**, pas le passé et les positions futures non recentrées.

### Q15
> [!INDICATION]
> Pour une trajectoire donnée, chercher quel indice $k$ la place dans $A_k^n$. Pourquoi un tel indice existe-t-il même si la marche n’est pas revenue à zéro après son départ ?

#### Solution

Sur l’intervalle entier de $0$ à $n$, considérons la dernière date de visite en zéro :
$$
L_n=\max\{k\in\{0,\ldots,n\}:S_k=0\}.
$$
L’ensemble est fini et contient $0$. Son maximum existe donc pour toute trajectoire. Si $L_n=k<n$, il y a passage en zéro à la date $k$ et aucun passage ensuite jusqu’à $n$ ; si $L_n=n$, il suffit que $S_n=0$. Pour $n\ge1$, on reconnaît exactement $\{L_n=k\}=A_k^n$.

Par exemple, pour la trajectoire de la légende de la figure, le premier retour a lieu à la date $6$, mais le dernier zéro jusqu’à la date $8$ est à la date $8$. C’est ce second type d’indice qui donne la partition. En sommant les probabilités de Q14, on trouve
$$\boxed{\sum_{k=0}^n \mathbb P(S_k=0)\,\mathbb P(E_{n-k})=1}$$
Le cas $n=0$ se vérifie directement.

### Q16
> [!INDICATION]
> Reconnaître dans Q15 le coefficient d’un produit de deux séries entières. Vérifier la convergence qui autorise ce produit.

#### Solution

Posons
$$
U(x)=\sum_{n=0}^{\infty}u_n x^n,
$$
et notons $V(x)$ la série analogue de coefficients $v_n$. Pour $|x|<1$, chaque série converge absolument par comparaison à la série géométrique de raison $|x|$, car les coefficients sont des probabilités.

Le théorème du produit de Cauchy donne
$$
U(x)V(x)=\sum_{n=0}^{\infty}\left(\sum_{k=0}^{n}u_k v_{n-k}\right)x^n.
$$
Le coefficient intérieur vaut $1$ pour tout $n$ d’après Q15. La série obtenue est donc géométrique. En particulier, pour $0<x<1$,
$$\boxed{\left(\sum_{n=0}^{\infty}\mathbb P(S_n=0)x^n\right)\left(\sum_{n=0}^{\infty}\mathbb P(E_n)x^n\right)=\frac1{1-x}}$$

### Q17
> [!INDICATION]
> Exprimer la position finale en fonction du nombre de pas vers la droite. Pour quelles valeurs de $n$ une même quantité de pas dans chaque sens est-elle possible ?

#### Solution

Notons $J_n$ le nombre de pas égaux à $+1$. Presque sûrement, les autres pas valent $-1$, de sorte que $S_n=J_n-(n-J_n)$. Pour finir en zéro, il faut donc $J_n=n/2$. Cela exclut les dates impaires :
$$\boxed{\mathbb P(S_{2m+1}=0)=0}$$
Pour $n=2m$, il suffit de choisir les $m$ emplacements des pas $+1$ parmi les $2m$ emplacements disponibles ; les autres pas sont imposés. Chaque liste de pas a pour probabilité $2^{-2m}$ par indépendance. Finalement,
$$\boxed{\mathbb P(S_{2m}=0)=\frac{\binom{2m}{m}}{4^m}}$$
Le terme $m=0$ redonne $u_0=1$. Ce dénombrement n’impose aucune condition de non-retour aux dates intermédiaires.

### Q18
> [!INDICATION]
> Dans la série de $u_n$, ne garder que les indices pairs. À quelle variable faut-il appliquer Q1 ? Isoler ensuite l’autre facteur du produit de Q16.

#### Solution

Par Q17, il ne reste que les puissances $x^{2m}$ dans $U$. On retrouve les coefficients $c_m$ de la partie A :
$$
\begin{aligned}
U(x)
&=\sum_{m=0}^{\infty}\frac{\binom{2m}{m}}{4^m}(x^2)^m\\
&=(1-x^2)^{-1/2}.
\end{aligned}
$$
Pour $0<x<1$, ce facteur est strictement positif. On peut donc diviser l’identité de Q16 par $U(x)$, ce qui donne $V(x)=\sqrt{1-x^2}/(1-x)$. Les facteurs $1+x$ et $1-x$ étant positifs, la simplification conduit à
$$\boxed{V(x)=\sqrt{\frac{1+x}{1-x}}}$$

**Contrôle de parité.** On peut aussi écrire $V(x)=(1+x)U(x)$. Les coefficients de $x^{2m}$ et de $x^{2m+1}$ dans $V$ sont donc égaux. Cela correspond au fait que, presque sûrement, aucun premier retour ne peut survenir entre ces deux dates à la date impaire.

### Q19
> [!INDICATION]
> Comparer la limite en $1^-$ fournie par Q18 à celle qui est requise au début de B. Une multiplication de tous les coefficients par une constante permet-elle de les faire coïncider ?

> [!INDICATION]
> B renseigne sur des sommes partielles. Quelle propriété des événements $E_n$ permettra ensuite d’appliquer C ?

#### Solution

La formule de Q18 donne la limite de la série après multiplication par le facteur de B :
$$
\sqrt{1-x}\,V(x)=\sqrt{1+x}\longrightarrow\sqrt2.
$$
La constante attendue en B est $\sqrt\pi$, et non $\sqrt2$. Prenons donc
$$
a_n=\sqrt{\frac{\pi}{2}}\,v_n.
$$
Ces coefficients sont bornés, donc leur série entière converge absolument pour tout $|x|<1$. Sa somme est $\sqrt{\pi/2}\,V(x)$ et vérifie bien l’hypothèse de limite de B. On déduit de Q7 que
$$
\sum_{k=0}^{n}a_k\sim 2\sqrt n.
$$
Pour passer des sommes partielles au terme $a_n$, vérifions la décroissance : ne pas être revenu à la date $n+1$ implique ne pas être revenu à la date $n$, d’où $E_{n+1}\subset E_n$. De plus $v_n$ est positif : les $n$ premiers pas peuvent par exemple tous valoir $+1$. Ainsi $(a_n)$ satisfait les hypothèses de C et Q11 donne $\sqrt n\,a_n\to1$. En défaisant la normalisation,
$$\boxed{\mathbb P(T>n)\underset{n\to\infty}{\sim}\sqrt{\frac{2}{\pi n}}}$$

> [!METHODE]
> Pour appliquer un résultat dont la constante est fixée, normaliser la suite **avant** de l’utiliser. Conserver cette suite normalisée jusqu’à la dernière étape évite d’inverser le facteur dans l’équivalent final.

### Q20
> [!INDICATION]
> Écrire l’événement « ne jamais revenir » à l’aide de tous les événements de non-retour à horizon fini. Quel théorème de continuité de la probabilité convient ?

#### Solution

Dire que $T=+\infty$, c’est dire que $T>n$ pour tout entier $n$. Ainsi
$$
\{T=+\infty\}=\bigcap_{n=0}^{\infty}E_n.
$$
Comme les $E_n$ sont décroissants, la probabilité de leur intersection est la limite de leurs probabilités. Or l’équivalent de Q19 tend vers $0$. Il en résulte
$$\boxed{\mathbb P(T=+\infty)=0}$$
Le premier retour a donc lieu **presque sûrement**. Cela n’exclut pas l’existence de trajectoires sans retour, par exemple celle dont tous les pas valent $+1$.

### Q21
> [!INDICATION]
> À partir de deux probabilités de non-retour à des dates consécutives, isoler la probabilité d’un premier retour à une date précise.

> [!INDICATION]
> Dans la série obtenue, décaler l’indice en surveillant le terme constant. Traiter séparément les bornes de l’intervalle demandé.

#### Solution

Pour $n\ge1$, l’événement $E_{n-1}$ se décompose en deux événements incompatibles : le premier retour a lieu à la date $n$, ou bien il n’a toujours pas eu lieu à cette date. Ainsi
$$
\mathbb P(T=n)=v_{n-1}-v_n.
$$
Pour $0<x<1$, les séries sont absolument convergentes, et le décalage d’indice est licite. On obtient, avec $v_0=1$,
$$
\begin{aligned}
\sum_{n=1}^{\infty}\mathbb P(T=n)x^n
&=x\sum_{m=0}^{\infty}v_m x^m-\sum_{n=1}^{\infty}v_n x^n\\
&=xV(x)-(V(x)-1)\\
&=1-(1-x)V(x)\\
&=1-\sqrt{1-x^2}.
\end{aligned}
$$
La dernière étape utilise Q18. Pour $x=0$, les deux membres valent zéro. Pour $x=1$, on somme les probabilités des événements disjoints $\{T=n\}$, dont l’union est $\{T<+\infty\}$. Leur somme vaut $1$ par Q20. On a donc, sur tout $[0,1]$,
$$\boxed{1-\sqrt{1-x^2}=\sum_{n=1}^{\infty}\mathbb P(T=n)x^n}$$

> [!PIEGE]
> En $x=1$, la série $V(1)$ diverge d’après Q19. On ne peut donc pas substituer $x=1$ dans la ligne qui contient $xV(x)-(V(x)-1)$. C’est la série des probabilités de **premier retour** qui converge en ce point.

### Q22
> [!INDICATION]
> Ramener la racine carrée de Q21 à l’inverse de la racine carrée, dont la série est connue. Suivre l’effet d’une multiplication par $x^2$ sur les coefficients.

> [!INDICATION]
> Pour simplifier une différence de coefficients binomiaux centraux normalisés, calculer le quotient de deux coefficients consécutifs.

#### Solution

Reprenons $c_m=4^{-m}\binom{2m}{m}$. Pour $0\le x<1$, on peut utiliser Q1 sous la forme
$$
\sqrt{1-x^2}=(1-x^2)\sum_{m=0}^{\infty}c_m x^{2m}.
$$
Dans $1-\sqrt{1-x^2}$, le terme constant s’annule. Pour $n\ge1$, le coefficient de $x^{2n}$ reçoit la contribution $-c_n$ de la série non décalée et la contribution $c_{n-1}$ de la série multipliée par $x^2$. Par unicité des coefficients et par Q21,
$$
\mathbb P(T=2n)=c_{n-1}-c_n.
$$
Calculons le quotient directement sur les factorielles :
$$
\begin{aligned}
\frac{c_n}{c_{n-1}}
&=\frac{(2n)(2n-1)}{4n^2}\\
&=\frac{2n-1}{2n}.
\end{aligned}
$$
Ainsi $c_{n-1}=2n\,c_n/(2n-1)$. La différence cherchée est $c_n/(2n-1)$, d’où
$$\boxed{\mathbb P(T=2n)=\frac{1}{2n-1}\frac{\binom{2n}{n}}{4^n}}$$
Il n’y a aucun terme de degré impair. Pour contrôler la distinction entre présence et premier retour, prenons la date $4$ : Q17 donne $\mathbb P(S_4=0)=3/8$, tandis que la formule ci-dessus donne $\mathbb P(T=4)=1/8$. Les trajectoires déjà revenues à la date $2$ ne doivent pas être comptées dans le second événement.

## Bilan

Trois méthodes se réutilisent au-delà de cette marche :

- **Passer des sommes partielles aux coefficients.** Plutôt que de soustraire deux équivalents, encadrer un terme d’une suite monotone par des moyennes sur deux tranches, puis rapprocher leurs échelles.
- **Décomposer une trajectoire.** Choisir un instant défini de manière unique, ici le dernier zéro avant ou à la date $n$. Pour factoriser les probabilités, exprimer la suite de la trajectoire en fonction des seuls pas futurs.
- **Passer d’une queue à une loi.** La différence de deux probabilités de queue successives donne une masse ponctuelle ; dans la série génératrice, le décalage d’indice fait apparaître le facteur $1-x$.

**Complément.** Retour presque sûr ne signifie pas temps moyen de retour fini. Pour tout $N\ge1$, la variable $\min(T,N)$ est la somme des indicatrices des $E_k$ pour $0\le k<N$. Son espérance vaut donc $\sum_{k=0}^{N-1}v_k$, qui tend vers l’infini d’après Q19. Le temps de premier retour n’a pas d’espérance finie.
