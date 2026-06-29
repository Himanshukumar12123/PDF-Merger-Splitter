from pypdf import PdfMerger, PdfReader, PdfWriter
import os


def merge_pdfs():
    pdf1 = input("Enter first PDF path: ")
    pdf2 = input("Enter second PDF path: ")

    merger = PdfMerger()

    try:
        merger.append(pdf1)
        merger.append(pdf2)

        output_file = "output/merged.pdf"

        merger.write(output_file)
        merger.close()

        print("\n✅ PDFs merged successfully!")
        print(f"Saved as: {output_file}")

    except FileNotFoundError:
        print("\n❌ One or both PDF files were not found.")

    except Exception as e:
        print(f"\n❌ Error: {e}")


def split_pdf():
    pdf_path = input("Enter PDF path: ")

    try:
        reader = PdfReader(pdf_path)

        os.makedirs("output", exist_ok=True)

        for page_number in range(len(reader.pages)):

            writer = PdfWriter()

            writer.add_page(reader.pages[page_number])

            output_file = f"output/page_{page_number + 1}.pdf"

            with open(output_file, "wb") as file:
                writer.write(file)

        print("\n✅ PDF split successfully!")

    except FileNotFoundError:
        print("\n❌ PDF not found.")

    except Exception as e:
        print(f"\n❌ Error: {e}")


while True:

    print("\n" + "=" * 40)
    print("      PDF MERGER & SPLITTER")
    print("=" * 40)

    print("1. Merge PDFs")
    print("2. Split PDF")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        merge_pdfs()

    elif choice == "2":
        split_pdf()

    elif choice == "3":
        print("\n👋 Thank you for using PDF Merger & Splitter!")
        break

    else:
        print("\n❌ Invalid choice. Please try again.")