# func : propagation 
# input : domains, neighbors ; output : updated_domain or failure
# initial data (worklist)
# func : initialization
# Main loop
# neighbor processing logic

import copy

def propagation(domains, neighbors):
    worklist = []
    # failure = False

    for i in domains.keys():
        if len(domains[i]) == 1:
            worklist.append(i)

    while worklist:
        curr_cell = worklist.pop()
        curr_value = next(iter(domains[curr_cell]))
        for neighbor in neighbors[curr_cell]:
            if curr_value in domains[neighbor]:
                domains[neighbor].remove(curr_value)

                if len(domains[neighbor]) == 0:
                    return False    # signal for failure
                if len(domains[neighbor]) == 1:
                    worklist.append(neighbor)

    return True
    

# Termination check
def has_contradiction(domains):
    for values in domains.values():
        if len(values) == 0:
            return True
        
    return False

def is_solved(domains):
    for value in domains.values():
        if len(value) != 1:
            return False
        
    return True

def select_cell(domains):
    selected = None
    lenght = 0
    for cell in domains.keys():
        if len(domains[cell]) > 1:
            if selected == None:
                selected = cell
                length = len(domains[cell])
            else:
                if len(domains[cell]) < length:
                    selected = cell
                    length = len(domains[cell])

    return selected

def assign_helper(domains, cell, value):
    domains[cell] = {value}


def search(domains, neighbors):
    success = propagation(domains, neighbors)
    if success is False:
        return None

    if is_solved(domains):
        return domains
    
    cell = select_cell(domains)
    for value in domains[cell]:
        copied_domain = copy.deepcopy(domains)
        assign_helper(copied_domain, cell, value)

        if propagation(copied_domain, neighbors) is False:
            continue

        result = search(copied_domain, neighbors)
        if result is not None:
            return result


    print(cell for cell in domains if len(domains[cell] == 0))    
    return None