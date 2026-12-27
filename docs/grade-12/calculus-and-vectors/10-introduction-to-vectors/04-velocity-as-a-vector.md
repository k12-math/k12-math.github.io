---
title: "Velocity as a Vector"
source: "https://courseware.cemc.uwaterloo.ca/11/28/assignments/48"
course: "Calculus and Vectors"
---

# Velocity as a Vector

## Lesson Part 1

### Introduction

Welcome to Velocity as a Vector. If you recall last module, we looked at force as a vector and just as forces can be summed to find the resultant (net force), so too can velocities be summed to find the net velocity. (Not surprising since both force and velocity are examples of vectors.) A net velocity is a single velocity that represents the contributions of multiple velocities, i.e., an aircraft flying with or against the wind.

### Examples

#### Example 1

An airplane heading due north at $400$ km/h encounters a $50$ km/h wind from north $60^\circ$ east. Determine the resultant velocity (magnitude and heading) of the plane.

??? success "Solution"

    So what would we do first? I'll pretend someone just answered that question. We will draw a vector diagram.

    And the first thing I would do is draw the $400$ km/h north vector. That is, the vector representing the velocity of the airplane. And at the tip of that vector, I would draw my north, south, east, and west compass lines so that I can now attach to the tip of that airplane vector the velocity of the wind. It says the velocity of the wind is coming **from** north $60^{\circ}$ toward the east, which means it's heading **toward** south $60^{\circ}$ toward the west. That is, we have opposite angles in our diagram. They're both $60^{\circ}$. We draw the second side, magnitude $50$ for the velocity of the wind at a $60 ^{\circ}$ angle from the tip of the first vector. The third side completing the triangle is $\vec{r}$, our resultant vector. The resultant velocity of the plane will be the vector sum of both the wind's velocity and the plane's velocity. This is the vector for which we search for its magnitude and its direction.

    ![The angle between the vector representing the velocity of the airplane and the resultant vector is theta.](../../../assets/cemc/calculus-and-vectors/4161fe46-ex1_5.png)

    So in our vector diagram, we have two sides, $50$ and $400$, **and** we have the contained angle $(60^{\circ})$. That sounds like cosine law. Solving for the magnitude of ${\color{BrickRed}\vec{r}}$ using the cosine law:

    $$
    \begin{align*} \lvert {\color{BrickRed}\vec{r}}\rvert^2 &= 50^2+400^2-2(50)(400)\cos(60^\circ) \\ \lvert {\color{BrickRed}\vec{r}} \rvert &\approx 377.5 \text{ km/h}\end{align*}
    $$

    Solving for the direction using the sine law:

    $$
    \begin{align*}\dfrac{\sin(\theta)}{50} &= \dfrac{\sin(60^\circ)}{377.5} \\ \theta &\approx 7^\circ \end{align*}
    $$

    Therefore, the resultant velocity of the plane is approximately $377.5$ km/h on a course of north $7^\circ$ west.

    At this point it would make sense to check that our answer makes sense. The airplane was heading north $400$ km/h. But we had a wind that was slightly into the face of the airplane. So I suppose that makes sense then that the resultant is actually $377.5$ km/h — less than $400$ km/h. The wind was toward the west. That is, just west of south, so I guess it makes sense directionally that the airplane would be heading on a course that's west of north. So yeah, everything seems to check out. It makes sense, I think, the answer that we ended up with here.

    Just some language here. The heading is the direction the nose of the plane is pointed. The course or track is the resultant. Let's say we wanted to actually travel north. The pilot or copilot would have to make changes to the course or track because obviously that resultant is not heading north.

    We call $\theta$, which is approximately $7^{\circ}$, the drift angle. Not that you need to know that. It's just some bonus piece of information for you.

## Lesson Part 2

### Examples

#### Example 2 - Part A

Mr\. Tango leaves a dock paddling a canoe at $4$ m/s. He heads downstream at $60^\circ$ to the riverbank. If the current is flowing at $3$ m/s, how far will the Mr. Tango travel in $10$ seconds?

??? success "Solution"

    We begin by drawing a vector diagram. Draw the two riverbanks as two horizontal lines. We'll assume they're parallel. Then draw a vector of $4$ m/s for the canoe's velocity at a $60^{\circ}$ angle to the bank. To the tip of the $4$ m/s vector, we draw the velocity vector for the current, $3$ m/s. Again, we'll make an assumption that the current actually runs parallel to the banks of the river. So in the diagram, we have the $60^{\circ}$ angle between our velocity vector for the canoe and the riverbank. We have parallel lines, so the angle between the $4$ m/s and $3$ m/s vectors is supplementary to the $60^{\circ}$ angle. That is, it's $120^{\circ}$. Mr. Tango's resultant velocity will be the sum of the current's velocity and his canoe's velocity.

    ![The resultant vector runs from the dock to the end of the current vector forming a triangle.](../../../assets/cemc/calculus-and-vectors/f90fd2ee-ex2a_3.png)

    We have two sides and a contained angle, so we will use the cosine law to solve for the resultant $\vec{r}$. Solving for magnitude using cosine law:

    $$
    \begin{align*}\lvert {\color{BrickRed}\vec{r}}\lvert^2 &= 4^2+3^2-2(4)(3)\cos(120^\circ)\\ \lvert {\color{BrickRed}\vec{r}}\rvert &\approx 6.1 \text{ m/s} \end{align*}
    $$

    we are also asked how far Mr. Tango will travel in $10$ seconds. Recall that

    $$
    \text{Speed} = \dfrac{\text{Distance}}{\text{Time}} \implies \text{Distance} = (\text{Speed})( \text{Time})
    $$

    Thus, the distance travelled by Mr. Tango in $10$ seconds at a speed of $6.1$ m/s will be approximately $(6.1)(10)=61 \text{ m}$.

#### Example 2 - Part B

Mr\. Tango leaves a dock paddling a canoe at $4$ m/s. He heads downstream at $60^\circ$ to the riverbank. In what direction must Mr. Tango leave the dock if he wishes to travel straight across the river, perpendicular to the current? How long will it take him to cross the $150$ m wide river?

??? success "Solution"

    The key is to draw the resultant vector perpendicular to the current's velocity and the riverbank.

    We have the $3$ m/s velocity vector for the current. The remaining side, $4$ m/s, will be the required velocity that Mr. Tango should travel.

    ![The angle between the 4 m/s upstream vector and the resultant vector is theta. A triangle is created with the current velocity vector.](../../../assets/cemc/calculus-and-vectors/c5190470-ex2b_2.png)

    Since the vector diagram is a right triangle, primary trigonometric ratios and the Pythagorean theorem can be used. We can use $\sin{(\theta}) =\dfrac{3}{4}$, that is opposite over hypotenuse to get $\theta \approx 49^{\circ}$. Since $\theta$ and the angle between the canoe's velocity and the riverbanks are complementary, that is, they add to $90$, then the angle between the canoe's velocity and the riverbank is $90 - 49^{\circ}$, which is $41^{\circ}$.

    Thus, Mr. Tango should head out at an angle of $41^\circ$ from the riverbank upstream.

    We can now solve this right triangle using Pythagorean Theorem to find the magnitude of $\vec{r}$.

    $\begin{aligned} \lvert {\color{BrickRed}\vec{r}} \rvert^2 &= 4^2-3^2 \\ \lvert {\color{BrickRed}\vec{r}} \rvert &= \sqrt{4^2+3^2} \\ \lvert {\color{BrickRed}\vec{r}}\rvert &\approx 2.6 \text { m/s}\end{aligned}$

    Recall, the river is $150$ meters wide and

    $$
    \text{Time} = \dfrac{\text{Distance}}{\text{Speed}}
    $$

    Hence, the time required to travel across the $150$ m wide river would be approximately $\dfrac{150}{2.6}=57.7$ s.

### Check Your Understanding A

#### Question 01

A man can canoe $5$ km/h in still water. At what acute angle to the bank (in degrees) must he head if he wishes to canoe directly across a river (perpendicular to the bank) flowing at a speed of $1$ km/h?

??? success "Answer"

    The answer is at ‌$78.463$ degrees.

    **Feedback**

    To calculate the angle, we should first draw an appropriate picture.

    ![Right angle triangle described in detail in the following image description.](../../../assets/cemc/calculus-and-vectors/395a3a1a-review-01a-triangle-with-bank.png)

    **Image Description:** A horizontal line represents the river bank. A black vector arrow labelled “Velocity of canoe” starts on the bank and heads upriver at an angle $\beta$ to the bank. A blue vector arrow labelled “Velocity of current” starts where the black vector ends and heads downstream parallel to the bank. A red vector arrow, labelled “Resultant velocity”, starts on the bank at the same start point as the black vector and heads out perpendicular to the bank. This vector ends at the end of the blue vector. The black and red vectors form an angle, $\theta$, and all three vectors form a right angle triangle.

    Let $\beta$ be the angle between the canoe's velocity vector and the bank. We can find $\beta$ by first finding $\theta$. Since this is a right triangle, we can use the sine function:

    $\displaystyle \sin (\theta)=\frac{\text { speed of current }}{\text { speed of canoe }}=\frac{1}{5}$

    **Note:** If the speed of the current is greater than that of the canoe in still water, then this equation cannot be solved and it would be impossible to canoe directly across the river.\
    Solving for $\theta$ we get:

    $\displaystyle \theta=\sin ^{-1}\left(\frac{1}{5}\right)$

    Since $\beta=90^{\circ}-\theta$, the answer is: $78.463$ degrees.

## Lesson Part 3

### Examples

#### Example 3

This I will call my challenge example, because it's harder than the previous two.

John and Alison both live on the bank of the same river, a distance apart. When John visits Alison, he swims downstream (with the current), but then must swim upstream (against the current) to return back home. When the nearby dam is closed, the water between their two homes is still and John can visit Alison by swimming in both directions without the help (or hindrance) of any current.

Is John's round trip between his house and Alison's house quicker when the dam is closed or when the dam is open?

??? success "Solution"

    When John swims with the current (downstream), his speed (relative to the bank) is the sum of the speed he swims in still water (let this be $j$) and the speed of the current (call this $c$), or $j+c$. At this point, maybe in your mind, you are visualizing parallel vectors, $j$ and $c$, which we're adding together.

    When John swims against the current (upstream), his speed (relative to the bank) is then $j-c$.

    If the distance between the two homes is a fixed distance $d$, then the time it takes John to swim to Alison's and back is given by $T_1$.

    $$
    T_1 = T_{\text{downstream}}+T_{\text{upstream}}
    $$

    It's the time to swim downstream plus the time to swim back upstream. We know that time is distance divided by velocity, which we're calling speed here, which is $j + c$ on the way down, and $j - c$ on the way back.

    $$
    T_{\text{downstream}}+T_{\text{upstream}} = \dfrac{d}{j+c}+\dfrac{d}{j-c}
    $$

    We simplify the sum of these two fractions by getting a common denominator, which is the product of the two denominators.

    $$
    \dfrac{d}{j+c}+\dfrac{d}{j-c} = \dfrac{d(j-c)+d(j+c)}{(j+c)(j-c)}
    $$

    Simplifying, I get

    $$
    \dfrac{2dj}{j^2-c^2}
    $$

    I made some assumptions here about $d$ and $j$ and $c$. Clearly, they're all positive values. We will make an assumption that $j$, that is, John's speed, is greater than $c$, the current speed, for what I hope is an obvious reason. Otherwise, John is going to have a really hard time getting back home from Alison's house.

    We continue on. What happens when the dam is closed? Well, the time that it takes John to swim to Allison's house and back we'll call $T_2$, which is the time downstream plus upstream again.

    $$
    T_2 = T_{\text{downstream}}+T_{\text{upstream}}
    $$

    This time, the speed is just $j$ because we're in still water.

    $$
    \begin{align*} T_2 &= \dfrac{d}{j}+\dfrac{d}{j}\\ T_2 &= \dfrac{2d}{j} \end{align*}
    $$

    We want to compare this fraction $T_2$, to the previous time $T_1 = \dfrac{2dj}{j^2-c^2}$. We can do that fairly easily by making the numerators of these two fractions the same, that is, by multiplying $T_2$ by $j$, numerator and denominator.

    $$
    T_2 = \dfrac{2dj}{j^2}
    $$

    In doing that, we've created two fractions with equal numerators. Now we want to compare their denominators. Again, the denominator for $T_1$ is $j^2 - c^2$, and the denominator for $T_2$ is just $j^2$. Since $j^2-c^2 \lt j^2$, for all $j,c$ where $j\neq c$, then $\dfrac{2dj}{j^2-c^2} \gt \dfrac{2dj}{j^2}$ and so $T_1 \gt T_2$.

    Therefore, it will take John less time to make the round trip between the two homes when the dam is closed. That concludes our look at velocity as a vector, thanks for reading.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |

## Review

### Question 01

A man can canoe $5$ km/h in still water. At what acute angle to the bank (in degrees) must he head if he wishes to canoe directly across a river (perpendicular to the bank) flowing at a speed of $1$ km/h?

??? success "Answer"

    The answer is at ‌$78.463$ degrees.

    **Feedback**

    To calculate the angle, we should first draw an appropriate picture.

    ![Right angle triangle described in detail in the following image description.](../../../assets/cemc/calculus-and-vectors/395a3a1a-review-01a-triangle-with-bank.png)

    **Image Description:** A horizontal line represents the river bank. A black vector arrow labelled “Velocity of canoe” starts on the bank and heads upriver at an angle $\beta$ to the bank. A blue vector arrow labelled “Velocity of current” starts where the black vector ends and heads downstream parallel to the bank. A red vector arrow, labelled “Resultant velocity”, starts on the bank at the same start point as the black vector and heads out perpendicular to the bank. This vector ends at the end of the blue vector. The black and red vectors form an angle, $\theta$, and all three vectors form a right angle triangle.

    Let $\beta$ be the angle between the canoe's velocity vector and the bank. We can find $\beta$ by first finding $\theta$. Since this is a right triangle, we can use the sine function:

    $\displaystyle \sin (\theta)=\frac{\text { speed of current }}{\text { speed of canoe }}=\frac{1}{5}$

    **Note:** If the speed of the current is greater than that of the canoe in still water, then this equation cannot be solved and it would be impossible to canoe directly across the river.\
    Solving for $\theta$ we get:

    $\displaystyle \theta=\sin ^{-1}\left(\frac{1}{5}\right)$

    Since $\beta=90^{\circ}-\theta$, the answer is: $78.463$ degrees.

## Exercises

1.  Chris is hoping to catch a connecting flight, and time is short. He must cover a distance of $800 \text{ m }$ to his next gate in $6 \text{ min }$. Fortunately, a moving walkway extends from gate to gate, going $40 \text{ m/min }$.

    <!-- -->

    a.  If the walkway is going in the same direction as he is, how fast must he walk on it to make his flight?
    b.  If he gets on the walkway and then realizes it is going in the opposite direction, how fast must he walk on it to get to the gate on time?

2.  Thieves are fleeing in a stolen boat travelling at $30 \text{ km/h }$ due west. A police boat is sent to catch them. When the stolen boat is $3 \text{ km }$ due north of the police, the police set out at a speed of $40 \text{ km/h }$.

    <!-- -->

    a.  In what direction must the police head in order to intercept the thieves?
    b.  When will the interception occur?

3.  An airplane which flies at $200 \text{ km/h }$ is headed due north. A wind is blowing due east at $40 \text{ km/h }$.

    <!-- -->

    a.  What is the magnitude and direction of the plane's velocity relative to the ground?
    b.  After flying for $90$ minutes under these conditions, what is the location of the plane?

4.  An airplane is flying at $150 \text{ km/h }$ at a heading of $\text{W}~10^\circ~\text{N}$. When it lands $2$ hours later, its location is $275 \text{ km }$ from the starting point, at a heading of $\text{W}~20^\circ~\text{N}$. What is the magnitude and direction of the wind velocity?

5.  A pilot is planning his flight to an airport which is $400 \text{ km }$ southeast of his starting location. His plane flies at $250~\text{km/h}$ but a wind of $20~\text{km/h}$ is blowing from the southwest.

    <!-- -->

    a.  What heading should he choose for the plane?
    b.  How long will the journey take?

6.  Alex wishes to use a canoe to cross to the other side of a river which is $30 \text{ m }$ wide. The river is flowing at $10 \text{ m/min }$ and Alex can paddle at $20 \text{ m/min }$.

    <!-- -->

    a.  If she points her canoe directly across the river (perpendicular to the bank), where will she land? How long will the crossing take?
    b.  In what direction should she aim the canoe in order to land at a point directly opposite her starting point? How long will it take to make this crossing?
    c.  Her goal is a dock which is $6 \text{ m }$ downstream from a point directly opposite her starting point. In what direction should she aim her canoe? How long will it take to make this crossing?

??? success "Answers"

    1.  <!-- -->

        a.  $93.3 \text{ m/min}$
        b.  $173.3 \text{ m/min}$

    2.  <!-- -->

        a.  $[N~48.6^\circ~W]$
        b.  $6.8$ minutes

    3.  <!-- -->

        a.  $203.9 \text{ km/h } [N~11.3^\circ~E]$
        b.  $305.9 \text{ km } [N~11.3^\circ~E]$ from starting point.

    4.  $28.0 \text{ km/h } [E~48.5^\circ~N]$

    5.  <!-- -->

        a.  $[E~49.6^\circ~S]$
        b.  $1$ hour, $36$ minutes

    6.  <!-- -->

        a.  $15 \text{ m }$ downstream from a point directly opposite the start, $1.5~\text{min}$
        b.  Upstream at an angle of $60^\circ$ to the bank, $1.7~\text{min}$
        c.  $72^\circ$ upstream from the bank, $1.6 \text{ min }$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  ![Vector tri w 3 km N, 40t km N theta E, 30t km W](../../../assets/cemc/calculus-and-vectors/52d56ae9-solution2.png)

        <!-- -->

        a.  From the diagram,

            $$
            \begin{align*} \sin{(\theta)} &= \frac{30t}{40t} \\ &= \frac{3}{4} \\ \theta &= 48.6^\circ \end{align*}
            $$

            The police should head in a direction $[N~48.6^\circ~W]$.

        b.  From the diagram,

            $$
            \begin{align*} \tan{(\theta)} &= \frac{30t}{3} \\ \tan{(48.6^\circ)} &= 10t \\ t &\approx 0.113 \text{ h } \\ t &\approx 6.8 \text{ min } \\ \end{align*}
            $$

            The interception will occur after $6.8$ minutes.

    3.  There is no solution provided for this question.

    4.  ![Vector tri w 150 km/h W10degN, 137.5 km/h W20degN, angle between them 10 degrees, third side unknown vw](../../../assets/cemc/calculus-and-vectors/aed5a707-solution4.png)

        Let $\theta$ be the angle formed between the wind velocity $\vec{v_w}$ and the aircraft's velocity.\
        Let $\vec{v}$ be the resultant velocity. Then $\left \lvert \vec{v} \right \rvert = \frac{275}{2} = 137.5 \text{ km/h }$, with a direction of $[W~20^\circ~N]$, as shown in the diagram.

        Applying the cosine law,

        $$
        \begin{align*} \left \lvert \vec{v_w} \right \rvert^2 &= 150^2 + 137.5^2 - 2(150)(137.5)\cos{(10^\circ)} \\ \left \lvert \vec{v_w} \right \rvert &\approx 28 \text{ km/h } \end{align*}
        $$

        Using the sine law,

        $$
        \begin{align*} \dfrac{\sin{(\theta)}}{137.5} &= \dfrac{\sin{(10^\circ)}}{28} \\ \sin{(\theta)} &= \dfrac{137.5\sin{(10^\circ)}}{28} \\ \theta &\approx 58.5^\circ \end{align*}
        $$

        Therefore, the wind velocity is $28 \text{ km/h } [E~48.5^\circ~N]$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since time is equal to distance divided by speed, it will take Alex $\dfrac{30}{20} = 1.5$ minutes to cross to the other side. However, since the river is also flowing perpendicular to her, it will push her a distance of $10(1.5) = 15$ metres downstream. Therefore, Alex will land $15 \text{ m}$ downstream from the point directly across from her start position, taking $1.5$ minutes to do so.

        b.  ![Right triangle, legs length v and 10, hypotenuse 20, angle theta between hypotenuse and v](../../../assets/cemc/calculus-and-vectors/3a0fad2c-solution6b.png) Alex's resultant velocity $\vec{v}$ will be the vector sum of her velocity and the velocity of the river; geometrically, this is the resultant $\vec{v}$ of the vector triangle (shown to the right), which we want to be the side perpendicular to the river's current: Solving for magnitude and direction,

            $$
            \begin{align*} \left \lvert 20 \right \rvert^2 &= 10^2 + v^2 \\ v^2 &= 400 - 100 \\ \left \lvert v \right \rvert &= \sqrt{300} \\ &= 10\sqrt{3} \end{align*}
            $$

            $$
            \begin{align*} \sin{\left( \theta \right)} &= \frac{10}{20} \\ &= \frac{1}{2} \\ \theta &= 30^\circ \end{align*}
            $$

            Therefore, she should aim at an angle of $90^\circ - 30^\circ = 60^\circ$ upstream, relative to the bank, to land directly across from her starting point. The crossing will take $\frac{30}{10\sqrt{3}} = \sqrt{3} \approx 1.73$ minutes.

        c.  Let $t$ be the time for the entire crossing. Let $\theta$ be the angle that her boat makes with the perpendicular to the current when it is launched.\
            Since $\text{distance } = \text{ speed } \times \text{ time }$, we obtain the associated triangles of velocity and distance:

            ![Triangle w sides 20, 10, v; altitude thru side of length 10; theta between altitude and side 20](../../../assets/cemc/calculus-and-vectors/20adbd56-solution6c1.png)![Triangle; sides 20t, 10t, sqrt(936); 30-6-sqrt(936) right tri made from alt. thru. side w len 10t](../../../assets/cemc/calculus-and-vectors/1862c2d2-solution6c2.png)

            From this, we obtain

            $$
            \begin{align} (10 - 20\sin{\left( \theta \right)} )t &= 6 \\ 20\cos{(\theta})t &= 30 \end{align}
            $$

            Multiply $(1)$ by $5$ and equating it to $(2)$,

            $$
            \begin{align*} 5(10 - 20\sin{(\theta)})t &= 20\cos{(\theta)}t \\ (5 - 10\sin{(\theta)}) &= 2\cos{(\theta)} \\ 25 - 100\sin{(\theta)} + 100\sin^2{(\theta)} &= 4\cos^2{(\theta)} \\ 25 - 100\sin{(\theta)} + 100\sin^2{(\theta)} &= 4 - 4\sin^2{(\theta)} \\ 0 &= 104\sin^2{(\theta)} - 100\sin{(\theta)} + 21 \\ \end{align*}
            $$

            Thus, $\sin{\left( \theta \right)} = \dfrac{100 \pm \sqrt{1264}}{208} = \dfrac{25 \pm \sqrt{79}}{52} \approx 0.6517, 0.3098$. Since $t$ is positive, equation $(1)$ rules out $0.6517$, so $\sin{\left( \theta \right)} = 0.3098$ and $\theta \approx 18^\circ$.

            Therefore, $90^\circ - 18^\circ \approx 72^\circ$ is the direction Alex must aim her boat upstream, relative to the bank. Using $(1)$, her crossing will take $t \approx \frac{6}{10 - 20(0.3098)} \approx 1.6$ minutes.
