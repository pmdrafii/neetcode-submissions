class Solution {
    public int[] replaceElements(int[] arr) {
        int rightmax=-1;
        for (int i=arr.length-1;i>=0;i--){
            int newmax=Math.max(rightmax,arr[i]);
            arr[i]=rightmax;
            rightmax=newmax;
        }
        return arr;
    }
}