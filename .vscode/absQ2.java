abstract class Appliance{
    public abstract void turnOn();
    public abstract void concrete();
    public abstract void use();

}

class washingMachine extends Appliance{
    public void turnOn(){
        System.out.println("Washing Machine Power On");
    }
    public void concrete(){
        System.out.println("Washing Machine CONCRETE");

    }
    public void use(){  
        System.out.println("Washing Machine is used");

    }
}

class microwave extends Appliance{
    public void turnOn(){
        System.out.println("Microwave Power On");
    }
    public void concrete(){
        System.out.println("Microwave CONCRETE");

    }
    public void use(){  
        System.out.println("Microwave is used");

    }
}

public class absQ2 {
    public static void main(String[] args) {
        washingMachine w=new washingMachine();
        w.turnOn();
        w.concrete();
        w.use();
        microwave m=new microwave();
        m.turnOn();
        m.concrete();
        m.use();
    }
}
