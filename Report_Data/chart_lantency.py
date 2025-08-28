# Dữ liệu giả định cho YOLOv8, YOLOv9, YOLOv10
data = {
    "YOLOv8": {
        "n": (1.8, 39.1),
        "s": (3.0, 46.8),
        "m": (5.6, 50.2),
        "l": (9.1, 52.6),
        "x": (14.3, 53.5),
    },
    "YOLOv9": {
        "n": (1.6, 40.2),
        "s": (2.9, 47.5),
        "m": (5.1, 50.7),
        "l": (8.9, 52.9),
        "x": (13.8, 54.1),
    },
    "YOLOv10": {
        "n": (1.7, 40.5),
        "s": (3.1, 48.2),
        "m": (5.5, 51.3),
        "l": (9.0, 53.0),
        "x": (14.1, 54.0),
    }
}

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.title("Số liệu hiệu suất", fontsize=16)
plt.xlabel("Intel(R) Core(TM) i7-6820HQ CPU @ 2.70GHz")
plt.ylabel("mAP 50-95")

# Vẽ từng mô hình
for model_name, versions in data.items():
    latencies = []
    maps = []
    for scale, (latency, map_value) in versions.items():
        latencies.append(latency)
        maps.append(map_value)
        plt.scatter(latency, map_value, label=f"{model_name}{scale}", s=70)
    
    # Vẽ đường nối giữa các scale của 1 mô hình
    plt.plot(latencies, maps, label=model_name, alpha=0.5)

plt.grid(True)
plt.legend()
plt.show()