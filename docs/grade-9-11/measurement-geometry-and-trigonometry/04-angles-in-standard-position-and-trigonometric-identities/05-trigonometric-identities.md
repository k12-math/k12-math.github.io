---
title: "Lesson 5: Trigonometric Identities"
source: "https://courseware.cemc.uwaterloo.ca/46/162/assignments/1250"
course: "Measurement, Geometry, and Trigonometry"
---

# Lesson 5: Trigonometric Identities

## Let's Start Thinking

### What Are Mathematical Identities?

!!! info ""

    A mathematical statement that is true regardless of what value is substituted for the variable is called an **identity**.

Identities are powerful facts that enable us to simplify expressions or represent them in a different way to highlight concepts.

The equation $3x+5x=8x$ is an identity statement, since no matter what value is substituted for $x$, the expressions on the left side and right sides of the equal sign will always result in the same value.

For example, for the expression on the left side, $3x+5$, if $x=2$,

$$
\begin{align*} \text{LS} &=3 x+5 x \\ &=3(2)+5(2) \\ &=6+10 \\ &=16 \end{align*}
$$

Notice that we did not simplify the first line to $8x$ because that is a fact we are trying to verify. We evaluated the expression as it was written using proper order of operations.

On the right side, the expression is $8x$, so substituting $x=2$ here, we also get $16$.

$$
\begin{align*} \text{RS}&=8x\\ &=8\left(2\right)\\ &=16 \end{align*}
$$

Substituting some values is a good problem-solving strategy to test whether or not a statement may be an identity.

But beware! Substituting some example values is not enough to show that a statement is true for all possible values of $x$. Algebra must be used to show that an identity is always true.

In this lesson, we will learn how to verify or prove identity statements involving trigonometric operations.

So what is the difference between an identity and a known identity?

The short answer is the algebra.

Let's look at whether or not these two equations are identity statements: **$\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$** and **$\cos\left(\theta\right)=\sin\left(\theta\right)$**.

**Is $\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$ an identity statement?**

For the first one, **$\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$** may look familiar, so maybe it is an identity, but we need to verify this.

Note: $\sin(\theta)$ can be written as the ratio $\dfrac{y}{r}$.

$\begin{aligned} \text{LS}&=\csc\left(\theta\right)\\ &=\dfrac{r}{y} \end{aligned}$

$\begin{aligned} \text{RS}&=\dfrac{1}{\sin\left(\theta\right)}\\ &=1\div\dfrac{y}{r} \\ &=1\times\dfrac{r}{y}\\ &=\dfrac{r}{y} \end{aligned}$

For $y\neq0$, the $\text{LS}$ and $\text{RS}$ expressions are the same for all values of $\theta$, so $\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$ is an identity.

**Is $\cos\left(\theta\right)=\sin\left(\theta\right)$ an identity statement?**

$\begin{aligned} \text{LS}&=\cos\left(\theta\right)\\ &=\dfrac{x}{r} \end{aligned}$

$\begin{aligned} \text{RS}&=\sin\left(\theta\right)\\ &=\dfrac{y}{r} \end{aligned}$

The $\text{LS}$ and $\text{RS}$ expressions are not the same since they have different numerators.

These ratios would be equal when a point on the terminal arm have equal $x$ and $y$-coordinates, for example, in Quadrant Ⅰ when $\theta$ is $45^\circ$ or Quadrant Ⅲ when $\theta$ is $225^\circ$. They would be equal only when $x=y$ or $\theta =45^\circ+180^\circ n,n\in\mathbb{Z}$.

Therefore, $\cos\left(\theta\right)=\sin\left(\theta\right)$ is not an identity. It is an equation that is true for some specific values of $\theta$, but not for all values of $\theta$.

!!! abstract "Lesson goals"

    <!-- -->

    -   Develop and identify the Pythagorean, quotient, and reciprocal identities.
    -   Identify and apply strategies to prove trigonometric identities.

### Try This 1

Prove that $1=\sin\left(\theta\right)\cot\left(\theta\right)\sec\left(\theta\right)$.

### Try This 2 — For Extension: Visualizing Six Trig Ratios

The point $P\left(\cos\left(\theta\right),\sin\left(\theta\right)\right)$ is on the terminal arm of the acute angle $\theta$ in standard position and the point $O$ is the origin. The line perpendicular to $OP$ at $P$ has an $x$-intercept at $A$ and a $y$-intercept at $B$.

<!-- -->

a.  Explain why $\triangle OCP \sim \triangle BPO$.
b.  Determine expressions for the lengths $BP$ and $BO$ in terms of $\theta$.
c.  Explain why $\triangle OCP \sim \triangle OPA$.
d.  Determine expressions for the lengths $PA$ and $OA$ in terms of $\theta$.

![Point P is on the unit circle. Angle BPO is 90 degrees. A right angle is made at C by drawing a vertical line from P to the x-axis.](../../../assets/cemc/measurement-geometry-and-trigonometry/b2b9cb82-try-this-extension.svg)

## Fundamental Trigonometric Identities

### Reciprocal Identities

We have already been introduced to the reciprocal identities.

!!! info ""

    Recall

    $\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$

    $\sec\left(\theta\right)=\dfrac{1}{\cos\left(\theta\right)}$

    $\cot\left(\theta\right)=\dfrac{1}{\tan\left(\theta\right)}$

We can use these identities as trigonometric facts.

Note: Restrictions on the domain of $\theta$ apply to many trigonometric identities. For example, when $\sin\left(\theta\right)=0$,$\csc\left(\theta\right)$ would be undefined, so the identity $\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$ is true when the value of $\theta$ is not an integer multiple of $180^\circ$. In other words,

$$
\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)},\theta\neq 180^\circ n,n\in \mathbb{Z}
$$

!!! info ""

    It is implied that a trigonometric identity is only true for values of $\theta$ where the expressions on both sides of the equation are defined.

    In this lesson, restrictions on the domain of $\theta$ will not be stated explicitly.

### Quotient Identities

We can manipulate and combine identities to make some new identities, thus building our set of mathematical facts.

For example, we previously learned that $\tan\left(\theta\right)=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$ and $\cot\left(\theta\right)=\dfrac{1}{\tan\left(\theta\right)}$. Since both of these identities involve $\tan\left(\theta\right)$, we will combine these to make a new identity. Let's begin with the reciprocal identity.

$$
\begin{align*} \cot (\theta)=\dfrac{1}{\tan (\theta)} \end{align*}
$$

Instead of dividing by $\tan\left(\theta\right)$, we can rewrite the fraction using the quotient identity.

$$
\begin{align*} \dfrac{1}{\tan (\theta)}=1 \div \dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)} \end{align*}
$$

Multiplying by the reciprocal, the expression simplifies:

$$
\begin{align*} 1 \div \frac{\sin (\theta)}{\cos (\theta)} &=1 \times \frac{\cos (\theta)}{\sin (\theta)} \\ &=\frac{\cos (\theta)}{\sin (\theta)} \end{align*}
$$

And we have now proven or developed a new identity.

This can be summarized in the following way:

$$
\cot\left(\theta\right)
$$

$$
=\dfrac{1}{\tan\left(\theta\right)}
$$

Reciprocal identity

$$
=1 \div \dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}
$$

Substitute quotient identity

$$
=1 \times \dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}
$$

Multiply by the reciprocal

$$
=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}
$$

Simplify

Therefore, ​$\cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$.

!!! info ""

    **Quotient Identities**

    $\tan\left(\theta\right)=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$

    $\cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$

The two quotient identities for $\tan\left(\theta\right)$ and $\cot\left(\theta\right)$ get their names from the fact that each can be expressed as a quotient of the sine and cosine operations.

### Proving Identities

!!! info ""

    Math in Action

    New mathematical identities can be developed or proven by beginning with a known identity and using algebra to find an equivalent equation.

Here is another example of developing a new version of an identity.

Let's begin with a reciprocal identity.

$$
\sec\left(\theta\right)
$$

$$
=\dfrac{1}{\cos\left(\theta\right)}
$$

Reciprocal identity

$$
\dfrac{1}{\sec\left(\theta\right)}
$$

$$
=\cos\left(\theta\right)
$$

Find reciprocal of both sides of equation (the equation still holds)

Therefore, ​​​​​$\cos\left(\theta\right)=\dfrac{1}{\sec\left(\theta\right)}$ is a variation of a reciprocal identity.

This makes sense that if secant is the reciprocal of cosine, then cosine is the reciprocal of secant.

### Check Your Understanding 1

#### Question

Which of the following expressions are equivalent to $\cos(\theta)$?

<!-- -->

a.  $\sin (\theta) \times \cot (\theta)$
b.  $\dfrac{1}{\csc (\theta)}$
c.  $\dfrac{1}{\sec (\theta)}$
d.  $\dfrac{\sin (\theta)}{\tan (\theta)}$

??? success "Answer"

    <!-- -->

    a.  Yes\. $\sin (\theta) \times \cot (\theta)=\cos(\theta)$
    b.  No\. $\dfrac{1}{\csc (\theta)} \ne \cos(\theta)$
    c.  Yes\. $\dfrac{1}{\sec (\theta)}=\cos(\theta)$
    d.  Yes\. $\dfrac{\sin (\theta)}{\tan (\theta)} = \cos(\theta)$

    **Feedback**

    <!-- -->

    a.  Yes\. $\sin (\theta) \times \cot (\theta)=\cos(\theta)$\
        This can be derived from the quotient identity, $\cot (\theta)=\dfrac{\cos (\theta)}{\sin (\theta)}$.
    b.  No\. $\dfrac{1}{\csc (\theta)} \ne \cos(\theta)$\
        $\dfrac{1}{\csc (\theta)}=1 \div \dfrac{1}{\sin (\theta)}=\sin (\theta) \neq \tan (\theta)$.
    c.  Yes\. $\dfrac{1}{\sec (\theta)}=\cos(\theta)$\
        This can be derived from the reciprocal identity, $\sec (\theta)=\dfrac{1}{\cos (\theta)}$.
    d.  Yes\. $\dfrac{\sin (\theta)}{\tan (\theta)} = \cos(\theta)$\
        This can be derived from the quotient identity, $\tan (\theta)=\dfrac{\sin (\theta)}{\cos (\theta)}$.

### Sine, Cosine, and the Unit Circle

Since $P\left(\cos\left(\theta\right),\sin\left(\theta\right)\right)$ is a point on the unit circle $x^2+y^2=1$, for an angle $\theta$ in standard position, $\cos^2\left(\theta\right)+\sin^2\left(\theta\right)=1$.

![The right triangle is formed by drawing a vertical line segment from P to the x-axis. The terminal arm passing through point P makes up the third side of the triangle.](../../../assets/cemc/measurement-geometry-and-trigonometry/00e65f9b-pythagorean-identity.svg)

This is another fundamental identity we will be using in this lesson. It gets its name from the right triangle in the image.

!!! info ""

    Pythagorean Identity

    $$
    \cos^2\left(\theta\right)+\sin^2\left(\theta\right)=1
    $$

### Check Your Understanding 2

#### Question — Version 1

Which of the following expressions are equivalent to $\csc^2(\theta)$?

!!! info ""

    Recall

    $\csc^2(\theta) = (\csc(\theta)^2)$

<!-- -->

a.  $\dfrac{1}{\sin (\theta)}$
b.  $\dfrac{1}{\sin ^{2}(\theta)}$
c.  $1-\sec ^{2}(\theta)$
d.  $\dfrac{1}{\cos ^{2}(\theta)}$

#### Answer — Version 1

<!-- -->

1.  No\. $\dfrac{1}{\sin (\theta)} \ne \csc^2(\theta)$
2.  Yes\. $\dfrac{1}{\sin ^{2}(\theta)} = \csc^2(\theta)$
3.  No\. $1-\sec ^{2}(\theta)\ne \csc^2(\theta)$
4.  No\. $\dfrac{1}{\cos ^{2}(\theta)}\ne \csc^2(\theta)$

#### Feedback — Version 1

<!-- -->

1.  No\. $\dfrac{1}{\sin (\theta)} \ne \csc^2(\theta)$\
    $\dfrac{1}{\sin (\theta)}=\csc (\theta) \neq \csc ^{2}(\theta)$.
2.  Yes\. $\dfrac{1}{\sin ^{2}(\theta)} = \csc^2(\theta)$\
    This can be derived from the reciprocal identity, $\csc (\theta)=\dfrac{1}{\sin (\theta)}$.
3.  No\. $1-\sec ^{2}(\theta)\ne \csc^2(\theta)$\
    $1-\sec ^{2}(\theta)=1-\dfrac{1}{\cos ^{2}(\theta)}=\dfrac{\cos ^{2}(\theta)-1}{\cos ^{2}(\theta)}=\dfrac{-\sin ^{2}(\theta)}{\cos ^{2}(\theta)}=-\tan ^{2}(\theta) \neq \csc ^{2}(\theta)$.
4.  No\. $\dfrac{1}{\cos ^{2}(\theta)}\ne \csc^2(\theta)$\
    $\dfrac{1}{\cos ^{2}(\theta)}=\sec ^{2}(\theta) \neq \csc ^{2}(\theta)$.

#### Question — Version 2

Which of the following expressions are equivalent to $\tan^2(\theta)$?

!!! info ""

    Recall

    $\tan^2(\theta) = (\tan(\theta)^2)$

<!-- -->

a.  $\dfrac{\sin^2 (\theta)}{\cos^2 (\theta)}$
b.  $\dfrac{1}{\cot ^{2}(\theta)}$
c.  $1-\sec ^{2}(\theta)$
d.  $\dfrac{\cos ^{2}(\theta)}{\sin ^{2}(\theta)}$

#### Answer — Version 2

<!-- -->

1.  Yes\. $\dfrac{\sin^2 (\theta)}{\cos^2 (\theta)} = \tan^2(\theta)$
2.  Yes\. $\dfrac{1}{\cot ^{2}(\theta)} = \tan^2(\theta)$
3.  No\. $1-\sec ^{2}(\theta)\ne \tan^2(\theta)$
4.  No\. $\dfrac{\cos ^{2}(\theta)}{\sin ^{2}(\theta)} \ne \tan^2(\theta)$

#### Feedback — Version 2

<!-- -->

1.  Yes\. $\dfrac{\sin^2 (\theta)}{\cos^2 (\theta)} = \tan^2(\theta)$\
    This can be derived from the quotient identity, $\tan (\theta)=\dfrac{\sin (\theta)}{\cos (\theta)}$.
2.  Yes\. $\dfrac{1}{\cot ^{2}(\theta)} = \tan^2(\theta)$\
    This can be derived from the reciprocal identity, $\cot (\theta)=\dfrac{1}{\tan (\theta)}$.
3.  No\. $1-\sec ^{2}(\theta)\ne \tan^2(\theta)$\
    $1-\sec ^{2}(\theta)=1-\dfrac{1}{\cos ^{2}(\theta)}=\dfrac{\cos ^{2}(\theta)-1}{\cos ^{2}(\theta)}=\dfrac{-\sin ^{2}(\theta)}{\cos ^{2}(\theta)}=-\tan ^{2}(\theta) \neq \tan ^{2}(\theta)$.
4.  No\. $\dfrac{\cos ^{2}(\theta)}{\sin ^{2}(\theta)} \ne \tan^2(\theta)$\
    $\tan ^{2}(\theta)=\dfrac{\sin ^{2}(\theta)}{\cos ^{2}(\theta)} \neq \dfrac{\cos ^{2}(\theta)}{\sin ^{2}(\theta)}$.

## Proving Trigonometric Identities

### Fundamental Trigonometric Identities

In the previous section, we discussed three sets of fundamental trigonometric identities. We will rely on these facts to help us to prove other identities in this section.

!!! info ""

    Pythagorean Identity

    $$
    \cos^2\left(\theta\right)+\sin^2\left(\theta\right)=1
    $$

!!! info ""

    Quotient Identities

    $$
    \tan\left(\theta\right)=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}
    $$

    $$
    \cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}
    $$

!!! info ""

    Reciprocal Identities

    $$
    \csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}
    $$

    $$
    \sec\left(\theta\right)=\dfrac{1}{\cos\left(\theta\right)}
    $$

    $$
    \cot\left(\theta\right)=\dfrac{1}{\tan\left(\theta\right)}
    $$

### Proving Identities

!!! info ""

    Math in Action

    New mathematical identities can be proven by showing one expression is algebraically equivalent to a second expression or by showing that two expressions are algebraically equivalent to a third expression.

There are three basic steps to a formal mathematical proof of an identity.

#### Steps to a Proof

<!-- -->

1.  Start with two distinct expressions, clearly labelled Left Side and Right Side.\
    The equality is what we will be attempting to prove, so it is essential that we start with the two sides separate and use our knowledge to build the bridge between them.
2.  Use Pythagorean, quotient, and reciprocal identities (if they apply) and algebra to write equivalent expressions for one or both sides of the proof.\
    Notice that it says we might be able to do all of the work on just one side of the proof. Sometimes, we might get stuck on one side, and so we do have the option of working on the other side and maybe make some new insights. The great thing about proof questions is that you are given the answer.
3.  The proof is complete when the Left Side and Right Side are both equal to the same expression.

### Try This 1 Revisited

!!! info ""

    Prove that $1=\sin\left(\theta\right)\cot\left(\theta\right)\sec\left(\theta\right)$.

??? success "Solution"

    Previously, we talked about the steps needed to prove an identity. Let's see how this works with an example.

    We set up the structure of our proof.

    $$
    \text{LS}=1
    $$

    $$
    \text{RS}=\sin\left(\theta\right)\cot\left(\theta\right)\sec\left(\theta\right)
    $$

    The physical separation is to remind us that this is not an equation, so we cannot do things like add $5$ to both sides. We can only work with one expression at a time.

    Since there is more stuff on the right side, we will begin there. It is generally easier to simplify an expression than to try to make one more complicated.

    $$
    \text{RS}=\sin\left(\theta\right)\cot\left(\theta\right)\sec\left(\theta\right)
    $$

    We can replace the factor $\cot\left(\theta\right)$ using

    <!-- -->

    -   a quotient identity, $\cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$, or
    -   a reciprocal identity, $\cot\left(\theta\right)=\dfrac{1}{\tan\left(\theta\right)}$.

    Looking at the rest of the expression, we can see that there is a factor of $\sin\left(\theta\right)$. Since there is no $\sin\left(\theta\right)$ on the left side, the quotient identity may be more helpful because it has a divisor of $\sin\left(\theta\right)$.

    $$
    \text{RS}=\sin\left(\theta\right)\cdot\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)} \cdot \sec\left(\theta\right)
    $$

    We can apply a reciprocal identity to replace the $\sec\left(\theta\right)$ with $\dfrac{1}{\cos\left(\theta\right)}$.

    $$
    \text{RS}=\sin\left(\theta\right)\cdot\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}\cdot\dfrac{1}{\cos\left(\theta\right)}
    $$

    Now the factors of $\sin\left(\theta\right)$ in the numerator and the denominator divide out and so do the factors of $\cos\left(\theta\right)$. So the simplified expression is equal to $1$, the same as what we have on the left side.

    This can be summarized as follows:

    $\text{RS}$

    $=\sin\left(\theta\right)\cot\left(\theta\right)\sec\left(\theta\right)$

    Choose $\cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$ or $\cot\left(\theta\right)=\dfrac{1}{\tan\left(\theta\right)}$

    $=\sin\left(\theta\right)\cdot\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)} \cdot \sec\left(\theta\right)$

    Quotient identity

    $=\sin\left(\theta\right)\cdot\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}\cdot\dfrac{1}{\cos\left(\theta\right)}$

    Reciprocal identity

    $=1$

    Simplify

    Since $\text{LS}=\text{RS}$, then the identity, $1=\sin\left(\theta\right)\cot\left(\theta\right)\sec\left(\theta\right)$, is true.

### Example 1

!!! info ""

    Prove that $\tan\left(\theta\right)=\dfrac{\sec\left(\theta\right)}{\csc\left(\theta\right)}$.

??? success "Solution"

    The goal in proving an identity is to make the left and right sides equal to the same expression. To do this, we should compare them as we work.

    $$
    \text{LS}=\tan\left(\theta\right)
    $$

    $$
    \text{RS}=\dfrac{\sec\left(\theta\right)}{\csc\left(\theta\right)}
    $$

    On the right side, you might notice that we have a rational expression, so let's make this happen on the left side as well.

    $\tan\left(\theta\right)$ can be expressed as $\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$ by the quotient identity.

    This can be summarized as follows:

    $\text{LS}$

    $=\tan\left(\theta\right)$

    $=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$

    Quotient identity

    Since we have sine and cosine on the left side, let's make this happen on the right side. Using the reciprocal identities, the right side, $\dfrac{\sec\left(\theta\right)}{\csc\left(\theta\right)}$, is equal to

    $$
    \text{RS}=\dfrac{1}{\cos\left(\theta\right)}\div\dfrac{1}{\sin\left(\theta\right)}
    $$

    Continuing on the right side, we multiply by the reciprocal and simplify to get

    $$
    \begin{aligned} \mathrm{RS} &=\frac{1}{\cos (\theta)} \times \frac{\sin (\theta)}{1} \\ &=\frac{\sin (\theta)}{\cos (\theta)} \end{aligned}
    $$

    This is the same as the expression on the left.

    This can be summarized as follows:

    $\text{RS}$

    $=\dfrac{\sec\left(\theta\right)}{\csc\left(\theta\right)}$

    $=\dfrac{1}{\cos\left(\theta\right)}\div\dfrac{1}{\sin\left(\theta\right)}$

    Reciprocal identities

    $=\dfrac{1}{\cos\left(\theta\right)}\times\dfrac{\sin\left(\theta\right)}{1}$

    Multiply by reciprocal

    $=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$

    Simplify

    Since $\text{LS}=\text{RS}$, then $\tan\left(\theta\right)=\dfrac{\sec\left(\theta\right)}{\csc\left(\theta\right)}$. Therefore, the identity has been proven.

    When comparing the two sides, we are identifying what we have and what we need, using the question to give us clues of how to bring the two sides closer together.

### Example 2

!!! info ""

    Prove that $\tan\left(\theta\right)+\cot\left(\theta\right)=\sec\left(\theta\right)\csc\left(\theta\right)$.

??? success "Solution"

    After setting up the two sides of our proof, let's compare what we have.

    $$
    \text{LS}=\tan\left(\theta\right)+\cot\left(\theta\right)
    $$

    $$
    \text{RS}=\sec\left(\theta\right)\csc\left(\theta\right)
    $$

    On the left side, we have two terms being added together. But on the right side, we have only one term. $\tan\left(\theta\right)$ and $\cot\left(\theta\right)$ are not like terms, so we will use the quotient identities to express them both in terms of $\sin\left(\theta\right)$ and $\cos\left(\theta\right)$.

    $$
    \text{LS}=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}+\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}
    $$

    Having the same trigonometric operations on both sides makes it more likely that we can combine them together later. To add rational expressions, we make a common denominator by multiplying the first term by $1$, or $\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)}$, and multiplying the second term by $1$, or $\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)}$. With the common denominator, we can add the numerators to get

    $$
    \begin{align*} \text{LS}&=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)} \left(\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)}\right) +\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)} \left(\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)}\right)\\ &=\dfrac{\sin^2\left(\theta\right)+\cos^2\left(\theta\right)}{\cos\left(\theta\right)\sin\left(\theta\right)} \end{align*}
    $$

    The squares in the numerator remind us that we can apply the Pythagorean identity to get

    $$
    \text{LS}=\dfrac{1}{\cos\left(\theta\right)\sin\left(\theta\right)}
    $$

    This can be summarized as follows:

    $\text{LS}$

    $=\tan\left(\theta\right)+\cot\left(\theta\right)$

    $=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}+\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$

    Quotient identities

    $=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)} \left(\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)}\right) +\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)} \left(\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)}\right)$

    Common denominator

    $=\dfrac{\sin^2\left(\theta\right)+\cos^2\left(\theta\right)}{\cos\left(\theta\right)\sin\left(\theta\right)}$

    Combine terms

    $=\dfrac{1}{\cos\left(\theta\right)\sin\left(\theta\right)}$

    Pythagorean identity

    This looks nice and simple, but it does not yet look like what we have on the right side. Recall:

    $$
    \text{RS}=\sec\left(\theta\right)\csc\left(\theta\right)
    $$

    So let's do some work over there.

    Both of the factors on the right side are reciprocal ratios. So using the reciprocal identities gives us

    $$
    \text{RS}=\dfrac{1}{\cos\left(\theta\right)}\left(\dfrac{1}{\sin\left(\theta\right)}\right)
    $$

    Multiplying the factors together, we get the same expression as we had on the left side.

    $$
    \text{RS}=\dfrac{1}{\cos\left(\theta\right)\sin\left(\theta\right)}
    $$

    This can be summarized as follows:

    $\text{RS}$

    $=\sec\left(\theta\right)\csc\left(\theta\right)$

    $=\dfrac{1}{\cos\left(\theta\right)}\left(\dfrac{1}{\sin\left(\theta\right)}\right)$

    Reciprocal identities

    $=\dfrac{1}{\cos\left(\theta\right)\sin\left(\theta\right)}$

    Simplify

    Since $\text{LS}=\text{RS}$, then $\tan\left(\theta\right)+\cot\left(\theta\right)=\sec\left(\theta\right)\csc\left(\theta\right)$. Therefore, the identity has been proven.

    Multiplying a rational expression by $1$ is a powerful tool, because that $1$ can be expressed in terms of whatever factor is needed in the numerator or in the denominator.

### Example 3

!!! info ""

    Prove that $\dfrac{\sec\left(\theta\right)+1}{\sec\left(\theta\right)-1}=\dfrac{1+\cos\left(\theta\right)}{1-\cos\left(\theta\right)}$.

??? success "Solution"

    For this proof, you might have thought to apply a reciprocal identity to the left side.

    $$
    \begin{align*}\text{LS}&=\dfrac{\sec\left(\theta\right)+1}{\sec\left(\theta\right)-1}\\&=\dfrac{\frac{1}{\cos\left(\theta\right)}+1}{\frac{1}{\cos\left(\theta\right)}-1}\end{align*}
    $$

    $$
    \text{RS}=\dfrac{1+\cos\left(\theta\right)}{1-\cos\left(\theta\right)}
    $$

    Good news: We now have both sides written in terms of only $\cos\left(\theta\right)$.

    Bad news: We have a rational expression inside a rational expression on the left side.

    If we multiply the numerator by $\cos\left(\theta\right)$, that could eliminate the rational expression there, but we would need to do the same for the denominator. In short, we need to multiply by $1$.

    $$
    \text{LS}=\dfrac{\frac{1}{\cos\left(\theta\right)}+1}{\frac{1}{\cos\left(\theta\right)}-1}\times\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)}
    $$

    Applying the distributive property for both the numerator and the denominator, we get

    $$
    \text{LS}=\dfrac{1+\cos\left(\theta\right)}{1-\cos\left(\theta\right)}
    $$

    just as requested.

    This can be summarized as follows:

    $\text{LS}$

    $=\dfrac{\sec\left(\theta\right)+1}{\sec\left(\theta\right)-1}$

    $=\dfrac{\frac{1}{\cos\left(\theta\right)}+1}{\frac{1}{\cos\left(\theta\right)}-1}$

    Reciprocal identity

    $=\dfrac{\frac{1}{\cos\left(\theta\right)}+1}{\frac{1}{\cos\left(\theta\right)}-1}\times\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)}$

    Multiply by $1$

    $=\dfrac{1+\cos\left(\theta\right)}{1-\cos\left(\theta\right)}$

    Simplify numerator and denominator

    Since $\text{LS}=\text{RS}$, then $\dfrac{\sec\left(\theta\right)+1}{\sec\left(\theta\right)-1}=\dfrac{1+\cos\left(\theta\right)}{1-\cos\left(\theta\right)}$.

    Writing a note on each step is useful to identify what you did and understanding why you did it. It is also good communication to help your teacher follow your proof.

### Strategies for Proving Trigonometric Identities

Here are some strategies that will help you prove questions involving trigonometric identities:

<!-- -->

-   Begin on the more complex side of the proof.

-   Be aware of the other side of the proof; it may tell you what pieces should be kept and what needs to be expressed differently.

-   The tangent, secant, cotangent, and cosecant operations can be expressed in terms of the sine and/or cosine operations or in terms of only one trigonometric operation.

-   Squares of trigonometric operations may imply the Pythagorean identity will be needed.

-   Do the algebra if possible!

    <!-- -->

    -   Collect like terms.
    -   Expand the brackets.
    -   Factor to simplify rational expressions.
    -   Obtain a common denominator to add or subtract two or more rational expressions.
    -   You CANNOT add or subtract to both sides, but you CAN multiply by one, such as $\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)}$.

In the next few examples, we will emphasize the strategies we consider and use as we work through each proof.

### Example 4

!!! info ""

    Prove that $\dfrac{\sec^2\left(\theta\right)-\tan^2\left(\theta\right)}{\sec\left(\theta\right)-\tan\left(\theta\right)} =\dfrac{1}{\cos\left(\theta\right)}+\dfrac{1}{\cot\left(\theta\right)}$.

??? success "Solution"

    $$
    \text{LS}=\dfrac{\sec^2\left(\theta\right)-\tan^2\left(\theta\right)}{\sec\left(\theta\right)-\tan\left(\theta\right)}
    $$

    $$
    \text{RS}=\dfrac{1}{\cos\left(\theta\right)}+\dfrac{1}{\cot\left(\theta\right)}
    $$

    At first glance, you might have noticed the squares in the numerator on the left side and thought to yourself, "Oh, I'm going to need the Pythagorean identity."

    Next, looking at the right side, you might have noticed the adding of two rational expressions and thought, "Oh, I'm going to need a common denominator."

    Then, you might have noticed at the operations on the left side are subtractions, while the operation on the right side is an addition, and you thought, "How do I change a minus into a plus?"

    Of the three observations we've made so far, the last one turns out to be the most important to this proof. Looking more closely on the left side, notice that the terms in the numerator are a difference of squares:

    $$
    \text{LS}=\dfrac{\sec^2\left(\theta\right)-\tan^2\left(\theta\right)}{\sec\left(\theta\right)-\tan\left(\theta\right)}
    $$

    We can factor the numerator:

    $$
    \text{LS}=\dfrac{\left(\sec\left(\theta\right)-\tan\left(\theta\right)\right)\left(\sec\left(\theta\right)+\tan\left(\theta\right)\right)} {\sec\left(\theta\right)-\tan\left(\theta\right)}
    $$

    Dividing out the common factor, we are left with

    $$
    \text{LS}=\sec\left(\theta\right)+\tan\left(\theta\right)
    $$

    We just changed our expression with two subtractions into an addition expression.

    Keeping our eye on the right side, we can apply the reciprocal identities to get

    $$
    \text{LS}=\dfrac{1}{\cos\left(\theta\right)}+\dfrac{1}{\cot\left(\theta\right)}
    $$

    This can be summarized as follows:

    $\text{LS}$

    $=\dfrac{\sec^2\left(\theta\right)-\tan^2\left(\theta\right)}{\sec\left(\theta\right)-\tan\left(\theta\right)}$

    $=\dfrac{\left(\sec\left(\theta\right)-\tan\left(\theta\right)\right)\left(\sec\left(\theta\right)+\tan\left(\theta\right)\right)} {\sec\left(\theta\right)-\tan\left(\theta\right)}$

    Factor

    $=\sec\left(\theta\right)+\tan\left(\theta\right)$

    Divide out

    $=\dfrac{1}{\cos\left(\theta\right)}+\dfrac{1}{\cot\left(\theta\right)}$

    Reciprocal identities

    Since $\text{LS}=\text{RS}$, then $\dfrac{\sec^2\left(\theta\right)-\tan^2\left(\theta\right)}{\sec\left(\theta\right)-\tan\left(\theta\right)} =\dfrac{1}{\cos\left(\theta\right)}+\dfrac{1}{\cot\left(\theta\right)}$. And our proof is complete.

    Comparing our initial observations to our proof, notice that we did not use a common denominator or the Pythagorean identity. Beginning with one of those strategies may have led us to a valid proof, though it likely would have been a longer proof.

### Example 5

!!! info ""

    Prove that $\sin^4\left(\theta\right)-\cos^4\left(\theta\right)=1-2\cos^2\left(\theta\right)$.

??? success "Solution"

    $$
    \text{LS}=\sin^4\left(\theta\right)-\cos^4\left(\theta\right)
    $$

    $$
    \text{RS}=1-2\cos^2\left(\theta\right)
    $$

    Factoring was one of the algebra strategies mentioned previously. This might be useful for this proof, because the exponents on the left side are higher than the exponents on the right side, and factoring will break them down.

    Let's apply this to the left side, where you might have noticed that we have a difference of squares. After factoring, we can apply the Pythagorean theorem to get

    $\text{LS}$

    $=\sin^4\left(\theta\right)-\cos^4\left(\theta\right)$

    $=\left(\sin^2\left(\theta\right)\right)^2-\left(\cos^2\left(\theta\right)\right)^2$

    Difference of squares

    $=\left(\sin^2\left(\theta\right)+\cos^2\left(\theta\right)\right)\left(\sin^2\left(\theta\right)-\cos^2\left(\theta\right)\right)$

    Factor

    $=\left(1\right)\left(\sin^2\left(\theta\right)-\cos^2\left(\theta\right)\right)$

    Pythagorean identity

    Peeking at the right side, you might have noticed that cosine theta is the only trig operation there.

    So on the left side, we can rewrite the term $\sin^2\left(\theta\right)$ using the Pythagorean identity.

    $$
    \text{LS}=\left(1-\cos^2\left(\theta\right)\right)-\cos^2\left(\theta\right)
    $$

    Collecting the like terms, we have

    $$
    \text{LS}=1-2\cos^2\left(\theta\right)
    $$

    This can be summarized as follows:

    $\text{LS}$

    $=\sin^4\left(\theta\right)-\cos^4\left(\theta\right)$

    $=\left(\sin^2\left(\theta\right)\right)^2-\left(\cos^2\left(\theta\right)\right)^2$

    Difference of squares

    $=\left(\sin^2\left(\theta\right)+\cos^2\left(\theta\right)\right)\left(\sin^2\left(\theta\right)-\cos^2\left(\theta\right)\right)$

    Factor

    $=\left(1\right)\left(\sin^2\left(\theta\right)-\cos^2\left(\theta\right)\right)$

    Pythagorean identity

    $=\sin^2\left(\theta\right)-\cos^2\left(\theta\right)$

    Simplify

    $=\left(1-\cos^2\left(\theta\right)\right)-\cos^2\left(\theta\right)$

    Pythagorean identity

    $=1-2\cos^2\left(\theta\right)$

    Collect like terms

    Since $\text{LS}=\text{RS}$, then $\sin^4\left(\theta\right)-\cos^4\left(\theta\right)=1-2\cos^2\left(\theta\right)$ is an identity. We have completed the proof.

### Example 6

!!! info ""

    Prove that $\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} =\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}$.

??? success "Solution"

    This proof is one of the most difficult because so many of the strategies mentioned earlier don't work. The trig operations are already in terms of sine and cosine. There are no squares to apply the Pythagorean identity. There is no clear algebra that we can do.

    But if we compare the two sides of the proof, there is a clue to be found.

    $$
    \text{LS}=\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)}
    $$

    $$
    \text{RS}=\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}
    $$

    The numerator on the right side is $1+\cos\left(\theta\right)$. This means that we need it to appear on the left side, too.

    We can force this to happen by multiplying by $1$ or the rational expression $\dfrac{1+\cos\left(\theta\right)}{1+\cos\left(\theta\right)}$.

    $$
    \text{LS}=\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} \times \dfrac{1+\cos\left(\theta\right)}{1+\cos\left(\theta\right)}
    $$

    The numerator doesn't look very promising. So let's leave it alone for now. Simplifying the denominator, however, gives us hope and the Pythagorean identity.

    $\text{LS}$

    $=\dfrac{\left(\sin\left(\theta\right)\right)\left(1+\cos\left(\theta\right)\right)}{1-\cos^2\left(\theta\right)}$

    Simplify

    $\text{LS}$

    $=\dfrac{\left(\sin\left(\theta\right)\right)\left(1+\cos\left(\theta\right)\right)}{\sin^2\left(\theta\right)}$

    Pythagorean identity

    Dividing out the common factor of $\sin(\theta)$, we have

    $$
    \text{LS}=\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}
    $$

    This can be summarized as follows:

    $\text{LS}$

    $=\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)}$

    $=\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} \times \dfrac{1+\cos\left(\theta\right)}{1+\cos\left(\theta\right)}$

    Multiply by $1$

    $=\dfrac{\left(\sin\left(\theta\right)\right)\left(1+\cos\left(\theta\right)\right)}{1-\cos^2\left(\theta\right)}$

    Simplify

    $=\dfrac{\left(\sin\left(\theta\right)\right)\left(1+\cos\left(\theta\right)\right)}{\sin^2\left(\theta\right)}$

    Pythagorean identity

    $=\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}$

    Divide out

    Since $\text{LS}=\text{RS}$, therefore $\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} =\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}$. We have completed the proof.

    When proving trig identities, we know we need to get to the other side. So using it can tell us what to do, and we cross our fingers and hope that the algebra will take care of itself.

    Don't be intimidated by complicated proof statements. Select a part of the expressions to start with. If you don't seem to be making any progress, it can be helpful to start fresh: Go back to the beginning, and try a different strategy.

### Example 6 Revisited

!!! info ""

    Prove that $\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} =\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}$.

??? success "Solution"

    We have made use of multiplying by $1$ to help us prove some identities. Here is an alternate solution for Example 6 that makes use of adding $0$ and multiplying by $1$.

    $\text{LS}=\dfrac{\sin (\theta)}{1-\cos (\theta)}$

    $\begin{aligned} \text{RS} &=\frac{1+\cos (\theta)}{\sin (\theta)} \\ &=\frac{1+\cos (\theta)}{\sin (\theta)}-\frac{\sin (\theta)}{1-\cos (\theta)}+\frac{\sin (\theta)}{1-\cos (\theta)} & \text{Add }0\\ &=\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}\times\dfrac{1-\cos\left(\theta\right)}{1-\cos\left(\theta\right)}-\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)}\times\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)} +\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} & \text{Multiply by }1\\ &=\dfrac{1-\cos^2\left(\theta\right)}{\sin\left(\theta\right)\left(1-\cos\left(\theta\right)\right)} -\dfrac{\sin^2\left(\theta\right)}{\sin\left(\theta\right)\left(1-\cos\left(\theta\right)\right)} +\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} & \text{Simplify numerators}\\ &=\dfrac{1-\left(\sin^2\left(\theta\right)+\cos^2\left(\theta\right)\right)}{\sin\left(\theta\right)\left(1-\cos\left(\theta\right)\right)} +\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} & \text{Add rational expressions} \\ &=\dfrac{1-1}{\sin\left(\theta\right)\left(1-\cos\left(\theta\right)\right)} +\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} & \text{Pythagorean identity}\\ &=0+\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} & \text{Simplify}\\ &=\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} \end{aligned}$

    Since $\text{LS}=\text{RS}$, then $\dfrac{\sin\left(\theta\right)}{1-\cos\left(\theta\right)} =\dfrac{1+\cos\left(\theta\right)}{\sin\left(\theta\right)}$.

    In this solution, by creatively adding $0$, we were able to make the expression we needed from the left side to be part of the right side. The algebra then took care of the rest.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    **Fundamental Trigonometric Identities**

    <!-- -->

    -   **Pythagorean identity:**

        $\cos^2\left(\theta\right)+\sin^2\left(\theta\right)=1$

    -   **Quotient identities:**

        $\tan\left(\theta\right)=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$

        $\cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$

    -   **Reciprocal identities:**

        $\csc\left(\theta\right)=\dfrac{1}{\sin\left(\theta\right)}$

        $\sec\left(\theta\right)=\dfrac{1}{\cos\left(\theta\right)}$

        $\cot\left(\theta\right)=\dfrac{1}{\tan\left(\theta\right)}$

    **Steps to a Proof**

    <!-- -->

    1.  Start with two distinct expressions: Left Side and Right Side.
    2.  Use the fundamental identities and algebra to write equivalent expressions for one or both sides of the proof.
    3.  The proof is complete when the Left Side and Right Side are both equal to the same expression.

    **Strategies for Proving Identities**

    <!-- -->

    -   Begin on the more complex side of the proof.

    -   Be aware of the other side of the proof — it may tell you what pieces should be kept and what needs to be expressed differently.

    -   The tangent, secant, cotangent, and cosecant operations can be expressed in terms of the sine and/or cosine operations or in terms of only one trigonometric operation.

    -   Squares of trigonometric operations may imply the Pythagorean identity will be needed.

    -   Use algebra to simplify.

        <!-- -->

        -   Collect like terms.
        -   Expand the brackets.
        -   Factor to simplify rational expressions.
        -   Obtain a common denominator to add or subtract two or more rational expressions.
        -   You CANNOT add or subtract to both sides, but you CAN multiply by one, such as $\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)}$.

### Take It With You

Answer the following questions for each of the functions $y=\cos\left(\theta\right)$ and $y=\cos\left(-\theta\right)$.

<!-- -->

a.  Complete the table of values then graph each function.

| $\theta$ | $0^\circ$ | $30^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $150^\circ$ | $180^\circ$ | $210^\circ$ | $240^\circ$ | $270^\circ$ | $300^\circ$ | $330^\circ$ | $360^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y=\cos\left(\theta\right)$ |   |   |   |   |   |   |   |   |   |   |   |   |   |
| $y=\cos\left(-\theta\right)$ |   |   |   |   |   |   |   |   |   |   |   |   |   |

<!-- -->

b.  What do the graphs suggest to you about the relationship between $\cos\left(\theta\right)$ and $\cos\left(-\theta\right)$?

## Extension: Visualizing Six Trig Ratios

### Visualizing the Sine and Cosine Ratios

We know that we can visualize the sine and cosine ratios for an angle $\theta$ in standard position by refering to the $x$- and $y$-coordinates of the point where its terminal arm intersects the unit circle.

![The point the terminal arm passes through on the unit circle is P(cos(theta), sin(theta)).](../../../assets/cemc/measurement-geometry-and-trigonometry/00e65f9b-pythagorean-identity.svg)

Let's look at Try This 2 to see how to visualize the rest of the trigonometric ratios.

### Try This 2 Revisited

!!! info ""

    The point $P\left(\cos\left(\theta\right),\sin\left(\theta\right)\right)$ is on the terminal arm of the acute angle $\theta$ in standard position and the point $O$ is the origin. The line perpendicular to $OP$ at $P$ has an $x$-intercept at $A$ and a $y$-intercept at $B$.

    ![Point P is on the unit circle. Angle BPO is 90 degrees. A right angle is made at C by drawing a vertical line from P to the x-axis.](../../../assets/cemc/measurement-geometry-and-trigonometry/ae0e8144-try-this-extension-part-a-1.svg)

    <!-- -->

    a.  Explain why $\triangle OCP \sim \triangle BPO$.
    b.  Determine expressions for the lengths $BP$ and $BO$ in terms of $\theta$.
    c.  Explain why $\triangle OCP \sim \triangle OPA$.
    d.  Determine expressions for the lengths $PA$ and $OA$ in terms of $\theta$.

#### Solution — Part A

Recall part a): Explain why $\triangle OCP \sim \triangle BPO$.

When two triangles are similar, we know some relationships between the angles and the slide lengths of the triangles that may not be obvious. Let's see what insight we can find.

The two triangles we are interested in are $\triangle OCP$ and $\triangle BPO$.

![Angle O is theta and C is right. Side OP = 1, PC = sine theta, and OC = cosine theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/8a480f13-try-this-extension-part-a-2.svg)

![Angle P is right. Side OB = 1 and side OP = 1.](../../../assets/cemc/measurement-geometry-and-trigonometry/cd377dfe-try-this-extension-part-a-3.svg)

Before we begin answering the question, let's examine what we know and what information we can add to our diagram.

$\triangle OCP$

In $\triangle OCP$, we have a right angle and the angle $\theta$. So the third angle must be $90^\circ - \theta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/17512c52-try-this-extension-part-a-4.svg)

$\triangle BPO$

In $\triangle BPO$, there is a right angle. But we are not given either of the other two angles. However, $\angle BOP$ and angle $\theta$ are complementary angles, so $\angle BOP = 90^\circ - \theta$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/a5ec8e68-try-this-extension-part-a-5.svg)

Now, to answer the question, we need to compare the angles in $\triangle OCP$ and $\triangle BPO$.

In $\triangle OCP$ and $\triangle BPO$,

<!-- -->

-   $\angle OCP = \angle BPO = 90^\circ$
-   $\angle OPC = \angle BOP = 90^\circ - \theta$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/0bbef6ba-try-this-extension-part-a-7.svg)

Therefore, by the angle-angle similarity rule, $\triangle OCP \sim \triangle BPO$.

#### Solution — Part B

Recall part b): Determine expressions for the lengths $BP$ and $BO$ in terms of $\theta$.

In the previous question, we showed $\triangle OCP \sim \triangle BPO$.

<!-- -->

-   $\angle OCP = \angle BPO = 90^\circ$
-   $\angle OPC = \angle BOP = 90^\circ - \theta$

This means that the last angles, $\angle OBP$ and $\angle POC$, are both equal to $\theta$. This is because all of the angles in both triangles need to sum to $180^\circ$. And if two angles are the same, the third ones must be, too.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/cd9c7820-try-this-extension-part-b-unit-circle-2c.svg)

Let's redraw the two triangles so that they have the same orientation, with the angle theta on the bottom left and the right angle on the bottom right.

![Triangle OCP with angle O theta and angle C 90 degrees. Triangle BPO with angle B theta and angle P 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/39956001-try-this-extension-part-b-1.svg)

For similar triangles, the ratio of their corresponding side lengths must be equal. So since $\triangle OCP \sim \triangle BPO$,

$$
\dfrac{OC}{BP}=\dfrac{CP}{PO}=\dfrac{OP}{BO}
$$

We know the measure of some of these side lengths.

<!-- -->

-   $OC = \cos(\theta)$
-   $CP = \sin(\theta)$
-   $OP$ (or $PO$), is $1$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/c067b5a5-try-this-extension-part-b-6.svg)

This gives

$$
\dfrac{\cos\left(\theta\right)}{BP} = \dfrac{\sin\left(\theta\right)}{1} = \dfrac{1}{BO}
$$

Since $\dfrac{\cos\left(\theta\right)}{BP} = \dfrac{\sin\left(\theta\right)}{1}$, then, isolating the unknown side length, $BP = \dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}=\cot\left(\theta\right)$.

Similarly, since $\dfrac{\sin\left(\theta\right)}{1} = \dfrac{1}{BO}$, then $BO = \dfrac{1}{\sin\left(\theta\right)}=\csc\left(\theta\right)$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/890dfcfe-try-this-extension-part-b-7.svg)

Therefore, we have expressions for the missing side lengths in terms of $\theta$: $BP =\cot\left(\theta\right)$ and $BO = \csc\left(\theta\right)$.

#### Solution — Part C

Recall part c): Explain why $\triangle OCP \sim \triangle OPA$.

The two triangles we are interested in are $\triangle OCP$ and $\triangle OPA$.

![Angle O is theta and C is right. Side OP = 1, PC = sine theta, and OC = cosine theta.](../../../assets/cemc/measurement-geometry-and-trigonometry/e3672aae-try-this-extension-part-c-2.svg)

![Angle O is theta. Side OP is 1.](../../../assets/cemc/measurement-geometry-and-trigonometry/b1aea45b-try-this-extension-part-c-3.svg)

These two triangles have a common angle with vertex $O$.

So, in $\triangle OCP$ and $\triangle OPA$,

$$
\angle POC=\angle AOP=\theta
$$

Both triangles also have a right angle:

$$
\angle OCP = \angle OPA = 90^\circ
$$

![](../../../assets/cemc/measurement-geometry-and-trigonometry/6916d5ea-try-this-extension-part-c-5.svg)

Therefore, by the angle-angle similarity rule, $\triangle OCP \sim \triangle OPA$.

#### Solution — Part D

Recall part d): Determine expressions for the lengths $PA$ and $OA$ in terms of $\theta$.

Since $\triangle OCP \sim \triangle OPA$, the ratios of the corresponding sides are equal:

$\dfrac{OC}{OP}=\dfrac{CP}{PA}=\dfrac{OP}{OA}$

$\dfrac{\cos\left(\theta\right)}{1} = \dfrac{\sin\left(\theta\right)}{PA} = \dfrac{1}{OA}$

Since $\dfrac{\cos\left(\theta\right)}{1} = \dfrac{\sin\left(\theta\right)}{PA}$, then we can solve for $PA$ to find $PA = \dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}=\tan\left(\theta\right)$.

Since $\dfrac{\cos\left(\theta\right)}{1} = \dfrac{1}{OA}$, then $OA = \dfrac{1}{\cos\left(\theta\right)}=\sec\left(\theta\right)$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/a7413c57-try-this-extension-part-d-3.svg)

Therefore, in terms of $\theta$, $PA = \tan\left(\theta\right)$ and $OA =\sec\left(\theta\right)$.

### Six Trigonometric Ratios and the Unit Circle

Here is a diagram showing the information from the Try This problem. We began with the point $P$ on the unit circle in Quadrant Ⅰ.

![The line perpendicular to ‌OP at ‌P has an ‌x-intercept at ‌A and a ‌y-intercept at B, where O is the origin and P is a point on the unit circle in quadrant 1.](../../../assets/cemc/measurement-geometry-and-trigonometry/bcaa5a4a-trig-and-unit-circle-1.svg)

The coordinates of $P$ are $P\left(\cos\left(\theta\right),\sin\left(\theta\right)\right)$, so these are the horizontal and vertical distances from $P$ to the $y$- and $x$-axis respectively.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/ed4519a1-trig-and-unit-circle-2.svg)

Using similar triangles, we found the following lengths.

<!-- -->

-   The length of $BP$ is $\cot(\theta)$.
-   The length of $BO$ is $\csc(\theta)$.
-   The length of $PA$ is $\tan(\theta)$.
-   The length of $OA$ is $\sec(\theta)$.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/f53ef2ff-trig-and-unit-circle-6.svg)

The diagram could help to visualize the measure of each six trigonometric operations.

Notice that the segments representing the values of sine, secant, and tangent all touch the $x$-axis. You might recall that the related acute angle was also measured to the $x$-axis.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/2092efc4-trig-and-unit-circle-7.svg)

On the other hand, the segments representing cosine, cosecant, and cotangent all touch the $y$-axis.

![](../../../assets/cemc/measurement-geometry-and-trigonometry/7233bf7c-trig-and-unit-circle-8.svg)

!!! info ""

    Did You Know?

    Cosine, cosecant, and cotangent are also referred to as the **cofunctions** of sine, secant, and tangent.

    The **complementary** angle to $\theta$ is $90^\circ - \theta$.

    $\sin\left(90^\circ -\theta\right)=\cos\left(\theta\right)$

    $\sec\left(90^\circ -\theta\right)=\csc\left(\theta\right)$

    $\tan\left(90^\circ -\theta\right)=\cot\left(\theta\right)$

### Trigonometric Ratios and the Pythagorean Theorem

Previously, we discussed that $P\left(\cos\left(\theta\right),\sin\left(\theta\right)\right)$ is a point on the unit circle, $x^2+y^2=1$.

For any angle $\theta$, $\cos^2 \left( \theta \right) + \sin^2 \left( \theta \right) =1$.

In Quadrant Ⅰ we can visualize this identity with $\triangle OCP$.

![Triangle OCP with side OC equal to cos(theta), CP equal to sin(theta), and OP equal to 1. Angle O is theta and angle C is 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/ff15e443-trig-and-pythagorean-thm-1.svg)

In the Try This, we worked with the right triangle $OPA$.

![Triangle OPA with side OP equal to 1, PA equal to tan(theta), and AO equal to sec(theta). Angle O is theta and angle P is 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/3e502521-trig-and-pythagorean-thm-2.svg)

Since $\triangle OPA$ is a right triangle in Quadrant I, for any acute angle $\theta$, the Pythagorean theorem tells us $1+\tan^2 \left( \theta \right) = \sec^2 \left( \theta \right)$.

Another right triangle was $\triangle BPO$.

![Triangle BPO with side PO equal to 1, BP equal to cot(theta), and BO equal to csc(theta). Angle B is theta and angle P is 90 degrees.](../../../assets/cemc/measurement-geometry-and-trigonometry/2c654a9c-trig-and-pythagorean-thm-3.svg)

Since $\triangle BPO$ is a right triangle in Quadrant I, for any acute angle $\theta$, $1+\cot^2 \left( \theta \right) = \csc^2 \left( \theta \right)$.

Are these last two equations identities? Do these equations hold for any angle $\theta$? That is,

<!-- -->

-   Does $1+\tan^2 \left( \theta \right) = \sec^2 \left( \theta \right)$ for any angle $\theta \in \mathbb{R}$?
-   Does $1+\cot^2 \left( \theta \right) = \csc^2 \left( \theta \right)$ for any angle $\theta \in \mathbb{R}$?

Well, we can't rely on the diagram, because in Quadrants Ⅱ, Ⅲ, and Ⅳ, some of the trig ratios become negative. For these to be identities, we need to prove these statements algebraically.

### $1+\tan^2 \left( \theta \right) = \sec^2 \left( \theta \right)$

Let's prove $1+\tan^2 \left( \theta \right) = \sec^2 \left( \theta \right)$ using the $\text{LS / RS}$ format.

$\text{LS}$

$=1+\tan^2 \left( \theta \right)$

$= 1+\dfrac{\sin^2 \left( \theta \right)}{\cos^2 \left( \theta \right)}$

Quotient identity

$=\dfrac{\cos^2 \left( \theta \right)}{\cos^2 \left( \theta \right)} + \dfrac{\sin^2 \left( \theta \right)}{\cos^2 \left( \theta \right)}$

Common denominator

$=\dfrac{\cos^2 \left( \theta \right)+\sin^2 \left( \theta \right)}{\cos^2 \left( \theta \right)}$

Add rational expressions

$=\dfrac{1}{\cos^2 \left( \theta \right)}$

Pythagorean identity

This is the expression we have on the right side, if we apply the reciprocal identity.

$\text{RS}$

$=\sec^2 \left( \theta \right)$

$=\dfrac{1}{\cos^2 \left( \theta \right)}$

Reciprocal identity

Since $\text{LS = RS}$, $1+\tan^2 \left( \theta \right) = \sec^2 \left( \theta \right)$ for all angles $\theta$. Thus, we have proven a new identity.

### $1+\cot^2 \left( \theta \right) = \csc^2 \left( \theta \right)$

Let's develop $1+\cot^2 \left( \theta \right) = \csc^2 \left( \theta \right)$ for any angle $\theta$ from our known Pythagorean identity.

We could choose to prove this using the left side, right side format, but it is useful to practice a different technique once in a while.

We know that $\cos^2 \left( \theta \right) + \sin^2 \left( \theta \right) = 1$ is a true statement, so we can manipulate this using algebra and still maintain the validity of the equation.

Looking at what we are trying to prove, we know we need $\cot^2 \left( \theta \right)$. And we also know that $\cot \left( \theta \right) = \dfrac{\cos(\theta)}{\sin(\theta)}$. Dividing would give us a fraction, but we need to divide each term by $\sin^2 \left( \theta \right)$ to match the squares in the Pythagorean identity. Simplifying each term, our equation simplifies to the desired result.

$\cos^2 \left( \theta \right) + \sin^2 \left( \theta \right)$

$=1$

$\dfrac{\cos^2 \left( \theta \right)}{\sin^2 \left( \theta \right)} + \dfrac{\sin^2 \left( \theta \right)}{\sin^2 \left( \theta \right)}$

$=\dfrac{1}{\sin^2 \left( \theta \right)}$

Divide every term by $\sin^2 \left( \theta \right)$

$\left(\dfrac{\cos \left( \theta \right)}{\sin \left( \theta \right)}\right)^2 +1$

$=\left(\dfrac{1}{\sin \left( \theta \right)}\right)^2$

Rewrite common exponent

$\left(\cot \left( \theta \right)\right)^2 +1$

$=\left(\csc \left( \theta \right)\right)^2$

Substitute quotient and reciprocal identities

$\cot^2 \left( \theta \right) +1$

$=\csc^2 \left( \theta \right)$

Rewrite power of trigonometric operations

### Pythagorean Identities

We have proven that there are three Pythagorean identities.

!!! info ""

    Pythagorean Identities

    The fundamental version

    $\cos^2 \left( \theta \right) + \sin^2 \left( \theta \right)=1$

    is essential to proving other trigonometric identities.

    The other two versions

    $1+\tan^2 \left( \theta \right) = \sec^2 \left( \theta \right)$

    $1+\cot^2 \left( \theta \right) = \csc^2 \left( \theta \right)$

    fall into the nice to know category.

In some situations, they might get you to a complete proof more quickly, but there are other steps she can take if you don't remember them.

This doesn't mean that you should memorize all three versions; In fact, there is NO NEED TO MEMORIZE!

From the fundamental Pythagorean identity,

<!-- -->

1.  divide by $\cos^2\left(\theta\right)$ and simplify to get

    $$
    \begin{align*} \cos^2 \left( \theta \right) + \sin^2 \left( \theta \right)&=1 \\ \dfrac{\cos^2 \left( \theta \right)}{\cos^2 \left( \theta \right)} + \dfrac{\sin^2 \left( \theta \right)}{\cos^2 \left( \theta \right)} &=\dfrac{1}{\cos^2 \left( \theta \right)}\\ 1+\tan^2 \left( \theta \right)&=\sec^2 \left( \theta \right) \end{align*}
    $$

2.  divide by $\sin^2\left(\theta\right)$

    $$
    \begin{align*} \cos^2 \left( \theta \right) + \sin^2 \left( \theta \right)&=1 \\ \dfrac{\cos^2 \left( \theta \right)}{\sin^2 \left( \theta \right)} + \dfrac{\sin^2 \left( \theta \right)}{\sin^2 \left( \theta \right)} &=\dfrac{1}{\sin^2 \left( \theta \right)}\\ \cot^2 \left( \theta \right)+1&=\csc^2 \left( \theta \right) \end{align*}
    $$

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Fundamental Trigonometric Identities.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Fundamental Trigonometric Identities.

## Exercises

1.  Simplify each expression so that it uses as few trigonometric operations as possible.

    <!-- -->

    a.  $\dfrac{\tan\left(\theta\right)+\cos\left(\theta\right)\tan\left(\theta\right)}{\cot\left(\theta\right)+\cos\left(\theta\right)\cot\left(\theta\right)}$
    b.  $\dfrac{\csc\left(\theta\right)}{\tan\left(\theta\right)+\cot\left(\theta\right)}$
    c.  $\dfrac1{1+\sin\left(\theta\right)}+\dfrac1{1-\sin\left(\theta\right)}$

2.  <!-- -->

    a.  Explain why some trigonometric identities have restrictions or non-permissible values. What are the restrictions for each of the reciprocal trigonometric ratios?
    b.  Explain why verifying numerically that both sides of an equation are equal does not prove that the equation is an identity.

3.  Determine an expression for $g\left(\theta\right)$ that makes the equation an identity.

    $\dfrac{2-\cos^2\left(\theta\right)}{\sin\left(\theta\right)}=g\left(\theta\right)+\sin\left(\theta\right)$

4.  Prove each identity.

    <!-- -->

    a.  $\csc^2\left(\theta\right)+\sec^2\left(\theta\right)=\csc^2\left(\theta\right)\sec^2\left(\theta\right)$
    b.  $\sin^2\left(\theta\right)+\cos^4\left(\theta\right)=1-\cos^2\left(\theta\right)\sin^2\left(\theta\right)$

5.  For each equation, decide whether or not the equation is an identity. If it is, prove that it is. If it is not, either show algebraically that the two sides are not equivalent, or find a **counterexample** (that is, choose a value to substitute for $\theta$ that produces different results on the left side and the right side).

    <!-- -->

    a.  $\left(\cos^2\left(\theta\right)+\sin^2\left(\theta\right)\right)\left(\csc^2\left(\theta\right)+\sec^2\left(\theta\right)-2\right)=\cot^2\left(\theta\right)+\tan^2\left(\theta\right)$
    b.  $2-\sin^2\left(\theta\right)=1+\sin\left(\theta\right)\cos\left(\theta\right)\tan\left(\theta\right)$
    c.  $\dfrac{\sin\left(\theta\right)-1}{\sin\left(\theta\right)}=\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)-\tan\left(\theta\right)}$
    d.  $\dfrac{\cos\left(\theta\right)+1}{\tan\left(\theta\right)}=\dfrac{\sin\left(\theta\right)}{\sec\left(\theta\right)-1}$

6.  Prove each identity.

    <!-- -->

    a.  $\dfrac{\sin\left(\theta\right)\cos\left(\theta\right)-\sin\left(\theta\right)}{\cos^2\left(\theta\right)-1}=\dfrac{1-\cos\left(\theta\right)}{\sin\left(\theta\right)}$
    b.  $\dfrac1{1+\sin\left(\theta\right)}=\dfrac{\sec\left(\theta\right)-\sin\left(\theta\right)\sec\left(\theta\right)}{\cos\left(\theta\right)}$
    c.  $\dfrac{\cos\left(\theta\right)}{1+\sin\left(\theta\right)}=\dfrac{1-\sin\left(\theta\right)}{\cos\left(\theta\right)}$
    d.  $\tan\left(\theta\right)+\sec^2\left(\theta\right)=\dfrac{\cos\left(\theta\right)+\csc\left(\theta\right)}{\csc\left(\theta\right)-\sin\left(\theta\right)}$

??? success "Answers"

    1.  <!-- -->

        a.  $\tan^2\left(\theta\right)$
        b.  $\cos\left(\theta\right)$
        c.  $2\sec^2\left(\theta\right)$

    2.  <!-- -->

        a.  Trigonometric identities with trigonometric operations in the denominator may have restrictions since we cannot divide by zero.

            <!-- -->

            -   For $\csc\left(\theta\right)$, $\theta\neq180^\circ n,~n\in\mathbb{Z}$.
            -   For $\sec\left(\theta\right)$, $\theta\neq90^\circ+180^\circ n,~n\in\mathbb{Z}$.
            -   For $\cot\left(\theta\right)$, $\theta\neq180^\circ n,~n\in\mathbb{Z}$.

        b.  For an equation to be an identity, it must be true for all values in the domain. It may be impossible to verify all values numerically for a domain with infinitely many values.

    3.  $g\left(\theta\right)=\csc\left(\theta\right)$

    4.  See Solutions for details.

    5.  <!-- -->

        a.  Identity
        b.  Not an identity; $\theta=0^\circ$ is a counterexample
        c.  Not an identity; $\theta=45^\circ$ is a counterexample
        d.  Identity

    6.  See Solutions for details.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  We cannot divide by zero so trigonometric identities with trigonometric operations in the denominator may have restrictions.

            <!-- -->

            -   For $\csc\left(\theta\right)=\dfrac1{\sin\left(\theta\right)}$, restrictions are $\sin\left(\theta\right)\neq0$, so $\theta\neq180^\circ n,~n\in\mathbb{Z}$.
            -   For $\sec\left(\theta\right)=\dfrac1{\cos\left(\theta\right)}$, restrictions are $\cos\left(\theta\right)\neq0$, so $\theta\neq90^\circ+180^\circ n,~n\in\mathbb{Z}$.
            -   For $\cot\left(\theta\right)=\dfrac{\cos\left(\theta\right)}{\sin\left(\theta\right)}$, restrictions are $\sin\left(\theta\right)\neq0$, so $\theta\neq180^\circ n,~n\in\mathbb{Z}$.

        b.  Numerically, we would substitute values for the variable and might be able to show that an equation is true for some values. For an equation to be an identity, it must be true for all values in the domain. It may be impossible to verify all values numerically for a domain with infinitely many values. Manipulating the left side and/or the right side of the equation to equivalent expressions would show that the identity is true for all values.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\begin{aligned} \text{LS} & =\csc^2\left(\theta\right)+\sec^2\left(\theta\right) & \\[5px] & =\dfrac1{\sin^2\left(\theta\right)}+\dfrac1{\cos^2\left(\theta\right)} & \text{Reciprocal identities}\\[5px] &=\dfrac{\cos^2\left(\theta\right)+\sin^2\left(\theta\right)}{\sin^2\left(\theta\right)\cos^2\left(\theta\right)} & \text{Add rational expressions}\\[5px] &=\dfrac1{\sin^2\left(\theta\right)\cos^2\left(\theta\right)}& \text{Pythagorean identity} \\[5px] & =\dfrac1{\sin^2\left(\theta\right)}\left(\dfrac1{\cos^2\left(\theta\right)}\right) & \text{Factor} \\[5px] &=\csc^2\left(\theta\right)\sec^2\left(\theta\right) & \text{Reciprocal identities}\\[5px] &=\text{RS} \end{aligned}$
        b.  $\begin{aligned} \text{LS} & =\sin^2\left(\theta\right)+\cos^4\left(\theta\right) & \\[5px] &=\sin^2\left(\theta\right)+\cos^2\left(\theta\right)\left(\cos^2\left(\theta\right)\right) & \text{Factor}\\[5px] &=\sin^2\left(\theta\right)+\cos^2\left(\theta\right)\left(1-\sin^2\left(\theta\right)\right) & \text{Pythagorean identity}\\[5px] & =\sin^2\left(\theta\right)+\cos^2\left(\theta\right)-\cos^2\left(\theta\right)\sin^2\left(\theta\right) & \text{Expand}\\[5px] &=1-\cos^2\left(\theta\right)\sin^2\left(\theta\right) & \text{Pythagorean identity}\\[5px] & = \text{RS} \end{aligned}$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $\begin{aligned} \text{LS} & =\dfrac{\sin\left(\theta\right)\cos\left(\theta\right)-\sin\left(\theta\right)}{\cos^2\left(\theta\right)-1} \\[5px] &=\dfrac{\sin\left(\theta\right)\left(\cos\left(\theta\right)-1\right)}{-\sin^2\left(\theta\right)} & \text{Factor and Pythagorean identity} \\[5px] & =\dfrac{\cos\left(\theta\right)-1}{-\sin\left(\theta\right)} & \text{Divide out common factor} \\[5px] & =\dfrac{1-\cos\left(\theta\right)}{\sin\left(\theta\right)}& \text{Simplify} \\[5px] & =\text{RS} & \end{aligned}$
        b.  $\begin{aligned} \text{RS} & =\dfrac{\sec\left(\theta\right)-\sin\left(\theta\right)\sec\left(\theta\right)}{\cos\left(\theta\right)} \\[5px] &=\sec\left(\theta\right)\left(\dfrac{1-\sin\left(\theta\right)}{\cos\left(\theta\right)}\right) & \text{Factor} \\[5px] &=\dfrac1{\cos\left(\theta\right)}\left(\dfrac{1-\sin\left(\theta\right)}{\cos\left(\theta\right)}\right) & \text{Reciprocal identity} \\[5px] & =\dfrac{1-\sin\left(\theta\right)}{\cos^2\left(\theta\right)} &\text{Simplify} \\[5px] &=\dfrac{1-\sin\left(\theta\right)}{1-\sin^2\left(\theta\right)} & \text{Pythagorean identity} \\[5px] & =\dfrac{1-\sin\left(\theta\right)}{\left(1-\sin\left(\theta\right)\right)\left(1+\sin\left(\theta\right)\right)} & \text{Factor} \\[5px] & =\dfrac{1}{1+\sin\left(\theta\right)} & \text{Divide out common factor}\\[5px] & = \text{LS}\end{aligned}$
        c.  $\begin{aligned} \text{LS} & =\dfrac{\cos\left(\theta\right)}{1+\sin\left(\theta\right)} \\[5px] &=\dfrac{\cos\left(\theta\right)}{1+\sin\left(\theta\right)}\times\dfrac{1-\sin\left(\theta\right)}{1-\sin\left(\theta\right)} & \text{Multiply by } 1 \\[5px] &=\dfrac{\cos\left(\theta\right)\left(1-\sin\left(\theta\right)\right)}{1-\sin^2\left(\theta\right)} & \text{Expand and simplify denominator} \\[5px] & =\dfrac{\cos\left(\theta\right)\left(1-\sin\left(\theta\right)\right)}{\cos^2\left(\theta\right)} & \text{Pythagorean identity} \\[5px] & =\dfrac{1-\sin\left(\theta\right)}{\cos\left(\theta\right)} &\text{Divide out common factor of } \cos\left(\theta\right) \\[5px] & = \text{RS} \end{aligned}$
        d.  $\begin{aligned} \text{LS} & =\tan\left(\theta\right)+\sec^2\left(\theta\right) \\[5px] & =\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}+\dfrac1{\cos^2\left(\theta\right)} & \text{Quotient and reciprocal identities} \\[5px] & =\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}\times\dfrac{\cos\left(\theta\right)}{\cos\left(\theta\right)}+\dfrac1{\cos^2\left(\theta\right)} & \text{Multiply by }1 \\[5px] & =\dfrac{\sin\left(\theta\right)\cos\left(\theta\right)+1}{\cos^2\left(\theta\right)} & \text{Add rational expressions} \\ && \text{ with common denominators} \end{aligned}$ $\begin{aligned} \text{RS} & =\dfrac{\cos\left(\theta\right)+\csc\left(\theta\right)}{\csc\left(\theta\right)-\sin\left(\theta\right)} \\[5px] & =\dfrac{\cos\left(\theta\right)+\frac1{\sin\left(\theta\right)}}{\frac1{\sin\left(\theta\right)}-\sin\left(\theta\right)} & \text{Reciprocal identity} \\[5px] &=\dfrac{\cos\left(\theta\right)+\frac1{\sin\left(\theta\right)}}{\frac1{\sin\left(\theta\right)}-\sin\left(\theta\right)}\times\dfrac{\sin\left(\theta\right)}{\sin\left(\theta\right)} &\text{Multiply by } 1 \\[5px] & =\dfrac{\sin\left(\theta\right)\cos\left(\theta\right)+1}{1-\sin^2\left(\theta\right)}\ & \text{Expand and simplify} \\[5px] & =\dfrac{\sin\left(\theta\right)\cos\left(\theta\right)+1}{\cos^2\left(\theta\right)} & \text{Pythagorean identity} \end{aligned}$
