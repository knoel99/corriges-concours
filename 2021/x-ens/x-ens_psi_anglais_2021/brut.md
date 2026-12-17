# X-ENS PSI — Anglais 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/14dda1a6cebd2ff11de267f3a6274610578477cd#diff-6dab99f30c10ead088768fc160588bec7df0f5e20ae17ef4353dc43e7176d225) |

## Première partie (A) — Synthèse de documents

**Problématique** — De quoi dépend l’empreinte carbone de l’intelligence artificielle et à quelles conditions celle-ci peut-elle contribuer à réduire les émissions ?

### Q1
#### Solution

**The power it takes to save power**

The energy needed to cool data centres is both an environmental cost and an opportunity for savings. Thomas Griffin’s August 2020 article in *Forbes* explains why cooling is costly, while Angeli Mehta’s June 2019 report for *Reuters Events* shows how artificial intelligence could help. An August 2020 *Forbes* chart on emissions benchmarks puts the training footprint discussed by Donna Lu in *New Scientist* in June 2019 into perspective. What shapes AI’s carbon footprint, and when might AI help reduce emissions?

* * *

The tallest bar in the *Forbes* chart represents the emissions attributed to training a single model. At 626,200 pounds on the chart’s CO₂ scale, the figure is nearly five times that for manufacturing and fuelling an American car over its lifetime. It also represents about seventeen years of emissions at the US average per person, or nearly fifty-seven at the world average.

The chart and Lu’s article draw on the same University of Massachusetts Amherst study. The chart’s figure converts to about 284 tonnes, matching Lu’s upper estimate in carbon dioxide equivalent. As Lu explains, training the Transformer language model took 84 hours when the network design was fixed in advance. Automating the search for a suitable design meant trying out one configuration after another, multiplying energy use by a factor of 3,000.

* * *

How much carbon is released in the process depends in turn on how the electricity is generated. Emma Strubell and her team sampled power consumption over a day for each of four models. They used published training times to estimate total consumption and the average US electricity mix to calculate emissions. As Lu notes, that average obscures differences between cloud providers. Google has long-term contracts with renewable energy suppliers. Griffin reports that customers increasingly press providers to account for their environmental impact. In Las Vegas, the data centre operator Switch has built its own solar plant.

Meanwhile, demand for processing power keeps growing. Mehta reports that indirect energy use associated with Netflix almost doubled between 2016 and 2018. Griffin explains how rising volumes can cancel out gains in equipment efficiency as more heat builds up. For Chris Preist of the University of Bristol, quoted by Lu, savings start with more efficient algorithms. Griffin also points to liquid cooling and Iceland’s geothermal cooling. Vigilent and its partners aim to cut annual carbon emissions by 50 million tonnes by using AI to reduce wasteful cooling in data centres and telecommunications facilities.

* * *

The appetite for data that concerns Griffin also underpins the prospect of savings in British homes. Whereas an ordinary smart meter gives one reading for the whole household roughly every ten seconds, the British firm Verv samples the electrical signal a million times a second. Mehta explains how this allows the company to distinguish individual appliances and show residents what each costs to run. Verv estimates that households could save about a tenth of their electricity.

Beyond the home, Verv envisages giving households an incentive to share data so grid operators can anticipate peaks in demand. With local batteries and smart plugs, briefly switching off fridges across a neighbourhood could reduce reliance on fossil fuel backup. Such tools could help the UK reach net zero carbon emissions by 2050. On the supply side, Mehta reports that Google uses forecasts to tell grid operators how much wind power to expect 36 hours ahead. Google says the forecasts raised the value of that power by a fifth.

Across energy, transport, agriculture and water, a PwC and Microsoft study cited by Mehta suggests that AI could cut global greenhouse gas emissions by 1.5 to 4 per cent by 2030. The projection depends on developments such as distributed generation, storage and connected equipment.

* * *

The training figures show how costly intensive computing can be, especially when its electricity comes from carbon-intensive sources. The potential savings depend on whether operators can act on the predictions AI provides. Its climate impact therefore depends on how it is trained, powered and used.

*(656 mots)*

## Seconde partie (B) — Texte d’opinion

**Problématique** — Quand une décision repose sur un algorithme, quel pouvoir la personne concernée doit-elle avoir sur son issue ?

### Q2
#### Solution

**How much of a say should my postcode have?**

Suppose a university turns down my application. I ask why and receive a prompt, perfectly intelligible reply. Students who share my postcode are more likely than others to drop out. I check the address on my application. The computer has got it exactly right. Where does that leave me?

In its editorial of 1 January 2019, *The Guardian* warns that the machines we find hardest to understand are coming within reach of almost anyone. I share that unease. But even a decision I understand perfectly can leave me powerless. I would judge the democratic promise of artificial intelligence by what happens when somebody objects.

* * *

Consider AlphaZero, the remarkable chess player the editorial describes. Every piece is visible to both players. More importantly, there is no dispute over what counts as winning. What would count as a win for my university? It could raise its graduation rate by turning away anyone likely to struggle. It could equally well use the very same prediction to offer me a tutor. I would like to hear the admissions committee defend its choice between those two policies in public. Even the cleverest move in chess leaves the rules of the game intact. Here the rules themselves are at issue.

The paper cites a right to an explanation in certain cases under European data protection rules, while noting that it had yet to be tested in practice. Its own example from medicine shows why I would want more. A checklist may help a doctor understand why a scan looks suspicious even if the program that singled it out picked up quite different clues. I would like a way of testing the explanation I was given. Would an otherwise identical application bearing a different postcode have succeeded?

* * *

That is where I part company with the editors over what they call the “anarchisation” of technology. They point out that once a network has been trained at considerable expense, running it can be cheap. A fraudster might well seize the opportunity to impersonate someone. But consider what a student union could do on a modest budget. Given access to the admissions software, its representatives could submit pairs of fictitious applications and measure how often a change of address tipped the balance. A power once reserved for the institution could become a means of holding it to account.

There is an obvious catch. Why would a university ever let them? And who could demand such access from a government intent on suppressing dissent? The Chinese government think tank quoted by *The Guardian* welcomes the prospect of intervening before online discontent gathers force. The editorial rightly insists that democracies need the power to enforce decisions. A state with the ability to silence its critics has that power in abundance. Who gets to challenge it?

* * *

In Britain, I would start by making independent testing a condition of public funding for any university using automated selection. Applicants should know which factors count before they apply. An admissions officer should have the authority to set a score aside and the duty to answer an appeal while there are still places to offer. If a supplier refuses independent scrutiny, the university should walk away.

I would be delighted to win my place on appeal. I would be considerably more impressed if the students who took up my case could get the rule changed for the next applicant from my street.

*(565 mots)*
