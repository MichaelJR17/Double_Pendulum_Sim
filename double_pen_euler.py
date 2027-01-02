import numpy as np
from scipy.fft import rfft, rfftfreq
from scipy.signal import find_peaks
from matplotlib import pyplot as plt
import time
from math import pi as pi
from math import sin
from math import cos
import matplotlib.animation as animation

def double_pen(x1, x2, v1, v2, m1, m2, g = 9.81, l = 1): #double pendulum differential equation. Both pendulums have length l
    Dx = x1-x2
    M = m1 + m2
    w = g/l
    s, c = sin(Dx), cos(Dx)
    s1, s2 = sin(x1), sin(x2)
    Den = m1+m2*s**2
    a1 = (-m2*s*(v1**2*c+v2**2)+w*(m2*s2*c-M*s1))/Den
    a2 = ((M*v1**2+m2*v2**2*c)*s-M*w*(s2-c*s1))/Den
    return a1, a2

def euler_step(n, dt, x1_i, v1_i, x2_i, v2_i, F): #euler's method function for coupled system. F is the set of differential equations, x_i and v_i are initial conditions.
    x1, v1, a1 = [0.0]*(n+1), [0.0]*(n+1), [0.0]*(n+1)
    x2, v2, a2 = [0.0]*(n+1), [0.0]*(n+1), [0.0]*(n+1)
    x1[0], v1[0] = x1_i, v1_i
    x2[0], v2[0] = x2_i, v2_i
    a1[0], a2[0] = F(x1=x1_i, v1=v1_i, x2=x2_i, v2=v2_i)
    t = np.linspace(0, n*dt, num = n + 1)
    i = 1
    while i <= n:
        theta1, theta2, w1, w2, alpha1, alpha2 = x1[i-1], x2[i-1], v1[i-1], v2[i-1], a1[i-1], a2[i-1]
        x1[i], v1[i] = theta1 + w1*dt,  w1 + alpha1*dt
        x2[i], v2[i] = theta2 + w2*dt,  w2 + alpha2*dt
        a1[i], a2[i] = F(x1=x1[i], v1=v1[i], x2=x2[i], v2=v2[i])
        i = i + 1
    return np.array(x1), np.array(v1), np.array(a1), np.array(x2), np.array(v2), np.array(a2), t

start_time = time.perf_counter() #Start timer

T = 100 #runtime of sim
dt = 0.00001 #time step in seconds
N = int(T/dt) #number of steps in euler
theta1_i, theta2_i = pi/8, 0 #initial angles measured off vertical
omega1_i, omega2_i = 0, 0 #initial angular speeds
l = 1 #length of pendulum
g = 9.81 #gravitational accel
m1 = 1 #mass of first pendulum
m2 = 1 #mass of second pendulum

theta1, omega1, alpha1, theta2, omega2, alpha2, t = euler_step(N, dt, theta1_i, omega1_i, theta2_i, omega2_i,
F = lambda x1, v1, x2, v2: double_pen(x1, x2, v1, v2, m1 = m1, m2 = m2, g = g, l = l)) #running euler's method

end_time = time.perf_counter() #end timer
elapsed_time = end_time - start_time
print(f"Script ran in {elapsed_time:.4f} seconds for " + str(N) + " Euler Steps")

x0, y0 = 0.0, 2*l #coordinates of pivot point of pendulum

x1, y1 = x0 + l*np.sin(theta1), y0 - l*np.cos(theta1) #setting up x and y positions of pendulums after calculating their angles from euler_step
x2, y2 = x1 + l*np.sin(theta2), y1 - l*np.cos(theta2) 

KE = 1/2*(m1+m2)*l**2*omega1**2 + 1/2*m2*l**2*omega2**2 + m2*l**2*omega1*omega2*np.cos(theta1-theta2) #kinetic energy
PE = m1*g*y1 + m2*g*y2 #potential energy
E = KE + PE #total energy
E_error = np.abs(E[0]-E)/E[0]

### fourier transform
f1 = np.abs(rfft(theta1))*dt
freq = rfftfreq(N+1,dt)
peaks, _1 = find_peaks(f1)
largest_peaks_ind = np.argsort(f1[peaks])
eigenfreqs = freq[peaks][largest_peaks_ind][-2:]
largest_freq_ind = np.argsort(eigenfreqs)
eigenfreqs = eigenfreqs[largest_freq_ind]
eigenpeaks = f1[peaks][largest_peaks_ind][-2:][largest_freq_ind]

### animation 
fps = 30 
display_dt = 1/fps 
interval = display_dt*1000
skip = max(1, int(round(display_dt/dt))) #need to match the time step with the animation frame rate, so skip is the amount of entries to skip in the data

t_anim = t[::skip]
x1_anim, y1_anim = x1[::skip], y1[::skip]
x2_anim, y2_anim = x2[::skip], y2[::skip]
KE_anim, PE_anim, E_anim, error_anim = KE[::skip], PE[::skip], E[::skip], E_error[::skip]

fig, ax = plt.subplot_mosaic([["pendulum", "fourier"],["energy", "energy error"]])
fig.suptitle("Double Pendulum Simulation Using Euler's Method with " +r"$\Delta t$ = " + str(dt))

min_x = min(np.min(x1_anim),np.min(x2_anim),x0) 
max_x = max(np.max(x1_anim),np.max(x2_anim),x0)
min_y = min(np.min(y1_anim),np.min(y2_anim),y0)
max_y = max(np.max(y1_anim),np.max(y2_anim),y0)
ax["pendulum"].set_xlim(min_x - 2*l, max_x + 2*l)
ax["pendulum"].set_ylim(min_y - l, max_y + l)
ax["pendulum"].set_title(r"$\phi_{1i} = $" + str(theta1_i*180/pi) + r"$\degree$"+ r" $\phi_{2i} = $" + str(theta2_i*180/pi) + r"$\degree$"
+ r" $ \omega_{1i} = $" + str(omega1_i) + r" $\omega_{2i} = $" + str(omega2_i)
)
ax["pendulum"].set_xlabel("x (m)")
ax["pendulum"].set_ylabel("y (m)")
ax["pendulum"].set_aspect("equal")
ax["pendulum"].grid(True)

min_energy = min(np.min(E_anim), np.min(KE_anim), np.min(PE_anim))
max_energy = max(np.max(E_anim), np.max(KE_anim), np.max(PE_anim))
E_margin = max_energy/10
ax["energy"].set_xlim(np.min(t_anim), np.max(t_anim))
ax["energy"].set_ylim(min_energy - E_margin, max_energy + E_margin)
ax["energy"].set_xlabel("t (s)")
ax["energy"].set_ylabel("Energy (J)")
ax["energy"].grid(True)

err_margin = max(error_anim)/10
min_err = min(error_anim)
max_err = max(error_anim)
ax["energy error"].set_xlim(np.min(t_anim), np.max(t_anim))
ax["energy error"].set_ylim(min_err - err_margin, max_err + err_margin)
ax["energy error"].set_xlabel("t (s)")
ax["energy error"].set_ylabel(r"$\frac{|\Delta E|}{E_0}$", fontsize = 15)
ax["energy error"].grid(True)

F_margin = np.max(f1)/10
ax["fourier"].set_xlim(0, np.max(eigenfreqs) + 1)
ax["fourier"].set_ylim(0, np.max(f1) + F_margin)
ax["fourier"].set_title("Fourier Transform of " + r"$\phi_1(t)$")
ax["fourier"].set_xlabel("Frequency (Hz)")
ax["fourier"].set_ylabel(r"$|\hat{\phi}_1(k)|$", fontsize = 12)
ax["fourier"].grid(True)

ax["pendulum"].plot([x0], [y0], "ko")
rod_1, = ax["pendulum"].plot([], [], color = "black", lw=2)
rod_2, = ax["pendulum"].plot([], [], color = "black", lw=2)
pend_1, = ax["pendulum"].plot([], [], "ro", label = r"$m_1 = $" + str(m1) + "kg")
pend_2, = ax["pendulum"].plot([], [], "bo", label = r"$m_2 = $" + str(m2) + "kg")

KEnergy, = ax["energy"].plot([], [], color="red", label="KE")
PEnergy, = ax["energy"].plot([], [], color="blue", label="PE")
Energy, = ax["energy"].plot([], [], color="purple", label="KE + PE")

energy_error, = ax["energy error"].plot([], [], color = "black")

ax["fourier"].plot(freq, f1, color="blue")
ax["fourier"].scatter(eigenfreqs[0], eigenpeaks[0], color="orange", label = r"$f_- = $" + str(round(eigenfreqs[0],5)) + " Hz")
ax["fourier"].scatter(eigenfreqs[1], eigenpeaks[1], color="red", label = r"$f_+ = $" + str(round(eigenfreqs[1],5)) + " Hz")

ax["pendulum"].legend(loc="best", fontsize = 8)

ax["energy"].legend(loc="best", fontsize = 8)

ax["fourier"].legend(loc="best", fontsize = 8)


def update(frame):
    pend_1.set_data([x1_anim[frame]], [y1_anim[frame]])
    pend_2.set_data([x2_anim[frame]], [y2_anim[frame]])
    rod_1.set_data([x0, x1_anim[frame]], [y0, y1_anim[frame]])
    rod_2.set_data([x1_anim[frame], x2_anim[frame]], [y1_anim[frame], y2_anim[frame]])
    KEnergy.set_data([t_anim[:frame+1]], [KE_anim[:frame+1]])
    PEnergy.set_data([t_anim[:frame+1]], [PE_anim[:frame+1]])
    Energy.set_data([t_anim[:frame+1]], [E_anim[:frame+1]])
    energy_error.set_data([t_anim[:frame+1]], [error_anim[:frame+1]])
    return rod_1, pend_1, rod_2, pend_2, KEnergy, PEnergy, Energy, energy_error

ani = animation.FuncAnimation(
    fig,
    update,
    frames=len(t_anim),
    interval=interval,  
    blit=True,
)

plt.show()