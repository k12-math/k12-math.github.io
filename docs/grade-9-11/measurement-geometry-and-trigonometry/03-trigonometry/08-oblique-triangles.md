---
title: "Lesson 8: Oblique Triangles"
source: "https://courseware.cemc.uwaterloo.ca/46/161/assignments/1241"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 8: Oblique Triangles

## Let's Start Thinking

Up to this point, we have only concerned ourselves with right-angled and acute triangles — that is, triangles that do not have any obtuse angles. This means we have been overlooking a wide range of problems, involving everything from simple everyday objects to ancient Roman architecture.

[:material-image-outline: Figure: Triangular, wooden hangers. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-08/MT3-08-P1/hangers.jpg){ .figure-link }

<small>Source: Hangers - Spiderstock/E+/Getty Images</small>

[:material-image-outline: Figure: The Pantheon in Rome, Italy has an obtuse triangle roof top. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9005/MT3/MT3-08/MT3-08-P1/pantheon.jpg){ .figure-link }

<small>Source: Pantheon - nejdetduzen/iStock/Getty Images</small>

In this lesson, we will extend our usage of the sine, cosine, and tangent ratios to handle obtuse angles so that we can tackle these problems. This will require us to take extra care to deal with ambiguities that can arise when working with the sine ratio.

Note, the word "ambiguity" has a precise meaning here:

!!! info ""

    An ambiguity occurs when there is more than one solution to a given problem.

!!! abstract "Lesson goals"

    <!-- -->

    -   Compute the sine, cosine, and tangent ratios for obtuse angles.
    -   Determine the oblique angle or angles corresponding to a given trigonometric ratio.
    -   Solve an oblique triangle using the sine and cosine laws and correctly handle the ambiguous case of the sine law when encountered.

### Try This

In $\triangle ABC$, determine obtuse $\angle B$ to the nearest degree.

![Triangle ABC with side AC equal to 8, side BC equal to 6, and angle A equal to 40 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/e421cb45-try-this.svg)

## Trigonometric Ratios of Obtuse Angles

### Trigonometric Ratios for Acute Angles

!!! info ""

    An oblique triangle is any triangle that is not right-angled.

By this definition, the set of oblique triangles includes all acute triangles, but it also includes any triangle containing an obtuse angle.

Recall we defined the sine, cosine, and tangent trigonometric ratios for acute angles using ratios of the opposite, adjacent, and hypotenuse side lengths in right-angled triangles.

!!! info ""

    Recall

    ![A right angle triangle with angle theta labelled, as well as sides labelled hyp, opp, and adj.](../../../assets/cemc/measurement-geometry-and-trigonometry/82b6f0ec-trig-ratios-1.svg)

    <!-- -->

    -   $\sin(\theta) = \dfrac{\text{opp}}{\text{hyp}}$
    -   $\cos(\theta) = \dfrac{\text{adj}}{\text{hyp}}$
    -   $\tan(\theta) = \dfrac{\text{opp}}{\text{adj}}$

Can we extend these definitions to obtuse angles, that is, angles between $90^\circ$ and $180^\circ$? To help us see how to do this, let's think of the opposite and adjacent sides instead as the rise and run in a right-angled triangle with slope angle $\theta$.

<!-- -->

-   &nbsp;

![The opposite side is renamed rise. The adjacent side is renamed run.](../../../assets/cemc/measurement-geometry-and-trigonometry/4dc99f14-trig-ratios-2.svg)

### Explore This 1

#### Description

What happens to the sine, cosine, and tangent ratios for obtuse angles?

To begin, consider a right triangle with a slope angle of $45^\circ$.

![A right triangle. The side opposite angle theta is labeled 'rise'](../../../assets/cemc/measurement-geometry-and-trigonometry/98d29308-XT1_1.png)

<!-- -->

-   $\theta=45^{\circ}$
-   $AB=\text { hypotenuse }=1$
-   $AC=\text { rise }=0.707$
-   $BC=\text{run}=0.707$

The following are the trigonometric ratios of this triangle.

<!-- -->

-   $\sin (\theta)=\dfrac{\text { rise }}{\text { hyp }}=\dfrac{0.707}{1}=0.707$
-   $\cos (\theta)=\dfrac{\text{run}}{\text { hyp }}=\dfrac{0.707}{1}=0.707$
-   $\tan (\theta)=\dfrac{\text { rise }}{\text { run }}=\dfrac{0.707}{0.707}=1$

Next, consider a right triangle with a slope angle of $90^\circ$. Observe that this is a triangle with angles of $90^\circ$, $90^\circ$, and $0^\circ$.

![Triangle ABC, with B=C](../../../assets/cemc/measurement-geometry-and-trigonometry/04e41eec-XT1_3.png)

<!-- -->

-   $\theta=90^{\circ}$
-   $AB=\text { hypotenuse }=1$
-   $AC=\text { rise }=1$
-   $BC=\text{run}=0$

The following are the trigonometric ratios of this triangle.

<!-- -->

-   $\sin (\theta)=\dfrac{\text { rise }}{\text { hyp }}=\dfrac{1}{1}=1$
-   $\cos (\theta)=\dfrac{\text{run}}{\text { hyp }}=\dfrac{0}{1}=0$
-   $\tan (\theta)=\dfrac{\text { rise }}{\text { run }}=\dfrac{1}{0}\quad\text{Undefined}$

Next, consider the trigonometric ratios of a right triangle that is supplementary to an obtuse angle of $135^\circ$.

![A right triangle. The side opposite the angle supplementary to theta is labelled 'rise' and the adjacent side is labelled 'run'](../../../assets/cemc/measurement-geometry-and-trigonometry/5fbb5552-XT1_4.png)

Created with [GeoGebra](https://www.geogebra.org/).\
Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

<!-- -->

-   $\theta=135^{\circ}$
-   $AB=\text { hypotenuse }=1$
-   $AC=\text { rise }=0.707$
-   $BC=\text{run}={-0.707}$

The following are the trigonometric ratios of this triangle.

<!-- -->

-   $\sin (\theta)=\dfrac{\text { rise }}{\text { hyp }}=\dfrac{0.707}{1}=0.707$
-   $\cos (\theta)=\dfrac{\text{run}}{\text { hyp }}=\dfrac{{-0.707}}{1}={-0.707}$
-   $\tan (\theta)=\dfrac{\text { rise }}{\text { run }}=\dfrac{0.707}{{-0.707}}={-1}$

Continue on your own to explore the trigonometric ratios of other angles, including other angles greater than $90^\circ$.

Interactive Version

[Trig Ratios for Obtuse Angles](https://ggbm.at/npksstca)

### Explore This 1 Summary

In this activity, you may have noticed the following:

<!-- -->

-   For the special case when $\theta = 90^{\circ}$ exactly, the run goes to zero and the rise and hypotenuse coincide. Consequently,

    <!-- -->

    -   $\sin(90^{\circ}) = 1$
    -   $\cos(90^{\circ}) = 0$
    -   $\tan(90^{\circ}) \; \text{undefined}$

-   For obtuse angles ($90^{\circ} \lt \theta \lt 180^{\circ}$), the cosine and tangent ratios become negative.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/e3decdb9-xt-a.svg)

    <!-- -->

    -   $\sin(\theta) = \dfrac{{\text{rise}}}{\text{hyp}} {\gt 0}$
    -   $\cos(\theta) = \dfrac{{\text{run}}}{\text{hyp}} {\lt 0}$
    -   $\tan(\theta) = \dfrac{{\text{rise}}}{{\text{run}}} {\lt 0}$

-   For obtuse angles ($90^{\circ} \lt \theta \lt 180^{\circ}$), an acute right-angled triangle is formed next to the obtuse triangle with a slope angle of $180^{\circ} - \theta$.

### Computing Trigonometric Ratios of Obtuse Angles

A close inspection of the right-angled triangle formed for an obtuse angle $\theta$ reveals that it is congruent to the right-angled triangle with slope angle equal to the acute angle $180^{\circ} - \theta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7896ef11-congruent-triangles.svg)

Knowing that sine remains positive while cosine and tangent become negative for obtuse angles, this leads to the following identities relating trigonometric ratios of supplementary angles.

!!! info ""

    $$
    \begin{align*} \sin(\theta) &= \sin(180^{\circ}-\theta) \\ \cos(\theta) &= - \cos(180^{\circ}-\theta) \\ \tan(\theta) &= - \tan(180^{\circ}-\theta) \end{align*}
    $$

These identities provide a means of determining trigonometric ratios of obtuse angles by relating them to trigonometric ratios of acute angles. Conveniently, any scientific calculator will have been programmed to compute trigonometric ratios of obtuse angles directly while obeying these equations.

### Example 1

!!! info ""

    Determine $\sin(\theta)$, $\cos(\theta)$, and $\tan(\theta)$ for $\theta = 145^{\circ}$ to two decimal places of precision.

??? success "Solution"

    **Method 1: Relate to an Acute Angle**

    Using the identities for relating trigonometric ratios of supplementary angles, we have

    **Sine:**

    $$
    \begin{align*} \sin(145^{\circ}) &= \sin(180^{\circ}-145^{\circ}) \\ &= \sin(35^{\circ}) \end{align*}
    $$

    **Cosine:**

    $$
    \begin{align*} \cos(145^{\circ}) &= - \cos(180^{\circ}-145^{\circ}) \\ &= - \cos(35^{\circ}) \end{align*}
    $$

    **Tangent:**

    $$
    \begin{align*} \tan(145^{\circ}) &= - \tan(180^{\circ}-145^{\circ}) \\ &= - \tan(35^{\circ}) \end{align*}
    $$

    Next, we use a calculator to compute the sine, cosine, and tangent of $35^{\circ}$.

    **Sine:**

    $$
    \sin(35^{\circ}) \approx 0.57
    $$

    **Cosine:**

    $$
    \cos(35^{\circ}) \approx 0.82
    $$

    **Tangent:**

    $$
    \tan(35^{\circ}) \approx 0.70
    $$

    Therefore, we find $\sin(145^{\circ}) \approx 0.57$, $\cos(145^{\circ}) \approx -0.82$, and $\tan(145^{\circ}) \approx -0.70$.

    **Method 2: Calculate Directly**

    Using a calculator, we compute these trigonometric ratios directly.

    **Sine:**

    $$
    \sin(145^{\circ}) \approx 0.57
    $$

    **Cosine:**

    $$
    \cos(145^{\circ}) \approx - 0.82
    $$

    **Tangent:**

    $$
    \tan(145^{\circ}) \approx - 0.70
    $$

    Again, we find $\sin(145^{\circ}) \approx 0.57$, $\cos(145^{\circ}) \approx -0.82$, and $\tan(145^{\circ}) \approx -0.70$.

    **Compare the Two Methods**

    The second method is clearly faster than the first method since we had to use our calculator anyway. However, for certain problems, the identities relating the trigonometric ratios of supplementary angles will prove to be very helpful.

### Check Your Understanding 1

#### Question — Version 1

Using a calculator, determine $\sin (\theta), \cos (\theta),$ and $\tan (\theta)$ for $\theta=151.9^{\circ}$. Round your answer to three decimal places.

#### Answer — Version 1

$\begin{aligned} \sin(\theta)&=0.471\\ \cos(\theta)&=-0.882\\ \tan(\theta)&=-0.534 \end{aligned}$

#### Feedback — Version 1

Using a calculator, we find

$$
\begin{align*} \sin(151.9^\circ)&\approx0.471\\ \cos(151.9^\circ)&\approx-0.882\\ \tan(151.9^\circ)&\approx-0.534 \end{align*}
$$

#### Question — Version 2

Using a calculator, determine $\sin (\theta), \cos (\theta),$ and $\tan (\theta)$ for $\theta=101.2^{\circ}$. Round your answer to three decimal places.

#### Answer — Version 2

$\begin{aligned} \sin(\theta)&=0.981\\ \cos(\theta)&=-0.194\\ \tan(\theta)&=-5.05 \end{aligned}$

#### Feedback — Version 2

Using a calculator, we find

$$
\begin{align*} \sin(101.2^\circ)&=0.981\\ \cos(101.2^\circ)&=-0.194\\ \tan(101.2^\circ)&=-5.050 \end{align*}
$$

## Ambiguous Case of the Sine Law

### Obtuse Angles and Inverse Trigonometric Operations

Given an angle of $110^\circ$, we can use a calculator to quickly determine the following:

$$
\sin(110^{\circ}) \approx 0.940
$$

$$
\cos(110^{\circ}) \approx -0.342
$$

![A triangle with obtuse angle 110 degrees. One of the sides adjacent to the obtuse angle forms the hypotenuse of a right triangle whose legs form the altitude and extend the base of the original triangle. The height of the altitude is approximately 0.940. The length of the base extension is approximately 0.342.](../../../assets/cemc/measurement-geometry-and-trigonometry/3f398922-obtuse-inverse-trig-1a.svg)

Observe that we can reverse the cosine result. That is, if we are given a cosine ratio of $-0.342$, we can use the inverse cosine operation on a calculator to determine that the corresponding angle is roughly $110^\circ$.

$$
\cos^{-1}(-0.342) \approx 110^{\circ}
$$

Note that your calculator knows that the angle will be obtuse because the cosine ratio is negative. This doesn't work for the sine ratio. If we use the inverse sine operation on our calculator, we find that a sine ratio of $0.940$ corresponds to an angle of roughly $70^\circ$.

$$
\sin^{-1}(0.940) \approx 70^{\circ}
$$

![Angle is 70 degrees. The adj side length is approximately 0.342, hyp is 1 and opp is approx. 0.940](../../../assets/cemc/measurement-geometry-and-trigonometry/9e3cb89e-obtuse-inverse-trig-2.svg)

What is going on here? Unlike cosine and tangent, the sine ratio does not become negative for obtuse angles. Consequently, a calculator cannot tell if a particular sine ratio corresponds to an acute angle or the supplementary obtuse angle.

!!! info ""

    $\sin(\theta) = \sin(180^{\circ}-\theta)$

    $\cos(\theta) = - \cos(180^{\circ}-\theta)$

    $\tan(\theta) = - \tan(180^{\circ}-\theta)$

This is because $70^{\circ}$ is supplementary to $110^{\circ}$ and both result in the same sine ratio.

$$
\sin(70^{\circ}) \approx 0.940
$$

A calculator has no way of knowing if the angle for a given sine ratio is acute or obtuse so, by default, it returns the acute angle.

Let's look at an example where this ambiguity is important.

### Example 2

!!! info ""

    Determine the obtuse angle $\theta$ with $\sin(\theta)=\dfrac{1}{2}$.

??? success "Solution"

    Using the inverse sine operation on a calculator, we find

    $$
    \sin^{-1}\left(\frac{1}{2}\right) = 30^{\circ}
    $$

    As expected, our calculator outputs an acute angle. But we are told in the question that we are looking for an obtuse angle.

    ![A right triangle with angle 30 degrees. opp measures 1 and hyp measures 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/12339752-ex-2-1.svg)

    Since we know that the sine ratios of supplementary angles are equal, the angle we are actually looking for is the obtuse angle supplementary to $30^\circ$.

    $$
    \theta = 180^{\circ} - 30^{\circ} = 150^{\circ}
    $$

    ![A right triangle with angle supplementary to an angle of 150 degrees. opp measures 1 and hyp measures 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/ffeab1f7-ex-2-2.svg)

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/938c9a31-ex-2-3.svg)

    Therefore, the angle $\theta$ is equal to $150^{\circ}$.

### Check Your Understanding 2

#### Question — Version 1

Determine the obtuse angle $\theta$ with $\sin (\theta)=0.83$. Round your answer to one decimal place of precision.

#### Answer — Version 1

The obtuse angle is $123.9^\circ$

#### Feedback — Version 1

Using the inverse sine operation on a calculator, we find

$$
\sin ^{-1}(0.83) \approx 56.1^{\circ}
$$

The obtuse angle with the same sine ratio is supplementary to this one.

$$
\theta \approx 180^{\circ}-56.1^{\circ} \approx 123.9^{\circ}
$$

Therefore, the angle $\theta$ is approximately $123.9^{\circ} .$

#### Question — Version 2

Determine the obtuse angle $\theta$ with $\sin (\theta)=0.56$. Round your answer to one decimal place of precision.

#### Answer — Version 2

The obtuse angle is $145.9^\circ$

#### Feedback — Version 2

Using the inverse sine operation on a calculator, we find

$$
\sin ^{-1}(0.56) \approx 34.1^{\circ}
$$

The obtuse angle with the same sine ratio is supplementary to this one.

$$
\theta \approx 180^{\circ}-34.1^{\circ} \approx 145.9^{\circ}
$$

Therefore, the angle $\theta$ is approximately $123.9^{\circ} .$

### Explore This 2

#### Description

How many triangles can be constructed if $\angle A=32^{\circ}$, $AB=13$, and $B C=8 ?$

Place point $A$ on a horizontal line. Starting with $\angle A$, draw $AB$ above the horizontal line. The height, $BC$, drops down from point $B$ to the horizontal line creating a $90^\circ$ angle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/2d2e8d15-XT2_1.png)

Consider line $BC$ that pivots at point $B$.

![Line BC pivots on point B, C moves toward point A and approaches the line](../../../assets/cemc/measurement-geometry-and-trigonometry/cc9235fc-XT2_2.png)

![Line BC pivots on point B, C moves away from point A and approaches the line](../../../assets/cemc/measurement-geometry-and-trigonometry/6d9a8805-XT2_4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

A triangle is formed when point $C$ lies on the horizontal line creating $\triangle ABC$. Continue your exploration for triangles formed in this way.

#### Interactive Version

[Sine Law Ambiguous Case](https://ggbm.at/m7wnxsad)

### Explore This 2 Summary

In the activity above, you may have observed the following:

<!-- -->

-   There are two distinct triangles, $\triangle ABC$ and $\triangle ABC'$, which can be constructed provided $\angle C$ is not a right angle.

    ![Triangle ABC with C prime lying on AC such that BC prime is equal to BC. AB is equal to 10. BC is equal to 6. Angle A is equal to 30 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/d2c8f9b5-xt-summary.svg)

-   In $\triangle ABC$, the angle opposite to $AB$ is acute. In $\triangle ABC'$, the angle opposite to $AB$ is obtuse. In fact, these angles turn out to be supplementary.

Let's look now at what can happen when we overlook these observations while solving a triangle.

### The Ambiguous Case of the Sine Law

Consider the triangle given in the diagram above with $AB=10$, $BC=6$, and $\angle A = 30^{\circ}$. The first step in solving this triangle would be to use the sine law to get an equation for the sine of $\angle C$.

$$
\frac{\sin(A)}{a} = \frac{\sin(C)}{c}
$$

Rearranging and substituting known values, we get

$$
\begin{align*} \sin(C) &= \frac{c}{a} \cdot \sin(A) \\ &= \frac{10}{6} \cdot \sin(30^{\circ}) \\&= \frac{5}{6} \end{align*}
$$

Next, we would use the inverse sine operation on a calculator to determine $\angle C$.

$$
\sin(C) = \frac{5}{6} \quad \implies \quad \angle C = \sin^{-1}\left(\frac{5}{6}\right) \approx 56^{\circ}
$$

This is where we must be careful. Our calculator ignores the possibility that $\angle C$ is the obtuse angle supplementary to this value (i.e., $180^{\circ} - 56^{\circ} = 124^{\circ}$). There are actually two triangles that can be constructed using the given information. As such, we call this the ambiguous case of the sine law.

!!! info ""

    It is possible that two distinct oblique triangles can be constructed given two side lengths and one opposing angle. In this case, we say that the solution is **ambiguous**.

    ![Triangle ABC with another line equal to BC shown. This line is connected from B to a point along AC.](../../../assets/cemc/measurement-geometry-and-trigonometry/158bcaaa-ambiguous-1.svg)

    ![Triangle ABC with another line equal to BC shown. This line is connected from B to a point along the extended line AC.](../../../assets/cemc/measurement-geometry-and-trigonometry/089acefe-ambiguous-2.svg)

Let's return now to our Try This problem with the possibility of encountering ambiguous cases in mind.

### Try This Revisited

!!! info ""

    In $\triangle ABC$, determine obtuse $\angle B$ to the nearest degree.

    ![Triangle ABC with angle A equal to 40 degrees, side AC equal to 8, and side BC equal to 6.](../../../assets/cemc/measurement-geometry-and-trigonometry/656a06bd-try-this-1.svg)

??? success "Solution"

    Observe that we are given two side lengths and one opposing angle.

    <!-- -->

    -   $BC = 6.0$
    -   $AC = 8.0$
    -   $\angle A = 40^{\circ}$

    Therefore, we should keep in mind the possibility that we will be able to construct two triangles consistent with these parameters.

    To begin, let us apply the sine law to get an equation for $\sin(B)$.

    $$
    \frac{\sin(A)}{BC} = \frac{\sin(B)}{AC}
    $$

    Rearranging and substituting known values, we get

    $$
    \begin{align*} \sin(B) &= \frac{AC}{BC} \cdot \sin(A) \\ &= \frac{8.0}{6.0} \cdot \sin(40^{\circ}) \\ & \approx 0.857 \end{align*}
    $$

    Using the inverse sine operation, we find

    $$
    \begin{align*} \angle B &= \sin^{-1}\left(0.857\right) \\ & \approx 59^{\circ} \end{align*}
    $$

    At this point that we note that the supplementary angle $180^{\circ} - 59^{\circ} = 121^{\circ}$ will also give a sine ratio of approximately $0.857$. We have encountered the ambiguous case of the sine law. We illustrate the two cases below.

    ![Triangle ABC with angle B equal to 121 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/8568cf9d-try-this-2.svg)

    ![Triangle ABC with angle B equal to 59 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/b57091c5-try-this-3.svg)

    Fortunately, in this problem, we can remove the ambiguity. Recall that the question specifically states that $\angle B$ is obtuse. This means that we can eliminate $\angle B \approx 59^{\circ}$ as a possibility leaving us with $\angle B \approx 121^{\circ}$.

    In conclusion, $\angle B$ is approximately equal to $121^{\circ}$.

### Check Your Understanding 3

#### Question

In $\triangle D E F,$ determine obtuse $\angle D$.

![Triangle DEF. angle F=29.7 degrees, EF=13.5, DE=10.9. Obtuse angle D is the desired unknown.](../../../assets/cemc/measurement-geometry-and-trigonometry/694a62cb-CYU3_1.png)

Round your answer to one decimal place of precision.

??? success "Answer"

    $\angle D$ is approximately $142.1^\circ$

    **Feedback**

    We are given the following information

    $$
    D E=10.9, \quad E F=13.5, \quad \angle F=29.7^{\circ}
    $$

    By the sine law, we have

    $$
    \dfrac{\sin (D)}{E F}=\dfrac{\sin (F)}{D E} \quad \Longrightarrow \quad \sin (D)=\dfrac{E F}{D E} \cdot \sin (F)=\dfrac{13.5}{10.9} \cdot \sin \left(29.7^{\circ}\right)=0.613 \ldots
    $$

    Using the inverse sine operation, we find

    $$
    \sin ^{-1}(0.613 \ldots) \approx 37.9^{\circ}
    $$

    Since we are told that $\angle D$ is obtuse, it must be the angle supplementary to this value.

    $$
    \angle D \approx 180.0^{\circ}-37.9^{\circ}=142.1^{\circ}
    $$

    Therefore, $\angle D$ is approximately $142.1^{\circ}$

### Recognizing the Ambiguous Case

If we are given side lengths and angles of a triangle, then only one triangle with those properties can be constructed if the given information includes

<!-- -->

-   three side lengths, or
-   two side lengths and their contained angle, or
-   one side length and any two angles.

On the other hand, if the information we are given includes two side lengths and an angle that is *not* the angle contained by the two sides, then it is possible that two triangles with those properties can be constructed. How can we quickly determine if this is the case for a given triangle?

As an example, consider again the triangle given in the Try This problem with $A = 40^{\circ}$, $a = 6$, and $b=8$ but suppose we are not told that $\angle B$ is obtuse.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/656a06bd-try-this-1.svg)

If we reorient this triangle so that the side whose length is not known acts as the base, then we can use the known angle, $\angle A$, and the adjacent known side length, $b$, to compute the height, $h$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/195a1cff-recognizing-ambiguous-1.svg)

$$
\sin(A) = \frac{h}{b} \quad \implies \quad h = b \cdot \sin(A) = 8 \sin(40^{\circ}) \simeq 5.1
$$

The length of $BC$ is equal to $6$ which is greater than this height. As such, $BC$ is long enough to reach $AB$ which means that at least one triangle could be formed. However, since the length of $BC$ is also less than the length of $AC$, it is possible for $BC$ to meet up with $AB$ in two different locations. In other words, two triangles can be formed with the given measurements.

**Triangle 1**

![Note that angle b is obtuse and side AB is short compared to triangle 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/cd35525d-recognizing-ambiguous-2.svg)

**Triangle 2**

![Note that angle b is acute and side AB is long compared to triangle 2.](../../../assets/cemc/measurement-geometry-and-trigonometry/bda9984b-recognizing-ambiguous-3.svg)

Therefore, when solving this triangle, we should expect to encounter the ambiguous case of the sine law.

This procedure can be generalized to quickly recognize if one is dealing with the ambiguous case of the sine law or otherwise.

### Explore This 3

#### Description

How many different triangles can be constructed with vertices $A, B,$ and $C$ when $\angle A$ and side lengths $a$ and $b$ are given? Note: $h=b \cdot \sin (A)$ denotes the height of the triangle.

<!-- -->

-   Place point $A$ on a horizontal line. Starting with $\angle A$, draw $AC$ with length $b$ above the horizontal line. The height, $h$, drops down from point $C$ to the horizontal line creating a $90^\circ$ angle.
-   Consider line $CB$ that pivots at point $C$. A triangle is formed when point $B$ lies on the horizontal line creating $\triangle ABC$.
-   Start with $CB$, of length $a$, lying directly on $h$.

**Case 1:** $a\lt h$

$CB$ does not reach the horizontal line.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/27361e17-XT3_1.png)

**Case 2:** $a= h$

$CB$ reaches the horizontal line, and does not extend past it.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/02e6202a-XT3_2.png)

**Case 3:** $h\lt a\lt b$

$CB$ extends past the horizontal line.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/71224e4c-XT3_3a.png)

When pivoted towards point $A$, $CB$ can reach the horizontal line.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/e16f636c-XT3_3b.png)

When point $B$ is pivoted away from point $A$, $CB$ can reach the horizontal line.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/581fda90-XT3_3c.png)

**Case 4:** $b\lt a$

$CB$ extends past the horizontal line. When pivoted towards point $A$, point $B$ will reach past point $A$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/5baf6ae2-XT3_4b.png)

When point $B$ is pivoted away from point $A$, $CB$ can reach the horizontal line.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8c5ee976-XT3_4a.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Interactive Version

[Recognizing the Ambiguous Case of the Sine Law](https://ggbm.at/qvtwnmk8)

### Explore This 3 Summary

From this activity, we observe that one can determine the number of triangles that can be formed with the vertices $A$, $B$, and $C$ given lengths $a$ and $b$ and $\angle A$ by completing the following steps:

<!-- -->

1.  Reorient the triangle so that the unknown side, $AB$, is the base. Observe that the known angle will be adjacent to this base.

2.  Use the sine ratio to compute the height of $\triangle ABC$ in this orientation.

    $$
    \sin(A) = \frac{h}{b} \quad \implies \quad h = b \cdot \sin(A)
    $$

3.  Compare the length of the side opposite to the known angle, $a$, to both the height of the triangle, $h$, and the side length, $b$.

    <!-- -->

    i.  If $0 \lt a \lt h$, then it is not possible to form a triangle at all.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/f0ed69f1-xt3-summary-1.svg)

    ii. If $a = h$, then $BC$ would coincide with the height of the triangle in this orientation making $\triangle ABC$ a right-angled triangle.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/3830a01d-xt3-summary-2.svg)

    iii. If $h \lt a \lt b$, then $BC$ could meet $AB$ in two places. In one case, $\angle B$ would be acute and in the other case, it would be obtuse. This is the ambiguous case.

        $\angle B$ **Obtuse**

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/b680e391-xt3-summary-3.svg)

        $\angle B$ **Acute**

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/c61a10f8-xt3-summary-4.svg)

    iv. If $a \geq b$, then a single triangle would be formed.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/74a04ada-xt3-summary-5.svg)

### Check Your Understanding 4

#### Question — Version 1

How many triangles with vertices $A, B$ and $C$ can be constructed with the following measurements?

$$
\angle A=30^{\circ}, \quad a=B C=12, \quad b=A C=24
$$

Number of triangles that can be constructed is:

<!-- -->

a.  none
b.  one
c.  two

Answer — Version 1

<!-- -->

b.  one

#### Feedback — Version 1

Observe that we are given two sides and an angle not contained by those two sides. As such, it will either be the case that one triangle, two triangles (i.e., the ambiguous case), or no triangles can be constructed with the given measurements.

In order to determine which situation we are in, let us begin by sketching $\triangle A B C$ with the side whose length is unknown, $A B$, as the base.

![The altitude of triangle ABC from point C to base AB is labelled h.](../../../assets/cemc/measurement-geometry-and-trigonometry/471630af-CYU4_1_1.png)

In this orientation, the height of the triangle is given by

$$
h=b \cdot \sin (A)=24 \sin \left(30^{\circ}\right)=12
$$

Since $B C=h$, a right triangle can be formed with the given measurements. No other triangle can be formed in this case.

![Side BC=12 meets side AB at a right angle.](../../../assets/cemc/measurement-geometry-and-trigonometry/7395c840-CYU4_1_2.png)

#### Question — Version 2

How many triangles with vertices $A, B$ and $C$ can be constructed with the following measurements?

$$
\angle A=53.1^{\circ}, \quad a=B C=43, \quad b=A C=45
$$

Number of triangles that can be constructed is:

<!-- -->

a.  none
b.  one
c.  two

#### Answer — Version 2

<!-- -->

c.  two

#### Feedback — Version 2

Observe that we are given two sides and an angle not contained by those two sides. As such, it will either be the case that one triangle, two triangles (i.e., the ambiguous case), or no triangles can be constructed with the given measurements.

In order to determine which situation we are in, let us begin by sketching $\triangle A B C$ with the side whose length is unknown, $A B$, as the base.

![The altitude of triangle ABC from point C to base AB is labelled h.](../../../assets/cemc/measurement-geometry-and-trigonometry/471630af-CYU4_1_1.png)

In this orientation, the height of the triangle is given by

$$
h=b \cdot \sin (A)=45 \sin \left(53.1^{\circ}\right) \simeq 36
$$

Since $h\lt B C\lt A C,$ two triangles can be formed with the given measurements. This is the ambiguous case.

![Side BC=43 meets side AB at an acute angle, and at an obtuse angle, creating two distinct triangles.](../../../assets/cemc/measurement-geometry-and-trigonometry/f711d014-CYU4_2.png)

#### Question — Version 3

How many triangles with vertices $A, B$ and $C$ can be constructed with the following measurements?

$$
\angle A=36.9^{\circ}, \quad a=B C=5, \quad b=A C=20
$$

Number of triangles that can be constructed is:

<!-- -->

a.  none
b.  one
c.  two

#### Answer — Version 3

<!-- -->

a.  none

#### Feedback — Version 3

Observe that we are given two sides and an angle not contained by those two sides. As such, it will either be the case that one triangle, two triangles (i.e., the ambiguous case), or no triangles can be constructed with the given measurements.

In order to determine which situation we are in, let us begin by sketching $\triangle A B C$ with the side whose length is unknown, $A B$, as the base.

![The altitude of triangle ABC from point C to base AB is labelled h.](../../../assets/cemc/measurement-geometry-and-trigonometry/471630af-CYU4_1_1.png)

In this orientation, the height of the triangle is given by

$$
h=b \cdot \sin (A)=20 \sin \left(36.9^{\circ}\right) \simeq 12
$$

Since $0\lt B C\lt h$, no triangle can be formed with the given measurements.

![Side BC=5 is not long enough to meet side AB.](../../../assets/cemc/measurement-geometry-and-trigonometry/a46b2095-CYU4_3.png)

## Solving Oblique Triangles

When solving oblique triangles, we can employ the same approaches that we used for acute triangles. However, we will need to be mindful of ambiguous cases when using a sine ratio to determine an angle. Fortunately, we can make use of a clever observation to help us avoid any pitfalls.

Let's look at an example to see where we might run into trouble.

### Example 3

!!! info ""

    Determine $\angle B$ and $\angle C$ in $\triangle ABC$ to one decimal place of precision.

    ![Triangle ABC with side AC equal to 10.2, side AB equal to 19.3, and angle A equal to 48.7 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/70317653-ex-3-1.svg)

??? success "Solution"

    We are given the following information about $\triangle ABC$:

    <!-- -->

    -   $AB = 19.3$
    -   $AC = 10.2$
    -   $\angle A = 48.7^{\circ}$

    **Step 1: Determine $BC$**

    Observe that we know two side lengths and the contained angle. This means we should use the cosine law to determine the unknown side length. Writing out the cosine law so as to include $\angle A$ we have

    $$
    \begin{align*} {BC}^2 = {AB}^2 + {AC}^2 - 2({AB})({AC})\cos(A) \end{align*}
    $$

    Taking the positive square root and substituting in the appropriate values, we find

    $$
    \begin{align*} BC &= \sqrt{{AB}^2 + {AC}^2 - 2({AB})({AC})\cos(A)} \\ &= \sqrt{(19.3)^2 + (10.2)^2 - 2(19.3)(10.2)\cos(48.7^{\circ})} \\ &\approx 14.72 \end{align*}
    $$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/ad5b4729-ex-3-2.svg)

    Note, we will keep four significant digits throughout our calculation so as to avoid round off error in the final answer.

    **Step 2: Determine a Second Angle**

    We now have one opposing angle-side pair and two other sides. This means that we can use the sine law to solve for a second angle. Should we solve for $\angle B$ or $\angle C$ first? Let's compare what happens if we solve for $\angle B$ first versus solving for $\angle C$ first.

    **Find $\angle B$ first:**

    Applying the sine law, we have

    $$
    \frac{\sin(B)}{AC} =\frac{\sin(A)}{BC}
    $$

    Solving for $\sin(B)$ this gives

    $$
    \begin{align*} \sin(B) &= \frac{AC}{BC} \cdot \sin(A) \\ &\approx \frac{10.2}{14.72} \cdot \sin(48.7^{\circ}) \\ &\approx 0.5206 \end{align*}
    $$

    The inverse sine operation on our calculator gives us the acute angle corresponding to this sine ratio.

    $$
    \begin{align*} \sin^{-1}( 0.5206) \approx 31.4^{\circ} \end{align*}
    $$

    Since we know that $\angle B$ is oblique, it could be equal to this acute angle or the obtuse angle supplementary to this one. That is,

    $$
    \begin{align*} \angle B &\approx 31.4^{\circ} \text{ or }148.6^{\circ} \end{align*}
    $$

    **Find $\angle C$ first:**

    Applying the sine law, we have

    $$
    \frac{\sin(C)}{AB} =\frac{\sin(A)}{BC}
    $$

    Solving for $\sin(C)$ this gives

    $$
    \begin{align*} \sin(C) &= \frac{AB}{BC} \cdot \sin(A) \\ &\approx \frac{19.3}{14.72} \cdot \sin(48.7^{\circ}) \\ &\approx 0.9850 \end{align*}
    $$

    The inverse sine operation on our calculator gives us the acute angle corresponding to this sine ratio.

    $$
    \begin{align*} \sin^{-1}( 0.9850) \approx 80.1^{\circ} \end{align*}
    $$

    Since we know that $\angle C$ is oblique, it could be equal to this acute angle or the obtuse angle supplementary to this one. That is,

    $$
    \begin{align*} \angle C &\approx 80.1^{\circ} \text{ or }99.9^{\circ} \end{align*}
    $$

    Both approaches appear to have generated two possible values for the angle we were solving for. We will need to reason which values are correct. We can do this for $\angle B$ immediately.

    Recall, we already know that $\angle A = 48.7^{\circ}$. So, if $\angle B \approx 148.6^{\circ}$, then the sum of $\angle A$ and $\angle B$ would exceed $180^{\circ}$. This is not possible. Therefore, we can eliminate $148.6^{\circ}$ as a possibility for $\angle B$ leaving us with

    $$
    \angle B \approx 31.4^{\circ}
    $$

    We cannot make a similar argument just yet to eliminate one of the two options for $\angle C$. Instead, if we solved for $\angle C$ first, we would need to keep track of two possible values for $\angle C$ and make an argument later on to figure out which one is correct. Since this would involve a lot more work, let's keep our value for $\angle B$ only and move on.

    **Step 3: Solve for the Final Angle**

    Using the known values of $\angle A$ and $\angle B$, we can solve for $\angle C$ using the fact that the sum of the interior angles must be equal to $180^{\circ}$.

    $$
    \begin{align*} \angle C &\approx 180.0^{\circ} - 48.7^{\circ} - 31.4^{\circ} \\&= 99.9^{\circ} \end{align*}
    $$

    As expected, $\angle C$ is equal to one of the two values that the sine law gave us in step 2.

    In summary, we have found that $\triangle ABC$ has the following interior angles:

    $\angle A = 48.7^{\circ}$

    $\angle B \approx 31.4^{\circ}$

    $\angle C \approx 99.9^{\circ}$

    ![Angle C is 99.9 degrees; angle B is 31.4 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/a69bb64e-ex-3-3.svg)

### Avoiding Ambiguous Cases

In the example above, the best approach was the one where we found $\angle B$ first. This is because we were able to argue that $\angle B$ could not be obtuse. It turns out there is a simpler way to make this argument than the one we used above. The trick is to recognize that a triangle will only ever have at most one obtuse angle and if a triangle does have an obtuse angle, it will be opposite to the longest side.

!!! info ""

    If an oblique triangle has an obtuse angle, then it must be opposite to the longest side.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/b1d30ed3-important-fact.svg)

This means that if we are solving for an angle opposite to a side that is *not* the longest side, then we know that the angle must be acute. This removes any ambiguity associated with solving for the angle corresponding to a given sine ratio.

This is why finding $\angle B$ first in the example above is the best approach. Since $AC$ is not the longest side, we can safely assume that $\angle B$ must be acute. In other words, we remove any temporary ambiguity that would arise from applying the sine law.

For comparison, $\angle C$ is opposite to the longest side, $AB$. Therefore, we cannot apply this reasoning to immediately determine if $\angle C$ should be equal to the acute angle or obtuse angle yielded by the sine law.

!!! info ""

    When using the sine law to solve for the interior angles of an oblique triangle, if possible, solve for the smallest two angles first to avoid ambiguous answers.

Note, when possible, one could also avoid ambiguous answers by applying the cosine law instead of the sine law. This is because there is only ever one oblique angle corresponding to a given cosine ratio.

### Check Your Understanding 5

#### Question

In $\triangle J K L,$ determine $\angle K$ and $\angle L$.

![Triangle JKL. Angle J=25.8 degrees; JL=27.7; JK=20.4](../../../assets/cemc/measurement-geometry-and-trigonometry/cc6bb70c-CYU5_1.png)

Round answers to one decimal place.

??? success "Answer"

    $\angle L=43.6^\circ$

    $\angle K=110.6^\circ$

    **Feedback**

    **Step 1: Determine** $K L$

    We begin by using the cosine law to determine the length of side $K L .$

    $$
    \begin{align*} K L &=\sqrt{J K^{2}+J L^{2}-2(J K)(J L) \cos (J)} \\ &=\sqrt{(20.4)^{2}+(27.7)^{2}-2(20.4)(27.7) \cos \left(25.8^{\circ}\right)} \\ & \approx 12.88 \end{align*}
    $$

    **Step 2: Determine a Second Angle**

    Next, we determine $\angle L$ using the sine law. Note, we choose $\angle L$ because it is one of the two smallest angles in $\triangle J K L$ . As such, we know that it must be acute. We do not solve for $\angle K$ because it is the largest angle in $\triangle J K L$ meaning it may be acute or obtuse. We would like to avoid this ambiguity.

    The sine law gives us

    $$
    \begin{align*} \frac{\sin (L)}{J K}=\frac{\sin (J)}{K L} \quad \Longrightarrow \quad \sin (L)&=\frac{J K}{K L} \cdot \sin (J) \\ & \approx \frac{20.4}{12.88} \cdot \sin \left(25.8^{\circ}\right) \\ & \approx 0.6893 \end{align*}
    $$

    Using the inverse sine operation, we find

    $$
    \angle L \approx \sin ^{-1}(0.6893) \approx 43.6^{\circ}
    $$

    **Step 3: Determine the Final Angle**

    We now solve for the final angle.

    $$
    \angle K \approx 180.0^{\circ}-25.8^{\circ}-43.6^{\circ}=110.6^{\circ}
    $$

    Therefore, $\angle K \approx 110.6^{\circ}$ and $\angle L \approx 43.6^{\circ}$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The sine, cosine, or tangent ratio for an obtuse angle can be computed using a calculator or by relating it to the sine, cosine, or tangent ratio, respectively, of the supplementary acute angle using the following identities:

        <!-- -->

        -   $\sin(\theta) = \sin(180^{\circ}-\theta)$
        -   $\cos(\theta) = -\cos(180^{\circ}-\theta)$
        -   $\tan(\theta) = -\tan(180^{\circ}-\theta)$

    -   There may be two oblique angles corresponding to a given sine ratio. In this case, we would say the angle is ambiguous.

    -   When using the sine law to determine the angles in an oblique triangle, we should always attempt to solve for the smaller two angles first since they are guaranteed to be acute.

### Take It With You

Using your calculator, compute the sine and cosine ratios of a few angles between $180^{\circ}$ and $360^{\circ}$.

<!-- -->

1.  What do you notice about the signs of each ratio from $180^{\circ}$ to $270^{\circ}$, and from $270^{\circ}$ to $360^{\circ}$?
2.  What happens precisely at $270^{\circ}$?

Try to make sense of your observations by defining the sine and cosine ratios in terms of the rise, run, and hypotenuse of:

<!-- -->

-   an acute right-angled triangle, $\triangle ACD$, formed next to the oblique triangle, $\triangle ABC$, for $180^{\circ} \lt \theta \lt 270^{\circ}$, and

![AD is run in the negative direction and DC is rise in the negative direction.](../../../assets/cemc/measurement-geometry-and-trigonometry/f3d94a47-tiwy-1.svg)

<!-- -->

-   an acute right-angled $\triangle ABC$ for $270^{\circ} \lt \theta \lt 360^{\circ}$.

![AB goes towards the right and is labelled the run. BC moves down and is labelled the rise. AC is labelled hyp. At point A theta wraps around the point.](../../../assets/cemc/measurement-geometry-and-trigonometry/9bba719f-tiwy-2.svg)

Note, in these diagrams $\angle BAC = 360^{\circ} - \theta$.

## Explore This 1

### Explore This 1

#### This review item is taken from* Trigonometric Ratios of Obtuse Angles.

<div class="applet" style="aspect-ratio: 791 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/npksstca/width/791/height/500/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/npksstca)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/npksstca#](https://ggbm.at/npksstca)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Trigonometric Ratios of Obtuse Angles.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Ambiguous Case of the Sine Law.

## Explore This 2

### Explore This 2

#### This review item is taken from* Ambiguous Case of the Sine Law.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/m7wnxsad/width/800/height/500/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/m7wnxsad)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/m7wnxsad#](https://ggbm.at/m7wnxsad)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Ambiguous Case of the Sine Law.

## Explore This 3

### Explore This 3

#### This review item is taken from* Ambiguous Case of the Sine Law.

<div class="applet" style="aspect-ratio: 800 / 680"><iframe src="https://www.geogebra.org/material/iframe/id/qvtwnmk8/width/800/height/680/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/qvtwnmk8)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/qvtwnmk8#](https://ggbm.at/qvtwnmk8)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Ambiguous Case of the Sine Law.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Solving Oblique Triangles.

## Exercises

1.  The diagram illustrates the crank and piston assembly of an automobile engine. If $PQ=5.32$ cm, $PR=6.18$ cm, and $\angle QPR=116^\circ$, calculate the length of $QR$ correct to two decimal places.

    ![The crank makes a triangle with segments QP, PR, and RQ connecting with the piston at point R.](../../../assets/cemc/measurement-geometry-and-trigonometry/7536e7c6-Q1.svg)

2.  A coaxial cable must be laid to connect point $A$ on the mainland to an island station at point $B$. From points $A$ and $C$ on the mainland, a surveyor finds that $\angle BAC=105^\circ$ and $\angle BCA=39^\circ$. If $AC$ is $300$ m, find the length of the cable required to the nearest metre.

3.  For each description, determine whether there are two, one, or no triangles which satisfy the measures given. Find the values of all interior angles if triangles exist. Round your answers to the nearest degree.

    <!-- -->

    a.  $\triangle ABC:~a = 6,~ b = 24, ~\angle B = 38^\circ$
    b.  $\triangle DEF:~d = 15, ~e = 9,~\angle E = 34^\circ$
    c.  $\triangle GHI:~g = 120,~ h = 92,~\angle H = 42^\circ$
    d.  $\triangle JKL:~j = 3, ~k = 5, ~\angle J = 41^\circ$
    e.  $\triangle MNO:~m = 19, ~n = 17,~\angle M = 6^\circ$
    f.  $\triangle PQR:~p = 27, ~q = 12, ~\angle Q = 37^\circ$

4.  Triangle $ABC$ is drawn with $AB=25$ and $\angle ABC=30^\circ$.

    <!-- -->

    a.  What is the minimum length of $AC$?
    b.  Determine all possible lengths of $AC$ that would allow two different triangles to be drawn.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/96fed31c-Q4-1.svg)

5.  A pilot, flying due east, is radioed that there is a nasty storm straight ahead. The pilot is instructed to turn the plane $20^\circ$ to the north and continue on this heading for one hour. After the one hour, the pilot turns an acute angle towards the south to head back to the original flight path. It takes the pilot $40$ minutes to meet the original flight path and turn the plane to again head due east. If the plane flew at a constant speed of $726$ km/h, how much time was lost from the original flight plan? Give your answer to the nearest minute.

6.  <!-- -->

    a.  In $\triangle ABC$, $a=6$, $b=7$, and $c=5$. Find the area of $\triangle ABC$. Round your answer to one decimal place.
    b.  For any acute triangle $ABC$, show that the area of $\triangle ABC$ is equal to $\dfrac12ac\sin\left( B\right)$.
    c.  For any oblique triangle $ABC$, show that the area of $\triangle ABC$ is equal to $\dfrac12ac\sin\left( B\right)$.

7.  In $\triangle DEF$, $d = 11$ and $e = 16$. Determine the possible measures for $\angle D$, rounded to one decimal place, so that

    <!-- -->

    a.  $\triangle DEF$ has one solution;
    b.  $\triangle DEF$ has two solutions.

8.  Two fishing boats, $F$ and $G$, are $115$ nautical miles (nm) apart when they each hear the same emergency SOS call from a cruise ship. The captain of $F$ estimates that she is $72$ nm from the cruise ship and the fishing boats can travel at $44$ knots.

    !!! info ""

        Did You Know?

        The nautical mile (nm) is a unit of measurement in the air and on water and the knot is its corresponding unit of speed.

        $$
        \begin{align*} 1 \text{ nm }&=1852 \text{ m}\\ 1 \text{ knot}& = 1 \text{ nm/h} \end{align*}
        $$

    <!-- -->

    a.  The captain of $F$ measures that from her perspective, the angle between their sight line to the cruise ship and their sight line to boat $G$ is $31^\circ$. How long will it take each boat to reach the cruise ship? Round your answer to $1$ decimal place.
    b.  Suppose the $31^\circ$ in part a) is instead the angle measured by the captain of $G$ between their sight line to the cruise ship and their sight line to boat $F$. Determine all possible values for how long it will take boat $G$ to reach the cruise ship. Round your answer to $1$ decimal place.

9.  Two ships with underwater sonar detection equipment have located the wreckage of an old sailing ship on the sea floor. The wreck $W$ is located on the bottom of a vertical plane $ABW$ which passes through the ships on the surface at points $A$ and $B$. When the distance $AB$ between the ships is $6000$ m, the angles of depression to the wreck are $\angle WAB=73^\circ$ and $\angle WBA=41^\circ$. Determine all possible values of the depth of the wrecked ship to the nearest metre.

    !!! info ""

        When an object is sighted below an observer's horizontal plane, the angle between the observer's line of sight and the horizontal is called the **angle of depression**.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/5a5552bc-Defn-2.svg)

10. To determine the distance between two inaccessible mountain peaks, $M$ and $S$, a base line of $400$ m is laid out between the points $P$ and $Q$ in the valley below. Angles at $P$ and $Q$ are measured to obtain $\angle MPS=68^\circ$, $\angle MPQ=107^\circ$, $\angle MQS=60^\circ$, and $\angle PQS=112^\circ$. Determine the distance $MS$, to the nearest metre.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/7bb384b8-Q10-1.svg)

??? success "Answers"

    1.  $9.76$ cm

    2.  $321$ m

    3.  <!-- -->

        a.  One triangle: $\angle A=9^\circ, \angle C=133^\circ$
        b.  Two triangles: $\angle D=69^\circ, \angle F=77^\circ$ or $\angle D=111^\circ, \angle F=35^\circ$
        c.  Two triangles: $\angle G=61^\circ, \angle I=77^\circ$ or $\angle G=119^\circ, \angle I=19^\circ$
        d.  No triangle
        e.  One triangle, $\angle N=5^\circ, \angle O=169^\circ$
        f.  No triangle

    4.  <!-- -->

        a.  $AC=12.5$
        b.  $12.5\lt AC\lt25$

    5.  $9$ minutes

    6.  <!-- -->

        a.  $14.7$
        b.  See solutions for details.
        c.  See solutions for details.

    7.  <!-- -->

        a.  $\angle D\approx43.4^\circ$
        b.  $0 \lt \angle D\lt43.4^\circ$

    8.  <!-- -->

        a.  $G:~1.5$ hours, $F:~1.6$ hours
        b.  $3.2$ hours if $\angle S$ is acute or $1.3$ hours if $\angle S$ is obtuse

    9.  $4121$ m below if the wreck is on the ocean bottom between the ships or $7104$ m below if Ship $A$ is between the wreck and Ship $B$.

    10. $925$ m

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Let's draw a diagram of $\triangle ABC$ with $\angle A=105^\circ$, $\angle C=39^\circ$, and $AC=300$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/5d471f6f-Q2.svg)

        Next, we determine the missing angle and then apply the sine law to find $AB$.

        $$
        \begin{align*} \angle B&=180^\circ-105^\circ-39^\circ=36^\circ \end{align*}
        $$

        Now, we use the sine law to find $AB$

        $$
        \begin{align*} \dfrac{AB}{\sin\left(C\right)}&=\dfrac{AC}{\sin\left(B\right)}\\ \dfrac{AB}{\sin\left(39^\circ\right)}&=\dfrac{300}{\sin\left(36^\circ\right)}\\ AB&=\dfrac{300\sin\left(39^\circ\right)}{\sin\left(36^\circ\right)}\\ &\approx 321.2 \end{align*}
        $$

        The length of cable needed is $321$ m.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The minimum length of $AC$ would occur when $AC$ is perpendicular to $BC$.

            ![Right triangle ABC has angle B = 30 degrees, AB = 25, and angle C = 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/a423df3b-Q4-3.svg)

            $\begin{aligned} \sin\left(30^\circ\right)&=\dfrac{AC}{25}\\ AC&=25\sin\left(30^\circ\right)\\ &=12.5 \end{aligned}$

            The minimum length of $AC$ is $12.5$.

        b.  From part a), we know that when $AC=12.5$ there is exactly one possible triangle that can be drawn. If $AC$ is increased slightly (i.e., $AC\gt 12.5$), then two possible triangles can be drawn, $\triangle ABC$ and $\triangle ABC'$.

            ![Triangle ABC has AB = 25, and angle B = 30 degrees. Point C prime is drawn on BC. AC and AC prime are equal.](../../../assets/cemc/measurement-geometry-and-trigonometry/2d606b6e-Q4-2.svg)

            However, as $AC$ continues to increase, the position of the point $C'$ approaches point $B$ until $AB=AC'=25$. At this point, $\triangle ABC'$ can no longer be formed.

            Therefore, two triangles can be formed when $12.5 \lt AC \lt 25$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  To find the area of $\triangle ABC$, we need the measures of the base and height of the triangle.

            Let $D$ be the point on $BC$ so that $AD$ is perpendicular to $BC$ and $AD=h$ is the height of $\triangle ABC$.

            ![Acute triangle ABC has lengths AB = 5, BC = 6, and AC = 7.](../../../assets/cemc/measurement-geometry-and-trigonometry/e4f8d70d-Q6-1.svg)

            In $\triangle ABD$, $\sin\left( B\right)=\dfrac h5$ so $h=5\sin\left( B\right)$.

            In $\triangle ABC$, by the cosine law,

            $$
            \begin{align*} \cos\left( B\right)&=\dfrac{{AB}^2+{BC}^2-{AC}^2}{2\left(AB\right)\left(BC\right)}\\ \cos\left( B\right)&=\dfrac{5^2+6^2-7^2}{2\left(5\right)\left(6\right)}\\ \cos\left( B\right)&=\dfrac15\\ \angle B&\approx78.5^\circ \end{align*}
            $$

            The area of $\triangle ABC$ is

            $$
            \begin{align*} A&=\dfrac12 \left(\text{base}\right)\left(\text{height}\right)\\ &\approx\dfrac12\left(6\right)\left(5\sin\left(78.5^\circ\right)\right)\\&\approx14.7\end{align*}
            $$

        b.  Similar to part a), to find the area of $\triangle ABC$, we need the expressions for the base and height of the triangle.

            Let $D$ be the point on $BC$ so that $AD$ is perpendicular to $BC$ and $AD=h$ is the height of $\triangle ABC$.

            ![Acute triangle ABC has side lengths AB = c, BC = a, and AC = b.](../../../assets/cemc/measurement-geometry-and-trigonometry/88f96965-Q6-2.svg)

            In $\triangle ABD$, $\sin\left( B\right)=\dfrac hc$ so $h=c\sin\left( B\right)$.

            The area of $\triangle ABC$ is

            $$
            \begin{align*} A&=\dfrac12 \left(\text{base}\right)\left(\text{height}\right)\\ &=\dfrac12\left(a\right)\left(c\sin\left( B\right)\right)\\ &=\dfrac12ac\sin\left( B\right) \end{align*}
            $$

        c.  To find the area of oblique $\triangle ABC$, with $\angle B\gt90^\circ$, we need the expressions for the base and height of the triangle.

            Let $D$ be the point on the extended side $BC$ so that $AD$ is perpendicular to $BC$ and $AD=h$ is the height of $\triangle ABC$.

            ![Obtuse triangle ABC has side lengths AB = c, BC = a, and AC = b. The height of the triangle lies outside of the triangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/d19db051-Q6-3.svg)

            In $\triangle ABD$, $\sin\left(180^\circ -\ B\right)=\dfrac hc$. Since $\sin\left(180^\circ - B\right)=\sin\left( B\right)$ then $h=c\sin\left( B\right)$.

            The area of $\triangle ABC$ is

            $$
            \begin{align*} A&=\dfrac12 \left(\text{base}\right)\left(\text{height}\right)\\ &=\dfrac12\left(a\right)\left(c\sin\left( B\right)\right) \\ &=\dfrac12ac\sin\left( B\right) \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  To determine how long it will take the fishing boats to reach the cruise ship, we need to know the distance from the cruise ship to each boat.

            Let $S$ represent the position of the cruise ship. A labelled diagram of the situation helps to show that we can apply the cosine law to determine the distance $SG$.

            ![Triangle SFG has angle F = 31 degrees, FS = 72 nm, and FG = 115 nm.](../../../assets/cemc/measurement-geometry-and-trigonometry/bacb61e1-Q8-1.svg)

            $$
            \begin{align*} {SG}^2&={SF}^2+{FG}^2-2\left(SF\right)\left(FG\right)\cos\left( F\right)\\ SG&\approx\sqrt{(72)^2+(115)^2-2\left(72\right)\left(115\right)\cos\left(31^\circ\right)}\\ &\approx 64.92 \end{align*}
            $$

            To find the time needed, we divide distance by speed.

            $$
            \begin{align*} \text{Time}_G&\approx \frac{64.92}{44}\approx1.48\\ \text{Time}_F&\approx\frac{72}{44}\approx1.64 \end{align*}
            $$

            It will take boat $G$ approximately $1.5$ hours and boat $F$ approximate $1.6$ hours to reach the cruise ship.

        b.  If the $31^\circ$ is measured from the perspective of boat $G$, there are two possible scenarios for the position of the vessels.

            **Scenario 1: $\angle S$ is acute**

            ![Triangle FGS has angle G = 31 degrees, FG = 115 nm and SF = 72 nm.](../../../assets/cemc/measurement-geometry-and-trigonometry/01b9bd96-Q8-2.svg)

            Apply the sine law then solve $\triangle SFG$.

            $$
            \begin{align*} \dfrac{\sin\left( S\right)}{115}&=\dfrac{\sin\left(31^\circ\right)}{72}\\ \sin\left( S\right)&=\dfrac{115\sin\left(31^\circ\right)}{72}\\ \angle S&=\sin^{-1}\left(\dfrac{115\sin\left(31^\circ\right)}{72}\right)\\ &\approx55.35^\circ \end{align*}
            $$

            $$
            \angle F\approx180^\circ-55.35^\circ-31^\circ=93.65^\circ
            $$

            $$
            \begin{align*} \dfrac{SG}{\sin\left( F\right)}&=\dfrac{72}{\sin\left(31^\circ\right)}\\ SG&\approx\dfrac{72\sin\left(93.65^\circ\right)}{\sin\left(31^\circ\right)}\\ &\approx139.5 \end{align*}
            $$

            In this scenario, it would take boat $G$ approximately $\dfrac{139.5}{44}$ or $3.2$ hours to reach the cruise ship.

            **Scenario 2: $\angle S$ is obtuse**

            ![Triangle SFG has angle G = 31 degrees, FG = 115 nm, and SF = 72 nm.](../../../assets/cemc/measurement-geometry-and-trigonometry/5340764e-Q8-3.svg)

            If $\angle S$ is obtuse, its measure is the supplement of the angle found in Scenario 1.

            $$
            \begin{align*} \angle S&\approx180^\circ-55.35^\circ\\ \angle S&=124.65^\circ \end{align*}
            $$

            $$
            \begin{align*} \angle F&\approx180^\circ-124.65^\circ-31^\circ=24.35^\circ \end{align*}
            $$

            $$
            \begin{align*} SG&\approx\dfrac{72\sin\left(24.35^\circ\right)}{\sin\left(31^\circ\right)}\\ &\approx57.64 \end{align*}
            $$

            In this scenario, it would take boat $G$ approximately $\dfrac{57.6}{44}$ or $1.3$ hours to reach the cruise ship.

    9.  There is no solution provided for this question.

    10. Let $T$ be the intersection of $PS$ and $MQ$.

        In $\triangle PTQ$, $\angle TPQ = 107^\circ-68^\circ=39^\circ$, $\angle TQP = 112^\circ-60^\circ=52^\circ$, and $\angle PTQ = 180^\circ-52^\circ-39^\circ=89^\circ$.

        ![M and S are the mountain tops. P and Q are in a valley and are separated by 400 m. Angles at P and Q are measured to obtain MPS = 68 degrees, MPQ = 107 degrees, MQS = 60 degrees, and PQS = 112 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/3f4a317c-Q10-2.svg)

        We have the most information for $\triangle TPQ$ so we will find the distances $TP$ and $TQ$ then work to find the distances of $\triangle MTS$.

        Applying the sine law to $\triangle TPQ$ ,

        $$
        \begin{align*} \dfrac{TP}{\sin\left(52^\circ\right)}&=\dfrac{400}{\sin\left(89^\circ\right)}\\ TP&=\dfrac{400\sin\left(52^\circ\right)}{\sin\left(89^\circ\right)}\\ &\approx315.3 \end{align*}
        $$

        $$
        \begin{align*} \dfrac{TQ}{\sin\left(39^\circ\right)}&=\dfrac{400}{\sin\left(89^\circ\right)}\\ TQ&=\dfrac{400\sin\left(39^\circ\right)}{\sin\left(89^\circ\right)}\\ &\approx251.8 \end{align*}
        $$

        In $\triangle MTP$, $TP\approx 315.3$, $\angle MTP = 180^\circ-89^\circ=91^\circ$, and $\angle PMT = 180^\circ-91^\circ-68^\circ=21^\circ$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/d7b3d694-Q10-3.svg)

        Applying the sine law, we can find the distance $MT$.

        $$
        \begin{align*} \dfrac{MT}{\sin\left(68^\circ\right)}&=\dfrac{TP}{\sin\left(21^\circ\right)}\\ MT&\approx\dfrac{315.3\sin\left(68^\circ\right)}{\sin\left(21^\circ\right)}\\ &\approx815.6 \end{align*}
        $$

        In $\triangle STQ$, $TQ\approx251.8$, $\angle STQ = 180^\circ-89^\circ=91^\circ$, and $\angle QST = 180^\circ-91^\circ-60^\circ=29^\circ$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a15b1157-Q10-4.svg)

        Applying the sine law again, we can find the distance $ST$.

        $$
        \begin{align*} \dfrac{ST}{\sin\left(60^\circ\right)}&=\dfrac{TQ}{\sin\left(29^\circ\right)}\\ ST&\approx\dfrac{251.8\sin\left(60^\circ\right)}{\sin\left(29^\circ\right)}\\ &\approx449.8 \end{align*}
        $$

        Lastly for $\triangle MTS$, $MT\approx815.6$, $ST\approx449.8$, and $\angle MTS=89^\circ$, so we can apply the cosine law.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/e77c7280-Q10-5.svg)

        $$
        \begin{align*} MS^2&=MT^2+ST^2-2\left(MT\right)\left(ST\right)\cos\left(\angle MTS\right)\\ MS&\approx\sqrt{815.6^2+449.8^2-2\left(815.6\right)\left(449.8\right)\cos\left(89^\circ\right)}\\ &\approx924.5 \end{align*}
        $$

        Therefore, the distance $MS$ is approximately $925$ m.
