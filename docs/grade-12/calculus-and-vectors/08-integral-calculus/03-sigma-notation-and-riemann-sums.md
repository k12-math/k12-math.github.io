---
title: "Sigma Notation and Riemann Sums"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/60"
course: "Calculus and Vectors"
---

# Sigma Notation and Riemann Sums

## Lesson Part 1

### In This Module

<!-- -->

-   We will introduce sigma notation — a compact way of writing large sums of like terms — and define the notion of a Riemann sum.
-   We will see that Riemann sums are a generalization of the rectangular approximations that we saw in the previous module, and they will be used to estimate the area of regions in the plane.

As usual, all of our regions will be bounded by continuous functions, but in this section, we will work with functions that may lie both above and below the $x$-axis, so we will introduce the idea of “net area” (where there are positive and negative areas).

### Sigma Notation

So first let's talk about sigma notation. This is going to be a compact way of writing larger sums of like terms.

Consider the sum of the first $7$ positive integers $1+2+3+4+5+6+7$.

As the number $7$ is quite small, it is not too time consuming to write this entire sum out by hand.

We might want a better way to do this. How do we write the sum of the first $100$ positive integers? What's some better way than just saying

$$
1+2+\cdots +99+100
$$

Sigma notation can be used to express a sum of the form $a_1+a_2+\cdots +a_{n-1}+a_n$ compactly as

$$
a_1+a_2+\cdots +a_{n-1}+a_n = \displaystyle \sum_{k=1}^n a_k
$$

So we see the sum of these terms $a_k$ from $k$ equals $1$ to $n$.

The capital Greek letter $\displaystyle \Sigma$ (sigma) stands for “sum” and $k$ is called the index of summation.

So the sigma symbol tells us that we're adding the terms. The number at the bottom of the $\displaystyle \Sigma$ symbol tells us where to start our sum (in this case at $k=1$) and the number at the top tells us where to end our sum (in this case at $k=n$).

How do we use this to write the sum of the first $100$ positive integers $1+2+3+\cdots + 99+100$?

We need to figure out what $a_k$ is, what the lower limit is, and what the upper limit is.

The first term in our sum is $1$, the second term is $2$, the third term is $3$, so in general, the “$k^{th}$” term in our sum is $k$.

From this, we see $a_k=k$ and that our sum goes from $k=1$ (because we start at 1) to $k=100$ (our upper limit).

In sigma notation, we get that

$$
1+2+3+\cdots+99+100 = \displaystyle \sum_{k=1}^{100} k
$$

At the bottom of sigma, we have $k = 1$. The top, we have our upper limit, $100$. And the $a_k$ terms are just denoted by $k$.

### Examples

Let's work with some examples using sigma notation.

#### Example 1

Find the value of the sum $\displaystyle \sum_{k=1}^5 (2k-1)$.

??? success "Solution"

    Now we're going backwards. We're given sum notation, and we want to figure out what all the terms mean.

    This notation tells us to sum terms of the form $a_k=2k-1$ from $k=1$ (lower limit) to $k=5$ (upper limit).

    So subbing the numbers $k$ into the expression $2k - 1$ from $k = 1$ to $k = 5$ and adding them together gives us the following:

    $$
    \begin{align*}\displaystyle \sum_{k=1}^5 (2k-1)&= \big (2(1)-1 \big ) + \big (2(2)-1 \big ) + \big (2(3)-1 \big ) + \big (2(4)-1 \big ) + \big (2(5)-1 \big ) \\ &= 1+3+5+7+9\\ &=25 \end{align*}
    $$

    If you look at the pattern here, this is a short form for taking the sum of the first $5$ odd positive integers.

    All odd positive integers can be expressed as $2k-1$ for some positive integer $k$ (for example, the odd integer $3$ can be rewritten as $2(2)-1$, so $k = 2$, so we have a compact way of writing sums of consecutive odd positive integers.

    How do we write the sum of the first $n$ odd positive integers using sigma notation? You can think about that for a minute while we move on to the next example.

#### Example 2

Write the sum of the first $6$ positive even numbers using sigma notation.

??? success "Solution"

    Following the lead of example 1, we have to find the pattern of how to write even integers. We note that every even positive integer can be written as $2k$ for some positive integer $k$. In particular, the number $2$ can be rewritten as $2 \times 1$. The number $4$ can be rewritten as $2 \times 2$.

    So we want $a_k =2k$ in this case.

    We need the first $6$ such numbers so we take our sum from $k=1$ to $k=6$ — of course, the first even number being $2 \times 1 = 2$ — so we want the sum

    $$
    \sum_{k=1}^6 2k
    $$

    So now we can check our answer. If we expand this sigma notation by plugging in our $k$ values from $1$ to $6$, we indeed get

    $\begin{aligned} \sum_{k=1}^6 2k &= 2(1)+2(2)+2(3)+2(4)+2(5)+2(6) \\ &=2+4+6+8+10+12\end{aligned}$

    This is, indeed, the correct sum.

### Remarks

So how would we represent the sum of the first $n$ positive even integers?

<!-- -->

1.  To represent the sum of the first $n$ positive even numbers, we simply need to change our end point in example 2 from $k=6$ to the more general $k=n$.

    In sigma notation we get

    $$
    \sum_{k=1}^n 2k=2(1)+2(2)+\cdots + 2(n-1) +2(n)
    $$

    So now we get the sum $2 + 4 + \cdots + 2(n)$, which will be the first $n$ positive even integers.

2.  We now have a compact way of writing the formulas for the sums $1+2+\cdots +n$ and $1^2+2^2+\cdots + n^2$, which will be useful in the coming modules.

    In sigma notation, we have

    $$
    \sum_{k=1}^n k = \dfrac{n(n+1)}{2} \qquad \text{and} \qquad \sum_{k=1}^n k^2 = \dfrac{n(n+1)(2n+1)}{6}
    $$

## Lesson Part 2

### Riemann Sums

Now with the help of this sigma notation we're ready to define the notion of a Riemann sum.

Let $f(x)$ be a continuous function on a closed interval $[a,b]$.

![Some areas of the function are above the x-axis and some areas are below the x-axis.](../../../assets/cemc/calculus-and-vectors/7bc9094c-riemann_1.png)

Informally speaking, a Riemann sum of $f$ on the interval $[a,b]$ is formed by taking the sum of the areas of finitely many rectangles, whose heights are all determined by values of $f(x)$ over the interval.

This should sound reminiscent of the rectangular approximation from the last section.

Riemann sums are just a generalization of our rectangular approximations. We're going to define Riemann sums using essentially an algorithm for computing them.

Here is the (more general) method for producing a Riemann sum.

**Step 1**

Fix a positive integer $n$ and divide the interval $[a,b]$ into $n$ subintervals of equal length.

![The subintervals are labelled from x sub 0 at a to x sub n at b.](../../../assets/cemc/calculus-and-vectors/7bedb49a-numline_0.png)

In other words, find the $n-1$ points between $a$ and $b$ satisfying $a\lt x_1 \lt x_2 \lt \ldots \lt x_{n-1} \lt b$ and such that the distance between any consecutive points is constant. So in other words,

$$
x_1-a=x_2-x_1=\cdots = x_k-x_{k-1} = \cdots = b-x_{n-1}
$$

We will denote this constant difference $\Delta x$. You can see these important points on the $x$-axis in the picture.

![The intervals are labelled with delta x.](../../../assets/cemc/calculus-and-vectors/5694c94d-numline_1.png)

Let $x_0=a$ and $x_n=b$. Then, the set $P=[x_0,x_1,\ldots, x_{n-1},x_n]$ defines what we call a regular partition of the interval $[a,b]$. So the word “partition” is because we're chopping up the interval into parts, and the word “regular” is because all of these points are equidistant.

As the length of the entire interval is $b-a$, we have our common distance is $\Delta x = \dfrac{b-a}{n}$.

**Step 2**

Choose a single point in each of the $n$ subintervals $[x_0,x_1],[x_1,x_2],\ldots, [x_{n-1},x_n]$. We can choose these points arbitrarily.

The point chosen in the interval $[x_{k-1},x_k]$ will be labelled $c_k$. We will call $c_1,\ldots,c_n$, the sample points.

![The intervals are labelled according to their corresponding randomly selected sample point within the interval.](../../../assets/cemc/calculus-and-vectors/b2ddd568-numline_2.png)

**Step 3**

So on our third step, we're going to form a rectangle over each subinterval.

![](../../../assets/cemc/calculus-and-vectors/85cc24ae-riemannsumsbig_1.png)

On each subinterval $[x_{k-1},x_k]$, we form a rectangle whose base is the interval $[x_{k-1},x_k]$ and whose height is $\lvert f(c_k)\rvert$.

We do so in such a way that the rectangle touches the curve at the point $(c_k,f(c_k))$.

![](../../../assets/cemc/calculus-and-vectors/3f45b65b-riemannsumsbig_2.png)

Note that the value of $f(c_k)$ may be negative! So here's where we're departing a bit from our rectangular approximations.

If $f(c_k)$ is negative, we draw our rectangle below the $x$-axis.

**Step 4**

Construct the sum of the “signed areas” ($f(c_k)\Delta x$) of the $n$ rectangles.

$$
f(c_1)\Delta x +f(c_2)\Delta x +f(c_3)\Delta x + \cdots + f(c_k)\Delta x + \cdots + f(c_n)\Delta x = \sum_{k=1}^n f(c_k)\Delta x
$$

This finite sum is called a Riemann sum for $f$ on the interval $[a,b]$.

![Note the height of each rectangle is f of c sub k, and the width is delta x.](../../../assets/cemc/calculus-and-vectors/4d4e6b98-riemannsums_2.png)

Now of course, this is just a finite sum of real numbers, so each Riemann sum is a real number. But there's more important stuff going on here that we should take note of.

<!-- -->

-   The quantity $\lvert f(c_k) \rvert \Delta x$ is the area of the $k^{th}$ rectangle.
-   If the function value $f(c_k)$ is a *positive* number, then the quantity $f(c_k)\Delta x$ in our sum is *positive*. This tells us that we are *adding* the area of the $k^{th}$ rectangle to our running tally.
-   If the function value $f(c_k)$ is a *negative* number, then the quantity $f(c_k)\Delta x$ in our sum is *negative*. This tells us that we are *subtracting* the area of the $k^{th}$ rectangle from our running tally.

So here we have the notion of positive areas and negative areas. Altogether, this is what we're going to call a “net area.”

Our Riemann sum is the “net area” (sometimes called the “signed area”) of the $n$ rectangles. More precisely,

$\begin{aligned}\sum_{k=1}^n f(c_k)\Delta x &= \big (\text{area of rectangles} \text{ lying above the x-axis} \big ) \\ &~~~~~~- \big (\text{area of rectangles} \text{ lying below the x-axis}\big )\end{aligned}$

Each Riemann sum is a real number, and a Riemann sum with $n$ subintervals can be thought of as an approximation of the “net area” between the curve and the $x$-axis over the interval $[a,b]$ using $n$ (signed) rectangles.

So again a net area would be the total area between the curve and the $x$-axis lying above the $x$-axis minus the area lying below the $x$-axis.

As $n$ gets larger, we get more rectangles in our Riemann sum, and the rectangles become thinner.

This suggests that a larger value of $n$ should correspond to a “better” approximation to the net area.

## Lesson Part 3

### Examples

Now let's actually compute some Riemann sums. This is a two part question. We're going to compute two different Riemann sums for the same function.

#### Example 3 — Part A

Calculate a Riemann sum for $f(x)=x-1$ over $[0,2]$ using $n=4$.

![The function y = x minus 1 with four irregular partitions.](../../../assets/cemc/calculus-and-vectors/40116c9c-ex3_1.png)

??? success "Solution"

    So we have our function, we have our interval, and we know the number of subintervals we're going to be picking. So for this first time, we're going to follow our algorithm quite closely just so we're sure we know what we're doing here.

    **Step 1:** Divide the interval $[0,2]$ into $4$ subintervals of length $\Delta x = \dfrac{2-0}{4}=\dfrac{1}{2}$.

    So we have a regular partition, $P=[x_0,x_1,x_2,x_3,x_4]$ of $[0,2]$, where

    $x_0=0, \enspace x_1 = \dfrac{1}{2}, \enspace x_2=1, \enspace x_3=\dfrac{3}{2}, \enspace$ and $\enspace x_4=2$

    ![](../../../assets/cemc/calculus-and-vectors/41a982fc-ex3_2.png)

    Note that $x_0$ is equal to our left endpoint.

    So these $5$ points over the interval $[0,2]$ form our regular partition.

    **Step 2:** Choose a sample point, $c_k$, in each of the $4$ subintervals $\left [ 0,\dfrac{1}{2}\right ]$, $\left [ \dfrac{1}{2}, 1\right ]$, $\left [ 1,\dfrac{3}{2}\right ]$, and $\left [ \dfrac{3}{2}, 2\right ]$.

    So here we're going to choose them somewhat randomly:

    $\begin{aligned} c_1 &=0.2 \\ c_2 &=0.8 \\ c_3 &= 1.5 = x_3 \text{ (the right endpoint)} \\ c_4&=1.9 \end{aligned}$

    ![](../../../assets/cemc/calculus-and-vectors/0108bc43-ex3_3.png)

    **Step 3:** Form $4$ rectangles where the bases are the subintervals and the heights are varying and determined by the function value at our sample points; that is, the bases are $\left [ 0,\dfrac{1}{2}\right ]$, $\left [ \dfrac{1}{2}, 1\right ]$, $\left [ 1,\dfrac{3}{2}\right ]$, and $\left [ \dfrac{3}{2}, 2\right ]$ and heights determined by $f(c_1)$, $f(c_2)$, $f(c_3)$, and $f(c_4)$.

    So we compute function values:

    $\begin{aligned}f(c_1) &= f(0.2) = 0.2-1 = -0.8 \\ f(c_2) &= f(0.8) = 0.8-1 =-0.2 \\ f(c_3) &= f(1.5)=1.5-1=0.5 \\f(c_4) &= f(1.9)=1.9-1=0.9 \end{aligned}$

    Now, we can see that the first two function values are negative and the last two function values are positive. So we have some idea of which direction our rectangles will be facing.

    ![](../../../assets/cemc/calculus-and-vectors/5410ce39-ex3_4.png)

    **Step 4:** We form the Riemann sum. So we take the sum from $k = 1$ to $k = 4$ of the terms $f(c_k)\Delta x$ . And now we have values for all of these. $\Delta x$ is $\dfrac{1}{2}$. And we have our function values evaluated from step 3.

    $\begin{aligned}\sum_{k=1}^4 f(c_k)\Delta x &=f(c_1) \left ( \dfrac{1}{2}\right )+f(c_2) \left ( \dfrac{1}{2}\right )+f(c_3) \left ( \dfrac{1}{2}\right )+f(c_4) \left ( \dfrac{1}{2}\right ) \\&= \dfrac{-0.8}{2}+\dfrac{-0.2}{2}+\dfrac{0.5}{2}+\dfrac{0.9}{2}=0.2\end{aligned}$

    We see that the first two quantities in our sum are negative, as we'd expect from the graph of $x - 1$. And the last two terms in our sum are positive, again, as we saw in our picture.

##### Check Your Understanding A

###### Question 01—Version 1

<!-- -->

a.  When calculating $\mathrm{R}_4$ for $f(x)=2 \mathrm{e}^x$ over $[-3,1]$, what is the length of each of the subintervals $\Delta x$?
b.  What is the number of signed rectangles in the Riemann sum $\mathrm{R}_4$ that contribute to positive area?

###### Answer—Version 1

<!-- -->

a.  $\Delta x=1$
b.  $4$ positive signed rectangles

###### Feedback—Version 1

We divide the interval $[-3,1]$ into 4 equal subintervals of length

$$
\Delta x=\dfrac{(1-(-3))}{4}=1
$$

A rectangle contributes positive area if $f\left(c_k\right)$ is positive.

The sample points are the right endpoints of the subintervals:

$$
\begin{align*} c_1 &= -3+(1)=-2 \\ c_2 &= -3+2(1)=-1 \\ c_3 &= -3+3(1)=0 \\ c_4 &= -3+4(1)=1 \end{align*}
$$

Since $f(-2)\gt 0, f(-1) \gt 0, f(0) \gt 0$, and $f(1)\gt 0$ there are $4$ positive signed rectangles in the sum.

###### Question—Version 2

<!-- -->

a.  When calculating $\mathrm{L}_4$ for $f(x)=2 \mathrm{e}^x$ over $[-1,3]$, what is the length of each of the subintervals?
b.  What is the number of signed rectangles in the Riemann sum $\mathrm{L}_4$ that contribute to positive area?

###### Answer—Version 2

<!-- -->

a.  $\Delta x=1$
b.  $4$ positive signed rectangles

###### Feedback—Version 2

We divide the interval $[-1,3]$ into 4 equal subintervals of length

$$
\Delta x=\frac{(3-(-1))}{4}=1
$$

A rectangle contributes positive area if $f\left(c_k\right)$ is positive.

The sample points are the left endpoints of the subintervals:

$$
\begin{align*} c_1&=-1 \\ c_2&=-1+(1)=0 \\ c_3&=-1+2(1)=1 \\ c_4&=-1+3(1)=2 \end{align*}
$$

Since $f(-1)\gt 0, f(0)\gt 0, f(1)\gt 0$, and $f(2)\gt 0$ there are $4$ positive signed rectangles in the sum.

#### Example 3 — Part B

Calculate a Riemann sum for $f(x)=x-1$ over $[0,2]$ using $n=6$ and taking the sample points $c_k$ to be the right endpoints of the subintervals.

??? success "Solution"

    So here instead of going thoroughly through our algorithm, we're going to make sure that we hit all of the key points.

    **Step 1 — Partition:** We need to compute $\Delta x$, the length of the subintervals, which we get by dividing the total length of the interval by the number $n$, which in this case is $6$. And we get $\Delta x= \dfrac{2-0}{6} = \dfrac{1}{3}$.

    This tells us how to partition our interval from $0$ to $2$ by adding $\Delta x = \dfrac{1}{3}$ each time to get to our next point. So here we have $x_0=0$, $x_1=\dfrac{1}{3}$, $x_2=\dfrac{2}{3}$, $x_3=1$, $x_4=\dfrac{4}{3}$, $x_5 = \dfrac{5}{3}$, and $x_6 =2$.

    We have seven points, which is cutting our interval into six subintervals.

    **Step 2 — Sample points:** The question tells us how to pick these, it's not done randomly, so $c_k =$ right endpoints, so $c_1 = x_1=\dfrac{1}{3}$, $c_2=x_2=\dfrac{2}{3},\ldots,$ and in general

    $$
    c_k=x_k=\dfrac{k}{3}
    $$

    Now really, we can group the third and fourth part together as long as we're not drawing a picture here.

    **Steps 3 and 4 — Riemann sum:**

    Recall: $c_k = x_k$, $\Delta x = \frac{1}{3}$ and $f(x) = x-1$

    $$
    \begin{align*} \sum_{k=1}^n f(c_k)\Delta x & = \displaystyle \sum_{k=1}^6 f(x_k)\Delta x \\ & = f(x_1)\Delta x+f(x_2)\Delta x+f(x_3)\Delta x+f(x_4)\Delta x+f(x_5)\Delta x+f(x_6)\Delta x \\ & = \Delta x \left [ f\left (\dfrac{1}{3}\right )+f\left (\dfrac{2}{3}\right )+f\left (\dfrac{3}{3}\right )+f\left (\dfrac{4}{3}\right )+f\left (\dfrac{5}{3}\right )+f\left (\dfrac{6}{3}\right ) \right ] \\ & = \dfrac{1}{3} \left [-\dfrac{2}{3}-\dfrac{1}{3}+0+\dfrac{1}{3}+\dfrac{2}{3}+1 \right] = \dfrac{1}{3}\end{align*}
    $$

    So in part A and B, we have two different Riemann sums for the same function over the same interval. So again, these are just real numbers, but we want to keep in mind what we're actually doing here. What do the values of these Riemann sums actually tell us? What are these Riemann sums doing? Before we leave this module, we want to make a few comments to remind us of what's actually going on here.

### Check Your Understanding B

#### Question—Version 1

Calculate $\mathrm{L}_4$ for $f(x)=-2 x+8$ over $[4,8]$.

#### Answer—Version 1

$\mathrm{L}_4=-12$

#### Feedback—Version 1

$\mathrm{L}_4$ is the Riemann sum using $4$ subintervals, where the sample points are taken to be left endpoints of the subintervals.

The lengths of the $4$ subintervals are

$$
\dfrac{(8)-(4)}{4}=1
$$

Therefore we have

$$
x_0=4, x_1=5, x_2=6, x_3=7, x_4=8
$$

The sample points are the left endpoints

$$
\begin{align*} c_1 &=x_0=4 \\ c_2 &=x_1=5 \\ c_3 &=x_2=6 \\ c_4 &=x_3=7 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{L}_4 &=\sum_{k=1}^4 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(4) \Delta x+f(5) \Delta x+f(6) \Delta x+f(7) \Delta x \\ &=\Delta x(f(4)+f(5)+f(6)+f(7)) \\ &=(1)(0-2-4-6) \\ &=-12 \end{align*}
$$

![Calculating the area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/3cffd13a-quiz-02-case-Ln.png)

**Image description:** The interval $[4,8]$ is subdivided into $4$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its bottom left corner located at the value of $y=f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the bottom left corner of each rectangle.

#### Question—Version 2

Calculate $\mathrm{R}_3$ for $f(x)=x-3$ over $[3,6]$.

#### Answer—Version 2

$\mathrm{R}_3=6$

#### Feedback—Version 2

$\mathrm{R}_3$ is the Riemann sum using $3$ subintervals, where the sample points are taken to be right endpoints of the subintervals.

The lengths of the 3 subintervals are

$$
\dfrac{(6)-(3)}{3}=1
$$

Therefore we have

$$
x_0=3, x_1=4, x_2=5, x_3=6
$$

The sample points are the right endpoints

$$
\begin{align*} c_1&=x_1=4 \\ c_2&=x_2=5 \\ c_3&=x_3=6 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{R}_3 &=\sum_{k=1}^3 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(4) \Delta x+f(5) \Delta x+f(6) \Delta x \\ &=\Delta x(f(4)+f(5)+f(6)) \\ &=(1)(1+2+3) \\ &=6 \end{align*}
$$

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/c04fff12-quiz-02-case-Rn.png)

**Image description:** The interval $[3,6]$ is subdivided into $3$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its bottom left corner located at the value of $y=f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

## Lesson Part 4

### Comments

<!-- -->

1.  When calculating Riemann sums, of course, it's just a finite sum of numbers, so if we need to save time we can skip the pictures and skip step 3 entirely; however, while we are learning, we will generally include the pictures to help us keep track of what these Riemann sums are really “doing.”

    So for the example we just finished, can you use the graph of $f(x)=x-1$ over $[0,2]$ and the “net area” interpretation of Riemann sums to determine what these Riemann sums are approximating?

    Once you think about that, you might be able to figure out which of these two Riemann sums is actually doing a “better” job of approximating that value. If you can't see that right now, don't worry it'll become much clearer in the next module.

2.  In integral calculus, we are mostly interested in the limits of the Riemann sums as $n$ (the number of subintervals) goes to infinity.

    We will see in the next module that, for continuous functions, the choice of sample points doesn't matter as $n$ gets large.

    As such, we will generally pick the sample points uniformly as left endpoints, right endpoints, or midpoints of the subinterval, just like we did in our rectangular approximations.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |

## Review

### Question 01—Version 1

<!-- -->

a.  When calculating $\mathrm{R}_4$ for $f(x)=2 \mathrm{e}^x$ over $[-3,1]$, what is the length of each of the subintervals $\Delta x$?
b.  What is the number of signed rectangles in the Riemann sum $\mathrm{R}_4$ that contribute to positive area?

#### Answer—Version 1

<!-- -->

a.  $\Delta x=1$
b.  $4$ positive signed rectangles

#### Feedback—Version 1

We divide the interval $[-3,1]$ into 4 equal subintervals of length

$$
\Delta x=\dfrac{(1-(-3))}{4}=1
$$

A rectangle contributes positive area if $f\left(c_k\right)$ is positive.

The sample points are the right endpoints of the subintervals:

$$
\begin{align*} c_1 &= -3+(1)=-2 \\ c_2 &= -3+2(1)=-1 \\ c_3 &= -3+3(1)=0 \\ c_4 &= -3+4(1)=1 \end{align*}
$$

Since $f(-2)\gt 0, f(-1) \gt 0, f(0) \gt 0$, and $f(1)\gt 0$ there are $4$ positive signed rectangles in the sum.

### Question 01—Version 2

<!-- -->

a.  When calculating $\mathrm{L}_4$ for $f(x)=2 \mathrm{e}^x$ over $[-1,3]$, what is the length of each of the subintervals?
b.  What is the number of signed rectangles in the Riemann sum $\mathrm{L}_4$ that contribute to positive area?

#### Answer—Version 2

<!-- -->

a.  $\Delta x=1$
b.  $4$ positive signed rectangles

#### Feedback—Version 2

We divide the interval $[-1,3]$ into 4 equal subintervals of length

$$
\Delta x=\frac{(3-(-1))}{4}=1
$$

A rectangle contributes positive area if $f\left(c_k\right)$ is positive.

The sample points are the left endpoints of the subintervals:

$$
\begin{align*} c_1&=-1 \\ c_2&=-1+(1)=0 \\ c_3&=-1+2(1)=1 \\ c_4&=-1+3(1)=2 \end{align*}
$$

Since $f(-1)\gt 0, f(0)\gt 0, f(1)\gt 0$, and $f(2)\gt 0$ there are $4$ positive signed rectangles in the sum.

### Question 02—Version 1

Calculate $\mathrm{L}_4$ for $f(x)=-2 x+8$ over $[4,8]$.

#### Answer—Version 1

$\mathrm{L}_4=-12$

#### Feedback—Version 1

$\mathrm{L}_4$ is the Riemann sum using $4$ subintervals, where the sample points are taken to be left endpoints of the subintervals.

The lengths of the $4$ subintervals are

$$
\dfrac{(8)-(4)}{4}=1
$$

Therefore we have

$$
x_0=4, x_1=5, x_2=6, x_3=7, x_4=8
$$

The sample points are the left endpoints

$$
\begin{align*} c_1 &=x_0=4 \\ c_2 &=x_1=5 \\ c_3 &=x_2=6 \\ c_4 &=x_3=7 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{L}_4 &=\sum_{k=1}^4 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(4) \Delta x+f(5) \Delta x+f(6) \Delta x+f(7) \Delta x \\ &=\Delta x(f(4)+f(5)+f(6)+f(7)) \\ &=(1)(0-2-4-6) \\ &=-12 \end{align*}
$$

![Calculating the area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/3cffd13a-quiz-02-case-Ln.png)

**Image description:** The interval $[4,8]$ is subdivided into $4$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its bottom left corner located at the value of $y=f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the bottom left corner of each rectangle.

### Question 02—Version 2

Calculate $\mathrm{R}_3$ for $f(x)=x-3$ over $[3,6]$.

#### Answer—Version 2

$\mathrm{R}_3=6$

#### Feedback—Version 2

$\mathrm{R}_3$ is the Riemann sum using $3$ subintervals, where the sample points are taken to be right endpoints of the subintervals.

The lengths of the $3$ subintervals are

$$
\dfrac{(6)-(3)}{3}=1
$$

Therefore we have

$$
x_0=3, x_1=4, x_2=5, x_3=6
$$

The sample points are the right endpoints

$$
\begin{align*} c_1&=x_1=4 \\ c_2&=x_2=5 \\ c_3&=x_3=6 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{R}_3 &=\sum_{k=1}^3 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(4) \Delta x+f(5) \Delta x+f(6) \Delta x \\ &=\Delta x(f(4)+f(5)+f(6)) \\ &=(1)(1+2+3) \\ &=6 \end{align*}
$$

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/c04fff12-quiz-02-case-Rn.png)

**Image description:** The interval $[3,6]$ is subdivided into $3$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its bottom left corner located at the value of $y=f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

## Exercises

1.  Write out the following finite sums using sigma notation.

    <!-- -->

    a.  $1^2 + 2^2 + 3^2 + 4^2 + 5^2$
    b.  $\sqrt{4} + \sqrt{5} + \sqrt{6} + \cdots + \sqrt{10}$
    c.  $1^3 + 2^3 + 3^3 + \cdots + n^3$
    d.  $7 + 9 + 11 + \cdots + 17$
    e.  $2 + 4 + 8 + 16 + \cdots + 128$

2.  Write out all the terms in each sum, then compute the value of the sum.

    <!-- -->

    a.  $\displaystyle \sum_{k=1}^{5} (7k - 2)$
    b.  $\displaystyle \sum_{k=3}^{7} 1^k$
    c.  $\displaystyle \sum_{k=5}^{6} k^3$
    d.  $\displaystyle \sum_{k=1}^{10} 3$
    e.  $\displaystyle \sum_{k=2}^{6} (k^2 + k)$

3.  Consider the following graph of a continuous function, $f(x)$: ![f(0)=4, f(0.5)=3, f(1)=5, f(1.5)=4, f(2)=4.5, f(2.5)=5.5, f(3)=5 approximately](../../../assets/cemc/calculus-and-vectors/b67bfa5e-exercise3.png)\
    Use the graph to calculate the Riemann sums $R_3$, $L_3$, and $M_3$ of $f(x)$ over the interval $[0, 3]$.

4.  <!-- -->

    a.  Calculate the Riemann sums $R_1$, $R_2$, and $R_4$ for $f(x) = 2x - 3$ over the interval $[0, 4]$.
    b.  Find the exact value of the net area bounded by $f(x)$ and the $x$-axis over the given interval by sketching the function. Compare this answer to your approximations from a).

5.  <!-- -->

    a.  Calculate the Riemann sums $M_1$, $M_3$, and $M_6$ for $f(x) = 1 - 3x$ over the interval $[-1, 2]$.
    b.  Find the exact value of the net area bounded by $f(x)$ and the $x$-axis over the given interval by sketching the function. Compare this answer to your approximations from a).

6.  Calculate the Riemann sum $L_4$ for the function $f(x) = x^2 - 1$ over the interval $[0, 1]$.

7.  Calculate the Riemann sum $R_6$ for the function $f(x) = 5 - x^3$ over the interval $[-3, 3]$.

8.  The region bounded by the function $f(x) = \sqrt{x^2 + 1}$, the $x$-axis, and the two vertical lines $x = 0$ and $x = 1$ has an area of $A \approx 1.147793575$, when rounded to $9$ decimal places of accuracy. Calculate the Riemann sums $L_3$, $L_4$, and $L_5$ for the function $f(x) = \sqrt{x^2 + 1}$ over the interval $[0, 1]$ and determine how accurately they are approximating the area in question.

9.  Consider the polynomial $f(x) = 5x^3 - 5x^2 - 10x$.

    <!-- -->

    a.  Sketch the function $f(x)$ over the interval $[-1, 2 ]$ by first writing this polynomial in factored form.
    b.  How many regions are bounded by the function $f(x)$ and the $x$-axis over $[-1, 2]$? Are they positive areas or negative areas?
    c.  Compute the Riemann sum $M_3$ for $f(x)$ over the interval $[-1, 0]$. What is this Riemann sum approximating?
    d.  Compute the Riemann sum $M_4$ for $f(x)$ over the interval $[0, 2]$. What is this Riemann sum approximating?
    e.  Compute the Riemann sum $M_6$ for $f(x)$ over the interval $[-1, 2]$. What is this Riemann sum approximating?

10. Calculate the Riemann sums $M_3$, $L_4$, and $R_6$ for the function $f(x) = \sin^2{x}$ over $[0, \pi]$. What do you notice about the Riemann sums?

??? success "Answers"

    1.  <!-- -->

        a.  $\displaystyle \sum_{k=1}^{5}k^{2}$
        b.  $\displaystyle \sum_{k=4}^{10} \sqrt{k}$
        c.  $\displaystyle \sum_{k=1}^{n} k^{3}$
        d.  $\displaystyle \sum_{k=4}^{9} (2k-1) = \displaystyle \sum_{k=3}^{8} (2k+1)$
        e.  $\displaystyle \sum_{k=1}^{7} 2^{k}$

    2.  <!-- -->

        a.  $95$
        b.  $5$
        c.  $341$
        d.  $30$
        e.  $110$

    3.  $R_3 = 14.5$; $L_3 = 13.5$; $M_3 = 13$

    4.  <!-- -->

        a.  $R_1 = 20$, $R_2 = 12$, $R_4 = 8$
        b.  Net area is $4$; $R_4$ is double the exact value of the net area.

    5.  <!-- -->

        a.  $M_1 = M_3 = M_6 = -\frac{3}{2}$
        b.  The exact net area is $A = -\frac{3}{2}$ and so each of the Riemann sum approximations in a) is computing the correct answer.

    6.  $L_4 = -\frac{25}{32} = -0.78125$

    7.  $R_6 = 3$

    8.  $L_3 \approx 1.085314326$\
        $L_4 \approx 1.099702599$\
        $L_5 \approx 1.108730418$\
        $L_3$ is the least accurate approximation; $L_5$ is the most accurate approximation.

    9.  <!-- -->

        a.  $f(x) = x^3 - x^2 - 2x = x(x + 1)(x - 2)$\
            ![Graph of y=x(x+1)(x-2)](../../../assets/cemc/calculus-and-vectors/6cff11a4-answer9a.png)
        b.  There are two regions. The region over the interval $[-1, 0]$ is above the $x$-axis and hence is positive area; the region over the interval $[0, 2]$ is below the $x$-axis and so contributes negative area.
        c.  Over $[-1,0]$, $M_{3} = \dfrac{1}{3}\left[\dfrac{85}{108} + \dfrac{5}{4} + \dfrac{65}{108}\right] = \dfrac{95}{108} \approx 0.8796$. This sum is approximating the area bounded by $f(x)$ and the $x$-axis over the interval $[-1,0]$ (using 3 rectangles).
        d.  Over $[0,2]$, $M_{4}=\dfrac{1}{2} \left[ -\dfrac{35}{32} - \dfrac{105}{32} - \dfrac{135}{32} - \dfrac{77}{32} \right] = -\dfrac{11}{2} = -5.5$. This sum is approximating the *negative* of the area bounded by $f(x)$ and the $x$-axis over the interval $[-0,2]$ (using 4 rectangles).
        e.  Over $[-1,2]$, $M_{6}= \dfrac{1}{2} \left[ \dfrac{33}{32}+\dfrac{27}{32}-\dfrac{35}{32} - \dfrac{105}{32} - \dfrac{135}{32} - \dfrac{77}{32} \right] = -\dfrac{73}{16} = -4.5625$. This sum is approximating the *net area* bounded by $f(x)$ and the $x$-axis over the entire interval $[-1,2]$ (using 6 rectangles).

    10. $M_3 = \frac{\pi}{2}$\
        $L_4 = \frac{\pi}{2}$\
        $R_6 = \frac{\pi}{2}$\
        Each Riemann approximation gives the same value; in fact, it is the exact value of the definite integral.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\displaystyle \sum_{k=1}^{5} (7k-2) = 5 + 12 + 19+ 26 + 33 = 95$
        b.  $\displaystyle \sum_{k=3}^{7} 1^{k} = 1^{3}+1^{4}+1^{5}+1^{6}+1^{7}= 1+1+1+1+1= 5$
        c.  $\displaystyle \sum_{k=5}^{6} k^{3} = 5^{3} + 6^{3} = 125 + 216 = 341$
        d.  $\displaystyle \sum_{k=1}^{10} 3 = 3+3+3+3+3+3+3+3+3+3 = 10\cdot 3 = 30$
        e.  $\displaystyle \sum_{k=2}^{6} (k^{2} + k) = 6 + 12+ 20+ 30 + 42 = 110$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  For $R_{1}$: $\Delta x = \frac{4-0}{1} = 4$, so $x_{0} = 0$ and $x_{1} = 4$. We are using the right endpoints as sample points, so $c_{1} = x_{1} = 4$ and

            $$
            R_{1} = \displaystyle \sum_{k=1}^{1} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{1} f(x_{k}) \Delta x = f(x_{1}) \Delta x = f(4) \cdot 4 = 5 \cdot 4 = 20.
            $$

            For $R_{2}$: $\Delta x = \frac{4-0}{2} = 2$, so $x_{0} = 0,x_{1} = 2$ and $x_{2} = 4$. We are using the right endpoints as sample points, so $c_{1} = x_{1} = 4$ and $c_{2} = x_{2} = 2$ and

            $$
            \begin{align*} R_{2} &= \displaystyle \sum_{k=1}^{2} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{2} f(x_{k}) \Delta x \\ &= f(x_{1})\Delta x + f(x_{2}) \Delta x\\ &= 2 \left[ f(2) + f(4)\right]\\ &= 2 \left[1 + 5\right] \\ &= 12 \end{align*}
            $$

            For $R_{4}$: We have $\Delta x = \frac{4-0}{4} = 1$, so $x_{0} = 0,x_{1} = 1,x_{2} = 2,x_{3} = 3$ and $x_{4} = 4$. We are using the right endpoints as sample points, so $c_{k} = x_{k} = k$ and

            $$
            \begin{align*} R_{4} &= \displaystyle \sum_{k=1}^{4} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{4} f(x_{k}) \Delta x \\ &= f(x_{1})\Delta x + f(x_{2}) \Delta x+f(x_{3}) \Delta x+f(x_{4}) \Delta x\\ &= \Delta x \cdot \left[ f(1) + f(2) + f(3) + f(4)\right]\\ &= 1\cdot \left[-1+1+3+5 \right] \\ &= 8 \end{align*}
            $$

        b.  The area between the curve $f(x) = 2x-3$ and the $x$-axis over $[0,4]$ consists of one negative triangular area over the interval $[0,1.5]$ and one positive triangular area over the interval $[1.5,4]$.

            ![Graph of 2x-3 with region between the line and the x-axis shaded](../../../assets/cemc/calculus-and-vectors/cec07fac-solution4b.png)

            The triangle lying below the $x$-axis has base $1.5$ and height $3$ and the triangle lying above the $x$-axis has base $2.5$ and height $5$, so the net area is

            $$
            A =\frac{1}{2} (2.5)(5) - \frac{1}{2}(1.5)(3) = \frac{1}{2}(12.5 - 4.5) = 4.
            $$

            It appears that the Riemann sum $R_{4}$ calculated in part a) is double the exact value of the net area.

    5.  There is no solution provided for this question.

    6.  Since $n=4$, $\Delta x = \frac{1-0}{4} = \frac{1}{4}$, so $x_{0} = 0$, $x_{1} = \frac{1}{4}$, $x _{2} = \frac{1}{2}$, $x_{3} = \frac{3}{4}$, and $x_{4} = 1$. Taking the sample points to be the left endpoints of the intervals, $c_{k} = x_{k-1}$. Therefore, the Riemann sum is

        $$
        \begin{align*} L_{4} &= \displaystyle \sum_{k=1}^{4} f(c_{k}) \Delta x \\ &= \displaystyle \sum_{k=1}^{4} f(x_{k-1}) \Delta x\\ &= f(x_{0}) \Delta x +f(x_{1}) \Delta x+f(x_{2}) \Delta x+f(x_{3}) \Delta x\\ &= \Delta x \left[ f\left(0\right) + f\left(\frac{1}{4}\right) + f\left(\frac{1}{2}\right) + f\left(\frac{3}{4}\right) \right]\\ &= \frac{1}{4} \left[ -1 - \frac{15}{16} - \frac{12}{16} - \frac{7}{16}\right]\\ &= \frac{1}{4}\left[-\frac{50}{16}\right]\\ &= -\frac{25}{32} = -0.78125 \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  $n=3$: $\Delta x = \frac{1-0}{3} = \frac{1}{3}$, so $x_{0} = 0$, $x_{1} = \frac{1}{3}$, $x_{2} = \frac{2}{3}$, and $x_{3} = \frac{3}{3}=1$. Using the left endpoints as sample points, $c_{1} = x_{0}$, $c_{2} = x_{1}$, and $c_{3} = x_{2}$ and therefore

        $$
        \begin{align*} L_{3} &= \displaystyle \sum_{k=1}^{3} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{3} f(x_{k-1}) \Delta x \\ &= f(x_{0}) \Delta x + f(x_{1}) \Delta x + f(x_{2}) \Delta x \\ &= \frac{1}{3} \left[ f\left(0\right) + f\left(\frac{1}{3}\right) + f\left(\frac{2}{3}\right) \right]\\ &= \frac{1}{3} \left[ 1 + \frac{\sqrt{10}}{3} + \frac{\sqrt{13}}{3}\right] \\ &\approx 1.085314326. \end{align*}
        $$

        $n=4$: $\Delta x = \frac{1-0}{4} = \frac{1}{4}$ so $x_{0} = 0$, $x_{1} = \frac{1}{4}$, $x_{2} = \frac{2}{4} = \frac{1}{2}$, $x_{3} = \frac{3}{4}$, and $x_{4} = \frac{4}{4}=1$. Again, $c_{k} = x_{k-1}$ for $k=1, 2, 3, 4$ and therefore

        $$
        \begin{align*} L_{4} &= \displaystyle \sum_{k=1}^{4} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{4} f(x_{k-1}) \Delta x \\ &= \frac{1}{4} \left[ f\left(0\right) + f\left(\frac{1}{4}\right) +f\left(\frac{1}{2}\right) + f\left(\frac{3}{4}\right) \right]\\ &= \frac{1}{4} \left[ 1 + \frac{\sqrt{17}}{4} + \frac{\sqrt{20}}{4} +\frac{5}{4} \right] \\ &\approx 1.099702599. \end{align*}
        $$

        $n=5$: $\Delta x = \frac{1-0}{5} = \frac{1}{5}$ so $x_{0} = 0$, $x_{1} = \frac{1}{5}$, $x_{2} = \frac{2}{5}$, $x_{3} = \frac{3}{5}$, $x_{4} = \frac{4}{5}$, and $x_{5} = \frac{5}{5} = 1$. Again, $c_{k} = x_{k-1}$ for $k=1, 2, 3, 4, 5$ and therefore

        $$
        \begin{align*} L_{5} &= \displaystyle \sum_{k=1}^{5} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{5} f(x_{k-1}) \Delta x \\ &= \frac{1}{5} \left[ f\left(0\right) + f\left(\frac{1}{5}\right) +f\left(\frac{2}{5}\right) + f\left(\frac{3}{5}\right) + f\left(\frac{3}{5}\right)\right]\\ &= \frac{1}{5} \left[ 1 + \frac{\sqrt{26}}{5} + \frac{\sqrt{29}}{5} + \frac{\sqrt{34}}{5} + \frac{\sqrt{41}}{5} \right] \\ &\approx 1.108730418. \end{align*}
        $$

        All three approximations are correct up to one decimal place. The Riemann sum $L_{3}$ is farthest from the actual value, and $L_{5}$ is the closest.

    9.  There is no solution provided for this question.

    10. $M_{3}$ for $\sin^{2}(x)$ over $[0,\pi]$: As $n=3$ we have $\Delta x = \frac{\pi-0}{3} = \frac{\pi}{3}$, so we have $x_{0} = 0$, $x_{1} = \frac{\pi}{3}$, $x_{2} = \frac{2\pi}{3}$, $x_{3} = \pi$. We are using the midpoints as our sample points so we have $c_{1} = \frac{\pi}{6}$, $c_{2} = \frac{\pi}{2}$, and $c_{3} = \frac{5\pi}{5}$.

        $$
        \begin{align*} M_{3} &= \displaystyle \sum_{k=1}^{3} f(c_{k}) \Delta x\\ &= \frac{\pi}{3} \left[ f\left(\frac{\pi}{6}\right) + f\left(\frac{\pi}{2}\right)+ f\left(\frac{5\pi}{6}\right)\right] \\ &= \frac{\pi}{3} \left[ \sin^{2}\left(\frac{\pi}{6}\right) + \sin^{2}\left(\frac{\pi}{2}\right)+ \sin^{2}\left(\frac{5\pi}{6}\right)\right] \\ &= \frac{\pi}{3} \left[ \left(\frac{1}{2}\right)^{2} + \left(1\right)^{2}+ \left(\frac{1}{2}\right)^{2}\right] \\ &= \frac{\pi}{3}\left[ \frac{1}{4} + 1 + \frac{1}{4}\right] = \frac{\pi}{3} \left[\frac{3}{2}\right] = \frac{\pi}{2}. \end{align*}
        $$

        $L_{4}$ for $\sin^{2}(x)$ over $[0,\pi]$: As $n=4$ we have $\Delta x = \frac{\pi}{4}$, so we have $x_{0} = 0, x_{1} = \frac{\pi}{4}$, $x_{2} = \frac{\pi}{2}$, $x_{3} = \frac{3\pi}{4}$, and $x_{4} = \pi$. We are using the left endpoints as our sample points so we have $c_{k} = x_{k-1}$ for $k=1,2,3,4$.

        $$
        \begin{align*} L_{4} &= \displaystyle \sum_{k=1}^{4} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{4} f(x_{k-1}) \Delta x \\ &= \frac{\pi}{4} \left[ f(0) + f\left(\frac{\pi}{4}\right) + f\left(\frac{\pi}{2}\right)+ f\left(\frac{3\pi}{4}\right)\right] \\ &= \frac{\pi}{4} \left[ \sin^{2}(0) + \sin^{2}\left(\frac{\pi}{4}\right) + \sin^{2}\left(\frac{\pi}{2}\right)+ \sin^{2}\left(\frac{3\pi}{4}\right)\right] \\ &= \frac{\pi}{4} \left[ (0)^{2}+ \left(\frac{1}{\sqrt{2}}\right)^{2} + \left(1\right)^{2}+ \left(\frac{1}{\sqrt{2}}\right)^{2} \right] \\ &= \frac{\pi}{4}\left[ \frac{1}{2} + 1 + \frac{1}{2}\right] = \frac{\pi}{4} \left[2\right] = \frac{\pi}{2} . \end{align*}
        $$

        $R_{6}$ for $\sin^{2}(x)$ over $[0,\pi]$: As $n=6$ we have $\Delta x = \frac{\pi}{6}$, so we have $x_{0} = 0$, $x_{1} = \frac{\pi}{6}$, $x_{2} = \frac{\pi}{3}$, $x_{3} = \frac{\pi}{2}$, $x_{4} = \frac{2\pi}{3}$, $x_{5} = \frac{5\pi}{6}$, and $x_{6} = \pi$. We are using the right endpoints as our sample points so we have $c_{k} = x_{k}$ for $k=1,2,3,4,5,6$.

        $$
        \begin{align*} R_{6} &= \displaystyle \sum_{k=1}^{6} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{6} f(x_{k}) \Delta x \\ &= \frac{\pi}{6} \left[ f\left(\frac{\pi}{6}\right) + f\left(\frac{\pi}{3}\right)+ f\left(\frac{\pi}{2}\right)+ f\left(\frac{2\pi}{3}\right)+ f\left(\frac{5\pi}{6}\right)+ f\left(\pi\right)\right] \\ &= \frac{\pi}{6} \left[ \sin^{2}\left(\frac{\pi}{6}\right) + \sin^{2}\left(\frac{\pi}{3}\right)+ \sin^{2}\left(\frac{\pi}{2}\right)+ \sin^{2}\left(\frac{2\pi}{3}\right)+ \sin^{2}\left(\frac{5\pi}{6}\right)+ \sin^{2}\left(\pi\right)\right] \\ &= \frac{\pi}{6} \left[ \left(\frac{1}{2}\right)^{2} + \left(\frac{\sqrt{3}}{2}\right)^{2} + \left(1\right)^{2}+ \left(\frac{\sqrt{3}}{2}\right)^{2}+ \left(\frac{1}{2}\right)^{2}+\left(0\right)^{2} \right] \\ &= \frac{\pi}{6}\left[ \frac{1}{4} + \frac{3}{4}+ 1 + \frac{3}{4} + \frac{1}{4} + 0\right] = \frac{\pi}{6} \left[3\right] = \frac{\pi}{2}. \end{align*}
        $$

        Therefore, they are all the same. In fact, the Riemann sums not only approximate the value of the definite integral $\displaystyle \int_{0}^{\pi} \sin^{2}(x)~dx$, they give the *exact* value.
