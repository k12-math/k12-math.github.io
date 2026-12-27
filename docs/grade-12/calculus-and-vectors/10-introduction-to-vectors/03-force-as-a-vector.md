---
title: "Force as a Vector"
source: "https://courseware.cemc.uwaterloo.ca/11/28/assignments/45"
course: "Calculus and Vectors"
---

# Force as a Vector

## Lesson Part 1

### Introduction and Definitions

Previously, I introduced the concept of a vector and we also looked at some vector laws. But these really aren't that interesting unless we put them to good use. That is, unless we look at some application of vectors, which brings us to this module, force as a vector.

#### Equilibrium

We'll begin by defining equilibrium. Picture a helium-filled weather balloon released up into the air. Since initially, its upward forces are greater than the force of gravity, it accelerates upward. But eventually, it reaches an altitude where the upward (buoyant) forces are balanced by the forces of gravity and the balloon floats. We say at this point, the balloon has reached a state of equilibrium. In this state of equilibrium, the balloon can float for days.

In physics, equilibrium is defined as a state of rest or a state of uniform motion, e.g., travelling in a car at constant velocity.

This definition is used in one formulation of Newton's first law.

![](../../../assets/cemc/calculus-and-vectors/130eca5b-balloon5copyright.gif)

**Newton's First Law**

An object will remain in a state of equilibrium (rest or constant motion) unless acted upon by an external force.

#### Forces

Newton's first law mentioned the word force. What is a force?

A force is either a push or a pull.

A force can be described in terms of a direction and a magnitude (the strength of the force; that is, the strength of the push/pull).

A force can be described in terms of a direction and a magnitude (the strength of the force). The strength of the force may also be thought of as the strength of the push/pull.

This leads to a natural mathematical interpretation of force as a vector since we have both direction and magnitude.

### Examples

#### Example 1

Describe the forces acting on an aircraft when flying at a constant velocity.

??? success "Solution"

    Here is the idea of constant velocity again (that is, equilibrium) for this aircraft. We have four forces that act on an aircraft in equilibrium: we have the thrust from the engines (we hope!), we have drag or air resistance, we have lift from the wings, and we also have weight, which is the force of gravity downward.

    Lift from wings

    Drag (air resistance) $~~~$[:material-image-outline: Figure: An airplane with a forward force from engine thrust, a downward force from gravity, a backward force from drag and an upward force from wing lift. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Gr12CaAn000/Public_Html/ForceAsAVector/images/airplane.png){ .figure-link } Thrust from engines

    Gravity

    Ion Popa/iStock/Thinkstock

### Units of Force

The units used to measure the magnitude of a force are newtons (N), named after Sir Isaac Newton.

A newton is equal to the force that would give a $1$ kg mass an acceleration of $1$ metre per second every second.

That is,

$$
1 \text{ N } = 1 \text{ kg} \left ( \frac{\dfrac{\text{m}}{\text{s}}}{\text{s}}\right) = 1 \text{ kg} \left ( \frac{\text{m}}{\text{s}^2}\right)
$$

As an example, gravity causes objects (at the Earth's surface) to accelerate at $9.8 \frac{\text{m}}{\text{s}^2}$ as they fall.

The magnitude of the gravitational force is the product of an object's mass and its acceleration. This is defined by Newton's second law, $F=ma$. This is a very, very well known law: force equals mass times acceleration.

Thus, the gravitational force on a $1$ kg object is approximately $9.8$ N; on a $2$ kg object, it is approximately $2 \text{ kg } \times 9.8 \frac{\text{m}}{\text{s}^2}=19.6 \text{ N}$. It is important to be able to determine the net effect of several forces acting on an object at once. The object's state of motion is determined by this net force. The net force can be represented by one single force, which has the same effect as all the forces acting together.

This single force is called the resultant, and can typically be determined by using vector addition.

## Lesson Part 2

### Examples

#### Example 2 - Part A

Erin pulls a wagon with a force of $50$ N. The handle on the wagon makes an angle of $30^\circ$ to the horizontal.

How much of Erin's force is being exerted to pull the wagon forward?

??? success "Solution"

    You may be wondering: what's going on here? What do you mean, "pull the wagon forward?" Isn't it $50$ N? It says Aaron pulls a wagon with a force of $50$ N. Well, not exactly.

    We have to actually read in between the lines of this question. It asks how much of Aaron's force is being exerted to pull the wagon *forward*. Aaron's force is actually not pulling in the direction we would call forward; it's at an angle of $30^\circ$ to the horizontal. Forward would be in the direction of the horizontal. That is, we're asked for the magnitude of the horizontal force.

    To answer this question, we resolve the $50$ N force into its horizontal $\left( \overrightarrow{f_h}\right)$ and vertical $\left( \overrightarrow{f_v}\right)$ components.

    You can see the right angle triangle that's created. We have a horizontal force, $\left( \overrightarrow{f_h}\right)$, we have a vertical force, $\left( \overrightarrow{f_v}\right)$, and the $50$ N force at $30^{\circ}$ to the horizontal making up the hypotenuse of this right triangle. We're asked to find the magnitude of the horizontal force. Recall, a right triange with $30^\circ$is a special triangle, our $1$-$2$-$\sqrt{3}$ triangle.

    ![](../../../assets/cemc/calculus-and-vectors/cb78d3ba-ex2a_2.png)

    The cosine of $30^\circ$ is adjacent over hypotenuse (the magnitude of the horizontal force divided by 50). Using this and our special triangle, we can compute the following:

    $$
    \begin{align*} \cos(30^\circ)&= \dfrac{\lvert \overrightarrow{f_h}\rvert}{50} \\ \lvert \overrightarrow{f_h}\rvert &= 50\cos(30^\circ) \\ \implies\lvert \overrightarrow{f_h} \rvert &= \dfrac{\sqrt{3}}{2}(50) \\ & = 25\sqrt{3} \text{ N} \end{align*}
    $$

    So $25\sqrt{3}$ N is the magnitude of the horizontal component of the force.

#### Example 2 - Part B

Erin pulls a wagon with a force of $50$ N. The handle on the wagon makes an angle of $30^\circ$ to the horizontal.

How much force is tending to lift the wagon upwards?

??? success "Solution"

    This is clearly asking for the vertical component of the force. So, we return to the same diagram.

    ![A right triangle with a forward force F sub H, an upward force of F sub V and a resultant force of 50 N at a 30 degree angle to the horizontal .](../../../assets/cemc/calculus-and-vectors/cb78d3ba-ex2a_2.png)

    This time, we use the sine of $30^\circ$.

    $$
    \begin{align*} \sin(30^\circ)&= \dfrac{\lvert \overrightarrow{f_v} \rvert}{50} \\ \therefore \lvert \overrightarrow{f_v}\rvert&= 50\sin(30^\circ) \\ &= 50\left(\dfrac{1}{2}\right) \\ &= 25 \text{ N} \end{align*}
    $$

    So $25$ N is the magnitude of the vertical component of the force.

### Check Your Understanding A

#### Question

Determine the horizontal and vertical components of the following forces.

<!-- -->

a.  $279 \mathrm{~N}$ acting at an angle of $89^{\circ}$ to the horizontal going clockwise.
b.  $119 \mathrm{~N}$ acting at an angle of $58^{\circ}$ to the vertical going clockwise.

??? success "Answer"

    <!-- -->

    a.  Horizontal: $4.869$, Vertical: $278.958$
    b.  Horizontal: $100.918$, Vertical: $63.0604$

    **Feedback**

    We can construct a right-angled triangle for each force, where the length of the hypotenuse of the triangle is equal to the magnitude of the given force. The horizontal and vertical components of the force are given by the lengths of the other two sides of the triangle.

    ![Blue right angle triangle. Hypotenuse labelled r, adjacent side to angle alpha labelled p, opposite side of alpha labelled q.](../../../assets/cemc/calculus-and-vectors/54b5080d-review-01a-triangleA.png)

    The blue triangle shows a force of magnitude $r$ at an angle $\alpha$ to the horizontal.\
    The horizontal component:

    $\cos (\alpha)=\dfrac{p}{r}$, so $p=r \cdot \cos (\alpha)$

    The vertical component:

    $\sin (\alpha)=\dfrac{q}{r}$, so $q=r \cdot \sin (\alpha)$

    ![Red right angle triangle. Hypotenuse labelled c, adjacent side to angle theta labelled a, opposite side of theta labelled b.](../../../assets/cemc/calculus-and-vectors/df4bd1c2-review-01a-triangleB.png)

    The red triangle shows a force of magnitude $c$ at an angle $\theta$ to the vertical.\
    The horizontal component:

    $\sin (\theta)=\dfrac{b}{c}$, so $b=c \cdot \sin (\theta)$

    The vertical component:

    $\cos (\theta)=\dfrac{a}{c}$, so $a=c \cdot \cos (\theta)$

## Lesson Part 3

### Examples

#### Example 3

Find the magnitude and direction of the resultant of the following forces acting on an object:

<!-- -->

-   ${\color{Mulberry}\vec{u}}$ has magnitude $8$ N east;
-   ${\color{BrickRed}\vec{v}}$ has magnitude $4$ N north; and
-   ${\color{NavyBlue}\vec{w}}$ has magnitude $5$ N west.

??? success "Solution"

    The first thing we do, not surprisingly, is we draw a picture (always a good idea in all of these force problems). Notice that we arrange these vectors tail-to-tail, all three of them. That is, they're acting on an object in different directions. You can think of the object being placed at the intersection of the tails of these three vectors.

    ![](../../../assets/cemc/calculus-and-vectors/5b2699c3-ex3_2.png)

    We'll call the resultant that we're looking for $\vec{r}$. We're looking for the magnitude of $\vec{r}$ and its direction. The resultant, $\vec{r}$, of all three forces is equivalent to the net force of the resultant of two vectors with the third.

    $$
    \begin{align*} {\color{Mulberry}\vec{u}}+{\color{BrickRed}\vec{v}}+{\color{NavyBlue}\vec{w}} & = {\color{Mulberry}\vec{u}}+{\color{NavyBlue}\vec{w}}+{\color{BrickRed}\vec{v}} & \text{by the commutative law} \\ & = ({\color{Violet}\vec{u} + \vec{w}})+{\color{BrickRed}\vec{v}} & \text{by the associative law} \end{align*}
    $$

    That is, we could first determine $\vec{u}+\vec{w}$ and then add $\vec{v}$ as our third vector later.

    So the question we might ask is: Why would I use the commutative law and associative law? That is, why would I add ${\color{Mulberry}\vec{u}}$ plus ${\color{NavyBlue}\vec{w}}$ first and leave ${\color{BrickRed}\vec{v}}$ to the end?

    Observe that ${\color{Mulberry}\vec{u}}$ is in the east direction and ${\color{NavyBlue}\vec{w}}$ is in the west direction, so finding the resultant of these two vectors should not be that hard since they're in opposite directions. So without doing much mathematics, I could ask you: if you have an $8$ N east force and you have a $5$ N west force, what is the resultant of those two forces?

    Thus, we determine the resultant of the $8$ N east force and the $5$ N west force to be a $3$ N east force. Can you think of why? Can you draw yourself a picture explaining why?

    Once we've found the resultant of vectors ${\color{Mulberry}\vec{u}}$ and ${\color{NavyBlue}\vec{w}}$ ($3$ N east) we redraw the picture. We draw a $3$ N force east and a $4$ N force north arranged tail to tail.

    ![](../../../assets/cemc/calculus-and-vectors/bb578468-ex3_3.png)

    Because the forces are arranged tail to tail, we could use the parallelogram law to find the resultant, $\vec{r}$. Or simply, if you prefer, you can slide the $4$ N force to the right so that its tail is at the tip of the $3$ N force, in which case we could use the triangle law. For this example, we'll use the triangle law.

    ![Vectors of 4 newtons north, and 3 newtons east arranged tail-to-tail forming a right triangle with an angle of theta from the horizontal and a hypotenuse of r.](../../../assets/cemc/calculus-and-vectors/471af36c-ex3_4.png)

    If we let the angle between $\vec{r}$ and the $3$ N force to the east be $\theta$ in our right triangle, then $\tan(\theta) = \frac{4}{3}$ (opposite over adjacent) and so $\theta\approx 53^\circ$, rounded to the nearest degree.

    We can find the magnitude of $\vec{r}$ using the Pythagorean theorem:

    $$
    \begin{align*} \lvert \vec{r}\rvert^2 &= 3^2+4^2 \\ \lvert \vec{r}\rvert^2 &= 25 \\ \lvert \vec{r}\rvert &=5 \text{ N}\end{align*}
    $$

    The resultant of the three given forces is $5$ N and its direction is approximately east $53^\circ$ north. What does that mean? That means we head east, but then we turn $53^\circ$ toward the north. Alternatively, we could say $\vec{r}$'s direction is north $37^\circ$ east.

    For those of you that have heard of a compass bearing, a compass bearing true north would be $0^\circ$. We would rotate from $0^\circ$ being north, in a clockwise direction. So in terms of a compass bearing, we might just call this direction $37^\circ$.

## Lesson Part 4

### Examples

#### Example 4

Could forces of $5$ N, $18$ N, and $11$ N act on an object to produce equilibrant?

??? success "Solution"

    This seems like a loaded question. You may be thinking: I don't even get directions for these vectors? Just magnitudes? What do I do? How do I possibly draw a picture? Well, let's first look at a definition before we try to crack this question. The definition we want to look at is that of an equilibrium.

    The equilibrant of a number of forces is the single force that is opposite in direction and equal in magnitude to the resultant of the forces acting on an object.

    A state of equilibrium is maintained when the equilibrant force is applied to the object. In equilibrium, three non-parallel vectors must result in a triangle. That is, one of the three forces is balanced by the resultant of the other two forces.

    Hence, if vectors $\vec{u}, \vec{v}$, and $\vec{w}$ are in equilibrium, such that $\vec{w}$ is the equilibrant of $\vec{u}$ and $\vec{v}$, then $\vec{u}+\vec{v}=-\vec{w}$ or $\vec{u}+\vec{v}+\vec{w}=\vec{0}$.

#### Aside

Is it possible that $\vec{u}+\vec{v}+\vec{w}=\vec{0}$, when $\vec{u}, \vec{v}$, and $\vec{w}$ are any parallel vectors?

??? success "Solution"

    Yes, it is possible. Consider the following illustration.

    ![Vectors u and v point the same direction and are arranged tip to tail and vector w has magnitude equal to u plus v, but in the opposite direction](../../../assets/cemc/calculus-and-vectors/50b2d3a7-ex4_1.png)

    Thus, we observe that ${\color{BrickRed}\vec{u}}+{\color{NavyBlue}\vec{v}} + {\color{Mulberry}\vec{w}} = \vec{0}$.

    Is it possible that $\vec{u}+\vec{v}+\vec{w}=\vec{0}$, when exactly two of the three vectors are parallel? I will leave that one for you to think about. A picture would probably help.

#### Example 4

Let's return to our original question: Could forces of $5$ N, $18$ N, and $11$ N act on an object to produce equilibrium?

??? success "Solution"

    Let us first assume that these three forces are not parallel.

    Then to create equilibrium, the three vectors $\vec{u}, \vec{v}$, and $\vec{w}$ with magnitudes $5$ N, $18$ N, and $11$ N, must form a triangle. That is, $\vec{u}+\vec{v}+\vec{w}=\vec{0}$. So the tip of $\vec{w}$ returns to the start, that is the tail of $\vec{u}$ and we form a triangle.

    The triangle inequality gives that $\lvert \vec{u}+\vec{v}\rvert \leq \lvert \vec{u}\rvert + \lvert \vec{v}\rvert$.

    This must be true for every possible assignment of the three vectors to the three magnitudes, $5$ N, $18$ N, and $11$ N.

    For example, if $\lvert \vec{u}+\vec{v}\rvert = 5$ and $\lvert \vec{u} \rvert=18$ and $\lvert \vec{v} \rvert=11$, then the triangle inequality is satisfied since $5$ is less than or equal to $18+11$. However, we said that this has to hold for every possible assignment of the three vectors to the magnitudes.

    In particular, if $\lvert \vec{u} \rvert = 5$ N and $\lvert \vec{v}\rvert = 11$ N, then the resultant $\lvert \vec{u}+\vec{v}\rvert = 18$ N.

    Then

    $$
    \lvert \vec{u}+\vec{v}\rvert = 18 \nleq 16=5+11= \lvert \vec{u}\rvert + \lvert \vec{v}\rvert
    $$

    So the triangle inequality does not hold. We conclude, it is impossible to form a triangle with these three non-parallel forces. Thus, equilibrium cannot be achieved.

    What if the three forces are parallel?

    To produce equilibrium, we still need the resultant of the sum of these three vectors to equal $\vec{0}$.

    ![A vector of 5 Newtons east and 11 Newtons east are arranged tip to tail. This is arranged tip to tail with a vector of 18 Newtons west, showing that they do not have equal magnitude.](../../../assets/cemc/calculus-and-vectors/40e2ed82-ex4_2.png)

    We see that this is not possible either.

    Thus, forces $5$ N, $18$ N, and $11$ N acting on an object could never produce equilibrium.

    In general, it is important to note that we did not need to consider the two cases (non-parallel vectors and parallel vectors) separately.

    For three non-parallel vectors $\vec{u},\vec{v},$ and $\vec{w}$ to produce equilibrium, then $\lvert \vec{u} + \vec{v} \rvert \lt \lvert \vec{u} \rvert + \lvert \vec{v}\rvert$.

    For three parallel vectors $\vec{u},\vec{v},$ and $\vec{w}$ to produce equilibrium, then $\lvert \vec{u} + \vec{v} \rvert = \lvert \vec{u} \rvert + \lvert \vec{v}\rvert$.

    But these combined are exactly what the triangle inequality gives us. That is, using the triangle inequality $\lvert \vec{u} + \vec{v} \rvert \leq \lvert \vec{u} \rvert + \lvert \vec{v} \rvert$ accounts for both of these cases.

## Lesson Part 5

### Examples

#### Example 5

A $2$ kg parcel is resting on a ramp inclined at an angle of $30^\circ$ to the horizontal. Calculate the components of the force of gravity on the parcel that are parallel to and perpendicular to the ramp. What are the physical effects of each force?

??? success "Solution"

    For these force problems, especially as they begin to get more complicated, it's useful to first draw what's called a position diagram. That is, a diagram of what the picture might look like if you saw it in real life. You came upon the ramp, and there was a parcel sitting on it. We can add the forces to the position diagram. In this particular case, we're asked to resolve the components of gravity into the force that's parallel to the ramp, and the force that's perpendicular to the ramp.

    ![Position diagram of a parcel on a ramp at a 30 degree incline with one force directed away from the parcel parallel down the ramp and another force that is perpendicular directed into the ramp.](../../../assets/cemc/calculus-and-vectors/d229a2dd-ex5_2.png)

    We can then convert our position diagram into a force diagram. To do this, consider moving the force that is perpendicular to the ramp $\left(\vec{f_2}\right)$ keeping its same direction, so that its tail is at the tip of the force that is parallel to the ramp $\left(\vec{f_1}\right)$. The force of gravity, $\vec{g}$, is the resultant of these two forces.

    Clearly $\vec{f_1}$ and $\vec{f_2}$ are perpendicular to one another, hence a right angle triangle is formed. We can also move our $30^\circ$ angle into the correct location in our force diagram.

    ![Force diagram of F sub 1 and F sub2 arranged tip to tail at 90 degrees. G extends from the tail of F sub 1 to F sub 2 at 60 degrees.](../../../assets/cemc/calculus-and-vectors/9d90f656-ex5_3.png)

    We're asked to find the magnitude of $\vec{f_1}$ and $\vec{f_2}$.

    We first find the magnitude of the force of gravity, $\vec{g}$.

    From Newton's second law, the force of gravity is equal to the product of the mass of the object multiplied by the acceleration due to gravity.

    Thus, the magnitude of the force of gravity is

    $$
    \begin{align*} \vec{g}&= m_{\text{parcel}} \times \left(-9.8 \frac{\text{m}}{\text{s}^2}\right) \\ &=(2\text{ kg})\left(-9.8 \frac{\text{m}}{\text{s}^2}\right) \\ &= -19.6 \text{ N} \\ \therefore \lvert \vec{g}\rvert&=19.6 \text{ N} \end{align*}
    $$

    From the force diagram, and a little bit of trigonometry, the parallel and perpendicular components of the force of gravity can be found by solving the triangle.

    $$
    \begin{align*} \sin(30^\circ)&= \dfrac{\lvert \overrightarrow{f_1} \rvert}{\lvert \vec{g}\rvert}=\dfrac{\lvert \overrightarrow{f_1}\rvert}{19.6} \\ \lvert \overrightarrow{f_1}\rvert&= (19.6)(0.5)= 9.8 \text{ N} \end{align*}
    $$

    Similarly,

    $$
    \begin{align*}\cos(30^\circ)&= \dfrac{\lvert \overrightarrow{f_2} \rvert}{\lvert \vec{g}\rvert}=\dfrac{\lvert \overrightarrow{f_2}\rvert}{19.6} \\ \lvert \overrightarrow{f_2}\rvert&= (19.6)\left(\dfrac{\sqrt{3}}{2}\right)\approx 17 \text{ N}\end{align*}
    $$

    Using the force diagram, the directions can be found.

    ![F sub 1 is directed south 60 degrees west, and F sub 2 is directed south 30 degrees east.](../../../assets/cemc/calculus-and-vectors/9d90f656-ex5_3.png)

    Hence, $\overrightarrow{f_1}=9.8$ N \[S $60^\circ$ W\] and $\overrightarrow{f_2} \approx 17$ N \[S $30^\circ$ E\].

    We were also asked about the physical effects of each of these two forces.

    The parallel force to the ramp, $\overrightarrow{f_1}$, tends to make the parcel slide down the ramp. This force is opposed by the force of friction up the ramp.

    The perpendicular force to the ramp, $\overrightarrow{f_2}$, tends to press the parcel into the ramp. This force is opposed by the ramp itself. This is the reason the parcel sits on the ramp and the ramp doesn't collapse: the ramp has some strengths, and it opposes this perpendicular force pressing against it.

## Lesson Part 6

### Examples

#### Example 6

At a dance, a disco ball is suspended from the ceiling by two wires that make angles of $20^\circ$ and $30^\circ$ with the ceiling. If the ball has a mass of $12.5$ kg, find the tension in each wire.

![](../../../assets/cemc/calculus-and-vectors/bb3c21ea-ex6_8.png)

??? success "Solution"

    Tension is a force, that is tension has a magnitude and a direction. The first thing we do is draw a position diagram. That is, what would this physically look like?

    We have a disco ball, hanging from the ceiling. Acting on the disco ball (acting on everything) is gravity, $\vec{g}$. We have two wires, each with their own tension. Wire $1$ makes an angle of $30$ degrees with the ceiling. Wire $2$ makes an angle of $20$ degrees with the ceiling.

    ![Position diagram with two tension vectors directed towards the ceiling and G directed downward all connected tail-to-tail.](../../../assets/cemc/calculus-and-vectors/2a8ee7c4-ex6_4.png)

    I can add the tensions in the two wires, as shown by the dotted lines, by sliding the tension in wire one, so that its tail is at the tip of the tension in wire two. Of course, maintaining the direction of the tension in wire one of this vector.

    We let the tension in wire one be represented by $\vec{t_1}$, and the tension in wire two be represented by $\vec{t_1}$, and the force of gravity by $\vec{g}$. For equilibrium to be achieved, the resultant of $\overrightarrow{t_1}$ and $\overrightarrow{t_2}$ must be the opposite of $\vec{g}$. This allows us to draw the force diagram.

    ![Force diagram with T2 at a 20 degree angle below the ceiling, T1 at a 30 degree angle above the ceiling (arranged tip-to-tail) and negative G extending from the tail of T2 at a 70 degree angle to the tip of T1 due to forming a right angle triangle between T2 and the ceiling.](../../../assets/cemc/calculus-and-vectors/466a4687-ex6_6.png)

    Given these two vectors and their arrangement, $-\vec{g}$ is what we call the equilibrant. It is the vector that puts this disco ball in a state of equilibrium. That is, we're assuming the disco ball is hanging there, not moving or falling.

    We have to calculate the magnitude of $\vec{g}$. Measured in newtons, the force of gravity is the mass of the object ($12.5$ kg) multiplied by the acceleration due to gravity $\left(-9.8 \frac{\text{m}}{\text{s}^2}\right)$.

    $\therefore \lvert \vec{g}\rvert = (9.8)(12.5)=122.5$ N.

    In our force diagram, we appropriately labeled the size of the angles ($70^\circ$ and $20^\circ$). We moved the $30^\circ$ angle over and notice the angle above $20^\circ$ becomes $30^\circ$ just by parallel lines theorems. Now we can use the sine law to solve this triangle for the magnitude of $\vec{t_1}$ and the magnitude of $\vec{t_2}$ since we have all three angles and one of the sides.

    ![](../../../assets/cemc/calculus-and-vectors/bb3c21ea-ex6_8.png)

    $$
    \dfrac{\sin(50^\circ)}{122.5} = \dfrac{\sin(60^\circ)}{\lvert \overrightarrow{t_2}\rvert} = \dfrac{\sin(70^\circ)}{\lvert \overrightarrow{t_1}\rvert}
    $$

    Considering the ratios separately gives $\lvert \overrightarrow{t_1}\rvert = 150.3$ N and $\lvert \overrightarrow{t_2} \rvert = 138.5$ N.

    This ends our Force as a Vector module. I wish you well in solving force problems; may the forces be with you.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |

## Review

### Question 01

Determine the horizontal and vertical components of the following forces.

<!-- -->

a.  $279 \mathrm{~N}$ acting at an angle of $89^{\circ}$ to the horizontal going clockwise.
b.  $119 \mathrm{~N}$ acting at an angle of $58^{\circ}$ to the vertical going clockwise.

??? success "Answer"

    <!-- -->

    a.  Horizontal: $4.869$, Vertical: $278.958$
    b.  Horizontal: $100.918$, Vertical: $63.0604$

    **Feedback**

    We can construct a right-angled triangle for each force, where the length of the hypotenuse of the triangle is equal to the magnitude of the given force. The horizontal and vertical components of the force are given by the lengths of the other two sides of the triangle.

    ![Blue right angle triangle. Hypotenuse labelled r, adjacent side to angle alpha labelled p, opposite side of alpha labelled q.](../../../assets/cemc/calculus-and-vectors/54b5080d-review-01a-triangleA.png)

    The blue triangle shows a force of magnitude $r$ at an angle $\alpha$ to the horizontal.\
    The horizontal component:

    $\cos (\alpha)=\dfrac{p}{r}$, so $p=r \cdot \cos (\alpha)$

    The vertical component:

    $\sin (\alpha)=\dfrac{q}{r}$, so $q=r \cdot \sin (\alpha)$

    ![Red right angle triangle. Hypotenuse labelled c, adjacent side to angle theta labelled a, opposite side of theta labelled b.](../../../assets/cemc/calculus-and-vectors/df4bd1c2-review-01a-triangleB.png)

    The red triangle shows a force of magnitude $c$ at an angle $\theta$ to the vertical.\
    The horizontal component:

    $\sin (\theta)=\dfrac{b}{c}$, so $b=c \cdot \sin (\theta)$

    The vertical component:

    $\cos (\theta)=\dfrac{a}{c}$, so $a=c \cdot \cos (\theta)$

## Exercises

1.  Calculate the horizontal and vertical components of the following forces:

    <!-- -->

    a.  A force of $150$ Newtons exerted at an angle of $75^{\circ}$ to the horizontal.
    b.  A force of $150$ Newtons exerted at an angle of $15^{\circ}$ to the horizontal.
    c.  A force of $20$ Newtons exerted at an angle of $28^{\circ}$ to the horizontal.
    d.  A force of $300$ Newtons exerted at an angle of $45^{\circ}$ to the horizontal.

2.  Find the magnitude and direction of the resultant of the following forces:

    <!-- -->

    a.  $20 ~\text{N}~ [N]$ and $25 ~\text{N}~ [E]$
    b.  $12 ~\text{N}~ [S]$ and $10 ~\text{N}~ [SE]$
    c.  $50 ~\text{N}~ [N]$, $90 ~\text{N}~ [S]$ and $35 ~\text{N}~ [E]$

3.  Which of the following sets of forces could act on an object and produce equilibrium?

    <!-- -->

    a.  $\left \lvert \vec{u} \right \rvert = 12, \left \lvert \vec{v} \right \rvert = 8, \left \lvert \vec{w} \right \rvert = 15$
    b.  $\left \lvert \vec{u} \right \rvert = 10, \left \lvert \vec{v} \right \rvert = 6, \left \lvert \vec{w} \right \rvert = 20$
    c.  $\left \lvert \vec{u} \right \rvert = 34, \left \lvert \vec{v} \right \rvert = 12, \left \lvert \vec{w} \right \rvert = 46$

4.  Find the angle between $\vec{a}$ and $\vec{b}$ if $\vec{a} + \vec{b} + \vec{c} = \vec{0}$ and the magnitudes are as follows:

    <!-- -->

    a.  $\left \lvert \vec{a} \right \rvert = 12 ~\text{N}~, \left \lvert \vec{b} \right \rvert = 5 ~\text{N}~, \left \lvert \vec{c} \right \rvert = 13 ~\text{N}~$
    b.  $\left \lvert \vec{a} \right \rvert = 10 ~\text{N}~, \left \lvert \vec{b} \right \rvert = 20 ~\text{N}~, \left \lvert \vec{c} \right \rvert = 22 ~\text{N}~$
    c.  $\left \lvert \vec{a} \right \rvert = 32 ~\text{N}~, \left \lvert \vec{b} \right \rvert = 40 ~\text{N}~, \left \lvert \vec{c} \right \rvert = 65 ~\text{N}~$

5.  Three forces, $\vec{u}, \vec{v}, \vec{w}$, act on an object to produce equilibrium. Calculate the magnitude and direction of $\vec{w}$, given the following vectors $\vec{u}$ and $\vec{v}$:

    <!-- -->

    a.  $\vec{u} = 25 ~\text{N}~ [N], \vec{v} = 30 ~\text{N}~ [E]$
    b.  $\vec{u} = 100 ~\text{N}~ [N], \vec{v} = 50 ~\text{N}~ [E]$
    c.  $\vec{u} = 65 ~\text{N}~ [SE], \vec{v} = 90 ~\text{N}~ [N]$

6.  A sailboat experiences a force of $100~\text{N}$ in the direction $[NW]$ from the wind, while a tidal current is exerting a force of $45 ~ \text{N}$ in a southerly direction.

    <!-- -->

    a.  What is the magnitude of the resultant force on the sailboat?
    b.  In which direction will the sailboat move?

7.  A car weighing $2500~\text{kg}$ is stopped on a road inclined at $12^{\circ}$ to the horizontal.

    <!-- -->

    a.  What is the magnitude of the force which prevents it from sliding down the hill?
    b.  What force is being exerted perpendicular to the road surface?

8.  An object weighing $20~\text{kg}$ is suspended by two wires of equal length $50~\text{cm}$. How far apart must they be attached to the surface above so that the force on each is $150~\text{N}$?

9.  An outdoor chair is suspended from a tree by a single cable of length $1.5~\text{m}$. The mass of the chair and the person sitting in it is a total of $85~\text{kg}$. If someone pulls the chair through a horizontal distance of $80~\text{cm}$ and holds it there:

    <!-- -->

    a.  What is the increase in the force exerted by the cable?
    b.  How much sideways force must be exerted to hold the chair at that location?

10. A sled is pulled forward by two dogs, each attached to the sled by a tow line. The angle between the two tow lines is $35^\circ$. How many times harder must one dog be pulling if the sled's path is at an angle of $20^\circ$ to the left hand dog's towline?

11. A balloon is tethered to the ground by a rope. The balloon is experiencing an upwards force of $10~\text{N}$ because of its buoyancy, and a horizontal force of $15~\text{N}$ because of an incoming breeze.

    <!-- -->

    a.  How much force must the tether exert in order to keep the balloon still?
    b.  What angle must the tether make with the ground?

12. An inflatable sign is anchored to the ground by a steel cable. The sign has a $10~\text{N}$ force acting on it in the $[up]$ direction, a $12~\text{N}$ force acting on it in the $[N]$ direction, and a $15~\text{N}$ force acting on it in the $[W]$ direction.

    <!-- -->

    a.  Find the magnitude of the resultant.
    b.  Find the angle which the resultant makes with each of the three component forces.

??? success "Answers"

    1.  <!-- -->

        a.  $38.8, 144.9$
        b.  $144.9, 38.8$
        c.  $17.7, 9.4$
        d.  $212.1, 212.1$

    2.  <!-- -->

        a.  $32.0 ~ \text{N} ~ [E ~ 38.7^\circ N]$
        b.  $20.3 ~ \text{N} ~ [S ~ 20.3^\circ E]$
        c.  $53.2 ~ \text{N} ~ [S ~ 41.2^\circ E]$

    3.  <!-- -->

        a.  yes
        b.  no
        c.  yes

    4.  <!-- -->

        a.  $90^\circ$
        b.  $92.3^\circ$
        c.  $51.3^\circ$

    5.  <!-- -->

        a.  $39.1 ~ \text{N} ~ [W ~ 39.8^\circ S]$
        b.  $111.8 ~ \text{N} ~ [S ~ 27^\circ W]$
        c.  $63.7 ~ \text{N} ~ [S ~ 46.2^\circ W]$

    6.  <!-- -->

        a.  $75.2~\text{N}$
        b.  $[N ~ 70^\circ W]$

    7.  <!-- -->

        a.  $5094$ N
        b.  $23~965$ N

    8.  $75.7$ cm

    9.  <!-- -->

        a.  $151.7~\text{N}$
        b.  $525.2~\text{N}$

    10. $1.32$

    11. <!-- -->

        a.  $18.0$ N
        b.  $33.7^\circ$

    12. <!-- -->

        a.  $21.7$ N
        b.  $56.4^\circ$ from the $12 ~ \text{N}$ force, $46.3^\circ$ from the $15 ~ \text{N}$ force, $62.6^\circ$ from the $10 ~ \text{N}$ force

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  ![Vectors 20 N N and 25 N E form a resultant vector v with unknown angle theta between v and the 25 N E vector](../../../assets/cemc/calculus-and-vectors/caad3057-solution2a.png)

            $$
            \begin{align*} \left \lvert \vec{v} \right \rvert^2 &= 20^2 + 25^2 \\ \left \lvert \vec{v} \right \rvert &= 32.0 \\ \tan{(\theta)} &= \frac{20}{25} \\ \theta &= 38.7^\circ \end{align*}
            $$

        b.  ![Vectors 10 N and 12 N placed tail to tail, separated by 45 degrees, form a resultant vector v with unknown angle theta between v and the 12 N E vector](../../../assets/cemc/calculus-and-vectors/f558e5f6-solution2b.png)

            $$
            \begin{align*} \left \lvert \vec{v} \right \rvert^2 &= 12^2 + 10^2 - 2 \cdot 12 \cdot 10 \cdot \cos{(135^\circ)} \\ \left \lvert \vec{v} \right \rvert &= 20.3 \\ \frac{\sin{(\theta)}}{10} &= \frac{\sin{(135^\circ)}}{20.3} \\ \theta &= 20.3^\circ \end{align*}
            $$

        c.  ![Vectors 35 N E and 40 N S form a resultant vector v with unknown theta between v and the 40 N S vector](../../../assets/cemc/calculus-and-vectors/b988c7b4-solution2c.png)

            $$
            \begin{align*} \vec{v} &= 40 ~ [N] + 80 ~ [S] + 35 ~ [E] \\ &= 40 ~ [N] + (-80) ~ [N] + 35 ~ [E] \\ &= 40 ~ [S] + 35 ~ [E] \\ \left \lvert \vec{v} \right \rvert^2 &= 40^2 + 35^2 \\ \left \lvert \vec{v} \right \rvert &= 53.2 \\ \tan{(\theta)} &= \frac{35}{40} \\ \theta &= 41.2^\circ \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  ![Vectors a, b, c form a triangle with unknown theta between a and b. a is extended to form an angle 180 - theta with b.](../../../assets/cemc/calculus-and-vectors/5965ba2a-solution4a.png)

            $$
            \begin{align*} \cos{(\theta)} &= \frac{12^2 + 5^2 - 13^2}{2 \cdot 12 \cdot 5} \\ \theta &= 90^\circ \\ 180^\circ - \theta &= 90^\circ \end{align*}
            $$

        b.  ![Vectors a, b, c form a triangle with unknown theta between a and b. a is extended to form an angle 180 - theta with b.](../../../assets/cemc/calculus-and-vectors/c8c2d231-solution4b.png)

            $$
            \begin{align*} \cos{(\theta)} &= \frac{10^2 + 20^2 - 22^2}{2 \cdot 10 \cdot 20} \\ \theta &= 87.7^\circ \\ 180^\circ - \theta &= 92.3^\circ \end{align*}
            $$

        c.  ![Vectors a, b, c form a triangle with unknown theta between a and b. a is extended to form an angle 180 - theta with b.](../../../assets/cemc/calculus-and-vectors/b4b53ebc-solution4c.png)

            $$
            \begin{align*} \cos{(\theta)} &= \frac{40^2 + 32^2 - 65^2}{2 \cdot 40 \cdot 32} \\ \theta &= 128.7^\circ \\ 180^\circ - \theta &= 51.3^\circ \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  ![Unknown vector f and v = 100 N NW vector are tail to tail with angle alpha between. Vector u = N S vector extends from tip of v to tip of f at 45 degrees to v and unknown theta to f. f is extended to form 180 - theta angle with u.](../../../assets/cemc/calculus-and-vectors/e6692a12-solution6b.png)

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \left \lvert \vec{f} \right \rvert^2 &= 100^2 + 45^2 - 2 \cdot 100 \cdot 45 \cdot \cos{(45^\circ)} \\ \left \lvert \vec{f} \right \rvert &= 75.2 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \frac{\sin{(\alpha)}}{45} &= \frac{\sin{(45^\circ)}}{75.2} \\ \alpha &= 25^\circ \\ \theta &= 180^\circ - 45^\circ - 25^\circ \\ 180^\circ - \theta &= 70^\circ \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  The force diagram is shown below.

        ![Two 150 N vectors form an isosceles triangle with the ceiling with base angles theta. A 196 N vector extends downward from the bottom vertex of the triangle.](../../../assets/cemc/calculus-and-vectors/7bed45c3-solution8-1.png)

        ![An isosceles vector triangle with equal sides of magnitude 150, and third side of magnitude 196. The angle between the two equal sides is 2(theta)](../../../assets/cemc/calculus-and-vectors/cb1c929e-solution8-2.png) Since the vectors are in equilibrium, we obtain the following vector triangle shown to the right. Solving for $\theta$,

        $$
        \begin{align*} \cos{(2\theta)} &= \frac{150^2 + 150^2 - 196^2}{2 \cdot 150 \cdot 150} \\ 2\theta &= 81.6^\circ \\ \theta &= 40.8^\circ \end{align*}
        $$

        To solve for the distance between the two anchor points of the wires, consider the following diagram: ![Isosceles triangle with equal sides of length 50 cm and base 2x. Perpendicular bisector is drawn from base to opposite vertex. Triangle has base angles of 40.8 degrees](../../../assets/cemc/calculus-and-vectors/06634375-solution8-3.png)

        $$
        \begin{align*} \cos{(40.8^\circ)} &= \frac{x}{50} \\ x &= 37.85 \\ 2x &= 75.7 \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. ![Parallelogram of vectors FL, FR, and resultant FT with two angles 145 and two 30. Angle 20 between FL and FT, angle 15 between FL and FT.](../../../assets/cemc/calculus-and-vectors/e6829919-solution10.png)

        Let $\vec{F_R}$ be the force that the right-hand dog applies to the sled, $\vec{F_L}$ be the force that the left-hand dog applies, and $\vec{F_T}$ be the resultant.

        Let $k$ be the ratio of the right-hand dog's force to the left-hand dog's force. Then $\left \lvert F_R \right \rvert = k \cdot \left \lvert F_L \right \rvert$.

        The force diagram is shown to the right, oriented so that the direction of the sled's motion points along the vertical. Applying the Sine Law,

        $$
        \begin{align*} \frac{\left \lvert F_R \right \rvert}{\sin{(20^\circ)}} &= \frac{\left \lvert F_L \right \rvert}{\sin{(15^\circ)}} \\ \frac{k \cdot \left \lvert F_L \right \rvert}{\sin{(20^\circ)}} &= \frac{\left \lvert F_L \right \rvert}{\sin{(15^\circ)}} \\ k &= \frac{\sin{(20^\circ)}}{\sin{(15^\circ)}} \\ &= 1.32 \end{align*}
        $$

        Therefore, the dog on the right pulls with a force $1.32$ times greater than the dog on the left.

    11. There is no solution provided for this question.

    12. ![Rectangular prism. Base rectangle length 15, width 12. Resultant from bottom right of base rectangle to top left of top rectangle. Resultant forms angle beta with base rectangle length, alpha with base rectangle width, delta with prism height.](../../../assets/cemc/calculus-and-vectors/b36ab42b-solution12.png)

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \left \lvert F \right \rvert^2 &= 10^2 + 12^2 + 15^2 \\ \left \lvert F \right \rvert &= 21.7 \end{align*}
            $$

        b.  &nbsp;

            $$
            \cos{(\alpha)} = \frac{12}{21.7}, \cos{(\beta)} = \frac{15}{21.7}, \cos{(\delta)} = \frac{10}{21.7}
            $$

            $$
            \alpha = 56.4^\circ, \beta = 46.3^\circ, \delta = 62.6^\circ
            $$
