---
title: "Lesson 8: Exponent Laws All Together"
source: "https://courseware.cemc.uwaterloo.ca/41/132/assignments/1072"
course: "Number Sense and Algebraic Expressions"
---

# Lesson 8: Exponent Laws All Together

## Let's Start Thinking

### Exponent Rules

In this lesson, we are going to put together all of the exponent rules that we have looked at so far.

We will simplify expressions using the

<!-- -->

-   product rule,
-   quotient rule,
-   power of a power rule,
-   integer exponents, and
-   rational exponents.

**Why is this important?**\
As you move into later mathematics courses, it becomes essential to have exponential expressions simplified for advanced operations.

All of these rules are the tools that we will use to simplify. So we will need to be able to use them in conjunction with one another.

!!! abstract "Lesson goals"

    <!-- -->

    -   Simplify algebraic expressions.
    -   Evaluate numerical expressions.

### Try This

!!! info ""

    Simplify $\sqrt[4]{\dfrac{(10x^3)^4}{(10x^6)^{-1}}}$.

What exponent rules are involved in the simplification of this question? In what order would you use these rules?

## Primary Exponent Rules (Product, Quotient, and Power of a Power)

In this section, we will look at simplifying algebraic expressions using the product, quotient, and power exponent rules.

### Power, Quotient, and Power Exponent Rules

For any real numbers $a$, $b$, $c$, $x$, and $y$, where $x\neq0$, $y\ne0$:

<!-- -->

1.  Product Rule for Exponents\
    $(x^a)(x^b)=x^{a+b}$
2.  Quotient Rule for Exponents\
    $\dfrac{x^a}{x^b}=x^{a-b}$
3.  Power of a Power Rule for Exponents\
    $(x^a)^b=x^{ab}$
4.  Power of a Product Rule For Exponents\
    $(x^ay^b)^c=x^{ac}y^{bc}$
5.  Power of a Quotient Rule for Exponents\
    $\left (\dfrac{x^a}{y^b}\right)^c=\dfrac{x^{ac}}{y^{bc}}$

### Example 1

!!! info ""

    Simplify $(6x^2y^3)(2x^5y)$.

??? success "Solution"

    !!! info ""

        Remember to follow the order of operations (BEDMAS).

    All powers with the same base have been simplified within each bracket. Powers each have a single base, so we move onto the multiplication between the brackets. Multiply the coefficients, and use the product rule for exponents where there are like bases.

    $\begin{aligned} \left(6 x^{2} y^{3}\right)\left(2 x^{5} y\right) &=(6 \times 2)\left(x^{2} x^{5}\right)\left(y^{3} y^{1}\right) \\ &=(6 \times 2) x^{2+5} y^{3+1} \\ &=12 x^{7} y^{4} \end{aligned}$

### Example 2

!!! info ""

    Simplify $\dfrac{27a^5b^7}{81a^4b^2}$.

??? success "Solution"

    There are no brackets in this example, but the fraction line means to divide the entire numerator by the entire denominator.

    Begin by ensuring that both the numerator and denominator are completely simplified. Then we'll deal with the division. Since all powers with the same base have been simplified in both numerator and denominator, and each exponent has its own base, then we can begin to divide.

    Divide the coefficients and reduce the fraction. Use the quotient rule for exponents where there is a common base.

    $\begin{aligned} \frac{27 a^{5} b^{7}}{81 a^{4} b^{2}} &=\frac{27}{81} a^{5-4} b^{7-2} \\ \frac{27 a^{5}b^{7}}{81 a^{4} b^{2}} &=\frac{1}{3} a^{1} b^{5} \\ \frac{27 a^{5} b^{7}}{81 a^{4} b^{2}} &=\frac{a b^{5}}{3} \end{aligned}$

    Remember that $a^1$ is the same as $a$. The $1$ does not need to be written.

### Example 3

!!! info ""

    Simplify $\dfrac{(x^2y)^5}{(y^2x^3)^2}$ first, then evaluate for $x=-2$ and $y=3$.

??? success "Solution"

    This question asks us to simplify, then evaluate. This means to write the expression as a single power for each of the bases $x$ and $y$ and then substitute values of $x$ and $y$.

    The exponent of $5$ in the numerator applies to everything in the bracket to its left. And the exponent of $2$ in the denominator applies to everything in the bracket to its left.

    Simplify by using the power of a product rule first.

    $\begin{aligned} \dfrac{\left(x^{2} y\right)^{5}}{\left(y^{2} x^{3}\right)^{2}} &=\dfrac{x^{(2)(5)} y^{(1)(5)}}{y^{(2)(2)} x^{(3)(2)}} \\ &=\dfrac{x^{10} y^{5}}{y^{4} x^{6}} \\ \end{aligned}$

    Once the numerator and denominator have been completely simplified, use the quotient rule for exponents.

    $\begin{aligned} \dfrac{x^{10} y^{5}}{y^{4} x^{6}}&=x^{10-6} y^{5-4} \\ &=x^{4} y^{1} \\ &=x^{4} y \\ \end{aligned}$

    Now that this simplify part of the instructions have been completed, substitute in for $x$ and $y$, and evaluate.

    $\begin{aligned} x^{4} y&=(-2)^{4}(3) \\ &=(16)(3) \\ &=48 \end{aligned}$

### Example 4

!!! info ""

    Simplify $(2m^2p^4m)^3$.

??? success "Solution"

    There are powers with the same base $m$ inside of the brackets which need to be simplified first.

    $$
    \begin{align*} (2m^2p^4m)^3&=(2m^{2+1}p^4)^3 && \text{product rule}\\ &=(2m^3p^4)^3\\ &=2^{(1)(3)}m^{(3)(3)}p^{(4)(3)} && \text{power of a product rule}\\ &=2^3m^9p^{12} \\ &=8m^9p^{12} && \text{evaluate the constant term} \end{align*}
    $$

### Example 5

!!! info ""

    Simplify $\dfrac{(5a^2b^3)(2a^3b^2)}{(4ab)^2}$.

??? success "Solution"

    Begin by simplifying powers with the same base in the numerator and applying the exponent to the term inside the brackets in the denominator.

    $$
    \begin{align*} \frac{(5a^2b^3)(2a^3b^2)}{(4ab)^2}&=\frac{(5\times 2)a^{2+3}b^{3+2}}{4^{(1)(2)}a^{(1)(2)}b^{(1)(2)}}\\ &=\frac{10a^5b^5}{4^2a^2b^2}\\ &=\frac{10a^5b^5}{16a^2b^2}\\ &=\frac{10}{16}a^{5-2}b^{5-2} && \text{divide coefficients and use quotient rule}\\ &=\frac{5}{8}a^3b^3&& \text{reduce fraction}\\ &=\frac{5a^3b^3}{8} \end{align*}
    $$

### Check Your Understanding 1

#### Question — Version 1

Simplify $\left(5 x^{2} y^{3}\right)^{2}(x y)$ completely.

#### Answer — Version 1

$25x^{5} y^{7}$

#### Feedback — Version 1

$\begin{aligned} \left(5 x^{2} y^{3}\right)^{2}(x y) &=\left(5^{2} x^{(2)(2)} y^{(3)(2)}\right)(x y) \\ &=\left(25 x^{4} y^{6}\right)(x y) \\ &=25 x^{4+1} y^{6+1} \\ &=25 x^{5} y^{7} \end{aligned}$

#### Question — Version 2

Simplify $\left(6 m^{3} p^{3}\right)\left(-2 m^{5} p\right)$ completely.

#### Answer — Version 2

$-12 m^{8} p^{4}$

#### Feedback — Version 2

$\begin{aligned} \left(6 m^{3} p^{3}\right)\left(-2 m^{5} p\right) &=6(-2) m^{3+5} p^{3+1} \\ &=-12 m^{8} p^{4} \end{aligned}$

#### Question — Version 3

Simplify $\dfrac{35 a^{5} b^{9}}{40 a^{2} b^{6}}$ completely.

#### Answer — Version 3

$\dfrac{7}{8} a^{3} b^{3}$

#### Feedback — Version 3

$\begin{aligned} \frac{35 a^{5} b^{9}}{40 a^{2} b^{6}} &=\frac{35}{40} a^{5-2} b^{9-6} \\ &=\frac{7}{8} a^{3} b^{3} \end{aligned}$

#### Question — Version 4

Simplify $\dfrac{\left(2 c d^{2}\right)^{3}}{\left(2 c d^{3}\right)(4 d)}$ completely.

#### Answer — Version 4

$c^{2} d^{2}$

#### Feedback — Version 4

$\begin{aligned} \frac{\left(2 c d^{2}\right)^{3}}{\left(2 c d^{3}\right)(4 d)} &=\frac{2^{3} c^{3} d^{(2)(3)}}{2(4) c d^{3+1}} \\ &=\frac{8 c^{3} d^{6}}{8 c d^{4}} \\ &=\frac{8}{8} c^{3-1} d^{6-4} \\ &=c^{2} d^{2} \end{aligned}$

#### Question — Version 5

Simplify $\left(\left(2 x^{5}\right)\left(-3 x^{2}\right)\right)^{3}$ completely.

#### Answer — Version 5

$-216 x^{21}$

#### Feedback — Version 5

$\begin{aligned} \left(\left(2 x^{5}\right)\left(-3 x^{2}\right)\right)^{3} &=\left(2(-3) x^{5+2}\right)^{3} \\ &=\left(-6 x^{7}\right)^{3} \\ &=(-6)^{3} x^{(7)(3)} \\ &=-216 x^{21} \end{aligned}$

## Including Integer Bases and Exponents

In this section, we will look at simplifying algebraic expressions using the first five exponent rules (product, quotient, and power rules) and integer bases and exponents. We will now look at two additional rules: the zero exponent and negative exponent rules.

For any real numbers $a$, $b$, $c$, $x$ and $y$, where $x\neq0$, $y\ne0$:

<!-- -->

1.  Product Rule for Exponents\
    $(x^a)(x^b)=x^{a+b}$
2.  Quotient Rule for Exponents\
    $\dfrac{x^a}{x^b}=x^{a-b}$
3.  Power of a Power Rule for Exponents\
    $(x^a)^b=x^{ab}$
4.  Power of a Product Rule for Exponents\
    $(x^ay^b)^c=x^{ac}y^{bc}$
5.  Power of a Quotient Rule for Exponents\
    $\left (\dfrac{x^a}{y^b}\right)^c=\dfrac{x^{ac}}{y^{bc}}$
6.  **Zero Exponent**\
    $x^0=1$
7.  **Negative Exponents**\
    $x^{-a}=\dfrac{1}{x^a}$

### Example 6

!!! info ""

    Simplify $(a^3)^{-4}$. Express your answer with positive exponents.

??? success "Solution"

    Begin by looking inside of the brackets. There are no powers with the same base to be simplified.

    Write as a single base using the power of a power rule for exponents.

    $\begin{aligned} \left(a^{3}\right)^{-4} &=a^{(3)(-4)} \\ &=a^{-12} \\ \end{aligned}$

    The exponent of $-12$ has a base of $a$. The question stated to write the answer with positive exponents. To do this, $a^{12}$ must appear in the denominator.

    $a^{-12}=\dfrac{1}{a^{12}}$

### Example 7

!!! info ""

    Simplify $\left(-\dfrac{2}{5}\right)^{-3}$. Express your answer with positive exponents.

??? success "Solution"

    The exponent $-3$ has a base of $-\dfrac{2}{5}$. Rewrite this using the reciprocal of the base with a positive exponent.

    $\left(-\dfrac{2}{5}\right)^{-3}=\left(-\dfrac{5}{2}\right)^{3}$

    Write the negative sign with either the $2$ or the $5$.

    When given the choice, it is often easier to write the negative sign in the numerator.

    $\left(-\dfrac{5}{2}\right)^{3}=\left(\dfrac{-5}{2}\right)^{3}$

    The exponent of $3$ outside of the brackets applies to everything inside. So both $-5$ and $2$ will be raised to the exponent $3$.

    $\left(\dfrac{-5}{2}\right)^{3}=\dfrac{(-5)^{3}}{2^{3}}$

    Evaluate the numerator and denominator. Remember that the negative sign can show up in the numerator, or the denominator, or out in front of the fraction, as you can see here.

    **$\dfrac{(-5)^{3}}{2^{3}}=\dfrac{-125}{8}$**

    In summary,

    $\begin{aligned} \left(-\frac{2}{5}\right)^{-3} &=\left(-\frac{5}{2}\right)^{3} \\ &=\left(\frac{-5}{2}\right)^{3} \\ &=\frac{(-5)^{3}}{2^{3}} \\ &=\frac{-125}{8} \end{aligned}$

### Example 8

Simplify $\left(\dfrac{(m^2)(m^{-5})}{m^3} \right)^4$. Express your answer with positive exponents.

??? success "Solution"

    **Approach 1**

    In the first approach, begin by looking inside of the brackets. There are powers with the same base to be simplified as each exponent inside has a base of $m$. You could simplify the numerator first and then subtract exponents to write this as a single power.

    $\begin{aligned} \left(\frac{\left(m^{2}\right)\left(m^{-5}\right)}{m^{3}}\right)^{4} &=\left(\frac{\left(m^{2+(-5)}\right)}{m^{3}}\right)^{4} \\ &=\left(\frac{m^{-3}}{m^{3}}\right)^{4} \\ &=\left(m^{-3-3}\right)^{4} \\ &=\left(m^{-6}\right)^{4} \end{aligned}$

    Once $m$ has been written with a single exponent inside of the brackets, multiply $-6$ by $4$ to result in $m$ to the exponent $-24$.

    $\left(m^{-6}\right)^{4}=m^{-24}$

    The question stated to express your answer with positive exponents, so the exponent becomes positive, the base stays the same, and both move to the denominator.

    $m^{-24}=\dfrac{1}{m^{24}}$

    **Approach 2**

    A second approach could be to write as a single base all at once. Add and subtract in one step, then multiply by $4$ and write with a positive exponent.

    $\begin{aligned} \left(\frac{\left(m^{2}\right)\left(m^{-5}\right)}{m^{3}}\right)^{4} &=\left(m^{2+(-5)-3}\right)^{4}\\ &=\left(m^{-6}\right)^{4} \\ &=m^{(-6)(4)} \\ &=m^{-24} \\ &=\frac{1}{m^{24}} \end{aligned}$

### Example 9

!!! info ""

    Simplify $\left(-\dfrac{1}{3}\right)^0$.

??? success "Solution"

    The exponent is $0$. Any base raised to the exponent $0$ is equal to $1$.

    $$
    \left(-\dfrac{1}{3}\right)^0=1
    $$

### Example 10

!!! info ""

    Simplify $\left(\dfrac{w^2}{y^4}\right)^{-5}$. Express your answer with positive exponents.

??? success "Solution"

    Rewrite using the reciprocal of the base with a positive exponent.

    $$
    \begin{align*} \left (\frac{w^2}{y^4} \right)^{-5}&=\left (\frac{y^4}{w^2} \right)^{5}\\ &=\frac{y^{(4)(5)}}{w^{(2)(5)}} &&\text{power of a quotient rule}\\ &=\frac{y^{20}}{w^{10}}\\ \end{align*}
    $$

### Example 11

!!! info ""

    Simplify $\left(\dfrac{a^2}{b^3} \right) \left(\dfrac{b}{a}\right)^5$, then evaluate for $a=2$ and $b=-1$.

??? success "Solution"

    We need to use exponent rules to write as a single base of $a$ and $b$.

    $\left(\dfrac{a^2}{b^3} \right) \left(\dfrac{b}{a}\right)^5$

    $=\left(\dfrac{a^2}{b^3} \right) \left(\dfrac{b^5}{a^5}\right)$

    apply the exponent of $5$ to numerator and denominator

    $=\dfrac{a^2b^5}{b^3a^5}$

    multiply the fractions

    $=a^{2-5}b^{5-3}$

    simplify powers with the same base

    $=a^{-3}b^2$

    use quotient rule for exponents

    $=\dfrac{1}{a^3}b^2$

    write with positive exponents

    $=\dfrac{b^2}{a^3}$

    $=\dfrac{(-1)^2}{(2)^3}$

    substitute $a=2$ and $b=-1$

    $=\dfrac{1}{8}$

    evaluate

## Including Rational Exponents

In this section, we will look at simplifying algebraic expressions using earlier exponent rules and the rule for rational exponents.

For any real numbers $a$, $b$, $c$, $x$, and $y$, where $x\neq0$, $y\ne0$, and integer $n$:

<!-- -->

1.  Product Rule for Exponents\
    $(x^a)(x^b)=x^{a+b}$
2.  Quotient Rule for Exponents\
    $\dfrac{x^a}{x^b}=x^{a-b}$
3.  Power of a Power Rule for Exponents\
    $(x^a)^b=x^{ab}$
4.  Power of a Product Rule for Exponents\
    $(x^ay^b)^c=x^{ac}y^{bc}$
5.  Power of a Quotient Rule for Exponents\
    $\left (\dfrac{x^a}{y^b}\right)^c=\dfrac{x^{ac}}{y^{bc}}$
6.  Zero Exponent\
    $x^0=1$
7.  Negative Exponents\
    $x^{-a}=\dfrac{1}{x^a}$
8.  Rational Exponents\
    $x^{\frac{a}{n}}=\sqrt[n]{x^a}$, for $n\gt 1$

### Example 12

!!! info ""

    Simplify $\left((5^4)(2^2)\right)^{\frac{1}{2}}$.

??? success "Solution"

    Usually we start by simplifying powers with the same base inside of the brackets. In this example, there are none to simplify. This means we can apply the exponent of $\dfrac{1}{2}$ to both the $5^4$ and $2^2$. Use the power of a product rule for exponents and BEDMAS to simplify.

    $\left(\left(5^{4}\right)\left(2^{2}\right)\right)^{\frac{1}{2}} =5^{(4)\left(\frac{1}{2}\right)} 2^{(2)\left(\frac{1}{2}\right)}$

    Remember to apply the exponent before multiplying.

    $\begin{aligned} 5^{(4)\left(\frac{1}{2}\right)} 2^{(2)\left(\frac{1}{2}\right)} &=5^{2} \times 2^{1} \\ &=25 \times 2 \\ &=50 \end{aligned}$

### Example 13

!!! info ""

    Simplify $\left( \left(y^{\frac{3}{5}}\right)\left(y^{\frac{-1}{2}} \right) \right)^4$. Express your answer with positive exponents.

??? success "Solution"

    !!! info ""

        **Strategy to Solve**

        **Step 1**: Apply product rule.

        **Step 2**: Find a common denominator for the fractions.

        $$
        \begin{align*} \frac{3}{5}+\frac{-1}{2}&= \frac{6}{10}+\frac{-5}{10}\\ &=\frac{6+(-5)}{10}\\ &=\frac{1}{10} \end{align*}
        $$

        **Step 3**: Apply power of a power rule.

    Simplify powers with the same base inside of the brackets using the product rule for exponents.

    $\begin{aligned} \left(\left(y^{\frac{3}{5}}\right)\left(y^{\frac{-1}{2}}\right)\right)^{4} &=\left(y^{\frac{3}{5}+\frac{-1}{2}}\right)^{4} \end{aligned}$

    Find a common denominator for the fractions.

    $\left(y^{\frac{3}{5}+\frac{-1}{2}}\right)^{4} =\left(y^{\frac{1}{10}}\right)^{4}$

    Finally, apply the exponent of $4$ using the power of a power rule. Remember to reduce fractions where possible.

    $\begin{aligned} \left(y^{\frac{1}{10}}\right)^{4}&=y^{\left(\frac{1}{10}\right)(4)} \\ &=y^{\frac{4}{10}} \\ &=y^{\frac{2}{5}} \end{aligned}$

### Example 14

!!! info ""

    Simplify $\dfrac{\left(x^{\frac{1}{6}}\right)\left(x^\frac{2}{3}\right)}{x^{\frac{1}{2}}}$. Express your answer with positive exponents.

This example could be simplified in a few different ways. Let's take a look at two solutions.

#### Solution 1

!!! info ""

    **Strategy to Solve**

    **Step 1**: Apply product rule for exponents.

    **Step 2**: Find a common denominator.

    **Step 3**: Find a common denominator and reduce.

Apply product rule for exponents in the numerator. Remember to find a common denominator when adding fractions.

$\dfrac{\left(x^{\frac{1}{6}}\right)\left(x^{\frac{2}{3}}\right)}{x^{\frac{1}{2}}} =\dfrac{x^{\left(\frac{1}{6}+\frac{2}{3}\right)}}{x^{\frac{1}{2}}}$

Next, use the quotient rule for exponents and subtract $\dfrac{1}{2}$ from $\dfrac{5}{6}$.

$\dfrac{x^{\left(\frac{1}{6}+\frac{2}{3}\right)}}{x^{\frac{1}{2}}} =\dfrac{x^{\frac{5}{6}}}{x^{\frac{1}{2}}}$

Find a common denominator and reduce.

$\begin{aligned} \frac{x^{\frac{5}{6}}}{x^{\frac{1}{2}}}&=x^{\frac{5}{6}-\frac{1}{2}} \\ &=x^{\frac{1}{3}} \end{aligned}$

#### Solution 2

Solution 2 is a little more efficient and shows both the product and quotient rule for exponents being applied in the first step.

!!! info ""

    **Strategy to Solve**

    **Step 1**: Apply product and quotient rule. Add the exponents from the numerator, and subtract the exponent from the denominator.

    **Step 2**: Find a common denominator and reduce.

$\begin{aligned} \frac{\left(x^{\frac{1}{6}}\right)\left(x^{\frac{2}{3}}\right)}{x^{\frac{1}{2}}} &=x^{\left(\frac{1}{6}+\frac{2}{3}-\frac{1}{2}\right)} \\ &=x^{\frac{1}{3}} \end{aligned}$

### Example 15

!!! info ""

    Simplify $\dfrac{(c^2) (\sqrt[4]{c})}{\sqrt{c^3}}$. Express your answer with positive exponents.

??? success "Solution"

    Begin by rewriting the question with rational exponents rather than radical signs. Then apply exponent rules.

    **Approach 1**

    $$
    \begin{align*} \frac{(c^2) (\sqrt[4]{c})}{\sqrt{c^3}} &=\frac{(c^2) \left(c^{\frac{1}{4}}\right)}{c^{\frac{3}{2}}}\\ &=\frac{c^{2+\frac{1}{4}}}{c^{\frac{3}{2}}} && \text{product rule}\\ &=\frac{c^{\frac{9}{4}}}{c^{\frac{3}{2}}} \\ &=c^{\frac{9}{4}-\frac{3}{2}}&& \text{quotient rule}\\ &=c^{\frac{3}{4}} \end{align*}
    $$

    **Approach 2**

    $$
    \begin{align*} \frac{(c^2) (\sqrt[4]{c})}{\sqrt{c^3}} &=\frac{(c^2) (c^{\frac{1}{4}})}{c^{\frac{3}{2}}}\\ &=c^{\left(2+\frac{1}{4}-\frac{3}{2}\right)}\\ &=c^{\frac{3}{4}} \end{align*}
    $$

    !!! info ""

        Notice that we used the product and quotient rule all at once this time.

### Example 16

!!! info ""

    Simplify $\left( \dfrac{t^{\frac{5}{3}}}{\sqrt[3]{t}} \right)^2$, then evaluate for $t=8$.

??? success "Solution"

    Rewrite the question with rational exponents rather than radical signs. Then simplify powers with the same base inside of the brackets, then apply the exponent of $2$. Once this is written as a single power of $t$, substitute and evaluate.

    $$
    \begin{align*} \left( \frac{t^{\frac{5}{3}}}{\sqrt[3]{t}} \right)^2 &=\left( \frac{t^{\frac{5}{3}}}{t^{\frac{1}{3}}} \right)^2\\ &=\left(t^{\frac{5}{3}-\frac{1}{3}}\right)^2 && \text{quotient rule}\\ &=\left(t^{\frac{4}{3}}\right)^2 \\ &=t^{\frac{8}{3}}&& \text{power of a power rule}\\ &=(8)^{\frac{8}{3}} && \text{substitute and recall } 8^{\frac{1}{3}} = \sqrt[3]{8} = 2\\ &=2^8\\ &=256 \end{align*}
    $$

### Check Your Understanding 2

#### Question — Version 1

Simplify $\left(t^{-4}\right)^{7}$ completely. Express your answer with positive exponents.

#### Answer — Version 1

$\dfrac{1}{t^{28}}$

#### Feedback — Version 1

$\begin{aligned} \left(t^{-4}\right)^{7} &=t^{(-4)(7)} \\ &=t^{-28} \\ &=\frac{1}{t^{28}} \end{aligned}$

#### Question — Version 2

Simplify $\left(-\dfrac{m^{2}}{p^{3}}\right)^{-4}$ completely. Express your answer with positive exponents.

#### Answer — Version 2

$\dfrac{p^{12}}{m^{8}}$

#### Feedback — Version 2

$\begin{aligned} \left(-\frac{m^{2}}{p^{3}}\right)^{-4} &=\left(-\frac{p^{3}}{m^{2}}\right)^{4} \\ &=\left(\frac{-p^{3}}{m^{2}}\right)^{4} \\ &=\frac{\left(-p^{3}\right)^{4}}{\left(m^{2}\right)^{4}} \\ &=\frac{(-1)^{4} p^{(3)(4)}}{m^{(2)(4)}} \\ &=\frac{p^{12}}{m^{8}} \end{aligned}$

#### Question — Version 3

Simplify $\left(\dfrac{a^{2}\left(a^{-6}\right)}{a^{3}}\right)^{2}$ completely. Express your answer with positive exponents.

#### Answer — Version 3

$\dfrac{1}{a^{14}}$

#### Feedback — Version 3

$\begin{aligned} \left(\frac{a^{2}\left(a^{-6}\right)}{a^{3}}\right)^{2} &=\left(a^{2+(-6)-3}\right)^{2} \\ &=\left(a^{-7}\right)^{2} \\ &=a^{(-7)(2)} \\ &=a^{-14} \\ &=\frac{1}{a^{14}} \end{aligned}$

#### Question — Version 4

Simplify $\left(\dfrac{z^{\frac{4}{3}}}{\sqrt{z}}\right)^{4}$ completely. Express your answer with positive exponents.

#### Answer — Version 4

$z^{\frac{10}{3}}$

#### Feedback — Version 4

$\begin{aligned} \left(\dfrac{z^{\frac{4}{3}}}{\sqrt{z}}\right)^{4} &=\left(\dfrac{z^{\frac{4}{3}}}{z^{\frac{1}{2}}}\right)^{4} \\ &=\left(z^{\frac{4}{3}-\frac{1}{2}}\right)^{4} \\ &=\left(z^{\frac{5}{6}}\right)^{4} \\ &=z^{\frac{5}{6}} \\ &=z^{\frac{10}{3}} \end{aligned}$

#### Question — Version 5

Simplify $\dfrac{(\sqrt{d})\left(d^{2}\right)}{(\sqrt[3]{d})^{2}}$ completely. Express your answer with positive exponents.

#### Answer — Version 5

$d^{\frac{11}{6}}$

#### Feedback — Version 5

$\begin{aligned} \frac{(\sqrt{d})\left(d^{2}\right)}{(\sqrt[3]{d})^{2}} &=\frac{\left(d^{\frac{1}{2}}\right)\left(d^{2}\right)}{d^{\frac{2}{3}}} \\ &=d^{\frac{1}{2}+2-\frac{2}{3}} \\ &=d^{\frac{11}{6}} \end{aligned}$

## Exponent Rules All Together

Let's look at a few examples where we will need a combination of these rules to solve.

Recall again, for any real numbers $a$, $b$, $c$, $x$ and $y$, where $x\neq0$, $y\ne0$, and integer $n$:

<!-- -->

1.  Product Rule for Exponents\
    $(x^a)(x^b)=x^{a+b}$
2.  Quotient Rule for Exponents\
    $\dfrac{x^a}{x^b}=x^{a-b}$
3.  Power of a Power Rule for Exponents\
    $(x^a)^b=x^{ab}$
4.  Power of a Product Rule for Exponents\
    $(x^ay^b)^c=x^{ac}y^{bc}$
5.  Power of a Quotient Rule for Exponents\
    $\left (\dfrac{x^a}{y^b}\right)^c=\dfrac{x^{ac}}{y^{bc}}$
6.  Zero Exponent\
    $x^0=1$
7.  Negative Exponents\
    $x^{-a}=\dfrac{1}{x^a}$
8.  Rational Exponents\
    $x^{\frac{a}{n}}=\sqrt[n]{x^a}$, for $n\gt 1$

### Example 17

Simplify $\begin{aligned} \left( k^2b^3\right)^2 \left( \frac{-k}{b}\right)^3 \end{aligned}$. Express your solution with a positive exponent.

??? success "Solution"

    All powers with the same base have been simplified inside of each bracket.

    Apply the exponent outside of each bracket using the power of a product and power of a quotient rule for exponents.

    $\left(k^{2} b^{3}\right)^{2}\left(\dfrac{-k}{b}\right)^{3} =\left(k^{(2)(2)} b^{(3)(2)}\right)\left(\dfrac{(-k)^{3}}{b^{3}}\right)$

    Note that $(-k)^3=-k^3$ because the exponent $3$ is odd.

    Multiply and simplify powers with a base of $k$ in the numerator. Don't forget about the coefficient of $-1$ in front of the $k^3$.

    $\begin{aligned} \left(k^{(2)(2)} b^{(3)(2)}\right)\left(\frac{(-k)^{3}}{b^{3}}\right)&=\left(k^{4} b^{6}\right)\left(\frac{-k^{3}}{b^{3}}\right) \\ &=\frac{k^{4} b^{6}\left(-k^{3}\right)}{b^{3}} \\ &=\frac{-k^{(4+3)} b^{6}}{b^{3}} \\ &=\frac{-k^{7} b^{6}}{b^{3}} \\ \end{aligned}$

    Use the quotient rule for exponents to write b as a single power.

    $\begin{aligned} \frac{-k^{7} b^{6}}{b^{3}} &=-k^{7} b^{6-3} \\ &=-k^{7} b^{3} \end{aligned}$

    Both exponents are positive, and all powers with the same base have been simplified.

### Example 18

!!! info ""

    Simplify $\begin{aligned} (m^2)^{5-x} \end{aligned}$.

??? success "Solution"

    The base of $m$ inside of the brackets has an exponent of $2$. $m$ to the exponent $2$ is being raised to the exponent $5 - x$.

    This looks a little different from anything that we have seen so far, but we know how to simplify a power of a power, we multiply.

    $\left(m^{2}\right)^{5-x} =m^{2(5-x)}$

    Distribute the $2$ to both the $5$ and the $x$ to result in $m$ to the exponent $10 - 2x$.

    $\begin{aligned} m^{2(5-x)} &=m^{2(5)-2(x)} \\ &=m^{10-2 x} \end{aligned}$

### Example 19

!!! info ""

    Simplify $\begin{aligned} \left(\frac{m^6}{m^{\frac{5}{2}}} \right)^{-1}\times m^{\frac{-3}{2}} \end{aligned}$. Express your answer with a positive exponent.

??? success "Solution"

    $\left(\dfrac{m^6}{m^{\frac{5}{2}}} \right)^{-1}\times m^{\frac{-3}{2}}$

    $=\left(m^{6-\frac{5}{2}} \right)^{-1}\times m^{\frac{-3}{2}}$

    use the quotient rule for exponents and subtract and remember to find a common denominator!

    $=\left(m^{\frac{7}{2}} \right)^{-1}\times m^{\frac{-3}{2}}$

    $=m^{\left(\frac{7}{2}\right)(-1)} \times m^{\frac{-3}{2}}$

    power of a power rule and multiply the exponents

    $=m^{\frac{-7}{2}} \times m^{\frac{-3}{2}}$

    $=m^{\frac{-7}{2} + \frac{-3}{2}}$

    add exponents using the product rule for exponents

    $=m^{-5}$

    $=\dfrac{1}{m^5}$

    rewrite with a positive exponent

### Example 20

!!! info ""

    Simplify $\begin{aligned} \dfrac{a^{2m+5p}}{a^{m-3p}} \end{aligned}$ and evaluate for $a=2$, $m=5$, and $p=-1$.

??? success "Solution"

    Notice that both the numerator and denominator are already written as a single power of $a$.

    $\dfrac{a^{2m+5p}}{a^{m-3p}}$

    $=a^{(2m+5p)-(m-3p)}$

    subtract exponents using the quotient rule for exponents

    $=a^{2m+5p-m+3p}$

    collect like terms and don't forget to subtract the entire exponent from the denominator

    $=a^{m+8p}$

    $=2^{5+8(-1)}$

    substitute for $a$, $m$, and $p$

    $=2^{-3}$

    $=\dfrac{1}{2^3}$

    rewrite with a positive exponent

    $=\dfrac{1}{8}$

### Try This Revisited

!!! info ""

    Eariler in this lesson, we were presented with the problem of simplifying the following:

    $$
    \sqrt[4]{\dfrac{(10x^3)^4}{(10x^6)^{-1}}}
    $$

    What exponent rules are involved in the simplification of this question? In what order would you use these rules?

??? success "Solution"

    To simplify, you will need to remember **BEDMAS** and many of the rules that we have been looking at. Here is one possible solution:

    $\sqrt[4]{\dfrac{(10x^3)^4}{(10x^6)^{-1}}}$

    $=\left(\dfrac{(10x^3)^4}{(10x^6)^{-1}}\right)^{\frac{1}{4}}$

    rational exponents rule

    $=\left(\dfrac{10^{(1)(4)}x^{(3)(4)}}{10^{(1)(-1)}x^{(6)(-1)}}\right)^{\frac{1}{4}}$

    power of a power rule

    $=\left(\dfrac{10^4x^{12}}{10^{-1}x^{-6}}\right)^{\frac{1}{4}}$

    quotient rule

    $=\left(10^{4-(-1)}x^{12-(-6)}\right)^{\frac{1}{4}}$

    $=\left(10^{5}x^{18}\right)^{\frac{1}{4}}$

    $=10^{(5)(\frac{1}{4})}x^{(18)(\frac{1}{4})}$

    power of a power rule

    $=10^{\frac{5}{4}}x^{\frac{18}{4}}$

    $=10^{\frac{5}{4}}x^{\frac{9}{2}}$

### Check Your Understanding 3

#### Question — Version 1

<!-- -->

a.  Which of the following expressions are equivalent to $\dfrac{\left(2 x^{2} y^{3}\right)^{5}}{\left(4 x^{4} y\right)\left(y^{12}\right)}$?

    <!-- -->

    i.  $8x^{6} y^{2}$
    ii. $\dfrac{x^{6} y^{2}}{2}$

b.  Which of the following expressions are equivalent to $\dfrac{\left(2 x^{2} y^{3}\right)^{5}}{\left(4 x^{4} y\right)\left(y^{12}\right)}$?

    <!-- -->

    iii. $-72$ when $x = -1$ and $y = 3$
    iv. $72$ when $x = -1$ and $y = 3$

#### Answer — Version 1

<!-- -->

i.  Yes
ii. No
iii. No
iv. Yes

#### Feedback — Version 1

$\begin{aligned} \dfrac{\left(2 x^{2} y^{3}\right)^{5}}{\left(4 x^{4} y\right)\left(y^{12}\right)} &=\dfrac{2^{5} x^{10} y^{15}}{4 x^{4} y^{13}} \\&=\dfrac{32}{4} x^{6} y^{2} \\&=8 x^{6} y^{2} \end{aligned}$

and

$\begin{aligned}8 x^{6} y^{2}&=8(-1)^{6}(3)^{2} \\ &=8(1)(9) \\ &=72 \end{aligned}$

#### Question — Version 2

<!-- -->

a.  Which of the following expressions are equivalent to $\dfrac{\left(x^{3}\right)(\sqrt[4]{x})}{(\sqrt{x})^{7}}$?

    <!-- -->

    i.  $\dfrac{1}{x^{\frac{1}{4}}}$
    ii. $\dfrac{1}{x^{4}}$

b.  Which of the following expressions are also equivalent to $\dfrac{\left(x^{3}\right)(\sqrt[4]{x})}{(\sqrt{x})^{7}}$?

    <!-- -->

    i.  $\dfrac{1}{65536}$ when $x = 16$
    ii. $\dfrac{1}{2}$ when $x = 16$

#### Answer — Version 2

<!-- -->

i.  Yes
ii. No
iii. No
iv. Yes

#### Feedback — Version 2

$\begin{aligned} \dfrac{\left(x^{3}\right)(\sqrt[4]{x})}{(\sqrt{x})^{7}} &=\frac{\left(x^{3}\right)\left(x^{\frac{1}{4}}\right)}{x^{\frac{7}{2}}} \\ &=\dfrac{x^{\frac{13}{4}}}{x^{\frac{7}{2}}} \\ &=x^{-\frac{1}{4}} \\ &=\dfrac{1}{x^{\frac{1}{4}}} \end{aligned}$

and

$\begin{aligned} \frac{1}{x^{\frac{1}{4}}} &=\frac{1}{(16)^{\frac{1}{4}}} \\ &=\frac{1}{\sqrt[4]{16}} \\ &=\frac{1}{2} \end{aligned}$

#### Interactive Version

[Simplifying Using Exponent Rules](https://ggbm.at/gyqxub22)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we simplified expressions using a combination of **BEDMAS** and the following rules:

    For any real numbers $a$, $b$, $c$, $x$ and $y$, where $x\neq0$, $y\ne0$ and integer $n$:

    <!-- -->

    1.  Product Rule for Exponents\
        $(x^a)(x^b)=x^{a+b}$
    2.  Quotient Rule for Exponents\
        $\dfrac{x^a}{x^b}=x^{a-b}$
    3.  Power of a Power Rule for Exponents\
        $(x^a)^b=x^{ab}$
    4.  Power of a Product Rule for Exponents\
        $(x^ay^b)^c=x^{ac}y^{bc}$
    5.  Power of a Quotient Rule for Exponents\
        $\left (\dfrac{x^a}{y^b}\right)^c=\dfrac{x^{ac}}{y^{bc}}$
    6.  Zero Exponent\
        $x^0=1$
    7.  Negative Exponents\
        $x^{-a}=\dfrac{1}{x^a}$
    8.  Rational Exponents\
        $x^{\frac{a}{n}}=\sqrt[n]{x^a}$, for $n\gt 1$

### Take It With You

What is the value of $\left(\sqrt{\sqrt{25}+\sqrt[3]{8^2}} \right)^6$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Primary Exponent Rules (Product, Quotient, and Power of a Power).

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Including Rational Exponents.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Exponent Rules All Together.

<div class="applet" style="aspect-ratio: 840 / 600"><iframe src="https://www.geogebra.org/material/iframe/id/gyqxub22/width/840/height/600/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/gyqxub22)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/gyqxub22#](https://ggbm.at/gyqxub22)</small>

## Exercises

1.  Match the expressions from the left column with an equivalent expression in the right column.

    <!-- -->

    i.  $(m^n)(m^p)$
    ii. $m^0$
    iii. $(m^n)^p$
    iv. $m^{\frac{n}{p}}$
    v.  $(m^nq^p)^r$
    vi. $\dfrac{m^n}{m^p}$
    vii. $m^{-n}$
    viii. $\left(\dfrac{m^n}{q^p}\right)^r$

    <!-- -->

    a.  $\dfrac{1}{m^n}$
    b.  $\dfrac{m^{nr}}{q^{pr}}$
    c.  $m^{n+p}$
    d.  $m^{n-p}$
    e.  $m^{nr}q^{pr}$
    f.  $\sqrt[p]{m^n}$
    g.  $m^{np}$
    h.  $1$

2.  Simplify, then evaluate.

    <!-- -->

    a.  $\left( \dfrac{(-7)^3(-7)^{12}}{(-7)^{18}}\right)^0$
    b.  $2^7\times\left(\left(\dfrac{2^{13}\times2^{12}}{2^{21}}\right)^5\div2^{18}\right)^3$
    c.  $2^{-4}+4^{-2}$

3.  Simplify. Express your answer with a positive exponent.

    <!-- -->

    a.  $\dfrac{-81p^{-5}q^4}{9p^3q^{-3}r}$
    b.  $\dfrac{26x^{-4}y^{-3}z^{-7}}{-18x^{-6}y^4z^{-1}}$
    c.  $\dfrac{-16x^{\frac{-3}{5}}y^{-3}z^{-4}}{-8x^{-4}y^{\frac{-2}{3}}z^{\frac{-1}{2}}}$

4.  Simplify first, then evaluate for $x=-2$ and $y=4$.

    <!-- -->

    a.  $\left(\dfrac{\left(2x^0y^{\frac{3}{2}}\right)^{-4}}{\left(9x^{-2}y^{\frac{-8}{2}}\right)^2}\right)^{\frac{1}{4}}$
    b.  $\dfrac{(5x^6y)(2x^{-2}y^{\frac{1}{2}})}{(2x^{-1}y^2)^2}$
    c.  $\dfrac{\sqrt{(\sqrt{16})^4x^{-8}y^4}}{16xy^3}$

5.  Every time a magic carpet flies in the air, it shrinks its length by $\dfrac{1}{10}$ and its width by $\dfrac{1}{20}$ of its original size. The carpet measures $3$ metres by $2$ metres before its first flight. Find the dimensions of the carpet after ten flying missions. Round your answer to $3$ decimal places.

6.  Simplify $\dfrac{2^{n+1}8^n}{4^{2n}}$ . Hint: Express each power with a base of $2$ and use exponent rules.

7.  The dimensions of a rectangular prism are $x^2$, $\dfrac{3}{2}\left(x^{\frac{-1}{2}}\right)^4$, and $480(x^{-5})^{\frac{1}{2}}$. If the volume of the prism is $23040$ m<sup>3</sup>, what is the value of $x$?

    ![](../../../assets/cemc/number-sense-and-algebraic-expressions/4516405e-Q7.svg)

8.  If $a\uparrow b$ means $a^b$, find the value of $n$ to satisfy the equation

    $\dfrac{4\uparrow(3\uparrow2)}{(4\uparrow3)\uparrow2}=4\uparrow(3\uparrow n)$

??? success "Answers"

    1.  <!-- -->

        i.  c
        ii. h
        iii. g
        iv. f
        v.  e
        vi. d
        vii. a
        viii. b

    2.  <!-- -->

        a.  $1$
        b.  $2^{13}=8192$
        c.  $\dfrac{1}{8}$

    3.  <!-- -->

        a.  $\dfrac{-9q^7}{p^8r}$
        b.  $\dfrac{-13x^2}{9y^7z^6}$
        c.  $\dfrac{2x^{\frac{17}{5}}}{y^{\frac{7}{3}}z^{\frac{7}{2}}}$

    4.  <!-- -->

        a.  $\dfrac{-2}{3}$
        b.  $5$
        c.  $\dfrac{-1}{128}$

    5.  The length is $3\times\left(\dfrac{9}{10}\right)^{10}\approx1.046$ metres.

        The width is $2\times\left(\dfrac{19}{20}\right)^{10}\approx1.197$ metres.

    6.  $2$

    7.  $x=\dfrac{1}{4}$

    8.  $n=1$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\left( \dfrac{(-7)^3(-7)^{12}}{(-7)^{18}}\right)^0=1$ because any base raised to the exponent $0$ is equal to $1$.

        b.  $\begin{aligned} 2^7\times\left(\left(\dfrac{2^{13}\times2^{12}}{2^{21}}\right)^5\div2^{18}\right)^3 &=2^7\times\left(\left(\dfrac{2^{13+12}}{2^{21}}\right)^5\div2^{18}\right)^3\\ &=2^7\times\left(\left(\dfrac{2^{25}}{2^{21}}\right)^5\div2^{18}\right)^3\\ &=2^7\times\left(\left(2^{25-21}\right)^5\div2^{18}\right)^3\\ &=2^7\times\left(\left(2^{4}\right)^5\div2^{18}\right)^3\\ &=2^7\times\left(2^{4\times5}\div2^{18}\right)^3\\ &=2^7\times\left(2^{20}\div2^{18}\right)^3\\ &=2^7\times\left(2^{20-18}\right)^3\\ &=2^7\times\left(2^2\right)^3\\ &=2^7\times2^6\\ &=2^{13}\\ &=8192 \end{aligned}$

        c.  Because we are adding powers, we must simplify each power individually and then add.

            $\begin{aligned} 2^{-4}+4^{-2}&=\dfrac{1}{2^4}+\dfrac{1}{4^2}\\ &=\dfrac{1}{16}+\dfrac{1}{16}\\ &=\dfrac{2}{16}\\ &=\dfrac{1}{8} \end{aligned}$

    3.  There are no solutions provided for this question.

    4.  <!-- -->

        a.  $\begin{aligned} \left(\dfrac{\left(2x^0y^{\frac{3}{2}}\right)^{-4}}{\left(9x^{-2}y^{\frac{-8}{2}}\right)^2}\right)^{\frac{1}{4}} &=\left(\dfrac{\left(2(1)y^{\frac{3}{2}}\right)^{-4}}{\left(9x^{-2}y^{\frac{-8}{2}}\right)^2}\right)^{\frac{1}{4}}\\ &=\left(\dfrac{\left(2y^{\frac{3}{2}}\right)^{-4}}{\left(9x^{-2}y^{-4}\right)^2}\right)^{\frac{1}{4}}\\ &=\left(\dfrac{2^{-4}y^{-6}}{9^2x^{-4}y^{-8}}\right)^{\frac{1}{4}}\\ &=\left(\dfrac{2^{-4}y^{-6-(-8)}}{9^2x^{-4}}\right)^{\frac{1}{4}}\\ &=\left(\dfrac{2^{-4}y^{2}}{9^2x^{-4}}\right)^{\frac{1}{4}}\\ &=\left(\dfrac{x^4y^2}{2^4\times9^2}\right)^{\frac{1}{4}}\\ &=\dfrac{xy^{\frac{1}{2}}}{2^1\times9^{\frac{1}{2}}}\\ &=\dfrac{xy^{\frac{1}{2}}}{2\times3}\\ &=\dfrac{xy^{\frac{1}{2}}}{6}\\ &=\dfrac{(-2)(4)^{\frac{1}{2}}}{6}\\ &=\dfrac{(-2)(2)}{6}\\ &=\dfrac{-4}{6}\\ &=\dfrac{-2}{3}\\ \end{aligned}$
        b.  $\begin{aligned} \dfrac{(5x^6y)(2x^{-2}y^{\frac{1}{2}})}{(2x^{-1}y^2)^2} &=\dfrac{10x^{6+(-2)}y^{1+\frac{1}{2}}}{2^2x^{-1\times2}y^{2\times2}}\\ &=\dfrac{10x^4y^{\frac{3}{2}}}{4x^{-2}y^{4}}\\ &=\dfrac{5}{2}x^{4-(-2)}y^{\frac{3}{2}-4}\\ &=\dfrac{5}{2}x^6y^{\frac{-5}{2}}\\ &=\dfrac{5x^6}{2y^{\frac{5}{2}}}\\ &=\dfrac{5(-2)^6}{2(4)^{\frac{5}{2}}}\\ &=\dfrac{5(64)}{2(32)}\\ &=5 \end{aligned}$
        c.  $\begin{aligned} \dfrac{\sqrt{(\sqrt{16})^4x^{-8}y^4}}{16xy^3} &=\dfrac{\left((4)^4x^{-8}y^4\right)^{\frac{1}{2}}}{16xy^3}\\ &=\dfrac{(4)^2x^{-4}y^2}{16xy^3}\\ &=\dfrac{16x^{-4}y^2}{16xy^3}\\ &=\dfrac{16}{16}x^{-4-1}y^{2-3}\\ &=1x^{-5}y^{-1}\\ &=\dfrac{1}{x^5y}\\ &=\dfrac{1}{(-2)^5(4)}\\ &=\dfrac{1}{(-32)(4)}\\ &=\dfrac{1}{-128}\\ &=\dfrac{-1}{128}\\ \end{aligned}$

    5.  There is no solution provided for this question.

    6.  $\begin{aligned} \dfrac{2^{n+1}8^n}{4^{2n}} &=\dfrac{2^{n+1}(2^3)^n}{(2^2)^{2n}}\\ &=\dfrac{2^{n+1}(2^{3n})}{2^{4n}}\\ &=\dfrac{2^{n+1+3n}}{2^{4n}}\\ &=\dfrac{2^{4n+1}}{2^{4n}}\\ &=2^{4n+1-4n}\\ &=2^1\\ &=2 \end{aligned}$

    7.  There is no solution provided for this question.

    8.  Begin by working with the left side and right side of the equation individually.

        $\begin{aligned} \text{LS}&=\dfrac{4\uparrow(3\uparrow2)}{(4\uparrow3)\uparrow2}\\ &=\dfrac{4^{(3^2)}}{(4^3)^2}\\ &=\dfrac{4^9}{4^6}\\ &=4^{9-6}\\ &=4^3 \end{aligned}$

        $\begin{aligned} \text{RS}&=4\uparrow(3\uparrow n)\\ &=4^{(3^n)} \end{aligned}$

        Since this is an equation, the left side and right side must be equal, so $4^3=4^{3^n}$.

        The base for both sides is $4$ so this expression is true only if the exponents are equal.

        Set the exponents equal and solve for $n$.

        Since $3=3^n$ is the same as saying $3^1=3^n$, this statement is true only if $n=1$ since the base for both sides is $3$.

        **Alternate Solution**

        $\begin{aligned} \dfrac{4\uparrow(3\uparrow2)}{(4\uparrow3)\uparrow2}&=4\uparrow(3\uparrow n)\\ \dfrac{4\uparrow(3^2)}{(4^3)\uparrow2}&=4\uparrow3^n\\ \dfrac{4\uparrow9}{64\uparrow2}&=4\uparrow3^n\\ \dfrac{4^9}{64^2}&=4^{3^n}\\ \dfrac{4^9}{4^6}&=4^{3^n}\\ 4^{9-6}&=4^{3^n}\\ 4^3&=4^{3^n}\\ \end{aligned}$

        Since this is an equation, the left side and right side must be equal, so $4^3=4^{3^n}$.

        The base for both sides is $4$ so this expression is true only if the exponents are equal.

        Set the exponents equal and solve for $n$.

        Since $3=3^n$ is the same as saying $3^1=3^n$, this statement is true only if $n=1$ since the base for both sides is $3$.
