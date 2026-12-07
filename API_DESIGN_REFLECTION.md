# School API Design Reflection

Repository Link: https://github.com/JazzySkraps074/school_api

## Client-Server Architecture Reflection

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
In this project, request handling aided by the routers is stateless, since no memory needs to be kept of previous requests after a new one is made. However, ```app/storage.py``` contains records of Courses and Offerings stored in the API, that keep their state while the server is running, but changes are not carried over once connection to the server ends and is restarted back up. 

Overall, the request handling of Courses and Offerings is stateless, while the Course and Offering records stored in memory are stateful while the server connection lasts.

## REST API & Resource Design

## HTTP Methods, CRUD & Response Design

## API Specification & Documentation

## Synchronous vs. Asynchronous API Design

## API Testing & Conformance
The API uses integration testing, which involves using TestClient to exercise API routes. I went for integration testing because it showcases how well the routers, services, repositories, and databases in the API work with each other, as opposed to unit tests which only involve one service layer and how it works in isolation. 

With the conformance test, I designed it as a way of verifying the OpenAPI contract for the API and for checking the paths and methods of the API, such as ```GET``` and ```DELETE```, and making sure they accurately follow the description applied to them. It works by getting the route definitions from paths, a URL route in the API that enables the endpoints in the routers for Courses and Offerings each to be checked.

One of the bugs caught and checked by the integration tests involved a test that prevented courses from being deleted if there were still offerings. The specific bug in the code was one where the error status code ```409``` would not display after attempting to delete a course with offerings and a course is successfully deleted when it should not be. Therefore, implementation of this test allowed me to fix that bug in the router in ```app/routers/course.py```

## Real-World Grounding & Lessons Learned
