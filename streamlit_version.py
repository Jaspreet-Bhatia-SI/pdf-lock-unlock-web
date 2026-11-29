import streamlit as st
from pypdf import PdfReader, PdfWriter
import io

st.set_page_config(page_title="PDF Lock & Unlock", page_icon="🔒")

st.title("PDF Lock & Unlock Tool 🔒🔓")

tab1, tab2 = st.tabs(["Lock PDF", "Unlock PDF"])

with tab1:
    st.header("Lock a PDF")
    lock_file = st.file_uploader("Upload a PDF to lock", type="pdf", key="lock_file")
    lock_password = st.text_input("Enter password to lock", type="password", key="lock_pass")
    
    if st.button("Lock PDF"):
        if lock_file and lock_password:
            try:
                reader = PdfReader(lock_file)
                writer = PdfWriter()
                
                for page in reader.pages:
                    writer.add_page(page)
                
                writer.encrypt(lock_password)
                
                output_pdf = io.BytesIO()
                writer.write(output_pdf)
                output_pdf.seek(0)
                
                st.success("PDF locked successfully!")
                st.download_button(
                    label="Download Locked PDF",
                    data=output_pdf,
                    file_name="locked.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                st.error(f"An error occurred: {e}")
        else:
            st.warning("Please upload a file and enter a password.")

with tab2:
    st.header("Unlock a PDF")
    unlock_file = st.file_uploader("Upload a locked PDF", type="pdf", key="unlock_file")
    unlock_password = st.text_input("Enter password to unlock", type="password", key="unlock_pass")
    
    if st.button("Unlock PDF"):
        if unlock_file and unlock_password:
            try:
                reader = PdfReader(unlock_file)
                if reader.is_encrypted:
                    # Attempt to decrypt
                    result = reader.decrypt(unlock_password)
                    if result == 0:
                        st.error("Incorrect password!")
                    else:
                        writer = PdfWriter()
                        for page in reader.pages:
                            writer.add_page(page)
                            
                        output_pdf = io.BytesIO()
                        writer.write(output_pdf)
                        output_pdf.seek(0)
                        
                        st.success("PDF unlocked successfully!")
                        st.download_button(
                            label="Download Unlocked PDF",
                            data=output_pdf,
                            file_name="unlocked.pdf",
                            mime="application/pdf"
                        )
                else:
                    st.info("This PDF is not encrypted.")
            except Exception as e:
                st.error(f"Failed to unlock. Incorrect password or invalid PDF. Error: {e}")
        else:
            st.warning("Please upload a file and enter a password.")
