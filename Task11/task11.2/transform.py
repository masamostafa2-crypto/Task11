import math
import numpy as np
points =np.array([
          [2.0, 0.0, -0.2],
          [3.5, 1.0, -0.3],
          [1.5, -0.8, -0.1]
          ])

theta = math.radians(-15)  
#rotataion first 
Ry = np.array([
    [ math.cos(theta), 0, math.sin(theta)],
    [               0, 1,               0],
    [-math.sin(theta), 0, math.cos(theta)]
])
point_rotated = np.dot(Ry,points.T).T
#translation 
tx = 0.5
ty = 0.0
tz = 0.2
i = 1
point_translated = point_rotated + np.array([tx, ty, tz])
point_translated = np.round(point_translated, 2)
for point in(point_translated):
    print(f"obstacle {i} :{point}") 
    i+= 1  
