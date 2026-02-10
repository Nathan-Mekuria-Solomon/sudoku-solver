from sudoku import *

# Propagation
# Test 1
# domain = {'A' : {5} , 'B' : {3, 5, 7}}
# neighbors = {'A' : {'B'}}

# Test 2 : Chain propagation
# domain = {'A' : {5}, 'B' : {5, 6}, 'C' : {6, 7}}
# neighbors = {'A' : {'B', 'C'}, 'B' : {'A', 'C'}, 'C' : {'A', 'B'}}


# Test 3 : Contradiction detection
# domain = {'A' : {5}, 'B' : {5}}
# neighbors = {'A' : {'B'}, 'B' : {'A'}}
# print(propagation(domain, neighbors))

# updated_domain = propagation(domain, neighbors)
# print(updated_domain)


# Failure detection
# domain = {'A' : {5, 1}, 'B' : {2}}
# print(has_contradiction(domain))

# Success detection
# domain = {'A' : {1, 3}, 'B' : {2}}
# print(is_solved(domain))


# Test next cell selection
# domain = {'A' : {1, 2, 3}, 'B' : {4}, 'C' : {5, 6}}
# # domain = {'A' : {1}, 'B' : {2}}
# print(select_cell(domain))

# Test assignment helper function
# domains = {'A' : {1, 2, 3}, 'B' : {3, 7}, 'C' : {7}}
# cell = 'A'
# value = 3
# neighbors = {'A' : {'B', 'C'}, 'B' : {'A', 'C'}, 'C' : {'A', 'B'}}
# print(assign_helper(domains, cell, value, neighbors))
# print(domains)

# Test cases for search function
domain = {'A' : {1, 2}, 'B' : {2, 3}, 'C' : {1, 2, 4}, 'D' : {1, 2, 3}}
neighbors = {'A' : {'B', 'C', 'D'}, 'B' : {'A', 'C', 'D'}, 'C' : {'A', 'B', 'D'}, 'D' : {'A', 'B', 'C'}}
print(search(domain, neighbors))
