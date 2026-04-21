import os
import numpy as np

# Define the root data folder
DATA_PATH = os.path.join('MP_Data')

# List the FSL signs you want to record (aligned with your study's scope)
# Based on your thesis, you may start with common signs used in institutions [cite: 95, 192]
actions = np.array(['Hello', 'Thank_You', 'Help', 'Teacher', 'Doctor'])

# Number of "video samples" per sign [as per standard CNN-LSTM training]
no_sequences = 30

# Create the folders
for action in actions:
    for sequence in range(no_sequences):
        dir_path = os.path.join(DATA_PATH, action, str(sequence))
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)
            print(f"Created: {dir_path}")

print("\n--- Folder Structure Ready for FSL Dataset Collection ---")