---
title: "Problem solving wrap-up"
source: "https://courseware.cemc.uwaterloo.ca/40/128/assignments/1069"
course: "Problem Solving and Mathematical Discovery"
---

# Problem solving wrap-up

## Putting it all together

We have reached the last lesson of this course on problem solving.

In the first part of the course, we looked at a variety of problem solving strategies:

<!-- -->

-   Trial and error
-   Just do it
-   Use algebra
-   Find a pattern
-   Try a simpler problem
-   Look at the problem differently

<!-- -->

-   Work systematically
-   Consider cases
-   Eliminate possibilities
-   Work backwards
-   Think inductively
-   Find an invariant

In the second part of the course, we delved into problem solving in various topics:

<!-- -->

-   Equations, algebra, and functions
-   Inequalities
-   Number theory
-   Counting
-   Geometry

In this last part of the course, we will solve some more problems (surprise, surprise), but without knowing a topic or a strategy in advance.

It is of course very important to be able to handle problem solving strategies, and problem solving in various topics in isolation, but we then have to be able to put them together “in the real world.”

This is like music or sports. Being able to play a scale or dribble a basketball is important in practice, but we need to be able to actually do these things in the context of a concerto in performance or a playoff game.

We won't hit all topics or all strategies through the remaining 11 problems, but we'll try to hit most of them.

Warning: the next 11 problems are generally harder, rather than easier. I would encourage you to pause after reading the problem statement and think about the problem for a bit. Think about how you might fiddle, and think about how you might proceed. Don't be discouraged if these are tricky. They are meant to be tricky.

!!! info ""

    **Problem 150**

    Two million distinct points are chosen at random in the plane. Show that, no matter how closely together these points may be chosen, it is always possible to draw a straight line through their midst so that it misses all of the points and splits them in half (that is, a million on each side of the line).

### Thinking through the problem

This is a problem unlike any that we have seen so far in this course. Take a couple of minutes and think about what kind of approach you might take.

### Rough work

With two million points it seems unlikely that drawing a full diagram in plane is a good idea. How do we compensate? We try a simpler problem.

How would we try a simpler problem? By reducing the number of points.

How far makes sense? It's hard to tell, but let's try eight points.

![](../../../assets/cemc/problem-solving/392b80fb-problem150-a.png)

Can we find a line here with four points on each side? It seems reasonable that we must be able to do so. Well, saying that isn't really all that satisfying. So let's try to do it. And let's try to do it in such a way that we could generalize to the case with two million points.

Try drawing a vertical line to the left of all of the points, and slide it from left to right until there are four points on one side. Is this possible in this configuration?

Well, unfortunately, we got unlucky because with three points on the left and three points on the right, the remaining two points are on the same vertical line.

![](../../../assets/cemc/problem-solving/245c8adb-problem150-b.png)

How do we fix this? Here we can tweak the line slightly by just rotating the line a bit so that one point is above and one point is below.

![](../../../assets/cemc/problem-solving/bed520e1-problem150-c.png)

This will give us four points above and to the left of the line and four points below and to the right of the line.

But with two million points instead of eight, how do we justify that we can do this? Is it possible that by rotating we won't get the right split? Or what if more than two points lie on the center line?

The key idea to this problem is that even though two million is very large, it is finite.

### Narrated solution

Given any two million points, there are at most $\dbinom{2\,000\,000}{2}$ lines that can be drawn that pass through two of these points. Every pair of points determines a line. It might be that some lines pass through more than two points, hence we say **at most** above.

Therefore, lines passing through two of the points have at most $\dbinom{2\,000\,000}{2}$ different slopes. This number is very, very large, but it's finite. So, we can choose a slope $m$ that is not in this list of slopes.

In practice, with a list of $\dbinom{2\,000\,000}{2}$ slopes, we could actually find a number that wasn't in the list. It might take a long time (something maybe to do if you're stuck in a snowstorm) but this is more of a theoretical exercise. With a finite list of numbers, there has to be another real number not in the list.

Any line with slope $m$ cannot pass through $2$ or more of the points at the same time, so will pass through either $0$ points or $1$ point.

Draw a line with this slope with all of the points on one side.

Slide this line so that it starts to “pass” the points one by one. (If we slid this line far enough, all of the points would be on the other side of the line.)

Since the line passes $1$ point at a time, then there will be an instant when there are $999\,999$ points on one side, $1$ point on the line, and $1\,000\,000$ points on the other side.

Each of the $1\,000\,000$ points on one side of the line has a fixed perpendicular distance to the line. (Again it's a large number, but finite.)

Choose a positive distance less than the smallest of these $1\,000\,000$ distances and slide the line by that distance. It will move off of the $1$ point and will not pass any more points.

Therefore, there are $1\,000\,000$ points now on each side of the line, as required. $\square$

To summarize, we looked at a smaller case to get a bit of a sense of what might happen. We used the fact that the numbers were finite even if they were really large.

This solution is maybe not practical, that is it would be hard to actually construct, but it is theoretically sound.

**Question:** Is the number two million really important?

Put another way, what were the really important properties of this number, two million, that we used in the solution

!!! info ""

    **Problem 151**

    Given that $p$ and $q$ are two consecutive odd primes, show that their sum has three or more prime factors.

### Rough work

It's often a good idea to start by trying to verify the statement, and perhaps understand the statement a bit better. Let's try some small examples.

<!-- -->

-   $3 + 5 = 8 = 2^3$
-   $5 + 7 = 12 = 2^2 \cdot 3$
-   $7 + 11 = 18 = 2 \cdot 3^2$
-   $67 + 71 = 138 = 2 \cdot 3 \cdot 23$

What do you observe?

<!-- -->

-   The number $2$ seems to always be a divisor.\
    This makes sense, since $p+q$ is "odd plus odd," which is even.
-   Also, “three or more prime factors” (the requirement in the statement) doesn't necessarily mean **distinct** prime factors. \
    We can see this from the examples here. To me this wasn't entirely clear from the original statement of the problem.

The key idea here, in order to show three or more, we show not one or two. This is eliminate possibilities.

### Narrated solution

Suppose that $p$ and $q$ are consecutive odd prime numbers with $p \lt q$.

Notice that we can't pick values here. The implication of the problem is that they are arbitrary, and we must show that this holds for all such $p$ and $q$. We specify the order of $p$ and $q$ to make things a bit easier shortly.

Since $p$ and $q$ are odd, then $p + q$ is even, and so $p+q = 2t$ for some positive integer $t$.

Since $3 \leq p \lt q$ (the smallest odd prime is $3$), then $2t \geq 8$, and so $t \geq 4$. This means that $t$ is not $1$, and so must have at least one prime factor.

Thus, $p+q$ has at least two prime factors. This eliminates the case that $p+q$ has only one prime factor.

And so now we need to eliminate the case of exactly two prime factors. How do we do this?

Suppose that $t$ is prime. We'll use contradiction.

Note that $t = \dfrac{p+q}{2} \lt \dfrac{q+q}{2}=q$, since $p \lt q$.

Also, $t = \dfrac{p+q}{2} \gt \dfrac{p+p}{2} = p$.

Therefore, $p \lt t \lt q$.

Since $p$ and $q$ are consecutive prime numbers, then $t$ (which is a number between two consecutive prime numbers) cannot itself be prime.

Since $t\gt 1$ and $t$ is not prime, then $t$ has at least two prime factors, so $p+q=2t$ has at least three prime factors, as required. $\square$

To summarize, we used eliminate possibilities here twice, and had to do it carefully. We also used some knowledge of number theory that we refreshed earlier in the course.

**Question:** Is the bound of at least three sharp? That is, do examples exist where $p+q$ has exactly three prime factors?

Yes\. We saw these in our rough work.

!!! info ""

    **Problem 152**

    $f(x)$ is a polynomial of degree $5$ such that $f(x)-1$ is divisible by $(x-1)^3$ and $f(x)$ itself is divisible by $x^3$. Find $f(x)$.

This problem definitely fits the equations, algebra, and functions category. It's tempting to "just do it" here. Let's see what happens.

### Rough work

Since $f(x)$ is a polynomial of degree $5$, then we can write

$$
f(x) = ax^5+bx^4+cx^3 + dx^2 + ex + f
$$

We are told that $f(x)$ has two properties:

<!-- -->

-   $f(x)-1$ is divisible by $(x-1)^3$
-   $f(x)$ is divisible by $x^3$

Which property should we use first? Subquestion, which is easiest to use?

The second property is easiest and will help the most. Note that we're not using the properties in the given order. This is a kind of work backwards thing, I guess.

Since $f(x)$ is divisible by $x^3$, $f(x)$ has no $x^2$, $x$, or constant terms.

Thus, $f(x) = ax^5 + bx^4 + cx^3$.

Next, we have to use the first property. Note that $(x-1)^3 = x^3 - 3x^2 + 3x - 1$.

Therefore,

$$
f(x) - 1 = ax^5 + bx^4 + cx^3 - 1 = (x^3 - 3x^2 + 3x - 1)(P x^2 + Q x + R)
$$

for some $P$, $Q$, and $R$.

This comes from the fact that $f(x)-1$ is divisible by $(x-1)^3$. Note that $f(x)-1$ has degree $5$, and the thing we're dividing by, $(x-1)^3$, has degree $3$, so the quotient must have degree $2$.

To match coefficients of $x^5$, $P=a$. When we expand the product above, the term involving $x^5$ is $Px^5$, and this must equal $ax^5$ in $f(x)-1$.

Therefore,

$$
ax^5 + bx^4 + cx^3 - 1 = (x^3 - 3x^2 + 3x - 1)(ax^2 + Q x + R)
$$

When this right side is expanded, the terms involving $x^4$ are $-3ax^4 + Qx^4$.

To match coefficients of $x^4$, we need $b = -3a+Q$ and so $Q = b + 3a$.

Now, there is nothing wrong with this approach, but it's starting to get messy. What can we do differently?

Key idea: let's sort of work backwards again.

### Narrated solution

Since $f(x)$ is a polynomial of degree $5$, then we write it as

$$
f(x) = ax^5+bx^4+cx^3 + dx^2 + ex + f
$$

for some numbers $a,b,c,d,e,f$ (just as we did before).

Since $f(x)$ is divisible by $x^3$, then $f(x)$ has no $x^2$, $x$, or constant terms. So,

$f(x) = ax^5 + bx^4 + cx^3$

Since $f(x) - 1$ is divisible by $(x-1)^3$, then

$ax^5 + bx^4 + cx^3 - 1$ is divisible by $x^3 - 3x^2 + 3x - 1$

Equivalently,

$-1 + cx^3 + bx^4 + ax^5$ is divisible by $-1+3x - 3x^2 + x^3$

This is not an obvious thing to do, as we are really used to writing our polynomials in the other order. Where have we seen this before, though? We saw it in Problem 73 in the factoring section.

So, we write

$$
-1 + cx^3 + bx^4 + ax^5 = (-1+3x - 3x^2 + x^3)(R + Qx + Px^2)
$$

for some numbers $P,Q,R$.

Matching constant terms on the two sides, we get $-1 = -R$ and so $R=1$.

We then substitute $R=1$. Since the left side does not contain $x$ or $x^2$, we can now actually figure out $Q$ and $P$, and use these, eventually, to get $c$, $b$, and $a$.

$$
-1 + cx^3 + bx^4 + ax^5 = (-1+3x - 3x^2 + x^3)(1 + Qx + Px^2)
$$

Matching coefficients of $x$ on the two sides, we get $0 = 3 - Q$ and so $Q=3$. Do you remember the part about matching coefficients earlier? Substituting we get

$$
-1 + cx^3 + bx^4 + ax^5 = (-1+3x - 3x^2 + x^3)(1 + 3x + Px^2)
$$

Next, we matching coefficients of $x^2$ on the two sides, and get $0 = (-1)P + 3(3) + (-3)(1)$ and so $P = 6$. Substituting this we obtain

$$
-1 + cx^3 + bx^4 + ax^5 = (-1+3x - 3x^2 + x^3)(1 + 3x + 6x^2)
$$

Now, expanding and collecting like terms, we eventually obtai

$$
\begin{align*} & \hspace{-5mm}(-1+3x - 3x^2 + x^3)(1 + 3x + 6x^2) \\ & = -1+3x - 3x^2 + x^3 -3x+9x^2 - 9x^3 + 3x^4 -6x^2+18x^3 - 18x^4 + 6x^5 \\ & = -1 + 10x^3 - 15x^4 + 6x^5 \end{align*}
$$

Since this last expression, $-1 + 10x^3 - 15x^4 + 6x^5$, equals $f(x)-1$, then $f(x) = 6x^5 - 15x^4 + 10x^3$, as required. $\square$

To summarize, we used some knowledge about polynomials. We did a combination of looking at the problem differently and working backwards.

**Question:** What happens if you change $f(x)$ to have degree $4$ or $6$?

!!! info ""

    **Problem 153**

    In the convex quadrilateral $ABCD$, points $M$ and $N$ lie on the side $AB$ such that $AM=MN=NB$, and points $P$ and $Q$ lie on $CD$ such that $CP=PQ=QD$. Prove that $|AMCP| = \frac{1}{3}|ABCD|$.

    Source: [United Kingdom Mathematics Trust](https://www.ukmt.org.uk). (2007). British Mathematical Olympiad 2007.\
    Retrieved from: https://bmos.ukmt.org.uk/home/bmo1-2007.pdf

Recall from earlier that we use absolute values symbols to denote the area of a figure.

### Rough work

What's the first step? Let's draw a diagram.

![Image drawn as described in question with lines AP and MC also drawn creating quadrilateral AMCP and triangles APD and MBC.](../../../assets/cemc/problem-solving/e0c3ea42-problem153.svg)

We've looked at areas of triangles and ratios of these, but not at quadrilaterals before. So how should we proceed? Let's try to get some triangles in by dividing quadrilateral $AMCP$.

![Line AC is drawn creating triangles CAP and ACM inside of quadrilateral AMCP, along with triangles ACD and ABC.](../../../assets/cemc/problem-solving/6f1f34c5-problem153-1.svg)![Line MP is drawn creating triangles AMP and MPC inside of quadrilateral AMCP.](../../../assets/cemc/problem-solving/5b568813-problem153-2.svg)

We've tried this in two different ways. Which one of these diagrams actually helps? Look for triangles that you can compare to the area of the entire figure.

### Narrated solution

Join $AC$.

![Line AC is drawn creating triangles CAP and ACM inside of quadrilateral AMCP, along with triangles ACD and ABC.](../../../assets/cemc/problem-solving/6f1f34c5-problem153-1.svg)

Then $|AMCP| = |\triangle ACM| + |\triangle CAP|$.

Look at $\triangle ACM$ and $\triangle ACB$. What do you see?

Since $AM:AB = 1:3$, then the ratio of the areas of the triangle is also $1:3$. In other words, $|\triangle ACM| = \frac{1}{3}|\triangle ACB|$. Remember this fact from the lessons about area.

Similarly, $|\triangle CAP| = \frac{1}{3}|\triangle CAD|$.

Therefore,

$$
\begin{align*} |AMCP| & = |\triangle ACM| + |\triangle CAP| \\ & = \tfrac{1}{3}|\triangle ACB| + \tfrac{1}{3}|\triangle CAD| \\ & = \tfrac{1}{3}(|\triangle ACB| + |\triangle CAD|) \\ & = \tfrac{1}{3}|ABCD| \end{align*}
$$

as required, since $\triangle ACB$ and $\triangle CAD$ make up the entire quadrilateral $\square$

To summarize, we added an extra line (this can be a really hard step) to try to change the problem into one involving triangles. Next, we compared areas of triangles.

**Question:** Can you show that the same property is true for quadrilateral $DQNB$? How about for quadrilateral $MNPQ$?

!!! info ""

    **Problem 154**

    Three distinct integers are chosen from the set $\{1,2,3,\ldots,2n-1,2n\}$ and arranged from smallest to largest.

    Determine the number of ways of choosing these three integers so that the middle integer of the three is greater than or equal to the average of the largest and the smallest.

### Rough work

Let's try a small example where it's more or less manageable and categorize each triple as to whether it's middle number is less than, equal to, or greater than the average of the largest and smallest.

Consider $n=3$ which gives the set $\{1,2,3,4,5,6\}$.

There are $\dbinom{6}{3} = 20$ triples that we can choose. Notice that if we had gone to $n=4$, we would get $\dbinom{8}{3}$, which is $56$ triples. That's probably too large to easily try by hand.

For each of the $20$ triples, we compare the middle number to average of the smallest and largest numbers. We list all of the triples by category:

<!-- -->

-   Less than: $(1,2,4),(2,3,5),(3,4,6),(1,2,5),(2,3,6),(1,2,6),(1,3,6)$
-   Equal to: $(1,2,3),(2,3,4),(3,4,5),(4,5,6),(1,3,5),(2,4,6)$
-   Greater than: $(1,5,6),(2,5,6),(3,5,6),(1,4,5),(2,4,5),(1,4,6),(1,3,4)$

When $n=3$, there are $6$ triples with the middle number equal to the average, and $7$ where the middle number is greater than the average. So when $n=3$, the answer is $6+7=13$.

The good news is that this will give us a way to check our answer in terms of $n$ once we have an answer in terms of $n$.

What do you notice about these lists? The number of triples in the first and third lists are equal. Do you think that this might be a coincidence? It seems reasonable that this should be the case using an intuitive symmetry (remember Polya) argument. It will turn out that the triples in the middle list are the easiest to count.

### Narrated solution

Let $E$ be the number of triples whose middle number is equal to the average of the smallest and largest numbers and let $L$ and $G$ be the numbers of triples whose middle number is less than and greater than, respectively, this average.

Note that $E + L + G = \displaystyle\binom{2n}{3}$ (the total number of triples).

We want to determine $E+G$.

Our strategy will be to count $E$ and show that $L = G$. Let's assume for a minute that we've done these things. Then

$$
\begin{align*} E + G & = E + \tfrac{1}{2}(2G) \\ & = E + \tfrac{1}{2}(L+G) \\ & = E + \tfrac{1}{2}\left(\displaystyle\binom{2n}{3} - E\right) \\ & = \tfrac{1}{2}E + \tfrac{1}{2}\displaystyle\binom{2n}{3} \end{align*}
$$

This tells us if we can count $E$ and show that $L = G$, then we can figure out $E+G$.

So we've got two things to do.

#### Determine $E$

Let's determine $E$ in terms of $n$.

Consider a triple $(a,b,c)$ with $b = \tfrac{1}{2}(a+c)$. In other words, $b$ is the average of $a$ and $c$.

Either $2\leq b \leq n$ or $n+1 \leq b \leq 2n-1$. Note that $b \neq 1$ since $b \gt a \geq 1$. And $b \neq 2n$ since $b \lt c \leq 2n$.

If $b \leq n$, then any value of $a$ less than $b$ gives a value of $c$ with $b = \tfrac{1}{2}(a+c)$, namely $c = 2b - a$. This is at most $2n$ since $b \leq n$. Because of the equation relating $a$, $b$, and $c$, given an $a$ and $b$, there must be a unique $c$ and thus a unique triple.

This is a lot to parse. What does this mean? It means that if $b$ is in the first half of the set, then any value of $a \lt b$ produces exactly one triple with the desired property. Try comparing this to the lists that we produced when $n=3$.

Therefore, when $b=2,3,\ldots,n-1,n$, there are $1,2,\ldots,(n-2),(n-1)$ possible values of $a$, respectively, and so $1+2+\cdots + (n-2)+(n-1) = \tfrac{1}{2}(n-1)n$ triples. This counts for us the number of triples counted by $E$ when $b$ is between $2$ and $n$ inclusive.

Notice that there cannot be any more such triples with $b \leq n$ to count, since every possible pair $(a,b)$ with $a \leq b \leq n$ gives a triple.

When $n+1 \leq b \leq 2n-1$, then any value of $c$ greater than $b$ gives a value of $a$ with $b = \tfrac{1}{2}(a+c)$, namely $a = 2b - c = b - (c-b)$. This value of $a$ is less than $b$ since we're subtracting something from $b$. And it's at least $1$ since there's less room above $b$ than below $b$.

we get exactly the same number of triples in this set as we did in the first half of this case. Can you complete this argument?

Therefore, $E = 2\cdot \tfrac{1}{2}(n-1)n = n(n-1)$.Notice that this is consistent with the answer we got in the rough work when $n=3$.

#### Show that $L=G$

We create a one-to-one correspondence between the triples counted by $L$ and the triples counted by $G$.

Consider a triple $(a,b,c)$ with $a\lt b\lt c$ and $b \lt \dfrac{a+c}{2}$. Also, let's consider the triple $(2n+1-c,2n+1-b,2n+1-a)$.

Since $a\lt b\lt c$, then $2n+1-a\gt 2n+1-b\gt 2n+1-c$.

Also, $\dfrac{(2n+1-c)+(2n+1-a)}{2} = 2n+1 - \dfrac{a+c}{2} \lt 2n+1-b$ since $b \lt \dfrac{a+c}{2}$.

Therefore, if the triple $(a,b,c)$ is counted by $L$, then the triple $(2n-c,2n-b,2n-a)$ is counted by $G$.

For each triple counted by $L$, this gives a unique triple counted by $G$. (Can you see why?)

Furthermore, every triple $(A,B,C)$ counted by $G$ will come from a triple counted by $L$, which we can find by solving $A = 2n+1-c$, $B=2n+1-b$, and $C=2n+1-a$ for $a,b,c$.

This means that this correspondence is a one-to-one correspondence and so $L=G$.

This is technical and hard. Take a few minutes to go back through this section and make sure you understand at least most of the details.

#### Putting it all together

Finally, $E+G = \tfrac{1}{2}E + \tfrac{1}{2}\displaystyle\binom{2n}{3} {= \tfrac{1}{2}n(n-1) + \tfrac{1}{2}\displaystyle\binom{2n}{3}}$. $\square$

Note that when $n=3$, we do get $E + G = \frac{1}{2}(6) + \frac{1}{2}(20)$, which is $13$, as expected.

To summarize, we made an observation and found some symmetry, we did some direct and indirect counting, and we created a bijection, a one-to-one correspondence.

**Question:** What happens when the original set contains an odd number of elements?

!!! info ""

    **Problem 155**

    Find the restrictions on the real values of $m$ so that, for all real values of $x$,

    $$
    x^2 - 120 + 14m(x-17)^2 + m^2(x-17)^2 \geq 0
    $$

This looks pretty complicated. It seems to have pieces of both functions and inequalities.

Full disclosure, when I found this problem, I introduced a typo into it. And the version with the typo is the version that you see here. I decided, based on the way that it worked out (it worked out, but as you'll see, it's a bit ugly), it was worth keeping the typo.

### Rough work

How do we proceed?

A good way to read the problem is to consider $m$ as a constant and the expression on the left side as a function in $x$.

**Question:** What kind of function will this be?

**Answer:** It's a quadratic function.

**Question:** What does it mean for the values of a quadratic function to always be non-negative?

**Answer:** It means that the quadratic has either exactly one real root or no real roots, and that the corresponding parabola opens upwards. Note that a parabola opening downwards can never lie entirely above the $x$-axis.

**Question:** How do we tell if a quadratic has either one or zero real roots?

**Answer:** We check the discriminant.

**Question:** How do we tell if a parabola opens upwards?

**Answer:** If its leading coefficient is positive.

Let's try “simplifying.” You'll notice that I have simplifying in quotes because it's not 100% clear that this is exactly the thing to do.

To simplify, first we expand $(x-17)^2$ and then rearrange the terms. And we come up with

$$
\begin{align*} & \hspace{-5mm} x^2 - 120 + 14m(x-17)^2 + m^2(x-17)^2 \\ & = x^2 - 120 + 14m(x^2-34x+289) + m^2(x^2-34x+289)\\ & = x^2 (m^2 + 14m + 1) + x(-34m^2 - 476m) + (289m^2 + 4046m -120) \end{align*}
$$

Nice numbers. At this point, I'm not sure if I want to calculate the discriminant of this quadratic expression, which will, in theory, be a quartic expression in $m$. Maybe I need to go for a walk first.

### Narrated solution

We can actually simplify the problem algebraically by making a sneaky substitution.

The original inequality

$$
x^2 - 120 + 14m(x-17)^2 + m^2(x-17)^2 \geq 0
$$

is true for all $x$ if and only if the inequality

$$
(a+17)^2 - 120 + 14ma^2 + m^2a^2 \geq 0
$$

is true for all $a$. (We have substituted $a = x-17$.)

We rewrite this new inequality as

$$
a^2(m^2+14m+1) + 34a + 169 \geq 0
$$

The left side is much simpler than the previous version with $x$'s.

Now, I feel like I could use the discriminant test. Knowing that this quadratic equation in $a$ must have one or zero real roots is equivalent to its discriminant being less than or equal to $0$.

When we apply the discriminant test, we get

$$
34^2 - 4(169)(m^2 + 14m+1) \leq 0
$$

Now, we need to manipulate this inequality to find the range of values for $m$. There are lots of different ways to do this. We could expand and keep integer coefficients, but here's another way.

Let's first divide by $\frac{-4}{169}$. This gets us a leading coefficient of $1$ on the $m^2$.

$$
m^2 + 14m + 1 - \frac{34^2}{4(169)} \geq 0 \\
$$

We simplify and complete the square to get

$$
\begin{align*} m^2 + 14m + 1 - \frac{289}{169} & \geq 0 \\[1mm] m^2 + 14m + 49 - \frac{289}{169} & \geq 48 \\\end{align*}
$$

Thus, the discriminant inequality is equivalent to

$$
\begin{align*} (m+7)^2 & \geq 48 + \frac{289}{169} \\ (m+7)^2 & \geq \frac{8401}{169} \end{align*}
$$

(Nice numbers.)

Therefore, $m+7 \ge \dfrac{\sqrt{8401}}{13}$ or $m+7 \le -\dfrac{\sqrt{8401}}{13}$, which gives $m \ge -7 + \dfrac{\sqrt{8401}}{13}$ or $m \le -7 - \dfrac{\sqrt{8401}}{13}$.

The leading coefficient of the quadratic is $m^2+14m+1$. In our work on the descriminant, we saw that $m^2 + 14m + 1 \geq \dfrac{289}{169}$ and so this leading coefficient is positive.

This means that the ranges that give the desired discriminant also give a positive leading coefficient.

In other words, these two ranges for $m$ are the restrictions on the real values of $m$ for which the original inequality is true for all values of $x$. $\square$

To summarize, there was lots of algebra, there was even more algebra, we had to think about the $2$-variable problem as a $1$-variable problem, and we used some clever algebra a couple of times and this allowed us to simplify things.

!!! info ""

    **Problem 156**

    Nine distinct lattice points in coordinate $3$-space are chosen at random. Prove that when these nine points are joined in pairs, the midpoint of at least one of the resulting line segments is also a lattice point.

### Rough work

First, a nomenclature question: What is a lattice point?

It is a point with integer coordinates.

Let's write out some points and think about when the midpoints are integers.

When we do this, it's a good idea to choose points with relatively simple coordinates, rather than doing anything really exotic.

Consider the points $A(0,0,0)$, $B(1,2,4)$, $C(3,5,6)$, $D(7,8,10)$.

Using these points, we can calculate the coordinates of the midpoint of each pair of points.

<!-- -->

-   Midpoint of $AB$: $(\frac{1}{2},1,2)$
-   Midpoint of $AC$: $(\frac{3}{2},\frac{5}{2},3)$
-   Midpoint of $AD$: $(\frac{7}{2},4,5)$
-   Midpoint of $BC$: $(2,\frac{7}{2},5)$
-   Midpoint of $BD$: $(4,5,7)$
-   Midpoint of $CD$: $(5,\frac{13}{2},8)$

One of these, the midpoint of $BD$ is the lattice point. Could we somehow tell this from the coordinates of the points in advance? Take a moment to think about this.

The midpoint of a pair of lattice points is itself a lattice point exactly when the parities of the corresponding coordinates are equal.

You'll note that the midpoint of $BD$ is a lattice point, and both of $B$'s and $D$'s coordinates follow the pattern odd, even, even. Why is this purported connection between midpoints and the parities of the coordinates true? And what does this have to do with the number $9$?

### Narrated solution

Consider two lattice points $(a,b,c)$ and $(A,B,C)$.

The coordinates of their midpoint are $\left(\dfrac{a+A}{2},\dfrac{b+B}{2},\dfrac{c+C}{2}\right).$

This is a lattice point exactly when $a+A$ and $b+B$ and $c+C$ are all even, which is equivalent to saying that the parities of $a$ and $A$ are the same, the parities of $b$ and $B$ are the same, and the parities of $c$ and $C$ are the same. This comes from the fact that for the sum of two integers to be even, both integers are odd or both are even. They cannot be odd and even.

There are $2^3=8$ possible combinations of parity for the coordinates of a lattice point in three dimensions, since there are two choices for the parity of each of the three coordinates.

Therefore, if we have $9$ lattice points, there must be two of them with the same combination of parities of coordinates. (There are $8$ categories and $9$ items to be categorized. This is an example of the Pigeonhole Principle. If you haven't heard of this before, look it up.)

Take $2$ of the $9$ lattice points that have the same combination of parities of coordinates. The midpoint of these $2$ lattice points will be a lattice point, as required.

Thus, the midpoint of at least one pair of any $9$ lattice points in $3$-space is a lattice point. $\square$

To summarize, we introduced some algebra, we characterized the given property in a different way, and we used the Pigeonhole Principle and perhaps learned about the Pigeonhole Principle.

**Question:** Can you find a list of $8$ lattice points in $3$-space with the property that none of the $28$ midpoints is a lattice point?

!!! info ""

    **Problem 157**

    Given that

    $$
    P_n = \dfrac{(2^3-1)(3^3-1)(4^3-1) \cdots (n^3-1)}{(2^3+1)(3^3+1)(4^3+1) \cdots (n^3+1)}
    $$

    determine $\displaystyle\lim_{n\to\infty} P_n$.

With the general term in terms of $n$, we're likely going to be finding a pattern and/or thinking inductively.

### Rough work

Let's calculate $P_n$ for some small values of $n$.

$$
\begin{align*} P_2 & = \dfrac{2^3-1}{2^3+1} = \dfrac{7}{9} \\[1mm] P_3 & = \dfrac{(2^3-1)(3^3-1)}{(2^3+1)(3^3+1)} = \dfrac{7 \cdot 26}{9 \cdot 28} = \dfrac{182}{252} = \dfrac{91}{126} = \dfrac{13}{18} \\[1mm] P_4 & = \dfrac{(2^3-1)(3^3-1)(4^3-1)}{(2^3+1)(3^3+1)(4^3+1)} = \dfrac{7 \cdot 26 \cdot 63}{9 \cdot 28 \cdot 65} = \dfrac{13 \cdot 63}{9 \cdot 2 \cdot 65} = \dfrac{63}{9 \cdot 2 \cdot 5} = \dfrac{7}{10} \end{align*}
$$

Do you see anything?

Finding some kind of pattern in the expressions for $P_n$ and using this to find a limit seems to make sense. I notice that in each of these three calculations, we were able to do a fair bit of dividing out common factors from numerators and denominators. Will this happen in general? Maybe factoring things in the numerator and denominator will help.

Recall that

$$
k^3 - 1 = (k-1)(k^2 + k + 1)
$$

and

$$
m^3 + 1= (m+1)(m^2 - m + 1)
$$

### Narrated solution

We attempt to simplify the original expression for $P_n$ by factoring in the numerator and denominator.

First, in the numerator, we factor each difference of cubes, and in the denominator, we factor each sum of cubes.

$$
P_n = \dfrac{(2-1)(2^2+2+1)(3-1)(3^2+3+1)(4-1)(4^2+4+1) \cdots (n-1)(n^2 + n + 1)}{(2+1)(2^2-2+1)(3+1)(3^2-3+1)(4+1)(4^2-4+1) \cdots (n+1)(n^2 - n + 1)}
$$

Then we rearrange the factors in the numerator and denominator to pull the things that looked like $(k-1)$ to the front and get a product of $1 \cdot 2 \cdot 3 \cdot \cdots \cdot (n-1)$, leaving a pile of things that look like $(l^2+l+1)$. And in the denominator, we pull the things that look like $(m+1)$ to the front, giving $3 \cdot 4 \cdot 5 \cdot \cdots \cdot (n + 1)$, and leaving the things that look like $(l^2 - l + 1)$ to the right. Putting this altogether we have

$$
P_n = \dfrac{1 \cdot 2 \cdot 3 \cdot \cdots \cdot (n-1) \cdot (2^2+2+1)(3^2+3+1)(4^2+4+1)\cdots(n^2+n+1)}{3 \cdot 4 \cdot 5 \cdot \cdots \cdot (n+1) \cdot (2^2-2+1)(3^2-3+1)(4^2-4+1)\cdots(n^2-n+1)}
$$

We then notice that the factors of $3$ through $n-1$ are common in the numerator and denominator, so we can divide them out. This is a form of something called telescoping. This means that

$$
P_n = \dfrac{2 \cdot (2^2+2+1)(3^2+3+1)(4^2+4+1)\cdots(n^2+n+1)}{n(n+1)\cdot (2^2-2+1)(3^2-3+1)(4^2-4+1)\cdots(n^2-n+1)}
$$

What happens next?

Notice that $2^2+2+1=7=3^2-3+1$ and $3^2+3+1=13=4^2-4+1$.

In general, $(r+1)^2 - (r+1) + 1 = r^2 + 2r +1 - r - 1 + 1 {= r^2 + r+1}$.

Therefore, a bunch of these factors that are left in the numerator and denominator are actually equal to each other:

$$
(2^2+2+1)(3^2+3+1)(4^2+4+1)\cdots((n-1)^2+(n-1)+1) = (3^2-3+1)(4^2-4+1)\cdots(n^2-n+1)
$$

Once we divide these out, we get

$$
\begin{align*} P_n &= \dfrac{2\cdot (n^2+n+1)}{n(n+1)\cdot(2^2-2+1)} \\ &= \dfrac{2n^2+2n+2}{3n^2 + 3n} \\ &= \dfrac{2n^2+2n}{3n^2+3n} + \dfrac{2}{3n^2+3n} \\ &= \dfrac{2}{3}+\dfrac{2}{3n^2+3n} \end{align*}
$$

That is a lot simpler than the original expression for $P_n$. It is worth checking at this point that when $n=2,3,4$, this expression is equal to $\frac{7}{9}$, $\frac{13}{18}$, and $\frac{7}{10}$, respectively. This allows us to feel more confident that we actually did the algebra correctly.

As $n \to \infty$ (remember, the original problem involved a limit), $3n^2 + 3n \to \infty$ and so $\dfrac{2}{3n^2+3n} \to 0$, which means that $P_n \to \dfrac{2}{3}+0 = \dfrac{2}{3}$. $\square$

To summarize, we factored, and cancelled, and made a neat observation about the remaining pieces.

**Question:** If the exponents were all $1$s instead of $3$s, there is a pretty easy telescoping process that happens here. Do you think that it works if the exponents are all $5$s?

!!! info ""

    **Problem 158**

    Suppose that you are given $7$ distinct positive integers $a,b,c,d,e,f,g$. Consider all possible subsets with $4$ elements. Prove that the sum of the integers in at least one of these subsets must be divisible by $4$.

There's quite a lot going on in this problem. First, there is a set of $7$ unknown integers. Next, we are looking at all possible subsets of this set that contain $4$ integers. There are $\dbinom{7}{4}$, or $35$ such subsets. The problem asks us to prove that no matter what the $7$ integers are, at least one of these $35$ subsets has a sum that is a multiple of $4$.

### Rough work

Here is what my initial instinct was.

Adding or subtracting multiples of $4$ from any of the original numbers, $a,b,c,d,e,f,g$, doesn't change whether a sum involving this integer is a multiple of $4$ or not.

Therefore, we can add or subtract multiples of $4$ from each of the original numbers to make it equal to one of $0,1,2,3$.

What is the connection between the original numbers and these new numbers? The new numbers are, in fact, the remainders after division by $4$.

Notice that we've made this problem simpler. We still have an equivalent problem.

Next, if we have four of any one of $0,1,2,3$ in our new list, these four will have a sum that is a multiple of $4$.

So, we eliminate this possibility and assume that there are at most $3$ of any one integer in the list.

Suppose that the $7$ integers include $n_0$ $0$s, $n_1$ $1$s, $n_2$ $2$s, and $n_3$ $3$s.

Modulo some rearrangement, $n_0,n_1,n_2,n_3$ must be equal to one of:

<!-- -->

-   $3,3,1,0$;
-   $3,2,2,0$;
-   $3,2,1,1$; or
-   $2,2,2,1$

Take a couple of minutes to convince yourself that these are the only possibilities, remembering that the four non-negative integers add to $7$ and each is at most $3$.

In theory, we could now go through each of these cases, looking in each case at each arrangement of $n_0,n_1,n_2,n_3$. In other words, we'd have to look at $3,3,1,0$; $3,3,0,1$; $3,1,0,3$; and so on, and in each of these arrangements, in each of these cases, find four integers that add to a multiple of $4$. This is possible, but would be pretty tedious. Here is a more clever way that someone else came up with.

### Narrated solution

Consider the seven integers $a,b,c,d,e,f,g$.

The number of integers in this list that are even will be between $0$ and $7$, inclusive. (This is a sign that cases are about to come in.)

In each case, we assume that the integers are rearranged (we can do this without any problem) so that the first integers are even and the last ones are odd.

In each case, there will be three pairs of distinct integers whose sum is even—we list these pairs. Notice that even can be "odd plus odd" or "even plus even."

<!-- -->

-   If there are $7$ even integers, then all of $a+b$, $c+d$, and $e+f$ are even.
-   With $6$ even integers, the same three pairs give even sums: $a+b$, $c+d$, $e+f$.
-   With $5$ even integers, $a, b, c, d, e$ are even and $f, g$ are odd. This gives $a+b$, $c+d$, $f+g$ even. (Notice here that $e$ is odd, but $f$ and $g$ are even.)
-   With $4$ even integers, the pairs $a+b$, $c+d$, $e+f$ are even.

<!-- -->

-   With $3$ even integers, the pairs $a+b$, $d+e$, $f+g$ are even.
-   With $2$ even integers, the pairs $a+b$, $c+d$, $e+f$ are even.
-   With $1$ even integer, the pairs $b+c$, $d+e$, $f+g$ are even.
-   With $0$ even integers, the pairs $a+b$, $c+d$, $e+f$ are even.

In each case, $3$ pairs have even sums. How does this help?

We want to show that in each case, the sum of two of these pairs is a multiple of $4$. This would give us the list with four elements whose sum is a multiple of $4$. It is not the case that the sum of any two even numbers is a multiple of $4$, though. For example, $2+4$ is not a multiple of $4$.

So how should we proceed? Take a moment to think about this.

Every even number is a multiple of $4$ or is $2$ more than a multiple of $4$. Algebraically, every even number is of the form $4k$ or $4k+2$ for some integer $k$.

In a list of three even numbers, either two are multiples of $4$ or two are each $2$ more than multiples of $4$. This is the Pigeonhole Principle at work again.

The sum of either such pair of even numbers is a multiple of $4$. This is because the sum of two multiples of $4$ is a multiple of $4$, and the sum of $4k+2$ and $4l+2$ is a multiple of $4$. In each case, this sum gives us a sum of $4$ numbers from the list that is a multiple of $4$.

Therefore, every list of $7$ integers has a sub-list of $4$ integers whose sum is a multiple of $4$, as required. $\square$

This problem could be approached using cases in quite a number of ways. It's really hard to know what the best such way is before you get into it.

To summarize, we found an efficient way of breaking the problem into cases, we examined each case and found a useful fact that was like an invariant through these cases, we then translated this useful fact into a different fact that helped us to solve the problem.

**Question:** How could you change the numbers $7$ and $4$ (from the initial problem) in an interesting and non-trivial way if we were looking at multiples of $3$?

!!! info ""

    **Problem 159**

    Find all integers $n$ for which $n^2 + 20n + 11$ is a perfect square. Remember that you must justify that you have found them all.

    Source: [United Kingdom Mathematics Trust](https://www.ukmt.org.uk). (2012). British Mathematical Olympiad 2012.\
    Retrieved from: https://bmos.ukmt.org.uk/home/bmo1-2012.pdf

It's tempting to start this problem with some trial and error. I tried all values of $n$ between $-15$ and $15$ inclusive and got no perfect squares.

So how do we proceed? Let's use algebra. But isn't there already algebra? Yes, but let's introduce just enough more. Here is one approach.

### Rough work

Suppose that $n^2+20n+11=k^2$ for some integers $n$ and $k$.

This is equivalent to the equation $n^2 + 20n + (11-k^2)= 0$.

We want this quadratic equation to have integer roots.

Using the quadratic formula and simplifying, we get

$$
n = \dfrac{-20 \pm \sqrt{20^2 - 4(1)(11-k^2)}}{2} = \dfrac{-20 \pm \sqrt{356 + 4k^2}}{2} = -10 \pm \sqrt{89 + k^2}
$$

Where does this leave us? It tells us that $n$ is an integer exactly when $89+k^2$ is a perfect square.

How would we solve this new problem? We could introduce another variable, but instead, let's try something different.

### Narrated solution

Suppose that $n^2+20n+11=k^2$ for some integers $n$ and $k$.

By rearranging and then adding $89$ to both sides, we complete the square and get

$$
\begin{align*} n^2 + 20n + 11 - k^2 & = 0 \\ n^2 + 20n + 11 +89 - k^2 & = 89 \\ (n+10)^2 - k^2 & = 89 \\ \end{align*}
$$

How does this help? You have a difference of squares on the left side. And so

$$
((n+10)+k)((n+10)-k)=89
$$

Integers $n$ and $k$ satisfy this equation exactly when $(n+10)+k$ and $(n+10)-k$ are a divisor pair of $89$.

Conveniently, $89$ is prime.

Therefore, we make a table of the four possible divisor pairs noting that $((n+10)+k)-((n+10)-k)=2k$:

| $(n+10)+k$ | $(n+10)-k$ | $2k$ | $k$ | $n$ |
| --- | --- | --- | --- | --- |
| $1$ | $89$ | $-88$ | $-44$ | $35$ |
| $89$ | $1$ | $88$ | $44$ | $35$ |
| $-1$ | $-89$ | $88$ | $44$ | $-55$ |
| $-89$ | $-1$ | $-88$ | $-44$ | $-55$ |

Therefore, the only integers $n$ for which $n^2+20n+11$ is a perfect square are $n=35$ and $n=-55$. $\square$

To summarize we introduced some additional algebra, and we looked for a way to factor; we then were able to combine the number theory and the algebra.

**Question:** Can you replace the constant $+11$ with a different constant so that you can tell that there are no integers $n$ for which $n^2+20n+c$ is a perfect square?

!!! info ""

    **Problem 160**

    The following numbers are written on a blackboard:

    $$
    1, \frac{1}{2}, \frac{1}{3}, \ldots, \frac{1}{100}
    $$

    At each step, two numbers $a$ and $b$ are selected arbitrarily from the list, deleted, and replaced by the single number $ab+ a + b$. After $99$ steps, one number is left. What are the possible values for this number?

It's probably not ideal to try this problem with all $100$ numbers to start, so let's try a simpler problem.

### Rough work

Start with $1, \dfrac{1}{2}, \dfrac{1}{3}, \dfrac{1}{4}$ and try following the procedure a couple of times to see what happens.

We remove $1$ and $\dfrac{1}{2}$ and replace them with $1 \cdot \dfrac{1}{2} + 1 + \dfrac{1}{2} = 2$. The list is now $2, \dfrac{1}{3}, \dfrac{1}{4}$.

Next we could remove $2$ and $\dfrac{1}{4}$ and replace them with $2 \cdot \dfrac{1}{4} + 2 + \dfrac{1}{4} = \dfrac{11}{4}$. The list is now $\dfrac{11}{4}, \dfrac{1}{3}$.

When we remove $\dfrac{11}{4}$ and $\dfrac{1}{3}$ we replace them with $\dfrac{11}{4} \cdot \dfrac{1}{3} + \dfrac{11}{4} + \dfrac{1}{3} = 4$. So the number left is $4$.

Well start again with $1, \dfrac{1}{2}, \dfrac{1}{3}, \dfrac{1}{4}$.

We'll choose to remove $\dfrac{1}{2}$ and $\dfrac{1}{3}$ and replace them with $\dfrac{1}{2} \cdot \dfrac{1}{3} + \dfrac{1}{2} + \dfrac{1}{3} = 1$. The list is now $1, 1, \dfrac{1}{4}$.

Let's remove $1$ and $1$ and replace them with $1 \cdot 1 + 1 + 1 = 3$. The list is now $3, \dfrac{1}{4}$.

When we remove $3$ and $\frac{1}{4}$ we replace them with $3 \cdot \dfrac{1}{4} + 3 + \dfrac{1}{4} = 4$. The number left is again $4$.

Does this prove that the answer is always $4$?

Hopefully you know by now that the answer to that question is no. We could actually prove this by trying the $18$ different orders for removing numbers to get down to a single number. Can you see why there are $18$ different orders?

But, what happens in general? Let's try a different example and see if we can come up with a pattern.

Let's start instead with $1, \dfrac{1}{2}, \dfrac{1}{3}$.

We remove $\dfrac{1}{2}$ and $\dfrac{1}{3}$, for example, and replace with $\dfrac{1}{2} \cdot \dfrac{1}{3} + \dfrac{1}{2} + \dfrac{1}{3} = 1$. The list now consists of $1, 1$.

We remove $1$ and $1$ and replace with $1 \cdot 1 + 1 + 1 = 3$. The number left is $3$.

What does this suggest might happen in general?

In the two examples with $4$ numbers, we got the same answer, $4$, at the end. We then repeated with $3$ numbers, and we got the answer $3$ at the end. Our guess might be with $100$ numbers, we always get the same answer at the end, and that answer is always $100$.

So far, we've tried a simpler problem. We found a pattern. Now we have to prove our guess. How? What other strategy does this problem suggest?

Since the final number doesn't change, the strategy of finding an invariant seems like a good possibility. Finding the invariant in this problem is not at all easy, but it's really neat when you find it.

Take a few minutes to see if you can find anything.

### Narrated solution

Consider a list of numbers $x_1,x_2,x_3,\ldots,x_m$.

Suppose that two numbers are removed and replaced according to the given process.

Without loss of generality, assume that $x_1$ and $x_2$ are removed and replaced with $x_1x_2 + x_1 + x_2$. This leaves a list with one fewer number. The first number is the new number, and the remaining numbers are still in the list: $x_1x_2 + x_1 + x_2, x_3,\ldots,x_m$.

These lists have the invariant property that when $1$ is added to each number and the results are multiplied together, the product is constant. Really? This seems obscure. Why is this true?

This is true because $rs + r + s + 1 = (r+1)(s+1)$. When I saw $rs+r+s$, I guessed that there would be something involving this factorization. But I couldn't figure out what. I actually figured this out while sitting and watching a play with my kids. (Please don't tell my wife.)

Therefore,

$$
(x_1x_2 + x_1 + x_2+1)(x_3+1)\cdots(x_m+1) = (x_1+1)(x_2+1)(x_3+1)\cdots(x_m+1)
$$

This confirms that this property is an invariant of this process because the property holds for a list of arbitrary length and then for the list obtained by applying the process to this list. Repeatedly applying this process will thus continue to maintain the property.

Suppose that $N$ is a possible final number starting with the list

$$
1, \frac{1}{2}, \frac{1}{3}, \ldots, \frac{1}{100}
$$

The invariant property holds using this initial list and final number.

Therefore,

$$
\begin{align*} N + 1 & = (1+1)\left(\dfrac{1}{2}+1\right)\left(\dfrac{1}{3}+1\right) \cdots \left(\dfrac{1}{100}+1\right) \\ & = \dfrac{2}{1}\cdot \dfrac{3}{2} \cdot \dfrac{4}{3} \cdot \cdots \cdot \dfrac{101}{100} \\ & = \dfrac{101}{1} \end{align*}
$$

since the product telescopes again (we've just seen this recently). And so $N+1=101$, which tells us that $N = 100$.

Therefore, there is only one possible final number, $100$. $\square$

To summarize, we tried a simpler problem; we found a pattern; we discovered an invariant property. **Question:** Can you modify the expression for a replacement to come up with a similar invariant problem?

## Concluding thoughts

So here we are at the end of our journey through problem solving. Congratulations on making it through $160$ problems!

Along the way, you may have consciously or subconsciously categorized these problems into at least three categories:

<!-- -->

1.  **Easy.** You could see how to do these right off the bat and may have wondered why I included them.
2.  **Medium.** With a bit of work, you had some good ideas of how to proceed.
3.  **Hard.** Even with some work and some thought, you were not sure how to proceed.

I hope that you spent some time on all of these problems.

In category number 1, these should have been good opportunities to focus on the techniques and think about how you could use these in your classes.

In category number 2, these should have been good opportunities to use the techniques and stretch yourself mathematically.

In category number 3, these should have been good opportunities to get really frustrated, which is a really important mathematical opportunity.

None of us can ever say that we have fully learned to be a problem solver. There are always more problems to try and way more to learn.

I hope that you've learned some mathematics, have gotten some ideas of things to incorporate in your classes, and have had some fun along the way.

Thank you for taking this journey with me.
