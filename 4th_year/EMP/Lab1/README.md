# FAMCS Equations of Mathematical Physics Lab 1

## English Version

**Topic** — A Cauchy problem with data prescribed on a hyperbola.

### Assignment

Solve the Cauchy problem

$$
u_{xy}=x+y,\qquad u(x,1/x)=0,\qquad u_y(x,1/x)=1,\qquad x\ne 0.
$$

Verify the solution by substitution into the equation and both initial conditions. Plot the surface $z=u(x,y)$.

### Solution

Integrating the mixed derivative gives

$$
u(x,y)=\frac{x^2y}{2}+\frac{xy^2}{2}+F(y)+G(x).
$$

The derivative condition gives $x^2/2+1+F'(1/x)=1$. Set $t=1/x$ to obtain $F'(t)=-1/(2t^2)$ and $F(t)=1/(2t)+a$. The value condition then gives $G(x)=-x-1/(2x)-a$. Substitution cancels $a$ and yields

$$
u(x,y)=\frac{x^2y}{2}+\frac{xy^2}{2}+\frac{1}{2y}-\frac{1}{2x}-x.
$$

The formula is defined for $xy\ne0$. The two branches of the initial curve lie in the first and third quadrants.

### Verification and surface

Differentiating gives $u_y=x^2/2+xy-1/(2y^2)$ and $u_{xy}=x+y$. At $y=1/x$, the value is $u(x,1/x)=0$ and the derivative is $u_y(x,1/x)=1$.

Open the [Mathematica notebook](EMP_lab1.nb) and evaluate its input cells in order in a fresh kernel. It contains the symbolic derivation, the substitution check, and the `Plot3D` output. The saved surface uses $x,y\in[-50,50]$ with the displayed height clipped to $[-50,50]$.

![Saved surface plot for the Cauchy problem](surface.png)

---

## Русская версия

**Тема** — Задача Коши с данными на гиперболе.

### Задание

Решить задачу Коши

$$
u_{xy}=x+y,\qquad u(x,1/x)=0,\qquad u_y(x,1/x)=1,\qquad x\ne 0.
$$

Проверить решение подстановкой в уравнение и оба начальных условия. Построить поверхность $z=u(x,y)$.

### Решение

Интегрирование смешанной производной даёт

$$
u(x,y)=\frac{x^2y}{2}+\frac{xy^2}{2}+F(y)+G(x).
$$

Из условия для производной следует $x^2/2+1+F'(1/x)=1$. Замена $t=1/x$ даёт $F'(t)=-1/(2t^2)$ и $F(t)=1/(2t)+a$. Из условия на значение получаем $G(x)=-x-1/(2x)-a$. При подстановке константа $a$ сокращается, и получается

$$
u(x,y)=\frac{x^2y}{2}+\frac{xy^2}{2}+\frac{1}{2y}-\frac{1}{2x}-x.
$$

Формула определена при $xy\ne0$. Две ветви начальной кривой лежат в первом и третьем квадрантах.

### Проверка и график

Дифференцирование даёт $u_y=x^2/2+xy-1/(2y^2)$ и $u_{xy}=x+y$. При $y=1/x$ выполняются $u(x,1/x)=0$ и $u_y(x,1/x)=1$.

Открыть [ноутбук Mathematica](EMP_lab1.nb) и выполнить входные ячейки по порядку в новом ядре. В ноутбуке сохранены символьный вывод, проверка подстановкой и результат `Plot3D`. На исходном графике $x,y\in[-50,50]$, видимый диапазон по высоте ограничен интервалом $[-50,50]$.

![Сохранённый график поверхности решения задачи Коши](surface.png)
