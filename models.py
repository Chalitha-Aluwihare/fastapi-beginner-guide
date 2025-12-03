class Product:
    id: int
    name: str
    descrption: str
    price: float
    quantity: int

    def __init__(self, id: int, name: str, description: str, price:float, quantity: int):

        self.id = id
        self.name = name
        self.descrption = description
        self.price = price
        self.quantity = quantity 

        