class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}

        # Build hashmap which keeps track of the counts of each number within the array
        for num in nums:
            if num not in count_map:
                count_map[num] = 1
            else:
                count_map[num] += 1

        # Need to create an array of arrays with each value being the actual number that occured the amount of times that the index has.
        # bucket sort.

        # This creates an array of arrays with each array initilized as empty array.
        # We do this since AT most a number can only appear as many times as the lenght of the list (in case where every element is same)
        # length +1 so the index actually lines up with the counts since index starts at 0 (we will never have a num with 0 count)
        count_list = [[] for _ in range(len(nums) +1)]

        # Create the count list by using the value (actual count of number) as the index and appending to the list of numbers with that count
        # The actual number is the key from the hashset.
        for key,value in count_map.items():
            count_list[value].append(key)
        # Create array to append k elements to
        ret_array = []
        # Keep track of the amount of numbers added. Can also use length I guess of ret_array
        cur_count = 0
        #Count list is an array of arrays with the index corresponding to the count and the list is numbers with that specific count
        
        # Loop through the count list backwards -> elements in higher index appeared more frequently
        for value in reversed(count_list):
            # The amount of numbers with that particular count needs to not be empty to add to return_array
            if len(value) != 0:
                # Loop through the list of numbers with the speicic count (as determined by the stinky index!! LOL!)
                for num in value:
                    # break out of the loop if we already have added k elements to the return array
                    if(len(ret_array) == k):
                        break
                    # Incriment count
                    cur_count += 1
                    # Add the number which occured i times to the return array
                    ret_array.append(num)
                    
                    
        print(ret_array)
        return ret_array