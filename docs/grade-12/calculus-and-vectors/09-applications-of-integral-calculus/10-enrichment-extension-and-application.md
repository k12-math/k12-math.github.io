---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/382"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  *Find the Areas*

    <!-- -->

    a.  Interpret each of the given integrals as the area of a region in the $xy$-plane. Sketch the region, labelling the boundary curves, their $x$- and $y$-intercepts (if any), and points of intersection. (Note that multiple answers are possible.)

        <!-- -->

        i.  $\displaystyle \int \left( \dfrac{\pi^2}{16} + 1 - x^2 - \tan(x) \right) dx$, setting $x = 0$ as the boundary on the left.
        ii. $\displaystyle \int \left( \cos{\left( \dfrac{\pi}{2}x \right)} - x^2 + 1 \right) ~ dx$

    b.  For each part, the three curves given form the boundaries of one or more regions in the plane. Draw a clearly labelled sketch and find the total area of the region(s) enclosed in each part.

        <!-- -->

        i.  $y = \sin(\pi x)$, $y = x(x - 1)$, and $x = \frac{3}{2}$
        ii. $y = 1 - \left\lvert x \right\rvert$, $y = \ln{\left\lvert x \right\rvert}$, and $y = -\ln(2)$
        iii. $y = \cos(2x)$, $y = \tan(x) - 1$, and $x = -\frac{\pi}{4}$

2.  *Areas with a Twist*

    <!-- -->

    a.  Find the area bounded by the curves $y = \frac{3}{2} \sqrt{x} - 2$, $y^2 = x + 4$, and $y = -\frac{1}{4}x + 2$ in the following two ways, sketching a graph for each.

        <!-- -->

        i.  Divide the region into two regions, one on each side of the $y$-axis, each of which can be written as $\{ (x, y) \mid g(x) \leq y \leq f(x), a \leq x \leq b \}$.
        ii. Divide the region into two regions, one on each side of the line $y = 1$, each of which can be written as $\{ (x, y) \mid g(y) \leq x \leq f(y), c \leq y \leq d \}$.

    b.  Find the area bounded by the curves $x = -\sqrt{2 - y^2}$, $x = \sin{\left( \dfrac{\pi}{2} y \right)}$, and $y = 1$. (Hint: The integral $\displaystyle \int \sqrt{a^2 - y^2} ~ dy$ can be found using the trigonometric substitution $y = a\sin(u)$, and applying the identity $\cos^2(u) = \dfrac{1}{2} \big( 1 + \cos{(2u)} \big)$).

3.  *Sketching and Interpreting Antiderivatives*

    <!-- -->

    a.  ![](../../../assets/cemc/calculus-and-vectors/533e49b3-exercise3a.png)

        In the graph shown, the curve $f'(t)$ has roots at $t_1$, $t_2$, and $t_3$, where $0 \lt t_1 \lt t_2 \lt t_3$, and has domain $x \in \left[0, t_4 \right]$.

        $f'(t)$ is negative on $\left( t_1, t_2 \right)$, and positive everywhere else on its domain (excluding its zeros).

        $f'(t)$ attains a local maximum in the intervals $\left( 0, t_1 \right)$ and $\left( t_2, t_3 \right)$, and a local minimum on the interval $\left( t_1, t_2 \right)$.

        The regions formed between $f'(t)$ and $t = 0$ are shaded; each has an area of $1$ square unit.

        Assuming $f(0) = 0$, sketch a qualitative graph of $f(t)$ using the graph of $f'(t)$, making sure to note any critical points and points of inflection.

    b.  ![](../../../assets/cemc/calculus-and-vectors/9b5326a8-exercise3b.png)

        Tommy loves to play with the taps in the bathtub. At time $t = 0,$ he puts the plug into the empty tub and turns on the tap, allowing water to flow into the empty tub at a constant rate of $l$ litres per minute, as modelled in the graph shown, where $V'(t)$ is rate at which water flows in or out of the tub at time $t$.

        After $10$ minutes pass, he pulls the plug, but leaves the tap on. At first, water flows out of the tub at a rate of $2l$ litres per minute. The outflow rate depends, however, on the depth of the water in the tub, so as time passes, the outflow rate decreases and less water flows out per minute. After another $10$ minutes pass, Tommy notices that the water level in the tub has become constant. His observations are shown graphically by the portion of $V'(t)$ between $t = 10$ and $t = 20$ (a concave down segment starting at $(10, -2l)$ and ending at $(20, 0)$), and the portion of $V'(t)$ for $t \gt 20$ (a horizontal line coincident with $t = 0$).

        Using this information, sketch a qualitative graph of $V(t)$, the volume of water in the tub at time $t$, measured in litres. Note and explain any critical points or points of inflection.

    c.  ![A graph decreases from the point (0, v0) to t1, jumps under the x-axis and increases from t1 to t2, then jumps above the x-axis and decreases from t2 to the point (t3,0) with the interval between pairs of points increasing from left to right .](../../../assets/cemc/calculus-and-vectors/058c7370-exercise3c.png)

        Kevin likes to shoot pool and practises a lot on his father's basement table.

        One of his favourite trick shots is to set a ball in the middle of the table, at time $t = 0$, and shoot it with speed $v_0$ so that it banks off one side of the table (occuring at time $t = t_1$), reverses direction, hits the side opposite the first (occuring at time $t = t_2$), reverses direction again, and then finally slows to a stop (at time $t = t_3$), at the exact same spot where he first placed it, in the middle of the table.

        This sequence of events is illustrated visually in the graph shown.

        Suppose that the ball bounces off the sides instantaneously (but suffers a loss of speed), and that the ball's displacement, $s(t)$, is measured such that the direction it travelled initially after first being hit, is set to positive. Given that $s(0) = 0$, sketch a qualitative graph of the displacement $s(t)$, and explain why $s(t_2) = -s(t_1)$.

4.  *By Design...*

    <!-- -->

    a.  ![The leaf motif is symmetric about the line x=y](../../../assets/cemc/calculus-and-vectors/612160de-exercise4a.png)

        A square tile is being designed to have a leaf motif. The leaf has been placed on the xy-plane, as shown. The part of the leaf which meets the stem (not shown) is placed at the origin; the bottom edge of the leaf lies along the curve $y = x^n$, for some integer $n \gt 1$; the upper edge of the leaf lies on the curve $y = x^p$.

        If the area between $y = x$ and the lower edge of the leaf is denoted as $A_1$, and the area between $y = x$ and the upper edge of the leaf is denoted as $A_2$, what should the value of $p$ be, in terms of $n$, so that $A_1 = A_2$?

    b.  ![Both leaves are symmetric about the line x=y](../../../assets/cemc/calculus-and-vectors/7c0fd5c2-exercise4b.png)

        In a slightly more complicated variation of the design from part a), a leaf formed from the region between $y = \sqrt{x}$ and $y = x^2$ on $[0, 1]$ is overlaid on top of another, larger leaf formed from the region between $y = x^p$ and $y = x^n$ on $[0, 1]$, as shown. The line $y = x$ divides both the larger and smaller leaves into halves of equal area, and thus $p$ can be expressed in terms of $n$.

        If the area of the region outside the smaller leaf but within the larger leaf is equal to the area of the region inside the smaller leaf, what should the value of $n$ be?

5.  *Radial Variation...*

    ![](../../../assets/cemc/calculus-and-vectors/ed5bdcc8-exercise5.png)

    When a function varies with the distance $r$ from a fixed point $O$, a different sort of area element is useful for modelling the area calculation — namely, an annulus (ring) of thickness $\Delta{r}$.

    Consider a problem posed on a disc of radius $a$. To find the area $\Delta{A}$ of the shaded annulus shown, imagine extracting the annulus, cutting it, and then unrolling it to produce a thin linear strip of length $2\pi r$ (the circumference of the circle surrounded by the annulus), where $r$ is the distance from the inner side of the annulus to the centre of the disk. The height of this strip will be the thickness of the annulus, which is $\Delta{r}$. Thus,

    $$
    \Delta{A} \approx 2\pi r \Delta{r}
    $$

    This approximation will become more and more accurate as $\Delta{r}$ goes to $0$.

    Now, suppose that some bacteria are contained in a liquid placed in a circular dish of radius $a = 5$ cm. The distribution of bacteria throughout the dish is not uniform; the population is more heavily concentrated near the centre of the dish. The exact concentration of bacteria within a circle of radius $r$ is given by

    $$
    \rho(r) = \dfrac{300}{5 + r^2} ~ \text{bacteria/cm}^2
    $$

    <!-- -->

    a.  Use the annulus technique for finding areas to find the total population $P$ of the bacteria in the dish.

        (Hint: Assume that the population density throughout $\Delta{A}$ is $\rho(r)$).

    b.  Find the average density of bacteria, $\rho_{\text{avg}} = \dfrac{P}{\text{area of dish}}$.

    c.  The area of the dish within $r = 3$ cm is $9 \pi$ cm<sup>2</sup>. Is the number of bacteria within $3$ cm of the centre of the dish equal to $9\pi \rho_{\text{avg}}$? Why, or why not?

6.  *Volumes...*

    <!-- -->

    a.  ![](../../../assets/cemc/calculus-and-vectors/51e4893f-exercise-solution6a.png)

        A sphere of radius $b$ can be thought of as the solid of revolution of the circle $x^2+y^2=b^2$ about the $y$-axis. If a vertical cylindrical hole of radius $a$ cm, where $a \lt b$, is removed from the centre of this sphere, the resulting solid forms a model for a wedding ring. (A cross-section of the ring is highlighted in the diagram and has height $\Delta y$.) Note that the upper-most point on the ring is given by the point $(a, \sqrt{b^2-a^2})$ and the height of the ring is given by $H = 2\sqrt{b^2 - a^2}$.

        If the volume of the solid (i.e., the wedding ring) is $k \pi$ cm<sup>3</sup>, and the height of the cylindrical hole is $H = 1.2$ cm, what is the value of $k$?

    b.  When felling a large tree, safety considerations require an initial notch to be cut first to control the direction of fall.

        Suppose we have a cylindrical trunk, whose exterior surface can be described using the equation $x^2 + z^2 = 15^2$ (i.e., a cylinder of radius $15$). A notch is cut into the cylinder, the shape of which can be described as the region bounded by the plane $y = x$, $y = 0$ and the cylinder, as shown.

        ![A vertical slice in the notch is a rectangular prism whose bottom-right vertex is at the point (x, 0, z) which lies on edge of the cylinder.](../../../assets/cemc/calculus-and-vectors/8043869a-exercise-solution6b.png)

        Using vertical slices of height $y$, length $2z$, and width $\Delta{x}$ to approximate the volume $\Delta V$ of a typical slice of the wood removed, show that the total volume $V$ of the wood removed by the notch is equal to $2250$ cm<sup>3</sup>.

7.  *How to Shape a Clepsydra*

    ![](../../../assets/cemc/calculus-and-vectors/380ace4e-exercise7.png)

    Water clocks are among the earliest instruments used for measuring time. The simplest types of water clocks were specially-shaped bowls, called *clepsydras*, which had a tiny hole for outflowing water. They were used as early as 1600 BCE in Babylon and Egypt, and possibly even earlier in India and China.

    The basic principle behind their operation was that water should exit the bowl through the outflow hole at a rate that would make the water level in the bowl decrease at a constant rate. Markings, which were evenly spaced vertically along the inside wall of the bowl, would denote equal time intervals, which could be measured as the water level sank past them.

    In this problem, the goal is to find an appropriate shape for the bowl that will give it these properties. Note that we can envision the bowl as a surface of revolution of some curve, $x = f(y)$, about the $y$-axis, as shown, with a small cylindrical hole of area $A$ located dead centre in the bottom face of the bowl. Thus this hole will be positioned at the origin.

    Consider a small time interval, $\Delta t$, during which a volume of water, $\Delta V$, exits the bowl through the small hole. This same volume must also be equal to the volume of water lost at the surface of the water in the bowl.

    <!-- -->

    a.  Assume that the volume, $\Delta{V}$, of the exiting water can be represented as a cylindrical column with cross-sectional area $A$ (the area of the hole). If $v$ is the velocity at which the water exits the bowl, then over a period of time, $\Delta{t}$, the height of the cylindrical column will be $v\Delta{t}$.

        Explain why these assumptions imply that $\pi x^2 \Delta{y} \approx Av \Delta{t}$, where $x$ is the radius of the circle formed by the surface of the water in the bowl and $\Delta y$ is the change in the level over time $\Delta t$. Then use this relation to find $\dfrac{dy}{dt}$.

    b.  If one treats each droplet of water exiting the clepsydra as a single object falling freely under the influence of gravity (disregarding air resistance), then a physical concept known as *conservation of energy* implies that its velocity upon leaving the hole will be

        $$
        v = \sqrt{2gy}
        $$

        where the constant $g$ is the gravitational acceleration at the surace on the earth, and $y$ is the height of the water level in the bowl, measured from the bottom, at the moment the droplet leaves the hole (this fact is known as *Toricelli's Law*).

        Assuming that the height of the water level in the clepsydra is falling at a constant rate $c$, show that the shape of the cross-sectional curve, formed by intersecting the $xy$-plane and the clepsydra, is of the form $y = kx^4$ for some constant $k$. Hence, determine an explicit equation for $x = f(y)$.

        Note: Experiments have shown that this model is not quite exact, since frictional/air resistance effects have been ignored. However, water clocks in various forms have been used historically, right up until the invention of the more accurate pendulum clocks.

8.  *Math Quilts*

    Sarah and Neema are sewing quilt motifs inspired by geometric shapes.

    ![](../../../assets/cemc/calculus-and-vectors/15f6551b-exercise8-1.png)

    Sarah's motif uses eight copies of the closed curve

    $$
    x^{\frac{2}{3}} + y^{\frac{2}{3}} = a^{\frac{2}{3}}
    $$

    called an *astroid*, in whole or in parts, where $a$ is a positive constant, as shown. Note that the astroid is a shape consisting of four identical pieces, but in different orientations.

    ![](../../../assets/cemc/calculus-and-vectors/de7677e8-exercise8-2.png)

    The five whole copies of astroids that Sarah used are shown in bolded red in the motif. The exterior boundary consists of twelve pieces, each one quarter of an astroid (shown in unbolded blue in the motif) — this results in a total of three whole curves, bringing the total number of copies to eight.

    ![](../../../assets/cemc/calculus-and-vectors/a210e4fe-exercise8-3.png)

    Neema, on the other hand, creates her motif using circles of radius $6$ cm. She begins by sewing four circles such that each circle is tangent to exactly two other circles. Then, she sews a fifth circle passing through the four points of tangency formed by the first four circles. These are highlighted in bolded red in the diagram shown.

    Neema then uses twelve quarter circles to form the remainder of the motif; these are shown in unbolded blue in the diagram. All in all, this results in a total of eight circles being used to create her motif.

    Now, both Sara and Neema want to outline every curve in their design using a particular type of satin cord. If each girl is given exactly the same length of cord, what should be the value of $a$ so that this is possible?

9.  *Coming to a Stop...*

    <!-- -->

    a.  A turntable is switched off at $t = 0$, gradually slowing to a stop after some time. Suppose that a vinyl record on the turntable makes exactly one complete revolution before coming to a stop.![Theta represents the angle between the arm and a point on the record that was under the arm at t=0](../../../assets/cemc/calculus-and-vectors/78cba5e5-exercise9a.png)

        If the record's rotation slows according to the differential equation (DE)

        $$
        \dfrac{d\theta}{dt} = 1 - \dfrac{t}{k}~\text{radians per second}
        $$

        what is the value of the positive constant, $k$?

        (Hint: At what time, $t$, does the record stop turning?)

    b.  A police officer measures skid marks $50$ metres long at the scene of an accident. If the skidding car slowed with a constant deceleration of $-4$ m/s<sup>2</sup>, and came to rest just as it hit the other car (and thus coming to an immediate, complete stop), was the driver exceeding the $60$ km per hour speed limit at the time the brakes were applied?

10. *Bacterial Invasion*

    Left untouched, $y(t)$, the number of bacteria in a certain organism at time $t$, will grow at an exponential rate.

    Suppose that a dose of antibiotics are administered at time $t = 0$, and that the amount of antibiotics, $x(t)$, in the organism increases linearly according to the equation $x(t) = ct$, where $c$ is a positive constant and $t \geq 0$.

    It is observed that the antibiotic destroys the bacteria at a rate jointly proportional to the number of bacteria and the amount of antibiotic present.

    <!-- -->

    a.  Explain briefly why the differential equation

        $$
        \dfrac{dy}{dt} = k_1 y - k_2xy
        $$

        is an appropriate model for this situation, where $k_1$ and $k_2$ are positive constants.

    b.  Simplifying the differential equation from part a) by substituting $x(t) = ct$ and defining $a = \dfrac{k_2c}{k_1}$ reduces the differential equation to

        $$
        \dfrac{dy}{dt} = k_1y(1 - at)
        $$

        Given that $y(0) = y_0 \gt 0$, solve this separable DE for $y(t)$.

    c.  Show that the solution obtained in part b) predicts the following behaviour for the bacteria population $y(t)$:

        <!-- -->

        -   It will grow until reaching its peak at a certain time $t^*$, then
        -   it will decrease to its original level $y_0$ by $t = 2t^*$, and then
        -   it will eventually die off as $t$ becomes very large.

11. *Freefall - almost!*

    Dropping a stone without a parachute off the edge of a cliff will result in a force of air resistance proportional to $v^2$, rather than a linearly proportional force $kv$.

    A $100$ g stone is dropped, from rest, off the edge of a very tall cliff at time $t = 0$. It plummets straight down towards the sea below, with its displacement, $y$, measured in a coordinate system that sets the downward direction to be positive. The gravitational force acting on the stone is equal to $0.98$ N, and the air resistance is of magnitude $0.02v^2$, acting in an upwards (negative) direction. By Newton's law of motion, then, its velocity will satisfy the equation

    $$
    0.1 \dfrac{dv}{dt} = 0.98 - 0.02v^2
    $$

    where $v(0) = v_0$ m/s.

    <!-- -->

    a.  Noting that $\dfrac{dv}{dt} = 0.2(49 - v^2)$, use a computer algebra system to sketch the direction field for $0 \leq v \leq 10$, as well as some typical solutions, including those for which $v(0) = 0$, $2$, $5$, $7$, and $10$.

        What does your sketch reveal about the terminal velocity, $v_T = \displaystyle \lim_{t \to \infty} ~ v(t)$, of the stone?

    b.  Assuming $v(0) = 0$, solve the differential equation set by Newton's law of motion, noting the identity

        $$
        \dfrac{1}{a^2 - v^2} = \dfrac{1}{2a} \left( \dfrac{1}{a - v} + \dfrac{1}{a + v} \right)
        $$

        Hence, verify the prediction from part a) about $v_T$.

        Note: Be careful when using absolute values.

    c.  Show that the solution from part b) can be rewritten as

        $$
        v(t) = \dfrac{dy}{dt} = 7 \left( 1 - \dfrac{2e^{-2.8t}}{1 + e^{-2.8t}} \right)
        $$

        Then, noting that $y(0) = 0$, find a formula for the downward displacement of the stone, $y(t)$, and show that it reaches sea level, $y = 140$ m, approximately $20.5$ seconds after it was dropped.

12. *Hot Pot, Cool Air*

    A cream soup is heated over low heat so that it does not boil, but instead slowly approaches a temperature of $80^{\circ}$ C over time. The temperature $T$ of the soup depends on two interactions: heat gained from the pot (which is maintained at a constant temperature $T_{\text{pot}}$ by the stove top), and heat lost to the surrounding air, which has temperature $T_{\text{air}}$ (assume that this remains constant, i.e., the temperature transfer from the soup to the air does not result in any significant change of air temperature).

    <!-- -->

    a.  Newton's law of cooling gives the following differential equation for $T(t)$ (temperature as a function of time):

        $$
        \dfrac{dT}{dt} = - k_1 \left( T - T_{\text{air}} \right) - k_2 \left( T - T_{\text{pot}} \right)
        $$

        where $k_1$ and $k_2$ are positive constants.

        Simplify the differential equation so that it can expressed using two constants, rather than four.

    b.  Given that $T(0) = 20^{\circ}$ C, $T(10) = 40^{\circ}$ C , and $T(t) \to 80^{\circ}$ C as $t \to \infty$, solve the DE and find the value of the two constants specified in part a). It is not necessary to specify the units of the constants.

    c.  Assume that the results from part b) measure time in minutes. If the soup is to be served when it is at a temperature of $60^{\circ}$ C, how long should one wait (in minutes) before serving it?

13. *Don't Cry Over Spilled Tea*

    <!-- -->

    a.  A sphere of radius $r$ and centre $(0, r)$ can be thought of as the solid of rotation of a circle

        $$
        x^2 + (y - r)^2 = r^2
        $$

        about the $y$-axis.\
        ![The plane y=h intersects the y axis at the point (0,h).](../../../assets/cemc/calculus-and-vectors/bcca1077-exercise13a.png)

        <!-- -->

        i.  Find the volume, $V_{\text{cap}}$, of the “cap” of the sphere above the plane $y = h$, using slices of thickness $\Delta{y}$, as shown in the diagram.
        ii. What is the volume, $V_{\text{rem}}$, of the remaining portion of the sphere lying below $y = h$?

    b.  A small child accidentally tosses a plastic toy ball of radius $5$ cm into their grandmother's mug of tea, which is shaped like an inverted frustum (cone with tip cut off) with height $9$ cm, base radius $3$ cm, and top opening radius $6$ cm. The inverted frustum is centred around the $y$-axis, with its base centred at the origin.

        ![The top-right part of the tea mug is located at the point (6,9). Point D is located at the top of the ball and point E is located at the bottom of the ball.](../../../assets/cemc/calculus-and-vectors/f649cdeb-exercise13b.png)

        The ball comes to rest in the mug, with centre at $C~(0, c)$, and is tangent to the mug at points $A~(a, b)$ and $B~(-a, b)$, as shown. As it settles, some of the tea is displaced from the mug and spills on the table.

        <!-- -->

        i.  Determine the coordinates of $A~(a, b)$ and $C~(0, c)$.
        ii. Determine how much tea was spilled by the ball.

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  Answers may vary. One possible interpretation is with boundary curves $y = 1 - \tan(x)$ and $y = x^2 - \dfrac{\pi^2}{16}$, with intersection points at $(0, 1)$, $\left( \frac{\pi}{4}, 0 \right)$, and $\left( 0, -\frac{\pi^2}{16} \right)$, as shown.

                ![](../../../assets/cemc/calculus-and-vectors/f60ec676-answer1ai-1.png)

            ii. Answers may vary. One possible interpretation is with boundary curves $y = \cos\left( \dfrac{\pi}{2} x \right)$ and $y = x^2 - 1$, with intersection points at $(0, 1)$, $(1, 0)$, $(0, -1)$, and $(-1, 0)$, as shown.

                ![](../../../assets/cemc/calculus-and-vectors/b56e65c6-answer1aii.png)

        b.  <!-- -->

            i.  The area bounded by $y = \sin(\pi x)$, $x = \frac{3}{2}$, and $y = x(x - 1)$, intersecting at $(0, 0)$, $(1, 0)$, $\left( \tfrac{3}{2}, \tfrac{3}{4} \right)$, and $\left( \tfrac{3}{2}, -1 \right)$, is $\dfrac{1}{3} + \dfrac{3}{\pi} \approx 1.29$.

                ![](../../../assets/cemc/calculus-and-vectors/6ed301e2-answer1bi.png)

            ii. The area bounded by $y = 1 - \left\lvert x \right\rvert$, $y = \ln \left\lvert x \right\rvert$, and $y = -\ln(2)$, intersecting at $(1, 0)$, $(-1, 0)$, $\left( -\tfrac{1}{2}, -\ln(2) \right)$, and $\left( \tfrac{1}{2}, -\ln(2) \right)$, is $2$.

                ![](../../../assets/cemc/calculus-and-vectors/4e90891f-answer1bii.png)

            iii. The area bounded by $y = \cos(2x)$, $y = \tan(x) - 1$, and $x = -\tfrac{\pi}{4}$, intersecting at $\left( -\tfrac{\pi}{4}, 0 \right)$, $\left( \tfrac{\pi}{4}, 0 \right)$, and $\left( -\tfrac{\pi}{4}, -2 \right)$, is $1 + \dfrac{\pi}{2} \approx 2.57$.

                ![](../../../assets/cemc/calculus-and-vectors/971fcf88-answer1biii.png)

    2.  <!-- -->

        a.  Area is $\dfrac{50}{3}$

            <!-- -->

            i.  Below is the graph of the region bounded by the three curves given in the question, over the interval $[-4, 4]$, defined by

                $$
                \left\{ (x, y) \mid -\sqrt{x + 4} \leq y \leq \sqrt{x + 4}, -4 \leq x \leq 0 \right\}
                $$

                and

                $$
                \left\{ (x, y) \mid \tfrac{3}{2}\sqrt{x} - 2 \leq y \leq -\tfrac{1}{4}x + 2, 0 \leq x \leq 4 \right\}
                $$

                ![](../../../assets/cemc/calculus-and-vectors/159868fa-answer-solution2ai.png)

            ii. Below is the graph of the region bounded by the three curves given in the question, defined by

                $$
                \left\{ (x, y) \mid y^2 - 4 \leq x \leq \dfrac{(2y + 4)^2}{9}, -2 \leq y \leq 1 \right\}
                $$

                and

                $$
                \left\{ (x, y) \mid y^2 - 4 \leq x \leq 8 - 4y, 1 \leq y \leq 2 \right\}
                $$

                ![](../../../assets/cemc/calculus-and-vectors/705d50b5-answer-solution2aii.png)

        b.  The area of the region bounded by the three curves $x = -\sqrt{2 - y^2}$, $y = 1$, and $x = \sin{\left( \tfrac{\pi}{2} y \right)}$, is $1 + \dfrac{\pi}{2}$.

            ![](../../../assets/cemc/calculus-and-vectors/901b2508-answer-solution2b.png)

    3.  <!-- -->

        a.  ![](../../../assets/cemc/calculus-and-vectors/18ddbfc1-answer3a.png)

            Graph of $f(t)$ has:

            <!-- -->

            -   zeros at $t = 0, t_2$
            -   local maximum at $t = t_1$
            -   local minimum at $t = t_2$
            -   points of inflection at $t = t_1^* \lt t_1$, $t = t_2^* \in \left( t_1, t_2 \right)$, $t = t_3$\
                (Note that $t_3$ is a “horizontal” point of inflection, since $f'( t_3 ) = 0$ and $f'(t)$ is positive to the left and right of $t_3$)
            -   points of inflection at $t=t_1^* \lt t_1, t=t_2^*$ in the interval $(t_1 , t_2)$, and $t=t_3^*$ in the interval $(t_2 , t_3)$. (Note that there is a further inflection point at $t=t_3$; it is a horizontal inflection point, since $f''(t_3)=0$ and the concavity changes from downward to upward at $t_3$, but while $f'(t_3)=0$, $f'(t)$ does not change sign at $t_3$.)
            -   increasing from $0$ to $t_1$ and from $t_2$ to $t_4$
            -   decreasing from $t_1$ to $t_2$

        b.  ![](../../../assets/cemc/calculus-and-vectors/8e78c9c4-answer3b.png)

            Graph of $V(t)$:

            <!-- -->

            -   has a zero at $t = 0$
            -   has corner cusp/global maximum at $t = 10$
            -   is linearly increasing from $t = 0$ to $t = 10$
            -   is decreasing for $t \gt 10$
            -   is horizontal $(V = k \gt 0)$ for $t \gt 20$

        c.  ![](../../../assets/cemc/calculus-and-vectors/7fe66349-answer3c.png)

            Graph of $s(t)$:

            <!-- -->

            -   has zeros at $t = 0, t = t^* \in \left( t_1, t_2 \right), t = t_3$
            -   has corner cusp/global maximum at $t = t_1$
            -   has corner cusp/global minimum at $t = t_2$
            -   is increasing from $t = 0$ to $t = t_1$ and from $t = t_2$ to $t = t_3$
            -   is decreasing from $t = t_1$ to $t = t_2$
            -   integral of $s(t)$ from $t = 0$ to $t^*$ is equal in magnitude and opposite in sign to integral of $s(t)$ from $t = t^*$ to $t = t_3$
            -   area under curve of $s(t)$ from $t = 0$ to $t^*$ is equal to area of curve above $s(t)$ from $t = t^*$ to $t = t_3$

    4.  <!-- -->

        a.  $p = \dfrac{1}{n}$
        b.  $n = 5$

    5.  <!-- -->

        a.  Approximately $1689$ bacteria in the dish
        b.  Average density is approximately $21.5$ bacteria per cm<sup>2</sup>
        c.  No; density of bacteria is not uniform throughout the dish, it is greater near the centre.

    6.  <!-- -->

        a.  $k = \dfrac{1.2^3}{6} \approx 0.288$
        b.  See solutions.

    7.  <!-- -->

        a.  $\dfrac{dy}{dt} = \dfrac{Av}{\pi x^2}$
        b.  $k = \dfrac{\pi^2 c^2}{2A^2g}$

    8.  $a = 2\pi \approx 6.28$ cm

    9.  <!-- -->

        a.  $k = 4\pi$
        b.  Yes, the driver was speeding, at a speed of $72$ km/h

    10. <!-- -->

        a.  See solutions.
        b.  $y(t) = y_0 e^{k_1\left( t - \frac{a}{2} t^2 \right)}$
        c.  See solutions.

    11. <!-- -->

        a.  From the direction field diagram shown, the terminal velocity appears to be $v_T = 7$ m/s, regardless of initial velocity, $v_0$.

            ![Solutions to DE with initial conditions v0=0,2,5,7, and 10 all converging to 7](../../../assets/cemc/calculus-and-vectors/fa82f757-answer11a.png)

        b.  $v(t) = 7 \left[ \dfrac{1 - e^{-2.8t}}{1 + e^{-2.8t}} \right]$; note that as $t \to \infty$, $v(t) \to 7$

        c.  $y(t) = 7t + 5\ln{ \left( 1 + e^{-2.8t} \right) } - 5 \ln(2)$; note that $y(20.5) \approx 140.03$ m

    12. <!-- -->

        a.  DE is simplified to $\dfrac{dT}{dt} = -\alpha T + \beta$, where $\alpha = k_1 + k_2$ and $\beta = k_1 T_{\text{air}} + k_2T_{\text{pot}}$
        b.  $T(t) = -60e^{\tfrac{1}{10} \ln{\left( \tfrac{2}{3} \right)} t} + 80 \approx -60e^{-0.014t}+80$, $\alpha = -\tfrac{1}{10} \ln{\left( \tfrac{2}{3} \right)}$, $\beta = -8 \ln {\left( \tfrac{2}{3} \right)}$
        c.  Approximately $t^{*} = -10 \dfrac{\ln{(3)}}{\ln{\left( \tfrac{2}{3} \right)}} \approx 27$ minutes

    13. <!-- -->

        a.  <!-- -->

            i.  $V_{\text{cap}} = \dfrac{4}{3} \pi r^3 - \pi r h^2 + \dfrac{\pi h^3}{3}$
            ii. $V_{\text{rem}} = \pi h r^2 - \dfrac{\pi h^3}{3}$

        b.  <!-- -->

            i.  $A~(a, b)$ has coordinates $\left( \tfrac{3}{2}\sqrt{10}, \tfrac{9}{2} \sqrt{10} - 9 \right) \approx (4.74, 5.23)$, $C~(0, c)$ has coordinates $\left( 0, 5\sqrt{10} - 9 \right) \approx (0, 6.81)$
            ii. $\pi \left( 23 - 5\sqrt{10} \right) \left( 5^2 \right) - \dfrac{\pi \left( 23 - 5\sqrt{10} \right)^3}{3} \approx \pi(7.2)(5^2)-\dfrac{\pi(7.2)^3}{3} \approx 174.6$ cm<sup>3</sup>

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  ![](../../../assets/cemc/calculus-and-vectors/159868fa-answer-solution2ai.png)

            Sketching the curves defined by $y^2 = x + 4$, $y = -\tfrac{1}{4}x + 2$, and $y = \tfrac{3}{2}\sqrt{x} - 2$ creates a bounded region with boundary passing through $(0, 2)$, $(4, 1)$, $(0, -2)$, and $(-4, 0)$, as shown.

            <!-- -->

            i.  Such a region can be divided vertically along the line $x = 0$ to form two regions, $R_1$ and $R_2$, with $R_1$ to the left of the $y$-axis, bounded by $y^2 = x + 4$ and $x = 0$, and $R_2$ to the right of the $y$-axis, bounded by the other two curves ($y=-\frac{1}{4}x+2$ and $y=\frac{3}{2}\sqrt{x}-2$) and $x = 0$.

                Region $R_1$ has $x$-values ranging from $-4$ to $0$, and is bounded above and below by the curves $y = \sqrt{x + 4}$ and $y = -\sqrt{x + 4}$, respectively. Integrating,

                $$
                \begin{align*} \text{Area of}~R_1 &= \int_{-4}^{0} \left[ \sqrt{x + 4} - \left(-\sqrt{x + 4} \right) \right] ~ dx \\ &= 2 \int_{-4}^{0} \sqrt{x + 4} ~ dx \\ &= \left. 2 \left[ \tfrac{2}{3} \left( x + 4 \right)^{\frac{3}{2}} \right] \right\vert_{-4}^{0} \\ &= \tfrac{4}{3} (4)^{\frac{3}{2}} \\ &= \frac{32}{3} \end{align*}
                $$

                Similarly, $R_2$ has $x$-values ranging from $0$ to $4$, is bounded above by $y = -\tfrac{1}{4}x + 2$ and below by $y = \tfrac{3}{2}\sqrt{x} - 2$. Integrating,

                $$
                \begin{align*} \text{Area of}~R_2 &= \int_{0}^{4} \left[ -\frac{x}{4} + 2 - \left( \frac{3}{2} \sqrt{x} - 2 \right) \right] ~ dx \\ &= \int_{-4}^{0} \left[ -\frac{x}{4} - \frac{3}{2}\sqrt{x} + 4 \right] ~ dx \\ &= \left.\left[ -\frac{x^2}{8} - x^{\frac{3}{2}} + 4x \right] \right\vert_{0}^{4} \\ &= -2 - 8 + 16 \\ &= 6 \end{align*}
                $$

                Therefore, the total area of the region is $\dfrac{32}{3} + 6 = \dfrac{50}{3}$.

            ii. ![](../../../assets/cemc/calculus-and-vectors/705d50b5-answer-solution2aii.png)

                The region can also be divided horizontally along the line $y = 1$ to form two new regions, $R_3$ and $R_4$, with $R_3$ above the line and $R_4$ below the line, as shown.

                In order to calculate the areas using integration over, $y$, the curves need to be rewritten as functions of $y$, rather than $x$.

                For $y^2 = x + 4$, this is simply rewritten as $x = y^2 - 4$.

                For $y = -\frac{1}{4}x + 2$, this is rewritten as $x = 8 - 4y$.

                For $y = \frac{3}{2}\sqrt{x} - 2$, this is rewritten as $x = \dfrac{(2y + 4)^2}{9}$.

                The upper region $R_3$ takes on $y$-values ranging from $1$ to $2$, bounded on the left by $x = y^2 - 4$ and on the right by $x = 8 - 4y$. Integrating,

                $$
                \begin{align*} \text{Area of}~R_3 &= \int_{1}^{2} \left[ 8 - 4y - \left( y^2 - 4 \right) \right] ~ dy \\ &= \int_{1}^{2} \left[ -y^2 - 4y + 12 \right] ~ dy \\ &= \left.\left[ -\frac{y^3}{3} - 2y^2 + 12y \right] \right\vert_{1}^{2} \\ &= \frac{11}{3} \end{align*}
                $$

                Similarly, the lower region $R_4$ takes on $y$-values ranging from $-2$ to $1$, bounded on the left by $x = y^2 - 4$ and on the right by $x = \dfrac{(2y + 4)^2}{9}$. Integrating,

                $$
                \begin{align*} \text{Area of}~R_4 &= \int_{-2}^{1} \left[ \dfrac{(2y + 4)^2}{9} - \left( y^2 - 4 \right) \right] ~ dy \\ &= \int_{-2}^{1} \left[ \dfrac{4y^2 + 16y + 16}{9} - \dfrac{9y^2}{9} + \dfrac{36}{9} \right] ~ dy \\ &= \frac{1}{9} \int_{-2}^{1} ~ \left[ -5y^2 + 16y + 52 \right] ~ dy \\ &= \left.\frac{1}{9} \left[ -\frac{5}{3} y^3 + 8y^2 + 52y \right] \right\vert_{-2}^{1} \\ &= 13 \end{align*}
                $$

                Adding these two areas yields $13 + \dfrac{11}{3} = \dfrac{50}{3}$, which is the same as the area obtained in the first calculation.

        b.  ![](../../../assets/cemc/calculus-and-vectors/901b2508-answer-solution2b.png)

            The sketch shows the region bounded by $y = 1$, $x = -\sqrt{2 - y^2}$, and $x = \sin{\left( \frac{\pi}{2} y \right)}$. Note that the upper boundary, $y = 1$, gives the points of intersection $(1, 1)$ and $(-1, 1)$ with the other two curves.

            Since $x = \sin \left( \frac{\pi}{2} y \right)$ is an odd function of $y$ between $-1$ and $1$, and $(1, 1)$ lies on the curve, then so too must $(-1, -1)$. Furthermore, $(-1, -1)$ also lies on $x = -\sqrt{2 - y^2}$ since $(1, -1)$ lies on it and the curve is symmetric about the $x$-axis. Hence $(-1, -1)$ is the third point of intersection.

            Note that the curves with non-constant functions express $x$ in terms of $y$; thus, it is best to integrate with respect to $y$ to calculate the area.

            The area will be the value of the integral

            $$
            \int_{-1}^{1} \left[ \sin{\left( \frac{\pi}{2} y \right)} + \sqrt{2 - y^2} \right] ~ dy = \int_{-1}^{1} \sin{\left( \frac{\pi}{2} y \right)} ~ dy + \int_{-1}^{1} \sqrt{2 - y^2} ~ dy
            $$

            We can treat this as a sum of two integrals. First, $\displaystyle \int_{-1}^{1} \sin{\left( \frac{\pi}{2}y \right)} = 0$, since $\sin{\left( \dfrac{\pi}{2} y \right)}$ is an odd function of $y$ and the interval $[-1, 1]$ is symmetric about $y = 0$.

            For the second part of the integral, $\displaystyle \int_{-1}^{1} \sqrt{2 - y^2} ~ dy$, first perform the substitution $y = \sqrt{2} \sin(u)$, so that $u = \arcsin{\left( \dfrac{y}{\sqrt{2}} \right)}$, $2 - y^2 = 2 - 2\sin^2(u) = 2\cos^2(u)$, and $dy = \sqrt{2}\cos(u) ~ du$.

            When $y = -1$, $u = -\frac{\pi}{4}$, and when $y = 1$, $u = \frac{\pi}{4}$.

            Since $\cos(u) \geq 0$ on $-\frac{\pi}{4} \leq u \leq \frac{\pi}{4}$, then $\sqrt{\cos^2(u)} = \left\lvert \cos(u) \right\rvert = \cos(u)$, and thus

            $$
            \begin{align*} \int_{y = -1}^{y = 1} \sqrt{2 - y^2} ~ dy &= \int_{u = -\frac{\pi}{4}}^{u = \frac{\pi}{4}} \sqrt{2\cos^2(u)} \sqrt{2} \cos(u) ~ du \\ &= 2 \int_{u = -\frac{\pi}{4}}^{u = \frac{\pi}{4}} \cos^2(u) ~ du \end{align*}
            $$

            Using the hint given in the question, make the substitution $\cos^2(u) = \dfrac{1 + \cos{(2u)}}{2}$. The integral then becomes $\displaystyle \int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \left( 1 + \cos{(2u)} \right) ~ du$. Evaluating gives the total area as

            $$
            \begin{align*} \int_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \left( 1 + \cos{(2u)} \right) ~ du &= \left[ u + \frac{1}{2} \sin{(2u)} \right]_{-\frac{\pi}{4}}^{\frac{\pi}{4}} \\ &= \left[ \frac{\pi}{4} + \frac{1}{2}\sin{\left( \frac{\pi}{2} \right)} \right] - \left[ -\frac{\pi}{4} + \frac{1}{2}\sin{\left( -\frac{\pi}{2} \right)} \right] \\ &= \frac{\pi}{2} + 1 \end{align*}
            $$

            Challenge: Try to verify your answer by finding the area **without** using calculus!

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  ![](../../../assets/cemc/calculus-and-vectors/3ea1eb49-solution4a.png)

            The bottom half of the leaf, defined by the region $A_1$, has area equal to

            $$
            \int_{0}^{1} \left[ x - x^n \right] ~ dx = \left.\left[ \frac{x^2}{2} - \frac{x^{n + 1}}{n + 1} \right] \right\vert_{0}^{1} = \frac{1}{2} - \frac{1}{n + 1}
            $$

            On the other hand, the upper half of the leaf, defined by the region $A_2$, has area equal to

            $$
            \int_{0}^{1} \left[ x^p - x \right] ~ dx = \left. \left[ \frac{x^{p+1}}{p + 1} - \frac{x^2}{2} \right] \right\vert_{0}^{1} = \frac{1}{p + 1} - \frac{1}{2}
            $$

            Since these two areas are equal, it must be the case that

            $$
            \frac{1}{2} - \frac{1}{n + 1} = \frac{1}{p + 1} - \frac{1}{2}
            $$

            or equivalently,

            $$
            \frac{1}{p + 1} = 1 - \frac{1}{n + 1} = \frac{n}{n + 1}
            $$

            Therefore, $p + 1 = \dfrac{n + 1}{n} = 1 + \dfrac{1}{n}$, giving $p = \dfrac{1}{n}$.

        b.  ![](../../../assets/cemc/calculus-and-vectors/17e48a1f-solution4b.png)

            With $p = \dfrac{1}{n}$, from part a), the curves $y = x^{\frac{1}{n}}$ and $y = x^n$ will be symmetric about the line $y = x$, as are the curves $y = \sqrt{x}$ and $y = x^2$. Using the lower half of the leaf, it suffices to find the value of $n$ such that the area between $y = x$ and $y = x^2$ is equal to the area between $y = x^2$ and $y = x^n$.

            This is equivalent to solving for $n$ in the equation

            $$
            \int_{0}^{1} \left[ x - x^2 \right] ~ dx = \int_{0}^{1} \left[ x^2 - x^n \right] ~ dx
            $$

            since this is a mathematical way of expressing the fact that the two areas are equal.

            Evaluating, the left-hand side of the equation is equal to $\dfrac{1}{6}$, while the right-hand side is $\dfrac{1}{3} - \dfrac{1}{n + 1}$. Setting these equal to each other, we see that

            $$
            \begin{align*} \dfrac{1}{6} &= \dfrac{1}{3} - \dfrac{1}{n + 1} \\ \dfrac{1}{n + 1} &= \frac{1}{6} \\ n &= 5 \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  ![](../../../assets/cemc/calculus-and-vectors/51e4893f-exercise-solution6a.png)

            First, we will express the volume of the solid in terms of the constants $a$ and $b$, the radius of the removed cylindrical section and the radius of the sphere, respectively.

            As in the diagram given in the question, consider a cross-section of the solid located at position $y$ along the $y$-axis. This cross-section is a flat ring of thickness $\Delta{y}$, inner radius $a$, and outer radius $x = \sqrt{b^2 - y^2}$ (since $x^2 + y^2 = b^2$). Thus, its volume is approximately the product of its cross-sectional area multipled by its thickness, or

            $$
            \Delta{V} \approx \pi \left( x^2 - a^2 \right) \Delta{y}
            $$

            The possible $y$ positions of this cross-section range from $-\frac{H}{2}$ to $\frac{H}{2}$. Note that $\frac{H}{2} = \sqrt{b^2 - a^2}$. Using the sum of these cross-sectional rings to approximate the volume of the entire solid, and by using symmetry, we see that the volume is given by the integral

            $$
            \begin{align*} V_{\text{ring}} &= \int_{y = -\frac{H}{2}}^{y = \frac{H}{2}} ~ \pi \left( x^2 - a^2 \right) ~ dy \\ &= \int_{y = 0}^{y = \frac{H}{2}} \pi \left( b^2 - y^2 - a^2 \right) ~ dy + \int_{y = -\frac{H}{2}}^{y = 0} \pi \left( b^2 - y^2 - a^2 \right) ~ dy \\ &= \int_{y = 0}^{y = \frac{H}{2}} \pi \left( b^2 - y^2 - a^2 \right) ~ dy + \int_{y = 0}^{y = \frac{H}{2}} \pi \left( b^2 - y^2 - a^2 \right) ~ dy & \text{(by symmetry)} \\ &= 2\pi \int_{y = 0}^{y = \frac{H}{2}} \left( b^2 - y^2 - a^2 \right) ~ dy \\ &= 2\pi \int_{y = 0}^{y = \sqrt{b^2 - a^2}} \left( b^2 - a^2 - y^2 \right) ~ dy \\ &= 2\pi \left. \left[ \left( b^2 - a^2 \right)y - \frac{y^3}{3} \right] \right\vert_{y = 0}^{y = \sqrt{b^2 - a^2}} \\ &= \frac{4}{3} \pi \left( b^2 - a^2 \right)^{\frac{3}{2}} \end{align*}
            $$

            Recalling that $\sqrt{b^2 - a^2} = \frac{H}{2}$, $\left( b^2 - a^2 \right)^{\frac{3}{2}} = \dfrac{H^3}{8}$. Therefore,

            $$
            V = \dfrac{4}{3} \pi \dfrac{H^3}{8} = \dfrac{\pi H^3}{6} = \dfrac{\pi}{6} (1.2)^3~\text{cm}^3
            $$

            Since the volume of the solid is of the form $V = k\pi$ cm<sup>3</sup>, it therefore follows that $k = \dfrac{1.2^3}{6} \approx 0.288$.

        b.  ![](../../../assets/cemc/calculus-and-vectors/8043869a-exercise-solution6b.png)

            The volume element which we will use to approximate the volume of the notch will be a rectangular prism resting on and perpendicular to the $xz$-plane, with corner points lying on the surface of the cylinder. The thickness of the element is $\Delta{x}$, its height is $y = x$ (defined by the plane which sets the upper face of the notch), and its length is $2z$.

            Since the boundaries of the notch lie on the cylinder $x^2 + z^2 = 15$, we can express half of the length of the volume element as $z = \sqrt{15 - x^2}$ (choosing the positive square root because of the coordinate system shown in the diagram).

            The volume of this element is thus $\Delta{V} = 2x \sqrt{15^2 - x^2} ~ \Delta{x}$, and therefore the total volume of the notch for $0 \leq x \leq 15$ is

            $$
            V = 2 \int_{0}^{15} x \sqrt{15^2 - x^2} ~ dx
            $$

            To compute this integral, set $u = 15^2 - x^2$, giving $du = -2x ~ dx$ and so $2x dx = - du$.

            When $x = 0$, $u = 225$; when $x = 15$, $u = 0$.

            Putting this all together, the integral becomes

            $$
            \begin{align*} V &= 2 \int_{0}^{15} x \sqrt{15^2 - x^2} ~ dx \\ &= \int_{225}^{0} \sqrt{u} ~ \left( -du \right) \\ &= -\int_{225}^{0} \sqrt{u} ~ du \\ &= \int_{0}^{225} \sqrt{u} ~ du \\ &= \left. \frac{2}{3} u^{\frac{3}{2}} \right\vert_{0}^{225} \\ &= 2250~\text{cm}^3 \end{align*}
            $$

            as desired.

    7.  There is no solution provided for this question.

    8.  Considering the images described in the question, the amount of cord used in Neema's motif was equal to the circumferences of $8$ circles of radius $6$ cm, while the amount of cord used in Sarah's motif was equal to the perimeters of $8$ copies of the astroid $x^{\frac{2}{3}} + y^{\frac{2}{3}} = a^{\frac{2}{3}}$.

        Since the amount of cord each girl used was equal, and each design used either $8$ identical circles or astroids, it must be that the perimeter of a single astroid used in Sarah's must equal the circumference of a single circle used in Neema's, namely $12\pi$ cm.

        The perimeter of the astroid can be calculated in terms of $a$. To do this, note that the astroid is horizontally and vertically symmetric, and that the upper half of the astroid can be represented as a function of $x$ by the expression $y = \left( a^{\frac{2}{3}} - x^{\frac{2}{3}} \right)^{\frac{3}{2}}$.

        Since the astroid is symmetric about both $x = 0$ and $y = 0$, the total perimeter can be found by calculating the length of one quarter of the curve, then multiplying by four.

        Using the formula for calculating arc lengths, the arc length of the quarter in the first quadrant is

        $$
        \int_{0}^{a} \sqrt{1 + \left( \dfrac{dy}{dx} \right)^2} ~ dx
        $$

        Using the chain rule to find $\dfrac{dy}{dx}$,

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{3}{2} \left( a^{\frac{2}{3}} - x^{\frac{2}{3}} \right)^{\frac{1}{2}} \dfrac{d}{dx} \left( a^{\frac{2}{3}} - x^{\frac{2}{3}} \right) \\ &= \left[ \frac{3}{2} \left( a^{\frac{2}{3}} - x^{\frac{2}{3}} \right)^{\frac{1}{2}} \right] \left[ -\frac{2}{3} x^{-\frac{1}{3}} \right] \\ &= \frac{-\left( a^{\frac{2}{3}} - x^{\frac{2}{3}} \right)^{\frac{1}{2}}}{x^{\frac{1}{3}}} \end{align*}
        $$

        gives the arc length of a quarter astroid as

        $$
        \begin{align*} \int_{0}^{a} \sqrt{1 + \left( \frac{dy}{dx} \right)^2} ~ dx &= \int_{0}^{a} \sqrt{1 + \left[ \frac{- \left(a^{\frac{2}{3}} - x^{\frac{2}{3}} \right)^{\frac{1}{2}}}{x^{\frac{1}{3}}} \right]^2} ~ dx \\ &= \int_{0}^{a} \sqrt{ 1 + \dfrac{\left(a^{\frac{2}{3}} - x^{\frac{2}{3}} \right)}{x^{\frac{2}{3}}} } ~ dx \\ &= \int_{0}^{a} \sqrt{ \dfrac{x^{\frac{2}{3}}}{x^{\frac{2}{3}}} + \dfrac{a^{\frac{2}{3}} - x^{\frac{2}{3}}}{x^{\frac{2}{3}}} } ~ dx \\ &= \int_{0}^{a} \sqrt{\dfrac{a^{\frac{2}{3}}}{x^{\frac{2}{3}}} } ~ dx \\ &= a^{\frac{1}{3}} \int_{0}^{a} \sqrt{ \dfrac{1}{x^{\frac{2}{3}}} } ~ dx \\ &= a^{\frac{1}{3}} \int_{0}^{a} x^{-\frac{1}{3}} ~ dx \\ &= \left. a^{\frac{1}{3}} \frac{3}{2} x^{\frac{2}{3}} \right\vert_{0}^{a} \\ &= \frac{3a}{2} \end{align*}
        $$

        The arc length of the entire perimeter of the astroid $x^{\frac{2}{3}} + y^{\frac{2}{3}} = a^{\frac{2}{3}}$ is four times the arc length of the portion in the first quadrant, $\frac{3a}{2}$, by symmetry.

        Therefore, the perimeter of the astroid is $4\left( \frac{3a}{2} \right) = 6a$. So, if each motif is to use the same length of satin cord, we need $6a = 12\pi$, or $a = 2\pi \approx 6.3$ cm. Note that this value is slightly greater than $6$ cm, the radius of the circle.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Since the bacteria count, $y(t)$, increases at a rate proportional to the amount of bacteria $y$, the rate of increase can be modelled with the expression $k_1y$.

            Since the bacteria count, $y(t)$, decreases at a rate proportional to the amount of antibiotic, $x$, and the amount of bacteria, $y$, the rate of decrease can be modelled with the expression $k_2xy$.

            Thus, the DE for the situation can be modelled as

            $$
            \dfrac{dy}{dt} = \text{rate of increase} - \text{rate of decrease} = k_1y - k_2xy
            $$

            as was given.

        b.  Separating the DE $\dfrac{dy}{dt} = k_1y \left( 1 - at \right)$ and integrating (assuming $y(t) \gt 0$),

            $$
            \begin{align*} \dfrac{dy}{y} &= k_1(1 - at) ~ dt \\ \int \dfrac{1}{y} ~ dy &= \int k_1 - k_1 at ~ dt \\ \ln{\lvert y \rvert} &= k_1t - \dfrac{k_1 a}{2}t^2 + c & \\ y &= e^{k_1t - \frac{ak_1}{2}t^2 + c} \\ y &= Ae^{k_1\left( t - \frac{a}{2}t^2 \right)} \end{align*}
            $$

            where $A = e^c$.

            Since $y = y_0$ when $t = 0$, and $y(0) = Ae^0 = A$, then $A = y_0$ and hence $y(t) = y_0e^{k_1 \left(t - \frac{a}{2}t^2 \right)}$.

        c.  $y(t)$ will “peak” at a local maximum of $y(t)$. Differentiating $y(t)$,

            $$
            \begin{align*} y(t) &= y_0e^{k_1\left( t - \frac{a}{2}t^2 \right)} \\ y'(t) &= y_0\left[ k_1 \left( 1 - at \right) \right] e^{k_1\left( t - \frac{a}{2}t^2 \right)} \\ &\Downarrow (\text{set equal to}~0) \\ 0 &= k_1 \left( 1 - at \right) \\ t &= \frac{1}{a} \end{align*}
            $$

            Note that $y_0$ and the exponential term in $y'(t)$ are both positive. For $t \lt \frac{1}{a}$, $1 - at \gt 0$ and so $y'(t) \gt 0$; for $t \gt \frac{1}{a}$, $1 - at \lt 0$ and so $y'(t) \lt 0$. Hence, $t = \frac{1}{a}$ is a global maximum, and by letting $t^{*} = \frac{1}{a}$, we see that $y(t)$ does indeed peak at a certain value of $t = t^{*}$.

            At $t = 2t^{*} = \frac{2}{a}$,

            $$
            \begin{align*} y(2t^{*}) &= y \left( \tfrac{2}{a} \right) \\ &= y_0 e^{k_1 \left( \tfrac{2}{a} - \tfrac{a}{2} \left(\tfrac{4}{a^2}\right) \right)} \\ &= y_0 \end{align*}
            $$

            which shows that the bacteria level does indeed return to the initial amount, $y_0$, at $t = 2t^{*}$.

            Finally, as $t \to \infty$, the exponent of the exponential term in $y(t)$, $k_1 \left(t - at^2\right)$, goes to $-\infty$. Thus, $e^{k_1 \left( t - at^2 \right)}$ goes to $0,$ and thus $y(t) \to 0$ as $t \to \infty$, which shows that the bacteria population will eventually die off.

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  Rewriting the right hand side of the DE,

            $$
            \begin{align*} \dfrac{dT}{dt} &= -k_1 \left( T - T_{\text{air}} \right) - k_2 \left( T - T_{\text{pot}} \right) \\ &= -k_1T + k_1T_{\text{air}} - k_2T + k_2T_{\text{pot}} \\ &= \left( -k_1 - k_2 \right)T + \left( k_1T_{\text{air}} + k_2T_{\text{pot}} \right) \\ &= -\left( k_1 + k_2 \right)T + \left( k_1T_{\text{air}} + k_2T_{\text{pot}} \right) \\ \end{align*}
            $$

            Define $\alpha = k_1 + k_2$ and $\beta = k_1T_{\text{air}} + k_2T_{\text{pot}}$. Note that $\alpha \gt 0$, and realistic assumptions about the temperature of the air and the pot imply that $\beta \gt 0$ as well.

            Thus, the DE can be expressed using only two constants, rather than four, as follows:

            $$
            \dfrac{dT}{dt} = \left( -k_1 - k_2 \right)T + \left( k_1T_{\text{air}} + k_2T_{\text{pot}} \right) = -\alpha T + \beta
            $$

        b.  The DE is separable, giving

            $$
            \dfrac{dT}{\beta - \alpha T} = dt
            $$

            Integrating both sides gives

            $$
            -\frac{1}{\alpha} \ln{\left\lvert \beta - \alpha T \right\rvert} = t + B
            $$

            for some constant $B$.

            Since the soup is being heated, $T(t)$ is an increasing function. Thus, $\dfrac{dT}{dt} = \beta - \alpha T \gt 0$, so we can remove the absolute values signs in the previous equation and solve for $T(t)$:

            $$
            \begin{align*} -\frac{1}{\alpha} \ln{\left\lvert \beta - \alpha T \right\rvert} &= t + B \\ -\frac{1}{\alpha} \ln{\left( \beta - \alpha T \right)} &= t + B \\ \ln{\left( \beta - \alpha T \right)} &= -\alpha (t + B) \\ \beta - \alpha T &= e^{-\alpha t - \alpha B} \\ T &= Ce^{-\alpha t} + \frac{\beta}{\alpha} \\ \end{align*}
            $$

            where $C = -\dfrac{e^{-\alpha B}}{\alpha}$.

            There are three unknowns that must be solved for: $C$, $\alpha$, and $\dfrac{\beta}{\alpha}$. There are three constraints to work with: $T(0) = 20$, $T(10) = 40$, and $\displaystyle \lim_{t \to \infty} ~ T(t) = 80$.

            Since $T(0) = 20$,

            $$
            \begin{align*} 20 &= T(0) \\ 20 &= C + \frac{\beta}{\alpha} \end{align*}
            $$

            Thus, $C = 20 - \frac{\beta}{\alpha}$ and $T(t) = \left( 20 - \dfrac{\beta}{\alpha} \right)e^{-\alpha t} + \dfrac{\beta}{\alpha}$.

            Recall that $\displaystyle \lim_{t \to \infty} T(t) = 80$. Since $\alpha \gt 0$, then $-\alpha \lt 0$ and $e^{-\alpha t} \to 0$ as $t \to \infty$. Then,

            $$
            \begin{align*} 80 &= \displaystyle \lim_{t \to \infty} T(t) \\ 80 &= \displaystyle \lim_{t \to \infty} \left[ \left(20 - \frac{\beta}{\alpha} \right) e^{-\alpha t} + \frac{\beta}{\alpha} \right] \\ 80 &= \left(20 - \frac{\beta}{\alpha} \right) (0) + \frac{\beta}{\alpha} \\ 80 &= \frac{\beta}{\alpha} \\ \end{align*}
            $$

            Thus $\dfrac{\beta}{\alpha} = 80$ and $T(t) = -60e^{-\alpha t} + 80$.

            Finally, since $T(10) = 40$,

            $$
            \begin{align*} 40 &= T(10) \\ 40 &= -60e^{-10\alpha} + 80 \\ \frac{2}{3} &= e^{-10\alpha} \\ \ln{\left( \frac{2}{3} \right)} &= -10\alpha \\ \alpha &= -\frac{1}{10} \ln{\left( \frac{2}{3} \right)} \\ &\approx 0.041 \end{align*}
            $$

            and

            $$
            \begin{align*} 80 &= \dfrac{\beta}{\alpha} \\ 80 &= \dfrac{\beta}{\left( -\tfrac{1}{10} \ln{\left( \frac{2}{3} \right)} \right)} \\ \beta &= -8 \ln{\left( \frac{2}{3} \right)} \\ &\approx 3.244 \end{align*}
            $$

            Therefore, $T(t) = -60e^{\frac{1}{10} \ln{\left( \frac{2}{3} \right)}t} + 80 \approx -60e^{-0.041t} + 80$.

        c.  Setting $T(t^{*}) = 60$ and solving for $t^{*}$ gives

            $$
            \begin{align*} 60 &= T(t^{*}) \\ 60 &= -60e^{\frac{1}{10} \ln{\left( \frac{2}{3} \right)}t^{*}} + 80 \\ \frac{1}{3} &= e^{\frac{1}{10} \ln{\left( \frac{2}{3} \right)}t^{*}} \\ \ln{\left( \frac{1}{3} \right)} &= \frac{1}{10} \ln{\left( \frac{2}{3} \right)t^{*}} \\ \ln{\left( \frac{1}{3} \right)} &\approx -0.041t^{*} \\ -\ln{(3)} &\approx -0.041t^{*} \\ t^{*} &= \dfrac{\ln{(3)}}{0.041} \\ &\approx 27 \end{align*}
            $$

            Therefore, the soup should be eaten approximately $27$ minutes after you begin to heat it.

    13. There is no solution provided for this question.
