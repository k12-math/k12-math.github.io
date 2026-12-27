---
title: "Antiderivatives and Indefinite Integrals"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/86"
course: "Calculus and Vectors"
---

# Antiderivatives and Indefinite Integrals

## Lesson Part 1

We've now seen how antiderivatives are fundamentally connected to the process of integration.

### In This Module

<!-- -->

-   We will explore the antiderivatives of familiar functions.
-   We will define the indefinite integral of a function.

In light of the fundamental theorem of calculus, finding an antiderivative for a given function, $f$, is a very powerful tool for integration. We will see that every differentiation rule in our repertoire will correspond to an integration rule. We will begin with some new definitions and notation.

### The Indefinite Integral

Recall that an antiderivative of a function, $f(x)$, is a function, $F(x)$, satisfying $F'(x) = f(x)$.

We've already seen that every function has an entire infinite family of antiderivatives. So now, we will now introduce notation to represent the *family* of antiderivatives of a given function $f$.

Because of the connection between antiderivatives and integrals established in the fundamental theorem, we use the notation

$$
\displaystyle\int{f(x)\ dx}
$$

to denote the family of antiderivatives for the function $f$, where we have an absence of limits of integration.

We call this the indefinite integral of $f$.

So,

$$
\displaystyle\int{f(x)\ dx = F(x) + c}
$$

where $F(x)$ is any antiderivative of $f$ and $c$ is a constant. The notation we use is $\displaystyle\int{f(x)\ dx}$ where we have an absence of limits of integration.

We call the constant, $c$, the constant of integration. Now, let's make a few comments about this new definition.

**Remarks**

<!-- -->

-   Make careful note here of the difference between a *definite* integral and an *indefinite* integral. Given a continuous function $f$, the definite integral $\displaystyle\int_{a}^{b} {f(x)\ dx}$, for any numbers $a$ and $b$, is a real number, while the indefinite integral $\displaystyle\int{f(x)\ dx}$ is a family of functions.
-   We use similar terminology for indefinite integration as we did for definite integration. In particular, we call $f$ the integrand and $x$ will be called the variable of integration. Once we have found $\displaystyle\int{f(x)\ dx}$, we say that we have determined the indefinite integral of $f$ with respect to $x$. We will generally reserve the word evaluate for when we're talking about definite integration.

In order to apply the second part of the fundamental theorem effectively, we need to familiarize ourselves with some formulas for antiderivatives (or indefinite integrals) of familiar functions.

We saw some examples of this in the first module on antiderivatives, but now we will examine all of the integration formulas that arise from our bank of differentiation formulas.

### The Power Rule

Recall the power rule for differentiation, $\dfrac{d}{dx}\Big(x^r\Big) = rx^{r-1}$ for all $r \in \mathbb{R}$, which can be rewritten as

If we use the power $r + 1$ instead of $r$.

$$
\dfrac{d}{dx}\Big(x^{r+1} \Big) = (r + 1)x^r\quad\text{for all}~r \in \mathbb{R}
$$

If $r \neq -1$, then this rule becomes

$$
\dfrac{d}{dx}\left(\dfrac{1}{r + 1}x^{r + 1} \right) = x^r \quad \text{for all}~r \neq -1
$$

If $r \neq -1$, then $F(x) = \dfrac{1}{r + 1} x^{r+1}$ is an antiderivative of $f(x) = x^r$, which leads us to the following integration rule.

Power rule for integration

For all $r \neq -1$, $\displaystyle\int{x^r\ dx} = \dfrac{1}{r+1}x^{r+1} + c$.

Recall that we also have the following rule for $r = -1$:

$$
\displaystyle\int{\dfrac{1}{x}\ dx} = \ln\lvert x \rvert + c
$$

The indefinite integrals of many other functions can be found in a similar fashion — by quickly reversing known differentiation formulas. Notice that we can verify each indefinite integral by differentiating the function on the right-hand side of the formula and observing that we obtain the integrand.

Take a minute to look through this table and convince yourselves that all of these integration formulas are correct.

### Table of Indefinite Integrals

| Differentiation Formula | Indefinite Integral |
| --- | --- |
| $\dfrac{d}{dx} \Big(\dfrac{1}{r+1} x^{r+1}\Big) = x^{r},\ r\neq -1$ | $\displaystyle\int x^{r}~dx = \dfrac{1}{r+1} x^{r+1} + c, r \neq -1$ |
| $\dfrac{d}{dx} \Big( \ln \lvert x \rvert \Big) = \dfrac{1}{x}$ | $\displaystyle\int \dfrac{1}{x}~dx= \ln \lvert x\rvert + c$ |
| $\dfrac{d}{dx} \Big( e^{x} \Big) = e^{x}$ | $\displaystyle\int e^{x}~dx = e^{x} + c$ |
| $\dfrac{d}{dx} \Big( a^{x} \Big) = a^{x} \ln(a), a \gt 0$ | $\displaystyle\int a^{x}~dx = \dfrac{a^{x}}{\ln(a)} +c , a\gt 0$ |
| $\dfrac{d}{dx} \Big( \sin(x) \Big) = \cos(x)$ | $\displaystyle\int \cos(x)~dx = \sin(x) +c$ |
| $\dfrac{d}{dx} \Big( \cos(x) \Big) = -\sin(x)$ | $\displaystyle\int \sin(x)~dx = -\cos(x) +c$ |
| $\dfrac{d}{dx} \Big( \tan(x) \Big) = \sec^{2}(x)$ | $\displaystyle\int \sec^{2}(x)~dx = \tan(x)+c$ |
| $\dfrac{d}{dx} \Big( \cot(x) \Big) = -\csc^{2}(x)$ | $\displaystyle\int \csc^{2}(x)~dx = -\cot(x)+c$ |
| $\dfrac{d}{dx} \Big( \sec(x) \Big) = \sec(x)\tan(x)$ | $\displaystyle\int \sec(x)\tan(x)~dx = \sec(x)+c$ |
| $\dfrac{d}{dx} \Big( \csc(x) \Big) = -\csc(x)\cot(x)$ | $\displaystyle\int \csc(x)\cot(x)~dx = -\csc(x) +c$ |

### Properties of Indefinite Integrals

Over the next few modules, we will be integrating familiar functions using various methods and these basic integration formulas will be at the centre of our calculations.

Note that while it is helpful to have these formulas memorized and readily available, we can always derive them, if necessary, by recalling the corresponding differentiation formulas.

Indefinite integrals satisfy many of the same properties that we saw were satisfied by definite integrals.

More precisely, we have the following three rules to deal with constant multiples, sums of functions, and differences of functions. These will look very similar to the rules that we saw for definite integrals.

<!-- -->

1.  Constant multiples: $\displaystyle\int{kf(x)\ dx} = k \int{f(x)\ dx}$ for any $k \in \mathbb{R}$
2.  Sum: $\displaystyle\int{\Big(f(x) + g(x)\Big)\ dx} = \int{f(x)\ dx} + \int{g(x)\ dx}$
3.  Difference: $\displaystyle\int{\Big(f(x) - g(x)\Big)\ dx} = \int{f(x)\ dx} - \int{g(x)\ dx}$

You'll notice that there are a few missing rules, for example, the 0 rule, the additivity rule, and the order of integration rule. But these are gone for the obvious reason, because they mentioned limits of integration which don't occur in indefinite integrals.

*What do these rules mean?* This might give us some idea of how to justify them.

For example, let's take the sum of functions. The sum rule says that any antiderivative of the function $f + g$ is the sum of an antiderivative of $f$ with an antiderivative of $g$. Conversely, the sum of any antiderivative of $f$ with any antiderivative of $g$ is an antiderivative of the function $f + g$. The other rules are similar. With this interpretation in mind, you should be able to verify for yourselves, using your knowledge of antiderivatives, that these properties are true.

## Lesson Part 2

### Examples

Now let's look at some examples of finding indefinite integrals.

#### Example 1

Power rule: $\displaystyle \int x^r~dx =\dfrac{1}{r+1}x^{r+1}+c$

Determine $\displaystyle\int{(x^2 - 3x + \sqrt{x})\ dx}$.

??? success "Solution"

    Now this function involves three terms that are either added or subtracted. Each of these we recognize as a particular power of $x$, possibly times a constant.

    So we'll deal with this indefinite integral term by term.

    Using the sum, difference, and constant multiple rules, we have

    $$
    \displaystyle\int{(x^2 - 3x + \sqrt{x})\ dx} = \int{x^2\ dx} - 3\int{x\ dx} + \int{\sqrt{x}\ dx}
    $$

    This uses one application of the difference rule, one application of the constant multiple rule, and one application of the sum rule.

    Now we can deal with each term separately.

    Looking at the first integral, what is the indefinite integral of the function $x^2$, with respect to $x$? Using the power rule, we have

    $$
    \displaystyle\int{x^2\ dx} = \dfrac{1}{3}x^3 + c_1, \quad \text{where}~c_1~\text{is some constant}
    $$

    Looking at the second integral, again, it's a power of $x$. Using the power rule, we have

    $$
    \displaystyle\int{x\ dx} = \dfrac{1}{2}x^2 + c_2, \quad \text{where}~c_2~\text{is some constant}
    $$

    The third integral is also a power of $x$.

    $$
    \begin{align*} \displaystyle\int{\sqrt{x} \ dx} &= \displaystyle\int{x^{\frac{1}{2}}}\ dx \\ &= \dfrac{1}{\frac{1}{2}+1}x^{\frac{1}{2}+1} + c_3, \quad \text{where}~c_3~\text{is some constant} \\ &= \dfrac{1}{\frac{3}{2}}x^{\frac{3}{2}} + c_3 \\ &= \dfrac{2}{3}x^{\frac{3}{2}} + c_3 \end{align*}
    $$

    So now let's substitute our expressions for these three separate indefinite integrals into our first equation. Therefore,

    $$
    \begin{align*} \displaystyle\int (x^{2} -3x + \sqrt{x})\ dx &= \int x^2~dx - 3\int x~dx +\int \sqrt{x}~dx \\ &= \left(\dfrac{1}{3}x^{3} +c_{1}\right) -3\left(\dfrac{1}{2}x^{2} + c_{2} \right) + \left(\dfrac{2}{3} x^{\frac{3}{2}}+ c_{3} \right) \\ &= \dfrac{1}{3}x^{3} -\dfrac{3}{2}x^{2} + \dfrac{2}{3} x^{\frac{3}{2}} + (c_{1} - 3c_{2} + c_{3}) \end{align*}
    $$

    Now by the sum rule, difference rule, and constant multiple rule, this certainly describes all antiderivatives of the function $x^2 - 3x + \sqrt{x}$ as we let the constants $c_1$, $c_2$, and $c_3$ vary, but this expression, while correct, is unnecessarily complicated.

    It is conventional to replace the last compound constant term with a single constant $c = c_1 - 3c_2 + c_3$ and write our final answer as

    $$
    \displaystyle\int (x^{2} -3x + \sqrt{x}) ~dx = \dfrac{1}{3}x^{3} -\dfrac{3}{2}x^{2} + \dfrac{2}{3} x^{\frac{3}{2}} + c
    $$

    If we do a quick check of our answer, we get that

    $$
    \begin{align*} \dfrac{d}{dx}\left(\dfrac{1}{3}x^3 - \dfrac{3}{2}x^2 + \dfrac{2}{3}x^{\frac{3}{2}} + c\right) &= 3\left(\dfrac{1}{3}x^2\right)-2\left(\dfrac{3}{2}x\right)+\dfrac{3}{2}\left(\dfrac{2}{3}x^{\frac{3}{2}-1}\right) \\ &= x^2 - 3x + \sqrt{x} \end{align*}
    $$

    Thus, we do have the correct family of antiderivatives.

    As you get more comfortable with evaluating integrals, you may be able to find antiderivatives by inspection and avoid the above intermediate steps.

    For example, with a bit of thought, you may recognize that the function $\dfrac{1}{3}x^3 - \dfrac{3}{2}x^2 + \dfrac{2}{3}x^{\frac{3}{2}}$ is an antiderivative of $x^2 - 3x + \sqrt{x}$ without splitting up the terms.

    In this case, we can go straight to the answer

    $$
    \displaystyle\int (x^{2} -3x + \sqrt{x}) ~dx = \dfrac{1}{3}x^{3} -\dfrac{3}{2}x^{2} + \dfrac{2}{3} x^{\frac{3}{2}} + c
    $$

    Really, this process just amounts to using the sum, difference, and constant multiples rules quickly in your head.

## Lesson Part 3

### Examples

Let's look at a second example.

#### Example 2

Determine $\displaystyle\int{\left(\cos(t) + 2\sin(t) + e^{3t}\right)~dt}$.

??? success "Solution"

    Now again, let's just remind ourselves that the variable of integration doesn't matter here. This just tells us what variable our function is going to be in terms of, but the process is exactly the same whether it's a $t$ or an $x$.

    Let's integrate term by term. We can split up the integral as follows:

    $$
    \displaystyle\int{(\cos(t) + 2\sin(t) + e^{3t})}\ dt = \int{\cos(t)}\ dt + 2\int{\sin(t)}\ dt + \int{e^{3t}}\ dt
    $$

    We get

    $\displaystyle\int{\cos(t)}\ dt = \sin(t) + c_1$ and $\displaystyle\int{\sin(t)}\ dt = -\cos(t) + c_2$

    straight from our integration formulas, but we do not have an exact formula for $\displaystyle\int{e^{3t}}\ dt$.

    This function clearly falls into the family $\displaystyle\int{e^u}\ du = e^u + c$, but here we have $u = 3t$.

    So let's go back to our method from our first module on Antiderivatives and try and figure out an antiderivative of this function.

    So we know what family we're looking for. So let's start by differentiating the function $e^{3t}$ and see what we get.

    Observe that by the chain rule,

    $$
    \dfrac{d}{dt}\Big(e^{3t} \Big) = 3e^{3t} \Rightarrow \dfrac{d}{dt}\left( \dfrac{e^{3t}}{3}\right)=e^{3t}
    $$

    so we get,

    $$
    \displaystyle\int{e^{3t}\ dt} = \dfrac{e^{3t}}{3} + c_3
    $$

    Again, we've evaluated our three indefinite integrals separately, and now we have to substitute those three back into our original equation.

    $$
    \begin{align*} \displaystyle\int \left(\cos(t) + 2\sin(t) + e^{3t}\right)dt &=\displaystyle \int \cos(t)~ dt + 2\int \sin(t)~dt +\int e^{3t}\ dt \\ &= \left(\sin(t) + c_{1} \right) +2 \left( -\cos(t) + c_{2}\right) + \left( \dfrac{e^{3t}}{3} + c_{3}\right) \\ &= \sin(t) - 2\cos(t) + \dfrac{e^{3t}}{3} + c, \quad \text{where } c = c_{1} + 2c_{2} + c_{3} \end{align*}
    $$

    To check your work, we differentiate the function on the right hand side and make sure that we get back our integrand.

    $$
    \dfrac{d}{dt}\left( \sin(t) - 2\cos(t) + \dfrac{e^{3t}}{3} + c \right) = \cos(t) + 2\sin(t) + e^{3t}
    $$

    Notice that we have stumbled upon a new integration formula.

    Since $\dfrac{d}{dx}\Big(e^{kx} \Big) = ke^{kx}$ for all $k$, we have

    $$
    \displaystyle\int{e^{kx}}\ dx = \dfrac{e^{kx}}{k} + c, \text{ for } k \neq 0
    $$

### Check Your Understanding A

#### Question

Which of the following integration formulas are correct?

<!-- -->

a.  $\displaystyle\int x^5 d x=\dfrac{1}{6} x^6+3+c$
b.  $\displaystyle\int x \sin (x) d x=\sin (x)+c$
c.  $\displaystyle\int 2 x \mathrm{e}^{3 x^2+12} d x=\mathrm{e}^{3 x^2+12}+c$

??? success "Answer"

    a\) is correct: $\displaystyle\int x^5 d x=\dfrac{1}{6} x^6+3+c$.

    **Feedback**

    The formula $\displaystyle\int f(x) d x=g(x)+c$ is correct if

    $$
    \dfrac{d}{d x}(g(x)+c)=f(x)
    $$

    For each formula, we find the derivative of the function on the right-hand side and check if it is equal to the integrand:

    <!-- -->

    a.  $\dfrac{d}{d x}\left(\dfrac{1}{6} x^6+3+c\right)=x^5$
    b.  $\dfrac{d}{d x}(\sin (x)+c)=\cos (x) \neq x \sin (x)$
    c.  $\dfrac{d}{d x}\left(\mathrm{e}^{3 x^2+12}+c\right)=6 x \mathrm{e}^{3 x^2+12} \neq 2 x \mathrm{e}^{3 x^2+12}$

## Lesson Part 4

### Examples

Let's finish off the module with one last example.

#### Example 3

Determine $\displaystyle\int{\dfrac{\sqrt{u} + u\sec^2(u)}{u}}\ du$.

??? success "Solution"

    Again, we're using a new variable of integration, $u$, instead of $x$ or $t$, but the process is exactly the same.

    So the first thing to do is see if this function falls into any of the families from our table of known integrals. Well, it doesn't look like a function from our table, but here, if we simplify the integrand first, then it will look like something we recognize.

    $$
    \begin{align*} \dfrac{\sqrt{u} + u \sec^{2}(u)}{u} &= \dfrac{\sqrt{u}}{u} + \dfrac{u \sec^{2}(u)}{u} \\ &= \dfrac{1}{\sqrt{u}} + \sec^{2}(u) \end{align*}
    $$

    Now, each of these two terms does appear in our table of known integrals. Using our table, we see that an antiderivative of $\dfrac{1}{\sqrt{u}} = u^{-\frac{1}{2}}$ is $2u^{\frac{1}{2}} = 2\sqrt{u}$ and an antiderivative of $\sec^2(u)$ is $\tan(u)$, so an antiderivative of the sum of the functions is $2 \sqrt{u} + \tan(u)$.

    Therefore, we have

    $$
    \begin{align*} \displaystyle\int \dfrac{\sqrt{u} + u \sec^{2}(u)}{u} du &= \displaystyle\int \left(\dfrac{1}{\sqrt{u}} + \sec^{2}(u) \right)du \\ &= 2\sqrt{u} + \tan(u) + c \end{align*}
    $$

    Again, as soon as you finish an indefinite integral, you always want to check your work. And if we differentiate this function, then we indeed get back our original integrand.

### Check Your Understanding B

#### Question—Version 1

Determine the following indefinite integral $\displaystyle\int\left(e^x-4^x\right) d x$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 1

$\displaystyle\int\left(e^x-4^x\right) d x=e^x-\dfrac{4^x}{\ln (4)}+c$

#### Feedback—Version 1

Recall that an indefinite integral represents a family of functions.

As

$$
\begin{align*} \int e^x d x&=e^x+c_1 \quad\text { and } \\ \int 4^x d x&=\dfrac{4^x}{\ln (4)}+c_2 \end{align*}
$$

we have

$$
\int\left(e^x-4^x\right) d x=e^x-\dfrac{4^x}{\ln (4)}+c
$$

#### Question—Version 2

Determine the indefinite integral $\displaystyle\int\left(5^x-\sec ^2(x)\right) d x$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 2

$\displaystyle\int\left(5^x-\sec ^2(x)\right) d x=\dfrac{5^x}{\ln (5)}-\tan (x)+c$

#### Feedback—Version 2

Recall that an indefinite integral represents a family of functions.

As

$$
\begin{align*} \int 5^x d x &=\dfrac{5^x}{\ln (5)}+c_1 \quad\text { and } \\ \int \sec ^2(x) d x &=\tan (x)+c_2 \end{align*}
$$

we have

$$
\int\left(5^x-\sec ^2(x)\right) d x=\dfrac{5^x}{\ln (5)}-\tan (x)+c
$$

#### Question—Version 3

Determine the indefinite integral $\displaystyle\int\left(\sin (x)+3^x\right) d x$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 3

$\displaystyle\int\left(\sin (x)+3^x\right) d x=-\cos (x)+\dfrac{3^x}{\ln (3)}+c$

#### Feedback—Version 3

Recall that an indefinite integral represents a family of functions.

As

$$
\begin{align*} \int \sin (x) d x &=-\cos (x)+c_1 \text { and } \\ \int 3^x d x &=\dfrac{3^x}{\ln (3)}+c_2 \end{align*}
$$

we have

$$
\int\left(\sin (x)+3^x\right) d x=-\cos (x)+\dfrac{3^x}{\ln (3)}+c
$$

### Conclusion

In the next module, we will continue this process and use the same method to start evaluating definite integrals.

Now we have a big bank of formulas for finding antiderivatives of familiar functions. Using the fundamental theorem of calculus, this will allow us to evaluate many definite integrals.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |

## Review

### Question 01

Which of the following integration formulas are correct?

<!-- -->

a.  $\displaystyle\int x^5 d x=\dfrac{1}{6} x^6+3+c$
b.  $\displaystyle\int x \sin (x) d x=\sin (x)+c$
c.  $\displaystyle\int 2 x \mathrm{e}^{3 x^2+12} d x=\mathrm{e}^{3 x^2+12}+c$

??? success "Answer"

    a\) is correct: $\displaystyle\int x^5 d x=\dfrac{1}{6} x^6+3+c$.

    **Feedback**

    The formula $\displaystyle\int f(x) d x=g(x)+c$ is correct if

    $$
    \dfrac{d}{d x}(g(x)+c)=f(x)
    $$

    For each formula, we find the derivative of the function on the right-hand side and check if it is equal to the integrand:

    <!-- -->

    a.  $\dfrac{d}{d x}\left(\dfrac{1}{6} x^6+3+c\right)=x^5$
    b.  $\dfrac{d}{d x}(\sin (x)+c)=\cos (x) \neq x \sin (x)$
    c.  $\dfrac{d}{d x}\left(\mathrm{e}^{3 x^2+12}+c\right)=6 x \mathrm{e}^{3 x^2+12} \neq 2 x \mathrm{e}^{3 x^2+12}$

### Question 02—Version 1

Determine the following indefinite integral $\displaystyle\int\left(e^x-4^x\right) d x$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 1

$\displaystyle\int\left(e^x-4^x\right) d x=e^x-\dfrac{4^x}{\ln (4)}+c$

#### Feedback—Version 1

Recall that an indefinite integral represents a family of functions.

As

$$
\begin{align*} \int e^x d x&=e^x+c_1 \quad\text { and } \\ \int 4^x d x&=\dfrac{4^x}{\ln (4)}+c_2 \end{align*}
$$

we have

$$
\int\left(e^x-4^x\right) d x=e^x-\dfrac{4^x}{\ln (4)}+c
$$

### Question 02—Version 2

Determine the indefinite integral $\displaystyle\int\left(5^x-\sec ^2(x)\right) d x$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 2

$\displaystyle\int\left(5^x-\sec ^2(x)\right) d x=\dfrac{5^x}{\ln (5)}-\tan (x)+c$

#### Feedback—Version 2

Recall that an indefinite integral represents a family of functions.

As

$$
\begin{align*} \int 5^x d x &=\dfrac{5^x}{\ln (5)}+c_1 \quad\text { and } \\ \int \sec ^2(x) d x &=\tan (x)+c_2 \end{align*}
$$

we have

$$
\int\left(5^x-\sec ^2(x)\right) d x=\dfrac{5^x}{\ln (5)}-\tan (x)+c
$$

### Question 02—Version 3

Determine the indefinite integral $\displaystyle\int\left(\sin (x)+3^x\right) d x$. Use $c$ to represent an arbitrary constant.

#### Answer—Version 3

$\displaystyle\int\left(\sin (x)+3^x\right) d x=-\cos (x)+\dfrac{3^x}{\ln (3)}+c$

#### Feedback—Version 3

Recall that an indefinite integral represents a family of functions.

As

$$
\begin{align*} \int \sin (x) d x &=-\cos (x)+c_1 \text { and } \\ \int 3^x d x &=\dfrac{3^x}{\ln (3)}+c_2 \end{align*}
$$

we have

$$
\int\left(\sin (x)+3^x\right) d x=-\cos (x)+\dfrac{3^x}{\ln (3)}+c
$$

## Exercises

1.  Verify the following indefinite integrals using differentiation.

    <!-- -->

    a.  $\displaystyle \int \sin(\pi x) ~ dx = -\frac{1}{\pi} \cos(\pi x) + c$
    b.  $\displaystyle \int \dfrac{1}{\sqrt{x + 2}} ~ dx = 2\sqrt{x + 2} + c$
    c.  $\displaystyle \int 2\left( e^{3x} - x \right) ~ dx = \frac{2}{3}e^{3x} - x^2 + c$
    d.  $\displaystyle \int xe^{x} ~ dx = (x - 1)e^x + c$

2.  Determine whether or not the following indefinite integrals are correct.

    <!-- -->

    a.  $\displaystyle \int \left( 3x + 1 \right)^3 ~ dx = \frac{1}{12} \left( 3x + 1 \right)^4 + c$
    b.  $\displaystyle \int x \sin(x) ~ dx = -\frac{x^2}{2} \cos(x) + c$
    c.  $\displaystyle \int xe^{2x} ~ dx = xe^{2x} - \frac{e^{2x}}{2} + c$
    d.  $\displaystyle \int x\cos(x) ~ dx = \cos(x) + x \sin(x) - 2 + c$

3.  Determine the indefinite integrals of the following powers of $x$.

    <!-- -->

    a.  $\displaystyle \int x ~ dx$
    b.  $\displaystyle \int x^4 ~ dx$
    c.  $\displaystyle \int \frac{1}{x^2} ~ dx$
    d.  $\displaystyle \int \sqrt{x^3} ~ dx$

4.  Determine the indefinite integrals of the following polynomials.

    <!-- -->

    a.  $\displaystyle \int \left( x^2 + x \right) ~ dx$
    b.  $\displaystyle \int \left( 1 - x^3 \right) ~ dx$
    c.  $\displaystyle \int \left( x^2 - 2x + 2 \right) ~ dx$
    d.  $\displaystyle \int \left( 5x^4 + 3x^2 + 2x \right) ~ dx$

5.  Determine the indefinite integrals of the following trigonometric functions.

    <!-- -->

    a.  $\displaystyle \int \left( \sin(x) + \cos(x) \right) ~ dx$
    b.  $\displaystyle \int \left( 2\sec^2(x) - \sin(x) \right) ~ dx$
    c.  $\displaystyle \int \left( \sec(x)\tan(x) - 1 \right) ~ dx$
    d.  $\displaystyle \int \csc(x) \left( \cot(x) + \csc(x) \right) ~ dx$

6.  Determine the following indefinite integrals involving exponentials.

    <!-- -->

    a.  $\displaystyle \int \left( \sqrt{x} + 2e^x \right) ~ dx$
    b.  $\displaystyle \int \left( 3 \sin(x) - e^x + 1 \right) ~ dx$
    c.  $\displaystyle \int \left( 2^x + 3^x \right) ~ dx$

7.  Determine the following indefinite integrals.

    <!-- -->

    a.  $\displaystyle \int \left( 2x - \sqrt[3]{x^2} \right) ~ dx$
    b.  $\displaystyle \int \left( e^t - 2\cos(t) + \frac{1}{t^2} \right) ~ dt$
    c.  $\displaystyle \int \left( x^5 + \frac{3}{x} - \frac{1}{3} \sec^2(x) \right) ~ dx$

8.  Determine the following indefinite integrals by first simplifying the integrand.

    <!-- -->

    a.  $\displaystyle \int \dfrac{2e^{2x} + e^x x^3}{2e^x} ~ dx$
    b.  $\displaystyle \int \dfrac{\sin(t) + \cos^2(t)}{\cos^2(t)} ~ dt$
    c.  $\displaystyle \int \dfrac{\sqrt{u} - u^2 \sin{(u)} + 5}{u^2} ~ du$

9.  Determine the following indefinite integrals. (Note: You may need to simplify the integrands first.)

    <!-- -->

    a.  $\displaystyle \int \left( \frac{1}{x} - \frac{1}{x^2} + \frac{1}{x^3} \right) ~ dx$
    b.  $\displaystyle \int 3^{u + 1} ~ du$
    c.  $\displaystyle \int \left( \dfrac{x \csc^2(x) + 2}{x} \right) ~ dx$
    d.  $\displaystyle \int \left( \dfrac{\cos(\theta) + \sin^{3}(\theta)}{\sin^2(\theta)} \right) ~ d\theta$
    e.  $\displaystyle \int \left( e^{-2t} + \cos(\pi t) - \sin(\pi t) \right) ~ dt$
    f.  $\displaystyle \int 2^{x - 1} ~ dx$

10. Verify the following properties of definite integrals:

    <!-- -->

    a.  For all $k \in \mathbb{R}$ and all continuous functions $f$, $\displaystyle \int k f(x) ~ dx = k \int f(x) ~ dx$
    b.  For all continuous functions $f$ and $g$, $\displaystyle \int \left( f(x) + g(x) \right) ~ dx = \int f(x) ~ dx + \int g(x) ~ dx$

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{d}{dx} \Big( -\dfrac{1}{\pi} \cos(\pi x) + c \Big) = \sin(\pi x)$
        b.  $\dfrac{d}{dx} \Big( 2\sqrt{x + 2} + c \Big) = \dfrac{1}{\sqrt{x + 2}}$
        c.  $\dfrac{d}{dx} \left( \dfrac{2}{3} e^{3x} - x^2 + c \right) = 2e^{3x} - 2x$
        d.  $\dfrac{d}{dx} \Big( (x - 1)e^x + c \Big) = xe^x$

    2.  See solutions.

    3.  <!-- -->

        a.  $\dfrac{1}{2}x^2 + c$
        b.  $\dfrac{1}{5}x^5 + c$
        c.  $-\dfrac{1}{x} + c$
        d.  $\dfrac{2}{5} \sqrt{x^5} + c$

    4.  <!-- -->

        a.  $\dfrac{1}{3}x^3 + \dfrac{1}{2}x^2 + c$
        b.  $x - \dfrac{1}{4}x^4 + c$
        c.  $\dfrac{1}{3}x^3 - x^2 + 2x + c$
        d.  $x^5 + x^3 + x^2 + c$

    5.  <!-- -->

        a.  $-\cos(x) + \sin(x) + c$
        b.  $2\tan(x) + \cos(x) + c$
        c.  $\sec(x) - x + c$
        d.  $-\csc(x) - \cot(x) + c$

    6.  <!-- -->

        a.  $\dfrac{2}{3}\sqrt{x^3} + 2e^x + c$
        b.  $-3\cos(x) - e^x + x + c$
        c.  $\dfrac{2^x}{\ln(2)} + \dfrac{3^x}{\ln(3)} + c$

    7.  <!-- -->

        a.  $x^2 - \dfrac{3}{5}x^{\frac{5}{3}} + c$
        b.  $e^{t} - 2\sin(t) - \dfrac{1}{t} + c$
        c.  $\dfrac{1}{6}x^6 + 3\ln\left\lvert x \right\rvert - \dfrac{1}{3} \tan(x) + c$

    8.  <!-- -->

        a.  $e^x + \dfrac{1}{8}x^4 + c$
        b.  $\sec(t) + t + c$
        c.  $-\dfrac{2}{\sqrt{u}} + \cos(u) - \dfrac{5}{u} + c$

    9.  <!-- -->

        a.  $\ln\left\lvert x \right\rvert + \dfrac{1}{x} - \dfrac{1}{2x^2} + c$
        b.  $\dfrac{3^{u+1}}{\ln(3)} + c$
        c.  $-\cot(x) + 2\ln\left\lvert x \right\rvert + c$
        d.  $-\csc(\theta) - \cos(\theta) + c$
        e.  $-\dfrac{1}{2}e^{-2t} + \dfrac{1}{\pi} \big( \sin(\pi t) + \cos(\pi t) \big) + c$
        f.  $\dfrac{2^{x-1}}{\ln(2)} + c$

    10. See solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  If $c$ is any constant, then, by the power rule and the chain rule,

            $$
            \dfrac{d}{dx} \left[ \frac{1}{12} \left( 3x + 1 \right)^4 + c \right] = \frac{4}{12} \left( 3x + 1 \right)^3(3) + 0 = \left( 3x + 1 \right)^3
            $$

            so the indefinite integral is correct.

        b.  If $c$ is any constant, then, by the product rule,

            $$
            \dfrac{d}{dx} \left[ -\dfrac{x^2}{2} \cos(x) + c \right] = -\dfrac{x^2}{2} \big( -\sin(x) \big) + (-x)\cos(x) + 0 = \dfrac{x^2}{2} \sin(x) - x\cos(x)
            $$

            Since the resulting function is not equal to the given integrand, the integral is incorrect.

        c.  If $c$ is any constant, then, by the power rule and the chain rule,

            $$
            \dfrac{d}{dx} \left[ xe^{2x} - \dfrac{e^{2x}}{2} + c \right] = x\left( 2e^{2x} \right) + e^{2x}(1) - \dfrac{2e^{2x}}{2} + 0 = 2xe^{2x} + e^{2x} - e^{2x} = 2xe^{2x}
            $$

            The resulting function is the integrand multipled by $2$, so the integral is, in fact, not correct.

        d.  If $c$ is any constant, then, by the product rule,

            $$
            \dfrac{d}{dx} \Big[ \cos(x) + x\sin(x) - 2 + c \Big] = -\sin(x) + x\cos(x) + \sin(x)(1) - 0 + 0 = x \cos(x)
            $$

            which is equal to the given integrand. Therefore, the integral is correct.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int \left( x^2 + x \right) ~ dx &= \int x^2 ~ dx + \int x ~ dx \\ &= \left( \dfrac{1}{3}x^3 + c_1 \right) + \left( \dfrac{1}{2}x^2 + c_2 \right) \\ &= \dfrac{1}{3}x^3 + \dfrac{1}{2}x^2 + c \end{align*}
            $$

            where $c = c_1 + c_2$.

        b.  &nbsp;

            $$
            \begin{align*} \int \left( 1 - x^3 \right) ~ dx &= \int 1 ~ dx - \int x^3 ~ dx \\ &= \left( x + c_1 \right) - \left( \dfrac{1}{4}x^4 + c_2 \right) \\ &= x - \dfrac{1}{4}x^4 + c \end{align*}
            $$

            where $c = c_1 - c_2$.

        c.  &nbsp;

            $$
            \begin{align*} \int \left( x^2 - 2x + 2 \right) ~ dx &= \int x^2 ~ dx - \int 2x ~ dx + \int 2 ~ dx \\ &= \left( \frac{1}{3} x^3 + c_1 \right) - \left( x^2 + c_2 \right) + \left(2x + c_3 \right) \\ &= {\dfrac{1}{3}}x^{3} - x^{2} + 2x + c \end{align*}
            $$

            where $c = c_1 - c_2 + c_3$.

        d.  &nbsp;

            $$
            \begin{align*} \int \left(5x^4 + 3x^2 + 2x \right) ~ dx &= \int 5x^4 ~ dx + \int 3x^2 ~ dx + \int 2x ~ dx \\ &= \left( x^5 + c_1 \right) + \left( x^3 + c_2 \right) + \left( x^2 + c_3 \right) \\ &= x^5 + x^3 + x^2 + c \end{align*}
            $$

            where $c = c_1 + c_2 + c_3$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int \left( \sqrt{x} + 2e^x \right) ~ dx &= \int x^{\frac{1}{2}} ~ dx + 2 \int e^x ~ dx \\ &= \left( \dfrac{2}{3}x^{\frac{3}{2}} + c_1 \right) + 2\left( e^x + c_2 \right) \\ &= \dfrac{2}{3}\sqrt{x^3} + 2e^x + c \end{align*}
            $$

            where $c = c_1 + 2c_2$.

        b.  &nbsp;

            $$
            \begin{align*} \int \left( 3\sin(x) - e^x + 1 \right) ~ dx &= 3 \int \sin(x) ~ dx - \int e^x ~ dx + \int 1 ~ dx \\ &= 3\left( -\cos(x) + c_1 \right) - \left( e^x + c_2 \right) + \left( x + c_3 \right) \\ &= -3\cos(x) - e^x + x + c \end{align*}
            $$

            where $c = 3c_1 - c_2 + c_3$.

        c.  &nbsp;

            $$
            \begin{align*} \int \left( 2^x + 3^x \right) ~ dx &= \int 2^x ~ dx + \int 3^x ~ dx \\ &= \left( \frac{2^x}{\ln(2)} + c_1 \right) + \left( \frac{3^x}{\ln(3)} + c_2 \right) \\ &= \frac{2^x}{\ln(2)} + \frac{3^x}{\ln(3)} + c \\ \end{align*}
            $$

            where $c = c_1 + c_2$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int \dfrac{2e^{2x} + e^x x^3}{2e^x} ~ dx &= \int \left( \dfrac{2e^{2x}}{2e^x} + \dfrac{e^x x^3}{2e^x} \right) ~ dx \\ &= \int \left( e^x + \frac{1}{2} x^3 \right) ~ dx \\ &= e^x + \frac{1}{8} x^4 + c \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \int \dfrac{\sin(t) + \cos^2(t)}{\cos^2(t)} ~ dt &= \int \left( \dfrac{\sin(t)}{\cos^2(t)} + 1 \right) ~ dt \\ &= \int \Big( \tan(t) \sec(t) + 1 \Big) ~ dt \\ &= \sec(t) + t + c \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \int \dfrac{\sqrt{u} - u^2\sin(u) + 5}{u^2} ~ dx &= \int \left( u^{-\frac{3}{2}} - \sin(u) + 5u^{-2} \right) du \\ &= \dfrac{1}{-\tfrac{3}{2} + 1} u^{-\frac{3}{2} + 1} + \cos(u) + 5 \left( \dfrac{1}{-2 + 1} u^{-2 + 1} \right) + c \\ &= \dfrac{1}{\left( -\tfrac{1}{2} \right)} u^{-\frac{1}{2} + 1} + \cos(u) + 5 \left( \dfrac{1}{(-1)} u^{-1} \right) + c \\ &= -\frac{2}{\sqrt{u}} + \cos(u) - \frac{5}{u} + c \\ \end{align*}
            $$

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Let $F(x)$ be any antiderivative of $f(x)$. Then $\displaystyle \int f(x) ~ dx = F(x) + c$, so

            $$
            k \int f(x) ~ dx = k \left( F(x) + c \right) = kF(x) + kc
            $$

            where $c$ is any constant. Letting $C = kc$, then

            $$
            k \int f(x) ~ dx = kF(x) + C
            $$

            where $C$ is any constant.

            Now we need to verify that $\int kf(x) ~ dx$ is the *same* family of functions. Since $\left( k F(x) \right)' = k F'(x) = k f(x)$, the function $k F(x)$ is an antiderivative of the function $k f(x)$, and hence

            $$
            \int k f(x) ~ dx = k F(x) + C
            $$

            as desired. The result follows.

        b.  Let $F(x)$ be any antiderivative of $f(x)$ and $G(x)$ be any antiderivative of $g(x)$. Then

            $$
            \int f(x) ~ dx + \int g(x) ~ dx = \left( F(x) + c_1 \right) + \left( G(x) + c_2 \right) = F(x) + G(x) + c
            $$

            where $c = c_1 + c_2$ is any constant.

            Now we need to verify that $\int \left( f(x) + g(x) \right) ~ dx$ is the *same* family of functions. Since $\left( F(x) + G(x) \right)' = F'(x) + G'(x) = f(x) + g(x)$, the function $F(x) + G(x)$ is an antiderivative of the function $f(x) + g(x)$ and hence

            $$
            \int \big( f(x) + g(x) \big) ~ dx = F(x) + G(x) + c
            $$

            as desired.
