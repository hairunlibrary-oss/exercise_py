class Knife:
    product_description = {
        "A": "Excellent product with high quality and performance.",
        "B": "Good product with decent quality and performance.",
        "C": "Average product with acceptable quality and performance.",
        "DEFAULT": "Default product description. Quality and performance may vary."
        }
       
    def __init__(self, material, lenght, knife_type, name, knife_level, description = "DEFAULT"):
        self.material = material
        self.length = lenght
        self.type = knife_type
        self.name = name
        self.description = description
        self.knife_level = knife_level

    def get_description(self):
        return self.product_description.get(self.description, self.product_description["DEFAULT"])

     
    def info(self):
        return (
            f"Knife Name: {self.name}\n"
            f"Material: {self.material}\n"
            f"Length: {self.length}\n"
            f"Type: {self.type}\n"
            f"Level: {self.level}\n"  
        )

    @property
    def knife_level(self):
        return self.knife_level
    
    @knife_level.setter
    def knife_level(self, value):
        self.knife_level = value

        
