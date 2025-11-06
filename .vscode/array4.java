public class array4{
    public int sum(int a[]){
        int sum=0;
        for(int i=0;i<a.length;i++){
            sum=sum+a[i];
        }
        return sum;
    }
    public static void main(String[] args){
        array4 a1=new array4();
        int arr2[]={1,2,3,4,5};
        int result=a1.sum(arr2);
        System.out.println(result);
    }
}
