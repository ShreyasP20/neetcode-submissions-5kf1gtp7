class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        preq_courses = [[] for _ in range(numCourses)]
        indeg_for_course = [0] * numCourses

        for a, b in prerequisites:
            preq_courses[b].append(a)
            indeg_for_course[a] += 1
        
        course_que = []

        for i,x in enumerate(indeg_for_course):
            if x == 0:
                course_que.append(i)

        for course in course_que:
            numCourses -= 1
            for preq in preq_courses[course]:
                indeg_for_course[preq] -= 1
                if indeg_for_course[preq] == 0:
                    course_que.append(preq)
        
        return numCourses == 0