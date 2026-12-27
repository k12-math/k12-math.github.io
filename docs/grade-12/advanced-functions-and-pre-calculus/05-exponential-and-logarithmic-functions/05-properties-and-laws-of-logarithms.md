---
title: "Properties and Laws of Logarithms"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/210"
course: "Advanced Functions and Pre-Calculus"
---

# Properties and Laws of Logarithms

## Lesson Part 1

### Introduction

When working with exponents, we employ a variety of properties and laws to help simplify and evaluate exponential expressions, some of which are shown here.

| Properties | Laws/Rules |
| --- | --- |
| $c^0 = 1, ~c \neq 0$ | Product of Powers: $(c^m)(c^n)=c^{m+n}$ |
| $c^{-n} = \dfrac{1}{c^n}$ | Quotient of Powers: $\dfrac{c^m}{c^n} = c^{m-n}$ |
| $c^{\frac{1}{n}} = \sqrt[n]{c}$ | A Power of a Power: $(c^m)^n = c^{mn}$ |

Logarithms have similar properties and laws which we will discuss in this module and apply to simplify logarithmic expressions and solve simple exponential and logarithmic equations.

We will first define a common logarithm.

#### Common Logarithms

A logarithm base $10$ is called a common logarithm. For simplicity, $\log_{10}(x)$ is often written $\log(x)$, with base $10$ understood.

Common logarithms were the first logarithms introduced to carry out complicated calculations in the decimal number system (base $10$).

The log function log on your calculator works in base $10$.

### Examples

#### Example 1

Evaluate.

**a.** $\log (0.001)$

**b.** $\log(70)$

**c.** $\log (-100)$

??? success "Solution"

    **a.** It sometimes helps to express the logarithm with the base 10 to clarify your thought process. However, it is not necessary to do this.

    Evaluating this logarithm, we have

    $$
    \begin{align*} \log_{10}{(0.001)} &=\log_{10}{\left(\dfrac{1}{1000}\right)} \\ &=\log_{10}{(10^{-3})} \\ &=-3 \end{align*}
    $$

    You can also use the log function on your calculator log. This works in base $10$ (common base).

    Confirm this answer with your calculator, then use your calculator to evaluate $\log(70)$ and $\log(-100)$.

    **b.** $\log(70) = 1.84509804 \ldots$

    Since this answer is the value of an exponent, it is important to keep $3$ or $4$ decimal places in your answer when rounding.

    Therefore, $\log (70) \approx 1.845$. This means that $10^{1.845} \approx 70$.

    **c.**The calculator returns an error when asked to determine $\log (-100)$.

    Why is this?

    If we let $\log (-100)= n$, then $10^n = -100$.

    There is no value for $n$ such that $10^n$ produces a negative value since the base is positive.

    Also, remember that the domain of the logarithmic function $y = \log_{c}(x), c \gt 0,~ c \neq 1$ is $\left\{ x \mid x \gt 0, x \in \mathbb{R} \right\}$.

    The graph of $y = \log_{10}(x)$ shown here supports the fact that the $\log(-100)$ does not exist.

    ![The graph of the function y equals log base 10 of x, which has domain x greater than 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/9115505c-elf_5_log10.png)

#### Example 2

The next set of questions involve logarithms within an exponential expression. Evaluate each, then use your answers to **a)** and **b)** to predict an answer for **c)**.

**a)** $4^{\log_{4}{(64)}}$

**b)** $5^{\log_{5} {\left(\frac{1}{25}\right)}}$

**c)** $3^{\log_{3}{(20)}}$

??? success "Solution"

    When evaluating the answer for **a)** and **b)**, we begin with the value of the exponent.

    **a)** We have

    $$
    \begin{align*} 4^{\color{BrickRed}{\log_{4}(64)}} &=4^{\color{BrickRed}3} \\ &=64 \end{align*}
    $$

    **b)** We have

    $$
    \begin{align*} 5^{\color{BrickRed}{\log_{5} \left(\frac{1}{25} \right)}} &=5^{\color{BrickRed}{-2}} \\ &=\dfrac{1}{25} \end{align*}
    $$

    Notice $4^{\log_{4}{\color{NavyBlue}(64)}} = {\color{NavyBlue}64}$ and $5^{\log_{5}{ {\color{NavyBlue} \left( \frac{1}{25} \right)}}} = {\color{NavyBlue}{\dfrac{1}{25}}}$. It would seem that $3^{\log_{3}(20)}$ should equal $20$.

    **c)** If we let ${\color{BrickRed}3}^{\color{Mulberry}{\log_{3}(20)}} = {\color{NavyBlue}n}$ and convert to logarithmic form, we have

    $$
    \begin{align*} \log_{\color{BrickRed}{3}}{\color{NavyBlue}(n)} &= {\color{Mulberry}{\log_{3}(20)}} \\ \therefore n &= 20 \end{align*}
    $$

    This property of logarithms follows from the exponent property, where two powers of the same base are equal if and only if their exponents are equal.

    Thus,

    $$
    3^{\log_{3}(20)} = 20
    $$

##### In general, $c^{\log_{c}(n)} = n$ for all $c \gt 0,~ c \neq 1, ~n \gt 0$. Similarly, $\log_{c}(c^n) = n$ for all $c \gt 0,~ c \neq 1,~ n \in \mathbb{R}$.

Remember, a logarithm will reverse or undo the operation of exponentiation, much like multiplication will undo division. This is simply what is happening within each of these statements.

## Lesson Part 2

### Examples

In this next example, we are asked to solve for $x$ in simple equations involving logarithms. Try solving each of these equations using the equivalent exponential form.

#### Example 3

Solve for $x$.

**a.** $\log_{16} \left( \sqrt{8} \right)= x \qquad\qquad$

**b.** $\log_{x}\left(15\right)= 2 \qquad\qquad$

**c.** $\log_{4}\left(x\right)= 0$

Solve each of these equations using the equivalent exponential form:

$$
\log_{\color{BrickRed}c}({\color{NavyBlue}m})= {\color{Mulberry}n} \Longleftrightarrow {\color{NavyBlue}m}={\color{BrickRed}c}^{\color{Mulberry}n}~\text{when}~{\color{BrickRed}c} \gt 0, {\color{BrickRed}c} \neq 1, {\color{NavyBlue}m} \gt 0
$$

??? success "Solution"

    **a.** We solve the equivalent exponential equation by finding a common base and equating the bases.

    $$
    \begin{align*} \log_{\textcolor{BrickRed}{16}}\left( \textcolor{NavyBlue}{\sqrt{8}} \right)= \textcolor{Mulberry}{x} \quad \implies \quad \textcolor{BrickRed}{16}^{\textcolor{Mulberry}{x}} &=\textcolor{NavyBlue}{8^{\frac{1}{2}}} \\ (2^4)^x &= (2^3)^{\frac{1}{2}} \\ 4x &= \dfrac{3}{2} \\ \therefore x &= \dfrac{3}{8} \end{align*}
    $$

    **b.** The equivalent exponential form is a quadratic equation.

    $$
    \log_{\textcolor{BrickRed}{x}}(\textcolor{NavyBlue}{15})= \textcolor{Mulberry}{2} \quad \implies \quad \textcolor{BrickRed}{x}^{\textcolor{Mulberry}{2}}=\textcolor{NavyBlue}{15}
    $$

    $$
    x = \pm \sqrt{15}
    $$

    But, the base of the logarithmic expression must be positive. Therefore, $x \gt 0$.

    $$
    \therefore x = \sqrt{15}
    $$

    **c.**

    $$
    \begin{align*} \log_{\textcolor{BrickRed}{4}}(\textcolor{NavyBlue}{x})= \textcolor{Mulberry}{0} \quad \implies \quad \textcolor{BrickRed}{4}^{\textcolor{Mulberry}{0}} &=\textcolor{NavyBlue}{x} \\ \therefore x &= 1 \end{align*}
    $$

    **Note:**

    $\log_{c}(1)=0$, for all $c \gt 0$, $c\neq 1$. This follows from the exponential property $c^0 = 1$, $c \neq 0$.

#### Check Your Understanding A, B, and C

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 4

Solve $\log_{9}(\log_{8}(x-3)) = -\dfrac{1}{2}$.

??? success "Solution"

    This equation involves a logarithm within a logarithm.

    First note the restrictions on $x$ since the argument of a logarithm must be positive.

    $$
    \begin{align*} x-3 &\gt 0 \\ x &\gt 3 \end{align*}
    $$

    and

    $$
    \begin{align*} \log_{8}(x-3) &\gt 0 \\ x-3 &\gt 1 \\ x &\gt 4 \end{align*}
    $$

    Thus, $x \gt 4$.

    Most logarithmic equations can be solved using the equivalent exponential form. We begin with the conversion

    $$
    \begin{align*} \log_{\color{BrickRed}9}({\color{NavyBlue}{\log_{8}(x-3)}}) = -{\color{Mulberry}{\dfrac{1}{2}}} \quad \implies \quad {\color{BrickRed}9}^{\color{Mulberry}{-\frac{1}{2}}} &= {\color{NavyBlue}{\log_{8}(x-3)}} \\ \dfrac{1}{3} &= \log_{8}(x-3) \end{align*}
    $$

    We now convert this statement to exponential form.

    $$
    \begin{align*} \log_{\textcolor{BrickRed}{8}}{\color{NavyBlue}(x-3)} = {\color{Mulberry}{\dfrac{1}{3}}} \quad \implies \quad {\color{BrickRed}8}^{\color{Mulberry}{\frac{1}{3}}} &={\color{NavyBlue}{x - 3}} \\ 2 &= x-3 \\ x &= 5 \end{align*}
    $$

    Therefore, $x = 5$, which satisfies the condition $x \gt 4$.

#### Example 5

Solve $8^{\log_{4}(x+1)} = 27$.

??? success "Solution"

    The equation in this example has a logarithmic expression within an exponential equation.

    First note restrictions on $x$; since $x+1 \gt 0$, then $x \gt -1$.

    We cannot solve this exponential equation by finding common bases since we cannot express $8$ and $27$ with the same base. We can, however, simplify the left side of the equation.

    We know $c^{\log_{c}(n)} = n$, $n \gt 0$, but the bases must be the same.

    The logarithm is base $4$ and we can express $8$ as a power base $4$; that is, $8 = 4^{\frac{3}{2}}$.

    $$
    \begin{align*} 8^{\log_{4}(x+1)} &=27 \\ \left(4^{\color{BrickRed}{\frac{3}{2}}}\right)^{\color{NavyBlue}{\log_{4}(x+1)}} &= 27 \\ \left(4^{\color{NavyBlue}{\log_{4}(x+1)}}\right)^{\color{BrickRed}{\frac{3}{2}}} &=27 \quad \text{since}~(x^a)^b = (x^b)^a = x^{ab} \end{align*}
    $$

    Using the property $c^{\log_{c}(n)} = n$, $n \gt 0$, we know $4^{\log_{4}(x+1)}= x + 1$.

    So our equation simplifies to

    $$
    \begin{align*} (x+1)^{\frac{3}{2}} &= 27 \\ \left( (x+1)^{\frac{3}{2}} \right)^{\frac{2}{3}} &= 27^{\frac{2}{3}} \\ x+1 &= \left(\sqrt[3]{27}\right)^2 \\ x+1 &= 9 \\ x &= 8 \quad \text{which satisfies}~x \gt -1 \end{align*}
    $$

    Therefore, $x=8$.

    Keep in mind that raising both sides of an equation to an even exponent may produce extra incorrect results. However, in this situation, squaring both sides of the equation resulted in a correct solution. Identifying the restrictions on the variable in the original equation will help in identifying any extraneous roots.

### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Laws of Logarithms

#### Logarithm of a Product

Product Law

$$
\log_{c}(xy) = \log_{c}(x) + \log_{c}(y),~\text{where}~c \gt 0, c \neq 1, x \gt 0, y \gt 0
$$

This is the logarithmic form of the exponent law $(c^m)(c^n) = c^{m+n}$.

**Proof:**

Let $\log_{c}(x) = m$ and $\log_{c}(y) = n$.

Then, $c^m = x$ and $c^n = y$.

Now,

$$
\begin{align*} \log_{c}(xy) &=\log_{c}(\textcolor{BrickRed}{c^m \cdot c^n}) &\text{since}~x=c^m~\text{and}~y=c^n \\ &= \log_{c}(\textcolor{BrickRed}{c^{m+n}}) \\ &= m + n &\text{but}~m = \log_{c}(x)~\text{and}~n = \log_{c}(y) \\ &=\log_{c}(x) + \log_{c}(y) \end{align*}
$$

$\therefore \log_{c}(xy) = \log_{c}(x) + \log_{c}(y)$, as required.

#### Logarithm of a Quotient

Quotient Law

$$
\log_{c}{\left( \dfrac{x}{y} \right)} = \log_{c}(x) - \log_{c}(y),~\text{where}~c \gt 0, c \neq 1, x \gt 0, y \gt 0
$$

This is the logarithmic form of the exponent law $\dfrac{c^m}{c^n} = c^{m-n}$.

**Proof:**

Let $\log_{c}(x)= m$ and $\log_{c}(y) = n$.

Rewriting each in exponential form gives $c^m = x$ and $c^n = y$.

Now,

$$
\begin{align*} \log_{c}\left(\dfrac{x}{y}\right) &= \log_{c}\left(\textcolor{BrickRed}{\dfrac{c^m}{c^n}}\right) \\ &= \log_{c}(\textcolor{BrickRed}{c^{m-n}}) \\ &= m - n &\text{but}~m = \log_{c}(x) \text{and}~n = \log_{c}(y) \\ &=\log_{c}(x) - \log_{c}(y) \end{align*}
$$

$\therefore \log_{c}\left(\dfrac{x}{y}\right) = \log_{c}(x) - \log_{c}(y)$, as required.

We can see in this proof that we are applying the corresponding exponential law for the quotient of powers.

#### Logarithm of a Power

Power Law

$$
\log_{c}(x^n) = n\log_{c}(x),~\text{where}~c \gt 0, c \neq 1, x \gt 0
$$

This is the logarithmic form of the exponent law $(c^m)^n = c^{mn}$.

**Proof:**

Let $\log_{c}(x) = m$. Then, $c^m = x$.

Now,

$$
\begin{align*} \log_{c}(x^n) &= \log_{c}\left (\textcolor{BrickRed}{(c^m)^n}\right) &\text{since}~x=c^m~\text{and}~y=c^n \\ &= \log_{c}(\textcolor{BrickRed}{c^{mn}}) \\ &= mn &\text{but}~m = \log_{c}(x) \\ &=n\log_{c}(x) \end{align*}
$$

$\therefore \log_{c}(x^n) = n\log_{c}(x)$, as required.

## Lesson Part 4

### Examples

Let's work through some examples involving these laws.

#### Example 6

Simplify each expression to a single logarithm.

**a.** $\log_{3}(x) + \log_{3}(x-1) - \log_{3}(2x)$

**b.** $\log (2p) - 2\log (q) + 3\log (pq)$

??? success "Solution"

    **a.** We apply the product and quotient laws for the sum and difference of the logarithms. We can then simplify the argument here by cancelling a factor of $x$ from the numerator and denominator.

    $$
    \begin{align*} \log_{3}(x) + \log_{3}(x-1) - \log_{3}(2x) &=\log_{3}\Big ( x(x-1)\Big)-\log_{3}(2x) \\ &= \log_{3}{\left( \dfrac{x(x-1)}{2x} \right)} \\ &= \log_{3}{\left( \dfrac{x-1}{2} \right)} \end{align*}
    $$

    Note that $x\gt 1$ to ensure the argument of each logarithm is positive.

    **b.** We must first apply the power law to the second and third exponents, bringing the coefficient in front of the log up as the exponent. We can now express the three logarithms as a single logarithm using the product and quotient law. We then simplify using exponent laws.

    $$
    \begin{align*} \log (2p) - 2\log (q) + 3\log (pq) &=\log (2p) - \log \left(q^2\right) + \log \left ( (pq)^3\right) \\ &=\log_{}\left(\dfrac{2p}{q^2}\right)+\log_{} \left ( p^3q^3\right) \\ &=\log_{}{\left( \dfrac{2p}{q^2}(p^{3}q^{3}) \right)} \\ &=\log (2p^{4}q) \end{align*}
    $$

    Note that $p\gt 0$ and $q\gt 0$ to ensure that the arguments of the logarithms in the original statement are positive.

#### Check Your Understanding E

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 7

Express $\log_{2}{\left(\dfrac{4x^2}{\sqrt{y}}\right)}$ in terms of $\log_{2}(x)$ and $\log_{2}(y)$.

??? success "Solution"

    In this example, we will use the laws of logarithms to break up a single logarithm into the components $\log_{2}(x)$ and $\log_{2}(y)$.

    We must first apply the quotient and product laws to express the logarithm as a sum and difference.

    Then we apply the power law to bring down the exponents in the last two terms.

    Here, the first term, $\log_{2}(4)$, can be simplified to $2$.

    $\log_{2}{\left(\dfrac{4x^2}{\sqrt{y}}\right)} \\ =\log_{2}(4x^2) - \log_{2}(\sqrt{y}) \\ =\log_{2}(4) + \log_{2}(x^2) - \log_{2}\left(y^{\frac{1}{2}}\right) \\ =\log_{2}(4) + 2\log_{2}(x) - \dfrac{1}{2}\log_{2}(y) \\ =2 + 2\log_{2}(x) - \dfrac{1}{2}\log_{2}(y)$

    **Note:** To express $\log_{2} \left ( \dfrac{4x^2}{\sqrt{y}}\right)$ in terms of $\log_{2}(x)$ and $\log_{2}(y)$, implies $x\gt 0$ and $y\gt 0$.

    Restrictions on the variables for $\log_{2} \left ( \dfrac{4x^2}{\sqrt{y}}\right)$ are $y\gt 0$ and $x\neq 0$.

    Restrictions on the variables for $2+2\log_{2}(x)-\dfrac{1}{2}\log_{2}(y)$ are $x\gt 0$ and $y \gt 0$.

    In order to apply the power law to express $\log_{2}(x^2)$ as $2\log_{2}(x)$, $x$, the base of the power, must be greater than zero.

    This is important to keep in mind when applying the power law.

#### Check Your Understanding F

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 8

Simplify and evaluate $2\log_{3}(12) - \log_{3}(6) - 3\log_{3}(2)$.

??? success "Solution"

    To simplify this logarithmic statement, we first apply the power law, moving the coefficients up to exponents in the first and third term.

    The quotient law can then be applied to express the statement as a single logarithm.

    The argument simplifies to 3, and thus the value of the statement is 1.

    $2\log_{3}(12) - \log_{3}(6) - 3\log_{3}(2) \\ =\log_{3}\left(12^2\right) - \log_{3}(6) - \log_{3}\left(2^3\right) \\ =\log_{3}\left (\dfrac{144}{6}\right)-\log_{3} (8) \\ =\log_{3}\left({\dfrac{144}{6(8)}}\right) \\ =\log_{3}(3) \\ =1$

### Check Your Understanding G

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 5

### Examples

#### Example 9

Use logarithms to solve $5^x = 30$.

??? success "Solution"

    $30$ cannot be easily expressed as a power of $5$, so we would not solve this exponential equation using common bases.

    Earlier in this unit, we used a systematic trial and error method to determine the value of the exponent in this situation.

    **Method 1:**\
    We can now solve this exponential equation using the power law of logarithms.

    $$
    5^x =30
    $$

    The first step is to take the logarithm base $10$ of each side of the equation.

    $$
    \log (5^x) =\log (30)
    $$

    Then, using the power rule for logarithms, we can bring the exponent down in front of the logarithm and multiply.

    $$
    x\log (5) =\log (30)
    $$

    Isolating $x$, we obtain an exact value for $x$.

    $$
    x =\dfrac{\log (30)}{\log (5)}
    $$

    Using the calculator, we can obtain an approximate value for the exponent.

    $$
    x \approx 2.113
    $$

    To verify this answer, we can check or show that $5^{2.113} = 29.98635...$

    We worked base $10$ to allow us to use the common $\log$ function on the calculator. However, any base would work here.

    **Method 2:**

    Another exact solution to $5^x = 30$ can be found by re-expressing this exponential equations in logarithmic form.

    Thus,

    $$
    x = \log_{5}(30)
    $$

    We can also conclude that

    $$
    \log_{5}(30) = \dfrac{\log (30)}{\log (5)},
    $$

    the solution obtained in our first approach.

    This leads directly to the change of base formula, used to convert a logarithm to a logarithm with a different base.

### Laws of Logarithms

#### Change of Base Formula

$$
\log_{c}(x) = \dfrac{\log_{a}(x)}{\log_{a}(c)},~\text{where}~a~\text{and}~c \gt 0, a~\text{and}~c \neq 1, x \gt 0
$$

**Proof:**

We will consider a proof to this formula.

Let $\log_{c}(x) = n$, so

$$
c^n = x
$$

Then we can take the $\log_a$ of each side of this exponential statement.

$$
\log_{a}(c^n) = \log_{a}(x)
$$

Then we can apply the power rule for logarithms.

$$
\log_{a}(c^n) = \log_{a}(x)
$$

The exponent $n$ can be brought down in front as a coefficient.

$$
n\log_{a}(c) = \log_{a}(x)
$$

Dividing both sides by $\log_a(c)$, we have

$$
n = \dfrac{\log_{a}(x)}{\log_{a}(c)}
$$

But $n = \log_{c}(x)$

$$
\log_{c}(x) = \dfrac{\log_{a}(x)}{\log_{a}(c)}
$$

This formula allows us to convert any logarithm to a different base. For example, $\log_{3}(20)$ can be calculated using the common log function log on the calculator by converting the base $3$ logarithm to base $10$.

$$
\log_{3}(20) = \dfrac{\log (20)}{\log (3)}
$$

Therefore, $\log_{3}(20) \approx 2.7268$.

#### Check Your Understanding H

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### An Observation

In the previous module, Logarithmic Functions, we determined graphically that $\log_{\frac{1}{2}}(x) = -\log_{2}(x)$, since the graph of $y = \log_{\frac{1}{2}}(x)$ is a reflection of $y = \log_{2}(x)$ in the $x$-axis.

We can prove this algebraically using the change of base formula.

$$
\begin{align*} \log_{\frac{1}{2}}(x) &= \dfrac{\log_{2}(x)}{\log_{2}{\left( \frac{1}{2} \right)}} \\ &= \dfrac{\log_{2}(x)}{-1} \\ &= -\log_{2}(x) \end{align*}
$$

![The graph of y equals log base one half of x and y equals log base 2 of x, which are symmetrical across the x axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/52563cb9-elf_5_graph.png)

## Lesson Part 6

### Laws of Logarithms

#### Challenge Problem

If $\log_{2}(x), 1 + \log_{4}(x)$, and $\log_{8}(4x)$ are consecutive terms of a geometric sequence, determine the possible values of $x$.

**Note:**\
A geometric sequence is a sequence of the form $a$, $ar$, $ar^2$, $ar^3$, $\ldots$ , $ar^{n-1}$, $\ldots$ where the ratio of any term to the preceding term is constant $\left( \dfrac{t_{n+1}}{t_n} = r,~ r \neq 0, ~n \geq 1, ~n \in \mathbb{Z} \right), ~a\neq 0$.

??? success "Solution"

    Since $\log_{2}(x), 1 + \log_{4}(x)$, and $\log_{8}(4x)$ are consecutive terms of a geometric sequence, then

    $$
    \dfrac{1 + \log_{4}(x)}{\log_{2}(x)} = \dfrac{\log_{8}(4x)}{1 + \log_{4}(x)}
    $$

    Now, the arguments of these logarithmic expressions must be positive. So, $x \gt 0$ and $4x \gt 0$, and thus $x \gt 0$.

    Also, the denominators of these ratios $\log_{2}{(x)} \neq 0$ and $1+\log_{4}{(x)} \neq 0$. Therefore, $x \neq 1$ or $\frac{1}{4}$.

    To solve this equation, we will convert $\log_{4}(x)$ and $\log_{8}(4x)$ to base $2$ logarithms to work with a common base.

    $$
    \dfrac{1 + \log_{4}(x)}{\log_{2}(x)} = \dfrac{\log_{8}(4x)}{1 + \log_{4}(x)}
    $$

    Using the change of base formula, we can express

    $$
    \log_{4}(x) = \dfrac{\log_{2}(x)}{\log_{2}(4)} = \dfrac{\log_{2}(x)}{2} = \dfrac{1}{2} \log_{2}(x)
    $$

    $$
    \log_{8}(4x) = \dfrac{\log_{2}(4x)}{\log_{2}(8)} = \dfrac{\log_{2}(4x)}{3} = \dfrac{\log_{2}(4) + \log_{2}(x)}{3} = \dfrac{2}{3} + \dfrac{1}{3}\log_{2}{(x)}
    $$

    So we must solve

    $$
    \begin{align*} \dfrac{1 + \frac{1}{2}\log_{2}(x)}{\log_{2}(x)} &= \dfrac{\frac{2}{3} + \frac{1}{3}\log_{2}(x)}{1+\frac{1}{2}\log_{2}(x)} \\ \dfrac{1 + \frac{1}{2}\log_{2}(x)}{\log_{2}(x)} &= \dfrac{\frac{2}{3} + \frac{1}{3}\log_{2}(x)}{1+\frac{1}{2}\log_{2}(x)} \end{align*}
    $$

    To simplify the look of the equation, let $a=\log_{2}(x)$ and solve for $a$.

    $$
    \dfrac{1+\frac{1}{2}a}{a} = \dfrac{\frac{2}{3} + \frac{1}{3}a}{1+\frac{1}{2}a}
    $$

    To simplify further, we will multiply both numerator and denominator on the left side of equation by $2$ to eliminate fractions in this expression. And on the right side, we will multiply numerator and denominator by $6$ to eliminate the fractions in this expression.

    $$
    \begin{align*} \dfrac{2\left(1+\frac{1}{2}a\right)}{2a} &= \dfrac{6\left(\frac{2}{3}+\frac{1}{3}a\right)}{6\left(1+\frac{1}{2}a\right)} \\ \dfrac{2+a}{2a} &= \dfrac{4+2a}{6+3a} \end{align*}
    $$

    We now solve a much simpler equation, which results in a quadratic equation that can be factored.

    $$
    \begin{align*} (2+a)(6+3a) &= 2a(4+2a) \\ 12 + 12a + 3a^2 &= 8a+4a^2 \\ a^2 - 4a - 12 &= 0 \\ (a-6)(a+2) &=0 \end{align*}
    $$

    So $a=6,-2$.

    Since $a = \log_{2}(x)$,

    $$
    \begin{align*} \log_{2}(x) & =6 \quad\quad \text{or} & \log_{2}(x) & =-2 \\ x & =2^6 & x & =2^{-2} \\ x & =64 & x & =\dfrac{1}{4} \end{align*}
    $$

    But only $x = 64$ satisfies the restriction $x \gt 0,$ $x \neq 1$, $\dfrac{1}{4}$.

    Therefore, the three terms, $\log_{2}(x)$, $1 + \log_{4}{(x)}$, and $\log_{8}(4x)$, form a geometric sequence when $x = 64$.

    $$
    \log_{2}{(64)}=6, \quad 1+\log_{4}{(64)}=1+3=4, \quad \text{and} \quad \log_{8}{(4 \cdot 64)} = \log_{8}{(256)}=\dfrac{8}{3}
    $$

    The three terms of the sequence are $6$, $4$, $\dfrac{8}{3}$, which have a common ratio of $\dfrac{2}{3}$.

    **Note:**\
    When $x=\dfrac{1}{4}$, the three terms of the sequence (i.e. $-2$, $0$, and $0$) have a common ratio of $0$.

    A geometric sequence cannot have a common ratio of $0$.

    Take a moment now to review the key properties of logarithms discussed in this module and summarized here.

### Summary

<!-- -->

-   The logarithmic function, $y = \log_{c}(x)$, is the inverse of the exponential function, $y = c^x$, where $c \gt 0,~c \neq 1$.

-   The statement $\log_{c}(m) = n$ is equivalent to the statement $m = c^n$.

-   The logarithm, $\log_{c}(x)$, is defined only when $c \gt 0$, $c \neq 1$ and $x \gt 0$.

-   A common logarithm is a logarithm base $10$. When the base is not provided, such as $\log (x)$, it is assumed to be a common logarithm.

-   The following statements hold true for logarithms with $c \gt 0$ and $c \neq 1$:

    <!-- -->

    -   $c^{\log_{c}(n)} = n$, $n \gt 0$
    -   $\log_{c}(c^n) = n$
    -   $\log_{c}(1)=0$
    -   $\log_{c}(m) = \log_{c}(n)$ if and only if $m = n$, $m$ and $n \gt 0$

-   For $c \gt 0$, $c \neq 1$, $x \gt 0$, $y \gt 0$,

    <!-- -->

    -   $\log_{c}(xy)= \log_{c}(x) + \log_{c}(y) \quad\quad$(Product Law)
    -   $\log_{c}{\left( \frac{x}{y} \right)}= \log_{c}(x) - \log_{c}(y)\quad\;$(Quotient Law)
    -   $\log_{c}(x^n) = n \log_{c}(x)\quad\quad\quad\quad\quad\;\,$(Power Law)

-   The formula for converting a logarithm from one base to another is $\log_{c}(x) = \frac{\log_{a}(x)}{\log_{a}(c)}$. This formula is often used to convert to base $10$.

All of the above properties and laws of logarithms can be used to simplify logarithmic expression and solve exponential and logarithmic equations.

## Exercises

1.  Evaluate each logarithm without using a calculator.

    <!-- -->

    a.  $\log (100000)$
    b.  $\log (0.001)$
    c.  $\log (1)$
    d.  $\log \left( \log_2 (1024) \right)$
    e.  $\log_2 \left(\log \left(\sqrt{10} \right) \right)$
    f.  $3^{\log_3(81)}$
    g.  $10^{\log (0.0001)}$
    h.  $6^{\log_6 (12)}$
    i.  $4^{\log_{16} \left(\frac{1}{4}\right)}$

2.  Identify the restrictions on $x$. Convert each equation to the equivalent exponential form and solve for $x$.

    <!-- -->

    a.  $\log_8 \left(\dfrac{1}{16\sqrt{2}}\right)= x$
    b.  $\log_3 (4x+6)=2$
    c.  $\log (3x-2)=1$
    d.  $\log_x (16) = -2$
    e.  $\log_x (64) = \frac{3}{2}$
    f.  $\log_x (6-x)=2$

3.  Using the law of logarithms, write each expression as a single logarithm in simplest form. State any restrictions on the variables.

    <!-- -->

    a.  $\log_2 (r) + \log_2 (s) - \log_2 (t)$
    b.  $3\log (a)-2\log (3b)$
    c.  $\dfrac{\log(x)}{\log(y)}$
    d.  $\dfrac{1}{2}\log_5(4x)-\log_5(x-3)$
    e.  $\dfrac{1}{4}\Big(\log (y-1) + \log(x+1)\Big)$
    f.  $3\log_3 a -\log_3 b-\dfrac{1}{2}\log_3 c$

4.  Simplify, then evaluate without using a calculator.

    <!-- -->

    a.  $\log_6 (18) + \log_6 (2)$
    b.  $\log_2 (56) - \log_2 (7)$
    c.  $\log (4) -4\log (2) - \log (25)$
    d.  $5^{2\log_5 (6)}$
    e.  $3\log_5 (10) - \log_5 (40)$
    f.  $\log_4 (24)- 2\log_4 (3) + \dfrac{1}{2}\log_4 (144)$
    g.  $\dfrac{\log_3 (216)}{\log_3 (6)}$
    h.  $9^{\log_3(12)-\log_3(3)}$
    i.  $3\log (200) - \dfrac{1}{2}\log (64)$

5.  Express each of the following in terms of $\log_2(a)$, $\log_2(b)$, and/or $\log_2(c)$, where $a,b,c \gt 0$.

    <!-- -->

    a.  $\log_2(8a)$
    b.  $\log_2(a^2b)$
    c.  $\log_2 \left(\dfrac{\sqrt{a}}{bc}\right)$
    d.  $\log_2(\frac{1}{2}ab)^5$
    e.  $\log_2 \left(\dfrac{a^2\sqrt{b}}{c^3}\right)$
    f.  $\log_2\left(\dfrac{2}{\sqrt[4]{8bc}}\right)$

6.  Determine the value of each to three decimal places of accuracy.

    <!-- -->

    a.  $\log (185)$
    b.  $\log_3 (65)$
    c.  $\log_8 (5)$
    d.  $2\log_{\frac{1}{4}} (24)$

7.  Using logarithms, solve for $x$ to three decimal places of accuracy.

    <!-- -->

    a.  $10^x=50$
    b.  $3^x=35$
    c.  $(0.5)^{2x}=10$
    d.  $2^{x-3}=18.5$

8.  <!-- -->

    a.  Show that $\log_c (a) = \dfrac{1}{\log_a (c)}$, where $a, c \gt 0$.
    b.  Show that $\log_a (b)\log_b(c)=\log_a (c)$, where $a, b, c \gt 0$.

9.  <!-- -->

    a.  The graph of $f(x)=\log_2 \left(4x^3\right)$ can be obtained by transforming the graph of $f(x)=\log_2 (x)$. Using the laws of logarithms, express $f(x)=\log_2 \left(4x^3\right)$ in terms of $\log_2 (x)$ and sketch its graph. Using graphing technology and the original version of the equation of the function, graph $f(x)=\log_2 \left(4x^3\right)$. What do you notice?
    b.  Using graphing technology, graph $g(x)=\log_2 \left(x^2\right)$ and $h(x)=2\log_2 (x)$. What do you notice?
    c.  Can you explain why the laws of logarithms worked appropriately in part a) but not in part b)?

10. Given $f(x)=\dfrac{2^{\frac{1}{x}+1}}{1+2^{\frac{1}{x}+1}}$ and $g(x)=\log_2\left(\dfrac{f(x)}{1-f(x)}\right)$, show that $xg(x)-g\left(\dfrac{1}{x}\right)=0$ for all $x\neq0, x \in\mathbb{R}$.

??? success "Answers"

    1.  <!-- -->

        a.  $5$
        b.  $-3$
        c.  $0$
        d.  $1$
        e.  $-1$
        f.  $81$
        g.  $0.0001$
        h.  $12$
        i.  $\frac{1}{2}$

    2.  <!-- -->

        a.  no restrictions on $x$, $x=-\frac{3}{2}$
        b.  $x \gt -\frac{3}{2}, x=\frac{3}{4}$
        c.  $x \gt \frac{2}{3}, x=4$
        d.  $x \gt 0, x=\frac{1}{4}$
        e.  $x \gt 0, x=16$
        f.  $0\lt x \lt 6, x=2$

    3.  <!-- -->

        a.  $\log_2 \left(\dfrac{rs}{t}\right), \ r,s,t \gt 0$
        b.  $\log \left(\dfrac{a^3}{9b^2}\right), \ a,b \gt0$
        c.  $\log_y (x),\ x,y \gt 0$
        d.  $\log_5\left(\dfrac{2\sqrt{x}}{x-3}\right), \ x \gt 3$
        e.  $\log\left(\sqrt[4]{(y-1)(x+1)}\right), \ x \gt -1, y \gt 1$
        f.  $\log_3\left(\dfrac{a^3}{b\sqrt{c}}\right), \ a,b,c \gt 0$

    4.  <!-- -->

        a.  $2$
        b.  $3$
        c.  $-2$
        d.  $36$
        e.  $2$
        f.  $\frac{5}{2}$
        g.  $3$
        h.  $16$
        i.  $6$

    5.  <!-- -->

        a.  $3 + \log_2 (a)$
        b.  $2\log_2 (a) + \log_2 (b)$
        c.  $\frac{1}{2}\log_2 (a) - \log_2 (b) -log_2 (c)$
        d.  $-5+5\log_2 (a) + 5\log_2 (b)$
        e.  $2\log_2 (a) +\frac{1}{2} \log_2 (b) - 3\log_2 (c)$
        f.  $\frac{1}{4}\left(1-\log_2(b)-\log_2(c)\right)$

    6.  <!-- -->

        a.  $2.267$
        b.  $3.800$
        c.  $0.774$
        d.  $-4.585$

    7.  <!-- -->

        a.  $x \approx 1.700$
        b.  $x \approx 3.236$
        c.  $x \approx -1.661$
        d.  $x \approx 7.209$

    8.  <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.

    9.  <!-- -->

        a.  $f(x)=\log_2 \left(4x^3\right)=\log_2 (4)+ 3\log_2 (x)=2+3\log_2 (x)$ ![The graph of log2(8x^3), an increasing function with vertical asymptote at x=0](../../../assets/cemc/advanced-functions-and-pre-calculus/8507d797-answer9a.png)\
            The graph of $f(x)=\log_2 \left(4x^3\right)$ and the graph of $f(x)=2+3\log_2 (x)$ are identical.

        b.  The graph of $g(x)=\log_2 \left(x^2\right)$ is not the same as the graph of $h(x)=2\log_2 (x)$. The graph of $g(x)=\log_2 \left(x^2\right)$ is composed of two branches defined by $h(x)=2\log_2 (x)$ and $h(x)=2\log_2 (-x)$.

            ![The graph of g(x)=log2(x^2) a function decreasing until a vertical asymptote at x=0 then increasing](../../../assets/cemc/advanced-functions-and-pre-calculus/dffc7135-answer9b1.png)

            ![The graph of h(x)=2log2(x), an increasing function with vertical asymptote at x=0, x-intercept at 1](../../../assets/cemc/advanced-functions-and-pre-calculus/5ca861fe-answer9b2.png)

        c.  The laws of logarithms, in particular the power law $\log_c \left(x^n\right)=n\log_c (x)$, can only be applied when the base of the argument is positive in value ($x \gt 0$).

            The domain of the function $f(x)=\log_2 \left(4x^3\right)$ is $\{x \mid x \gt 0, x\in\mathbb{R}\}$. Applying the laws of logarithms within the domain of the function provides us with an equivalent equation for the function, $f(x)=2+3\log_2 (x)$.

            The domain of $g(x)=\log_2 \left(x^2\right)$ is $\{x \mid x\neq0, x\in\mathbb{R}\}$. The power law cannot be applied to this equation within the domain of $g(x)$. Thus $g(x)=\log_2 \left(x^2\right)$ and $h(x)=2\log_2 (x)$ are not equivalent forms of the same function.

            Note: An equivalent equation for the graph of $g(x)$ would be $g(x)=2\log_2 \lvert x\rvert$.

    10. Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  There are no restrictions on $x$.

            Converting $\log_8 \left(\frac{1}{16\sqrt{2}}\right)= x$ to exponential form we have

            $$
            \begin{align*} 8^x &= \frac{1}{16\sqrt{2}} \\ \left(2^3\right)^x &= 2^{-4}\left(2^{-\frac{1}{2}}\right) \end{align*}
            $$

            So, $3x=-\frac{9}{2}$, therefore $x=-\frac{3}{2}$.

        b.  Restrictions: $4x+6 \gt 0$, so $x \gt -\frac{3}{2}$.

            Converting $\log_3 (4x+6)=2$ to exponential form we have

            $$
            \begin{align*} 3^2 &= 4x+6 \\ 4x &= 9-6 \end{align*}
            $$

            Therefore, $x=\frac{3}{4}$.

        c.  Restrictions: $3x-2 \gt 0$ so $x \gt \frac{2}{3}$.

            Converting $\log (3x-2)=1$ to exponential form, we have

            $$
            \begin{align*} 10^1 &= 3x-2 \\ 3x &= 12 \end{align*}
            $$

            Therefore, $x=4$.

        d.  Restrictions: $x \gt 0$

            Converting $\log_x (16) = -2$ to exponential form, we have

            $$
            \begin{align*} x^{-2} &= 16 \\ \left(x^{-2}\right)^{-\frac{1}{2}} &= \pm 16^{-\frac{1}{2}} \\ x &= \pm \frac{1}{\sqrt{16}} \end{align*}
            $$

            However $x \gt 0$, therefore $x=\frac{1}{4}$.

        e.  Restrictions: $x \gt 0$

            Converting $\log_x (64) = \frac{3}{2}$ to exponential form, we have

            $$
            \begin{align*} x^{\frac{3}{2}} &= 64 \\ \left(x^{\frac{3}{2}}\right)^{\frac{2}{3}} &= 64^{\frac{2}{3}} \\ x &= \sqrt[3]{64}^2 \end{align*}
            $$

            Therefore, $x=16$.

        f.  Restrictions: $x \gt 0$ and $6-x \gt 0$, so $0\lt x \lt 6$.

            Converting $\log_x (6-x)=2$ to exponential form, we have

            $$
            \begin{align*} x^2 &= 6-x \\ x^2+x-6 &= 0 \\ (x+3)(x-2) &= 0 \\ x &= -3, 2 \end{align*}
            $$

            However $0 \lt x \lt 6$, therefore $x=2$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \log_6 (18) + \log_6 (2) &= \log_6 (18\times2) \\ &= \log_6 (32) \\ &= 2 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \log_2 (56) - \log_2 (7) &= \log_2 \left(\frac{56}{7}\right) \\ &= \log_2(8) \\ &= 3 \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \log (4) -4\log (2) - \log (25) &= \log (4) -\log (2^4) - \log (25) \\ &= \log\left(\frac{4}{16\times 25}\right) \\ &= \log\left(\frac{1}{100}\right) \\ &= -2 \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} 5^{2\log_5 (6)} &= 5^{\log_5 \left(6^2\right)} \\ &= 36 \end{align*}
            $$

        e.  &nbsp;

            $$
            \begin{align*} 3\log_5 (10) - \log_5 (40) &= \log_5 \left(10^3\right) - \log_5 (40) \\ &= \log_5 \left(\frac{1000}{40}\right) \\ &= \log_5 (25) \\ &= 2 \end{align*}
            $$

        f.  &nbsp;

            $$
            \begin{align*} \log_4 (24)- 2\log_4 (3) + \frac{1}{2}\log_4 (144) &= \log_4 (24) - \log_4 \left(3^2\right) + \log_4 \left(144^{\frac{1}{2}}\right) \\ &= \log_4 \left(\frac{24\times12}{9}\right) \\ &= \log_4 (32) \\ &= \frac{5}{2} \end{align*}
            $$

        g.  &nbsp;

            $$
            \begin{align*} \frac{\log_3 (216)}{\log_3 (6)} &= \log_6(216) \\ &= 3 \end{align*}
            $$

        h.  &nbsp;

            $$
            \begin{align*} 9^{\log_3(12)-\log_3(3)} &= \left(3^2\right)^{\log_3\left(\frac{12}{3}\right)} \\ &= 3^{2\log_3\left(4\right)} \\ &= 3^{\log_3\left(4^2\right)} \\ &= 3^{\log_3\left(16\right)} \\ &= 16 \end{align*}
            $$

        i.  &nbsp;

            $$
            \begin{align*} 3\log (200) - \frac{1}{2}\log (64) &= \log \left(200^3\right) - \log \left(64^\frac{1}{2}\right) \\ &= \log \left(8000000\right) - \log \left(8\right) \\ &= \log \left(\frac{8000000}{8}\right) \\ &= \log (1000000) \\ &= 6 \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  Using a scientific calculator with a common (base 10) log function, we have:

        <!-- -->

        a.  $\log (185) \approx 2.26717$. Therefore, $\log (185)$ is approximately $2.267$ to three decimal places of accuracy.
        b.  $\log_3 (65)=\frac{\log(65)}{\log(3)}\approx 3.79969$. Therefore, $\log_3 (65)$ is approximately $3.800$ to three decimal places of accuracy.
        c.  $\log_8 (5)=\frac{\log(5)}{\log(8)}\approx 0.77398$. Therefore, $\log_8 (5)$ is approximately $0.774$ to three decimal places of accuracy.
        d.  $2\log_{\frac{1}{4}} (24)= \frac{2\log(24)}{\log\left(\frac{1}{4}\right)} \approx -4.58496$. Therefore, $2\log_{\frac{1}{4}} (24)$ is approximately $-4.585$ to three decimal places of accuracy.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Using the change of base formula,

            $$
            \begin{align*} \frac{1}{\log_a (c)} &= \dfrac{1}{\frac{\log_n (c)}{\log_n (a)}} \\ &= \frac{\log_n (a)}{\log_n (c)} \\ &= \log_c (a) \end{align*}
            $$

            as required.

            **Alternate Approach:**

            Let $\log_c (a) = m$. Expressing this in exponential form we have $c^m=a$ so $c=a^{\frac{1}{m}}$. Now,

            $$
            \begin{align*} \frac{1}{\log_a (c)} &= \frac{1}{\log_a (a^\frac{1}{m})} \\ &= \frac{1}{1/m} \\ &= m \\ &= \log_c (a) \end{align*}
            $$

            as required.

        b.  Let $\log_a (b) = m$ and $\log_b (c) = n$.

            Expressing these in exponential form we have $a^m=b$ and $b^n=c$.

            So $c=b^n=\left(a^m\right)^n=a^{mn}$

            Now,

            $$
            \begin{align*} \log_a (c) &= \log_a (a^{mn}) \\ &= mn \\ &= \log_a (b) \log_b(c) \end{align*}
            $$

            as required.

            **Alternate Approach:**

            Using the change of base formula,

            $$
            \begin{align*} \log_a (b)\log_b(c) &= \left(\frac{\log_n (b)}{\log_n (a)}\right) \left(\frac{\log_n (c)}{\log_n (b)}\right) \\ &= \frac{\log_n (c)}{\log_n (a)} \\ &= \log_a (c) \end{align*}
            $$

            as required.

    9.  There is no solution provided for this question.

    10. Find $g(x)$.

        $$
        \begin{align*} g(x) &= \log_2\left(\dfrac{f(x)}{1-f(x)}\right)\\ &= \log_2 f(x)-\log_2 \left(1-f(x)\right)\\ &= \log_2 \left(\dfrac{2^{\frac{1}{x}+1}}{1+2^{\frac{1}{x}+1}}\right)-\log_2 \left(1-\dfrac{2^{\frac{1}{x}+1}}{1+2^{\frac{1}{x}+1}}\right)\\ &= \log_2 \left(2^{\frac{1}{x}+1}\right)-\log_2 \left(1+2^{\frac{1}{x}+1}\right)-\log_2 \left(\dfrac{1+2^{\frac{1}{x}+1}-2^{\frac{1}{x}+1}}{1+2^{\frac{1}{x}+1}}\right)\\ &= \frac{1}{x}+1-\log_2 \left(1+2^{\frac{1}{x}+1}\right)-\log_2 \left(\dfrac{1}{1+2^{\frac{1}{x}+1}}\right)\\ &= \frac{1}{x}+1-\log_2 \left(1+2^{\frac{1}{x}+1}\right)-\left(\log_2 (1)-\log_2 \left(1+2^{\frac{1}{x}+1}\right)\right)\\ &= \frac{1}{x}+1-\log_2 (1)\\ &= \frac{1}{x}+1 \end{align*}
        $$

        Now,

        $$
        \begin{align*} xg(x)-g\left(\frac{1}{x}\right) &= x\left(\frac{1}{x}+1\right)-\left(\dfrac{1}{\frac{1}{x}}+1\right)\\ &= 1+x-\left(x+1\right)\\ &= 0 \end{align*}
        $$

        as required.
