# X-ENS MP — Informatique A 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Le cahier 10.04M, commun aux ENS de Paris, Lyon et Cachan en MP (groupe I), comporte 30 questions en quatre heures, sans calculatrice. Il étudie des programmes qui additionnent des vecteurs entiers à des compteurs naturels. Peut-on atteindre un état désigné ? Peut-on atteindre une infinité de configurations distinctes ?

La partie I ramène ces problèmes à des systèmes sans états de contrôle. La partie II borne la longueur d'un témoin de couverture. La partie III caractérise les nombres de passages sur les arcs d'un graphe. La partie IV s'en sert pour borner la longueur d'un témoin d'infinitude.

On écrit les vecteurs en ligne. On note $[n]$ l'ensemble des indices de 1 à $n$, et $m$ le nombre de transitions du système en cours. Les coûts sont donnés dans le pire cas, à coût unitaire pour les opérations arithmétiques élémentaires, les comparaisons d'entiers et les accès aux cases.

## Partie I — Systèmes d'addition de vecteurs

### Q1
#### Solution

Soit $\mathcal S=(S,T,n)$ le SAVE fourni. Les couples donnés sont déjà des configurations, donc leurs états appartiennent à $S$. Pour chaque pas, il faut reconnaître la mise à jour et contrôler l'admissibilité des deux extrémités.

```text
Calcul((S,T,n), (s₀,x₀), …, (sₖ,xₖ))
    si k = 0 alors renvoyer vrai
    si une composante de x₀ est négative alors renvoyer faux
    pour j de 1 à k
        si une composante de xⱼ est négative alors renvoyer faux
        u ← xⱼ − xⱼ₋₁
        si (sⱼ₋₁,u,sⱼ) est absent de T alors renvoyer faux
    renvoyer vrai
```

Après l'itération $j$, les $j$ premiers pas ont été vérifiés exactement au sens de $\vdash_{\mathrm{adm}}$. Pour $k=0$, la condition du texte sur les pas est vide. Si l'on exige aussi l'admissibilité d'une configuration isolée, il suffit de supprimer la première ligne de test.

La recherche séquentielle d'un triplet coûte $O(nm)$. Le **temps total** est $O(1+kn(m+1))$.

### Q2
#### Solution

Dans $\mathcal S_{\mathrm{mult}}$, on lit les transitions suivantes.

| Transition | Trajet | Mise à jour |
|---|---|---|
| $t_1$ | $A\to A$ | $(0,-1,1,0)$ |
| $t_2$ | $A\to B$ | $(-1,0,0,0)$ |
| $t_3$ | $B\to A$ | $(0,0,0,0)$ |
| $t_4$ | $B\to B$ | $(0,1,-1,1)$ |

À partir de $(2,1,0,0)$ en $A$, la somme des compteurs 2 et 3 reste égale à 1. Après $i$ visites en $B$, le premier compteur vaut $2-i$. Chaque visite permet au plus un $t_4$, puisque ce pas consomme une unité du compteur 3. On obtient **les douze quadruplets** suivants, en regroupant les deux choix de $(b,c)$.

| $a$ | $(b,c)$ | $d$ |
|---|---|---|
| 2 | $(1,0)$ ou $(0,1)$ | 0 |
| 1 | $(1,0)$ ou $(0,1)$ | 0 ou 1 |
| 0 | $(1,0)$ ou $(0,1)$ | 0, 1 ou 2 |

En effet, pour $i=2-a$, le mot $(t_1t_2t_4t_3)^d(t_2t_3)^{i-d}$ réalise la ligne voulue avec $(b,c)=(1,0)$. Un dernier $t_1$ fournit l'autre choix.

### Q3
#### Solution

Depuis $(a,b,0,0)$, la somme des compteurs 2 et 3 vaut toujours $b$. Chaque entrée en $B$ consomme une unité du premier compteur. Il y a au plus $a$ entrées et chacune permet au plus $b$ applications de $t_4$. Ainsi $d\le ab$.

Réciproquement, pour tout entier $d$ entre 0 et $ab$, choisir $a$ entiers $h_j$ entre 0 et $b$ de somme $d$, en prenant à chaque fois le minimum de $b$ et du reste à distribuer. Le bloc

$$
t_1^{h_j}\,t_2\,t_4^{h_j}\,t_3
$$

part de $A$, y revient, restaure les compteurs 2 et 3, diminue le premier de 1 et ajoute $h_j$ au dernier. La concaténation est admissible et aboutit à $(0,b,0,d)$. Si $a=0$, le mot vide suffit. Si $b=0$, tous les $h_j$ sont nuls. **Les valeurs possibles sont exactement les entiers de 0 à $ab$.**

### Q4
#### Solution

En $C$, la boucle $t_5$ ajoute $(-1,1,1,0,0)$. La transition $t_6$ mène de $C$ à $A$ sans modification. Après $h$ boucles, avec $0\le h\le a$, l'entrée en $A$ se fait avec

$$
(a-h,h,b+h,0,0).
$$

Le premier compteur est ensuite inchangé. Sur les quatre derniers, on retrouve Q3 avec les entrées $h$ et $b+h$. Pour ce choix de $h$, on atteint exactement les valeurs de 0 à $h(b+h)$. Ces intervalles sont emboîtés, et $h=a$ est permis. Donc

$$
\boxed{f(a,b)=a(a+b)}.
$$

### Q5
#### Solution

**Non, pour toute configuration initiale l'ensemble est fini.** Posons $M=b+c$. Les deux compteurs centraux gardent pour somme $M$. Chaque entrée en $B$ diminue le premier compteur d'une unité, donc il y a au plus $a$ visites. Le dernier compteur augmente d'au plus $M$ par visite. Les quadruplets de retour en $A$ appartiennent donc à l'ensemble fini

$$
[0,a]\times\{(M-h,h)\mid h\in[0,M]\}\times[d,d+aM].
$$

### Q6
#### Solution

On considère $\mathcal S_{\mathrm{mult}}$, avec $M=b+c$. Fixons le nombre $i$ de visites en $B$ et le nombre total $e$ de pas $t_4$. D'après Q5, on peut borner $i$ par $a$. Pour chaque choix, $e$ est compris entre 0 et $iM$. Le compteur 3 a perdu $e$ unités et n'a pu gagner des unités que par $t_1$. Sa valeur finale $h$ appartient donc à $[\max(0,c-e),M]$.

Tout cet intervalle est réalisable. Répartissons $e$ en $i$ entiers naturels au plus égaux à $M$, comme en Q3. Pour produire une quantité $v$, notons $z$ la valeur du compteur 3 avant la visite. En $A$, portons ce compteur à $\max(z,v)$ par des pas $t_1$. Exécutons ensuite $t_2t_4^vt_3$. Il reste $\max(0,z-v)$ sur ce compteur. Après les $i$ visites il reste donc $\max(0,c-e)$. Des pas $t_1$ permettent d'atteindre tout $h$ voulu.

```text
Retours(a,b,c,d)
    M ← b + c
    R ← liste vide
    pour i de 0 à a
        pour e de 0 à i M
            pour h de max(0,c−e) à M
                ajouter en tête de R le quadruplet (a−i,M−h,h,d+e)
    renvoyer R
```

Chaque quadruplet détermine $i,e,h$, donc la liste représente **exactement l'ensemble demandé, sans doublon**. Pour $N=a+b+c+d$, le temps est $O((a+1)(aM+1)(M+1))$, donc $O((N+1)^4)$. Prenons $a=\lfloor N/2\rfloor$, $b=N-a$ et les deux derniers compteurs nuls. Pour la moitié supérieure des indices $i$, il y a $\Theta(N^2)$ choix de $e$. Chacun donne $\Theta(N)$ choix de $h$. Le **pire cas est en $\Theta(N^4)$**.

### Q7
#### Solution

Pour chaque auto-transition $t$ de mise à jour $u$ en $s$, créer un état privé. En le notant $q_t$, remplacer la boucle par les deux transitions $s\xrightarrow{u}q_t$ puis $q_t\xrightarrow{0}s$.

Garder tous les autres arcs, l'état initial et l'état acceptant. Un pas de boucle admissible se développe en ces deux pas admissibles. Réciproquement, tout calcul entre anciens états se contracte en un calcul initial, car la seule sortie de $q_t$ ramène en $s$ sans modification. Cela préserve **(P1)**.

Toute configuration accessible en $q_t$ donne en un pas une configuration accessible de même vecteur en $s$. Comme il y a un nombre fini d'états privés, la finitude sur les anciens états équivaut à la finitude sur tous les états. Cela préserve **(P2)**.

Avec $\sigma=|S|$ et $b_0$ boucles, la construction coûte $O(\sigma+nm)$. On appelle ensuite l'algorithme restreint sur $\sigma+b_0$ états et $m+b_0$ transitions de même dimension.

### Q8
#### Solution

Après Q7, numérotons les $q$ états et associons à chacun le vecteur unité $e_s$ correspondant dans $\mathbb N^q$. Codons $(s,x)$ par $(x,e_s)$. À chaque transition $s\xrightarrow{u}t$ associons dans le SAV le vecteur

$$
(u,e_t-e_s).
$$

Le dernier bloc reste naturel de somme 1. Comme $s\ne t$, le retrait en $s$ exige que ce bloc soit $e_s$. Il devient alors $e_t$. Les $n$ premières composantes imposent exactement l'admissibilité de $x+u$. Par récurrence, **les configurations accessibles sont en bijection par le codage**.

Pour **(P1)**, demander à **(P1′)** la couverture de $(0_n,e_{s_{\mathrm{Acc}}})$ depuis la configuration codée. En effet, le dernier bloc ne peut dominer le vecteur unité demandé qu'en lui étant égal. Pour **(P2)**, appliquer **(P2′)** depuis cette même configuration initiale codée. Avec $m'$ transitions après Q7, le coût supplémentaire de construction est $O((m'+1)(n+q))$, avant l'appel en dimension $n+q$.

## Partie II — Atteignabilité d'un état acceptant

On pose $p=\operatorname{pic}(T)$ et $Y=\max(y)$, avec $p=0$ si le système est vide. Une transition fait perdre au plus $p$ unités à chaque coordonnée. Un chemin de $k$ transitions induit une promenade de $k+1$ configurations. On compte les longueurs de $M$, $f$ et $F$ en configurations.

### Q9
#### Solution

Soit $h\ge1$ entier. Prenons $T=\{e_1,\ldots,e_n\}$, $x=0_n$ et $y=(h,\ldots,h)$. Chaque pas augmente la somme des composantes de 1. Toute solution a une somme au moins égale à $nh$. En appliquant chaque $e_i$ exactement $h$ fois, on atteint $y$. La **longueur minimale d'une promenade solution** est donc

$$
\boxed{nh+1}.
$$

Elle dépasse bien $n\max(y)$.

### Q10
#### Solution

**1.** La translation par $\Delta$ conserve les différences successives, donc les transitions. Sur $I$, elle ne diminue aucune composante. Elle préserve ainsi la non-négativité à chaque rang et la domination de $y_I$ au dernier rang.

**2.** Prenons $\Delta=x_\alpha-x_\beta$. Sa restriction à $I$ est nulle et $x_\beta+\Delta=x_\alpha$. Le suffixe translaté se raccorde donc au préfixe au point $x_\alpha$, même si $\alpha=0$. Sur $I$, toutes les valeurs conservées sont inchangées, y compris la dernière. **On peut supprimer les pas de rangs $\alpha+1$ à $\beta$** sans perdre ni l'admissibilité ni la couverture sur $I$.

### Q11
#### Solution

Pour un seuil entier $r>0$, il existe $r^{|I|}$ projections possibles dans la boîte $[0,r-1]^I$. Tant qu'une projection se répète, effaçons le tronçon correspondant par Q10. Le raccordement de Q10 ne requiert aucune hypothèse de couverture. Chaque suppression diminue la longueur et conserve les projections restantes, donc la contrainte de boîte et la projection finale. Le chemin obtenu est une sous-suite de $c$.

Il reste au plus $r^{|I|}$ configurations, d'où

$$
\boxed{|c'|<r^{|I|}}.
$$

L'égalité des projections finales conserve toute couverture sur $I$. Si $I$ est vide, le chemin vide convient.

Si $r$ désigne un réel quelconque, il faut remplacer $r$ par $\lceil r\rceil$ dans le dénombrement. Pour $r=6/5$ en dimension 2, le chemin $e_1e_2$ depuis zéro reste dans la boîte sur les deux coordonnées. Conserver la fin $(1,1)$ exige deux pas, alors que $r^2<2$.

### Q12
#### Solution

La fonction suivante retourne un témoin ou la valeur `faux`. Le test demandé consiste à vérifier que `Chercher(x,k)` a rendu un témoin.

```text
Chercher(z,h)
    si z domine y composante par composante alors renvoyer z
    si h = 0 alors renvoyer faux
    pour u dans T
        w ← z + u
        si toutes les composantes de w sont positives ou nulles
            réponse ← Chercher(w,h−1)
            si réponse ≠ faux alors renvoyer réponse
    renvoyer faux
```

Pour un budget nul, seule la configuration courante est possible. Pour un budget positif, tout chemin non vide commence par l'un des pas admissibles examinés, puis dispose d'au plus $h-1$ pas. La récurrence sur $h$ prouve **la terminaison et l'exactitude du test**.

En sommant sur les profondeurs $j$ de 0 à $k$, posons

$$
W_m(k)=\sum_j m^j.
$$

On teste au plus $m^j$ prolongements de longueur $j$, rejets compris. Le temps est **$O(nW_m(k))$**, avec $W_0(k)=1$ et $W_1(k)=k+1$.

### Q13
#### Solution

Sur l'ensemble vide, toute configuration satisfait les deux conditions. Le chemin vide donne une promenade d'une configuration, la plus courte possible. Ainsi $M(\varnothing,x)=1$ pour tout $x$ et

$$
\boxed{F(0)=1}.
$$

### Q14
#### Solution

Si $Y=0$, $x$ couvre déjà la cible. Sinon, $p=0$ et toutes les transitions sont positives ou nulles composante par composante.

```text
CasSimple(T,x,y)
    si y est nul alors renvoyer vrai
    pour i de 1 à n
        si x(i) < y(i) et aucun u de T ne vérifie u(i) > 0
            renvoyer faux
    renvoyer vrai
```

Une coordonnée déficitaire sans transition qui l'augmente ne peut être couverte. Inversement, pour chaque déficit initial, répéter une transition favorable autant de fois que le déficit. Chaque répétition apporte au moins une unité sans rien retirer aux autres compteurs. Le test est donc exact et coûte **$O(n(m+1))$**.

Pour toute partie $I$, un départ négatif sur $I$ donne $M(I,x)=0$. Pour les autres départs ayant une solution, on peut se limiter aux déficits sur $I$. En majorant par la somme sur les $n$ coordonnées et en comptant la configuration initiale, on obtient

$$
\boxed{F(n)\le 1+\sum_i y(i)}.
$$

Si $Y=0$, on a précisément $F(n)=1$.

### Q15
#### Solution

De Q15 à Q17, on suppose $pY\ge1$. Notons $d=|I|$, $h=f(I')$ et $r=ph+Y$. On a $h\ge1$ en prenant pour départ $y$. Comme $p\ge1$, la projection $y_I$ appartient à la boîte $[0,r-1]^I$.

Si un préfixe s'arrêtant avant $\ell$ couvre déjà $I$, Q11 le réduit à au plus $r^d-1$ pas, ce qui suffit. Sinon, **la projection $y_I$ manque avant la sortie**. Après suppression des répétitions sur $x_0,\ldots,x_{\ell-1}$, il reste au plus $r^d-1$ configurations. En gardant le pas de sortie, on atteint en au plus $r^d-1$ pas un vecteur de même projection sur $I$ que $x_\ell$. Pour $\ell=0$, ce préfixe est vide.

Le suffixe issu de $x_\ell$ est admissible et couvrant sur $I'$. Par $(\star)$, on en extrait au plus $h-1$ pas. On les rejoue au nouveau point de sortie, identique sur $I$. Sur chaque coordonnée de $I\setminus I'$, la valeur reste à tout instant au moins égale à

$$
r-p(h-1)=Y+p.
$$

Ces coordonnées restent donc admissibles et couvrent leur cible à la fin. Les deux extractions respectent l'ordre des pas de $c$. Au total,

$$
\boxed{|c'|\le r^d+f(I')-2}.
$$

### Q16
#### Solution

Supposons $I$ non vide. Notons $H=f_{\subset}(I)$ le maximum de $f$ sur ses parties strictes. Posons $R=pH+Y$ et $d=|I|$. Si la promenade reste dans la boîte de seuil $R$, Q11 donne au plus $R^d-1$ pas.

Sinon, soit $\ell$ le premier rang de sortie. Notons $J$ l'ensemble des indices de $I$ pour lesquels $x_\ell(i)<R$. C'est une partie stricte de $I$. Le raisonnement de Q15 avec le seuil uniforme $R$ permet de conclure avant la sortie ou de la conserver en au plus $R^d-1$ pas. Pour le suffixe, $(\star)$ sur $J$ fournit au plus $f(J)-1$ pas, donc au plus $H-1$. Le seuil $R$ suffit puisque les grandes coordonnées perdent au plus $p(H-1)$. Si la sortie est finale, il suffit de garder le suffixe vide.

On obtient dans tous les cas un sous-chemin admissible et couvrant sur $I$, avec

$$
\boxed{|c'|<\bigl(pf_{\subset}(I)+Y\bigr)^{|I|}+f_{\subset}(I)-1}.
$$

La promenade correspondante a une longueur au plus égale au membre de droite. Pour $I=\varnothing$, le chemin vide convient directement, sans définir de maximum sur une famille vide.

### Q17
#### Solution

Raisonnons par récurrence sur le nombre de coordonnées. Supposons $D=F(j-1)$ fini, avec $1\le j\le n$, et fixons $I$ de cardinal $j$. Posons $R=pD+Y$.

S'il existe une promenade admissible et couvrante sur $I$, considérons-en une. Sans sortie de la boîte, Q11 donne au plus $R^j$ configurations. Sinon, raccourcissons le préfixe avant la première sortie par Q11, puis conservons le pas de sortie. Il faut au plus $R^j$ pas, et la projection de sortie sur $I$ est conservée. Si le départ est déjà hors de la boîte, on garde le préfixe vide.

Sur les coordonnées $J$ de $I$ encore sous le seuil, le suffixe initial certifie l'existence d'une solution. **Choisissons une promenade minimale sur $J$**, qui peut utiliser de nouvelles transitions. Elle coûte au plus $D$ configurations car $J$ est strictement inclus dans $I$. Après translation au nouveau départ, les autres coordonnées de $I$ restent au moins à $R-p(D-1)$, donc couvrent leur cible. On n'a utilisé aucune hypothèse $(\star)$.

Ce majorant uniforme sur les minima entiers garantit l'existence de leur maximum. Il vaut aussi pour les parties de taille inférieure. Ainsi

$$
F(j)\le (pD+Y)^j+D.
$$

Posons $B=(p+2)Y$. Comme $D\ge1$, on peut absorber le terme $D$ en ajoutant $D$ à la base de la puissance, par le binôme. Or $pD+Y+D\le BD$. On obtient $F(j)\le (BD)^j$.

Par Q13, $F(0)\le B$. Si $F(j-1)\le B^{j!}$, l'exposant suivant est au plus $j(1+j!)$. Il ne dépasse pas $(j+1)!$ puisque $j\le j!$. Finalement,

$$
\boxed{F(n)\le \bigl((p+2)Y\bigr)^{(n+1)!}}.
$$

### Q18
#### Solution

On reprend la fonction de Q12, qui conserve le vecteur trouvé.

```text
Couverture(T,x,y)
    calculer p et Y
    si Y = 0 alors renvoyer x
    si p = 0
        z ← x
        pour i de 1 à n
            si z(i) < y(i)
                chercher u dans T tel que u(i) > 0
                si la recherche échoue alors renvoyer faux
                z ← z + (y(i) − z(i)) u
        renvoyer z
    K ← ((p+2) Y)^((n+1)!) − 1
    renvoyer Chercher(x,K)
```

Quand $p=0$, la mise à jour groupée représente des répétitions admissibles et le raisonnement de Q14 s'applique. Sinon, après le test de $Y$, Q17 garantit que toute instance positive possède un témoin en au plus $K$ **transitions**. Q12 trouve donc une solution si et seulement s'il en existe une.

Le calcul de $p,Y$ coûte $O(n(m+1))$. Le cas sans perte demande en plus $O(nm+n^2)$ opérations. Dans le cas général, le **temps de recherche est $O(nW_m(K))$**, qui absorbe le calcul de la borne par multiplications successives puisque $m\ge1$.

## Partie III — Chemins

L'image $\mathcal I_c$ compte les passages de $c$ sur chaque arc. Le support d'une fonction de comptage est formé des arcs de multiplicité non nulle et de leurs sommets incidents. La connexité se teste en oubliant l'orientation.

### Q19
#### Solution

Prenons **deux sommets $u,v$ et les deux arcs opposés**. Notons $a$ l'arc de $u$ vers $v$. L'arc $b$ revient de $v$ à $u$. Écrivons les images dans l'ordre $(a,b)$. Dans tout chemin non vide, les lettres alternent, donc leurs effectifs diffèrent d'au plus 1.

1. Les chemins $a$ et $aba$ ont pour images $(1,0)$ et $(2,1)$. La somme $(3,1)$ est impossible.
2. Ni $(2,0)$ ni $(0,2)$ n'est réalisable, alors que leur somme $(2,2)$ est l'image de $abab$.
3. Les chemins distincts $ab$ et $ba$ ont la même image $(1,1)$.

### Q20
#### Solution

Soit $v$ un sommet commun. Écrivons $c_1=ab$ en coupant en $v$, puis $c_2=de$ en coupant aussi en $v$. Comme $c_2$ est fermé, $ed$ est un chemin fermé de $v$ à $v$. Ainsi

$$
\boxed{c=aedb}
$$

a les mêmes extrémités que $c_1$. Chaque occurrence d'arc des deux chemins est utilisée une fois, d'où $\mathcal I_c=\mathcal I_{c_1}+\mathcal I_{c_2}$. Les morceaux vides sont autorisés.

### Q21
#### Solution

**(I)** Deux sommets quelconques du support apparaissent sur le chemin. En suivant le tronçon entre leurs occurrences, éventuellement en sens inverse, on les relie dans le support non orienté. Pour le chemin vide, la condition est vide.

Pour un sommet $t$, notons $D_t(\mathcal I)$ la somme des multiplicités des arcs entrants moins celle des arcs sortants. Notons $\delta_{t,v}$ le symbole de Kronecker, égal à 1 si $t=v$ et à 0 sinon. Chaque pas contribue à l'arrivée et au départ avec des signes opposés. Par télescopage,

$$
D_t(\mathcal I_c)=\delta_{t,s'}-\delta_{t,s}.
$$

**(II)** Si $s=s'$, tous les bilans sont nuls.

**(III)** Si $s\ne s'$, le bilan vaut $-1$ en $s$, $+1$ en $s'$ et zéro ailleurs.

### Q22
#### Solution

La nécessité résulte de Q21. Pour la réciproque, si $\mathcal I$ est nulle, le chemin vide en un sommet de $S$ convient. Si $S$ est vide, ni un chemin ni le couple exigé n'existent.

Sinon, remplaçons chaque arc par $\mathcal I(a)$ copies distinctes. Si les bilans sont nuls, choisissons pour départ et arrivée un même sommet du support. Sinon les bilans imposent $s$ et $s'$.

Partons de $s$ et prenons des copies sortantes inutilisées jusqu'au blocage en $v$. Par Q21, le bilan des copies restantes en $v$ vaut $\delta_{v,s'}-1$. Si $v\ne s'$, il reste donc plus de sorties que d'entrées en $v$, contradiction. Le blocage a lieu en $s'$ et les copies restantes sont équilibrées.

S'il reste des copies, la connexité du support initial fournit un sommet du chemin déjà construit incident à une copie restante. L'équilibre lui assure une sortie. En repartant de ce sommet avec les seules copies restantes, le même raisonnement fournit un circuit non vide. On l'insère par Q20. Chaque insertion consomme au moins une copie, donc on finit par les utiliser toutes. En oubliant leurs numéros, **on obtient un chemin d'image $\mathcal I$**.

Si $L_c$ désigne la somme des multiplicités, une réalisation avec listes de sorties et relecture du chemin à chaque insertion coûte $O(|S|+|A|+(L_c+1)^2)$ opérations.

### Q23
#### Solution

On interprète les inégalités matricielles ligne par ligne. Pour des entiers, une inégalité stricte équivaut à une inégalité large avec second membre augmenté de 1. Une égalité équivaut aux deux inégalités opposées. Construisons

$$
\mathcal B=\begin{pmatrix}
\mathcal B_0\\
\mathcal B_1\\
\mathcal B_2\\
-\mathcal B_2
\end{pmatrix}
$$

et

$$
b=\begin{pmatrix}
b_0\\
b_1+\mathbf 1\\
b_2\\
-b_2
\end{pmatrix}.
$$

**Renvoyer vrai si et seulement si $\mathrm{SOL}^{+}(\mathcal B,b)$ fournit un vecteur.** Les transformations sont réversibles sur $\mathbb N^\alpha$. Si le signe strict désigne l'ordre produit avec au moins une composante strictement supérieure, on essaie de renforcer une seule ligne de $\mathcal B_1$ à la fois, en gardant les autres larges, et on prend la disjonction des $N$ réponses.

Pour chiffrer les appels, on majore la constante admise $C$ par un entier, toujours noté $C$. Pour $h$ lignes et $a$ inconnues, choisir $\beta$ au moins égal à 2, à $a$ et aux modules des coefficients et seconds membres. Un coût possible pour $\mathrm{SOL}^{+}$, par énumération de la boîte garantie dans le sujet, est

$$
\mathcal C(h,a,\beta)=O\bigl((h+1)(a+1)\beta^{Cha}\bigr).
$$

En effet il y a au plus $\beta^{Cha}$ vecteurs à tester et chaque test évalue $h$ produits scalaires. Ici la construction coûte $O(N(\alpha+1))$, suivie d'un appel de coût $\mathcal C(4N,\alpha,\beta)$ pour la lecture ligne par ligne.

### Q24
#### Solution

Posons $q=|S'|$ et $a=|A'|$. On indexe les inconnues par les arcs de $A'$ selon $\rho$. Les arcs hors de $A'$ ont multiplicité nulle. Le graphe $G'$ étant connexe avec au moins un arc, tout sommet de $S'$ est incident à un arc de $A'$.

```text
CheminContraint(G′, B, b)
    pour chaque couple (s,s′) de S′ × S′
        imposer Bx ≥ b
        imposer x(e) ≥ 1 pour chaque arc e de A′
        pour chaque sommet t de S′
            imposer Dₜ(x) = indicatrice(t = s′) − indicatrice(t = s)
        remplacer chaque égalité par deux inégalités
        si SOL⁺ sur ce système fournit un vecteur alors renvoyer vrai
    renvoyer faux
```

On forme un nouveau système à chaque couple. Un chemin convenable fournit une solution pour ses extrémités par Q21. Réciproquement, une solution a **exactement le support $G'$** par la positivité imposée. La connexité et les bilans permettent d'appliquer Q22, et l'image obtenue vérifie la contrainte initiale.

Chaque système a $h=\alpha+a+2q$ lignes. Avec un même $\beta$ majorant 2, $a$ et les modules des données, le coût des $q^2$ essais est

$$
O\bigl(q^2(ha+\mathcal C(h,a,\beta))\bigr).
$$

## Partie IV — Problème de finitude

On note $L=\operatorname{taille}(T)$, avec $L=0$ pour le système vide. L'auto-couverture exige qu'un terme antérieur soit dominé par le dernier, avec au moins une inégalité stricte. Elle porte sur **toutes** les coordonnées, même lorsque l'admissibilité ne porte que sur $I$. Les longueurs de $N$, $g$ et $G$ comptent les configurations.

### Q25
#### Solution

Soit $\ell<k$ tel que $x_\ell\prec x_k$. La translation conserve les différences successives et le gain final

$$
(x_k+\Delta)-(x_\ell+\Delta)=x_k-x_\ell.
$$

Ce gain est positif ou nul composante par composante et non nul. **La même paire d'indices atteste l'auto-couverture** pour tout $\Delta\in\mathbb Z^n$.

### Q26
#### Solution

Ne gardons que les transitions effectivement utilisées par le pseudo-calcul, en distinguant les triplets $(s,u,t)$ de mêmes extrémités mais d'étiquettes différentes. Leur support est connexe et contient tout $S$. Notons $q=|S|$, $a$ le nombre de triplets retenus et $u_e$ l'étiquette de l'arc $e$. Pour un seuil entier $r\ge1$,

$$
q\le r^n,
$$

$$
a\le r^{2n}m.
$$

**Codage des passages.** Fixons une coordonnée $j$ où le gain initial est strictement positif. Pour garder le support, écrivons la multiplicité de chaque arc sous la forme $1+z_e$ avec $z_e$ naturel. Imposons à chaque sommet $t$ le bilan

$$
D_t(\mathbf 1+z)=\delta_{t,s_k}-\delta_{t,s_0}
$$

où $\delta$ est le symbole de Kronecker. Imposons en outre

$$
\sum_e(1+z_e)u_e\succeq e_j.
$$

Les multiplicités initiales fournissent une solution. Réciproquement, Q22 s'applique aux arcs étiquetés, puisque sa preuve distingue déjà les copies. Si les deux extrémités coïncident, on démarre le circuit en $s_0$, qui appartient au support. Toute solution redonne ainsi un chemin de $s_0$ à $s_k$ dont le gain domine $e_j$. En partant de $x_0$, c'est le pseudo-calcul exigé au point **3**. À chaque rang, l'état est la projection du vecteur sur $I$ par la règle de transition de $\mathcal S$.

**Borne du point 4.** Après dédoublement des égalités, il y a $H=2q+n$ lignes. Posons $M=\lVert T\rVert_{\max}$. Le gain strict implique $M\ge1$ et $m\ge1$. Après transfert des termes constants, les modules des coefficients et seconds membres sont au plus $1+aM$. La définition de la taille donne $2^L\ge(1+M)^m$, et le binôme donne $(1+M)^m\ge1+mM$. On peut donc prendre

$$
\beta=r^{2n}2^L,
$$

puisque $1+aM\le r^{2n}(1+mM)$ et que cette borne couvre aussi $a$. Par le résultat admis sur les inéquations, on peut choisir tous les $z_e$ strictement inférieurs à $\beta^{CH}$. La longueur du chemin est donc au plus $a\beta^{CH}$. Comme $a\le\beta$ et $H\le 2r^{2n}+n$, le choix suivant convient, avec la constante entière de Q23.

$$
\boxed{\mathcal F(n,r,L)=\bigl(r^{2n}2^L\bigr)^{C(2r^{2n}+n+1)}}.
$$

### Q27
#### Solution

Fixons $\ell<k$ tel que $x_\ell\prec x_k$. Par Q11, on atteint depuis $x_0$ en au plus $r^{|I|}-1$ pas une configuration $z$ de même projection sur $I$ que $x_\ell$, en restant dans la boîte sur $I$.

Prenons pour états les projections sur $I$ des configurations de $x_\ell$ à $x_k$, et pour transitions tous les triplets compatibles avec la règle de Q26 sur ces états. Le tronçon initial passe par chaque état retenu, donc le graphe est connexe. Traduisons ce tronçon par $z-x_\ell$. Les projections ne changent pas et le gain reste strict par Q25.

La question 26 fournit depuis $z$ un nouveau tronçon de gain strict en au plus $\mathcal F(n,r,L)$ pas. Comme les états suivent les projections, celles-ci restent dans la boîte. En raccordant au préfixe, la dernière configuration domine strictement $z$. En comptant la configuration initiale, on obtient **une promenade de longueur au plus**

$$
\boxed{r^{|I|}+\mathcal F(n,r,L)}.
$$

### Q28
#### Solution

Si aucun témoin n'existe, $G(0)=0$. Sinon, pour $I=\varnothing$, on peut isoler le tronçon de gain strict et le translater à n'importe quel départ sans contrainte d'admissibilité. Sa projection est l'unique état vide, même avec $r=1$. On applique directement Q26 à cet état et on compte la configuration initiale. Ainsi

$$
\boxed{G(0)\le 1+\mathcal F(n,1,L)}.
$$

### Q29
#### Solution

Pour $I$ non vide, notons $H=g_{\subset}(I)$ le maximum de $g$ sur les parties strictes de $I$. Posons $d=|I|$. Si $H=0$, il n'existe aucun témoin même sur l'ensemble vide, donc $g(I)=0$. Si $p=0$ et qu'une transition est non nulle, elle est applicable depuis tout départ admissible sur $I$ et donne un gain strict. Le minimum vaut alors deux configurations pour chacun de ces départs, donc $g(I)=2$. Si toutes les transitions sont nulles, $g(I)=0$.

Supposons désormais $p>0$ et $H>0$. Un témoin compte au moins deux configurations, donc le seuil $r=pH$ vaut au moins 2. Soit $x_0,\ldots,x_k$ une promenade $I$-admissible auto-couvrante, avec $x_\ell\prec x_k$. Si elle reste dans la boîte sur $I$, Q27 s'applique.

Sinon, soit $h$ le premier rang de sortie. En réduisant par Q11 le préfixe qui précède la sortie puis en conservant le pas de sortie, on atteint en au plus $r^d$ pas un vecteur $z$ ayant la même projection sur $I$ que $x_h$. Si $h=0$, on prend directement $z=x_0$. Notons $J$ l'ensemble des indices de $I$ pour lesquels $x_h(i)<r$. C'est une partie stricte de $I$. **Il existe un témoin depuis $x_h$**, même si $h>\ell$. En effet, suivons la fin jusqu'à $x_k$, puis rejouons le tronçon allant de $x_\ell$ à $x_k$ en translatant ses configurations du gain $\Delta=x_k-x_\ell$. Ce gain est non négatif sur chaque coordonnée et strictement positif sur au moins une. On reste admissible sur $I$ et on termine strictement au-dessus de $x_k$.

Il existe donc depuis $x_h$ un témoin minimal sur $J$ de longueur au plus $H$. Traduisons-le par $z-x_h$. Q25 conserve l'auto-couverture et les projections sur $J$ sont inchangées. Les coordonnées de $I\setminus J$ restent au moins à $r-p(H-1)$, donc non négatives. La longueur totale est au plus $r^d+H$. Comme $\mathcal F(n,r,L)\ge r$ et $r\ge H$, les deux cas donnent

$$
\boxed{g(I)\le (pH)^{|I|}+\mathcal F(n,pH,L)}.
$$

La borne uniforme prouve aussi l'existence du maximum, par récurrence à partir de Q28.

### Q30
#### Solution

Si $p=0$, toute transition non nulle se répète indéfiniment avec un gain strict à chaque pas. S'il n'en existe aucune, seul $x$ est accessible.

Pour $p>0$, on calcule les majorants entiers suivants.

$$
U_0=1+\mathcal F(n,1,L).
$$

Pour $j$ de 1 à $n$, on pose

$$
U_j=(pU_{j-1})^j+\mathcal F(n,pU_{j-1},L).
$$

Par Q28 et Q29, $G(j)\le U_j$ par récurrence. En effet la formule est croissante en la borne précédente et $U_j\ge U_{j-1}$. Elle majore aussi le cas où le maximum sur les parties strictes est nul.

```text
Infini(T,x)
    si toutes les transitions sont non négatives
        renvoyer (il existe une transition non nulle)
    calculer p, L et U₀, …, Uₙ
    renvoyer Explorer(x, Uₙ−1, liste vide)

Explorer(z,h,ancêtres)
    si un vecteur v parmi les ancêtres vérifie v ≼ z et v ≠ z
        renvoyer vrai
    si h = 0 alors renvoyer faux
    pour u dans T
        w ← z + u
        si w est non négatif sur toutes les coordonnées
            si Explorer(w, h−1, ajouter_en_tête(z,ancêtres))
                renvoyer vrai
    renvoyer faux
```

La liste est propre à la branche. Le budget décroît à chaque appel et le nombre de successeurs est fini. Un succès fournit une promenade admissible auto-couvrante. Réciproquement, si l'ensemble accessible est infini, l'équivalence de Karp et Miller admise dans le sujet assure l'existence d'un tel témoin. Sa longueur minimale est au plus $U_n$ configurations. L'exploration jusqu'à $U_n-1$ transitions le détecte donc. **L'algorithme décide (P2′)**.

Le test initial coûte $O(n(m+1))$. Dans le cas général, on examine au plus $W_m(U_n-1)$ nœuds ou tentatives, avec au plus $U_n$ comparaisons de vecteurs par nœud. Le temps d'exploration est

$$
\boxed{O\bigl(nU_n W_m(U_n-1)\bigr)}.
$$

La lecture des données et le calcul des bornes s'y absorbent pour $m\ge1$, par exemple en calculant les puissances par élévations au carré successives.

## Bilan

**L'atteignabilité d'un état et l'infinitude de l'ensemble accessible sont décidables.** Les réductions de Q7 et Q8 permettent d'appliquer Q18 et Q30 aux systèmes avec états. Pour couvrir une cible, on raccourcit les chemins en surveillant de moins en moins de compteurs. Pour prouver l'infinitude, on préserve en plus un gain non nul sur l'ensemble des compteurs grâce aux bilans de passages sur les arcs.
