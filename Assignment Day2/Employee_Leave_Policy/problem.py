'''Create a program to build rest pi using python ,fastapi, sqlalchemy, pydantic, 
modular programming, crud operations, and exeception handling.

Scenario : An hr department wants an application to manage employee leave applications and approval status.

the field should be: 

field                                        datatype
leaveid                                      integer, primary key
employee name                                string
department                                   string
leave type                                   string
number of days                               integer
approval status                              status

required api's:

method                          endpoint                      requirement
post                            /leaves                       apply for leaves
get                             /leaves                       retrieve all leave requests
get                             /leave{id}                    retrieve leave by id
put                             /leave{id}                    update leave approval status
delete                          /leaves{id}                   delete a leave request


Validation and exception handling: leave days must be between 1 and 30. approval status must be pending, approved 
or rejected. 
return Http 404 for invalid leave id.

additional task: retrieve all pending leave requests.

'''