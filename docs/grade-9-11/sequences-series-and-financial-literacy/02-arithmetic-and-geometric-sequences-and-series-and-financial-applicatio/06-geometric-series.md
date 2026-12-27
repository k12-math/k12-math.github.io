---
title: "Lesson 6: Geometric Series"
source: "https://courseware.cemc.uwaterloo.ca/45/157/assignments/1213"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 6: Geometric Series

## Let's Start Thinking

### A Computer Virus

In a previous lesson, you may have seen an example that dealt with the spread of a computer virus.

[:material-image-outline: Figure: A computer virus can be spread computer to computer. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-06/SS2-06-P1/ComputerVirusInfect.svg){ .figure-link }

<small>Source: Computer Virus - bagotaj/iStock/Getty Images</small>

The number of newly infected computers in one iteration of the virus was a multiple of the number of computers infected in the previous iteration:

<!-- -->

-   Represented by a particular term in a geometric sequence.

However, it is possibly even more important to consider the total number of computers infected after a particular iteration:

<!-- -->

-   In this case, we would need to add the terms in the geometric sequence up to that iteration.

It turns out that in many applications it is more interesting to consider sum of the terms in a geometric sequence rather than just the individual terms themselves. In this lesson, we will be exploring these sums, known as geometric series, in more detail.

!!! abstract "Lesson goals"

    <!-- -->

    -   Define a geometric series.
    -   Derive a formula for the sum of the first $n$ terms in a geometric series ($S_n$) and use this formula to calculate sums of given geometric series.
    -   Solve problems involving the application of geometric series.

### Try This

A computer virus infects two computers in its first iteration. In each subsequent iteration, the previously infected computers infect three more computers.

[:material-image-outline: Figure: A computer virus infecting two computers at first and spreading to other computers with each iteration. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-06/SS2-06-P1/Try-this-virus.svg){ .figure-link }

<small>Source: Computer Virus - bagotaj/iStock/Getty Images</small>

After the $20$<sup>th</sup> iteration, how many computers have been infected in total?

## Deriving the Formula for a Geometric Series

### What Is a Geometric Series?

!!! info ""

    Recall

    A geometric sequence is a sequence in which each term after the first term is obtained by multiplying the previous term by a constant, $r$, called the common ratio.

    If $t_1=a$, the terms of a geometric sequence are $a,~ar,~ar^2,~ar^3,~ar^4, \dots$

    The general term (i.e., the $n$<sup>th</sup> term) of a geometric sequence is $t_n=ar^{n-1}$.

!!! info ""

    A geometric series is the sum of the terms of a geometric sequence. That is, it is the sum of a series of terms where the ratio between pairs of consecutive terms is a constant, $r$.

    If the first term of the series is $t_1=a$, the rest of the series can be written as:

    $S=a + ar + ar^2 + ar^3 + ar^4+ \cdots$

For example,

$1000,~200,~40,~8,\ldots$ is a geometric sequence with $a=1000$, $r=\dfrac15$.

So,

$1000+200+40+8+\cdots$ is a geometric series with $a=1000$, $r=\dfrac15$.

In both the sequence and the series, each term (after the first) can be obtained by multiplying the previous term by $\dfrac15$.

While a geometric sequence (and series) may contain an infinite number of terms, it is possible to evaluate the sum of the first $n$ terms in the series. This is known as a partial sum.

!!! info ""

    The notation $S_n$, for $n \in \mathbb{N}$ (i.e., $n$ is a natural number), can be used to represent the sum of the first $n$ terms of a geometric series.

    $\begin{aligned} S_n &= t_1+t_2+t_3+t_4+\cdots+t_{n-1}+t_n \\ &=a+ar+ar^2+ar^3+\cdots+ar^{n-2}+ar^{n-1} \end{aligned}$

### Example 1

!!! info ""

    Find $S_4$ for the geometric series with $a=1$, $r=-3$.

??? success "Solution"

    This is a series where the first term is $t_1=1$ (since $a$ represents the first term in the series). Since $r=-3$, the common ratio is $-3$ and each subsequent term is $-3$ times the previous term.

    For $S_4$, we need to sum the first four terms.

    So,

    $S_4=1+(-3)+9+(-27)$

    This is more typically written as $S_4=1-3+9-27$ and evaluates to $S_4=-20$.

    This type of question is fairly straightforward to answer for a small number of terms; however, it becomes more time consuming for a larger number of terms.

    Next, we will develop a formula that allows us to calculate the sum of the first $n$ terms of a geometric series, without having to add each of the terms individually.

### Example 2

!!! info ""

    Find the sum of the first $10$ terms in the geometric series with $t_n=3(2)^{n-1}$.

??? success "Solution"

    In other words, we need to find $S_{10}$. We could calculate the sum directly by adding the first $10$ terms of the series.\
    We know from the general term that $a=3$ and $r=2$.

    So the sum $S_{10}$ begins with $3$, and then adds following terms by doubling the previous term until there $10$ terms in total ending in $1536$.

    $$
    S_{10}=3+6+12+24+48+96+192+384+768+1536 \tag{1}
    $$

    This would be easy enough to add, especially with a calculator. However there's a bit of a shortcut we can take. Let's take this equation we just developed for $S_{10}$ and call it Equation $1$.

    Then multiply it by the common ratio, $2$, and call the result equation $2$. Every term on both the left and right side of the equation is doubled.

    $$
    \begin{align*} 2S_{10}&=2(3+6+12+24+48+96+192+384+768+1536) \\ &=6+12+24+48+96+192+384+768+1536+3072 \tag{2} \end{align*}
    $$

    If we align equation $2$ on top of Equation $1$, we notice that $2S_{10}$ and $S_{10}$ contain many of the same terms. So if we subtract Equation $1$ from Equation $2$, almost all of these terms will cancel out.

    Let's perform the subtraction now.

    $$
    \begin{align*} 2S_{10}&=\hspace{24px}6+12+24+48+96+192+384+768+1536+3072 \tag{2} \\ S_{10}&=3+6+12+24+48+96+192+384+768+1536 \tag{1} \\ \hline 2S_{10}- S_{10}&\;=3072-3 \tag{2)-(1} \\ S_{10}& \;=3069 \end{align*}
    $$

    On the left side, we have $2S_{10}-S_{10}$ and on the right side the only terms that do not cancel out are $3072$ and $3$ is subtracted from it. This simplifies to $S_{10}=3069$ .

    Although this method may not have been any faster than simply adding the $10$ terms together, it does give us an idea of how to find a general formula for the sum of the terms in any geometric series.

### Deriving a Formula for $S_n$

For a geometric series $S_n$, the sum of the first $n$ terms is given by:

$$
S_n=a+ar+ar^2+ar^3+\cdots+ar^{n-2}+ar^{n-1} \tag{1}
$$

We know that there are $n$ terms in the sum, since $a$ represents term 1 and $ar^{n-1}$ represents term $n$. As we did in the numerical example, we can multiply both sides of this equation by the same common ratio, $r$. This affects each term. So we're left with the following:

$$
\begin{align*} rS_n&=r(a+ar+ar^2+ar^3+\cdots+ar^{n-2}+ar^{n-1}) \\ &= ar + ar^2 + ar^3 + ar^4 + \cdots +ar^{n-1} + ar^n \tag{2} \end{align*}
$$

The exponent on $r$ is increased by $1$ on each of the terms. $rS_n$ and $S_n$ have lots of terms in common. So if we subtract the two, most of terms will cancel out.

$$
\begin{align*} rS_n &= \hspace{25px} ar + ar^2 + ar^3 + \cdots +ar^{n-1} + ar^n \tag{2} \\ S_n&=a+ar+ar^2+ar^3+\cdots+ar^{n-1} \tag{1}\\ \hline rS_n-S_n&=ar^{n}-a \tag{2)-(1} \end{align*}
$$

Common factor $S_n$ from the terms on the left side and common factor $a$ from the terms on the right hand side.

**$\begin{aligned} rS_n-S_n&=ar^n-a \\ S_n(r-1)& = a(r^n-1) \\ \end{aligned}$**

Then, divide both sides by $(r-1)$ to isolate $S_n$ to get the following result.

**$\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1} \end{aligned}$**

Because we can't divide by $0$, $r$ can't equal $1$.

Another way to write this formula is to keep the numerator in expanded form instead of factoring out $a$.

$\begin{aligned} S_n&= \dfrac{ar^n-a}{r-1} \\ \end{aligned}$

Since $ar^n$ is actually $t_{n+1}$ and $a$ is $t_1$, we can rewrite $S_n$ as follows:

$\begin{aligned} S_n &= \dfrac{t_{n+1}-t_1}{r-1} \end{aligned}$

where $r \ne 1$.

If $r$ doesn't equal $1$, the terms in the series are all the same number. And so the formula for an arithmetic series can be used instead.

### A Formula for $S_n$

!!! info ""

    To recap, the sum of the first $n$ terms in a geometric series is given by \
    $S_n=\dfrac{a(r^n-1)}{r-1}$or $S_n=\dfrac{t_{n+1}-t_1}{r-1}$, where $r \ne 1$.

We can check that this formula is consistent with the numerical example we just calculated.

**Check:** For the geometric series with $t_n=3(2)^{n-1}$, we found $S_{10}=3069$.

Using the formula and substituting $a=3$, $r=2$, $n=10$:

$\begin{aligned} S_{n} &=\frac{a\left(r^{n}-1\right)}{r-1} \\ S_{10} &=\frac{3\left(2^{10}-1\right)}{2-1} \\ S_{10} &=\frac{3(1024-1)}{1} \\ S_{10} &=3(1023) \\ S_{10} &=3069 \end{aligned}$

### Example 3

!!! info ""

    Find $S_7$ for the geometric series $320+160+80+\cdots$.

??? success "Solution"

    The series starts with $320$, so $a=320$. And each term is half of the previous term, so $r=\dfrac12$.

    Substitute these values into the formula for a geometric series as well as the value $n=7$.

    $\begin{aligned} S_{n} &=\frac{a\left(r^{n}-1\right)}{r-1} \\ S_{7} &=\frac{320\left(\left(\frac{1}{2}\right)^{7}-1\right)}{\frac{1}{2}-1} \\ S_{7} &=\frac{320\left(\frac{1}{128}-1\right)}{-\frac{1}{2}} \\ S_{7} &=\frac{320\left(-\frac{127}{128}\right)}{-\frac{1}{2}} \\ S_{7} &=320\left(\frac{127}{64}\right) \\ S_{7} &=635 \end{aligned}$

    Seven terms isn't that many, so it would be possible to check this answer by coming up with the next four terms of the series and then adding them all together.

### Check Your Understanding 1

#### Question — Version 1

Find $S_7$ for the geometric series with $t_n=5(-3)^{n-1}$.

#### Answer — Version 1

$S_7=2735$

#### Feedback — Version 1

Substitute $a=5$, $r=-3$, and $n=7$ into the formula for $S_n$:

$\begin{aligned} S_{n}&=\frac{a\left(r^{n}-1\right)}{r-1}\\ S_{7}&=\frac{5\left((-3)^{7}-1\right)}{-3-1} \\ S_{7}&=\frac{5(-2188)}{-4} \\ S_{7}&=2735 \end{aligned}$

Therefore, the value of $S_7$ is $2735$.

#### Question — Version 2

Find $S_6$ for the geometric series with $3072-1536+768-\ldots$

#### Answer — Version 2

$S_6=2016$

#### Feedback — Version 2

**Step 1: Use the first two terms in the geometric series to find the value of $r$.**

$r=\dfrac{-1536}{3072}=-\dfrac{1}{2}$

**Step 2: Use the formula for $S_n$ to calculate the required sum.**

Substitute $a=3072$, $r=-\dfrac{1}{2}$, and $n=6$ into the formula for $S_n$:

$\begin{aligned} S_{n}&=\frac{a\left(r^{n}-1\right)}{r-1} \\ S_{6}&=\frac{3072\left((-\dfrac12)^{6}-1\right)}{-\dfrac12-1}\\ S_{6}&=\frac{3072(-\dfrac{63}{64})}{-\dfrac32} \\ S_{6}&=2016 \end{aligned}$

Therefore, the sum of the first $6$ terms is $2016$.

### Example 4

!!! info ""

    Find the sum of the geometric series $5-15+45-\dots +32~805$.

??? success "Solution"

    We can identify $a=5$ since that's the first term in the series. And $r=-3$ since the second and third terms are both $-3$ times the previous term. However, we don't know what $n$ is since we haven't been told how many terms are in the series.

    One way to solve this is to find $n$ using the general term, which we need if we want to use the formula **$S_n=\dfrac{a(r^n-1)}{r-1}$.**

    **Method 1: Find $n$ and use $S_n=\dfrac{a(r^n-1)}{r-1}$**

    To do this, recall that in a geometric sequence or series, term $n$ is $ar^{n-1}$.

    For this particular term:

    $t_n=5(-3)^{n-1}$

    Since we know that the last term is $t_n=32~805$, we can solve $\begin{aligned} 5(-3)^{n-1}&=32~805 \end{aligned}$to find $n$.

    First, dividing both sides by $5$ gives a single power on the left hand side.

    $\begin{aligned} 5(-3)^{n-1}&=32~805\\ (-3)^{n-1}&= 6561 \end{aligned}$

    And now we know that $(-3)^{n-1}$ has to equal $6561$.

    Solving for an exponent can be tricky. For now, our best method is just guess and check. Luckily, the base of the power is negative, and it equals a positive value. So I know that the exponent must be an even number. That limits the numbers I have to check.

    After maybe checking exponents of $2$, $4$, and $6$, I find that $(-3)^8=6561$, so $n-1=8$ or $n=9$.

    Now that we know how many terms there are, we can solve for $S_9$.

    However, let's look at another method that allows us to find the sum without knowing how many terms there are.

    The second method uses the alternate version of the geometric series formula, **$S_n=\dfrac{t_{n+1}-t_1}{r-1}$**.

    **Method 2: Use $S_n=\dfrac{t_{n+1}-t_1}{r-1}$**

    The last term in the sum is $t_n=32~805$.

    In any geometric series, $t_{n+1}$ is $rt_n$.

    So we have,

    $\begin{aligned} t_{n+1} &=r t_{n} \\ &=-3 t_{n} \\ &=-3(32805) \\ &=-98415 \end{aligned}$

    Then we can use this version of the formula,

    $\begin{aligned} S_{n} &=\frac{t_{n+1}-t_{1}}{r-1} \\ &=\frac{-98415-5}{-3-1} \\ &=\frac{-98420}{-4} \\ &=24605 \end{aligned}$

    This version of the formula allowed us to find the sum of the first $n$ terms of a geometric series without knowing how many terms there actually were.

    We didn't have to solve for $n$, which can sometimes be much more difficult than it was for this example.

### Check Your Understanding 2

#### Question

Find the sum of the geometric series $81~920+20~480+5120+\cdots+20$.

??? success "Answer"

    The sum is $109~220$.

    **Feedback**

    **Step 1: Find the value of $t_{n+1}$ using $r=0.25$ and $t_n=20$:**

    $t_{n+1}=0.25(20)=5$

    **Step 2: Substitute $t_1=81~920$, $t_{n+1}=5$, and $r=0.25$ into the formula for $S_n$:**

    $\begin{aligned} S_{n} &=\frac{t_{n+1}-t_{1}}{r-1} \\ S_{n} &=\frac{5-81~920}{0.25-1} \\ &=\frac{-81~915}{-0.75} \\ &=109~220 \end{aligned}$

    Therefore, the sum of the geometric series $81~920+20~480+5120+\ldots+20$ is $109~220$.

    It is also possible to determine ‌$a$ or ‌$r$ if you know the sum of some of the terms in a geometric series. The next examples deal with this type of problem.

### Example 5

!!! info ""

    A geometric series has $S_9=-93~746$ and $r=6$.

    <!-- -->

    a.  Determine the value of $a$.
    b.  Determine the value of $t_9$.

#### Solution — Part A

$S_n=\dfrac{a(r^n-1)}{r-1}$

Substitute $S_9=-93~746$, $n=9$, and $r=6$ and solve for $a$:

$\begin{aligned} -93~746 &= \dfrac{a(6^9-1)}{6-1}\\[5px] -93~746 &= \dfrac{a(10~077~695)}{5} \\[5px] -93~746 &= 2~015~539a \\[5px] a &=- \dfrac{93~746}{ 2~015~539} \end{aligned}$

Believe it or not, this simplifies to $a=-\dfrac2{43}$.

Therefore, a geometric series with $S_9=-93~746$ and $r=6$ has $a=-\dfrac2{43}$.

#### Solution — Part B

With $a=-\dfrac2{43}$ and $r=6$, $t_n=-\dfrac2{43}(6)^{n-1}$.

Substitute $n=9$ to find $t_9$:

$\begin{aligned} t_9 &= -\dfrac2{43}(6)^{9-1} \\[5px] &= -\dfrac2{43}(6)^{8} \\[5px] &= -\dfrac{3~359~232}{43} \end{aligned}$

It is interesting to note that this series, $-\dfrac{2}{43}-\dfrac{12}{43}-\dfrac{72}{43}- \cdots - \dfrac{3~359~232}{43}$, made up of fractions, has an integer sum: $S_9=-93~746$.

### Example 6

!!! info ""

    A geometric series has $S_3=105$ and $a=5$. Find the value of $r$.

??? success "Solution"

    It is possible to use the sum formula to solve this. However, we can also use the fact that $S_3=a+ar+ar^2$ (the sum of the first three terms).

    Substitute $a=5$ and $S_3=105$:

    $105=5+5r+5r^2$

    This is a quadratic equation that we can solve for $r$.

    Divide both sides by $5$:

    $\begin{aligned} 5r^2+5r+5&=105 \\ r^2+r+1 &= 21 \end{aligned}$

    Subtract $21$ from both sides of the equation and factor:

    $\begin{aligned}r^2+r-20 &= 0 \\ (r+5)(r-4) &= 0\end{aligned}$

    So $r=-5$ or $r=4$.

    **Check:**

    <!-- -->

    -   If $r=-5$, each term is $-5$ times the previous term, and $S_3=5-25+125 =105$, as required.
    -   If $r=4$, each term is $4$ times the previous term, and $S_3 = 5+20+80 = 105$, as required.

    Therefore, both values of $r$ are valid.

### Check Your Understanding 3

#### Question

If a geometric series has $S_6=2730$ and $r=4$, what is $t_1$?

??? success "Answer"

    The value of $t_1$ is $2$.

    **Feedback**

    Finding $t_1$ is the same as finding the value of $a$.

    Substitute $n=6$, $S_6=2730$, and $r=4$ into $S_n=\dfrac{a(r^n-1)}{r-1}$:

    $\begin{aligned} 2730 &=\frac{a\left((4)^{6}-1\right)}{4-1} \\ 2730 &=\frac{a(4096-1)}{4-1} \\ 2730 &=\frac{a(4095)}{3} \\ 2730 &=a(1365) \\ a &=\frac{2730}{1365} \\ a &=2 \end{aligned}$

    Therefore, $t_1=2$.

## Applications of Geometric Series

In this section, we will examine some applications of geometric series.

### Try This Revisited

!!! info ""

    A computer virus infects two computers in its first iteration. In each subsequent iteration, the previously infected computers infect three more computers.

    [:material-image-outline: Figure: Computers being infected and spreading a virus. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-06/SS2-06-P3/ComputerVirusInfect.svg){ .figure-link }

    <small>Source: Computer Virus - bagotaj/iStock/Getty Images</small>

    After the $20$<sup>th</sup> iteration, how many computers have been infected in total?

??? success "Solution"

    This question involves a geometric series, where $t_n$ represents the number of newly infected computers in the $n$<sup>th</sup> iteration.

    Since two computers are infected in the first iteration, $t_1=2$, or $a=2$.

    From the second iteration onward, the number of newly infected computers is $3$ times the number of computers infected in the previous iteration , so $r=3$.

    To find the total number of infected computers, we need to sum the terms in this series, $2+6+18+\cdots$ up to $t_{20}$, representing the $20$<sup>th</sup> iteration. So we need to find $S_{20}$.

    Recall that $S_n=\dfrac{a(r^n-1)}{r-1}$.

    Substitute $a=2$, $r=3$, and $n=20$:

    $\begin{aligned} S_{20} &=\dfrac{2(3^{20}-1)}{3-1} \\ S_{20} &= \dfrac{2(3~486~784~400)}{2} \\ S_{20} &= 3~486~784~400 \end{aligned}$

    Therefore, after the $20$<sup>th</sup> iteration, a total of $3~486~784~400$ computers are infected with the virus. That's over $3$ billion computers!

    !!! info ""

        Did You Know?

        If $r \gt 0$, it is possible to represent the sum of the first $n$ terms of a geometric series with an exponential function.

    **Note:** For a geometric series with $a=2$, $r=3$, like in the "Try This" problem, the $n$<sup>th</sup> term is $t_n=2(3)^{n-1}$.

    The terms in the associated sequence lie on the graph of the exponential function $f(x)=2(3)^{x-1}$.

    For the same series, $S_n=\dfrac{2(3^n-1)}{3-1}$, which simplifies to $S_n=\dfrac{2(3^n-1)}{2}=3^n-1$.

    These partial sums lie on the graph of the exponential function $g(x)=3^x-1$.\
    Here are the graphs of both of these functions:

    ![f(x)=2 times (3 to the power of (x minus 1)) and ‌g(x)=3 to the power of x minus 1 on the same grid. x-axis from negative 3 to 6; y-axis from about negative 10 to 60. Points with x=1, 2, and 3 marked](../../../assets/cemc/sequences-series-and-financial-literacy/c89bcc5c-try-this-revist.svg)

    $f(3)=18$, which means that in the third iteration, $18$ new computers are infected with the virus.

    $g(3)=26$, which means that after the third iteration, a total of $26$ computers have been infected by the virus.

    From the graphs, we can see that $g(x) \gt f(x)$ for $x \gt 1$. This makes sense, since the total number of infected computers should be larger than the number of newly infected computers (after the first iteration).

### Example 7

!!! info ""

    A ball is dropped from $3.2$ m and bounces back to $75\%$ of its previous height each time. What is the total vertical distance the ball has travelled once it hits the floor for the eighth time?

??? success "Solution"

    Here's a rough sketch of what the height of the ball would look like as it bounces. It starts from a height of $3.2$ metres. And although it continues to bounce back up, the height of the bounce continues to decrease. Although it might be helpful to know what each of these heights are, we can actually answer this question without that information.

    **![](../../../assets/cemc/sequences-series-and-financial-literacy/10997fd9-Example6-1.svg)**

    First, let's make sure we understand what is meant by total vertical distance. The total vertical distance is the total distance travelled up and down by the ball. So we'll calculate it by adding the total downward distance to the total upward distance.

    **Total vertical distance: Total downward distance $+$ Total upward distance**

    Let's start by calculating the total downward distance. The first time the ball hits the ground, it has dropped $3.2$ metres. We know this because we were given the starting height.

    **![](../../../assets/cemc/sequences-series-and-financial-literacy/606af077-Example6-2.svg)**

    The next time it hits the ground, it is dropping from a height that is $75\%$ of $3.2$ meters, or $3.2(0.75)$ .

    **![](../../../assets/cemc/sequences-series-and-financial-literacy/3c837fba-Example6-3.svg)**

    The third time it hits the ground, it falls from a height of $75\%$ of the previous bounce. So $3.2(0.75)(0.75)$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/9159708a-Example6-4.svg)

    We need to add eight of these heights together.

    **![](../../../assets/cemc/sequences-series-and-financial-literacy/e015a395-Example6-5.svg)**

    Total downward distance:

    $3.2+3.2(0.75)+3.2(0.75)(0.75)+ \cdots$

    However, you may have noticed that this is a geometric series, since each term is obtained by multiplying the previous term by ‌$0.75$.

    So $a=3.2$, since the first term is $3.2$. $r=0.75$, since that's the ratio between consecutive terms. And $n=8$, since there are eight downward movements.

    We can substitute these values into the formula for the sum of the first $n$ terms of a geometric series.

    $S_n$

    $= \dfrac{a(r^n-1)}{r-1}$

    $S_8$

    $= \dfrac{3.2((0.75)^8-1)}{0.75-1}$

    $S_8$

    $= \dfrac{3.2(-0.899887\ldots)}{-0.25}$

    $S_8$

    $\approx 11.5$

    So the total downward distance travelled by the ball is approximately $11.5$ metres. Notice that between consecutive bounces the upward distance travelled is equal to the downward distance travelled. So the total upward distance is almost the same as the total downward distance except that there are actually only seven upward movements.

    **![](../../../assets/cemc/sequences-series-and-financial-literacy/6306985b-Example6-6.svg)**

    The ball doesn't start by bouncing up $3.2$ metres. So the total upward distance is the downward distance minus $3.2$.

    Total downward distance: Approximately $11.5$ m.

    Total upward distance: Approximately $11.5 - 3.2$, or $8.3$ m.

    Then the total vertical distance is obtained by adding the total downward distance and the total upward distance.

    Total vertical distance: $11.5+8.3$, which is approximately $19.8$ m.

    Therefore, the total vertical distance travelled by the ball is approximately $19.8$ m.

### Check Your Understanding 4

Use a geometric series to answer the following questions.

#### Question — Version 1

The first round of a nine round tennis tournament has $256$ matches. In each of the subsequent rounds, there are half as many matches as the previous round (as players get eliminated). How many matches are played in total in this tournament?

#### Answer — Version 1

$511$ is the total number of matches played.

#### Feedback — Version 1

This is a geometric series with $a=256$ and $r=\dfrac12$. The total number of matches is $S_9$.

Substitute into $S_n=\dfrac{a(r^n-1)}{r-1}$:

$\begin{aligned} S_{9} &=\frac{256\left(\left(\frac{1}{2}\right)^{9}-1\right)}{\frac{1}{2}-1} \\ &=\frac{256\left(\frac{1}{512}-1\right)}{-\frac{1}{-\frac{1}{2}}} \\ &=\frac{256\left(-\frac{511}{512}\right)}{-\frac{1}{2}} \\ &=256\left(\frac{511}{256}\right) \\ &=511 \end{aligned}$

There are $511$ total matches in the tournament.

#### Question — Version 2

A popular video is being shared widely on the internet. If $50$ people originally watch the video (call this the first round), and each of them share the video with five people (the second round), who each share it with five more people (the third round), and so on, how many people in total have seen the video after the tenth round?

#### Answer — Version 2

After the tenth round, $122~070~300$ people have seen the video.

#### Feedback — Version 2

This is a geometric series with $a=50$ and $r=5$. We need to find $S_{10}$.

$\begin{aligned} S_{10} &=\frac{50\left(5^{10}-1\right)}{5-1} \\ &=\frac{50(9765624)}{4} \\ &=122~070~300 \end{aligned}$

After $10$ rounds, $122~070~300$ people will have watched the video.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A geometric series is the sum of the terms of a geometric sequence: $a+ar+ar^2+ar^3+\cdots$

    -   The sum of the first $n$ terms of a geometric series is given by $S_n=\dfrac{a(r^n-1)}{r-1}$ or $S_n = \dfrac{t_{n+1}-t_1}{r-1}$.

    -   These formulae were used to solve other problems, such as:

        <!-- -->

        -   Finding the sum of the first $n$ terms of a geometric series, when the value of $n$ is unknown.
        -   Determining the value of $a$, given the value of $r$ and the sum of a particular number of terms.
        -   Determining the value of $r$, given the value of $a$, and the sum of a particular number of terms.

### Take It With You

There is an extension section to this lesson where you can continue exploring this topic.

## Extension: Infinite Geometric Series

### Explore This 1

#### Description

Determine the sum of the infinite series $\dfrac12+\dfrac14+\dfrac18+\cdots$. The sum will be shown as a shaded area in the circle. What do you think would happen to the sum of the terms if the number of terms became infinitely large?

**Term $1$**

Terms in series: $\dfrac12$

![](../../../assets/cemc/sequences-series-and-financial-literacy/469932c6-xt1-1.png)

Fraction of the Circle that is Shaded: $\dfrac12$

Fraction of the Circle that is NOT Shaded: $\dfrac12$

**Term $2$**

Terms in series: $\dfrac12+\dfrac14$

![](../../../assets/cemc/sequences-series-and-financial-literacy/e1354a09-xt1-2.png)

Fraction of the Circle that is Shaded: $\dfrac34$

Fraction of the Circle that is NOT Shaded: $\dfrac14$

**Term $3$**

Terms in series: $\dfrac12+\dfrac14+\dfrac18$

![](../../../assets/cemc/sequences-series-and-financial-literacy/75f848ab-xt1-3.png)

Fraction of the Circle that is Shaded: $\dfrac78$

Fraction of the Circle that is NOT Shaded: $\dfrac18$

**Term $4$**

Terms in series: $\dfrac12+\dfrac14+\dfrac18+\dfrac{1}{16}$

![](../../../assets/cemc/sequences-series-and-financial-literacy/2bcf62b4-xt1-4.png)

Fraction of the Circle that is Shaded: $\dfrac{15}{16}$

Fraction of the Circle that is NOT Shaded: $\dfrac{1}{16}$

**Term $5$**

Terms in series: $\dfrac12+\dfrac14+\dfrac18+\dfrac{1}{16}+\dfrac{1}{32}$

![](../../../assets/cemc/sequences-series-and-financial-literacy/f59b6e06-xt1-5.png)

Fraction of the Circle that is Shaded: $\dfrac{31}{32}$

Fraction of the Circle that is NOT Shaded: $\dfrac{1}{32}$

#### Interactive Version

[Sum of an Infinite Series](https://www.geogebra.org/m/pruzskcy)

### Explore This Summary

As you completed the "Explore This" activity, you may have noticed that:

<!-- -->

-   As more terms were added, the circle got closer and closer to being completely shaded.
-   This means that as more terms are added to the series $\dfrac12+\dfrac14+\dfrac18+\dfrac1{16}+\dfrac1{32}+ \cdots$, the sum gets closer and closer to $1$.

### When Can We Evaluate an Infinite Geometric Series?

Recall that a sequence is infinite if it continues indefinitely, with no last term.

An infinite geometric series is the sum of the terms of an infinite geometric sequence. Sometimes it is possible to evaluate such a sum, other times it is not. Let's examine a few cases to see when an infinite geometric series can be evaluated.

**Case 1: $r \ge 1$**

Consider the series $5+10+20+40+80+\cdots$.

Is it possible to evaluate the sum of the **whole series**?

Let's look at some values of $S_n$.

<!-- -->

-   $S_1=5$
-   $\begin{aligned} S_2&=5+10 \\&=15 \end{aligned}$
-   $\begin{aligned} S_3&=5+10+20 \\&=35 \end{aligned}$
-   $\begin{aligned} S_4&=5+10+20+40\\&=75\end{aligned}$
-   $\begin{aligned} S_5 &= 5+10+20+40+80\\ &= 155\end{aligned}$

Here is a graph of the $S_n$ values.

![Five points (1, 5), (2, 15), (3,35), (4,75) and (5, 155) are plotted](../../../assets/cemc/sequences-series-and-financial-literacy/a00b498e-Case1.svg)

The sums are growing without approaching a particular value; it is not going to be possible to evaluate the sum of the entire series.

**Case 2: $r \le -1$**

Consider the series $1-3+9-27+\cdots$.

Again, let's look at some values of $S_n$.

$S_1=1$

$S_2=1-3=-2$

$S_3=1-3+9=7$

$S_4=1-3+9-27=-20$

$S_5=1-3+9-27+81=61$

Here is the graph of the $S_n$ values:

![Five points (1, 1), (2, negative 2), (3, 7), (4, negative 20) and (5, 61) are plotted](../../../assets/cemc/sequences-series-and-financial-literacy/37c790bf-Case2.svg)

The sum alternates between positive and negative, and is not approaching any particular value. Thus, it is not possible to evaluate the sum of the whole series.

**Case 3: $-1 \lt r \lt 1$, where $r \ne 0$**

Consider the series from the Explore This activity: $\dfrac12+\dfrac14+\dfrac18+\dfrac1{16}+\cdots$

Here are some sums:

$S_1=\dfrac12$

$S_2=\dfrac12+\dfrac14=\dfrac34$

$S_3=\dfrac12+\dfrac14+\dfrac18=\dfrac78$

$S_4=\dfrac12+\dfrac14+\dfrac18+\dfrac1{16} = \dfrac{15}{16}$

$S_5=\dfrac12+\dfrac14+\dfrac18+\dfrac1{16}+\dfrac1{32}=\dfrac{31}{32}$

Here is the graph of the $S_n$ values:

![Five points (1, 1 over 2), (2, 3 over 4), (3, 7 over 8), (4, 15 over 16) and (5, 31 over 32) are plotted](../../../assets/cemc/sequences-series-and-financial-literacy/bcb98fbc-Case3.svg)

The sums gradually get closer and closer to $1$. It turns out that the sum of this infinite series is, in fact, $1$.

!!! info ""

    It is possible to evaluate the sum of an infinite geometric series if $-1\lt r \lt 1$, $r \ne 0$. In this case, the series is said to converge.

    If $r \gt 1$ or $r \lt -1$, the series diverges. In this case, the sum of the series does not approach a particular value.

### How to Evaluate an Infinite Geometric Series

Consider the graph of $f(x)=\left(\dfrac12\right)^x$:\
[Figure: image](http://placehold.it)

![f of x gets larger as x decreases, passes through (0, 1) and then gets smaller approaching the x-axis as x gets larger](../../../assets/cemc/sequences-series-and-financial-literacy/1357ee2d-Infinite-Geometric.svg)

As $x$ gets closer to positive infinity, $f(x)$ or $\left(\dfrac12 \right)^x$ approaches zero.

!!! info ""

    In general, if $-1 \lt c \lt 1$ and $c \ne 0$, $c^x$ approaches zero as $x$ gets closer to positive infinity.

This idea can be applied to geometric sequences and series. For a geometric series with $-1 \lt r \lt 1$, as $n$ gets closer to infinity (i.e., for large term numbers) , $r^n$ approaches $0$.\
So in the formula $S_n=\dfrac{a(r^n-1)}{r-1}$, we can replace $r^n$ with zero to find the sum of the infinite series (which is represented by the notation $S_{\infty}$):

$\begin{aligned} S_{\infty} &= \dfrac{a(0-1)}{r-1}\\ S_{\infty} &= \dfrac{a(-1)}{r-1} \\ S_{\infty} &= \dfrac{a}{1-r}\end{aligned}$

!!! info ""

    If $-1 \lt r \lt 1$, the sum of the infinite geometric series $a + ar + ar^2 + ar^3 + \cdots$ is

    $S_{\infty}=\dfrac{a}{1-r}$.

### Example 8

!!! info ""

    Find the sum of the series $10~000-2500+625 + \cdots$.

??? success "Solution"

    This is an infinite geometric series.

    <!-- -->

    -   $a=10~000$
    -   $r=\dfrac{t_2}{t_1}=\dfrac{-2500}{10~000}=-\dfrac14=-0.25$

    Since $-1 \lt r \lt 1$, it is possible to evaluate the sum using the formula $S_{\infty}=\dfrac{a}{1-r}$.

    $\begin{aligned} S_{\infty} &= \dfrac{10~000}{1-(-0.25)} \\ &= \dfrac{10~000}{1.25} \\ &= 8000 \end{aligned}$

    Therefore, $10~000-2500+625 + \cdots = 8000$.\
    Here is a graph of the partial sums $S_n$, such as $S_1=10~000$, $S_2=10~000-2500=7500$, and so on.

    ![Graph of first two points (1, 10000) and (2, 7500) and the rest of the points appear to approach 8000](../../../assets/cemc/sequences-series-and-financial-literacy/e07fd585-Example7.svg)

    Notice that, as the number of terms ($n$) increases, the sum ($S_n$) gets closer and closer to $8000$. In fact, from $S_5$ on, the sums are already quite close to that value.

### Example 9

!!! info ""

    Use a geometric series to write $0.777777\dots$ as a fraction.

??? success "Solution"

    $0.777777\dots$ can be written as a geometric series, since

    $0.777777\ldots = \dfrac7{10}+\dfrac7{100}+\dfrac7{1000} + \cdots$

    $a=\dfrac7{10}$ and each term is $\dfrac1{10}$<sup>th</sup> of the previous term, so $r=\dfrac1{10}$.

    Since $-1 \lt r \lt 1$, the series can be evaluated using the formula $S_{\infty}=\dfrac{a}{1-r}$.

    So,

    $\begin{aligned} \dfrac7{10}+\dfrac7{100}+\dfrac7{1000} + \cdots &= \dfrac{\frac7{10}}{1-\frac1{10}} \\[5px] &= \dfrac{\frac7{10}}{\frac9{10}} \\[5px] &= \dfrac79 \end{aligned}$

    Therefore, $0.777777\dots$ is equal to the fraction $\dfrac79$.

### Check Your Understanding 5

#### Question

Find the sum of the infinite geometric $18+1.8+0.18+\cdots$.

??? success "Answer"

    $S_\infty=20$

    **Feedback**

    The first term is $a=18$.

    Find $r$ by finding the ratio between any two consecutive terms, i.e. $r=\dfrac{t_2}{t_1}$.

    So $r=\dfrac{1.8}{18 }=\dfrac{1}{10}$

    The sum of the series is given by $S_\infty=\dfrac{a}{1-r}$. Substitute $a=18$ and $r=\dfrac{1}{10}$:

    $\begin{aligned} S_{\infty} &=\frac{18}{1-\left(\frac{1}{10}\right)} \\ &=\dfrac{18}{\dfrac{9}{10}} \\ &=20 \end{aligned}$

    Therefore, $18+1.8+0.18+\ldots=20$.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Deriving the Formula for a Geometric Series.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Deriving the Formula for a Geometric Series.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Deriving the Formula for a Geometric Series.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Applications of Geometric Series.

## Explore This 1

### Explore This 1

#### This review item is taken from* Extension: The Infinite Geometric Series.

<div class="applet" style="aspect-ratio: 805 / 499"><iframe src="https://www.geogebra.org/material/iframe/id/pruzskcy/width/805/height/499/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/pruzskcy)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/pruzskcy](https://ggbm.at/pruzskcy)</small>

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Extension: The Infinite Geometric Series.

## Exercises

1.  Find the sum of the first $10$ terms of the sequence given by the following recursive formula.

    $t_1=150$, $t_n=\left(\dfrac13\right)t_{n-1}$ for $n \ge 2$

2.  A toy car is low on battery power and can only run for eight seconds. During the first second, it moves $12$ metres, but each second thereafter it only goes $\dfrac23$ as far as it did the second before until, after eight seconds of running, the car stops completely. How far did the car travel in those eight seconds?

3.  In base $5$ notation, only the digits $0$ to $4$ are used, and each digit is a multiple of a power of $5$. For example, $679=1 \times 5^4 + 0 \times 5^3 + 2 \times 5^2 + 0 \times 5^1 + 4 \times 5^0$, which means that $679=10~204_5$.

    Use a geometric series to evaluate $2~222~222_5$.

4.  Aleah is doing a series of experiments involving a chemical. In the first experiment, she uses $10$ g of the chemical, and in each subsequent experiment, she increases the amount of the chemical used by $25\%$. If she has $130$ g of chemical available to her, how many experiments can she do?

5.  Kurtis grows cherry tomatoes in his garden. On the first day that they start to ripen, he picks four tomatoes, and every day after that he picks three times as many tomatoes as the previous day. One day, Kurtis picked $8748$ tomatoes and then decided he needed to hire some help. How many tomatoes in total did Kurtis pick by himself?

6.  <!-- -->

    a.  Determine $S_6$ for

        <!-- -->

        i.  a geometric series with first term $1$ and common ratio $4$.
        ii. a geometric series with first term $1024$ and common ratio $\dfrac14$.

    b.  What do you notice about your answers to parts i) and ii)? Why did this happen?

    c.  If the sum of the first $n$ terms of a geometric sequence is given by $S_n = \dfrac{ar^{n-1}\left(\left(\frac1r\right)^n-1\right)}{\frac1r-1}$, what is the first term and what is the common ratio?

    d.  Show that $\dfrac{ar^{n-1}\left(\left(\frac1r\right)^n-1\right)}{\frac1r-1}=\dfrac{a(r^n-1)}{r-1}$. What does this mean in the context of geometric series?

7.  Find the common ratio, $r$, for the geometric series with $a=7$ and $S_3=217$.

8.  A series has partial sums $S_4=-25$, $S_5=55$, $S_6=-105$, and $S_7=215$. Could the series be geometric? Justify your answer.

9.  Use the formula for the sum of a geometric series to write the repeating decimal $0.\overline{15}=0.15151515\ldots$ as a fraction. (Note: this involves material from the extension section.)

10. A geometric series has first term $m$, common ratio $p$, and sum to infinity $S_{\infty}=\dfrac{64}3$. A second geometric series has first term $\dfrac m2$, common ratio $3p$, and sum to infinity $S_{\infty}=32$. Find the values of $m$ and $p$. (Note: this involves material from the extension section.)

11. Use your understanding of geometric series to write each expression in polynomial form (i.e., in the form $a+bx+cx^2+dx^3+\cdots$).

    <!-- -->

    a.  $\dfrac{x^8-1}{x-1}$
    b.  $\dfrac{81x^4-1}{3x-1}$

12. In an arithmetico-geometric sequence, each term is obtained by multiplying a term from an arithmetic sequence with a term from a geometric sequence. For example, in the sequence with $t_n=n \times 2^n$, each term is obtained by multiplying a term from the arithmetic sequence $a_n=n$ with a term from the geometric sequence $b_n=2^n$. Determine the sum of the first $15$ terms for the sequence with $t_n=n \times 2^n$.

??? success "Answers"

    1.  $S_{10}=\dfrac{1~476~200}{6561}$

    2.  Approximately $34.6$ m

    3.  $39~062$

    4.  Aleah can do up to $6$ experiments.

    5.  $13~120$

    6.  <!-- -->

        a.  <!-- -->

            i.  $S_6=1365$
            ii. $S_6=1365$

        b.  The answers to parts i) and ii) are the same. See the solutions for justification.

        c.  First term: $ar^{n-1}$; common ratio: $\dfrac1r$

        d.  See solutions for justification. It means that adding the first $n$ terms of a geometric sequence with first term $a$ and common ratio $r$ is the same as adding the first $n$ terms of a geometric sequence with first term $ar^{n-1}$ and common ratio $\dfrac1r$.

    7.  $r=5$ or $r=-6$

    8.  It is possible that the series is geometric (since $t_5=80$, $t_6=-160$, and $t_7=320$).

    9.  $0.\overline{15}=\dfrac{5}{33}$

    10. $m=16$ and $p=\dfrac14$

    11. <!-- -->

        a.  $\dfrac{x^8-1}{x-1}=1+x+x^2+x^3+x^4+x^5+x^6+x^7$
        b.  $\dfrac{81x^4-1}{3x-1}=1+3x+9x^2+27x^3$

    12. $S_{15}=917~506$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  The distance travelled in the $n$<sup>th</sup> second can be represented by the terms of a sequence, $t_n$, where $n=1,~ 2, \ldots, ~8$.

        This is a geometric sequence with $a=12$ and $r=\dfrac23$.

        To find the total distance travelled in eight seconds, we need to evaluate $S_8$:

        $\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1} \\ S_8 &= \dfrac{12\left(\left(\frac23\right)^8-1\right)}{\frac23-1} \\ &= \dfrac{12\left(\frac{256}{6561}-1\right)}{-\frac13}\\ &= \dfrac{12\left(-\frac{6305}{6561}\right)}{-\frac13}\\ &= \dfrac{25~220}{729}\\ &\approx 34.60 \end{aligned}$

        Therefore, in eight seconds, the car travelled approximately $34.6$ m.

    3.  There is no solution provided for this question.

    4.  In each experiment, Aleah uses $1.25$ times as much of the chemical as she did in the previous experiment.

        The number of grams of the chemical used in the $n$<sup>th</sup> experiment can be represented by the terms of a sequence, $t_n$.

        This is a geometric sequence, with $a=10$ and $r=1.25$. For this sequence:

        $\begin{aligned}S_n &= \dfrac{a(r^n-1)}{r-1} \\ &= \dfrac{10(1.25^n-1)}{1.25-1}\\ &= \dfrac{10(1.25^n-1)}{0.25} \\ &= 40(1.25^n-1)\end{aligned}$

        This represents the total amount of the chemical that has been used after $n$ experiments.

        Since Aleah can use at most $130$ g of the chemical, we need to find $n$ so that $S_n$ is as close to $130$ as possible (without exceeding that value). To do this, we can solve $S_n=130$ and round our answer down.

        If $S_n=130$,

        $\begin{aligned} 40(1.25^n-1) &= 130 \\ 1.25^n-1 &= 3.25 \\ 1.25^n &= 4.25 \end{aligned}$

        One way to solve $1.25^n=4.25$ is by "guess and check."

        $1.25^6 \approx 3.815$ and $1.25^7 \approx 4.768$, so $n=6$.

        We can also solve $1.25^n=4.25$ by graphing $f(x)=1.25^x$, and identifying where $f(x)=4.25$.

        ![The two lines intersect at (6.484, 4.25).](../../../assets/cemc/sequences-series-and-financial-literacy/c8228ded-Q4.svg)

        $f(x)=4.25$ when $x \approx 6.484$. So $1.25^n= 4.25$ when $n \approx 6.484$. We round down (since otherwise Aleah would use over $130$ g of the chemical) to obtain $n=6$.

        Therefore, Aleah can do up to $6$ experiments with $130$ g of chemical.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  <!-- -->

            i.  If $a=1$ and $r=4$,

                $\begin{aligned}S_6 &= \dfrac{1(4^6-1)}{4-1} \\ &= \dfrac{4095}3 \\ &= 1365\end{aligned}$

            ii. If $a=1024$ and $r=\dfrac14$,

                $\begin{aligned} S_6 &= \dfrac{1024\left(\left(\frac14\right)^6-1\right)}{\frac14-1} \\ &= \dfrac{1024\left(-\frac{4095}{4096}\right)}{-\frac34} \\ &= 1365 \end{aligned}$

        b.  The answers to parts i) and ii) are the same.

            This is because, if $a=1$ and $r=4$, we need to add $1+4+16+64+256+1024$ to find $S_6$.

            If $a=1024$ and $r=\dfrac14$, we need to add $1024+256+64+16+4+1$ to find $S_6$.

            This is just adding the same six numbers, but in a different order.

        c.  For a geometric sequence with $S_n = \dfrac{ar^{n-1}\left(\left(\frac1r\right)^n-1\right)}{\frac1r-1}$, the first term of the sequence is $ar^{n-1}$ and the common ratio is $\dfrac1r$.

        d.  Start with the expression on the left side of the equation. We can multiply by $\dfrac rr$ without changing the value:

            $\begin{aligned} \dfrac{ar^{n-1}\left(\left(\frac1r\right)^n-1\right)}{\frac1r-1}&= \dfrac{ar^{n-1}\left(\left(\frac1r\right)^n-1\right)}{\frac1r-1} \times \dfrac rr \\ &= \dfrac{ar^n\left(\left(\frac1r\right)^n-1\right)}{1-r} \end{aligned}$

            Distributing the $r^n$ term in the numerator and simplifying gives:

            $\begin{aligned} \dfrac{ar^n\left(\left(\frac1r\right)^n-1\right)}{1-r}&= \dfrac{a(1-r^n)}{1-r} \\ &= \dfrac{-a(r^n-1)}{-(r-1)} \\ &= \dfrac{a(r^n-1)}{r-1} \end{aligned}$

            Thus, $\dfrac{ar^{n-1}\left(\left(\frac1r\right)^n-1\right)}{\frac1r-1}=\dfrac{a(r^n-1)}{r-1}$, as required.

            In the context of a geometric series, this means that adding the first $n$ terms of a geometric sequence with first term $a$ and common ratio $r$ is the same as adding the first $n$ terms of a geometric sequence with first term $ar^{n-1}$ and common ratio $\dfrac1r$.

            This makes sense, since $a+ar+ar^2+\cdots+ar^{n-2}+ar^{n-1}$ should be the same as $ar^{n-1}+ar^{n-2}+\cdots + ar^2+ar+1$. That is, the order in which the terms are added doesn't matter.

    7.  There is no solution provided for this question.

    8.  $S_4$ is the sum of the first four terms in the series, while $S_5$ is the sum of the first five terms.

        It is possible to think of $S_5$ as the sum of the first four terms, plus the fifth term. So $S_5=S_4+t_5$.

        In this case, $55=-25+t_5$ and so $t_5=80$.

        Similarly, we can write $S_6=S_5+t_6$, which means that $-105=55+t_6$, or $t_6=-160$.

        And finally, $S_7=S_6+t_7$, which means that $215=-105+t_7$, or $t_7=320$.

        To determine if the series could be geometric, we check the ratio between consecutive terms.

        $\dfrac{t_6}{t_5}=\dfrac{-160}{80}=-2$ and $\dfrac{t_7}{t_6}=\dfrac{320}{-160}=-2$

        Since the ratio between pairs of consecutive terms is equal (at least for the three terms that we know), it is possible that the series is geometric.

    9.  There is no solution provided for this question.

    10. For a geometric series, $S_\infty=\dfrac a{1-r}$.

        So for the first series, $S_\infty=\dfrac m{1-p}$ and $\dfrac m{1-p}=\dfrac{64}3$, or

        $$
        3m=64-64p \tag{1}
        $$

        For the second series, $S_\infty=\dfrac {\frac m2}{1-3p}=\dfrac m{2-6p}$ and $\dfrac m{2-6p}=32$, or

        $$
        m=64-192p \tag{2}
        $$

        Substitute Equation $(2)$ into Equation $(1)$ to solve for $p$:

        $\begin{aligned} 3(64-192p) &= 64-64p \\ 192 - 576 p &= 64 - 64 p \\ -512 p &= -128 \\ p &= \dfrac14 \end{aligned}$

        Substitute this result into Equation $(2)$ to solve for $m$:

        $\begin{aligned} m &= 64 - 192 \left(\dfrac14\right) \\ &= 64 - 48 \\ &= 16\end{aligned}$

        Therefore, $m=16$ and $p=\dfrac14$.

    11. There is no solution provided for this question.

    12. If $t_n=n \times 2^n$,

        $S_{15}=1 \times 2^1 + 2 \times 2^2 + 3 \times 2^3 + \cdots + 14 \times 2^{14} + 15 \times 2^{15}$.

        Multiply this expression by $2$ to obtain:

        $\begin{aligned} 2S_{15}&=2(1 \times 2^1 + 2 \times 2^2 + 3 \times 2^3 + \cdots + 14 \times 2^{14} + 15 \times 2^{15}) \\ &=1 \times 2^2 + 2 \times 2^3 + 3 \times 2^4 + \cdots + 14 \times 2^{15} + 15 \times 2^{16} \end{aligned}$

        Subtracting $S_{15}-2S_{15}$, we get:

        $\begin{aligned} S_{15}-2S_{15} &=1 \times 2^1 + 1 \times 2^2 + 1 \times 2^3 + 1 \times 2^4 + \cdots + 1 \times 2^{15} - 15 \times 2^{16} \\ -S_{15} &= 2^1 +2^2 + 2^3 + 2^4 + \cdots + 2^{15} - 15 \times 2^{16} \end{aligned}$

        Every term in this expression, **except for** $15 \times 2^{16}$, forms a geometric series with $a=2$, $r=2$, and $n=15$.

        Thus,

        $\begin{aligned} -S_{15} &= 2^1 +2^2 + 2^3 + 2^4 + \cdots + 2^{15} - 15 \times 2^{16} \\ -S_{15} &= \dfrac{2(2^{15}-1)}{2-1}-15 \times 2^{16} \\ S_{15}&= 15 \times 2^{16}-2(2^{15}-1) \\ S_{15} &= 917~506 \end{aligned}$

        Therefore, for a series with $t_n=n\times 2^n$, $S_{15}=917~506$.
