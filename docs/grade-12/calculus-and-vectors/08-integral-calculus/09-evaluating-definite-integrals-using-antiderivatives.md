---
title: "Evaluating Definite Integrals Using Antiderivatives"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/87"
course: "Calculus and Vectors"
---

# Evaluating Definite Integrals Using Antiderivatives

## Lesson Part 1

### In the Previous Module

<!-- -->

-   We introduced the indefinite integral of a function.
-   We discussed the indefinite integrals of many known functions.
-   We used the sum, difference, and constant multiple rules to integrate more complicated functions.

### In This Module

<!-- -->

-   We will see how to use indefinite integrals, or antiderivatives, to evaluate definite integrals.

### Examples

Let's jump right into some examples.

#### Example 1

Evaluate $\displaystyle \int_{0}^{\frac{\pi}{4}} \left( \frac{1}{\cos^{2}(x)} + \cos(x)\right) dx$.

Recall that this is the area between the curve $\displaystyle y = \frac{1}{\cos^{2}(x)} + \cos(x)$ and the $x$-axis over $\left [0,\dfrac{\pi}{4}\right]$, since $y \geq 0$ over the interval. This area is a single region above the $x$-axis, so this will give us the positive area of that region.

??? success "Solution"

    So let's use our techniques from the previous module to evaluate this integral.

    First, we note that as $\cos(x) \neq 0$ over the interval $\left[0,\dfrac{\pi}{4}\right]$, the integrand is continuous over the entire interval of integration.

    This means that we can evaluate this integral using the fundamental theorem, provided that we can find an antiderivative of the integrand.

    It's not immediately clear what an antiderivative is of this function, but if we do a bit of simplification it might look a little bit better to us.

    We simplify the expression to get

    $$
    \begin{align*} \displaystyle \int_{0}^{\frac{\pi}{4}}\left( \frac{1}{\cos^{2}(x)} + \cos(x)\right) dx &= \int_{0}^{\frac{\pi}{4}}\left(\sec^{2}(x) + \cos(x)\right)dx \\ &= \int_{0}^{\frac{\pi}{4}}\sec^{2}(x) ~dx + \int_{0}^{\frac{\pi}{4}} \cos(x)~ dx \end{align*}
    $$

    To use the fundamental theorem, we need to find an antiderivative for each of the two integrands.

    From our table in Antiderivatives and Indefinite Integrals, we know that

    $$
    \displaystyle \int \sec^{2}(x)~ dx = \tan(x) + c_{1}
    $$

    $$
    \displaystyle \int \cos(x)~ dx = \sin(x) + c_{2}
    $$

    Now to use the fundamental theorem, we just need to find one antiderivative. Any antiderivative will work, so the obvious choice here is to pick the simplest one.

    We will choose the simplest antiderivative in each case which is $\tan(x)$ and $\sin(x)$ respectively.

    Applying the fundamental theorem separately to each of the definite integrals, we get

    $$
    \begin{align*} \displaystyle \int_{0}^{\frac{\pi}{4}}\sec^{2}(x) ~dx + \int_{0}^{\frac{\pi}{4}} \cos(x)~ dx &=\Bigr[ \tan(x) ~\Bigr]_{0}^{\frac{\pi}{4}} + ~\Bigr[ \sin(x) ~\Bigr]_{0}^{\frac{\pi}{4}} \\ &=\Bigr(\tan\left (\dfrac{\pi}{4}\right) - \tan(0)\Bigr) ~+ ~\Bigr(\sin\left(\dfrac{\pi}{4}\right) - \sin(0)\Bigr) \\ &= \Bigr( 1- 0\Bigr) + \left( \dfrac{1}{\sqrt{2}}- 0\right) \\ &=\dfrac{\sqrt{2}}{2} + 1 \end{align*}
    $$

    Simplifying this expression and rationalizing the denominator, we get $\dfrac{\sqrt{2}}{2} + 1$. So this is the value of the definite integral. Now, remember that this tells us that two dimensional region bounded by our curve and the $x$-axis over the interval from $0$ to $\dfrac{\pi}{4}$ is equal to $\dfrac{\sqrt{2}}{2} + 1$.

    Hence,

    $$
    \displaystyle \int_{0}^{\frac{\pi}{4}}\left( \frac{1}{\cos^{2}(x)} + \cos(x)\right) dx = \frac{\sqrt{2}}{2} + 1
    $$

    Therefore, the area under the curve $y= \dfrac{1}{\cos^{2}(x)} + \cos(x)$ over $\left[0,\dfrac{\pi}{4}\right]$ is $\dfrac{\sqrt{2}}{2} + 1.$

    ![The function, y, with the area between x = 0 and x = pi over 4 shaded and area stated.](../../../assets/cemc/calculus-and-vectors/38634cda-lesson1.png)

### Check Your Understanding A

#### Question—Version 1

Evaluate the definite integral $\displaystyle\int_{-2 \pi}^{3 \pi / 2} \sin (x) d x$.

#### Answer—Version 1

$\displaystyle\int_{-2 \pi}^{3 \pi / 2} \sin (x) d x=1$

#### Feedback—Version 1

An antiderivative of $f(x)=\sin (x)$ is $F(x)=-\cos (x)$.

By the fundamental theorem of calculus, part 2,

$$
\begin{align*} \int_{-2 \pi}^{3 \pi / 2} \sin (x) d x &=[-\cos (x)]_{-2 \pi}^{3 \pi / 2} \\ &=-\cos (3 \pi / 2)+\cos (-2 \pi) \\ &=0+1 \\ &=1 \end{align*}
$$

#### Question—Version 2

Evaluate the following definite integral $\displaystyle\int_{\pi / 6}^{\pi / 2} \csc (x) \cot (x) d x$.

#### Answer—Version 2

$\displaystyle\int_{\pi / 6}^{\pi / 2} \csc (x) \cot (x) d x=1$

#### Feedback—Version 2

An antiderivative of $f(x)=\csc (x) \cot (x)$ is $F(x)=-\csc (x)$.

By the fundamental theorem of calculus, part 2 ,

$$
\begin{align*} \int_{\pi / 6}^{\pi / 2} \csc (x) \cot (x) d x &=[-\csc (x)]_{\pi / 6}^{\pi / 2} \\ &=-\csc (\pi / 2)+\csc (\pi / 6) \\ &=-1+2 \\ &=1 \end{align*}
$$

#### Question—Version 3

Evaluate the following definite integral $\displaystyle\int_{\pi / 2}^{3 \pi / 4} \csc ^2(x) d x$.

#### Answer—Version 3

$\displaystyle\int_{\pi / 2}^{3 \pi / 4} \csc ^2(x) d x=1$

#### Feedback—Version 3

An antiderivative of $f(x)=\csc ^2(x)$ is $F(x)=-\cot (x)$.

By the fundamental theorem of calculus, part 2,

$$
\begin{align*} \int_{\pi / 2}^{3 \pi / 4} \csc ^2(x) d x &=[-\cot (x)]_{\pi / 2}^{3 \pi / 4} \\ &=-\cot (3 \pi / 4)+\cot (\pi / 2) \\ &=1-0 \\ &=1 \end{align*}
$$

#### Example 2

Now let's try another example.

Evaluate the definite integral $\displaystyle \int_{1}^{3} \frac{3u^{2} + u^{3} + \sqrt{u^{3}}}{u^{2}} du$.

??? success "Solution"

    The integrand does not look like a function from our table in Antiderivatives and Indefinite Integrals, or even a sum of functions from our table, so we need to simplify our integrand before we evaluate.

    We see that

    $$
    \begin{align*} f(u) &= \frac{3u^{2} + u^{3} + \sqrt{u^{3}}}{u^{2}} \\ &= \frac{3u^{2}}{u^{2}} + \frac{u^{3}}{u^{2}} + \frac{\sqrt{u^{3}}}{u^{2}} \\ &= 3 + u + \frac{u^{\frac{3}{2}}}{u^{2}} \\ &= 3 + u + \frac{1}{\sqrt{u}} \quad \text{after division.} \end{align*}
    $$

    Now we have a function involving a sum of three terms, and each of these three terms is a power of u. Hence, we have a formula on our table to deal with them.

    Let's keep the terms together and try and find an antiderivative of this function by inspection.

    Using the methods from the previous module, Antiderivatives and Indefinite Integrals, we find that

    $$
    \int \left(3 + u + \frac{1}{\sqrt{u}} \right)du = 3u + \frac{1}{2}u^{2} + 2 \sqrt{u}+ c
    $$

    Now we'd like to evaluate the definite integral and, in order to do so using the fundamental theorem part two, we just need to pick any antiderivative from this family. We choose the simplest antiderivative (i.e., with $c=0$),

    $$
    F(u) = 3u + \dfrac{1}{2}u^{2} + 2 \sqrt{u}
    $$

    Therefore, using the fundamental theorem part 2, we have

    $$
    \begin{align*} \displaystyle \int_{1}^{3} \dfrac{3u^{2} + u^{3} + \sqrt{u^{3}}}{u^{2}} ~du &=\displaystyle \int_{1}^{3} \left(3 + u + \dfrac{1}{\sqrt{u}} \right)du \\ &=\left[3u + \dfrac{1}{2}u^{2} + 2 \sqrt{u} \right]_{1}^{3} \\ &=\left(3(3) + \dfrac{(3)^{2}}{2} + 2\sqrt{3} \right) - \left(3(1) + \dfrac{(1)^{2}}{2} + 2 \sqrt{1}\right) \end{align*}
    $$

### Check Your Understanding B

#### Question

Evaluate the definite integral $\displaystyle\int_1^2 \dfrac{1}{x^2}+x^5 d x$.

Find an exact answer.

??? success "Answer"

    $\displaystyle\int_1^2 \dfrac{1}{x^2}+x^5 d x=11$

    **Feedback**

    An antiderivative of $f(x)=\dfrac{1}{x^2}+x^5$ is $F(x)=-\dfrac{1}{x}+\dfrac{1}{6} x^6$.

    By the fundamental theorem of calculus, part 2,

    $$
    \begin{align*} \int_1^2 \dfrac{1}{x^2}+x^5 d x &=\left[-\dfrac{1}{x}+\dfrac{1}{6} x^6\right]_1^2 \\ &=\left(-\dfrac{1}{(2)}+\dfrac{1}{6}(2)^6\right)-\left(-\dfrac{1}{(1)}+\dfrac{1}{6}(1)^6\right) \\ &=11 \end{align*}
    $$

## Lesson Part 2

### Strategy for Integration

Now, it's a good idea to get some practice on evaluating both indefinite and definite integrals where the integrands have terms that we recognize, that we find in our table of known integrals. Now, the integrands can look different depending on which functions arise, but the procedure is going to be the same.

How do we approach definite integration?

<!-- -->

1.  Check if you recognize the integrand as a function appearing in your bank of known indefinite integrals (or sums or differences of such functions).
2.  Try to simplify the integrand so that it falls into the family from step 1.

What do we do if steps 1 and 2 fail? What do we do if we have a product of functions from our table in Antiderivatives and Indefinite Integrals, or a composition of functions from the table and we cannot apply our sum, difference, and constant multiple rules?

Integrands of this form are going to motivate the next couple of modules, which will be more advanced techniques for integration.

### Examples

#### Example 3

Find the area beneath the curve $y=\sqrt{x+1}$ over the interval $[0,1]$.

??? success "Solution"

    As $y \geq 0$ for all $x$, there is a positive area enclosed by the curve $y=\sqrt{x+1}$ and the $x$-axis between the vertical lines $x=0$ and $x=1$.

    This area can be calculated by evaluating the following definite integral:

    $$
    \displaystyle \int_{0}^{1} \sqrt{x+1} ~dx
    $$

    It appears that we do not have a formula for integrating this particular function, nor are we able to simplify the integrand.

    Well, here we're going to have to be a little bit clever. So even though the integrand doesn't look exactly like a function from our table, try and think about which one it looks most similar to.

    We may notice that this integrand is of the form $\sqrt{u}$ with $u=x+1$. Let's attempt to follow the lead of the power rule and hope for the best.

    So using our table, we know that

    $$
    \int \sqrt{u} ~du = \dfrac{2}{3} u^{\frac{3}{2}} + c
    $$

    So, we take a guess that our desired antiderivative will be of the form

    $$
    \dfrac{2}{3}u^{\frac{3}{2}}= \dfrac{2}{3}(x+1)^{\frac{3}{2}}
    $$

    If we differentiate our answer using the chain rule, we see that

    $$
    \begin{align*} \dfrac{d}{dx} \left[\dfrac{2}{3}(x+1)^{\frac{3}{2}} \right] &=\dfrac{d}{du} \left(\dfrac{2}{3} u^{\frac{3}{2}}\right) \dfrac{d}{dx}\Big(x+1\Big) \\ &= \dfrac{2}{3} \left (\dfrac{3}{2} \right )u^{\frac{1}{2}} (1) \\ &= \sqrt{u} \\ &= \sqrt{x+1} \end{align*}
    $$

    Now, notice that this is the integrand we started with.

    We have shown that the function $\dfrac{2}{3}(x+1)^{\frac{3}{2}}$ is an antiderivative of $\sqrt{x+1}$.

    We can now use the fundamental theorem to evaluate the definite integral:

    $$
    \begin{align*} \displaystyle \int_{0}^{1} \sqrt{x+1} ~dx &= \left[\dfrac{2}{3} (x+1)^{\frac{3}{2}}\right]_{0}^{1} \\ &= \dfrac{2}{3}(2)^{\frac{3}{2}} - \dfrac{2}{3}(1)^{\frac{3}{2}} \\ &= \dfrac{4}{3}\sqrt{2} - \dfrac{2}{3} \end{align*}
    $$

    So the area is our final answer of $\dfrac{4}{3}\sqrt{2} - \dfrac{2}{3}$.

### Remarks

Now I'm going to leave you with a few things to think about before the next module.

Evaluating $\displaystyle \int \sqrt{x+1}~dx$

The important thing to note about our approach in this last example is that we only succeeded since $\dfrac{d}{dx}\Big(x+1\Big) = 1$.

What would happen to our method if the integrand was of the form $\sqrt{u(x)}$ where $u'(x) \neq 1$?

Can you amend the above method to determine $\displaystyle \int \sqrt{kx+1}~dx$ for any $k$?

Here we have $u'(x) = k$, a constant.

Dealing with this additional constant coming from the chain rule shouldn't be too difficult. Try and think about how you would reformulate this solution for general $k$.

What if $u'(x)$ is not a constant?

If you run through the same process, it looks like this method is going to fail because the chain rule is going to spit out a function of $x$, not a constant.

So think about what kinds of integrals we can evaluate using this type of method, and in the next module when we will formalize this method.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 1: Check Your Understanding B | Question 02 |

## Review

### Question 01—Version 1

Evaluate the definite integral $\displaystyle\int_{-2 \pi}^{3 \pi / 2} \sin (x) d x$.

#### Answer—Version 1

$\displaystyle\int_{-2 \pi}^{3 \pi / 2} \sin (x) d x=1$

#### Feedback—Version 1

An antiderivative of $f(x)=\sin (x)$ is $F(x)=-\cos (x)$.

By the fundamental theorem of calculus, part 2,

$$
\begin{align*} \int_{-2 \pi}^{3 \pi / 2} \sin (x) d x &=[-\cos (x)]_{-2 \pi}^{3 \pi / 2} \\ &=-\cos (3 \pi / 2)+\cos (-2 \pi) \\ &=0+1 \\ &=1 \end{align*}
$$

### Question 01—Version 2

Evaluate the following definite integral $\displaystyle\int_{\pi / 6}^{\pi / 2} \csc (x) \cot (x) d x$.

#### Answer—Version 2

$\displaystyle\int_{\pi / 6}^{\pi / 2} \csc (x) \cot (x) d x=1$

#### Feedback—Version 2

An antiderivative of $f(x)=\csc (x) \cot (x)$ is $F(x)=-\csc (x)$.

By the fundamental theorem of calculus, part 2 ,

$$
\begin{align*} \int_{\pi / 6}^{\pi / 2} \csc (x) \cot (x) d x &=[-\csc (x)]_{\pi / 6}^{\pi / 2} \\ &=-\csc (\pi / 2)+\csc (\pi / 6) \\ &=-1+2 \\ &=1 \end{align*}
$$

### Question 01—Version 3

Evaluate the following definite integral $\displaystyle\int_{\pi / 2}^{3 \pi / 4} \csc ^2(x) d x$.

#### Answer—Version 3

$\displaystyle\int_{\pi / 2}^{3 \pi / 4} \csc ^2(x) d x=1$

#### Feedback—Version 3

An antiderivative of $f(x)=\csc ^2(x)$ is $F(x)=-\cot (x)$.

By the fundamental theorem of calculus, part 2,

$$
\begin{align*} \int_{\pi / 2}^{3 \pi / 4} \csc ^2(x) d x &=[-\cot (x)]_{\pi / 2}^{3 \pi / 4} \\ &=-\cot (3 \pi / 4)+\cot (\pi / 2) \\ &=1-0 \\ &=1 \end{align*}
$$

### Question 02

Evaluate the definite integral $\displaystyle\int_1^2 \dfrac{1}{x^2}+x^5 d x$.

Find an exact answer.

??? success "Answer"

    $\displaystyle\int_1^2 \dfrac{1}{x^2}+x^5 d x=11$

    **Feedback**

    An antiderivative of $f(x)=\dfrac{1}{x^2}+x^5$ is $F(x)=-\dfrac{1}{x}+\dfrac{1}{6} x^6$.

    By the fundamental theorem of calculus, part 2,

    $$
    \begin{align*} \int_1^2 \dfrac{1}{x^2}+x^5 d x &=\left[-\dfrac{1}{x}+\dfrac{1}{6} x^6\right]_1^2 \\ &=\left(-\dfrac{1}{(2)}+\dfrac{1}{6}(2)^6\right)-\left(-\dfrac{1}{(1)}+\dfrac{1}{6}(1)^6\right) \\ &=11 \end{align*}
    $$

## Exercises

1.  The function $F(x)$ is an antiderivative of a continuous function $f(x)$. Evaluate each of the integrals below using the following table of values.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $x$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
    | $F(x)$ | $0$ | $1$ | $-1$ | $3$ | $7$ |

    <!-- -->

    a.  $\displaystyle \int^{2}_{0} f(x) ~ dx$
    b.  $\displaystyle \int^{3}_{-1} f(x) ~ dx$
    c.  $\displaystyle \int^{3}_{0} 2f(x) ~ dx$
    d.  $\displaystyle \int^{1}_{2} f(x) ~ dx$
    e.  $\displaystyle \int^{3}_{1} \left( f(x) - 4 \right) ~ dx$

2.  Evaluate the definite integrals of the following polynomials.

    <!-- -->

    a.  $\displaystyle \int^{2}_{1} \left( 2x + 3 \right) ~ dx$
    b.  $\displaystyle \int^{3}_{0} \left( x - x^2 \right) ~ dx$
    c.  $\displaystyle \int^{1}_{-1} \left( x^5 + 1 \right) ~ dx$
    d.  $\displaystyle \int^{1}_{0} \left( 4x^3 - 12x^5 + 3x^2 \right) ~ dx$

3.  Evaluate the definite integrals of the following trigonometric functions.

    <!-- -->

    a.  $\displaystyle \int^{\frac{\pi}{2}}_{0} \big( \cos(x) + \sin(x) \big) ~ dx$
    b.  $\displaystyle \int^{\frac{\pi}{4}}_{0} \big( \sec^2(x) + 1 \big) ~ dx$
    c.  $\displaystyle \int^{\frac{\pi}{3}}_{0} \big( \sec(x) \tan(x) - \sin(x) \big) ~ dx$

4.  Evaluate the following definite integrals involving exponentials.

    <!-- -->

    a.  $\displaystyle \int^{1}_{0} 4^x ~ dx$
    b.  $\displaystyle \int^{1}_{-1} \left( x - e^x \right) ~ dx$
    c.  $\displaystyle \int^{2}_{1} \left( 2^x + 3^x \right) ~ dx$

5.  Calculate the net area under the given function over the given interval by evaluating a definite integral.

    <!-- -->

    a.  $f(x) = x^2 - \dfrac{1}{x^2}$, $x \in [1, 3]$
    b.  $f(x) = 2x - e^{-2x}$, $x \in \left[ -\frac{1}{2}, 0 \right]$
    c.  $f(t) = e^t + \cos(\pi t)$, $t \in [0, 1]$

6.  Determine the indefinite integrals by first simplifying the integrand.

    <!-- -->

    a.  $\displaystyle \int^{\frac{\pi}{3}}_{0} \dfrac{\tan(x) + \cos^2(x)}{\cos(x)} ~ dx$
    b.  $\displaystyle \int^{1}_{-1} \dfrac{2e^{2t} - 1}{e^t} ~ dt$
    c.  $\displaystyle \int^{1}_{\frac{\pi}{4}} \dfrac{\cot(\theta)}{\sin(\theta)\cos(\theta)} ~ d\theta$

7.  Evaluate the following definite integrals.

    <!-- -->

    a.  $\displaystyle \int^{\frac{\pi}{3}}_{\frac{\pi}{6}} \big( \sin(u) - 2\cos(u) \big) ~ du$
    b.  $\displaystyle \int^{-2}_{-1} \dfrac{3x^2 + x^4}{x^2} ~ dx$
    c.  $\displaystyle \int^{\frac{\pi}{2}}_{\frac{\pi}{4}} \csc(x)\cot(x) ~ dx$
    d.  $\displaystyle \int^{1}_{-1} \Big( e^{-t} - \sin{(\pi t)} \Big) ~ dt$

8.  Use the ideas from example 3 in the lesson to determine the indefinite integral $\displaystyle \int \cos(x - 1) ~ dx$. Justify your answer.

9.  Evaluate the indefinite integral $\displaystyle \int^{\frac{\pi - 2}{6}}_{-\frac{1}{3}} \sin(3x + 1) ~ dx$.

10. Calculate the net area between the curve $g(x) = \left( 2x + 1 \right) \sqrt{1 - x^2}$ and the $x$-axis over the interval $[-1, 1]$.\
    ![Graph of curve with area between curve and x-axis shaded](../../../assets/cemc/calculus-and-vectors/9798ea7c-exercise10.png)

??? success "Answers"

    1.  <!-- -->

        a.  $2$
        b.  $7$
        c.  $12$
        d.  $-4$
        e.  $0$

    2.  <!-- -->

        a.  $6$
        b.  $-\dfrac{9}{2}$
        c.  $2$
        d.  $0$

    3.  <!-- -->

        a.  $2$
        b.  $\dfrac{\pi}{4} + 1$
        c.  $\dfrac{1}{2}$

    4.  <!-- -->

        a.  $\dfrac{3}{2\ln{(2)}}$
        b.  $\dfrac{1}{e} - e$
        c.  $\dfrac{2}{\ln{(2)}} + \dfrac{6}{\ln{(3)}}$

    5.  <!-- -->

        a.  $8$
        b.  $\dfrac{1}{4} - \dfrac{1}{2}e \approx -1.1$
        c.  $e - 1 \approx 1.7$

    6.  <!-- -->

        a.  $1 + \dfrac{\sqrt{3}}{2}$
        b.  $e - \dfrac{1}{e}$
        c.  $1 - \cot(1)$

    7.  <!-- -->

        a.  $\dfrac{1}{2} \left( 1 - \sqrt{3} \right)$
        b.  $-\dfrac{16}{3}$; Note that the integrand $f(x) = \dfrac{3x^2 + x^4}{x^2}$ is continuous on $[-2, -1]$
        c.  $-1 + \sqrt{2}$
        d.  $e - \dfrac{1}{e}$

    8.  $\sin{(x - 1)} + c$

    9.  $\dfrac{1}{3}$

    10. $\dfrac{\pi}{2}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int^{2}_{1} (2x + 3) ~ dx &= \int^{2}_{1} 2x ~ dx + \int^{2}_{1} 3 ~ dx \\ &= \left[ x^2 \right]^{2}_{1} + \big[ 3x \big]^{2}_{1} \\ &= \left( 2^2 - 1^2 \right) + \left( 3(2) - 3(1) \right) \\ &= (4 - 1) + (6 - 3) \\ &= 6 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \int^{3}_{0} \left( x - x^2 \right) ~ dx &= \int^{3}_{0} x ~ dx - \int^{3}_{0} x^2 ~ dx \\ &= \left[ \dfrac{x^2}{2} \right]^{3}_{0} - \left[ \dfrac{x^3}{3} \right]^{3}_{0} \\ &= \left( \dfrac{3^2}{2} - \dfrac{0^2}{2} \right) - \left( \dfrac{3^3}{3} - \dfrac{0^3}{3} \right) \\ &= \dfrac{9}{2} - 9 \\ &= -\frac{9}{2} \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \int^{1}_{-1} \left( x^5 + 1 \right) ~ dx &= \int^{1}_{-1} x^5 ~ dx + \int^{1}_{-1} 1 ~ dx \\ &= \left[ \dfrac{x^6}{6} \right]^{1}_{-1} + \big[ x \big]^{1}_{-1} \\ &= \left( \dfrac{1^6}{2} - \dfrac{(-1)^6}{2} \right) + \left( 1 - (-1) \right) \\ &= \left( \dfrac{1}{6} - \dfrac{1}{6} \right) + 2 \\ &= 0 + 2 \\ &= 2 \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} \int^{1}_{0} \left(4x^3 - 12x^5 + 3x^2 \right) ~ dx &= \int^{1}_{0} 4x^3 ~ dx - \int^{1}_{0} 12x^5 ~ dx + \int^{1}_{0} 3x^2 ~ dx \\ &= \left[ x^4 \right]^{1}_{0} - \left[ 2x^6 \right]^{1}_{0} + \left[ x^3 \right]^{1}_{0} \\ &= \Big( 1^4 - 0^4 \Big) - \Big( 2(1)^6 - 2(0)^6 \Big) + \Big( 1^3 - 0^3 \Big) \\ &= 1 - 2 + 1 \\ &= 0 \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int^{1}_{0} 4^x ~ dx &= \left[ \dfrac{4^x}{\ln(4)} \right]^{1}_{0} \\ &= \dfrac{4^1}{\ln{(4)}} - \dfrac{4^0}{\ln((4))} \\ &= \dfrac{3}{\ln(4)} \\ &= \dfrac{3}{2\ln(2)} \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \int^{1}_{-1} \left( x - e^x \right) ~ dx &= \int^{1}_{-1} x ~ dx - \int^{1}_{-1} e^x ~ dx \\ &= \left[ \dfrac{x^2}{2} \right]^{1}_{-1} - \left[ e^x \right]^{1}_{-1} \\ &= \left( \dfrac{1}{2} - \dfrac{1}{2} \right) - \left( e^1 - e^{-1} \right) \\ &= \frac{1}{e} - e \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \int^{2}_{1} \left( 2^x + 3^x \right) ~ dx &= \left[ \dfrac{2^x}{\ln(2)} \right]^{2}_{1} + \left[ \dfrac{3^x}{\ln(3)} \right]^{2}_{1} \\ &= \left( \dfrac{2^2}{\ln(2)} - \dfrac{2^1}{\ln(2)} \right) + \left( \dfrac{3^2}{\ln(3)} - \dfrac{3^1}{\ln(3)} \right) \\ &= \dfrac{2}{\ln(2)} + \dfrac{6}{\ln(3)} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int^{\frac{\pi}{3}}_{0} \dfrac{\tan(x) + \cos^2(x)}{\cos(x)} ~ dx &= \int^{\frac{\pi}{3}}_{0} \left( \dfrac{\tan(x)}{\cos(x)} + \dfrac{\cos^2(x)}{\cos(x)} \right) ~ dx \\ &= \int^{\frac{\pi}{3}}_{0} \big( \sec(x)\tan(x) + \cos(x) \big) ~ dx \\ &= \int^{\frac{\pi}{3}}_{0} \big( \sec(x)\tan(x) + \cos(x) \big) ~ dx + \int^{\frac{\pi}{3}}_{0} \cos(x) ~ dx \\ & \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad\text{by sum rule} \\ &= \Big[ \sec(x) \Big]^{\frac{\pi}{3}}_{0} + \Big[ \sin(x) \Big]^{\frac{\pi}{3}}_{0} \\ & \qquad \qquad \qquad \qquad \qquad \qquad \qquad \qquad \text{finding antiderivatives} \\ &= \left( \sec{\left( \frac{\pi}{3} \right)} - \sec(0) \right) + \left( \sin{\left( \frac{\pi}{3} \right)} - \sin(0) \right) \\ &= (2 - 1) + \left( \frac{\sqrt{3}}{2} - 0 \right) \\ &= 1 + \frac{\sqrt{3}}{2} \end{align*}
            $$

            Note that the fundamental theorem, part 2, can be applied as $\cos(x) \neq 0$ on the interval $\left[ 0, \dfrac{\pi}{3} \right]$.

        b.  &nbsp;

            $$
            \begin{align*} \int^{1}_{-1} \dfrac{2e^{2t} + 1}{e^t} ~ dt &= \int^{1}_{-1} \left( 2e^{t} - e^{-t} \right) ~ dt \\ &= \left[ 2e^{t} + e^{-t} \right]^{1}_{-1} \\ &= \left( 2e + \frac{1}{e} \right) - \left( \frac{2}{e} + e \right) \\ &= e - \frac{1}{e} \end{align*}
            $$

            Note that the fundamental theorem, part 2, can be applied as $e^{x} \neq 0$ everywhere, and hence on $\left[ -1,1 \right]$.

        c.  Simplifying the integrand,

            $$
            \begin{align*} \dfrac{\cot(\theta)}{\sin(\theta)\cos(\theta)} &= \dfrac{\frac{1}{\tan(\theta)}}{\sin(\theta)\cos(\theta)} \\ &= \dfrac{\frac{\cos(\theta)}{\sin(\theta)}}{\sin(\theta)\cos(\theta)} \\ &= \dfrac{\cos(\theta)}{\sin^2(\theta)\cos(\theta)} \\ &= \dfrac{1}{\sin^2(\theta)} \\ &= \csc^2(\theta) \end{align*}
            $$

            Note that the fundamental theorem, part 2, can be applied as $\sin(x), \cos(x) \neq 0$ on the interval $\left[ \dfrac{\pi}{4}, 1\right]$.

            Therefore,

            $$
            \begin{align*} \int^{1}_{\frac{\pi}{4}} \dfrac{\cot(\theta)}{\sin(\theta)\cos(\theta)} ~ d\theta &= \int^{1}_{\frac{\pi}{4}} \csc^2(\theta) ~ d\theta \\ &= \Big[ -\cot(\theta) \Big]^{1}_{\frac{\pi}{4}} \\ &= -\dfrac{1}{\tan{(1)}} + \dfrac{1}{\tan{\left( \tfrac{\pi}{4} \right)}} \\ &= 1 - \cot{(1)} \\ &\approx 0.36 \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  From the table of integration formulas, the integrand is of the form

        $$
        \int \cos(u) ~ du = \sin(u) + c
        $$

        with $u = x - 1$. As in example 3 in the lesson, we assume that the function $\sin(u) = \sin(x-1)$ is an antiderivative of $\cos(x-1)$.

        Verifying this by differentiating the family of functions $\sin(x-1) + c$ using the chain rule:

        $$
        \begin{align*} \dfrac{d}{dx} \Big( \sin(x-1) + c \Big) &= \dfrac{d}{du} \Big[ \sin(u) + c \Big] \cdot \dfrac{d}{dx} \Big[ u(x) \Big] \\ &= \cos(u) \cdot \dfrac{d}{dx} \Big[ x - 1 \Big] \\ &= \cos(u) \cdot (1) \\ &= \cos(u) \end{align*}
        $$

        Therefore, $\displaystyle \int \cos(x-1) ~ dx = \sin(x-1) + c$.

    9.  There is no solution provided for this question.

    10. The desired area can be represented by the definite integral, $\displaystyle \int^{1}_{-1} \left( 2x + 1 \right) \sqrt{1 - x^2} ~ dx$.

        Expanding the integrand and using the sum rule for definite integrals,

        $$
        \begin{align*} \int^{1}_{-1} (2x + 1) \sqrt{ 1 - x^2 } ~ dx &= \int^{1}_{-1} \left( 2x \sqrt{1 - x^2} + \sqrt{1 - x^2} \right) ~ dx \\ &= \int^{1}_{-1} 2x \sqrt{ 1 - x^2 } ~ dx + \int^{1}_{-1} \sqrt{1 - x^2} ~ dx \end{align*}
        $$

        The second integral can be evaluated using net area as the curve $y = \sqrt{ 1 - x^2 }$ is the upper half of the unit circle. To evaluate the first integral, we need to find an antiderivative of $f(x) = 2x \sqrt{ 1 - x^2 }$. To do so, follow the ideas from example 3 of the lesson. Consider the family of integration formulas,

        $$
        \int \sqrt{u} ~ du = \frac{2}{3}u^{\frac{3}{2}} + c
        $$

        Suppose an antiderivative of $f(x)$ is of the form $G(x) = \frac{2}{3} \left( 1 - x^2 \right)^{\frac{3}{2}}$, where $u = 1 - x^2$. Differentiating $G(x)$,

        $$
        \begin{align*} G'(x) &= \left( \frac{2}{3} \right) \left( \frac{3}{2} \right) \left( 1 - x^2 \right)^{\frac{1}{2}} (-2x) & \text{by chain rule and power rule} \\ &= -2x \sqrt{ 1 - x^2 } \end{align*}
        $$

        Thus, $G'(x) = -f(x)$. Letting $F(x) = -G(x) = -\frac{2}{3} \left( 1 - x^2 \right)^{\frac{3}{2}}$, then $F'(x) = f(x)$ and so $F(x)$ is an antiderivative of $f(x)$.

        Using the fundamental theorem, part 2, to evaluate the first integral, gives

        $$
        \int^{1}_{-1} 2x \sqrt{1 - x^2} ~ dx = \left[ -\frac{2}{3} \left( 1 - x^2 \right)^{\frac{3}{2}} \right]^{1}_{-1} = 0 - 0 = 0
        $$

        This integral could also have been evaluated by using net areas and noting the symmetry of the function. Indeed, since $f(-x) = 2(-x)\sqrt{1 - (-x)^2} = -2x\sqrt{1 - x^2} = -f(x)$ for all $x$, $f(x)$ is an odd function. It follows that the net area under the curve $y = f(x)$ over $[-1, 0]$ will be equal in magnitude and opposite in sign to the net area over $[0, 1]$. Therefore, the net area over the entire interval $[-1, 1]$ is equal to zero, matching the earlier calculation.

        ![Graph of semicircle with center at origin, of radius 1, lying above x-axis](../../../assets/cemc/calculus-and-vectors/53df1b75-solution10.png)

        Using net areas to evaluate the second integral,

        $$
        \begin{align*} \int^{1}_{-1} \sqrt{1 - x^2} ~ dx &= \frac{1}{2} \Big( \pi (1)^2 \Big) \\ &= \frac{\pi}{2} \end{align*}
        $$

        Therefore, the final answer is

        $$
        \int^{1}_{-1} (2x + 1) \sqrt{ 1 - x^2 } ~ dx = 0 + \frac{\pi}{2} = \frac{\pi}{2}
        $$
