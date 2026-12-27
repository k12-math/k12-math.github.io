---
title: "Try a simpler problem"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1043"
course: "Problem Solving and Mathematical Discovery"
---

# Try a simpler problem

## Written solution — Problem 38

!!! info ""

    **Problem 38**

    Three identical rectangles $PQRS$, $WTUV$, and $XWVY$ are arranged, as shown, so that $RS$ lies along $TX$. The perimeter of each of the three rectangles is $21$ cm. What is the perimeter of the whole shape?

    ![](../../../assets/cemc/problem-solving/4aff5a85-problem38-1.svg)

??? success "Solution"

    Let the width of each of the identical rectangles be $a$.

    In other words, $QP=RS=TW=WX=UV=VY=a$.

    Let the height of each of the identical rectangles be $b$.

    In other words, $QR=PS=TU=WV=XY=b$.

    The perimeter of the whole shape equals

    $$
    QP+PS+SX+XY+VY+UV+TU+TR+QR
    $$

    Substituting for known lengths, we obtain

    $$
    a+b+SX+b+a+a+b+TR+b
    $$

    or $3a+4b+(SX+TR)$.

    But $SX+TR = (TR + RS + SX) - RS = (TW + WX) - RS = a+a-a=a$.

    Therefore, the perimeter of the whole shape equals $4a+4b$.

    The perimeter of one rectangle is $2a+2b$, which we are told equals $21$ cm.

    Finally, the perimeter of the whole shape is thus $2(2a+2b)$ which equals $42$ cm. $\square$

Our next technique: Try a simpler problem.

Trying a simpler problem is a solid mathematical technique.

It's more likely to help us find an answer rather than a solution. Making a problem simpler often changes the problem into one that isn't equivalent to the given problem.

This technique can be useful in multiple choice problems (for the reason above). We're not going to spend any time talking about general strategies for solving multiple choice problems but this is one that can work.

Trying a simpler problem might give us some insight as to what is happening in the more general problem and this might suggest to us a path to follow.

One way in which we often “try a simpler problem” is in looking at small cases and then finding a pattern. Where have we done that so far?

Well, we connected Problem 1 to Problem 2 when we reduced a three-dimensional problem to a two-dimensional problem. We did it in Problem 3, where we converted a general problem to a specific problem. We did this in Problems 28 and 29, where we looked at a cycle of units digits. And we did it in Problem 34 when we looked at toothpicks in smaller grids to try to find out what was happening in a bigger grid.

!!! info ""

    **Problem 36**

    An integer $x$ is chosen so that $3x+1$ is an even integer. Which of the following must be an odd integer?

    $$
    \begin{align*} (\text{A})\ x+3 && (\text{B})\ x-3 && (\text{C})\ 2x && (\text{D})\ 7x+4 && (\text{E})\ 5x+3 \end{align*}
    $$

Strategy: let's try a simpler problem by picking a specific value of $x$.

Since this is a multiple choice problem, this might actually do the trick. Even if it weren't multiple choice, it might let us figure out what the answer was, which could then allow us to have a better chance at finding a solution.

## Narrated solution 1

If $x=1$, then $3x+1=4$, which is an even integer. So this is a valid $x$ for the problem.

In this case, the five given choices are

$$
\begin{align*} (\text{A})\ x+3=4 && (\text{B})\ x-3=-2 && (\text{C})\ 2x=2 && (\text{D})\ 7x+4=11 && (\text{E})\ 5x+3=8 \end{align*}
$$

Of these, the only odd integer is $(\text{D})$, which must then be the answer to the question.

Therefore, since $x=1$ satisfies the initial criteria, then $(\text{D})$ must be the correct answer as the result must be true no matter what integer value of $x$ is chosen that makes $3x+1$ even. $\square$

This is a good example of the strategy trying a simpler problem giving us an answer, but not really giving us a lot of insight into actually what was going on behind the scenes.

## Variation of the problem

What if choice $(\text{E})$ were $\frac{1}{2}x+\frac{1}{2}$ instead of $5x+3$?

In this case, trying $x=1$ would give us

$$
\begin{align*} (\text{A})\ 4 && (\text{B})\ -2 && (\text{C})\ 2 && (\text{D})\ 11 && (\text{E})\ 1 \end{align*}
$$

What would this tell us?

This would eliminate $(\text{A})$, $(\text{B})$, and $(\text{C})$ as possible answers, but wouldn't eliminate $(\text{D})$ or $(\text{E})$.

We might then try $x=3$. And we only actually have to try this in $(\text{D})$ and $(\text{E})$.

If $x=3$, then $3x+1$ is even, which we want. This gives $7x+4=25$ and $\frac{1}{2}x+\frac{1}{2}=2$, which confirms that $(\text{D})$ is the answer, since $(\text{E})$ is not **always** odd.

## Narrated solution 2

Let's go back to the original Problem 36, not the variation.

So we know what the answer is. We know that the answer must be $7x+4$ which is $(\text{D})$, but we don't really understand why. Solution 1 that we wrote was a great solution to the multiple choice question; it gave us the correct answer. But it really only worked because it was multiple choice, and we had a list of answers. Let's work through a more general solution here.

If $x$ is an integer for which $3x+1$ is even, then $3x$ must be odd, since it is $1$ less than an even integer.

If $3x$ is odd, then $x$ must be odd (since if $x$ is even, then $3x$ would be even).

If $x$ is odd, then $x+3$ is even (odd plus odd equals even), so $(\text{A})$ cannot be correct.

Similarly, if $x$ is odd, then $x-3$ is even (odd minus odd equals even), so $(\text{B})$ cannot be correct.

If $x$ is odd, then $2x$ is even (even times odd equals even), so $(\text{C})$ cannot be correct. (This one would be even regardless of whether $x$ was even or odd.)

If $x$ is odd, then $7x$ is odd (odd times odd equals odd) and so $7x+4$ is odd (odd plus even equals odd).

If $x$ is odd, then $5x$ is odd (odd times odd equals odd) and so $5x+3$ is even (odd plus odd equals even), so $(\text{E})$ cannot be correct.

Therefore, the one expression which must be odd for every $x$ that makes $3x+1$ even is $7x+4$. $\square$

So let's just recap. In Solution 1, we tried a simpler problem by choosing a specific value of $x$. And that gave us the answer, but didn't really give us a general solution. Now, in Solution 2, we've argued through why that answer is correct and come up with a general solution that would work outside of the multiple choice context.

An additional approach, if we really wanted one more, would be to consider $x=2n$, a general even integer, and $x=2n+1$, a general odd integer, and try to figure things out even a little bit more algebraically.

!!! info ""

    **Problem 37**

    For a positive integer $n$, $f(n)$ is defined as the exponent of the largest power of $3$ that divides $n$.

    For example, $f(126) = 2$ since $126 = 3^2 \times 14$, so $3^2$ divides $126$ but $3^3$ does not.

    Given that $f(a) = 8$ and $f(b) = 7$, determine all possible values of $f(a+b)$.

This problem is a little bit more abstract.

## Understanding the problem

Even though we were given an example, let's try another one to make sure that we understand the mathematical object in this problem.

What is the value of $f(405)$?

Since $405 = 5 \cdot 81 = 5 \cdot 3^4$ and $5$ is not a multiple of $3$, then $f(405)=4$.

Now let's go to the given question.

There are at least two reasonable ways to try a simpler problem here:

<!-- -->

-   Pick values of $a$ and $b$ that satisfy $f(a)=8$ and $f(b)=7$
-   Reduce the $8$ and the $7$ to smaller numbers.

Let's do some playing.

Let's try choosing $a=81$ and $b=27$. These satisfy $f(a)=4$ and $f(b)=3$. What is $f(a+b)$?

Well, $a+b=108 = 3\cdot 36 = 3^2 \cdot 12 = 3^3 \cdot 4$ and so $f(a+b)=3$.

How do we know how to reduce the $8$ and the $7$ like we've done here to $4$ and $3$? How can we tell what the important connection is between $8$ and $7$?

Well, we can't really without doing some fiddling here. Perhaps it's that $8$ and $7$ are consecutive. Perhaps it's that $8$ is bigger than $7$. Maybe there's a different connection that is not so obvious.

Well, let's try another one. Let's suppose $a=3^8 = 6561$ and $b = 2 \cdot 3^7 = 4374$, which satistfy $f(a)=8$ and $f(b)=7$. Now these aren't the simplest choices of $a$ and $b$ here that satisfy $f(a)=8$ and $f(b)=7$. What is $f(a+b)$?

Well, $a+b=10935 = 3 \cdot 3645 = 3^2 \cdot 1215 = 3^3 \cdot 405 = 3^7 \cdot 5$ and so $f(a+b)=7$.

That's two versions of a simpler problem here. Let's try a third.

What if $a$ and $b$ are unknown integers with $f(a)=4$ and $f(b)=3$? In this case, what is $f(a+b)$? Can we figure this out?

Here, $a=3^4m = 81m$ and $b=3^3n = 27n$ for some integers $m$ and $n$ that are not multiples of $3$.

Then $a+b=81m+27n = 27(3m+n)$.

So there are at least three factors of 3 in the 27, but can $3m+n$ be a multiple of $3$?

There's an interesting irony here. We've taken our problem, we've tried a simpler problem by making $f(a)$ and $f(b)$ be\
$4$ and $3$ instead of $8$ and $7$. Now we've got, in our attempt to solve that simpler problem, to the situation where $a+b$ is $27(3m+n)$.

Now what do we need to do? We need to figure out whether $3m+n$ can be a multiple of $3$. How can we do that?

Well, we could try a simpler problem. We could plug-in values of $m$ and $n$. But, maybe there's a better way.

Let's go back to the general question, now that we've looked at these three variations. Do you think you see what's going on? Knowing what you think the answer is going to be really helps to try to solve the question.

## Narrated solution

Since $f(a)=8$, then the exponent of the largest power of $3$ that divides $a$ is $8$. (That's the definition of $f$.) That is, $a=3^8m$ for some positive integer $m$, and $3$ does not divide $m$.

Since $f(b)=7$, then the exponent of the largest power of $3$ that divides $b$ is $7$. That is, $b=3^7n$ for some positive integer $n$, and $3$ does not divide $n$. (Again, that's the definition.)

Substituting and simplifying, we get

$$
\begin{align*} a+b&=3^8m + 3^7n\\&=3^7(3m+n) \end{align*}
$$

(There's that pesky $3m+n$ thing again.)

So we're looking at $a+b$. We want to count the number of factors of $3$ in $a+b$. Based on our earlier "trying a simpler problem" ideas, we think the answer should be $7$. And I've got a $7$ sitting right there. This means that $3m+n$ shouldn't be a multiple of $3$. Can we show this somehow?

Since $3$ divides $3m$ but $3$ does not divide $n$, then $3$ does not divide the sum $3m+n$. (A multiple of $3$ plus a non-multiple of $3$ can't be a multiple of $3$.)

That is, $3m+n$ is not a multiple of $3$ and so the largest power of $3$ that divides $a+b$ is $3^7$.

Therefore, $f(a+b)=7$. $\square$

Let's just recap this problem. We started with a kind of abstract problem. We talked about trying to find a simpler problem that we could solve, and we found three variations of the original problem. These three variations perhaps gave us some intuition as to what the answer would be for the original problem, and then we were able to solve that original problem.

!!! info ""

    **Problem 38**

    Three identical rectangles $PQRS$, $WTUV$, and $XWVY$ are arranged with $WTUV$ and $XWVY$on the bottom and $PQRS$ on top, so that $RS$ lies along $TX$.

    ![](../../../assets/cemc/problem-solving/4aff5a85-problem38-1.svg)

    The perimeter of each of the three rectangles is $21$ cm. What is the perimeter of the whole shape?

## Rough work

Three things jump out at me when I read this problem:

<!-- -->

-   The configuration of the rectangles is not completely determined. (We know some part of it, but the top rectangle, $PQRS$, can slide back and forth across the bottom ones.)
-   The dimensions of each rectangle are undetermined. (We know the perimeter of each is fixed, but we don't know the actual dimensions.)
-   The wording implies that there is a single answer to the problem. (That is, the perimeter of the whole shape does not depend on the position of the top rectangle, or presumably, the actual dimensions of each of the three identical rectangles.)

Well, we're in "trying a simpler problem", so let's try simpler problem. How? Well, we could either specify a configuration and/or we could specify side lengths.

Let's pick a specific configuration that makes a calculation easier, but not specify side lengths. You could try that yourself if you want.

Well, what can we choose?

I want to choose the configuration where the top rectangle slides all the way over to the left so that $R$ and $S$ coincide with $T$ and $W$.

![We have arbitrarily chosen WTUV to sit to the left of XWVY. QTU and PSV are each now collinear.](../../../assets/cemc/problem-solving/5d606de1-problem38-2.svg)

(Think about some other special configurations that you could try.)

To determine the perimeter, let's count widths and heights that form this.

There are $4$ widths of rectangles as part of the perimeter of the whole shape: $QP, UV, VY, WX$.

There are $4$ heights: $QT, TU, PW, XY$.

Therefore, the perimeter of the whole shape has four widths and four heights—that is $2$ times the perimeter of one rectangle—and so is $42$ cm.

Let's see if we can solve the problem in general now and see if counting widths and heights is a good strategy that can be incorporated when the configuration is not entirely pinned down. So here, trying a simpler problem might allow us to actually figure out a solution.

## Narrated solution

![](../../../assets/cemc/problem-solving/4aff5a85-problem38-1.svg)

Let the width of each of the identical rectangles be $a$. So there are six segments of length $a$.

In other words,

$$
QP=RS=TW=WX=UV=VY=a
$$

Let the height of each of the identical rectangles be $b$. Again, 6 segments of length $b$.

In other words,

$$
QR=PS=TU=WV=XY=b
$$

The perimeter of the whole shape equals

$$
QP+PS+SX+XY+VY+UV+TU+TR+QR
$$

(You could try to say that really fast if you want.)

Most of these lengths are lengths that we know. Substituting for known lengths and simplifying, we obtain

$$
a+b+SX+b+a+a+b+TR+b=3a+4b+(SX+TR)
$$

Well, what can we figure out about $SX + TR$?

$$
\begin{align*} SX+TR\ &= (TR + RS + SX) - RS & (\text {adding and subtracting } RS) \\ &= (TW + WX) - RS \\ &= a+a-a & (\text{the sum of two widths and removing one width})\\ &=a \end{align*}
$$

Therefore, the perimeter of the whole shape equals $4a+4b$.

The perimeter of one rectangle is $2a+2b$, which we are told equals $21$ cm.

So, the perimeter of the whole shape is thus $2(2a+2b)$ which equals $42$ cm (just like we found previously). $\square$

Again, the strategy of trying a simpler problem gave us the answer but not a solution. And perhaps, suggested a little bit of how to proceed to find a real solution to the problem.

## Written solution

See the side navigation for a formal written solution to Problem 38.

!!! info ""

    **Problem 39**

    A cylinder has radius $12$ and height $30$. The top circular face of the cylinder is the base of a cone and the centre of the bottom circular base of the cylinder is the vertex of the cone. A sphere is placed inside so that it touches the cone, the bottom base of the cylinder, and the side of the cylinder as shown.

    ![Note: The top hemisphere of the sphere is touching the cone.](../../../assets/cemc/problem-solving/e234d8ba-problem39-1.svg)

    What is the radius of the sphere?

Here's one final example of trying a simpler problem. Often in problems involving three-dimensional geometry, trying somehow to reduce to a two-dimensional problem is the best approach and in this case is often an equivalent approach. So trying a simpler problem actually is equivalent to trying the original problem. Sometimes.

## Narrated solution

### Simplifying the problem

Often in these problems, a good strategy is to try to find a two-dimensional cross-section of the three-dimensional figure that captures all or as much of the information that we want as possible.

We slice the cylinder, cone, and sphere using a vertical plane that passes through the centres of the top and bottom faces of the cylinder and through the centre of the sphere. Slicing through centers, vertical axes, etc. is usually the best approach.

The resulting cross-sections of the cylinder, cone, and sphere are a rectangle, triangle, and circle, respectively. Can you see this? Some people find this visualization relatively straightforward. Many of the rest of us don't.

![The rectangle is labelled ABCD and triangle ABE with E lying on side CD.](../../../assets/cemc/problem-solving/31f5e511-problem39-2.svg)

Since the sphere is touching the cylinder and the cone, then by slicing the cylinder in this way, the resulting circle is tangent to two sides of the rectangle (at $F$ and $H$) and a side of the triangle (at $G$).

![F lies on side AD and H lies on side CD of the rectangle with H between D and E. G lies on side AE of the triangle.](../../../assets/cemc/problem-solving/160f6fb9-problem39-3.svg)

Let $O$ be the centre of the sphere. Join $O$ to $F$, $G$, and $H$.

![](../../../assets/cemc/problem-solving/1dd7bc51-problem39-4.svg)

Since radii are perpendicular to tangents at the resulting point of tangency, then $OF$ is perpendicular to $AD$, $OG$ is perpendicular to $AE$, and $OH$ is perpendicular to $DE$.

### Finding the radius

![](../../../assets/cemc/problem-solving/1dd7bc51-problem39-4.svg)

Let the radius of the sphere (which is now a circle) be $r$. Then $OF=OG=OH=r$.

Since the radius of the cylinder is $12$, then $DE=12$.

Since the height of the cylinder is $30$, then $AD=30$.

Since $FOHD$ has right angles at $F$, $D$, and $H$, then it must have four right angles, and so is a rectangle.

Since $OF=OH=r$, then $FOHD$ is in fact a square (it's a rectangle with two consecutive equal side lengths) with $DH=DF=r$.

Since $DE=12$ and $DH=r$, then $EH=12-r$ and since $AD=30$ and $DF=r$, then $AF=30-r$ (taking off the radii).

Since $AG$ and $AF$ are tangents to the circle from the same point, then $AG=AF=30-r$.

Let's just stop for a second to recap a circle fact. The circle fact says that the two tangents from the point $A$, for example, to the circle must have the same length.

To see this you could look at the triangles $AFO$ and $AGO$.

![Line AO is drawn to create triangle AFO and AGO.](../../../assets/cemc/problem-solving/ed81b40a-problem39-5.svg)

Both are right-angled (at $F$ and $G$), they have a common side ($AO$), and they have equal sides ($FO$ and $GO$, which are radii). Which means the triangles are congruent, and so $AF=AG$. Back to the solution.

Similarly, $EG=EH=12-r$.

Finally, $AE$ (the hypotenuse of that right-angled triangle) is $AG+GE$.

We know that $AE = \sqrt{12^2+30^2} = \sqrt{1044}$ (by the Pythagorean Theorem in $\triangle ADE$) and we also know that $AE = AG+GE$. Putting this together we have

$$
\begin{align*} AE &=AG+EG \\ \sqrt{1044} &= (30 - r) + (12 - r) \\ \sqrt{1044} &= 42 - 2r \\ r &= 21 - \frac{1}{2}\sqrt{1044} \\ r&= 21-\sqrt{261} \quad \square \end{align*}
$$

Now after we took the cross-sectional slice, there was still lots to do, but this would have been much harder without making this cut which simplified the problem into a two dimensional one.

This ends our section of solving problems by trying simpler problems. To recap, trying a simpler problem can often help us find an answer to the problem, although not always a solution, and trying a simpler problem sometimes gives us some insight into how to approach things.
