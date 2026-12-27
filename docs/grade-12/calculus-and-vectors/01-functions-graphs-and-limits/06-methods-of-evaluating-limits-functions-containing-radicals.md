---
title: "Methods of Evaluating Limits: Functions Containing Radicals"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/65"
course: "Calculus and Vectors"
---

# Methods of Evaluating Limits: Functions Containing Radicals

## Lesson Part 1

### Rationalizing the Numerator or Denominator

We have seen that limits of functions with removable discontinuities (holes) can be evaluated by factoring the numerator and denominator and then simplified by completely cancelling.

But what if the function contains radicals?

### Examples

#### Example 1

Consider $f(x) = \dfrac{x}{\sqrt{2x}}$. Does $\displaystyle \lim_{x\to 0^+} f(x)$ exist?

??? success "Solution"

    Observe that the domain of $f(x)$ is all positive real numbers. This is because the denominator $\sqrt{2x}$ is only defined for $x\geq 0$, and $\sqrt{2x}$ is non-zero for $x\gt 0$. Because of this, it only really makes sense to talk about the right hand limit.

    In particular, when $x=0$, the denominator equals $0$ causing the function to be undefined at $x=0$. Notice that there is a factor of $x$ in the numerator, so $f(x)$ has the indeterminate form $f(x) =\dfrac{0}{0}$ at $x=0$. It would be nice if we could cancel the $x$ in the numerator with the $x$ in the denominator and evaluate the limit, as we've done with rational functions, but the $\sqrt{2x}$ does not allow for this to happen. So here we need a new method.

    We can eliminate the radical in the denominator by algebraic manipulation as follows.

    If we multiply $\sqrt{2x}$ by itself, we see that

    $$
    \begin{align*}&\Big(\sqrt{2x}\Big)\Big(\sqrt{2x}\Big)\\ =& \sqrt{(2x)(2x)}\\ =& \sqrt{4x^2}\\ =& 2 \sqrt{x^2}\\ =& 2\lvert x \rvert\end{align*}
    $$

    Since we're only considering $x$ in the domain of $f(x)$, namely $x\gt 0$, we have that $2\lvert x \rvert = 2x$.

    Also, since $x\neq 0$, we have $\sqrt{2x}\neq 0$ and so $\dfrac{\sqrt{2x}}{\sqrt{2x}} = 1$.

    Therefore, we can multiply $f(x) = \dfrac{x}{\sqrt{2x}}$ by $\dfrac{\sqrt{2x}}{\sqrt{2x}}$ (which remember is only the value $1$) and not change the value of this function. Yet, when we do this, we eliminate the radical in the denominator.

    The method of multiplying by a root in the numerator and denominator to simplify a function containing a radical is known as rationalizing the numerator or denominator. Often this permits us to evaluate the limit. Therefore this is going to prove to be a very useful skill for us in the coming examples.

    Let's use this idea to evaluate the limit. Again, we know that this function has the indeterminate form of $\dfrac{0}{0}$ when $x$ is $0$. Let's begin by rationalizing the denominator. To rationalize this denominator, let's multiply by $\dfrac{\sqrt{2x}}{\sqrt{2x}}$.

    $$
    \displaystyle \lim_{x \to 0^+} \dfrac{x}{\sqrt{2x}} = \displaystyle \lim_{x \to 0^+} \left ( \dfrac{x}{\sqrt{2x}} \right )\left ( {\color{BrickRed} \dfrac{\sqrt{2x}}{\sqrt{2x}}}\right )
    $$

    Now let's simplify by multiplying the numerators together and the denominators together. So $x$ times the $\sqrt{2x}$ we will leave as $x\sqrt{2x}$. However, when we multiply $\sqrt{2x}$ times itself, that becomes the expression $2x$.

    $$
    \displaystyle \lim_{x \to 0^+} \left ( \dfrac{x}{\sqrt{2x}} \right )\left ( {\color{BrickRed} \dfrac{\sqrt{2x}}{\sqrt{2x}}}\right ) = \displaystyle \lim_{x \to 0^+} \dfrac{x\sqrt{2x}}{2x}
    $$

    We now have a factor of $x$ in the numerator and a factor of $x$ in the denominator, which can be canceled. Remember to state your restriction.

    $$
    \displaystyle \lim_{x \to 0^+} \dfrac{x\sqrt{2x}}{2x} = \displaystyle \lim_{x \to 0^+} \dfrac{\sqrt{2x}}{2}
    $$

    Once canceled, as $x$ approaches $0$, we no longer are approaching $0$ in the denominator, and therefore this limit can be evaluated. Simply substitute $0$ in for $x$, recall our limit properties here, and find the value of this expression, which is $0$. So for this example, the limit exists and the value of the limit is $0$.

    $$
    \displaystyle \lim_{x \to 0^+} \dfrac{\sqrt{2x}}{2} = \dfrac{\sqrt{2(0)}}{2}
    $$

    $$
    \dfrac{\sqrt{2(0)}}{2} = 0
    $$

    Putting it all together, we have

    $$
    \begin{align*} \displaystyle \lim_{x \to 0^+} \dfrac{x}{\sqrt{2x}} & = \displaystyle \lim_{x \to 0^+} \left ( \dfrac{x}{\sqrt{2x}} \right )\left ( {\color{BrickRed} \dfrac{\sqrt{2x}}{\sqrt{2x}}}\right ) &\text{rationalizing the denominator}\\ &= \displaystyle \lim_{x \to 0^+} \dfrac{x\sqrt{2x}}{2x}\\ &= \displaystyle \lim_{x \to 0^+} \dfrac{\sqrt{2x}}{2} &\text{since } x\neq 0\\ &= \dfrac{\sqrt{2(0)}}{2} &\text{applying limit properties}\\ &= 0 \end{align*}
    $$

    Since the domain of $f(x)=\dfrac{x}{\sqrt{2x}}$ is $x\gt 0$, we will often write $\displaystyle \lim_{x\to 0} \dfrac{x}{\sqrt{2x}} =0$ and omit the fact that it is only a right-hand limit.\
    In this case, we may ignore the left-hand limit entirely as that direction is not contained in the domain of $f(x)$. Remember that if the function $f(x)$ is defined on both sides of the limit point $x=a$, then one must consider both the left hand and right hand limits to determine the behavior of $f(x)$ as $x$ approaches $a$.

#### Check Your Understanding A

##### Question

Rationalize the denominator of the following expression, $\dfrac{3}{\sqrt{8}-\sqrt{5}}$. Simplify your answer.

For example, the expression $\dfrac{\sqrt{5}}{\sqrt{5}-\sqrt{2}}$ simplifies to $\dfrac{5+\sqrt{10}}{3}$.

??? success "Answer"

    $\displaystyle \frac{3}{\sqrt{8}-\sqrt{5}} =\sqrt{8}+\sqrt{5}$

    **Feedback**

    $\begin{aligned} \frac{3}{\sqrt{8}-\sqrt{5}} &=\left(\frac{3}{\sqrt{8}-\sqrt{5}}\right)\left(\frac{\sqrt{8}+\sqrt{5}}{\sqrt{8}+\sqrt{5}}\right) \\ &=\frac{3(\sqrt{8}+\sqrt{5})}{8-5} \\ &=\frac{3(\sqrt{8}+\sqrt{5})}{3} \\ &=\sqrt{8}+\sqrt{5} \end{aligned}$

### Example 2

Some functions may contain radicals in binomial expressions. Let's now work through the following example. Find $\displaystyle \lim_{x\to 0} \dfrac{\sqrt{4+x}-2}{x}$.

??? success "Solution"

    We note that this has the indeterminate form $f(x)=\dfrac{0}{0}$ when $x=0$.

    In the previous example, when we rationalized the denominator, we multiplied the numerator and denominator by the same radical, which already appeared in the function. However, if we were to attempt to rationalize this numerator using this same method, we would see that the root would not be eliminated from the numerator. Here's why.

    In this case, attempting to rationalize the numerator with an equal expression would give

    $\begin{aligned}\left(\sqrt{4+x}-2\right )\left (\sqrt{4+x}-2\right ) &= (4+x)-4\sqrt{4+x}+4 \\ &= 8+x -4\sqrt{4+x}\end{aligned}$

    The root still exists in the numerator. Unfortunately, this will not allow us to remove a common factor, $x$, from the numerator to cancel with the $x$ in the denominator.

    Instead, let's think about the idea of difference of squares.

    When we have the two expressions, $(ax + b)$ times $(ax - b)$, these equal $a^2x^2 - b^2$. Remember, squaring an expression reverses a root, and so if we were to square an expression containing a root, the root sign would be eliminated.

    We can apply this idea to rationalizing numerators and denominators.

    When you are dealing with a binomial, and in that binomial there is a root, rather than multiplying by the equal expression, in this case, we will multiply by the conjugate, $\sqrt{4+x}+2$.

    The conjugate comes from our idea of difference of squares. So in this case, we have $\sqrt{4+x}-2$. Its conjugate contains the same expression. However, rather than a negative sign between the two terms, this time we put a positive sign between the two terms. So the conjugate for this example would be $\sqrt{4+x}+2$

    Now, when we multiply the numerator by the conjugate, we see that the root sign is eliminated and simplifying gives $x$.

    $$
    \left (\sqrt{4+x} -2 \right) \left ( \sqrt{4+x} +2\right ) = (4+x) - 4 =x
    $$

    We can now cancel this factor of $x$ with the denominator, and find the limit as $x\to 0$. Let's do that now.

#### Check Your Understanding B

##### Question

Rationalize the numerator of the following expression and simplify the fraction.

$\displaystyle\frac{\sqrt{x+2}-\sqrt{x}}{2}$

??? success "Answer"

    $\displaystyle \frac{\sqrt{x+2}-\sqrt{x}}{2} =\frac{1}{\sqrt{x+2}+\sqrt{x}}$

    **Feedback**

    $\begin{aligned} \frac{\sqrt{x+2}-\sqrt{x}}{2} &=\left(\frac{\sqrt{x+2}-\sqrt{x}}{2}\right)\left(\frac{\sqrt{x+2}+\sqrt{x}}{\sqrt{x+2}+\sqrt{x}}\right) \\ &=\frac{(x+2)-x}{2(\sqrt{x+2}+\sqrt{x})} \\ &=\frac{2}{2(\sqrt{x+2}+\sqrt{x})} \\ &=\frac{1}{\sqrt{x+2}+\sqrt{x}} \end{aligned}$

### Example 2—Continued

##### Solution—Continued

So to recap, if we were asked to find the limit, as $x$ approaches $0$, for the function $\dfrac{\sqrt{4+x}-2}{x}$, we would begin by multiplying the numerator and denominator by the conjugate of the binomial we see in the numerator. In this case, we're going to multiply by the $\sqrt{4+x}-2$ in the numerator and in the denominator.

$$
\displaystyle \lim_{x\to 0} \dfrac{\sqrt{4+x}-2}{x} = \displaystyle \lim_{x\to 0} \left ( \dfrac{\sqrt{4+x}-2}{x} \right ) \left ( {\color{BrickRed} \dfrac{\sqrt{4+x}+2}{\sqrt{4+x}+2}}\right )
$$

When we multiply the numerator parts together, this gives $4 + x - 4$, which simplifies to just being $x$. In the denominator, we're simply just going to have $x$ times the quantity of $\sqrt{4+x}+2$.

$$
\displaystyle \lim_{x\to 0} \left ( \dfrac{\sqrt{4+x}-2}{x} \right ) \left ( {\color{BrickRed} \dfrac{\sqrt{4+x}+2}{\sqrt{4+x}+2}}\right )= \displaystyle \lim_{x\to 0} \dfrac{4+x-4}{x\left ( \sqrt{4+x}+2\right )}
$$

Don't worry about multiplying this out. Remember, we want to have the denominator factored so that we can cancel an equal factor in the numerator and denominator.

$$
\displaystyle \lim_{x\to 0} \dfrac{4+x-4}{x\left ( \sqrt{4+x}+2\right )}= \displaystyle \lim_{x\to 0} \dfrac{x}{x\left ( \sqrt{4+x}+2\right )}
$$

Now when we look at this function, we see that there is a factor of $x$ in the numerator and there is a factor of $x$ in the denominator. We can cancel these two factors. Again remember, state your restrictions.

$$
\displaystyle \lim_{x\to 0} \dfrac{x}{x\left ( \sqrt{4+x}+2\right )}= \displaystyle \lim_{x\to 0} \dfrac{1}{ \sqrt{4+x}+2}
$$

Now when we substitute $x$ as $0$ into the expression, we see that we are able to evaluate.

$$
\displaystyle \lim_{x\to 0} \dfrac{1}{ \sqrt{4+x}+2}= \dfrac{1}{\sqrt{4+(0)} +2}
$$

So the limit, as $x$ approaches $0$, for this function is one quarter.

$$
\dfrac{1}{\sqrt{4+(0)} +2}= \dfrac{1}{4}
$$

Putting it all together, we have

$$
\begin{align*}\displaystyle &\lim_{x\to 0} \dfrac{\sqrt{4+x}-2}{x} \\= \displaystyle &\lim_{x\to 0} \left ( \dfrac{\sqrt{4+x}-2}{x} \right ) \left ( {\color{BrickRed} \dfrac{\sqrt{4+x}+2}{\sqrt{4+x}+2}}\right ) &\text{rationalizing using the conjuagate}\\ = \displaystyle &\lim_{x\to 0} \dfrac{4+x-4}{x\left ( \sqrt{4+x}+2\right )}\\ = \displaystyle &\lim_{x\to 0} \dfrac{x}{x\left ( \sqrt{4+x}+2\right )}\\ = \displaystyle &\lim_{x\to 0} \dfrac{1}{ \sqrt{4+x}+2} &\text{since }x\neq 0\\ = &\dfrac{1}{\sqrt{4+(0)} +2} &\text{applying limit properties}\\ = &\dfrac{1}{4}\end{align*}
$$

Again, we were able to evaluate this limit by applying our limit properties.

#### Check Your Understanding C

##### Question

Evaluate the limit of the given indeterminate quotient.

$\displaystyle \lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16}\right)$

??? success "Answer"

    $\displaystyle \lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16}\right) =\frac{1}{8}$

    **Feedback**

    The limit exists because the fraction can be simplified as follows:

    $\begin{aligned} \lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16}\right) &=\lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16} \cdot \frac{\sqrt{x}+4}{\sqrt{x}+4}\right) \\ &=\lim _{x \rightarrow 16}\left(\frac{x-16}{(x-16)(\sqrt{x}+4)}\right) \\ &=\lim _{x \rightarrow 16}\left(\frac{1}{\sqrt{x}+4}\right) \\ &=\frac{1}{\sqrt{16}+4} \\ &=\frac{1}{8} \end{aligned}$

## Lesson Part 2

### Summary

We now present a similar summary as was done at the end of the previous module. Consider $\displaystyle \lim_{x\to a} f(x)$.

In general, $\displaystyle \lim_{x\to a} f(x)$ exists if the function, $f(x)$, approaches the same finite value as $x$ approaches $a$ from the right and from the left.

If either one-sided limit does not exist, or they are not equal, then we say that the limit does not exist.

When dealing with functions containing radicals, for example $\sqrt{x}$, we will often have a restricted domain.

As such, it often only makes sense to talk about the limit from one side instead of both sides, ignoring the direction that is not in the domain.

For example, we may say that $\displaystyle \lim_{x\to 0} \sqrt{x} =0$ even though it is really a right-handed limit.

The following methods can be used to evaluate the limit of a function containing a radical.

**1.** First, if the function is continuous at the limit point, then we proceed as in the previous module. If the function is continuous at $x=a$, then substitute the desired value, $a$, into the expression to find $f(a)$. In this case $\displaystyle \lim_{x\to a} f(x)=f(a)$.

**2.** If the function is a fraction with indeterminate form $f(x)=\frac{0}{0}$ when $x=a$ (but no immediate cancellation is possible), then we proceed by rationalizing either the numerator or the denominator, wherever the radical appears.

Recall that if the numerator or denominator contains a radical within a binomial expression, you will need to rationalize by multiplying by the conjugate.

After rationalizing, simplify the fraction as much as possible.

If the simplified expression is no longer of indeterminate form $\frac{0}{0}$, then attempt to substitute the limit point, $x=a$, into the simplified expression for $f(x)$.

Here, we have two cases depending on what the new denominator of the simplified expression looks like.

<!-- -->

-   If the (new) denominator evaluates to a non-zero number, then the function has a hole at $x=a$. Moreover, the value of the limit is the value of the simplified expression with $x=a$ substituted.
-   If the (new) denominator still evaluates to zero, then the limit does not exist.

So why is this? Well, since we're assuming it's no longer in indeterminant form $0$ over $0$ when $x = a$, then it must be of the form $c$ over $0$ for some non-zero $c$. So the function values must approach either positive or negative infinity as $x$ approaches $a$ from either side.

We conclude with the following remark that addresses some cases not addressed in the above method.

**Note**:\
If $f(x)$ is a fraction with determinate form at $x=a$, then you can find the limit using the usual analysis. If $f(x)$ is a fraction with indeterminate form $\frac{\infty}{\infty}$, then we may need additional tools to evaluate the limit. One such tool is called l'Hospital's rule, which will be discussed in a later unit.

### Examples

#### Challenge Problem

*Try this on your own and then click play to see the solution.*\
What values of $a$ and $b$ make this statement correct?

$$
\lim_{x\to 0} \dfrac{\sqrt{ax+b}-4}{x} = 3
$$

??? success "Solution"

    $$
    \begin{align*}L &=\lim_{x\to 0} \left ( \dfrac{\sqrt{ax+b}-4}{x}\right ) \left ( \dfrac{\sqrt{ax+b}+4}{\sqrt{ax+b}+4}\right )\\ &= \lim_{x\to 0} \dfrac{(ax+b)-16}{x\left ( \sqrt{ax+b}+4\right)}\end{align*}
    $$

    Setting $b=16$ allows us to cancel the factor of $x$ in the denominator with a factor of $x$ in the numerator.

    $$
    \begin{align*}L &=\lim_{x\to 0} \dfrac{ax+(16)-16}{x\left ( \sqrt{ax+(16)}+4\right)} \\ &= \lim_{x\to 0} \dfrac{ax}{x\left ( \sqrt{ax+16}+4\right )}\\ &=\lim_{x\to 0} \dfrac{a}{\sqrt{ax+16}+4}\end{align*}
    $$

    When $x=0$, $\dfrac{a}{\sqrt{a(0)+16}+4} = \dfrac{a}{8}$.

    Therefore, to have $L=3$, we would need $a=24$.

    We can check our work.

    If $a=24$ and $b=16$, then

    $$
    \begin{align*} L &= \lim_{x\to 0} \dfrac{(24)x+(16)-(16)}{x\left (\sqrt{(24)x+(16)} +4\right )} \\ &= \lim_{x\to 0} \dfrac{24x}{x\left (\sqrt{24x+16}+4 \right )} \\ &= \lim_{x\to 0} \dfrac{24}{\sqrt{24x+16}+4} \\ &= \dfrac{24}{\sqrt{24(0)+16}+4} \\ & = \dfrac{24}{8} \\ &= 3\end{align*}
    $$

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01—Version 1 |
| Lesson Part 1: Check Your Understanding B | Question 02—Version 1 |
| Lesson Part 1: Check Your Understanding C | Question 04—Version 3 |

## Review

### Question 01—Version 1

Rationalize the denominator of the following expression, $\dfrac{3}{\sqrt{8}-\sqrt{5}}$. Simplify your answer.

For example, the expression $\dfrac{\sqrt{5}}{\sqrt{5}-\sqrt{2}}$ simplifies to $\dfrac{5+\sqrt{10}}{3}$.

#### Answer—Version 1

$\displaystyle \frac{3}{\sqrt{8}-\sqrt{5}} =\sqrt{8}+\sqrt{5}$

#### Feedback—Version 1

$\begin{aligned} \frac{3}{\sqrt{8}-\sqrt{5}} &=\left(\frac{3}{\sqrt{8}-\sqrt{5}}\right)\left(\frac{\sqrt{8}+\sqrt{5}}{\sqrt{8}+\sqrt{5}}\right) \\ &=\frac{3(\sqrt{8}+\sqrt{5})}{8-5} \\ &=\frac{3(\sqrt{8}+\sqrt{5})}{3} \\ &=\sqrt{8}+\sqrt{5} \end{aligned}$

### Question 01—Version 2

Rationalize the denominator of the following expression, $\displaystyle\frac{6 \sqrt{5}-\sqrt{6}}{4 \sqrt{6}+\sqrt{5}}$. Simplify your answer.

For example, the expression $\dfrac{\sqrt{5}}{\sqrt{5}-\sqrt{2}}$ simplifies to $\dfrac{5+\sqrt{10}}{3}$.

#### Answer—Version 2

$\displaystyle \frac{6 \sqrt{5}-\sqrt{6}}{4 \sqrt{6}+\sqrt{5}} =\frac{-54}{91}+\frac{25}{91} \sqrt{30}$

#### Feedback—Version 2

$\begin{aligned} \frac{6 \sqrt{5}-\sqrt{6}}{4 \sqrt{6}+\sqrt{5}} &=\left(\frac{6 \sqrt{5}-\sqrt{6}}{4 \sqrt{6}+\sqrt{5}}\right)\left(\frac{4 \sqrt{6}-\sqrt{5}}{4 \sqrt{6}-\sqrt{5}}\right) \\ &=\frac{6 \cdot 4 \sqrt{6 \cdot 5}-6 \cdot 5-6 \cdot 4+\sqrt{6 \cdot 5}}{6 \cdot 4^2-5} \\ &=\frac{-54+25 \sqrt{30}}{91} \\ &=\frac{-54}{91}+\frac{25}{91} \sqrt{30} \end{aligned}$

### Question 01—Version 3

Rationalize the denominator of the following expression, $\displaystyle\frac{\sqrt{5}-\sqrt{2}}{\sqrt{5}+\sqrt{2}}$. Simplify your answer.\
For example, the expression $\dfrac{\sqrt{5}}{\sqrt{5}-\sqrt{2}}$ simplifies to $\dfrac{5+\sqrt{10}}{3}$.

#### Answer—Version 3

$\displaystyle \frac{\sqrt{5}-\sqrt{2}}{\sqrt{5}+\sqrt{2}} =\frac{7}{3}-\frac{2}{3} \sqrt{10}$

#### Feedback—Version 3

$\begin{aligned} \frac{\sqrt{5}-\sqrt{2}}{\sqrt{5}+\sqrt{2}} &=\left(\frac{\sqrt{5}-\sqrt{2}}{\sqrt{5}+\sqrt{2}}\right)\left(\frac{\sqrt{5}-\sqrt{2}}{\sqrt{5}-\sqrt{2}}\right) \\ &=\frac{5-2 \sqrt{2 \cdot 5}+2}{5-2} \\ &=\frac{7-2 \sqrt{10}}{3} \\ &=\frac{7}{3}-\frac{2}{3} \sqrt{10} \end{aligned}$

### Question 01—Version 4

Rationalize the denominator of the following expression, $\displaystyle\frac{3 \sqrt{7}}{3 \sqrt{7}+5 \sqrt{3}}$. Simplify your answer.\
For example, the expression $\dfrac{\sqrt{5}}{\sqrt{5}-\sqrt{2}}$ simplifies to $\dfrac{5+\sqrt{10}}{3}$.

#### Answer—Version 4

$\displaystyle \frac{3 \sqrt{7}}{3 \sqrt{7}+5 \sqrt{3}} =\frac{-21}{4}+\frac{5}{4} \sqrt{21}$

#### Feedback—Version 4

$\begin{aligned} \frac{3 \sqrt{7}}{3 \sqrt{7}+5 \sqrt{3}} &=\left(\frac{3 \sqrt{7}}{3 \sqrt{7}+5 \sqrt{3}}\right)\left(\frac{3 \sqrt{7}-5 \sqrt{3}}{3 \sqrt{7}-5 \sqrt{3}}\right) \\ &=\frac{3 \sqrt{7}(3 \sqrt{7}-5 \sqrt{3})}{63-75} \\ &=\frac{63-15 \sqrt{21}}{-12} \\ &=\frac{-21}{4}+\frac{5}{4} \sqrt{21} \end{aligned}$

### Question 02—Version 1

Rationalize the numerator of the following expression and simplify the fraction.

$\displaystyle\frac{\sqrt{x+2}-\sqrt{x}}{2}$

#### Answer—Version 1

$\displaystyle \frac{\sqrt{x+2}-\sqrt{x}}{2} =\frac{1}{\sqrt{x+2}+\sqrt{x}}$

#### Feedback—Version 1

$\begin{aligned} \frac{\sqrt{x+2}-\sqrt{x}}{2} &=\left(\frac{\sqrt{x+2}-\sqrt{x}}{2}\right)\left(\frac{\sqrt{x+2}+\sqrt{x}}{\sqrt{x+2}+\sqrt{x}}\right) \\ &=\frac{(x+2)-x}{2(\sqrt{x+2}+\sqrt{x})} \\ &=\frac{2}{2(\sqrt{x+2}+\sqrt{x})} \\ &=\frac{1}{\sqrt{x+2}+\sqrt{x}} \end{aligned}$

### Question 02—Version 2

Rationalize the numerator of the following expression and simplify the fraction assuming that $x \neq 0$.

$\displaystyle \frac{\sqrt{x+4}-2}{x}$

#### Answer—Version 2

$\displaystyle \frac{\sqrt{x+4}-2}{x} =\frac{1}{\sqrt{x+4}+2}, \text { if } x \neq 0$

#### Feedback—Version 2

$\begin{aligned} \frac{\sqrt{x+4}-2}{x} &=\left(\frac{\sqrt{x+4}-2}{x}\right)\left(\frac{\sqrt{x+4}+2}{\sqrt{x+4}+2}\right) \\ &=\frac{(x+4)-4}{(x)(\sqrt{x+4}+2)} \\ &=\frac{x}{(x)(\sqrt{x+4}+2)} \\ &=\frac{1}{\sqrt{x+4}+2}, \text { if } x \neq 0 \end{aligned}$

### Question 02—Version 3

Rationalize the numerator of the following expression and simplify the fraction assuming that $x \neq 9$.

$\displaystyle\frac{\sqrt{x}-3}{x-9}$

#### Answer—Version 3

$\displaystyle \frac{\sqrt{x}-3}{x-9} =\frac{1}{(\sqrt{x}+3)}, \text { if } x \neq 9$

#### Feedback—Version 3

$\begin{aligned} \frac{\sqrt{x}-3}{x-9} &=\frac{\sqrt{x}-3}{x-9} \cdot \frac{\sqrt{x}+3}{\sqrt{x}+3} \\ &=\frac{x-9}{(x-9)(\sqrt{x}+3)} \\ &=\frac{1}{(\sqrt{x}+3)}, \text { if } x \neq 9 \end{aligned}$

### Question 03—Version 1

Evaluate the following limit.

$\displaystyle \lim _{x \rightarrow 4}\left(\sqrt{\frac{-3 x+2}{-2 x+3}}\right)$

#### Answer—Version 1

$\displaystyle \lim _{x \rightarrow 4}\left(\sqrt{\frac{-3 x+2}{-2 x+3}}\right) \approx 1.414214$

#### Feedback—Version 1

Since the function $\sqrt{\dfrac{-3 x+2}{-2 x+3}}$ is continuous at $x=4$, we can evaluate this limit by substituting the value $x=4$ into the given expression.

$\begin{aligned} \lim _{x \rightarrow 4}\left(\sqrt{\frac{-3 x+2}{-2 x+3}}\right) &=\sqrt{\frac{(-3)(4)+2}{(-2)(4)+3}} \\ &=\sqrt{\frac{-10}{-5}} \\ & \approx 1.414214 \end{aligned}$

### Question 03—Version 2

Evaluate the following limit.

$\displaystyle \lim _{x \rightarrow 2}\left(\sqrt{2+\sqrt{-1+x}}\right)$

#### Answer—Version 2

$\displaystyle \lim _{x \rightarrow 2}(\sqrt{2+\sqrt{-1+x}}) =1.732051$

#### Feedback—Version 2

Since the function $\sqrt{2+\sqrt{-1+x}}$ is continuous at $x=2$, we can evaluate this limit by substituting the value $x=2$ into the given expression.

$\begin{aligned} \lim _{x \rightarrow 2}(\sqrt{2+\sqrt{-1+x}}) &=\sqrt{2+\sqrt{-1+(2)}} \\ &=1.732051 \end{aligned}$

### Question 03—Version 3

Evaluate the following limit.

$\displaystyle \lim _{x \rightarrow-5}\left(\sqrt{-3 x+2}+\frac{3}{\sqrt{-2 x+1}}\right)^3$

#### Answer—Version 3

$\displaystyle \lim _{x \rightarrow-5}\left(\sqrt{-3 x+2}+\frac{3}{\sqrt{-2 x+1}}\right)^3 \approx 127.084455$

#### Feedback—Version 3

Since the function $\left(\sqrt{-3 x+2}+\dfrac{3}{\sqrt{-2 x+1}}\right)^3$ is continuous at $x=-5$, we can evaluate this limit by substituting the value $x=-5$ into the given expression.

$\begin{aligned} \lim _{x \rightarrow-5}\left(\sqrt{-3 x+2}+\frac{3}{\sqrt{-2 x+1}}\right)^3 &=\left(\sqrt{(-3)(-5)+2}+\frac{3}{\sqrt{(-2)(-5)+1}}\right)^3 \\ &=\left(\sqrt{17}+\frac{3}{\sqrt{11}}\right)^3 \\ & \approx 127.084455 \end{aligned}$

### Question 04—Version 1

Evaluate the limit of the given indeterminate quotient.

$\displaystyle \lim _{x \rightarrow 0}\left(\frac{\sqrt{16+x}-4}{x}\right)$

#### Answer—Version 1

$\displaystyle \lim _{x \rightarrow 0}\left(\frac{\sqrt{16+x}-4}{x}\right) =\frac{1}{8}$

#### Feedback—Version 1

The limit exists because the fraction can be simplified as follows:

$\begin{aligned} \lim _{x \rightarrow 0}\left(\frac{\sqrt{16+x}-4}{x}\right) &=\lim _{x \rightarrow 0}\left(\frac{\sqrt{16+x}-4}{x} \cdot \frac{\sqrt{16+x}+4}{\sqrt{16+x}+4}\right) \\ &=\lim _{x \rightarrow 0}\left(\frac{(16+x)-16}{x(\sqrt{16+x}+4)}\right) \\ &=\lim _{x \rightarrow 0}\left(\frac{x}{x(\sqrt{16+x}+4)}\right) \\ &=\lim _{x \rightarrow 0}\left(\frac{1}{(\sqrt{16+x}+4)}\right) \\ &=\frac{1}{(\sqrt{16+0}+4)} \\ &=\frac{1}{8} \end{aligned}$

### Question 04—Version 2

Evaluate the limit of the given indeterminate quotient.

$\displaystyle \lim _{x \rightarrow 0}\left(\frac{\sqrt{16-x}-\sqrt{16+x}}{x}\right)$

#### Answer—Version 2

$\displaystyle \lim _{x \rightarrow 0}\left(\frac{\sqrt{16-x}-\sqrt{16+x}}{x}\right) =-\frac{1}{4}$

#### Feedback—Version 2

The limit exists because the fraction can be simplified as follows:

$\begin{aligned} \lim _{x \rightarrow 0}\left(\frac{\sqrt{16-x}-\sqrt{16+x}}{x}\right) &=\lim _{x \rightarrow 0}\left(\frac{\sqrt{16-x}-\sqrt{16+x}}{x} \cdot \frac{\sqrt{16-x}+\sqrt{16+x}}{\sqrt{16-x}+\sqrt{16+x}}\right) \\ &=\lim _{x \rightarrow 0}\left(\frac{(16-x)-(16+x)}{x(\sqrt{16-x}+\sqrt{16+x})}\right) \\ &=\lim _{x \rightarrow 0}\left(\frac{-2 x}{x(\sqrt{16-x}+\sqrt{16+x})}\right) \\ &=\lim _{x \rightarrow 0}\left(\frac{-2}{\sqrt{16-x}+\sqrt{16+x}}\right) \\ &=\frac{-2}{\sqrt{16-0}+\sqrt{16+0}} \\ &=-\frac{2}{2 \sqrt{16}} \\ &=-\frac{1}{4} \end{aligned}$

### Question 04—Version 3

Evaluate the limit of the given indeterminate quotient.

$\displaystyle \lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16}\right)$

#### Answer—Version 3

$\displaystyle \lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16}\right) =\frac{1}{8}$

#### Feedback—Version 3

The limit exists because the fraction can be simplified as follows:

$\begin{aligned} \lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16}\right) &=\lim _{x \rightarrow 16}\left(\frac{\sqrt{x}-4}{x-16} \cdot \frac{\sqrt{x}+4}{\sqrt{x}+4}\right) \\ &=\lim _{x \rightarrow 16}\left(\frac{x-16}{(x-16)(\sqrt{x}+4)}\right) \\ &=\lim _{x \rightarrow 16}\left(\frac{1}{\sqrt{x}+4}\right) \\ &=\frac{1}{\sqrt{16}+4} \\ &=\frac{1}{8} \end{aligned}$

### Question 04—Version 4

Evaluate the limit of the given indeterminate quotient.

$\displaystyle \lim _{x \rightarrow 16}\left(\frac{x-16}{\sqrt{x}-4}\right)$

#### Answer—Version 4

$\displaystyle \lim _{x \rightarrow 16}\left(\frac{x-16}{\sqrt{x}-4}\right) =8$

#### Feedback—Version 4

The limit exists because the fraction can be simplified as follows:

$\begin{aligned} \lim _{x \rightarrow 16}\left(\frac{x-16}{\sqrt{x}-4}\right) &=\lim _{x \rightarrow 16}\left(\frac{x-16}{\sqrt{x}-4} \cdot \frac{\sqrt{x}+4}{\sqrt{x}+4}\right) \\ &=\lim _{x \rightarrow 16}\left(\frac{(x-16)(\sqrt{x}+4)}{x-16}\right) \\ &=\lim _{x \rightarrow 16}(\sqrt{x}+4) \\ &=\sqrt{16}+4 \\ &=8 \end{aligned}$

## Exercises

1.  For each function $f(x)$, find the values of $x$ such that $f(x)$ is continuous (including continuous from the right or the left) and evaluate the given limit.

    <!-- -->

    a.  $f(x) = \sqrt{x} - \dfrac{1}{\sqrt{4x}}, ~~ \displaystyle \lim_{x \rightarrow 4} f(x)$
    b.  $f(x) = \sqrt{8+ \sqrt{x+3}}, ~~ \displaystyle \lim_{x \rightarrow -2} f(x)$
    c.  $f(x) = x^{2} \sqrt{x-5}, ~~ \displaystyle \lim_{x \rightarrow 5^{+}} f(x)$

2.  Evaluate the given limit, or explain why the limit does not exist.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow -2^{-}} \sqrt{4-x^{2}}$
    b.  $\displaystyle \lim_{x \rightarrow -2^{+}} \sqrt{4-x^{2}}$
    c.  $\displaystyle \lim_{x \rightarrow -2} \sqrt{4-x^{2}}$

3.  Find $\displaystyle \lim_{x \rightarrow 0^{+}} \dfrac{x^{2}}{\sqrt{3x}}$, or explain why the limit does not exist.

4.  By factoring the denominator, find all values of $x$ for which the function $f(x) = \dfrac{\sqrt{x+2}-2}{x^{2} - x - 2}$ is discontinuous. By rationalizing the numerator, determine the type of discontinuity at each point: jump, removable, or infinite.

5.  Evaluate the following limits by rationalizing either the numerator or the denominator.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 4} \dfrac{x-4}{\sqrt{x} - 2}$
    b.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{\sqrt{1-x}-1}{x}$
    c.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{3x}{3-\sqrt{x+9}}$
    d.  $\displaystyle \lim_{x \rightarrow 6} \dfrac{x-6}{\sqrt{x-2}-2}$
    e.  $\displaystyle \lim_{x \rightarrow \frac{1}{9}} \dfrac{1-9x}{\sqrt{x}-3x}$
    f.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{2 - \sqrt{4 + x}}{x^{2}}$

6.  Verify that each quotient is indeterminate, and then evaluate the given limit, if it exists.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{\sqrt{9-x} - \sqrt{9+x}}{x}$
    b.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{x^{2} + x}{x\sqrt{x^{2} + 2}}$
    c.  $\displaystyle \lim_{x \rightarrow 1} \dfrac{x-1}{\sqrt{1+x} - \sqrt{1+x^{2}}}$
    d.  $\displaystyle \lim_{x \rightarrow -4} \dfrac{4 - \sqrt{20+x}}{x^{2} + 8x + 16}$
    e.  $\displaystyle \lim_{x \rightarrow 1} \dfrac{(2x-3)\left(\sqrt{x}-1\right)}{(2x+3)(x-1)}$
    f.  $\displaystyle \lim_{x \rightarrow 25} \dfrac{x-7\sqrt{x}+10}{\sqrt{x}-5}$

7.  Evaluate the following limits, and explain the meaning of the limit terms of the instantaneous rate of change of a function.

    <!-- -->

    a.  $\displaystyle \lim_{h \rightarrow 0} \dfrac{\sqrt{4+h}-2}{h}$
    b.  $\displaystyle \lim_{h \rightarrow 0} \dfrac{\dfrac{1}{\sqrt{1+h}} - 1}{h}$

8.  Let $a$ be a positive real number. Evaluate the following limits in terms of $a$.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{\sqrt{a^{2} + x} - a}{x}$
    b.  $\displaystyle \lim_{x \rightarrow 0} \dfrac{\sqrt{a^{2} - x} - \sqrt{a^{2} + x}}{x}$.

9.  Find the value of $a$ for which the following limit statement is true:

    $$
    \lim_{x \rightarrow 1} \dfrac{\sqrt{a-x} - \sqrt{3+x}}{x-1} = - \frac{1}{2}.
    $$

10. Evaluate

    $$
    \displaystyle \lim_{x \rightarrow 0} \dfrac{\sqrt[3]{x+27} - 3}{x}
    $$

    by introducing a new variable $u$ with $u = \sqrt[3]{x+27}$ and rewriting the limit in question in terms of the variable $u$.

??? success "Answers"

    1.  <!-- -->

        a.  Continuous on the interval $x \gt 0$. The limit is $\frac{7}{4}$.
        b.  Continuous on the interval $x \gt -3$ and continuous from the right at $x=-3$. The limit is $3$.
        c.  Continuous on the interval $x \gt 5$ and continuous from the right at $x=5$. The limit is $0$.

    2.  <!-- -->

        a.  Function undefined for $x \lt -2$; limit does not exist.
        b.  $0$
        c.  Function undefined for $x \lt -2$; left-hand limit does not exist and hence limit does not exist.

    3.  $0$

    4.  $f(x)$ is discontinuous at the points $x = 2$ (removable discontinuity) and $x = -1$ (infinite discontinuity).

    5.  <!-- -->

        a.  $4$
        b.  $-\frac{1}{2}$
        c.  $-18$
        d.  $4$
        e.  $6$
        f.  Does not exist

    6.  <!-- -->

        a.  $-\frac{1}{3}$
        b.  $\frac{\sqrt{2}}{2}$
        c.  $-2\sqrt{2}$
        d.  Limit does not exist.
        e.  $-\frac{1}{10}$
        f.  $3$

    7.  <!-- -->

        a.  $\frac{1}{4}$; The instantaneous rate of change of the function $f(x) = \sqrt{x}$ at $x = 4$.
        b.  $-\frac{1}{2}$; The instantaneous rate of change of the function $f(x) = \dfrac{1}{ \sqrt{x}}$ at $x = 1$.

    8.  <!-- -->

        a.  $\frac{1}{2a}$
        b.  $-\frac{1}{a}$

    9.  $a = 5$

    10. $\frac{1}{27}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $4-x^{2} \lt 0$ for all $x \lt -2$, the function $f(x) = \sqrt{4-x^{2}}$ is undefined on the interval $x \lt -2$. Therefore, the left hand limit does not exist.
        b.  $\displaystyle \lim_{x \rightarrow -2^{+}} \sqrt{4-x^{2}} = \sqrt{4 - (-2)^{2}}=4 - 4 = 0$.
        c.  Since $\displaystyle \lim_{x \rightarrow -2^{-}} \sqrt{4-x^{2}}$ does not exist, $\displaystyle \lim_{x \rightarrow -2} \sqrt{4-x^{2}}$ does not exist.

    3.  There is no solution provided for this question.

    4.  First note that the function is undefined for $x \lt -2$. Factoring the denominator gives

        $$
        f(x) = \frac{\sqrt{x+2}-2}{x^{2} - x - 2} = \frac{\sqrt{x+2}-2}{(x-2)(x+1)}
        $$

        and so $f(x)$ is discontinuous at the points $x = 2$ and $x = -1$. To determine whether the discontinuities are removable or infinite, rationalize the numerator by multiplying by the conjugate:

        $$
        \left (\frac{\sqrt{x+2}-2}{(x-2)(x+1)}\right)~ \left(\frac{\sqrt{x+2} + 2}{\sqrt{x+2} + 2}\right)= \frac{(x+2) - 4}{(x-2)(x+1)\left(\sqrt{x+2} + 2\right) } = \frac{x-2}{(x-2)(x+1)\left(\sqrt{x+2} + 2\right) }
        $$

        The factor of $x-2$ in the denominator cancels with the factor in the numerator, so $f(x)$ has a removable discontinuity at $x=2$. Since no term in the numerator cancels with the factor of $x+1$ in the denominator, $f(x)$ has an infinite discontinuity at $x=-1$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Rationalizing the numerator by multiplying by its conjugate:

            $$
            \begin{align*} \lim_{x \rightarrow 0} \dfrac{\sqrt{9-x} - \sqrt{9+x}}{x} &= \lim_{x \rightarrow 0} \left (\dfrac{\sqrt{9-x} - \sqrt{9+x}}{x} \right) ~\left(\frac{\sqrt{9-x} + \sqrt{9+x}}{\sqrt{9-x} + \sqrt{9+x}}\right)\\ &= \lim_{x \rightarrow 0} \frac{(9-x) - (9+x)}{x \left(\sqrt{9-x} + \sqrt{9+x}\right)} \\ &= \lim_{x \rightarrow 0} \frac{-2x}{x \left(\sqrt{9-x} + \sqrt{9+x}\right)} \\ &= \lim_{x \rightarrow 0} \frac{-2}{ \left(\sqrt{9-x} + \sqrt{9+x}\right)} \\ &= \frac{-2}{ \left(\sqrt{9-0} + \sqrt{9+0}\right)}\\ &= \frac{-2}{3+3} = -\frac{1}{3} \end{align*}
            $$

        b.  Factoring the numerator gives

            $$
            \dfrac{x^{2} + x}{x\sqrt{x^{2} + 2}} = \dfrac{x(x+1)}{x\sqrt{x^{2} + 2}}
            $$

            and so there is a removable discontinuity at $x = 0$. Then, we have

            $$
            \lim_{x \rightarrow 0} \dfrac{x(x+1)}{x\sqrt{x^{2} + 2}} = \lim_{x \rightarrow 0} \dfrac{x+1}{\sqrt{x^{2} + 2}} = \frac{0+1}{\sqrt{0^{2} + 2}} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2}
            $$

            using the limit laws.

        c.  Rationalizing the denominator by multiplying by the conjugate:

            $$
            \begin{align*} \lim_{x \rightarrow 1} \dfrac{x-1}{\sqrt{1+x} - \sqrt{1+x^{2}}} &=\lim_{x \rightarrow 1} \left (\dfrac{x-1}{\sqrt{1+x} - \sqrt{1+x^{2}}} \right) ~\left(\frac{\sqrt{1+x} + \sqrt{1+x^{2}}}{\sqrt{1+x} +\sqrt{1+x^{2}}}\right)\\ &= \lim_{x \rightarrow 1} \frac{(x-1) \left(\sqrt{1+x} +\sqrt{1+x^{2}}\right)}{(1+x) - (1+x^{2})} \\ &= \lim_{x \rightarrow 1} \frac{(x-1) \left(\sqrt{1+x} +\sqrt{1+x^{2}}\right)}{x- x^{2}} \\ &= \lim_{x \rightarrow 1} \frac{(x-1) \left(\sqrt{1+x} +\sqrt{1+x^{2}}\right)}{x(1-x)} \\ &= \lim_{x \rightarrow 1} \frac{-\left(\sqrt{1+x} +\sqrt{1+x^{2}}\right)}{x} & \text{since }x \neq 1 \\ &= \lim_{x \rightarrow 1} \frac{-\left(\sqrt{1+1} +\sqrt{1+1}\right)}{1} \\ &= -2\sqrt{2} \end{align*}
            $$

        d.  Factor the denominator to obtain $\dfrac{4 - \sqrt{20+x}}{x^{2} + 8x + 16} = \dfrac{4 - \sqrt{20+x}}{(x+4)^{2}}$. Multiplying by the conjugate of the numerator,

            $$
            \begin{align*} \lim_{x \rightarrow -4} \dfrac{4 - \sqrt{20+x}}{(x+4)^{2}} &= \lim_{x \rightarrow -4} \left ( \dfrac{4 - \sqrt{20+x}}{(x+4)^{2}} \right)~ \left(\frac{4 + \sqrt{20+x}}{4 + \sqrt{20+x}}\right) \\ &= \lim_{x \rightarrow -4} \frac{16 - (20+x)}{(x+4)^{2} \left(4 + \sqrt{20+x}\right)} \\ &= \lim_{x \rightarrow -4} \frac{-4-x}{(x+4)^{2} \left(4 + \sqrt{20+x}\right)} \\ &= \lim_{x \rightarrow -4} \frac{-1}{(x+4) \left(4 + \sqrt{20+x}\right)} & \text{ since } x \neq -4 \end{align*}
            $$

            Since there is a factor of $x+4$ in the denominator and the numerator is a constant, this limit does not exist. In particular,

            $$
            \lim_{x \rightarrow -4^{+}} \frac{-1}{(x+4) \left(4 + \sqrt{20+x}\right)} \rightarrow \frac{(-1)}{(0^{+})(8)} \rightarrow -\infty
            $$

            and

            $$
            \lim_{x \rightarrow -4^{-}} \frac{-1}{(x+4) \left(4 + \sqrt{20+x}\right)} \rightarrow \frac{(-1)}{(0^{-})(8) }\rightarrow \infty
            $$

        e.  Rationalizing the numerator gives the following:

            $$
            \begin{align*} \lim_{x \rightarrow 1} \dfrac{(2x-3)\left(\sqrt{x}-1\right)}{(2x+3)(x-1)} &= \lim_{x \rightarrow 1} \left (\dfrac{(2x-3)\left(\sqrt{x}-1\right)}{(2x+3)(x-1)} \right)~ \left(\frac{\sqrt{x}+1}{\sqrt{x}+1}\right) \\ &= \lim_{x \rightarrow 1} \frac{(2x-3)(x-1)}{(2x+3)(x-1)\left(\sqrt{x}+1\right)} \\ &= \lim_{x \rightarrow 1} \frac{(2x-3)}{(2x+3)\left(\sqrt{x}+1\right)} & \text{since } x \neq 1\\ &= \frac{(2-3)}{(2+3)(1+1)} & \text{using limit laws}\\ &= -\frac{1}{10} \end{align*}
            $$

        f.  Treating the function $g(x) = x - 7\sqrt{x} +10$ as a polynomial in $\sqrt{x}$, we have

            $$
            g(x) = \left(\sqrt{x}\right)^{2} - 7 \sqrt{x} + 10= \left(\sqrt{x} - 5\right)\left(\sqrt{x} - 2\right)
            $$

            Therefore,

            $$
            \lim_{x \rightarrow 25} \dfrac{x-7\sqrt{x}+10}{\sqrt{x}-5} = \lim_{x \rightarrow 25} \dfrac{\left(\sqrt{x} - 5\right)\left(\sqrt{x} - 2\right)}{\sqrt{x}-5} \underbrace{=}_{x\neq 25} \lim_{x \rightarrow 25} \left(\sqrt{x} - 2\right) = 5 - 2 = 3
            $$

    7.  There is no solution provided for this question.

    8.  Let $a$ be a positive real number.

        <!-- -->

        a.  Proceed by rationalizing the numerator:

            $$
            \begin{align*} \lim_{x \rightarrow 0} \dfrac{\sqrt{a^{2} + x} - a}{x} &= \lim_{x \rightarrow 0} \left (\dfrac{\sqrt{a^{2} + x} - a}{x} \right)~ \left(\frac{\sqrt{a^{2} + x} + a}{\sqrt{a^{2} + x} + a}\right) \\ &= \lim_{x \rightarrow 0} \dfrac{(a^{2}+x) - a^{2}}{x \left(\sqrt{a^{2} + x} + a\right)}\\ &= \lim_{x \rightarrow 0} \dfrac{x}{x \left(\sqrt{a^{2} + x} + a\right)}\\ &= \lim_{x \rightarrow 0} \dfrac{1}{\sqrt{a^{2} + x} + a} & \text{since } x\neq 0\\ &= \dfrac{1}{\sqrt{a^{2} + 0} + a} \\ &= \dfrac{1}{a + a} & \text{since } a\gt 0\\ &= \frac{1}{2a} \end{align*}
            $$

        b.  Rationalizing the numerator gives:

            $$
            \begin{align*} \lim_{x \rightarrow 0} \dfrac{\sqrt{a^{2} - x} - \sqrt{a^{2} + x}}{x} &= \lim_{x \rightarrow 0} \left (\dfrac{\sqrt{a^{2} - x} - \sqrt{a^{2} + x}}{x}\right)~ \left(\frac{\sqrt{a^{2} - x} +\sqrt{a^{2} + x}}{\sqrt{a^{2} - x} + \sqrt{a^{2} + x}}\right) \\ &= \lim_{x \rightarrow 0} \frac{(a^{2} -x) - (a^{2} + x)}{x \left( \sqrt{a^{2} - x} + \sqrt{a^{2} + x}\right)}\\ &= \lim_{x \rightarrow 0} \frac{-2x}{x \left( \sqrt{a^{2} - x} + \sqrt{a^{2} + x}\right)}\\ &= \lim_{x \rightarrow 0} \frac{-2}{ \sqrt{a^{2} - x} + \sqrt{a^{2} + x}} & \text{since } x\neq 0\\ &= \frac{-2}{ \sqrt{a^{2} - 0} + \sqrt{a^{2} + 0}}\\ &= - \frac{2}{2a} = - \frac{1}{a} & \text{since } a\gt 0 \end{align*}
            $$

    9.  There is no solution provided for this question.

    10. Introduce a new variable $u$, and define $u = \sqrt[3]{x+27}$. Then $u^{3} = x+27$ and $x = u^{3} - 27$. Observe that if $x \rightarrow 0$ then $u \rightarrow \sqrt{0+27} = 3$ and if $u \rightarrow 3$ then $x \rightarrow 3^{3} - 27 = 0$.

        Rewriting the function in the question in terms of the variable $u$,

        $$
        \frac{\sqrt[3]{x+27} - 3}{x} = \frac{u - 3}{u^{3} - 27}
        $$

        we conclude that

        $$
        \displaystyle \lim_{x \rightarrow 0} \dfrac{\sqrt[3]{x+27} - 3}{x} = \lim_{u \rightarrow 3} \frac{u - 3}{u^{3} - 27}
        $$

        Next, evaluate the second limit in terms of $u$. Since $u=3$ is a root of the polynomial $u^{3} - 27$, $u-3$ appears as a factor in the denominator. Then

        $$
        u^{3} -27 = (u-3)(u^{2}+3u+9)
        $$

        and so

        $$
        \lim_{u \rightarrow 3} \frac{u - 3}{u^{3} - 27} = \lim_{u \rightarrow 3} \frac{u - 3}{ (u-3)(u^{2}+3u+9)} = \lim_{u \rightarrow 3} \frac{1}{u^{2} + 3u + 9} = \frac{1}{9 + 9 + 9} = \frac{1}{27}
        $$
