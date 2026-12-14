class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        

        HashMap<String, List<String>> val = new HashMap<>();

        for(String str : strs) {
            int[] charCount = new int[26];

            for (char c : str.toCharArray()) {
                // Basically mapping the stupid char to a value 0 -> 26
                // subtract lowercase a 
                charCount[c - 'a']++;
            }

            String valKey = Arrays.toString(charCount);

            val.putIfAbsent(valKey, new ArrayList<String>());
            val.get(valKey).add(str);
        }

        return new ArrayList<>(val.values());



    }
}
