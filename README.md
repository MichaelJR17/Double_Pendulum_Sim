# Double_Pendulum_Sim


## Introduction:
The double pendulum is a mechanical system that is typically people's introduction to chaotic behavior. It attaches another mass to the simple pendulum that acts as an additional pivot point, introducing another degree of freedom. This project simulates and animates the expected behavior of the double pendulum, allowing the user to tweak initial conditions and the two masses of the system. The simulation is verified by tracking the evolution of the energy over time in tandem with performing Fourier transforms to measure the frequencies of oscillations at small amplitudes.

## Equations of Motion:

The following is a derivation of the equations of motions for the double pendulum using the Lagrangian formalism. Below is a diagram of the system.

<img src="double_pendulum_diag.jpeg" alt="Double Pendulum Diagram" width="300">

The Lagrangian is derived from the generalized coordinates $\phi_1$ and $\phi_2$, the angles of the first and second pendulums measured off the vertical. Setting the origin to be the pivot point of the first pendulum, the cartesian coordinates are given by the following.

$$
x_1 = l\sin\phi_1,\quad y_1 = -l\cos\phi_1 
$$

$$
x_2 = l(\sin\phi_1 + \sin\phi_2),\quad y_2 = -l(\cos\phi_1 + \cos\phi_2)
$$

Where $x_1$, $y_1$, $x_2$, $y_2$ are the horizontal and vertical coordinates of the first and second pendulums respectively. Taking time derivatives, the cartesian velocities are then given by,


$$
\dot x_1 = l\dot\phi_1\cos\phi_1,\quad \dot y_1 = l\dot\phi_1\sin\phi_1 
$$

$$
\dot x_2 = l\dot\phi_1\cos\phi_1 + l\dot\phi_2\cos\phi_2,\quad \dot y_2 = l\dot\phi_1\sin\phi_1 + l\dot\phi_2\sin\phi_2
$$


Where $\dot\phi_1$ and $\dot\phi_2$ are the angular speeds. These expressions 


$$
L = \frac{1}{2}l^2[(m_1+m_2)\dot{\phi_1}^2+m_2\dot{\phi_2}^2+2m_2\dot{\phi_1}\dot{\phi_2}\cos(\phi_1-\phi_2)] + (m_1+m_2)gl\cos\phi_1 + m_2gl\cos\phi_2
$$
