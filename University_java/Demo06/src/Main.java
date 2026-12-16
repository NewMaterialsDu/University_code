public class Main {

    public static void main(String[] args) {
        //API和API帮助文档
        //API:Application Programming Interface

        //字符串概述
        //String是java定义好的一个类，在java.lang中，这个包是java的核心包，所以使用的时候不需要导入包
        //字符串的值是不可变的，一旦创建，就不能改变

        //创建字符串对象的两种方式
        //直接赋值创建字符串
        String str1 = "hello world";
        System.out.println(str1);

        //使用new的方式创建空字符串
        String str2 = new String();
        System.out.println(str2);

        //使用new的方式创建字符串
        String str3 = new String("hello world");
        System.out.println(str3);

        //char数组创建字符串
        char[] chs = {'h','e','l','l','o'};
        String str4 = new String(chs);
        System.out.println(str4);

        //byte数组创建字符串
        byte[] bytes = {97,98,99,100,101};
        String str5 = new String(bytes);
        System.out.println(str5);















    }



}
