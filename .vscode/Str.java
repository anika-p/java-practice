public class Str {
    public static void main(String[] args) {
        String s="my name is shruti";
        String s1="    shruti    ";
        String s2=new String("SHRUTI");
        // if(s.equalsIgnoreCase(s2)){
        //     System.out.println("both are equal");
        // }
        // else{
        //     System.out.println(" unequal");
        // }
        System.out.println(s.startsWith("k"));
        System.out.println(s.endsWith("k"));
        System.out.println(s.toUpperCase());
        System.out.println(s2.toLowerCase());
        System.out.println(s1.trim());
        System.out.println(s.substring(6,8));
        String[] s4=s.split("i");
        for(String str:s4){
            System.out.println(str);
        }
        System.out.println(s.replace('s','y'));
        System.out.println(s.length());
        System.out.println(s.contains("shruti"));
        System.out.println(s.isEmpty());
        String s5=" ";
        System.out.println(s5.isEmpty());
        int a=10;
        String y="123";
        int b=Integer.parseInt(y);
        System.out.println(a+y);
        System.out.println(a+b);
        System.out.println(s.charAt(1));
    }
}
