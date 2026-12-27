---
title: "Integration by Parts"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/89"
course: "Calculus and Vectors"
---

# Integration by Parts

## Lesson Part 1

### In This Module

<!-- -->

-   We will discuss the second main method of integration: integration by parts.

Just as the substitution rule for integration was derived from the chain rule for differentiation, the rule for integration by parts will be derived from the product rule for differentiation.

### Evaluating Indefinite Integrals Using Integration by Parts

Given a product of two functions, $f(x)$ and $g(x)$, the derivative can be found using the product rule as follows:

$$
\dfrac{d}{dx}\Big( f(x)g(x) \Big) = f(x)g'(x) + g(x)f'(x)
$$

By the definition of the indefinite integral, we can rewrite this rule using the following notation:

$$
\displaystyle\int\Big( f(x)g'(x) + g(x)f'(x) \Big)\ dx = f(x)g(x) + c
$$

Using the sum rule for indefinite integrals, we have

$$
\displaystyle\int f(x)g'(x)~dx + \displaystyle\int g(x)f'(x)~dx = f(x)g(x) + c
$$

or equivalently

$$
\displaystyle\int f(x)g'(x)~dx = f(x)g(x) + c - \int g(x)f'(x)~dx
$$

Since there is an indefinite integral (which is a family of functions) on the left-hand side and the right-hand side of the equation, the constant of integration, $c$, is not necessary in this formula. We write our rule as follows:

Integration by parts

$$
\displaystyle\int f(x)g'(x)\ dx = f(x)g(x) - \int g(x)f'(x)\ dx
$$

#### Remark

Integration by parts allows us to integrate the function $g(x)f'(x)$ instead of the original function $f(x)g'(x)$.

As with the substitution rule, the rule for integration by parts does not evaluate the integral for us, but it can simplify the integral in question.

If the integrand $g(x)f'(x)$ is simpler, then we have made progress. If we are able to integrate the function $g(x)f'(x)$, then the formula was successful and we can integrate our original function.

## Lesson Part 2

### Examples

#### Example 1

Determine $\displaystyle\int x \cos(x)\ dx$ using the formula for integration by parts.

??? success "Solution"

    We have a product of two functions, and if you give it a bit of thought, this integrand doesn't appear in our table of known indefinite integrals, nor can it be simplified in any nice way. The choices for a substitution, $u = x$ or $u = \cos(x)$, are not helpful here.

    In order to use integration by parts, we need to decompose the integral as $\displaystyle\int f(x)g'(x)\ dx$. We have a few choices of how to do so, and here are two of them:

    <!-- -->

    a.  $\qquad f(x) = x$ and $g'(x) = \cos(x)$
    b.  $\qquad f(x) = \cos(x)$ and $g'(x) = x$

##### Let's proceed with option A; i.e., $f(x) = \cos(x)$ and $g'(x) = x$:

$$
\displaystyle\int \underbrace{\phantom(x\phantom)}_{f(x)} \underbrace{\cos(x)}_{g'(x)}~dx
$$

Let's recall the formula for integration by parts:

$$
\displaystyle\int f(x)g'(x)\ dx = f(x)g(x) - \int g(x)f'(x)\ dx
$$

First, we need to find $g(x)$ and $f'(x)$ to be able to substitute all the necessary functions into the formula.

Since $f(x) = x$, we have $f'(x) = 1$.\
Since $g'(x) = \cos(x)$, we have $g(x) = \sin(x) + c$ for some constant $c$.

But our formula is going to work for any choice of $g(x)$ here from that family. So to keep things simple, let's choose $g(x) = \sin(x)$.

Then, by the formula for integration by parts, we have

$$
\begin{align*} \displaystyle\int \underbrace{\phantom(x\phantom)}_{f(x)} \underbrace{\cos(x)}_{g'(x)}~dx &= f(x)g(x) - \displaystyle\int g(x)f'(x) dx \\ &= x \sin(x) - \displaystyle\int \sin(x) (1) dx \\ &= x \sin(x) - \displaystyle\int \sin(x) dx \end{align*}
$$

Now was this formula successful? Notice that we are left with a simpler integrand than the original and, most importantly, we know the indefinite integral of the function $\sin(x)$.

$$
\begin{align*} \displaystyle\int x\cos(x)~dx &= x \sin(x) - \int \sin(x)~dx \\ &= x \sin(x) + \cos(x) + c \end{align*}
$$

Observe that we include the constant of integration at the very end, once we have evaluated the final integral.

*Check your answer by differentiating using the product rule!*

$$
\begin{align*} \dfrac{d}{dx}\Big( x \sin(x) + \cos(x) \Big) &= x \cos(x) + \sin(x) - \sin(x) \\ &= x\cos(x) \end{align*}
$$

We see that we're left with just the function $x \cos{x}$, which is what we wanted.

##### Let's proceed with option B instead; i.e., $f(x) = \cos(x)$ and $g'(x) = x$.

$$
\begin{align*} \displaystyle\int x \cos(x)\ dx &= \int \cos(x) x dx \\ &= \int \underbrace{\cos(x)}_{f(x)} \underbrace{\phantom( x \phantom)}_{g'(x)}~dx \end{align*}
$$

Let's apply the formula for integration by parts in this case as well.

Since $f(x) = \cos(x)$, we have $f'(x) = -\sin(x)$.\
Since $g'(x) = x$, we choose $g$ to be any antiderivative of the function $x$, say $g(x) = \dfrac{x^{2}}{2}$.

Now, by the formula for integration by parts, we have the following:

$$
\begin{align*} \displaystyle\int \underbrace{\phantom(x\phantom)}_{g'(x)} \underbrace{\cos(x)}_{f(x)}~dx &= f(x)g(x) - \displaystyle\int g(x)f'(x) dx \\ &= \cos(x) \left( \dfrac{x^{2}}{2} \right) - \displaystyle\int \dfrac{x^2}{2}(-\sin(x)) dx \\ &= \dfrac{x^2}{2} \cos(x) + \displaystyle\int \dfrac{x^{2}}{2} \sin(x) dx \end{align*}
$$

Notice that the new integral is “worse” than the first! It looks like option A was the correct choice.

The best way to get comfortable with using integration by parts is to work through many problems of this kind. But before we begin that, let's quickly discuss a general strategy that may speed along the process.

### Notes on the Method of Integration by Parts

Integration by parts

$$
\displaystyle \int f(x)g'(x)~dx = f(x)g(x) - \int g(x)f'(x)~dx
$$

**Remark**

When using integration by parts, the crucial step is choosing how to divide the integrand.

<!-- -->

1.  It is necessary to be able to determine an antiderivative of the function we choose to be $g'(x)$.

    To apply the formula, we require an expression for $g(x)$, which is an antiderivative of $g'(x)$. So we must keep this in mind when we divide the integrand.

    But of course, a correct application of integration by parts may not result in what we would call success. Success would mean that the new integral produced by the formula can be evaluated, or at least is simpler than the original integral.

2.  We would like to pick $f(x)$ so that $f(x)$ gets less complicated when differentiated.

    Some good choices for $f(x)$ that come to mind with this property include polynomials (e.g., $f(x) = x, x^2, x^3, \ldots$) when we differentiate a power of $x$, we reduce the power by $1$, and in this sense, we produce a less complicated function.

    Often the functions $f(x) = \cos(x), \sin(x),$ and $e^{x}$ are less desirable choices. The cosine and sine function simply alternate when differentiated, so no real simplification occurs. And the exponential function stays the same when differentiated, so certainly not getting simpler.

    So thinking like this will often bring us success. If we have a product of functions where there's a polynomial factor and, say, an exponential factor, we're certainly going to want to pick our f to be the polynomial term and g prime to be the exponential term. But it's important to note that choosing f to be the polynomial term, if it exists, isn't always going to be the right choice.

    So we can't think of this as the only choice or the choice that will always work in general.

    There are many exceptions to these guidelines as we will discover with practise.

## Lesson Part 3

### Notes on the Method of Integration by Parts

Now, we will present an alternate formula for integration by parts. Going forward, you can feel free to use either of the formulas presented, as they differ only in appearance and notation, but not in content. Some find it easier to remember the formula for integration by parts in the following way.

**Alternate Formula**

Let $u = f(x)$ and let $v = g(x)$. Then $\dfrac{du}{dx} = f'(x)$ and $\dfrac{dv}{dx} = g'(x)$.

Using differential notation used in the last module on substitution, $du = f'(x)\ dx$ and $dv = g'(x)\ dx$.

Then, using the substitution rule, our original formula for integration by parts, shown here,

$$
\displaystyle\int f(x)g'(x)\ dx = f(x)g(x) - \int g(x)f'(x)\ dx
$$

becomes

$$
\displaystyle\int u\ dv = uv - \int v\ du
$$

In this notation, we are looking for $u = f(x)$ such that $u$ gets *less complicated* when differentiated.

You can remember either one of these formulas, but most people find it a little easier to remember it in terms of $u$'s and $v$'s.

### Examples

Let's try an example using this alternate formula.

#### Example 2

Determine $\displaystyle\int xe^{x}\ dx$ using integration by parts.

??? success "Solution"

    To use our formula, we're not picking $f$ and $g$ anymore. We need to write this integral as the integral of $u~dv$ for some $u$ and some $dv$.

    We first need to decompose the integral as $\displaystyle\int xe^x\ dx = \int u\ dv$.

    Following the suggestion, we will split up the integral as follows

    $$
    \displaystyle\int \underbrace{x}_{u} \underbrace{e^x~dx}_{dv}
    $$

    and choose $u = x$ and $dv = e^{x}~dx$.

    We do so because the function $u = x$ gets simpler when differentiated, while the function $e^x$ stays the same.

    To use the alternate formula, we first need $du$ and $v$.

    Since $u = x$, we have $\dfrac{du}{dx} = 1$ or $du = dx$.

    Since $dv = e^{x}~dx \ \Big( \text{or } \dfrac{dv}{dx} = e^x \Big)$, we have $v = e^x + c$ for some $c$.

    Again, we choose $c = 0$ and take $v = e^x$.

    Using the alternate formula for integration by parts with $u=x$ and $dv = e^{x}~dx$, we have

    $$
    \begin{align*} \displaystyle\int \underbrace{x}_{u} \underbrace{e^{x}~dx}_{dv} &= uv - \int v\ du \\ &= xe^x - \int e^x\ dx \\ &= xe^x - e^x + c \\ &= e^x(x-1) + c \end{align*}
    $$

    We add the integration constant at the end.

    **Remark**: Don't forget that we can quickly check if our answer is correct by differentiating. Using the product rule, we get

    $$
    \begin{align*} \dfrac{d}{dx}\Big( e^x(x-1) + c \Big) &= e^x(1) + e^x(x - 1) \\ &= e^x + xe^x - e^x \\ &= xe^x \end{align*}
    $$

#### Example 3

Let's try a slightly harder example.

Determine $\displaystyle\int t^2 \sin(t)\ dt$ using integration by parts.

??? success "Solution"

    We have more than one choice of how to split up the integral, but we choose $u = t^2$ for the usual reason.

    That leaves us with $dv = \sin(t)\ dt$.

    To find $du$, we differentiate $u$ with respect to $t$ to get $\dfrac{du}{dt} = 2t$ or $du = 2t\ dt$.

    To find $v$, we need to integrate $\dfrac{dv}{dt} = \sin(t)$ to get $v = -\cos(t)$ (again, we choose the constant of integration to be $0$).

    Now let's substitute our functions into our formula.

    Using the alternate formula, we have

    $$
    \begin{align*} \displaystyle \int \underbrace{\phantom{(}t^2\phantom{(}}_{u} \underbrace{\sin(t)~dt}_{dv} &= uv - \displaystyle\int v du \\ &= t^2(-\cos(t)) - \displaystyle\int (-\cos(t)) 2t dt \\ &= -t^2 \cos(t) + 2 \displaystyle\int t \cos(t)\ dt \end{align*}
    $$

    Now, let's pause and have a look. Did the formula work?

    The new integral is definitely simpler than the original integral, but it is not simple enough to integrate using our table or a substitution.

    To finish this question, we need to evaluate the integral $\displaystyle\int t \cos(t)\ dt$ using integration by parts one more time.

    Luckily, we did this integration in example 1 and we found that

    $$
    \displaystyle\int x \cos(x)\ dx = x \sin(x) + \cos(x) + c
    $$

    So to get the family of functions we want, we just need to substitute $t$ into this equation instead of our variable $x$.

    Using our variable of integration, $t$, instead of $x$, we have that

    $$
    \begin{align*} \displaystyle\int t^2 \sin(t) dt &=-t^2 \cos(t) + 2\displaystyle\int t \cos(t)\ dt \\ &= -t^2 \cos(t) + 2\Big[ t \sin(t) + \cos(t) + c \Big] \\ &= -t^2 \cos(t) + 2t \sin(t) + 2 \cos(t) + c', \quad \text{where}~c' = 2c \end{align*}
    $$

    Again, we can check our work here. This one's a little bit tougher because we have two products to deal with, but if you check your work you will find that the derivative of any function in this family on the right-hand side is equal to $t^2 \sin{t}$.

    So what's the moral of the story for this particular example? Hopefully it's clear that sometimes, while integration by parts is the right method for integration, it might not work after one iteration. You might need to do it again.

    **Remark**: If one application of integration by parts does not finish the question, but does manage to simplify the integral in question, then keep going!

### Check Your Understanding A

#### Question—Version 1

Which of the following equalities demonstrate(s) a correct application of integration by parts?

<!-- -->

a.  $\displaystyle\int(2 x-3) \sin (x) d x=(2 x-3)(-\cos (x))-\displaystyle\int 2(-\cos (x)) d x$
b.  $\displaystyle\int(2 x-3) \sin (x) d x=(2 x-3)(-\cos (x))-\displaystyle\int\left(x^2-3 x\right) \cos (x) d x$
c.  $\displaystyle\int(2 x-3) \sin (x) d x=\left(x^2-3 x\right) \sin (x)-\displaystyle\int\left(x^2-3 x\right) \cos (x) d x$
d.  $\displaystyle\int(2 x-3) \sin (x) d x=\left(x^2-3 x\right) \sin (x)-\displaystyle\int(2 x-3)(-\cos (x)) d x$

#### Answer—Version 1

Correct answers are a) and c).

#### Feedback—Version 1

Recall the formula for integration by parts:

$$
\int u d v=u v-\int v d u
$$

One correct application of IBP is as follows:

$$
\begin{align*} u &=2 x-3 & d v&=\sin (x) d x \\ d u &=2 d x & v &=-\cos (x) \\ \end{align*}
$$

$$
\int(2 x-3) \sin (x) d x =(2 x-3)(-\cos (x))-\int 2(-\cos (x)) d x
$$

Another correct application of IBP is the following:

$$
\begin{align*} u&=\sin (x) & d v&=2 x-3 d x \\ d u&=\cos (x) d x & v&=x^2-3 x \\ \end{align*}
$$

$$
\int(2 x-3) \sin (x) d x=\left(x^2-3 x\right) \sin (x)-\int\left(x^2-3 x\right) \cos (x) d x \\
$$

#### Question—Version 2

Which of the following equalities demonstrate(s) a correct application of integration by parts?

<!-- -->

a.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(x^3-4 x\right) \cos (x)-\displaystyle\int\left(x^3-4 x\right)(-\sin (x)) d x$
b.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(x^3-4 x\right) \cos (x)-\displaystyle\int\left(3 x^2-4\right) \sin (x) d x$
c.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(3 x^2-4\right) \sin (x)-\displaystyle\int\left(x^3-4 x\right)(-\sin (x)) d x$
d.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(3 x^2-4\right) \sin (x)-\displaystyle\int(6 x) \sin (x) d x$

#### Answer—Version 2

Correct answers are a) and d).

#### Feedback—Version 2

Recall the formula for integration by parts:

$$
\int u d v=u v-\int v d u
$$

One correct application of IBP is as follows:

$$
\begin{align*} u&=3 x^2-4 & d v&=\cos (x) d x \\ d u&=6 x d x & v&=\sin (x) \\ \end{align*}
$$

$$
\int\left(3 x^2-4\right) \cos (x) d x=\left(3 x^2-4\right) \sin (x)-\int(6 x) \sin (x) d x
$$

Another correct application of IBP is the following:

$$
\begin{align*} u&=\cos (x) & d v&=3 x^2-4 d x \\ d u&=-\sin (x) d x & v&=x^3-4 x \\ \end{align*}
$$

$$
\int\left(3 x^2-4\right) \cos (x) d x=\left(x^3-4 x\right) \cos (x)-\int\left(x^3-4 x\right)(-\sin (x)) d x
$$

Notice that only the first application simplifies the question!

The remaining formulas are not correct applications of IBP.

#### Question—Version 3

Which of the following equalities demonstrate(s) a correct application of integration by parts?

<!-- -->

a.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(x^3-5 x\right) e^x-\displaystyle\int\left(x^3-5 x\right) e^x d x$
b.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(x^3-5 x\right) e^x-\displaystyle\int\left(3 x^2-5\right) e^x d x$
c.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(3 x^2-5\right) e^x-\displaystyle\int(6 x) e^x d x$
d.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(3 x^2-5\right) e^x-\displaystyle\int\left(x^3-5 x\right) e^x d x$

#### Answer—Version 3

Correct answers are c) and d).

#### Feedback—Version 3

Recall the formula for integration by parts:

One correct application of IBP is as follows:

$$
\begin{align*} u&=3 x^2-5 & d v&=e^x d x \\ d u&=6 x d x & v&=e^x \\ \end{align*}
$$

$$
\int\left(3 x^2-5\right) e^x d x=\left(3 x^2-5\right) e^x-\int(6 x) e^x d x
$$

Another correct application of IBP is the following:

$$
\begin{align*} u&=e^x & d v&=3 x^2-5 d x \\ d u&=e^x d x & v&=x^3-5 x \\ \end{align*}
$$

$$
\int\left(3 x^2-5\right) e^x d x=\left(x^3-5 x\right) e^x-\int\left(x^3-5 x\right) e^x d x
$$

Notice that only the first application simplifies the question!

The remaining formulas are not correct applications of IBP.

## Lesson Part 4

### Evaluating Definite Integrals Using Integration by Parts

As with the method of substitution, the method of integration by parts can also be used to evaluate definite integrals.

Combining the formula for integration by parts and the fundamental theorem, we get the following formula for definite integrals.

Integration by parts (definite integrals)

$$
\displaystyle\int_{a}^{b} f(x)g'(x)\ dx = \Big[ f(x)g(x) \Big]_{a}^{b} - \int_{a}^{b} g(x)f'(x)\ dx
$$

Here you see it's exactly the same, except for now the two integrals in question have upper and lower limits of integration. This function $f(x)g(x)$ is actually evaluated between $a$ and $b$.

### Examples

Let's try to use this formula in an example.

#### Example 4

Evaluate $\displaystyle\int_{0}^{\pi/2} x \cos(x)\ dx$.

??? success "Solution"

    We already tackled this integrand in example 1, just dealing with indefinite integrals. Recall that we chose $f(x) = x$ and $g'(x) = \cos(x)$, which means $f'(x) = 1$ and $g(x) = \sin(x)$.

    Using the formula for integration by parts for definite integrals, we have

    $$
    \begin{align*} \displaystyle\int_{0}^{\frac{\pi}{2}} \underbrace{\phantom( x \phantom)}_{f(x)} \underbrace{\cos(x)}_{g'(x)} dx &=\Big[ f(x)g(x)\Big]_{0}^{\frac{\pi}{2}} - \displaystyle\int_{0}^{\frac{\pi}{2}} g(x)f'(x)\ dx \\ &= \Big[ x \sin(x) \Big]_{0}^{\frac{\pi}{2}} - \displaystyle\int_{0}^{\frac{\pi}{2}} \sin(x)\ dx \\ &= \Big[ x \sin(x) \Big]_{0}^{\frac{\pi}{2}} + \Big[ \cos(x) \Big]_{0}^{\frac{\pi}{2}} \\ &= \left[ \left(\dfrac{\pi}{2}\right) \sin\left( \dfrac{\pi}{2} \right) - (0)\sin(0) \right] + \left[ \cos\left(\dfrac{\pi}{2}\right) - \cos(0) \right] \\ &= \left[ \dfrac{\pi}{2}( 1) - 0 \right] + \left[ 0 -1 \right] \\ &= \dfrac{\pi}{2} - 1 \end{align*}
    $$

#### Example 5

Evaluate $\displaystyle\int_{1}^{e} \ln(x)\ dx$ using integration by parts.

??? success "Solution"

    Now the first thing you'll likely see here is that there's no real product in this integrand. We're used to dealing with products with integration by parts. But we still can use parts in this case.

    As usual, the hard part is figuring out how to divide our integral.

    Let's do this example using the alternate notation of $u$ and $v$.\
    We don't have too much choice here of how to split up our integral.\
    Let $u = \ln(x)$ and $dv = dx$. Then we have $du = \dfrac{1}{x}\ dx$ and $v = x$.

    Recall the alternate formula for parts: $\displaystyle\int u\ dv = uv - \int v\ du$.

    Substituting in the expressions for $u$, $v$, $du$, and $dv$ we get,

    $$
    \begin{align*} \displaystyle\int_{1}^{e} \ln(x)\ dx &=\Big[ \ln(x) (x) \Big]_{1}^{e} - \displaystyle\int_{1}^{e} x \left (\dfrac{1}{x}\ dx\right) \\ &= \Big[ x\ln(x) \Big]_{1}^{e} - \displaystyle\int_{1}^{e} 1\ dx \\ &= \Big[ x\ln(x) \Big]_{1}^{e} - \Big[ x \Big]_{1}^{e} \\ &= \left[ e \ln(e) - 1 \ln(1) \right] - \left[ e - 1 \right] \\ &= e - \left[ e - 1 \right] \\ &= 1 \end{align*}
    $$

    *Don't forget this means that the area between the curve $y = \ln(x)$ and the $x$-axis from $x = 1$ to $x = e$ is $1$.*

### Check Your Understanding B

#### Question—Version 1

Evaluate the integral $\displaystyle\int_1^2 2 x \ln (x) d x$ using intergration by parts with $u=\ln (x)$ and $d v=2 x d x$. Round your answer to two decimal places.

#### Answer—Version 1

$\displaystyle\int_1^2 2 x \ln (x) d x\approx 1.27$

#### Feedback—Version 1

Recall the formula for integration by parts:

Let

$$
\begin{align*} u&=\ln (x) & d v&=2 x d x \\ d u&=\dfrac{1}{x} d x & v&=x^2 \\ \end{align*}
$$

Using the formula for integration by parts

$$
\begin{align*} \int 2 x \ln (x) d x &=\ln (x)\left(x^2\right)-\int x^2 \dfrac{1}{x} d x \\ &=\ln (x) x^2-\dfrac{1}{2} x^2+c \end{align*}
$$

Therefore

$$
\begin{align*} \int_1^2 2 x \ln (x) d x &=\left[\ln (x) x^2-\dfrac{1}{2} x^2\right]_1^2 \\ &=\ln (2) 2^2-\dfrac{1}{2} 2^2-\left(\ln (1) 1^2-\dfrac{1}{2} 1^2\right) \\ & \approx 1.27 \end{align*}
$$

#### Question—Version 2

Evaluate the integral $\displaystyle\int_2^5 x \cos (x) d x$ using intergration by parts with $u=x$ and $d v=\cos (x) d x$. Round your answer to two decimal places.

#### Answer—Version 2

$\displaystyle\int_2^5 x \cos (x) d x\approx-5.91$

#### Feedback—Version 2

Recall the formula for integration by parts:

Let

$$
\int u d v=u v-\int v d u
$$

$$
\begin{align*} u &=x & d v &=\cos (x) d x \\ d u &=d x & v &=\sin (x) \end{align*}
$$

Using the formula for integration by parts

$$
\begin{align*} \int x \cos (x) d x &=x(\sin (x))-\int \sin (x) d x \\ &=x \sin (x)+\cos (x)+c \end{align*}
$$

Therefore

$$
\begin{align*} \int_2^5 x \cos (x) d x &=[x \sin (x)+\cos (x)]_2^5 \\ &=5 \sin (5)+\cos (5)-(2 \sin (2)+\cos (2)) \\ & \approx-5.91 \end{align*}
$$

#### Question—Version 3

Evaluate the given integral $\displaystyle\int_4^9 x e^{-x} d x$ using intergration by parts with $u=x$ and $d v=e^{-x} d x$. Round your answer to two decimal places.

#### Answer—Version 3

$\displaystyle\int_4^9 x e^{-x} d x\approx 0.09$

#### Feedback—Version 3

Recall the formula for integration by parts:

$$
\int u d v=u v-\int v d u
$$

Let

$$
\begin{align*} u & =x & d v & =e^{-x} d x \\ d u & =d x & v & =-e^{-x} \end{align*}
$$

Using the formula for integration by parts

$$
\begin{align*} \int x e^{-x} d x &=x\left(-e^{-x}\right)-\int-e^{-x} d x \\ &=-x e^{-x}-e^{-x}+c \end{align*}
$$

Therefore

$$
\begin{align*} \int_4^9 x e^{-x} d x &=\left[-x e^{-x}-e^{-x}\right]_4^9 \\ &=-9 e^{-9}-e^{-9}-\left(-4 e^{-4}-e^{-4}\right) \\ & \approx 0.09 \end{align*}
$$

## Lesson Part 5

### Examples

Let's finish this module with a more challenging example.

#### Challenge Example

Evaluate $\displaystyle\int e^x \sin(x)\ dx$.

??? success "Solution"

    First, we note that this integrand does not appear in our table of known integrals, nor can this integrand be simplified in any helpful way.

    A quick run through the obvious options for a substitution does not appear to be helpful either.

    Run through all of those for yourself, and try to come to the same conclusion.

    Therefore, we must use integration by parts to evaluate the integral.

    If we look at the integrand, it's a product of two functions, so that's good. But remember, we're looking for some function that gets simpler when we differentiate it.

    We notice that neither the function $e^x$ nor the function $\sin(x)$ get any simpler when differentiated; hence, there is no obvious decomposition of the integrand. But have some faith, and let's proceed.

    Let $u = e^x$ and $dv = \sin(x)\ dx$. Then $du = e^x\ dx$ and $v = -\cos(x)$.\
    From the formula, we get

    $$
    \displaystyle\int e^x \sin(x)\ dx = -e^x \cos(x) + \int e^x \cos(x)\ dx \qquad (1)
    $$

    Notice that the new integral is no simpler than the original one.

    We have seen integration by parts fail after just one application, so we will attempt to use integration by parts one more time. This time, we apply integration by parts to the new integral $\displaystyle\int e^x \cos(x)\ dx$.

    Let $u = e^x$ and $dv = \cos(x)\ dx$. Then we have $du = e^x\ dx$ and $v = \sin(x)$.\
    Using the formula again, we have

    $$
    \displaystyle\int e^x \cos(x)\ dx = e^x \sin(x) - \displaystyle\int e^x \sin(x)\ dx \qquad (2)
    $$

    Again, we are left with an integral that is no simpler than the first.\
    However, notice that the new integral in this case is *exactly* the integral that we started with.\
    Therefore, we can use some algebra to finish the problem.

    $$
    \begin{align*} (1) \ &\displaystyle\int e^x \sin(x)\ dx = -e^x \cos(x) + \int e^x \cos(x)\ dx \\ (2) \ &\displaystyle\int e^x \cos(x)\ dx = e^x \sin(x) - \displaystyle\int e^x \sin(x)\ dx \end{align*}
    $$

    Let's substitute equation $(2)$ into equation $(1)$ as follows:

    $$
    \begin{align*} \int e^x \sin(x)\ dx &= -e^x \cos(x) + {\color{NavyBlue} \int e^x \cos(x)\ dx} \qquad (1) \\ \int e^x \sin(x)~dx &=-e^x \cos(x) + \underbrace{e^x \sin(x) - \int e^x \sin(x)\ dx}_{(2)} \end{align*}
    $$

    Now we still have two integrals to deal with, but they're the same integral, $\displaystyle\int e^x \sin(x)~dx$.

    Adding $\displaystyle\int e^x \sin(x)\ dx$ to both sides, we arrive at

    $$
    2 \int e^x \sin(x)\ dx = -e^x \cos(x) + e^x \sin(x)
    $$

    After rearranging, dividing by $2$, and adding a constant of integration, we get the following equality.

    $$
    \displaystyle\int e^x \sin(x)\ dx = \dfrac{1}{2} e^x \Big(\sin(x) - \cos(x)\Big) + c
    $$

### Conclusion

This marks the end of the module and the end of our integral calculus unit. I want to leave you with a few concluding thoughts about a strategy for integration. So far, we've only dealt with cases where we're presented an integral, and we're essentially told what method to use. What do we do if we're presented with an integral with no context, and we're not sure what method to use?

Here you'll see a general strategy for integration using, of course, the tools that we've learned.

<!-- -->

1.  Check if you recognize the integrand as a function appearing in your bank of known indefinite integrals (or sums or differences of such functions).
2.  If that doesn't work, try to simplify the integrand so that it falls into the family from step 1.
3.  If that fails, attempt to use a substitution to simplify the integral. See if we have a composition of functions with the derivative of the inner function also appearing in the integrand.
4.  If this fails, attempt to use integration by parts to simplify the integral. Here, we're usually dealing with products of functions.
5.  If steps 1 - 4 fail, then you are generally forced to be more creative with your substitution choice. Perhaps a less obvious substitution will work.

There are many specific techniques for substitution that we have not discussed in this unit that are very helpful and important to include in a general integration strategy. You may be asked to do more exotic substitutions in the end of unit exercises.

Even with a good integration strategy, and many substitution tools at our disposal, we cannot evaluate “most” integrals using antiderivatives.

The truth is that there are many elementary integrands that cannot be dealt with in this manner, for example the indefinite integral

$$
\int e^{x^2}\ dx
$$

It's just a composition of two very nice functions, $e^u$ and then the function $u = x^2$. The indefinite integral of this function is not a family of functions that we would even recognize.

In the case where this results in the need to evaluate a definite integral with an integrand like $e^{x^2}$, we may need to go back to first principles.

It's a good thing we have Riemann sums to approximate definite integrals numerically!

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |

## Review

### Question 01—Version 1

Which of the following equalities demonstrate(s) a correct application of integration by parts?

<!-- -->

a.  $\displaystyle\int(2 x-3) \sin (x) d x=(2 x-3)(-\cos (x))-\displaystyle\int 2(-\cos (x)) d x$
b.  $\displaystyle\int(2 x-3) \sin (x) d x=(2 x-3)(-\cos (x))-\displaystyle\int\left(x^2-3 x\right) \cos (x) d x$
c.  $\displaystyle\int(2 x-3) \sin (x) d x=\left(x^2-3 x\right) \sin (x)-\displaystyle\int\left(x^2-3 x\right) \cos (x) d x$
d.  $\displaystyle\int(2 x-3) \sin (x) d x=\left(x^2-3 x\right) \sin (x)-\displaystyle\int(2 x-3)(-\cos (x)) d x$

#### Answer—Version 1

Correct answers are a) and c).

#### Feedback—Version 1

Recall the formula for integration by parts:

$$
\int u d v=u v-\int v d u
$$

One correct application of IBP is as follows:

$$
\begin{align*} u &=2 x-3 & d v&=\sin (x) d x \\ d u &=2 d x & v &=-\cos (x) \\ \end{align*}
$$

$$
\int(2 x-3) \sin (x) d x =(2 x-3)(-\cos (x))-\int 2(-\cos (x)) d x
$$

Another correct application of IBP is the following:

$$
\begin{align*} u&=\sin (x) & d v&=2 x-3 d x \\ d u&=\cos (x) d x & v&=x^2-3 x \\ \end{align*}
$$

$$
\int(2 x-3) \sin (x) d x=\left(x^2-3 x\right) \sin (x)-\int\left(x^2-3 x\right) \cos (x) d x \\
$$

### Question 01—Version 2

Which of the following equalities demonstrate(s) a correct application of integration by parts?

<!-- -->

a.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(x^3-4 x\right) \cos (x)-\displaystyle\int\left(x^3-4 x\right)(-\sin (x)) d x$
b.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(x^3-4 x\right) \cos (x)-\displaystyle\int\left(3 x^2-4\right) \sin (x) d x$
c.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(3 x^2-4\right) \sin (x)-\displaystyle\int\left(x^3-4 x\right)(-\sin (x)) d x$
d.  $\displaystyle\int\left(3 x^2-4\right) \cos (x) d x=\left(3 x^2-4\right) \sin (x)-\displaystyle\int(6 x) \sin (x) d x$

#### Answer—Version 2

Correct answers are a) and d).

#### Feedback—Version 2

Recall the formula for integration by parts:

$$
\int u d v=u v-\int v d u
$$

One correct application of IBP is as follows:

$$
\begin{align*} u&=3 x^2-4 & d v&=\cos (x) d x \\ d u&=6 x d x & v&=\sin (x) \\ \end{align*}
$$

$$
\int\left(3 x^2-4\right) \cos (x) d x=\left(3 x^2-4\right) \sin (x)-\int(6 x) \sin (x) d x
$$

Another correct application of IBP is the following:

$$
\begin{align*} u&=\cos (x) & d v&=3 x^2-4 d x \\ d u&=-\sin (x) d x & v&=x^3-4 x \\ \end{align*}
$$

$$
\int\left(3 x^2-4\right) \cos (x) d x=\left(x^3-4 x\right) \cos (x)-\int\left(x^3-4 x\right)(-\sin (x)) d x
$$

Notice that only the first application simplifies the question!

The remaining formulas are not correct applications of IBP.

### Question 01—Version 3

Which of the following equalities demonstrate(s) a correct application of integration by parts?

<!-- -->

a.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(x^3-5 x\right) e^x-\displaystyle\int\left(x^3-5 x\right) e^x d x$
b.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(x^3-5 x\right) e^x-\displaystyle\int\left(3 x^2-5\right) e^x d x$
c.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(3 x^2-5\right) e^x-\displaystyle\int(6 x) e^x d x$
d.  $\displaystyle\int\left(3 x^2-5\right) e^x d x=\left(3 x^2-5\right) e^x-\displaystyle\int\left(x^3-5 x\right) e^x d x$

#### Answer—Version 3

Correct answers are c) and d).

#### Feedback—Version 3

Recall the formula for integration by parts:

One correct application of IBP is as follows:

$$
\begin{align*} u&=3 x^2-5 & d v&=e^x d x \\ d u&=6 x d x & v&=e^x \\ \end{align*}
$$

$$
\int\left(3 x^2-5\right) e^x d x=\left(3 x^2-5\right) e^x-\int(6 x) e^x d x
$$

Another correct application of IBP is the following:

$$
\begin{align*} u&=e^x & d v&=3 x^2-5 d x \\ d u&=e^x d x & v&=x^3-5 x \\ \end{align*}
$$

$$
\int\left(3 x^2-5\right) e^x d x=\left(x^3-5 x\right) e^x-\int\left(x^3-5 x\right) e^x d x
$$

Notice that only the first application simplifies the question!

The remaining formulas are not correct applications of IBP.

### Question 02—Version 1

Evaluate the integral $\displaystyle\int_1^2 2 x \ln (x) d x$ using intergration by parts with $u=\ln (x)$ and $d v=2 x d x$. Round your answer to two decimal places.

#### Answer—Version 1

$\displaystyle\int_1^2 2 x \ln (x) d x\approx 1.27$

#### Feedback—Version 1

Recall the formula for integration by parts:

Let

$$
\begin{align*} u&=\ln (x) & d v&=2 x d x \\ d u&=\dfrac{1}{x} d x & v&=x^2 \\ \end{align*}
$$

Using the formula for integration by parts

$$
\begin{align*} \int 2 x \ln (x) d x &=\ln (x)\left(x^2\right)-\int x^2 \dfrac{1}{x} d x \\ &=\ln (x) x^2-\dfrac{1}{2} x^2+c \end{align*}
$$

Therefore

$$
\begin{align*} \int_1^2 2 x \ln (x) d x &=\left[\ln (x) x^2-\dfrac{1}{2} x^2\right]_1^2 \\ &=\ln (2) 2^2-\dfrac{1}{2} 2^2-\left(\ln (1) 1^2-\dfrac{1}{2} 1^2\right) \\ & \approx 1.27 \end{align*}
$$

### Question 02—Version 2

Evaluate the integral $\displaystyle\int_2^5 x \cos (x) d x$ using intergration by parts with $u=x$ and $d v=\cos (x) d x$. Round your answer to two decimal places.

#### Answer—Version 2

$\displaystyle\int_2^5 x \cos (x) d x\approx-5.91$

#### Feedback—Version 2

Recall the formula for integration by parts:

Let

$$
\int u d v=u v-\int v d u
$$

$$
\begin{align*} u &=x & d v &=\cos (x) d x \\ d u &=d x & v &=\sin (x) \end{align*}
$$

Using the formula for integration by parts

$$
\begin{align*} \int x \cos (x) d x &=x(\sin (x))-\int \sin (x) d x \\ &=x \sin (x)+\cos (x)+c \end{align*}
$$

Therefore

$$
\begin{align*} \int_2^5 x \cos (x) d x &=[x \sin (x)+\cos (x)]_2^5 \\ &=5 \sin (5)+\cos (5)-(2 \sin (2)+\cos (2)) \\ & \approx-5.91 \end{align*}
$$

### Question 02—Version 3

Evaluate the given integral $\displaystyle\int_4^9 x e^{-x} d x$ using intergration by parts with $u=x$ and $d v=e^{-x} d x$. Round your answer to two decimal places.

#### Answer—Version 3

$\displaystyle\int_4^9 x e^{-x} d x\approx 0.09$

#### Feedback—Version 3

Recall the formula for integration by parts:

$$
\int u d v=u v-\int v d u
$$

Let

$$
\begin{align*} u & =x & d v & =e^{-x} d x \\ d u & =d x & v & =-e^{-x} \end{align*}
$$

Using the formula for integration by parts

$$
\begin{align*} \int x e^{-x} d x &=x\left(-e^{-x}\right)-\int-e^{-x} d x \\ &=-x e^{-x}-e^{-x}+c \end{align*}
$$

Therefore

$$
\begin{align*} \int_4^9 x e^{-x} d x &=\left[-x e^{-x}-e^{-x}\right]_4^9 \\ &=-9 e^{-9}-e^{-9}-\left(-4 e^{-4}-e^{-4}\right) \\ & \approx 0.09 \end{align*}
$$

## Exercises

1.  <!-- -->

    a.  Determine $\displaystyle \int x \sin(3x) ~ dx$ using integration by parts with $u = x$ and $dv = \sin(3x) ~ dx$.
    b.  Determine $\displaystyle \int 4x \ln(x) ~ dx$ using integration by parts with $u = \ln(x)$ and $dv = 4x ~ dx$.
    c.  Determine $\displaystyle \int te^{-t} ~ dt$ using integration by parts with $u = t$ and $dv = e^{-t} ~ dt$.

2.  Determine the following indefinite integrals.

    <!-- -->

    a.  $\displaystyle \int (2x + 1) \cos(x) ~ dx$
    b.  $\displaystyle \int \cos(\theta) \ln( \sin(\theta) ) ~ d\theta$
    c.  $\displaystyle \int x \sec^2(x) ~ dx$

3.  Determine the following indefinite integrals.

    <!-- -->

    a.  $\displaystyle \int t^2 e^{t} ~ dt$
    b.  $\displaystyle \int (x^3 + 1) \ln(x) ~ dx$

4.  Evaluate the following definite integrals.

    <!-- -->

    a.  $\displaystyle \int^{4}_{1} \ln(\sqrt{x}) ~ dx$
    b.  $\displaystyle \int^{e}_{1} 3\left( \ln(x) \right)^2 ~ dx$
    c.  $\displaystyle \int^{1}_{0} \left( t^2 + t \right) e^t ~ dt$

5.  Evaluate the following definite integrals.

    <!-- -->

    a.  $\displaystyle \int^{\frac{\pi}{2}}_{-\frac{\pi}{2}} (x - 1)\sin(\pi x) ~ dx$
    b.  $\displaystyle \int^{2\pi}_{0} \theta^2 \cos(2 \theta) ~ d\theta$

6.  Determine the indefinite integral $\displaystyle \int e^{-x} \cos(x) ~ dx$.

7.  Determine the indefinite integral $\displaystyle \int e^{2\theta} \sin(3 \theta) ~ d\theta$.

8.  Evaluate the integral $\displaystyle \int x \ln(x + 1) ~ dx$ by first making a substitution and then using integration by parts.

9.  In this question, you will use integration to calculate the centroid (or centre of mass) of regions in the plane. If you think of a two-dimensional region as a thin, uniformly dense solid, then the centroid of the region is located at the balancing point of this object.

    Let $R$ be the region bounded by a continuous function $f(x) \geq 0$ over an interval $[a, b]$, and let $A$ denote the area of the region $R$. The $x$ and $y$ coordinates of the centroid of $R$ are calculated as follows:

    $$
    \begin{align*} x_c &= \frac{1}{A} \int^{b}_{a} x f(x) ~ dx \\ y_c &= \frac{1}{A} \int^{b}_{a} \frac{1}{2} \big[ f(x) \big]^2 ~ dx \end{align*}
    $$

    <!-- -->

    a.  Using the given formulas, determine the location of the centroid of the region bounded by the function $f(x) = 1$ over $[0, 2]$. Does this answer agree with what one would expect from looking at the region in question?
    b.  Using the given formulas, determine the location of the centroid of the region bounded by the function $f(x) = \sqrt{1 - x^2}$ over $[-1, 1]$. Does this answer agree with what one would expect from looking at the region in question?
    c.  Determine the location of the centroid of the region bounded by the function $f(x) = \ln(x)$ over $[1, e]$.

10. The following limit exists for all positive integers $n$:

    $$
    \lim_{t \to \infty} \int^{t}_{0} x^n e^{-x} ~ dx
    $$

    <!-- -->

    a.  Use integration by parts to show that

        $$
        \lim_{t \to \infty} \int^{t}_{0} x^n e^{-x} ~ dx = n \lim_{t \to \infty} \int^{t}_{0} x^{n - 1} e^{-x} ~ dx
        $$

        for all positive integers $n$.

    b.  Using the result from part a), determine the value of $\displaystyle \lim_{t \to \infty} \int^{t}_{0} x^5 e^{-x} ~ dx$.

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{1}{9} \sin(3x) - \dfrac{1}{3} x \cos(3x) + c$
        b.  $2x^2 \ln(x) - x^2 + c$
        c.  $-(t + 1)e^{-t} + c$

    2.  <!-- -->

        a.  $(2x + 1)\sin(x) + 2\cos(x) + c$
        b.  $\ln\big( \sin(\theta) \big) \sin(\theta) - \sin(\theta) + c$
        c.  $x\tan(x) - \ln\left\lvert \sec(x) \right\rvert + c$

    3.  <!-- -->

        a.  $\left( t^2 - 2t + 2 \right) e^t + c$
        b.  $\left( \dfrac{x^4}{4} + x \right) \ln(x) - \dfrac{x^4}{16} - x + c$

    4.  <!-- -->

        a.  $4 \ln(2) - \frac{3}{2}$
        b.  $3e - 6$
        c.  $e - 1$

    5.  <!-- -->

        a.  $2$
        b.  $\pi$

    6.  $\dfrac{1}{2} e^{-x} \big( \sin(x) - \cos(x) \big) + c$

    7.  $-\dfrac{3}{13} e^{2\theta} \big( \cos{(3\theta)} - \frac{2}{3}\sin{(3\theta)} \big) + c$

    8.  $\dfrac{1}{2} \left( x^2 - 1 \right) \ln(x+1) - \dfrac{1}{4} x^2 + \dfrac{1}{2} x + \dfrac{3}{4} + c = \dfrac{1}{2} \left( x^2 - 1 \right) \ln(x+1) - \dfrac{1}{4} x^2 + \dfrac{1}{2} x + c'$ where $c' = \dfrac{3}{4} + c$

    9.  <!-- -->

        a.  $\left( 1, \frac{1}{2} \right)$
        b.  $\left( 0, \frac{4}{3\pi} \right)$
        c.  $\left( \frac{1}{4} + \frac{1}{4}e^2, -1 + \frac{1}{2} e \right)$

    10. <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided with this question.

    2.  <!-- -->

        a.  One possible choice is

            $$
            \begin{align*} u &= 2x + 1 & dv &= \cos(x) ~ dx \\ du &= 2 dx + 1 & v &= \sin(x) ~ dx \end{align*}
            $$

            so

            $$
            \begin{align*} \int (2x + 1)\cos(x) ~ dx &= (2x + 1)\sin(x) - \int \sin(x) (2) ~ dx \\ &= (2x + 1)\sin(x) - 2 \int \sin(x) ~ dx \\ &= (2x + 1)\sin(x) + 2 \cos(x) + c \end{align*}
            $$

        b.  The antiderivative for $\ln\big( \sin(\theta) \big)$ is not known. Instead, split up the integral as

            $$
            \begin{align*} u &= \ln{\big( \sin(\theta) \big)} & dv &= \cos(\theta) ~ dx \\ du &= \dfrac{\cos(\theta)}{\sin(\theta)} d\theta & v &= \sin(\theta) \end{align*}
            $$

            so

            $$
            \begin{align*} \int \cos(\theta)\ln\big( \sin(\theta) \big) ~ d\theta &= \ln\big( \sin(\theta) \big)\sin(\theta) - \int \sin(\theta) \left( \dfrac{\cos(\theta)}{\sin(\theta)} \right) ~ d\theta \\ &= \ln\big( \sin(\theta) \big)\sin(\theta) - \int \cos(\theta) ~ d\theta \\ &= \ln\big( \sin(\theta) \big)\sin(\theta) - \sin(\theta) + c \end{align*}
            $$

            Note: We could also begin by making the substitution $u = \sin(\theta)$ to simplify the integral.

        c.  Since $x$ reduces to a simpler form when differentiated, and the antiderivative for $\sec^2(x)$ is known, let

            $$
            \begin{align*} u &= x & dv &= \sec^2(x) ~ dx \\ du &= dx & v &= \tan(x) \end{align*}
            $$

            so

            $$
            \begin{align*} \int x \sec^2(x) ~ dx &= x \tan(x) - \int \tan(x) ~ dx \\ &= x \tan(x) - \ln \left\lvert \sec(x) \right\rvert + c \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let

            $$
            \begin{align*} u &= \ln\left(\sqrt{x}\right) & dv &= dx \\ du &= \left( \frac{1}{\sqrt{x}} \right)\left( \frac{1}{2\sqrt{x}} \right) dx = \frac{1}{2x} dx & v &= x \end{align*}
            $$

            By the formula for definite integrals,

            $$
            \begin{align*} \int^{4}_{1} \ln{\left( \sqrt{x} \right)} ~ dx &= \left[x \ln{\left( \sqrt{x} \right)} \right]^{4}_{1} - \int^{4}_{1} x \left( \frac{1}{2x} \right) ~ dx \\ &= \big( 4 \ln{\left( \sqrt{4} \right)} - \ln{\left( \sqrt{1} \right)} \big) - \int^{4}_{1} \frac{1}{2} ~ dx \\ &= \big( 4 \ln{(2)} \big) - \left[ \frac{1}{2} x \right]^{4}_{1} \\ &= 4 \ln{(2)} - \left( \frac{4}{2} - \frac{1}{2} \right) \\ &= 4 \ln{(2)} - \frac{3}{2} \end{align*}
            $$

        b.  Let

            $$
            \begin{align*} u &= 3 \big( \ln{\left(x\right)} \big)^2 & dv &= dx \\ du &= 6 \big( \ln(x) \big) \cdot \frac{1}{x} dx = \frac{6\ln(x)}{x} dx & v &= x \end{align*}
            $$

            Therefore,

            $$
            \begin{align*} \int^{e}_{1} 3 \big( \ln{\left( x \right)} \big)^2 ~ dx &= \left[ 3x \big( \ln(x) \big)^2 \right]^{e}_{1} - \int^{e}_{1} x \left( \frac{6\ln(x)}{x} \right) ~ dx \\ &= 3 \left[ x \big( \ln(x) \big)^2 \right]^{e}_{1} - 6 \int^{e}_{1} \ln(x) ~ dx \\ &= 3 \left[ x \big( \ln(x) \big)^2 \right]^{e}_{1} - 6 \big[ x \ln(x) - x \big]^{e}_{1} \\ &= 3 \left[ e \big( \ln(e) \big)^2 - \big( \ln(1) \big)^2 \right] - 6 \left[ \big( e \ln(e) - e \big) - \big( \ln(1) - 1 \big) \right] \\ &= 3 \left[ e (1)^2 - (0)^2 \right] - 6 \left[ \big( e(1) - e \big) - \big( (0) - 1 \big) \right] \\ &= 3(e) - 6(1) \\ &= 3e - 6 \end{align*}
            $$

        c.  One possible choice is

            $$
            \begin{align*} u &= t^2 + t & dv &= e^t ~ dt \\ du &= (2t + 1) ~ dt & v &= e^t \end{align*}
            $$

            Thus,

            $$
            \begin{align*} \int^{1}_{0} \left( t^2 + t \right) e^t ~ dt &= \left[ \left( t^2 + t \right) e^t \right]^{1}_{0} - \int^{1}_{0} e^t (2t + 1) ~ dt \\ &= \left( 2e^{1} - 0e^{0} \right) - \int^{1}_{0} e^t \left( 2t + 1 \right) ~ dt \\ &= 2e - \int^{1}_{0} e^t \left( 2t + 1 \right) ~ dt \end{align*}
            $$

            To evaluate the second integral, use integration by parts again:

            $$
            \begin{align*} u &= 2t + 1 & dv &= e^t ~ dt \\ du &= 2 ~ dt & v &= e^t \end{align*}
            $$

            Therefore,

            $$
            \begin{align*} \int^{1}_{0} e^t \left( 2t + 1 \right) ~ dt &= \left[ \left( 2t + 1 \right) e^t \right]^{1}_{0} - \int^{1}_{0} 2e^t ~ dt \\ &= \left( 3e^{1} - 1e^{0} \right) - 2\left[ e^t \right]^{1}_{0} \\ &= (3e - 1) - 2\left( e^1 - e^0 \right) \\ &= 3e - 1 - 2e + 2 \\ &= e + 1 \end{align*}
            $$

            Substituting the value of this integral into the original equation gives

            $$
            \int^{1}_{0} \left( t^2 + t \right) e^t ~ dt = 2e - \int^{1}_{0} e^t (2t + 1) ~ dt = 2e - (e + 1) = e - 1
            $$

    5.  There is no solution provided for this question.

    6.  Let $u = e^{-x}$ and $dv = \cos(x) ~ dx$. Then $du = -e^{-x} ~ dx$ and $v = \sin(x)$. Using the formula for integration by parts and simplifying,

        $$
        \int e^{-x} \cos(x) ~ dx = e^{-x} \sin(x) - \int \sin(x) \left( -e^{-x} \right) ~ dx = -e^{-x} \sin(x) + \int e^{-x} \sin(x) ~ dx \tag{1}
        $$

        Note that the integral is not actually simpler! Trying integration by parts again on the new integral, $\displaystyle \int e^{-x} \sin(x) ~ dx$, let $u = e^{-x}$ and $dv = \sin(x) ~ dx$, giving $du = -e^{-x} ~ dx$ and $v = -\cos(x)$. Then,

        $$
        \int e^{-x} \sin(x) ~ dx = e^{-x} \left( -\cos(x) \right) - \int \big( -\cos(x) \big) \left( -e^{-x} \right) ~ dx = -e^{-x} \cos(x) - \int e^{-x} \cos(x) ~ dx \tag{2}
        $$

        Substituting $(2)$ into $(1)$,

        $$
        \begin{align*} \int e^{-x} \cos(x) ~ dx &= e^{-x} \sin(x) + \int e^{-x} \sin(x) ~ dx \\ &= e^{-x} \sin(x) + \underbrace{\left[ -e^{-x} \cos(x) - \int e^{-x} \cos(x) ~ dx \right]}_{(2)} \\ &= e^{-x} \sin(x) - e^{-x} \cos(x) - \int e^{-x} \cos(x) ~ dx \end{align*}
        $$

        Adding the term $\displaystyle \int e^{-x} \cos(x) ~ dx$ to both sides,

        $$
        2 \int e^{-x} \cos(x) ~ dx = e^{-x} \sin(x) - e^{-x} \cos(x)
        $$

        and dividing by $2$ and adding the constant of integration, we obtain

        $$
        \int e^{-x} \cos(x) ~ dx = \frac{1}{2} e^{-x} \big( \sin(x) - \cos(x) \big) + c
        $$

        This answer can be verified by differentiating:

        $$
        \begin{align*} \dfrac{d}{dx} \left[ \frac{1}{2} e^{-x} \big( \sin(x) - \cos(x) \big) + c \right] &= \frac{1}{2} \dfrac{d}{dx} \Big[ e^{-x} \big( \sin(x) - \cos(x) \big) \Big] \\ &= \frac{1}{2} \underbrace{\left[ e^{-x} \big( \cos(x) + \sin(x) \big) - e^{-x} \big( \sin(x) - \cos(x) \big) \right]}_{\text{product rule}} \\ &= \frac{1}{2} \left[ e^{-x} \cos(x) + e^{-x} \sin(x) - e^{-x} \sin(x) + e^{-x} \cos(x) \right] \\ &= \frac{1}{2} \left[ 2e^{-x} \cos(x) \right] \\ &= e^{-x} \cos(x) \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  As suggested in the question, first make a substitution to rewrite the integral (using a new variable, $w$, as $u$ will be used later on when applying integration by parts).

        Let $w = x + 1$ and so $dw = dx$. Then $x = w - 1$; substituting into the integrand,

        $$
        \int x \ln(x+1) ~ dx = \int (w - 1) \ln(w) ~ dw
        $$

        This new integral can be evaluated using integration by parts:

        $$
        \begin{align*} u &= \ln(w) & dv &= (w - 1) ~ dw \\ du &= \frac{1}{w} ~ dw & v &= \frac{1}{2} w^2 - w \end{align*}
        $$

        Therefore,

        $$
        \begin{align*} \int (w - 1) \ln(w) ~ dw &= \left( \frac{1}{2} w^2 - w \right) \ln(w) - \int \dfrac{\tfrac{1}{2} w^2 - w}{w} ~ dw \\ &= \left( \frac{1}{2} w^2 - w \right) \ln(w) - \int \left( \frac{1}{2} w - 1 \right) ~ dw \\ &= \left( \frac{1}{2} w^2 - w \right) \ln(w) - \frac{1}{4} w^2 + w + c \\ &= \left( \frac{1}{2}(x + 1)^2 - (x + 1) \right) \ln(x+1) - \frac{1}{4} (x + 1)^2 + (x + 1) + c \end{align*}
        $$

        since $w = x + 1$.

        This expression simplifies to $\displaystyle \int x \ln(x+1) ~ dx = \frac{1}{2} \left( x^2 - 1 \right) \ln(x+1) - \frac{1}{4} x^2 + \frac{1}{2}x + \frac{3}{4} + c = \frac{1}{2} \left( x^2 - 1 \right) \ln(x+1) - \frac{1}{4} x^2 + \frac{1}{2}x + c'$ where $c' = \dfrac{3}{4} + c$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Apply integration by parts to the integral $\displaystyle \int^{t}_{0} x^n e^{-x} ~ dx$.

            Let $u = x^n$ and $dv = e^{-x} ~ dx$. Then $du = nx^{n - 1} ~ dx$ and $v = -e^{-x}$. Using the formula for integration by parts,

            $$
            \begin{align*} \int^{t}_{0} x^n e^{-x} ~ dx &= \left[ -x^n e^{-x} \right]^{t}_{0} - \int^{t}_{0} n x^{n - 1} \left( -e^{-x} \right) ~ dx \\ &= -t^n e^{-t} + \int^{t}_{0} n x^{n - 1} e^{-x} ~ dx \\ &= -\dfrac{t^n}{e^t} + \int^{t}_{0} nx^{n - 1} e^{-x} ~ dx \end{align*}
            $$

            Using l'Hospital's rule, it can be shown that

            $$
            \lim_{t \to \infty} ~ \dfrac{t^n}{e^t} = 0
            $$

            for any positive integer $n$, and therefore,

            $$
            \begin{align*} \lim_{t \to \infty} \int x^n e^{-x} ~ dx &= \lim_{t \to \infty} \left[ -\dfrac{t^n}{e^t} + \int^{t}_{0} nx^{n - 1} e^{-x} ~ dx \right] \\ &= - \lim_{t \to \infty} \dfrac{t^n}{e^t} + n \lim_{t \to \infty} \int^{t}_{0} x^{n - 1} e^{-x} ~ dx & \text{since both limits in the sum exist} \\ &= -(0) + n \lim_{t \to \infty} \int^{t}_{0} x^{n - 1} e^{-x} ~ dx \\ &= n \lim_{t \to \infty} \int^{t}_{0} ~ x^{n - 1} e^{-x} ~ dx \end{align*}
            $$

        b.  Applying the result from part a) five times gives the following string of inequalities:

            $$
            \begin{align*} \lim_{t \to \infty} \int^{t}_{0} x^5 e^{-x} ~ dx &= 5 \lim_{t \to \infty} \int^{t}_{0} x^4 e^{-x} ~ dx \\ &= (5)(4) \lim_{t \to \infty} \int^{t}_{0} x^3 e^{-x} ~ dx \\ &= (5)(4)(3) \lim_{t \to \infty} \int^{t}_{0} x^2 e^{-x} ~ dx \\ &= (5)(4)(3)(2) \lim_{t \to \infty} \int^{t}_{0} x e^{-x} ~ dx \\ &= (5)(4)(3)(2)(1) \lim_{t \to \infty} \int^{t}_{0} e^{-x} ~ dx \\ &= 120 \lim_{t \to \infty} \int^{t}_{0} e^{-x} ~ dx \end{align*}
            $$

            Using the fundamental theorem,

            $$
            \int^{t}_{0} e^{-x} ~ dx = \left[ -e^{-x} \right]^{t}_{0} = -e^{-t} - (-e^{0}) = 1 - \frac{1}{e^t}
            $$

            Taking the limit as $t \to \infty$,

            $$
            \lim_{t \to \infty} \int^{t}_{0} e^{-x} ~ dx = \lim_{t \to \infty} \left( 1 - \frac{1}{e^t} \right) = 1
            $$

            The value of the limit in question is therefore

            $$
            \begin{align*} \lim_{t \to \infty} \int^{t}_{0} x^5 e^{-x} ~ dx &= 120 \lim_{t \to \infty} \int^{t}_{0} e^{-x} ~ dx \\ &= 120(1) \\ &= 120 \end{align*}
            $$

            *Note: the limit $\displaystyle \lim_{t \to \infty} f(x) dx$ is typically denoted by $\displaystyle \int^{\infty}_{0} f(x) ~ dx$ and called an improper integral as it has an infinite limit of integration. Can you think of a reasonable geometric interpretation of this improper integral, in terms of net areas?*
