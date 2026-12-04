class Solution {
public:
    int removeElement(vector<int>& nums, int val) {
        int i=0;
        int j=nums.size()-1;
        while (i<=j) {
            if (nums[i]==val) {
                nums[i]=nums[j];
                j=j-1;
            }
            else {
                i++;
            }
        }
        return i;
    }
};