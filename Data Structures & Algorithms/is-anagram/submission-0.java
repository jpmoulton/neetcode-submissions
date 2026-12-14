class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> hm1 = new HashMap<>();
        HashMap<Character, Integer> hm2 = new HashMap<>();
        int count = 0;
        
        if (s.length() != t.length()) {
            return false;
        }

        for (int i = 0; i < s.length(); i++) {
            if (hm1.containsKey(s.charAt(i))) {
                int curCount1 = hm1.get(s.charAt(i));
                curCount1++;
                hm1.put(s.charAt(i), curCount1);
            } else {
                hm1.put(s.charAt(i), 1);
            }

            if (hm2.containsKey(t.charAt(i))) {
                int curCount2 = hm2.get(t.charAt(i));
                curCount2++;
                hm2.put(t.charAt(i), curCount2);
            } else {
                hm2.put(t.charAt(i), 1);
            }
        }

        if (hm1.equals(hm2)) {
            return true;
        } else {
            return false;
        }
        
    }
}
