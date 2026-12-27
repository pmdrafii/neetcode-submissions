class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int cnt=0;
        int res=0;
        for(int num:nums){
            if (num==1){
                cnt=cnt+1;
            }
            else{
            res=Math.max(res,cnt);
            cnt=0;
            }
        }
        return Math.max(res,cnt);
        
    }
}