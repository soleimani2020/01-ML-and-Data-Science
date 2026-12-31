import shutil
from pathlib import Path

import kagglehub

# Download the dataset
path = Path(kagglehub.dataset_download("utsavk02/battery-data-set"))
print("Downloaded to:", path)

# Copy the four batteries into our data folder
for name in ["B0005", "B0006", "B0007", "B0018"]:
    source = next(path.rglob(f"{name}.mat"))
    shutil.copy(source, "data")
    print("Copied:", source.name)
