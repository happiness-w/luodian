print("以下价格均为人民币元")
print("螺钿活动单人成本为2.1")
while True:
    import math
    cost=2.1
    price=float(input("请输入预设的螺钿活动单人价格："))
    profit=price-cost
    print("螺钿活动单人利润为：",f"{profit:.2f}")
    people=int(input("请输入本次活动需要的人工数："))
    wage=int(input("请输入本次活动人工的每小时工资："))
    hour=int(input("请输入本次活动人工需要工作的小时数："))
    expense=people*wage*hour
    person=math.ceil(expense/profit)
    print("达到break-even point盈亏平衡点至少需要参与活动的人数：",person)
    print("此后每增加一个人参加活动都能够获得利润",f"{profit:.2f}","元")
