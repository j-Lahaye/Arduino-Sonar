import serial
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

fig = plt.figure()
axis = fig.add_subplot(111, polar=True)
ser = serial.Serial('COM4', 9600, timeout=1)
angles = []
distances = []
points, = axis.plot([], [], 'ro', markersize=3)
axis.set_theta_zero_location('N')
axis.set_theta_direction(-1)
axis.set_thetamin(0)
axis.set_thetamax(120)
axis.set_rmax(12)
axis.set_theta_offset(-60)

def update(frame): 
    global angles, distances
    line = ser.readline().decode('utf-8').strip()
    if not line:
        return points,
    
    try:
        angleString, distanceString = line.split(',')
        angle = float(angleString)
        distance = float(distanceString)
        angleRad = np.deg2rad(angle)

        angles.append(angleRad)
        distances.append(distance)

        if len(angles) > 30:
            angles = angles[-30:]
            distances = distances[-30:]

        points.set_data(angles, distances)


    except ValueError:
        pass
    
    return points,

ani = FuncAnimation(fig, update, interval=12.5, blit=True)

try:
    plt.show()
finally:
    ser.close()