class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        i=0
        j=len(people)-1
        count=0
        while i<=j:
            if people[j]==limit:
                count+=1
                j-=1
            elif i==j and people[i]==people[j] and people[i]<=limit:
                count+=1
                i+=1
            elif people[j]+people[i]<=limit:
                    count+=1
                    i+=1
                    j-=1
            else:
                count+=1
                j-=1
        return count
