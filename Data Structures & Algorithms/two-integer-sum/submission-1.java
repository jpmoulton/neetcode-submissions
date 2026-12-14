class Solution {
    public int[] twoSum(int[] nums, int target) {
        HashMap<Integer, Integer> diffMap = new HashMap<>();
        int[] retArray = new int[2];
        
        for (int i = 0; i < nums.length; i++) {
            int diff = target - nums[i];

            if (diffMap.containsKey(diff)) {
                retArray[0] = diffMap.get(diff);
                retArray[1] = i;
                return retArray;
            } else {
                diffMap.put(nums[i], i);
            }
        }
        return retArray;

            

    }
}


/**

[3, 4, 5, 6]

iteration 1:

    diff = 7 - 3 = 4

    diff != contain 3
    diffMap.put(3, 0)

iteration 2:
    diff = 7 - 4 = 3

    diffMap.contains(3) == true





**/