import cv2
import numpy as np
from sklearn.cluster import KMeans

def extract_colors(image_path, k=5):

    image = cv2.imread(image_path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    pixels = image.reshape(-1,3)

    kmeans = KMeans(n_clusters=k)
    kmeans.fit(pixels)

    colors = kmeans.cluster_centers_

    return colors.astype(int).tolist()