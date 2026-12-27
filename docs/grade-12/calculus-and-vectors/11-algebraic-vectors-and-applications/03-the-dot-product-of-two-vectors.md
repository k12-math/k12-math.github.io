---
title: "The Dot Product of Two Vectors"
source: "https://courseware.cemc.uwaterloo.ca/11/29/assignments/53"
course: "Calculus and Vectors"
---

# The Dot Product of Two Vectors

## Lesson Part 1

### Recall

So far, addition, subtraction, and scalar multiplication of vectors have been introduced and explored.

While each of these operations has an intuitive geometrical interpretation, they alone are unable to handle certain applications of vectors.we

### In this Module

<!-- -->

-   We will develop two new operations that will allow us to extend our ability to apply vectors to physical and geometrical situations.
-   We will examine a new vector operation: the dot product.

#### Definition

The dot product of two vectors is given by

$$
\underbrace{\vec{u}\cdot \vec{v}}_{u \text{ dot } v}= \lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos (\theta)
$$

where $\theta$ is the angle between the vectors $\vec{u}$ and $\vec{v}$.

Recall an angle between two vectors is given when the vectors are arranged tail to tail.

### Examples

#### Example 1—Part A

Find the dot product of $\vec{u}$ and $\vec{v}$ given that $\lvert \vec{u} \rvert =8, \lvert \vec{v} \rvert =3$, and the angle between $\vec{u}$ and $\vec{v}$ is $\theta=40^\circ$.

??? success "Solution"

    $$
    \begin{align*} \vec{u} \cdot \vec{v} &=\lvert \vec{u} \rvert \lvert \vec{v} \rvert \cos (\theta) \\ &=(8)(3)\cos(40^\circ) \\ &\approx 18.385 \end{align*}
    $$

#### Example 1—Part B

Find the dot product of $\vec{u}$ and $\vec{v}$ given that $\lvert \vec{u} \rvert =8, \lvert \vec{v} \rvert =3$, and the angle between $\vec{u}$ and $\vec{v}$ is $\theta = \dfrac{3\pi}{4}$. This is an angle in radians. If this looks strange to you, that is, this is the first time seeing an angle that looks like this, not in degrees, you may choose to look as far back as the grade 12 Advanced Function course, an introduction to radians measure.

??? success "Solution"

    $$
    \begin{align*} \vec{u} \cdot \vec{v} &= \lvert \vec{u} \rvert \lvert \vec{v} \rvert \cos (\theta) \\ &=(8)(3)\cos\left(\dfrac{3\pi}{4}\right) \\ &=24 \left( - \dfrac{1}{\sqrt{2}} \right) \quad \text{CAST rule}\\ &=-12\sqrt{2} \end{align*}
    $$

    For $\dfrac{3\pi}{4}$, we're actually dealing with one of our special angles. $\dfrac{3\pi}{4}$, we think of an angle in standard position. This will take our terminal arm into quadrant $2$ and leave an angle between the terminal arm and the $x$-axis as $\dfrac{\pi}{4}$, $\pi - \dfrac{3\pi}{4}$, that is. So our related acute angle is $\dfrac{\pi}{4}$, and that is we're really looking for, the $\cos\left(\dfrac{\pi}{4}\right)$ or $\cos(45^{\circ})$, which from our special triangles is given as $\dfrac{1}{\sqrt{2}}$. Of course, we're in quadrant $2$, so we can use the cast rule to get the correct sign, and in quadrant $2$, $\cos$ is negative.

    **Note:**

    Since $\lvert \vec{u}\rvert, \lvert \vec{v}\rvert$, and $\cos(\theta)$ are all scalars (real numbers), their product will be a scalar.

    Thus, unlike the previously learned vector operations (which produced vectors as answers), the dot product always yields a scalar answer.

    For this reason, dot product is often referred to as the scalar product.

#### Check Your Understanding A

##### Question

Calculate the dot product, $\vec{u}\cdot\vec{v}$, given the magnitudes of $\vec{u}$ and $\vec{v}$ and the angle $\theta$ between them.

$\left|\vec{u}\right|=9$, $\left|\vec{v}\right|=8$, $\theta=30^{\circ}$

??? success "Answer"

    $36\sqrt{3}$

    **Feedback**

    Recall that $\vec{u}\cdot\vec{v}=\left|\vec{u}\right|\left|\vec{v}\right|\cos(\theta)$.

    Therefore,

    $\begin{aligned} \vec{u}\cdot\vec{v}&=(9)(8)\cos(30^{\circ})\\ &=(9)(8)\left(\dfrac{\sqrt{3}}{2}\right)\\ &=36\sqrt{3} \end{aligned}$

#### Example 2

Prove that if the dot product of two non-zero vectors, $\vec{u}$ and $\vec{v}$, is equal to zero, then $\vec{u}$ and $\vec{v}$ must be perpendicular.

??? success "Solution"

    We are required to prove $\vec{u} \perp \vec{v}$ given that $\vec{u}\cdot \vec{v}=0$.

    **Proof**

    Going back to our definition, we have

    $\begin{aligned} \vec{u}\cdot \vec{v} &= 0 \\ \therefore \lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos(\theta) &=0\end{aligned}$

    Since $\lvert \vec{u}\rvert \neq 0$ and $\lvert \vec{v} \rvert \neq 0$, it must be that $\cos(\theta) = 0$.

    Solving $\cos(\theta) =0$, we get $\theta = \pm 90^\circ$. More accurately I suppose $\theta$ is equal to $90^{\circ} + k180$, where $k$ is any integer. But we're talking about an angle between vectors here, and you'll recall that we're going to restrict an angle between two vectors to be between $0$ and $180^{\circ}$ here.

    Therefore, $\vec{u}$ is perpendicular to $\vec{v}$.

    Is the converse true? Recall the definition of converse. It means basically we want to read the same sentence in the opposite direction. That is, if non-zero vectors, $\vec{u}$ and $\vec{v}$, are perpendicular, then does $\vec{u}\cdot\vec{v}=0$? I will leave that for you to think about, maybe even prove to yourself.

    This example proves an important property of the dot product of two vectors:

    If $\vec{u}\cdot \vec{v} =0$ where $\vec{u},\vec{v}\neq \vec{0}$, then $\vec{u}\perp\vec{v}$. Conversely, if $\vec{u}\perp \vec{v}$, then $\vec{u}\cdot \vec{v} =0$.

    We could combine these two sentences, if you recall, using an if and only if statement. That would read something like nonzero vectors $\vec{u}$ and $\vec{v}$ are perpendicular to one another if and only if $u \cdot v$ is equal to $0$. Well, we have this requirement that these two vectors $\vec{u}$ and $\vec{v}$ are nonzero. Or what we could do is we could introduce a new word. Now might be a good time.

    Two vectors are orthogonal if they are perpendicular, but includes the case where either (possibly both) vectors are $\vec{0}$. So that would change the statement in the box above to read something like vectors $\vec{u}$ and $\vec{v}$ are orthogonal if and only if $\vec{u} \cdot \vec{v} = 0$. That is, we now, using this new word orthogonal, are able to drop this condition of $\vec{u}$ and $\vec{v}$ being nonzero vectors.

## Lesson Part 2

### Properties of Dot Product

Let's look at a couple of properties of dot product.

<!-- -->

1.  $a(\vec{u}\cdot\vec{v}) = (a\vec{u})\cdot\vec{v}=\vec{u}\cdot(a\vec{v}) \\$
2.  $\vec{u}\cdot(\vec{v}+\vec{w}) = \vec{u}\cdot\vec{v} +\vec{u}\cdot\vec{w} \\$
3.  $\vec{u}\cdot\vec{u} = \lvert \vec{u} \rvert ^2$

Property number $1$ says that we can multiply by a scalar, $a$, in this case, before or after doing a dot product. Property number $2$ basically, says that we can expand the dot product as we would normally multiply, that is distribute a property holds. Property number $3$ says that the dot product of $\vec{u}$ with itself, is equal to the magnitude of $\vec{u}$ squared. Property number $3$ will pop up in many problem solving applications. It is useful because it allows us to go from vectors to magnitudes of vectors, and vice versa. Let's prove this third property, since it's so useful.

**Proof of 3**

Why don't we go back to the definition of dot product? $\vec{u}\cdot\vec{u} = \lvert \vec{u}\rvert \lvert \vec{u}\rvert \cos (\theta)$. $\theta$ would be $0^{\circ}$, because they're the same vector. Therefore, the $\cos(0) = 1$, so $\vec{u} \cdot \vec{u}$ is just the magnitude of $\vec{u}$ times itself, which is the magnitude of vector $\lvert\vec{u}\rvert^2$.

### Examples

#### Example 3

Evaluate each of the following dot products:

<!-- -->

a.  $\hat{i}\cdot \hat{i}$
b.  $\hat{i}\cdot \hat{j}$

??? success "Solution"

    <!-- -->

    a.  Recall that this vector $\hat{i}$, we've seen it before. It's the vector in component form $(1,0)$ If we're in two dimensions, or $(1,0,0)$ in three dimensions. When we dot it with itself using property $3$, we get

        $$
        \begin{align*} \hat{i}\cdot\hat{i} &=\lvert \hat{i}\rvert^2 \\ &= (1)^2 \\ &=1\end{align*}
        $$

    b.  We're asked to dot $\hat{i}$ with $\hat{j}$. Well these are perpendicular vectors. Perpendicular vectors dot product is $0$. We can just write the answer down.

        $$
        \begin{align*} \hat{i}\cdot\hat{j} &= 0 \end{align*}
        $$

        since $\hat{i}\perp \hat{j}$. You're not likely to have too many of these questions on your final exam. But you could always hope.

#### Example 4

Given $\vec{a}=(a_x,a_y)$ and $\vec{b}=(b_x,b_y)$, prove that $\vec{a}\cdot \vec{b} = a_x b_x +a_y b_y$. Interesting. Well, that would be a new definition for a dot product I suppose. How would we prove this?

??? success "Solution"

    Well, let's write vector a as a sum of the multiples of $\hat{i}$ and $\hat{j}$, as shown.

    $\begin{aligned}\vec{a} &=(a_x,a_y) \\ &=(a_x,0)+(0,a_y)\\ &=a_x(1,0)+a_y(0,1)\\ &=a_x\hat{i}+a_y\hat{j}\end{aligned}$

    Similarly, $\vec{b}=b_x\hat{i}+b_y\hat{j}$.

    We then take the two vectors $\vec{a}$ and $\vec{b}$, and we take their dot product.

    $$
    \therefore \vec{a}\cdot\vec{b} =(a_x\hat{i} +a_y\hat{j} )\cdot (b_x\hat{i}+b_y \hat{j})
    $$

    In so doing, we use the distributive property. We're also using property number $1$.

    $$
    =a_x b_x (\hat{i}\cdot\hat{i}) +a_x b_y (\hat{i}\cdot\hat{j}) + a_y b_x (\hat{j} \cdot \hat{i} ) + a_y b_y (\hat{j}\cdot\hat{j})
    $$

    It turns out that I get $\hat{i} \cdot \hat{i}$, which we've already looked at, that's equal to $1$. I get a $\hat{i} \cdot \hat{j}$, that's $0$.

    $$
    =a_xb_x (1) +a_x b_y (0) + a_y b_x (0) + a_y b_y (1)
    $$

    This simplifies to the required expression. Nice.

    $$
    =a_xb_x + a_yb_y
    $$

    Putting it all together, we have

    $$
    \begin{align*} \therefore \vec{a}\cdot\vec{b} &=(a_x\hat{i} +a_y\hat{j} )\cdot (b_x\hat{i}+b_y \hat{j}) \\ &=a_x b_x (\hat{i}\cdot\hat{i}) +a_x b_y (\hat{i}\cdot\hat{j}) + a_y b_x (\hat{j} \cdot \hat{i} ) + a_y b_y (\hat{j}\cdot\hat{j}) \\ &=a_xb_x (1) +a_x b_y (0) + a_y b_x (0) + a_y b_y (1) \\ &=a_xb_x + a_yb_y \end{align*}
    $$

    This property extends to $3$-dimensional algebraic vectors. That is, if $\vec{a}=(a_x,a_y,a_z)$ and $\vec{b}=(b_x,b_y,b_z)$, then

    $$
    \vec{a}\cdot\vec{b} = a_xb_x+a_y b_y + a_zb_z
    $$

#### Example 5

Given $\vec{a}$ and $\vec{b}$, determine their dot product.

<!-- -->

a.  $\vec{a}=(2,-1)$ and $\vec{b}=(4,3)$
b.  $\vec{a}=(1,0,3)$ and $\vec{b}=(-2,5,8)$

??? success "Solution"

    <!-- -->

    a.  &nbsp;

        $$
        \begin{align*} \vec{a}\cdot\vec{b}&=(2,-1)\cdot (4,3) \\ &=(2)(4)+(-1)(3) \\ &=5 \end{align*}
        $$

    b.  &nbsp;

        $$
        \begin{align*} \vec{a}\cdot\vec{b} &= (1,0,3)\cdot (-2,5,8) \\ &=(1)(-2)+(0)(5)+(3)(8) \\ &=22 \end{align*}
        $$

    Again, probably not likely to see too many of these on your final exam.

    For example, in $3$-dimensional space, given $\vec{u}=(u_x,u_y,u_z)$ and $\vec{v} = (v_x,v_y,v_z)$, we saw that $\vec{u}\cdot \vec{v} = u_xv_x+u_yv_y+u_zv_z$ and we also saw that $\vec{u}\cdot \vec{v}=\lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos(\theta)$.

    We have now seen two definitions of dot product. Well, actually that's not true. We've seen two ways to write dot product. It's actually the same definition. One might be what would be called an algebraic way, a linear algebra way. The other way might be a more physical way used in physics. The truth is that at the end of the day, these are the same definition. They are equal. By comparing these two definitions, we see that

    $$
    \begin{align*} \vec{u}\cdot \vec{v} = \lvert \vec{u} \rvert\lvert \vec{v}\rvert \cos(\theta) \\ \therefore u_xv_x+u_yv_y+u_zv_z = \lvert \vec{u}\rvert \lvert \vec{v} \rvert\cos(\theta) \end{align*}
    $$

    So now that we have these two different ways to write dot product, maybe it becomes difficult to decide which one to use. Well, probably not. If we're given vectors in component form, algebraic vectors, then clearly, we're going to multiply the components and add. Whereas, if we're given magnitudes of vectors and angles between them, then we're going to use this other formula for a dot product. So the context should make it clear which of the two formulas we will use for a dot product.

### Check Your Understanding B

#### Question

Find the dot product of the following two vectors:

$\vec{a}=(-2,2,4)$

$\vec{b}=(-2,-4,7)$

??? success "Answer"

    $\vec{a}\cdot\vec{b}=24$

    **Feedback**

    The dot product of vectors is an operation which takes two vectors as input and outputs a scalar quantity (a number). It is calculated by multiplying corresponding pairs of components together (for example, multiplying the $x$-value of one vector with the $x$-value of the other vector) and then adding each of these products together.

    For this particular question, we get:

    $\begin{aligned} \vec{a}\cdot\vec{b}&=(-2,2,4)\cdot(-2,-4,7)\\ &=(-2)(-2)+(2)(-4)+(4)(7)\\ &=24 \end{aligned}$

## Lesson Part 3

### Aside

A similar definition holds for vectors with dimensions greater than three. Greater than $3$? What do you mean by dimensions that are greater than $3$? I thought that was it. Don't we live in three dimensional space? Well, yes, this is true. We live in three dimensional space, but it is possible, and often useful, to write vectors with dimensions greater than three.

That is, a vector with four components. Perhaps the components are $x$, $y$, and $z$, so some position in $3$ space. A fourth coordinate is perhaps time. So that might be an example of a four dimensional vector. How about greater than four dimensions? What might a vector represent that is greater than four dimensions?

For example, consider the question: How many dimensions does it take to specify the exact position of an airplane in $3$ space?

We need

<!-- -->

-   three components to describe the centre position of the airplane $(x, y, z)$;
-   a component for the pitch (up/down rotation);
-   a component for yaw (left/right rotation); and
-   a component for the roll (nose-tail axis rotation).

Thus, the exact position of a plane can be represented by a vector with six components. Wow. So there is an application of vectors greater than three dimensions. Very nice. Anyway, I digress. Let's go on to example $6$.

## Lesson Part 4

### Examples

#### Example 6—Part A

Find the angle $\theta$ between the following pair of vectors.

$\vec{u}=(2,-1)$ and $\vec{v}=(3,-4)$

??? success "Solution"

    Oh, great. So despite what I just said, now I have two vectors in algebraic form, and I'm asked to find the angle between them. Well, I guess this is where we will go back to the previous formula where we're equating our two formulas for dot product.

    $$
    \vec{u}\cdot\vec{v} =\lvert \vec{u}\rvert \lvert \vec{v} \rvert \cos(\theta)
    $$

    We dot the two vectors.

    $$
    u_xv_x +u_yv_y = \lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos (\theta)
    $$

    We get $6$ plus $4$ is $10$. The magnitude of vector $\vec{u}$ is $\sqrt{4 + 1}$, which is $\sqrt{5}$. Magnitude of $\vec{v}$ is $\sqrt{9+16}$, which is $\sqrt{25}$.

    $$
    6+4=\sqrt{5}\sqrt{25} \cos(\theta)
    $$

    $$
    \dfrac{10}{5\sqrt{5}} = \cos(\theta)
    $$

    I solve this equation for $\cos{(\theta})$.

    $$
    \dfrac{2}{\sqrt{5}} = \cos(\theta)
    $$

    $$
    \theta \approx 27^\circ \quad (\text{since } 0^\circ \leq \theta \leq 180^\circ )
    $$

    Putting it all together, we get

    $$
    \begin{align*} \vec{u}\cdot\vec{v} &=\lvert \vec{u}\rvert \lvert \vec{v} \rvert \cos(\theta) \\ u_xv_x +u_yv_y &= \lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos (\theta) \\ 6+4&=\sqrt{5}\sqrt{25} \cos(\theta) \\ \dfrac{10}{5\sqrt{5}} &= \cos(\theta) \\ \dfrac{2}{\sqrt{5}} &= \cos(\theta) \\ \theta &\approx 27^\circ \quad (\text{since } 0^\circ \leq \theta \leq 180^\circ ) \end{align*}
    $$

#### Example 6—Part B

Find the angle $\theta$ between the following pair of vectors.

$\vec{u}=(2,5,-1)$ and $\vec{v}=(17,-7,-1)$

??? success "Solution"

    In B, we're given two algebraic vectors that are three dimensional. We will do the exact same thing as we did in Part A.

    $$
    \begin{align*} \vec{u}\cdot\vec{v} &=\lvert \vec{u}\rvert \lvert \vec{v} \rvert \cos(\theta) \\ u_xv_x +u_yv_y+u_zv_z &= \lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos (\theta)\\ 34-35+1&=\lvert \vec{u}\rvert \lvert \vec{v}\rvert \cos(\theta) \\ 0 &= \cos(\theta) \\ \theta &= 90^\circ ~~ (\text{since } 0^\circ \leq \theta \leq 180^\circ ) \end{align*}
    $$

#### Example 7

Triangle $ABC$ has vertices $A~(2,3,1), B~(4,0,-2)$, and $C~(3,-6,-4)$. Calculate $\angle ABC$.

![A triangle with coordinates A(2,3,1), B(4,0,-2), and C(3,-6,-4).](../../../assets/cemc/calculus-and-vectors/7a52b449-ex7.png)

??? success "Solution"

    Well, this looks like a question that we might have done before in maybe trigonometry, maybe not in three space. Two dimensional vectors. Points on the plane. Turns out that we can use dot product to our advantage here to find $\angle ABC$ pretty quickly. I look at my triangle. $\overrightarrow{BA}$ and $\overrightarrow{BC}$ are arranged tail to tail, which is important because if I want $\angle ABC$, then I want the angle between $\overrightarrow{BA}$ and $\overrightarrow{BC}$ when they are arranged tail to tail, as they are in the triangle. So $\overrightarrow{BA}$, recall I can find $\overrightarrow{BA}$ by subtracting tip minus tail. That is, components of $\vec{A}$ minus components of $\vec{B}$.

    $$
    \overrightarrow{BA}=(-2,3,3)
    $$

    Similarly, I get vector BC

    $$
    \overrightarrow{BC} =(-1,-6,-2)
    $$

    I go back to my formula which equates the two ways to write dot product.

    $$
    \overrightarrow{BA}\cdot \overrightarrow{BC} = \lvert \overrightarrow{BA} \rvert \lvert \overrightarrow{BC} \rvert \cos (\angle ABC)
    $$

    I get the dot product of $\overrightarrow{BA}$ with $\overrightarrow{BC}$ is $-22$, and the magnitude of vector $\overrightarrow{BA}$ is $\sqrt{22}$. The magnitude of vector $\overrightarrow{BC}$ is $\sqrt{41}$.

    $$
    -\dfrac{22}{\sqrt{22}\sqrt{41}} =\cos(\angle ABC)
    $$

    I solve this equation, and I get

    $$
    \angle ABC \approx 137^\circ
    $$

    Putting it all together, we have

    $$
    \begin{align*}\overrightarrow{BA}&=(-2,3,3) \\ \overrightarrow{BC} &=(-1,-6,-2) \\ \overrightarrow{BA}\cdot \overrightarrow{BC} &= \lvert \overrightarrow{BA} \rvert \lvert \overrightarrow{BC} \rvert \cos (\angle ABC) \\ -\dfrac{22}{\sqrt{22}\sqrt{41}} &=\cos(\angle ABC) \\ \angle ABC &\approx 137^\circ \end{align*}
    $$

#### Example 8

Calculate the exact value of $(4\vec{x}-\vec{y}) \cdot (2\vec{x}+3\vec{y})$ if $\lvert \vec{x}\rvert =3$, $\lvert \vec{y}\rvert = 4$, and the angle between $\vec{x}$ and $\vec{y}$ is $150^\circ$.

??? success "Solution"

    So I'm asked to evaluate this dot product. So we'll begin there. Well, I guess I use all three properties in this very first line. I'm clearly distributing. That's property two.

    $$
    (4\vec{x}-\vec{y})\cdot (2\vec{x}+3\vec{y}) =8 \lvert \vec{x}\rvert^2 + 12 (\vec{x}\cdot\vec{y})-2(\vec{x}\cdot\vec{y}) - 3\lvert \vec{y}\rvert^2
    $$

    I'm multiplying the coefficients here, the scalars, keeping those in front. When I expand here, I have $4\vec{x} \cdot 2\vec{x}$, I get $8$. But $\vec{x} \cdot \vec{x}$, recall property three, is $\lvert\vec{x}\rvert^2$. So I simplify this first line by substituting in $\lvert\vec{x}\rvert$ is $3$ and $\lvert\vec{y}\rvert$ is $4$. Simplify my middle two terms to get $10 \vec{x} \cdot \vec{y}$.

    $$
    8 \lvert \vec{x}\rvert^2 + 12 (\vec{x}\cdot\vec{y})-2(\vec{x}\cdot\vec{y}) - 3\lvert \vec{y}\rvert^2 =8(3)^2+10(\vec{x}\cdot\vec{y})-3(4)^2
    $$

    At this point, I'm stuck. I don't know what $\vec{x} \cdot \vec{y}$ is. Well, maybe I can go back and use our equation, which $\vec{x} \cdot \vec{y} = \lvert\vec{x}\rvert \lvert\vec{y}\rvert \cos{(\theta})$. Since I know the $\lvert\vec{x}\rvert$ and $\lvert\vec{y}\rvert$ and the angle between the two vectors, I do this off to the side. $\cos{(150^{\circ})}$, $150^{\circ}$ in standard position. Second quadrant angle again. The angle between the terminal arm and the $x$-axis is $180 - 150$, which is $30^{\circ}$. I go to my special triangles, and I get $\cos{(30^{\circ})} = \dfrac{\sqrt{3}}{2}$. But we have to get the correct sign on that, so we're in quadrant two. I get $-\dfrac{\sqrt{3}}{2}$.

    $$
    8(3)^2+10(\vec{x}\cdot\vec{y})-3(4)^2 =72+10\Big((3)(4)\cos(150^\circ)\Big)-48
    $$

    $$
    72+10\Big((3)(4)\cos(150^\circ)\Big)-48 =24+10\left (12\left (-\dfrac{\sqrt{3}}{2}\right)\right)
    $$

    At any rate, I get $\vec{x} \cdot \vec{y}$ is $-6\sqrt{3}$. Take that back to my original question, substitute it in, and simplify. I get

    $$
    24+10\left (12\left (-\dfrac{\sqrt{3}}{2}\right)\right)=24+10(-6\sqrt{3})
    $$

    $$
    24+10(-6\sqrt{3})=24-60\sqrt{3}
    $$

    Putting it all together, we have

    $$
    \begin{align*}(4\vec{x}-\vec{y})\cdot (2\vec{x}+3\vec{y}) &=8 \lvert \vec{x}\rvert^2 + 12 (\vec{x}\cdot\vec{y})-2(\vec{x}\cdot\vec{y}) - 3\lvert \vec{y}\rvert^2 \\ &=8(3)^2+10(\vec{x}\cdot\vec{y})-3(4)^2 \\ &=72+10\Big((3)(4)\cos(150^\circ)\Big)-48 \\ &=24+10\left (12\left (-\dfrac{\sqrt{3}}{2}\right)\right) \\ &=24+10(-6\sqrt{3}) \\ &=24-60\sqrt{3} \end{align*}
    $$

## Lesson Part 5

### Examples

#### Example 9

The magnitude of the sum of vectors $\vec{a}$ and $\vec{b}$ is equal to the magnitude of their difference. Determine the angle between $\vec{a}$ and $\vec{b}$.

??? success "Solution"

    We are given

    $$
    \lvert \vec{a}+\vec{b}\rvert = \lvert \vec{a}-\vec{b} \rvert
    $$

    $$
    \lvert \vec{a}+\vec{b}\rvert^2 =\lvert \vec{a}-\vec{b}\rvert^2
    $$

    By property three, we know that the $\lvert \vec{a}+\vec{b}\rvert^2$ is equal to $\vec{a} + \vec{b}$ dotted with itself. Similarly for the right side of our equation. That is, again here's that property three in action that I spoke of before, allowing us a way to go from magnitudes to vectors, which seems like the correct direction to go here since we were given the magnitudes originally in a question and we were asked about the angle between the two vectors $\vec{a}$ and $\vec{b}$.

    $$
    (\vec{a}+\vec{b})\cdot (\vec{a}+\vec{b}) = (\vec{a}-\vec{b})\cdot (\vec{a}-\vec{b})
    $$

    At any rate, so we expand using property two. We use the distributive property here. And I get that a bunch of terms here subtract out on both sides.

    $$
    \vec{a}\cdot\vec{a}+2(\vec{a}\cdot\vec{b})+\vec{b}\cdot\vec{b} = \vec{a}\cdot\vec{a} - 2(\vec{a}\cdot\vec{b}) + \vec{b}\cdot\vec{b}
    $$

    I end up with

    $$
    4(\vec{a}\cdot\vec{b}) = 0
    $$

    Putting it all together, we have

    $$
    \begin{align*} \lvert \vec{a}+\vec{b}\rvert &= \lvert \vec{a}-\vec{b} \rvert \\ \lvert \vec{a}+\vec{b}\rvert^2 &=\lvert \vec{a}-\vec{b}\rvert^2 \\ (\vec{a}+\vec{b})\cdot (\vec{a}+\vec{b}) &= (\vec{a}-\vec{b})\cdot (\vec{a}-\vec{b}) \\ \vec{a}\cdot\vec{a}+2(\vec{a}\cdot\vec{b})+\vec{b}\cdot\vec{b}&= \vec{a}\cdot\vec{a} - 2(\vec{a}\cdot\vec{b}) + \vec{b}\cdot\vec{b} \\ 4 (\vec{a}\cdot\vec{b}) &= 0 \end{align*}
    $$

    Therefore, $\vec{a}\cdot\vec{b}=0$ and so $\vec{a}$ and $\vec{b}$ are orthogonal vectors. If we assume they are both non-zero vectors, then we may say that they are perpendicular.

    The angle between non-zero vectors $\vec{a}$ and $\vec{b}$ is $90^\circ$. This seems like the most logical thing to say since we were asked to determine the angle between vectors $\vec{a}$ and $\vec{b}$. We make the assumption that neither vector $\vec{a}$ nor $\vec{b}$ is the $0$ vector. Otherwise, we wouldn't have an angle to speak of.

    So I guess the only other thing that we might note here for this last example is whether the way we did this was the most efficient way to do this question. You might recall from the parallelogram law, I know it's a while ago now, that if we have vectors $\vec{a}$ and $\vec{b}$ arranged tail to tail, then vector $\vec{a} + \vec{b}$ is one diagonal of the parallelogram and vector $\vec{a} - \vec{b}$ is the other diagonal of the parallelogram.

    You could draw a picture of this for yourself just to have a look at that again, if you don't believe me. So what do we have here? Well, we have two diagonals of a parallelogram that we are told in the question are equal in length. Hm. A parallelogram with diagonals equal in length. What kind of a parallelogram would that be? I think it's a rectangle. Well, I know it's a rectangle.

    So if we had concluded that right from the start, we could have easily just concluded that vectors $\vec{a}$ and $\vec{b}$ are perpendicular to one another. They're actually sides of a rectangle. That would have a little bit quicker. But that was probably hard to see.

    Well, that's it for dot product. I hope you had fun. Thanks for joining me. Next time we'll look at cross-product.

### Check Your Understanding C

#### Question

Determine a (non-zero) vector orthogonal (perpendicular) to $(-3,2,4)$.

??? success "Answer"

    $(-2,-3,0)$

    **Feedback**

    Recall that a vector $\vec{a}$ is orthogonal (perpendicular) to another vector $\vec{b}$ if and only if $\vec{a}\cdot\vec{b}=0$.

    Therefore, we must construct a vector $(x,y,z)$ such that $(-3,2,4)\cdot(x,y,z)=0$.

    A simple way to find a perpendicular vector when working with 3-D vectors is to swap the components and negate one of them. For example, a vector perpendicular to $(-3,2,4)$ is $(-2,-3,0)$ since $(-3,2,4)\cdot(-2,-3,0)=0$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02 |
| Lesson Part 5: Check Your Understanding C | Question 03 |

## Review

### Question 01

Calculate the dot product, $\vec{u}\cdot\vec{v}$, given the magnitudes of $\vec{u}$ and $\vec{v}$ and the angle $\theta$ between them.

$\left|\vec{u}\right|=9$, $\left|\vec{v}\right|=8$, $\theta=30^{\circ}$

??? success "Answer"

    $36\sqrt{3}$

    **Feedback**

    Recall that $\vec{u}\cdot\vec{v}=\left|\vec{u}\right|\left|\vec{v}\right|\cos(\theta)$.

    Therefore,

    $\begin{aligned} \vec{u}\cdot\vec{v}&=(9)(8)\cos(30^{\circ})\\ &=(9)(8)\left(\dfrac{\sqrt{3}}{2}\right)\\ &=36\sqrt{3} \end{aligned}$

### Question 02

Find the dot product of the following two vectors:

$\vec{a}=(-2,2,4)$

$\vec{b}=(-2,-4,7)$

??? success "Answer"

    $\vec{a}\cdot\vec{b}=-32$

    **Feedback**

    The dot product of vectors is an operation which takes two vectors as input and outputs a scalar quantity (a number). It is calculated by multiplying corresponding pairs of components together (for example, multiplying the $x$-value of one vector with the $x$-value of the other vector) and then adding each of these products together.

    For this particular question, we get:

    $\begin{aligned} \vec{a}\cdot\vec{b}&=(-2,2,-4)\cdot(-2,-4,7)\\ &=(-2)(-2)+(2)(-4)+(-4)(7)\\ &=-32 \end{aligned}$

### Question 03

Determine a (non-zero) vector orthogonal (perpendicular) to $(-3,2,4)$.

Answer

$(-2,-3,0)$

??? success "Feedback"

    Recall that a vector $\vec{a}$ is orthogonal (perpendicular) to another vector $\vec{b}$ if and only if $\vec{a}\cdot\vec{b}=0$.

    Therefore, we must construct a vector $(x,y,z)$ such that $(-3,2,4)\cdot(x,y,z)=0$.

    A simple way to find a perpendicular vector when working with 3-D vectors is to swap the components and negate one of them. For example, a vector perpendicular to $(-3,2,4)$ is $(-2,-3,0)$ since $(-3,2,4)\cdot(-2,-3,0)=0$.

## Exercises

1.  Calculate the dot product, $\vec{u} \cdot \vec{v}$, to one decimal place accuracy, given that

    <!-- -->

    a.  $\left \lvert \vec{u} \right \rvert = 10, \left \lvert \vec{v} \right \rvert = 2$, and the angle between $\vec{u}$ and $\vec{v}$ is $40^\circ$
    b.  $\vec{u} = 3\hat{i} - \hat{j} + 4\hat{k}$ and $\vec{v} = -\hat{i} + 2\hat{j} + 5\hat{k}$

2.  Simplify.

    <!-- -->

    a.  $4 \hat{i} \cdot \left( \hat{i} + 2\hat{j} \right)$
    b.  $\left( -2 \hat{i} + \hat{j} - 3\hat{k} \right) \cdot \left( 4\hat{k} \right)$

3.  Find the angle between each pair of vectors:

    <!-- -->

    a.  $\vec{u} = 3\hat{i} - \hat{j}$ and $\vec{v} = -\hat{i} + 2\hat{j}$
    b.  $(2, 1, -3)$ and $(1, 0, 4)$

4.  For each of the following pairs of vectors, find the value of $a$ which makes $\vec{u}$ orthogonal to $\vec{v}$:

    <!-- -->

    a.  $\vec{u} = (3, -4)$ and $\vec{v} = (a, 6)$
    b.  $\vec{u} = 2\hat{i} + \hat{j} + 3\hat{k}$ and $\vec{v} = a\hat{i} + 2\hat{j} - \hat{k}$
    c.  $\vec{u} = (3, a, -2)$ and $\vec{v} = (1 - a, -3, 4)$

5.  Find two non-zero vectors which are orthogonal to:

    <!-- -->

    a.  $(6, -5)$
    b.  $(2, 1, -3)$

6.  Use the dot product to determine if $\triangle{ABC}$ is right-angled, given the coordinates of its vertices. If it is, state which angle measured $90^\circ$.

    <!-- -->

    a.  $A~(3, -1), B~(0, -2), C~(2, 0)$
    b.  $A~(1, -1, 4), B~(-2, 5, 3), C~(3, 0, 4)$

7.  The parallelogram $PQRS$ has vertices $P~(7, 12), R~(20, 5)$, and $S~(4, 3)$.

    <!-- -->

    a.  Find the coordinates of $Q$.
    b.  Find the measure of $\angle{PSR}$.
    c.  Calculate the area of the parallelogram.

8.  Given that $\left \lvert \vec{u} \right \rvert = 5$, $\left \lvert \vec{v} \right \rvert = 3$, and the angle between $\vec{u}$ and $\vec{v}$ is $50^\circ$, calculate $\left( 3\vec{u} + \vec{v} \right) \cdot \left( \vec{u} - 2\vec{v} \right)$ to two decimal places of accuracy.

9.  The vectors $\left( \vec{a} + 4\vec{b} \right)$ and $\left( 3\vec{a} - \vec{b} \right)$ are orthogonal. If $\left \lvert \vec{b} \right \rvert = 3 \left \lvert \vec{a} \right \rvert$ and vectors $\vec{a}$ and $\vec{b}$ are non-zero, calculate the angle between $\vec{a}$ and $\vec{b}$.

10. Use the properties of the dot product to prove the following:

    <!-- -->

    a.  $\left( \vec{u} + \vec{v} \right) \cdot \left( \vec{u} - \vec{v} \right) = \left \lvert \vec{u} \right \rvert^2 - \left \lvert \vec{v} \right \rvert^2$
    b.  $\left( \vec{u} + \vec{v} \right) \cdot \left( \vec{u} + \vec{v} \right) = \left \lvert \vec{u} \right \rvert^2 + 2\left( \vec{u} \cdot \vec{v} \right) + \left \lvert \vec{v} \right \rvert^2$

11. Given the vectors $\vec{a} = (2, 5)$, $\vec{b} = (-1, 4)$, and $\vec{c} = (6, 0)$, verify the following properties:

    <!-- -->

    a.  $4\left( \vec{a} \cdot \vec{b} \right) = \left(4\vec{a}\right) \cdot \vec{b} = \vec{a} \cdot \left(4\vec{b}\right)$
    b.  $\vec{a} \cdot \left( \vec{b} + \vec{c} \right) = \vec{a} \cdot \vec{b} + \vec{a} \cdot \vec{c}$

12. Consider the two lines $\ell_1: y = -x + 7$ and $\ell_2: y = 2x + 3$.

    <!-- -->

    a.  Determine a vector $\vec{u}$ which is parallel to $\ell_1$.
    b.  Determine a vector $\vec{v}$ which is parallel to $\ell_2$.
    c.  Find the angle $\theta$ between $\ell_1$ and $\ell_2$ by finding the angle between the two vectors you found in parts a) and b).

??? success "Answers"

    1.  <!-- -->

        a.  $15.3$
        b.  $15$

    2.  <!-- -->

        a.  $4$
        b.  $-12$

    3.  <!-- -->

        a.  $135^\circ$
        b.  $130^\circ$

    4.  <!-- -->

        a.  $a = 8$
        b.  $a = \frac{1}{2}$
        c.  $a = -\frac{5}{6}$

    5.  <!-- -->

        a.  any vector of the form $\left( x, \frac{6}{5}x \right), x \neq 0, x \in \mathbb{R}$.
        b.  any vector of the form $\left( x, 3z-2x, z \right), \, x, z \in \mathbb{R}$ where $x$ and $z$ are not both $0$.

    6.  <!-- -->

        a.  $\angle{ACB} = 90^\circ$
        b.  $\angle{BAC} = 90^\circ$

    7.  <!-- -->

        a.  $Q~(23, 14)$
        b.  $\angle{PSR} \approx 64^\circ$
        c.  $138$

    8.  $8.79$

    9.  $\vec{a}$ and $\vec{b}$ are parallel so the angle between them is $0^\circ$.

    10. <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.

    11. <!-- -->

        a.  Follows from properties of scalar multiplication of dot product.
        b.  Follows from distributive property of dot product.

    12. <!-- -->

        a.  Answers will be of the form $\vec{u} = t(1, -1), t \in \mathbb{R}, t \neq 0$.
        b.  Answers will be of the form $\vec{v} = t(1, 2), t \in \mathbb{R}, t \neq 0$.
        c.  $\theta \approx 108^\circ$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 4\hat{i} \cdot \left( \hat{i} + 2\hat{j} \right) &= 4\left( \hat{i} \cdot \hat{i} \right) + 8 \left( \hat{i} \cdot \hat{j} \right) \\ &= 4\left \lvert \hat{i} \right \rvert^2 + 8(0) \\ &= 4 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \left( -2\hat{i} + \hat{j} - 3\hat{k} \right) \cdot \left( 4 \hat{k} \right) &= -8\left( \hat{i} \cdot \hat{k} \right) + 4\left( \hat{j} \cdot \hat{k} \right) - 12\left( \hat{k} \cdot \hat{k} \right) \\ &= -8(0) + 4(0) - 12\left \lvert \hat{k} \right \rvert^2 \\ &= -12 \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  If $\vec{u}$ is orthogonal to $\vec{v}$, then $\vec{u} \cdot \vec{v} = 0$. Thus

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 0 &= \vec{u} \cdot \vec{v} \\ 0 &= (3, -4) \cdot (a, 6) \\ 0 &= 3a - 24 \\ a &= 8 \end{align*}
            $$

        b.  Note that $\vec{u}$ can be represented as $(2, 1, 3)$ and $\vec{v}$ as $(a, 2, -1)$.

            $$
            \begin{align*} 0 &= \vec{u} \cdot \vec{v} \\ 0 &= (2, 1, 3) \cdot (a, 2, -1) \\ 0 &= 2a + 2 - 3 \\ a &= \frac{1}{2} \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} 0 &= \vec{u} \cdot \vec{v} \\ 0 &= (3, a, -2) \cdot (1 - a, -3, 4) \\ 0 &= 3(1 - a) - 3a - 8 \\ 0 &= 3 - 6a - 8 \\ a &= -\frac{5}{6} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Using the coordinates of the vertices, $\overrightarrow{CA} = (1, -1), \overrightarrow{CB} = (-2, -2)$, and $\overrightarrow{AB} = (-3, -1)$. Observe that $\begin{aligned} \overrightarrow{CA} \cdot \overrightarrow{CB} &= -2 + 2 \\ &= 0 \end{aligned}$ so $\triangle{ABC}$ is right-angled with $\angle{ACB} = 90^\circ$.
        b.  Using the coordinates of the vertices, $\overrightarrow{AB} = (-3, 6, -1), \overrightarrow{AC} = (2, 1, 0),$ and $\overrightarrow{BC} = (5, -5, 1)$. Observe that $\begin{aligned} \overrightarrow{AB} \cdot \overrightarrow{AC} &= -6 + 6 + 0 \\ &= 0 \end{aligned}$ so $\triangle{ABC}$ is right-angled with $\angle{BAC} = 90^\circ$.

    7.  There is no solution provided for this question.

    8.  Using the properties of dot product and expanding the expression,

        $$
        \begin{align*} \left( 3\vec{u} + \vec{v} \right) \cdot \left( \vec{u} - 2\vec{v} \right) &= 3\left( \vec{u} \cdot \vec{u} \right) - 6\left( \vec{u} \cdot \vec{v} \right) + \left( \vec{v} \cdot \vec{u} \right) - \left( \vec{v} \cdot \vec{v} \right) \\ &= 3 \left \lvert \vec{u} \right \rvert^2 - 5 \left\lvert \vec{u} \right\rvert \left\lvert \vec{v} \right\rvert \cos{(\theta)} - 2 \left\lvert \vec{v} \right\rvert^2 \\ &= 3(5)^2 - 5(5)(3)(\cos{(50^\circ)}) - 2(3)^2 \\ &\approx 8.79 \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \left( \vec{u} + \vec{v} \right) \cdot \left( \vec{u} - \vec{v} \right) &= \left( \vec{u} + \vec{v} \right) \cdot \vec{u} - \left( \vec{u} + \vec{v} \right) \cdot \vec{v} \\ &= \vec{u} \cdot \vec{u} + \vec{v} \cdot \vec{u} - \vec{u} \cdot \vec{v} - \vec{v} \cdot \vec{v} \\ &= \left\lvert \vec{u} \right\rvert^2 - \left\lvert \vec{v} \right\rvert^2 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \left( \vec{u} + \vec{v} \right) \cdot \left( \vec{u} + \vec{v} \right) &= \left( \vec{u} + \vec{v} \right) \cdot \vec{u} + \left( \vec{u} + \vec{v} \right) \cdot \vec{v} \\ &= \vec{u} \cdot \vec{u} + \vec{v} \cdot \vec{u} + \vec{u} \cdot \vec{v} + \vec{v} \cdot \vec{v} \\ &= \left\lvert \vec{u} \right\rvert^2 + 2\left( \vec{u} \cdot \vec{v} \right) + \left\lvert \vec{v} \right\rvert^2 \end{align*}
            $$

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  The slope of $\ell_1: y = -x + 7$ is $-1 = \frac{-1}{1} = \frac{\text{rise}}{\text{run}}$, so it is parallel to the vector $\vec{u} = (1, -1)$.

        b.  The slope of $\ell_2: y = 2x + 3$ is $2 = \frac{2}{1} = \frac{\text{rise}}{\text{run}}$, so it is parallel to the vector $\vec{v} = (1, 2)$.

        c.  The angle $\theta$ between the vectors can be found from the dot product:

            $$
            \begin{align*} \vec{u} \cdot \vec{v} &= \left\lvert \vec{u} \right\rvert \left\lvert \vec{v} \right\rvert \cos{(\theta)} \\ (1, -1) \cdot (1, 2) &= \sqrt{2}\sqrt{5}\cos{(\theta)} \\ -1 &= \sqrt{10}\cos{(\theta)} \\ \cos{(\theta)} &= \dfrac{-1}{\sqrt{10}} \\ \therefore \theta &\approx 108^\circ \end{align*}
            $$
