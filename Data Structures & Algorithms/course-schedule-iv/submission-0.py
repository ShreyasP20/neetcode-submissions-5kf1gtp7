class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        solution = []
        preq_list = [ [ ] for _ in range(numCourses)]

        for preq,course in prerequisites:
            preq_list[course].append(preq)

        def check_preq(c_preq, c_course):
            preq_que = collections.deque()
            preq_que.append(c_course)
            visited = set()
            visited.add(c_course)
            while preq_que:
                curr_course = preq_que.popleft()
                if curr_course == c_preq:
                    return True
                for preq in preq_list[curr_course]:
                    if preq not in visited:
                        visited.add(preq)
                        preq_que.append(preq)
            
            return False

        

        for c_preq, c_course in queries:
            solution.append(check_preq(c_preq, c_course))

        return solution