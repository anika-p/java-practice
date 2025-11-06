class student22{
    static int r=10;
    public static void m1() {
        
        System.out.println("Static method");
    }
}
public class stat {
    static {
        System.out.println("Welcome");
    }
    public static void m2() {
        System.out.println("same class static method");
    }
    public static void main(String[] args) {
       
        student22.m1();
        m2();
        System.out.println(student22.r);
    }
    
}
