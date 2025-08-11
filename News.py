class News:
	# 类属性（静态属性）
	# species = "Homo sapiens"  # 所有Person实例共享这个属性

	# __init__方法用于初始化实例属性
	def __init__(self, title, bankuai, time, url, laiyuan):
		self.title = title  # 实例属性，每个实例有自己的name值
		self.bankuai = bankuai  # 实例属性，每个实例有自己的age值
		self.time = time  # 实例属性，每个实例有自己的age值
		self.url = url  # 实例属性，每个实例有自己的age值
		self.laiyuan = laiyuan  # 实例属性，每个实例有自己的age值