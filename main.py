import json
import argparse
def create_file(file_content,file_name):
    file = open(f"{file_name}.js","w")
    for cnt in file_content:
        file.write(cnt)
    return file

def handler(jsonCont):
    if jsonCont is None:
        return ""
    
    if isinstance(jsonCont, dict):
        node_type = jsonCont.get("type")
        
        match node_type:
            case "ExpressionStatement":
                return handler(jsonCont.get("expression"))
            
            case "BinaryExpression":
                left = handler(jsonCont.get("left"))
                operator = jsonCont.get("operator")
                right = handler(jsonCont.get("right"))
                return f"({left} {operator} {right})"
            case "UnaryExpression":
                operator = jsonCont.get("operator")
                argument = handler(jsonCont.get("argument"))
                prefix = jsonCont.get("prefix", True)
                if prefix:
                    return f"{operator}{argument}"
                else:
                    return f"{argument}{operator}"
            case "CallExpression":
                id_name = handler(jsonCont.get("callee")) 
                arguments = jsonCont.get("arguments", [])
                args = []
                for arg in arguments:
                    args.append(handler(arg))
                return f'{id_name}({", ".join(args)})'

            case "UpdateExpression":
                op = jsonCont.get("operator")
                arg = handler(jsonCont.get("argument"))
                prefix = jsonCont.get("prefix", False)
                if prefix:
                    return f'{op}{arg}'
                else:
                    return f'{arg}{op}'
            
            case "BlockStatement":
                body = jsonCont.get("body", [])
                res = []
                for s in body:
                    stmt_result = handler(s)
                    if stmt_result:  # Only add non-empty results
                        res.append("    " + stmt_result)
                if res:
                    return "{\n" + "\n".join(res) + "\n}"
                return "{};"
            
            case "NumericLiteral":
                return str(jsonCont.get("value"))
            
            case "Identifier":
                return jsonCont.get("name")
            
            case "StringLiteral":
                return f'"{jsonCont.get("value")}"'
            
            case "VariableDeclaration":
                declarations = jsonCont.get("declarations", [])
                decl_strings = []
                for decl in declarations:
                    decl_strings.append(handler(decl))
                return f"var {', '.join(decl_strings)}"
            
            case "VariableDeclarator":
                id_part = handler(jsonCont.get("id"))
                init_part = handler(jsonCont.get("init"))
                if init_part:
                    return f"{id_part} = {init_part}"
                else:
                    return f"{id_part}" 
            
            case "NullLiteral":
                return "null"
            
            case "WhileStatement":
                test = handler(jsonCont.get("test"))
                body = handler(jsonCont.get("body"))
                return f"while ({test}) {body}"
            
            case "IfStatement":
                test = handler(jsonCont.get("test"))
                consequent = handler(jsonCont.get("consequent"))
                alternate = jsonCont.get("alternate")
                if alternate:
                    return f"if ({test}) {consequent} else {handler(alternate)}"
                return f"if ({test}) {consequent}"

            case "ForStatement":
                init = handler(jsonCont.get("init"))
                test = handler(jsonCont.get("test"))
                update = handler(jsonCont.get("update"))
                body = handler(jsonCont.get("body"))
                return f"for ({init if init else ''}; {test if test else ''}; {update if update else ''}) {body}"

            case "FunctionDeclaration":
                id_name = handler(jsonCont.get("id"))
                params = [handler(p) for p in jsonCont.get("params", [])]
                body = handler(jsonCont.get("body"))
                return f"function {id_name}({', '.join(params)}) {body}"

            case "AssignmentExpression":
                left = handler(jsonCont.get("left"))
                operator = jsonCont.get("operator")
                right = handler(jsonCont.get("right"))
                return f"{left} {operator} {right}"
            
            case "BreakStatement":
                return "break;"
            
            case "ContinueStatement":
                return "continue;"
            
            case "EmptyStatement":
                return ""
            case "ReturnStatement":
                argument = jsonCont.get("argument")
                if argument:
                    return f"return {handler(argument)};"
                return "return;"
            case "BooleanLiteral":
                value = jsonCont.get("value")
                return "true" if value else "false"
            case "MemberExpression":
                obj = handler(jsonCont.get("object"))
                prop = handler(jsonCont.get("property"))
                computed = jsonCont.get("computed", False)
                if computed:
                    return f'{obj}[{prop}]'
                else:
                    return f'{obj}.{prop}'
            case "LogicalExpression":
                left = handler(jsonCont.get("left"))
                operator = jsonCont.get("operator")
                right = handler(jsonCont.get("right"))
                return f"({left} {operator} {right})"
            case "ObjectExpression":
                properties = jsonCont.get("properties", [])
                if not properties:
                    return "{}"
                prop_strings = []
                for prop in properties:
                    prop_strings.append(handler(prop))
                return "{ " + ", ".join(prop_strings) + " }"
            case "ObjectProperty":
                key = handler(jsonCont.get("key"))
                value = handler(jsonCont.get("value"))
                shorthand = jsonCont.get("shorthand", False)
                if shorthand:
                    return key
                return f"{key}: {value}"
            case "SwitchStatement":
                discriminant = handler(jsonCont.get("discriminant"))
                cases = jsonCont.get("cases", [])
                case_strings = []
                for case in cases:
                    case_strings.append(handler(case))
                cases_body = "\n".join(case_strings)
                return f"switch ({discriminant}) {{\n{cases_body}\n}}"           
            case "SwitchCase":
                test = jsonCont.get("test")
                consequent = jsonCont.get("consequent", [])
                if test is None:
                    label = "    default:"
                else:
                    label = f"    case {handler(test)}:"
                consequent_strings = []
                for stmt in consequent:
                    stmt_result = handler(stmt)
                    if stmt_result:
                        consequent_strings.append("        " + stmt_result + ";")
                
                if consequent_strings:
                    return label + "\n" + "\n".join(consequent_strings)
                return label
            case "ThisExpression":
                return "this"
            case "NewExpression":
                callee = handler(jsonCont.get("callee"))
                arguments = jsonCont.get("arguments", [])
                args = []
                for arg in arguments:
                    args.append(handler(arg))
                return f'new {callee}({", ".join(args)})'
            case _:
                return ""
# def parsingJSON(file_path):
#     content = []
#     with(open(file_path,"r")) as f:
#         code = json.load(f)
#         code["program"]["body"]

#     return content
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A simple AST reverse program")
    parser.add_argument("-j", "--json" ,help="Your Json AST")                 # positional argument
    parser.add_argument("-n", "--name", help="Your filename")       # optional argument
    args = parser.parse_args()
    print("============================")
    print("   Welcome to Pretty Printer  ")
    print("============================")
    file = args.json if args.json else input("Enter the path of JSON file: ")
    filename = args.name if args.name else input("Enter the name of your script: ")
    with open(file,"r") as f:
        data = json.load(f)
    content = []
    statements = data["program"]["body"]
    for stmt in statements:
        result = handler(stmt)
        content.append(result + ";\n")
    create_file(content,filename)
    print(f"{filename}.js' has been created.")