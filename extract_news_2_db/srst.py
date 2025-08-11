from News import News
from tool_function import get_html

# srst_url_dict = {
# 	'人社要闻': 'https://rst.hubei.gov.cn/bmdt/rsyw/',
# 	'图片新闻': 'https://rst.hubei.gov.cn/bmdt/dtyw/tpxw/',
# 	'省厅发布': 'https://rst.hubei.gov.cn/bmdt/dtyw/stfb/',
# 	'工作动态': 'https://rst.hubei.gov.cn/bmdt/dtyw/gzdt/',
# 	'媒体聚焦': 'https://rst.hubei.gov.cn/bmdt/dtyw/mtjj/'
# }

def get_all_srst_news(url_dict):

	temp_dict = {}
	index = 0

	for k, v in url_dict.items():
		# 爬取html
		srst_soup = get_html(v)
		# print(srst_soup)

		# 循环抽取新闻
		for item in srst_soup.find('ul', class_='list-t border6').find_all('li'):
			# 板块
			bankuai = k

			# print(item.get_text())
			# 时间
			# print(item.find('span', class_='date hidden-xs').get_text())
			temp_time = item.find('span', class_='date hidden-xs').get_text()
			time = temp_time.replace('-', '')

			# 标题
			# print(str(item.find('a').text))
			title = str(item.find('a').text).strip()
			# print(item.find_all('a'))
			# print(item.find_all('a')[0])

			# 链接
			# print(v + str(item.find('a')['href']))
			# print(item.find_all('a')[0]['href'])
			if('http' in str(item.find('a')['href'])):
				url = str(item.find('a')['href'])
			else:
				url = v + str(item.find('a')['href'])

			# print(bankuai, time, title, url)

			laiyuan = "省人社厅网站"
			temp_dict[index] = News(title, bankuai, time, url, laiyuan)
			index = index + 1

	for i in temp_dict.values():
		print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}

	return temp_dict

# get_all_srst_news(srst_url_dict)
