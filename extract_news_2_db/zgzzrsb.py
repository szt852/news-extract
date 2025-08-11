from ..tool_function import get_html, get_html_use_requests
from News import News

# def get_all_zgzzrsb_news(url='https://www.zuzhirenshi.com/innerpage/29632'):
def get_all_zgzzrsb_news(url):
	# 爬取首页html
	zgzzrsb_soup = get_html_use_requests(url)
	print(zgzzrsb_soup)

	# news = zgzzrsb_soup.find('ul', class_='InfoList').find_all('a')
	# news = zgzzrsb_soup.find('div', class_='list').find_all('a')
	# print(news)



	# 爬取首页获取各板块新闻链接
	# all_news_dict = zgldbzb_index_soup_2_newsdict(zgldbzb_soup)

	# temp_dict = {}
	# index = 0

	# for k, v in all_news_dict.items():
	# 	print(k, v)
	# 	if k not in ['首页', '人社号']:
	# 		temp_soup = get_html(v)
	# 		# print(temp_soup)
	# 		# temp_dict_list = zgldbzb_other_soup_2_newsdict(temp_soup)
	# 		news = temp_soup.find('ul', class_='ywlist').find_all('a')
	#
	# 		for item in news:
	# 			title = item.text
	# 			bankuai = k
	# 			time = item['href'].split("//")[1].split("/")[1] + item['href'].split("//")[1].split("/")[2] + item['href'].split("//")[1].split("/")[3]
	# 			url = item['href']
	# 			temp_dict[index] = News(title, bankuai, time, url)
	# 			index = index + 1
	# for i in temp_dict.values():
	# 	print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}
	# return temp_dict

get_all_zgzzrsb_news(url='https://www.zuzhirenshi.com/listpage/29663')
# get_all_zgzzrsb_news(url='https://www.zuzhirenshi.com/api/welcome/selectNewsAll')