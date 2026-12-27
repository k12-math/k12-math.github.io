---
title: "Modelling Exponential Behaviour"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/204"
course: "Advanced Functions and Pre-Calculus"
---

# Modelling Exponential Behaviour

## Lesson Part 1

### Introduction

Exponential functions are closely related to geometric sequences. That is, sequences of the form

$$
a, ar, ar^2, ar^3, \dots, ar^{n - 1}, \dots
$$

in which the ratio of any term to its preceding term is a non-zero constant.

$$
\frac{t_{n+1}}{t_n} = r, r \neq 0, n \ge 1, n \in \mathbb{Z}
$$

An exponential function can be used to model a wide variety of real-life situations; from financial growth of investments to depreciation in the value of a vehicle; from population growth to radioactive decay.

### In This Module

<!-- -->

-   We will explore various applications of the exponential function and solve related problems.

### Examples

Let's consider the following situation.

#### Example 1

An unstable element Fermium-$253$ ($^{253}$Fm) has a half-life of $3$ days.

The mass $M$, in milligrams, of a given amount of $^{253}$Fm remaining after $t$ days is modelled by the given table.

Determine the equation of a function that models this relationship.

|   |   |
| --- | --- |
| $t$ (days) | $M$ (mg) |
| $0$ | $1000$ |
| $3$ | $500$ |
| $6$ | $250$ |
| $9$ | $125$ |
| $12$ | $62.5$ |
| $15$ | $31.25$ |
| $18$ | $15.625$ |

??? success "Solution"

    First off, half-life is the time required for a quantity to decrease to half its original amount.

    Half-life is used to measure decay when working with radioactive substances in nuclear physics and chemistry.

    If we consider the graph associated with the given table, the function to model this data appears to be a decreasing exponential function (with the value of the base between $0$ and $1$).

    ![The mass of a given amount of Fermium in milligrams plotted against time, t, in days.](../../../assets/cemc/advanced-functions-and-pre-calculus/b5b01e8e-example1.png)

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $t$ (days) | $M$ (mg) | $1^{st}$ Difference<br> $\Delta M$ | $2^{nd}$ Difference<br> $\Delta^2 M$ |
    | $0$ | $1000$ | $500-1000$<br> $=-500$ | $-250-(-500)$<br> $=250$ |
    | $3$ | $500$ | $-250$ | $125$ |
    | $6$ | $250$ | $-125$ | $62.5$ |
    | $9$ | $125$ | $-62.5$ | $31.25$ |
    | $12$ | $62.5$ | $-31.25$ | $15.625$ |
    | $15$ | $31.25$ | $-15.625$ |   |
    | $18$ | $15.625$ |   |   |

    When working with polynomial functions, we first used finite differences to help us identify a relationship, given a table of values.

    If the first differences were constant, the relation was linear, second differences constant, a quadratic, and so on. Let's consider the finite differences of this data.

    It is apparent from the finite differences table that this data cannot be modelled by a polynomial function. A constant $n^{\text{th}}$ difference cannot be obtained.

    The $1^{\text{st}}$ differences are not constant, but are related by a factor of $\frac{1}{2}$; for instance, $-250$ is $\frac{1}{2}$ of $-500$.

    This same relationship occurs with the $2^{\text{nd}}$ differences and the values of the mass, $M$.

    |   |   |   |
    | --- | --- | --- |
    | $t$ (days) | $M$ (mg) | Ratio |
    | $0$ | $1000$ | $\frac{M(3)}{M(0)} = \frac{500}{1000} = \frac{1}{2}$ |
    | $3$ | $500$ | $\frac{M(6)}{M(3)} = \frac{250}{500} = \frac{1}{2}$ |
    | $6$ | $250$ | $\frac{1}{2}$ |
    | $9$ | $125$ | $\frac{1}{2}$ |
    | $12$ | $62.5$ | $\frac{1}{2}$ |
    | $15$ | $31.25$ | $\frac{1}{2}$ |
    | $18$ | $15.625$ |   |

    As mentioned earlier, exponential functions are closely connected to geometric sequences.

    In this relationship, the ratio of consecutive values of $M$ in the table is constant.

    That is, $\dfrac{M(3)}{M(0)}=\dfrac{M(6)}{M(3)}=\dfrac{M(9)}{M(6)}$ and so on.

    This will happen for exponential behaviour when the change in the independent variable is constant. In this case, $\Delta{t} = 3$.

    This common ratio of $\frac{1}{2}$ is also present within the set of first differences and second differences. The occurrence of a common ratio is a way of identifying exponential behaviour.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $t$ (days) | $M$ (mg) | $1^{st}$ Difference $\Delta M$ | $2^{nd}$ Difference $\Delta^2 M$ |
    | $0$ | $1000$ | $-500$ | $250$ |
    | $3$ | $500$ | $-250$ | $125$ |
    | $6$ | $250$ | $-125$ | $62.5$ |
    | $9$ | $125$ | $-62.5$ | $31.25$ |
    | $12$ | $62.5$ | $-31.25$ | $15.625$ |
    | $15$ | $31.25$ | $-15.625$ |   |
    | $18$ | $15.625$ |   |   |

    The common ratio $\frac{1}{2}$ provides us with the base of the exponential function used to model this data.

    To determine the equation we begin with the general form of the exponential function having base $\frac{1}{2}$.

    $$
    y = \left( \frac{1}{2} \right)^x \rightarrow y = \textcolor{BrickRed}{a} \left( \frac{1}{2} \right)^{\textcolor{NavyBlue}{b}(x - \textcolor{Mulberry}{h})} + \textcolor{Violet}{k}
    $$

    ![The mass of a given amount of Fermium in milligrams plotted against time, t, in days.](../../../assets/cemc/advanced-functions-and-pre-calculus/b5b01e8e-example1.png)

    The horizontal asymptote in this stuation is $M = 0$ since $M \rightarrow 0$ as $t \rightarrow \infty$.

    Therefore, there is no vertical translation of the function $y = \left( \frac{1}{2} \right)^x$ and so $\textcolor{Violet}{k} = 0$.

    A horizontal translation will not affect the shape of the exponential graph and can be converted to a vertical stretch, as demonstrated in an earlier module.

    Therefore, we let $\textcolor{Mulberry}{h} = 0$ and consider only the vertical and horizontal stretch factors to define this function.

    The equation to model this data can thus be determined using $M(t) = a \left( \frac{1}{2} \right)^{bt}$ where $t \ge 0$ is the time in days.

    The initial mass of the substance, denoted $M_0$, is $1000 \text{ mg}$, so $M(0) = 1000$.

    Using this, we can solve for $a$.

    $$
    \begin{align*} 1000 &= a\left(\tfrac{1}{2}\right)^{b(0)} \\ \therefore a &= 1000 \end{align*}
    $$

    Using $M(3) = 500$, from the table of value, we can solve for $b$.

    $$
    \begin{align*} 500 &= 1000\left(\tfrac{1}{2}\right)^{b(3)} \\ \tfrac{1}{2} &= \left(\tfrac{1}{2}\right)^{3b} \end{align*}
    $$

    Therefore,

    $$
    \begin{align*} 3b &= 1 \\ b &= \tfrac{1}{3} \end{align*}
    $$

    Thus,

    $$
    M(t) = 1000\left(\frac{1}{2}\right)^{\frac{t}{3}}, t \ge 0
    $$

## Lesson Part 2

### In General

For half-life in general, the quantity of a substance, $M$, remaining after time $t$, is given by

$$
M = M_0\left(\frac{1}{2}\right)^{\frac{t}{H}}
$$

where $M_0$ is the initial amount and $H$ is the half-life of the substance.

**Note:** Time $t$ must be expressed in the same units as $H$.

Similarly, biologists work with a doubling period when describing the growth of cells in a petri dish.

A doubling period is understood as the time required for the population to double.

In this situation, the population $P$ after time $t$ is given by

$$
P = P_0(2)^{\frac{t}{D}}
$$

where $P_0$ is the initial population and $D$ is the doubling period (in the same units as $t$ ).

In general, if a quantity $Q$ is multiplied by a factor $r$, over every constant period of time $T$, then

$$
Q(t) = Q_0(r)^{\frac{t}{T}}
$$

where $Q_0$ is the initial quantity (i.e. $Q_0=Q(0)$) and $t$ is the time measured in the same units as $T$.

$Q$ is increasing when $r \gt 1$ ($r$ is the growth factor) and decreasing when $0 \lt r \lt 1$ ($r$ is the decay factor).

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Examples

$$
Q(t) = Q_0(r)^{\frac{t}{T}}
$$

Using this general equation, model the following situation and solve the problem.

#### Example 2

At a certain temperature, the population of a yeast culture doubles every one and a half hours.

Determine the population after $45$ minutes if the initial population of the culture is $150$ cells.

??? success "Solution"

    The initial population of yeast cells is $150$. Thus, $Q_0 = 150$ cells.

    The doubling period is an hour and a half. Thus, $T=1.5$ hours.

    The population, $Q$, after $t$ hours, is given by

    $$
    Q(t)=150(2)^{\frac{t}{1.5}}
    $$

    The population after $45$ minutes $\left(t = \frac{45}{60} \ \text{h} = 0.75 \ \text{h}\right)$ is

    $$
    Q(0.75)=150(2)^{\frac{0.75}{1.5}} \approx 212
    $$

    Therefore, the population of yeast cells after $45$ minutes will be approximately $212$ cells.

    **Note:** We could have worked with time, $t$, in minutes to solve this problem. In this case, the doubling period, $T$, is $90$ minutes and time, $t$, is $45$ minutes.

    $$
    Q(45)=150(2)^{\frac{45}{90}} \approx 212
    $$

    We have explored both exponential growth population doubling and decay half-life in science. Now let's consider the financial side of growth and decay.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 3

$\$3000$ is invested in a bond that pays $4\%$ per annum, compounded semi-annually.

Model this situation with an exponential function and determine the value of the investment after $10$ years.

??? success "Solution"

    Compound interest is interest paid on both the investment amount and any interest previously earned.

    An interest rate of $4\%$ per year compounded semi-annually means that interest will accumulate at $2\%$ every half year.

    Let's create a table of values to observe the growth of this investment.

    Your original investment is $\$3 000$.

    After $6$ months, the value of the investment will be the original amount, $\$3 000$, plus the interest earned, $\$3 000(0.02)$.

    Factoring $\$3 000$ from each term, we have $\$3000 + \$3000(0.02) = \$3 000(1.02) = \$3 060$. The factor, $1.02$ makes up $100\%$ of the value plus $2\%$ more.

    At the end of the next $6$ months, the accumulated amount will be the amount after the first $6$ months, $\$3060$, plus the interest earned on from this amount over the next $6$ months, $\$3060(0.02)$.

    $$
    \$3060(1.02) = \$3 000(1.02)(1.02)
    $$

    This pattern continues, as shown in the table.

    |   |   |
    | --- | --- |
    | $t$ (years) | $\;$Amount ($\$$) |
    | $0$ | $\;3000$ |
    | $0.5$ | $\;3000+3000(0.02) =3000(1.02)=3060$ |
    | $1$ | $\;3000(1.02)(1.02) =3000(1.02)^2=3121.20$ |
    | $1.5$ | $\;3000(1.02)^2(1.02) =3000(1.02)^3 \approx 3183.62$ |
    | $2$ | $\;3000(1.02)^3(1.02) =3000(1.02)^4 \approx 3247.30$ |

    We can see the exponential growth factor is $1.02$, applied to the amount every half year.

    Using the general formula $Q(t) = Q_0(r)^{\frac{t}{T}}$, we have

    $$
    \begin{align*} Q(t) &= 3000(1.02)^{\frac{t}{1/2}} \\ Q(t) &= 3000(1.02)^{2t}, t \geq 0 \end{align*}
    $$

    where $Q$ is the value of the investment after $t$ years.

    The value of the investment after $10$ years ($20$ compound periods) is approximately $\$4457.84$, found by

    $$
    Q(10) = 3000(1.02)^{\textcolor{BrickRed}{2(10)}} \approx 4457.84
    $$

    In general, the formula for calculating the accumulated amount, $A$, of an investment is $A = P( 1 + i )^n$ where $P$ is the principal (initial) amount invested, $i$ is the interest rate per compound period, and $n$ is the number of compound periods.

    In this previous example, the exponent $20$, which is given by $2$ times “the number of years,” is in fact the number of compound periods in $10$ years.

#### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 4

A sum of money is invested at $5\%$ compounded monthly. After five years, the investment is worth $\$4491.75$.

Determine the amount invested.

??? success "Solution"

    **1.** Using $Q(t) = Q_0(r)^{\frac{t}{T}}$

    We know

    $$
    \begin{align*} Q &= 4491.75 \\ r &= 1 + \frac{0.05}{12} \\ T &= 1 \text{ month}, t = 60 \text{ months} \\ Q_0 &= \ ? \\ \\ 4491.75 &= Q_0\left(1 + \frac{0.05}{12} \right)^{\frac{60}{1}} \\ Q_0 &= \frac{4491.75}{\left(1 + \tfrac{0.05}{12}\right)^{60}} \\ Q_0 &\approx 3500.00 \end{align*}
    $$

    **2.** Using $A = P( 1 + i )^n$

    We know

    $$
    \begin{align*} A &= 4491.75 \\ i &= \frac{0.05}{12} \\ n &= 5 \times 12 = 60 \text{ months} \\ P &= \ ? \\ \\ 4491.75 &= P\left(1 + \frac{0.05}{12} \right)^{60} \\ P &= \frac{4491.75}{\left(1 + \tfrac{0.05}{12}\right)^{60}} \\ P &\approx 3500.00 \end{align*}
    $$

    Therefore, the original amount invested was approximately $\$3500$.

    The two solutions presented here allow you to compare an approach using the general exponential formula with the solution using the compound interest formula. Take a moment to review these solutions.

## Lesson Part 3

### Examples

#### Example 5

A speedboat is purchased for $\$ 45\,000$ and sold eight years later for $\$ 20\,000$.

Determine the average rate of depreciation per year on the value of the boat.

??? success "Solution"

    The value (in $\$$) of the boat, $V$, is given by $V = V_0(r)^{\frac{t}{T}}$ where $V_0$ is the original value and $r$ is the decay factor.

    We can select an appropriate letter of the alphabet to represent the quantity modelled. Here, $V$ is used to represent value.

    We are given the value remaining, $V = \$ 20\,000$, the initial value, $V_0 = \$ 45\,000$, and the time, $t = 8 \text{ years}$.

    $T = 1$ since we are asked to find the rate of depreciation per year.

    We substitute these values into the formula, and solve for $r$.

    $$
    \begin{align*} 20~000 &= 45~000(r)^8 \\ r^8 &= \frac{20~000}{45~000} \\ r &= \sqrt[8]{\frac{4}{9}},~ r \gt 0 \\ r &\approx 0.9036 \end{align*}
    $$

    Since the boat retains approximately $0.9036$ or $90.36\%$ of its value each year, then the rate of depreciation is given by

    $$
    1-0.9036 = 0.0964
    $$

    The average annual rate of depreciation was approximately $9.64\%$.

#### Example 6

The quantity of a certain drug in the bloodstream decreases by $25\%$ each hour. The drug needs to be re-administered when the quantity level in the blood is about $10\%$ of the original amount dispensed. How often should the drug be administered?

??? success "Solution"

    We can model the percentage of the drug in the bloodstream, $P$, using the general equation

    $$
    P = P_0(r)^{\frac{t}{T}}
    $$

    Since

    $$
    P_0 = 100\%
    $$

    $$
    r = 1 - 0.25 = 0.75
    $$

    $$
    T = 1 ~ h
    $$

    Then

    $$
    P = 100(0.75)^t
    $$

    To determine when the concentration level is $10\%$ of the initial amount, we set $P = 10$ and solve.

    $$
    \begin{align*} P &= 100(0.75)^t \\ 10 &= 100(0.75)^t \\ 0.1 &= (0.75)^t \end{align*}
    $$

    Using a systematic trial and error,

    $$
    \begin{align*} (0.75)^5 &\approx 0.23720 \\ (0.75)^7 &\approx 0.13348 \\ (0.75)^8 &\approx 0.10011 \\ (0.75)^{8.1} &\approx 0.09727 \end{align*}
    $$

    Thus, the drug should be administered every $8$ hours.

    In this last example, we needed to solve for a variable found in the exponent. In this situation, a trial-and-error method can be used, as shown here, or graphing technology can be used, as discussed in the last module.

    Later in this unit, we will use logarithms to solve for the variable when it appears in the exponent.

### Summary

<!-- -->

-   Real world applications involving exponential growth or decay can be modelled using

    $$
    Q(t) = Q_0(r)^{\frac{t}{T}}
    $$

    where $Q$ is the quantity remaining after time $t$, $Q_0$ is the initial quantity, and $T$ is the growth/decay period measured in the same units as $t$. $Q$ increases exponentially when $r \gt 1$ $r$ is the growth factor and decreases exponentially when $0 \lt r \lt 1$ $r$ is the decay factor.

-   Formulas have been developed for half-life and doubling period problems and for investment growth using a general exponential model, $y = a(c^{bx})$. These formulas can be used to simplify the process.

| **Growth** | **Decay** |
| --- | --- |
| $y = a( 1 + i )^x$, where $i$ is the rate of growth/increase | $y = a( 1 - d )^x$, where $d$ is the rate of decay/decrease |
| $P = P_0(2)^{\frac{t}{D}}$, where $P_0$ is the initial population and $D$ is the doubling period in the same units as time $t$ | $M = M_0\left(\frac{1}{2}\right)^{\frac{t}{H}}$, where $H_0$ is the initial amount and $H$ is the half-life of the substance in the same units as time $t$ |
| The accumulated amount, $A$, of an investment is determined by $A = P( 1 + i )^n$, where $P$ is the principal amount invested, $i$ is the interest rate per compound period and $n$ is the number of compound periods. | The depreciated value, $V$, of an item after $t$ years is determined by $V = V_0( 1 - d )^t$, where $V_0$ is the initial value and $d$ is the annual rate of depreciation. |

<!-- -->

-   If a change in the independent variable, $\Delta{x}$, is constant and the ratio of consecutive values of the dependent variable, $\frac{f(x+\Delta{x})}{f(x)}$, is constant, then the data models exponential growth or decay.

## Exercises

1.  The population of a remote town is declining due to a number of economic factors. Based on data collected from $2008$ to $2014$ it was determined that the function $P(t) = 9430(0.964)^t$ could be used to model the population of the town, where $t$ is the number of years since data was first collected.

    <!-- -->

    a.  Explain the significance of the numbers $9430$ and $0.964$ found in the equation.
    b.  Using the model, predict the population of the town in $2025$.

2.  Scientists monitor an unstable element over several days. The table below shows the mass, $M$, in milligrams, over $t$ days. Determine an equation of an exponential function, $M(t)=a(r^{bt})$, to model this data.

    |   |   |
    | --- | --- |
    | $t$ (days) | $M$ (mg) |
    | $0$ | $1200$ |
    | $5$ | $900$ |
    | $10$ | $675$ |
    | $15$ | $506.25$ |

3.  The population of the city of Miniville was $70~000$ in $2004$. Its population has grown, and is expected to continue to grow, at a rate of $3\%$ each year.

    <!-- -->

    a.  Determine an equation to model the population, $P$, in terms of $t$, the number of years since $2004$.
    b.  What was the population in $1999$?
    c.  Predict the population of the city in $2030$.

4.  Cameron would like to invest $\$1000$ for the next three and a half years. He is considering two different investment alternatives:

    <!-- -->

    -   Option 1: $3.2\%$ per annum, compounded quarterly
    -   Option 2: $2.7\%$ per annum, compounded monthly

    Determine the amount of interest earned with each option.

5.  A utility tractor sells for $\$ 35~000$. It is expected that the value of the tractor will depreciate by $14\%$ each year.

    <!-- -->

    a.  Determine an equation to model the value of the tractor, $V$, in terms of the number of years, $t$, since it was purchased.
    b.  Estimate the value of the tractor when it is $6$ years old. Round your answer to the nearest dollar.

6.  Strontium-$90$, $^{90}\text{Sr}$, has a half life of $29$ years.

    <!-- -->

    a.  If $42.5$ grams remain after $50$ years, what is the initial mass of $^{90}Sr$, to the nearest gram?
    b.  How long will it take for $180$ grams of the substance to decay to $11.25$ grams?

7.  The colouring of dark blue jeans fades with repeated washing. Suppose that a pair of jeans loses $1.8\%$ of its colouring after each wash.

    <!-- -->

    a.  Determine an equation to model the percentage of colour, $P$, remaining after $w$ washes.
    b.  After $45$ washes, what percentage of the original colour has been washed out of the jean?

8.  When light passes through ice, its intensity is reduced by $4.5\%$ for every centimetre of thickness. What thickness of ice, to the nearest centimetre, would cause the intensity of light to be reduced by $60\%$?

9.  Determine the interest rate required to triple the amount of an investment in $10$ years if the interest is compounded quarterly. Express the answer as a percentage rounded to two decimal places.

10. A biologist is studying and comparing the behaviour to two different bacterial strands, $A$ and $B$. She notices bacteria $A$ cells multiply four fold every $25$ minutes. Initially, a study sample of bacteria $B$ had twice as many cells as a sample of bacteria $A$. After two and a half hours the number of cells in both samples was the same. What is the doubling period of bacteria $B$?

??? success "Answers"

    1.  <!-- -->

        a.  Initial population in $2008$, when data was first collected, was $9430$. The population of the town is decreasing at a rate of $3.6\%$ per year.
        b.  $5056$ people

    2.  Answers may vary. $M(t) = 1200\left(\frac{3}{4}\right)^\frac{t}{5}$

    3.  <!-- -->

        a.  $P(t)=70000(1.03)^t$
        b.  $60 \ 382$ people
        c.  $150 \ 961$ people

    4.  Option 1: $\$118.01$; Option 2: $\$98.99$

    5.  <!-- -->

        a.  $V=35000(0.86)^t$
        b.  $\$14160$

    6.  <!-- -->

        a.  $140$ g
        b.  $116$ years

    7.  <!-- -->

        a.  $P = 100(0.982)^w$
        b.  After $45$ washes, $56\%$ of the colour has been washed out.

    8.  $20$ cm

    9.  $11.14\%$ per annum, compounded quarterly.

    10. $13.6$ minutes

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Since $\frac{900}{1200} = \frac{675}{900}=\frac{506.26}{625}=0.75$, then $r=0.75$ or $\frac{3}{4}$. The initial mass is given by $M(0)=a$ thus, $a=1200$.

        Substitute $(5,900)$ into $M(t)=1200\left(\frac{3}{4}\right)^{bt}$ to determine $b$.

        $$
        \begin{align*} 900 &= 1200\left(\frac{3}{4}\right)^{5b} \\ \frac{900}{1200} &= \left(\frac{3}{4}\right)^{5b} \\ \frac{3}{4} &= \left(\frac{3}{4}\right)^{5b} \end{align*}
        $$

        so $b=\frac{1}{5}$ (Note: $\Delta{t} = 5$). Therefore, $M(t)=1200\left(\frac{3}{4}\right)^\frac{t}{5}$.

    3.  There is no solution provided for this question.

    4.  We can use the compound interest formula $A=P(1+i)^n$, where $A$ is the accumulated amount, $P$ is the principal or initial amount invested, $i$ is the interest rate per compound period, and $n$ is the number of compound periods, to determine the value of each investment after $3.5$ years.

        <!-- -->

        -   Option 1: $A = 1000(1+\frac{0.032}{4})^{4(3.5)}=1000(1.008)^{14}=1118.01$

            Interest earned: $\$ 1118.01 - \$ 1000 = \$ 118.01$

        -   Option 2: $A = 1000(1+\frac{0.027}{12})^{12(3.5)}=1000(1.00225)^{42}=1098.99$

            Interest earned: $\$ 1098.99 - \$ 1000 = \$ 98.99$

        Therefore, option 1 earns $\$ 118.01$ in interest and option 2 earns $\$ 98.99$ in interest.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  To model $M$, the mass in grams of Strontium-$90$ remaining after $t$ years, we can use $M=M_0\left(\frac{1}{2}\right)^{\frac{t}{H}}$, where $M_0$ is the initial mass and $H$ is the half-life in years.

            If $42.5$ grams remain after $50$ years, then

            $$
            \begin{align*} 42.5 &= M_0 \left(\frac{1}{2}\right)^{\frac{50}{29}} \\ M_0 &= \dfrac{42.5}{\left(\frac{1}{2}\right)^{\frac{50}{29}}} \\ M_0 &\approx 140.413 \\ \end{align*}
            $$

            Therefore, the initial mass of $^{90}\text{Sr}$ was approximately $140$ grams.

        b.  Using $M=M_0\left( \frac{1}{2} \right)^{\frac{t}{29}}$, where $M_0 = 180~\text{g}$ and $M = 11.25~\text{g}$, we have

            $$
            \begin{align*} 11.25 &= 180\left(\frac{1}{2}\right)^{\frac{t}{29}} \\ \frac{11.25}{180} &= \left(\frac{1}{2}\right)^{\frac{t}{29}} \\ \frac{1}{16} &= \left(\frac{1}{2}\right)^{\frac{t}{29}} \\ \left(\frac{1}{2}\right)^4 &= \left(\frac{1}{2}\right)^{\frac{t}{29}} \\ \therefore \frac{t}{29} &= 4 \\ t &= 116 \end{align*}
            $$

            Therefore, it would take $116$ years for $180$ grams of the substance to decay to $11.25$ grams.

    7.  There is no solution provided for this question.

    8.  To model the percent of light, $P$, which penetrates $n$ centimetres of ice, we can use $P=P_0(1-d)^n$, where the initial percent $P_0$ is $100\%$ and the rate of decrease, $d$, is $0.045$.

        We have $P = 100(1-0.045)^n = 100(0.955)^n$.

        If the intensity of light is reduced by $60\%$, then $40\%$ of the light has penetrated the ice. Thus $P=40$, giving $40 = 100(0.955)^n$.

        We must solve $(0.955)^n = 0.4$. By trial and error,

        $$
        \begin{align*} (0.955)^{10} \approx 0.613 \\ (0.955)^{15} \approx 0.501 \\ (0.955)^{20} \approx 0.398 \\ (0.955)^{19} \approx 0.417 \end{align*}
        $$

        Therefore, approximately $20$ cm of ice (to the nearest centimetre) would reduce the intensity of light by $60\%$.

    9.  There is no solution provided for this question.

    10. Let $A_0$ and $B_0$ be the initial number of cells in the study sample of bacteria $A$ and $B$ respectively.

        The number of cells of bacteria $A$ present after $2\frac{1}{2}$ hours ($150$ minutes) is given by:

        $$
        A(150) = A_0\left(4^\frac{150}{25}\right) = A_0\left(4^6\right)
        $$

        The number of cells of bacteria $B$ present after $2\frac{1}{2}$ hours is given by:

        $$
        B(150) = B_0 \left( 2^\frac{150}{H} \right)
        $$

        where $H$ is the doubling period in minutes of bacteria $B$.

        We know that $A(150)=B(150)$, so $A_0\left(4^6\right)=B_0\left(2^\frac{150}{H}\right)$. However, $B_0 = 2A_0$, therefore

        $$
        \begin{align*} A_0 \left( 4^6 \right) &= 2A_0 \left(2^\frac{150}{H}\right) \\ \left(2^2\right)^6 &= 2\left(2^\frac{150}{H}\right) \\ \frac{2^{12}}{2} &= 2^\frac{150}{H} \\ 2^{11} &= 2^\frac{150}{H} \\ \therefore \frac{150}{H} &= 11 \\ H &\approx 13.6 \end{align*}
        $$

        Therefore, the doubling period of bacteria $B$ is approximately $13.6$ minutes.
