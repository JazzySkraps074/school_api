# School API Design Reflection

Repository Link: https://github.com/JazzySkraps074/school_api

## Client-Server Architecture Reflection
In the school API, the client is the web browser page at `\docs`, which sends HTTP requests to the server, which is the FastAPI app served by Uvicorn that receives the request from a client. Overall, the relationship between the two is a round trip between the client and server, both with their own responsibilities, which has a cycle of the client sending requests, which is received by the server to come up with a response to send back to the client.

In the case where a change needs to be made with either the client or server, one possible option is replacing the `\docs` browser page client with a mobile app, which would make the architecture still easy to design due to the server staying the same overall.

An example I have found in the code for the client and server being more tightly coupled than they should be is with one of my integration tests:
```bash
def test_list_courses_returns_courses(client):
    response = client.get("/courses")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["code"] == "BIO101"
    assert data[1]["code"] == "MATH101"
```
The test above checks whether `/courses` returns all courses when a `GET` request is made to the server. How it shows the client and server are tightly coupled, is that it always expects `/courses` to return exactly two courses in a specific order, therefore making the client depend on the server's sample data and its order to pass. To mend this, a client should rather identify courses by their fields and IDs, rather than a particular order set in the test.


## Service Decomposition
The backend of this API is broken up into several parts, each with their own functions: routers, schemas, and services. 
| Module | Function |
| --- | --- |
| Routers | Contains the endpoints used to create, retrieve, update, and delete Courses and Offerings |
| Schemas | Contains the logic that defines the API's data contracts, and show how Courses and Offerings should be formatted when they are created or updated |
| Services | Contains classes that implement application business rules and work alongside the routers |

I designed the parts like this, as each of these modules performs a different function that works with the others while keeping the code in their files easily readable to humans.

The service and router functions could have gone in one file, but separating them, in my mind, was essential in dividing the modules of the API based on their function, while also keeping the amount of code in each file manageable. 

These modules are also separated based on whether it is used for Courses or Offerings for the sake of clarity and keeping the number of lines in each router, schema, and service file manageable, like with separating by module.


## State Management: Stateful vs. Stateless API Design
In this project, request handling aided by the routers is stateless, since no memory needs to be kept of previous requests after a new one is made. However, `app/storage.py` contains records of Courses and Offerings stored in the API, that keep their state while the server is running, but changes are not carried over once connection to the server ends and is restarted back up. 

Overall, the request handling of Courses and Offerings is stateless, while the Course and Offering records stored in memory are stateful while the server connection lasts.


## REST API & Resource Design
In this project, the core resources are Courses and Offerings, with each Course having its own set of Offerings. The URLs are listed below, with respective operations and status codes: 

| Method | Path | Operation | Successful status |
|---|---|---|---|
| `GET` | `/` | API introduction (public) | `200` |
| `GET` | `/health` | Health check (public) | `200` |
| `GET` | `/courses` | List Courses | `200` |
| `GET` | `/courses/{course_id}` | Get one Course | `200` |
| `POST` | `/courses` | Create a Course | `201` |
| `PUT` | `/courses/{course_id}` | Replace a Course | `200` |
| `DELETE` | `/courses/{course_id}` | Delete a Course | `204` |
| `GET` | `/offerings` | List Offerings | `200` |
| `GET` | `/offerings/{offering_id}` | Get one Offering | `200` |
| `POST` | `/offerings` | Create an Offering | `201` |
| `PUT` | `/offerings/{offering_id}` | Replace an Offering | `200` |
| `DELETE` | `/offerings/{offering_id}` | Delete an Offering | `204` |
| `GET` | `/courses/{course_id}/offerings` | List a Course's Offerings | `200` |

My reason for designing the resources this way, is to demonstrate all the main REST API routes that can be used in a request: `GET`, `PUT`, `POST`, `DELETE`, both for making a request for all resources or a single one in the API. It is also possible to view the Offerings of each Course. 

However, while these URLs work, I would want to redesign the `/offerings/{offering_id}` route to make the URL of an individual offering show which course it belongs to, thus making the relationship between courses and offerings clearer.

Because of this design I came up with, there are no significant departures from REST conventions, and I believe it was the right call because the API is able to request and receive responses properly even without any unique differences from typical REST API design.


## HTTP Methods, CRUD & Response Design
As shown in the table from the above session, CRUD operations are present in this API, following the usual conventions, with `GET` reading one or many courses or offerings, `PUT` creating one, `POST` updating one, and `DELETE` removing one or many courses or offerings.

How the API distinguishes between success and failure is quite simple, using status codes to indicate either success or failure. For instance, `GET /courses/{course_id}` returns `200` to indicate a success with data. If it were to fail, however, due to the client sending a course ID that does not exist, would return `404`, due to the requested course being missing, or in this case, nonexistent, to the server. Other examples include validation errors in a `PUT` or `POST` request returns `422`, and `DELETE /courses/{course_id}` while a course still has offerings returns `409`.


## API Specification & Documentation
In this project, there are 3 forms of documentation generated by FastAPI:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- OpenAPI JSON: http://localhost:8000/openapi.json

Swagger UI enables clients to send requests while also being able to view the contract. However, ReDoc is read-only, but the reference to the contract is cleaner. OpenAPI JSON is used to inspect the machine-readable source document in the API. All these were generated by the API, while I maintained the README. The API specification I am most proud of is the docs for the routes of both the courses and offerings. To use an example, POST /offerings in particular is one spec I am happy with, as shown below:

![FastAPI documentation showing POST /offerings request fields](docs/images/post-offerings-docs1.png)

![FastAPI documentation showing POST /offerings responses](docs/images/post-offerings-docs2.png)

From the images above, the client can learn which fields to send in a request (`course_id`, `term`, `year`, `instructor`), and what response code to expect back after the server receives the request.

However, while `\docs` fulfills its purpose in the API, there are some minor discrepancies between documentation information and actual behavior. For example, in `DELETE /course/{course_id}`, `\docs` documents 204 when a course is successfully deleted, but does not show the error codes `409` when a course still has offerings, or `404` if the course does not exist from the actual behavior of the route. This was a known gap and to close it, I would document the error responses in the route's decorator and test them in the conformance test. The documentation gap is shown below:

![FastAPI documentation showing DELETE /courses responses](docs/images/delete_courses-docs.png)


## Synchronous vs. Asynchronous API Design
School API only uses synchronous API design, due to being simpler to work with and build endpoints and routes for. An example of such is with `GET/courses`, which uses `def` for its methods, as well as reads from an in-memory list. However, if I were to add or change a part of my design that should-be-async in the future, I could change `GET /courses/{course_id}/offerings`, for instance. The change would make it become `async def`, and therefore, would make waiting for a response from another HTTP service 
more efficient.

In contrast, there are also some risks when calling a synchronous database inside an async route, such as the server being blocked while waiting to receive a request. Since everything in this API is async, one way of making it useful if it were added is adding an async database driver, or calling an external system to check schedules.


## API Testing & Conformance
The API uses integration testing, which involves using TestClient to exercise API routes. I went for integration testing because it showcases how well the routers, services, repositories, and databases in the API work with each other, as opposed to unit tests which only involve one service layer and how it works in isolation. 

With the conformance test, I designed it as a way of verifying the OpenAPI contract for the API and for checking the paths and methods of the API, such as `GET` and `DELETE`, and making sure they accurately follow the description applied to them. It works by getting the route definitions from paths, a URL route in the API that enables the endpoints in the routers for Courses and Offerings each to be checked.

One of the bugs caught and checked by the integration tests involved a test that prevented courses from being deleted if there were still offerings. The specific bug in the code was one where the error status code `409` would not display after attempting to delete a course with offerings and a course is successfully deleted when it should not be. Therefore, implementation of this test allowed me to fix that bug in the router in `app/routers/course.py`.


## Real-World Grounding & Lessons Learned
One real-life concern addressed in this project is data integrity, specifically involving the rule set by sending the request `DELETE /courses`, that being status code `409 Conflict` being returned if a course is attempted to be deleted while still having offerings. Data integrity is shown here, since the offerings of a course are what keeps them organized, since offerings without a parent course would point to a nonexistent course, which could cause confusion in enrollment and scheduling in a school system.

If I were to rebuild the API layer today, I would want to include more features, such as authentication and authorization, asynchronous functionality, and error and exception handling, in order to have the code be more complete and function properly as a useful, real life product.

I have used AI tools, primarily ChatGPT and Codex, to help break down the project into manageable tasks and to provide drafts of code for me to build on and improve. An example is with the integration tests, where I had the AI generate a rough draft of the first couple of tests in `tests/integration/test_courses.py`, then I looked through the generated code, cleaned up any mistakes or discrepancies in the code, and used it as a blue print to build all the other tests in `tests/integration/test_courses.py` and `tests/integration/test_offerings.py`. Overall, I used AI tools to help build the code, but not using the exact output as the code in the project.
