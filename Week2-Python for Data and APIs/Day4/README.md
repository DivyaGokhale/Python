Monolithic Architecture- Frontend and Backend are tightly coupled - entire project in a single folder.

Decoupling - Seperate frontend and backend software applications

API- endpoints (special functions that can be accessed publicly)
Solved the problem of sharing the data publicly
Backend is accessed via API endpoints.
Communication follows HTTP Protocol

# Frontend <-> Api <-> Backend <-> Database
frontend <- api  
        (json) - universal data format

different frontend - single backend and database for android app,ios app and website

# API-ML Perspective - Model instead of Database 

# FastAPI-web framework for building apis with python
built on the top of libraries - Pydantic and Starlette
i)role of Starlette - manages how API receives requests and responds to them
ii)role of Pydantic - checks data coming into the API is correct and in right format

- uvicorn: development server that follows ASGI(Asynchronous Server Gateway Interface) Standards 

Components-
- Code of API 
- Web Server (listens to requests)

                                        (Server Gateway Interface)
# User Request - HTTP Request - [Web server - SGI - API Code]
                                    (2-way communication)

SGI-converts http request to python understandable code and back

1. fast to run - ASGI

2. fast to code - (data validation),(interactive documentation), (OAuth,JWT,SQLALchemy Integration)


# Path() provides metadata,validation rules and hints for path parameters
le,ge,min_length,max_length

HTTP Methods : get,put,post,delete,patch

HTTP Status Code-
- 2xx - Successful
# 200 OK ,201 Created,204 Success but no data returned
- 3xx - Redirection
- 4xx - Client Error
# 400 Bad request,401 Unauthorized,402 Forbidden,404 Not Found
- 5xx - Server Error
# 500 Internal Server Error,502 Bad Gateway,503 Service Unavailable

HTTPException - Inbuilt exception that returns Custom HTTP Error Response

- Path parameters - dynamic segments 

- Query parameters - optional key-value pairs appended to the end of url in a http request used for filtering,sorting,searching without altering the endpoint path