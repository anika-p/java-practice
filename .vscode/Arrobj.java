
import java.util.Scanner;

class student2 {
    int roll;
    String name;
    student2(int roll, String name){
        this.roll=roll;
        this.name=name;
    }
    public void print(){
        System.out.println("name="+name+" roll="+roll);
    }
}
public class Arrobj{
    
    public static void main(String[] args) {
        student2[] s1=new student2[5];
        Scanner sc=new Scanner(System.in) ;
        for (int i = 0; i < s1.length; i++) {
            System.out.println("Enter roll no.");
            int r=sc.nextInt();
            //6sc.nextLine();
            System.out.println("Enter name");
            String n=sc.nextLine();
            s1[i]=new student2(r,n);
        }
        
        //  s1[0]=new student2(1,"Ani");
        // s1[1]=new student2(2,"neha");
        // s1[2]=new student2(3,"Aman");

        

        // for(int i=0;i<s1.length;i++){
        //     s1[i].print();
        // }

    }
}
