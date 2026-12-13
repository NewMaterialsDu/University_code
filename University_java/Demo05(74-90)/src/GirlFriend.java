public class GirlFriend {
    private String age;

    public void print_age() {
        int age = 10;
        System.out.println(age);
        //就近原则：先查找局部变量，再查找成员变量，再查找全局变量，所以输出10
        System.out.println(this.age);
        //this的意思是当前对象的引用，也就是调用该方法的对象，所以输出10
    }

    public void set_age(String age) {
        this.age = age;
        //所以这里用this
    }

    public String get_age() {
        return age;
    }

    //构造方法，也叫构造器，构造函数：在创建对象的时候调用（由虚拟机在创建对象的时候自动调用，不能手动调用），用于初始化对象的属性
    //格式：   修饰符 类名(参数) { 方法体 }
    //注意：   1.构造方法的名称必须和类名相同（大小写也一样）2.没有返回值，连void都没有返回值3.可以有多个构造方法以重载的形式出现
    //创建对象的时候，会默认有一个无参构造方法，会自动调用，用于初始化对象的属性
    //如果自己定义了构造方法，那么系统将不再提供默认的构造方法
    public GirlFriend() {
        System.out.println("无参构造方法");
    }

    public GirlFriend(String age) {
        this.age = age;
        System.out.println("有参构造方法");
    }

    //标准的javaBean类：
    //1.类名见名知意2.成员变量要用private修饰3.提供至少两个构造方法（无参构造方法和带全部参数的构造方法）4.成员方法：提供对应的get（获取属性的值）和set（设置属性的值）方法

    //基本数据类型和引用数据类型
    //基本数据类型是直接在栈里开辟空间存储数据
    //引用数据类型是直接在栈里开辟空间存储地址，地址指向堆里开辟的空间

    //this的本质：方法调用者的地址值

}
