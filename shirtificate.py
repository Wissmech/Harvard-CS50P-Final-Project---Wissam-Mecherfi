
from fpdf import FPDF


def main():
    
    name = input("Name: ")

    pdf = FPDF(orientation="P", format = "A4")
    pdf.add_page()
    pdf.set_font("Helvetica", 'B' ,50)
    pdf.cell(0,25,"CS50 Shirtificate",border = 0,align='C')
    pdf.image("shirtificate.png",x=0,y=40)
    pdf.set_font("Helvetica",'B',25)
    pdf.set_text_color(255,255,255)
    pdf.set_y(100)
    pdf.cell(0,15,name,border = 0,align='C')
    pdf.output("shirtificate.pdf")

if __name__ == "__main__" :
    main()




