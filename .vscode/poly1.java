class Test{
    int a=10,b=40;
    public int add(int x,double d){
        return (int)(x+d);
    }
    public int add(int c,float m){
        return (int)(c+m);
    }
}
public class poly1 {
    public static void main(String[] args) {
        Test t1=new Test();
        System.out.println("add="+t1.add(10,20.879));
        System.out.println("add="+t1.add(10,30.72467));
    }
    
}
