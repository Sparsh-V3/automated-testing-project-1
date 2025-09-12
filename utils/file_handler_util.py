import os
from time import sleep

class FileHandlerUtil:

    @staticmethod
    def get_file_path(filename):
        base_dir = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(base_dir, "resources", filename)
        return os.path.abspath(file_path)
    
    @staticmethod
    def verify_download_file_path(invoice="invoice", timeout=30):
        download_dir = r"C:\Users\Lenevo\Downloads"

        for _ in range(timeout):
            for file in os.listdir(download_dir):
                if invoice.lower() in file.lower():
                    print(f"Invoice downloaded successfully: {file}")
                    return os.path.join(download_dir, file)
            sleep(1)

        raise FileNotFoundError(f"No file containing '{invoice}' was found in {download_dir} within timeout")


