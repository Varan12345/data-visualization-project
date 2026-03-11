import numpy as np
import matplotlib.pyplot as plt

data = {
  'days': np.arange(1, 13),
  'Temperature': [30, 50, 35, 40,22, 34, 55, 60, 15, 70, 25, 80]
}
plt.figure(figsize=(10, 5))
plt.plot(data['days'], data['Temperature'], marker='o', color='orange')
plt.xlabel('Days')  
plt.ylabel('Temperature (°C)')
plt.title('Temperature over 12 Days')
plt.grid()
plt.show()