abstract class Shape{
    public abstract void calculateArea();
}
class Circle extends Shape{
    int r=5;
    public void calculateArea(int r){
        System.out.println("Area of circle="+3.14*r*r);
    }
}
class Rectangle extends Shape{
    int l=5;
    int b=4;
    public void calculateArea(int l,int b){
        System.out.println("Area of Rectangle="+l*b);
    }
}
public class absQ1 {
    public static void main(String[] args) {
        Circle c=new Circle();
        c.calculateArea();
        Rectangle r1=new Rectangle();
        r1.calculateArea();
    }
}
