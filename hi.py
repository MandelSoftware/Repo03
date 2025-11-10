import tkinter as tk
from tkinter import font

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        self.root.configure(bg='#2b2b2b')
        
        # Variables
        self.current_value = ""
        self.operator = ""
        self.first_number = None
        
        # Create UI
        self.create_display()
        self.create_buttons()
        
    def create_display(self):
        # Display frame
        display_frame = tk.Frame(self.root, bg='#2b2b2b')
        display_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Display entry
        display_font = font.Font(family='Arial', size=32, weight='bold')
        self.display = tk.Entry(
            display_frame,
            font=display_font,
            bg='#e8e8e8',
            fg='#000000',
            bd=0,
            justify='right',
            relief=tk.FLAT,
            insertbackground='#000000'
        )
        self.display.pack(fill=tk.BOTH, expand=True, ipady=20, padx=5, pady=5)
        self.display.insert(0, "0")
        self.display.config(state='readonly')
        
    def create_buttons(self):
        # Button frame
        button_frame = tk.Frame(self.root, bg='#2b2b2b')
        button_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Button configuration
        button_font = font.Font(family='Arial', size=18, weight='bold')
        
        # Button layout: (text, row, col, color, command)
        buttons = [
            ('C', 0, 0, '#5eb3f6', self.clear),
            ('⌫', 0, 1, '#5eb3f6', self.backspace),
            ('%', 0, 2, '#5eb3f6', lambda: self.operation('%')),
            ('÷', 0, 3, '#007aff', lambda: self.operation('/')),
            
            ('7', 1, 0, '#505050', lambda: self.append_number('7')),
            ('8', 1, 1, '#505050', lambda: self.append_number('8')),
            ('9', 1, 2, '#505050', lambda: self.append_number('9')),
            ('×', 1, 3, '#007aff', lambda: self.operation('*')),
            
            ('4', 2, 0, '#505050', lambda: self.append_number('4')),
            ('5', 2, 1, '#505050', lambda: self.append_number('5')),
            ('6', 2, 2, '#505050', lambda: self.append_number('6')),
            ('-', 2, 3, '#007aff', lambda: self.operation('-')),
            
            ('1', 3, 0, '#505050', lambda: self.append_number('1')),
            ('2', 3, 1, '#505050', lambda: self.append_number('2')),
            ('3', 3, 2, '#505050', lambda: self.append_number('3')),
            ('+', 3, 3, '#007aff', lambda: self.operation('+')),
            
            ('±', 4, 0, '#505050', self.toggle_sign),
            ('0', 4, 1, '#505050', lambda: self.append_number('0')),
            ('.', 4, 2, '#505050', self.append_decimal),
            ('=', 4, 3, '#007aff', self.calculate),
        ]
        
        # Create buttons
        for (text, row, col, color, command) in buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                font=button_font,
                bg=color,
                fg='#ffffff',
                activebackground=color,
                activeforeground='#ffffff',
                bd=0,
                relief=tk.FLAT,
                command=command,
                cursor='hand2'
            )
            btn.grid(row=row, column=col, sticky='nsew', padx=3, pady=3)
            
            # Hover effects
            btn.bind('<Enter>', lambda e, b=btn, c=color: b.config(bg=self.lighten_color(c)))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.config(bg=c))
        
        # Configure grid weights for responsive buttons
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)
    
    def lighten_color(self, color):
        """Lighten a hex color for hover effect"""
        if color == '#505050':
            return '#606060'
        elif color == '#007aff':
            return '#1a8bff'
        elif color == '#5eb3f6':
            return '#7dc4f7'
        return color
    
    def update_display(self, value):
        """Update the display with given value"""
        self.display.config(state='normal')
        self.display.delete(0, tk.END)
        self.display.insert(0, value)
        self.display.config(state='readonly')
    
    def append_number(self, number):
        """Append a number to current value"""
        if self.current_value == "0" or self.current_value == "":
            self.current_value = number
        else:
            self.current_value += number
        self.update_display(self.current_value)
    
    def append_decimal(self):
        """Append decimal point"""
        if '.' not in self.current_value:
            if self.current_value == "":
                self.current_value = "0."
            else:
                self.current_value += "."
            self.update_display(self.current_value)
    
    def operation(self, op):
        """Handle operator button press"""
        if self.current_value:
            if self.first_number is not None and self.operator:
                self.calculate()
            self.first_number = float(self.current_value)
            self.operator = op
            self.current_value = ""
    
    def calculate(self):
        """Perform the calculation"""
        if self.first_number is not None and self.current_value and self.operator:
            try:
                second_number = float(self.current_value)
                
                if self.operator == '+':
                    result = self.first_number + second_number
                elif self.operator == '-':
                    result = self.first_number - second_number
                elif self.operator == '*':
                    result = self.first_number * second_number
                elif self.operator == '/':
                    if second_number == 0:
                        self.update_display("Error")
                        self.clear()
                        return
                    result = self.first_number / second_number
                elif self.operator == '%':
                    result = self.first_number % second_number
                
                # Format result
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                
                self.current_value = str(result)
                self.update_display(self.current_value)
                self.first_number = None
                self.operator = ""
                
            except Exception as e:
                self.update_display("Error")
                self.clear()
    
    def clear(self):
        """Clear all values"""
        self.current_value = ""
        self.first_number = None
        self.operator = ""
        self.update_display("0")
    
    def backspace(self):
        """Remove last digit"""
        if self.current_value:
            self.current_value = self.current_value[:-1]
            if not self.current_value:
                self.current_value = "0"
            self.update_display(self.current_value)
    
    def toggle_sign(self):
        """Toggle positive/negative"""
        if self.current_value and self.current_value != "0":
            if self.current_value[0] == '-':
                self.current_value = self.current_value[1:]
            else:
                self.current_value = '-' + self.current_value
            self.update_display(self.current_value)


def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()