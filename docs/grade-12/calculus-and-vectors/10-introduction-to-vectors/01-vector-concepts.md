---
title: "Vector Concepts"
source: "https://courseware.cemc.uwaterloo.ca/11/28/assignments/40"
course: "Calculus and Vectors"
---

# Vector Concepts

## Lesson Part 1

Welcome to vectors.

### In This Module

In this first module entitled vector concepts, an introduction to vectors if you will, we're going to look at the question: “What is a vector?”

Consider for a second the job of an aerospace engineer who might be required to determine thrust needed to get an airplane or a space shuttle to lift off of the ground. They would be using a mathematical model, a mathematical tool, called vectors. But don't worry, vectors are not just rocket science.

![Image of a space shuttle lifting off.](../../../assets/cemc/calculus-and-vectors/42189f24-spaceshuttlenasa.png)

Source: NASA. \[Photo\]. STS-132 Shuttle Mission Imagery. Retrieved from http://spaceflight.nasa.gov/gallery/images/shuttle/sts-132/html/sts132-s-074.htm

### In This Unit

<!-- -->

-   We will learn how vectors can be used to represent many different quantities in the real world.
-   We will solve related problems.

### Language

Without any further ado, let's jump into this first module on vector concepts. I will apologize in advance for this module. It's a little bit slow. As is often the case when we first enter into a module, we have some language that we need to define so that we can talk intelligently about vectors.

A scalar is a quantity with magnitude only.

Compare that to a vector.

A vector is a quantity with both magnitude **and** direction.

Scalars, we've seen examples of these in the past: distance, speed, mass. And you can see when we go to the vector list, the close relationship between vectors and scalars, even the close language. But there's one addition here. We have a direction involved with each of these items in the vector list. And again, these are just examples: displacement, velocity, and weight.

Scalar

<!-- -->

-   **Distance** is a scalar quantity\
    e.g., Keri lives $6$ km from the University of Waterloo
-   **Speed** is a scalar\
    e.g., the plane is travelling at a speed of $852$ km/h
-   **Mass** is a scalar\
    e.g., Mr. Ford has a mass of $100$ kg

Vector

<!-- -->

-   **Displacement** is distance in a given direction\
    e.g., Keri lives $6$ km northeast of the University of Waterloo
-   **Velocity** is speed in a given direction\
    e.g., the velocity of the plane is $852$ km/h west
-   **Weight** is force downwards due to gravity\
    e.g., Mr. Ford has a weight of $980$ N (downwards)

Specifically, if we look at the last item in each list, we're distinguishing between mass and weight. Mass is a scalar. A certain person, Mr. Ford in this example, has mass of $100$ kilograms, but his weight would be defined to be $980$ Newtons. That is a downward force as a result of gravity.

### Representation

Geometrically, we use a ray to represent a vector. A ray is a directed line segment, that is a line segment with an arrow on the end.

Here is an example: vector $AB$, that is the vector of starting at point $A$, ending at point $B$. ![There is an arrow pointing from point A to point B.](../../../assets/cemc/calculus-and-vectors/a2f326b0-vector-rays-b.png)

The beginning point $A$, we call the tail of the vector, and the ending point $B$, we call the tip. And this vector $AB$ is denoted with the directed line segment over top of the letters: $\overrightarrow{AB} = 200$ km/h NE.

![](../../../assets/cemc/calculus-and-vectors/afbc015b-vector-rays-c.png)

Vectors can also be labelled using single lowercase letters, in this case vector $u$: $\vec{u} = 200$ km/h NE.

Here is a second example.\
![A directed line segment from point B to point A.](../../../assets/cemc/calculus-and-vectors/4cac0b71-vector-rays-d2.png)\
It is very similar to our first example except it's vector $BA$: $\overrightarrow{BA} = 200$ km/h SW. We're beginning at $B$, ending at $A$, and notice the direction change. The first vector was northeast. The second vector, $BA$, is now opposite in direction: it's southwest. This vector can also be called by a single letter name, in this case vector $v$: $\vec{v} = 200$ km/h SW.

The length of the ray is a positive real number, which represents the magnitude of the vector.

If the magnitude of a vector is zero, we call it the zero vector and denote it as a 0 with the vector symbol over it: $\vec{0}$. This is a useful vector despite the fact that its magnitude is $0$ and its direction is undefined.

### Magnitude

Recall in the definition of a vector, we said that a vector has both magnitude and direction. Also, recall in the previous example we had $\vec{u} = 200$ km/h NE and $\vec{v} = 200$ km/h SW.

To show magnitude, we place the vector name in absolute value bars. That is, for example, from our previous example, $\lvert \vec{u} \rvert = 200$ km/h.

Opposite vectors have the same magnitude but are opposite in direction. And again, as we saw in the previous example, $\vec{u} = -\vec{v}$ but $\lvert \vec{u} \rvert = \lvert \vec{v} \rvert$; that is they were opposite in direction but their magnitudes were equal.

Two vectors are equal if and only if they have the same **magnitude** and **direction**. And this is a key idea here about vectors, that is, they do not need to be in the exact same position.

A vector can be moved. Think of two vectors, for example vector $AB$ and vector $PQ$.\
![Vector PQ has the same direction and magnitude as vector AB.](../../../assets/cemc/calculus-and-vectors/6873fb03-vectorequality.gif)\
Think of moving vector $AB$ around the page. As long as the same direction is maintained and its magnitude is maintained, we can take this vector $AB$ and slide it all over the page. In fact, we could move it and map it right on to vector $PQ$, since $PQ$ is in the same direction and has the same length or magnitude as vector $AB$.

### Check Your Understanding A

#### Question

Determine which of the following quantities is a vector, and which is a scalar:

<!-- -->

a.  The age of a child
b.  The velocity of a wave at the beach
c.  The amount of friction on an icy surface
d.  The displacement of a helium balloon floating through the air
e.  The density of a lead weight
f.  The temperature of a swimming pool

??? success "Answer"

    <!-- -->

    a.  scalar
    b.  vector
    c.  scalar
    d.  vector
    e.  scalar
    f.  scalar

    **Feedback**

    Remember that vectors have both magnitude and direction. If the quantity has magnitude only, it is a scalar. For example, the force of a wave is a vector since force has a magnitude and a direction in which the force is applied. On the other hand, the amount of force a wave produces is a scalar since it has magnitude only and no direction.

## Lesson Part 2

### Examples

#### Example 1

Draw a vector to represent the displacement of a box moved $12$ m up a ramp which is inclined at $30^\circ$ to the horizontal.

??? success "Solution"

    So as you might imagine, the first thing we would do here is we would draw a horizontal.

    ![](../../../assets/cemc/calculus-and-vectors/6aadc262-example1_a.png)

    Maybe we'd take a protractor and measure out a $30^\circ$ angle to the horizontal.

    ![](../../../assets/cemc/calculus-and-vectors/3417c977-example1_b.png)

    Now, the box is moved $12$ meters up the ramp. That's an awfully long distance for our page. It's probably not going to fit on our page. So perhaps we introduce a scale. $1$ centimeter equals $2$ meters, in which case the length of our segment would be $6$ centimeters. So we would draw a $6$-centimeter segment at $30$ degrees to the horizontal, put an arrow at the tip. And we would be done.

    ![A ray labelled 12 meters is drawn at a labelled 30 degree angle from a horizontal line. A scale indicates that 1 cm is 2 m.](../../../assets/cemc/calculus-and-vectors/6d2dcb21-example1_e.png)

#### Example 2 - Part A

$ABCDEF$ is a regular hexagon. Give examples of vectors formed between pairs of vertices of hexagon $ABCDEF$ which are equal.

![](../../../assets/cemc/calculus-and-vectors/00b7ca00-hexagon.png)

??? success "Solution"

    We have many different possibilities to choose from here. For example, $\overrightarrow{AB}$ is equal to what?

    ![](../../../assets/cemc/calculus-and-vectors/ed0b305a-hexagon_a_2.png)

    $\overrightarrow{ED}$ would be a good choice. Thats is, $\overrightarrow{AB} =\overrightarrow{ED}$.

    ![](../../../assets/cemc/calculus-and-vectors/5c812c98-hexagon_a_3.png)

    How about $\overrightarrow{FE}$? What is $\overrightarrow{FE}$ equal to?

    ![](../../../assets/cemc/calculus-and-vectors/d1a84c74-hexagon_a_4.png)

    Again, we have a few choices, but $BC$ works. That is, $\overrightarrow{FE}=\overrightarrow{BC}$.

    ![](../../../assets/cemc/calculus-and-vectors/1a98ccc2-hexagon_a_5.png)

#### Example 2 - Rest of the Parts

$ABCDEF$ is a regular hexagon.\
![](../../../assets/cemc/calculus-and-vectors/00b7ca00-hexagon.png)\
Give examples of vectors formed between pairs of vertices of hexagon $ABCDEF$ which meet each criteria.

<!-- -->

b.  parallel but with different magnitudes
c.  equal in magnitude but opposite in direction
d.  equal in magnitude but not parallel
e.  different in both magnitude and direction

Please take the time now to try parts b, c, d, and e. Realize that there are many different possible solutions to each of these questions. Possible solutions will follow.

##### Possible Solutions

<!-- -->

b.  $\overrightarrow{ED}$ and $\overrightarrow{FC}$\
    ![](../../../assets/cemc/calculus-and-vectors/92d141a4-hexagon-b.png)
c.  $\overrightarrow{FA}$ and $\overrightarrow{CD}$\
    ![](../../../assets/cemc/calculus-and-vectors/a67702a2-hexagon-c.png)
d.  $\overrightarrow{FE}$ and $\overrightarrow{ED}$\
    ![](../../../assets/cemc/calculus-and-vectors/98a8327a-hexagon-d.png)
e.  $\overrightarrow{EA}$ and $\overrightarrow{EB}$\
    ![](../../../assets/cemc/calculus-and-vectors/2b3b8a36-hexagon-e.png)

## Lesson Part 3

### Vector Direction

While we don't have a special symbol for the direction of a vector like we did to represent magnitude, we specify the direction by stating a compass direction or the angle that the vector makes with the horizontal or vertical (e.g., $30^{\circ}$ above the horizontal or N $20^\circ$ W). This direction means begin pointing north, but then rotate $20^{\circ}$ toward the west. We can also state the direction of a vector relative to another vector.

### Angle Between Vectors

The angle between two vectors is the angle $\leq 180^\circ$ formed when the vectors are placed **tail to tail**, that is, starting at the same point.

![Image of two vectors placed tail to tail with an angle of theta marked between them.](../../../assets/cemc/calculus-and-vectors/bce5f316-angle.png)

### Example 3 - Part a

$MNOP$ is a rectangle with side lengths $3$ and $5$.

![Sides MN and OP having length 3, and sides MP and NO having length 5.](../../../assets/cemc/calculus-and-vectors/05304e63-ex3rectangle.png)

$Q$ is the midpoint of $MP$.

Find the angle between the following vectors: $\overrightarrow{NP}$ and $\overrightarrow{NO}$.

??? success "Solution"

    Fortunately for us, $\overrightarrow{NP}$ and $\overrightarrow{NO}$ are already arranged as we need them, that is tail to tail. They both start at vertex $N$. I now construct vectors $\overrightarrow{NP}$ and $\overrightarrow{NO}$, so that we can see them on our diagram.

    ![Vector NP is diagonal](../../../assets/cemc/calculus-and-vectors/b3233339-ex3a2.png)

    Once $\overrightarrow{NP}$ and $\overrightarrow{NO}$ have been constructed, I see that I have a right-angle triangle $\triangle{NPO}$ with a right angle at $O$. If I call angle $PNO$ theta, then the tan of angle theta is opposite over adjacent, which is $\dfrac{3}{5}$.

    ![](../../../assets/cemc/calculus-and-vectors/947bd199-ex3a4.png)

    Recall that there are an infinite number of solutions to this equation. However, we require theta to be between $0^{\circ}$ and $180^{\circ}$ inclusive, so we have this one solution, $\theta = \tan^{-1}\left(\dfrac{3}{5}\right) \approx 31^{\circ}$.

### Example 3 - Part b

Find the angle between the following vectors: $\overrightarrow{NM}$ and $\overrightarrow{NQ}$. Give this question a try.

??? success "Solution"

    ![Rectangle MNOP with vector NQ drawn in and angle QNM labelled as alpha.](../../../assets/cemc/calculus-and-vectors/72c40094-ex3b1.png)

    $$
    \begin{align*} \tan{\alpha} &= \dfrac{2.5}{3} \\ \alpha&=\tan^{-1}\left(\dfrac{2.5}{3}\right)\\ \alpha&\approx39.81^{\circ}\\ \end{align*}
    $$

### Example 3 - Part c

Find the angle between the following vectors: $\overrightarrow{NQ}$ and $\overrightarrow{QP}$.

??? success "Solution"

    A common mistake here would be to construct $\overrightarrow{NQ}$ and then $\overrightarrow{QP}$ and attempt to find $\angle{NQP}$. But remember, when we want to find the angle between two vectors, the two vectors need to be arranged tail to tail. These two vectors, the way they are drawn, are arranged tip to tail.

    ![](../../../assets/cemc/calculus-and-vectors/e08af0ff-ex3c3.png)

    We must move $\overrightarrow{QP}$ so that $Q$ and $N$ coincide, that is, that the two vectors are now arranged tail to tail.

    ![Vector QP has been shifted so that the tail starts at N.](../../../assets/cemc/calculus-and-vectors/f927d90e-ex3c5.png)

    The angle that we're actually looking for is $\angle{QNO}$, which we will call $\beta$. This angle is just $90^{\circ}$ minus $\angle{MNQ}$, which was $\alpha$.

    ![](../../../assets/cemc/calculus-and-vectors/5b41079d-ex3c6.png)

    $$
    \begin{align*} \beta &= 90^\circ - \alpha \\ \beta &\approx 90^\circ - 39.81^{\circ} \\ \beta &\approx 50.19^{\circ} \end{align*}
    $$

## Lesson Part 4

### Scalar Multiplication

When two vectors are parallel, one of the vectors can be expressed in terms of the other using scalar multiplication.

In general, given some real number $k$, $k\vec{a}$ is a vector with the following attributes:

<!-- -->

i.  Its magnitude is $\lvert k\vec{a} \rvert = \lvert {k} \rvert \lvert \vec{a} \rvert$.
ii. Its direction is the same as $\vec{a}$ if $k \gt 0$ and opposite to $\vec{a}$ if $k \lt 0$ (if $k = 0$, then $k\vec{a} = \vec{0}$).

Consider the following examples:

![](../../../assets/cemc/calculus-and-vectors/2ed11824-scalarmultanimation.gif)

Imagine a vector, $a$. If we multiply $\vec{a}$ by $2$ (denoted $2\vec{a}$), then our resulting vector will be double the length of $\vec{a}$. It can be obtained by drawing two vectors of length $\vec{a}$, the second of which starts at the tip of the first.

If we decide to multiply $\vec{a}$ by $0.5$ (denoted $0.5\vec{a}$), we will end up with a vector that is half the length of $\vec{a}$.

Finally, if we multiply $\vec{a}$ by $-1.5$ (denoted $-1.5\vec{a}$), we can take our previous vector, $0.5\vec{a}$, and place two additional vectors tip-to-tail to obtain a vector of length $1.5\vec{a}$ in the same direction as $\vec{a}$. However, since we multiplied our vector by a negative number ($-1.5$), the direction of the resulting vector will be in the opposite direction of $\vec{a}$.

#### Example 4 - Part A

Given that $\lvert \vec{v} \rvert = 5$, find the magnitude of $2\vec{v}$.

??? success "Solution"

    Well, the magnitude of twice vector $v$ is the magnitude of $2$ (which is $2$), times the magnitude of vector $v$ (which is $5$). So $10$ is the answer.

    $\lvert 2\vec{v} \rvert = \lvert 2 \rvert \lvert \vec{v} \rvert = (2)(5) = 10$

#### Example 4 - Continued

Go ahead and try b) and c) on your own now.

Given that $\lvert \vec{v} \rvert = 5$, find the magnitude of each of the following vectors:

**b.** $-4\vec{v}$

**c.** $\dfrac{1}{5}\vec{v}$

**b.** $\lvert -4\vec{v} \rvert = \lvert -4\rvert \lvert \vec{v} \rvert = (4)(5) = 20$

**c.** $\left \lvert \dfrac{1}{5}\vec{v} \right \rvert = \left \lvert \dfrac{1}{5} \right \rvert \lvert \vec{v} \rvert = \dfrac{1}{5} (5) = 1$

We notice the answer in c) was $1$. The magnitude of one fifth $\vec{v}$ was $1$. Because the magnitude turned out to be $1$, this particular vector has a special name. It is what's called a unit vector.

### Unit Vector

One of the things that we will be required to do at certain points in this unit on vectors is create unit vectors that are in the direction of a given vector.

In the example here, we have a nonzero vector, $u$. So $\vec{u}$ could have any non-zero magnitude. We want to know how to scale the vector so that it is a unit vector. To create a unit vector in the direction of a non-zero $\vec{u}$, multiply $\vec{u}$ by the scalar equal to the reciprocal of the magnitude of $\vec{u}$, in other words, $1$ over the magnitude of $\vec{u}$.

That is, $\vec{v} = \dfrac{1}{\lvert \vec{u}\rvert} \vec{u}$ is a unit vector in the direction of $\vec{u}$.

This unit vector is written with a caret over top of it and is notationally written $\hat{u} = \dfrac{1}{\lvert \vec{u} \rvert} \vec{u}$. It is pronounced “u-hat” or “u-cap” and is equal to $1$ over the magnitude of $\vec{u}$ times $\vec{u}$.

#### Example 5

If $\lvert \vec{a} \rvert = 12$, state a unit vector in the direction of $\vec{a}$. Go ahead and try this question now. Remember to use our new notation for unit vector $a$.

??? success "Solution"

    A unit vector in the direction of $\vec{a}$ would be the vector $\vec{a}$ multiplied by a scalar equal to the reciprocal of $\lvert \vec{a} \rvert$.

    That is,

    $$
    \hat{a} = \dfrac{1}{12}\vec{a}
    $$

### Conclusion

In this first module on vectors, we have

<!-- -->

-   distinguished the difference between a vector and a scalar,
-   defined opposite vectors, equal vectors, and the magnitude of a vector,
-   looked at how to determine the angle between two vectors,
-   talked about scalar multiplication, and
-   talked about a unit vector.

Notice in Example 5 that the answer was a vector. We took a vector, $a$, and we scaled it. That is, we multiplied it by a real number (a scalar) and the result was still a vector. This is an important concept that you should take away from this first module on vectors.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |

## Review

### Question 01

Determine which of the following quantities is a vector, and which is a scalar:

<!-- -->

a.  The age of a child
b.  The velocity of a wave at the beach
c.  The amount of friction on an icy surface
d.  The displacement of a helium balloon floating through the air
e.  The density of a lead weight
f.  The temperature of a swimming pool

??? success "Answer"

    <!-- -->

    a.  scalar
    b.  vector
    c.  scalar
    d.  vector
    e.  scalar
    f.  scalar

    **Feedback**

    Remember that vectors have both magnitude and direction. If the quantity has magnitude only, it is a scalar. For example, the force of a wave is a vector since force has a magnitude and a direction in which the force is applied. On the other hand, the amount of force a wave produces is a scalar since it has magnitude only and no direction.

## Exercises

1.  In the diagram at the right, $\bigtriangleup AFB$ and $\bigtriangleup BEC$ are equilateral, and $ACDG$ is a rectangle. ![Rectangle ACDG with points F, E equidistant from G, D on GD; B bisects AC; vectors AF FE, vectors CE FB](../../../assets/cemc/calculus-and-vectors/e4df72f7-exercise1.png)

    <!-- -->

    a.  Write down two other vectors **equal** to $\overrightarrow{AB}$.
    b.  Write down three vectors which are **opposite** to $\overrightarrow{FE}$.
    c.  What vector is the **opposite** of $\overrightarrow{DC}$?
    d.  Write down $3$ vectors which have the same magnitude as $\overrightarrow{BC}$, but different direction.
    e.  What vector is equal to $2\overrightarrow{FE}$?
    f.  What vector is equal to $\frac{1}{2} \overrightarrow{FE}$?

2.  Using the diagram from #1, find the angles between the following vectors:

    <!-- -->

    a.  $\overrightarrow{AB}$ and $\overrightarrow{AF}$
    b.  $\overrightarrow{AF}$ and $\overrightarrow{AG}$
    c.  $\overrightarrow{DC}$ and $\overrightarrow{AB}$
    d.  $\overrightarrow{BC}$ and $\overrightarrow{CE}$
    e.  $\overrightarrow{EC}$ and $\overrightarrow{AG}$
    f.  $\overrightarrow{FD}$ and $\overrightarrow{BA}$

3.  Sketch a vector to represent each of the following quantities, using the specified scale:

    <!-- -->

    a.  a velocity of $30$ m/s \[south\], where $1~\text{cm} = 10~\text{m/s}$.
    b.  a force of $20$ Newtons, straight down, where $1~\text{cm} = 10~\text{N}$.
    c.  a displacement of $25$ metres to the right, where $1~\text{cm} = 10~\text{m}$.
    d.  an airplane taking off a runway at an angle of $30 ^{\circ}$ at a speed of $40$ km/h, where $1~\text{cm} = 10~\text{km/h}$.

4.  Using the grid at the right, choose a vector which equals: ![a points 5 units right, b 3 right 3 down, c 10 right, d 1 right, e 6 right 6 down, f 3 left 3 up, g 15 right](../../../assets/cemc/calculus-and-vectors/47e4604b-exercise4.png)

    <!-- -->

    a.  $-\vec{a}$
    b.  $3\vec{a}$
    c.  $-2\vec{b}$
    d.  a unit vector parallel to $\vec{a}$

5.  Given the vector $\vec{u}$ such that $\lvert \vec{u} \rvert = 8$ units, find the following:

    <!-- -->

    a.  $\left \lvert 3 \vec{u} \right \rvert$
    b.  $\left \lvert -\frac{3}{4} \vec{u} \right \rvert$
    c.  $\left \lvert -7 \vec{u} \right \rvert$

6.  Determine a unit vector parallel to each of the following vectors:

    <!-- -->

    a.  $\vec{a}$, given that $\lvert \vec{a} \rvert = 12$ units
    b.  $\vec{w}$, given that $\lvert \vec{w} \rvert = 10$ units
    c.  $\vec{u}$ (non-zero)

7.  A boat leaves harbour at $2:00$ and travels due south at $50$ km/h until $3:30$, when it turns east and travels at the same speed for another hour.

    <!-- -->

    a.  Write down the displacement vectors for each part of the journey.
    b.  What is the total distance covered?
    c.  What is the displacement vector between the starting point and ending point?

8.  Two planes leave an airport at the same time. Plane A travels northwest at $120$ km/h, while plane B travels due east at $150$ km/h. After one hour, they both land. If plane A must then travel to plane B's landing point, in what direction should it travel, and how long will it take if it travels at $120$ km/h?

??? success "Answers"

    1.  <!-- -->

        a.  $\overrightarrow{BC}$ and $\overrightarrow{FE}$
        b.  $\overrightarrow{BA}, \overrightarrow{CB}$ and $\overrightarrow{EF}$
        c.  $\overrightarrow{CD}$ or $\overrightarrow{AG}$
        d.  Any of $\overrightarrow{CB}, \overrightarrow{BA}, \overrightarrow{EF}, \pm \overrightarrow{AF}, \pm \overrightarrow{FB}, \pm \overrightarrow{BE}, \pm \overrightarrow{CE}$
        e.  $\overrightarrow{AC}$
        f.  $\overrightarrow{GF}$ or $\overrightarrow{ED}$

    2.  <!-- -->

        a.  $60^{\circ}$
        b.  $30^{\circ}$
        c.  $90^{\circ}$
        d.  $120^{\circ}$
        e.  $150^{\circ}$
        f.  $180^{\circ}$

    3.  <!-- -->

        a.  ![Axes with positive y-axis N, positive x-axis E, vector with magnitude 30 m/s pointing towards S](../../../assets/cemc/calculus-and-vectors/7e893e50-answer3a.png)
        b.  ![Axes with positive y-axis up, negativ x-axis left, vector with magnitude 20 N pointing downwards](../../../assets/cemc/calculus-and-vectors/79685c02-answer3b.png)
        c.  ![Axes with positive y-axis up, negative x-axis left, vector with magnitude 20 N pointing rightwards](../../../assets/cemc/calculus-and-vectors/088bd062-answer3c.png)
        d.  ![Axes with positive y-axis up, positive x-axis right, vector with magnitude 40 km/h pointing 30 degrees up of forward](../../../assets/cemc/calculus-and-vectors/ca4412b2-answer3d.png)

    4.  <!-- -->

        a.  $\vec{h}$
        b.  $\vec{g}$
        c.  $\vec{f}$
        d.  $\vec{d}$

    5.  <!-- -->

        a.  $24$
        b.  $6$
        c.  $56$

    6.  <!-- -->

        a.  $\hat{a}=\dfrac{\vec{a}}{12}$
        b.  $\hat{w}=\dfrac{\vec{w}}{10}$
        c.  $\hat{u}=\dfrac{\vec{u}}{\lvert \vec{u} \rvert}$

    7.  <!-- -->

        a.  $75~\text{km} [S]$, $50~\text{km} [E]$
        b.  $125~\text{km}$
        c.  $90.1~\text{km} [S 33.7^{\circ} E]$

    8.  $[E~20^\circ~S]$ for $2$ hours and $5$ minutes

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Ensure that vectors are tail to tail when measuring angles:

        <!-- -->

        a.  ![Rectangle ACDG with F, E equidistant from G, D on GD; B bisects AC; AF FE, CE FB; AF, AB bolded](../../../assets/cemc/calculus-and-vectors/7fe54925-solution2a.png)Since $\triangle{ABF}$ is equilateral, the angle between $\overrightarrow{AB}$ and $\overrightarrow{AF}$ is $\angle{FAB} = 60^\circ$.
        b.  ![Rectangle ACDG with F, E equidistant from G, D on GD; B bisects AC; AF FE, CE FB; AF, AG bolded](../../../assets/cemc/calculus-and-vectors/c3b7e503-solution2b.png)$\angle{BAG} = 90^\circ$ since $ACDG$ is a rectangle; from a), the angle between $\overrightarrow{AF}$ and $\overrightarrow{AG}$ is $\angle{GAF} = \angle{BAG} - \angle{FAB} = 90^\circ - 60^\circ = 30^\circ$.
        c.  ![Rectangle ACDG with F, E equidistant from G, D on GD; B bisects AC; AF FE, CE FB; AB, DC, AG - 2GA bolded](../../../assets/cemc/calculus-and-vectors/b0601556-solution2c.png)Note $\overrightarrow{DC} = \overrightarrow{GA}$. Placing $\overrightarrow{DC}$ tail-to-tail with $\overrightarrow{AB}$, the angle between them is $90^\circ$.
        d.  ![Rectangle ACDG with F, E equidistant from G, D on GD; B bisects AC; AF FE, CE FB; BC, CE, CB - 2BC bolded](../../../assets/cemc/calculus-and-vectors/73c07fd5-solution2d.png)Placing $\overrightarrow{BC}$ tail-to-tail with $\overrightarrow{CE}$, and noting $\angle{ECB} = 60^\circ$, we see the angle between the two vectors is $120^\circ$.
        e.  ![Rectangle ACDG with F, E equidistant from G, D on GD; B bisects AC; AF FE, CE FB; AG, EC, vector equiv. to AG w tail at E bolded](../../../assets/cemc/calculus-and-vectors/e8531895-solution2e.png)Placing $\overrightarrow{AG}$ tail-to-tail with $\overrightarrow{EC}$, and noting $\angle{DEC} = \angle{ECB} = 60^\circ$, we see the angle between $\overrightarrow{AG}$ and $\overrightarrow{EC}$ is $90^\circ + 60^\circ = 150^\circ$.
        f.  ![Rectangle ACDG with points F, E equidistant from G, D on GD; B bisects AC; AF FE, CE FB; AF, AB bolded](../../../assets/cemc/calculus-and-vectors/559fbd7b-solution2f.png)By inspection we see that $\overrightarrow{BA}$ and $\overrightarrow{FD}$ are antiparallel, so the angle between them will be $180^\circ$ when they are placed tail-to-tail.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The vector $-\vec{a}$ is a vector with the same magnitude as $\vec{a}$ and the opposite direction, that is, directly to the left. The only vector which satisfies these condition is $\vec{h}$; therefore, $\vec{h} = -\vec{a}$.
        b.  The vector $3\vec{a}$ is a vector with $3$ times the magnitude of $\vec{a}$ and the same direction, that is, directly to the right. The only vector which satisfies these condition is $\vec{g}$; therefore, $\vec{g} = 3\vec{a}$.
        c.  The vector $-2\vec{b}$ is a vector with $2$ times the magnitude of $\vec{b}$ and the opposite direction. The only vector which satisfies these condition is $\vec{f}$; therefore, $\vec{f} = -2\vec{b}$.
        d.  The vector $\vec{a}$ has a magnitude of $5$ units and points directly to the right; a unit vector parallel to $\vec{a}$ will have the same direction as $\vec{a}$ and a magnitude of $1$. The only vector which satisfies these condition is $\vec{d}$; therefore $\vec{d}$ is a unit vector parallel to $\vec{a}$.

    5.  There is no solution provided for this question.

    6.  A unit vector parallel to a given vector can be obtained by multiplying the given vector by a scalar equal to the reciprocal of its magnitude.

        <!-- -->

        a.  Since $\left \lvert \vec{a} \right \rvert = 12$ units, a unit vector parallel to $\vec{a}$ is $\dfrac{1}{\left \lvert \vec{a} \right \rvert} \vec{a} = \dfrac{1}{12} \vec{a}$.
        b.  Since $\left \lvert \vec{w} \right \rvert = 10$ units, a unit vector parallel to $\vec{w}$ is $\dfrac{1}{\left \lvert \vec{w} \right \rvert} \vec{w} = \dfrac{1}{10} \vec{w}$.
        c.  The magnitude of $\vec{u}$ is $\left \lvert \vec{u} \right \rvert$, so a unit vector parallel to $\vec{u}$ is $\dfrac{1}{\left \lvert \vec{u} \right \rvert} \vec{u}$.

    7.  There is no solution provided for this question.

    8.  ![Triangle ASB has A at origin, SB parallel to and below x-axis. AS, negative y-axis at 45 degrees; a = angle SAB; AB, positive x-axis at b degrees](../../../assets/cemc/calculus-and-vectors/2a24246e-solution8.png)

        In the diagram at the right, let $S$ be the starting point for both planes.

        Let $A$ and $B$ be the positions of Plane A and Plane B, respectively, after they make their initial flights.

        Setting $A$ to be the origin of the coordinate axes as shown, $\overrightarrow{AB}$ represents the path that Plane A must take to reach Plane B's landing point. Let $b$ be the angle that Plane A must travel, south of east.

        Since the direction of $\overrightarrow{SB}$ is due east and the direction of $\overrightarrow{SA}$ is northwest, $\overrightarrow{SA}$ makes an angle of $45^\circ$ with the horizontal. Then $\angle{ASB} = 135^\circ$.\
        Applying the cosine law,

        $$
        \begin{align*} \left \lvert \overrightarrow{AB} \right \rvert^2 &= \left \lvert \overrightarrow{SA} \right \rvert^2 + \left \lvert \overrightarrow{SB} \right \rvert^2 - 2\left \lvert \overrightarrow{SA} \right \rvert \left \lvert \overrightarrow{SB} \right \rvert(\cos(135^{\circ})) \newline \left \lvert \overrightarrow{AB} \right \rvert & = 249.7 \text{ km} \end{align*}
        $$

        Let $a = \angle{SAB}$. Using the sine law,

        $$
        \dfrac{\sin(a)}{150}=\dfrac{\sin{(135^{\circ})}}{249.7}
        $$

        we see $a = 25^{\circ}$ and hence $b = 90^\circ - 45^\circ - 25^\circ = 20^\circ$.

        Since $\left \lvert \overrightarrow{AB} \right \rvert = 249.7 \text{ km}$ is the distance Plane A must travel, and its velocity is $120 \text{ km/h}$, the time it takes will be $\dfrac{249.7}{120} \approx 2.08 \text{ h}$.

        Therefore, Plane A will reach Plane B in $2.08 \text{ h}$ (or $2$ hours, $5$ minutes) if it flies $120 \text{ km/h} ~ [E~20^\circ~S]$.
