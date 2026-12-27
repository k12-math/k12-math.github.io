---
title: "Radian Measure"
source: "https://courseware.cemc.uwaterloo.ca/8/36/assignments/91"
course: "Advanced Functions and Pre-Calculus"
---

# Radian Measure

## Lesson Part 1

For many of you, the circle is very familiar. But to start this module, I need to make sure that we have the proper terminology in place for working with circles.

### Angles Measured in Degrees

![A circle with centre O, and points A, B, and C around the circumference.](../../../assets/cemc/advanced-functions-and-pre-calculus/2fe10c1b-circleparts.png)

The circle has centre $O$.

<!-- -->

-   $OA$, $OB$, and $OC$ are radii and $AB$ is a diameter because it goes right through the centre of the circle with the two endpoints on either side..
-   $AC$ is a part of the circumference and it's called an arc.
-   $OAC$ is a sector of the circle.
-   $\angle AOC$ is a sector angle or central angle.

$\theta$ is said to be the angle subtended at the centre of the circle by arc $AC$.

There is a relationship between the size of a central angle and the arc length that it is subtended by.

The larger the central angle, the longer the arc length; the longer the arc length, the larger the central angle subtended by it.

To this point, most students may have only experienced angles that have been measured in degrees.

$1$ degree is the measure of an angle subtended at the centre of a circle by an arc whose length is $\dfrac{1}{360}$ of the circumference of the entire circle.

If the arc length is $\dfrac{17}{360}$ of the circumference of the circle, then the angle subtended at the centre of the circle by that arc measures $17^{\circ}$.

### Angles Measured in Gradians

Angles can be measured in units other than degrees.

A gradian is defined as ${(1/400)}^{\text{th}}$ of a complete rotation. One gradian is $\dfrac{9}{10}$ of $1^{\circ}$. The unit for gradian is grad or gon.

Gradians are not widely used, but there are some instances where they are still used in areas like surveying.

On the diagram, an angle of $100$ gon is shown.

In degrees, we know this is a right angle measuring $90^{\circ}$.

Gradians are not our concern in this module or course, but we just wanted to give you a little introduction to them.

![A diagram of a circle where an angle of 90 degrees is equivalent to an angle of 100 gradians.](../../../assets/cemc/advanced-functions-and-pre-calculus/1a912946-gradians.png)

### Radians

An angle measure which is a concern to us is radian measure.

#### Radians Defined

$1$ radian is the measure of an angle subtended at the centre of a circle by an arc equal in length to the radius of the circle.

In other words, in a circle with radius $r$, the arc length, which subtends an angle of $1$ radian, is $r$.

The unit abbreviation for radians is rad.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/56cec520-radianintroduction_a.png)

In the diagram, a circle with radius $r$ and center $O$ is shown.

Let arc length $AB = OA = OB = r$, the radius of the circle.

By definition, $\angle AOB = 1$ radian $= 1$ rad.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/4280b023-radianintroduction_b.png)

Extend the arc from $B$ to $C$ so that $BC =$ arc length $AB = r$.

Now, arc length $AC = 2r$ and it follows that the central angle $\angle AOC = 2$ rad.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/1062a1f0-radianintroduction_c.png)

Next, extend the arc from $C$ to $D$ so that the arc length $CD =$ arc length $BC=r$.

Now, arc length $AD = 3r$ and it follows that the central angle $\angle AOD = 3$ rad.

To determine the number of radii that make up a specific arc length, divide the arc length by the length of the radius.

This would also be the size of the subtended angle in radians.

That is, if $\theta$ is a central angle subtended by an arc of a circle, then $\theta = \dfrac{\text{arc length}}{\text{radius}}$ and $\theta$ is measured in radians.

#### Relating Radians to Degrees

What is the relationship between radians and degrees?

We know that for $\theta$, in radians, $\theta = \dfrac{\text{arc length}}{\text{radius}}$.

For a circle with radius $r$, we also know that the circumference is $2 \pi r$.

So how many radians are there in a complete revolution?

Using the formula, with arc length $= 2 \pi r$ and radius $r \gt 0$, $\theta = \dfrac{2 \pi r}{r} = 2 \pi$ rad.

But we also know that a complete revolution is $360^{\circ}$. So,

$$
\begin{equation} 2 \pi~\text{rad} = 360^{\circ} \end{equation}
$$

Dividing both sides of $(1)$ by $2$, we obtain the relation

$$
\begin{equation} \pi~\text{rad} = 180^{\circ} \end{equation}
$$

Dividing both sides of equation $(2)$ by $\pi$, we can estimate the size of $1$ rad in terms of degrees

$$
1~\text{rad} = \dfrac{180^{\circ}}{\pi} \approx 57.3^{\circ}
$$

Dividing both sides of equation $(2)$ by $180$, we can estimate the size of $1^{\circ}$ in terms of radians

$$
1^{\circ} = \dfrac{\pi}{180}~\text{rad} \approx 0.017~\text{rad}
$$

## Lesson Part 2

### Converting Between Radians and Degrees

There are many ways to convert from radians to degrees or degrees to radians.

No matter which method you choose, the result that $\pi$ rad $= 180^{\circ}$ is typically used.

Before looking at methods used for conversion, one observation must be made at this time.

The angle $\theta$ is the arc length divided by the radius. Arc length and radius are both lengths measured in the same units. Therefore, radian measure is unitless.

For this reason, it is very common to omit the units for radian measure. *Angles given without units are assumed to be in radians*.

So our result is generally written $\pi = 180^{\circ}$.

This is the convention that will be followed in this module and future modules.

#### First Method

The first method involves the use of equivalent proportions.

If asked to convert from radians to degrees, the proportion could be written

$$
\dfrac{\text{unknown angle measured in degrees}}{\text{known angle measured in radians}} = \dfrac{180^{\circ}}{\pi}
$$

If asked to convert from degrees to radians, the proportion could be written

$$
\dfrac{\text{unknown angle measured in radians}}{\text{known angle measured in degrees}} = \dfrac{\pi}{180^{\circ}}
$$

#### Example 1

**a.** Convert $\dfrac{3 \pi}{4}$ to degrees.

**b.** Convert $25^{\circ}$ to radians.

**c.** Convert $5.72$ radians to degrees.

??? success "Solution"

    **Note:**

    <table> <tbody> <tr> <td><strong>Radians to Degrees</strong></td> <td><strong>Degrees to Radians</strong></td> </tr> <tr> <td>&#92;&#91;&#92;dfrac{&#92;text{unknown angle measured in degrees}}{&#92;text{known angle measured in radians}} = &#92;dfrac{180^{&#92;circ}}{&#92;pi}&#92;&#93;</td> <td>&#92;&#91;&#92;dfrac{&#92;text{unknown angle measured in radians}}{&#92;text{known angle measured in degrees}} = &#92;dfrac{&#92;pi}{180^{&#92;circ}}&#92;&#93;</td> </tr> </tbody> </table>

    Let $x$ represent the measure of the unknown angle.

    $$
    \begin{align*} \text{a.} \quad \dfrac{x}{\frac{3 \pi}{4}} &= \dfrac{180^{\circ}}{\pi} \\ x &= \left ( \dfrac{3 \pi}{4} \right )\left ( \dfrac{180^{\circ}}{\pi}\right) \\ x &= 135^{\circ} \end{align*}
    $$

    $$
    \begin{align*} \text{b.} \quad \dfrac{x}{25^{\circ}} &= \dfrac{\pi}{180^{\circ}} \\ x &= 25^{\circ} \left( \dfrac{\pi}{180^{\circ}}\right) \\ x &= \dfrac{5 \pi}{36} \text{rad} \\ &\approx 0.436~\text{rad} \end{align*}
    $$

    $$
    \begin{align*} \text{c.} \quad \dfrac{x}{5.72} &= \dfrac{180^{\circ}}{\pi} \\ x &= 5.72 \left( \dfrac{180^{\circ}}{\pi}\right) \\ x &\approx 327.7^{\circ} \end{align*}
    $$

#### Second Method

The second method basically multiplies the given angle measure by one.

If you multiply a radian measure by $\dfrac{180^{\circ}}{\pi}$, the radians divide out and you will be in degrees.

Since $180^{\circ} = \pi$, $\dfrac{180^{\circ}}{\pi} = 1$.

For example, convert $\dfrac{2 \pi}{3}$ to degrees.

$$
\begin{align*} \dfrac{2 \pi}{3} &= \left(\dfrac{2 \pi}{3} \right)\left( \dfrac{180^{\circ}}{\pi}\right) \\ &= \dfrac{360^{\circ}}{3} \\ &= 120^{\circ} \end{align*}
$$

In a very similar way, we can multiply a degree measure by $\dfrac{\pi}{180^{\circ}}$ to convert from degrees to radians.

Convert $300^{\circ}$ to radians.

$$
\begin{align*} 300^{\circ} &= 300^{\circ}\left(\dfrac{\pi}{180^{\circ}}\right) \\ &= \dfrac{5 \pi}{3}~\text{rad} \end{align*}
$$

Note that $\dfrac{5 \pi}{3}$ is an exact answer.

To convert to an approximate answer, multiply $5$ by $\pi$ and divide by $3$. So $\dfrac{5 \pi}{3}$ rad $\approx 5.24$ rad.

#### Third Method

This third method works extremely well when converting an exact radian measure involving $\pi$.

In this conversion, substitute $180^{\circ}$ for $\pi$ radians in the expression and simplify.

For example, convert $\dfrac{\pi}{6}$ radians to degrees.

Substitute $180^{\circ}$ for $\pi$:

$$
\begin{align*} \dfrac{\pi}{6} &= \dfrac{180^{\circ}}{6} \\ &= 30^{\circ} \end{align*}
$$

In a previous example, we converted $300^{\circ}$ to $\dfrac{5 \pi}{3}$ rad.

Using this method, we can quickly check the correctness of the conversion since $\dfrac{5 \pi}{3} = \dfrac{5(180^{\circ})}{3} = 300^{\circ}$.

You should attempt to become familiar with some commonly used angles measured in radians.

These include integral multiples of $\dfrac{\pi}{2}$, $\dfrac{\pi}{3}$, $\dfrac{\pi}{4}$, and $\dfrac{\pi}{6}$.

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Looking Back

Earlier in this module, we used the formula $\theta = \dfrac{\text{arc length}}{\text{radius}}$, where $\theta$ was the angle measured in radians.

By rearranging this formula, we get a formula that allows us to determine the arc length given by the radius of the circle and the central angle.

The formula is generally written $a = r \theta$, where $\theta$ is the central angle measured in radians, $r$ is the radius of the circle, and $a$ is the arc length which subtends $\theta$.

### Examples

#### Example 2

Determine the arc length which subtends a central angle of $75^{\circ}$ in a circle whose radius is $20$ cm.

??? success "Solution"

    Since the angle is given in degrees, it must be converted to radians either separately or inside the formula for arc length.

    Converting $75^{\circ}$ to radians, we get $\theta = 75^{\circ} \left( \dfrac{\pi}{180^{\circ}}\right) = \dfrac{5 \pi}{12}$.

    Substituting $r = 20$ and $\theta = \dfrac{5 \pi}{12}$ into $a = r \theta$, we get $a = 20 \left(\dfrac{5 \pi}{12} \right )= \dfrac{25 \pi}{3} \approx 26.2$ cm.

    Notice that the units for arc length are in centimeters since the units for radius were in centimeters.

    The arc length is exactly $\dfrac{25 \pi}{3}$ cm or approximately $26.2$ cm.

## Lesson Part 4

I'd like to develop a formula to determine the area of a sector.

### Determining the Area of a Sector

We know that the area of a circle is found using the formula $A = \pi r^2$. The area of a sector is a fraction of the area of the whole circle.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/39b97274-segment_intro.png)

Consider two circles each with radius $12$ cm.

The area of the first circle is $144\pi$ cm$^2$.

The second circle is divided into six congruent sectors. Each sector angle is $60^{\circ}$.

Since the sectors are congruent, the area of each sector is $\dfrac{144\pi}{6}$ cm$^2$ or $24 \pi$ cm$^2$.

Note that the ratio of the area of one sector to the area of the entire circle is $1:6$, and the ratio of the sector angle to a complete revolution is also $1:6$.

In general, the ratio of the area of a sector to the area of the complete circle is equivalent to the ratio of the measure of the central angle to the measure of a complete revolution.

If we are working in degrees, a complete revolution measures $360^{\circ}$.

If we are working in radians, a complete revolution measures $2 \pi$ radians.

When $\theta$ is the central angle measured in radians, $r$ is the radius of the circle, and $a$ is the arc length which subtends $\theta$, the area of the sector formed is

$$
\begin{align*} \dfrac{\text{Area of a Sector}}{\text{Area of the Circle}} &= \dfrac{\text{Central Angle Measured in Radians}}{2 \pi} \\ \dfrac{\text{Area of a Sector}}{\pi r^2} &= \dfrac{\theta}{2 \pi} \\ \text{Area of a Sector} &= \dfrac{\theta}{2 \cancel{\pi}} \Big( \cancel{\pi} r^2 \Big ) \\ \text{Area of a Sector} &= \dfrac{\theta}{2} \Big (r^2\Big ) \end{align*}
$$

This formula for the area of a sector of a circle is often written $A = \dfrac{1}{2} r^2 \theta$, where $r$ is the radius of the circle and $\theta$ is the central angle measured in radians.

When we use these formulas, it's important to keep in mind what angle unit we're using.

### Examples

#### Example 3

The formula for the area of a sector of a circle is $A = \dfrac{1}{2} r^2 \theta$, where $r$ is the radius of the circle and $\theta$ is the central angle measured in radians.

Determine the arc length of a sector of a circle whose area is $100 \pi$ cm$^2$ and whose radius is $40$ cm.

??? success "Solution"

    We are going to present two solutions.

    **Method 1**

    In your solution, you may have determined $\theta$, the central angle, and then substituted for $\theta$ and $r$ in $a = r \theta$.

    But, by rearranging the formula $A = \dfrac{1}{2} r^2 \theta$, we obtain $\theta = \dfrac{2A}{r^2}$.

    Substituting $\theta = \dfrac{2A}{r^2}$ in $a = r \theta$, we obtain

    $$
    a = r \theta = r \left( \dfrac{2A}{r^2} \right)= \dfrac{2A}{r} = \dfrac{2(100 \pi)}{40} = 5 \pi~\text{cm.}
    $$

    The arc length is exactly $5 \pi$ cm or approximately $15.7$ cm.

    **Method 2**

    Let's take a closer look at the formula for sector area: $A = \dfrac{1}{2} r^2 \theta = \dfrac{1}{2} r ( r \theta ) = \dfrac{1}{2} r a$.

    We now have a formula which relates sector area, radius, and arc length.

    $$
    A = \dfrac{1}{2} r a
    $$

    Rearranging the formula,

    $$
    a = \dfrac{2A}{r} = \dfrac{2 (100 \pi)}{40} = 5 \pi~\text{cm.}
    $$

    The arc length is $5 \pi$ cm or approximately $15.7$ cm.

### Check Your Understanding C and D

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 5

Let's end this module with a challenging example.

### Examples

#### Example 4

Two circles with centres $A$ and $C$ have radius $10$ and are tangent to each other at $B$. A tangent is drawn from $A$ to the second circle at $D$, intersecting the first circle at $E$. Determine the area of the shaded region $BDE$. Try this now.

![The shaded region lies outside the two circles bounded by the line AED.](../../../assets/cemc/advanced-functions-and-pre-calculus/480b2e6b-tangentcirclessectorareafromtim_a.png)

Before you give up, let's give you a hint and tell you a few things.

A radius drawn to a point of tangency is perpendicular to the tangent.

If two circles are tangent to each other, a line segment joining the two centres passes through the point of tangency.

![That is, points A, D, and C form a triangle with DC perpendicular to AD and point B falling on line AC.](../../../assets/cemc/advanced-functions-and-pre-calculus/cae1d3a2-tangentcirclessectorareafromtim_b.png)

Maybe that's enough to get you started again. Keep trying the example or if you are concluded, continue.

??? success "Solution"

    Only an overview of the solution will be presented here.

    A radius drawn to a point of tangency is perpendicular to the tangent, so $\angle CDA = 90^{\circ} = \dfrac{\pi}{2}$ rad.

    Line segment $AC = AB + BC = 20$ (which is a sum of the $2$ radii) and $CD$ is a radius, so $CD = 10$.

    The sides of the triangle are in the ratio $1: \sqrt{3} : 2$ and it follows that $AD = 10\sqrt{3}$.

    We recognize that the angles in the triangle are $30^{\circ}, 60^{\circ}, \text{ and } 90^{\circ}$ or, in radians, $\dfrac{\pi}{6}, \dfrac{\pi}{3}, \text{ and } \dfrac{\pi}{2}$.

    ![Angle DAC is 30 degrees or pi over 6. Angle ACD is 60 degrees or pi over 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/4c1f5cd5-tangentcirclessectorareafromtim_c.png)

    The area is then found by subtracting the areas of sectors $ABE$ and $CBD$ from the area of $\triangle ADC$.

    The area is $\left( 50\sqrt{3} - 25 \pi \right)$ units$^2$.

    Confirming this result will be left as an exercise for you to finish.

### Summary

In this module:

<!-- -->

-   We introduced radian measure.
-   We developed an exact relationship between radians and degrees.
-   We discussed methods for performing conversions between units.
-   We looked at examples involving arc length and sector area.

## Exercises

1.  Convert the following radian measures to degrees.

    <!-- -->

    a.  $\ \dfrac{\pi}{3}$
    b.  $\ -\dfrac{5\pi}{6}$
    c.  $\ 4$
    d.  $\ 8\pi$

2.  Convert the following degree measures to radians.

    <!-- -->

    a.  $\ 120^\circ$
    b.  $\ -315^\circ$
    c.  $\ 585^\circ$

3.  In a given circle, a central angle of $\frac{2}{3}$ radians subtends an arc length of $10$ cm. Determine the length of the radius of the circle.

4.  A sector has a radius of $12$ cm and a central angle of $65^\circ$. Determine

    <!-- -->

    a.  the measure of the central angle in radians,
    b.  the area of the sector, and
    c.  the perimeter of the sector.

5.  Determine the radian measure of the central angle of a sector with a radius of $23.1$ cm and an arc length of $55.5$ cm.

6.  The minute hand of a clock measure $8$ cm from tip to pivot point.

    <!-- -->

    a.  What angle does the minute hand go through as it moves from 9:15 AM to 9:51 AM? Express your answer in radian measure.
    b.  What distance does the tip of the minute hand travel during this period of time?

7.  A regular hexagon is inscribed in a circle with a radius of $15$ cm. Determine the area inside the circle that is outside the hexagon.

8.  ![Diagram of two pulleys attached as described in question](../../../assets/cemc/advanced-functions-and-pre-calculus/58e14ece-exercise8.png) A belt goes around two pulleys with radii $80$ cm and $20$ cm respectively, as shown. If the centres of the pulleys are $120$ cm apart, determine the length of the belt.

??? success "Answers"

    1.  <!-- -->

        a.  $\ \dfrac{\pi}{3}$ radians $= 60^\circ$
        b.  $\ \dfrac{-5\pi}{6}$ radians $= -150^\circ$
        c.  $\ 4$ radians $= \left( \dfrac{720}{\pi} \right)^\circ$
        d.  $\ 8\pi$ radians $= 1440^\circ$

    2.  <!-- -->

        a.  $\ 120^\circ = \frac{2}{3}\pi$ radians
        b.  $\ -315^\circ = -\frac{7}{4} \pi$ radians
        c.  $\ 585^\circ = \frac{13}{4} \pi$ radians

    3.  Radius is $15$ cm

    4.  <!-- -->

        a.  $\ \frac{13}{36}\pi$ radians
        b.  $\ 26\pi$ cm $^2$
        c.  $\ \left( \frac{13}{3} \pi + 24 \right)$ cm, or approximately $37.6$ cm

    5.  $\ \theta = \frac{185}{77}$ radians $\approx 2.4$ radians

    6.  $\ \left( \dfrac{48\pi}{5} \right)$ cm

    7.  $\ 225 \left[ \pi - \dfrac{3\sqrt{3}}{2} \right]$ cm$^2$

    8.  $\ 120 ( \pi + \sqrt{3} )$ cm

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Let $x$ represent the angle measure in radians. The relationship between $d$, the measure of the angle in degrees, and $x$, the angle in radian measure is

        $$
        \dfrac{x}{d^\circ} = \dfrac{\pi}{180^\circ}
        $$

        we can solve for $x$ to obtain

        $$
        x = d^\circ \times \dfrac{\pi}{180^\circ}
        $$

        which can be used to convert from degree measure to radian measure.

        <!-- -->

        a.  Therefore, $120^\circ = 120^\circ \times \frac{\pi}{180^\circ} = \frac{2}{3} \pi$ radians
        b.  Therefore, $-315^\circ = -315^\circ \times \frac{\pi}{180^\circ} = -\frac{7}{4} \pi$ radians
        c.  Therefore, $585^\circ = 585^\circ \times \frac{\pi}{180^\circ} = \frac{13}{4} \pi$ radians

    3.  There is no solution provided for this question.

    4.  ![Sector of measure 65 degrees with radius 12 centimetres](../../../assets/cemc/advanced-functions-and-pre-calculus/0726ae95-solution4.png) A diagram of the sector is shown to the right.

        <!-- -->

        a.  The central angle is $65^\circ$. Using the formula derived in question 2, this corresponds to a radian measure of

            $$
            65^\circ \times \frac{\pi}{180^\circ} = \frac{13}{36}\pi~\text{radians}
            $$

        b.  Using the formula for the area of a sector, $a = \frac{1}{2} r^2 \theta$, where $r = 12$ cm is the radius and $\theta = \frac{13}{36} \pi$ radians is the measure of the angle that subtends the arc (from part a)),

            $$
            \begin{align*} \text{Area of sector} &= \frac{1}{2}r^2 \theta \\ &= \frac{1}{2} (12)^2 \left( \frac{13}{36}\pi \right) \\ &= 26\pi \end{align*}
            $$

            Therefore, the area is $26\pi~\text{cm}^2$.

        c.  Using the formula for arc length, $a = r\theta$, the arc length of the sector is

            $$
            a = r\theta = (12) \left( \frac{13}{36}\pi \right) = \frac{13}{3} \pi ~\text{cm}
            $$

            The perimeter $P$ is then

            $$
            \begin{align*} P &= a + 2r \\ &= \frac{13}{3} \pi + 2(12) \\ &= \left( \frac{13}{3}\pi + 24 \right) ~ \text{cm} \end{align*}
            $$

            Therefore, the perimeter is $\left( \frac{13}{3} \pi + 24 \right)$ cm, or approximately $37.6$ cm.

    5.  There is no solution provided for this question.

    6.  ![Clock with minute hands drawn at 15 minutes and 51 minutes, of length 8 cm](../../../assets/cemc/advanced-functions-and-pre-calculus/7007083d-solution6.png)

        <!-- -->

        a.  From 9:15 AM to 9:51 AM, the minute hand moves $36$ minute "spaces" out of $60$. Therefore the angle travelled is $\frac{36}{60} \times 360^\circ = 216^\circ$, or

            $$
            \tfrac{36}{60}\pi \times 2\pi = \tfrac{3}{5} \times 2\pi = \tfrac{6}{5} \pi ~\text{radians}
            $$

        b.  The distance travelled by the tip of the minute hand is the length of the arc subtended by a $\frac{6\pi}{5}$ radian central angle. Using the formula for arc length, $a = r\theta$, with $r = 8$ cm and $\theta = \frac{6\pi}{5} ~\text{radians}$,

            $$
            \begin{align*} a &= r \theta \\ &= (8) \left( \frac{6\pi}{5} \right) \\ &= \frac{48\pi}{5} \\ &\approx 30.2 ~\text{cm} \end{align*}
            $$

            Therefore, the tip of the minute hand travels $\left( \frac{48\pi}{5} \right)$ centimetres in $36$ minutes.

    7.  There is no solution provided for this question.

    8.  Using the original diagram, let $A$ be the centre of the large pulley. Let $C$ and $E$ be the points of tangency between the belt and the large pulley.

        Let $B$ be the centre of the small pulley. Let $D$ and $F$ be the points of tangency between the belt and the small pulley.

        Draw radii $AC, AE, BD$, and $BF$. Let $I$ be the the point where segment $AB$ extended would intersect the smaller pulley, and let $H$ be the point where segment $BA$ extended would intersect the larger pulley.

        A radius drawn to a point of tangency is perpendicular to the tangent. It follows that $CD \perp AC$ and $CD \perp BD$. Then $\angle{ACD} = \angle{BDC} = 90^\circ$.

        Draw segment $GD \parallel AB$. All of these constructions are shown in the figure below.

        ![Diagram as described in solution.](../../../assets/cemc/advanced-functions-and-pre-calculus/2ef615d2-solution8.png)

        In $ACDB$, $\angle{ACD}$ and $\angle{BDC}$ are corresponding interior angles whose sum is $180^\circ$. Thus $AC \parallel BD$. Since $AG$ is part of $AC$, $AG \parallel BD$. Both $AG \parallel BD$ and $GD \parallel AB$, so quadrilateral $DBAG$ is a parallelogram. It follows that $AG = BD = 20$ cm, and $CG = AC - AG = 80 - 20 = 60$ cm.

        Since $DBAG$ is a parallelogram, $GD = AB = 120$ cm. $\triangle{DCG}$ is right-angled, so

        $$
        CD = \sqrt{GD^2 - CG^2} = \sqrt{14400 - 3600} = \sqrt{10800} = 60\sqrt{3}
        $$

        By symmetry, $EF = CD = 60\sqrt{3}$.

        In $\triangle{DCG}$, $\tan{\angle{DGC}} = \dfrac{CD}{CG} = \dfrac{60\sqrt{3}}{60} = \sqrt{3}$, so $\angle{DGC} = 60^\circ$.

        It remains to find the lengths of the arcs $CHE$ and $DIF$. From earlier, $\angle{DGC} = 60^\circ$ and $GD \parallel AB$, so $\angle{BAG} = \angle{DGC} = 60^\circ$, and hence obtuse angle $\angle{CAE} = 120^\circ$. Let $\theta_1$ be the sector angle which subtends arc $CHE$; its measure is $360^\circ - 120^\circ = 240^\circ$, or $\frac{4\pi}{3}$ radians. Note that $\angle{ABD}$ and $\angle{BAG}$ are corresponding interior angles, so $\angle{ABD} = 180^\circ - \angle{BAG} = 120^\circ$. It follows that reflex angle $\angle{DBF} = 240^\circ$. Let $\theta_2$ be the sector angle which subtends arc $DIF$; its measure is $360^\circ - 240^\circ = 120^\circ$, or $\frac{2\pi}{3}$ radians.

        Using the formula for arc length with $r_1 = AC = 80$ and $\theta_1 = \frac{4\pi}{3}$, the length of arc $CHE$ is $r_1 \theta_1 = (80) \times \frac{4\pi}{3} = \frac{320\pi}{3}$.

        Using the formula for arc length with $r_2 = BD = 20$ and $\theta_2 = \frac{2\pi}{3}$, the length of arc $DIF$ is $r_2 \theta_2 = (20) \times \frac{2\pi}{3} = \frac{40\pi}{3}$.

        Therefore, the length of the belt is

        $$
        \begin{align*} \text{arc}~CHE + \text{arc}~DIF + EF + CD &= \frac{320\pi}{3} + \frac{40\pi}{3} + 60\sqrt{3} + 60\sqrt{3} \\ &= \frac{360\pi}{3} + 120\sqrt{3} \\ &= 120\pi + 120\sqrt{3} \\ &= 120\left(\pi + \sqrt{3}\right) ~\text{cm} \end{align*}
        $$
