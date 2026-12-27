---
title: "Vector Laws"
source: "https://courseware.cemc.uwaterloo.ca/11/28/assignments/41"
course: "Calculus and Vectors"
---

# Vector Laws

## Lesson Part 1

### Vector Addition

What single force would have the same effect as two people applying a force to an object?

This brings us to a new concept we'll title Vector Laws. There exist real world applications of vectors in which we must find the combined effect, or sum, of two or more vectors. For example, perhaps two vectors — $u$ and $v$ — maybe $\vec{u}$ represents your force and $\vec{v}$ is the force of a friend of yours.

#### The Triangle Law

The triangle law gives us a way to find the result of adding these two vectors. That is a single vector resultant. We arrange the two vectors, $\vec{u}$ and $\vec{v}$, tip to tail.

![Vector u goes from O to P and vector v goes from P to Q.](../../../assets/cemc/calculus-and-vectors/aa993f31-tlaw_1.png)

And it turns out that the resultant vector is the third side of the triangle. It's the vector with direction beginning from the start (tail) of the first vector and ending at the tip of the second vector.

![Vector u plus v is from O to Q.](../../../assets/cemc/calculus-and-vectors/c3d41847-tlaw_2.png)

$$
{\color{BrickRed}\overrightarrow{OP}}+{\color{NavyBlue}\overrightarrow{PQ}}={\color{Violet}\overrightarrow{OQ}}
$$

#### The Parallelogram Law

Another possible way to add two vectors is using the parallelogram law. The difference of the parallelogram law from the triangle law is that we arrange the two vectors so they share a common vertex (tail to tail).

![We will consider vectors u and v.](../../../assets/cemc/calculus-and-vectors/854b1afb-parallelogramlaw_1.png)

From this arrangement of two vectors, we complete the parallelogram.

![Vector v gets added to the tip of vector u and vector u gets added to the tip of vector v coming together and completing the parallelogram](../../../assets/cemc/calculus-and-vectors/d4436997-parallelogramlaw_2.png)

The resultant vector, ${\color{BrickRed}\vec{u}}+{\color{NavyBlue}\vec{v}}$, is the diagonal drawn from the tail of the two vectors, the common vertex, to the opposite corner of the parallelogram.

![This divides the parallelogram into two triangles.](../../../assets/cemc/calculus-and-vectors/cac7753d-parallelogramlaw_3.png)

Notice that ${\color{BrickRed}\vec{u}}+{\color{NavyBlue}\vec{v}}={\color{NavyBlue}\vec{v}}+{\color{BrickRed}\vec{u}}$. This will become a property of vectors that we will formalize later.

#### The Triangle Inequality

Now is also a good time to have a look at the triangle inequality, which perhaps you heard of prior to now.

![](../../../assets/cemc/calculus-and-vectors/cac7753d-parallelogramlaw_3.png)

But essentially it says that this resultant vector, u plus v — that is, the magnitude of $\vec{u}$ plus $\vec{v}$ — is always less than or equal to the magnitude of $\vec{u}$ plus the magnitude of $\vec{v}$. In mathematical notation, this is

$$
\lvert {\color{Violet}\vec{u}+\vec{v}}\rvert \leq \lvert {\color{BrickRed}\vec{u}}\rvert +\lvert {\color{NavyBlue}\vec{v}}\rvert
$$

What it's saying is that this resultant, its length is always less than or equal to the sum of the lengths of the other two vectors. And this is true for any triangle. That is that two of the sides on any triangle when summed together must always be greater than or equal to the length of the third side.

So a question that I'll leave you with for a moment to think about is when does equality hold? When does $\lvert {\color{Violet}\vec{u}+\vec{v}}\rvert = \lvert {\color{BrickRed}\vec{u}}\rvert +\lvert {\color{NavyBlue}\vec{v}}\rvert$?

??? success "Solution"

    We know the shortest distance between any two points, $A$ and $B$, is a straight line.

    Consider the case where $\lvert {\color{Violet}\vec{u}+\vec{v}}\rvert \lt \lvert {\color{BrickRed}\vec{u}} \rvert + \lvert {\color{NavyBlue}\vec{v}} \rvert$.

    ![Vector u leaves from point A and vector v ends at point B. They are arranged tip to tail with a non-straight angle between them.](../../../assets/cemc/calculus-and-vectors/e1364685-triequality_1.png)

    We observe that for equality to hold, ${\color{BrickRed}\vec{u}}$ and ${\color{NavyBlue}\vec{v}}$ must be collinear and in the same direction.

    ![Vector u and vector v are arranged tip to tail with a 180 degree angle between them. They are the same length as vector u plus v.](../../../assets/cemc/calculus-and-vectors/c2f8d6ad-triequality_2.png)

    Thus for any two collinear vectors in the same direction, $\lvert {\color{Violet}\vec{u}+\vec{v}}\rvert = \lvert {\color{BrickRed}\vec{u}}\rvert + \lvert {\color{NavyBlue}\vec{v}}\rvert$.

### Recap

The triangle law was useful when arranging vectors tip to tail.

The parallelogram law was more useful when arranging vectors tail to tail.

### Vector Subtraction

To subtract two vectors, we add the opposite of the second vector.

Think

$$
{\color{BrickRed}\vec{u}}-{\color{NavyBlue}\vec{v}} = {\color{BrickRed}\vec{u}}+ ({\color{NavyBlue}-\vec{v}})
$$

![](../../../assets/cemc/calculus-and-vectors/3f3cb787-vector_laws_vectorsubtraction.gif)

Consider the parallelogram formed by the vectors $\vec{u}$ and $\vec{v}$ — just to summarize here.

![Parallelogram ABCD with AB and DC labelled with vector u and AD and BC labelled with vector v.](../../../assets/cemc/calculus-and-vectors/90b84e1c-vectorsub_1.png)

The sum, $\vec{u}+\vec{v}$, is the vector created by the diagonal from the tail of the two vectors. That is, $\vec{u}+\vec{v} = \overrightarrow{AC}$.

![](../../../assets/cemc/calculus-and-vectors/5cec9bbf-vectorsub_2.png)

So the question that I would ask right now is where is $\vec{u}-\vec{v}$?

We see $\vec{u}-\vec{v}$ is the other diagonal, $\overrightarrow{DB}$.

![](../../../assets/cemc/calculus-and-vectors/fae3b010-vectorsub_3.png)

## Lesson Part 2

### Examples

#### Example 1

You're given the picture of three vectors — $\vec{a}$, $\vec{b}$, and $\vec{c}$. You are asked to determine the resultant vector $\vec{a}+\vec{b}-\vec{c}$.

![](../../../assets/cemc/calculus-and-vectors/ae6caca1-example1.png)

Before I give you the opportunity to try this on your own, remember that subtracting $\vec{c}$ is the same as adding $-\vec{c}$. Go ahead and try this now.

??? success "Solution"

    ![](../../../assets/cemc/calculus-and-vectors/9d27616d-vectorlaws_example1.gif)

    $\vec{a}$ and $\vec{b}$ are arranged tip to tail. $\vec{a}+\vec{b}$ is drawn using the triangle law. Since we now need to subtract $\vec{c}$, we reverse the direction of $\vec{c}$ and arrange it tip to tail with $\vec{a}+\vec{b}$ (remember: we add the negative). $\vec{a}+\vec{b}-\vec{c}$ is drawn using the triangle law with $\vec{a}+\vec{b}$ and $\vec{c}$.

#### Check Your Understanding A

##### Question

Draw a single vector $\overrightarrow{A B}$ that is equivalent to $\vec{u}+\vec{v}+\vec{w}$.

The vectors $\vec{u}$, $\vec{v}$, and $\vec{w}$ are given below:

<!-- -->

a.  vector $\vec{u}$:![vector u, pointing 3 units left and 3 units down.](../../../assets/cemc/calculus-and-vectors/3fef52be-review-02a-vector-u.png)
b.  vector $\vec{v}$:![vector v, pointing one unit down, and three units to the right.](../../../assets/cemc/calculus-and-vectors/20e7b591-review-02a-vector-v.png)
c.  vector $\vec{w}$:![vector w, pointing 2 units up, and 3 units to the left.](../../../assets/cemc/calculus-and-vectors/42d05b66-review-02a-vector-w.png)

??? success "Answer"

    ![adding vectors u, v, and w, gives a resulting vector which points 2 units down and 3 units to the left.](../../../assets/cemc/calculus-and-vectors/e18a7a6a-review-02a-vector-combination.png)

    **Feedback**

    One possible vector diagram is shown below.

    ![adding vectors u, v, and w, gives a resulting vector which points 2 units down and 3 units to the left.](../../../assets/cemc/calculus-and-vectors/e18a7a6a-review-02a-vector-combination.png)

    When a vector is multiplied by a non-zero constant (scalar multiplication), only the magnitude of the vector is affected; direction is preserved unless the constant is negative, in which case the vector points in the opposite direction.

    For example, $2 \vec{b}$ is a vector whose magnitude is twice that of $\vec{b}$ and is in the same direction as $\vec{b}$.

    Recall the triangle law for vector addition $\overrightarrow{A B}+\overrightarrow{B C}=\overrightarrow{A C}$. Subtraction of vectors is equivalent to adding the negative of a vector. For example, $\vec{a}-2 \vec{b}=\vec{a}+(-2) \vec{b}$.

#### Example 2 - Part A

What single vector is equivalent to $\overrightarrow{AB}+\overrightarrow{BQ}+\overrightarrow{QF}$?

Try part a now. If necessary, perhaps it might be useful if you draw a diagram for yourself.

??? success "Solution"

    For illustrative purposes, consider the following diagram.

    $$
    {\color{Mulberry} \overrightarrow{AB}} + {\color{NavyBlue} \overrightarrow{BQ}} + {\color{BrickRed} \overrightarrow{QF}} = \overrightarrow{AF}
    $$

    ![Adding three vectors together using the triangle law.](../../../assets/cemc/calculus-and-vectors/80eee523-vectorlaws_example2a.gif)

    In general, when adding two or more vectors tip to tail — that is, the tip of the first vector coincides with the tail of the second, the tip of the second coincides with the tail of the third, and so on — the resultant is the vector that stretches from the tail of the very first vector to the tip of the final vector.

#### Example 2 - Part B

What single vector is equivalent to $\overrightarrow{MN}-\overrightarrow{PN}+\overrightarrow{PQ}$?

When subtracting vectors whose tips share a common point, the resultant vector extends from the tail of the first vector to the tail of the second vector. Try this example now, and then watch the following animation.

??? success "Solution"

    ![](../../../assets/cemc/calculus-and-vectors/c3e82099-vectorlaws_example2b.gif)

    $\overrightarrow{MN}$ is drawn. $\overrightarrow{PN}$ is drawn in the opposite direction, so that $\overrightarrow{NP}$ is arranged tip to tail with $\overrightarrow{MN}$. $\overrightarrow{MN}$ and $\overrightarrow{NP}$ are added using the triangle law, and the resultant, $\overrightarrow{MP}$, is drawn. $\overrightarrow{PQ}$ is arranged tip to tail with $\overrightarrow{MP}$ and they are added using the triangle law. The resultant vector, $\overrightarrow{MQ}$, is drawn.

    Thus,

    $\begin{aligned}{\color{BrickRed}\overrightarrow{MN}}-{\color{NavyBlue}\overrightarrow{PN}}+{\color{Violet}\overrightarrow{PQ}} &= {\color{BrickRed}\overrightarrow{MN}} - {\color{NavyBlue}\left (-\overrightarrow{NP}\right )} + {\color{Violet}\overrightarrow{PQ}} \\ &= {\color{BrickRed}\overrightarrow{MN}} +{\color{NavyBlue}\overrightarrow{NP}}+{\color{Violet}\overrightarrow{PQ}}\\ &= {\color{Mulberry}\overrightarrow{MP}}+{\color{Violet}\overrightarrow{PQ}} \\&=\overrightarrow{MQ}\end{aligned}$

#### Check Your Understanding B

##### Question

Determine the single positive vector that is the resultant of:

$\overrightarrow{\mathrm{QR}}-\overrightarrow{\mathrm{SR}}-\overrightarrow{\mathrm{TS}}+\overrightarrow{\mathrm{PQ}}$

??? success "Answer"

    $\overrightarrow{\mathrm{PT}}$

    **Feedback**

    Note that the vector $\overrightarrow{X Y}$ begins at the point $X$ and ends at the point $Y$, $\overrightarrow{Y X}$ begins at the point $Y$ and ends at the point $X$, and $-\overrightarrow{Y X}=\vec{X}$. Thus, the vector expression:

    $\overrightarrow{\mathrm{QR}}-\overrightarrow{\mathrm{SR}}-\overrightarrow{\mathrm{TS}}+\overrightarrow{\mathrm{PQ}}$

    is equivalent to:

    $\overrightarrow{\mathrm{PQ}}+\overrightarrow{\mathrm{QR}}+\overrightarrow{\mathrm{RS}}+\overrightarrow{\mathrm{ST}}$

    For example, using vector addition we get:

    ![The resultant vector PT is given by adding PQ, QR, RS and ST.](../../../assets/cemc/calculus-and-vectors/2ad844ef-review-03a-vector-combination.png)

#### Example 3

If $\hat{m}$ and $\hat{n}$ are unit vectors that make a $45^\circ$ angle with each other, calculate $\lvert 4\hat{m}+7\hat{n}\rvert$.

??? success "Solution"

    Here we use the parallelogram law. It makes sense in this case to use the parallelogram law because we are given the angle between the two vectors. And if you recall, the angle between the two vectors is always the angle when the two vectors are arranged tail to tail, hence the parallelogram law.

    Using the parallelogram law and a diagram, the vector $4\hat{m}+7\hat{n}$ can be visualized as shown. And see in the picture, when we complete the parallelogram, that we end up with the supplementary angle to $45^\circ$, that is, the $135^\circ$ angle in the bottom triangle.

    ![The bottom triangle is formed by adding 7 n and 4 m, with a 135 degree angle between them, tip to tail.](../../../assets/cemc/calculus-and-vectors/8ee9fc7a-example3_3.png)

    This is the triangle that we will use to calculate $\lvert 4\hat{m}+7\hat{n}\rvert$. We must determine the length (magnitude) of the diagonal (resultant) in the parallelogram.

    Since we know that $\hat{m}$ and $\hat{n}$ are unit vectors, then the side lengths of the parallelogram are the magnitudes of the vectors $4\hat{m}$ and $7\hat{n}$, so $4$ and $7$, respectively.

    And therefore, we apply the cosine law to find the length of the diagonal.

    $$
    \begin{align*} \lvert 4\hat{m}+7\hat{n}\rvert^2 & = \lvert 4\hat{m} \rvert^2 + \lvert 7\hat{n}\rvert^2 - 2 \lvert 4\hat{m} \rvert \lvert 7 \hat{n} \rvert \cos(135^\circ) \\ & = 4^2+7^2-2(4)(7)\left ( - \dfrac{1}{\sqrt{2}} \right ) \\ & = 65+28\sqrt{2} \\ \therefore \lvert 4\hat{m}+7\hat{n} \rvert & = \sqrt{65+28\sqrt{2}} \ (\text{since } \lvert 4\hat{m}+7\hat{n}\rvert \geq 0) \\ &\approx 10.23 \end{align*}
    $$

## Lesson Part 3

### Properties of Vectors

For all $\vec{a}, \vec{b}, \vec{c}$ and any scalar $m\in\mathbb{R}$, the following properties hold:

<!-- -->

1.  $\vec{a}+\vec{b}=\vec{b}+\vec{a}$ commutative
2.  $(\vec{a}+\vec{b})+\vec{c}=\vec{a}+(\vec{b}+\vec{c})$ associative
3.  $m (\vec{a}+\vec{b} ) = m\vec{a}+m\vec{b}$ distributive
4.  $\vec{a}+\vec{0}=\vec{a}$ existence of a zero vector
5.  $\vec{a}+(-\vec{a})=\vec{0}$ existence of an additive inverse

You should recognize these first three properties — commutative, associative, and distributive. These are properties that we have seen in the past when dealing with some algebraic manipulation.

The fourth property listed here shows the existence of a zero vector. That is, $\vec{a} + \vec{0}$ gives us a resultant $\vec{a}$. So what is a zero vector? I suppose we would think of $\vec{0}$ as a vector with length $0$ and direction — we'll say that it has an arbitrary direction.

There also is the existence of an additive inverse, we call it. That is, there is a vector that we can add to $\vec{a}$ so that the result is the 0 vector. It's obviously $-\vec{a}$.

### Examples

#### Example 4

Given that $\vec{m}=2\vec{a}+3\vec{b}$ and $\vec{n}=\vec{a}-4\vec{b}$, use some of the properties of vectors to simplify $2\vec{m}-\vec{n}$.

You will find this work to be very similar to work that you would have done in the past in algebra. Go ahead and complete example 4 now.

??? success "Solution"

    $\begin{aligned}2\vec{m}-\vec{n} &= 2(2\vec{a}+3\vec{b}) - (\vec{a}-4\vec{b}) & \\&= 4\vec{a} +6\vec{b}-\vec{a}+4\vec{b} & \text{distributive}\\&= 4\vec{a}-\vec{a}+6\vec{b}+4\vec{b} & \text{commutative}\\&= (4\vec{a}-\vec{a})+6\vec{b}+4\vec{b} & \text{associative}\\&= 3\vec{a}+6\vec{b}+4\vec{b} & \text{vector subtraction}\\&= 3\vec{a}+(6\vec{b}+4\vec{b}) & \text{associative}\\&= 3\vec{a}+10\vec{b} & \text{vector addition}\end{aligned}$

## Lesson Part 4

### Examples

#### Example 5

Let's see if we can extend some of these ideas that we've been looking at to this question which I would call a little bit more challenging than previous questions.

Given that $\lvert \vec{a}\rvert=8, \lvert \vec{b}\rvert=15$, and $\lvert \vec{a}+\vec{b} \rvert = 20$. Determine $\lvert \vec{a}-\vec{b} \rvert$.

??? success "Solution"

    Drawing a picture is always a good idea, so we construct a diagram.

    We use a triangle law. We draw $\vec{a}$, we draw $\vec{b}$. We show the resultant $\vec{a}+\vec{b}$.

    ![Vector a is drawn from P to Q. Vector b is drawn from Q to R.](../../../assets/cemc/calculus-and-vectors/c1cf903f-example5_2.png)

    And we show or let $\angle PQR$ in our triangle here equal $\theta$, some unknown angle. That is, in $\triangle PQR$, let $\angle PQR=\theta$.

    ![](../../../assets/cemc/calculus-and-vectors/ec818c5d-example5_3.png)

    Using the cosine law in this triangle, we establish equation $(1)$:

    $(1) \qquad\lvert \vec{a}+\vec{b}\rvert ^2 = \lvert \vec{a}\rvert ^2+\lvert \vec{b} \rvert^2 - 2\lvert \vec{a} \rvert \lvert \vec{b} \rvert \cos \left (\theta\right)$

    We can then extend our diagram so that we include $\vec{a}-\vec{b}$. To do this, we will draw $-\vec{b}$ from the tip of $\vec{a}$, and then we can see the resultant here, $\vec{a}-\vec{b}$, and the triangle — the new triangle that's formed — $\triangle PQS$.

    ![Vector negative b is from Q to S.](../../../assets/cemc/calculus-and-vectors/fe77451c-example5_5.png)

    In addition, since $\angle PQR=\theta$ and the points $S$, $Q$, and $R$ are colinear, we have that $\angle PQS = 180^\circ -\theta$. That is, In $\triangle PQS$, $\angle PQS = 180^\circ -\theta$.

    ![](../../../assets/cemc/calculus-and-vectors/6a677fde-example5_6.png)

    Again, applying the cosine law in this new $\triangle PQS$, we get equation $(2)$:

    $(2)\qquad \lvert \vec{a}-\vec{b}\rvert ^2 = \lvert \vec{a}\rvert ^2+\lvert -\vec{b} \rvert^2 - 2\lvert \vec{a} \rvert \lvert - \vec{b} \rvert \cos \left (180^\circ -\theta \right)$

    At this point, we look at equation one. Recall:

    $(1) \qquad\lvert \vec{a}+\vec{b}\rvert ^2 = \lvert \vec{a}\rvert ^2+\lvert \vec{b} \rvert^2 - 2\lvert \vec{a} \rvert \lvert \vec{b} \rvert \cos \left (\theta\right)$

    We also look at equation two. We notice that there are similarities between these two equations. One has $\lvert \vec{b}\rvert^2$, one has $\lvert - \vec{b}\rvert^2$.

    But since $-\vec{b}$ is just $\vec{b}$ in the opposite direction, then the magnitude of these two vectors is equal. That is, $\lvert -\vec{b}\rvert = \lvert \vec{b} \rvert$ and so $\lvert - \vec{b}\rvert^2= \lvert \vec{b}\rvert^2$.

    Also, you might recall the identity that $\cos \left(180^\circ-\theta\right) = -\cos \left ( \theta \right)$.

    We will make these two substitutions into equation $(2)$ to get this new equation $(3)$:

    $(3)\qquad \lvert \vec{a}-\vec{b}\rvert^2 = \lvert \vec{a}\rvert^2+\lvert \vec{b}\rvert^2+2\lvert\vec{a}\rvert\lvert\vec{b}\rvert\cos\left (\theta \right)$

    Adding $(1) +(3)$ gives

    $\begin{aligned}\hspace{-50px}\lvert \vec{a}+\vec{b}\rvert ^2 + \lvert \vec{a}-\vec{b}\rvert^2 &= 2\lvert \vec{a}\rvert^2+2\lvert \vec{b} \rvert^2 \end{aligned}$

    At this point, we need only substitute in the magnitudes. Since $\lvert \vec{a}\rvert=8, \lvert \vec{b}\rvert=15$, and the resultant $\lvert\vec{a}+\vec{b}\rvert =20$, then solve the resulting equation for $\lvert \vec{a}-\vec{b}\rvert^2$:

    $\begin{aligned} \hspace{-50px}20^2 + \lvert \vec{a}-\vec{b}\rvert^2 &= 2(8)^2+2(15)^2 \\ \lvert\vec{a}-\vec{b}\rvert ^2 &= 128+450-400\\ \therefore \lvert \vec{a}-\vec{b} \rvert &= \sqrt{178} \quad (\text{since } \lvert \vec{a}-\vec{b}\rvert \geq 0) \end{aligned}$

    Notice that at no point did we find the size of $\theta$, $\angle PQR$. We use the identity and the $\cos \left ( \theta \right)$ terms disappeared from the two equations when we added.

### Conclusion

To summarize, in this module, we considered

<!-- -->

-   how to add vectors two different ways — the triangle law and the parallelogram law; and
-   how to subtract vectors by keeping in mind that $\vec{a}-\vec{b} = \vec{a}+(-\vec{b})$.

The exercises that follow will check your understanding of vector laws.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 02 |
| Lesson Part 2: Check Your Understanding B | Question 03 |

## Review

### Question 01

Given the vectors:

<!-- -->

a.  vector $\vec{u}$:![Vector u, 2 units north, 1 unit east.](../../../assets/cemc/calculus-and-vectors/1c92e80e-review-01a-vector-u.png)
b.  vector $\vec{v}$:![Vector v, 2 units north](../../../assets/cemc/calculus-and-vectors/8cf81886-review-01a-vector-v.png)
c.  vector $\vec{w}$:![Vector w, 2 units east, 1 unit south.](../../../assets/cemc/calculus-and-vectors/bcc2d941-review-01a-vector-w.png)

Determine which of the following vectors corresponds to: $\vec{u}-\vec{v}$.

<!-- -->

i.  ![A vector pointing 1 unit west.](../../../assets/cemc/calculus-and-vectors/ed67e2e6-review-01a-vector-1.png)
ii. ![A vector pointing 1 unit north](../../../assets/cemc/calculus-and-vectors/54244e16-review-01a-vector-2.png)
iii. ![A vector pointing 1 unit east.](../../../assets/cemc/calculus-and-vectors/ff6caa22-review-01a-vector-3.png)
iv. ![A vector pointing 1 unit south.](../../../assets/cemc/calculus-and-vectors/f2f01dcd-review-01a-vector-4.png)

??? success "Answer"

    The answer is option iii), ![A vector pointing 1 unit east.](../../../assets/cemc/calculus-and-vectors/ff6caa22-review-01a-vector-3.png).

    **Feedback**

    When a vector is multiplied by a non-zero constant (scalar multiplication), only the magnitude of the vector is affected; direction is preserved unless the constant is negative, in which case, the vector points in the opposite direction. For example, $2 \vec{b}$ is a vector whose magnitude is twice that of $\vec{b}$ and is in the same direction as $\vec{b}$.

    Recall the triangle law for vector addition $\overrightarrow{\mathrm{AB}}+\overrightarrow{\mathrm{BC}}=\overrightarrow{\mathrm{AC}}$. Subtraction of vectors is equivalent to adding the negative of a vector. For example:

    $\vec{a}-2 \vec{b}=\vec{a}+(-2) \vec{b}$

    The following image displays the correct vector combination. The resultant vector, $\vec{u}-\vec{v} = \vec{t}$, is shown below in black:

    ![vector v is being subtracted from vector u, the result is vector 't' which points one unit to the east.](../../../assets/cemc/calculus-and-vectors/44d04d06-review-01a-vector-combination.png)

### Question 02

Draw a single vector $\overrightarrow{A B}$ that is equivalent to $\vec{u}+\vec{v}+\vec{w}$.

The vectors $\vec{u}$, $\vec{v}$, and $\vec{w}$ are given below:

<!-- -->

a.  vector $\vec{u}$:![vector u, pointing 3 units left and 3 units down.](../../../assets/cemc/calculus-and-vectors/3fef52be-review-02a-vector-u.png)
b.  vector $\vec{v}$:![vector v, pointing one unit down, and three units to the right.](../../../assets/cemc/calculus-and-vectors/20e7b591-review-02a-vector-v.png)
c.  vector $\vec{w}$:![vector w, pointing 2 units up, and 3 units to the left.](../../../assets/cemc/calculus-and-vectors/42d05b66-review-02a-vector-w.png)

??? success "Answer"

    ![adding vectors u, v, and w, gives a resulting vector which points 2 units down and 3 units to the left.](../../../assets/cemc/calculus-and-vectors/e18a7a6a-review-02a-vector-combination.png)

    **Feedback**

    One possible vector diagram is shown below.

    ![adding vectors u, v, and w, gives a resulting vector which points 2 units down and 3 units to the left.](../../../assets/cemc/calculus-and-vectors/e18a7a6a-review-02a-vector-combination.png)

    When a vector is multiplied by a non-zero constant (scalar multiplication), only the magnitude of the vector is affected; direction is preserved unless the constant is negative, in which case the vector points in the opposite direction.

    For example, $2 \vec{b}$ is a vector whose magnitude is twice that of $\vec{b}$ and is in the same direction as $\vec{b}$.

    Recall the triangle law for vector addition $\overrightarrow{A B}+\overrightarrow{B C}=\overrightarrow{A C}$. Subtraction of vectors is equivalent to adding the negative of a vector. For example, $\vec{a}-2 \vec{b}=\vec{a}+(-2) \vec{b}$.

### Question 03

Determine the single positive vector that is the resultant of:

$\overrightarrow{\mathrm{QR}}-\overrightarrow{\mathrm{SR}}-\overrightarrow{\mathrm{TS}}+\overrightarrow{\mathrm{PQ}}$

??? success "Answer"

    $\overrightarrow{\mathrm{PT}}$

    **Feedback**

    Note that the vector $\overrightarrow{X Y}$ begins at the point $X$ and ends at the point $Y$, $\overrightarrow{Y X}$ begins at the point $Y$ and ends at the point $X$, and $-\overrightarrow{Y X}=\vec{X}$. Thus, the vector expression:

    $\overrightarrow{\mathrm{QR}}-\overrightarrow{\mathrm{SR}}-\overrightarrow{\mathrm{TS}}+\overrightarrow{\mathrm{PQ}}$

    is equivalent to:

    $\overrightarrow{\mathrm{PQ}}+\overrightarrow{\mathrm{QR}}+\overrightarrow{\mathrm{RS}}+\overrightarrow{\mathrm{ST}}$

    For example, using vector addition we get:

    ![The resultant vector PT is given by adding PQ, QR, RS and ST.](../../../assets/cemc/calculus-and-vectors/2ad844ef-review-03a-vector-combination.png)

## 02.

<div class="applet" style="aspect-ratio: 791 / 488"><iframe src="https://www.geogebra.org/material/iframe/id/ctggmj2d#/width/791/height/488/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/ctggmj2d)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/ctggmj2d](https://ggbm.at/ctggmj2d)</small>

## Exercises

1.  Given that $\vec{u} = 3\vec{x} - \vec{y}$ and $\vec{v} = 2\vec{x} + 5\vec{y}$, express the following in terms of $\vec{x}$ and $\vec{y}$:

    <!-- -->

    a.  $\vec{u} + 2\vec{x}$
    b.  $3\vec{u} - 5\vec{v}$
    c.  $\vec{u} + \vec{v} - 2\vec{x} + \vec{y}$

2.  Given that $\left \lvert \vec{a} \right \rvert = 6$, $\left \lvert \vec{b} \right \rvert = 4$, and the angle between $\vec{a}$ and $\vec{b}$ is $60^{\circ}$, calculate the following:

    <!-- -->

    a.  $\left \lvert \vec{a} + \vec{b} \right \rvert$
    b.  $\left \lvert \vec{a} - \vec{b} \right \rvert$
    c.  $\left \lvert 2\vec{a} + 3\vec{b} \right \rvert$

3.  In the diagram at the right, $A$ is the midpoint of $OP$ and $N$ is the midpoint of $PQ$, with $\overrightarrow{OB} = \frac{1}{4}\overrightarrow{OQ}$.\
    Let $\vec{a} = \overrightarrow{OA}$ and $\vec{b} = \overrightarrow{OB}$. Write the following vectors in terms of $\vec{a}$ and $\vec{b}$. ![Triangle OPQ with A midpoint of OP, N midpoint of PQ, B midpoint of OQ](../../../assets/cemc/calculus-and-vectors/db3dddde-exercise3.png)

    <!-- -->

    a.  $\overrightarrow{AP}$
    b.  $\overrightarrow{QO}$
    c.  $\overrightarrow{PB}$
    d.  $\overrightarrow{QP}$
    e.  $\overrightarrow{NQ}$
    f.  $\overrightarrow{ON}$

4.  <!-- -->

    a.  A boat sails from port, travelling $20 ~ \text{km}$ north and then $30 ~ \text{km}$ east. A helicopter starts from the same port, and flies directly to the final location of the boat. If the helicopter journey took 30 minutes, what is the magnitude and direction of its velocity vector?
    b.  A boat sails from port, travelling $20 ~ \text{km}$ north and then $30 ~ \text{km}~[N ~ 60^\circ ~ E]$. A helicopter starts from the same port, and flies directly to the final location of the boat. If the helicopter journey took 30 minutes, what is the magnitude and direction of its velocity vector?

5.  Given that $\left \lvert \vec{a} \right \rvert = 10$, $\left \lvert \vec{b} \right \rvert = 12$, find the angle between $\vec{a}$ and $\vec{b}$ if

    <!-- -->

    a.  $\left \lvert \vec{a} + \vec{b} \right \rvert = 17$
    b.  $\left \lvert \vec{a} - \vec{b} \right \rvert = 11$

6.  Under what conditions do each of the following statements hold, for non-zero vectors $\vec{a}$ and $\vec{b}$?

    <!-- -->

    a.  $\left \lvert \vec{a} + \vec{b} \right \rvert = \left \lvert \vec{a} - \vec{b} \right \rvert$
    b.  $\left \lvert \vec{a} + \vec{b} \right \rvert \gt \left \lvert \vec{a} - \vec{b} \right \rvert$
    c.  $\left \lvert \vec{a} + \vec{b} \right \rvert \lt \left \lvert \vec{a} - \vec{b} \right \rvert$

7.  If $\vec{u} = \vec{x} + \vec{y}$ and $\vec{v} = \vec{x} - \vec{y}$

    <!-- -->

    a.  write $\vec{x}$ in terms of $\vec{u}$ and $\vec{v}$
    b.  write $\vec{y}$ in terms of $\vec{u}$ and $\vec{v}$

8.  Given that $\vec{a}$ and $\vec{b}$ are non-collinear, and that $\left \lvert \vec{a} \right \rvert = \left \lvert \vec{b} \right \rvert$, what is the angle between $\vec{a} + \vec{b}$ and $\vec{a} - \vec{b}$?

9.  The drawing to the right shows a unit cube. Let $\hat{i} = \overrightarrow{OA}$, $\hat{j} = \overrightarrow{OB}$, $\hat{k} = \overrightarrow{OC}$.\
    Write each of the following vectors in terms of $\hat{i}$, $\hat{j}$, and $\hat{k}$. ![Cube with vertices B, E, G, F (top face CCW starting at B), O, C, D, A (bottom face CCW starting at O)](../../../assets/cemc/calculus-and-vectors/61e3fabb-exercise9.png)

    <!-- -->

    a.  $\overrightarrow{OF}$
    b.  $\overrightarrow{ED}$
    c.  $\overrightarrow{AG}$
    d.  $\overrightarrow{DF}$
    e.  $\overrightarrow{AC}$
    f.  $\overrightarrow{FC}$
    g.  $\overrightarrow{EA}$

10. Given that $\left \lvert \vec{a} \right \rvert = 15$, $\left \lvert \vec{b} \right \rvert = 20$, and $\left \lvert \vec{a} - \vec{b} \right \rvert = 15.5$, calculate $\left \lvert \vec{a} + \vec{b} \right \rvert$.

??? success "Answers"

    1.  <!-- -->

        a.  $5 \vec{x} - \vec{y}$
        b.  $- \vec{x} - 28 \vec{y}$
        c.  $3 \vec{x} + 5 \vec{y}$

    2.  <!-- -->

        a.  $8.7$
        b.  $5.3$
        c.  $20.8$

    3.  <!-- -->

        a.  $\vec{a}$
        b.  $-4\vec{b}$
        c.  $-2\vec{a} + \vec{b}$
        d.  $2\vec{a} - 4\vec{b}$
        e.  $-\vec{a} + 2\vec{b}$
        f.  $\vec{a} + 2\vec{b}$

    4.  <!-- -->

        a.  $72 ~ \text{km}/\text{h} ~ [N ~ 56^\circ ~ E]$
        b.  $87.2 ~ \text{km}/\text{h} ~ [N ~ 36.6^\circ ~ E]$

    5.  <!-- -->

        a.  $79^\circ$
        b.  $59^\circ$

    6.  <!-- -->

        a.  angle between $\vec{a}$ and $\vec{b}$ is $90^\circ$
        b.  angle between $\vec{a}$ and $\vec{b}$ is less than $90^\circ$
        c.  angle between $\vec{a}$ and $\vec{b}$ is greater than $90^\circ$

    7.  <!-- -->

        a.  $\vec{x} = \frac{1}{2}\left( \vec{u} + \vec{v} \right)$
        b.  $\vec{y} = \frac{1}{2}\left( \vec{u} - \vec{v} \right)$

    8.  $90^\circ$

    9.  <!-- -->

        a.  $\overrightarrow{OF} = \hat{i} + \hat{j}$
        b.  $\overrightarrow{ED} = \hat{i} - \hat{j}$
        c.  $\overrightarrow{AG} = \hat{j} + \hat{k}$
        d.  $\overrightarrow{DF} = \hat{j} - \hat{k}$
        e.  $\overrightarrow{AC} = -\hat{i} + \hat{k}$
        f.  $\overrightarrow{FC} = -\hat{i} - \hat{j} + \hat{k}$
        g.  $\overrightarrow{EA} = \hat{i} - \hat{j} - \hat{k}$

    10. $31.8$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  ![Diagram of completed parallelogram with vectors a and b (both magnitude 6) placed tail to tail at a 60 degree angle and a + b forming the diagonal.](../../../assets/cemc/calculus-and-vectors/56b7c051-solution2a.png)

            $$
            \begin{align*} \left \lvert \vec{a} + \vec{b} \right \rvert^2 &= 4^2 + 6^2 - (2)(4)(6)\cos{(120^\circ)} \newline \left \lvert \vec{a} + \vec{b} \right \rvert &\approx 8.7 \end{align*}
            $$

        b.  ![Diagram of completed parallelogram with a and b (both magnitude 6) placed tail to tail at a 60 degree angle and a - b connecting their heads.](../../../assets/cemc/calculus-and-vectors/1095b78c-solution2b.png)

            $$
            \begin{align*} \left \lvert \vec{a} - \vec{b} \right \rvert^2 &= 4^2 + 6^2 - (2)(4)(6)\cos{(60^\circ)} \newline \left \lvert \vec{a} - \vec{b} \right \rvert &\approx 5.3 \end{align*}
            $$

        c.  ![Diagram of completed parallelogram with a and b (both magnitude 12) placed head to tail at a 120 degree angle and a + b forming the diagonal.](../../../assets/cemc/calculus-and-vectors/2c854df4-solution2c.png)

            $$
            \begin{align*} \left \lvert 2\vec{a} + 3\vec{b} \right \rvert^2 &= 12^2 + 12^2 - (2)(12)(12)\cos{(120^\circ)} \newline \left \lvert 2\vec{a} + 3\vec{b} \right \rvert &\approx 20.8 \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  ![Vector diagram showing a 20 km N vector and 30 km E vector placed head to tail, with resultant vector drawn as vector d.](../../../assets/cemc/calculus-and-vectors/2464f273-solution4a.png)

            $$
            \begin{align*} \tan{(\theta)} &= \frac{30}{20} \newline \theta &= 56^\circ \newline d^2 &= 20^2 + 30^2 \newline d &\approx 36 \end{align*}
            $$

            The direction is $[N ~ 56^\circ ~ E]$.\
            Since it covered $36 \text{ km}$ in $30 \text{ min}$, $\left \lvert \vec{v} \right \rvert = 72 \text{ km/h}$.

        b.  ![Vector diagram showing 20 km N vector and 30 km E 30 N vector placed head to tail, with resultant vector drawn as vector d, and alpha the angle between the resultant and the 20 km vector.](../../../assets/cemc/calculus-and-vectors/ab2656bd-solution4b.png)

            $$
            \begin{align*} d^2 &= 20^2 + 30^2 - (2)(20)(30)\cos{(120^\circ)} \newline d &\approx 43.6 \text{ km} \newline \dfrac{\sin{(\alpha)}}{30} &= \dfrac{\sin{(120^\circ)}}{43.6} \newline \alpha &\approx 36.6^\circ \newline \end{align*}
            $$

            The direction is $[N ~ 36.6^\circ ~ E]$.\
            Since it covered $43.6 \text{ km}$ in $30 \text{ min}$, $\left \lvert \vec{v} \right \rvert = 87.2 \text{ km/h}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  ![Vector diagram of rectangle with left side vector b, bottom side vector a, and both diagonals as vectors a - b and a + b](../../../assets/cemc/calculus-and-vectors/ed6b9f53-solution6a.png) From the diagram, we see that $\left \lvert \vec{a} + \vec{b} \right \rvert = \left \lvert \vec{a} - \vec{b} \right \rvert$ when the angle between the two vectors is exactly $90^\circ$.
        b.  ![Vector diagram of rectangle with left side vector b, bottom side vector a, and both diagonals as vectors a - b and a + b](../../../assets/cemc/calculus-and-vectors/fa5cb191-solution6b.png) From the diagram, we see that $\left \lvert \vec{a} + \vec{b} \right \rvert \gt \left \lvert \vec{a} - \vec{b} \right \rvert$ when the angle between the two vectors is less than $90^\circ$.
        c.  ![Vector diagram of rectangle with left side vector b, bottom side vector a, and both diagonals as vectors a - b and a + b](../../../assets/cemc/calculus-and-vectors/929d7b3d-solution6c.png) From the diagram, we see that $\left \lvert \vec{a} + \vec{b} \right \rvert \lt \left \lvert \vec{a} - \vec{b} \right \rvert$ when the angle between the two vectors is greater than $90^\circ$.

    7.  There is no solution provided for this question.

    8.  Given that $\left \lvert \vec{a} \right \rvert = \left \lvert \vec{b} \right \rvert$, the vectors form a rhombus. The vectors $\vec{a} + \vec{b}$ and $\vec{a} - \vec{b}$ are the diagonals of the rhombus. In a rhombus, the diagonals intersect at right angles.

    9.  There is no solution provided for this question.

    10. ![](../../../assets/cemc/calculus-and-vectors/9b302a14-solution10.png)Using the cosine law on the triangle formed from $\vec{a}, \vec{b}$, and $\vec{a} - \vec{b}$,

        $$
        \begin{align*} \cos{(\theta)} &= \dfrac{20^2 + 15^2 - 15.5^2}{(2)(20)(15)} \newline &= \dfrac{513}{800} \newline \therefore ~ \theta &= 50^\circ \newline \end{align*}
        $$

        Applying the cosine law to the triangle formed from $\vec{a}, \vec{b}$, and $\vec{a} + \vec{b}$,

        $$
        \begin{align*} \left \lvert \vec{a} + \vec{b} \right \rvert^2 &= 15^2 + 20^2 - (2)(15)(20)\cos{(130^\circ)} \newline \left \lvert \vec{a} + \vec{b} \right \rvert &= 31.8 \newline \end{align*}
        $$
