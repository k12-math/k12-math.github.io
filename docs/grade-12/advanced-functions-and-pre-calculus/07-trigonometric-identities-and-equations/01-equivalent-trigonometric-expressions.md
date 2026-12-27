---
title: "Equivalent Trigonometric Expressions"
source: "https://courseware.cemc.uwaterloo.ca/8/37/assignments/297"
course: "Advanced Functions and Pre-Calculus"
---

# Equivalent Trigonometric Expressions

## Lesson Part 1

### In This Module

<!-- -->

-   We will review and examine the basic fundamental relationships between trigonometric functions.
-   We will identify equivalent trigonometric expressions, demonstrating equivalence algebraically and graphically.
-   We will determine the non-permissible values of the variable involved in trigonometric expressions and equations.

In other words, we will begin our work with identities by exploring the behaviour of trigonometric functions and making connections between them.

#### Definition of an Identity

A mathematical identity is an equation or statement that is true for all permissible values of the variables in the equation.

For example,

$$
(x + y)^2 = x^2 + 2xy + y^2
$$

is a mathematical statement that is true for all values of $x$ and $y$. Thus, it is an identity.

This is in contrast to *conditional* equations such as “$x^2 - 5x + 6=0$”, which is only true for specific values of the variable, $x$. In this case, $x$ must equal $2$ or $3$ for the statement to be true.

### Fundamental Trigonometric Identities

Let's recall some fundamental trigonometric identities, you should be familiar with, from the previous unit on trigonometric functions.

The reciprocal identities, by definition of the functions, are

|   |   |
| --- | --- |
| Cosecant: | $\csc(\theta) = \dfrac{1}{\sin(\theta)}$ |
| Secant: | $\sec(\theta) = \dfrac{1}{\cos(\theta)}$ |
| Cotangent: | $\cot(\theta) = \dfrac{1}{\tan(\theta)}$ |

The quotient identities are

$\tan(\theta) = \dfrac{\sin(\theta)}{\cos(\theta)}\qquad$ and $\qquad\cot(\theta) = \dfrac{\cos(\theta)}{\sin(\theta)}$

The Pythagorean identity is

$$
\sin^{2}(\theta) + \cos^{2}(\theta) = 1
$$

The quotient and Pythagorean identities were developed previously, using the unit circle, in the lesson “Trigonometric Ratios and Special Triangles” of the Trigonometric Functions unit.

#### Equivalent Identities

The Pythagorean identity, $\sin^2(\theta) + \cos^2(\theta) = 1$, can be expressed in various forms.

By simply rearranging the terms, we have

$$
\sin^2(\theta) = 1 - \cos^2(\theta) \quad \text{and} \quad \cos^2(\theta) = 1 - \sin^2(\theta)
$$

We will see later that these forms come in handy when simplifying trigonometric expressions and proving other more complex identities.

By dividing each side of the equation by $\sin^2(\theta)$, we obtain

$$
\begin{align*} \dfrac{\sin^2(\theta)}{\sin^2(\theta)} + \dfrac{\cos^2(\theta)}{\sin^2(\theta)} &= \dfrac{1}{\sin^2(\theta)} \\ 1 + \cot^2(\theta) &= \csc^2(\theta) \end{align*}
$$

Similarly, dividing by $\cos^2(\theta)$,

$$
\begin{align*} \dfrac{\sin^2(\theta)}{\cos^2(\theta)} + \dfrac{\cos^2(\theta)}{\cos^2(\theta)} &= \dfrac{1}{\cos^2(\theta)} \\ \tan^2(\theta) + 1 &= \sec^2(\theta) \end{align*}
$$

These latter two forms, along with the original identity, constitute the Pythagorean identities.

The three Pythagorean identities are

$$
\sin^2(\theta) + \cos^2(\theta) =1
$$

$$
1 + \cot^2(\theta) = \csc^2(\theta)
$$

$$
\tan^2(\theta) +1 = \sec^2(\theta)
$$

Depending on your ability to retain information, you may wish to memorize only the first identity and develop the other two statements as we did here when needed.

**Reciprocal identities**

$\csc(\theta) = \dfrac{1}{\sin(\theta)}$

$\sec(\theta) = \dfrac{1}{\cos(\theta)}$

$\cot(\theta) = \dfrac{1}{\tan(\theta)}$

**Quotient identities**

$\tan(\theta) = \dfrac{\sin(\theta)}{\cos(\theta)}$ and $\cot(\theta) = \dfrac{\cos(\theta)}{\sin(\theta)}$

**Pythagorean identities**

$\sin^2(\theta) + \cos^2(\theta) = 1$

$1 + \cot^2(\theta) = \csc^2(\theta)$

$\tan^2(\theta) + 1 = \sec^2(\theta)$

Each of these fundamental identities summarized here, with the exception of $\sin^2(\theta) + \cos^2(\theta) = 1$, have non-permissible values for the variable, $\theta$.

First, the trigonometric functions within the equations have restrictions on their domain and secondly, the denominator of any rational trigonometric expression cannot equal zero.

For example, consider $\csc(\theta) = \dfrac{1}{\sin(\theta)}$. For certain values of $\theta$, the expression on each side of the equation is undefined.

The domain of the function $y = \csc(\theta)$ is the set of all real values of $\theta$ such that $\theta \neq n\pi, n \in \mathbb{Z}$. That is, $\theta$ does not equal integers multiples of $\pi$.

The expression $\dfrac{1}{\sin(\theta)}$ is undefined when $\sin(\theta) = 0$; that is, when $\theta$ is $0, \pm \pi, \pm 2\pi, \pm 3\pi,\dots$

So, non-permissible values of $\theta$ for this identity are integers multiples of $\pi$. Thus, $\theta \neq n\pi, n \in \mathbb{Z}$.

$$
\csc(\theta) = \dfrac{1}{\sin(\theta)}, \theta \neq n\pi , n \in \mathbb{Z}
$$

Graphically, these non-permissible values result in vertical asymptotes on the graphs of $\color{NavyBlue}y =\csc(\theta)$ and $\color{BrickRed} y = \dfrac{1}{\sin(\theta)}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/a87fc396-vertical_asymptotes_csc_sin.png)

In this case, the graphs of the functions formed by the two expressions that make up the equation are identical. This is not always the case, as we will see in our first example.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

We will now use these basic fundamental identities to simplify trigonometric expressions.

### Examples

#### Example 1

Simplify $\dfrac{1 + \cot(x)}{\csc(x)}$, identifying any non-permissible values of the variable.

??? success "Solution"

    Let's begin by simplifying the expression and discuss the non-permissible values of x after. The first step is to express each trigonometric ratio in terms of $\sin(x)$ and $\cos(x)$ using the reciprocal and quotient identities.

    $$
    \begin{align*} \dfrac{1 + \cot(x)}{\csc(x)} &= \frac{1 + \frac{\cos(x)}{\sin(x)}}{\frac{1}{\sin(x)}} \\ &= \left(1 + \dfrac{\cos(x)}{\sin(x)}\right) \times \dfrac{\sin(x)}{1} \\ &= 1\left(\sin(x)\right)+\left(\dfrac{\cos(x)}{\sin(x)}\right)\left(\sin(x)\right) \\ &= \sin(x) + \cos(x) \end{align*}
    $$

    To carry out the division by $\dfrac{1}{\sin(x)}$, we will multiply by its reciprocal, resulting in the expression $\sin(x)+\cos(x)$.

    Thus,

    $$
    \dfrac{1 + \cot(x)}{\csc(x)} = \sin(x) + \cos(x).
    $$

    To determine the non-permissible values of $x$ in the expression $\dfrac{1 + \cot(x)}{\csc(x)}$, we must identify when $\cot(x)$ is undefined and when $\csc(x)$ is zero or undefined.

    Depending on how familiar you are with these two functions, these non-permissible values may be more easily recognised from the non-simplified equivalent form of the expression.

    $$
    \dfrac{1 + \cot(x)}{\csc(x)} = {\color{BrickRed}\dfrac{1 + \frac{\cos(x)}{\sin(x)}}{\frac{1}{\sin(x)}}}
    $$

    We see that $\sin(x)$ cannot equal $0$ so $x \neq n \pi, n \in \mathbb{Z}$.

    The denominator of this expression, $\csc(x)$, that is $\dfrac{1}{\sin(x)}$, will never equal zero.

    Therefore, $\dfrac{1 + \cot(x)}{\csc(x)} = \sin(x) + \cos(x)$ for all real values of $x, x \neq n\pi$, $n \in \mathbb{Z}$.

    This equivalence can be demonstrated by graphing the two functions

    $$
    f(x) = \dfrac{1 + \cot(x)}{\csc(x)} \quad \text{and} \quad g(x) = \sin(x) + \cos(x)
    $$

    using graphing technology.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/01e1cf0b-equivalence2.png)

    The graphs of these two functions appear to be identical; however, the domain of each function is not the same.

    The domain of $g(x) = \sin(x) + \cos(x)$ is $\left\{ x \mid x \in \mathbb{R} \right\}$.

    From our discussion of the non-permissible values, we know that the domain of $f(x) = \dfrac{1 + \cot(x)}{\csc(x)}$ must be $\left\{x \mid x \neq n\pi, x \in \mathbb{R}, n \in \mathbb{Z}\right\}$.

    There are, in fact, holes in the graph of this function at these non-permissible values. These holes may not be evident when the function is graphed using graphing technology. Determining the non-permissible values of the variable in the function will assist in identifying discontinuity.

#### Example 2

Now, you try this next question.

Simplify $\dfrac{1}{\sin(\theta) \cos(\theta)} - \tan(\theta)$, identifying any non-permissible values on the variable.

??? success "Solution"

    To simplify this expression, we will begin by using the quotient identity to replace $\tan(\theta)$ with $\dfrac{\sin(\theta)}{\cos(\theta)}$.

    $$
    \dfrac{1}{\sin(\theta)\cos(\theta)} - \tan(\theta) = \dfrac{1}{\sin(\theta)\cos(\theta)} - \dfrac{\sin(\theta)}{\cos(\theta)}
    $$

    We must then find a common denominator to carry out the subtraction.

    $$
    \begin{align*} \dfrac{1}{\sin(\theta)\cos(\theta)} - \dfrac{\sin(\theta)}{\cos(\theta)} & = \dfrac{1}{\sin(\theta)\cos(\theta)} - \dfrac{\sin(\theta){\color{BrickRed}\sin(\theta)}}{\cos(\theta){\color{BrickRed}\sin(\theta)}}\\ & = \dfrac{1 - \sin^2(\theta)}{\sin(\theta)\cos(\theta)} \end{align*}
    $$

    Once simplified, we can replace $1 - \sin^2(\theta)$ with $\cos^2(\theta)$ using the Pythagorean identity.

    $$
    \dfrac{1 - \sin^2(\theta)}{\sin(\theta)\cos(\theta)} = \dfrac{\cos^{2}(\theta)}{\sin(\theta)\cos(\theta)}
    $$

    Simplify again by removing a factor of $\cos(\theta)$ from the numerator and denominator.

    $$
    \begin{align*} \dfrac{\cos^{2}(\theta)}{\sin(\theta)\cos(\theta)} & = \dfrac{\cos^{\cancel{2}}(\theta)}{\sin(\theta)\cancel{\cos(\theta)}} \\ & = \dfrac{\cos(\theta)}{\sin(\theta)} \end{align*}
    $$

    The expression is equivalent to $\cot(\theta)$ using a quotient identity.

    $$
    \dfrac{\cos(\theta)}{\sin(\theta)} = \cot(\theta)
    $$

    Putting it all together, we get

    $$
    \begin{align*} \dfrac{1}{\sin(\theta)\cos(\theta)} - \tan(\theta) &= \dfrac{1}{\sin(\theta)\cos(\theta)} - \dfrac{\sin(\theta)}{\cos(\theta)} \\ &= \dfrac{1}{\sin(\theta)\cos(\theta)} - \dfrac{\sin(\theta){\color{BrickRed}\sin(\theta)}}{\cos(\theta){\color{BrickRed}\sin(\theta)}} \\ &= \dfrac{1 - \sin^2(\theta)}{\sin(\theta)\cos(\theta)} \\ &= \dfrac{\cos^{2}(\theta)}{\sin(\theta)\cos(\theta)} \\ &= \dfrac{\cos^{\cancel{2}}(\theta)}{\sin(\theta)\cancel{\cos(\theta)}} \\ &= \dfrac{\cos(\theta)}{\sin(\theta)} \\ &= \cot(\theta) \end{align*}
    $$

    $$
    \dfrac{1}{\sin(\theta)\cos(\theta)} - \tan(\theta) = \dfrac{1}{\sin(\theta)\cos(\theta)} - \dfrac{\sin(\theta)}{\cos(\theta)}
    $$

    Using the non-simplified equivalent form of the expression to help identify the non-permissible values of the variable $\theta$, we see that the expression is defined when $\sin(\theta)$ and $\cos(\theta)$ are not equal to zero.

    Thus, $\theta$ cannot equal $n\pi, n \in \mathbb{Z}$ where $\sin(\theta) = 0$ and $\theta$ cannot equal $\dfrac{\pi}{2} + n\pi , n \in \mathbb{Z}$ where $\cos(\theta) = 0$. Simplifying, we have $\theta \neq \dfrac{n\pi}{2}, n \in \mathbb{Z}$. Notice that this covers the restrictions on $\theta$ for $\cot(\theta)$, the simplified form of this expression.

    Therefore, $\dfrac{1}{\sin(\theta)\cos(\theta)} - \tan(\theta) = \cot(\theta)$ for all real $\theta, \theta \neq \dfrac{n\pi}{2} , n \in \mathbb{Z}$.

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Cofunction Identities

The next set of identities we will discuss are known as the cofunction identities.

Let's consider the right triangle $ABC$ with right angle at $C$. If $\angle BAC = \theta$ then, by the sum of the angles of a triangle, $\angle ABC = \dfrac{\pi}{2} - \theta$, its complementary angle.

![Lowercase a represents side BC, lowercase b represents side AC, and lowercase c represents side AB.](../../../assets/cemc/advanced-functions-and-pre-calculus/de59e2b0-cofunction3.png)

Since $\sin(\theta) = \dfrac{a}{c}$ and $\cos\left(\dfrac{\pi}{2} - \theta\right) = \dfrac{a}{c}$, then

$$
\sin(\theta) = \cos\left(\dfrac{\pi}{2} - \theta\right)
$$

Similarly, $\cos(\theta) = \dfrac{b}{c}$ and $\ \sin\left(\dfrac{\pi}{2} - \theta\right) = \dfrac{b}{c}$.

Therefore,

$$
\cos(\theta) = \sin\left(\dfrac{\pi}{2} - \theta\right)
$$

Also, $\tan(\theta) = \dfrac{a}{b}$ and $\ \cot\left(\dfrac{\pi}{2} - \theta\right) = \dfrac{a}{b}$.

Therefore,

$$
\tan(\theta) = \cot\left(\dfrac{\pi}{2} - \theta\right)
$$

#### Summary of Cofunction Identities

$\sin(\theta) = \cos\left(\dfrac{\pi}{2} - \theta\right)$

$\csc(\theta) = \sec\left(\dfrac{\pi}{2} - \theta\right)$

$\cos(\theta) = \sin\left(\dfrac{\pi}{2} - \theta\right)$

$\sec(\theta) = \csc\left(\dfrac{\pi}{2} - \theta\right)$

$\tan(\theta) = \cot\left(\dfrac{\pi}{2} - \theta\right)$

$\cot(\theta) = \tan\left(\dfrac{\pi}{2} - \theta\right)$

These identities are called cofunction identities since they show a relationship between sine and cosine and a relationship between tangent and cotangent.

The value of one function at an angle is equal to the value of the cofunction at the complement of the angle.

For example, $\sin(10^{\circ}) = \cos(80^{\circ})$ and $\ \tan\left(\dfrac{\pi}{3}\right) = \cot\left(\dfrac{\pi}{6}\right)$.

This group of identities has been extended to include the reciprocal functions.

### Equivalent Expressions from Symmetry

Now let's discuss some identities that exist due to the symmetrical behaviour of the trigonometric functions.

#### $f(x) = \cos(x)$

The function $f(x) = \cos(x)$ is an even function and is symmetric about the $y$-axis.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/db289e63-cos_even1.png)

This means that $f(-x) = f(x)$; thus, $\cos(-x) = \cos(x)$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/9b072a46-cos_even2.png)

### Equivalent Expressions from Symmetry

#### $f(x) = \sin(x)$

The function $f(x) = \sin(x)$ is an odd function, symmetric about the origin.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/a791979c-sin_odd1.png)

If we reflect $f(x)$ in the $x$-axis, followed by a reflection in the $y$-axis, the image will be the same as $f(x)$.

![Negative f of x equals negative sine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/8ae2aa26-sin_odd2.png)

![Negative sine at negative x represents the reflection of negative sine at x in the y-axis, and is identical to sine at x.](../../../assets/cemc/advanced-functions-and-pre-calculus/17a2c4f5-sin_odd3.png)

This means that $-f(-x) = f(x)$ or $f(-x) = -f(x)$; thus, $\sin(-x) = -\sin(x)$.

#### $f(x) = \tan(x)$

Similarly, the function $f(x) = \tan(x)$ is an odd function, so $\tan(-x) = -\tan(x)$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/cc9a9077-tan_odd1.png)

![Negative tan at x represents the reflection of tan at x in the x-axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/91daadf9-tan_odd2.png)

![Negative tan at negative x represents the reflection of negative tan at x in the y-axis, and is identical to tan at x.](../../../assets/cemc/advanced-functions-and-pre-calculus/d3dd9290-tan_odd3.png)

##### Even Symmetry

$\cos(-\theta) = \cos(\theta)$

$\sec(-\theta) = \sec(\theta)$

##### Odd Symmetry

$\sin(-\theta) = -\sin(\theta)$

$\tan(-\theta) = -\tan(\theta)$

$\csc(-\theta) = -\csc(\theta)$

$\cot(-\theta) = -\cot(\theta)$

We therefore have three more identities that we can use to simplify trigonometric expressions and identify equivalence. From our studies of reciprocal functions, we know $y = \dfrac{1}{f(x)}$ is even if $y = f(x)$ is even and $y = \dfrac{1}{f(x)}$ is odd if $y = f(x)$ is odd. This list of identities has been extended to include the reciprocal trigonometric functions.

### Examples

#### Example 3

Let's consider how these identities along with the cofunction identities can be used to express $\sec\left(\theta - \dfrac{\pi}{2}\right)$ in terms of $\sin(\theta)$. You may wish to try this before proceeding.

??? success "Solution"

    Take a look at this solution. We first use a reciprocal identity, replacing secant with 1 over cosine.

    $$
    \sec\left(\theta - \dfrac{\pi}{2}\right) =\dfrac{1}{\cos\left(\theta - \frac{\pi}{2}\right)}
    $$

    By factoring $-1$ from $\theta - \dfrac{\pi}{2}$, we can use the fact that cosine has even symmetry. That is, $\cos(-x) = \cos(x)$.

    $$
    \begin{align*} \dfrac{1}{\cos\left(\theta - \frac{\pi}{2}\right)}&= \dfrac{1}{\cos\left(-\left(\frac{\pi}{2} - \theta\right)\right)} \\ &= \dfrac{1}{\cos\left(\frac{\pi}{2} - \theta\right)} \end{align*}
    $$

    And finally, using the cofunction identity $\cos(x) = \sin\Big(\dfrac{\pi}{2} - x\Big)$, we can obtain an expression in terms of $\sin(\theta)$.

    $$
    \dfrac{1}{\cos\left(\frac{\pi}{2} - \theta\right)}= \dfrac{1}{\sin(\theta)}
    $$

    Notice that the graph of $y = \sec\left(\theta - \dfrac{\pi}{2}\right)$ can be obtained by translating the graph of $y = \sec(\theta)$ to the right by $\dfrac{\pi}{2}$ units.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/9b9e21cc-sec_translation1.png)

    This results in the graph of $y = \csc(\theta)$, and thus it graphically verifies that $\sec \left(\theta - \dfrac{\pi}{2}\right) = \dfrac{1}{\sin(\theta)}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e4ab58ca-sec_translation2.png)

    Due to the symmetry and periodic nature of trigonometric functions, equivalent trigonometric expressions can be identified or derived using transformations (particularly through reflections and horizontal translations).

## Lesson Part 4

### Examples

#### Example 4

In this next example, we are asked to show graphically that the expression $\cos(\theta + \pi)$ is equivalent to $-\cos(\theta)$.

??? success "Solution"

    We can argue this equivalence by applying transformations to the graph of $y = \cos(\theta)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/282fd2d3-cos_ex4_1.png)

    Consider $f(\theta) = \cos(\theta + \pi)$ and $g(\theta) = -\cos(\theta)$.

    The graph of $y = f(\theta)$ can be obtained by translating the graph of $y = \cos(\theta)$ to the left $\pi$ units.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/cc17f1b1-cos_ex4_2.png)

    The graph of $y = f(\theta)$ is the reflection of the cosine function in the $x$-axis and can therefore be defined by $g(\theta) = - \cos(\theta)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/2dd2c81c-cos_ex4_3.png)

    Thus confirming graphically $\cos(\theta + \pi) = -\cos(\theta)$.

### Expanding on Example 4

We can see that this identity, $\cos(\theta + \pi) = -\cos(\theta)$, supports our understanding of the relationship between a principal angle and its reference or related acute angle.

For an acute angle $0 \lt \theta \lt \dfrac{\pi}{2}$, an angle, $\pi + \theta$, in standard position, has a terminal arm in the third quadrant with a reference angle of $\theta$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/07d5f2c5-unitcircle_ex4_1.png)

For these angles, the cosine function is negative. Thus, $\cos(\pi+\theta) = -\cos(\theta)$.

Similarly, by considering a principal angle in the other two quadrants, related to the reference angle, $\theta$, we have the following.

$$
\cos(\pi - \theta) = -\cos(\theta)
$$

![For acute angle theta, pi minus theta has terminal arm in the second quandrant with a reference angle of theta.](../../../assets/cemc/advanced-functions-and-pre-calculus/0e859813-unitcircle_ex4_2.png)

The cosine function is negative for angles with a terminal arm in the second quadrant.

$$
\cos(2\pi - \theta) = \cos(\theta)
$$

![For acute angle theta, two pi minus theta has terminal arm in the fourth quandrant with a reference angle of theta.](../../../assets/cemc/advanced-functions-and-pre-calculus/f54ef5f5-unitcircle_ex4_3.png)

The cosine function is positive for angles with a terminal arm in the fourth quadrant.

These statements are true for all values of $\theta$. We can validate each statement using transformations. Later in this unit, you will be introduced to compound angle formulas, which can be used to prove these statements algebraically.

Using the relationship between a principal angle and its reference or related acute angle, other identities using sine and tangent ratios can be identified. This list can be extended to include the reciprocal trigonometric ratios.

$$
\sin(\pi - \theta) = \sin(\theta)
$$

$$
\cos(\pi - \theta) = -\cos(\theta)
$$

$$
\tan(\pi - \theta) = -\tan(\theta)
$$

$$
{\color{BrickRed}\csc(\pi - \theta) = \csc(\theta)}
$$

$$
{\color{BrickRed}\sec(\pi - \theta) = -\sec(\theta)}
$$

$$
{\color{BrickRed}\cot(\pi - \theta) = -\cot(\theta)}
$$

$$
\sin(\pi + \theta) = -\sin(\theta)
$$

$$
\cos(\pi + \theta) = -\cos(\theta)
$$

$$
\tan(\pi + \theta) = \tan(\theta)
$$

$$
{\color{BrickRed}\csc(\pi + \theta) = -\csc(\theta)}
$$

$$
{\color{BrickRed}\sec(\pi + \theta) = -\sec(\theta)}
$$

$$
{\color{BrickRed}\cot(\pi + \theta) = \cot(\theta)}
$$

$$
\sin(2\pi - \theta) = -\sin(\theta)
$$

$$
\cos(2\pi - \theta) = \cos(\theta)
$$

$$
\tan(2\pi - \theta) = -\tan(\theta)
$$

$$
{\color{BrickRed}\csc(2\pi - \theta) = -\csc(\theta)}
$$

$$
{\color{BrickRed}\sec(2\pi - \theta) = \sec(\theta)}
$$

$$
{\color{BrickRed}\cot(2\pi - \theta) = -\cot(\theta)}
$$

Due to the periodic nature of trigonometric functions, these functions can be expressed in many equivalent forms. It is best not to memorise all these relationships, but rather determine simplified forms using your basic understanding of the functions, as we will demonstrate in the next example.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 5

### Examples

#### Example 5

Using the techniques discussed in this module to identify equivalent expressions, express $\dfrac{\sin(\pi - x)\cos(\pi + x)\tan(2\pi+x)}{\sec\left(\frac{\pi}{2} + x\right)\csc\left(\frac{3\pi}{2} - x\right)\cot\left(\frac{\pi}{2}-x\right)}$ in terms of $\sin(x)$.

??? success "Solution"

    We will begin by replacing the reciprocal trigonometric functions in the denominator of this expression with their equivalent forms involving the primary trigonometric functions and then simplifying.

    $\dfrac{\sin(\pi - x)\cos(\pi + x)\tan(2\pi+x)}{\sec\left(\frac{\pi}{2} + x\right)\csc\left(\frac{3\pi}{2} - x\right)\cot\left(\frac{\pi}{2}-x\right)} = \dfrac{\sin(\pi - x)\cos(\pi + x)\tan(2\pi + x)}{\color{BrickRed}{\dfrac{1}{\cos\left(\frac{\pi}{2} + x\right)}\dfrac{1}{\sin\left(\frac{3\pi}{2}-x\right)}\dfrac{1}{\tan\left(\frac{\pi}{2}-x\right)}}}$

    $= \sin(\pi - x)\cos(\pi + x)\tan(2\pi+x){\color{BrickRed}\cos\left(\dfrac{\pi}{2}+x\right)\sin\left(\dfrac{3\pi}{2}-x\right)\tan\left(\dfrac{\pi}{2}-x\right)}$

    We can now replace each of the factors in this expression with an equivalent simplified expression.

    To identify a simplified expression for $\sin(\pi - x)$, let $x$ be an acute angle. $\pi - x$ is an angle in the second quadrant with reference angle $x$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/0ade91e9-ex5_1.png)

    $\sin(\pi - x)$ is positive and equal to $\sin(x)$.

    Similarly, $\pi+x$ is in the third quadrant, where cosine is negative.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/55990e83-ex5_2.png)

    So $\cos(\pi+x)=-\cos(x)$.

    Since $2 \pi + x$ is an angle coterminal with $x$, $\tan(2\pi+x)=\tan(x)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e065e3eb-ex5_3.png)

    Using transformations, we can see that the graph obtained by translating the cosine curve left $\dfrac{\pi}{2}$ is the graph of the sine curve reflected in the $x$-axis.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/a732c9b5-ex5_cos1.png)

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/8b9c815e-ex5_cos2.png)

    Thus, $\cos\left(\dfrac{\pi}{2} + x\right)=-\sin(x)$.

    To determine an equivalent expression for $\sin\left(\dfrac{3\pi}{2}-x\right)$, we can factor out the negative coefficient of $x$ from the two terms in the bracket, then use the fact that sine is an odd function, where $\sin(-\theta)=-\sin(\theta)$.

    $$
    \begin{align*} \sin\left(\dfrac{3\pi}{2}-x\right) & = \sin\left(-\left(x - \dfrac{3\pi}{2}\right)\right) \\ & = -\sin\left(x - \dfrac{3\pi}{2}\right) \end{align*}
    $$

    Now, translating the sine curve to the right $\dfrac{3\pi}{2}$ units, we obtain the cosine curve.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e63a189b-ex5_cos3.png)

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/01783058-ex5_cos4.png)

    So we will replace $\sin\left(x - \dfrac{3\pi}{2}\right)$ with $\cos(x)$.

    Using a cofunction identity, we can replace $\tan\left(\dfrac{\pi}{2}-x\right)$ with the equivalent expression, $\cot(x)$.

    Putting this all together, we can modify the full expression as follows.

    $\sin(\pi - x)\cos(\pi + x)\tan(2\pi+x){\cos\left(\dfrac{\pi}{2}+x\right)\sin\left(\dfrac{3\pi}{2}-x\right)\tan\left(\dfrac{\pi}{2}-x\right)}$

    $= \sin(x)(-\cos (x))\tan(x)(-\sin (x))(-\cos (x))(\cot (x))$

    We can now simplify this expression with the help of the quotient identities.

    $\sin(x)(-\cos (x))\tan(x)(-\sin (x))(-\cos (x))(\cot (x))$

    $= {\color{BrickRed}-\sin^2(x)\cos^2(x)\left(\dfrac{\sin(x)}{\cos(x)}\right)\left(\dfrac{\cos(x)}{\sin(x)}\right)}$

    $= -\sin^2(x)\cos^2(x)$

    To obtain an expression in terms of $\sin(x)$, use the Pythagorean identity and replace $\cos^2(x)$ with $1 - \sin^2(x)$.

    $$
    \begin{align*} -\sin^2(x){\color{BrickRed}\cos^2(x)} & = -\sin^2(x){\color{BrickRed}(1-\sin^2(x))} \\ & = \sin^4(x) - \sin^2(x) \end{align*}
    $$

    Therefore, $\dfrac{\sin(\pi - x)\cos(\pi + x)\tan(2\pi+x)}{\sec\left(\frac{\pi}{2} + x\right)\csc\left(\frac{3\pi}{2} - x\right)\cot\left(\frac{\pi}{2}-x\right)} = \sin^4(x) - \sin^2(x) ,\ {\color{BrickRed}x \neq \frac{n}{2}\pi ,\ n \in \mathbb{Z}}$.

    It should be noted that there are non-permissible values of $x$, in this case, where $\sin(x)$ and $\cos(x)$ are equal to $0$.

## Lesson Part 6

### Summary

The ability to simplify trigonometric expressions or identify equivalent forms allows for more efficient problem solving when studying trigonometric relations.

In this module, we have identified many trigonometric identities, some by their definition and others by relationships that exist in the ratios or the graphs of the functions. Here is a list of fundamental identities that you should become familiar with.

**Reciprocal Identities**

$$
\csc(\theta) = \dfrac{1}{\sin(\theta)}
$$

$$
\sec(\theta) = \dfrac{1}{\cos(\theta)}
$$

$$
\cot(\theta) = \dfrac{1}{\tan(\theta)}
$$

**Quotient Identities**

$$
\tan(\theta) = \dfrac{\sin(\theta)}{\cos(\theta)}
$$

$$
\cot(\theta) = \dfrac{\cos(\theta)}{\sin(\theta)}
$$

**Pythagorean Identities**

$$
\sin^2(\theta) + \cos^2(\theta) = 1
$$

$$
1 + \cot^2(\theta) = \csc^2(\theta)
$$

$$
\tan^2(\theta) + 1 = \sec^2(\theta)
$$

**Cofunction Identities**

$$
\sin(\theta) = \cos\left(\frac{\pi}{2}-\theta\right)
$$

$$
\cos(\theta) = \sin\left(\frac{\pi}{2}-\theta\right)
$$

$$
\tan(\theta) = \cot\left(\frac{\pi}{2}-\theta\right)
$$

**Symmetry**

$$
\sin(-\theta) = -\sin(\theta)
$$

$$
\cos(-\theta) = \cos(\theta)
$$

$$
\tan(-\theta) = -\tan(\theta)
$$

**Translations and Reflections**

$$
\sin(\pi - \theta) = \sin(\theta)
$$

$$
\cos(\pi - \theta) = -\cos(\theta)
$$

$$
\tan(\pi - \theta) = -\tan(\theta)
$$

$$
\sin(\pi + \theta) = -\sin(\theta)
$$

$$
\cos(\pi + \theta) = -\cos(\theta)
$$

$$
\tan(\pi + \theta) = \tan(\theta)
$$

$$
\sin(2\pi - \theta) = -\sin(\theta)
$$

$$
\cos(2\pi - \theta) = \cos(\theta)
$$

$$
\tan(2\pi - \theta) = -\tan(\theta)
$$

In the subsequent modules, we will continue to expand our understanding of trigonometric identities. We will identify other strategies used to simplify trigonometric expressions and prove identities. We will then apply this knowledge to assist us in solving more complicated trigonometric equations.

## Exercises

1.  <!-- -->

    a.  Express $\cos{(x)}$ in terms of $\cot{(x)}$ and $\csc{(x)}$.
    b.  Express $\csc{(x)}$ in terms of $\cos{(x)}$ and $\tan{(x)}$.

2.  Simplify each of the following to a single trigonometric ratio, identifying non-permissible values of the variable.

    <!-- -->

    a.  $\sec{(\theta)}-\tan{(\theta)}\sin{(\theta)}$
    b.  $(\csc{(\theta)}+\cot{(\theta)})(\cos{(\theta)}-1)$
    c.  $\dfrac{\tan{(x)}+\cot{(x)}}{\csc{(x)}}$
    d.  $\dfrac{\sin{(\theta)}+\tan{(\theta)}}{1+\sec{(\theta)}}$

3.  Without using a calculator, determine the value of $\theta$, where $\theta$ is an acute angle.

    <!-- -->

    a.  $\sin{(\theta)}=\cos{\left(15^{\circ}\right)}$
    b.  $\cos{\left(\frac{7\pi}{12}\right)}=-\cos{(\theta)}$
    c.  $\tan{\left(\frac{\pi}{7}\right)}=\cot{(\theta)}$
    d.  $\csc{(\theta)}=\sec{\left(\frac{2\pi}{5}\right)}$
    e.  $\cot{\left(\frac{11\pi}{14}\right)}=-\tan{(\theta)}$

4.  Without using a calculator, determine all possible values of $x$, where $0\leq x \leq 2\pi$.

    <!-- -->

    a.  $\cos{(x)}=\cos{\left(\frac{10\pi}{9}\right)}$
    b.  $\csc{\left(\frac{13\pi}{12}\right)}=-\csc{(x)}$
    c.  $\sin{\left(\frac{3\pi}{5}\right)}=\cos{(x)}$
    d.  $\cot{(x)}=\cot{\left(-\frac{2\pi}{7}\right)}$
    e.  $\sec{\left(\frac{\pi}{12}\right)}=-\csc{(x)}$

5.  Using symmetry and transformations determine an equivalent expression, involving a single trigonometric function, for the six trigonometric functions of $\left(\frac{3\pi}{2}-x\right)$.

6.  Express each as a single trigonometric function of $\theta$ only.

    <!-- -->

    a.  $\cos{(\pi +\theta)}$
    b.  $\sin{(3\pi-\theta)}$
    c.  $\csc{(\frac{\pi}{2}+\theta)}$
    d.  $\cot{(-\frac{3\pi}{2}-\theta)}$

7.  Simplify.

    <!-- -->

    a.  $\cos{(-\theta)}+\cos{(180^{\circ}-\theta)}-\cos{(180^{\circ}+\theta)}$
    b.  $\dfrac{\cos{(\pi + x)}+\sin{(\pi-x)}}{\sin{(2\pi - x)}-\cos{(\pi-x)}}$
    c.  $\sin{(\pi+x)}\cos{\left(\frac{\pi}{2}-x\right)}-\cos{(\pi+x)}\sin{\left(x+\frac{3\pi}{2}\right)}$
    d.  $\dfrac{\cos{(-x)}\sin{\left(\frac{\pi}{2}-x\right)}+\cos{\left(\frac{3\pi}{2}-x\right)}\csc{(-x)}}{\sin{\left(\frac{\pi}{2}+x\right)}-\cos{\left(x-\frac{\pi}{2}\right)}+\sin{\left(\frac{3\pi}{2}-x\right)}}$

8.  Given $\sin(x+\frac{3\pi}{2})=\frac{2}{3}$ where $\pi \lt x \lt \frac{3\pi}{2}$, determine the exact value of $\sin(x)$.

9.  Determine a value for $\theta$ that satisfies $\sin{(2\theta-\frac{\pi}{3})}=\cos{(\frac{5\pi}{4} - 3\theta)}$

10. <!-- -->

    a.  Given $\alpha+\beta=\frac{\pi}{2}$, show that $\sin{(\alpha)}\cos{(\beta)}-1=\cos{(\pi-\alpha)}\sin{(\pi-\beta)}$.
    b.  Given $\alpha+\beta=\pi$, show that $2-2\sin{(\alpha)}\sin{(\beta)}=\cos^2{(\alpha)} + \cos^2{(\beta)}$.

??? success "Answers"

    1.  Answers may vary.

        <!-- -->

        a.  $\dfrac{\cot{(x)}}{\csc{(x)}}$
        b.  $\dfrac{1}{\cos{(x)}\tan{(x)}}$

    2.  <!-- -->

        a.  $\cos{(\theta)}, \theta \neq \frac{\pi}{2}+n\pi, n\in\mathbb{Z}$
        b.  $-\sin{(x)}, x\neq n\pi, n\in\mathbb{Z}$
        c.  $\sec{(x)}, x\neq \frac{n\pi}{2}, n\in\mathbb{Z}$
        d.  $\sin{(\theta)}, \theta \neq \frac{\pi}{2}+n\pi$ and $\theta \neq \pi + 2\pi n, n\in\mathbb{Z}$

    3.  <!-- -->

        a.  $75^\circ$
        b.  $\frac{5\pi}{12}$
        c.  $\frac{5\pi}{14}$
        d.  $\frac{\pi}{10}$
        e.  $\frac{2\pi}{7}$

    4.  <!-- -->

        a.  $\frac{8\pi}{9}, \frac{10\pi}{9}$
        b.  $\frac{\pi}{12}, \frac{11\pi}{12}$
        c.  $\frac{\pi}{10}, \frac{19\pi}{10}$
        d.  $\frac{5\pi}{7}, \frac{12\pi}{7}$
        e.  $\frac{17\pi}{12}, \frac{19\pi}{12}$

    5.  <!-- -->

        a.  $\sin{\left(\frac{3\pi}{2}-x\right)} = -\cos{(x)}$
        b.  $\cos{\left(\frac{3\pi}{2}-x\right)} = -\sin{(x)}$
        c.  $\tan{\left(\frac{3\pi}{2}-x\right)} = \cot{(x)}$
        d.  $\csc{\left(\frac{3\pi}{2}-x\right)} = -\sec{(x)}$
        e.  $\sec{\left(\frac{3\pi}{2}-x\right)} = -\csc{(x)}$
        f.  $\cot{\left(\frac{3\pi}{2}-x\right)} = \tan{(x)}$

    6.  <!-- -->

        a.  $-\cos{(\theta)}$
        b.  $\sin{(\theta)}$
        c.  $\sec{(\theta)}$
        d.  $\tan{(\theta)}$

    7.  <!-- -->

        a.  $\cos{(\theta)}$
        b.  $-1$
        c.  $-1$
        d.  $-\dfrac{ \cos^{2}\!{(x)} + 1 }{ \sin{(x)} }$

    8.  $-\frac{\sqrt{5}}{3}$

    9.  Answers may vary; one possible answer is $\frac{5\pi}{12}$

    10. <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Non-permissible values: $\sec{(\theta)}$ is undefined when $\cos{(\theta)}=0$ so $\theta \neq \frac{\pi}{2}+n\pi, n\in\mathbb{Z}$.

            To simplify,

            $$
            \begin{align*} &~ \sec{(\theta)}-\tan{(\theta)}\sin{(\theta)} \\ =&~ \dfrac{1}{\cos{(\theta)}}-\dfrac{\sin{(\theta)}}{\cos{(\theta)}}\sin{(\theta)} \\ =&~ \dfrac{1-\sin^2{(x)}}{\cos{(x)}} \\ =&~ \dfrac{\cos^2{(x)}}{\cos{(x)}} \\ =&~ \cos{(x)} \end{align*}
            $$

        b.  Non-permissible values: $\csc{(\theta)}$ and $\cot{(\theta)}$ are undefined when $\sin{(\theta)}=0$ so $\theta \neq n\pi, n\in\mathbb{Z}$.

            To simplify,

            $$
            \begin{align*} &~ \Big( \csc{(\theta)}+\cot{(\theta)} \Big) \Big( \cos{(\theta)}-1 \Big) \\ =&~ \left(\dfrac{1}{\sin{(\theta)}} + \dfrac{\cos{(\theta)}}{\sin{(\theta)}}\right) \Big( \cos{(\theta)}-1 \Big)\\ =&~ \dfrac{\left(1+\cos{(\theta)}\right)\left(\cos{(\theta)}-1\right)}{\sin{(\theta)}} \\ =&~ \dfrac{\cos^2{\theta} - 1}{\sin{(\theta)}} \\ =&~ \dfrac{-\sin^2{\theta}}{\sin{(\theta)}} \\ =&~ -\sin{(\theta)} \\ \end{align*}
            $$

        c.  Non-permissible values: $\tan{(x)}$ is undefined when $\cos{(x)}=0$ so $x \neq \frac{\pi}{2}+n\pi, n\in\mathbb{Z}$.

            $\cot{(x)}$ is undefined when $\sin{(x)}=0$ so $x \neq n\pi, n\in\mathbb{Z}$. The denominator, $\csc{(x)}$, will never equal $0$.

            Therefore, $x\neq \frac{n\pi}{2}, n\in\mathbb{Z}$.

            To simplify,

            $$
            \begin{align*} &~ \frac{\tan{(x)}+\cot{(x)}}{\csc{(x)}} \\ =&~ \dfrac{\tfrac{\sin{(x)}}{\cos{(x)}}+\tfrac{\cos{(x)}}{\sin{(x)}}}{\tfrac{1}{\sin{(x)}}}\\ =&~ \dfrac{\sin^2{(x)} + \cos^2{(x)}}{\cos{(x)}\cancel{\sin{(x)}}}\times \dfrac{\cancel{\sin{(x)}}}{1} \\ =&~ \frac{1}{\cos{(x)}} \\ =&~ \sec{(x)} \end{align*}
            $$

        d.  Non-permissible values: $\tan{(\theta)}$ and $\sec{(\theta)}$ are undefined when $\cos{(\theta)}=0$ so $x \neq \frac{\pi}{2}+n\pi, n\in\mathbb{Z}$. $\sec{(\theta)}\neq -1$ so $\theta \neq \pi + 2\pi n, n\in\mathbb{Z}$.

            Therefore, $\theta \neq \frac{\pi}{2}+n\pi$ and $\theta \neq \pi + 2\pi n, n\in\mathbb{Z}$.

            To simplify:

            $$
            \begin{align*} &~ \frac{\sin{(\theta)}+\tan{(\theta)}}{1+\sec{(\theta)}} \\ =&~ \dfrac{\left(\sin{(\theta)}+\tfrac{\sin{(\theta)}}{\cos{(\theta)}}\right)\times\cos{(\theta)}}{\left(1+\tfrac{1}{\cos{(\theta)}}\right)\times\cos{(\theta)}} \\ =&~ \frac{\sin{(\theta)}\cos{(\theta)}+\sin{(\theta)}}{\cos{(\theta)}+1} \\ =&~ \frac{\sin{(\theta)}\cancel{(\cos{(\theta)}+1)}}{\cancel{\cos{(\theta)}+1}} \\ =&~ \sin{(\theta)} \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\cos{\left(\frac{10\pi}{9}\right)}=\cos{\left(\pi +\frac{\pi}{9}\right)}=-\cos{\left(\frac{\pi}{9}\right)}$ and $\cos{\left(\pi -\frac{\pi}{9}\right)}=-\cos{\left(\frac{\pi}{9}\right)}$, so $x=\frac{8\pi}{9}$. The original angle $\frac{10\pi}{9}$ is in the given domain. Therefore, $x=\frac{8\pi}{9}$ or $x=\frac{10\pi}{9}$.

        b.  $\csc{\left(\frac{13\pi}{12}\right)}=\csc{\left(\pi + \frac{\pi}{12}\right)}=-\csc{\left(\frac{\pi}{12}\right)}$ so $x=\frac{\pi}{12}$.

            Since $\csc{\left(\pi - \frac{\pi}{12}\right)}=\csc{\left(\frac{\pi}{12}\right)}$ then $x=\frac{11\pi}{12}$. Therefore $x=\frac{\pi}{12}$ or $x=\frac{11\pi}{12}$.

        c.  Using a cofunction identity and symmetry,

            $$
            \sin{\left(\frac{3\pi}{5}\right)} = \cos{\left(\frac{\pi}{2}-\frac{3\pi}{5}\right)}=\cos{\left(-\frac{\pi}{10}\right)}=\cos{\left(\frac{\pi}{10}\right)}
            $$

            Therefore, $x=\frac{\pi}{10}$ or $x=2\pi-\frac{\pi}{10}=\frac{19\pi}{10}$ (which is co-terminal to $-\frac{\pi}{10}$).

        d.  First, $x=2\pi-\frac{2\pi}{7}=\frac{12\pi}{7}$, an angle co-terminal to $-\frac{2\pi}{7}$. By symmetry, $\cot{\left(-\frac{2\pi}{7}\right)} = -\cot{\left(\frac{2\pi}{7}\right)}$, and $\cot{\left(\pi-\frac{2\pi}{7}\right)} = -\cot{\left(\frac{2\pi}{7}\right)}$, so $x=\frac{5\pi}{7}$. Therefore, $x=\frac{5\pi}{7}$ or $x=\frac{12\pi}{7}$.

        e.  Using a cofunction identity,

            $$
            \sec{\left(\frac{\pi}{12}\right)} = \csc{\left(\frac{\pi}{2}-\frac{\pi}{12}\right)}=\csc{\left(\frac{5\pi}{12}\right)}
            $$

            so $-\csc{(x)}=\csc{\left(\frac{5\pi}{12}\right)}$ or $\csc{(x)}=-\csc{\left(\frac{5\pi}{12}\right)}$.

            Now, $\csc{\left(\pi+\frac{5\pi}{12}\right)}=-\csc{\left(\frac{5\pi}{12}\right)}$ and $\csc{\left(2\pi-\frac{5\pi}{12}\right)}=-\csc{\left(\frac{5\pi}{12}\right)}$.

            Therefore, $x=\frac{17\pi}{12}$ or $x=\frac{19\pi}{12}$.

    5.  There is no solution provided for this question.

    6.  Methods may vary.

        <!-- -->

        a.  The cosine function translated to the left $\pi$ units is equivalent to the cosine function reflected in the $x$-axis so $\cos{(\pi +\theta)}=-\cos{(\theta)}$. Alternately, if $\theta$ is an acute angle, the angle $\pi +\theta$ has a reference angle $\theta$ and a terminal arm in the third quadrant so $\cos{(\pi +\theta)}=-\cos{(\theta)}$.

        b.  Since the sine function is an odd function,

            $$
            \begin{align*} &~ \sin{(3\pi-\theta)} \\ =&~ \sin{\Big(-(\theta-3\pi)\Big)} \\ =&~-\sin{\left(\theta-3\pi\right)} \end{align*}
            $$

            Reflecting the sine function in the $x$-axis and translating right $3\pi$ units gives $\sin{\left( \theta \right)}$.

            Alternatively, using translation and reflection identities, $\sin{\left(3\pi-\theta\right)} = \sin{\left(\pi+2\pi-\theta\right)}$. Letting $x = 2\pi-\theta$,

            $$
            \begin{align*} &~ \sin{\left(\pi+2\pi-\theta\right)} \\ =&~ \sin{\left(\pi+x\right)}\\ =&~ -\sin{\left(x\right)}\\ =&~ -\sin{\left(2\pi-\theta\right)} \\ =&~ -\Big(-\sin{(\theta)}\Big) \\ =&~ \sin{(\theta)} \end{align*}
            $$

        c.  Translating the cosecant function, $y=\csc{(\theta)}$, left $\frac{\pi}{2}$ units results in a graph equivalent to $y=\sec{(\theta)}$. Thus, $\csc{(\frac{\pi}{2}+\theta)}=\sec{(\theta)}$.

        d.  Since the cotangent function is odd,

            $$
            \begin{align*} &~ \cot{\left(-\tfrac{3\pi}{2}-\theta \right)} \\ =&~ \cot{\Big(-\left(\tfrac{3\pi}{2}+\theta\right)\Big)} \\ =&~ -\cot{\left(\tfrac{3\pi}{2}+\theta\right)} \end{align*}
            $$

            Reflecting the cotangent function in the $x$-axis and translating left $\frac{3\pi}{2}$ units gives $\tan{\left(\theta\right)}$.

    7.  There is no solution provided for this question.

    8.  The sine function translated $\frac{3\pi}{2}$ units left is equivalent to the cosine function reflected in the $x$-axis so $\sin(x+\frac{3\pi}{2})= -\cos{(x)}$. Thus, $\cos{(x)} = -\frac{2}{3}$.

        ![](../../../assets/cemc/advanced-functions-and-pre-calculus/33fb8731-solution8.png)

        Using the diagram and the Pythagorean Theorem, $\sin{(x)} = -\dfrac{\sqrt{3^2-2^2}}{3} = -\dfrac{\sqrt{5}}{3}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Given $\alpha+\beta=\frac{\pi}{2}$, then $\beta=\frac{\pi}{2}-\alpha$.

            $$
            \begin{align*} L.S. &=~ \sin{(\alpha)}\cos{(\beta)}-1 \\ &=~ \sin{(\alpha)}\cos{\left(\frac{\pi}{2}-\alpha\right)}-1 \\ &=~ \sin{(\alpha)}\sin{(\alpha)} - 1 \\ &=~ \sin^2{(\alpha)} -1 \\ &=~ -\cos^2{(\alpha)} \end{align*}
            $$

            $$
            \begin{align*} R.S. &=~ \cos{(\pi-\alpha)}\sin{(\pi-\beta)} \\ &=~ -\cos{(\alpha)}\sin{(\beta)} \\ &=~ -\cos{(\alpha)}\sin{\left(\frac{\pi}{2}-\alpha\right)} \\ &=~ -\cos{(\alpha)}\cos{(\alpha)} \\ &=~ -\cos^2{(\alpha)} \end{align*}
            $$

            $\because L.S. = R.S. ~ \therefore \sin{(\alpha)}\cos{(\beta)}-1=\cos{(\pi-\alpha)}\sin{(\pi-\beta)}$.

        b.  Given $\alpha+\beta=\pi$ then $\beta=\pi-\alpha$.

            $$
            \begin{align*} L.S. &=~ 2-2\sin{(\alpha)}\sin{(\beta)} \\ &=~ 2-2\sin{(\alpha)}\sin{(\pi-\alpha)} \\ &=~ 2-2\sin{(\alpha)}\sin{(\alpha)} \\ &=~ 2-2\sin^2{(\alpha)} \end{align*}
            $$

            $$
            \begin{align*} R.S. &=~ \cos^2{(\alpha)} + \cos^2{(\beta)} \\ &=~ 1-\sin^2{(\alpha)} + 1-\sin^2{(\beta)} \\ &=~ 2-\sin^2{(\alpha)} -\sin^2{(\beta)} \\ &=~ 2-\sin^2{(\alpha)} -\sin^2{(\pi-\alpha)} \\ &=~ 2-\sin^2{(\alpha)} -\sin^2{(\alpha)}\\ &=~ 2-2\sin^2{(\alpha)} \end{align*}
            $$

            $\because L.S. = R.S. ~ \therefore 2-2\sin{(\alpha)}\sin{(\beta)}=\cos^2{(\alpha)} + \cos^2{(\beta)}$.
