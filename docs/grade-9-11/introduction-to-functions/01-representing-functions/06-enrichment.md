---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/44/151/assignments/1181"
course: "Introduction to Functions"
---

# Enrichment

## Exercises

1.  *This is problem A4 from the 2014 [Canadian Senior Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    A function $f$ satisfies $f(x) + f(x + 3) = 2x + 5$ for all $x$. If $f(8) + f(2) = 12$, determine the value of $f(5)$.

2.  *This is Problem 2 from the 2010 [Hypatia Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    A function $f$ is such that$f(x) - f(x - 1) = 4x - 9$ and $f(5) = 18$.

    <!-- -->

    a.  Determine the value of $f(6)$.
    b.  Determine the value of $f(3)$.
    c.  If $f(x) = 2x^ 2 + px + q$, determine the values of $p$ and $q$.

3.  *This is Problem 3b from the 2003 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Suppose that the functions $f(x)$ and $g(x)$ satisfy the system of equations

    $$
    \begin{align*} f(x)+3g(x)&=x^2+x+6 \\ 2f(x)+4g(x)&= 2x^2+4 \end{align*}
    $$

    for all $x$. Determine the values of $x$ for which $f(x)=g(x)$.

4.  *This is Problem 4b from the 2004 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    If $f(x)=x^2-x+2$, $g(x)=ax+b$, and $f(g(x))=9x^2-3x+2$, determine all possible ordered pairs $(a, b)$ which satisfy this relationship.

5.  *This is Problem 4b from the 2018 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    A function $f$ is defined so that

    <!-- -->

    -   $f(1)=1$,
    -   if $n$ is an even positive integer, then$f(n)=f\left(\dfrac12n \right)$, and
    -   if $n$ is an odd positive integer with $n \gt 1$, then $f(n)=f(n-1)+1$.

    For example, $f(34)=f(17)$ and $f(17)=f(16)+1$.

    Determine the value of $f(50)$.

6.  *This is Problem 5a from the 2010 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    If $f(x)=2x+1$ and $g(f(x))=4x^2+1$, determine an expression for $g(x)$.

7.  *This is Problem 5b from the 2016 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    A function $f$ is defined so that if $n$ is an odd integer, then $f(n)=n-1$ and if $n$ is an even integer, then $f(n)=n^2-1$. For example, if $n=15$, then $f(n)=14$ and if $n=-6$, then $f(n)=35$, since $15$ is an odd integer and $-6$ is an even integer. Determine all integers $n$ for which $f(f(n))=3$.

8.  *This is Problem B2 from the 2015 [Canadian Senior Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    <!-- -->

    a.  If $f(x) = \dfrac{x}{ x-1}$ for $x \ne 1$, determine all real numbers $r \ne 1$ for which $f(r) = r$.
    b.  If $f(x) = \dfrac{x}{ x-1}$for $x \ne 1$, show that $f(f(x)) = x$ for all real numbers $x \ne 1$.
    c.  Suppose that $k$ is a real number. Define $g(x) = \dfrac{2x}{x + k}$ for $x \ne -k$. Determine all real values of $k$ for which $g(g(x)) = x$ for every real number $x$ with $x \ne -k$ and $g(x) \ne -k$.
    d.  Suppose that $a$, $b$, and $c$ are non-zero real numbers. Define $h(x) = \dfrac{ax + b}{bx + c}$ for $x \ne -\dfrac{c}{b}$ . Determine all triples $(a, b, c)$ for which $h(h(x)) = x$ for every real number $x$ with $x \ne -\dfrac{c}{b}$ and $h(x) \ne -\dfrac{c}{b}$.

9.  *This is Problem B3 from the 2017 [Canadian Senior Mathematics Challenge](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    <!-- -->

    a.  Consider a function $f$ with $f(1) = 2$ and $f (f(n)) = f(n) + 3n$ for all positive integers $n$. When we substitute $n = 1$, the equation $f (f(n)) = f(n) + 3n$ becomes $f (f(1)) = f(1) + 3(1)$. Since $f(1) = 2$, then $f(2) = 2 + 3 = 5$. Continuing in this way, determine the value of $f(26)$.

    b.  Prove that there is no function $g$ with $g(1) = 2$ and $g (g(n) + m) = n + g(m)$ for all positive integers $n$ and $m$.

    c.  Prove that there is exactly one function $h$ with the following properties:

        <!-- -->

        -   the domain of $h$ is the set of positive integers,
        -   $h(n)$ is a positive integer for every positive integer $n$, and
        -   $h (h(n) + m) = 1 + n + h(m)$ for all positive integers $n$ and $m$.

??? success "Answers"

    1.  $f(5)=6$

    2.  <!-- -->

        a.  $f(6)=33$
        b.  $f(3)=0$
        c.  $p=-7$ and $q=3$

    3.  $x=5$, $x=-2$

    4.  $(3,~0)$ and $(-3,~1)$

    5.  $f(50)=3$

    6.  An expression for $g(x)$ is $x^2 - 2x + 2$.

    7.  $n=3$, $n=-1$

    8.  <!-- -->

        a.  $r = 0$, $r=2$
        b.  See the solutions for the proof.
        c.  $k =-2$
        d.  All triples $(a,b,c)$ of the form $(a,b,-a)$ where $a$ and $b$ are non-zero real numbers.

    9.  <!-- -->

        a.  $f(26)=59$
        b.  See the solutions for the proof.
        c.  See the solutions for the proof.

??? success "Solutions"

    1.  **Approach 1**

        Since $f(x)+f(x+3)=2x+5$ for all $x$, then using $x=2$ we obtain $f(2)+f(5)=2(2)+5$ and so:

        $$
        f(2)+f(5)=9 \tag{1}
        $$

        Also, using $x=5$, we obtain $f(5)+f(8)=2(5)+5$, and so:

        $$
        f(5)+f(8)=15 \tag{2}
        $$

        Adding these two equations, we obtain $f(2)+f(8)+2f(5) = 24$.

        Since $f(8)+f(2)=12$, then:

        $$
        \begin{align*} f(2) + f(8) + 2f(5) &= 24\\ 12+2f(5) &=24\\ 2f(5) &= 12\\ f(5) &= 6 \end{align*}
        $$

        Therefore, $f(5)=6$.

        **Approach 2**

        The function $f(x)=x+1$ satisfies the required properties, since

        <!-- -->

        -   $f(x+3)=(x+3)+1=x+4$ and so $f(x)+f(x+3)=(x+1)+(x+4)=2x+5$, and
        -   $f(2)=2+1=3$ and $f(8)=8+1=9$ gives $f(8)+f(2)=12$.

        So $f(x)=x+1$ is a function that works and the question implies that the value of $f(5)$ is the same no matter which function $f$ that satisfies the given properties is chosen.

        Therefore, $f(5)=5+1=6$.

        (Note that there may be other functions that satisfy these relationships.)

    2.  <!-- -->

        a.  Substituting $x=6$, then $f(x)-f(x-1)=4x-9$ becomes $f(6)-f(5)=4\times6-9$.

            Since $f(5)=18$, then $f(6)-18=24-9$ or $f(6)-18=15$ and $f(6)=33$.

        b.  Substituting $x=5$, then $f(x)-f(x-1)=4x-9$ becomes $f(5)-f(4)=4\times5-9$.

            Since $f(5)=18$, then $18-f(4)=20-9$ or $18-f(4)=11$ and $f(4)=7$.

            Substituting $x=4$, then $f(x)-f(x-1)=4x-9$ becomes $f(4)-f(3)=4\times4-9$.

            Since $f(4)=7$, then $7-f(3)=16-9$ or $7-f(3)=7$ and $f(3)=0$.

        c.  Since $f(5)=18$, then $2(5)^2+5p+q=18$, or $50+5p+q=18$ and so $5p+q=-32$.

            Since $f(3)=0$, then $2(3)^2+3p+q=0$, or $18+3p+q=0$ and so $3p+q=-18$.

            We solve the system of equations:

            $$
            \begin{align*} 5p+q&=-32\\ 3p+q&=-18 \end{align*}
            $$

            Subtracting the second equation from the first gives $2p=-14$ or $p=-7$.

            Substituting $p=-7$ into the first equation gives $5(-7)+q=-32$, or $-35+q=-32$ and $q=3$.

            Therefore if $f(x)=2x^2+px+q$, then $p=-7$ and $q=3$.

    3.  **Approach 1**

        We solve the system of equations for $f(x)$ and $g(x)$.

        Dividing out the common factor of $2$ from the second equation and rearranging, we get:

        $$
        \begin{align*} f(x)+2g(x)&=x^2+2\\ f(x) &= x^2+2-2g(x) \tag{1} \end{align*}
        $$

        Subtracting from the first equation, we get:

        $$
        g(x)=x+4 \tag{2}
        $$

        Thus, substituting Equation $(2)$ into Equation $(1)$ yields:

        $$
        \begin{align*} f(x)&=x^2+2-2g(x)\\ &=x^2+2-2(x+4)\\ &=x^2-2x-6 \end{align*}
        $$

        Equating $f(x)$ and $g(x)$, we obtain

        $$
        \begin{align*} x^2-2x-6 &= x+4\\ x^2-3x-10 &= 0\\ (x-5)(x+2) &= 0 \end{align*}
        $$

        Therefore, $x=5$ or $x=-2$.

        **Approach 2**

        Instead of considering the equation $f(x)=g(x)$, we consider the equation $f(x)-g(x)=0$, and we try to obtain an expression for $f(x)-g(x)$ by manipulating the two given equations.

        After some experimentation, we can see that

        $$
        \begin{align*} f(x)-g(x) &= 2(2f(x)+4g(x))-3(f(x)+3g(x))\\[5px] &= 2(2x^2+4)-3(x^2+x+6)\\[5px] &= x^2-3x-10 \end{align*}
        $$

        So to solve $f(x)-g(x)=0$, we solve $x^2-3x-10=0$ or $(x-5)(x+2)=0$.

        Therefore, $x=5$ or $x=-2$.

    4.  First, we compute an expression for the composition of the two given functions:

        $$
        \begin{align*} f(g(x)) &= f(ax+b)\\ &= (ax+b)^2-(ax+b)+2\\ &= a^2x^2+2abx+b^2 -ax-b +2\\ &= a^2x^2 + (2ab-a)x +(b^2-b+2) \end{align*}
        $$

        But we already know that $f(g(x)) = 9x^2-3x+2$, so comparing coefficients, we see that

        $$
        \begin{align*} a^2&=9 \tag{1}\\ 2ab-a&=-3 \tag{2}\\ b^2-b+2&=2 \tag{3} \end{align*}
        $$

        From the first equation, $a=3$ or $a=-3$

        From the third equation, $b^2-b=b(b-1)=0$ so $b=0$ or $b=1$.

        There are thus $4$ possible pairs $(a,b)$ which could solve the problem. We will check which pairs work by looking at the second equation.

        From the second equation, $a(2b-1)=-3$ so if $a=3$ then $b=0$, and if $a=-3$ then $b=1$.

        Therefore, the possible ordered pairs $(a,b)$ are $(3,0)$ and $(-3,1)$.

    5.  We start with $f(50)$ and apply the given rules for the function until we reach $f(1)$:

        $$
        \begin{align*} f(50) & = f(25) & \text{since 50 is even and }\dfrac{1}{2}(50)=25\\ & = f(24) + 1 & \text{since 25 is odd and } 25-1 = 24\\ & = f(12) + 1 & \dfrac{1}{2}(24)=12\\ & = f(6) + 1 & \dfrac{1}{2}(12)=6\\ & = f(3) + 1 & \dfrac{1}{2}(6)=3\\ & = (f(2) + 1) + 1 & 3 -1 = 2\\ & = f(1) + 1 + 1 & \frac{1}{2}(2)=1\\ & = 1 + 1 + 1 & f(1)=1\\ & = 3 \end{align*}
        $$

        Therefore, $f(50)=3$.

    6.  **Approach 1**

        **This approach uses the concept of the inverse of a function, a topic that will be developed in a future lesson.**

        We use the fact that $g(x)=g(f(f^{-1}(x)))$.

        Since $f(x)=2x+1$, then to determine $f^{-1}(x)$ we solve $x = 2y+1$ for $y$ to get $2y = x-1$ or $y = \dfrac{1}{2}(x-1)$. Thus, $f^{-1}(x) = \dfrac{1}{2}(x-1)$.

        Since $g(f(x)) = 4x^2 + 1$, then

        $\begin{aligned} g(x) &= g(f(f^{-1}(x))) \\ & = g\left(f\left(\dfrac{1}{2}(x-1)\right)\right)\\ &= 4\left(\dfrac{1}{2}(x-1)\right)^2 + 1\\ &= 4\cdot \dfrac{1}{4}(x-1)^2 + 1\\ &= (x-1)^2 + 1\\ &= x^2-2x+2 \end{aligned}$

        **Approach 2**

        We use the expressions for $f(x)$ and $g(f(x))$ to construct $g(x)$.

        Since $f(x)$ is linear and $g(f(x))$ is quadratic, then it is likely that $g(x)$ is also quadratic.

        Since $f(x)=2x+1$, then $(f(x))^2 = 4x^2 + 4x + 1$.

        Since $g(f(x))$ has no term involving $x$, then we subtract $2f(x)$ (to remove the $4x$ term) to get

        $$
        (f(x))^2 - 2f(x) = (4x^2 + 4x+1)-2(2x+1) = 4x^2 - 1
        $$

        To get $g(f(x))$ from this, we add $2$ to get $4x^2 + 1$.

        Therefore, $g(f(x)) = (f(x))^2 - 2f(x) + 2$, and so an expression for $g(x)$ is $x^2 - 2x + 2$.

        **Approach 3**

        We use the expressions for $f(x)$ and $g(f(x))$ to construct $g(x)$.

        Since $f(x)$ is linear and $g(f(x))$ is quadratic, then it is likely that $g(x)$ is also quadratic.

        Suppose that $g(x)=ax^2+bx+c$ for some real numbers $a,b,c$.

        Then:

        $$
        \begin{align*} g(f(x)) & = g(2x+1) \\ & = a(2x+1)^2 + b(2x+1) + c\\ & = a(4x^2+4x+1) + b(2x+1) + c\\ & = 4ax^2 + (4a+2b)x+(a+b+c) \end{align*}
        $$

        Since we are told that $g(f(x))=4x^2+1$, then we can compare coefficients to deduce that $4a=4$ and $4a+2b=0$ and $a+b+c=1$.

        <!-- -->

        -   From the first equation, $a=1$.
        -   From the second equation, $b = -2a=-2$.
        -   From the third equation, $c=1-a-b=2$.

        Therefore, an expression for $g(x)$ is $x^2-2x+2$.

    7.  **Approach 1**

        Let $m=f(n)$. The equation $f(f(n))=3$ becomes $f(m) = 3$.

        Suppose that $f(m) = 3$ and $m$ is odd.

        By definition, we have $f(m)=m-1=3$ and so $m=4$, which is not odd, so this case cannot happen.

        Suppose that $f(m) = 3$ and $m$ is even.

        By definition, we have $f(m) = m^2 - 1 = 3$ and so $m^2 = 4$ or $m = \pm 2$, each of which is even.

        Therefore, if $f(f(n))=3$, then $f(n) = 2$ or $f(n) = -2$.

        Suppose that $f(n) = 2$ or $f(n) = -2$ and $n$ is odd.

        By definition, we have $n-1=2$ (giving $n=3$) or $n-1=-2$ (giving $n=-1$). Each of these resulting values of $n$ is odd.

        Suppose that $f(n) = 2$ or $f(n) = -2$ and $n$ is even.

        Then $n^2 - 1 = 2$ or $n^2 - 1=-2$ which give $n^2 = 3$ or $n^2 = -1$, neither of which is possible if $n$ is an integer.

        Thus, the integers $n$ for which $f(f(n)) = 3$ are $n=3$ and $n=-1$.

        (We can check by substitution that each of these satisfies the original equation.)

        **Approach 2**

        We consider the cases of $n$ even and $n$ odd separately.

        Suppose that $n$ is even.

        Then $n^2$ is even and so $f(n) = n^2-1$ must be odd.

        Thus, $f(f(n)) = f(n^2 - 1) = (n^2-1)-1 = n^2-2$, since $f(m) = m -1$ when $m$ is odd.

        For $n$ to be even and $f(f(n))=3$, we must have $n^2 - 2 = 3$ or $n^2 = 5$.

        There are no integer solutions to this equation, and so there are no solutions in this case.

        Suppose that $n$ is odd.

        Then $f(n) = n-1$ must be even.

        Thus, $f(f(n)) = f(n-1) = (n-1)^2-1 = n^2-2n + 1 - 1 = n^2 - 2n$.

        For $n$ to be odd and $f(f(n))=3$, we must have $n^2 - 2n = 3$ or $n^2 - 2n - 3 = 0$.

        Factoring, we obtain $(n-3)(n+1)=0$ and so $n=3$ or $n=-1$, both of which are odd.

        Thus, the integers $n$ for which $f(f(n)) = 3$ are $n=3$ and $n=-1$.

        (We can check by substitution that each of these satisfies the original equation.)

    8.  <!-- -->

        a.  If $f(r) = r$, then $\dfrac{r}{r-1} = r$.

            Since $r \neq 1$, then $r = r(r-1)$ or $r = r^2 - r$ or $0 = r^2 - 2r$ and so $0 = r(r-2)$.

            Thus, $r = 0$ or $r=2$.

            We can check by substitution that each of these values of $r$ satisfies the original equation.

        b.  Since $f(x) = \dfrac{x}{x-1}$, then

            $$
            f(f(x)) = \dfrac{\dfrac{x}{x-1}}{\dfrac{x}{x-1}-1} = \dfrac{x}{x - (x-1)} = \dfrac{x}{1} = x
            $$

            as required.

            (Note that above we have multiplied both the numerator and denominator of the complicated fraction by $x-1$, which we can do since $x \neq 1$.)

        c.  When $x \neq -k$, $g(x) = \dfrac{2x}{x+k}$ is well-defined.

            When $x \neq -k$ and $g(x) \neq -k$, $g(g(x)) = \dfrac{ 2\left(\dfrac{2x}{x+k}\right)}{\dfrac{2x}{x+k}+k}$ is well-defined.

            The following equations are equivalent for all $x$ with $x \neq -k$ and $g(x) \neq -k$:

            $$
            \begin{align*} g(g(x)) & = x \\ \dfrac{2\left(\dfrac{2x}{x+k}\right)}{\dfrac{2x}{x+k}+k} & = x \\[5px] \dfrac{4x}{2x+k(x+k)} & = x & \left (\begin{gathered} \text{multiplying numerator and} \\ \text{ denominator by }x+k \end{gathered}\right)\\[5px] 4x & = x(2x+k(x+k)) \\[5px] 4x & = x(2x+kx + k^2) \\[5px] 4x & = (k+2)x^2 + k^2x \\[5px] 0 & = (k+2)x^2 + (k^2 - 4)x \\[5px] 0 & = (k+2)(x^2 + (k-2)x) \end{align*}
            $$

            Since there are values of $x$ for which $x^2 + (k-2)x \neq 0$, then to have $(k+2)(x^2 + (k-2)x) = 0$ for all $x$, we need to have $k+2 = 0$, or $k=-2$. (For example, if $k=1$, the equation would become $3(x^2-x)=0$ which only has the two solutions $x=0$ and $x=1$.)

            Therefore, $g(g(x)) = x$ for all $x$ with $x \neq -k$ and $g(x) \neq -k$ exactly when $k =-2$.

        d.  When $x \neq -\dfrac{c}{b}$, $h(x) = \dfrac{ax+b}{bx+c}$ is well-defined.

            When $x \neq -\dfrac{c}{b}$ and $h(x) = \dfrac{ax+b}{bx+c} \neq -\dfrac{c}{b}$, $h(h(x)) = \dfrac{a\left(\dfrac{ax+b}{bx+c}\right)+b}{b\left(\dfrac{ax+b}{bx+c}\right)+c}$ is well-defined.

            The following equations are equivalent for all $x$ with $x \neq -\dfrac{c}{b}$ and $h(x) \neq -\dfrac{c}{b}$:

            $$
            \begin{align*} h(h(x)) & = x \\[5px] \dfrac{a\left(\dfrac{ax+b}{bx+c}\right)+b}{b\left(\dfrac{ax+b}{bx+c}\right)+c} & = x \\[5px] \dfrac{a(ax+b)+b(bx+c)}{b(ax+b)+c(bx+c)} & = x \qquad\qquad\qquad\left (\begin{gathered} \text{multiplying numerator and} \\ \text{ denominator by }bx+c \end{gathered}\right)\\[5px] a(ax+b) + b(bx+c) & = x(b(ax+b)+c(bx+c)) \\[5px] (a^2+b^2)x + (ab+bc) & = (ab+bc)x^2 + (b^2+c^2)x \\[5px] 0 & = b(a+c)x^2 + (c^2-a^2)x - b(a+c) \end{align*}
            $$

            Since this "quadratic equation" is satisfied for infinitely many real numbers $x$, then it must be the case that all three of its coefficients are $0$.

            In other words, we must have $b(a+c)=0$ and $c^2-a^2 = 0$, and $b(a+c)=0$.

            Since $b \neq 0$, then $b(a+c)=0$ gives $a+c=0$ or $c=-a$.

            Note that if $c=-a$, then $c^2 - a^2 = 0$ and $b(a+c)=0$ as well.

            Therefore, $h(h(x)) = x$ for all triples $(a,b,c)$ of the form $(a,b,-a)$ where $a$ and $b$ are non-zero real numbers.

    9.  <!-- -->

        a.  Continuing to substitute values of $n$ back into $f(n)$, we obtain:

            $$
            \begin{align*} n=2: \qquad f(f(2)) & = f(2)+3\cdot 2 \\ f(5) & = 5 + 6 = 11 \\[3mm] n=5: \qquad f(f(5)) & = f(5)+3\cdot 5 \\ f(11) & = 11 + 15 = 26 \\[3mm] n=11: \qquad f(f(11)) & = f(11)+3\cdot 11 \\ f(26) & = 26 + 33 = 59 \end{align*}
            $$

            Therefore, $f(26)=59$.

        b.  We show that there is no such function $g$ by using the given information to derive two different outputs for a single input, which will give a contradiction of the important property of a function that there is only one output for a given input.

            At each step, we use values of $m$ and $n$ for which we already know the values of $g(m)$ and $g(n)$, which limits our options at each step.

            Assume that there exists a function $g$ with $g(1)=2$ and $g(g(n)+m)=n+g(m)$.

            <!-- -->

            -   If $n=1$ and $m=1$, then $g(g(1)+1)=1+g(1)$ or $g(2+1)=1+2$ and so $g(3)=3$.
            -   If $n=1$ and $m=3$, then $g(g(1)+3)=1+g(3)$ or $g(2+3)=1+3$ and so $g(5)=4$.
            -   If $n=3$ and $m=1$, then $g(g(3)+1)=3+g(1)$ or $g(3+1)=3+2$ and so $g(4)=5$.
            -   If $n=3$ and $m=2$, then $g(g(3)+2)=3+g(2)$ or $g(3+2)=3+g(2)$. Since $g(5)=4$, then $4=3+g(2)$ or $g(2)=1$.
            -   If $n=2$ and $m=4$, then $g(g(2)+4)=2+g(4)$ or $g(1+4)=2+5$ and so $g(5)=7$.

            Since $g(5)=4$ and $g(5)=7$, we have a contradiction.

            Therefore, there does not exist such a function $g$.

        c.  **Approach 1**

            First, we show that the function $h(n)=n+1$ for each positive integer $n$ satisfies the conditions.

            We note that this function satisfies the first two conditions.

            Thus, if $h(n)=n+1$ for each positive integer $n$,

            $$
            h(h(n)+m)=h(n+1+m)= (n+1+m)+1 = n+m+2
            $$

            and

            $$
            1+n+h(m) = 1+n+m+1 = n+m+2
            $$

            and so the third condition is satisfied.

            Next, we show that there is no other such function.

            Suppose that the function $h$ satisfies the three conditions and that $h(1)=k$.

            **Step 1: Show that $h(a+rk)=h(a)+2r$ for each integer $r \geq 1$**

            Using the functional equation with $n=1$ and $m=a$, we obtain $h(h(1)+a)=1+1+h(a)$ or $h(a+k)=h(a)+2$.

            Using the functional equation with $n=1$ and $m=a+k$, we obtain

            $$
            h(h(1)+a+k) = 1+1+h(a+k)
            $$

            or $h(a+2k)=2+h(a)+2=h(a)+4$.

            Using the functional equation with $n=1$ and $m=a+2k$, we obtain

            $$
            h(h(1)+a+2k) = 1+1+h(a+2k)
            $$

            or $h(a+3k)=2+h(a)+4=h(a)+6$.

            Assume that $h(a+(r-1)k)=h(a)+2(r-1)$ for some integer $r \geq 2$.

            Using the functional equation with $n=1$ and $m=a+(r-1)k$, we obtain

            $$
            h(h(1)+a+(r-1)k) = 1+1+h(a+(r-1)k)
            $$

            or $h(a+rk)=2+h(a)+2(r-1)=h(a)+2r$.

            **Step 2: Show that if $h(b)=h(c)$, then** $b=c$

            In other words, we show that the function $h$ is one-to-one.

            Suppose that $h(b)=h(c)$.

            Then for each positive integer $d$, $h(h(b)+d)=1+b+h(d)$ and $h(h(c)+d) = 1+c+h(d)$.

            Since $h(b)=h(c)$, then $h(h(b)+d)=h(h(c)+d)$ and so $1+b+h(d)=1+c+h(d)$ or $b=c$.

            **Step 3: Show that $k \leq 2$**

            From Step 1, $h(a+rk)=h(a)+2r$ for all positive integers $a$ and $r$.

            Suppose that $k \geq 3$.

            When $a=1$, we obtain $h(1+rk)=h(1)+2r$ for each positive integer $r$.

            The values of $h$ here form an infinite set of positive integers starting with $h(1)+2$ which are spaced $2$ apart.

            When $a=2$, we obtain $h(2+rk)=h(2)+2r$ for each positive integer $r$.

            The values of $h$ here form an infinite set of positive integers starting with $h(2)+2$ which are spaced $2$ apart.

            When $a=3$, we obtain $h(3+rk)=h(3)+2r$ for each positive integer $r$.

            The values of $h$ here form an infinite set of positive integers starting with $h(3)+2$ which are spaced $2$ apart.

            Since $k \geq 3$, then the inputs in these three sets are all distinct, since those in the first family give remainder $1$ when divided by $k$, those in the second family give remainder $2$ when divided by $k$, and those in the third family give remainder $3$ (or possibly $0$ if $k=3$).

            But the three sets of outputs $h(1)+2r$, $h(2)+2r$, and $h(3)+2r$ must overlap eventually, as there can be only two disjoint infinite sets with common difference $2$.

            This is a contradiction, so we cannot have $k \geq 3$, which means that $k \leq 2$.

            **Step 4: Show that $k=2$**

            We know that $k=1$ or $k=2$.

            If $h(1)=k=1$, the equation $h(1+rk)=h(1)+2r$ becomes $h(1+r)=1+2r$.

            Substituting $n = 1+r$ (or $r = n-1$) gives $h(n)=1+2(n-1)=2n-1$.

            In this case,

            $$
            h(h(n)+m)=h(2n-1+m)= 2(2n-1+m)-1 = 4n+2m-3
            $$

            and

            $$
            1+n+h(m) = 1+n+2m-1 = n+2m
            $$

            These two expressions are not always equal for all $n$ and $m$ (for example, when $n=m=2$).

            Therefore, we cannot have $k=1$. Thus, $k=2$.

            **Step 5: $h(n)=n+1$ when $n$ is odd**

            From $h(1+rk)=h(1)+2r$ and $k=2$, we obtain $h(1+2r)=2+2r=(2r+1)+1$ and so $h(n) = n+1$ when $n$ is odd.

            **Step 6: $h(n)=n+1$ when $n$ is even**

            From $h(2+rk)=h(2)+2r$, we obtain $h(2+2r)=h(2)+2r$.

            If we can show that $h(2)=3$, then we will obtain $h(2+2r)=3+2r$ as required.

            Since $h(x)$ is even when $x$ is odd and since $h$ is one-to-one, then $h(x)$ must be odd when $x$ is even.

            In particular, $h(2)$ is odd.

            From $h(h(n)+m)=1+n+h(m)$ with $n=2$ and $m=1$, we get $h(h(2)+1)=1+2+h(1)$ and so $h(h(2)+1)=5$.

            When $n$ is even, the values of $h(n)$ form an increasing sequence of odd positive integers.

            This is because $h(2)$ is odd and so $h(2)+2r$ is odd and increasing as $r$ increases, and so $h(2+2r)=h(2)+2r$ is odd and increasing as $r$ increases.

            Therefore, $h(h(2)+1)=5$ has to be the third smallest, or second smallest, or smallest value of $h(n)$ when $n$ is even.

            Since $h(2+2r)=h(2)+2r$, then the values of $h(x)$ when $x$ is even increase when $x$ increases by $2$.

            This means that we must have $h(6)=5$ or $h(4)=5$ or $h(2)=5$.

            If $h(6)=5$, then $h(h(2)+1)=5$ gives $h(2)+1=6$ or $h(2)=5$, which cannot be the case, since $h$ is one-to-one.

            If $h(2)=5$, then $h(h(2)+1)=5$ gives $h(2)+1=h(2)$ which cannot be the case.

            Therefore, $h(4)=5$ and so $h(2+2)=h(2)+2$ which gives $h(2)=5-2=3$.

            We have shown that the function $h(n)=n+1$ satisfies the given condition and that no other function does, as required.

            **Approach 2**

            Let $h$ be a function that satisfies the given properties, and consider the infinite set of lattice points of the form $(m,h(m))$, for $m=1,2,3,\ldots$.

            Let $a$ be a positive integer.

            When $n=a$ and $m=h(a)$, the functional equation is $h(h(a)+h(a))=1+a+h(h(a))$ or $h(2h(a))=1+a+h(h(a))$.

            Thus, the point $(2h(a),1+a+h(h(a)))$ is on the graph of $y=h(x)$.

            When $n=a$ and $m=2h(a)$, the functional equation becomes

            $$
            h(h(a)+2h(a))=1+a+h(2h(a))
            $$

            or $h(3h(a))=1+a+1+a+h(h(a))=2+2a+h(h(a))$.

            Thus, the point $(3h(a),2+2a+h(h(a)))$ is on the graph of $y=h(x)$.

            Suppose that $r$ is a positive integer and assume that $h(rh(a))=(r-1)+(r-1)a+h(h(a))$.

            When $n=a$ and $m=rh(a)$, the functional equation becomes

            $$
            \begin{align*} h(h(a)+rh(a)) &=1+a+h(rh(a)) \\ &=1+a+(r-1)+(r-1)a+h(h(a)) \\ & =r+ra+h(h(a))\end{align*}
            $$

            or $h((r+1)h(a))=r+ra+h(h(a))$.

            Thus, if the point $(rh(a),(r-1)+(r-1)a+h(h(a)))$ is on the graph of $y=h(x)$, then the point $((r+1)h(a),r+ra+h(h(a)))$ is on the graph of $y=h(x)$.

            This shows that the infinite set of points of the form $(sh(a),(s-1)+(s-1)a+h(h(a)))$ for integers $s \geq 2$ all lie on this graph.

            Note that to get from one point in this set to the next, we move $h(a)$ units to the right and $a+1$ units up.

            In other words, this infinite set of points on the graph forms a line with slope $\dfrac{a+1}{h(a)}$.

            Call this line $L_a$.

            Suppose that $b$ is a positive integer with $b \neq a$.

            A similar argument shows that the set of points $(th(b),(t-1)+(t-1)b+h(h(b)))$ for integers $t \geq 2$ all lie on this graph, which thus form a line $L_b$ with slope $\dfrac{b+1}{h(b)}$.

            Now consider the points $(n,h(n))$ on the graph of $y=h(x)$ where $n$ is a positive integer that is a multiple of $h(a)$ and is also a multiple of $h(b)$.

            There are infinitely many such points (for example, $n=wh(a)h(b)$ for positive integers $w$).

            These points lie on both $L_a$ and $L_b$, and so the slopes of these two lines must be equal.

            But this is true for every possible pair of distinct positive integers $a$ and $b$.

            Therefore, the quantity $\dfrac{a+1}{h(a)}$ must be constant for all positive integers $a$. (Another way to see this is to let $a=1$ and let $b$ range through all positive integers greater than $1$.)

            In other words, $\dfrac{a+1}{h(a)} = \dfrac{1}{c}$ for some constant $c$ or $h(a)=ca+c$ for all positive integers $a$.

            If $a=1$, then $h(1)=c+c=2c$.

            Setting $n=m=1$ in the equation $h(h(n)+m)=1+n+h(m)$, we obtain $h(h(1)+1)=1+1+h(1)$ which gives $h(2c+1)=2+2c$.

            Since $h(a)=ca+c$, then setting $a=2c+1$ gives $c(2c+1)+c=2+2c$ or $2c^2+2c=2+2c$ and so $c^2=1$.

            Since $c \gt 0$, then $c=1$ and so $h(n)=n+1$.

            (Solution 1 shows us that the function $h(n)=n+1$ does satisfy the requirements.)
