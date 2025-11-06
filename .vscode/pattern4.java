public class pattern4 {
    public static void main(String[] args) {
        int arr[][]={{1,2,3},{4,5,6},{7,8,9}};

        for (int i = 0; i < 3; i++) {
            int s=0;
            for (int j = 0; j < 3; j++) {
                s=s+arr[i][j];
            }
            System.out.println(s);
        }

    }
    
}
