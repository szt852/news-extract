import pymysql

# 数据库配置，用于生产环境
DB_CONFIG = {
	'host': '',
	'user': 'szt',
	'password': 'szt@16699182571',
	'database': 'aitools',
	'charset': 'utf8mb4',
	'cursorclass': pymysql.cursors.DictCursor
}


# 用于笔记本上debug或docker部署测试
# DB_CONFIG = {
# 	'host': 'host.docker.internal',
# 	# 'host': '127.0.0.1',
# 	'user': 'root',
# 	'password': '0000',
# 	'database': 'aitools',
# 	'charset': 'utf8mb4',
# 	'cursorclass': pymysql.cursors.DictCursor
# }
