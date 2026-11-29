#import the pypdf library which is used to read and write the pdf files
from pypdf import PdfReader, PdfWriter

#A function to lock the pdf by asking its path and the password to set on it
def lock_pdf(pdf_path, password):
    reader = PdfReader(pdf_path)
    writer = PdfWriter()
    writer.append(reader)
    writer.encrypt(password) #encrypt the pdf with the given password
    with open(pdf_path, "wb") as pdf:
        writer.write(pdf)
    print(f"PDF '{pdf_path}' has been locked successfully.")

#A function to unlock the pdf by asking its path and the password to unlock it
def unlock_pdf(pdf_path, password):
    reader = PdfReader(pdf_path)
    if reader.is_encrypted: #check if the pdf is encrypted
        reader.decrypt(password) #decrypt the pdf with the given password
        writer = PdfWriter()
        writer.append(reader)
        with open(pdf_path, "wb") as pdf:
            writer.write(pdf)
        print(f"PDF '{pdf_path}' has been unlocked successfully.")
    else:
        print("PDF is not encrypted")

def main():
    count = int(input("How many PDFs to Lock or Unlock?\n"))
    for _ in range(count):
        pdf_path = input("Enter the path to the PDF: ")
        password = input("Enter the password: ")
        lock_unlock = input("Choose an option:\n1. Lock(L)\n2. Unlock(U)\n")
        if lock_unlock == "1" or lock_unlock.upper() == "L":
            lock_pdf(pdf_path, password)
        elif lock_unlock == "2" or lock_unlock.upper() == "U":
            unlock_pdf(pdf_path, password)
        else:
            print("Invalid input")

if __name__ == "__main__":
    main()
