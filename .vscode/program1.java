class Shape{
    
    void area(){
        System.out.println("Area Programß");
    }
}
class Circle extends Shape{
    int r=3;
    void area(int r){
        System.out.println("Area of circle="+3.14*r*r);
    }
}
class Triangle extends Shape{
    float b=4.5;
    float h=2.5;
    void area(float b,float h){
        System.out.println("Area of triangle="+0.5*b*h);
    }
}

class Rectangle extends Shape{
    int x=2;
    int y=3;
    void area(int x,int y){
        System.out.println("Area="+x*y);
    }
}
public class program1 {
    public static void main(String[] args) {
        Triangle t1=new Triangle();
        t1.area();
    }
}
