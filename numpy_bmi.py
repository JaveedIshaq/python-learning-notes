import numpy as np

# Height in meters (arrays jaise list hoti hain)
# Ye height list lijiye user ki
height = [1.73, 1.68, 1.71, 1.89, 1.79]

# Weight in kg
# Ye weight list lijiye
weight = [65.4, 66.2, 63.6, 88.4, 77.7]

# Ab hum isko NumPy array main convert karenge
# np_height = np.array(height)
# np_weight = np.array(weight)

# print("Height Array:", np_height)
# print("Weight Array:", np_weight)

# # Ab BMI calculate karte hain: BMI = weight / height^2
# # NumPy ka faida ye hai ke hum direct pura array divide kar sakte hain
# bmi = np_weight / np_height**2

# print("BMI Results:", bmi)

# print(type(np_height))


info = np.array([height, weight])
# print(info)
# print(type(info))

# print(info.shape)
# print(info.size)
# print(info.dtype)
# print(info[0][0])
# print(info[0, 0])
# print(info[:, 0:1])
print(info[1, :])
