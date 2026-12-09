import tkinter
import tkinter.messagebox


class MPGCalculatorGUI:
    def __init__(self):
        
        self.main_window = tkinter.Tk()
        self.main_window.title("Miles Per Gallon Calculator")

        
        self.gallons_frame = tkinter.Frame(self.main_window)
        self.miles_frame = tkinter.Frame(self.main_window)
        self.button_frame = tkinter.Frame(self.main_window)

        
        self.gallons_label = tkinter.Label(
            self.gallons_frame,
            text="Enter the number of gallons of gas the car's tank holds:"
        )
        self.gallons_entry = tkinter.Entry(self.gallons_frame, width=10)

        
        self.gallons_label.pack(side="left")
        self.gallons_entry.pack(side="left")

        
        self.miles_label = tkinter.Label(
            self.miles_frame,
            text="Enter the number of miles the car can travel on a full tank:"
        )
        self.miles_entry = tkinter.Entry(self.miles_frame, width=10)

        
        self.miles_label.pack(side="left")
        self.miles_entry.pack(side="left")

        
        self.calc_button = tkinter.Button(
            self.button_frame,
            text="Calculate MPG",
            command=self.calculate_mpg
        )
        self.quit_button = tkinter.Button(
            self.button_frame,
            text="Quit",
            command=self.main_window.destroy
        )

       
        self.calc_button.pack(side="left")
        self.quit_button.pack(side="left")


        self.gallons_frame.pack(padx=10, pady=5)
        self.miles_frame.pack(padx=10, pady=5)
        self.button_frame.pack(padx=10, pady=10)

        
        tkinter.mainloop()

    def calculate_mpg(self):

        gallons = float(self.gallons_entry.get())
        miles = float(self.miles_entry.get())

      
        mpg = miles / gallons

    
        tkinter.messagebox.showinfo(
            "Miles Per Gallon",
            f"The car's gas mileage is {mpg} miles per gallon."
        )


if __name__ == "__main__":
    mpg_gui = MPGCalculatorGUI()

