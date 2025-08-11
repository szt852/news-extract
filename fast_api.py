# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
#
# from extract_news_2_db.jjrb import get_all_jjrb_news
# from extract_news_2_db.rmw import get_all_rmw_news
# from extract_news_2_db.srst import get_all_srst_news
# from extract_news_2_db.xhs import get_all_xhs_news
# from extract_news_2_db.zgjy import get_all_zgjy_news
# from extract_news_2_db.zgldbzb import get_all_zgldbzb_news
# from tool_function import insert_into_db, get_now_date, get_today_news_shixian, get_all_news_shixian
#
# import uvicorn
# # APP_VERSION = "v1.0.0"
# ENABLE_CORS = True
#
#
# def add_numbers(a: int, b: int) -> int:
#     return a + b
#
#
#
#
# def create_app() -> FastAPI:
#     """
#     创建 FastAPI 应用实例
#     """
#     app = FastAPI(
#         title="Example API Server",
#         # version=APP_VERSION,
#         description="这是一个示例服务，包含简单的数学操作 API",
#     )
#
#     # 启用跨域支持（CORS），允许所有来源
#     if ENABLE_CORS:
#         app.add_middleware(
#             CORSMiddleware,
#             allow_origins=["*"],
#             allow_credentials=True,
#             allow_methods=["*"],
#             allow_headers=["*"],
#         )
#
#     return app
#
#
#
#
#
# def mount_routes(app: FastAPI,now_date, zgldbzb_url_dict, zgjy_url_dict, srst_url_dict, xhs_url_dict, jjrb_url_dict, rmw_url_dict):
#     """
#     挂载路由
#     """
#
#     @app.get("/", tags=["欢迎"], summary="hello")
#     def add():
#         """
#         GET 请求：通过查询参数计算两数之和
#         """
#         return {"result": "hello!"}
#
#     # @app.get("/add", tags=["Math"], summary="两数相加")
#     # def add(a: int, b: int):
#     #     """
#     #     GET 请求：通过查询参数计算两数之和
#     #     """
#     #     return {"result": add_numbers(a, b)}
#     #
#     # @app.post("/add", tags=["Math"], summary="两数相加（POST 请求）")
#     # def add_post(data: dict):
#     #     """
#     #     POST 请求：通过请求体计算两数之和
#     #     """
#     #     a = data.get("a")
#     #     b = data.get("b")
#     #     return {"result": add_numbers(a, b)}
#
#     @app.get("/extract_news", tags=["爬取"], summary="爬取新闻并插入mysql数据库，根据url判断唯一性，不重复插入。")
#     def extract_news():
#         # 获取各渠道数据
#         all_news_data = []
#
#         # 获取并添加各渠道数据
#         all_news_data.extend(get_all_zgldbzb_news(zgldbzb_url_dict).values())
#         all_news_data.extend(get_all_zgjy_news(zgjy_url_dict).values())
#         all_news_data.extend(get_all_srst_news(srst_url_dict).values())
#         all_news_data.extend(get_all_rmw_news(rmw_url_dict, now_date).values())
#         all_news_data.extend(get_all_xhs_news(xhs_url_dict).values())
#         all_news_data.extend(get_all_jjrb_news(jjrb_url_dict).values())
#
#         # 一次性插入所有数据
#         result_str = insert_into_db(all_news_data)
#
#         return {"result": result_str}
#
#
#         # zgldbzb_news_data = get_all_zgldbzb_news(zgldbzb_url_dict)
#         # zgjy_news_data = get_all_zgjy_news(zgjy_url_dict)
#         # srst_news_data = get_all_srst_news(srst_url_dict)
#         # rmw_news_data = get_all_rmw_news(rmw_url_dict, now_date)
#         # xhs_news_data = get_all_xhs_news(xhs_url_dict)
#         # jjrb_news_data = get_all_jjrb_news(jjrb_url_dict)
#
#
#
#
#
#         # 待修改
#         # merged_dict = {**zgldbzb_news_data, **zgjy_news_data}
#         # result_str = insert_into_db(merged_dict)
#         # result_str = insert_into_db(zgldbzb_news_data)
#         # result_str = insert_into_db(zgjy_news_data)
#         # result_str = insert_into_db(srst_news_data)
#         # result_str = insert_into_db(rmw_news_data)
#         # result_str = insert_into_db(xhs_news_data)
#         # result_str = insert_into_db(jjrb_news_data)
#         # return {"result": result_str}
#
#     # @app.post("/extract_news", tags=["爬取"], summary="爬取新闻并插入mysql数据库，根据url判断唯一性，不重复插入。")
#     # def extract_news_post():
#     #     zgldbzb_news_data = get_all_zgldbzb_news()
#     #     result_str = insert_into_db(zgldbzb_news_data)
#     #     return {"result": result_str}
#
#     @app.get("/get_today_news", tags=["查询"], summary="从mysql查询当天的新闻数据")
#     def get_today_news():
#         # 获取时间信息
#         now_date, yearmonth, day, year, month = get_now_date()
#         result, result_str = get_today_news_shixian(now_date)
#         return {"result_str": result_str,"result": result}
#
#     @app.get("/get_all_news", tags=["查询"], summary="从mysql查询所有新闻数据")
#     def get_all_news():
#         # 获取时间信息
#         result, result_str = get_all_news_shixian()
#         return {"result_str": result_str,"result": result}
#
#
#
#
#
# def run_server(app: FastAPI, host: str = "127.0.0.1", port: int = 4399, **kwargs):
#     """
#     启动 FastAPI 服务
#     """
#     if kwargs.get("ssl_keyfile") and kwargs.get("ssl_certfile"):
#         uvicorn.run(
#             app,
#             host=host,
#             port=port,
#             ssl_keyfile=kwargs.get("ssl_keyfile"),
#             ssl_certfile=kwargs.get("ssl_certfile"),
#         )
#     else:
#         uvicorn.run(app, host=host, port=port)
