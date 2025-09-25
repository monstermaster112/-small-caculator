def calculate():
    try:
        #获取用户输入
        num1 = float(input("请输入第一个数字"))
        operator = input("请输入运算字符（+,-,*,/)")
        num2 = float(input("请输入第二个数字："))

        if operator  == '+':
            result =num1 + num2
        elif operator == '-':
            result =num1 - num2
        elif operator == '*':
            result =num1 * num2
        elif operator == '/' and num2 == 0:
            if num1 > 0:
                result = float('inf')
            elif num1 < 0:                result = float('-inf')
            else:
                result = float('nan')
        else:
            return"无效运算!" 
        return f"结果：{result:.2f}"       
    except ValueError as e:
        return f"输入错误: {e}"
    except Exception:
        return "发生未知错误！"
    
    
print(calculate())
input("按回车键推出...")