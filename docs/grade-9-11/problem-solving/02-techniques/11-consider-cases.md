---
title: "Consider cases"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1033"
course: "Problem Solving and Mathematical Discovery"
---

# Consider cases

## Written solution — Problem 52

!!! info ""

    **Problem 52**

    Determine all values of $x$ for which $0 \lt \dfrac{x^2-11}{x+1} \lt 7$.

??? success "Solution"

    We consider two cases: $x \gt -1$ (that is, $x+1 \gt 0$) and $x\lt -1$ (that is, $x+1\lt 0$). Note that $x \neq -1$.

    **Case 1: $x\gt -1$**

    We take the given inequality $0 \lt \dfrac{x^2-11}{x+1} \lt 7$ and multiply through by $x+1$, which is positive, to obtain $0 \lt x^2 - 11 \lt 7x+7$.

    Thus, $x^2-11\gt 0$ and $x^2-11 \lt 7x+7$.

    From the first, we obtain $x^2 \gt 11$ and so $x \gt \sqrt{11}$ or $x \lt -\sqrt{11}$.

    Since $x\gt -1$, then $x\gt \sqrt{11}$. (Note that $-\sqrt{11}\lt -1$.)

    From the second, we obtain $x^2-7x-18 \lt 0$ or $(x-9)(x+2) \lt 0$. Thus, $-2\lt x\lt 9$. (Since $y=x^2-7x-18$ represents a parabola opening upwards, its $y$-values are negative between its $x$-intercepts.)

    Since $x\gt -1$ and $-2\lt x\lt 9$, then $-1\lt x\lt 9$.

    Since $x\gt \sqrt{11}$ and $-1\lt x\lt 9$, then the solution in this case is $\sqrt{11}\lt x\lt 9$.

    **Case 2: $x\lt -1$**

    We take the given inequality $0 \lt \dfrac{x^2-11}{x+1} \lt 7$ and multiply through by $x+1$, which is negative, to obtain $0 \gt x^2 - 11 \gt 7x+7$.

    Thus, $x^2-11\lt 0$ and $x^2-11 \gt 7x+7$.

    From the first, we obtain $x^2 \lt 11$ and so $-\sqrt{11} \lt x \lt \sqrt{11}$.

    Since $x\lt -1$ and $-\sqrt{11} \lt x \lt \sqrt{11}$, then $-\sqrt{11} \lt x \lt -1$.

    From the second, we obtain $x^2-7x-18 \gt 0$ or $(x-9)(x+2) \gt 0$. Thus, $x\lt -2$ or $x\gt 9$. (Since $y=x^2-7x-18$ represents a parabola opening upwards, its $y$-values are positive outside its $x$-intercepts.)

    Since $x\lt -1$, we obtain $x\lt -2$.

    Since $-\sqrt{11} \lt x \lt -1$ and $x\lt -2$, then the solution in this case is $-\sqrt{11}\lt x\lt -2$.

    In summary, the values of $x$ for which $0 \lt \dfrac{x^2-11}{x+1} \lt 7$ those $x$ with $-\sqrt{11}\lt x\lt -2$ and those $x$ with $\sqrt{11}\lt x\lt 9$. $\square$

In some problems, there is great advantage to breaking the problem into more than one case.

For example:

<!-- -->

-   Problem 2. We saw this when we divided up the tilings of a 2 by 6 rectangle into a number of categories.
-   Problems 46 to 48. We saw this earlier in "work systematically" in these problems, although we didn't formally call these cases.

Considering cases can be a good way of breaking a harder problem into simpler problems. This can divide things into easier-to-understand or solve chunks. Considering cases is often a good strategy in counting problems. We'll see this later on.

Breaking a problem into cases might be necessary depending on the components of the problem. We'll see this as well shortly.

!!! info ""

    **Problem 50**

    A palindrome is a positive integer that is the same when read forwards or backwards. For example, $1331$ is a palindrome. Determine the number of palindromes between $1000$ and $10\,000$ that are multiples of $6$.

There are some elements of this problem that should remind you of Problem 46.

## Strategy

Observe:

<!-- -->

-   Each such palindrome must have four digits, and so must be of the form $ABBA$.\
    (Making these connections is easy to skip, but it's important to take the time to do this, as this really helps focus our thinking.)
-   To be divisible by $6$, an integer must be divisible by $2$ and by $3$.
-   To be divisible by $3$, we need the sum of the digits to be divisible by $3$.
-   To be divisible by $2$, we need the last digit to be even. Here the digit $A$ must be even.
-   Combining, we need the sum of the digits, $2A+2B$, to be divisible by $3$ and we need $A$ to be even.

Since there are not many possible values for $A$, we can now consider each one separately.

## Narrated solution

Since $1000$ and $10\,000$ are not palindromes, then every palindrome between $1000$ and $10\,000$ has four digits and so has the form $ABBA$ for some digits $A$ and $B$ with $A \neq 0$.

An integer is divisible by $6$ whenever it is divisible by $2$ and divisible by $3$.

Since we want $ABBA$ to be even, then $A$ must be even.

Therefore, $A=2$, $A=4$, $A=6$, or $A=8$.

For a positive integer to be divisible by $3$, the sum of its digits must be divisible by $3$.

We look at each possible value for $A$ separately and determine values of $B$ that give palindromes that are divisible\
by $6$.

### Case 1: $A=2$

Here, $ABBA=2BB2$.

The sum of its digits is $2+B+B+2=2B+4$.

**Now we want to determine all digits $B$ for which $2B+4$ is divisible by 3.**

Since $B$ is at most $9$, then $2B+4$ is at most $2(9)+4=22$.

Also, $2B+4$ is even because $2B+4=2(B+2)$.

Thus, $2B+4$ must be an even multiple of $3$ that is at most $22$.

Therefore, $2B+4$ could equal $6$, $12$, or $18$.

If $2B+4=6$, then $2B=2$ or $B=1$.

If $2B+4=12$, then $2B=8$ or $B=4$.

If $2B+4=18$, then $2B=14$ or $B=7$.

(Alternatively, we could have in fact checked each of the values of $B$ from $0$ to $9$ individually by dividing $2BB2$ by $6$.)

### Case 2: $A=4$

Here, $ABBA=4BB4$.

Using a similar method to that in Case 1, we determine that the possible values of $B$ for which $4BB4$ is divisible by $6$ are $B=2,5,8$.

### Case 3: $A=6$

Here, $ABBA=6BB6$.

Using a similar method to that in Case 1, we determine that the values of $B$ for which $6BB6$ is divisible by $6$ are $B=0,3,6,9$.

### Case 4: $A=8$

Here, $ABBA=8BB8$.

Using a similar method to that in Case 1, we determine that the values of $B$ for which $8BB8$ is divisible by $6$ are $B=1,4,7$.

### Putting it all together

Therefore, there are $3+3+4+3=13$ palindromes between $1000$ and $10\,000$ that are multiples of $6$. $\square$

!!! info ""

    **Problem 51**

    A rectangular flag is divided into four triangles, labelled Left, Right, Top, and Bottom, as shown.

    ![Diagonals are drawn in the rectangle to create the four triangles. Left and Right both share an edge with Top and Bottom.](../../../assets/cemc/problem-solving/57bcb09c-flag.svg)

    Each triangle is to be coloured one of red, white, blue, green, and purple so that no two triangles that share an edge are the same colour. How many different flags can be made?

## Strategy

A counting problem like this almost certainly can benefit from being broken down into smaller problems.

How would you break this problem down into smaller problems? Think about this.

A really good way to do this is by the number of colors used. Can you see other ways of breaking this into simpler problems?

## Narrated solution

Since there are four triangular sections in each flag, then at most four colours can be used in a single flag.

Since no two adjacent triangles are the same colour, then at least two colours must be used. (For example, the sections Top and Left must be different colours because they share an edge.)

Therefore, the number of different colours used must be $2$, $3$, or $4$. We found the max. We found the min. And let's look in between.

Now we can count the number of possible flags in each case.

### Case 1: Two colours

We call the colours A and B. Assign the colour A to Top.

Since left and right cannot be colored A and there is only one other color, then left and right are both colored B.

Now Bottom cannot be coloured B, since it shares an edge with left and right, so Bottom must be coloured A. This gives us the configuration shown. A quick scan shows that this configuration does not violate the rules of the problem.

![](../../../assets/cemc/problem-solving/23c04887-flag1.svg)

**Now let's count:**

There are $5$ possible colours for A (each of the $5$ choices).

For each of these $5$ choices, there are $4$ possible colours for B.

Therefore, there are $5\times 4 = 20$ possible flags in this case. (Once A is chosen, B can be any one of the remaining four colors.)

### Case 2: Four colours

Now, you might wonder why I'm not doing three colors next. Well, personally, I prefer to get easier cases out of the way first rather than necessarily doing them in order. I think that this is psychologically easier for the reader, and perhaps the solver. It makes us feel like we're making some progress.

In Case 2, we call the colours A, B, C, and D.

Since there are $4$ sections and $4$ colours used, then each section is a different colour. We label them as shown.

![In the flag, Top is labelled with A, Right with C, Bottom with D, and Left with B.](../../../assets/cemc/problem-solving/207ce66b-flag2.svg)

A quick scan shows that this configuration does not violate the given rule.

**Now we count:**

There are $5$ possible colours for A.

For each of these $5$ choices, there are $4$ possible colours for B.

For each of these combinations, there are $3$ possible colours for C and $2$ possible colours for D.

Therefore, there are $5 \times 4 \times 3 \times 2= 120$ possible flags in this case.

### Case 3: Three colours

We call the colours A, B, and C.

We'll assign the color A to Top.

Since the left cannot be A, we assign it to B. Section Right cannot be A, so it could be B or C.

This gives two possible configurations.

<!-- -->

1.  If B is on the right, then in order to use all three colors, the bottom must be C.\
    ![](../../../assets/cemc/problem-solving/5d25a9ed-flag4.svg)
2.  If C is on the right, then the bottom, which shares an edge with each of left and right, must be A. \
    ![](../../../assets/cemc/problem-solving/591014eb-flag3.svg)

A quick scan shows that neither configuration violates the given rule.

**Now let's count:**

In each configuration, there are $5$ possible colours for A.

For each of these $5$ choices, there are $4$ possible colours for B.

For each of these combinations, there are $3$ possible colours for C.

Since there are $2$ such configurations, then there are $2 \times (5 \times 4 \times 3) = 120$ possible flags in this case.

Adding up our totals from the three cases, there are $20+120+120=260$ possible flags. $\square$

!!! info ""

    **Problem 52**

    Determine all values of $x$ for which $0 \lt \dfrac{x^2-11}{x+1} \lt 7$.

Certain types of algebraic problems naturally create the need to consider cases.

One approach to this problem would be to multiply through by $x+1$ To do this, though, we have to consider whether $x+1$(what we are multiplying by) is positive or negative.

## Sketch of solution

We consider two cases: $x\gt -1$(that is $x+1$ positive) and $x \lt -1$ (that is, $x+1$ negative). Note that $x$ cannot equal $-1$.

### Case 1: $x \gt -1$

We take the given inequality, $0 \lt \dfrac{x^2-11}{x+1} \lt 7$, and multiply through by $x+1$ (which is positive) to obtain $0 \lt x^2 - 11 \lt 7x+7$. (That is, $x^2 - 11 \gt 0$, and $x^2 - 11 \lt 7x+7$.)

We solve each inequality separately, incorporate the restriction that $x \gt -1$, and obtain $\sqrt{11} \lt x \lt 9$.

You'll note that we've skipped a whole pile of steps. You are welcome to fill in these details, if you'd like. But what I really want you to get out of this is the consideration of cases that is necessary for this type of problem.

### Case 2: $x \lt -1$

We take the given inequality, $0 \lt \dfrac{x^2-11}{x+1} \lt 7$, multiply through by $x+1$ (which is negative), and obtain $0 \gt x^2 - 11 \gt 7x+7$.

We solve each inequality separately, incorporate the restriction that $x \lt -1$, and obtain $-\sqrt{11} \lt x \lt -2$.

In summary, the values of $x$ for which the original inequalities hold, $0 \lt \dfrac{x^2-11}{x+1} \lt 7$, are those $x$ with $-\sqrt{11} \lt x \lt -2$ and those $x$ with $\sqrt{11} \lt x \lt 9$.

Among other things, this kind of example is really good practice in dealing with the mathematical operators AND and OR, which is which, where? These are important questions.

## Written solution

See the side navigation for a formal written solution to Problem 52.

!!! info ""

    **Problem 53**

    A function $f$ is defined so that if $n$ is an odd integer, then $f(n) = n-1$, and if $n$ is an even integer, then $f(n) = n^2-1$. For example, if $n = 15$, then $f(n)=14$, and if $n = -6$, then $f(n) = 35$, since $15$ is an odd integer and $-6$ is an even integer. Determine all integers $n$ for which $f(f(n))=3$.

Here, the problem is explicitly created so that it cannot be done without considering cases, since the given function is defined differently for different values of $n$ and not in a way that can be easily combined together.

The most natural thing to do here is to start with $n$ being even or odd, then try to analyze the parity of $f(n)$. And then, figure out what's going on with $f(f(n))$.

## Narrated solution

We consider the cases of $n$ even and $n$ odd separately.

Suppose that $n$ is even.

Then $n^2$ is even and so $f(n) = n^2-1$ must be odd.

Thus,

$$
\begin{align*} f(f(n)) &=f(n^2-1) \\ &=(n^2-1)-1 &\text{ since }n^2-1 \text{ is odd}\\ &=n^2-2 \end{align*}
$$

since $f(m) = m -1$ when $m$ is odd.

For $n$ to be even and $f(f(n))=3$, we must have $n^2 - 2 = 3$ or $n^2 = 5$.

There are no integer solutions to this equation, and so there are no solutions in this case

Suppose now that $n$ is odd.

Then $f(n) = n-1$ must be even.

Thus,

$$
\begin{align*} f(f(n)) &= f(n-1) \\ &= (n-1)^2-1 \\ &= n^2-2n+1-1 \\ &= n^2-2n \end{align*}
$$

For $n$ to be odd and $f(f(n))=3$, we must have $n^2 - 2n = 3$ or $n^2 - 2n - 3 = 0$.

Factoring and solving, we obtain $(n-3)(n+1)=0$ and so $n=3$ or $n=-1$, both of which are odd.

There were no solutions in the case that $n$ is even. And there are two solutions in the case that $n$ is odd.

Thus, the integers $n$ for which $f(f(n)) = 3$ are $n=3$ and $n=-1$. $\square$

We can check by substitution that each of these satisfies the original equation. In fact, we **should** check by substitution that each of these satisfies the original equation, particularly in a problem like this, where we have cases to consider.

!!! info ""

    **Problem 54**

    If $p$ and $q$ are positive integers, $\max(p,q)$ is the maximum of $p$ and $q$ and $\min(p,q)$ is the minimum of $p$ and $q$. For example, $\max(30,40)=40$ and $\min(30,40)=30$. Also, $\max(30,30)=30$ and $\min(30,30)=30$.

    Determine the number of ordered pairs $(x,y)$ that satisfy the equation

    $$
    \max(60,\min(x,y))=\min(\max(60,x),y)
    $$

    where $x$ and $y$ are positive integers with $x\leq100$ and $y \leq 100$.

Here's one final problem, in which considering cases is useful.

This problem and its analysis are quite complicated. In this problem there are three numbers, one known ($60$) and two unknown ($x$ and $y$). There are also two functions ($\max$ and $\min$) whose output depends on the relative size of these three numbers.

These two facts together suggest that splitting into cases should be sensible. Before proceeding, let's make sure that we understand the various components.

## Understanding the problem

Suppose, for example, that $60 \leq x \leq y$.

Then, $\min(x,y)=x$, so $\max(60,\min(x,y)) = \max(60,x) = x$($x$ is bigger than $60$).

And $\max(60,x)=x$, so $\min(\max(60,x),y) = \min(x,y) = x$(because $x$ is bigger than $60$).

This means that if $60 \leq x \leq y$, then the equation is satisfied. Period. All pairs with this restriction satisfy the given equation.

So here's one approach:

<!-- -->

-   Look at the six possible orders of size for $60$, $x$, and $y$.

-   In each case we'll

    <!-- -->

    -   simplify the equation,
    -   analyze the results, and
    -   count the number of pairs $(x,y)$ (if any) that work in that case.

## Narrated solution

In this solution, we use the facts that if $a \leq b$, then $\min(a,b)=a$ and $\max(a,b)=b$.

We also label the original equation as $(*)$.

$$
\max(60,\min(x,y)) = \min(\max(60,x),y) \qquad (*)
$$

We consider the possible arrangements of the integers $60$, $x$, and $y$. There are six possible arrangements.

We examine the various pieces of the left and right sides of the given equation for each of these orders, moving from the innermost function out on each side.

We will create a table with a row for each of the six possible arrangements summarizing this information.

We've already worked through the first row. I'll work through the second row and then allow you to think about the remaining rows.

Consider the case that $60 \leq y \leq x$.

Here, $\min(x,y)=y$. And so the left side, $\max(60,\min(x,y))$, equals $\max(60,y)$, which is $y$ given the order of $60$, $x$, and $y$.

Also $\max(60,x)=x$. And so the right side, $\min(\max(60,x),y)$, becomes $\min(x,y)$, which is $y$.

So the equation, $(*)$, simplifies to $y=y$.

Pause here and look at the next four rows.

| Case | $\text{LS}=\max(60,\min(x,y))$ | $\text{RS}=\min(\max(60,x),y)$ | $(*)$ | Satisfies $(*)$ |
| --- | --- | --- | --- | --- |
| $60 \leq x \leq y$ | $=\max(60,x) = x$ | $=\min(x,y)=x$ | $x=x$ | All $(x,y)$ with $60 \leq x \leq y$ |
| $60 \leq y \leq x$ | $=\max(60,y) = y$ | $=\min(x,y)=y$ | $y=y$ | All $(x,y)$ with $60 \leq y \leq x$ |
| $x \leq 60 \leq y$ | $=\max(60,x) = 60$ | $=\min(60,y)=60$ | $60=60$ | All $(x,y)$ with $x \leq 60 \leq y$ |
| $x \leq y \leq 60$ | $=\max(60,x) = 60$ | $=\min(60,y)=y$ | $60=y$ | Only $(x,y)$ with $y=60$ and $x \leq 60$ |
| $y \leq 60 \leq x$ | $=\max(60,y) = 60$ | $=\min(x,y)=y$ | $60=y$ | Only $(x,y)$ with $y=60$ and $x \geq 60$ |
| $y \leq x \leq 60$ | $=\max(60,y) = 60$ | $=\min(60,y)=y$ | $60=y$ | Only $(x,y)$ with $y=60$ and $x=60$ (since $60 \leq x \leq 60$) |

**Note:**

<!-- -->

-   $(x,y)$ that satisfy $(*)$ in the fourth case are accounted for in the third case.
-   $(x,y)$ that satisfy $(*)$ in the fifth case are accounted for in the second case.
-   $(x,y)$ that satisfy $(*)$ in the sixth case are accounted for in the first case.

Therefore, what do we need to count? Right. This was a counting problem, not just an analysis of functions problem.

Therefore, we need to count the pairs of positive integers $(x,y)$ with $x \leq 100$ and $y \leq 100$ which satisfy one of the conditions

<!-- -->

-   $60 \leq x \leq y$, or
-   $60 \leq y \leq x$, or
-   $x \leq 60 \leq y$.

From these three ranges for $x$ and $y$, we see that $y \geq 60$ in all cases, and $x$ can either be less than or equal to $60$ or can be greater than or equal to $60$ and either smaller or larger than $y$.

In other words, these three ranges are equivalent to the condition that $y \geq 60$.

Pause here and think about this.

Therefore, $(*)$ is satisfied by all pairs $(x,y)$ with $y \geq 60$.

Since $x$ is between $1$ and $100$ inclusive, there are $100$ possible values for $x$.

Since $y$ is between $60$ and $100$ inclusive, there are $41$ possible values for $y$. You might think that there are $40$, but they're actually $41$. Can you see why?

Therefore, there are $100 \times 41 = 4100$ ordered pairs that satisfy the equation. $\square$

So what is it that I really want you to get out of this problem?

<!-- -->

1.  The idea that we probably have to consider cases given the set up of the problem.
2.  The idea that the order of of $60$, $x$, and $y$ suggests some good cases to try.
3.  The analysis case by case. The **careful** analysis case by case. We're working systematically.
4.  The counting at the end.

An alternate solution could have been to, out of the blue, focus instead on $y$ and the two cases $y \lt 60$ and $y \geq 60$. Using this, we might have been able to show that the first case is not possible, and that the second case always works.

The solution that we've shown would be a much more natural way to approach this initially, at least as rough work. But once we had done the solution and realized that $y \geq 60$, we could write this solution up, as we've done, or we could try to simplify, once we knew what the answer was.

This concludes our lesson about considering cases.
