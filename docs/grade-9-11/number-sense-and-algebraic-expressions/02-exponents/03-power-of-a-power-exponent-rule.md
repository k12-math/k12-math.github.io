---
title: "Lesson 3: Power of a Power Exponent Rule"
source: "https://courseware.cemc.uwaterloo.ca/41/132/assignments/1075"
course: "Number Sense and Algebraic Expressions"
---

# Lesson 3: Power of a Power Exponent Rule

## Let's Start Thinking

### Population Growth

Population growth is a common example used to demonstrate exponential growth. A paramecium is a type of living organism that is unicellular or $1$ celled. Their population growth follows an exponential growth pattern. Typically, when reproducing, the paramecium will double each time.

![Paramecium organisms doubling every day in a tray. 9 days worth of trays are shown.](../../../assets/cemc/number-sense-and-algebraic-expressions/660bc425-Paramecium.svg)

Let's say a scientist discovers a new paramecium that when reproducing daily, it quadruples each time.

One way to represent this growth pattern is to use the equation $\text{Population}=4^{d}$, where $d$ represents the number of days past.

An equivalent way to represent this growth pattern would be to replace the $4$ with $(2^2)^d$, and then to write the equation as $\text{Population}=(2^{2})^{d}$.

In this lesson, we will explore the idea of a power that is raised to another exponent.

!!! abstract "Lesson goals"

    <!-- -->

    -   Explore the power of a power rule for both numeric and algebraic expressions.

### Try This

Take a minute to look at the following expressions.

<!-- -->

-   $(4^2)(4^3)$
-   $(4^2)^3$

Are the two expressions equal to one another or are they different?

## Power of a Power

### Area of a Circle

Let's consider the formula to calculate the area of a circle, where the area of the circle is equal to $\pi r^2$.

!!! info ""

    The area of a circle is given by

    $$
    A=\pi r^2
    $$

    where $A$ represents the area of the circle, and $r$ represents the radius.

**Circle 1**

![A circle is drawn with a radius of 5.](../../../assets/cemc/number-sense-and-algebraic-expressions/c8594e63-CircleRadiusChange-1.svg)

For Circle 1, we have a radius of $5$. We can substitute the radius into the area formula and calculate a numerical answer of approximately $78.54$ square units.

Remember, $5^2$ represents $5 \times 5$

$$
A=\pi (5)^2 \approx 78.54
$$

**Circle 2**

![A circle is drawn with a radius of x.](../../../assets/cemc/number-sense-and-algebraic-expressions/c94c9166-CircleRadiusChange-2.svg)

$$
A=\pi (x)^2=\pi x^2
$$

If we now change the radius to a variable $x$, as shown for Circle 2, we can again substitute into the area formula and simplify to find an area of $\pi x^2$.

**Circle 3**

![A circle is drawn with a radius of x cubed.](../../../assets/cemc/number-sense-and-algebraic-expressions/478e5640-CircleRadiusChange-3.svg)

$$
A=\pi (x^3)^2
$$

Let's go one step further and make the radius equal to $x^3$, as shown in Circle 3.

When we complete the substitution, we see that the area is $\pi (x^3)^2$.

### Example 1

!!! info ""

    Simplify the equation $A=\pi (x^3)^2$.

Solution

For a moment, let's look only at $(x^3)^2$. We can rewrite this expression using the expanded form of $x^3$times another expanded form of $x^3$.

Use the following strategy to solve:

<!-- -->

1.  First look at simplifying $(x^3)^2$.

    **Approach 1 — Expanded Form**

    $\begin{aligned}\left(x^{3}\right)^{2} &=(x \times x \times x)(x \times x \times x) \\ &=x^{6} \end{aligned}$

    **Approach 2 — Product Rule for Exponents**

    $(x^3)^2$

    $=(x^3)(x^3)$

    $= x^{3+3}$

    $=x^6$

2.  Replacing $(x^3)^2$ with $x^6$ in the area formula, we end up with $A=\pi x^6$.

### Volume of a Sphere

Let's now consider one more measurement formula to calculate the volume of a sphere.

!!! info ""

    The formula for the volume of a sphere is given by

    $$
    V=\frac{4}{3}\pi r^3
    $$

    where $V$ represents the volume, and $r$ is radius.

For this example, we will use a radius of $x^7$.

![A sphere is drawn with a radius of x to the exponent 7.](../../../assets/cemc/number-sense-and-algebraic-expressions/b6ff9939-SphereRadius.svg)

If we substitute $x^7$ into the volume formula for the radius, we end up with:

$$
\begin{align*} V&=\frac{4}{3}\pi r^3\\ &=\frac{4}{3}\pi (x^7)^3 \end{align*}
$$

We can further look at simplifying the volume by applying the product rule for exponents.

Simplifying Further:

$\begin{aligned} V &=\frac{4}{3} \pi\left(x^{7}\right)\left(x^{7}\right)\left(x^{7}\right) \\ &=\frac{4}{3} \pi\left(x^{7+7+7}\right) \\ &=\frac{4}{3} \pi x^{21} \end{aligned}$

### Area of a Circle — Summary

Let's look more closely at the final area of the circle and the final volume of the sphere to see if we can find a more efficient way than the product rule to simplify these expressions.

**Area of a Circle**

$$
\begin{align*} A&=\pi(x^3)^2\\ &=\pi x^6 \end{align*}
$$

**Volume of a Sphere**

$$
\begin{align*} V&=\frac{4}{3}\pi(x^7)^3\\ &=\frac{4}{3}\pi x^{21} \end{align*}
$$

!!! info ""

    In each equation, we have a power raised to an exponent. This is referred to as a **power of a power**.

!!! info ""

    Comparing the area of a circle and volume of a sphere formulas side by side, can you come up with the rule for simplifying a power of a power?

You may notice that if we multiply the exponents together on each power of a power, we can quickly simplify the expression.

<!-- -->

-   If we revisit $(x^3)^2$ and apply the multiplication, we end up with $x^{(3)(2)}$ or $x^6$.
-   For the power of a power $(x^7)^3$ within the sphere's volume calculation, we can show this simplification as $x^{(7)(3)}$ or $x^{21}$.

!!! info ""

    The **power of a power** rule states that when a power is raised to an exponent, you may **multiply the exponents** together to simplify the expression.

    $$
    (x^a)^b=x^{(a)(b)}
    $$

### Try This Revisited

At the start of this lesson, we were looking at two expressions to decide whether they were equivalent or not. Let's take a closer look the following two expressions.

<!-- -->

1.  $(4^2)(4^3)$
2.  $(4^2)^3$

Simplifying the two expressions, we can see

<!-- -->

1.  $(4^2)(4^3)=4^{2+3}=4^5$, and
2.  $(4^2)^3=(4^2)(4^2)(4^2)=4^{2+2+2}=4^6$, or using the **power of a power rule**, $(4^2)^3 = 4^{(2)(3)}=4^6$.

Therefore, $(4^2)(4^3) \ne(4^2)^3$.

Although both expressions use similar numbers, they do not equal one another.

Consider the following two expressions:

<!-- -->

1.  $(5^6)(5^6)$
2.  $(5^6)^2$

Are these expressions equal to one another?

Simplifying the two expressions, we can see

<!-- -->

1.  $(5^6)(5^6)=5^{6+6}=5^{12}$, and
2.  $(5^6)^2=(5^6)(5^6)=5^{6+6}=5^{12}$, or using the **power of a power rule**, $(5^6)^2 = 5^{(6)(2)}=5^{12}$.

Here we can see that both expressions are equal, $(5^6)^2 = (5^6)(5^6)$.

!!! info ""

    Recall

    When simplifying using the product rule for exponents, we add the exponents together, but when we are using the power of a power rule, we multiply the exponents by each other.

### Check Your Understanding 1

#### Question — Version 1

What is the correct exponent that will simplify the expression?

$(6^6)^d=6^?$

#### Answer — Version 1

The exponent will be $6d$.

#### Feedback — Version 1

We can use the power of a power rule.

$(6^6)^d=6^{(6)(d)}=6^{6d}$

#### Question — Version 2

What is the correct exponent that will simplify the expression?

$(d^5)^5=d^?$

#### Answer — Version 2

The exponent will be $25$.

#### Feedback — Version 2

We can use the power of a power rule.

$(d^5)^5=d^{(5)(5)}=d^{25}$

## Extending the Power of a Power Rule

Sometimes we can have expressions that are a product of multiple powers raised to an exponent. We often refer to this type of expression as a power of a product. We will start by looking at the more fundamental example of $(ab)^2$.

### Example 2

!!! info ""

    Simplify $(ab)^2$.

??? success "Solution"

    ![In the expression xy to the exponent n, xy is labelled as the product, and n is labelled as the exponent. The whole expression is called a power of a product.](../../../assets/cemc/number-sense-and-algebraic-expressions/8b8705e2-ProductExp.svg)

    One approach to looking at this expression is to rewrite it as $(ab)(ab)$.

    $\begin{aligned} (a b)^{2} &=(a b)(a b) \\ \end{aligned}$

    We can then rewrite the expression and organize the common bases. Now we can apply their product rule for exponents for the common base of $a$, and then again for the common base $b$.

    $\begin{aligned} (a b)^{2} &=(a b)(a b) \\ &=a \times b \times a \times b \\ &=a \times a \times b \times b \\ \end{aligned}$

    Noticed that when an exponent is not written on a variable, an exponent of $1$ is implied.

    $\begin{aligned} (a b)^{2} &=(a b)(a b) \\ &=a \times b \times a \times b \\ &=a \times a \times b \times b \\ &=a^{1+1} b^{1+1} \\ \end{aligned}$

    Finally, we can simplify to $a^2b^2$.

    $\begin{aligned}(a b)^{2} &=(a b)(a b) \\ &=a \times b \times a \times b \\ &=a \times a \times b \times b \\ &=a^{1+1} b^{1+1} \\ &=a^{2} b^{2} \end{aligned}$

### Example 3

!!! info ""

    Simplify $(a^6b^9)^3$.

??? success "Solution"

    For this next example, we can again expand the expression.

    We can show the product of $(a^6b^9)$, being multiplied by itself three times.

    We can show the product of

    $\begin{aligned} \left(a^{6} b^{9}\right)^{3} &=\left(a^{6} b^{9}\right)\left(a^{6} b^{9}\right)\left(a^{6} b^{9}\right)\\ \end{aligned}$

    Apply product rule for common bases $a$ and $b$

    $\begin{aligned} \left(a^{6} b^{9}\right)^{3} &=\left(a^{6} b^{9}\right)\left(a^{6} b^{9}\right)\left(a^{6} b^{9}\right)\\ &=a^{6+6+6} b^{9+9+9}\\ \end{aligned}$

    Simplifying

    $\begin{aligned} \left(a^{6} b^{9}\right)^{3} &=\left(a^{6} b^{9}\right)\left(a^{6} b^{9}\right)\left(a^{6} b^{9}\right)\\ &=a^{6+6+6} b^{9+9+9}\\ &=a^{18} b^{27} \end{aligned}$

    **Alternative Solution**

    Let's take a moment to revisit the results from the previous example problem to see if there is a more efficient method to simplifying powers of products using the power of a power rule. Let's redo $(a^6b^9)^3$, using the power of a power rule.

    For this next example, we can again expand the expression.

    We can show the product of $a^6 b^9$ being multiplied by itself three times.

    First, we will apply the exponent of $3$ to both the bases $a$ and $b$.

    $\begin{aligned} \left(a^{6} b^{9}\right)^{3} &=\left(a^{6}\right)^{3}\left(b^{9}\right)^{3} \\ \end{aligned}$

    Multiplying the exponents on each of the bases, we can simplify further. It is important to note that the exponent $3$ is distributed to both powers within the brackets.

    $\begin{aligned} \left(a^{6} b^{9}\right)^{3} &=\left(a^{6}\right)^{3}\left(b^{9}\right)^{3} \\ &=\left(a^{(6)(3)}\right)\left(b^{(9)(3)}\right) \\ &=a^{18} b^{27} \end{aligned}$

    Remember to apply the exponent to all powers being multiplied within the brackets.

### Example 4

!!! info ""

    We will start by looking at the more fundamental example. Simplify $\left(\dfrac{a}{b}\right)^2$ where $b\ne0$.

In the next example, we will consider the power of a quotient.

#### Solution 1

We expand and simplify using the **Product Rule**.

One approach to working with this expression, is to rewrite it as follows:

$\begin{aligned} \left(\frac{a}{b}\right)^{2} &=\left(\frac{a}{b}\right)\left(\frac{a}{b}\right) \\ &=\frac{a^{2}}{b^{2}} \end{aligned}$

#### Solution 2

Alternatively, we can use the **Power of a** **Power Rule.**

$\begin{aligned} &\left(\frac{a}{b}\right)^2 =\frac{a^2}{b^2} \end{aligned}$

Recall from our previous examples that, with a product inside the brackets, the exponent is distributed to both variables $a$ and $b$.

!!! info ""

    Recall

    Remember to apply the exponent to all powers being divided within the brackets.

This same distribution also applies to the powers that make up the quotient inside the brackets. With this method, we quickly see the result of $\begin{aligned} \frac{a^2}{b^2} \end{aligned}$.

![In the expression x over y to the exponent n, x over y is labelled as the quotient, and n is labelled as the exponent. The whole expression is called a power of a quotient.](../../../assets/cemc/number-sense-and-algebraic-expressions/f53dd938-QuotientExp.svg)

### Example 5

!!! info ""

    Use the power of a power rule to simplify $(5x^7)^4$.

??? success "Solution"

    $(5x^7)^4$

    $=(5)^4(x^7)^4$

    $=5^{(4)}x^{(7)(4)}$

    <!-- -->

    -   Remember to distribute the exponent $4$ to the $5$ and $x^7$ within the brackets.

    $=5^{4}x^{28}$

    <!-- -->

    -   Note that we can evaluate $5^4$ as $625$.

    $=625x^{28}$

### Example 6

!!! info ""

    Use the power of a power rule to simplify $\left(\dfrac{a^4}{b^5}\right)^2$.

??? success "Solution"

    $$
    \begin{align*} \left(\frac{a^4}{b^5}\right)^2 &=\frac{a^{(4)(2)}}{b^{(5)(2)}}\\ &=\frac{a^8}{b^{10}} \end{align*}
    $$

    !!! info ""

        Recall

        Distribute the exponent $2$ to both powers within the brackets.

### Example 7

!!! info ""

    Use the power of a power rule to simplify $\left(\dfrac{3^2a^8}{4b^5}\right)^2$.

??? success "Solution"

    $$
    \begin{align*} \left(\frac{3^2a^8}{4b^5}\right)^2 &=\frac{3^{(2)(2)}a^{(8)(2)}}{4^{(2)}b^{(5)(2)}}\\ &=\frac{3^4a^{16}}{4^{2}b^{10}}\\ &=\frac{81a^{16}}{16b^{10}} \end{align*}
    $$

    Note that we can evaluate $3^4$ as $81$, and $4^2$ as $16$.

### Check Your Understanding 2

#### Question — Version 1

Simplify the expression.

$\left( \dfrac{d^8}{f^3} \right)^2$

#### Answer — Version 1

$\dfrac{d^{16}}{f^6}$

#### Feedback — Version 1

Use the power of a power rule, remembering to distribute the exponent $2$ to both powers within the brackets.

$\left( \dfrac{d^8}{f^3} \right)^2=\dfrac{d^{(8)(2)}}{f^{(3)(2)}}=\dfrac{d^{16}}{f^6}$

#### Question — Version 2

Simplify the expression.

$(m^2c^6)^8$

#### Answer — Version 2

$m^{16}c^{48}$

#### Feedback — Version 2

Use the power of a power rule, remembering to distribute the exponent $8$ to both powers within the brackets.

$(m^2c^6)^8=m^{(2)(8)}c^{(6)(8)}=m^{16}c^{48}$

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson,

    <!-- -->

    -   we developed the **power of a power rule** and discovered that when a power is raised to an exponent, we can simplify the expression by multiplying the exponents by each other;

    $$
    (x^a)^b=x^{ab}
    $$

    <!-- -->

    -   we extended the **power of a power rule** and applied it to more involved expressions; and
    -   we found that when working with expressions which are a power of a product, or a power of a quotient, the exponent can be distributed to each power within the brackets.

    $$
    (x^ay^b)^c=x^{ac}y^{bc}
    $$

    $\left (\dfrac{x^a}{y^b}\right)^c=\dfrac{x^{ac}}{y^{bc}}$ where $y \ne0$

### Take It With You

How would you simplify $(x^5)^0$ or $\dfrac{x^{-2}}{x^7}$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Power of a Power.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Extending the Power of a Power Rule.

## Exercises

1.  Simplify $(2^3)^5$ and $(2^5)^3$. What do you notice?

2.  Simplify.

    <!-- -->

    a.  $(2^3)^4$
    b.  $(a^6)^4$
    c.  $(x^5x^7)^3$
    d.  $(m^9\div m^7)^6$
    e.  $\dfrac{(n^4)^3}{(n^5)^2}$
    f.  $\left(\dfrac{b^{12}b^{10}}{b^{19}}\right)^8$

3.  Explain why $(7^3)^2$ is different than $(7^3)(7^2)$.

4.  Express as a single base.

    <!-- -->

    a.  $(3^2)(9^4)$
    b.  $2^2\times 4^3\times 8^4$
    c.  $16^2\times 64$
    d.  $32^2\div 8^3$
    e.  $9^3\times 5^6\times 64^2$

5.  Below is work by Riley and Davis. They both got the same answer, but their procedures were different. Determine if either person's work is correct.

    **Riley**: $(5^3\times 5^4)^2=(5^{12})^2=5^{14}$

    **Davis**: $(5^3\times 5^4)^2=(5^7)^2=5^{14}$

6.  Simplify.

    <!-- -->

    a.  $(3 \times 2^4)^2$
    b.  $5^6\times 3^6$
    c.  $(p^5q^2)^5$
    d.  $(p^4q^4)^6$

7.  Determine the value of $n$.

    <!-- -->

    a.  $(5^n\times 6^n)^2=30^8$
    b.  $(5^3\times 4^3)^4=n^{12}$
    c.  $(4^2\times 6^2)^n=24^{12}$
    d.  $(4^n\times 8^n)^3=2^{30}$

8.  Write each expression as power of $10$.

    <!-- -->

    a.  $(10^3\times 10^4)^2$
    b.  $4^{15}\times 25^{15}$
    c.  $(10^2 \div 10)^5$
    d.  $20^5\times 5^8 \times 2^3$
    e.  $25^{14}\times 5^2 \times 2^{30}$

??? success "Answers"

    1.  $(2^3)^5=(2^5)^3=2^{15}$\
        Both are the same.

    2.  <!-- -->

        a.  $2^{12}$
        b.  $a^{24}$
        c.  $x^{36}$
        d.  $m^{12}$
        e.  $n^2$
        f.  $b^{24}$

    3.  <!-- -->

        -   $(7^3)^2=(7^3)(7^3)=7^{3+3}=7^6$
        -   $(7^3)(7^2)=7^{3+2}=7^5$
        -   $7^6 \ne 7^5$

    4.  <!-- -->

        a.  $3^{10}$
        b.  $2^{20}$
        c.  $4^7$or $2^{14}$
        d.  $2$
        e.  $60^6$

    5.  Davis is correct.

    6.  <!-- -->

        a.  $3^22^8$ or $48^2$
        b.  $15^6$
        c.  $p^{25}q^{10}$
        d.  $(pq)^{24}$ or $p^{24}q^{24}$

    7.  <!-- -->

        a.  $n=4$
        b.  $n=20$
        c.  $n=6$
        d.  $n=2$

    8.  <!-- -->

        a.  $10^{14}$
        b.  $10^{30}$
        c.  $10^5$
        d.  $10^{13}$
        e.  $10^{30}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $2^{(3)(4)}=2^{12}$
        b.  $a^{(6)(4)}=a^{24}$
        c.  $\begin{aligned} (x^5x^7)^3 &=(x^{5+7})^3\\ &=x^{(12)(3)}\\ &=x^{36} \end{aligned}$
        d.  $\begin{aligned} (m^9\div m^7)^6 &=(m^{9-7})^6\\ &=m^{(2)(6)}\\ &=m^{12} \end{aligned}$
        e.  $\begin{aligned} \dfrac{(n^4)^3}{(n^5)^2} &=\dfrac{n^{(4)(3)}}{n^{(5)(2)}}\\ &=n^{12-10}\\ &=n^2 \end{aligned}$
        f.  $\begin{aligned} \left(\dfrac{b^{12}b^{10}}{b^{19}}\right)^8 &=\left(b^{12+10-19}\right)^8\\ &=(b^3)^8\\ &=b^{24} \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\begin{aligned} (3^2)(9^4) &=(3^2)((3^2)^4)\\ &=(3^2)(3^8)\\ &=3^{10} \end{aligned}$
        b.  $\begin{aligned} 2^2\times 4^3 \times 8^4 &=(2^2)((2^2)^3)((2^3))^4\\ &=(2^2)(2^6)(2^{12})\\ &=2^{20} \end{aligned}$
        c.  $\begin{aligned} 16^2\times 64 &=(4^2)^2(4)^3\\ &=(4^4)(4^3)\\ &=4^7 \\ &=(2^2)^7\\ &=2^{14} \end{aligned}$
        d.  $\begin{aligned} 32^2 \div 8^3 &=(2^5)^2\div ((2^3)^3)\\ &=(2^{10})\div (2^9)\\ &=2^{10-9}\\ &=2 \end{aligned}$
        e.  $\begin{aligned} 9^3 \times 5^6 \times 64^2 &=(3^2)^3(5^6)(4^3)^2\\ &=(3^6)(5^6)(4^6)\\ &=(3\times 5 \times 4)^6\\ &=60^6 \end{aligned}$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $\begin{aligned} (3\times2^4)^2 &=3^2\times 2^{(4)(2)}\\ &=3^22^8 \\ &=3^2(2^4)^2\\ &=3^216^2\\ &=48^2 \end{aligned}$
        b.  $\begin{aligned} 5^6\times3^6 &=(5\times 3)^6\\ &=15^6 \end{aligned}$
        c.  $\begin{aligned} (p^5q^2)^5 &=p^{(5)(5)}q^{(2)(5)}\\ &=p^{25}q^{10} \end{aligned}$
        d.  $\begin{aligned} (p^4q^4)^6 &=(pq)^{(4)(6)}\\ &=(pq)^{24} \\ &=p^{24}q^{24} \end{aligned}$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  $\begin{aligned} (10^3 \times 10^4)^2 &=(10^{3+4})^2\\ &=10^{(7)(2)} \\ &=10^{14} \end{aligned}$
        b.  $\begin{aligned} 4^{15}\times 25^{15} &=(4\times 25)^{15}\\ &=(100)^{15}\\ &=(10^2)^{15}\\ &=10^{30} \end{aligned}$
        c.  $\begin{aligned} (10^2\div 10)^5 &=(10^{(2-1)})^5\\ &=10^5 \end{aligned}$
        d.  $\begin{aligned} 20^5\times 5^8\times 2^3 &=(2\times10)^5 \times 5^8 \times 2^3\\ &=2^5\times 10^5\times 5^8\times 2^3\\ &=2^{5+3}\times 5^8 \times 10^5\\ &=2^8\times 5^8 \times 10^5\\ &=10^8\times 10^5\\ &=10^{13} \end{aligned}$
        e.  $\begin{aligned} 25^{14}\times 5^2 \times 2^{30} &=(5\times 5)^{14} \times 5^2 \times 2^{30}\\ &=5^{14}\times 5^{14}\times 5^2 \times 2^{30}\\ &=5^{14+14+2}\times 2^{30}\\ &=5^{30}2^{30}\\ &=10^{30} \end{aligned}$
