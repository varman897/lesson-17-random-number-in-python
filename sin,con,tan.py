import math
import random

angle_degrees = random.uniform(0, 360)
angle_radians = math.radians(angle_degrees)

sine_value = math.sin(angle_radians)
cosine_value = math.cos(angle_radians)
tangent_value = math.tan(angle_radians)

print(f"Random Angle: {angle_degrees:.2f}°")
print(f"Sine:         {sine_value:.4f}")
print(f"Cosine:       {cosine_value:.4f}")
print(f"Tangent:      {tangent_value:.4f}")
