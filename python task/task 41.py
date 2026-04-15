student_data={
    "diya@gmail.com" : ["diya","1234","data_science",[124,145,150]],
    "riya@gmail.com" : ["riya","2345","digital_marketing",[90,120,134]],
    "priya@gmail.com": ["priya","34567","data_analytics",[100,123,106]],
    
}
total=0
for k,v in student_data.items():
    print(k,"-->",v)
    if type(v)==list:
        for i in v:
            marks=v[3]
            total=sum(marks)
        print(total)









# student_data={
#     "name" : "nandini",
#     "c_no" : "12345",
#     "marks": [123,20,30],
#     "total": "0"

# }
# total=0
# for k,v in student_data.items():
#     print(k,"-->",v)
#     if type(v)==list:
#         for i in v:
#             total+=i
#         print(total)
