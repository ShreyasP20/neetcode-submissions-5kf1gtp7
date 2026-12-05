class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indeg_for_courses = [0]*numCourses
        preq_courses = [[] for _ in range(numCourses)]
        
        for a, b in prerequisites:
            preq_courses[b].append(a)
            indeg_for_courses[a] += 1
        
        
        course_que = collections.deque()
        for i,x in enumerate(indeg_for_courses):
            if x == 0:
                course_que.append(i)
        
        course_order = []
        while course_que:
            course = course_que.popleft()
            numCourses -= 1
            course_order.append(course)
            for preq in preq_courses[course]:
                indeg_for_courses[preq] -= 1
                if indeg_for_courses[preq] == 0:
                    course_que.append(preq)


        return course_order if numCourses == 0 else []
