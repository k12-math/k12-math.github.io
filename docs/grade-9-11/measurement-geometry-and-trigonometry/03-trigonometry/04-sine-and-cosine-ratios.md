---
title: "Lesson 4: Sine and Cosine Ratios"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1247"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 4: Sine and Cosine Ratios

## Let's Start Thinking

### Introduction

Problems involving triangles are much more commonplace than you might think. For example, for many centuries, the distances between objects in our solar system could only be estimated using the principle of parallax and geometry involving triangles.

[:material-image-outline: Figure: A woman looking through a telescope at the night sky, (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-04/MT3-04-P1/star-gazing.jpg){ .figure-link }

<small>Source: Star Gazing - Allexxandar/iStock/Getty Images</small>

As a more down-to-earth example, an adventurer might use a topographic map to work out how steep a trail is at certain points, so as to determine the difficulty of a particular route.

[:material-image-outline: Figure: A man climbing a mountain. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-04/MT3-04-P1/mountain-climber.jpg){ .figure-link }

<small>Source: Mountain Climber - kieferpix/iStock/Getty Images</small>

In this lesson, we will introduce the sine and cosine ratios as tools for problems involving triangles

!!! abstract "Lesson goals"

    <!-- -->

    -   Compute the sine and cosine ratio for an acute angle in a right-angled triangle given the side lengths.
    -   Solve for an unknown side length in a right-angled triangle using the sine or cosine ratio.
    -   Solve for an interior angle in a right-angled triangle using the inverse sine and cosine operations on your calculator.

### Try This

A block is placed near the end of a $2$ metre long horizontal board. The same end is then raised off of the ground so that the board becomes inclined. The block will slip when the angle between the board and the floor reaches $30^{\circ}$.

How high must the end of the board be raised for the block to slip?

![](../../../assets/cemc/measurement-geometry-and-trigonometry/23b836f9-try-this-ramp-example-1.svg)

## Trigonometric Ratios

### The Sine Ratio

Let's begin by formally defining the sine ratio.

!!! info ""

    In a right-angled triangle, the **sine** of an acute angle is the ratio of the length of the opposite side to the length of the hypotenuse.

    $\sin(\theta) = \dfrac{\text{opp}}{\text{hyp}}$

    ![Right triangle with one of the acute angles labelled theta, opposite side labelled opp, adjacent side labelled adj, and hypotenuse labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/72f33b1b-sin-cos-def.svg)

Note that in equations, we will always write sine without the "e". But we will still say "sine":

$\sin (\theta )=$ sine of theta.

Observe that this definition is very similar to the definition of the tangent ratio, $\tan(\theta) = \dfrac{\mathrm{opp}}{\mathrm{adj}}$. The difference here is that we use the hypotenuse instead of the adjacent side in the denominator.

### The Cosine Ratio

The cosine ratio is also defined in a similar way to the tangent ratio.

!!! info ""

    In a right-angled triangle, the cosine of an acute angle is the ratio of the length of the adjacent side to the length of the hypotenuse.

    $\cos(\theta) = \dfrac{\text{adj}}{\text{hyp}}$

    ![Right triangle with one of the acute angles labelled theta, opposite side labelled opp, adjacent side labelled adj, and hypotenuse labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/72f33b1b-sin-cos-def.svg)

For the sake of brevity, we will write cosine using the short form "cos". In speech, we may say the full word,, or we may just sound out the short form "cos".

$\cos (\theta) =$ cosine of theta.

Comparing this to the definitions of the tangent and sine ratios, we notice that each ratio involves a different pair of sides. This suggests that we will choose to make use of different ratios depending on what information is immediately available to us in a given problem.

### Example 1

!!! info ""

    Determine $\sin (\theta) = \dfrac{\mathrm{opp}}{\mathrm{hyp}}$ and $\cos (\theta) = \dfrac{\text{adj}}{\text{hyp}}$ for the right-angled triangle shown.

    ![The hypotenuse is unknown, side length 20 is next to theta, and the remaining side length is 21.](../../../assets/cemc/measurement-geometry-and-trigonometry/9838094a-ex-1-trig-1.svg)

??? success "Solution"

    With respect to the angle $\theta$:

    <!-- -->

    -   the opposite side length is equal to $21$ and
    -   the adjacent side length is equal to $20$.

    We can use the Pythagorean Theorem to calculate the length of the hypotenuse.

    $\text{hyp}$

    $=\sqrt{21^2+20^2}$

    $=29$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/daa89847-ex-1-trig-dtt.svg)

    We can now calculate the sine and cosine ratios using their definitions. We find:

    $\sin(\theta) = \dfrac{21}{29}$

    $\cos(\theta) = \dfrac{20}{29}$

### Explore This 1

#### Description

Modify the legs of the given triangle, with values between $1$ and $20$, to construct as many right triangles as you can with $\sin(\theta)=\dfrac{\text{opp}}{\text{hyp}}=\dfrac{3}{5}$. What is the value of $\cos(\theta)=\dfrac{\text{adj}}{\text{hyp}}$ for these triangles?

#### We will begin by finding two triangles that fit the criteria. Consider a right triangle with both legs having length $4$. In this case $\sin(\theta)=\dfrac{\text{opp}}{\text{hyp}}=\dfrac{4}{\sqrt{32}}$.

![A right triangle has legs of length 4 and 4, and a hypotenuse of length square root of 32.](../../../assets/cemc/measurement-geometry-and-trigonometry/764349e4-XT1_1.png)

Observe that if we decrease the length of the opposite side to $3$, then $\sin(\theta)=\dfrac{3}{5}$.

![A right triangle has legs of length 3 (opposite theta) and 4 (adjacent to theta), and a hypotenuse of length 5.](../../../assets/cemc/measurement-geometry-and-trigonometry/279ab5da-XT1_2.png)

For this triangle, $\cos(\theta)=\dfrac{4}{5}$.

Now consider increasing the length of the adjacent side to $8$. Now, $\sin(\theta)=\dfrac{3}{\sqrt{73}}$.

![A right triangle has legs of length 3 (opposite theta) and 8 (adjacent to theta), and a hypotenuse of length square root of 73.](../../../assets/cemc/measurement-geometry-and-trigonometry/c58d6a55-XT1_3.png)

Observe that if we now increase the length of the opposite side to $6$, then $\sin(\theta)=\dfrac{6}{10}=\dfrac{3}{5}$.

![A right triangle has legs of length 6 (opposite theta) and 8 (adjacent to theta), and a hypotenuse of length 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/72b4258b-XT1_4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

For this triangle, $\cos(\theta)=\dfrac{8}{10}=\dfrac{4}{5}$.

Continue your investigation, to see how many more triangles fit the criteria of $\sin(\theta)=\dfrac{3}{5}$. Remember to note the value of $cos(\theta)$ for each triangle.

#### Interactive Version

[Sine Ratio](https://ggbm.at/xgpy3ay7)

### Explore This 1 Summary

In the activity, you should have found that a sine ratio of 3 over 5 can be achieved in multiple ways. This is because a sine ratio only determines the shape of a triangle. It is not affected by the scale.

![Right triangle with angle theta, legs 3 and 4, and hypotenuse 5.](../../../assets/cemc/measurement-geometry-and-trigonometry/553b45e2-xt1-summary-small.svg)

![Right triangle with angle theta, legs 8 and 6, and hypotenuse 10.](../../../assets/cemc/measurement-geometry-and-trigonometry/6ecf3b59-xt1-summary-medium.svg)

![Right triangle with angle theta, legs 12 and 9, and hypotenuse 15.](../../../assets/cemc/measurement-geometry-and-trigonometry/35905155-xt1-summary-large.svg)

Recall the same was true of the tangent ratio. You may have also noticed that whenever the sine ratio was equal to 3 over 5, the cosine ratio was equal to 4 over 5. This is because a sine ratio of 3 over 5 specifies the same shape as a cosine ratio of 4 over 5, and vise versa. In particular, they both describe a triangle with side lengths in a 3 to 4 to 5 ratio.

Finally, you may have observed that all of the triangles with a particular sine or cosine ratio are similar. This goes back to the idea that the sine or cosine ratio only determines the shape, and any two triangles with the same shape are, by definition, similar.

### Trigonometry

Trigonometry, which comes from Greek words for triangle and measure, is the study of relationships involving the side lengths and angles of triangles.

Early mathematicians noticed something interesting specifically about right angle triangles. In a right-angled triangle, if one angle other than the right angle is known, then the third angle is determined by the fact that the sum of the three angles must be 180 degrees, and the shape of the triangle is fixed. An additional knowledge of one side length fixes the scale and determines the other two side lengths.

![Right triangle with one of the acute angles labelled theta, opposite side labelled opp, adjacent side labelled adj, and hypotenuse labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/72f33b1b-sin-cos-def.svg)

The trigonometric ratios sine, cosine, and tangent relate side lengths and angles of triangles, making them essential tools in trigonometry.

$\cos(\theta) = \dfrac{\text{adj}}{\text{hyp}}$

$\tan(\theta) = \dfrac{\text{opp}}{\text{adj}}$

### The SOH-CAH-TOA Mnemonic

Each trigonometric ratio is defined as a quotient of two side lengths in a right-angled triangle.

$$
\sin( \theta) = \frac{\mathrm{opp}}{\mathrm{hyp}} \qquad \cos (\theta) = \frac{\mathrm{adj}}{\mathrm{hyp}} \qquad \tan( \theta )= \frac{\mathrm{opp}}{\mathrm{adj}} \qquad
$$

These definitions, especially being so similar, can be tricky to remember. To help remember these definitions, it is common to form the mnemonic SOH-CAH-TOA. Each letter represents the first letter of each object in each equation, in the order in which they appear.

Consider the following example:

$$
\mathrm{SOH} \qquad \rightarrow \qquad \sin (\theta) = \frac{\mathrm{opp}}{\mathrm{hyp}}
$$

Here, the S represents sine of theta, the O stands for opposite, and H stands for hypotenuse. Putting this together in the form of a trigonometric ratio gives sine of theta equals opposite over hypotenuse.

### Check Your Understanding 1

#### Question

For the right triangle below, determine the values of the following trigonometric ratios for the angle $\theta$.

<!-- -->

a.  sine
b.  cosine
c.  tangent

![A right triangle. Angle theta is indicated, and the opposite and non-hypotenuse adjacent sides both have length 3.](../../../assets/cemc/measurement-geometry-and-trigonometry/03568865-CYU1.png)

Round your answer to two decimal places.

??? success "Answer"

    <!-- -->

    a.  $\sin(\theta)\approx0.71$
    b.  $\cos(\theta)\approx0.71$
    c.  $\tan(\theta)=1$

    **Feedback**

    The adjacent side length is equal to $3$ and the opposite side length is equal to $3$. Using the Pythagorean Theorem, we can calculate the hypotenuse length.

    $$
    \text{hyp}=\sqrt{3^2+3^2}=\sqrt{9+9}=4.243
    $$

    We can now evaluate all three trigonometric ratios.

    $$
    \begin{align*} \sin(\theta)&=\dfrac{\text{opp}}{\text{hyp}}=\dfrac{3}{4.243}\approx0.71\\ \cos(\theta)&=\dfrac{\text{adj}}{\text{hyp}}=\dfrac{3}{4.243}\approx0.71\\ \tan(\theta)&=\dfrac{\text{opp}}{\text{adj}}=\dfrac{3}{3}=1 \end{align*}
    $$

## Applications of Sine and Cosine

### Computing the Sine or Cosine of an Angle

Trigonometric ratios are defined with respect to a given angle. Using a calculator, we can compute the values of these ratios for arbitrary acute angles.

The sin and cos buttons on a calculator will compute the sine and cosine ratios to a very high precision for any angle.

!!! info ""

    Recall

    Don't forget to ensure that your calculator is in degrees (DEG) mode.

For example, using a calculator, we find that the sine of $40^{\circ}$ is approximately $0.643$. This means that the ratio of the opposite and hypotenuse side lengths in a right angle triangle with a slope angle of $40^{\circ}$ is roughly $0.643$.

$\texttt{sin(40) =}$

$\texttt{0.642787609}$

Similarly, a calculator shows us that the cosine of $40^{\circ}$ is approximately $0.766$. Again, this means that the ratio of the adjacent and hypotenuse side lengths in a right angle triangle with a slope angle of $40^{\circ}$ is roughly $0.766$.

$\texttt{cos(40) =}$

$\texttt{0.766044443}$

![Right triangle with angle 40 degrees, hypotenuse 1. Adjacent side is approximately 0.766. Opposite side is approximately 0.643](../../../assets/cemc/measurement-geometry-and-trigonometry/5064a6ed-computing-sin-cos-2.svg)

### Check Your Understanding 2

#### Question

Use your calculator to compute $\sin(17.7^{\circ})$ and $\cos(17.7^{\circ})$. Round your answers to two decimal places.

??? success "Answer"

    $\sin(17.7^{\circ})\approx0.30$ and $\cos(17.7^{\circ})\approx0.95$

    **Feedback**

    Using our calculator in degrees mode, we find

    $\sin(17.7^{\circ})=0.304\ldots$ and $\cos(17.7^{\circ})=0.952\ldots$

    Rounding off to two decimal places gives

    $\sin(17.7^{\circ})\approx0.30$ and $\cos(17.7^{\circ})\approx0.95$

    Let's return now to our Try This problem.

### Try This Revisited

!!! info ""

    A block is placed near the end of a $2$ metre long horizontal board. The same end is then raised off of the ground so that the board becomes inclined. The block will slip when the angle between the board and the floor reaches $30^{\circ}$.

    How high must the end of the board be raised for the block to slip?

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/23b836f9-try-this-ramp-example-1.svg)

??? success "Solution"

    At the moment the block slips, let's drop an imaginary vertical line from the end of the board to the ground to form a right-angled triangle.

    ![Block sliding down a 2 metre ramp at an angle of 30 degrees (from the horizontal). A right triangle is formed with adj labelling the horizontal and opp labelling height.](../../../assets/cemc/measurement-geometry-and-trigonometry/fbaaee53-try-this-ramp-example-revisited.svg)

    **Goal:** To determine the height (or opposite side length) of this right-angled triangle.

    We can do this with the sine ratio because it relates the opposite and hypotenuse side lengths.

    $$
    \sin (\theta)= \frac{\mathrm{opp}}{\mathrm{hyp}} \quad \implies \quad \mathrm{opp} = \mathrm{hyp} \cdot \sin ( \theta )
    $$

    Using our calculator, we find that $\sin (30^{\circ} )= 0.5$.

    Substituting this result and the board length of $2$ metres for the hypotenuse in the previous equation gives

    $$
    \mathrm{opp} = 2 (0.5) = 1
    $$

    Therefore, the end of the board must be raised to a height of $1$ metre for the block to slip.

    This example illustrates how to use the sine ratio to solve for the opposite side length in a right-angled triangle starting from the hypotenuse. A similar computation can be done to solve for the adjacent side length.

    !!! info ""

        In a right-angled triangle with a hypotenuse of length $L$:

        <!-- -->

        -   the opposite side length is given by $L \cdot \sin (\theta)$ and
        -   the adjacent side length is given by $L \cdot \cos (\theta)$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/43ae13a9-rampe-example-summary.svg)

### Check Your Understanding 3

#### Question

Anne is flying a kite and has let out $55$ metres of string. The kite string is taut and makes an angle of $6^{\circ}$ with the vertical. What is the height of the kite? Round your answer to the nearest metre.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/44f14ac3-CYU3.png)

??? success "Answer"

    The height of the kite is $55$ m.

    **Feedback**

    If we draw a horizontal line from the kite to the vertical, then we can form a right-angled triangle where the hypotenuse is given by the length of the kite string.

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-04/MT3-04-DTT/CYU3_2.png){ .figure-link }

    <small>Source: Children - Hibrada13/iStock/Getty Images</small>

    The height of the kite is represented by the side length adjacent to the given angle in this triangle. We can solve for this length using the cosine ratio.

    $$
    \cos(\theta)=\dfrac{\text{adj}}{\text{hyp}}\quad\implies\quad\text{adj}=\text{hyp}\cdot\cos(\theta)
    $$

    Substituting in $55$ for the hypotenuse length and $6^{\circ}$ for the angle gives

    $$
    \text{adj}=55(0.994\ldots)=54.698\ldots
    $$

    Therefore, the kite is flying at a height of approximately $55$ metres.

## Inverse Sine and Cosine Operations

### Finding the Angle for a Sine or Cosine Ratio

How do we find the angle corresponding to a particular sine or cosine ratio? Calculators have an inverse sine operation denoted sin<sup>-1</sup> and an inverse cosine operation denoted cos<sup>-1</sup>. These operations will compute the angle corresponding to a given ratio to a very high precision.

!!! info ""

    Recall

    Don't forget to ensure that your calculator is in degrees (DEG) mode.

When performing these operations, we say we are finding the "inverse sine" or "inverse cosine" of a ratio. For example, using the inverse sine operation, we find that the inverse sine of $\dfrac{3}{5}$ is approximately $36.9$.

$\texttt{sin}^{-1} \texttt{(3} \div \texttt{5)}=$​

$\texttt{36.86989765}$

This means that a sine ratio of $\dfrac{3}{5}$ corresponds to a slope angle of approximately $36.9^{\circ}$.

![Right triangle hypotenuse labelled 5 and opposite side labelled 3. Angle is 36.9 degrees](../../../assets/cemc/measurement-geometry-and-trigonometry/3defd3a3-computing-inverse-1.svg)

Similarly, a cosine ratio of $\dfrac{3}{5}$ corresponds to a slope angle of $53.1^{\circ}$.

$\texttt{cos}^{-1} \texttt{(3} \div \texttt{5)}=$​​​​​

$\texttt{53.13010235}$

![Right triangle hypotenuse labelled 5 and adjacent side labelled 3. Angle is 53.1](../../../assets/cemc/measurement-geometry-and-trigonometry/64f86126-computing-inverse-2.svg)

### Example 4

!!! info ""

    In the triangles below, two of the angles $a$, $b$ and $c$ are equal. Determine which angle is different from the other two.

    **Triangle 1 (Angle $a$)**

    ![Right triangle with angle a. Opposite of angle a is 12 and hypotenuse is 20.](../../../assets/cemc/measurement-geometry-and-trigonometry/650e0045-ex-4-compare-triangles-1.svg)

    **Triangle 2 (Angle $b$)**

    ![Right triangle with angle b. Opposite of angle b is 24 and adjacent is 30.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3fbf0cf-ex-4-compare-triangles-2.svg)

    **Triangle 3 (Angle $c$)**

    ![Right triangle with angle c. Adjacent to angle c is 28 and hypotenuse is 35.](../../../assets/cemc/measurement-geometry-and-trigonometry/17117ad8-ex-4-compare-triangles-3.svg)

In each triangle, we can use an inverse trigonometric operation to determine the angle of interest.

#### Solution — Angle $a$

Relative to the angle $a$, we know the opposite and hypotenuse side lengths.

Therefore, we should use the inverse sine operation to determine the angle. Doing so, we find that the angle $a$ is roughly equal to $36.9^{\circ}$.

$$
a = \sin^{-1}\left( \frac{\mathrm{opp}}{\mathrm{hyp}}\right) = \sin^{-1}\left(\frac{12}{20}\right) \approx 36.9^{\circ}
$$

![Right triangle with angle a. Opposite of angle a is 12 and hypotenuse is 20.](../../../assets/cemc/measurement-geometry-and-trigonometry/650e0045-ex-4-compare-triangles-1.svg)

#### Solution — Angle $b$

Relative to the angle $b$, we know the opposite and adjacent side lengths.

Therefore, we should use the inverse tangent operation to determine the angle. We find that the angle $b$is roughly equal to $38.7^{\circ}$.

$$
b = \tan^{-1}\left( \frac{\mathrm{opp}}{\mathrm{adj}}\right) = \tan^{-1}\left(\frac{24}{30}\right) \approx 38.7^{\circ}
$$

![Right triangle with angle b. Opposite of angle b is 24 and adjacent is 30.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3fbf0cf-ex-4-compare-triangles-2.svg)

Remember, we found that angle A was roughly equal to $36.9^{\circ}$. So one of these two angles must be the odd one out. We'll have to compare them to angle $c$ to find out which one.

#### Solution — Angle $c$

Relative to the angle $c$, we know the adjacent and hypotenuse side lengths.

Therefore, we should use the inverse cosine operation to determine the angle. Upon doing so, we find that angle $c$ is roughly equal to $36.9^{\circ}$.

$$
c = \cos^{-1}\left( \frac{\mathrm{adj}}{\mathrm{hyp}}\right) = \cos^{-1}\left(\frac{28}{35}\right) \approx 36.9^{\circ}
$$

![Right triangle with angle c. Adjacent to angle c is 28 and hypotenuse is 35.](../../../assets/cemc/measurement-geometry-and-trigonometry/17117ad8-ex-4-compare-triangles-3.svg)

#### Solution — Summary

To review, we have found:

$$
a \approx 36.9^{\circ} \qquad b \approx 38.7^{\circ} \qquad c \approx 36.9^{\circ}
$$

The value of angle $c$ is the same as the value of angle $a$. Angle $b$ is clearly different from the other two angles.

An alternate method for solving this problem is to compute the unknown side length of each triangle and test for similarity by checking that corresponding side lengths are in proportion. Try it out and see if you get the same result.

### Check Your Understanding 4

#### Question — Version 1

Determine the angle $\theta$ in degrees in the triangle shown. Round your answer to the nearest degree.

![Triangle ABC has right angle ACB, side lengths AC=5.9 and AB=14.2, and angle CAB is the unknown angle theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/2d3a6861-CYU4.png)

#### Answer — Version 1

$\theta=65^{\circ}$

#### Feedback — Version 1

Relative to the angle $\theta$, we are given the adjacent and hypotenuse side lengths. As such, we can determine the angle $\theta$ using the inverse cosine operation.

$$
\theta=\cos^{-1}\left(\dfrac{5.9}{14.2}\right)=65.449\ldots
$$

Therefore, the value of angle $\theta$ rounded to the nearest degree is $65^{\circ}$.

#### Question — Version 2

Determine the angle $\theta$ in degrees in the triangle shown. Round your answer to the nearest degree.

![Triangle ABC has right angle ACB, side lengths AC=5.1 and AB=12.4, and angle ABC is the unknown angle theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/0cd07152-CYU4_2.png)

#### Answer — Version 2

$\theta=24^{\circ}$

#### Feedback — Version 2

Relative to the angle $\theta$, we are given the opposite and hypotenuse side lengths. As such, we can determine the angle $\theta$ using the inverse sineoperation.

$$
\theta=\sin^{-1}\left(\dfrac{5.1}{12.4}\right)=24.286\ldots
$$

Therefore, the value of angle $\theta$ rounded to the nearest degree is $24^{\circ}$.

### Example 5

!!! info ""

    Kassie needs $70$ metres of a rope to rappel down the side of a cliff whose face is not quite vertical. The vertical distance from the base to the top of the cliff is known to be $65$ metres.

    To the nearest degree, what angle does the face of the cliff that Kassie rappels down make with the vertical?

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/30b6adcf-ex-5-cliff-1.svg)

??? success "Solution"

    We begin by constructing a right-angled triangle with the cliff face as the hypotenuse.

    ![Right triangle with hypotenuse 70, angle theta, and adjacent to theta is 65 metres (height of cliff).](../../../assets/cemc/measurement-geometry-and-trigonometry/e4b4de96-ex-5-cliff-2.svg)

    We label the angle between the vertical and the cliff face $\theta$. The vertical height of the cliff is represented by the adjacent side in this triangle. This means that we know the lengths of the adjacent and hypotenuse sides. As such, we can use the inverse cosine operation to determine the angle $\theta$.

    $$
    \cos (\theta) = \frac{\mathrm{adj}}{\mathrm{hyp}} \quad \implies \quad \theta = \cos^{-1} \left( \frac{\mathrm{adj}}{\mathrm{hyp}}\right)
    $$

    Substituting in the values of the side lengths we find

    $$
    \begin{align*} \theta &= \cos^{-1} \left( \frac{65}{70} \right) \\ \theta&\approx 21.8^{\circ} \end{align*}
    $$

    Therefore, the angle between the cliff face and the vertical is approximately $22^{\circ}$.

### Check Your Understanding 5

#### Question

Bryson is cycling his bike down a road with a uniform slope. According to an app on his phone, he cycles a total distance of $500$ metres while his elevation (vertical position) decreases by $35$ metres. What angle (in degrees) does the road make with the horizontal? Round your answer to two decimal places.

??? success "Answer"

    The road makes an angle of $4.01^{\circ}$ with the horizontal.

    **Feedback**

    Let $\theta$ be the angle between the road and the horizontal. We can form a right-angled triangle with the road as the hypotenuse and change in elevation as the side opposite to the angle $\theta$.

    ![A right triangle. Hypotenuse=500, opposite=35.](../../../assets/cemc/measurement-geometry-and-trigonometry/1abb77b2-CYU5.png)

    The angle can be determined using the inverse sine operation.

    $$
    \sin(\theta)=\dfrac{\text{opp}}{\text{hyp}}\quad\implies\quad\theta=\sin^{-1}\left(\dfrac{\text{opp}}{\text{hyp}}\right)
    $$

    Plugging in the values for the side lengths gives

    $$
    \theta=\sin^{-1}\left(\dfrac{35}{500}\right)\approx 4.013987^{\circ}
    $$

    Therefore, the angle between the road and the horizontal rounded to two decimal places is $4.01^{\circ}$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The field of study concerning relationships between the angles and side lengths of triangles is called trigonometry.

    -   For an acute angle in a right-angled triangle, the sine, cosine, and tangent ratios are more generally called trigonometric ratios and defined as follows:

        ![Right triangle with one of the acute angles labelled theta, opposite side labelled opp, adjacent side labelled adj, and hypotenuse labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/48d00c6d-sin-cos-def-translucent-background.svg)

        $\sin(\theta) = \dfrac{\text{opp}}{\text{hyp}}$

        $\cos(\theta) = \dfrac{\text{adj}}{\text{hyp}}$

        $\tan(\theta) = \dfrac{\text{opp}}{\text{adj}}$

    -   Trigonometric ratios can be used to solve for unknown side lengths of a right-angled triangle.

    <!-- -->

    -   Given an angle, we can use the trigonometric operations (i.e., the sin, cos, and tan buttons) on our calculators to find the corresponding trigonometric ratios.
    -   Given a trigonometric ratio, we can use the inverse trigonometric operations (i.e., the sin<sup>-1</sup>, cos<sup>-1</sup>, and tan<sup>-1</sup> buttons) on our calculators to find the corresponding angle.

### Take It With You

All of the sine and cosine ratios that we have found so far have been between $0$ and $1$.

Can you figure out why that is?

## Explore This 1

### Explore This 1

#### This review item is taken from* Trigonometric Ratios.

<div class="applet" style="aspect-ratio: 770 / 465"><iframe src="https://www.geogebra.org/material/iframe/id/xgpy3ay7/width/770/height/465/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/xgpy3ay7)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/xgpy3ay7#](https://ggbm.at/xgpy3ay7)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Trigonometric Ratios.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Applications of Sine and Cosine.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Applications of Sine and Cosine.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Inverse Sine and Cosine Operations.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Inverse Sine and Cosine Operations.

## Exercises

1.  In 1914, construction began on the Connaught Tunnel in British Columbia to allow trains to pass through the Selkirk Mountains. The track through this tunnel made an angle of just $0.544^{\circ}$ with the horizontal and the change in elevation from end-to-end was $76.7$ metres. Determine the length of the track to the nearest hundred metres.

    [:material-image-outline: Figure: An old black and white photo of one of the entrances to the tunnels. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-04/MT3-04-EAS/Connaught_Tunnel.jpg){ .figure-link }

    <small>Bain News Service. (ca. 1915) *Eastern Portal, Connaught Tunnel*. \[Photograph\] Retrieved from the Library of Congress, https://www.loc.gov/item/2014703317/</small>

2.  In $\triangle ABC$, the length of side $AB$ is $6$ cm, the length of side $BC$ is $10$ cm, and $\angle B = 70^{\circ}$. Determine the area of the triangle to the nearest cm<sup>2</sup>.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/2b84f06b-Q2-1.svg)

3.  Consider the following right-angled triangle $ABC$:

    ![Side AB is 3, AC is 5, and BC is 4, angle B is right, and angle A is theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/9d2e5dd8-Q3.svg)

    <!-- -->

    a.  Determine the sine, cosine, and tangent ratio of the angle $\theta$.
    b.  Use the inverse sine, inverse cosine, and inverse tangent operations to determine the angle $\theta$ to the nearest degree. (You should get the same result each time.)

4.  A ladder is leaned against the side of a house for a repair job. For safety reasons, the distance from the base of the ladder to the wall must be no less than one quarter of the length of the ladder. Determine the maximum angle to the nearest degree that the ladder can make with the horizontal while being safe. (Be sure to round your answer down to the nearest degree because rounding up would give an unsafe angle.)

5.  In Example 4 of this lesson, we used inverse trigonometric operations to compare the measures of $\angle a$, $\angle b$, and $\angle c$ in the triangles below and showed that angles $a$ and $c$ are equal.

    **Triangle 1 (Angle $a$)**

    ![Right triangle with angle a. Opposite of angle a is 12 and hypotenuse is 20.](../../../assets/cemc/measurement-geometry-and-trigonometry/650e0045-ex-4-compare-triangles-1.svg)

    **Triangle 2 (Angle $b$)**

    ![Right triangle with angle b. Opposite of angle b is 24 and adjacent is 30.](../../../assets/cemc/measurement-geometry-and-trigonometry/c3fbf0cf-ex-4-compare-triangles-2.svg)

    **Triangle 3 (Angle $c$)**

    ![Right triangle with angle c. Adjacent to angle c is 28 and hypotenuse is 35.](../../../assets/cemc/measurement-geometry-and-trigonometry/17117ad8-ex-4-compare-triangles-3.svg)

    <!-- -->

    a.  Use the Pythagorean Theorem and similarity instead of trigonometry to compare triangles $1$, $2$, and $3$ to argue that angles $\angle a$ and $\angle c$ are equal to each other but not equal to angle $\angle b$.
    b.  Compare this approach to the approach used in Example 4.

6.  A given trigonometric ratio determines the shape of a right-angled triangle but not its size.

    <!-- -->

    a.  Sketch and label the side lengths of three different right-angled triangles with an interior angle $\theta$ such that $\tan(\theta) = 1$.
    b.  Calculate $\sin(\theta)$ and $\cos(\theta)$ in each of these triangles.
    c.  What do you notice about your answers in part (b)? Explain why this makes sense.

7.  Two right-angled triangles, $\triangle ABC$ and $\triangle BCD$, have side $BC$ in common. The hypotenuse of $\triangle ABC$ is side $AB$ and the hypotenuse of $\triangle BCD$ is side $BC$.

    ![In triangle ABC, angle C is 90 degrees. In triangle BDC angle D is 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/475a5108-Q7.svg)

    Given that $AB = 18$ cm, $CD = 6$ cm, and $\angle A = 23^{\circ}$, determine the measure of $\theta = \angle BCD$ to the nearest degree.

8.  <!-- -->

    a.  Complete the following table. Give all values to three decimal places.

        | $\theta$ | $( \sin(\theta) )^2$ | $( \cos(\theta) )^2$ | $( \sin(\theta) )^2 + ( \cos(\theta) )^2$ |
        | --- | --- | --- | --- |
        | $0^{\circ}$ | $0$ | $1.000$ | $1.000$ |
        | $12^{\circ}$ |   |   |   |
        | $40^{\circ}$ |   |   |   |
        | $73^{\circ}$ |   |   |   |
        | $90^{\circ}$ |   |   |   |

    b.  The values in the final column suggest that $(\sin(\theta))^2 + (\cos(\theta))^2 = 1$ for any value of $\theta$. This turns out to be true and is often referred to as the Pythagorean trigonometric identity. Beginning with the Pythagorean Theorem, use the definitions of the sine and cosine ratios (i.e., $\sin(\theta) = \dfrac{\text{opp}}{\text{hyp}}$ and $\cos(\theta) = \dfrac{\text{adj}}{\text{hyp}}$) to prove this identity and see if you can explain where its name comes from.

??? success "Answers"

    1.  $8100$ m

    2.  $28$ cm<sup>2</sup>

    3.  <!-- -->

        a.  $\sin(\theta) = \dfrac{4}{5}$, $\cos(\theta) = \dfrac{3}{5}$, and $\tan(\theta) = \dfrac{4}{3}$
        b.  $\theta = \sin^{-1}\left(\dfrac{4}{5}\right) = \cos^{-1}\left(\dfrac{3}{5}\right) = \tan^{-1}\left(\dfrac{4}{3}\right) \approx 53^{\circ}$

    4.  $75^{\circ}$

    5.  <!-- -->

        a.  $a \approx 36.9^{\circ}$, $b \approx 38.7^{\circ}$, $c \approx 36.9^{\circ}$
        b.  Answers may vary. One advantage to this approach is that it does not require any trigonometric operations. One disadvantage is that more work is required to first argue that a pair of triangles is similar or not.

    6.  <!-- -->

        a.  Answers may vary.
        b.  $\sin(\theta) = \cos(\theta) = \dfrac{1}{\sqrt{2}}$
        c.  The sine and cosine ratios are equal to one another and the same in all three triangles.

    7.  $31^{\circ}$

    8.  <!-- -->

        a.  &nbsp;

            | $\theta$ | $( \sin(\theta) )^2$ | $( \cos(\theta) )^2$ | $( \sin(\theta) )^2 + ( \cos(\theta) )^2$ |
            | --- | --- | --- | --- |
            | $0^{\circ}$ | $0$ | $1.000$ | $1.000$ |
            | $12^{\circ}$ | $0.043$ | $0.957$ | $1.000$ |
            | $40^{\circ}$ | $0.413$ | $0.587$ | $1.000$ |
            | $73^{\circ}$ | $0.915$ | $0.085$ | $1.000$ |
            | $90^{\circ}$ | $1.000$ | $0$ | $1.000$ |

        b.  Answers may vary. Please see solutions.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Recall that the area of a triangle is given by

        $$
        \text{area} = \frac{1}{2} (\text{base}) \cdot (\text{height})
        $$

        We can use the side $BC$ with length $10$ as the base but we will need to do a bit of work to determine the height.

        First, construct an altitude from vertex $A$ intersecting side $BC$ at a new point $D$. Note that the altitude, $AD$, will meet side $BC$ at a right angle. Therefore, $\triangle ABD$ will be right-angled with side $AB$ as the hypotenuse.

        ![In triangle ABC, side AB is 6 cm, and angle B is 70 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/3be9c7cf-Q2-2.svg)

        Since we know the length of $AB$ and $\angle B$, we can use the sine ratio to get an equation for the length of $AD$.

        $$
        \sin(B) = \frac{AD}{AB} \quad \implies \quad AD = AB \cdot \sin(B)
        $$

        Substituting in known values, we find

        $$
        AD = AB \cdot \sin(B) = 6 \sin(70^{\circ}) \approx 5.64
        $$

        ![So, the height of triangle ABC is 5.64 cm. Recall the base is 10 cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/f111be23-Q2-3.svg)

        With the base length and height of $\triangle ABC$, we can now compute its area.

        $$
        \text{area} = \frac{1}{2} (\text{base}) \cdot (\text{height})\approx \frac{1}{2}(10)(5.64) = 28.2
        $$

        Therefore, the area of the triangle is approximately $28$ cm<sup>2</sup>.

    3.  There is no solution provided for this question.

    4.  Observe that the ladder, the house, and the ground form a right-angled triangle. Let us denote the angle that the ladder makes with the horizontal by $\theta$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/d0f92daf-Q4-2.svg)

        As stated in the question, the maximum value that $\theta$ can take while being safe occurs when the distance from the base of the ladder to the house is one quarter the length of the ladder. In other words, the ratio of the adjacent length to the hypotenuse length — that is, the cosine ratio — in our right-angled triangle is $1:4$.

        $$
        \cos(\theta) = \frac{\text{adj}}{\text{hyp}} = \frac{1}{4}
        $$

        Using the inverse cosine operation on a calculator, we solve for $\theta$.

        $$
        \theta = \cos^{-1} \left( \frac{1}{4} \right) \approx 75.5^{\circ}
        $$

        Therefore, after rounding down, we find that the maximum safe working angle to the nearest degree is $75^{\circ}$. (Note, rounding up to $76^{\circ}$ would give us an unsafe angle.)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The tangent ratio is the ratio of the opposite side length to the adjacent side length. Therefore, a tangent ratio of $1$ means that the opposite and adjacent side lengths are equal. The following three triangles are examples of such right-angled triangles.

            ![Angle theta has adjacent side 1, opposite side 1, and hypotenuse square root 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/1f2f5680-Q6-3.svg)

            ![Angle theta has adjacent side 2, opposite side 2, and hypotenuse square root 8.](../../../assets/cemc/measurement-geometry-and-trigonometry/ce717be1-Q6-2.svg)

            ![Angle theta has adjacent side 3, opposite side 3, and hypotenuse square root 18.](../../../assets/cemc/measurement-geometry-and-trigonometry/57fc7115-Q6-1.svg)

            Note, we constructed these triangles by choosing the opposite and adjacent lengths at random and then using the Pythagorean Theorem to compute the hypotenuse length.

        b.  In our first triangle, we find

            $$
            \sin(\theta) = \frac{\text{opp}}{\text{hyp}} = \frac{1}{\sqrt{2}}, \quad \cos(\theta) = \frac{\text{adj}}{\text{hyp}} = \frac{1}{\sqrt{2}}
            $$

            In our second triangle, we find

            $$
            \sin(\theta) = \frac{\text{opp}}{\text{hyp}} = \frac{2}{\sqrt{8}} = \frac{1}{\sqrt{2}}, \quad \cos(\theta) = \frac{\text{adj}}{\text{hyp}} = \frac{2}{\sqrt{8}}= \frac{1}{\sqrt{2}}
            $$

            In our third triangle, we find

            $$
            \sin(\theta) = \frac{\text{opp}}{\text{hyp}} = \frac{3}{\sqrt{18}}= \frac{1}{\sqrt{2}}, \quad \cos(\theta) = \frac{\text{adj}}{\text{hyp}} = \frac{3}{\sqrt{18}}= \frac{1}{\sqrt{2}}
            $$

        c.  In each case, the sine and cosine ratios are i) equal to one another and ii) their value is the same in all three triangles.

            <!-- -->

            i.  The first observation makes sense because the opposite and adjacent lengths are equal to one another in each triangle. Therefore, the sine and cosine ratios should be equal to one another.
            ii. The second observation makes sense because each right-angled triangle is the same shape (i.e., similar). More specifically, they are all $45^{\circ}-45^{\circ}-90^{\circ}$ triangles. Since trigonometric ratios are measures of shape (and not size), they should take the same values for all three triangles.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Using a calculator, we compute the following values:

            | $\theta$ | $( \sin(\theta) )^2$ | $( \cos(\theta) )^2$ | $( \sin(\theta) )^2 + ( \cos(\theta) )^2$ |
            | --- | --- | --- | --- |
            | $0^{\circ}$ | $0$ | $1.000$ | $1.000$ |
            | $12^{\circ}$ | $0.043$ | $0.957$ | $1.000$ |
            | $40^{\circ}$ | $0.413$ | $0.587$ | $1.000$ |
            | $73^{\circ}$ | $0.915$ | $0.085$ | $1.000$ |
            | $90^{\circ}$ | $1.000$ | $0$ | $1.000$ |

        b.  Consider an arbitrary right-angled triangle and label an acute angle $\theta$.

            ![Angle theta has adjacent side labelled adj, opposite side labelled opp, and hypotenuse labelled hyp.](../../../assets/cemc/measurement-geometry-and-trigonometry/38432ecd-Q8b.svg)

            Using the angle $\theta$ as a reference, we can label the sides as opposite ($\text{opp}$), adjacent ($\text{adj}$), and hypotenuse ($\text{hyp}$). By the Pythagorean Theorem, we have

            $$
            (\text{opp})^2 + (\text{adj})^2 = (\text{hyp})^2
            $$

            Dividing both sides by $(\text{hyp})^2$, we get

            $$
            \left(\frac{\text{opp}}{\text{hyp}}\right)^2 +\left(\frac{\text{adj}}{\text{hyp}}\right)^2 = 1
            $$

            Observe that the first term on the left-hand side of this equation is the sine ratio squared while the second term is the cosine ratio squared. Therefore, this is equivalent to writing

            $$
            (\sin(\theta))^2 + (\cos(\theta))^2 = 1
            $$

            We have proved the desired result. Moreover, we see that it is equivalent to the Pythagorean Theorem. In other words, it is a statement of the Pythagorean Theorem using trigonometric ratios. This is why it is often referred to as the Pythagorean trigonometric identity.
