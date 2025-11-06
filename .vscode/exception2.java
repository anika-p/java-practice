public class exception2 {
    public static void main(String[] args) {
        try {
            int a=10/0;
            System.out.println(a);

            try {
                String s=null;
                System.out.println(s.length());

            } catch (NullPointerException e) {
                System.out.println(e);
            }
        } catch (Exception e) {
            System.out.println(e);
        }
    }
}
