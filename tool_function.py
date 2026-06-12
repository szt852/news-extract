import os

from bs4 import BeautifulSoup
import requests
import pymysql
# import datetime
import traceback

from urllib.request import Request  # 正确导入Request类
import urllib.request

import random
import re

from datetime import datetime, timedelta

from sql_set import DB_CONFIG


def get_seven_days_prior(input_date):
	"""
    根据给定的日期生成七天前的日期

    参数:
    input_date (str): 格式为 'YYYYMMDD' 的日期字符串

    返回:
    str: 七天前的日期字符串，格式为 'YYYYMMDD'
    """
	# 将输入字符串转换为 datetime 对象
	date_obj = datetime.strptime(input_date, '%Y%m%d')

	# 计算七天前的日期
	seven_days_prior = date_obj - timedelta(days=7)

	# 将结果转换回字符串格式
	return seven_days_prior.strftime('%Y%m%d')


def get_html(url):
	"""
	爬取网站全部内容
	:param url:
	:return: 网页全文
	"""
	# res = requests.get(url)  # 新闻的网址
	# res.encoding = res.apparent_encoding
	# 根据网站的编码方式修改解码方式，因为网页的文字编码方式多种多样有UTF-8 GBK这些解码方式如果不一致容易发生乱码，所以解码方式最好不要统一，而是交给网页自己来决定
	# soup = BeautifulSoup(res.text, 'html5lib')  # 使用html5lib样式来解析网页，看不懂没关系
	# print(soup)  # 查看页面源代码

	import ssl
	ssl._create_default_https_context = ssl._create_unverified_context
	user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
	cookie = "_trs_uv=mdd9cdiy_3009_1wb9; dataHide2=dbaf775e-22e6-4f5e-9360-df420cd038ff; Hm_lvt_e3087ee394f1febddf04f9d5c3037764=1753111556; HMACCOUNT=620DBE542AFF237B; _trs_gv=g_mdd9cdiy_3009_1wb9; _trs_ua_s_1=mdeldg06_3009_djho; Hm_lpvt_e3087ee394f1febddf04f9d5c3037764=1753192231"
	headers = {'User-Agent': user_agent}
	# headers = {'User-Agent': user_agent, "Cookie": cookie}
	request = Request(url, headers=headers,  method='GET')
	# request = Request(url, headers=headers,  method='POST')
	# print(request)
	response = urllib.request.urlopen(request)
	# print(response)
	contents = response.read()
	# print(contents)
	# soup = BeautifulSoup(contents, "html.parser")
	soup = BeautifulSoup(contents, "html5lib")
	# print(soup)

	return soup




def get_html_use_requests(url):
	"""
	爬取网站全部内容
	:param url:
	:return: 网页全文
	"""
	# res = requests.get(url)  # 新闻的网址
	# res.encoding = res.apparent_encoding
	# 根据网站的编码方式修改解码方式，因为网页的文字编码方式多种多样有UTF-8 GBK这些解码方式如果不一致容易发生乱码，所以解码方式最好不要统一，而是交给网页自己来决定
	# soup = BeautifulSoup(res.text, 'html5lib')  # 使用html5lib样式来解析网页，看不懂没关系
	# print(soup)  # 查看页面源代码

	import ssl
	ssl._create_default_https_context = ssl._create_unverified_context
	# user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
	cookie = "_trs_uv=mdd9cdiy_3009_1wb9; dataHide2=dbaf775e-22e6-4f5e-9360-df420cd038ff; Hm_lvt_e3087ee394f1febddf04f9d5c3037764=1753111556; HMACCOUNT=620DBE542AFF237B; _trs_gv=g_mdd9cdiy_3009_1wb9; _trs_ua_s_1=mdeldg06_3009_djho; Hm_lpvt_e3087ee394f1febddf04f9d5c3037764=1753192231"
	# headers = {'User-Agent': user_agent}
	# headers = {'User-Agent': user_agent, "Cookie": cookie}
	# request = Request(url, headers=headers,  method='GET')
	# request = Request(url, headers=headers,  method='POST')
	# print(request)
	# response = urllib.request.urlopen(request)
	# print(response)
	# contents = response.read()
	# print(contents)

	reponse = requests.get(url=url)
	# reponse = requests.post(url=url)
	# print(reponse)
	soup = BeautifulSoup(reponse.text, "html5lib")
	# print(soup)

	return soup



# 湖北省所有市、县、区名称列表
hubei_places = ["湖北", "武汉", "黄石", "十堰", "宜昌", "夷陵区", "西陵区", "伍家岗区", "点军区", "猇亭区", "襄阳", "鄂州", "荆门", "孝感", "荆州", "黄冈", "咸宁", "随州", "仙桃", "潜江", "天门", "神农架","大冶", "丹江口", "枝江", "宜都", "当阳", "枣阳", "宜城", "老河口", "钟祥", "京山", "汉川", "应城", "安陆", "洪湖", "石首", "松滋", "麻城", "武穴", "赤壁", "广水", "利川", "恩施","阳新", "郧西", "竹山", "竹溪", "房县", "远安", "兴山", "秭归", "南漳", "谷城", "保康", "沙洋", "云梦", "孝昌", "大悟", "公安县", "监利", "江陵", "团风", "红安", "罗田", "英山", "浠水", "蕲春", "黄梅", "嘉鱼", "通城", "崇阳", "通山", "随县", "建始", "巴东", "宣恩", "咸丰", "来凤", "鹤峰","长阳", "五峰","江岸区", "江汉区", "硚口区", "汉阳区", "武昌区", "青山区", "洪山区", "东西湖区", "汉南区", "蔡甸区", "江夏区", "黄陂区", "新洲区"]


def contains_hubei_place(title):
    # 预编译正则表达式（按'|'拼接所有地名）
    pattern = re.compile("|".join(map(re.escape, hubei_places)))
    if(bool(pattern.search(title))):
        return "省内动向"
    else:
        return ""



def create_table():
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = """
		CREATE TABLE IF NOT EXISTS `news_articles` (
			`id` int NOT NULL AUTO_INCREMENT COMMENT '编号',
			`title` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '新闻标题',
			`bankuai` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '新闻所属板块',
			`time` date NOT NULL COMMENT '新闻发布时间',
			`url` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '新闻链接',
			`laiyuan` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '新闻来源（网站）',
			`shengnei` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NULL DEFAULT NULL COMMENT '是否为湖北省内新闻',
			`created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP COMMENT '入库时间',
			PRIMARY KEY (`id`) USING BTREE,
			UNIQUE INDEX `url_index`(`url` ASC) USING BTREE
		) ENGINE = InnoDB AUTO_INCREMENT = 571 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;
		"""
		# 3. 处理数据
		with connection.cursor() as cursor:
			cursor.execute(sql)
			if cursor.rowcount:
				print("建表成功")
		# 4. 提交事务
		connection.commit()

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		print(f"程序错误: {e}")
		traceback.print_exc()
	# finally:
		# # 5. 关闭连接
		# if 'connection' in locals() and connection.open:
		# 	connection.close()
		# 	print("数据库连接已关闭")



def create_extraction_log_table():
	"""创建新闻抽取日志表，用于记录各来源的爬取情况"""
	try:
		connection = pymysql.connect(**DB_CONFIG)
		sql = """
		CREATE TABLE IF NOT EXISTS `news_extraction_log` (
			`id` int NOT NULL AUTO_INCREMENT COMMENT '编号',
			`source_name` varchar(50) NOT NULL COMMENT '来源名称',
			`fetched_count` int NOT NULL DEFAULT 0 COMMENT '从来源爬取到的数据量',
			`inserted_count` int NOT NULL DEFAULT 0 COMMENT '新增加到本地的数据量',
			`status` varchar(20) NOT NULL COMMENT '状态: success/failed',
			`error_msg` text CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci COMMENT '错误信息',
			`batch_time` datetime DEFAULT NULL COMMENT '批次时间，同一批次抽取时间相同',
			`extract_time` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '抽取时间',
			PRIMARY KEY (`id`) USING BTREE,
			INDEX `idx_source_time` (`source_name`, `extract_time`) USING BTREE,
			INDEX `idx_batch_time` (`batch_time`) USING BTREE
		) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci ROW_FORMAT = Dynamic;
		"""
		with connection.cursor() as cursor:
			cursor.execute(sql)
		connection.commit()
	except Exception as e:
		print(f"创建日志表失败: {e}")
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()
	finally:
		if 'connection' in locals() and connection.open:
			connection.close()
	
	# 兼容旧表：如果 batch_time 列不存在则添加
	try:
		connection = pymysql.connect(**DB_CONFIG)
		with connection.cursor() as cursor:
			cursor.execute("SHOW COLUMNS FROM `news_extraction_log` LIKE 'batch_time'")
			if not cursor.fetchone():
				cursor.execute("ALTER TABLE `news_extraction_log` ADD COLUMN `batch_time` datetime DEFAULT NULL COMMENT '批次时间，同一批次抽取时间相同'")
				cursor.execute("ALTER TABLE `news_extraction_log` ADD INDEX `idx_batch_time` (`batch_time`)")
				connection.commit()
	except Exception:
		pass
	finally:
		if 'connection' in locals() and connection.open:
			connection.close()


def log_extraction_detail(source_name, fetched_count, inserted_count, status, error_msg="", batch_time=None):
	"""记录单次来源抽取明细到日志表"""
	create_extraction_log_table()
	try:
		connection = pymysql.connect(**DB_CONFIG)
		sql = """
		INSERT INTO `news_extraction_log` (source_name, fetched_count, inserted_count, status, error_msg, batch_time)
		VALUES (%s, %s, %s, %s, %s, %s)
		"""
		with connection.cursor() as cursor:
			cursor.execute(sql, (source_name, fetched_count, inserted_count, status, error_msg, batch_time))
		connection.commit()
		print(f"[日志] {source_name}: fetched={fetched_count}, inserted={inserted_count}, status={status}, batch={batch_time}")
	except Exception as e:
		print(f"记录抽取日志失败: {e}")
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()
	finally:
		if 'connection' in locals() and connection.open:
			connection.close()


def get_extraction_stats(page=1, size=30, sort_by='batch_time', order='desc'):
	"""获取各来源的抽取统计，供仪表盘展示。支持批次历史分页、排序。
	参数:
		page: 批次历史页码（从1开始）
		size: 每页条数
		sort_by: 排序字段（batch_time/total_fetched/total_inserted/source_count）
		order: asc 或 desc
	"""
	create_extraction_log_table()
	create_table()
	try:
		connection = pymysql.connect(**DB_CONFIG)

		# ====== 1. 各来源最新一条记录（用于状态卡片） ======
		sql_latest = """
		SELECT source_name, fetched_count, inserted_count, status, error_msg, extract_time
		FROM `news_extraction_log` t1
		WHERE extract_time = (
			SELECT MAX(extract_time) FROM `news_extraction_log` t2 WHERE t2.source_name = t1.source_name
		)
		ORDER BY extract_time DESC
		"""

		# ====== 2. news_articles 表总量统计 ======
		# 累计获取总量（新闻表总条数）
		sql_total_articles = "SELECT COUNT(*) as total FROM `news_articles`"
		# 本月新增（新闻表本月入库条数）
		sql_month_articles = "SELECT COUNT(*) as total FROM `news_articles` WHERE created_at >= DATE_FORMAT(NOW(), '%Y-%m-01')"
		# 24h 新增（新闻表24小时入库条数）
		sql_24h_articles = "SELECT COUNT(*) as total FROM `news_articles` WHERE created_at >= DATE_SUB(NOW(), INTERVAL 24 HOUR)"

		# ====== 3. 累计分类统计 ======
		sql_total_by_bankuai = """
		SELECT bankuai as name, COUNT(*) as cnt FROM `news_articles`
		WHERE bankuai IS NOT NULL AND bankuai != '' GROUP BY bankuai ORDER BY cnt DESC
		"""
		sql_total_by_laiyuan = """
		SELECT laiyuan as name, COUNT(*) as cnt FROM `news_articles`
		WHERE laiyuan IS NOT NULL AND laiyuan != '' GROUP BY laiyuan ORDER BY cnt DESC
		"""
		sql_total_by_shengnei = """
		SELECT shengnei as name, COUNT(*) as cnt FROM `news_articles`
		WHERE shengnei IS NOT NULL AND shengnei != '' GROUP BY shengnei ORDER BY cnt DESC
		"""

		# ====== 4. 本月新增分类统计 ======
		sql_month_by_bankuai = """
		SELECT bankuai as name, COUNT(*) as cnt FROM `news_articles`
		WHERE bankuai IS NOT NULL AND bankuai != '' AND created_at >= DATE_FORMAT(NOW(), '%Y-%m-01')
		GROUP BY bankuai ORDER BY cnt DESC
		"""
		sql_month_by_laiyuan = """
		SELECT laiyuan as name, COUNT(*) as cnt FROM `news_articles`
		WHERE laiyuan IS NOT NULL AND laiyuan != '' AND created_at >= DATE_FORMAT(NOW(), '%Y-%m-01')
		GROUP BY laiyuan ORDER BY cnt DESC
		"""
		sql_month_by_shengnei = """
		SELECT shengnei as name, COUNT(*) as cnt FROM `news_articles`
		WHERE shengnei IS NOT NULL AND shengnei != '' AND created_at >= DATE_FORMAT(NOW(), '%Y-%m-01')
		GROUP BY shengnei ORDER BY cnt DESC
		"""

		# ====== 5. 批次历史（分页排序） ======
		sql_batches_count = """
		SELECT COUNT(DISTINCT batch_time) as total FROM `news_extraction_log` WHERE batch_time IS NOT NULL
		"""
		valid_sorts = {
			'batch_time': 'batch_time',
			'total_fetched': 'total_fetched',
			'total_inserted': 'total_inserted',
			'source_count': 'source_count'
		}
		sort_col = valid_sorts.get(sort_by, 'batch_time')
		order_str = 'DESC' if order.lower() == 'desc' else 'ASC'
		offset = (page - 1) * size
		sql_batches = f"""
		SELECT 
			batch_time,
			SUM(fetched_count) as total_fetched,
			SUM(inserted_count) as total_inserted,
			COUNT(*) as source_count,
			SUM(CASE WHEN status = 'success' THEN 1 ELSE 0 END) as success_count,
			MAX(extract_time) as extract_time
		FROM `news_extraction_log`
		WHERE batch_time IS NOT NULL
		GROUP BY batch_time
		ORDER BY {sort_col} {order_str}
		LIMIT %s OFFSET %s
		"""

		with connection.cursor() as cursor:
			# 来源最新状态
			cursor.execute(sql_latest)
			latest = cursor.fetchall()

			# news_articles 总量
			cursor.execute(sql_total_articles)
			total_articles_row = cursor.fetchone()
			cursor.execute(sql_month_articles)
			month_articles_row = cursor.fetchone()
			cursor.execute(sql_24h_articles)
			h24_articles_row = cursor.fetchone()

			# 累计分类统计
			cursor.execute(sql_total_by_bankuai)
			total_bankuai = cursor.fetchall()
			cursor.execute(sql_total_by_laiyuan)
			total_laiyuan = cursor.fetchall()
			cursor.execute(sql_total_by_shengnei)
			total_shengnei = cursor.fetchall()

			# 本月分类统计
			cursor.execute(sql_month_by_bankuai)
			month_bankuai = cursor.fetchall()
			cursor.execute(sql_month_by_laiyuan)
			month_laiyuan = cursor.fetchall()
			cursor.execute(sql_month_by_shengnei)
			month_shengnei = cursor.fetchall()

			# 批次分页
			cursor.execute(sql_batches_count)
			batch_total_row = cursor.fetchone()
			batch_total = batch_total_row['total'] if batch_total_row else 0
			cursor.execute(sql_batches, (size, offset))
			batches = cursor.fetchall()

		connection.commit()

		return {
			"latest": latest,
			"article_stats": {
				"total": total_articles_row['total'] if total_articles_row else 0,
				"month": month_articles_row['total'] if month_articles_row else 0,
				"h24": h24_articles_row['total'] if h24_articles_row else 0,
			},
			"total_classify": {
				"bankuai": total_bankuai,
				"laiyuan": total_laiyuan,
				"shengnei": total_shengnei,
			},
			"month_classify": {
				"bankuai": month_bankuai,
				"laiyuan": month_laiyuan,
				"shengnei": month_shengnei,
			},
			"batches": batches,
			"batch_pagination": {
				"page": page,
				"size": size,
				"total": batch_total,
				"total_pages": max(1, (batch_total + size - 1) // size),
				"sort_by": sort_by,
				"order": order
			}
		}
	except Exception as e:
		print(f"获取统计数据失败: {e}")
		traceback.print_exc()
		return {
			"latest": [],
			"article_stats": {"total": 0, "month": 0, "h24": 0},
			"total_classify": {"bankuai": [], "laiyuan": [], "shengnei": []},
			"month_classify": {"bankuai": [], "laiyuan": [], "shengnei": []},
			"batches": [],
			"batch_pagination": {"page": page, "size": size, "total": 0, "total_pages": 1, "sort_by": sort_by, "order": order}
		}
	finally:
		if 'connection' in locals() and connection.open:
			connection.close()


def insert_into_db(data):
	# 若没有建表则新建表
	create_table()
	insert_count = 0
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = "INSERT IGNORE INTO `news_articles` (title, bankuai, time, url, laiyuan, shengnei) VALUES (%s, %s, %s, %s, %s, %s)"
		# 3. 处理数据并插入
		with connection.cursor() as cursor:

			# for item in data.values():
			for item in data:
				# 限制条件
				# 若链接太长不插入
				if len(item.url)>150:
					print(f"跳过过长URL: {item.url}... (长度: {len(item.url)})")
					continue
				# 执行插入
				cursor.execute(sql, (
					item.title,
					item.bankuai,
					item.time,
					item.url,
					item.laiyuan,
					contains_hubei_place(item.title)
				))
				# # 获取一条记录
				# data_one = cursor.fetchone()
				# print("获取一条记录:", data_one)
				#
				# # 获取所有记录
				# data_all = cursor.fetchall()
				# print("获取所有记录:", data_all)
				insert_count = cursor.rowcount + insert_count
				# print(insert_count)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"尝试插入新闻数据 {len(data)} 条，成功插入{insert_count} 条！"
		print(result_str)
		# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")
	return result_str, len(data), insert_count



# 判断新闻是否是局领导喜欢的，暂不开发。
def fit_leader(insert_count):
	pass


def get_now_date():
	now_date = datetime.now().strftime('%Y%m%d')  # '20230323'
	yearmonth = datetime.now().strftime('%Y%m')  # '202303'
	day = datetime.now().strftime('%d')  # '23'
	year = datetime.now().strftime('%Y')
	month = datetime.now().strftime('%m')
	return now_date, yearmonth, day, year, month


def get_today_news_shixian(now_date, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		# sql = f"SELECT * FROM `news_articles`"
		sql = f"""
				SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` 
				FROM `news_articles` 
				where time={now_date} order by laiyuan limit {news_count}
				"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
		# print(result_str)
		# print(f"成功插入{insert_count} 条数据")


	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
		result = ""
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")
			
	return result, result_str


def get_today_news_non_rs_shixian(now_date, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
				SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` 
				FROM `news_articles` 
				where time={now_date} and laiyuan not in ('省人社厅网站','中国劳动保障新闻网','中国就业网') 
				order by created_at desc limit {news_count}
				"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
		# print(result_str)
		# print(f"成功插入{insert_count} 条数据")
	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_today_rs_news_shixian(now_date, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		# sql = f"SELECT * FROM `news_articles`"
		sql = f"""
			SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` 
			FROM `news_articles` 
			where time={now_date} and laiyuan in ('省人社厅网站','中国劳动保障新闻网','中国就业网') 
			order by laiyuan limit {news_count}
			"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str


def clean_quotes(text):
    quotes = ['"', "'", "“", "”", "‘", "’"]
    text = text.strip()
    if text and (text[0] in quotes or text[-1] in quotes):
        return clean_quotes(text[1:-1] if len(text) > 1 else text[1:])
    return text


def get_today_rs_news_other_laiyuan_shixian(now_date, news_count, keyword):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		# sql = f"SELECT * FROM `news_articles`"
		sql = f"""
			SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` 
			FROM `news_articles` 
			where time={now_date} and laiyuan not in ('省人社厅网站','中国劳动保障新闻网','中国就业网') 
			and title like "%{keyword}%"
			order by laiyuan limit {news_count}
			"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_all_news_shixian():
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"SELECT * FROM `news_articles`"
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_shengneidongxiang_shixian(now_date, prior_data, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
			SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` 
			FROM `news_articles` 
			where shengnei='省内动向' and time between {prior_data} and {now_date} order by time desc limit {news_count}
			"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_rensheyaowen_shixian(now_date, prior_data, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
		SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` FROM(
		  select * FROM `news_articles` where laiyuan like '%省人社厅网站%' and  bankuai in ('人社要闻','省厅发布','图片新闻')
		  UNION
		  select * FROM `news_articles` where laiyuan='中国劳动保障新闻网' and bankuai in ('要闻')
		)a WHERE a.time between {prior_data} and {now_date} order by time desc limit {news_count}
		"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_yvlunshengying_shixian(now_date, prior_data, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
		SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` FROM(
		  select * FROM `news_articles` where laiyuan like '%省人社厅网站%' and  bankuai in ('媒体聚焦')
		  UNION
		  select * FROM `news_articles` where laiyuan='中国劳动保障新闻网' and bankuai in ('评论','政策解读','综合新闻','人力资源')
		)a WHERE a.time between {prior_data} and {now_date} order by time desc limit {news_count}
		"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_yewudongtai_shixian(now_date, prior_data, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
		SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` FROM(
		  select * FROM `news_articles` where laiyuan like '%省人社厅网站%' and  bankuai in ('工作动态')
		  UNION
		  select * FROM `news_articles` where laiyuan='中国劳动保障新闻网' and bankuai in ('就业创业','社会保障','职业技能','劳动关系')
		  UNION
		  select * FROM `news_articles` where laiyuan='中国就业网' and bankuai in ('就业服务','创新创业','培训鉴定','劳动关系','养老保险','失业保险','工伤保险','社会保障')
		)a WHERE a.shengnei!='省内动向' and a.time between {prior_data} and {now_date} 
		order by time desc limit {news_count}
		"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_keyword_shixian(now_date, prior_data, keyword, news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
		SELECT title as `新闻标题`,bankuai as `所属板块`,time as `发布时间`,laiyuan as `新闻来源`,url as `新闻链接` 
		FROM `news_articles` 
		where title like "%{keyword}%" or bankuai like "%{keyword}%" 
		order by time desc limit {news_count}
		"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_latest_update_time_shixian(news_count):
	# 若没有建表则新建表
	create_table()
	try:
		# 1. 连接数据库
		connection = pymysql.connect(**DB_CONFIG)
		# 2. 准备SQL语句
		sql = f"""
		SELECT DATE_FORMAT(created_at, '%m-%d %H:%i') AS `入库时间` 
		FROM `news_articles` 
		GROUP BY created_at 
		ORDER BY created_at desc 
		limit {news_count}
		"""
		# 3. 处理数据并插入
		with connection.cursor() as cursor:
			cursor.execute(sql)
			result = cursor.fetchall()
		# print(result)
		# 4. 提交事务
		connection.commit()
		# 输出受影响的行数
		result_str = f"查询到新闻数据 {len(result)} 条！"
	# print(result_str)
	# print(f"成功插入{insert_count} 条数据")

	except pymysql.MySQLError as e:
		print(f"数据库错误: {e}")
		result_str = f"数据库错误: {e}"
		traceback.print_exc()
		if 'connection' in locals():
			connection.rollback()  # 出错时回滚
	except Exception as e:
		# print(f"程序错误: {e}")
		result_str = f"程序错误: {e}"
		traceback.print_exc()
	finally:
		# 5. 关闭连接
		if 'connection' in locals() and connection.open:
			connection.close()
			print("数据库连接已关闭")

	return result, result_str



def get_rmw_bankuai_url(yearmonth, day):
	temp_url = 'https://paper.people.com.cn/rmrb/pc/layout/' + yearmonth + '/' + day + '/node_01.html'

	rmw_soup = get_html(temp_url)
	print(rmw_soup)

	# 循环抽取新闻
	rmw_url_dict = {}
	for item in rmw_soup.find_all('a', id='pageLink'):
		banmian_name = item.text
		banmian_link = item['href']
		temp_url = 'https://paper.people.com.cn/rmrb/pc/layout/' + yearmonth + '/' + day + '/' + banmian_link
		rmw_url_dict[banmian_name] = temp_url
	# print(rmw_url_dict)
	return rmw_url_dict


from apscheduler.schedulers.asyncio import AsyncIOScheduler

def setup_scheduler(job_func):
    """
    配置并启动定时任务
    参数:
    job_func: 要定时执行的函数
    """
    scheduler = AsyncIOScheduler()

    # 每天8:00-17:00之间每2分钟执行一次
    scheduler.add_job(
        job_func,  # 使用传入的函数
        'cron',
        minute='*/59',  # 每2分钟
        hour='8-18',  # 8点到17点（下午5点）
        misfire_grace_time=300
    )

    # logger.info(f"Starting scheduler for function {job_func.__name__} with 59-minute interval between 8:00-17:00 daily")
    scheduler.start()
    return scheduler






from logging.handlers import RotatingFileHandler

import logging
# 配置日志系统
def setup_logging():
    # 设置日志
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    logger = logging.getLogger(__name__)

    # 创建日志目录（如果不存在）
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    # 创建根日志记录器
    # logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    # 创建日志格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 文件处理器 - 每天轮换，保留7天日志
    file_handler = RotatingFileHandler(
        f'{log_dir}/news_service.log',
        maxBytes=10 * 1024 * 1024,  # 10MB
        backupCount=7
    )
    file_handler.setFormatter(formatter)

    # 控制台处理器（可选）
    # console_handler = logging.StreamHandler()
    # console_handler.setFormatter(formatter)

    # 添加处理器
    logger.addHandler(file_handler)
    # logger.addHandler(console_handler)  # 如果不需要控制台输出，可以移除这行
    return logger
