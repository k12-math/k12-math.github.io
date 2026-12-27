---
title: "Eliminate possibilities"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1035"
course: "Problem Solving and Mathematical Discovery"
---

# Eliminate possibilities

## Written solution — Problem 55

!!! info ""

    **Problem 55**

    Suppose that the twenty-seven integers $1,2,3,\ldots,25,26,27$ are arranged so that the smallest positive difference between any two adjacent integers is $N$. What is the maximum possible value of $N$?

??? success "Solution"

    Consider the integer $14$, which is the middle integer in the list $1,2,3,\ldots,25,26,27$.

    The maximum possible positive difference between $14$ and another number from this list is $13$.

    Therefore, in any arrangement, there must be a positive difference that is no larger than $13$.

    This tells us that $N$, the smallest of the positive differences, is less than or equal to $13$.

    To show that the maximum possible value of $N$ is $13$, we need to show that there actually exists an arrangement with $N=13$, since it is possible that, for some other reason, we could not make a list with $N=13$.

    Here is such an arrangement:

    $$
    14,27,13,26,12,25,11,24,10,23,9,22,8,21,7,20,6,19,5,18,4,17,3,16,2,15,1
    $$

    The positive differences between the pairs of adjacent integers are

    $$
    13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14
    $$

    Therefore, the maximum possible value of $N$ is $13$. $\square$

Another technique that is closely related to working systematically and using cases is eliminating possibilities. Eliminating possibilities is like saying “Here are a bunch of cases. Let's eliminate some of them and by doing so (directly or indirectly) figure out which ones work.”

This technique is often necessary in problems where we need to find a maximum or a minimum. Here we would need to establish a maximum, say, but we also need to show that nothing larger can actually work.

This technique can be helpful in multiple choice problems, particularly if we can eliminate all but one option.

This technique can also be used in contradiction arguments. Here, there are two possibilities: either something works or it doesn't work. Let's assume one is true, eliminate it, and so show by elimination that the other one must be true.

We've seen some examples of elimination in Problems 47 and 48. We did this in some sense in these problems, where we established ranges for some values by showing that everything outside those ranges couldn't work.

!!! info ""

    **Problem 55**

    Suppose that the twenty-seven integers $1,2,3,\ldots,25,26,27$ are arranged so that the smallest positive difference between any two adjacent integers is $N$. What is the maximum possible value of $N$?

## Strategy

Fiddle around until you have a good guess of what the maximum might be. Presumably, by finding a way of achieving this maximum. Then, we'll prove that no larger value is possible. It might be that we end up doing the argument first and then finding an example.

Let's fiddle.

Writing the numbers in increasing order $1,2,3,\ldots,25,26,27$ gives $N=1$, because each difference is $1$.

The list $1,3,5,\ldots,25,27,2,6,10,14,18,22,26,4,8,12,16,20,24$ has $N=2$. Can you see why? Can you understand what the definition of $N$ is?

Pause here and fiddle to see what you can find. How large can you make $N$?

## Narrated solution

Consider the integer $14$, which is the middle integer in the list from $1$ to $27$.

The maximum possible positive difference between $14$ and another number from this list is $13$.

Therefore, in any arrangement, there must be a positive difference that is no larger than $13$.

This tells us that $N$, the smallest of the positive differences, is less than or equal to $13$. Here, implicitly, we've actually eliminated all possibilities larger than $13$.

To show that the maximum possible value of $N$ is actually $13$, we need to show that there exists an arrangement with $N=13$, since it is possible that, for some other reason, even though we have a theoretical maximum of $13$, we might not be able to achieve it.

Here is such an arrangement:

$$
14,27,13,26,12,25,11,24,10,23,9,22,8,21,7,20,6,19,5,18,4,17,3,16,2,15,1
$$

The positive differences between the pairs of adjacent integers in this list are listed here (and are either $13$ or $14$):

$$
13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14,13,14
$$

Therefore, $N$ can be $13$ and can't be any bigger than $13$. So the maximum possible value of $N$ is $13$. $\square$

Have a look back at that arrangement. Can you see any structure in that arrangement? Or does it look random? Hopefully you can find some structure.

## Written solution

See the side navigation for a formal written solution to Problem 55.

!!! info ""

    **Problem 56**

    If $r$ and $s$ are different prime numbers, prove that $r(3r-2)(2s-1)$ can never be equal to a power of a prime number (that is, can never equal $t^n$ for some prime number $t$ and positive integer $n$).

## Strategy

What will our strategy be?

We'll assume that it can be a prime power and show that it cannot be the case.

This is contradiction or eliminating possibilities.

How would we know that this is a good approach? If you spent some time studying proofs, you will have encountered contradiction and developed some intuition. But generally it's hard to directly show that something is never true without approaching it from the other end.

Actually solving this problem requires an insight: for an integer to be a prime power, any divisor of it is a power of the same prime. Can you see how this will help?

## Narrated solution

We prove that $r(3r-2)(2s-1)$ can never be equal to a power of a prime number by assuming that $r(3r-2)(2s-1) = t^n$ for some prime number $t$ and positive integer $n$. (Here we are setting up our contradiction right from the beginning.)

Since the right side is a power of a prime number, then the only divisors of the right side are powers of $t$. Therefore, each of the factors on the left side must be powers of $t$. We will look at each factor in order.

Since $r$ is a factor on the left side and $r$ is itself a prime, then $r=t$. Therefore, $3r-2=3t-2$, and this must also be a power of $t$. We will show that $t$ must be $2$ for this to be the case. Huh? Maybe we will eliminate some possibilities here as well.

If $3t-2=t$, then $t=1$, which is not prime. (Remember, $1$ is not prime)

If $3t-2=t^2$ and $t$ is prime, then $t^2 - 3t+2=0$ so $(t-2)(t-1)=0$ and so $t=2$ or $t=1$. Since $t$ is to be a prime number, it must be the case that $t=2$.

This also tells us that if $t=2$, then $3t-2$ is only a power of a prime when $3t-2$, which has a fixed value of $4$, is $t^2$.

Now, could $3t-2 = t^u$ for some power $u \gt 2$ and prime $t \gt 2$?

If $u \gt 2$, then $t^u \gt t^2$, since $t \gt 1$.

If $t \gt 2$, then $t^2 - 3t + 2 = (t-2)(t-1) \gt 0$ so $t^2 \gt 3t-2$.

Thus, if $u \gt 2$, then $t^u \gt t^2 \gt 3t-2$. That means that the leftmost and rightmost parts of the chain of inequalities cannot be equal: $3t-2 \neq t^u$.

Therefore, if $3t-2$ is a power of $t$, then $t = 2$.

If $t=2$, then $t$ and $3t-2$ are both powers of $t=2$. Furthermore, $t=2$ is the only prime for which this can work.

But in this case, $2s-1$ is greater than $1$ and odd, and so cannot be a power of $t=2$. But it must be a power of $t$, since it is a factor of the left side.

This contradicts our original assumption.

Therefore, $r(3r-2)(2s-1)$ cannot be the power of a prime number. $\square$

!!! info ""

    **Problem 57**

    Diagonally opposite squares of an $8 \times 8$ chessboard are removed.

    ![Note that the two removed squares were black.](../../../assets/cemc/problem-solving/488f031e-chessboard.svg)

    You have $31$ dominoes, each of which can cover two squares that share an edge. Show how to cover the $62$ squares with $31$ dominoes, or prove that is impossible to do so.

To end this lesson, we're looking at another favourite problem from a CEMC colleague.

This is a classic problem. And it's well worth spending some time thinking about it, if you've never seen it before.

Can you find a tiling? It turns out that no matter how long you try, you'll never be able to find a tiling.

The solution requires some insight. But it is remarkably easy.

## Narrated solution

Suppose that the $62$ squares can be tiled with $31$ dominoes.

In this case, each domino covers $1$ black and $1$ white square, and so the dominoes cover $31$ black and $31$ white squares. This is because black and white squares are always adjacent.

But the chessboard originally had $32$ black and $32$ white squares, and now has $32$ of one colour and $30$ of the other. In the diagram for this problem, you'll see that two black squares have been removed. If we had removed the other two corner squares instead, we would have removed two white squares.

This is a contradiction, because $31$ and $31$ are not equal to $32$ and $30$, which means that tiling the modified chessboard with dominoes is impossible. $\square$

I'll point out here that this connects nicely all the way back to Problems 2, 3, and 5, where we were trying to tile with $1 \times 2$ tiles.

When seeing this problem for the first time, my colleague figured that it would be easier to prove that it was possible with one simple example, rather than to prove that it was impossible. It taught my colleague the value of not forever beating one's head against a wall and rereading the problem to look for something different.

This concludes our lesson on eliminating possibilities.
