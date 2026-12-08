class ba:
	def assign(self,name,accno,accty,bal):
		self.name=name
		self.accno=accno
		self.accty=accty
		self.bal=bal

	def deposit(self,amt):
		self.bal+=amt
		print("deposited")
	
	def wid(self,amt):
		if self.bal>=amt:
			self.bal-=amt
		else:
			print("no amount in balance")
	def dis(self):
		print("name:",self.name)
		print("acc number:",self.accno)
		print("acc type:",self.accty)
		print("balance amount:",self.bal)

s=ba()
s.assign("abi",123,"savings",5000)
s.deposit(500)
s.wid(550)
s.dis()
