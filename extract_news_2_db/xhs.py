from News import News
from tool_function import get_html, get_html_use_requests



def get_all_xhs_news(url_dict):

	temp_dict = {}
	index = 0

	for k, v in url_dict.items():
		# 爬取html
		# rsb_soup = get_html_use_requests(v)
		xhs_soup = get_html(v)
		# print(rsb_soup)

		# 循环抽取新闻
		for item in xhs_soup.find_all('div', class_='tit'):
			# 板块
			bankuai = k
			# 标题
			title = str(item.find('a').text).strip()
			# 链接
			if 'http' in str(item.find('a')['href']):
				url = str(item.find('a')['href'])
			else:
				url = 'https://www.news.cn'+str(item.find('a')['href'])
			# 时间
			if '/fortune/' in url:
				time = url.split('/fortune/')[1][:8]
			elif '/politics/' in url:
				time = url.split('/politics/')[1][:8]
			else:
				time = ''
			# 来源
			laiyuan = "新华网"

			print(bankuai, time, title, url, laiyuan)
			# input_str.isdigit():  # 返回值为True表示输入的所有字符都是数字，否则，不是全部为数字
			if time != '' and time.isdigit():
				temp_dict[index] = News(title, bankuai, time, url, laiyuan)
				index = index + 1

	for i in temp_dict.values():
		print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}

	return temp_dict

# get_all_xhs_news(xhs_url_dict)