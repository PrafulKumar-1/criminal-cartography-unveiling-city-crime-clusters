import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from scipy.stats import gaussian_kde

# Generate synthetic crime data
np.random.seed(42)
num_crimes = 300

# Create crime coordinates with some clustering
cluster1_x = np.random.normal(10, 2, 100)
cluster1_y = np.random.normal(10, 2, 100)
cluster2_x = np.random.normal(25, 3, 75)
cluster2_y = np.random.normal(20, 3, 75)
cluster3_x = np.random.normal(5, 1, 50)
cluster3_y = np.random.normal(2, 1, 50)
random_x = np.random.uniform(0, 30, 75)
random_y = np.random.uniform(0, 30, 75)

crime_data = pd.DataFrame({
    'latitude': np.concatenate([cluster1_x, cluster2_x, cluster3_x, random_x]),
    'longitude': np.concatenate([cluster1_y, cluster2_y, cluster3_y, random_y])
})

# Standardize the data
scaler = StandardScaler()
scaled_features = scaler.fit_transform(crime_data)

# Apply DBSCAN clustering
dbscan = DBSCAN(eps=0.5, min_samples=5)  # Adjust eps and min_samples as needed
clusters = dbscan.fit_predict(scaled_features)

# Add cluster labels to the DataFrame
crime_data['cluster'] = clusters

# Visualize the clusters
plt.figure(figsize=(10, 8))
sns.scatterplot(x='longitude', y='latitude', hue='cluster', data=crime_data, palette='viridis')
plt.title('Crime Hotspot Clusters')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()

# Analyze cluster sizes
cluster_sizes = crime_data['cluster'].value_counts()
print("Cluster Sizes:\n", cluster_sizes)

# Identify noise points (cluster -1)
noise = crime_data[crime_data['cluster'] == -1]
print("\nNumber of Noise Points:", len(noise))

# Density Estimation for Hotspot Visualization
x = crime_data['longitude']
y = crime_data['latitude']

# Calculate the point density
xy = np.vstack([x,y])
z = gaussian_kde(xy)(xy)

# Sort points by density, so that the densest points are plotted last
idx = z.argsort()
x, y, z = x[idx], y[idx], z[idx]

plt.figure(figsize=(10, 8))
plt.scatter(x, y, c=z, s=50, cmap='RdYlGn')
plt.colorbar(label='Density')
plt.title('Crime Density Heatmap')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.show()