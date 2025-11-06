interface i1{
    int x=10;
    public abstract void m1();
    public void m2();
}
interface i2{
    public void m2();
}

class c1{
    public void m3(){
        System.out.println("Class c1");
    }
}
class Test2 extends c1 implements i1,i2{
    public void m1(){
        System.out.println("Method1");
    }
    public void m2(){
        System.out.println("Method2");
    }
    // public void m3(){
    //     System.out.println("Method3");
    // }
}

public class abs2 {
    public static void main(String[] args) {
       System.out.println(i1.x); 
       Test2 t=new Test2();
       t.m1();
       t.m2();
       t.m3();
    }
}
