class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        coursepre = {}
        visited = set()
        verified = set()


        def canFinish(course):
        #returns a boolean whether a course is finishiable or not (all prereqs satisfiable without cycles)
            if course in verified:
                return True
            if course in visited:#.       REMMMEBBERRRR#.       REMMMEBBERRRR
                return False
            
            visited.add(course)#.       REMMMEBBERRRR
            if course in coursepre:
                for pre in coursepre[course]:
                    res = canFinish(pre)
                    if res == False:
                        return False
            visited.remove(course) #.       REMMMEBBERRRR


            verified.add(course)
            return True




        


        for (course,prereq) in prerequisites:
            if course in coursepre:
                coursepre[course].append(prereq)
            else:
                coursepre[course] = [prereq]
        



        for i in range(numCourses):
            res = canFinish(i)
            if not res:
                return False
        return True