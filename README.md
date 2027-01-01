# Double_Pendulum_Sim


## Introduction:
The double pendulum is a mechanical system that is typically people's introduction to chaotic behavior. It attaches another mass to the simple pendulum that acts as an additional pivot point, introducing another degree of freedom. This project simulates and animates the expected behavior of the double pendulum, allowing the user to tweak initial conditions and the two masses of the system. The simulation is verified by tracking the evolution of the energy over time in tandem with performing Fourier transforms to measure the frequencies of oscillations at small amplitudes.

## Equations of Motion:

The following is a derivation of the equations of motions for the double pendulum using the Lagrangian formalism. Below is a diagram of the system.

<img src="double_pendulum_diag.jpeg" alt="Double Pendulum Diagram" width="300">

The angles of both pendulums are measured off the vertical. 

$$
L = \frac{1}{2}l^2[(m_1+m_2)\dot{\phi_1}^2+m_2\dot{\phi_2}^2+2m_2\dot{\phi_1}\dot{\phi_2}\cos(\phi_1-\phi_2)] + (m_1+m_2)gl\cos\phi_1 + m_2gl\cos\phi_2
$$
