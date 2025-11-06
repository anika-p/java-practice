public class str2 {
    public static void main(String[] args) {
        // String s1="shruti";
        // System.out.println(System.identityHashCode(s1));
        // s1+="kumari";
        // System.out.println(System.identityHashCode(s1));
        StringBuilder s2=new StringBuilder("ram");
        System.out.println(System.identityHashCode(s2));
        s2.append("kumar");
        System.out.println(System.identityHashCode(s2));
        System.out.println(s2);
    }
}
