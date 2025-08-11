from News import News
from tool_function import get_html, get_html_use_requests


# soup = get_html('https://chinajob.mohrss.gov.cn/ywpd/jyfw/gzdt/df/')

# def get_zgjy_newsdict(soup):
# 	news = soup.find('div', class_='list_con_left fl').find('ul').find_all('a')
# 	temp_news_dict = {}
# 	for item in news:
# 		# print(f"标题: {item.text}, 链接: {item['href']}")
# 		# if item['href'] != 'javascript:;':
# 		temp_news_dict[item.text] = clear_link = 'https://chinajob.mohrss.gov.cn'+item['href']
# 	print(temp_news_dict)
# 	return temp_news_dict



def get_all_zgjy_news(url_dict):

	temp_dict = {}
	index = 0

	for k, v in url_dict.items():
		print(k, v)
		# print(get_html(v))
		# zgjy_soup = get_html(v)
		zgjy_soup = get_html_use_requests(v)

		for item in zgjy_soup.find('div', class_='list_con_left fl').find('ul').find_all('li'):
			# 标题
			title = item.find('a').text.strip()
			# 板块
			bankuai = k
			# 链接
			if 'http' in item.find('a')['href']:
				url = item.find('a')['href']
			else:
				url = 'https://chinajob.mohrss.gov.cn' + item.find('a')['href']
			# 时间
			if 'c/' in item.find('a')['href']:
				temp_time = item.find('a')['href'].split('c/')[1][:10]
				time = temp_time.replace('-', '')
			else:
				time = ''
			# 来源
			laiyuan = "中国就业网"
			if time != '' and time.isdigit():
				temp_dict[index] = News(title, bankuai, time, url, laiyuan)
				index = index + 1

			print(bankuai, time, title, url, laiyuan)

	for i in temp_dict.values():
		print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}

	return temp_dict
	


