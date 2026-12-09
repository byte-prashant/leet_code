
import java.util.*;

class Solution {
    public int[] intersection(int[] nums1, int[] nums2) {

        HashSet<Integer> set_num1 = new HashSet<>();

        for (int num : nums1) {
            set_num1.add(num);
        }

        HashSet<Integer> result = new HashSet<>();

        for (int num2 : nums2) {
            if (set_num1.contains(num2)) {
                result.add(num2);
            }
        }

        int[] ans = new int[result.size()];
        int i = 0;

        for (int num : result) {
            ans[i++] = num;
        }

        return ans;
    }
}
