import pandas as pd

# Đường dẫn tới file CSV
csv_file = r"C:\Users\Admin\Downloads\vihallu-train.csv"

# Đọc file CSV
df = pd.read_csv(csv_file)

# Xuất ra JSON (dạng list các object)
json_file = r"C:\Users\Admin\Downloads\vihallu-train.json"
df.to_json(json_file, orient="records", force_ascii=False, indent=4)

print(f"Đã chuyển thành công! File JSON được lưu tại: {json_file}")
