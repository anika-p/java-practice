public class newarr {
    public static void main(String[] args) {
        int a1[][]={{1,2},{3,4}};
        int a2[][]={{5,6},{7,8}};
        int s[][]=new int[2][2];
        for(int i=0;i<2;i++){
            for(int j=0;j<2;j++){
                s[i][j]=a1[i][j]+a2[i][j];
                System.out.print(s[i][j]+" ");
            }
            System.out.println("");
        }
        
    }
}
