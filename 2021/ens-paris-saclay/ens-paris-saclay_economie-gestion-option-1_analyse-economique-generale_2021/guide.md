# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2021/ens-paris-saclay/ens-paris-saclay_economie-gestion-option-1_analyse-economique-generale_2021/guide.md) |

## Présentation du sujet

Composition d'analyse économique du concours **ENS Paris-Saclay — Économie-gestion option 1** (banque ENS Paris-Saclay – ENSAI D2), session 2021 : **4 heures**, aucun document autorisé, calculatrice interdite. Deux parties, **36 questions**, entièrement de microéconomie (optimisation sous contrainte, équilibre de Nash, bien collectif ; niveau licence d'économie).

- **Première partie (Q1.1 à Q1.7)** — théorie du consommateur : deux consommateurs de même revenu $y>0$, d'utilités $u_1=\ln x_1+\ln x_2$ (Cobb-Douglas) et $u_2=x_1+\ln x_2$ (quasi-linéaire). Demandes marshalliennes et utilité indirecte (Q1.1–Q1.3), transformations monotones des préférences (Q1.4–Q1.6, questions courtes), puis prix du bien 2 divisé par deux au-delà d'un seuil $S$ (Q1.7 : budget brisé, question la plus délicate de la partie).
- **Deuxième partie (Q2.1 à Q2.2.2.3)** — bien collectif : deux types de citoyens ($N_1$, $N_2$), dotation totale $\Delta$ de bien 1, bien collectif produit selon $X_2=2\sqrt{X_1}$. Optimum utilitariste et règle de Samuelson (Q2.1), puis financement volontaire de type Nash : groupes séparés (Q2.2.1), bien collectif unique avec croyances naïves (Q2.2.2.1) puis croyances exactes (Q2.2.2.3, free-riding).

**Gestion du temps** : 4 h pour 36 questions, soit environ 6 minutes par question — avancer sans s'arrêter. **Questions rapides à ne pas manquer** : Q1.1.2, Q1.2.2, Q1.4–Q1.6, Q2.1.3.1, Q2.2.1.1–Q2.2.1.2. **Questions plus longues** : Q1.7.4–Q1.7.5 (comparaison de candidats), Q2.2.2.3 (équilibre de coin). Les questions graphiques (Q1.3, Q1.7.2, Q1.7.3) se préparent au brouillon : décrire les intercepts, la brisure, les pentes, les tangences.

**Rappel de cours général** : pour un programme $\max u(x)$ s.c. $p\cdot x\le y$, les CPO du Lagrangien donnent, à l'optimum intérieur, l'égalité du TMS $\frac{UM_1}{UM_2}$ au rapport des prix $\frac{p_1}{p_2}$ ; un bord ($x_i=0$) n'est possible que si $UM_i\le\lambda p_i$ (utilité marginale du bien $i$ par euro au plus égale à celle du revenu), ce que la condition d'Inada ($UM_i\to+\infty$ quand $x_i\to0$, cas des $\ln$) exclut.

## Première partie — Préférences et demandes de deux consommateurs

**Rappel de cours** : demandes marshalliennes (programme primal), utilité indirecte $V(p,y)=u(x^*(p,y))$ et théorème de l'enveloppe $\frac{\partial V}{\partial y}=\lambda$ (utilité marginale du revenu) ; deux fonctions d'utilité représentent les mêmes préférences ssi l'une est une transformation monotone strictement croissante de l'autre, ce qui équivaut à avoir les **mêmes courbes de niveau**.

### Q1.1
> [!INDICATION]
> Reconnaître le programme standard : maximiser l'utilité sous contrainte budgétaire linéaire.

#### Solution
Le programme du consommateur 1 s'écrit :

$$
\begin{aligned}
&\max_{x_1,x_2} && \ln x_1+\ln x_2 \\
&\text{s.c.} && p_1x_1+p_2x_2\le y,\quad x_1\ge0,\ x_2\ge0
\end{aligned}
$$

avec la convention $\ln0=-\infty$ aux bords.

### Q1.1.1
> [!INDICATION]
> Que vaut $u_1$ au bord des axes ? Comparer avec l'utilité d'un panier intérieur accessible.

> [!INDICATION]
> Conclure sur le signe de $x_1^*$ et $x_2^*$, et relier au comportement du TMS au bord (condition d'Inada).

#### Solution
**Non** : $x_1^*=0$ et $x_2^*=0$ sont impossibles. Si $x_1=0$ ou $x_2=0$, alors $u_1=\ln x_1+\ln x_2=-\infty$, tandis que le panier $\left(\frac{y}{p_1+p_2},\frac{y}{p_1+p_2}\right)$ est accessible et procure l'utilité finie $2\ln\frac{y}{p_1+p_2}$. L'optimum vérifie donc $x_1^*>0$ et $x_2^*>0$. C'est la condition d'Inada : le TMS $\frac{x_2}{x_1}$ tend vers $+\infty$ quand $x_1\to0$.

> [!METHODE]
> Pour exclure un coin : montrer que l'utilité y vaut $-\infty$ (ou est dominée) et qu'un panier intérieur accessible donne mieux.

### Q1.1.2
> [!INDICATION]
> Écrire le Lagrangien, les CPO $\frac{1}{x_i}=\lambda p_i$, éliminer $\lambda$.

> [!INDICATION]
> En déduire $p_1x_1=p_2x_2$ et utiliser la contrainte saturée.

#### Solution
Lagrangien : $\mathcal{L}=\ln x_1+\ln x_2+\lambda(y-p_1x_1-p_2x_2)$. CPO :

$$
\frac{1}{x_1}=\lambda p_1
$$

$$
\frac{1}{x_2}=\lambda p_2
$$

d'où $p_1x_1=p_2x_2$, et avec la contrainte saturée $p_1x_1+p_2x_2=y$ :

$$\boxed{x_1^*(p_1,p_2,y)=\frac{y}{2p_1}}$$

$$\boxed{x_2^*(p_1,p_2,y)=\frac{y}{2p_2}}$$

($u_1$ strictement concave : maximum unique.)

> [!METHODE]
> Cobb-Douglas $u=x_1^{a}x_2^{b}$ (ici $a=b=1$ après exponentielle) : la dépense dans chaque bien vaut $\frac{a}{a+b}y$ — ici la moitié du revenu dans chaque bien.

### Q1.1.3
> [!INDICATION]
> Reporter les demandes de Q1.1.2 dans $u_1$ et simplifier les logarithmes.

#### Solution
$$
V_1(p_1,p_2,y)=\ln\frac{y}{2p_1}+\ln\frac{y}{2p_2}
$$

$$\boxed{V_1(p_1,p_2,y)=2\ln y-\ln(4p_1p_2)=\ln\frac{y^2}{4p_1p_2}}$$

### Q1.2
> [!INDICATION]
> Même structure : programme de maximisation sous contrainte budgétaire, avec l'utilité quasi-linéaire $x_1+\ln x_2$.

#### Solution
Programme du consommateur 2 :

$$
\begin{aligned}
&\max_{x_1,x_2} && x_1+\ln x_2 \\
&\text{s.c.} && p_1x_1+p_2x_2\le y,\quad x_1\ge0,\ x_2\ge0
\end{aligned}
$$

La contrainte $x_1\ge0$ est essentielle ici : elle autorise le coin $x_1=0$ étudié en Q1.2.1.

### Q1.2.1
> [!INDICATION]
> Le bien 2 entre sous forme $\ln x_2$ : que se passe-t-il si $x_2^*\to0$ ? Et pour $x_1$ (terme linéaire, utilité marginale constante) ?

> [!INDICATION]
> Pour $x_1^*=0$ : comparer le revenu $y$ au coût du panier où l'utilité marginale par euro du bien 2 égale celle du bien 1.

#### Solution
- $x_2^*=0$ est **impossible** : $\ln x_2\to-\infty$ quand $x_2\to0^+$, et un petit $x_2>0$ est toujours accessible puisque $y>0$ ;
- $x_1^*=0$ est **possible** : l'utilité marginale de $x_1$ est constante (égale à 1) ; si $y\le p_1$, le revenu ne permet pas d'atteindre le panier $x_2=\frac{p_1}{p_2}$ (de coût $p_1$), où l'utilité marginale par euro du bien 2 égale celle du bien 1, et l'optimum est le coin $x_1^*=0$, $x_2^*=y/p_2$.

> [!PIEGE]
> Ne pas conclure « $x_1^*=0$ impossible parce que $u_2\to-\infty$ » : c'est $x_2$, pas $x_1$, qui fait diverger l'utilité. La quasi-linéarité en $x_1$ autorise le coin.

### Q1.2.2
> [!INDICATION]
> Substituer la contrainte dans l'utilité et maximiser en $x_2$ seul : la CPO ne fait intervenir que le rapport des prix.

> [!INDICATION]
> Le niveau de $x_2$ ainsi obtenu a un coût qui ne dépend que des prix : le comparer au revenu pour identifier le seuil de revenu au-delà duquel il est accessible, et traiter le cas contraire (coin).

#### Solution
En substituant $x_1=(y-p_2x_2)/p_1$, on maximise $g(x_2)=\frac{y-p_2x_2}{p_1}+\ln x_2$ sur $x_2\in\,]0,y/p_2]$. CPO : $g'(x_2)=-\frac{p_2}{p_1}+\frac{1}{x_2}=0$, soit $x_2=\frac{p_1}{p_2}$, valable seulement si $p_2\cdot\frac{p_1}{p_2}=p_1\le y$. Sinon, maximum au bord $x_2=y/p_2$ (avec $x_1=0$). Le **seuil de revenu** est $y^*=p_1$ :

$$
x_1^*(p_1,p_2,y)=\begin{cases}
\dfrac{y}{p_1}-1 & \text{si } y>p_1 \\
0 & \text{si } y\le p_1
\end{cases}
$$

$$
x_2^*(p_1,p_2,y)=\begin{cases}
\dfrac{p_1}{p_2} & \text{si } y>p_1 \\
\dfrac{y}{p_2} & \text{si } y\le p_1
\end{cases}
$$

**Résultat** : pour $y>p_1$, $x_1^*=\frac{y}{p_1}-1$ et $x_2^*=\frac{p_1}{p_2}$ ; pour $y\le p_1$, $x_1^*=0$ et $x_2^*=\frac{y}{p_2}$.

> [!METHODE]
> Utilité quasi-linéaire $u=x_1+\phi(x_2)$ : la demande de bien 2 est **saturée** à la solution de $\phi'(x_2)=\frac{p_2}{p_1}$, indépendante du revenu ; au-delà, tout le revenu supplémentaire va dans le bien 1.

### Q1.2.3
> [!INDICATION]
> Reporter les demandes par morceaux de Q1.2.2 dans $u_2=x_1+\ln x_2$.

#### Solution
$$
V_2(p_1,p_2,y)=\begin{cases}
\dfrac{y}{p_1}-1+\ln\dfrac{p_1}{p_2} & \text{si } y>p_1 \\
\ln\dfrac{y}{p_2} & \text{si } y\le p_1
\end{cases}
$$

$V_2$ est continue en $y=p_1$ (les deux expressions y valent $\ln\frac{p_1}{p_2}$).

### Q1.3
> [!INDICATION]
> Dériver $V_1$ et $V_2$ par rapport à $y$ (théorème de l'enveloppe : $\frac{\partial V}{\partial y}=\lambda$, utilité marginale du revenu).

> [!INDICATION]
> Pour le consommateur 2, distinguer les deux morceaux de $V_2$ de part et d'autre de $y=p_1$ ; vérifier la continuité de la pente en $p_1$. Interpréter : effet du revenu sur la demande de bien 2.

#### Solution
Les deux utilités indirectes sont **strictement croissantes** en $y$ (préférences monotones) :

- Consommateur 1 : $\frac{\partial V_1}{\partial y}=\frac{2}{y}>0$ et $\frac{\partial^2V_1}{\partial y^2}=-\frac{2}{y^2}<0$ : $V_1$ strictement croissante et strictement concave ;
- Consommateur 2 : pour $y\le p_1$, pente $\frac{1}{y}\ge\frac{1}{p_1}$ (décroissante) ; pour $y>p_1$, $V_2$ est **linéaire**, de pente constante $\frac{1}{p_1}$. En $y=p_1$, $V_2$ est continue et dérivable (pente $\frac{1}{p_1}$ des deux côtés) : concave, puis linéaire.

**Interprétation** : le consommateur 1 n'est jamais rassasié, $\frac{\partial V_1}{\partial y}=\frac{2}{y}$ décroît avec $y$. La demande de bien 2 du consommateur 2 reste égale à $x_2^*=\frac{p_1}{p_2}$ dès que $y>p_1$ (aucun effet revenu sur ce bien) ; tout le revenu supplémentaire est alors consacré au bien 1, dont l'utilité marginale est constante : $\frac{\partial V_2}{\partial y}=\frac{1}{p_1}$.

**Tracé** (schémas en mode texte, sans échelle) : dans le plan $(y,V)$, $V_1$ est une courbe strictement concave croissante, d'allure logarithmique ; $V_2$ est concave croissante, logarithmique jusqu'au point $\left(p_1,\ln\frac{p_1}{p_2}\right)$, puis la droite de pente $\frac{1}{p_1}$, prolongeant la tangente en ce point. Les deux courbes tendent vers $-\infty$ quand $y\to0^+$.

```text
V1 ↑
   |                               _.-----------
   |                      _..--''''
   |                _.--''
   |           _.-''
   |       .-''
   |     .'
   |    /
   |   |
   |   |   V1 → −∞ quand y → 0⁺
   |   |
   +----------------------------------------→ y

V2 ↑
   |                                   _.--'''
   |                            _.--'''   droite de pente 1/p1
   |                    _.--'''● (p1 ; ln(p1/p2))   raccord C¹
   |               _.-''
   |           .-''
   |        .-'    partie logarithmique, concave
   |      .'
   |     /
   |    |
   |    |   V2 → −∞ quand y → 0⁺
   +----------------------------------------------→ y
   0                              p1
```

> [!PIEGE]
> Ne pas croire que $V_2$ a une brisure de pente en $y=p_1$ : les deux pentes y valent $\frac{1}{p_1}$ (raccord $C^1$) ; c'est la dérivée seconde qui saute ($-\frac{1}{p_1^2}$ puis $0$).

### Q1.4
> [!INDICATION]
> Exprimer $T$ en fonction de $u_1$ : reconnaître $x_1x_2=e^{u_1}$.

#### Solution
**Oui.** $T=\sqrt{x_1x_2}=\exp\!\left(\frac{1}{2}\ln(x_1x_2)\right)=\exp\!\left(\frac{u_1}{2}\right)=f(u_1)$ avec $f(t)=e^{t/2}$ strictement croissante : mêmes préférences.

> [!METHODE]
> Même préférences ⟺ même courbes de niveau ⟺ $v=f(u)$ avec $f$ strictement croissante. Ici $u_1=\ln(x_1x_2)$, donc $x_1x_2=e^{u_1}$ et $T=(x_1x_2)^{1/2}=e^{u_1/2}$.

### Q1.5
> [!INDICATION]
> Factoriser $Z$ ; comparer la forme des courbes de niveau de $Z$ et de $u_1$.

> [!INDICATION]
> Tester deux paniers de même utilité $u_1$ (même produit $x_1x_2$) : ont-ils la même valeur de $Z$ ?

#### Solution
**Non.** $Z=(x_1+x_2)^2$ : courbes de niveau = droites, celles de $u_1$ = hyperboles $x_1x_2=c$. Contre-exemple : $u_1(1,4)=\ln4=u_1(2,2)$ mais $Z(1,4)=25\ne16=Z(2,2)$. Donc **non**.

> [!PIEGE]
> « $Z$ croissante en chaque bien » ne suffit pas : il faudrait $Z=f(u_1)$, c'est-à-dire $Z$ constante sur chaque hyperbole $x_1x_2=c$, ce qui est faux.

### Q1.6
> [!INDICATION]
> Comparer les domaines de définition de $H$ et de $u_2$.

> [!INDICATION]
> Trouver deux paniers de même utilité $u_2=x_1+\ln x_2$ (même somme) avec des $H$ différents.

#### Solution
**Non.** $H$ n'est définie que pour $x_1\ge1$ (il faut $\ln x_1\ge0$), alors que $u_2$ est définie sur $]0,+\infty[^2$ : domaines différents, donc pas le même ordre de préférence. Contre-exemple : $u_2(2,e)=3=u_2(3,1)$, mais $H(2,e)=\sqrt{\ln2}+\sqrt e\approx2{,}48\ne\sqrt{\ln3}+1\approx2{,}05=H(3,1)$.

### Q1.7
> [!INDICATION]
> Lire la remise comme marginale : seules les unités au-delà de $S$ coûtent $\frac{p_2}{2}$ (coût continu en $S$), ce qui est cohérent avec l'hypothèse $y>p_2S$.

#### Solution
Hypothèse de lecture : au-delà de $S$, seules les unités excédant $S$ sont facturées $\frac{p_2}{2}$ ; on suppose $y>p_2S$.

### Q1.7.1
> [!INDICATION]
> Écrire le coût total du bien 2 par morceaux et l'inégalité budgétaire correspondante.

> [!INDICATION]
> Vérifier la continuité au point $x_2=S$ et localiser la brisure.

#### Solution
Par morceaux :

$$
p_1x_1+p_2x_2\le y \quad\text{si } 0\le x_2\le S
$$

$$
p_1x_1+p_2S+\frac{p_2}{2}(x_2-S)\le y \quad\text{si } x_2\ge S
$$

soit, sur le second morceau :

$$
p_1x_1+\frac{p_2}{2}x_2\le y-\frac{p_2S}{2}
$$

Continuité au point de brisure $K=\left(\frac{y-p_2S}{p_1},S\right)$, avec $x_1>0$ puisque $y>p_2S$.

### Q1.7.2
> [!INDICATION]
> Calculer les deux intercepts et la brisure $K$ ; comparer les pentes des deux segments dans le plan $(x_1,x_2)$.

> [!INDICATION]
> Quel segment est le plus raide ? L'ensemble budgétaire est-il convexe ?

#### Solution
Dans le plan $(x_1,x_2)$ ($x_1$ en abscisse) : intercepts $\left(\frac{y}{p_1},0\right)$ et $\left(0,\frac{2y}{p_2}-S\right)$ ; premier segment de pente $-\frac{p_1}{p_2}$ jusqu'à $K=\left(\frac{y-p_2S}{p_1},S\right)$, second segment de pente $-\frac{2p_1}{p_2}$ (plus raide).

```text
x2 ↑
   |
   ● (0 ; 2y/p2 − S)
   |\
   | \       2ᵉ segment : pente −2p1/p2 (plus raide)
   |  \
   |   \
   |    ● K = ((y − p2S)/p1 ; S)    brisure
   |     \__
   |        \__     1ᵉʳ segment : pente −p1/p2
   |           \__
   |              \__
   +-----------------●--→ x1
   0             (y/p1 ; 0)
```

L'ensemble budgétaire est **non convexe** : la brisure est rentrante vers l'origine (la corde entre les deux intercepts passe au-dessus de $K$).

> [!PIEGE]
> Une remise au-delà d'un seuil rend l'ensemble budgétaire **non convexe** (contrairement à une hausse de prix au-delà d'un seuil, qui le laisse convexe). Conséquence : la brisure peut ne pas être un optimum, et il faut comparer les tangences de part et d'autre.

### Q1.7.3
> [!INDICATION]
> Les courbes d'indifférence de $u_1$ sont convexes : où peuvent-elles être tangentes à la frontière brisée ?

> [!INDICATION]
> La brisure est-elle un candidat crédible ? (Penser à la non-convexité.)

#### Solution
Trois configurations d'équilibre :

1. **tangence sur le premier segment** ($x_2^*<S$) ;
2. **tangence sur le second segment** ($x_2^*>S$) ;
3. **à la valeur seuil de $y$** : deux tangences simultanées, donc deux paniers optimaux.

La brisure $K$ n'est **jamais** un équilibre : en $K$, quand $x_1$ croît, la pente de la frontière passe de $-\frac{2p_1}{p_2}$ à $-\frac{p_1}{p_2}$ (elle augmente), donc la dérivée de l'utilité le long de la frontière saute vers le haut, ce qui exclut un maximum local. C'est même un minimum local lorsque les deux tangences coexistent ($\frac32p_2S<y<2p_2S$).

```text
x2 ↑
   |
   ● (0 ; 2y/p2 − S)
   |\
   | \
   |  ● B
   |   \
   |    ● K
   |     \__
   |        \__
   |         A ●__
   |              \__
   +-----------------●--→ x1
   0             (y/p1 ; 0)

B : tangence sur le 2ᵉ segment (la remise est utilisée), optimum si y > y*
A : tangence sur le 1ᵉʳ segment (la remise n'est pas utilisée), optimum si y < y*
K : brisure, jamais optimale
```

À $y=y^*$, une même courbe d'indifférence est tangente à la frontière en $A$ et en $B$ et passe au-dessus de $K$.

### Q1.7.4
> [!INDICATION]
> Sur chaque segment, le problème ressemble à un problème Cobb-Douglas ordinaire : l'optimum « virtuel » de chaque segment se calcule avec le revenu et le prix effectifs de ce segment.

> [!INDICATION]
> Écrire les conditions de validité de chaque candidat (être du bon côté de $S$), puis, quand les deux sont valables, comparer leurs utilités.

> [!INDICATION]
> La comparaison se ramène à $y$ vs $\sqrt2\,(y-\frac{p_2S}{2})$ ; en déduire le seuil $y^*$.

#### Solution
- Segment 1 : $x_1=\frac{y}{2p_1}$, $x_2=\frac{y}{2p_2}$, valable ssi $y\le2p_2S$ ;
- Segment 2 (revenu virtuel $\tilde y=y-\frac{p_2S}{2}$, prix $\frac{p_2}{2}$) : $x_1=\frac{\tilde y}{2p_1}$, $x_2=\frac{\tilde y}{p_2}$, valable ssi $y\ge\frac{3}{2}p_2S$.

Quand les deux sont valables, le premier l'emporte ssi

$$
\frac{y^2}{4p_1p_2}>\frac{\tilde y^2}{2p_1p_2}
$$

soit $y>\sqrt2\,\tilde y$, c'est-à-dire $y<\left(1+\frac{1}{\sqrt2}\right)p_2S$. Avec $y^*=\left(1+\frac{1}{\sqrt2}\right)p_2S\approx1{,}707\,p_2S$ (on vérifie $\frac32p_2S<y^*<2p_2S$) :

$$
(x_1^*,x_2^*)=\begin{cases}
\left(\dfrac{y}{2p_1},\,\dfrac{y}{2p_2}\right) & \text{si } p_2S<y<y^* \\
\left(\dfrac{y-p_2S/2}{2p_1},\,\dfrac{y-p_2S/2}{p_2}\right) & \text{si } y>y^*
\end{cases}
$$

- si $p_2S<y<y^*$ : $x_2^*<S$, la remise n'est pas utilisée ;
- si $y=y^*$ : deux optima ;
- si $y>y^*$ : $x_2^*>S$, la remise est utilisée.

> [!METHODE]
> Budget brisé : calculer l'optimum virtuel de chaque segment, vérifier sa validité (bon côté de la brisure), puis comparer les utilités des candidats valides. Ne jamais conclure à l'optimalité de la brisure sans vérification (ici elle n'est jamais optimale : la pente de la frontière y saute vers le haut).

### Q1.7.5
> [!INDICATION]
> Même démarche que Q1.7.4, mais avec $u_2=x_1+\ln x_2$ : la CPO se résout sur chaque segment comme en Q1.2.2, avec le prix du bien 2 propre au segment. Attention : le coin $x_1=0$ est possible ici.

> [!INDICATION]
> Comparer les utilités des candidats : poser $s=\frac{y-p_2S/2}{p_1}$ et utiliser $\ln s\le s-1$.

#### Solution
On maximise $g(x_2)=\frac{y-c(x_2)}{p_1}+\ln x_2$ le long de la frontière. Candidats :

- **C1** : $x_2=\frac{p_1}{p_2}$, $x_1=\frac{y}{p_1}-1$, valable si $\frac{p_1}{p_2}\le S$ ;
- **C2** : $x_2=\frac{2p_1}{p_2}$, $x_1=\frac{y-p_1-\frac{p_2S}{2}}{p_1}$, valable si $\frac{2p_1}{p_2}\ge S$ et $y\ge p_1+\frac{p_2S}{2}$ ;
- **C3** (coin) : $x_1=0$, $x_2=\frac{2y}{p_2}-S$, maximum du second segment lorsque $y<p_1+\frac{p_2S}{2}$ (C2 n'est alors pas finançable).

Comparaisons : $u_{C2}-u_{C3}=s-1-\ln s\ge0$ avec $s=\frac{y-p_2S/2}{p_1}$, donc C2 domine C3 dès qu'il est valable ; $u_{C1}-u_{C2}=\frac{p_2S}{2p_1}-\ln2$, donc C1 bat C2 ssi $p_1<\frac{p_2S}{2\ln2}$ ; C1 bat C3 ssi $\frac{y}{p_1}-1\ge\ln\!\left(\frac{2y}{p_1}-\frac{p_2S}{p_1}\right)$.

**Récapitulatif** (avec $y>p_2S$) :

| régime | condition sur $y$ | optimum |
|---|---|---|
| $p_1\le\frac{p_2S}{2}$ | quelconque | C1 : $x_2^*=\frac{p_1}{p_2}<S$, $x_1^*=\frac{y}{p_1}-1$ |
| $\frac{p_2S}{2}<p_1\le p_2S$ | $y\ge p_1+\frac{p_2S}{2}$ | C1 si $p_1<\frac{p_2S}{2\ln2}$, C2 si $p_1>\frac{p_2S}{2\ln2}$ ($x_2^*=\frac{2p_1}{p_2}>S$), ex æquo si égalité |
| id. | $y<p_1+\frac{p_2S}{2}$ | C1 ou C3 selon $\frac{y}{p_1}-1\gtrless\ln\!\left(\frac{2y}{p_1}-\frac{p_2S}{p_1}\right)$ (ex æquo si égalité) |
| $p_1>p_2S$ | $y\ge p_1+\frac{p_2S}{2}$ | C2 : $x_2^*=\frac{2p_1}{p_2}>S$ |
| id. | $y<p_1+\frac{p_2S}{2}$ | C3 : $x_1^*=0$, $x_2^*=\frac{2y}{p_2}-S$ |

La brisure n'est jamais choisie ; le coin $x_1^*=0$ est possible pour le consommateur 2 (pas pour le consommateur 1).

> [!PIEGE]
> Ne pas oublier le coin $x_1=0$ : avec une utilité quasi-linéaire en $x_1$, il peut être optimal dès que $p_1>\frac{p_2S}{2}$, quand le revenu est faible ($y<p_1+\frac{p_2S}{2}$).

#### Compléments de cours — Partie 1 (consommateur)

**CPO et solutions de coin.** Pour $\max u(x)$ s.c. $p\cdot x\le y$, $x\ge0$ : à l'intérieur, $\nabla u=\lambda p$ (TMS = rapport des prix) ; au bord $x_i=0$, il faut $UM_i\le\lambda p_i$. Si $u$ contient $\ln x_i$, le bord $x_i=0$ est exclu (Inada : $UM_i\to+\infty$).

**Utilité indirecte et enveloppe.** $V(p,y)=\max\{u(x):p\cdot x\le y\}$ ; $\frac{\partial V}{\partial p_i}=-\lambda x_i^*$ (identité de Roy) et $\frac{\partial V}{\partial y}=\lambda$ : la pente de $V$ en $y$ est l'utilité marginale du revenu. C'est ce qui explique la concavité de $V_1$ ($\lambda=\frac2y$ décroissant) et la linéarité de $V_2$ pour $y>p_1$ ($\lambda=\frac1{p_1}$ constant).

**Transformations monotones.** $v=f(u)$ avec $f$ strictement croissante ⟺ mêmes préférences ⟺ mêmes courbes de niveau. Méthode pratique : prendre deux paniers de même utilité $u$ et comparer leurs $v$ ; ou comparer les domaines de définition.

**Budget brisé.** Une remise marginale au-delà d'un seuil rend le coût concave en la quantité, donc l'ensemble budgétaire **non convexe** (brisure rentrante). La brisure n'est alors jamais optimale (la pente de la frontière y saute vers le haut) : on calcule l'optimum virtuel de chaque segment (revenu et prix effectifs), on teste sa validité, et on compare les utilités des candidats valides.

## Deuxième partie — Bien collectif et contributions volontaires

**Rappel de cours** : un bien collectif profite à tous ; l'optimum public (Samuelson) égalise la **somme des TMS** au coût marginal : $\sum_i \frac{UM_{i,X_2}}{UM_{i,x}}=\frac{dX_1}{dX_2}$. Ici l'utilité du type $i$ s'écrit $x_{1i}+\alpha_i\ln X_2$, avec $\alpha_1=1$ et $\alpha_2=2$. En financement volontaire (Nash), chacun maximise son utilité en prenant les contributions des autres comme données : chacun ignore le bénéfice externe de sa contribution (free-riding), d'où un sous-provisionnement. Avec une technologie de production concave $X_2=2\sqrt{X_1}$, la CPO d'un contributeur fait intervenir $\frac{dX_2}{dz}=\frac{1}{\sqrt{X_1}}=\frac{2}{X_2}$.

### Q2.1
> [!INDICATION]
> Quel critère l'État applique-t-il en maximisant « la somme des utilités de ses citoyens » ?

#### Solution
L'État maximise la **somme des utilités** (critère utilitariste, poids égaux) : $W=N_1u_1+N_2u_2$.

### Q2.1.1
> [!INDICATION]
> Écrire la contrainte de ressource totale en bien 1 : consommation privée + quantité $X_1$ consacrée à la production du bien collectif égale $\Delta$. Exprimer $X_1$ en fonction de $X_2$ grâce à $X_2=2\sqrt{X_1}$.

#### Solution
Avec $x_{1i}+z_{1i}=\omega_{1i}$, $X_1=N_1z_{11}+N_2z_{12}$ et $X_1=\frac{X_2^2}{4}$, le programme de l'État est :

$$
\begin{aligned}
&\max_{x_{11},x_{12},X_2} && N_1(x_{11}+\ln X_2)+N_2(x_{12}+2\ln X_2) \\
&\text{s.c.} && N_1x_{11}+N_2x_{12}+\frac{X_2^2}{4}=\Delta
\end{aligned}
$$

(avec $x_{1i}>0$, $X_2>0$).

### Q2.1.2
> [!INDICATION]
> Un optimum utilitariste est-il Pareto-efficace ? Quelle règle de Samuelson la solution vérifie-t-elle (somme des TMS = coût marginal) ?

> [!INDICATION]
> Quel rôle joue la quasi-linéarité en $x_1$ sur la dépendance de $X_2^*$ au revenu et sur l'unicité de la répartition ?

#### Solution
1. **Efficacité au sens de Pareto** : maximiser une somme pondérée positivement d'utilités produit une allocation Pareto-efficace ;
2. **règle de Samuelson** : $\frac{N_1+2N_2}{X_2}=\frac{X_2}{2}$ (TMS du type $i$ : $\frac{\alpha_i}{X_2}$ ; coût marginal $\frac{dX_1}{dX_2}=\frac{X_2}{2}$) ;
3. **quasi-linéarité** : $X_2^*$ ne dépend pas de la répartition des dotations (seulement de $\Delta$, et pas de $\Delta$ tant que $\Delta>X_1^*$, pour que les consommations restent strictement positives) ; la répartition de $x_1$ entre types est indéterminée ;
4. $X_2^*>0$ toujours (le $\ln$ impose $X_2>0$).

### Q2.1.3
> [!INDICATION]
> Substituer la contrainte dans $W$ : il ne reste qu'une variable, $X_2$. Dériver et conclure (concavité).

#### Solution
$W=\Delta-\frac{X_2^2}{4}+(N_1+2N_2)\ln X_2$. CPO :

$$
-\frac{X_2}{2}+\frac{N_1+2N_2}{X_2}=0
$$

d'où $X_2^2=2(N_1+2N_2)$ ; dérivée seconde $<0$ : maximum unique en $X_2$.

### Q2.1.3.1
> [!INDICATION]
> Résoudre la CPO de Q2.1.3 et en déduire $X_1^*=\frac{(X_2^*)^2}{4}$.

#### Solution
$$\boxed{X_2^*=\sqrt{2(N_1+2N_2)}}$$

$$\boxed{X_1^*=\frac{N_1+2N_2}{2}}$$

### Q2.1.3.2
> [!INDICATION]
> $X_2^*$ est-il unique ? Et le couple $(x_{11},x_{12})$ : quelles équations le lient à $\Delta$ et $X_1^*$ ?

#### Solution
**$X_2^*$ est unique** ; la solution n'est **pas unique** en $(x_{11},x_{12})$ : tout couple tel que

$$
N_1x_{11}+N_2x_{12}=\Delta-\frac{N_1+2N_2}{2}
$$

(avec $x_{1i}>0$) est optimal. **Interprétation** : utilités quasi-linéaires en $x_1$ → l'État est indifférent à la répartition du bien privé ; seul le total compte, et le niveau du bien collectif est, lui, parfaitement déterminé.

> [!METHODE]
> Avec des utilités quasi-linéaires, l'optimum public détermine le niveau du bien collectif indépendamment de la richesse, et laisse indéterminée la répartition du bien privé : le critère utilitariste ne tranche pas entre les distributions de revenu.

### Q2.1.3.3
> [!INDICATION]
> Dériver $X_2^*=\sqrt{2(N_1+2N_2)}$ par rapport à $N_1$ puis $N_2$ ; commenter la concavité.

#### Solution
$X_2^*$ **croît strictement** avec chaque effectif :

$$
\frac{\partial X_2^*}{\partial N_1}=\frac{1}{X_2^*}>0
$$

$$
\frac{\partial X_2^*}{\partial N_2}=\frac{2}{X_2^*}>0
$$

mais concavement (racine carrée) : doubler la population multiplie $X_2^*$ par $\sqrt2$. $X_1^*=\frac{N_1+2N_2}{2}$ croît linéairement. Interprétation : la disposition à payer totale croît avec la population, mais le coût marginal croissant ($X_1=X_2^2/4$) limite la hausse de $X_2$.

### Q2.1.3.4
> [!INDICATION]
> La charge moyenne par individu est $\bar c=\frac{X_1^*}{N_1+N_2}$ : l'exprimer avec le coefficient moyen $\bar\alpha$, puis dériver par rapport à $N_1$ et $N_2$.

> [!INDICATION]
> Le coût total $X_1^*$ est-il fixe quand la population augmente ? Conclure selon le type des citoyens ajoutés.

#### Solution
$$
\bar c=\frac{X_1^*}{N_1+N_2}=\frac{N_1+2N_2}{2(N_1+N_2)}=\frac{\bar\alpha}{2}
$$

$$
\frac{\partial\bar c}{\partial N_1}=-\frac{N_2}{2N^2}\le0
$$

$$
\frac{\partial\bar c}{\partial N_2}=\frac{N_1}{2N^2}\ge0
$$

**Réponse précise** : la charge moyenne ne décroît pas systématiquement — elle décroît si l'on ajoute des type 1 ($\alpha_1=1<\bar\alpha$ si $N_2>0$), croît si l'on ajoute des type 2, et est constante en croissance proportionnelle. L'intuition « répartir un coût fixe » est fausse ici : $X_1^*$ croît avec la population.

### Q2.2
> [!INDICATION]
> Quel concept d'équilibre décrit des contributions librement choisies, chacun prenant les autres comme donnés ?

#### Solution
On étudie l'**équilibre de Nash** des contributions volontaires : chaque citoyen choisit $z_{1i}$ en prenant les contributions des autres comme données.

### Q2.2.1
> [!INDICATION]
> Dans le groupe $i$, la quantité de bien collectif produite est $X_{2i}=2\sqrt{N_i z_{1i}}$ : poser le programme individuel (contributions des autres fixées).

#### Solution
Chaque groupe produit son propre bien collectif $X_{2i}=2\sqrt{X_{1i}}=2\sqrt{N_i z_{1i}}$, indépendamment de l'autre groupe.

### Q2.2.1.1
> [!INDICATION]
> CPO d'un membre du groupe 1 : $\frac{d}{dz}[-z+\ln X_2]=-1+\frac{1}{X_2}\frac{dX_2}{dz}=0$, avec $\frac{dX_2}{dz}=\frac{2}{X_2}$ (les autres contributions sont fixées). En déduire la valeur de $X_2$ qui annule la CPO.

> [!INDICATION]
> En équilibre symétrique, $X_2=2\sqrt{N_1z_{11}}$ : en déduire $z_{11}$, $X_{11}$, $X_{21}$.

#### Solution
CPO : $-1+\frac{2}{X_2^2}=0$, d'où $X_2^2=2$. Symétrique :

$$\boxed{z_{11}=\frac{1}{2N_1}}$$

$$\boxed{X_{11}=N_1z_{11}=\frac{1}{2}}$$

$$\boxed{X_{21}=\sqrt2}$$

### Q2.2.1.2
> [!INDICATION]
> Même calcul avec $\alpha_2=2$ : seul le coefficient de $\ln X_2$ change dans la CPO.

#### Solution
CPO : $-1+\frac{2\cdot2}{X_2^2}=0$, d'où $X_2^2=4$. Symétrique :

$$\boxed{z_{12}=\frac{1}{N_2}}$$

$$\boxed{X_{12}=1}$$

$$\boxed{X_{22}=2}$$

### Q2.2.1.3
> [!INDICATION]
> Comparer au Samuelson : dans le groupe $i$, la somme des TMS vaut $N_i\frac{\alpha_i}{X_{2i}}$ et le coût marginal $\frac{X_{2i}}{2}$ — quel écart ? Comparer aussi à l'optimum du groupe et à l'optimum global $X_2^*$.

#### Solution
**Non**, pour deux raisons : (1) **free-riding** — l'optimum du groupe $i$ donnerait $X_{2i}=\sqrt{2\alpha_iN_i}$, soit $\sqrt{N_i}$ fois le niveau de Nash ; la somme des TMS ($N_i\sqrt{\alpha_i/2}$) dépasse le coût marginal ($\sqrt{\alpha_i/2}$) d'un facteur $N_i$ ; (2) **fragmentation** : chaque groupe ne profite que de son propre bien collectif, alors qu'un bien collectif unique, non rival, profiterait aux $N_1+N_2$ citoyens. Au total, $X_{11}+X_{12}=\frac32\le X_1^*=\frac{N_1+2N_2}{2}$, avec inégalité stricte dès que $N_1+N_2>2$.

> [!METHODE]
> Règle de Samuelson violée = sous-provisionnement : en Nash, chaque contributeur égalise son TMS à son coût marginal privé, oubliant les $N_i-1$ bénéficiaires externes.

### Q2.2.1.4
> [!INDICATION]
> Exprimer $z_{1i}$, $X_{1i}=N_i z_{1i}$ et $X_{2i}$ en fonction de $N_i$ ; que deviennent-ils quand $N_i$ augmente ?

#### Solution
$z_{1i}=\frac{\alpha_i}{2N_i}$ **décroît en $\frac1{N_i}$**, tandis que $X_{1i}=\frac{\alpha_i}{2}$ et $X_{2i}=\sqrt{2\alpha_i}$ sont **constants** : la contribution totale du groupe et son bien collectif ne dépendent pas de sa taille en équilibre de Nash (le free-riding compense exactement la taille).

### Q2.2.2
> [!INDICATION]
> Le bien collectif est unique et financé par tous : exprimer $X_2$ avec les contributions $z_{11}$, $z_{12}$ et les effectifs.

#### Solution
Bien collectif unique, financé par tous : $X_2=2\sqrt{X_{11}+X_{12}}=2\sqrt{N_1z_{11}+N_2z_{12}}$, avec $X_{1i}=N_iz_{1i}$. Chaque citoyen choisit sa contribution en prenant celles des autres comme données, comme en 2.2.1.

### Q2.2.2.1
> [!INDICATION]
> Reprendre la CPO de Nash de 2.2.1 (contributions des autres données) : que dit-elle du niveau de bien collectif souhaité par chaque type ? Dépend-il des effectifs ?

> [!INDICATION]
> Un citoyen qui croit tous les autres identiques à lui anticipe $N_1+N_2$ contributions égales à la sienne : en déduire $z_{1i}$ pour chaque type, puis calculer l'offre effective avec les vraies contributions $N_1z_{11}+N_2z_{12}$.

#### Solution
CPO de Nash (avec $\frac{\partial X_2}{\partial z}=\frac{2}{X_2}$) : $-1+\frac{2\alpha_i}{X_2^2}=0$, soit $X_2^2=2\alpha_i$. Avec $N=N_1+N_2$ contributions anticipées égales, $X_2=2\sqrt{Nz_{1i}}$, donc $4Nz_{1i}=2\alpha_i$ :

$$\boxed{z_{11}=\frac{1}{2(N_1+N_2)}}$$

$$\boxed{z_{12}=\frac{1}{N_1+N_2}}$$

Les types 1 et 2 anticipent donc $X_2=\sqrt2$ et $X_2=2$. Offre effective :

$$
X_1=N_1z_{11}+N_2z_{12}=\frac{N_1+2N_2}{2(N_1+N_2)}
$$

$$\boxed{X_2=2\sqrt{X_1}=\sqrt{\frac{2(N_1+2N_2)}{N_1+N_2}}}$$

Cette offre est comprise entre $\sqrt2$ et $2$ (voir Q2.2.2.2) : les anticipations sont fausses, le type 1 sous-estime l'offre et le type 2 la surestime.

**Remarque** : si chaque citoyen croyait au contraire que les autres *imitent* sa contribution, il dériverait $\ln\!\big(2\sqrt{Nz}\big)$ avec $N$ fixe : sa CPO serait $-1+\frac{\alpha_i}{2z}=0$, d'où $z=\frac{\alpha_i}{2}$ et $X_2=\sqrt{2(N_1+2N_2)}=X_2^*$. Cette conjecture d'imitation n'est pas le comportement de Nash posé en 2.2 (« participations des autres comme données ») ; elle n'est pas retenue ici.

> [!PIEGE]
> Ne pas confondre l'offre *anticipée* ($\sqrt2$ ou $2$, calculée avec la population perçue) et l'offre *effective* (calculée avec $N_1z_{11}+N_2z_{12}$) : seules les contributions réelles produisent le bien collectif.

### Q2.2.2.2
> [!INDICATION]
> Comparer l'offre effective de Q2.2.2.1 aux niveaux séparés $\sqrt2$ (type 1) et $2$ (type 2) : calculer $X_2^2-2$ et $4-X_2^2$.

#### Solution
**Pas pour tous.** Avec $N=N_1+N_2$ et $X_2^2=\frac{2(N_1+2N_2)}{N}$ :

$$
X_2^2-2=\frac{2N_2}{N}>0
$$

$$
4-X_2^2=\frac{2N_1}{N}>0
$$

donc $\sqrt2<X_2<2$ : l'offre s'améliore pour les citoyens de type 1 (ils profitent des contributions du type 2) et se dégrade pour ceux de type 2 ; la contribution totale passe de $\frac32$ à $\frac{N_1+2N_2}{2N}<1$.

### Q2.2.2.3
> [!INDICATION]
> Croyances exactes : écrire les CPO de Nash des deux types avec le même $X_2$ effectif — peuvent-elles être vérifiées ensemble ? Que conclut-on sur un équilibre où les deux contribuent ?

> [!INDICATION]
> Tester le coin $z_{11}=0$ : le type 2 fournit seul le bien collectif ; vérifier que le type 1 ne veut pas contribuer (dérivée de son utilité en $z_{11}=0$ négative).

#### Solution
CPO incompatibles ($X_2^2=2$ vs $4$) : **pas d'équilibre avec les deux types contributeurs**. L'équilibre est au coin :

$$\boxed{z_{11}=0}$$

Le type 2 fournit seul : CPO $-1+\frac{4}{X_2^2}=0$ donne $X_2=2$, d'où

$$\boxed{z_{12}=\frac{1}{N_2}}$$

$$\boxed{X_2=2}$$

Vérification : pour le type 1, en $z_{11}=0$, $\frac{\partial u_1}{\partial z_{11}}=-1+\frac{2}{X_2^2}=-\frac12<0$.

Réciproquement, le type 1 seul ($X_2=\sqrt2$) n'est pas un équilibre : le type 2 y gagnerait à contribuer ($-1+\frac{4}{2}=1>0$).

**Oui** : le type 1 (moins valorisateur) ne contribue pas et free-ride sur le type 2 ; $X_2=2$, plus que l'offre naïve de Q2.2.2.1 (inférieure à $2$), mais moins que l'optimum $\sqrt{2(N_1+2N_2)}\ge\sqrt6>2$.

> [!METHODE]
> En financement volontaire d'un bien public avec des valorisations différentes, quand les CPO des deux types sont incompatibles, l'équilibre est au coin : seul le type qui valorise le plus le bien collectif contribue (ici le type 2), au niveau où son propre TMS égale le coût marginal.

#### Compléments de cours — Partie 2 (bien collectif)

**Règle de Samuelson.** Pour un bien public $X_2$ produit à partir du bien privé ($X_1=g(X_2)$, coût marginal $\frac{dX_1}{dX_2}$), l'optimum (utilitariste ou Pareto) vérifie $\sum_i \frac{\partial u_i/\partial X_2}{\partial u_i/\partial x_i}=\frac{dX_1}{dX_2}$ : la somme des dispositions marginales à payer égale le coût marginal. Ici $\frac{\partial u_i}{\partial X_2}=\frac{\alpha_i}{X_2}$, $\frac{\partial u_i}{\partial x_i}=1$, et $\frac{dX_1}{dX_2}=\frac{X_2}{2}$.

**Financement volontaire (Nash).** Chacun maximise $\omega_i-z_i+\alpha_i\ln X_2$ en prenant les autres $z$ comme donnés. Avec $X_2=2\sqrt{X_1}$ et $X_1=\sum z_j$, la CPO individuelle est $-1+\frac{2\alpha_i}{X_2^2}=0$ : le membre ignore les $N-1$ autres bénéficiaires. Conséquences :

- groupes séparés : équilibre symétrique $z_i=\frac{\alpha_i}{2N_i}$, $X_{2i}=\sqrt{2\alpha_i}$ — indépendant de $N_i$ en niveau total, sous-provisionnement d'un facteur $\sqrt{N_i}$ par rapport à l'optimum du groupe ;
- bien collectif unique avec croyance « tous comme moi » : chaque type vise son niveau $X_2^2=2\alpha_i$ avec $N_1+N_2$ contributeurs anticipés, d'où $z_i=\frac{\alpha_i}{2(N_1+N_2)}$ et une offre effective $X_2=\sqrt{\frac{2(N_1+2N_2)}{N_1+N_2}}$ comprise entre $\sqrt2$ et $2$ ;
- croyances exactes : CPO incompatibles ($X_2^2=2$ vs $4$), équilibre au coin $z_{11}=0$, $X_2=2$ (free-riding total du type le moins valorisateur).

## Bilan

**Méthodes à retenir** :

- **Consommateur** : Lagrangien et CPO ; coin exclu par Inada pour les $\ln$, possible pour un bien linéaire (quasi-linéaire) ; demandes Cobb-Douglas ($\frac{y}{2p_i}$) et quasi-linéaires (demande de bien 2 constante $x_2=\frac{p_1}{p_2}$ pour $y>p_1$, seuil $y^*=p_1$) ; utilité indirecte, enveloppe ($\frac{\partial V}{\partial y}=\lambda$), identité de Roy ; mêmes préférences = transformation monotone strictement croissante (sinon contre-exemple sur deux paniers de même utilité) ; budget brisé par remise marginale : ensemble non convexe, brisure jamais optimale ici, optimum virtuel par segment + comparaison des utilités (seuil $y^*=(1+\frac{1}{\sqrt2})p_2S$ pour $u_1$) ; pour $u_2$, ajouter le candidat coin $x_1=0$ et comparer ($s-1-\ln s\ge0$, $\frac{p_2S}{2p_1}$ vs $\ln2$) (Q1.1–Q1.7).
- **Bien collectif** : optimum utilitariste = Pareto-efficace, règle de Samuelson $\sum\text{TMS}=\frac{X_2}{2}$ donnant $X_2^*=\sqrt{2(N_1+2N_2)}$, $X_1^*=\frac{N_1+2N_2}{2}$ ; quasi-linéarité → $X_2^*$ unique, répartition de $x_1$ indéterminée ; charge moyenne $\frac{N_1+2N_2}{2(N_1+N_2)}$ (dépend de la composition des effectifs) ; Nash volontaire : $z_i=\frac{\alpha_i}{2N_i}$ en groupe séparé (sous-provisionnement, $X_{2i}=\sqrt{2\alpha_i}$ constant), $z_i=\frac{\alpha_i}{2(N_1+N_2)}$ avec croyance naïve ($\sqrt2<X_2<2$ : mieux pour le type 1, moins bien pour le type 2), coin $z_{11}=0$, $X_2=2$ avec croyances exactes (Q2.1–Q2.2.2.3).

**Pré-requis à revoir** : CPO et conditions de second ordre, théorème de l'enveloppe et identité de Roy, transformations monotones, convexité des ensembles budgétaires, règle de Samuelson, équilibre de Nash et free-riding.

**Questions classiques transposables à d'autres sujets** : Q1.1.2 (Cobb-Douglas), Q1.2.2 (quasi-linéaire, seuil de revenu), Q1.3 (utilité indirecte et enveloppe), Q1.4–Q1.6 (transformations monotones : une oui, deux non avec contre-exemples), Q1.7 (budget brisé), Q2.1.3 (Samuelson), Q2.2.1 (Nash, free-riding, effet de taille), Q2.2.2 (croyances et bien collectif unique).

**Limites** : les questions graphiques (Q1.3, Q1.7.2, Q1.7.3) sont traitées par une description précise des tracés et des schémas en mode texte, sans échelle ; lecture de Q1.7 : remise marginale au-delà de $S$ ; lecture de Q2.2.2.1 : comportement de Nash (contributions des autres données) avec anticipations « tous identiques à moi ».
