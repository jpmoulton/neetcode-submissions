class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        

        HashMap<String, List<String>> val = new HashMap<>();

        for(String str : strs) {
            int[] charCount = new int[26];

            for(char c : str.toCharArray()) {
                charCount[c - 'a']++;
            }

            String countKey = Arrays.toString(charCount);

            val.putIfAbsent(countKey, new ArrayList<String>());
            val.get(countKey).add(str);
        }
        return new ArrayList<>(val.values());
    }
}
