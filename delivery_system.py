class Person:
	def __init__(self, name):
		self.name = name

	def introduce(self):
		print(f"Hi, I'm {self.name}.")

class Customer(Person):
	def __init__(self, name, address):
		super().__init__(name)
		self.address = address

	def place_order(self, item):
		return DeliveryOrder(self, item)

class Driver(Person):
	def __init__(self, name, vehicle):
		super().__init__(name)
		self.vehicle = vehicle

	def deliver(self, order):
		order.status = "delivered"
		print(f"{self.name} is delivering {order.item} to {order.customer.name} using {self.vehicle}.")

class DeliveryOrder:
	def __init__(self, customer, item):
		self.customer = customer
		self.item = item
		self.status = "preparing"

	def assign_driver(self, driver):
		self.driver = driver

	def summary(self):
		return f"\nOrder Summary:\nItem: {self.item}\nCustomer: {self.customer.name}\nStatus: {self.status}\nDriver: {self.driver.name}"

if __name__ == "__main__":
	alice = Customer("Alice", "1")
	bob = Customer("Bob", "2")
	david = Driver("David", "motorcycle")

	alice.introduce()
	bob.introduce()
	david.introduce()

	laptop = alice.place_order("Laptop")
	headphones = bob.place_order("Headphones")

	laptop.assign_driver(david)
	headphones.assign_driver(david)

	print(laptop.summary())
	print(headphones.summary())
	print()

	david.deliver(laptop)
	david.deliver(headphones)

	print("\nFinal Status:")
	print(f"Order for Laptop → {laptop.status}")
	print(f"Order for Headphones → {headphones.status}")
