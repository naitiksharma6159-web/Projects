class node:
    def __init__ (self , coeff , power):
        self.coeff = coeff
        self.power = power
        self.next = None

class polynomial:
    def __init__(self):
        self.head = None

    def insert_terms(self , coeff , power):
        if coeff == 0:
            return
        
        else:
            new_node = node(coeff , power)

            if self.head is None or self.head.power  < power:
                new_node.next = self.head
                self.head = new_node
            else:
                temp  = self.head
                while temp.next is not None and  temp.next.power > power:
                    temp = temp.next

                if temp.next and temp.next.power == power:
                    temp.next.coeff += coeff
                else:
                    new_node.next = temp.next
                    temp.next = new_node

    def display(self):
        if self.head is None:
            print("0")
            return
        temp = self.head
        while temp:
          print(f"{temp.coeff}x^{temp.power}", end="")
          if temp.next:
            print("+", end="")
          temp = temp.next
        print()

    def add_polynomials(self, p2):
        result = polynomial()
        t1 = self.head
        t2 = p2.head

        while t1 and t2:
          if t1.power == t2.power:
            result.insert_terms(t1.coeff + t2.coeff, t1.power)
            t1 = t1.next
            t2 = t2.next
          elif t1.power > t2.power:
            result.insert_terms(t1.coeff, t1.power)
            t1 = t1.next
          else:
            result.insert_terms(t2.coeff, t2.power)
            t2 = t2.next

        while t1:
            result.insert_terms(t1.coeff, t1.power)
            t1 = t1.next

        while t2:
            result.insert_terms(t2.coeff, t2.power)
            t2 = t2.next

        return result
    
     
    
p1 = polynomial()
p1.insert_terms(3 , 2)
p1.insert_terms(5 , 1)

print("polynomial 1 is:")
p1.display()
    
    
p2 = polynomial()
p2.insert_terms(4 , 3)
p2.insert_terms(2 , 1)
    
print("polynoamial 2 is:")
p2.display()
    
result = p1.add_polynomials(p2)
print("resultant polynomial:")
result.display()
              

