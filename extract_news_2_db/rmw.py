from News import News
from tool_function import get_html, get_html_use_requests



def get_all_rmw_news(url_dict, now_date):

	temp_dict = {}
	index = 0

	for k, v in url_dict.items():
		# 爬取html
		# rsb_soup = get_html_use_requests(v)
		rmw_soup = get_html(v)
		# print(rmw_soup)

		# 循环抽取新闻
		for item in rmw_soup.find('ul', class_='news-list').find_all('li'):
			# 板块
			bankuai = rmw_soup.find('p', class_='left ban').text.strip()
			# 时间
			time = now_date
			# 标题
			title = str(item.find('a').text).strip()
			# 链接
			if('http' in str(item.find('a')['href'])):
				url = str(item.find('a')['href'])
			else:
				# print(v)
				temp_url = str(item.find('a')['href'])
				# print(temp_url)
				url = v + '/../' + temp_url

			# print(bankuai, time, title, url)

			laiyuan = "人民日报"
			temp_dict[index] = News(title, bankuai, time, url, laiyuan)
			index = index + 1
	#
	for i in temp_dict.values():
		print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}

	return temp_dict

# get_all_rmw_news(rmw_url_dict)