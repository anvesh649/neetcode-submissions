class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        preIndex={}

        for c in range(numCourses):
            preIndex[c]=[]

        for pre,cour in prerequisites:
            preIndex[pre].append(cour)

        visit = set()

        def search(course):


            if preIndex[course] == []:
                return True
            
            if course in visit:
                return False

            visit.add(course)
            
            for curr in preIndex[course]:
                if not search(curr):
                    return False

            visit.remove(course)
            preIndex[course]=[]
            return True

        for c in range(numCourses):
            if not search(c):
                return False
        return True