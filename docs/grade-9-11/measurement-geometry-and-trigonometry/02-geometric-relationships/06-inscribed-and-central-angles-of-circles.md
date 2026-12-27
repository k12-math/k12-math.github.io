---
title: "Lesson 6: Inscribed and Central Angles of Circles"
source: "https://courseware.cemc.uwaterloo.ca/46/160/assignments/1236"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 6: Inscribed and Central Angles of Circles

## Let's Start Thinking

### Angles in Circles

If you are a fan of classic science fiction television shows, you may recognize this image as a stylized logo from a TV show called *Star Trek*. This television show first aired in the 1960s and had several other spin shows and movies.

![The Star Trek logo, an arrowhead mounted on an oval field.](../../../assets/cemc/measurement-geometry-and-trigonometry/9a9d9714-Star-Trek-Logo.jpg)

<small>Source: Derek Springer. (2008, February 9). Star Trek 014. Retrieved from https://www.flickr.com/photos/dbspringer/2256283845/ and licensed under [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/). Cropped from original.</small>

This logo is included here because one of the properties we will study in this lesson is sometimes colloquially known as the Star Trek Theorem, because the associated diagram looks a lot like the Star Trek logo.

![A circle with centre O has points on the circumference A, B, and C such that angle ACB is x and angle AOB is 2x.](../../../assets/cemc/measurement-geometry-and-trigonometry/4656721e-StarTrekLogoInTheorem.svg)

This lesson continues our study of properties of circles, focusing especially on those properties that involve angles within circles.

!!! abstract "Lesson goals"

    <!-- -->

    -   Calculate the area of the sector of a circle.
    -   Calculate arc length within a circle.
    -   Determine properties of circles related to angles within a circle.
    -   Solve problems involving angles in circles.

### Try This

A square $ABCD$, with side length $2$, is inscribed in a circle. In other words, square $ABCD$ is drawn such that its vertices lie on a circle. The point $E$ is on the shorter arc of the circle from $A$ to $B$. Determine the numerical value of $AE^2+BE^2+CE^2+DE^2$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/853e9755-TryThis.svg)

## Sectors of a Circle

### Circle Terminology and Facts

In this part of the lesson, we will study something called the sector of a circle. Before we do so, we need to begin with some terminology and facts about circles. Unless otherwise stated, the centre of each circle is $O$.

!!! info ""

    An arc of a circle is the portion of the circumference of the circle between two points on the circumference. An arc between two points $A$ and $B$ is written as $\stackrel \frown{AB}$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/eba1e8d9-CircleTerminology-Arc.svg)

Notice that two points on the circumference of a circle divide the circumference into two arcs. If the two points that define the arc are not endpoints of the same diameter, then the shorter arc is called the minor arc and the longer arc is called the major arc.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/4b3298bc-CircleTerminology-MajorMinorArc.svg)

!!! info ""

    A sector of a circle is a portion of the circular disk enclosed by two radii and an arc.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/e866b47d-CircleTerminology-Sector.svg)

!!! info ""

    A central angle is an angle that has its vertex at the centre of a circle and whose arms pass through two points, $A$ and $B$, on the circumference.

    We say that the central angle is subtended by the arc (or chord) with endpoints $A$ and $B$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7d26e91f-CircleTerminology-CentralAngle.svg)

The minor arc $\stackrel \frown{AB}$ (or chord $AB$) subtends $\angle AOB$.

There is a second central angle at $\angle AOB$, the reflex angle (the angle larger than $180 ^\circ$). It is subtended by the major arc $\stackrel \frown{AB}$.

!!! info ""

    An inscribed angle is an angle that has its vertex on the circumference of the circle and whose arms pass through two points, $A$ and $B$, on the circumference.

    This angle is also called the angle at the circumference.

    We say that the inscribed angle is subtended by the arc (or chord) with endpoints $A$ and $B$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/579f89da-CircleTerminology-InscribedAngle.svg)

The minor arc $\stackrel \frown{AB}$ subtends the inscribed angle $\angle ACB$, where $C$ is a point on the major arc $\stackrel \frown{AB}$.

We will also make use of these two facts about circles:

!!! info ""

    Recall

    For a circle of radius $r$ (and diameter $d=2r$)

    <!-- -->

    -   the circumference of the circle is given by $C=2 \pi r$ (or $C=\pi d$), and
    -   the area of the circle is given by $A=\pi r^2$.

### Area of a Sector

To calculate the area of a sector, we will compare the area of the sector to the area of the full circle using ratios. Consider three instances:

![](../../../assets/cemc/measurement-geometry-and-trigonometry/acfe8044-AreaOfASector-1.svg)

The area of this shaded sector is one-quarter of the area of the full circle. Notice the central angle, $90 ^\circ$, is one-quarter of a full rotation, $360 ^\circ$, since $\dfrac{90}{360}=\dfrac14$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d1815a78-AreaOfASector-2.svg)

The area of this shaded sector is one-half of the area of the full circle. Notice the central angle, $180 ^\circ$, is one-half of a full rotation, $360 ^\circ$, since $\dfrac{180}{360}=\dfrac12$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7aac62c1-AreaOfASector-3.svg)

The area of this shaded sector is three-quarters of the area of the full circle. Notice the central reflex angle, $270 ^\circ$, is three-quarters of a full rotation, $360 ^\circ$, since $\dfrac{270}{360}=\dfrac34$.

This can be generalized to any angle $\theta$ so that we arrive at the following fact about the area of a sector of a circle.

!!! info ""

    The area of the sector formed by a central angle of $\theta ^\circ$ is given by $A_\text{sector}=\dfrac{\theta}{360}A_\text{circle}$. This is equivalent to $A_\text{sector}=\dfrac{\theta}{360}\pi r^2$, where $r$ is the radius.

### Example 1

!!! info ""

    A circle has diameter $12$ cm. A sector of central angle $30 ^\circ$ is formed. Determine the area of the sector.

??? success "Solution"

    Since the diameter of the circle is $12$ cm, the radius of the circle is $6$ cm.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/b93957f6-Example1.svg)

    Then,

    $\begin{aligned} A_\text{sector} &= \dfrac{\theta}{360}A_\text{circle}\\ &= \dfrac{30}{360}A_\text{circle}\\ &= \dfrac{1}{12}A_\text{circle}\\ &= \dfrac{1}{12}\pi r^2\\ &= \dfrac{1}{12}\pi (6)^2\\ &= \dfrac{36}{12}\pi \\ &= 3 \pi \end{aligned}$

    Therefore, the area of the sector is $3 \pi$ cm<sup>2</sup>.

### Check Your Understanding 1

#### Question

A circle has diameter $10$ cm. A sector with a central angle $300^\circ$ is formed. Determine the area of the sector. Use an exact answer in terms of $\pi$.

??? success "Answer"

    The area of the sector is $\dfrac{125}{6} \pi$ cm<sup>2</sup>.

    **Feedback**

    Since the diameter of the circle is $10$ cm, the radius of the circle is $5$ cm.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/0611415f-CYU1.png)

    Then,

    $\begin{aligned} A_{sector} &= \dfrac{\theta}{360} A_{circle} \\ &= \dfrac{300}{360} A_{circle} \\ &= \dfrac{5}{6} A_{circle} \\ &= \dfrac{5}{6} \pi r^2 \\ &= \dfrac{5}{6} \pi (5)^2 \\ &= \dfrac{125}{6} \pi \end{aligned}$

    Therefore, the area of the sector is $\dfrac{125}{6} \pi$ cm<sup>2</sup>.

### Arc Length

Just as we can use ratios to determine the area of a sector, we can also use ratios to determine the length of an arc, $s$, that subtends a central angle of $\theta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/678730bb-ArcLength.svg)

Recall that in a full circle

<!-- -->

-   the central angle is $360 ^\circ$, and
-   the arc length is the circumference, $C=2\pi r$.

!!! info ""

    An arc formed by a central angle of $\theta ^\circ$ has length $s = \dfrac{\theta}{360}(2 \pi r)$, where $r$ is the radius of the circle.

#### Note

By removing a factor of $2$ from both the numerator and denominator, this formula can be rewritten as $s = \dfrac{\theta}{180}\pi r$. The unsimplified formula may be easier to remember as it reminds us of how the formula was determined.

!!! info ""

    Did You Know?

    The size of an angle can be measured in degrees. The size of an angle, $\theta$, can also be expressed in another way. If $\theta$ is the central angle corresponding to an arc of length $s$ and radius $r$, then the size of $\theta$ can be expressed as the ratio of $s$ to $r$. We call this the radian measure of the angle and it is given by $\theta=\dfrac{s}{r}$.

### Example 2

!!! info ""

    A circle with centre $O$ contains arc $\stackrel \frown{AB}$. The radius of the circle is $5$ units and the length of minor arc $\stackrel \frown{AB}$ is $\dfrac{2\pi}{3}$ units. Determine the measure of $\angle AOB$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/ee87abb7-Example2.svg)

??? success "Solution"

    We apply the formula for arc length to arc $\stackrel \frown{AB}$, with $\angle AOB$ measuring $\theta ^\circ$.

    $\begin{aligned} s &= \dfrac{\theta}{360}(2 \pi r)\\ \dfrac{2\pi}{3} &= \dfrac{\theta}{360}(2 \pi )(5)\\ \dfrac{2\pi}{3} &= \dfrac{\theta}{360}(10 \pi )\\ \end{aligned}$

    Divide both sides by $10\pi$ and then isolate $\theta$:

    $\begin{aligned} \dfrac{2\pi}{3(10\pi)} &= \dfrac{\theta}{360}\\ \dfrac{2\pi}{30\pi} &= \dfrac{\theta}{360}\\ \dfrac{1}{15} &= \dfrac{\theta}{360}\\ \theta &= 24 \end{aligned}$

    Therefore, the measure of $\angle AOB$ is $24 ^\circ$.

### Check Your Understanding 2

#### Question — Version 1

A circle with centre $O$ contains chord $AB$. The radius of the circle is $4$ units and the measure of $\angle AOB$ is $24^\circ$. Determine the length of the arc $\stackrel \frown{AB}$. Use an exact answer in terms of $\pi$.

#### Answer — Version 1

The lenght of the arc $\stackrel \frown{AB}$ is $\dfrac{8\pi}{15}$.

#### Feedback — Version 1

Here is the diagram of the situation:

![](../../../assets/cemc/measurement-geometry-and-trigonometry/2b6c7736-CYU2a.png)

We apply the formula for arc lenght to arc $\stackrel \frown{AB}$:

$\begin{aligned} s&= \dfrac{\theta}{360} (2\pi r) \\ &= \dfrac{24}{360}(2\pi)(4) \\ &= \dfrac{192 \pi}{360} \\ &= \dfrac{8 \pi}{15}\end{aligned}$

Therefore, the length of the arc $\stackrel \frown{AB}$ is $\dfrac{8 \pi}{15}$.

#### Question — Version 2

A circle with centre $O$ contains the minor arc $\stackrel \frown{AB}$. The radius of the circle is $5$ units and the length of the arc $\stackrel \frown{AB}$ is $\dfrac{5 \pi}{3}$ units. Determine the measure of $\angle AOB$.

#### Answer — Version 2

$\angle AOB$ is $60^\circ$.

#### Feedback — Version 2

Here is the diagram of the situation:

![](../../../assets/cemc/measurement-geometry-and-trigonometry/9fc8f742-CYU2b.png)

We apply the formula for arc lenght to arc $\stackrel \frown{AB}$:

$\begin{aligned} s&= \dfrac{\theta}{360} (2\pi r) \\ \dfrac{5 \pi}{3} &= \dfrac{\angle AOB}{360} (2 \pi)(5) \\ \dfrac{5 \pi}{3} &= \dfrac{\angle AOB}{360} (10 \pi) \end{aligned}$

Divide both sides by $10 \pi$ and isolate:

$\begin{aligned} \dfrac{5 \pi}{3(10 \pi)} &= \dfrac{\angle AOB}{360} \\ \dfrac{5 \pi}{30 \pi} &= \dfrac{\angle AOB}{360} \\ \dfrac{1}{6} &= \dfrac{\angle AOB}{360} \\ \angle AOB &= 60 \end{aligned}$

Therefore, the measure of $\angle AOB$ is $60^\circ$.

## Angles in a Circle: Properties

### Introduction

In this part of the lesson, we will determine properties of circles related to angles within a circle. Unless otherwise stated, the centre of each circle is $O$.

Recall two definitions.

!!! info ""

    Recall

    A central angle is an angle that has its vertex at the centre of a circle and whose arms pass through two points on the circumference.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/9ab84251-CircleTerminology-CentralAngle.svg)

!!! info ""

    Recall

    An inscribed angle is an angle that has its vertex on the circumference of the circle and whose arms pass through two points on the circumference.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/4f421eb0-CircleTerminology-InscribedAngle.svg)

We begin with an Explore This activity.

### Explore This 1

#### Description

A circle with centre $O$ has points on the circumference $A$, $B$, and $C$ such that $\angle ACB$ is the inscribed angle subtended by arc $AB$. What is the relationship between the inscribed angle and the central angle subtended by the same arc? Move point $A$, $B$, or $C$ to determine the relationship between $\angle ACB$ and $\angle AOB$.

**Example 1**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ba23c9f7-XT1a.png)

Points $A$, $B$, and $C$ are positioned on the circumference such that

$\angle ACB = 50^\circ$

$\angle AOB = 100^\circ$

**Example 2**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/2bf027ed-XT1b.png)

Points $A$, $B$, and $C$ are positioned on the circumference such that

$\angle ACB = 95^\circ$

$\angle AOB = 190^\circ$

**Example 3**

![](../../../assets/cemc/measurement-geometry-and-trigonometry/1807ced8-XT1c.png)

Points $A$, $B$, and $C$ are positioned on the circumference such that

$\angle ACB = 128^\circ$

$\angle AOB = 256^\circ$

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Relationship Between Inscribed Angles and Central Angles in a Circle](https://ggbm.at/jgzarmh5)

### Explore This 1 Summary

In Explore This 1, perhaps you noticed that $\angle AOB$ was always twice the size of $\angle ACB$. This leads to the Inscribed Angle Property.

### Inscribed Angle Property

We have the following property relating the inscribed and central angles subtended by a common arc.

!!! info ""

    **Inscribed Angle Property**

    When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.

    In other words, an angle at the centre of a circle is twice the angle at the circumference standing on the same arc.

Pictorially,

![Points A, B, and C lie on a circle with centre, O. Angle AOB is twice that of angle ACB.](../../../assets/cemc/measurement-geometry-and-trigonometry/430235ce-InscribedAngle1.svg)

This property also holds if $C$ is drawn on the minor arc between $A$ and $B$ and the central angle is the reflex angle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ae8e8a65-InscribedAngle2.svg)

### Example 3

!!! info ""

    A circle with centre $O$ has points on the circumference $A$, $B$, and $C$ such that $\angle ACB=24 ^\circ$. Determine the measure of $\angle AOB$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/0320590b-Example3.svg)

??? success "Solution"

    By the Inscribed Angle Property, $\angle AOB = 2\angle ACB$.

    Therefore, $\angle AOB = 2(24 ^\circ) = 48 ^\circ$.

### Check Your Understanding 3

#### Question — Version 1

A circle with centre $O$ has points on the circumference $A$, $B$, and $C$ such that $\angle AOB = 72^\circ$. Determine the measure of $\angle ACB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d82c23fa-CYU3a.png)

#### Answer — Version 1

$\angle ACB = 36^\circ$

#### Feedback — Version 1

By the Inscribed Angle Property, $\angle AOB = 2 \angle ACB$ so, $\angle ACB = \dfrac{1}{2}\angle AOB$.

Therefore, $\angle ACB = \dfrac{1}{2} (72^\circ) = 36^\circ$.

#### Question — Version 2

A circle with centre $O$ has points on the circumference $A$, $B$, and $C$ such that $\angle ACB = 30^\circ$. Determine the measure of $\angle AOB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8f1e310a-CYU3b.png)

#### Answer — Version 2

$\angle AOB = 60^\circ$.

#### Feedback — Version 2

By the Inscribed Angle Property, $\angle AOB = 2 \angle ACB$.

Therefore, $\angle AOB = 2(30^\circ) = 60^\circ$.

### Segments of Circles

The next property we consider involves the segment of a circle.

!!! info ""

    The segment of a circle is the region bounded by the chord and the arc that share the same endpoints.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/3bcd89cc-Segments-1.svg)

Notice that the chord divides the circle into two regions.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d5de80df-Segments-2.svg)

The region bounded by the chord and the minor arc is called the minor segment.

The region bounded by the chord and the major arc is called the major segment.

We can talk about the angle in a segment. It is defined as follows.

!!! info ""

    When chord $AB$ defines a segment in a circle, an angle in the segment is an inscribed angle subtended by $AB$.

For example, if $C$ is a point on the minor arc $\stackrel \frown{AB}$, then $\angle ACB$ is an angle in the minor segment formed by $AB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/98da79c9-AngleInASegment.svg)

Let's now consider two additional properties of circles that are consequences of the Inscribed Angle Property.

### Two Resulting Properties

!!! info ""

    Recall

    Inscribed Angle Property

    When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.

We can show this property using the following diagram.

![A circle with centre O has points on the circumference A, B, and C such that angle ACB is x and angle AOB is 2x.](../../../assets/cemc/measurement-geometry-and-trigonometry/a967f334-TwoResultingProperty.svg)

So when drawn from the same two points $A$ and $B$ on the circumference, the angle at the centre of the circle is double the angle at the circumference.

We will now state two resulting properties. Sometimes these types of properties are called corollaries. They are properties that directly follow from a previously stated property.

!!! info ""

    **Equal Angles in a Segment Property**

    Angles in the same segment of a circle are equal.

!!! info ""

    **Angle in a Semicircle Property**

    The angle inscribed in a semicircle is a right angle.

We will take a look at these two properties in the remainder of this lesson part.

### Equal Angles in a Segment Property

Let's start with the equal angles in a segment property rewritten here.

!!! info ""

    **Equal Angles in a Segment Property**

    Angles in the same segment of a circle are equal.

Let's see if we can piece together what this property is saying by drawing a diagram.

We start with a circle with centre $O$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/9681234b-EqualAnglesInASegmentProperty-0.svg)

The circle has $A$ and $B$ as points on the circumference.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8fc26fcb-EqualAnglesInASegmentProperty-1.svg)

Next, the property talks about a segment. So let's draw in $AB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/f1f907c8-EqualAnglesInASegmentProperty-2.svg)

Thus creating two segments.

![The larger segment above AB is labelled major segment. The smaller segment below AB is labelled minor segment.](../../../assets/cemc/measurement-geometry-and-trigonometry/a1e9f96c-EqualAnglesInASegmentProperty-3A.svg)

We will consider the major segment of $AB$, though the property holds for the minor segment, too.

The property claims that angles in the same segment are equal. So we need two angles in this segment.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/90716c5c-EqualAnglesInASegmentProperty-3B.svg)

We can form one by choosing $P$ as a point on the major arc.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/a37b677a-EqualAnglesInASegmentProperty-4.svg)

Draw two line segments, $AP$ and $BP$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7b6f3448-EqualAnglesInASegmentProperty-5.svg)

Then $\angle APB$, or $\angle \theta$, is an angle in the segment.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ba7603c7-EqualAnglesInASegmentProperty-6.svg)

Choosing point $Q$ distinct from $P$, but still on the major arc, we draw $AQ$ and $BQ$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/d539826f-EqualAnglesInASegmentProperty-7.svg)

We'll get a second angle, $\angle AQB$ in the segment.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ae5744c7-EqualAnglesInASegmentProperty-8.svg)

And according to the property, these two angles are equal so we label them both as $\angle \theta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8e9a1aa3-EqualAnglesInASegmentProperty-9.svg)

Let's see why this property must be true.

We've removed the markings on angles $P$ and $Q$ to make sure that we don't assume what we are trying to show.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/0389b67b-EqualAnglesInASegmentProperty-11.svg)

Our explanation will make use of the Inscribed Angle Property.

!!! info ""

    Recall

    Inscribed Angle Property

    When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.

Let's consider the Inscribed Angle Property for the angle at $P$.

Since the arc $AB$ subtends the angle $P$, let's take the end points of arc $AB$ and connect them to the centre of the circle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/c72257bb-EqualAnglesInASegmentProperty-12.svg)

Then, by the Inscribed Angle Property, we have that the central angle is twice the inscribed angle, or, equivalently, $\angle APB=\dfrac{1}{2} \angle AOB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/bca0d11b-EqualAnglesInASegmentProperty-13.svg)

But now consider the angle at $Q$ and the Inscribed Angle Property.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/8acb9568-EqualAnglesInASegmentProperty-14.svg)

By the same reasoning, $\angle AQB = \dfrac{1}{2} \angle AOB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/e41ace64-EqualAnglesInASegmentProperty-15.svg)

Thus, $\angle APB = \angle AQB$ as required (to prove the Equal Angles in a Segment property), since both are equal to $\dfrac{1}{2}$ of $\angle AOB$.

### Example 4

!!! info ""

    Given the following diagram, determine the measure of $\angle XZY$.

    ![A circle has points W, X, Y, and Z on it with centre O. Line segments WY, WX, XZ, and YZ are drawn. Angle XZY is open brackets 3x plus 6 close brackets degrees. Angle XWY is open brackets 5x minus 10 close brackets degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/9543f601-Example4.svg)

??? success "Solution"

    Since $\angle XWY$ and $\angle XZY$ are angles in the same segment (they are both subtended by $XY$), the Equal Angles in a Segment property implies $\angle XWY = \angle XZY$:

    $\begin{aligned} \angle XWY &= \angle XZY\\ 5x-10 &= 3x+6\\ 2x-10 &= 6\\ 2x &= 16\\ x &= 8 \end{aligned}$

    Then

    $\begin{aligned} \angle XZY &= (3x+6)^\circ\\ &= (3(8)+6)^ \circ\\ &= 30^ \circ \end{aligned}$

    Therefore, the measure of $\angle XZY = 30 ^\circ$.

### Check Your Understanding 4

#### Question — Version 1

A circle with centre $O$ has points $P$, $Q$, $R$, and $S$ on the circumference. Points $P$ and $Q$ are located near the bottom half of the circle, where points $R$ and $S$ are located near the top. Four line segments are drawn at $PR$, $PS$, $QR$, and $QS$.

Use the Equal Angles in a Segment property to determine which angle is equal to $\angle PRQ$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/56f082aa-CYU4a.png)

#### Answer — Version 1

$\angle PSQ$ is equal to $\angle PRQ$.

#### Feedback — Version 1

Notice that the interior angles at $R$ and $S$ are both in the major segment formed by $PQ$.

Therefore, by the Equal Angles in a Segment property $\angle PRQ = \angle PSQ$.

#### Question — Version 2

A circle has points $A$, $B$, $C$, and $D$ on the circumference. Points $A$ and $B$ are located at the bottom of the circle, where points $C$ and $D$ are located near the middle but on opposite sides of the circle. Four line segments are drawn at $AC$, $AD$, $BC$, and $BD$.

Use the Equal Angles in a Segment property to determine which angle is equal to $\angle CBD$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/0781da34-CYU4b.png)

#### Answer — Version 2

$\angle CAD$ is equal to $\angle CBD$.

#### Feedback — Version 2

Notice that the interior angles at $A$ and $B$ are both in the minor segment formed by $CD$.

Therefore, by the Equal Angles in a Segment property $\angle CBD = \angle CAD$.

Previously, we have stated three properties about angles within circles. We have done some work with the first two. Now let's move on to the third property, the Angle in a Semicircle property.

### Angle in a Semicircle Property

!!! info ""

    Recall

    Angle in a Semicircle Property

    The angle inscribed in a semicircle is a right angle.

This property states that the angle in a semicircle is a right angle. So the claim made by this property is that if we take any semicircle

![A semi circle with the straight edge AB.](../../../assets/cemc/measurement-geometry-and-trigonometry/75758834-AngleInASemicircle1-1.svg)

and then form an angle in the semicircle,

![Point C is on the arc of the semi circle. Line segments are drawn to form AC and BC.](../../../assets/cemc/measurement-geometry-and-trigonometry/cfe77393-AngleInASemicircle1-2.svg)

then the angle formed is a right angle.

![Angle ACB is a right angle.](../../../assets/cemc/measurement-geometry-and-trigonometry/fc373606-AngleInASemicircle1-3.svg)

Here is an explanation of why this property is true. The argument is based on the Inscribed Angle property.

!!! info ""

    Recall

    Inscribed Angle Property

    When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.

So let's consider our previous diagram of a semicircle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/c45800c9-AngleInASemicircle2-1.svg)

The Inscribed Angle property is about a circle, not a semicircle. So let's draw this circle and label its center $O$.

![A circle with points A and B around the circumference such that the segment AB divides the circle in half.](../../../assets/cemc/measurement-geometry-and-trigonometry/7bd40e77-AngleInASemicircle2-2.svg)

Then the central angle is $\angle AOB$, and it measures $180^\circ$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/5e72835b-AngleInASemicircle2-3.svg)

The inscribed angle is $\angle ACB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/f142833a-AngleInASemicircle2-4.svg)

But by the Inscribed Angle property, it is $\dfrac{1}{2} \angle AOB$, so it is $\dfrac{1}{2} (180^\circ)$, or $90^\circ$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/1b6f7c57-AngleInASemicircle2-5.svg)

Therefore, the angle in a semicircle is a right angle, as required.

### Example 5

!!! info ""

    A semicircle has diameter $AB$. Point $C$ is on the circumference of the semicircle such that $\angle BAC=65 ^\circ$. Determine $\angle ABC$.

??? success "Solution"

    We begin with a diagram.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/4c6debe5-Example5-1.svg)

    Since $\angle ACB$ is an angle in a semicircle, we have from the Angle in a Semicircle property that $\angle ACB$ is a right angle:

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/f9b3025e-Example5-2.svg)

    Since the angles in a triangle add to $180 ^\circ$, we have that $\angle ABC = 180^\circ - 90^\circ - 65 ^\circ = 25^\circ$.

### Check Your Understanding 5

#### Question

A semicircle has diameter $AB$. Point $C$ is on the circumference of the semicircle such that $\angle BAC = 40^\circ$. Determine $\angle ABC$.

??? success "Answer"

    $\angle ABC = 50^\circ$

    **Feedback**

    Since $\angle ACB$ is an angle in a semicircle, we have from the Angle in a Semicircle property that $\angle ACB$ is a right angle.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/190f9055-CYU5.png)

    <small>Note: Diagram is not drawn to scale.</small>

    Since the angles in a triangle add to $180^\circ$, we have that $\angle ABC = 180^\circ - 90^\circ - 40^\circ = 50^\circ$.

## Angles in Circles: Problems

### Properties

In this part of the lesson, we will solve problems involving angles in circles. Unless otherwise stated, the centre of each circle is $O$.

Recall the properties we previously stated.

!!! info ""

    Recall

    Inscribed Angle Property

    When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.\
    In other words, an angle at the centre of a circle is twice the angle at the circumference standing on the same arc.

    Equal Angles in a Segment Property\
    Angles in the same segment of a circle are equal.

    Angle in a Semicircle Property\
    The angle inscribed in a semicircle is a right angle.

### Example 6

!!! info ""

    The diameter, $AB$, of a semicircle has length $13$. Point $C$ is on the circumference of the semicircle such that $AC=5$. Determine the length of $BC$.

??? success "Solution"

    We begin with a diagram.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/5f4e4f86-Example6-1.svg)

    Since $\angle ACB$ is an angle in a semicircle, we have from the Angle in a Semicircle property that $\angle ACB$ is a right angle:

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/df595c0d-Example6-2.svg)

    Since $\triangle ABC$ is a right-angled triangle, we apply the Pythagorean Theorem:

    $\begin{aligned} 13^2 &= {BC}^2+5^2\\ 169 &= {BC}^2+25\\ {BC}^2 &= 144\\ BC &= 12&~ \text{since } BC \gt 0 \end{aligned}$

    Therefore, $BC$ is $12$ units long.

### Check Your Understanding 6

#### Question — Version 1

The diameter, $AB$, of a semicircle has lenght $25$. Point $C$ is on the circumference of the semicircle such that $AC=7$. Determine the length of $BC$

#### Answer — Version 1

$BC$ is $24$ units.

#### Feedback — Version 1

Since $C$ is a point on a semicircle, we have from the Angle in a Semicircle property that $\angle ACB$ is a right angle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/b5c72b66-CYU6a.png)

We apply the Pythagorean Theorem:

$\begin{aligned} 25^2 &= BC^2 + 7^2 \\ 625 &= BC^2 + 49 \\ BC^2 &= 576 \\ BC &= 24 \quad \text{since } BC \gt 0 \end{aligned}$

Therefore, the length of $BC$ is $24$ units.

#### Question — Version 2

The semicircle has diameter $AB$. Point $C$ is on the circumference of the semicircle such that $AC=12$ and $BC=5$. Determine the length of $AB$.

#### Answer — Version 2

$AB$ is $13$ units.

#### Feedback — Version 2

Since $C$ is a point on a semicircle, we have from the Angle in a Semicircle property that $\angle ACB$ is a right angle.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/c11875e7-CYU6b.png)

We apply the Pythagorean Theorem:

$\begin{aligned} AB^2 &= 5^2 + 12^2 \\ AB^2 &= 25 + 144 \\ AB^2 &= 169 \\ AB &= 13 \quad \text{since } AB \gt 0 \end{aligned}$

Therefore, the length of $AB$ is $13$ units.

### Try This Revisited

It turns out that the converse of the Angle in a Semicircle property is also true:

If $\triangle ABC$ is right-angled at $C$, then the semicircle containing the points $A$, $B$, and $C$ has diameter $AB$.

This is called the converse statement because in this statement you start with a right-angled triangle and conclude that it fits in the semicircle.

We now have enough information to be able to solve the Try This problem presented at the beginning of the lesson.

!!! info ""

    A square $ABCD$, with side length $2$, is inscribed in a circle. In other words, square $ABCD$ is drawn such that its vertices lie on a circle. The point $E$ is on the shorter arc of the circle from $A$ to $B$. Determine the numerical value of $AE^2+BE^2+CE^2+DE^2$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/e017cdf2-TryThis-1.svg)

??? success "Solution"

    Consider $\triangle ABC$. Since $ABCD$ is a square, $\triangle ABC$ is right-angled at $B$. Therefore,

    <!-- -->

    -   $AC$ is a diameter of the circle, and
    -   $AC^2=8$ since, by Pythagorean Theorem, $AC^2=AB^2+BC^2=2^2+2^2=8$.

    Likewise, $BD$ is a diameter of the circle and $BD^2=8$.

    Consider $\triangle ACE$:

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/1c60a8e5-TryThis-2.svg)

    Since $AC$ is a diameter of the circle, $E$ lies on the semicircle with diameter $AC$.

    Therefore, $\angle AEC=90 ^\circ$.

    Applying the Pythagorean Theorem in $\triangle ACE$:

    $$
    \begin{align*} AE^2 + CE^2 &= AC^2 \\ AE^2+CE^2 &= 8 \tag{1} \end{align*}
    $$

    Likewise, by considering $\triangle BED$:

    $$
    \begin{align*} BE^2 + DE^2 &= BD^2\\ BE^2+DE^2 &= 8 \tag{2} \end{align*}
    $$

    Then, we can add Equations $(1)$ and $(2)$:

    $$
    \begin{align*} && AE^2+CE^2 &= 8 \tag{1}\\ && BE^2+DE^2 &= 8 \tag{2}\\ \hline (1) + (2) &&AE^2+BE^2+CE^2+DE^2 &= 16 \end{align*}
    $$

    Therefore, $AE^2+BE^2+CE^2+DE^2 = 16$.

    Let's do another example of applying the properties stated in this lesson.

### Example 7

!!! info ""

    Points $A$, $B$, $C$, and $D$ all lie on a circle with centre $O$. Line Segment $BD$ is a diameter on the circle. $\angle DBC$ is $30^\circ$. Determine $\angle BAC$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/a95f1d2c-Example7-1.svg)

??? success "Solution"

    First, consider $\triangle BCD$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/eff79944-Example7-2.svg)

    Notice that $BD$ is a diameter of the circle. This implies that $\angle BCD$ is an angle in a semicircle, so that by the Angle in a Semicircle property, $\angle BCD$ is $90^\circ$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/6557fc5b-Example7-3.svg)

    The angles in a triangle add to $180^\circ$, we can use $\triangle BCD$ to determine that $\angle BDC$ is

    $\begin{aligned} \angle BDC &= 180^\circ - 90^\circ - 30 ^\circ\\ &=60 ^\circ \end{aligned}$

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/dd04e7af-Example7-4.svg)

    Next, consider chord $BC$. Chord $BC$ divides the circle into two segments.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/f4cd1383-Example7-5.svg)

    $\angle BAC$ and $\angle BDC$ are angles in the same segment. So by the Equal Angles in a Segment property, this implies that $\angle BAC= \angle BDC$, which tells us that $\angle BAC = 60^\circ$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/98a3f46b-Example7-6.svg)

### Check Your Understanding 7

#### Question — Version 1

A circle with centre $O$ has points $A$, $B$, and $C$ on the circumference such that $\angle AOB = 135^\circ$ and $\angle AOC = 100^\circ$. Determine the measure of $\angle BAC$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/1ab8014d-CYU7_1a.png)

#### Answer — Version 1

$\angle BAC = 62.5^\circ$.

#### Feedback — Version 1

Since $OA$ and $OB$ are radii of the same circle, $\triangle AOB$ is isosceles so that the two base angles are equal. Using the fact that the sum of the angles of a triangle is $180^\circ$, we can determine that $\angle BAO = 22.5^\circ$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/0863a747-CYU7_1b.png)

$\begin{aligned} \angle BOA + \angle OBA + \angle BAO &= 180 \\ \angle OBA + \angle BAO &= 180-135 \\ 2 \angle BAO &= 45 \\ \angle BAO &= 22.5\end{aligned}$

Similar reasoning in $\triangle AOC$ can be used to show that $\angle CAO = 40^\circ$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/3efaf117-CYU7_1c.png)

$\begin{aligned} \angle AOC + \angle CAO + \angle OCA &= 180 \\ \angle CAO + \angle OCA &= 180 -110 \\ 2 \angle CAO &= 80 \\ \angle CAO &= 40 \end{aligned}$

Therefore, $\angle BAC = \angle BAO + \angle CAO = 62.5^\circ$.

#### Question — Version 2

A circle has points $A$, $B$, $C$, and $D$ on the circumference such that $\angle BDC = 20^\circ$. Line segments are drawn at $AC$ and $BD$ such that they intersect at point $X$. Another point $E$ is located outside the circle. Three line segments $AD$, $ABE$, and $DCE$ are drawn to create a triangle where $\angle BCE = 22^\circ$.

Determine the measure of $\angle AXB$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/c626eece-CYU7_2a.png)

#### Answer — Version 2

$\angle AXB = 118^\circ$

#### Feedback — Version 2

We start by determining $\angle ABX$. We can determine that $\angle ABX = 42^\circ$ in two ways:

<!-- -->

-   Use the fact that the sum of the angles of a triangle is $180^\circ$. Using $\triangle BDE$ we get that

    $$
    \begin{align*} \angle BDE + \angle DBE + \angle BED &= 180^\circ \\ \angle DBE &= 180 - \angle BED - \angle BDE \\ \angle DBE &= 180 - 22 - 20 \\ \angle DBE &= 138^\circ\end{align*}
    $$

    Then, since $AE$ is a straight line, $\angle ABX = 180^\circ - 138^\circ = 42^\circ$.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/494d1671-CYU7_2b.png)

-   Apply the Exterior Angle Theorem, which states that an exterior angle of a triangle is equal to the sum of the interior angles at the other two vertices. Extend $EB$ in $\triangle BDE$ to see that $\angle ABX = 20^\circ + 22^\circ = 42^\circ$.

Further, chord $BC$ tells us that $\angle BAC = \angle BDC = 20^\circ$, by the Equal Angles in a Segment property.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/bd40f010-CYU7_2c.png)

Finally, using the fact that the sum of the angles of a triangle is $180^\circ$, we see that from $\triangle AXB$ that

$\begin{aligned} \angle AXB + \angle XBA + \angle BAX &= 180^\circ \\ \angle AXB &= 180 - \angle XBA - \angle BAX \\ \angle AXB &= 180 - 42 - 20 \\ \angle AXB &= 118^\circ \end{aligned}$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/abd0ce98-CYU7_2d.png)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we saw how to calculate the area of a sector and the length of the arc of the sector. In both cases, we used the ratios of angles to determine the area or length.

    We also determined several properties of angles within circles:

    <!-- -->

    -   Inscribed Angle Property: When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.\
        In other words, an angle at the centre of a circle is twice the angle at the circumference standing on the same arc.
    -   Equal Angles in a Segment Property: Angles in the same segment of a circle are equal.
    -   Angle in a Semicircle Property: The angle inscribed in a semicircle is a right angle.

    We used these properties to solve problems involving angles in circles.

### Take It With You

There is an Extension section for this lesson in which we prove the Inscribed Angle property. Take a moment to review this proof.

## Extension: Proof of the Inscribed Angle Property

In this lesson part, we will prove the Inscribed Angle property.

!!! info ""

    Recall

    Inscribed Angle Property

    When an arc subtends an inscribed angle and a central angle, the measure of the central angle is twice the measure of the inscribed angle.\
    In other words, an angle at the centre of a circle is twice the angle at the circumference standing on the same arc.

Pictorially, the property states:

![Points A, B, and C lie on a circle with centre O. Angle AOB is twice the size of angle ACB.](../../../assets/cemc/measurement-geometry-and-trigonometry/627e2f0d-Proof-1.svg)

We are required to prove that $\angle AOB = 2\angle ACB$. We will limit our proof to the case in which $C$ is on the major arc $\stackrel \frown{AB}$.

We begin the proof by drawing line segment $CO$ extended to meet the circle at point $D$:

![](../../../assets/cemc/measurement-geometry-and-trigonometry/9a375fd4-Proof-2.svg)

We let $\alpha = \angle ACO$ and $\beta = \angle BCO$. Then, $\angle ACB=\alpha + \beta$

Since $OA$, $OB$, and $OC$ are radii of the same circle, $OA=OB=OC$. Therefore,

<!-- -->

-   $\triangle OAC$ is isosceles so that $\angle OAC=\angle OCA=\alpha$, and
-   $\triangle OBC$ is isosceles so that $\angle OBC= \angle OCB= \beta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/dbe471cb-Proof-3.svg)

Now we can apply the Exterior Angle Theorem.

!!! info ""

    Recall

    **Exterior Angle Theorem**

    The measure of an exterior angle of a triangle is equal to the sum of the two interior angles at the other vertices (i.e., the sum of the two interior angles that are not adjacent to the exterior angle, which are called the remote interior angles).

We apply this theorem twice:

<!-- -->

-   Applied in $\triangle OAC$, we get that $\angle AOD = \angle OAC + \angle OCA = \alpha + \alpha = 2\alpha$.
-   Applied in $\triangle OBC$, we get that $\angle BOD = \angle OBC + \angle OCB = \beta + \beta = 2\beta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/06302ff6-Proof-4.svg)

Then,

$\begin{aligned} \angle AOB &= 2\alpha+2\beta\\ &= 2 (\alpha+\beta) \\ &= 2 \angle ACB \end{aligned}$

Therefore, $\angle AOB = 2\angle ACB$ as required.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Sectors of a Circle.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Sectors of a Circle.

## Explore This 1

### Explore This 1

#### This review item is taken from* Angles in a Circle: Properties.

<div class="applet" style="aspect-ratio: 763 / 491"><iframe src="https://www.geogebra.org/material/iframe/id/jgzarmh5/width/763/height/491/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/jgzarmh5)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/jgzarmh5#](https://ggbm.at/jgzarmh5)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Angles in a Circle: Properties.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Angles in a Circle: Properties.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Angles in a Circle: Properties.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Angles In Circles: Problems.

## Check Your Understanding 7

### Check Your Understanding 7

#### This review item is taken from* Angles In Circles: Problems.

## Exercises

1.  <!-- -->

    a.  A sector of a circle with diameter $4$ cm has a central angle of $200 ^\circ$. Determine the area of this sector.
    b.  The area of a sector of a circle is $6 \pi$ cm<sup>2</sup>. If the radius of the circle is $4$ cm, determine the measure of the central angle.
    c.  The area of a sector of a circle is $\dfrac{135 \pi}{2}$ m<sup>2</sup>. If the central angle is $300^\circ$, determine the radius of the circle.

2.  <!-- -->

    a.  In a sector with radius $12$ cm and central angle $36 ^\circ$, determine the length of the arc.
    b.  The arc length of a sector of radius $60$ cm is $72 \pi$ cm. Determine the measure of the central angle.
    c.  The measure of the central angle of a sector is $45 ^\circ$. If the length of the arc of this sector is $\dfrac{11 \pi}{4}$ cm, determine the radius.

3.  Recall from the lesson that the measure of a central angle of the sector of a circle, $\theta$ , in radians, can be determined from the arc length, $s$, and the radius, $r$, using the formula $\theta = \dfrac{s}{r}$.

    Find the indicated values in each of the following sectors, where the central angle is measured in radians.

    <!-- -->

    a.  Find $\theta$.

        ![A sector with radius r = 8 cm and arc length s = 8 cm has central angle theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/d0b9c7c0-Q3-1.svg)

    b.  Find $s$.

        ![A sector with r = 8 cm and unknown arc length s has central angle 2.5.](../../../assets/cemc/measurement-geometry-and-trigonometry/16e2f843-Q3-2.svg)

4.  Major arc $\stackrel \frown{AB}$ subtends the reflex central angle of $296 ^\circ$ as shown. $C$ is a point on the major arc $\stackrel \frown{AB}$. Determine $\angle ACB$.

    ![Segments AB and AC are drawn. The centre of the circle is O and line segments OA and OB are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/2a4a1d8d-Q4.svg)

5.  A circle with centre $O$ contains points $A$, $B$, and $C$ such that $\angle AOB = (5x+5)^\circ$ and $\angle ACB=(2x+15)^\circ$ as shown. Determine the value of $x$ and the measure of $\angle AOB$.

    ![Point C lies on the major arc AB. Segments AO, OB, AC, and BC are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/bf635df2-Q5.svg)

6.  In the circle shown, $O$ is the centre, $\angle CAO = (3x+4)^\circ$, $\angle CBO = (2x+1)^\circ$, and $\angle AOB = 80 ^\circ$. Determine the value of $x$ and the measure of $\angle COB$.

    ![C lies on the major arc AB. Line segments AC, CO, CB, OA, and OB are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/fe92436d-Q6-1.svg)

7.  <!-- -->

    a.  In the circle shown, find the measures of $\angle R$ and $\angle S$.

        ![Chord QS intersects chord PR at point T. Segments QP and RS are drawn. Angle RTS = 85 degrees and angle QPT = 22 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/6850bf60-Q7-1.svg)

    b.  In the circle shown, $A$ is the centre, $BC$ is a diameter, $\angle CDE=\angle EDA$, and $\angle DAB=116 ^\circ$. Find the measures of $\angle BCD$, $\angle EDA$, and $\angle CBE$.

        ![Points E and C are on the major arc BD. Segments AC, AD, DB, AB, ED, and EB are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/a2ec26fe-Q7-2.svg)

8.  In the semicircle shown, find the length of the diameter $AB$.

    ![The semicircle has diameter AB with C on the semicircle. AC = 16 and CB = 12.](../../../assets/cemc/measurement-geometry-and-trigonometry/bd48b296-Q8.svg)

9.  The rectangle $CDFE$ with sides $CD=30$ and $CE=16$ is inscribed in a circle as shown. Find the area of the circle.

    ![](../../../assets/cemc/measurement-geometry-and-trigonometry/adf223df-Q9.svg)

10. In the circle shown, $O$ is the centre, $\angle DCO = 50^\circ$, and $\angle DBO=70^\circ$. Determine the measures of $\angle CDB$ and the reflex angle at $O$.

    ![B lies on the major arc CD. Segments OB, BD, DC, and CO are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/b9518317-Q10-1.svg)

11. The concentric circles shown share the centre $O$. Further, the arc length of $\stackrel \frown{CD}$ is $4$ cm, $\angle COD=30^\circ$, and $AD=12$ cm.

    ![CD lies on the larger of the concentric circles. Points AB form a highlighted sector of the smaller circle. AOD forms a straight line segment and OBC forms a straight line segment.](../../../assets/cemc/measurement-geometry-and-trigonometry/259bb5f4-Q11.svg)

    <!-- -->

    a.  Find the length of $OD$.
    b.  Find the shaded area (the area of sector $AOB$) in cm$^2$, to the nearest tenth.

12. Quadrilateral $ABCD$ is inscribed in a circle. Show that $\angle A$ and $\angle C$ are supplementary.

??? success "Answers"

    1.  <!-- -->

        a.  The area of the sector is $\dfrac{20}{9}\pi$ cm<sup>2</sup>.
        b.  The central angle measures $135 ^\circ$.
        c.  The radius is $9$ m.

    2.  <!-- -->

        a.  The arc length is $\dfrac{12}{5} \pi$ cm.
        b.  The central angle measures $216 ^\circ$.
        c.  The radius is $11$ cm.

    3.  <!-- -->

        a.  $\theta = 1$
        b.  $s=20$ cm

    4.  $\angle ACB =32^\circ$

    5.  $x=25$ and $\angle AOB = 130 ^\circ$

    6.  $x=7$ and $\angle COB = 150 ^\circ$

    7.  <!-- -->

        a.  $\angle R =73^\circ$ and $\angle S = 22 ^\circ$
        b.  $\angle BCD= 58 ^\circ$, $\angle EDA = 29^\circ$, and $\angle CBE = 29^\circ$

    8.  The diameter, $AB$, is $20$ units long.

    9.  The area of the circle is $289 \pi$.

    10. $\angle CDB=120^\circ$ and the reflex angle at $O$ is $240^\circ$.

    11. <!-- -->

        a.  The length of $OD$ is $\dfrac{24}{\pi}$.
        b.  To the nearest tenth, the area is $24.9$ cm<sup>2</sup>.

    12. See the solutions for the proof.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Here is a diagram of this situation:

            ![A circle with centre O has two radii of length 12 cm with angle 36 degrees between them creating an arc s on the circle.](../../../assets/cemc/measurement-geometry-and-trigonometry/6b91e2b7-Q2-1.svg)

            The arc length is:

            $$
            \begin{align*} s &= \dfrac{\theta}{360}(2 \pi r)\\ &= \dfrac{36}{360}(2 \pi (12))\\ &= \dfrac{12}{5}\pi \end{align*}
            $$

            Therefore, the arc length is $\dfrac{12}{5} \pi$ cm.

        b.  Here is a diagram of this situation:

            ![A circle with centre O has two radii of length 60 cm creating an arc of length 72 pi cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/41f86f78-Q2-2.svg)

            The central angle can be determined by solving the equation:

            $$
            \begin{align*} s &= \dfrac{\theta}{360}(2 \pi r)\\ 72 \pi&= \dfrac{\theta}{360}(2 \pi (60))\\ 72 \pi &= \dfrac{\theta}{360}(120 \pi)\\ \dfrac{72 \pi}{120 \pi} &= \dfrac{\theta}{360}\\ \dfrac35 &= \dfrac{\theta}{360}\\ \theta &= 216 ^\circ \end{align*}
            $$

            Therefore, the central angle measures $216 ^\circ$.

        c.  Here is a diagram of this situation:

            ![A circle with centre O has two radii of length r with angle 45 degrees between them and arc length 11 pi divided by 4 cm.](../../../assets/cemc/measurement-geometry-and-trigonometry/7c9e94ff-Q2-3.svg)

            The radius can be determine by solving the equation:

            $$
            \begin{align*} s &= \dfrac{\theta}{360}(2 \pi r)\\ \dfrac{11 \pi}{4}&= \dfrac{45}{360}(2 \pi r)\\ \dfrac{11 \pi}{4}&= \dfrac{1}{8}(2 \pi r)\\ \dfrac{11 \pi}{4}&= \dfrac{\pi}{4}r\\ r &= 11 \end{align*}
            $$

            Therefore, the radius is $11$ cm.

    3.  There is no solution provided for this question.

    4.  ![Point C is on the major arc AB of a circle with centre O. The reflex angle AOB is 296 degrees.Segments OA, OB, AC, and AB are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/2a4a1d8d-Q4.svg)

        Since reflex angle $AOB$ is $296 ^\circ$, then $\angle AOB = 360^\circ-296 ^\circ=64 ^\circ$

        Therefore, by the Inscribed Angle Property, $\angle ACB = \dfrac12(64 ^\circ)=32^\circ$.

    5.  There is no solution provided for this question.

    6.  $\triangle AOC$ is isosceles since $OA$ and $OC$ are radii of the same circle. Thus, $\angle OCA=\angle OAC = (3x+4)^\circ$.

        $\triangle BOC$ is isosceles since $OB$ and $OC$ are radii of the same circle. Thus, $\angle OCB= \angle OBC = (2x+1)^\circ$.

        ![A circle with centre O has point C on the major arc AB. AOB = 80 degrees. Segments OA, OB, OC, BC, and CA are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/fd363481-Q6-2.svg)

        Then, the measure of $\angle ACB$, in degrees, is $3x+4 + 2x+1$, or $5x+5$.

        By the Inscribed Angle Property, $2(5x+5)=80$, an equation that can be solved for $x$:

        $$
        \begin{align*} 2(5x+5)&=80\\ 5x+5 &= 40\\ 5x &= 35\\ x &= 7 \end{align*}
        $$

        Since $x=7$, then $\angle OBC=\angle OCB = (2(7)+1)^\circ=15 ^\circ$.

        Since the angles in a triangle add to $180^\circ$, then $\angle COB=180^\circ-15^\circ-15^\circ = 150 ^\circ$.

        Therefore, $x=7$ and $\angle COB = 150 ^\circ$.

    7.  There is no solution provided for this question.

    8.  ![A semicircle with diameter AB has point C on the semicircle such that AC = 16 and CB = 12.](../../../assets/cemc/measurement-geometry-and-trigonometry/bd48b296-Q8.svg)

        $\angle ACB$ is inscribed in a semicircle, and thus $\angle ACB=90 ^\circ$.

        Using the Pythagorean Theorem:

        $$
        \begin{align*} AB^2 &= 16^2+12^2\\ AB^2 &= 256+144\\ AB^2 &= 400\\ AB &= 20 ~\text{ (since } AB \gt 0) \end{align*}
        $$

        Therefore, the diameter, $AB$, is $20$ units long.

    9.  There is no solution provided for this question.

    10. We first draw the radius $OD$.

        ![A circle with centre O has point B on the major arc CD such that OBD = 70 degrees and OCD = 50 degrees. SegmentsCO, OB, OD, CD, and BD are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/77f009d3-Q10-2.svg)

        $\triangle OBD$ is isosceles since $OB$ and $OD$ are radii of the same circle. Thus, $\angle ODB=\angle OBD = 70 ^\circ$.

        $\triangle OCD$ is isosceles since $OC$ and $OD$ are radii of the same circle. Thus, $\angle ODC=\angle OCD =50 ^\circ$.

        Then, $\angle CDB = 50 ^\circ+70^\circ=120^\circ$.

        By the Inscribed Angle Property, the reflex angle at $O$ is: $2\angle BDC = 2(120^\circ)=240^\circ$.

        Therefore, $\angle CDB=120^\circ$ and the reflex angle at $O$ is $240^\circ$.

    11. There is no solution provided for this question.

    12. We consider two cases: $BD$ is a diameter or $BD$ is not a diameter.

        If $BD$ is a diameter, then by the Angles in a Semicircle Property, $\angle A=\angle C = 90^\circ$. Then, $\angle A + \angle C = 90^\circ + 90 ^\circ=180 ^\circ$, so that $\angle A$ and $\angle C$ are supplementary, as required.

        Suppose $BD$ is not a diameter. Then, $B$ and $D$ divide the circumference into two arcs, a major arc and a minor arc. Without loss of generality, we assume that $A$ is on the major arc.

        ![Quadrilateral ABCD is inscribed inside a circle.](../../../assets/cemc/measurement-geometry-and-trigonometry/3bd9e3ce-Q12-1.svg)

        Let the centre of the circle be $O$ and let $\angle A = x$. By the Inscribed Angle Property, $\angle DOB=2x$.

        ![Radii DO and OB are drawn.](../../../assets/cemc/measurement-geometry-and-trigonometry/dd295506-Q12-2.svg)

        Let $\angle C = y$. Since $C$ is on the minor arc, the Inscribed Angle Property in this case applies to the reflex angle $DOB$ so that reflex angle $DOB$ is $2y$.

        ![](../../../assets/cemc/measurement-geometry-and-trigonometry/bd171e66-Q12-3.svg)

        Since $2x+2y=360 ^\circ$ (they form a complete rotation around point $O$), then $x+y=180 ^\circ$.

        Therefore, $\angle A$ and $\angle C$ are supplementary, as required.

        **Additional Comments**

        <!-- -->

        a.  In the part of the proof that deals with the case in which $BD$ is not a diameter, it is stated that "without loss of generality" we can assume that $A$ is on the major arc.

            <!-- -->

            i.  The assumption is necessary so we can distinguish when the Inscribed Angle Property applies to the central angle and when it applies to the reflex central angle.
            ii. The assumption is made without limiting the proof ("without loss of generality") because if the quadrilateral is named $ABCD$ then $A$ and $C$ are not adjacent vertices so that one of them must be on the minor arc of $BD$ and the other must be on the major arc of $BD$. If the diagram is drawn the other way around, the proof is still valid: we simply replace each instance of $A$ with $C$ and vice versa.

        b.  The diagrams above are drawn such that the centre of the circle is contained within the quadrilateral. This does not need to be the case as the following diagram shows.

            ![Quadrilateral ABCD is inscribed in a circle with centre O such that no part of the quadrilateral contains the centre. Angle BAD = x degrees, angle BCD = y degrees, angle BOD = 2x degrees, and reflex angle BOD = 2y degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/965abb41-Q12-4.svg)
