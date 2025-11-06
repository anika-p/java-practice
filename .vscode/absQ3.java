abstract class Employee{
    public String field;
    public String Name;
    int Salary;
    public abstract void calculateBonus();
}
class manager extends Employee{
    public void calculateBonus(){
        System.out.println("Manager Bonus="+0.1*Salary);
    }
}
public class absQ3 {
    public static void main(String[] args) {
        
    }
}
