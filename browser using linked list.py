class node:
    def __init__(self , url):
        self.url = url
        self.next = None

class browserhistory:
    def __init__(self):
        self.forward = None
        self.current = None
        self.previous = None
    
    def visit(self , url):
        if self.current:
            temp = node(self.current.url)
            temp.next = self.previous
            self.previous = temp

        self.current = node(url)
        self.forward1 = self.current
        

    def go_back(self):
        if not self.previous:
            print("No previous page")
            return
        else:
            temp = node(self.current.url)
            temp.next = self.forward
            self.forward = temp
            self.current = self.previous
            self.previous = self.previous.next

    def go_forward(self):
        if not self.forward:
            print("No forward page")
            return
        else:
            temp = node(self.current.url)
            temp.next = self.previous
            self.previous = temp

            self.current = self.forward
            self.forward = self.forward.next


browser = browserhistory()

while True:
    print("\n--- Browser Menu ---")
    print("1. Visit Website")
    print("2. Go Back")
    print("3. Go Forward")
    print("4. Show Current Page")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        url = input("Enter website URL: ")
        browser.visit(url)

    elif choice == "2":
        browser.go_back()

    elif choice == "3":
        browser.go_forward()

    elif choice == "4":
        browser.show_current()

    elif choice == "5":
        print("Exiting Browser...")
        break

    else:
        print("Invalid choice")


    