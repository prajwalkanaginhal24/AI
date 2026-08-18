initial_state = {
    'has_money': True,
    'has_car': False,
    'at_home': True,
    'at_work': False
}


goal_state = {
    'at_work': True
}


operators = [
    {
        'name': 'Buy Car',
        'preconditions': {
            'has_money': True,
            'has_car': False
        },
        'add': {
            'has_car': True
        },
        'delete': {
            'has_money': False
        }
    },

    {
        'name': 'Drive to Work',
        'preconditions': {
            'has_car': True,
            'at_home': True
        },
        'add': {
            'at_work': True
        },
        'delete': {
            'at_home': False
        }
    }
]


def is_goal_reached(state, goal):
    """
    Check whether all goal conditions are satisfied.
    """
    for key, value in goal.items():
        if state.get(key) != value:
            return False

    return True


def apply_operator(state, operator):
    """
    Apply an operator to the current state.
    """
    new_state = state.copy()

    # Add new facts
    for key, value in operator['add'].items():
        new_state[key] = value

    # Delete old facts
    for key, value in operator['delete'].items():
        new_state[key] = value

    return new_state


def can_apply(state, operator):
    """
    Check whether all preconditions of an operator are satisfied.
    """
    for key, value in operator['preconditions'].items():
        if state.get(key) != value:
            return False

    return True


def print_rule(operator):
    """
    Print the rule that is being triggered.
    """
    conditions = []

    for key, value in operator['preconditions'].items():
        conditions.append(f"{key}={value}")

    actions = []

    for key, value in operator['add'].items():
        actions.append(f"{key}={value}")

    condition_text = " AND ".join(conditions)
    action_text = " AND ".join(actions)

    print(
        f"Rule Triggered: IF {condition_text} THEN ADD {action_text}"
    )


def find_plan(initial_state, goal_state, operators):
    """
    Find a sequence of operators that transforms
    the initial state into the goal state.
    """

    current_state = initial_state.copy()
    execution_plan = []

    print("Initial State:", current_state)
    print("Goal State:", goal_state)
    print()

    # Avoid infinite loops
    visited_states = set()

    while not is_goal_reached(current_state, goal_state):

        state_key = tuple(sorted(current_state.items()))

        if state_key in visited_states:
            print("Planning stopped: repeated state detected.")
            return None

        visited_states.add(state_key)

        operator_found = False

        for operator in operators:

            # Check whether the operator can be applied
            if can_apply(current_state, operator):

                print_rule(operator)

                # Apply operator
                current_state = apply_operator(
                    current_state,
                    operator
                )

                execution_plan.append(operator['name'])

                print("Current State:", current_state)
                print()

                operator_found = True
                break

        if not operator_found:
            print(
                "No operator found to resolve difference."
            )
            return None

    return execution_plan


# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

print("=" * 60)
print("RULE BASED PLANNING SYSTEM")
print("=" * 60)
print()

plan = find_plan(
    initial_state,
    goal_state,
    operators
)

print("=" * 60)

if plan is not None:
    print("Goal Reached!")
    print()
    print("Execution Plan:")

    for i, action in enumerate(plan, start=1):
        print(f"{i}. {action}")

else:
    print("Goal could not be reached.")
    print("Execution Plan: None")

print("=" * 60)
