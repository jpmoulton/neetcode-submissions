class Solution {
    public int[] twoSum(int[] nums, int target) {

        int[] retArray = new int[2];

        for (int i = 0; i < nums.length; i++) {
            for(int j = i; j < nums.length; j++) {
                if (nums[i] + nums[j] == target && i != j) {
                    retArray[0] = i;
                    retArray[1] = j;
                    return retArray;
                }
            }
        }
        return retArray;
    }
}
