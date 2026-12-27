---
title: "Algebraic Vectors"
source: "https://courseware.cemc.uwaterloo.ca/11/29/assignments/51"
course: "Calculus and Vectors"
---

# Algebraic Vectors

## Lesson Part 1

### Recall

Well, welcome to the second unit on vectors. In the first unit on vectors, we were introduced to quantities having both magnitude and direction. These were called geometric vectors, and now we're going to look at what are called algebraic vectors. We considered their geometric representation as a directed line segment or arrow.

### In This Unit

<!-- -->

-   We will introduce vectors in an $xy$-plane, a Cartesian coordinate system and consider the convenience that this new model provides.
-   We will refer to these as algebraic vectors otherwise called vectors in component form.

Vector $\vec{v}$ is defined to have magnitude $10$ and a direction of north $45^\circ$ east. This vector, $\vec{v}$, is an example of a geometric vector.

This was a typical representation of the concept throughout the first vector unit.

**Question:** Can we represent the same vector, $\vec{v}$, in a different way?

**Answer:** If the answer to this question was no, this would be an awfully short unit on vectors. Yes, by using the notion of algebraic vectors.

To represent a geometric vector algebraically, position the tail of the vector, $\vec{v}$, at the origin of a Cartesian $xy$-plane.

In our case, $\lvert \vec{v}\rvert=10$ and the direction is north $45^\circ$ east, which corresponds to an angle of $45^\circ$ CCW (counter-clockwise) from the positive $x$-axis (this is defined as standard position). The question is how is this different? What is the advantage? It really looks like the same representation as the first unit.

Well, it turns out we can now represent vector $\vec{v}$ using coordinates $x$ and $y$, where $(x,y)$ is the location of the tip of vector $\vec{v}$ when its tail is positioned at the origin.

![A dotted line segment y, perpendicular to the x-axis, joins the x-axis to the point (x,y).](../../../assets/cemc/calculus-and-vectors/41780e70-beginning2.png)

This raises the question: How do we find the coordinates $x$ and $y$ given the magnitude of the vector and its direction?

Again, as has often been the case in our study of vectors thus far, along comes trigonometry. We have a right triangle this time. Nice. So we can employ SOH CAH TOA or whatever acronym you use.

The cos of $45^{\circ}$ is adjacent over hypotenuse. Adjacent is $x$. The hypotenuse is the magnitude of $\vec{v}$.

$$
\begin{align*} \cos(45^\circ) &= \dfrac{x}{\lvert \vec{v}\rvert}\\ \dfrac{1}{\sqrt{2}} &= \dfrac{x}{10}\\ \dfrac{10}{\sqrt{2}} &= x \qquad \text{(rationalize the denominator)}\\ x &= 5\sqrt{2} \end{align*}
$$

Similarly, we could say that the sine of $45^{\circ}$ is opposite over hypotenuse. That's $y$ over the magnitude of vector $v$. And we get the same result.

$$
\begin{align*} \sin(45^\circ) &= \dfrac{y}{\lvert \vec{v}\rvert}\\ \dfrac{1}{\sqrt{2}} &= \dfrac{y}{10}\\ \dfrac{10}{\sqrt{2}} &= y \qquad \text{(rationalize the denominator)}\\ y &= 5\sqrt{2} \end{align*}
$$

Well, we didn't really need trigonometry there. We have a $45^{\circ}$ angle in this right triangle, so it's an isosceles right triangle. That is, $x = y$. So it makes sense that $y$ is also $5\sqrt{2}$. Or alternatively, we could have used the ratio of the sides of this $1\sqrt{2}$ triangle to get the value of $y$.

Therefore, vector $\vec{v}$ can be written algebraically as an ordered pair $(5\sqrt{2},5\sqrt{2})$.

The ordered pair $(5\sqrt{2},5\sqrt{2})$ is an example of an algebraic vector.

In the ordered pair, $x=5\sqrt{2}$ and $y=5\sqrt{2}$ are referred to as the $x$ and $y$ components of the vector $\vec{v}$. As a result, $\vec{v}=(5\sqrt{2},5\sqrt{2})$ may be said to be in component form.

So at this point, you might be thinking, wow, we have this ordered pair, $(5\sqrt{2},5\sqrt{2})$, and it represents a vector. But it would also represent a point in the $xy$-plane. So how will I know which it is? If I'm given an ordered pair $(x,y)$, how do I know if it means a vector or a point? And well, the truth is that the context in which the ordered pair is provided will give away the game, whether we're talking about a vector or an ordered pair or a point in the plane.

The position vector of a point $P$ is the vector $\overrightarrow{OP}$ with tail at the origin $O$ and tip at the point $P$.

## Lesson Part 2

### Examples

#### Example 1

Draw vector $\overrightarrow{OP} = (-2,3)$ and determine its magnitude and direction.

??? success "Solution"

    We begin by drawing a picture. Place $\overrightarrow{OP}$ on the $xy$-plane. $P$ is at $(-2, 3)$.

    We want to find angle $\theta$ (its direction), remember, in standard position here, that's going to be measured from the positive $x$-axis. We are also asked to find the magnitude of $\overrightarrow{OP}$.

    ![.](../../../assets/cemc/calculus-and-vectors/47b91244-ex1_2.png)

    Well, the magnitude is easy. We just find the length of the segment $OP$. $O$ again is the origin, $(0,0)$. $P$ is $(-2, 3)$. We can use our length formula.

    $$
    \begin{align*} \lvert \overrightarrow{OP} \rvert &= \sqrt{(\Delta{x})^2+(\Delta{y})^2}\\ &= \sqrt{(-2)^2+(3)^2} \\ &= \sqrt{13} \end{align*}
    $$

    We get $\sqrt{13}$ as the magnitude of the vector.

    Then we use a little bit of trigonometry. We solve the equation $\tan(\theta) = \dfrac{3}{-2}$. Recall $\tan{\theta}$ is opposite over adjacent.

    $$
    \tan(\theta) = \dfrac{3}{-2} \implies \theta \approx 124^\circ
    $$

    Now we have to do a little bit of work here. Notice that a calculator would return $\theta = \tan^{-1} \left (\dfrac{3}{-2} \right) \approx -56^\circ$. If we typed in $\theta = \tan^{-1} \left (\dfrac{3}{2} \right)$, we'd get positive $56$ degrees. Thus, we must consider which quadrant the vector lies in so that this $56^{\circ}$ angle that our calculator returns is the related acute angle. That is the angle between our vector and the $x$-axis. So therefore $\theta$ is its supplement. Thus, $\theta = 180^\circ -56^\circ= 124^\circ$.

    Therefore, $\lvert \overrightarrow{OP} \rvert = \sqrt{13}$ and $\overrightarrow{OP}$ makes an angle of $124^\circ$ with the positive $x$-axis.

    In general, any vector, $\vec{u}$, can be written as an ordered pair $(a,b)$ where

    $$
    \lvert \vec{u} \rvert = \sqrt{a^2+b^2} \qquad \text{ and } \qquad \theta=\tan^{-1} \left ( \dfrac{b}{a} \right)
    $$

    Note that $\theta$ is an angle measured CCW from the positive $x$-axis.

    When solving for $\theta = \tan^{-1} \left (\dfrac{b}{a}\right)$, there are two possible solutions for $0^\circ \leq \theta \leq 360^\circ$. The quadrant that $(a,b)$ lies in will determine the correct $\theta$.

    Consider what happens when $a = 0$ or $b = 0$. When $b = 0$, the point $P$ becomes $(a,0)$ where $a\neq 0$. And it lies on the positive $x$-axis when $a \gt 0$, in which case, $\theta = 0$ degrees. And similarly, $P$ would lie on the negative $x$-axis when $a \lt 0$. And in that case, $\theta$ would equal $180$ degrees. So consider when $a = 0$, the point $P$ becomes $(0, b)$, again $b \neq 0$ this time. And point $P$ would lie on the positive $y$-axis for $b$ greater than $0$, in which case $\theta = 90^{\circ}$. And $P$ would lie on the negative $y$-axis for $b \lt 0$, in which case $\theta = 270^{\circ}$.

#### Check Your Understanding A

##### Question

Express the algebraic vector with components $(0,5)$ as a geometric vector.

??? success "Answer"

    Magnitude: $5$

    Direction: $90^{\circ}$

    **Feedback**

    Given an algebraic vector, it is easiest to convert to the corresponding geometric vector, $\vec{v}$, by considering the triangle formed by the vector:

    ![The triangle formed by the vector, see description below.](../../../assets/cemc/calculus-and-vectors/e6a8fd73-review-03-feedback.png)

    **Image Description:** A line labelled $|\vec{v}|$ with degree $\theta$, where $\theta$ is an acute angle, goes to point $(x,y)$ in the first quadrant. A line, labelled $y$ goes from point $(x,y)$ to the $x$-axis, this line is perpendicular with the $x$-axis. A line, labelled $x$, goes from the origin $(0,0)$, along the $x$-axis to the point where line $y$ touches the $x$-axis. A triangle is formed with the three lines $|\vec{v}|$, $x$, and $y$.

    We know that $\left|\vec{v}\right|^{2}=x^{2}+y^{2}$ by the Pythagorean theorem, so:

    $|\vec{v}|=\sqrt{x^{2}+y^{2}}$

    In order to find the direction (labelled $\theta$), we can use a trigonometric ratio. We know that $\tan(\theta)=\dfrac{y}{x}$, so:

    $0 = \tan(\theta)^{-1}\left(\dfrac{y}{x}\right)$

    Note: If $x=0$, $\dfrac{y}{x}$ will be undefined. In this case, when $x=0$, $\theta=90^{\circ}$ for $y\gt 0$ and $\theta=270^{\circ}$ for $y\lt 0$-axis and positive $y$-axis are given the names $\hat{i}$ and $\hat{j}$ respectively, where $\vec{i}=(1,0)$ and $\vec{j}=(0,1)$.

    ![Construct a diagram where the unit vector j cap goes from the origin to the point (0,1), and unit vector i cap goes from the origin to the point (1,0).](../../../assets/cemc/calculus-and-vectors/061fb4d9-uv_1.png)

    We may express any vector in the $xy$-plane as a sum of scalar multiples of the vectors $\hat{i}$ and $\hat{j}$.

    For example, the vector $\overrightarrow{OP}=(5,6)$ can be expressed as a vector sum of scalar multiples of $\hat{i}$ and $\hat{j}$ in the following manner:

    $$
    \overrightarrow{OP} = (5,6) = 5\hat{i} +6\hat{j}
    $$

    In our diagram, we are going to scale $\hat{i}$ by $5$, scale $\hat{j}$ by a factor of $6$, and the vector sum of $5\hat{i}$ and $6\hat{j}$ will give us $\overrightarrow{OP}$.

    ![Make sure the tail of the j cap vector is touching the tip of the i cap vector.](../../../assets/cemc/calculus-and-vectors/6e38df18-uv_5.png)

    In general, ordered pair notation and unit vector notation are equivalent.

    Any algebraic vector can be written in either form:

    $$
    \vec{u} = \overrightarrow{OP} = (a,b)
    $$

    which is a position vector, or

    $$
    \vec{u}=\overrightarrow{OP} = a\hat{i} + b\hat{j}
    $$

    which we call unit vector notation.

### Vectors in $3$ Dimensions

Previously, we had considered geometric and algebraic vectors in the $2$-dimensional (Cartesian) plane. This model extends naturally to $3$ dimensions.

Consider the $2$-D $(xy)$ Cartesian plane comprised of the $x$ and $y$ axes.

If we add a third axis ($z$-axis) to our existing $xy$-plane such that all $3$ axes are mutually perpendicular to one another, we create a coordinate system which models $3$-dimensional space.

![](../../../assets/cemc/calculus-and-vectors/d3db3b7a-3d_4.png)

To visualize this, you might consider, for a moment, just looking into the corner of the room that you're sitting in. If you look into the corner of the room that you're in, I'm going to assume that you are not in a round room, then the very bottom of that corner, extending out to your left, we might call that the positive $x$-axis. Extending to the right, where the wall meets the floor, that would be the positive $y$-axis. And extending from the corner upward would be the positive $z$-axis.

A plane that contains two of the axes is known as a coordinate plane. For example, the plane containing the $x$- and $z$-axes is the $xz$-plane.

![3D space showing all 3 axis and all 3 planes.](../../../assets/cemc/calculus-and-vectors/6ce2d7cb-3d_planes.png)

To plot the $3$-dimensional point with coordinates $(a,b,c)$, move $a$ units from the origin in the $x$-direction, $b$ units in the $y$-direction, and $c$ units in the $z$-direction.

## Investigation 1

See the investigation in the side navigation.

## Lesson Part 4

### Examples

#### Example 2

Locate the point $P~(3,5,4)$ and sketch the position vector $\overrightarrow{OP} = 3\hat{i}+5\hat{j}+4\hat{k}$, where $\hat{i}=(1,0,0), \hat{j}=(0,1,0)$, and $\hat{k}=(0,0,1)$ are the special unit vectors pointing in the direction of the positive $x$-, $y$-, and $z$-axes, respectively. That is, we've extended $\hat{i}$ and $\hat{j}$ from our two-dimensional space into three dimensions, the $z$ coordinate is $0$ for $\hat{i}$ and $\hat{j}$. We've introduced a new unit vector $\vec{k}$. This time it is in the direction of the positive $z$-axis. Calculate the magnitude of $\overrightarrow{OP}$.

??? success "Solution"

    Draw a sketch of $\overrightarrow{OP}$. Again, its a position vector. $O$ is at the origin. I've drawn here the rectangular prism. I'm trying to find the magnitude of $\overrightarrow{OP}$. Consider adding a point $Q$ to this diagram. $Q$ would be directly below point $P$ in the $xy$-plane.

    ![The rectangular prism is bounded by a vertex at the origin and at the point P (3,5,4). Point Q is also one of the verticies of the rectangle.](../../../assets/cemc/calculus-and-vectors/71da012f-ex2_3.png)

    **Note:** The $x$ and $y$ coordinates help form the bottom (if $z$ is positive) or the top (if $z$ is negative) of the rectangular prism.

    If I want to find the magnitude of $\overrightarrow{OQ}$, well, $\overrightarrow{OQ}$ is a hypotenuse of a right triangle on the $xy$-plane. So

    $$
    \begin{align*} \lvert\overrightarrow{OQ}\rvert^2 &= 3^2 + 5^2 \\ \lvert {\color{NavyBlue}\overrightarrow{OQ}}\rvert &= \sqrt{3^2+5^2} =\sqrt{34} \end{align*}
    $$

    $\overrightarrow{OQ}$ is perpendicular to $\overrightarrow{PQ}$. That is, we have another right triangle, thus, by the Pythagorean theorem

    $$
    \lvert {\color{BrickRed}\overrightarrow{OP}}\rvert^2 = \lvert{\color{NavyBlue}\overrightarrow{OQ}}\rvert^2 + \lvert\overrightarrow{PQ}\rvert^2
    $$

    Observe $\lvert {\color{NavyBlue}\overrightarrow{OQ}}\rvert^2 = 3^2+5^2=34$ and $\lvert \overrightarrow{PQ}\rvert^2=4^2=16$, then

    $$
    \begin{align*} \lvert {\color{BrickRed}\overrightarrow{OP}}\rvert^2 &= 3^2+5^2+4^2 \\ \lvert {\color{BrickRed}\overrightarrow{OP}}\rvert &= \sqrt{3^2+5^2+4^2} = \sqrt{50} =5\sqrt{2} \end{align*}
    $$

    It's two applications of the Pythagorean theorem, or one application of the Pythagoras in $3$-space. In general, if $\overrightarrow{u}=(a,b,c)$, then $\lvert \overrightarrow{u}\rvert = \sqrt{a^2+b^2+c^2}$.

### Check Your Understanding B

#### Question

Rewrite $-\hat{i}+2\hat{j}$ as an ordered pair.

#### Answer—Version 1

$(-1,2)$

#### Feedback—Version 1

In order to convert from the given form into an ordered pair of the form $(x,y)$, the coefficient of $\hat{i}, -1$, becomes the $x$-coordinate, and the coefficient of $\hat{j},2$, becomes the $y$-coordinate. Thus, we obtain $(-1,2)$.

## Lesson Part 5

### Direction Angles

Next we want to talk about what are called direction angles. In $2$ dimensions, the direction of a vector is given by a single angle, as we previously saw. In $3$ dimensions, the direction of a vector is given by $3$ angles, called direction angles. Sometimes they are called directional cosines.

[Figure: image](https://courseware.cemc.uwaterloo.ca/web/Gr12CaAn000/Public_Html/AlgebraicVectors/images/1-algabraic-vectors/direction_4.png)

Image description: A dotted rectangle is drawn in $3$ dimensional space. The rectangle is bound by a vertex at the origin and a vertex at the point $P(a,b,c)$. Label the height of the rectangle along the $z$-axis as $c$.

The direction angles of vector $(a,b,c)$ are $\alpha$, $\beta$, and $\gamma$, which are the angles the vector makes with the positive $x$, $y$, and $z$ axes, respectively.

These angles are restricted to be

$$
0^\circ \leq \alpha, \beta, \gamma \leq 180^\circ
$$

For example, let's say, for argument's sake, that I am asked to find the direction of angle $\gamma$, that is, the angle between vector $(a,b,c)$ and the $z$-axis. Well, I can extract the right angle triangle with hypotenuse equal to the magnitude of the $\overrightarrow{OP}$ and side length $c$, that is, the $z$-coordinate of vector $(a,b,c)$. Then, the angle gamma is given by

$$
\cos(\gamma) =\dfrac{c}{\lvert \overrightarrow{OP}\rvert}
$$

Similarly, we can find the angle between the vector and the $x$-axis and the angle between the vector and the $y$-axis. All we have to do is change the component from $c$ to $a$ in the $x$ case and $b$ in the $y$ case, as shown.

$$
\cos(\alpha)=\dfrac{a}{\lvert \overrightarrow{OP} \rvert} \qquad \cos(\beta)=\dfrac{b}{\lvert\overrightarrow{OP}\rvert}
$$

## Investigation 2

See the investigation in the side navigation.

## Lesson Part 6

### Examples

#### Example 3

Find the direction angles of the vector $\vec{u}=(-2,3,0)$.

??? success "Solution"

    Using the definition of the direction angles,

    $$
    \begin{align*} \cos{\alpha} &= \dfrac{a}{\lvert \vec{u}\rvert}\\ &= \dfrac{-2}{\sqrt{(-2)^2+3^2+0^2}}\\ &= \dfrac{-2}{\sqrt{13}}\\ \therefore \alpha &\approx 124^\circ \end{align*}
    $$

    We repeat the process to find $\cos{(\beta})$, which is $b$ over the magnitude.

    $$
    \begin{align*}\cos(\beta) &= \frac{b}{\lvert \vec{u}\rvert} = \frac{3}{\sqrt{13}} \\ \therefore \beta &\approx 34^\circ\end{align*}
    $$

    In a similar way, for $\cos{(\gamma)}$ we find the angle between the vector, $u$, and the positive $z$-axis.

    $$
    \begin{align*}\cos(\gamma) &= \frac{c}{\lvert \vec{u}\rvert}= \frac{0}{\sqrt{13}} \\ \therefore \gamma &= 90^\circ\end{align*}
    $$

    Not surprising since this vector, $(-2, 3, 0)$, lies in the $xy$-plane and $z$ coordinate is $0$. So it makes a lot of sense, then, that $\gamma$ was equal to $90^{\circ}$ in this example.

#### Check Your Understanding C

##### Question

Given the magnitude of the vector and the angle $\theta$ between the vector and the positve $x$-axis, determine the components of the vector.

$|\vec{v}|=18, \theta=145^{\circ}$

??? success "Answer"

    $(-14.745,10.324)$

    **Feedback**

    The image below shows the relation of the side lengths of a triangle given a geometric vector (the magnitude of its hypotenuse and the angle made with the positive $x$-axis). The signed lengths of the horizontal and vertical sides of the triangle give the $x$ and $y$ components of vector $(a,b)$.

    ![The triangle formed by the vector, see description below.](../../../assets/cemc/calculus-and-vectors/6a3965ee-review-02-feedback.png)

    **Image Description:** A vector labelled $|\vec{v}|$ with degree $\theta$, where $\theta$ is an obtuse angle, points outwards in the second quadrant to point $(a,b)$. A line, labelled $|\vec{v}|sin{\theta}$ goes from point $(a,b)$ to the $x$-axis, this line is perpendicular with the $x$-axis. A line, labelled $|\vec{v}|cos{\theta}$, goes from the origin $(0,0)$, along the $x$-axis to the point where line $|\vec{v}|sin{\theta}$ touches the $x$-axis. A right angle triangle is formed with the three lines $|\vec{v}|$, $|\vec{v}|sin{\theta}$, and $|\vec{v}|cos{\theta}$.

    Therefore, the resulting algebraic vector is

    $\left(|\vec{v}|\cos(\theta), |\vec{v}|\sin(\theta)\right)$

    In this case, we have

    $\left(18\cos(145^{\circ}), 18\sin(145^{\circ})\right) = (-14.745, 10.324)$

#### Example 4

Find a unit vector in the direction of $\vec{v}=(a,b,c)$ and prove that $\cos^2(\alpha) +\cos^2(\beta)+\cos^2(\gamma)=1$, where $\alpha, \beta,\gamma$ are the direction angles of $\vec{v}$.

??? success "Solution"

    We are asked to find a unit vector which, by definition, has magnitude $1$.

    Recall from our first module in the first unit on vectors, we claimed that to create a unit vector in the direction of $\vec{v}$, we have to multiply $\vec{v}$ by the scalar equal to the reciprocal of the magnitude of $\vec{v}$.

    That is, $\hat{v}=\dfrac{1}{\lvert \vec{v}\rvert}\vec{v}$ is a unit vector in the direction of $\vec{v}$.

    Well, back in the first unit on vectors we didn't actually prove this. You just had to take my word for it. But we should have a look at this a little bit more closely at this point. So we know the magnitude of $\vec{v} = \sqrt{a^2+b^2+c^2}$. So we want to check that if we take $\vec{v}$ and we multiply it by $1$ over the magnitude of $\vec{v}$ that we actually get a vector of length $1$. Let's check that our claim is true.

    $$
    \dfrac{1}{\lvert\vec{v}\rvert} (\vec{v}) = \dfrac{1}{\lvert \vec{v}\rvert} (a,b,c)
    $$

    So $1$ over magnitude of $v$ times vector $a,b,c$ gives us $a$ over the magnitude of $v$

    $$
    \dfrac{1}{\lvert \vec{v}\rvert} (a,b,c) = \left ( \dfrac{a}{\lvert \vec{v}\rvert}, \dfrac{b}{\lvert \vec{v}\rvert}, \dfrac{c}{\lvert \vec{v}\rvert} \right)
    $$

    This gives us $a$ over $\sqrt{a^2+b^2+c^2}$, and likewise for the other two components of the vector, that's $b$ over the magnitude and $c$ over the magnitude.

    $$
    \left ( \dfrac{a}{\lvert \vec{v}\rvert}, \dfrac{b}{\lvert \vec{v}\rvert}, \dfrac{c}{\lvert \vec{v}\rvert} \right) = \left (\dfrac{a}{\sqrt{a^2+b^2+c^2}},\dfrac{b}{\sqrt{a^2+b^2+c^2}},\dfrac{c}{\sqrt{a^2+b^2+c^2}} \right)
    $$

    We want to check what the magnitude of this new vector is. Well, that's not hard to do. Recall that we will take each of these components, and we're going to square them and add them and then take the square root of the sum.

    $$
    \left \lvert \dfrac{\vec{v}}{\lvert \vec{v}\rvert} \right \rvert = \left \lvert \left ( \dfrac{a}{\sqrt{a^2+b^2+c^2}}, \dfrac{b}{\sqrt{a^2+b^2+c^2}},\dfrac{c}{\sqrt{a^2+b^2+c^2}} \right ) \right \rvert
    $$

    $$
    = \sqrt{\left ( \dfrac{a}{\sqrt{a^2+b^2+c^2}}\right )^2+\left ( \dfrac{b}{\sqrt{a^2+b^2+c^2}}\right )^2+\left ( \dfrac{c}{\sqrt{a^2+b^2+c^2}}\right )^2}
    $$

    $$
    = \sqrt{\left ( \dfrac{a^2}{a^2+b^2+c^2} \right)+\left ( \dfrac{b^2}{a^2+b^2+c^2} \right)+\left ( \dfrac{c^2}{a^2+b^2+c^2} \right)}
    $$

    We get a common denominator of ${a^2+b^2+c^2}$, which turns out to be our numerator.

    $$
    = \sqrt{\dfrac{a^2+b^2+c^2}{a^2+b^2+c^2}}
    $$

    Notice that the magnitude of this new vector is $1$, as we had previously claimed.

    $$
    =1
    $$

    Thus, our new vector is indeed a unit vector.

    It was also required that this new vector be in the same direction as $\vec{v}$.

    Since $\dfrac{1}{\lvert\vec{v}\rvert}$ is a positive scalar, then $\dfrac{1}{\lvert \vec{v}\rvert} (a,b,c) = \dfrac{1}{\lvert \vec{v}\rvert}(\vec{v})$ is in the same direction as $\vec{v}$.

    Therefore, the vector, $\hat{v}=\dfrac{1}{\lvert \vec{v}\rvert} (\vec{v})$, is indeed a unit vector in the direction of $\vec{v}$, as previously claimed.

    What's left is to prove that the $\cos(\alpha) + \cos(\beta) + \cos(\gamma)$ is equal to $1$, where again, alpha, beta, and gamma are the direction angles of $\vec{v}$.

    Since $\hat{v} = \dfrac{1}{\lvert \vec{v}\rvert} (\vec{v}) = \dfrac{1}{\lvert \vec{v}\rvert} (a,b,c) = \left ( \dfrac{a}{\lvert \vec{v}\rvert}, \dfrac{b}{\lvert \vec{v}\rvert}, \dfrac{c}{\lvert \vec{v}\rvert} \right)$ is indeed a unit vector, then

    $\begin{aligned}\sqrt{\left( \dfrac{a}{\lvert \vec{v} \rvert} \right )^2+\left( \dfrac{b}{\lvert \vec{v} \rvert} \right )^2+\left( \dfrac{c}{\lvert \vec{v} \rvert} \right )^2 } &=1 \end{aligned}$

    So if we now look inside the brackets, the round brackets that is, we have $a$ over the magnitude of $v$, $b$ over the magnitude of $v$, and likewise for $c$.

    $\begin{aligned}\left ( \dfrac{a}{\lvert \vec{v}\rvert} \right )^2 + \left ( \dfrac{b}{\lvert \vec{v}\rvert} \right )^2 + \left ( \dfrac{c}{\lvert \vec{v}\rvert} \right )^2 &=1\end{aligned}$

    But recall that the direction angles are given by

    $$
    \cos(\alpha) = \dfrac{a}{\lvert \vec{v} \rvert } \qquad \cos(\beta) = \dfrac{b}{\lvert \vec{v} \rvert } \qquad \cos(\gamma) = \dfrac{c}{\lvert \vec{v} \rvert }
    $$

    Substituting these into (1), we get $\cos^2(\alpha)+\cos^2(\beta)+\cos^2(\gamma)=1$, where $\alpha, \beta,\gamma$ are the direction angles of $\vec{v}$, as required.

    Well, if you've made it to this point and followed all of that, good for you. That was a lot of material, but we're at the end. Thanks for listening.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 4: Check Your Understanding A | Question 01—Version 1 |
| Lesson Part 6: Check Your Understanding B | Question 02 |
| Lesson Part 2: Check Your Understanding C | Question 03 |

## Review

### Question 01—Version 1

Rewrite $-\hat{i}+2\hat{j}$ as an ordered pair.

#### Answer—Version 1

$(-1,2)$

#### Feedback—Version 1

In order to convert from the given form into an ordered pair of the form $(x,y)$, the coefficient of $\hat{i}, -1$, becomes the $x$-coordinate, and the coefficient of $\hat{j},2$, becomes the $y$-coordinate. Thus, we obtain $(-1,2)$.

### Question 01—Version 2

Rewrite the given vector as an ordered pair:

$-4\hat{k}$

#### Answer—Version 2

$(0,0,-4)$

#### Feedback—Version 2

In order to convert from the given form into an ordered pair of the form $(x,y,z)$, the coefficient of $\hat{i}, 0$, becomes the $x$-coordinate, the coefficient of $\hat{j}, 0$, becomes the $y$-coordinate, and the coefficient of $\hat{k},-4$, becomes the $z$-coordinate. Thus, we obtain $(0,0,-4)$.

### Question 02

Given the magnitude of the vector and the angle $\theta$ between the vector and the positve $x$-axis, determine the components of the vector.

$|\vec{v}|=18$,$\theta=145^{\circ}$

??? success "Answer"

    $(-14.745,10.324)$

    **Feedback**

    The image below shows the relation of the side lengths of a triangle given a geometric vector (the magnitude of its hypotenuse and the angle made with the positive $x$-axis). The signed lengths of the horizontal and vertical sides of the triangle give the $x$ and $y$ components of vector $(a,b)$.

    ![The relation of side lengths, see description below.](../../../assets/cemc/calculus-and-vectors/6a3965ee-review-02-feedback.png)

    **Image Description:** A vector labelled $|\vec{v}|$ with degree $\theta$, where $\theta$ is an obtuse angle, points outwards in the second quadrant to point $(a,b)$. A line, labelled $|\vec{v}|sin{\theta}$ goes from point $(a,b)$ to the $x$-axis, this line is perpendicular with the $x$-axis. A line, labelled $|\vec{v}|cos{\theta}$, goes from the origin $(0,0)$, along the $x$-axis to the point where line $|\vec{v}|sin{\theta}$ touches the $x$-axis. A right angle triangle is formed with the three lines $|\vec{v}|$, $|\vec{v}|sin{\theta}$, and $|\vec{v}|cos{\theta}$.

    Therefore, the resulting algebraic vector is

    $\left(|\vec{v}|\cos(\theta), |\vec{v}|\sin(\theta)\right)$

    In this case, we have

    $\left(18\cos(145^{\circ}), 18\sin(145^{\circ})\right) = (-14.745, 10.324)$

### Question 03

Express the algebraic vector with components $(0,5)$ as a geometric vector.

??? success "Answer"

    Magnitude: $5$

    Direction: $90^{\circ}$

    **Feedback**

    Given an algebraic vector, it is easiest to convert to the corresponding geometric vector, $\vec{v}$, by considering the triangle formed by the vector:

    ![The triangle formed by the vector, see description below.](../../../assets/cemc/calculus-and-vectors/e6a8fd73-review-03-feedback.png)

    **Image Description:** A line labelled $|\vec{v}|$ with degree $\theta$, where $\theta$ is an acute angle, goes to point $(x,y)$ in the first quadrant. A line, labelled $y$ goes from point $(x,y)$ to the $x$-axis, this line is perpendicular with the $x$-axis. A line, labelled $x$, goes from the origin $(0,0)$, along the $x$-axis to the point where line $y$ touches the $x$-axis. A triangle is formed with the three lines $|\vec{v}|$, $x$, and $y$.

    We know that $\left|\vec{v}\right|^{2}=x^{2}+y^{2}$ by the Pythagorean theorem, so:

    $|\vec{v}|=\sqrt{x^{2}+y^{2}}$

    In order to find the direction (labelled $\theta$), we can use a trigonometric ratio. We know that $\tan(\theta)=\dfrac{y}{x}$, so:

    $0 = \tan(\theta)^{-1}\left(\dfrac{y}{x}\right)$

    Note: If $x=0$, $\dfrac{y}{x}$ will be undefined. In this case, when $x=0$, $\theta=90^{\circ}$ for $y\gt 0$ and $\theta=270^{\circ}$ for $y\lt 0$

## Exercises

1.  For each point $Q$ given, write the position vector $\overrightarrow{OQ}$ in terms of $\hat{i}$ and $\hat{j}$.

    <!-- -->

    a.  $Q~(3, -4)$
    b.  $Q~(-5, -1)$

2.  For each point $Q$ in question 1, find the magnitude of the position vector $\overrightarrow{OQ}$ and its direction relative to the positive $x$-axis.

3.  For each point $R$ given, find the magnitude of the position vector $\overrightarrow{OR}$.

    <!-- -->

    a.  $R~(4, -3, 12)$
    b.  $R~(2, -1, 3)$

4.  Write the position vectors of the point $A$ shown, in the form $a\hat{i} + b\hat{j} + c\hat{k}$.

    <!-- -->

    a.  ![Rectangular prism completing the vector (-4, 3, 2)](../../../assets/cemc/calculus-and-vectors/271cf462-exercise4a.png)
    b.  ![Rectangular prism completing the vector (5, -4, 3)](../../../assets/cemc/calculus-and-vectors/fb5717e8-exercise4b.png)

5.  Draw a sketch to show the point $D~(4, 2, -3)$ and draw the position vector $\overrightarrow{OD}$.

6.  Determine the direction angles for each of the following vectors.

    <!-- -->

    a.  $\vec{v} = 2\hat{i} - \hat{j} + 3\hat{k}$
    b.  $\overrightarrow{OA} = (-1, 4, -5)$
    c.  $\vec{u} = 5\hat{i} - 12\hat{k}$
    d.  $\overrightarrow{OB} = (0, 3, -4)$

7.  Each of the following general points lie on a coordinate axis and/or on a coordinate plane. If the point lies on a coordinate axis, state the axis on which it lies. For all other points, state the coordinate plane on which it lies.

    <!-- -->

    a.  $A~(x, y, 0)$
    b.  $B~(0, 0, z)$
    c.  $C~(x, 0, z)$
    d.  $D~(0, y, 0)$
    e.  $E~(0, y, z)$
    f.  $F~(x, 0, 0)$

8.  Given that $\left \lvert \vec{v} \right \rvert = 3\sqrt{5}$ and the direction angles of $\vec{v}$ are $\alpha = 41.8^\circ, \beta = 107.3^\circ$, and $\gamma = 126.6^\circ$, write $\vec{v}$ in the form $a\hat{i} + b\hat{j} + c\hat{k}$. Round the components of $\vec{v}$ to the nearest integer.

9.  Find a unit vector parallel to each of the given vectors.

    <!-- -->

    a.  $\vec{v} = (2, -5)$
    b.  $\overrightarrow{OZ} = \hat{i} - 2\hat{j} + 4\hat{k}$
    c.  $\vec{w} = (-5, 12)$
    d.  $\overrightarrow{OP} = 3\hat{i} + 3\hat{j} - \hat{k}$

10. Find the $3$ direction angles for a vector whose direction angles are all equal.

??? success "Answers"

    1.  <!-- -->

        a.  $3\hat{i} - 4\hat{j}$
        b.  $-5\hat{i} - \hat{j}$

    2.  <!-- -->

        a.  $\left \lvert \overrightarrow{OQ} \right \rvert = 5, 307^\circ$ or $-53^\circ$ from the positive $x$-axis.
        b.  $\left \lvert \overrightarrow{OQ} \right \rvert = \sqrt{26}, 191^\circ$ or $-169^\circ$ from the positive $x$-axis.

    3.  <!-- -->

        a.  $\left \lvert \overrightarrow{OR} \right \rvert = 13$
        b.  $\left \lvert \overrightarrow{OR} \right \rvert = \sqrt{14}$

    4.  <!-- -->

        a.  $\overrightarrow{OA} = -4\hat{i} + 3\hat{j} + 2\hat{k}$
        b.  $\overrightarrow{OA} = 5\hat{i} - 4\hat{j} + 3\hat{k}$

    5.  Answers may vary.\
        ![Rectangular prism completing the vector (4, 2, -3)](../../../assets/cemc/calculus-and-vectors/cab9a9bb-answer5.png)

    6.  <!-- -->

        a.  $\alpha = 57.7^\circ, \beta = 105.5^\circ, \gamma = 36.7^\circ$
        b.  $\alpha = 98.9^\circ, \beta = 51.9^\circ, \gamma = 140.5^\circ$
        c.  $\alpha = 67.3^\circ, \beta = 90^\circ, \gamma = 157.4^\circ$
        d.  $\alpha = 90^\circ, \beta = 53.1^\circ, \gamma = 143.1^\circ$

    7.  <!-- -->

        a.  $xy$-plane
        b.  $z$-axis
        c.  $xz$-plane
        d.  $y$-axis
        e.  $yz$-plane
        f.  $x$-axis

    8.  $\vec{v} \approx 5\hat{i} - 2\hat{j} - 4\hat{k}$

    9.  <!-- -->

        a.  $\left( \frac{2}{\sqrt{29}}, -\frac{5}{\sqrt{29}} \right)$
        b.  $\frac{1}{\sqrt{21}} \hat{i} - \frac{2}{\sqrt{21}} \hat{j} + \frac{4}{\sqrt{21}} \hat{k}$
        c.  $\left( -\frac{5}{13}, \frac{12}{13} \right)$
        d.  $\frac{3}{\sqrt{19}} \hat{i} + \frac{3}{\sqrt{19}} \hat{j} - \frac{1}{\sqrt{19}} \hat{k}$

    10. $54.7^\circ$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Sketching the vector in the Cartesian plane, ![Vector (3, -4) with angle between vector and positive x-axis labelled theta](../../../assets/cemc/calculus-and-vectors/3f711a04-solution2a.png) the magnitude of $\overrightarrow{OQ}$ is

            $$
            \begin{align*} \left \lvert \overrightarrow{OQ} \right \rvert &= \sqrt{3^2 + (-4)^2} \\ &= 5 \end{align*}
            $$

            and

            $$
            \begin{align*} \tan{(\theta)} &= \frac{-4}{3} \\ \theta &\approx -53^\circ \end{align*}
            $$

            which, corresponds to a direction of $53^\circ$ clockwise from the positive $x$-axis, or a direction of $360^\circ - 53^\circ = 307^\circ$ counter-clockwise from the positive $x$-axis.

        b.  Sketching the vector in the Cartesian plane, ![Vector (-5, -1) with angle theta between vector and positive x-axis](../../../assets/cemc/calculus-and-vectors/1e767996-solution2b.png) the magnitude of $\overrightarrow{OQ}$ is

            $$
            \begin{align*} \left \lvert \overrightarrow{OQ} \right \rvert &= \sqrt{(-1)^2 + (-5)^2} \\ &= \sqrt{26} \end{align*}
            $$

            To find the angle the vector makes with the positive $x$-axis, we first find the (acute) angle $\theta$ that it makes with the negative $x$-axis, as shown in the diagram.

            $$
            \begin{align*} \tan{(\theta)} &= \frac{-1}{-5} \\ &= \frac{1}{5} \\ \theta &\approx 11^\circ \end{align*}
            $$

            Since the vector is in the third quadrant, this corresponds to a direction of $180^\circ - 11^\circ = 169^\circ$ counter-clockwise from the positive $x$-axis, or a direction of $180^\circ + 11^\circ = 191^\circ$ counter-clockwise from the positive $x$-axis.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  From the diagram, the $x$-coordinate of the vector is $-4$, the $y$-coordinate is $3$, and the $z$-coordinate is $2$. This corresponds to the unit vector notation

            $$
            -4\hat{i} + 3\hat{j} + 2\hat{k}
            $$

        b.  From the diagram, the $x$-coordinate of the vector is $5$, the $y$-coordinate is $-4$, and the $z$-coordinate is $3$. This corresponds to the unit vector notation

            $$
            5\hat{i} - 4\hat{j} + 3\hat{k}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The coordinates of $\vec{v}$ are $(x, y, z) = (2, -1, 3)$. The magnitude is

            $$
            \begin{align*} \left \lvert \vec{v} \right \rvert &= \sqrt{x^2 + y^2 + z^2} \\ &= \sqrt{2^2 + (-1)^2 + 3^2} \\ &= \sqrt{14} \end{align*}
            $$

            so the direction angles are

            $$
            \begin{align*} \alpha &= \cos^{-1}\left( \dfrac{x}{\left \lvert \vec{v} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{2}{\sqrt{14}} \right) \\ &= 57.7^\circ \end{align*}
            $$

            $$
            \begin{align*} \beta &= \cos^{-1}\left( \dfrac{y}{\left \lvert \vec{v} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{-1}{\sqrt{14}} \right) \\ &= 105.5^\circ \end{align*}
            $$

            $$
            \begin{align*} \gamma &= \cos^{-1}\left( \dfrac{z}{\left \lvert \vec{v} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{3}{\sqrt{14}} \right) \\ &= 36.7^\circ \end{align*}
            $$

        b.  The magnitude of $\overrightarrow{OA}$ is

            $$
            \begin{align*} \left \lvert \overrightarrow{OA} \right \rvert &= \sqrt{(-1)^2 + 4^2 + (-5)^2} \\ &= \sqrt{42} \end{align*}
            $$

            so the direction angles are

            $$
            \begin{align*} \alpha &= \cos^{-1}\left( \dfrac{x}{\left \lvert \overrightarrow{OA} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{-1}{\sqrt{42}} \right) \\ &= 98.9^\circ \end{align*}
            $$

            $$
            \begin{align*} \beta &= \cos^{-1}\left( \dfrac{y}{\left \lvert \overrightarrow{OA} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{4}{\sqrt{42}} \right) \\ &= 51.9^\circ \end{align*}
            $$

            $$
            \begin{align*} \gamma &= \cos^{-1}\left( \dfrac{z}{\left \lvert \overrightarrow{OA} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{-5}{\sqrt{42}} \right) \\ &= 140.5^\circ \end{align*}
            $$

        c.  The coordinates of $\vec{u}$ are $(x, y, z) = (5, 0, -12)$. The magnitude is

            $$
            \begin{align*} \left \lvert \vec{u} \right \rvert &= \sqrt{x^2 + y^2 + z^2} \\ &= \sqrt{5^2 + 0^2 + (-12)^2} \\ &= 13 \end{align*}
            $$

            so the direction angles are

            $$
            \begin{align*} \alpha &= \cos^{-1}\left( \dfrac{x}{\left \lvert \vec{u} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{5}{13} \right) \\ &= 67.4^\circ \end{align*}
            $$

            $$
            \begin{align*} \beta &= \cos^{-1}\left( \dfrac{y}{\left \lvert \vec{u} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{0}{13} \right) \\ &= 90^\circ \end{align*}
            $$

            $$
            \begin{align*} \gamma &= \cos^{-1}\left( \dfrac{z}{\left \lvert \vec{u} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{-12}{13} \right) \\ &= 157.4^\circ \end{align*}
            $$

        d.  The magnitude of $\overrightarrow{OB}$ is

            $$
            \begin{align*} \left \lvert \overrightarrow{OB} \right \rvert &= \sqrt{0^2 + 3^2 + (-4)^2} \\ &= 5 \end{align*}
            $$

            so the direction angles are

            $$
            \begin{align*} \alpha &= \cos^{-1}\left( \dfrac{x}{\left \lvert \overrightarrow{OB} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{0}{5} \right) \\ &= 90^\circ \end{align*}
            $$

            $$
            \begin{align*} \beta &= \cos^{-1}\left( \dfrac{y}{\left \lvert \overrightarrow{OB} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{3}{5} \right) \\ &= 53.1^\circ \end{align*}
            $$

            $$
            \begin{align*} \gamma &= \cos^{-1}\left( \dfrac{z}{\left \lvert \overrightarrow{OB} \right \rvert} \right) \\ &= \cos^{-1}\left( \dfrac{-4}{5} \right) \\ &= 143.1^\circ \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  Using the formulas for direction angles,

        $$
        \begin{align*} \alpha &= \cos^{-1}\left( \dfrac{x}{\left \lvert \vec{v} \right \rvert} \right) \\ 41.8^\circ &= \cos^{-1}\left( \dfrac{x}{3\sqrt{5}} \right) \\ \cos{(41.8)} &= \dfrac{x}{3\sqrt{5}} \\ x &= 3\sqrt{5}\cos{(41.8)} \\ &\approx 5 ~ \text{(rounded)} \end{align*}
        $$

        $$
        \begin{align*} \beta &= \cos^{-1}\left( \dfrac{y}{\left \lvert \vec{v} \right \rvert} \right) \\ 107.3^\circ &= \cos^{-1}\left( \dfrac{y}{3\sqrt{5}} \right) \\ \cos{(107.3)} &= \dfrac{y}{3\sqrt{5}} \\ y &= 3\sqrt{5}\cos{(107.3)} \\ &\approx -2 ~ \text{(rounded)} \end{align*}
        $$

        $$
        \begin{align*} \gamma &= \cos^{-1}\left( \dfrac{x}{\left \lvert \vec{v} \right \rvert} \right) \\ 126.6^\circ &= \cos^{-1}\left( \dfrac{z}{3\sqrt{5}} \right) \\ \cos{(126.6)} &= \dfrac{z}{3\sqrt{5}} \\ x &= 3\sqrt{5}\cos{(126.6)} \\ &\approx -4 ~ \text{(rounded)} \end{align*}
        $$

        Therefore, $\vec{v} = 5\hat{i} - 2\hat{j} - 4\hat{k}$.

    9.  There is no solution provided for this question.

    10. If the direction angles of a vector $\vec{v} = (x, y, z)$ are all equal, then the components of the vector must also be equal. That is,

        $$
        \begin{array}{c} \alpha = \beta = \gamma, 0 \leq \alpha, \beta, \gamma \leq 180^\circ \\ \\ \Leftrightarrow \\ \\ \cos^{-1}{\left( \dfrac{x}{\left \lvert \vec{v} \right \rvert} \right)} = \cos^{-1}{\left( \dfrac{y}{\left \lvert \vec{v} \right \rvert} \right)} = \cos^{-1}{\left( \dfrac{z}{\left \lvert \vec{v} \right \rvert} \right)} \\ \\ \Leftrightarrow \\ \\ x = y = z \\ \\ \end{array}
        $$

        Let $a = x = y = z$. Then

        $$
        \begin{align*} \left \lvert \vec{v} \right \rvert &= \sqrt{a^2 + a^2 + a^2} \\ &= \left\lvert a \right\rvert \sqrt{3} \end{align*}
        $$

        If $a \gt 0$, then $a = \left\lvert a \right\rvert$ and the direction angles will be acute, with a measure of

        $$
        \alpha = \beta = \gamma = \cos^{-1}\left( \dfrac{x}{\left \lvert \vec{v} \right \rvert} \right) = \cos^{-1}\left( \dfrac{a}{\left\lvert a \right\rvert \sqrt{3}} \right) = \cos^{-1}\left( \dfrac{\left\lvert a \right\rvert}{\left\lvert a \right\rvert \sqrt{3}} \right) = \cos^{-1}\left( \dfrac{1}{\sqrt{3}} \right) \approx 54.7^\circ
        $$

        If $a \lt 0$, then $a = -\left\lvert a \right\rvert$ and the direction angles will be obtuse, with a measure of

        $$
        \alpha = \beta = \gamma = \cos^{-1}\left( \dfrac{x}{\left \lvert \vec{v} \right \rvert} \right) = \cos^{-1}\left( \dfrac{a}{\left\lvert a \right\rvert \sqrt{3}} \right) = \cos^{-1}\left( \dfrac{-\left\lvert a \right\rvert}{\left\lvert a \right\rvert \sqrt{3}} \right) = \cos^{-1}\left( \dfrac{-1}{\sqrt{3}} \right) \approx 125.3^\circ
        $$

        There is also the trivial case where $a = 0$, in which case the vector is the zero vector and makes an angle of $90^\circ$ with each positive coordinate axis.
