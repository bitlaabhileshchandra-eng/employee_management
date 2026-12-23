# # # from fastapi import FastAPI

# # # app = FastAPI()

# # # @app.post("/")
# # # def home():
# # #     return {"message": "Hello d27 d28"}






# # # fastapi ->framework ->architechture  ->Application server 

# # # uvicorn -> web server 





# # # venv -> to seperate the project dependencies 

# # # install -> FastAPI ,uvicorn 




# # from fastapi import FastAPI 
# # from data import students_data


# # app=FastAPI()


# # # @app.get("/")
# # # def welcome():
# # #     return "welcome to the class"
# # # @app.get("/welcome/")  #defaultendpoint
# # # def default():
# # #     return {"data":"welcome to the app"}

# # # @app.get("/students/")
# # # def all_students():
# # #     return {"data":students_data}



# # @app.get("/students/{stu_id}")
# # def get_by_id(stu_id:int): 
# #     exist=False
# #     for stu in students_data:
# #         if stu["id"]==stu_id:
# #             exist=True
# #             return {"data":stu}
# #     if exist==False:
# #         return {"data":"student not found!!"}
    




# # # @app.get("/students/")
# # # def students(id:int|None):
# # #     return {"data":id}


# from fastapi import FastAPI

# from data import students_data

# from schema import Student_model


# app=FastAPI()


# #endpoints 

# #default 

# @app.get("/")
# def default():
#     return {"msg":"server is running!!"}


# #get 
# @app.get("/students")
# def all_students():
#     return {"data":students_data}



# #post 
# @app.post("/add_student/")
# def add_student(stu_data:Student_model):
#     students_data.append(stu_data)
#     return {"new_data":stu_data}
    



# #delete 
# @app.delete("/delete_student/{id}")
# def delete_stu(id:int):
#     for stu in students_data:
#         if stu["id"]==id:
#             students_data.pop(students_data.index(stu))       
#     return {"msg":"student deleted!!"}

# #patch
# @app.patch("/update_student/")  #1 anu 
# def update_stu(new_data:Student_model):
#     new_data=dict(new_data)
#     for stu in students_data:
#         if stu["id"]==new_data["id"]:
#             stu["name"]=new_data["name"]
#     return {"msg":"student updated!!"}

























####################################################################################




# from fastapi import FastAPI 

# from db import connection

# from schema import Employee_model,Update_Employee

# app=FastAPI()

# @app.get("/")   #http://127.0.0.1:8000 -> base url
# def default():
#     return {"msg":"WELCOME TO EMPLOYEE MANAGEMENT APP!!"}



# #GET 
# @app.get("/all_employees/")
# def all_emp():
#     cursor=connection.cursor()
#     cursor.execute("select * from employees")
#     data=cursor.fetchall()
#     cursor.close()
#     connection.close()
#     return {"employees":data} # response


# #POST
# @app.post("/add_emp/")
# def add_employee(emp:Employee_model):
#     emp=dict(emp)   #converting the json data to python object
#     cursor=connection.cursor()
#     cursor.execute("insert into employees values(%s,%s,%s,%s,%s)",[emp["emp_id"],emp["name"],emp["department"],emp["salary"],emp["mob"]])
#     connection.commit()
#     cursor.close()
#     connection.close()
#     return {"msg":"emp created","data":emp}



# #UPDATE

# @app.patch("/update_emp/")
# def update_emp(emp:Update_Employee):
#     emp=dict(emp)
#     cursor=connection.cursor()
#     cursor.execute("update employees set salary=%s where mob=%s",[emp["salary"],emp["mob"]])
#     connection.commit()
#     cursor.close()
#     connection.close()
#     return {"msg":"emp updated"}


# #DELETE 
# @app.delete("/delete_emp/{mob}")
# def delete_emp(mob:str):
#     cursor=connection.cursor()
#     cursor.execute("delete from employees where mob=%s",[mob])
#     connection.commit()
#     cursor.close()
#     connection.close()
#     return {"msg":"emp deleted"}










from fastapi import FastAPI, HTTPException

from db import connection
from schema import Employee_model, Update_Employee

app = FastAPI()


# HOME
@app.get("/")
def default():
    return {"msg": "WELCOME TO EMPLOYEE MANAGEMENT APP!!"}


# GET ALL EMPLOYEES
@app.get("/all_employees/")
def all_emp():

    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM employees")
        data = cursor.fetchall()

        return {"employees": data}

    finally:
        cursor.close()


# ADD EMPLOYEE
@app.post("/add_emp/")
def add_employee(emp: Employee_model):

    emp = emp.model_dump()

    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO employees
            (emp_id, name, department, salary, mob)
            VALUES (%s, %s, %s, %s, %s)
            """,
            [
                emp["emp_id"],
                emp["name"],
                emp["department"],
                emp["salary"],
                emp["mob"]
            ]
        )

        connection.commit()

        return {
            "msg": "emp created",
            "data": emp
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


# UPDATE EMPLOYEE
@app.patch("/update_emp/")
def update_emp(emp: Update_Employee):

    emp = emp.model_dump()

    cursor = connection.cursor()

    try:
        cursor.execute(
            "UPDATE employees SET salary=%s WHERE mob=%s",
            [emp["salary"], emp["mob"]]
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.commit()

        return {"msg": "emp updated"}

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()


# DELETE EMPLOYEE
@app.delete("/delete_emp/{mob}")
def delete_emp(mob: str):

    cursor = connection.cursor()

    try:
        cursor.execute(
            "DELETE FROM employees WHERE mob=%s",
            [mob]
        )

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        connection.commit()

        return {"msg": "emp deleted"}

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
