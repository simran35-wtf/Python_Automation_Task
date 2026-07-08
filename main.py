import os 
import shutil 
import logging

logging.basicConfig(
    filename = "automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"

)
logging.info("Program Started")

folderpath = input("Enter the folder path:").strip()
logging.info(f"User entered the {folderpath}")

try:
    moved_files = 0
    if not os.path.exists(folderpath):
        raise FileNotFoundError("Folder dosenot exist")
    
    print("✅ Folder found successfully.")
    logging.info("Folder found successfully.")

    
    file_types = {
    ".pdf": "PDF",
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".txt": "Text",
    ".docx": "Documents",
    ".xlsx": "Excel"
}

    files = os.listdir(folderpath)
    print("\nFiles found in the folder")

    for file in files:
        print(file)
        logging.info(f"Found files:{file}")

        name, extension = os.path.splitext(file)

        print(f"File Name:{name}")
        print(f"File extension:{extension}")

        logging.info(f"{file}-->{extension}")

        if extension in file_types:
          folder_name = file_types[extension]

          destination_folder = os.path.join(folderpath, folder_name)

          if not os.path.exists(destination_folder):
            os.mkdir(destination_folder)
            print(f"{folder_name} folder created.")
            logging.info(f"{folder_name} folder created.")
          source_path = os.path.join(folderpath, file)

          destination_path = os.path.join(destination_folder, file)

          shutil.move(source_path, destination_path)

          moved_files += 1

          print(f"{file} moved to {folder_name} folder")

          logging.info(f"{file} moved to {folder_name} folder")  

    else:
      print(f"Skipped: {file} (Unsupported file type)")
      logging.info(f"Skipped: {file}")      

    print("\n---------- SUMMARY ----------")
    print(f"Total files moved : {moved_files}")

    logging.info(f"Total files moved : {moved_files}")

    print("Automation completed successfully.")
    logging.info("Automation completed successfully.")      




except FileNotFoundError as e:
    print(f"❌ Error: {e}")
    logging.error(e)

except Exception as e:
    print(f"Unexpected error: {e}")
    logging.error(e)        
