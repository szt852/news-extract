from News import News
from tool_function import get_html, get_html_use_requests

rsb_url_dict = {
	'rmrb': 'https://paper.people.com.cn/rmrb/pc/layout/202507/24/node_01.html',

	'地方动态': 'https://www.mohrss.gov.cn/SYrlzyhshbzb/dongtaixinwen/dfdt/',
	'人社新闻': 'https://www.mohrss.gov.cn/SYrlzyhshbzb/dongtaixinwen/buneiyaowen/rsxw/',
	'会议活动': 'https://www.mohrss.gov.cn/SYrlzyhshbzb/dongtaixinwen/buneiyaowen/hyhd/',
	'时政要闻': 'https://www.mohrss.gov.cn/SYrlzyhshbzb/dongtaixinwen/shizhengyaowen/',
	'例行新闻发布会': 'https://www.mohrss.gov.cn/SYrlzyhshbzb/dongtaixinwen/fbh/lxxwfbh/'
}

def get_all_rsb_news(url_dict):

	temp_dict = {}
	index = 0

	for k, v in url_dict.items():
		# 爬取html
		rsb_soup = get_html_use_requests(v)
		rsb_soup = get_html(v)
		# print(rsb_soup)

	# 	# 循环抽取新闻
	# 	for item in srst_soup.find('ul', class_='list-t border6').find_all('li'):
	# 		# 板块
	# 		bankuai = k
	#
	# 		# print(item.get_text())
	# 		# 时间
	# 		# print(item.find('span', class_='date hidden-xs').get_text())
	# 		temp_time = item.find('span', class_='date hidden-xs').get_text()
	# 		time = temp_time.replace('-', '')
	#
	# 		# 标题
	# 		# print(str(item.find('a').text))
	# 		title = str(item.find('a').text)
	# 		# print(item.find_all('a'))
	# 		# print(item.find_all('a')[0])
	#
	# 		# 链接
	# 		# print(v + str(item.find('a')['href']))
	# 		# print(item.find_all('a')[0]['href'])
	# 		if('http' in str(item.find('a')['href'])):
	# 			url = str(item.find('a')['href'])
	# 		else:
	# 			url = v + str(item.find('a')['href'])
	#
	# 		# print(bankuai, time, title, url)
	#
	# 		laiyuan = "省人社厅网站"
	# 		temp_dict[index] = News(title, bankuai, time, url, laiyuan)
	# 		index = index + 1
	#
	# for i in temp_dict.values():
	# 	print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}

	return temp_dict

get_all_rsb_news(rsb_url_dict)