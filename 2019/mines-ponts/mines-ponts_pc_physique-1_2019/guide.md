# Mines-Ponts PC — Physique 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux questions physiques organisent cette épreuve de trois heures sans calculatrice : **comment mettre la sève en traction et en observer les conséquences ?** **Un arbre qui admet une position penchée d'équilibre peut-il quand même tomber ?**

- **Partie I, Q1 à Q15.** L'hydrostatique explique l'apparition de pressions négatives. Un bilan d'énergie détermine si une bulle peut croître. Viennent ensuite l'écoulement visqueux en conduite et sa modification dans le référentiel tournant du cavitron.
- **Partie II, Q16 à Q30.** Pour l'arbre mort, on combine adhérence, bras de levier et énergie de pesanteur. Pour l'arbre vivant, on modélise la traînée, puis on confronte deux critères distincts : l'annulation du moment total et la possibilité dynamique de franchir une position donnée.

**Gestion du temps.** Les parties peuvent être abordées indépendamment. Sur trente questions, Q1–Q3, Q6, Q16–Q19 et Q24–Q25 permettent d'avancer rapidement. Réserver du temps pour Q28–Q30 : c'est là que la distinction entre équilibre et mouvement devient décisive. Deux précautions de notation évitent beaucoup de reprises : la longueur du tuyau est $2R$, et l'angle doit être en radians dans un travail de rotation.

Les graduations des figures 3 et 5 subsistent dans l'extrait, mais pas les tracés expérimentaux permettant les lectures. Le corrigé donne les constructions à faire sur les figures et les conversions numériques qui en dépendent.

## Partie I — Physique du cavitron

On suivra successivement trois grandeurs qui ne jouent pas le même rôle : la pression **dans** le liquide, la différence de pression **entre les extrémités**, enfin le débit obtenu pour cette différence.

### I.A — Pressions négatives

### Q1
> [!INDICATION]
> Isoler une tranche horizontale : quelle face doit supporter le poids de la tranche ? Utiliser ensuite la pression imposée aux racines.

#### Solution

Sur une tranche de section $S$ et d'épaisseur $\mathrm dz$, le bilan vertical est $p(z)S-p(z+\mathrm dz)S-\rho_e gS\,\mathrm dz=0$. La pression décroît donc à la pente $-\rho_e g$. L'intégration depuis le sol donne

$$\boxed{p(z)=p_0-\rho_e gz}$$

La hauteur où la colonne a perdu l'équivalent de la pression atmosphérique vaut

$$\boxed{z_m=\frac{p_0}{\rho_e g}=10\ \mathrm m}$$

Un arbre de plusieurs dizaines de mètres dépasse cette hauteur. Le résultat ne signifie pas que la sève ne peut pas monter plus haut : il signifie que, pour que la colonne reste continue et en équilibre dans ce modèle, sa partie supérieure doit supporter une traction.

> [!PIEGE]
> $p(z)-p_0$ est négative dès que $z>0$. La question porte sur la pression $p(z)$ elle-même, qui ne devient négative qu'au-dessus de $z_m$.

### Q2
> [!INDICATION]
> Faire le bilan sur le piston, pas sur toute l'eau. Employer une pression algébrique sans préjuger du sens de la force résultante du liquide.

#### Solution

La normale allant du liquide vers le piston est $+\hat u_z$. La force du liquide **sur le piston** est donc $pS\hat u_z$, avec $p$ encore inconnu. Il n'y a ici ni force atmosphérique ni poids à ajouter. La somme avec $F\hat u_z$ doit être nulle :

$$\boxed{p=-\frac FS}$$

Le signe négatif est indispensable : le liquide tire le piston vers le bas pendant que l'opérateur le tire vers le haut.

### Q3
> [!INDICATION]
> Choisir la normale sortante du système « bulle et interface ». Comparer le sens de cette normale avec celui du déplacement de l'interface.
 
> [!INDICATION]
> Le piston est tiré à force constante. Quelle conséquence cela a-t-il lorsqu'on intègre le travail de pression ?

#### Solution

Sur un élément d'aire $\mathrm dS$, la force exercée par le milieu extérieur au système est $-p\,\mathrm dS\,\hat u_r$. Lors du gonflement de la bulle, l'élément se déplace de $\mathrm dr\,\hat u_r$. En sommant les travaux élémentaires sur la sphère, on trouve

$$\delta W_p=-p\,4\pi r^2\,\mathrm dr$$

Le facteur $4\pi r^2\,\mathrm dr$ est exactement l'accroissement du volume de la bulle. À $p<0$, ce travail est positif pour une expansion : la traction du liquide favorise l'agrandissement d'une cavité. Pour l'énergie potentielle associée, le signe est opposé. Comme $p=-F/S$ est constante,

$$\boxed{E_{p,\mathrm{press}}(r)-E_{p,\mathrm{press}}(0)=\frac{4\pi}{3}pr^3}$$

> [!METHODE]
> Pour obtenir le signe de $-p\,\mathrm dV$, dessiner le système : la pression à utiliser est celle du milieu qui exerce la force sur sa frontière mobile.

### Q4
> [!INDICATION]
> Une contribution dépend de la surface créée et l'autre du volume créé. Laquelle domine pour un très petit rayon ?

> [!INDICATION]
> Pour réduire la courbe, utiliser l'équation qui définit le rayon critique avant de remplacer les constantes par leurs valeurs numériques.

#### Solution

Prenons $E_p(0)=0$. La création de l'interface sphérique coûte $4\pi\gamma_e r^2$, tandis que la mise en traction fournit la contribution négative calculée en Q3. Leur somme vaut

$$\boxed{E_p(r)=4\pi\gamma_e r^2+\frac{4\pi p}{3}r^3}$$

Le terme constant et le terme linéaire sont nuls. La dérivée $4\pi r(2\gamma_e+pr)$ est positive aux petits rayons, puis négative. Le maximum non nul est atteint pour

$$r_c=-\frac{2\gamma_e}{p}$$

En remplaçant $pr_c$ par $-2\gamma_e$ dans l'énergie au maximum, on obtient

$$E_a=\frac{4\pi}{3}\gamma_e r_c^2$$

Pour $p=-2{,}0\times10^6\ \mathrm{Pa}$ :

$$\boxed{r_c=7\times10^{-8}\ \mathrm m}$$

$$\boxed{E_a\simeq1{,}4\times10^{-15}\ \mathrm J}$$

En divisant l'expression de $E_p(r_c x)$ par $E_a$, le terme de surface devient $3x^2$ et le terme de volume $-2x^3$. La courbe universelle a donc pour équation

$$\boxed{\epsilon(x)=x^2(3-2x)}$$

```text
 ε
 1 │        ╭──●──╮
   │    ╭───╯     ╰╮
 0 ●────╯───────────●─────→ x
   │                 ╲
   │                  ╲
   │                   ╲
−4 │                    ●
   0           1   3/2  2
```

Pour construire le tracé : placer le départ horizontal en $0$, le point d'inflexion $(1/2,1/2)$ et le sommet horizontal $(1,1)$. La branche descendante recoupe l'axe en $3/2$ et atteint $-4$ en $2$.

### Q5
> [!INDICATION]
> Comparer d'abord l'énergie de l'état sans bulle à celle des états **voisins**, puis à celle d'une bulle de taille proche de la borne du modèle.

> [!INDICATION]
> Sur un diagramme d'énergie, quel dénivelé doit être franchi avant que le mouvement dans le sens des rayons croissants soit favorable ?

#### Solution

Une petite augmentation du rayon à partir de zéro coûte de l'énergie : $E_p(r)$ est d'abord positive. L'état sans bulle est stable vis-à-vis d'une petite perturbation. Pour autant, dès que $r>3r_c/2$, la courbe est plus basse qu'au départ. À la borne $r_b=2r_c$, son énergie vaut $-4E_a$. Le minimum local en zéro n'est donc pas le minimum global : c'est la **métastabilité**.

Il ne suffit pas de constater que l'état final a une énergie plus faible. Partant du liquide sans bulle, on doit fournir la différence $E_p(r_c)-E_p(0)$, soit **$E_a$**, pour parvenir au sommet. Une fois la bulle légèrement plus grande que $r_c$, son expansion fait décroître l'énergie. L'état favorisé est celui d'une bulle aussi grande que le permet le modèle, de rayon limite $r_b$. La loi cubique ne prédit pas comment la croissance s'arrête au-delà de son domaine de validité.

La barrière à $-2{,}0\ \mathrm{MPa}$ est petite à l'échelle d'un travail mécanique macroscopique, mais énorme à l'échelle d'une fluctuation thermique locale : $k_BT$ n'est que de quelques $10^{-21}\ \mathrm J$ à température ordinaire. **La transition est envisageable avec un germe ou une perturbation suffisante, mais très peu vraisemblable par nucléation homogène purement thermique.**

### I.B — Conductance hydraulique

### Q6
> [!INDICATION]
> Utiliser la conservation locale de la masse avec le champ de vitesse proposé. La symétrie du tube ne suffit pas à elle seule : les deux extrémités n'ont pas la même pression.

#### Solution

La masse volumique étant constante, l'équation de continuité se réduit à $\operatorname{div}\vec v=0$. Les composantes radiale et orthoradiale de la vitesse sont nulles. Dans la divergence cylindrique du formulaire, il ne reste donc que le terme $\partial v/\partial x$, qui doit s'annuler. Ainsi,

$$\boxed{\vec v=v(r)\hat u_x}$$

Cela n'interdit pas une vitesse plus faible près de la paroi que près de l'axe. C'est précisément la variation suivant $r$ qui donnera la contrainte visqueuse.

### Q7
> [!INDICATION]
> Imaginer que la couche extérieure se déplace moins vite que la couche intérieure. Dans quel sens freine-t-elle cette dernière ?

> [!INDICATION]
> Pour justifier le bilan de quantité de mouvement du système fermé, suivre une particule située à un rayon donné, même après qu'elle a quitté sa position initiale.

#### Solution

Si la vitesse décroît vers l'extérieur, la couche qui entoure le cylindre de rayon $r$ tire celui-ci vers l'arrière. La contrainte axiale doit être négative lorsque $v'(r)$ est négative : il faut prendre **$\epsilon=+1$**. L'intégration sur la surface latérale de la tranche donne

$$\vec F_\eta=2\pi r\,\mathrm dx\,\eta_e v'(r)\hat u_x$$

Une particule ne change pas de rayon, puisque son mouvement est axial. Sa vitesse ne change pas non plus lorsqu'elle avance, puisque $v(r)$ est indépendante de $x$ et de $t$. Toutes les particules sélectionnées à l'instant initial conservent donc leur quantité de mouvement.

La force de pression suivant $x$ est $[p(x)-p(x+\mathrm dx)]\pi r^2$. Elle compense la force visqueuse. En divisant par le volume, on trouve

$$\boxed{\frac{\mathrm dp}{\mathrm dx}=\frac{2\eta_e}{r}v'(r)}$$

Le choix de $x$ et celui de $r$ sont indépendants. Le membre de gauche, fonction de $x$ seulement, ne peut égaler celui de droite, fonction de $r$ seulement, que s'ils sont constants. La pente vaut $(p_2-p_1)/(2R)$, d'où

$$\boxed{p(x)=\frac{p_1+p_2}{2}+\frac{p_2-p_1}{2R}x}$$

> [!PIEGE]
> « Stationnaire » ne signifie pas en général « sans accélération ». Ici, c'est l'absence de variation de vitesse **le long d'une trajectoire** qui justifie l'argument sur le système fermé.

### Q8
> [!INDICATION]
> Intégrer l'équation du gradient radial de vitesse. Quelle condition à la paroi fixe la constante d'intégration ?

> [!INDICATION]
> Pour le débit, décomposer le disque en couronnes et non en bandes de même aire.

#### Solution

Le gradient de pression est maintenant connu. L'équation de Q7 devient

$$\frac{\mathrm dv}{\mathrm dr}=\frac{p_2-p_1}{4\eta_e R}r$$

Le profil est quadratique. Par adhérence sur la paroi fixe, $v(a)=0$, donc

$$\boxed{v(r)=\frac{p_1-p_2}{8\eta_e R}(a^2-r^2)}$$

Ce résultat est positif dans le tube et maximal sur l'axe, conformément au sens de la différence de pression. Une couronne de rayon $r$ et de largeur $\mathrm dr$ transporte le débit $v(r)\,2\pi r\,\mathrm dr$. On obtient

$$\begin{aligned}
D_V&=\frac{2\pi(p_1-p_2)}{8\eta_e R}\int_0^a(a^2-r^2)r\,\mathrm dr\\
&=\frac{\pi a^4}{16\eta_e R}(p_1-p_2).
\end{aligned}$$

Le coefficient de proportionnalité est la conductance :

$$\boxed{G_H=\frac{\pi a^4}{16\eta_e R}}$$

> [!METHODE]
> Retenir la dépendance de Poiseuille : la conductance varie comme la quatrième puissance du rayon et comme l'inverse de la longueur. Ici, la longueur est $2R$, non $R$.

### Q9
> [!INDICATION]
> Passer du débit à la moyenne sur la section. Réécrire ensuite le profil à l'aide de cette moyenne avant de prendre sa dérivée à la paroi.

#### Solution

La vitesse moyenne qui donnerait le même débit avec un profil uniforme est

$$\boxed{\bar v=\frac{D_V}{\pi a^2}=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

La vitesse sur l'axe est le double de cette moyenne. Le profil et sa pente à la paroi s'écrivent

$$\begin{aligned}
v(r)&=2\bar v\left(1-\frac{r^2}{a^2}\right),\\
v'(a)&=-\frac{4\bar v}{a}.
\end{aligned}$$

La contrainte exercée par la paroi est $\eta_e v'(a)\hat u_x$. La surface concernée par cette contrainte est la surface latérale $2\pi a\,\mathrm dx$, et non la section $\pi a^2$. Il en résulte

$$\boxed{\mathrm d\vec F=-8\pi\eta_e\bar v\,\mathrm dx\,\hat u_x}$$

Le signe confirme que la paroi retire de la quantité de mouvement axiale au fluide.

### Q10
> [!INDICATION]
> Convertir le rayon en mètres avant de le porter au carré. Pour annoncer un Reynolds, préciser quelle longueur est prise pour sa définition.

#### Solution

Le rayon du canal de sève est $a=2\times10^{-5}\ \mathrm m$. Avec la différence de pression de $10^5\ \mathrm{Pa}$, on obtient

$$\bar v=\frac{(2\times10^{-5})^2\times10^5}{16\times10^{-3}\times0{,}4}\ \mathrm{m\,s^{-1}}$$

$$\boxed{\bar v\simeq6{,}3\times10^{-3}\ \mathrm{m\,s^{-1}}}$$

Le Reynolds en conduite se définit usuellement à partir du diamètre et de la vitesse moyenne :

$$\boxed{\mathrm{Re}_{2a}=\frac{\rho_e\bar v(2a)}{\eta_e}=0{,}25}$$

Avec une convention fondée sur le rayon, on trouverait la moitié. Dans les deux conventions, le résultat est petit : l'écoulement est **laminaire**, ce qui est cohérent avec le modèle utilisé pour le profil.

### I.C — Le cavitron

### Q11
> [!INDICATION]
> Distinguer la distance vectorielle à l'axe de rotation et la vitesse relative dans le canal. Laquelle change de sens entre deux points symétriques ?

#### Solution

Le référentiel est en rotation uniforme de vecteur $\vec\Omega=\omega\hat u_z$, l'origine restant fixe. Si $I$ est le projeté orthogonal de $M$ sur l'axe de rotation, l'accélération d'entraînement de $M$ est centripète. La force d'inertie opposée, **par unité de volume**, est donc

$$\boxed{\vec f_{\mathrm{ie}}=\rho_e\omega^2\overrightarrow{IM}}$$

Sur la ligne centrale de la branche, $\overrightarrow{IM}=x\hat u_x$. En revanche, le produit vectoriel donnant la force de Coriolis utilise la vitesse **relative** $v\hat u_x$ :

$$\boxed{\vec f_{\mathrm{ic}}=-2\rho_e\vec\Omega\wedge(v\hat u_x)=-2\rho_e\omega v\hat u_y}$$

Voici les directions sur la ligne centrale, en vue de dessus, pour une même vitesse relative dirigée de gauche à droite :

```text
                       +y vers le haut
 f_ie ← A ───────── O ───────── B → f_ie       +x →
        ↓                       ↓
       f_ic                    f_ic
```

Les flèches centrifuges s'écartent de l'axe. Les deux flèches de Coriolis sont parallèles et de même sens ; elles sont toutes deux transversales au canal.

### Q12
> [!INDICATION]
> Faire le bilan dans le référentiel de la branche sur une tranche de section complète. Ne retenir que les composantes axiales.

> [!INDICATION]
> Intégrer à partir de l'extrémité où la pression est connue pour le demi-canal étudié.

#### Solution

On utilise ici un modèle de vitesse moyenne $\bar v$, avec la force de paroi de Q9. L'écoulement est supposé uniforme et permanent dans la branche. Sur le volume $\pi a^2\,\mathrm dx$, les forces axiales par unité de volume sont :

- la force de pression $-\mathrm dp/\mathrm dx$ ;
- la force centrifuge $\rho_e\omega^2 x$ ;
- la force de paroi $-8\eta_e\bar v/a^2$.

La force de Coriolis n'intervient pas dans cette projection. La somme est nulle. L'intégration donne un terme centrifuge quadratique et un terme visqueux linéaire :

$$p(x)-p(R)=\int_R^x\left(\rho_e\omega^2 s-\frac{8\eta_e\bar v}{a^2}\right)\mathrm ds$$

Avec $p(R)=p_2$,

$$\boxed{p(x>0)=p_2-\frac{\rho_e\omega^2}{2}(R^2-x^2)-\frac{8\eta_e\bar v}{a^2}(x-R)}$$

> [!METHODE]
> Vérifier séparément les deux effets : sans écoulement la pression croît en s'éloignant de l'axe de rotation ; sans rotation elle décroît dans le sens de l'écoulement.

### Q13
> [!INDICATION]
> Il n'existe pas de cloison en $x=0$. Écrire deux expressions de la même pression centrale ; leur différence et leur somme n'isolent pas la même inconnue.

#### Solution

En abordant le centre par chacun des demi-canaux, on trouve

$$\begin{aligned}
p(0^+)&=p_2-\frac12\rho_e\omega^2R^2+\frac{8\eta_e\bar vR}{a^2},\\
p(0^-)&=p_1-\frac12\rho_e\omega^2R^2-\frac{8\eta_e\bar vR}{a^2}.
\end{aligned}$$

Les deux valeurs coïncident. Par soustraction, le terme centrifuge disparaît ; par addition, c'est le terme de frottement qui disparaît. Les résultats sont

$$\boxed{\bar v=\frac{a^2(p_1-p_2)}{16\eta_e R}}$$

$$\boxed{p(0)=\frac{p_1+p_2}{2}-\frac12\rho_e\omega^2R^2}$$

Les extrémités sont à la même distance de l'axe de rotation. La contribution centrifuge au gradient de pression a donc une intégrale nulle d'une extrémité à l'autre, mais pas d'une extrémité au centre. C'est ce qui permet de modifier la pression centrale **sans modifier la relation débit–différence de pression** :

$$\boxed{G_H=\frac{\pi a^2\bar v}{p_1-p_2}=\frac{\pi a^4}{16\eta_e R}}$$

Cette conclusion concerne un canal de géométrie inchangée, intégralement rempli de liquide.

### Q14
> [!INDICATION]
> Dans un réservoir, la vitesse relative est négligeable. Partir, pour chaque intégration, de la surface où agit l'atmosphère.

#### Solution

Pour l'eau presque au repos dans le référentiel tournant, le gradient de pression équilibre la force centrifuge : $\mathrm dp/\mathrm dx=\rho_e\omega^2 x$. Entre une surface libre d'abscisse $x_i$ et une extrémité d'abscisse $-R$ ou $R$, l'accroissement de pression vaut $\rho_e\omega^2(R^2-x_i^2)/2$.

À gauche $x_1=-L+d$ ; à droite $x_2=L$. Il vient

$$\boxed{p_1=p_0+\frac{\rho_e\omega^2}{2}\big[R^2-(L-d)^2\big]}$$

$$\boxed{p_2=p_0+\frac{\rho_e\omega^2}{2}(R^2-L^2)}$$

La différence ne dépend ni de $p_0$ ni de $R$. Le développement donne

$$p_1-p_2=\rho_e\omega^2Ld\left(1-\frac{d}{2L}\right)$$

À l'ordre dominant en $d/L$,

$$\boxed{p_1-p_2\simeq\rho_e\omega^2Ld}$$

Le signe a un sens physique : à gauche, la surface libre est plus proche de l'axe, donc la pression a davantage augmenté lorsqu'on atteint l'extrémité de la branche.

### Q15
> [!INDICATION]
> À mi-perte, tracer une horizontale sur la figure 3. Bien identifier la grandeur portée en abscisse avant de chercher la différence de pression entre les deux réservoirs.

#### Solution

Pour une perte de $50\,\%$, la conductance est la moitié de sa valeur de référence. L'horizontale $\delta G=0{,}50$ coupe le tracé en un point dont on note l'abscisse $\Delta p_{50}<0$. La définition du paramètre du graphe donne

$$\boxed{\omega_{50}=\sqrt{\frac{|\Delta p_{50}|}{\rho_e L^2}}}$$

En reportant cette valeur dans la **différence motrice** entre réservoirs trouvée en Q14, on obtient

$$\boxed{(p_1-p_2)_{50}\simeq|\Delta p_{50}|\frac dL}$$

Pour utiliser directement la graduation en mégapascals, soit $q$ la valeur numérique positive $|\Delta p_{50}|/(1\ \mathrm{MPa})$. Avec $L=0{,}3\ \mathrm m$ et $d=0{,}01\ \mathrm m$ :

$$\begin{aligned}
\omega_{50}&\simeq1{,}1\times10^2\sqrt q\ \mathrm{rad\,s^{-1}},\\
(p_1-p_2)_{50}&\simeq3{,}3\times10^4 q\ \mathrm{Pa}.
\end{aligned}$$

Le tracé de la figure 3, contrairement à ses graduations, n'apparaît pas dans le texte fourni ; on ne peut pas choisir une valeur de $q$ à partir de ces seules graduations.

La baisse de conductance ne contredit pas Q13. Lorsque des bulles se forment, certains conduits ne fournissent plus de chemin liquide continu. À même différence motrice, les canaux encore actifs délivrent un débit total moindre : on mesure bien une **perte de conductance de la branche**.

## Partie II — Chute d'arbres

Pour l'arbre mort, les réactions du sol sont des forces de contact : il faut distinguer le glissement et le basculement. Pour l'arbre vivant, les racines interviennent par un **moment résistant** mesuré ; le poids est alors négligé conformément à l'énoncé.

### II.A — Chute d'un arbre mort

### Q16
> [!INDICATION]
> Isoler d'abord le bûcheron. Le câble le tire-t-il vers le haut ou le plaque-t-il davantage au sol ?

#### Solution

L'axe $x$ est orienté de l'arête de pivot $O$ vers le bûcheron $B$. En $B$, le câble tire vers $C$, donc vers l'arbre et vers le haut. Le poids agit vers le bas. Pour que le bûcheron reste en équilibre, les composantes de la réaction doivent vérifier

$$\begin{aligned}
T_2-F\cos\alpha&=0,\\
N_2+F\sin\alpha-mg&=0.
\end{aligned}$$

On a donc **$T_2=F\cos\alpha$** et **$N_2=mg-F\sin\alpha$**. Pour $0<\alpha<\pi/2$, la composante tangentielle requise est positive. En augmentant la traction, on augmente $T_2$ tout en diminuant la réaction normale disponible. Le seuil d'adhérence $T_2=fN_2$ donne

$$\boxed{F_{\max}=\frac{fmg}{\cos\alpha+f\sin\alpha}}$$

> [!PIEGE]
> La limite de frottement n'est pas $fmg$ : la composante verticale du câble soulage le bûcheron.

### Q17
> [!INDICATION]
> Passer au bilan de l'arbre en inversant le sens de la force du câble. Comparer les deux réactions normales avant de chercher un second seuil.

#### Solution

Le câble de masse négligeable tire l'arbre vers le bûcheron, donc vers $+x$ et vers le bas. À l'équilibre de translation, la réaction en $O$ a pour composantes

$$\begin{aligned}
T_1&=-F\cos\alpha,\\
N_1&=Mg+F\sin\alpha.
\end{aligned}$$

La composante tangentielle requise est de même module aux deux contacts. En revanche, l'arbre est plus lourd et le câble le plaque davantage au sol, alors qu'il soulève partiellement le bûcheron. Ainsi $N_1>N_2$.

Pour $F\le F_{\max}$, le bûcheron satisfait $|T_2|\le fN_2$, en incluant la limite d'adhérence. Il en découle $|T_1|<fN_1$, même si le bûcheron est **juste** à la limite. **L'arbre ne peut pas glisser en $O$ avant le bûcheron.** Cela n'empêche pas qu'il puisse pivoter.

### Q18
> [!INDICATION]
> Pour un poids vertical, la distance utile à la ligne d'action est-elle la demi-hauteur ou la demi-largeur de l'arbre ?

#### Solution

La base a pour largeur $2a$ et le pivot est l'arête du côté du bûcheron. Le centre de masse de l'arbre homogène est donc initialement en $x_G=-a$, à la hauteur $H/2$. La ligne d'action du poids passe à la distance horizontale $a$ du pivot. Dans le sens positif de rotation, le sommet irait vers le bûcheron ; le poids s'y oppose. Ainsi,

$$\boxed{\Gamma_g=-Mga}$$

On retrouve le signe par le produit vectoriel : le moment suivant $\hat u_y$ d'un poids $-Mg\hat u_z$ vaut $Mg x_G$.

### Q19
> [!INDICATION]
> Au tout début du basculement, où passe la ligne d'action de la réaction du sol ? Quel moment reste à vaincre ?

#### Solution

À l'instant où l'appui se réduit à l'arête de pivot, la réaction passe par $O$. Son moment par rapport à $(O,\hat u_y)$ est nul, quelle que soit la répartition entre ses composantes normale et tangentielle. Le moment total sur l'arbre est donc $\Gamma_B-Mga$.

La limite entre maintien sur la base et basculement est

$$\boxed{\Gamma_{B,\min}=Mga}$$

C'est une valeur seuil. Si le moment moteur la dépasse, le moment total est positif, d'où une accélération dans le sens du basculement.

### Q20
> [!INDICATION]
> En changeant l'angle à longueur de corde donnée, on change à la fois la hauteur d'attache et la composante horizontale de traction. Examiner les deux effets ensemble.

#### Solution

Le triangle $BOC$ est initialement rectangle en $O$. La hauteur du point d'application est $OC=\ell\sin\alpha$. Comme $C$ est à la verticale de $O$, la composante verticale de la force n'a pas de moment ; la composante horizontale vaut $F\cos\alpha$. Par conséquent,

$$\Gamma_B=F\ell\sin\alpha\cos\alpha=\frac{F\ell}{2}\sin(2\alpha)$$

Une corde presque horizontale tire dans une direction avantageuse mais trop bas ; une corde presque verticale tire haut mais presque sans composante horizontale. À $F$ fixé, l'optimum de compromis est **$\pi/4$** sur l'intervalle $[0,\pi/2]$. Si la hauteur est bornée, il faut naturellement vérifier que $\ell\sin\alpha_m\le H$ ; cette vérification sera satisfaite en Q22.

### Q21
> [!INDICATION]
> Cette fois la norme de la traction varie avec l'angle. Substituer le résultat de Q16 avant de chercher un extremum.

> [!INDICATION]
> Une fois le moment écrit comme l'inverse d'une fonction positive, il peut être plus simple de minimiser son dénominateur.

#### Solution

À la limite du glissement, le moment de la question précédente s'écrit

$$\Gamma_B=mg\ell\,\frac{f\sin\alpha\cos\alpha}{\cos\alpha+f\sin\alpha}$$

En divisant le dénominateur et le numérateur de la fraction par $f\sin\alpha\cos\alpha$, on obtient la forme demandée :

$$\boxed{\Gamma_B=\frac{mg\ell}{\phi(\alpha)}}$$

$$\phi(\alpha)=\frac{1}{f\sin\alpha}+\frac{1}{\cos\alpha}$$

Sur l'intervalle ouvert, $\phi$ est positive et tend vers $+\infty$ aux deux bords. Son minimum intérieur annule

$$\phi'(\alpha)=-\frac{\cos\alpha}{f\sin^2\alpha}+\frac{\sin\alpha}{\cos^2\alpha}$$

Après multiplication par un dénominateur positif, le signe de la dérivée est celui de $f\sin^3\alpha-\cos^3\alpha$. La tangente étant strictement croissante, la dérivée s'annule une seule fois et passe du signe moins au signe plus. L'optimum est donc

$$\boxed{\alpha_m=\arctan(f^{-1/3})}$$

Pour $f=1$, cela donne bien $\pi/4$. La coïncidence avec Q20 est particulière à cette valeur de $f$ : le problème d'optimisation a changé.

### Q22
> [!INDICATION]
> Pour obtenir la plus petite longueur nécessaire, combiner l'angle optimal, la traction limite et le moment seuil. Contrôler la géométrie après le calcul.

#### Solution

Avec $f=1$, l'angle optimal est $\pi/4$ et $\sin\alpha_m=\cos\alpha_m=1/\sqrt2$. La force de Q16 devient

$$\boxed{F_{\max}=\frac{mg}{\sqrt2}\simeq7{,}1\times10^2\ \mathrm N}$$

Le moment maximal réalisable avec une corde de longueur $\ell$ vaut alors $mg\ell/(2\sqrt2)$. Pour qu'il atteigne $Mga$, il faut au minimum

$$\boxed{\ell_{\min}=2\sqrt2\,\frac{M}{m}a\simeq14\ \mathrm m}$$

Sans arrondir la longueur dans le calcul intermédiaire, on trouve $OC=\ell_{\min}/\sqrt2=10\ \mathrm m$. Le bûcheron est aussi à $10\ \mathrm m$ du pivot. La hauteur d'attache est la moitié de $H$, donc l'optimum est géométriquement possible. Il suppose toutefois une attache haute et un effort important, à la limite d'adhérence du modèle.

### Q23
> [!INDICATION]
> Ne pas confondre le centre de masse et le milieu de l'arête qui porte le point d'attache. Suivre leur différence d'altitude pendant la rotation.

> [!INDICATION]
> En mouvement quasi-statique, il n'y a pas d'énergie cinétique pour franchir une montée résiduelle du centre de masse.

#### Solution

Appelons $K$ le sommet de l'arête passant par $O$ et $C$. Plaçons $D$ à mi-hauteur de cette arête. Le dessin en coupe montre les deux déplacements à projeter : $OD=H/2$ le long de l'arbre, puis $DG=a$ vers l'intérieur, à angle droit.

```text
z
↑           K
│          ╱
│     G   ╱
│      ╲ ╱
│       D
│      ╱
│     ╱  direction de OC
│    ╱
│ θ ╱
│  ╱
│ ╱
O───────────────→ x
```

La composante verticale du premier déplacement est $(H/2)\cos\theta$. Le deuxième déplacement, horizontal vers la gauche au départ, a désormais une composante **vers le haut** de $a\sin\theta$. En choisissant la cote du sol comme zéro de l'énergie de pesanteur,

$$\boxed{E_p(\theta)=Mg\left(\frac H2\cos\theta+a\sin\theta\right)}$$

La dérivée est positive au départ : sans le câble, l'arbre reviendrait sur sa base. Elle s'annule puis devient négative lorsque le centre de masse passe à la verticale de l'arête. À ce sommet d'énergie,

$$\boxed{\theta_s=\arctan\!\left(\frac{2a}{H}\right)\simeq2{,}9^\circ}$$

Il suffit de dépasser légèrement $\theta_s$ pour pouvoir lâcher le câble et laisser la pesanteur entretenir le basculement. Au sommet exact, avec une vitesse rigoureusement nulle, la position est un équilibre instable.

> [!METHODE]
> Un contrôle de signe relie deux parties du calcul : $-E'_p(0)$ doit redonner le moment du poids trouvé en Q18.

### II.B — Chute d'un arbre vivant sous l'effet du vent

### Q24
> [!INDICATION]
> Estimer une vitesse de rafale en unités SI. Pour distinguer une traînée visqueuse d'une traînée dominée par l'inertie de l'air, choisir la dimension que le vent rencontre transversalement.

#### Solution

Une vitesse de quelques dizaines de mètres par seconde, par exemple $U\sim30\ \mathrm{m\,s^{-1}}$, est un ordre de grandeur de vent violent. Le Reynolds, rapport des échelles des effets inertiels et visqueux dans l'air, doit utiliser la largeur $2a$ du tronc :

$$\mathrm{Re}=\frac{\rho_a U(2a)}{\eta_a}\sim\frac{1\times30\times1}{2\times10^{-5}}\sim1{,}5\times10^6$$

Pour un obstacle de section carrée à ce grand Reynolds, on retient une force de traînée d'échelle inertielle. Le débit massique d'air intercepté par une surface frontale $\mathrm dS$ est d'ordre $\rho_a U\,\mathrm dS$ ; une variation de vitesse d'ordre $U$ conduit à une force d'ordre $\rho_a U^2\,\mathrm dS$. Ici $\mathrm dS=2a\,\mathrm dz$. La convention de coefficient du sujet conduit à

$$\boxed{\mathrm d\vec F_v=2aC_x\rho_a U^2\,\mathrm dz\,\hat u_x}$$

Il n'y a pas à ajouter un facteur $1/2$ devant cette expression : un éventuel facteur de cette nature est inclus dans la définition adoptée pour $C_x$.

### Q25
> [!INDICATION]
> Deux tranches soumises à la même force n'ont pas le même moment si leurs hauteurs sont différentes. Intégrer les moments élémentaires.

#### Solution

Pour un arbre vertical, chaque force est horizontale. À la cote $z$, son bras de levier par rapport à l'axe au sol vaut $z$ et le signe du moment est positif, car $\hat u_z\wedge\hat u_x=\hat u_y$. D'où

$$\begin{aligned}
\Gamma_v&=2aC_x\rho_a U^2\int_0^H z\,\mathrm dz\\
&=aC_x\rho_a H^2U^2.
\end{aligned}$$

**Le moment est proportionnel à $H^2$.** On peut contrôler le résultat en remplaçant cette distribution uniforme de forces par une résultante $2aC_x\rho_a U^2H$ appliquée à mi-hauteur.

### Q26
> [!INDICATION]
> Pour un tronc incliné, prendre comme variable la distance le long du tronc. Examiner séparément la surface présentée au vent et la hauteur de la ligne d'action.

#### Solution

On cherche une proposition de modèle, non une loi aérodynamique exacte pour tout angle. Conservons une traînée horizontale proportionnelle à la surface frontale et négligeons les effets d'extrémité du tronc mince. Une longueur $\mathrm ds$ du tronc inclinée de $\theta$ sur la verticale présente au vent la surface $2a\cos\theta\,\mathrm ds$. Son point d'application à distance $s$ du pivot est à la hauteur $s\cos\theta$.

Le produit du bras de levier et de la force contient donc deux projections :

$$\mathrm d\Gamma_v=2aC_x\rho_a U^2\,s\cos^2\theta\,\mathrm ds$$

En intégrant de $0$ à $H$, on obtient

$$\boxed{n=2}$$

Aux petits angles du reste du problème, $\cos^2\theta$ est voisin de $1$, ce qui motive l'approximation d'un moment moteur constant.

### Q27
> [!INDICATION]
> Distinguer la valeur exacte au repos de la limite à droite. Identifier ensuite deux points remarquables du graphe : le creux, puis le retour à l'axe.

#### Solution

En posant $u=\theta/\theta_c$, le moment est $\Gamma_0(\beta+4u-5u^2)$. La limite quand $u$ tend vers zéro par valeurs positives doit être $\Gamma_0$, donc **$\beta=1$**. On a alors

$$h(u)=\frac{\Gamma_r}{\Gamma_0}=1+4u-5u^2=(1-u)(1+5u)$$

Le zéro positif est $u=1$. Expérimentalement, **$\theta_c$ est l'abscisse où le moment remonte à zéro**, et non l'abscisse de son minimum. La valeur d'une graduation de l'axe horizontal ne suffit pas à déterminer ce point.

Le maximum de $h$ est donné par $4-10u=0$. Puisque $\Gamma_0$ est négatif, c'est bien là que le moment résistant algébrique est **minimal**. Ainsi,

$$\boxed{\frac{\theta_m}{\theta_c}=\frac25}$$

$$\boxed{\frac{\Gamma_m}{\Gamma_0}=\frac95}$$

Pour vérifier le modèle sur la figure, il faut relever le couple $(\theta_m,\Gamma_m)$ au creux des points, $\Gamma_0$ juste à droite de l'origine, et $\theta_c$ en fin de déracinement. Les rapports doivent être compatibles avec $0{,}40$ et $1{,}8$ respectivement, à la précision des mesures. Les carrés expérimentaux ne sont pas restitués dans l'extraction ; une valeur numérique de $\theta_c$ et une conclusion expérimentale de compatibilité ne seraient pas justifiées ici.

### Q28
> [!INDICATION]
> Comparer graphiquement le moment moteur à la **valeur absolue** du moment résistant. De quel côté de chaque intersection le moment total est-il moteur ?

> [!INDICATION]
> À l'origine, examiner le saut séparément. Pour une position penchée, distinguer « être en équilibre si l'on y est placé au repos » et « s'y arrêter en venant de la verticale ».

#### Solution

Traçons mentalement $h(u)=|\Gamma_r|/|\Gamma_0|$ sur $0<u\le1$. La courbe part de la hauteur $1$ à droite de l'origine, monte jusqu'à $9/5$ en $u=2/5$, puis descend jusqu'à $0$ en $u=1$. Superposons la droite horizontale de hauteur $p$. Lorsque la droite est au-dessus de la courbe, le moment $|\Gamma_0|(p-h)$ augmente $\theta$ ; lorsqu'elle est en dessous, il tend à diminuer $\theta$.

**Départ de la verticale.** Pour $p<1$, une petite inclinaison positive rencontre immédiatement un moment résistant de module supérieur au moment moteur. Pour $p=1$, il en est encore ainsi à droite de l'origine, car $h$ commence par croître. La lecture physique du saut comme un seuil donne donc un **blocage stable du côté des angles positifs pour $0\le p\le1$**. Pour $p>1$, l'arbre part dans le sens positif.

Une nuance tient à l'idéalisation du saut. Si l'on exige littéralement $\Gamma_v+\Gamma_r(0)=0$ avec la seule valeur $\Gamma_r(0)=0$, **seul $p=0$ est un équilibre exact en zéro**. Le blocage usuel pour $0<p\le1$ revient à admettre qu'à la verticale la résistance peut s'ajuster entre $\Gamma_0$ et $0$, comme le suggère le segment vertical d'un tracé à résolution finie. Il ne faut pas confondre cette interprétation avec l'égalité ponctuelle des moments.

**Positions penchées.** À une intersection sur la branche montante, un déplacement vers la droite fait passer la courbe au-dessus de la droite, donc donne un moment de retour : l'équilibre est stable. La branche descendante donne le signe opposé.

| Position de l'horizontale | Lecture pour $0<u\le1$ |
|---|---|
| $0<p\le1$ | Une intersection non nulle, sur la descente : instable. |
| $1<p<9/5$ | Deux intersections, d'abord stable, puis instable. |
| $p=9/5$ | La droite touche le sommet. Le moment reste positif de part et d'autre ; l'équilibre n'est pas stable. |
| $p>9/5$ | Aucune intersection et moment constamment moteur. |

Si $p>0$, une fois l'arbre déraciné il n'y a plus de moment résistant pour équilibrer le vent. Dans le cas particulier sans vent, $u=1$ ne rappelle pas une perturbation vers la gauche et les positions $u>1$ sont indifférentes au repos.

Enfin, si l'arbre atteint le premier équilibre **avec une vitesse non nulle**, rien ne l'y arrête. Son inertie peut le porter au-delà du second équilibre malgré la phase de décélération. Pour savoir s'il y parvient, il faut comparer des **travaux**, pas seulement les moments instantanés.

### Q29
> [!INDICATION]
> Intégrer le théorème de l'énergie cinétique entre la verticale et une position intermédiaire. Le moment résistant n'est pas constant pendant cette intégration.

> [!INDICATION]
> Atteindre l'angle de déracinement suppose de pouvoir passer par **tous** les angles précédents. Chercher la valeur la plus défavorable du polynôme sur le trajet.

> [!INDICATION]
> Au seuil exact, examiner si le premier zéro rencontré est simple ou double : la durée nécessaire pour y parvenir peut changer.

#### Solution

Dans le domaine des racines encore actives, l'équation de rotation est $J\ddot\theta=|\Gamma_0|(p-1-4u+5u^2)$. Le travail élémentaire du moment est son produit par $\mathrm d\theta$, avec l'angle en radians. En partant du repos en zéro, le théorème de l'énergie cinétique donne

$$\frac12J\dot\theta^2=|\Gamma_0|\left[(p-1)\theta-2\frac{\theta^2}{\theta_c}+\frac53\frac{\theta^3}{\theta_c^2}\right]$$

C'est la forme $|\Gamma_0|\theta P(u)$, avec

$$\boxed{P(u)=p-1-2u+\frac53u^2}$$

Pour que le trajet soit accessible, il faut $P(u)\ge0$ en tout point de $]0,1]$. Il ne suffit pas de tester $P(1)$ : une zone interdite peut se trouver avant la borne. Complétons le carré :

$$P(u)=p-\frac85+\frac53\left(u-\frac35\right)^2$$

La position la plus défavorable pour le signe de $P$ est donc située **à l'intérieur** du trajet, en $u=3/5$.

- Pour $p<8/5$, l'énergie cinétique calculée à cet angle serait négative. Le trajet complet est impossible.
- Pour $p>8/5$, le moment est moteur au départ et $P$ est strictement positif sur le trajet. L'arbre atteint $\theta_c$ sans point de rebroussement.
- Pour $p=8/5$, l'énergie cinétique s'annule quadratiquement à l'approche de $u=3/5$. À proximité, $\dot u$ est proportionnelle à $3/5-u$ sur la branche suivie : l'intégrale du temps diverge. L'arbre approche la position critique mais ne la franchit pas en temps fini.

Ainsi **$p_c=8/5$ est le seuil**, au sens de borne inférieure des valeurs assurant le déracinement. Il est plus bas que $9/5$, seuil de disparition des équilibres : l'énergie cinétique acquise au début du mouvement explique cet écart.

Le paramètre $p$ varie comme $U^2$ d'après Q25. En identifiant le $C$ donné en fin de question à $C_x$, on trouve

$$\boxed{U_c=\sqrt{\frac{p_c|\Gamma_0|}{aC_x\rho_a H^2}}}$$

Le produit $aC_x\rho_a H^2$ vaut $1{,}0\times10^2\ \mathrm{kg}$. La conversion de l'échelle verticale de la figure 5 donne donc

$$\boxed{U_c=4{,}0\sqrt{\frac{|\Gamma_0|}{10^3\ \mathrm{N\,m}}}\ \mathrm{m\,s^{-1}}}$$

C'est le module de l'ordonnée **juste après le saut** qu'il faudrait lire, pas le module du minimum. Cette donnée expérimentale manque dans l'extrait.

### Q30
> [!INDICATION]
> Factoriser le polynôme pour la valeur imposée de $p$. Parmi les régions autorisées par son signe, retenir celle qui communique avec l'état initial.

#### Solution

La substitution $p=4/3$ donne

$$P(u)=\frac13(5u^2-6u+1)=\frac13(1-u)(1-5u)$$

En zéro, le facteur $\theta$ de l'expression de l'énergie cinétique assure bien le départ au repos. Le moment juste à droite de zéro est positif. L'arbre se met en mouvement et peut poursuivre tant que $P$ ne devient pas négatif. Il atteint d'abord $u=1/5$, où sa vitesse s'annule. Le moment y est dirigé vers les angles décroissants car $h(1/5)=8/5>4/3$. C'est donc un point de retournement.

La seconde racine $u=1$ ne représente pas une position atteinte : il faudrait traverser l'intervalle interdit $]1/5,1[$. Dans le modèle conservatif le mouvement se répète entre les deux bornes

$$\boxed{\theta_{\min}=0}$$

$$\boxed{\theta_{\max}=\frac{\theta_c}{5}}$$

Dans la réalité, la déformation des racines, les déplacements de terre et les frottements dissipent de l'énergie : l'amplitude décroît au cours des oscillations. Si l'amortissement ne change pas la loi statique de résistance, l'arbre s'arrête au premier équilibre, celui de la branche montante. La petite racine de $1+4u-5u^2=4/3$ donne alors

$$\theta_\infty=\frac{2-\sqrt{7/3}}5\,\theta_c$$

> [!PIEGE]
> Un point de retournement annule la **vitesse**, un équilibre annule le **moment total**. L'angle maximal du premier mouvement n'est pas la position où l'arbre amorti finit au repos.

## Bilan

Trois comparaisons résument les méthodes de l'épreuve :

- **Surface contre volume.** Pour une bulle, le coût en $r^2$ domine au départ, puis le gain en $r^3$ prend le dessus. Un état final favorable peut rester inaccessible aux petites perturbations.
- **Pression locale contre différence motrice.** Une contribution centrifuge peut être importante au centre du canal mais de bilan nul entre ses deux extrémités. Le bon contrôle consiste à intégrer le gradient entre les points effectivement comparés.
- **Moment contre travail du moment.** Le signe du moment donne le sens de l'accélération et la stabilité d'un équilibre. Son intégrale, avec les conditions initiales, donne les angles accessibles. Cette dernière distinction explique à la fois le déracinement possible en présence d'un équilibre stable et l'inaccessibilité de la seconde racine de Q30.
