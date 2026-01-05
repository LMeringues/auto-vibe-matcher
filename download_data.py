import os
import zipfile

DATASET_NAME = "jutrera/stanford-car-dataset-by-classes-folder"
RAW_DATA_PATH = os.path.join("data", "raw")

def download_and_extract():
    if not os.path.exists(RAW_DATA_PATH):
        os.makedirs(RAW_DATA_PATH)
    
    print(f"Downloading {DATASET_NAME}...")
    
    exit_code = os.system(f"kaggle datasets download -d {DATASET_NAME} -p {RAW_DATA_PATH}")
    
    if exit_code != 0:
        print("Error! Check the file kaggle.json")
        return

    print("Unpacking...")
    for file in os.listdir(RAW_DATA_PATH):
        if file.endswith(".zip"):
            file_path = os.path.join(RAW_DATA_PATH, file)
            with zipfile.ZipFile(file_path, 'r') as zip_ref:
                zip_ref.extractall(RAW_DATA_PATH)
            os.remove(file_path)
            
    print(f"Ready! Data is in {RAW_DATA_PATH}")

if __name__ == "__main__":
    download_and_extract()