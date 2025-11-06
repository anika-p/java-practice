import java.util.Scanner;
//Write a program that accepts a number and prints whether it is positive, negative, or zero.
public class p1{
    public static void main(String[] args) {
        Scanner sc=new Scanner(System.in);
        System.out.println("Enter a number:");
        int num=sc.nextInt();
        if(num==0){
            System.out.println("zero");
        }
        else if(num>0){
            System.out.println("Positive");
        }
        else{
            System.out.println("Negative");
        }
    }
}