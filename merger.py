import os
import pandas as pd

folder_path = "psychology_dataset"
all_data = []

print("Files merge karna shuru kar raha hoon...")

# Har text file ko read karna
for file_name in os.listdir(folder_path):
    if file_name.endswith(".txt"):
        # File name se topic ka naam nikalna aur underscores hatana
        topic_name = file_name.replace(".txt", "").replace("_", " ")

        file_path = os.path.join(folder_path, file_name)
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

            all_data.append({"Topic_Name": topic_name.title(), "Content": text})

# DataFrame bana kar CSV mein save karna
df = pd.DataFrame(all_data)
master_file_name = "human_psychology_master_dataset.csv"
df.to_csv(master_file_name, index=False, encoding="utf-8")

print(
    f"Step 2 Complete! Master file '{master_file_name}' successfully ready ho gayi hai. Total entries: {len(df)}"
)
