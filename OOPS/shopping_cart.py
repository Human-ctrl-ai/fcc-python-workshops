class Cart:
    company_name = "Flipkart" # class attribute
    
    def __init__(self):
        self.items = []
        
    def add(self, item):
        self.items.append(item)
        
    def rem(self, item):
        if item in self.items:
            self.items.remove(item)
    
    def list_items(self):
        return self.items
    
    def __len__(self):
        return len(self.items)
    
    def __getitem__(self, key):
        return self.items[key]
    
    def __contains__(self, item):
        return item in self.items
    
    def __iter__(self):
        return iter(self.items)
        
print(Cart.company_name)
crt = Cart()
crt.add('Laptop')
crt.add('Wireless mouse')
crt.add('Ergo keyboard')
crt.add('Monitor')

for item in crt:
   print(item, end=" ")
   
print()
   
print(crt.__len__())

crt.rem('Laptop')

print(crt.__len__())
