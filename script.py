import json
import glob
import numpy as np
import matplotlib.pyplot as plt
import os

json_files = sorted(glob.glob("vmaf_*.json"))

bitrates = []
vmafs = []    

bitrate_map = {
    "144p": 0.13,
    "240p": 0.3,
    "360p": 0.65,
    "480p": 1.0,
    "720p": 1.93,
    "1080p": 4.8
}

for jf in json_files:
    with open(jf, 'r') as f:
        data = json.load(f)
    vmaf_scores = [frame["metrics"]["vmaf"] for frame in data["frames"] if "vmaf" in frame["metrics"]]
    mean_vmaf = np.mean(vmaf_scores)
    vmafs.append(mean_vmaf)

    name = os.path.basename(jf)
    for res in bitrate_map:
        if res in name:
            bitrates.append(bitrate_map[res])
            break

data_sorted = sorted(zip(bitrates, vmafs))
bitrates_sorted, vmafs_sorted = zip(*data_sorted)

print(bitrates_sorted)
print(vmafs_sorted)

plt.figure(figsize=(8,5))
plt.plot(bitrates_sorted, vmafs_sorted, marker='o')
plt.xlabel("Bitrate (Mbps)")
plt.ylabel("Average VMAF")
plt.title("Rate-Distortion Curve (H.264)")
plt.grid()
plt.show()
