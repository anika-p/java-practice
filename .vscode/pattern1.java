public class pattern1 {
    public static void main(String[] args) {
        for(int i=1;i<=5;i++){
            for(int j=1;j<=i;j++){
                System.out.print(" ");
            }
            for(int k=i;k<=6-i;k++)
                System.out.print(k);
            System.out.println();
        }
        for (int x = 1; x <3; x++) {
            for(int y=3;y>=x;y--){
                System.out.print(" ");
            }
            for(int z=3-x;z<=x+3;z++){
                System.out.print(z);
            }
            System.out.println();
        }
            
            }
            
    }
    

    
    

