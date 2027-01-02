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

Where $x_1$, $y_1$, $x_2$, $y_2$ are the horizontal and vertical coordinates of the first and second pendulums respectively and $l$ is the length of both rods. Taking time derivatives, the cartesian velocities are then given by,


$$
\dot x_1 = l\dot\phi_1\cos\phi_1,\quad \dot y_1 = l\dot\phi_1\sin\phi_1 
$$

$$
\dot x_2 = l\dot\phi_1\cos\phi_1 + l\dot\phi_2\cos\phi_2,\quad \dot y_2 = l\dot\phi_1\sin\phi_1 + l\dot\phi_2\sin\phi_2
$$


Where $\dot\phi_1$ and $\dot\phi_2$ are the angular speeds. The kinetic energies of both pendulums can now be obtained, with the sum of the two being the total kinetic energy.

$$
T_1 = \frac{1}{2}m_1(\dot x_1^2 + \dot y_1^2) = \frac{1}{2}m_1l^2\dot\phi_1^2,\quad T_2 = \frac{1}{2}m_2(\dot x_2^2 + \dot y_2^2) = \frac{1}{2}m_2l^2(\dot\phi_1^2 + \dot\phi_2^2 + 2\dot\phi_1\dot\phi_2\cos(\phi_1-\phi_2))
$$

$m_1$ and $m_2$ are the two masses. The gravitational potential energy of the system is given by

$$
U = m_1gy_1 + m_2gy_2 = -(m_1+m_2)gl\cos\phi_1-m_2gl\cos\phi_2
$$

where $g$ is the gravitational acceleration. Using both expressions of the kinetic and potential energies, the Lagrangian can now be written as

$$
L = T - U = \frac{1}{2}l^2[(m_1+m_2)\dot{\phi_1}^2+m_2\dot{\phi_2}^2+2m_2\dot{\phi_1}\dot{\phi_2}\cos(\phi_1-\phi_2)] + (m_1+m_2)gl\cos\phi_1 + m_2gl\cos\phi_2
$$

To obtain the equations of motion for both $\phi_1$ and $\phi_2$, the Euler-Lagrange equations can be used. 

$$
\frac{\partial L}{\partial \phi} = \frac{d}{dt}\left(\frac{\partial L}{\partial \dot\phi}\right)
$$

Taking the partial derivatives of the Lagrangian with respect to the generalized coordinates and velocities

$$
\frac{\partial L}{\partial \phi_1} = -m_2l^2\dot\phi_1\dot\phi_2\sin(\phi_1-\phi_2) -(m_1+m_2)gl\sin\phi_1,\quad \frac{\partial L}{\partial \dot\phi_1} = l^2((m_1+m_2)\dot\phi_1+m_2\dot\phi_2\cos(\phi_1-\phi_2))
$$

$$
\frac{\partial L}{\partial \phi_2} = m_2l^2\dot\phi_1\dot\phi_2sin(\phi_1-\phi_2) - m_2gl\sin\phi_2,\quad \frac{\partial L}{\partial \dot\phi_2} = m_2l^2(\dot\phi_2 + \dot\phi_1\cos(\phi_1-\phi_2))
$$

Then, taking the time derivative of the partial with respect to the generalized velocities, 

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot\phi_1}\right) = (m_1+m_2)l^2\ddot\phi_1+m_2l^2(\ddot\phi_2\cos(\phi_1-\phi_2))-\ddot\phi_2(\dot\phi_1-\dot\phi_2)\sin(\phi_1-\phi_2))
$$

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot\phi_2}\right) = m_2l^2(\ddot\phi_2+\ddot\phi_1\cos(\phi_1-\phi_2)-\dot\phi_1(\dot\phi_1-\dot\phi_2)\sin(\phi_1-\phi_2)
$$

Now setting these expressions to their respective Lagrangian coordinate derivative and some algebra, the equations of motion are obtained


$$
\ddot\phi_1 + \frac{m_2\ddot\phi_2\cos(\phi_1-\phi_2)+m_2\dot\phi_2^2\sin(\phi_1-\phi_2}{m_1+m_2} = -\frac{g}{l}sin\phi_1 
$$

$$
\ddot\phi_2+\ddot\phi_1\cos(\phi_1-\phi_2)-\dot\phi_1^2\sin(\phi_1-\phi_2) = -\frac{g}{l}\sin\phi_2
$$

This is a set of coupled, second order differential equations that govern the motion of the two masses on the double pendulum. Assuming small amplitudes of oscillation and angular speeds, these can simplified drastically. A more in depth discussion on this approximation is detailed in the "Verification" section.

## Methods of Simulations

Euler's method 






