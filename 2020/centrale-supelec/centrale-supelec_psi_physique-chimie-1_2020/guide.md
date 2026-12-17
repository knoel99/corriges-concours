# Centrale-Supélec PSI — Physique-chimie 1 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment « rendre » de l’électricité si elle a servi à chauffer un solide ? Il faut suivre **deux** réservoirs et **deux** formes de transfert : le travail aux arbres des turbomachines et la chaleur dans les régénérateurs. Au déstockage, c’est la différence de température entretenue par la charge qui permet de produire à nouveau du travail.

- **Partie I, Q1 à Q26.** Le modèle à deux thermostats fixe une limite de Carnot. Le modèle de Brayton la remplace par un calcul de variations d’enthalpie. La difficulté principale est d’identifier les entrées et sorties après inversion du sens de circulation : le déstockage réel n’est pas le stockage lu à l’envers.
- **Partie II, Q27 à Q44.** On passe de la maille cristalline au lit de grains, puis à une mesure de conductivité. Les notions utiles sont la porosité, le flux conducto-convectif, la loi de Fourier, les résistances thermiques et la diffusion en géométrie cylindrique.

**Organisation possible des 4 heures, calculatrice autorisée.** Réserver un peu plus de la moitié du temps aux cycles et garder du temps pour le fil chaud : les Q38 à Q41 forment un enchaînement classique indépendant des calculs de turbomachines. Les Q14, Q27-Q28 et Q35-Q37 sont aussi accessibles isolément. Pour les lectures de courbes, distinguer ce que donnent les axes, ce qu’il faut lire sur un tracé et ce qui peut être recalculé. Cette distinction importe ici car plusieurs tracés ne sont pas visibles dans le texte extrait.

## Partie I — Analyse thermodynamique du procédé SEPT

Le système est le gaz. On compte positivement un échange **vers le gaz**, même lorsque les échanges changent de signe d’une phase à l’autre.

## I.A — Schématisation simplifiée du procédé

### Q1
> [!INDICATION]
> Identifier ce que paie l’utilisateur de la pompe et ce qu’il cherche à livrer à la source chaude.

> [!INDICATION]
> Écrire les deux bilans sur un cycle du fluide. Dans le bilan d’entropie, diviser chaque chaleur par la température du thermostat correspondant.

#### Solution

La pompe reçoit le travail $W>0$. Elle prélève la chaleur $Q_B>0$ à la source froide et cède la chaleur $-Q_H>0$ à la source chaude. Son coefficient de performance en chauffage est donc $(-Q_H)/W$.

Après un tour, ni l’énergie interne ni l’entropie du fluide n’ont varié :
$$
\begin{aligned}
W&=(-Q_H)-Q_B,\\
0&=\frac{Q_H}{T_H}+\frac{Q_B}{T_B}+S_{\mathrm{créée}}.
\end{aligned}
$$
La positivité de $S_{\mathrm{créée}}$ impose $Q_B\leq (-Q_H)T_B/T_H$. La première ligne donne alors le travail minimal à engager pour livrer une chaleur donnée. On trouve
$$\boxed{\mathrm{COP}_{\mathrm{ch}}\leq\frac{1}{1-T_B/T_H}=\frac{T_H}{T_H-T_B}}$$
La borne est atteinte si aucune entropie n’est créée, ni dans le fluide ni dans ses liaisons avec les sources : cycle réversible, sans frottement et sans transfert de chaleur sous une différence finie de température.

> [!PIEGE]
> Le numérateur est la chaleur livrée à chaud, non la chaleur prise à froid. Le COP peut dépasser un : toute la chaleur livrée n’a pas été produite à partir du travail.

### Q2
> [!INDICATION]
> Changer la définition de l’effet utile, mais garder les chaleurs algébriques du bilan de Q1.

#### Solution

Le moteur prélève $Q_H>0$ à la source chaude et fournit le travail $-W>0$. La chaleur $Q_B$ est cette fois négative. Le premier principe donne $-W=Q_H+Q_B$ ; le second impose que le module de la chaleur rejetée à froid soit au moins $Q_H T_B/T_H$. Ainsi
$$\boxed{\eta_{\mathrm m}=\frac{-W}{Q_H}\leq 1-\frac{T_B}{T_H}}$$
Le rendement maximal, dit de Carnot, s’obtient dans le cas réversible. Même dans ce cas, il est inférieur à un : il faut rejeter à froid l’entropie reçue à chaud.

### Q3
> [!INDICATION]
> Suivre une même quantité de chaleur : elle est le produit utile de la première machine puis l’apport à la seconde.

#### Solution

Notons $E$ le travail de charge. La pompe de Carnot dépose à chaud $E\,\mathrm{COP}_{\mathrm{ch,Carnot}}$. Si cette chaleur est intégralement reprise par le moteur de Carnot avec les mêmes thermostats, le travail restitué est
$$W_{\mathrm{rendu}}=\eta_{\mathrm{m,Carnot}}\,\mathrm{COP}_{\mathrm{ch,Carnot}}\,E.$$
Or les deux facteurs de performance de Q1-Q2 sont inverses l’un de l’autre. **On récupère $E$**, en remettant les réserves dans leur état initial. Il faut à la fois la réversibilité des machines et la conservation de l’énergie stockée entre les deux phases.

### Q4
> [!INDICATION]
> Placer deux températures et deux entropies sur les axes. Pour orienter une branche, se demander si le gaz reçoit ou cède de la chaleur à la température haute.

#### Solution

Le transfert élémentaire réversible est $\delta q=T\,\mathrm ds$. Une isotherme avec apport de chaleur est donc dirigée vers la droite. Les deux branches sans transfert de chaleur sont des verticales puisque l’entropie y est constante.

```text
  T ↑        Pompe à chaleur             T ↑         Moteur
  TH       B ←──────── C                 TH       B ────────→ C
           ↓           ↑                          ↑           ↓
  TB       A ────────→ D                 TB       A ←──────── D
           └────────────→ s                       └────────────→ s
```

Dans le **moteur**, $B\to C$ représente la chaleur reçue à chaud, $D\to A$ la chaleur cédée à froid. La pompe parcourt le même rectangle en sens contraire si elle inverse exactement ce cycle. L’aire du rectangle vaut $(T_H-T_B)(s_C-s_B)$ : c’est le module du travail massique pour l’un comme pour l’autre.

## I.B — Étude de la phase de stockage

Les régénérateurs ne sont plus des thermostats uniformes. Le gaz y change de température **à pression constante**. Les seules branches adiabatiques sont celles où le gaz échange du travail avec un arbre.

### Q5
> [!INDICATION]
> Partir de la sortie de l’enceinte B sur la figure 1. Identifier d’abord les deux machines, puis fermer le cycle par les deux isobares.

#### Solution

Construire deux verticales dans le diagramme $(s,T)$. Sur celle de droite, placer $2n$ et, au-dessus, $1\,\mathrm{is}$. Sur celle de gauche, placer $3\,\mathrm{is}$ et, au-dessus, $0n$. Le schéma des connexions est :

```text
 verticale de gauche                          verticale de droite
          0n  ←──── enceinte H, PH ──────────  1is
          ↓ turbine                            ↑ compresseur
          3is ───── enceinte B, PB ─────────→  2n
```

Pour en faire le **tracé en température-entropie**, faire monter les deux isobares de gauche à droite : $2n$ est plus chaud que $3\,\mathrm{is}$, et $1\,\mathrm{is}$ plus chaud que $0n$. Ce sont des courbes, non les horizontales du schéma de connexions : à $P$ fixé, $\mathrm dT/\mathrm ds=T/c_p$. La courbe $P_H$ passe au-dessus de la courbe $P_B$. On obtient successivement **compression, refroidissement, détente, réchauffement**.

> [!PIEGE]
> « Cycle isentropique » désigne ici le cycle à *turbomachines* isentropiques. L’entropie du gaz change dans chaque enceinte.

### Q6
> [!INDICATION]
> Comparer les deux sorties à même pression, depuis la même entrée. Que dit le second principe dans une machine isolée thermiquement ?

#### Solution

Pour le compresseur réel, le bilan d’entropie adiabatique donne $s_1-s_{2n}\geq 0$. Pour le compresseur idéal, $s_{1\,\mathrm{is}}=s_{2n}$. À pression $P_H$, l’entropie massique du gaz parfait augmente avec la température :
$$s_1-s_{1\,\mathrm{is}}=c_p\ln\left(\frac{T_1}{T_{1\,\mathrm{is}}}\right).$$
On obtient **$T_1>T_{1\,\mathrm{is}}$ en présence de dissipation**, et égalité dans le cas idéal. Il faut en effet fournir plus de travail réel pour atteindre la même pression.

### Q7
> [!INDICATION]
> Choisir un volume de contrôle autour d’une seule turbomachine. Quelle fonction d’état tient compte du travail de poussée à l’entrée et à la sortie ?

#### Solution

Le premier principe pour un écoulement permanent relie l’accroissement d’enthalpie, d’énergie cinétique et d’énergie potentielle au travail utile et à la chaleur reçus. On néglige ici les deux dernières variations d’énergie mécanique de la veine fluide ; il n’y a pas d’échange thermique. Il reste $w=h_s-h_e$.

L’état d’entrée et la pression de sortie sont les mêmes pour la comparaison réel/idéal. Au compresseur on rapporte le coût idéal au coût réel :
$$\boxed{\eta_{cs}=\frac{h_{sc\,\mathrm{is}}-h_{ec}}{h_{sc}-h_{ec}}}$$
À la turbine on rapporte la production réelle à la production idéale :
$$\boxed{\eta_{ts}=\frac{h_{et}-h_{st}}{h_{et}-h_{st\,\mathrm{is}}}}$$

> [!METHODE]
> Si l’on hésite sur le sens du quotient, vérifier que le rendement est inférieur à un : le compresseur réel coûte davantage et la turbine réelle rapporte moins.

### Q8
> [!INDICATION]
> Calculer les sorties *idéales* avec la loi de Laplace avant de faire intervenir un rendement.

> [!INDICATION]
> Pour un gaz parfait à $c_p$ constant, remplacer chaque variation d’enthalpie de Q7 par une variation de température.

#### Solution

La loi de Laplace conserve $TP^{1/\gamma-1}$ sur une adiabatique réversible. La compression idéale multiplie donc $T_{2n}$ par $\Psi$, la détente idéale divise $T_{0n}$ par $\Psi$.

- Au compresseur, la hausse idéale est $(\Psi-1)T_{2n}$. La hausse réelle est la hausse idéale **divisée** par $\eta_{cs}$.
- À la turbine, la chute idéale est $(1-1/\Psi)T_{0n}$. La chute réelle est la chute idéale **multipliée** par $\eta_{ts}$.

On retrouve les températures de sortie en ajoutant la hausse ou en retranchant la chute :
$$\boxed{T_1=T_{2n}\left(1+\frac{\Psi-1}{\eta_{cs}}\right)}$$
$$\boxed{T_3=T_{0n}\left(1-\eta_{ts}\frac{\Psi-1}{\Psi}\right)}$$
Ces deux facteurs de température resserviront au déstockage en changeant les machines et les entrées.

### Q9
> [!INDICATION]
> Se placer sur l’arbre commun : est-ce au moteur électrique de fournir la totalité de la puissance du compresseur ?

#### Solution

Pour chaque kilogramme circulant, le compresseur communique $c_p(T_1-T_{2n})$ au gaz. La turbine récupère sur le gaz $c_p(T_{0n}-T_3)$ et le transmet à l’arbre. Le travail à apporter de l’extérieur est la différence entre ces deux **modules**, soit la somme des deux travaux **algébriques** reçus :
$$\boxed{e_s=c_p\big[(T_1-T_{2n})+(T_3-T_{0n})\big]}$$
Ce n’est pas une accumulation d’énergie interne dans le gaz : après un tour, le gaz a retrouvé son état de départ. Ce sont les enceintes qui stockent l’énergie.

### Q10
> [!INDICATION]
> Substituer directement les deux écarts de température de Q8, en conservant le signe du travail de la turbine.

#### Solution

Par unité de capacité thermique massique, le travail de compression est $(\Psi-1)T_{2n}/\eta_{cs}$. Celui de détente est $-(\Psi-1)\eta_{ts}T_{0n}/\Psi$. On peut sortir le facteur commun :
$$\boxed{e_s=c_p(\Psi-1)\left(\frac{T_{2n}}{\eta_{cs}}-\frac{\eta_{ts}T_{0n}}{\Psi}\right)}$$
À pressions égales, $\Psi=1$ et les deux machines n’échangent plus de travail, comme le prévoit l’expression.

### Q11
> [!INDICATION]
> Le $R$ fourni est molaire, tandis que $e_s$ est massique. Combiner la relation de Mayer avec la définition de $\gamma$.

#### Solution

Avec $M=40{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$, on a $c_p-c_v=R/M$. En posant $c_v=c_p/\gamma$ :
$$c_p=\frac{\gamma}{\gamma-1}\frac{R}{M}\simeq 5{,}18\times10^2\ \mathrm{J\,kg^{-1}\,K^{-1}}.$$
Le calcul du facteur de température de Q10 donne
$$\frac{e_s}{c_p}=0{,}55\left(\frac{773}{0{,}96}-\frac{0{,}96\times293}{1{,}55}\right)\ \mathrm K\simeq343\ \mathrm K.$$
Il faut donc **environ $178\ \mathrm{kJ}$ de travail net par kilogramme d’argon**.

> [!PIEGE]
> Employer le jeu de paramètres indiqué en Q11. Il conduirait par Q8 à environ $1\,216\ \mathrm K$ et $193\ \mathrm K$ aux sorties des machines, et ne reproduit pas exactement les deux températures nominales annoncées au début de I.B.

## I.C — Positionnement du procédé SEPT par rapport aux autres modes de stockage

### Q12
> [!INDICATION]
> Lire séparément les deux axes logarithmiques. Deux technologies de même puissance peuvent avoir des durées de fonctionnement très différentes.

#### Solution

L’abscisse indique l’énergie disponible en wattheures, non le débit d’énergie ; l’ordonnée indique la puissance en watts. Vers la droite de la figure 4, le SEPT associe une énergie de l’échelle du GWh ou plus à une puissance de l’échelle des dizaines de MW. C’est **un stockage de réseau de grande capacité**.

Le CAES occupe un domaine voisin. L’hydraulique gravitaire est également un stockage de masse, avec accès à de très fortes puissances. En comparaison, les batteries indiquées ont une énergie et une puissance moindres. Le SMES illustre surtout la puissance disponible pour une petite réserve ; l’hydrogène apparaît à plus faible puissance que le SEPT. Il s’agit des technologies **telles que placées sur ce diagramme**, non de limites physiques universelles.

> [!METHODE]
> Le quotient « capacité en Wh / puissance en W » est une durée en heures. C’est un moyen de distinguer une réserve destinée à passer une pointe brève d’une réserve destinée à décaler la production dans le temps.

### Q13
> [!INDICATION]
> Relier une grandeur extensive par seconde à une grandeur par kilogramme. Préciser quelle puissance du diagramme on choisit comme échelle.

#### Solution

Chaque kilogramme d’argon qui passe dans la paire de machines nécessite le travail net $e_s$. En multipliant par la masse qui passe par seconde, on obtient $P_s=\dot m e_s$. Pour fixer les idées, à $10^8\ \mathrm W$ de charge :
$$\dot m\simeq \frac{10^8}{1{,}78\times10^5}\ \mathrm{kg\,s^{-1}}\simeq 5{,}6\times10^2\ \mathrm{kg\,s^{-1}}.$$
À $10^7\ \mathrm W$, le débit serait dix fois moindre. **Un ordre de grandeur de quelques $10^2\ \mathrm{kg\,s^{-1}}$** est adapté à une installation de quelques dizaines de MW. Les contours exacts du domaine SEPT ne sont pas nécessaires à cette estimation.

### Q14
> [!INDICATION]
> Décomposer le volume total en une partie occupée par les grains et une partie accessible au gaz.

#### Solution

La fraction accessible est la porosité ; elle représente ici $0{,}40\times20\,000=8\,000\ \mathrm{m^3}$. Avec la masse volumique imposée :
$$\boxed{m_{\mathrm{Ar}}=\rho_{\mathrm{Ar}}\varepsilon V_e=14\,400\ \mathrm{kg}}$$
Cela représente environ quatorze tonnes d’argon. Il ne faut pas multiplier à nouveau par deux : $V_e$ est le volume cumulé des deux enceintes. Cette masse est un **inventaire** ; le débit de Q13 peut la faire circuler plusieurs fois.

### Q15
> [!INDICATION]
> Pour la batterie, convertir les ampères-heures en énergie en faisant intervenir la tension. Pour le SEPT, identifier la masse qui domine le dénominateur.

> [!INDICATION]
> Si la capacité du prototype n’est pas spécifiée exactement, laisser un facteur proportionnel à la capacité choisie, puis l’évaluer à l’échelle du diagramme.

#### Solution

Sous tension constante, l’énergie électrique est le produit de la tension par la charge. La batterie de $50\ \mathrm{Ah}$ sous $12\ \mathrm V$ contient donc $600\ \mathrm{Wh}$ pour $10\ \mathrm{kg}$. En utilisant $1\ \mathrm{Wh}=3\,600\ \mathrm J$ :
$$e_{\mathrm{batt}}=60\ \mathrm{Wh\,kg^{-1}}=216\ \mathrm{kJ\,kg^{-1}}.$$

Dans les régénérateurs, la porosité agit maintenant par son **complément** :
$$m_s=(1-\varepsilon)\rho_s V_e=0{,}60\times 2{,}5\times10^3\times20\,000\ \mathrm{kg}=3{,}0\times10^7\ \mathrm{kg}.$$
La masse d’argon de Q14 ne change pas l’ordre de grandeur. Si l’on associe au prototype une capacité de l’ordre du GWh (la figure 10 est graduée en centaines de MWh), le calcul donne
$$\boxed{\frac{E}{m_s+m_{\mathrm{Ar}}}\simeq 33\,\frac{E}{1\ \mathrm{GWh}}\ \mathrm{Wh\,kg^{-1}}}$$
Pour $1\ \mathrm{GWh}$, la valeur est inférieure à celle de la batterie mais du même ordre. À masse inchangée, prendre une capacité de $10\ \mathrm{GWh}$ donnerait environ $330\ \mathrm{Wh\,kg^{-1}}$. Un classement plus précis exigerait une capacité et une masse totale se rapportant à **la même installation**, enveloppes et équipements compris.

> [!PIEGE]
> $e_s$ en Q11 est un travail **par kilogramme de gaz circulé**. Ce n’est pas l’énergie que peut accumuler l’installation par kilogramme de matériau à construire.

## I.D — Étude de la phase de déstockage

Le gaz entre toujours à $T_1$ dans la machine chaude en déstockage, mais cette machine est maintenant une turbine. La machine froide, alimentée à $T_3$, est maintenant un compresseur.

### Q16
> [!INDICATION]
> Faire deux chaînes distinctes : une détente suivie d’une compression à l’extrémité froide, une compression suivie d’une détente à l’extrémité chaude.

#### Solution

Pour le moment, on conserve le même rapport $\Psi$. À l’extrémité froide, Q8 a fourni $T_3$ après détente à partir de $T_{0n}$. La compression de déstockage multiplie cette température par $1+(\Psi-1)/\eta_{cd}$. D’où
$$\boxed{T_{0d}=T_{0n}\left(1+\frac{\Psi-1}{\eta_{cd}}\right)\left(1+\frac{\eta_{ts}(1-\Psi)}{\Psi}\right)}$$
À l’extrémité chaude, partir de $T_{2n}$, comprimer en stockage jusqu’à $T_1$, puis appliquer à $T_1$ le facteur de détente avec le rendement $\eta_{td}$ :
$$\boxed{T_{2d}=T_{2n}\left(1+\frac{\Psi-1}{\eta_{cs}}\right)\left(1+\frac{\eta_{td}(1-\Psi)}{\Psi}\right)}$$
Les indices du produit ne sont donc pas tous des indices de déstockage : l’une des deux opérations appartient à la charge.

### Q17
> [!INDICATION]
> Éviter de développer les produits. Minorer séparément les facteurs de compression et de détente par leurs valeurs réversibles.

#### Solution

Puisque $0<\eta_c\leq1$, la hausse de température réelle est au moins la hausse idéale :
$$1+\frac{\Psi-1}{\eta_c}\geq\Psi.$$
Puisque $0<\eta_t\leq1$, la chute de température réelle ne dépasse pas la chute idéale :
$$1-\eta_t(1-1/\Psi)\geq \frac{1}{\Psi}.$$
Les deux facteurs sont positifs. Leur produit vaut donc au moins $\Psi/\Psi=1$, quelle que soit la paire de rendements de Q16. **On a $T_{0d}\geq T_{0n}$ et $T_{2d}\geq T_{2n}$.** Ni la compression réelle ni la détente réelle n’est capable de compenser l’irréversibilité de l’autre opération à rapport de pression inchangé.

### Q18
> [!INDICATION]
> Examiner séparément les cas d’égalité dans les deux minorations. Écarter le cas où il n’y a pas de différence de pression.

#### Solution

Pour $\Psi>1$, chaque minoration ne devient une égalité que si le rendement associé vaut un. Pour retrouver $T_{0n}$, il faut donc une turbine de stockage et un compresseur de déstockage idéaux. Pour retrouver $T_{2n}$, il faut en plus un compresseur de stockage et une turbine de déstockage idéaux. **Les quatre rendements doivent être égaux à un.**

Les dissipations visqueuses, par exemple, empêchent ces égalités exactes dans des machines parcourues par un débit réel. Mathématiquement, $\Psi=1$ supprime aussi les écarts ; physiquement, il supprime le cycle utile.

### Q19
> [!INDICATION]
> Suivre le gaz à la sortie de chaque turbomachine. Où retirer l’excès de chaleur pour qu’il ne soit pas transmis au lit de grains suivant ?

#### Solution

On peut disposer un échangeur de refroidissement **avant l’entrée dans chaque enceinte**, du côté où le gaz arrive trop chaud en déstockage. Avant H, il faut passer de $T_{0d}$ à $T_{0n}$ ; avant B, de $T_{2d}$ à $T_{2n}$. Un fluide auxiliaire à plus basse température reçoit l’énergie évacuée et la cède à l’extérieur ou à un usage de chaleur.

Par exemple, le refroidisseur avant H doit retirer la puissance $\dot m c_p(T_{0d}-T_{0n})$. Un simple échange entre les deux courants, sans évacuation externe, ne suffirait pas à supprimer **deux** excédents. Annuler l’un des deux écarts par le choix des machines évite un des refroidisseurs.

### Q20
> [!INDICATION]
> Tester d’abord la consigne imposée avec l’ancien rapport de pression : sous quelles conditions l’inégalité de Q17 est-elle stricte du côté chaud ?

#### Solution

Si $\Psi_d=\Psi$, l’argon sort de la turbine chaude à une température strictement supérieure à $T_{2n}$ dès que $\eta_{cs}<1$ ou $\eta_{td}<1$. Fixons l’entrée $T_1$ de cette turbine. Pour diminuer sa température de sortie, il faut accroître la chute d’enthalpie idéale, donc augmenter la détente.

**Le rapport de pression requis au déstockage n’est pas celui du stockage.** Avec des machines dimensionnées pour un rapport nominal donné, ce sont deux paires différentes qu’il faut prévoir. Le raisonnement porte sur les points de fonctionnement exigés, non sur une impossibilité générale de modifier le réglage d’une turbomachine.

### Q21
> [!INDICATION]
> Écrire d’une part $T_{2n}/T_1$ à partir du compresseur de charge, d’autre part $T_{2d}/T_1$ à partir de la turbine de décharge.

> [!INDICATION]
> Égaliser ces quotients et isoler d’abord l’inverse du rapport recherché.

#### Solution

Écrivons $k=\Psi-1$. La charge fixe $T_{2n}/T_1=\eta_{cs}/(\eta_{cs}+k)$. En décharge, la température relative de sortie de la turbine est $T_{2d}/T_1=1-\eta_{td}(1-1/\Psi_d)$. La consigne donne donc
$$\eta_{td}(1-1/\Psi_d)=\frac{k}{\eta_{cs}+k}.$$
On en tire
$$\boxed{\Psi_d=\frac{\eta_{td}(\eta_{cs}+k)}{\eta_{td}(\eta_{cs}+k)-k}}$$
Si $\eta_{cs}=\eta_{td}=1$, le numérateur vaut $1+k$ et le dénominateur vaut un : on retrouve bien $\Psi$. La solution finie suppose $\eta_{td}(\eta_{cs}+k)>k$ : une turbine trop dissipative ne pourrait pas fournir la chute demandée, même en augmentant fortement le rapport de pression.

### Q22
> [!INDICATION]
> Comparer le dénominateur $\eta_{td}(\eta_{cs}+k)$ à sa valeur idéale, puis revenir au rapport des pressions et non seulement au rapport des températures idéales.

#### Solution

La quantité $1-1/\Psi_d$ égale $k/[\eta_{td}(\eta_{cs}+k)]$. Le dénominateur étant au plus $1+k$, on obtient
$$1-\frac{1}{\Psi_d}\geq\frac{k}{1+k}=1-\frac{1}{\Psi}.$$
La fonction $x\mapsto 1-1/x$ étant croissante, $\Psi_d\geq\Psi$. Or la définition de $\Psi$ implique
$$\frac{P_H}{P_B}=\Psi^{\gamma/(\gamma-1)}.$$
L’exposant étant positif, **la paire de déstockage doit travailler à un rapport haute pression / basse pression plus grand** lorsque les machines chaudes ne sont pas idéales. Cela ne fixe pas séparément les deux pressions.

### Q23
> [!INDICATION]
> Même convention qu’en Q9 : le compresseur fait un travail positif sur le gaz. Identifier ses nouvelles températures d’entrée et de sortie.

#### Solution

Le compresseur va de $T_3$ à $T_{0d}$, la turbine de $T_1$ à $T_{2d}$. En conservant la convention du travail reçu par le gaz :
$$e_d=c_p(T_{0d}-T_3)+c_p(T_{2d}-T_1).$$
Le premier écart est $(\Psi_d-1)T_3/\eta_{cd}$. Le second est $-(\Psi_d-1)\eta_{td}T_1/\Psi_d$. D’où
$$\boxed{e_d=c_p(\Psi_d-1)\left(\frac{T_3}{\eta_{cd}}-\frac{\eta_{td}T_1}{\Psi_d}\right)}$$
Les températures d’entrée se déduisent de Q8 : cette expression et Q21 ne demandent donc aucune température inconnue une fois le stockage spécifié. En fonctionnement moteur, la turbine chaude produit plus que ne consomme le compresseur froid ; c’est **$-e_d$** qui compte comme production positive.

> [!METHODE]
> Additionner les travaux des deux modes. Les termes en $T_1$ et $T_3$ s’annulent. Si $T_{2d}=T_{2n}$, il reste $e_s+e_d=c_p(T_{0d}-T_{0n})$ : on retrouve exactement l’excès de chaleur à retirer du côté froid de la machine.

### Q24
> [!INDICATION]
> Sur un graphe lisible, tracer l’horizontale du rendement cible et la verticale de la température maximale. On peut aussi recalculer leurs intersections avec les lois précédentes.

> [!INDICATION]
> Avec la consigne chaude satisfaite, la compression chaude de charge et la détente chaude de décharge ont des écarts de température égaux en module. Seuls les deux travaux du côté froid restent différents.

#### Solution

Pour appliquer le modèle de la figure 7, il faut prendre $T_{0n}=300\ \mathrm K$, $\Psi=1{,}55$ et **un même rendement $\eta$ pour les quatre machines**. Définissons trois écarts de température positifs, avec $k=\Psi-1$ :
$$
\begin{aligned}
X&=T_1-T_{2n}=\frac{k}{\eta+k}\,T_1,\\
Y&=T_{0n}-T_3=\frac{\eta k}{\Psi}\,T_{0n},\\
Z&=T_{0d}-T_3=\frac{\Psi_d-1}{\eta}(T_{0n}-Y).
\end{aligned}
$$
En charge il faut payer $c_p(X-Y)$ ; en décharge on récupère $c_p(X-Z)$. Sur la plage où le travail net de charge est positif,
$$\Gamma\geq 0{,}90\quad\Longleftrightarrow\quad X\geq 10Z-9Y.$$
Pour une valeur donnée de $\eta$, $Y$ et $Z$ sont connus sans connaître $T_1$ : calculer $\Psi_d$ par Q21, puis $Z$. La température seuil **en kelvins** est donc $(\eta+k)(10Z-9Y)/k$.

| $\eta$ commun | Seuil calculé de $T_1$ | Compatible avec le plafond ? |
|---|---:|---|
| $0{,}94$ | environ $1\,013\,^\circ\mathrm C$ | Non, de peu |
| $0{,}96$ | environ $660\,^\circ\mathrm C$ | Oui, de ce seuil à $1\,000\,^\circ\mathrm C$ |
| $0{,}98$ | environ $333\,^\circ\mathrm C$ | Oui, sur une plage plus large |

En fixant plutôt $T_1=1\,273\ \mathrm K$ et en résolvant l’égalité en $\eta$, on obtient **environ $0{,}941$**. À la précision d’un graphe, il faut donc de l’ordre de $94\,\%$ de rendement isentropique au moins, et une température d’autant plus proche du plafond que l’on est près du seuil. Pour garantir les $90\,\%$ dans la série de valeurs discrètes dessinées, on passe de $0{,}94$ à $0{,}96$.

### Q25
> [!INDICATION]
> Comparer deux couples $(\eta,T_1)$ qui donnent le même rendement global plutôt que deux points quelconques du diagramme.

#### Solution

À $\eta$ fixé, la perte $c_p(Z-Y)$ sur l’aller-retour est indépendante de la température chaude dans ce modèle. En revanche le travail net engagé $c_p(X-Y)$ augmente avec $T_1$. Ainsi
$$\Gamma=1-\frac{Z-Y}{X-Y}$$
augmente avec $T_1$ pour des machines non idéales. Mais une température plus élevée est une contrainte de tenue en service pour la machine chaude. Pour la même cible de $90\,\%$, la Q24 donne par exemple environ $660\,^\circ\mathrm C$ à $\eta=0{,}96$, contre $333\,^\circ\mathrm C$ à $\eta=0{,}98$. **Une meilleure efficacité aérodynamique peut dispenser d’une partie de l’exigence de tenue thermique ; une machine moins efficace doit tolérer une température plus haute.**

### Q26
> [!INDICATION]
> Suivre l’énergie depuis les bornes électriques jusqu’aux grains, puis pendant la pause, puis de nouveau jusqu’aux bornes.

#### Solution

Les rendements isentropiques ne concernent que la conversion entre travail d’arbre et énergie du gaz dans les turbomachines. Ils ne représentent pas :

- les pertes par effet Joule, les pertes du générateur, du moteur et des transmissions ;
- les pertes de charge supplémentaires dans les lits poreux et les conduites, et le travail consommé par les auxiliaires ;
- les fuites thermiques des parois ou tuyauteries vers le milieu extérieur ;
- la création d’entropie lors d’un transfert gaz-solide à écart de température fini, ou lors de la diffusion qui arrondit un front thermique.

Dans les deux derniers cas il faut distinguer **quantité d’énergie** et **possibilité de produire du travail** : même sans fuite, l’uniformisation des températures dégrade la récupération.

## Partie II — Analyse de quelques caractéristiques des régénérateurs

Le système d’intérêt est maintenant le matériau de remplissage avec ses pores. Selon la question, la bonne surface est celle des contacts gaz-grains, la section de l’enceinte ou la surface latérale d’un fil ; ces aires ne sont pas interchangeables.

## II.A — Influence de la porosité du milieu

### Q27
> [!INDICATION]
> Dans chaque maille, compter les fractions de sphères réellement contenues. Repérer ensuite la ligne de contact entre sphères voisines.

> [!INDICATION]
> Le calcul par volumes de sphères fournit d’abord la fraction solide, pas la fraction vide.

#### Solution

Pour la structure cubique simple, les huit coins apportent chacun un huitième de sphère, soit une sphère par maille. Le contact le long d’une arête impose $a=2R$. Le rapport du volume d’une sphère au volume $(2R)^3$ est $\pi/6$, donc
$$\boxed{\varepsilon_{\mathrm{CS}}=1-\pi/6\simeq 47{,}6\,\%}$$

Dans la structure CFC, il faut ajouter six demi-sphères sur les faces, ce qui porte l’effectif à quatre. Sur la diagonale de face, deux rayons aux extrémités et un diamètre au centre occupent $a\sqrt{2}$. On a donc $a=2\sqrt{2}\,R$, puis
$$\boxed{\varepsilon_{\mathrm{CFC}}=1-\frac{4(4\pi R^3/3)}{(2\sqrt 2\,R)^3}=1-\frac{\pi}{3\sqrt 2}\simeq 26{,}0\,\%}$$
Chaque couche compacte se loge dans les creux de la précédente ; une sphère touche six voisines dans son plan, trois au-dessus et trois au-dessous. La CFC réalise ainsi la compacité maximale, comme l’empilement hexagonal compact. **Compact ne signifie pas sans pores.**

### Q28
> [!INDICATION]
> Le critère du problème est-il de loger le plus de solide possible ou de s’approcher d’une porosité optimale ?

#### Solution

Le sujet indique un optimum thermique vers $50\,\%$ de porosité. Le **cubique simple**, à $47{,}6\,\%$, s’en approche bien davantage que la CFC à $26\,\%$. Ce résultat compare deux structures idéales ; en remplissant l’enceinte sans ordonner les grains, la porosité donnée dans le sujet n’est que de $36$ à $40\,\%$.

## II.B — Influence d’autres paramètres

**II.B.1) Fronts thermiques et influence du coefficient d’échange**

### Q29
> [!INDICATION]
> À un instant et à une cote donnés, comparer les deux températures, non deux courbes à des temps différents. Utiliser la loi d’échange à la surface d’un grain.

#### Solution

En charge de H, du gaz chaud avance vers une zone solide encore froide. Le flux local vers le solide s’écrit $j=h(T_f-T_s)$. Un petit $h$ implique un retard important dans le réchauffement des grains : au niveau du front, le gaz peut rester sensiblement plus chaud qu’eux. Avec le coefficient d’échange plus grand, **les profils du gaz et du solide se rapprochent**. À flux comparable, leur écart de température est inversement proportionnel à $h$. Sur les plateaux déjà presque isothermes, l’écart est de toute façon faible.

### Q30
> [!INDICATION]
> Préciser d’abord le critère d’arrêt : quel doit être l’état du gaz à l’extrémité opposée à l’entrée chaude ?

> [!INDICATION]
> Comparer ce qui se passe lorsque le bord avant d’un front large ou d’un front étroit arrive à cette extrémité.

#### Solution

Au début de la charge de H, le gaz sort encore à une température voisine de $T_0$. Il faut arrêter la charge si sa sortie devient trop chaude pour le reste du cycle. Avec un faible échange, le gaz parcourt une longue distance avant de céder suffisamment de chaleur. La zone de transition est large ; sa partie tiède atteint la sortie alors qu’il reste une fraction importante du solide à chauffer.

Quand $h$ augmente, le gaz se met presque à la température du solide local : **la transition est plus étroite**. On peut avancer davantage le front sans échauffer la sortie au-delà de la tolérance. Plus de solide se trouve alors sur le plateau chaud. L’énergie accumulée, proportionnelle à l’intégrale sur le lit de $T_s-T_0$ pour une capacité volumique constante, est plus grande à l’arrêt du stockage.

### Q31
> [!INDICATION]
> Faire le bilan d’entropie de l’ensemble des deux milieux pour une chaleur élémentaire passant de l’un à l’autre.

#### Solution

Si une chaleur $\delta Q$ quitte le gaz pour le solide, le solide gagne $\delta Q/T_s$ en entropie et le gaz perd $\delta Q/T_f$ du fait de ce transfert. La production d’entropie à l’interface est donc positive si $T_f>T_s$. En puissance par unité d’aire :
$$
\begin{aligned}
\dot s_{\mathrm{créée},A}&=h(T_f-T_s)\left(\frac{1}{T_s}-\frac{1}{T_f}\right)\\
&=\frac{h(T_f-T_s)^2}{T_fT_s}.
\end{aligned}
$$
La réversibilité thermique exige que l’écart des températures tende vers zéro **localement**. Si l’on veut transmettre une densité de flux $j$ finie non nulle, l’écart vaut $j/h$. L’entropie créée tend alors vers zéro pour **$h\to\infty$**, car elle varie comme $j^2/(hT_fT_s)$.

> [!PIEGE]
> À $h$ fini, poser exactement $T_s=T_f$ annule aussi le flux. Un échange quasi statique à flux tendant vers zéro et un échange réversible à puissance finie sont deux limites différentes.

**II.B.2) Influence de la largeur des enceintes**

### Q32
> [!INDICATION]
> Annoncer les grandeurs supposées fixes. Relier la section du lit à la vitesse de passage pour le même débit massique.

#### Solution

À hauteur et porosité fixées, l’aire ouverte au passage du gaz est de l’ordre de $\varepsilon L_e^2$. À densité et débit donnés, la vitesse dans les pores est donc de l’ordre de
$$v\simeq\frac{\dot m}{\rho_{\mathrm{Ar}}\varepsilon L_e^2}.$$
En élargissant, on ralentit le gaz. Il a davantage de temps pour échanger et subit de moindres pertes de charge. À même grain et même hauteur, l’aire totale d’échange gaz-solide augmente aussi avec le volume du lit. Enfin le rapport de la surface **latérale externe** au volume est $4/L_e$ : les pertes par ces parois pèsent relativement moins lourd.

**Ces mécanismes expliquent un gain de rendement à l’élargissement**, avec des gains de plus en plus limités si le gaz échange déjà très bien. L’hypothèse géométrique compte : si c’est le *volume* qui reste fixe, élargir diminue aussi la hauteur disponible pour contenir le front. La figure 12 extraite ne conserve pas sa courbe ; ni un extremum ni une valeur de plateau ne peuvent être lus sur les seules graduations.

**II.B.3) Influence du débit massique de gaz**

### Q33
> [!INDICATION]
> Comparer le temps de traversée du lit au temps nécessaire pour échanger de la chaleur. Ne pas confondre rendement et puissance.

#### Solution

À lit fixé, un débit plus fort fait passer davantage de kilogrammes par seconde, mais chaque kilogramme séjourne moins longtemps dans le lit. Le rapport qui contrôle l’efficacité du contact est de la forme
$$\frac{hA_{\mathrm{int}}}{\dot m c_p}.$$
Le numérateur est la conductance de l’interface ; le dénominateur est la puissance thermique nécessaire pour faire varier d’un kelvin la température du débit entier. Si $h$ varie peu ou augmente moins vite que $\dot m$, ce rapport baisse quand le débit croît : le gaz sort moins près de la température recherchée. Les pertes de charge augmentent également.

On explique ainsi **une pénalisation du rendement aux forts débits malgré le gain de puissance**. En sens inverse, l’accélération de l’écoulement peut améliorer $h$ et diminuer la durée d’exposition aux pertes externes pour une même énergie traitée. Le poids relatif de ces effets décide de l’évolution observée ; la figure 13 privée de son tracé ne permet pas de confirmer une monotonie sur tout le domaine.

## II.C — Évolution thermique des enceintes pendant les pauses

### Q34
> [!INDICATION]
> Le gradient et la conductivité donnent un flux **surfacique**. Identifier successivement la surface traversée et la durée.

#### Solution

Le gaz ne circule plus, mais la température n’est pas uniforme suivant $z$. La loi de Fourier donne $j_z=-\lambda\,\mathrm dT/\mathrm dz$ ; ici son module vaut $0{,}03\times200=6\ \mathrm{W\,m^{-2}}$. Si $\lambda$ est la conductivité effective du matériau poreux, la chaleur conduite traverse la section totale $L_e^2$. En supposant le gradient maintenu à l’ordre de grandeur indiqué pendant les 24 heures :
$$E_{\mathrm{diff}}\simeq 6\times 10^2\times(24\times3\,600)\ \mathrm J\simeq 5{,}2\times10^7\ \mathrm J.$$
Le facteur $10^2$ est ici la section en mètres carrés. Si l’on ne compte que les chemins solides avec une conductivité intrinsèque de $0{,}03\ \mathrm{W\,m^{-1}\,K^{-1}}$, on prendra plutôt la section moyenne $0{,}56L_e^2$ : le résultat est alors $2{,}9\times10^7\ \mathrm J$.

**Dans les deux lectures, le rapport à $1{,}7\times10^{12}\ \mathrm J$ n’est que de quelques $10^{-5}$.** La conduction axiale est donc un petit effet sur la réserve considérée pendant une pause de cet ordre. La chaleur calculée traverse un plan *intérieur* : elle peut diffuser de la zone chaude vers la zone froide sans quitter la cuve.

> [!METHODE]
> Une conductivité effective est déjà définie avec la section effective du modèle continu, c’est-à-dire la section totale du lit. Ne pas la corriger une seconde fois par la fraction de solide.

## II.D — Notions sur les modèles de conductivité effective d’un milieu poreux

### Q35
> [!INDICATION]
> Revenir à la résistance thermique d’une barre. Dans quelle configuration les deux phases sont-elles traversées par la même puissance ? Dans laquelle ont-elles les mêmes températures aux extrémités ?

#### Solution

Pour une barre de longueur $L$ et de section $S$, la résistance en conduction unidimensionnelle est $R_{\mathrm{th}}=L/(\lambda S)$.

En **série**, le flux traverse d’abord une phase puis l’autre. Les épaisseurs sont $(1-\varepsilon)L$ et $\varepsilon L$ ; la section reste $S$. On additionne les résistances et on identifie le résultat à $L/(\lambda_{\mathrm{série}} S)$ :
$$\boxed{\frac{1}{\lambda_{\mathrm{série}}}=\frac{1-\varepsilon}{\lambda_s}+\frac{\varepsilon}{\lambda_g}}$$

En **parallèle**, la longueur reste $L$ et les sections se partagent en $(1-\varepsilon)S$ et $\varepsilon S$. Les puissances thermiques des deux chemins s’additionnent pour une même différence de température. Ce sont donc les conductances qui s’ajoutent :
$$\boxed{\lambda_{\parallel}=(1-\varepsilon)\lambda_s+\varepsilon\lambda_g}$$
En supprimant le gaz ($\varepsilon=0$), on retrouve dans les deux cas $\lambda_s$. En supprimant le solide, on retrouve $\lambda_g$. Enfin, si les conductivités sont identiques, changer la géométrie ne change rien.

### Q36
> [!INDICATION]
> Mettre la différence des deux conductivités au même dénominateur. Elle doit s’annuler si l’une des deux phases disparaît.

#### Solution

La forme série se réécrit $\lambda_s\lambda_g/[\varepsilon\lambda_s+(1-\varepsilon)\lambda_g]$. Après multiplication par son dénominateur, la différence avec la forme parallèle se factorise en un carré :
$$\lambda_{\parallel}-\lambda_{\mathrm{série}}=\frac{\varepsilon(1-\varepsilon)(\lambda_s-\lambda_g)^2}{\varepsilon\lambda_s+(1-\varepsilon)\lambda_g}.$$
Tous les facteurs ont un signe connu. D’où **$\lambda_{\min}=\lambda_{\mathrm{série}}$ et $\lambda_{\max}=\lambda_{\parallel}$**. La justification physique est que, dans le modèle série, toute la chaleur doit traverser le gaz peu conducteur. Dans le modèle parallèle, une partie peut traverser exclusivement le solide.

### Q37
> [!INDICATION]
> Vérifier quel coefficient doit peser $47\,\%$ dans chacune des moyennes. Ne pas oublier d’inverser la somme dans le modèle série.

#### Solution

Le gaz occupe $47\,\%$ du volume et possède la plus petite conductivité. En unités SI :
$$
\begin{aligned}
\lambda_{\min}&=(0{,}53/0{,}40+0{,}47/0{,}018)^{-1}\simeq 0{,}0364\ \mathrm{W\,m^{-1}\,K^{-1}},\\
\lambda_{\max}&=0{,}53\times0{,}40+0{,}47\times0{,}018\simeq 0{,}220\ \mathrm{W\,m^{-1}\,K^{-1}}.
\end{aligned}
$$
On retiendra **$0{,}036$ à $0{,}22\ \mathrm{W\,m^{-1}\,K^{-1}}$**. Les bornes sont elles-mêmes intermédiaires entre les conductivités du gaz pur et du solide pur, ce qui est un contrôle supplémentaire.

## II.E — Mesure de la conductivité thermique effective du milieu granulaire utilisé pour les enceintes du procédé SEPT

La méthode du fil chaud ne nécessite pas de connaître un flux thermique à travers toute l’enceinte. Elle impose une puissance près de l’axe et mesure à quelle vitesse la chaleur s’éloigne du fil.

### Q38
> [!INDICATION]
> Faire un bilan d’énergie sur une couronne cylindrique de rayon $r$, d’épaisseur $\mathrm dr$ et de longueur $L$. L’aire de passage de la chaleur est-elle la même sur ses deux cylindres ?

#### Solution

Soit $j_r$ la densité radiale de flux thermique, positive vers les $r$ croissants. La couronne reçoit par sa face intérieure la puissance $2\pi rL j_r(r,t)$ et perd par sa face extérieure $2\pi(r+\mathrm dr)L j_r(r+\mathrm dr,t)$. Elle ne contient pas la source électrique. Le bilan au premier ordre donne
$$\rho c_p\,2\pi rL\,\mathrm dr\,\frac{\partial T}{\partial t}=-2\pi L\frac{\partial(rj_r)}{\partial r}\,\mathrm dr.$$
Avec $j_r=-\lambda\,\partial_rT$ et $\lambda$ constant :
$$\boxed{\frac{\partial T}{\partial t}=\alpha\left(\frac{\partial^2T}{\partial r^2}+\frac{1}{r}\frac{\partial T}{\partial r}\right)}$$
C’est l’équation de diffusion pour $r>r_0$, avec $\alpha=\lambda/(\rho c_p)$. La géométrie infinie supprime la dépendance en $z$ et la symétrie de révolution celle en $\theta$. Initialement le matériau est à $T_0$ ; à temps fini, on retrouve $T_0$ très loin de la zone chauffée.

> [!PIEGE]
> Une seule variable d’espace ne suffit pas à rendre le problème « plan ». Le terme $(1/r)\partial_rT$ vient de l’augmentation de l’aire de passage avec $r$.

### Q39
> [!INDICATION]
> Comparer les dimensions de la diffusivité à celles d’une longueur et d’une durée, ou équilibrer les termes de l’équation précédente.

#### Solution

Pour un écart de température caractéristique $\Delta T$ étalé sur une distance $d$, le laplacien est de l’ordre de $\Delta T/d^2$ dans la région de rayon caractéristique $d$. La dérivée temporelle est de l’ordre de $\Delta T/t$. Il en résulte
$$\boxed{d\sim\sqrt{\alpha t}}$$
Le facteur numérique dépend de la définition précise de la distance de pénétration. Il s’agit de la zone sensiblement affectée par le fil, non d’un front à bord géométrique strict. Le temps nécessaire pour diffuser sur une distance donnée croît comme le carré de cette distance.

### Q40
> [!INDICATION]
> Égaliser la puissance thermique émise par une portion de fil à celle qui traverse sa surface latérale. Contrôler le signe avec le sens de propagation de la chaleur.

#### Solution

Un tronçon de longueur $L$ émet $\varphi_L L$. À sa surface, la puissance conduite vers le matériau est $2\pi r_0 L j_r(r_0,t)$. Toute la puissance imposée étant transmise au lit dans le modèle, on a $j_r(r_0,t)=\varphi_L/(2\pi r_0)$. Par Fourier,
$$\boxed{\partial_r T(r_0,t)=-\frac{\varphi_L}{2\pi\lambda r_0}\qquad(t>0)}$$
La dérivée est négative : le fil est plus chaud que le matériau qui l’entoure. La condition impose un **flux**, non une température de fil connue à l’avance.

### Q41
> [!INDICATION]
> Évaluer l’argument de la fonction $E$ à la surface du fil. À quelle condition l’approximation logarithmique devient-elle légitime ?

#### Solution

À la surface, le paramètre sans dimension est $x=r_0^2/(4\alpha t)$. Il est petit si
$$t\gg \frac{r_0^2}{4\alpha}.$$
À un facteur numérique près, c’est le temps de diffusion sur le rayon du fil. Dans cette limite, remplacer $E(x)$ par $-\gamma-\ln x$ donne
$$\boxed{T(r_0,t)\simeq T_0+\frac{\varphi_L}{4\pi\lambda}\left[\ln\left(\frac{4\alpha t}{r_0^2}\right)-\gamma\right]}$$
Le logarithme porte bien sur un nombre sans dimension. Le $\gamma$ de l’intégrale est une constante, sans lien avec $c_p/c_v$ en partie I. Pour l’expérience réellement finie, les temps utilisés doivent également être assez courts pour que la chaleur n’ait pas sensiblement atteint les frontières du bloc ou les extrémités du fil.

### Q42
> [!INDICATION]
> Séparer, dans le logarithme de Q41, le terme dépendant du temps et un terme constant. Quelle partie du graphe faut-il tester ?

#### Solution

Prenons $t_\ast=1\ \mathrm s$ pour écrire correctement l’abscisse $x=\ln(t/t_\ast)$. L’élévation de température se met sous la forme
$$\Delta T\simeq ax+b,$$
avec
$$
\begin{aligned}
a&=\frac{\varphi_L}{4\pi\lambda},\\
b&=a\left[\ln\left(\frac{4\alpha t_\ast}{r_0^2}\right)-\gamma\right].
\end{aligned}
$$
Le signe de la pente est positif, l’ordonnée à l’origine n’est pas imposée nulle. **Le test est donc l’alignement des points expérimentaux sur une droite croissante dans le régime des temps longs.** C’est précisément le type d’ajustement annoncé dans la légende de la figure 16. Vérifier la qualité de l’accord demanderait de voir les points et leurs écarts à la droite ; les légendes et graduations conservées ne permettent pas cette vérification quantitative.

> [!PIEGE]
> L’abscisse zéro correspond ici à une seconde, pas à l’instant où le courant est établi. Il n’y a pas à prolonger l’approximation logarithmique jusqu’à $t=0$.

### Q43
> [!INDICATION]
> La puissance donnée concerne le fil entier, alors que la solution de diffusion utilise une puissance linéique.

> [!INDICATION]
> Sur la droite de régression, choisir deux abscisses bien séparées dans la zone utile. Les abscisses tracées sont déjà des logarithmes.

#### Solution

Pour le fil utilisé,
$$\varphi_L=\frac{0{,}64}{0{,}20}\ \mathrm{W\,m^{-1}}=3{,}2\ \mathrm{W\,m^{-1}}.$$
Si l’on peut lire deux points de la régression, la pente vaut
$$a=\frac{\Delta T_2-\Delta T_1}{\ln(t_2/t_1)}.$$
Les différences de températures ont la même valeur numérique en degrés Celsius et en kelvins. La conductivité recherchée s’obtient alors **sans connaître $\rho$, $c_p$ ni $r_0$** :
$$\boxed{\lambda=\frac{\varphi_L}{4\pi a}=\frac{0{,}255}{a/\mathrm K}\ \mathrm{W\,m^{-1}\,K^{-1}}}$$
Pour apprécier l’échelle : les graduations couvrent $25\ \mathrm K$ pour $5$ unités en abscisse. Si la droite montait d’une fraction comparable des deux étendues, la pente serait de l’ordre de $5\ \mathrm K$ et $\lambda$ de l’ordre de $0{,}05\ \mathrm{W\,m^{-1}\,K^{-1}}$. **Ce n’est pas une lecture de deux points.** Le tracé manquant empêche de fixer une valeur expérimentale ; indépendamment du graphe, les bornes du matériau en Q37 placent l’ordre de grandeur attendu autour de $10^{-1}\ \mathrm{W\,m^{-1}\,K^{-1}}$.

### Q44
> [!INDICATION]
> Comparer à l’intervalle calculé pour le mélange, pas seulement aux deux conductivités des constituants purs.

#### Solution

Pour le sable et l’argon aux paramètres de Q37, la valeur expérimentale devrait se trouver entre $0{,}036$ et $0{,}22\ \mathrm{W\,m^{-1}\,K^{-1}}$. On peut traduire directement cette condition dans la grandeur mesurée :
$$\frac{\varphi_L}{4\pi\lambda_{\max}}\leq a\leq\frac{\varphi_L}{4\pi\lambda_{\min}}.$$
Numériquement cela représente **environ $1{,}2$ à $7{,}0\ \mathrm K$ par unité de logarithme naturel**. Une pente de quelques kelvins dans cette plage donnerait une conductivité cohérente avec un mélange où la chaleur traverse tant des grains que des espaces gazeux. Une seule mesure de conductivité ne suffirait pas à identifier un arrangement précis des grains.

Si la mesure sortait de l’intervalle, il faudrait contrôler d’abord l’unité et la longueur du fil, le choix de la zone linéaire, les effets de bord et les paramètres du lit. La figure extraite ne permet pas de décider d’un écart expérimental fin.

## Bilan

- **Cycles :** faire le bilan par kilogramme en suivant les flèches du gaz. Le rendement de Carnot concerne les machines entre thermostats ; le rendement isentropique concerne *un composant* à entrée et pression de sortie fixées ; $\Gamma$ compare *deux modes de fonctionnement*.
- **Consigne de température :** enchaîner les facteurs de compression et de détente avant de poser une égalité. À rapport de pression inchangé, les imperfections des deux machines décalent la température finale dans le même sens.
- **Dimensionnement :** ne pas confondre le débit d’argon, son inventaire, la masse de solide et la capacité électrique de toute l’installation. Le choix du dénominateur change le sens d’une énergie massique.
- **Transferts :** l’échange gaz-solide à faible écart de température est utile ; l’étalement axial du front ne l’est pas. Un calcul de conduction commence par le choix de la section et par la distinction entre conductivité intrinsèque et conductivité effective.
- **Mesure :** identifier la fenêtre de temps où le modèle logarithmique est valable, extraire une pente, puis tester la valeur obtenue contre des bornes indépendantes. L’étendue des axes ne remplace jamais la pente d’une régression.
