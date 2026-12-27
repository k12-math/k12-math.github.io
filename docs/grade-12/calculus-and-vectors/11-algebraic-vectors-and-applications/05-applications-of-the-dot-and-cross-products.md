---
title: "Applications of the Dot and Cross Products"
source: "https://courseware.cemc.uwaterloo.ca/11/29/assignments/55"
course: "Calculus and Vectors"
---

# Applications of the Dot and Cross Products

## Lesson Part 1

### In This Module

While the dot product and cross product may seem to be simply abstract mathematical concepts, they have a wide range of interesting geometrical applications, which have been very useful in fields such as physics.

### Projections

Given two vectors, $\vec{u}$ and $\vec{v}$, placed tail to tail with angle $\theta$ between them, drop a perpendicular from the tip of $\vec{u}$ to the line containing $\vec{v}$.

![Point B where the perpendicular touches vector v.](../../../assets/cemc/calculus-and-vectors/59f14329-proj_3.png)

The vector lying along the line containing $\vec{v}$, which has magnitude equal to the component of $\vec{u}$ in the direction of $\vec{v}$ (i.e., $AB$ in our diagram), is called the vector projection of $\vec{u}$ onto $\vec{v}$.

You may hear this projection vector referred to as a shadow. Why so? Well if you think of placing a sun directly above point $B$ then the shadow that the vector $\vec{u}$ throws on to vector $\vec{v}$ is the projection of $\vec{u}$ onto $\vec{v}$.

To find the magnitude of this new vector, ${\textbf{proj }} (\vec{u}\text{ onto }\vec{v})$, we can use simple trigonometric ratios. We have here in our diagram that $\cos(\theta)$ is adjacent over hypotenuse. And the adjacent is the magnitude of projection of $\vec{u}$ onto $\vec{v}$. The hypotenuse is vector $\vec{u}$, so it's the magnitude of vector $\vec{u}$ that we want.

$$
\lvert \cos(\theta) \rvert = \dfrac{\left \lvert {\textbf{proj }} (\vec{u} \text{ onto } \vec{v}) \right \rvert}{\lvert \vec{u}\rvert}
$$

Notice here that I've placed absolute value bars around $\cos(\theta)$. The reason we do this is because clearly the ratio on the right of this equation is a ratio of two positive values, so therefore $\cos(\theta)$ has to be positive. But we know the theta representing the angle between the two vectors could be between $90^{\circ}$ and $180^{\circ}$ also which would make $\cos(\theta)$ negative in that interval. We solve this equation for the magnitude of the projection, and we get magnitude $\vec{u}$ times the magnitude of $\cos(\theta)$.

$$
\left \lvert {\textbf{proj }} (\vec{u} \text{ onto } \vec{v} ) \right \rvert = \lvert \vec{u}\rvert \lvert \cos (\theta)\rvert
$$

We multiply both top and bottom of that equation by the magnitude of vector $\vec{v}$.

$$
\lvert \vec{u}\rvert \lvert \cos (\theta)\rvert = \dfrac{\lvert \vec{u}\rvert \lvert \vec{v}\rvert \lvert \cos(\theta)\rvert}{\lvert \vec{v}\rvert}
$$

$$
\dfrac{\lvert \vec{u}\rvert \lvert \vec{v}\rvert \lvert \cos(\theta)\rvert}{\lvert \vec{v}\rvert} = \dfrac{\left \lvert \lvert \vec{u} \rvert \lvert \vec{v}\rvert \cos(\theta)\right \rvert}{\lvert \vec{v}\rvert}
$$

The reason that we do that is because now our numerator is the magnitude of $\vec{u} \cdot \vec{v}$.

$$
\dfrac{\left \lvert \lvert \vec{u} \rvert \lvert \vec{v}\rvert \cos(\theta)\right \rvert}{\lvert \vec{v}\rvert} = \dfrac{\left \lvert \vec{u}\cdot\vec{v}\right \rvert}{\lvert \vec{v}\rvert}
$$

**Note:** If $90^\circ \lt \theta \lt 180^\circ$, then $\cos(\theta) \lt 0$. Which means that the projection of vector $\vec{u}$ onto $\vec{v}$ goes in the opposite direction of vector $\vec{v}$.

![Showing the projection when theta is greater than 90 degrees.](../../../assets/cemc/calculus-and-vectors/e100bdf7-proj2.png)

In this case, the projection vector would have direction opposite to $\vec{v}$.

We need magnitude (absolute value bars) around $\cos(\theta)$ in the derivation to ensure that the **magnitude** of the vector is positive when $90^\circ \lt \theta \lt 180^\circ$.

$$
\left \lvert {\textbf{proj }} (\vec{u}\text{ onto }\vec{v}) \right \rvert = \dfrac{\left \lvert \vec{u}\cdot\vec{v}\right\rvert}{\lvert \vec{v}\rvert}
$$

![Showing the projection when theta is less than 90 degrees.](../../../assets/cemc/calculus-and-vectors/59f14329-proj_3.png)

Thus the vector projection of $\vec{u}$ onto $\vec{v}$ is a vector with magnitude $\dfrac{\left \lvert \vec{u}\cdot\vec{v}\right\rvert}{\lvert \vec{v}\rvert}$ and direction along the line containing $\vec{v}$. So the obvious question at this point is, OK that's the magnitude of that vector, but what is the vector? We haven't talked about what the actual vector is itself.

Well, if we take $\hat{v}$, so recall $\hat{v}$ is the unit vector in the direction of $\vec{v}$, and we scale that vector, that unit vector, by the signed magnitude that we just looked at, that is the magnitude of the projection vector, dropping the absolute value bars on $\vec{u} \cdot \vec{v}$.Again the reason we do this is because we want to allow for the possibility that this vector be in the opposite direction of vector $\vec{v}$, that is negative. Then we get the actual projection vector of $\vec{u}$ onto $\vec{v}$.

$$
\therefore {\textbf{proj }} (\vec{u}\text{ onto }\vec{v}) = \left ( \dfrac{\vec{u}\cdot\vec{v}}{\lvert \vec{v}\rvert }\right ) \hat{v}
$$

But recall our formula for $\hat{v}$, $\hat{v}$ is vector $\vec{v}$ divided by its magnitude.

$$
\left ( \dfrac{\vec{u}\cdot\vec{v}}{\lvert \vec{v}\rvert }\right ) \hat{v} = \left ( \dfrac{\vec{u}\cdot\vec{v}}{\lvert \vec{v}\rvert}\right ) \dfrac{\vec{v}}{\lvert \vec{v}\rvert }
$$

We put that all together, we multiply here and the denominator becomes the magnitude of $\vec{v}$ squared.

$$
\left ( \dfrac{\vec{u}\cdot\vec{v}}{\lvert \vec{v}\rvert}\right ) \dfrac{\vec{v}}{\lvert \vec{v}\rvert } = \dfrac{(\vec{u}\cdot\vec{v})\vec{v}}{\vert \vec{v}\rvert^2}
$$

At this point, it is worth defining the scalar projection of $\vec{u}$ onto $\vec{v}$ as the signed (positive or negative) magnitude of the vector projection of $\vec{u}$ onto $\vec{v}$.

Then as we previously observed, the scalar projection of $\vec{u}$ onto $\vec{v}$ is equal to $\lvert \vec{u}\rvert \cos(\theta) = \dfrac{\vec{u}\cdot\vec{v}}{\lvert \vec{v}\rvert}$.

### Check Your Understanding A

#### Question

Which of the following is the projection of $\vec{u}=(3,-1)$ onto $\vec{v}=(-2,4)$?

<!-- -->

a.  $\left(-\dfrac{4}{5},\dfrac{8}{5}\right)$
b.  $(1,-2)$
c.  $(-2,1)$
d.  $(4,-8)$

??? success "Answer"

    b\. $(1,-2)$

    **Feedback**

    Recall that the vector projection of $\vec{u}$ onto $\vec{v}$ is the vector:

    $\dfrac{(\vec{u}\cdot\vec{v})\vec{v}}{\left|\vec{v}\right|^{2}}$

    We see that

    $\vec{u}\cdot\vec{v}=(3)(-2)+(-1)(4)=-10$

    and

    $\left|\vec{v}\right|^{2}=(-2)^{2}+(4)^{2}=20$

    So $\vec{u}$ projected onto $\vec{v}$ is

    $\dfrac{-10}{20}(-2,4)=(1,-2)$

## Lesson Part 2

### Summary

The applications of vector projections are many and varied. They exist in areas such as engineering, quantum mechanics, digital video and audio recording, computer animation, and statistics to name only a few. In fact, there's an entire branch of geometry, called projective geometry. Which as you might guess, probably has projections in it.

To summarize here, the vector projection of $\vec{u}$ onto $\vec{v}$ is

$$
{\textbf{proj }} (\vec{u}\text{ onto }\vec{v}) = \dfrac{(\vec{u}\cdot\vec{v})\vec{v}}{\lvert \vec{v}\rvert^2}
$$

The vector projection of $\vec{u}$ onto $\vec{v}$ is a vector. That's the way we write it or the way it can be written anyway. That's a notation we'll use in this module and throughout this unit.

The magnitude of the vector projection of $\vec{u}$ onto $\vec{v}$ is

$$
\dfrac{\left \lvert \vec{u}\cdot\vec{v}\right \rvert}{\lvert \vec{v}\rvert}
$$

### Examples

#### Example 1

Calculate the projection of $\vec{u}=(1,-2,3)$ onto $\vec{v}=(3,0,4)$ and determine its magnitude.

??? success "Solution"

    Vector:

    Using the formulas that were provided in the summary, the projection of $\vec{u}$ onto $\vec{v}$ is

    $$
    {\textbf{proj }} (\vec{u}\text{ onto }\vec{v}) = \dfrac{(\vec{u}\cdot\vec{v})\vec{v}}{\lvert \vec{v}\rvert^2}
    $$

    The dot product of $\vec{u}$ and $\vec{v}$ is $15$, and $\left|\vec{v}\right|^{2}$ is $3^2 + 0^2 + 4^2$, that's $25$.

    $$
    \dfrac{(\vec{u}\cdot\vec{v})\vec{v}}{\lvert \vec{v}\rvert^2} = \dfrac{(15)(3,0,4)}{25}
    $$

    My scalar is $\dfrac{15}{25}$. That's what I'm going to multiply vector $\vec{v}$ by. So $\dfrac{15}{25}$ of $(3,0,4)$ gives us

    $$
    \dfrac{(15)(3,0,4)}{25} = \left ( \dfrac{9}{5},0,\dfrac{12}{5}\right )
    $$

    Magnitude:

    We're also asked to calculate the magnitude of this vector. Well, we could go back to our summary and use the formula, the magnitude of the dot product divided by the magnitude of $\vec{v}$.

    $\begin{aligned} \left \lvert {\textbf{proj }} (\vec{u}\text{ onto }\vec{v}) \right \rvert = \dfrac{\left \lvert \vec{u}\cdot\vec{v}\right \rvert}{\lvert \vec{v}\rvert} = \dfrac{15}{5}=3\end{aligned}$

    Or alternatively, since we first calculated the projection vector, we can just calculate its magnitude.

    $\begin{aligned} \left \lvert {\textbf{proj }} (\vec{u}\text{ onto }\vec{v}) \right \rvert = \left \lvert \left ( \dfrac{9}{5},0,\dfrac{12}{5} \right ) \right \rvert = \sqrt{\left ( \dfrac{9}{5}\right )^2 +(0)^2+\left ( \dfrac{12}{5}\right )^2} = \sqrt{\dfrac{225}{25}} = \sqrt{9}=3\end{aligned}$

    Wow\. That's a lot on projections. I hope that projections are useful, because that was a lot of work there. Well, maybe they'll come up again later in this module. But for now, it's time to look at the area of a parallelogram. We're going to go back to grade school.

### Check Your Understanding B

#### Question

Find the projection of $\vec{PQ}$ onto the $z$-axis where $P$ is the point $(−4,−6,4)$ and $Q$ is the point $(-2,-6,2)$.

??? success "Answer"

    $(0,0,-2)$

    **Feedback**

    First determine the given vector:

    $\vec{PQ}=(-2-(-4),-6-(-6),2-(4))=(2,0,-2)$

    To determine the projection of $\vec{PQ}$ onto the $z$-axis, we first represent the $z$-axis with the unit vector $\vec{v}=(0,0,1)$. (Actually any vector that lies on the $z$-axis will do, this is just the simplest one.)

    Then

    $\left|\vec{v}\right|^{2}=1$, $\vec{PQ}\cdot\vec{v}=-2$

    and

    $\dfrac{\vec{PQ}\cdot\vec{v}}{\left|v\right|^{2}}\vec{v}=-2(0,0,1)=(0,0,-2)$

## Lesson Part 3

### Area of a Parallelogram

So you recall last module, we looked at the cross product. And in particular, we also looked at the magnitude of the cross product. So the magnitude of $\vec{u} \times \vec{v}$ was equal to the magnitude of $\vec{u}$ times the magnitude of $\vec{v}$ times $\sin(\theta)$, where $\theta$ is the angle between the two vectors. The magnitude of the cross product possesses a surprising connection with geometry.

It is equal to the area of the completed parallelogram formed by two vectors, $\vec{u}$ and $\vec{v}$.

![h is the perpendicular height from the vector v to the tip of vector u.](../../../assets/cemc/calculus-and-vectors/ba44d31e-area_3.png)

Recall:

Area of a parallelogram $=$ base $\times$ perpendicular height

From the diagram, the length of the base is $\lvert {\color{NavyBlue}\vec{v}}\rvert$ and since we have a right triangle, then $\sin(\theta) = \dfrac{\text{opposite}}{\text{hypotenuse}} = \dfrac{h}{\lvert {\color{BrickRed}\vec{u}}\rvert}$, and so $h=\lvert {\color{BrickRed}\vec{u}}\rvert \sin(\theta)$.

Substituting these back into our formula for the area of a parallelogram gives

$$
A=\lvert {\color{NavyBlue}\vec{v}}\rvert\lvert {\color{BrickRed}\vec{u}}\rvert \sin(\theta) = \left \lvert {\color{BrickRed}\vec{u}}\times{\color{NavyBlue}\vec{v}}\right\rvert
$$

The area of a parallelogram is

$\begin{aligned}A=\left \lvert {\color{BrickRed}\vec{u}}\times {\color{NavyBlue}\vec{v}}\right \rvert\end{aligned}$

where ${\color{BrickRed}\vec{u}}$ and ${\color{NavyBlue}\vec{v}}$ are adjacent sides of a parallelogram.

### Examples

#### Example 2

Find the area of a triangle with vertices $A~(-3,1,4), B~(6,2,0)$, and $C~(3,-1,1)$.

??? success "Solution"

    Well, the first thing we recognize is that this triangle is in our $3$ space. I don't know that we've ever calculated the area of a triangle in $3$ space before. This could be hard. Draw the diagram and label the vertices.

    ![](../../../assets/cemc/calculus-and-vectors/44fb3278-ex2_3.png)

    Next, we determine the vectors $\overrightarrow{AC}$ and $\overrightarrow{AB}$ between the vertices, and then apply the formula for the area of the parallelogram.

    Why is it that we can do that? Well, if I draw a side opposite vector $\overrightarrow{AB}$ and another side opposite vector $\overrightarrow{AC}$, then I complete my parallelogram. And since the diagonal of this parallelogram bisects the area, then since a diagonal of a parallelogram bisects its area, the area of $\triangle ABC$ is one half the area of parallelogram $ABDC$.

    We have a formula for the area of the parallelogram. We know that it's the magnitude of the cross product of these two vectors given the adjacent sides. So in this case, we need to calculate vectors $\overrightarrow{AC}$ and $\overrightarrow{AB}$. Well, we can do that fairly easily. Vector $\overrightarrow{AC}$ is tip minus tail and vector $\overrightarrow{AB}$, again, tip minus tail.

    ${\color{BrickRed}\overrightarrow{AC}}=(6,-2,-3)$ and ${\color{NavyBlue}\overrightarrow{AB}}=(9,1,-4)$.

    Recall that we can use our array and write out the two vectors twice, stack them in the array. Determining the cross product:

    $$
    {\color{BrickRed}\overrightarrow{AC}} \times {\color{NavyBlue}\overrightarrow{AB}} = (11,-3,24)
    $$

    Now, what should we do at this point? I know you're thinking. We should go and calculate the magnitude of this vector. That's wrong. Whenever you calculate a cross product, take one quick second and dot it with at least one of the two vectors which produced it to make sure that you calculated the cross product correctly.

    $\begin{aligned}(6,-2,-3) \cdot (11,-3,24) &= 66+6-72 = 0 \\ (9,1,-4) \cdot (11,-3,24) &= 99-3-96 = 0\end{aligned}$

    Good\. Wow, I did it right. Excellent. Now, I can go ahead and use the area formula for this triangle, which is $\dfrac{1}{2}$ of the magnitude of the cross product.

    $$
    \text{Area}_{\triangle ABC} = \dfrac{1}{2}\left \lvert {\color{BrickRed}\overrightarrow{AC}}\times{\color{NavyBlue}\overrightarrow{AB}}\right \rvert = \dfrac{1}{2} \sqrt{(11)^2+(-3)^2+(24)^2}=\dfrac{1}{2}\sqrt{121+9+576}= \dfrac{1}{2} \sqrt{706}
    $$

## Lesson Part 4

### Triple Scalar Product

Another interesting connection between algebraic operations on vectors and geometry is the triple scalar product of three vectors, $\vec{a}, \vec{b}$, and $\vec{c}$, which is defined as

$$
\vec{c}\cdot \left ( \vec{a}\times \vec{b}\right )
$$

We've seen this before. We're going to have another look at it.

So first thing we notice is that this is a scalar quantity. Since $\vec{a} \times \vec{b}$ produces a vector and now we're going to dot that vector with $\vec{c}$, dot product produces a scalar.

In addition to other applications, the triple scalar product is often used to determine if three vectors are coplanar (lie in the same plane).

How so?

Consider that any two vectors, $\vec{a}$ and $\vec{b}$, are coplanar.

Assume that these two vectors, $\vec{a}$ and $\vec{b}$, are not collinear.

![](../../../assets/cemc/calculus-and-vectors/2b2210cc-tsp_2.png)

Therefore, their cross product, $\vec{a}\times\vec{b}$, is a vector orthogonal to the plane in which $\vec{a}$ and $\vec{b}$ lie.

![](../../../assets/cemc/calculus-and-vectors/e318630c-tsp_5.png)

So, what does that mean? if $\vec{c}\cdot \left ( \vec{a}\times\vec{b}\right ) =0$, then $\vec{c}$ is orthogonal to $\vec{a}\times\vec{b}$, and so $\vec{c}$ must lie in the same plane as $\vec{a}$ and $\vec{b}$. That is vectors $\vec{a}$, $\vec{b}$, and $\vec{c}$ would be coplanar, lie in the same plane.

![](../../../assets/cemc/calculus-and-vectors/7b48b551-tsp_7.png)

Similarly, if $\vec{c}\cdot \left (\vec{a}\times \vec{b} \right )\neq 0$, that is $\alpha \neq 0$, then $\vec{c}$ is not orthogonal to $\vec{a}\times\vec{b}$, and so $\vec{a}, \vec{b}$, and $\vec{c}$ are not coplanar.

![](../../../assets/cemc/calculus-and-vectors/6da4d4cd-tsp_10.png)

So this is a very, very useful result to be able to determine whether three vectors are coplanar or not. Why is this important? Well, in further studies, perhaps in a course called Linear Algebra, you will learn that when we have these three vectors and their triple scalar product is not equal to $0$, that is, they are not coplanar, then the three vectors are what we call linearly independent. And as such, they form a basis for $3$ space. For our $3$. That means that we can express any vector in $3$ space as a linear combination of these three vectors, $\vec{a}$, $\vec{b}$, and $\vec{c}$. This is extremely important, but it's beyond the scope of this module.

## Lesson Part 5

### Volume of a Parallelepiped

A parallelepiped is a box-like solid, where the opposite faces are parallel and congruent parallelograms.

Let $\vec{a}, \vec{b}$, and $\vec{c}$ be three vectors whose tails meet at one vertex of the parallelepiped.

The absolute value of the triple scalar product of these three vectors gives the volume of the parallelepiped. Really? Let's have a look at why that's true.

![The base of the parallelepiped is determined by the vectors a and b.](../../../assets/cemc/calculus-and-vectors/ca8254d5-box_1.png)

First of all, we look at the diagram here. The diagram has a $\vec{a} \times \vec{b}$ in it. $\vec{a} \times \vec{b}$ is a vector orthogonal to both $\vec{a}$ and $\vec{b}$. Look at its direction. Maybe you could try the right hand rule here. See if we've drawn it in the correct direction. That would be a good exercise.

From the diagram, we see that the volume of this shape, parallelepiped, is equal to $(\text{Area of base}) \times h$. So we have to determine what the area of the base is and what the perpendicular height is, we call that $h$.

![Height is shown by a line perpendicular to the base, going from the base to the tip of the vector c. a cross b gives a vector perpendicular to the base as well.](../../../assets/cemc/calculus-and-vectors/7b9cfaf4-box_3.png)

Then we can substitute these into our formula and determine hopefully that this is indeed the magnitude of the triple scalar product as was claimed.

Well, the area of the base is a parallelogram determined by vectors $\vec{a}$ and $\vec{b}$. Well, that's something we just looked at I think.

$$
\text{Area of base} = \left \lvert \vec{a}\times \vec{b}\right \rvert
$$

That part was easy. What about this height $h$. This a little bit more challenging. Well, consider taking the projection of the third vector which is $\vec{c}$ onto $\vec{a} \times \vec{b}$. As shown in the diagram, we can see that this projection of $\vec{c}$ onto $\vec{a} \times \vec{b}$ is $h$. Or at least, its magnitude is equal to the length of $\vec{h}$.

![](../../../assets/cemc/calculus-and-vectors/4a53128e-box_4.png)

Well, we know how to find the magnitude of a projection vector. So the magnitude of the projection of $\vec{c}$ onto $\vec{a} \times \vec{b}$ is the magnitude of $\vec{c}$ dotted with $\vec{a} \times \vec{b}$ divided by the magnitude of $\vec{a} \times \vec{b}$. Putting that together we get that the height is

$$
\begin{align*}h &= \left \lvert {\textbf{proj }} (\vec{c} \text{ onto } (\vec{a}\times \vec{b}))\right \rvert\\ &= \dfrac{\left \lvert \vec{c}\cdot (\vec{a}\times \vec{b})\right \rvert}{\left \lvert \vec{a}\times \vec{b}\right \rvert}\end{align*}
$$

Well, we put these two facts together, volume is the area of the base times the height. The magnitudes of $\vec{a} \times \vec{b}$ divide out, and we're left with just the magnitude of the triple scalar product. Nice.

$$
\begin{align*}\therefore \text{ Volume} &= \left \lvert \vec{a}\times \vec{b} \right \rvert \left ( \dfrac{\left \lvert \vec{c}\cdot (\vec{a}\times\vec{b})\right \rvert}{\left \lvert \vec{a}\times \vec{b}\right \rvert} \right )\\ & = \left \lvert \vec{c}\cdot (\vec{a}\times\vec{b})\right \rvert\end{align*}
$$

So, the next time somebody stops you on the street and asks you to calculate the volume of the parallelepiped, you hopefully will recall this little example that we did here. It could happen. One thing I'll add for you to think about is, is the order of these three vectors that I have them listed in here, is this important?

**Question:** Is $\left \lvert \vec{c}\cdot (\vec{a}\times\vec{b})\right\rvert$ equivalent to $\left \lvert \vec{a}\cdot (\vec{b}\times\vec{c})\right\rvert$?

I'll leave that for you to mull over.

## Lesson Part 6

### Work

Finally, we'll finish with a look at work. And here I thought that's all we've been doing all along. Work is an important concept in physics. Work is said to have been done when a force acts on an object to displace it in the direction of the force.

Mathematically, work is defined to be the scalar quantity equal to the component of the force that acts in the direction of the displacement multiplied by the magnitude of that displacement.

The first part of that sounds awfully familiar. The component of the force that acts in the direction of the displacement. I think we just had a look at that. I think that involves a projection of force onto the displacement vector.

Let's say we have a box, and someone is going to pull this box with force $\vec{f}$ and the box is going to travel in the direction of the displacement vector $\vec{d}$. Let the angle between the two vectors be $\theta$.

![f is a vector pointing towards the northeast. d is a horizontal vector points east.](../../../assets/cemc/calculus-and-vectors/3f828962-work_4.png)

To summarize

<!-- -->

-   $\vec{f}$ is the force acting on the object.
-   $\vec{d}$ is the displacement of the object.
-   $\theta$ is the angle between $\vec{f}$ and $\vec{d}$.

Work is equal to the component of force, $\vec{f}$, that acts in the direction of $\vec{d}$ times the magnitude of vector $\vec{d}$.

![](../../../assets/cemc/calculus-and-vectors/37a82c96-work_5.png)

So looking at the picture again, we have that

$$
\begin{align*}\text{Work} &= \left \lvert {\textbf{proj }} (\vec{f} \text{ onto } \vec{d}) \right \rvert \lvert \vec{d}\rvert\\ &= \lvert \vec{f} \rvert \cos (\theta) \lvert \vec{d}\rvert, \quad \text{ for } 0^\circ \leq \theta \leq 90^\circ\\ &= \lvert \vec{f}\rvert \lvert\vec{d}\rvert \cos(\theta)\\ &= \vec{f}\cdot \vec{d}\end{align*}
$$

That formula should look familiar. Note that the final definition of work is the dot product, $\vec{f}\cdot\vec{d}$, of the force and displacement vectors, and **not** the magnitude.

This allows for the possibility that work may be a negative quantity. Note that this happens when $\vec{d}$ and the ${\textbf{proj }} \left ( \vec{f} \text{ onto } \vec{d} \right )$ are in opposite directions.

The units of measurement for work are defined to be newton-metres (Nm) or joules (J), where $1$ Nm $=1$ J, so long as displacement is measured in metres and force in newtons.

### Examples

#### Example 3

A wagon is pulled a distance of $200$ m by a $160$ N force applied at an angle of $20^\circ$ to the road. Calculate the work done by the force.

??? success "Solution"

    ![Two vectors f and d with an angle theta of 20 degrees between them. Vector d is horizontal.](../../../assets/cemc/calculus-and-vectors/b685a586-ex4.png)

    Well, we can't use the $\vec{f} \cdot \vec{d}$ definition here, since we're not given algebraic vectors for the force and the displacement. But we can use the equivalent magnitude of $\vec{f}$ times the magnitude of $\vec{d}$ times $\cos(\theta)$.

    $$
    \begin{align*}W &= \lvert \vec{f}\rvert \lvert \vec{d}\rvert \cos (\theta)\\ &= (160)(200)\cos(20^\circ)\\ &\approx 30~070 \text{ J}\end{align*}
    $$

#### Example 4

Find the amount of work done by a $5$ N force in moving an object from $A~(-2,1)$ to $B~(7,8)$, where the force is applied at a $30^\circ$ angle to $AB$ at $A$. Assume the distance moved is in metres.

??? success "Solution"

    This question sounds a little bit contrived, but we'll see if we can make this work. First, we determine the direction vector. So vector $\overrightarrow{AB}$, the direction vector, is tip minus tail, we get

    $$
    \overrightarrow{AB}=(9,7)
    $$

    Therefore,

    $$
    \begin{align*}W &= \lvert \vec{f}\rvert \lvert \vec{d}\rvert \cos (\theta)\\ &= (5)\left (\sqrt{9^2+7^2}\right )\cos (30^\circ)\\ &= (5)(\sqrt{130})\left ( \dfrac{\sqrt{3}}{2}\right )\\ &= \dfrac{5}{2}\sqrt{390} \text { J}\end{align*}
    $$

    Well, this concludes our units on algebraic vectors. In the next two units, we will extend our knowledge of vectors into the areas of lines and planes, including their intersections. Thanks for listening.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02 |

## Review

### Question 01

Which of the following is the projection of $\vec{u}=(3,-1)$ onto $\vec{v}=(-2,4)$?

<!-- -->

a.  $\left(-\dfrac{4}{5},\dfrac{8}{5}\right)$
b.  $(1,-2)$
c.  $(-2,1)$
d.  $(4,-8)$

??? success "Answer"

    b\. $(1,-2)$

    **Feedback**

    Recall that the vector projection of $\vec{u}$ onto $\vec{v}$ is the vector:

    $\dfrac{(\vec{u}\cdot\vec{v})\vec{v}}{\left|\vec{v}\right|^{2}}$

    We see that

    $\vec{u}\cdot\vec{v}=(3)(-2)+(-1)(4)=-10$

    and

    $\left|\vec{v}\right|^{2}=(-2)^{2}+(4)^{2}=20$

    So $\vec{u}$ projected onto $\vec{v}$ is

    $\dfrac{-10}{20}(-2,4)=(1,-2)$

### Question 02

Find the projection of $\vec{PQ}$ onto the $z$-axis where $P$ is the point $(−4,−6,4)$ and $Q$ is the point $(-2,-6,2)$.

??? success "Answer"

    $(0,0,-2)$

    **Feedback**

    First determine the given vector:

    $\vec{PQ}=(-2-(-4),-6-(-6),2-(4))=(2,0,-2)$

    To determine the projection of $\vec{PQ}$ onto the $z$-axis, we first represent the $z$-axis with the unit vector $\vec{v}=(0,0,1)$. (Actually any vector that lies on the $z$-axis will do, this is just the simplest one.)

    Then

    $\left|\vec{v}\right|^{2}=1$, $\vec{PQ}\cdot\vec{v}=-2$

    and

    $\dfrac{\vec{PQ}\cdot\vec{v}}{\left|v\right|^{2}}\vec{v}=-2(0,0,1)=(0,0,-2)$

## Exercises

1.  Determine the vector projection of the vector $\vec{u} = (2, 3, -5)$ on:

    <!-- -->

    a.  the $x$-axis
    b.  the $y$-axis
    c.  the $z$-axis

2.  For each pair of vectors $\vec{u}$ and $\vec{v}$, find the vector projection of $\vec{u}$ on $\vec{v}$.

    <!-- -->

    a.  $\vec{u} = (-2, 1)$ and $\vec{v} = (3, 4)$
    b.  $\vec{u} = (1, 5)$ and $\vec{v} = (-5, 1)$
    c.  $\vec{u} = (-2, 1, -1)$ and $\vec{v} = (2, 1, 3)$
    d.  $\vec{u} = (-2, 1, -1)$ and $\vec{v} = (4, -2, 2)$

3.  For each pair of vectors $\vec{u}$ and $\vec{v}$ in Question 2, find the scalar projection of $\vec{u}$ on $\vec{v}$.

4.  <!-- -->

    a.  If vectors $\vec{u}$ and $\vec{v}$ are parallel, what is the scalar projection of $\vec{u}$ onto $\vec{v}$? Prove your assertion.
    b.  If vectors $\vec{u}$ and $\vec{v}$ are perpendicular, what is the vector projection of $\vec{u}$ onto $\vec{v}$? Prove your assertion.

5.  Use the cross product to find the area of the triangle defined by the points $P~(2, -1, 3), Q~(4, 3, -1)$, and $R~(3, 4, -2)$.

6.  Use the cross product to find the volume of the parallelepiped defined by the vectors $\overrightarrow{OA} = (2, -1, 4), \overrightarrow{OB} = (1, 4, -3)$, and $\overrightarrow{OC} = (-1, 2, -3)$.

7.  In each case, calculate the work done by the force $\vec{F}$ acting through a displacement $\vec{d}$.

    <!-- -->

    a.  $\vec{F} = (2, -1), ~ \vec{d} = (3, 5)$
    b.  $\vec{F} = (3, 5, -2), ~ \vec{d} = (2, 4, -1)$
    c.  $\vec{F} = (2, 3, -1), ~ \vec{d} = (1, 1, 5)$
    d.  $\vec{F} = (2, -4, -2), ~ \vec{d} = (-1, 2, 1)$

8.  Find the work done when a force of $10 \text{ N}$ pulls a rope at an angle of $30^\circ$ with the water surface, if the boat at the end of the rope is pulled horizontally $5$ metres.

9.  <!-- -->

    a.  If the scalar projection of a vector $\vec{a}$ on $\vec{b}$ is equal to the scalar projection of vector $\vec{b}$ on $\vec{a}$, what can be said about the two vectors $\vec{a}$ and $\vec{b}$?
    b.  If the vector projection of a vector $\vec{a}$ on $\vec{b}$ is equal to the vector projection of vector $\vec{b}$ on $\vec{a}$, what can be said about the two vectors $\vec{a}$ and $\vec{b}$?

10. Find the work done when a force of $6 \text{ N}$, acting parallel to the vector $\vec{f} = (2, 1, 3)$, moves an object from $A~(1, 0, 6)$ to $B~(4, 3, 10)$.

11. Determine if the vectors $(1, 3, 2), (5, 0, -1)$, and $(-4, 3, 3)$ are coplanar.

??? success "Answers"

    1.  <!-- -->

        a.  $2\hat{i} = (2, 0, 0)$
        b.  $3\hat{j} = (0, 3, 0)$
        c.  $-5\hat{k} = (0, 0, -5)$

    2.  <!-- -->

        a.  $\left( -\frac{6}{25}, -\frac{8}{25} \right)$
        b.  $\vec{0}$
        c.  $\left( -\frac{6}{7}, -\frac{3}{7}, -\frac{9}{7} \right)$
        d.  $\left( -2, 1, -1 \right)$

    3.  <!-- -->

        a.  $-\frac{2}{5}$
        b.  $0$
        c.  $-\frac{6}{\sqrt{14}}$
        d.  $-\sqrt{6}$

    4.  <!-- -->

        a.  $\left\lvert \vec{u} \right\rvert$
        b.  $\vec{0}$

    5.  $3\sqrt{2} \text{ units}^2$

    6.  $6 \text { units}^3$

    7.  <!-- -->

        a.  $1$
        b.  $28$
        c.  $0$
        d.  $-12$

    8.  $43.3 \text{ J}$

    9.  <!-- -->

        a.  $\left \lvert \vec{a} \right \rvert = \left \lvert \vec{b} \right \rvert$ or $\vec{a} \perp \vec{b}$
        b.  $\vec{a} = \vec{b}$ or $\vec{a} \perp \vec{b}$

    10. $\frac{126}{\sqrt{14}} \text{ J}$

    11. The vectors are coplanar.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Using the formula for vector projection

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \text{proj}\left( \vec{u} \text{ onto } \vec{v} \right) &= \left( \dfrac{ \vec{u} \cdot \vec{v} }{\left\lvert \vec{v} \right\rvert^2} \right) \vec{v} \\ &= \left( \dfrac{ -2(3) + 1(4) }{\sqrt{3^2 + 4^2}^2} \right) (3, 4) \\ &= \left( \dfrac{ -6 + 4 }{25} \right) (3, 4) \\ &= \left( \frac{-2}{25} \right) (3, 4) \\ &= \left( -\frac{6}{25}, -\frac{8}{25} \right) \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \text{proj}\left( \vec{u} \text{ onto } \vec{v} \right) &= \left( \dfrac{ \vec{u} \cdot \vec{v} }{\left\lvert \vec{v} \right\rvert^2} \right) \vec{v} \\ &= \left( \dfrac{ 1(-5) + 5(1) }{\sqrt{(-5)^2 + 1^2}} \right) (-5, 1) \\ &= \left( \dfrac{ 0 }{26} \right) (-5, 1) \\ &= \left( 0, 0 \right) \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \text{proj}\left( \vec{u} \text{ onto } \vec{v} \right) &= \left( \dfrac{ \vec{u} \cdot \vec{v} }{\left\lvert \vec{v} \right\rvert^2} \right) \vec{v} \\ &= \left( \dfrac{ -2(2) + 1(1) + -1(3) }{\sqrt{2^2 + 1^2 + 3^2}^2} \right) (2, 1, 3) \\ &= \left( \dfrac{ -6 }{14} \right) (2, 1, 3) \\ &= \left( \frac{-3}{7} \right) (2, 1, 3) \\ &= \left( -\frac{6}{7}, -\frac{3}{7}, -\frac{9}{7} \right) \end{align*}
            $$

        d.  ​

            $$
            \begin{align*} \text{proj}\left( \vec{u} \text{ onto } \vec{v} \right) &= \left( \dfrac{ \vec{u} \cdot \vec{v} }{\left\lvert \vec{v} \right\rvert^2} \right) \vec{v} \\ &= \left( \dfrac{ -2(4) + 1(-2) + -1(2) }{\sqrt{4^2 + (-2)^2 + 2^2}^2} \right) (4, -2, 2) \\ &= \left( \dfrac{ -12 }{24} \right) (4, -2, 2) \\ &= \left( \dfrac{ -1 }{2} \right) (4, -2, 2) \\ &= \left( -2, 1, -1 \right) \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  When $\vec{u}$ and $\vec{v}$ are parallel, the angle $\theta$ between them will be $0^\circ$. Then the scalar projection of $\vec{u}$ onto $\vec{v}$ is

            $$
            \begin{align*} \left\lvert \vec{u} \right\rvert \cos{(\theta)} &= \left\lvert \vec{u} \right\rvert \cos{(0^\circ)} \\ &= \left\lvert \vec{u} \right\rvert \end{align*}
            $$

        b.  When $\vec{u}$ and $\vec{v}$ are perpendicular, the angle $\theta$ between them will be either $90^\circ$ or $270^\circ$, and in either case, $\vec{u} \cdot \vec{v} = \left\lvert \vec{u} \right\rvert \left\lvert \vec{v} \right\rvert \cos{(\theta)} = 0$. Then the vector projection of $\vec{u}$ onto $\vec{v}$ is

            $$
            \begin{align*} \left( \dfrac{ \vec{u} \cdot \vec{v} }{\left\lvert \vec{v} \right\rvert^2} \right) \vec{v} &= \left( \dfrac{ 0 }{\left\lvert \vec{v} \right\rvert^2} \right) \vec{v} \\ &= 0\vec{v} \\ &= \vec{0} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  The volume of a parallelepiped defined by $\overrightarrow{OA}, \overrightarrow{OB}$, and $\overrightarrow{OC}$ is

        $$
        \begin{align*} \left\lvert \overrightarrow{OA} \cdot \left( \overrightarrow{OB} \times \overrightarrow{OC} \right) \right\rvert &= \left\lvert (2, -1, 4) \cdot \left( (1, 4, -3) \times (-1, 2, -3) \right) \right\rvert \\ &= \left\lvert (2, -1, 4) \cdot (-6, 6, 6) \right\rvert \\ &= -12 - 6 + 24 \\ &= 6 \text{ units}^3 \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  Choosing the direction of the boat's motion to be positive, the work done is

        $$
        \begin{align*} \text{Work} &= \vec{F} \cdot \vec{d} \\ &= \left\lvert \vec{F} \right\rvert \left\lvert \vec{d} \right\rvert \cos{(\theta)} \\ &= (10)(5) \cos{(30^\circ)} \\ &= (50)\frac{\sqrt{3}}{2} \\ &= 25\sqrt{3} \\ &\approx 43.3 \text{ N}\cdot\text{m} \text{ (or J)} \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. Since the object is moved from $A~(1, 0, 6)$ to $B~(4, 3, 10)$, the displacement vector $\vec{d}$ is $\overrightarrow{AB} = (3, 3, 4)$.

        A unit vector parallel to $\vec{f}$ is $\left( \frac{2}{\sqrt{14}}, \frac{1}{\sqrt{14}}, \frac{3}{\sqrt{14}} \right)$, so the force vector $\vec{F}$, with a force of $6$ Newtons parallel to $\vec{f}$, is $6 \left( \frac{2}{\sqrt{14}}, \frac{1}{\sqrt{14}}, \frac{3}{\sqrt{14}} \right) = \left( \frac{12}{\sqrt{14}}, \frac{6}{\sqrt{14}}, \frac{18}{\sqrt{14}} \right)$.

        Therefore, the work done is

        $$
        \begin{align*} \vec{F} \cdot \vec{d} &= \left( \frac{12}{\sqrt{14}}, \frac{6}{\sqrt{14}}, \frac{18}{\sqrt{14}} \right) \cdot (3, 3, 4) \\ &= \dfrac{ 12(3) + 6(3) + 18(4) }{\sqrt{14}} \\ &= \dfrac{ 126 }{\sqrt{14}} \text{ N} \cdot \text{m} \end{align*}
        $$

    11. Since the triple scalar product of the three given vectors is

        $$
        \begin{align*} (-4, 3, 3) \cdot \left[ (1, 3, 2) \times (5, 0, -1) \right] &= (-4, 3, 3) \cdot (-3, 11, -15) \\ &= 12 + 33 - 45 \\ &= 0 \end{align*}
        $$

        they must be coplanar.
