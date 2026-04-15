emp_data={
    "divya@gmail.com":{"name":"Divya","age":20,"incentive":[120,2300,3000],"salary":20000,"city":"Ahmedabad"},
    "riya@gmail.com":{"name":"Riya","age":21,"incentive":[100,1300,2800],"salary":10000,"city":"Baroda"},
    "priya@gmail.com":{"name":"Priya","age":22,"incentive":[120,1000,2000],"salary":15000,"city":"Ahmedabad"},

}

total_incentive=0
for k,v in emp_data.items():
    print(k,"-->",v)
    if type(v)==list:
        for i in v:
            marks=v[2]
            total_incentive=sum(marks)
        print(total_incentive)
emp_data["inctotal"]=total_incentive
emp_data["totalsalary"]=emp_data["salary"]+emp_data["inctotal"]
print(emp_data)      




# emp_data={
#     "name":"divya",
#     "age":20,
#     "incentive":[120,2300,3000],
#     "salary":23000
# }
# total_incentive=0
# for k,v in emp_data.items():
#     if type(v)==list:
#         for i in v:
#             total_incentive+=i

# emp_data["inctotal"]=total_incentive
# emp_data["totalsalary"]=emp_data["salary"]+emp_data["inctotal"]
# print(emp_data)      