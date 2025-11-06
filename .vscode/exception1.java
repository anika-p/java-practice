public class exception1 {
    public static void main(String[] args) {
    //     try {
    //         int a=50;
    //         int b=a/0;
    //         System.out.println(b);
    //         System.out.println("try block");
    //     } catch (ArithmeticException e) {
    //         System.out.println("cannot divide by zero");
    //     }
    //     System.out.println("welcome");
    // 
        try{
            String s=null;
            System.out.println(s.length());
            // 
            // String s2="abc";
            // int a=Integer.parseInt(s2);
            // System.out.println(s2);

        } catch(ArithmeticException e){
            System.out.println(e);
        }
         catch(NumberFormatException e){
            System.out.println(e);
        } catch(Exception e){           //always Exception superclass in last
            System.out.println(e);
        }
        System.out.println("welcome");
    }
    
    
}
