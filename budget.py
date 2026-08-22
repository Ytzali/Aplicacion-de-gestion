"""
Módulo Budget App.
Proyecto de freeCodeCamp: Build a Budget App Project.
"""

class Category:
    """Modela una categoría de presupuesto con un libro contable (ledger)."""
    
    def __init__(self, name):
        """Inicializa la categoría con un nombre y un ledger vacío."""
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        """Registra un ingreso positivo en el libro contable."""
        self.ledger.append({"amount": amount, "description": description})

    def check_funds(self, amount):
        """Retorna False si amount es mayor al saldo actual y True en caso contrario."""
        return amount <= self.get_balance()

    def withdraw(self, amount, description=""):
        """Registra un retiro si hay fondos suficientes. Retorna True o False."""
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        """Calcula y retorna el saldo total actual sumando los montos del ledger."""
        return sum(item["amount"] for item in self.ledger)

    def transfer(self, amount, category):
        """Transfiere fondos a otra categoría si hay fondos suficientes."""
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {category.name}")
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def __str__(self):
        """Representación en texto formateada con título centrado, ítems y total."""
        title = self.name.center(30, "*")
        items_str = ""
        for item in self.ledger:
            desc = item["description"][:23].ljust(23)
            amt = f"{item['amount']:.2f}"[:7].rjust(7)
            items_str += f"{desc}{amt}\n"
        total = f"Total: {self.get_balance():.2f}"
        return f"{title}\n{items_str}{total}"


def create_spend_chart(categories):
    """Genera un gráfico de barras de texto plano mostrando el porcentaje de gasto por categoría."""
    # 1. Calcular los retiros (gastos) de cada categoría
    spendings = []
    for cat in categories:
        spent = sum(-item["amount"] for item in cat.ledger if item["amount"] < 0)
        spendings.append(spent)
        
    total_spent = sum(spendings)
    
    # 2. Calcular porcentajes redondeados hacia abajo al múltiplo de 10 más cercano
    percentages = []
    if total_spent == 0:
        percentages = [0 for _ in categories]
    else:
        for spent in spendings:
            pct = int((spent / total_spent) * 100)
            rounded_pct = (pct // 10) * 10
            percentages.append(rounded_pct)
            
    # 3. Construir el gráfico eje Y (del 100 al 0)
    chart = "Percentage spent by category\n"
    for i in range(100, -1, -10):
        chart += f"{i:3}|"
        for pct in percentages:
            if pct >= i:
                chart += " o "
            else:
                chart += "   "
        chart += " \n"
        
    # 4. Línea horizontal divisoria
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    # 5. Nombres de las categorías en posición vertical
    max_len = max(len(cat.name) for cat in categories)
    names = [cat.name.ljust(max_len) for cat in categories]
    
    for i in range(max_len):
        chart += "     "
        for name in names:
            chart += f"{name[i]}  "
        if i < max_len - 1:
            chart += "\n"
            
    return chart


if __name__ == '__main__':
    food = Category("Food")
    food.deposit(1000, "initial deposit")
    food.withdraw(10.15, "groceries")
    food.withdraw(15.89, "restaurant")
    
    clothing = Category("Clothing")
    food.transfer(50, clothing)
    clothing.withdraw(25.55)
    
    auto = Category("Auto")
    auto.deposit(1000, "initial deposit")
    auto.withdraw(15)
    
    print(food)
    print("\n")
    print(create_spend_chart([food, clothing, auto]))