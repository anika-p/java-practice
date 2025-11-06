class Animal{
    void eat(){
        System.out.println("class Animal");
    }

}
class Cat extends Animal{
    void eat(){
        super.eat();
        System.out.println("class cat");
    }
}
public class poly2 {
    public static void main(String[] args) {
        Cat c1=new Cat();
        c1.eat();
    }    
}
