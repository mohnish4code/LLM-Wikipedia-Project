import wikipedia
from gtts import gTTS
from reportlab.pdfgen import canvas

def startsearch():
    try:
        query = input("Enter the keyword : ")
        result = wikipedia.search(query)
        print("\n Select the options from here")
        count = 1
        for x in result:
            print(f"{count}--{x}")
            count += 1
        inp = int(input("Enter the input you want to brief : "))
        summary = wikipedia.summary(result[inp-1])
        print(summary)
        fmt = input("Enter the format you want (audio/pdf) : ")
        if fmt == "audio":
            fla = input("Enter the filename : ")
            gTTS(text=summary).save(fla)
            print("Your audio file is saved")
        elif fmt == "pdf":
            flp = input("Enter the filename (with .pdf) : ")
            c = canvas.Canvas(flp)
            text = c.beginText(100, 800)
            text.setFont("Helvetica", 10)
            words = summary.split()
            line = ""
            for word in words:
                if len(line + word) < 90:
                    line += word + " "
                else:
                    text.textLine(line)
                    line = word + " "

            text.textLine(line)
            c.drawText(text)
            c.save()

            print("Your pdf is saved")
        else:
            print("No other format is supported here")        
        menu()
    except ValueError:
        print("Enter the valid input.")
        startsearch()
    except Exception as e:
        print("Exception is",e)
        startsearch()
    
def menu():
    try:
        print("===Enter the choice===")
        print("1. StartSearch")
        print("2. Exit")
        opt = int(input("Enter the choice : "))
        if opt==1:
            startsearch()
        else:
            print("Program Ended")
    except ValueError:
        print("Enter the valid number")
        menu()
    except Exception as e:
        print("Exception is",e)


        
menu()
