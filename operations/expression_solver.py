from .position import Position
from .math_operation import MathOperation


class ExpressionSolver:

    @staticmethod
    def _are_operands_available( expression_list, index):
        if expression_list[index].position==Position.INFIX:
            if index==0 or index==len(expression_list)-1 or not (isinstance(expression_list[index - 1], (int, float)) and isinstance(expression_list[index + 1], (int, float))):
                return False
        elif expression_list[index].position==Position.PREFIX:
            if index==len(expression_list)-1 or not isinstance(expression_list[index + 1], (int, float)):
                return False
        elif expression_list[index].position==Position.POSTFIX:
            if index==0  or not isinstance(expression_list[index - 1], (int, float)):
                return False

        return True

    @classmethod
    def _find_highest_priority(cls, expression_list):
        max_priority = 0
        save_index=-1
        for i in range(len(expression_list)):
            if isinstance(expression_list[i],MathOperation) and cls._are_operands_available(expression_list,i):
                 if expression_list[i].priority>max_priority:
                    max_priority = expression_list[i].priority
                    save_index=i

        return save_index

    @classmethod
    def _solve_without_parentheses(cls, expression_list):
        while (len(expression_list)>1):
            prior_index = cls._find_highest_priority(expression_list)
            if prior_index == -1:
                raise RuntimeError("No operator available for calculation")
            before =prior_index-1
            between=prior_index
            after=prior_index+1

            if expression_list[between].position==Position.INFIX:
                result = expression_list[between].calculate([expression_list[before],expression_list[after]])
                expression_list[before:after + 1]=[result]

            elif expression_list[between].position==Position.POSTFIX:
                result = expression_list[between].calculate([expression_list[before]])
                expression_list[before:between + 1] = [result]

            elif expression_list[between].position==Position.PREFIX:
                result = expression_list[between].calculate([expression_list[after]])
                expression_list[between:after + 1] = [result]

            if abs(float(result)) == float("inf"):
                raise OverflowError

        return expression_list[0]

    @classmethod
    def solve(cls, expression_list):
        list_of_parentheses = []


        i=0
        while(i<len(expression_list)):
            if expression_list[i]=="(":
                    list_of_parentheses.append(i)
            elif expression_list[i]==")":
                expression_list[list_of_parentheses[-1]:i+1]=[cls._solve_without_parentheses(expression_list[list_of_parentheses[-1]+1:i])]
                i=list_of_parentheses.pop()

            i += 1


        return cls._solve_without_parentheses(expression_list)