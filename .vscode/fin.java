final class sample{
    public void m1(){
        System.out.println("parent class");

    }
}
// class child extends sample{
//     public void m1(){
//         System.out.println("Child class");
//     }
// }
public class fin {
    final int x;
    {
        x=10;
    }

    // fin() {
    //     // x=20; error
    // }
    
    public static void main(String[] args) {
        fin f=new fin();
        System.out.println(f.x);
        child c=new child();
        c.m1();

    }
}
