def arithmetic_arranger(problems, show_answers=True):

#Check the length of the parameter
    limit = len(problems)
    if limit > 5:
        return "Error: Too many problems."
#Check the operators are correct
    operators = []
    for problem in problems:
        array = problem.split()
        operators.append(array[1])

    for operator in operators:
        if operator in ['*', '/']:
            return "Error: Operator must be '+' or '-'."
#Check for non-digits
    numbers = []
    for problem in problems:
        array = problem.split()
        numbers.append(array[0])
        numbers.append(array[2])

    for number in numbers:
        if not number.isdigit():
            return "Error: Numbers must only contain digits."
        #Check length of number
        elif len(number) > 4:
            return "Error: Numbers cannot be more than four digits."

    top_row = ""
    bottom_row = ""
    dashes = ""
    answer_row = ""
    answers = []

#Evaluation
    for i in range(0, len(numbers), 2):
        top_row_nums = int(numbers[i])
        bottom_row_nums = int(numbers[i + 1])
        operator = operators[i // 2]

        if operator == '+':
            result = top_row_nums + bottom_row_nums
        elif operator == '-':
            result = top_row_nums - bottom_row_nums

        answers.append(result)

        width = max(len(numbers[i]), len(numbers[i + 1])) + 2
        top_row += numbers[i].rjust(width)
        bottom_row += operator + numbers[i + 1].rjust(width -1)
        dashes += '-' * width

        if i != len(numbers) - 2:
            top_row += ' ' * 4
            bottom_row += ' ' * 4
            dashes += ' ' * 4

#Formatting the answers row

    for i in range(len(answers)):
        width = max(len(numbers[i * 2]), len(numbers[i * 2 + 1])) + 2
        answer_row += str(answers[i]).rjust(width)

        if i != len(answers) - 1:
            answer_row += ' ' * 4

# Final arrangement the problems
    if show_answers:
        arranged_problem = f"{top_row}\n{bottom_row}\n{dashes}\n{answer_row}"
    else:
        arranged_problem = f"{top_row}\n{bottom_row}\n{dashes}"

    return arranged_problem








#arithmetic_arranger(["32 * 698", "3801 - 2", "45 + 43", "123 + 49"])
print(f'\n{arithmetic_arranger(["32 + 98", "3801 - 2", "45 + 43", "123 + 49", "72 + 84"])}')