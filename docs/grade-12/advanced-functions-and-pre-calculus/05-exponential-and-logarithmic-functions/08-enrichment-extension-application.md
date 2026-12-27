---
title: "Enrichment, Extension, Application"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/289"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, Application

## Exercises

1.  If $x$ and $y$ are integers and $2^{x+1}+2^x = 3^{y+2}-3^y$, find the values of $x$ and $y$.

2.  Find the value(s) of $x$ such that $\log_x(19x-30) = 3$

3.  If $x$ is a real number ($x \ne 0$) and

    $$
    \begin{align*} f(x) &= \frac{10^{\left( 1 + \tfrac{4}{x} \right)}}{1 + 10^{\left( 1 + \tfrac{4}{x} \right)}} \\ g(x) &= \log_{10} \left( \frac{f(x)}{1 - f(x)} \right) \end{align*}
    $$

    <!-- -->

    a.  Find the range of $f(x)$.
    b.  Sketch the graph of $g(x)$, indicating all asymptotes.

4.  Find the sum of the logarithms (base $10$) of all the divisors of $1~000~000$.

5.  Determine all real numbers $x$ for which

    $$
    (\log_{10} (x))^{\log_{10}(\log_{10} (x))}= 10~000
    $$

6.  If $a^2+b^2 = 7ab$, with $a, b \gt 0$, prove that

    $$
    \log \left( \frac{a+b}{3} \right) = \frac{1}{2} \Big( \log (a) +\log (b) \Big)
    $$

7.  If $x$ is a real number, solve the equation

    $$
    3^{2x}+3^x = 20
    $$

8.  Prove there is a positive integer $n$ such that $1995^{1994} \lt 1994^n \lt 1995^{1995}$.

9.  Determine all values of $k$ for which the equation

    $$
    k(2^x) + 2^{-x} = 3
    $$

    has a single root.

10. If $(\log_2(x)), (1+\log_4(x)),$ and $(\log_8 (4x))$ are consecutive terms of a geometric sequence, determine all possible values of $x$.

??? success "Answers"

    1.  $x=3$, $y=1$

    2.  $x = 2, 3$

    3.  <!-- -->

        a.  $0 \lt f(x) \lt 1$
        b.  ![g(x)=1+4/x; asymptotes x=0, y=1](../../../assets/cemc/advanced-functions-and-pre-calculus/eca14fdf-answer3c.png)

    4.  $147$

    5.  $x = 10^{100}$, $x = 10^{\frac{1}{100}}$

    6.  Proof; see solutions.

    7.  $x = \dfrac{\log(4)}{\log(3)} \approx 1.26$

    8.  Proof; see solutions.

    9.  $k \le 0$ or $k = \tfrac{9}{4}$

    10. $x = 64$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  If $\log_x(19x - 30) = 3$, then

        $$
        \begin{align*} x^3 &= 19x - 30\\ x^3 - 19x + 30 &= 0 \end{align*}
        $$

        Let $f(x) = x^3 - 19x + 30$. Note that $f(2) = 0$ and hence $x = 2$ is one root by the Factor Theorem. Factoring, we obtain

        $$
        \begin{align*} f(x) &= (x-2)(x^2+2x-15)\\ &= (x-2)(x-3)(x+5) \end{align*}
        $$

        Hence $x=2$, $x=3$, and $x=-5$. However, since $x \gt 0$ by the definition of logarithms, $x \ne -5$ and therefore, $x=2, x=3$ are the two solutions.

        Checking by substituting $x = 2$ and $x = 3$ into the original equation,

        $$
        \begin{align*} \log_{2}(19 \times 2 - 30) &= \log_{2}(8) = 3 \\ \log_{3}(19 \times 3 - 30) &= \log_{3}(27) = 3 \\ \end{align*}
        $$

        confirms the solution.

    3.  There is no solution provided for this question.

    4.  Since $1~000~000 = 10^6 = 2^65^6$, the divisors are of the form $2^a5^b$ where $a=0,1,2,3,4,5,6$ and $b = 0,1,2,3,4,5,6$.

        There are $7$ choices for $a$, and for each of these choices, there are $7$ choices for $b$. Therefore, there are $7 \times 7 = 49$ divisors.

        The divisors are:

        |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- |
        | $2^0 5^0$ | $2^0 5^1$ | $2^0 5^2$ | $2^0 5^3$ | $\ldots$ | $2^0 5^6$ |
        | $2^1 5^0$ | $2^1 5^1$ | $2^1 5^2$ | $2^1 5^3$ | $\ldots$ | $2^1 5^6$ |
        | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\ddots$ | $\vdots$ |
        | $2^6 5^0$ | $2^6 5^1$ | $2^6 5^2$ | $2^6 5^3$ | $\ldots$ | $2^6 5^6$ |

        Note that the product of the terms in each row are of the form

        $2^{7k} 5^{(0 + 1 + 2 + 3 + 4 + 5 +6)} = 2^{7k}5^{21}$ for $k = 0, 1, 2, 3, 4, 5, 6$

        since $2^k$ appears $7$ times in the row. The product of all of the row products is then

        $$
        2^{7(0 + 1 + 2 + 3 + 4 + 5 + 6)}5^{7 \times 21} = 2^{7 \times 21} 5^{7 \times 21}
        $$

        If the divisors are $d_1, d_2, d_3, \ldots, d_{49}$, then the sum of the their logarithms (base $10$) is the logarithm of the sum of the products of all of the terms in the table above.

        $$
        \begin{align*} \log(d_1)+\log(d_2)+\log(d_3)+\ldots+\log(d_{49}) &=\log(d_1d_2d_3\ldots d_{49})\\ &=\log(2^05^0\times 2^05^1 \times 2^05^2 \times \ldots \times 2^65^5 \times 2^65^6)\\ &= \log\left((2^0)^75^{(0+1+2+\ldots+6)}(2^1)^75^{21}(2^2)^75^{21}\ldots(2^6)^75^{21}\right)\\ &=\log\left((2^{21})^7(5^{21})^7\right)\\ &=\log(10^{147})\\ &=147 \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  Since $(a + b)^2 = a^2 + 2ab + b^2$ and we are given that $a^2 + b^2 = 7ab$, then

        $$
        \begin{align*} (a + b)^2 - 2ab &= 7ab \\ (a + b)^2 &= 9ab \end{align*}
        $$

        Taking logarithms of both sides gives

        $$
        \begin{align*} 2 \log(a+b) &= \log(9) + \log(a) + \log(b) \\ 2 \log(a+b) - \log(3^2) &= \log(a) + \log(b)\\ 2 \log(a+b)-2\log(3) &= \log(a) + \log(b) \\ 2\log\left(\frac{a+b}{3}\right) &= \log(a) + \log(b) \\ \log\left( \frac{a+b}{3} \right) &= \frac{1}{2}(\log(a) + \log(b)) \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  Since the logarithm function is an increasing function, then the statement

        $$
        1995^{1994} \lt 1994^n \lt 1995^{1995}
        $$

        is satisfied if and only if

        $$
        \log (1995^{1994}) \lt \log (1994^n) \lt \log (1995^{1995})
        $$

        or equivalently, if and only if

        $$
        1994 \log (1995) \lt n \log (1994) \lt 1995 \log (1995)
        $$

        or equivalently, if and only if

        $$
        1994\frac{\log (1995)}{\log (1994)} \lt n \lt 1995\frac{\log (1995)}{\log (1994)}
        $$

        since $\log (1994) \gt 0$. If the difference between the two end points is greater than $1$, there must be (at least) one integer between them.

        The difference between the two end points is

        $$
        1995\frac{\log (1995)}{\log (1994)}-1994\frac{\log (1995)}{\log (1994)} = \frac{\log (1995)}{\log (1994)}
        $$

        Again, since the logarithm function is an increasing function,

        $$
        \frac{\log (1995)}{\log (1994)} \gt 1
        $$

        and hence the difference between the end points is greater than one.

        Therefore, there must be at least one integer, $n$, that satisfies the relation.

        Note: Once we have that

        $$
        1994 \frac{\log(1995)}{\log(1994)} \lt n \lt 1995 \frac{\log(1995)}{\log(1994)}
        $$

        we could evaluate the expressions on either end of the inequality using a calculator (any base will do for the logarithms) to find that the endpoints are $(1994.13158, 1995.13165)$, and thus an integer, $n = 1995$, that lies between these two end points.

    9.  There is no solution provided for this question.

    10. First, convert each of the logarithms to base $2$.

        If $w = \log_{4}(x)$, then $x = 4^w$ and $\log_{2}(x) = \log_{2}(4^w) = w \log_{2}(4) = 2w$. So $w = \log_{4}(x) = \dfrac{\log_{2}(x)}{2}$.

        Similarly, if $z = \log_{8}(4x)$, then $4x = 8^z$ and $\log_{2}(4x) = z \log_{2}(8) = 3z$. So $z = \log_{8}(4x) = \dfrac{\log_{2}(4x)}{3}$.

        Thus,

        $$
        \begin{align*} 1 + \log_4(x) &= 1+ \frac{1}{2}\log_2(x)\\ \log_8 (4x)&=\frac{1}{3}\log_2 (4x)\\ &=\frac{1}{3}\Big(\log_2 (4) + \log_2 (x)\Big)\\ &=\frac{1}{3}\Big(2+ \log_2(x)\Big) \end{align*}
        $$

        Let $y= \log_2 (x)$. Then, the three terms in geometric sequence are $y, 1 + \frac{y}{2}$, and $\frac{2}{3} + \frac{y}{3}$.

        For a geometric sequence, the ratios of consecutive terms are equal. So

        $$
        \begin{align*} \frac{y}{1+\frac{y}{2}}&=\frac{1+\frac{y}{2}}{\frac{2}{3}+\frac{y}{3}},~~~ y \ne -2\\ y \left( \frac{2}{3}+\frac{y}{3} \right) &= \left( 1+\frac{y}{2} \right)^2\\ \frac{2y+y^2}{3}&=\frac{4+4y+y^2}{4}\\ 8y+4y^2&=12+12y+3y^2\\ y^2-8y-12&=0\\ (y-6)(y+2)&=0 \end{align*}
        $$

        So the solutions are $y = \log_2(x) = 6$, and thus $x=2^6 = 64$, or $y=\log_2(x) = -2$. However, as noted above, $y \neq -2$, otherwise the ratio of successive terms is not defined. Hence, $x=64$ is one solution.

        When $x=64$, the three terms are $6,4$, and $\frac{8}{3}$, and the common ratio is $\frac{2}{3}$.

        Note: If $y = \log_{2}(x) = -2$, then $x = \frac{1}{4}$ and the sequence becomes $\{ \frac{1}{4}, 0, 0 \}$. A geometric sequence is sometimes defined as a sequence where each term in the sequence after the first term is found by multiplying the previous term by a constant. Under that definition, the sequence $\{ \frac{1}{4}, 0, 0 \}$ would qualify. An alternate definition says that each term in the sequence after the first term is found by multiplying the previous term by a *non-zero* constant, and hence, the ratio of consecutive terms is defined and is constant. Under that definition, the sequence $\{ \frac{1}{4}, 0, 0 \}$ would not qualify.
