from News import News
from tool_function import get_html, get_html_use_requests



def get_all_jjrb_news(url_dict):

    temp_dict = {}
    index = 0

    for k, v in url_dict.items():
        # 爬取html
        # rsb_soup = get_html_use_requests(v)
        jjrb_soup = get_html(v)
        # print(rsb_soup)

        # 循环抽取新闻
        for item in jjrb_soup.find('ul', class_='data-list').find_all('li'):
            # 板块
            bankuai = k
            # 标题
            title = str(item.find('h3').find('a').text)
            # print(title)
            # 链接
            url = str(item.find('a')['href'])
            # print(url)
            # 时间
            # print(item.find('p', class_='subinfo'))
            laiyuan_time = str(item.find('p', class_='subinfo').text).strip()
            # print(laiyuan_time)
            time = laiyuan_time.split('　')[1][:10].replace('-', '')
            # print(time)
            # 来源
            laiyuan = laiyuan_time.split('　')[0]

            print(bankuai, time, title, url, laiyuan)
            if time != '' and time.isdigit():
                temp_dict[index] = News(title, bankuai, time, url, laiyuan)
                index = index + 1

    for i in temp_dict.values():
        print(vars(i))  # 输出: {'name': 'Alice', 'age': 30}

    return temp_dict


# jjrb_url_dict = {
#     '经济日报主页': 'https://www.jingjiribao.cn/'
# }
# get_all_jjrb_news(jjrb_url_dict)