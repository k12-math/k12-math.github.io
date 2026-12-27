---
title: "Lesson 6: Applications of Sinusoidal Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/165/assignments/1265"
course: "Exponential and Trigonometric Functions"
---

# Lesson 6: Applications of Sinusoidal Functions

## Let's Start Thinking

### Sinusoidal Functions in the Real World

In the last lesson of this unit, we will examine real-world situations that can be modelled by sinusoidal functions. There will be a little bit of astronomy and weather, some mechanics and ecology, as well as some fun experiences.

[:material-image-outline: Figure: Sun rising over the crest of the earth, seen from space (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P1/sunrise-space.jpg){ .figure-link }

[:material-image-outline: Figure: Canadian lynx on the prowl (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P1/canadian-lynx.jpg){ .figure-link }

[:material-image-outline: Figure: A Ferris wheel (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P1/ferris-wheel.jpg){ .figure-link }

Sources: Sunrise Over Earth - shulz/E+/Getty Images;\
Canadian Lynx - jimkruger/iStock/Getty Images; Ferris Wheel - Nikada/iStock/Getty Images

These scenarios are merely a taste of some applications were sinusoidal functions can be used to predict behavior and gain insight into the properties of these situations.

!!! abstract "Lesson goals"

    <!-- -->

    -   Relate the properties of sinusoidal functions to the characteristics of real-world situations.
    -   Determine a sinusoidal function to model data that demonstrates periodic behaviour.

### Try This

The average daily temperatures for each month in Winnipeg, Manitoba, Canada are in the table below.

| Month | Jan | Feb | March | April | May | June | July | Aug | Sep | Oct | Nov | Dec |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| High ($^\circ$C) | $-10$ | $-8$ | $0$ | $11$ | $17$ | $23$ | $26$ | $25$ | $20$ | $11$ | $2$ | $-8$ |
| Low ($^\circ$C) | $-18$ | $-17$ | $-9$ | $0$ | $7$ | $13$ | $16$ | $15$ | $10$ | $3$ | $-6$ | $-15$ |

<!-- -->

a.  Write sinusoidal functions to model the average daily high temperatures and the average daily low temperatures.
b.  Compare the properties of the functions. Describe why some properties are similar and others are different.

## Applications

In this section, we examine natural phenomena and engineered products that can be modelled by sinusoidal functions.

### Ecology: Predator-Prey Interaction

In the wild, the population of two species may be related.

**Predators**

[:material-image-outline: Figure: A lynx. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P2/lynx.jpg){ .figure-link }

<small>Source: Lynx - jimkruger/E+/Getty Images</small>

A predator hunting for food influences the population of its prey.

<!-- -->

-   The more predators there are, the more likely the prey will be eaten.
-   The fewer predators, the more likely the prey are to survive and reproduce.

**Prey**

[:material-image-outline: Figure: A snowshoe hare in the grass (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P2/hare.jpg){ .figure-link }

<small>Source: Hare - Akchamczuk/iStock/Getty Images</small>

The prey also affects the population of the predator.

<!-- -->

-   The more prey, the more food available so the healthier the predators may become to catch prey and to reproduce.
-   The fewer prey, the less likely predators are to find food and survive or reproduce.

!!! info ""

    Historical Fact

    The earliest evidence of a predator-prey interaction cycle was found in the records of the Hudson's Bay Company, in what is now part of northern Canada. The graph shows the number of pelts of snowshoe hare (Lepus americanus) and Canadian lynx (Lynx canadensis) the company bought from trappers between 1845 and 1935.

    ![Graphs of pelt sales of Canadian Lynx and Showshoe Hare 1845-1935. Both graphs rise and fall in an approximately sinusoidal manner. The peaks of the lynx graph appears to be phase-shifted to the right, with respect to the hare graph.](../../../assets/cemc/exponential-and-trigonometric-functions/281e695d-pelt-sales-graph.jpg)

    <small>Source: Lamiot. (2015, November 16). \[Graph of Pelt Sales of Canadian Lynx (*Lynx canadensis*) and Showshoe Hare (*Lepus americanus*) to Hudson's Bay Company, 1845-1935\]. Retrieved from https://commons.wikimedia.org/w/index.php?curid=45036611 and licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).</small>

    Note: This data does not represent the actual populations of the two species during this time. It may be an indicator of the populations, since it is likely that trappers were able to sell more pelts to the company when the animal populations were higher and sold fewer pelts when the populations were lower.

Note: The degree symbol is not used in many of the sinusoidal functions in this lesson as the context of the application may require different units.

### Example 1

!!! info ""

    The island of Nohumans is inhabited only by hare and lynx. Scientists began studying the populations of the two species in the year 2000 and have made the following population models:

    $$
    \text{Hare: }H\left(t\right)=20\sin\left(45t\right)+60
    $$

    $$
    \text{Lynx: }L\left(t\right)=4.5\sin\left(45\left(t-2\right)\right)+8.5
    $$

    where the population of each species, $H(t)$ and $L(t)$, is measured in thousands and time ($t$) is measured in years since the year 2000.

    <!-- -->

    a.  What was the maximum hare population? In which years was the hare population at a maximum?
    b.  In what years was the lynx population at a maximum?
    c.  Why are the years found in parts a) and b) the same or different?

#### Solution — Part A

For a sinusoidal function of the form $y=a\sin\left(b\left(x-h\right)\right)+k$, the maximum value of the function is $k+\lvert a\rvert$.

From the model, $H\left(t\right)=20\sin\left(45t\right)+60$, the maximum population was $20~000+60~000=80~000$ hare.

To determine in which years the hare population was at a maximum, we need to solve for $t$ in the equation:

$$
\begin{align*} 20\sin\left(45t\right)+60&=80\\ 20\sin\left(45t\right)&=20\\ \sin\left(45t\right)&=1 \end{align*}
$$

The base sine function reaches its maximum value of $1$ when the input is $90$ and repeats regularly since for all $n\in\mathbb{Z}$, $\sin\left(\left(90+360n\right)\right)=1$. Equating the inputs of the two equations, we get

$$
\begin{align*} 45t&=90+360n\\ t&=2+8n \end{align*}
$$

Therefore, the hare population was at a maximum in the years 2002, 2010, 2018, and every $8$ years afterwards.

#### Solution — Part B

**Method 1: Compare Period and Phase Shift**

Comparing the hare model $H\left(t\right)=20\sin\left(45t\right)+60$ and the lynx model $L\left(t\right)=4.5\sin\left(45\left(t-2\right)\right)+8.5$, the two sine functions have the same $b$ value but different $h$ values. The period of both models is $\dfrac{360}{45}=8$ years but the lynx model has a phase shift of $2$ years to the right. This means that the lynx will reach their maximum population $2$ years after the hare reach their maximum population, or in the years 2004, 2012, 2020, and every $8$ years afterwards.

**Method 2: Solve Equation**

The maximum lynx population of $4500+8500=13~000$ occurs when

$$
\begin{align*} 4.5\sin\left(45\left(t-2\right)\right)+8.5&=13\\ 4.5\sin\left(45\left(t-2\right)\right)&=4.5\\ \sin\left(45\left(t-2\right)\right)&=1 \\ \text{Since }\sin\left(90+360n\right)&=1 \text{ for }n\in\mathbb{Z}\\ 45\left(t-2\right)&=90+360n\\ t-2&=2+8n \\ t&=4+8n \end{align*}
$$

Therefore, the maximum lynx population occurs in the years 2004, 2012, 2020, and every $8$ years afterwards.

#### Solution — Part C

Predator-prey interaction says that the more prey, the healthier the predators may become to catch prey and to reproduce. This implies that there is a delay between when the hare reach their maximum population and food is abundant for the lynx and when the lynx population reproduces to reach its maximum. From the models, this delay is $2$ years.

!!! info ""

    Math In Action

    Sinusoidal predator-prey models are simple examples of Lotka-Volterra equations that are used to describe the interactions of two species. Researchers apply these models to the following fields of study:

    <!-- -->

    -   Agriculture: weeds and insects (prey), herbicides and pesticides (predator)
    -   Medicine: disease (prey), drug (predator)

    There is a body of thought that applying pesticides or giving patients medicine periodically rather than constantly may reduce the risk of treatment side effects, may reduce the risk of developing chemical resistance, and may reduce the cost of treatments. More research is needed to test these hypotheses.

### Ocean Cycles

!!! info ""

    Did You Know?

    The point on the Earth closest to the Moon is called the **sublunar point**.

    The point on the Earth farthest from the Moon is called the **antipodal point**.

While our Earth is close to spherical, the world's oceans bulge in two areas, one around the sublunar point and the other around the antipodal point. These points are constantly moving as the Earth makes its daily rotation on its axis, and as the Moon rotates around the Earth every 28 days. It turns out that a particular point on Earth will be a sublunar point every 24 hours and 50 minutes.

[:material-image-outline: Figure: The moon revolves around the Earth as the Earth rotates to the East. The sublunar point is seen to be the point on Earth closest to the moon. The antipodal point is seen to be the point on Earth farthest from the moon. Both of these points exhibit ocean swelling due to high tides. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P2/sublunar-point.svg){ .figure-link }

<small>Image not to scale.</small>

<small>Sources: Moon - Kativ/E+/Getty Images; Earth - loops7/iStock/Getty Images</small>

### Example 2

!!! info ""

    The depth of the water in a harbour, $D\left(t\right)$, in metres, can be estimated by the function $D\left(t\right)=4.3\cos\left(29t\right)+7$, where $t$ is the number of hours after high tide.

    <!-- -->

    a.  Identify the values of $a$, $b$, and $k$ and interpret their meaning in this situation.

    b.  If high tide occurred at 5:00 AM. Determine the depth of the water at

        <!-- -->

        i.  9:00 AM, and
        ii. 2:45 PM.

#### Solution — Part A

From the equation $D\left(t\right)=4.3\cos\left(29t\right)+7$, we know $a=4.3$, $b=29$, and $k=7$.

<!-- -->

-   The value $k=7$ means that the average water depth in the harbour is $7$ m.
-   The amplitude is $4.3$ so the height of the water could be up to $4.3$ m away from the average or between $7-4.3=2.7$ m and $7+4.3=11.3$ m.
-   The period is $\dfrac{360}{29}\approx12.41$ hours. This means that high tide occurs approximately every $12$ hours and $25$ minutes.

#### Solution — Part B

<!-- -->

i.  Since high tide occurred at 5:00 AM, 9:00 AM is $4$ hours later.

    $$
    \begin{align*} D\left(4\right)&=4.3\cos\left(29\left(4\right)\right)+7\\ &=5.115\ldots \end{align*}
    $$

    At 9:00 AM, the water was approximately $5.1$ m deep.

ii. From 5:00 AM to 2:00 PM is $9$ hours, so 2:45 PM is $9 + 0.75 = 9.75$ hours after high tide.

    $$
    \begin{align*} D\left(9.75\right)&=4.3\cos\left(29\left(9.75\right)\right)+7\\ &=7.948\ldots \end{align*}
    $$

    At 2:45 PM, the water was approximately $7.9$ m deep.

### Check Your Understanding 1

#### Question

The position of a rider on a Ferris wheel is modelled by the sinusoidal function.

$$
h\left(t\right)=-14\cos\left(90 t\right)+16
$$

where $h\left(t\right)$ is the rider's height in metres above the ground and $t$ is the time in minutes from when the ride begins.

<!-- -->

a.  If the ride is $12$ minutes long, how many revolutions does the rider make on the wheel?
b.  What was the rider's height after $9$ minutes? Round your answer to the nearest tenth of a metre.

??? success "Answer"

    <!-- -->

    a.  Number of revolutions $=3$
    b.  $16$

    **Feedback**

    <!-- -->

    a.  The period of the function is $\dfrac{360}{90}=4$ minutes for one revolution, so the number of revolutions of the ride is $12 \div 4=3$.

    b.  To find the rider's height after $9$ minutes, substitute and evaluate

        $\begin{aligned}h(9)=-14 \cos (90(9))+16=16 \end{aligned}$

        The rider's height was $16.0$ m.

### Electric Facts

!!! info ""

    Did You Know?

    Alternating current (AC for short) is an electric current that regularly reverses the direction of its charge many times each second.

    <!-- -->

    -   The *described voltage* of a charge is the maximum voltage of the charge multiplied by $\dfrac1{\sqrt2}$. The described voltage is technically called the root-mean-squared (rms) voltage.
    -   In one cycle, the charge changes its direction twice. The frequency, in Hertz (Hz), is the number of cycles per second.

The electric current that powers many homes in North America is described to have a voltage of $120$ V and a frequency of $60$ Hz.

[:material-image-outline: Figure: A North American electrical outlet (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P2/outlet-american.jpg){ .figure-link }

<small>Source: North American Outlet - pixhook/E+/Getty Images</small>

In many other parts of the world, the current is described to have a voltage of $220$ V and a frequency of $50$ Hz.

[:material-image-outline: Figure: A European electrical outlet (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P2/outlet-european.jpg){ .figure-link }

<small>Source: European Outlet - deepblue4you/E+/Getty Images</small>

### Example 3

!!! info ""

    The voltage, $N\left(t\right)$ in volts, of a North American alternating current can be modelled by the function $N\left(t\right)=170\sin\left(21\,600t\right)$, where $t$ is time measured in seconds.

    <!-- -->

    a.  Show that this model function has a described voltage of $120$ V and a frequency of $60$ Hz.
    b.  Write a function to model the voltage, $W\left(t\right)$, of an alternating current with a described voltage of $220$ V and a frequency of $50$ Hz .

#### Solution — Part A

**Voltage**

The maximum voltage of the model is the amplitude, $170$ V.

According to the Did You Know,

$$
\begin{align*} \text{Described Voltage }&=\dfrac1{\sqrt{2}}\times\text{Maximum Voltage}\\ &=\dfrac1{\sqrt2}\left(170\right)\\ &=120.2081\ldots \end{align*}
$$

The described voltage for the model function is approximately $120$ V.

**Frequency**

The model function has $b=21~600$, so the period of the model is $\dfrac{360}{\lvert b\rvert}=\dfrac{360}{21\,600}=\dfrac1{60}$ seconds. In one second, the model would have $60$ cycles or a frequency of $60$ Hz.

#### Solution — Part B

**Voltage**

For a described voltage of $220$ V,

$$
\begin{align*} \text{Described Voltage }&=\dfrac1{\sqrt{2}}\times\text{Maximum Voltage}\\ 220&=\dfrac1{\sqrt2}\left(\text{Maximum Voltage}\right)\\ \text{Maximum Voltage}&=220\sqrt2\\ &=311.1269\ldots \end{align*}
$$

The maximum voltage is approximately $311$ V, which will be the amplitude of the model function.

**Frequency**

The frequency of $50$ Hz is $50$ cycles in one second so the period of the model function will be the reciprocal of $50$ or $\dfrac{1}{50}$ of a second.

Assuming $b$ is positive,

$$
\begin{align*}\dfrac{360}{b}&=\dfrac1{50}\\b&=360\left(50\right)\\b&=18~000\end{align*}
$$

An equation to model the voltage of a $220$ V, $50$ Hz alternating current is $W\left(t\right)=311\sin\left(18\,000t\right)$.

### Combustion Engines

Internal combustion engines are used for automobiles and other machinery. Power to drive an engine is created by compressing fuel inside a cylinder then igniting it. The compression is the result of a piston that moves up and down within the cylinder. The piston in turn is attached to the engine's rotating crankshaft.

!!! info ""

    Math In Action

    Many engines are four-stroke engines, with each stroke having an important function:

    <!-- -->

    1.  **Intake stroke**\
        Piston moves downwards to draw fuel and air into the cylinder.
    2.  **Compression stroke**\
        Piston moves upwards to compress fuel and air.
    3.  **Ignition and power stroke**\
        Fuel is ignited and piston moves downwards as fuel burns.
    4.  **Exhaust stroke**\
        Piston moves upwards to clear exhaust from the cylinder.

    ![Animation of a Four-Stroke Combustion Engine. The four steps in the combustion cycle are described in the adjacent text.](../../../assets/cemc/exponential-and-trigonometric-functions/808eeb76-four-stroke-engine.gif)

    Source: Zephyris.\
    (2010, July 15). 4StrokeEngine Ortho 3D Small.gif. Retrieved from https://commons.wikimedia.org/w/index.php?curid=10896588 and licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.en).

### Example 4

!!! info ""

    The position of the top of a piston in an engine is modelled by the function $P\left(t\right)=50\cos\left(14\,400t\right)+200$, where $P\left(t\right)$ is the distance from the crankshaft in millimetres and $t$ is the time measured in seconds.

    <!-- -->

    a.  Determine the maximum and minimum distance of the piston head from the crankshaft.
    b.  Fuel is ignited once every two cycles of the piston. How many times is the fuel ignited in one minute?
    c.  Four cylinders installed together can provide more consistent power if they are each performing a different stroke of the combustion cycle. If $P\left(0\right)$ represents the position of the top of a piston at the start of an intake stroke, write equations to represent the position of the top of the other three pistons.

#### Solution — Part A

From the given function, $a=50$ and $k=200$.

The maximum distance of the piston head from the crankshaft is $k+\lvert a\rvert=200+50=250$ mm. The minimum distance is $k-\lvert a\rvert=200-50=150$ mm.

#### Solution — Part B

The period of the function is $\dfrac{360}{\lvert b\rvert}=\dfrac{360}{14\,400}=\dfrac1{40}$ seconds. The function has $40$ cycles in one second. Since the fuel is ignited once every $2$ cycles, it is ignited $20$ times per second. Therefore, in one minute, the fuel will be ignited $20 \times 60 = 1200$ times.

#### Solution — Part C

If the piston represented by $P\left(t\right)$ is in the intake stroke of the combustion cycle, then the piston in the power stroke of the cycle would also be in the same position at the same time so the function $P\left(t\right)$ could represent it as well.

The other two pistons, in the compression and exhaust strokes, have the same positions at the same time so their equations would be the same. Their positions have the same amplitude, axis, and period as $P\left(t\right)$ but they would be moving in the opposite direction. Their positions could be represented by a vertical reflection of $P\left(t\right)$ so their equation would be $Q\left(t\right)=-50\cos\left(14\,400t\right)+200$.

## Modelling Data

### Explore This 1

#### Question — Part A

The number of hours of daylight in 2018 for five worldwide locations are shown. Which graphs can be modelled by a sinusoidal function? Match each graph with the function that best models each curve on the graph.

**Hours of Daylight Versus Day of Year**

![Five curves representing daylight hours vs. day of the year at five locations. See adjacent alternative format for more details.](../../../assets/cemc/exponential-and-trigonometric-functions/f22ffcc7-hours-of-daylight-graph-01.svg)

<!-- -->

-   Curve 1 has a minimum around 10 hours and a maximum around 14.5 hours. Note the minimum is reached in the middle of the year.
-   Curve 2 has a minimum around 12 hours and a maximum around 12.5 hours.
-   Curve 3 has a minimum around 9 hours and a maximum near 15 hours.
-   Curve 4 has a minimum around 7.5 hours a maximum near 16.5 hours.
-   Curve 5 has a few consecutive months at 0 hours of daylight and a few consecutive months at 24 hours of daylight. These are represented by horizontal lines on the graph.

<small>Source: United States Naval Observatory (USNO). (2018). \[Duration of Daylight/Darkness Data for 2018\]. Retrieved from https://aa.usno.navy.mil/data/docs/Dur\_OneYear.php</small>

**Functions**

<!-- -->

a.  Not a sinusoidal function
b.  $y=0.19\sin\left(\dfrac{72}{73} \left(x - 80\right)\right) + 12.12$
c.  $y=-2.18\sin\left(\dfrac{72}{73}\left(x - 80\right)\right) + 12.15$
d.  $y=4.40\sin\left(\dfrac{72}{73} \left(x - 80\right)\right) + 12.23$
e.  $y=3.18\sin\left(\dfrac{72}{73}\left(x - 80\right)\right) + 12.18$

#### Answer — Part A

<!-- -->

1.  C\. $y=-2.18\sin\left(\dfrac{72}{73}\left(x - 80\right)\right) + 12.15$
2.  B\. $y=0.19\sin\left(\dfrac{72}{73} \left(x - 80\right)\right) + 12.12$
3.  E\. $y=3.18\sin\left(\dfrac{72}{73}\left(x - 80\right)\right) + 12.18$
4.  D\. $y=4.40\sin\left(\dfrac{72}{73} \left(x - 80\right)\right) + 12.23$
5.  A\. Not a sinusoidal function

#### Feedback — Part A

To match, compare the amplitude of the graphs $\left(\dfrac{\text{Max} - \text{Min}}{2}\right)$ and the amplitude of the model functions $\left(\lvert a\rvert\right)$.

#### Question — Part B

The locations where the graphical data in part a) was collected are shown on the world map. Can you match each place name with its location?

**World Map**

[:material-image-outline: Figure: A world map with five location pins referring to the locations provided. A horizontal line representing the equator is drawn and a vertical line representing the prime meridian is drawn through the UK. Point A is located in North America. Point B is located in the Europe. Point C is located in northern Europe. Point D is located near the southernmost point of Africa. Point E is located near the equator in Asia. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/ET2-06-XT1-worldmap.png){ .figure-link }

<small>Source: Map - prospective56/iStock/Getty Images</small>

**Locations**

<!-- -->

1.  East London, South Africa, $33^\circ$ S, $28^\circ$ E
2.  Kuala Lumpur, Malaysia, $3^\circ$ N, $102^\circ$ E
3.  London, Ontario, Canada, $43^\circ$ N, $81^\circ$ W
4.  Tromso, Norway, $70^\circ$ N, $19^\circ$ E
5.  London, United Kingdom, $52^\circ$ N, $0^\circ$

#### Answer — Part B

<!-- -->

a.  3\. London, Ontario, Canada, $43^\circ$ N, $81^\circ$ W
b.  5\. London, United Kingdom, $52^\circ$ N, $0^\circ$ W
c.  4\. Tromso, Norway, $70^\circ$ N, $19^\circ$ E
d.  1\. East London, South Africa, $33^\circ$ S, $28^\circ$ E
e.  2\. Kuala Lumpur, Malaysia, $3^\circ$ N, $102^\circ$ E

#### Feedback — Part B

Latitude is the angular distance of a place north or south of the Earth's equator.

Longitude is the angular distance of a place east or west of the prime meridian.

The locations marked on the map are as follows:

<!-- -->

a.  London, Ontario, Canada, $43^\circ$ N, $81^\circ$ W
b.  London, United Kingdom, $52^\circ$ N, $0^\circ$ W
c.  Tromso, Norway, $70^\circ$ N, $19^\circ$ E
d.  East London, South Africa, $33^\circ$ S, $28^\circ$ E
e.  Kuala Lumpur, Malaysia, $3^\circ$ N, $102^\circ$ E

#### Question — Part C

What is the relationship between the function modelling the number of hours of daylight and the location where it is measured?

Observe the location of each city, the associated graph, and equation for each location.

**A. London, Ontario, Canada $43^\circ$ N**

$y=3.18\sin\left(\dfrac{72}{73}\left(x - 80\right)\right) + 12.18$

![A plot of the hours of daylight throughout the year, which has minimums around 9 hours and maximums around 14.5 hours.](../../../assets/cemc/exponential-and-trigonometric-functions/26dc9074-ET2-06-XT1c-1.png)[:material-image-outline: Figure: Location A, London, Ontario, Canada is located above the equator in North America. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-DTT/ET2-06-XT1c-A.png){ .figure-link }

**B. London, United Kingdom, $52^\circ$ N**

$y=4.40\sin\left(\dfrac{72}{73} \left(x - 80\right)\right) + 12.23$

![A plot of the hours of daylight throughout the year, which has minimums around 8 hours and maximums around 16.5 hours.](../../../assets/cemc/exponential-and-trigonometric-functions/04d5966a-ET2-06-XT1c-2.png)[:material-image-outline: Figure: Location B, London,United Kingdom is located above the equator in Europe. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-DTT/ET2-06-XT1c-B.png){ .figure-link }

**C. Tromso, Norway, $70^\circ$ N**

Not a sinusoidal function

![A plot of the hours of daylight throughout the year. This is not a sinusoidal function. Instead, the function changes from 0 to 24 throughout the year where a few consecutive months have no daylight and a few consecutive months have complete daylight.](../../../assets/cemc/exponential-and-trigonometric-functions/408481c0-ET2-06-XT1c-3.png)[:material-image-outline: Figure: Location C, Tromso, Norway is located well above the equator in Europe. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-DTT/ET2-06-XT1c-C.png){ .figure-link }

**D. East London, South Africa, $33^\circ$ S**

$y=-2.18\sin\left(\dfrac{72}{73}\left(x - 80\right)\right) + 12.15$

![A plot of the hours of daylight throughout the year, which has minimums around 10 hours and maximums around 14 hours. Note, the minimum is reached half way through the year.](../../../assets/cemc/exponential-and-trigonometric-functions/0793487c-ET2-06-XT1c-4.png)[:material-image-outline: Figure: Location D, East London, South Africa is located below the equator in Africa. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-DTT/ET2-06-XT1c-D.png){ .figure-link }

**E. Kuala Lumpur, Malaysia, $3^\circ$ N**

$y=0.19\sin\left(\dfrac{72}{73} \left(x - 80\right)\right) + 12.12$

![A plot of the hours of daylight throughout the year, which has minimums around 12 hours and maximums around 12.5 hours. The curve is very flat.](../../../assets/cemc/exponential-and-trigonometric-functions/3fef2b5d-ET2-06-XT1c-5.png)[:material-image-outline: Figure: Location E, Kuala Lumpur, Malaysia is located near the equator in Asia. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-DTT/ET2-06-XT1c-E.png){ .figure-link }

<small>Source: Map - prospective56/iStock/Getty Images</small>

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version — Part C

[Modelling Daylight Data](https://ggbm.at/tuvaxeqq)

#### References

<!-- -->

-   United States Naval Observatory (USNO). (2018). \[Duration of Daylight/Darkness Data for 2018\]. Retrieved from https://aa.usno.navy.mil/data/docs/Dur\_OneYear.php

### Explore This Summary

In the Explore This activity, you might have noticed that one of the five hours of daylight graphs could not be modelled using a sinusoidal function.

![Five curves representing daylight hours vs. day of the year at five locations. See adjacent table for more details.](../../../assets/cemc/exponential-and-trigonometric-functions/f22ffcc7-hours-of-daylight-graph-01.svg)[:material-image-outline: Figure: A world map with five location pins referring to the locations provided. Point 1 is located in the south of Africa, point 2 is near the equator in south Asia, point 3 is in North America, point 4 is in western Europe, and point 5 is in northern Europe. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-01.svg){ .figure-link }

| Graph | Model Function | Place Name | Latitude |
| --- | --- | --- | --- |
| 1 | $y=-2.18\sin\left(\frac{72}{73}\left(x-80\right)\right)+12.15$ | East London, South Africa | $33^\circ$ S |
| 2 | $y=0.19\sin\left(\frac{72}{73}\left(x-80\right)\right)+12.12$ | Kuala Lumpur, Malaysia | $3^\circ$ N |
| 3 | $y=3.18\sin\left(\frac{72}{73}\left(x-80\right)\right)+12.18$ | London, Ontario, Canada | $43^\circ$ N |
| 4 | $y=4.40\sin\left(\frac{72}{73}\left(x-80\right)\right)+12.23$ | London, United Kingdom | $52^\circ$ N |
| 5 | Not a sinusoidal function | Tromso, Norway | $70^\circ$ N |

The one anomaly was Graph 5, which had horizontal parts to its function. This graph matched to Tromso, Norway, which is north of the Arctic Circle, and has $24$ hours of daylight during part of the summer, and $24$ hours of darkness for part of the winter.

![Curve 5 is highlighted which has horizontal lines at y = 24 for a few months of the year and at y =0 for a few months of the year.](../../../assets/cemc/exponential-and-trigonometric-functions/bc01a411-hours-of-daylight-graph-02.svg)[:material-image-outline: Figure: Pin 5 is highlighted. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-02.svg){ .figure-link }

You might have noticed that the phase shifts and the vertical translations for the four sinusoidal models are almost identical. That is, the phase shift was $80$ for all models and the vertical translations varied from $12.12$ to $12.23$.

The $80$<sup>th</sup> day of 2018 was March 21, the first day of spring, and the average number of daylight hours anywhere in the world was a bit more than $12$ hours a day.

![All five curves pass through the line x = 80 at nearly the same point.](../../../assets/cemc/exponential-and-trigonometric-functions/fb9e40b5-hours-of-daylight-graph-03.svg)[:material-image-outline: Figure: The world map with the five locations marked. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-01.svg){ .figure-link }

Of the four sinusoidal graphs, you might have noticed that Graph 1 was the only one whose model had a reflection in the $x$-axis.

![Curve 1 is highlighted. Curve 1 reaches a minimum near day 180.](../../../assets/cemc/exponential-and-trigonometric-functions/f7ced426-hours-of-daylight-graph-04.svg)[:material-image-outline: Figure: Pin 1, in south Africa, is highlighted. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-03.svg){ .figure-link }

East London, South Africa is the only location that is south of the equator.

You might have noticed that there appears to be a relation between the amplitude of the function and the latitude of the location. The greater the amplitude, the farther the location is from the equator.

![The five curves.](../../../assets/cemc/exponential-and-trigonometric-functions/f22ffcc7-hours-of-daylight-graph-01.svg)[:material-image-outline: Figure: A world map with five location pins. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-01.svg){ .figure-link }

Model/Function 2 has an amplitude of $0.19$, and Kuala Lumpur, Malaysia is closest to the equator at $3^\circ$ N.

![Curve 2 is highlighted. Curve 2 is the flattest of the curves.](../../../assets/cemc/exponential-and-trigonometric-functions/d2874d12-hours-of-daylight-graph-05.svg)[:material-image-outline: Figure: Pin 2 is highlighted. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-04.svg){ .figure-link }

Model/Function 1 has an amplitude of $2.18$, and East London South Africa is $33^\circ$ S of the equator.

![Curve 1 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/f7ced426-hours-of-daylight-graph-04.svg)[:material-image-outline: Figure: Pin 1 is highlighted. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-03.svg){ .figure-link }

Model/Functions 3 and 4 have amplitudes of $3.18$ and $4.4$, respectively. And their location latitudes are $43^\circ$ and $52^\circ$ N.

![Curves 3 and 4 are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/351bc878-hours-of-daylight-graph-06.svg)[:material-image-outline: Figure: Pins 3 and 4 are highlighted. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/world-map-with-markers-05.svg){ .figure-link }

Collecting data and modelling the data with functions can lead to comparisons and insight, such as the connection between the locations' latitude and the amplitude of the sinusoidal model. If you were wondering why the average number of daylight hours is more than $12$, do a little research for a scientific explanation about the sun, the horizon, and the Earth's atmosphere.

#### References

<!-- -->

-   United States Naval Observatory (USNO). (2018). \[Duration of Daylight/Darkness Data for 2018\]. Retrieved from https://aa.usno.navy.mil/data/docs/Dur\_OneYear.php

### Bungee Jumping

Bungee jumpers usually jump from a fixed platform, like a crane or a bridge, while connected to a long elastic cord. The first part of a jump is free fall until the bungee cord stretches and sends the jumper rebounding upwards again. Several rebounds can occur before the jumper is lifted back to the platform.

!!! info ""

    Did You Know?

    Commercial bungee jumping began in the 1980's in New Zealand.

[:material-image-outline: Figure: A man bungee jumping off a bridge (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/bungee-jumper.jpg){ .figure-link }

<small>Source: Bungee Jumper - matejmm/E+/Getty Images</small>

### Example 5

!!! info ""

    Hollam made a bungee jump from a platform $134$ m above a river. His height, in metres, during the first $19$ seconds of his jump is shown in the table.

    |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Time (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ | $17$ | $18$ | $19$ |
    | Height (m) | $134$ | $129$ | $117$ | $98$ | $72$ | $39$ | $24$ | $13$ | $9$ | $13$ | $24$ | $39$ | $54$ | $65$ | $69$ | $65$ | $54$ | $39$ | $24$ | $13$ |

    <!-- -->

    a.  Examine the data and select a suitable domain to model the data using a sinusoidal function. Justify your reasoning.
    b.  Write a sinusoidal function to model Hollam's jump where $h\left(t\right)$ is his height above the river in metres and $t$ is the time in seconds after he begins his jump.

#### Solution — Part A

Here is a graph of Hollam's data:

![The data from the table above are given in a scatter plot. The x-axis ranges from 0 to 20. The y-axis ranges from 0 to 160.](../../../assets/cemc/exponential-and-trigonometric-functions/2e83edff-bungee-jump-hollam.svg)

The first part of a bungee jump is free fall and is not influenced by the bungee cord.

From the data, Hollam's height decreases more slowly after $5$ seconds which suggests that he was no longer free falling and the bungee cord was beginning to stretch.

We will use the domain $\left\{ t\in\mathbb{R}\mid t\ge 5\right\}$ for our sinusoidal model.

#### Solution — Part B

Hollam's minimum height was $9$ m at $8$ seconds and his maximum rebound height was $69$ m at $14$ seconds. This could be half of a sinusoidal cycle with an amplitude of $\lvert a\rvert=\dfrac{69-9}{2}=30$ m and an average height of $k=\dfrac{69+9}{2}=39$ m. The period is $2\left(14-8\right)=12$ seconds, so $b=\dfrac{360}{12}=30$.

There are infinitely many functions that could model Hollam's height. Here are some sample functions.

The base sine function has a $y$-intercept on its axis and the function is increasing. If Hollam's function is

<!-- -->

-   a sine function, using the increasing axis point $\left(11,39\right)$ then $h=11$ and $a\gt0$, $h\left(t\right)=30\sin\left(30\left(t-11\right)\right)+39,~t\ge 5$;
-   a sine function, using the decreasing axis point $\left(5,39\right)$ then $h=5$ and $a\lt0$, $h\left(t\right)=-30\sin\left(30\left(t-5\right)\right)+39,~t\ge 5$.

The base cosine function has a $y$-intercept at its maximum, so if Hollam's function is

<!-- -->

-   a cosine function, using the maximum point $\left(14,69\right)$ then $h=14$ and $a\gt0$, $h\left(t\right)=30\cos\left(30\left(t-14\right)\right)+39,~t\ge 5$;
-   a cosine function, using the minimum point $\left(8,9\right)$ then $h=8$ and $a\lt0$, $h\left(t\right)=-30\cos\left(30\left(t-8\right)\right)+39,~t\ge 5$.

### Try This Revisited

!!! info ""

    The average daily temperatures for each month in Winnipeg, Manitoba, Canada are in the table below.

    | Month | Jan | Feb | March | April | May | June | July | Aug | Sep | Oct | Nov | Dec |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | High ($^\circ$C) | $-10$ | $-8$ | $0$ | $11$ | $17$ | $23$ | $26$ | $25$ | $20$ | $11$ | $2$ | $-8$ |
    | Low ($^\circ$C) | $-18$ | $-17$ | $-9$ | $0$ | $7$ | $13$ | $16$ | $15$ | $10$ | $3$ | $-6$ | $-15$ |

    <!-- -->

    a.  Write sinusoidal functions to model the average daily high temperatures and the average daily low temperatures.
    b.  Compare the properties of the functions. Describe why some properties are similar and others are different.

#### Solution — Part A

The outdoor temperature depends on the seasons so a sinusoidal model with a period of $12$ months and $b=\dfrac{360}{12}=30$ is reasonable.

**Average Daily High Temperature**

Let $H\left(m\right)$ represent the average daily high temperature, in $^\circ$C, of month $m$, where $m=1$ is January and $m=12$ is December.

From the data, the amplitude of the model sinusoidal function could be $\dfrac{26-\left(-10\right)}{2}=18$.

The average daily high temperature for the year could be $\dfrac{26+\left(-10\right)}{2}=8$.

The maximum of the data occurs in July, so a cosine function model could be $H\left(m\right)=18\cos\left(30\left(m-7\right)\right)+8$.

**Average Daily Low Temperature**

Let $L\left(m\right)$ represent the average daily low temperature, in $^\circ$C, of month $m$.

The amplitude of the model sinusoidal function could be $\dfrac{16-\left(-18\right)}{2}=17$.

The average daily low temperature for the year could be $\dfrac{16+\left(-18\right)}{2}=-1$.

The maximum of the data occurs in July, so a cosine function model could be $L\left(m\right)=17\cos\left(30\left(m-7\right)\right)-1$.

#### Solution — Part B

The amplitude, period, and phase shift of the two models are almost identical. This implies that when the daily high temperature is warmer, the daily low temperature is also warmer. This is reasonable as warmer days typically correspond to warmer nights as well.

The vertical translations for the models are different, $+8$ compared to $-1$. Since the rest of the model parameters are similar, the $k$ values suggest that throughout the year, the daily highs are about $8-\left(-1\right)=9^\circ$C warmer than the daily lows. Looking at the data, we can see that differences between the highs and lows for each month is between $7^\circ$ and $10^\circ$. This is useful when you leave your home in the early afternoon and want to know whether or not you will need a jacket in the evening.

### Angle of Elevation

!!! info ""

    When an object is sighted above an observer's horizontal plane, the angle between the observer's line of sight and the horizontal is called the **angle of elevation**.

    ![The acute angle between a horizontal line and a line of sight is labelled](../../../assets/cemc/exponential-and-trigonometric-functions/eb6ed79c-Defn-1.svg)

### Example 6

!!! info ""

    SunPower Company is getting ready to install a solar panel with a device that controls the angle the panel rests on its post. The panel works most effectively if the sun's rays are perpendicular to the panel surface at noon each day. For the installation site, the angle of elevation of the sun at noon on selected days of the year is shown. Day $1$ is Jan. 1<sup>st</sup> and day $365$ is Dec. 31<sup>st</sup>.

    [:material-image-outline: Figure: A large grid of solar panels (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P3/solar-panel.jpg){ .figure-link }

    <small>Source: Solar Panel - SimplyCreativePhotography/E+/Getty Images</small>

    |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Day | $1$ | $31$ | $61$ | $91$ | $121$ | $151$ | $181$ | $211$ | $241$ | $271$ | $301$ | $331$ | $361$ |
    | Angle ($^\circ$) | $53.8$ | $59.5$ | $67.2$ | $75.4$ | $83.2$ | $89.7$ | $91.3$ | $87.8$ | $79.0$ | $68.2$ | $58.3$ | $52.7$ | $53.2$ |

    <!-- -->

    a.  Write a sinusoidal function SunPower could use to keep the panel at the most effective angle each day.
    b.  What angle of elevation will the panel be facing on March 21<sup>st</sup>?

#### Solution — Part A

<!-- -->

-   We will assume we are modelling the angle of elevation for a non-leap year. If the function has a period of $365$ days, then $b=\dfrac{360}{365}=\dfrac{72}{73}$.
-   From the data, the maximum angle is $91.3^\circ$ and the minimum angle is $52.7^\circ$.
-   The amplitude for the model is $\dfrac{91.3-52.7}{2}=19.3$ and $k=\dfrac{91.3+52.7}{2}=72$.

Using a cosine function and the maximum data point $\left(181,91.3\right)$, the model function is $A\left(d\right)=19.3\cos\left(\dfrac{72}{73}\left(d-181\right)\right)+72$, where $A\left(d\right)$ is the angle of elevation of the sun in degrees and $d$ is the day of the year, day $1$ is January 1<sup>st</sup>.

Alternatively, for a sine function model, we could use the increasing axis point one-quarter of the period or $\dfrac{365}4=91.25$ days before the maximum at $\left(89.75,72\right)$ so $h=89.75$. The parameters $a$, $b$, and $k$ would be the same as in previous cosine model, so the model function would be $A\left(d\right)=19.3\sin\left(\dfrac{72}{73}\left(d-89.75\right)\right)+72$.

#### Solution — Part B

To determine the angle of elevation on March 21<sup>st</sup>, we need to determine the day number, and then evaluate the model function. Using the cosine model,

<!-- -->

-   January has $31$ days and February has $28$ days, so March 21<sup>st</sup> is the $80$<sup>th</sup> day of the year.

    $$
    A\left(80\right)=19.3\cos\left(\dfrac{72}{73}\left(80-181\right)\right)+72\approx68.7759
    $$

-   On March 21<sup>st</sup>, the angle of elevation that the panel should be facing is approximately $68.8^\circ$.

### Check Your Understanding 2

#### Question — Version 1

A daily interest index for the term "math" on a search engine is the percent of the number of searches for "math" on a particular day compared to the highest number of searches for "math" in a day. The interest index for $15$ consecutive days is shown.

|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Day | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ |
| Interest | $33$ | $34$ | $77$ | $88$ | $93$ | $98$ | $97$ | $34$ | $33$ | $39$ | $78$ | $85$ | $93$ | $99$ | $33$ |

Identify the period to be used in a sinusoidal model of the data. Think about what the period reveals about the trend pattern of searches for "math" and why that pattern might exist.

#### Answer — Version 1

The period is $7$ days.

#### Feedback — Version 1

There appears to be a weekly trend in the search interest. Days $1$, $8$, and $15$ could be the beginning of the weekends when there might be less interest in school.

Therefore, a sinusoidal model of this data would have a period of $7$ days.

#### Question — Version 2

The horizontal distance a swinging pendulum is from a wall is measured at various points in time. The resulting data is summarized in the following table:

|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Time (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ |
| Distance (cm) | $7.0$ | $8.5$ | $12.0$ | $15.5$ | $17.0$ | $15.5$ | $12.0$ | $8.5$ | $7.0$ | $8.5$ | $12.0$ | $15.5$ | $17.0$ | $15.5$ | $12.0$ |

Identify the period to be used in a sinusoidal model of the data. Think about what the period tells you about the swinging pendulum.

#### Answer — Version 2

The period is $8$ seconds.

#### Feedback — Version 2

The pendulum is closest to the wall at ‌$0$ and ‌$8$ seconds and furthest from the wall at ‌$4$ and ‌$12$ seconds.

Therefore, it takes $8$ seconds for a complete swing of the pendulum, so a sinusoidal model of this data would have a period of $8$ seconds.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   Properties of sinusoidal functions can provide insight into the characteristics of real-world situations they model.
    -   Data from real-world situations that demonstrate periodic behaviour can be used to determine the equations of sinusoidal models.

### Take It With You

A double Ferris wheel is two rotating wheels attached to opposite ends of an arm that also rotates. The centres of the two wheels are $18$ m apart. The arm is attached to the base of the wheel in the centre, $15$ m above the ground, and the arm rotates clockwise at $3$ revolutions per minute. Each of the two wheels has a radius of $5$ m, and rotates clockwise at $4$ revolutions per minute. The ride is $12$ minutes long.

[:material-image-outline: Figure: A double Ferris wheel (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-P4/double-ferris-wheel.svg){ .figure-link }

<small>Source: Ferris Wheel - Bezvershenko/iStock/Getty Images</small>

You board the ride at the bottom of a wheel when the arm is vertical.

<!-- -->

a.  Sketch a graph of your height above the ground during the ride.
b.  Write an equation to model your height above the ground during the ride.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Applications.

## Explore This 1

### Explore This 1

#### This review item is taken from* Modelling Data.

<div class="applet" style="aspect-ratio: 812 / 400"><iframe src="https://www.geogebra.org/material/iframe/id/tuvaxeqq/width/812/height/400/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tuvaxeqq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tuvaxeqq](https://ggbm.at/tuvaxeqq)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Modelling Data.

## Exercises

1.  A pebble is caught in the tread of a bicycle tire. The graph represents the height, in cm, of the pebble above the ground as the tire rotates at a constant rate.

    ![Time in seconds in on the horizontal axis. The function starts at (0, 50) and one cycle passes through the following key points: (1, 25), (2, 0), (3, 25), (4, 50).](../../../assets/cemc/exponential-and-trigonometric-functions/c0bf5369-Q1.svg)

    <!-- -->

    a.  What is the radius of the tire?
    b.  What does the period of the function represent in this situation?
    c.  Write an equation for the height of the pebble above the ground at time $t$.
    d.  What is the height of the pebble at $3.5$ seconds?

2.  The unit for measuring a person's blood pressure is millimetres of mercury or mm Hg.

    Suppose an individual person's resting blood pressure is modelled by the function $P\left(t\right)=100-20\cos\left(480t\right)$, where $t$ is the time in seconds.

    <!-- -->

    a.  Identify the amplitude, period, phase shift, and equation of axis of $P\left(t\right)$.
    b.  Sketch at least two cycles of the graph of $y=P\left(t\right)$.
    c.  Determine this individual's heart rate.

3.  The population of field mice fluctuates as the seasons change. In January 2019, the population in a particular location is at its yearly low of $200$ mice. In July, it typically rises to a peak of $500$ mice.

    <!-- -->

    a.  Assuming this cyclical pattern of the population repeats itself, write a sine equation that models the mice population as a function of the number of months since January 2019.
    b.  After $2$ years, an extraordinarily cold December causes the following January population to go down to $100$, and the following peak July population is $300$. Find a cosine equation that models this pattern.
    c.  Graph both of these functions on the same grid, starting at January 2019, and continuing for $5$ years.

4.  Five times each second, an electrical current alternates between $60$ V and $120$ V.

    <!-- -->

    a.  If the initial voltage is $120$ V, write a sine function that models the current.
    b.  If the initial voltage is $60$ V, write a cosine function to model the current.

5.  The number of hours of daylight (in most places in the world) fluctuates periodically as a sinusoidal function. For example, if the days of the year are numbered so that January 1<sup>st</sup> is Day $1$, and December 31<sup>st</sup> is day $365$, the number of daylight hours, $C(t)$, in a southern California town could be represented by $C(t)=2.4\sin\left(0.017t-1.378\right)+12$, where $t$ is the day number throughout the year.

    <!-- -->

    a.  Sketch the graph of this function for an interval of 5 years.

    b.  In a small town in southern Ontario, the maximum daily number of hours of sunlight was recorded to be $15.26$ hours on June 21<sup>st</sup>, and the minimum was recorded to be $9.06$ on December 21<sup>st</sup>. Which properties of a sine function model for this Ontario town, $O(t)$, will be

        <!-- -->

        i.  the same as that for $C(t)$?
        ii. different from that of $C(t)$?

    c.  Find a sine function model for the Ontario town, and then graph it on the same grid as in part a).

    d.  Do some research to determine why geographic location affects some parameters of sinusoidal models of the number of daylight hours. What will be different about locations in the southern hemisphere?

6.  A small windmill has its centre $6$ m above the ground and blades $2$ m in length. In a steady wind, the tip of one blade makes a complete rotation in $12$ seconds. During one minute of rotation, how long is the tip of one blade $7$ m or more above the ground?

7.  <!-- -->

    a.  The table shows the height of water in metres at Saint John, New Brunswick, Canada over a $24$-hour period beginning on June 19, 2019 at 15:00.

        |   |   |   |   |   |   |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | Time | 15:00 | 16:00 | 17:00 | 18:00 | 19:00 | 20:00 | 21:00 | 22:00 | 23:00 | 0:00 | 1:00 | 2:00 |
        | Height (m) | $7.3$ | $6.5$ | $5.4$ | $3.9$ | $2.5$ | $1.6$ | $1.6$ | $2.4$ | $3.8$ | $5.4$ | $6.8$ | $7.6$ |

        |   |   |   |   |   |   |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | Time | 3:00 | 4:00 | 5:00 | 6:00 | 7:00 | 8:00 | 9:00 | 10:00 | 11:00 | 12:00 | 13:00 | 14:00 |
        | Height (m) | $7.7$ | $7.0$ | $5.9$ | $4.4$ | $2.8$ | $1.5$ | $1.1$ | $1.6$ | $2.8$ | $4.3$ | $5.8$ | $6.9$ |

        <small>Source: 7 days Tidal Predictions - Saint John (#65) (Fisheries and Oceans Canada). (n.d.). Retrieved June 21, 2019 from https://www.waterlevels.gc.ca/eng/station?sid=65.</small>

        You are told that low tide occurred at exactly 9:00 on June 20, 2019, the height of high tide was $7.9$ m, and the tidal period is $12.4$ hours.

        Determine a sinusoidal model for $y$, the height of water $x$ hours after 15:00 on June 19, 2019.

    b.  Look up how to use graphing software or a graphing calculator to perform a sinusoidal regression in degrees. Compare the regression model to your answer in part a).

8.  [:material-image-outline: Figure: The river boat has a paddle wheel that is partially submerged in the water. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-06/ET2-06-EAS/RiverBoat.jpg){ .figure-link }

    <small>Source: River Boat - DanBrandenburg/E+/Getty Images</small>

    The paddle wheel on the river boat turns at a rate of $6$ revolutions per minute or rpm. The diameter of the wheel is $14$ m and the centre of the wheel is $3$ m above the surface of the water.

    You notice a piece of seaweed stuck to the edge of one of the paddles. The next time it appears out of the water, you start your stopwatch.

    <!-- -->

    a.  Sketch a graph showing the relationship between the height of the seaweed above the surface of the water, $y$, and the time on your stopwatch in seconds.
    b.  Write an equation for your graph in part a).

??? success "Answers"

    1.  <!-- -->

        a.  $25$ cm
        b.  The period represents how long it takes the tire to make one revolution.
        c.  $y=25\cos(90t)+25$, $t\ge 0$
        d.  $\dfrac{25}{\sqrt2}+25\approx42.68$ cm

    2.  <!-- -->

        a.  Amplitude: $20$; period: $0.75$ seconds; no phase shift; equation of axis is $y=100$
        b.  ![The function P of t = 100 minus 20 cos (480t) has a cycle consisting of the following key points (0, 80), (0.1875, 100), (0.375, 120), (0.5625, 100), (0.75, 80).](../../../assets/cemc/exponential-and-trigonometric-functions/38185183-Q2b.svg)
        c.  $80$ beats per minute

    3.  <!-- -->

        a.  $y=150\sin\left(30\left(t-3\right)\right)+350$, $x\ge0$
        b.  $y=-100\cos\left(30x\right)+200$, $x\ge24$
        c.  ![The function y = 150 sin bracket 30 times quantity t minus 3 end bracket all plus 350 is shown for t between 0 and 24. At t = 24, an open dot is shown. Then the function y = negative 100 cos (30t) + 200 has a filled dot at t = 24 and continues onward.](../../../assets/cemc/exponential-and-trigonometric-functions/0a443fe5-Q3c.svg)

    4.  <!-- -->

        a.  $y=30\sin\left(1800\left(t+0.05\right)\right)+90$
        b.  $y=-30\cos\left(1800t\right)+90$ or $y=30\cos\left(1800\left(t-0.1\right)\right)+90$

    5.  <!-- -->

        a.  ![The function C of t = 2.4 sine of quantity 0.017t minus 1.378 all plus 12.](../../../assets/cemc/exponential-and-trigonometric-functions/b119c99a-Q5-1.svg)

        b.  <!-- -->

            i.  The period will be the same (the same number of days in a year for both places – rotation of the Earth), and the phase shift will be the (same dates for maximum and minimum numbers of daylight hours for all locations in the northern hemisphere). The average number of hours (axis) of daylight over the course of a year will also be constant.
            ii. The amplitude is the only property that will be different. This makes sense, because the further north you are from the equator , the longer the days are in the summer and the shorter the days are in the winter.

        c.  $O(t)=3.1\sin(0.017t-1.378)+12.16$

            ![The function C of t = 2.4 sine of quantity 0.017t minus 1.378 all plus 12 and the function O of t = 3.1 sine of quantity 0.017t minus 1.378 all plus 12.16. The functions are very similar except O of t has a larger amplitude than C of t.](../../../assets/cemc/exponential-and-trigonometric-functions/50852193-Q5-2.svg)

        d.  Most properties will be the same in the southern hemisphere except for the fact that the maximum hours of sunlight will be in December and the minimum in June. Graphically, this can be shown by either translating the function half a year (about $187$ days) to the left or the right, or by reflecting the graph in line $y=12$.

    6.  $20$ seconds

    7.  <!-- -->

        a.  $y=-3.4\cos\left(\dfrac{900}{31}\left(x-18\right)\right)+4.5$
        b.  Answers may vary. A possible cosine regression result is $y=-3.16\cos\left(28.76\left(x-68.08\right)\right)+4.58$.

    8.  <!-- -->

        a.  ![Beyond, (0,0), (10, 0), and (20, 0), the unlabelled function does not appear to have integer values for any other key points.](../../../assets/cemc/exponential-and-trigonometric-functions/a946a02e-Q8a.svg)
        b.  $y=7\sin\left(36\left(x-0.705\right)\right)+3,~x\ge0$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Rewriting the function $P\left(t\right)=100-20\cos\left(480t\right)=-20\cos\left(480t\right)+100$, we can see

            <!-- -->

            -   $a=-20$,
            -   $b=480$,
            -   $h=0$, and
            -   $k=100$.

            The amplitude is $\lvert a\rvert=\lvert -20\rvert=20$.

            The period, in seconds, is $\dfrac{360}{\lvert b\rvert}=\dfrac{360}{480}=\dfrac34=0.75$.

            Since $h=0$, there is no phase shift.

            The equation of axis is $y=k$ or $y=100$.

        b.  ![The function P of t = 100 minus 20 cos (480t) has a cycle consisting of the following key points (0, 80), (0.1875, 100), (0.375, 120), (0.5625, 100), (0.75, 80).](../../../assets/cemc/exponential-and-trigonometric-functions/38185183-Q2b.svg)

        c.  An individual's heart rate is measured in beats per minute or bpm. This means that we need to determine the number of cycles that occur in one minute or $60$ seconds.

            Since the period of one cycle is $0.75$ seconds, then the heart rate is $60\div 0.75=80$ bpm.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The amplitude is $\dfrac{120-60}2=30$ V and the average current is $\dfrac{120+60}2=90$ V.

            Since there are $5$ cycles per second, the resulting period is $0.2$ s, so $b=\dfrac{360}{0.2}=1800$.

            If the initial voltage is at the maximum value of $120$ V, it means the base sine function has been shifted to the left by one-quarter of a cycle or by $\dfrac14\left(0.2\right)=0.05$ s.

            A model sine function could be $y=30\sin\left(1800\left(t+0.05\right)\right)+90$.

        b.  A model cosine function would have the same amplitude, period, and axis as the model sine function we found in part a).

            If the initial voltage is at the minimum value of $60$ V, it could mean that the base cosine function has been reflected in the $x$-axis, so $a\lt0$.

            A model cosine function could be $y=-30\cos\left(1800t\right)+90$.

            Alternately, the initial voltage is at the minimum value of $60$ V, could mean that the base cosine function has been shifted to the right by half a cycle or $\dfrac12\left(0.2\right)=0.1$ s. In this case, a model cosine function could be $y=30\cos\left(1800\left(t-0.1\right)\right)+90$.

    5.  There is no solution provided for this question.

    6.  **Solution 1 — Function Approach**

        Since the windmill completes one rotation in $12$ seconds, it will complete $5$ revolutions in one minute. If we can determine how long a blade tip is at a height of $7$ m or more in the first revolution, we will be able to answer the question.

        First, we will find a function to model the blade tip's height, $H$ in metres, after $t$ seconds of rotation. To use a sine function model with no phase shift, we will assume that the blade tip begins its rotation upwards at a height of $6$ m when $t=0$. (Alternatively, to use a cosine function model with no phase shift, we could assume that the blade tip begins its rotation downwards at a height of $8$ m when $t=0$.)

        From the given information, we will use $a=2$, $b=\dfrac{360}{12}=30$, and $k=6$. The model function is $H=2\sin\left(30t\right)+6$.

        To find when the height of the tip is $7$ m, we need to solve for $t$ in the equation:

        $$
        \begin{align*} 7&=2\sin\left(30t\right)+6\\1&=2\sin\left(30t\right)\\\dfrac12&=\sin\left(30t\right)\end{align*}
        $$

        For the base sine function cycle where $0\le t\lt 360$, we know $\sin(30)=\dfrac12$ and $\sin(150)=\dfrac12$. So $30t=30$ and $t=1$ or $30t=150$ and $t=5$. During the first revolution, the blade tip has a height of $7$ m or more from $1$ second to $5$ seconds or for a duration of $4$ seconds.

        Therefore, during one minute of rotation, a blade tip has a height of $7$ m or more for $5\times4=20$ seconds.

        **Solution 2 — Physical Features Approach**

        Let's draw a picture of the windmill to visualize the problem.

        **![A windmill is drawn with an axis 6 metres above the ground, and a blade length of 2m. A horizontal line is drawn 7m above the ground.](../../../assets/cemc/exponential-and-trigonometric-functions/0fc7e921-Q6-1.svg)**

        Connecting the points of the windmill's path where the height is $7$ m to the centre of the windmill, we can construct a right triangle with the horizontal axis of the windmill.

        **![A windmill is drawn with an axis 6 metres above the ground, and a blade length of 2m. A horizontal line is drawn 7m above the ground. A right triangle is drawn with hypotenuse from the axis of the windmill to the points where the blade tips cross the horizontal line at 7m.](../../../assets/cemc/exponential-and-trigonometric-functions/ff76bb48-Q6-2.svg)**

        Since the length of the blades are $2$ m, then $\sin\left(\theta\right)=\dfrac12$ and $\theta=30^\circ$. Using the symmetry of the circle and supplmentary angles, the angle while the blade tip is $7$ m or higher is $180^\circ-30^\circ-30^\circ=120^\circ$. This is one-third of one revolution so the blade tip is $7$ m or higher one-third of the time or $\dfrac13\left(60\right)=20$ seconds.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  We know centre of the paddle wheel is $3$ m above the water's surface and the wheel has a radius of $7$ m. The axis of the graph is $y=3$, the maximum value is $10$ and the minimum value is $-4$.

            The graph starts at the point $\left(0,0\right)$. The wheel turns at a rate of $6$ rpm so the period is $60\div 6=10$ seconds and the point $\left(10,0\right)$ is also on the graph.

            ![Beyond, (0,0), (10, 0), and (20, 0), the unlabelled function does not appear to have integer values for any other key points.](../../../assets/cemc/exponential-and-trigonometric-functions/a946a02e-Q8a.svg)

        b.  From part a), we know $a=7$, $b=360\div10=36$, and $k=3$ so the equation is $y=7\sin\left(36\left(x-h\right)\right)+3,~x\ge0$.

            We will use the point $\left(0,0\right)$ to solve for $h$. From the graph, we can assume that $0\lt h\lt 5$.

            $$
            \begin{align*} y&=7\sin\left(36\left(x-h\right)\right)+3\\0&=7\sin\left(36\left(0-h\right)\right)+3\\7\sin\left(-36h\right)&=-3\\\sin\left(-36h\right)&=\dfrac{-3}{7}\\-36h&=\sin^{-1}\left(\dfrac{-3}{7}\right)\\-36h&=-25.3769\ldots\\h&=0.7049\ldots\end{align*}
            $$

            Therefore, an approximate equation is $y=7\sin\left(36\left(x-0.705\right)\right)+3,~x\ge0$.
