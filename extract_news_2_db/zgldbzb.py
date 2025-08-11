from News import News
from tool_function import get_html


# 将中国劳动保障报首页的新闻链接和标题存入字典
# def zgldbzb_index_soup_2_newsdict(soup):
# 	news = soup.find('ul', class_='navlist').find_all('a')
# 	all_news_dict = {}
# 	for item in news:
# 		# print(f"标题: {item.text}, 链接: {item['href']}")
# 		if item['href'] != 'javascript:;':
# 			all_news_dict[item.text] = item['href']
# 	print(all_news_dict)
# 	return all_news_dict



def get_all_zgldbzb_news(url_dict):
	# 爬取首页html
	# zgldbzb_soup = get_html(url)
	# 爬取首页获取各板块新闻链接
	all_news_dict = url_dict

	temp_dict = {}
	index = 0

	for k, v in all_news_dict.items():
		print(k, v)
		if k not in ['首页', '人社号']:
			temp_soup = get_html(v)
			# print(temp_soup)
			# temp_dict_list = zgldbzb_other_soup_2_newsdict(temp_soup)
			# news = temp_soup.find('ul', class_='ywlist').find_all('a')

			for item in temp_soup.find('ul', class_='ywlist').find_all('a'):
				title = item.text.strip()
				bankuai = k
				# print(item['href'])
				# print(item['href'].split('https://www.clssn.com/')[1])
				# print(item['href'].split('https://www.clssn.com/')[1].split("/"))
				# print(item['href'].split('https://www.clssn.com/')[1].split("/")[-2])
				time = ''.join(item['href'].split('https://www.clssn.com/')[1].split("/")[:3])
				# time = re.sub('/', '', text)
				if not time.isdigit():
					time = ''
				url = item['href']
				laiyuan = "中国劳动保障新闻网"
				temp_dict[index] = News(title, bankuai, time, url, laiyuan)
				index = index + 1

				print(bankuai, time, title, url, laiyuan)
				# time不空切都为数字的时候，将对象加入dict
				if time != '' and time.isdigit():
					temp_dict[index] = News(title, bankuai, time, url, laiyuan)
					index = index + 1
	# for i in temp_dict.values():
		# print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}
	return temp_dict




# 将以上爬取的新闻插入数据库
# 建表
# pip install mysql-connector-python
# CREATE TABLE news_articles (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     title VARCHAR(255) NOT NULL,
#     bankuai VARCHAR(50),
#     time DATE,
#     url VARCHAR(255),
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );

