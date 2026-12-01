import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * Remove more than two duplicates 
 * [1, 1, 1, 2, 2, 3] -> [1, 1, 2, 2, 3]
 * 
 * Client: Apple 
 * https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/
 * 
 * Build: javac <file>.java
 * Run: java <file>
 */

// if package is used then you need to run the app from the root folder that contains folder 'misc'
// package misc.remove_duplicates;

public class Solution {
    public static int[] AiRemoveDuplicates(int[] nums) {
        if (nums.length <= 2) {
            return nums;
        }

        int index = 1;
        int count = 1;

        for (int i = 1; i < nums.length; i++) {
            if (nums[i] == nums[i - 1]) {
                count++;
            } else {
                count = 1;
            }

            if (count <= 2) {
                nums[index] = nums[i];
                index++;
            }
        }

        return Arrays.copyOfRange(nums, 0, index);
    }
	
    public static int[] RemoveDuplicates(int[] nums) {
        if (nums.length <= 2) {
            return nums;
        }

        Map<Integer, Integer> countNums = new HashMap<>();
        List<Integer> uniqueNums = new ArrayList<>();

        int index = 1;
        int count = nums.length;

        while (index < count) {
            if (countNums.getOrDefault(nums[index], 0) < 2) {
                uniqueNums.add(nums[index]);
                countNums.put(nums[index], countNums.getOrDefault(nums[index], 0) + 1);
            }
            index++;
        }

        return uniqueNums.stream().mapToInt(i -> i).toArray();
    }
	
	public static void main(String[] args) {
        //int[] nums = {1, 1, 1, 1, 2, 2, 2, 3};
        int[] nums = {1, 2, 1, 3, 1, 2, 2, 1};

        int[] result = RemoveDuplicates(nums);

        System.out.println(Arrays.toString(result));
    }
}
