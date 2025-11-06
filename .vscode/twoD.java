import java.util.Scanner;
public class twoD {
    public static void main(String[] args) {
        int arr1[][]={{1,2,3},{4,5,6}};
        for(int i=0;i<arr1.length;i++){
            for(int j=0;j<arr1[i].length;j++){
                System.out.print(arr1[i][j]+" ");
            }
            System.out.println();
        }
        Scanner s= new Scanner(System.in);

    //     int r=2;
    //     int c=2;
    //     int arr1[][]=new int[r][c];
    //     System.out.println("Enter elements:");
    //     for(int i=0;i<2;i++){
    //         for(int j=0;j<2;j++){
    //             arr1[i][j]=s.nextInt();
    //          }
    //          System.out.println();
    // }
    
    //     for(int i=0;i<r;i++){
    //         for(int j=0;j<c;j++){
    //             System.out.print(arr1[i][j]+" ");
    //         }
    //         System.out.println();
    //     }
}
}
