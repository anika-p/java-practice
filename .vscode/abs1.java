abstract class Shop{
    public abstract void order(String dish);
    public void message(){
        System.out.println("ABC Shop");
    }
    public abstract void location(String loc);
}
class Person extends Shop{
    String dish;
    String loc;
    public void order(String dish){
        this.dish=dish;
        System.out.println(dish+" is ordered");
    }
    public void location(String loc){
        this.loc=loc;
        System.out.println("Location is "+loc);
    }
}
public class abs1 {
    public static void main(String[] args) {
        Person p1=new Person();
        p1.message();
        p1.order("Pizza");
        p1.location("Delhi");
        //Shop s=new Shop();
    }
}
