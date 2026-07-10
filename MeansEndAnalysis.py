class MeansEndAnalysis:
    def __init__(self, operators):
        self.operators = operators

    def solve(self, current, goal):
        print(f"Current state: {current} | Goal state: {goal}")

        # Goal achieved
        if current == goal:
            return []

        # Find the first difference
        diff = self.find_difference(current, goal)

        if not diff:
            return []

        # Select an operator to resolve the difference
        op = self.select_operator(diff)

        if not op:
            print(f"No operator found to resolve difference: {diff}")
            return None

        # Solve preconditions first
        preconditions_path = self.solve(current, op['precond'])

        if preconditions_path is None:
            return None

        # Apply the operator
        new_state = current.copy()
        new_state.update(op['effect'])

        # Solve the remaining goal
        remaining_path = self.solve(new_state, goal)

        if remaining_path is None:
            return None

        return preconditions_path + [op['name']] + remaining_path

    def find_difference(self, current, goal):
        for key in goal:
            if current.get(key) != goal[key]:
                return (key, goal[key])
        return None

    def select_operator(self, diff):
        key, val = diff
        for op in self.operators:
            if op['effect'].get(key) == val:
                return op
        return None


if __name__ == "__main__":
    operators = [
        {
            'name': 'Drive_car',
            'precond': {
                'has_car': True,
                'at_home': True
            },
            'effect': {
                'at_work': True,
                'at_home': False
            }
        },
        {
            'name': 'Buy_car',
            'precond': {
                'has_money': True,
                'has_car': False
            },
            'effect': {
                'has_car': True
            }
        }
    ]

    # Initial state
    current_state = {
        'has_money': True,
        'has_car': False,
        'at_home': True,
        'at_work': False
    }

    # Goal state
    goal_state = {
        'at_work': True
    }
    
    mea = MeansEndAnalysis(operators)

    plan = mea.solve(current_state, goal_state)

    if plan:
        print("\nPlan found:")
        for step in plan:
            print(step)
    else:
        print("\nNo solution found.")

        
    print(f"NAME : PRAJWAL P KANAGINHAL")
    print(f"ROLL NO : 24BECS110")
