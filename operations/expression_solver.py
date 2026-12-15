from .position import Position
from .math_operation import MathOperation


class ExpressionSolver:

    @staticmethod
    def _are_operands_available( expression_list, index):
        if expression_list[index].position==Position.INFIX:
            if index==0 or index==len(expression_list)-1 or not (type(expression_list[index-1])==float and type(expression_list[index+1])==float):
                return False
        elif expression_list[index].position==Position.PREFIX:
            if index==len(expression_list)-1 or not type(expression_list[index+1])==float:
                return False
        elif expression_list[index].position==Position.POSTFIX:
            if index==0  or not type(expression_list[index-1])==float:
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
        


