# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem, heuristic=nullHeuristic):
    """
    Search the node that has the lowest combined cost and heuristic first.
    
    Your algorithm must use a PriorityQueue (found in util.py).
    
    Inputs:
        problem: A SearchProblem instance
        heuristic: A function that takes (state, problem) and returns a number
        
    Returns:
        A list of actions (e.g., ['North', 'South', 'East']) that leads to the goal.
    """
    "*** YOUR CODE HERE ***"
    fn = util.PriorityQueue()
    start_state = problem.getStartState()
    hn = heuristic(start_state, problem)
    v_state = set()
    fn.push((start_state, [], 0), hn)


    while not fn.isEmpty():
        state, path, gn = fn.pop()
        if problem.isGoalState(state):
            return path
        if state not in v_state:
            v_state.add(state)
            for successor, action, step_cost in problem.getSuccessors(state):
                if successor not in v_state:
                    next_action = path + [action]
                    new_gn = gn + step_cost
                    new_hn = heuristic(successor, problem)
                    priority = new_gn + new_hn  
                    fn.push((successor, next_action, new_gn), priority)
                      

    util.raiseNotDefined()