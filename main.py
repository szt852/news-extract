# import argparse
# import os

import uvicorn
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

# 创建应用
app = FastAPI()

# 挂载静态文件目录
app.mount("/static", StaticFiles(directory="static"), name="static")

from extract_news_2_db.jjrb import get_all_jjrb_news
from extract_news_2_db.rmw import get_all_rmw_news
from extract_news_2_db.srst import get_all_srst_news
from extract_news_2_db.xhs import get_all_xhs_news
from extract_news_2_db.zgjy import get_all_zgjy_news

from tool_function import insert_into_db, get_now_date, get_html, get_rmw_bankuai_url, get_today_news_shixian, \
    get_all_news_shixian, get_today_rs_news_shixian, get_shengneidongxiang_shixian, get_seven_days_prior, \
    get_rensheyaowen_shixian, get_yvlunshengying_shixian, get_yewudongtai_shixian, get_today_news_non_rs_shixian, \
    get_keyword_shixian, get_latest_update_time_shixian, get_today_rs_news_other_laiyuan_shixian, clean_quotes, \
    setup_scheduler, setup_logging, fit_leader, log_extraction_detail, get_extraction_stats
from extract_news_2_db.zgldbzb import get_all_zgldbzb_news


# if __name__ == '__main__':
    # 获取时间信息
now_date, yearmonth, day, year, month = get_now_date()

# 中国劳动保障新闻网 https://www.clssn.com/index.shtml
# zgldbbzb_url_dict = {
#     '要闻': 'https://www.clssn.com/yw/zhyw/index.shtml',
#     '评论': 'https://www.clssn.com/yw/pl/index.shtml',
#     '就业创业': 'https://www.clssn.com/yw/jycy/index.shtml',
#     '社会保障': 'https://www.clssn.com/yw/shbz/index.shtml',
#     '职业技能': 'https://www.clssn.com/yw/zyjn/index.shtml',
#     '人力资源': 'https://www.clssn.com/yw/rlzy/index.shtml',
#     '劳动关系': 'https://www.clssn.com/yw/ldgx/index.shtml',
#     '政策解读': 'https://www.clssn.com/fw/zcjd/index.shtml',
#     '综合新闻': 'https://www.clssn.com/yw/zhxw/index.shtml'
# }
# zgldbzb_news_data = get_all_zgldbzb_news()
# insert_into_db(zgldbzb_news_data)


# 中国就业网 https://chinajob.mohrss.gov.cn/
# zgjy_url_dict = {
#     '就业服务': 'https://chinajob.mohrss.gov.cn/ywpd/jyfw/gzdt/df/',
#     '创新创业': 'https://chinajob.mohrss.gov.cn/ywpd/cxcy/gzdt/df/',
#     '培训鉴定': 'https://chinajob.mohrss.gov.cn/ywpd/pxjd/gzdt/df/',
#     '劳动关系': 'https://chinajob.mohrss.gov.cn/ywpd/ldgx/gzdt/df/',
#     '养老保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/ylbx/gzdt/',
#     '失业保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/gsbx/gzdt/',
#     '工伤保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/sybx/gzdt/',
#     '社会保障': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/gzdt/df/'
# }
# # zgjy_news_data = get_all_zgjy_news(zgjy_url_dict)
# insert_into_db(zgjy_news_data)


# 中国组织人事报新闻网 （反爬） https://www.zuzhirenshi.com/
# 'https://www.zuzhirenshi.com/innerpage/29632'  动态加载的新闻不太好爬，要试下别的方法


# 湖北省人力资源和社会保障厅 https://rst.hubei.gov.cn/
# srst_url_dict = {
#     '人社要闻': 'https://rst.hubei.gov.cn/bmdt/rsyw/',
#     '图片新闻': 'https://rst.hubei.gov.cn/bmdt/dtyw/tpxw/',
#     '省厅发布': 'https://rst.hubei.gov.cn/bmdt/dtyw/stfb/',
#     '工作动态': 'https://rst.hubei.gov.cn/bmdt/dtyw/gzdt/',
#     '媒体聚焦': 'https://rst.hubei.gov.cn/bmdt/dtyw/mtjj/'
# }
# srst_news_data = get_all_srst_news(srst_url_dict)
# insert_into_db(srst_news_data)


# 中国人力资源和社会保障部 (反爬) https://www.mohrss.gov.cn/


# 人民日报 https://paper.people.com.cn/rmrb/pc/layout/202507/24/node_01.html
# temp_url = 'https://paper.people.com.cn/rmrb/pc/layout/' + yearmonth + '/' + day + '/node_' + '01' + '.html'
#
# rmw_soup = get_html(temp_url)
# print(rmw_soup)
#
# # 循环抽取新闻
# rmw_url_dict = {}
# for item in rmw_soup.find_all('a', id='pageLink'):
#     banmian_name = item.text
#     banmian_link = item['href']
#     temp_url = 'https://paper.people.com.cn/rmrb/pc/layout/' + yearmonth + '/' + day + '/' + banmian_link
#     rmw_url_dict[banmian_name] = temp_url
rmw_url_dict = get_rmw_bankuai_url(yearmonth, day)
print(rmw_url_dict)
# rmw_news_data = get_all_rmw_news(rmw_url_dict, now_date)
# insert_into_db(rmw_news_data)


# 新华社(新华社) https://www.xinhuanet.com/
# xhs_url_dict = {
#     '时政': 'https://www.news.cn/politics/index.html',
#     '财经': 'https://www.news.cn/fortune/index.htm'
# }
# xhs_news_data = get_all_xhs_news(xhs_url_dict)
# insert_into_db(xhs_news_data)


# 经济日报 https://www.jingjiribao.cn/
# jjrb_url_dict = {
#     '经济日报主页': 'https://www.jingjiribao.cn/'
# }
# jjrb_news_data = get_all_jjrb_news(jjrb_url_dict)
# insert_into_db(jjrb_news_data)


# 经济时报、省党报、市党报、人社部和人社厅的评论员文章、全国性工作会议精神




# 运行fastapi
# parser = argparse.ArgumentParser(description="fastapi for dify")
# parser.add_argument("--host", type=str, default="127.0.0.1", help="主机地址")
# parser.add_argument("--port", type=int, default=4399, help="端口号")
# parser.add_argument("--ssl_keyfile", type=str, default=None, help="SSL 私钥文件路径")
# parser.add_argument("--ssl_certfile", type=str, default=None, help="SSL 证书文件路径")
zgldbzb_url_dict = {
    '要闻': 'https://www.clssn.com/yw/zhyw/index.shtml',
    '评论': 'https://www.clssn.com/yw/pl/index.shtml',
    '就业创业': 'https://www.clssn.com/yw/jycy/index.shtml',
    '社会保障': 'https://www.clssn.com/yw/shbz/index.shtml',
    '职业技能': 'https://www.clssn.com/yw/zyjn/index.shtml',
    '人力资源': 'https://www.clssn.com/yw/rlzy/index.shtml',
    '劳动关系': 'https://www.clssn.com/yw/ldgx/index.shtml',
    '政策解读': 'https://www.clssn.com/fw/zcjd/index.shtml',
    '综合新闻': 'https://www.clssn.com/yw/zhxw/index.shtml'}
# parser.add_argument("--zgldbzb_url_dict", type=dict,
#     default={
#     '要闻': 'https://www.clssn.com/yw/zhyw/index.shtml',
#     '评论': 'https://www.clssn.com/yw/pl/index.shtml',
#     '就业创业': 'https://www.clssn.com/yw/jycy/index.shtml',
#     '社会保障': 'https://www.clssn.com/yw/shbz/index.shtml',
#     '职业技能': 'https://www.clssn.com/yw/zyjn/index.shtml',
#     '人力资源': 'https://www.clssn.com/yw/rlzy/index.shtml',
#     '劳动关系': 'https://www.clssn.com/yw/ldgx/index.shtml',
#     '政策解读': 'https://www.clssn.com/fw/zcjd/index.shtml',
#     '综合新闻': 'https://www.clssn.com/yw/zhxw/index.shtml'}, help="")
zgjy_url_dict = {
    '就业服务': 'https://chinajob.mohrss.gov.cn/ywpd/jyfw/gzdt/df/',
    '创新创业': 'https://chinajob.mohrss.gov.cn/ywpd/cxcy/gzdt/df/',
    '培训鉴定': 'https://chinajob.mohrss.gov.cn/ywpd/pxjd/gzdt/df/',
    '劳动关系': 'https://chinajob.mohrss.gov.cn/ywpd/ldgx/gzdt/df/',
    '养老保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/ylbx/gzdt/',
    '失业保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/gsbx/gzdt/',
    '工伤保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/sybx/gzdt/',
    '社会保障': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/gzdt/df/'}
# parser.add_argument("--zgjy_url_dict", type=dict,
#     default={
#     '就业服务': 'https://chinajob.mohrss.gov.cn/ywpd/jyfw/gzdt/df/',
#     '创新创业': 'https://chinajob.mohrss.gov.cn/ywpd/cxcy/gzdt/df/',
#     '培训鉴定': 'https://chinajob.mohrss.gov.cn/ywpd/pxjd/gzdt/df/',
#     '劳动关系': 'https://chinajob.mohrss.gov.cn/ywpd/ldgx/gzdt/df/',
#     '养老保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/ylbx/gzdt/',
#     '失业保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/gsbx/gzdt/',
#     '工伤保险': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/sybx/gzdt/',
#     '社会保障': 'https://chinajob.mohrss.gov.cn/ywpd/shbz/gzdt/df/'}, help="")
srst_url_dict = {
    '人社要闻': 'https://rst.hubei.gov.cn/bmdt/rsyw/',
    '图片新闻': 'https://rst.hubei.gov.cn/bmdt/dtyw/tpxw/',
    '省厅发布': 'https://rst.hubei.gov.cn/bmdt/dtyw/stfb/',
    '工作动态': 'https://rst.hubei.gov.cn/bmdt/dtyw/gzdt/',
    '媒体聚焦': 'https://rst.hubei.gov.cn/bmdt/dtyw/mtjj/'}
# parser.add_argument("--srst_url_dict", type=dict,
#     default={
#     '人社要闻': 'https://rst.hubei.gov.cn/bmdt/rsyw/',
#     '图片新闻': 'https://rst.hubei.gov.cn/bmdt/dtyw/tpxw/',
#     '省厅发布': 'https://rst.hubei.gov.cn/bmdt/dtyw/stfb/',
#     '工作动态': 'https://rst.hubei.gov.cn/bmdt/dtyw/gzdt/',
#     '媒体聚焦': 'https://rst.hubei.gov.cn/bmdt/dtyw/mtjj/'}, help="")
xhs_url_dict = {
    '时政': 'https://www.news.cn/politics/index.html',
    '财经': 'https://www.news.cn/fortune/index.htm'
}
# parser.add_argument("--xhs_url_dict", type=dict, default={
#     '时政': 'https://www.news.cn/politics/index.html',
#     '财经': 'https://www.news.cn/fortune/index.htm'
# }, help="")
jjrb_url_dict = {
    '经济日报主页': 'https://www.jingjiribao.cn/'
}
# parser.add_argument("--jjrb_url_dict", type=dict, default={
#     '经济日报主页': 'https://www.jingjiribao.cn/'
# }, help="")
# args = parser.parse_args()





# 挂载路由
# mount_routes(app, now_date=now_date, zgldbzb_url_dict=args.zgldbzb_url_dict, zgjy_url_dict=args.zgjy_url_dict,
#     srst_url_dict=args.srst_url_dict, xhs_url_dict=args.xhs_url_dict, jjrb_url_dict=args.jjrb_url_dict,
#     rmw_url_dict=rmw_url_dict)

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("启动前执行")
    """应用启动时初始化日志和定时任务"""
    logger = setup_logging()
    scheduler = None

    try:
        scheduler = setup_scheduler(extract_news)
        logger.info("Scheduler started successfully")
    except Exception as e:
        logger.error(f"Failed to start scheduler: {str(e)}")

    yield
    print("关闭后执行")
    if scheduler:
        scheduler.shutdown(wait=False)
        logger.info("Scheduler shutdown")

app = FastAPI(lifespan=lifespan)


@app.get("/", tags=["欢迎"], summary="hello")
def add():
    return {"result": "hello!"}


@app.get("/hello", tags=["Math"], summary="测试带参数的api")
def hello(input_str: str):
    return {"result": f"hello {input_str}!"}


@app.get("/extract_news", tags=["爬取"], summary="爬取新闻并插入mysql数据库，根据url判断唯一性，不重复插入。")
async def extract_news():
    """逐个来源爬取并入库，精确记录各来源的获取量与新增量"""
    from datetime import datetime
    batch_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    sources = [
        ("中国劳动保障新闻网", lambda: get_all_zgldbzb_news(zgldbzb_url_dict)),
        ("中国就业网", lambda: get_all_zgjy_news(zgjy_url_dict)),
        ("省人社厅网站", lambda: get_all_srst_news(srst_url_dict)),
        ("人民日报", lambda: get_all_rmw_news(rmw_url_dict, now_date)),
        ("新华网", lambda: get_all_xhs_news(xhs_url_dict)),
    ]

    source_results = []
    exception_list = []
    exception_detail = ""
    total_inserted = 0

    for source_name, fetch_func in sources:
        try:
            data_dict = fetch_func()
            data_list = list(data_dict.values())
            fetched_count = len(data_list)

            if fetched_count > 0:
                _, _, inserted_count = insert_into_db(data_list)
            else:
                inserted_count = 0

            total_inserted += inserted_count
            log_extraction_detail(source_name, fetched_count, inserted_count, "success", "", batch_time)
            source_results.append({
                "source": source_name,
                "fetched": fetched_count,
                "inserted": inserted_count,
                "status": "success"
            })
        except Exception as e:
            error_msg = str(e)
            exception_value = f"获取{source_name}数据出错: {error_msg}"
            exception_list.append(exception_value)
            print(exception_value)
            log_extraction_detail(source_name, 0, 0, "failed", error_msg, batch_time)
            source_results.append({
                "source": source_name,
                "fetched": 0,
                "inserted": 0,
                "status": "failed",
                "error": error_msg
            })

    # 判断是否适合给领导看
    if total_inserted > 0:
        fit_leader(total_inserted)

    total_fetched = sum(s["fetched"] for s in source_results)
    result_str = f"尝试插入新闻数据 {total_fetched} 条，成功插入 {total_inserted} 条！"

    if exception_list:
        error_header = "\n\n====== 数据获取过程中出现以下问题 ======\n"
        error_details = "\n".join(exception_list)
        exception_detail = error_header + error_details

    return {"result": result_str, "exception": exception_detail, "details": source_results}



@app.get("/get_today_news", tags=["查询"], summary="从mysql查询当天的新闻数据")
async def get_today_news(news_count: int=30):
    """
    http://127.0.0.1:4399/get_today_news?news_count=10
    :param news_count:
    :return:
    """
    # await extract_news()
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    result, result_str = get_today_news_shixian(now_date, news_count)
    return {"result_str": result_str, "result": result}


@app.get("/get_today_non_rs_news", tags=["查询"], summary="从mysql查询当天的新闻数据")
async def get_today_non_rs_news(news_count: int=30):
    """
    http://127.0.0.1:4399/get_today_non_rs_news?news_count=10
    :param news_count:
    :return:
    """
    # await extract_news()
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    result, result_str = get_today_news_non_rs_shixian(now_date, news_count)
    return {"result_str": result_str, "result": result}


@app.get("/get_today_rs_news", tags=["查询"], summary="从mysql查询当天的人社新闻数据")
async def get_today_rs_news(news_count: int=30):
    """
    http://127.0.0.1:4399/get_today_rs_news?news_count=10
    :param news_count:
    :return:
    """
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    result, result_str = get_today_rs_news_shixian(now_date, news_count)
    return {"result_str": result_str, "result": result}



@app.get("/get_today_rs_news_other_laiyuan", tags=["查询"], summary="根据关键词查找新闻来源非人社类网站的人社新闻")
async def get_today_rs_news_other_laiyuan(news_count: int=30, keyword:str="社保"):
    """
    调用案例:
    http://127.0.0.1:4399/get_today_rs_news_other_laiyuan?keyword=人才&news_count=10
    支持各种引号调用（会自动处理）:
    http://127.0.0.1:4399/get_today_rs_news_other_laiyuan?keyword="人才"&news_count=10
    http://127.0.0.1:4399/get_today_rs_news_other_laiyuan?keyword='人才'&news_count=10
    http://127.0.0.1:4399/get_today_rs_news_other_laiyuan?keyword=“人才”&news_count=10
    :param news_count:
    :return:
    """
    # 清理关键词参数：去除首尾的引号
    # keyword = keyword.replace('“', '')
    # keyword = keyword.replace('”', '')
    # keyword = keyword.strip('"').strip("'").strip('“').strip('”')
    keyword = clean_quotes(keyword)

    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    result, result_str = get_today_rs_news_other_laiyuan_shixian(now_date, news_count, keyword)
    return {"result_str": result_str, "result": result}



@app.get("/get_rensheyaowen_news", tags=["查询"], summary="从mysql查询属于人社要闻的新闻数据，值查找近七天的。")
async def get_rensheyaowen_news(news_count: int=30):
    """
    http://127.0.0.1:4399/get_rensheyaowen_news?news_count=10
    :param news_count:
    :return:
    """
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    prior_data = get_seven_days_prior(now_date)
    result, result_str = get_rensheyaowen_shixian(now_date, prior_data, news_count)
    return {"result_str": result_str, "result": result}

@app.get("/get_yvlunshengying_news", tags=["查询"], summary="从mysql查询属于舆论声音的新闻数据，值查找近七天的。")
async def get_yvlunshengying_news(news_count: int=30):
    """
    http://127.0.0.1:4399/get_yvlunshengying_news?news_count=10
    :param news_count:
    :return:
    """
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    prior_data = get_seven_days_prior(now_date)
    result, result_str = get_yvlunshengying_shixian(now_date, prior_data, news_count)
    return {"result_str": result_str, "result": result}


@app.get("/get_shengneidongxiang_news", tags=["查询"], summary="从mysql查询属于省内动向的新闻数据，值查找近七天的。")
async def get_shengneidongxiang_news(news_count: int=30):
    """
    http://127.0.0.1:4399/get_shengneidongxiang_news?news_count=10
    :param news_count:
    :return:
    """
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    prior_data = get_seven_days_prior(now_date)
    result, result_str = get_shengneidongxiang_shixian(now_date, prior_data, news_count)
    return {"result_str": result_str, "result": result}


@app.get("/get_yewudongtai_news", tags=["查询"], summary="从mysql查询属于业务动态的新闻数据，值查找近七天的。")
async def get_yewudongtai_news(news_count: int=30):
    """
    调用案例:
    http://127.0.0.1:4399/get_yewudongtai_news?news_count=10
    支持各种引号调用（会自动处理）:
    http://127.0.0.1:4399/get_yewudongtai_news?news_count=10
    http://127.0.0.1:4399/get_yewudongtai_news?news_count=10
    http://127.0.0.1:4399/get_yewudongtai_news?news_count=10
    :param news_count:
    :return:
    """
    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    prior_data = get_seven_days_prior(now_date)
    result, result_str = get_yewudongtai_shixian(now_date, prior_data, news_count)
    return {"result_str": result_str, "result": result}


# @app.get("/get_keyword_news", tags=["查询"], summary="根据关键词查询新闻")
# async def get_keyword_news(keyword:str="就业", news_count: int=30):
#     """
#     调用案例:
#     http://127.0.0.1:4399/get_keyword_news?keyword=人才&news_count=10
#     :param keyword:
#     :param news_count:
#     :return:
#     """
#     # 获取时间信息
#     now_date, yearmonth, day, year, month = get_now_date()
#     prior_data = get_seven_days_prior(now_date)
#     result, result_str = get_keyword_shixian(now_date, prior_data, keyword, news_count)
#     return {"result_str": result_str, "result": result}


from fastapi import Query
import re


@app.get("/get_keyword_news", tags=["查询"], summary="根据关键词查询新闻")
async def get_keyword_news(
        keyword: str = Query("就业", description="搜索关键词，不需要引号"),
        news_count: int = Query(30, description="返回结果数量")
):
    """
    调用案例:
    http://127.0.0.1:4399/get_keyword_news?keyword=人才&news_count=10

    即使输入引号也能正确处理:
    http://127.0.0.1:4399/get_keyword_news?keyword="人才"&news_count=10
    """
    # 清理关键词参数：去除首尾的引号
    # keyword = keyword.strip('"').strip("'")
    keyword = clean_quotes(keyword)

    # 获取时间信息
    now_date, yearmonth, day, year, month = get_now_date()
    prior_data = get_seven_days_prior(now_date)

    # 使用清理后的关键词
    result, result_str = get_keyword_shixian(now_date, prior_data, keyword, news_count)

    return {"result_str": result_str, "result": result}



@app.get("/get_latest_update_time", tags=["查询"], summary="根据关键词查询新闻")
async def get_latest_update_time(news_count:int=1):
    """
    调用案例:http://127.0.0.1:4399/get_latest_update_time?news_count=10
    :param keyword:
    :param news_count:
    :return:
    """
    # 获取时间信息
    result, result_str = get_latest_update_time_shixian(news_count)
    return {"result_str": result_str, "result": result}

# 直接获取全库信息不安全
# @app.get("/get_all_news", tags=["查询"], summary="从mysql查询所有新闻数据")
# def get_all_news():
#     # 获取时间信息
#     result, result_str = get_all_news_shixian()
#     return {"result_str": result_str, "result": result}



@app.get("/dashboard", response_class=HTMLResponse, tags=["监控"], summary="数据采集监控仪表盘")
async def dashboard():
    """返回数据采集监控台的 HTML 页面"""
    dashboard_path = os.path.join(os.path.dirname(__file__), "static", "dashboard.html")
    with open(dashboard_path, "r", encoding="utf-8") as f:
        return f.read()


@app.get("/api/stats", tags=["监控"], summary="获取各来源抽取统计数据")
async def api_stats(page: int = 1, size: int = 20, sort_by: str = "batch_time", order: str = "desc"):
    """供仪表盘调用的 JSON 数据接口。支持批次历史分页、排序。
    参数:
        page: 批次历史页码（从1开始）
        size: 每页条数（默认20）
        sort_by: 排序字段（batch_time/total_fetched/total_inserted/source_count）
        order: asc 或 desc
    """
    return get_extraction_stats(page=page, size=size, sort_by=sort_by, order=order)


# 启动服务
# uvicorn.run(app, host='127.0.0.1', port=4399)
# run_server(app, host=args.host, port=args.port, ssl_keyfile=args.ssl_keyfile, ssl_certfile=args.ssl_certfile)




